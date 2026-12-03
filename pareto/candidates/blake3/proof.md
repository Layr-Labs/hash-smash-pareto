# Seven-Round BLAKE3 Collision Search via 4-Gate Bit-30 NAE3 Prefix Compression and 64-Lane Bit-Sliced Distinguished Points (`B3R7-NAE3-64-V2`)

## 1. Target Specification, Message Domain, and Walk Function

This candidate targets ordinary classical 256-bit collisions for **7-round unkeyed BLAKE3** (`blake3-r7-prefix-v1`, full 7 rounds 0..6, standard IV, standard 64-byte blocks and 1024-byte chunks, reference `verifier/blake3.py:blake3(..., rounds=7)`), scored under `collision-gates-v2` and `hashsmash-gate-tm-v2` (`D = 49,044` canonical Boolean gates per complete 32-byte 7-round BLAKE3 hash; one-MiB memory floor `2^20 = 1,048,576` bytes; minimum success probability `0.39`).

No differential, algebraic, or structural cryptanalysis of the 7 rounds is used. The algorithm is a generic classical distinguished-point collision search over `L = 64` bit-sliced lanes operating on 128-byte (one-chunk, two-block) messages:
- **Block 1 (`P`, 64 bytes, fixed advice):** Little-endian 32-bit words `P = (480233431, 0, 2026, 0, ..., 0)` compressed once at startup with standard BLAKE3 `IV`, `counter = 0`, `block_len = 64`, `flags = CHUNK_START = 1`, producing the 32-byte chaining value:
  `CV = (0xB5018942, 0x8B59E2CF, 0x94E584FE, 0x55DA356D, 0x69A753DA, 0x9F6A431C, 0xDCE80146, 0x1CE1AAB8)`.
- **Block 2 (`K || x`, 64 bytes):** The first eight 32-bit message words `m[0..7]` are fixed to the 32-byte advice prefix:
  `K = (0x40000000, 0x40000000, 0xC0000001, 0x40000000, 0x40000001, 0x40000001, 0x40000001, 0x40000001)`.
  The last eight 32-bit message words `m[8..15]` carry an arbitrary 256-bit walk state `x in {0,1}^256` (little-endian). Block 2 is compressed with input chaining value `CV`, `counter = 0`, `block_len = 64`, `flags = CHUNK_END | ROOT = 10`, and root output counter `0`.
- **Complete Hash Function `f`:** For every `x in {0,1}^256`, `f(x) = blake3(P || K || x, rounds=7) in {0,1}^256`. Distinct inputs `x != y` yield distinct 128-byte messages `M(x) = P || K || x != P || K || y = M(y)` of bit length `1024 < 2^64`, and `f(x) = f(y)` is an exact complete 256-bit ordinary collision on `blake3-r7-prefix-v1`.
- **Algorithmic Randomness and Trail IDs:** At startup, one fresh independent uniform 256-bit seed `r` is drawn from the model's randomness source (`independent-uniform-random256`, 0 gates). Trail `t` (`0 <= t < TRAIL_MAX = 81,920 < 2^17`) starts at `x_{t,0} = r XOR t` (zero-extended to 256 bits). For every `r`, all `TRAIL_MAX` starting points are pairwise distinct, and every trail ID fits strictly inside 17 bits (`0 <= t < 81,920 < 131,072 = 2^17`).

## 2. The 4-Gate Bit-30 NAE3 and 4-Choice K Circuit Theorem

In the `collision-gates-v2` Boolean basis `B2`, every two-input `AND`, `OR` (by De Morgan), or `XOR` costs `1` gate, while `NOT`, constants, wiring, fanout, and fixed bit rotations cost `0` gates.

### Theorem 2.1 (153-Gate Addition `a + b + K` for `K in S_K = {0x40000000, 0x40000001, 0xC0000000, 0xC0000001}`)
For arbitrary 32-bit variables `a, b` and any constant `K in S_K`, `s = (a + b + K) mod 2^32` can be computed in **153** `B2` gates (1 gate strictly fewer than the 154-gate minimum for `a + b + 0` or `a + b + 2^31`):
1. **Bit 0 (`k_0 in {0, 1}`): 2 gates.** When `k_0 = 0`, `s_0 = a_0 ^ b_0`, `c_1 = a_0 & b_0`. When `k_0 = 1`, `s_0 = ~(a_0 ^ b_0)`, `c_1 = a_0 | b_0`.
2. **Bits 1..29: 29 * 5 = 145 gates.** Standard 5-gate pivot full adder per bit: `t1 = a_i ^ c_i`, `t2 = b_i ^ c_i`, `s_i = t1 ^ b_i`, `c_{i+1} = c_i ^ (t1 & t2)`.
3. **Bit 30 (`k_30 = 1`): 4 gates.** Modulo `2^32`, bit 31 depends only on `c_31 mod 2 = floor((a_30 + b_30 + c_30 + 1) / 2) mod 2`. For `a_30 + b_30 + c_30 in {0, 1, 2, 3}`, `floor((sum + 1)/2) mod 2` equals `0, 1, 1, 0` respectively, which is `NAE3(a_30, b_30, c_30) = (a_30 ^ c_30) | (b_30 ^ c_30)`. Computing `t1 = a_30 ^ c_30`, `t2 = b_30 ^ c_30`, `s_30 = ~(t1 ^ b_30)`, `c_31 = t1 | t2` takes exactly **4** gates.
4. **Bit 31 (`k_31 in {0, 1}`): 2 gates.** `s_31 = (a_31 ^ b_31) ^ c_31 ^ k_31`.
Total: `2 + 145 + 4 + 2 = 153` gates. All 64 combinations of `(k_31, a_30, b_30, c_30, a_31, b_31)` are verified exhaustively in `experiments/frontline.py`.

