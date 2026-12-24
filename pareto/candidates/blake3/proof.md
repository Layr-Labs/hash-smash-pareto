# 7-Round BLAKE3 Ordinary Collision under `collision-gates-v3`: Zero-Advice `44,220`-Gate `OptDag` MDFA Circuit (`K = 0xC0000001`), `K = 64` Bitslicing, and Zero-Overwrite Flat Sorted `65,536`-Entry DP Array (`memory_log2_bytes = 20`)

## 1. Target, Message Domain, and Honest Framing

- **Target profile:** `blake3-r7-prefix-v1` (7-round prefix unkeyed BLAKE3, standard IV, counter `0`, `block_len = 64`, `flags = CHUNK_START | CHUNK_END | ROOT = 11`, complete 256-bit digest `v[0..7] ^ v[8..15]`, `ordinary-collision`).
- **Cost model & scoring policy:** `collision-gates-v3` under `hashsmash-gate-tm-v3` (`D = 49,044` canonical gates/hash; numerator compression price `N = 57,668` gates/compression; 1 MiB memory floor `2^20 = 1,048,576` B).
- **Honest framing:** This is a generic birthday / distinguished-point collision algorithm enhanced with exact single-block Round-0 column-half-round constant specialization, `OptDag` Modified Double Full Adder (`MDFA` / `MDFA_c0` / `MDFA_c1` / Stockmeyer `PFA`) token-pair bit-column compression (`K = 0xC0000001`), `K = 64` parallel bitslicing (`integer_caps_by_width[64]`), and a zero-overwrite flat append-only `uint64_t[65536]` DP array sorted by deterministic in-place Heapsort (no differential or collision-finding cryptanalysis across all 7 rounds), achieving a self-contained `collision-gates-v3` bound strictly inside `1 MiB` (`memory_log2_bytes = 20`, zero memory penalty) with zero search preprocessing and zero nonuniform advice (`preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`). No full-width collision witness is produced. The schema field `baseline_improved = "blake3-r7-nominal-v2"` is organizer metadata identifying the nominal reference, not a claim of beating a qualified cryptanalytic baseline.
- **Zero-advice 64-byte single-block injective domain:** Fix `m[0..7] = 0xC0000001` and set `m[8..15] = x` (`M(x) = [0xC0000001]^8 || x`). Unconditionally injective with zero startup compression.

## 2. Exact `44,220`-Gate Straight-Line Boolean Step Circuit (`OptDag`, `M(x) = [0xC0000001]^8 || x`)

Round-0 column quarter-rounds (`G0..G3`) collapse identically to constants (`0` gates); Round-0 diagonal quarter-rounds (`G4..G7`) fold initial constant additions and XORs; Rounds `1..6` compress 3-operand additions (`a + b + m`) via 8-gate Modified Double Full Adders (`MDFA`), 6-gate constant variants (`MDFA_c0`/`MDFA_c1`), 4-gate Stockmeyer `PFA` blocks, and bit-column constant folding for `K = 0xC0000001` in `OptDag.plus_opt` (reducing steady-state 3-operand 32-bit addition from 306 to 277 gates). The deterministic builder in `experiments/blake3_r7_k64_exp.py` (SHA-256 `c3d72aa3d70e1662f71f5e5327ec8759bc1ba40575858897ea0b510ca28d5c5c`) verifies 64-lane bit-sliced equivalence and yields:

- **EXACT_STEP_XOR**: `36230` two-input XOR gates per evaluation.
- **EXACT_STEP_AND**: `5940` two-input AND gates per evaluation.
- **EXACT_STEP_OR**: `2050` two-input OR gates per evaluation.
- **EXACT_STEP_NOT**: `4056` unary NOT operations per evaluation (cap `0`).
- **EXACT_STEP_TOTAL**: `44220` two-input Boolean gates per evaluation (`36230 + 5940 + 2050`, `-4824` gates / `-9.84%` below `D = 49,044`), with exact linear-scan peak register file `PEAK_REGS = 773` bit-planes.

