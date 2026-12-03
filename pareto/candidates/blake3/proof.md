# Seven-Round BLAKE3 Collision Search via 4-Gate Bit-30 NAE3 Prefix Compression and 64-Lane Bit-Sliced Distinguished Points (`B3R7-NAE3-64`)

## 1. Target Specification, Message Domain, and Walk Function

This candidate targets ordinary classical 256-bit collisions for **7-round unkeyed BLAKE3** (`blake3-r7-prefix-v1`, full 7 rounds 0..6, standard IV, standard 64-byte blocks and 1024-byte chunks, exact reference `verifier/blake3.py:blake3(..., rounds=7)`), scored under `collision-gates-v2` and `hashsmash-gate-tm-v2` (`D = 49,044` canonical Boolean gates per complete 32-byte 7-round BLAKE3 hash; one-MiB memory floor `2^20 = 1,048,576` bytes; minimum success probability `0.39`).

We use no differential, algebraic, or structural cryptanalysis of the 7 rounds. The algorithm is a generic classical distinguished-point collision search over `L = 64` bit-sliced lanes operating on 128-byte (one-chunk, two-block) messages:
- **Block 1 (`P`, 64 bytes, fixed advice):** Little-endian 32-bit words `P = (480233431, 0, 2026, 0, ..., 0)` compressed once at startup with standard BLAKE3 `IV`, `counter = 0`, `block_len = 64`, `flags = CHUNK_START = 1`, producing the 32-byte chaining value:
  `CV = (0xB5018942, 0x8B59E2CF, 0x94E584FE, 0x55DA356D, 0x69A753DA, 0x9F6A431C, 0xDCE80146, 0x1CE1AAB8)`.
- **Block 2 (`K || x`, 64 bytes):** The first eight 32-bit message words `m[0..7]` are fixed to the 32-byte advice prefix:
  `K = (0x40000000, 0x40000000, 0xC0000001, 0x40000000, 0x40000001, 0x40000001, 0x40000001, 0x40000001)`.
  The last eight 32-bit message words `m[8..15]` carry an arbitrary 256-bit walk state `x in {0,1}^256` (little-endian). Block 2 is compressed with input chaining value `CV`, `counter = 0`, `block_len = 64`, `flags = CHUNK_END | ROOT = 10`, and root output counter `0`.
- **Complete Hash Function `f`:** For every `x in {0,1}^256`, define `f(x) = blake3(P || K || x, rounds=7) in {0,1}^256`. Distinct inputs `x != y` yield distinct 128-byte messages `M(x) = P || K || x != P || K || y = M(y)` of bit length `1024 < 2^64`, and `f(x) = f(y)` is an exact complete 256-bit ordinary collision on `blake3-r7-prefix-v1`.
- **Algorithmic Randomness:** At startup, the algorithm draws one fresh independent uniform 256-bit seed `r` from the model's randomness source (`independent-uniform-random256`, 0 gates). Trail `t` (`0 <= t < M_cap + L = 117,564`) starts at `x_{t,0} = r XOR t` (where `t` is zero-extended to 256 bits). For every `r`, all trail starting points are pairwise distinct.

## 2. The 4-Gate Bit-30 NAE3 and 4-Choice K Circuit Theorem

In the `collision-gates-v2` Boolean basis `B2`, every two-input `AND`, `OR` (by De Morgan), or `XOR` costs `1` gate, while `NOT`, constants, wiring, fanout, and fixed bit rotations cost `0` gates.

### Theorem 2.1 (153-Gate Addition `a + b + K` for `K in {0x40000000, 0x40000001, 0xC0000000, 0xC0000001}`)
For arbitrary 32-bit variables `a, b` and any constant `K in S_K = {0x40000000, 0x40000001, 0xC0000000, 0xC0000001}`, the modular sum `s = (a + b + K) mod 2^32` can be computed in **153** `B2` gates (1 gate strictly fewer than the 154-gate minimum for `a + b + 0` or `a + b + 2^31`):
1. **Bit 0 (`k_0 in {0, 1}`): 2 gates.** When `k_0 = 0`, `s_0 = a_0 ^ b_0`, `c_1 = a_0 & b_0`. When `k_0 = 1`, `s_0 = ~(a_0 ^ b_0)`, `c_1 = a_0 | b_0`. Both take exactly 2 gates (`NOT` is free).
2. **Bits 1..29: 29 * 5 = 145 gates.** Each bit uses the standard 5-gate pivot full adder: `t1 = a_i ^ c_i`, `t2 = b_i ^ c_i`, `s_i = t1 ^ b_i`, `c_{i+1} = c_i ^ (t1 & t2)`.
3. **Bit 30 (`k_30 = 1`): 4 gates.** Because `s` is taken modulo `2^32`, bit 31 depends only on `c_31 mod 2 = floor((a_30 + b_30 + c_30 + 1) / 2) mod 2`. Checking all four sums `a_30 + b_30 + c_30 in {0, 1, 2, 3}`:
   - `sum = 0 -> (0+1)//2 mod 2 = 0`; `sum = 1 -> 1`; `sum = 2 -> 1`; `sum = 3 -> (3+1)//2 mod 2 = 0`.
   Thus `c_31 mod 2 = NAE3(a_30, b_30, c_30) = (a_30 ^ c_30) | (b_30 ^ c_30)`. Computing `t1 = a_30 ^ c_30`, `t2 = b_30 ^ c_30`, `s_30 = ~(t1 ^ b_30)`, `c_31 = t1 | t2` uses exactly **4** gates (saving 1 gate relative to `MAJ` at `k_30 = 0`).
