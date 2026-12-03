# Seven-Round BLAKE3 Collision Search via 4-Gate Bit-30 NAE3 Prefix Compression and 64-Lane Bit-Sliced Distinguished Points (`B3R7-NAE3-64-V3`)

## 1. Target Specification, Message Domain, and Walk Function

This candidate targets ordinary classical 256-bit collisions for **7-round unkeyed BLAKE3** (`blake3-r7-prefix-v1`, full 7 rounds 0..6, standard IV, standard 64-byte blocks and 1024-byte chunks, reference `verifier/blake3.py:blake3(..., rounds=7)`), scored under `collision-gates-v2` and `hashsmash-gate-tm-v2` (`D = 49,044` canonical Boolean gates per complete 32-byte 7-round BLAKE3 hash; one-MiB memory floor `2^20 = 1,048,576` bytes; minimum success probability `0.39`).

No differential, algebraic, or structural cryptanalysis of the 7 rounds is used. The algorithm is a generic classical distinguished-point collision search over `L = 64` bit-sliced lanes operating on 128-byte (one-chunk, two-block) messages:
- **Block 1 (`P`, 64 bytes, fixed advice):** Little-endian 32-bit words `P = (480233431, 0, 2026, 0, ..., 0)` compressed once at startup with standard BLAKE3 `IV`, `counter = 0`, `block_len = 64`, `flags = CHUNK_START = 1`, producing the 32-byte chaining value:
  `CV = (0xB5018942, 0x8B59E2CF, 0x94E584FE, 0x55DA356D, 0x69A753DA, 0x9F6A431C, 0xDCE80146, 0x1CE1AAB8)`.
- **Block 2 (`K || x`, 64 bytes):** The first eight 32-bit message words `m[0..7]` are fixed to the 32-byte advice prefix:
  `K = (0x40000000, 0x40000000, 0xC0000001, 0x40000000, 0x40000001, 0x40000001, 0x40000001, 0x40000001)`.
  The last eight 32-bit message words `m[8..15]` carry an arbitrary 256-bit walk state `x in {0,1}^256` (little-endian). Block 2 is compressed with input chaining value `CV`, `counter = 0`, `block_len = 64`, `flags = CHUNK_END | ROOT = 10`, and root output counter `0`.
- **Complete Hash Function `f`:** For every `x in {0,1}^256`, `f(x) = blake3(P || K || x, rounds=7) in {0,1}^256`. Distinct inputs `x != y` yield distinct 128-byte messages `M(x) = P || K || x != P || K || y = M(y)` of bit length `1024 < 2^64`, and `f(x) = f(y)` is an exact complete 256-bit ordinary collision on `blake3-r7-prefix-v1`.
- **Algorithmic Randomness and Trail IDs:** At startup, one fresh independent uniform 256-bit seed `r` is drawn from the model's randomness source (`independent-uniform-random256`, 0 gates). Trail `t` (`0 <= t < TRAIL_MAX = 78,848 < 2^17`) starts at `x_{t,0} = r XOR t` (zero-extended to 256 bits). For every `r`, all `TRAIL_MAX` starting points are pairwise distinct, and every trail ID fits strictly inside 17 bits (`0 <= t < 78,848 < 131,072 = 2^17`).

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
Worst-case 64-bit integer operation count per scanned candidate block (`ccost32` uses at most `1` mask + `30 * 3` loop ops + `4` finish = `95` ops):
- `compress7_block1`: `7 * (8 * 24 + 32 * 3) + 8 * 3 + 64 <= 2,104` integer ops.
- `eval_cv_exact`: `<= 4 * (4 * 14 + 16 * (16 + 95)) = 7,328` ops + `1,024 * 102 = 104,448` edge-weight ops + `71,680` DP ops.
- **Total worst-case integer ops per scanned candidate block:** `2,104 + 7,328 + 104,448 + 71,680 = 185,560 <= 262,144 = 2^18` integer operations.

During development and the final scan, we evaluated `2^29 = 536,870,912` blocks (`seed = 2026`), `2^28 = 268,435,456` blocks (`seed = 202607`), and `42,002,000` exploratory blocks (total `847,308,368 < 2^30 = 1,073,741,824` blocks). We conservatively charge **`2^30 = 1,073,741,824`** candidate blocks at **`262,144`** worst-case 64-bit integer operations per block.

