# 3-Round BLAKE3 Ordinary Collision under `collision-gates-v3`: Zero-Advice `16,530`-Gate `OptDag` MDFA Circuit (`m[0..7] = [0xC0000000, 0xC0000001, 0xC0000001, 0xC0000000, 0xC0000001, 0xC0000001, 0xE0000001, 0xC0000001]`), `K = 64` Bitslicing, and Zero-Overwrite Flat Sorted `65,536`-Entry DP Array (`memory_log2_bytes = 20`)

## 1. Target, Message Domain, and Honest Framing

- **Target profile:** `blake3-r3-prefix-v1` (3-round prefix unkeyed BLAKE3, standard IV, counter `0`, `block_len = 64`, `flags = CHUNK_START | CHUNK_END | ROOT = 11`, complete 256-bit digest `v[0..7] ^ v[8..15]`, `ordinary-collision`).
- **Cost model & scoring policy:** `collision-gates-v3` under `hashsmash-gate-tm-v3` (`D = 20,308` canonical gates/hash; numerator compression price `N = 24,004` gates/compression; 1 MiB memory floor `2^20 = 1,048,576` B).
- **Honest framing:** This is a generic birthday / distinguished-point collision algorithm enhanced with exact single-block Round-0 column-half-round constant specialization, `OptDag` Modified Double Full Adder (`MDFA` / `MDFA_c0` / `MDFA_c1` / Stockmeyer `PFA`) token-pair bit-column compression (`m[0..7] = [0xC0000000, 0xC0000001, 0xC0000001, 0xC0000000, 0xC0000001, 0xC0000001, 0xE0000001, 0xC0000001]`), `K = 64` parallel bitslicing (`integer_caps_by_width[64]`), and a zero-overwrite flat append-only `uint64_t[65536]` DP array sorted by deterministic in-place Heapsort (no differential or collision-finding cryptanalysis across all 3 rounds), achieving a self-contained `collision-gates-v3` bound strictly inside `1 MiB` (`memory_log2_bytes = 20`, zero memory penalty) with zero search preprocessing and zero nonuniform advice (`preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`). No full-width collision witness is produced. The schema field `baseline_improved = "blake3-r3-nominal-v2"` is organizer metadata identifying the nominal reference, not a claim of beating a qualified cryptanalytic baseline.
- **Zero-advice 64-byte single-block injective domain:** Fix `m[0..7] = [0xC0000000, 0xC0000001, 0xC0000001, 0xC0000000, 0xC0000001, 0xC0000001, 0xE0000001, 0xC0000001]` and set `m[8..15] = x` (`M(x) = [0xC0000000, 0xC0000001, 0xC0000001, 0xC0000000, 0xC0000001, 0xC0000001, 0xE0000001, 0xC0000001] || x`). Unconditionally injective with zero startup compression.

## 2. Exact `16,530`-Gate Straight-Line Boolean Step Circuit (`OptDag`, `M(x) = [0xC0000000, 0xC0000001, 0xC0000001, 0xC0000000, 0xC0000001, 0xC0000001, 0xE0000001, 0xC0000001] || x`)

Round-0 column quarter-rounds (`G0..G3`) collapse identically to constants (`0` gates); Round-0 diagonal quarter-rounds (`G4..G7`) fold initial constant additions and XORs; Rounds `1..2` compress 3-operand additions (`a + b + m`) via 8-gate Modified Double Full Adders (`MDFA`), 6-gate constant variants (`MDFA_c0`/`MDFA_c1`), 4-gate Stockmeyer `PFA` blocks, and bit-column constant folding for `m[0..7] = [0xC0000000, 0xC0000001, 0xC0000001, 0xC0000000, 0xC0000001, 0xC0000001, 0xE0000001, 0xC0000001]` (Appendix B, reducing steady-state 3-operand 32-bit addition from 306 to 277 gates). The complete fixed straight-line gate sequence is statically compiled directly from the closed-form Appendix B equations and supplied as part of the fixed program image (budgeted in RAM at `72536` B; zero runtime synthesis, zero search preprocessing). The independent regression verifier in `experiments/blake3_r3_k64_exp.py` (SHA-256 `5bb138853d26a6963ec7bcda0e7746b8a81f28b74d165ebfdbfd149254915e54`) checks exact 64-lane bit-sliced equivalence and yields:

- **EXACT_STEP_XOR**: `13474` two-input XOR gates per evaluation.
- **EXACT_STEP_AND**: `2251` two-input AND gates per evaluation.
- **EXACT_STEP_OR**: `805` two-input OR gates per evaluation.
- **EXACT_STEP_NOT**: `1597` unary NOT operations per evaluation (cap `0`).
- **EXACT_STEP_TOTAL**: `16530` two-input Boolean gates per evaluation (`13474 + 2251 + 805`, `-3778` gates / `-18.55%` below `D = 20,308`), with exact linear-scan peak register file `PEAK_REGS = 773` bit-planes.