4. **Bit 31 (`k_31 in {0, 1}`): 2 gates.** `s_31 = (a_31 ^ b_31) ^ c_31` (negated if `k_31 = 1`).
Total: `2 + 145 + 4 + 2 = 153` gates. Exhaustive verification over all 32 values of `(a_30, b_30, c_30, a_31, b_31)` is included in `experiments/frontline.py`.

### Theorem 2.2 (Exact Gate Count of the 7-Round BLAKE3 Compression Step)
For any `P` (with chaining value `CV`) and any `K in S_K^8`, the 7-round compression of Block 2 (`K || x`, `flags = 10`) compiles to exactly **`43,752 + raw_T(CV, K)`** `B2` gates:
- **Round 0 columns (`G0..G3`):** Depend only on constants `CV, IV, (0, 0, 64, 10), K`; all four column calls fold completely to constants (`0` gates).
- **Round 0 diagonals (`G4..G7`):** Each diagonal begins with constant+variable `a1 = (a0 + b0) + mx`, constant polarity flip `d1 = (d0 ^ a1) >>> 16` (`0` gates), constant+variable `c1 = c0 + d1`, and constant polarity flip `b1 = (b0 ^ c1) >>> 12` (`0` gates). Adding a 32-bit constant `k` to a variable word costs `ccost(k) = 0` if `k mod 2^31 == 0`, else `61 - 2 * ctz(k mod 2^31)` gates. Let `raw_T(CV, K)` be the sum of these eight costs. Each diagonal then performs one 3-addend addition `a1 + b1 + my` (`276` gates), one 2-addend addition `c + d` (`154` gates), and two 32-bit XORs (`64` gates): total `4 * (276 + 154 + 64) + raw_T = 1,976 + raw_T`.
- **Three-addend addition (`a + b + m`, 52 calls total):** Uses the 9-gate pair-carry column (`U ? 1 : 2u` carry encoding): Bit 0 takes 5 gates (pivot FA), Bit 1 takes 8 gates (exact 4-to-3 carry-pair slice), Bits 2..29 take `28 * 9 = 252` gates, Bit 30 drops `u_31` and takes 8 gates for `(s_30, U_31)`, and Bit 31 takes 3 XOR gates: `5 + 8 + 252 + 8 + 3 = 276` gates.
- **Rounds 1..6 (6 rounds, 8 `G` calls/round):** Each round performs 8 variable 3-addend additions (`8 * 276 = 2,208`), 8 fixed-`K` additions (`8 * 153 = 1,224`, saving `48` gates across 6 rounds via Theorem 2.1), 16 variable 2-addend additions `c + d` (`16 * 154 = 2,464`), and 32 32-bit XORs (`1,024`): `6,920` gates/round, or `6 * 6,920 = 41,520` gates across Rounds 1..6.
- **Final feed-forward (`s[0..7] ^ s[8..15]`):** `8 * 32 = 256` XOR gates.
- **Grand total:** `1,976 + 41,520 + 256 + raw_T = 43,752 + raw_T` gates.

## 3. Advice Generation, Freestanding C Scan, and Exact Circuit Compilation

Because `S_K^8` has `4^8 = 65,536` zero-penalty choices of `K` per first block `P` (`256x` larger than `{0, 2^31}^8`), and each column `c in {0,1,2,3}` depends only on `(K_{2c}, K_{2c+1})` while the four diagonal `a + b` additions couple adjacent columns in a 4-cycle `(0-1-2-3-0)`, an exact `16 x 16` cyclic dynamic program minimizes `raw_T(CV, K)` over all `65,536` choices of `K` for each candidate block `P`.