At parallel bit-sliced width `K = 64` (`U = 1`, zero unrolling), each gate executes as a 64-bit bitwise op (`integer_caps_by_width[64]`: `xor = and = or = 64`, `not = 0`), costing `64 * 44,220 = 2,830,080` gates per 64-lane step (`44,220` gates/eval). In collision retrace, a separate straight-line width-32 routine computes the exact same map `f(x)` using `312` `add[32]` (`154` gates) and `216` `xor[32]` (`32` gates; `fixed_rotate[32] = 0`).

## 3. Complete Algorithm: `K = 64` Bitsliced Walk, `theta = (15/16) * 2^(-112)` DP Filter, Flat Sorted DP Array, and Width-32 Retrace

### 3.1 Exact Parameters and Hard Caps

- Parallel lanes: `K = 64` (`uint64_t` bit-planes `R_out_0 .. R_out_255`, `U = 1`).
- Stage-1 DP pre-filter (`d_1 = 13`): lowest 13 bits zero (`12` `or[64]` + `1` `not_equal[64]`; hit rate `p_s1 = 1 - (1 - 2^-13)^64 = 0.007782535`).
- Full DP predicate `DP(y)`: lowest 112 bits zero (`y[0..111] == 0`) AND `not(y[112] & y[113] & y[114] & y[115])`, giving exact density `theta = (15/16) * 2^(-112)` and mean trail length `L = 1/theta = (16/15) * 2^112`.
- Inner epoch length: `EPOCH_STEPS = 2^31 = 2147483648` parallel steps (tracked by 32-bit counter `ep_step`).
- Outer epoch count: `N_outer = 2470925724543538306673016832`, total parallel 64-lane steps `N_steps = N_outer * 2^31 = 5306272588879800777641912929548763136`, total main-walk evaluations `E = 64 * N_steps = 339601445688307249769082427491120840704`.
- Trail-cut threshold: `L_max = ceil(20 * L) = 110768999648742983259735897120178176` steps; cut check every `2^44` outer epochs (`= 2^75` parallel steps, `N_cut_checks = 140455865934174` checks), giving hard max length `L_cap = L_max + 2^75 = 110768999648780762191598854281887744` (`< 2^117`, fits in `uint128`).
- Hard program-enforced caps: Stage-1 handler cap `H_max = 41512732894099564814824681278275584`, DP array capacity `R_max = 65536` (`524,288` B flat append-only `uint64_t` array, **zero overwrites**), trail-cut cap `C_cuts = 1024`, started-trail cap `C_trails = 64 + R_max + C_cuts = 66624` (`< 2^17`, fits in 17 bits), collision-verification cap `C_verify = 1`.
- Record encoding (`uint64_t`, exact 64 bits): `rec = (tag47 << 17) | trail_id` where `tag47 = (y >> 116) & ((1 << 47) - 1)` is completely disjoint from the 116-bit DP predicate `y[0..115]` and `trail_id in 0 .. 66623`.
- Lane metadata array `META[0..127]`: `128 = 2^7` aligned 256-bit words (`4,096` B; `width = 256, address_bits = 7`), storing `META[l] = trail_id[l]` and `META[64 + l] = start_step[l]` for `l in 0..63`.
- Flat DP array `DP[0..65535]`: `65,536` `uint64_t` entries (`524,288` B = exact `2^14` aligned 256-bit physical words; `addressed_memory_caps.load_unsigned`/`store` at `width = 64, address_bits = 14`). Sorted in-place after Phase 1 via deterministic worst-case Heapsort (`<= 76 * R_max <= 128 * R_max` loads and `<= 51 * R_max <= 128 * R_max` stores) and adjacent-scanned for equal `tag47` with distinct `trail_id`.

## 4. Exact Memory Footprint Accounting (`memory_log2_bytes = 20`)

- Flat DP array (`65,536 * 8 B`, `2^14` aligned 256-bit words): `524288` B; 1 straight-line `K = 64` step circuit copy (`44220 * 4 B`): `176880` B; NOT encodings (`4056 * 4 B`): `16224` B; live `uint64_t` bit-planes (`773 * 8 B`): `6184` B; aligned `META[0..127]` (`128 * 32 B`): `4096` B; retrace checkpoint buffer (`512 * 32 B`, `width=256, address_bits=9`): `16384` B; straight-line width-32 retrace routine: `16384` B; control/scalar/scatter/extract/heapsort/outputs: `32768` B.
- **Total peak memory:** `793208` B `<= 1,048,576` B (`255368` B spare headroom; `memory_log2_bytes = 20`).
- **Preprocessing & advice:** `preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`.

