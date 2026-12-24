# 64-Round SHA-256 Ordinary Collision under `collision-gates-v3`: Zero-Advice `87,380`-Gate MDFA + Stockmeyer PFA 5-Round Tail-Peeled Bijection (`Z_64(x)`), `K = 64` Bitslicing, and Zero-Overwrite Flat Sorted `65,536`-Entry DP Array (`memory_log2_bytes = 20`)

## 1. Target, Message Domain, and Honest Framing

- **Target profile:** `sha256-r64-prefix-v1` (64-round prefix FIPS 180-4 SHA-256 (rounds 0..63) from standard IV, full padding, feed-forward, complete 256-bit digest, `ordinary-collision`).
- **Cost model & scoring policy:** `collision-gates-v3` under `hashsmash-gate-tm-v3` (`D = 107,190` canonical gates/hash; numerator compression price `N = 115,276` gates/compression; 1 MiB memory floor `2^20 = 1,048,576` B).
- **Honest framing:** This is a generic birthday / distinguished-point collision algorithm enhanced with exact 8-round input-prefix cancellation (`S_8 = 0^8`), exact 5-round algebraic tail-peeling (`Z_64(x)`), MDFA + Stockmeyer PFA token-pair bit-column compression + `W[62]/W[63]` fusion, `K = 64` parallel bitslicing (`integer_caps_by_width[64]`), and a zero-overwrite flat append-only `uint64_t[65536]` DP array sorted by deterministic in-place Heapsort (no differential or collision-finding cryptanalysis across all 64 rounds), achieving a self-contained `collision-gates-v3` bound strictly inside `1 MiB` (`memory_log2_bytes = 20`, zero memory penalty) with zero search preprocessing and zero nonuniform advice (`preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`). No full-width collision witness is produced. The schema field `baseline_improved = "sha256-r64-nominal-v2"` is organizer metadata identifying the nominal reference, not a claim of beating a qualified cryptanalytic baseline.
- **Zero-advice 128-byte two-block injective domain:** Fix Block 1 to `M_1 = 0^64`, yielding `IV_2 = Compress_64(IV, 0^64) = (0xda5698be, 0x17b9b469, 0x62335799, 0x779fbeca, 0x8ce5d491, 0xc0d26243, 0xbafef9ea, 0x1837a9d8)` via 1 literal 64-round compression at startup (`target_compressions`). Solve the unique 8-step algebraic inversion for Block-2 prefix `W[0..7] = (0xd046554c, 0x2b851847, 0x727bd770, 0x9b5b9be7, 0xf00f7c41, 0x3e327235, 0x7bb03035, 0x7a8d086d)` driving `S_8 = 0^8`. For any `x in {0,1}^256` (`W[8..15]`), define `M(x) = 0^64 || W[0..7] || x` (FIPS 180-4 appends identical Block 3 `PAD3 = (0x80000000, 0, ..., 0, 1024)`).

## 2. Exact 5-Round Tail-Peeled Bijection `Z_64(x)` and `87,380`-Gate `OptDag` Boolean Step Circuit

Let `RawComp_64(IV_2, W[0..7] || x) = (a_64, a_63, a_62, a_61, e_64, e_63, e_62, e_61)` be the 8-word working state after Round 63. Define `f(x) = Z_64(x) = (z_0, z_1, e_62, e_61, T1_59, a_59, a_58, a_57)` skipping `T2_59..T2_63` and `a_60..a_64` and fusing `W[62]/W[63]` directly into `z_1/z_0`. There exists an unconditional input-independent public bijection `Phi_64` with explicit inverse `Phi_64^(-1)` satisfying `RawComp_64(IV_2, W[0..7] || x) = Phi_64(Z_64(x))` for every `x in {0,1}^256` (verified verbatim in `experiments/sha256_r64_k64_exp.py`, SHA-256 `d701e314cec01e58e6b7ac37d55e7debabac96f04c195a6d1ae43f43f113e761` across 64 parallel lanes):

- **EXACT_STEP_XOR**: `69023` two-input XOR gates per evaluation.
- **EXACT_STEP_AND**: `14315` two-input AND gates per evaluation.
- **EXACT_STEP_OR**: `4042` two-input OR gates per evaluation.
- **EXACT_STEP_NOT**: `9200` unary NOT operations per evaluation (cap `0`).
- **EXACT_STEP_TOTAL**: `87380` two-input Boolean gates per evaluation (`69023 + 14315 + 4042`, `-19810` gates / `-18.48%` below `D = 107,190`), with exact linear-scan peak register file `PEAK_REGS = 1923` bit-planes.

