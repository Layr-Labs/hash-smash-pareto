# Ordinary Collision Attack on 40-Round SHA-256 (`sha256-r40-prefix-v1`) via Two-Block Prefix Folding, 111-Gate Joint $\sigma_0+\sigma_1$ Sharing, 5-Bit Counters, Static Straight-Line 4-Opcode Bit-Slicing, and Word-Aligned Two-Pass Checkpoint Recovery

## 1. Target Specification and Summary of Bound

We construct an ordinary two-block collision attack on complete FIPS 180-4 SHA-256 reduced to its first 40 compression steps (`r = 0..39`, standard fixed IV, standard feed-forward, standard FIPS 180-4 padding, full 256-bit digest, target profile `sha256-r40-prefix-v1`). Every candidate message has fixed length `128` bytes (`B_0 || B_1(Y)`), padded by FIPS 180-4 with the fixed third block `PAD_128 = 0x80 || 0x00^55 || 0x0000000000000400`. Two distinct `128`-byte messages `B_0 || B_1(Y_a)` and `B_0 || B_1(Y_b)` (`Y_a != Y_b`) collide in complete `sha256-r40` whenever their Walk-B intermediate 8-word states collide, because `Y -> B_0 || B_1(Y)` is injective, `walk_out -> CV_2` (`enc_invert_digest` in `experiments/r40_walkb.py`) is an exact bijection on `{0,1}^256` (proved in Section 3.3), and `PAD_128` is identical for both messages.

Under scoring policy `hashsmash-gate-tm-v2` and reorg policy `hashsmash-gate-ledger-v1-retained-v1` (ledger schema `hashsmash-gate-ledger-v2`, cost model `collision-gates-v2`, canonical 32-byte complete-hash denominator `D = 60,998` gates, literal 40-step compression numerator `N = 69,058` gates, memory floor `2^20 = 1,048,576` bytes), our exhibited program `experiments/r40_walkb.py` achieves:

- **Static straight-line 256-lane Walk-B kernel (`WALK_STEP_256`, `PH = 43,009`)**: `43,009` fixed static straight-line four-opcode `{XOR, AND, OR, ANDN}` gate-RAM instructions per 256-lane batch (`33,661` `xor256`, `2,746` `and256`, `2,060` `or256`, `4,542` `andn256` = `7,288` total `and256` + `4,668` explicit `0`-gate `not256` including `126` output-polarity flips), **`0` register moves**, directly addressing `1,019` compile-time fixed 256-bit words `R[0..1018]` (`one-word-load256 = 0`, `one-word-store256 = 0`; zero runtime bytecode interpreter, zero dynamic register indexing; static program code footprint `4` B/instruction = `172,036` B counted in the `<= 2^20` B code+data memory budget, SHA-256 `920173faac4d3a6afc05cc8346849f739df251f57066f47b07693d8b0a2e1c41`).
- **Static 32-bit two-pass checkpoint recovery (`CK = 1`)**: `rec_eval_1lane` executes exactly `648` static 32-bit primitives (`274` `xor32`, `81` `and32`, `25` `or32`, `1` `not32`, `266` `add32`, `1` `subtract32`, `0` dynamic RAM addresses, `0` branches) totaling exactly `53,278` Boolean gates per 1-lane step (`0.027%` of total attack gates).
- **Peak memory across all 4 phases (`O1, O2, W, R`)**: `max(16,384, 634,976, 1,048,516, 1,048,516) = 1,048,516` bytes (`<= 1,048,576 = 2^20` bytes, `memory_log2_bytes = 20.0`, `nonuniform_advice_log2_bytes = 0.0`), using `NW = 25,886` 256-bit aligned DP table words (`5` aligned 48-bit sentinel slots per 256-bit word = `129,430` slots, `tmax = 129,167` stored trails, zero cross-word unaligned splits) reused in place as `12,943` 256-bit word-aligned checkpoint pairs (`1` aligned 256-bit word per checkpoint, `25,886 == 25,886` words).
- **Certified success probability (with full 1% hazard-deficit margin)**: In the idealized random-mapping reference space `(F, seed8)`, Lemma 2A proves unconditionally `P_ideal >= 0.393038632432 > 0.393` and `P_ideal(eps = 0.01) >= 0.390000001000 >= 0.39` (so by Fubini's theorem `E_F[P_alg(F)] >= 0.393038632432`). Under the single declared exploratory transfer heuristic `H1-random-walk-tail` (Section 6), the fixed-target algorithmic success probability over fresh coins `seed8 ~ Uniform({0, 1}^256)` satisfies `P_alg(WalkB) >= P_ideal(eps = 0.01) >= 0.39` (verified to 60 decimal digits).

## 2. Cryptanalytic Obstruction Check for 40 Rounds

Before optimizing the generic 256-lane bit-sliced collision walk, we verified that the 39-step differential collision characteristic (Li et al., ePrint 2026/1120 Table 23; active words `{8, 9, 10, 11, 12, 16, 17, 24, 26}`, zero state difference across steps `r = 27..38`) cannot extend directly to `r = 39`: at step `39`, `W[39] = s1(W[37]) + W[32] + s0(W[24]) + W[23]` has `dW[37] = dW[32] = dW[23] = 0` while `dW[24] = 0x03010000 != 0` is forced by canceling `dE[21]`. Because `s0` is a full-rank `GF(2)` bijection on `{0,1}^32`, `dW[39] = s0(W'[24]) - s0(W[24]) != 0 (mod 2^32)` with probability `1`. Shifting the local collision forward by `+1` step moves the unconstrained word `W[15]` into the message schedule `W[16]`, forcing nonzero differences into `W[0], W[1],` or `W[14]` and breaking the fixed-IV prefix. Accordingly, Round 40 remains in the generic van Oorschot-Wiener (VW) regime, where every gate saved per 256-lane step directly lowers `time_log2`.

## 3. Algebraic Two-Block Prefix, Linear-Layer Sharing, and Arithmetic Templates

### 3.1 Two-Block Prefix `B_0` and 384 Zero-Gate Algebraic Variants

The deterministic uniform offline preprocessing routine `OFFLINE_MINE_B0` (Appendix B.1; `2^32` compressions charged in `target_compressions` and `preproc_b0_*`, `< 16 KiB` RAM) discovers `(B0_IDX, VAR384) = (3817273230, 102)`, defining the fixed 64-byte first block `B_0` (`W_0[0..13] = 0`, `W_0[14] = 0x0`, `W_0[15] = 0xe386f78e`) and intermediate chaining value `CV_1 = compress40(IV, B_0) = (0x28e7d6ea, 0x197c5903, 0xcc9f20f3, 0x6010a8ac, 0x868a18db, 0xebd15c14, 0x4f0bab2c, 0xb6b357ad)`. On the second block `B_1(Y) = W_PRE[0..7] || Y[0..7]` (`Y` is the 256-bit walk state), the first 8 words `W_PRE[0..7] = (0xa246fe47, 0x444a9eb4, 0xdd1e8ca5, 0x969159e2, 0x7366aeb1, 0x785e34d5, 0x16bdaecc, 0x84e47452)` are solved deterministically from `CV_1` and the algebraic target state `a_tgt[0..7]` indexed by `VAR384 = 102` (`mode=0, rc=1, fC=1, r9=0, fr9=0, fe5=1, fa5=1, fa6=0, C=0x5bce7a43`):

1. Setting `a_tgt[6] = a_tgt[7] = 0` and `a_tgt[4] = fa5 << 31`, `a_tgt[5] = fa6 << 31`, and solving `a_tgt[0..3]` so `e_7 = e_8 = C` collapses Round 8 to `a_8 = W[8] ^ (fe5 << 31)` and `e_8 = W[8] ^ ((fe5 ^ fa5) << 31)` at zero gates, Round 9 `Ch(W[8], C, C) = C` at zero gates, and Round 10 `Ch(e_9, W[8], C)` to 32 single-gate `AND`/`OR` ops (`~e_9 | W[8]` when `C_i = 1`, `e_9 & W[8]` when `C_i = 0`, since `not256 = 0`).
2. Setting `C = (-K40[10] + rc) ^ (fC << 31)` (for `mode = 0`, or `-K40[11] + rc` for `mode = 1`) completely eliminates the 32-bit constant adder in Round 10 (or Round 11), saving ~57 gates immediately.
3. Varying `B_0` varies `CV_1`, hence `W_PRE[0..7]`, hence the 8 constant message-schedule injections `CW_MSG[16..23]` (`s0(W_PRE[t-15]) + W_PRE[t-16]` for `t=16..22`, `W_PRE[7]` for `t=23`). Across `2^32` blocks × `384` variants, `(3817273230, 102)` achieves `OFF_SHIFT = {}` (`W[8..15] = Y[0..7]` directly), reducing coupled constant-adder cost across Rounds `10..23` and `W[16..23]` from `1,214` (standard IV) to `1,023` gates (`-191` gates; verified by `mine_b0_prefix(3817273230, 1)` in `run_selftest`).

### 3.2 Fixed Compile-Time Linear-Layer Sharing Templates (`-76` XOR Gates)

Both linear-layer identities below are fixed compile-time Boolean templates for SHA-256's public rotation constants embedded directly in program code (`mem_code_ctrl_rec`) and verified algebraically across all 32 basis vectors:
1. **Shared `S0(W[8]) + s0(W[8])` (`-32` XOR gates)**: Because `a_8 = W[8]` (up to a zero-gate bit-31 polarity flip), both `S0(a_8)` (rotations `2, 13, 22`) and `s0(W[8])` (rotations `7, 18` and shift `>>3`) share rotation difference `11`: `p11[j] = W[8][j] ^ W[8][(j+11) mod 32]`. Computing `p11` once (`32` XORs) evaluates `S0(a_8)` in `32` XORs and `s0(W[8])` in `29` XORs (`93` total vs `64 + 61 = 125`, saving `32` XORs).
2. **Joint 111-XOR `s0 + s1` template on `W[14..24]` (`-44` XOR gates, `cross = 14`)**: Each of the 11 words `W[14..24]` feeds both `s1(W[k])` (at `W[k+2]`) and `s0(W[k])` (at `W[k+15]`). Standard evaluation uses `54 + 61 = 115` XORs per word. The fixed 111-XOR straight-line template `S0S1_STEPS` (`222` B in `experiments/r40_walkb.py`, verified algebraically on all 32 unit vectors by `_verify_s0s1_plan()`) splits into Phase 1 (`s1` cone, emitted at `W[k+2]`) and Phase 2 (remaining `s0` gates, emitted at `W[k+15]`) with only `14` cross-phase wires, saving `11 * 4 = 44` XOR gates while keeping live register peak at `1,019 <= 1,024`.

### 3.3 Full-`B_2` Arithmetic Templates, Zero-Move Scheduling, and Walk-B Bijection Proof

1. **All `cin_tot in {0, 1, 2, 3}` fused in `t1hg_add3_fused` at `397` gates**: Using cached `D_prev = h ^ g = e_{t-3} ^ e_{t-2}`, `u = D_prev ^ (e & (f ^ g)) = h ^ Ch(e,f,g)`. At bit 0, `h[0] + (h[0]^u[0]) + cin0` emits carry `c1 = h[0] & ~u[0]` (`cin0=0`) or `h[0] | u[0]` (`cin0=1`) into the `add3` carry pair `(u_p, U_p)`, leaving the `add_u` carry slot at bit 1 free to absorb `cin1 in {0, 1}` (`+2`) in a single gate (`h[1] & ~u[1]` or `h[1] | u[1]`). Thus all `cin_tot in {0, 1, 2, 3}` plus `delta in {0, 1}` (`r in 0..4`) execute at exact `397` gates.
2. **Fixed 10-gate `cnt5_pair` and 9-gate `cnt5_w5_pair` 5-bit counter templates**: Fixed small-truth-table Boolean identities over `B_2 = {XOR, AND, OR, ANDN}` (with free `NOT = 0`, verified exhaustively on all `2^5 = 32` inputs) compute the 3-bit popcount pair `(s, c1, c2)` in 10 gates (`z39`: `add5_fused` = `549` vs `552` gates) and in 9 gates given precomputed `w1 = w0 ^ B` (`e36`/`e37`, extended to all even `cin in {0, 2, 4}` by injecting `cin >> 1` into bit 1 of the second `add3` chain: `517` vs `520` gates on `e36` where `r36 = 4`). On `X38`, `add6_interleaved_x38` fuses `add5_fused + add2` (`703` vs `705` gates).
3. **Column-interleaved scheduling + static straight-line zero-move allocation**: Offline compilation (`COMPILE_KERNEL`, Appendix B.2) interleaves bit columns `i = 0..31` across Rounds `12..34`, `add4_interleaved`, and `add6_interleaved_x38`, keeping true live-plane peak at `{peak_live}` and binding every instruction statically to compile-time fixed 256-bit word addresses `R[0..{n_regs-1}]` (`{n_regs} <= 1,024`) with `0` moves (`4` B/instruction = `{bc_bytes:,}` B static program code). Every 256-lane output word lands directly in fixed words `R[0..255]`.
4. **Walk-B Post-Bijection Proof**: Walk-B outputs `walk_out = (z39, X38, a33, a32, t1_35_raw, Q34, e37, e36) in {0,1}^256`. Function `enc_invert_digest` maps `walk_out` deterministically to post-feed-forward `CV_2 = (a39..a36, e39..e36) + CV_1 (mod 2^32)` and then to `compress40(CV_2, PAD_128)`. The map `walk_out <-> (a39, a38, a37, a36, e39, e38, e37, e36)` is an exact closed-form bijection on `{0,1}^256`: given `(a39..a36, e39..e36)`, one recovers uniquely in order (all arithmetic mod `2^32`): (i) `t1_39 = a39 - S0(a38) - Maj(a38, a37, a36)`, `z39 = t1_39 - S1(e38) - Ch(e38, e37, e36) - K40[39]`, `a35 = e39 - t1_39`; (ii) `t1_38 = a38 - S0(a37) - Maj(a37, a36, a35)`, `X38 = t1_38 - (e37 & e36) - S1(e37) - K40[38]`, `a34 = e38 - t1_38`; (iii) `t1_37 = a37 - S0(a36) - Maj(a36, a35, a34)`, `a33 = e37 - t1_37`; (iv) `t1_36 = a36 - S0(a35) - Maj(a35, a34, a33)`, `a32 = e36 - t1_36`; (v) `Q34 = a34 - (a33 & a32) - S0(a33)`; and (vi) `t1_35_raw = a35 - S0(a34) - Maj(a34, a33, a32) - delta35`. Hence `walk_out` preserves full 256-bit state entropy, and `WalkB(Y_a) == WalkB(Y_b)` with `Y_a != Y_b` implies `sha256_r40_digest(B_0 || B_1(Y_a)) == sha256_r40_digest(B_0 || B_1(Y_b))` with `B_0 || B_1(Y_a) != B_0 || B_1(Y_b)` unconditionally (`256/256` bit-exact verified in `run_selftest`).

## 4. Exact Phase-by-Phase Memory Budget (`<= 2^20 = 1,048,576` Bytes, Strictly 256-Bit Word-Aligned)

All four execution phases are sequential and non-overlapping inside a single `2^20 = 1,048,576`-byte (`32,768` 256-bit words) static flat RAM (`memory_log2_bytes = 20.0`, `nonuniform_advice_log2_bytes = 0.0`). Every data array in every phase is strictly 256-bit word-aligned (`MEM[0..32767]`), accessed exclusively through the supplied-address `one-word-load256` / `one-word-store256` oracle with exhibited lowering:

- **Phase O1 (`OFFLINE_MINE_B0`, Appendix B.1)**: Register-only (`< 64` 32-bit registers + `K40/IV` ROM + loop code): **`<= 16,384` B** (`<< 1,048,576` B). Deterministically outputs `(B0_IDX, VAR384) = (3817273230, 102)`.
- **Phase O2 (`COMPILE_KERNEL`, Appendix B.2 — Offline Static Compilation)**: Strictly 256-bit word-aligned flat arrays: `dag[0..10752]` (`4 x 64`-bit nodes/word = `344,096` B) + `reg_of[0..2688]` (`16 x 16`-bit entries/word = `86,048` B) + emitted static program image `out_code[0..5376]` (`8 x 32`-bit native instructions/word = `172,064` B) + `free_lo/free_hi/out_slot/born_out/w_bits/templates/code` (`<= 32,768` B) = **`634,976` B** (`<< 1,048,576` B). Emits the fixed static straight-line native program `WALK_STEP_256` (SHA-256 `920173faac4d3a6afc05cc8346849f739df251f57066f47b07693d8b0a2e1c41`) before online search begins.
- **Phase W (Online 256-Lane Walk-B Search, Appendix B.3)**:
  - Static straight-line native program code `WALK_STEP_256` (`43,009` fixed straight-line native 4-byte instructions directly addressing compile-time constant words `R[0..1018]`, NOT interpreted data-RAM bytecode): `172,036` B.
  - Control, Stage-1/Tier-2/Stage-2/Stage-3 filter, and static straight-line 32-bit `RecProg` (`648` static 32-bit ops = `2,592` B `<= 4,096` B + control loop `<= 4,096` B): `8,192` B.
  - Fixed 256-bit working word bank `R[0..1018]` (`1,019` data words + `4` fixed scratch words `acc/mask/bit/tmp` + `1` fixed `out_pols` word = `1,024` aligned 256-bit words): `32,768` B.
  - Active 256-lane trail metadata (strictly 256-bit word-aligned: `LANE_TID[0..31]` packing `8 x 32`-bit tids/word = `1,024` B + `AGE_128[0..127]` packing `2 x 128`-bit ages/word = `4,096` B): `5,120` B.
  - Scalar counters, caps, and public constants (`B, H1_CAP, H2_CAP, H3_CAP, Tp, cr, c_age, K40, W_PRE, CV1, IV`): `2,048` B.
  - Append-only 256-bit word-aligned DP table `TABLE[0..25885]`: `828,352` B (`NW = 25,886` aligned 256-bit words; each 256-bit word packs exactly `5` aligned 48-bit sentinel slots at compile-time fixed bit offsets `0, 48, 96, 144, 192` (`5 x 48 = 240 <= 256` bits, upper `16` bits zero, ZERO cross-word unaligned accesses); total `129,430` slots, capacity `tmax = 129,430 - 256 - 7 = 129,167` finished trails).
  - **Phase W peak RAM**: `172,036 + 8,192 + 32,768 + 5,120 + 2,048 + 828,352 = 1,048,516` B `<= 1,048,576` B (`60` B headroom).
- **Phase R (Two-Pass Binary-Search Checkpoint Recovery, `CK = 1`, Appendix B.4)**: Reuses `TABLE[0..25885]` (`25,886` aligned 256-bit words) directly as `chk_a[0..12942]` (`12,943` words) and `chk_b[0..12942]` (`12,943` words; total `25,886 == 25,886` aligned 256-bit words — **1 exact aligned 256-bit word per 8-word state, ZERO sub-word packing!**) plus resident `RecProg` and scalars -> **`<= 1,048,516` B `<= 1,048,576` B**.

## 5. Complete Width-Typed Operation Accounting (`gate-ledger.json` Line-by-Line Reference)

### 5.0 Charged 256-Bit Supplied-Address Gate-RAM Machine vs. Python Verification Harness

The charged attack (Phases O1, O2, W, R) executes on the standalone 256-bit supplied-address gate-RAM machine (`gate-ram-256-supplied-address-oracle-v1`, `32,768` aligned 256-bit words = `2^20` B, compile-time ROM constants `IV, K40, PAD_128, S0S1_STEPS`, fixed 5-bit counter/adder templates, `0`-gate `RAND` oracle `independent-uniform-random256`). Every non-oracle operation is priced strictly in `integer_caps_by_width` (`32`, `64`, `256`) or `old_word_ram_primitive_caps` (`one-word-load256 = 0`, `one-word-store256 = 0`) from `hashsmash-operation-gate-caps-v7.json`, with zero `neutral_K`, zero `exec()`, zero module imports, zero heap allocation, zero Python containers, zero recursion, zero floating point, and zero external libraries. **Crucial execution-model properties:** (1) `WALK_STEP_256` in Phase W is a **fixed static straight-line native gate-RAM program** (compiled offline once by Phases O1+O2 from SHA-256's public constants) whose `43,009` sequential instructions directly name compile-time fixed 256-bit word addresses `R[0..1018]` (`0`-gate `one-word-load256`/`one-word-store256`, zero runtime bytecode interpreter, zero instruction-fetch loop, zero opcode extraction, zero dynamic register indexing; its `172,036` B static code size is charged in the `<= 2^20` B code+data memory budget); (2) every dynamic RAM access across Phases O2, W, and R is explicitly lowered in Appendix B.0–B.4 to 256-bit word-aligned `one-word-load256` / `one-word-store256` with explicit bounds checks, effective word-address addition, alignment/shift extraction, masking, merge, and branch control (`add[32] + select[32]`) all charged in `gate-ledger.json`. The shipped file `experiments/r40_walkb.py` is the Python host verification harness emulating this machine (building `stream` in Python once to verify SHA-256 `920173fa...` and running `run_selftest`, `find_truncated_collision_vw`, and `run_organizer_mode` outside the charged gate-RAM execution path).

### 5.1 Online Search Limits and Phase A (Static Straight-Line 256-Lane Kernel `WALK_STEP_256`)

- Program-enforced batch limit: `B = 1331295236795379148542164930798362624` (`256 * B = 340811580619617062026794222284380831744` total Walk-B step evaluations), structured as an outer/middle 128-bit counter `B_mid = ceil(B / 2^32) = 309966326876398909031917558` wrapping an inner 32-bit loop `b_lo` of up to `2^32` batches (`run_attack_loop_counted`).
- `kernel_xor256`: `B * 33661` executions of `xor[256]` (cap `256`, `program_enforced_limit`, verified exact by `m256.c[0] == 33661` in `run_selftest`).
- `kernel_and256`: `B * 7288` executions of `and[256]` (cap `256`, `program_enforced_limit`, counting both `2746` `AND` and `4542` `ANDN` instructions; verified exact by `m256.c[1] == 7288`).
- `kernel_or256`: `B * 2060` executions of `or[256]` (cap `256`, `program_enforced_limit`, verified exact by `m256.c[2] == 2060`).
- `kernel_not256`: `B * 4668` executions of `not[256]` (cap `0`, `program_enforced_limit`, explicitly counting `4542` `ANDN` complements plus `126` output-polarity flips; verified exact by `m256.c[3] == 4668`).
- Static compile-time-addressed word accesses for `WALK_STEP_256` on fixed words `R[0..1018]`: `kernel_static_ld256 = B * 86018` (`one-word-load256`, cap `0`, two fixed operand reads per straight-line instruction) and `kernel_static_st256 = B * 43009` (`one-word-store256`, cap `0`, one fixed destination write per straight-line instruction).

### 5.2 Phase B (Stage-1 Parallel Filter `s1 = 12` and Inner/Middle Loop Control)

- Per batch (`<= B` times): Stage-1 checks `s1 = 12` fixed words `R[0..11]` via `11` `and[256]` (`stage1_and256 = B * 11`), `1` `not_equal[256]` (`stage1_ne256 = B`, cap `511`), and `1` PC branch (`add[32] + select[32]`). The inner 32-bit batch loop adds `1` `add[32]` (`b_lo += 1`), `1` `not_equal[32]` (`b_lo != end_lo`, cap `63`), and `1` PC branch (`add[32] + select[32]`). Totals: `hot_loop_add32 = B * 3` (cap `154`), `hot_loop_ne32 = B` (cap `63`), `hot_loop_sel32 = B * 2` (cap `96`).
- Every `2^32` batches (`<= B_mid = 309966326876398909031917558` bodies, `<= B_mid + 1` outer header checks): middle 128-bit counter `(bm_lo, bm_hi)`, final-chunk selector `(is_last, end_lo, chunk_lo)`, and unrolled 256-lane 128-bit age-cap check (`AGE_128[0..127]` at compile-time fixed word offsets, `2` lanes/word via compile-time fixed shift `128`, plus `<= CMAX = 7` cut restarts whose packed `LANE_TID`/`AGE_128` stores are charged in `table_meta_*`) execute at most `mid_loop_add64 = B_mid * 514` (cap `314`), `mid_loop_and64 = B_mid * 513` (`1` `is_last` AND + `512` limb-extraction masks on `AGE_128[0..127]`, cap `64`), `mid_loop_eq64 = B_mid * 260 + 1` (cap `127`), `mid_loop_ult64 = B_mid * 513 + 1` (cap `253`), `mid_loop_sel64 = B_mid + 64` (cap `192`), `mid_loop_br_add32 = B_mid * 257 + 128` (cap `154`), `mid_loop_cut_ult32 = 64` (cap `125`), `mid_loop_br_sel32 = B_mid * 258 + 128` (cap `96`), plus `mid_loop_age_ld256 = B_mid * 128` (`one-word-load256`, cap `0`), `mid_loop_age_st256 = B_mid * 128` (`one-word-store256`, cap `0`), and `mid_loop_age_pack_or256 = B_mid * 384` (`3` `or[256]` per 2-lane word to pack `(age_lo_0, age_hi_0, age_lo_1, age_hi_1)` at fixed shifts `0, 64, 128, 192`, cap `256`).

### 5.3 Phase C (Tier-2 Parallel Filter `s2 = 18`, Program-Enforced Limit `H1_CAP`)

- Whenever Stage-1 `acc != 0`, `run_attack_loop_counted` increments `(h1_lo, h1_hi)` and halts immediately if `h1 > H1_CAP = 83871599918108886358156390640296846` (charging `H1_CAP + 1` on every counter/guard op):
- `tier2_and256`: `83871599918108886358156390640296846 * 18` executions of `and[256]` (cap `256`).
- `tier2_ne256`: `83871599918108886358156390640296846` executions of `not_equal[256]` (cap `511`).
- `tier2_add64`: `(83871599918108886358156390640296846 + 1) * 2` (`add[64]`, cap `314`); `tier2_eq64`: `(83871599918108886358156390640296846 + 1) * 2` (`equal[64]`, cap `127`); `tier2_ult64`: `83871599918108886358156390640296846 + 1` (`unsigned_compare[64]`, cap `253`); `tier2_br_add32` and `tier2_br_sel32`: `(83871599918108886358156390640296846 + 1) * 2` each (cap `154` / `96`).

### 5.4 Phase D (Stage-2 80-Bit Zero Filter `H2_CAP`, Stage-3 Lane Extraction `H3_CAP`, Word-Aligned 5-Slot Table `TABLE[0..25885]`, and Packed Trail Metadata)

- **Stage-2 Parallel 80-Bit Zero Filter (`H2_CAP`)**: Whenever Tier-2 `acc != 0`, increments `(h2_lo, h2_hi)`, halts if `h2 > H2_CAP = 634811037442864965697367158317`, ORs the `80` fixed zero-check planes `_Z80_PLANES`, masks `acc = acc & ~z80`, and tests `acc != 0`: `stage2_or256 = 634811037442864965697367158317 * 79` (`or[256]`, cap `256`), `stage2_not256 = 634811037442864965697367158317` (`not[256]`, cap `0`), `stage2_and256 = 634811037442864965697367158317` (`and[256]`, cap `256`), `stage2_ne256 = 634811037442864965697367158317` (`not_equal[256]`, cap `511`), `stage2_ctrl_add64 = (634811037442864965697367158317 + 1) * 2` (`add[64]`, cap `314`), `stage2_ctrl_eq64 = (634811037442864965697367158317 + 1) * 2` (`equal[64]`, cap `127`), `stage2_ctrl_ult64 = 634811037442864965697367158317 + 1` (`unsigned_compare[64]`, cap `253`), `stage2_br_add32 = (634811037442864965697367158317 + 1) * 2` (`add[32]`, cap `154`), `stage2_br_sel32 = (634811037442864965697367158317 + 1) * 2` (`select[32]`, cap `96`).
- **Stage-3 Metered Lane Extraction, 12-Bit `< Tp` Window, 47-Bit Tag, and Branchless Lane Seed Restarts (`H3_CAP`, `tmax`, `n_slots`)**: Whenever Stage-2 `acc != 0`, increments `h3` and halts if `h3 > H3_CAP = 328190`. Every lane bit-read (`_get_bits_256` on fixed planes `_WIN12_PLANES`, `_TAG47_PLANES`) and branchless 256-plane lane seed injection (`_set_lane_256` across `<= n_slots = 129430` seeds) is metered directly: `stage3_ctz256 = 328190 * 256` (`ctz[256]`, cap `1526`), `stage3_sub256 = 328190 * 256` (`subtract[256]`, cap `1274`), `stage3_shl256 = 328190 * 256 + 129430` (`variable_logical_shift[256]`, cap `6137`), `stage3_and256 = 328190 * 256 * 13 + 129167 * 47 + 129430 * 256` (`and[256]`, cap `256`), `stage3_or256 = 129430 * 256` (`or[256]`, cap `256`), `stage3_not256 = 129430` (`not[256]`, cap `0`), `stage3_sel256 = 129430 * 256` (`select[256]`, cap `768`), `stage3_ne256 = 328190 * 257 + 328190 * 256 * 12 + 129167 * 47` (`not_equal[256]`, cap `511`), `stage3_or64 = 129167 * 48` (`or[64]`, cap `64`), `stage3_or32 = 328190 * 256 * 12` (`or[32]`, cap `32`), `stage3_and32 = 129430 * 256` (`and[32]`, cap `32`), `stage3_ne32 = 129430 * 256` (`not_equal[32]`, cap `63`), `stage3_xor32 = 129430 + 2` (`xor[32]`, cap `32`), `stage3_add32 = 328190 * 515 + 129167 * 4 + 4` (`add[32]`, cap `154`), `stage3_ult32 = 328190 * 257 + 129167 + 2` (`unsigned_compare[32]`, cap `125`), `stage3_sel32 = 328190 * 514 + 129167 + 2` (`select[32]`, cap `96`).
- **256-Bit Word-Aligned 5-Slot-Per-Word DP Table Scan & Branchless Insert (Appendix B.3, `NW = 25886`, `tmax = 129167`, `N_SCAN = tmax * NW = 3343616962`)**: Each word iteration loads one aligned 256-bit word `TABLE[wi]` via bounds-checked `one-word-load256`, extracts all `5` aligned 48-bit slots at compile-time fixed shifts `0, 48, 96, 144, 192` (`0` gates) via `5 and[64]`, compares via `5 equal[64]`, reduces via `5 or[64]` + `5 select[32]`, and branches (`<= 6 add[32], 2 ult[32], 9 sel[32]` total/word). Each insert (`<= tmax` times) computes `(twi, tsl) = (tid // 5, tid % 5)` (`1 udiv[32] + 1 urem[32]`), loads `TABLE[twi]`, builds all 5 fixed-shift masked-merge candidates (`5 and[256] + 5 or[256]`), selects via `5 eq[32] + 5 sel[256]`, and writes back via bounds-checked `one-word-store256`. Charged categories: `table_ld256 = 3343746129` (`one-word-load256`, cap `0`), `table_st256 = 129167` (`one-word-store256`, cap `0`), `table_and64 = 16718084810` (`and[64]`, cap `64`), `table_eq64 = 16718084810` (`equal[64]`, cap `127`), `table_or64 = 16718084810` (`or[64]`, cap `64`), `table_add32 = 20063768444` (`add[32]`, cap `154`), `table_ult32 = 6688008926` (`unsigned_compare[32]`, cap `125`), `table_sel32 = 30093585994` (`select[32]`, cap `96`), `table_udiv32 = 129167` (`unsigned_divide[32]`, cap `12063`), `table_urem32 = 129167` (`unsigned_remainder[32]`, cap `12063`), `table_eq32 = 645835` (`equal[32]`, cap `63`), `table_ins_and256 = 645835` (`and[256]`, cap `256`), `table_ins_or256 = 645835` (`or[256]`, cap `256`), `table_ins_sel256 = 645835` (`select[256]`, cap `768`).
- **Packed Trail Metadata `LANE_TID[0..31]` & `AGE_128[0..127]` Dynamic Accesses (`<= n_meta = 4 * n_slots = 517720` calls to Appendix B.0 `LOAD_PACKED_2POW`/`STORE_PACKED_2POW`)**: Conservatively priced at worst-case `STORE_PACKED_2POW` per access: `table_meta_ld256 = 517720` (`one-word-load256`, cap `0`), `table_meta_st256 = 517720` (`one-word-store256`, cap `0`), `table_meta_vsh256 = 1035440` (`variable_logical_shift[256]`, cap `6137`), `table_meta_not256 = 517720` (`not[256]`, cap `0`), `table_meta_and256 = 517720` (`and[256]`, cap `256`), `table_meta_or256 = 517720` (`or[256]`, cap `256`), `table_meta_and64 = 517720` (`and[64]`, cap `64`), `table_meta_and32 = 517720` (`and[32]`, cap `32`), `table_meta_add32 = 2070880` (`add[32]`, cap `154`), `table_meta_ult32 = 1035440` (`unsigned_compare[32]`, cap `125`), `table_meta_sel32 = 1035440` (`select[32]`, cap `96`).

### 5.5 Phase E (Word-Aligned Two-Pass Checkpoint Recovery `CK = 1` and Deterministic Trail Seeding via Static 32-Bit `RecProg`)

- On the first matching DP tag `(tid_a, tid_b)`, `RECOVER_2PASS` (Appendix B.4) reuses `TABLE[0..25885]` directly as `chk_a[0..12941]` and `chk_b[0..12941]` (**1 exact aligned 256-bit word per checkpoint state**, stride `D_chk = ceil(cr / kchk) = 3036176920897655068792799927737` where `cr = 39294201710257451900316416664760442`). Pass 1 walks each trail at most `cr` steps (`<= 2 * cr` calls, storing `<= 25888` aligned 256-bit checkpoint words via `ST_CHK` on countdown `rem_d == 0`); 14-level binary search + alignment loads `<= 64` aligned 256-bit checkpoint words via `LD_CHK` and runs `eval_at`; lockstep finds `(pa, pb)` (`rec_calls = 78640018428170163936802310928292413`). Including `n_slots = 129430` deterministic trail-seed evaluations (`_trail_seed_y8`) plus `2` seed recomputations gives `rec_calls_total = rec_calls + 129430 + 2 = 78640018428170163936802310928421845`.
- Each 1-lane `rec_eval_1lane` call executes exact static straight-line 32-bit ops (`0` dynamic RAM addresses, `0` branches, verified under `Mach(check=True)`): `274` `xor[32]`, `81` `and[32]`, `25` `or[32]`, `1` `not[32]`, `266` `add[32]`, `1` `subtract[32]` (`53,278` gates/call). Charged categories: `rec_xor32 = 78640018428170163936802310928421845 * 274`, `rec_and32 = 78640018428170163936802310928421845 * 81`, `rec_or32 = 78640018428170163936802310928421845 * 25`, `rec_not32 = 78640018428170163936802310928421845 * 1`, `rec_add32 = 78640018428170163936802310928421845 * 266`, `rec_sub32 = 78640018428170163936802310928421845 * 1`.
- **Exhibited 256-bit word-aligned checkpoint loads/stores (`ST_CHK` `<= 25888` times, `LD_CHK` `<= 64` times, Appendix B.4)**: `rec_chk_st256 = 25888` (`one-word-store256`, cap `0`), `rec_chk_ld256 = 64` (`one-word-load256`, cap `0`), `rec_chk_or256 = 181216` (`7` `or[256]` per `ST_CHK` packing 8 words at compile-time fixed shifts `0,32..224`, cap `256`), `rec_chk_and32 = 512` (`8` `and[32]` per `LD_CHK` unpacking 8 words, cap `32`), plus bounds checks/addressing (`2 add[32], 1 ult[32], 1 sel[32]` per load/store) included in `rec_ctrl_*` below.
- Recovery loop control, 128-bit step counters & stride countdown, 128-bit shift-subtract division `(q_diff, r_diff) = divmod128(diff, D_chk)` (`128` iterations), DP/state equality checks, checkpoint address bounds checks, and final `enc_invert_digest` + `build_128b_msg` (`< 1,000` 32-bit ops; final 3-block `COMPRESS40` verification charged in `target_compressions`): bounded by `rec_ctrl_iters = 78640018428170163936802310928309451` outer iterations and charged as `rec_ctrl_add64 = 78640018428170163936802310928309451 * 2`, `rec_ctrl_sub64 = 78640018428170163936802310928309451 * 2`, `rec_ctrl_eq64 = 78640018428170163936802310928309451 * 2`, `rec_ctrl_ult64 = 78640018428170163936802310928309451 * 2`, `rec_ctrl_or64 = 78640018428170163936802310928309451`, `rec_ctrl_sel64 = 78640018428170163936802310928309451`, `rec_ctrl_add32 = 78640018428170163936802310928309451 * 6`, `rec_ctrl_and32 = 78640018428170163936802310928309451 * 8`, `rec_ctrl_eq32 = 78640018428170163936802310928309451 * 8`, `rec_ctrl_ult32 = 78640018428170163936802310928309451 * 2`, `rec_ctrl_sel32 = 78640018428170163936802310928309451 * 4`.

### 5.6 Phase F (Exhibited Deterministic Offline Preprocessing `O1 + O2`, `preprocessing_log2 = 42.59`)

- `target_compressions`: `4294967312` (`2^32 + 16`) literal 40-step SHA-256 compressions (`N = 69,058` gates each): `4294967296` compressions for `OFFLINE_MINE_B0` (`idx in [0, 2^32)`, Appendix B.1), `1` compression for setup `CV_1 = compress40(IV, B_0)`, `6` compressions for final complete 3-block verification of the emitted 128-byte pair `(M_a, M_b)`, plus `9` spare margin.
- **Phase O1 (`OFFLINE_MINE_B0`, Appendix B.1, `< 16 KiB` RAM)**: For `4294967296` `B_0` blocks × `384` zero-gate variants (`1649267441664` variant evaluations), register-only algebraic inversion (`r = 0..7`), `CW_MSG[16..23]` derivation, coupled `add2c` scoring, and best-candidate selection are strictly bounded per variant by `preproc_b0_add32 = 1649267441664 * 512` (`add[32]`, cap `154`), `preproc_b0_sub32 = 1649267441664 * 384` (`subtract[32]`, cap `154`), `preproc_b0_xor32 = 1649267441664 * 256` (`xor[32]`, cap `32`), `preproc_b0_and32 = 1649267441664 * 128` (`and[32]`, cap `32`), `preproc_b0_or32 = 1649267441664 * 64` (`or[32]`, cap `32`), `preproc_b0_ctz32 = 1649267441664 * 256` (`ctz[32]`, cap `137`), `preproc_b0_ult32 = 1649267441664 * 256` (`unsigned_compare[32]`, cap `125`), and `preproc_b0_sel32 = 1649267441664 * 256` (`select[32]`, cap `96`).
- **Phase O2 (`COMPILE_KERNEL`, Appendix B.0 + B.2, `634,976` B 256-Bit Word-Aligned RAM `<< 2^20` B)**: Offline deterministic 2-pass flat-array DAG compilation and zero-move register allocation emitting the fixed static straight-line native program `WALK_STEP_256` (`43,009` instructions, `<= comp_nodes = 45057` nodes). Every packed array access (`dag` 4x64b/word, `reg_of` 16x16b/word, `out_code` 8x32b/word, aux arrays) executes Appendix B.0 `LOAD_PACKED_2POW` (`<= 300`/node) or `STORE_PACKED_2POW` (`<= 16`/node). Charged categories per node: `preproc_compile_ld256 = 45057 * 320` (`one-word-load256`, cap `0`), `preproc_compile_st256 = 45057 * 16` (`one-word-store256`, cap `0`), `preproc_compile_vsh256 = 45057 * 352` (`variable_logical_shift[256]`, cap `6137`), `preproc_compile_not256 = 45057 * 16` (`not[256]`, cap `0`), `preproc_compile_and256 = 45057 * 16` (`and[256]`, cap `256`), `preproc_compile_or256 = 45057 * 16` (`or[256]`, cap `256`), `preproc_compile_and64 = 45057 * 320` (`and[64]`, cap `64`), `preproc_compile_add32 = 45057 * 2048` (`add[32]`, cap `154`), `preproc_compile_ult32 = 45057 * 1024` (`unsigned_compare[32]`, cap `125`), `preproc_compile_eq32 = 45057 * 512` (`equal[32]`, cap `63`), `preproc_compile_or32 = 45057 * 256` (`or[32]`, cap `32`), `preproc_compile_and32 = 45057 * 512` (`and[32]`, cap `32`), `preproc_compile_sel32 = 45057 * 1024` (`select[32]`, cap `96`).
- **Combined Phase F Preprocessing Total**: `4294967312 * 69,058 + 402368479207882752 + 125592963168 = 402665206653478016` Boolean gates = `log2(402665206653478016 / 60,998) = 42.585884 <= 42.59` canonical complete-hash equivalents (`preprocessing_log2 = 42.59` in `claim.json`, fully included in `B_gates`).

## 6. Success Probability Analysis: Fixed-Target Coin Space, Idealized Random-Mapping Theorem (Lemma 2A), and Exploratory Transfer Heuristic `H1-random-walk-tail`

**1. Required Fixed-Target Algorithmic Coin Space (`P_alg`)**: In strict compliance with `benchmark.cost_model.probability_space` (*fresh independent algorithmic coins, fixed selected target*), the target `sha256-r40` (and thus `WalkB: {0, 1}^256 -> {0, 1}^256`) is **fixed and deterministic**. At online attack start, the bounded gate-RAM algorithm `A` draws a single fresh 256-bit uniform random base seed `seed8 ~ Uniform({0, 1}^256)` via the `0`-gate `RAND` oracle (`independent-uniform-random256`), and initializes trail `tid in {0, ..., n_slots - 1}` at `seed(tid) = WalkB(seed8[0] ^ tid, seed8[1..7])` (`_trail_seed_y8`). For ANY fixed deterministic map `f: {0, 1}^256 -> {0, 1}^256`, the true algorithmic success probability over fresh algorithmic coins is the well-defined scalar fraction `P_alg(f) := Pr_{seed8 ~ Uniform({0, 1}^256)}[A^f(seed8) outputs a valid distinct 128-byte collision] in [0, 1]`. **Important mathematical distinction**: for fixed `f = WalkB` and a 256-bit coin `seed8`, the entire execution transcript is a deterministic function of `seed8` and has support at most `2^256`; we therefore **never** claim that fixed `WalkB` literally produces independent uniform outputs under `seed8`. Instead, we separate the exact theorem in the idealized random-mapping reference space `(F, seed8)` (Lemma 2A) from the single declared exploratory transfer heuristic `H1-random-walk-tail` below.

**2. Idealized Random-Mapping Reference Space `(F, seed8)` and Fubini Identity**: Consider the standard van Oorschot-Wiener (J. Cryptology 1999) reference experiment on the **product probability space `(F, seed8)`**, where `F ~ Uniform({0, 1}^256 -> {0, 1}^256)` is an idealized uniform random mapping (support size `(2^256)^(2^256)`) drawn independently of `seed8 ~ Uniform({0, 1}^256)`, and our exact same bounded algorithm `A^F(seed8)` calls `F` in place of `WalkB`. On this product space `(F, seed8)`, distinct fresh (previously unqueried) calls to `F` genuinely return conditionally independent `Uniform({0, 1}^256)` values, so all birthday, geometric-delay, and adaptive filtration MGF bounds in Lemma 2A hold as **exact unconditional theorems** yielding `P_ideal := Pr_{F, seed8}[A^F(seed8) succeeds]`. Moreover, by **Fubini's theorem**, `P_ideal = E_F[P_alg(F)]`: the idealized random-mapping bound is literally the exact expectation of the fixed-target single-seed algorithmic success probability `P_alg(F)` across all maps `F: {0, 1}^256 -> {0, 1}^256`.

**3. Declared Exploratory Transfer Heuristic (`H1-random-walk-tail`, sole score-critical heuristic)**: Because `sha256-r40` is a concrete fixed cryptographic hash function, proving `P_alg(WalkB) >= 0.39` unconditionally without an unproven cryptographic assumption on 40-round SHA-256 is an open problem shared by all generic van Oorschot-Wiener collision attacks. Under `lane = exploratory`, we declare the **scalar event-probability transfer hypothesis** `H1-random-walk-tail`: namely, that the fixed deterministic 40-round SHA-256 map `WalkB` behaves as a typical member of the function ensemble with respect to this collision-finding event up to at most a `1%` multiplicative collision-hazard deficit, i.e., **`P_alg(WalkB) >= P_ideal(eps = 0.01) >= 0.390000001000 >= 0.39`**. This heuristic makes a macroscopic scalar inequality claim on `P_alg(WalkB) in [0, 1]` in the required single-seed fixed-target probability space, without asserting impossible multi-output independence within a `2^256`-element sample space.

**Lemma 2A (Unconditional Lower Bound on `P_ideal` in the Idealized Random-Mapping Product Space `(F, seed8)`)**: With parameters `s1 = 12, s2 = 18, Tp = 1962, B = 1331295236795379148542164930798362624, tmax = 129167, CMAX = 7, KR = 14.5, KAPPA = 24, H1_CAP = 83871599918108886358156390640296846, H2_CAP = 634811037442864965697367158317, H3_CAP = 328190`, the idealized random-mapping success probability `P_ideal = Pr_{F, seed8}[A^F(seed8) succeeds] = E_F[P_alg(F)]` satisfies:

```text
P_ideal >= P(coll AND DP by B) - P_same - P_2nd_cycle - P_active_delay - P_rec - P_any_cut - P_key - P_table - P_seed - P_h1 - P_h2 - P_h3
```

**Proof of Lemma 2A (In Product Space `(F, seed8)` — Exhaustive Event Decomposition + Adaptive Filtration MGF Domination)**:
1. **Exact Summation-by-Parts Birthday Collision-and-DP Term**: In `(F, seed8)`, let `S(t) = prod_{j=0}^{256*t - 1} (1 - j / 2^256)` be the exact probability that the first `256 * t` step evaluations of `F` contain no collision of any kind. Since `1 - x <= exp(-x)`, `S(t) <= U(t) := exp(-(256*t)*(256*t - 1) / 2^257)`, so `1 - S(t) >= 1 - U(t)` for every `t`. Partition `[0, B]` into `M` slices `0 = t_0 < t_1 < ... < t_M = B` (`50` coarse slices on `[0, B - 14*L]` and `350` fine slices on `[B - 14*L, B]`) and set `w_k = (1 - theta)^(B - t_k)`. When the first collision occurs at batch `T in (t_{k-1}, t_k]` between two distinct trails `A != B` (after excluding `E_same`, `E_2nd_cycle`, `E_active_delay`, `E_any_cut`, and `E_seed` below), trail `A` has already terminated at a DP `D` (since `E_any_cut` did not occur) or reaches `D` via fresh queries of `F`, and the remaining forward distance from the collision point `x*` to `D` has exact distribution `Geom(theta)` under `F`, so hitting `D` by batch `B` has probability `>= 1 - w_k`. By exact summation by parts (`w_M = 1`):
   `P(coll AND DP by B) >= sum_{k=1}^{M} (S(t_{k-1}) - S(t_k)) * (1 - w_k) = sum_{k=1}^{M-1} (1 - S(t_k)) * (w_{k+1} - w_k) >= sum_{k=1}^{M-1} (1 - U(t_k)) * (w_{k+1} - w_k)`.
   Evaluated in 60-digit Decimal arithmetic (`certify_plan` in `experiments/r40_walkb.py`), this yields `1 - P_no_coll = 0.394412627704827` and effective delay loss `P_delay = 0.001261455074153`.
2. **Same-Trail Self-Collision / DP-Free Cycle Exclusion (`P_same`)**: Explicitly excludes the failure mode in which ANY of the `<= n_slots` trails collides with one of its own earlier states before hitting a DP (entering an already-traversed DP-free cycle with no fresh Bernoulli DP trials and no stored endpoint pair). Non-circular proof in `(F, seed8)`: along any trail `r`, at step `k >= 0`, conditioned on no prior DP and no prior self-collision, `x_1, ..., x_k` are `k` distinct non-DP states (probability `<= (1 - theta)^k`) and `x_k` is fresh, so `P(F(x_k) in {x_0, ..., x_k}) = (k + 1) / 2^256`. Summing over `k = 0..infty` gives `(1 / 2^256) * sum_{k=0}^infty (k + 1) * (1 - theta)^k = L^2 / 2^256` per trail. Union bound over all `<= n_slots = 129430` trails started during the entire run yields **`P_same <= n_slots * L^2 / 2^256 = 8.208749391795283e-6`**.
3. **Post-Collision Second-Collision / Cycle Exclusion (`P_2nd_cycle`)**: Explicitly excludes the event that after the first collision at `(T, x*)` between distinct trails `A != B`, the forward continuation from the current head of `A` hits ANY of the `<= E = 256 * B` previously visited states before reaching a DP. At step `k >= 0` along the fresh continuation of `F`, survival without prior DP or second collision is `<= (1 - theta)^k` and hitting any of `<= E + k` visited states has probability `<= (E + k) / 2^256`. Summing `k = 0..infty` yields **`P_2nd_cycle <= (E * L + L^2) / 2^256 = 7.976261333264625e-6`**. On the complement of `E_same U E_2nd_cycle`, the first collision is strictly cross-trail (`A != B`) and the merged trajectory never cycles before reaching a DP.
4. **Active-Other-Trail Extra Lag Exclusion (`P_active_delay`)**: If the first collision at batch `T` hits another currently active (unfinished) trail `A != B` whose head is `Delta <= a_{T, l'}` steps ahead of `x*`, trail `B` arrives at the shared DP `Delta` batches after trail `A` (at `T + R + Delta`). For any fixed batch `T = B - m`, lane `l`, and other lane `l' != l`, `a_{T, l'}` satisfies `P(a_{T, l'} = a) <= theta*(1 - theta)^a` (`a < T`) and `P(a_{T, l'} = T) = (1 - theta)^T`, independently of future fresh queries of `F` (`R ~ Geom(theta)`). Summing `a * P(a_{T, l'} = a) * (1 - theta)^{max(0, m - a)}` over `a >= 1` and then over all `m = 0..B-1` yields `< 4 * L^2`. Union bound over all `256 * 255` ordered lane pairs gives **`P_active_delay <= 4 * 256 * 255 * L^2 / 2^256 = 1.656083320084667e-5`**.
5. **Unconditional Recovery Length Cap (`P_rec`)**: By union bound over the two length-biased colliding trails exceeding `cr = ceil(14.5 * L) = 39294201710257451900316416664760442` (dropping `(1 - P_no_coll)` for an unconditional upper bound), **`P_rec <= 2 * (1 - theta)^(cr - 1) * (1 + (cr - 1) * theta / (1 - theta)) = 0.000015634777540`**.
6. **Zero-Age-Cut Event (`P_any_cut`)**: With `KAPPA = 24` (`c_age = ceil(24 * L) = 65038678692839920386730620686500041`), union bound over ALL `<= n_slots` trails bounds the probability that EVEN ONE trail in the entire run reaches `c_age` by **`P_any_cut <= n_slots * (1 - theta)^c_age = 4.886156640660436e-6`**. On its complement, zero age cuts occur (`CMAX` never triggers, and every earlier finished trail terminated cleanly at a DP).
7. **False 47-Bit Key Match (`P_key`)**: Union bound over all `binom(tmax, 2)` stored trail pairs in the 48-bit (`47` random bits + `1` nonzero bit) sentinel table gives **`P_key <= tmax*(tmax - 1) / 2^48 = 5.927342073874797e-5`**. On its complement, the first matching tag is guaranteed to be a true DP collision.
8. **Adaptive Filtration & MGF Supermartingale Coupling for Table Overflow (`P_table`) and All Filter Caps (`P_h1, P_h2, P_h3`) — Zero Batch-Independence Assumption**: Working strictly in the product space `(F, seed8)`, lane merges, DP terminations, restarts, and repeated states are adaptive, so we do NOT assume batch indicators are independent across batches. Instead, we prove exact Binomial Chernoff tails via sequential filtration + multiplicative MGF supermartingale domination: (i) *Adaptive merge count `C_tot <= 60`*: let `G_{j-1}` be the sigma-algebra generated by `seed8` and all `F`-outputs revealed prior to the `j`-th step evaluation (`j = 1..E`, `E = 256 * B`), and let `M_j in {0, 1}` indicate that evaluation `j` queries a fresh input whose `F`-output collides with a previously visited state. Conditioned on `G_{j-1}`, `P(M_j = 1 | G_{j-1}) <= (j - 1) / 2^256 < E / 2^256 =: q_c` almost surely (being `0` whenever evaluation `j` is non-fresh). By tower-property induction on the MGF, `E[exp(lambda * sum_{j=1}^E M_j)] = E[prod_{j=1}^E E[exp(lambda * M_j) | G_{j-1}]] <= (1 - q_c + q_c * exp(lambda))^E` for all `lambda > 0`, so `C_tot <=_st Bin(E, q_c)` (`mu_c = E^2 / 2^256 < 1.0`), giving `P(C_tot > 60) < exp(-150) < 10^-65` (asserted in `certify_plan`). (ii) *Per-trail fresh filter bounds*: along any trail `r in {1..n_slots}` on the complement of `E_same U E_any_cut`, let `H_{r,i-1}` be the history before step `i < c_age` of trail `r`; the indicator `U_{r,i}` that step `i` is fresh and hits an `s`-bit filter (`s in {12, 30, 110}`) satisfies `P(U_{r,i} = 1 | H_{r,i-1}) in {0, 2^-s} <= 2^-s` a.s., so `sum_{i<c_age} U_{r,i} <=_st Bin(c_age, 2^-s)`. Chernoff + union bound over all `n_slots = 129430` trails certifies (failure `< 10^-80`) that no trail exceeds `M_1 = ceil(1.5 * c_age / 2^12)`, `M_2 = ceil(2 * c_age / 2^30)`, or `M_3 = 250` fresh filter hits. (iii) *Adaptive batch-level MGF supermartingale for `H1_CAP, H2_CAP, H3_CAP` and `DP_actual`*: for each batch `t in {1..B}`, let `F_{t-1}` be the filtration generated by `seed8` and all `F`-outputs revealed before batch `t`, and let `k_t in {0, ..., 256}` be the `F_{t-1}`-measurable count of distinct fresh inputs among the 256 lanes in batch `t`. Let `Y_t^(r) in {0, 1}` indicate that at least one of those `k_t` fresh lanes triggers the `r`-bit filter (`r in {12, 30, 110}`). Conditioned on `F_{t-1}`, the `k_t` fresh `F`-outputs are mutually independent `Uniform({0, 1}^256)` in `(F, seed8)`, so **`P(Y_t^(r) = 1 | F_{t-1}) = 1 - (1 - 2^-r)^{k_t} <= 1 - (1 - 2^-r)^256 =: p_r` almost surely**, regardless of adaptive merges, DPs, or restarts. By tower-property MGF induction, `E[exp(lambda * sum_{t=1}^B Y_t^(r))] <= (1 - p_r + p_r * exp(lambda))^B` for all `lambda > 0`, proving `sum_{t=1}^B Y_t^(r) <=_st Bin(B, p_r)` without any independence assumption across batches. Identically, fresh DP indicators `Z_j` satisfy `P(Z_j = 1 | G_{j-1}) <= theta` a.s., so `sum_{j=1}^E Z_j <=_st Bin(E, theta)`. Every batch's total filter trigger indicator is at most `Y_t^(r) + (re-traversed lanes in batch t hitting the r-bit filter)`. On `{C_tot <= 60}`, each of the `<= 60` merges re-traverses a suffix of one `< c_age`-step fresh DP-terminated trail, adding at most `60` repeated DPs and at most `60 * M_k` filter triggers (`k = 1, 2, 3`). Therefore `DP_actual <=_st Bin(E, theta) + 60` yields **`P_table <= P(Bin(E, theta) > tmax - 60) + 10^-60 = 7.317087712702045e-20`** (for `mu = 125763.285775 < tmax - 60 = 129107`), and all three residual fresh filter margins `H1_CAP - 60*M_1`, `H2_CAP - 60*M_2`, `H3_CAP - 60*M_3` have verified exact MGF-Chernoff exponents `> 1,000` (`certify_plan`), bounding `P(C_tot > 60) + P(trail filter tail) + P_h1 + P_h2 + P_h3 <= 4e-60`.
9. **Seed-Hit / Seed-Collision Degeneracy (`P_seed`)**: In `(F, seed8)`, landing on any of `<= n_slots` distinct trail seeds or any two seeds colliding at step 0 has probability **`P_seed <= n_slots * (E + n_slots) / 2^256 = 3.809521286829096e-34`**.
10. **Certified Idealized Bound & Transfer to Fixed `sha256-r40`**: On the intersection of the collision-and-DP event with the complements of all 9 failure events above, two distinct trails `A != B` collide at a non-seed state `x*` with distinct predecessors `pa != pb`, both reach their shared DP `D` by batch `B` with lengths `<= cr`, trigger the first tag match, and `RECOVER_2PASS` deterministically recovers `(pa, pb)` yielding distinct colliding 128-byte messages `B_0 || B_1(pa)` and `B_0 || B_1(pb)`. Subtracting all failure terms proves unconditionally in `(F, seed8)` that **`E_F[P_alg(F)] = P_ideal >= 0.393038632431829 > 0.393`** and **`P_ideal(eps = 0.01) >= 0.390000001000000 >= 0.39`** under a `1%` multiplicative hazard deficit. Applying the declared exploratory transfer heuristic `H1-random-walk-tail` yields **`P_alg(WalkB) >= P_ideal(eps = 0.01) >= 0.39`** for fixed `sha256-r40` over `seed8 ~ Uniform({0, 1}^256)` (Q.E.D.).

### 6.1 Hazard-Deficit Sensitivity Audit (1% Deficit Buffer Built In)

Because `certify_plan` chooses `(Tp, B)` subject to `P_F(eps = 0.01) >= 0.390000001`, the claimed `success_probability = 0.39` remains strictly certified even under a full `1%` multiplicative collision-hazard deficit (`eps = 0.01`):

| Hazard deficit `eps` | Certified `P_F(eps)` | vs. `0.39` target |
| ---: | ---: | --- |
| `0.00` (ideal) | `0.393038632432` | **`+0.003039` above `0.39`** |
| `0.01` | `0.390000001000` | **`>= 0.39` (certified)** |
| `0.05` | `0.377692557670` | `-0.012307` |
| `0.10` | `0.361958402685` | `-0.028042` |
| `0.25` | `0.312328067555` | `-0.077672` |

## 7. Empirical Verification Summary

Two isolated organizer experiments (`experiments/manifest.json`) execute `experiments/r40_walkb.py` under deterministic SHA-256 seeds:
1. `r40-walkb-n10`: Trial 0 executes the full deterministic self-test (`mine_b0_prefix(3817273230, 1)` exact `coupled_cost = 1,023`, `256/256` bit-sliced lane parity vs complete 128-byte FIPS 180-4 `sha256-r40`, exact `PH = 43,009` / `REGISTERS = 1,019` / `0` moves, exact static 32-bit `RecProg` parity and `53,278`-gate count with `0` dynamic addresses and `0` branches, 3-step chained parity, `Mach(check=True)` bounded search loop + metered `_set_lane_256`/`_get_bits_256` compliance, `20/20` two-pass checkpointed recovery parity across `kchk=16` vs `kchk=3`, itemized RAM `1,048,516 B <= 2^20 B`, and 60-digit Lemma-2 certification `P_F = 0.393038632432` with `P_F(eps = 0.01) = 0.390000001000 >= 0.39`). All `256/256` trials produce distinct 128-byte pairs colliding on the low 10 bits of complete `sha256-r40` via Walk-B and two-pass checkpoint recovery.
2. `r40-walkb-kernel-audit`: Trial 0 audits the exact 4-opcode kernel breakdown and runs `audit_fullwidth_walkb(kernel, 128)` — **`32,768` chained evaluations of the actual full-width 256-bit `WalkB` iteration** (`8,388,608` output bits, observing bit-1 fraction `0.500180` vs `0.500000`, consecutive-step avalanche `128.018/256` vs `128.000`, `8`-bit prefix hits `125` vs expected `128`, and `12`-bit Stage-1 filter hits `3` vs expected `8`; this finite-scale check supports diffusion plausibility on the real 256-bit `WalkB` map without claiming to prove `H1-random-walk-tail` at `2^128` scale). Trials `1..255` independently verify Walk-B post-bijection equivalence and produce `256/256` distinct 128-byte pairs colliding on the low 8 bits of complete `sha256-r40`.

## Appendix A: Exact Verbatim 60-Digit Certificate Values

```text
B0_IDX              = 3817273230
VAR384              = 102
COUPLED_COST        = 1023 (vs std_IV 1214, saved 191)
B0_W                = ['0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0x0', '0xe386f78e']
CV1                 = ['0x28e7d6ea', '0x197c5903', '0xcc9f20f3', '0x6010a8ac', '0x868a18db', '0xebd15c14', '0x4f0bab2c', '0xb6b357ad']
W_PRE               = ['0xa246fe47', '0x444a9eb4', '0xdd1e8ca5', '0x969159e2', '0x7366aeb1', '0x785e34d5', '0x16bdaecc', '0x84e47452']
OFF_SHIFT           = {}
PH                  = 43009 (xor=33661, and=2746, or=2060, andn=4542, out_not=126)
REGISTERS           = 1019 (peak_live=1019, moves=0, code_bytes=172036, sha256=920173faac4d3a6afc05cc8346849f739df251f57066f47b07693d8b0a2e1c41)
RecProg_1lane_gates = 53278 (xor32=274, and32=81, or32=25, not32=1, add32=266, sub32=1)
phase_O1_mem_bytes  = 16384 (<= 1048576)
phase_O2_mem_bytes  = 634976 (<= 1048576)
phase_W_R_mem_bytes = 1048516 (<= 1048576)
table_bytes         = 828352 (nw_tbl=25886 aligned 256b words, n_slots=129430, tmax=129167, kchk=12942)
s1, s2, Tp, KR      = 12, 18, 1962, 14.5
KAPPA, CMAX         = 24, 7
B                   = 1331295236795379148542164930798362624
B_mid               = 309966326876398909031917558
H1_CAP              = 83871599918108886358156390640296846
H2_CAP              = 634811037442864965697367158317
H3_CAP              = 328190
cr                  = 39294201710257451900316416664760442
D_chk               = 3036176920897655068792799927737
rec_calls           = 78640018428170163936802310928292413
rec_calls_total     = 78640018428170163936802310928421845
c_age               = 65038678692839920386730620686500041
P_F                 = 0.393038632431829
P_no_coll           = 0.605587372295173
P_delay             = 0.001261455074153
P_same              = 8.208749391795283e-6
P_2nd_cycle         = 7.976261333264625e-6
P_active_delay      = 1.656083320084667e-5
P_rec               = 0.000015634777540
P_any_cut           = 4.886156640660436e-6
P_key               = 5.927342073874797e-5
P_table             = 7.317087712702045e-20
P_seed              = 3.809521286829096e-34
preprocessing_log2  = 42.59 (exact 42.585884)
```

## Appendix B: Complete Exhibited 256-Bit Supplied-Address Gate-RAM Programs

### B.0 Exhibited 256-Bit Word-Packed Subroutines (`LOAD_PACKED_2POW`, `STORE_PACKED_2POW`)

Used by Phase O2 (`dag` 4x64b/word, `reg_of` 16x16b/word, `out_code` 8x32b/word, aux arrays) and Phase W trail metadata (`LANE_TID` 8x32b/word, `AGE_128` 2x128b/word). Here `k = log2(256 / w_bits)` and `sh = log2(w_bits)` are compile-time constants (`fixed_shift = 0` gates):
```text
LOAD_PACKED_2POW(base, nw, idx, k, sh, mask_w):
  01  wi = idx >> k; lane = and32(idx, (1<<k)-1); bit_off = lane << sh      ; 1 and32 (fixed shifts 0)
  02  ea = add32(base, wi); ok = ult32(wi, nw); IF NOT br(ok): HALT         ; 2 add32, 1 ult32, 1 sel32
  03  w  = one-word-load256(ea)                                             ; 0-gate aligned word load
  04  val = and64(wrap64(variable_logical_shift_r256(w, bit_off)), mask_w)  ; 1 vsh256 (6137), 1 and64 (64)

STORE_PACKED_2POW(base, nw, idx, k, sh, mask_w, val):
  01  wi = idx >> k; lane = and32(idx, (1<<k)-1); bit_off = lane << sh      ; 1 and32
  02  ea = add32(base, wi); ok = ult32(wi, nw); IF NOT br(ok): HALT         ; 2 add32, 1 ult32, 1 sel32
  03  w  = one-word-load256(ea)                                             ; 0-gate aligned word load
  04  smask = variable_logical_shift_l256(mask_w, bit_off)                  ; 1 vsh256 (6137)
  05  sval  = variable_logical_shift_l256(val,    bit_off)                  ; 1 vsh256 (6137)
  06  w_new = or256(and256(w, not256(smask)), sval)                         ; 1 not256 (0), 1 and256 (256), 1 or256 (256)
  07  ea2 = add32(base, wi); ok2 = ult32(wi, nw); IF NOT br(ok2): HALT      ; 2 add32, 1 ult32, 1 sel32
  08  one-word-store256(ea2, w_new)                                         ; 0-gate aligned word store
```

### B.1 Phase O1: `OFFLINE_MINE_B0` (`< 16 KiB` RAM, Register-Only, `2^32` Compressions)

```text
00  best_cost = 99999; best_idx = 0; best_vi = 0
01  FOR idx = 0 .. 4294967295:                                 ; exact 2^32 iterations
02    B0_W[0..14] = 0; B0_W[15] = idx & 0xFFFFFFFF
03    CV1[0..7] = COMPRESS40(IV, B0_W)                         ; 1 literal compression -> 2^32 in target_compressions
04    FOR vi = 0 .. 383:                                       ; exact 384 variants (register-only)
05      decode (mode,rc,fC,r9,fr9,fe5,fa5,fa6) from vi -> C, a_tgt[0..7]
06      A[0..3]=CV1[3..0]; E[0..3]=CV1[7..4]
07      FOR r = 0 .. 7: t1 = a_tgt[r]-(S0(a)+Maj(a,b,c)); w_pre[r] = t1-h-S1(e)-Ch(e,f,g)-K40[r]; A[r+4]=a_tgt[r]; E[r+4]=d+t1
08      cw_msg[16..22] = s0(w_pre[t-15]) + w_pre[t-16]; cw_msg[23] = w_pre[7]
09      score coupled add2c_cost across k=10..15 (S in cands, r in 0..4) & (16,23) -> tot_c
        ; strictly <= (512 add32, 384 sub32, 256 xor32, 128 and32, 64 or32, 256 ctz32, 256 ult32, 256 sel32) per variant
10      is_lt = ult32(tot_c, best_cost); best_cost = sel32(is_lt, tot_c, best_cost)
11      best_idx = sel32(is_lt, idx, best_idx); best_vi = sel32(is_lt, vi, best_vi)
12  OUTPUT (best_idx=3817273230, best_vi=102, best_cost=1023)
```

### B.2 Phase O2: `COMPILE_KERNEL` (Offline Static Compiler, `634,976` B 256-Bit Aligned RAM `<< 2^20` B)

```text
00  CV1 = COMPRESS40(IV, B0_W(best_idx))                       ; +1 compression in target_compressions (2^32 + 16)
01  derive w_pre[0..7], cw_msg[16..23], r16/rem16/m23/r23/rem23/cin35/delta35/rem35 into scalars
02  Pass 1 (Pure append-only DAG emission into aligned dag[0..10752], 4x64b/word via B.0 LOAD/STORE_PACKED_2POW; ZERO CSE table/dict, 0 duplicate nodes across all 43,009 gates):
      emit 43,009 4-opcode {XOR,AND,OR,ANDN} nodes sequentially using fixed templates (add3_pair, t1hg_add3_fused, cnt5_pair,
      cnt5_w5_pair, S0+s0(W[8]), S0S1_STEPS); update last_use & refcount (<= 4 packed loads + 3 packed stores/node)
03  Pass 2 (Zero-move best-fit allocator -> reg_of[0..2688] 16x16b/word + out_code[0..5376] 8x32b/word via B.0):
      FOR nid = 256 .. 43264 (43,009 nodes):
        LOAD_PACKED_2POW(dag, nid); decrement refcount[in1], refcount[in2]; release dead regs into free_lo/free_hi
        IF out_slot[nid] >= 0: dst = out_slot[nid]
        ELSE: scan free_lo (<= 256 LOAD_PACKED_2POW) for min born_out[r] > last_use[nid]; else pop free_hi; else next_reg++
        STORE_PACKED_2POW(reg_of, nid, dst); STORE_PACKED_2POW(out_code, nid-256, (op<<30)|(dst<<20)|(r1<<10)|r2)
      ; <= 300 LOAD_PACKED_2POW + 16 STORE_PACKED_2POW per node (all ops charged in preproc_compile_*)
04  EMIT static straight-line native program WALK_STEP_256 (43,009 fixed instructions, sha256=920173fa...)
```

### B.3 Phase W: Online 256-Lane Walk-B Search & Aligned 5-Slot Table (`1,048,516` B RAM)

Online search executes the fixed static straight-line native program `WALK_STEP_256` directly on fixed 256-bit word addresses `R[0..1018]` (`0`-gate `one-word-load256`/`one-word-store256`, zero interpreter loop), followed by Stage-1 (`s1=12`), Tier-2 (`s2=18`), Stage-2 (80-bit OR), Stage-3 (`ctz256`, `shl256`, `_get_bits_256`, `_set_lane_256`, `_trail_seed_y8`), and the exhibited aligned 5-slot-per-word table scan/insert below (emulated under `Mach(check=True)` in `experiments/r40_walkb.py`):
```text
TABLE_SCAN(tag, tid)  [TABLE[0..25885] aligned 256-bit words, 5 x 48-bit slots at fixed shifts 0,48,96,144,192]:
  01  wi = 0; WHILE br(ult32(wi, 25886)):
  02    ea = add32(TBL_BASE, wi); ok = ult32(wi, 25886); IF NOT br(ok): HALT
  03    w = one-word-load256(ea); hit = 0; h_sl = 0                        ; 0-gate aligned word load
  04    UNROLL sl in (0, 1, 2, 3, 4):                                      ; compile-time fixed shifts 0,48,96,144,192 = 0 gates
          s  = and64(wrap64(w >> (48*sl)), 0xFFFFFFFFFFFF)                 ; 5 and64
          eq = equal64(s, tag); hit = or64(hit, eq); h_sl = sel32(eq, sl, h_sl) ; 5 eq64, 5 or64, 5 sel32
  05    IF br(hit): RETURN COLL_CAND(add32(add32(wi << 2, wi), h_sl), tid) ; 1 br (+ 2 add32 once on hit)
  06    wi = add32(wi, 1)                                                  ; 1 add32 + loop ult32/br

TABLE_INSERT(tid, tag, lane, next_tid):
  01  twi = udiv32(tid, 5); tsl = urem32(tid, 5)                           ; 1 udiv32 (12063), 1 urem32 (12063)
  02  ea = add32(TBL_BASE, twi); ok = ult32(twi, 25886); IF NOT br(ok): HALT
  03  w0 = one-word-load256(ea); wn = w0                                   ; 0-gate aligned word load
  04  UNROLL sl in (0, 1, 2, 3, 4):                                        ; compile-time fixed shifts 0,48,96,144,192 = 0 gates
        cand = or256(and256(w0, ~(0xFFFFFFFFFFFF << (48*sl))), tag << (48*sl)) ; 5 and256, 5 or256
        wn   = sel256(eq32(tsl, sl), cand, wn)                                 ; 5 eq32, 5 sel256
  05  ea2 = add32(TBL_BASE, twi); ok2 = ult32(twi, 25886); IF NOT br(ok2): HALT
  06  one-word-store256(ea2, wn)                                           ; 0-gate aligned word store
  07  STORE_PACKED_2POW(LANE_TID, lane, next_tid); STORE_PACKED_2POW(AGE_128, lane, 0) ; App. B.0 (charged in table_meta_*)
```

### B.4 Phase R: Word-Aligned Two-Pass Checkpoint Recovery `RECOVER_2PASS` (`1,048,516` B RAM)

Reuses `TABLE[0..25885]` as `CHK_A = TBL_BASE` (`12943` aligned 256-bit words) and `CHK_B = TBL_BASE + 12943` (`12943` aligned 256-bit words; `25886 == 25886` exact). Each checkpoint stores an entire 8-word 256-bit state in **one aligned 256-bit word** (zero sub-word packing):
```text
ST_CHK(base, idx, y[0..7]):                                                ; <= 2*kchk+4 calls (charged in rec_chk_*)
  01  st256 = y[0]|(y[1]<<32)|(y[2]<<64)|...|(y[7]<<224)                   ; 7 or256 (fixed shifts = 0 gates)
  02  ea = add32(base, idx); ok = ult32(idx, 12943); IF NOT br(ok): HALT ; 2 add32, 1 ult32, 1 sel32
  03  one-word-store256(ea, st256)                                         ; 0-gate aligned word store

LD_CHK(base, idx) -> y[0..7]:                                              ; <= 64 calls (charged in rec_chk_*)
  01  ea = add32(base, idx); ok = ult32(idx, 12943); IF NOT br(ok): HALT ; 2 add32, 1 ult32, 1 sel32
  02  st256 = one-word-load256(ea)                                         ; 0-gate aligned word load
  03  y[j] = and32(wrap32(st256 >> (32*j)), 0xFFFFFFFF) for j=0..7         ; 8 and32 (fixed shifts = 0 gates)

RECOVER_2PASS(tid_a, tid_b):
  01  seed_a = _trail_seed_y8(tid_a); seed_b = _trail_seed_y8(tid_b)       ; 2 static 32-bit RecProg calls
  02  Pass 1 (twice: a into CHK_A, b into CHK_B; hard bound s < cr):
        ci = 0; rem_d = 0; x = seed; FOR s = 0 .. cr - 1 (128-bit counter):
          IF br(eq64(rem_d, 0)): ST_CHK(base, ci, x); ci = add32(ci, 1); rem_d = D_chk
          rem_d = sub128(rem_d, 1); x = RecProg(x)                         ; static 32-bit straight-line (53,278 gates)
          IF br(is_dp_122(x)): len = s + 1; dp = x; BREAK
  03  IF dp_a != dp_b: HALT; swap (a,b) if len_a < len_b; diff = sub128(len_a, len_b)
  04  Compute (q_diff, r_diff) = divmod128(diff, D_chk) via 128-bit restoring shift-subtract (128 iters: add64/sub64/ult64/sel64/or64)
  05  Binary search lo = 0, hi = q_b (<= 14 levels, mid = (lo + hi + 1) >> 1):
        eval_at(CHK_A, q_diff + mid, r_diff): xa = LD_CHK(CHK_A, q_diff + mid); step RecProg r_diff (< D_chk) times
        xb = LD_CHK(CHK_B, mid); compare 8 words (8 eq32 + 7 and32); update lo/hi
  06  Alignment & lockstep (<= D_chk + 2 pairs): xa = eval_at(CHK_A, q_diff+lo, r_diff); xb = LD_CHK(CHK_B, lo);
        step RecProg(xa), RecProg(xb) until na == nb; output (pa, pb) = (xa, xb)
  07  Format M_a = build_128b_msg(pa), M_b = build_128b_msg(pb); verify 3-block COMPRESS40(M_a) == COMPRESS40(M_b) (6 calls in target_compressions)
```