### 3.2 Exhibited Fixed-Array C Circuit Compiler (`compile_dag_c`)
Offline code generation from `(P, K)` executes entirely in freestanding fixed-array integer C (zero libc, zero heap, zero floating point), emitting uniform 8-byte native instructions (`XOR64, AND64, OR64, NOT64, MOV64` — no `ANDN64` opcode; negated-input AND emits `NOT64 R[773], ra` followed by `AND64 dst, R[773], rb`):
```c
/* Fixed static workspace: <= 65,536 DAG nodes, open-addressed 131,072-slot CSE with hard probe cap 16 */
static uint8_t  nd_op[65536], live_f[65536], pol_of[65536];
static uint32_t nd_a[65536], nd_b[65536], last_use[65536], reg_of[65536], stk[65536], free_r[1024];
static uint64_t cse_k[131072], code_out[49152];
static uint32_t cse_v[131072], n_nodes, n_code;
static uint32_t dag_gate(uint8_t op, uint32_t a, uint32_t b) { /* op: 1=XOR, 2=AND; <= 16 probes */
    uint32_t neg = (op == 1) ? ((a ^ b) & 1u) : 0u;
    if (op == 1) { a &= ~1u; b &= ~1u; }
    if (a > b) { uint32_t t = a; a = b; b = t; }
    uint64_t key = ((uint64_t)op << 48) | ((uint64_t)a << 24) | (uint64_t)b;
    uint32_t h = (uint32_t)((key * 11400714819323198485ULL) >> 47) & 131071u;
    for (int p = 0; p < 16; p++) {
        uint32_t s = (h + (uint32_t)p) & 131071u;
        if (cse_k[s] == key) return cse_v[s] ^ neg;
        if (cse_k[s] == 0ULL) {
            uint32_t lit = n_nodes << 1;
            nd_op[n_nodes] = op; nd_a[n_nodes] = a; nd_b[n_nodes] = b; n_nodes++;
            cse_k[s] = key; cse_v[s] = lit; return lit ^ neg;
        }
    }
    uint32_t lit = n_nodes << 1; /* probe-cap fallback: unmerged node (<= 65,535 total) */
    nd_op[n_nodes] = op; nd_a[n_nodes] = a; nd_b[n_nodes] = b; n_nodes++; return lit ^ neg;
}
/* After building the 7-round DAG (calling dag_gate <= 44,365 times via Theorem 2.1/2.2):
   1. Liveness DFS via stk[65536] (<= 44,365 pops, <= 12 ops/pop).
   2. Last-use pass over live nodes (<= 44,108 nodes, <= 12 ops/node).
   3. Single-pass register allocation & code emission using free_r[1024]:
      - XOR -> emit XOR64; AND(0,0) -> AND64; AND(1,1) -> OR64 (out_pol=1);
      - AND(1,0) -> emit NOT64 R[773], ra; AND64 dst, R[773], rb; (same for AND(0,1) swapped).
   4. Kahn topological sort on out_map[256] (indeg[256], adj[256][4]) -> emit 256 MOV64 + 128 NOT64. */
```
Worst-case integer operation count for `compile_dag_c`: `<= 131,072 * 2` zero-init + `44,365 * 220` DAG/CSE + `44,365 * 12` DFS + `44,108 * 60` alloc/emit + `10,000` Kahn sort = `13,209,504 <= 67,108,864 = 2^26` 64-bit integer operations.
- **Total preprocessing integer operation count:** `2^30 * 262,144 + 2^26 = 281,475,043,819,520` operations, priced at the maximum 64-bit integer cap `integer_caps_by_width[64]["signed_divide"] = 50,099` (`<= 14,101,618,220,314,132,480` Boolean gates, exact `log2(14,101,618,220,314,132,480 / 49,044) = 48.0307055016`, conservatively reported in `claim.json` rounded strictly upward as **`preprocessing_log2 = 48.031`**).

The winning candidate `i = 480,233,431`, `seed = 2026` achieves **`raw_T = 356`**, compiling to:
- **Exact straight-line step gates & native instructions:** **`44,108`** binary gates (`36,122` `XOR64`, `5,565` `AND64`, `2,421` `OR64`) plus **`3,229`** explicit `NOT64` instructions using scratch register `R[773]` = **`47,337`** native 8-byte step instructions (1-to-1 with the gate ledger; zero fused `ANDN` opcode required).
- **Exact register file:** **`774`** 64-bit registers (`R[0..772]` live planes + `R[773]` NOT scratch).
- **Exact acyclic in-place feedback schedule:** For this `(P, K)`, the 256-node output-to-input dependency graph `dst_i -> src_reg[dst_i]` has **0 cycles** (verified in `experiments/frontline.py:compile_program`). Executing the topological order of `256` `MOV64` and `128` `NOT64` updates `R[0..255]` strictly in-place inside `R[0..772]`.

## 4. Uniform 8-Byte Native ISA and Complete Exhibited 64-Lane Algorithm

### Uniform Native Machine ISA
Every instruction in the attack program (main step, in-place feedback, prefilter, Stage-1, Stage-2, epoch handler, DP table handler, recovery, and scalar 7-round BLAKE3) is encoded in a **single uniform 64-bit (8-byte) fixed-width native register instruction format**:
- `op:8` (`XOR64, AND64, OR64, NOT64, MOV64, ADD64, SUB64, EQ64, NEQ64, LTU64, SHR64, SHL64, ROR32, MOD64, LD256, ST256, SUB128, EQ128, BNZ, BR, RAND256, HALT`),
- `dst:12` (addresses up to `4,096` registers, covering `R[0..773]` plus scalar control registers),
- `srcA:12`, `srcB:12`, `imm/target:20` (immediate / 20-bit instruction target covering up to `1,048,576` instructions).