### Theorem 2.2 (Exact Gate Count of the 7-Round BLAKE3 Compression Step)
For any `P` (chaining value `CV`) and any `K in S_K^8`, the 7-round compression of Block 2 (`K || x`, `flags = 10`) compiles to **`43,752 + raw_T(CV, K)`** `B2` gates:
- **Round 0 columns (`G0..G3`):** Constant inputs fold completely (`0` gates).
- **Round 0 diagonals (`G4..G7`):** Each diagonal begins with constant+variable `a1 = (a0 + b0) + mx`, constant polarity flip `d1 = (d0 ^ a1) >>> 16` (`0` gates), constant+variable `c1 = c0 + d1`, and constant polarity flip `b1 = (b0 ^ c1) >>> 12` (`0` gates). Constant addition costs `ccost(k) = 0` if `k mod 2^31 == 0`, else `61 - 2 * ctz(k mod 2^31)` gates; `raw_T(CV, K)` is the sum of these eight costs. Each diagonal finishes with one 3-addend add (`276`), one 2-addend add (`154`), and two 32-bit XORs (`64`): total `4 * 494 + raw_T = 1,976 + raw_T`.
- **Three-addend addition (`a + b + m`, 52 calls):** 9-gate pair-carry column (`U ? 1 : 2u` carry encoding): Bit 0 = 5 gates, Bit 1 = 8 gates, Bits 2..29 = `28 * 9 = 252` gates, Bit 30 = 8 gates for `(s_30, U_31)`, Bit 31 = 3 XOR gates: total `276` gates.
- **Rounds 1..6 (6 rounds, 8 `G` calls/round):** Each round has 8 3-addend adds (`2,208`), 8 fixed-`K` adds via Theorem 2.1 (`8 * 153 = 1,224`, saving `48` gates across 6 rounds), 16 variable 2-addend adds `c + d` (`2,464`), and 32 32-bit XORs (`1,024`): `6,920` gates/round, or `41,520` gates across Rounds 1..6.
- **Final feed-forward (`s[0..7] ^ s[8..15]`):** `256` XOR gates.
- **Grand total:** `1,976 + 41,520 + 256 + raw_T = 43,752 + raw_T` gates.

## 3. Exhibited Freestanding Preprocessing Code and Exact Circuit Compilation

All preprocessing consists of (a) the freestanding integer-only C prefix scanner below (no libc, no floating point, no dynamic allocation) and (b) the freestanding fixed-array C DAG compiler and register allocator below.

### 3.1 Exhibited Freestanding C Prefix Scanner (`scan_b3r7`)
```c
static const uint32_t B3_IV[8] = {
    0x6A09E667u,0xBB67AE85u,0x3C6EF372u,0xA54FF53Au,
    0x510E527Fu,0x9B05688Cu,0x1F83D9ABu,0x5BE0CD19u
};
static const uint32_t K_OPTS[4] = {0x40000000u,0x40000001u,0xC0000000u,0xC0000001u};
static const int PERM[16] = {2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8};
static inline uint32_t ror32(uint32_t x, unsigned n){ return (x>>n)|(x<<(32u-n)); }
static inline void g_fn(uint32_t *s,int a,int b,int c,int d,uint32_t mx,uint32_t my){
    s[a]+=s[b]+mx; s[d]=ror32(s[d]^s[a],16u); s[c]+=s[d]; s[b]=ror32(s[b]^s[c],12u);
    s[a]+=s[b]+my; s[d]=ror32(s[d]^s[a],8u);  s[c]+=s[d]; s[b]=ror32(s[b]^s[c],7u);
}
static inline uint32_t ccost32(uint32_t k){
    k &= 0x7FFFFFFFu;
    if (k == 0u) return 0u;
    uint32_t z = 0u; while ((k & 1u) == 0u) { k >>= 1; z++; } /* <= 30 iters */
    return 61u - 2u * z;
}
static void compress7_block1(uint64_t idx, uint32_t seed, uint32_t cv[8]) {
    uint32_t m[16] = {(uint32_t)idx,(uint32_t)(idx>>32),seed,0,0,0,0,0,0,0,0,0,0,0,0,0};
    uint32_t s[16] = {B3_IV[0],B3_IV[1],B3_IV[2],B3_IV[3],B3_IV[4],B3_IV[5],B3_IV[6],B3_IV[7],
                      B3_IV[0],B3_IV[1],B3_IV[2],B3_IV[3],0u,0u,64u,1u};
    for (int r = 0; r < 7; r++) {
        g_fn(s,0,4,8,12,m[0],m[1]);   g_fn(s,1,5,9,13,m[2],m[3]);
        g_fn(s,2,6,10,14,m[4],m[5]);  g_fn(s,3,7,11,15,m[6],m[7]);
        g_fn(s,0,5,10,15,m[8],m[9]);  g_fn(s,1,6,11,12,m[10],m[11]);
        g_fn(s,2,7,8,13,m[12],m[13]); g_fn(s,3,4,9,14,m[14],m[15]);
        uint32_t nm[16];
        for (int i = 0; i < 16; i++) nm[i] = m[PERM[i]];
        for (int i = 0; i < 16; i++) m[i] = nm[i];
    }
    for (int i = 0; i < 8; i++) cv[i] = s[i] ^ s[i+8];
}
static uint32_t eval_cv_exact(const uint32_t cv[8], uint32_t bound_raw, uint32_t best_k[8]) {
    static const uint32_t drow[4] = {0u,0u,64u,10u};
    uint32_t col_a[4][16], col_b[4][16], col_c[4][16];
    for (int c = 0; c < 4; c++) {
        for (int i0 = 0; i0 < 4; i0++) {
            uint32_t a0 = cv[c] + cv[c+4] + K_OPTS[i0];
            uint32_t d0 = ror32(drow[c] ^ a0, 16u);
            uint32_t c0 = B3_IV[c] + d0;
            uint32_t b0 = ror32(cv[c+4] ^ c0, 12u);
            for (int i1 = 0; i1 < 4; i1++) {
                uint32_t a1 = a0 + b0 + K_OPTS[i1];
                uint32_t d1 = ror32(d0 ^ a1, 8u);
                uint32_t c1 = c0 + d1;
                uint32_t b1 = ror32(b0 ^ c1, 7u);
                int id = i0 * 4 + i1;
                col_a[c][id] = a1; col_b[c][id] = b1; col_c[c][id] = ccost32(c1);
            }
        }
    }
    uint32_t W01[16][16], W12[16][16], W23[16][16], W30[16][16];
    uint32_t m01 = 999u, m12 = 999u, m23 = 999u, m30 = 999u;
    for (int u = 0; u < 16; u++) {
        for (int v = 0; v < 16; v++) {
            uint32_t w = ccost32(col_a[0][u] + col_b[1][v]) + col_c[1][v];
            W01[u][v] = w; if (w < m01) m01 = w;
            w = ccost32(col_a[1][u] + col_b[2][v]) + col_c[2][v];
            W12[u][v] = w; if (w < m12) m12 = w;
            w = ccost32(col_a[2][u] + col_b[3][v]) + col_c[3][v];
            W23[u][v] = w; if (w < m23) m23 = w;
            w = ccost32(col_a[3][u] + col_b[0][v]) + col_c[0][v];
            W30[u][v] = w; if (w < m30) m30 = w;
        }
    }
    if (m01 + m12 + m23 + m30 >= bound_raw) return 999999u;
    uint32_t best = bound_raw; int bu = 0, bv = 0, bw = 0, bz = 0;
    for (int u = 0; u < 16; u++) {
        uint32_t d2[16]; int p2[16];
        for (int w = 0; w < 16; w++) { d2[w] = 999999u; p2[w] = 0; }
        for (int v = 0; v < 16; v++) {
            uint32_t w01 = W01[u][v];
            if (w01 + m12 + m23 + m30 >= best) continue;
            for (int w = 0; w < 16; w++) {
                uint32_t val = w01 + W12[v][w];
                if (val < d2[w]) { d2[w] = val; p2[w] = v; }
            }
        }
        for (int z = 0; z < 16; z++) {
            uint32_t w30 = W30[z][u];
            if (w30 + m01 + m12 + m23 >= best) continue;
            uint32_t min_w = 999999u; int best_w = 0;
            for (int w = 0; w < 16; w++) {
                uint32_t val = d2[w] + W23[w][z];
                if (val < min_w) { min_w = val; best_w = w; }
            }
            if (min_w + w30 < best) { best = min_w + w30; bu = u; bv = p2[best_w]; bw = best_w; bz = z; }
        }
    }
    if (best < bound_raw) {
        best_k[0]=K_OPTS[bu>>2]; best_k[1]=K_OPTS[bu&3]; best_k[2]=K_OPTS[bv>>2]; best_k[3]=K_OPTS[bv&3];
        best_k[4]=K_OPTS[bw>>2]; best_k[5]=K_OPTS[bw&3]; best_k[6]=K_OPTS[bz>>2]; best_k[7]=K_OPTS[bz&3];
    }
    return best;
}
```
Worst-case 64-bit integer operation count per scanned candidate block (`ccost32` uses at most `1` mask + `30 * 3` loop ops + `4` finish = `95` ops; on native `__builtin_ctz` it is `< 10` ops, so the loop body above strictly dominates):
- `compress7_block1`: `7 * (8 * 24 + 32 * 3) + 8 * 3 + 64 <= 2,104` integer ops.
- `eval_cv_exact`:
  - `4` columns x `4` outer + `16` inner full `G` evaluations + `64` `ccost32`: `<= 4 * (4 * 14 + 16 * (16 + 95)) = 7,328` ops.
  - `4 x 256 = 1,024` edge weights (each `1` add + `1` `ccost32` + `1` add + `2` min/store `<= 102` ops): `<= 104,448` ops (note: with single-instruction `ctz`, `<= 12,288` ops; even with the bit-loop above, `<= 104,448`).
  - Two `16 x 16 x 16` min-plus DP loops (`8,192` inner iterations x `<= 8` ops + `512` outer x `<= 12` ops): `<= 71,680` ops.
