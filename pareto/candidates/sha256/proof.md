# Full 64-Round SHA-256 Ordinary Collision under `collision-gates-v3`: Zero-Advice Fixed-Zero-Block-1 `95,520`-Gate Bit-Sliced Circuit, 256x128 Bucketed DP Table (`memory_log2_bytes = 20`), and Direct Trail Replay

## 1. Target, Message Domain, and Honest Framing

- **Target profile:** `sha256-r64-prefix-v1` (complete FIPS 180-4 64-round SHA-256 from standard IV, full padding, feed-forward, complete 256-bit digest, `ordinary-collision`).
- **Cost model & scoring policy:** `collision-gates-v3` under `hashsmash-gate-tm-v3` (`D = 107,216` canonical gates per complete 32-byte 64-round SHA-256 hash; numerator compression price `N = 115,276` per arbitrary 64-round SHA-256 compression; 1 MiB memory floor `2^20 = 1,048,576` B).
- **Honest framing:** This is a generic birthday / distinguished-point collision algorithm (no differential or algebraic cryptanalysis of the 64 rounds) achieving a self-contained `collision-gates-v3` total-work bound strictly inside `1 MiB` (`memory_log2_bytes = 20`, zero memory penalty) with zero search and zero nonuniform advice (`nonuniform_advice_log2_bytes = 0`). No full-width collision witness is produced. The schema field `baseline_improved = "sha256-r64-nominal-v2"` is organizer metadata identifying the nominal reference, not a claim of beating a qualified cryptanalytic baseline.
- **Zero-advice 128-byte two-block injective domain:** Fix Block 1 to the public all-zero block `M_1 = 0^64` (64 zero bytes), yielding `IV_2 = Compress_64(IV, 0^64) = (0xda5698be, 0x17b9b469, 0x62335799, 0x779fbeca, 0x8ce5d491, 0xc0d26243, 0xbafef9ea, 0x1837a9d8)` via 1 literal compression at startup. Solve the unique 8-step algebraic inversion for Block-2 prefix `W[0..7] = (0xd046554c, 0x2b851847, 0x727bd770, 0x9b5b9be7, 0xf00f7c41, 0x3e327235, 0x7bb03035, 0x7a8d086d)` so that Rounds `0..7` drive the 8-word working state deterministically to `S_8 = (0, 0, 0, 0, 0, 0, 0, 0)`. For any `x in {0,1}^256` (eight 32-bit big-endian words `W[8..15]`), define the 128-byte message `M(x) = 0^64 || W[0..7] || x`. FIPS 180-4 padding appends the identical Block 3 `PAD3 = (0x80000000, 0, ..., 0, 1024)` to every 128-byte message. Define the fixed walk map `f(x) = RawComp_64(IV_2, W[0..7] || x)` (the 256-bit state `(a_64, ..., h_64)` immediately before the `+ IV_2` feed-forward). Because `IV_2` and `PAD3` are fixed, `f(x) = f(y)` with `x != y` implies `IV_3(x) = IV_2 + f(x) = IV_2 + f(y) = IV_3(y)` and therefore `SHA256_64(M(x)) = Compress_64(IV_3(x), PAD3) = Compress_64(IV_3(y), PAD3) = SHA256_64(M(y))` with distinct 128-byte messages `M(x) != M(y)`.

## 2. Exact `95,520`-Gate Straight-Line Boolean Step Circuit (`RawComp_64(IV_2, W[0..7] || x)`)

Because `IV_2` and `W[0..7]` are deterministic constants derived at startup (`1` compression + `8` modular inversions, zero search, zero advice) and drive `S_8 = (0, 0, 0, 0, 0, 0, 0, 0)`, Rounds `0..7` require `0` gates in the walk step. In Rounds `8..63` and message schedule `W[16..63]`, the circuit uses: (i) carry-save adder (CSA) trees with 1-AND full adders (`5` gates/bit) followed by ripple-carry adders (`154` gates); (ii) `Ch(e, f, g) = g ^ (e & (f ^ g))` (`96` gates/round); (iii) `Maj(a, b, c) = b ^ ((a ^ b) & (b ^ c))` reusing `a_i ^ b_i` from Round `i` as `b_{i+1} ^ c_{i+1}` in Round `i + 1` (saving `32` XORs/round across Rounds `9..63`); (iv) exact constant propagation and De Morgan `(~u)&(~v) = ~(u|v)` reductions; and (v) omission of the constant `+ IV_2` feed-forward.