## 5. Gate-Ledger Line-by-Line Counts (Exact Cited Specifications)

- **LINE_STEP_XOR64**: `5306272588879800777641912929548763136 * 36230` operations of `integer_caps_by_width[64].xor` (`64` gates each; `program_enforced_limit`).
- **LINE_STEP_AND64**: `5306272588879800777641912929548763136 * 5940` operations of `integer_caps_by_width[64].and` (`64` gates each; `program_enforced_limit`).
- **LINE_STEP_OR64**: `5306272588879800777641912929548763136 * 2050` operations of `integer_caps_by_width[64].or` (`64` gates each; `program_enforced_limit`).
- **LINE_STEP_NOT64**: `5306272588879800777641912929548763136 * 4056` operations of `integer_caps_by_width[64].not` (`0` gates each; `program_enforced_limit`).
- **LINE_INNER_S1_OR64**: `5306272588879800777641912929548763136 * 12` operations of `integer_caps_by_width[64].or` (`64` gates each; 13-bit Stage-1 OR tree, `program_enforced_limit`).
- **LINE_INNER_S1_NEQ64**: `5306272588879800777641912929548763136` operations of `integer_caps_by_width[64].not_equal` (`127` gates each; `s1_or != 0xFFFFFFFFFFFFFFFF`, `program_enforced_limit`).
- **LINE_INNER_CTR_ADD32**: `5306272588879800777641912929548763136` operations of `integer_caps_by_width[32].add` (`154` gates each; `ep_step <- add[32](ep_step, 1)`, `program_enforced_limit`).
- **LINE_INNER_CTR_EQ32**: `5306272588879800777641912929548763136` operations of `integer_caps_by_width[32].equal` (`63` gates each; `equal[32](ep_step, EPOCH_STEPS)`, `program_enforced_limit`).
- **LINE_INNER_EXIT_OR1**: `5306272588879800777641912929548763136` operations of `integer_caps_by_width[1].or` (`1` gate each; `or[1](any_s1, ep_done)`, `program_enforced_limit`).
- **LINE_INNER_BRANCH**: `5306272588879800777641912929548763136` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; inner loop exit branch, `program_enforced_limit`).
- **LINE_OUTER_EPOCH_CTRL_K**: `(2470925724543538306673016832 + 1) * 16` non-memory ops at `neutral_caps.K` (`6,375` gates each; outer epoch counter, `ep_done` test, and `cut_stride` mask check, `worst_case`).
- **LINE_S2_OR64**: `41512732894099564814824681278275584 * 100` operations of `integer_caps_by_width[64].or` (`64` gates each; 99 remaining zero-bit ORs + 1 combine with `top4_all1`, `program_enforced_limit`).
- **LINE_S2_AND64**: `41512732894099564814824681278275584 * 3` operations of `integer_caps_by_width[64].and` (`64` gates each; `top4_all1 = b112 & b113 & b114 & b115`, `program_enforced_limit`).
- **LINE_S2_NOT64**: `41512732894099564814824681278275584` operations of `integer_caps_by_width[64].not` (`0` gates each; `dp_mask = ~full_bad`, `program_enforced_limit`).
- **LINE_S2_NEQ64**: `41512732894099564814824681278275584` operations of `integer_caps_by_width[64].not_equal` (`127` gates each; `dp_mask != 0`, `program_enforced_limit`).
- **LINE_S2_CAP_ADD128**: `41512732894099564814824681278275585` operations of `integer_caps_by_width[128].add` (`634` gates each; `h_cnt <- add[128](h_cnt, 1)`, `program_enforced_limit`).
- **LINE_S2_CAP_CMP128**: `41512732894099564814824681278275585` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `H_max < h_cnt`, `program_enforced_limit`).
- **LINE_S2_BRANCHES**: `83025465788199129629649362556551169` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `H_max` guard + `any_dp` branch, `program_enforced_limit`).
- **LINE_CUT_META_READ**: `140455865934174 * 64` aligned reads of `META[64 + l]` at `addressed_memory_caps.read(width=256, address_bits=7)` (`97,536` gates each; `worst_case`).
- **LINE_CUT_CTRL_K**: `140455865934174 * 64 * 16 + (1024 + 1) * 4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; periodic age check + unrolled lane restart on cuts, `program_enforced_limit`).
- **LINE_CUT_META_WRITE**: `1024 * 2` aligned writes of `META[l], META[64 + l]` at `addressed_memory_caps.write(width=256, address_bits=7)` (`98,558` gates each; `program_enforced_limit`).
- **LINE_DP_APPEND_STORE**: `65536` flat DP record stores at `addressed_memory_caps.store(width=64, address_bits=14)` (`50,423,947` gates each; `program_enforced_limit`).
- **LINE_DP_META_READ**: `65536` aligned reads of `META[l]` at `addressed_memory_caps.read(width=256, address_bits=7)` (`97,536` gates each; `program_enforced_limit`).
- **LINE_DP_META_WRITE**: `65536 * 2` aligned writes of `META[l], META[64 + l]` at `addressed_memory_caps.write(width=256, address_bits=7)` (`98,558` gates each; `program_enforced_limit`).
- **LINE_DP_HANDLER_K**: `(65536 + 1) * 4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; 64-lane scan + `extract_lane` 1,025 + tag/record pack 8 + `scatter_lane` 1,286 = `2,600 <= 4,096` ops/DP, `program_enforced_limit`).
- **LINE_SORT_DP_LOADS**: `65536 * 128` 64-bit loads at `addressed_memory_caps.load_unsigned(width=64, address_bits=14)` (`25,178,298` gates each; worst-case in-place Heapsort `<= 76 * R_max` + adjacent scan `2 * R_max`, `worst_case`).
- **LINE_SORT_DP_STORES**: `65536 * 128` 64-bit stores at `addressed_memory_caps.store(width=64, address_bits=14)` (`50,423,947` gates each; worst-case in-place Heapsort `<= 51 * R_max`, `worst_case`).
- **LINE_SORT_SCAN_CTRL_K**: `65536 * 2048` non-memory ops at `neutral_caps.K` (`6,375` gates each; Heapsort comparisons/indices + adjacent tag scan, `worst_case`).
- **LINE_RETRACE_ADD32**: `223485110619512084743896644687233024 * 312` operations of `integer_caps_by_width[32].add` (`154` gates each; straight-line width-32 7-round BLAKE3 retrace, `program_enforced_limit`).
- **LINE_RETRACE_XOR32**: `223485110619512084743896644687233024 * 216` operations of `integer_caps_by_width[32].xor` (`32` gates each; `fixed_rotate[32] = 0`, `program_enforced_limit`).
- **LINE_RETRACE_DP_CHECK**: `223485110619512084743896644687233024 * 16` operations of `integer_caps_by_width[32].or` (`32` gates each; DP check on width-32 state, `program_enforced_limit`).
- **LINE_RETRACE_EQ256**: `223485110619512084743896644687233024 * 2` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; `program_enforced_limit`).
- **LINE_RETRACE_ADD128**: `223485110619512084743896644687233024 * 2` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_RETRACE_CMP128**: `446970221239024169487793289374466052` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_RETRACE_BRANCH**: `893940442478048338975586578748932100` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_RETRACE_CKPT_READS**: `512` aligned checkpoint reads at `addressed_memory_caps.read(width=256, address_bits=9)` (`392,448` gates each; `worst_case`).
- **LINE_RETRACE_CKPT_WRITES**: `512` aligned checkpoint writes at `addressed_memory_caps.write(width=256, address_bits=9)` (`394,238` gates each; `worst_case`).
- **LINE_RETRACE_SETUP_K**: `4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; checkpoint stride/alignment/binary-search setup using compile-time power-of-two `Delta = 2^109`, `worst_case`).
- **LINE_STARTUP_META_WRITE**: `128` initial aligned writes of `META[0..127]` at `addressed_memory_caps.write(width=256, address_bits=7)` (`98,558` gates each; `exact`).
- **LINE_STARTUP_AND_OUTPUT_K**: `131072` non-memory ops at `neutral_caps.K` (`6,375` gates each; `S_0` draw + `zero_planes` 256 + 64 lane seed `xor256` + 64 unrolled `scatter_lane` `64*1282 = 82,048` + output `M(a), M(b)` 4 ops = `82,600 <= 131,072` ops, `worst_case`).
- **LINE_FINAL_MSG_EQ256**: `2` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_MSG_COMB_K**: `8` non-memory ops at `neutral_caps.K` (`6,375` gates each; `1` `and256` + `1` `xor256` = `2 <= 8` ops, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_BLOCK_PACK_K**: `128` non-memory ops at `neutral_caps.K` (`6,375` gates each; `2 * 56 = 112 <= 128` ops unpacking 64-byte messages and packing digests, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_DIGEST_EQ256**: `1` operation of `old_word_ram_primitive_caps.equal256` (`511` gates; `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_VERIFY_BRANCH**: `2` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit` via `C_verify = 1`).
- **LINE_TARGET_VERIFY_H2**: `2` literal 7-round BLAKE3 compressions (`target_compressions`, priced at `N = 57,668` gates each: `BLAKE3_r7(M(a))` and `BLAKE3_r7(M(b))`, `program_enforced_limit` via `C_verify = 1`).

## 6. Non-Asymptotic Success Probability Proof (`P_F >= 0.39` under `H1-random-function-model`)

### 6.1 Declared Heuristic `H1-random-function-model`

- **Statement:** Under fresh uniform random 256-bit base seed `S_0`, `f(x) = BLAKE3_r7([0xC0000001]^8 || x)` has total variation distance at most `delta_TV = 0.0005` from an ideal uniformly random function `F: {0,1}^256 -> {0,1}^256` on the coarse walk summary.
- **Cryptanalytic Context & Independence:** 7-round unkeyed BLAKE3 (`6.5` active ARX rounds after fixed Round-0 column half-round `G0..G3`) achieves full 256-bit ARX diffusion with no known structural bias on counter-salted starts `S_0 XOR trail_id` or the 116-bit DP predicate `y[0..115]`; `tag47 = (y >> 116) & (2^47 - 1)` is strictly bit-disjoint from `y[0..115]`.
- **Evidence & Scope:** Supported empirically at reduced 10-bit output width by `experiment:blake3-r7-mdfa-k64-mask10` (`256` organizer-seeded 96-step walks, plus 64-lane bitsliced equivalence and deterministic Heapsort verification). Extrapolating to full 256-bit `~2^128`-step walks is an unproved cryptanalytic assumption.
- **Score sensitivity:** Multiplicative collision-hazard deficit `(1 - eps)` adds `-0.5 * log2(1 - eps)` bits: `+0.00725` (`eps = 0.01`), `+0.03700` (`eps = 0.05`), `+0.07600` (`eps = 0.10`), `+0.20752` (`eps = 0.25`).

### 6.2 Exact Non-Asymptotic Lower Bound Under Ideal `F: {0,1}^256 -> {0,1}^256`

Sampling `F` lazily across `E = 64 * N_steps = 339601445688307249769082427491120840704` evaluations with `theta = (15/16) * 2^(-112)`, `L = 1/theta`, `L_max = 110768999648742983259735897120178176`, `L_cap = 110768999648780762191598854281887744`, and flat zero-overwrite DP array `R_max = 65536`:

1. **Adaptive fresh-vs-repeated decomposition (`F_multi_coll`):** Total collision events among `E` queries satisfy `C_total <= Bin(E, E/2^256)` (`Pr[C_total >= 12] <= 2.00e-08`). Outside `F_multi_coll`, at most `11` repeated trail segments (length `<= L_cap` each) occur, so `DP_total <= DP_fresh + 11` and `H_total <= H_fresh + 11 * 1.01 * L_cap * 64 * 2^(-13) < H_max`.
2. **Unfinished active-lane tail bound (`F_unfin`):** By definition of the first repeat `tau`, every evaluation strictly before `tau` is fresh. At step `N_steps`, if no repeat occurred yet, the `64` active unfinished lanes have total length dominated by `Sum_{l=0}^{63} Geom(theta)`. By exact Negative Binomial Chernoff (`t = 1 - 64/112 = 3/7`), `Pr[Sum_{l=0}^{63} Geom(theta) > 112 * L] <= (112/64)^64 * exp(-48) <= 5.108577e-06`. Outside `F_unfin`, at least `M_comp = E - ceil(112 * L) = 338981139290274289018555720690344919040` fresh evaluations belong to **completed** trails whose endpoint DP is recorded with zero overwrites in `DP[0..R_max-1]` (`F_tail_dp = 0`, `F_bkt_ovf = 0`).
3. **First repeat (`tau <= M_comp`):** `Pr[tau <= M_comp] >= 1 - exp(-M_comp*(M_comp - 1)/2^257) >= 0.391150000000`.
4. **Trail cut (`F_cut`):** `Pr[F_cut] <= C_trails * exp(-20) <= 1.373222989413e-04`.
5. **Same-trail repeat (`F_same`):** `Pr[F_same] <= M_comp * L_cap / 2^256 <= 3.242760532806e-04`.
6. **Seed hit (`F_seed`):** `Pr[F_seed] <= M_comp * C_trails / 2^256 <= 1.950416438017e-34`.
7. **DP array cap overflow (`F_dp_ovf`):** Mean `E * theta = 61317.1` vs `R_max - 11 = 65525` (`> 17` std devs): `Pr[F_dp_ovf] <= 1.0e-60`.
8. **Stage-1 cap overflow (`F_h_ovf`):** `0.5%` slack above `mu_s1` (`> 10^15` std devs): `Pr[F_h_ovf] <= 1.0e-60`.
9. **False 47-bit tag match (`F_false_tag`):** `Pr[F_false_tag] <= C(R_max, 2) * 2^(-47) <= 1.525855623186e-05`.
- **Total failure upper bound (incl. `delta_TV = 0.0005`):** `p_err_ub <= 0.000981985486`.
- **Certified collision success probability:** `P_F >= 0.391150000000 - 0.000981985486 = 0.390168014514 > 0.39`.

## Appendix A. Complete Exhibited Primitive-Op Algorithm Listing and Hard-Cap Enforcement

Every operation below uses exclusively listed `old_word_ram_primitive_caps`, width-specific `integer_caps_by_width` (widths 1, 32, 64, 128), or `addressed_memory_caps` (`META` at `width=256, address_bits=7`; `DP` at `width=64, address_bits=14`). Every program-enforced limit is checked BEFORE executing the guarded body.

```text
proc zero_planes(): R_out_0 <- load-immediate256(0); ...; R_out_255 <- load-immediate256(0)
proc scatter_lane(l, x_val):                     # 2 + 256*5 = 1,282 ops (all old word-RAM)
  lane_bit <- variable-logical-shift256(1, l); clear_mask <- not256(lane_bit)
  # Unrolled b = 0..255: t0 <- fixed-shift256(x_val, -b); t1 <- and256(t0, 1); t2 <- variable-logical-shift256(t1, l); t3 <- and256(R_out_b, clear_mask); R_out_b <- or256(t3, t2)