Below is the complete freestanding integer-only C core (no libc calls, no floating point, no dynamic allocation) executed during preprocessing:
```c
static const uint32_t B3_IV[8] = {
    0x6A09E667u,0xBB67AE85u,0x3C6EF372u,0xA54FF53Au,
    0x510E527Fu,0x9B05688Cu,0x1F83D9ABu,0x5BE0CD19u
};
static const uint32_t K_OPTS[4] = {0x40000000u,0x40000001u,0xC0000000u,0xC0000001u};
static inline uint32_t ror32(uint32_t x, unsigned n){ return (x>>n)|(x<<(32u-n)); }
static inline uint32_t ccost32(uint32_t k){ k&=0x7FFFFFFFu; return k?(61u-2u*(uint32_t)__builtin_ctz(k)):0u; }
/* compress7_block1(idx, seed, cv): 7 rounds x 8 G calls + 8 feed-forward XORs <= 1,280 integer ops */
/* eval_cv_exact(cv, bound, best_k): 4x16 half-G cols + 4x256 edge costs + 16x16x16 DP <= 15,104 integer ops */
/* Total worst-case integer operations per scanned candidate block <= 16,384 */
```
During development and the final scan, we evaluated `2^29 = 536,870,912` blocks with `seed = 2026`, `2^28 = 268,435,456` blocks with `seed = 202607`, and `42,002,000` exploratory blocks (total `847,308,368 < 2^30 = 1,073,741,824` blocks). We conservatively charge **`2^30 = 1,073,741,824`** candidate blocks at `16,384` worst-case 64-bit integer operations per block, plus **`2^22 = 4,194,304`** 64-bit integer operations for the deterministic circuit compiler (`compile_program` in `experiments/frontline.py`), all priced at the largest 64-bit integer cap `integer_caps_by_width[64]["signed_divide"] = 50,099`:
- **Preprocessing integer operation count:** `2^30 * 16,384 + 2^22 = 17,592,190,238,720` operations (`<= 881,351,138,769,633,280` Boolean gates, `preprocessing_log2 = 44.0307` canonical equivalents).

The winning candidate at `i = 480,233,431`, `seed = 2026` achieves **`raw_T = 356`**, giving exactly **`43,752 + 356 = 44,108`** live `B2` gates. Compiling this DAG with greedy last-use register reuse and tracked wire polarities (`experiments/frontline.py:compile_program`) produces:
- **Exact straight-line step size:** **`44,108`** 4-byte instructions (`op:2, dst:10, srcA:10, srcB:10`; 10-bit register indices cover `0..1023`), stored in `176,432` bytes.
- **Exact register file size:** **`773`** 64-bit registers (`6,184` bytes).
- **Exact opcode breakdown per 64-lane batch:** `36,122` `xor64`, `2,336` `and64`, `2,421` `or64`, and `3,229` `andn64` (each `andn64` executes one 0-gate `not64` and one 64-gate `and64`, for `2,336 + 3,229 = 5,565` `and64` and `3,229` `not64` ops), plus `128` `not64` output-polarity normalizations and `256` `move64` register-to-input copies (`0` gates each).

## 4. Complete 64-Lane Bit-Sliced Distinguished-Point Algorithm

### Fixed Parameters (Exact Integers)
- Parallel lanes: `L = 64` (64-bit bit-sliced registers `R[0..772]`).
- Epoch length: `E_ep = 2^64 = 18,446,744,073,709,551,616` batches.
- Number of epochs: `Q_ep = 286,769,383,348,316,160`.
- Exact total batch limit: `B = Q_ep * 2^64 = 5,289,961,422,801,893,698,384,240,902,206,914,560`.
- Total hash evaluations: `E = L * B = 338,557,531,059,321,196,696,591,417,741,242,531,840` (`0.9949311630 * 2^128`).
- Distinguished-point predicate `DP(y)`: `y_0 = ... = y_110 = 0` AND `NOT(y_111 = y_112 = y_113 = 1)`. Under uniform outputs, exact density is `theta = (7 / 8) * 2^{-111} = 7 * 2^{-114}`.
- Trail cutoff threshold: `c_max = 2^115 = 14 / theta` (checked at epoch boundaries, so every active trail has length strictly bounded by `c_max_rec = 2^115 + 2^64 = 41,538,374,868,278,639,476,120,036,803,543,040`).
- Open-addressed linear-probing DP table: `T_slots = 122,780` byte-aligned 7-byte (56-bit) slots (`859,460` bytes). Each non-empty slot stores a 17-bit exact full `trail_id` (`0 <= trail_id < 117,564 < 2^17`, zero residue ambiguity) and a 39-bit nonzero `tag = y[114..152]` (`tag = 0` marks empty; DPs with `tag = 0` are discarded). Bucket index is `h = y[153..216] mod T_slots`.
- Hard program-enforced limits:
  - `M_cap = 117,500` maximum stored DPs (halt if `dp_count == M_cap`).
  - `P_MAX = 2,000,000,000,000` (`2 * 10^12`) maximum cumulative linear-probing slot inspections (halt if `probe_count == P_MAX`).
  - `C_1 = 82,043,210,329,459,130,019,433,052,643,171,045` maximum Stage-1 passes (`m12 != 0`; `128`-bit counter `s1_budget` halts immediately at 0).
  - `C_2 = 5,168,538,174,173,849,707,939,732,354,662,816` maximum Stage-2 passes (`m16 != 0`; `128`-bit counter `s2_budget` halts immediately at 0).

