# Full 7-Round BLAKE3 Ordinary Collision under `collision-gates-v3`: Zero-Advice 64-Byte Single-Block `45,786`-Gate Bit-Sliced Circuit, 512x128 Bucketed DP Table, and Direct Trail Replay

## 1. Target, Message Domain, and Honest Framing

- **Target profile:** `blake3-r7-prefix-v1` (unkeyed full 7-round BLAKE3, standard IV, counter 0, `CHUNK_START|CHUNK_END|ROOT = 11`, complete 256-bit root output, `ordinary-collision`).
- **Cost model & scoring policy:** `collision-gates-v3` under `hashsmash-gate-tm-v3` (`D = 49,044` canonical gates per complete 32-byte 7-round BLAKE3 hash; numerator compression price `N = 57,668` for 64-byte single-block 7-round BLAKE3; 1 MiB memory floor `2^20 = 1,048,576` B).
- **Honest framing:** This is a generic birthday / distinguished-point collision algorithm (no differential or algebraic cryptanalysis of the 7 rounds) that achieves a strictly bounded, self-contained `collision-gates-v3` total-work upper bound with `memory_log2_bytes = 20`, `preprocessing_log2 = 0`, and `nonuniform_advice_log2_bytes = 0`. No full-width 256-bit collision witness is produced. The schema field `baseline_improved = "blake3-r7-nominal-v2"` is organizer metadata identifying the nominal reference, not a claim of beating a qualified cryptanalytic baseline.
- **Injective message domain:** Fix the public constant prefix `K = (0x40000001, ..., 0x40000001)` (eight 32-bit little-endian words, 32 bytes; zero search, zero advice). For any `x in {0,1}^256` (eight 32-bit little-endian words `x_0..x_7`), define the 64-byte message `M(x) = K || x`. Because `len(M(x)) = 64`, unkeyed BLAKE3 applies a single root compression with `CV = IV`, `counter = 0`, `block_len = 64`, `flags = 11`, and returns the 256-bit digest `f(x) = BLAKE3_7(M(x))`. Distinct `x != y` yield distinct 64-byte messages `M(x) != M(y)`, and `f(x) = f(y)` implies an ordinary collision on `blake3-r7-prefix-v1`.

## 2. Exact `45,786`-Gate Straight-Line Boolean Step Circuit (`M(x) = K || x`)

In Round 0 of `BLAKE3_7(K || x)`, words `m[0..7] = K` are fixed constants and `v[0..15]` are the standard BLAKE3 IV and flags (`counter = 0, len = 64, flags = 11`). Therefore all four Round-0 column `G` calls (`G(0,4,8,12)` through `G(3,7,11,15)`) evaluate deterministically to 16 public 32-bit constants (0 Boolean gates). In the four Round-0 diagonal `G` calls (`m[8..15] = x`), the first additions `v[a] + v[b] + m[8+2k]` and `v[c] + v[d]` are variable-plus-constant half-adder chains, and XORs with constants collapse to unary `NOT` (0 gates). In Rounds 1..6 (`48` `G` calls), each `a + b + K_j` addition exploits `K_j = 0x40000001`: bit 0 has carry `a_0 | b_0` (2 gates), bits `1..29` use 1-AND full adders (`5` gates each), bit 30 uses the 4-gate NAE3 identity (`t1 = a_30 ^ c_30, t2 = b_30 ^ c_30, s_30 = ~(t1 ^ b_30), c_31 = t1 | t2`), and bit 31 uses 2 XORs, totaling exactly `153` gates per `a + b + K_j`. Each `a + b + x_j` addition (`52` calls across Rounds 0..6) uses a carry-save adder (CSA) followed by a ripple-carry adder (RCA) (`306` gates). Each `c + d` addition (`100` calls) uses a 32-bit RCA (`154` gates).

The deterministic circuit builder exhibited verbatim in `experiments/blake3_r7_exp.py` (SHA-256 `001a1aaa6cce2fa9c9b002268d292dbde8ffc38bbae3f2dbdba45e0ad11f7e81`) constructs this straight-line DAG, applies only exact local constant and De Morgan (`(~u)&(~v) = ~(u|v)`) reductions, verifies 32-lane bit-sliced equivalence against independent `blake3_r7_64b`, and yields the exact live gate and register census:

- **EXACT_STEP_XOR**: `37793` two-input XOR gates per evaluation.
- **EXACT_STEP_AND**: `6043` two-input AND gates per evaluation.
- **EXACT_STEP_OR**: `1950` two-input OR gates per evaluation.
- **EXACT_STEP_NOT**: `4099` unary NOT operations per evaluation (cap `0` in `integer_caps_by_width`).
- **EXACT_STEP_TOTAL**: `45786` two-input Boolean gates per evaluation (`37793 + 6043 + 1950`), with exact linear-scan peak register file `PEAK_REGS = 801` bit-planes.

The straight-line step circuit is executed directly as a fixed-sequence unrolled register circuit with fixed register operands and unconditional writes to fixed register destinations (no dynamic code ROM, no program counter fetch, no indirect addressing). At parallel bit-sliced width `L = 32`, each gate executes as a 32-bit lane-parallel bitwise operation priced at `integer_caps_by_width[32]` (`xor = 32`, `and = 32`, `or = 32`, `not = 0`), costing exactly `32 * 45,786 = 1,465,152` gates per 32-lane step (`45,786` gates per evaluation). In recovery, the same fixed straight-line DAG runs at scalar width `1` (`integer_caps_by_width[1]`: `xor = 1`, `and = 1`, `or = 1`, `not = 0`), costing exactly `45,786` gates per single-lane evaluation.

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
- DP table geometry: `BUCKETS = 512` buckets x `WAYS = 128` 64-bit slots/bucket = `65,536` slots = `524,288` B = `16,384 = 2^14` aligned 256-bit words (`address_bits = 14`, `width = 256`). Bucket `bkt in 0..511` occupies the 32 aligned 256-bit words at indices `(bkt << 5) | w` (`w = 0..31`, strictly in `0..16,383`). Each 256-bit word holds four 64-bit slots at fixed bit offsets `0, 64, 128, 192`; each 64-bit slot stores `(occupied:1 | trail_id:16 | tag:47)` where `bkt = (y >> 113) & 0x1FF` (9 bits) and `tag = (y >> 122) & (2^47 - 1)` (47 bits, disjoint from the 113 zero bits and 9 bucket bits, `113 + 9 + 47 = 169 <= 256`).

### 3.2 Exact Algorithm Execution and Hard Halts

1. **Startup (zero preprocessing search, zero nonuniform advice):** Draw one fresh uniform 256-bit base seed `S_0` from the model randomness source (`independent-uniform-random256`, 0 gates). Zero-initialize all `16,384` aligned 256-bit words of the DP table (`16,384` calls to `addressed_memory_caps.write(width=256, address_bits=14)`). For `l = 0..31`, initialize lane `l` to `(S_0 + l) mod 2^256`, scatter its 256 bits into bit `l` of the 256 fixed input planes, and write `META[l] = l` and `META[32 + l] = 0` (`64` total calls to `addressed_memory_caps.write(width=64, address_bits=6)`). Set `next_trail_id = 32`, 128-bit `tier1_cnt = 0`, `dp_cnt = 0`, `cut_cnt = 0`, `verify_cnt = 0`.
2. **Main Nested Loop (`outer = 0 .. N_outer - 1`, `j = 0 .. N_inner - 1`):**
   - Execute the fixed straight-line 32-lane `45,786`-gate step circuit on the `801` fixed 32-bit bit-plane registers (`37,793` `xor[32]`, `6,043` `and[32]`, `1,950` `or[32]`, `4,099` `not[32]`), updating the 256 state planes unconditionally in place.
   - Evaluate the 24-bit Tier-1 prefilter on the fixed low 24 output planes: `t1_any = out[0] | out[1] | ... | out[23]` (`23` `or[32]`), `t1_mask = ~t1_any` (`1` `not[32]`), `t1_hit = (t1_mask != 0)` (`1` `not_equal[32]`), and branch (`1` `conditional-branch256`) to the Tier-1 handler if `t1_hit` is true.
   - Increment 64-bit `j = j + 1` (`1` `add[64]`), compare `j < N_inner` (`1` `unsigned_compare[64]`), and loop (`1` `conditional-branch256`).
   - At outer-loop step boundary (`N_outer` times): increment 64-bit `outer`, reset `j = 0`, test `(outer & (2^46 - 1)) == 0`, and loop while `outer < N_outer` (bounded by `10` non-memory word ops per outer iteration, priced at `neutral_caps.K`).