Universal equivalence for all `x in {0,1}^256` holds analytically by exact algebraic identity of every Boolean adder/quarter-round equation (Appendix B); the 64-lane test in `experiments/blake3_r3_k64_exp.py` provides an independent executable regression check. The straight-line step circuit executes directly as a fixed-sequence unrolled register circuit with compile-time fixed register operands and unconditional writes to fixed destinations (no dynamic DAG table, no record fetch, no software decode/interpreter loop, no indirect register addressing, and no runtime construction). At parallel bit-sliced width `K = 64` (`U = 1`, zero unrolling), each gate executes as a 64-bit bitwise op (`integer_caps_by_width[64]`: `xor = and = or = 64`, `not = 0`), costing `64 * 16,530 = 1,057,920` gates per 64-lane step (`16,530` gates/eval). In collision retrace, a separate straight-line width-32 routine computes the exact same map `f(x)` using `120` `add[32]` (`154` gates) and `88` `xor[32]` (`32` gates; `fixed_rotate[32] = 0`).

## 3. Complete Algorithm: `K = 64` Bitsliced Walk, `theta = (15/16) * 2^(-112)` DP Filter, Flat Sorted DP Array, and Width-32 Retrace

### 3.1 Exact Parameters and Hard Caps

- Parallel lanes: `K = 64` (`uint64_t` bit-planes `R_out_0 .. R_out_255`, `U = 1`).
- Stage-1 DP pre-filter (`d_1 = 13`): lowest 13 bits zero (`12` `or[64]` + `1` `not_equal[64]`; hit rate `p_s1 = 1 - (1 - 2^-13)^64 = 0.007782535`).
- Full DP predicate `DP(y)`: lowest 112 bits zero (`y[0..111] == 0`) AND `not(y[112] & y[113] & y[114] & y[115])`, giving exact density `theta = (15/16) * 2^(-112)` and mean trail length `L = 1/theta = (16/15) * 2^112`.
- Inner epoch length: `EPOCH_STEPS = 2^31 = 2147483648` parallel steps (tracked by 32-bit counter `ep_step`).
- Outer epoch count: `N_outer = 2477025741745126295312793600`, total parallel 64-lane steps `N_steps = N_outer * 2^31 = 5319372276072729702879043301199052800`, total main-walk evaluations `E = 64 * N_steps = 340439825668654700984258771276739379200`.
- Trail-cut threshold: `L_max = ceil(20 * L) = 110768999648742983259735897120178176` steps; cut check every `2^44` outer epochs (`= 2^75` parallel steps, `N_cut_checks = 140802611767022` checks), giving hard max length `L_cap = L_max + 2^75 = 110768999648780762191598854281887744` (`< 2^117`, fits in `uint128`).
- Hard program-enforced caps: Stage-1 handler cap `H_max = 41912666751634733688448253555638272`, DP array capacity `R_max = 65536` (`524,288` B flat append-only `uint64_t` array, **zero overwrites**), trail-cut cap `C_cuts = 1024`, started-trail cap `C_trails = 64 + R_max + C_cuts = 66624` (`< 2^17`, fits in 17 bits), collision-verification cap `C_verify = 1`.
- Record encoding (`uint64_t`, exact 64 bits): `rec = (tag47 << 17) | trail_id` where `tag47 = (y >> 116) & ((1 << 47) - 1)` is completely disjoint from the 116-bit DP predicate `y[0..115]` and `trail_id in 0 .. 66623`.
- Lane metadata array `META[0..127]`: `128 = 2^7` aligned 256-bit words (`4,096` B; `width = 256, address_bits = 7`), storing `META[l] = trail_id[l]` and `META[64 + l] = start_step[l]` for `l in 0..63`.
- Flat DP array `DP[0..65535]`: `65,536` `uint64_t` entries packed 4-per-word into `2^14 = 16,384` aligned 256-bit physical words (`524,288` B; `addressed_memory_caps.read`/`write` at `width = 256, address_bits = 14`, with explicit index-to-word/subword lowering `load_DP_u64`/`store_DP_u64` exhibited in Appendix A). Sorted in-place after Phase 1 via deterministic worst-case Heapsort (`<= 87 * R_max` loads + `<= 36 * R_max` read-modify-write stores + `<= 2 * R_max` scan reads = `<= 125 * R_max <= 256 * R_max` reads and `<= 36 * R_max <= 128 * R_max` writes) and adjacent-scanned for equal `tag47` with distinct `trail_id`.

## 4. Exact Memory Footprint Accounting (`memory_log2_bytes = 20`)

- Flat DP array (`65,536 * 8 B`, `2^14` aligned 256-bit words): `524288` B; 1 fixed-sequence unrolled straight-line `K = 64` step register circuit (`16530 * 4 B`, conservatively retained in RAM): `66120` B; explicit unary NOT encoding (`1597 * 4 B`, conservatively retained in RAM): `6388` B; live `uint64_t` bit-planes (`773 * 8 B`): `6184` B; aligned `META[0..127]` (`128 * 32 B`): `4096` B; checkpoint buffer (`512 * 32 B`, `width=256, address_bits=9`): `16384` B; straight-line width-32 retrace routine: `16384` B; control/scalar/scatter/extract/heapsort/outputs: `32768` B.
- **Total peak memory:** `672612` B `<= 1,048,576` B (`375936` B spare headroom; `memory_log2_bytes = 20`).
- **Preprocessing & advice:** `preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`.

