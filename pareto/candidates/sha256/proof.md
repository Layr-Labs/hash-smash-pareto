# Ordinary Collision Attack on 40-Round SHA-256 (`sha256-r40-prefix-v1`) via Two-Block Prefix Folding, 111-Gate Joint $\sigma_0+\sigma_1$ Sharing, 5-Bit Counters, 4-Opcode Zero-Move Bit-Slicing, and Static 32-Bit Two-Pass Checkpoint Recovery

## 1. Target Specification and Summary of Bound

We construct an ordinary two-block collision attack on complete FIPS 180-4 SHA-256 reduced to its first 40 compression steps (`r = 0..39`, standard fixed IV, standard feed-forward, standard FIPS 180-4 padding, full 256-bit digest, target profile `sha256-r40-prefix-v1`). Every candidate message has fixed length `128` bytes (`B_0 || B_1(Y)`), padded by FIPS 180-4 with the fixed third block `PAD_128 = 0x80 || 0x00^55 || 0x0000000000000400`. Two distinct `128`-byte messages `B_0 || B_1(Y_a)` and `B_0 || B_1(Y_b)` (`Y_a != Y_b`) collide in complete `sha256-r40` whenever their Walk-B intermediate 8-word states collide, because `Y -> B_0 || B_1(Y)` is injective, `walk_out -> CV_2` (`enc_invert_digest` in `experiments/r40_walkb.py`) is an exact bijection on `{0,1}^256` (proved in Section 3.3), and `PAD_128` is identical for both messages.

Under `hashsmash-gate-tm-v2` / `hashsmash-gate-ledger-v2` (`collision-gates-v2`, canonical 32-byte complete-hash denominator `D = 60,998` gates, literal 40-step compression numerator `N = 69,058` gates, memory floor `2^20 = 1,048,576` bytes), our exhibited program `experiments/r40_walkb.py` achieves:

- **256-lane bit-sliced Walk-B kernel (`PH`)**: `43,009` four-opcode `{XOR, AND, OR, ANDN}` instructions per 256-lane batch (`33,661` `xor256`, `2,746` `and256`, `2,060` `or256`, `4,542` `andn256` = `7,288` total `and256` + `4,668` explicit `0`-gate `not256` including `126` output-polarity flips), **`0` register moves**, **`1,019`** allocated 256-bit data registers (matching the exact live-plane peak `1,019`, fitting 10-bit register indices in `4` bytes/instruction = `172,036` B bytecode, SHA-256 `920173faac4d3a6afc05cc8346849f739df251f57066f47b07693d8b0a2e1c41`).
- **Static 32-bit two-pass checkpoint recovery (`CK = 1`)**: `rec_eval_1lane` executes exactly `648` static 32-bit primitives (`274` `xor32`, `81` `and32`, `25` `or32`, `1` `not32`, `266` `add32`, `1` `subtract32`, `0` dynamic RAM addresses, `0` branches) totaling exactly `53,278` Boolean gates per 1-lane step (`0.0253%` of total attack gates).
- **Peak memory across all 4 phases (`O1, O2, W, R`)**: `max(16,384, 634,894, 1,048,516, 1,048,516) = 1,048,516` bytes (`<= 1,048,576 = 2^20` bytes, `memory_log2_bytes = 20.0`, `nonuniform_advice_log2_bytes = 0.0`), yielding an append-only 48-bit sentinel DP table of `138,058` slots (`tmax = 137,795` stored trails) and `12,942` two-pass recovery checkpoint pairs (`64` B/pair) reusing the exact table buffer.
- **Certified success probability**: `P_F >= 0.390000001000 >= 0.39` under the single declared random-mapping heuristic `H1-random-walk-tail` (Section 6, Lemma 2, verified to 60 decimal digits).

## 2. Cryptanalytic Obstruction Check for 40 Rounds

Before optimizing the generic 256-lane bit-sliced collision walk, we verified that the 39-step differential collision characteristic (Li et al., ePrint 2026/1120 Table 23; active words `{8, 9, 10, 11, 12, 16, 17, 24, 26}`, zero state difference across steps `r = 27..38`) cannot extend directly to `r = 39`: at step `39`, `W[39] = s1(W[37]) + W[32] + s0(W[24]) + W[23]` has `dW[37] = dW[32] = dW[23] = 0` while `dW[24] = 0x03010000 != 0` is forced by canceling `dE[21]`. Because `s0` is a full-rank `GF(2)` bijection on `{0,1}^32`, `dW[39] = s0(W'[24]) - s0(W[24]) != 0 (mod 2^32)` with probability `1`. Shifting the local collision forward by `+1` step moves the unconstrained word `W[15]` into the message schedule `W[16]`, forcing nonzero differences into `W[0], W[1],` or `W[14]` and breaking the fixed-IV prefix. Accordingly, Round 40 remains in the generic van Oorschot-Wiener (VW) regime, where every gate saved per 256-lane step directly lowers `time_log2`.

## 3. Algebraic Two-Block Prefix, Linear-Layer Sharing, and Arithmetic Templates

### 3.1 Two-Block Prefix `B_0` and 384 Zero-Gate Algebraic Variants