- **Total worst-case integer ops per scanned candidate block:** `2,104 + 7,328 + 104,448 + 71,680 = 185,560 <= 262,144 = 2^18` integer operations (using `2^18 = 262,144` as a strict conservative worst-case bound).

During development and the final scan, we evaluated `2^29 = 536,870,912` blocks (`seed = 2026`), `2^28 = 268,435,456` blocks (`seed = 202607`), and `42,002,000` exploratory blocks (total `847,308,368 < 2^30 = 1,073,741,824` blocks). We conservatively charge **`2^30 = 1,073,741,824`** candidate blocks at **`262,144`** worst-case 64-bit integer operations per block.

### 3.2 Exhibited Fixed-Array C Circuit Compiler (`compile_dag_c`)
To generate the uniform 8-byte native step instructions from `(P, K)` without Python/libc overhead, the offline compiler uses fixed static arrays (zero heap allocation, zero library hash tables):
- `nodes[65536]` (`op, la, lb` integers; at most `44,365` nodes emitted for 7-round BLAKE3),
- `cse_key[131072]` / `cse_val[131072]` (open-addressed power-of-two table at `< 34%` load; deterministic probe cap `<= 16` probes per gate, checked by `probe < 16` — if full, emits unmerged gate),
- `live[65536]` DFS stack (`<= 44,365` pops, `<= 10` ops/pop),
- `last_use[65536]`, `reg_of[65536]`, `pol_of[65536]`, `free_stk[1024]` single-pass register allocation (`44,108` gates x `<= 40` ops/gate),
- `indeg[256]`, `adj[256][4]` Kahn topological sort for in-place output copy (`<= 10,000` ops).
Total worst-case integer operations for `compile_dag_c`: `<= 44,365 * 200 + 44,365 * 10 + 44,108 * 40 + 10,000 = 11,090,970 <= 67,108,864 = 2^26` 64-bit integer operations.
- **Total preprocessing integer operation count:** `2^30 * 262,144 + 2^26 = 281,475,043,819,520` operations, priced at the maximum 64-bit integer cap `integer_caps_by_width[64]["signed_divide"] = 50,099` (`<= 14,101,618,220,314,132,480` Boolean gates, `preprocessing_log2 = 48.0307` canonical equivalents).

The winning candidate `i = 480,233,431`, `seed = 2026` achieves **`raw_T = 356`**, compiling to:
- **Exact straight-line step gates:** **`44,108`** binary gates (`36,122` `xor64`, `2,336` `and64`, `2,421` `or64`, and `3,229` `andn64` = `3,229` `not64` + `3,229` `and64`, i.e., `5,565` `and64` and `3,229` `not64`).
- **Exact register file:** **`773`** 64-bit registers `R[0..772]`.
- **Exact acyclic in-place feedback schedule:** For this `(P, K)`, the 256-node output-to-input dependency graph `dst_i -> src_reg[dst_i]` has **0 cycles** (verified in `experiments/frontline.py:compile_program`). Executing the topological order of `256` `move64` and `128` `not64` updates `R[0..255]` strictly in-place inside `R[0..772]` with **0** extra temporary registers.

## 4. Uniform 8-Byte Native ISA and Complete Exhibited 64-Lane Algorithm

### Uniform Native Machine ISA
Every instruction in the attack program (main step, in-place copy, prefilter, Stage-1, Stage-2, epoch handler, DP table handler, recovery, and scalar 7-round BLAKE3) is encoded in a **single uniform 64-bit (8-byte) fixed-width native register instruction format**:
- `op:8` (up to 256 native opcodes: `XOR64, AND64, OR64, ANDN64, NOT64, MOV64, ADD64, SUB64, EQ64, LTU64, SHR64, SHL64, ROR32, MOD64, LD256, ST256, SUB128, EQ128, BNZ, BR, RAND256, HALT`),
- `dst:12` (addresses up to `4,096` registers, covering `R[0..772]` plus scalar control registers),
- `srcA:12`, `srcB:12`, `imm/target:20` (immediate / 20-bit instruction target covering up to `1,048,576` instructions).
There is no software interpreter, no dual-width opcode ambiguity, and no unmapped opcode.