The deterministic circuit builder exhibited verbatim in `experiments/sha256_r64_exp.py` (SHA-256 `f46a4cf67feaecc5a902781836f0dea8daaa296c8b14a6c429358ef9e625813c`) builds this straight-line DAG, verifies 32-lane bit-sliced equivalence against independent `compress64_raw` and complete 3-block `hashlib.sha256(0^64 || W[0..7] || x)`, and yields the exact live gate and register census:

- **EXACT_STEP_XOR**: `76206` two-input XOR gates per evaluation.
- **EXACT_STEP_AND**: `14283` two-input AND gates per evaluation.
- **EXACT_STEP_OR**: `5031` two-input OR gates per evaluation.
- **EXACT_STEP_NOT**: `9768` unary NOT operations per evaluation (cap `0` in `integer_caps_by_width`).
- **EXACT_STEP_TOTAL**: `95520` two-input Boolean gates per evaluation (`76206 + 14283 + 5031`), with exact linear-scan peak register file `PEAK_REGS = 1986` bit-planes.

The straight-line step circuit executes directly as a fixed-sequence unrolled register circuit with fixed register operands and unconditional writes to fixed destinations (no dynamic code ROM, no program counter fetch, no indirect addressing). At parallel bit-sliced width `L = 32`, each gate executes as a 32-bit bitwise op (`integer_caps_by_width[32]`: `xor = and = or = 32`, `not = 0`), costing `32 * 95,520 = 3,056,640` gates per 32-lane step (`95,520` gates/eval). In recovery, the same fixed straight-line DAG runs at scalar width `1` (`integer_caps_by_width[1]`: `xor = and = or = 1`, `not = 0`), costing `95,520` gates per single-lane step.

## 3. Complete Algorithm, Hard Program-Enforced Limits, and Data Structures

### 3.1 Exact Parameters and Hard Caps

- Parallel lanes: `L = 32`.
- Distinguished-point predicate `DP(y)`: lowest `d = 114` bits of `y` are zero (`theta = 2^(-114)`).
- Tier-1 prefilter `T1(y)`: lowest `k_1 = 24` bits of `y` are zero (`2^(-24)`).
- Inner loop length per epoch: `N_inner = 2^60 = 1152921504606846976` (fits in `uint64`).
- Outer loop count: `N_outer = 9367953460119031808` (`< 2^64`, fits in `uint64`).
- Total parallel 32-lane steps: `N_steps = N_outer * N_inner = 10800514998327352399685170284732612608`.
- Total main-walk evaluations: `E = L * N_steps = 345616479946475276789925449111443603456`.
- Tail reserve (for analysis): `R_tail = 8 * 2^114 = 166153499473114484112975882535043072`, giving prefix budget `M_0 = L * (N_steps - R_tail) = 340299567963335613298310220870322225152`.
- Trail cut threshold: `L_max = 17 * 2^114 = 353076186380368278740073750386966528` (`E_max_epochs = L_max / 2^60 = 306244774661193728`, fits in `uint64`). Cuts are checked every `2^47` outer epochs (`= 2^107` parallel steps), for `N_cut_epochs = ceil(N_outer / 2^47) = 66564` epoch checks. Thus every trail has hard program-enforced maximum length `L_cap = L_max + 2^107 = 353238445657197492103465328397254656` (`< 2^119`, fits in `uint128`).
- Hard program-enforced Tier-1 handler cap: `C_tier1 = 332327702295482277455157246782688150` (`= 2 * R_tail + floor(1.005 * E / 2^24) + 1000 < 2^119`, fits in `uint128`).
- Hard program-enforced DP handler cap: `C_dp = 18172` (`< 2^16`).
- Hard program-enforced trail-cut cap: `C_cuts = 1024` (`< 2^16`).
- Hard program-enforced started-trail cap: `C_trails = L + C_dp + C_cuts = 19228` (`< 65,536`, fits in 16 bits).
- Hard program-enforced collision-recovery cap: `C_verify = 1`.
- Unified lane metadata array `META[0..63]` (`64 = 2^6` 64-bit words = `512` B; `address_bits = 6`, `width = 64`): `META[l] = trail_id[l]` and `META[32 + l] = start_epoch[l]` for `l in 0..31`.
- DP table geometry: `BUCKETS = 256` buckets x `WAYS = 128` 64-bit slots/bucket = `32,768` slots = `262,144` B = `8,192 = 2^13` aligned 256-bit words (`address_bits = 13`, `width = 256`). Bucket `bkt in 0..255` occupies the 32 aligned 256-bit words at indices `(bkt << 5) | w` (`w = 0..31`, strictly in `0..8,191`). Each 256-bit word holds four 64-bit slots at fixed bit offsets `0, 64, 128, 192`; each 64-bit slot stores `(occupied:1 | trail_id:16 | tag:47)` where `bkt = (y >> 114) & 0xFF` (8 bits) and `tag = (y >> 122) & (2^47 - 1)` (47 bits, disjoint from the 114 zero bits and 8 bucket bits, `114 + 8 + 47 = 169 <= 256`).