### Fixed Parameters (Exact Integers)
- Parallel lanes: `L = 64` (64-bit bit-sliced registers `R[0..773]`).
- Epoch length: `E_ep = 2^64 = 18,446,744,073,709,551,616` batches.
- Number of epochs: `Q_ep = 286,878,702,869,037,212`.
- Exact total batch limit: `B = Q_ep * 2^64 = 5,291,978,012,022,895,532,894,153,666,138,734,592`.
- Total hash evaluations: `E = L * B = 338,686,592,769,465,314,105,225,834,632,879,013,888` (`0.9953104412 * 2^128`).
- Distinguished-point predicate `DP(y)`: `y_0 = ... = y_110 = 0` AND `y[111..115] < 17` (equivalently `(~y_115) | (~(y_111 | y_112 | y_113 | y_114)) == 1`, verified on all 32 inputs in `frontline.py`). Exact uniform density: `theta = (17 / 32) * 2^{-111} = 17 * 2^{-116}`.
- Trail cutoff threshold: `c_max = 27 * 2^111 = 70,096,007,590,220,172,985,161,700,444,471,296` (`c_max * theta = 459 / 32 = 14.34375`). Checked at every `2^64`-batch epoch boundary (after DP processing for that batch), so every active or finished trail has length at most `c_max_rec = 27 * 2^111 + 2^64 = 70,096,007,590,220,191,431,905,774,154,022,912`.
- Byte-aligned 8-byte DP hash table: `T_slots = 78,848` aligned `uint64_t` slots (`630,784` bytes = `19,712` exact 256-bit gate-RAM words; zero unaligned straddling and zero trailing-byte overflow). Each nonzero slot `S = (tag << 17) | trail_id` stores an exact 17-bit `trail_id` (`0 <= trail_id < TRAIL_MAX = 78,848 < 2^17`) and a 47-bit nonzero `tag = y[116..162]` (`tag = 0` marks empty; DPs with `tag = 0` skip insertion but still consume a trail ID via `next_trail++`). Bucket index is `h = y[163..226] mod T_slots` (strictly disjoint bit slices: `0..110`, `111..115`, `116..162`, `163..226`).
- Hard program-enforced limits (checked explicitly in the exhibited code below; violation immediately executes `HALT`):
  - `M_cap = 72,500` maximum stored DPs (`if (dp_count == M_cap) HALT`).
  - `TRAIL_MAX = 78,848` maximum allocated trail IDs across initial 64 lanes, DP insertions, `tag == 0` restarts, and epoch cutoffs (`if (next_trail == TRAIL_MAX) HALT`). Strictly caps DP-handler lane invocations at `<= TRAIL_MAX` and guarantees `trail_id < 2^17` deterministically on every function `f`.
  - `P_MAX = 2,000,000,000,000` (`2 * 10^12`) maximum cumulative linear-probing slot inspections (`if (probe_count == P_MAX) HALT`).
  - `C_1 = 82,374,978,451,097,609,546,732,348,590,160,170` maximum Stage-1 passes (`m12 != 0`; `>= (1 + 2^{-8}) * B * P_1`; 128-bit `s1_budget` halts at 0).
  - `C_2 = 5,185,641,671,107,011,410,096,940,395,323,002` maximum Stage-2 passes (`m16 != 0`; `>= (1 + 2^{-8}) * B * P_2`; 128-bit `s2_budget` halts at 0).

### Complete Exhibited Algorithm Bodies and Exact Per-Path Operation Counts

1. **Startup (`setup`, executes once):**
   ```text
   CV = blake3_compress7(IV, P, 0, 64, 1)         // 1 blake3-compression (59,115 gates)
   r  = RAND256()                                  // 1 independent-uniform-random256 (0 gates)
   for w = 0..19711: ST256(tab_base + 32*w, 0)     // exact 19,712 x 32 B = 630,784 B zeroed
   for l = 0..63:
     x0[0..3] = r[0..3]; x0[0] ^= l                // 4 x 64-bit limbs of r XOR l
     pack_lane_to_R(l, x0)                         // sets bit l across R[0..255] (<= 1,536 ops)
     trail_id[l] = l; start_hi[l] = 0; start_lo[l] = 0
   next_trail = 64; rem_hi = Q_ep; rem_lo = 0; cur_hi = 0
   s1_budget = C_1; s2_budget = C_2; dp_count = 0; probe_count = 0
   ```
   Startup executes `1` `blake3-compression`, `1` `independent-uniform-random256`, and `<= 19,712 * 6 + 64 * 1,600 + 64 = 220,736 <= 1,000,000` 64-bit integer/control ops (all priced at cap `50,099`).

2. **Main Fast-Path Loop (executes at most `B` times, deterministically enforced by `(rem_hi, rem_lo)`):**
   ```text
   loop_head:
     /* 47,337 straight-line native 8-byte step instructions on R[0..773]:
        36,122 XOR64, 5,565 AND64, 2,421 OR64, 3,229 NOT64 (via scratch R[773]) */
     /* 384 straight-line acyclic in-place feedback instructions on R[0..772]:
        256 MOV64 and 128 NOT64 */
     o12    = R[0] | R[1] | ... | R[11]            // 11 or64
     m12    = ~o12                                  // 1 not64 (bit l=1 iff y_0..y_11 == 0)
     rem_lo = rem_lo - 1                            // 1 subtract64 (hits 0 every 2^64 batches)
     z      = (rem_lo == 0)                         // 1 equal64
     flag   = m12 | z                               // 1 or64
     cond   = (flag == 0)                           // 1 equal64
     if (cond) goto loop_head                       // 1 conditional-branch256
   ```
   Every fast-path iteration executes `36,122` `xor64`, `5,565` `and64`, `2,421 + 11 + 1 = 2,433` `or64`, `3,229 + 128 + 1 = 3,358` `not64`, `256` `move64`, `1` `subtract64`, `2` `equal64`, and `1` `conditional-branch256`.