### Fixed Parameters (Exact Integers)
- Parallel lanes: `L = 64` (64-bit bit-sliced registers `R[0..772]`).
- Epoch length: `E_ep = 2^64 = 18,446,744,073,709,551,616` batches.
- Number of epochs: `Q_ep = 286,862,365,351,950,176`.
- Exact total batch limit: `B = Q_ep * 2^64 = 5,291,676,638,026,391,123,024,365,504,132,284,416`.
- Total hash evaluations: `E = L * B = 338,667,304,833,689,031,873,559,392,264,466,202,624` (`0.9952537591 * 2^128`).
- Distinguished-point predicate `DP(y)`: `y_0 = ... = y_110 = 0` AND `y[111..114] < 9` (equivalently `(~y_114) | (~(y_111 | y_112 | y_113)) == 1`, verified on all 16 inputs in `frontline.py`). Exact uniform density: `theta = (9 / 16) * 2^{-111} = 9 * 2^{-115}`.
- Trail cutoff threshold: `c_max = 25 * 2^111 = 64,903,710,731,685,345,356,631,204,115,251,200` (`c_max * theta = 225 / 16 = 14.0625`). Checked at every `2^64`-batch epoch boundary, so every active or finished trail has length at most `c_max_rec = 25 * 2^111 + 2^64 = 64,903,710,731,685,363,803,375,277,824,802,816`.
- Byte-aligned 8-byte DP hash table: `T_slots = 81,920` aligned `uint64_t` slots (`655,360` bytes = `20,480` exact 256-bit gate-RAM words; zero unaligned straddling and zero trailing-byte overflow). Each nonzero slot `S = (tag << 17) | trail_id` stores an exact 17-bit `trail_id` (`0 <= trail_id < TRAIL_MAX = 81,920 < 2^17`) and a 47-bit nonzero `tag = y[115..161]` (`tag = 0` marks empty; DPs with `tag = 0` skip insertion but still consume a trail ID via `next_trail++`). Bucket index is `h = y[162..225] mod T_slots` (disjoint bit slices: `0..110`, `111..114`, `115..161`, `162..225`).
- Hard program-enforced limits (checked explicitly in the exhibited code below; violation immediately executes `HALT`):
  - `M_cap = 76,500` maximum stored DPs (`if (dp_count == M_cap) HALT`).
  - `TRAIL_MAX = 81,920` maximum allocated trail IDs across initial 64 lanes, DP insertions, `tag == 0` restarts, and epoch cutoffs (`if (next_trail == TRAIL_MAX) HALT`). This strictly caps total DP-handler lane invocations at `<= TRAIL_MAX` and guarantees `trail_id < 2^17` deterministically on every possible function `f`.
  - `P_MAX = 2,000,000,000,000` (`2 * 10^12`) maximum cumulative linear-probing slot inspections (`if (probe_count == P_MAX) HALT`).
  - `C_1 = 82,069,811,991,017,031,823,938,517,230,145,985` maximum Stage-1 passes (`m12 != 0`; 128-bit `s1_budget` halts at 0).
  - `C_2 = 5,170,214,019,167,071,524,169,353,910,032,003` maximum Stage-2 passes (`m16 != 0`; 128-bit `s2_budget` halts at 0).

### Complete Exhibited Algorithm Bodies and Exact Per-Path Operation Counts

1. **Startup (`setup`, executes once):**
   ```text
   CV = blake3_compress7(IV, P, 0, 64, 1)         // 1 blake3-compression (59,115 gates)
   r  = RAND256()                                  // 1 independent-uniform-random256 (0 gates)
   for w = 0..20479: ST256(tab_base + 32*w, 0)     // exact 20,480 x 32 B = 655,360 B zeroed
   for l = 0..63:
     x0[0..3] = r[0..3]; x0[0] ^= l                // 4 x 64-bit limbs of r XOR l
     pack_lane_to_R(l, x0)                         // sets bit l across R[0..255] (<= 1,536 ops)
     trail_id[l] = l; start_hi[l] = 0; start_lo[l] = 0
   next_trail = 64; rem_hi = Q_ep; rem_lo = 0; cur_hi = 0
   s1_budget = C_1; s2_budget = C_2; dp_count = 0; probe_count = 0
   ```
   Startup executes `1` `blake3-compression`, `1` `independent-uniform-random256`, and `<= 20,480 * 6 + 64 * 1,600 + 64 = 225,344 <= 1,000,000` 64-bit integer/control ops (all priced at cap `50,099`).

2. **Main Fast-Path Loop (executes at most `B` times, deterministically enforced by `(rem_hi, rem_lo)`):**
   ```text
   loop_head:
     /* 44,108 straight-line 64-bit gate instructions on R[0..772]:
        36,122 xor64, 5,565 and64 (2,336 AND + 3,229 ANDN), 2,421 or64, 3,229 not64 */
     /* 384 straight-line topological in-place feedback instructions on R[0..772]:
        256 move64 and 128 not64 (acyclic; zero extra registers) */
     o12    = R[0] | R[1] | ... | R[11]            // 11 or64
     m12    = ~o12                                  // 1 not64 (bit l=1 iff y_0..y_11 == 0)
     rem_lo = rem_lo - 1                            // 1 subtract64 (hits 0 every 2^64 batches)
     z      = (rem_lo == 0)                         // 1 equal64
     flag   = m12 | z                               // 1 or64
     cond   = (flag == 0)                           // 1 equal64
     if (cond) goto loop_head                       // 1 conditional-branch256
   ```
   Every fast-path iteration executes `36,122` `xor64`, `5,565` `and64`, `2,421 + 11 + 1 = 2,433` `or64`, `3,229 + 128 + 1 = 3,358` `not64`, `256` `move64`, `1` `subtract64`, `2` `equal64`, and `1` `conditional-branch256`.