### Program Structure and Exact Per-Path Operation Counts
1. **Startup (`setup`):** Compute `CV` from `P` (`1` call to `blake3-compression`, 59,115 gates). Draw uniform 256-bit `r` (`1` `independent-uniform-random256`, 0 gates). Zero the `122,780` table slots (`26,859` 256-bit words). Load initial lane states `r XOR 0 .. r XOR 63` into bit-sliced registers `R[0..255]`, set `trail_id[l] = l`, `start_batch[l] = 0`, `next_trail = 64`, `rem_hi = Q_ep`, `rem_lo = 0`, `s1_budget = C_1`, `s2_budget = C_2`, `dp_count = 0`, `probe_count = 0`. Total startup integer/control work is bounded by `1,000,000` 64-bit integer operations (charged at cap `50,099`).
2. **Main Fast-Path Loop (executes at most `B` times, deterministically enforced by `(rem_hi, rem_lo)`):**
   ```text
   loop_head:
     execute 44,108 straight-line 64-bit gate instructions on R[0..772]
       (36,122 xor64, 5,565 and64, 2,421 or64, 3,229 not64)
     normalize 128 negated output planes (128 not64) and copy 256 planes into R[0..255] (256 move64)
     o12    = R[0] | R[1] | ... | R[11]         // 11 or64
     m12    = ~o12                               // 1 not64 (bit l=1 iff lane l has y_0..y_11 == 0)
     rem_lo = rem_lo - 1                         // 1 subtract64 (wraps 0 -> 2^64 - 1, hits 0 every 2^64 batches)
     z      = (rem_lo == 0)                      // 1 equal64
     flag   = m12 | z                            // 1 or64
     cond   = (flag == 0)                        // 1 equal64
     if (cond) goto loop_head                    // 1 conditional-branch256 (fast-path back-edge!)
   ```
   Every fast-path iteration executes exactly `36,122` `xor64`, `5,565` `and64`, `2,421 + 11 + 1 = 2,433` `or64`, `3,229 + 128 + 1 = 3,358` `not64`, `256` `move64`, `1` `subtract64`, `2` `equal64`, and `1` `conditional-branch256`.
3. **Stage-1 Dispatch and Filter (`flag != 0`, entered at most `C_1 + Q_ep` times):**
   - Check `rem_lo == 0` (`1` `equal64`, `1` `conditional-branch256`): if true, invoke `epoch_handler` (executes at most `Q_ep` times; decrements `rem_hi`, halts if `rem_hi == 0`, checks `current_batch - start_batch[l] >= 2^115` for `l = 0..63` and restarts any cut lane with `next_trail++`; bounded by `1,024` 64-bit integer ops per epoch at cap `50,099`).
   - Check `m12 == 0` (`1` `equal64`, `1` `conditional-branch256`): if true (epoch-only entry), jump back to `loop_head`.
   - Decrement 128-bit `s1_budget -= 1` (`1` `subtract128`), test `s1_budget == 0` (`1` `equal128`, `1` `conditional-branch256`, halt if 0 — program-enforced cap `C_1`).
   - Compute `o16 = R[12] | R[13] | R[14] | R[15]` (`3` `or64`), `m16 = m12 & (~o16)` (`1` `not64`, `1` `and64`).
   - Test `m16 == 0` (`1` `equal64`, `1` `conditional-branch256`): if true, jump to `loop_head`.
   Total Stage-1 worst-case operations across all `<= C_1 + Q_ep` entries: `(C_1 + Q_ep) * (3 or64 + 1 and64 + 1 not64 + 3 equal64 + 4 conditional-branch256) + C_1 * (1 subtract128 + 1 equal128)`.