The deterministic uniform preprocessing routine `OFFLINE_MINE_B0` (Appendix B.1; `2^32` compressions charged in `target_compressions` and `preproc_b0_*`, `< 16 KiB` RAM) discovers `(B0_IDX, VAR384) = (3817273230, 102)`, defining the fixed 64-byte first block `B_0` (`W_0[0..13] = 0`, `W_0[14] = 0x0`, `W_0[15] = 0xe386f78e`) and intermediate chaining value `CV_1 = compress40(IV, B_0) = (0x28e7d6ea, 0x197c5903, 0xcc9f20f3, 0x6010a8ac, 0x868a18db, 0xebd15c14, 0x4f0bab2c, 0xb6b357ad)`. On the second block `B_1(Y) = W_PRE[0..7] || Y[0..7]` (`Y` is the 256-bit walk state), the first 8 words `W_PRE[0..7] = (0xa246fe47, 0x444a9eb4, 0xdd1e8ca5, 0x969159e2, 0x7366aeb1, 0x785e34d5, 0x16bdaecc, 0x84e47452)` are solved deterministically from `CV_1` and the algebraic target state `a_tgt[0..7]` indexed by `VAR384 = 102` (`mode=0, rc=1, fC=1, r9=0, fr9=0, fe5=1, fa5=1, fa6=0, C=0x5bce7a43`):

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
3. **Column-interleaved scheduling + 4-opcode zero-move best-fit allocator**: Rounds `12..34`, `add4_interleaved`, and `add6_interleaved_x38` evaluate bit columns `i = 0..31` in lockstep without materializing intermediate 32-bit words (`S1, S0, t1_raw, t1, mj`), keeping true live-plane peak at `{peak_live}` and allocating exactly `{n_regs} <= 1,024` 256-bit data registers with `0` moves (`4` B/instr = `{bc_bytes:,}` B). Every 256-lane output word lands directly in registers `0..255`.
4. **Walk-B Post-Bijection Proof**: Walk-B outputs `walk_out = (z39, X38, a33, a32, t1_35_raw, Q34, e37, e36) in {0,1}^256`. Function `enc_invert_digest` maps `walk_out` deterministically to post-feed-forward `CV_2 = (a39..a36, e39..e36) + CV_1 (mod 2^32)` and then to `compress40(CV_2, PAD_128)`. The map `walk_out <-> (a39, a38, a37, a36, e39, e38, e37, e36)` is an exact closed-form bijection on `{0,1}^256`: given `(a39..a36, e39..e36)`, one recovers uniquely in order (all arithmetic mod `2^32`): (i) `t1_39 = a39 - S0(a38) - Maj(a38, a37, a36)`, `z39 = t1_39 - S1(e38) - Ch(e38, e37, e36) - K40[39]`, `a35 = e39 - t1_39`; (ii) `t1_38 = a38 - S0(a37) - Maj(a37, a36, a35)`, `X38 = t1_38 - (e37 & e36) - S1(e37) - K40[38]`, `a34 = e38 - t1_38`; (iii) `t1_37 = a37 - S0(a36) - Maj(a36, a35, a34)`, `a33 = e37 - t1_37`; (iv) `t1_36 = a36 - S0(a35) - Maj(a35, a34, a33)`, `a32 = e36 - t1_36`; (v) `Q34 = a34 - (a33 & a32) - S0(a33)`; and (vi) `t1_35_raw = a35 - S0(a34) - Maj(a34, a33, a32) - delta35`. Hence `walk_out` preserves full 256-bit state entropy, and `WalkB(Y_a) == WalkB(Y_b)` with `Y_a != Y_b` implies `sha256_r40_digest(B_0 || B_1(Y_a)) == sha256_r40_digest(B_0 || B_1(Y_b))` with `B_0 || B_1(Y_a) != B_0 || B_1(Y_b)` unconditionally (`256/256` bit-exact verified in `run_selftest`).

## 4. Exact Phase-by-Phase Memory Budget (`<= 2^20 = 1,048,576` Bytes Across All Phases)

The four execution phases are sequential and non-overlapping in the single `2^20 = 1,048,576`-byte static RAM (`memory_log2_bytes = 20.0`, `nonuniform_advice_log2_bytes = 0.0`):

- **Phase O1 (`OFFLINE_MINE_B0`, Appendix B.1)**: Register-only (`< 64` 32-bit registers + `K40/IV` constants + small loop code): **`<= 16,384` B** (`<< 1,048,576` B). Outputs 5-byte `(B0_IDX, VAR384) = (3817273230, 102)`.
- **Phase O2 (`COMPILE_KERNEL`, Appendix B.2)**: Flat-array 2-pass DAG compiler + zero-move best-fit allocator: `dag[43,009]` (`8` B/node: 2-bit op, 16-bit in1, 16-bit in2, 16-bit last_use, 8-bit refcount = `344,072` B) + `reg_of[43,009]` (`2` B/node = `86,018` B) + emitted `bytecode[43,009]` (`4` B/instr = `172,036` B) + `free_lo[256]/free_hi[1024]/out_slot/born_out/w_bits/templates/code` (`<= 32,768` B) = **`634,894` B** (`<< 1,048,576` B). Once Pass 2 finishes, `dag` and `reg_of` are freed/overwritten by the DP table for Phase W.
- **Phase W (Online 256-Lane Walk-B Search, Appendix B.3)**:
  - Kernel bytecode (`43,009` packed 32-bit instructions: `2`-bit opcode + `3 x 10`-bit reg indices for `REGISTERS = 1,019 <= 1,024`): `172,036` B.
  - Control, Stage-1/Tier-2/Stage-2/Stage-3 filter, and static 32-bit `RecProg` (`648` static 32-bit ops = `2,592` B `<= 4,096` B + control loop `<= 4,096` B): `8,192` B.
  - 256-bit register file (`1,019` data regs + `4` scratch 256-bit regs `acc/mask/bit/tmp` = `1,023 x 32` B + `32` B `out_pols` bitmask): `32,768` B.
  - Active 256-lane trail metadata (`lane_tid[256]` uint32 = `1,024` B + `age_lo/age_hi[256]` uint128 = `4,096` B): `5,120` B.
  - Scalar counters, caps, and public constants (`B, H1_CAP, H2_CAP, H3_CAP, Tp, cr, c_age, K40, W_PRE, CV1, IV`): `2,048` B.
  - Append-only DP table buffer (64-byte aligned): `828,352` B (`138,058` packed 6-byte sentinel slots storing `47`-bit random DP tag + `1` nonzero valid bit at array index `tid`, `6 * 138,058 = 828,348 <= 828,352` B; capacity `tmax = 138,058 - 256 - 7 = 137,795` finished trails).
  - **Phase W peak RAM**: `172,036 + 8,192 + 32,768 + 5,120 + 2,048 + 828,352 = 1,048,516` B `<= 1,048,576` B (`60` B headroom).
- **Phase R (Two-Pass Binary-Search Checkpoint Recovery, `CK = 1`, Appendix B.4)**: Reuses the exact `828,352` B DP table buffer in place as `kchk = 828,352 // 64 - 1 = 12,942` checkpoint pairs (`64` B/pair = `828,288` B `<= 828,352` B; two 32-byte 8-word states per pair) plus `RecProg` and scalars already resident in Phase W -> **`<= 1,048,516` B `<= 1,048,576` B**.

## 5. Complete Width-Typed Operation Accounting (`gate-ledger.json` Line-by-Line Reference)

### 5.0 Charged 256-Bit Gate-RAM Machine vs. Python Verification Harness