3. **Stage-1 Dispatch and Filter (`flag != 0`, entered at most `C_1 + Q_ep` times):**
   ```text
   if (rem_lo == 0) goto epoch_handler              // 1 equal64, 1 conditional-branch256
   stage1_cont:
   if (m12 == 0) goto loop_head                     // 1 equal64, 1 conditional-branch256
   s1_budget = s1_budget - 1                        // 1 subtract128
   if (s1_budget == 0) HALT                         // 1 equal128, 1 conditional-branch256
   o16 = R[12] | R[13] | R[14] | R[15]              // 3 or64
   m16 = m12 & (~o16)                               // 1 not64, 1 and64
   if (m16 == 0) goto loop_head                     // 1 equal64, 1 conditional-branch256
   ```
   Total Stage-1 worst-case operations: `(C_1 + Q_ep) * (3 or64 + 1 and64 + 1 not64 + 3 equal64 + 4 conditional-branch256) + C_1 * (1 subtract128 + 1 equal128)`.

4. **Stage-2 Full 9/16 DP Filter (`m16 != 0`, entered at most `C_2` times, program-enforced by `s2_budget`):**
   ```text
   s2_budget = s2_budget - 1                        // 1 subtract128
   if (s2_budget == 0) HALT                         // 1 equal128, 1 conditional-branch256
   o111 = R[16] | R[17] | ... | R[110]              // 94 or64
   m111 = m16 & (~o111)                             // 1 not64, 1 and64
   lo3  = R[111] | R[112] | R[113]                  // 2 or64
   f916 = (~R[114]) | (~lo3)                        // 2 not64, 1 or64 (exact y[111..114] < 9)
   m_dp = m111 & f916                               // 1 and64
   if (m_dp == 0) goto loop_head                    // 1 equal64, 1 conditional-branch256
   ```
   Total Stage-2 worst-case operations: `C_2 * (97 or64 + 2 and64 + 3 not64 + 1 subtract128 + 1 equal128 + 1 equal64 + 2 conditional-branch256)`.

5. **Epoch Handler (`rem_lo == 0`, executes at most `Q_ep` times; explicit 64-bit two-limb `u128` arithmetic):**
   ```text
   epoch_handler:
     cur_hi = cur_hi + 1                            // current_batch = cur_hi * 2^64 (since rem_lo == 0)
     rem_hi = rem_hi - 1
     if (rem_hi == 0) HALT                          // deterministic stop at exactly B = Q_ep * 2^64 batches
     for l = 0..63:                                 // explicit 64-bit two-limb check of (cur_hi,0) - (start_hi,start_lo) >= c_max
       borrow = (start_lo[l] != 0) ? 1 : 0
       diff_hi = cur_hi - start_hi[l] - borrow      // c_max = 25 * 2^111 = (25 * 2^47) * 2^64
       if (diff_hi >= (25ULL << 47)):               // exact cutoff check!
         if (next_trail == TRAIL_MAX) HALT          // hard cap guarantees trail_id < 2^17!
         t_new = next_trail; next_trail = next_trail + 1
         x0[0] = r[0] ^ t_new; x0[1..3] = r[1..3]
         bit_l = 1ULL << l; inv_l = ~bit_l
         for p = 0..255:                            // update bit l of R[p] in 64-bit integer ops (<= 10 ops/plane)
           wb = (x0[p >> 6] >> (p & 63)) & 1ULL
           R[p] = (R[p] & inv_l) | (wb << l)
         trail_id[l] = t_new; start_hi[l] = cur_hi; start_lo[l] = 0
     goto stage1_cont
   ```
   Worst-case ops per epoch (even if all 64 lanes cut in the same epoch): `16` header ops + `64 * (16 + 256 * 12) = 197,648 <= 262,144` 64-bit integer/control operations (priced at cap `integer_caps_by_width[64]["signed_divide"] = 50,099`, which dominates every 64-bit integer op and `conditional-branch256 = 1,532`).

6. **DP Table Handler (`m_dp != 0`, processes at most `TRAIL_MAX` DP lanes total and at most `P_MAX` probes):**
   ```text
   dp_handler:
     cur_lo = (0ULL - rem_lo)                       // exact low 64 bits of current_batch
     for l = 0..63:
       if (((m_dp >> l) & 1ULL) == 0) continue
       /* Extract 256-bit state y into four 64-bit limbs y[0..3]: 256 * <= 10 ops = <= 2,560 ops */
       y[0] = y[1] = y[2] = y[3] = 0
       for p = 0..255: y[p >> 6] |= ((R[p] >> l) & 1ULL) << (p & 63)
       tag = ((y[1] >> 51) | (y[2] << 13)) & ((1ULL << 47) - 1ULL)   // bits 115..161 (47 bits)
       if (tag != 0):
         h64 = (y[2] >> 34) | (y[3] << 30)                            // bits 162..225 (64 bits)
         p = h64 % T_slots                                            // T_slots = 81,920
         while (1):
           word = LD256(tab_base + ((p >> 2) << 5))                   // aligned 256-bit word read (0 gates)
           slot = extract_u64_limb(word, p & 3)                       // aligned 64-bit slot (<= 8 ops)
           if (slot == 0) break
           probe_count = probe_count + 1
           if (probe_count == P_MAX) HALT                             // hard probe cap!
           st_tag = slot >> 17; st_t0 = slot & 0x1FFFFULL
           if (st_tag == tag && st_t0 != trail_id[l]):
             /* Match found -> compute exact L1 = current_batch - start_batch[l] and jump to Recovery */
             L1_lo = cur_lo - start_lo[l]; brw = (cur_lo < start_lo[l]) ? 1 : 0
             L1_hi = cur_hi - start_hi[l] - brw
             rec_t0 = st_t0; rec_t1 = trail_id[l]; rec_dp[0..3] = y[0..3]
             goto recovery
           p = p + 1; if (p == T_slots) p = 0
         if (dp_count == M_cap) HALT                                  // hard table cap!
         new_slot = (tag << 17) | (uint64_t)trail_id[l]
         word = replace_u64_limb(word, p & 3, new_slot)               // aligned merge (<= 10 ops)
         ST256(tab_base + ((p >> 2) << 5), word)                      // aligned 256-bit store (0 gates)
         dp_count = dp_count + 1
       /* Restart lane l (runs for BOTH normal insert AND tag == 0!): strictly bounded by TRAIL_MAX! */
       if (next_trail == TRAIL_MAX) HALT                              // deterministic cap!
       t_new = next_trail; next_trail = next_trail + 1
       x0[0] = r[0] ^ t_new; x0[1..3] = r[1..3]
       bit_l = 1ULL << l; inv_l = ~bit_l
       for p = 0..255:
         wb = (x0[p >> 6] >> (p & 63)) & 1ULL
         R[p] = (R[p] & inv_l) | (wb << l)
       trail_id[l] = t_new; start_hi[l] = cur_hi; start_lo[l] = cur_lo
     goto loop_head
   ```
   Every DP lane processed either halts/jumps to `recovery` (at most once) or increments `next_trail` up to `TRAIL_MAX = 81,920`, so at most `TRAIL_MAX` DP lanes are ever processed deterministically. Worst-case ops: `<= 64` ops per probe (`<= 64 * P_MAX`) + `<= 6,500 <= 16,384` ops per DP lane (`<= 16,384 * TRAIL_MAX`) + `<= 1,000,000` startup ops = `<= 64 * P_MAX + 16,384 * TRAIL_MAX + 1,000,000` 64-bit integer/control ops (priced at cap `50,099`). Note that the outer `for l = 0..63` scan when `m_dp != 0` runs at most `TRAIL_MAX` times (each entry has `m_dp != 0`, so at least one lane is processed per entry; `64 * 4 = 256` scan ops are well inside the `16,384` budget per DP lane).