4. **Stage-2 Full DP Filter (`m16 != 0`, entered at most `C_2` times, program-enforced by `s2_budget`):**
   - Decrement 128-bit `s2_budget -= 1` (`1` `subtract128`), test `s2_budget == 0` (`1` `equal128`, `1` `conditional-branch256`, halt if 0).
   - Compute `o111 = R[16] | ... | R[110]` (`94` `or64`), `m111 = m16 & (~o111)` (`1` `not64`, `1` `and64`).
   - Compute 7/8 filter `all3 = R[111] & R[112] & R[113]` (`2` `and64`), `m_dp = m111 & (~all3)` (`1` `not64`, `1` `and64`).
   - Test `m_dp == 0` (`1` `equal64`, `1` `conditional-branch256`): if true, jump to `loop_head`.
   Total Stage-2 worst-case operations across all `<= C_2` entries: `C_2 * (94 or64 + 4 and64 + 2 not64 + 1 subtract128 + 1 equal128 + 1 equal64 + 2 conditional-branch256)`.
5. **DP Table Handler (`m_dp != 0`, at most `M_cap + 64 = 117,564` distinguished-point lanes processed; at most `P_MAX = 2 * 10^12` linear probes):**
   For each set bit `l` in `m_dp`: extract 256-bit state `y`, `tag = y[114..152]`. If `tag == 0`, skip insertion and restart lane `l`. Otherwise compute `h = y[153..216] mod T_slots`, probe `p = h, (h+1) mod T_slots, ...` incrementing `probe_count` (halt if `probe_count == P_MAX`). If slot `p` is empty, write `(trail_id[l], tag)`, increment `dp_count` (halt if `dp_count == M_cap`), and restart lane `l` with `x = r XOR next_trail`, `trail_id[l] = next_trail++`, `start_batch[l] = current_batch`. If slot `p` has matching `tag` with stored `t_0 != trail_id[l]`, record `(t_0, t_1 = trail_id[l], L_1 = current_batch - start_batch[l], DP_target = y)` and jump immediately to **Recovery** (at most once per run). All table-handler work is bounded by `64 * P_MAX + 2,048 * (M_cap + 64)` 64-bit integer operations (charged at cap `50,099`).
6. **Recovery and Collision Verification (executes at most once per run):**
   - **Pass 1 (explicit loop limit `c_max_rec = 2^115 + 2^64`):** Starting from `x_a = r XOR t_0`, iterate scalar Block-2 compression `x_a = f(x_a)` at most `c_max_rec` times until `x_a == DP_target`, recording exact length `L_0`. If not hit within `c_max_rec` steps (false tag match), halt with failure.
   - **Pass 2 (explicit loop limit `L_0 + L_1 <= 2 * c_max_rec`):** Reset `x_a = r XOR t_0`, `x_b = r XOR t_1`. Advance the longer trail by `|L_0 - L_1|` steps. If `x_a == x_b` (Robin Hood merge), halt with failure. Otherwise advance both in lockstep (`min(L_0, L_1)` steps max) until `f(x_a) == f(x_b)` with `x_a != x_b`.
   - **Final Verification:** Re-evaluate `blake3(P || K || x_a, 7)` and `blake3(P || K || x_b, 7)` (`2` Block-2 compressions, reusing startup `CV`) and output `(P || K || x_a, P || K || x_b)` if equal and distinct.
   Total recovery + verification + startup compressions: `<= 3 * c_max_rec + 3` calls to `blake3-compression` (`hash_caps: 59,115` gates each). Control/compare/loop bookkeeping in Pass 1 & 2 uses only old word-RAM primitives (`add`, `sub`, `cmp`, `branch`, `xor`, `move`, `load`, `store`; zero mul/div), bounded by `12 * c_max_rec` operations at neutral cap `K = 6,375`.

## 5. Resident Peak Memory Budget (`<= 1 MiB`, Zero Memory Penalty)

Every component resides simultaneously in memory (no phase aliasing is required):