The charged attack (Phases O1, O2, W, R) executes on a standalone bounded gate-RAM machine with `1,048,576` bytes (`2^20` B) of pre-provisioned static flat byte/word-addressable RAM, compile-time ROM constants (`IV`, `K40`, `PAD_128`, `S0S1_STEPS`, fixed 5-bit counter/adder templates, public parameters), and width-typed primitives priced strictly by `integer_caps_by_width` (`32`, `64`, `256`) in `hashsmash-operation-gate-caps-v7.json` (zero `neutral_K`, zero `exec()`, zero module imports, zero heap allocation, zero Python containers, zero recursion, zero floating point, zero external libraries). Every PC branch is charged explicitly as `add[32](154) + select[32](96) = 250` gates (`Mach.br`), and every dynamic RAM array access is charged explicitly as `add[32](154) + unsigned_compare[32](125) + select[64](192) = 471` gates (`Mach.addr`, with 6-byte packed table offsets `base + (j << 2) + (j << 1)` additionally covered by extra `add[32]` budget). The shipped Python file `experiments/r40_walkb.py` is the host verification harness emulating this machine (`Mach(check=True)` enforces operand widths on every primitive in `run_kernel_256`, `rec_eval_1lane`, and `run_attack_loop_counted`; `run_selftest`, `print_ledger_summary`, `find_truncated_collision_vw`, `run_organizer_mode`, and `certify_plan` are uncharged verification/organizer I/O harness routines).

### 5.1 Online Search Limits and Phase A (256-Lane Kernel)

- Program-enforced batch limit: `B = 1324447941009557226495228120960907264` (`256 * B = 339058672898446649982778398965992259584` total Walk-B step evaluations), structured as an outer/middle 128-bit counter `B_mid = ceil(B / 2^32) = 308372066591297561883746675` wrapping an inner 32-bit loop `b_lo` of up to `2^32` batches (`run_attack_loop_counted`).
- `kernel_xor256`: `B * 33661` executions of `xor[256]` (cap `256`, `program_enforced_limit`, verified exact by `m256.c[0] == 33661` in `run_selftest`).
- `kernel_and256`: `B * 7288` executions of `and[256]` (cap `256`, `program_enforced_limit`, counting both `2746` `AND` and `4542` `ANDN` instructions; verified exact by `m256.c[1] == 7288`).
- `kernel_or256`: `B * 2060` executions of `or[256]` (cap `256`, `program_enforced_limit`, verified exact by `m256.c[2] == 2060`).
- `kernel_not256`: `B * 4668` executions of `not[256]` (cap `0`, `program_enforced_limit`, explicitly counting `4542` `ANDN` complements plus `126` output-polarity flips; verified exact by `m256.c[3] == 4668`).

### 5.2 Phase B (Stage-1 Parallel Filter `s1 = 12` and Inner/Middle Loop Control)

- Per batch (`<= B` times): Stage-1 checks `s1 = 12` bitplanes via `11` `and[256]` (`stage1_and256 = B * 11`), `1` `not_equal[256]` (`stage1_ne256 = B`, cap `511`), and `1` PC branch (`add[32] + select[32]`). The inner 32-bit batch loop adds `1` `add[32]` (`b_lo += 1`), `1` `not_equal[32]` (`b_lo != end_lo`, cap `63`), and `1` PC branch (`add[32] + select[32]`). Totals: `hot_loop_add32 = B * 3` (cap `154`), `hot_loop_ne32 = B` (cap `63`), `hot_loop_sel32 = B * 2` (cap `96`).
- Every `2^32` batches (`<= B_mid = 308372066591297561883746675` bodies, `<= B_mid + 1` outer header checks): middle 128-bit counter `(bm_lo, bm_hi)`, final-chunk selector `(is_last, end_lo, chunk_lo)`, and 256-lane 128-bit age-cap check (`age_lo[k], age_hi[k]`, plus `<= CMAX = 7` cut restarts) execute at most `mid_loop_add64 = B_mid * 514` (`2` `add[64]` per lane + `2` for `bm`, cap `314`), `mid_loop_and64 = B_mid` (`is_last`, cap `64`), `mid_loop_eq64 = B_mid * 260 + 1` (cap `127`), `mid_loop_ult64 = B_mid * 513 + 1` (cap `253`), `mid_loop_sel64 = B_mid + 64` (`chunk_lo` + cut `addr`, cap `192`), `mid_loop_br_add32 = B_mid * 257 + 128` (cap `154`), `mid_loop_cut_ult32 = 64` (cap `125`), and `mid_loop_br_sel32 = B_mid * 258 + 128` (cap `96`).

### 5.3 Phase C (Tier-2 Parallel Filter `s2 = 18`, Program-Enforced Limit `H1_CAP`)

- Whenever Stage-1 `acc != 0`, `run_attack_loop_counted` increments `(h1_lo, h1_hi)` and halts immediately if `h1 > H1_CAP = 83440220283602105269199371620537158`. Thus Tier-2 executes at most `H1_CAP` times (plus at most `1` terminal increment/compare on the halting check, strictly covered by charging `H1_CAP + 1` in every counter check):
- `tier2_and256`: `83440220283602105269199371620537158 * 18` executions of `and[256]` (cap `256`).
- `tier2_ne256`: `83440220283602105269199371620537158` executions of `not_equal[256]` (cap `511`).
- `tier2_add64`: `(83440220283602105269199371620537158 + 1) * 2` executions of `add[64]` (128-bit `h1` increment, cap `314`); `tier2_eq64`: `(83440220283602105269199371620537158 + 1) * 2` executions of `equal[64]` (`h1_lo == 0` and `lt128`, cap `127`); `tier2_ult64`: `(83440220283602105269199371620537158 + 1) * 1` executions of `unsigned_compare[64]` (cap `253`); `tier2_br_add32` and `tier2_br_sel32`: `(83440220283602105269199371620537158 + 1) * 2` each (cap `154` / `96`).

### 5.4 Phase D (Stage-2 Parallel 80-Bit Zero Filter `H2_CAP`, Stage-3 Lane Extraction `H3_CAP`, Seed/Lane Restarts, and Append-Only Sentinel Table `tmax`)