3. **Epoch Trail-Cut Check (`N_cut_epochs` times):** For each lane `l = 0..31`, read `META[32 + l]` (`addressed_memory_caps.read(width=64, address_bits=6)`) and test `(outer - start_epoch[l]) >= E_max_epochs`. If true: increment `cut_cnt`; if `cut_cnt > C_cuts` or `next_trail_id >= C_trails`, immediately `HALT`; otherwise restart lane `l` with `(S_0 + next_trail_id) mod 2^256`, scatter its 256 bits across fixed planes `out[0..255]` using variable bit-shifts and masks (all non-memory word-RAM ops charged inside `cut_ctrl_K`), write `META[l] = next_trail_id` and `META[32 + l] = outer` (`2` calls to `addressed_memory_caps.write(width=64, address_bits=6)`), and increment `next_trail_id`.
4. **Tier-1 Handler (hard-capped at `C_tier1` entries):** Increment 128-bit `tier1_cnt` (`1` `add[128]`); compare `tier1_cnt > C_tier1` (`1` `unsigned_compare[128]`) and immediately `HALT` if exceeded (`1` `conditional-branch256`). Compute `dp_any = t1_any | out[24] | ... | out[112]` (`89` `or[32]`), `dp_mask = ~dp_any` (`1` `not[32]`), test `dp_mask != 0` (`1` `not_equal[32]`), and branch (`1` `conditional-branch256`) to the DP handler.
5. **DP Handler (hard-capped at `C_dp` entries):** Scan `l = 0..31`; for each lane `l` with `(dp_mask >> l) & 1 == 1`: increment `dp_cnt`; if `dp_cnt > C_dp`, immediately `HALT`. Extract lane `l`'s 256-bit state `y` from fixed planes `out[0..255]` via variable bit-shifts/masks (`<= 2,048` non-memory word-RAM ops), read `cur_id = META[l]` (`addressed_memory_caps.read(width=64, address_bits=6)`, conservatively charging `2` reads), compute `bkt = (y >> 113) & 0x1FF` and `tag = (y >> 122) & (2^47 - 1)`. Read all `32` aligned 256-bit words `(bkt << 5) | w` (`w = 0..31`) via `32` calls to `addressed_memory_caps.read(width=256, address_bits=14)`. Unpack all `128` 64-bit slots from fixed bit offsets `0, 64, 128, 192` in fixed registers (`<= 4,096` non-memory word-RAM ops):
   - If any occupied slot has `slot_tag == tag` and `slot_id != cur_id`: increment `verify_cnt`; if `verify_cnt > C_verify`, immediately `HALT`; else invoke Direct Trail Replay Recovery on `(slot_id, cur_id)`. If recovery outputs a verified collision, immediately `HALT` with output.
   - Otherwise, if any empty slot exists in bucket `bkt`, merge `(1, cur_id, tag)` into that slot's 256-bit word at its fixed 64-bit lane offset and write it back to `(bkt << 5) | w_empty` (`1` call to `addressed_memory_caps.write(width=256, address_bits=14)`).
   - Restart lane `l`: if `next_trail_id >= C_trails`, immediately `HALT`; else compute `(S_0 + next_trail_id) mod 2^256`, scatter into fixed planes `out[0..255]`, write `META[l] = next_trail_id` and `META[32 + l] = outer` (`2` calls to `addressed_memory_caps.write(width=64, address_bits=6)`), and increment `next_trail_id`. All non-memory bit-plane extract/scatter, slot unpack/compare/merge, address-forming shifts, and counter ops in the DP handler total `< 6,500` word-RAM ops per DP and are conservatively bounded by `8,192` ops at `neutral_caps.K`.