| Component | Exact Size (Bytes) | Accounting |
| --- | ---: | --- |
| Straight-line step code (`44,108` x 4 B gate records) | 176,432 | `op:2, dst:10, srcA:10, srcB:10` |
| Control, prefilter, DP-handler, and recovery code | 4,096 | `<= 512` x 8 B control instructions |
| Nonuniform advice (`P`: 64 B, `K`: 32 B) | 96 | `nonuniform_advice_log2_bytes = 6.585` |
| Bit-sliced register file (`773` x 64-bit registers) | 6,184 | Input/output planes live in `R[0..255]` |
| Active lane metadata (`64` x `u32` ID + `64` x `u128` start) | 1,280 | Exact `trail_id` and `start_batch` |
| Runtime seed `r`, `CV`, counters, recovery & output buffers | 1,024 | `r`:32, `CV`:32, scalars:256, rec/out:704 |
| Open-addressed DP table (`122,780` x 7 B slots) | 859,460 | `17`-bit `trail_id` + `39`-bit `tag` |
| **Total Resident Peak Memory** | **1,048,572** | **`<= 1,048,576 = 2^20 B` (`memory_log2_bytes = 20`)** |

Because `1,048,572 <= 2^20 = 1,048,576`, `mib-floor-log2-v1` incurs **zero** memory penalty (`max(0, 20 - 20) = 0`).

## 6. Success Probability Analysis (`Lemma 2`: `P_F >= 0.3900076 > 0.39`)

### Declared Heuristic Premise `H1` (Score-Critical)
We model `f(x) = blake3(P || K || x, rounds=7)` on `{0,1}^256` as a uniformly random function `F: {0,1}^256 -> {0,1}^256` independent of the runtime uniform 256-bit seed `r`. All resource and gate bounds in Sections 3, 4, and 7 are deterministic and do **not** depend on `H1`; only the collision-finding probability bound below uses `H1`.

### Lemma 2 (Non-Asymptotic Lower Bound on Collision Recovery Probability)
Under `H1`, let `N = 2^256`, `L = 64`, `E = L * B = 338,557,531,059,321,196,696,591,417,741,242,531,840`, and `theta = 7 * 2^{-114}`. Let `tau in {1, ..., E} U {inf}` be the first evaluation index `i` whose output `F(x_i)` collides with an earlier evaluated state or output `j < i`.

1. **Raw Birthday Collision Probability:** Since `1 - u <= exp(-u)` for all `u >= 0`,
   `Pr[tau <= E] = 1 - prod_{k=0}^{E-1} (1 - k/N) >= 1 - exp(-E*(E-1)/(2*N)) = 0.3903949616`.
2. **Detection Delay Loss (`P_delay`):** Conditioned on `tau = i` occurring in batch `b = ceil(i/L)` between two distinct trails `t_0` (earlier) and `t_1` (at step `i`), both trails merge at `F(x_i)` and reach the same DP whenever the later trail hits a DP within the remaining `B - b` batches. Since `Pr[tau = i] <= ((i-1)/N) * exp(-(i-1)(i-2)/(2N))` and `max_{u >= 0} (u * exp(-u^2/2)) = e^{-1/2}`, every step has `Pr[tau = i] <= e^{-1/2} / sqrt(N)` (up to `< 10^{-38}`), giving the exact geometric-series bound:
   `P_delay <= sum_{b=1}^{B} (L * e^{-1/2} / sqrt(N)) * (1 - theta)^{B - b} < (L * e^{-1/2}) / (sqrt(N) * theta) = 64 * e^{-1/2} / (7 * 2^14) = 0.00033847`.
3. **Trail Cutoff Loss (`P_cut`):** Each colliding trail has length `pre + W`, bounded stochastically by the sum of two independent `Geom(theta)` variables (Erlang-2). Since `c_max * theta = 2^115 * 7 * 2^{-114} = 14`, union-bounding both trails gives:
   `P_cut <= 2 * (1 + 14) * exp(-14) = 0.00002495`.