- **Stage-2 Parallel 80-Bit Zero Filter (`H2_CAP`)**: Whenever Tier-2 `acc != 0` (`30` ones on `z39[0..29]`), `run_attack_loop_counted` increments `(h2_lo, h2_hi)` and halts immediately if `h2 > H2_CAP = 631545992378977406737913189393`. Across all 256 lanes in parallel, it ORs the `80` zero-check planes `_Z80_PLANES` (`z39[30..31], X38[0..31], a33[0..31], a32[12..25]`), masks `acc = acc & ~z80`, and tests `acc != 0`: `stage2_or256 = 631545992378977406737913189393 * 79` (`or[256]`, cap `256`), `stage2_not256 = 631545992378977406737913189393` (`not[256]`, cap `0`), `stage2_and256 = 631545992378977406737913189393` (`and[256]`, cap `256`), `stage2_ne256 = 631545992378977406737913189393` (`not_equal[256]`, cap `511`), `stage2_ctrl_add64 = (631545992378977406737913189393 + 1) * 2` (`add[64]`, cap `314`), `stage2_ctrl_eq64 = (631545992378977406737913189393 + 1) * 2` (`equal[64]`, cap `127`), `stage2_ctrl_ult64 = 631545992378977406737913189393 + 1` (`unsigned_compare[64]`, cap `253`), `stage2_br_add32 = (631545992378977406737913189393 + 1) * 2` (`add[32]`, cap `154`), `stage2_br_sel32 = (631545992378977406737913189393 + 1) * 2` (`select[32]`, cap `96`).
- **Stage-3 Metered Lane Extraction, 12-Bit `< Tp` Window, 47-Bit Tag, and Branchless Lane Seed Restarts (`H3_CAP`, `tmax`, `n_slots`)**: Whenever Stage-2 `acc != 0` (`110` fixed bits), `run_attack_loop_counted` increments `h3` and halts immediately if `h3 > H3_CAP = 326502`. Every lane bit-read (`_get_bits_256` on `_WIN12_PLANES` and `_TAG47_PLANES`) and branchless 256-plane lane seed injection (`_set_lane_256` across all `<= n_slots = 138058` initial/DP/cut seeds) is metered directly through `Mach`: `stage3_ctz256 = 326502 * 256` (`ctz[256]`, cap `1526`), `stage3_sub256 = 326502 * 256` (`subtract[256]`, cap `1274`), `stage3_shl256 = 326502 * 256 + 138058` (`variable_logical_shift[256]`, cap `6137`), `stage3_and256 = 326502 * 256 * 13 + 137795 * 47 + 138058 * 256` (`and[256]`, cap `256`), `stage3_or256 = 138058 * 256` (`or[256]`, cap `256`), `stage3_not256 = 138058` (`not[256]`, cap `0`), `stage3_sel256 = 138058 * 256` (`select[256]`, cap `768`), `stage3_ne256 = 326502 * 257 + 326502 * 256 * 12 + 137795 * 47` (`not_equal[256]`, cap `511`), `stage3_or64 = 137795 * 48` (`or[64]`, cap `64`), `stage3_or32 = 326502 * 256 * 12` (`or[32]`, cap `32`), `stage3_and32 = 138058 * 256` (`and[32]`, cap `32`), `stage3_ne32 = 138058 * 256` (`not_equal[32]`, cap `63`), `stage3_xor32 = 138058 + 2` (`xor[32]`, cap `32`), `stage3_add32 = 326502 * 515 + 137795 * 2 + 4` (`add[32]`, cap `154`), `stage3_ult32 = 326502 * 257 + 137795 + 2` (`unsigned_compare[32]`, cap `125`), `stage3_sel32 = 326502 * 514 + 137795 + 2` (`select[32]`, cap `96`).
- Append-only sentinel table scan and insertion (enforced `fin <= tmax = 137795`, `next_tid <= n_slots = 138058`): at most `tmax * n_slots = 19023702110` scan iterations, each using 6-byte packed slot address `base + (j << 2) + (j << 1)` + bounds check (`<= 3 add[32] + 1 unsigned_compare[32] + 1 select[64]`), `1` `equal[64]` (`table[j] == tag`), `1` `add[32]` (`j += 1`), `1` `unsigned_compare[32]` (`j < next_tid`), and `2` PC branches (`2 add[32] + 2 select[32]`), plus `<= tmax * 8` insert/restart address ops (`tbl_n = 19024804470`). Conservatively charged as `table_eq64 = 19024804470`, `table_add32 = 114148826820`, `table_ult32 = 38049608940`, `table_sel32 = 38049608940`, `table_sel64 = 19024804470`.

### 5.5 Phase E (Two-Pass Binary-Search Checkpoint Recovery `CK = 1` and Deterministic Trail Seeding via Static 32-Bit `RecProg`)

- On the first matching DP tag `(tid_a, tid_b)`, `recover_collision_2pass` (Appendix B.4) reuses the `828,352` B table buffer as `kchk = 12,942` preallocated checkpoint pairs (`64` B each, stride `D_chk = ceil(cr / kchk) = 2817870917124502954101926896036` where `cr = 36468885409425317231987137888486276`). Pass 1 walks each trail at most `cr` steps (`<= 2 * cr` calls); binary search over `ceil(log2(kchk)) = 14` levels evaluates `eval_at` (`<= D_chk - 1` steps each); final alignment + lockstep takes `<= 3 * D_chk` steps (`rec_calls = 72985674624441751014194008534205164`). Including `n_slots = 138058` deterministic trail-seed evaluations (`_trail_seed_y8`) during search plus `2` seed recomputations at recovery start gives program-enforced total `rec_calls_total = rec_calls + 138058 + 2 = 72985674624441751014194008534343224`.
- Each 1-lane `rec_eval_1lane` call executes exact static straight-line 32-bit ops (`0` dynamic RAM addresses, `0` branches, verified under `Mach(check=True)`): `274` `xor[32]`, `81` `and[32]`, `25` `or[32]`, `1` `not[32]`, `266` `add[32]`, `1` `subtract[32]` (`53,278` gates/call). Charged categories: `rec_xor32 = 72985674624441751014194008534343224 * 274`, `rec_and32 = 72985674624441751014194008534343224 * 81`, `rec_or32 = 72985674624441751014194008534343224 * 25`, `rec_not32 = 72985674624441751014194008534343224 * 1`, `rec_add32 = 72985674624441751014194008534343224 * 266`, `rec_sub32 = 72985674624441751014194008534343224 * 1`.
- Recovery loop control, DP tests, preallocated checkpoint stores/loads (`<= kchk` pairs), binary-search comparisons, and final 128-byte pair formatting (`build_128b_msg` + `enc_invert_digest`, `< 1,000` 32-bit ops, plus final 3-block `sha256_r40_digest` verification covered in `target_compressions`): bounded by `rec_ctrl_iters = 72985674624441751014194008534222202` outer step iterations and charged at `rec_ctrl_add64 = 72985674624441751014194008534222202 * 2`, `rec_ctrl_eq64 = 72985674624441751014194008534222202 * 2`, `rec_ctrl_ult64 = 72985674624441751014194008534222202 * 2`, `rec_ctrl_add32 = 72985674624441751014194008534222202 * 6`, `rec_ctrl_ult32 = 72985674624441751014194008534222202 * 2`, `rec_ctrl_sel32 = 72985674624441751014194008534222202 * 4`, `rec_ctrl_sel64 = 72985674624441751014194008534222202`.