6. **Direct Trail Replay Recovery (hard-capped at `C_verify = 1` invocation):** Given `(id_1, id_2)` with `id_1 != id_2`, set `a_0 = (S_0 + id_1) mod 2^256` and `b_0 = (S_0 + id_2) mod 2^256`.
   - *Pass 1 (measure lengths):* Starting from `a = a_0`, iterate the width-1 scalar `45,786`-gate step circuit until `DP(a)` (`112` `or[1]` + `1` `equal[1]`) or 128-bit `len_1 == L_cap` (`add[128]`, `unsigned_compare[128]`, at most `L_cap` steps), recording `(a_dp, len_1)`. Repeat from `b = b_0` (at most `L_cap` steps), recording `(b_dp, len_2)`. If `a_dp != b_dp` or either trail failed to reach a DP, return `no_match`.
   - *Pass 2 (align and extract collision):* Reset `a = a_0`, `b = b_0`. If `len_1 > len_2`, advance `a` by `len_1 - len_2` steps; else advance `b` by `len_2 - len_1` steps (at most `L_cap` steps). If `a == b`, return `no_match` (seed hit). Otherwise step `a_next = f(a)` and `b_next = f(b)` together for at most `min(len_1, len_2)` pairs until `a_next == b_next`. Total single-lane scalar evaluations across Pass 1 and Pass 2 are deterministically bounded by `len_1 + len_2 + |len_1 - len_2| + 2 * min(len_1, len_2) = 2*(len_1 + len_2) <= 4 * L_cap`.
   - *Final target verification:* When `a != b` and `a_next == b_next`, execute `H = 2` literal complete 64-byte 7-round unkeyed BLAKE3 compressions (`target_compressions`, priced at `N = 57,668` each) on `M(a) = K || a` and `M(b) = K || b`, confirm `M(a) != M(b)` and identical 256-bit digests, output `(M(a), M(b))`, and `HALT`.

## 4. Exact Memory Footprint Accounting (`memory_log2_bytes = 20`)

Every live object across startup, search, handling, and recovery fits simultaneously inside `1,048,576` B (`1 MiB`), with zero dynamic allocation and zero memory reuse needed between phases:

- DP table (`512` buckets x `128` slots x `8` B = `16,384` aligned 256-bit words): `524288` B.
- Straight-line 2-input step circuit encoding (`45786` gates x `4` B, conservatively retained in RAM): `183144` B.
- Explicit unary NOT encoding (`4099` ops x `4` B, conservatively retained in RAM): `16396` B.
- Bit-sliced working register file (`801` planes x `4` B at `L = 32`): `3204` B.
- Unified lane metadata array `META[0..63]` (`64` x `8` B): `512` B.
- Scalar recovery registers, base seed `S_0`, 128-bit counters, control logic, and 128-byte output messages: `16384` B (conservative upper bound).
- **Total peak memory:** `743928` B `<= 1,048,576` B (`304648` B spare headroom; `memory_log2_bytes = 20`, adding `0` to `normalizedTimeMemoryLog2`).
- **Preprocessing & advice:** `preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0` (startup initialization is fully charged inside `gate-ledger.json`).

## 5. Gate-Ledger Line-by-Line Counts (Exact Cited Specifications)

Every count below is an exact worst-case or program-enforced upper bound valid on every execution and halt path. No sample scaling and no subtraction of cheap categories are used anywhere.