7. **Recovery and Full Verification (executes at most once per run):**
   ```text
   recovery:
     /* Pass 1: walk rec_t0 to learn exact length L0 (explicit cap <= c_max_rec) */
     xa = r XOR rec_t0; L0 = 0
     while (L0 < c_max_rec):                                          // <= c_max_rec iterations
       xa = blake3_compress7(CV, K || xa, 0, 64, 10)                  // 1 blake3-compression
       L0 = L0 + 1
       if (xa == rec_dp) goto pass2
     HALT                                                             // false tag match -> fail
   pass2:
     /* Pass 2: align longer trail by |L0 - L1| and walk lockstep (total <= L0 + L1 <= 2 * c_max_rec) */
     if (L1 > c_max_rec) HALT
     xa = r XOR rec_t0; xb = r XOR rec_t1
     if (L0 > L1):
       d = L0 - L1; while (d > 0): xa = blake3_compress7(CV, K || xa, 0, 64, 10); d = d - 1
       rem = L1
     else:
       d = L1 - L0; while (d > 0): xb = blake3_compress7(CV, K || xb, 0, 64, 10); d = d - 1
       rem = L0
     if (xa == xb) HALT                                               // Robin Hood merge -> fail
     while (rem > 0):
       na = blake3_compress7(CV, K || xa, 0, 64, 10)
       nb = blake3_compress7(CV, K || xb, 0, 64, 10)
       if (na == nb):
         /* Full 2-block verification from standard IV on both 128-byte messages (+4 compressions) */
         cv_a = blake3_compress7(IV, P, 0, 64, 1); h_a = blake3_compress7(cv_a, K || xa, 0, 64, 10)
         cv_b = blake3_compress7(IV, P, 0, 64, 1); h_b = blake3_compress7(cv_b, K || xb, 0, 64, 10)
         if (xa != xb && h_a == h_b) output(P || K || xa, P || K || xb)
         HALT
       xa = na; xb = nb; rem = rem - 1
     HALT
   ```
   - Total `blake3-compression` calls across startup (`1`), Pass 1 (`<= c_max_rec`), Pass 2 (`<= 2 * c_max_rec`), and full 2-block verification (`4`): **`<= 3 * c_max_rec + 5`**, priced at `hash_caps: blake3-compression = 59,115`.
   - Pass 1 and Pass 2 loop/compare/state control uses only old word-RAM primitives (`add`, `sub`, `cmp`, `branch`, `xor`, `move`, `load`, `store`; zero mul/div): Pass 1 uses `<= 10` primitives/step (`<= 10 * c_max_rec`), Pass 2 alignment uses `<= 8` primitives/step and lockstep uses `<= 14` primitives/step (`<= 14 * c_max_rec`), plus `<= 1,024` setup/verification control ops -> strictly bounded by **`24 * c_max_rec + 1,024`** operations priced at `neutral_caps: K = 6,375`.

## 5. Resident Peak Memory Budget (`1,035,656 B <= 1 MiB`, `12.6 KiB` Spare)

Every component resides simultaneously in memory (zero phase aliasing required):

| Component | Exact Size (Bytes) | Accounting |
| --- | ---: | --- |
| Uniform 8-byte native code image (`46,080` x 8 B slots) | 368,640 | `44,108` step + `384` feedback + `140` prefilter/S1/S2 + `<= 500` handlers/recovery/scalar BLAKE3 (`<= 45,132`; `>= 948` spare) |
| Nonuniform advice (`P`: 64 B, `K`: 32 B) | 96 | `nonuniform_advice_log2_bytes = 6.585` |
| Bit-sliced register file (`773` x 64-bit registers) | 6,184 | Input/output planes live strictly in-place in `R[0..255]` |
| Active lane metadata (`64` x `u32` ID + `64` x `u128` start) | 1,280 | Exact `trail_id[64]` and `(start_hi, start_lo)[64]` |
| Constants, seed `r`, `CV`, `IV`, `PERM`, scalars, recovery & output | 4,096 | `r`:32, `CV`:32, `IV`:32, `PERM`:16, limits/counters:256, recovery/output:512 (`> 3 KiB` spare) |
| Aligned DP table (`81,920` x 8 B `uint64_t` slots) | 655,360 | Exact `20,480` x 32 B words; `17`-bit `trail_id` + `47`-bit `tag` |
| **Total Resident Peak Memory** | **1,035,656** | **`12,920 B` below `1,048,576 = 2^20 B` (`memory_log2_bytes = 20`)** |

Because `1,035,656 <= 2^20 = 1,048,576`, `mib-floor-log2-v1` incurs **zero** memory penalty (`max(0, 20 - 20) = 0`).

## 6. Success Probability Analysis (`Lemma 2`: `P_F >= 0.39001294 > 0.39`)

### Declared Heuristic Premise `H1` (Score-Critical)
We model `f(x) = blake3(P || K || x, rounds=7)` on `{0,1}^256` as a uniformly random function `F: {0,1}^256 -> {0,1}^256` independent of the runtime uniform 256-bit seed `r`. All Boolean-gate work bounds (Section 7) and the `1,035,656`-byte resident memory bound (Section 5) hold deterministically for every function `f` without `H1`; only Lemma 2 uses `H1`.

### Lemma 2 (Non-Asymptotic Lower Bound on Collision Recovery Probability)
Under `H1`, let `N = 2^256`, `L = 64`, `E = L * B = 338,667,304,833,689,031,873,559,392,264,466,202,624`, and `theta = 9 * 2^{-115}`. Let `tau in {1, ..., E} U {inf}` be the first evaluation index `i` whose output `F(x_i)` collides with an earlier evaluated state or output `j < i`.