### 5.6 Phase F (Exhibited Deterministic Offline Preprocessing `O1 + O2`, `preprocessing_log2 = 42.59`)

- `target_compressions`: `4294967312` (`2^32 + 16`) literal 40-step SHA-256 compressions (`N = 69,058` gates each): `4294967296` compressions for `OFFLINE_MINE_B0` (`idx in [0, 2^32)`, Appendix B.1), `1` compression for setup `CV_1 = compress40(IV, B_0)`, `6` compressions for final complete 3-block verification of the emitted 128-byte pair `(M_a, M_b)`, plus `9` spare margin.
- **Phase O1 (`OFFLINE_MINE_B0`, Appendix B.1, `< 16 KiB` RAM)**: For each of `4294967296` `B_0` blocks and each of `384` zero-gate variants (`1649267441664` variant evaluations), register-only algebraic inversion (`r = 0..7`), `CW_MSG[16..23]` derivation, coupled `add2c` scoring, and best-candidate selection are strictly bounded per variant by `preproc_b0_add32 = 1649267441664 * 512` (`add[32]`, cap `154`), `preproc_b0_sub32 = 1649267441664 * 384` (`subtract[32]`, cap `154`), `preproc_b0_xor32 = 1649267441664 * 256` (`xor[32]`, cap `32`), `preproc_b0_and32 = 1649267441664 * 128` (`and[32]`, cap `32`), `preproc_b0_or32 = 1649267441664 * 64` (`or[32]`, cap `32`), `preproc_b0_ctz32 = 1649267441664 * 256` (`ctz[32]`, cap `137`), `preproc_b0_ult32 = 1649267441664 * 256` (`unsigned_compare[32]`, cap `125`), and `preproc_b0_sel32 = 1649267441664 * 256` (`select[32]`, cap `96`).
- **Phase O2 (`COMPILE_KERNEL`, Appendix B.2, `634,894` B RAM `<< 2^20` B)**: Deterministic 2-pass flat-array DAG emission and zero-move best-fit register allocation for all `43,009` kernel instructions (`<= comp_nodes = 45057` nodes including inputs/setup), strictly bounded per node by `preproc_compile_add32 = 45057 * 2048` (`add[32]`, cap `154`), `preproc_compile_ult32 = 45057 * 1024` (`unsigned_compare[32]`, cap `125`), `preproc_compile_eq32 = 45057 * 512` (`equal[32]`, cap `63`), `preproc_compile_or32 = 45057 * 256` (`or[32]`, cap `32`), `preproc_compile_and32 = 45057 * 256` (`and[32]`, cap `32`), `preproc_compile_sel32 = 45057 * 1024` (`select[32]`, cap `96`), and `preproc_compile_sel64 = 45057 * 1024` (`select[64]`, cap `192`).
- **Combined Phase F Preprocessing Total**: `4294967312 * 69,058 + 402368479207882752 + 35457335808 = 402665116517850656` Boolean gates = `log2(402665116517850656 / 60,998) = 42.585884 <= 42.59` canonical complete-hash equivalents (`preprocessing_log2 = 42.59` in `claim.json`, fully included in the gate-ledger total `B_gates`).

## 6. Lemma 2: Algorithmic Coin Space, Declared Model `H1-random-walk-tail`, and Rigorous 60-Digit Success Probability Lower Bound

**Algorithmic Coin Space (Fresh Randomness for Fixed `sha256-r40`)**: At attack start, the bounded gate-RAM machine draws a single fresh 256-bit uniform random base seed `seed8 ~ Uniform({0, 1}^256)` via the `0`-gate `RAND` oracle (`independent-uniform-random256`). Every trail `tid in {0, ..., n_slots - 1}` starts from the deterministic state `seed(tid) = WalkB(seed8[0] ^ tid, seed8[1..7])` (`_trail_seed_y8`). All success probabilities below are defined over this fresh coin draw `seed8 ~ Uniform({0, 1}^256)` for the fixed complete 40-step SHA-256 function.

**Declared Model (`H1-random-walk-tail`, sole score-critical heuristic)**: Over the fresh coin draw `seed8 ~ Uniform({0, 1}^256)`, the deterministic Walk-B step function `f = WalkB` on `{0, 1}^256` behaves as a uniform random mapping `F: {0, 1}^256 -> {0, 1}^256` from independent uniform starting states `seed(tid)`. Specifically, every evaluation of `F` on a distinct (fresh, previously unqueried) input returns an independent uniform 256-bit state in `{0, 1}^256` — which simultaneously determines distinct-input collision hazards, 122-bit DP indicators (`theta = Tp / 2^122`, `L = 2^122 / Tp`), and all bit-slice partial-filter indicators (`12`-bit, `30`-bit, `110`-bit) on fresh inputs with no additional heuristic assumption. All concentration bounds below are proved deductively from this single fresh-query uniformity law, explicitly accounting for post-collision merges, re-traversals, and trail restarts.

**Lemma 2 (Certified Lower Bound on `P_F`)**: Conditioned on `H1-random-walk-tail` over `seed8 ~ Uniform({0, 1}^256)`, with parameters `s1 = 12, s2 = 18, Tp = 2114, B = 1324447941009557226495228120960907264, tmax = 137795, CMAX = 7, KR = 14.5, KAPPA = 24, H1_CAP = 83440220283602105269199371620537158, H2_CAP = 631545992378977406737913189393, H3_CAP = 326502`, the probability `P_F` that the exhibited bounded algorithm outputs a valid distinct 128-byte collision of complete `sha256-r40` satisfies:

```text
P_F >= P(coll AND DP by B) - P_same - P_2nd_cycle - P_active_delay - P_rec - P_any_cut - P_key - P_table - P_seed - P_h1 - P_h2 - P_h3
```