3. **Stage-1 Dispatch and Filter (`flag != 0`, entered at most `C_1 + Q_ep` times; executes BEFORE `epoch_handler` so `m12` is never stale and batch `B` is checked):**
   ```text
   stage1:
     if (m12 == 0) goto epoch_handler               // 1 equal64, 1 conditional-branch256 (flag!=0 & m12==0 => rem_lo==0)
     s1_budget = s1_budget - 1                      // 1 subtract128
     if (s1_budget == 0) HALT                       // 1 equal128, 1 conditional-branch256
     o16 = R[12] | R[13] | R[14] | R[15]            // 3 or64
     m16 = m12 & (~o16)                             // 1 not64, 1 and64
     if (m16 != 0) goto stage2                      // 1 not-equal64 (cap 127), 1 conditional-branch256
   check_epoch:
     if (rem_lo != 0) goto loop_head                // 1 not-equal64 (cap 127), 1 conditional-branch256
     /* falls through directly to epoch_handler when rem_lo == 0 */
   ```
   Every Stage-1 entry (`<= C_1 + Q_ep` total) executes at most `3 or64`, `1 and64`, `1 not64`, `3 equal64/not-equal64` (cap `127`), and `4 conditional-branch256`, plus `1 subtract128` and `1 equal128` on `<= C_1` entries with `m12 != 0` (the `check_epoch` test after Stage-2 or `dp_handler` is accounted separately below).
   Total Stage-1 worst-case operations: `(C_1 + Q_ep) * (3 or64 + 1 and64 + 1 not64 + 3 equal64 + 4 conditional-branch256) + C_1 * (1 subtract128 + 1 equal128)`.

4. **Stage-2 Full `17/32` DP Filter (`m16 != 0`, entered at most `C_2` times, program-enforced by `s2_budget`):**
   ```text
   stage2:
     s2_budget = s2_budget - 1                      // 1 subtract128
     if (s2_budget == 0) HALT                       // 1 equal128, 1 conditional-branch256
     o111  = R[16] | R[17] | ... | R[110]           // 94 or64
     m111  = m16 & (~o111)                          // 1 not64, 1 and64
     lo4   = R[111] | R[112] | R[113] | R[114]      // 3 or64
     f1732 = (~R[115]) | (~lo4)                     // 2 not64, 1 or64 (exact y[111..115] < 17)
     m_dp  = m111 & f1732                           // 1 and64
     if (m_dp == 0) goto check_epoch                // 1 equal64, 1 conditional-branch256
     /* falls through to dp_handler; check_epoch runs at most 1 neq64 + 1 branch on exit */
   ```
   Including the `check_epoch` exit (`1 not-equal64` + `1 conditional-branch256`), total Stage-2 worst-case operations are: `C_2 * (98 or64 + 2 and64 + 3 not64 + 1 subtract128 + 1 equal128 + 2 equal64 + 3 conditional-branch256)`.

5. **Epoch Handler (`rem_lo == 0`, executes at most `Q_ep` times AFTER Stage-1/Stage-2/`dp_handler` for that batch):**
   ```text
   epoch_handler:
     cur_hi = cur_hi + 1                            // exact batch index is cur_hi * 2^64 (rem_lo == 0)
     rem_hi = rem_hi - 1
     if (rem_hi == 0) HALT                          // deterministic stop after all B = Q_ep * 2^64 batches are checked
     for l = 0..63:                                 // explicit 64-bit two-limb check: (cur_hi,0) - (start_hi,start_lo) >= c_max
       borrow = (start_lo[l] != 0) ? 1 : 0          // note: cur_hi >= start_hi[l] + borrow always (zero underflow)
       diff_hi = cur_hi - start_hi[l] - borrow      // c_max = 27 * 2^111 = (27 * 2^47) * 2^64
       if (diff_hi >= (27ULL << 47)):               // exact cutoff check!
         if (next_trail == TRAIL_MAX) HALT          // hard cap guarantees trail_id < 2^17!
         t_new = next_trail; next_trail = next_trail + 1
         x0[0] = r[0] ^ t_new; x0[1..3] = r[1..3]
         bit_l = 1ULL << l; inv_l = ~bit_l
         for p = 0..255:                            // update bit l of R[p] in 64-bit integer ops (<= 10 ops/plane)
           wb = (x0[p >> 6] >> (p & 63)) & 1ULL
           R[p] = (R[p] & inv_l) | (wb << l)
         trail_id[l] = t_new; start_hi[l] = cur_hi; start_lo[l] = 0
     goto loop_head
   ```
   Underflow check: if lane `l` restarted earlier in epoch `k` (`rem_lo != 0`), then `start_hi[l] = k, start_lo[l] > 0`, and at the end of epoch `k`, `cur_hi` is incremented to `k + 1`, so `cur_hi - start_hi[l] - 1 = 0 >= 0`; if lane `l` restarted on the exact epoch boundary batch (`rem_lo == 0`), `dp_handler` stored `start_hi[l] = k + 1, start_lo[l] = 0`, so `borrow = 0` and `cur_hi - start_hi[l] - 0 = 0 >= 0`.
   Worst-case ops per epoch (even if all 64 lanes cut in the same epoch): `16` header ops + `64 * (16 + 256 * 12) = 197,648 <= 262,144` 64-bit integer/control operations (priced at cap `integer_caps_by_width[64]["signed_divide"] = 50,099`).