4. **Self-Cycle and Second Collision During Post-Collision Wait (`P_self`, `P_2nd`):** Before `tau`, the current trail length `len_i` satisfies `E[len_i] <= 1/theta`, so `P_self <= E / (N * theta) = 0.00000868`. After `tau`, on each step `s >= 1` before hitting a DP (prob `(1-theta)^{s-1}`), the chance of hitting any of the `<= E + c_max_rec` visited points is `<= (E + c_max_rec)/N`, giving `P_2nd <= (E + c_max_rec) / (N * theta) = 0.00000868`.
5. **Robin Hood Collision onto Starting Points (`P_robin`):** At most `M_cap + L = 117,564` starting points are ever created, so `P_robin <= E * (M_cap + L) / N = 3.44 * 10^{-34}`.
6. **Table Overflow (`P_ovf`):** Expected DPs in `E` steps is `mu_DP = E * theta = 114,106.6652 < M_cap = 117,500`. By the exact multiplicative Chernoff bound (`delta = (M_cap - 1)/mu_DP - 1 = 0.029729`), `P_ovf <= (e^delta / (1+delta)^{1+delta})^{mu_DP} = 2.06 * 10^{-22}`.
7. **Linear-Probing Budget Overflow (`P_probe`), False Tag Match (`P_key`), and Zero Tag (`P_ztag`):** For `M_cap = 117,500` uniform insertions into `T_slots = 122,780` slots (`alpha = M_cap / T_slots = 0.956996`), Knuth's exact linear-probing expectation satisfies `E[S_probes] <= T_slots * alpha / (1 - alpha) = 2,732,320.08`.
   - By Markov's inequality with `P_MAX = 2 * 10^12`: `P_probe <= E[S_probes] / P_MAX = 0.00000137`.
   - Each occupied-slot comparison compares independent uniform nonzero 39-bit tags (`2^39 - 1` values): `P_key <= E[S_probes] / (2^39 - 1) = 0.00000497`.
   - Chance any of `M_cap` DPs has `tag == 0`: `P_ztag <= M_cap / 2^39 = 0.00000021`.
8. **Stage-1 and Stage-2 Budget Overflow (`P_s1`, `P_s2`):** With `P_1 = 1 - (1 - 2^{-12})^64` (`mu_1 = B * P_1 = 8.2020 * 10^{34}`) and `C_1 >= (1 + 2^{-12}) * mu_1`, the Chernoff tail is `< exp(-10^{27})`. Similarly `mu_2 = B * P_2 = 5.1633 * 10^{33}` and `C_2 >= (1 + 2^{-10}) * mu_2` gives `< exp(-10^{26})`.

Summing all failure bounds:
`P_loss <= 0.00033847 + 0.00002495 + 0.00000868 + 0.00000868 + 0.00000497 + 0.00000137 + 0.00000021 + 10^{-20} = 0.00038732`.
Therefore the exact collision-recovery probability satisfies:
**`P_F >= 0.39039496 - 0.00038732 = 0.39000764 > 0.39`.**

## 7. Complete Gate-Ledger Operation Inventory (`hashsmash-gate-ledger-v2`)

Every operation executed across all phases (preprocessing, startup, main loop, Stage-1, Stage-2, epochs, DP table, recovery, and verification) is partitioned without omission into the following categories priced from `hashsmash-operation-gate-caps-v7` (`D = 49,044`, `H = 0`, `direct_gate_components = []`):