- **LINE_STEP_XOR32**: `10705907548790743886268688924896395264 * 37793` operations of `integer_caps_by_width[32].xor` (`32` gates each; `worst_case` across `N_steps` main-loop steps).
- **LINE_STEP_AND32**: `10705907548790743886268688924896395264 * 6043` operations of `integer_caps_by_width[32].and` (`32` gates each; `worst_case`).
- **LINE_STEP_OR32**: `10705907548790743886268688924896395264 * 1950` operations of `integer_caps_by_width[32].or` (`32` gates each; `worst_case`).
- **LINE_STEP_NOT32**: `10705907548790743886268688924896395264 * 4099` operations of `integer_caps_by_width[32].not` (`0` gates each; `worst_case`).
- **LINE_TIER1_OR32**: `10705907548790743886268688924896395264 * 23` operations of `integer_caps_by_width[32].or` (`32` gates each; 24-bit OR tree on `out[0..23]`, `worst_case`).
- **LINE_TIER1_NOT32**: `10705907548790743886268688924896395264 * 1` operations of `integer_caps_by_width[32].not` (`0` gates each; `worst_case`).
- **LINE_TIER1_NEQ32**: `10705907548790743886268688924896395264 * 1` operations of `integer_caps_by_width[32].not_equal` (`63` gates each; `worst_case`).
- **LINE_TIER1_BRANCH**: `10705907548790743886268688924896395264 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `worst_case`).
- **LINE_INNER_ADD64**: `10705907548790743886268688924896395264 * 1` operations of `integer_caps_by_width[64].add` (`314` gates each; 64-bit inner counter `j += 1`, `worst_case`).
- **LINE_INNER_CMP64**: `10705907548790743886268688924896395264 * 1` operations of `integer_caps_by_width[64].unsigned_compare` (`253` gates each; `j < N_inner`, `worst_case`).
- **LINE_INNER_BRANCH**: `10705907548790743886268688924896395264 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; inner loop branch, `worst_case`).
- **LINE_OUTER_CTRL_K**: `(9285894578262308864 + 1) * 10` non-memory word-RAM operations at `neutral_caps.K` (`6,375` gates each; outer counter add/compare/mask/reset/branches including loop-exit check, `worst_case`).
- **LINE_EPOCH_META_READ**: `131961 * 32` reads of `META[32 + l]` at `addressed_memory_caps.read(width=64, address_bits=6)` (`12,096` gates each; `worst_case`).
- **LINE_EPOCH_CTRL_K**: `131961 * 32 * 16` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; epoch subtraction, compare, branch, `worst_case`).
- **LINE_CUT_META_WRITE**: `1024 * 2` writes (`META[l]`, `META[32 + l]`) at `addressed_memory_caps.write(width=64, address_bits=6)` (`12,414` gates each; executed only after passing `cut_cnt <= C_cuts`, `program_enforced_limit`).
- **LINE_CUT_CTRL_K**: `(1024 + 1) * 4096` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; covers all `C_cuts` restarts plus the single cap-triggering halt entry prefix where `cut_cnt` increments to `C_cuts + 1` or `next_trail_id >= C_trails` triggers `HALT`, `program_enforced_limit`).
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
- **LINE_DP_HANDLER_K**: `(35169 + 1) * 8192` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; covers all `C_dp` DP invocations plus the single cap-triggering halt entry prefix where `dp_cnt` increments to `C_dp + 1`, `verify_cnt > C_verify`, or `next_trail_id >= C_trails` triggers `HALT`, `program_enforced_limit`).
- **LINE_REC_XOR1**: `748015266182673605235174627428270080 * 37793` operations of `integer_caps_by_width[1].xor` (`1` gate each; `<= 4 * L_cap` scalar replay steps for `C_verify = 1`, `program_enforced_limit`).
- **LINE_REC_AND1**: `748015266182673605235174627428270080 * 6043` operations of `integer_caps_by_width[1].and` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_OR1**: `748015266182673605235174627428270080 * 1950` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_NOT1**: `748015266182673605235174627428270080 * 4099` operations of `integer_caps_by_width[1].not` (`0` gates each; `program_enforced_limit`).
- **LINE_REC_DP_OR1**: `748015266182673605235174627428270080 * 112` operations of `integer_caps_by_width[1].or` (`1` gate each; 113-bit scalar DP OR tree per step, `program_enforced_limit`).
- **LINE_REC_DP_EQ1**: `748015266182673605235174627428270080 * 1` operations of `integer_caps_by_width[1].equal` (`1` gate each; scalar DP zero check per step, `program_enforced_limit`).
- **LINE_REC_EQ256**: `748015266182673605235174627428270080 * 2` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; 256-bit state equality checks per step, `program_enforced_limit`).
- **LINE_REC_ADD128**: `748015266182673605235174627428270080 * 2` operations of `integer_caps_by_width[128].add` (`634` gates each; 128-bit step counters up to `L_cap < 2^118`, `program_enforced_limit`).
- **LINE_REC_CMP128**: `1496030532365347210470349254856540164` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; 128-bit loop bound comparisons including the 4 loop-entry/exit checks, `program_enforced_limit`).
- **LINE_REC_BRANCH**: `2992061064730694420940698509713080324` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; loop and termination branches including the 4 loop-entry/exit checks, `program_enforced_limit`).
- **LINE_REC_SETUP_K**: `256` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; seed start computation `S_0 + id_1`, `S_0 + id_2`, 128-bit alignment difference, `a != b` and `M(a) != M(b)` checks, `worst_case`).
- **LINE_STARTUP_TABLE_ZERO**: `16384` aligned table zero-writes at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; `exact`).
- **LINE_STARTUP_META_WRITE**: `64` initial lane metadata writes (`32` `trail_id` + `32` `start_epoch` in `META[0..63]`) at `addressed_memory_caps.write(width=64, address_bits=6)` (`12,414` gates each; `exact`).
- **LINE_STARTUP_AND_OUTPUT_K**: `4096` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; 32 initial seed adds, bit-plane scatter, random seed draw, output packing, `worst_case`).
- **LINE_TARGET_VERIFY_H2**: `2` literal 64-byte 7-round unkeyed BLAKE3 compressions (`target_compressions`, priced at `N = 57,668` gates each, confirming `M(a) != M(b)` and `BLAKE3_7(M(a)) == BLAKE3_7(M(b))`; `program_enforced_limit` via `C_verify = 1`).