6. **DP Table Handler (`m_dp != 0`, processes at most `TRAIL_MAX` DP lanes total and at most `P_MAX` probes):**
   ```text
   dp_handler:
     eff_lo = (0ULL - rem_lo)                       // exact low 64 bits of current_batch in {1..B}
     eff_hi = cur_hi + ((rem_lo == 0) ? 1ULL : 0ULL)// exact high 64 bits (handles rem_lo == 0 before epoch_handler)
     for l = 0..63:
       if (((m_dp >> l) & 1ULL) == 0) continue
       /* Extract 256-bit state y into four 64-bit limbs y[0..3]: 256 * <= 10 ops = <= 2,560 ops */
       y[0] = y[1] = y[2] = y[3] = 0
       for p = 0..255: y[p >> 6] |= ((R[p] >> l) & 1ULL) << (p & 63)
       tag = ((y[1] >> 52) | (y[2] << 12)) & ((1ULL << 47) - 1ULL)   // bits 116..162 (47 bits)
       if (tag != 0):
         h64 = (y[2] >> 35) | (y[3] << 29)                            // bits 163..226 (64 bits)
         p = h64 % T_slots                                            // T_slots = 78,848
         while (1):
           word = LD256(tab_base + ((p >> 2) << 5))                   // aligned 256-bit word read (0 gates)
           slot = extract_u64_limb(word, p & 3)                       // aligned 64-bit slot (<= 8 ops)
           if (slot == 0) break
           probe_count = probe_count + 1
           if (probe_count == P_MAX) HALT                             // hard probe cap!
           st_tag = slot >> 17; st_t0 = slot & 0x1FFFFULL
           if (st_tag == tag && st_t0 != trail_id[l]):
             /* Match found -> exact L1 = (eff_hi, eff_lo) - (start_hi[l], start_lo[l]) >= 1 */
             L1_lo = eff_lo - start_lo[l]; brw = (eff_lo < start_lo[l]) ? 1 : 0
             L1_hi = eff_hi - start_hi[l] - brw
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
       trail_id[l] = t_new; start_hi[l] = eff_hi; start_lo[l] = eff_lo
     goto check_epoch
   ```
   Every DP lane processed either halts/jumps to `recovery` (at most once) or increments `next_trail` up to `TRAIL_MAX = 78,848`, so at most `TRAIL_MAX` DP lanes are ever processed deterministically. Worst-case ops: `<= 64` ops per probe (`<= 64 * P_MAX`) + `<= 6,500 <= 16,384` ops per DP lane (`<= 16,384 * TRAIL_MAX`) + `<= 1,000,000` startup ops = `<= 64 * P_MAX + 16,384 * TRAIL_MAX + 1,000,000` 64-bit integer/control ops (priced at cap `50,099`).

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
     if (L1 == 0 || L1 > c_max_rec) HALT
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
   - Pass 1 and Pass 2 loop/compare/state control uses only old word-RAM primitives (`add`, `sub`, `cmp`, `branch`, `xor`, `move`, `load`, `store`; zero mul/div): Pass 1 uses `<= 12` primitives/step (`<= 12 * c_max_rec`), Pass 2 alignment uses `<= 10` primitives/step and lockstep uses `<= 18` primitives/step (`<= 18 * c_max_rec`), plus `<= 2,048` setup/verification control ops -> strictly bounded by **`32 * c_max_rec + 2,048`** operations priced at `neutral_caps: K = 6,375`.

## 5. Resident Peak Memory Budget (`1,035,664 B <= 1 MiB`, `12.6 KiB` Spare)

Every component resides simultaneously in memory (zero phase aliasing required), with every `NOT64` instruction explicitly budgeted as its own 8-byte native instruction:

| Component | Exact Size (Bytes) | Accounting |
| --- | ---: | --- |
| Uniform 8-byte native code image (`49,152` x 8 B slots) | 393,216 | `47,337` step (`36,122 XOR64 + 5,565 AND64 + 2,421 OR64 + 3,229 NOT64`) + `384` feedback + `144` prefilter/S1/S2 + `<= 550` handlers/recovery/scalar BLAKE3 (`<= 48,415`; `>= 737` spare slots) |
| Nonuniform advice (`P`: 64 B, `K`: 32 B) | 96 | `log2(96) = 6.5849625`, reported strictly upward as `nonuniform_advice_log2_bytes = 6.585` |
| Bit-sliced register file (`774` x 64-bit registers) | 6,192 | `R[0..772]` live planes + `R[773]` NOT scratch; input/output strictly in-place in `R[0..255]` |
| Active lane metadata (`64` x `u32` ID + `64` x `u128` start) | 1,280 | Exact `trail_id[64]` and `(start_hi, start_lo)[64]` |
| Constants, seed `r`, `CV`, `IV`, `PERM`, scalars, recovery & output | 4,096 | `r`:32, `CV`:32, `IV`:32, `PERM`:16, limits/counters:256, recovery/scalar BLAKE3/output:640 (`> 3 KiB` spare) |
| Aligned DP table (`78,848` x 8 B `uint64_t` slots) | 630,784 | Exact `19,712` x 32 B words; `17`-bit `trail_id` + `47`-bit `tag` |
| **Total Resident Peak Memory** | **1,035,664** | **`12,912 B` below `1,048,576 = 2^20 B` (`memory_log2_bytes = 20`)** |

Because `1,035,664 <= 2^20 = 1,048,576`, `mib-floor-log2-v1` incurs **zero** memory penalty (`max(0, 20 - 20) = 0`).

## 6. Success Probability Analysis (`Lemma 2`: `P_F >= 0.39002033 > 0.39`)

### Declared Heuristic Premise `H1` (Score-Critical)
We model `f(x) = blake3(P || K || x, rounds=7)` on `{0,1}^256` as a uniformly random function `F: {0,1}^256 -> {0,1}^256` independent of the runtime uniform 256-bit seed `r`. All Boolean-gate work bounds (Section 7) and the `1,035,664`-byte resident memory bound (Section 5) hold deterministically for every function `f` without `H1`; only Lemma 2 uses `H1`.

### Lemma 2 (Non-Asymptotic Lower Bound on Collision Recovery Probability)
Under `H1`, let `N = 2^256`, `L = 64`, `E = L * B = 338,686,592,769,465,314,105,225,834,632,879,013,888`, and `theta = 17 * 2^{-116}`. Let `tau in {1, ..., E} U {inf}` be the first evaluation index `i` whose output `F(x_i)` collides with an earlier evaluated output `F(x_j)` (`j < i`).