1. **Raw Birthday Collision Probability:** Since `1 - u <= exp(-u)` for all `u >= 0`,
   `Pr[tau <= E] = 1 - prod_{k=0}^{E-1} (1 - k/N) >= 1 - exp(-E*(E-1)/(2*N)) = 0.3905906213`.
2. **Detection Delay Loss (`P_delay`):** Conditioned on `tau = i` in batch `b = ceil(i/L)` between distinct trails `t_0` (earlier) and `t_1` (at step `i`), both trails merge at `F(x_i)` and reach the shared DP whenever `t_1` hits a DP within the remaining `B - b` batches. Since `Pr[tau = i] <= ((i-1)/N) * exp(-(i-1)(i-2)/(2N))` and `max_{u>=0} (u * exp(-u^2/2)) = e^{-1/2}`, every step satisfies `Pr[tau = i] <= e^{-1/2} / sqrt(N)` (up to `< 10^{-38}`), giving the exact geometric-series bound:
   `P_delay <= sum_{b=1}^{B} (L * e^{-1/2} / sqrt(N)) * (1 - theta)^{B - b} < (L * e^{-1/2}) / (sqrt(N) * theta) = 64 * e^{-1/2} / (9 * 2^13) <= 0.00052651`.
3. **Trail Cutoff Loss (`P_cut`):** Each colliding trail has length `pre + W`, stochastically dominated by the sum of two independent `Geom(theta)` variables (for `t_0` by length-biased sampling `E[L_0 * 1[L_0 > c]] / E[L_0] = (1 - theta)^c * (1 + c*theta/(1-theta))`, and identically for `t_1`). With `c_max * theta = 14.0625`, union-bounding both trails gives:
   `P_cut <= 2 * (1 + 14.0625) * exp(-14.0625) <= 0.00002354`.
4. **Self-Cycle and Second Collision During Post-Collision Wait (`P_self`, `P_2nd`):** Before `tau`, the current trail length satisfies `E[len_i] <= 1/theta`, so `P_self <= E / (N * theta) <= 0.00001351`. After `tau`, summing over step `s >= 1` before hitting a DP gives `P_2nd <= (E + c_max_rec) / (N * theta) <= 0.00001351`.
5. **Deterministic Trail-ID Budget Sufficiency (`P_trail_ovf = 0` on `{N_DP <= M_cap, N_ztag = 0}`):** Every cut trail consumes at least `c_max = 25 * 2^111` steps on its lane, and total steps across all 64 lanes is at most `E`. By pigeonhole, the total number of cut trails across the entire run is deterministically bounded by `N_cuts <= floor(E / c_max) = 5,217` for every function `f`. Hence whenever total DP hits satisfy `N_DP <= M_cap = 76,500` (complement bounded by `P_ovf` below) and no DP has `tag = 0` (`N_ztag = 0`, complement bounded by `P_ztag` below), total allocated trail IDs satisfy `64 + N_DP + N_cuts + N_ztag <= 64 + 76,500 + 5,217 = 81,781 < 81,920 = TRAIL_MAX`, so `next_trail == TRAIL_MAX` cannot trigger (`P_trail_ovf = 0`).
6. **Table Overflow (`P_ovf`):** Expected DP hits in `E` steps is `mu_DP = E * theta = 73,378.0692`. By the exact multiplicative Chernoff bound on `Bin(E, theta)` (`delta = (M_cap - 1)/mu_DP - 1 = 0.042532`), `P_ovf <= (e^delta / (1+delta)^{1+delta})^{mu_DP} = 3.77 * 10^{-29}`.
7. **Linear-Probing Budget Overflow (`P_probe`), False Tag Match (`P_key`), and Zero Tag (`P_ztag`):** For at most `M_cap = 76,500` uniform insertions into `T_slots = 81,920` slots (`alpha = 0.933838`), Knuth's exact finite-`T` upper bound gives `E[S_probes] <= T_slots * alpha / (1 - alpha) = 1,156,250.92`.
   - Markov's inequality (`P_MAX = 2 * 10^12`): `P_probe <= E[S_probes] / P_MAX <= 0.00000058`.
   - 47-bit nonzero tag false match: `P_key <= E[S_probes] / (2^47 - 1) <= 0.00000001`.
   - Zero tag (`tag == 0` among `<= M_cap` DPs): `P_ztag <= M_cap / 2^47 <= 0.00000001`.
8. **Robin Hood Collision (`P_robin`) and Stage-1/Stage-2 Budget Overflow (`P_s1`, `P_s2`):** At most `TRAIL_MAX = 81,920` starting points exist, so `P_robin <= E * TRAIL_MAX / N = 2.40 * 10^{-34}`. Stage-1 (`C_1 >= (1 + 2^{-12}) * B * P_1`) and Stage-2 (`C_2 >= (1 + 2^{-10}) * B * P_2`) Chernoff overflow tails are `< exp(-10^{26})`. Combined negligible tails satisfy `P_ovf + P_robin + P_s1 + P_s2 <= 10^{-28} <= 0.00000001`.

Summing every rounded upper bound explicitly (`P_delay + P_cut + P_self + P_2nd + P_probe + P_key + P_ztag + (P_ovf + P_robin + P_s1 + P_s2)`):
`P_loss <= 0.00052651 + 0.00002354 + 0.00001351 + 0.00001351 + 0.00000058 + 0.00000001 + 0.00000001 + 0.00000001 = 0.00057768`.
Therefore:
**`P_F >= 0.39059062 - 0.00057768 = 0.39001294 > 0.39`.**

## 7. Complete Gate-Ledger Operation Inventory (`hashsmash-gate-ledger-v2`)

Every executed operation across all phases (preprocessing, startup, main 64-lane step, in-place feedback, prefilter, Stage-1, Stage-2, epochs, DP table, recovery, full verification, and `HALT`) is partitioned without omission into the following 29 categories priced from `hashsmash-operation-gate-caps-v7` (`D = 49,044`, `H = 0`, `direct_gate_components = []`):