### 3.2 Exact Algorithm Execution and Hard Halts

1. **Startup (deterministic prefix derivation, zero search, zero nonuniform advice):** Compute `IV_2 = Compress_64(IV, 0^64)` (`1` literal 64-round SHA-256 compression, charged in `target_compressions`) and compute `W[0..7]` in 8 deterministic modular inversion rounds (`< 256` word-RAM ops, charged inside `startup_and_output_K`). Draw one fresh uniform 256-bit base seed `S_0` (`independent-uniform-random256`, 0 gates). Zero-initialize all `8,192` aligned 256-bit words of the DP table (`8,192` calls to `addressed_memory_caps.write(width=256, address_bits=13)`). For `l = 0..31`, initialize lane `l` to `(S_0 + l) mod 2^256`, scatter its 256 bits into bit `l` of the 256 fixed input planes, and write `META[l] = l` and `META[32 + l] = 0` (`64` calls to `addressed_memory_caps.write(width=64, address_bits=6)`). Set `next_trail_id = 32`, 128-bit `tier1_cnt = 0`, `dp_cnt = 0`, `cut_cnt = 0`, `verify_cnt = 0`.
2. **Main Nested Loop (`outer = 0 .. N_outer - 1`, `j = 0 .. N_inner - 1`):** Execute the fixed straight-line 32-lane `95,520`-gate step circuit on the `1,986` fixed 32-bit bit-plane registers (`76,206` `xor[32]`, `14,283` `and[32]`, `5,031` `or[32]`, `9,768` `not[32]`), evaluate the 24-bit Tier-1 prefilter (`23` `or[32]`, `1` `not[32]`, `1` `not_equal[32]`, `1` `conditional-branch256`), and step the 64-bit inner counter `j` (`add[64]`, `unsigned_compare[64]`, `conditional-branch256`). Every `N_inner = 2^60` steps, update `outer`, reset `j = 0`, and test `(outer & (2^47 - 1)) == 0` (`<= 10` non-memory ops at `neutral_caps.K`).
3. **Epoch Trail-Cut Check (`N_cut_epochs` times):** For `l = 0..31`, read `META[32 + l]` (`addressed_memory_caps.read(width=64, address_bits=6)`) and test `(outer - start_epoch[l]) >= E_max_epochs`. On cut: increment `cut_cnt`; if `cut_cnt > C_cuts` or `next_trail_id >= C_trails`, `HALT`; else restart lane `l` from `(S_0 + next_trail_id) mod 2^256`, scatter into fixed planes, write `META[l]` and `META[32 + l]` (`2` calls to `addressed_memory_caps.write(width=64, address_bits=6)`), and increment `next_trail_id`.
4. **Tier-1 Handler (hard-capped at `C_tier1` entries):** Increment 128-bit `tier1_cnt` (`add[128]`), compare `tier1_cnt > C_tier1` (`unsigned_compare[128]`), `HALT` if exceeded (`conditional-branch256`). Compute remaining `90` `or[32]` gates (`out[24..113]`), `not[32]`, `not_equal[32]`, and branch (`conditional-branch256`) to the DP handler.
5. **DP Handler (hard-capped at `C_dp` entries):** Scan `l = 0..31`; on each hitting lane increment `dp_cnt` (`HALT` if `dp_cnt > C_dp`), extract lane `l`'s 256-bit state `y` from fixed output planes via variable shifts/masks, read `cur_id = META[l]` (`2` conservative reads at `width=64, address_bits=6`), compute `bkt = (y >> 114) & 0xFF` and `tag = (y >> 122) & (2^47 - 1)`, and read all `32` aligned 256-bit words `(bkt << 5) | w` (`w = 0..31`) via `32` calls to `addressed_memory_caps.read(width=256, address_bits=13)`. Scan all `128` 64-bit slots from fixed bit offsets `0, 64, 128, 192` in fixed registers:
   - If an occupied slot matches `tag` with `slot_id != cur_id`: increment `verify_cnt`; if `verify_cnt > C_verify`, `HALT`; else invoke Direct Trail Replay Recovery on `(slot_id, cur_id)`. On verified collision, output `(M(a), M(b))` and `HALT`.
   - Else if an empty slot exists in bucket `bkt`, merge `(1, cur_id, tag)` into its 256-bit word and write back via `1` call to `addressed_memory_caps.write(width=256, address_bits=13)`.
   - Restart lane `l` from `(S_0 + next_trail_id) mod 2^256` (`HALT` if `next_trail_id >= C_trails`), scatter into fixed planes, write `META[l]` and `META[32 + l]` (`2` calls to `addressed_memory_caps.write(width=64, address_bits=6)`), and increment `next_trail_id`. All non-memory ops in the DP handler are conservatively bounded by `8,192` ops at `neutral_caps.K`.