1. **Raw Birthday Collision Probability:** On the complement of Robin Hood merges (`P_robin` below), all inputs prior to `tau` are distinct and their outputs are i.i.d. uniform on `{0,1}^256`. Since `1 - u <= exp(-u)` for all `u >= 0`,
   `Pr[tau <= E] = 1 - prod_{k=0}^{E-1} (1 - k/N) >= 1 - exp(-E*(E-1)/(2*N)) = 0.3906250000`.
2. **Detection Delay Loss (`P_delay`):** Conditioned on `tau = i` in batch `b = ceil(i/L)` between distinct trails `t_0` (earlier, visiting `F(x_j)` at batch `b_0 <= b`) and `t_1` (at step `i`), both trails merge at `F(x_i)` and reach the shared DP by batch `B` whenever `t_1` hits a DP within the remaining `B - b + 1` batches (all `B` batches are checked for DPs since Stage-1/Stage-2/`dp_handler` run before `epoch_handler`). Since `Pr[tau = i] <= ((i-1)/N) * exp(-(i-1)(i-2)/(2N)) <= e^{-1/2} * (1 + 2^{-128}) / sqrt(N)` for all `i <= E < 2^{128}`, summing over batches gives:
   `P_delay <= sum_{b=1}^{B} (L * e^{-1/2} * (1 + 2^{-128}) / sqrt(N)) * (1 - theta)^{B - b + 1} < (L * e^{-1/2} * (1 + 2^{-128})) / (sqrt(N) * theta) = 64 * e^{-1/2} * (1 + 2^{-128}) / (17 * 2^{12}) <= 0.00055748`.
3. **Trail Cutoff Loss (`P_cut`, including collision with a previously cut trail):** For any fixed prior index `j`, looking backward along `t_0` from `j` to its trail start (`pre_0 <= Geom(theta) - 1`) and forward from `j` to its DP (`W <= Geom(theta) - 1`) depends on disjoint evaluations of `F`, so `L_0 = pre_0 + 1 + W` is stochastically dominated by the sum of two independent `Geom(theta)` variables; identically for `t_1`, `pre_1 + 1 <= Geom(theta)` is independent of `W <= Geom(theta) - 1`. With `c_max * theta = 459 / 32 = 14.34375`, union-bounding `{L_0 > c_max}` (which also covers `t_0` having been cut and never stored) and `{L_1 > c_max}` gives:
   `P_cut <= 2 * (1 + 14.34375) * exp(-14.34375) <= 0.00001810`.
4. **Self-Cycle and Second Collision During Post-Collision Wait (`P_self`, `P_2nd`):** Before `tau`, the current trail age satisfies `E[len_i] <= 1/theta`, so `P_self <= E / (N * theta) <= 0.00001430`. After `tau`, summing over the `W` post-collision steps (`E[W] <= 1/theta`, `W <= c_max_rec`) gives `P_2nd <= (E + c_max_rec) / (N * theta) <= 0.00001430`.
5. **Deterministic Trail-ID Budget Sufficiency (`P_trail_ovf = 0` on `{N_DP <= M_cap, N_ztag = 0}`):** Every cut trail consumes at least `c_max = 27 * 2^111` steps on its lane, and total steps across all 64 lanes is at most `E`. By pigeonhole, the total number of cut trails across the entire run is deterministically bounded by `N_cuts <= floor(E / c_max) = 4,831` for every function `f`. Hence whenever total DP hits satisfy `N_DP <= M_cap = 72,500` (complement bounded by `P_ovf` below) and no DP has `tag = 0` (`N_ztag = 0`, complement bounded by `P_ztag` below), total allocated trail IDs satisfy `64 + N_DP + N_cuts + N_ztag <= 64 + 72,500 + 4,831 = 77,395 < 78,848 = TRAIL_MAX`, so `next_trail == TRAIL_MAX` cannot trigger (`P_trail_ovf = 0`).
6. **Table Overflow (`P_ovf`):** Expected DP hits in `E` steps is `mu_DP = E * theta = 69,305.4566`. By the exact multiplicative Chernoff bound on `Bin(E, theta)` (`delta = (M_cap - 1)/mu_DP - 1 = 0.046079`), `P_ovf <= (e^delta / (1+delta)^{1+delta})^{mu_DP} = 3.35 * 10^{-32}`.
7. **Linear-Probing Budget Overflow (`P_probe`), False Tag Match (`P_key`), and Zero Tag (`P_ztag`):** For at most `M_cap = 72,500` uniform insertions into `T_slots = 78,848` slots (`alpha = 0.919491`), Knuth's exact finite-`T` upper bound gives `E[S_probes] <= T_slots * alpha / (1 - alpha) = 900,516.70`.
   - Markov's inequality (`P_MAX = 2 * 10^12`): `P_probe <= E[S_probes] / P_MAX <= 0.00000046`.
   - 47-bit nonzero tag false match: `P_key <= E[S_probes] / (2^47 - 1) <= 0.00000001`.
   - Zero tag (`tag == 0` among `<= M_cap` DPs): `P_ztag <= M_cap / 2^47 <= 0.00000001`.