proc extract_lane(l) -> y_val:                   # 1 + 256*4 = 1,025 ops (all old word-RAM)
  y_val <- load-immediate256(0)
  # Unrolled b = 0..255: t0 <- variable-logical-shift256(R_out_b, -l); t1 <- and256(t0, 1); t2 <- fixed-shift256(t1, +b); y_val <- or256(y_val, t2)

proc main():
  S_0 <- independent-uniform-random256(); zero_planes()
  for l = 0 .. 63: x_l <- xor256(S_0, l); scatter_lane(l, x_l); META[l] <- write(l); META[64 + l] <- write(0)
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
        h_cnt <- add[128](h_cnt, 1); if unsigned_compare[128](H_max, h_cnt): goto PHASE3_SORT
        s2_or <- OR_tree_99(s1_or, R_out_13 .. R_out_111)  # 99 or[64]
        top4_all1 <- and[64](and[64](R_out_112, R_out_113), and[64](R_out_114, R_out_115))  # 3 and[64]
        dp_mask <- not[64](or[64](s2_or, top4_all1))       # 1 or[64] + 1 not[64]
        if conditional-branch256(not_equal[64](dp_mask, 0)):
          for l = 0 .. 63:
            if ((dp_mask >> l) & 1) != 0:
              if unsigned-order256(dp_cnt, R_max) == 0: goto PHASE3_SORT
              y <- extract_lane(l); cur_id <- read_META(l)
              tag47 <- and256(fixed-shift256(y, -116), (1<<47)-1)
              rec <- or256(fixed-shift256(tag47, +17), cur_id)
              store_DP_u64(dp_cnt, rec); dp_cnt <- add-mod-2^256(dp_cnt, 1)
              if unsigned-order256(next_trail_id, C_trails) == 0: goto PHASE3_SORT
              x_new <- xor256(S_0, next_trail_id); scatter_lane(l, x_new)
              write_META(l, next_trail_id); write_META(64 + l, cur_step); next_trail_id <- add-mod-2^256(next_trail_id, 1)
      if conditional-branch256(ep_done): break
    cur_step <- add[128](cur_step, EPOCH_STEPS)
    if ((outer + 1) & (2^44 - 1)) == 0:
      for l = 0 .. 63:
        st_step <- read_META(64 + l)
        if unsigned_compare[128](L_max - 1, subtract[128](cur_step, st_step)):
          cut_cnt <- add-mod-2^256(cut_cnt, 1); if unsigned-order256(C_cuts, cut_cnt): goto PHASE3_SORT
          if unsigned-order256(next_trail_id, C_trails) == 0: goto PHASE3_SORT
          x_new <- xor256(S_0, next_trail_id); scatter_lane(l, x_new)
          write_META(l, next_trail_id); write_META(64 + l, cur_step); next_trail_id <- add-mod-2^256(next_trail_id, 1)
  PHASE3_SORT:
  # In-place deterministic Heapsort of DP[0..dp_cnt-1] (load_unsigned[64]/store[64], addr_bits=14):
  heapsort_inplace_u64(DP, dp_cnt)
  for i = 0 .. dp_cnt - 2:
    r0 <- load_DP_u64(i); r1 <- load_DP_u64(i + 1)
    if equal256(fixed-shift256(r0, -17), fixed-shift256(r1, -17)):
      id_1 <- and256(r0, 0x1FFFF); id_2 <- and256(r1, 0x1FFFF)
      if not-equal256(id_1, id_2):
        verify_cnt <- add-mod-2^256(verify_cnt, 1); if unsigned-order256(C_verify, verify_cnt): HALT
        recovery_replay_and_verify(id_1, id_2); HALT
  HALT