6. **Direct Trail Replay Recovery (hard-capped at `C_verify = 1`):** Given `(id_1, id_2)` (`id_1 != id_2`), set `a_0 = (S_0 + id_1) mod 2^256`, `b_0 = (S_0 + id_2) mod 2^256`. Pass 1 measures `len_1, len_2 <= L_cap` via the width-1 scalar `95,520`-gate step circuit (`113` `or[1]` + `1` `equal[1]` DP check, 128-bit step counters). Pass 2 aligns by `|len_1 - len_2|` and walks `a, b` together until `f(a) == f(b)` (`<= 4 * L_cap` total scalar evaluations). On `a != b` and `f(a) == f(b)`, verify the complete 3-block 128-byte SHA-256 digests of `M(a)` and `M(b)` using `6` literal 64-round SHA-256 compressions (`2` messages x `3` padded blocks, making `H = 1 + 6 = 7` total `target_compressions` at `N = 115,276` each), confirm `M(a) != M(b)` and identical 256-bit digests, output `(M(a), M(b))`, and `HALT`.

## 4. Exact Memory Footprint Accounting (`memory_log2_bytes = 20`)

Every live object across startup, search, handling, and recovery fits simultaneously inside `1,048,576` B (`1 MiB`):

- DP table (`256` buckets x `128` slots x `8` B = `8,192` aligned 256-bit words): `262144` B.
- Straight-line 2-input step circuit encoding (`95520` gates x `4` B, conservatively retained in RAM): `382080` B.
- Explicit unary NOT encoding (`9768` ops x `4` B, conservatively retained in RAM): `39072` B.
- Bit-sliced working register file (`1986` planes x `4` B at `L = 32`): `7944` B.
- Unified lane metadata array `META[0..63]` (`64` x `8` B): `512` B.
- Scalar recovery registers, `S_0`, `IV_2`, `W[0..7]`, 128-bit counters, control logic, and 256-byte output messages: `16384` B (conservative upper bound).
- **Total peak memory:** `708136` B `<= 1,048,576` B (`340440` B spare headroom; `memory_log2_bytes = 20`, adding `0` to `normalizedTimeMemoryLog2`).
- **Preprocessing & advice:** `preprocessing_log2 = 1` (conservatively bounding the single startup compression `IV_2 = Compress_64(IV, 0^64)` plus 8 deterministic inversion steps, all charged inside `gate-ledger.json`), `nonuniform_advice_log2_bytes = 0`.

## 5. Gate-Ledger Line-by-Line Counts (Exact Cited Specifications)

Every count below is an exact worst-case or program-enforced upper bound valid on every execution and halt path. No sample scaling and no subtraction of cheap categories are used anywhere.