8. **Robin Hood Merge (`P_robin`) and Stage-1/Stage-2 Budget Overflow (`P_s1`, `P_s2`):** At most `TRAIL_MAX = 78,848` starting points exist, so the probability any starting point hits a prior state or any output hits a starting point is `P_robin <= 2 * E * TRAIL_MAX / N = 4.62 * 10^{-34}`. Up to the stopping shared DP, Stage-1 triggers are bounded by the fresh-batch sum `Bin(B, P_1)` plus at most `c_max_rec` post-`tau` replayed steps of `t_1` (`<= Bin(c_max_rec, 2^{-12})`, mean `1.71 * 10^{31}`). Because `C_1 - B * P_1 >= 2^{-8} * B * P_1 = 3.20 * 10^{32}` (`> 18x` larger than `c_max_rec * 2^{-12}`) and `C_2 - B * P_2 >= 2^{-8} * B * P_2 = 2.02 * 10^{31}` (`> 18x` larger than `c_max_rec * 2^{-16}`), multiplicative Chernoff bounds give `P_s1 + P_s2 < exp(-10^{28})`. Combined negligible tails satisfy `P_ovf + P_robin + P_s1 + P_s2 <= 10^{-31} <= 0.00000001`.

Summing every rounded upper bound explicitly (`P_delay + P_cut + P_self + P_2nd + P_probe + P_key + P_ztag + (P_ovf + P_robin + P_s1 + P_s2)`):
`P_loss <= 0.00055748 + 0.00001810 + 0.00001430 + 0.00001430 + 0.00000046 + 0.00000001 + 0.00000001 + 0.00000001 = 0.00060467`.
Therefore:
**`P_F >= 0.39062500 - 0.00060467 = 0.39002033 > 0.39`.**

## 7. Complete Gate-Ledger Operation Inventory and Exact Score Arithmetic (`hashsmash-gate-ledger-v2`)

Every executed operation across all phases (preprocessing, startup, main 64-lane step, in-place feedback, prefilter, Stage-1, Stage-2, epochs, DP table, recovery, full verification, and `HALT`) is partitioned without omission into the following 29 categories priced from `hashsmash-operation-gate-caps-v7` (`D = 49,044`, `H = 0`, `direct_gate_components = []`):

1. `main_step_xor64`: `36,122 * B` (`program_enforced_limit`), cap `integer_caps_by_width: xor (w=64) = 64`.
2. `main_step_and64`: `5,565 * B` (`program_enforced_limit`), cap `integer_caps_by_width: and (w=64) = 64`.
3. `main_step_and_loop_or64`: `2,433 * B` (`2,421` step OR + `11` prefilter OR + `1` flag OR; `program_enforced_limit`), cap `integer_caps_by_width: or (w=64) = 64`.
4. `main_step_and_loop_not64`: `3,358 * B` (`3,229` step NOT via `R[773]` + `128` output-polarity NOT + `1` prefilter NOT; `program_enforced_limit`), cap `integer_caps_by_width: not (w=64) = 0`.
5. `main_step_moves64`: `256 * B` (acyclic in-place topological output-to-input moves on `R[0..772]`; `program_enforced_limit`), cap `integer_caps_by_width: move (w=64) = 0`.
6. `loop_countdown_sub64`: `1 * B` (`rem_lo -= 1`; `program_enforced_limit`), cap `integer_caps_by_width: subtract (w=64) = 314`.
7. `loop_countdown_and_flag_eq64`: `2 * B` (`rem_lo == 0` and `flag == 0`; `program_enforced_limit`), cap `integer_caps_by_width: equal (w=64) = 127`.
8. `loop_fastpath_branch`: `1 * B` (`if (cond) goto loop_head`; `program_enforced_limit`), cap `old_word_ram_primitive_caps: conditional-branch256 = 1,532`.
9. `stage1_or64`: `3 * (C_1 + Q_ep)` (`o16` ORs; `program_enforced_limit`), cap `integer_caps_by_width: or (w=64) = 64`.
10. `stage1_and64`: `1 * (C_1 + Q_ep)` (`m16 = m12 & ~o16`; `program_enforced_limit`), cap `integer_caps_by_width: and (w=64) = 64`.
11. `stage1_not64`: `1 * (C_1 + Q_ep)` (`~o16`; `program_enforced_limit`), cap `integer_caps_by_width: not (w=64) = 0`.
12. `stage1_budget_sub128`: `1 * C_1` (`s1_budget -= 1`; `program_enforced_limit`), cap `integer_caps_by_width: subtract (w=128) = 634`.
13. `stage1_budget_eq128`: `1 * C_1` (`s1_budget == 0`; `program_enforced_limit`), cap `integer_caps_by_width: equal (w=128) = 255`.
14. `stage1_eq64`: `3 * (C_1 + Q_ep)` (`m12 == 0`, `m16 != 0`, `rem_lo != 0`; `program_enforced_limit`), cap `integer_caps_by_width: equal (w=64) = 127`.
15. `stage1_branches`: `4 * (C_1 + Q_ep)` (`m12`, budget, `m16`, `check_epoch` branches; `program_enforced_limit`), cap `old_word_ram_primitive_caps: conditional-branch256 = 1,532`.
16. `stage2_or64`: `98 * C_2` (`94` `o111` ORs + `3` `lo4` ORs + `1` `f1732` OR; `program_enforced_limit`), cap `integer_caps_by_width: or (w=64) = 64`.
17. `stage2_and64`: `2 * C_2` (`m111`, `m_dp`; `program_enforced_limit`), cap `integer_caps_by_width: and (w=64) = 64`.
18. `stage2_not64`: `3 * C_2` (`~o111`, `~R[115]`, `~lo4`; `program_enforced_limit`), cap `integer_caps_by_width: not (w=64) = 0`.
19. `stage2_budget_sub128`: `1 * C_2` (`s2_budget -= 1`; `program_enforced_limit`), cap `integer_caps_by_width: subtract (w=128) = 634`.
20. `stage2_budget_eq128`: `1 * C_2` (`s2_budget == 0`; `program_enforced_limit`), cap `integer_caps_by_width: equal (w=128) = 255`.
21. `stage2_eq64`: `2 * C_2` (`m_dp == 0` and `check_epoch` `rem_lo != 0`; `program_enforced_limit`), cap `integer_caps_by_width: equal (w=64) = 127`.
22. `stage2_branches`: `3 * C_2` (budget, `m_dp`, and `check_epoch` branches; `program_enforced_limit`), cap `old_word_ram_primitive_caps: conditional-branch256 = 1,532`.
23. `epoch_handler_ops`: `262,144 * Q_ep` (exhibited 64-bit two-limb cutoff checks + up to 64 full 256-plane lane restarts per epoch; `program_enforced_limit`), cap `integer_caps_by_width: signed_divide (w=64) = 50,099`.
24. `dp_table_and_startup_ops`: `64 * P_MAX + 16,384 * TRAIL_MAX + 1,000,000` (exhibited aligned 8-byte slot linear probing, modulo bucket, insertion, lane restarts including `tag == 0`, and startup init; `program_enforced_limit`), cap `integer_caps_by_width: signed_divide (w=64) = 50,099`.
25. `random_seed_draw`: `1` (`r` drawn at startup; `exact`), cap `old_word_ram_primitive_caps: independent-uniform-random256 = 0`.
26. `recovery_and_verify_blake3`: `3 * c_max_rec + 5` (`1` startup `P->CV`, `<= c_max_rec` Pass 1, `<= 2*c_max_rec` Pass 2, `4` full 2-block verification compressions from `IV`; `program_enforced_limit`), cap `hash_caps: blake3-compression = 59,115`.
27. `recovery_control_ops`: `32 * c_max_rec + 2,048` (exhibited Pass 1 & Pass 2 loop/compare/state word-RAM control; `program_enforced_limit`), cap `neutral_caps: K = 6,375`.
28. `preprocessing_scan_and_codegen`: `2^30 * 262,144 + 2^26 = 281,475,043,819,520` (all candidate scans including development + exhibited fixed-array C compiler; `worst_case`), cap `integer_caps_by_width: signed_divide (w=64) = 50,099`.
29. `halt_instruction`: `1` (the single `HALT` executed on termination; `exact`), cap `old_word_ram_primitive_caps: conditional-branch256 = 1,532`.