## 6. Non-Asymptotic Success Probability Proof (`P_F >= 0.39` under `H1-random-function-model`)

### 6.1 Declared Heuristic `H1-random-function-model`

- **Statement:** On the coarse walk summary consisting of the first repeat index `tau`, whether the repeat occurs on distinct non-seed trails, the shared-suffix distance to the next DP, the count of repeats during the `R_tail` steps after `tau`, the maximum trail length, the total Tier-1 and DP counts, the colliding bucket load, and the presence of any 47-bit false tag match, the fixed target map `f(x) = BLAKE3_7(K || x)` with fresh uniform random base seed `S_0 in {0,1}^256` has total variation distance at most `delta_TV = 0.0005` from an ideal uniformly random function `F: {0,1}^256 -> {0,1}^256`.
- **Evidence & Scope:** Supported empirically at reduced 10-bit output width by `experiment:blake3-r7-dag-and-mask10` (`256` organizer-seeded 96-step walks on actual 64-byte `M(x) = K || x` inputs under full 7-round BLAKE3). Extrapolating from 10-bit masked short walks to full 256-bit `~2^128`-step walks is an unproved cryptanalytic assumption.
- **Score sensitivity:** If `f` suffers a multiplicative collision-hazard deficit `(1 - eps)` relative to an ideal random mapping, restoring `P_F >= 0.39` scales `E` by `1 / sqrt(1 - eps)`, adding `-0.5 * log2(1 - eps)` bits to `time_log2`: `+0.00725` bits at `eps = 0.01`, `+0.03700` bits at `eps = 0.05`, `+0.07600` bits at `eps = 0.10`, and `+0.20752` bits at `eps = 0.25`.

### 6.2 Exact Non-Asymptotic Lower Bound Under Ideal `F: {0,1}^256 -> {0,1}^256`

Sample `F` lazily in step-major order across the `N_steps` parallel 32-lane steps (`E = 32 * N_steps` total evaluations). Let `tau` be the 1-indexed evaluation of the first repeat (either `F(x_b) = F(x_a)` for an earlier output or `F(x_b) = S_0 + id` for any `id < C_trails`). Before `tau`, every output is strictly independent and uniform on `{0,1}^256`. Define the sufficient success event `G` as: (1) `tau <= M_0 = L * (N_steps - R_tail)`; and none of the following bad events occur:

1. **First repeat lower bound (`tau <= M_0`):** Using `1 - x <= exp(-x)` for all `x >= 0`, `Pr[tau > M_0] = prod_{i=0}^{M_0 - 1} (1 - i / 2^256) <= exp(-M_0 * (M_0 - 1) / 2^257)`, hence `Pr[tau <= M_0] >= 0.392250000000`.
2. **Tail DP miss (`F_tail_dp`):** Conditioned on `tau <= M_0`, the repeated state `u` is uniformly distributed among the `<= M_0` earlier states; along its successor chain without a second repeat, the probability that `R_tail` steps fail to hit a DP is `(1 - theta)^R_tail <= exp(-theta * R_tail) = exp(-9) <= 1.234098040867e-4`.
3. **Second repeat on colliding tail (`F_tail_2nd`):** Probability that any of the `<= R_tail` successor steps from `u` hits one of the `<= M_0` earlier states is at most `M_0 * R_tail / 2^256 <= 2.741060426392e-4`.
4. **Two non-fresh repeats on other lanes during tail (`F_other_2rep`):** During the `<= R_tail` parallel steps after `tau`, the remaining `L - 1 = 31` lanes perform at most `31 * R_tail` evaluations; the probability that two or more of them hit any of the `<= E` visited states is at most `((31 * R_tail * E) / 2^256)^2 / 2 <= 3.674062881926e-5`. Outside `F_other_2rep`, at most `2` lanes (the colliding lane plus at most `1` other lane, totaling at most `2 * R_tail` steps) ever traverse non-fresh states before the colliding DP is recorded, contributing at most `2` non-fresh DPs and at most `2 * R_tail` non-fresh Tier-1 hits.
5. **Any trail cut (`F_cut`):** Across all `<= C_trails = 36225` started trails, by union bound `Pr[F_cut] <= C_trails * (1 - theta)^L_max <= C_trails * exp(-18) <= 5.517060162522e-4`. Outside `F_cut`, zero trails are cut, every trail terminates at a DP within `< L_max` steps, and `cut_cnt = 0 <= C_cuts`.
6. **Same-trail repeat (`F_same`):** At step `b <= M_0`, the current active trail contains at most `L_cap` earlier states, so `Pr[F_same] <= sum_{b=1}^{M_0} (b / 2^256) * (L_cap / b) = M_0 * L_cap / 2^256 <= 5.484500245515e-4`.
7. **Seed hit (`F_seed`):** Landing on any of the `<= C_trails` starting states `S_0 + id` has probability `<= M_0 * C_trails / 2^256 <= 1.062416933856e-34`.
8. **DP cap overflow (`F_dp_ovf`):** Outside `F_other_2rep`, total DPs up to the colliding DP are stochastically dominated by `2 + Binomial(E, theta)`. By exact Chernoff bound, `Pr[Binomial(E, theta) >= C_dp - 2] <= 2.969630962462e-31`. Since `C_trails = L + C_dp + C_cuts`, `next_trail_id` can never overflow before `dp_cnt` or `cut_cnt`.
9. **Tier-1 cap overflow (`F_tier1_ovf`):** Outside `F_other_2rep`, total Tier-1 hits up to the colliding DP are stochastically dominated by `2 * R_tail + Binomial(E, 2^-24)`. By exact Chernoff bound, `Pr[Binomial(E, 2^-24) >= C_tier1 - 2 * R_tail] <= 1.000000000000e-60`.
10. **Bucket overflow (`F_bkt_ovf`):** Conditioned on the colliding DP's 9-bit bucket `b*`, at most `C_dp` other DPs hash independently into `512` buckets (with at most `2` non-fresh DPs outside `F_other_2rep`). By exact Chernoff bound, `Pr[Binomial(C_dp, 1/512) >= WAYS - 2 = 126] <= 4.685785841528e-9`.
11. **False 47-bit tag match (`F_false_tag`):** Across at most `C_dp * WAYS = 4501632` slot tag comparisons before the true match, each independent non-matching slot agrees on 47 tag bits with probability `2^-47`; by union bound `Pr[F_false_tag] <= C_dp * WAYS * 2^-47 <= 3.198601916665e-8`. Outside `F_false_tag`, `C_verify = 1` is untouched until the true colliding DP arrives, and Direct Trail Replay Recovery deterministically extracts `(M(a), M(b))` in `<= 4 * L_cap` steps and verifies `BLAKE3_7(M(a)) == BLAKE3_7(M(b))`.

Summing all ten ideal failure upper bounds plus `delta_TV = 0.0005` under `H1-random-function-model` gives:

- Total failure upper bound: `p_err_ub <= 0.002034449188`.
- **Certified collision success probability:** `P_F >= 0.392250000000 - 0.002034449188 = 0.390215550812 > 0.39`.