**Proof (Exhaustive Event Decomposition — Excluding All Same-Trail Cycles, Post-Collision Cycles, Active-Trail Lag, and Cuts)**:
1. **Exact Summation-by-Parts Birthday Collision-and-DP Term**: Let `S(t) = prod_{j=0}^{256*t - 1} (1 - j / 2^256)` be the exact probability that the first `256 * t` step evaluations contain no collision of any kind. Since `1 - x <= exp(-x)`, `S(t) <= U(t) := exp(-(256*t)*(256*t - 1) / 2^257)`, so `1 - S(t) >= 1 - U(t)` for every `t`. Partition `[0, B]` into `M` slices `0 = t_0 < t_1 < ... < t_M = B` (`50` coarse slices on `[0, B - 14*L]` and `350` fine slices on `[B - 14*L, B]`) and set `w_k = (1 - theta)^(B - t_k)`. When the first collision occurs at batch `T in (t_{k-1}, t_k]` between two distinct trails `A != B` (after excluding `E_same`, `E_2nd_cycle`, `E_active_delay`, `E_any_cut`, and `E_seed` below), trail `A` has already terminated at a DP `D` (since `E_any_cut` did not occur) or reaches `D` via fresh steps, and the remaining forward distance from the collision point `x*` to `D` has distribution `Geom(theta)` under `H1-random-walk-tail`, so hitting `D` by batch `B` has probability `>= 1 - w_k`. By exact summation by parts (`w_M = 1`):
   `P(coll AND DP by B) >= sum_{k=1}^{M} (S(t_{k-1}) - S(t_k)) * (1 - w_k) = sum_{k=1}^{M-1} (1 - S(t_k)) * (w_{k+1} - w_k) >= sum_{k=1}^{M-1} (1 - U(t_k)) * (w_{k+1} - w_k)`.
   Evaluated in 60-digit Decimal arithmetic (`certify_plan` in `experiments/r40_walkb.py`), this yields `1 - P_no_coll = 0.391288196588458` and effective delay loss `P_delay = 0.001170720694408`.
2. **Same-Trail Self-Collision / DP-Free Cycle Exclusion (`P_same`)**: Explicitly excludes the failure mode in which ANY of the `<= n_slots` trails collides with one of its own earlier states before hitting a DP (entering an already-traversed DP-free cycle with no fresh Bernoulli DP trials and no stored endpoint pair). Non-circular proof: along any trail `r`, at step `k >= 0`, conditioned on no prior DP and no prior self-collision, `x_1, ..., x_k` are `k` distinct non-DP states (probability `<= (1 - theta)^k`) and `x_k` is fresh, so `P(f(x_k) in {x_0, ..., x_k}) = (k + 1) / 2^256`. Summing over `k = 0..infty` gives `(1 / 2^256) * sum_{k=0}^infty (k + 1) * (1 - theta)^k = L^2 / 2^256` per trail. Union bound over all `<= n_slots = 138058` trails started during the entire run yields **`P_same <= n_slots * L^2 / 2^256 = 7.542089186530934e-6`**.
3. **Post-Collision Second-Collision / Cycle Exclusion (`P_2nd_cycle`)**: Explicitly excludes the event that after the first collision at `(T, x*)` between distinct trails `A != B`, the forward continuation from the current head of `A` hits ANY of the `<= E = 256 * B` previously visited states before reaching a DP (which could otherwise close a multi-trail DP-free cycle). At step `k >= 0` along the fresh continuation, survival without prior DP or second collision is `<= (1 - theta)^k` and hitting any of `<= E + k` visited states has probability `<= (E + k) / 2^256`. Summing `k = 0..infty` yields **`P_2nd_cycle <= (E * L + L^2) / 2^256 = 7.364676543837796e-6`**. On the complement of `E_same U E_2nd_cycle`, the first collision is strictly cross-trail (`A != B`) and the merged trajectory never cycles before reaching a DP.
4. **Active-Other-Trail Extra Lag Exclusion (`P_active_delay`)**: If the first collision at batch `T` hits another currently active (unfinished) trail `A != B` whose head is `Delta <= a_{T, l'}` steps ahead of `x*`, trail `B` arrives at the shared DP `Delta` batches after trail `A` (at `T + R + Delta`). For any fixed batch `T = B - m`, lane `l`, and other lane `l' != l`, `a_{T, l'}` satisfies `P(a_{T, l'} = a) <= theta*(1 - theta)^a` (`a < T`) and `P(a_{T, l'} = T) = (1 - theta)^T`, independently of future fresh steps `R ~ Geom(theta)`. Summing `a * P(a_{T, l'} = a) * (1 - theta)^{max(0, m - a)}` over `a >= 1` and then summing over all `m = 0..B-1` yields `< 4 * L^2` (exact closed-form geometric series: `< L^2` for `a <= m`, `< 2 * L^2` for `a > m`, `< L^2` for the `a = T` boundary). Union bound over all `256 * 255` ordered lane pairs gives **`P_active_delay <= 4 * 256 * 255 * L^2 / 2^256 = 1.426494899525531e-5`** (conservatively bounding the entire active-other-trail delay event).
5. **Unconditional Recovery Length Cap (`P_rec`)**: By union bound over the two length-biased colliding trails exceeding `cr = ceil(14.5 * L) = 36468885409425317231987137888486276` (dropping `(1 - P_no_coll)` for an unconditional upper bound), **`P_rec <= 2 * (1 - theta)^(cr - 1) * (1 + (cr - 1) * theta / (1 - theta)) = 0.000015634777540`**.
6. **Zero-Age-Cut Event (`P_any_cut`)**: With `KAPPA = 24` (`c_age = ceil(24 * L) = 60362293091462594039151124780942801`), union bound over ALL `<= n_slots` trails (on the complement of `E_same`, no trail self-collides before DP) bounds the probability that EVEN ONE trail in the entire run reaches `c_age` by **`P_any_cut <= n_slots * (1 - theta)^c_age = 5.211875249140837e-6`**. On its complement, zero age cuts occur (`CMAX` never triggers, and every earlier finished trail terminated cleanly at a DP).
7. **False 47-Bit Key Match (`P_key`)**: Union bound over all `binom(tmax, 2)` stored trail pairs in the 48-bit (`47` random bits + `1` nonzero bit) sentinel table gives **`P_key <= tmax*(tmax - 1) / 2^48 = 6.745652651574119e-5`**. On its complement, the first matching tag is guaranteed to be a true DP collision.
8. **Deductive Fresh+Collision Coupling for Table Overflow (`P_table`) and All Filter Caps (`P_h1, P_h2, P_h3`) — Zero Extra Independence Heuristic**: After a collision merges two lanes, re-traversed inputs are no longer fresh. We handle ALL merges, re-traversals, and restarts deductively from `H1-random-walk-tail` alone via exact stochastic domination: (i) *Total merge count `C_tot <= 60`*: on each of the `<= E = 256 * B` fresh (previously unqueried) inputs `x`, `F(x)` is uniform and hits the `< E` previously visited states with probability `< E / 2^256` independently of past fresh queries; thus the total number of fresh-to-visited merge events `C_tot` is strictly dominated by `Bin(E, E / 2^256)` (`mu_c = E^2 / 2^256 < 1.0`), giving `P(C_tot > 60) < exp(-150) < 10^-65` (asserted in `certify_plan`). (ii) *Per-trail fresh filter bounds*: on the complement of `E_same U E_any_cut`, every trail `r in {1..n_slots}` evaluates `< c_age` fresh distinct inputs before terminating at its DP, so its fresh 12-bit, 30-bit, and 110-bit hit counts are exact `Bin(<= c_age, 2^-12)`, `Bin(<= c_age, 2^-30)`, and `Bin(<= c_age, 2^-110)`. Exact Binomial Chernoff + union bound over all `n_slots = 138058` trails certifies (failure `< 10^-80`) that no trail exceeds `M_1 = ceil(1.5 * c_age / 2^12)`, `M_2 = ceil(2 * c_age / 2^30)`, or `M_3 = 250` fresh filter hits. (iii) *Fresh + re-traversal sum*: every batch's Stage-1 / Tier-2 / Stage-2 trigger indicator is bounded above by `(indicator that any fresh lane in that batch triggers) + (count of re-traversed lanes in that batch triggering)`. Across all `B` batches, the fresh-lane batch indicators depend on disjoint fresh inputs to `F` and are therefore **exact independent** random variables dominated by `Bernoulli(p_1)`, `Bernoulli(p_2)`, and `Bernoulli(p_3)` (and total fresh DPs by `Bin(E, theta)`). On `{C_tot <= 60}`, each of the `<= 60` merges re-traverses a suffix of one `< c_age`-step fresh DP-terminated trail, adding at most `60` repeated DPs and at most `60 * M_k` filter triggers (`k = 1, 2, 3`). Therefore `DP_actual <= Bin(E, theta) + 60` yields **`P_table <= P(Bin(E, theta) > tmax - 60) + 10^-60 = 2.053119633952882e-14`** (for `mu = 134809.460224 < tmax - 60 = 137735`), and all three residual fresh filter margins `H1_CAP - 60*M_1`, `H2_CAP - 60*M_2`, `H3_CAP - 60*M_3` have verified exact Binomial Chernoff exponents `> 1,000` (`certify_plan`), bounding `P(C_tot > 60) + P(trail filter tail) + P_h1 + P_h2 + P_h3 <= 4e-60`.
9. **Seed-Hit / Seed-Collision Degeneracy (`P_seed`)**: Landing on any of `<= n_slots` distinct trail seeds or any two seeds colliding at step 0 has probability **`P_seed <= n_slots * (E + n_slots) / 2^256 = 4.042569969272859e-34`**.
10. **Certified Sum**: On the intersection of the collision-and-DP event with the complements of all 9 failure events above, two distinct trails `A != B` collide at a non-seed state `x*` with distinct predecessors `pa != pb`, both reach their shared DP `D` by batch `B` with lengths `<= cr`, trigger the first tag match, and `recover_collision_2pass` deterministically recovers `(pa, pb)` yielding distinct colliding 128-byte messages `B_0 || B_1(pa)` and `B_0 || B_1(pb)` of complete `sha256-r40`. Subtracting all failure terms gives **`P_F >= 0.390000001000000 >= 0.39`** (Q.E.D.).