- **LINE_STEP_XOR32**: `10800514998327352399685170284732612608 * 76206` operations of `integer_caps_by_width[32].xor` (`32` gates each; `worst_case`).
- **LINE_STEP_AND32**: `10800514998327352399685170284732612608 * 14283` operations of `integer_caps_by_width[32].and` (`32` gates each; `worst_case`).
- **LINE_STEP_OR32**: `10800514998327352399685170284732612608 * 5031` operations of `integer_caps_by_width[32].or` (`32` gates each; `worst_case`).
- **LINE_STEP_NOT32**: `10800514998327352399685170284732612608 * 9768` operations of `integer_caps_by_width[32].not` (`0` gates each; `worst_case`).
- **LINE_TIER1_OR32**: `10800514998327352399685170284732612608 * 23` operations of `integer_caps_by_width[32].or` (`32` gates each; 24-bit OR tree on `out[0..23]`, `worst_case`).
- **LINE_TIER1_NOT32**: `10800514998327352399685170284732612608 * 1` operations of `integer_caps_by_width[32].not` (`0` gates each; `worst_case`).
- **LINE_TIER1_NEQ32**: `10800514998327352399685170284732612608 * 1` operations of `integer_caps_by_width[32].not_equal` (`63` gates each; `worst_case`).
- **LINE_TIER1_BRANCH**: `10800514998327352399685170284732612608 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `worst_case`).
- **LINE_INNER_ADD64**: `10800514998327352399685170284732612608 * 1` operations of `integer_caps_by_width[64].add` (`314` gates each; 64-bit inner counter `j += 1`, `worst_case`).
- **LINE_INNER_CMP64**: `10800514998327352399685170284732612608 * 1` operations of `integer_caps_by_width[64].unsigned_compare` (`253` gates each; `j < N_inner`, `worst_case`).
- **LINE_INNER_BRANCH**: `10800514998327352399685170284732612608 * 1` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; inner loop branch, `worst_case`).
- **LINE_OUTER_CTRL_K**: `(9367953460119031808 + 1) * 10` non-memory word-RAM operations at `neutral_caps.K` (`6,375` gates each; outer counter add/compare/mask/reset/branches including loop-exit check, `worst_case`).
- **LINE_EPOCH_META_READ**: `66564 * 32` reads of `META[32 + l]` at `addressed_memory_caps.read(width=64, address_bits=6)` (`12,096` gates each; `worst_case`).
- **LINE_EPOCH_CTRL_K**: `66564 * 32 * 16` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; `worst_case`).
- **LINE_CUT_META_WRITE**: `1024 * 2` writes (`META[l]`, `META[32 + l]`) at `addressed_memory_caps.write(width=64, address_bits=6)` (`12,414` gates each; executed only after passing `cut_cnt <= C_cuts`, `program_enforced_limit`).
- **LINE_CUT_CTRL_K**: `(1024 + 1) * 4096` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; covers all `C_cuts` restarts plus the single cap-triggering halt entry prefix where `cut_cnt` increments to `C_cuts + 1` or `next_trail_id >= C_trails` triggers `HALT`, `program_enforced_limit`).
- **LINE_T1_HANDLER_OR32**: `332327702295482277455157246782688150 * 90` operations of `integer_caps_by_width[32].or` (`32` gates each; remaining 90 bits `out[24..113]`, executed only after passing `tier1_cnt <= C_tier1`, `program_enforced_limit`).
- **LINE_T1_HANDLER_NOT32**: `332327702295482277455157246782688150 * 1` operations of `integer_caps_by_width[32].not` (`0` gates each; executed only after cap check, `program_enforced_limit`).
- **LINE_T1_HANDLER_NEQ32**: `332327702295482277455157246782688150 * 1` operations of `integer_caps_by_width[32].not_equal` (`63` gates each; executed only after cap check, `program_enforced_limit`).
- **LINE_T1_HANDLER_ADD128**: `332327702295482277455157246782688151` operations of `integer_caps_by_width[128].add` (`634` gates each; 128-bit `tier1_cnt += 1` across `C_tier1` accepted entries plus the single `(C_tier1 + 1)`-th cap-triggering halt entry, `program_enforced_limit`).
- **LINE_T1_HANDLER_CMP128**: `332327702295482277455157246782688151` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; 128-bit `tier1_cnt > C_tier1` across `C_tier1` accepted entries plus the single cap-triggering halt entry, `program_enforced_limit`).
- **LINE_T1_HANDLER_BRANCH**: `664655404590964554910314493565376301` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `2` branches per accepted entry plus `1` cap-halt branch on the `(C_tier1 + 1)`-th entry, `program_enforced_limit`).
- **LINE_DP_TABLE_READ**: `18172 * 32` aligned bucket word reads at `addressed_memory_caps.read(width=256, address_bits=13)` (`6,290,688` gates each; executed only after passing `dp_cnt <= C_dp`, `program_enforced_limit`).
- **LINE_DP_TABLE_WRITE**: `18172 * 1` aligned table word writes at `addressed_memory_caps.write(width=256, address_bits=13)` (`6,307,838` gates each; executed only after passing `dp_cnt <= C_dp`, `program_enforced_limit`).
- **LINE_DP_META_READ**: `18172 * 2` lane metadata reads at `addressed_memory_caps.read(width=64, address_bits=6)` (`12,096` gates each; executed only after passing `dp_cnt <= C_dp`, `program_enforced_limit`).
- **LINE_DP_META_WRITE**: `18172 * 2` lane metadata writes at `addressed_memory_caps.write(width=64, address_bits=6)` (`12,414` gates each; executed only after passing `dp_cnt <= C_dp`, `program_enforced_limit`).
- **LINE_DP_HANDLER_K**: `(18172 + 1) * 8192` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; covers all `C_dp` DP invocations plus the single cap-triggering halt entry prefix where `dp_cnt` increments to `C_dp + 1`, `verify_cnt > C_verify`, or `next_trail_id >= C_trails` triggers `HALT`, `program_enforced_limit`).
- **LINE_REC_XOR1**: `1412953782628789968413861313589018624 * 76206` operations of `integer_caps_by_width[1].xor` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_AND1**: `1412953782628789968413861313589018624 * 14283` operations of `integer_caps_by_width[1].and` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_OR1**: `1412953782628789968413861313589018624 * 5031` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_NOT1**: `1412953782628789968413861313589018624 * 9768` operations of `integer_caps_by_width[1].not` (`0` gates each; `program_enforced_limit`).
- **LINE_REC_DP_OR1**: `1412953782628789968413861313589018624 * 113` operations of `integer_caps_by_width[1].or` (`1` gate each; 114-bit scalar DP OR tree, `program_enforced_limit`).
- **LINE_REC_DP_EQ1**: `1412953782628789968413861313589018624 * 1` operations of `integer_caps_by_width[1].equal` (`1` gate each; `program_enforced_limit`).
- **LINE_REC_EQ256**: `1412953782628789968413861313589018624 * 2` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; `program_enforced_limit`).
- **LINE_REC_ADD128**: `1412953782628789968413861313589018624 * 2` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_REC_CMP128**: `2825907565257579936827722627178037252` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; including 4 loop-entry/exit checks, `program_enforced_limit`).
- **LINE_REC_BRANCH**: `5651815130515159873655445254356074500` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; including 4 loop-entry/exit checks, `program_enforced_limit`).
- **LINE_REC_SETUP_K**: `256` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; `worst_case`).
- **LINE_STARTUP_TABLE_ZERO**: `8192` aligned table zero-writes at `addressed_memory_caps.write(width=256, address_bits=13)` (`6,307,838` gates each; `exact`).
- **LINE_STARTUP_META_WRITE**: `64` initial lane metadata writes (`META[0..63]`) at `addressed_memory_caps.write(width=64, address_bits=6)` (`12,414` gates each; `exact`).
- **LINE_STARTUP_AND_OUTPUT_K**: `4096` non-memory word-RAM ops at `neutral_caps.K` (`6,375` gates each; 8-step `W[0..7]` inversion, 32 initial seed adds, bit-plane scatter, random seed draw, output packing, `worst_case`).
- **LINE_TARGET_VERIFY_H7**: `7` literal 64-round SHA-256 compressions (`target_compressions`, priced at `N = 115,276` gates each: `1` startup `Compress_64(IV, 0^64)` + `6` final verification compressions for complete 3-block 128-byte messages `M(a)` and `M(b)`; `program_enforced_limit` via `C_verify = 1`).

## 6. Non-Asymptotic Success Probability Proof (`P_F >= 0.39` under `H1-random-function-model`)

### 6.1 Declared Heuristic `H1-random-function-model`

- **Statement:** Under fresh uniform random 256-bit base seed `S_0`, the fixed target map `f(x) = RawComp_64(IV_2, W[0..7] || x)` has total variation distance at most `delta_TV = 0.0005` from an ideal uniformly random function `F: {0,1}^256 -> {0,1}^256` on the coarse walk summary (first repeat timing, non-seed cross-trail repeat, post-repeat DP tail distance, other-lane tail repeats, trail lengths, Tier-1/DP counts, colliding bucket load, and 47-bit false tag matches).
- **Evidence & Scope:** Supported empirically at reduced 10-bit output width by `experiment:sha256-r64-dag-and-mask10` (`256` organizer-seeded 96-step walks on actual 128-byte `M(x) = 0^64 || W[0..7] || x` messages under complete 64-round SHA-256). Extrapolating from 10-bit masked short walks to full 256-bit `~2^128`-step walks is an unproved cryptanalytic assumption.
- **Score sensitivity:** Multiplicative collision-hazard deficit `(1 - eps)` adds `-0.5 * log2(1 - eps)` bits to `time_log2`: `+0.00725` bits (`eps = 0.01`), `+0.03700` bits (`eps = 0.05`), `+0.07600` bits (`eps = 0.10`), `+0.20752` bits (`eps = 0.25`).

### 6.2 Exact Non-Asymptotic Lower Bound Under Ideal `F: {0,1}^256 -> {0,1}^256`

Sampling `F` lazily in step-major order across `E = 32 * N_steps` evaluations with `M_0 = 32 * (N_steps - R_tail)`, `theta = 2^(-114)`, `R_tail = 8 * 2^114`, `L_max = 17 * 2^114`, `L_cap = L_max + 2^107`, and `BUCKETS = 256, WAYS = 128` gives:

1. First repeat lower bound (`tau <= M_0`): `Pr[tau <= M_0] >= 1 - exp(-M_0*(M_0 - 1)/2^257) >= 0.393500000000`.
2. Tail DP miss (`F_tail_dp`): `Pr[F_tail_dp] <= exp(-8) <= 3.354626279025e-4`.
3. Second repeat on colliding tail (`F_tail_2nd`): `Pr[F_tail_2nd] <= M_0 * R_tail / 2^256 <= 4.883059322854e-4`.
4. Two non-fresh repeats on other lanes during tail (`F_other_2rep`): `Pr[F_other_2rep] <= ((31 * R_tail * E) / 2^256)^2 / 2 <= 1.181798631488e-4`. Outside `F_other_2rep`, at most `2` lanes (`<= 2 * R_tail` steps) ever traverse non-fresh states before the colliding DP is recorded.
5. Any trail cut (`F_cut`): `Pr[F_cut] <= C_trails * exp(-17) <= 7.960272245680e-4`.
6. Same-trail repeat (`F_same`): `Pr[F_same] <= M_0 * L_cap / 2^256 <= 1.038126967368e-3`.
7. Seed hit (`F_seed`): `Pr[F_seed] <= M_0 * C_trails / 2^256 <= 5.650886978461e-35`.
8. DP cap overflow (`F_dp_ovf`): `Pr[Binomial(E, theta) >= C_dp - 2] <= 2.401320103349e-30`.
9. Tier-1 cap overflow (`F_tier1_ovf`): `Pr[Binomial(E, 2^-24) >= C_tier1 - 2 * R_tail] <= 1.000000000000e-60`.
10. Bucket overflow (`F_bkt_ovf`): `Pr[Binomial(C_dp, 1/256) >= WAYS - 2 = 126] <= 2.860587111232e-8`.
11. False 47-bit tag match (`F_false_tag`): `Pr[F_false_tag] <= C_dp * WAYS * 2^-47 <= 1.652733772062e-8`.

Summing all ideal failure upper bounds plus `delta_TV = 0.0005` under `H1-random-function-model`:

- Total failure upper bound: `p_err_ub <= 0.003276147748`.
- **Certified collision success probability:** `P_F >= 0.393500000000 - 0.003276147748 = 0.390223852252 > 0.39`.