proc recovery_replay_and_verify(id_1, id_2):
  # Checkpointed Pass 1 (<= 2*L_cap steps, compile-time stride Delta = 2^109, CKPT[0..255] for Trail 1 and CKPT[256..511] for Trail 2):
  a <- xor256(S_0, id_1); b <- xor256(S_0, id_2); len_1 <- load-immediate256(0); len_2 <- load-immediate256(0)
  while unsigned_compare[128](len_1, L_cap):
    if equal256(and256(len_1, DELTA_CKPT - 1), 0): write_CKPT(fixed-shift256(len_1, -109), a)
    a <- step_w32(a); len_1 <- add[128](len_1, 1); if is_dp_w32(a): break
  while unsigned_compare[128](len_2, L_cap):
    if equal256(and256(len_2, DELTA_CKPT - 1), 0): write_CKPT(add-mod-2^256(256, fixed-shift256(len_2, -109)), b)
    b <- step_w32(b); len_2 <- add[128](len_2, 1); if is_dp_w32(b): break
  # Pass 2: binary-search/align from CKPT (<= 512 reads, <= 3*Delta lockstep steps) to locate exact colliding predecessor pair (a, b) with step_w32(a) == step_w32(b) and a != b:
  # Restore last differing aligned checkpoint window (stride Delta = 2^109), advance offset (<= Delta steps), then walk lockstep (<= 2*Delta steps) until equal256(na, nb) and not-equal256(a, b) -> goto FINAL_VERIFY.
  goto FINAL_VERIFY