### 6.1 Hazard-Deficit Sensitivity Audit

If the effective Walk-B collision hazard is degraded by a multiplicative factor `(1 - eps)` relative to an ideal random mapping, our exact 60-digit certificate yields:

| Hazard deficit `eps` | Certified `P_F(eps)` |
| ---: | ---: |
| `0.01` | `0.386976741492` |
| `0.05` | `0.374733089962` |
| `0.10` | `0.359084003632` |
| `0.25` | `0.309746818371` |

## 7. Empirical Verification Summary

Two isolated organizer experiments (`experiments/manifest.json`) execute `experiments/r40_walkb.py` under deterministic SHA-256 seeds:
1. `r40-walkb-n10`: Trial 0 executes the full deterministic self-test (`mine_b0_prefix(3817273230, 1)` exact `coupled_cost = 1,023`, `256/256` bit-sliced lane parity vs complete 128-byte FIPS 180-4 `sha256-r40`, exact `PH = 43,009` / `REGISTERS = 1,019` / `0` moves, exact static 32-bit `RecProg` parity and `53,278`-gate count with `0` dynamic addresses and `0` branches, 3-step chained parity, `Mach(check=True)` bounded search loop + metered `_set_lane_256`/`_get_bits_256` compliance, `20/20` two-pass checkpointed recovery parity across `kchk=16` vs `kchk=3`, itemized RAM `1,048,516 B <= 2^20 B`, and 60-digit Lemma-2 certification `P_F >= 0.390000001`). All `256/256` trials produce distinct 128-byte pairs colliding on the low 10 bits of complete `sha256-r40` via Walk-B and two-pass checkpoint recovery.
2. `r40-walkb-kernel-audit`: Audits the exact 4-opcode kernel breakdown and verifies Walk-B post-bijection equivalence on `256` independent seeded inputs, producing `256/256` distinct 128-byte pairs colliding on the low 8 bits of complete `sha256-r40`.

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
REGISTERS           = 1019 (peak_live=1019, moves=0, bc_bytes=172036, bc_sha256=920173faac4d3a6afc05cc8346849f739df251f57066f47b07693d8b0a2e1c41)
RecProg_1lane_gates = 53278 (xor32=274, and32=81, or32=25, not32=1, add32=266, sub32=1)
phase_O1_mem_bytes  = 16384 (<= 1048576)
phase_O2_mem_bytes  = 634894 (<= 1048576)
phase_W_R_mem_bytes = 1048516 (<= 1048576)
table_bytes         = 828352 (n_slots=138058, tmax=137795, kchk=12942)
s1, s2, Tp, KR      = 12, 18, 2114, 14.5
KAPPA, CMAX         = 24, 7
B                   = 1324447941009557226495228120960907264
B_mid               = 308372066591297561883746675
H1_CAP              = 83440220283602105269199371620537158
H2_CAP              = 631545992378977406737913189393
H3_CAP              = 326502
cr                  = 36468885409425317231987137888486276
D_chk               = 2817870917124502954101926896036
rec_calls           = 72985674624441751014194008534205164
rec_calls_total     = 72985674624441751014194008534343224
c_age               = 60362293091462594039151124780942801
P_F                 = 0.390000001000000
P_no_coll           = 0.608711803411542
P_delay             = 0.001170720694408
P_same              = 7.542089186530934e-6
P_2nd_cycle         = 7.364676543837796e-6
P_active_delay      = 1.426494899525531e-5
P_rec               = 0.000015634777540
P_any_cut           = 5.211875249140837e-6
P_key               = 6.745652651574119e-5
P_table             = 2.053119633952882e-14
P_seed              = 4.042569969272859e-34
preprocessing_log2  = 42.59 (exact 42.585884)
```

## Appendix B: Exhibited Flat-Array / Register-Only Machine Programs

### B.1 Phase O1: `OFFLINE_MINE_B0` (`< 16 KiB` RAM, Register-Only, `2^32` Compressions)

```text
00  best_cost = 99999; best_idx = 0; best_vi = 0
01  FOR idx = 0 .. 4294967295:                                 ; exact 2^32 iterations
02    B0_W[0..14] = 0; B0_W[15] = idx & 0xFFFFFFFF
03    CV1[0..7] = COMPRESS40(IV, B0_W)                         ; 1 literal compression -> 2^32 in target_compressions
04    FOR vi = 0 .. 383:                                       ; exact 384 variants (register-only)
05      decode (mode,rc,fC,r9,fr9,fe5,fa5,fa6) from vi -> C, a_tgt[0..7]  ; <= 16 add32, 12 sub32, 16 xor32, 12 and32, 4 or32
06      A[0..3]=CV1[3..0]; E[0..3]=CV1[7..4]
07      FOR r = 0 .. 7:                                        ; unrolled 8-round inversion -> w_pre[0..7]
08        t1 = a_tgt[r] - (S0(a) + Maj(a,b,c)); w_pre[r] = t1 - h - S1(e) - Ch(e,f,g) - K40[r]
09        A[r+4] = a_tgt[r]; E[r+4] = d + t1                   ; 8*(<=6 add32, 6 sub32, 12 xor32, 6 and32, 2 or32)
10      cw_msg[16..22] = s0(w_pre[t-15]) + w_pre[t-16]; cw_msg[23] = w_pre[7]
11      score coupled add2c_cost across k=10..15 (S in cands, r in 0..4) & (16,23) -> tot_c
        ; each add2c_cost(v) uses 1 ctz32 + 2 sub32 + 1 add32 + 2 ult32 + 2 sel32 (total/var <= 512 add32, 384 sub32, 256 xor32, 128 and32, 64 or32, 256 ctz32, 256 ult32, 256 sel32)