1. `main_step_xor64`: `36,122 * B` (`program_enforced_limit`), cap `integer_caps_by_width: xor (w=64) = 64`.
2. `main_step_and64`: `5,565 * B` (`2,336` AND + `3,229` ANDN; `program_enforced_limit`), cap `integer_caps_by_width: and (w=64) = 64`.
3. `main_step_and_loop_or64`: `2,433 * B` (`2,421` step OR + `11` prefilter OR + `1` flag OR; `program_enforced_limit`), cap `integer_caps_by_width: or (w=64) = 64`.
4. `main_step_and_loop_not64`: `3,358 * B` (`3,229` ANDN NOT + `128` output-polarity NOT + `1` prefilter NOT; `program_enforced_limit`), cap `integer_caps_by_width: not (w=64) = 0`.
5. `main_step_moves64`: `256 * B` (copy output planes into `R[0..255]`; `program_enforced_limit`), cap `integer_caps_by_width: move (w=64) = 0`.
6. `loop_countdown_sub64`: `1 * B` (`rem_lo -= 1`; `program_enforced_limit`), cap `integer_caps_by_width: subtract (w=64) = 314`.
7. `loop_countdown_and_flag_eq64`: `2 * B` (`rem_lo == 0` and `flag == 0`; `program_enforced_limit`), cap `integer_caps_by_width: equal (w=64) = 127`.
8. `loop_fastpath_branch`: `1 * B` (`if (cond) goto loop_head`; `program_enforced_limit`), cap `old_word_ram_primitive_caps: conditional-branch256 = 1,532`.
9. `stage1_or64`: `3 * (C_1 + Q_ep)` (`o16` ORs; `program_enforced_limit`), cap `integer_caps_by_width: or (w=64) = 64`.
10. `stage1_and64`: `1 * (C_1 + Q_ep)` (`m16 = m12 & ~o16`; `program_enforced_limit`), cap `integer_caps_by_width: and (w=64) = 64`.
11. `stage1_not64`: `1 * (C_1 + Q_ep)` (`~o16`; `program_enforced_limit`), cap `integer_caps_by_width: not (w=64) = 0`.
12. `stage1_budget_sub128`: `1 * C_1` (`s1_budget -= 1`; `program_enforced_limit`), cap `integer_caps_by_width: subtract (w=128) = 634`.
13. `stage1_budget_eq128`: `1 * C_1` (`s1_budget == 0`; `program_enforced_limit`), cap `integer_caps_by_width: equal (w=128) = 255`.
14. `stage1_eq64`: `3 * (C_1 + Q_ep)` (`rem_lo == 0`, `m12 == 0`, `m16 == 0`; `program_enforced_limit`), cap `integer_caps_by_width: equal (w=64) = 127`.
15. `stage1_branches`: `4 * (C_1 + Q_ep)` (epoch branch, m12 branch, budget branch, m16 branch; `program_enforced_limit`), cap `old_word_ram_primitive_caps: conditional-branch256 = 1,532`.
16. `stage2_or64`: `94 * C_2` (`o111` ORs; `program_enforced_limit`), cap `integer_caps_by_width: or (w=64) = 64`.
17. `stage2_and64`: `4 * C_2` (`m111`, `all3`, `m_dp`; `program_enforced_limit`), cap `integer_caps_by_width: and (w=64) = 64`.
18. `stage2_not64`: `2 * C_2` (`~o111`, `~all3`; `program_enforced_limit`), cap `integer_caps_by_width: not (w=64) = 0`.
19. `stage2_budget_sub128`: `1 * C_2` (`s2_budget -= 1`; `program_enforced_limit`), cap `integer_caps_by_width: subtract (w=128) = 634`.
20. `stage2_budget_eq128`: `1 * C_2` (`s2_budget == 0`; `program_enforced_limit`), cap `integer_caps_by_width: equal (w=128) = 255`.
21. `stage2_eq64`: `1 * C_2` (`m_dp == 0`; `program_enforced_limit`), cap `integer_caps_by_width: equal (w=64) = 127`.
22. `stage2_branches`: `2 * C_2` (budget branch, m_dp branch; `program_enforced_limit`), cap `old_word_ram_primitive_caps: conditional-branch256 = 1,532`.
23. `epoch_handler_ops`: `1,024 * Q_ep` (`rem_hi` decrement + 64-lane cutoff checks; `program_enforced_limit`), cap `integer_caps_by_width: signed_divide (w=64) = 50,099`.
24. `dp_table_and_startup_ops`: `64 * P_MAX + 2,048 * (M_cap + 64) + 1,000,000` (linear probing, modulo bucket, insertion, lane restarts, startup init; `program_enforced_limit`), cap `integer_caps_by_width: signed_divide (w=64) = 50,099`.
25. `random_seed_draw`: `1` (`r` drawn at startup; `exact`), cap `old_word_ram_primitive_caps: independent-uniform-random256 = 0`.
26. `recovery_and_verify_blake3`: `3 * c_max_rec + 3` (`1` startup `P->CV`, `<= c_max_rec` Pass 1, `<= 2*c_max_rec` Pass 2, `2` final verification compressions; `program_enforced_limit`), cap `hash_caps: blake3-compression = 59,115`.
27. `recovery_control_ops`: `12 * c_max_rec` (Pass 1 & 2 loop/compare/state word-RAM control; `program_enforced_limit`), cap `neutral_caps: K = 6,375`.
28. `preprocessing_scan_and_codegen`: `2^30 * 16,384 + 2^22 = 17,592,190,238,720` (all candidate scans including development + circuit generator; `worst_case`), cap `integer_caps_by_width: signed_divide (w=64) = 50,099`.
29. `halt_instruction`: `1` (the single `HALT` executed when the run terminates; `exact`), cap `old_word_ram_primitive_caps: conditional-branch256 = 1,532`.

## 8. Scoped Empirical Verification and Limitations

The companion experiment (`experiments/frontline.py`, manifest `experiments/manifest.json`) deterministically compiles the 44,108-gate, 773-register 64-lane circuit from `(P, K)`, verifies all 32 input combinations of Theorem 2.1, verifies `CV` and `raw_T = 356`, verifies 64/64 bit-exact agreement against scalar 7-round BLAKE3 on fresh seed-derived inputs per trial, runs a miniature 16-bit DP + linear-probing + Pass 1/2 recovery test on trial 0, and outputs distinct 128-byte colliding pairs on the low 8 digest bits. This empirically checks the circuit construction, register allocation, gate counts, and message encoding; it does not empirically test the full `2^128` birthday success probability, which relies on `H1`.