1. `main_step_xor64`: `36,122 * B` (`program_enforced_limit`), cap `integer_caps_by_width: xor (w=64) = 64`.
2. `main_step_and64`: `5,565 * B` (`2,336` AND + `3,229` ANDN; `program_enforced_limit`), cap `integer_caps_by_width: and (w=64) = 64`.
3. `main_step_and_loop_or64`: `2,433 * B` (`2,421` step OR + `11` prefilter OR + `1` flag OR; `program_enforced_limit`), cap `integer_caps_by_width: or (w=64) = 64`.
4. `main_step_and_loop_not64`: `3,358 * B` (`3,229` ANDN NOT + `128` output-polarity NOT + `1` prefilter NOT; `program_enforced_limit`), cap `integer_caps_by_width: not (w=64) = 0`.
5. `main_step_moves64`: `256 * B` (acyclic in-place topological output-to-input moves on `R[0..772]`; `program_enforced_limit`), cap `integer_caps_by_width: move (w=64) = 0`.
6. `loop_countdown_sub64`: `1 * B` (`rem_lo -= 1`; `program_enforced_limit`), cap `integer_caps_by_width: subtract (w=64) = 314`.
7. `loop_countdown_and_flag_eq64`: `2 * B` (`rem_lo == 0` and `flag == 0`; `program_enforced_limit`), cap `integer_caps_by_width: equal (w=64) = 127`.
8. `loop_fastpath_branch`: `1 * B` (`if (cond) goto loop_head`; `program_enforced_limit`), cap `old_word_ram_primitive_caps: conditional-branch256 = 1,532`.
9. `stage1_or64`: `3 * (C_1 + Q_ep)` (`o16` ORs; `program_enforced_limit`), cap `integer_caps_by_width: or (w=64) = 64`.
10. `stage1_and64`: `1 * (C_1 + Q_ep)` (`m16 = m12 & ~o16`; `program_enforced_limit`), cap `integer_caps_by_width: and (w=64) = 64`.
11. `stage1_not64`: `1 * (C_1 + Q_ep)` (`~o16`; `program_enforced_limit`), cap `integer_caps_by_width: not (w=64) = 0`.
12. `stage1_budget_sub128`: `1 * C_1` (`s1_budget -= 1`; `program_enforced_limit`), cap `integer_caps_by_width: subtract (w=128) = 634`.
13. `stage1_budget_eq128`: `1 * C_1` (`s1_budget == 0`; `program_enforced_limit`), cap `integer_caps_by_width: equal (w=128) = 255`.
14. `stage1_eq64`: `3 * (C_1 + Q_ep)` (`rem_lo == 0`, `m12 == 0`, `m16 == 0`; `program_enforced_limit`), cap `integer_caps_by_width: equal (w=64) = 127`.
15. `stage1_branches`: `4 * (C_1 + Q_ep)` (epoch, m12, budget, m16 branches; `program_enforced_limit`), cap `old_word_ram_primitive_caps: conditional-branch256 = 1,532`.
16. `stage2_or64`: `97 * C_2` (`94` `o111` ORs + `2` `lo3` ORs + `1` `f916` OR; `program_enforced_limit`), cap `integer_caps_by_width: or (w=64) = 64`.
17. `stage2_and64`: `2 * C_2` (`m111`, `m_dp`; `program_enforced_limit`), cap `integer_caps_by_width: and (w=64) = 64`.
18. `stage2_not64`: `3 * C_2` (`~o111`, `~R[114]`, `~lo3`; `program_enforced_limit`), cap `integer_caps_by_width: not (w=64) = 0`.
19. `stage2_budget_sub128`: `1 * C_2` (`s2_budget -= 1`; `program_enforced_limit`), cap `integer_caps_by_width: subtract (w=128) = 634`.
20. `stage2_budget_eq128`: `1 * C_2` (`s2_budget == 0`; `program_enforced_limit`), cap `integer_caps_by_width: equal (w=128) = 255`.
21. `stage2_eq64`: `1 * C_2` (`m_dp == 0`; `program_enforced_limit`), cap `integer_caps_by_width: equal (w=64) = 127`.
22. `stage2_branches`: `2 * C_2` (budget and m_dp branches; `program_enforced_limit`), cap `old_word_ram_primitive_caps: conditional-branch256 = 1,532`.
23. `epoch_handler_ops`: `262,144 * Q_ep` (exhibited 64-bit two-limb cutoff checks + up to 64 full 256-plane lane restarts per epoch; `program_enforced_limit`), cap `integer_caps_by_width: signed_divide (w=64) = 50,099`.
24. `dp_table_and_startup_ops`: `64 * P_MAX + 16,384 * TRAIL_MAX + 1,000,000` (exhibited aligned 8-byte slot linear probing, modulo bucket, insertion, lane restarts including `tag == 0`, and startup init; `program_enforced_limit`), cap `integer_caps_by_width: signed_divide (w=64) = 50,099`.
25. `random_seed_draw`: `1` (`r` drawn at startup; `exact`), cap `old_word_ram_primitive_caps: independent-uniform-random256 = 0`.
26. `recovery_and_verify_blake3`: `3 * c_max_rec + 5` (`1` startup `P->CV`, `<= c_max_rec` Pass 1, `<= 2*c_max_rec` Pass 2, `4` full 2-block verification compressions from `IV`; `program_enforced_limit`), cap `hash_caps: blake3-compression = 59,115`.
27. `recovery_control_ops`: `24 * c_max_rec + 1,024` (exhibited Pass 1 & Pass 2 loop/compare/state word-RAM control; `program_enforced_limit`), cap `neutral_caps: K = 6,375`.
28. `preprocessing_scan_and_codegen`: `2^30 * 262,144 + 2^26 = 281,475,043,819,520` (all candidate scans including development + exhibited fixed-array C compiler; `worst_case`), cap `integer_caps_by_width: signed_divide (w=64) = 50,099`.
29. `halt_instruction`: `1` (the single `HALT` executed on termination; `exact`), cap `old_word_ram_primitive_caps: conditional-branch256 = 1,532`.

## 8. Scoped Empirical Verification and Limitations

The companion experiment (`experiments/frontline.py`, manifest `experiments/manifest.json`) deterministically compiles the 44,108-gate, 773-register 64-lane circuit from `(P, K)`, computes and executes the acyclic 256-move in-place feedback schedule directly on `regs[0..772]`, verifies all 64 inputs of Theorem 2.1 and all 16 inputs of the `9/16` DP filter, verifies `CV` and `raw_T = 356`, verifies 64/64 bit-exact agreement against scalar 7-round BLAKE3 on fresh seed-derived inputs per trial, runs a bounded miniature 16-bit DP + linear-probing + Pass 1/2 recovery test on trial 0, and outputs distinct 128-byte colliding pairs on the low 8 digest bits. This empirically checks the circuit construction, register allocation, in-place feedback schedule, gate counts, and message encoding; it does not empirically test the full `2^128` birthday success probability, which rests explicitly on `H1`.