At parallel bit-sliced width `K = 64` (`U = 1`), each gate executes as a 64-bit bitwise op (`integer_caps_by_width[64]`), costing `87,380` gates/eval. In collision retrace, a separate straight-line width-32 routine evaluates `Z_64(x)` using `520` `add[32]`, `616` `xor[32]`, and `106` `and[32]` (`fixed_rotate[32] = fixed_shift[32] = 0`).

## 3. Complete Algorithm: `K = 64` Bitsliced Walk, `theta = (15/16) * 2^(-112)` DP Filter, Flat Sorted DP Array, and Width-32 Retrace

- Parallel lanes `K = 64`, Stage-1 `d_1 = 13` (`p_s1 = 0.007782535`), full DP predicate `theta = (15/16) * 2^(-112)` (`L = (16/15) * 2^112`), `EPOCH_STEPS = 2^31`, `N_outer = 2470925724543538306673016832`, `N_steps = 5306272588879800777641912929548763136`, `E = 64 * N_steps = 339601445688307249769082427491120840704`.
- Trail-cut threshold `L_max = 110768999648742983259735897120178176`, cut check every `2^44` outer epochs (`N_cut_checks = 140455865934174`), `L_cap = 110768999648780762191598854281887744`, `H_max = 41512732894099564814824681278275584`, `R_max = 65536` (`524,288` B flat append-only `uint64_t` array, **zero overwrites**, in-place Heapsort), `C_cuts = 1024`, `C_trails = 66624`, `C_verify = 1`.
- Record encoding (`uint64_t`): `(tag47 << 17) | trail_id` (`tag47 = (y >> 116) & (2^47 - 1)` disjoint from `y[0..115]`).

## 4. Exact Memory Footprint Accounting (`memory_log2_bytes = 20`)

- Flat DP array (`65,536 * 8 B`): `524288` B; 1 straight-line `K = 64` step circuit copy (`87380 * 4 B`): `349520` B; NOT encodings (`9200 * 4 B`): `36800` B; live `uint64_t` bit-planes (`1923 * 8 B`): `15384` B; aligned `META[0..127]`: `4096` B; checkpoint buffer (`512 * 32 B`, `width=256, address_bits=9`): `16384` B; width-32 retrace routine: `16384` B; control/scalar/scatter/extract/heapsort/outputs: `32768` B.
- **Total peak memory:** `995624` B `<= 1,048,576` B (`52952` B spare headroom; `memory_log2_bytes = 20`).
- **Preprocessing & advice:** `preprocessing_log2 = 0`, `nonuniform_advice_log2_bytes = 0`.

## 5. Gate-Ledger Line-by-Line Counts (Exact Cited Specifications)