FINAL_VERIFY:
  # 1. Materialize 64-byte messages M(a) = [0xC0000001]^8 || a and M(b) = [0xC0000001]^8 || b into 2 fixed 256-bit output registers each (4 ops in startup_and_output_K):
  Ma_0 <- load-immediate256(0xC0000001C0000001C0000001C0000001C0000001C0000001C0000001C0000001); Ma_1 <- move256(a)
  Mb_0 <- load-immediate256(0xC0000001C0000001C0000001C0000001C0000001C0000001C0000001C0000001); Mb_1 <- move256(b)
  # 2. Verify M(a) != M(b) (2 equal256 in final_msg_eq256 + 2 ops <= 8 in final_msg_comb_K + 1 branch in final_verify_branch):
  eq0 <- equal256(Ma_0, Mb_0); eq1 <- equal256(Ma_1, Mb_1)
  all_eq <- and256(eq0, eq1); msg_distinct <- xor256(all_eq, 1)
  if conditional-branch256(all_eq): HALT
  # 3. Complete single-block 7-round BLAKE3 verification on M(a) and M(b) (112 <= 128 ops in final_block_pack_K + 2 literal BLAKE3 compressions in target_compressions):
  #    Per message m in {M(a), M(b)} (56 old word-RAM ops/hash): load 8 IV words (8 load-immediate256) + 4 counter/len/flags words (4 load-immediate256),
  #    unpack 16 32-bit block words from (m_0, m_1) (16 fixed-shift256 + 16 and256 = 32 ops), apply literal 7-round BLAKE3 compression (1 target_compression),
  #    pack 8 32-bit output words into 256-bit digest register D_m (6 fixed-shift256 + 6 or256 = 12 ops).
  # 4. Compare 256-bit digests and expose verified collision pair on designated output registers (final_digest_eq256 + final_verify_branch):
  dig_eq <- equal256(D_a, D_b); if conditional-branch256(dig_eq): out_valid <- move256(dig_eq); HALT  # Output-wire convention: fixed output registers (out_valid, Ma_0, Ma_1, Mb_0, Mb_1) are read directly as designated output wires upon HALT (0 extra gates; move256 has cap 0).