## 5. Gate-Ledger Line-by-Line Counts (Exact Cited Specifications)

- **LINE_STEP_XOR64**: `5319372276072729702879043301199052800 * 13474` operations of `integer_caps_by_width[64].xor` (`64` gates each; `program_enforced_limit`).
- **LINE_STEP_AND64**: `5319372276072729702879043301199052800 * 2251` operations of `integer_caps_by_width[64].and` (`64` gates each; `program_enforced_limit`).
- **LINE_STEP_OR64**: `5319372276072729702879043301199052800 * 805` operations of `integer_caps_by_width[64].or` (`64` gates each; `program_enforced_limit`).
- **LINE_STEP_NOT64**: `5319372276072729702879043301199052800 * 1597` operations of `integer_caps_by_width[64].not` (`0` gates each; `program_enforced_limit`).
- **LINE_INNER_S1_OR64**: `5319372276072729702879043301199052800 * 12` operations of `integer_caps_by_width[64].or` (`64` gates each; 13-bit Stage-1 OR tree, `program_enforced_limit`).
- **LINE_INNER_S1_NEQ64**: `5319372276072729702879043301199052800` operations of `integer_caps_by_width[64].not_equal` (`127` gates each; `s1_or != 0xFFFFFFFFFFFFFFFF`, `program_enforced_limit`).
- **LINE_INNER_CTR_ADD32**: `5319372276072729702879043301199052800` operations of `integer_caps_by_width[32].add` (`154` gates each; `ep_step <- add[32](ep_step, 1)`, `program_enforced_limit`).
- **LINE_INNER_CTR_EQ32**: `5319372276072729702879043301199052800` operations of `integer_caps_by_width[32].equal` (`63` gates each; `equal[32](ep_step, EPOCH_STEPS)`, `program_enforced_limit`).
- **LINE_INNER_EXIT_OR1**: `5319372276072729702879043301199052800` operations of `integer_caps_by_width[1].or` (`1` gate each; `or[1](any_s1, ep_done)`, `program_enforced_limit`).
- **LINE_INNER_BRANCH**: `5319372276072729702879043301199052800` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; inner loop exit branch, `program_enforced_limit`).
- **LINE_OUTER_EPOCH_CTRL_K**: `(2477025741745126295312793600 + 1) * 16` non-memory ops at `neutral_caps.K` (`6,375` gates each; outer epoch counter, `cur_step += EPOCH_STEPS`, `ep_done` reset, and `cut_stride` mask check, `worst_case`).
- **LINE_S2_OR64**: `41912666751634733688448253555638272 * 100` operations of `integer_caps_by_width[64].or` (`64` gates each; 99 remaining zero-bit ORs + 1 combine with `top4_all1`, `program_enforced_limit`).
- **LINE_S2_AND64**: `41912666751634733688448253555638272 * 3` operations of `integer_caps_by_width[64].and` (`64` gates each; `top4_all1 = b112 & b113 & b114 & b115`, `program_enforced_limit`).
- **LINE_S2_NOT64**: `41912666751634733688448253555638272` operations of `integer_caps_by_width[64].not` (`0` gates each; `dp_mask = ~full_bad`, `program_enforced_limit`).
- **LINE_S2_NEQ64**: `41912666751634733688448253555638272` operations of `integer_caps_by_width[64].not_equal` (`127` gates each; `dp_mask != 0`, `program_enforced_limit`).
- **LINE_S2_CAP_ADD128**: `41912666751634733688448253555638273` operations of `integer_caps_by_width[128].add` (`634` gates each; `h_cnt <- add[128](h_cnt, 1)`, `program_enforced_limit`).
- **LINE_S2_CAP_CMP128**: `41912666751634733688448253555638273` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `H_max < h_cnt`, `program_enforced_limit`).
- **LINE_S2_BRANCHES**: `167650671960590418244045604848140292` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; all 4 `HANDLE_EXIT` branches: `any_s1` [`<= H_max + N_outer`], `H_max` guard [`<= H_max + 1`], `dp_mask != 0` [`<= H_max`], and `ep_done` [`<= H_max + N_outer`], `program_enforced_limit`).
- **LINE_CUT_META_READ**: `140802611767022 * 64` aligned reads of `META[64 + l]` at `addressed_memory_caps.read(width=256, address_bits=7)` (`97,536` gates each; `worst_case`).
- **LINE_CUT_CTRL_K**: `140802611767022 * 64 * 16 + (1024 + 1) * 4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; periodic age check + unrolled lane restart on cuts, `program_enforced_limit`).
- **LINE_CUT_META_WRITE**: `1024 * 2` aligned writes of `META[l], META[64 + l]` at `addressed_memory_caps.write(width=256, address_bits=7)` (`98,558` gates each; `program_enforced_limit`).
- **LINE_DP_APPEND_READ**: `65536` aligned 256-bit DP word reads (for read-modify-write inside `store_DP_u64`) at `addressed_memory_caps.read(width=256, address_bits=14)` (`12,582,144` gates each; `program_enforced_limit`).
- **LINE_DP_APPEND_WRITE**: `65536` aligned 256-bit DP word writes inside `store_DP_u64` at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; `program_enforced_limit`).
- **LINE_DP_META_READ**: `65536` aligned reads of `META[l]` at `addressed_memory_caps.read(width=256, address_bits=7)` (`97,536` gates each; `program_enforced_limit`).
- **LINE_DP_META_WRITE**: `65536 * 2` aligned writes of `META[l], META[64 + l]` at `addressed_memory_caps.write(width=256, address_bits=7)` (`98,558` gates each; `program_enforced_limit`).
- **LINE_DP_HANDLER_K**: `(65536 + 1) * 4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; `<= R_max + 1` entries into `dp_mask != 0` each scanning 64 lanes `320` ops + `extract_lane` `1,025` + tag/record pack `16` + `store_DP_u64` alignment/mask/merge `9` + `scatter_lane` `1,282` = `2,652 <= 4,096` ops/DP, `program_enforced_limit`).
- **LINE_SORT_DP_READS**: `65536 * 256` aligned 256-bit DP word reads at `addressed_memory_caps.read(width=256, address_bits=14)` (`12,582,144` gates each; worst-case in-place Heapsort `<= 87 * R_max` loads + `<= 36 * R_max` store RMW reads + `<= 2 * R_max` adjacent scan = `125 * R_max <= 256 * R_max`, `worst_case`).
- **LINE_SORT_DP_WRITES**: `65536 * 128` aligned 256-bit DP word writes at `addressed_memory_caps.write(width=256, address_bits=14)` (`12,615,678` gates each; worst-case in-place Heapsort `<= 36 * R_max <= 128 * R_max`, `worst_case`).
- **LINE_SORT_SCAN_CTRL_K**: `65536 * 4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; Heapsort comparisons/indices + `load_DP_u64`/`store_DP_u64` subword alignment/mask/merge ops `<= 1,350 * R_max <= 4,096 * R_max`, `worst_case`).
- **LINE_RETRACE_ADD32**: `228677407478046912372427141016453120 * 120` operations of `integer_caps_by_width[32].add` (`154` gates each; straight-line width-32 3-round BLAKE3 retrace, `program_enforced_limit`).
- **LINE_RETRACE_XOR32**: `228677407478046912372427141016453120 * 88` operations of `integer_caps_by_width[32].xor` (`32` gates each; `fixed_rotate[32] = 0`, `program_enforced_limit`).
- **LINE_RETRACE_DP_OR32**: `228677407478046912372427141016453120 * 3` operations of `integer_caps_by_width[32].or` (`32` gates each; `is_dp_w32` lower 112-bit OR reduction, `program_enforced_limit`).
- **LINE_RETRACE_DP_AND32**: `228677407478046912372427141016453120 * 2` operations of `integer_caps_by_width[32].and` (`32` gates each; `is_dp_w32` `w3 & 0xFFFF` and `w3 & 0xF0000`, `program_enforced_limit`).
- **LINE_RETRACE_DP_EQ32**: `228677407478046912372427141016453120` operations of `integer_caps_by_width[32].equal` (`63` gates each; `is_dp_w32` `lo112 == 0`, `program_enforced_limit`).
- **LINE_RETRACE_DP_NEQ32**: `228677407478046912372427141016453120` operations of `integer_caps_by_width[32].not_equal` (`63` gates each; `is_dp_w32` `(w3 & 0xF0000) != 0xF0000`, `program_enforced_limit`).
- **LINE_RETRACE_DP_AND1**: `228677407478046912372427141016453120` operations of `integer_caps_by_width[1].and` (`1` gate each; `is_dp_w32` `and[1](z112, n116)`, `program_enforced_limit`).
- **LINE_RETRACE_AND128**: `228677407478046912372427141016453120` operations of `integer_caps_by_width[128].and` (`128` gates each; `and[128](len, DELTA_CKPT - 1)`, `program_enforced_limit`).
- **LINE_RETRACE_EQ128**: `228677407478046912372427141016453120` operations of `integer_caps_by_width[128].equal` (`255` gates each; `equal[128](..., 0)` checkpoint trigger, `program_enforced_limit`).
- **LINE_RETRACE_EQ256**: `228677407478046912372427141016453120` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; Pass 2 binary search & lockstep `equal256(na, nb)`, `program_enforced_limit`).
- **LINE_RETRACE_ADD128**: `228677407478046912372427141016453120` operations of `integer_caps_by_width[128].add` (`634` gates each; step counters `len_1`, `len_2`, `s`, `program_enforced_limit`).
- **LINE_RETRACE_CMP128**: `228677407478046912372427141016453152` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; loop bounds in Pass 1 and Pass 2, `program_enforced_limit`).
- **LINE_RETRACE_NOT1**: `228677407478046912372427141016453152` operations of `integer_caps_by_width[1].not` (`0` gates each; negating 1-bit loop comparisons in Pass 1 and Pass 2, `program_enforced_limit`).
- **LINE_RETRACE_BRANCH**: `914709629912187649489708564065812512` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; all Pass 1 & Pass 2 loop/checkpoint/DP/lockstep branches, `program_enforced_limit`).
- **LINE_RETRACE_CKPT_READS**: `512` aligned checkpoint reads at `addressed_memory_caps.read(width=256, address_bits=9)` (`392,448` gates each; Pass 2 uses `<= 18 <= 512` reads, `worst_case`).
- **LINE_RETRACE_CKPT_WRITES**: `512` aligned checkpoint writes at `addressed_memory_caps.write(width=256, address_bits=9)` (`394,238` gates each; Pass 1 writes `<= 256 + 256 = 512`, `worst_case`).
- **LINE_RETRACE_SETUP_K**: `4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; Pass 1 checkpoint index shifts + Pass 2 long/short swap, `diff`, `q`, `rem`, and 8-iteration binary search control using compile-time `Delta = 2^109`, `worst_case`).
- **LINE_STARTUP_META_WRITE**: `128` initial aligned writes of `META[0..127]` at `addressed_memory_caps.write(width=256, address_bits=7)` (`98,558` gates each; `exact`).
- **LINE_STARTUP_AND_OUTPUT_K**: `131072` non-memory ops at `neutral_caps.K` (`6,375` gates each; `S_0` draw + `zero_planes` 256 + 64 lane seed `xor256` + 64 unrolled `scatter_lane` `64*1282 = 82,048` + output `M(a), M(b)` 4 ops = `82,600 <= 131,072` ops, `worst_case`).
- **LINE_FINAL_MSG_EQ256**: `2` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_MSG_COMB_K**: `8` non-memory ops at `neutral_caps.K` (`6,375` gates each; `1` `and256` + `1` `xor256` = `2 <= 8` ops, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_BLOCK_PACK_K**: `256` non-memory ops at `neutral_caps.K` (`6,375` gates each; `2 * 59 = 118 <= 256` ops in exhibited `verify_blake3_1block`, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_DIGEST_EQ256**: `1` operation of `old_word_ram_primitive_caps.equal256` (`511` gates; `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_VERIFY_BRANCH**: `2` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit` via `C_verify = 1`).
- **LINE_TARGET_VERIFY_H2**: `2` literal 3-round BLAKE3 compressions (`target_compressions`, priced at `N = 24,004` gates each: `BLAKE3_r3(M(a))` and `BLAKE3_r3(M(b))`, `program_enforced_limit` via `C_verify = 1`).

## 6. Non-Asymptotic Success Probability Proof (`Pr_{S_0}[Y_f = 1] >= 0.39` under `H1-random-function-model`)

### 6.1 Declared Heuristic `H1-random-function-model`

- **Statement:** Under a fresh uniform random 256-bit base seed `S_0`, let `Y_f in {0, 1}` be the binary collision-success indicator that the deterministic algorithm `Alg(S_0; f)` for `f(x) = BLAKE3_r3([0xC0000000, 0xC0000001, 0xC0000001, 0xC0000000, 0xC0000001, 0xC0000001, 0xE0000001, 0xC0000001] || x)` halts with `out_valid == 1` (outputting two distinct 64-byte messages `M(a) != M(b)` whose complete 256-bit target digests agree), and let `Y_F in {0, 1}` be the corresponding indicator when `f` is replaced by an ideal uniformly random function `F: {0,1}^256 -> {0,1}^256`. Then `|Pr_{S_0}[Y_f = 1] - Pr_{S_0, F}[Y_F = 1]| <= delta_TV = 0.0005` (equivalently, `d_TV(Law(Y_f), Law(Y_F)) <= 0.0005` on the 2-element support `{0, 1}`).
- **Cryptanalytic Context & Independence:** Following the standard exploratory random-function heuristic for distinguished-point collision search on full-diffusion hash functions (van Oorschot & Wiener, J. Cryptology 1999), 3-round unkeyed BLAKE3 (`2.5` active ARX rounds after fixed Round-0 column half-round `G0..G3`) is well past full 256-bit ARX diffusion (reached within 2.5 rounds) and beyond the best known reduced-round BLAKE3 collision attacks (2-3 rounds), with no known structural bias on counter-salted starts `S_0 XOR trail_id` or the 116-bit DP predicate `y[0..115]`; `tag47 = (y >> 116) & (2^47 - 1)` is strictly bit-disjoint from `y[0..115]`.
- **Evidence & Scope:** Supported empirically at reduced widths (`w = 10` and `w = 12` bits) by `experiment:blake3-r3-mdfa-k64-mask10` (`256` organizer-seeded 96-step walks, multi-width `w=10,12` empirical repeat-step scaling against ideal `sqrt(pi/2)*2^(w/2)`, counter-salted 1-bit start avalanche across 256 starts, scaled 5-bit DP geometric hitting-time distribution and disjoint `tag47` bit balance across 64 trails, 64-lane bitsliced equivalence, and full `65,536`-entry deterministic Heapsort verification). Extrapolating to full 256-bit `~2^128`-step walks is an unproved cryptanalytic assumption.
- **Score sensitivity:** Multiplicative collision-hazard deficit `(1 - eps)` adds `-0.5 * log2(1 - eps)` bits: `+0.00725` (`eps = 0.01`), `+0.03700` (`eps = 0.05`), `+0.07600` (`eps = 0.10`), `+0.20752` (`eps = 0.25`).

### 6.2 Exact Non-Asymptotic Lower Bound Under Ideal `F: {0,1}^256 -> {0,1}^256` (Before TV Transfer)

Sampling `F` lazily in execution order across `E = 64 * N_steps = 340439825668654700984258771276739379200` evaluations (query `v in {1..E}` occurs at parallel step `t(v) = ceil(v / 64) in {1..N_steps}`) with `theta = (15/16) * 2^(-112)`, `L = 1/theta`, `L_max = 110768999648742983259735897120178176`, `L_cap = 110768999648780762191598854281887744` (exact because `META[64+l]` records `cur_step <= start_step`, so cut checks every `2^75` steps trigger at or before `L_max + 2^75`), and flat zero-overwrite DP array `R_max = 65536`:

1. **First repeat (`tau <= E`):** Let `tau in {1..E} U {infty}` be the index of the first output repeat `F(x_tau) = F(x_i)` (`i < tau`). By standard birthday bound, `Pr[tau <= E] >= 1 - exp(-E*(E - 1)/2^257) >= 0.393750000000`.
2. **Adaptive fresh-vs-repeated decomposition (`F_multi_coll` and `F_trail_s1`):** At each query `v <= E`, colliding with any prior input occurs with conditional probability `<= (v - 1)/2^256 <= E/2^256`, so total collision events `C_total` are stochastically dominated by `Bin(E, E/2^256)` with `Pr[F_multi_coll] = Pr[C_total >= 12] <= (E^2 / 2^256)^12 / 12! <= 2.110984201106e-09`. Let `F_trail_s1` be the event that any of the `<= C_trails` started trails encounters `> 2 * L_cap * 2^(-13)` fresh Stage-1 hits (`F(x)[0..12] == 0`) along its `<= L_cap` fresh queries; by multiplicative Chernoff bound (`mu_tr = L_cap * 2^(-13) > 1.35e31`) and union bound over `C_trails = 66624`, `Pr[F_trail_s1] <= C_trails * exp(-mu_tr / 3) <= 1.00e-60`. Outside `F_multi_coll U F_trail_s1`, at most `11` repeated single-lane trail suffixes (each of length `<= L_cap`) occur, contributing at most `11` repeated DPs (`DP_total <= DP_fresh + 11`) and at most `R_s1_rep = ceil(22 * L_cap * 2^(-13)) = 297475340853659277967366081740800` repeated individual Stage-1 triggers (`H_total <= H_fresh + R_s1_rep`, where `H_fresh = sum_{t=1}^{N_steps} 1_{exists fresh lane j at step t with F(x_{t,j})[0..12]==0}` is stochastically dominated by `Bin(N_steps, p_s1)` with mean `mu_s1 = 4.139820e+34`).
3. **Collisions into any currently-active unfinished trail (`F_active`, strictly subsumes `F_same`):** On `{tau >= v}`, all prior outputs `F(x_1)..F(x_{v-1})` are fresh i.i.d. uniform draws coupled identically to an ideal fresh-draw process `F*`, and the set `A(v)` of prior queries belonging to the 64 currently-active trails at step `t(v)` is strictly measurable wrt `F_{v-1}` with `E[|A*(v)|] = sum_{l=0}^{63} E[age_l(t(v))] <= 64 * L`. Conditioning on `F_{v-1}` and summing over `v = 1..E`: `Pr[F_active] <= (64 * E * L) / 2^256 <= 1.042148676741e-03`. Outside `F_active`, `x_i` lies on a trail `T_1` that ALREADY completed at its DP before step `t(tau)` (so `T_1` and `T_2` are necessarily distinct trails!).
4. **Late-tail collision whose merging trail fails to finish before `N_steps` (`F_late_tail`):** On `{tau >= v}`, the set `C_bad(v)` of prior queries `u < v` on ALREADY-COMPLETED trails whose known remaining distance `R_1(u)` to their DP exceeds `N_steps - t(v)` is strictly measurable wrt `F_{v-1}`. Since `T_2` follows `T_1` deterministically after `tau`, `T_2` finishes before `N_steps` whenever `x_i not in C_bad(tau)` (outside `F_cut`). Grouping `v = 1..E` by `k = N_steps - t(v) >= 0` (`64` queries per `k`), each trail `T` of length `L_T <= Geom(theta)` contributes `sum_{k>=0} max(0, L_T - 1 - k) = L_T(L_T - 1)/2` with expectation `(1 - theta)/theta^2 < L^2`, yielding `Pr[F_late_tail] <= (64 * C_trails * L^2) / 2^256 <= 1.129557291667e-03`.
5. **Trail cut (`F_cut`):** `Pr[F_cut] <= C_trails * exp(-20) <= 1.373222989413e-04`.
6. **Seed hit (`F_seed`):** `Pr[F_seed] <= E * C_trails / 2^256 <= 1.958809370722e-34`.
7. **DP array cap overflow (`F_dp_ovf`):** Mean `E * theta = 61468.4` vs `R_max - 11 = 65525` (`> 16` std devs): `Pr[F_dp_ovf] <= 1.0e-60` (and zero overwrites: `F_bkt_ovf = 0`).
8. **Stage-1 cap overflow (`F_h_ovf`):** Since `H_max - R_s1_rep >= 1.005 * mu_s1 + 10^31` leaves `> 0.005 * mu_s1 > 2.06e32` (`> 10^15` std devs) strictly above `mu_s1` AFTER subtracting `R_s1_rep = 297475340853659277967366081740800`, Chernoff gives `Pr[F_h_ovf] = Pr[H_fresh > H_max - R_s1_rep] <= 1.0e-60`.
9. **False 47-bit tag match (`F_false_tag`):** `Pr[F_false_tag] <= C(R_max, 2) * 2^(-47) <= 1.525855623186e-05`.
- **Ideal-function total failure bound (excluding TV):** `p_ideal_err <= 0.002324288935`.
- **Ideal-function collision success lower bound:** `P_ideal = Pr_{S_0, F}[Y_F = 1] >= 0.393750000000 - 0.002324288935 = 0.391425711065`.

### 6.3 Transfer to Fixed Target `f` via `H1-random-function-model`

Applying `H1-random-function-model` (`|Pr_{S_0}[Y_f = 1] - Pr_{S_0, F}[Y_F = 1]| <= delta_TV = 0.0005`) to the proved ideal-function lower bound `P_ideal >= 0.391425711065` yields the certified collision success probability for fixed `blake3-r3-prefix-v1`:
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

proc exec_step_dag_64lanes():                    # Statically compiled fixed straight-line K=64 circuit for 3-round BLAKE3 (0 runtime synthesis)
  # Fixed compile-time unrolling of the 20 active quarter-rounds (Round 0 diag G4..G7 + Rounds 1..2 G0..G7 + 8 output XORs)
  # over live uint64_t bit-planes R_out_0..255 using the exact closed-form B_2 adder equations of Appendix B (0/1 constant propagation
  # from compile-time V0_COL[0..15] and m[0..7]=[0xC0000000,0xC0000001,0xC0000001,0xC0000000,0xC0000001,0xC0000001,0xE0000001,0xC0000001]; compile-time wire rotations and message permutations cost 0 gates).
  # Exact static gate count in fixed program image (72536 B in RAM): 13474 xor[64], 2251 and[64], 805 or[64], 1597 not[64]
  # (peak 773 live planes; zero dynamic table fetch, zero runtime builder execution, zero preprocessing; verified in experiments/blake3_r3_k64_exp.py).

proc G_w32(v, a, b, c, d, mx, my):               # Exact 6 add[32] + 4 xor[32] + 4 fixed_rotate[32] (cap 0)
  v[a] <- add[32](add[32](v[a], v[b]), mx); v[d] <- ror32(xor[32](v[d], v[a]), 16)
  v[c] <- add[32](v[c], v[d]);              v[b] <- ror32(xor[32](v[b], v[c]), 12)
  v[a] <- add[32](add[32](v[a], v[b]), my); v[d] <- ror32(xor[32](v[d], v[a]), 8)
  v[c] <- add[32](v[c], v[d]);              v[b] <- ror32(xor[32](v[b], v[c]), 7)

proc step_w32(x) -> y:                           # Straight-line width-32 3-round BLAKE3 on [0xC0000000, 0xC0000001, 0xC0000001, 0xC0000000, 0xC0000001, 0xC0000001, 0xE0000001, 0xC0000001] || x: 120 add[32] + 88 xor[32] (verified in experiments/blake3_r3_k64_exp.py)
  # Compile-time post-Round-0-column constants V0_COL[0..15] = (0x6b2778ca, 0x9e51aedc, 0x48e4320c, 0x58648746, 0xc28a963a, 0xc087cf3e, 0xc0c9475a, 0x42d2f3aa, 0x75442282, 0x840308aa, 0x0852c98d, 0xde4a11d0, 0xd253c103, 0xb18943b8, 0xfe85ba29, 0x769a3b66); m[0..7] = [0xC0000000, 0xC0000001, 0xC0000001, 0xC0000000, 0xC0000001, 0xC0000001, 0xE0000001, 0xC0000001], m[8..15] = x[0..7]:
  for i = 0 .. 15: v[i] <- load-immediate[32](V0_COL[i])
  G_w32(v,0,5,10,15,m[8],m[9]); G_w32(v,1,6,11,12,m[10],m[11]); G_w32(v,2,7,8,13,m[12],m[13]); G_w32(v,3,4,9,14,m[14],m[15])  # Round 0 diag; compile-time permute(m)
  for rnd = 1 .. 2:  # Unrolled (2 rounds * 8 G_w32 = 16 G_w32; total 20 G_w32 = 120 add[32] + 80 xor[32]; permute(m) is compile-time register renaming)
    G_w32(v,0,4,8,12,m[0],m[1]); G_w32(v,1,5,9,13,m[2],m[3]); G_w32(v,2,6,10,14,m[4],m[5]); G_w32(v,3,7,11,15,m[6],m[7])
    G_w32(v,0,5,10,15,m[8],m[9]); G_w32(v,1,6,11,12,m[10],m[11]); G_w32(v,2,7,8,13,m[12],m[13]); G_w32(v,3,4,9,14,m[14],m[15])
  for i = 0 .. 7: y[i] <- xor[32](v[i], v[i + 8])  # 8 xor[32]; grand total 120 add[32] + 88 xor[32]
  return y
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

proc main():
  S_0 <- independent-uniform-random256(); zero_planes()
  for l = 0 .. 63: x_l <- xor256(S_0, l); scatter_lane(l, x_l); write_META(l, l); write_META(64 + l, 0)
  next_trail_id <- 64; h_cnt <- 0; dp_cnt <- 0; cut_cnt <- 0; verify_cnt <- 0; cur_step <- 0
  for outer = 0 .. N_outer - 1:
    ep_step <- load-immediate256(0)
    while true:
      exec_step_dag_64lanes()                    # Straight-line K=64 OptDag MDFA circuit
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

proc verify_blake3_1block(m0, m1) -> D:          # Exact 59 old word-RAM K-ops + 1 literal 3-round BLAKE3 compression (target_compressions)
  for j = 0 .. 7: iv_j <- load-immediate256(IV[j])                                          # 8 ops
  c0 <- load-immediate256(0); c1 <- load-immediate256(0); blen <- load-immediate256(64); flg <- load-immediate256(11)  # 4 ops
  for j = 0 .. 7: w_j <- and256(fixed-shift256(m0, -32*j), 0xFFFFFFFF)                      # 16 ops (unrolled)
  for j = 0 .. 7: w_{8+j} <- and256(fixed-shift256(m1, -32*j), 0xFFFFFFFF)                  # 16 ops (unrolled)
  h_0..h_7 <- BLAKE3_Compress_3(iv_0..iv_7, w_0..w_15, c0, c1, blen, flg)                  # 1 target_compression
  D <- load-immediate256(0)
  for j = 0 .. 7: D <- or256(D, fixed-shift256(h_j, +32*j))                                 # 14 ops; total 59 ops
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
  Ma_0 <- load-immediate256(0x000000C0010000C0010000C0000000C0010000C0010000C0010000E0010000C0); Ma_1 <- move256(a)
  Mb_0 <- load-immediate256(0x000000C0010000C0010000C0000000C0010000C0010000C0010000E0010000C0); Mb_1 <- move256(b)
  eq0 <- equal256(Ma_0, Mb_0); eq1 <- equal256(Ma_1, Mb_1)
  all_eq <- and256(eq0, eq1); msg_distinct <- xor256(all_eq, 1)
  if conditional-branch256(all_eq): HALT
  D_a <- verify_blake3_1block(Ma_0, Ma_1); D_b <- verify_blake3_1block(Mb_0, Mb_1)  # 2 * 59 = 118 <= 256 K-ops in final_block_pack_K + 2 target_compressions
  dig_eq <- equal256(D_a, D_b); if conditional-branch256(dig_eq): out_valid <- move256(dig_eq); HALT  # Output-wire convention: fixed output registers (out_valid, Ma_0, Ma_1, Mb_0, Mb_1) are read directly upon HALT (0 extra gates; move256 has cap 0).
```

## Appendix B. Explicit Closed-Form `B_2` Equations for `MDFA`, `MDFA_c0`, `MDFA_c1`, `PFA`, and Token Half-Adders

Every multi-operand 32-bit addition in `OptDag.plus_opt` represents carry pairs at bit column `i` in token-pair form `(x, xy)` with `xy = x ^ y` (forming a pair from two singles costs `1` `XOR`; unary `NOT` has cap `0` in `integer_caps_by_width`):

1. **8-Gate Modified Double Full Adder (`MDFA`, `6 XOR + 1 OR + 1 AND`):** `g1 = x1 ^ z`, `g2 = xy1 | g1`, `g3 = xy1 ^ z`, `a1 = g2 ^ g3`, `g5 = x2 ^ g3`, `s0 = g3 ^ xy2`, `g7 = g5 & (~xy2)`, `ab1 = g2 ^ g7`.
2. **6-Gate Constant-0 Variant (`MDFA_c0`, `z = 0`, `4 XOR + 1 OR + 1 AND`):** `g2 = xy1 | x1`, `a1 = g2 ^ xy1`, `g5 = x2 ^ xy1`, `s0 = xy1 ^ xy2`, `g7 = g5 & (~xy2)`, `ab1 = g2 ^ g7`.
3. **6-Gate Constant-1 Variant (`MDFA_c1`, `z = 1`, `4 XOR + 1 OR + 1 AND`):** `g2 = xy1 | (~x1)`, `g3 = ~xy1`, `a1 = g2 ^ g3`, `g5 = x2 ^ g3`, `s0 = g3 ^ xy2`, `g7 = g5 & (~xy2)`, `ab1 = g2 ^ g7`.
4. **4-Gate Stockmeyer Partial Full Adder (`PFA`, `2 XOR + 2 AND`):** `s0 = z ^ x23`, `c_out = (x2 & (~x23)) ^ (z & x23)`.
5. **1-Gate Token Half-Adders (`P_HA`, `P_HA_c1`):** for `c = 0`, `s0 = xy`, `c_out = x & (~xy)`; for `c = 1`, `s0 = ~xy`, `c_out = x | xy`.