- **LINE_STEP_XOR64**: `5306272588879800777641912929548763136 * 69023` operations of `integer_caps_by_width[64].xor` (`64` gates each; `program_enforced_limit`).
- **LINE_STEP_AND64**: `5306272588879800777641912929548763136 * 14315` operations of `integer_caps_by_width[64].and` (`64` gates each; `program_enforced_limit`).
- **LINE_STEP_OR64**: `5306272588879800777641912929548763136 * 4042` operations of `integer_caps_by_width[64].or` (`64` gates each; `program_enforced_limit`).
- **LINE_STEP_NOT64**: `5306272588879800777641912929548763136 * 9200` operations of `integer_caps_by_width[64].not` (`0` gates each; `program_enforced_limit`).
- **LINE_INNER_S1_OR64**: `5306272588879800777641912929548763136 * 12` operations of `integer_caps_by_width[64].or` (`64` gates each; 13-bit Stage-1 OR tree, `program_enforced_limit`).
- **LINE_INNER_S1_NEQ64**: `5306272588879800777641912929548763136` operations of `integer_caps_by_width[64].not_equal` (`127` gates each; `program_enforced_limit`).
- **LINE_INNER_CTR_ADD32**: `5306272588879800777641912929548763136` operations of `integer_caps_by_width[32].add` (`154` gates each; `program_enforced_limit`).
- **LINE_INNER_CTR_EQ32**: `5306272588879800777641912929548763136` operations of `integer_caps_by_width[32].equal` (`63` gates each; `program_enforced_limit`).
- **LINE_INNER_EXIT_OR1**: `5306272588879800777641912929548763136` operations of `integer_caps_by_width[1].or` (`1` gate each; `program_enforced_limit`).
- **LINE_INNER_BRANCH**: `5306272588879800777641912929548763136` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_OUTER_EPOCH_CTRL_K**: `(2470925724543538306673016832 + 1) * 16` non-memory ops at `neutral_caps.K` (`6,375` gates each; `worst_case`).
- **LINE_S2_OR64**: `41512732894099564814824681278275584 * 100` operations of `integer_caps_by_width[64].or` (`64` gates each; `program_enforced_limit`).
- **LINE_S2_AND64**: `41512732894099564814824681278275584 * 3` operations of `integer_caps_by_width[64].and` (`64` gates each; `program_enforced_limit`).
- **LINE_S2_NOT64**: `41512732894099564814824681278275584` operations of `integer_caps_by_width[64].not` (`0` gates each; `program_enforced_limit`).
- **LINE_S2_NEQ64**: `41512732894099564814824681278275584` operations of `integer_caps_by_width[64].not_equal` (`127` gates each; `program_enforced_limit`).
- **LINE_S2_CAP_ADD128**: `41512732894099564814824681278275585` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_S2_CAP_CMP128**: `41512732894099564814824681278275585` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_S2_BRANCHES**: `83025465788199129629649362556551169` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_CUT_META_READ**: `140455865934174 * 64` aligned reads of `META[64 + l]` at `addressed_memory_caps.read(width=256, address_bits=7)` (`97,536` gates each; `worst_case`).
- **LINE_CUT_CTRL_K**: `140455865934174 * 64 * 16 + (1024 + 1) * 4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; `program_enforced_limit`).
- **LINE_CUT_META_WRITE**: `1024 * 2` aligned writes at `addressed_memory_caps.write(width=256, address_bits=7)` (`98,558` gates each; `program_enforced_limit`).
- **LINE_DP_APPEND_STORE**: `65536` flat DP record stores at `addressed_memory_caps.store(width=64, address_bits=14)` (`50,423,947` gates each; `program_enforced_limit`).
- **LINE_DP_META_READ**: `65536` aligned reads of `META[l]` at `addressed_memory_caps.read(width=256, address_bits=7)` (`97,536` gates each; `program_enforced_limit`).
- **LINE_DP_META_WRITE**: `65536 * 2` aligned writes at `addressed_memory_caps.write(width=256, address_bits=7)` (`98,558` gates each; `program_enforced_limit`).
- **LINE_DP_HANDLER_K**: `(65536 + 1) * 4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; `program_enforced_limit`).
- **LINE_SORT_DP_LOADS**: `65536 * 128` 64-bit loads at `addressed_memory_caps.load_unsigned(width=64, address_bits=14)` (`25,178,298` gates each; `worst_case`).
- **LINE_SORT_DP_STORES**: `65536 * 128` 64-bit stores at `addressed_memory_caps.store(width=64, address_bits=14)` (`50,423,947` gates each; `worst_case`).
- **LINE_SORT_SCAN_CTRL_K**: `65536 * 2048` non-memory ops at `neutral_caps.K` (`6,375` gates each; `worst_case`).
- **LINE_RETRACE_ADD32**: `223485110619512084743896644687233024 * 520` operations of `integer_caps_by_width[32].add` (`154` gates each; straight-line width-32 `Z_64` retrace, `program_enforced_limit`).
- **LINE_RETRACE_XOR32**: `223485110619512084743896644687233024 * 616` operations of `integer_caps_by_width[32].xor` (`32` gates each; `program_enforced_limit`).
- **LINE_RETRACE_AND32**: `223485110619512084743896644687233024 * 106` operations of `integer_caps_by_width[32].and` (`32` gates each; `program_enforced_limit`).
- **LINE_RETRACE_DP_OR32**: `223485110619512084743896644687233024 * 16` operations of `integer_caps_by_width[32].or` (`32` gates each; `program_enforced_limit`).
- **LINE_RETRACE_EQ256**: `223485110619512084743896644687233024 * 2` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; `program_enforced_limit`).
- **LINE_RETRACE_ADD128**: `223485110619512084743896644687233024 * 2` operations of `integer_caps_by_width[128].add` (`634` gates each; `program_enforced_limit`).
- **LINE_RETRACE_CMP128**: `446970221239024169487793289374466052` operations of `integer_caps_by_width[128].unsigned_compare` (`509` gates each; `program_enforced_limit`).
- **LINE_RETRACE_BRANCH**: `893940442478048338975586578748932100` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit`).
- **LINE_RETRACE_CKPT_READS**: `512` aligned checkpoint reads at `addressed_memory_caps.read(width=256, address_bits=9)` (`392,448` gates each; `worst_case`).
- **LINE_RETRACE_CKPT_WRITES**: `512` aligned checkpoint writes at `addressed_memory_caps.write(width=256, address_bits=9)` (`394,238` gates each; `worst_case`).
- **LINE_RETRACE_SETUP_K**: `4096` non-memory ops at `neutral_caps.K` (`6,375` gates each; checkpoint stride/alignment setup with compile-time power-of-two `Delta = 2^109`, `worst_case`).
- **LINE_STARTUP_META_WRITE**: `128` initial aligned writes of `META[0..127]` at `addressed_memory_caps.write(width=256, address_bits=7)` (`98,558` gates each; `exact`).
- **LINE_STARTUP_AND_OUTPUT_K**: `131072` non-memory ops at `neutral_caps.K` (`6,375` gates each; startup `IV_2` packing + inline 8-step inversion `304` ops + `S_0` draw + `zero_planes` 256 + 64 lane `scatter_lane` `82,048` + `M(a), M(b)` 8 ops = `82,900 <= 131,072`, `worst_case`).
- **LINE_FINAL_MSG_EQ256**: `4` operations of `old_word_ram_primitive_caps.equal256` (`511` gates each; `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_MSG_COMB_K**: `8` non-memory ops at `neutral_caps.K` (`6,375` gates each; `3` `and256` + `1` `xor256` = `4 <= 8` ops, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_BLOCK_PACK_K**: `256` non-memory ops at `neutral_caps.K` (`6,375` gates each; `2 * 102 = 204 <= 256` ops unpacking Blocks 1-2, loading IV and PAD3, and packing digest words; literal `Compress_64` includes FIPS 180-4 8-word feed-forward, `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_DIGEST_EQ256**: `1` operation of `old_word_ram_primitive_caps.equal256` (`511` gates; `program_enforced_limit` via `C_verify = 1`).
- **LINE_FINAL_VERIFY_BRANCH**: `2` operations of `old_word_ram_primitive_caps.conditional-branch256` (`1,532` gates each; `program_enforced_limit` via `C_verify = 1`).
- **LINE_TARGET_VERIFY_H7**: `7` literal 64-round SHA-256 compressions (`target_compressions`, priced at `N = 115,276` gates each: `1` startup `Compress_64(IV, 0^64)` + `6` final 3-block SHA-256 verification compressions for `M(a)` and `M(b)`, `program_enforced_limit` via `C_verify = 1`).

## 6. Non-Asymptotic Success Probability Proof (`P_F >= 0.39` under `H1-random-function-model`)

- **Declared heuristic `H1-random-function-model`:** Under fresh uniform random 256-bit `S_0`, `f(x) = Z_64(x)` has total variation distance `<= delta_TV = 0.0005` from an ideal random function `F: {0,1}^256 -> {0,1}^256` on the coarse walk summary, supported empirically at 10-bit width by `experiment:sha256-r64-mdfa-k64-mask10` (`56` active nonlinear SHA-256 rounds, well past full 256-bit diffusion and beyond 31-39 round collision attacks; `tag47` bits `116..162` strictly disjoint from DP predicate `y[0..115]`).
- **Adaptive decomposition (`F_multi_coll`):** `Pr[C_total >= 12] <= 2.00e-08` (`<= 11` repeated segments of length `<= L_cap`, bounding `DP_total <= DP_fresh + 11` and `H_total <= H_fresh + 11 * 1.01 * L_cap * 64 * 2^-13 < H_max`).
- **Unfinished 64-lane tail (`F_unfin`):** By definition of first repeat `tau`, every query before `tau` is fresh. At `N_steps`, `Pr[Sum_{l=0}^{63} Geom(theta) > 112 * L] <= (112/64)^64 * exp(-48) <= 5.108577e-06`. Thus `M_comp = E - ceil(112*L) = 338981139290274289018555720690344919040` fresh evaluations lie on completed trails stored with zero overwrites in `DP[0..65535]`.
- `Pr[tau <= M_comp] >= 0.391150000000`, `Pr[F_cut] <= 1.373222989413e-04`, `Pr[F_same] <= 3.242760532806e-04`, `Pr[F_false_tag] <= 1.525855623186e-05`, `Pr[F_dp_ovf] <= 1e-60`, `Pr[F_h_ovf] <= 1e-60`.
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
  # 1. Startup: IV_2 <- Compress_64(IV, 0^64) (1 target_compression); inline 8-step algebraic inversion (304 ops in startup_and_output_K: 8 steps * 38 old word-RAM ops computing S0, Maj, S1, Ch, T2, T1=-T2, W[i]=(T1-h-S1-Ch-K[i])&0xFFFFFFFF, state update) yields W[0..7] packed into W07_reg (14 ops).
  S_0 <- independent-uniform-random256(); zero_planes()
  for l = 0 .. 63: x_l <- xor256(S_0, l); scatter_lane(l, x_l); META[l] <- write(l); META[64 + l] <- write(0)
  next_trail_id <- 64; h_cnt <- 0; dp_cnt <- 0; cut_cnt <- 0; verify_cnt <- 0; cur_step <- 0
  for outer = 0 .. N_outer - 1:
    ep_step <- load-immediate256(0)
    while true:
      exec_step_dag_64lanes()                    # Straight-line K=64 OptDag Z_64(x) circuit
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
  # Pass 2: align from last differing aligned checkpoint window (<= 512 reads, <= 3*Delta lockstep steps) to locate exact colliding predecessor pair (a, b) -> goto FINAL_VERIFY.
  goto FINAL_VERIFY
FINAL_VERIFY:
  Ma_0 <- load-immediate256(0); Ma_1 <- load-immediate256(0); Ma_2 <- move256(W07_reg); Ma_3 <- move256(a)
  Mb_0 <- load-immediate256(0); Mb_1 <- load-immediate256(0); Mb_2 <- move256(W07_reg); Mb_3 <- move256(b)
  eq0 <- equal256(Ma_0, Mb_0); eq1 <- equal256(Ma_1, Mb_1); eq2 <- equal256(Ma_2, Mb_2); eq3 <- equal256(Ma_3, Mb_3)
  eq01 <- and256(eq0, eq1); eq23 <- and256(eq2, eq3); all_eq <- and256(eq01, eq23); msg_distinct <- xor256(all_eq, 1)
  if conditional-branch256(all_eq): HALT
  # Complete 3-block 64-round SHA-256 verification on M(a) and M(b) (2 * 102 = 204 <= 256 ops in final_block_pack_K + 6 literal Compress_64 in target_compressions, each including FIPS 180-4 feed-forward).
  dig_eq <- equal256(D_a, D_b); if conditional-branch256(dig_eq): out_valid <- move256(dig_eq); HALT  # Output-wire convention: fixed output registers (out_valid, Ma_0..Ma_3, Mb_0..Mb_3) are read directly upon HALT (0 extra gates; move256 has cap 0).
```

## Appendix B. Explicit Closed-Form `B_2` Equations for `MDFA`, `MDFA_c0`, `MDFA_c1`, `PFA`, and Token Half-Adders

1. **8-Gate `MDFA` (`6 XOR + 1 OR + 1 AND`):** `g1 = x1 ^ z`, `g2 = xy1 | g1`, `g3 = xy1 ^ z`, `a1 = g2 ^ g3`, `g5 = x2 ^ g3`, `s0 = g3 ^ xy2`, `g7 = g5 & (~xy2)`, `ab1 = g2 ^ g7`.
2. **6-Gate `MDFA_c0` (`z = 0`):** `g2 = xy1 | x1`, `a1 = g2 ^ xy1`, `g5 = x2 ^ xy1`, `s0 = xy1 ^ xy2`, `g7 = g5 & (~xy2)`, `ab1 = g2 ^ g7`.
3. **6-Gate `MDFA_c1` (`z = 1`):** `g2 = xy1 | (~x1)`, `g3 = ~xy1`, `a1 = g2 ^ g3`, `g5 = x2 ^ g3`, `s0 = g3 ^ xy2`, `g7 = g5 & (~xy2)`, `ab1 = g2 ^ g7`.
4. **4-Gate Stockmeyer `PFA`:** `s0 = z ^ x23`, `c_out = (x2 & (~x23)) ^ (z & x23)`.
5. **1-Gate Token Half-Adders:** `c = 0: s0 = xy, c_out = x & (~xy)`; `c = 1: s0 = ~xy, c_out = x | xy`.