```

## Appendix B. Explicit Closed-Form `B_2` Equations for `MDFA`, `MDFA_c0`, `MDFA_c1`, `PFA`, and Token Half-Adders

Every multi-operand 32-bit addition in `OptDag.plus_opt` represents carry pairs at bit column `i` in token-pair form `(x, xy)` with `xy = x ^ y` (forming a pair from two singles costs `1` `XOR`; unary `NOT` has cap `0` in `integer_caps_by_width`):

1. **8-Gate Modified Double Full Adder (`MDFA`, `6 XOR + 1 OR + 1 AND`):** `g1 = x1 ^ z`, `g2 = xy1 | g1`, `g3 = xy1 ^ z`, `a1 = g2 ^ g3`, `g5 = x2 ^ g3`, `s0 = g3 ^ xy2`, `g7 = g5 & (~xy2)`, `ab1 = g2 ^ g7`.
2. **6-Gate Constant-0 Variant (`MDFA_c0`, `z = 0`, `4 XOR + 1 OR + 1 AND`):** `g2 = xy1 | x1`, `a1 = g2 ^ xy1`, `g5 = x2 ^ xy1`, `s0 = xy1 ^ xy2`, `g7 = g5 & (~xy2)`, `ab1 = g2 ^ g7`.
3. **6-Gate Constant-1 Variant (`MDFA_c1`, `z = 1`, `4 XOR + 1 OR + 1 AND`):** `g2 = xy1 | (~x1)`, `g3 = ~xy1`, `a1 = g2 ^ g3`, `g5 = x2 ^ g3`, `s0 = g3 ^ xy2`, `g7 = g5 & (~xy2)`, `ab1 = g2 ^ g7`.
4. **4-Gate Stockmeyer Partial Full Adder (`PFA`, `2 XOR + 2 AND`):** `s0 = z ^ x23`, `c_out = (x2 & (~x23)) ^ (z & x23)`.
5. **1-Gate Token Half-Adders (`P_HA`, `P_HA_c1`):** for `c = 0`, `s0 = xy`, `c_out = x & (~xy)`; for `c = 1`, `s0 = ~xy`, `c_out = x | xy`.