### Exact Gate-Bound Sum and Canonical Score Arithmetic

| Phase (Categories) | Exact Boolean Gates | Share |
| --- | ---: | ---: |
| Main fast-path loop (`1..8`: `2,825,780` gates/batch x `B`) | `14,953,965,626,814,057,738,941,641,546,701,513,435,381,760` | `99.8169%` |
| Stage-1 filter (`9..15`) | `630,498,085,064,701,105,411,423,821,018,122,680,360` | `0.0042%` |
| Stage-2 `17/32` filter (`16..22`) | `62,948,504,245,568,011,507,166,759,458,825,921,278` | `0.0004%` |
| Epoch handler (`23`) | `3,767,621,683,782,849,733,325,750,272` | `< 10^{-12}` |
| DP table + startup (`24..25`) | `6,412,736,770,273,317,568` | `< 10^{-21}` |
| Recovery + verification (`26..27`) | `26,730,762,014,492,518,901,600,107,444,765,880,728,215` | `0.1784%` |
| Preprocessing scan + C compiler (`28`) | `14,101,618,220,314,132,480` | `< 10^{-21}` |
| `HALT` instruction (`29`) | `1,532` | `< 10^{-38}` |
| **Total Absolute Gate Bound `B_tot`** | **`14,981,389,835,417,864,294,581,864,541,931,480,177,913,465`** | **`100.0000%`** |

Dividing by `D = 49,044` canonical gates per 32-byte 7-round BLAKE3 hash:
- `log2(B_tot / 49,044) = 127.8442905213832837...`, giving **`time_log2 = ceil_12(log2(B_tot / 49,044)) = 127.844290521384`**.
- With `M_peak = 1,035,664 B <= 2^20 B` (`memory_log2_bytes = 20`), `normalizedTimeMemoryLog2 = 127.844290521384 + max(0, 20 - 20) = 127.844290521384`.
- Preprocessing alone: `log2(14,101,618,220,314,132,480 / 49,044) = 48.0307055016... < 48.031 = preprocessing_log2`.
- Nonuniform advice: `log2(96) = 6.5849625007... < 6.585 = nonuniform_advice_log2_bytes`.

## 8. Scoped Empirical Verification and Limitations

The companion experiment (`experiments/frontline.py`, manifest `experiments/manifest.json`) deterministically compiles the 44,108-gate (`47,337` native step instructions including `3,229` explicit `NOT64` via `R[773]`), 774-register 64-lane circuit from `(P, K)`, computes and executes the acyclic 256-move in-place feedback schedule directly on `regs[0..773]`, verifies all 64 inputs of Theorem 2.1 and all 32 inputs of the `17/32` DP filter, verifies `CV` and `raw_T = 356`, asserts 64/64 bit-exact agreement against scalar 7-round BLAKE3 on fresh seed-derived inputs per trial, runs a bounded miniature 16-bit DP + linear-probing + Pass 1/2 recovery test on trial 0, and outputs distinct 128-byte colliding pairs on the low 8 digest bits. This empirically checks the circuit construction, register allocation, in-place feedback schedule, gate counts, and message encoding; it does not empirically test the full `2^128` birthday success probability, which rests explicitly on `H1`.