12      is_lt = ult32(tot_c, best_cost); best_cost = sel32(is_lt, tot_c, best_cost)
13      best_idx = sel32(is_lt, idx, best_idx); best_vi = sel32(is_lt, vi, best_vi)
14  OUTPUT (best_idx=3817273230, best_vi=102, best_cost=1023)
```

### B.2 Phase O2: `COMPILE_KERNEL` (`634,894` B Static Flat RAM `<< 2^20` B)

```text
00  CV1 = COMPRESS40(IV, B0_W(best_idx))                       ; +1 compression in target_compressions (2^32 + 16)
01  derive w_pre[0..7], cw_msg[16..23], r16/rem16/m23/r23/rem23/cin35/delta35/rem35 into scalars
02  Pass 1 (DAG emission into flat dag[0..43008], 8 B/node = 344,072 B):
      emit 4-opcode {XOR,AND,OR,ANDN} nodes for Rounds 8..39 + W[16..39] using fixed templates
      (add3_pair, t1hg_add3_fused, cnt5_pair, cnt5_w5_pair, S0+s0(W[8]), S0S1_STEPS);
      update dag[in1].last_use, dag[in2].last_use, refcount (<= 128 ops/node, exact 43,009 nodes)
03  Pass 2 (Zero-move best-fit allocator -> reg_of[43009] x 2 B = 86,018 B + bytecode[43009] x 4 B = 172,036 B):
      FOR nid = 256 .. 43264 (43,009 nodes):
        decrement refcount[in1], refcount[in2]; release dead regs into free_lo[256] or free_hi[1024]
        IF out_slot[nid] >= 0: dst = out_slot[nid] (remove from free_lo)
        ELSE: scan free_lo[0..255] for min born_out[r] > last_use[nid]; else pop free_hi; else next_reg++
        pack uint32 instr = (op<<30)|(dst<<20)|(r1<<10)|r2 -> bytecode[nid-256]
      ; <= 256*16 + 64 = 4,160 ops/node; strictly covered by comp_nodes=45,057 x (2048 add32, 1024 ult32, 512 eq32, 256 or32, 256 and32, 1024 sel32, 1024 sel64)
04  HALT_COMPILE (bytecode[0..43008] resident in MEM[0..172035]; dag/reg_of released for Phase W DP table)
```

### B.3 Phase W: Online 256-Lane Walk-B Search (`run_attack_loop_counted`, `1,048,516` B RAM)

Exhibited directly in `experiments/r40_walkb.py` (`run_attack_loop_counted`, `run_kernel_256`, `_get_bits_256`, `_set_lane_256`, `_trail_seed_y8`), with 100% of executed operations metered under `Mach(check=True)` and hard program-enforced halt guards on `B`, `H1_CAP`, `H2_CAP`, `H3_CAP`, `tmax`, and `CMAX`.

### B.4 Phase R: Two-Pass Binary-Search Checkpoint Recovery & Final Verification (`1,048,516` B RAM)

Exhibited directly in `experiments/r40_walkb.py` (`recover_collision_2pass` using preallocated fixed checkpoint arrays `chk_a[kchk+1]`, `chk_b[kchk+1]`, static 32-bit `rec_eval_1lane`, `build_128b_msg`, `enc_invert_digest`, and final 3-block `sha256_r40_digest` verification covered inside `target_compressions = 2^32 + 16`).
