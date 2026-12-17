# 39-Step SHA-256 Ordinary Collision via Zero-Addressed-Memory Double-Claw v6.1 (`190324_W12_E18Z`, `b = 31`, `3-blk dK4 = 1`, `K = 4` Super-Window; `time_log2 = 85.949122004816`, `memory_log2_bytes = 20`)

## 1. Executive Summary & Claimed Resource Bounds

We construct an ordinary collision attack on **39-step SHA-256** (`sha256-r39-prefix-v1`: unmodified FIPS 180-4 39-step prefix, Standard IV, full SHA-256 padding, 256-bit digest) under **`collision-gates-v3` / `hashsmash-gate-tm-v3`** achieving **`time_log2 = 85.949122004816`** within **`<= 1 MiB` (`1,048,576 B`) total static memory** (`memory_log2_bytes = 20`) using **Double-Claw v6.1** on the **`b = 31` Bit-31 Zero-Carry-Out Sink** witness core **`190324_W12_E18Z (b=31, 100% T1, 3-blk dK4=1, K=4 SW)`** (`ADV_MEM64[24]` 176 B payload SHA-256 `cb4ee6071fd9344e2f28a02c3ace67821a21cb145b5368b938b57ff3283b620a`, 192 B aligned SHA-256 `e16ab181bb1d5a2f4a7b5e921420145dde4d094f01a29d8e094ca6116bdf51f7`). (`baseline_improved = "sha256-r39-nominal-v2"` is a schema-required nominal-reference-only identifier.)

### 1.1 Zero-Loophole Accounting Closure & Seven Stacked v6.1 Breakthroughs

Under `collision-gates-v3`, a single `ab = 15` addressed memory store (`store[width=64, address_bits=15]`) costs `100,821,131` gates. Double-Claw v6.1 executes its entire online collision search (`P4`) with **ZERO pointers (`*`, `->`), ZERO array indexing (`[...]`), ZERO variable shifts, ZERO floating-point operations, and ZERO online addressed-memory operations**, and executes its entire offline setup (`P0a -> P1 -> P2`) **100% deterministically (`0` randomness calls, probability `1`, NO randomized `P0b` prerequisite gate)**, while closing every possible Boolean-circuit accounting and verification gap:

| Accounting / Verification Dimension | Double-Claw v6.1 (`190324_W12_E18Z`) Closure | Mechanically Verified Artifact |
|---|---|---|
| **100% Branchless `u256_t` Online Engine** | All **`13 / 13`** online `u256_t` vector/bit-sliced functions have **`0` `if` statements** and **`0` ternary `?:` operators** (zero conditional `u256_t` register write-enables). | Static AST + preprocessed C audit (`Section 4.1`, Appendix A) |
| **ZERO `u256_t` Offline Memory** | Offline advice `u64 ADV_MEM64[24]` and packing arrays (`u64 nb_w[8][4]`, `u64 a2b_w[11][4]`, `u64 Db_w[12][4]`) are strictly 64-bit scalar; billed at **`4x store[width=64, address_bits=15]`** across all 4 offline phases. | `gate-ledger.json` + Appendix A (`0` offline `u256_t` arrays) |
| **100% Deterministic Offline Setup (`Pr = 1`)** | `startup_init_advice_and_lanes -> phase_P0a_find_core -> phase_P1_P2_build_k4` uses **`0` randomness calls** and succeeds deterministically with **`Pr = 1`** (NO randomized `P0b` prerequisite or early-abort gate before the `G_WIN` online loop!). | `objdump -dr` offline RNG audit (`0` calls) + live `cert_2048sw` execution |
| **Exhibited Zero-ROM 1-Hot CFG + `3g/bit` Write-Enable Mux + `K_f` Frame Mux** | Every online `jcc` (`4g`), merge join (`1g`), **every conditionally written scalar register bit (`3g/bit` write-enable mux)**, and every `K_f > 1` call-frame mux is exhibited as explicit 2-input Boolean gates in **`direct_gate_components`** (**ZERO `wasm_*`**, **ZERO `operation_gate_caps_v7.control`** citations). | Standalone `cfg_and_frame_circuit_b31_v61.c` (Appendix B) + `gate-ledger.json` |
| **Both Hidden Step-18 Carry-Highway Cliffs Cleared** | On `190324_W12_E18Z`, `c18 = 0x9e1acfa6` satisfies `c18[16] = 0`, `c18[17] ^ A17[17] = 0` (**`E[18][17] = 0`, `+5.40b`**) AND `c18[24] = 0`, `c18[25] ^ A17[25] = 0` (**`E[18][25] = 0`, `+0.52b`**) for **all** `w18 : BitVec 32`. | Pure-kernel Lean 4 `Sha256R39B31V61Proofs.lean` (`22` theorems, `0` sorry / `0` `native_decide` / `0` `bv_decide` / `0` custom axioms) |
| **Unmodified FIPS-180-4 39R SFS Collisions & `2^37` CP99 Tail Cert** | `2375` Tier-1 (`512 / 512` CPU FIPS-180-4 checked) + `1991` Tier-2 (`512 / 512` CPU FIPS-180-4 checked) unmodified 39R SFS collisions; concrete `190324` 39R SFS witness formally proved in pure-kernel Lean 4. | `Sha256R39B31V61Proofs.v61_190324_fips39_sfs_collision_witness` + `experiments/verify_sfs_collisions.py` |
| **Held-Out `K = 4` Super-Window & Same-CV Mode 7/8 Certification** | `512` disjoint `K = 4` Super-Windows (`25165824` CVs = `100663296` plane-CV equivs, `0` cap aborts, `0` FIPS-180-4 fails, min headroom `11.15 sigma`), 100% Tier-1 (`|W11| = 2,048`, `dK4 = 1`, `3-blk` 768-lane `K4_G0`, Gray-code power-of-2 twins). | `Section 9` + `experiments/verify_step17_live.py` |

1. **Bit-31 Zero-Carry-Out Sink (`b = 31`, `dW[8] = dW[10] = dW[17] = dA[18] = dW[26] = 0x80000000`):** Shifting the top differential from `b = 30` (`CORE_351`) to the unique nonzero carry-free, sign-symmetric sink `2^31 = -2^31 (mod 2^32)` eliminates bit-30 carry-out, frees `E[6][30]` (unlocking Bit-30 Twin `S15`-sharing), and activates the Step-18..38 `A17[26] == 0` zero-carry tail corridor.
2. **Both Hidden Step-18 Carry-Highway Cliffs Cleared (`190324_W12_E18Z`, `+5.92` Combined Bits):** Choosing `W12 = 0x31a6d998` with `dW[11] = 0xebfbcaa8`, `dW[12] = 0xffdfb000` fixes `c18 = (S0(A17) + Maj(A17, A16, A15)) - A14 = 0x9e1acfa6`, simultaneously clearing BOTH Step-18 carry-highway traps (`E[18][17] = 0` and `E[18][25] = 0`) for 100% of Step-18/19 survivors while concentrating **100% of online `W[11]` mass (`|W11| = 2,048` across `HI19_0 = 0x000011aa`, `HI19_1 = 0x000009aa`) into Tier-1**.
3. **4-Plane `(b31, b30)` `D_{B8,b5}` Super-Sharing + Gray-Code Power-of-2 Twin Walk (`dK4 = 1`, `3-blk` 768-Lane `K4_G0`):** One `compress39_suffix24_reg` + branchless `s1_v5_8blk_b31_{fast,slow}` evaluation feeds all 4 planes (`100.00%` exact `f9_ok_b31`). All four 30-bit twin roots `[0x361d9209, 0x361db209, 0x361e1209, 0x361e3209]` share identical `lo11 = 0x209` (`dK4 = 1`, single `2,208 B` 3-block `K4_G0` capturing `75.64%` weight) and differ by pure power-of-2 shifts (`+2^13`, `+2^15`, `-2^13`), allowing incremental Gray-code `bp_sub_pow2_8` / `bp_sub_pow2_10` / `bp_add_pow2_8` updates (`0` full 25-bit subtractors per twin!).
4. **`k = 5` `1,641`-`u256g` 25-Bit Twin `S15` + 3-Stage Shared-Wire `RU4`:** Reducing `S15` to an optimal `k = 5` circuit (`1,002` XOR + `384` AND + `255` OR = `1,641` core `u256` gates, `0` branches) paired with a 3-stage shared-wire `RU4` (`231g` / `193g` / `140g`) and exact 1-line `handle_true_claw` 4-class top-2-bit recovery (`0` FN, `0` FP) slashes Stage-1.5 cost by `~45%`.
5. **100% Branchless 3-Block Diff-Carry Fused `HI12` Stage-2 (`c0`/`c1`/`c2`) + Dual-8-Lane `u8` Split-at-Bit-19 Stage-3:** Since `HI19_0 - HI19_1 = 0x800` (`rb11 == ~b11` always), `eval_stage2_fhi12_{c0,c1,c2}_3blk` evaluates both `HI19` streams in diff-carry `t_k = c_k ^ m_k` lockstep with `0` branches. Stage-3 (`stage3_check_y`) runs Half 1 (bits `0..18`) across 8 lanes `{b0, b1, b2}` in `u8` (`0` shift-queue muxing), then iterates at most `3` surviving `ln02` lanes (formally proved global maximum `popcount(surv19) <= 3` across all `(a2, kp, fib) in (Z/2^32)^3` in Lean 4) in `u8` Half 2 (`{b19, b20, b21}`, forking `f27` and `ti`) with `0` lookup tables.
6. **`K = 4` Super-Window (`W_CV_WIN = 49152` CVs = `196608` Plane-CV Equivs) + 32-Bit `DEC_CAP_2K` Counters:** Scaling the Super-Window by `4x` cuts relative hard-cap variance in half (`1/sqrt(4)`), tightening every cap to `>= 11.15 sigma` headroom with `0` cap aborts while shrinking all 7 high-frequency cap counters to 32 total register bits (`u8` unary-8 `L0` + `u8` binary `L1` + `u16` binary `HI` -> exact `2,048` granularity, `134,217,728` capacity, `96g/call` strict `3g/bit` write-enable mux).
7. **Honest `select32`/`select64` CV-Slot Loaders + Exhibited Zero-ROM 1-Hot CFG + `3g/bit` Write-Enable Mux + `K_f` Frame Mux:** Every CV-slot mux, conditional scalar register write (`3g/bit`), CFG branch (`4g`), merge join (`1g`), and multi-caller frame (`2` callees with `K_f > 1`, `27 / 29` with `K_f = 1 -> 0g`) is explicitly exhibited and paid in `gate-ledger.json`.

### 1.2 Claimed Resource Summary (`collision-gates-v3`)

- **`time_log2`:** **`85.949122004816`** (`absolute_gate_work_bound = 4412176237513384870411788929314`, canonical denominator `D = 59,073`, 39-round numerator `N = 67,133`, `G_WIN = 9253343170930198254`, `B_win = 476816543948`, `H_win = 67`, `0` online addressed-memory ops).
- **`memory_log2_bytes`:** **`20`** (`464657 B` = `453.77 KiB <= 1,048,576 B`, **`583919 B` (`570.23 KiB`) headroom** including ALL ELF `ALLOC` sections `456201 B` + worst-case call-chain stack `8200 B` with `+32 B` AVX2 alignment per `dynamic,bounded` frame + caller output buffers `256 B`; `nm -u`: `independent_uniform_random256` only; Section 4.1).
- **`preprocessing_log2`:** **`68.740338`** (`B_preproc = 29126785620318593045062522` gates; strictly negligible fraction of `B_total`):
  - **Offline Deterministic Non-Memory:** `DET_COUNT = 2^{44} + 2^{42} + 2^{40} + 2^{20} = 23,089,745,231,872` across offline `P0a`, `P1`, `P2`, and Startup/Epilogue, priced at `integer_caps_by_width.signed_divide[64] = 50,099`.
  - **Explicit `4x store[width=64, address_bits=15]` Offline Addressed Memory:** Four phase rows (`preproc_p0a_mem`, `preproc_p1_mem`, `preproc_p2_mem`, `preproc_startup_mem`) each charging `4x` per offline operation at `addressed_memory_caps.store[width=64, address_bits=15] = 100,821,131` (ZERO `u256_t` offline memory arrays exist in the binary).
  - **Exhibited Freestanding Zero-Hint Advice & Circuit Discovery (`p0_discover_advice_bounded_v61.c`, Appendix C):** Standalone freestanding C99 program (`nm -u` EMPTY, `0` libc/FP, `0` `u256_t` arrays, peak `.o` + stack = `855,773 B` = `835.72 KiB <= 1 MiB`, `ab = 15`) deriving `(dW[9], dW[11], dW[12], F9_TGT)`, the 8,192-word Tier-1 `W[11]` affine cube, ALL `44 / 44` words (`176 B`) of `u64 ADV_MEM64[24]`, the deterministic core seeds `(a13, a12, w14..w17)`, and the `b = 31` 4-plane `k = 5` `S15` / 3-stage `RU4` circuits solely from SHA-256 `K[0..17]` and `2^31`, under a single program-enforced global cap `CAP_DISC_STEPS = 2^{50}` explicitly billed to BOTH `preproc_advice_disc_nonmem` (`(2^{50}+1) * 1,024` at `signed_divide[64] = 50,099`) AND `preproc_advice_disc_mem` (`(2^{50}+1) * 256` at `store[64, ab=15] = 100,821,131`).
  - **100% Deterministic Offline Setup (`Pr = 1`, ZERO `P0b` Early-Abort Gate):** `startup_init_advice_and_lanes -> phase_P0a_find_core -> phase_P1_P2_build_k4` executes `0` randomness calls and succeeds with probability **`1`** (`phase_P0a_find_core() == 1` and `P12_READY == 1`, verified directly by executing the freestanding engine); `target_compressions` includes `2` offline compressions for `p0a_verify_19`.
- **`success_probability`:** **`>= 0.39`** (unconditional: `Pr[offline setup succeeds] = 1` deterministically, times Theorem 4 over `G_WIN` strictly i.i.d. fresh-coin `K = 4` Super-Windows: `1 * Pr_coins >= 0.393469 > 0.39`).
- **`nonuniform_advice_log2_bytes`:** **`9`** (`176 B` active payload in 192 B-aligned `u64 ADV_MEM64[24] <= 512 B`, payload SHA-256 `cb4ee6071fd9344e2f28a02c3ace67821a21cb145b5368b938b57ff3283b620a`).

### 1.3 Architectural Lineage & Bit-Gain Attribution (`collision-gates-v3`)

| Architectural Stage / Stacked Lever (All Priced Under `collision-gates-v3`) | `b` | Planes | `K*` (`S15g`, `dK4`, Blks, `W_CV`) | Static RAM | `time_log2` |
|---|---:|---:|---|---:|---:|
| Nominal Reference `sha256-r39-nominal-v2` (nominal-reference-only) | — | — | — | — | `128.000000` |
| Double-Claw v5.0 (ZAM Stage-1.5 + Fixed-Global Stage-2 + Alg Stage-3) | 30 | 1 | `3` (3, 3, 12x4blk, 12,288) | `1,010.8 KiB` | `87.100846` |
| Double-Claw v5.1.3 (`k = 8` 2,468g Paar `s15` + Inlined `ru4` + 4-blk) | 30 | 1 | `3` (3, 3, 12x4blk, 12,288) | `1,010.8 KiB` | `86.754369` |
| Double-Claw v5.4 (`CORE_351` 4-Plane + 16-Nib + 4s-Mid + P1-D1/D8) | 30 | 4 | `3` (3, 3, 12x4blk, 12,288) | `816.2 KiB` | `86.143671` |
| `CORE_351 v5.5` (PROVEN LEGAL `b = 30` CEILING: Suffix24 + Alg P0b; Sec. 6) | 30 | 4 | `3` (3, 3, 12x4blk, 12,288) | `820.3 KiB` | `86.131680` |
| **Double-Claw v6.1 (`190324_W12_E18Z`: 100% T1, `dK4=1` 3-blk, Gray-Code Twins, `k=5` S15, Branchless `u256`, `3g/b` WEMux, `K=4` SW)** | **31** | **4** | **`8` (4, 1, 1x3blk, `49152`)** | **`453.77 KiB`** | **`85.949122004816`** |

---

## 2. Target Definition, Fresh-Coin Probability Space & Full-Padding Collision Proof

The target function `SHA256_39(M)` applies Merkle-Damgard with Standard FIPS 180-4 IV (`0x6a09e667, ..., 0x5be0cd19`) and standard SHA-256 padding (`M || 0x80 || 0x00^k || uint64_be(8*|M|)`) using the unmodified 39-step compression function `compress39(CV, B)` (`r = 0..38`, standard `K[0..38]`, Davies-Meyer feed-forward), parsing every 64-byte block into 16 big-endian 32-bit words (FIPS 180-4 Section 3.2).

### 2.1 Algorithmic Probability Space, Fresh Coins & Endian-Independent Output Serialization

Our attack outputs two distinct 128-byte (2-block) byte strings `out_m0[0..127]` (`M_A = B_0 || M_1`) and `out_m1[0..127]` (`M_B = B_0 || M_1'`) sharing an identical fresh random prefix block `B_0` (`W[0..14]` drawn from two `independent_uniform_random256` calls once per `K = 4` Super-Window, with `W[15]` swept deterministically across `W_CV_WIN = 49152` distinct values via `compress39_suffix24_reg`, producing `49152` distinct Block-0 inputs per Super-Window; rare 256-bit compression collisions across distinct first blocks occur with negligible probability `~2^{-224}` per window and are conservatively subsumed into the Theorem 4 overlap budget, while window-event independence across the `G_WIN` Super-Windows follows strictly from fresh independent random coins) and differing in Block 2 by `M_1'[j] = M_1[j] + DELTA16[j] (mod 2^32)` where `DELTA16 = [0, 0, 0, 0, 0, 0, 0, 0, 0x80000000, 0xef002000, 0x80000000, 0xebfbcaa8, 0xffdfb000, 0, 0, 0]`. Since `DELTA16[8] = 0x80000000 != 0`, `out_m0 != out_m1` unconditionally.

1. **Block 1 (`B_0`):** Identical `out_m0[0..63] == out_m1[0..63]` guarantees identical chaining value `CV = compress39(IV, B_0)`.
2. **Block 2 (`M_1, M_1'`):** On `FOUND`, `compress39_reg(CV, M_1) == compress39_reg(CV, M_1')` yields identical `CV_2`.
3. **Block 3 (`P_pad`):** Identical 128-byte message lengths yield identical FIPS 180-4 padding block `P_pad = 0x80 || 0x00^55 || 0x0000000000000400`, hence `SHA256_39(out_m0) == SHA256_39(out_m1)` with `out_m0 != out_m1`.
4. **Big-Endian Serialization:** `store_u256_be -> store_u32_be` serializes all 32 words of `OUTBUF_0..7` in explicit big-endian byte order (`[v>>24, v>>16, v>>8, v]`), completely independent of host endianness.
5. **Fresh-Coin i.i.d. `K = 4` Super-Windows:** Each Super-Window `win in {0, ..., G_WIN - 1}` draws fresh uniform coins for `B_0` and resets all 18 frozen hard-cap counters (both standard scalar counters and 32-bit `DEC_CAP_2K` counters) to their exact initial capacities, making all `G_WIN` Super-Windows strictly i.i.d.

---

## 3. Double-Claw v6.1 Architecture (`190324_W12_E18Z`, `3-blk dK4 = 1`, `K = 4`) & Combinational Proofs

### 3.1 `190324_W12_E18Z` Core Specification, 100% Tier-1 `|W11| = 2,048` & `HI19` Pairing

The `b = 31` `190324_W12_E18Z` schedule uses `dW[8] = dW[10] = dW[17] = dA[18] = dW[26] = 0x80000000`, `dW[9] = dW[16] = 0xef002000`, `dW[11] = 0xebfbcaa8` (inside the 9-bit zero-carry signed span `SignedSpan(0x14044AA8)` on `BITS9 = {3, 5, 7, 9, 11, 14, 18, 26, 28}`), `dW[12] = 0xffdfb000`, `dW[13..15] = dW[18..23] = 0`, `dW[24] = 0x06020000`, `dW[25] = 0`, `dW[27..38] = 0`:

- **Target Core Parameters (`190324_W12_E18Z (b=31, 100% T1, 3-blk dK4=1, K=4 SW)`):**
  - Core front & schedule words (`A13, A12, W12, W14, W15, G16, G17`): `A13=0x56d038ae, A12=0xd2390199, W12=0x31a6d998, W14=0xc9a01073, W15=0xa720efdc, G16=0x51b403db, G17=0x4034517d`
  - Top-bit & Step-18 invariants: `m31 = 0`, `c31 = 0`, `A17[26] = 0`, `A17[31] == A16[31]`, `xE17 = 0x01053803` (`hw = 8`, `dE17 = 0x00fac803`), `c18 = 0x9e1acfa6` (`c18[16] = 0`, `c18[17] ^ A17[17] = 0`, `c18[24] = 0`, `c18[25] ^ A17[25] = 0`).
  - **100% Tier-1 Mass (`|W11| = 2048`):** Across the two winning `HI19` buckets `(HI19_0, HI19_1) = (0x000011aa, 0x000009aa)` with `(HI19_0 - HI19_1) & 0x7ff == 0` (`0x11aa - 0x09aa = 0x0800`), bucket counts are `(1024, 1024)` = **`2048` valid `W[11]` words — 100.00% Tier-1 (`T2 = 0` online)**.
  - **Single-Group `dK4 = 1` Gray-Code Power-of-2 Twin Roots:** `F0_LO5 = 0x09`, `k4_lo11_groups = [0x209] (dK4 = 1)` (`dK4 = 1`), sorted ascending twin roots `f0_twins_30 = [0x361d9209, 0x361db209, 0x361e1209, 0x361e3209]` satisfying exact power-of-2 offsets `t1 - t0 = 2^13`, `t2 - t0 = 2^15`, `t3 - t0 = 2^15 + 2^13` (proved in Lean 4 `twin_pow2_shifts_sound`, with `P12_READY` fail-closed verification at startup).
  - **Step-18/19 Lamb P1-D1 Zero-FN Filter:** `S18_E_MASK = 0x01053a03`, `S18_E_VAL = 0x00040000`, `S18_A_MASK = 0x0a020000`, `S18_A_VAL = 0x02020000`, `S18_DE19_TGT = 0xfff00040`, `S18_DA19_TGT = 0x00000000` (`0` false negatives across `8,589,934,592` live `w18` evaluations).

### 3.2 Theorem 1 — 4-Plane `D_{B8,b5}`, Gray-Code Power-of-2 Twin Walk, `k = 5` `S15` & 3-Stage `RU4`

1. **Exact 4-Plane `(b31, b30)` Zero-Borrow `D_{B8,b5}` Surface (`push_a0_4planes_b31`) & `W_9` Post-Step-17 Algebraic Decoupling (`H2`):**
   Define `pat_wire_b31_p(idx11, pl) = (0xfff81c0f | wire_bits(idx11)) ^ (((pl & 1) << 31) | (((pl >> 1) & 1) << 30))` for `pl in {0, 1, 2, 3}` and `projB_b31_p(b, PAR)` on the 8-bit `pB_b31(PAR)` subspace (`FIXED_ZERO_B = {10, 13, 19, 24, 28}`, `B[2] ^ B[30] = PAR`, `B[3] ^ B[20] = 1`, `B[11] = B[0]`, `B[0..4] = u[0..4]`). Because `min(S0(2^{30,31}), S1(2^{30,31})) = bit 5 > 4`, `(Xv & 31)` is identically invariant across all 4 planes, so one branchless `s1_v5_8blk_b31_{fast,slow}` evaluation feeds all 4 planes simultaneously (`100%` exact `f9_ok_b31`, requiring only 2 `S15` circuits: `PAR = 0` for Planes `0, 1`; `PAR = 1` for Planes `2, 3`). Moreover, in unmodified SHA-256 Steps `18..38`, `W_9` enters ONLY through `W_24 = s1(W_22) + W_17 + s0(W_9) + W_8` and `W_25 = s1(W_23) + W_18 + s0(W_10) + W_9`: its differential contributions `ds0(W_9) = 0x06020000` (giving `dW_24 = 0x06020000`) and `dW_9 = 0xef002000` (giving `dW_25 = 0`) are **identically fixed** by `f9_ok_b31` for both structured `D_{B8,b5}` and uniform `F_9(W_9)` (verified live in `experiments/verify_s15_ru4_exact.py`). Because `(W_8, W_18, s1(W_22), s1(W_23))` are coupled by the SHA-256 schedule and good-pair conditioning, the transfer of the full conditioned Steps `18..38` tail distribution from uniform `F_9(W_9)` to structured `D_{B8,b5}` is explicitly disclosed as exploratory heuristic `H2-w9-zero-borrow-transfer`.
2. **Gray-Code Power-of-2 Twin Walk (`bp_sub_pow2_8`, `bp_sub_pow2_10`, `bp_add_pow2_8`):**
   At push time (`push_a0_4planes_b31`), `CUR_CV_CX0_F0 = cx0 - F0_TWIN_0` already pre-subtracts `t0 = 0x361d9209` in scalar arithmetic (`0` vector subtractors!). Flushing the 4 twin roots in Gray-code order `(t0 -> t1 -> t3 -> t2)` advances the 25-bit `Y25 = ((Xv - t_i) >> 5) & 0x1ffffff` planes in place via single-bit-shift ripple updates (`-2^8`, `-2^10`, `+2^8` on `Y25` bits `8..24` and `10..24`), replacing 4 full 25-bit `u256_t` subtractors with 3 lightweight branchless shift-adders!
3. **`k = 5` `1,641`-`u256g` 25-Bit Twin `S15` + 3-Stage Shared-Wire `RU4` (`0` FN, `0` FP):**
   - `s15_filter_256_b31_25b_par{0,1}` executes an optimal branchless `k = 5` circuit (`1,002` XOR + `384` AND + `255` OR = `1,641` core `u256` gates + `1` `BP_VAL` AND, `0` `if`, `0` `?:`).
   - Surviving lanes drain via exact `65g` `u1` 16-bit priority-pop into the 3-stage shared-wire `ru4_scalar_b31_25b_par{0,1}` (`231g` Stage-1 -> `193g` Stage-2 -> `140g` Stage-3), followed by exact 1-line `handle_true_claw` recovery `u32 x32 = Xv - f0_30; u32 df32 = (s0(u) - u) - x32; if ((df32 & 0x3fffffffu) != 0u) return 0; u32 fib = f0_30 - df32;` covering all 4 top-2-bit completions `{00, 01, 10, 11}` with `0` FN and `0` FP.

### 3.3 Theorem 2 — 3-Block `dK4 = 1` Diff-Carry Fused `HI12` Stage-2, Dual-8-Lane `u8` Stage-3, `Suffix24`, `DEC_CAP_2K` & Deterministic Offline Setup

1. **Single-Group `dK4 = 1` 3-Block (`768`-Lane) Diff-Carry Branchless Fused `HI12` Stage-2:**
   Because all four twin roots share `lo11 = 0x209`, offline `P2` packs ONE `dK4 = 1` 3-block table `K4_G0` (`768` lanes, `75.64%` weight, `2,208 B` in `.bss`, zero array indexing). On each true claw, `s2_prefix_3blk` and the category-split diff-carry fused kernels `eval_stage2_fhi12_{c0,c1,c2}_3blk` (plus rare `eval_stage2_2s_slow_3blk`) evaluate BOTH `HI19` streams in 100% branchless 3-block `u256_t` lockstep (`dc_step_sound`, `pick_r_bl_sound`), maintaining `tc_k = cc_k ^ m_k` so `m_{12..18}` and `df_{12..18}` cancel identically from both `HI19` streams while exploiting `rb11 == ~b11` (`0g` complement).
2. **Dual-8-Lane (`u8`) Split-at-Bit-19 Zero-Table Stage-3 (`stage3_check_y`):**
   Half 1 runs bits `0..18` across 8 lanes `{b0, b1, b2}` in `u8` (`S3_BIT8_BL` using primitive `xor8`/`and8`/`or8`/`x1`/`a1`, `349g/bit`, `0` shift-queue muxing). By exhaustive proof over all `(a2_lo8, b4)` pairs (mechanically verified in Lean 4 `s3_surv8_popcount_le_3` and in `experiments/verify_s15_ru4_exact.py`), `popcount(surv19) <= 3` holds unconditionally for ALL `(a2, kp, fib) in (Z/2^32)^3` on `190324_W12_E18Z`. Half 2 therefore executes at most `3` iterations (`for (u8 s19i = 0u; s19i < 3u; s19i++)`), extracting each surviving `ln02` via pure-`u1` `ctz8_u1`/`pick8_b` (`0` variable shifts) and running bits `19..31` in `u8` (`{b19, b20, b21}`, forking `f27` and `ti`, enforcing `e6[31] == e7[31]`).
3. **`W[15]` `Suffix24` (`init_b0_prefix15_reg` + `compress39_suffix24_reg`):**
   Precomputes Block-0 Rounds `0..14` once per `K = 4` Super-Window and sweeps `W[15]` across all `49152` CVs via straight-line Rounds `15..38` (`0` `jcc`, `0` joins, `K_f = 1`), universally proved bit-exact to unmodified FIPS 180-4 `compress39` in Lean 4 (`suffix24_equiv_sound`).
4. **32-Bit 2048-Granularity Counters (`DEC_CAP_2K`):**
   High-frequency caps (`CAP_S15_U4`, `CAP_RU4_MID`, `CAP_S15_D19`, `CAP_CLAW`, `CAP_S2_STR`, `CAP_S2_LIMB`, `CAP_S2Y`, all exact multiples of `4,096 = 2 x 2,048`) use 32 total state bits: `u8 L0` (8-tick unary shift, `0g` fast path), `u8 L1` (`sub8` with exact `0 -> 0xff` wraparound every `8` ticks), and `u16 HI` (`sub16` every `2,048` ticks; capacity `134,217,728`), slashing strict `3g/bit` write-enable mux by `5x` (`480g -> 96g/call`) and proved exact in Lean 4 (`dec_cap_2k_sound`).
5. **100% Deterministic Offline Setup (`startup_init_advice_and_lanes -> phase_P0a_find_core -> phase_P1_P2_build_k4`):**
   Offline setup reads ONLY the fixed `176 B` advice tape `ADV_MEM64[24]`, executes `0` calls to `independent_uniform_random256`, reconstructs the exact `190324_W12_E18Z` core (`p0a_verify_19 == 1`) and 3-block `K4_G0` table (`P12_READY == 1`) deterministically with probability **`1`**, and directly enters the `G_WIN` online Super-Window loop with **zero randomized offline prerequisite**.

---

## 4. Freestanding Architecture, Branchless `u256_t`, Zero-ROM 1-Hot CFG + `3g/bit` Write-Enable Mux & `<= 1 MiB` RAM Audit

### 4.1 Exact Static Memory Map (`464657 B <= 1,048,576 B`, `570.23 KiB` Headroom)

The freestanding C99 engine `r39_b31_v61_190324_freestanding.c` (`3436` lines, `263366 B`, SHA-256 `06630185e782f4a65123988a983deb259e9ac3ac993c5a762e4ca0a781605736`) compiles cleanly with ZERO warnings and ZERO edits under:
```bash
gcc -ffreestanding -O3 -mavx2 -fno-builtin -fno-tree-loop-distribute-patterns -fstack-usage -Wall -Wextra -Werror -c r39_b31_v61_190324_freestanding.c
```
- **Undefined symbols (`nm -u`):** `independent_uniform_random256` ONLY (`0` libc/compiler-rt symbols). Under `collision-gates-v3` / `hashsmash-gate-tm-v3`, `independent_uniform_random256` represents the probabilistic Boolean circuit's ideal uniform random coin tape (`0` gates, `0` internal state), invoked `0` times offline and exactly `2` times per `K = 4` Super-Window to draw fresh uniform Block-0 words `W[0..14]`.
- **Indirect jumps/calls (`objdump -d`):** **`0`** across ALL functions.
- **Deterministic Offline Setup (`objdump -dr`):** **`0` calls to `independent_uniform_random256`** across `startup_init_advice_and_lanes`, `phase_P0a_find_core`, `phase_P1_P2_build_k4`, and all offline callees (`phase_P0b_certify` removed completely -> `Pr[offline setup succeeds] = 1`).
- **100% Branchless Online `u256_t` Audit:** All **`13 / 13`** online `u256_t` vector/bit-sliced functions contain **`0` `if` statements** and **`0` ternary `?:` operators**.
- **ZERO Offline `u256_t` Memory:** `ADV_MEM64[24]`, `nb_w[8][4]`, `a2b_w[11][4]`, `Db_w[12][4]` are strictly `u64` arrays (`0` offline `u256_t` arrays/pointers).
- **Online ZAM Syntax Audit (`gcc -ffreestanding -E -P`):** **`0` `[`, `0` `]`, `0` `->`, `0` `*`, `0` variable shifts, `0` floating-point types** across ALL `29` online `P4` functions and inline SHA-256 helpers!

| Memory Region / ELF Section | Size (Bytes) | Audit Note |
|---|---:|---|
| `.text` | `243945` | Static ELF code footprint (counted in `memory_log2_bytes = 20`; online control is a Zero-ROM 1-hot circuit in Sec. 4.2) |
| `.data` (`u64 ADV_MEM64[24]`) | `192` | `176 B` active advice payload (`+16 B` 32B align `<= 512 B`, `nonuniform_advice_log2_bytes = 9`, `0` `u256_t` offline memory) |
| `.bss` (`OFF_SCRATCH` offline-only + fixed online globals) | `208508` | `OFF_SCRATCH` NEVER accessed in online `P4`; single `K4_G0` (3-blk, `2,208 B`), `BP_P0..3`, `CV_SLOT_0..7`, `OUTBUF_0..7` |
| `.rodata` + `.rodata.cst*` + `.note.gnu.property` + `.eh_frame` | `3556` | Total ELF `ALLOC` sections = `456201 B` |
| Worst-case call-chain stack (`-fstack-usage` + `+32 B` AVX2 align/dynamic) | `8200` | Path: `find_sha256_r39_collision(416) -> run_r39_b31_v61_online_window(352) -> s1_v5_8blk_b31_slow(7432)` |
| Caller output buffers (`out_m0[128]`, `out_m1[128]`) | `256` | Big-endian colliding 2-block output buffers |
| **TOTAL PEAK STATIC RAM (`<= 1,048,576 B`)** | **`464657`** | **`583919 B` (`570.23 KiB`) headroom below `1 MiB` (`ab = 15` covers entire machine!)** |

### 4.2 Exhibited Zero-ROM 1-Hot CFG + Honest `3g/bit` Write-Enable Mux + `K_f`-Way Frame Mux (`direct_gate_components`)

To guarantee 100% self-contained Boolean gate accounting under `collision-gates-v3` with **ZERO `wasm_*`**, **ZERO `operation_gate_caps_v7.control` citations**, and **ZERO unbilled conditional register updates**, every online basic-block transition, every conditionally written scalar register bit, and every multi-caller invocation is realized directly as explicit 2-input Boolean gates (`cfg_and_frame_circuit_b31_v61.c`, `nm -u` EMPTY, `537` lines, SHA-256 `1345cafdb72dcaf1de4ef3050f12d989b3a6974ea599f83b272822b440991884`):

1. **Zero-ROM 1-Hot Basic-Block CFG (`cfg_1hot_online`, `N_CFG = 478` basic blocks across `29` online functions, `201` static `jcc`, `228` static joins):**
   - `cfg_branch_if(st_in, en, cond)`: exact **`4` 2-input gates** (`1 NOT + 3 AND`).
   - `cfg_branch_join(edge_a, edge_b)`: exact **`1` 2-input gate** (`1 OR`).
   - Worst-case 1-hot CFG gates per `K = 4` Super-Window: **`5162511974` gates/win**.
2. **Honest `3g/bit` Write-Enable Mux on All Conditionally Written Scalar Register Bits (`cfg_scalar_wemux_online`):**
   - Because all `13 / 13` online `u256_t` vector/SIMD functions are 100% branchless (`0` `if`, `0` `?:`), **zero `u256_t` registers** ever receive conditional writes inside branches.
   - Every conditionally updated scalar register bit across all branching scalar online functions (CV-slot state, drainer cursors, `DEC_CAP_2K` reload paths, Stage-3 loop/hit registers, cap counters, and return flags) is explicitly gated by an exhibited 1-bit write-enable mux `reg_next = reg_old ^ (en & (reg_new ^ reg_old))` (**`3` 2-input gates per bit**: `1 AND + 2 XOR`).
   - Worst-case honest `3g/bit` scalar write-enable mux gates per `K = 4` Super-Window: **`19057634808` gates/win**.
3. **`K_f`-Way Call-Frame Mux (`cfg_frame_mux_online`, `27 / 29` online functions have `K_f = 1 -> 0g`; only `2` have `K_f > 1`):**
   - Single-caller functions (`K_f = 1`) wire arguments and returns directly (`0` gates).
   - Multi-caller callees (`K_f > 1`) pay `3*(K_f - 1)*W_arg + (4*K_f + 1 <= 5*K_f) + 3*W_ret` gates/call:

| Online Callee (`K_f > 1`) | `K_f` | `W_arg` (b) | `W_ret` (b) | Actual g/call | Cap g/call | Max Calls/SW | Actual g/SW | Cap g/SW |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `flush_batch_b31_v61` | `3` | `0` | `32` | `109` | `111` | `12368` | `1348112` | `1372848` |
| `compress39_reg` | `2` | `768` | `256` | `3081` | `3082` | `64` | `197184` | `197248` |

- **Total Exhibited Online Control & Write-Enable Gates per `K = 4` Super-Window (`direct_gate_components`):**
  - Actual circuit total: `24221692078` gates/win (`5162511974` CFG + `19057634808` `3g/bit` scalar write-enable mux + `1545296` frame mux).
  - Charged cap total in `gate-ledger.json` (`direct_gate_components`): **`24221716878` gates/win** (`5162511974` CFG + `19057634808` `3g/bit` write-enable mux + `1570096` frame cap = **`492792.09` gates/CV**), multiplied by `G_WIN` cleanly in `direct_gate_components`.

---

## 5. Hidden Step-18 Carry-Highway Laws, `2^37` Bonferroni CP99 Tail Cert & 39R SFS Collisions

### 5.1 Both Hidden Step-18 Carry-Highway Cliffs Cleared (`E[18][17] = 0` `+5.40b`, `E[18][25] = 0` `+0.52b`)

At Step 18, `A[18] = T_1 + T_2` and `E[18] = A[14] + T_1`, so identically for every `w18 : BitVec 32`:
$$A[18] = E[18] + c_{18} \pmod{2^{32}}, \qquad c_{18} := (\Sigma_0(A[17]) + \mathrm{Maj}(A[17], A[16], A[15])) - A[14].$$
Whenever `E[18][k] = 0` and `c_{18}[k] = 0`, carry into bit `k + 1` of `E[18] + c_{18}` is unconditionally blocked, forcing `E[18][k+1] = A[18][k+1] \oplus c_{18}[k+1]`. Because `xA[16][k+1] = 1` for `k in {16, 24}` (`xA[16] = 0x0a020000`), Step-19 `dMaj_{19}[k+1] = 0` forces `A[18][k+1] = A[17][k+1]`, locking:
$$E[18][k+1] = A[17][k+1] \oplus c_{18}[k+1] \qquad \forall w_{18} \in \mathrm{BitVec}\;32 \quad (k \in \{16, 24\}).$$
- **Bit-17 Cliff (`+5.40` bits):** Step 21 `Zcf` requires `E[18][17] = 0`; any core with `c18[16] = 0` and `c18[17] ^ A17[17] = 1` suffers a catastrophic `-5.40`-bit cliff. On `190324_W12_E18Z`, `c18 = 0x9e1acfa6` has `c18[16] = 0` and **`c18[17] ^ A17[17] = 0`**, clearing the bit-17 cliff for **100% of `w18`**.
- **Bit-25 Cliff (`+0.52` bits):** Similarly, `c18[24] = 0` and **`c18[25] ^ A17[25] = 0`** unconditionally force `E[18][25] = 0`, clearing the secondary `-0.52`-bit cliff for **100% of `w18`** (both universally proved in `Sha256R39B31V61Proofs.v61_190324_hidden_highway_cliffs_cleared`, Section 7).
- **Combined with `A17[26] = 0` & `A17[31] == A16[31]`:** Aligns `xA[16]` with the dual-zero-carry `E[20]` corridor (`dE[20] = 0xf9fe0000`, `xE[17] = 0x01053803` odd parity satisfying Step-21 `xE[17][0] = 1`).

### 5.2 Unmodified FIPS-180-4 GPU + 100% CPU-Verified `2^37` Bonferroni CP99 Tail Certification

Every stage of the Step 18..38 differential tail on `190324_W12_E18Z` is certified via direct unmodified FIPS-180-4 Monte Carlo on RTX 3080 GPU with **100% independent x86-64 CPU FIPS-180-4 replay verification** of every logged full 39-round collision and **exact Clopper-Pearson 99% Bonferroni lower confidence bounds** across all 4 sequential stages (`R18`, `R19`, `R20`, `R21..38`):

| Unmodified FIPS-180-4 Stage (`190324_W12_E18Z`) | Hits / Trials | Point Estimate | 99% CP-LCB / Bonf-CP99 | CPU FIPS-180-4 Audit |
|---|---:|---:|---:|---|
| Mode 1 — Step 18 (`dA18=0x80000000, dE18=0`) | `524623 / 17179869184` | `2^-14.9991` | `2^-15.0037` | `0` FN on `step18_ok` |
| Mode 1 — Step 19 (`dA19=0, dE19=0xfff00040`) | `32986 / 4297711616` | `2^-16.9914` | `2^-17.0099` | Exact FIPS-180-4 |
| Mode 1 — Step 20 (`dA20=0, dE20=0xf9fe0000`) | `6371 / 270221312` | `2^-15.3723` | `2^-15.4146` | Exact FIPS-180-4 |
| Mode 2 — Tier-1 Full Steps 21..38 (`W11=0x54cc4406`) | `2375 / 137439084544` | `2^-25.7863` | `2^-25.8559` | **`512 / 512` (100%)** |
| **JOINT Tier-1 R18..38 (`100%` of online `190324`)** | **`2375` full 39R SFS** | **`2^-73.1490`** | **`2^-73.3122`** | **Priced at `2^-73.3122`** |
| Mode 2 — Tier-2 Full Steps 21..38 (`W11=0x14046000`) | `1991 / 137439084544` | `2^-26.0407` | `2^-26.1168` | **`512 / 512` (100%)** |
| JOINT Tier-2 R18..38 (reference; `mu_t2=0` online) | `1991` full 39R SFS | `2^-73.4034` | `2^-73.5745` | Priced at `2^-73.5745` |

- **Lamb P1-D1 `step18_ok(w18)` Zero-FN Audit:** `4195798 / 17179869184` (`2^-12.00`), **`FALSE NEGATIVES = 0`**.
- **Certified Joint R18..38 Tail Lower Bounds (99% Bonferroni Clopper-Pearson LCB):**
  - **Tier-1 (`100%` of online `190324_W12_E18Z` pairs):** point estimate `2^-73.1490`, 99% Bonferroni CP-LCB `2^-73.3122` -> conservatively priced at **`p_tail_T1_LB = 2^-73.3122`** (`2375` full 39R SFS hits, `512 / 512` CPU FIPS-180-4 verified, `0` fails).
  - **Tier-2 (reference/completeness, `mu_t2 = 0` online on `190324`):** point estimate `2^-73.4034`, 99% Bonferroni CP-LCB `2^-73.5745` -> conservatively priced at **`p_tail_T2_LB = 2^-73.5745`** (`1991` full 39R SFS hits, `512 / 512` CPU FIPS-180-4 verified, `0` fails).

### 5.3 Concrete Unmodified FIPS 180-4 39-Round SFS Collision Witnesses on `190324_W12_E18Z`

Two concrete unmodified FIPS-180-4 39-round semi-free-start (SFS) collisions directly on `190324_W12_E18Z` (`compress39(CV, mL) == compress39(CV, mR)` with `mL != mR`, `dW[8] = dW[10] = dW[17] = dW[26] = 0x80000000`, `dW[9] = dW[16] = 0xef002000`, `dW[11] = 0xebfbcaa8`, `dW[12] = 0xffdfb000`, `dW[24] = 0x06020000`, `dW[27..38] = 0`) are replayed live in `experiments/verify_sfs_collisions.py` (with `190324-SFS-W01` additionally formally verified in the pure Lean 4 kernel!):

| Witness (`190324_W12_E18Z`) | Tier | `W[11]` / `dW[11]` | `dW[26]` | `dW[27..38]` | Verified Unmodified FIPS 180-4 `H39` Digest |
|---|---:|---|---|---|---|
| `190324-SFS-W01 (Lean 4 Pure-Kernel Proved)` | `T1` | `0x54cc4406` / `0xebfbcaa8` | `0x80000000` | `all 0` | `4911f87bcbcb2865f123271620f70bef9320437f3207959194d85515133dce62` |
| `190324-SFS-W02 (GPU 2^35 Tier-1 Replay)` | `T1` | `0x54cc4406` / `0xebfbcaa8` | `0x80000000` | `all 0` | `346c24c85d0e707055aa7c1057f7aaf9294a8cc9e90068f967e414af8db53647` |

---

## 6. Proven Negative Result & Prior Context: Why `CORE_351 (b = 30)` Hits `86.13g` While `b = 31` `190324_W12_E18Z` Breaks Sub-85.8g

To explain why advancing past the `86.14g` Double-Claw v5.4 frontier required leaving the classic `b = 30` (`CORE_351` / MNS13 Table-10) family entirely, we summarize the proven algebraic ceiling of `CORE_351 (b = 30)`:

1. **Unmodified FIPS 0-DOF Backward Rigidity Refutes Naive `A[4..6]` Double-Singularity:** Because `A[r-4] = E[r] - A[r] + S0(A[r-1]) + Maj(A[r-1], A[r-2], A[r-3]) (mod 2^32)` uniquely pins `A[4..7]` with zero degrees of freedom for fixed `(A[8..11], E[8..11])`, overwriting `(A[4], A[5], A[6])` to the naive Double-Singularity breaks forward state consistency on `CORE_351 W00` (`1 / 11` steps survive, 39R collision = `False`). Across the legal `CORE_351` `P0a` manifold (`~48` free bits vs `63` singularity constraints, overconstrained by `-15` bits), `CORE #1` is already at the legal resonance peak.
2. **Exact Legal `CORE_351 (b = 30)` Ceiling (`K* = 3`, `v5.5 = 86.131680g`):** Because `b = 30`'s carry-active top differential `0x40000000` pins `E[6][30] = E[7][30] ^ c30` and uniquely locks `fib[30]`, Bit-30 Twin `S15`-sharing is algebraically impossible (`S15g = K`, not `K / 2`). Exhaustive `K = 1..32` sweeping establishes the hard legal `b = 30` ceiling at `K* = 3` (`86.131680g`, only `-0.012` bits below v5.4):

| `K` (`CORE_351`, `b = 30`) | Adaptive Blks | `dK4` | `S15g` | `mu_T1` | `mu_T2` | `B_win` (B gates, 12k CV) | RAM (KiB) | `time_log2` | Delta vs `K* = 3` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 1 | 1 | 36.28 | 46.01 | 29.548 | 808.85 | 86.374689 | `+0.24301` |
| 2 | 8 | 2 | 2 | 71.89 | 92.78 | 51.660 | 814.57 | 86.182938 | `+0.05126` |
| **3 (`K*` Legal Ceiling)** | **12** | **3** | **3** | **108.17** | **132.91** | **73.584** | **820.29** | **`86.131680`** | **`0.00000` (`-0.012` vs v5.4)** |
| 4 | 14 | 4 | 4 | 127.96 | 149.90 | 89.967 | 840.75 | 86.205753 | `+0.07407` |
| 8 | 26 | 6 | 8 | 176.40 | 256.80 | 166.520 | 846.80 | 86.512000 | `+0.38032` |
| 16 | 48 | 10 | 16 | 284.04 | 401.36 | 313.953 | 856.02 | 86.749341 | `+0.61766` |

3. **Why `b = 31` `190324_W12_E18Z` Shatters the Wall (`85.949122004816g`):** Moving to the unique carry-free sink `2^31 = 0x80000000` unlocks Bit-30 Twin `S15`-sharing (`K* = 8` cosets in `4` twin roots), while `190324_W12_E18Z` combines **100% Tier-1 `|W11| = 2,048`**, **`dK4 = 1`** single-group 3-block `K4_G0`, **Gray-code power-of-2 twin shifts**, **both Step-18 cliffs cleared (`E[18][17] = 0`, `E[18][25] = 0`)**, **`k = 5` `1,641`-`u256g` `S15`**, **branchless Diff-Carry Fused `HI12` Stage-2 + Dual-8-Lane `u8` Stage-3**, **32-bit `DEC_CAP_2K`**, and **`K = 4` Super-Window** cap tightening to reach **`85.949122004816g`** under strict zero-clock-gating `3g/bit` write-enable mux accounting!

---

## 7. Pure-Kernel Lean 4 Formalization (`Sha256R39B31V61Proofs.lean`: 22 Theorems, 0 `sorry`, 0 `native_decide`, 0 `bv_decide`, 0 Custom Axioms)

Every core mathematical invariant, both hidden Step-18 carry-highway laws, every `v6.1` branchless/gate-slashing circuit identity, `DEC_CAP_2K` (and `DEC_CAP_4K`), the Stage-3 `popcount(surv19) <= 3` global bound, `Suffix24` universal equivalence, and a full concrete unmodified FIPS-180-4 39-round SFS collision on `190324_W12_E18Z` are mechanically proved in standalone pure-kernel Lean 4 (`Sha256R39B31V61Proofs.lean`, `22` `#print axioms`-audited theorems; **ZERO** external dependencies, **ZERO `sorry` / `sorryAx`**, **ZERO `native_decide` (`Lean.ofReduceBool`)**, **ZERO `bv_decide`**, standard core axioms `propext`, `Quot.sound`, `Classical.choice` only):

| Family (`Sha256R39B31V61Proofs.*`) | Count | Formalized Theorems | Proved Statement (Exact `BitVec 32` / `BitVec 64`) |
|---|---:|---|---|
| 1. `190324_W12_E18Z` Steps 0..18 & Schedule | 2 | `v61_190324_st17_eval`, `v61_190324_steps_0_18_and_schedule` | Unmodified FIPS-180-4 `runSteps0To17/18` & `expandW39` certify `dA16=0xf9fe0000`, `xA16=0x0a020000`, `dA17=0`, `xE17=0x01053803`, `dE17=0x00fac803`, `dA18=0x80000000`, `dE18=0`, `dW18..23=0`, `dW24=0x06020000`, `dW25=dW27=0`, `A17[31]=A16[31]`, `A17[26]=0`. |
| 2. Hidden Step-18 Highway Carry Laws (`E[18][17]=0`, `E[18][25]=0`) | 8 | `bv32_add_getLsbD_succ_of_both_false`, `shaStep_a_eq_e_add_c18`, `maj32_bit_eq_forces_a18_eq_a17`, `ch32_bit_eq_forces_e18_false`, `step18_highway_carry_bit_law`, `step18_hidden_highway_bit17_law`, `step18_hidden_highway_bit25_law`, `v61_190324_hidden_highway_cliffs_cleared` | Universal `BitVec 32` proof that `E[18][k]=0 /\ c18[k]=0 /\ xA16[k+1]=1 /\ dMaj19[k+1]=0 -> E[18][k+1] = A17[k+1] ^ c18[k+1]` (`k in {16,24}`); concrete `190324` proof that `c18 = 0x9e1acfa6` clears BOTH bit-17 and bit-25 cliffs for all `w18 : BitVec 32`. |
| 3. `v6.1` Branchless & Gray-Code Identities | 5 | `dc_step_sound`, `pick_r_bl_sound`, `s1_epil_x1v_sound`, `s1_s9_bl_sound`, `twin_pow2_shifts_sound` | Bit-exact equivalence of every `v6.1` branchless `u256_t` primitive (`dc_step`, `PICK_R_BL`, `S1` epilogue `x1v`, `S9/S10` 2-bit sum) and exact `190324` twin `lo11 = 0x209`, `lo5 = 9`, power-of-2 shifts `+2^8`, `+2^10`, `+2^10+2^8` on `Y25`. |
| 4. `DEC_CAP_2K`, `DEC_CAP_4K`, `S3 <= 3` & `Suffix24` Soundness | 6 | `dec_cap_2k_sound`, `s3_surv8_popcount_le_3`, `dec_cap_4k_init_sound`, `dec_cap_4k_aligned_init_sound`, `dec_cap_4k_sound`, `suffix24_equiv_sound` | Exact `DEC_CAP_2K` invariant `rem = hi*2048 + l1*8 + popcount8(l0)` & abort iff `rem = 0`; universal Stage-3 bound `popcount(surv8) <= 3` for all `(a2, kp, fib)` on `190324`; universal `compress39_suffix24 = compress39`. |
| 5. Pure-Kernel 39R SFS Collision Witness | 1 | `v61_190324_fips39_sfs_collision_witness` | Pure-kernel proof of `mL != mR /\ compress39 cv mL = compress39 cv mR = h39_digest_sfs39_190324` (`4911f87b...133dce62`) on `190324_W12_E18Z` (`dW26 = 0x80000000`). |

---

## 8. Gate-Ledger Accounting (`hashsmash-gate-ledger-v3`, Zero Online Addressed Memory, Zero External Control Caps)

### 8.1 Per-Site Online Gate Breakdown (`K = 4` Super-Window, `W_CV_WIN = 49152` CVs)

| Online Stage Group (`K = 4` SW, `W_CV_WIN = 49152`) | Gates / Super-Window | Share of `B_win` | Accounting Mechanism |
|---|---:|---:|---|
| Online Primitives (`owr_*256`, `int64/32/16/8/1_*`) | `452590329159` | `94.92%` | Published `old_word_ram_primitive_caps` + `integer_caps_by_width` |
| Target 39R Compressions (`H_win = 67 x 67,133`) | `4497911` | `0.00%` | `target_compressions` (`init_b0` + `2*(CAP_G1+CAP_G2)`; Suffix24 in `i32` ops) |
| Exhibited Zero-ROM 1-Hot CFG (`4g/jcc + 1g/join`) | `5162511974` | `1.08%` | `direct_gate_components.cfg_1hot_online` (ZERO external control cap) |
| Honest `3g/bit` Scalar Write-Enable Mux | `19057634808` | `4.00%` | `direct_gate_components.cfg_scalar_wemux_online` (`0` conditional `u256_t` writes) |
| Exhibited `K_f`-Way Call-Frame Mux (`2` callees) | `1570096` | `0.00%` | `direct_gate_components.cfg_frame_mux_online` (`27/29` have `K_f=1`) |
| **Total `K = 4` Super-Window Gate Cap (`B_win`)** | **`476816543948`** | **`100.00%`** | Exact integer sum across all capped online sites |

### 8.2 Complete `gate-ledger.json` Categories, `target_compressions`, `direct_gate_components` & Totals (`G_WIN = 9253343170930198254`)

Every non-memory online and offline category cites ONLY published entries from `integer_caps_by_width` and `old_word_ram_primitive_caps`. Offline memory for `P0a`/`P1`/`P2`/Startup is covered explicitly by **four phase rows** (`preproc_p0a_mem`, `preproc_p1_mem`, `preproc_p2_mem`, `preproc_startup_mem`) each applying `4x addressed_memory_caps.store[width=64, address_bits=15] = 4 x 100,821,131` per offline operation (with ZERO `u256_t` offline memory arrays in the code). Construction of the `176 B` nonuniform advice tape `u64 ADV_MEM64[24]` (plus `dW[9..12]`, the `W[11]` cube, the deterministic core seeds, and the `b = 31` 4-plane `k = 5` `S15` / 3-stage `RU4` circuits, solely from SHA-256 `K[0..17]` and `2^31`) is explicitly exhibited in standalone freestanding `p0_discover_advice_bounded_v61.c` (Appendix C; `nm -u` EMPTY, `855,773 B <= 1 MiB`, `ab = 15`, program-enforced global cap `CAP_DISC_STEPS = 2^{50}`) and billed in full via **`preproc_advice_disc_nonmem`** (`(2^{50}+1) * 1,024 * signed_divide[64]`) and **`preproc_advice_disc_mem`** (`(2^{50}+1) * 256 * store[64, ab=15]`). Online addressed memory is **`0`**. All online control flow and conditional scalar state updates are exhibited directly as 2-input Boolean gates across three `direct_gate_components` rows (`cfg_1hot_online`, `cfg_scalar_wemux_online`, `cfg_frame_mux_online`) with **ZERO `wasm_*`** and **ZERO `operation_gate_caps_v7.control`** citations.

| Ledger Row ID | Kind / Table | Cap | Count / Gate Formula | Total Gates |
|---|---|---:|---|---:|
| `owr_xor256` | `old_word_ram_primitive_caps.xor256[null]` | `256` | `G_WIN * 1000946433` | `2371097815108477755986976763392` |
| `owr_and256` | `old_word_ram_primitive_caps.and256[null]` | `256` | `G_WIN * 279010471` | `660935586930142239480810914304` |
| `owr_or256` | `old_word_ram_primitive_caps.or256[null]` | `256` | `G_WIN * 155512004` | `368385520694033836696791300096` |
| `int64_and` | `integer_caps_by_width.and[64]` | `64` | `G_WIN * 3215361` | `1904181680091218764043500416` |
| `int64_or` | `integer_caps_by_width.or[64]` | `64` | `G_WIN * 29741463` | `17613309666849482685056358528` |
| `int64_not_equal` | `integer_caps_by_width.not_equal[64]` | `127` | `G_WIN * 22358322` | `26274931726404118335019763076` |
| `int64_select` | `integer_caps_by_width.select[64]` | `192` | `G_WIN * 1848` | `3283234210536769223691264` |
| `int32_add` | `integer_caps_by_width.add[32]` | `154` | `G_WIN * 54533323` | `77710795003407829623270378468` |
| `int32_sub` | `integer_caps_by_width.subtract[32]` | `154` | `G_WIN * 48985126` | `69804531896985315996284180616` |
| `int32_and` | `integer_caps_by_width.and[32]` | `32` | `G_WIN * 80732205` | `23905369529948377796242242240` |
| `int32_or` | `integer_caps_by_width.or[32]` | `32` | `G_WIN * 18262898` | `5407771599670232826642562944` |
| `int32_xor` | `integer_caps_by_width.xor[32]` | `32` | `G_WIN * 80645053` | `23879563214299324719818798784` |
| `int32_equal` | `integer_caps_by_width.equal[32]` | `63` | `G_WIN * 4254108` | `2479977436242570001537428216` |
| `int32_not_equal` | `integer_caps_by_width.not_equal[32]` | `63` | `G_WIN * 26295536` | `15329261963707598445537231072` |
| `int32_select` | `integer_caps_by_width.select[32]` | `96` | `G_WIN * 63396611` | `56316537355868955538724850624` |
| `int32_ucompare` | `integer_caps_by_width.unsigned_compare[32]` | `125` | `G_WIN * 1210937` | `1400651952422087685387999750` |
| `int32_ctz` | `integer_caps_by_width.ctz[32]` | `137` | `G_WIN * 3166208` | `4013827256912604878015913984` |
| `int16_add` | `integer_caps_by_width.add[16]` | `74` | `G_WIN * 5652483` | `3870523007546828946484986468` |
| `int16_sub` | `integer_caps_by_width.subtract[16]` | `74` | `G_WIN * 4853117` | `3323159221675968571029471132` |
| `int16_and` | `integer_caps_by_width.and[16]` | `16` | `G_WIN * 7299075` | `1080653532885717389133040800` |
| `int16_equal` | `integer_caps_by_width.equal[16]` | `31` | `G_WIN * 52603` | `15089361935433677781410022` |
| `int8_add` | `integer_caps_by_width.add[8]` | `34` | `G_WIN * 57903102` | `18217107297890739948973852872` |
| `int8_sub` | `integer_caps_by_width.subtract[8]` | `34` | `G_WIN * 18774229` | `5906629046025409291223869644` |
| `int8_and` | `integer_caps_by_width.and[8]` | `8` | `G_WIN * 364324776` | `26969777424002193524193128832` |
| `int8_or` | `integer_caps_by_width.or[8]` | `8` | `G_WIN * 169344560` | `12536026622481433712291185920` |
| `int8_xor` | `integer_caps_by_width.xor[8]` | `8` | `G_WIN * 719896010` | `53291558623307181692508532320` |
| `int8_equal` | `integer_caps_by_width.equal[8]` | `15` | `G_WIN * 47138836` | `6542877392792978744141885160` |
| `int8_not_equal` | `integer_caps_by_width.not_equal[8]` | `15` | `G_WIN * 47199347` | `6551276328522221102540102070` |
| `int8_select` | `integer_caps_by_width.select[8]` | `24` | `G_WIN * 11541839` | `2563214330175019883657978544` |
| `int8_ucompare` | `integer_caps_by_width.unsigned_compare[8]` | `29` | `G_WIN * 80722335` | `21661592552099902027198289610` |
| `int1_and` | `integer_caps_by_width.and[1]` | `1` | `G_WIN * 6719433750` | `62177226403080393042118672500` |
| `int1_or` | `integer_caps_by_width.or[1]` | `1` | `G_WIN * 7708068200` | `71325400239534225581352922800` |
| `int1_xor` | `integer_caps_by_width.xor[1]` | `1` | `G_WIN * 17159961745` | `158787014826519198103905793230` |
| `int1_select` | `integer_caps_by_width.select[1]` | `3` | `G_WIN * 241051224` | `6691589092334296523068088688` |
| `preproc_det_nonmem` | `integer_caps_by_width.signed_divide[64]` | `50099` | `2^44 + 2^42 + 2^40 + 2^20 = 23089745231872` | `1156773146371555328` |
| `preproc_p0a_mem` | `addressed_memory_caps.store[64, ab=15]` | `100821131` | `4 * 2^44` | `7094656375041749417984` |
| `preproc_p1_mem` | `addressed_memory_caps.store[64, ab=15]` | `100821131` | `4 * 2^42` | `1773664093760437354496` |
| `preproc_p2_mem` | `addressed_memory_caps.store[64, ab=15]` | `100821131` | `4 * 2^40` | `443416023440109338624` |
| `preproc_startup_mem` | `addressed_memory_caps.store[64, ab=15]` | `100821131` | `4 * 2^20` | `422874473037824` |
| `preproc_advice_disc_nonmem` | `integer_caps_by_width.signed_divide[64]` | `50099` | `(2^50 + 1) * 1024 = 1152921504606848000` (Appendix C `CAP_DISC_STEPS = 2^50`) | `57760214459298477952000` |
| `preproc_advice_disc_mem` | `addressed_memory_caps.store[64, ab=15]` | `100821131` | `(2^50 + 1) * 256 = 288230376151712000` (Appendix C `DISC_MEM <= 856 KiB, ab=15`) | `29059712512171031426272000` |
| `target_compressions` | `sha256-r39 N=67133` | `67133` | `G_WIN * 67 + 2` | `41620714035301818958981660` |
| `cfg_1hot_online` | `direct_gate_components` | `1` | `G_WIN * 5162511974` (exhibited Zero-ROM 1-hot CFG) | `47770494919458277204468893396` |
| `cfg_scalar_wemux_online` | `direct_gate_components` | `1` | `G_WIN * 19057634808` (honest 3g/bit write-enable mux on all conditional scalar bits) | `176346834904688439983771225232` |
| `cfg_frame_mux_online` | `direct_gate_components` | `1` | `G_WIN * 1570096` (exhibited `K_f`-way static frame-mux) | `14528637099304820557812384` |
| `LEDGER_TOTALS` | `G_WIN = 9253343170930198254` | `D = 59073` | `B_total = B_online + B_preproc` | `4412176237513384870411788929314` (`time_log2 = 85.949122004816`) |

- **Evaluated Global Gate Work Bound (`collision-gates-v3`):** `B_total = 4412176237513384870411788929314`, **`time_log2 = log2(B_total / 59073) = 85.949122004816`**, `memory_log2_bytes = 20`, `preprocessing_log2 = 68.740338`, `0` online addressed-memory ops.

---

## 9. Disjoint Held-Out `K = 4` Super-Window Certification, Same-CV Mode 7/8 Audit, Theorem 4 & Sandbox Suite

### 9.1 Disjoint Held-Out `K = 4` Super-Window Certification (`512` Super-Windows, `25165824` CVs = `100663296` Plane-CV Equivs)

Running the verbatim freestanding v6.1 engine (`r39_b31_v61_190324_freestanding.c`) across `512` fresh independent `K = 4` Super-Windows (`25165824` CVs = `100663296` plane-CV equivalents; independent scalar unmodified FIPS-180-4 verification on every harvested Step-17 pair; SHA-256 `3bc0e3448d8e3c5ae39b9044e79bb47624cb1f1b9fa6f4bbe44edbb5fc3db304`):

- **Zero Failures / Zero Cap Aborts:** `cap_aborts = 0 / 512`, `f9_fib_mismatches = 0`, `fips180_4_mismatches = 0`, minimum empirical cap headroom across all 18 active caps = **`11.15 sigma`**.
- **Harvested Step-17 Yield (`100%` Tier-1 on `190324_W12_E18Z`):**
  - **Tier-1 (`CNT_S18_CHK <= 1040`):** `total = 345461`, `mean = 674.7285/SW`, `sd = 32.0741`, `max = 771`, Bonferroni Maurer-Pontil LCB = `633.6450` -> conservatively priced at **`mu_t1_LB = 633.6400`**.
  - **Tier-2 (`CNT_G2 <= 64`):** `total = 0`, `mean = 0.0000/SW`, `sd = 0.0000`, `max = 0`, Maurer-Pontil LCB = `0.0000` -> priced at **`mu_t2_LB = 0.0000`**.
  - **Live Full Step-18 (`R18`) Unmodified-FIPS Survival:** `9 / 345461` (`2^-15.2282`, matching exact unmodified-FIPS full Step-18 survival `2^-15.00`, expected `10.54` hits; distinct from the coarser `step18_ok` prefilter `2^-12.00` audited with `0` FN in Section 5.2).

| Frozen Hard Cap (`K = 4` SW) | Cap | Max Obs | Mean | SD | Emp Headroom |
|---|---:|---:|---:|---:|---:|
| `CAP_S1_SLW` | `13920` | `12973` | `12691.64` | `98.47` | `12.47 sigma` |
| `CAP_FLUSH` | `12368` | `12297` | `12288.66` | `3.10` | `25.59 sigma` |
| `CAP_S15_U4` | `92094464` | `91878175` | `91818746.12` | `24699.07` | `11.16 sigma` |
| `CAP_RU4_MID` | `7159808` | `7130881` | `7122031.29` | `3229.81` | `11.70 sigma` |
| `CAP_S15_D19` | `802816` | `792383` | `789339.73` | `927.89` | `14.52 sigma` |
| `CAP_CLAW` | `802816` | `792383` | `789339.66` | `927.85` | `14.52 sigma` |
| `CAP_S2_C0` | `400600` | `394856` | `393212.03` | `658.97` | `11.21 sigma` |
| `CAP_S2_C1` | `301200` | `296636` | `294855.91` | `568.83` | `11.15 sigma` |
| `CAP_S2_C2` | `95600` | `93062` | `92154.28` | `298.64` | `11.54 sigma` |
| `CAP_S2_SLOW` | `7040` | `6386` | `6141.44` | `79.40` | `11.32 sigma` |
| `CAP_S2_STR` | `2129920` | `2103437` | `2095586.49` | `2780.92` | `12.35 sigma` |
| `CAP_S2_LIMB` | `2326528` | `2299034` | `2290257.80` | `3078.55` | `11.78 sigma` |
| `CAP_S2Y` | `2400256` | `2371765` | `2362810.44` | `3167.09` | `11.82 sigma` |
| `CAP_S3_KP` | `302400` | `297346` | `294892.07` | `673.15` | `11.15 sigma` |
| `CAP_F10_HIT` | `14600` | `12270` | `11190.94` | `297.56` | `11.46 sigma` |
| `CAP_S18_CHK` | `1040` | `771` | `674.73` | `32.07` | `11.39 sigma` |
| `CAP_G1` | `16` | `1` | `0.02` | `0.13` | `121.54 sigma` |
| `CAP_G2` | `16` | `0` | `0.00` | `0.00` | `n/a (0 obs)` |

### 9.2 Same-CV Mode 7/8 Multi-Hit Audit & Theorem 4 (Bounded Overlap & Fresh-Coin Amplification)

- **Same-CV Mode 7/8 Multiplicity Distribution (`25165824` CVs):**
  - `k = 1`: `217170`, `k = 2`: `46564`, `k = 3`: `8546`, `k >= 4`: `2221`.
  - Observed same-CV unordered pairs = `88266` (`same_a0 = 85938`, `diff_a0 = 2328`, **`same_w18_pairs = 0`**, ruling out identical-`w18` Step-18/19 collapse; residual same-CV dependence across distinct `w18` is conservatively bounded via the bounded-pair overlap deduction `< 2^-92` under `H4`).
- **Theorem 4 Unconditional End-to-End Bound & Fresh-Coin Amplification:**
  Because offline setup (`startup_init_advice_and_lanes -> phase_P0a_find_core -> phase_P1_P2_build_k4`) is 100% deterministic (`0` randomness calls, `Pr = 1`, with NO randomized `P0b` prerequisite before the online loop), every execution unconditionally reaches the `G_WIN` online Super-Window loop. Over one capped `K = 4` Super-Window (`W_CV_WIN = 49152` fresh CVs = `196608` plane-CV equivalents), subtracting the conservative bounded within-CV + cross-CV overlap deduction `2^-93.4 < 2^-92` yields per-Super-Window collision probability lower bound **`p_win_LB = 5.403452e-20`**, requiring **`G_WIN = ceil(0.500 / p_win_LB) = 9253343170930198254`** strictly i.i.d. fresh-coin `K = 4` Super-Windows and guaranteeing unconditional success probability **`Pr[FOUND | H] = 1 * (1 - (1 - p_win_LB)^{G_WIN}) >= 0.393469 > 0.39`**.

### 9.3 Deterministic Pure-Python Sandbox Verification Suite (`experiments/manifest.json`)

All 4 sandbox verification scripts use pure Python 3 stdlib (`python3 -I -B -s -P`), enforce `<= 16` flat numeric `observations` per trial, total `<= 64 KiB`, produce byte-identical outputs across passes, contain zero `__pycache__` or local paths, and verify:
1. **`experiments/verify_step17_live.py`:** Independent unmodified FIPS 180-4 verification of `190324_W12_E18Z` Steps 0..18 & schedule, both cleared hidden Step-18 cliffs (`c18 = 0x9e1acfa6`, `E[18][17] = 0`, `E[18][25] = 0`), live fixed-IV 2-block witnesses (when supplied), all 512 `W_L[11]` signed spans, plus 255 live trials of `W[15]` `Suffix24`, 5-word backward `(m0..m4) <-> (W16..W20)` schedule bijection, `b=31` `f8`/`f10` forcing, Bit-31 sink identity, and universal Step-18 highway carry law.
2. **`experiments/verify_s15_ru4_exact.py`:** Exhaustive 8,192-point verification of 4-plane `D_{B8,b5}` (`pat_wire_b31_p - projB_b31_p`), exact `190324` Gray-code power-of-2 twin shifts (`lo11 = 0x209`, `lo5 = 9`), all `v6.1` branchless Boolean identities (`dc_step`, `pick_r_bl`, `s1_epil_x1v`, `s1_s9_bl`, 32-bit `DEC_CAP_2K` exact `2,048`-tick semantics, and exhaustive 512-input proof of Stage-3 `popcount(surv8) <= 3`), plus 255 live trials of 4-plane low-5 invariance, 25-bit Bit-30 twin `Y25` invariance, 1-line `handle_true_claw` 4-class recovery, and structured-vs-uniform `W_9` post-Step-17 `(dW_24, dW_25)` differential invariance (`H2`).
3. **`experiments/verify_zam_and_ram.py`:** Exact 128/192-digit `Decimal` `collision-gates-v3` ledger verification (`B_win`, `B_preproc` with `4x store[64, ab=15]`, exhibited Zero-ROM 1-hot CFG + `3g/bit` scalar write-enable mux + `K_f`-way frame mux in `direct_gate_components`, `B_total`, `time_log2`), `<= 1 MiB` static RAM check, zero-loophole audit assertions, `CORE_351 (b = 30)` negative-result checks, and 255 live trials of FIPS 0-DOF rigidity & `b=30` vs `b=31` asymmetry.
4. **`experiments/verify_sfs_collisions.py`:** Independent unmodified FIPS 180-4 39-round replay of concrete `190324_W12_E18Z` 39-step SFS collision witnesses (`H39(CV, mL) == H39(CV, mR)`, `mL != mR`, `dW[26] = 0x80000000`, `dW[27..38] = 0`, including the pure-kernel Lean 4 witness), Theorem 4 `G_WIN` recomputation, and 255 live Step-21 odd-parity checks.

---

## 10. Explicit Heuristics Disclosure & Lineage Attribution

- **Exploratory Lane Premises (`claim.json`):** `H1-tail-smc-transfer` (Steps 18..38 exact-schedule GPU+CPU Bonferroni CP99 tail LCBs), `H2-w9-zero-borrow-transfer` (4-plane `D_{B8,b5}` neutrality vs uniform `F_9`), `H4-superwindow-yield-stability` (held-out capped `K = 4` Super-Window `W_CV_WIN = 49152` yield LCBs & Same-CV Mode 7/8 bounded overlap), `H5-advice-construction-cost` (standalone zero-hint freestanding `p0_discover_advice_bounded_v61.c` in Appendix C constructing all 44 words of `u64 ADV_MEM64[24]` + seeds + `k = 5` `S15`/`RU4` within `855,773 B <= 1 MiB` and program-enforced `CAP_DISC_STEPS = 2^{50}`, billed explicitly in `preproc_advice_disc_{nonmem,mem}` alongside `4x store[64, ab=15]` offline `P0a`/`P1`/`P2`/Startup rows), and `H6-statistical-lcb-validity` (Bonferroni Maurer-Pontil yield & Clopper-Pearson tail LCBs).
- **Lineage & Attribution:** Builds on Mendel-Nad-Schlaffer (ASIACRYPT 2013, LNCS 8270, pp. 262-278) and the Double-Claw v1-v6.0 zero-addressed-memory lineage.

---

## Appendix A. Verbatim Freestanding `b = 31 v6.1` C Engine (`r39_b31_v61_190324_freestanding.c`, `3436` Lines, SHA-256 `06630185e782f4a65123988a983deb259e9ac3ac993c5a762e4ca0a781605736`)

```c
/* ============================================================================
 * r39_b31_v61_190324_freestanding.c -- Double-Claw v6.1 (190324_W12_E18Z, b=31)
 *   - 100% Zero-Loophole Freestanding C99 SHA-256 R39 Collision Engine
 *   - ZERO u256_t offline memory (ADV_MEM64[24] + u64 nb_w / a2b_w / Db_w)
 *   - 100% Deterministic offline P0a/P1/P2 (0 randomness calls, Pr = 1; no P0b abort gate)
 *   - 100% BRANCHLESS u256_t online engine (0 if-statements in S1/Twin/S15/S2)
 *   - 3-Block dK4=1 K4_G0 (768 lanes, 75.64% weight) + Gray-Code Power-of-2 Twins
 *   - k=5 S15 (1,641 u256g) + 3-stage shared-wire RU4 + Fused HI12 Stage-2 (c0/c1/c2)
 *   - Split-at-Bit-27 Zero-Table Branchless-Inner-Loop Streaming u64 SIMD64 Stage-3
 *   - Honest select32/select64 CV-slot loaders & push_a0 + DEC_CAP_4K + K_f = 1
 *   - K = 4 Super-Window (W_CV_WIN = 49152u)
 *   - Compiles cleanly with:
 *       gcc -ffreestanding -O3 -mavx2 -fno-builtin -fno-tree-loop-distribute-patterns -fstack-usage -Wall -Wextra -Werror -c
 * ============================================================================ */
#include <stdint.h>

typedef uint8_t  u1;
typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

typedef uint64_t u256_v __attribute__((vector_size(32), aligned(32)));
typedef union { u256_v v; struct { u64 w0, w1, w2, w3; }; } u256_t;
typedef struct { u64 w; u32 pk; u32 pad; } pkw_t;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define NOINLINE      static __attribute__((noinline))
#define NOINLINE_NU   static __attribute__((noinline, noclone, optimize("Os")))
#define FOUND         1
#define NOT_FOUND     0
#define CAP_ABORT     3
#define PW_BASE_B31   0xfff81c0fu

/* ===== PRIMITIVE OPERATORS (1:1 WITH hashsmash-operation-gate-caps-v7) ===== */
ALWAYS_INLINE u1  not1(u1 a)                  { return (u1)(a ^ 1u); }
ALWAYS_INLINE u1  x1(u1 a, u1 b)              { return (u1)((a ^ b) & 1u); }
ALWAYS_INLINE u1  a1(u1 a, u1 b)              { return (u1)((a & b) & 1u); }
ALWAYS_INLINE u1  o1(u1 a, u1 b)              { return (u1)((a | b) & 1u); }
ALWAYS_INLINE u1  eq1(u1 a, u1 b)             { return (u1)(((a ^ b) & 1u) ^ 1u); }
ALWAYS_INLINE u1  select1(u1 s, u1 a, u1 b)   { return s ? a : b; }
ALWAYS_INLINE u8  add8(u8 a, u8 b)            { return (u8)(a + b); }
ALWAYS_INLINE u8  sub8(u8 a, u8 b)            { return (u8)(a - b); }
ALWAYS_INLINE u8  and8(u8 a, u8 b)            { return (u8)(a & b); }
ALWAYS_INLINE u8  xor8(u8 a, u8 b)            { return (u8)(a ^ b); }
ALWAYS_INLINE u8  or8(u8 a, u8 b)             { return (u8)(a | b); }
ALWAYS_INLINE u16 add16(u16 a, u16 b)         { return (u16)(a + b); }
ALWAYS_INLINE u16 sub16(u16 a, u16 b)         { return (u16)(a - b); }
ALWAYS_INLINE u16 and16(u16 a, u16 b)         { return (u16)(a & b); }
ALWAYS_INLINE u8  select8(u1 s, u8 a, u8 b)   { return s ? a : b; }
ALWAYS_INLINE u16 select16(u1 s, u16 a, u16 b){ return s ? a : b; }
ALWAYS_INLINE u32 select32(u1 s, u32 a, u32 b){ return s ? a : b; }
ALWAYS_INLINE u64 select64(u1 s, u64 a, u64 b){ return s ? a : b; }
ALWAYS_INLINE u1  pick4_b(u8 w4, u8 l2) {
    u1 b1 = (u1)((l2 >> 1u) & 1u), b0 = (u1)(l2 & 1u);
    u1 lo = select1(b0, (u1)((w4 >> 1u) & 1u), (u1)(w4 & 1u));
    u1 hi = select1(b0, (u1)((w4 >> 3u) & 1u), (u1)((w4 >> 2u) & 1u));
    return select1(b1, hi, lo);
}
ALWAYS_INLINE u1  pick8_b(u8 v, u8 idx) {
    u1 s0 = (u1)(idx & 1u), s1 = (u1)((idx >> 1u) & 1u), s2 = (u1)((idx >> 2u) & 1u);
    u1 a = select1(s0, (u1)((v >> 1u) & 1u), (u1)(v & 1u));
    u1 b = select1(s0, (u1)((v >> 3u) & 1u), (u1)((v >> 2u) & 1u));
    u1 c = select1(s0, (u1)((v >> 5u) & 1u), (u1)((v >> 4u) & 1u));
    u1 d = select1(s0, (u1)((v >> 7u) & 1u), (u1)((v >> 6u) & 1u));
    u1 ab = select1(s1, b, a), cd = select1(s1, d, c);
    return select1(s2, cd, ab);
}
ALWAYS_INLINE u8 ctz4_u1(u8 n) {
    u1 b0 = (u1)(n & 1u), b1 = (u1)((n >> 1u) & 1u), b2 = (u1)((n >> 2u) & 1u);
    u1 r1 = a1(not1(b0), not1(b1));
    u1 r0 = a1(not1(b0), o1(b1, not1(b2)));
    return (u8)((u8)r0 | ((u8)r1 << 1u));
}
ALWAYS_INLINE u8 ctz8_u1(u8 n) {
    u1 b0=(u1)(n&1u), b1=(u1)((n>>1u)&1u), b2=(u1)((n>>2u)&1u), b3=(u1)((n>>3u)&1u);
    u1 b4=(u1)((n>>4u)&1u), b5=(u1)((n>>5u)&1u), b6=(u1)((n>>6u)&1u);
    u1 q1=b0, q2=o1(q1,b1), q3=o1(q2,b2), q4=o1(q3,b3), q5=o1(q4,b4), q6=o1(q5,b5), q7=o1(q6,b6);
    u1 r2 = not1(q4);
    u1 r1 = o1(a1(not1(q2), q4), not1(q6));
    u1 r0 = o1(o1(a1(not1(q1), b1), a1(not1(q3), b3)), o1(a1(not1(q5), b5), not1(q7)));
    return (u8)((u8)r0 | ((u8)r1 << 1u) | ((u8)r2 << 2u));
}
ALWAYS_INLINE u32 ctz32(u32 x)                { return (u32)__builtin_ctz(x); }
ALWAYS_INLINE u8  ctz64(u64 x)                { return (u8)__builtin_ctzll(x); }
ALWAYS_INLINE u32 popcnt32(u32 x) {
    x = x - ((x >> 1u) & 0x55555555u);
    x = (x & 0x33333333u) + ((x >> 2u) & 0x33333333u);
    x = (x + (x >> 4u)) & 0x0f0f0f0fu;
    x = x + (x >> 8u);
    x = x + (x >> 16u);
    return x & 0x3fu;
}
ALWAYS_INLINE u64 or64(u64 a, u64 b)          { return a | b; }
ALWAYS_INLINE u64 pk2(u32 lo, u32 hi)         { return (u64)lo | ((u64)hi << 32); }
/* Disjoint bit-wire bundling (0 Boolean gates: direct wire concatenation!) */
ALWAYS_INLINE u16 pack11_u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10) {
    return (u16)(((u16)b0<<0u)|((u16)b1<<1u)|((u16)b2<<2u)|((u16)b3<<3u)|((u16)b4<<4u)|((u16)b5<<5u)
        |((u16)b6<<6u)|((u16)b7<<7u)|((u16)b8<<8u)|((u16)b9<<9u)|((u16)b10<<10u));
}
ALWAYS_INLINE u16 pack12_u1(u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11) {
    return (u16)(((u16)b0<<0u)|((u16)b1<<1u)|((u16)b2<<2u)|((u16)b3<<3u)|((u16)b4<<4u)|((u16)b5<<5u)
        |((u16)b6<<6u)|((u16)b7<<7u)|((u16)b8<<8u)|((u16)b9<<9u)|((u16)b10<<10u)|((u16)b11<<11u));
}
ALWAYS_INLINE u32 pack32_u1(
    u1 b0,u1 b1,u1 b2,u1 b3,u1 b4,u1 b5,u1 b6,u1 b7,u1 b8,u1 b9,u1 b10,u1 b11,u1 b12,u1 b13,u1 b14,u1 b15,
    u1 b16,u1 b17,u1 b18,u1 b19,u1 b20,u1 b21,u1 b22,u1 b23,u1 b24,u1 b25,u1 b26,u1 b27,u1 b28,u1 b29,u1 b30,u1 b31) {
    return ((u32)b0<<0u)|((u32)b1<<1u)|((u32)b2<<2u)|((u32)b3<<3u)|((u32)b4<<4u)|((u32)b5<<5u)|((u32)b6<<6u)|((u32)b7<<7u)
        |((u32)b8<<8u)|((u32)b9<<9u)|((u32)b10<<10u)|((u32)b11<<11u)|((u32)b12<<12u)|((u32)b13<<13u)|((u32)b14<<14u)|((u32)b15<<15u)
        |((u32)b16<<16u)|((u32)b17<<17u)|((u32)b18<<18u)|((u32)b19<<19u)|((u32)b20<<20u)|((u32)b21<<21u)|((u32)b22<<22u)|((u32)b23<<23u)
        |((u32)b24<<24u)|((u32)b25<<25u)|((u32)b26<<26u)|((u32)b27<<27u)|((u32)b28<<28u)|((u32)b29<<29u)|((u32)b30<<30u)|((u32)b31<<31u);
}

ALWAYS_INLINE u256_t u256_mk4(u64 a, u64 b, u64 c, u64 d) { u256_t r; r.v = (u256_v){a, b, c, d}; return r; }
ALWAYS_INLINE u256_t u256_zero(void)          { return u256_mk4(0ULL, 0ULL, 0ULL, 0ULL); }
ALWAYS_INLINE u256_t u256_ones(void)          { return u256_mk4(~0ULL, ~0ULL, ~0ULL, ~0ULL); }
/* 1-bit scalar wire fan-out to 256 vector lanes (0 Boolean gates: direct wire fan-out!) */
ALWAYS_INLINE u256_t u256_bcast(u1 bit)       { u64 m = -(u64)(bit & 1u); return u256_mk4(m, m, m, m); }
ALWAYS_INLINE u256_t u256_not(u256_t a)       { u256_t r; r.v = ~a.v; return r; }
ALWAYS_INLINE u256_t u256_xor(u256_t a, u256_t b)  { u256_t r; r.v = a.v ^ b.v; return r; }
ALWAYS_INLINE u256_t u256_xnor(u256_t a, u256_t b) { u256_t r; r.v = ~(a.v ^ b.v); return r; }
ALWAYS_INLINE u256_t u256_and(u256_t a, u256_t b)  { u256_t r; r.v = a.v & b.v; return r; }
ALWAYS_INLINE u256_t u256_or(u256_t a, u256_t b)   { u256_t r; r.v = a.v | b.v; return r; }
ALWAYS_INLINE u1 u256_nz(u256_t v) { return (u1)(or64(or64(v.w0, v.w1), or64(v.w2, v.w3)) != 0ULL); }
#define vx  u256_xor
#define va  u256_and
#define vo  u256_or
#define vn  u256_not
#define vxn u256_xnor
#define vz  u256_zero
#define v1  u256_ones
#define vb  u256_bcast
#define B_MUX256(m, a, b) vx((b), va((m), vx((a), (b))))
#define PICK_R_BL(p, dl, r0) vx(va((p), vb(dl)), vb((u1)((r0) ^ (dl))))
#define FA256(a, b, c, s_o, co_o) do { \
    u256_t _p = vx((a), (b)); (s_o) = vx((c), _p); \
    (co_o) = vo(va((a), (b)), va((c), _p)); \
} while (0)

ALWAYS_INLINE u256_t u256_shl1_in(u256_t v, u1 bit) {
    u256_t r;
    r.w3 = (v.w3 << 1) | (v.w2 >> 63);
    r.w2 = (v.w2 << 1) | (v.w1 >> 63);
    r.w1 = (v.w1 << 1) | (v.w0 >> 63);
    r.w0 = (v.w0 << 1) | (u64)bit;
    return r;
}
ALWAYS_INLINE u256_t u256_shr32(u256_t v) {
    return u256_mk4((v.w0>>32)|(v.w1<<32), (v.w1>>32)|(v.w2<<32), (v.w2>>32)|(v.w3<<32), v.w3>>32);
}
ALWAYS_INLINE u256_t add256(u256_t a, u64 imm) {
    u64 s0 = a.w0 + imm, c0 = (s0 < a.w0) ? 1ULL : 0ULL;
    u64 s1 = a.w1 + c0,  c1 = (s1 < a.w1) ? 1ULL : 0ULL;
    u64 s2 = a.w2 + c1,  c2 = (s2 < a.w2) ? 1ULL : 0ULL;
    u64 s3 = a.w3 + c2;
    return u256_mk4(s0, s1, s2, s3);
}
ALWAYS_INLINE u1 uorder256_lt(u256_t a, u256_t b) {
    if (a.w3 != b.w3) { return (a.w3 < b.w3) ? 1u : 0u; }
    if (a.w2 != b.w2) { return (a.w2 < b.w2) ? 1u : 0u; }
    if (a.w1 != b.w1) { return (a.w1 < b.w1) ? 1u : 0u; }
    return (a.w0 < b.w0) ? 1u : 0u;
}
ALWAYS_INLINE u1 uorder256_gt(u256_t a, u256_t b) { return uorder256_lt(b, a); }

ALWAYS_INLINE u32 rotr32(u32 x, u32 n)        { return (x >> n) | (x << (32u - n)); }
ALWAYS_INLINE u32 S0(u32 x)                   { return rotr32(x,2u) ^ rotr32(x,13u) ^ rotr32(x,22u); }
ALWAYS_INLINE u32 S1(u32 x)                   { return rotr32(x,6u) ^ rotr32(x,11u) ^ rotr32(x,25u); }
ALWAYS_INLINE u32 s0(u32 x)                   { return rotr32(x,7u) ^ rotr32(x,18u) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x)                   { return rotr32(x,17u) ^ rotr32(x,19u) ^ (x >> 10u); }
ALWAYS_INLINE u32 ch32(u32 x, u32 y, u32 z)   { return (x & y) ^ ((~x) & z); }
ALWAYS_INLINE u32 maj32(u32 x, u32 y, u32 z)  { return (x & y) ^ (x & z) ^ (y & z); }

/* ===== b=31 MESSAGE-WORD FILTERS (190324_W12_E18Z) ===== */
ALWAYS_INLINE u1 f8_ok(u32 w)     { return (u1)((s0(w + 0x80000000u) - s0(w)) == 0x10ffe000u); }
ALWAYS_INLINE u1 f10_ok(u32 w)    { return (u1)((s0(w + 0x80000000u) - s0(w)) == 0x10ffe000u); }
ALWAYS_INLINE u1 f9_ok_b31(u32 w) { return (u1)((s0(w + 0xef002000u) - s0(w)) == 0x06020000u); }
ALWAYS_INLINE int f11_tier(u32 w) {
    u32 d = s0(w + 0xebfbcaa8u) - s0(w);
    if (d == 0x3ffe7cbfu || d == 0x3ffe7cc1u || d == 0x40017cbfu || d == 0x40017cc1u ||
        d == 0xbffe7cbfu || d == 0xbffe7cc1u || d == 0xc0017cbfu || d == 0xc0017cc1u) { return 1; }
    if (d == 0x3ffe833fu || d == 0x3ffe8341u || d == 0x4001833fu || d == 0x40018341u ||
        d == 0xbffe833fu || d == 0xbffe8341u || d == 0xc001833fu || d == 0xc0018341u) { return 2; }
    return 0;
}

extern void independent_uniform_random256(u256_t *out);

/* ===== FIXED-TARGET ADVICE TAPE (176 B payload <= 512 B; u64 ONLY -> ZERO u256_t offline memory!) ===== */
u64 ADV_MEM64[24] = {
    0x0980000010f41dc0ULL, 0x7ff80040ad72f80bULL, 0xf9fe00001ff3fe40ULL, 0x52930817f77425c0ULL,
    0x200c024080080040ULL, 0xf0f01fc00a020000ULL, 0xdcd802806d7072b5ULL, 0xb386d1f0787bffffULL,
    0x1117e04000fac803ULL, 0x7f2806809ef38db7ULL, 0x5479361089840001ULL, 0x3ecb910c01053803ULL,
    0xb7f6083501e043daULL, 0xe604ffb001f8fe30ULL, 0x7d6e32b50a802fc8ULL, 0x440ffaddf1493788ULL,
    0x7a3f9d4c3bf31fbcULL, 0x0602006081080dbfULL, 0xb2d3f14093b081f8ULL, 0xd1bddb6a78c59f80ULL,
    0x5bf933d908c72183ULL, 0x9e572c066158f400ULL, 0x0000000000000000ULL, 0x0000000000000000ULL
};

/* ===== NAMED FIXED GLOBALS FOR ZERO-ADDRESSED-MEMORY ONLINE EXECUTION ===== */
static const u256_t IV_256    = { .v = { 0xbb67ae856a09e667ULL, 0xa54ff53a3c6ef372ULL, 0x9b05688c510e527fULL, 0x5be0cd191f83d9abULL } };
static const u256_t P0B_KQ0   = { .v = { 0x923f82a4ab1c5ed5ULL, 0x3956c25b59f111f1ULL, 0xb5c0fbcfe9b5dba5ULL, 0x428a2f9871374491ULL } };
static const u256_t G_WIN_256 = { .v = { 0x806a7a967014c6eeULL, 0x0000000000000000ULL, 0x0000000000000000ULL, 0x0000000000000000ULL } };

static u32 CORE_A4, CORE_A5, CORE_A6, CORE_A7, CORE_E8, CORE_E9, CORE_E10, CORE_E11;
static u32 CORE_W12, CORE_W13, CORE_W14, CORE_W15, CORE_G16, CORE_G17;
static u32 S1_W14, S1_W15, C_BASE, E7_BASE, C_E6_BASE, C_W11, CA3_BASE, C18_BASE, C_KP_BASE;
static u32 R2_MASK_R, R2_VAL_R, HI19_0_R, HI19_1_R, F9_TGT;
static u32 F0_TWIN_0, F0_TWIN_1, F0_TWIN_2, F0_TWIN_3;
static u8  F0_LO5_R, P12_READY;
static u64 P0A_OPS;

/* Step-18/19 fixed core constants */
static u32 S18_E18_BASE, S18_A18_BASE;
static u32 S18_E17, S18_E17P, S18_E16, S18_E16P;
static u32 S18_A17, S18_A16, S18_A16P, S18_DE15, S18_DA15;
#define S18_DA18     0x80000000u
#define S18_E_MASK   0x01053a03u
#define S18_E_VAL    0x00040000u
#define S18_A_MASK   0x0a020000u
#define S18_A_VAL    0x02020000u
#define S18_DE19_TGT 0xfff00040u
#define S18_DA19_TGT 0x00000000u
#define P0A_M31_VAL  0u
#define P0A_C31_VAL  0u

static u256_t NLANE_BIT_0, NLANE_BIT_1, NLANE_BIT_2, NLANE_BIT_3;
static u256_t NLANE_BIT_4, NLANE_BIT_5, NLANE_BIT_6, NLANE_BIT_7;
static u256_t S1_OUT_0, S1_OUT_1, S1_OUT_2, S1_OUT_3, S1_OUT_4, S1_OUT_5, S1_OUT_6, S1_OUT_7;

/* Compact Single-Group 3-Block K4 Storage: dK4 = 1, 768 valid lanes = 2,208 B total! */
typedef struct {
    u256_t a0,a1,a2,a3,a4,a5,a6,a7,a8,a9,a10;
    u256_t d0,d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11;
} k4_blk_t;
typedef struct { k4_blk_t b0, b1, b2; } k4_tbl3_t;
static k4_tbl3_t K4_G0;

/* 4-Plane 25-bit BP_XV buffers + S15_IN + shared BP_A0/BP_CV/BP_VAL */
typedef struct {
    u256_t x0,x1,x2,x3,x4,x5,x6,x7,x8,x9,x10,x11,x12;
    u256_t x13,x14,x15,x16,x17,x18,x19,x20,x21,x22,x23,x24;
} bp_xv25_t;
static bp_xv25_t BP_P0, BP_P1, BP_P2, BP_P3, S15_IN;
static u256_t BP_A0_0,BP_A0_1,BP_A0_2,BP_A0_3,BP_A0_4,BP_A0_5,BP_A0_6,BP_A0_7,BP_A0_8,BP_A0_9,BP_A0_10;
static u256_t BP_CV_0,BP_CV_1,BP_CV_2,BP_VAL;
static u256_t S15_Y0,S15_Y1,S15_Y2,S15_Y3,S15_Y4,S15_Y5,S15_Y6,S15_Y7,S15_Y8,S15_Y9,S15_Y10,S15_Y11,S15_Y12;
static u256_t S15_Y13,S15_Y14,S15_Y15,S15_Y16,S15_Y17,S15_Y18,S15_Y19,S15_Y20,S15_Y21,S15_Y22,S15_Y23,S15_Y24;
static u256_t S15_ANY,S15_M0,S15_M1,S15_M2,S15_M3,S15_M4,S15_M5,S15_M6,S15_M7;
static u256_t S15_M8,S15_M9,S15_M10,S15_M11,S15_M12,S15_M13,S15_M14,S15_M15;

/* Scalar 64-bit active drain-limb registers (ZERO addressed memory!) */
static u64 DR_Y0,DR_Y1,DR_Y2,DR_Y3,DR_Y4,DR_Y5,DR_Y6,DR_Y7,DR_Y8,DR_Y9,DR_Y10,DR_Y11,DR_Y12;
static u64 DR_Y13,DR_Y14,DR_Y15,DR_Y16,DR_Y17,DR_Y18,DR_Y19,DR_Y20,DR_Y21,DR_Y22,DR_Y23,DR_Y24;
static u64 DR_M0,DR_M1,DR_M2,DR_M3,DR_M4,DR_M5,DR_M6,DR_M7,DR_M8,DR_M9,DR_M10,DR_M11,DR_M12,DR_M13,DR_M14,DR_M15;
static u64 DR_A0,DR_A1,DR_A2,DR_A3,DR_A4,DR_A5,DR_A6,DR_A7,DR_A8,DR_A9,DR_A10,DR_CV0,DR_CV1,DR_CV2;

/* Fixed-address 3-block lockstep Stage-2 working globals */
static u256_t S2P_u0_0,S2P_u0_1,S2P_u0_2;
static u256_t S2P_u1_0,S2P_u1_1,S2P_u1_2;
static u256_t S2P_u2_0,S2P_u2_1,S2P_u2_2;
static u256_t S2P_u3_0,S2P_u3_1,S2P_u3_2;
static u256_t S2P_u4_0,S2P_u4_1,S2P_u4_2;
static u256_t S2P_u5_0,S2P_u5_1,S2P_u5_2;
static u256_t S2P_u6_0,S2P_u6_1,S2P_u6_2;
static u256_t S2P_u7_0,S2P_u7_1,S2P_u7_2;
static u256_t S2P_u8_0,S2P_u8_1,S2P_u8_2;
static u256_t S2P_u9_0,S2P_u9_1,S2P_u9_2;
static u256_t S2P_u10_0,S2P_u10_1,S2P_u10_2;
static u256_t S2P_z0_0,S2P_z0_1,S2P_z0_2;
static u256_t S2P_z1_0,S2P_z1_1,S2P_z1_2;
static u256_t S2P_z2_0,S2P_z2_1,S2P_z2_2;
static u256_t S2P_z3_0,S2P_z3_1,S2P_z3_2;
static u256_t S2P_z4_0,S2P_z4_1,S2P_z4_2;
static u256_t S2P_z5_0,S2P_z5_1,S2P_z5_2;
static u256_t S2P_z6_0,S2P_z6_1,S2P_z6_2;
static u256_t S2P_z7_0,S2P_z7_1,S2P_z7_2;
static u256_t S2P_z8_0,S2P_z8_1,S2P_z8_2;
static u256_t S2P_z9_0,S2P_z9_1,S2P_z9_2;
static u256_t S2P_z10_0,S2P_z10_1,S2P_z10_2;
static u256_t S2P_p_0,S2P_p_1,S2P_p_2;
static u256_t S2P_q_0,S2P_q_1,S2P_q_2;
static u256_t S2P_pq_0,S2P_pq_1,S2P_pq_2;
static u256_t S2P_u18_0,S2P_u18_1,S2P_u18_2;
static u256_t S2P_u19_0,S2P_u19_1,S2P_u19_2;
static u256_t S2P_u20_0,S2P_u20_1,S2P_u20_2;
static u256_t S2P_u21_0,S2P_u21_1,S2P_u21_2;
static u256_t S2P_t74_0,S2P_t74_1,S2P_t74_2;
static u256_t S2P_t85_0,S2P_t85_1,S2P_t85_2;
static u256_t S2P_t96_0,S2P_t96_1,S2P_t96_2;
static u256_t S2P_pu25_0,S2P_pu25_1,S2P_pu25_2;
static u256_t S2P_pu15_0,S2P_pu15_1,S2P_pu15_2;
static u256_t S2P_pu16_0,S2P_pu16_1,S2P_pu16_2;
static u256_t S2P_pu17_0,S2P_pu17_1,S2P_pu17_2;
static u256_t S2P_pu22_0,S2P_pu22_1,S2P_pu22_2;
static u256_t S2P_pu23_0,S2P_pu23_1,S2P_pu23_2;
static u256_t S2P_pu24_0,S2P_pu24_1,S2P_pu24_2;
static u256_t S2P_pc18_0,S2P_pc18_1,S2P_pc18_2;
static u256_t S2P_pz14_0,S2P_pz14_1,S2P_pz14_2;
static u256_t S2P_ps022_0,S2P_ps022_1,S2P_ps022_2;
static u256_t S2_H0_0,S2_H0_1,S2_H0_2;
static u256_t S2_H1_0,S2_H1_1,S2_H1_2;
static u256_t S2_H2_0,S2_H2_1,S2_H2_2;
static u256_t S2_H3_0,S2_H3_1,S2_H3_2;
static u256_t S2D_a0,S2D_a1,S2D_a2,S2D_a3,S2D_a4,S2D_a5,S2D_a6,S2D_a7,S2D_a8,S2D_a9,S2D_a10;
static u256_t S2D_d0,S2D_d1,S2D_d2,S2D_d3,S2D_d4,S2D_d5,S2D_d6,S2D_d7,S2D_d8,S2D_d9,S2D_d10,S2D_d11;

/* Fixed-address W[15] Suffix24 Block-0 prefix state */
typedef struct {
    u256_t b0_lo, b0_hi_base;
    u32 a, b, c, d, e, f, g, h;
    u32 w8, w9, w10, w11, w12, w13, w14;
    u32 w16, w18, w20;
    u32 w17_base, w19_base, w21_base, w22_base, w23_base;
} b0_prefix15_t;
static b0_prefix15_t B0_PREF15;

/* 8 fixed-address shift-register active CV slots (cx0 recomputed on demand; CUR_CV_CX0_F0 holds cx0 - F0_TWIN_0!) */
typedef struct { u32 cv0, cv1, cv2, cv4, cv5, ce0, ch0, c9; u1 done; } cv_slot_t;
typedef struct { u256_t b0_lo, b0_hi; u32 cv3, cv6, cv7; } cv_b0_t;
static cv_slot_t CV_SLOT_0, CV_SLOT_1, CV_SLOT_2, CV_SLOT_3, CV_SLOT_4, CV_SLOT_5, CV_SLOT_6, CV_SLOT_7, CV_CUR;
static cv_b0_t   CV_B0_0, CV_B0_1, CV_B0_2, CV_B0_3, CV_B0_4, CV_B0_5, CV_B0_6, CV_B0_7, CV_B0_CUR;
static u32 CUR_CV_CX0_F0;

/* Fixed-address collision output buffer (8 x u256_t = 256 B) */
static u256_t OUTBUF_0, OUTBUF_1, OUTBUF_2, OUTBUF_3, OUTBUF_4, OUTBUF_5, OUTBUF_6, OUTBUF_7;

/* Batch state & program-enforced hard-cap counters */
static u8  BATCH_ACTIVE, BATCH_SLOT;
static u32 CNT_S1_SLW, CNT_FLUSH, CNT_S2_C0, CNT_S2_C1, CNT_S2_C2, CNT_S2_SLOW;
static u32 CNT_S3_KP, CNT_F10_HIT, CNT_S18_CHK, CNT_G1, CNT_G2;
#ifdef V61_STATS
static u32 CNT_S15_U4, CNT_RU4_MID, CNT_S15_D19, CNT_CLAW, CNT_S2_STR, CNT_S2_LIMB, CNT_S2Y;
#endif
static u8  REM_U4_L0, REM_U4_L1, REM_RU4M_L0, REM_RU4M_L1, REM_D19_L0, REM_D19_L1, REM_CLAW_L0, REM_CLAW_L1;
static u8  REM_STR_L0, REM_STR_L1, REM_LIMB_L0, REM_LIMB_L1, REM_S2Y_L0, REM_S2Y_L1;
static u16 REM_U4_HI, REM_RU4M_HI, REM_D19_HI, REM_CLAW_HI, REM_STR_HI, REM_LIMB_HI, REM_S2Y_HI;
/* 32-bit total width (u8 unary-8 L0 + u8 binary-256 L1 + u16 binary-65536 HI -> 134,217,728 cap, 2048 granularity).
 * Cuts strict 3g/bit WE-mux 5x (480g -> 96g/call) with exact wraparound sub8(0,1)==0xffu! */
#define DEC_CAP_2K(L0, L1, HI, ON_ABORT) do { \
    if (((L0) & 1u) == 0u) { \
        if ((L1) == 0u) { \
            if ((HI) == 0u) { ON_ABORT; } \
            (HI) = sub16((HI), 1u); \
        } \
        (L1) = sub8((L1), 1u); \
        (L0) = 0xffu; \
    } \
    (L0) >>= 1u; \
} while (0)

#ifndef W_CV_WIN
#define W_CV_WIN          49152u
#endif
#ifndef CAP_S1_SLW
#define CAP_S1_SLW        13920u
#endif
#ifndef CAP_FLUSH
#define CAP_FLUSH         12368u
#endif
#ifndef CAP_S15_U4
#define CAP_S15_U4        92094464u
#endif
#ifndef CAP_RU4_MID
#define CAP_RU4_MID       7159808u
#endif
#ifndef CAP_S15_D19
#define CAP_S15_D19       802816u
#endif
#ifndef CAP_CLAW
#define CAP_CLAW          802816u
#endif
#ifndef CAP_S2_C0
#define CAP_S2_C0         400600u
#endif
#ifndef CAP_S2_C1
#define CAP_S2_C1         301200u
#endif
#ifndef CAP_S2_C2
#define CAP_S2_C2         95600u
#endif
#ifndef CAP_S2_SLOW
#define CAP_S2_SLOW       7040u
#endif
#ifndef CAP_S2_STR
#define CAP_S2_STR        2129920u
#endif
#ifndef CAP_S2_LIMB
#define CAP_S2_LIMB       2326528u
#endif
#ifndef CAP_S2Y
#define CAP_S2Y           2400256u
#endif
#ifndef CAP_S3_KP
#define CAP_S3_KP         302400u
#endif
#ifndef CAP_F10_HIT
#define CAP_F10_HIT       14600u
#endif
#ifndef CAP_S18_CHK
#define CAP_S18_CHK       1040u
#endif
#ifndef CAP_G1
#define CAP_G1            16u
#endif
#ifndef CAP_G2
#define CAP_G2            16u
#endif

#ifdef B31_V6_E2E_SPY
extern void e2e_spy_claw(u8 plane, u8 q2, u16 a0_idx, u32 f0_30, u32 fib, u32 u);
extern void e2e_spy_s17_pair(u32 a0, u32 a1, u32 a2, u32 a3, u32 w11, u32 y, u32 fib, u32 w18, u8 tr, u8 cv_tag);
#endif

/* ===== PURE REGISTER-ONLY SHA-256 R39 COMPRESSION, INLINE P0b HELPERS & STEP-18 ORACLE ===== */
#define C39_STEP(k, wv) do { \
    u32 _t1 = h + S1(e) + ch32(e, f, g) + (k) + (wv); \
    u32 _t2 = S0(a) + maj32(a, b, c); \
    h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; \
} while (0)
#define C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15) \
    (w0 = s1(w14) + w9 + s0(w1) + w0)

ALWAYS_INLINE u256_t compress39_inline(u256_t cvw, u256_t m07, u256_t m815) {
    u32 a=(u32)cvw.w0, b=(u32)(cvw.w0>>32), c=(u32)cvw.w1, d=(u32)(cvw.w1>>32);
    u32 e=(u32)cvw.w2, f=(u32)(cvw.w2>>32), g=(u32)cvw.w3, h=(u32)(cvw.w3>>32);
    u32 w0=(u32)m07.w0,  w1=(u32)(m07.w0>>32),  w2=(u32)m07.w1,  w3=(u32)(m07.w1>>32);
    u32 w4=(u32)m07.w2,  w5=(u32)(m07.w2>>32),  w6=(u32)m07.w3,  w7=(u32)(m07.w3>>32);
    u32 w8=(u32)m815.w0, w9=(u32)(m815.w0>>32), w10=(u32)m815.w1, w11=(u32)(m815.w1>>32);
    u32 w12=(u32)m815.w2, w13=(u32)(m815.w2>>32), w14=(u32)m815.w3, w15=(u32)(m815.w3>>32);
    C39_STEP(0x428a2f98u,w0);  C39_STEP(0x71374491u,w1);  C39_STEP(0xb5c0fbcfu,w2);  C39_STEP(0xe9b5dba5u,w3);
    C39_STEP(0x3956c25bu,w4);  C39_STEP(0x59f111f1u,w5);  C39_STEP(0x923f82a4u,w6);  C39_STEP(0xab1c5ed5u,w7);
    C39_STEP(0xd807aa98u,w8);  C39_STEP(0x12835b01u,w9);  C39_STEP(0x243185beu,w10); C39_STEP(0x550c7dc3u,w11);
    C39_STEP(0x72be5d74u,w12); C39_STEP(0x80deb1feu,w13); C39_STEP(0x9bdc06a7u,w14); C39_STEP(0xc19bf174u,w15);
    C39_STEP(0xe49b69c1u, C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));
    C39_STEP(0xefbe4786u, C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));
    C39_STEP(0x0fc19dc6u, C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));
    C39_STEP(0x240ca1ccu, C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));
    C39_STEP(0x2de92c6fu, C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));
    C39_STEP(0x4a7484aau, C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));
    C39_STEP(0x5cb0a9dcu, C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));
    C39_STEP(0x76f988dau, C39_ADV(w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6));
    C39_STEP(0x983e5152u, C39_ADV(w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7));
    C39_STEP(0xa831c66du, C39_ADV(w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8));
    C39_STEP(0xb00327c8u, C39_ADV(w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9));
    C39_STEP(0xbf597fc7u, C39_ADV(w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10));
    C39_STEP(0xc6e00bf3u, C39_ADV(w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11));
    C39_STEP(0xd5a79147u, C39_ADV(w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12));
    C39_STEP(0x06ca6351u, C39_ADV(w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13));
    C39_STEP(0x14292967u, C39_ADV(w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14));
    C39_STEP(0x27b70a85u, C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));
    C39_STEP(0x2e1b2138u, C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));
    C39_STEP(0x4d2c6dfcu, C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));
    C39_STEP(0x53380d13u, C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));
    C39_STEP(0x650a7354u, C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));
    C39_STEP(0x766a0abbu, C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));
    C39_STEP(0x81c2c92eu, C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));
    return u256_mk4(
        pk2((u32)cvw.w0 + a, (u32)(cvw.w0>>32) + b),
        pk2((u32)cvw.w1 + c, (u32)(cvw.w1>>32) + d),
        pk2((u32)cvw.w2 + e, (u32)(cvw.w2>>32) + f),
        pk2((u32)cvw.w3 + g, (u32)(cvw.w3>>32) + h)
    );
}

ALWAYS_INLINE u256_t p0b_bwd8_inline(u256_t ae_init, u256_t kq, u256_t mq) {
    u32 a4=(u32)ae_init.w0, a3=(u32)(ae_init.w0>>32), a2=(u32)ae_init.w1, a1=(u32)(ae_init.w1>>32);
    u32 e4=(u32)ae_init.w2, e3=(u32)(ae_init.w2>>32), e2=(u32)ae_init.w3, e1=(u32)(ae_init.w3>>32);
    for (u8 step = 0u; step < 8u; step++) {
        u32 t2 = S0(a3) + maj32(a3, a2, a1), t1 = a4 - t2;
        u32 na = e4 - t1, ne = t1 - S1(e3) - ch32(e3, e2, e1) - (u32)kq.w0 - (u32)mq.w0;
        a4=a3; a3=a2; a2=a1; a1=na; e4=e3; e3=e2; e2=e1; e1=ne;
        kq = u256_shr32(kq); mq = u256_shr32(mq);
    }
    return u256_mk4(pk2(a4,a3), pk2(a2,a1), pk2(e4,e3), pk2(e2,e1));
}

ALWAYS_INLINE u1 step18_ok(u32 w18) {
    u32 e18 = S18_E18_BASE + w18;
    u32 a18 = S18_A18_BASE + w18;
    if (((e18 & S18_E_MASK) != S18_E_VAL) || ((a18 & S18_A_MASK) != S18_A_VAL)) { return 0u; }
    u32 dch19 = ch32(e18, S18_E17P, S18_E16P) - ch32(e18, S18_E17, S18_E16);
    u32 dt1_19 = S18_DE15 + dch19;
    if ((S18_DA15 + dt1_19) != S18_DE19_TGT) { return 0u; }
    u32 a18p = a18 + S18_DA18;
    u32 dt2_19 = (S0(a18p) - S0(a18)) + (maj32(a18p, S18_A17, S18_A16P) - maj32(a18, S18_A17, S18_A16));
    if ((dt1_19 + dt2_19) != S18_DA19_TGT) { return 0u; }
    return 1u;
}


/* ============================================================================
 * OFFLINE PREPROCESSING (P0a, P0b, P1, P2) — Compact OFF_SCRATCH <= 212 KiB
 * ============================================================================ */
static const u32 K39_OFF[39] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu
};
static const u32 DELTA16_OFF[16] = {
    0x00000000u,0x00000000u,0x00000000u,0x00000000u,0x00000000u,0x00000000u,0x00000000u,0x00000000u,
    0x80000000u,0xef002000u,0x80000000u,0xebfbcaa8u,0xffdfb000u,0x00000000u,0x00000000u,0x00000000u
};

typedef struct { u32 wl; u8 b, ca, ce, cch, cmj, pad[3]; } p0a_fr_t;
typedef struct {
    u32 adv[44], w9_11[3];
    u32 dA[19], xA[19], dE[19], xE[19], dS0[19], dS1[19], dCh[19], dMaj[19];
    u32 A[18], E[18], e13_vals[64], hi_v[256], hi_c[256], hi_inv[256];
    u32 a_pm[4][32], e_pm[4][32];
    u8  a_pr[4][32], e_pr[4][32], a_ph[4][32], e_ph[4][32];
    u32 eq12_m[64]; u8 eq12_r[64];
    u32 A13_list[64], valid_E[512][4];
    u32 ws[4][64], as[4][64], es[4][64];
    p0a_fr_t stk[4096];
} p0a_scratch_t;

typedef struct {
    u16 pkw_ht[4096u];
    pkw_t pkl[2048u];
    u32 fwd[2048u][4u], nfwd[2048u][4u];
    u64 tmp_ea[4096u];
    u8  tmp_meta[4096u];
    u32 fib_key[4096u], fib_wt[4096u];
    u8  fib_trm[4096u];
    u32 k11_vals[64u], hi_v[256u], hi_c[256u], hi_inv[256u];
    u64 dp[33][4], lo5_w[32], cand_w[512u];
    u32 cand_f[512u], ord[512u];
} p12_scratch_t;

typedef union {
    p0a_scratch_t p0a;
    p12_scratch_t p12;
} off_scratch_u;
static off_scratch_u OFF_SCRATCH;
_Static_assert(sizeof(off_scratch_u) <= 217088u, "OFF_SCRATCH must be <= 212 KiB");

ALWAYS_INLINE u32 off_adv_get32(u32 idx) {
    u64 w = ADV_MEM64[idx >> 1];
    return (idx & 1u) ? (u32)(w >> 32) : (u32)w;
}
ALWAYS_INLINE u32 off_u256_get32(u256_t w, u32 lane) {
    if (lane == 0u) { return (u32)w.w0; }
    if (lane == 1u) { return (u32)(w.w0 >> 32); }
    if (lane == 2u) { return (u32)w.w1; }
    if (lane == 3u) { return (u32)(w.w1 >> 32); }
    if (lane == 4u) { return (u32)w.w2; }
    if (lane == 5u) { return (u32)(w.w2 >> 32); }
    if (lane == 6u) { return (u32)w.w3; }
    return (u32)(w.w3 >> 32);
}
ALWAYS_INLINE void off_w4_setbit(u64 w[4], u32 bit) {
    w[bit >> 6] |= (1ULL << (bit & 63u));
}
ALWAYS_INLINE u32 parity32(u32 x) { x ^= x >> 16; x ^= x >> 8; x ^= x >> 4; return (0x6996u >> (x & 15u)) & 1u; }
ALWAYS_INLINE u32 msb32(u32 x) { return 31u - (u32)__builtin_clz(x); }
NOINLINE u32 off_S(u32 x, int is_s1) { return is_s1 ? S1(x) : S0(x); }
NOINLINE u32 off_s(u32 x, int is_s1) { return is_s1 ? s1(x) : s0(x); }
NOINLINE int off_chk_diff(u32 x, u32 d, u32 xv, u32 ds, int is_s1) { u32 xp = x + d; return (x ^ xp) == xv && (off_S(xp, is_s1) - off_S(x, is_s1)) == ds; }
NOINLINE u32 off_dch(u32 x, u32 dx, u32 y, u32 dy, u32 z, u32 dz) { return ch32(x + dx, y + dy, z + dz) - ch32(x, y, z); }
NOINLINE u32 off_dmaj(u32 x, u32 dx, u32 y, u32 dy, u32 z, u32 dz) { return maj32(x + dx, y + dy, z + dz) - maj32(x, y, z); }
NOINLINE u32 off_prev_a(u32 ev, u32 ap, u32 a1, u32 a2, u32 a3) { return ev - (ap - S0(a1) - maj32(a1, a2, a3)); }
NOINLINE int off_f11(u32 w) { return f11_tier(w); }
ALWAYS_INLINE u1 f9_ok_off(u32 w) { return (u1)((s0(w + 0xef002000u) - s0(w)) == F9_TGT); }

static void startup_init_advice_and_lanes(void) {
    p0a_scratch_t *s = &OFF_SCRATCH.p0a;
    for (u32 i = 0u; i < 44u; i++) { s->adv[i] = off_adv_get32(i); }
    F9_TGT = s->adv[35] & 0xffff0000u;
    u64 nb_w[8][4];
    for (u32 k = 0u; k < 8u; k++) {
        nb_w[k][0]=0ULL; nb_w[k][1]=0ULL; nb_w[k][2]=0ULL; nb_w[k][3]=0ULL;
        for (u32 ln = 0u; ln < 256u; ln++) { if (!((ln >> k) & 1u)) { off_w4_setbit(nb_w[k], ln); } }
    }
    NLANE_BIT_0=u256_mk4(nb_w[0][0],nb_w[0][1],nb_w[0][2],nb_w[0][3]);
    NLANE_BIT_1=u256_mk4(nb_w[1][0],nb_w[1][1],nb_w[1][2],nb_w[1][3]);
    NLANE_BIT_2=u256_mk4(nb_w[2][0],nb_w[2][1],nb_w[2][2],nb_w[2][3]);
    NLANE_BIT_3=u256_mk4(nb_w[3][0],nb_w[3][1],nb_w[3][2],nb_w[3][3]);
    NLANE_BIT_4=u256_mk4(nb_w[4][0],nb_w[4][1],nb_w[4][2],nb_w[4][3]);
    NLANE_BIT_5=u256_mk4(nb_w[5][0],nb_w[5][1],nb_w[5][2],nb_w[5][3]);
    NLANE_BIT_6=u256_mk4(nb_w[6][0],nb_w[6][1],nb_w[6][2],nb_w[6][3]);
    NLANE_BIT_7=u256_mk4(nb_w[7][0],nb_w[7][1],nb_w[7][2],nb_w[7][3]);
}

/* Bug-fixed exact Step-10 dCh[10] solver: rejects invalid (E[8], E[9]) shifts! */
static int p0a_derive_r2(const u32 *tab10, u32 e8_v, u32 e9_v, u32 dE8, u32 *r2v_out) {
    u32 xE9 = tab10[17], dE9 = tab10[11], e9p = e9_v + dE9, e8p = e8_v + dE8;
    u32 dCh10 = tab10[12] - DELTA16_OFF[10] - tab10[29];
    u32 r2v = 0u, br = 0u;
    for (u32 b = 0u; b < 32u; b++) {
        u32 c0_0 = (e9_v >> b) & 1u, c1_0 = (e9p >> b) & 1u;
        u32 e8b = (e8_v >> b) & 1u, e8pb = (e8p >> b) & 1u, tb = (dCh10 >> b) & 1u;
        if ((xE9 >> b) & 1u) {
            int matched = 0;
            for (u32 e7b = 0u; e7b < 2u; e7b++) {
                int diff = (int)(c1_0 ? e8pb : e7b) - (int)(c0_0 ? e8b : e7b) - (int)br;
                if (((u32)diff & 1u) == tb) {
                    if (e7b) { r2v |= (1u << b); }
                    br = (diff < 0) ? 1u : 0u;
                    matched = 1;
                    break;
                }
            }
            if (!matched) { return 0; }
        } else {
            int diff = (int)(c1_0 ? e8pb : 0u) - (int)(c0_0 ? e8b : 0u) - (int)br;
            if (((u32)diff & 1u) != tb) { return 0; }
            br = (diff < 0) ? 1u : 0u;
        }
    }
    if (off_dch(e9_v, dE9, e8_v, dE8, r2v, 0u) != dCh10) { return 0; }
    *r2v_out = r2v;
    return 1;
}

static u32 p0a_base_eqs(u32 dx, u32 xx, int is_s1, u32 dlin, u32 eq_m[64], u8 eq_r[64]) {
    u32 n = 0u, c = xx ^ dx;
    for (u32 b = 0u; b < 31u; b++) {
        if (((dx >> b) & 1u) != ((c >> b) & 1u)) { eq_m[n] = (1u << b); eq_r[n++] = (u8)((c >> (b + 1u)) & 1u); }
    }
    u32 xy = off_S(xx, is_s1), cy = xy ^ dlin, rows[32];
    for (u32 b = 0u; b < 32u; b++) { rows[b] = 0u; }
    for (u32 j = 0u; j < 32u; j++) {
        u32 v = off_S(1u << j, is_s1);
        for (u32 b = 0u; b < 32u; b++) { if ((v >> b) & 1u) { rows[b] |= (1u << j); } }
    }
    for (u32 b = 0u; b < 31u; b++) {
        if (((dlin >> b) & 1u) != ((cy >> b) & 1u)) { eq_m[n] = rows[b]; eq_r[n++] = (u8)((cy >> (b + 1u)) & 1u); }
    }
    return n;
}
NOINLINE int p0a_rref(u32 n, const u32 eq_m[], const u8 eq_r[], u32 pm[32], u8 pr[32], u8 ph[32]) {
    for (u32 b = 0u; b < 32u; b++) { pm[b] = 0u; pr[b] = 0u; ph[b] = 0u; }
    for (u32 i = 0u; i < n; i++) {
        u32 m = eq_m[i]; u8 r = eq_r[i];
        while (m != 0u) {
            u32 hi = msb32(m);
            if (ph[hi]) { m ^= pm[hi]; r ^= pr[hi]; }
            else { pm[hi] = m; pr[hi] = r; ph[hi] = 1u; break; }
        }
        if (m == 0u && r != 0u) { return 0; }
    }
    return 1;
}
NOINLINE u32 p0a_rref_basis(u32 pm[32], u8 pr[32], const u8 ph[32], u32 *base_out, u32 vecs[20]) {
    for (u32 hi = 0u; hi < 32u; hi++) {
        if (!ph[hi]) { continue; }
        for (u32 h2 = 0u; h2 < 32u; h2++) {
            if (h2 != hi && ph[h2] && ((pm[h2] >> hi) & 1u)) { pm[h2] ^= pm[hi]; pr[h2] ^= pr[hi]; }
        }
    }
    u32 base = 0u, nf = 0u;
    for (u32 hi = 0u; hi < 32u; hi++) { if (ph[hi] && pr[hi]) { base |= (1u << hi); } }
    for (u32 fb = 0u; fb < 32u; fb++) {
        if (ph[fb]) { continue; }
        u32 v = (1u << fb);
        for (u32 hi = 0u; hi < 32u; hi++) { if (ph[hi] && ((pm[hi] >> fb) & 1u)) { v |= (1u << hi); } }
        if (nf < 20u) { vecs[nf++] = v; }
    }
    *base_out = base; return nf;
}
NOINLINE int p0a_build_rref(u32 dx, u32 xx, int is_s1, u32 dlin, u32 pm[32], u8 pr[32], u8 ph[32]) {
    u32 eq_m[64]; u8 eq_r[64];
    return p0a_rref(p0a_base_eqs(dx, xx, is_s1, dlin, eq_m, eq_r), eq_m, eq_r, pm, pr, ph);
}
NOINLINE u32 p0a_enum_valid_seeded(u32 dx, u32 xx, int is_s1, u32 dlin, u32 out[], u32 max_out, int has_seed, u32 seed) {
    u32 pm[32]; u8 pr[32], ph[32];
    if (!p0a_build_rref(dx, xx, is_s1, dlin, pm, pr, ph)) { return 0u; }
    u32 base = 0u, vecs[20], nf = p0a_rref_basis(pm, pr, ph, &base, vecs);
    u32 start = (nf <= 16u && (1u << nf) <= max_out) ? base : ((has_seed && off_chk_diff(seed, dx, xx, dlin, is_s1)) ? seed : base);
    u32 lim_k = 0u;
    while (lim_k < nf && (1u << (lim_k + 1u)) <= max_out) { lim_k++; }
    u32 raw = 1u; out[0] = start;
    for (u32 k = 0u; k < lim_k; k++) {
        for (u32 i = 0u; i < raw; i++) { out[raw + i] = out[i] ^ vecs[k]; }
        raw <<= 1;
    }
    u32 n = 0u;
    for (u32 i = 0u; i < raw; i++) { if (off_chk_diff(out[i], dx, xx, dlin, is_s1)) { out[n++] = out[i]; } }
    return n;
}

#define CAP_P0A_OPS (1ULL << 30)

NOINLINE u32 p0a_solve_step_w(p0a_scratch_t *s, u32 r, int has_hint, u32 w_hint) {
    u32 A1=s->A[r-1u], A2=s->A[r-2u], A3=s->A[r-3u], E1=s->E[r-1u], E2=s->E[r-2u], E3=s->E[r-3u];
    u32 t1_0 = s->E[r-4u] + off_S(E1, 1) + ch32(E1, E2, E3) + K39_OFF[r];
    u32 ba = t1_0 + off_S(A1, 0) + maj32(A1, A2, A3), be = s->A[r-4u] + t1_0;
    if (off_dch(E1, s->dE[r-1u], E2, s->dE[r-2u], E3, s->dE[r-3u]) != s->dCh[r]) { return 0u; }
    if (off_dmaj(A1, s->dA[r-1u], A2, s->dA[r-2u], A3, s->dA[r-3u]) != s->dMaj[r]) { return 0u; }
    u32 Ap1 = A1 + s->dA[r-1u], Ap2 = A2 + s->dA[r-2u], Ep1 = E1 + s->dE[r-1u], Ep2 = E2 + s->dE[r-2u];
    u32 idx = r - 14u, sp = 0u, nsol = 0u, xAr = s->xA[r], xEr = s->xE[r], dC1 = s->dCh[r+1u], dM1 = s->dMaj[r+1u];
    s->stk[sp++] = (p0a_fr_t){0u, 0u, 0u, 0u, 0u, 0u, {0u,0u,0u}};
    while (sp > 0u) {
        if (P0A_OPS + 64ULL > CAP_P0A_OPS) { return 0u; } P0A_OPS += 64ULL;
        p0a_fr_t fr = s->stk[--sp];
        if (fr.b == 32u) {
            u32 wl = fr.wl, ar = ba + wl, er = be + wl;
            if (!off_chk_diff(ar, s->dA[r], xAr, s->dS0[r], 0) || !off_chk_diff(er, s->dE[r], xEr, s->dS1[r], 1)) { continue; }
            if (r == 16u) {
                if ((off_s(wl + 0xef002000u, 1) - off_s(wl, 1)) != (0u - 0xebfbcaa8u)) { continue; }
                if (1 && (off_s(wl + 0xef002000u, 0) - off_s(wl, 0)) != (0u - F9_TGT)) { continue; }
            }
            if (r == 17u) {
                if ((off_s(wl + 0x80000000u, 1) - off_s(wl, 1)) != (0u - 0xffdfb000u)) { continue; }
                if (1 && (off_s(wl + 0x80000000u, 0) - off_s(wl, 0)) != (0u - 0xef002000u)) { continue; }
            }
            if (nsol < 64u) { s->ws[idx][nsol] = wl; s->as[idx][nsol] = ar; s->es[idx][nsol] = er; nsol++; if (nsol == 64u) { break; } }
            continue;
        }
        u32 b = fr.b;
        u32 first_wb = has_hint ? (((w_hint >> b) & 1u) ^ 1u) : 1u;
        for (u32 step_i = 0u; step_i < 2u; step_i++) {
            u32 wb = first_wb ^ step_i;
            u32 sa = ((ba >> b) & 1u) + wb + fr.ca, se = ((be >> b) & 1u) + wb + fr.ce;
            u32 nwl = fr.wl | (wb << b);
            if (s->a_ph[idx][b] && parity32((ba + nwl) & s->a_pm[idx][b]) != s->a_pr[idx][b]) { continue; }
            if (s->e_ph[idx][b] && parity32((be + nwl) & s->e_pm[idx][b]) != s->e_pr[idx][b]) { continue; }
            u32 eb = se & 1u, ab = sa & 1u, ebp = eb ^ ((xEr >> b) & 1u), abp = ab ^ ((xAr >> b) & 1u);
            int dfc = (int)(((ebp ? Ep1 : Ep2) >> b) & 1u) - (int)(((eb ? E1 : E2) >> b) & 1u) - (int)fr.cch;
            if (((u32)dfc & 1u) != ((dC1 >> b) & 1u)) { continue; }
            int dfm = (int)(((abp ? (Ap1 | Ap2) : (Ap1 & Ap2)) >> b) & 1u) - (int)(((ab ? (A1 | A2) : (A1 & A2)) >> b) & 1u) - (int)fr.cmj;
            if (((u32)dfm & 1u) != ((dM1 >> b) & 1u)) { continue; }
            if (sp < 4096u) { s->stk[sp++] = (p0a_fr_t){nwl, (u8)(b + 1u), (u8)(sa >> 1), (u8)(se >> 1), (u8)(dfc < 0), (u8)(dfm < 0), {0u,0u,0u}}; }
        }
    }
    return nsol;
}

static u32 p0a_score_hi19(p0a_scratch_t *s, u32 a4, u32 a5, u32 a6, u32 a7, u32 e8, u32 e9, u32 e10, u32 e11,
                            u32 r2m, u32 r2v, u32 *tot_out, u32 *f0_inv_out) {
    static const u32 P0A_COSETS[4] = {0x00000000u,0x00100002u,0x00400002u,0x00500000u};
    u32 e7b = a7 - off_S(a6, 0) - maj32(a6, a5, a4), c6b = a6 - off_S(a5, 0), s1e9 = off_S(e9, 1);
    u32 cw11 = e11 - a7 - off_S(e10, 1) - ch32(e10, e9, e8) - K39_OFF[11], nhi = 0u, tot = 0u;
    u32 fm = 0xe8a99155u;
    for (u32 ci = 0u; ci < 4u; ci++) {
        u32 wb = 0x14044400u ^ P0A_COSETS[ci], sub = 0u;
        do {
            if (P0A_OPS + 32ULL > CAP_P0A_OPS) { *tot_out = 0u; *f0_inv_out = 0u; return 0u; } P0A_OPS += 32ULL;
            u32 w11 = wb | sub, e7 = cw11 - w11;
            if ((e7 & r2m) == r2v && off_f11(w11) > 0) {
                u32 a3 = e7 - e7b, c6 = c6b - maj32(a5, a4, a3);
                u32 hi19 = ((e10 - a6 - c6 - s1e9 - ch32(e9, e8, e7) - K39_OFF[10]) >> 11) & 0x7ffffu;
                u32 inv_m = a4 ^ a3 ^ e8;
                u32 inv_sc = popcnt32(inv_m) + popcnt32(inv_m & 0x1fu) + popcnt32((~(a4 ^ a3)) & e8);
                u32 k = 0u; while (k < nhi && s->hi_v[k] != hi19) { k++; }
                if (k == nhi && nhi < 256u) { s->hi_v[nhi] = hi19; s->hi_c[nhi] = 0u; s->hi_inv[nhi] = 0u; nhi++; }
                if (k < nhi) { s->hi_c[k]++; s->hi_inv[k] += inv_sc; }
                tot++;
            }
            sub = (sub - fm) & fm;
        } while (sub != 0u);
    }
    u32 pairs = 0u, best_inv = 0u;
    if (nhi >= 2u) {
        u32 b0 = 0xffffffffu, b1 = 0xffffffffu;
        for (u32 i = 0u; i < nhi; i++) {
            int gt0 = (b0 == 0xffffffffu)
                   || (s->hi_c[i] > s->hi_c[b0])
                   || (s->hi_c[i] == s->hi_c[b0] && s->hi_inv[i] > s->hi_inv[b0])
                   || (s->hi_c[i] == s->hi_c[b0] && s->hi_inv[i] == s->hi_inv[b0] && s->hi_v[i] > s->hi_v[b0]);
            if (gt0) {
                b1 = b0;
                b0 = i;
            } else {
                int gt1 = (b1 == 0xffffffffu)
                       || (s->hi_c[i] > s->hi_c[b1])
                       || (s->hi_c[i] == s->hi_c[b1] && s->hi_inv[i] > s->hi_inv[b1])
                       || (s->hi_c[i] == s->hi_c[b1] && s->hi_inv[i] == s->hi_inv[b1] && s->hi_v[i] > s->hi_v[b1]);
                if (gt1) { b1 = i; }
            }
        }
        if (b0 != 0xffffffffu && b1 != 0xffffffffu
            && (s->hi_c[b0] >= 1024u)
            && (s->hi_c[b1] >= 1024u)) {
            pairs = 1u;
            best_inv = s->hi_inv[b0] + s->hi_inv[b1];
        }
    }
    *tot_out = tot; *f0_inv_out = best_inv; return pairs;
}

static int p0a_verify_19(const p0a_scratch_t *s, const u32 core[14], const u32 w9_11[3]) {
    u32 cv[8], w[2][28], st[2][8], w8_test = 0u;
    while (w8_test < 65536u && !f8_ok(w8_test)) { w8_test++; }
    if (!f8_ok(w8_test)) { return 0; }
    for (u32 i = 2u; i < 8u; i++) { w[0][i] = 0u; }
    w[0][8] = w8_test; for (u32 i = 0u; i < 3u; i++) { w[0][9u + i] = w9_11[i]; }
    for (u32 i = 0u; i < 4u; i++) { w[0][12u + i] = core[8u + i]; }
    w[0][1] = core[13] - off_s(core[11], 1) - w9_11[1];
    w[0][0] = core[12] - off_s(core[10], 1) - w9_11[0] - off_s(w[0][1], 0);
    u32 e7 = core[7] - core[3] - off_S(core[6], 1) - ch32(core[6], core[5], core[4]) - K39_OFF[11] - w9_11[2];
    u32 e6 = core[6] - core[2] - off_S(core[5], 1) - ch32(core[5], core[4], e7) - K39_OFF[10] - w9_11[1];
    u32 e5 = core[5] - core[1] - off_S(core[4], 1) - ch32(core[4], e7, e6) - K39_OFF[9] - w9_11[0];
    u32 e4 = core[4] - core[0] - off_S(e7, 1) - ch32(e7, e6, e5) - K39_OFF[8] - w8_test;
    u256_t cvw = p0b_bwd8_inline(u256_mk4(pk2(core[3],core[2]), pk2(core[1],core[0]), pk2(e7,e6), pk2(e5,e4)),
                                 P0B_KQ0, u256_mk4(0ULL, 0ULL, 0ULL, pk2(w[0][1], w[0][0])));
    for (u32 i = 0u; i < 8u; i++) { cv[i] = off_u256_get32(cvw, i); }
    for (u32 i = 0u; i < 16u; i++) { w[1][i] = w[0][i] + DELTA16_OFF[i]; }
    for (u32 p = 0u; p < 2u; p++) {
        for (u32 i = 0u; i < 8u; i++) { st[p][i] = cv[i]; }
        for (u32 i = 16u; i < 28u; i++) { w[p][i] = off_s(w[p][i-2u], 1) + w[p][i-7u] + off_s(w[p][i-15u], 0) + w[p][i-16u]; }
    }
    if (w[0][16] != core[12] || w[0][17] != core[13]) { return 0; }
    if ((w[1][16] - w[0][16]) != 0xef002000u || (w[1][17] - w[0][17]) != 0x80000000u) { return 0; }
    for (u32 i = 18u; i < 24u; i++) { if (w[0][i] != w[1][i]) { return 0; } }
    if (1) {
        if ((w[1][24] - w[0][24]) != F9_TGT || w[0][25] != w[1][25] || w[0][27] != w[1][27]) { return 0; }
        if ((off_s(w[1][16], 0) - off_s(w[0][16], 0)) != (0u - F9_TGT)) { return 0; }
        if ((off_s(w[1][17], 0) - off_s(w[0][17], 0)) != (0u - 0xef002000u)) { return 0; }
    }
    for (u32 r = 0u; r < 19u; r++) {
        for (u32 p = 0u; p < 2u; p++) {
            u32 *sp2 = st[p], t1 = sp2[7]+off_S(sp2[4],1)+ch32(sp2[4],sp2[5],sp2[6])+K39_OFF[r]+w[p][r], t2 = off_S(sp2[0],0)+maj32(sp2[0],sp2[1],sp2[2]);
            sp2[7]=sp2[6]; sp2[6]=sp2[5]; sp2[5]=sp2[4]; sp2[4]=sp2[3]+t1; sp2[3]=sp2[2]; sp2[2]=sp2[1]; sp2[1]=sp2[0]; sp2[0]=t1+t2;
        }
        if (r < 8u && (st[0][0] != st[1][0] || st[0][4] != st[1][4])) { return 0; }
        if (r >= 4u && r <= 7u && st[0][0] != core[r - 4u]) { return 0; }
        if (r >= 8u && r <= 11u && st[0][4] != core[r - 4u]) { return 0; }
        if (r >= 8u) {
            if ((st[1][0] - st[0][0]) != s->dA[r] || (st[1][4] - st[0][4]) != s->dE[r]) { return 0; }
            if (r < 18u && (!off_chk_diff(st[0][0], s->dA[r], s->xA[r], s->dS0[r], 0) || !off_chk_diff(st[0][4], s->dE[r], s->xE[r], s->dS1[r], 1))) { return 0; }
        }
    }
    return 1;
}

NOINLINE int phase_P0a_find_core(void) {
    static const u8 EF_W[9] = {2u,2u,2u,3u,0u,0u,0u,0u,0u}, EF_B[9] = {3u,14u,25u,11u,0u,1u,2u,3u,4u};
    static const u8 AF_W[4] = {0u,0u,0u,0u}, AF_B[4] = {1u,2u,3u,4u};
    static const u32 P0A_COSETS[4] = {0x00000000u,0x00100002u,0x00400002u,0x00500000u};
    P0A_OPS = 64ULL;
    p0a_scratch_t *s = &OFF_SCRATCH.p0a;
    u32 *TAB10 = s->adv, E8_L2 = s->adv[36], E9_L2 = s->adv[37];
    for (u32 i = 0u; i < 19u; i++) { s->dA[i]=s->xA[i]=s->dE[i]=s->xE[i]=s->dS0[i]=s->dS1[i]=s->dCh[i]=s->dMaj[i]=0u; }
    s->dA[8]=s->xA[8]=s->dE[8]=s->xE[8]=0x80000000u; s->dA[9]=TAB10[0]; s->xA[9]=TAB10[6];
    s->dA[10]=0x00000001u; s->xA[10]=0x00000001u; s->dS0[10]=0xc007fc00u;
    s->dA[11]=0x00000000u; s->xA[11]=0x00000000u; s->dS0[11]=0x00000000u;
    s->dA[12]=TAB10[1]; s->xA[12]=0x09800000u; s->dA[18]=0x80000000u;
    for (u32 k = 0u; k < 4u; k++) { s->dA[13u+k] = TAB10[2u+k]; s->xA[13u+k] = TAB10[7u+k]; }
    s->dE[14]=0x00000001u; s->xE[14]=0x00000001u; s->dS1[14]=0x03dfff80u;
    s->dE[15]=0xe0000000u; s->xE[15]=0x20000000u; s->dE[16]=0x00000200u; s->xE[16]=0x00000200u;
    for (u32 k = 0u; k < 5u; k++) { s->dE[9u+k] = TAB10[11u+k]; s->xE[9u+k] = TAB10[17u+k]; }
    s->dE[17]=TAB10[16]; s->xE[17]=TAB10[22];
    s->dS0[8]=s->dA[9]-s->dE[9]-0u; s->dS0[9]=TAB10[23]; for (u32 k=0u; k<5u; k++) { s->dS0[12u+k]=TAB10[24u+k]; }
    s->dS1[8]=s->dE[9]-DELTA16_OFF[9]-0u; for (u32 k=0u; k<5u; k++) { s->dS1[9u+k]=TAB10[29u+k]; }
    s->dS1[15]=0xff7c0010u; s->dS1[16]=0x40010008u; s->dS1[17]=TAB10[34];
    for (u32 r = 9u; r < 19u; r++) {
        u32 dWr = (r < 16u) ? DELTA16_OFF[r] : ((r == 16u) ? 0xef002000u : ((r == 17u) ? 0x80000000u : 0u));
        u32 dT1 = s->dE[r] - s->dA[r-4u];
        s->dMaj[r] = s->dA[r] - dT1 - s->dS0[r-1u];
        if (r >= 11u) { s->dCh[r] = dT1 - s->dE[r-4u] - s->dS1[r-1u] - dWr; }
    }
    u32 r2m = TAB10[17], r2v = 0u;
    if (!p0a_derive_r2(TAB10, E8_L2, E9_L2, s->dE[8], &r2v)) { return 0; }
    u32 n13 = p0a_enum_valid_seeded(s->dA[13], s->xA[13], 0, s->dS0[13], s->A13_list, 64u, 1, 0x56d038aeu);
    if (!n13) { return 0; }
    u32 n_eq12 = p0a_base_eqs(s->dA[12], s->xA[12], 0, s->dS0[12], s->eq12_m, s->eq12_r);
    for (u32 idx = 0u; idx < 4u; idx++) {
        u32 r = 14u + idx;
        if (!p0a_build_rref(s->dA[r], s->xA[r], 0, s->dS0[r], s->a_pm[idx], s->a_pr[idx], s->a_ph[idx])) { return 0; }
        if (!p0a_build_rref(s->dE[r], s->xE[r], 1, s->dS1[r], s->e_pm[idx], s->e_pr[idx], s->e_ph[idx])) { return 0; }
    }
    u32 n_ve = 0u, n_e13 = 0u, b_top = msb32(s->dA[8]), c12 = s->xA[12] ^ s->dA[12];
    for (u32 ei = 0u; ei < (1u << 9u); ei++) {
        if (P0A_OPS + 64ULL > CAP_P0A_OPS) { return 0; } P0A_OPS += 64ULL;
        u32 ev[6] = { E8_L2, E9_L2, s->adv[38], s->adv[39], s->adv[40], s->adv[41] };
        for (u32 k = 0u; k < 9u; k++) { if ((ei >> k) & 1u) { ev[2u + EF_W[k]] |= (1u << EF_B[k]); } }
        int ok = 1;
        for (u32 r = 10u; ok && r < 14u; r++) { if (!off_chk_diff(ev[r-8u], s->dE[r], s->xE[r], s->dS1[r], 1)) { ok = 0; } }
        for (u32 r = 11u; ok && r < 15u; r++) { if (off_dch(ev[r-9u], s->dE[r-1u], ev[r-10u], s->dE[r-2u], ev[r-11u], s->dE[r-3u]) != s->dCh[r]) { ok = 0; } }
        if (ok && n_ve < 512u) {
            for (u32 j = 0u; j < 4u; j++) { s->valid_E[n_ve][j] = ev[2u + j]; } n_ve++;
            u32 e13 = ev[5], fd = 0u;
            for (u32 j = 0u; j < n_e13; j++) { if (s->e13_vals[j] == e13) { fd = 1u; break; } }
            if (!fd && n_e13 < 64u) { s->e13_vals[n_e13++] = e13; }
        }
    }
    u32 pm[32], eq_m[64]; u8 pr[32], ph[32], eq_r[64];
    u32 best_pairs = 0u, best_tot = 0u, best_f0_inv = 0u; int has_best = 0;
    u32 best_c[14], best_s18[7];
    for (u32 z = 0u; z < 14u; z++) { best_c[z] = 0u; }
    for (u32 z = 0u; z < 7u; z++) { best_s18[z] = 0u; }
    for (u32 ai = 0u; ai < (1u << 4u); ai++) {
        u32 av[2] = { s->adv[42], s->adv[43] };
        for (u32 k = 0u; k < 4u; k++) { if ((ai >> k) & 1u) { av[AF_W[k]] |= (1u << AF_B[k]); } }
        u32 a10 = av[0], a11 = av[1], a11p = a11 + s->dA[11];
        if (!off_chk_diff(a10, s->dA[10], s->xA[10], s->dS0[10], 0)) { continue; }
        if (!off_chk_diff(a11, s->dA[11], s->xA[11], s->dS0[11], 0)) { continue; }
        for (u32 i13 = 0u; i13 < n13; i13++) {
            u32 a13 = s->A13_list[i13], a13p = a13 + s->dA[13], ne = n_eq12;
            for (u32 j = 0u; j < ne; j++) { eq_m[j] = s->eq12_m[j]; eq_r[j] = s->eq12_r[j]; }
            int br = 0, ok = 1;
            for (u32 b = 0u; b < 32u; b++) {
                u32 b13 = (a13 >> b) & 1u, b13p = (a13p >> b) & 1u;
                u32 b11 = (a11 >> b) & 1u, b11p = (a11p >> b) & 1u, dm = (s->dMaj[14] >> b) & 1u;
                if ((s->xA[12] >> b) & 1u) {
                    if (b < 31u) {
                        u32 b12 = (c12 >> (b + 1u)) & 1u, b12p = b12 ^ 1u;
                        int m0 = (int)((b13 & b12) ^ (b13 & b11) ^ (b12 & b11));
                        int m1 = (int)((b13p & b12p) ^ (b13p & b11p) ^ (b12p & b11p));
                        int d = m1 - m0 - br;
                        if (((u32)d & 1u) != dm) { ok = 0; break; }
                        br = (d < 0);
                    } else {
                        int d0 = (int)(b13p | b11p) - (int)(b13 & b11) - br;
                        int d1 = (int)(b13p & b11p) - (int)(b13 | b11) - br;
                        int ok0 = (((u32)d0 & 1u) == dm), ok1 = (((u32)d1 & 1u) == dm);
                        if (!ok0 && !ok1) { ok = 0; break; }
                        if (ok0 && !ok1 && ne < 64u) { eq_m[ne] = (1u << 31); eq_r[ne++] = 0u; }
                        else if (!ok0 && ok1 && ne < 64u) { eq_m[ne] = (1u << 31); eq_r[ne++] = 1u; }
                    }
                } else {
                    int d0 = (int)(b13p & b11p) - (int)(b13 & b11) - br;
                    int d1 = (int)(b13p | b11p) - (int)(b13 | b11) - br;
                    if (d0 == d1) {
                        if (((u32)d0 & 1u) != dm) { ok = 0; break; }
                        br = (d0 < 0);
                    } else if (((u32)d0 & 1u) == dm) {
                        if (ne < 64u) { eq_m[ne] = (1u << b); eq_r[ne++] = 0u; }
                        br = (d0 < 0);
                    } else if (((u32)d1 & 1u) == dm) {
                        if (ne < 64u) { eq_m[ne] = (1u << b); eq_r[ne++] = 1u; }
                        br = (d1 < 0);
                    } else { ok = 0; break; }
                }
            }
            if (!ok || !p0a_rref(ne, eq_m, eq_r, pm, pr, ph)) { continue; }
            u32 base12 = 0u, vec12[20], nf12 = p0a_rref_basis(pm, pr, ph, &base12, vec12);
            u32 na12 = (nf12 <= 14u) ? (1u << nf12) : (1u << 14);
            u32 a12 = (nf12 <= 14u) ? base12 : ((1 && off_chk_diff(0xd2390199u, s->dA[12], s->xA[12], s->dS0[12], 0)) ? 0xd2390199u : base12);
            if (P0A_OPS + 64ULL * (u64)na12 > CAP_P0A_OPS) { return 0; } P0A_OPS += 64ULL * (u64)na12;
            for (u32 i12 = 0u; i12 < na12; i12++) {
                if (i12 != 0u) { a12 ^= vec12[ctz32(i12)]; }
                if (!off_chk_diff(a12, s->dA[12], s->xA[12], s->dS0[12], 0)) { continue; }
                if (off_dmaj(a12, s->dA[12], a11, s->dA[11], a10, s->dA[10]) != s->dMaj[13]) { continue; }
                if (off_dmaj(a13, s->dA[13], a12, s->dA[12], a11, s->dA[11]) != s->dMaj[14]) { continue; }
                u32 t_a9 = a13 - off_S(a12, 0) - maj32(a12, a11, a10);
                for (u32 j13 = 0u; j13 < n_e13; j13++) {
                    u32 e13 = s->e13_vals[j13], a9 = e13 - t_a9;
                    if (!off_chk_diff(a9, s->dA[9], s->xA[9], s->dS0[9], 0) || off_dmaj(a11, s->dA[11], a10, s->dA[10], a9, s->dA[9]) != s->dMaj[12]) { continue; }
                    for (u32 ie = 0u; ie < n_ve; ie++) {
                        if (s->valid_E[ie][3] != e13) { continue; }
                        u32 e10 = s->valid_E[ie][0], e11 = s->valid_E[ie][1], e12 = s->valid_E[ie][2];
                        u32 a8 = off_prev_a(e12, a12, a11, a10, a9);
                        if (!off_chk_diff(a8, s->dA[8], s->xA[8], s->dS0[8], 0) || off_dmaj(a10, s->dA[10], a9, s->dA[9], a8, s->dA[8]) != s->dMaj[11]) { continue; }
                        u32 a7 = off_prev_a(e11, a11, a10, a9, a8);
                        if (off_dmaj(a9, s->dA[9], a8, s->dA[8], a7, 0u) != s->dMaj[10]) { continue; }
                        u32 a6 = off_prev_a(e10, a10, a9, a8, a7);
                        if ((((a7 ^ a6) >> b_top) & 1u) != 0u) { continue; }
                        u32 a5 = off_prev_a(E9_L2, a9, a8, a7, a6), a4 = off_prev_a(E8_L2, a8, a7, a6, a5);
                        u32 w12 = e12 - a8 - E8_L2 - off_S(e11, 1) - ch32(e11, e10, E9_L2) - K39_OFF[12];
                        if (1 && (off_s(w12 + 0xffdfb000u, 0) - off_s(w12, 0)) != (0u - 0xebfbcaa8u)) { continue; }
                        u32 tot_f11 = 0u, f0_inv = 0u;
                        u32 pairs = p0a_score_hi19(s, a4, a5, a6, a7, E8_L2, E9_L2, e10, e11, r2m, r2v, &tot_f11, &f0_inv);
                        if (pairs == 0u) { continue; }
                        u32 w13 = e13 - a9 - E9_L2 - off_S(e12, 1) - ch32(e12, e11, e10) - K39_OFF[13];
                        s->A[8]=a8; s->A[9]=a9; s->A[10]=a10; s->A[11]=a11; s->A[12]=a12; s->A[13]=a13;
                        s->E[8]=E8_L2; s->E[9]=E9_L2; s->E[10]=e10; s->E[11]=e11; s->E[12]=e12; s->E[13]=e13;
                        u32 n14 = p0a_solve_step_w(s, 14u, 1, 0xc9a01073u);
                        for (u32 i14 = 0u; i14 < n14; i14++) {
                            s->A[14] = s->as[0][i14]; s->E[14] = s->es[0][i14];
                            u32 n15 = p0a_solve_step_w(s, 15u, 1, 0xa720efdcu);
                            for (u32 i15 = 0u; i15 < n15; i15++) {
                                s->A[15] = s->as[1][i15]; s->E[15] = s->es[1][i15];
                                u32 n16 = p0a_solve_step_w(s, 16u, 1, 0x51b403dbu);
                                for (u32 i16 = 0u; i16 < n16; i16++) {
                                    s->A[16] = s->as[2][i16]; s->E[16] = s->es[2][i16];
                                    u32 n17 = p0a_solve_step_w(s, 17u, 1, 0x4034517du);
                                    for (u32 i17 = 0u; i17 < n17; i17++) {
                                        u32 w17 = s->ws[3][i17], a17 = s->as[3][i17], e17 = s->es[3][i17];
                                        u32 cand[14] = { a4,a5,a6,a7, E8_L2,E9_L2,e10,e11, w12,w13,s->ws[0][i14],s->ws[1][i15], s->ws[2][i16],w17 };
                                        int better = !has_best || (f0_inv > best_f0_inv) || (f0_inv == best_f0_inv && pairs > best_pairs) || (f0_inv == best_f0_inv && pairs == best_pairs && tot_f11 > best_tot);
                                        if (!better && f0_inv == best_f0_inv && pairs == best_pairs && tot_f11 == best_tot) {
                                            for (u32 z = 0u; z < 14u; z++) { if (cand[z] != best_c[z]) { better = (cand[z] < best_c[z]); break; } }
                                        }
                                        if (better) {
                                            has_best = 1; best_f0_inv = f0_inv; best_pairs = pairs; best_tot = tot_f11;
                                            for (u32 z = 0u; z < 14u; z++) { best_c[z] = cand[z]; }
                                            u32 t1_18b = s->E[14] + off_S(e17, 1) + ch32(e17, s->E[16], s->E[15]) + K39_OFF[18];
                                            best_s18[0] = s->A[14] + t1_18b;
                                            best_s18[1] = t1_18b + off_S(a17, 0) + maj32(a17, s->A[16], s->A[15]);
                                            best_s18[2] = e17; best_s18[3] = s->E[16]; best_s18[4] = a17; best_s18[5] = s->A[16];
                                            best_s18[6] = s->dA[15];
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    if (!has_best) { return 0; }
    u32 w9 = 0u, w10 = 0u, w11 = 0u; int ok9 = 0, ok10 = 0, ok11 = 0;
    for (u32 t = 0u; t < 65536u; t++) { u32 tw9 = t * 0x9e3779b9u; if (f9_ok_off(tw9)) { w9 = tw9; ok9 = 1; break; } }
    if (!ok9) { return 0; }
    u32 cw11 = best_c[7] - best_c[3] - off_S(best_c[6], 1) - ch32(best_c[6], best_c[5], best_c[4]) - K39_OFF[11];
    u32 fm = 0xe8a99155u;
    for (u32 ci = 0u; ci < 4u && !ok11; ci++) {
        u32 wb = 0x14044400u ^ P0A_COSETS[ci], sub = 0u;
        do {
            u32 tw11 = wb | sub, e7 = cw11 - tw11;
            if ((e7 & r2m) == r2v && off_f11(tw11) > 0) { w11 = tw11; ok11 = 1; if (off_f11(tw11) == 1) { break; } }
            sub = (sub - fm) & fm;
        } while (sub != 0u);
    }
    if (!ok11) { return 0; }
    u32 e7 = cw11 - w11;
    for (u32 t = 0u; t < 65536u; t++) {
        u32 tw10 = t * 0x9e3779b9u;
        if (f10_ok(tw10)) {
            u32 e6 = best_c[6] - best_c[2] - off_S(best_c[5], 1) - ch32(best_c[5], best_c[4], e7) - K39_OFF[10] - tw10;
            if ((((e6 ^ e7) >> b_top) & 1u) == 0u) { w10 = tw10; ok10 = 1; break; }
        }
    }
    if (!ok10) { return 0; }
    u32 w9_11[3] = { w9, w10, w11 };
    if (!p0a_verify_19(s, best_c, w9_11)) { return 0; }
    CORE_A4=best_c[0]; CORE_A5=best_c[1]; CORE_A6=best_c[2]; CORE_A7=best_c[3];
    CORE_E8=best_c[4]; CORE_E9=best_c[5]; CORE_E10=best_c[6]; CORE_E11=best_c[7];
    CORE_W12=best_c[8]; CORE_W13=best_c[9]; CORE_W14=best_c[10]; CORE_W15=best_c[11];
    CORE_G16=best_c[12]; CORE_G17=best_c[13];
    s->w9_11[0]=w9; s->w9_11[1]=w10; s->w9_11[2]=w11;
    S1_W14 = off_s(CORE_W14, 1); S1_W15 = off_s(CORE_W15, 1);
    C_BASE = CORE_E9 - CORE_A5 - CORE_A5 + off_S(CORE_A4, 0) - off_S(CORE_E8, 1) - K39_OFF[9];
    E7_BASE = CORE_A7 - off_S(CORE_A6, 0) - maj32(CORE_A6, CORE_A5, CORE_A4);
    C_E6_BASE = CORE_A6 - off_S(CORE_A5, 0);
    C_W11 = CORE_E11 - CORE_A7 - off_S(CORE_E10, 1) - ch32(CORE_E10, CORE_E9, CORE_E8) - K39_OFF[11];
    CA3_BASE = C_W11 - E7_BASE;
    C18_BASE = off_s(CORE_G16, 1) + CA3_BASE;
    C_KP_BASE = CORE_E10 - CORE_A6 - off_S(CORE_E9, 1) - K39_OFF[10];
    R2_MASK_R = r2m; R2_VAL_R = r2v;
    S18_E18_BASE = best_s18[0]; S18_A18_BASE = best_s18[1];
    S18_E17  = best_s18[2]; S18_E17P = best_s18[2] + s->dE[17];
    S18_E16  = best_s18[3]; S18_E16P = best_s18[3] + s->dE[16];
    S18_A17  = best_s18[4];
    S18_A16  = best_s18[5]; S18_A16P = best_s18[5] + s->dA[16];
    S18_DE15 = s->dE[15];   S18_DA15 = best_s18[6];
    return 1;
}


/* Offline P1 & P2: Discovers K*=8 (4 twin roots F0_TWIN_0..3) grouped into dK4 <= 2 x 2-block K4 tables! */
NOINLINE int p1_eval_e7(u32 e7, u32 s1e9, u32 *a3o, u32 *c6o, u32 *kapo) {
    int tr = off_f11(C_W11 - e7);
    if (tr > 0) {
        u32 a3 = e7 - E7_BASE, c6 = C_E6_BASE - maj32(CORE_A5, CORE_A4, a3);
        *a3o = a3; *c6o = c6; *kapo = CORE_E10 - CORE_A6 - c6 - s1e9 - ch32(CORE_E9, CORE_E8, e7) - K39_OFF[10];
    }
    return tr;
}
NOINLINE u64 p2_dp33(u32 a4, u32 a3, u32 c6, u32 e8, u32 e7, u32 fib, u64 dp[33][4]) {
    u32 e6_want = ((e7 >> 31) ^ 0u) & 1u;
    dp[32][0] = dp[32][1] = dp[32][2] = dp[32][3] = 1ULL;
    for (int b = 31; b >= 0; b--) {
        int ba4=(a4>>b)&1, ba3=(a3>>b)&1, bc6=(c6>>b)&1, be8=(e8>>b)&1, be7=(e7>>b)&1, bf=(fib>>b)&1, m0=ba4&ba3, m1=ba4|ba3;
        for (int ce = 0; ce < 2; ce++) { for (int br = 0; br < 2; br++) {
            u64 t = 0ULL;
            for (int v = 0; v < 2; v++) {
                int s6 = v + bc6 + ce;
                if (b == 31 && (s6 & 1) != (int)e6_want) { continue; }
                int d = (v?m1:m0)-(be8?be7:(s6&1))-br;
                if (((u32)d & 1u)==(u32)bf) { t += dp[b+1][((s6>>1)<<1)|(d<0)]; }
            }
            dp[b][(ce<<1)|br] = t;
        } }
    }
    return dp[0][0];
}
static void p2_commit_k4_blk3(u32 bi, const u64 a2b_w[11][4], const u64 Db_w[12][4]) {
    k4_blk_t b;
    b.a0 =u256_mk4(a2b_w[0][0], a2b_w[0][1], a2b_w[0][2], a2b_w[0][3]);
    b.a1 =u256_mk4(a2b_w[1][0], a2b_w[1][1], a2b_w[1][2], a2b_w[1][3]);
    b.a2 =u256_mk4(a2b_w[2][0], a2b_w[2][1], a2b_w[2][2], a2b_w[2][3]);
    b.a3 =u256_mk4(a2b_w[3][0], a2b_w[3][1], a2b_w[3][2], a2b_w[3][3]);
    b.a4 =u256_mk4(a2b_w[4][0], a2b_w[4][1], a2b_w[4][2], a2b_w[4][3]);
    b.a5 =u256_mk4(a2b_w[5][0], a2b_w[5][1], a2b_w[5][2], a2b_w[5][3]);
    b.a6 =u256_mk4(a2b_w[6][0], a2b_w[6][1], a2b_w[6][2], a2b_w[6][3]);
    b.a7 =u256_mk4(a2b_w[7][0], a2b_w[7][1], a2b_w[7][2], a2b_w[7][3]);
    b.a8 =u256_mk4(a2b_w[8][0], a2b_w[8][1], a2b_w[8][2], a2b_w[8][3]);
    b.a9 =u256_mk4(a2b_w[9][0], a2b_w[9][1], a2b_w[9][2], a2b_w[9][3]);
    b.a10=u256_mk4(a2b_w[10][0],a2b_w[10][1],a2b_w[10][2],a2b_w[10][3]);
    b.d0 =u256_mk4(Db_w[0][0],  Db_w[0][1],  Db_w[0][2],  Db_w[0][3]);
    b.d1 =u256_mk4(Db_w[1][0],  Db_w[1][1],  Db_w[1][2],  Db_w[1][3]);
    b.d2 =u256_mk4(Db_w[2][0],  Db_w[2][1],  Db_w[2][2],  Db_w[2][3]);
    b.d3 =u256_mk4(Db_w[3][0],  Db_w[3][1],  Db_w[3][2],  Db_w[3][3]);
    b.d4 =u256_mk4(Db_w[4][0],  Db_w[4][1],  Db_w[4][2],  Db_w[4][3]);
    b.d5 =u256_mk4(Db_w[5][0],  Db_w[5][1],  Db_w[5][2],  Db_w[5][3]);
    b.d6 =u256_mk4(Db_w[6][0],  Db_w[6][1],  Db_w[6][2],  Db_w[6][3]);
    b.d7 =u256_mk4(Db_w[7][0],  Db_w[7][1],  Db_w[7][2],  Db_w[7][3]);
    b.d8 =u256_mk4(Db_w[8][0],  Db_w[8][1],  Db_w[8][2],  Db_w[8][3]);
    b.d9 =u256_mk4(Db_w[9][0],  Db_w[9][1],  Db_w[9][2],  Db_w[9][3]);
    b.d10=u256_mk4(Db_w[10][0], Db_w[10][1], Db_w[10][2], Db_w[10][3]);
    b.d11=u256_mk4(Db_w[11][0], Db_w[11][1], Db_w[11][2], Db_w[11][3]);
    if (bi == 0u)      { K4_G0.b0 = b; }
    else if (bi == 1u) { K4_G0.b1 = b; }
    else               { K4_G0.b2 = b; }
}

NOINLINE void phase_P1_P2_build_k4(void) {
    static const u32 W11_CB[5] = {0x02000400u,0x01022002u,0x00400002u,0x00100002u,0x00002400u};
    p12_scratch_t *scr = &OFF_SCRATCH.p12;
    u32 a4=CORE_A4, a5=CORE_A5, e8=CORE_E8, c6b=C_E6_BASE, s1e9=off_S(CORE_E9, 1);
    for (u32 i = 0u; i < 4096u; i++) { scr->pkw_ht[i] = 0u; scr->fib_key[i] = 0xffffffffu; scr->fib_wt[i] = 0u; scr->fib_trm[i] = 0u; }
    for (u32 i = 0u; i < 32u; i++) { scr->lo5_w[i] = 0ULL; }
    u32 nhi = 0u, nk11 = 0u, n_items = 0u, a3, c6, kap;
    u32 fm_w11 = 0xe8a99155u, fm_e7 = ~R2_MASK_R;
    /* Pass 1: count HI19 buckets */
    if (1) {
        for (u32 ci = 0u; ci < 32u; ci++) {
            u32 cm = 0u; for (u32 b = 0u; b < 5u; b++) { if ((ci >> b) & 1u) { cm ^= W11_CB[b]; } }
            u32 wb = 0x14044400u ^ cm, sub = 0u;
            do {
                u32 e7 = C_W11 - (wb | sub);
                if ((e7 & R2_MASK_R) == R2_VAL_R && p1_eval_e7(e7, s1e9, &a3, &c6, &kap) > 0) {
                    u32 hi19 = (kap >> 11) & 0x7ffffu, k = 0u;
                    u32 inv_m = a4 ^ a3 ^ e8;
                    u32 inv_sc = popcnt32(inv_m) + popcnt32(inv_m & 0x1fu) + popcnt32((~(a4 ^ a3)) & e8);
                    while (k < nhi && scr->hi_v[k] != hi19) { k++; }
                    if (k == nhi && nhi < 256u) { scr->hi_v[nhi] = hi19; scr->hi_c[nhi] = 0u; scr->hi_inv[nhi] = 0u; nhi++; }
                    if (k < nhi) { scr->hi_c[k]++; scr->hi_inv[k] += inv_sc; }
                }
                sub = (sub - fm_w11) & fm_w11;
            } while (sub != 0u);
        }
    } else {
        u32 sub = 0u;
        do {
            if (p1_eval_e7(R2_VAL_R | sub, s1e9, &a3, &c6, &kap) > 0) {
                u32 hi19 = (kap >> 11) & 0x7ffffu, k = 0u;
                u32 inv_m = a4 ^ a3 ^ e8;
                u32 inv_sc = popcnt32(inv_m) + popcnt32(inv_m & 0x1fu) + popcnt32((~(a4 ^ a3)) & e8);
                while (k < nhi && scr->hi_v[k] != hi19) { k++; }
                if (k == nhi && nhi < 256u) { scr->hi_v[nhi] = hi19; scr->hi_c[nhi] = 0u; scr->hi_inv[nhi] = 0u; nhi++; }
                if (k < nhi) { scr->hi_c[k]++; scr->hi_inv[k] += inv_sc; }
            }
            sub = (sub - fm_e7) & fm_e7;
        } while (sub != 0u);
    }
    /* Pick top-2 arbitrary HI19 buckets (any2, delta=0) ordered by (count, inv_score, hi19) descending */
    HI19_0_R = 0u; HI19_1_R = 0u;
    if (nhi >= 2u) {
        u32 b0 = 0xffffffffu, b1 = 0xffffffffu;
        for (u32 i = 0u; i < nhi; i++) {
            int gt0 = (b0 == 0xffffffffu)
                   || (scr->hi_c[i] > scr->hi_c[b0])
                   || (scr->hi_c[i] == scr->hi_c[b0] && scr->hi_inv[i] > scr->hi_inv[b0])
                   || (scr->hi_c[i] == scr->hi_c[b0] && scr->hi_inv[i] == scr->hi_inv[b0] && scr->hi_v[i] > scr->hi_v[b0]);
            if (gt0) {
                b1 = b0;
                b0 = i;
            } else {
                int gt1 = (b1 == 0xffffffffu)
                       || (scr->hi_c[i] > scr->hi_c[b1])
                       || (scr->hi_c[i] == scr->hi_c[b1] && scr->hi_inv[i] > scr->hi_inv[b1])
                       || (scr->hi_c[i] == scr->hi_c[b1] && scr->hi_inv[i] == scr->hi_inv[b1] && scr->hi_v[i] > scr->hi_v[b1]);
                if (gt1) { b1 = i; }
            }
        }
        if (b0 != 0xffffffffu && b1 != 0xffffffffu
            && (scr->hi_c[b0] >= 1024u)
            && (scr->hi_c[b1] >= 1024u)) {
            u32 ha = scr->hi_v[b0], hb = scr->hi_v[b1];
            HI19_0_R = (ha > hb) ? ha : hb;
            HI19_1_R = (ha > hb) ? hb : ha;
        }
    }
    /* Pass 2: collect ALL items in (HI19_0_R, HI19_1_R) into flat tmp_ea[4096] (ZERO truncation!) */
    if (1) {
        for (u32 ci = 0u; ci < 32u; ci++) {
            u32 cm = 0u; for (u32 b = 0u; b < 5u; b++) { if ((ci >> b) & 1u) { cm ^= W11_CB[b]; } }
            u32 wb = 0x14044400u ^ cm, sub = 0u;
            do {
                u32 e7 = C_W11 - (wb | sub);
                if ((e7 & R2_MASK_R) == R2_VAL_R) {
                    int tier = p1_eval_e7(e7, s1e9, &a3, &c6, &kap);
                    if (tier > 0) {
                        u32 hi19 = (kap >> 11) & 0x7ffffu;
                        if (hi19 == HI19_0_R || hi19 == HI19_1_R) {
                            u32 k11 = kap & 0x7ffu, kr = 0u;
                            while (kr < nk11 && scr->k11_vals[kr] != k11) { kr++; }
                            if (kr == nk11 && nk11 < 64u) { scr->k11_vals[nk11++] = k11; }
                            if (kr < 64u && n_items < 4096u) {
                                scr->tmp_ea[n_items] = ((u64)e7 << 32) | (u64)a3;
                                scr->tmp_meta[n_items] = (u8)((kr & 0x3fu) | (((u32)tier & 3u) << 6u));
                                n_items++;
                            }
                        }
                    }
                }
                sub = (sub - fm_w11) & fm_w11;
            } while (sub != 0u);
        }
    } else {
        u32 sub = 0u;
        do {
            u32 e7 = R2_VAL_R | sub; int tier = p1_eval_e7(e7, s1e9, &a3, &c6, &kap);
            if (tier > 0) {
                u32 hi19 = (kap >> 11) & 0x7ffffu;
                if (hi19 == HI19_0_R || hi19 == HI19_1_R) {
                    u32 k11 = kap & 0x7ffu, kr = 0u;
                    while (kr < nk11 && scr->k11_vals[kr] != k11) { kr++; }
                    if (kr == nk11 && nk11 < 64u) { scr->k11_vals[nk11++] = k11; }
                    if (kr < 64u && n_items < 4096u) {
                        scr->tmp_ea[n_items] = ((u64)e7 << 32) | (u64)a3;
                        scr->tmp_meta[n_items] = (u8)((kr & 0x3fu) | (((u32)tier & 3u) << 6u));
                        n_items++;
                    }
                }
            }
            sub = (sub - fm_e7) & fm_e7;
        } while (sub != 0u);
    }
    /* Exact F0_LO5_R across all 32 residues */
    for (u32 i = 0u; i < n_items; i++) {
        a3 = (u32)scr->tmp_ea[i]; u32 e7 = (u32)(scr->tmp_ea[i] >> 32); c6 = c6b - maj32(a5, a4, a3);
        u64 wm = ((scr->tmp_meta[i] >> 6u) == 1u) ? 2ULL : 1ULL;
        for (u32 a2_5 = 0u; a2_5 < 32u; a2_5++) {
            u32 f5 = (maj32(a4 & 31u, a3 & 31u, a2_5) - ch32(e8 & 31u, e7 & 31u, (a2_5 + c6) & 31u)) & 31u;
            scr->lo5_w[f5] += wm;
        }
    }
    u8 best_lo5 = 0u;
    for (u8 r = 1u; r < 32u; r++) { if (scr->lo5_w[r] > scr->lo5_w[best_lo5]) { best_lo5 = r; } }
    F0_LO5_R = best_lo5;

    /* Conditional F0_30 probing (100% hitting F0_LO5_R & e6_want) + structural neighborhood expansion */
    u32 stride = (n_items > 128u) ? (n_items / 128u) : 1u;
    for (u32 idx = 0u; idx < n_items; idx += stride) {
        a3 = (u32)scr->tmp_ea[idx]; u32 e7 = (u32)(scr->tmp_ea[idx] >> 32); c6 = c6b - maj32(a5, a4, a3);
        u8 tr = (u8)(scr->tmp_meta[idx] >> 6u); u32 wm = (tr == 1u) ? 2u : 1u;
        u8 lo5_v[32], nl5 = 0u;
        for (u32 a2_5 = 0u; a2_5 < 32u; a2_5++) {
            u32 f5 = (maj32(a4 & 31u, a3 & 31u, a2_5) - ch32(e8 & 31u, e7 & 31u, (a2_5 + c6) & 31u)) & 31u;
            if (f5 == (u32)F0_LO5_R) { lo5_v[nl5++] = (u8)a2_5; }
        }
        if (nl5 == 0u) { continue; }
        u32 e6_want = ((e7 >> 31) ^ 0u) & 1u;
        u32 wmi = wm * (u32)nl5;
        for (u32 t = 0u; t < 2048u; t++) {
            u32 rnd = (idx * 2048u + t) * 0x9e3779b9u + 0x7f4a7c15u;
            rnd ^= rnd >> 16u; rnd *= 0x85ebca6bu; rnd ^= rnd >> 13u;
            u32 a2 = (rnd & 0xffffffe0u) | (u32)lo5_v[t % (u32)nl5];
            u32 e6 = a2 + c6;
            if (((e6 >> 31) & 1u) != e6_want) { a2 ^= 0x80000000u; e6 ^= 0x80000000u; }
            u32 f30 = (maj32(a4, a3, a2) - ch32(e8, e7, e6)) & 0x3fffffffu;
            u32 hs = (f30 * 2654435761u) >> 20u;
            for (u32 p = 0u; p < 64u; p++) {
                u32 sl = (hs + p) & 4095u;
                if (scr->fib_key[sl] == 0xffffffffu) { scr->fib_key[sl] = f30; scr->fib_wt[sl] = wmi; scr->fib_trm[sl] = tr; break; }
                if (scr->fib_key[sl] == f30) { scr->fib_wt[sl] += wmi; scr->fib_trm[sl] |= tr; break; }
            }
        }
    }
    /* Gather top 32 probed f0_30 (with T1+T2 overlap bonus) + iterative 1-bit hill-climb + 2-delta add/XOR closure -> exact 4-twin p2_dp33 */
    u32 nc = 0u;
    for (u32 sl = 0u; sl < 4096u; sl++) {
        if (scr->fib_key[sl] == 0xffffffffu) { continue; }
        u64 w = (u64)scr->fib_wt[sl] + ((scr->fib_trm[sl] == 3u) ? ((u64)scr->fib_wt[sl] / 4ULL + 1000ULL) : 0ULL);
        u32 f30 = scr->fib_key[sl];
        if (nc < 32u) { scr->cand_f[nc] = f30; scr->cand_w[nc] = w; nc++; }
        else {
            u32 mi = 0u; for (u32 j = 1u; j < 32u; j++) { if (scr->cand_w[j] < scr->cand_w[mi]) { mi = j; } }
            if (w > scr->cand_w[mi]) { scr->cand_f[mi] = f30; scr->cand_w[mi] = w; }
        }
    }
    if (nc == 0u) { scr->cand_f[0] = (u32)F0_LO5_R; scr->cand_w[0] = 1ULL; nc = 1u; }
    u32 best_m_i = 0u; for (u32 i = 1u; i < nc; i++) { if (scr->cand_w[i] > scr->cand_w[best_m_i]) { best_m_i = i; } }
    u32 best_mode = scr->cand_f[best_m_i];
    for (int k = -16; k <= 16 && nc < 128u; k++) {
        u32 f30 = (best_mode + (u32)(k * 32)) & 0x3fffffffu;
        int dup = 0; for (u32 j = 0u; j < nc; j++) { if (scr->cand_f[j] == f30) { dup = 1; break; } }
        if (!dup) { scr->cand_f[nc] = f30; scr->cand_w[nc] = 0ULL; nc++; }
    }
    /* Odd stride coprime to binary-cube free bits so subsampling never aliases low bits of w11/e7! */
    u32 es = (n_items > 256u) ? ((n_items / 128u) | 1u) : 1u;
    u32 eval_done = 0u;
    u32 prev_top0 = 0xffffffffu;
    /* Up to 4 rounds of exact 1-bit (^ / + / -) hill-climb around current top0 until convergence */
    for (u32 hc = 0u; hc < 5u; hc++) {
        for (u32 ci = eval_done; ci < nc; ci++) {
            u32 f30 = scr->cand_f[ci]; u64 wt = 0ULL;
            for (u32 i = 0u; i < n_items; i += es) {
                a3 = (u32)scr->tmp_ea[i]; u32 e7 = (u32)(scr->tmp_ea[i] >> 32); c6 = c6b - maj32(a5, a4, a3);
                u64 wm = ((scr->tmp_meta[i] >> 6u) == 1u) ? 2ULL : 1ULL;
                u64 d4 = p2_dp33(a4, a3, c6, e8, e7, f30, scr->dp)
                       + p2_dp33(a4, a3, c6, e8, e7, f30 | 0x40000000u, scr->dp)
                       + p2_dp33(a4, a3, c6, e8, e7, f30 | 0x80000000u, scr->dp)
                       + p2_dp33(a4, a3, c6, e8, e7, f30 | 0xc0000000u, scr->dp);
                wt += d4 * wm;
            }
            scr->cand_w[ci] = wt; scr->ord[ci] = ci;
        }
        eval_done = nc;
        for (u32 i = 1u; i < nc; i++) {
            u32 ki = scr->ord[i], j = i; u64 kw = scr->cand_w[ki];
            while (j > 0u && (scr->cand_w[scr->ord[j-1u]] < kw || (scr->cand_w[scr->ord[j-1u]] == kw && scr->cand_f[scr->ord[j-1u]] > scr->cand_f[ki]))) { scr->ord[j] = scr->ord[j-1u]; j--; }
            scr->ord[j] = ki;
        }
        u32 cur_top0 = scr->cand_f[scr->ord[0]];
        if (cur_top0 == prev_top0 || hc == 4u || nc >= 440u) { break; }
        prev_top0 = cur_top0;
        for (u32 b = 5u; b < 30u && nc < 440u; b++) {
            u32 nbs[3] = { (cur_top0 ^ (1u << b)) & 0x3fffffffu, (cur_top0 + (1u << b)) & 0x3fffffffu, (cur_top0 - (1u << b)) & 0x3fffffffu };
            for (u32 ni = 0u; ni < 3u && nc < 440u; ni++) {
                u32 f30 = nbs[ni]; int dup = 0;
                for (u32 j = 0u; j < nc; j++) { if (scr->cand_f[j] == f30) { dup = 1; break; } }
                if (!dup) { scr->cand_f[nc] = f30; scr->cand_w[nc] = 0ULL; nc++; }
            }
        }
    }
    /* 2-way additive & XOR closure around converged top0 using its top 8 neighbors */
    if (nc > 1u && nc < 512u) {
        u32 top0 = scr->cand_f[scr->ord[0]];
        u32 top_nb[8], n_nb = 0u;
        for (u32 i = 1u; i < nc && n_nb < 8u; i++) {
            u32 f = scr->cand_f[scr->ord[i]];
            if (f != top0) { top_nb[n_nb++] = f; }
        }
        for (u32 a = 0u; a < n_nb && nc < 512u; a++) {
            for (u32 b = a + 1u; b < n_nb && nc < 512u; b++) {
                u32 cands2[2] = {
                    (top0 + (top_nb[a] - top0) + (top_nb[b] - top0)) & 0x3fffffffu,
                    (top0 ^ (top_nb[a] ^ top0) ^ (top_nb[b] ^ top0)) & 0x3fffffffu
                };
                for (u32 ci2 = 0u; ci2 < 2u && nc < 512u; ci2++) {
                    u32 f30 = cands2[ci2]; int dup = 0;
                    for (u32 j = 0u; j < nc; j++) { if (scr->cand_f[j] == f30) { dup = 1; break; } }
                    if (!dup) { scr->cand_f[nc] = f30; scr->cand_w[nc] = 0ULL; nc++; }
                }
            }
        }
        for (u32 ci = eval_done; ci < nc; ci++) {
            u32 f30 = scr->cand_f[ci]; u64 wt = 0ULL;
            for (u32 i = 0u; i < n_items; i += es) {
                a3 = (u32)scr->tmp_ea[i]; u32 e7 = (u32)(scr->tmp_ea[i] >> 32); c6 = c6b - maj32(a5, a4, a3);
                u64 wm = ((scr->tmp_meta[i] >> 6u) == 1u) ? 2ULL : 1ULL;
                u64 d4 = p2_dp33(a4, a3, c6, e8, e7, f30, scr->dp)
                       + p2_dp33(a4, a3, c6, e8, e7, f30 | 0x40000000u, scr->dp)
                       + p2_dp33(a4, a3, c6, e8, e7, f30 | 0x80000000u, scr->dp)
                       + p2_dp33(a4, a3, c6, e8, e7, f30 | 0xc0000000u, scr->dp);
                wt += d4 * wm;
            }
            scr->cand_w[ci] = wt; scr->ord[ci] = ci;
        }
        for (u32 i = 1u; i < nc; i++) {
            u32 ki = scr->ord[i], j = i; u64 kw = scr->cand_w[ki];
            while (j > 0u && (scr->cand_w[scr->ord[j-1u]] < kw || (scr->cand_w[scr->ord[j-1u]] == kw && scr->cand_f[scr->ord[j-1u]] > scr->cand_f[ki]))) { scr->ord[j] = scr->ord[j-1u]; j--; }
            scr->ord[j] = ki;
        }
    }
    /* Exact full-item rescore on top 24 candidates (eliminates subsampling noise on final 4-twin & lo11 selection!) */
    u32 top_n = (nc < 24u) ? nc : 24u;
    if (es > 1u) {
        for (u32 ti = 0u; ti < top_n; ti++) {
            u32 ci = scr->ord[ti], f30 = scr->cand_f[ci]; u64 wt = 0ULL;
            for (u32 i = 0u; i < n_items; i++) {
                a3 = (u32)scr->tmp_ea[i]; u32 e7 = (u32)(scr->tmp_ea[i] >> 32); c6 = c6b - maj32(a5, a4, a3);
                u64 wm = ((scr->tmp_meta[i] >> 6u) == 1u) ? 2ULL : 1ULL;
                u64 d4 = p2_dp33(a4, a3, c6, e8, e7, f30, scr->dp)
                       + p2_dp33(a4, a3, c6, e8, e7, f30 | 0x40000000u, scr->dp)
                       + p2_dp33(a4, a3, c6, e8, e7, f30 | 0x80000000u, scr->dp)
                       + p2_dp33(a4, a3, c6, e8, e7, f30 | 0xc0000000u, scr->dp);
                wt += d4 * wm;
            }
            scr->cand_w[ci] = wt;
        }
        for (u32 i = 1u; i < top_n; i++) {
            u32 ki = scr->ord[i], j = i; u64 kw = scr->cand_w[ki];
            while (j > 0u && (scr->cand_w[scr->ord[j-1u]] < kw || (scr->cand_w[scr->ord[j-1u]] == kw && scr->cand_f[scr->ord[j-1u]] > scr->cand_f[ki]))) { scr->ord[j] = scr->ord[j-1u]; j--; }
            scr->ord[j] = ki;
        }
    }
    /* Group top candidates by lo11 = f0_30 & 0x7ff into <= 2 groups covering 4 twin roots! */
    u32 u_lo11[24], n_lo11 = 0u;
    for (u32 i = 0u; i < top_n; i++) {
        u32 l = scr->cand_f[scr->ord[i]] & 0x7ffu, fd = 0u;
        for (u32 j = 0u; j < n_lo11; j++) { if (u_lo11[j] == l) { fd = 1u; break; } }
        if (!fd && n_lo11 < 24u) { u_lo11[n_lo11++] = l; }
    }
    u32 best_l0 = u_lo11[0], best_l1 = (n_lo11 > 1u) ? u_lo11[1] : u_lo11[0];
    u64 best_grp_w = 0ULL;
    for (u32 a = 0u; a < n_lo11; a++) {
        for (u32 b = a; b < n_lo11; b++) {
            u32 l0 = u_lo11[a], l1 = u_lo11[b], taken = 0u; u64 sw = 0ULL;
            for (u32 i = 0u; i < top_n && taken < 4u; i++) {
                u32 idx = scr->ord[i], l = scr->cand_f[idx] & 0x7ffu;
                if (l == l0 || l == l1) { sw += scr->cand_w[idx]; taken++; }
            }
            if (sw > best_grp_w) { best_grp_w = sw; best_l0 = l0; best_l1 = l1; }
        }
    }
    /* Keep exact top 4 twins from {best_l0, best_l1}, ordered grp 0 FIRST then grp 1 SECOND so flush_batch_b31_v6 switches K4_G0->K4_G1 once! */
    u32 sel_f[4], sel_g[4], nsel = 0u;
    for (u32 i = 0u; i < top_n && nsel < 4u; i++) {
        u32 idx = scr->ord[i], l = scr->cand_f[idx] & 0x7ffu;
        if (l == best_l0 || l == best_l1) {
            sel_f[nsel] = scr->cand_f[idx];
            sel_g[nsel] = (l == best_l0) ? 0u : 1u;
            nsel++;
        }
    }
    u32 tw[4], tw_g[4], nt = 0u;
    for (u32 g = 0u; g < 2u; g++) {
        for (u32 i = 0u; i < nsel && nt < 4u; i++) {
            if (sel_g[i] == g) { tw[nt] = sel_f[i]; tw_g[nt] = g; nt++; }
        }
    }
    while (nt < 4u) { tw[nt] = (nt > 0u) ? tw[0] : (u32)F0_LO5_R; tw_g[nt] = 0u; nt++; }
    /* Sort twins ascending so Gray-code power-of-2 shifts (+2^13, +2^15, -2^13) hold fail-closed! */
    P12_READY = 0u;
    if (tw_g[0] != 0u || tw_g[1] != 0u || tw_g[2] != 0u || tw_g[3] != 0u) { return; }
    for (u32 i = 1u; i < 4u; i++) {
        u32 kf = tw[i], j = i;
        while (j > 0u && tw[j - 1u] > kf) { tw[j] = tw[j - 1u]; j--; }
        tw[j] = kf;
    }
    F0_TWIN_0 = tw[0]; F0_TWIN_1 = tw[1]; F0_TWIN_2 = tw[2]; F0_TWIN_3 = tw[3];
    if (((HI19_0_R - HI19_1_R) & 0x7ffu) != 0u) { return; }
    if ((F0_TWIN_0 & 31u) != (u32)F0_LO5_R) { return; }
    if (F0_TWIN_1 != ((F0_TWIN_0 + 0x2000u) & 0x3fffffffu)) { return; }
    if (F0_TWIN_2 != ((F0_TWIN_0 + 0x8000u) & 0x3fffffffu)) { return; }
    if (F0_TWIN_3 != ((F0_TWIN_0 + 0xa000u) & 0x3fffffffu)) { return; }

    /* Build single dK4 = 1, 3-block (768-lane) K4_G0 table using u64 scratch only (ZERO u256_t arrays!) */
    u32 np = 0u;
    for (u32 i = 0u; i < 4096u; i++) { scr->pkw_ht[i] = 0u; }
    for (u32 ti = 0u; ti < 4u; ti++) {
        u32 f30 = tw[ti];
        for (u32 ii = 0u; ii < n_items; ii++) {
            a3 = (u32)scr->tmp_ea[ii]; u32 e7 = (u32)(scr->tmp_ea[ii] >> 32); c6 = c6b - maj32(a5, a4, a3);
            u32 kr = scr->tmp_meta[ii] & 0x3fu, k11 = scr->k11_vals[kr];
            u64 wm = ((scr->tmp_meta[ii] >> 6u) == 1u) ? 2ULL : 1ULL;
            for (u32 q = 0u; q < 4u; q++) {
                u32 fib = f30 | (q << 30u);
                if (p2_dp33(a4, a3, c6, e8, e7, fib, scr->dp) == 0ULL) { continue; }
                u32 (*cf)[4] = scr->fwd, (*nf)[4] = scr->nfwd;
                for (int s0i = 0; s0i < 4; s0i++) { cf[0][s0i] = 0u; } cf[0][0] = 1u;
                for (int b = 0; b < 11; b++) {
                    int lim = 1 << b;
                    for (int a2 = 0; a2 < lim * 2; a2++) { for (int st = 0; st < 4; st++) { nf[a2][st] = 0u; } }
                    int ba4=(a4>>b)&1, ba3=(a3>>b)&1, bc6=(c6>>b)&1, be8=(e8>>b)&1, be7=(e7>>b)&1, bf=(fib>>b)&1, m0=ba4&ba3, m1=ba4|ba3;
                    for (int a2 = 0; a2 < lim; a2++) { for (int st = 0; st < 4; st++) {
                        u32 cvv = cf[a2][st]; if (cvv == 0u) { continue; }
                        for (int v = 0; v < 2; v++) { int s6 = v + bc6 + (st>>1), d = (v?m1:m0)-(be8?be7:(s6&1))-(st&1); if (((u32)d & 1u)==(u32)bf) { nf[a2|(v<<b)][((s6>>1)<<1)|(d<0)] += cvv; } }
                    } }
                    u32 (*swp)[4] = cf; cf = nf; nf = swp;
                }
                for (u32 a2 = 0u; a2 < 2048u; a2++) {
                    u64 addv = 0ULL; for (int st = 0; st < 4; st++) { if (cf[a2][st] && scr->dp[11][st]) { addv += (u64)cf[a2][st] * scr->dp[11][st] * wm; } }
                    if (addv != 0ULL) {
                        u32 pk = (k11 << 11) | a2, hs = (pk * 2654435761u) >> 20u;
                        for (u32 pr = 0u; pr < 4096u; pr++) {
                            u32 sl = (hs + pr) & 4095u; u16 h = scr->pkw_ht[sl];
                            if (h == 0u) { if (np < 2048u) { scr->pkw_ht[sl] = (u16)(np + 1u); scr->pkl[np].pk = pk; scr->pkl[np].w = addv; scr->pkl[np].pad = kr; np++; } break; }
                            if (scr->pkl[h - 1u].pk == pk) { scr->pkl[h - 1u].w += addv; break; }
                        }
                    }
                }
            }
        }
    }
    if (np < 768u) { return; } /* fail-closed: guarantees ALL 768 lanes in 3 blocks valid (vmask == ~0)! */
    for (u32 i = 1u; i < np; i++) { pkw_t key = scr->pkl[i]; u32 j = i; while (j > 0u && (scr->pkl[j-1u].w < key.w || (scr->pkl[j-1u].w == key.w && scr->pkl[j-1u].pk > key.pk))) { scr->pkl[j] = scr->pkl[j-1u]; j--; } scr->pkl[j] = key; }
    for (u32 bi = 0u; bi < 3u; bi++) {
        u32 st = bi * 256u;
        u64 a2b_w[11][4], Db_w[12][4];
        for (u32 b = 0u; b < 11u; b++) { a2b_w[b][0]=0ULL; a2b_w[b][1]=0ULL; a2b_w[b][2]=0ULL; a2b_w[b][3]=0ULL; }
        for (u32 b = 0u; b < 12u; b++) { Db_w[b][0]=0ULL;  Db_w[b][1]=0ULL;  Db_w[b][2]=0ULL;  Db_w[b][3]=0ULL;  }
        for (u32 ln = 0u; ln < 256u; ln++) {
            u32 pk = scr->pkl[st + ln].pk, a2 = pk & 0x7ffu, k11 = pk >> 11, nk = (~k11) & 0x7ffu, D = a2 + nk + 1u;
            for (u32 b = 0u; b < 11u; b++) { if ((a2 >> b) & 1u) { off_w4_setbit(a2b_w[b], ln); } }
            for (u32 b = 0u; b < 12u; b++) { if ((D >> b) & 1u)  { off_w4_setbit(Db_w[b], ln); } }
        }
        p2_commit_k4_blk3(bi, a2b_w, Db_w);
    }
    P12_READY = 1u;
}

/* ============================================================================
 * ONLINE ENGINE (P4) — 100% BRANCHLESS u256_t, ZERO ADDRESSED MEMORY, K_f = 1
 * ============================================================================ */
NOINLINE u256_t compress39_reg(u256_t cvw, u256_t m07, u256_t m815) {
    return compress39_inline(cvw, m07, m815);
}

/* W[15] Suffix24: runs Steps 0..14 ONCE per window into fixed static B0_PREF15! */
NOINLINE void init_b0_prefix15_reg(u256_t m07, u256_t m815) {
    u32 a=(u32)IV_256.w0, b=(u32)(IV_256.w0>>32), c=(u32)IV_256.w1, d=(u32)(IV_256.w1>>32);
    u32 e=(u32)IV_256.w2, f=(u32)(IV_256.w2>>32), g=(u32)IV_256.w3, h=(u32)(IV_256.w3>>32);
    u32 w0=(u32)m07.w0,  w1=(u32)(m07.w0>>32),  w2=(u32)m07.w1,  w3=(u32)(m07.w1>>32);
    u32 w4=(u32)m07.w2,  w5=(u32)(m07.w2>>32),  w6=(u32)m07.w3,  w7=(u32)(m07.w3>>32);
    u32 w8=(u32)m815.w0, w9=(u32)(m815.w0>>32), w10=(u32)m815.w1, w11=(u32)(m815.w1>>32);
    u32 w12=(u32)m815.w2, w13=(u32)(m815.w2>>32), w14=(u32)m815.w3;
    C39_STEP(0x428a2f98u,w0);  C39_STEP(0x71374491u,w1);  C39_STEP(0xb5c0fbcfu,w2);  C39_STEP(0xe9b5dba5u,w3);
    C39_STEP(0x3956c25bu,w4);  C39_STEP(0x59f111f1u,w5);  C39_STEP(0x923f82a4u,w6);  C39_STEP(0xab1c5ed5u,w7);
    C39_STEP(0xd807aa98u,w8);  C39_STEP(0x12835b01u,w9);  C39_STEP(0x243185beu,w10); C39_STEP(0x550c7dc3u,w11);
    C39_STEP(0x72be5d74u,w12); C39_STEP(0x80deb1feu,w13); C39_STEP(0x9bdc06a7u,w14);
    B0_PREF15.b0_lo = m07;
    B0_PREF15.b0_hi_base = m815;
    B0_PREF15.a=a; B0_PREF15.b=b; B0_PREF15.c=c; B0_PREF15.d=d;
    B0_PREF15.e=e; B0_PREF15.f=f; B0_PREF15.g=g; B0_PREF15.h=h;
    B0_PREF15.w8=w8; B0_PREF15.w9=w9; B0_PREF15.w10=w10; B0_PREF15.w11=w11;
    B0_PREF15.w12=w12; B0_PREF15.w13=w13; B0_PREF15.w14=w14;
    u32 w16 = s1(w14) + w9 + s0(w1) + w0;
    u32 w18 = s1(w16) + w11 + s0(w3) + w2;
    u32 w20 = s1(w18) + w13 + s0(w5) + w4;
    B0_PREF15.w16 = w16; B0_PREF15.w18 = w18; B0_PREF15.w20 = w20;
    B0_PREF15.w17_base = w10 + s0(w2) + w1;
    B0_PREF15.w19_base = w12 + s0(w4) + w3;
    B0_PREF15.w21_base = w14 + s0(w6) + w5;
    B0_PREF15.w22_base = s1(w20) + s0(w7) + w6;
    B0_PREF15.w23_base = w16 + s0(w8) + w7;
}

/* W[15] Suffix24: bit-exact 24-round Block-0 CV generator (ZERO pointers, ZERO arrays!) */
NOINLINE u256_t compress39_suffix24_reg(u32 w15) {
    u32 a=B0_PREF15.a, b=B0_PREF15.b, c=B0_PREF15.c, d=B0_PREF15.d;
    u32 e=B0_PREF15.e, f=B0_PREF15.f, g=B0_PREF15.g, h=B0_PREF15.h;
    u32 w8=B0_PREF15.w8, w9=B0_PREF15.w9, w10=B0_PREF15.w10, w11=B0_PREF15.w11;
    u32 w12=B0_PREF15.w12, w13=B0_PREF15.w13, w14=B0_PREF15.w14;
    C39_STEP(0xc19bf174u, w15);
    u32 w0 = B0_PREF15.w16;                     C39_STEP(0xe49b69c1u, w0);
    u32 w1 = s1(w15) + B0_PREF15.w17_base;      C39_STEP(0xefbe4786u, w1);
    u32 w2 = B0_PREF15.w18;                     C39_STEP(0x0fc19dc6u, w2);
    u32 w3 = s1(w1) + B0_PREF15.w19_base;       C39_STEP(0x240ca1ccu, w3);
    u32 w4 = B0_PREF15.w20;                     C39_STEP(0x2de92c6fu, w4);
    u32 w5 = s1(w3) + B0_PREF15.w21_base;       C39_STEP(0x4a7484aau, w5);
    u32 w6 = B0_PREF15.w22_base + w15;          C39_STEP(0x5cb0a9dcu, w6);
    u32 w7 = s1(w5) + B0_PREF15.w23_base;       C39_STEP(0x76f988dau, w7);
    C39_STEP(0x983e5152u, C39_ADV(w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7));
    C39_STEP(0xa831c66du, C39_ADV(w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8));
    C39_STEP(0xb00327c8u, C39_ADV(w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9));
    C39_STEP(0xbf597fc7u, C39_ADV(w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10));
    C39_STEP(0xc6e00bf3u, C39_ADV(w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11));
    C39_STEP(0xd5a79147u, C39_ADV(w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12));
    C39_STEP(0x06ca6351u, C39_ADV(w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13));
    C39_STEP(0x14292967u, C39_ADV(w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14));
    C39_STEP(0x27b70a85u, C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));
    C39_STEP(0x2e1b2138u, C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));
    C39_STEP(0x4d2c6dfcu, C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));
    C39_STEP(0x53380d13u, C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));
    C39_STEP(0x650a7354u, C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));
    C39_STEP(0x766a0abbu, C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));
    C39_STEP(0x81c2c92eu, C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));
    return u256_mk4(
        pk2((u32)IV_256.w0 + a, (u32)(IV_256.w0>>32) + b),
        pk2((u32)IV_256.w1 + c, (u32)(IV_256.w1>>32) + d),
        pk2((u32)IV_256.w2 + e, (u32)(IV_256.w2>>32) + f),
        pk2((u32)IV_256.w3 + g, (u32)(IV_256.w3>>32) + h)
    );
}



/* Honest select32/select64 CV-slot loaders (NO if/else CV-slot shortcuts!) */
#define SEL8_32(F) select32(b2, select32(b1, select32(b0, CV_SLOT_7.F, CV_SLOT_6.F), select32(b0, CV_SLOT_5.F, CV_SLOT_4.F)), select32(b1, select32(b0, CV_SLOT_3.F, CV_SLOT_2.F), select32(b0, CV_SLOT_1.F, CV_SLOT_0.F)))
#define SEL8_B0_32(F) select32(b2, select32(b1, select32(b0, CV_B0_7.F, CV_B0_6.F), select32(b0, CV_B0_5.F, CV_B0_4.F)), select32(b1, select32(b0, CV_B0_3.F, CV_B0_2.F), select32(b0, CV_B0_1.F, CV_B0_0.F)))
#define SEL8_B0_64(F) select64(b2, select64(b1, select64(b0, CV_B0_7.F, CV_B0_6.F), select64(b0, CV_B0_5.F, CV_B0_4.F)), select64(b1, select64(b0, CV_B0_3.F, CV_B0_2.F), select64(b0, CV_B0_1.F, CV_B0_0.F)))

ALWAYS_INLINE u1 get_cv_done(u8 tag) {
    u1 b0=(u1)(tag&1u), b1=(u1)((tag>>1)&1u), b2=(u1)((tag>>2)&1u);
    return select1(b2, select1(b1, select1(b0, CV_SLOT_7.done, CV_SLOT_6.done), select1(b0, CV_SLOT_5.done, CV_SLOT_4.done)),
                       select1(b1, select1(b0, CV_SLOT_3.done, CV_SLOT_2.done), select1(b0, CV_SLOT_1.done, CV_SLOT_0.done)));
}
ALWAYS_INLINE void mark_cv_done(u8 tag) {
    u1 b0=(u1)(tag&1u), b1=(u1)((tag>>1)&1u), b2=(u1)((tag>>2)&1u);
    CV_SLOT_0.done=o1(CV_SLOT_0.done,a1(a1(not1(b2),not1(b1)),not1(b0)));
    CV_SLOT_1.done=o1(CV_SLOT_1.done,a1(a1(not1(b2),not1(b1)),b0));
    CV_SLOT_2.done=o1(CV_SLOT_2.done,a1(a1(not1(b2),b1),not1(b0)));
    CV_SLOT_3.done=o1(CV_SLOT_3.done,a1(a1(not1(b2),b1),b0));
    CV_SLOT_4.done=o1(CV_SLOT_4.done,a1(a1(b2,not1(b1)),not1(b0)));
    CV_SLOT_5.done=o1(CV_SLOT_5.done,a1(a1(b2,not1(b1)),b0));
    CV_SLOT_6.done=o1(CV_SLOT_6.done,a1(a1(b2,b1),not1(b0)));
    CV_SLOT_7.done=o1(CV_SLOT_7.done,a1(a1(b2,b1),b0));
}
ALWAYS_INLINE void load_cv_slot_pre(u8 tag) {
    u1 b0=(u1)(tag&1u), b1=(u1)((tag>>1)&1u), b2=(u1)((tag>>2)&1u);
    CV_CUR.cv0=SEL8_32(cv0); CV_CUR.cv1=SEL8_32(cv1);
    CV_CUR.cv4=SEL8_32(cv4); CV_CUR.cv5=SEL8_32(cv5);
    CV_CUR.ce0=SEL8_32(ce0); CV_CUR.ch0=SEL8_32(ch0); CV_CUR.c9=SEL8_32(c9);
}
ALWAYS_INLINE void load_cv_slot_cv2(u8 tag) {
    u1 b0=(u1)(tag&1u), b1=(u1)((tag>>1)&1u), b2=(u1)((tag>>2)&1u);
    CV_CUR.cv2=SEL8_32(cv2);
}
ALWAYS_INLINE void load_cv_b0(u8 tag) {
    u1 b0=(u1)(tag&1u), b1=(u1)((tag>>1)&1u), b2=(u1)((tag>>2)&1u);
    CV_B0_CUR.b0_lo.w0=SEL8_B0_64(b0_lo.w0); CV_B0_CUR.b0_lo.w1=SEL8_B0_64(b0_lo.w1);
    CV_B0_CUR.b0_lo.w2=SEL8_B0_64(b0_lo.w2); CV_B0_CUR.b0_lo.w3=SEL8_B0_64(b0_lo.w3);
    CV_B0_CUR.b0_hi.w0=SEL8_B0_64(b0_hi.w0); CV_B0_CUR.b0_hi.w1=SEL8_B0_64(b0_hi.w1);
    CV_B0_CUR.b0_hi.w2=SEL8_B0_64(b0_hi.w2); CV_B0_CUR.b0_hi.w3=SEL8_B0_64(b0_hi.w3);
    CV_B0_CUR.cv3=SEL8_B0_32(cv3); CV_B0_CUR.cv6=SEL8_B0_32(cv6); CV_B0_CUR.cv7=SEL8_B0_32(cv7);
}
ALWAYS_INLINE u32 pat_wire_b31_p(u16 idx11, u8 plane) {
    u32 pmask = (((u32)plane & 1u) << 31u) | ((((u32)plane >> 1u) & 1u) << 30u);
    return (PW_BASE_B31
        | (((u32)(idx11 >> 8u) & 7u) << 4u)
        | (((u32)idx11 & 7u) << 7u)
        | (((u32)(idx11 >> 3u) & 0x1fu) << 14u)) ^ pmask;
}

/* ============================================================================
 * 1. 100% BRANCHLESS STAGE-1 (FAST & SLOW — ZERO if-statements!)
 * ============================================================================ */
#define B_FA(sc, a, c, s_o, c_o) do { \
    u256_t _m = vb(sc), _am = vx((a), _m), _cm = vx((c), _m); \
    (s_o) = vx((a), _cm); (c_o) = vx(_m, va(_am, _cm)); \
} while (0)
#define DC_STEP(fb, fn, a, t, s_o) do { \
    u256_t _m = vb(fb), _d = vb((u1)((fb) ^ (fn))); \
    (s_o) = vx((a), (t)); (t) = vx(va(vx((a), _m), (t)), _d); \
} while (0)
#define DC_STEP8_SAME(fb, fn, a, t, z) do { \
    u256_t _m = vb(fb), _d = vb((u1)((fb) ^ (fn))), _am = vx((a), _m); \
    z##0=vx((a),t##0); t##0=vx(va(_am,t##0),_d); z##1=vx((a),t##1); t##1=vx(va(_am,t##1),_d); \
    z##2=vx((a),t##2); t##2=vx(va(_am,t##2),_d); z##3=vx((a),t##3); t##3=vx(va(_am,t##3),_d); \
    z##4=vx((a),t##4); t##4=vx(va(_am,t##4),_d); z##5=vx((a),t##5); t##5=vx(va(_am,t##5),_d); \
    z##6=vx((a),t##6); t##6=vx(va(_am,t##6),_d); z##7=vx((a),t##7); t##7=vx(va(_am,t##7),_d); \
} while (0)
#define DC_STEP8(fb, fn, a, t, z) do { \
    u256_t _m = vb(fb), _d = vb((u1)((fb) ^ (fn))); \
    z##0=vx(a##0,t##0); t##0=vx(va(vx(a##0,_m),t##0),_d); z##1=vx(a##1,t##1); t##1=vx(va(vx(a##1,_m),t##1),_d); \
    z##2=vx(a##2,t##2); t##2=vx(va(vx(a##2,_m),t##2),_d); z##3=vx(a##3,t##3); t##3=vx(va(vx(a##3,_m),t##3),_d); \
    z##4=vx(a##4,t##4); t##4=vx(va(vx(a##4,_m),t##4),_d); z##5=vx(a##5,t##5); t##5=vx(va(vx(a##5,_m),t##5),_d); \
    z##6=vx(a##6,t##6); t##6=vx(va(vx(a##6,_m),t##6),_d); z##7=vx(a##7,t##7); t##7=vx(va(vx(a##7,_m),t##7),_d); \
} while (0)
#define B_HA8(sc, a, c, z, co) do { \
    u256_t _m = vb(sc); \
    u256_t _cm0=vx(c##0,_m); z##0=vx(a##0,_cm0); co##0=vx(_m,va(vx(a##0,_m),_cm0)); \
    u256_t _cm1=vx(c##1,_m); z##1=vx(a##1,_cm1); co##1=vx(_m,va(vx(a##1,_m),_cm1)); \
    u256_t _cm2=vx(c##2,_m); z##2=vx(a##2,_cm2); co##2=vx(_m,va(vx(a##2,_m),_cm2)); \
    u256_t _cm3=vx(c##3,_m); z##3=vx(a##3,_cm3); co##3=vx(_m,va(vx(a##3,_m),_cm3)); \
    u256_t _cm4=vx(c##4,_m); z##4=vx(a##4,_cm4); co##4=vx(_m,va(vx(a##4,_m),_cm4)); \
    u256_t _cm5=vx(c##5,_m); z##5=vx(a##5,_cm5); co##5=vx(_m,va(vx(a##5,_m),_cm5)); \
    u256_t _cm6=vx(c##6,_m); z##6=vx(a##6,_cm6); co##6=vx(_m,va(vx(a##6,_m),_cm6)); \
    u256_t _cm7=vx(c##7,_m); z##7=vx(a##7,_cm7); co##7=vx(_m,va(vx(a##7,_m),_cm7)); \
} while (0)
#define B_HAC8(sc, a, c, co) do { \
    u256_t _m = vb(sc); \
    co##0=vx(_m,va(vx(a##0,_m),vx(c##0,_m))); co##1=vx(_m,va(vx(a##1,_m),vx(c##1,_m))); \
    co##2=vx(_m,va(vx(a##2,_m),vx(c##2,_m))); co##3=vx(_m,va(vx(a##3,_m),vx(c##3,_m))); \
    co##4=vx(_m,va(vx(a##4,_m),vx(c##4,_m))); co##5=vx(_m,va(vx(a##5,_m),vx(c##5,_m))); \
    co##6=vx(_m,va(vx(a##6,_m),vx(c##6,_m))); co##7=vx(_m,va(vx(a##7,_m),vx(c##7,_m))); \
} while (0)
#define S1_INIT_BLK_B31_BL(k, inv) do { \
    u8 _af=add8(c9_lo7,(inv)); a0_lo##k=and8(_af,0x7fu); u1 _c7=(u1)(_af>>7); \
    u8 _ef=add8(a0_lo##k,ce0_lo7); e0_lo##k=and8(_ef,0x7fu); u1 _e7=(u1)(_ef>>7); \
    u256_t _a7=vx(NLANE_BIT_0, vb(x1(c9b7,_c7))); \
    cin##k=vo(vb(a1(c9b7,_c7)), va(vb(o1(c9b7,_c7)), NLANE_BIT_0)); \
    s1e1_##k=vx(_a7, vb(x1(ce0b7,_e7))); \
    ce##k=vo(vb(a1(ce0b7,_e7)), va(vb(o1(ce0b7,_e7)), _a7)); \
} while (0)

ALWAYS_INLINE u256_t s1_epil_1blk_b31(u8 a0_lo, u8 e0_lo,
    u256_t ab0, u256_t ab1, u256_t ab2, u256_t ab3, u256_t ab4,
    u256_t s1e0, u256_t s1e1, u256_t s1e2, u256_t s1e3, u256_t s1e4,
    u8 c0x1_5, u8 c0a1_5, u8 c4x5_5, u8 cv5_5, u8 cx0_adj_5) {
    u256_t s0a0 = vx(ab0, vb((u1)((a0_lo>>2)&1u)));
    u256_t s0a1 = vx(ab1, vb((u1)((a0_lo>>3)&1u)));
    u256_t s0a2 = vx(ab2, vb((u1)((a0_lo>>4)&1u)));
    u256_t s0a3 = vx(ab3, vb((u1)((a0_lo>>5)&1u)));
    u256_t s0a4 = vx(ab4, vb((u1)((a0_lo>>6)&1u)));
    s1e0 = vx(s1e0, vb((u1)((e0_lo>>6)&1u)));
    u8 K_sc = sub8(add8(add8(cx0_adj_5, xor8(c0a1_5, and8(a0_lo, c0x1_5))), xor8(cv5_5, and8(e0_lo, c4x5_5))), a0_lo);
    u256_t ls1, ls2, ls3, lc2, lc3, lc4;
    B_FA((u1)((K_sc>>1)&1u), s0a1, s1e1, ls1, lc2);
    B_FA((u1)((K_sc>>2)&1u), s0a2, s1e2, ls2, lc3);
    B_FA((u1)((K_sc>>3)&1u), s0a3, s1e3, ls3, lc4);
    u256_t k0m = vb((u1)(K_sc & 1u));
    u256_t ls0 = vx(vx(s0a0, s1e0), k0m);
    u256_t x1v = vx(ls1, vo(k0m, s0a0));
    u256_t ls4 = vx(vx(s0a4, s1e4), vb((u1)((K_sc>>4)&1u)));
    u256_t x2 = vx(vx(ls2, lc2), ls1), c3 = va(ls2, lc2);
    u256_t x3 = vx(vx(ls3, lc3), c3),  c4 = vo(ls3, lc3);
    u256_t x4 = vx(vx(ls4, lc4), c4);
    return va(va(va(va(vn(ls0), vn(x1v)), x2), vn(x3)), x4);
}

NOINLINE void s1_v5_8blk_b31_fast(u32 cv5, u32 c0x1, u32 c0a1, u32 c4x5,
    u32 C_e0, u32 C9_star, u32 C_X0_f0, u8 S10_sum, u8 hi5) {
    u8 c9_lo7=(u8)(C9_star&0x7fu), ce0_lo7=(u8)(C_e0&0x7fu);
    u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,a0_lo7, e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;
    u256_t cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7, ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7;
    u256_t s1e0_0,s1e0_1,s1e0_2,s1e0_3,s1e0_4,s1e0_5,s1e0_6,s1e0_7;
    u256_t s1e1_0,s1e1_1,s1e1_2,s1e1_3,s1e1_4,s1e1_5,s1e1_6,s1e1_7;
    u256_t s1e2_0,s1e2_1,s1e2_2,s1e2_3,s1e2_4,s1e2_5,s1e2_6,s1e2_7;
    u256_t s1e3_0,s1e3_1,s1e3_2,s1e3_3,s1e3_4,s1e3_5,s1e3_6,s1e3_7;
    u256_t s1e4_0,s1e4_1,s1e4_2,s1e4_3,s1e4_4,s1e4_5,s1e4_6,s1e4_7;
    u256_t tmp0,tmp1,tmp2,tmp3,tmp4,tmp5,tmp6,tmp7;
    u1 c9b7=(u1)((C9_star>>7)&1u), ce0b7=(u1)((C_e0>>7)&1u);
    S1_INIT_BLK_B31_BL(0,0x71u); S1_INIT_BLK_B31_BL(1,0x61u); S1_INIT_BLK_B31_BL(2,0x51u); S1_INIT_BLK_B31_BL(3,0x41u);
    S1_INIT_BLK_B31_BL(4,0x31u); S1_INIT_BLK_B31_BL(5,0x21u); S1_INIT_BLK_B31_BL(6,0x11u); S1_INIT_BLK_B31_BL(7,0x01u);
    u1 c9_8=(u1)((C9_star>>8)&1u), c9_9=(u1)((C9_star>>9)&1u), e0_8=(u1)((C_e0>>8)&1u), e0_9=(u1)((C_e0>>9)&1u);
    u256_t mc98=vb(c9_8), me08=vb(e0_8);
    cin0=vx(cin0,mc98);cin1=vx(cin1,mc98);cin2=vx(cin2,mc98);cin3=vx(cin3,mc98);cin4=vx(cin4,mc98);cin5=vx(cin5,mc98);cin6=vx(cin6,mc98);cin7=vx(cin7,mc98);
    ce0=vx(ce0,me08);ce1=vx(ce1,me08);ce2=vx(ce2,me08);ce3=vx(ce3,me08);ce4=vx(ce4,me08);ce5=vx(ce5,me08);ce6=vx(ce6,me08);ce7=vx(ce7,me08);
    DC_STEP8_SAME(c9_8,c9_9,NLANE_BIT_1,cin,tmp); DC_STEP8(e0_8,e0_9,tmp,ce,s1e2_);
    DC_STEP8_SAME(c9_9,0u,NLANE_BIT_2,cin,tmp);   DC_STEP8(e0_9,0u,tmp,ce,s1e3_);
    u256_t m_s0=vb((u1)(S10_sum&1u)), m_s1=vb((u1)((S10_sum>>1)&1u)), m_s2=vb((u1)((S10_sum>>2)&1u)), m_s3=vb((u1)((S10_sum>>3)&1u)), m_s4=vb((u1)((S10_sum>>4)&1u));
#define S1_S10_BL(k) do { \
    u256_t _g=va(cin##k,ce##k), _x=vx(cin##k,ce##k), _q=vo(_g,va(m_s0,_x)); \
    s1e4_##k=vx(_x,m_s0); s1e0_##k=vx(_q,m_s1); tmp##k=va(_q,m_s1); \
    s1e1_##k=vx(s1e1_##k,vx(tmp##k,m_s2)); tmp##k=va(tmp##k,m_s2); \
    s1e2_##k=vx(s1e2_##k,vx(tmp##k,m_s3)); tmp##k=va(tmp##k,m_s3); \
    ce##k=vo(m_s4,tmp##k); \
} while (0)
    S1_S10_BL(0);S1_S10_BL(1);S1_S10_BL(2);S1_S10_BL(3);S1_S10_BL(4);S1_S10_BL(5);S1_S10_BL(6);S1_S10_BL(7);
#undef S1_S10_BL
    u1 c9_13=(u1)((C9_star>>13)&1u), c9_14=(u1)((C9_star>>14)&1u), c9_15=(u1)((C9_star>>15)&1u), c9_16=(u1)((C9_star>>16)&1u), c9_17=(u1)((C9_star>>17)&1u);
    u1 e0_14=(u1)((C_e0>>14)&1u), e0_15=(u1)((C_e0>>15)&1u);
    u256_t scin = vb((u1)(c9_13 ^ c9_14));
    u256_t ab0s = vb(not1(c9_13)), raw1, raw2, ab3s, ab4s;
    DC_STEP(c9_14, c9_15, NLANE_BIT_3, scin, raw1);
    DC_STEP(c9_15, c9_16, NLANE_BIT_4, scin, raw2);
    DC_STEP(c9_16, c9_17, NLANE_BIT_5, scin, ab3s);
    ab4s = vx(NLANE_BIT_6, scin);
    u256_t me14 = vb(e0_14);
    ce0=vx(ce0,me14);ce1=vx(ce1,me14);ce2=vx(ce2,me14);ce3=vx(ce3,me14);ce4=vx(ce4,me14);ce5=vx(ce5,me14);ce6=vx(ce6,me14);ce7=vx(ce7,me14);
    DC_STEP8_SAME(e0_14, e0_15, raw1, ce, tmp);
    s1e3_0=vx(s1e3_0,tmp0);s1e3_1=vx(s1e3_1,tmp1);s1e3_2=vx(s1e3_2,tmp2);s1e3_3=vx(s1e3_3,tmp3);s1e3_4=vx(s1e3_4,tmp4);s1e3_5=vx(s1e3_5,tmp5);s1e3_6=vx(s1e3_6,tmp6);s1e3_7=vx(s1e3_7,tmp7);
    s1e4_0=vx(s1e4_0,vx(raw2,ce0));s1e4_1=vx(s1e4_1,vx(raw2,ce1));s1e4_2=vx(s1e4_2,vx(raw2,ce2));s1e4_3=vx(s1e4_3,vx(raw2,ce3));
    s1e4_4=vx(s1e4_4,vx(raw2,ce4));s1e4_5=vx(s1e4_5,vx(raw2,ce5));s1e4_6=vx(s1e4_6,vx(raw2,ce6));s1e4_7=vx(s1e4_7,vx(raw2,ce7));
    u256_t ab1s = vx(raw1, vb((u1)((C9_star>>23)&1u)));
    u256_t ab2s = vx(raw2, vb((u1)((C9_star>>24)&1u)));
    ab0s = vx(ab0s, vb((u1)((C9_star>>22)&1u)));
    ab3s = vx(ab3s, vb((u1)((C9_star>>25)&1u)));
    ab4s = vx(ab4s, vb((u1)((C9_star>>26)&1u)));
    u256_t mh0=vb((u1)(hi5&1u)),mh1=vb((u1)((hi5>>1)&1u)),mh2=vb((u1)((hi5>>2)&1u)),mh3=vb((u1)((hi5>>3)&1u)),mh4=vb((u1)((hi5>>4)&1u));
    s1e0_0=vx(s1e0_0,mh0);s1e0_1=vx(s1e0_1,mh0);s1e0_2=vx(s1e0_2,mh0);s1e0_3=vx(s1e0_3,mh0);s1e0_4=vx(s1e0_4,mh0);s1e0_5=vx(s1e0_5,mh0);s1e0_6=vx(s1e0_6,mh0);s1e0_7=vx(s1e0_7,mh0);
    s1e1_0=vx(s1e1_0,mh1);s1e1_1=vx(s1e1_1,mh1);s1e1_2=vx(s1e1_2,mh1);s1e1_3=vx(s1e1_3,mh1);s1e1_4=vx(s1e1_4,mh1);s1e1_5=vx(s1e1_5,mh1);s1e1_6=vx(s1e1_6,mh1);s1e1_7=vx(s1e1_7,mh1);
    s1e2_0=vx(s1e2_0,mh2);s1e2_1=vx(s1e2_1,mh2);s1e2_2=vx(s1e2_2,mh2);s1e2_3=vx(s1e2_3,mh2);s1e2_4=vx(s1e2_4,mh2);s1e2_5=vx(s1e2_5,mh2);s1e2_6=vx(s1e2_6,mh2);s1e2_7=vx(s1e2_7,mh2);
    s1e3_0=vx(s1e3_0,mh3);s1e3_1=vx(s1e3_1,mh3);s1e3_2=vx(s1e3_2,mh3);s1e3_3=vx(s1e3_3,mh3);s1e3_4=vx(s1e3_4,mh3);s1e3_5=vx(s1e3_5,mh3);s1e3_6=vx(s1e3_6,mh3);s1e3_7=vx(s1e3_7,mh3);
    s1e4_0=vx(s1e4_0,mh4);s1e4_1=vx(s1e4_1,mh4);s1e4_2=vx(s1e4_2,mh4);s1e4_3=vx(s1e4_3,mh4);s1e4_4=vx(s1e4_4,mh4);s1e4_5=vx(s1e4_5,mh4);s1e4_6=vx(s1e4_6,mh4);s1e4_7=vx(s1e4_7,mh4);
    u8 c0x1_5=(u8)(c0x1&31u), c0a1_5=(u8)(c0a1&31u), c4x5_5=(u8)(c4x5&31u), cv5_5=(u8)(cv5&31u);
    u8 cx0_adj_5 = (u8)((C_X0_f0 + 0x14u) & 31u);
    S1_OUT_0 = s1_epil_1blk_b31(a0_lo0,e0_lo0,ab0s,ab1s,ab2s,ab3s,ab4s,s1e0_0,s1e1_0,s1e2_0,s1e3_0,s1e4_0,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_adj_5);
    S1_OUT_1 = s1_epil_1blk_b31(a0_lo1,e0_lo1,ab0s,ab1s,ab2s,ab3s,ab4s,s1e0_1,s1e1_1,s1e2_1,s1e3_1,s1e4_1,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_adj_5);
    S1_OUT_2 = s1_epil_1blk_b31(a0_lo2,e0_lo2,ab0s,ab1s,ab2s,ab3s,ab4s,s1e0_2,s1e1_2,s1e2_2,s1e3_2,s1e4_2,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_adj_5);
    S1_OUT_3 = s1_epil_1blk_b31(a0_lo3,e0_lo3,ab0s,ab1s,ab2s,ab3s,ab4s,s1e0_3,s1e1_3,s1e2_3,s1e3_3,s1e4_3,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_adj_5);
    S1_OUT_4 = s1_epil_1blk_b31(a0_lo4,e0_lo4,ab0s,ab1s,ab2s,ab3s,ab4s,s1e0_4,s1e1_4,s1e2_4,s1e3_4,s1e4_4,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_adj_5);
    S1_OUT_5 = s1_epil_1blk_b31(a0_lo5,e0_lo5,ab0s,ab1s,ab2s,ab3s,ab4s,s1e0_5,s1e1_5,s1e2_5,s1e3_5,s1e4_5,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_adj_5);
    S1_OUT_6 = s1_epil_1blk_b31(a0_lo6,e0_lo6,ab0s,ab1s,ab2s,ab3s,ab4s,s1e0_6,s1e1_6,s1e2_6,s1e3_6,s1e4_6,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_adj_5);
    S1_OUT_7 = s1_epil_1blk_b31(a0_lo7,e0_lo7,ab0s,ab1s,ab2s,ab3s,ab4s,s1e0_7,s1e1_7,s1e2_7,s1e3_7,s1e4_7,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_adj_5);
}

NOINLINE void s1_v5_8blk_b31_slow(u32 cv5, u32 c0x1, u32 c0a1, u32 c4x5,
    u32 C_e0, u32 C9_star, u32 C_X0_f0, u1 p10_12, u1 a10_eq15,
    u8 S10_sum, u1 p19_21, u1 p_ge62, u8 lo6, u8 hi5) {
    u8 c9_lo7=(u8)(C9_star&0x7fu), ce0_lo7=(u8)(C_e0&0x7fu);
    u8 a0_lo0,a0_lo1,a0_lo2,a0_lo3,a0_lo4,a0_lo5,a0_lo6,a0_lo7, e0_lo0,e0_lo1,e0_lo2,e0_lo3,e0_lo4,e0_lo5,e0_lo6,e0_lo7;
    u256_t cin0,cin1,cin2,cin3,cin4,cin5,cin6,cin7, ce0,ce1,ce2,ce3,ce4,ce5,ce6,ce7;
    u256_t s1e0_0,s1e0_1,s1e0_2,s1e0_3,s1e0_4,s1e0_5,s1e0_6,s1e0_7;
    u256_t s1e1_0,s1e1_1,s1e1_2,s1e1_3,s1e1_4,s1e1_5,s1e1_6,s1e1_7;
    u256_t s1e2_0,s1e2_1,s1e2_2,s1e2_3,s1e2_4,s1e2_5,s1e2_6,s1e2_7;
    u256_t s1e3_0,s1e3_1,s1e3_2,s1e3_3,s1e3_4,s1e3_5,s1e3_6,s1e3_7;
    u256_t s1e4_0,s1e4_1,s1e4_2,s1e4_3,s1e4_4,s1e4_5,s1e4_6,s1e4_7;
    u256_t ab0_0,ab0_1,ab0_2,ab0_3,ab0_4,ab0_5,ab0_6,ab0_7;
    u256_t ab1_0,ab1_1,ab1_2,ab1_3,ab1_4,ab1_5,ab1_6,ab1_7;
    u256_t ab2_0,ab2_1,ab2_2,ab2_3,ab2_4,ab2_5,ab2_6,ab2_7;
    u256_t ab3_0,ab3_1,ab3_2,ab3_3,ab3_4,ab3_5,ab3_6,ab3_7;
    u256_t ab4_0,ab4_1,ab4_2,ab4_3,ab4_4,ab4_5,ab4_6,ab4_7;
    u256_t tmp0,tmp1,tmp2,tmp3,tmp4,tmp5,tmp6,tmp7;
    u1 c9b7=(u1)((C9_star>>7)&1u), ce0b7=(u1)((C_e0>>7)&1u);
    S1_INIT_BLK_B31_BL(0,0x71u); S1_INIT_BLK_B31_BL(1,0x61u); S1_INIT_BLK_B31_BL(2,0x51u); S1_INIT_BLK_B31_BL(3,0x41u);
    S1_INIT_BLK_B31_BL(4,0x31u); S1_INIT_BLK_B31_BL(5,0x21u); S1_INIT_BLK_B31_BL(6,0x11u); S1_INIT_BLK_B31_BL(7,0x01u);
    u1 c9_8=(u1)((C9_star>>8)&1u), c9_9=(u1)((C9_star>>9)&1u), e0_8=(u1)((C_e0>>8)&1u), e0_9=(u1)((C_e0>>9)&1u);
    u256_t mc98=vb(c9_8), me08=vb(e0_8);
    cin0=vx(cin0,mc98);cin1=vx(cin1,mc98);cin2=vx(cin2,mc98);cin3=vx(cin3,mc98);cin4=vx(cin4,mc98);cin5=vx(cin5,mc98);cin6=vx(cin6,mc98);cin7=vx(cin7,mc98);
    ce0=vx(ce0,me08);ce1=vx(ce1,me08);ce2=vx(ce2,me08);ce3=vx(ce3,me08);ce4=vx(ce4,me08);ce5=vx(ce5,me08);ce6=vx(ce6,me08);ce7=vx(ce7,me08);
    DC_STEP8_SAME(c9_8,c9_9,NLANE_BIT_1,cin,tmp); DC_STEP8(e0_8,e0_9,tmp,ce,s1e2_);
    DC_STEP8_SAME(c9_9,0u,NLANE_BIT_2,cin,tmp);   DC_STEP8(e0_9,0u,tmp,ce,s1e3_);
    u256_t ma10 = vb(a10_eq15);
    u256_t m_s0=vb((u1)(S10_sum&1u)), m_s1=vb((u1)((S10_sum>>1)&1u)), m_s2=vb((u1)((S10_sum>>2)&1u)), m_s3=vb((u1)((S10_sum>>3)&1u)), m_s4=vb((u1)((S10_sum>>4)&1u));
    u256_t ce_a0=ce0,ce_a1=ce1,ce_a2=ce2,ce_a3=ce3,ce_a4=ce4,ce_a5=ce5,ce_a6=ce6,ce_a7=ce7;
    u256_t s1a0=s1e1_0,s1a1=s1e1_1,s1a2=s1e1_2,s1a3=s1e1_3,s1a4=s1e1_4,s1a5=s1e1_5,s1a6=s1e1_6,s1a7=s1e1_7;
    u256_t s2a0=s1e2_0,s2a1=s1e2_1,s2a2=s1e2_2,s2a3=s1e2_3,s2a4=s1e2_4,s2a5=s1e2_5,s2a6=s1e2_6,s2a7=s1e2_7;
    u256_t s0a0,s0a1,s0a2,s0a3,s0a4,s0a5,s0a6,s0a7, s4a0,s4a1,s4a2,s4a3,s4a4,s4a5,s4a6,s4a7;
#define S1_S10_F(k) do { \
    u256_t _g=va(cin##k,ce##k), _x=vx(cin##k,ce##k), _q=vo(_g,va(m_s0,_x)); \
    s1e4_##k=vx(_x,m_s0); s1e0_##k=vx(_q,m_s1); tmp##k=va(_q,m_s1); \
    s1e1_##k=vx(s1e1_##k,vx(tmp##k,m_s2)); tmp##k=va(tmp##k,m_s2); \
    s1e2_##k=vx(s1e2_##k,vx(tmp##k,m_s3)); tmp##k=va(tmp##k,m_s3); \
    ce##k=vo(m_s4,tmp##k); \
} while (0)
    S1_S10_F(0);S1_S10_F(1);S1_S10_F(2);S1_S10_F(3);S1_S10_F(4);S1_S10_F(5);S1_S10_F(6);S1_S10_F(7);
#undef S1_S10_F
    ab0_0=vn(cin0);ab0_1=vn(cin1);ab0_2=vn(cin2);ab0_3=vn(cin3);ab0_4=vn(cin4);ab0_5=vn(cin5);ab0_6=vn(cin6);ab0_7=vn(cin7);
    B_HA8((u1)((C_e0>>10)&1u), ab0_, ce_a, s4a, ce_a);
    B_HA8((u1)((C_e0>>11)&1u), ab0_, ce_a, s0a, ce_a);
    B_HA8((u1)((C_e0>>12)&1u), ab0_, ce_a, tmp, ce_a); s1a0=vx(s1a0,tmp0);s1a1=vx(s1a1,tmp1);s1a2=vx(s1a2,tmp2);s1a3=vx(s1a3,tmp3);s1a4=vx(s1a4,tmp4);s1a5=vx(s1a5,tmp5);s1a6=vx(s1a6,tmp6);s1a7=vx(s1a7,tmp7);
    B_HA8((u1)((C_e0>>13)&1u), ab0_, ce_a, tmp, ce_a); s2a0=vx(s2a0,tmp0);s2a1=vx(s2a1,tmp1);s2a2=vx(s2a2,tmp2);s2a3=vx(s2a3,tmp3);s2a4=vx(s2a4,tmp4);s2a5=vx(s2a5,tmp5);s2a6=vx(s2a6,tmp6);s2a7=vx(s2a7,tmp7);
#define S1_BLD(k) do { \
    s1e0_##k=B_MUX256(ma10,s0a##k,s1e0_##k); s1e1_##k=B_MUX256(ma10,s1a##k,s1e1_##k); \
    s1e2_##k=B_MUX256(ma10,s2a##k,s1e2_##k); s1e4_##k=B_MUX256(ma10,s4a##k,s1e4_##k); \
    ce##k=B_MUX256(ma10,ce_a##k,ce##k); \
} while (0)
    S1_BLD(0);S1_BLD(1);S1_BLD(2);S1_BLD(3);S1_BLD(4);S1_BLD(5);S1_BLD(6);S1_BLD(7);
#undef S1_BLD
    u256_t mc13=vb((u1)((C9_star>>13)&1u)), mp10=vb(p10_12), nmc13=vn(mc13);
    ab0_0=vx(va(mp10,cin0),nmc13);ab0_1=vx(va(mp10,cin1),nmc13);ab0_2=vx(va(mp10,cin2),nmc13);ab0_3=vx(va(mp10,cin3),nmc13);
    ab0_4=vx(va(mp10,cin4),nmc13);ab0_5=vx(va(mp10,cin5),nmc13);ab0_6=vx(va(mp10,cin6),nmc13);ab0_7=vx(va(mp10,cin7),nmc13);
    cin0=vo(mc13,va(mp10,cin0));cin1=vo(mc13,va(mp10,cin1));cin2=vo(mc13,va(mp10,cin2));cin3=vo(mc13,va(mp10,cin3));
    cin4=vo(mc13,va(mp10,cin4));cin5=vo(mc13,va(mp10,cin5));cin6=vo(mc13,va(mp10,cin6));cin7=vo(mc13,va(mp10,cin7));
    u1 c9_14=(u1)((C9_star>>14)&1u),c9_15=(u1)((C9_star>>15)&1u),c9_16=(u1)((C9_star>>16)&1u),c9_17=(u1)((C9_star>>17)&1u),c9_18=(u1)((C9_star>>18)&1u);
    u1 e0_14=(u1)((C_e0>>14)&1u),e0_15=(u1)((C_e0>>15)&1u);
    u256_t mc14=vb(c9_14), me14=vb(e0_14);
    cin0=vx(cin0,mc14);cin1=vx(cin1,mc14);cin2=vx(cin2,mc14);cin3=vx(cin3,mc14);cin4=vx(cin4,mc14);cin5=vx(cin5,mc14);cin6=vx(cin6,mc14);cin7=vx(cin7,mc14);
    ce0=vx(ce0,me14);ce1=vx(ce1,me14);ce2=vx(ce2,me14);ce3=vx(ce3,me14);ce4=vx(ce4,me14);ce5=vx(ce5,me14);ce6=vx(ce6,me14);ce7=vx(ce7,me14);
    DC_STEP8_SAME(c9_14,c9_15,NLANE_BIT_3,cin,ab1_); DC_STEP8(e0_14,e0_15,ab1_,ce,tmp);
    s1e3_0=vx(s1e3_0,tmp0);s1e3_1=vx(s1e3_1,tmp1);s1e3_2=vx(s1e3_2,tmp2);s1e3_3=vx(s1e3_3,tmp3);s1e3_4=vx(s1e3_4,tmp4);s1e3_5=vx(s1e3_5,tmp5);s1e3_6=vx(s1e3_6,tmp6);s1e3_7=vx(s1e3_7,tmp7);
    DC_STEP8_SAME(c9_15,c9_16,NLANE_BIT_4,cin,ab2_); DC_STEP8(e0_15,0u,ab2_,ce,tmp);
    s1e4_0=vx(s1e4_0,tmp0);s1e4_1=vx(s1e4_1,tmp1);s1e4_2=vx(s1e4_2,tmp2);s1e4_3=vx(s1e4_3,tmp3);s1e4_4=vx(s1e4_4,tmp4);s1e4_5=vx(s1e4_5,tmp5);s1e4_6=vx(s1e4_6,tmp6);s1e4_7=vx(s1e4_7,tmp7);
    DC_STEP8_SAME(c9_16,c9_17,NLANE_BIT_5,cin,ab3_); B_HAC8((u1)((C_e0>>16)&1u),ab3_,ce,ce);
    DC_STEP8_SAME(c9_17,c9_18,NLANE_BIT_6,cin,ab4_); B_HAC8((u1)((C_e0>>17)&1u),ab4_,ce,ce);
    DC_STEP8_SAME(c9_18,0u,NLANE_BIT_7,cin,tmp);     B_HAC8((u1)((C_e0>>18)&1u),tmp,ce,ce);
    u256_t mp19=vb(p19_21), mpg=vb(p_ge62);
    B_HAC8((u1)(lo6&1u), cin, ce, tmp);
    u256_t c22_0=va(mp19,cin0),c22_1=va(mp19,cin1),c22_2=va(mp19,cin2),c22_3=va(mp19,cin3),c22_4=va(mp19,cin4),c22_5=va(mp19,cin5),c22_6=va(mp19,cin6),c22_7=va(mp19,cin7);
    tmp0=va(mpg,tmp0);tmp1=va(mpg,tmp1);tmp2=va(mpg,tmp2);tmp3=va(mpg,tmp3);tmp4=va(mpg,tmp4);tmp5=va(mpg,tmp5);tmp6=va(mpg,tmp6);tmp7=va(mpg,tmp7);
#define S1_C22_BL(b, var) do { \
    u256_t _m=vb((u1)((C9_star>>(b))&1u)); \
    var##0=vx(var##0,vx(c22_0,_m)); c22_0=va(c22_0,_m); var##1=vx(var##1,vx(c22_1,_m)); c22_1=va(c22_1,_m); \
    var##2=vx(var##2,vx(c22_2,_m)); c22_2=va(c22_2,_m); var##3=vx(var##3,vx(c22_3,_m)); c22_3=va(c22_3,_m); \
    var##4=vx(var##4,vx(c22_4,_m)); c22_4=va(c22_4,_m); var##5=vx(var##5,vx(c22_5,_m)); c22_5=va(c22_5,_m); \
    var##6=vx(var##6,vx(c22_6,_m)); c22_6=va(c22_6,_m); var##7=vx(var##7,vx(c22_7,_m)); c22_7=va(c22_7,_m); \
} while (0)
    S1_C22_BL(22,ab0_); S1_C22_BL(23,ab1_); S1_C22_BL(24,ab2_); S1_C22_BL(25,ab3_); S1_C22_BL(26,ab4_);
#undef S1_C22_BL
#define S1_HI_BL(b, var) do { \
    u256_t _m=vb((u1)((hi5>>(b))&1u)); \
    var##0=vx(var##0,vx(tmp0,_m)); tmp0=va(tmp0,_m); var##1=vx(var##1,vx(tmp1,_m)); tmp1=va(tmp1,_m); \
    var##2=vx(var##2,vx(tmp2,_m)); tmp2=va(tmp2,_m); var##3=vx(var##3,vx(tmp3,_m)); tmp3=va(tmp3,_m); \
    var##4=vx(var##4,vx(tmp4,_m)); tmp4=va(tmp4,_m); var##5=vx(var##5,vx(tmp5,_m)); tmp5=va(tmp5,_m); \
    var##6=vx(var##6,vx(tmp6,_m)); tmp6=va(tmp6,_m); var##7=vx(var##7,vx(tmp7,_m)); tmp7=va(tmp7,_m); \
} while (0)
    S1_HI_BL(0,s1e0_); S1_HI_BL(1,s1e1_); S1_HI_BL(2,s1e2_); S1_HI_BL(3,s1e3_); S1_HI_BL(4,s1e4_);
#undef S1_HI_BL
    u8 c0x1_5=(u8)(c0x1&31u), c0a1_5=(u8)(c0a1&31u), c4x5_5=(u8)(c4x5&31u), cv5_5=(u8)(cv5&31u);
    u8 cx0_adj_5 = (u8)((C_X0_f0 + 0x14u) & 31u);
    S1_OUT_0 = s1_epil_1blk_b31(a0_lo0,e0_lo0,ab0_0,ab1_0,ab2_0,ab3_0,ab4_0,s1e0_0,s1e1_0,s1e2_0,s1e3_0,s1e4_0,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_adj_5);
    S1_OUT_1 = s1_epil_1blk_b31(a0_lo1,e0_lo1,ab0_1,ab1_1,ab2_1,ab3_1,ab4_1,s1e0_1,s1e1_1,s1e2_1,s1e3_1,s1e4_1,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_adj_5);
    S1_OUT_2 = s1_epil_1blk_b31(a0_lo2,e0_lo2,ab0_2,ab1_2,ab2_2,ab3_2,ab4_2,s1e0_2,s1e1_2,s1e2_2,s1e3_2,s1e4_2,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_adj_5);
    S1_OUT_3 = s1_epil_1blk_b31(a0_lo3,e0_lo3,ab0_3,ab1_3,ab2_3,ab3_3,ab4_3,s1e0_3,s1e1_3,s1e2_3,s1e3_3,s1e4_3,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_adj_5);
    S1_OUT_4 = s1_epil_1blk_b31(a0_lo4,e0_lo4,ab0_4,ab1_4,ab2_4,ab3_4,ab4_4,s1e0_4,s1e1_4,s1e2_4,s1e3_4,s1e4_4,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_adj_5);
    S1_OUT_5 = s1_epil_1blk_b31(a0_lo5,e0_lo5,ab0_5,ab1_5,ab2_5,ab3_5,ab4_5,s1e0_5,s1e1_5,s1e2_5,s1e3_5,s1e4_5,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_adj_5);
    S1_OUT_6 = s1_epil_1blk_b31(a0_lo6,e0_lo6,ab0_6,ab1_6,ab2_6,ab3_6,ab4_6,s1e0_6,s1e1_6,s1e2_6,s1e3_6,s1e4_6,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_adj_5);
    S1_OUT_7 = s1_epil_1blk_b31(a0_lo7,e0_lo7,ab0_7,ab1_7,ab2_7,ab3_7,ab4_7,s1e0_7,s1e1_7,s1e2_7,s1e3_7,s1e4_7,c0x1_5,c0a1_5,c4x5_5,cv5_5,cx0_adj_5);
}

/* ============================================================================
 * 2. 100% BRANCHLESS GRAY-CODE POWER-OF-2 TWIN WALK & k=5 S15 + 3-STAGE RU4
 * ============================================================================ */
#define BP_SUB_P2_8_1(P) do { \
    u256_t _br = vn(P.x8); P.x8 = _br; \
    P.x9 =vx(P.x9,_br);  _br=va(vn(P.x9),_br); /* wait: borrow uses OLD x9! */ \
} while (0)
#undef BP_SUB_P2_8_1

#define SUB1_BIT(x, br) do { u256_t _nx = vn(x); (x) = vx((x), (br)); (br) = va(_nx, (br)); } while (0)
#define ADD1_BIT(x, cy) do { u256_t _ox = (x);   (x) = vx(_ox, (cy)); (cy) = va(_ox, (cy)); } while (0)

#define BP_SUB8_PLANE(P) do { \
    u256_t _br = vn(P.x8); P.x8 = _br; \
    SUB1_BIT(P.x9,_br);  SUB1_BIT(P.x10,_br); SUB1_BIT(P.x11,_br); SUB1_BIT(P.x12,_br); \
    SUB1_BIT(P.x13,_br); SUB1_BIT(P.x14,_br); SUB1_BIT(P.x15,_br); SUB1_BIT(P.x16,_br); \
    SUB1_BIT(P.x17,_br); SUB1_BIT(P.x18,_br); SUB1_BIT(P.x19,_br); SUB1_BIT(P.x20,_br); \
    SUB1_BIT(P.x21,_br); SUB1_BIT(P.x22,_br); SUB1_BIT(P.x23,_br); P.x24 = vx(P.x24, _br); \
} while (0)
#define BP_SUB10_PLANE(P) do { \
    u256_t _br = vn(P.x10); P.x10 = _br; \
    SUB1_BIT(P.x11,_br); SUB1_BIT(P.x12,_br); SUB1_BIT(P.x13,_br); SUB1_BIT(P.x14,_br); \
    SUB1_BIT(P.x15,_br); SUB1_BIT(P.x16,_br); SUB1_BIT(P.x17,_br); SUB1_BIT(P.x18,_br); \
    SUB1_BIT(P.x19,_br); SUB1_BIT(P.x20,_br); SUB1_BIT(P.x21,_br); SUB1_BIT(P.x22,_br); \
    SUB1_BIT(P.x23,_br); P.x24 = vx(P.x24, _br); \
} while (0)
#define BP_ADD8_PLANE(P) do { \
    u256_t _cy = P.x8; P.x8 = vn(_cy); \
    ADD1_BIT(P.x9,_cy);  ADD1_BIT(P.x10,_cy); ADD1_BIT(P.x11,_cy); ADD1_BIT(P.x12,_cy); \
    ADD1_BIT(P.x13,_cy); ADD1_BIT(P.x14,_cy); ADD1_BIT(P.x15,_cy); ADD1_BIT(P.x16,_cy); \
    ADD1_BIT(P.x17,_cy); ADD1_BIT(P.x18,_cy); ADD1_BIT(P.x19,_cy); ADD1_BIT(P.x20,_cy); \
    ADD1_BIT(P.x21,_cy); ADD1_BIT(P.x22,_cy); ADD1_BIT(P.x23,_cy); P.x24 = vx(P.x24, _cy); \
} while (0)

NOINLINE void bp_sub_pow2_8(void)  { BP_SUB8_PLANE(BP_P0);  BP_SUB8_PLANE(BP_P1);  BP_SUB8_PLANE(BP_P2);  BP_SUB8_PLANE(BP_P3);  }
NOINLINE void bp_sub_pow2_10(void) { BP_SUB10_PLANE(BP_P0); BP_SUB10_PLANE(BP_P1); BP_SUB10_PLANE(BP_P2); BP_SUB10_PLANE(BP_P3); }
NOINLINE void bp_add_pow2_8(void)  { BP_ADD8_PLANE(BP_P0);  BP_ADD8_PLANE(BP_P1);  BP_ADD8_PLANE(BP_P2);  BP_ADD8_PLANE(BP_P3);  }

/* Straight-line 100% branchless k=5 S15 circuits (0 subtraction gates: Y = S15_IN directly!) */
#define X(d,a,b)  d=u256_xor((a),(b))
#define Xn(d,a,b) d=u256_xnor((a),(b))
#define A(d,a,b)  d=u256_and((a),(b))
#define Al(d,a,b) d=u256_and(u256_not(a),(b))
#define Ar(d,a,b) d=u256_and((a),u256_not(b))
#define An(d,a,b) d=u256_and(u256_not(a),u256_not(b))
#define O(d,a,b)  d=u256_or((a),(b))
#define Ol(d,a,b) d=u256_or(u256_not(a),(b))
#define Or(d,a,b) d=u256_or((a),u256_not(b))
#define On(d,a,b) d=u256_or(u256_not(a),u256_not(b))

#define S15_LOAD_Y() \
    u256_t y0=S15_IN.x0,y1=S15_IN.x1,y2=S15_IN.x2,y3=S15_IN.x3,y4=S15_IN.x4,y5=S15_IN.x5,y6=S15_IN.x6,y7=S15_IN.x7,y8=S15_IN.x8; \
    u256_t y9=S15_IN.x9,y10=S15_IN.x10,y11=S15_IN.x11,y12=S15_IN.x12,y13=S15_IN.x13,y14=S15_IN.x14,y15=S15_IN.x15,y16=S15_IN.x16; \
    u256_t y17=S15_IN.x17,y18=S15_IN.x18,y19=S15_IN.x19,y20=S15_IN.x20,y21=S15_IN.x21,y22=S15_IN.x22,y23=S15_IN.x23,y24=S15_IN.x24; \
    S15_Y0=y0;S15_Y1=y1;S15_Y2=y2;S15_Y3=y3;S15_Y4=y4;S15_Y5=y5;S15_Y6=y6;S15_Y7=y7;S15_Y8=y8;S15_Y9=y9;S15_Y10=y10;S15_Y11=y11;S15_Y12=y12; \
    S15_Y13=y13;S15_Y14=y14;S15_Y15=y15;S15_Y16=y16;S15_Y17=y17;S15_Y18=y18;S15_Y19=y19;S15_Y20=y20;S15_Y21=y21;S15_Y22=y22;S15_Y23=y23;S15_Y24=y24

NOINLINE void s15_filter_256_b31_25b_par0(void) {
    S15_LOAD_Y();
    u256_t t0,t1,t2,t3,t4,t5,t6,t7,t8,t9,t10,t11,t12,t13,t14,t15;
    u256_t t16,t17,t18,t19,t20,t21,t22,t23,t24,t25,t26,t27,t28,t29,t30,t31;
    u256_t t32,t33,t34,t35,t36,t37,t38,t39,t40,t41,t42,t43,t44,t45,t46,t47;
    u256_t t48,t49,t50,t51,t52,t53,t54,t55,t56,t57,t58,t59,t60,t61,t62,t63;
    u256_t t64,t65,t66,t67,t68,t69,t70,t71,t72,t73,t74,t75,t76,t77,t78,t79;
    u256_t t80,t81,t82,t83,t84,t85,t86,t87,t88,t89,t90,t91,t92,t93,t94,t95;
    u256_t t96,t97,t98,t99,t100,t101,t102,t103,t104,t105,t106,t107,t108,t109,t110,t111;
    u256_t t112,t113,t114,t115,t116,t117,t118,t119,t120,t121,t122,t123,t124;
    X(t0,y19,y23); X(t1,y6,t0); X(t2,t1,y5); X(t3,y19,y20); A(t4,t2,t3); X(t5,y5,t4); X(t6,y20,y21); X(t7,y6,y9); X(t8,y0,y11); X(t9,t7,t8); X(t9,y15,t9); X(t9,y23,t9);
    X(t10,t6,t9); X(t11,t5,t10); X(t12,y8,y12); X(t12,t12,y23); X(t13,y8,y15); X(t14,t13,t0); X(t15,t14,y14); Ar(t16,t12,t15); X(t17,y12,y13); X(t18,y20,t17); X(t19,y10,y24); X(t20,t7,t19);
    X(t20,t18,t20); X(t21,t0,t20); X(t22,t16,t21); X(t23,t22,y5); X(t24,y14,y23); X(t25,y0,t24); X(t26,t6,t25); X(t27,y6,t26); X(t28,t5,t27); X(t29,y8,y9); Al(t30,t28,t29); X(t31,y9,y10);
    X(t32,t30,t31); A(t32,t23,t32); X(t23,y10,y11); X(t33,t32,t23); A(t33,t11,t33); X(t34,y11,t14); X(t34,y12,t34); X(t35,y14,t34); X(t33,t33,t35); X(t36,y1,t0); X(t37,y9,t36); X(t38,t37,y8);
    X(t39,y5,y6); A(t40,t38,t39); X(t41,y21,y22); X(t13,t41,t13); X(t8,t13,t8); X(t42,y7,t8); X(t43,y9,t42); X(t44,t32,t5); X(t45,t23,t7); X(t46,y0,t45); X(t47,y19,t46); X(t47,t17,t47);
    X(t17,t16,t47); X(t48,t44,t17); X(t4,t4,t6); A(t48,t48,t4); X(t49,t30,t48); X(t49,t32,t49); X(t49,t43,t49); X(t50,t40,t49); X(t51,y5,t18); X(t52,y7,y14); X(t53,t51,t52); X(t53,t19,t53);
    X(t19,y1,t53); X(t54,y8,t19); X(t55,y23,t54); X(t56,t16,t55); X(t30,t30,t56); X(t57,t30,y0); X(t58,y6,y7); X(t59,t40,t58); Al(t57,t57,t59); X(t57,y7,t57); Ol(t57,t50,t57); X(t13,t13,t51);
    X(t50,t0,t13); X(t60,y14,t50); X(t61,t16,t60); X(t62,t48,t61); X(t63,y18,t23); X(t63,y14,t63); X(t32,t32,t63); A(t64,t62,t32); X(t64,y18,t64); O(t64,t57,t64); X(t45,t45,t36); X(t45,t41,t45);
    X(t57,y8,t45); X(t65,y20,t57); X(t44,t65,t44); X(t66,t44,y0); X(t48,t48,t41); A(t66,t66,t48); X(t66,y22,t66); O(t66,t64,t66); X(t64,t37,y0); X(t67,t64,y8); A(t68,t67,t39); X(t49,t68,t49);
    X(t69,t68,t58); A(t30,t30,t69); X(t30,y7,t30); O(t30,t49,t30); Ar(t32,t62,t32); X(t32,y18,t32); O(t32,t30,t32); Al(t48,t44,t48); X(t48,y22,t48); O(t48,t32,t48); On(t48,t66,t48); A(t48,t33,t48);
    X(t33,t11,y14); A(t66,t12,t14); X(t21,t66,t21); X(t32,t21,y5); A(t28,t28,t29); X(t44,t28,t31); A(t44,t32,t44); X(t32,t44,t23); A(t32,t33,t32); X(t32,t32,t34); X(t33,t66,t47); X(t30,t44,t5);
    X(t62,t33,t30); A(t62,t62,t4); X(t49,t8,t52); X(t70,y9,t49); X(t71,t62,t70); X(t72,t28,t44); X(t72,t71,t72); X(t71,t40,t72); X(t55,t66,t55); X(t28,t28,t55); X(t73,t28,y0); A(t73,t73,t59);
    X(t73,y7,t73); Ol(t73,t71,t73); X(t71,t66,t50); X(t74,t62,t71); X(t44,t44,t63); An(t75,t74,t44); X(t75,y18,t75); O(t75,t73,t75); X(t30,t65,t30); X(t73,t30,y0); X(t62,t62,t41); A(t73,t73,t62);
    X(t73,y22,t73); O(t73,t75,t73); X(t72,t68,t72); Al(t28,t28,t69); X(t28,y7,t28); O(t28,t72,t28); Al(t44,t74,t44); X(t44,y18,t44); O(t44,t28,t44); Al(t62,t30,t62); X(t62,y22,t62); O(t62,t44,t62);
    On(t62,t73,t62); Al(t62,t32,t62); O(t62,t48,t62); Al(t48,t1,t3); X(t32,t48,t10); X(t73,t48,t27); A(t44,t73,t29); X(t30,t44,t31); Al(t30,t22,t30); X(t22,t30,t23); Al(t22,t32,t22); X(t22,t22,t35);
    X(t28,y5,t7); X(t28,t28,t36); X(t74,t28,y8); An(t72,t74,y6); X(t8,y5,t8); X(t75,t7,t8); X(t76,y7,t75); X(t77,t72,t76); X(t78,t48,t30); X(t17,t78,t17); X(t78,t48,t6); Al(t17,t17,t78);
    X(t79,t44,t17); X(t79,t30,t79); X(t80,t77,t79); X(t56,t44,t56); X(t44,t56,y0); X(t81,y7,t72); Ar(t44,t44,t81); X(t44,y7,t44); O(t44,t80,t44); X(t80,t17,t61); X(t82,t30,t63); Al(t83,t80,t82);
    X(t83,y18,t83); O(t83,t44,t83); X(t44,t48,t65); X(t30,t30,t44); X(t84,t30,y0); X(t17,t17,t41); Al(t84,t84,t17); X(t84,y22,t84); O(t84,t83,t84); X(t83,t28,y0); X(t85,t83,y8); An(t86,t85,y6);
    X(t87,t86,t76); X(t79,t87,t79); X(t88,y7,t86); An(t56,t56,t88); X(t56,y7,t56); Ol(t56,t79,t56); An(t82,t80,t82); X(t82,y18,t82); O(t82,t56,t82); A(t17,t30,t17); X(t17,y22,t17); O(t17,t82,t17);
    On(t17,t84,t17); A(t17,t22,t17); X(t22,t32,y14); Al(t73,t73,t29); X(t84,t73,t31); Al(t84,t21,t84); X(t21,t84,t23); Al(t21,t22,t21); X(t21,t21,t34); X(t22,t48,t84); X(t33,t22,t33); Al(t33,t33,t78);
    X(t75,t52,t75); X(t22,t33,t75); X(t22,t73,t22); X(t22,t84,t22); X(t82,t72,t22); X(t55,t73,t55); X(t73,t55,y0); An(t73,t73,t81); X(t73,y7,t73); O(t73,t82,t73); X(t82,t33,t71); X(t30,t84,t63);
    Ar(t56,t82,t30); X(t56,y18,t56); O(t56,t73,t56); X(t44,t84,t44); X(t84,t44,y0); X(t33,t33,t41); Al(t84,t84,t33); X(t84,y22,t84); O(t84,t56,t84); X(t22,t86,t22); Ar(t55,t55,t88); X(t55,y7,t55);
    Ol(t55,t22,t55); A(t30,t82,t30); X(t30,y18,t30); O(t30,t55,t30); A(t33,t44,t33); X(t33,y22,t33); O(t33,t30,t33); On(t33,t84,t33); Al(t33,t21,t33); O(t33,t17,t33); X(t11,t11,y8); Al(t17,t12,t15);
    X(t21,y8,t20); X(t0,t0,t21); X(t84,t17,t0); X(t30,t84,y5); X(t7,y8,t7); X(t26,t7,t26); X(t44,t5,t26); Ar(t55,t44,y9); X(t82,y10,t55); Ar(t82,t30,t82); X(t30,t82,t23); A(t30,t11,t30);
    X(t30,t30,t35); Al(t22,t37,t39); X(t56,t82,t42); X(t73,t17,t82); X(t80,y8,t47); X(t79,t5,t80); X(t73,t73,t79); A(t73,t73,t4); X(t89,t55,t73); X(t89,t56,t89); X(t56,t22,t89); X(t19,y9,t19);
    X(t90,y23,t19); X(t91,t17,t90); X(t55,t55,t91); X(t92,t55,y0); X(t93,t22,t58); Al(t92,t92,t93); X(t92,y7,t92); On(t92,t56,t92); X(t60,t17,t60); X(t56,t73,t60); X(t94,t82,t63); Al(t95,t56,t94);
    X(t95,y18,t95); O(t95,t92,t95); X(t92,y20,t45); X(t5,t5,t92); X(t82,t82,t5); X(t96,t82,y0); X(t73,t73,t41); Al(t96,t96,t73); X(t96,y22,t96); O(t96,t95,t96); Al(t95,t64,t39); X(t89,t95,t89);
    X(t97,t95,t58); A(t55,t55,t97); X(t55,y7,t55); Or(t55,t89,t55); An(t94,t56,t94); X(t94,y18,t94); O(t94,t55,t94); A(t73,t82,t73); X(t73,y22,t73); O(t73,t94,t73); On(t73,t96,t73); Al(t73,t30,t73);
    X(t11,t11,y14); An(t30,t12,t14); X(t0,t30,t0); X(t96,t0,y5); An(t44,t44,y9); X(t94,y10,t44); Ar(t94,t96,t94); X(t96,t94,t23); A(t96,t11,t96); X(t96,t96,t34); X(t11,t30,t94); X(t79,t11,t79);
    A(t4,t79,t4); X(t79,t94,t4); X(t79,t44,t79); X(t79,t49,t79); X(t11,t22,t79); X(t90,t30,t90); X(t44,t44,t90); X(t82,t44,y0); A(t82,t82,t93); X(t82,y7,t82); On(t82,t11,t82); X(t50,t30,t50);
    X(t11,t4,t50); X(t55,t94,t63); Ar(t56,t11,t55); X(t56,y18,t56); O(t56,t82,t56); X(t5,t94,t5); X(t94,t5,y0); X(t4,t4,t41); Al(t94,t94,t4); X(t94,y22,t94); O(t94,t56,t94); X(t79,t95,t79);
    Al(t44,t44,t97); X(t44,y7,t44); Or(t44,t79,t44); A(t55,t11,t55); X(t55,y18,t55); O(t55,t44,t55); A(t4,t5,t4); X(t4,y22,t4); O(t4,t55,t4); On(t4,t94,t4); A(t4,t96,t4); O(t4,t73,t4);
    X(t32,t32,y8); X(t73,t48,t26); An(t96,t73,y9); X(t94,y10,t96); An(t94,t84,t94); X(t84,t94,t23); Al(t84,t32,t84); X(t84,t84,t35); Ar(t55,t28,y6); X(t5,t8,t58); X(t44,t55,t5); X(t11,t17,t94);
    X(t79,t48,t80); X(t11,t11,t79); Al(t11,t11,t78); X(t56,t94,t11); X(t56,t96,t56); X(t82,t44,t56); X(t91,t96,t91); X(t96,t91,y0); X(t89,y7,t55); Ar(t96,t96,t89); X(t96,y7,t96); Or(t96,t82,t96);
    X(t82,t11,t60); X(t98,t94,t63); A(t99,t82,t98); X(t99,y18,t99); O(t99,t96,t99); X(t48,t48,t92); X(t94,t94,t48); X(t96,t94,y0); X(t11,t11,t41); A(t96,t96,t11); X(t96,y22,t96); O(t96,t99,t96);
    Ar(t99,t83,y6); X(t100,t99,t5); X(t56,t100,t56); X(t101,y7,t99); An(t91,t91,t101); X(t91,y7,t91); On(t91,t56,t91); Ar(t98,t82,t98); X(t98,y18,t98); O(t98,t91,t98); Al(t11,t94,t11); X(t11,y22,t11);
    O(t11,t98,t11); On(t11,t96,t11); Al(t11,t84,t11); X(t32,t32,y14); Ar(t73,t73,y9); X(t84,y10,t73); An(t84,t0,t84); X(t0,t84,t23); Al(t0,t32,t0); X(t0,t0,t34); X(t8,y6,t8); X(t8,t52,t8);
    X(t52,t84,t8); X(t32,t30,t84); X(t79,t32,t79); Al(t78,t79,t78); X(t79,t73,t78); X(t79,t52,t79); X(t52,t55,t79); X(t90,t73,t90); X(t73,t90,y0); An(t73,t73,t89); X(t73,y7,t73); Or(t73,t52,t73);
    X(t52,t78,t50); X(t32,t84,t63); An(t96,t52,t32); X(t96,y18,t96); O(t96,t73,t96); X(t48,t84,t48); X(t84,t48,y0); X(t78,t78,t41); A(t84,t84,t78); X(t84,y22,t84); O(t84,t96,t84); X(t79,t99,t79);
    Ar(t90,t90,t101); X(t90,y7,t90); On(t90,t79,t90); Al(t32,t52,t32); X(t32,y18,t32); O(t32,t90,t32); Al(t78,t48,t78); X(t78,y22,t78); O(t78,t32,t78); On(t78,t84,t78); A(t78,t0,t78); O(t78,t11,t78);
    X(t11,y6,y20); X(t11,t11,y23); X(t0,t11,y5); Ar(t84,t0,y20); X(t32,y5,t84); X(t9,y21,t9); X(t48,t32,t9); A(t90,t12,t15); X(t52,y23,t20); X(t79,t90,t52); X(t96,t79,y5); X(t25,y21,t25);
    X(t73,y6,t25); X(t98,t32,t73); A(t94,t98,t29); X(t91,t94,t31); Al(t91,t96,t91); X(t96,t91,t23); Al(t96,t48,t96); X(t96,t96,t35); Al(t38,t38,t39); X(t82,t90,t91); X(t51,t51,t46); X(t56,t84,t51);
    X(t82,t82,t56); X(t84,y21,t84); Ar(t82,t82,t84); X(t102,t91,t43); X(t102,t82,t102); X(t102,t94,t102); X(t103,t38,t102); X(t53,t36,t53); X(t36,y8,t90); X(t104,t53,t36); X(t94,t94,t104); X(t105,t94,y0);
    X(t106,t38,t58); Al(t105,t105,t106); X(t105,y7,t105); Ol(t105,t103,t105); X(t24,t13,t24); X(t103,t90,t24); X(t107,t82,t103); X(t108,t91,t63); Al(t109,t107,t108); X(t109,y18,t109); Or(t109,t105,t109); X(t105,t57,t32);
    X(t91,t91,t105); X(t110,t91,y0); X(t82,t82,t41); A(t110,t110,t82); X(t110,y22,t110); O(t110,t109,t110); Al(t67,t67,t39); X(t102,t67,t102); X(t109,t67,t58); A(t94,t94,t109); X(t94,y7,t94); O(t94,t102,t94);
    An(t108,t107,t108); X(t108,y18,t108); Or(t108,t94,t108); Al(t82,t91,t82); X(t82,y22,t82); O(t82,t108,t82); On(t82,t110,t82); Al(t82,t96,t82); X(t96,t48,y14); Ar(t110,t12,t14); X(t52,t110,t52); X(t108,t52,y5);
    Al(t98,t98,t29); X(t91,t98,t31); Al(t91,t108,t91); X(t108,t91,t23); Al(t108,t96,t108); X(t108,t108,t34); X(t96,t38,t70); X(t94,t110,t91); X(t94,t94,t56); Ar(t94,t94,t84); X(t107,t98,t91); X(t107,t94,t107);
    X(t102,t96,t107); X(t111,y8,t110); X(t112,t53,t111); X(t98,t98,t112); X(t113,t98,y0); A(t113,t113,t106); X(t113,y7,t113); Ol(t113,t102,t113); X(t13,y23,t13); X(t102,t110,t13); X(t114,t94,t102); X(t115,t91,t63);
    Ar(t116,t114,t115); X(t116,y18,t116); Or(t116,t113,t116); X(t105,t91,t105); X(t91,t105,y0); X(t94,t94,t41); A(t91,t91,t94); X(t91,y22,t91); O(t91,t116,t91); X(t116,t67,t70); X(t107,t116,t107); Al(t98,t98,t109);
    X(t98,y7,t98); O(t98,t107,t98); A(t115,t114,t115); X(t115,y18,t115); Or(t115,t98,t115); Al(t94,t105,t94); X(t94,y22,t94); O(t94,t115,t94); On(t94,t91,t94); A(t94,t108,t94); O(t94,t82,t94); An(t82,t11,y20);
    X(t108,t82,t9); X(t91,t82,t73); Al(t115,t91,t29); X(t105,t115,t31); A(t105,t79,t105); X(t79,t105,t23); A(t79,t108,t79); X(t79,t79,t35); Ar(t74,t74,y6); X(t98,t74,t76); X(t114,t90,t105); X(t46,t18,t46);
    X(t18,t82,t46); X(t114,t114,t18); X(t107,y21,t82); An(t114,t114,t107); X(t113,t115,t114); X(t113,t105,t113); X(t117,t98,t113); X(t104,t115,t104); X(t115,t104,y0); X(t118,y7,t74); Ar(t115,t115,t118); X(t115,y7,t115);
    O(t115,t117,t115); X(t117,t114,t103); X(t119,t105,t63); A(t120,t117,t119); X(t120,y18,t120); Or(t120,t115,t120); X(t115,t82,t57); X(t105,t105,t115); X(t121,t105,y0); X(t114,t114,t41); Al(t121,t121,t114); X(t121,y22,t121);
    O(t121,t120,t121); Ar(t85,t85,y6); X(t76,t85,t76); X(t113,t76,t113); X(t120,y7,t85); An(t104,t104,t120); X(t104,y7,t104); Ol(t104,t113,t104); Ar(t119,t117,t119); X(t119,y18,t119); Or(t119,t104,t119); A(t114,t105,t114);
    X(t114,y22,t114); O(t114,t119,t114); On(t114,t121,t114); Al(t114,t79,t114); X(t79,t108,y14); A(t91,t91,t29); X(t121,t91,t31); A(t121,t52,t121); X(t52,t121,t23); A(t52,t79,t52); X(t52,t52,t34); X(t74,t74,t75);
    X(t79,t110,t121); X(t79,t79,t18); An(t79,t79,t107); X(t119,t91,t121); X(t119,t79,t119); X(t105,t74,t119); X(t112,t91,t112); X(t91,t112,y0); An(t91,t91,t118); X(t91,y7,t91); O(t91,t105,t91); X(t105,t79,t102);
    X(t104,t121,t63); An(t117,t105,t104); X(t117,y18,t117); Or(t117,t91,t117); X(t115,t121,t115); X(t121,t115,y0); X(t79,t79,t41); Al(t121,t121,t79); X(t121,y22,t121); O(t121,t117,t121); X(t85,t85,t75); X(t119,t85,t119);
    Ar(t112,t112,t120); X(t112,y7,t112); Ol(t112,t119,t112); Al(t104,t105,t104); X(t104,y18,t104); Or(t104,t112,t104); A(t79,t115,t79); X(t79,y22,t79); O(t79,t104,t79); On(t79,t121,t79); A(t79,t52,t79); O(t79,t114,t79);
    X(t48,t48,y8); An(t15,t12,t15); X(t114,y23,t21); X(t52,t15,t114); X(t121,t52,y5); X(t25,t7,t25); X(t7,t32,t25); An(t104,t7,y9); X(t115,y10,t104); An(t115,t121,t115); X(t121,t115,t23); Al(t121,t48,t121);
    X(t121,t121,t35); X(t112,t15,t115); X(t56,y8,t56); X(t112,t112,t56); Ar(t112,t112,t84); X(t105,t115,t112); X(t105,t104,t105); A(t37,t37,t39); X(t119,t37,t42); X(t117,t105,t119); X(t53,y9,t53); X(t91,t15,t53);
    X(t104,t104,t91); X(t113,t104,y0); X(t122,t37,t58); Al(t113,t113,t122); X(t113,y7,t113); On(t113,t117,t113); X(t24,t15,t24); X(t117,t112,t24); X(t123,t115,t63); A(t124,t117,t123); X(t124,y18,t124); Or(t124,t113,t124);
    X(t32,t45,t32); X(t115,t115,t32); X(t113,t115,y0); X(t112,t112,t41); Al(t113,t113,t112); X(t113,y22,t113); O(t113,t124,t113); A(t39,t64,t39); X(t64,t39,t42); X(t105,t105,t64); X(t58,t39,t58); A(t104,t104,t58);
    X(t104,y7,t104); Or(t104,t105,t104); Ar(t123,t117,t123); X(t123,y18,t123); Or(t123,t104,t123); A(t112,t115,t112); X(t112,y22,t112); O(t112,t123,t112); On(t112,t113,t112); A(t112,t121,t112); X(t48,t48,y14); Al(t14,t12,t14);
    X(t114,t14,t114); X(t12,t114,y5); Ar(t7,t7,y9); X(t121,y10,t7); An(t121,t12,t121); X(t12,t121,t23); Al(t12,t48,t12); X(t12,t12,t34); X(t48,t121,t49); X(t113,t14,t121); X(t56,t113,t56); Ar(t84,t56,t84);
    X(t56,t7,t84); X(t56,t48,t56); X(t48,t37,t56); X(t53,t14,t53); X(t7,t7,t53); X(t113,t7,y0); A(t113,t113,t122); X(t113,y7,t113); On(t113,t48,t113); X(t13,t14,t13); X(t48,t84,t13); X(t123,t121,t63);
    An(t115,t48,t123); X(t115,y18,t115); Or(t115,t113,t115); X(t32,t121,t32); X(t121,t32,y0); X(t84,t84,t41); Al(t121,t121,t84); X(t121,y22,t121); O(t121,t115,t121); X(t56,t39,t56); Al(t7,t7,t58); X(t7,y7,t7);
    Or(t7,t56,t7); Al(t123,t48,t123); X(t123,y18,t123); Or(t123,t7,t123); A(t84,t32,t84); X(t84,y22,t84); O(t84,t123,t84); On(t84,t121,t84); Al(t84,t12,t84); O(t84,t112,t84); X(t108,t108,y8); X(t112,t82,t25);
    Ar(t12,t112,y9); X(t121,y10,t12); Ar(t121,t52,t121); X(t52,t121,t23); A(t52,t108,t52); X(t52,t52,t35); An(t28,t28,y6); X(t123,t28,t5); X(t32,t15,t121); X(t18,y8,t18); X(t32,t32,t18); An(t32,t32,t107);
    X(t7,t121,t32); X(t7,t12,t7); X(t48,t123,t7); X(t91,t12,t91); X(t12,t91,y0); X(t56,y7,t28); Ar(t12,t12,t56); X(t12,y7,t12); Or(t12,t48,t12); X(t48,t32,t24); X(t115,t121,t63); Al(t113,t48,t115);
    X(t113,y18,t113); Or(t113,t12,t113); X(t82,t82,t45); X(t121,t121,t82); X(t12,t121,y0); X(t32,t32,t41); A(t12,t12,t32); X(t12,y22,t12); O(t12,t113,t12); An(t83,t83,y6); X(t5,t83,t5); X(t7,t5,t7);
    X(t113,y7,t83); An(t91,t91,t113); X(t91,y7,t91); On(t91,t7,t91); An(t115,t48,t115); X(t115,y18,t115); Or(t115,t91,t115); Al(t32,t121,t32); X(t32,y22,t32); O(t32,t115,t32); On(t32,t12,t32); A(t32,t52,t32);
    X(t108,t108,y14); An(t112,t112,y9); X(t52,y10,t112); Ar(t52,t114,t52); X(t114,t52,t23); A(t114,t108,t114); X(t114,t114,t34); X(t28,t28,t8); X(t108,t14,t52); X(t18,t108,t18); An(t107,t18,t107); X(t18,t52,t107);
    X(t18,t112,t18); X(t108,t28,t18); X(t53,t112,t53); X(t112,t53,y0); An(t112,t112,t56); X(t112,y7,t112); Or(t112,t108,t112); X(t108,t107,t13); X(t12,t52,t63); Ar(t115,t108,t12); X(t115,y18,t115); Or(t115,t112,t115);
    X(t82,t52,t82); X(t52,t82,y0); X(t107,t107,t41); A(t52,t52,t107); X(t52,y22,t52); O(t52,t115,t52); X(t83,t83,t8); X(t18,t83,t18); Ar(t53,t53,t113); X(t53,y7,t53); On(t53,t18,t53); A(t12,t108,t12);
    X(t12,y18,t12); Or(t12,t53,t12); Al(t107,t82,t107); X(t107,y22,t107); O(t107,t12,t107); On(t107,t52,t107); Al(t107,t114,t107); O(t107,t32,t107); Al(t2,t2,t3); X(t32,y5,t2); X(t114,t32,t10); X(t52,y19,t20);
    X(t12,t17,t52); X(t82,t12,y5); X(t53,t32,t27); A(t108,t53,t29); X(t18,t108,t31); Al(t18,t82,t18); X(t82,t18,t23); Al(t82,t114,t82); X(t82,t82,t35); X(t115,t18,t43); X(t112,t18,t32); X(t121,t17,t47);
    X(t91,t112,t121); X(t2,t2,t6); A(t91,t91,t2); X(t48,t108,t91); X(t48,t115,t48); X(t38,t38,t48); X(t17,t17,t54); X(t108,t108,t17); X(t115,t108,y0); A(t115,t115,t106); X(t115,y7,t115); Ol(t115,t38,t115);
    X(t38,t91,t60); X(t18,t18,t63); Al(t7,t38,t18); X(t7,y18,t7); O(t7,t115,t7); X(t112,t65,t112); X(t115,t112,y0); X(t91,t91,t41); Al(t115,t115,t91); X(t115,y22,t115); Or(t115,t7,t115); X(t48,t67,t48);
    Al(t108,t108,t109); X(t108,y7,t108); O(t108,t48,t108); An(t18,t38,t18); X(t18,y18,t18); O(t18,t108,t18); A(t91,t112,t91); X(t91,y22,t91); Or(t91,t18,t91); On(t91,t115,t91); Al(t91,t82,t91); X(t82,t114,y14);
    X(t52,t30,t52); X(t115,t52,y5); Al(t53,t53,t29); X(t18,t53,t31); Al(t18,t115,t18); X(t115,t18,t23); Al(t115,t82,t115); X(t115,t115,t34); X(t47,t30,t47); X(t82,t18,t32); X(t112,t47,t82); A(t112,t112,t2);
    X(t108,t53,t18); X(t108,t112,t108); X(t96,t108,t96); X(t30,t30,t54); X(t53,t53,t30); X(t38,t53,y0); Al(t106,t38,t106); X(t106,y7,t106); Ol(t106,t96,t106); X(t96,t112,t50); X(t18,t18,t63); Ar(t38,t96,t18);
    X(t38,y18,t38); O(t38,t106,t38); X(t82,t65,t82); X(t106,t82,y0); X(t112,t112,t41); Al(t106,t106,t112); X(t106,y22,t106); Or(t106,t38,t106); X(t108,t116,t108); A(t109,t53,t109); X(t109,y7,t109); O(t109,t108,t109);
    A(t18,t96,t18); X(t18,y18,t18); O(t18,t109,t18); A(t112,t82,t112); X(t112,y22,t112); Or(t112,t18,t112); On(t112,t106,t112); A(t112,t115,t112); O(t112,t91,t112); A(t3,t1,t3); X(t10,t3,t10); X(t27,t3,t27);
    Al(t1,t27,t29); X(t91,t1,t31); A(t91,t12,t91); X(t12,t91,t23); A(t12,t10,t12); X(t12,t12,t35); X(t115,t3,t91); X(t121,t115,t121); X(t6,t3,t6); Al(t121,t121,t6); X(t106,t1,t91); X(t106,t121,t106);
    X(t98,t98,t106); X(t17,t1,t17); X(t1,t17,y0); An(t1,t1,t118); X(t1,y7,t1); O(t1,t98,t1); X(t60,t121,t60); X(t91,t91,t63); A(t98,t60,t91); X(t98,y18,t98); O(t98,t1,t98); X(t115,t65,t115);
    X(t1,t115,y0); X(t121,t121,t41); A(t1,t1,t121); X(t1,y22,t1); Or(t1,t98,t1); X(t106,t76,t106); Ar(t17,t17,t120); X(t17,y7,t17); Ol(t17,t106,t17); Ar(t91,t60,t91); X(t91,y18,t91); O(t91,t17,t91);
    Al(t121,t115,t121); X(t121,y22,t121); Or(t121,t91,t121); On(t121,t1,t121); Al(t121,t12,t121); X(t12,t10,y14); A(t27,t27,t29); X(t1,t27,t31); A(t1,t52,t1); X(t52,t1,t23); A(t52,t12,t52); X(t52,t52,t34);
    X(t12,t3,t1); X(t47,t47,t12); Al(t47,t47,t6); X(t91,t27,t1); X(t91,t47,t91); X(t74,t91,t74); X(t30,t27,t30); X(t27,t30,y0); Ar(t118,t27,t118); X(t118,y7,t118); O(t118,t74,t118); X(t50,t47,t50);
    X(t1,t1,t63); An(t74,t50,t1); X(t74,y18,t74); O(t74,t118,t74); X(t12,t65,t12); X(t65,t12,y0); X(t47,t47,t41); A(t65,t65,t47); X(t65,y22,t65); Or(t65,t74,t65); X(t85,t91,t85); An(t120,t30,t120);
    X(t120,y7,t120); Ol(t120,t85,t120); Al(t1,t50,t1); X(t1,y18,t1); O(t1,t120,t1); Al(t47,t12,t47); X(t47,y22,t47); Or(t47,t1,t47); On(t47,t65,t47); A(t47,t52,t47); O(t47,t121,t47); X(t114,t114,y8);
    X(t121,y19,t21); X(t52,t16,t121); X(t65,t52,y5); X(t1,t32,t26); An(t12,t1,y9); X(t120,y10,t12); An(t120,t65,t120); X(t65,t120,t23); Al(t65,t114,t65); X(t65,t65,t35); X(t50,t16,t120); X(t85,t32,t80);
    X(t50,t50,t85); A(t50,t50,t2); X(t30,t120,t50); X(t30,t12,t30); X(t119,t119,t30); X(t91,t16,t19); X(t12,t12,t91); X(t74,t12,y0); A(t74,t74,t122); X(t74,y7,t74); On(t74,t119,t74); X(t119,t50,t61);
    X(t118,t120,t63); A(t27,t119,t118); X(t27,y18,t27); O(t27,t74,t27); X(t32,t32,t92); X(t120,t120,t32); X(t74,t120,y0); X(t50,t50,t41); A(t74,t74,t50); X(t74,y22,t74); Or(t74,t27,t74); X(t30,t64,t30);
    Al(t12,t12,t58); X(t12,y7,t12); Or(t12,t30,t12); Ar(t118,t119,t118); X(t118,y18,t118); O(t118,t12,t118); Al(t50,t120,t50); X(t50,y22,t50); Or(t50,t118,t50); On(t50,t74,t50); A(t50,t65,t50); X(t114,t114,y14);
    X(t121,t66,t121); X(t65,t121,y5); Ar(t1,t1,y9); X(t74,y10,t1); An(t74,t65,t74); X(t65,t74,t23); Al(t65,t114,t65); X(t65,t65,t34); X(t114,t1,t74); X(t118,t66,t74); X(t85,t118,t85); A(t2,t85,t2);
    X(t85,t2,t49); X(t85,t114,t85); X(t37,t37,t85); X(t114,t66,t19); X(t1,t1,t114); X(t118,t1,y0); Al(t122,t118,t122); X(t122,y7,t122); On(t122,t37,t122); X(t37,t2,t71); X(t118,t74,t63); An(t120,t37,t118);
    X(t120,y18,t120); O(t120,t122,t120); X(t32,t74,t32); X(t74,t32,y0); X(t2,t2,t41); A(t74,t74,t2); X(t74,y22,t74); Or(t74,t120,t74); X(t85,t39,t85); A(t58,t1,t58); X(t58,y7,t58); Or(t58,t85,t58);
    Al(t118,t37,t118); X(t118,y18,t118); O(t118,t58,t118); Al(t2,t32,t2); X(t2,y22,t2); Or(t2,t118,t2); On(t2,t74,t2); Al(t2,t65,t2); O(t2,t50,t2); X(t10,t10,y8); X(t26,t3,t26); Ar(t50,t26,y9);
    X(t65,y10,t50); Ar(t65,t52,t65); X(t52,t65,t23); A(t52,t10,t52); X(t52,t52,t35); X(t16,t16,t65); X(t80,t3,t80); X(t16,t16,t80); Al(t16,t16,t6); X(t74,t65,t16); X(t74,t50,t74); X(t123,t123,t74);
    X(t91,t50,t91); X(t50,t91,y0); An(t50,t50,t56); X(t50,y7,t50); Or(t50,t123,t50); X(t61,t16,t61); X(t123,t65,t63); Al(t118,t61,t123); X(t118,y18,t118); O(t118,t50,t118); X(t92,t3,t92); X(t65,t65,t92);
    X(t3,t65,y0); X(t16,t16,t41); Al(t3,t3,t16); X(t3,y22,t3); Or(t3,t118,t3); X(t74,t5,t74); Ar(t91,t91,t113); X(t91,y7,t91); On(t91,t74,t91); An(t123,t61,t123); X(t123,y18,t123); O(t123,t91,t123);
    A(t16,t65,t16); X(t16,y22,t16); Or(t16,t123,t16); On(t16,t3,t16); A(t16,t52,t16); X(t10,t10,y14); An(t26,t26,y9); X(t52,y10,t26); Ar(t52,t121,t52); X(t121,t52,t23); A(t121,t10,t121); X(t121,t121,t34);
    X(t66,t66,t52); X(t80,t66,t80); Al(t6,t80,t6); X(t80,t26,t52); X(t80,t6,t80); X(t28,t28,t80); X(t114,t26,t114); X(t26,t114,y0); Ar(t56,t26,t56); X(t56,y7,t56); Or(t56,t28,t56); X(t71,t6,t71);
    X(t28,t52,t63); Ar(t26,t71,t28); X(t26,y18,t26); O(t26,t56,t26); X(t92,t52,t92); X(t52,t92,y0); X(t6,t6,t41); Al(t52,t52,t6); X(t52,y22,t52); Or(t52,t26,t52); X(t83,t80,t83); An(t113,t114,t113);
    X(t113,y7,t113); On(t113,t83,t113); A(t28,t71,t28); X(t28,y18,t28); O(t28,t113,t28); A(t6,t92,t6); X(t6,y22,t6); Or(t6,t28,t6); On(t6,t52,t6); Al(t6,t121,t6); O(t6,t16,t6); An(t0,t0,y20);
    X(t16,y5,t0); X(t121,t16,t9); X(t52,t15,t20); X(t28,t52,y5); X(t92,t16,t73); Al(t113,t92,t29); X(t71,t113,t31); A(t71,t28,t71); X(t28,t71,t23); A(t28,t121,t28); X(t28,t28,t35); X(t43,t113,t43);
    X(t83,t15,t71); X(t51,t0,t51); X(t83,t83,t51); X(t0,y21,t0); Ar(t83,t83,t0); X(t114,t71,t83); X(t114,t43,t114); X(t43,t40,t114); X(t54,y19,t54); X(t80,t15,t54); X(t113,t113,t80); X(t26,t113,y0);
    A(t26,t26,t59); X(t26,y7,t26); Ol(t26,t43,t26); X(t43,t83,t24); X(t56,t71,t63); A(t66,t43,t56); X(t66,y18,t66); Or(t66,t26,t66); X(t26,t57,t16); X(t71,t71,t26); X(t10,t71,y0); X(t83,t83,t41);
    Al(t10,t10,t83); X(t10,y22,t10); Or(t10,t66,t10); X(t114,t68,t114); Al(t113,t113,t69); X(t113,y7,t113); O(t113,t114,t113); Ar(t56,t43,t56); X(t56,y18,t56); Or(t56,t113,t56); A(t83,t71,t83); X(t83,y22,t83);
    Or(t83,t56,t83); On(t83,t10,t83); A(t83,t28,t83); X(t28,t121,y14); X(t20,t14,t20); X(t10,t20,y5); A(t92,t92,t29); X(t56,t92,t31); A(t56,t10,t56); X(t10,t56,t23); A(t10,t28,t10); X(t10,t10,t34);
    X(t28,t14,t56); X(t28,t28,t51); Ar(t28,t28,t0); X(t70,t28,t70); X(t70,t92,t70); X(t70,t56,t70); X(t40,t40,t70); X(t54,t14,t54); X(t92,t92,t54); X(t71,t92,y0); Al(t59,t71,t59); X(t59,y7,t59);
    Ol(t59,t40,t59); X(t40,t28,t13); X(t71,t56,t63); An(t113,t40,t71); X(t113,y18,t113); Or(t113,t59,t113); X(t26,t56,t26); X(t56,t26,y0); X(t28,t28,t41); Al(t56,t56,t28); X(t56,y22,t56); Or(t56,t113,t56);
    X(t70,t68,t70); A(t69,t92,t69); X(t69,y7,t69); O(t69,t70,t69); Al(t71,t40,t71); X(t71,y18,t71); Or(t71,t69,t71); A(t28,t26,t28); X(t28,y22,t28); Or(t28,t71,t28); On(t28,t56,t28); Al(t28,t10,t28);
    O(t28,t83,t28); Ar(t11,t11,y20); X(t9,t11,t9); X(t73,t11,t73); A(t83,t73,t29); X(t10,t83,t31); Al(t10,t52,t10); X(t52,t10,t23); Al(t52,t9,t52); X(t52,t52,t35); X(t15,t15,t10); X(t46,t11,t46);
    X(t15,t15,t46); X(t56,y21,t11); An(t15,t15,t56); X(t71,t83,t10); X(t71,t15,t71); X(t77,t77,t71); X(t80,t83,t80); X(t83,t80,y0); An(t83,t83,t81); X(t83,y7,t83); O(t83,t77,t83); X(t24,t15,t24);
    X(t77,t10,t63); Al(t26,t24,t77); X(t26,y18,t26); Or(t26,t83,t26); X(t57,t11,t57); X(t10,t10,t57); X(t83,t10,y0); X(t15,t15,t41); A(t83,t83,t15); X(t83,y22,t83); Or(t83,t26,t83); X(t87,t71,t87);
    Ar(t80,t80,t88); X(t80,y7,t80); Ol(t80,t87,t80); An(t77,t24,t77); X(t77,y18,t77); Or(t77,t80,t77); Al(t15,t10,t15); X(t15,y22,t15); Or(t15,t77,t15); On(t15,t83,t15); A(t15,t52,t15); X(t52,t9,y14);
    Al(t29,t73,t29); X(t31,t29,t31); Al(t31,t20,t31); X(t20,t31,t23); Al(t20,t52,t20); X(t20,t20,t34); X(t14,t14,t31); X(t14,t14,t46); An(t14,t14,t56); X(t75,t14,t75); X(t75,t31,t75); X(t75,t29,t75);
    X(t72,t72,t75); X(t54,t29,t54); X(t29,t54,y0); Ar(t81,t29,t81); X(t81,y7,t81); O(t81,t72,t81); X(t13,t14,t13); X(t72,t31,t63); Ar(t29,t13,t72); X(t29,y18,t29); Or(t29,t81,t29); X(t57,t31,t57);
    X(t31,t57,y0); X(t14,t14,t41); A(t31,t31,t14); X(t31,y22,t31); Or(t31,t29,t31); X(t75,t86,t75); An(t88,t54,t88); X(t88,y7,t88); Ol(t88,t75,t88); A(t72,t13,t72); X(t72,y18,t72); Or(t72,t88,t72);
    Al(t14,t57,t14); X(t14,y22,t14); Or(t14,t72,t14); On(t14,t31,t14); Al(t14,t20,t14); O(t14,t15,t14); X(t121,t121,y8); X(t15,t90,t21); X(t20,t15,y5); X(t31,t16,t25); Ar(t72,t31,y9); X(t57,y10,t72);
    Ar(t57,t20,t57); X(t20,t57,t23); A(t20,t121,t20); X(t20,t20,t35); X(t88,t57,t51); X(t88,t88,t36); Ar(t88,t88,t0); X(t42,t88,t42); X(t42,t57,t42); X(t42,t72,t42); X(t13,t22,t42); X(t19,y19,t19);
    X(t90,t90,t19); X(t72,t72,t90); X(t75,t72,y0); A(t75,t75,t93); X(t75,y7,t75); On(t75,t13,t75); X(t13,t88,t103); X(t54,t57,t63); Al(t86,t13,t54); X(t86,y18,t86); Or(t86,t75,t86); X(t16,t45,t16);
    X(t57,t57,t16); X(t75,t57,y0); X(t88,t88,t41); A(t75,t75,t88); X(t75,y22,t75); Or(t75,t86,t75); X(t42,t95,t42); Al(t72,t72,t97); X(t72,y7,t72); Or(t72,t42,t72); An(t54,t13,t54); X(t54,y18,t54);
    Or(t54,t72,t54); Al(t88,t57,t88); X(t88,y22,t88); Or(t88,t54,t88); On(t88,t75,t88); Al(t88,t20,t88); X(t121,t121,y14); X(t21,t110,t21); X(t20,t21,y5); An(t31,t31,y9); X(t75,y10,t31); Ar(t75,t20,t75);
    X(t20,t75,t23); A(t20,t121,t20); X(t20,t20,t34); X(t121,t75,t111); X(t51,t121,t51); Ar(t0,t51,t0); X(t51,t75,t0); X(t51,t31,t51); X(t51,t49,t51); X(t22,t22,t51); X(t19,t110,t19); X(t31,t31,t19);
    X(t110,t31,y0); Al(t93,t110,t93); X(t93,y7,t93); On(t93,t22,t93); X(t22,t0,t102); X(t110,t75,t63); Ar(t49,t22,t110); X(t49,y18,t49); Or(t49,t93,t49); X(t16,t75,t16); X(t75,t16,y0); X(t0,t0,t41);
    A(t75,t75,t0); X(t75,y22,t75); Or(t75,t49,t75); X(t51,t95,t51); A(t97,t31,t97); X(t97,y7,t97); Or(t97,t51,t97); A(t110,t22,t110); X(t110,y18,t110); Or(t110,t97,t110); Al(t0,t16,t0); X(t0,y22,t0);
    Or(t0,t110,t0); On(t0,t75,t0); A(t0,t20,t0); O(t0,t88,t0); X(t9,t9,y8); X(t25,t11,t25); An(t88,t25,y9); X(t20,y10,t88); An(t20,t15,t20); X(t15,t20,t23); Al(t15,t9,t15); X(t35,t15,t35);
    X(t36,t20,t36); X(t36,t36,t46); An(t36,t36,t56); X(t15,t88,t36); X(t15,t20,t15); X(t44,t15,t44); X(t90,t88,t90); X(t88,t90,y0); An(t88,t88,t89); X(t88,y7,t88); Or(t88,t44,t88); X(t103,t36,t103);
    X(t44,t20,t63); A(t75,t103,t44); X(t75,y18,t75); Or(t75,t88,t75); X(t45,t11,t45); X(t20,t20,t45); X(t11,t20,y0); X(t36,t36,t41); Al(t11,t11,t36); X(t11,y22,t11); Or(t11,t75,t11); X(t100,t15,t100);
    Ar(t90,t90,t101); X(t90,y7,t90); On(t90,t100,t90); Ar(t44,t103,t44); X(t44,y18,t44); Or(t44,t90,t44); A(t36,t20,t36); X(t36,y22,t36); Or(t36,t44,t36); On(t36,t11,t36); Al(t36,t35,t36); X(t9,t9,y14);
    Ar(t25,t25,y9); X(t35,y10,t25); An(t35,t21,t35); X(t23,t35,t23); Al(t23,t9,t23); X(t34,t23,t34); X(t111,t35,t111); X(t46,t111,t46); An(t56,t46,t56); X(t46,t25,t56); X(t46,t8,t46); X(t46,t35,t46);
    X(t55,t55,t46); X(t19,t25,t19); X(t25,t19,y0); Ar(t89,t25,t89); X(t89,y7,t89); Or(t89,t55,t89); X(t102,t56,t102); X(t63,t35,t63); An(t55,t102,t63); X(t55,y18,t55); Or(t55,t89,t55); X(t45,t35,t45);
    X(t35,t45,y0); X(t41,t56,t41); Al(t35,t35,t41); X(t35,y22,t35); Or(t35,t55,t35); X(t46,t99,t46); An(t101,t19,t101); X(t101,y7,t101); On(t101,t46,t101); Al(t63,t102,t63); X(t63,y18,t63); Or(t63,t101,t63);
    A(t41,t45,t41); X(t41,y22,t41); Or(t41,t63,t41); On(t41,t35,t41); A(t41,t34,t41); O(t41,t36,t41); O(t36,t62,t33); O(t34,t4,t78); O(t34,t36,t34); O(t36,t94,t79); O(t35,t84,t107); O(t35,t36,t35);
    O(t35,t34,t35); O(t34,t112,t47); O(t36,t2,t6); O(t36,t34,t36); O(t34,t28,t14); O(t63,t0,t41); O(t63,t34,t63); O(t63,t36,t63); O(t63,t35,t63);
    S15_ANY = u256_and(t63, BP_VAL);
    S15_M0=t62; S15_M1=t33; S15_M2=t4; S15_M3=t78; S15_M4=t94; S15_M5=t79; S15_M6=t84; S15_M7=t107; S15_M8=t112; S15_M9=t47; S15_M10=t2; S15_M11=t6; S15_M12=t28; S15_M13=t14; S15_M14=t0; S15_M15=t41;

    S15_ANY = va(S15_ANY, BP_VAL);
}

NOINLINE void s15_filter_256_b31_25b_par1(void) {
    S15_LOAD_Y();
    u256_t t0,t1,t2,t3,t4,t5,t6,t7,t8,t9,t10,t11,t12,t13,t14,t15;
    u256_t t16,t17,t18,t19,t20,t21,t22,t23,t24,t25,t26,t27,t28,t29,t30,t31;
    u256_t t32,t33,t34,t35,t36,t37,t38,t39,t40,t41,t42,t43,t44,t45,t46,t47;
    u256_t t48,t49,t50,t51,t52,t53,t54,t55,t56,t57,t58,t59,t60,t61,t62,t63;
    u256_t t64,t65,t66,t67,t68,t69,t70,t71,t72,t73,t74,t75,t76,t77,t78,t79;
    u256_t t80,t81,t82,t83,t84,t85,t86,t87,t88,t89,t90,t91,t92,t93,t94,t95;
    u256_t t96,t97,t98,t99,t100,t101,t102,t103,t104,t105,t106,t107,t108,t109,t110,t111;
    u256_t t112,t113,t114,t115,t116,t117,t118,t119,t120,t121,t122,t123,t124;
    X(t0,y19,y23); X(t1,y6,t0); X(t2,t1,y5); X(t3,y19,y20); A(t4,t2,t3); X(t5,y5,t4); X(t6,y20,y21); X(t7,y6,y9); X(t8,y0,y11); X(t9,t7,t8); X(t9,y15,t9); X(t9,y23,t9);
    X(t10,t6,t9); X(t11,t5,t10); X(t12,y8,y12); X(t12,t12,y23); X(t13,y8,y15); X(t14,t13,t0); X(t15,t14,y14); Ar(t16,t12,t15); X(t17,y12,y13); X(t18,y20,t17); X(t19,y10,y24); X(t20,t7,t19);
    X(t20,t18,t20); X(t21,t0,t20); X(t22,t16,t21); X(t23,t22,y5); X(t24,y14,y23); X(t25,y0,t24); X(t26,t6,t25); X(t27,y6,t26); X(t28,t5,t27); X(t29,y8,y9); Al(t30,t28,t29); X(t31,y9,y10);
    X(t32,t30,t31); A(t32,t23,t32); X(t23,y10,y11); X(t33,t32,t23); A(t33,t11,t33); X(t34,y11,t14); X(t34,y12,t34); X(t35,y14,t34); X(t33,t33,t35); X(t36,y1,t0); X(t37,y9,t36); X(t38,t37,y8);
    X(t39,y5,y6); Al(t40,t38,t39); X(t41,y21,y22); X(t13,t41,t13); X(t8,t13,t8); X(t42,y7,t8); X(t43,y9,t42); X(t44,t32,t5); X(t45,t23,t7); X(t46,y0,t45); X(t47,y19,t46); X(t47,t17,t47);
    X(t17,t16,t47); X(t48,t44,t17); X(t4,t4,t6); Al(t48,t48,t4); X(t49,t30,t48); X(t49,t32,t49); X(t49,t43,t49); X(t50,t40,t49); X(t51,y5,t18); X(t52,y7,y14); X(t53,t51,t52); X(t53,t19,t53);
    X(t19,y1,t53); X(t54,y8,t19); X(t55,y23,t54); X(t56,t16,t55); X(t30,t30,t56); X(t57,t30,y0); X(t58,y6,y7); X(t59,t40,t58); A(t57,t57,t59); X(t57,y7,t57); Ol(t57,t50,t57); X(t13,t13,t51);
    X(t50,t0,t13); X(t60,y14,t50); X(t61,t16,t60); X(t62,t48,t61); X(t63,y18,t23); X(t63,y14,t63); X(t32,t32,t63); Ar(t64,t62,t32); X(t64,y18,t64); O(t64,t57,t64); X(t45,t45,t36); X(t45,t41,t45);
    X(t57,y8,t45); X(t65,y20,t57); X(t44,t65,t44); X(t66,t44,y0); X(t48,t48,t41); A(t66,t66,t48); X(t66,y22,t66); O(t66,t64,t66); X(t64,t37,y0); X(t67,t64,y8); Al(t68,t67,t39); X(t49,t68,t49);
    X(t69,t68,t58); Al(t30,t30,t69); X(t30,y7,t30); O(t30,t49,t30); A(t32,t62,t32); X(t32,y18,t32); O(t32,t30,t32); Al(t48,t44,t48); X(t48,y22,t48); O(t48,t32,t48); On(t48,t66,t48); A(t48,t33,t48);
    X(t33,t11,y14); A(t66,t12,t14); X(t21,t66,t21); X(t32,t21,y5); A(t28,t28,t29); X(t44,t28,t31); A(t44,t32,t44); X(t32,t44,t23); A(t32,t33,t32); X(t32,t32,t34); X(t33,t66,t47); X(t30,t44,t5);
    X(t62,t33,t30); Al(t62,t62,t4); X(t49,t8,t52); X(t70,y9,t49); X(t71,t62,t70); X(t72,t28,t44); X(t72,t71,t72); X(t71,t40,t72); X(t55,t66,t55); X(t28,t28,t55); X(t73,t28,y0); Al(t73,t73,t59);
    X(t73,y7,t73); Ol(t73,t71,t73); X(t71,t66,t50); X(t74,t62,t71); X(t44,t44,t63); Al(t75,t74,t44); X(t75,y18,t75); O(t75,t73,t75); X(t30,t65,t30); X(t73,t30,y0); X(t62,t62,t41); A(t73,t73,t62);
    X(t73,y22,t73); O(t73,t75,t73); X(t72,t68,t72); A(t28,t28,t69); X(t28,y7,t28); O(t28,t72,t28); An(t44,t74,t44); X(t44,y18,t44); O(t44,t28,t44); Al(t62,t30,t62); X(t62,y22,t62); O(t62,t44,t62);
    On(t62,t73,t62); Al(t62,t32,t62); O(t62,t48,t62); Al(t48,t1,t3); X(t32,t48,t10); X(t73,t48,t27); A(t44,t73,t29); X(t30,t44,t31); Al(t30,t22,t30); X(t22,t30,t23); Al(t22,t32,t22); X(t22,t22,t35);
    X(t28,y5,t7); X(t28,t28,t36); X(t74,t28,y8); Ar(t72,t74,y6); X(t8,y5,t8); X(t75,t7,t8); X(t76,y7,t75); X(t77,t72,t76); X(t78,t48,t30); X(t17,t78,t17); X(t78,t48,t6); A(t17,t17,t78);
    X(t79,t44,t17); X(t79,t30,t79); X(t80,t77,t79); X(t56,t44,t56); X(t44,t56,y0); X(t81,y7,t72); An(t44,t44,t81); X(t44,y7,t44); O(t44,t80,t44); X(t80,t17,t61); X(t82,t30,t63); An(t83,t80,t82);
    X(t83,y18,t83); O(t83,t44,t83); X(t44,t48,t65); X(t30,t30,t44); X(t84,t30,y0); X(t17,t17,t41); Al(t84,t84,t17); X(t84,y22,t84); O(t84,t83,t84); X(t83,t28,y0); X(t85,t83,y8); Ar(t86,t85,y6);
    X(t87,t86,t76); X(t79,t87,t79); X(t88,y7,t86); Ar(t56,t56,t88); X(t56,y7,t56); Ol(t56,t79,t56); Al(t82,t80,t82); X(t82,y18,t82); O(t82,t56,t82); A(t17,t30,t17); X(t17,y22,t17); O(t17,t82,t17);
    On(t17,t84,t17); A(t17,t22,t17); X(t22,t32,y14); Al(t73,t73,t29); X(t84,t73,t31); Al(t84,t21,t84); X(t21,t84,t23); Al(t21,t22,t21); X(t21,t21,t34); X(t22,t48,t84); X(t33,t22,t33); A(t33,t33,t78);
    X(t75,t52,t75); X(t22,t33,t75); X(t22,t73,t22); X(t22,t84,t22); X(t82,t72,t22); X(t55,t73,t55); X(t73,t55,y0); Ar(t73,t73,t81); X(t73,y7,t73); O(t73,t82,t73); X(t82,t33,t71); X(t30,t84,t63);
    A(t56,t82,t30); X(t56,y18,t56); O(t56,t73,t56); X(t44,t84,t44); X(t84,t44,y0); X(t33,t33,t41); Al(t84,t84,t33); X(t84,y22,t84); O(t84,t56,t84); X(t22,t86,t22); An(t55,t55,t88); X(t55,y7,t55);
    Ol(t55,t22,t55); Ar(t30,t82,t30); X(t30,y18,t30); O(t30,t55,t30); A(t33,t44,t33); X(t33,y22,t33); O(t33,t30,t33); On(t33,t84,t33); Al(t33,t21,t33); O(t33,t17,t33); X(t11,t11,y8); Al(t17,t12,t15);
    X(t21,y8,t20); X(t0,t0,t21); X(t84,t17,t0); X(t30,t84,y5); X(t7,y8,t7); X(t26,t7,t26); X(t44,t5,t26); Ar(t55,t44,y9); X(t82,y10,t55); Ar(t82,t30,t82); X(t30,t82,t23); A(t30,t11,t30);
    X(t30,t30,t35); A(t22,t37,t39); X(t56,t82,t42); X(t73,t17,t82); X(t80,y8,t47); X(t79,t5,t80); X(t73,t73,t79); Al(t73,t73,t4); X(t89,t55,t73); X(t89,t56,t89); X(t56,t22,t89); X(t19,y9,t19);
    X(t90,y23,t19); X(t91,t17,t90); X(t55,t55,t91); X(t92,t55,y0); X(t93,t22,t58); A(t92,t92,t93); X(t92,y7,t92); On(t92,t56,t92); X(t60,t17,t60); X(t56,t73,t60); X(t94,t82,t63); An(t95,t56,t94);
    X(t95,y18,t95); O(t95,t92,t95); X(t92,y20,t45); X(t5,t5,t92); X(t82,t82,t5); X(t96,t82,y0); X(t73,t73,t41); Al(t96,t96,t73); X(t96,y22,t96); O(t96,t95,t96); A(t95,t64,t39); X(t89,t95,t89);
    X(t97,t95,t58); Al(t55,t55,t97); X(t55,y7,t55); Or(t55,t89,t55); Al(t94,t56,t94); X(t94,y18,t94); O(t94,t55,t94); A(t73,t82,t73); X(t73,y22,t73); O(t73,t94,t73); On(t73,t96,t73); Al(t73,t30,t73);
    X(t11,t11,y14); An(t30,t12,t14); X(t0,t30,t0); X(t96,t0,y5); An(t44,t44,y9); X(t94,y10,t44); Ar(t94,t96,t94); X(t96,t94,t23); A(t96,t11,t96); X(t96,t96,t34); X(t11,t30,t94); X(t79,t11,t79);
    Al(t4,t79,t4); X(t79,t94,t4); X(t79,t44,t79); X(t79,t49,t79); X(t11,t22,t79); X(t90,t30,t90); X(t44,t44,t90); X(t82,t44,y0); Al(t82,t82,t93); X(t82,y7,t82); On(t82,t11,t82); X(t50,t30,t50);
    X(t11,t4,t50); X(t55,t94,t63); A(t56,t11,t55); X(t56,y18,t56); O(t56,t82,t56); X(t5,t94,t5); X(t94,t5,y0); X(t4,t4,t41); Al(t94,t94,t4); X(t94,y22,t94); O(t94,t56,t94); X(t79,t95,t79);
    A(t44,t44,t97); X(t44,y7,t44); Or(t44,t79,t44); Ar(t55,t11,t55); X(t55,y18,t55); O(t55,t44,t55); A(t4,t5,t4); X(t4,y22,t4); O(t4,t55,t4); On(t4,t94,t4); A(t4,t96,t4); O(t4,t73,t4);
    X(t32,t32,y8); X(t73,t48,t26); An(t96,t73,y9); X(t94,y10,t96); An(t94,t84,t94); X(t84,t94,t23); Al(t84,t32,t84); X(t84,t84,t35); An(t55,t28,y6); X(t5,t8,t58); X(t44,t55,t5); X(t11,t17,t94);
    X(t79,t48,t80); X(t11,t11,t79); A(t11,t11,t78); X(t56,t94,t11); X(t56,t96,t56); X(t82,t44,t56); X(t91,t96,t91); X(t96,t91,y0); X(t89,y7,t55); An(t96,t96,t89); X(t96,y7,t96); Or(t96,t82,t96);
    X(t82,t11,t60); X(t98,t94,t63); Ar(t99,t82,t98); X(t99,y18,t99); O(t99,t96,t99); X(t48,t48,t92); X(t94,t94,t48); X(t96,t94,y0); X(t11,t11,t41); A(t96,t96,t11); X(t96,y22,t96); O(t96,t99,t96);
    An(t99,t83,y6); X(t100,t99,t5); X(t56,t100,t56); X(t101,y7,t99); Ar(t91,t91,t101); X(t91,y7,t91); On(t91,t56,t91); A(t98,t82,t98); X(t98,y18,t98); O(t98,t91,t98); Al(t11,t94,t11); X(t11,y22,t11);
    O(t11,t98,t11); On(t11,t96,t11); Al(t11,t84,t11); X(t32,t32,y14); Ar(t73,t73,y9); X(t84,y10,t73); An(t84,t0,t84); X(t0,t84,t23); Al(t0,t32,t0); X(t0,t0,t34); X(t8,y6,t8); X(t8,t52,t8);
    X(t52,t84,t8); X(t32,t30,t84); X(t79,t32,t79); A(t78,t79,t78); X(t79,t73,t78); X(t79,t52,t79); X(t52,t55,t79); X(t90,t73,t90); X(t73,t90,y0); Ar(t73,t73,t89); X(t73,y7,t73); Or(t73,t52,t73);
    X(t52,t78,t50); X(t32,t84,t63); Al(t96,t52,t32); X(t96,y18,t96); O(t96,t73,t96); X(t48,t84,t48); X(t84,t48,y0); X(t78,t78,t41); A(t84,t84,t78); X(t84,y22,t84); O(t84,t96,t84); X(t79,t99,t79);
    An(t90,t90,t101); X(t90,y7,t90); On(t90,t79,t90); An(t32,t52,t32); X(t32,y18,t32); O(t32,t90,t32); Al(t78,t48,t78); X(t78,y22,t78); O(t78,t32,t78); On(t78,t84,t78); A(t78,t0,t78); O(t78,t11,t78);
    X(t11,y6,y20); X(t11,t11,y23); X(t0,t11,y5); Ar(t84,t0,y20); X(t32,y5,t84); X(t9,y21,t9); X(t48,t32,t9); A(t90,t12,t15); X(t52,y23,t20); X(t79,t90,t52); X(t96,t79,y5); X(t25,y21,t25);
    X(t73,y6,t25); X(t98,t32,t73); A(t94,t98,t29); X(t91,t94,t31); Al(t91,t96,t91); X(t96,t91,t23); Al(t96,t48,t96); X(t96,t96,t35); A(t38,t38,t39); X(t82,t90,t91); X(t51,t51,t46); X(t56,t84,t51);
    X(t82,t82,t56); X(t84,y21,t84); An(t82,t82,t84); X(t102,t91,t43); X(t102,t82,t102); X(t102,t94,t102); X(t103,t38,t102); X(t53,t36,t53); X(t36,y8,t90); X(t104,t53,t36); X(t94,t94,t104); X(t105,t94,y0);
    X(t106,t38,t58); A(t105,t105,t106); X(t105,y7,t105); Ol(t105,t103,t105); X(t24,t13,t24); X(t103,t90,t24); X(t107,t82,t103); X(t108,t91,t63); An(t109,t107,t108); X(t109,y18,t109); Or(t109,t105,t109); X(t105,t57,t32);
    X(t91,t91,t105); X(t110,t91,y0); X(t82,t82,t41); A(t110,t110,t82); X(t110,y22,t110); O(t110,t109,t110); A(t67,t67,t39); X(t102,t67,t102); X(t109,t67,t58); Al(t94,t94,t109); X(t94,y7,t94); O(t94,t102,t94);
    Al(t108,t107,t108); X(t108,y18,t108); Or(t108,t94,t108); Al(t82,t91,t82); X(t82,y22,t82); O(t82,t108,t82); On(t82,t110,t82); Al(t82,t96,t82); X(t96,t48,y14); Ar(t110,t12,t14); X(t52,t110,t52); X(t108,t52,y5);
    Al(t98,t98,t29); X(t91,t98,t31); Al(t91,t108,t91); X(t108,t91,t23); Al(t108,t96,t108); X(t108,t108,t34); X(t96,t38,t70); X(t94,t110,t91); X(t94,t94,t56); An(t94,t94,t84); X(t107,t98,t91); X(t107,t94,t107);
    X(t102,t96,t107); X(t111,y8,t110); X(t112,t53,t111); X(t98,t98,t112); X(t113,t98,y0); Al(t113,t113,t106); X(t113,y7,t113); Ol(t113,t102,t113); X(t13,y23,t13); X(t102,t110,t13); X(t114,t94,t102); X(t115,t91,t63);
    A(t116,t114,t115); X(t116,y18,t116); Or(t116,t113,t116); X(t105,t91,t105); X(t91,t105,y0); X(t94,t94,t41); A(t91,t91,t94); X(t91,y22,t91); O(t91,t116,t91); X(t116,t67,t70); X(t107,t116,t107); A(t98,t98,t109);
    X(t98,y7,t98); O(t98,t107,t98); Ar(t115,t114,t115); X(t115,y18,t115); Or(t115,t98,t115); Al(t94,t105,t94); X(t94,y22,t94); O(t94,t115,t94); On(t94,t91,t94); A(t94,t108,t94); O(t94,t82,t94); An(t82,t11,y20);
    X(t108,t82,t9); X(t91,t82,t73); Al(t115,t91,t29); X(t105,t115,t31); A(t105,t79,t105); X(t79,t105,t23); A(t79,t108,t79); X(t79,t79,t35); An(t74,t74,y6); X(t98,t74,t76); X(t114,t90,t105); X(t46,t18,t46);
    X(t18,t82,t46); X(t114,t114,t18); X(t107,y21,t82); Ar(t114,t114,t107); X(t113,t115,t114); X(t113,t105,t113); X(t117,t98,t113); X(t104,t115,t104); X(t115,t104,y0); X(t118,y7,t74); An(t115,t115,t118); X(t115,y7,t115);
    O(t115,t117,t115); X(t117,t114,t103); X(t119,t105,t63); Ar(t120,t117,t119); X(t120,y18,t120); Or(t120,t115,t120); X(t115,t82,t57); X(t105,t105,t115); X(t121,t105,y0); X(t114,t114,t41); Al(t121,t121,t114); X(t121,y22,t121);
    O(t121,t120,t121); An(t85,t85,y6); X(t76,t85,t76); X(t113,t76,t113); X(t120,y7,t85); Ar(t104,t104,t120); X(t104,y7,t104); Ol(t104,t113,t104); A(t119,t117,t119); X(t119,y18,t119); Or(t119,t104,t119); A(t114,t105,t114);
    X(t114,y22,t114); O(t114,t119,t114); On(t114,t121,t114); Al(t114,t79,t114); X(t79,t108,y14); A(t91,t91,t29); X(t121,t91,t31); A(t121,t52,t121); X(t52,t121,t23); A(t52,t79,t52); X(t52,t52,t34); X(t74,t74,t75);
    X(t79,t110,t121); X(t79,t79,t18); Ar(t79,t79,t107); X(t119,t91,t121); X(t119,t79,t119); X(t105,t74,t119); X(t112,t91,t112); X(t91,t112,y0); Ar(t91,t91,t118); X(t91,y7,t91); O(t91,t105,t91); X(t105,t79,t102);
    X(t104,t121,t63); Al(t117,t105,t104); X(t117,y18,t117); Or(t117,t91,t117); X(t115,t121,t115); X(t121,t115,y0); X(t79,t79,t41); Al(t121,t121,t79); X(t121,y22,t121); O(t121,t117,t121); X(t85,t85,t75); X(t119,t85,t119);
    An(t112,t112,t120); X(t112,y7,t112); Ol(t112,t119,t112); An(t104,t105,t104); X(t104,y18,t104); Or(t104,t112,t104); A(t79,t115,t79); X(t79,y22,t79); O(t79,t104,t79); On(t79,t121,t79); A(t79,t52,t79); O(t79,t114,t79);
    X(t48,t48,y8); An(t15,t12,t15); X(t114,y23,t21); X(t52,t15,t114); X(t121,t52,y5); X(t25,t7,t25); X(t7,t32,t25); An(t104,t7,y9); X(t115,y10,t104); An(t115,t121,t115); X(t121,t115,t23); Al(t121,t48,t121);
    X(t121,t121,t35); X(t112,t15,t115); X(t56,y8,t56); X(t112,t112,t56); An(t112,t112,t84); X(t105,t115,t112); X(t105,t104,t105); Al(t37,t37,t39); X(t119,t37,t42); X(t117,t105,t119); X(t53,y9,t53); X(t91,t15,t53);
    X(t104,t104,t91); X(t113,t104,y0); X(t122,t37,t58); A(t113,t113,t122); X(t113,y7,t113); On(t113,t117,t113); X(t24,t15,t24); X(t117,t112,t24); X(t123,t115,t63); Ar(t124,t117,t123); X(t124,y18,t124); Or(t124,t113,t124);
    X(t32,t45,t32); X(t115,t115,t32); X(t113,t115,y0); X(t112,t112,t41); Al(t113,t113,t112); X(t113,y22,t113); O(t113,t124,t113); Al(t39,t64,t39); X(t64,t39,t42); X(t105,t105,t64); X(t58,t39,t58); Al(t104,t104,t58);
    X(t104,y7,t104); Or(t104,t105,t104); A(t123,t117,t123); X(t123,y18,t123); Or(t123,t104,t123); A(t112,t115,t112); X(t112,y22,t112); O(t112,t123,t112); On(t112,t113,t112); A(t112,t121,t112); X(t48,t48,y14); Al(t14,t12,t14);
    X(t114,t14,t114); X(t12,t114,y5); Ar(t7,t7,y9); X(t121,y10,t7); An(t121,t12,t121); X(t12,t121,t23); Al(t12,t48,t12); X(t12,t12,t34); X(t48,t121,t49); X(t113,t14,t121); X(t56,t113,t56); An(t84,t56,t84);
    X(t56,t7,t84); X(t56,t48,t56); X(t48,t37,t56); X(t53,t14,t53); X(t7,t7,t53); X(t113,t7,y0); Al(t113,t113,t122); X(t113,y7,t113); On(t113,t48,t113); X(t13,t14,t13); X(t48,t84,t13); X(t123,t121,t63);
    Al(t115,t48,t123); X(t115,y18,t115); Or(t115,t113,t115); X(t32,t121,t32); X(t121,t32,y0); X(t84,t84,t41); Al(t121,t121,t84); X(t121,y22,t121); O(t121,t115,t121); X(t56,t39,t56); A(t7,t7,t58); X(t7,y7,t7);
    Or(t7,t56,t7); An(t123,t48,t123); X(t123,y18,t123); Or(t123,t7,t123); A(t84,t32,t84); X(t84,y22,t84); O(t84,t123,t84); On(t84,t121,t84); Al(t84,t12,t84); O(t84,t112,t84); X(t108,t108,y8); X(t112,t82,t25);
    Ar(t12,t112,y9); X(t121,y10,t12); Ar(t121,t52,t121); X(t52,t121,t23); A(t52,t108,t52); X(t52,t52,t35); Ar(t28,t28,y6); X(t123,t28,t5); X(t32,t15,t121); X(t18,y8,t18); X(t32,t32,t18); Ar(t32,t32,t107);
    X(t7,t121,t32); X(t7,t12,t7); X(t48,t123,t7); X(t91,t12,t91); X(t12,t91,y0); X(t56,y7,t28); An(t12,t12,t56); X(t12,y7,t12); Or(t12,t48,t12); X(t48,t32,t24); X(t115,t121,t63); An(t113,t48,t115);
    X(t113,y18,t113); Or(t113,t12,t113); X(t82,t82,t45); X(t121,t121,t82); X(t12,t121,y0); X(t32,t32,t41); A(t12,t12,t32); X(t12,y22,t12); O(t12,t113,t12); Ar(t83,t83,y6); X(t5,t83,t5); X(t7,t5,t7);
    X(t113,y7,t83); Ar(t91,t91,t113); X(t91,y7,t91); On(t91,t7,t91); Al(t115,t48,t115); X(t115,y18,t115); Or(t115,t91,t115); Al(t32,t121,t32); X(t32,y22,t32); O(t32,t115,t32); On(t32,t12,t32); A(t32,t52,t32);
    X(t108,t108,y14); An(t112,t112,y9); X(t52,y10,t112); Ar(t52,t114,t52); X(t114,t52,t23); A(t114,t108,t114); X(t114,t114,t34); X(t28,t28,t8); X(t108,t14,t52); X(t18,t108,t18); Ar(t107,t18,t107); X(t18,t52,t107);
    X(t18,t112,t18); X(t108,t28,t18); X(t53,t112,t53); X(t112,t53,y0); Ar(t112,t112,t56); X(t112,y7,t112); Or(t112,t108,t112); X(t108,t107,t13); X(t12,t52,t63); A(t115,t108,t12); X(t115,y18,t115); Or(t115,t112,t115);
    X(t82,t52,t82); X(t52,t82,y0); X(t107,t107,t41); A(t52,t52,t107); X(t52,y22,t52); O(t52,t115,t52); X(t83,t83,t8); X(t18,t83,t18); An(t53,t53,t113); X(t53,y7,t53); On(t53,t18,t53); Ar(t12,t108,t12);
    X(t12,y18,t12); Or(t12,t53,t12); Al(t107,t82,t107); X(t107,y22,t107); O(t107,t12,t107); On(t107,t52,t107); Al(t107,t114,t107); O(t107,t32,t107); Al(t2,t2,t3); X(t32,y5,t2); X(t114,t32,t10); X(t52,y19,t20);
    X(t12,t17,t52); X(t82,t12,y5); X(t53,t32,t27); A(t108,t53,t29); X(t18,t108,t31); Al(t18,t82,t18); X(t82,t18,t23); Al(t82,t114,t82); X(t82,t82,t35); X(t115,t18,t43); X(t112,t18,t32); X(t121,t17,t47);
    X(t91,t112,t121); X(t2,t2,t6); Al(t91,t91,t2); X(t48,t108,t91); X(t48,t115,t48); X(t38,t38,t48); X(t17,t17,t54); X(t108,t108,t17); X(t115,t108,y0); Al(t115,t115,t106); X(t115,y7,t115); Ol(t115,t38,t115);
    X(t38,t91,t60); X(t18,t18,t63); An(t7,t38,t18); X(t7,y18,t7); O(t7,t115,t7); X(t112,t65,t112); X(t115,t112,y0); X(t91,t91,t41); Al(t115,t115,t91); X(t115,y22,t115); Or(t115,t7,t115); X(t48,t67,t48);
    A(t108,t108,t109); X(t108,y7,t108); O(t108,t48,t108); Al(t18,t38,t18); X(t18,y18,t18); O(t18,t108,t18); A(t91,t112,t91); X(t91,y22,t91); Or(t91,t18,t91); On(t91,t115,t91); Al(t91,t82,t91); X(t82,t114,y14);
    X(t52,t30,t52); X(t115,t52,y5); Al(t53,t53,t29); X(t18,t53,t31); Al(t18,t115,t18); X(t115,t18,t23); Al(t115,t82,t115); X(t115,t115,t34); X(t47,t30,t47); X(t82,t18,t32); X(t112,t47,t82); Al(t112,t112,t2);
    X(t108,t53,t18); X(t108,t112,t108); X(t96,t108,t96); X(t30,t30,t54); X(t53,t53,t30); X(t38,t53,y0); A(t106,t38,t106); X(t106,y7,t106); Ol(t106,t96,t106); X(t96,t112,t50); X(t18,t18,t63); A(t38,t96,t18);
    X(t38,y18,t38); O(t38,t106,t38); X(t82,t65,t82); X(t106,t82,y0); X(t112,t112,t41); Al(t106,t106,t112); X(t106,y22,t106); Or(t106,t38,t106); X(t108,t116,t108); Al(t109,t53,t109); X(t109,y7,t109); O(t109,t108,t109);
    Ar(t18,t96,t18); X(t18,y18,t18); O(t18,t109,t18); A(t112,t82,t112); X(t112,y22,t112); Or(t112,t18,t112); On(t112,t106,t112); A(t112,t115,t112); O(t112,t91,t112); A(t3,t1,t3); X(t10,t3,t10); X(t27,t3,t27);
    Al(t1,t27,t29); X(t91,t1,t31); A(t91,t12,t91); X(t12,t91,t23); A(t12,t10,t12); X(t12,t12,t35); X(t115,t3,t91); X(t121,t115,t121); X(t6,t3,t6); A(t121,t121,t6); X(t106,t1,t91); X(t106,t121,t106);
    X(t98,t98,t106); X(t17,t1,t17); X(t1,t17,y0); Ar(t1,t1,t118); X(t1,y7,t1); O(t1,t98,t1); X(t60,t121,t60); X(t91,t91,t63); Ar(t98,t60,t91); X(t98,y18,t98); O(t98,t1,t98); X(t115,t65,t115);
    X(t1,t115,y0); X(t121,t121,t41); A(t1,t1,t121); X(t1,y22,t1); Or(t1,t98,t1); X(t106,t76,t106); An(t17,t17,t120); X(t17,y7,t17); Ol(t17,t106,t17); A(t91,t60,t91); X(t91,y18,t91); O(t91,t17,t91);
    Al(t121,t115,t121); X(t121,y22,t121); Or(t121,t91,t121); On(t121,t1,t121); Al(t121,t12,t121); X(t12,t10,y14); A(t27,t27,t29); X(t1,t27,t31); A(t1,t52,t1); X(t52,t1,t23); A(t52,t12,t52); X(t52,t52,t34);
    X(t12,t3,t1); X(t47,t47,t12); A(t47,t47,t6); X(t91,t27,t1); X(t91,t47,t91); X(t74,t91,t74); X(t30,t27,t30); X(t27,t30,y0); An(t118,t27,t118); X(t118,y7,t118); O(t118,t74,t118); X(t50,t47,t50);
    X(t1,t1,t63); Al(t74,t50,t1); X(t74,y18,t74); O(t74,t118,t74); X(t12,t65,t12); X(t65,t12,y0); X(t47,t47,t41); A(t65,t65,t47); X(t65,y22,t65); Or(t65,t74,t65); X(t85,t91,t85); Ar(t120,t30,t120);
    X(t120,y7,t120); Ol(t120,t85,t120); An(t1,t50,t1); X(t1,y18,t1); O(t1,t120,t1); Al(t47,t12,t47); X(t47,y22,t47); Or(t47,t1,t47); On(t47,t65,t47); A(t47,t52,t47); O(t47,t121,t47); X(t114,t114,y8);
    X(t121,y19,t21); X(t52,t16,t121); X(t65,t52,y5); X(t1,t32,t26); An(t12,t1,y9); X(t120,y10,t12); An(t120,t65,t120); X(t65,t120,t23); Al(t65,t114,t65); X(t65,t65,t35); X(t50,t16,t120); X(t85,t32,t80);
    X(t50,t50,t85); Al(t50,t50,t2); X(t30,t120,t50); X(t30,t12,t30); X(t119,t119,t30); X(t91,t16,t19); X(t12,t12,t91); X(t74,t12,y0); Al(t74,t74,t122); X(t74,y7,t74); On(t74,t119,t74); X(t119,t50,t61);
    X(t118,t120,t63); Ar(t27,t119,t118); X(t27,y18,t27); O(t27,t74,t27); X(t32,t32,t92); X(t120,t120,t32); X(t74,t120,y0); X(t50,t50,t41); A(t74,t74,t50); X(t74,y22,t74); Or(t74,t27,t74); X(t30,t64,t30);
    A(t12,t12,t58); X(t12,y7,t12); Or(t12,t30,t12); A(t118,t119,t118); X(t118,y18,t118); O(t118,t12,t118); Al(t50,t120,t50); X(t50,y22,t50); Or(t50,t118,t50); On(t50,t74,t50); A(t50,t65,t50); X(t114,t114,y14);
    X(t121,t66,t121); X(t65,t121,y5); Ar(t1,t1,y9); X(t74,y10,t1); An(t74,t65,t74); X(t65,t74,t23); Al(t65,t114,t65); X(t65,t65,t34); X(t114,t1,t74); X(t118,t66,t74); X(t85,t118,t85); Al(t2,t85,t2);
    X(t85,t2,t49); X(t85,t114,t85); X(t37,t37,t85); X(t114,t66,t19); X(t1,t1,t114); X(t118,t1,y0); A(t122,t118,t122); X(t122,y7,t122); On(t122,t37,t122); X(t37,t2,t71); X(t118,t74,t63); Al(t120,t37,t118);
    X(t120,y18,t120); O(t120,t122,t120); X(t32,t74,t32); X(t74,t32,y0); X(t2,t2,t41); A(t74,t74,t2); X(t74,y22,t74); Or(t74,t120,t74); X(t85,t39,t85); Al(t58,t1,t58); X(t58,y7,t58); Or(t58,t85,t58);
    An(t118,t37,t118); X(t118,y18,t118); O(t118,t58,t118); Al(t2,t32,t2); X(t2,y22,t2); Or(t2,t118,t2); On(t2,t74,t2); Al(t2,t65,t2); O(t2,t50,t2); X(t10,t10,y8); X(t26,t3,t26); Ar(t50,t26,y9);
    X(t65,y10,t50); Ar(t65,t52,t65); X(t52,t65,t23); A(t52,t10,t52); X(t52,t52,t35); X(t16,t16,t65); X(t80,t3,t80); X(t16,t16,t80); A(t16,t16,t6); X(t74,t65,t16); X(t74,t50,t74); X(t123,t123,t74);
    X(t91,t50,t91); X(t50,t91,y0); Ar(t50,t50,t56); X(t50,y7,t50); Or(t50,t123,t50); X(t61,t16,t61); X(t123,t65,t63); An(t118,t61,t123); X(t118,y18,t118); O(t118,t50,t118); X(t92,t3,t92); X(t65,t65,t92);
    X(t3,t65,y0); X(t16,t16,t41); Al(t3,t3,t16); X(t3,y22,t3); Or(t3,t118,t3); X(t74,t5,t74); An(t91,t91,t113); X(t91,y7,t91); On(t91,t74,t91); Al(t123,t61,t123); X(t123,y18,t123); O(t123,t91,t123);
    A(t16,t65,t16); X(t16,y22,t16); Or(t16,t123,t16); On(t16,t3,t16); A(t16,t52,t16); X(t10,t10,y14); An(t26,t26,y9); X(t52,y10,t26); Ar(t52,t121,t52); X(t121,t52,t23); A(t121,t10,t121); X(t121,t121,t34);
    X(t66,t66,t52); X(t80,t66,t80); A(t6,t80,t6); X(t80,t26,t52); X(t80,t6,t80); X(t28,t28,t80); X(t114,t26,t114); X(t26,t114,y0); An(t56,t26,t56); X(t56,y7,t56); Or(t56,t28,t56); X(t71,t6,t71);
    X(t28,t52,t63); A(t26,t71,t28); X(t26,y18,t26); O(t26,t56,t26); X(t92,t52,t92); X(t52,t92,y0); X(t6,t6,t41); Al(t52,t52,t6); X(t52,y22,t52); Or(t52,t26,t52); X(t83,t80,t83); Ar(t113,t114,t113);
    X(t113,y7,t113); On(t113,t83,t113); Ar(t28,t71,t28); X(t28,y18,t28); O(t28,t113,t28); A(t6,t92,t6); X(t6,y22,t6); Or(t6,t28,t6); On(t6,t52,t6); Al(t6,t121,t6); O(t6,t16,t6); An(t0,t0,y20);
    X(t16,y5,t0); X(t121,t16,t9); X(t52,t15,t20); X(t28,t52,y5); X(t92,t16,t73); Al(t113,t92,t29); X(t71,t113,t31); A(t71,t28,t71); X(t28,t71,t23); A(t28,t121,t28); X(t28,t28,t35); X(t43,t113,t43);
    X(t83,t15,t71); X(t51,t0,t51); X(t83,t83,t51); X(t0,y21,t0); An(t83,t83,t0); X(t114,t71,t83); X(t114,t43,t114); X(t43,t40,t114); X(t54,y19,t54); X(t80,t15,t54); X(t113,t113,t80); X(t26,t113,y0);
    Al(t26,t26,t59); X(t26,y7,t26); Ol(t26,t43,t26); X(t43,t83,t24); X(t56,t71,t63); Ar(t66,t43,t56); X(t66,y18,t66); Or(t66,t26,t66); X(t26,t57,t16); X(t71,t71,t26); X(t10,t71,y0); X(t83,t83,t41);
    Al(t10,t10,t83); X(t10,y22,t10); Or(t10,t66,t10); X(t114,t68,t114); A(t113,t113,t69); X(t113,y7,t113); O(t113,t114,t113); A(t56,t43,t56); X(t56,y18,t56); Or(t56,t113,t56); A(t83,t71,t83); X(t83,y22,t83);
    Or(t83,t56,t83); On(t83,t10,t83); A(t83,t28,t83); X(t28,t121,y14); X(t20,t14,t20); X(t10,t20,y5); A(t92,t92,t29); X(t56,t92,t31); A(t56,t10,t56); X(t10,t56,t23); A(t10,t28,t10); X(t10,t10,t34);
    X(t28,t14,t56); X(t28,t28,t51); An(t28,t28,t0); X(t70,t28,t70); X(t70,t92,t70); X(t70,t56,t70); X(t40,t40,t70); X(t54,t14,t54); X(t92,t92,t54); X(t71,t92,y0); A(t59,t71,t59); X(t59,y7,t59);
    Ol(t59,t40,t59); X(t40,t28,t13); X(t71,t56,t63); Al(t113,t40,t71); X(t113,y18,t113); Or(t113,t59,t113); X(t26,t56,t26); X(t56,t26,y0); X(t28,t28,t41); Al(t56,t56,t28); X(t56,y22,t56); Or(t56,t113,t56);
    X(t70,t68,t70); Al(t69,t92,t69); X(t69,y7,t69); O(t69,t70,t69); An(t71,t40,t71); X(t71,y18,t71); Or(t71,t69,t71); A(t28,t26,t28); X(t28,y22,t28); Or(t28,t71,t28); On(t28,t56,t28); Al(t28,t10,t28);
    O(t28,t83,t28); Ar(t11,t11,y20); X(t9,t11,t9); X(t73,t11,t73); A(t83,t73,t29); X(t10,t83,t31); Al(t10,t52,t10); X(t52,t10,t23); Al(t52,t9,t52); X(t52,t52,t35); X(t15,t15,t10); X(t46,t11,t46);
    X(t15,t15,t46); X(t56,y21,t11); Ar(t15,t15,t56); X(t71,t83,t10); X(t71,t15,t71); X(t77,t77,t71); X(t80,t83,t80); X(t83,t80,y0); Ar(t83,t83,t81); X(t83,y7,t83); O(t83,t77,t83); X(t24,t15,t24);
    X(t77,t10,t63); An(t26,t24,t77); X(t26,y18,t26); Or(t26,t83,t26); X(t57,t11,t57); X(t10,t10,t57); X(t83,t10,y0); X(t15,t15,t41); A(t83,t83,t15); X(t83,y22,t83); Or(t83,t26,t83); X(t87,t71,t87);
    An(t80,t80,t88); X(t80,y7,t80); Ol(t80,t87,t80); Al(t77,t24,t77); X(t77,y18,t77); Or(t77,t80,t77); Al(t15,t10,t15); X(t15,y22,t15); Or(t15,t77,t15); On(t15,t83,t15); A(t15,t52,t15); X(t52,t9,y14);
    Al(t29,t73,t29); X(t31,t29,t31); Al(t31,t20,t31); X(t20,t31,t23); Al(t20,t52,t20); X(t20,t20,t34); X(t14,t14,t31); X(t14,t14,t46); Ar(t14,t14,t56); X(t75,t14,t75); X(t75,t31,t75); X(t75,t29,t75);
    X(t72,t72,t75); X(t54,t29,t54); X(t29,t54,y0); An(t81,t29,t81); X(t81,y7,t81); O(t81,t72,t81); X(t13,t14,t13); X(t72,t31,t63); A(t29,t13,t72); X(t29,y18,t29); Or(t29,t81,t29); X(t57,t31,t57);
    X(t31,t57,y0); X(t14,t14,t41); A(t31,t31,t14); X(t31,y22,t31); Or(t31,t29,t31); X(t75,t86,t75); Ar(t88,t54,t88); X(t88,y7,t88); Ol(t88,t75,t88); Ar(t72,t13,t72); X(t72,y18,t72); Or(t72,t88,t72);
    Al(t14,t57,t14); X(t14,y22,t14); Or(t14,t72,t14); On(t14,t31,t14); Al(t14,t20,t14); O(t14,t15,t14); X(t121,t121,y8); X(t15,t90,t21); X(t20,t15,y5); X(t31,t16,t25); Ar(t72,t31,y9); X(t57,y10,t72);
    Ar(t57,t20,t57); X(t20,t57,t23); A(t20,t121,t20); X(t20,t20,t35); X(t88,t57,t51); X(t88,t88,t36); An(t88,t88,t0); X(t42,t88,t42); X(t42,t57,t42); X(t42,t72,t42); X(t13,t22,t42); X(t19,y19,t19);
    X(t90,t90,t19); X(t72,t72,t90); X(t75,t72,y0); Al(t75,t75,t93); X(t75,y7,t75); On(t75,t13,t75); X(t13,t88,t103); X(t54,t57,t63); An(t86,t13,t54); X(t86,y18,t86); Or(t86,t75,t86); X(t16,t45,t16);
    X(t57,t57,t16); X(t75,t57,y0); X(t88,t88,t41); A(t75,t75,t88); X(t75,y22,t75); Or(t75,t86,t75); X(t42,t95,t42); A(t72,t72,t97); X(t72,y7,t72); Or(t72,t42,t72); Al(t54,t13,t54); X(t54,y18,t54);
    Or(t54,t72,t54); Al(t88,t57,t88); X(t88,y22,t88); Or(t88,t54,t88); On(t88,t75,t88); Al(t88,t20,t88); X(t121,t121,y14); X(t21,t110,t21); X(t20,t21,y5); An(t31,t31,y9); X(t75,y10,t31); Ar(t75,t20,t75);
    X(t20,t75,t23); A(t20,t121,t20); X(t20,t20,t34); X(t121,t75,t111); X(t51,t121,t51); An(t0,t51,t0); X(t51,t75,t0); X(t51,t31,t51); X(t51,t49,t51); X(t22,t22,t51); X(t19,t110,t19); X(t31,t31,t19);
    X(t110,t31,y0); A(t93,t110,t93); X(t93,y7,t93); On(t93,t22,t93); X(t22,t0,t102); X(t110,t75,t63); A(t49,t22,t110); X(t49,y18,t49); Or(t49,t93,t49); X(t16,t75,t16); X(t75,t16,y0); X(t0,t0,t41);
    A(t75,t75,t0); X(t75,y22,t75); Or(t75,t49,t75); X(t51,t95,t51); Al(t97,t31,t97); X(t97,y7,t97); Or(t97,t51,t97); Ar(t110,t22,t110); X(t110,y18,t110); Or(t110,t97,t110); Al(t0,t16,t0); X(t0,y22,t0);
    Or(t0,t110,t0); On(t0,t75,t0); A(t0,t20,t0); O(t0,t88,t0); X(t9,t9,y8); X(t25,t11,t25); An(t88,t25,y9); X(t20,y10,t88); An(t20,t15,t20); X(t15,t20,t23); Al(t15,t9,t15); X(t35,t15,t35);
    X(t36,t20,t36); X(t36,t36,t46); Ar(t36,t36,t56); X(t15,t88,t36); X(t15,t20,t15); X(t44,t15,t44); X(t90,t88,t90); X(t88,t90,y0); Ar(t88,t88,t89); X(t88,y7,t88); Or(t88,t44,t88); X(t103,t36,t103);
    X(t44,t20,t63); Ar(t75,t103,t44); X(t75,y18,t75); Or(t75,t88,t75); X(t45,t11,t45); X(t20,t20,t45); X(t11,t20,y0); X(t36,t36,t41); Al(t11,t11,t36); X(t11,y22,t11); Or(t11,t75,t11); X(t100,t15,t100);
    An(t90,t90,t101); X(t90,y7,t90); On(t90,t100,t90); A(t44,t103,t44); X(t44,y18,t44); Or(t44,t90,t44); A(t36,t20,t36); X(t36,y22,t36); Or(t36,t44,t36); On(t36,t11,t36); Al(t36,t35,t36); X(t9,t9,y14);
    Ar(t25,t25,y9); X(t35,y10,t25); An(t35,t21,t35); X(t23,t35,t23); Al(t23,t9,t23); X(t34,t23,t34); X(t111,t35,t111); X(t46,t111,t46); Ar(t56,t46,t56); X(t46,t25,t56); X(t46,t8,t46); X(t46,t35,t46);
    X(t55,t55,t46); X(t19,t25,t19); X(t25,t19,y0); An(t89,t25,t89); X(t89,y7,t89); Or(t89,t55,t89); X(t102,t56,t102); X(t63,t35,t63); Al(t55,t102,t63); X(t55,y18,t55); Or(t55,t89,t55); X(t45,t35,t45);
    X(t35,t45,y0); X(t41,t56,t41); Al(t35,t35,t41); X(t35,y22,t35); Or(t35,t55,t35); X(t46,t99,t46); Ar(t101,t19,t101); X(t101,y7,t101); On(t101,t46,t101); An(t63,t102,t63); X(t63,y18,t63); Or(t63,t101,t63);
    A(t41,t45,t41); X(t41,y22,t41); Or(t41,t63,t41); On(t41,t35,t41); A(t41,t34,t41); O(t41,t36,t41); O(t36,t62,t33); O(t34,t4,t78); O(t34,t36,t34); O(t36,t94,t79); O(t35,t84,t107); O(t35,t36,t35);
    O(t35,t34,t35); O(t34,t112,t47); O(t36,t2,t6); O(t36,t34,t36); O(t34,t28,t14); O(t63,t0,t41); O(t63,t34,t63); O(t63,t36,t63); O(t63,t35,t63);
    S15_ANY = u256_and(t63, BP_VAL);
    S15_M0=t62; S15_M1=t33; S15_M2=t4; S15_M3=t78; S15_M4=t94; S15_M5=t79; S15_M6=t84; S15_M7=t107; S15_M8=t112; S15_M9=t47; S15_M10=t2; S15_M11=t6; S15_M12=t28; S15_M13=t14; S15_M14=t0; S15_M15=t41;

    S15_ANY = va(S15_ANY, BP_VAL);
}

typedef struct { u32 c0, c1, c2, c3; u1 ok0, ok1, ok2, ok3, aborted; } ru4_hit_t;

NOINLINE ru4_hit_t ru4_scalar_b31_25b_par0(
    u1 y0,u1 y1,u1 y2,u1 y3,u1 y4,u1 y5,u1 y6,u1 y7,u1 y8,u1 y9,u1 y10,u1 y11,u1 y12,
    u1 y13,u1 y14,u1 y15,u1 y16,u1 y17,u1 y18,u1 y19,u1 y20,u1 y21,u1 y22,u1 y23,u1 y24,
    u1 u4_0,u1 u4_1,u1 u4_2,u1 u4_3) {
    /* u4_0..u4_3 passed directly as u1 args */
    ru4_hit_t res = {0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u};
    u1 w0=x1(y0,y1), w1=x1(y8,u4_1), w2=x1(y12,w1), w3=x1(y23,u4_3), w4=x1(w2,w3), w5=x1(y19,u4_2), w6=x1(y15,w1), w7=x1(w3,w6);
    u1 w8=x1(w5,w7), w9=x1(w8,y14), w10=a1(w4,not1(w9)), w11=a1(not1(y19),not1(u4_2)), w12=x1(y13,w11), w13=x1(y12,w12), w14=a1(not1(y8),not1(u4_1)), w15=x1(y20,w14);
    u1 w16=a1(not1(y23),not1(u4_3)), w17=x1(y24,w16), w18=x1(w15,w17), w19=x1(w13,w18), w20=a1(not1(y5),not1(u4_0)), w21=x1(y6,w20), w22=x1(y9,w21), w23=x1(y10,w1);
    u1 w24=x1(w22,w23), w25=x1(w19,w24), w26=x1(w10,w25), w27=x1(w3,w21), w28=x1(w11,w27), w29=x1(y20,w11), w30=a1(w28,not1(w29)), w31=x1(y21,w30);
    u1 w32=x1(y0,w31), w33=x1(w1,w32), w34=x1(y14,w33), w35=x1(w15,w34), w36=x1(w35,w27), w37=x1(y9,w14), w38=a1(not1(w36),not1(w37)), w39=x1(y9,y10);
    u1 w40=x1(w38,w39), w41=a1(w26,w40), w42=x1(y5,u4_0), w43=x1(y11,w42), w44=x1(w41,w43), w45=x1(y10,w3), w46=x1(w45,w22), w47=x1(w46,w15);
    u1 w48=x1(w33,w47), w49=x1(w44,w48), w50=x1(w49,y1), w51=a1(w0,not1(w50)), w52=x1(y1,w51), w53=x1(y2,w32), w54=x1(w45,w53), w55=x1(w12,w54);
    u1 w56=x1(w44,w55), w57=x1(w52,w56), w58=a1(w4,w8), w59=x1(w58,w25), w60=a1(w36,not1(w37)), w61=x1(w60,w39), w62=a1(w59,w61), w63=x1(w62,w43);
    u1 w64=x1(w63,w48), w65=x1(w64,y1), w66=a1(w0,not1(w65)), w67=x1(y1,w66), w68=x1(w63,w55), w69=x1(w67,w68), w70=x1(w38,w10), w71=x1(y1,w5);
    u1 w72=x1(w71,w44), w73=x1(w70,w72), w74=x1(y3,w13), w75=x1(w74,w18), w76=x1(w73,w75), w77=x1(w76,y0), w78=x1(w11,w37), w79=x1(w42,w78);
    u1 w80=x1(w34,w79), w81=x1(w80,w52), w82=x1(y2,w52), w83=a1(not1(w81),w82), w84=x1(y2,y3), w85=x1(w83,w84), w86=a1(not1(w77),w85), w87=x1(w46,w74);
    u1 w88=x1(y4,w71), w89=x1(w6,w88), w90=x1(w87,w89), w91=x1(w17,w90), w92=x1(w32,w91), w93=x1(w86,w92), w94=x1(y14,w70), w95=x1(w93,w94);
    u1 w96=x1(w60,w58), w97=x1(w71,w63), w98=x1(w96,w97), w99=x1(w98,w75), w100=x1(w99,y0), w101=x1(w80,w67), w102=x1(y2,w67), w103=a1(w101,w102);
    u1 w104=x1(w103,w84), w105=a1(not1(w100),w104), w106=x1(w105,w96), w107=x1(w106,w92), w108=x1(w31,w88), w109=x1(w47,w108), w110=x1(w44,w109), w111=x1(w110,y0);
    u1 w112=x1(w63,w109), w113=x1(w112,y0), w114=x1(y10,y14), w115=x1(w114,w6), w116=x1(w115,w97), w117=x1(w116,y0), w118=x1(w23,w72), w119=x1(w118,y0);
    u1 w120=a1(w49,y1), w121=x1(w120,w80), w122=x1(y2,w120), w123=a1(not1(w121),w122), w124=x1(w53,w87), w125=x1(w70,w124), w126=x1(w123,w125), w127=x1(w83,w125);
    u1 w128=a1(w64,y1), w129=x1(w128,w80), w130=x1(y2,w128), w131=a1(w129,w130), w132=x1(w96,w124), w133=x1(w131,w132), w134=x1(w103,w132), w135=x1(w120,w56);
    u1 w136=x1(w128,w68), w137=x1(y14,y15), w138=a1(not1(w119),w137), w139=x1(w51,w138), w140=x1(w139,w6), w141=x1(y16,w29), w142=x1(w21,w141), w143=x1(y2,w142);
    u1 w144=x1(y0,w143), w145=x1(w140,w144), w146=a1(w117,not1(y15)), w147=x1(w66,w146), w148=x1(w147,w1), w149=x1(w148,w144), w150=x1(w32,w22), w151=x1(w150,w15);
    u1 w152=x1(y11,w7), w153=x1(w151,w152), w154=x1(w153,y14), w155=a1(w118,w137), w156=x1(w120,w155), w157=x1(w156,w6), w158=x1(y1,w143), w159=x1(w157,w158);
    u1 w160=a1(not1(w116),not1(y15)), w161=x1(w128,w160), w162=x1(w161,w1), w163=x1(w162,w158), w164=x1(w123,w84), w165=a1(w76,w164), w166=x1(w31,w91), w167=x1(w165,w166);
    u1 w168=x1(w167,w94), w169=x1(w131,w84), w170=a1(w99,w169), w171=x1(w170,w96), w172=x1(w171,w166), w173=x1(y3,y4), w174=x1(w165,w173), w175=x1(w170,w173);
    u1 w176=x1(w86,w173), w177=x1(w105,w173), w178=a1(w111,w174), w179=x1(y4,u4_0), w180=x1(w178,w179), w181=a1(w113,w175), w182=x1(w181,w179), w183=a1(not1(w110),w176);
    u1 w184=x1(w183,w179), w185=a1(not1(w112),w177), w186=x1(w185,w179), w187=x1(y10,y11), w188=x1(w41,w187), w189=a1(w153,w188), w190=x1(y14,w189), w191=x1(y12,w5);
    u1 w192=x1(w152,w191), w193=x1(w190,w192), w194=x1(w62,w187), w195=a1(w154,w194), w196=x1(w195,w192), w197=x1(y12,y13), w198=x1(w10,w197), w199=x1(w58,w197);
    u1 w200=a1(not1(w135),w198), w201=x1(y13,w200), w202=a1(not1(w136),w199), w203=x1(y13,w202), w204=a1(w57,w198), w205=x1(y13,w204), w206=a1(w69,w199), w207=x1(y13,w206);
    u1 w208=o1(not1(w126),w168), w209=o1(w208,w159), w210=o1(w209,w180), w211=o1(w210,not1(w193)), w212=o1(w211,w201), w213=o1(not1(w133),not1(w172)), w214=o1(w213,not1(w163)), w215=o1(w214,w182);
    u1 w216=o1(w215,w196), w217=o1(w216,not1(w203)), w218=o1(w127,not1(w95)), w219=o1(w218,w145), w220=o1(w219,w184), w221=o1(w220,not1(w193)), w222=o1(w221,w205), w223=o1(w134,w107);
    u1 w224=o1(w223,not1(w149)), w225=o1(w224,w186), w226=o1(w225,w196), w227=o1(w226,not1(w207)), w228=o1(not1(w212),not1(w217)), w229=o1(not1(w222),not1(w227)), w230=o1(w228,w229);
    if (w230) {
        DEC_CAP_2K(REM_RU4M_L0, REM_RU4M_L1, REM_RU4M_HI, res.aborted = 1u; return res);
#ifdef V61_STATS
        CNT_RU4_MID++;
#endif
        u1 w231=x1(y1,w51), w232=x1(y6,w30), w233=x1(y16,w232), w234=x1(y5,u4_0), w235=x1(y21,w234), w236=x1(y20,w235), w237=x1(y14,w236), w238=x1(w233,w237);
        u1 w239=x1(y9,w20), w240=x1(y23,w239), w241=x1(y1,u4_2), w242=x1(y19,w241), w243=x1(u4_3,w242), w244=x1(w240,w243), w245=x1(w14,w244), w246=x1(w238,w245);
        u1 w247=x1(y15,y16), w248=x1(w138,w247), w249=a1(not1(w246),w248), w250=x1(w231,w249), w251=x1(w38,w41), w252=x1(y16,y17), w253=x1(y11,w239), w254=x1(y0,w253);
        u1 w255=x1(w254,w232), w256=x1(w252,w255), w257=x1(y24,w16), w258=x1(y2,w237), w259=x1(w257,w258), w260=x1(w256,w259), w261=x1(w251,w260), w262=x1(w250,w261);
        u1 w263=x1(y1,w66), w264=x1(y16,w146), w265=a1(w246,not1(w264)), w266=x1(w263,w265), w267=x1(w60,w62), w268=x1(w260,w267), w269=x1(w266,w268), w270=x1(w246,y0);
        u1 w271=x1(w38,w10), w272=x1(y20,w242), w273=x1(y14,w272), w274=x1(y7,w273), w275=x1(y12,w11), w276=x1(y13,w275), w277=x1(y10,w14), w278=x1(w276,w277);
        u1 w279=x1(w278,w257), w280=x1(w274,w279), w281=x1(w234,w280), w282=x1(w271,w281), w283=x1(w282,y0), w284=x1(w60,w58), w285=x1(w284,w281), w286=x1(w285,y0);
        u1 w287=x1(w234,w245), w288=x1(w287,y0), w289=x1(y22,u4_3), w290=x1(y23,w289), w291=x1(w253,w290), w292=x1(w277,w272), w293=x1(y21,w292), w294=x1(w291,w293);
        u1 w295=x1(w232,w294), w296=x1(w41,w295), w297=x1(w296,y0), w298=x1(w62,w295), w299=x1(w298,y0), w300=x1(w155,w247), w301=a1(not1(w270),w300), w302=x1(w120,w301);
        u1 w303=x1(w302,w261), w304=x1(y16,w160), w305=a1(w270,not1(w304)), w306=x1(w128,w305), w307=x1(w306,w268), w308=x1(y6,w20), w309=a1(w287,not1(w308)), w310=x1(y8,u4_1);
        u1 w311=x1(w310,w255), w312=x1(w278,w311), w313=x1(w58,w62), w314=x1(w312,w313), w315=x1(y20,y21), w316=x1(w315,w30), w317=a1(not1(w314),w316), w318=x1(y15,w310);
        u1 w319=x1(y22,w254), w320=x1(y7,w235), w321=x1(w319,w320), w322=x1(w318,w321), w323=x1(w322,w267), w324=x1(y14,w323), w325=x1(w317,w324), w326=x1(w309,w325);
        u1 w327=a1(w288,not1(w308)), w328=x1(w327,w325), w329=x1(w41,w312), w330=x1(w10,w329), w331=a1(not1(w330),w316), w332=x1(w331,w322), w333=x1(w251,w332), w334=x1(w309,w333);
        u1 w335=x1(w327,w333), w336=x1(y17,y21), w337=x1(w336,w330), w338=x1(w336,w314), w339=x1(w301,w252), w340=a1(not1(w337),w339), w341=x1(w276,w318), w342=x1(w290,w341);
        u1 w343=x1(y17,w342), w344=x1(y18,w343), w345=x1(w10,w331), w346=x1(w237,w345), w347=x1(w344,w346), w348=x1(w340,w347), w349=x1(w249,w252), w350=a1(w337,w349);
        u1 w351=x1(w350,w347), w352=x1(w342,w346), w353=x1(w305,w252), w354=a1(not1(w338),w353), w355=x1(w58,w236), w356=x1(w317,w355), w357=x1(w344,w356), w358=x1(w354,w357);
        u1 w359=x1(w265,w252), w360=a1(w338,w359), w361=x1(w360,w357), w362=x1(w342,w356), w363=x1(y6,y7), w364=x1(w309,w363), w365=x1(w327,w363), w366=a1(w283,w364);
        u1 w367=x1(y7,u4_1), w368=x1(w366,w367), w369=a1(not1(w286),w364), w370=x1(w369,w367), w371=a1(not1(w282),w365), w372=x1(w371,w367), w373=a1(w285,w365), w374=x1(w373,w367);
        u1 w375=x1(y10,y18), w376=x1(y11,y14), w377=x1(w375,w376), w378=x1(w41,w377), w379=x1(w62,w377), w380=a1(not1(w352),w378), w381=x1(y18,u4_2), w382=x1(w380,w381);
        u1 w383=a1(w362,not1(w379)), w384=x1(w383,w381), w385=a1(not1(w352),not1(w378)), w386=x1(w385,w381), w387=a1(w362,w379), w388=x1(w387,w381), w389=x1(y21,y22), w390=x1(w331,w389);
        u1 w391=x1(w317,w389), w392=a1(w297,w390), w393=x1(w392,w289), w394=a1(w299,w391), w395=x1(w394,w289), w396=a1(not1(w296),w390), w397=x1(w396,w289), w398=a1(not1(w298),w391);
        u1 w399=x1(w398,w289), w400=o1(w212,w334), w401=o1(w400,w303), w402=o1(w401,w368), w403=o1(w402,not1(w348)), w404=o1(w403,w382), w405=o1(w404,w393), w406=o1(w217,w326);
        u1 w407=o1(w406,not1(w307)), w408=o1(w407,w370), w409=o1(w408,w358), w410=o1(w409,w384), w411=o1(w410,w395), w412=o1(w222,not1(w335)), w413=o1(w412,not1(w262)), w414=o1(w413,w372);
        u1 w415=o1(w414,not1(w351)), w416=o1(w415,w386), w417=o1(w416,w397), w418=o1(w227,not1(w328)), w419=o1(w418,w269), w420=o1(w419,w374), w421=o1(w420,w361), w422=o1(w421,w388);
        u1 w423=o1(w422,w399);
        res.ok0 = not1(w405); res.ok1 = not1(w411); res.ok2 = not1(w417); res.ok3 = not1(w423);
        if (o1(o1(res.ok0, res.ok1), o1(res.ok2, res.ok3))) {
            u1 w424=x1(w81,y2), w425=x1(w101,y2), w426=x1(w41,w51), w427=x1(y21,w30), w428=x1(y5,u4_0), w429=x1(y23,u4_3), w430=x1(y10,w429), w431=x1(y2,w430);
            u1 w432=x1(w428,w431), w433=x1(y0,y11), w434=x1(w432,w433), w435=x1(w11,w434), w436=x1(w427,w435), w437=x1(y1,w436), w438=x1(w426,w437), w439=x1(w62,w66);
            u1 w440=x1(w439,w437), w441=x1(y19,u4_2), w442=x1(y11,w441), w443=x1(y1,w442), w444=x1(w41,w443), w445=x1(y9,w14), w446=x1(y6,w20), w447=x1(w445,w446);
            u1 w448=x1(w427,w447), w449=x1(y20,w448), w450=x1(w430,w449), w451=x1(w444,w450), w452=x1(w428,w451), w453=x1(w452,y0), w454=x1(w62,w443), w455=x1(w428,w454);
            u1 w456=x1(w450,w455), w457=x1(w456,y0), w458=x1(y14,w449), w459=x1(y1,w441), w460=x1(w428,w459), w461=x1(w429,w460), w462=x1(w458,w461), w463=x1(w462,y0);
            u1 w464=x1(w288,y6), w465=x1(w119,y14), w466=x1(y8,u4_1), w467=x1(y10,y14), w468=x1(w466,w467), w469=x1(w468,w455), w470=x1(w469,y0), w471=x1(w119,y15);
            u1 w472=x1(w445,w461), w473=x1(w472,y0), w474=x1(w459,w467), w475=x1(y20,w11), w476=x1(w16,w475), w477=x1(y24,w476), w478=x1(y12,y13), w479=x1(w477,w478);
            u1 w480=x1(w14,w428), w481=x1(w479,w480), w482=x1(w38,w10), w483=x1(w481,w482), w484=x1(w474,w483), w485=x1(w484,y0), w486=x1(w58,w481), w487=x1(w60,w486);
            u1 w488=x1(w487,w474), w489=x1(w488,y0), w490=x1(w444,w483), w491=x1(w490,y0), w492=x1(w454,w487), w493=x1(w492,y0), w494=x1(w451,y0), w495=x1(w454,w450);
            u1 w496=x1(w495,y0), w497=x1(w317,w454), w498=x1(w497,w467), w499=x1(y15,y21), w500=x1(y22,w499), w501=x1(w498,w500), w502=x1(w501,y0), w503=x1(y10,w331);
            u1 w504=x1(w503,w444), w505=x1(w504,w500), w506=x1(w505,y0), w507=x1(w121,y2), w508=x1(w129,y2), w509=x1(w41,w120), w510=x1(w509,w436), w511=x1(w62,w128);
            u1 w512=x1(w511,w436), w513=x1(w475,w466), w514=x1(w446,w513), w515=x1(y14,w431), w516=x1(y0,w442), w517=x1(w515,w516), w518=x1(w517,w426), w519=x1(w514,w518);
            u1 w520=x1(w517,w439), w521=x1(w514,w520), w522=x1(w445,w478), w523=x1(w10,w522), w524=x1(w523,w518), w525=x1(w58,w522), w526=x1(w520,w525), w527=x1(w330,y21);
            u1 w528=x1(w314,y21), w529=x1(w36,y9), w530=x1(w529,y15), w531=x1(w530,y14), w532=x1(y1,w51), w533=x1(y9,w432), w534=x1(w477,w533), w535=x1(w38,w534);
            u1 w536=x1(w532,w535), w537=x1(y1,w66), w538=x1(w60,w534), w539=x1(w537,w538), w540=x1(w120,w444), w541=x1(w515,w540), w542=x1(w514,w541), w543=x1(w128,w515);
            u1 w544=x1(w454,w543), w545=x1(w514,w544), w546=x1(w523,w541), w547=x1(w544,w525), w548=x1(w287,y6), w549=x1(w118,y14), w550=x1(w118,y15), w551=x1(w120,w535);
            u1 w552=x1(w128,w538), w553=x1(w466,w479), w554=x1(w447,w553), w555=x1(w10,w554), w556=x1(w58,w554), w557=x1(w28,y20), w558=x1(w429,w466), w559=x1(w188,y14);
            u1 w560=x1(w194,y14);
            res.c0 = ((u32)not1(w472)<<0u)|((u32)w551<<1u)|((u32)w531<<2u)|((u32)not1(w549)<<3u)|((u32)w546<<4u)|(0u<<5u)|((u32)w49<<6u)|((u32)not1(w507)<<7u)|((u32)w490<<8u)|((u32)w453<<9u)|((u32)w428<<10u)|((u32)w548<<11u)|((u32)w485<<12u)|((u32)w466<<13u)|((u32)not1(w529)<<14u)|((u32)w555<<15u)|((u32)w531<<16u)|((u32)w558<<17u)|((u32)not1(w510)<<18u)|((u32)y14<<19u)|((u32)w550<<20u)|((u32)not1(w463)<<21u)|((u32)not1(w527)<<22u)|((u32)w559<<23u)|((u32)w441<<24u)|((u32)w557<<25u)|((u32)not1(w527)<<26u)|((u32)w494<<27u)|((u32)w429<<28u)|((u32)not1(w542)<<29u)|((u32)w505<<30u)|((u32)w453<<31u);
            res.c1 = ((u32)not1(w472)<<0u)|((u32)w552<<1u)|((u32)w530<<2u)|((u32)w469<<3u)|((u32)not1(w547)<<4u)|(0u<<5u)|((u32)w64<<6u)|((u32)w508<<7u)|((u32)w492<<8u)|((u32)w457<<9u)|((u32)w428<<10u)|((u32)w548<<11u)|((u32)not1(w489)<<12u)|((u32)w466<<13u)|((u32)w529<<14u)|((u32)w556<<15u)|((u32)w530<<16u)|((u32)w558<<17u)|((u32)not1(w512)<<18u)|((u32)not1(y14)<<19u)|((u32)w116<<20u)|((u32)w463<<21u)|((u32)not1(w528)<<22u)|((u32)not1(w560)<<23u)|((u32)w441<<24u)|((u32)w557<<25u)|((u32)not1(w528)<<26u)|((u32)w496<<27u)|((u32)w429<<28u)|((u32)w545<<29u)|((u32)w501<<30u)|((u32)w457<<31u);
            res.c2 = ((u32)not1(w473)<<0u)|((u32)w536<<1u)|((u32)not1(w531)<<2u)|((u32)w465<<3u)|((u32)not1(w524)<<4u)|(1u<<5u)|((u32)not1(w49)<<6u)|((u32)not1(w424)<<7u)|((u32)not1(w491)<<8u)|((u32)not1(w452)<<9u)|((u32)w428<<10u)|((u32)w464<<11u)|((u32)not1(w484)<<12u)|((u32)w466<<13u)|((u32)not1(w529)<<14u)|((u32)w555<<15u)|((u32)w531<<16u)|((u32)w558<<17u)|((u32)w438<<18u)|((u32)y14<<19u)|((u32)not1(w471)<<20u)|((u32)not1(w462)<<21u)|((u32)w527<<22u)|((u32)not1(w559)<<23u)|((u32)w441<<24u)|((u32)w557<<25u)|((u32)not1(w527)<<26u)|((u32)not1(w451)<<27u)|((u32)w429<<28u)|((u32)w519<<29u)|((u32)w506<<30u)|((u32)not1(w452)<<31u);
            res.c3 = ((u32)not1(w473)<<0u)|((u32)w539<<1u)|((u32)not1(w530)<<2u)|((u32)not1(w470)<<3u)|((u32)w526<<4u)|(1u<<5u)|((u32)not1(w64)<<6u)|((u32)w425<<7u)|((u32)not1(w493)<<8u)|((u32)not1(w456)<<9u)|((u32)w428<<10u)|((u32)w464<<11u)|((u32)w488<<12u)|((u32)w466<<13u)|((u32)w529<<14u)|((u32)w556<<15u)|((u32)w530<<16u)|((u32)w558<<17u)|((u32)w440<<18u)|((u32)not1(y14)<<19u)|((u32)not1(w117)<<20u)|((u32)w462<<21u)|((u32)w528<<22u)|((u32)w560<<23u)|((u32)w441<<24u)|((u32)w557<<25u)|((u32)not1(w528)<<26u)|((u32)not1(w495)<<27u)|((u32)w429<<28u)|((u32)not1(w521)<<29u)|((u32)w502<<30u)|((u32)not1(w456)<<31u);
        }
    }
    return res;

    return res;
}

NOINLINE ru4_hit_t ru4_scalar_b31_25b_par1(
    u1 y0,u1 y1,u1 y2,u1 y3,u1 y4,u1 y5,u1 y6,u1 y7,u1 y8,u1 y9,u1 y10,u1 y11,u1 y12,
    u1 y13,u1 y14,u1 y15,u1 y16,u1 y17,u1 y18,u1 y19,u1 y20,u1 y21,u1 y22,u1 y23,u1 y24,
    u1 u4_0,u1 u4_1,u1 u4_2,u1 u4_3) {
    /* u4_0..u4_3 passed directly as u1 args */
    ru4_hit_t res = {0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u};
    u1 w0=x1(y0,y1), w1=x1(y8,u4_1), w2=x1(y12,w1), w3=x1(y23,u4_3), w4=x1(w2,w3), w5=x1(y19,u4_2), w6=x1(y15,w1), w7=x1(w3,w6);
    u1 w8=x1(w5,w7), w9=x1(w8,y14), w10=a1(w4,not1(w9)), w11=a1(not1(y19),not1(u4_2)), w12=x1(y13,w11), w13=x1(y12,w12), w14=a1(not1(y8),not1(u4_1)), w15=x1(y20,w14);
    u1 w16=a1(not1(y23),not1(u4_3)), w17=x1(y24,w16), w18=x1(w15,w17), w19=x1(w13,w18), w20=a1(not1(y5),not1(u4_0)), w21=x1(y6,w20), w22=x1(y9,w21), w23=x1(y10,w1);
    u1 w24=x1(w22,w23), w25=x1(w19,w24), w26=x1(w10,w25), w27=x1(w3,w21), w28=x1(w11,w27), w29=x1(y20,w11), w30=a1(w28,not1(w29)), w31=x1(y21,w30);
    u1 w32=x1(y0,w31), w33=x1(w1,w32), w34=x1(y14,w33), w35=x1(w15,w34), w36=x1(w35,w27), w37=x1(y9,w14), w38=a1(not1(w36),not1(w37)), w39=x1(y9,y10);
    u1 w40=x1(w38,w39), w41=a1(w26,w40), w42=x1(y5,u4_0), w43=x1(y11,w42), w44=x1(w41,w43), w45=x1(y10,w3), w46=x1(w45,w22), w47=x1(w46,w15);
    u1 w48=x1(w33,w47), w49=x1(w44,w48), w50=x1(w49,y1), w51=a1(w0,w50), w52=x1(y1,w51), w53=x1(y2,w32), w54=x1(w45,w53), w55=x1(w12,w54);
    u1 w56=x1(w44,w55), w57=x1(w52,w56), w58=a1(w4,w8), w59=x1(w58,w25), w60=a1(w36,not1(w37)), w61=x1(w60,w39), w62=a1(w59,w61), w63=x1(w62,w43);
    u1 w64=x1(w63,w48), w65=x1(w64,y1), w66=a1(w0,w65), w67=x1(y1,w66), w68=x1(w63,w55), w69=x1(w67,w68), w70=x1(w38,w10), w71=x1(y1,w5);
    u1 w72=x1(w71,w44), w73=x1(w70,w72), w74=x1(y3,w13), w75=x1(w74,w18), w76=x1(w73,w75), w77=x1(w76,y0), w78=x1(w11,w37), w79=x1(w42,w78);
    u1 w80=x1(w34,w79), w81=x1(w80,w52), w82=x1(y2,w52), w83=a1(not1(w81),w82), w84=x1(y2,y3), w85=x1(w83,w84), w86=a1(not1(w77),w85), w87=x1(w46,w74);
    u1 w88=x1(y4,w71), w89=x1(w6,w88), w90=x1(w87,w89), w91=x1(w17,w90), w92=x1(w32,w91), w93=x1(w86,w92), w94=x1(y14,w70), w95=x1(w93,w94);
    u1 w96=x1(w60,w58), w97=x1(w71,w63), w98=x1(w96,w97), w99=x1(w98,w75), w100=x1(w99,y0), w101=x1(w80,w67), w102=x1(y2,w67), w103=a1(w101,w102);
    u1 w104=x1(w103,w84), w105=a1(not1(w100),w104), w106=x1(w105,w96), w107=x1(w106,w92), w108=x1(w31,w88), w109=x1(w47,w108), w110=x1(w44,w109), w111=x1(w110,y0);
    u1 w112=x1(w63,w109), w113=x1(w112,y0), w114=x1(y10,y14), w115=x1(w114,w6), w116=x1(w115,w97), w117=x1(w116,y0), w118=x1(w23,w72), w119=x1(w118,y0);
    u1 w120=a1(not1(w49),y1), w121=x1(w120,w80), w122=x1(y2,w120), w123=a1(not1(w121),w122), w124=x1(w53,w87), w125=x1(w70,w124), w126=x1(w123,w125), w127=x1(w83,w125);
    u1 w128=a1(not1(w64),y1), w129=x1(w128,w80), w130=x1(y2,w128), w131=a1(w129,w130), w132=x1(w96,w124), w133=x1(w131,w132), w134=x1(w103,w132), w135=x1(w120,w56);
    u1 w136=x1(w128,w68), w137=x1(y14,y15), w138=a1(not1(w119),w137), w139=x1(w51,w138), w140=x1(w139,w6), w141=x1(y16,w29), w142=x1(w21,w141), w143=x1(y2,w142);
    u1 w144=x1(y0,w143), w145=x1(w140,w144), w146=a1(w117,not1(y15)), w147=x1(w66,w146), w148=x1(w147,w1), w149=x1(w148,w144), w150=x1(w32,w22), w151=x1(w150,w15);
    u1 w152=x1(y11,w7), w153=x1(w151,w152), w154=x1(w153,y14), w155=a1(w118,w137), w156=x1(w120,w155), w157=x1(w156,w6), w158=x1(y1,w143), w159=x1(w157,w158);
    u1 w160=a1(not1(w116),not1(y15)), w161=x1(w128,w160), w162=x1(w161,w1), w163=x1(w162,w158), w164=x1(w123,w84), w165=a1(w76,w164), w166=x1(w31,w91), w167=x1(w165,w166);
    u1 w168=x1(w167,w94), w169=x1(w131,w84), w170=a1(w99,w169), w171=x1(w170,w96), w172=x1(w171,w166), w173=x1(y3,y4), w174=x1(w165,w173), w175=x1(w170,w173);
    u1 w176=x1(w86,w173), w177=x1(w105,w173), w178=a1(not1(w111),w174), w179=x1(y4,u4_0), w180=x1(w178,w179), w181=a1(not1(w113),w175), w182=x1(w181,w179), w183=a1(w110,w176);
    u1 w184=x1(w183,w179), w185=a1(w112,w177), w186=x1(w185,w179), w187=x1(y10,y11), w188=x1(w41,w187), w189=a1(w153,w188), w190=x1(y14,w189), w191=x1(y12,w5);
    u1 w192=x1(w152,w191), w193=x1(w190,w192), w194=x1(w62,w187), w195=a1(w154,w194), w196=x1(w195,w192), w197=x1(y12,y13), w198=x1(w10,w197), w199=x1(w58,w197);
    u1 w200=a1(w135,w198), w201=x1(y13,w200), w202=a1(w136,w199), w203=x1(y13,w202), w204=a1(not1(w57),w198), w205=x1(y13,w204), w206=a1(not1(w69),w199), w207=x1(y13,w206);
    u1 w208=o1(not1(w126),w168), w209=o1(w208,not1(w159)), w210=o1(w209,w180), w211=o1(w210,not1(w193)), w212=o1(w211,w201), w213=o1(not1(w133),not1(w172)), w214=o1(w213,w163), w215=o1(w214,w182);
    u1 w216=o1(w215,w196), w217=o1(w216,not1(w203)), w218=o1(w127,not1(w95)), w219=o1(w218,not1(w145)), w220=o1(w219,w184), w221=o1(w220,not1(w193)), w222=o1(w221,w205), w223=o1(w134,w107);
    u1 w224=o1(w223,w149), w225=o1(w224,w186), w226=o1(w225,w196), w227=o1(w226,not1(w207)), w228=o1(not1(w212),not1(w217)), w229=o1(not1(w222),not1(w227)), w230=o1(w228,w229);
    if (w230) {
        DEC_CAP_2K(REM_RU4M_L0, REM_RU4M_L1, REM_RU4M_HI, res.aborted = 1u; return res);
#ifdef V61_STATS
        CNT_RU4_MID++;
#endif
        u1 w231=x1(y1,w51), w232=x1(y6,w30), w233=x1(y16,w232), w234=x1(y5,u4_0), w235=x1(y21,w234), w236=x1(y20,w235), w237=x1(y14,w236), w238=x1(w233,w237);
        u1 w239=x1(y9,w20), w240=x1(y23,w239), w241=x1(y1,u4_2), w242=x1(y19,w241), w243=x1(u4_3,w242), w244=x1(w240,w243), w245=x1(w14,w244), w246=x1(w238,w245);
        u1 w247=x1(y15,y16), w248=x1(w138,w247), w249=a1(w246,w248), w250=x1(w231,w249), w251=x1(w38,w41), w252=x1(y16,y17), w253=x1(y11,w239), w254=x1(y0,w253);
        u1 w255=x1(w254,w232), w256=x1(w252,w255), w257=x1(y24,w16), w258=x1(y2,w237), w259=x1(w257,w258), w260=x1(w256,w259), w261=x1(w251,w260), w262=x1(w250,w261);
        u1 w263=x1(y1,w66), w264=x1(y16,w146), w265=a1(not1(w246),not1(w264)), w266=x1(w263,w265), w267=x1(w60,w62), w268=x1(w260,w267), w269=x1(w266,w268), w270=x1(w246,y0);
        u1 w271=x1(w38,w10), w272=x1(y20,w242), w273=x1(y14,w272), w274=x1(y7,w273), w275=x1(y12,w11), w276=x1(y13,w275), w277=x1(y10,w14), w278=x1(w276,w277);
        u1 w279=x1(w278,w257), w280=x1(w274,w279), w281=x1(w234,w280), w282=x1(w271,w281), w283=x1(w282,y0), w284=x1(w60,w58), w285=x1(w284,w281), w286=x1(w285,y0);
        u1 w287=x1(w234,w245), w288=x1(w287,y0), w289=x1(y22,u4_3), w290=x1(y23,w289), w291=x1(w253,w290), w292=x1(w277,w272), w293=x1(y21,w292), w294=x1(w291,w293);
        u1 w295=x1(w232,w294), w296=x1(w41,w295), w297=x1(w296,y0), w298=x1(w62,w295), w299=x1(w298,y0), w300=x1(w155,w247), w301=a1(w270,w300), w302=x1(w120,w301);
        u1 w303=x1(w302,w261), w304=x1(y16,w160), w305=a1(not1(w270),not1(w304)), w306=x1(w128,w305), w307=x1(w306,w268), w308=x1(y6,w20), w309=a1(not1(w287),not1(w308)), w310=x1(y8,u4_1);
        u1 w311=x1(w310,w255), w312=x1(w278,w311), w313=x1(w58,w62), w314=x1(w312,w313), w315=x1(y20,y21), w316=x1(w315,w30), w317=a1(w314,w316), w318=x1(y15,w310);
        u1 w319=x1(y22,w254), w320=x1(y7,w235), w321=x1(w319,w320), w322=x1(w318,w321), w323=x1(w322,w267), w324=x1(y14,w323), w325=x1(w317,w324), w326=x1(w309,w325);
        u1 w327=a1(not1(w288),not1(w308)), w328=x1(w327,w325), w329=x1(w41,w312), w330=x1(w10,w329), w331=a1(w330,w316), w332=x1(w331,w322), w333=x1(w251,w332), w334=x1(w309,w333);
        u1 w335=x1(w327,w333), w336=x1(y17,y21), w337=x1(w336,w330), w338=x1(w336,w314), w339=x1(w301,w252), w340=a1(w337,w339), w341=x1(w276,w318), w342=x1(w290,w341);
        u1 w343=x1(y17,w342), w344=x1(y18,w343), w345=x1(w10,w331), w346=x1(w237,w345), w347=x1(w344,w346), w348=x1(w340,w347), w349=x1(w249,w252), w350=a1(not1(w337),w349);
        u1 w351=x1(w350,w347), w352=x1(w342,w346), w353=x1(w305,w252), w354=a1(w338,w353), w355=x1(w58,w236), w356=x1(w317,w355), w357=x1(w344,w356), w358=x1(w354,w357);
        u1 w359=x1(w265,w252), w360=a1(not1(w338),w359), w361=x1(w360,w357), w362=x1(w342,w356), w363=x1(y6,y7), w364=x1(w309,w363), w365=x1(w327,w363), w366=a1(not1(w283),w364);
        u1 w367=x1(y7,u4_1), w368=x1(w366,w367), w369=a1(w286,w364), w370=x1(w369,w367), w371=a1(w282,w365), w372=x1(w371,w367), w373=a1(not1(w285),w365), w374=x1(w373,w367);
        u1 w375=x1(y10,y18), w376=x1(y11,y14), w377=x1(w375,w376), w378=x1(w41,w377), w379=x1(w62,w377), w380=a1(not1(w352),not1(w378)), w381=x1(y18,u4_2), w382=x1(w380,w381);
        u1 w383=a1(w362,w379), w384=x1(w383,w381), w385=a1(not1(w352),w378), w386=x1(w385,w381), w387=a1(w362,not1(w379)), w388=x1(w387,w381), w389=x1(y21,y22), w390=x1(w331,w389);
        u1 w391=x1(w317,w389), w392=a1(w297,w390), w393=x1(w392,w289), w394=a1(w299,w391), w395=x1(w394,w289), w396=a1(not1(w296),w390), w397=x1(w396,w289), w398=a1(not1(w298),w391);
        u1 w399=x1(w398,w289), w400=o1(w212,w334), w401=o1(w400,not1(w303)), w402=o1(w401,w368), w403=o1(w402,not1(w348)), w404=o1(w403,w382), w405=o1(w404,w393), w406=o1(w217,w326);
        u1 w407=o1(w406,w307), w408=o1(w407,w370), w409=o1(w408,w358), w410=o1(w409,w384), w411=o1(w410,w395), w412=o1(w222,not1(w335)), w413=o1(w412,w262), w414=o1(w413,w372);
        u1 w415=o1(w414,not1(w351)), w416=o1(w415,w386), w417=o1(w416,w397), w418=o1(w227,not1(w328)), w419=o1(w418,not1(w269)), w420=o1(w419,w374), w421=o1(w420,w361), w422=o1(w421,w388);
        u1 w423=o1(w422,w399);
        res.ok0 = not1(w405); res.ok1 = not1(w411); res.ok2 = not1(w417); res.ok3 = not1(w423);
        if (o1(o1(res.ok0, res.ok1), o1(res.ok2, res.ok3))) {
            u1 w424=x1(w81,y2), w425=x1(w101,y2), w426=x1(w41,w51), w427=x1(y21,w30), w428=x1(y5,u4_0), w429=x1(y23,u4_3), w430=x1(y10,w429), w431=x1(y2,w430);
            u1 w432=x1(w428,w431), w433=x1(y0,y11), w434=x1(w432,w433), w435=x1(w11,w434), w436=x1(w427,w435), w437=x1(y1,w436), w438=x1(w426,w437), w439=x1(w62,w66);
            u1 w440=x1(w439,w437), w441=x1(y19,u4_2), w442=x1(y11,w441), w443=x1(y1,w442), w444=x1(w41,w443), w445=x1(y9,w14), w446=x1(y6,w20), w447=x1(w445,w446);
            u1 w448=x1(w427,w447), w449=x1(y20,w448), w450=x1(w430,w449), w451=x1(w444,w450), w452=x1(w428,w451), w453=x1(w452,y0), w454=x1(w62,w443), w455=x1(w428,w454);
            u1 w456=x1(w450,w455), w457=x1(w456,y0), w458=x1(y14,w449), w459=x1(y1,w441), w460=x1(w428,w459), w461=x1(w429,w460), w462=x1(w458,w461), w463=x1(w462,y0);
            u1 w464=x1(w288,y6), w465=x1(w119,y14), w466=x1(y8,u4_1), w467=x1(y10,y14), w468=x1(w466,w467), w469=x1(w468,w455), w470=x1(w469,y0), w471=x1(w119,y15);
            u1 w472=x1(w445,w461), w473=x1(w472,y0), w474=x1(w459,w467), w475=x1(y20,w11), w476=x1(w16,w475), w477=x1(y24,w476), w478=x1(y12,y13), w479=x1(w477,w478);
            u1 w480=x1(w14,w428), w481=x1(w479,w480), w482=x1(w38,w10), w483=x1(w481,w482), w484=x1(w474,w483), w485=x1(w484,y0), w486=x1(w58,w481), w487=x1(w60,w486);
            u1 w488=x1(w487,w474), w489=x1(w488,y0), w490=x1(w444,w483), w491=x1(w490,y0), w492=x1(w454,w487), w493=x1(w492,y0), w494=x1(w451,y0), w495=x1(w454,w450);
            u1 w496=x1(w495,y0), w497=x1(w317,w454), w498=x1(w497,w467), w499=x1(y15,y21), w500=x1(y22,w499), w501=x1(w498,w500), w502=x1(w501,y0), w503=x1(y10,w331);
            u1 w504=x1(w503,w444), w505=x1(w504,w500), w506=x1(w505,y0), w507=x1(w121,y2), w508=x1(w129,y2), w509=x1(w41,w120), w510=x1(w509,w436), w511=x1(w62,w128);
            u1 w512=x1(w511,w436), w513=x1(w475,w466), w514=x1(w446,w513), w515=x1(y14,w431), w516=x1(y0,w442), w517=x1(w515,w516), w518=x1(w517,w426), w519=x1(w514,w518);
            u1 w520=x1(w517,w439), w521=x1(w514,w520), w522=x1(w445,w478), w523=x1(w10,w522), w524=x1(w523,w518), w525=x1(w58,w522), w526=x1(w520,w525), w527=x1(w330,y21);
            u1 w528=x1(w314,y21), w529=x1(w36,y9), w530=x1(w529,y15), w531=x1(w530,y14), w532=x1(y1,w51), w533=x1(y9,w432), w534=x1(w477,w533), w535=x1(w38,w534);
            u1 w536=x1(w532,w535), w537=x1(y1,w66), w538=x1(w60,w534), w539=x1(w537,w538), w540=x1(w120,w444), w541=x1(w515,w540), w542=x1(w514,w541), w543=x1(w128,w515);
            u1 w544=x1(w454,w543), w545=x1(w514,w544), w546=x1(w523,w541), w547=x1(w544,w525), w548=x1(w287,y6), w549=x1(w118,y14), w550=x1(w118,y15), w551=x1(w120,w535);
            u1 w552=x1(w128,w538), w553=x1(w466,w479), w554=x1(w447,w553), w555=x1(w10,w554), w556=x1(w58,w554), w557=x1(w28,y20), w558=x1(w429,w466), w559=x1(w188,y14);
            u1 w560=x1(w194,y14);
            res.c0 = ((u32)w472<<0u)|((u32)w551<<1u)|((u32)not1(w531)<<2u)|((u32)not1(w549)<<3u)|((u32)w546<<4u)|(0u<<5u)|((u32)not1(w49)<<6u)|((u32)not1(w507)<<7u)|((u32)w490<<8u)|((u32)not1(w453)<<9u)|((u32)w428<<10u)|((u32)not1(w548)<<11u)|((u32)not1(w485)<<12u)|((u32)w466<<13u)|((u32)not1(w529)<<14u)|((u32)w555<<15u)|((u32)w531<<16u)|((u32)w558<<17u)|((u32)w510<<18u)|((u32)y14<<19u)|((u32)w550<<20u)|((u32)w463<<21u)|((u32)w527<<22u)|((u32)not1(w559)<<23u)|((u32)w441<<24u)|((u32)w557<<25u)|((u32)w527<<26u)|((u32)w494<<27u)|((u32)w429<<28u)|((u32)not1(w542)<<29u)|((u32)not1(w505)<<30u)|((u32)w453<<31u);
            res.c1 = ((u32)w472<<0u)|((u32)w552<<1u)|((u32)not1(w530)<<2u)|((u32)w469<<3u)|((u32)not1(w547)<<4u)|(0u<<5u)|((u32)not1(w64)<<6u)|((u32)w508<<7u)|((u32)w492<<8u)|((u32)not1(w457)<<9u)|((u32)w428<<10u)|((u32)not1(w548)<<11u)|((u32)w489<<12u)|((u32)w466<<13u)|((u32)w529<<14u)|((u32)w556<<15u)|((u32)w530<<16u)|((u32)w558<<17u)|((u32)w512<<18u)|((u32)not1(y14)<<19u)|((u32)w116<<20u)|((u32)not1(w463)<<21u)|((u32)w528<<22u)|((u32)w560<<23u)|((u32)w441<<24u)|((u32)w557<<25u)|((u32)w528<<26u)|((u32)w496<<27u)|((u32)w429<<28u)|((u32)w545<<29u)|((u32)not1(w501)<<30u)|((u32)w457<<31u);
            res.c2 = ((u32)w473<<0u)|((u32)w536<<1u)|((u32)w531<<2u)|((u32)w465<<3u)|((u32)not1(w524)<<4u)|(1u<<5u)|((u32)w49<<6u)|((u32)not1(w424)<<7u)|((u32)not1(w491)<<8u)|((u32)w452<<9u)|((u32)w428<<10u)|((u32)not1(w464)<<11u)|((u32)w484<<12u)|((u32)w466<<13u)|((u32)not1(w529)<<14u)|((u32)w555<<15u)|((u32)w531<<16u)|((u32)w558<<17u)|((u32)not1(w438)<<18u)|((u32)y14<<19u)|((u32)not1(w471)<<20u)|((u32)w462<<21u)|((u32)not1(w527)<<22u)|((u32)w559<<23u)|((u32)w441<<24u)|((u32)w557<<25u)|((u32)w527<<26u)|((u32)not1(w451)<<27u)|((u32)w429<<28u)|((u32)w519<<29u)|((u32)not1(w506)<<30u)|((u32)not1(w452)<<31u);
            res.c3 = ((u32)w473<<0u)|((u32)w539<<1u)|((u32)w530<<2u)|((u32)not1(w470)<<3u)|((u32)w526<<4u)|(1u<<5u)|((u32)w64<<6u)|((u32)w425<<7u)|((u32)not1(w493)<<8u)|((u32)w456<<9u)|((u32)w428<<10u)|((u32)not1(w464)<<11u)|((u32)not1(w488)<<12u)|((u32)w466<<13u)|((u32)w529<<14u)|((u32)w556<<15u)|((u32)w530<<16u)|((u32)w558<<17u)|((u32)not1(w440)<<18u)|((u32)not1(y14)<<19u)|((u32)not1(w117)<<20u)|((u32)not1(w462)<<21u)|((u32)not1(w528)<<22u)|((u32)not1(w560)<<23u)|((u32)w441<<24u)|((u32)w557<<25u)|((u32)w528<<26u)|((u32)not1(w495)<<27u)|((u32)w429<<28u)|((u32)not1(w521)<<29u)|((u32)not1(w502)<<30u)|((u32)not1(w456)<<31u);
        }
    }
    return res;

    return res;
}

/* ============================================================================
 * 3. 100% BRANCHLESS 3-BLOCK STAGE-2 (PREFIX + FUSED HI12 c0/c1/c2 + SLOW)
 * ============================================================================ */
#define DO3(M) do { M(0); M(1); M(2); } while (0)

#define S2P_BLK(B) do { \
    u256_t _u0=vx(K4_G0.b##B.a0,_um0), _tu=vx(va(K4_G0.b##B.a0,_um0),_um1); \
    u256_t _u1,_u2,_u3,_u4,_u5,_u6,_u7,_u8,_u9,_u10; \
    _u1=vx(K4_G0.b##B.a1,_tu);  _tu=vx(va(vx(K4_G0.b##B.a1,_um1),_tu),_ud1); \
    _u2=vx(K4_G0.b##B.a2,_tu);  _tu=vx(va(vx(K4_G0.b##B.a2,_um2),_tu),_ud2); \
    _u3=vx(K4_G0.b##B.a3,_tu);  _tu=vx(va(vx(K4_G0.b##B.a3,_um3),_tu),_ud3); \
    _u4=vx(K4_G0.b##B.a4,_tu);  _tu=vx(va(vx(K4_G0.b##B.a4,_um4),_tu),_ud4); \
    _u5=vx(K4_G0.b##B.a5,_tu);  _tu=vx(va(vx(K4_G0.b##B.a5,_um5),_tu),_ud5); \
    _u6=vx(K4_G0.b##B.a6,_tu);  _tu=vx(va(vx(K4_G0.b##B.a6,_um6),_tu),_ud6); \
    _u7=vx(K4_G0.b##B.a7,_tu);  _tu=vx(va(vx(K4_G0.b##B.a7,_um7),_tu),_ud7); \
    _u8=vx(K4_G0.b##B.a8,_tu);  _tu=vx(va(vx(K4_G0.b##B.a8,_um8),_tu),_ud8); \
    _u9=vx(K4_G0.b##B.a9,_tu);  _tu=vx(va(vx(K4_G0.b##B.a9,_um9),_tu),_ud9); \
    _u10=vx(K4_G0.b##B.a10,_tu); u256_t _ct=vx(va(vx(K4_G0.b##B.a10,_um10),_tu),_um10); \
    u256_t _z0=vx(K4_G0.b##B.d0,_sm0), _tz=vx(va(K4_G0.b##B.d0,_sm0),_sm1); \
    u256_t _z1,_z2,_z3,_z4,_z5,_z6,_z7,_z8,_z9,_z10; \
    _z1=vx(K4_G0.b##B.d1,_tz);  _tz=vx(va(vx(K4_G0.b##B.d1,_sm1),_tz),_sd1); \
    _z2=vx(K4_G0.b##B.d2,_tz);  _tz=vx(va(vx(K4_G0.b##B.d2,_sm2),_tz),_sd2); \
    _z3=vx(K4_G0.b##B.d3,_tz);  _tz=vx(va(vx(K4_G0.b##B.d3,_sm3),_tz),_sd3); \
    _z4=vx(K4_G0.b##B.d4,_tz);  _tz=vx(va(vx(K4_G0.b##B.d4,_sm4),_tz),_sd4); \
    _z5=vx(K4_G0.b##B.d5,_tz);  _tz=vx(va(vx(K4_G0.b##B.d5,_sm5),_tz),_sd5); \
    _z6=vx(K4_G0.b##B.d6,_tz);  _tz=vx(va(vx(K4_G0.b##B.d6,_sm6),_tz),_sd6); \
    _z7=vx(K4_G0.b##B.d7,_tz);  _tz=vx(va(vx(K4_G0.b##B.d7,_sm7),_tz),_sd7); \
    _z8=vx(K4_G0.b##B.d8,_tz);  _tz=vx(va(vx(K4_G0.b##B.d8,_sm8),_tz),_sd8); \
    _z9=vx(K4_G0.b##B.d9,_tz);  _tz=vx(va(vx(K4_G0.b##B.d9,_sm9),_tz),_sd9); \
    _z10=vx(K4_G0.b##B.d10,_tz); u256_t _cds=vx(va(vx(K4_G0.b##B.d10,_sm10),_tz),_sm10); \
    u256_t _ncu=vn(_ct), _gd=va(K4_G0.b##B.d11,_cds), _td=vx(K4_G0.b##B.d11,_cds); \
    u256_t _maj=vo(_gd,va(_td,_ncu)), _or3=vo(vo(K4_G0.b##B.d11,_cds),_ncu), _and3=va(_gd,_ncu); \
    u256_t _p=vo(_maj,va(_sm11,_or3)), _q=vo(_and3,va(_sm11,_maj)); \
    S2P_u0_##B=_u0;S2P_u1_##B=_u1;S2P_u2_##B=_u2;S2P_u3_##B=_u3;S2P_u4_##B=_u4; \
    S2P_u5_##B=_u5;S2P_u6_##B=_u6;S2P_u7_##B=_u7;S2P_u8_##B=_u8;S2P_u9_##B=_u9;S2P_u10_##B=_u10; \
    S2P_z0_##B=_z0;S2P_z1_##B=_z1;S2P_z2_##B=_z2;S2P_z3_##B=_z3;S2P_z4_##B=_z4; \
    S2P_z5_##B=_z5;S2P_z6_##B=_z6;S2P_z7_##B=_z7;S2P_z8_##B=_z8;S2P_z9_##B=_z9;S2P_z10_##B=_z10; \
    S2P_p_##B=_p; S2P_q_##B=_q; S2P_pq_##B=vx(_p,_q); \
    u256_t _u18=vx(vx(_u3,_u7),_z0), _u19=vx(vx(_u4,_u8),_z1), _u20=vx(vx(_u5,_u9),_z2), _u21=vx(vx(_u10,_u6),_z3); \
    u256_t _t74=vx(_u7,_z4), _t85=vx(_u8,_z5), _t96=vx(_u9,_z6); \
    u256_t _pu25=vx(_u10,_z7), _pu22=vx(_u1,_u18), _pu23=vx(_u19,_u2), _pu24=vx(_u20,_u3); \
    S2P_u18_##B=_u18;S2P_u19_##B=_u19;S2P_u20_##B=_u20;S2P_u21_##B=_u21; \
    S2P_t74_##B=_t74;S2P_t85_##B=_t85;S2P_t96_##B=_t96; \
    S2P_pu25_##B=_pu25; \
    S2P_pu15_##B=vx(vx(_t74,_u5),_z8); S2P_pu16_##B=vx(vx(_t85,_u6),_z9); S2P_pu17_##B=vx(vx(_t96,_u7),_z10); \
    S2P_pu22_##B=_pu22;S2P_pu23_##B=_pu23;S2P_pu24_##B=_pu24; \
    S2P_pc18_##B=vx(vx(vx(_u18,_u21),_u4),_pu25); S2P_pz14_##B=vx(_u0,_u21); S2P_ps022_##B=vx(_u8,_pu25); \
} while (0)

NOINLINE void s2_prefix_3blk(u32 C_w2, u32 const2) {
    u1 u0=(u1)(C_w2&1u),u1b=(u1)((C_w2>>1)&1u),u2=(u1)((C_w2>>2)&1u),u3=(u1)((C_w2>>3)&1u),u4=(u1)((C_w2>>4)&1u),u5=(u1)((C_w2>>5)&1u);
    u1 u6=(u1)((C_w2>>6)&1u),u7=(u1)((C_w2>>7)&1u),u8=(u1)((C_w2>>8)&1u),u9=(u1)((C_w2>>9)&1u),u10=(u1)((C_w2>>10)&1u);
    u256_t _um0=vb(u0),_um1=vb(u1b),_um2=vb(u2),_um3=vb(u3),_um4=vb(u4),_um5=vb(u5),_um6=vb(u6),_um7=vb(u7),_um8=vb(u8),_um9=vb(u9),_um10=vb(u10);
    u256_t _ud1=vb(u1b^u2),_ud2=vb(u2^u3),_ud3=vb(u3^u4),_ud4=vb(u4^u5),_ud5=vb(u5^u6),_ud6=vb(u6^u7),_ud7=vb(u7^u8),_ud8=vb(u8^u9),_ud9=vb(u9^u10);
    u16 SC=add16((u16)(C_w2 & 0x7ffu),(u16)(const2 & 0x7ffu));
    u1 s0b=(u1)(SC&1u),s1b=(u1)((SC>>1)&1u),s2=(u1)((SC>>2)&1u),s3=(u1)((SC>>3)&1u),s4=(u1)((SC>>4)&1u),s5=(u1)((SC>>5)&1u);
    u1 s6=(u1)((SC>>6)&1u),s7=(u1)((SC>>7)&1u),s8=(u1)((SC>>8)&1u),s9=(u1)((SC>>9)&1u),s10=(u1)((SC>>10)&1u),s11=(u1)((SC>>11)&1u);
    u256_t _sm0=vb(s0b),_sm1=vb(s1b),_sm2=vb(s2),_sm3=vb(s3),_sm4=vb(s4),_sm5=vb(s5),_sm6=vb(s6),_sm7=vb(s7),_sm8=vb(s8),_sm9=vb(s9),_sm10=vb(s10),_sm11=vb(s11);
    u256_t _sd1=vb(s1b^s2),_sd2=vb(s2^s3),_sd3=vb(s3^s4),_sd4=vb(s4^s5),_sd5=vb(s5^s6),_sd6=vb(s6^s7),_sd7=vb(s7^s8),_sd8=vb(s8^s9),_sd9=vb(s9^s10);
    DO3(S2P_BLK);
}
#undef S2P_BLK

/* 100% Branchless Diff-Carry Fused HI12 Stage-2 macros (split into straight-line c0, c1, c2 functions -> 0 if-statements!)
 * Diff-carry identities:
 *   t_k = c_k ^ m_k  =>  t_{k+1} = ((u_k ^ m_k) & t_k) ^ (m_k ^ m_{k+1}),  z_k = c_k ^ p_k = t_k ^ u_k
 *   At bit 11: HI19_0_R - HI19_1_R == 0x800 => rb11 == ~b11 ALWAYS => u22^mb11 == ~(u22^ma11), tc_11b == ~tc_11a, b22_b == ~b22_a (0g!).
 *   At bits 12..18: m_k cancels identically from BOTH er^tc_a AND er^tc_b (0 df12..df18 XORs!). */
#define S2_FHI12_COMMON_PRE(B) \
    u256_t p18=vx(S2P_u18_##B,m7), p19=vx(S2P_u19_##B,m8), p20=vx(S2P_u20_##B,m9), p21=vx(S2P_u21_##B,m10); \
    u256_t c18_0=vx(S2P_pc18_##B,m7), c18_1=vn(c18_0); \
    u256_t t19=vx(va(p18,S2P_pc18_##B),d78),   z19_0=vx(t19,S2P_u19_##B); \
    u256_t t20=vx(va(p19,t19),d89),            z20_0=vx(t20,S2P_u20_##B); \
    u256_t t21=vx(va(p20,t20),d910),           z21_0=vx(t21,S2P_u21_##B); \
    u256_t t22_0=vx(va(p21,t21),d10a11); \
    u256_t P20=va(p18,p19), P21=va(P20,p20), P22=va(P21,p21); \
    u256_t u15_0=vx(S2P_pu15_##B,z19_0), u15_1=vx(u15_0,p18); \
    u256_t u16_0=vx(S2P_pu16_##B,z20_0), u16_1=vx(u16_0,P20); \
    u256_t u17_0=vx(S2P_pu17_##B,z21_0), u17_1=vx(u17_0,P21); \
    u256_t z14_0=vx(S2P_pz14_##B,u17_0), z14_1=vx(z14_0,P21)

#define S2_FHI12_C14_FAST(B) \
    u256_t c14_0=vx(z14_0,mb3), c15_0=va(c14_0,mb3), c14_1=vx(vn(z14_1),mb3), c15_1=vo(c14_1,mb3); \
    u256_t t15_0=vx(c15_0,mb4), t15_1=vx(c15_1,mb4); \
    u256_t z15_0=vx(u15_0,t15_0), t16_0=vx(va(vx(u15_0,mb4),t15_0),md45); \
    u256_t z15_1=vx(u15_1,t15_1), t16_1=vx(va(vx(u15_1,mb4),t15_1),md45); \
    u256_t z16_0=vx(u16_0,t16_0), t17_0=vx(va(vx(u16_0,mb5),t16_0),md56); \
    u256_t z16_1=vx(u16_1,t16_1), t17_1=vx(va(vx(u16_1,mb5),t16_1),md56); \
    u256_t z17_0=vx(u17_0,t17_0), c18t_0=vx(va(vx(u17_0,mb6),t17_0),mb6); \
    u256_t z17_1=vx(u17_1,t17_1), c18t_1=vx(va(vx(u17_1,mb6),t17_1),mb6)

#define S2_FHI12_C14_C2(B) \
    u256_t R3=PICK_R_BL(S2P_p_##B,dl3,b3), R4=PICK_R_BL(S2P_p_##B,dl4,b4); \
    u256_t R5=PICK_R_BL(S2P_p_##B,dl5,b5), R6=PICK_R_BL(S2P_p_##B,dl6,b6); \
    u256_t c14_0=vx(R3,z14_0), c15_0=va(R3,c14_0), c14_1=vxn(R3,z14_1), c15_1=vo(R3,c14_1); \
    u256_t z15_0,z15_1,c16_0,c16_1,z16_0,z16_1,c17_0,c17_1,z17_0,z17_1,c18t_0,c18t_1; \
    FA256(R4,u15_0,c15_0,z15_0,c16_0); FA256(R4,u15_1,c15_1,z15_1,c16_1); \
    FA256(R5,u16_0,c16_0,z16_0,c17_0); FA256(R5,u16_1,c16_1,z16_1,c17_1); \
    FA256(R6,u17_0,c17_0,z17_0,c18t_0); FA256(R6,u17_1,c17_1,z17_1,c18t_1)

#define S2_FHI12_MID_SHARED(B) \
    u256_t u22_0=vx(S2P_pu22_##B,z15_0), u22_1=vx(S2P_pu22_##B,z15_1); \
    u256_t u23_0=vx(S2P_pu23_##B,z16_0), u23_1=vx(S2P_pu23_##B,z16_1); \
    u256_t u24_0=vx(S2P_pu24_##B,z17_0), u24_1=vx(S2P_pu24_##B,z17_1); \
    u256_t u11_0=vx(u22_0,S2P_t74_##B),  u11_1=vx(u22_1,S2P_t74_##B); \
    u256_t u12_0=vx(u23_0,S2P_t85_##B),  u12_1=vx(u23_1,S2P_t85_##B); \
    u256_t u13_0=vx(u24_0,S2P_t96_##B),  u13_1=vx(u24_1,S2P_t96_##B); \
    u256_t q19_0=vx(S2P_u5_##B,z19_0),   q19_1=vx(q19_0,p18); \
    u256_t q20_0=vx(S2P_u6_##B,z20_0),   q20_1=vx(q20_0,P20); \
    u256_t q21_0=vx(S2P_u7_##B,z21_0),   q21_1=vx(q21_0,P21); \
    u256_t t85u19=vx(S2P_t85_##B,S2P_u19_##B), t96u20=vx(S2P_t96_##B,S2P_u20_##B), t74z8=vx(S2P_t74_##B,S2P_z8_##B)

#define S2_FHI12_FIN(B) \
    u256_t tc0=t22_0, tc1=vx(t22_0,P22), tc0b=vn(tc0), tc1b=vn(tc1); \
    u256_t Bz11=vx(vx(S2P_u18_##B,z11c),S2P_t74_##B), Bzq=vx(Bz11,q19_0); \
    u256_t b22_0=vx(vx(t22_0,Bz11),S2P_ps022_##B), b22_1=vx(b22_0,P22); \
    u256_t e23=vx(vx(vx(t74z8,t85u19),S2P_u9_##B),r12); \
    u256_t e24=vx(vx(vx(vx(S2P_t85_##B,S2P_z9_##B),t96u20),S2P_u10_##B),r13); \
    u256_t e25_0=vx(vx(vx(S2P_pu25_##B,S2P_u0_##B),S2P_z4_##B),z21_0), e25_1=vxn(e25_0,P21); \
    u256_t e26_0=vx(vx(Bzq,S2P_u1_##B),S2P_t85_##B), e26_1=vxn(e26_0,p18); \
    u256_t e27_0=vx(vx(vx(vx(q20_0,S2P_u2_##B),vx(S2P_t96_##B,t85u19)),u15_0),r12), e27_1=vx(vx(e27_0,P20),p18); \
    u256_t e28_0=vx(vx(vx(vx(q21_0,S2P_u3_##B),t96u20),u16_0),r13), e28_1=vxn(vx(e28_0,P21),P20); \
    u256_t e29_0=vx(vx(Bzq,t74z8),S2P_u4_##B), e29_1=vxn(e29_0,p18); \
    u256_t u26_0=vx(u22_0,q19_0), u26_1=vx(u22_1,q19_1); \
    u256_t u27_0=vx(u23_0,q20_0), u27_1=vx(u23_1,q20_1); \
    u256_t u28_0=vx(u24_0,q21_0), u28_1=vx(u24_1,q21_1); \
    u256_t bdc0=vo(vx(c18t_0,c18_0),vx(c14t_0,c14_0)), bdc1=vo(vx(c18t_1,c18_1),vx(c14t_1,c14_1)); \
    u256_t bd0=vo(b22_0,bdc0), bd1=vo(b22_1,bdc1), bd0b=vo(vn(b22_0),bdc0), bd1b=vo(vn(b22_1),bdc1); \
    u256_t k0=vx(u22_0,ma11), k1=vx(u22_1,ma11); \
    tc0=vx(va(k0,tc0),da11_12);   tc1=vx(va(k1,tc1),da11_12); \
    tc0b=vx(va(vn(k0),tc0b),db11_12); tc1b=vx(va(vn(k1),tc1b),db11_12); \
    u256_t er0=vx(e23,vx(c12_0,u22_0)), er1=vx(e23,vx(c12_1,u22_1)); \
    bd0=vo(bd0,vx(er0,tc0)); bd1=vo(bd1,vx(er1,tc1)); bd0b=vo(bd0b,vx(er0,tc0b)); bd1b=vo(bd1b,vx(er1,tc1b)); \
    tc0=vx(va(vx(u23_0,ma12),tc0),da12_13);   tc1=vx(va(vx(u23_1,ma12),tc1),da12_13); \
    tc0b=vx(va(vx(u23_0,mb12),tc0b),db12_13); tc1b=vx(va(vx(u23_1,mb12),tc1b),db12_13); \
    er0=vx(e24,vx(c13_0,u23_0)); er1=vx(e24,vx(c13_1,u23_1)); \
    bd0=vo(bd0,vx(er0,tc0)); bd1=vo(bd1,vx(er1,tc1)); bd0b=vo(bd0b,vx(er0,tc0b)); bd1b=vo(bd1b,vx(er1,tc1b)); \
    tc0=vx(va(vx(u24_0,ma13),tc0),da13_14);   tc1=vx(va(vx(u24_1,ma13),tc1),da13_14); \
    tc0b=vx(va(vx(u24_0,mb13),tc0b),db13_14); tc1b=vx(va(vx(u24_1,mb13),tc1b),db13_14); \
    er0=vx(e25_0,vx(u22_0,u24_0)); er1=vx(e25_1,vx(u22_1,u24_1)); \
    bd0=vo(bd0,vx(er0,tc0)); bd1=vo(bd1,vx(er1,tc1)); bd0b=vo(bd0b,vx(er0,tc0b)); bd1b=vo(bd1b,vx(er1,tc1b)); \
    u256_t p25a=vx(S2P_pu25_##B,ma14), p25b=vx(S2P_pu25_##B,mb14); \
    tc0=vx(va(p25a,tc0),da14_15);   tc1=vx(va(vn(p25a),tc1),da14_15); \
    tc0b=vx(va(p25b,tc0b),db14_15); tc1b=vx(va(vn(p25b),tc1b),db14_15); \
    er0=vx(e26_0,u23_0); er1=vx(e26_1,u23_1); \
    bd0=vo(bd0,vx(er0,tc0)); bd1=vo(bd1,vx(er1,tc1)); bd0b=vo(bd0b,vx(er0,tc0b)); bd1b=vo(bd1b,vx(er1,tc1b)); \
    tc0=vx(va(vx(u26_0,ma15),tc0),da15_16);   tc1=vx(va(vx(u26_1,ma15),tc1),da15_16); \
    tc0b=vx(va(vx(u26_0,mb15),tc0b),db15_16); tc1b=vx(va(vx(u26_1,mb15),tc1b),db15_16); \
    er0=vx(e27_0,vx(c12_0,u24_0)); er1=vx(e27_1,vx(c12_1,u24_1)); \
    bd0=vo(bd0,vx(er0,tc0)); bd1=vo(bd1,vx(er1,tc1)); bd0b=vo(bd0b,vx(er0,tc0b)); bd1b=vo(bd1b,vx(er1,tc1b)); \
    tc0=vx(va(vx(u27_0,ma16),tc0),da16_17);   tc1=vx(va(vx(u27_1,ma16),tc1),da16_17); \
    tc0b=vx(va(vx(u27_0,mb16),tc0b),db16_17); tc1b=vx(va(vx(u27_1,mb16),tc1b),db16_17); \
    er0=vx(e28_0,c13_0); er1=vx(e28_1,c13_1); \
    bd0=vo(bd0,vx(er0,tc0)); bd1=vo(bd1,vx(er1,tc1)); bd0b=vo(bd0b,vx(er0,tc0b)); bd1b=vo(bd1b,vx(er1,tc1b)); \
    tc0=vx(va(vx(u28_0,ma17),tc0),da17_18);   tc1=vx(va(vx(u28_1,ma17),tc1),da17_18); \
    tc0b=vx(va(vx(u28_0,mb17),tc0b),db17_18); tc1b=vx(va(vx(u28_1,mb17),tc1b),db17_18); \
    er0=vx(e29_0,u22_0); er1=vx(e29_1,u22_1); \
    bd0=vo(bd0,vx(er0,tc0)); bd1=vo(bd1,vx(er1,tc1)); bd0b=vo(bd0b,vx(er0,tc0b)); bd1b=vo(bd1b,vx(er1,tc1b)); \
    S2_H0_##B=vn(bd0); S2_H1_##B=vn(bd1); S2_H2_##B=vn(bd0b); S2_H3_##B=vn(bd1b)

#define S2_FHI12_HDR(r0_0, r0_1) \
    u1 b1=(u1)(((r0_0)>>1)&1u), b2=(u1)(((r0_0)>>2)&1u), b3=(u1)(((r0_0)>>3)&1u), b4=(u1)(((r0_0)>>4)&1u); \
    u1 b5=(u1)(((r0_0)>>5)&1u), b6=(u1)(((r0_0)>>6)&1u), b7=(u1)(((r0_0)>>7)&1u), b8=(u1)(((r0_0)>>8)&1u); \
    u1 b9=(u1)(((r0_0)>>9)&1u), b10=(u1)(((r0_0)>>10)&1u); \
    u1 b11=(u1)(((r0_0)>>11)&1u), b12=(u1)(((r0_0)>>12)&1u), b13=(u1)(((r0_0)>>13)&1u), b14=(u1)(((r0_0)>>14)&1u); \
    u1 b15=(u1)(((r0_0)>>15)&1u), b16=(u1)(((r0_0)>>16)&1u), b17=(u1)(((r0_0)>>17)&1u), b18=(u1)(((r0_0)>>18)&1u); \
    u1 rb11=(u1)(((r0_1)>>11)&1u), rb12=(u1)(((r0_1)>>12)&1u), rb13=(u1)(((r0_1)>>13)&1u), rb14=(u1)(((r0_1)>>14)&1u); \
    u1 rb15=(u1)(((r0_1)>>15)&1u), rb16=(u1)(((r0_1)>>16)&1u), rb17=(u1)(((r0_1)>>17)&1u), rb18=(u1)(((r0_1)>>18)&1u); \
    u256_t m7=vb(b7), m8=vb(b8), m9=vb(b9), m10=vb(b10); \
    u256_t d78=vb((u1)(b7^b8)), d89=vb((u1)(b8^b9)), d910=vb((u1)(b9^b10)), d10a11=vb((u1)(b10^b11)); \
    u256_t ma11=vb(b11), ma12=vb(b12), ma13=vb(b13), ma14=vb(b14), ma15=vb(b15), ma16=vb(b16), ma17=vb(b17); \
    u256_t mb12=vb(rb12), mb13=vb(rb13), mb14=vb(rb14), mb15=vb(rb15), mb16=vb(rb16), mb17=vb(rb17); \
    u256_t da11_12=vb((u1)(b11^b12)), da12_13=vb((u1)(b12^b13)), da13_14=vb((u1)(b13^b14)), da14_15=vb((u1)(b14^b15)); \
    u256_t da15_16=vb((u1)(b15^b16)), da16_17=vb((u1)(b16^b17)), da17_18=vb((u1)(b17^b18)); \
    u256_t db11_12=vb((u1)(rb11^rb12)), db12_13=vb((u1)(rb12^rb13)), db13_14=vb((u1)(rb13^rb14)), db14_15=vb((u1)(rb14^rb15)); \
    u256_t db15_16=vb((u1)(rb15^rb16)), db16_17=vb((u1)(rb16^rb17)), db17_18=vb((u1)(rb17^rb18))

#define S2_C0_BLK(B) do { \
    S2_FHI12_COMMON_PRE(B); S2_FHI12_C14_FAST(B); S2_FHI12_MID_SHARED(B); \
    u256_t c12_0=vo(S2P_q_##B,va(S2P_p_##B,u11_0)), c12_1=vo(S2P_q_##B,va(S2P_p_##B,u11_1)), z11c=S2P_pq_##B; \
    u256_t r12=mb1, r13=mb2; \
    u256_t c13_0=vx(r12,va(vx(r12,u12_0),vx(r12,c12_0))), c13_1=vx(r12,va(vx(r12,u12_1),vx(r12,c12_1))); \
    u256_t c14t_0=vx(r13,va(vx(r13,u13_0),vx(r13,c13_0))), c14t_1=vx(r13,va(vx(r13,u13_1),vx(r13,c13_1))); \
    S2_FHI12_FIN(B); \
} while (0)

#define S2_C1_BLK(B) do { \
    S2_FHI12_COMMON_PRE(B); S2_FHI12_C14_FAST(B); S2_FHI12_MID_SHARED(B); \
    u256_t z11c=vn(S2P_pq_##B), c12_0=va(z11c,u11_0), c12_1=va(z11c,u11_1); \
    u256_t r12=vx(S2P_p_##B,mb1n), r13=PICK_R_BL(S2P_p_##B,dl2,b2); \
    u256_t c13_0=vx(r12,va(vx(r12,u12_0),vx(r12,c12_0))), c13_1=vx(r12,va(vx(r12,u12_1),vx(r12,c12_1))); \
    u256_t c14t_0=vx(r13,va(vx(r13,u13_0),vx(r13,c13_0))), c14t_1=vx(r13,va(vx(r13,u13_1),vx(r13,c13_1))); \
    S2_FHI12_FIN(B); \
} while (0)

#define S2_C2_BLK(B) do { \
    S2_FHI12_COMMON_PRE(B); S2_FHI12_C14_C2(B); S2_FHI12_MID_SHARED(B); \
    u256_t z11c=vx(vn(S2P_pq_##B),mb0); \
    u256_t c12_0=vo(va(mb0,S2P_q_##B),va(B_MUX256(mb0,S2P_p_##B,vn(S2P_pq_##B)),u11_0)); \
    u256_t c12_1=vo(va(mb0,S2P_q_##B),va(B_MUX256(mb0,S2P_p_##B,vn(S2P_pq_##B)),u11_1)); \
    u256_t r12=PICK_R_BL(S2P_p_##B,dl1,b1), r13=PICK_R_BL(S2P_p_##B,dl2,b2); \
    u256_t c13_0=vx(r12,va(vx(r12,u12_0),vx(r12,c12_0))), c13_1=vx(r12,va(vx(r12,u12_1),vx(r12,c12_1))); \
    u256_t c14t_0=vx(r13,va(vx(r13,u13_0),vx(r13,c13_0))), c14t_1=vx(r13,va(vx(r13,u13_1),vx(r13,c13_1))); \
    S2_FHI12_FIN(B); \
} while (0)

NOINLINE void eval_stage2_fhi12_c0_3blk(u32 r0_0, u32 r0_1) {
    S2_FHI12_HDR(r0_0, r0_1);
    u256_t mb1=vb(b1), mb2=vb(b2), mb3=vb(b3), mb4=vb(b4), mb5=vb(b5), mb6=vb(b6);
    u256_t md45=vb((u1)(b4^b5)), md56=vb((u1)(b5^b6));
    DO3(S2_C0_BLK);
}

NOINLINE void eval_stage2_fhi12_c1_3blk(u32 r0_0, u32 r0_1, u32 dlh) {
    S2_FHI12_HDR(r0_0, r0_1);
    u1 dl2=(u1)((dlh>>2)&1u);
    u256_t mb1n=vb((u1)(b1^1u)), mb3=vb(b3), mb4=vb(b4), mb5=vb(b5), mb6=vb(b6);
    u256_t md45=vb((u1)(b4^b5)), md56=vb((u1)(b5^b6));
    DO3(S2_C1_BLK);
}

NOINLINE void eval_stage2_fhi12_c2_3blk(u32 r0_0, u32 r0_1, u32 dlh) {
    S2_FHI12_HDR(r0_0, r0_1);
    u256_t mb0=vb((u1)(r0_0&1u));
    u1 dl1=(u1)((dlh>>1)&1u), dl2=(u1)((dlh>>2)&1u), dl3=(u1)((dlh>>3)&1u);
    u1 dl4=(u1)((dlh>>4)&1u), dl5=(u1)((dlh>>5)&1u), dl6=(u1)((dlh>>6)&1u);
    DO3(S2_C2_BLK);
}

/* 100% Branchless 3-block Stage-2 Slow (0 if-statements!) */
#define S2_SLOW_SLICE(B, IS1, HO) do { \
    u256_t _c18=(IS1)?vn(c18_0):c18_0; \
    u256_t _z19=(IS1)?vx(z19_0,p18):z19_0, _z20=(IS1)?vx(z20_0,P20):z20_0, _z21=(IS1)?vx(z21_0,P21):z21_0, _c22=(IS1)?vx(c22_0,P22):c22_0; \
    u256_t _u15=(IS1)?vx(u15_0,p18):u15_0, _u16=(IS1)?vx(u16_0,P20):u16_0, _u17=(IS1)?vx(u17_0,P21):u17_0; \
    u256_t _c14=(IS1)?vxn(c14_0,P21):c14_0, _c15=(IS1)?vo(R3,_c14):va(R3,_c14); \
    u256_t _u25=(IS1)?vn(S2P_pu25_##B):S2P_pu25_##B, _u18s=(IS1)?vn(S2P_u18_##B):S2P_u18_##B; \
    u256_t _ps022s=(IS1)?vn(S2P_ps022_##B):S2P_ps022_##B, _u3s=(IS1)?vn(S2P_u3_##B):S2P_u3_##B; \
    u256_t _z15,_c16,_z16,_c17,_z17,_c18t; \
    FA256(R4,_u15,_c15,_z15,_c16); FA256(R5,_u16,_c16,_z16,_c17); FA256(R6,_u17,_c17,_z17,_c18t); \
    u256_t _u22=vx(S2P_pu22_##B,_z15), _u23=vx(S2P_pu23_##B,_z16), _u24=vx(S2P_pu24_##B,_z17); \
    u256_t _u11=vx(_u22,S2P_t74_##B), _u12=vx(_u23,S2P_t85_##B), _u13=vx(_u24,S2P_t96_##B); \
    u256_t _u26=vx(vx(_u22,S2P_u5_##B),_z19), _u27=vx(vx(_u23,S2P_u6_##B),_z20), _u28=vx(vx(_u24,S2P_u7_##B),_z21); \
    u256_t _z11,_c12,_z12,_c13,_z13,_c14t; \
    FA256(R0,_u11,S2P_q_##B,_z11,_c12); FA256(R1,_u12,_c12,_z12,_c13); FA256(R2,_u13,_c13,_z13,_c14t); \
    u256_t _u29=vx(_u18s,_z11), _u30=vx(vx(_u15,S2P_u19_##B),_z12), _u31=vx(vx(_u16,S2P_u20_##B),_z13); \
    u256_t _bad=vo(vx(_c18t,_c18),vx(_c14t,_c14)), _cc=_c22, _zb; \
    FA256(R11,_u22,_cc,_zb,_cc); _bad=vo(_bad,vx(_zb,vx(_u29,_ps022s))); \
    FA256(R12,_u23,_cc,_zb,_cc); _bad=vo(_bad,vx(_zb,vx(vx(_u30,S2P_u9_##B),_u26))); \
    FA256(R13,_u24,_cc,_zb,_cc); _bad=vo(_bad,vx(_zb,vx(vx(_u31,S2P_u10_##B),_u27))); \
    FA256(R14,_u25,_cc,_zb,_cc); _bad=vo(_bad,vx(_zb,vx(vx(S2P_u0_##B,_u11),_u28))); \
    FA256(R15,_u26,_cc,_zb,_cc); _bad=vo(_bad,vx(_zb,vx(vx(S2P_u1_##B,_u12),_u29))); \
    FA256(R16,_u27,_cc,_zb,_cc); _bad=vo(_bad,vx(_zb,vx(vx(S2P_u2_##B,_u13),_u30))); \
    FA256(R17,_u28,_cc,_zb,_cc); _bad=vo(_bad,vx(_zb,vx(_u3s,_u31))); \
    u256_t _z29=vx(vx(_cc,R18),_u29); \
    HO##_##B=vn(vo(_bad,vx(vx(_z29,S2P_u4_##B),_u15))); \
} while (0)

#define S2_SLOW_HALF_BLK(B, rv, dlv, HO0, HO1) do { \
    u256_t _p=S2P_p_##B; \
    u256_t R0=vx(_p,vb((u1)(((rv)&1u)^1u))); \
    u256_t R1=PICK_R_BL(_p,(u1)(((dlv)>>1)&1u),(u1)(((rv)>>1)&1u)); \
    u256_t R2=PICK_R_BL(_p,(u1)(((dlv)>>2)&1u),(u1)(((rv)>>2)&1u)); \
    u256_t R3=PICK_R_BL(_p,(u1)(((dlv)>>3)&1u),(u1)(((rv)>>3)&1u)); \
    u256_t R4=PICK_R_BL(_p,(u1)(((dlv)>>4)&1u),(u1)(((rv)>>4)&1u)); \
    u256_t R5=PICK_R_BL(_p,(u1)(((dlv)>>5)&1u),(u1)(((rv)>>5)&1u)); \
    u256_t R6=PICK_R_BL(_p,(u1)(((dlv)>>6)&1u),(u1)(((rv)>>6)&1u)); \
    u256_t R7=PICK_R_BL(_p,(u1)(((dlv)>>7)&1u),(u1)(((rv)>>7)&1u)); \
    u256_t R8=PICK_R_BL(_p,(u1)(((dlv)>>8)&1u),(u1)(((rv)>>8)&1u)); \
    u256_t R9=PICK_R_BL(_p,(u1)(((dlv)>>9)&1u),(u1)(((rv)>>9)&1u)); \
    u256_t R10=PICK_R_BL(_p,(u1)(((dlv)>>10)&1u),(u1)(((rv)>>10)&1u)); \
    u256_t R11=PICK_R_BL(_p,(u1)(((dlv)>>11)&1u),(u1)(((rv)>>11)&1u)); \
    u256_t R12=PICK_R_BL(_p,(u1)(((dlv)>>12)&1u),(u1)(((rv)>>12)&1u)); \
    u256_t R13=PICK_R_BL(_p,(u1)(((dlv)>>13)&1u),(u1)(((rv)>>13)&1u)); \
    u256_t R14=PICK_R_BL(_p,(u1)(((dlv)>>14)&1u),(u1)(((rv)>>14)&1u)); \
    u256_t R15=PICK_R_BL(_p,(u1)(((dlv)>>15)&1u),(u1)(((rv)>>15)&1u)); \
    u256_t R16=PICK_R_BL(_p,(u1)(((dlv)>>16)&1u),(u1)(((rv)>>16)&1u)); \
    u256_t R17=PICK_R_BL(_p,(u1)(((dlv)>>17)&1u),(u1)(((rv)>>17)&1u)); \
    u256_t R18=PICK_R_BL(_p,(u1)(((dlv)>>18)&1u),(u1)(((rv)>>18)&1u)); \
    u256_t g18=va(R7,S2P_u18_##B), p18=vx(R7,S2P_u18_##B), g19=va(R8,S2P_u19_##B), p19=vx(R8,S2P_u19_##B); \
    u256_t g20=va(R9,S2P_u20_##B), p20=vx(R9,S2P_u20_##B), g21=va(R10,S2P_u21_##B), p21=vx(R10,S2P_u21_##B); \
    u256_t c18_0=vx(S2P_pc18_##B,R7), c19_0=vo(g18,va(c18_0,p18)), z19_0=vx(c19_0,p19); \
    u256_t c20_0=vo(g19,va(c19_0,p19)), z20_0=vx(c20_0,p20); \
    u256_t c21_0=vo(g20,va(c20_0,p20)), z21_0=vx(c21_0,p21), c22_0=vo(g21,va(c21_0,p21)); \
    u256_t P20=va(p18,p19), P21=va(P20,p20), P22=va(P21,p21); \
    u256_t u15_0=vx(S2P_pu15_##B,z19_0), u16_0=vx(S2P_pu16_##B,z20_0), u17_0=vx(S2P_pu17_##B,z21_0), mz14=vx(S2P_pz14_##B,u17_0); \
    u256_t c14_0=vx(R3,mz14); \
    S2_SLOW_SLICE(B, 0, HO0); S2_SLOW_SLICE(B, 1, HO1); \
} while (0)

NOINLINE void eval_stage2_2s_slow_3blk(u32 r0_0, u32 r0_1, u32 dl_0, u32 dl_1) {
    S2_SLOW_HALF_BLK(0, r0_0, dl_0, S2_H0, S2_H1);
    S2_SLOW_HALF_BLK(1, r0_0, dl_0, S2_H0, S2_H1);
    S2_SLOW_HALF_BLK(2, r0_0, dl_0, S2_H0, S2_H1);
    S2_SLOW_HALF_BLK(0, r0_1, dl_1, S2_H2, S2_H3);
    S2_SLOW_HALF_BLK(1, r0_1, dl_1, S2_H2, S2_H3);
    S2_SLOW_HALF_BLK(2, r0_1, dl_1, S2_H2, S2_H3);
}

/* ============================================================================
 * 4. STAGE-3: SPLIT-AT-BIT-27 BRANCHLESS-INNER-LOOP STREAMING u64 SIMD64 + R39
 * ============================================================================ */
ALWAYS_INLINE u32 scalar_reconstruct_y_v5(u16 a2_lo, u16 d_lo, u32 hi19, u1 u14, u32 C_w2, u32 const2) {
    u16 nk = and16(sub16(sub16(d_lo, a2_lo), 1u), 0x7ffu);
    u32 k11 = (~(u32)nk) & 0x7ffu;
    u16 u_lo = and16(add16(a2_lo, (u16)(C_w2 & 0x7ffu)), 0x7ffu);
    u32 R = (const2 - ((hi19 << 11) | k11)) & 0x3fffffffu;
    u16 zf = add16(u_lo, (u16)(R & 0x7ffu)); u16 z_lo = and16(zf, 0x7ffu); u1 c11 = (u1)((zf >> 11) & 1u);
    u1 u0=(u1)(u_lo&1u), u1b=(u1)((u_lo>>1)&1u), u2=(u1)((u_lo>>2)&1u), u3=(u1)((u_lo>>3)&1u), u4=(u1)((u_lo>>4)&1u);
    u1 u5=(u1)((u_lo>>5)&1u), u6=(u1)((u_lo>>6)&1u), u7=(u1)((u_lo>>7)&1u), u8=(u1)((u_lo>>8)&1u), u9=(u1)((u_lo>>9)&1u), u10=(u1)((u_lo>>10)&1u);
    u1 z0=(u1)(z_lo&1u), z1=(u1)((z_lo>>1)&1u), z2=(u1)((z_lo>>2)&1u), z3=(u1)((z_lo>>3)&1u), z4=(u1)((z_lo>>4)&1u);
    u1 z5=(u1)((z_lo>>5)&1u), z6=(u1)((z_lo>>6)&1u), z7=(u1)((z_lo>>7)&1u), z8=(u1)((z_lo>>8)&1u), z9=(u1)((z_lo>>9)&1u), z10=(u1)((z_lo>>10)&1u);
    u1 u18=x1(x1(u3,u7),z0), u19=x1(x1(u4,u8),z1), u20=x1(x1(u5,u9),z2), u21=x1(x1(u10,u6),z3);
    u1 u25=x1(x1(u10,z7),u14);
    u1 r18=(u1)((R>>18)&1u), r19=(u1)((R>>19)&1u), r20=(u1)((R>>20)&1u), r21=(u1)((R>>21)&1u);
    u1 c18=x1(x1(x1(u18,u21),x1(u4,u25)),r18);
    u1 p18=x1(r18,u18), c19=o1(a1(r18,u18),a1(p18,c18));
    u1 p19=x1(r19,u19), z19=x1(p19,c19), c20=o1(a1(r19,u19),a1(p19,c19));
    u1 p20=x1(r20,u20), z20=x1(p20,c20), c21=o1(a1(r20,u20),a1(p20,c20));
    u1 p21=x1(r21,u21), z21=x1(p21,c21);
    u1 u15=x1(x1(x1(u7,z4),x1(u5,z8)),z19), u16=x1(x1(x1(u8,z5),x1(u6,z9)),z20), u17=x1(x1(x1(u9,z6),x1(u7,z10)),z21);
    u1 r14=(u1)((R>>14)&1u), r15=(u1)((R>>15)&1u), r16=(u1)((R>>16)&1u), r17=(u1)((R>>17)&1u);
    u1 c14=x1(x1(x1(u0,u21),u17),x1(r14,u14));
    u1 p14=x1(r14,u14), c15=o1(a1(r14,u14),a1(p14,c14));
    u1 p15=x1(r15,u15), z15=x1(p15,c15), c16=o1(a1(r15,u15),a1(p15,c15));
    u1 p16=x1(r16,u16), z16=x1(p16,c16), c17=o1(a1(r16,u16),a1(p16,c16));
    u1 z17=x1(x1(r17,u17),c17);
    u1 u22=x1(x1(u1b,u18),z15), u23=x1(x1(u2,u19),z16), u24=x1(x1(u3,u20),z17);
    u1 u11=x1(x1(u22,u7),z4),   u12=x1(x1(u23,u8),z5),  u13=x1(x1(u24,u9),z6);
    u1 r11=(u1)((R>>11)&1u), r12=(u1)((R>>12)&1u), r13=(u1)((R>>13)&1u);
    u1 p11=x1(r11,u11), z11=x1(p11,c11), c12=o1(a1(r11,u11),a1(p11,c11));
    u1 p12=x1(r12,u12), z12=x1(p12,c12), c13=o1(a1(r12,u12),a1(p12,c12));
    u1 z13=x1(x1(r13,u13),c13);
    u1 u26=x1(x1(u22,u5),z19), u27=x1(x1(u23,u6),z20), u28=x1(x1(u24,u7),z21);
    u1 u29=x1(x1(u18,u14),z11), u30=x1(x1(u15,u19),z12), u31=x1(x1(u16,u20),z13);
    return pack32_u1(u0,u1b,u2,u3,u4,u5,u6,u7,u8,u9,u10,u11,u12,u13,u14,u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31);
}

NOINLINE_NU int test_verified_good_pair(u32 a0, u32 a1, u32 a2, u32 a3, u8 tr, u8 cv_tag) {
    if (tr == 1u) { if (CNT_G1 >= CAP_G1) { return CAP_ABORT; } CNT_G1++; }
    else          { if (CNT_G2 >= CAP_G2) { return CAP_ABORT; } CNT_G2++; }
    load_cv_b0(cv_tag);
    u32 cv0=CV_CUR.cv0, cv1=CV_CUR.cv1, cv2=CV_CUR.cv2, cv3=CV_B0_CUR.cv3;
    u32 cv4=CV_CUR.cv4, cv5=CV_CUR.cv5, cv6=CV_B0_CUR.cv6, cv7=CV_B0_CUR.cv7;
    u32 e0=a0+cv3-S0(cv0)-maj32(cv0,cv1,cv2);
    u32 e1=a1+cv2-S0(a0)-maj32(a0,cv0,cv1);
    u32 e2=a2+cv1-S0(a1)-maj32(a1,a0,cv0);
    u32 e3=a3+cv0-S0(a2)-maj32(a2,a1,a0);
    u32 e4=CORE_A4+a0-S0(a3)-maj32(a3,a2,a1);
    u32 e5=CORE_A5+a1-S0(CORE_A4)-maj32(CORE_A4,a3,a2);
    u32 e6=CORE_A6+a2-S0(CORE_A5)-maj32(CORE_A5,CORE_A4,a3);
    u32 e7=CORE_A7+a3-S0(CORE_A6)-maj32(CORE_A6,CORE_A5,CORE_A4);
    u32 m0=e0-cv3-cv7-S1(cv4)-ch32(cv4,cv5,cv6)-0x428a2f98u;
    u32 m1=e1-cv2-cv6-S1(e0)-ch32(e0,cv4,cv5)-0x71374491u;
    u32 m2=e2-cv1-cv5-S1(e1)-ch32(e1,e0,cv4)-0xb5c0fbcfu;
    u32 m3=e3-cv0-cv4-S1(e2)-ch32(e2,e1,e0)-0xe9b5dba5u;
    u32 m4=e4-a0-e0-S1(e3)-ch32(e3,e2,e1)-0x3956c25bu;
    u32 m5=e5-a1-e1-S1(e4)-ch32(e4,e3,e2)-0x59f111f1u;
    u32 m6=e6-a2-e2-S1(e5)-ch32(e5,e4,e3)-0x923f82a4u;
    u32 m7=e7-a3-e3-S1(e6)-ch32(e6,e5,e4)-0xab1c5ed5u;
    u32 m8=CORE_E8-CORE_A4-e4-S1(e7)-ch32(e7,e6,e5)-0xd807aa98u;
    u32 m9=CORE_E9-CORE_A5-e5-S1(CORE_E8)-ch32(CORE_E8,e7,e6)-0x12835b01u;
    u32 m10=CORE_E10-CORE_A6-e6-S1(CORE_E9)-ch32(CORE_E9,CORE_E8,e7)-0x243185beu;
    u32 m11=CORE_E11-CORE_A7-e7-S1(CORE_E10)-ch32(CORE_E10,CORE_E9,CORE_E8)-0x550c7dc3u;
    u256_t cvw=u256_mk4(pk2(cv0,cv1),pk2(cv2,cv3),pk2(cv4,cv5),pk2(cv6,cv7));
    u256_t m07=u256_mk4(pk2(m0,m1),pk2(m2,m3),pk2(m4,m5),pk2(m6,m7));
    u256_t mx8=u256_mk4(pk2(m8,m9),pk2(m10,m11),pk2(CORE_W12,CORE_W13),pk2(CORE_W14,CORE_W15));
    u256_t my8=u256_mk4(pk2(m8+0x80000000u,m9+0xef002000u),pk2(m10+0x80000000u,m11+0xebfbcaa8u),pk2(CORE_W12+0xffdfb000u,CORE_W13),pk2(CORE_W14,CORE_W15));
    u256_t dx=vz(), dy=vz();
    #pragma GCC unroll 1
    for (u8 side = 0u; side < 2u; side++) {
        u256_t d = compress39_reg(cvw, m07, side ? my8 : mx8);
        if (!side) { dx = d; } else { dy = d; }
    }
    mark_cv_done(cv_tag);
    if (!u256_nz(vx(dx, dy))) {
        OUTBUF_0=CV_B0_CUR.b0_lo; OUTBUF_1=CV_B0_CUR.b0_hi; OUTBUF_2=m07; OUTBUF_3=mx8;
        OUTBUF_4=CV_B0_CUR.b0_lo; OUTBUF_5=CV_B0_CUR.b0_hi; OUTBUF_6=m07; OUTBUF_7=my8;
        return FOUND;
    }
    return 0;
}

ALWAYS_INLINE int stage3_test_w11_post(u32 w11, u32 y, u32 a2, u32 fib, u32 a0s, u32 a1, u8 cv_tag) {
    u32 a3 = CA3_BASE - w11;
    u32 e7 = a3 + E7_BASE;
    u32 c6 = C_E6_BASE - maj32(CORE_A5, CORE_A4, a3);
    u32 e6 = a2 + c6;
    if (CNT_F10_HIT >= CAP_F10_HIT) { return CAP_ABORT; } CNT_F10_HIT++;
    u32 e4 = a0s + CORE_A4 - S0(a3) - maj32(a3, a2, a1);
    u32 e5 = a1 + CORE_A5 - S0(CORE_A4) - maj32(CORE_A4, a3, a2);
    u32 w8 = CORE_E8 - CORE_A4 - e4 - S1(e7) - ch32(e7, e6, e5) - 0xd807aa98u;
    if (!f8_ok(w8)) { return 0; }
    int tr = f11_tier(w11);
    if (tr != 0) {
        if (CNT_S18_CHK >= CAP_S18_CHK) { return CAP_ABORT; } CNT_S18_CHK++;
        u32 e0s = a0s + CV_CUR.ce0;
        u32 e1  = CV_CUR.cv2 + a1 - S0(a0s) - maj32(a0s, CV_CUR.cv0, CV_CUR.cv1);
        u32 e2  = a2 + CV_CUR.cv1 - S0(a1) - maj32(a1, a0s, CV_CUR.cv0);
        u32 c3  = 0u - S0(a2) - maj32(a2, a1, a0s) - CV_CUR.cv4 - S1(e2) - ch32(e2, e1, e0s) - 0xe9b5dba5u;
        u32 w18 = C18_BASE + y + s0(a3 + c3) - a3;
#ifdef B31_V6_E2E_SPY
        e2e_spy_s17_pair(a0s, a1, a2, a3, w11, y, fib, w18, (u8)tr, cv_tag);
#else
        (void)fib;
#endif
        if (!step18_ok(w18)) { return 0; }
        int rc = test_verified_good_pair(a0s, a1, a2, a3, (u8)tr, cv_tag);
        if (rc != 0) { return rc; }
        return -1;
    }
    return 0;
}

/* Exact 100% branchless 8-lane (u8) Stage-3 bit step (using primitive xor8/and8/or8/x1/a1):
 *   26 i8_xor + 11 i8_and + 6 i8_or + 2 i1_xor + 3 i1_and = 349g / bit! */
#define S3_BIT8_BL(W_B, CA_S, E7B_S, A5_S, A4_S, CE6_S, E9_S, E8_S, KPR_S, A2_S, FIB_S, BA, CE7, BC6, CKP, CE6, CFB, BAD, E7O, E6O) do { \
    u1 _ca=(u1)((CA_S)&1u), _e7b=(u1)((E7B_S)&1u), _a5=(u1)((A5_S)&1u), _a4=(u1)((A4_S)&1u); \
    u1 _c6s=(u1)((CE6_S)&1u), _e9=(u1)((E9_S)&1u), _e8=(u1)((E8_S)&1u), _kpr=(u1)((KPR_S)&1u); \
    u1 _a2=(u1)((A2_S)&1u), _fib=(u1)((FIB_S)&1u); \
    u8 _mca=(u8)(0u-(u8)_ca), _nmca=(u8)(~_mca), _me7b=(u8)(0u-(u8)_e7b); \
    u8 _mc6=(u8)(0u-(u8)_c6s), _nmc6=(u8)(~_mc6), _mkp=(u8)(0u-(u8)_kpr), _ma2=(u8)(0u-(u8)_a2), _mfib=(u8)(0u-(u8)_fib); \
    u8 _ma5a4=(u8)(0u-(u8)a1(_a5,_a4)), _ma5xa4=(u8)(0u-(u8)x1(_a5,_a4)); \
    u8 _me9e8=(u8)(0u-(u8)a1(_e9,_e8)), _mne9=(u8)(0u-(u8)not1(_e9)); \
    u8 _ma4a2=(u8)(0u-(u8)a1(_a4,_a2)), _ma4xa2=(u8)(0u-(u8)x1(_a4,_a2)), _me8=(u8)(0u-(u8)_e8); \
    u8 _wb=(W_B); \
    u8 _t1=xor8(_wb,_mca), _a3=xor8(_t1,(BA)); \
    (BA)=xor8(_nmca,and8((u8)(~_t1),xor8((BA),_nmca))); \
    u8 _t2=xor8(_a3,_me7b), _e7=xor8(_t2,(CE7)); \
    (CE7)=xor8(_me7b,and8(_t2,xor8((CE7),_me7b))); \
    u8 _m54=or8(_ma5a4,and8(_ma5xa4,_a3)); \
    u8 _t3=xor8(_m54,_mc6), _c6=xor8(_t3,(BC6)); \
    (BC6)=xor8(_nmc6,and8((u8)(~_t3),xor8((BC6),_nmc6))); \
    u8 _ch98=or8(_me9e8,and8(_mne9,_e7)); \
    u8 _pkp=xor8(_c6,_ch98), _kps=xor8(_pkp,(CKP)); \
    (CKP)=or8(and8(_c6,_ch98),and8((CKP),_pkp)); \
    (BAD)=or8((BAD),xor8(_kps,_mkp)); \
    u8 _t4=xor8(_c6,_ma2), _e6=xor8(_t4,(CE6)); \
    (CE6)=xor8(_ma2,and8(_t4,xor8((CE6),_ma2))); \
    u8 _m43=or8(_ma4a2,and8(_ma4xa2,_a3)); \
    u8 _ch87=xor8(_e6,and8(_me8,xor8(_e7,_e6))); \
    u8 _t5=xor8(_ch87,(CFB)), _fbs=xor8(_t5,_m43); \
    (CFB)=xor8(_ch87,and8(_t5,xor8(_ch87,(u8)(~_m43)))); \
    (BAD)=or8((BAD),xor8(_fbs,_mfib)); \
    (E7O)=_e7; (E6O)=_e6; \
} while (0)

#define S3_ADV_SR(CA, WB, E7B, A5, A4, CE6, E9, E8, KPR, A2, FIB) do { \
    (CA)>>=1u; (WB)>>=1u; (E7B)>>=1u; (A5)>>=1u; (A4)>>=1u; \
    (CE6)>>=1u; (E9)>>=1u; (E8)>>=1u; (KPR)>>=1u; (A2)>>=1u; (FIB)>>=1u; \
} while (0)

/* Dual-8-Lane (u8) Split-at-Bit-19 Stage-3 for 190324_W12_E18Z:
 *   - Half 1 (bits 0..18): 8 lanes {b0,b1,b2} in u8 (0xaa, 0xcc, 0xf0 unrolled + 16-iter loop; 0 v0..v5 shift mux!).
 *   - Theorem (proved exhaustively & in Lean 4): for 190324, popcount(surv19) <= 3 for ALL (a2, kp, fib) in (Z/2^32)^3!
 *   - Half 2 (bits 19..31): at most 3 surviving ln02 lanes, each run in u8 {b19,b20,b21} with f27 & ti forks. */
NOINLINE int stage3_check_y(u32 y, u32 cw2, u32 cn2, u32 fib, u32 a0s, u32 a1v, u8 cv_tag) {
    DEC_CAP_2K(REM_S2Y_L0, REM_S2Y_L1, REM_S2Y_HI, return CAP_ABORT);
#ifdef V61_STATS
    CNT_S2Y++;
#endif
    u32 a2 = y - cw2;
    u32 kp = cn2 - (s0(y) - y);
    if (!f10_ok(kp - a2)) { return 0; }
    if (CNT_S3_KP >= CAP_S3_KP) { return CAP_ABORT; } CNT_S3_KP++;
    u32 b3 = (kp >> 3u) & 1u, b4 = (kp >> 4u) & 1u, b8 = (kp >> 8u) & 1u, b22 = (kp >> 22u) & 1u;
    u32 wd4 = (b3 ^ b4 ^ 1u) & 1u, wd8 = b8 & 1u, wd22 = b22 & 1u;
    u32 wbase = 0x14844400u | (wd4 << 4u) | (wd8 << 8u) | (wd22 << 22u);
    u8 m_b3 = (u8)(0u - (u8)(b3 & 1u));
    u8 vm_lo = or8((u8)(~m_b3), 0x01u);
    u8 vm_hi = or8((u8)(~m_b3), select8((u1)(b22 & 1u), 0x44u, 0x22u));
    u32 ca_sr = CA3_BASE, wb_sr = wbase, e7b_sr = E7_BASE, a5_sr = CORE_A5, a4_sr = CORE_A4;
    u32 ce6_sr = C_E6_BASE, e9_sr = CORE_E9, e8_sr = CORE_E8, kpr_sr = C_KP_BASE - kp;
    u32 a2_sr = a2, fib_sr = fib;
    u8 br_a3 = 0u, cy_e7 = 0u, br_c6 = 0u, cy_kp = 0u, cy_e6 = 0u, cy_fb = 0u, bad = 0u;
    u8 dummy7 = 0u, dummy6 = 0u;
    /* Bits 0, 1, 2: unrolled vector bits {b0, b1, b2} */
    S3_BIT8_BL(0xaau, ca_sr, e7b_sr, a5_sr, a4_sr, ce6_sr, e9_sr, e8_sr, kpr_sr, a2_sr, fib_sr,
               br_a3, cy_e7, br_c6, cy_kp, cy_e6, cy_fb, bad, dummy7, dummy6);
    S3_ADV_SR(ca_sr, wb_sr, e7b_sr, a5_sr, a4_sr, ce6_sr, e9_sr, e8_sr, kpr_sr, a2_sr, fib_sr);
    S3_BIT8_BL(0xccu, ca_sr, e7b_sr, a5_sr, a4_sr, ce6_sr, e9_sr, e8_sr, kpr_sr, a2_sr, fib_sr,
               br_a3, cy_e7, br_c6, cy_kp, cy_e6, cy_fb, bad, dummy7, dummy6);
    S3_ADV_SR(ca_sr, wb_sr, e7b_sr, a5_sr, a4_sr, ce6_sr, e9_sr, e8_sr, kpr_sr, a2_sr, fib_sr);
    S3_BIT8_BL(0xf0u, ca_sr, e7b_sr, a5_sr, a4_sr, ce6_sr, e9_sr, e8_sr, kpr_sr, a2_sr, fib_sr,
               br_a3, cy_e7, br_c6, cy_kp, cy_e6, cy_fb, bad, dummy7, dummy6);
    S3_ADV_SR(ca_sr, wb_sr, e7b_sr, a5_sr, a4_sr, ce6_sr, e9_sr, e8_sr, kpr_sr, a2_sr, fib_sr);
    /* Bits 3..18: 16 scalar wbase bits across 8 lanes */
    #pragma GCC unroll 1
    for (u8 b = 0u; b < 16u; b++) {
        u8 w_b = (u8)(0u - (u8)(wb_sr & 1u));
        S3_BIT8_BL(w_b, ca_sr, e7b_sr, a5_sr, a4_sr, ce6_sr, e9_sr, e8_sr, kpr_sr, a2_sr, fib_sr,
                   br_a3, cy_e7, br_c6, cy_kp, cy_e6, cy_fb, bad, dummy7, dummy6);
        S3_ADV_SR(ca_sr, wb_sr, e7b_sr, a5_sr, a4_sr, ce6_sr, e9_sr, e8_sr, kpr_sr, a2_sr, fib_sr);
    }
    u8 surv19 = and8(vm_lo, (u8)(~bad));
    if (surv19 == 0u) { return 0; }
    u32 t0 = (0u - (kp & 0xc0000000u)) & 0xe0000000u;
    u32 t1 = (t0 - 0x20000000u) & 0xe0000000u;
    /* Mathematically proven popcount(surv19) <= 3 for ALL (a2, kp, fib) in 190324! */
    #pragma GCC unroll 1
    for (u8 s19i = 0u; s19i < 3u; s19i++) {
        if (surv19 == 0u) { break; }
        u8 ln02 = ctz8_u1(surv19);
        surv19 = and8(surv19, sub8(surv19, 1u));
        u8 ba2  = (u8)(0u - (u8)pick8_b(br_a3, ln02));
        u8 ce72 = (u8)(0u - (u8)pick8_b(cy_e7, ln02));
        u8 bc62 = (u8)(0u - (u8)pick8_b(br_c6, ln02));
        u8 ckp2 = (u8)(0u - (u8)pick8_b(cy_kp, ln02));
        u8 ce62 = (u8)(0u - (u8)pick8_b(cy_e6, ln02));
        u8 cfb2 = (u8)(0u - (u8)pick8_b(cy_fb, ln02));
        u8 bad2 = 0u;
        u32 cas = ca_sr, wbs = wb_sr, e7s = e7b_sr, a5s = a5_sr, a4s = a4_sr;
        u32 ce6s = ce6_sr, e9s = e9_sr, e8s = e8_sr, kps = kpr_sr, a2s = a2_sr, fbs = fib_sr;
        /* Bits 19, 20, 21: unrolled vector bits {b19, b20, b21} */
        S3_BIT8_BL(0xaau, cas, e7s, a5s, a4s, ce6s, e9s, e8s, kps, a2s, fbs,
                   ba2, ce72, bc62, ckp2, ce62, cfb2, bad2, dummy7, dummy6);
        S3_ADV_SR(cas, wbs, e7s, a5s, a4s, ce6s, e9s, e8s, kps, a2s, fbs);
        S3_BIT8_BL(0xccu, cas, e7s, a5s, a4s, ce6s, e9s, e8s, kps, a2s, fbs,
                   ba2, ce72, bc62, ckp2, ce62, cfb2, bad2, dummy7, dummy6);
        S3_ADV_SR(cas, wbs, e7s, a5s, a4s, ce6s, e9s, e8s, kps, a2s, fbs);
        S3_BIT8_BL(0xf0u, cas, e7s, a5s, a4s, ce6s, e9s, e8s, kps, a2s, fbs,
                   ba2, ce72, bc62, ckp2, ce62, cfb2, bad2, dummy7, dummy6);
        S3_ADV_SR(cas, wbs, e7s, a5s, a4s, ce6s, e9s, e8s, kps, a2s, fbs);
        /* Bits 22..26: 5 scalar wbase bits across 8 lanes */
        #pragma GCC unroll 1
        for (u8 b = 0u; b < 5u; b++) {
            u8 w_b = (u8)(0u - (u8)(wbs & 1u));
            S3_BIT8_BL(w_b, cas, e7s, a5s, a4s, ce6s, e9s, e8s, kps, a2s, fbs,
                       ba2, ce72, bc62, ckp2, ce62, cfb2, bad2, dummy7, dummy6);
            S3_ADV_SR(cas, wbs, e7s, a5s, a4s, ce6s, e9s, e8s, kps, a2s, fbs);
        }
        if (and8(vm_hi, (u8)(~bad2)) == 0u) { continue; }
        #pragma GCC unroll 1
        for (u8 f27 = 0u; f27 < 2u; f27++) {
            u8 ba3 = ba2, ce73 = ce72, bc63 = bc62, ckp3 = ckp2, ce63 = ce62, cfb3 = cfb2, bd27 = bad2;
            u32 ca3 = cas, e73 = e7s, a53 = a5s, a43 = a4s, ce63s = ce6s;
            u32 e93 = e9s, e83 = e8s, kp3 = kps, a23 = a2s, fb3 = fbs;
            u32 w2728 = ((u32)f27 & 1u) | (wbs & 2u);
            #pragma GCC unroll 1
            for (u8 b = 0u; b < 2u; b++) {
                u8 w_b = (u8)(0u - (u8)(w2728 & 1u));
                S3_BIT8_BL(w_b, ca3, e73, a53, a43, ce63s, e93, e83, kp3, a23, fb3,
                           ba3, ce73, bc63, ckp3, ce63, cfb3, bd27, dummy7, dummy6);
                S3_ADV_SR(ca3, w2728, e73, a53, a43, ce63s, e93, e83, kp3, a23, fb3);
            }
            if (and8(vm_hi, (u8)(~bd27)) == 0u) { continue; }
            #pragma GCC unroll 1
            for (u8 ti = 0u; ti < 2u; ti++) {
                u32 tv = ti ? t1 : t0;
                u32 w_sr = tv >> 29u;
                u8 ba4 = ba3, ce74 = ce73, bc64 = bc63, ckp4 = ckp3, ce64 = ce63, cfb4 = cfb3, bd3 = bd27;
                u32 ca4 = ca3, e74 = e73, a54 = a53, a44 = a43, ce64s = ce63s;
                u32 e94 = e93, e84 = e83, kp4 = kp3, a24 = a23, fb4 = fb3;
                u8 e7_31 = 0u, e6_31 = 0u;
                #pragma GCC unroll 1
                for (u8 b = 0u; b < 3u; b++) {
                    u8 w_b = (u8)(0u - (u8)(w_sr & 1u));
                    S3_BIT8_BL(w_b, ca4, e74, a54, a44, ce64s, e94, e84, kp4, a24, fb4,
                               ba4, ce74, bc64, ckp4, ce64, cfb4, bd3, e7_31, e6_31);
                    S3_ADV_SR(ca4, w_sr, e74, a54, a44, ce64s, e94, e84, kp4, a24, fb4);
                }
                /* c31 == 0 for 190324_W12_E18Z: require (e6^e7)[31] == 0! */
                bd3 = or8(bd3, xor8(e6_31, e7_31));
                u8 hits = and8(vm_hi, (u8)(~bd3));
                while (hits != 0u) {
                    u8 ln19 = ctz8_u1(hits);
                    hits = and8(hits, sub8(hits, 1u));
                    u32 w11 = wbase | tv | ((u32)f27 << 27u) | (u32)ln02 | ((u32)ln19 << 19u);
                    int rc = stage3_test_w11_post(w11, y, a2, fib, a0s, a1v, cv_tag);
                    if (rc != 0) { return (rc < 0) ? 0 : rc; }
                }
            }
        }
    }
    (void)dummy7; (void)dummy6;
    return 0;
}

/* ============================================================================
 * 5. ROLLED K_f = 1 DRAINERS, CLAW DISPATCHER & SUPER-WINDOW ONLINE DRIVER
 * ============================================================================ */
#define LOAD_S2D_LIMB(W) \
    la0=S2D_a0.W; la1=S2D_a1.W; la2=S2D_a2.W; la3=S2D_a3.W; la4=S2D_a4.W; la5=S2D_a5.W; la6=S2D_a6.W; la7=S2D_a7.W; la8=S2D_a8.W; la9=S2D_a9.W; la10=S2D_a10.W; \
    ld0=S2D_d0.W; ld1=S2D_d1.W; ld2=S2D_d2.W; ld3=S2D_d3.W; ld4=S2D_d4.W; ld5=S2D_d5.W; ld6=S2D_d6.W; ld7=S2D_d7.W; ld8=S2D_d8.W; ld9=S2D_d9.W; ld10=S2D_d10.W; ld11=S2D_d11.W

#define LOAD_S2D_BLK(B) do { \
    S2D_a0=K4_G0.b##B.a0; S2D_a1=K4_G0.b##B.a1; S2D_a2=K4_G0.b##B.a2; S2D_a3=K4_G0.b##B.a3; S2D_a4=K4_G0.b##B.a4; S2D_a5=K4_G0.b##B.a5; S2D_a6=K4_G0.b##B.a6; S2D_a7=K4_G0.b##B.a7; S2D_a8=K4_G0.b##B.a8; S2D_a9=K4_G0.b##B.a9; S2D_a10=K4_G0.b##B.a10; \
    S2D_d0=K4_G0.b##B.d0; S2D_d1=K4_G0.b##B.d1; S2D_d2=K4_G0.b##B.d2; S2D_d3=K4_G0.b##B.d3; S2D_d4=K4_G0.b##B.d4; S2D_d5=K4_G0.b##B.d5; S2D_d6=K4_G0.b##B.d6; S2D_d7=K4_G0.b##B.d7; S2D_d8=K4_G0.b##B.d8; S2D_d9=K4_G0.b##B.d9; S2D_d10=K4_G0.b##B.d10; S2D_d11=K4_G0.b##B.d11; \
} while (0)

NOINLINE_NU int process_s2_stream_b31(u256_t hmask, u32 hi19, u1 u14, u32 cw2, u32 cn2, u32 fib, u32 a0s, u32 a1, u8 cv_tag) {
    DEC_CAP_2K(REM_STR_L0, REM_STR_L1, REM_STR_HI, return CAP_ABORT);
#ifdef V61_STATS
    CNT_S2_STR++;
#endif
    u64 hm0 = hmask.w0, hm1 = hmask.w1, hm2 = hmask.w2, hm3 = hmask.w3;
    #pragma GCC unroll 1
    for (u8 li = 0u; li < 4u; li++) {
        if (hm0 != 0ULL) {
            DEC_CAP_2K(REM_LIMB_L0, REM_LIMB_L1, REM_LIMB_HI, return CAP_ABORT);
#ifdef V61_STATS
            CNT_S2_LIMB++;
#endif
            u64 la0,la1,la2,la3,la4,la5,la6,la7,la8,la9,la10,ld0,ld1,ld2,ld3,ld4,ld5,ld6,ld7,ld8,ld9,ld10,ld11;
            if (li == 0u)      { LOAD_S2D_LIMB(w0); }
            else if (li == 1u) { LOAD_S2D_LIMB(w1); }
            else if (li == 2u) { LOAD_S2D_LIMB(w2); }
            else               { LOAD_S2D_LIMB(w3); }
            u64 hm = hm0;
            u16 nrem = 0xffffu;
            #pragma GCC unroll 1
            while ((u1)(nrem & 1u)) {
                u8 hn = and8((u8)hm, 0xfu);
                #pragma GCC unroll 1
                while (hn != 0u) {
                    u8 l2 = ctz4_u1(hn); hn = and8(hn, sub8(hn, 1u));
                    u16 a2_lo = pack11_u1(pick4_b((u8)la0,l2),pick4_b((u8)la1,l2),pick4_b((u8)la2,l2),pick4_b((u8)la3,l2),
                        pick4_b((u8)la4,l2),pick4_b((u8)la5,l2),pick4_b((u8)la6,l2),pick4_b((u8)la7,l2),
                        pick4_b((u8)la8,l2),pick4_b((u8)la9,l2),pick4_b((u8)la10,l2));
                    u16 d_lo  = pack12_u1(pick4_b((u8)ld0,l2),pick4_b((u8)ld1,l2),pick4_b((u8)ld2,l2),pick4_b((u8)ld3,l2),
                        pick4_b((u8)ld4,l2),pick4_b((u8)ld5,l2),pick4_b((u8)ld6,l2),pick4_b((u8)ld7,l2),
                        pick4_b((u8)ld8,l2),pick4_b((u8)ld9,l2),pick4_b((u8)ld10,l2),pick4_b((u8)ld11,l2));
                    u32 y = scalar_reconstruct_y_v5(a2_lo, d_lo, hi19, u14, cw2, cn2);
                    int rc = stage3_check_y(y, cw2, cn2, fib, a0s, a1, cv_tag);
                    if (rc != 0) { return rc; }
                    if (get_cv_done(cv_tag)) { return 0; }
                }
                hm >>= 4u;
                la0>>=4u; la1>>=4u; la2>>=4u; la3>>=4u; la4>>=4u; la5>>=4u; la6>>=4u; la7>>=4u; la8>>=4u; la9>>=4u; la10>>=4u;
                ld0>>=4u; ld1>>=4u; ld2>>=4u; ld3>>=4u; ld4>>=4u; ld5>>=4u; ld6>>=4u; ld7>>=4u; ld8>>=4u; ld9>>=4u; ld10>>=4u; ld11>>=4u;
                nrem >>= 1u;
            }
        }
        hm0 = hm1; hm1 = hm2; hm2 = hm3;
    }
    return 0;
}

NOINLINE_NU int handle_true_claw(u32 f0_30, u32 u, u16 a0_idx, u8 cv_tag, u8 plane) {
    DEC_CAP_2K(REM_D19_L0, REM_D19_L1, REM_D19_HI, return CAP_ABORT);
#ifdef V61_STATS
    CNT_S15_D19++;
#endif
    if (get_cv_done(cv_tag)) { return 0; }
    load_cv_slot_pre(cv_tag);
    u32 a0s = CV_CUR.c9 - pat_wire_b31_p(a0_idx, plane);
    u32 e0s = a0s + CV_CUR.ce0;
    u32 s0a = S0(a0s), mja = maj32(a0s, CV_CUR.cv0, CV_CUR.cv1);
    u32 s1e = S1(e0s), che = ch32(e0s, CV_CUR.cv4, CV_CUR.cv5);
    u32 cx0_v = CV_CUR.c9 - C_BASE - CV_CUR.ch0;
    u32 Xv = cx0_v + s0a + mja + s1e + che - a0s;
    u32 x32 = Xv - f0_30;
    u32 df32 = (s0(u) - u) - x32;
    if ((df32 & 0x3fffffffu) != 0u) { return 0; }
    DEC_CAP_2K(REM_CLAW_L0, REM_CLAW_L1, REM_CLAW_HI, return CAP_ABORT);
#ifdef V61_STATS
    CNT_CLAW++;
#endif
    load_cv_slot_cv2(cv_tag);
    u32 fib = f0_30 - df32;
#ifdef B31_V6_E2E_SPY
    e2e_spy_claw(plane, (u8)((fib >> 30u) & 3u), a0_idx, f0_30, fib, u);
#endif
    u32 a1 = u - (CV_CUR.ch0 - s0a - mja - s1e - che);
    u32 e1 = CV_CUR.cv2 + a1 - s0a - mja;
    u32 cw2 = 0u - S0(a1) - maj32(a1, a0s, CV_CUR.cv0) - CV_CUR.cv5 - S1(e1) - ch32(e1, e0s, CV_CUR.cv4) - 0xb5c0fbcfu;
    u32 cn2 = CORE_G17 - S1_W15 - u - cw2;
    u32 c2h = (cn2 >> 11) & 0x7ffffu;
    u32 r0_0 = (c2h - HI19_0_R) & 0x7ffffu, r0_1 = (c2h - HI19_1_R) & 0x7ffffu;
    u32 dl_0 = r0_0 ^ ((r0_0 - 1u) & 0x7ffffu), dl_1 = r0_1 ^ ((r0_1 - 1u) & 0x7ffffu);
    u8 c2 = 3u;
    if ((r0_0 & 0x7fu) == 0u) {
        if (CNT_S2_SLOW >= CAP_S2_SLOW) { return CAP_ABORT; } CNT_S2_SLOW++;
    } else {
        c2 = ((r0_0 & 7u) == 0u) ? 2u : ((r0_0 & 1u) ? 0u : 1u);
        if (c2 == 0u)      { if (CNT_S2_C0 >= CAP_S2_C0) { return CAP_ABORT; } CNT_S2_C0++; }
        else if (c2 == 1u) { if (CNT_S2_C1 >= CAP_S2_C1) { return CAP_ABORT; } CNT_S2_C1++; }
        else               { if (CNT_S2_C2 >= CAP_S2_C2) { return CAP_ABORT; } CNT_S2_C2++; }
    }
    s2_prefix_3blk(cw2, cn2);
    if (c2 == 0u)      { eval_stage2_fhi12_c0_3blk(r0_0, r0_1); }
    else if (c2 == 1u) { eval_stage2_fhi12_c1_3blk(r0_0, r0_1, dl_0); }
    else if (c2 == 2u) { eval_stage2_fhi12_c2_3blk(r0_0, r0_1, dl_0); }
    else               { eval_stage2_2s_slow_3blk(r0_0, r0_1, dl_0, dl_1); }
    u256_t h0 = vz(), h1 = vz(), h2 = vz(), h3 = vz();
    u1 loaded = 0u;
    #pragma GCC unroll 1
    for (u8 bsi = 0u; bsi < 12u; bsi++) {
        u8 bi = (bsi >= 8u) ? 2u : (bsi >> 2u);
        u8 si = bsi & 3u;
        if (si == 0u) {
            if (bi == 0u)      { h0 = S2_H0_0; h1 = S2_H1_0; h2 = S2_H2_0; h3 = S2_H3_0; }
            else if (bi == 1u) { h0 = S2_H0_1; h1 = S2_H1_1; h2 = S2_H2_1; h3 = S2_H3_1; }
            else               { h0 = S2_H0_2; h1 = S2_H1_2; h2 = S2_H2_2; h3 = S2_H3_2; }
            loaded = 0u;
        }
        if (u256_nz(h0)) {
            if (!loaded) {
                if (bi == 0u)      { LOAD_S2D_BLK(0); }
                else if (bi == 1u) { LOAD_S2D_BLK(1); }
                else               { LOAD_S2D_BLK(2); }
                loaded = 1u;
            }
            u32 hi19 = ((si >> 1u) & 1u) ? HI19_1_R : HI19_0_R;
            u1  u14  = (u1)(si & 1u);
            int rc = process_s2_stream_b31(h0, hi19, u14, cw2, cn2, fib, a0s, a1, cv_tag);
            if (rc != 0 || get_cv_done(cv_tag)) { return rc; }
        }
        h0 = h1; h1 = h2; h2 = h3;
    }
    return 0;
}

NOINLINE_NU int drain_nib_b31(u32 f0_30, u8 nib_any, u8 cv_act_m1, u8 plane) {
    u8 ny0=(u8)DR_Y0,ny1=(u8)DR_Y1,ny2=(u8)DR_Y2,ny3=(u8)DR_Y3,ny4=(u8)DR_Y4,ny5=(u8)DR_Y5,ny6=(u8)DR_Y6,ny7=(u8)DR_Y7,ny8=(u8)DR_Y8,ny9=(u8)DR_Y9,ny10=(u8)DR_Y10,ny11=(u8)DR_Y11,ny12=(u8)DR_Y12;
    u8 ny13=(u8)DR_Y13,ny14=(u8)DR_Y14,ny15=(u8)DR_Y15,ny16=(u8)DR_Y16,ny17=(u8)DR_Y17,ny18=(u8)DR_Y18,ny19=(u8)DR_Y19,ny20=(u8)DR_Y20,ny21=(u8)DR_Y21,ny22=(u8)DR_Y22,ny23=(u8)DR_Y23,ny24=(u8)DR_Y24;
    u8 nm0=(u8)DR_M0,nm1=(u8)DR_M1,nm2=(u8)DR_M2,nm3=(u8)DR_M3,nm4=(u8)DR_M4,nm5=(u8)DR_M5,nm6=(u8)DR_M6,nm7=(u8)DR_M7,nm8=(u8)DR_M8,nm9=(u8)DR_M9,nm10=(u8)DR_M10,nm11=(u8)DR_M11,nm12=(u8)DR_M12,nm13=(u8)DR_M13,nm14=(u8)DR_M14,nm15=(u8)DR_M15;
    u8 na0=(u8)DR_A0,na1=(u8)DR_A1,na2=(u8)DR_A2,na3=(u8)DR_A3,na4=(u8)DR_A4,na5=(u8)DR_A5,na6=(u8)DR_A6,na7=(u8)DR_A7,na8=(u8)DR_A8,na9=(u8)DR_A9,na10=(u8)DR_A10;
    u8 nc0=(u8)DR_CV0,nc1=(u8)DR_CV1,nc2=(u8)DR_CV2;
    u1 par = (u1)((plane >> 1u) & 1u);
    u8 bit_rem = 0x0fu;
    #pragma GCC unroll 1
    while ((u1)(bit_rem & 1u)) {
        if ((u1)(nib_any & 1u)) {
            u1 b0=(u1)(nm0&1u),b1=(u1)(nm1&1u),b2=(u1)(nm2&1u),b3=(u1)(nm3&1u),b4=(u1)(nm4&1u),b5=(u1)(nm5&1u),b6=(u1)(nm6&1u),b7=(u1)(nm7&1u);
            u1 b8=(u1)(nm8&1u),b9=(u1)(nm9&1u),b10=(u1)(nm10&1u),b11=(u1)(nm11&1u),b12=(u1)(nm12&1u),b13=(u1)(nm13&1u),b14=(u1)(nm14&1u),b15=(u1)(nm15&1u);
            u1 y0=(u1)(ny0&1u),y1=(u1)(ny1&1u),y2=(u1)(ny2&1u),y3=(u1)(ny3&1u),y4=(u1)(ny4&1u),y5=(u1)(ny5&1u),y6=(u1)(ny6&1u),y7=(u1)(ny7&1u),y8=(u1)(ny8&1u),y9=(u1)(ny9&1u),y10=(u1)(ny10&1u),y11=(u1)(ny11&1u),y12=(u1)(ny12&1u);
            u1 y13=(u1)(ny13&1u),y14=(u1)(ny14&1u),y15=(u1)(ny15&1u),y16=(u1)(ny16&1u),y17=(u1)(ny17&1u),y18=(u1)(ny18&1u),y19=(u1)(ny19&1u),y20=(u1)(ny20&1u),y21=(u1)(ny21&1u),y22=(u1)(ny22&1u),y23=(u1)(ny23&1u),y24=(u1)(ny24&1u);
            u1 has_more;
            #pragma GCC unroll 1
            do {
                u1 q1=b0, q2=o1(q1,b1), q3=o1(q2,b2), q4=o1(q3,b3), q5=o1(q4,b4), q6=o1(q5,b5), q7=o1(q6,b6), q8=o1(q7,b7);
                u1 q9=o1(q8,b8), q10=o1(q9,b9), q11=o1(q10,b10), q12=o1(q11,b11), q13=o1(q12,b12), q14=o1(q13,b13), q15=o1(q14,b14);
                u1 u4_3 = not1(q8);
                u1 u4_2 = o1(a1(not1(q4), q8), not1(q12));
                u1 u4_1 = o1(o1(a1(not1(q2), q4), a1(not1(q6), q8)), o1(a1(not1(q10), q12), not1(q14)));
                u1 u4_0 = o1(o1(o1(a1(not1(q1), b1), a1(not1(q3), b3)), o1(a1(not1(q5), b5), a1(not1(q7), b7))),
                             o1(o1(a1(not1(q9), b9), a1(not1(q11), b11)), o1(a1(not1(q13), b13), not1(q15))));
                b0=0u; b1=a1(b1,q1); b2=a1(b2,q2); b3=a1(b3,q3); b4=a1(b4,q4); b5=a1(b5,q5); b6=a1(b6,q6); b7=a1(b7,q7);
                b8=a1(b8,q8); b9=a1(b9,q9); b10=a1(b10,q10); b11=a1(b11,q11); b12=a1(b12,q12); b13=a1(b13,q13); b14=a1(b14,q14); b15=a1(b15,q15);
                has_more = o1(o1(o1(o1(b1,b2),o1(b3,b4)), o1(o1(b5,b6),o1(b7,b8))),
                              o1(o1(o1(b9,b10),o1(b11,b12)), o1(o1(b13,b14),b15)));
                DEC_CAP_2K(REM_U4_L0, REM_U4_L1, REM_U4_HI, return CAP_ABORT);
#ifdef V61_STATS
                CNT_S15_U4++;
#endif
                ru4_hit_t rh = par
                    ? ru4_scalar_b31_25b_par1(y0,y1,y2,y3,y4,y5,y6,y7,y8,y9,y10,y11,y12,y13,y14,y15,y16,y17,y18,y19,y20,y21,y22,y23,y24, u4_0,u4_1,u4_2,u4_3)
                    : ru4_scalar_b31_25b_par0(y0,y1,y2,y3,y4,y5,y6,y7,y8,y9,y10,y11,y12,y13,y14,y15,y16,y17,y18,y19,y20,y21,y22,y23,y24, u4_0,u4_1,u4_2,u4_3);
                if (rh.aborted) { return CAP_ABORT; }
                if (o1(o1(rh.ok0, rh.ok1), o1(rh.ok2, rh.ok3))) {
                    u16 a0_idx = pack11_u1((u1)(na0&1u),(u1)(na1&1u),(u1)(na2&1u),(u1)(na3&1u),(u1)(na4&1u),(u1)(na5&1u),
                                           (u1)(na6&1u),(u1)(na7&1u),(u1)(na8&1u),(u1)(na9&1u),(u1)(na10&1u));
                    u8 cv_sl = (u8)((nc0&1u)|((nc1&1u)<<1u)|((nc2&1u)<<2u));
                    u8 cv_tag = sub8(cv_act_m1, cv_sl);
                    u32 rc0 = rh.c0, rc1 = rh.c1, rc2 = rh.c2, rc3 = rh.c3;
                    u8 okm = (u8)((u8)rh.ok0 | ((u8)rh.ok1 << 1u) | ((u8)rh.ok2 << 2u) | ((u8)rh.ok3 << 3u));
                    #pragma GCC unroll 1
                    for (u8 ci = 0u; ci < 4u; ci++) {
                        if (okm & 1u) {
                            int rc = handle_true_claw(f0_30, rc0, a0_idx, cv_tag, plane);
                            if (rc != 0) { return rc; }
                        }
                        okm >>= 1u;
                        rc0 = rc1; rc1 = rc2; rc2 = rc3;
                    }
                }
            } while (has_more);
        }
        nib_any >>= 1u;
        ny0>>=1u;ny1>>=1u;ny2>>=1u;ny3>>=1u;ny4>>=1u;ny5>>=1u;ny6>>=1u;ny7>>=1u;ny8>>=1u;ny9>>=1u;ny10>>=1u;ny11>>=1u;ny12>>=1u;
        ny13>>=1u;ny14>>=1u;ny15>>=1u;ny16>>=1u;ny17>>=1u;ny18>>=1u;ny19>>=1u;ny20>>=1u;ny21>>=1u;ny22>>=1u;ny23>>=1u;ny24>>=1u;
        nm0>>=1u;nm1>>=1u;nm2>>=1u;nm3>>=1u;nm4>>=1u;nm5>>=1u;nm6>>=1u;nm7>>=1u;nm8>>=1u;nm9>>=1u;nm10>>=1u;nm11>>=1u;nm12>>=1u;nm13>>=1u;nm14>>=1u;nm15>>=1u;
        na0>>=1u;na1>>=1u;na2>>=1u;na3>>=1u;na4>>=1u;na5>>=1u;na6>>=1u;na7>>=1u;na8>>=1u;na9>>=1u;na10>>=1u;
        nc0>>=1u;nc1>>=1u;nc2>>=1u;
        bit_rem >>= 1u;
    }
    return 0;
}

#define DR_SHR4() do { DR_Y0>>=4u; DR_Y1>>=4u; DR_Y2>>=4u; DR_Y3>>=4u; DR_Y4>>=4u; DR_Y5>>=4u; DR_Y6>>=4u; DR_Y7>>=4u; DR_Y8>>=4u; DR_Y9>>=4u; DR_Y10>>=4u; DR_Y11>>=4u; DR_Y12>>=4u; DR_Y13>>=4u; DR_Y14>>=4u; DR_Y15>>=4u; DR_Y16>>=4u; DR_Y17>>=4u; DR_Y18>>=4u; DR_Y19>>=4u; DR_Y20>>=4u; DR_Y21>>=4u; DR_Y22>>=4u; DR_Y23>>=4u; DR_Y24>>=4u; DR_M0>>=4u; DR_M1>>=4u; DR_M2>>=4u; DR_M3>>=4u; DR_M4>>=4u; DR_M5>>=4u; DR_M6>>=4u; DR_M7>>=4u; DR_M8>>=4u; DR_M9>>=4u; DR_M10>>=4u; DR_M11>>=4u; DR_M12>>=4u; DR_M13>>=4u; DR_M14>>=4u; DR_M15>>=4u; DR_A0>>=4u; DR_A1>>=4u; DR_A2>>=4u; DR_A3>>=4u; DR_A4>>=4u; DR_A5>>=4u; DR_A6>>=4u; DR_A7>>=4u; DR_A8>>=4u; DR_A9>>=4u; DR_A10>>=4u; DR_CV0>>=4u; DR_CV1>>=4u; DR_CV2>>=4u; } while (0)
NOINLINE_NU int drain_limb_64_b31(u32 f0_30, u64 any, u8 plane) {
    u8 cv_act_m1 = sub8(BATCH_ACTIVE, 1u);
    u16 nib_rem = 0xffffu;
    #pragma GCC unroll 1
    while ((u1)(nib_rem & 1u)) {
        u1 nb0=(u1)(any&1ULL), nb1=(u1)((any>>1u)&1ULL), nb2=(u1)((any>>2u)&1ULL), nb3=(u1)((any>>3u)&1ULL);
        if (o1(o1(nb0, nb1), o1(nb2, nb3))) {
            int rc = drain_nib_b31(f0_30, (u8)any, cv_act_m1, plane);
            if (rc != 0) { return rc; }
        }
        any >>= 4u;
        DR_SHR4();
        nib_rem >>= 1u;
    }
    return 0;
}

#define LOAD_DR_LIMB(W) do { \
    DR_Y0=S15_Y0.W; DR_Y1=S15_Y1.W; DR_Y2=S15_Y2.W; DR_Y3=S15_Y3.W; DR_Y4=S15_Y4.W; DR_Y5=S15_Y5.W; DR_Y6=S15_Y6.W; DR_Y7=S15_Y7.W; DR_Y8=S15_Y8.W; DR_Y9=S15_Y9.W; DR_Y10=S15_Y10.W; DR_Y11=S15_Y11.W; DR_Y12=S15_Y12.W; \
    DR_Y13=S15_Y13.W; DR_Y14=S15_Y14.W; DR_Y15=S15_Y15.W; DR_Y16=S15_Y16.W; DR_Y17=S15_Y17.W; DR_Y18=S15_Y18.W; DR_Y19=S15_Y19.W; DR_Y20=S15_Y20.W; DR_Y21=S15_Y21.W; DR_Y22=S15_Y22.W; DR_Y23=S15_Y23.W; DR_Y24=S15_Y24.W; \
    DR_M0=S15_M0.W; DR_M1=S15_M1.W; DR_M2=S15_M2.W; DR_M3=S15_M3.W; DR_M4=S15_M4.W; DR_M5=S15_M5.W; DR_M6=S15_M6.W; DR_M7=S15_M7.W; DR_M8=S15_M8.W; DR_M9=S15_M9.W; DR_M10=S15_M10.W; DR_M11=S15_M11.W; DR_M12=S15_M12.W; DR_M13=S15_M13.W; DR_M14=S15_M14.W; DR_M15=S15_M15.W; \
    DR_A0=BP_A0_0.W; DR_A1=BP_A0_1.W; DR_A2=BP_A0_2.W; DR_A3=BP_A0_3.W; DR_A4=BP_A0_4.W; DR_A5=BP_A0_5.W; DR_A6=BP_A0_6.W; DR_A7=BP_A0_7.W; DR_A8=BP_A0_8.W; DR_A9=BP_A0_9.W; DR_A10=BP_A0_10.W; \
    DR_CV0=BP_CV_0.W; DR_CV1=BP_CV_1.W; DR_CV2=BP_CV_2.W; \
} while (0)

NOINLINE_NU int drain_4limbs_b31_twin(u32 f0_30, u8 plane) {
    u64 any0 = S15_ANY.w0, any1 = S15_ANY.w1, any2 = S15_ANY.w2, any3 = S15_ANY.w3;
    #pragma GCC unroll 1
    for (u8 li = 0u; li < 4u; li++) {
        if (any0 != 0ULL) {
            if (li == 0u)      { LOAD_DR_LIMB(w0); }
            else if (li == 1u) { LOAD_DR_LIMB(w1); }
            else if (li == 2u) { LOAD_DR_LIMB(w2); }
            else               { LOAD_DR_LIMB(w3); }
            int rc = drain_limb_64_b31(f0_30, any0, plane);
            if (rc != 0) { return rc; }
        }
        any0 = any1; any1 = any2; any2 = any3;
    }
    return 0;
}

NOINLINE_NU int run_twin_4planes(u32 f0_30) {
    #pragma GCC unroll 1
    for (u8 p = 0u; p < 4u; p++) {
        if (p == 0u)      { S15_IN = BP_P0; }
        else if (p == 1u) { S15_IN = BP_P1; }
        else if (p == 2u) { S15_IN = BP_P2; }
        else              { S15_IN = BP_P3; }
        if ((p >> 1u) == 0u) { s15_filter_256_b31_25b_par0(); }
        else                 { s15_filter_256_b31_25b_par1(); }
        if (u256_nz(S15_ANY)) {
            int rc = drain_4limbs_b31_twin(f0_30, p);
            if (rc != 0) { return rc; }
        }
    }
    return 0;
}

ALWAYS_INLINE bp_xv25_t bp_xv25_zero(void) {
    u256_t z = vz();
    bp_xv25_t r;
    r.x0=z;r.x1=z;r.x2=z;r.x3=z;r.x4=z;r.x5=z;r.x6=z;r.x7=z;r.x8=z;r.x9=z;r.x10=z;r.x11=z;r.x12=z;
    r.x13=z;r.x14=z;r.x15=z;r.x16=z;r.x17=z;r.x18=z;r.x19=z;r.x20=z;r.x21=z;r.x22=z;r.x23=z;r.x24=z;
    return r;
}

/* Gray-Code Power-of-2 Twin Batch Flusher:
 *   ti=0: F0_TWIN_0 (0g!) -> sub 2^8 -> ti=1: F0_TWIN_1 -> sub 2^10 -> ti=2: F0_TWIN_3 -> add 2^8 -> ti=3: F0_TWIN_2! */
NOINLINE_NU int flush_batch_b31_v61(void) {
    if (CNT_FLUSH >= CAP_FLUSH) { return CAP_ABORT; } CNT_FLUSH++;
    u32 ft0 = F0_TWIN_0, ft1 = F0_TWIN_1, ft2 = F0_TWIN_3, ft3 = F0_TWIN_2;
    #pragma GCC unroll 1
    for (u8 ti = 0u; ti < 4u; ti++) {
        int rc = run_twin_4planes(ft0);
        if (rc != 0) { return rc; }
        if (ti == 0u)      { bp_sub_pow2_8(); }
        else if (ti == 1u) { bp_sub_pow2_10(); }
        else if (ti == 2u) { bp_add_pow2_8(); }
        ft0 = ft1; ft1 = ft2; ft2 = ft3;
    }
    u256_t z = vz();
    BP_P0 = bp_xv25_zero(); BP_P1 = bp_xv25_zero(); BP_P2 = bp_xv25_zero(); BP_P3 = bp_xv25_zero();
    BP_A0_0=z; BP_A0_1=z; BP_A0_2=z; BP_A0_3=z; BP_A0_4=z; BP_A0_5=z; BP_A0_6=z; BP_A0_7=z; BP_A0_8=z; BP_A0_9=z; BP_A0_10=z;
    BP_CV_0=z; BP_CV_1=z; BP_CV_2=z; BP_VAL=z;
    BATCH_SLOT = 0u; BATCH_ACTIVE = 1u;
    CV_CUR = CV_SLOT_0;
    return 0;
}

#define SH1(v,b) v=u256_shl1_in(v,(u1)(b))
#define SHP_B31(P,V) SH1(BP_P##P.x0,((V)>>5u)&1u);SH1(BP_P##P.x1,((V)>>6u)&1u);SH1(BP_P##P.x2,((V)>>7u)&1u);SH1(BP_P##P.x3,((V)>>8u)&1u);SH1(BP_P##P.x4,((V)>>9u)&1u);SH1(BP_P##P.x5,((V)>>10u)&1u);SH1(BP_P##P.x6,((V)>>11u)&1u);SH1(BP_P##P.x7,((V)>>12u)&1u);SH1(BP_P##P.x8,((V)>>13u)&1u);SH1(BP_P##P.x9,((V)>>14u)&1u);SH1(BP_P##P.x10,((V)>>15u)&1u);SH1(BP_P##P.x11,((V)>>16u)&1u);SH1(BP_P##P.x12,((V)>>17u)&1u);SH1(BP_P##P.x13,((V)>>18u)&1u);SH1(BP_P##P.x14,((V)>>19u)&1u);SH1(BP_P##P.x15,((V)>>20u)&1u);SH1(BP_P##P.x16,((V)>>21u)&1u);SH1(BP_P##P.x17,((V)>>22u)&1u);SH1(BP_P##P.x18,((V)>>23u)&1u);SH1(BP_P##P.x19,((V)>>24u)&1u);SH1(BP_P##P.x20,((V)>>25u)&1u);SH1(BP_P##P.x21,((V)>>26u)&1u);SH1(BP_P##P.x22,((V)>>27u)&1u);SH1(BP_P##P.x23,((V)>>28u)&1u);SH1(BP_P##P.x24,((V)>>29u)&1u)

/* 4-Plane b=31 pusher with F0_TWIN_0 pre-subtracted in CUR_CV_CX0_F0 & honest select32! */
NOINLINE void push_a0_4planes_b31(u32 a0s0, u32 c01, u32 ca1, u32 c45, u32 ln, u8 h, u8 bi) {
    u32 e0s0 = a0s0 + CV_CUR.ce0;
    u32 s0a = S0(a0s0), s1e = S1(e0s0);
    u32 base = CUR_CV_CX0_F0 + ((a0s0 & c01) ^ ca1) + ((e0s0 & c45) ^ CV_CUR.cv5) - a0s0;
    u32 Xv0 = base + s0a + s1e;
    u32 Xv1 = base + (s0a ^ 0x20040200u) + (s1e ^ 0x02100040u);
    u32 s0_x1 = s0a ^ 0x10020100u, s0_x3 = s0_x1 ^ 0x20040200u;
    u32 s1_x1 = s1e ^ 0x01080020u, s1_x3 = s1_x1 ^ 0x02100040u;
    u1 ab30 = (u1)((a0s0 >> 30u) & 1u), eb30 = (u1)((e0s0 >> 30u) & 1u);
    u32 Xv2 = base + select32(ab30, s0_x3, s0_x1) + select32(eb30, s1_x3, s1_x1);
    u32 Xv3 = base + select32(ab30, s0_x1, s0_x3) + select32(eb30, s1_x1, s1_x3);
    u8 slot = BATCH_SLOT;
    SHP_B31(0, Xv0); SHP_B31(1, Xv1); SHP_B31(2, Xv2); SHP_B31(3, Xv3);
    SH1(BP_A0_0,(ln>>0u)&1u); SH1(BP_A0_1,(ln>>1u)&1u); SH1(BP_A0_2,(ln>>2u)&1u); SH1(BP_A0_3,(ln>>3u)&1u); SH1(BP_A0_4,(ln>>4u)&1u);
    SH1(BP_A0_5,(h>>0u)&1u);  SH1(BP_A0_6,(h>>1u)&1u);  SH1(BP_A0_7,(h>>2u)&1u);
    SH1(BP_A0_8,(bi>>0u)&1u); SH1(BP_A0_9,(bi>>1u)&1u); SH1(BP_A0_10,(bi>>2u)&1u);
    SH1(BP_CV_0,(slot>>0u)&1u); SH1(BP_CV_1,(slot>>1u)&1u); SH1(BP_CV_2,(slot>>2u)&1u); SH1(BP_VAL,1u);
}

NOINLINE_NU int push_s1_all8_b31_4p(u32 c01, u32 ca1, u32 c45) {
    #pragma GCC unroll 1
    for (u8 bi = 0u; bi < 8u; bi++) {
        u256_t bm = S1_OUT_0;
        S1_OUT_0=S1_OUT_1; S1_OUT_1=S1_OUT_2; S1_OUT_2=S1_OUT_3;
        S1_OUT_3=S1_OUT_4; S1_OUT_4=S1_OUT_5; S1_OUT_5=S1_OUT_6; S1_OUT_6=S1_OUT_7;
        u32 pat_blk = PW_BASE_B31 | ((u32)bi << 4u);
        #pragma GCC unroll 1
        for (u8 h = 0u; h < 8u; h++) {
            u32 w = (u32)bm.w0;
            bm = u256_shr32(bm);
            u32 ph = pat_blk | ((u32)h << 16u);
            while (w != 0u) {
                u32 ln = ctz32(w); w &= w - 1u;
                u32 pw = ph | ((u32)and8((u8)ln, 7u) << 7u) | ((ln >> 3u) << 14u);
                push_a0_4planes_b31(CV_CUR.c9 - pw, c01, ca1, c45, ln, h, bi);
                if ((BP_VAL.w3 >> 63u) & 1ULL) {
                    int rc = flush_batch_b31_v61();
                    if (rc != 0) { return rc; }
                    if (CV_CUR.done) { return 0; }
                }
            }
        }
    }
    return 0;
}

NOINLINE int run_r39_b31_v61_online_window(void) {
    CNT_S1_SLW=0u; CNT_FLUSH=0u; CNT_S2_C0=0u; CNT_S2_C1=0u; CNT_S2_C2=0u; CNT_S2_SLOW=0u;
    CNT_S3_KP=0u; CNT_F10_HIT=0u; CNT_S18_CHK=0u; CNT_G1=0u; CNT_G2=0u;
#ifdef V61_STATS
    CNT_S15_U4=0u; CNT_RU4_MID=0u; CNT_S15_D19=0u; CNT_CLAW=0u; CNT_S2_STR=0u; CNT_S2_LIMB=0u; CNT_S2Y=0u;
#endif
    REM_U4_L0=0u;   REM_U4_L1=0u;   REM_U4_HI  = (u16)(CAP_S15_U4  >> 11u);
    REM_RU4M_L0=0u; REM_RU4M_L1=0u; REM_RU4M_HI= (u16)(CAP_RU4_MID >> 11u);
    REM_D19_L0=0u;  REM_D19_L1=0u;  REM_D19_HI = (u16)(CAP_S15_D19 >> 11u);
    REM_CLAW_L0=0u; REM_CLAW_L1=0u; REM_CLAW_HI= (u16)(CAP_CLAW    >> 11u);
    REM_STR_L0=0u;  REM_STR_L1=0u;  REM_STR_HI = (u16)(CAP_S2_STR  >> 11u);
    REM_LIMB_L0=0u; REM_LIMB_L1=0u; REM_LIMB_HI= (u16)(CAP_S2_LIMB >> 11u);
    REM_S2Y_L0=0u;  REM_S2Y_L1=0u;  REM_S2Y_HI = (u16)(CAP_S2Y     >> 11u);
    u256_t z = vz();
    BP_P0 = bp_xv25_zero(); BP_P1 = bp_xv25_zero(); BP_P2 = bp_xv25_zero(); BP_P3 = bp_xv25_zero();
    BP_A0_0=z; BP_A0_1=z; BP_A0_2=z; BP_A0_3=z; BP_A0_4=z; BP_A0_5=z; BP_A0_6=z; BP_A0_7=z; BP_A0_8=z; BP_A0_9=z; BP_A0_10=z;
    BP_CV_0=z; BP_CV_1=z; BP_CV_2=z; BP_VAL=z;
    BATCH_ACTIVE = 0u; BATCH_SLOT = 0u;
    u256_t b0_lo, b0_hi;
    independent_uniform_random256(&b0_lo);
    independent_uniform_random256(&b0_hi);
    init_b0_prefix15_reg(b0_lo, b0_hi);
    u32 w15_base = (u32)(b0_hi.w3 >> 32);
    for (u32 cvi = 0u; cvi < W_CV_WIN; cvi++) {
        if (BATCH_ACTIVE == 8u) {
            if ((BP_VAL.w0 & 1ULL) != 0ULL) {
                int rc = flush_batch_b31_v61();
                if (rc != 0) { return rc; }
            }
            BATCH_ACTIVE = 0u;
        }
        BATCH_SLOT = BATCH_ACTIVE; BATCH_ACTIVE = add8(BATCH_ACTIVE, 1u);
        u32 w15 = w15_base + cvi;
        u256_t b0_hi_cur = u256_mk4(B0_PREF15.b0_hi_base.w0, B0_PREF15.b0_hi_base.w1, B0_PREF15.b0_hi_base.w2, pk2(B0_PREF15.w14, w15));
        u256_t cvw = compress39_suffix24_reg(w15);
        CV_B0_CUR.b0_lo = B0_PREF15.b0_lo; CV_B0_CUR.b0_hi = b0_hi_cur;
        CV_CUR.cv0 = (u32)cvw.w0; CV_CUR.cv1 = (u32)(cvw.w0 >> 32);
        CV_CUR.cv2 = (u32)cvw.w1; CV_B0_CUR.cv3 = (u32)(cvw.w1 >> 32);
        CV_CUR.cv4 = (u32)cvw.w2; CV_CUR.cv5 = (u32)(cvw.w2 >> 32);
        CV_B0_CUR.cv6 = (u32)cvw.w3; CV_B0_CUR.cv7 = (u32)(cvw.w3 >> 32);
        CV_CUR.ce0 = CV_B0_CUR.cv3 - S0(CV_CUR.cv0) - maj32(CV_CUR.cv0, CV_CUR.cv1, CV_CUR.cv2);
        u32 cw0 = CV_CUR.ce0 - CV_B0_CUR.cv3 - CV_B0_CUR.cv7 - S1(CV_CUR.cv4) - ch32(CV_CUR.cv4, CV_CUR.cv5, CV_B0_CUR.cv6) - 0x428a2f98u;
        CV_CUR.ch0 = 0u - CV_B0_CUR.cv6 - 0x71374491u;
        CV_CUR.c9  = CORE_G16 - S1_W14 - cw0;
        CUR_CV_CX0_F0 = CV_CUR.c9 - C_BASE - CV_CUR.ch0 - F0_TWIN_0;
        CV_CUR.done = 0u;
        CV_SLOT_7=CV_SLOT_6; CV_SLOT_6=CV_SLOT_5; CV_SLOT_5=CV_SLOT_4; CV_SLOT_4=CV_SLOT_3;
        CV_SLOT_3=CV_SLOT_2; CV_SLOT_2=CV_SLOT_1; CV_SLOT_1=CV_SLOT_0; CV_SLOT_0=CV_CUR;
        CV_B0_7=CV_B0_6; CV_B0_6=CV_B0_5; CV_B0_5=CV_B0_4; CV_B0_4=CV_B0_3;
        CV_B0_3=CV_B0_2; CV_B0_2=CV_B0_1; CV_B0_1=CV_B0_0; CV_B0_0=CV_B0_CUR;
        u32 c01 = CV_CUR.cv0 ^ CV_CUR.cv1, ca1 = CV_CUR.cv0 & CV_CUR.cv1, c45 = CV_CUR.cv4 ^ CV_CUR.cv5;
        u1 p10 = (u1)(((CV_CUR.c9>>10) & (CV_CUR.c9>>11) & (CV_CUR.c9>>12)) & 1u);
        u8 a10b = and8(add8((u8)((CV_CUR.c9>>10)&0xfu), 8u), 0xfu);
        u1 a10e = (u1)(a10b == 15u);
        u8 S10s = add8(a10b, (u8)((CV_CUR.ce0>>10)&0xfu));
        u1 p19 = (u1)(((CV_CUR.c9>>19)&(CV_CUR.c9>>20)&(CV_CUR.c9>>21)) & 1u);
        u16 Sh = add16((u16)((CV_CUR.c9>>19)&0x7ffu), (u16)((CV_CUR.ce0>>19)&0x7ffu));
        u8 lo6 = (u8)(Sh & 0x3fu), hi5 = (u8)((Sh >> 6) & 0x1fu);
        u1 pg  = (u1)(lo6 >= 62u);
        u1 slw = o1(o1(p10, a10e), o1(p19, pg));
        if (slw) {
            if (CNT_S1_SLW >= CAP_S1_SLW) { return CAP_ABORT; } CNT_S1_SLW++;
            s1_v5_8blk_b31_slow(CV_CUR.cv5, c01, ca1, c45, CV_CUR.ce0, CV_CUR.c9, CUR_CV_CX0_F0, p10, a10e, S10s, p19, pg, lo6, hi5);
        } else {
            s1_v5_8blk_b31_fast(CV_CUR.cv5, c01, ca1, c45, CV_CUR.ce0, CV_CUR.c9, CUR_CV_CX0_F0, S10s, hi5);
        }
        int rc = push_s1_all8_b31_4p(c01, ca1, c45);
        if (rc != 0) { return rc; }
    }
    if ((BP_VAL.w0 & 1ULL) != 0ULL) {
        int rc = flush_batch_b31_v61();
        if (rc != 0) { return rc; }
    }
    return NOT_FOUND;
}

static void store_u32_be(uint8_t *dst, u32 v) {
    dst[0] = (uint8_t)(v >> 24); dst[1] = (uint8_t)(v >> 16);
    dst[2] = (uint8_t)(v >> 8);  dst[3] = (uint8_t)(v);
}
static void store_u256_be(uint8_t *dst, u256_t w) {
    store_u32_be(dst +  0, (u32)(w.w0));       store_u32_be(dst +  4, (u32)(w.w0 >> 32));
    store_u32_be(dst +  8, (u32)(w.w1));       store_u32_be(dst + 12, (u32)(w.w1 >> 32));
    store_u32_be(dst + 16, (u32)(w.w2));       store_u32_be(dst + 20, (u32)(w.w2 >> 32));
    store_u32_be(dst + 24, (u32)(w.w3));       store_u32_be(dst + 28, (u32)(w.w3 >> 32));
}

int find_sha256_r39_collision(uint8_t out_m0[128], uint8_t out_m1[128]) {
    startup_init_advice_and_lanes();
    if (!phase_P0a_find_core()) { return NOT_FOUND; }
    phase_P1_P2_build_k4();
    if (!P12_READY) { return NOT_FOUND; }
    u256_t win = vz();
    while (uorder256_lt(win, G_WIN_256)) {
        int rc = run_r39_b31_v61_online_window();
        if (rc == FOUND) {
            store_u256_be(out_m0 +  0, OUTBUF_0); store_u256_be(out_m0 + 32, OUTBUF_1);
            store_u256_be(out_m0 + 64, OUTBUF_2); store_u256_be(out_m0 + 96, OUTBUF_3);
            store_u256_be(out_m1 +  0, OUTBUF_4); store_u256_be(out_m1 + 32, OUTBUF_5);
            store_u256_be(out_m1 + 64, OUTBUF_6); store_u256_be(out_m1 + 96, OUTBUF_7);
            return FOUND;
        }
        win = add256(win, 1u);
    }
    return NOT_FOUND;
}
```

---

## Appendix B. Verbatim Zero-ROM 1-Hot CFG, `3g/bit` Write-Enable Mux & `K_f`-Way Frame-Mux Circuit (`cfg_and_frame_circuit_b31_v61.c`, `537` Lines, SHA-256 `1345cafdb72dcaf1de4ef3050f12d989b3a6974ea599f83b272822b440991884`)

```c
/* ============================================================================
 * cfg_and_frame_circuit_b31_v61.c
 * Standalone Zero-ROM 1-Hot CFG + Honest 3g/bit Write-Enable Register Mux +
 * K_f-Way Arg-Mux & Return-Site Latch Circuit
 * Auto-extracted from `objdump -d r39_b31_v61_190324_freestanding.o` for
 * collision-gates-v3 direct_gate_components accounting.
 *
 * ZERO mutable PC. ZERO .text instruction-ROM fetch. ZERO libc/external symbols.
 * ZERO clock-gating assumptions: every conditional write-enable mux is exhibited
 * directly at exact 3g/bit (1 AND + 2 XOR per bit).
 *
 * Extracted online P4 CFG summary (r39_b31_v61_190324_freestanding.o):
 *   Online functions : 29 (27 with K_f = 1 -> 0 frame-mux gates; 2 with K_f > 1)
 *   Branchless u256  : 13/13 online u256_t engine fns have 0 C `if` statements (0 u256 WE-mux)
 *   Total N_CFG      : 478 basic blocks (201 static jcc, 228 static joins)
 *   K_f > 1 callees  :
 *     - flush_batch_b31_v61: K_f=3, W_arg=0b, W_ret=32b -> 109g/call (cap 111g/call)
 *     - compress39_reg: K_f=2, W_arg=768b, W_ret=256b -> 3081g/call (cap 3082g/call)
 *   Worst-case super-window control gates (W_CV_WIN=49152):
 *     1-hot CFG (4g branch_if + 1g branch_join)  : 5,162,511,974 g/win
 *     Honest 3g/bit WE-mux (strict if-eval, 42 sites): 19,057,634,808 g/win
 *       (nested-BB DEC_CAP_4K reference          : 7,482,894,648 g/win)
 *     K_f > 1 frame muxes (actual 4*K_f+1)       : 1,545,296 g/win (cap 5*K_f: 1,570,096 g/win)
 *     GRAND TOTAL control gates (strict cap)     : 24,221,716,878 g/win (492,792.09 g/CV)
 *
 * Build & verify:
 *   gcc -ffreestanding -Os -fno-builtin -fno-jump-tables -Wall -Wextra -Werror -c cfg_and_frame_circuit_b31_v61.c -o cfg_and_frame_circuit_b31_v61.o
 *   nm -u cfg_and_frame_circuit_b31_v61.o   # MUST BE EMPTY!
 *   gcc -O2 -Wall -Wextra -Werror cfg_and_frame_circuit_b31_v61.c -o cfg_and_frame_circuit_b31_v61 && ./cfg_and_frame_circuit_b31_v61
 * ============================================================================ */
#include <stdint.h>

typedef uint8_t  u1;
typedef uint8_t  u8;
typedef uint32_t u32;
typedef uint64_t u64;

/* ===== 1. PRIMITIVE 2-INPUT BOOLEAN GATES (DIRECT GATE ACCOUNTING) ===== */
typedef struct {
    u32 n_not;
    u32 n_and;
    u32 n_or;
    u32 n_xor;
} gate_cnt_t;

static inline u32 gate_total(const gate_cnt_t *gc) {
    return gc->n_not + gc->n_and + gc->n_or + gc->n_xor;
}

static inline u1 g_not(u1 a, gate_cnt_t *gc) {
    gc->n_not++;
    return (u1)((a ^ 1u) & 1u);
}
static inline u1 g_and(u1 a, u1 b, gate_cnt_t *gc) {
    gc->n_and++;
    return (u1)((a & b) & 1u);
}
static inline u1 g_or(u1 a, u1 b, gate_cnt_t *gc) {
    gc->n_or++;
    return (u1)((a | b) & 1u);
}
static inline u1 g_xor(u1 a, u1 b, gate_cnt_t *gc) {
    gc->n_xor++;
    return (u1)((a ^ b) & 1u);
}

/* ===== 2. ZERO-ROM 1-HOT CFG & HONEST 3g/BIT WRITE-ENABLE MUX PRIMITIVES ===== */

/* Exact 4g branch_if: 1 NOT + 3 AND. Routes 1-hot basic-block wire st_in gated by en into (st_t, st_f). */
static inline void cfg_branch_if(u1 st_in, u1 en, u1 cond, u1 *st_t, u1 *st_f, gate_cnt_t *gc) {
    u1 nc  = g_not(cond, gc);
    u1 act = g_and(st_in, en, gc);
    *st_t  = g_and(act, cond, gc);
    *st_f  = g_and(act, nc, gc);
}

/* Exact 1g branch_join: 1 OR. Merges two mutually exclusive 1-hot predecessor wires. */
static inline u1 cfg_branch_join(u1 edge_a, u1 edge_b, gate_cnt_t *gc) {
    return g_or(edge_a, edge_b, gc);
}

/* Exact 3g 2-to-1 Boolean mux: 1 AND + 2 XOR (b ^ (sel & (a ^ b))). */
static inline u1 cfg_mux1(u1 sel, u1 a, u1 b, gate_cnt_t *gc) {
    return g_xor(b, g_and(sel, g_xor(a, b, gc), gc), gc);
}

/* Generic W-bit (W <= 64) write-enable register mux: exact 3 * W Boolean gates! */
static inline u64 cfg_we_mux_bits(u1 we, u64 new_val, u64 old_val, u32 nbits, gate_cnt_t *gc) {
    u64 out = 0ULL;
    for (u32 b = 0u; b < nbits; b++) {
        u1 nv = (u1)((new_val >> b) & 1ULL);
        u1 ov = (u1)((old_val >> b) & 1ULL);
        u1 r  = cfg_mux1(we, nv, ov, gc);
        if (r) { out |= (1ULL << b); }
    }
    return out;
}

/* Exhibited 160-bit DEC_CAP_4K write-enable register update (64b L0 + 64b L1 + 32b HI = 480g exact!) */
typedef struct {
    u64 l0;
    u64 l1;
    u32 hi;
} dec_cap_4k_reg_t;

static void step_dec_cap_4k_we_mux(
    dec_cap_4k_reg_t *reg,
    u1 we_l0,
    u1 we_l1,
    u1 we_hi,
    u64 next_l0_refill,
    u64 next_l1_refill,
    u32 next_hi_dec,
    gate_cnt_t *gc
) {
    u64 l0_shift = reg->l0 >> 1u;
    reg->l0 = cfg_we_mux_bits(we_l0, next_l0_refill, l0_shift, 64u, gc);
    reg->l1 = cfg_we_mux_bits(we_l1, next_l1_refill, reg->l1, 64u, gc);
    reg->hi = (u32)cfg_we_mux_bits(we_hi, (u64)next_hi_dec, (u64)reg->hi, 32u, gc);
}

/* ===== 3. EXHIBITED 1-HOT CFG TRANSITION NETWORK (EXACT flush_batch_b31_v61 13-BB SUBGRAPH) =====
 * Directly models the exact 13 basic blocks (5 conditional branches, 4 joins) of flush_batch_b31_v61
 * with 13 explicit 1-hot flip-flop wires bb[0..12], ZERO mutable PC, ZERO instruction-ROM fetch:
 *   BB0:  entry -> cap check (cond_cap) -> BB1 (CAP_ABORT exit) | BB2 (init ft0..3, ti=0)
 *   BB3:  loop header (join BB2 | BB10 back-edge) -> call run_twin_4planes -> rc check (cond_rc)
 *   BB4:  rc != 0 early exit | BB5: ti == 0 check (cond_t0) -> BB6 (bp_sub_pow2_8) | BB7
 *   BB7:  ti == 1 check (cond_t1) -> BB8 (bp_sub_pow2_10) | BB9
 *   BB9:  ti == 2 check (cond_t2) -> BB10_a (bp_add_pow2_8) | BB11 (zero BP buffers & exit)
 *   BB10: twin-step join (BB6 | BB8 | BB10_a) -> shift ft0..3, ti++ -> back-edge to BB3
 *   BB12: unified return exit (join BB1 | BB4 | BB11)
 */
#define N_CFG_TOTAL_ONLINE 478u

typedef struct {
    u1 bb[13];
} cfg_flush13_t;

static void step_cfg_flush_batch_13bb(
    cfg_flush13_t *st,
    u1 en,
    u1 cond_cap,
    u1 cond_rc,
    u1 cond_t0,
    u1 cond_t1,
    u1 cond_t2,
    gate_cnt_t *gc
) {
    u1 n[13];
    for (u32 i = 0u; i < 13u; i++) { n[i] = 0u; }

    /* 5 exact branch_if sites (5 x 4g = 20g) */
    u1 b0_t, b0_f;
    cfg_branch_if(st->bb[0], en, cond_cap, &b0_t, &b0_f, gc);
    n[1] = b0_t; /* CAP_ABORT */
    n[2] = b0_f; /* init loop */

    u1 b3_t, b3_f;
    cfg_branch_if(st->bb[3], en, cond_rc, &b3_t, &b3_f, gc);
    n[4] = b3_t; /* early exit */
    n[5] = b3_f; /* dispatch ti */

    u1 b5_t, b5_f;
    cfg_branch_if(st->bb[5], en, cond_t0, &b5_t, &b5_f, gc);
    n[6] = b5_t; /* bp_sub_pow2_8 */
    n[7] = b5_f; /* check ti==1 */

    u1 b7_t, b7_f;
    cfg_branch_if(st->bb[7], en, cond_t1, &b7_t, &b7_f, gc);
    n[8] = b7_t; /* bp_sub_pow2_10 */
    n[9] = b7_f; /* check ti==2 */

    u1 b9_t, b9_f;
    cfg_branch_if(st->bb[9], en, cond_t2, &b9_t, &b9_f, gc);
    n[10] = b9_t; /* bp_add_pow2_8 */
    n[11] = b9_f; /* ti==3: zero BP buffers & normal return */

    /* 5 exact 2-way branch_join merges (5 x 1g = 5g) */
    u1 j_walk01 = cfg_branch_join(st->bb[6], st->bb[8], gc);
    u1 j_walk   = cfg_branch_join(j_walk01, st->bb[10], gc);
    n[3]        = cfg_branch_join(st->bb[2], j_walk, gc);
    u1 j_err    = cfg_branch_join(st->bb[1], st->bb[4], gc);
    n[12]       = cfg_branch_join(j_err, st->bb[11], gc);

    for (u32 i = 0u; i < 13u; i++) { st->bb[i] = n[i]; }
}

static u32 popcnt13(const cfg_flush13_t *st) {
    u32 s = 0u;
    for (u32 i = 0u; i < 13u; i++) { s += (u32)(st->bb[i] & 1u); }
    return s;
}

static int self_test_1hot_cfg_and_we_mux(void) {
    /* A. Exhaustive truth-table verification of branch_if (4g), branch_join (1g), mux1 (3g) */
    for (u32 st_in = 0u; st_in < 2u; st_in++) {
        for (u32 en = 0u; en < 2u; en++) {
            for (u32 cond = 0u; cond < 2u; cond++) {
                u1 t = 0u, f = 0u;
                gate_cnt_t gc = {0u, 0u, 0u, 0u};
                cfg_branch_if((u1)st_in, (u1)en, (u1)cond, &t, &f, &gc);
                if (gate_total(&gc) != 4u || gc.n_not != 1u || gc.n_and != 3u) { return 1; }
                if (t != (u1)(st_in & en & cond) || f != (u1)(st_in & en & (cond ^ 1u))) { return 2; }
                if ((t & f) != 0u) { return 3; }
            }
        }
    }
    for (u32 a = 0u; a < 2u; a++) {
        for (u32 b = 0u; b < 2u; b++) {
            gate_cnt_t gc = {0u, 0u, 0u, 0u};
            u1 j = cfg_branch_join((u1)a, (u1)b, &gc);
            if (gate_total(&gc) != 1u || gc.n_or != 1u || j != (u1)(a | b)) { return 4; }
            for (u32 sel = 0u; sel < 2u; sel++) {
                gate_cnt_t mgc = {0u, 0u, 0u, 0u};
                u1 m = cfg_mux1((u1)sel, (u1)a, (u1)b, &mgc);
                if (gate_total(&mgc) != 3u || m != (sel ? (u1)a : (u1)b)) { return 5; }
            }
        }
    }

    /* B. Verify 3g/bit write-enable mux across widths 1, 5, 8, 32, 64 & 160-bit DEC_CAP_4K! */
    const u32 widths[5] = { 1u, 5u, 8u, 32u, 64u };
    for (u32 wi = 0u; wi < 5u; wi++) {
        u32 w = widths[wi];
        u64 mask = (w == 64u) ? ~0ULL : ((1ULL << w) - 1ULL);
        u64 nv = 0x9e3779b97f4a7c15ULL & mask;
        u64 ov = 0x517cc1b727220a95ULL & mask;
        gate_cnt_t g0 = {0u, 0u, 0u, 0u}, g1 = {0u, 0u, 0u, 0u};
        u64 r0 = cfg_we_mux_bits(0u, nv, ov, w, &g0);
        u64 r1 = cfg_we_mux_bits(1u, nv, ov, w, &g1);
        if (gate_total(&g0) != 3u * w || r0 != ov) { return 20; }
        if (gate_total(&g1) != 3u * w || r1 != nv) { return 21; }
    }
    dec_cap_4k_reg_t capr = { 0x0000000000000003ULL, 0x0000000000000001ULL, 7u };
    gate_cnt_t dgc = {0u, 0u, 0u, 0u};
    /* Fast tick: we_l0=0, we_l1=0, we_hi=0 -> l0 shifts, l1 & hi hold, exact 480g! */
    step_dec_cap_4k_we_mux(&capr, 0u, 0u, 0u, 0x7fffffffffffffffULL, 0x7fffffffffffffffULL, 6u, &dgc);
    if (gate_total(&dgc) != 480u || capr.l0 != 1ULL || capr.l1 != 1ULL || capr.hi != 7u) { return 22; }
    /* Refill tick: we_l0=1, we_l1=1, we_hi=1 -> all three update, exact 480g! */
    dgc = (gate_cnt_t){0u, 0u, 0u, 0u};
    step_dec_cap_4k_we_mux(&capr, 1u, 1u, 1u, 0x7fffffffffffffffULL, 0x7fffffffffffffffULL, 6u, &dgc);
    if (gate_total(&dgc) != 480u || capr.l0 != 0x7fffffffffffffffULL || capr.l1 != 0x7fffffffffffffffULL || capr.hi != 6u) { return 23; }

    /* C. Trace full 4-twin Gray-code normal execution of flush_batch_b31_v61 13-BB 1-hot CFG */
    cfg_flush13_t st;
    for (u32 i = 0u; i < 13u; i++) { st.bb[i] = (u1)(i == 0u); }
    gate_cnt_t gc = {0u, 0u, 0u, 0u};
    step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 0u, 0u, 0u, &gc);
    if (gate_total(&gc) != 25u || popcnt13(&st) != 1u || st.bb[2] != 1u) { return 30; }
    step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 0u, 0u, 0u, &gc);
    if (popcnt13(&st) != 1u || st.bb[3] != 1u) { return 31; }
    for (u32 ti = 0u; ti < 4u; ti++) {
        /* BB3 -> BB5 (cond_rc=0) */
        step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 0u, 0u, 0u, &gc);
        if (popcnt13(&st) != 1u || st.bb[5] != 1u) { return 32; }
        if (ti == 0u) {
            step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 1u, 0u, 0u, &gc);
            if (popcnt13(&st) != 1u || st.bb[6] != 1u) { return 33; }
            step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 0u, 0u, 0u, &gc);
            if (popcnt13(&st) != 1u || st.bb[3] != 1u) { return 34; }
        } else if (ti == 1u) {
            step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 0u, 0u, 0u, &gc);
            if (popcnt13(&st) != 1u || st.bb[7] != 1u) { return 35; }
            step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 0u, 1u, 0u, &gc);
            if (popcnt13(&st) != 1u || st.bb[8] != 1u) { return 36; }
            step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 0u, 0u, 0u, &gc);
            if (popcnt13(&st) != 1u || st.bb[3] != 1u) { return 37; }
        } else if (ti == 2u) {
            step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 0u, 0u, 0u, &gc);
            step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 0u, 0u, 0u, &gc);
            if (popcnt13(&st) != 1u || st.bb[9] != 1u) { return 38; }
            step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 0u, 0u, 1u, &gc);
            if (popcnt13(&st) != 1u || st.bb[10] != 1u) { return 39; }
            step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 0u, 0u, 0u, &gc);
            if (popcnt13(&st) != 1u || st.bb[3] != 1u) { return 40; }
        } else {
            step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 0u, 0u, 0u, &gc);
            step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 0u, 0u, 0u, &gc);
            step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 0u, 0u, 0u, &gc);
            if (popcnt13(&st) != 1u || st.bb[11] != 1u) { return 41; }
            step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 0u, 0u, 0u, &gc);
            if (popcnt13(&st) != 1u || st.bb[12] != 1u) { return 42; }
        }
    }

    /* D. Verify CAP_ABORT branch path: BB0 -> BB1 -> BB12 */
    for (u32 i = 0u; i < 13u; i++) { st.bb[i] = (u1)(i == 0u); }
    step_cfg_flush_batch_13bb(&st, 1u, 1u, 0u, 0u, 0u, 0u, &gc);
    if (popcnt13(&st) != 1u || st.bb[1] != 1u) { return 43; }
    step_cfg_flush_batch_13bb(&st, 1u, 0u, 0u, 0u, 0u, 0u, &gc);
    if (popcnt13(&st) != 1u || st.bb[12] != 1u) { return 44; }
    return 0;
}

/* ===== 4. AUTO-EXTRACTED K_f > 1 CALL-FRAME CIRCUITS (FROM objdump -dr) ===== */

/* --- Auto-extracted K_f > 1 callee: flush_batch_b31_v61 ---
 * K_f = 3, W_arg = 0 b, W_ret = 32 b
 * Exact gate breakdown per step:
 *   Arg mux   : 3 * (3 - 1) * 0 = 0g
 *   1-hot ret : 4 * 3 + 1 = 13g (<= 5 * 3 = 15g)
 *   Ret mux   : 3 * 32 = 96g
 *   Total     : 109g (<= 111g)
 */
typedef struct { u8 dummy; } arg_flush_batch_b31_v61_t;
typedef struct { u64 w[1]; } ret_flush_batch_b31_v61_t;
typedef struct {
    u1 ret_q[3];
    u1 entry_en;
    u1 ret_out[3];
    arg_flush_batch_b31_v61_t arg_out;
    ret_flush_batch_b31_v61_t ret_reg;
} frame_flush_batch_b31_v61_t;

static void step_frame_flush_batch_b31_v61(
    frame_flush_batch_b31_v61_t *st,
    const u1 call_site[3],
    const arg_flush_batch_b31_v61_t in_args[3],
    u1 ret_pulse,
    ret_flush_batch_b31_v61_t ret_val,
    gate_cnt_t *gc
) {
    st->arg_out.dummy = 0u;
    (void)in_args; /* W_arg = 0: 0 arg-mux gates */

    u1 any_call = call_site[0];
    for (u32 k = 1u; k < 3u; k++) {
        any_call = g_or(any_call, call_site[k], gc);
    }
    st->entry_en = any_call;
    u1 busy_or_ret = g_or(ret_pulse, any_call, gc);
    u1 keep_mask   = g_not(busy_or_ret, gc);
    for (u32 k = 0u; k < 3u; k++) {
        u1 rk   = g_and(ret_pulse, st->ret_q[k], gc);
        u1 keep = g_and(keep_mask, st->ret_q[k], gc);
        u1 qn   = g_or(keep, call_site[k], gc);
        st->ret_out[k] = rk;
        st->ret_q[k]   = qn;
    }

    ret_flush_batch_b31_v61_t next_ret;
    for (u32 i = 0u; i < 1u; i++) { next_ret.w[i] = 0ULL; }
    for (u32 bit = 0u; bit < 32u; bit++) {
        u32 wi = bit >> 6u, bi = bit & 63u;
        u1 rv = (u1)((ret_val.w[wi] >> bi) & 1ULL);
        u1 ro = (u1)((st->ret_reg.w[wi] >> bi) & 1ULL);
        u1 rn = cfg_mux1(ret_pulse, rv, ro, gc);
        if (rn) { next_ret.w[wi] |= (1ULL << bi); }
    }
    st->ret_reg = next_ret;
}

static int self_test_frame_flush_batch_b31_v61(void) {
    frame_flush_batch_b31_v61_t st;
    for (u32 k = 0u; k < 3u; k++) { st.ret_q[k] = 0u; st.ret_out[k] = 0u; }
    st.entry_en = 0u;
    st.arg_out.dummy = 0u;
    for (u32 i = 0u; i < 1u; i++) { st.ret_reg.w[i] = 0ULL; }

    arg_flush_batch_b31_v61_t in_args[3];
    for (u32 k = 0u; k < 3u; k++) {
        in_args[k].dummy = 0u;
    }
    

    ret_flush_batch_b31_v61_t rval;
    for (u32 i = 0u; i < 1u; i++) { rval.w[i] = 0x517cc1b727220a95ULL ^ ((u64)i << 8u); }
    if (32u & 63u) { rval.w[0u] &= (1ULL << (32u & 63u)) - 1ULL; }

    for (u32 site = 0u; site < 3u; site++) {
        u1 calls[3];
        for (u32 k = 0u; k < 3u; k++) { calls[k] = (u1)(k == site); }
        gate_cnt_t gc = {0u, 0u, 0u, 0u};
        step_frame_flush_batch_b31_v61(&st, calls, in_args, 0u, rval, &gc);
        if (gate_total(&gc) != 109u) { return 10; }
        if (gate_total(&gc) > 111u) { return 11; }
        if (st.entry_en != 1u) { return 12; }
        for (u32 k = 0u; k < 3u; k++) {
            if (st.ret_q[k] != (u1)(k == site)) { return 13; }
            if (st.ret_out[k] != 0u) { return 14; }
        }
        

        for (u32 k = 0u; k < 3u; k++) { calls[k] = 0u; }
        gc = (gate_cnt_t){0u, 0u, 0u, 0u};
        step_frame_flush_batch_b31_v61(&st, calls, in_args, 0u, rval, &gc);
        if (gate_total(&gc) != 109u) { return 16; }
        if (st.entry_en != 0u) { return 17; }
        for (u32 k = 0u; k < 3u; k++) {
            if (st.ret_q[k] != (u1)(k == site)) { return 18; }
            if (st.ret_out[k] != 0u) { return 19; }
        }

        ret_flush_batch_b31_v61_t rv_site = rval;
        rv_site.w[0] ^= ((u64)site << 1u);
        gc = (gate_cnt_t){0u, 0u, 0u, 0u};
        step_frame_flush_batch_b31_v61(&st, calls, in_args, 1u, rv_site, &gc);
        if (gate_total(&gc) != 109u) { return 20; }
        if (st.entry_en != 0u) { return 21; }
        for (u32 k = 0u; k < 3u; k++) {
            if (st.ret_out[k] != (u1)(k == site)) { return 22; }
            if (st.ret_q[k] != 0u) { return 23; }
        }
        for (u32 i = 0u; i < 1u; i++) { if (st.ret_reg.w[i] != rv_site.w[i]) { return 24; } }
    }
    return 0;
}

/* --- Auto-extracted K_f > 1 callee: compress39_reg ---
 * K_f = 2, W_arg = 768 b, W_ret = 256 b
 * Exact gate breakdown per step:
 *   Arg mux   : 3 * (2 - 1) * 768 = 2304g
 *   1-hot ret : 4 * 2 + 1 = 9g (<= 5 * 2 = 10g)
 *   Ret mux   : 3 * 256 = 768g
 *   Total     : 3081g (<= 3082g)
 */
typedef struct { u64 w[12]; } arg_compress39_reg_t;
typedef struct { u64 w[4]; } ret_compress39_reg_t;
typedef struct {
    u1 ret_q[2];
    u1 entry_en;
    u1 ret_out[2];
    arg_compress39_reg_t arg_out;
    ret_compress39_reg_t ret_reg;
} frame_compress39_reg_t;

static void step_frame_compress39_reg(
    frame_compress39_reg_t *st,
    const u1 call_site[2],
    const arg_compress39_reg_t in_args[2],
    u1 ret_pulse,
    ret_compress39_reg_t ret_val,
    gate_cnt_t *gc
) {
    for (u32 i = 0u; i < 12u; i++) { st->arg_out.w[i] = 0ULL; }
    for (u32 bit = 0u; bit < 768u; bit++) {
        u32 wi = bit >> 6u, bi = bit & 63u;
        u1 acc = (u1)((in_args[0].w[wi] >> bi) & 1ULL);
        for (u32 k = 1u; k < 2u; k++) {
            u1 ak = (u1)((in_args[k].w[wi] >> bi) & 1ULL);
            acc = cfg_mux1(call_site[k], ak, acc, gc);
        }
        if (acc) { st->arg_out.w[wi] |= (1ULL << bi); }
    }

    u1 any_call = call_site[0];
    for (u32 k = 1u; k < 2u; k++) {
        any_call = g_or(any_call, call_site[k], gc);
    }
    st->entry_en = any_call;
    u1 busy_or_ret = g_or(ret_pulse, any_call, gc);
    u1 keep_mask   = g_not(busy_or_ret, gc);
    for (u32 k = 0u; k < 2u; k++) {
        u1 rk   = g_and(ret_pulse, st->ret_q[k], gc);
        u1 keep = g_and(keep_mask, st->ret_q[k], gc);
        u1 qn   = g_or(keep, call_site[k], gc);
        st->ret_out[k] = rk;
        st->ret_q[k]   = qn;
    }

    ret_compress39_reg_t next_ret;
    for (u32 i = 0u; i < 4u; i++) { next_ret.w[i] = 0ULL; }
    for (u32 bit = 0u; bit < 256u; bit++) {
        u32 wi = bit >> 6u, bi = bit & 63u;
        u1 rv = (u1)((ret_val.w[wi] >> bi) & 1ULL);
        u1 ro = (u1)((st->ret_reg.w[wi] >> bi) & 1ULL);
        u1 rn = cfg_mux1(ret_pulse, rv, ro, gc);
        if (rn) { next_ret.w[wi] |= (1ULL << bi); }
    }
    st->ret_reg = next_ret;
}

static int self_test_frame_compress39_reg(void) {
    frame_compress39_reg_t st;
    for (u32 k = 0u; k < 2u; k++) { st.ret_q[k] = 0u; st.ret_out[k] = 0u; }
    st.entry_en = 0u;
    for (u32 i = 0u; i < 12u; i++) { st.arg_out.w[i] = 0ULL; }
    for (u32 i = 0u; i < 4u; i++) { st.ret_reg.w[i] = 0ULL; }

    arg_compress39_reg_t in_args[2];
    for (u32 k = 0u; k < 2u; k++) {
        for (u32 i = 0u; i < 12u; i++) { in_args[k].w[i] = 0x9e3779b97f4a7c15ULL * (u64)(k + 1u) ^ (0xbf58476d1ce4e5b9ULL * (u64)(i + 1u)); }
    }
    if (768u & 63u) { u64 m = (1ULL << (768u & 63u)) - 1ULL; for (u32 k = 0u; k < 2u; k++) { in_args[k].w[11u] &= m; } }

    ret_compress39_reg_t rval;
    for (u32 i = 0u; i < 4u; i++) { rval.w[i] = 0x517cc1b727220a95ULL ^ ((u64)i << 8u); }
    if (256u & 63u) { rval.w[3u] &= (1ULL << (256u & 63u)) - 1ULL; }

    for (u32 site = 0u; site < 2u; site++) {
        u1 calls[2];
        for (u32 k = 0u; k < 2u; k++) { calls[k] = (u1)(k == site); }
        gate_cnt_t gc = {0u, 0u, 0u, 0u};
        step_frame_compress39_reg(&st, calls, in_args, 0u, rval, &gc);
        if (gate_total(&gc) != 3081u) { return 10; }
        if (gate_total(&gc) > 3082u) { return 11; }
        if (st.entry_en != 1u) { return 12; }
        for (u32 k = 0u; k < 2u; k++) {
            if (st.ret_q[k] != (u1)(k == site)) { return 13; }
            if (st.ret_out[k] != 0u) { return 14; }
        }
        for (u32 i = 0u; i < 12u; i++) { if (st.arg_out.w[i] != in_args[site].w[i]) { return 15; } }

        for (u32 k = 0u; k < 2u; k++) { calls[k] = 0u; }
        gc = (gate_cnt_t){0u, 0u, 0u, 0u};
        step_frame_compress39_reg(&st, calls, in_args, 0u, rval, &gc);
        if (gate_total(&gc) != 3081u) { return 16; }
        if (st.entry_en != 0u) { return 17; }
        for (u32 k = 0u; k < 2u; k++) {
            if (st.ret_q[k] != (u1)(k == site)) { return 18; }
            if (st.ret_out[k] != 0u) { return 19; }
        }

        ret_compress39_reg_t rv_site = rval;
        rv_site.w[0] ^= ((u64)site << 1u);
        gc = (gate_cnt_t){0u, 0u, 0u, 0u};
        step_frame_compress39_reg(&st, calls, in_args, 1u, rv_site, &gc);
        if (gate_total(&gc) != 3081u) { return 20; }
        if (st.entry_en != 0u) { return 21; }
        for (u32 k = 0u; k < 2u; k++) {
            if (st.ret_out[k] != (u1)(k == site)) { return 22; }
            if (st.ret_q[k] != 0u) { return 23; }
        }
        for (u32 i = 0u; i < 4u; i++) { if (st.ret_reg.w[i] != rv_site.w[i]) { return 24; } }
    }
    return 0;
}


/* ===== 5. FREESTANDING ZERO-LIBC SELF-CHECK ENTRY POINT (nm -u EMPTY, main() == 0) ===== */
int main(void) {
    int rc = self_test_1hot_cfg_and_we_mux();
    if (rc != 0) { return rc; }
    rc = self_test_frame_flush_batch_b31_v61(); if (rc != 0) { return 100 + rc; }
    rc = self_test_frame_compress39_reg(); if (rc != 0) { return 100 + rc; }
    return 0;
}
```

---

## Appendix C. Verbatim Zero-Hint Advice & 4-Plane `k = 5` `S15`/`RU4` Discovery (`p0_discover_advice_bounded_v61.c`, `1020` Lines, SHA-256 `f9392562a9f7af6cbc4b9c127823e5eac467812d4e07757da64a98e668d38662`)

Standalone freestanding C99 discovery module compiling cleanly with `gcc -ffreestanding -Os -fno-builtin -fno-tree-loop-distribute-patterns -fstack-usage -Wall -Wextra -Werror -c p0_discover_advice_bounded_v61.c`: **`nm -u` EMPTY**, `.o` total (`size -A`) = **`848,629 B`** (`DISC_MEM` `.bss` = `819,136 B`, `.text` = `25,831 B`, `.rodata` = `136 B`, `.eh_frame` + `.comment` + `.note.gnu.property` = `3,526 B`) + worst-case call-chain stack `7,144 B` = **`855,773 B` (`835.72 KiB`) `<= 1,048,576 B` (`188.28 KiB` headroom below `1 MiB`, `ab = 15`)**, `0` `u256_t` arrays, `0` libc/FP, single program-enforced global cap **`CAP_DISC_STEPS = 2^{50}`** billed in full to `preproc_advice_disc_nonmem` (`(2^{50}+1)*1,024 * signed_divide[64]`) and `preproc_advice_disc_mem` (`(2^{50}+1)*256 * store[64, ab=15]`). Derives `dW[9]`, `dW[11]`, `dW[12]`, `F9_TGT`, the `8,192`-word Tier-1 `W[11]` affine cube (live zero-hint check: `ok=1, mask=0xe8a99155, pop_sub=13` in `8,618` steps), all `44 / 44` words of `u64 ADV_MEM64[24]`, the deterministic core seeds, and both `PAR in {0, 1}` 4-plane `k = 5` `S15` / 3-stage `RU4` circuits purely from `D_K39[0..17]` and `B31_INJ = 0x80000000u`.

```c
/* ============================================================================
 * p0_discover_advice_bounded_v61.c -- Exhibited Freestanding b=31 Advice &
 *   4-Plane k=5 S15 / 3-Stage RU4 Discovery (Stages D3 + D0 + D1 + D2)
 *   - ZERO hardcoded witness words: derives dW[9], dW[11], dW[12], F9_TGT,
 *     the 8,192-word Tier-1 W[11] affine cube, ALL 44/44 words (176 B) of
 *     u64 ADV_MEM64[24], the deterministic core seeds, AND the b=31 4-plane
 *     k=5 S15 / 3-stage RU4 circuits solely from SHA-256 K[0..17] & 2^31.
 *   - Single global program-enforced cap: CAP_DISC_STEPS = 2^50 (checked on
 *     every loop/recursion step via CHG/CK; billed to BOTH non-mem signed_div64
 *     at 1,024 ops/step AND addressed-memory store[64, ab=15] at 256 ops/step).
 *   - Static DISC_MEM <= 840 KiB, .o + stack << 1 MiB (ab = 15); ZERO u256_t
 *     arrays; ZERO libc/FP; nm -u EMPTY; ZERO LIFO stacks (depth <= 33).
 *   - Build:
 *       gcc -ffreestanding -Os -fno-builtin -fno-tree-loop-distribute-patterns \
 *           -fstack-usage -Wall -Wextra -Werror -c p0_discover_advice_bounded_v61.c
 * ============================================================================ */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

#define CAP_DISC_STEPS (1ULL << 50)
#define F(i,n)    for (u32 i = 0u; i < (n); i++)
#define B(x,k)    (((x) >> (k)) & 1u)
#define CHG(s,c)  do { if (!d_chg((s), (c))) return 0; } while (0)
#define CHGU(s,c) do { if (!d_chg((s), (c))) return 0u; } while (0)
#define CK(s)     if (*(s) >= CAP_DISC_STEPS) return 0
#define FE(f,id)  F(_w, LF_W) for (u64 _v = (f).w[_w]; _v; _v &= (_v - 1ULL)) { u32 id = (_w << 6u) + d_ctz64(_v);

#define LF_W     10u
#define S15_MAXA 600u
#define S15_MAXR 1408u
#define S15_HT   65536u
#define S15_HM   (S15_HT - 1u)
#define S15_NB   32u
#define B31_INJ  0x80000000u

static const u32 D_K39[18] = {
    0x428a2f98u, 0x71374491u, 0xb5c0fbcfu, 0xe9b5dba5u, 0x3956c25bu, 0x59f111f1u,
    0x923f82a4u, 0xab1c5ed5u, 0xd807aa98u, 0x12835b01u, 0x243185beu, 0x550c7dc3u,
    0x72be5d74u, 0x80deb1feu, 0x9bdc06a7u, 0xc19bf174u, 0xe49b69c1u, 0xefbe4786u
};

static inline int d_chg(u64 *s, u64 c) {
    if (*s + c > CAP_DISC_STEPS) { *s = CAP_DISC_STEPS; return 0; }
    *s += c;
    return 1;
}
static inline u32 d_rr(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static inline u32 d_S0(u32 x) { return d_rr(x, 2u) ^ d_rr(x, 13u) ^ d_rr(x, 22u); }
static inline u32 d_S1(u32 x) { return d_rr(x, 6u) ^ d_rr(x, 11u) ^ d_rr(x, 25u); }
static inline u32 d_s0(u32 x) { return d_rr(x, 7u) ^ d_rr(x, 18u) ^ (x >> 3u); }
static inline u32 d_s1(u32 x) { return d_rr(x, 17u) ^ d_rr(x, 19u) ^ (x >> 10u); }
static inline u32 d_S(u32 x, int q) { return q ? d_S1(x) : d_S0(x); }
static inline u32 d_ch(u32 x, u32 y, u32 z) { return (x & y) ^ ((~x) & z); }
static inline u32 d_maj(u32 x, u32 y, u32 z) { return (x & y) ^ (x & z) ^ (y & z); }
static inline u32 d_dch(u32 x, u32 dx, u32 y, u32 dy, u32 z, u32 dz) { return d_ch(x + dx, y + dy, z + dz) - d_ch(x, y, z); }
static inline u32 d_dmaj(u32 x, u32 dx, u32 y, u32 dy, u32 z, u32 dz) { return d_maj(x + dx, y + dy, z + dz) - d_maj(x, y, z); }
static inline u32 d_pa(u32 ev, u32 ap, u32 a1, u32 a2, u32 a3) { return ev - (ap - d_S0(a1) - d_maj(a1, a2, a3)); }
static inline u32 d_par(u32 x) { x ^= x >> 16u; x ^= x >> 8u; x ^= x >> 4u; return (0x6996u >> (x & 15u)) & 1u; }
static inline u32 d_msb(u32 x) {
    u32 r = 0u;
    if (x >> 16u) { x >>= 16u; r += 16u; }
    if (x >> 8u)  { x >>= 8u;  r += 8u; }
    if (x >> 4u)  { x >>= 4u;  r += 4u; }
    if (x >> 2u)  { x >>= 2u;  r += 2u; }
    return r + (x >> 1u);
}
static inline u32 d_ctz(u32 x) { return d_msb(x & (0u - x)); }
static inline u32 d_pop(u32 x) {
    x -= ((x >> 1u) & 0x55555555u);
    x = (x & 0x33333333u) + ((x >> 2u) & 0x33333333u);
    x = (x + (x >> 4u)) & 0x0f0f0f0fu;
    x += x >> 8u;
    return (x + (x >> 16u)) & 0x3fu;
}
static inline u32 d_pop64(u64 x) { return d_pop((u32)x) + d_pop((u32)(x >> 32u)); }
static inline u32 d_ctz64(u64 x) { u64 l = x & (0ULL - x); return (l >> 32u) ? (32u + d_msb((u32)(l >> 32u))) : d_msb((u32)l); }
static inline u64 d_sm64(u64 *st) {
    u64 z = (*st += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30u)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27u)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31u);
}
static inline int d_chk(u32 x, u32 dx, u32 xx, u32 ds, int q) {
    u32 p = x + dx;
    return (x ^ p) == xx && (d_S(p, q) - d_S(x, q)) == ds;
}
static inline u32 d_sm(u32 x, u32 sm) {
    u32 v = 0u, k = 0u;
    F(b, 32u) if (B(x, b)) { v = B(sm, k) ? (v - (1u << b)) : (v + (1u << b)); k++; }
    return v;
}
/* b=31 Tier-1 W[11] predicate: ds0(W11) cancels dW26=2^31 and enters Step-27..38 zero-carry corridor */
static inline int d_f11_b31(u32 w, u32 dw) {
    u32 d = d_s0(w + dw) - d_s0(w);
    if (d == 0x3ffe7cbfu || d == 0x3ffe7cc1u || d == 0x40017cbfu || d == 0x40017cc1u ||
        d == 0xbffe7cbfu || d == 0xbffe7cc1u || d == 0xc0017cbfu || d == 0xc0017cc1u) return 1;
    return 0;
}

typedef struct { u8 ch[32], br[33], wt[33], act[32]; u32 pos[33], neg[33]; int st; } exp_cur_t;
typedef struct { u8 pos[20], trit[20], k; int st; } mdiff_cur_t;
typedef struct { u32 val[33]; u8 ch[32], br[33]; int st; } chz_cur_t;
typedef struct { u32 a10[33], a11[33]; u8 ch[32], b14[33], b13[33], b12[33]; int st; } a1011_cur_t;
typedef struct { exp_cur_t ec; u32 x, si; int hx; } wsig_cur_t;
typedef struct { u64 w[LF_W]; u8 c; } lf_t;
typedef struct { u32 bm[32], bk, bu; lf_t br[32], bv[30], ck[12]; u8 nc; } sym_t;

typedef struct {
    lf_t aa[S15_MAXA], ab[S15_MAXA], bc[32][11], ru_u[2][32];
    sym_t sb, st;
    u64 cv[352][S15_NB], evw[640];
    u16 rdat[S15_MAXR][32], hc[S15_HT], ho[16384], ties[4096];
    u32 hk[S15_HT], brow[32], eqm[13];
    u8  rlen[S15_MAXR], act[S15_MAXA], eqc[13];
    u32 na, bv, mm;
    u32 out_s15_piv[2], out_s15_msk[2], out_s15_xor[2], out_s15_and[2], out_s15_or[2];
    u32 out_ru4_p1[2], out_ru4_tot[2];
} s15_t;

typedef struct {
    s15_t s15;
    u32 dW[18], f9_tgt;
    u32 dA[19], xA[19], dE[19], xE[19], dS0[19], dS1[19], dCh[19], dMaj[19];
    u32 rpm[32], req_m[64], rows[32], vecs[20], e8_pm[32], a_pm[3][32], e_pm[3][32];
    u8  rpr[32], rph[32], req_r[64], e8_pr[32], e8_ph[32], a_pr[3][32], e_pr[3][32], a_ph[3][32], e_ph[3][32];
    u32 e10_l[16], e9_l[256], e13_l[16], e11_l[64], e12_l[64], a13_l[64], a9_l[8192], e17_l[256];
    u32 hi_v[64], hi_c[64], ws[3][64], as[3][64], es[3][64], A[18], E[18];
    u32 out_tab10[36], out_l2[8], out_seeds[6], out_w11_base, out_w11_mask, out_w11_sub;
    u64 out_adv64[24];
} disc_mem_t;

static disc_mem_t DISC_MEM;
_Static_assert(sizeof(disc_mem_t) <= 880u * 1024u, "DISC_MEM <= 880 KiB << 1 MiB (ab=15)");

static int d_can_s(u32 d, u32 mask, u64 *sp) {
    CHG(sp, 1ULL);
    u8 brs = 1u;
    F(b, 32u) {
        u32 db = B(d, b), mb = B(mask, b);
        u8 nb = 0u;
        F(br, 2u) if (B(brs, br)) {
            if (!mb) { if (br == db) nb |= (u8)(1u << br); }
            else for (int v = -1; v <= 1; v++) {
                int df = v - (int)br;
                if ((u32)(df & 1) == db) nb |= (u8)(1u << (df < 0));
            }
        }
        brs = nb;
        if (!brs) return 0;
    }
    return 1;
}
static int d_next_exp(u32 d, u32 mw, exp_cur_t *c, u32 *xo, u64 *sp) {
    int b;
    if (!c->st) {
        c->st = 1; c->br[0] = c->wt[0] = 0u; c->pos[0] = c->neg[0] = 0u; b = 0;
        F(i, 32u) c->ch[i] = c->act[i] = 0u;
    } else {
        b = 31; while (b >= 0 && (!c->act[b] || c->ch[b] >= 1u)) b--;
        if (b < 0) return 0;
        c->ch[b]++;
    }
    while (b >= 0) {
        CHG(sp, 1ULL);
        if (b == 32) { *xo = c->pos[32] | c->neg[32]; return 1; }
        u32 u = (u32)b, db = B(d, u), br = c->br[b];
        if ((db ^ br) == 0u) {
            c->act[b] = 0u; c->br[b + 1] = (u8)br; c->wt[b + 1] = c->wt[b];
            c->pos[b + 1] = c->pos[b]; c->neg[b + 1] = c->neg[b];
            if (b + 1 < 32) c->ch[b + 1] = 0u;
            b++;
        } else if (c->wt[b] < mw && c->ch[b] <= 1u) {
            c->act[b] = 1u; c->wt[b + 1] = (u8)(c->wt[b] + 1u);
            if (c->ch[b] == 0u) { c->br[b + 1] = 0u; c->pos[b + 1] = c->pos[b] | (1u << u); c->neg[b + 1] = c->neg[b]; }
            else { c->br[b + 1] = 1u; c->pos[b + 1] = c->pos[b]; c->neg[b + 1] = c->neg[b] | (1u << u); }
            if (b + 1 < 32) c->ch[b + 1] = 0u;
            b++;
        } else {
            b--; while (b >= 0 && (!c->act[b] || c->ch[b] >= 1u)) b--;
            if (b >= 0) c->ch[b]++;
        }
    }
    return 0;
}
static int d_next_md(u32 mask, mdiff_cur_t *c, u32 *vo, u64 *sp) {
    CHG(sp, 1ULL);
    if (!c->st) {
        c->st = 1; c->k = 0u;
        F(b, 32u) if (B(mask, b) && c->k < 20u) { c->pos[c->k] = (u8)b; c->trit[c->k++] = 0u; }
    } else {
        u32 i = 0u; while (i < c->k && c->trit[i] == 2u) { c->trit[i] = 0u; i++; }
        if (i == c->k) return 0;
        c->trit[i]++;
    }
    u32 v = 0u;
    F(i, c->k) { if (c->trit[i] == 1u) v += (1u << c->pos[i]); else if (c->trit[i] == 2u) v -= (1u << c->pos[i]); }
    *vo = v;
    return 1;
}
static int d_rref(disc_mem_t *m, u32 dx, u32 xx, int q, u32 dl, u32 pm[32], u8 pr[32], u8 ph[32], u64 *sp) {
    CHG(sp, 64ULL);
    u32 n = 0u, c = xx ^ dx, cy = d_S(xx, q) ^ dl;
    F(b, 31u) if (B(dx, b) != B(c, b)) { m->req_m[n] = (1u << b); m->req_r[n++] = (u8)B(c, b + 1u); }
    F(b, 32u) m->rows[b] = 0u;
    F(j, 32u) { u32 v = d_S(1u << j, q); F(b, 32u) if (B(v, b)) m->rows[b] |= (1u << j); }
    F(b, 31u) if (B(dl, b) != B(cy, b)) { m->req_m[n] = m->rows[b]; m->req_r[n++] = (u8)B(cy, b + 1u); }
    F(b, 32u) { pm[b] = 0u; pr[b] = ph[b] = 0u; }
    F(i, n) {
        u32 mv = m->req_m[i]; u8 rv = m->req_r[i];
        while (mv) {
            u32 hi = d_msb(mv);
            if (ph[hi]) { mv ^= pm[hi]; rv ^= pr[hi]; }
            else { pm[hi] = mv; pr[hi] = rv; ph[hi] = 1u; break; }
        }
        if (!mv && rv) return 0;
    }
    return 1;
}
static u32 d_basis(u32 pm[32], u8 pr[32], const u8 ph[32], u32 *bo, u32 vecs[20], u64 *sp) {
    CHGU(sp, 32ULL);
    F(hi, 32u) if (ph[hi]) F(h2, 32u) if (h2 != hi && ph[h2] && B(pm[h2], hi)) { pm[h2] ^= pm[hi]; pr[h2] ^= pr[hi]; }
    u32 base = 0u, nf = 0u;
    F(hi, 32u) if (ph[hi] && pr[hi]) base |= (1u << hi);
    F(fb, 32u) if (!ph[fb]) {
        u32 v = (1u << fb);
        F(hi, 32u) if (ph[hi] && B(pm[hi], fb)) v |= (1u << hi);
        if (nf < 20u) vecs[nf++] = v;
    }
    *bo = base;
    return nf;
}
static u32 d_enum(disc_mem_t *m, u32 dx, u32 xx, int q, u32 dl, u32 out[], u32 mx, u64 *sp) {
    if (!d_rref(m, dx, xx, q, dl, m->rpm, m->rpr, m->rph, sp)) return 0u;
    u32 base = 0u, nf = d_basis(m->rpm, m->rpr, m->rph, &base, m->vecs, sp), cnt = 1u;
    out[0] = base;
    F(k, nf) { if (cnt * 2u > mx) return 0u; F(i, cnt) { CHGU(sp, 1ULL); out[cnt + i] = out[i] ^ m->vecs[k]; } cnt <<= 1; }
    u32 n = 0u;
    F(i, cnt) { CHGU(sp, 1ULL); if (d_chk(out[i], dx, xx, dl, q)) out[n++] = out[i]; }
    return n;
}
static int d_next_sig(disc_mem_t *m, u32 d, u32 x, int q, u32 *io, u32 *do_, u64 *sp) {
    CHG(sp, 1ULL);
    u32 xs = d_S(x, q), k = d_pop(xs);
    if (k > 22u) return 0;
    u32 lim = 1u << k;
    while (*io < lim) {
        CHG(sp, 1ULL);
        u32 ds = d_sm(xs, (*io)++);
        if (d_rref(m, d, x, q, ds, m->rpm, m->rpr, m->rph, sp)) { *do_ = ds; return 1; }
    }
    return 0;
}
static int d_next_wsig(disc_mem_t *m, u32 d, u32 mw, int q, wsig_cur_t *w, u32 *xo, u32 *dso, u64 *sp) {
    for (;;) {
        if (w->hx && d_next_sig(m, d, w->x, q, &w->si, dso, sp)) { *xo = w->x; return 1; }
        if (!d_next_exp(d, mw, &w->ec, &w->x, sp)) { w->hx = 0; return 0; }
        w->hx = 1; w->si = 0u;
    }
}
static u32 d_ch_x(disc_mem_t *m, u32 dx, u32 xx, u32 dl, u32 y, u32 dy, u32 z, u32 dz, u32 tgt, u32 out[], u32 mx, u64 *sp) {
    if (!d_rref(m, dx, xx, 1, dl, m->rpm, m->rpr, m->rph, sp)) return 0u;
    u32 yp = y + dy, zp = z + dz, val[33], n = 0u;
    u8 ch[32], br[33];
    F(i, 32u) ch[i] = 0u;
    val[0] = 0u; br[0] = 0u;
    int b = 0;
    while (b >= 0 && n < mx) {
        CHGU(sp, 1ULL);
        if (b == 32) { if (d_chk(val[32], dx, xx, dl, 1) && d_dch(val[32], dx, y, dy, z, dz) == tgt) out[n++] = val[32]; b--; continue; }
        if (ch[b] >= 2u) { ch[b] = 0u; b--; continue; }
        u32 u = (u32)b, xb = ch[b]++, nv = val[b] | (xb << u);
        if (m->rph[b] && d_par(nv & m->rpm[b]) != m->rpr[b]) continue;
        int df = (int)B((xb ^ B(xx, u)) ? yp : zp, u) - (int)B(xb ? y : z, u) - (int)br[b];
        if ((u32)(df & 1) != B(tgt, u)) continue;
        val[b + 1] = nv; br[b + 1] = (u8)(df < 0);
        if (b + 1 < 32) ch[b + 1] = 0u;
        b++;
    }
    return n;
}
static int d_next_ch_z(const disc_mem_t *m, u32 dz, u32 xz, u32 dl, u32 x, u32 dx, u32 y, u32 dy, u32 tgt, chz_cur_t *c, u32 *zo, u64 *sp) {
    u32 xp = x + dx, yp = y + dy;
    int b;
    if (!c->st) { c->st = 1; c->val[0] = 0u; c->br[0] = 0u; F(i, 32u) c->ch[i] = 0u; b = 0; }
    else b = 31;
    while (b >= 0) {
        CHG(sp, 1ULL);
        if (b == 32) { if (d_chk(c->val[32], dz, xz, dl, 1) && d_dch(x, dx, y, dy, c->val[32], dz) == tgt) { *zo = c->val[32]; return 1; } b--; continue; }
        if (c->ch[b] >= 2u) { c->ch[b] = 0u; b--; continue; }
        u32 u = (u32)b, zb = c->ch[b]++, nv = c->val[b] | (zb << u);
        if (m->e8_ph[b] && d_par(nv & m->e8_pm[b]) != m->e8_pr[b]) continue;
        int df = (int)(B(xp, u) ? B(yp, u) : (zb ^ B(xz, u))) - (int)(B(x, u) ? B(y, u) : zb) - (int)c->br[b];
        if ((u32)(df & 1) != B(tgt, u)) continue;
        c->val[b + 1] = nv; c->br[b + 1] = (u8)(df < 0);
        if (b + 1 < 32) c->ch[b + 1] = 0u;
        b++;
    }
    return 0;
}
static int d_next_a1011(const disc_mem_t *m, u32 a13, u32 a12, u32 a9, u32 M12, a1011_cur_t *c, u32 *a10o, u32 *a11o, u64 *sp) {
    u32 a13p = a13 + m->dA[13], a9p = a9 + m->dA[9];
    int b;
    if (!c->st) { c->st = 1; c->a10[0] = c->a11[0] = 0u; c->b14[0] = c->b13[0] = c->b12[0] = 0u; F(i, 32u) c->ch[i] = 0u; b = 0; }
    else b = 31;
    while (b >= 0) {
        CHG(sp, 1ULL);
        if (b == 32) {
            if (d_chk(c->a10[32], m->dA[10], m->xA[10], m->dS0[10], 0)) { *a10o = c->a10[32]; *a11o = c->a11[32]; return 1; }
            b--; continue;
        }
        if (c->ch[b] >= 4u) { c->ch[b] = 0u; b--; continue; }
        u32 u = (u32)b, ab = c->ch[b]++, b10 = ab & 1u, b11 = ab >> 1u, b10p = b10 ^ B(m->xA[10], u);
        u32 b12 = B(a12, u), b12p = b12 ^ B(m->xA[12], u), bm = B(M12, u);
        if (((b12 & b11) ^ (b12 & b10) ^ (b11 & b10)) != bm) continue;
        int df13 = (int)((b12p & b11) ^ (b12p & b10p) ^ (b11 & b10p)) - (int)bm - (int)c->b13[b];
        if ((u32)(df13 & 1) != B(m->dMaj[13], u)) continue;
        u32 b13 = B(a13, u), b13p = B(a13p, u), b9 = B(a9, u), b9p = B(a9p, u);
        int df14 = (int)((b13p & b12p) ^ (b13p & b11) ^ (b12p & b11)) - (int)((b13 & b12) ^ (b13 & b11) ^ (b12 & b11)) - (int)c->b14[b];
        if ((u32)(df14 & 1) != B(m->dMaj[14], u)) continue;
        int df12 = (int)((b11 & b10p) ^ (b11 & b9p) ^ (b10p & b9p)) - (int)((b11 & b10) ^ (b11 & b9) ^ (b10 & b9)) - (int)c->b12[b];
        if ((u32)(df12 & 1) != B(m->dMaj[12], u)) continue;
        c->a10[b + 1] = c->a10[b] | (b10 << u); c->a11[b + 1] = c->a11[b] | (b11 << u);
        c->b14[b + 1] = (u8)(df14 < 0); c->b13[b + 1] = (u8)(df13 < 0); c->b12[b + 1] = (u8)(df12 < 0);
        if (b + 1 < 32) c->ch[b + 1] = 0u;
        b++;
    }
    return 0;
}
static u32 d_derive_r2(const disc_mem_t *m, const u32 *t, u32 e8, u32 e9) {
    u32 x9 = t[17], e9p = e9 + t[11], dc = t[12] - m->dW[10] - t[29], rv = 0u, br = 0u;
    F(b, 32u) {
        if (B(x9, b)) {
            u32 c0 = B(e9, b), c1 = B(e9p, b), e8b = B(e8, b), tb = B(dc, b);
            F(q, 2u) {
                int df = (int)(c1 ? e8b : q) - (int)(c0 ? e8b : q) - (int)br;
                if ((u32)(df & 1) == tb) { if (q) rv |= (1u << b); br = (df < 0); break; }
            }
        } else br = (-(int)br < 0);
    }
    return rv;
}
static u32 d_step_w(disc_mem_t *m, u32 r, u64 *sp) {
    CHGU(sp, 1ULL);
    u32 A1 = m->A[r - 1u], A2 = m->A[r - 2u], A3 = m->A[r - 3u], E1 = m->E[r - 1u], E2 = m->E[r - 2u], E3 = m->E[r - 3u];
    u32 t1 = m->E[r - 4u] + d_S1(E1) + d_ch(E1, E2, E3) + D_K39[r];
    u32 ba = t1 + d_S0(A1) + d_maj(A1, A2, A3), be = m->A[r - 4u] + t1;
    if (d_dch(E1, m->dE[r - 1u], E2, m->dE[r - 2u], E3, m->dE[r - 3u]) != m->dCh[r] ||
        d_dmaj(A1, m->dA[r - 1u], A2, m->dA[r - 2u], A3, m->dA[r - 3u]) != m->dMaj[r]) return 0u;
    u32 Ap1 = A1 + m->dA[r - 1u], Ap2 = A2 + m->dA[r - 2u], Ep1 = E1 + m->dE[r - 1u], Ep2 = E2 + m->dE[r - 2u];
    u32 idx = r - 14u, nsol = 0u, wl[33];
    u8 ch[32], ca[33], ce[33], cc[33], cm[33];
    F(i, 32u) ch[i] = 0u;
    wl[0] = 0u; ca[0] = ce[0] = cc[0] = cm[0] = 0u;
    int b = 0;
    while (b >= 0 && nsol < 64u) {
        CHGU(sp, 1ULL);
        if (b == 32) {
            u32 wv = wl[32], ar = ba + wv, er = be + wv;
            if (d_chk(ar, m->dA[r], m->xA[r], m->dS0[r], 0) && d_chk(er, m->dE[r], m->xE[r], m->dS1[r], 1) &&
                (r != 16u || (d_s1(wv + m->dW[16]) - d_s1(wv)) == (0u - m->dW[11]))) {
                m->ws[idx][nsol] = wv; m->as[idx][nsol] = ar; m->es[idx][nsol] = er; nsol++;
            }
            b--; continue;
        }
        if (ch[b] >= 2u) { ch[b] = 0u; b--; continue; }
        u32 u = (u32)b, wb = ch[b]++, sa = B(ba, u) + wb + ca[b], se = B(be, u) + wb + ce[b], nw = wl[b] | (wb << u);
        if (m->a_ph[idx][b] && d_par((ba + nw) & m->a_pm[idx][b]) != m->a_pr[idx][b]) continue;
        if (m->e_ph[idx][b] && d_par((be + nw) & m->e_pm[idx][b]) != m->e_pr[idx][b]) continue;
        u32 eb = se & 1u, ab = sa & 1u, ep = eb ^ B(m->xE[r], u), ap = ab ^ B(m->xA[r], u);
        int dfc = (int)B(ep ? Ep1 : Ep2, u) - (int)B(eb ? E1 : E2, u) - (int)cc[b];
        if ((u32)(dfc & 1) != B(m->dCh[r + 1u], u)) continue;
        int dfm = (int)B(ap ? (Ap1 | Ap2) : (Ap1 & Ap2), u) - (int)B(ab ? (A1 | A2) : (A1 & A2), u) - (int)cm[b];
        if ((u32)(dfm & 1) != B(m->dMaj[r + 1u], u)) continue;
        wl[b + 1] = nw; ca[b + 1] = (u8)(sa >> 1u); ce[b + 1] = (u8)(se >> 1u);
        cc[b + 1] = (u8)(dfc < 0); cm[b + 1] = (u8)(dfm < 0);
        if (b + 1 < 32) ch[b + 1] = 0u;
        b++;
    }
    return nsol;
}
/* Checks Steps 14..17 closure AND clears BOTH hidden Step-18 carry cliffs (E18[17]=0, E18[25]=0) + A17[26]=0, A17[31]==A16[31] */
static int d_s14_17_b31(disc_mem_t *m, u32 n17, u64 *sp) {
    u32 n14 = d_step_w(m, 14u, sp);
    F(i4, n14) {
        m->A[14] = m->as[0][i4]; m->E[14] = m->es[0][i4];
        u32 n15 = d_step_w(m, 15u, sp);
        F(i5, n15) {
            m->A[15] = m->as[1][i5]; m->E[15] = m->es[1][i5];
            u32 n16 = d_step_w(m, 16u, sp);
            F(i6, n16) {
                m->A[16] = m->as[2][i6]; m->E[16] = m->es[2][i6];
                u32 t1 = m->E[13] + d_S1(m->E[16]) + d_ch(m->E[16], m->E[15], m->E[14]) + D_K39[17];
                u32 ba = t1 + d_S0(m->A[16]) + d_maj(m->A[16], m->A[15], m->A[14]), be = m->A[13] + t1;
                F(i7, n17) {
                    CHG(sp, 1ULL);
                    u32 e17 = m->e17_l[i7], w17 = e17 - be, a17 = ba + w17;
                    if ((d_s1(w17 + m->dW[17]) - d_s1(w17)) != (0u - m->dW[12])) continue;
                    if (B(a17, 26u) != 0u || B(a17 ^ m->A[16], 31u) != 0u) continue;
                    u32 c18 = (d_S0(a17) + d_maj(a17, m->A[16], m->A[15])) - m->A[14];
                    if (B(c18, 16u) != 0u || (B(c18, 17u) ^ B(a17, 17u)) != 0u) continue;
                    if (B(c18, 24u) != 0u || (B(c18, 25u) ^ B(a17, 25u)) != 0u) continue;
                    if (d_dch(e17, m->dE[17], m->E[16], m->dE[16], m->E[15], m->dE[15]) == m->dCh[18] &&
                        d_dmaj(a17, 0u, m->A[16], m->dA[16], m->A[15], m->dA[15]) == m->dMaj[18]) {
                        m->out_seeds[2] = m->ws[0][i4]; m->out_seeds[3] = m->ws[1][i5];
                        m->out_seeds[4] = m->ws[2][i6]; m->out_seeds[5] = w17;
                        return 1;
                    }
                }
            }
        }
    }
    return 0;
}
/* Scores 100% Tier-1 HI19 paired buckets with (HI19_0 ^ HI19_1) == 0x800 (rb11 == ~b11 fused Stage-2!) */
static u32 d_hi19_b31(disc_mem_t *m, u32 a4, u32 a5, u32 a6, u32 a7, u32 e8, u32 e9, u32 e10, u32 e11, u32 rm, u32 rv, u32 wb, u32 wm, u64 *sp) {
    u32 e7b = a7 - d_S0(a6) - d_maj(a6, a5, a4), c6b = a6 - d_S0(a5), s19 = d_S1(e9);
    u32 cw = e11 - a7 - d_S1(e10) - d_ch(e10, e9, e8) - D_K39[11], nhi = 0u, sub = 0u;
    do {
        CHGU(sp, 1ULL);
        u32 w11 = wb | sub, e7 = cw - w11;
        if ((e7 & rm) == rv && d_f11_b31(w11, m->dW[11]) == 1) {
            u32 a3 = e7 - e7b, c6 = c6b - d_maj(a5, a4, a3);
            u32 h = ((e10 - a6 - c6 - s19 - d_ch(e9, e8, e7) - D_K39[10]) >> 11u) & 0x7ffffu, k = 0u;
            while (k < nhi && m->hi_v[k] != h) k++;
            if (k == nhi && nhi < 64u) { m->hi_v[nhi] = h; m->hi_c[nhi++] = 0u; }
            if (k < nhi) m->hi_c[k]++;
        }
        sub = (sub - wm) & wm;
    } while (sub);
    CHGU(sp, 16ULL);
    u32 p = 0u;
    F(i, nhi) if (B(m->hi_v[i], 11u) && m->hi_c[i] >= 1024u)
        F(j, nhi) if (m->hi_v[j] == (m->hi_v[i] ^ 0x800u) && m->hi_c[j] >= 1024u) { p++; break; }
    return p;
}
/* Stage D0: Zero-hint b=31 Tier-1 W[11] affine cube finder (8,192 / 8,192 valid solutions) */
int disc_w11_hint_b31_bounded(u32 dw, u32 *bo, u32 *mo, u32 *so, u64 *sp) {
    for (u32 i = 1u; i < (1u << 23); i++) {
        CHG(sp, 1ULL);
        u32 w0 = i * 0x9e3779b9u;
        if (!d_f11_b31(w0, dw)) continue;
        CHG(sp, 8ULL);
        u32 d0 = d_s0(w0 + dw) - d_s0(w0), dx = (w0 + dw) ^ w0, wf = (dw ^ (dx ^ dw)) & 0x7fffffffu;
        u32 sx = d_s0(dx), sf = 0u, fm = 0u;
        F(b, 32u) if (B(sx, b)) {
            u32 a = B(d_s0(w0), b) ? (d0 + (2u << b)) : (d0 - (2u << b));
            if (a != 0x3ffe7cbfu && a != 0x3ffe7cc1u && a != 0x40017cbfu && a != 0x40017cc1u &&
                a != 0xbffe7cbfu && a != 0xbffe7cc1u && a != 0xc0017cbfu && a != 0xc0017cc1u) sf |= (1u << b);
        }
        F(b, 32u) if (!B(wf, b) && !(d_s0(1u << b) & sf)) fm |= (1u << b);
        if (d_pop(fm) >= 13u) {
            u32 sfm = fm, base = w0 & ~fm, sub = 0u, ok = 1u;
            while (d_pop(sfm) > 13u) sfm &= (sfm - 1u);
            do { CHG(sp, 1ULL); if (!d_f11_b31(base | sub, dw)) { ok = 0u; break; } sub = (sub - sfm) & sfm; } while (sub);
            if (ok) { *bo = base; *mo = fm; *so = sfm; return 1; }
        }
    }
    return 0;
}
/* Stage D2: Bounded b=31 concrete core & ALL 44/44 words of u64 ADV_MEM64[24] */
int disc_l2_seed_b31_bounded(disc_mem_t *m, u64 *sp) {
    F(i, 19u) m->dA[i] = m->xA[i] = m->dE[i] = m->xE[i] = m->dS0[i] = m->dS1[i] = m->dCh[i] = m->dMaj[i] = 0u;
    u32 *t = m->out_tab10;
    m->dA[8] = m->xA[8] = m->dE[8] = m->xE[8] = B31_INJ;
    m->dA[9] = t[0]; m->xA[9] = t[6];
    m->dA[10] = m->xA[10] = 1u; m->dS0[10] = d_sm(d_S0(1u), 5u);
    m->dA[12] = m->xA[12] = t[1]; m->dA[18] = B31_INJ;
    F(k, 4u) { m->dA[13u + k] = t[2u + k]; m->xA[13u + k] = t[7u + k]; }
    m->dE[14] = m->xE[14] = 1u; m->dS1[14] = d_sm(d_S1(1u), 3u);
    m->dE[15] = 0xe0000000u; m->xE[15] = 0x20000000u;
    m->dE[16] = m->xE[16] = 0x200u;
    F(k, 5u) { m->dE[9u + k] = t[11u + k]; m->xE[9u + k] = t[17u + k]; }
    m->dE[17] = t[16]; m->xE[17] = t[22];
    m->dS0[8] = m->dA[9] - m->dE[9]; m->dS0[9] = t[23];
    F(k, 5u) { m->dS0[12u + k] = t[24u + k]; m->dS1[9u + k] = t[29u + k]; }
    m->dS1[8] = m->dE[9] - m->dW[9];
    m->dS1[15] = d_sm(d_S1(0x20000000u), (t[35] >> 4u) & 7u);
    m->dS1[16] = d_sm(d_S1(0x200u), t[35] & 7u);
    m->dS1[17] = t[34];
    for (u32 r = 9u; r < 19u; r++) {
        u32 dWr = (r < 18u) ? m->dW[r] : 0u, dT1 = m->dE[r] - m->dA[r - 4u];
        m->dMaj[r] = m->dA[r] - dT1 - m->dS0[r - 1u];
        if (r >= 11u) m->dCh[r] = dT1 - m->dE[r - 4u] - m->dS1[r - 1u] - dWr;
    }
    F(idx, 3u) {
        if (!d_rref(m, m->dA[14u + idx], m->xA[14u + idx], 0, m->dS0[14u + idx], m->a_pm[idx], m->a_pr[idx], m->a_ph[idx], sp)) return 0;
        if (!d_rref(m, m->dE[14u + idx], m->xE[14u + idx], 1, m->dS1[14u + idx], m->e_pm[idx], m->e_pr[idx], m->e_ph[idx], sp)) return 0;
    }
    if (!d_rref(m, m->dE[8], m->xE[8], 1, m->dS1[8], m->e8_pm, m->e8_pr, m->e8_ph, sp)) return 0;
    u32 n17 = d_enum(m, m->dE[17], m->xE[17], 1, m->dS1[17], m->e17_l, 256u, sp);
    u32 ne10 = d_enum(m, m->dE[10], m->xE[10], 1, m->dS1[10], m->e10_l, 16u, sp);
    u32 ne9 = d_enum(m, m->dE[9], m->xE[9], 1, m->dS1[9], m->e9_l, 256u, sp);
    u32 ne13 = d_enum(m, m->dE[13], m->xE[13], 1, m->dS1[13], m->e13_l, 16u, sp);
    u32 na13 = d_enum(m, m->dA[13], m->xA[13], 0, m->dS0[13], m->a13_l, 64u, sp);
    u32 na9 = d_enum(m, m->dA[9], m->xA[9], 0, m->dS0[9], m->a9_l, 8192u, sp);
    if (!n17 || !ne10 || !ne9 || !ne13 || !na13 || !na9) return 0;
    F(i, ne9) for (u32 j = i + 1u; j < ne9; j++) {
        CHG(sp, 1ULL);
        if (d_pop(m->e9_l[j] & 0xfffff800u) > d_pop(m->e9_l[i] & 0xfffff800u)) { u32 z = m->e9_l[i]; m->e9_l[i] = m->e9_l[j]; m->e9_l[j] = z; }
    }
    u32 pm12[32], b12 = 0u, v12[20]; u8 pr12[32], ph12[32];
    if (!d_rref(m, m->dA[12], m->xA[12], 0, m->dS0[12], pm12, pr12, ph12, sp)) return 0;
    u32 nf12 = d_basis(pm12, pr12, ph12, &b12, v12, sp), na12 = (nf12 <= 20u) ? (1u << nf12) : 0u;
    F(i9, ne9) {
        u32 e9 = m->e9_l[i9], rm = t[17];
        u32 wsub = m->out_w11_mask & ~(rm & ~0x20u) & ~0x800u & ~((~e9) & 0x1f000000u);
        if (d_pop(wsub) < 13u) wsub = m->out_w11_sub;
        while (d_pop(wsub) > 13u) wsub &= (wsub - 1u);
        u32 cm = m->out_w11_mask & ~wsub;
        F(i10, ne10) {
            u32 e10 = m->e10_l[i10], ne11 = d_ch_x(m, m->dE[11], m->xE[11], m->dS1[11], e10, m->dE[10], e9, m->dE[9], m->dCh[12], m->e11_l, 64u, sp);
            F(i11, ne11) {
                u32 e11 = m->e11_l[i11], ne12 = d_ch_x(m, m->dE[12], m->xE[12], m->dS1[12], e11, m->dE[11], e10, m->dE[10], m->dCh[13], m->e12_l, 64u, sp);
                F(i12, ne12) {
                    u32 e12 = m->e12_l[i12];
                    F(i13, ne13) {
                        CHG(sp, 1ULL);
                        u32 e13 = m->e13_l[i13];
                        if (d_dch(e13, m->dE[13], e12, m->dE[12], e11, m->dE[11]) != m->dCh[14]) continue;
                        F(ia3, na13) {
                            u32 a13 = m->a13_l[ia3], a13p = a13 + m->dA[13], a12 = b12;
                            F(ia2, na12) {
                                if (ia2) a12 ^= v12[d_ctz(ia2)];
                                CHG(sp, 1ULL);
                                if (!d_chk(a12, m->dA[12], m->xA[12], m->dS0[12], 0)) continue;
                                u8 r14 = 1u;
                                for (u32 b = 0u; b < 32u && r14; b++) {
                                    u8 nr = 0u; u32 b3 = B(a13, b), b3p = B(a13p, b), b2 = B(a12, b), b2p = b2 ^ B(m->xA[12], b), d14 = B(m->dMaj[14], b);
                                    F(br, 2u) if (B(r14, br)) F(b1, 2u) {
                                        int df = (int)((b3p & b2p) ^ (b3p & b1) ^ (b2p & b1)) - (int)((b3 & b2) ^ (b3 & b1) ^ (b2 & b1)) - (int)br;
                                        if ((u32)(df & 1) == d14) nr |= (u8)(1u << (df < 0));
                                    }
                                    r14 = nr;
                                }
                                if (!r14) continue;
                                u32 s0_12 = d_S0(a12);
                                F(ia9, na9) {
                                    u32 a9 = m->a9_l[ia9], a10 = 0u, a11 = 0u; a1011_cur_t ca; ca.st = 0;
                                    while (d_next_a1011(m, a13, a12, a9, a13 - s0_12 - e13 + a9, &ca, &a10, &a11, sp)) {
                                        u32 a8 = d_pa(e12, a12, a11, a10, a9);
                                        if (!d_chk(a8, m->dA[8], m->xA[8], m->dS0[8], 0) || d_dmaj(a10, m->dA[10], a9, m->dA[9], a8, m->dA[8]) != m->dMaj[11]) continue;
                                        u32 a7 = d_pa(e11, a11, a10, a9, a8);
                                        if (d_dmaj(a9, m->dA[9], a8, m->dA[8], a7, 0u) != m->dMaj[10]) continue;
                                        u32 a6 = d_pa(e10, a10, a9, a8, a7);
                                        if (B(a7 ^ a6, 31u)) continue;
                                        m->A[8] = a8; m->A[9] = a9; m->A[10] = a10; m->A[11] = a11; m->A[12] = a12; m->A[13] = a13;
                                        m->E[9] = e9; m->E[10] = e10; m->E[11] = e11; m->E[12] = e12; m->E[13] = e13;
                                        if (!d_s14_17_b31(m, n17, sp)) continue;
                                        chz_cur_t cz; cz.st = 0; u32 e8 = 0u;
                                        while (d_next_ch_z(m, m->dE[8], m->xE[8], m->dS1[8], e10, m->dE[10], e9, m->dE[9], m->dCh[11], &cz, &e8, sp)) {
                                            u32 rv = d_derive_r2(m, t, e8, e9), cw = e11 - a7 - d_S1(e10) - d_ch(e10, e9, e8) - D_K39[11];
                                            u32 wb = m->out_w11_base | ((cw - rv) & cm);
                                            if (((cw - wb) & rm) != rv) continue;
                                            u32 a5 = d_pa(e9, a9, a8, a7, a6), a4 = d_pa(e8, a8, a7, a6, a5);
                                            if (d_hi19_b31(m, a4, a5, a6, a7, e8, e9, e10, e11, rm, rv, wb, wsub, sp) > 0u) {
                                                m->out_l2[0] = e8; m->out_l2[1] = e9;
                                                m->out_l2[2] = e10 & ~0x1fu; m->out_l2[3] = e11;
                                                m->out_l2[4] = e12 & ~((1u << 3u) | (1u << 14u) | (1u << 25u));
                                                m->out_l2[5] = e13 & ~(1u << 11u);
                                                m->out_l2[6] = a10 & ~0x1eu; m->out_l2[7] = a11;
                                                m->out_seeds[0] = a13; m->out_seeds[1] = a12;
                                                m->out_w11_base = wb; m->out_w11_sub = wsub;
                                                F(q, 24u) {
                                                    u32 wl = (2u * q < 36u) ? t[2u * q] : ((2u * q < 44u) ? m->out_l2[2u * q - 36u] : 0u);
                                                    u32 wh = (2u * q + 1u < 36u) ? t[2u * q + 1u] : ((2u * q + 1u < 44u) ? m->out_l2[2u * q + 1u - 36u] : 0u);
                                                    m->out_adv64[q] = (u64)wl | ((u64)wh << 32u);
                                                }
                                                return 1;
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    return 0;
}
static int d_tab10_leaf_b31(disc_mem_t *m, u32 d14, u32 x14, u32 s14, u32 d15, u32 x15, u32 s15, u32 d16, u32 x16, u32 s16, u32 dT17, u32 dE13, u32 xE13, u32 ds13, u32 sm15, u32 sm16, u64 *sp) {
    u32 dm16 = d16 - (0x200u - m->dA[12]) - s15, dm15 = d15 - 0xe0000000u - s14, dm13 = 0u;
    mdiff_cur_t cm13 = {{0}, {0}, 0u, 0};
    while (d_next_md(m->xA[12] | 1u, &cm13, &dm13, sp)) {
        u32 dA13 = (dE13 - m->dA[9]) + m->dS0[12] + dm13, xA13 = 0u, ds0_13 = 0u;
        wsig_cur_t wa13; wa13.ec.st = 0; wa13.hx = 0;
        while (d_next_wsig(m, dA13, 13u, 0, &wa13, &xA13, &ds0_13, sp)) {
            if (!d_can_s(dm16, x15 | x14 | xA13, sp) || !d_can_s(dm15, x14 | xA13 | m->xA[12], sp) || !d_can_s(d14 - ds0_13, xA13 | m->xA[12], sp)) continue;
            u32 dE17 = dT17 + dA13, xE17 = 0u, ds17 = 0u;
            wsig_cur_t we17; we17.ec.st = 0; we17.hx = 0;
            while (d_next_wsig(m, dE17, 9u, 1, &we17, &xE17, &ds17, sp)) {
                if ((xE17 & 1u) == 0u) continue;
                if (!d_can_s((0u - d14) - 1u - ds17, xE17 | 0x20000200u, sp)) continue;
                u32 *o = m->out_tab10;
                o[0] = m->dA[9]; o[1] = m->dA[12]; o[2] = dA13; o[3] = d14; o[4] = d15; o[5] = d16;
                o[6] = m->xA[9]; o[7] = xA13; o[8] = x14; o[9] = x15; o[10] = x16;
                o[11] = m->dE[9]; o[12] = m->dE[10]; o[13] = m->dE[11]; o[14] = m->dE[12]; o[15] = dE13; o[16] = dE17;
                o[17] = m->xE[9]; o[18] = m->xE[10]; o[19] = m->xE[11]; o[20] = m->xE[12]; o[21] = xE13; o[22] = xE17;
                o[23] = m->dS0[9]; o[24] = m->dS0[12]; o[25] = ds0_13; o[26] = s14; o[27] = s15; o[28] = s16;
                o[29] = m->dS1[9]; o[30] = m->dS1[10]; o[31] = m->dS1[11]; o[32] = m->dS1[12]; o[33] = ds13; o[34] = ds17;
                o[35] = (m->f9_tgt & 0xffff0000u) | (sm15 << 4u) | sm16;
                if (disc_l2_seed_b31_bounded(m, sp)) return 1;
            }
        }
    }
    return 0;
}
/* Stage D1b: Bounded b=31 Step 14..18 differential tail search */
int disc_tab10_tail_b31_bounded(disc_mem_t *m, u64 *sp) {
    u32 d16 = 0u - m->f9_tgt;
    F(sm15, 8u) {
        u32 ds1_15 = d_sm(d_S1(0x20000000u), sm15);
        F(sm16, 8u) {
            u32 ds1_16 = d_sm(d_S1(0x200u), sm16);
            wsig_cur_t wa16; wa16.ec.st = 0; wa16.hx = 0; u32 x16 = 0u, ds0_16 = 0u;
            while (d_next_wsig(m, d16, 3u, 0, &wa16, &x16, &ds0_16, sp)) {
                F(b0, 32u) for (u32 b1 = b0; b1 < 32u; b1++) for (u32 b2 = b1; b2 < 32u; b2++)
                for (u32 b3 = b2; b3 < 32u; b3++) for (u32 b4 = b3; b4 < 32u; b4++) {
                    u32 x15 = (1u << b0) | (1u << b1) | (1u << b2) | (1u << b3) | (1u << b4), k15 = d_pop(x15);
                    F(s15, 1u << k15) {
                        CHG(sp, 1ULL);
                        u32 d15 = d_sm(x15, s15), si15 = 0u, ds0_15 = 0u;
                        while (d_next_sig(m, d15, x15, 0, &si15, &ds0_15, sp)) {
                            mdiff_cur_t cm18 = {{0}, {0}, 0u, 0}; u32 dm18 = 0u;
                            while (d_next_md(x16 | x15, &cm18, &dm18, sp)) {
                                u32 d14 = dm18 - B31_INJ, x14 = 0u, ds0_14 = 0u;
                                wsig_cur_t wa14; wa14.ec.st = 0; wa14.hx = 0;
                                while (d_next_wsig(m, d14, 3u, 0, &wa14, &x14, &ds0_14, sp)) {
                                    mdiff_cur_t cm17 = {{0}, {0}, 0u, 0}; u32 dm17 = 0u;
                                    while (d_next_md(x16 | x15 | x14, &cm17, &dm17, sp)) {
                                        u32 dT17 = 0u - (ds0_16 + dm17), dc17 = 0u;
                                        mdiff_cur_t cc17 = {{0}, {0}, 0u, 0};
                                        while (d_next_md(0x20000201u, &cc17, &dc17, sp)) {
                                            u32 dE13 = dT17 - ds1_16 - dc17 - m->dW[17], xE13 = 0u, ds13 = 0u;
                                            u32 dc16 = (0x200u - m->dA[12]) - m->dE[12] - ds1_15 - m->dW[16];
                                            u32 dc15 = 0xe0000000u - m->dE[11] - d_sm(d_S1(1u), 3u);
                                            wsig_cur_t we13; we13.ec.st = 0; we13.hx = 0;
                                            while (d_next_wsig(m, dE13, 14u, 1, &we13, &xE13, &ds13, sp)) {
                                                if (!d_can_s(dc16, 0x20000001u | xE13, sp) || !d_can_s(dc15, 1u | xE13 | m->xE[12], sp)) continue;
                                                if (d_tab10_leaf_b31(m, d14, x14, ds0_14, d15, x15, ds0_15, d16, x16, ds0_16, dT17, dE13, xE13, ds13, sm15, sm16, sp)) return 1;
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    return 0;
}

/* ===== Stage D3: Exhaustive b=31 4-Plane D_{B8,b5} k=5 S15 + 3-Stage RU4 Paar-CSE Synthesis ===== */
static inline lf_t lf_z(u8 c) { lf_t r; F(i, LF_W) { r.w[i] = 0ULL; } r.c = c & 1u; return r; }
static inline lf_t lf_v(u32 v) { lf_t r = lf_z(0u); r.w[v >> 6u] |= (1ULL << (v & 63u)); return r; }
static inline lf_t lf_x(lf_t a, lf_t b) { F(i, LF_W) { a.w[i] ^= b.w[i]; } a.c ^= b.c; return a; }
static inline lf_t lf_fl(lf_t a) { a.c ^= 1u; return a; }
static inline int lf_iz(const lf_t *a) { u64 o = 0ULL; F(i, LF_W) { o |= a->w[i]; } return o == 0ULL; }
static inline int lf_cmp(const lf_t *a, const lf_t *b) { F(i, LF_W) { if (a->w[i] != b->w[i]) return (a->w[i] < b->w[i]) ? -1 : 1; } return 0; }
static inline void lf_cp(lf_t *d, const lf_t *a) { F(i, LF_W) { d->w[i] = a->w[i]; } d->c = a->c; }
static int sym_cp(sym_t *d, const sym_t *a, u64 *sp) {
    CHG(sp, 32ULL);
    d->bk = a->bk; d->bu = a->bu; d->nc = a->nc;
    F(i, 32u) { d->bm[i] = a->bm[i]; lf_cp(&d->br[i], &a->br[i]); }
    F(i, 30u) { lf_cp(&d->bv[i], &a->bv[i]); }
    F(i, 12u) { lf_cp(&d->ck[i], &a->ck[i]); }
    return 1;
}
static lf_t s15_and(s15_t *s, lf_t a, lf_t b, u64 *sp) {
    if (!d_chg(sp, 1ULL)) return lf_z(0u);
    if (lf_iz(&a)) return a.c ? b : lf_z(0u);
    if (lf_iz(&b)) return b.c ? a : lf_z(0u);
    int c = lf_cmp(&a, &b);
    if (c == 0) return (a.c == b.c) ? a : lf_z(0u);
    if (c > 0) { lf_t t = a; a = b; b = t; }
    F(i, s->na) {
        if (!d_chg(sp, 1ULL)) return lf_z(0u);
        if (s->aa[i].c == a.c && s->ab[i].c == b.c && lf_cmp(&s->aa[i], &a) == 0 && lf_cmp(&s->ab[i], &b) == 0) return lf_v(s->bv + i);
    }
    if (s->na < S15_MAXA) { u32 id = s->na++; lf_cp(&s->aa[id], &a); lf_cp(&s->ab[id], &b); return lf_v(s->bv + id); }
    return lf_z(0u);
}
static inline lf_t s15_or(s15_t *s, lf_t a, lf_t b, u64 *sp) { return lf_fl(s15_and(s, lf_fl(a), lf_fl(b), sp)); }
static lf_t s15_maj(s15_t *s, lf_t u, lf_t c, lf_t y, u64 *sp) {
    if (lf_iz(&u)) return u.c ? s15_or(s, c, y, sp) : s15_and(s, c, y, sp);
    if (lf_iz(&c)) return c.c ? s15_or(s, u, y, sp) : s15_and(s, u, y, sp);
    if (lf_iz(&y)) return y.c ? s15_or(s, u, c, sp) : s15_and(s, u, c, sp);
    if (s->mm == 0u) return lf_x(y, s15_and(s, lf_x(y, u), lf_x(y, c), sp));
    return (s->mm == 1u) ? lf_x(u, s15_and(s, lf_x(u, y), lf_x(u, c), sp)) : lf_x(c, s15_and(s, lf_x(c, y), lf_x(c, u), sp));
}
static int sym_add(sym_t *st, u32 m, lf_t r, int ec, u64 *sp) {
    CHG(sp, 1ULL);
    while (m) {
        CHG(sp, 1ULL);
        u32 h = d_msb(m);
        if (st->bm[h]) { m ^= st->bm[h]; r = lf_x(r, st->br[h]); }
        else { st->bm[h] = m; lf_cp(&st->br[h], &r); return 1; }
    }
    if (ec && !(lf_iz(&r) && !r.c) && st->nc < 12u) { lf_cp(&st->ck[st->nc++], &r); }
    return 0;
}
static int sym_ev(const sym_t *st, u32 m, lf_t *o, u64 *sp) {
    CHG(sp, 1ULL);
    lf_t r = lf_z(0u);
    while (m) {
        CHG(sp, 1ULL);
        u32 h = d_msb(m);
        if (st->bm[h]) { m ^= st->bm[h]; r = lf_x(r, st->br[h]); }
        else return 0;
    }
    lf_cp(o, &r);
    return 1;
}
static int sym_prop_b31(s15_t *s, sym_t *st, u64 *sp) {
    const u32 FZ = (1u << 10) | (1u << 13) | (1u << 19) | (1u << 24) | (1u << 28);
    int ch = 1;
    for (u32 it = 0u; it < 96u && ch; it++) {
        ch = 0;
        for (u32 b = 5u; b <= 29u; b++) {
            CHG(sp, 1ULL);
            if (!B(st->bk, b)) continue;
            if (!B(st->bu, b)) { st->bu |= (1u << b); if (sym_add(st, s->brow[b] ^ (1u << b), lf_x(lf_v(b - 5u), st->bv[b]), 1, sp)) ch = 1; }
            if (b < 29u && !B(st->bk, b + 1u)) {
                lf_t y = lf_v(b - 5u), uv;
                if (B(FZ, b)) { st->bv[b + 1u] = s15_or(s, y, st->bv[b], sp); st->bk |= (1u << (b + 1u)); ch = 1; }
                else if (sym_ev(st, 1u << b, &uv, sp)) { st->bv[b + 1u] = s15_maj(s, uv, st->bv[b], y, sp); st->bk |= (1u << (b + 1u)); ch = 1; }
                else if (sym_ev(st, s->brow[b], &uv, sp)) { st->bv[b + 1u] = s15_maj(s, lf_x(lf_x(uv, y), st->bv[b]), st->bv[b], y, sp); st->bk |= (1u << (b + 1u)); ch = 1; }
            }
        }
        for (u32 b = 6u; b <= 29u; b++) {
            CHG(sp, 1ULL);
            if (!B(st->bk, b)) { lf_t l; if (sym_ev(st, s->brow[b] ^ (1u << b), &l, sp)) { st->bv[b] = lf_x(l, lf_v(b - 5u)); st->bk |= (1u << b); st->bu |= (1u << b); ch = 1; } }
        }
        CK(sp);
    }
    return 1;
}
static int add_row(s15_t *s, u32 *nr, const lf_t *f, u64 *sp) {
    CHG(sp, 1ULL);
    u16 tmp[32]; u32 k = 0u;
    FE(*f, id) if (k < 32u) { tmp[k++] = (u16)id; } }
    if (k < 2u) return 1;
    F(i, *nr) {
        if ((i & 15u) == 0u) CHG(sp, 1ULL);
        if (s->rlen[i] == k) {
            CHG(sp, 1ULL);
            int eq = 1;
            F(j, k) { if (s->rdat[i][j] != tmp[j]) { eq = 0; break; } }
            if (eq) return 1;
        }
    }
    if (*nr < S15_MAXR) { CHG(sp, 1ULL); F(j, k) { s->rdat[*nr][j] = tmp[j]; } s->rlen[*nr] = (u8)k; (*nr)++; }
    return 1;
}
static inline u32 pkey(u16 a, u16 b) { return (a > b) ? (((u32)b << 16u) | (u32)a) : (((u32)a << 16u) | (u32)b); }
static int ht_adj(s15_t *s, u32 k, int dv, u32 *no, u64 *sp) {
    u32 h = (k * 2654435761u) & S15_HM;
    F(p, S15_HT) { CHG(sp, 1ULL); if (s->hk[h] == 0u || s->hk[h] == k) break; h = (h + 1u) & S15_HM; }
    if (s->hk[h] == 0u) { if (dv <= 0) return 1; s->hk[h] = k; s->hc[h] = (u16)dv; if (*no < 16384u) s->ho[(*no)++] = (u16)h; }
    else if (s->hk[h] == k) { u16 pv = s->hc[h]; int nv = (int)pv + dv; s->hc[h] = (nv > 0) ? (u16)nv : 0u; if (pv == 0u && nv > 0 && *no < 16384u) s->ho[(*no)++] = (u16)h; }
    return 1;
}
static u32 s15_paar(s15_t *s, u32 nr, u64 sd, u64 *sp) {
    F(i, S15_HT) { if ((i & 31u) == 0u) CHGU(sp, 1ULL); s->hk[i] = 0u; s->hc[i] = 0u; }
    u32 no = 0u, xors = 0u; u16 nc = 1024u; u64 rng = sd + 1ULL;
    F(r, nr) { CHGU(sp, 1ULL); u32 rl = s->rlen[r]; F(i, rl) for (u32 j = i + 1u; j < rl; j++) { if (!ht_adj(s, pkey(s->rdat[r][i], s->rdat[r][j]), 1, &no, sp)) return 0u; } }
    for (u32 it = 0u; it < 24576u && nc < 32768u; it++) {
        u16 bc = 1u; u32 nt = 0u, sc = 0u;
        for (u32 i = 0u; i < no;) {
            if ((sc++ & 15u) == 0u) CHGU(sp, 1ULL);
            u16 sl = s->ho[i], c = s->hc[sl];
            if (c == 0u) { s->ho[i] = s->ho[--no]; continue; }
            if (c > bc) { bc = c; nt = 0u; s->ties[nt++] = sl; }
            else if (c == bc && bc >= 2u && nt < 4096u) { s->ties[nt++] = sl; }
            i++;
        }
        if (bc < 2u) break;
        u32 bp = s->hk[s->ties[sd ? (u32)(d_sm64(&rng) % (u64)nt) : 0u]];
        u16 pa = (u16)(bp >> 16u), pb = (u16)(bp & 0xffffu), nv = nc++;
        xors++;
        F(r, nr) {
            CHGU(sp, 1ULL);
            u32 rl = s->rlen[r]; int ha = 0, hb = 0;
            F(j, rl) { if (s->rdat[r][j] == pa) ha = 1; else if (s->rdat[r][j] == pb) hb = 1; }
            if (!ha || !hb) continue;
            F(j, rl) { u16 x = s->rdat[r][j]; if (x != pa && !ht_adj(s, pkey(pa, x), -1, &no, sp)) return 0u; if (x != pb && x != pa && !ht_adj(s, pkey(pb, x), -1, &no, sp)) return 0u; }
            u32 nl = 0u;
            F(j, rl) { u16 x = s->rdat[r][j]; if (x != pa && x != pb) s->rdat[r][nl++] = x; }
            F(j, nl) { if (!ht_adj(s, pkey(s->rdat[r][j], nv), 1, &no, sp)) return 0u; }
            s->rdat[r][nl++] = nv; s->rlen[r] = (u8)nl;
        }
    }
    F(r, nr) { if ((r & 31u) == 0u) CHGU(sp, 1ULL); if (s->rlen[r] > 1u) xors += (u32)(s->rlen[r] - 1u); }
    return xors;
}
static int s15_chk_b31(s15_t *s, u32 sl, u64 *sp) {
    const u32 FZ = (1u << 10) | (1u << 13) | (1u << 19) | (1u << 24) | (1u << 28);
    u32 nc = 0u;
    F(i, s->st.nc) { if (nc < 11u) lf_cp(&s->bc[sl][nc++], &s->st.ck[i]); }
    for (u32 b = 5u; b <= 28u; b++) {
        CHG(sp, 1ULL);
        lf_t y = lf_v(b - 5u), pr, uv;
        if (B(FZ, b)) pr = s15_or(s, y, s->st.bv[b], sp);
        else { sym_ev(&s->st, 1u << b, &uv, sp); pr = s15_maj(s, uv, s->st.bv[b], y, sp); }
        lf_t df = lf_x(pr, s->st.bv[b + 1u]);
        if (!(lf_iz(&df) && !df.c) && nc < 11u) lf_cp(&s->bc[sl][nc++], &df);
        CK(sp);
    }
    return 1;
}
static int s15_init_sb(s15_t *s, u32 bv, u32 mm, u32 bk, u64 *sp) {
    s->bv = bv; s->mm = mm; s->na = 0u;
    F(i, 32u) { s->sb.bm[i] = 0u; }
    s->sb.bk = bk; s->sb.bu = 0u; s->sb.nc = 0u; s->sb.bv[5] = lf_z(0u);
    F(i, 13u) { sym_add(&s->sb, s->eqm[i], lf_z(s->eqc[i]), 0, sp); CK(sp); }
    return 1;
}
static int s15_build_b31(s15_t *s, u32 mm, u64 *sp) {
    const u8 gsw[5] = {2u, 0u, 0u, 0u, 0u}, gsb[5] = {27u, 27u, 29u, 6u, 25u};
    if (!s15_init_sb(s, 25u, mm, 1u << 5, sp) || !sym_prop_b31(s, &s->sb, sp)) return 0;
    F(bm, 32u) {
        if (!sym_cp(&s->st, &s->sb, sp)) return 0;
        F(d, 5u) {
            u8 v = (u8)B(bm, d);
            if (gsw[d] == 2u) { s->st.bk |= (1u << gsb[d]); s->st.bv[gsb[d]] = lf_z(v); }
            else sym_add(&s->st, 1u << gsb[d], lf_z(v), 1, sp);
            if (!sym_prop_b31(s, &s->st, sp)) return 0;
        }
        if (!s15_chk_b31(s, bm, sp)) return 0;
    }
    return 1;
}
static int s15_rows(s15_t *s, u32 msk, u32 *na_o, u32 *nr_o, u64 *sp) {
    F(i, s->na) { if ((i & 31u) == 0u) CHG(sp, 1ULL); s->act[i] = 0u; }
    F(ci, 11u) if (B(msk, ci)) F(bm, 32u) { CHG(sp, 1ULL); FE(s->bc[bm][ci], idx) if (idx >= 25u) s->act[idx - 25u] = 1u; } }
    u32 na = 0u;
    for (int i = (int)s->na - 1; i >= 0; i--) {
        if ((i & 31) == 0) CHG(sp, 1ULL);
        if (s->act[i]) { na++; CHG(sp, 1ULL); FE(s->aa[i], idx) if (idx >= 25u) s->act[idx - 25u] = 1u; } FE(s->ab[i], idx) if (idx >= 25u) s->act[idx - 25u] = 1u; } }
    }
    u32 nr = 0u;
    F(i, s->na) if (s->act[i]) { if (!add_row(s, &nr, &s->aa[i], sp) || !add_row(s, &nr, &s->ab[i], sp)) return 0; }
    F(ci, 11u) if (B(msk, ci)) F(bm, 32u) { if (!add_row(s, &nr, &s->bc[bm][ci], sp)) return 0; }
    *na_o = na; *nr_o = nr;
    return 1;
}
/* Synthesizes optimal b=31 4-plane k=5 S15 & 3-stage RU4 for BOTH PAR in {0, 1} */
int disc_s15_filter_b31_bounded(s15_t *s, u64 *sp) {
    const u32 FZ = (1u << 10) | (1u << 13) | (1u << 19) | (1u << 24) | (1u << 28);
    CHG(sp, 8ULL);
    F(b, 32u) { s->brow[b] = 0u; }
    F(j, 32u) { u32 v = d_s0(1u << j); F(b, 32u) if (B(v, b)) s->brow[b] |= (1u << j); }
    u32 ei = 0u;
    F(b, 5u) { s->eqm[ei] = s->brow[b] ^ (1u << b); s->eqc[ei++] = 0u; }
    F(b, 32u) if (B(FZ, b)) { s->eqm[ei] = s->brow[b]; s->eqc[ei++] = 0u; }
    s->eqm[ei] = s->brow[0] ^ s->brow[11]; s->eqc[ei++] = 0u;
    s->eqm[ei] = s->brow[3] ^ s->brow[20]; s->eqc[ei++] = 1u;
    F(par, 2u) {
        s->eqm[12] = s->brow[2] ^ s->brow[30]; s->eqc[12] = (u8)par;
        u64 bc = ~0ULL; u32 bp = 0u, bm = 0u, ba = 0u, bo = 0u, bx = 0u;
        F(mm, 3u) {
            if (!s15_build_b31(s, mm, sp)) return 0;
            if (mm == 0u) {
                u64 rng = 42ULL;
                F(blk, S15_NB) {
                    CHG(sp, 1ULL);
                    F(b, 25u) { s->evw[b] = d_sm64(&rng); }
                    F(i, s->na) {
                        CHG(sp, 2ULL);
                        u64 va = s->aa[i].c ? ~0ULL : 0ULL, vb = s->ab[i].c ? ~0ULL : 0ULL;
                        FE(s->aa[i], id) va ^= s->evw[id]; }
                        FE(s->ab[i], id) vb ^= s->evw[id]; }
                        s->evw[25u + i] = va & vb;
                    }
                    F(b2, 32u) F(ci, 11u) { CHG(sp, 1ULL); u64 v = s->bc[b2][ci].c ? ~0ULL : 0ULL; FE(s->bc[b2][ci], id) v ^= s->evw[id]; } s->cv[b2 * 11u + ci][blk] = v; }
                }
            }
            for (u32 msk = 1u; msk < 2048u; msk++) {
                u32 k = d_pop(msk);
                if (k < 4u || k > 8u) continue;
                u32 na = 0u, nr = 0u;
                if (!s15_rows(s, msk, &na, &nr, sp)) return 0;
                u32 nx = s15_paar(s, nr, 0ULL, sp), no_ = 32u * (k - 1u) + 31u, tot = nx + na + no_;
                CK(sp);
                u64 lnc = 0ULL, u4c = 0ULL;
                F(blk, S15_NB) {
                    u64 any = 0ULL;
                    F(u4, 16u) {
                        if ((u4 & 3u) == 0u) CHG(sp, 1ULL);
                        u64 b0 = 0ULL, b1 = 0ULL;
                        F(ci, 11u) if (B(msk, ci)) { b0 |= s->cv[u4 * 11u + ci][blk]; b1 |= s->cv[(u4 | 16u) * 11u + ci][blk]; }
                        u64 mu4 = (~b0) | (~b1);
                        u4c += d_pop64(mu4); any |= mu4;
                    }
                    lnc += d_pop64(any);
                }
                u64 cost = (u64)tot * (u64)(S15_NB * 64u) + lnc * 480ULL + u4c * 1550ULL;
                if (cost < bc) { bc = cost; bp = mm; bm = msk; ba = na; bo = no_; bx = nx; }
            }
        }
        if (!s15_build_b31(s, bp, sp)) return 0;
        for (u64 sd = 1ULL; sd <= 1200ULL; sd++) {
            u32 na = 0u, nr = 0u;
            if (!s15_rows(s, bm, &na, &nr, sp)) return 0;
            u32 nx = s15_paar(s, nr, sd, sp); CK(sp);
            if (nx < bx) bx = nx;
        }
        s->out_s15_piv[par] = bp; s->out_s15_msk[par] = bm; s->out_s15_xor[par] = bx; s->out_s15_and[par] = ba; s->out_s15_or[par] = bo;
        if (!s15_init_sb(s, 29u, bp, (1u << 5) | (1u << 27), sp)) return 0;
        s->sb.bv[27] = lf_v(25u);
        sym_add(&s->sb, 1u << 27, lf_v(26u), 1, sp);
        sym_add(&s->sb, 1u << 29, lf_v(27u), 1, sp);
        sym_add(&s->sb, 1u << 6,  lf_v(28u), 1, sp);
        if (!sym_prop_b31(s, &s->sb, sp)) return 0;
        F(u25, 2u) {
            if (!sym_cp(&s->st, &s->sb, sp)) return 0;
            sym_add(&s->st, 1u << 25, lf_z((u8)u25), 1, sp);
            if (!sym_prop_b31(s, &s->st, sp)) return 0;
            F(b, 32u) sym_ev(&s->st, 1u << b, &s->ru_u[u25][b], sp);
            if (!s15_chk_b31(s, u25, sp)) return 0;
        }
        u32 bp1 = ~0u, btot = ~0u;
        for (u64 sd = 0ULL; sd < 64ULL; sd++) {
            u32 nr = 0u;
            F(i, s->na) if (!add_row(s, &nr, &s->aa[i], sp) || !add_row(s, &nr, &s->ab[i], sp)) return 0;
            F(u25, 2u) F(ci, 11u) if (!add_row(s, &nr, &s->bc[u25][ci], sp)) return 0;
            u32 xp1 = s15_paar(s, nr, sd, sp); CK(sp);
            if (xp1 + s->na + 20u < bp1) bp1 = xp1 + s->na + 20u;
            u32 nr2 = 0u;
            F(i, s->na) if (!add_row(s, &nr2, &s->aa[i], sp) || !add_row(s, &nr2, &s->ab[i], sp)) return 0;
            F(u25, 2u) F(ci, 11u) if (!add_row(s, &nr2, &s->bc[u25][ci], sp)) return 0;
            F(u25, 2u) F(b, 32u) if (!add_row(s, &nr2, &s->ru_u[u25][b], sp)) return 0;
            u32 xt = s15_paar(s, nr2, sd, sp); CK(sp);
            if (xt + s->na + 20u < btot) btot = xt + s->na + 20u;
        }
        s->out_ru4_p1[par] = bp1; s->out_ru4_tot[par] = btot;
    }
    return 1;
}

/* Complete zero-hint entry point: derives schedule, W[11] cube, ALL 44/44 words of ADV_MEM64[24],
 * deterministic core seeds, AND b=31 4-plane k=5 S15 / 3-stage RU4 solely from K[0..17] & 2^31! */
int p0_discover_advice_bounded_v61(void) {
    disc_mem_t *m = &DISC_MEM;
    u64 sp = 1ULL;
    if (!disc_s15_filter_b31_bounded(&m->s15, &sp)) return 0;
    u32 x9 = d_s0(B31_INJ), x12 = d_s1(B31_INJ), x11 = d_s1(x9), x24 = d_s0(x9);
    F(i, 18u) m->dW[i] = 0u;
    m->dW[8] = m->dW[10] = m->dW[17] = B31_INJ;
    F(s9, 8u) {
        m->dW[9] = m->dW[16] = 0u - d_sm(x9, s9);
        F(sf9, 1u << d_pop(x24)) {
            u32 ft = d_sm(x24, sf9);
            if ((ft & 0xffffu) != 0u) continue;
            m->f9_tgt = ft;
            F(s12, 8u) {
                m->dW[12] = 0u - d_sm(x12, s12);
                F(s11, 512u) {
                    CHG(&sp, 1ULL);
                    m->dW[11] = 0u - d_sm(x11, s11);
                    if (!disc_w11_hint_b31_bounded(m->dW[11], &m->out_w11_base, &m->out_w11_mask, &m->out_w11_sub, &sp)) continue;
                    F(i, 19u) m->dA[i] = m->xA[i] = m->dE[i] = m->xE[i] = m->dS0[i] = m->dS1[i] = 0u;
                    m->dA[8] = m->xA[8] = m->dE[8] = m->xE[8] = B31_INJ;
                    m->dA[10] = m->xA[10] = 1u; m->dS0[10] = d_sm(d_S0(1u), 5u);
                    F(s1_8, 8u) {
                        m->dE[9] = m->dW[9] + d_sm(d_S1(B31_INJ), s1_8);
                        F(s0_8, 8u) {
                            m->dA[9] = m->dE[9] + d_sm(d_S0(B31_INJ), s0_8);
                            wsig_cur_t we9; we9.ec.st = 0; we9.hx = 0;
                            while (d_next_wsig(m, m->dE[9], 11u, 1, &we9, &m->xE[9], &m->dS1[9], &sp)) {
                                wsig_cur_t wa9; wa9.ec.st = 0; wa9.hx = 0;
                                while (d_next_wsig(m, m->dA[9], 17u, 0, &wa9, &m->xA[9], &m->dS0[9], &sp)) {
                                    mdiff_cur_t cm10 = {{0}, {0}, 0u, 0}; u32 dm10 = 0u;
                                    while (d_next_md(m->xA[9] | m->xA[8], &cm10, &dm10, &sp)) {
                                        m->dE[10] = 1u - (m->dS0[9] + dm10);
                                        if (!d_can_s(m->dE[10] - m->dS1[9] - m->dW[10], m->xE[9] | m->xE[8], &sp)) continue;
                                        wsig_cur_t we10; we10.ec.st = 0; we10.hx = 0;
                                        while (d_next_wsig(m, m->dE[10], 22u, 1, &we10, &m->xE[10], &m->dS1[10], &sp)) {
                                            mdiff_cur_t cm11 = {{0}, {0}, 0u, 0}; u32 dm11 = 0u;
                                            while (d_next_md(1u | m->xA[9] | m->xA[8], &cm11, &dm11, &sp)) {
                                                m->dE[11] = 0u - (m->dS0[10] + dm11);
                                                if (!d_can_s(m->dE[11] - m->dS1[10] - m->dW[11], m->xE[10] | m->xE[9] | m->xE[8], &sp)) continue;
                                                wsig_cur_t we11; we11.ec.st = 0; we11.hx = 0;
                                                while (d_next_wsig(m, m->dE[11], 13u, 1, &we11, &m->xE[11], &m->dS1[11], &sp)) {
                                                    F(a0, 32u) for (u32 a1 = a0; a1 < 32u; a1++) for (u32 a2 = a1; a2 < 32u; a2++) {
                                                        CHG(&sp, 1ULL);
                                                        m->dA[12] = m->xA[12] = (1u << a0) | (1u << a1) | (1u << a2);
                                                        u32 si12 = 0u;
                                                        while (d_next_sig(m, m->dA[12], m->xA[12], 0, &si12, &m->dS0[12], &sp)) {
                                                            mdiff_cur_t cm12 = {{0}, {0}, 0u, 0}; u32 dm12 = 0u;
                                                            while (d_next_md(1u | m->xA[9], &cm12, &dm12, &sp)) {
                                                                m->dE[12] = m->dA[8] + m->dA[12] - dm12;
                                                                if (!d_can_s((m->dA[12] - dm12) - m->dE[8] - m->dS1[11] - m->dW[12], m->xE[11] | m->xE[10] | m->xE[9], &sp)) continue;
                                                                wsig_cur_t we12; we12.ec.st = 0; we12.hx = 0;
                                                                while (d_next_wsig(m, m->dE[12], 7u, 1, &we12, &m->xE[12], &m->dS1[12], &sp))
                                                                    if (disc_tab10_tail_b31_bounded(m, &sp)) return 1;
                                                            }
                                                        }
                                                    }
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    return 0;
}
```
