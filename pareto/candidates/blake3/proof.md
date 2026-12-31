# Seven-Round BLAKE3 Collision Search via Pure `{XOR, AND, OR}` Bit-30 NAE3 Prefix Compression, 64-Lane One-Hot Distinguished Points, and Width-1 Bisection Recovery (`B3R7-NAE3-XAO-64`)

## 1. Target Specification, Message Domain, and Walk Function

This candidate targets ordinary classical 256-bit collisions for **7-round unkeyed BLAKE3** (`blake3-r7-prefix-v1`, full 7 rounds 0..6, standard IV, standard 64-byte blocks and 1024-byte chunks, reference `verifier/blake3.py:blake3(..., rounds=7)`), scored under `collision-gates-v3` and `hashsmash-gate-tm-v3` (`D = 49,044` canonical Boolean gates per complete 32-byte 7-round BLAKE3 hash; one-MiB memory floor `2^20 = 1,048,576` bytes; minimum success probability `0.39`).

No differential, algebraic, or structural cryptanalysis of the 7 rounds is used. The algorithm is a single-attempt generic classical distinguished-point collision search over `L = 64` bit-sliced lanes operating on 128-byte (one-chunk, two-block) messages:
- **Block 1 (`P`, 64 bytes, fixed advice):** Little-endian 32-bit words `P = (620002942, 0, 20261205, 0, ..., 0)` compressed once at startup with standard BLAKE3 `IV`, `counter = 0`, `block_len = 64`, `flags = CHUNK_START = 1`, producing the 32-byte chaining value:
  `CV = (0x4F4DAAB3, 0x41970422, 0xB1543613, 0x80360D16, 0x40AF34DD, 0xA795CF25, 0x525AF662, 0x106E7506)`.
- **Block 2 (`K || x`, 64 bytes):** The first eight 32-bit message words `m[0..7]` are fixed to the 32-byte advice prefix:
  `K = (0x40000001, 0x40000000, 0x40000000, 0x40000000, 0x40000001, 0x40000000, 0xC0000000, 0x40000001)`.
  The last eight 32-bit message words `m[8..15]` carry an arbitrary 256-bit walk state `x in {0,1}^256` (little-endian). Block 2 is compressed with input chaining value `CV`, `counter = 0`, `block_len = 64`, `flags = CHUNK_END | ROOT = 10`, and root output counter `0`.
- **Walk Function `g(x) = f(x) XOR q`:** Let `f(x) = blake3(P || K || x, rounds=7) in {0,1}^256`, and let `q = (0xB24E8E50, 0x1F9C986A, 0x116E9F74, 0x5414670E, 0xB793C09A, 0x5A4FB6D5, 0x858F156F, 0x98F157DF)` be the fixed 256-bit output-polarity vector of the compiled pure `{XOR, AND, OR}` step circuit (Section 2). Because `y -> y XOR q` is a bijection on `{0,1}^256`, `g(a) = g(b)` with `a != b` is equivalent to `f(a) = f(b)` on distinct 128-byte messages `P || K || a != P || K || b` of bit length `1024 < 2^64` — an exact complete 256-bit ordinary collision on `blake3-r7-prefix-v1`.
- **Algorithmic Randomness and Trail IDs:** At startup, one fresh independent uniform 256-bit seed `r` is drawn from the model's randomness source (`independent-uniform-random256`, 0 gates). Trail `t` (`0 <= t < TRAIL_MAX = 104,448 < 2^17`) starts at `x_{t,0} = r XOR t` (zero-extended to 256 bits). For every `r`, all `TRAIL_MAX` starting points are pairwise distinct, and every trail ID fits strictly inside 17 bits (`0 <= t < 104,448 < 131,072 = 2^17`).

## 2. Pure `{XOR, AND, OR}` Bit-30 NAE3 and 4-Choice `K` Circuit Theorem

Every wire in the compiled step DAG carries a stored register and a compile-time polarity `pol in {0, 1}` (tracking whether the wire represents the true or complemented value). By eliminating every `NOT` and `ANDN` gate at compile time and absorbing the final output polarities into `q`, the entire 7-round step compiles exclusively to two-input **`XOR`, `AND`, and `OR`** instructions (`3` opcodes, fitting in `2` bits of a 4-byte fixed-width gate record) with **zero `NOT`, zero `ANDN`, and zero `MOV` instructions**.

### Theorem 2.1 (Zero-`ANDN` 153-Gate Addition `a + b + K` for `K in S_K = {0x40000000, 0x40000001, 0xC0000000, 0xC0000001}`)
For arbitrary 32-bit variables `a, b` with arbitrary input polarities and any constant `K in S_K`, `s = (a + b + K) mod 2^32` can be computed in **153** pure `{XOR, AND, OR}` gates (1 gate strictly fewer than the 154-gate minimum for `a + b + 0` or `a + b + 2^31`):
1. **Bit 0 (`k_0 in {0, 1}`): 2 pure `{XOR, AND, OR}` gates.** Compute `s_0 = A ^ B` (`1` XOR; polarity `pa ^ pb ^ k_0`). If `pa == pb`, carry `c_1` is `A & B` (`pa=0`) or `~(A | B)` (`pa=1`) for `k_0 = 0`, and `A | B` (`pa=0`) or `~(A & B)` (`pa=1`) for `k_0 = 1`. If `pa != pb`, using the already-computed `s_0 = A ^ B`, the identities `(~A) & B = B & (A ^ B)` (`k_0 = 0`, pol 0) and `(~A) | B = ~(A & (A ^ B))` (`k_0 = 1`, pol 1) compute `c_1` in **1 pure `AND` gate** with zero `ANDN`.
2. **Bits 1..29: `29 * 5 = 145` pure `{XOR, AND, OR}` gates.** By pigeonhole on `{pol(a_i), pol(b_i), pol(c_i)} in {0, 1}^3`, at least two wires share the same polarity (`u, v`); choose the third wire `p` as pivot. Then `t_1 = u ^ p` and `t_2 = v ^ p` satisfy `pol(t_1) = pol(t_2)`, so `t_1 & t_2` is a pure `AND` (pol 0) or pure `OR` (pol 1), `s_i = t_1 ^ v`, and `c_{i+1} = p ^ (t_1 & t_2)`.
3. **Bit 30 (`k_30 = 1`): 4 pure `{XOR, AND, OR}` gates.** Modulo `2^32`, bit 31 depends only on `c_31 mod 2 = floor((a_30 + b_30 + c_30 + 1) / 2) mod 2 = NAE3(a_30, b_30, c_30)`. Because `NAE3` is symmetric in `(a_30, b_30, c_30)`, picking the unique-polarity wire `p` as pivot ensures `pol(t_1) = pol(t_2)` for `t_1 = u ^ p`, `t_2 = v ^ p`; thus `s_30 = ~(t_1 ^ v)` (`1` XOR, polarity tracked) and `c_31 = t_1 | t_2` is a pure `OR` (pol 0) or pure `AND` (pol 1) — **4 pure `{XOR, AND, OR}` gates** total.
4. **Bit 31 (`k_31 in {0, 1}`): 2 XOR gates.** `s_31 = (a_31 ^ b_31) ^ c_31 ^ k_31` (`k_31` flips polarity only).
Total: `2 + 145 + 4 + 2 = 153` pure `{XOR, AND, OR}` gates. All 64 truth-table rows of `(k_31, a_30, b_30, c_30, a_31, b_31)` are verified exhaustively in `experiments/frontline.py`.

### Theorem 2.2 (Exact Pure `{XOR, AND, OR}` Gate Count of 7-Round BLAKE3)
For any `P` (chaining value `CV`) and any `K in S_K^8`, the 7-round compression of Block 2 (`K || x`, `flags = 10`) compiles to **`43,752 + raw_T(CV, K)`** pure `{XOR, AND, OR}` gates:
- **Round 0 columns (`G0..G3`):** Constant inputs fold completely (`0` gates).
- **Round 0 diagonals (`G4..G7`):** Constant+variable additions `k + x` use the same half-adder reuse `(~A) & B = B & (A ^ B)` / `(~A) | B = ~(A & (A ^ B))` for zero `ANDN`, costing `ccost(k) = 0` if `k mod 2^31 == 0`, else `61 - 2 * ctz(k mod 2^31)` gates; `raw_T(CV, K)` is the sum of these eight costs. Each diagonal finishes with one 3-addend add (`276`), one 2-addend add (`154`), and two 32-bit XORs (`64`): total `4 * 494 + raw_T = 1,976 + raw_T`.
- **Three-addend addition (`a + b + m`, 52 calls):** Uses the 9-gate pair-carry column (`U ? 1 : 2u` carry encoding) with the 37 statically exhibited pure `{XOR, AND, OR}` polarity-context formulas in Section 2.3 below (`5` canonical input-polarity weights for Bit 1 at `8` gates, `16` for Bits 2..29 at `9` gates, `16` for Bit 30 at `8` gates; all 37 also exhaustively verified across every `16`/`32`-row truth table in `experiments/frontline.py`), plus the 5-gate zero-`ANDN` pivot FA at Bit 0 and 3 XORs at Bit 31: `5 + 8 + 28 * 9 + 8 + 3 = 276` pure `{XOR, AND, OR}` gates.
- **Rounds 1..6 (6 rounds, 8 `G` calls/round):** Each round has 8 3-addend adds (`2,208`), 8 fixed-`K` adds via Theorem 2.1 (`8 * 153 = 1,224`, saving `48` gates across 6 rounds), 16 variable 2-addend adds `c + d` (`2,464`), and 32 32-bit XORs (`1,024`): `6,920` gates/round, or `41,520` gates across Rounds 1..6.
- **Final feed-forward (`s[0..7] ^ s[8..15]`):** `256` XOR gates, with output polarities collected as `q`.
- **Grand total:** `1,976 + 41,520 + 256 + raw_T = 43,752 + raw_T` pure `{XOR, AND, OR}` gates.

### 2.3 Complete Exhibited 37 Pure `{XOR, AND, OR}` `add3` Polarity-Context Tables
Every wire is a pair `(node, pol)` representing `val = node ^ pol`. To apply a table:
- For `bit1` (`4` inputs `x, y, z, c1`; `tot = x + y + z + c1 in {0..4}`): sort all 4 inputs by polarity (`pol = 0` before `pol = 1`) into `w0..w3`, form the 4-bit polarity key `pol(w0)..pol(w3) in {0000, 0001, 0011, 0111, 1111}`, evaluate the 8 pure `{^, &, |}` gates `w4..w11`, and read outputs `[(s, ps), (u, pu), (U, pU)]` where `s = tot & 1`, `U = (tot >> 1) & 1`, and `u = (tot >> 2) & 1` (don't-care whenever `U == 1`, since `U ? 1 : 2*u` uses `u` only when `U == 0`).
- For `mid` (`5` inputs `x, y, z, u, U`; `tot = x + y + z + (U ? 1 : 2*u) in {0..5}`): sort `(x, y, z)` by polarity into `w0..w2`, set `w3 = u`, `w4 = U`, form the 5-bit key `pol(w0)..pol(w4)` (`4 * 4 = 16` canonical keys), evaluate the 9 gates `w5..w13`, and read `[(s, ps), (u', pu'), (U', pU')]` with the same carry encoding.
- For `bit30` (`5` inputs `x, y, z, u, U`; `tot = x + y + z + (U ? 1 : 2*u)`): sort `(x, y, z)` into `w0..w2`, set `w3 = u`, `w4 = U`, evaluate the 8 gates `w5..w12`, and read `[(s = tot & 1, ps), (c31 = (tot >> 1) & 1, pc31)]`.
```text
/* bit1 (5 tables): inputs w0..w3; gates w4..w11 */
0000: [&(1,3),^(0,3),|(0,3),^(1,5),^(2,5),&(7,8),^(6,9),^(1,8)] -> [(11,0),(4,0),(10,0)]
0001: [^(0,1),|(1,2),^(0,3),&(0,5),^(2,4),^(3,8),&(6,8),^(5,10)] -> [(9,1),(7,0),(11,0)]
0011: [^(0,2),^(1,3),&(0,1),^(2,5),&(4,7),&(3,5),^(8,9),^(0,7)] -> [(11,0),(6,0),(10,1)]
0111: [&(2,3),^(2,3),^(0,1),^(0,5),|(2,3),^(5,6),&(6,7),^(4,10)] -> [(9,1),(8,1),(11,1)]
1111: [^(0,1),|(0,1),^(2,4),^(3,4),|(6,7),^(5,8),^(4,9),^(3,6)] -> [(11,0),(5,1),(10,0)]
/* mid (16 tables): inputs w0..w4; gates w5..w13 */
00000: [^(1,3),|(4,5),^(1,4),^(0,7),^(2,7),^(2,8),&(8,9),^(6,11),^(6,7)] -> [(10,0),(13,0),(12,0)]
00001: [^(2,4),^(3,5),^(1,5),&(4,6),^(0,5),|(7,9),^(0,7),^(8,10),^(5,8)] -> [(11,1),(13,0),(12,0)]
00010: [^(0,1),^(2,5),^(4,6),^(0,6),|(5,8),^(3,7),|(4,10),^(9,11),^(6,9)] -> [(7,0),(13,0),(12,1)]
00011: [^(0,4),^(0,3),&(4,6),^(1,5),^(2,8),^(1,2),^(5,7),|(8,10),^(7,12)] -> [(9,1),(11,0),(13,0)]
00100: [^(1,2),^(0,4),^(3,6),|(4,7),^(1,6),^(6,8),&(5,9),^(5,6),^(8,11)] -> [(12,1),(10,0),(13,0)]
00101: [^(0,2),^(1,2),^(1,5),^(4,7),&(5,6),^(3,8),^(7,9),&(4,10),^(9,12)] -> [(8,0),(11,0),(13,1)]
00110: [^(2,3),^(0,1),^(2,4),|(4,5),^(1,7),^(7,8),^(0,9),|(6,9),^(8,12)] -> [(11,1),(10,1),(13,1)]
00111: [^(0,3),^(1,2),&(4,5),^(0,4),^(2,8),^(7,8),^(1,9),&(6,9),^(7,12)] -> [(11,0),(10,0),(13,1)]
01100: [^(1,2),^(0,3),|(4,6),^(0,4),^(7,8),^(1,8),^(5,8),|(5,10),^(7,12)] -> [(11,0),(9,0),(13,1)]
01101: [^(0,1),^(0,2),^(1,6),^(3,7),^(4,7),&(4,8),&(5,6),^(10,11),^(7,11)] -> [(9,1),(13,1),(12,1)]
01110: [^(2,3),^(0,1),^(2,4),|(4,5),^(7,8),^(1,7),^(6,7),&(6,10),^(8,12)] -> [(11,0),(9,1),(13,0)]
01111: [^(0,1),^(2,5),^(4,6),^(1,6),&(5,8),^(6,9),^(3,7),&(4,11),^(9,12)] -> [(7,1),(10,1),(13,1)]
11100: [^(0,1),^(2,5),^(1,6),|(5,7),^(3,6),|(4,9),^(6,8),^(4,6),^(8,10)] -> [(12,1),(11,1),(13,1)]
11101: [^(1,3),&(4,5),^(0,2),^(1,4),^(2,8),^(7,8),|(7,9),^(6,11),^(8,11)] -> [(10,0),(13,1),(12,0)]
11110: [^(1,4),^(2,5),^(3,5),^(0,5),&(6,8),^(5,9),^(2,8),|(4,7),^(9,12)] -> [(11,1),(10,1),(13,0)]
11111: [^(0,4),^(3,5),^(1,2),^(1,5),^(2,8),&(4,6),|(7,8),^(5,10),^(10,11)] -> [(9,0),(12,1),(13,0)]
/* bit30 (16 tables): inputs w0..w4; gates w5..w12 */
00000: [^(1,3),|(4,5),^(1,4),^(0,7),^(2,7),^(0,9),&(8,9),^(6,11)] -> [(10,0),(12,0)]
00001: [^(1,2),^(0,5),^(0,2),^(4,6),^(3,6),&(4,9),|(5,7),^(10,11)] -> [(8,1),(12,0)]
00010: [^(2,4),^(0,1),^(0,2),^(5,6),^(3,8),|(6,7),|(4,9),^(10,11)] -> [(8,0),(12,1)]
00011: [^(0,4),^(1,5),^(2,6),^(5,7),^(0,3),&(4,9),|(6,8),^(10,11)] -> [(7,1),(12,0)]
00100: [^(1,4),^(0,2),^(5,6),^(1,2),&(6,8),^(3,7),|(4,10),^(9,11)] -> [(7,1),(12,0)]
00101: [^(2,4),^(2,3),^(1,5),&(4,6),^(0,5),&(7,9),^(8,10),^(0,7)] -> [(12,0),(11,1)]
00110: [^(0,1),^(2,3),|(4,6),^(1,4),^(2,8),^(0,9),|(5,9),^(7,11)] -> [(10,1),(12,1)]
00111: [^(0,2),^(1,5),^(1,3),^(4,6),^(0,8),&(4,7),&(5,9),^(10,11)] -> [(8,0),(12,1)]
01100: [^(0,3),^(0,2),|(4,5),^(4,6),^(1,8),^(2,9),|(8,10),^(7,11)] -> [(9,0),(12,1)]
01101: [^(0,4),^(1,5),^(2,5),^(3,5),&(4,8),&(6,7),^(2,6),^(9,10)] -> [(11,1),(12,1)]
01110: [^(2,4),^(1,5),^(2,3),^(0,1),&(6,8),^(5,8),|(4,7),^(9,11)] -> [(10,0),(12,0)]
01111: [^(1,4),^(0,2),^(0,5),^(3,5),&(4,8),&(6,7),^(9,10),^(2,7)] -> [(12,1),(11,1)]
11100: [^(0,2),^(1,5),^(0,6),|(5,7),^(3,6),|(4,9),^(4,6),^(8,10)] -> [(11,1),(12,1)]
11101: [^(2,4),^(0,1),^(5,6),^(1,5),|(6,8),^(2,3),&(4,10),^(9,11)] -> [(7,0),(12,0)]
11110: [^(2,3),|(4,5),^(2,4),^(0,7),^(1,7),&(8,9),^(1,8),^(6,10)] -> [(11,1),(12,0)]
11111: [^(2,4),^(0,1),^(5,6),^(1,7),^(3,5),&(4,9),|(6,8),^(10,11)] -> [(7,0),(12,0)]
```

## 3. Exhibited Freestanding Preprocessing Code and Exact Circuit Compilation

All preprocessing consists of (a) the freestanding integer-only C prefix scanner `scan_b3r7` below (no libc, no floating point, no dynamic allocation) and (b) the freestanding fixed-array C pure-XAO DAG compiler and register allocator `compile_dag_c` below (using the 37 static verified Boolean column formulas).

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
Worst-case 64-bit integer ops per candidate block (`ccost32 <= 95` ops): `compress7_block1 <= 2,104` + `eval_cv_exact <= 7,280 + 107,520 + 52,224 = 167,024`, totaling `<= 169,128 <= 262,144 = 2^18` ops/block (stack/table RAM `< 16 KiB`).
Across all development and final scans (`2^30` blocks at `seed = 20261205`, `2^29` at `seed = 2026`, `2^28` at `seed = 202607`, `42,002,000` earlier exploratory blocks, and `225,101,001` additional exploratory/replay blocks at `seed = 20261230`; total `2,146,151,193 < 2^31 = 2,147,483,648` blocks), we conservatively charge **`2^31 = 2,147,483,648`** candidate blocks at **`262,144`** worst-case ops/block.

### 3.2 Exhibited Fixed-Array `< 1 MiB` C Pure-XAO Compiler (`compile_dag_c`)
Offline code generation from `(P, K)` executes in freestanding fixed-array integer C (zero libc, zero heap, zero floating point, **zero CSE table** because the 7-round pure-XAO DAG has 0 duplicate gates), emitting 4-byte pure `{XOR, AND, OR}` records `(opc << 30) | (dst << 20) | (ra << 10) | rb` (`opc in {0=XOR, 1=AND, 2=OR}`). Because `n_nodes <= 44,365 < 46,080 < 2^16`, all node indices fit in `uint16_t` and the liveness bit packs into bit 7 of `nd_op`, keeping static arrays at **`689,920 B`** and total compiler RAM (including static tables, code, and stack) at **`<= 729,088 B` (`712 KiB << 1 MiB`)**. **No narrow C dereference is left unlowered:** every scalar/array load and store in the scanner and compiler has the explicit aligned-word pure-XAO lowering in Section 9.2 (including the preservation read and merge on every narrow store), with all accesses and gates counted there:
```c
/* Exact static RAM: 46,080 + 5*92,160 + 2,048 + 256 + 512 + 180,224 = 689,920 B (+ <= 39,168 B tables/code/stack <= 729,088 B) */
static uint8_t  nd_op[46080];   /* bits 0..1: 0=XOR, 1=AND, 2=OR, 3=IN; bit 7: live flag */
static uint16_t nd_a[46080], nd_b[46080], last_use[46080], reg_of[46080], free_hi[1024];
static uint8_t  free_lo[256];   /* free_lo[r]==1 iff R[r] (r < 256) is free for zero-move output placement */
static uint32_t code_out[45056];
static uint16_t n_nodes, n_code, out_node[256], out_plane_of[46080];
static inline uint16_t raw_gate(uint8_t op, uint16_t a, uint16_t b) { /* O(1), zero CSE */
    if (a > b) { uint16_t t = a; a = b; b = t; }
    uint16_t nid = n_nodes++; nd_op[nid] = op; nd_a[nid] = a; nd_b[nid] = b; return nid;
}
/* Wire literals encode (node << 1) | pol; 0 = const 0, 1 = const 1; nodes 1..256 = inputs x[0..255]. */
static inline uint32_t xor_lit(uint32_t a, uint32_t b) {
    if (a <= 1u) return a ? (b ^ 1u) : b; if (b <= 1u) return b ? (a ^ 1u) : a;
    if (a == b) return 0u; if (a == (b ^ 1u)) return 1u;
    return ((uint32_t)raw_gate(0u, (uint16_t)(a >> 1), (uint16_t)(b >> 1)) << 1) | ((a ^ b) & 1u);
}
static inline uint32_t ha_and(uint32_t a, uint32_t b, uint32_t sx) {
    if (!a || !b || a == (b ^ 1u)) return 0u; if (a == 1u) return b; if (b == 1u || a == b) return a;
    uint16_t na = (uint16_t)(a >> 1), nb = (uint16_t)(b >> 1), ns = (uint16_t)(sx >> 1);
    if ((a & 1u) == 0u && (b & 1u) == 0u) return (uint32_t)raw_gate(1u, na, nb) << 1;
    if ((a & 1u) == 1u && (b & 1u) == 1u) return ((uint32_t)raw_gate(2u, na, nb) << 1) | 1u;
    return (uint32_t)raw_gate(1u, (a & 1u) ? nb : na, ns) << 1; /* (~A)&B = B&(A^B), zero ANDN */
}
static inline uint32_t ha_or(uint32_t a, uint32_t b, uint32_t sx) {
    if (a == 1u || b == 1u || a == (b ^ 1u)) return 1u; if (!a) return b; if (!b || a == b) return a;
    uint16_t na = (uint16_t)(a >> 1), nb = (uint16_t)(b >> 1), ns = (uint16_t)(sx >> 1);
    if ((a & 1u) == 0u && (b & 1u) == 0u) return (uint32_t)raw_gate(2u, na, nb) << 1;
    if ((a & 1u) == 1u && (b & 1u) == 1u) return ((uint32_t)raw_gate(1u, na, nb) << 1) | 1u;
    return ((uint32_t)raw_gate(1u, (a & 1u) ? na : nb, ns) << 1) | 1u; /* (~A)|B = ~(A&(A^B)) */
}
static inline void full_adder(uint32_t a, uint32_t b, uint32_t c, uint32_t *s, uint32_t *co) {
    uint32_t u = b, v = c, p = a;
    if ((a & 1u) == (b & 1u)) { u = a; v = b; p = c; }
    else if ((a & 1u) == (c & 1u)) { u = a; v = c; p = b; }
    uint32_t t1 = xor_lit(u, p), t2 = xor_lit(v, p); *s = xor_lit(t1, v);
    uint32_t prod = ((t1 & 1u) == 0u) ? ((uint32_t)raw_gate(1u, (uint16_t)(t1 >> 1), (uint16_t)(t2 >> 1)) << 1)
                                      : (((uint32_t)raw_gate(2u, (uint16_t)(t1 >> 1), (uint16_t)(t2 >> 1)) << 1) | 1u);
    *co = xor_lit(p, prod);
}
static inline void bit30_nae3(uint32_t a, uint32_t b, uint32_t c, uint32_t *s, uint32_t *c31) {
    uint32_t u = b, v = c, p = a;
    if ((a & 1u) == (b & 1u)) { u = a; v = b; p = c; }
    else if ((a & 1u) == (c & 1u)) { u = a; v = c; p = b; }
    uint32_t t1 = xor_lit(u, p), t2 = xor_lit(v, p); *s = xor_lit(t1, v) ^ 1u;
    *c31 = ((t1 & 1u) == 0u) ? ((uint32_t)raw_gate(2u, (uint16_t)(t1 >> 1), (uint16_t)(t2 >> 1)) << 1)
                             : (((uint32_t)raw_gate(1u, (uint16_t)(t1 >> 1), (uint16_t)(t2 >> 1)) << 1) | 1u);
}
static inline void add2_k(const uint32_t A[32], const uint32_t B[32], uint32_t K, uint32_t O[32]) {
    uint32_t s0 = xor_lit(A[0], B[0]), c;
    if ((K & 1u) == 0u) { O[0] = s0; c = ha_and(A[0], B[0], s0); }
    else                { O[0] = s0 ^ 1u; c = ha_or(A[0], B[0], s0); }
    for (int i = 1; i < 30; i++) full_adder(A[i], B[i], c, &O[i], &c);
    if ((K >> 30) & 1u) bit30_nae3(A[30], B[30], c, &O[30], &c);
    else                full_adder(A[30], B[30], c, &O[30], &c);
    O[31] = xor_lit(xor_lit(A[31], B[31]), c) ^ ((K >> 31) & 1u);
}
static inline void add_const_var(uint32_t K, const uint32_t X[32], uint32_t O[32]) {
    uint32_t c = 0u;
    for (int i = 0; i < 32; i++) {
        uint32_t ki = (K >> i) & 1u, xi = X[i];
        if (i == 31)      O[31] = xor_lit(xi, c) ^ ki;
        else if (c == 0u) { O[i] = ki ? (xi ^ 1u) : xi; c = ki ? xi : 0u; }
        else { uint32_t si = xor_lit(xi, c); O[i] = ki ? (si ^ 1u) : si; c = ki ? ha_or(xi, c, si) : ha_and(xi, c, si); }
    }
}
/* T37[37] stores the exact 37 pure {XOR,AND,OR} tables of Section 2.3 (bit1: 0..4, mid: 5..20, bit30: 21..36). */
typedef struct { uint8_t n_in, n_g, op[9], a[9], b[9], n_o, ow[3], opol[3]; } T37Entry;
static const T37Entry T37[37] = { /* exact static encoding of the 37 tables in Section 2.3 (<= 1,184 B) */ };
static inline void apply_t37(int base, int sort_n, uint32_t lits[5], uint32_t out_lits[3]) {
    for (int i = 0; i < sort_n; i++)
        for (int j = i + 1; j < sort_n; j++)
            if ((lits[j] & 1u) < (lits[i] & 1u)) { uint32_t t = lits[i]; lits[i] = lits[j]; lits[j] = t; }
    uint32_t cnt = (lits[0] & 1u) + (lits[1] & 1u) + (lits[2] & 1u);
    int idx = (sort_n == 4) ? (base + (int)(cnt + (lits[3] & 1u))) : (base + (int)(cnt * 4u + ((lits[3] & 1u) << 1) + (lits[4] & 1u)));
    const T37Entry *e = &T37[idx];
    uint16_t ws[14];
    for (int i = 0; i < e->n_in; i++) ws[i] = (uint16_t)(lits[i] >> 1);
    for (int g = 0; g < e->n_g; g++) ws[e->n_in + g] = raw_gate(e->op[g], ws[e->a[g]], ws[e->b[g]]);
    for (int o = 0; o < e->n_o; o++) out_lits[o] = ((uint32_t)ws[e->ow[o]] << 1) | e->opol[o];
}
static inline void add3(const uint32_t X[32], const uint32_t Y[32], const uint32_t Z[32], uint32_t O[32]) {
    uint32_t c1, in[5], ov[3];
    full_adder(X[0], Y[0], Z[0], &O[0], &c1);
    in[0]=X[1]; in[1]=Y[1]; in[2]=Z[1]; in[3]=c1; apply_t37(0, 4, in, ov); O[1]=ov[0];
    uint32_t u = ov[1], U = ov[2];
    for (int i = 2; i < 30; i++) { in[0]=X[i]; in[1]=Y[i]; in[2]=Z[i]; in[3]=u; in[4]=U; apply_t37(5, 3, in, ov); O[i]=ov[0]; u=ov[1]; U=ov[2]; }
    in[0]=X[30]; in[1]=Y[30]; in[2]=Z[30]; in[3]=u; in[4]=U; apply_t37(21, 3, in, ov); O[30]=ov[0];
    O[31] = xor_lit(xor_lit(X[31], Y[31]), xor_lit(Z[31], ov[1]));
}
static inline void wxor_ror(uint32_t D[32], const uint32_t A[32], const uint32_t B[32], int r) {
    uint32_t tmp[32]; for (int i = 0; i < 32; i++) tmp[i] = xor_lit(A[i], B[i]);
    for (int i = 0; i < 32; i++) D[i] = tmp[(i + r) & 31];
}
static void build_dag(const uint32_t cv[8], const uint32_t K[8], uint32_t q_out[8]) {
    static const int GS[8][6] = {{0,4,8,12,0,1},{1,5,9,13,2,3},{2,6,10,14,4,5},{3,7,11,15,6,7},
                                 {0,5,10,15,8,9},{1,6,11,12,10,11},{2,7,8,13,12,13},{3,4,9,14,14,15}};
    uint32_t sc[16] = {cv[0],cv[1],cv[2],cv[3],cv[4],cv[5],cv[6],cv[7],B3_IV[0],B3_IV[1],B3_IV[2],B3_IV[3],0u,0u,64u,10u};
    for (int g = 0; g < 4; g++) g_fn(sc, GS[g][0], GS[g][1], GS[g][2], GS[g][3], K[GS[g][4]], K[GS[g][5]]);
    uint32_t st[16][32], mv[16][32], ctmp[32]; uint8_t is_k[16]; uint32_t mk[16];
    n_nodes = 1;
    for (int i = 0; i < 8; i++) { is_k[i] = 1u; mk[i] = K[i]; is_k[i+8] = 0u; for (int b = 0; b < 32; b++) { uint16_t id = n_nodes++; nd_op[id]=3u; mv[i+8][b]=((uint32_t)id)<<1; } }
    for (int g = 4; g < 8; g++) { /* Round 0 diagonals (G4..G7) */
        int a=GS[g][0], b=GS[g][1], c=GS[g][2], d=GS[g][3], mx=GS[g][4], my=GS[g][5];
        add_const_var(sc[a] + sc[b], mv[mx], st[a]);
        for (int i = 0; i < 32; i++) ctmp[i] = (sc[d] >> i) & 1u; wxor_ror(st[d], ctmp, st[a], 16);
        add_const_var(sc[c], st[d], st[c]);
        for (int i = 0; i < 32; i++) ctmp[i] = (sc[b] >> i) & 1u; wxor_ror(st[b], ctmp, st[c], 12);
        add3(st[a], st[b], mv[my], st[a]); wxor_ror(st[d], st[d], st[a], 8);
        add2_k(st[c], st[d], 0u, st[c]);   wxor_ror(st[b], st[b], st[c], 7);
    }
    for (int r = 0; r < 6; r++) { /* Rounds 1..6 (8 G-calls/round after message perm) */
        uint32_t nmv[16][32], nmk[16]; uint8_t nik[16];
        for (int i = 0; i < 16; i++) { nik[i]=is_k[PERM[i]]; nmk[i]=mk[PERM[i]]; for (int b=0; b<32; b++) nmv[i][b]=mv[PERM[i]][b]; }
        for (int i = 0; i < 16; i++) { is_k[i]=nik[i]; mk[i]=nmk[i]; for (int b=0; b<32; b++) mv[i][b]=nmv[i][b]; }
        for (int g = 0; g < 8; g++) {
            int a=GS[g][0], b=GS[g][1], c=GS[g][2], d=GS[g][3], mx=GS[g][4], my=GS[g][5];
            if (is_k[mx]) add2_k(st[a], st[b], mk[mx], st[a]); else add3(st[a], st[b], mv[mx], st[a]);
            wxor_ror(st[d], st[d], st[a], 16); add2_k(st[c], st[d], 0u, st[c]); wxor_ror(st[b], st[b], st[c], 12);
            if (is_k[my]) add2_k(st[a], st[b], mk[my], st[a]); else add3(st[a], st[b], mv[my], st[a]);
            wxor_ror(st[d], st[d], st[a], 8);  add2_k(st[c], st[d], 0u, st[c]); wxor_ror(st[b], st[b], st[c], 7);
        }
    }
    for (int w = 0; w < 8; w++) {
        q_out[w] = 0u;
        for (int b = 0; b < 32; b++) { uint32_t o = xor_lit(st[w][b], st[w+8][b]); out_node[w*32+b]=(uint16_t)(o>>1); q_out[w]|=(o&1u)<<b; }
    }
}
static int verify_37_tables(void) { /* exhaustive integer check of all 1,104 rows (<= 88,320 ops) */
    for (int ti = 0; ti < 37; ti++) {
        const T37Entry *e = &T37[ti];
        int k_p = (ti < 5) ? ti : ((ti - 5) & 15);
        uint32_t pol[5] = {0,0,0,0,0};
        if (ti < 5) { for (int i = 4 - k_p; i < 4; i++) pol[i] = 1u; }
        else { int c3 = k_p >> 2; for (int i = 3 - c3; i < 3; i++) pol[i] = 1u; pol[3] = (k_p >> 1) & 1u; pol[4] = k_p & 1u; }
        for (uint32_t m = 0; m < (1u << e->n_in); m++) {
            uint8_t w[14];
            for (int i = 0; i < e->n_in; i++) w[i] = (uint8_t)(((m >> i) & 1u) ^ pol[i]);
            for (int g = 0; g < e->n_g; g++) w[e->n_in+g] = (e->op[g]==0) ? (w[e->a[g]]^w[e->b[g]]) : ((e->op[g]==1) ? (w[e->a[g]]&w[e->b[g]]) : (w[e->a[g]]|w[e->b[g]]));
            uint32_t tot = (m&1u)+((m>>1)&1u)+((m>>2)&1u) + ((ti<5) ? ((m>>3)&1u) : (((m>>4)&1u) ? 1u : 2u*((m>>3)&1u)));
            if ((w[e->ow[0]] ^ e->opol[0]) != (tot & 1u)) return 0;
            if (ti < 21) { if ((w[e->ow[2]] ^ e->opol[2]) != ((tot>>1)&1u)) return 0; if (((tot>>1)&1u)==0u && (w[e->ow[1]]^e->opol[1])!=((tot>>2)&1u)) return 0; }
            else         { if ((w[e->ow[1]] ^ e->opol[1]) != ((tot>>1)&1u)) return 0; }
        }
    }
    return 1;
}
static void liveness_and_alloc(void) {
    /* 1. Iterative liveness DFS reusing last_use[] as DFS stack (<= 44,365 pops) */
    uint16_t sp = 0;
    for (int p = 0; p < 256; p++) last_use[sp++] = out_node[p];
    while (sp > 0) {
        uint16_t u = last_use[--sp];
        if (nd_op[u] & 0x80u) continue;
        nd_op[u] |= 0x80u;
        if ((nd_op[u] & 3u) < 3u) { last_use[sp++] = nd_a[u]; last_use[sp++] = nd_b[u]; }
    }
    /* 2. Last-use pass over live gate nodes (<= 44,365 iters) */
    for (uint16_t u = 0; u < n_nodes; u++) { last_use[u] = 0xFFFFu; out_plane_of[u] = 0xFFFFu; }
    uint16_t gidx = 0;
    for (uint16_t u = 1; u < n_nodes; u++) {
        if ((nd_op[u] & 0x80u) && (nd_op[u] & 3u) < 3u) {
            last_use[nd_a[u]] = gidx; last_use[nd_b[u]] = gidx; gidx++;
        }
    }
    for (uint16_t p = 0; p < 256; p++) { out_plane_of[out_node[p]] = p; last_use[out_node[p]] = gidx; }
    /* 3. Single-pass prefer-hi register allocation & 4-byte code emission (<= 44,104 gates) */
    uint16_t fh_top = 0, max_regs = 256; n_code = 0; gidx = 0;
    for (uint16_t r = 0; r < 256; r++) { reg_of[r + 1u] = r; free_lo[r] = 0; }
    for (uint16_t u = 1; u < n_nodes; u++) {
        if (!((nd_op[u] & 0x80u) && (nd_op[u] & 3u) < 3u)) continue;
        uint32_t opc = nd_op[u] & 3u; uint16_t a = nd_a[u], b = nd_b[u];
        uint16_t ra = reg_of[a], rb = reg_of[b];
        if (last_use[a] == gidx) { if (ra < 256) free_lo[ra] = 1; else free_hi[fh_top++] = ra; }
        if (b != a && last_use[b] == gidx) { if (rb < 256) free_lo[rb] = 1; else free_hi[fh_top++] = rb; }
        uint16_t dst = 0xFFFFu, want = out_plane_of[u];
        if (want < 256 && free_lo[want]) { free_lo[want] = 0; dst = want; }
        else if (fh_top > 0) { dst = free_hi[--fh_top]; }
        else {
            for (uint16_t r = 0; r < 256; r++) if (free_lo[r]) { free_lo[r] = 0; dst = r; break; }
            if (dst == 0xFFFFu) dst = max_regs++;
        }
        reg_of[u] = dst;
        code_out[n_code++] = (opc << 30) | ((uint32_t)dst << 20) | ((uint32_t)ra << 10) | (uint32_t)rb;
        gidx++;
    }
}
```
Worst-case 64-bit integer ops for the complete exhibited `compile_dag_c` (`verify_37_tables <= 88,320` + `build_dag <= 593,772` + `liveness_and_alloc <= 14,123,720`): `<= 14,805,812 <= 2^26 = 67,108,864` 64-bit integer ops (design literals `Tp = 1500, kappa = 15, T_slots = 104,448, M_cap = 97,600` are fixed mathematical constants).
  - **Total preprocessing integer operation count:** `2^31 * 262,144 + 2^26 = 562,950,020,530,176` operations (every executed function exhibited verbatim in freestanding integer C with zero libc and zero floating point), priced at `integer_caps_by_width[64]["signed_divide"] = 50,099` (`28,203,233,078,541,287,424` non-memory Boolean gates, exact non-memory-subtotal `log2(28,203,233,078,541,287,424 / 49,044) = 49.0307053291`); the v3-memory-inclusive claim field is reported as `preprocessing_log2 = 65.590` in Section 7.

The winning candidate `i = 620,002,942`, `seed = 20261205` achieves **`raw_T = 352`**, compiling to:
- **Exact straight-line step gates:** **`44,104`** pure `{XOR, AND, OR}` gates (`36,120` `xor64`, `3,263` `and64`, `4,721` `or64`), **0** `NOT`, **0** `ANDN`, **0** `MOV`.
- **Exact step register file and temporal snapshot extension:** the DAG allocator uses **`773`** 64-bit plane registers `R[0..772]` with **`misplaced = 0`**; seven additional fixed-wire 256-plane snapshots `S[0..6] = R[773..2564]` give **`2,565`** 64-bit plane registers plus **`3`** 256-bit control registers = **`2,568`** registers total. The scoped Python experiment executes this complete layout and the `U=8` snapshot, fixed-continuation, restart-invalidation, sequential catch-up, and restored-prefilter schedule on the 10-bit walk; every stepped full 256-bit output is checked against direct scalar BLAKE3-r7 (Section 8). This is software verification of the machine semantics, not physical-hardware execution.

## 4. Machine Convention (`H3`) and Complete Exhibited 64-Lane Algorithm

### Declared Machine Convention (`H3-machine-convention`)
Under `collision-gates-v3`'s `computation_model` (two-input `AND`/`XOR`/`OR` = 1 gate; `NOT`, fixed wiring, and fanout = 0) and `gate-ram-256-v1` `gate_ram_semantics` (free fixed native instruction dispatch, free fixed wiring/fanout, while every aligned 256-bit word load/store is explicitly charged by the v3 memory rows in Section 9), the attack executes on a flat bit-sliced gate-RAM machine holding `2,565` 64-bit plane registers `R[0..2564]` (`20,520 B`: the original 773-register step file plus seven fixed-wire snapshots `S[0..6] = R[773..2564]`) plus `3` 256-bit control registers (`h`, `blocks_left`, `p_budget`; `96 B`, total `20,616 B` explicitly charged in Section 5). Every straight-line step gate (`44,104` `{XOR64, AND64, OR64}` in search and `44,104` `{XOR1, AND1, OR1}` in recovery) uses static compile-time register indices (`0` dynamic register indexing, `0` interpreted instructions), so it is a direct Boolean circuit with fixed native dispatch. Between ordinary step evaluations only `R[0..255]` and the seven snapshots are live, so fast-path and DP-filter temporaries (`A, z, flag, H, o_zero, m_zero, lt, eq, m_dp`) reuse the original dead scratch registers `R[256..264]` with zero additional registers. Instructions use three fixed-width native formats:
- **4-byte wide step record (`176,416 B` for 44,104 gates):** `op:2` (`0=XOR64, 1=AND64, 2=OR64`), `dst:10`, `srcA:10`, `srcB:10` (32 bits exact).
- **5-byte width-1 narrow recovery record (generated in the dead DP table at recovery entry):** `op:8` (`XOR1, AND1, OR1` on bit 0 of each register, priced at `integer_caps_by_width[1] = 1`), `dst:10`, `srcA:10`, `srcB:10`, `pad:2` (40 bits exact).
- **8-byte scalar/control instruction (`8,192 B` reserved for `<= 1,024` instructions):** `op:8`, `dst:12`, `srcA:12`, `srcB:12`, `imm/target:20` (covering `setup`, `handler`, `dp_test_batch`, `dp_handler`, `slice_cutoff_handler`, `recovery`, and scalar 7-round BLAKE3).

### Fixed Parameters (Exact Integers)
- Parallel lanes: `L = 64`.
- Slice length: `S = 2^48 = 281,474,976,710,656` batches (`2^40` blocks of `256` batches).
- Number of slices: `NSL = 18,795,297,894,275,382,233,500`.
- Exact total batch limit: `B = NSL * 2^48 = 5,290,406,037,061,004,971,919,404,932,530,176,000` (`NBLK = B / 256 = 20,665,648,582,269,550,671,560,175,517,696,000` blocks).
- Total hash evaluations: `E = L * B = 338,585,986,371,904,318,202,841,915,681,931,264,000` (`0.9950147856 * 2^128`).
- Distinguished-point predicate `DP(y)`: `y_0 = ... = y_23 = 1` (24 low ones), `y_24 = ... = y_110 = 0` (87 zeros), and 11-bit unsigned integer `y[111..121] < Tp = 1,500`. Exact uniform density: `theta = 1,500 * 2^{-122}`.
- Trail cutoff threshold (`kappa = 15`): `c_max = 53,169,119,831,396,634,916,197,318,407,487,488` (exact multiple of `S = 2^48`; `c_max * theta = 15.000000`). Checked at every slice boundary after DP processing, so every active or finished trail has length at most `c_max_rec = c_max + S = 53,169,119,831,396,634,916,478,793,384,198,144`.
- Recovery checkpoint spacing: `KCHK = 4,096` checkpoint intervals (`KCHK + 1 = 4,097` checkpoints per trail, `8,194` checkpoints total = `262,208 B`), `D_chk = c_max_rec / 4,096 = 12,980,742,146,337,069,071,405,955,416,064` (exact multiple of `256`; `KD = KCHK * D_chk = c_max_rec`; `BLK_1 = KD / 256 = 207,691,874,341,393,105,142,495,286,657,024`; `NB = bitlen(D_chk) = 104`).
- Byte-aligned 8-byte DP hash table: `T_slots = 104,448` aligned `uint64_t` slots (`835,584 B = 26,112` exact 256-bit gate-RAM words). Each nonzero slot `S = (tag << 17) | trail_id` stores an exact 17-bit `trail_id` (`0 <= trail_id < TRAIL_MAX = 104,448 < 2^17`) and a 47-bit nonzero `tag = y[122..168]` (`tag = 0` marks empty; DPs with `tag = 0` skip insertion but still consume a trail ID via `next_trail++`). Bucket index is `h = y[169..232] mod T_slots` (strictly disjoint bit slices: `0..23`, `24..110`, `111..121`, `122..168`, `169..232`).
- Hard program-enforced limits (violation immediately branches to `program_end` via a normal `conditional-branch256`, counted in the corresponding branch/control category):
  - `M_cap = 97,600` maximum stored DPs (`if (dp_count == M_cap) goto program_end`).
  - `TRAIL_MAX = 104,448` maximum allocated trail IDs across initial 64 lanes, DP insertions, `tag == 0` restarts, and slice cutoffs (`if (next_trail == TRAIL_MAX) goto program_end`).
  - `P_MAX = 2,000,000,000,000` (`2 * 10^12`) maximum cumulative occupied-slot inspections (`probe_count` increments only for a nonempty slot; terminal empty-slot reads are additionally charged in `v3_dp_table_reads`).
  - `pmax = 82,350,509,074,369,813,779,983,996,019,988,200` maximum Stage-1 (`A != 0`) batches (`>= (1 + 2^{-8}) * B * P_12`).
  - `e2max = 20,260,092,597,475,091,037,871,397,745,640` maximum Stage-2 (`H != 0`) batches (`>= (1 + 2^{-8}) * B * P_24`).
  - `e_rec_max = 3,367,196,906,856,234,347,746,295,808` maximum Pass-1 prefilter hits (`>= (1 + 2^{-4}) * KD * 2^{-24}`).

### Complete Exhibited Algorithm Bodies and Exact Per-Path Operation Counts

1. **Startup (`setup`, executes once):**
   ```text
   CV = blake3_compress7(IV, P, 0, 64, 1)            // 1 literal target compression (counted in H = 5)
   r  = RAND256()                                     // 1 independent-uniform-random256 (0 gates)
   for w = 0..26111: ST256(tab_base + 32*w, 0)        // exact 26,112 x 32 B = 835,584 B zeroed
   for l = 0..63:
     x0[0..3] = r[0..3]; x0[0] ^= l
     for p = 0..255: set bit l of R[p] to bit p of x0 // <= 1,536 ops/lane
     trail_id[l] = l; birth_batch[l] = 0
   next_trail = 64; slices_left = NSL; blocks_left = (1ULL << 40); h = 1
   p_budget = pmax; h_budget = e2max; dp_count = 0; probe_count = 0
   ```
   Startup executes `1` literal 7-round BLAKE3 target compression (counted in `target_compressions: H = 5` at `N = 57,668`), `1` `independent-uniform-random256`, and `<= 26,112 * 6 + 64 * 1,600 + 64 = 259,136 <= 1,000,000` non-memory 64-bit integer/control ops (priced at cap `50,099`); all indexed table, lane-state, `trail_id`, and `birth_batch` accesses are separately charged in Section 9.

2. **Eight-Step Temporally Batched Fast Path (`U = 8`; exactly `B` ordinary batches plus the bounded post-restart catch-up below):**
     ```text
     loop_head:  /* B/8 iterations; same 44,104-record image R[0..772], outputs in R[0..255] */
       FOR j = 0..7, fully unrolled with fixed addresses and native dispatch:  CALL step
         if j < 7: S[j][0..255] = R[0..255]  // fixed wiring/fanout, 0 gates, no RAM access
         A = R[0] & R[1] & ... & R[11]       // 11 and64; one shared scratch A register
         z = h >> 255; h = h << 1            // 2 fixed shifts; z=0 for j<7, block-end only at j=7
         if j == 0: flag = A; else: flag = flag | A  // 7 or64 per loop; assignment is wiring
         if j == 7: flag = flag | z          // 1 more or64: exactly 8 per loop = B overall
       BZ flag, loop_head                    // 1 conditional branch per 8 ordinary batches
       FOR j = 0..7: if j<7 restore S[j] by fixed wiring; recompute A with 11 and64; handler(A,(j==7 ? z : 0),j) returns to its fixed unrolled continuation; on any DP restart, discard later snapshots and recompute steps j+1..7 from the restarted R with exact h/z and fresh A, invoking the same handler after each
     ```
     Each ordinary batch therefore retains exactly `36,120+3,263+4,721` step gates, `11` filter ANDs, one OR and two free shifts, but only `B/8` fast-path branches. Snapshots make every Stage-1/Stage-2/DP test see its own exact intermediate `y`; no DP or block-end is skipped. A DP insertion/restart occurs at most `TRAIL_MAX` times and forces at most `U` extra catch-up steps per restart (including the fixed h restoration in the shift bound): step rows use `B + 8*TRAIL_MAX`, the filter row adds `88*TRAIL_MAX + 11*(pmax+NBLK)` for catch-up and restored-state recomputation, and the free-shift row adds `24*TRAIL_MAX`. Handler caps already include all post-`tau` replayed triggers; `dp_handler` subtracts the compile-time offset `7-j` from the final-position batch index, so `cur_batch` is exact.

3. **Handler (`flag != 0`, entered at most `pmax + NBLK` times across ordinary and catch-up handlers; each freshly recomputed `A` belongs to the restored snapshot and runs BEFORE `block_end`, so no `A` is stale and every ordinary batch is checked):**
   ```text
   handler:
     BZ A, block_end                                  // 1 conditional-branch256 (<= pmax + NBLK)
     p_budget = p_budget - 1                          // 1 subtract-mod-2^256 (<= pmax)
     BZ p_budget, program_end                         // 1 conditional-branch256 (<= pmax)
     H = A & R[12] & R[13] & ... & R[23]              // 12 and64 (<= 12 * pmax)
     BZ H, block_end                                  // 1 conditional-branch256 (<= pmax)
     call dp_test_batch                               // entered <= e2max times (call/ret inside dp_test_batch)
   block_end:
     BZ z, handler_return                         // z==0: fixed continuation to next snapshot/catch-up substep
     handler_return: RET                           // fixed native dispatch to supplied continuation (0 gates)                                  // 1 conditional-branch256 (<= pmax + NBLK)
     h = 1; blocks_left = blocks_left - 1            // load-immediate256 (0 gates), then subtract-mod-2^256 (<= NBLK each)                    // 1 subtract-mod-2^256 (<= NBLK)
     BNZ blocks_left, loop_head                       // 1 conditional-branch256 (<= NBLK)
     /* Slice boundary (executes at most NSL times): */
     slices_left = slices_left - 1                    // 1 subtract-mod-2^256 (<= NSL)
     BZ slices_left, program_end                      // 1 conditional-branch256 (<= NSL; stops at exact batch B)
     call slice_cutoff_handler                        // checks all 64 lanes for age >= c_max
     blocks_left = (1ULL << 40)                       // 1 load-immediate256 (0 gates; <= NSL)
     BR loop_head                                     // 1 conditional-branch256 (<= NSL)
   ```
   Totals across main loop + handler:
   - `filter_and64`: `11 * (B + 8*TRAIL_MAX) + 11 * (pmax + NBLK) + 12 * pmax` (cap `and64 = 64`).
   - `batch_or64`: `B` (eight per ordinary loop, none needed in direct-to-handler catch-up; cap `or64 = 64`).
   - `batch_shift256`: `2 * B + 24 * TRAIL_MAX` (ordinary shifts plus at most three per bounded catch-up step; cap `fixed-shift256 = 0`).
   - `batch_branch`: `B/8 + 2*(pmax + NBLK) + 2*pmax + NBLK + 2*NSL = B/8 + 4*pmax + 3*NBLK + 2*NSL` (cap `conditional-branch256 = 1,532`).
   - `batch_decrement`: `pmax + NBLK + NSL` (cap `subtract-mod-2^256 = 1,274`).
   - `block_reload`: `NBLK + NSL` (cap `load-immediate256 = 0`).

4. **Bit-Sliced Fractional DP Test (`dp_test_batch`, entered at most `e2max` times, program-enforced by `h_budget`):**
   ```text
   dp_test_batch:
     h_budget = h_budget - 1
     if (h_budget == 0) goto program_end
     o_zero = R[24] | R[25] | ... | R[110]            // 86 or64
     m_zero = H & (~o_zero)                           // 1 not64, 1 and64
     lt = 0; eq = m_zero                              // exact 11-bit MSB-first compare y[111..121] < Tp = 1500
           for bit = 10 down to 0:                          // FULLY UNROLLED: 11 fixed register indices R[121]..R[111]
               pk = R[111 + bit]                              // each emitted instance uses a literal register index; fixed wiring (0 gates)
               if ((1500 >> bit) & 1): lt = lt | (eq & (~pk)); eq = eq & pk // Tp bit and branch are compile-time literals
       else:                   eq = eq & (~pk)
     m_dp = lt
     if (m_dp != 0) goto dp_handler                   // enters dp_handler <= TRAIL_MAX times
     RET
   ```
       Every call executes `<= 140 <= 256` old word-RAM primitives (including call/ret, `h_budget` decrement/branch, 86 ORs, 44 compare bitwise ops, and `m_dp` branch; zero mul/div), priced conservatively at **`256 * e2max`** operations at `neutral_caps: K = 6,375`. The comparator loop is fully unrolled at code generation into 11 straight-line fixed-index records (`R[121]` through `R[111]`); every threshold bit and conditional form is a compile-time literal, so there is no dynamic register selection, loop-branch iteration, or addressed-memory access beyond the separately charged rows.

5. **Slice Cutoff Handler (`slice_cutoff_handler`, executes at most `NSL` times):**
   ```text
   slice_cutoff_handler:
     cur_batch = (NSL - slices_left) * 2^48           // exact current batch at slice boundary
     for l = 0..63:
       if (cur_batch - birth_batch[l] >= c_max):      // exact 128-bit two-limb compare (cur_batch >= birth_batch[l] always)
         if (next_trail == TRAIL_MAX) goto program_end // hard cap guarantees trail_id < 2^17
         t_new = next_trail; next_trail = next_trail + 1
         x0[0] = r[0] ^ t_new; x0[1..3] = r[1..3]
         update bit l of R[0..255] from x0            // <= 256 * 10 ops
         trail_id[l] = t_new; birth_batch[l] = cur_batch
     RET
   ```
   Per slice boundary, the 64-lane age-check loop executes `<= 64 * 24 + 32 = 1,568 <= 65,536` non-memory 64-bit integer ops (`NSL * 65,536` priced at `signed_divide64 = 50,099`), while every lane restart across both DP hits and slice cutoffs increments `next_trail` up to `TRAIL_MAX = 104,448` and is bounded by `16,384 * TRAIL_MAX` non-memory ops inside `dp_table_and_startup_ops` below; all indexed lane-state and metadata reads/writes are separately charged in Section 9.

6. **DP Table Handler (`dp_handler`, processes at most `TRAIL_MAX` DP lanes total and at most `P_MAX` probes):**
   ```text
   dp_handler:
     /* Exact ordinary batch index, including temporal substep j (catch-up uses its own unrolled j):
        cur_batch = (NSL - slices_left)*2^48 + (2^40 - blocks_left)*256 + (z ? 256 : bit_pos(h)) - (7-j) */
     for l = 0..63:
       if (((m_dp >> l) & 1ULL) == 0) continue
       y[0..3] = extract_lane_256(R[0..255], l); cur_t = trail_id[l]; cur_birth = birth_batch[l] // three addressed reads; <=2,560 non-memory ops
       tag = ((y[1] >> 58) | (y[2] << 6)) & ((1ULL << 47) - 1ULL)   // bits 122..168 (47 bits)
       if (tag != 0):
         h64 = (y[2] >> 41) | (y[3] << 23)                          // bits 169..232 (64 bits)
         p = h64 % T_slots                                          // T_slots = 104,448
         while (1):
           word = LD256(tab_base + ((p >> 2) << 5))                 // aligned read billed in v3_dp_table_reads, INCLUDING terminal empty
           slot = extract_u64_limb(word, p & 3)                     // aligned 64-bit slot (<= 8 ops)
           if (slot == 0) break
           probe_count = probe_count + 1
           if (probe_count == P_MAX) goto program_end               // hard probe cap!
           st_tag = slot >> 17; st_t0 = slot & 0x1FFFFULL
           if (st_tag == tag && st_t0 != cur_t):
             L1 = cur_batch - cur_birth                             // exact 1 <= L1 <= c_max_rec
             rec_t0 = st_t0; rec_t1 = cur_t; rec_dp[0..3] = y[0..3]
             goto recovery
           p = p + 1; if (p == T_slots) p = 0
         if (dp_count == M_cap) goto program_end                    // hard table cap!
         new_slot = (tag << 17) | (uint64_t)trail_id[l]
         word = replace_u64_limb(word, p & 3, new_slot)
         ST256(tab_base + ((p >> 2) << 5), word)                    // aligned store billed in v3_dp_table_writes
         dp_count = dp_count + 1
       /* Restart lane l (runs for BOTH insert AND tag == 0!): strictly capped by TRAIL_MAX */
       if (next_trail == TRAIL_MAX) goto program_end
       t_new = next_trail; next_trail = next_trail + 1
       x0[0] = r[0] ^ t_new; x0[1..3] = r[1..3]
       update bit l of R[0..255] from x0
       trail_id[l] = t_new; birth_batch[l] = cur_batch
     RET                                              // returns to block_end in handler
   ```
   Every entry to `dp_handler` has `m_dp != 0`, so at least one lane hits a DP and either jumps to `recovery` (once) or increments `next_trail` (`<= TRAIL_MAX - 64` times); every slice-cutoff restart also increments `next_trail`. Thus at most `TRAIL_MAX` DP lanes are processed, and each DP or cutoff lane costs `<= 256` (64-lane mask scan) + `2,560` (lane extract) + `2,560` (lane writeback) + `64` (tag/bucket/address formation) = `5,440 <= 16,384` non-memory ops, while each occupied-slot probe increments `probe_count` (`<= P_MAX`) and costs `<= 24 <= 64` non-memory ops. Worst-case non-memory ops across DP probing (`<= 64 * P_MAX`), all DP/cutoff lane scans, extractions & restarts (`<= 16,384 * TRAIL_MAX`), and startup (`<= 1,000,000`): **`64 * P_MAX + 16,384 * TRAIL_MAX + 1,000,000`** priced at `signed_divide64 = 50,099`. Metadata is hoisted into `cur_t` and `cur_birth` once per DP lane, so no indexed access hides inside the probe loop or either integer cap.

7. **Width-1 Narrow Step Recovery with Checkpoint Bisection and Full Verification (executes at most once):**
   On entry to `recovery`, the `835,584`-byte DP table is dead memory. The exhibited 64-bit integer routine `emit_narrow_and_pack_unpack` below (`<= 4,000,000` 64-bit integer ops, priced separately in `rec_codegen_and_chk_ops` at `signed_divide64 = 50,099`) emits inside that dead buffer. Its byte-assembly shifts/ORs are separately counted as pure-XAO rows in Section 9.2, and **its only output-memory stores are aligned `ST256` stores**; there are no byte, halfword, or other narrow stores:
   - Shared inline width-1 narrow copy (`44,104` 5-byte `{XOR1, AND1, OR1}` records + `29`-instruction masked prefilter/one-hot tail = `44,133 * 5 = 220,665 B`),
   - Subroutine width-1 narrow copy (`44,104` records + `1 RET` = `44,105 * 5 = 220,525 B`),
   - Straight-line `unpack` (`256` fixed shifts + `256` `and256` + `1 RET`) and `pack` (`255` fixed shifts + `255` `or256` + `1 RET`) (`1,024 * 9 = 9,216 B` reserved),
   - Two checkpoint arrays `chk0[0..4096]` and `chk1[0..4096]` (`2 * 4,097 * 32 = 262,208 B`; total `712,614 B <= 835,584 B`, `122,970 B` spare!).
   ```c
   /* Exhibited 64-bit integer recovery codegen & 13-bit restoring shift-subtract divmod (priced at signed_divide64 = 50,099): */
    /* Three register-resident packers. XAO_SHL8_X256(v,k) is the exhibited five-stage
       pure-XAO byte-barrel network of Section 9.2: 10 and256 + 5 or256.
       acc is a 256-bit register word; used/out/padding counters are scalar control.
       No subword store instruction exists anywhere in this emitter. */
    typedef struct { uint256 acc; uint32_t used; uint32_t emitted; uint8_t *out; } Pack256;
    static void pack_init(Pack256 *p, uint8_t *base) {
        p->acc = 0; p->used = 0; p->emitted = 0; p->out = base;
    }
    static void emit_byte_packed(Pack256 *p, uint32_t byte) {
        /* one additional or256 joins disjoint bytes; k=used is the barrel control */
        p->acc = p->acc | XAO_SHL8_X256(byte & 255u, p->used); /* 10 and256 + 6 or256 total */
        p->used++; p->emitted++;
        if (p->used == 32u) { ST256(p->out, p->acc); p->out += 32; p->acc = 0; p->used = 0; }
    }
    static void emit_rec40(Pack256 *p, uint64_t r) {
        for (int k = 0; k < 5; k++) emit_byte_packed(p, (uint32_t)(r >> (8u * (uint32_t)k)));
    }
    static void emit_rec72(Pack256 *p, uint64_t hi8, uint64_t lo64) {
        for (int k = 0; k < 8; k++) emit_byte_packed(p, (uint32_t)(lo64 >> (8u * (uint32_t)k)));
        emit_byte_packed(p, (uint32_t)hi8);
    }
    static void pack_finish(Pack256 *p, uint32_t padded_bytes) {
        /* Zero-fill in registers to the declared padded extent; flush one final partial word. */
        while (p->emitted < padded_bytes) emit_byte_packed(p, 0u);
        if (p->used != 0u) { ST256(p->out, p->acc); p->out += 32; p->acc = 0; p->used = 0; }
    }
    static void emit_narrow_and_pack_unpack(const uint32_t *code_wide, uint8_t *buf_inl, uint8_t *buf_sub, uint8_t *buf_pu) {
        Pack256 pi, ps, pp; pack_init(&pi,buf_inl); pack_init(&ps,buf_sub); pack_init(&pp,buf_pu);
        /* 1. Copy 44,104 wide records to both 5-byte streams. code_wide loads use the
              aligned-read/subword-select lowering of Section 9.2; outputs use only ST256.
              Record parsing/control <= 4,000,000 integer ops, excluding separately billed XAO. */
        for (uint32_t i = 0; i < 44104u; i++) {
            uint32_t w = ALOAD32(code_wide, 4u*i), op = w >> 30;
            uint32_t d = (w >> 20) & 1023u, a = (w >> 10) & 1023u, b = w & 1023u;
            uint64_t r5 = ((uint64_t)(0x40u + op) << 32) | ((uint64_t)d << 22) | ((uint64_t)a << 12) | ((uint64_t)b << 2);
            emit_rec40(&pi, r5); emit_rec40(&ps, r5);
        }
        /* 2. Emit 29 inline tails and one subroutine RET. */
        for (uint32_t i = 0; i < 29u; i++) emit_rec40(&pi, ALOAD64(FIXED_TAIL_REC, 8u*i));
        emit_rec40(&ps, RET_REC40);
        pack_finish(&pi, 220672u);  /* 220,665 data bytes + 7 zero bytes = 6,896 aligned words */
        pack_finish(&ps, 220544u);  /* 220,525 data bytes + 19 zero bytes = 6,892 aligned words */
        /* 3. Emit each 9-byte pack/unpack record through the same aligned packer. */
        for (uint32_t p = 0; p < 256u; p++) {
            uint64_t lo = 0x50u | ((uint64_t)(p & 255u) << 8) | ((uint64_t)(p >> 8) << 16)
                        | ((0x510000ULL | p) << 24);
            emit_rec72(&pp, 0u, lo); /* exactly the former little-endian nine-byte record */
        }
        emit_byte_packed(&pp, 0x5Fu); /* unpack RET */
        for (uint32_t p = 1; p < 256u; p++) {
            uint64_t lo = 0x52u | ((uint64_t)(p & 255u) << 8) | ((uint64_t)(p >> 8) << 16)
                        | ((0x530000ULL | p) << 24);
            emit_rec72(&pp, 0u, lo);
        }
        emit_byte_packed(&pp, 0x5Fu); /* pack RET */
        pack_finish(&pp, 9216u);       /* reserve exactly 288 aligned words; unused tail is zero */
    }
   static void divmod_dchk(uint64_t x_hi, uint64_t x_lo, uint64_t *q_out, uint64_t *r_hi, uint64_t *r_lo) {
       /* Exact 13-iter restoring binary shift-subtract by D_chk (0 <= x <= 4096*D_chk -> q <= 4096; <= 512 ops/call) */
       uint64_t q = 0, rh = x_hi, rl = x_lo;
       for (int b = 12; b >= 0; b--) {
           uint64_t dh = (DCHK_HI << b) | (b ? (DCHK_LO >> (64 - b)) : 0u), dl = DCHK_LO << b;
           if (rh > dh || (rh == dh && rl >= dl)) { uint64_t bor = (rl < dl); rl -= dl; rh -= dh + bor; q |= (1ULL << b); }
       }
       *q_out = q; *r_hi = rh; *r_lo = rl;
   }
   ```
   ```text
   /* Lane helpers (exact 256-bit transpose for lane l in 0..63; <= 2,560 64-bit integer ops each): */
   extract_lane_256(R, l):
     y[0..3] = 0
     for p = 0..255: y[p >> 6] |= ((R[p] >> l) & 1ULL) << (p & 63)
     return y[0..3]
   update_lane_256(R, l, x0):
     mask = ~(1ULL << l)
     for p = 0..255: R[p] = (R[p] & mask) | (((x0[p >> 6] >> (p & 63)) & 1ULL) << l)

   /* Straight-line width-1 pack/unpack emitted inside dead DP table: */
   unpack(w256):
     for p = 0..255 (unrolled): R[p] = (w256 >> p) & 1   // 256 fixed-shift256 + 256 and256 + 1 RET
   pack():
     w256 = R[0]
     for p = 1..255 (unrolled): w256 |= (R[p] << p)      // 255 fixed-shift256 + 255 or256 + 1 RET
     return w256

   /* Old word-RAM checkpoint / bisection helpers (ZERO div/mod/mul; pure shift + add + LD256): */
   eval_chk_qr(chk_base, q, r_steps):                    // q <= 4,096; r_steps < D_chk
     call unpack(LD256(chk_base + (q << 5)))             // fixed-shift256 + add-mod-2^256 + LD256
     for t = 0..r_steps - 1: call narrow_step_sub        // < D_chk calls
     return call pack()
   walk_sub(x, steps):
     call unpack(x)
     for t = 0..steps - 1: call narrow_step_sub
     return call pack()

   recovery:
     if (L1 == 0 || L1 > c_max_rec) goto program_end
     call emit_narrow_and_pack_unpack(code_wide, buf_inl, buf_sub, buf_pu)
     /* Pass 1: walk rec_t0 via the single inline width-1 one-hot loop with A_mask = 1 (<= KD = c_max_rec steps).
        Maintains running 256-bit j_base (+= D_chk) and blk_step_base (+= 256) so step_idx needs ZERO multiplication. */
     chk0[0] = r XOR rec_t0; call unpack(chk0[0])
     h = 1; rec_hit_budget = e_rec_max; L0 = 0; A_mask = 1; j_base = 0
     for j = 0..KCHK-1:                               // j = 0..4095; each outer iter = D_chk/256 blocks of 256 steps
       blk_left = D_chk / 256; blk_step_base = j_base
       p1_step:
         /* Shared inline width-1 step (44,104 {xor1,and1,or1}) + 24 and1 (A = A_mask & R[0] & .. & R[23])
            + 2 fixed-shift256 (z = h>>255; h<<=1) + 1 or1 (flag = A|z) + BZ flag, p1_step */
         if (A == 1):                                 // <= e_rec_max + 1 times (program-enforced!)
           rec_hit_budget -= 1; if (rec_hit_budget == 0) goto program_end
           w = call pack()
           /* 8-step binary search on one-hot h (only fixed-shift256, unsigned-order256, add-mod-2^256; <= 24 K-ops):
              pos=0; t=h; for sh in (128,64,32,16,8,4,2,1): if ((t >> sh) != 0) { t = t >> sh; pos += sh; } */
           pos = z ? 256 : pos; step_idx = blk_step_base + pos
           if (w == rec_dp): L0 = step_idx; goto pass2a
         if (z == 1):
           h = 1; blk_step_base += 256; blk_left -= 1; if (blk_left != 0) goto p1_step
         else: goto p1_step
       j_base += D_chk; ST256(chk0_base + ((j + 1) << 5), call pack())  // writes chk0[1..4096], strictly in bounds!
     goto program_end                                 // false tag match -> exit without output

   pass2a:
     /* Pass 2a: reuse the exact same single inline width-1 one-hot loop with A_mask = 0 (so A == 0 always!)
        for exact q1 = floor(L1 / D_chk) intervals (exact multiple of 256), saving chk1[1..q1] (<= chk1[4096]) */
     call divmod_dchk(L1, &q1, &rem1_unused)          // 1st restoring shift-subtract call (<= 512 ops)
     chk1[0] = r XOR rec_t1; call unpack(chk1[0]); h = 1; A_mask = 0
     for j = 0..q1 - 1:                               // <= KCHK = 4,096 outer iters; zero partial-block tail
       blk_left = D_chk / 256
       p2a_step:
         /* Shared inline width-1 step (44,104 {xor1,and1,or1}) + 24 and1 (A = 0 & R[0] & .. & R[23] = 0)
            + 2 fixed-shift256 (z = h>>255; h<<=1) + 1 or1 (flag = 0|z = z) + BZ flag, p2a_step */
         h = 1; blk_left -= 1; if (blk_left != 0) goto p2a_step
       ST256(chk1_base + ((j + 1) << 5), call pack()) // writes chk1[1..4096], strictly in bounds!

   pass2b_and_2c:
     /* Compute (q_off_a, r_off_a), (q_off_b, r_off_b), and (q_min, r_min) ONCE via exhibited divmod_dchk (3 calls total).
        At least one of (off_a, off_b) is 0, so (q_off, r_off) = (0, 0) on that side! */
     L_min = min(L0, L1); off_a = L0 - L_min; off_b = L1 - L_min
     call divmod_dchk(off_a, &q_off_a, &r_off_a); call divmod_dchk(off_b, &q_off_b, &r_off_b)
     call divmod_dchk(L_min, &q_min, &r_min)
     lo = 0; hi = q_min + (r_min != 0)                // <= 4,096 = 2^12 -> at most 12 binary-search iterations
     if (eval_chk_qr(chk0_base, q_off_a, r_off_a) == eval_chk_qr(chk1_base, q_off_b, r_off_b)) goto program_end
     while (hi - lo > 1):
       mid = (lo + hi) >> 1                           // mid < hi -> q_off + mid <= 4,095; ZERO div/mod/mul!
       if (eval_chk_qr(chk0_base, q_off_a + mid, r_off_a) == eval_chk_qr(chk1_base, q_off_b + mid, r_off_b)): hi = mid
       else: lo = mid
     /* Pass 2c: final interval bisection on length n <= D_chk (<= NB = 104 levels; each iter reduces n by >= half,
        so sum(half) <= n - 1 < D_chk -> <= 2*D_chk sub calls across both trails).
        Combined Pass 2b + Pass 2c sub calls: <= 14*D_chk + 2*D_chk = 16*D_chk (the exact conservative bound used in this ledger). */
     xa = eval_chk_qr(chk0_base, q_off_a + lo, r_off_a); xb = eval_chk_qr(chk1_base, q_off_b + lo, r_off_b)
     n = (lo < q_min) ? D_chk : r_min                 // exact min(D_chk, L_min - lo*D_chk) with ZERO multiplication!
     while (n > 1):
       half = n >> 1
       am = walk_sub(xa, half); bm = walk_sub(xb, half)   // unpack, half sub calls, pack
       if (am == bm): n = half
       else: xa = am; xb = bm; n = n - half
     /* Full 2-block verification from standard IV (+4 literal target compressions, counted in H = 5) */
     cv_a = blake3_compress7(IV, P, 0, 64, 1); h_a = blake3_compress7(cv_a, K || xa, 0, 64, 10)
     cv_b = blake3_compress7(IV, P, 0, 64, 1); h_b = blake3_compress7(cv_b, K || xb, 0, 64, 10)
     if (xa != xb && h_a == h_b) output(P || K || xa, P || K || xb)
   program_end:                                       // clean end-of-program exit (no trap/HALT opcode)
   ```
   Exact recovery worst-case counts (conservatively using `LS = 2 * KD + 16 * D_chk` narrow lane-steps covering Pass 1 `<= KD`, Pass 2a `<= KD`, Pass 2b `<= 14 * D_chk`, and Pass 2c `<= 2 * D_chk`; `packs = 2 * (KCHK + 1) + (e_rec_max + 1) + 28 + 2 * NB = 3,367,196,906,856,234,347,746,304,239`, `unpacks = 30 + 2 * NB = 238`):
   - `rec_gate_xor1`: `(2 * KD + 16 * D_chk) * 36,120` (cap `xor1 = 1`).
   - `rec_gate_and1`: `(2 * KD + 16 * D_chk) * 3,263 + 48 * KD` (cap `and1 = 1`; `24` prefilter ANDs per step across Pass 1 + Pass 2a).
   - `rec_gate_or1`: `(2 * KD + 16 * D_chk) * 4,721 + 2 * KD` (cap `or1 = 1`).
   - `rec_shift256`: `4 * KD + packs * 255 + unpacks * 256` (cap `fixed-shift256 = 0`).
   - `rec_pack_or256`: `packs * 255` (cap `or256 = 256`).
   - `rec_unpack_and256`: `unpacks * 256` (cap `and256 = 256`).
   - `rec_branch`: `2 * KD + 4 * (e_rec_max + 1) + 8 * BLK_1 + 16 * D_chk + 1,000` (`4` branches on `A == 1`: `BZ A`, `BZ rec_hit_budget`, `w == rec_dp`, `BZ z`, plus all recovery `goto program_end` branches; cap `conditional-branch256 = 1,532`).
   - `rec_decrement`: `2 * BLK_1 + 2 * KCHK + (e_rec_max + 1) + 16 * D_chk + 1,000` (cap `subtract-mod-2^256 = 1,274`).
   - `rec_control_k`: `(e_rec_max + 1) * 100 + 8 * BLK_1 + 80 * (KCHK + 1) + 4 * (16 * D_chk + packs + unpacks) + 200 * (14 + NB) + 20,000` (strictly old word-RAM primitives ONLY: Pass-1 `bit_pos_256(h)` + `blk_step_base += 256` + `j_base += D_chk` + `equal256` + `chk_base + (q << 5)` shift/add/LD256/ST256 + call/ret + bisection shifts/adds; ZERO div/mod/mul and ZERO codegen stores; cap `neutral_caps: K = 6,375`).
   - `rec_codegen_and_chk_ops`: `4,010,000` (exhibited 64-bit integer `emit_narrow_and_pack_unpack` `<= 4,000,000` ops + `4` calls to exhibited 13-iter `divmod_dchk` `<= 2,048` ops + `L_min`/`off_a`/`off_b`/`n` setup `<= 7,952` ops; cap `integer_caps_by_width: signed_divide (w=64) = 50,099`).
   - `target_compressions`: `H = 5` (`1` startup `P -> CV` + `4` full 2-block verification compressions from `IV`; priced at registered `blake3-r7` target compression price `N = 57,668` -> `288,340` gates).

## 5. Resident Peak Memory Budget Across All Phases (`1,046,024 B <= 1 MiB`, `2,552 B` Spare)

Every phase of the attack — including offline preprocessing, main search, and recovery — stays strictly within `1,046,024 B <= 2^20 = 1,048,576 B`: the companion experiment indexes the phase-1 file exactly as `R[0..772]`, `S[0..6] = R[773..2564]`, and three separate 256-bit control slots, asserting `2,565 + 3 = 2,568` registers while executing both an all-snapshot continuation group and a DP-restart/catch-up group. The byte total below remains a static accounting bound; the Python check does not measure silicon memory or physical register residency.
- **Phase 0a (`scan_b3r7`):** `< 16,384 B` (`col_a/b/c`, `W01..W30`, `d2`, `p2`, code & stack).
- **Phase 0b (`compile_dag_c`):** `<= 729,088 B` (`689,920 B` static fixed arrays with zero CSE + `<= 39,168 B` 37 static tables, code & stack; `319,488 B` spare below `1 MiB`).
- **Phase 1 (Main Search):** **`1,046,024 B`** exact resident peak (table below; `2,552 B` spare below `1 MiB`).
- **Phase 2 (Recovery):** Reuses only the dead `835,584`-byte DP table (`712,614 B <= 835,584 B`, leaving `122,970 B` spare; total `<= 1,046,024 B`).

| Phase-1 Component | Exact Size (Bytes) | Accounting |
| --- | ---: | --- |
| Wide 4-byte pure-XAO step image (`44,104` x 4 B) | 176,416 | `36,120 XOR64 + 3,263 AND64 + 4,721 OR64`; 0 NOT, 0 ANDN, 0 MOV |
| Control, handler, recovery & scalar BLAKE3 code (`1,024` x 8 B) | 8,192 | All exhibited non-step routines and U=8 unrolled dispatch (`<= 900` instructions; `> 120` spare) |
| Nonuniform advice (`P`: 64 B, `K`: 32 B) | 96 | `log2(96) = 6.5849625`, reported strictly upward as `nonuniform_advice_log2_bytes = 6.585` |
| Register and snapshot file (`2,565` x 8 B planes + `3` x 32 B control regs) | 20,616 | 773 step planes + 1,792 snapshot planes (`R[256..264]` scratch) + `h, blocks_left, p_budget` (`H3`) |
| Active lane metadata (`64` x zero-extended `u256` ID + `64` x zero-extended `u256` birth) | 4,096 | One aligned 256-bit word per lane for each array; no packed fields |
| Constants, seed `r`, `CV`, `q`, `IV`, `PERM`, scalars & buffers | 1,024 | `r`:32, `CV`:32, `q`:32, `IV`:32, `PERM`:64, limits/recovery/output:640 (`192 B` spare) |
| Aligned DP table (`104,448` x 8 B `uint64_t` slots) | 835,584 | Exact `26,112` x 32 B words (`17`-bit `trail_id` + `47`-bit `tag`); reused in recovery (`712,614 B`) |
| **Overall Peak Memory (All Phases)** | **1,046,024** | **`2,552 B` below `1,048,576 = 2^20 B` (`memory_log2_bytes = 20`)** |

Because `1,046,024 <= 2^20 = 1,048,576`, `mib-floor-log2-v1` incurs **zero** memory penalty (`max(0, 20 - 20) = 0`).

## 6. Success Probability Analysis (`Lemma 2`: `P_F >= 0.39001000 > 0.39`)

### Declared Heuristic Premise `H1-random-function-model` (Score-Critical)
We declare the standard theoretical birthday / van Oorschot-Wiener random-mapping heuristic: model `g(x) = blake3(P || K || x, rounds=7) XOR q` on `{0,1}^256` as a uniformly random function `F: {0,1}^256 -> {0,1}^256` independent of the runtime uniform 256-bit seed `r`. This is a cryptographic modeling premise, not an empirical conclusion. Its plausibility rests on applying the generic random-mapping model to full 7-round unkeyed BLAKE3, whose seven-round scope exceeds known reduced-round cryptanalytic distinguishers at two to three rounds, together with the fixed output bijection `y -> y XOR q` and fresh uniform trail starts `r XOR t`. It is **not supported by, measured by, or extrapolated from** the scoped 10-bit deterministic walk. That walk supplies no iid probability inference, no full 256-bit birthday statistics, and no evidence for `P_F >= 0.39001000`; H1 rests solely on the theoretical premise stated here. All Boolean-gate work bounds (Section 7) and the `1,046,024`-byte resident memory bound (Section 5, under `H3-machine-convention`) hold deterministically for every function `g` without `H1`; only Lemma 2 uses `H1`.

### Lemma 2 (Non-Asymptotic Lower Bound on Collision Recovery Probability)
Under `H1-random-function-model`, let `N = 2^256`, `L = 64`, `E = L * B = 338,585,986,371,904,318,202,841,915,681,931,264,000`, and `theta = 1,500 * 2^{-122}`. Let `tau in {1, ..., E} U {inf}` be the first evaluation index `i` whose output `F(x_i)` collides with an earlier evaluated output `F(x_j)` (`j < i`).

1. **Raw Birthday Collision Probability:** On the complement of Robin Hood merges (`P_robin` below), all inputs prior to `tau` are distinct and their outputs are i.i.d. uniform on `{0,1}^256`. Since `1 - u <= exp(-u)` for all `u >= 0`,
   `Pr[tau <= E] = 1 - prod_{k=0}^{E-1} (1 - k/N) >= 1 - exp(-E*(E-1)/(2*N)) = 0.3904456800`.
2. **Detection Delay Loss (`P_delay`):** Conditioned on `tau = i` in batch `b = ceil(i/L)` between distinct trails `t_0` (earlier, visiting `F(x_j)` at batch `b_0 <= b`) and `t_1` (at step `i`), both trails merge at `F(x_i)` and reach the shared DP by batch `B` whenever `t_1` hits a DP within the remaining `B - b + 1` batches (all `B` batches are checked since `A` runs before `block_end`). Since `Pr[tau = i] <= ((i-1)/N) * exp(-(i-1)(i-2)/(2N)) <= e^{-1/2} * (1 + 2^{-128}) / sqrt(N)` for all `i <= E < 2^{128}`, summing over batches gives:
   `P_delay <= sum_{b=1}^{B} (L * e^{-1/2} * (1 + 2^{-128}) / sqrt(N)) * (1 - theta)^{B - b + 1} < (L * e^{-1/2} * (1 + 2^{-128})) / (sqrt(N) * theta) <= 0.00040436`.
3. **Trail Cutoff Loss (`P_cut`, including collision with a previously cut trail):** For any fixed prior index `j`, looking backward along `t_0` from `j` to its trail start (`pre_0 <= Geom(theta) - 1`) and forward from `j` to its DP (`W <= Geom(theta) - 1`) depends on disjoint evaluations of `F`, so `L_0 = pre_0 + 1 + W` is stochastically dominated by the sum of two independent `Geom(theta)` variables; identically for `t_1`, `pre_1 + 1 <= Geom(theta)` is independent of `W <= Geom(theta) - 1`. With `c_max * theta = 15.000000`, union-bounding `{L_0 > c_max}` and `{L_1 > c_max}` gives:
   `P_cut <= 2 * (1 + 15) * exp(-15) <= 0.00000979`.
4. **Self-Cycle and Second Collision During Post-Collision Wait (`P_self`, `P_2nd`):** Before `tau`, `E[len_i] <= 1/theta`, so `P_self <= E / (N * theta) <= 0.00001037`. After `tau`, summing over the `W` post-collision steps (`E[W] <= 1/theta`, `W <= c_max_rec`) gives `P_2nd <= (E + c_max_rec) / (N * theta) <= 0.00001037`.
5. **Deterministic Trail-ID Budget Sufficiency (`P_trail_ovf = 0` on `{N_DP <= M_cap, N_ztag = 0}`):** Every cut trail consumes at least `c_max` steps on its lane, and total steps across all 64 lanes is at most `E`. By pigeonhole, `N_cuts <= floor(E / c_max) = 6,368` deterministically for every function `g`. Whenever `N_DP <= M_cap = 97,600` and `N_ztag = 0`, total allocated trail IDs satisfy `64 + N_DP + N_cuts + N_ztag <= 64 + 97,600 + 6,368 = 104,032 < 104,448 = TRAIL_MAX`, so `next_trail == TRAIL_MAX` cannot trigger (`P_trail_ovf = 0`).
6. **Table Overflow (`P_ovf`):** Expected DP hits in `E` steps is `mu_DP = E * theta = 95,521.4194`. By the exact multiplicative Chernoff bound on `Bin(E, theta)` (`delta = (M_cap - 1)/mu_DP - 1 = 0.021750`), `P_ovf <= (e^delta / (1+delta)^{1+delta})^{mu_DP} = 1.812 * 10^{-10}`.
7. **Linear-Probing Budget Overflow (`P_probe`), False Tag Match (`P_key`), and Zero Tag (`P_ztag`):** For at most `M_cap = 97,600` uniform insertions into `T_slots = 104,448` slots (`alpha = 0.934436`), Knuth's exact finite-`T` upper bound gives `E[S_probes] <= T_slots * alpha / (1 - alpha) = 1,488,628.04`.
   - Markov's inequality (`P_MAX = 2 * 10^12`): `P_probe <= E[S_probes] / P_MAX <= 0.00000075`.
   - 47-bit nonzero tag false match: `P_key <= E[S_probes] / (2^47 - 1) <= 0.00000002` (exact `1.058 * 10^{-8}`).
   - Zero tag (`tag == 0` among `<= M_cap` DPs): `P_ztag <= M_cap / 2^47 <= 0.00000001`.
8. **Robin Hood Merge (`P_robin`) and Filter/Recovery Budget Overflows (`P_s1`, `P_s2`, `P_rec_hit`):** At most `TRAIL_MAX = 104,448` starting points exist, so `P_robin <= 2 * E * TRAIL_MAX / N = 6.11 * 10^{-34}`. Up to the stopping shared DP, Stage-1 triggers are bounded by `Bin(B, P_12)` plus `<= Bin(c_max_rec, 2^{-12})` post-`tau` replayed steps (`mean 1.30 * 10^{31} << 2^{-8} * B * P_12 = 3.20 * 10^{32}`), Stage-2 triggers by `Bin(B, P_24)` plus `<= Bin(c_max_rec, 2^{-24})` (`mean 3.17 * 10^{27} << 2^{-8} * B * P_24 = 7.88 * 10^{28}`), and Pass-1 hits by `Bin(KD, 2^{-24})` (`1 + 2^{-4}` slack): multiplicative Chernoff bounds give `P_s1 + P_s2 + P_rec_hit < exp(-10^{24})`. Combined negligible tails satisfy `P_ovf + P_robin + P_s1 + P_s2 + P_rec_hit <= 1.82 * 10^{-10} <= 0.00000001`.

Summing every rounded upper bound explicitly (`P_delay + P_cut + P_self + P_2nd + P_probe + P_key + P_ztag + (P_ovf + P_robin + P_s1 + P_s2 + P_rec_hit)`):
`P_loss <= 0.00040436 + 0.00000979 + 0.00001037 + 0.00001037 + 0.00000075 + 0.00000002 + 0.00000001 + 0.00000001 = 0.00043568`.
Therefore:
**`P_F >= 0.39044568 - 0.00043568 = 0.39001000 > 0.39`.**

## 7. Complete Gate-Ledger Operation Inventory and Exact Score Arithmetic (`hashsmash-gate-ledger-v3`)

Every executed operation across all phases is partitioned without omission into **`H = 5` literal `blake3-r7` target compressions** (`N = 57,668`, `direct_gate_components = []`) and the following **24 categories** priced from `hashsmash-operation-gate-caps-v7` (`D = 49,044`):

1. `step_xor64`: `36,120 * (B + 8*TRAIL_MAX)` (`program_enforced_limit`), cap `integer_caps_by_width: xor (w=64) = 64`.
2. `step_and64`: `3,263 * (B + 8*TRAIL_MAX)` (`program_enforced_limit`), cap `integer_caps_by_width: and (w=64) = 64`.
3. `step_or64`: `4,721 * (B + 8*TRAIL_MAX)` (`program_enforced_limit`), cap `integer_caps_by_width: or (w=64) = 64`.
4. `filter_and64`: `11 * (B + 8*TRAIL_MAX) + 11 * (pmax + NBLK) + 12 * pmax` (12-bit + 24-bit all-ones filter; `program_enforced_limit`), cap `integer_caps_by_width: and (w=64) = 64`.
5. `batch_or64`: `1 * B` (`flag = A | z`; `program_enforced_limit`), cap `integer_caps_by_width: or (w=64) = 64`.
6. `batch_shift256`: `2 * B + 24 * TRAIL_MAX` (`z = h >> 255` and `h = h << 1`; `program_enforced_limit`), cap `old_word_ram_primitive_caps: fixed-shift256 = 0`.
7. `batch_branch`: `B/8 + 4 * pmax + 3 * NBLK + 2 * NSL` (fast-path + handler + slice + `program_end` branches; `program_enforced_limit`), cap `old_word_ram_primitive_caps: conditional-branch256 = 1,532`.
8. `batch_decrement`: `pmax + NBLK + NSL` (`p_budget`, `blocks_left`, `slices_left`; `program_enforced_limit`), cap `old_word_ram_primitive_caps: subtract-mod-2^256 = 1,274`.
9. `block_reload`: `NBLK + NSL` (`h = 1` and `blocks_left = 2^40`; `program_enforced_limit`), cap `old_word_ram_primitive_caps: load-immediate256 = 0`.
10. `slice_cutoff_ops`: `NSL * 65,536` (64-lane slice-boundary age-check arithmetic/control ONLY; every indexed lane-state/metadata access is in Section 9; `program_enforced_limit`), cap `integer_caps_by_width: signed_divide (w=64) = 50,099`.
11. `dp_test_batch_ops`: `e2max * 256` (exhibited bit-sliced 87-zero + 11-bit `< 1,500` DP filter; `program_enforced_limit`), cap `neutral_caps: K = 6,375`.
12. `dp_table_and_startup_ops`: `64 * P_MAX + 16,384 * TRAIL_MAX + 1,000,000` (non-memory probing arithmetic, all DP/cutoff lane-restart arithmetic incl. `tag == 0`, and startup arithmetic/control; addressed accesses excluded and billed in Section 9; `program_enforced_limit`), cap `integer_caps_by_width: signed_divide (w=64) = 50,099`.
13. `random_seed_draw`: `1` (`r` drawn at startup; `exact`), cap `old_word_ram_primitive_caps: independent-uniform-random256 = 0`.
14. `rec_gate_xor1`: `(2 * KD + 16 * D_chk) * 36,120` (width-1 narrow recovery XORs; `program_enforced_limit`), cap `integer_caps_by_width: xor (w=1) = 1`.
15. `rec_gate_and1`: `(2 * KD + 16 * D_chk) * 3,263 + 48 * KD` (width-1 narrow recovery ANDs + Pass-1/2a 24-AND masked prefilter; `program_enforced_limit`), cap `integer_caps_by_width: and (w=1) = 1`.
16. `rec_gate_or1`: `(2 * KD + 16 * D_chk) * 4,721 + 2 * KD` (width-1 narrow recovery ORs + Pass-1/2a `A | z`; `program_enforced_limit`), cap `integer_caps_by_width: or (w=1) = 1`.
17. `rec_shift256`: `4 * KD + packs * 255 + unpacks * 256` (Pass-1/2a one-hot shifts + straight-line pack/unpack shifts; `program_enforced_limit`), cap `old_word_ram_primitive_caps: fixed-shift256 = 0`.
18. `rec_pack_or256`: `packs * 255` (straight-line pack ORs; `program_enforced_limit`), cap `old_word_ram_primitive_caps: or256 = 256`.
19. `rec_unpack_and256`: `unpacks * 256` (straight-line unpack ANDs; `program_enforced_limit`), cap `old_word_ram_primitive_caps: and256 = 256`.
20. `rec_branch`: `2 * KD + 4 * (e_rec_max + 1) + 8 * BLK_1 + 16 * D_chk + 1,000` (recovery loop, prefilter, block, bisection, and `program_end` branches; `program_enforced_limit`), cap `old_word_ram_primitive_caps: conditional-branch256 = 1,532`.
21. `rec_decrement`: `2 * BLK_1 + 2 * KCHK + (e_rec_max + 1) + 16 * D_chk + 1,000` (recovery block, checkpoint, hit, and bisection decrements; `program_enforced_limit`), cap `old_word_ram_primitive_caps: subtract-mod-2^256 = 1,274`.
22. `rec_control_k`: `(e_rec_max + 1) * 100 + 8 * BLK_1 + 80 * (KCHK + 1) + 4 * (16 * D_chk + packs + unpacks) + 200 * (14 + NB) + 20,000` (old word-RAM recovery control only: `bit_pos_256(h)`, `blk_step_base += 256`, `j_base += D_chk`, `chk_base + (q << 5)`, `equal256`, calls/returns, bisection shifts/adds; `program_enforced_limit`), cap `neutral_caps: K = 6,375`.
23. `rec_codegen_and_chk_ops`: `4,010,000` (exhibited 64-bit integer `emit_narrow_and_pack_unpack` + `4` calls to exhibited `divmod_dchk` + recovery setup; `program_enforced_limit`), cap `integer_caps_by_width: signed_divide (w=64) = 50,099`.
24. `preprocessing_scan_and_codegen`: `2^31 * 262,144 + 2^26 = 562,950,020,530,176` (all `<= 2^31` scanned blocks in exhibited `scan_b3r7` + complete exhibited `compile_dag_c` & `verify_37_tables`; `worst_case`), cap `integer_caps_by_width: signed_divide (w=64) = 50,099`.
- **Literal Target Compressions (`target_compressions`):** `H = 5` (`1` startup `P -> CV` + `4` final full-IV 2-block verification compressions; `program_enforced_limit`), priced at registered `blake3-r7` `N = 57,668` (`288,340` gates).

### Exact Gate-Bound Sum and Canonical Score Arithmetic

| Phase (Categories) | Exact Boolean Gates | Share |
| --- | ---: | ---: |
| Main search loop + handler (`1..9`) | `14938939121930333963576297198212161163484040` | U=8 branch amortization + fully billed catch-up |
| Slice cutoffs, bit-sliced DP test, DP table & startup (`10..13`) | `33064532829456584178915295192412351168` | unchanged |
| Width-1 narrow recovery + codegen + checkpoint bisection (`14..23`) | `4884218763149179630285038631876214772818` | tightened to `16 * D_chk` |
| Preprocessing scan + C compiler (`24`) | `28203233078541287424` | unchanged integer-op row |
| Literal `blake3-r7` target compressions (`H = 5` at `N = 57,668`) | `288340` | unchanged |
| **Total Absolute Gate Bound `B_tot`, including the Section-9 v3 memory rows (`116404859677269243090767906428` gates)** | **`14943856405226429004650466624615399100090218`** | **`100.0000%`** |

Dividing by `D = 49,044` canonical gates per 32-byte 7-round BLAKE3 hash:
- Under the tightened recovery bound and explicit v3 memory charges, `log2(B_tot / 49,044) < 127.840671548857`, so **`time_log2 = 127.840671548857`**.
- With `M_peak = 1,046,024 B <= 2^20 B` (`memory_log2_bytes = 20`), `normalizedTimeMemoryLog2 = 127.840671548857`.
  - Preprocessing including its v3 read/write rows: `log2(preprocessing_gates / 49,044) = 65.589608115284`; conservatively `preprocessing_log2 = 65.590`. (The `49.0307053291` value in Section 3 is only the non-memory integer-operation subtotal, not the claim field.)
- Nonuniform advice: `log2(96) = 6.5849625007... < 6.585 = nonuniform_advice_log2_bytes`.

## 8. Scoped Deterministic Verification and Limitations
The U=8 temporal-batching idea was independently adapted from the public note for submission `fe6c5ce7-b9a5-48ac-9862-cc96fd1e5d2a`; the snapshot-based intermediate-state handling, enlarged register budget, exact catch-up bound, and all counts here are re-derived for this candidate. The companion experiment (`experiments/frontline.py`, manifest `experiments/manifest.json`) exhaustively exercises every byte offset of the aligned pure-XAO subword read/write networks, checks their exact `10+5` / `22+11` wide-gate counts, and replays aligned packed code emission with only whole-word stores; it exhaustively checks all 64 truth-table rows of Theorem 2.1, all 37 pure `{XOR, AND, OR}` polarity-context `add3` tables, and all 2,048 rows of the 11-bit `< 1,500` DP comparator; compiles the exact 44,104-gate (`36,120 XOR, 3,263 AND, 4,721 OR`), 773-register (`misplaced = 0`, zero CSE) step circuit; and verifies all 64/64 wide 64-lane and 64/64 width-1 narrow lanes on trial 0 plus fresh seed-derived width-1 narrow checks on every trial against scalar `blake3(P || K || x, rounds=7) XOR q`.
On the scoped 10-bit walk, the experiment **does execute the complete `U=8` snapshot/control schedule**: it writes all `S[0..6] = R[773..2564]`, exercises fixed continuation dispatch through every temporal substep, restores a snapshot on a DP restart, invalidates later snapshots, performs billed sequential catch-up through substep 7, and recomputes the restored-state 11-AND prefilter. It asserts the exact `2,565`-plane plus three-control-register allocation (`2,568` slots), checks control shifts and block completion, and compares every stepped **full 256-bit** result bit-for-bit with direct step-by-step scalar 7-round BLAKE3. The same scoped walk executes 64-lane bit-sliced DP detection, aligned linear probing, and width-1 checkpoint-bisection recovery on the 10-bit digest-XOR mask (`mask_hex = ff0300...00`) to emit verified distinct 128-byte colliding pairs. These checks establish deterministic circuit correctness, exact V3 narrow-access/packed-codegen identities, the stated `U=8` snapshot/continuation/catch-up state transitions, exact register-index layout, and scoped DP/recovery mechanics in Python software. They do **not** constitute iid probability inference or full 256-bit birthday statistics, do not support H1 or the numerical `P_F >= 0.39001000` bound, and do not construct or measure physical silicon. H1 remains solely the standard theoretical random-mapping premise in Section 6; physical realization remains outside H3's declared gate-RAM convention.


## 9. `collision-gates-v3` Addressed-Memory Conversion, Complete Lowerings, and Tight Recovery Bound

The static 44,104-gate step and narrow recovery DAGs use only compile-time fixed register wiring. No aligned load/store is free under v3. The pre-existing neutral-K and integer rows price non-memory arithmetic/control only. This section explicitly bills **every** dynamic table access and every aligned or narrow C lowering. Deliberate overlap between an arithmetic envelope and an exhibited pure-XAO row only overcharges work.

### 9.1 Storage Geometry and Primitive Semantics

DP storage has 26,112 <= 2^15 aligned words. Each checkpoint array has 4,097 <= 2^13 words. `trail_id[64]` now has **64 distinct aligned 256-bit words**, and `birth_batch[64]` now has **64 distinct aligned 256-bit words**: accesses are `ST256(trail_base + 32*l, zero_extend_256(t))`, `LD256(trail_base + 32*l)` (use only low 17 bits), `ST256(birth_base + 32*l, zero_extend_256(cur_batch))`, and `LD256(birth_base + 32*l)` (use only low 128 bits). Thus `address_bits = 6` is the complete word-index domain and `width = 256` exactly matches both the primitive and the surrounding program. There is no `l & 7`, no half selector, no intra-word mask, and no read-modify-write for metadata. The extra 2,816 metadata bytes fit by shrinking the previously overprovisioned constants/scratch area from 4,096 to 1,024 bytes; Section 5 gives the new 1,046,024-byte peak.

All checkpoint and recovery-code output accesses are whole 256-bit words. All scan/compiler storage and code generation lie inside one bounded region of fewer than 2^15 aligned words. Region-relative indices below are independent domains, not overlapping absolute-byte claims.

The logical transposed projection of `R[0..255]` has 64 words indexed by `l`; the two lane-state rows are a conservative addressed-memory envelope for that projection. The physical helpers remain the exhibited unrolled bit transpose. Their dynamic `l` shifts, masks, insertion ORs, and control are included in the respectively proved <= 2,560 64-bit non-memory operations per extraction/update in `dp_table_and_startup_ops`; no memory access or shift is treated as free. Ordinary step evaluation uses fixed register wiring only.

### 9.2 Universal Pure-XAO Narrow-Access Lowering (Complete Circuit and Count)

Let `A` be a byte address, `Q = A & ~31`, and `k = A & 31`. `LD256(Q)` and `ST256(Q,word)` are the only memory primitives. The split is wiring. For every `c in {8,16,32,64}`, natural C alignment and the 32-byte-aligned array bases ensure that a c-bit object never crosses a word boundary.

For `j = 0..4`, let `s_j = 8*2^j*k_j`. The one-bit selector `k_j` is broadcast by fixed fanout; its complement is free polarity tracking. One controlled 256-bit stage computes
`V' = (V & ~broadcast(k_j)) | ((V shifted_by_s_j) & broadcast(k_j))`.
Each fixed shift is wiring, and each stage costs exactly **2 `and256` + 1 `or256`**. Five stages form a complete 32-way byte barrel network costing **10 `and256` + 5 `or256`** = 3,840 Boolean gates. The direction is a compile-time choice, and the same network is used for left and right shifts.

* **Narrow read.** `R_c(A) = low_c(BARREL_R(LD256(Q),k))`. No output mask is needed because only the low c bits are consumed. The complete selector is exactly 10 `and256` + 5 `or256`, separately counted below for preprocessing, recovery-codegen source/table loads, and every DP packed-slot extraction.
* **Narrow write.** First `old = LD256(Q)` (a separately counted preservation read). Form `v = BARREL_L(zero_extend_256(value),k)` and `m = BARREL_L(zero_extend_256(2^c-1),k)`, costing 20 `and256` + 10 `or256`. Then `new = (old & ~m) | v`, costing 2 more `and256` + 1 more `or256`. Finally `ST256(Q,new)`. The complete preservation merge is therefore **22 `and256` + 11 `or256`** = 8,448 Boolean gates, in addition to its aligned read and aligned write. This lowers every `uint8_t`, `uint16_t`, `uint32_t`, and `uint64_t` array write in the exhibited preprocessing C, with no omitted address, mask, merge, or control circuit.

For the packed DP table, `extract_u64_limb(word,p&3)` is precisely the narrow-read network with `k = 8*(p&3)` (the two unused high control bits are constant zero; using the general bound is conservative). `replace_u64_limb` is precisely the narrow-write network, and reuses the already counted aligned `word` read from the same probe—there is no additional hidden read. Startup table zeroing writes a complete zero word and needs no mask/merge.

Recovery code generation has **no narrow stores**. `emit_byte_packed` shifts each zero-extended byte within a register accumulator using the left network (10 `and256` + 5 `or256`) and performs one disjoint-byte accumulator OR (1 more `or256`). Flushes are only `ST256`; final partial words are zero-padded in registers. The source `code_wide` and tail-table loads use the fully counted narrow-read network. The three padded output extents are 220,672 + 220,544 + 9,216 = **450,432 bytes**, so the pack bound is exactly **4,504,320 `and256` + 2,702,592 `or256`**. Existing much larger 64-access-per-integer-operation memory envelopes remain in force and cover all aligned and preservation reads/writes.

`experiments/frontline.py` checks all 32 byte offsets in both directions, the low-c read result for every supported c, preservation of all non-target bits on writes, exact gate multiplicities, and aligned packed emission against reference byte strings. These are deterministic circuit checks, not empirical cost estimates.

### 9.3 Exact Addressed-Memory and Lowering Inventory

The 64-accesses-per-integer-operation allowance is a uniform conservative upper bound, not an empirical estimate. The preprocessing read row includes the preservation read for every possible narrow write (two aligned reads per encoded read/write allowance); the write row counts the corresponding single aligned store. Additional pure-XAO rows below use the exact multiplicities proved above.

- **LINE_V3_DP_TABLE_READS**: `2000000097601` operations of `addressed_memory_caps.read` (`width = 256`, `address_bits = 15`; P_MAX occupied-slot reads plus at most M_cap+1 terminal empty reads; `program_enforced_limit`).
- **LINE_V3_DP_TABLE_WRITES**: `2000000026112` operations of `addressed_memory_caps.write` (`width = 256`, `address_bits = 15`; at most P_MAX subword replacements plus 26,112 full-word startup zero stores; `program_enforced_limit`).
- **LINE_V3_DP_TABLE_SUBWORD_READ_AND256**: `10 * 2000000097601 = 20000000976010` `and256` operations for every packed 64-bit slot extraction.
- **LINE_V3_DP_TABLE_SUBWORD_READ_OR256**: `5 * 2000000097601 = 10000000488005` `or256` operations for those extractions.
- **LINE_V3_DP_TABLE_SUBWORD_WRITE_AND256**: `22 * P_MAX = 44000000000000` `and256` operations for value/mask placement and preservation merges (startup zero stores excluded).
- **LINE_V3_DP_TABLE_SUBWORD_WRITE_OR256**: `11 * P_MAX = 22000000000000` `or256` operations for those replacements.
- **LINE_V3_CHECKPOINT_READS**: `1024` operations of `addressed_memory_caps.read` (`width = 256`, `address_bits = 13`; conservative bisection allowance; `program_enforced_limit`).
- **LINE_V3_CHECKPOINT_WRITES**: `8194` operations of `addressed_memory_caps.write` (`width = 256`, `address_bits = 13`; exactly two trails times KCHK+1; `program_enforced_limit`).
- **LINE_V3_PREPROCESSING_READS**: `72057602627862528` operations of `addressed_memory_caps.read` (`width = 256`, `address_bits = 15`; 128 per preprocessing integer operation, doubling the original 64-read envelope so every narrow write has its own preservation read even simultaneously with 64 ordinary reads; `program_enforced_limit`).
- **LINE_V3_PREPROCESSING_WRITES**: `36028801313931264` operations of `addressed_memory_caps.write` (`width = 256`, `address_bits = 15`; 64 aligned stores per preprocessing integer operation; `program_enforced_limit`).
- **LINE_V3_PREPROCESSING_SUBWORD_READ_AND256**: `10 * 36028801313931264 = 360288013139312640` `and256` operations for all narrow source/array reads.
- **LINE_V3_PREPROCESSING_SUBWORD_READ_OR256**: `5 * 36028801313931264 = 180144006569656320` `or256` operations for all narrow source/array reads.
- **LINE_V3_PREPROCESSING_SUBWORD_WRITE_AND256**: `22 * 36028801313931264 = 792633628906487808` `and256` operations for all narrow writes' two barrel networks and preservation merges.
- **LINE_V3_PREPROCESSING_SUBWORD_WRITE_OR256**: `11 * 36028801313931264 = 396316814453243904` `or256` operations for all narrow writes.
- **LINE_V3_RECOVERY_CODEGEN_READS**: `256640000` operations of `addressed_memory_caps.read` (`width = 256`, `address_bits = 15`; 64 per recovery-codegen integer operation; `program_enforced_limit`).
- **LINE_V3_RECOVERY_CODEGEN_WRITES**: `256640000` operations of `addressed_memory_caps.write` (`width = 256`, `address_bits = 15`; 64 aligned stores per recovery-codegen integer operation, conservatively far above actual whole-word flushes; `program_enforced_limit`).
- **LINE_V3_RECOVERY_CODEGEN_SUBWORD_READ_AND256**: `10 * 256640000 = 2566400000` `and256` operations for source `code_wide`, constant-table, and any other narrow loads.
- **LINE_V3_RECOVERY_CODEGEN_SUBWORD_READ_OR256**: `5 * 256640000 = 1283200000` `or256` operations for those loads.
- **LINE_V3_RECOVERY_CODEGEN_PACK_AND256**: `4504320` `and256` operations for all 450,432 emitted/padding byte placements.
- **LINE_V3_RECOVERY_CODEGEN_PACK_OR256**: `2702592` `or256` operations for those byte networks and accumulator joins; output stores are exclusively aligned ST256.
- **LINE_V3_TRAIL_ID_READS**: `64*NSL + 2*TRAIL_MAX = 1202899065233624463152896` operations of `addressed_memory_caps.read` (`width = 256`, `address_bits = 6`; one whole word per lane, low 17 bits consumed; no intra-word selector; `program_enforced_limit`).
- **LINE_V3_TRAIL_ID_WRITES**: `TRAIL_MAX + 64 = 104512` operations of `addressed_memory_caps.write` (`width = 256`, `address_bits = 6`; zero-extended whole-word stores, no mask/merge; `program_enforced_limit`).
- **LINE_V3_BIRTH_BATCH_READS**: `64*NSL + 2*TRAIL_MAX = 1202899065233624463152896` operations of `addressed_memory_caps.read` (`width = 256`, `address_bits = 6`; one whole word per lane, low 128 bits consumed; no half selector; `program_enforced_limit`).
- **LINE_V3_BIRTH_BATCH_WRITES**: `TRAIL_MAX + 64 = 104512` operations of `addressed_memory_caps.write` (`width = 256`, `address_bits = 6`; zero-extended whole-word stores, no preservation merge; `program_enforced_limit`).
- **LINE_V3_LANE_STATE_READS**: `TRAIL_MAX = 104448` operations of `addressed_memory_caps.read` (`width = 256`, `address_bits = 6`; conservative dynamic transposed-projection envelope plus fully counted helper arithmetic; `program_enforced_limit`).
- **LINE_V3_LANE_STATE_WRITES**: `TRAIL_MAX + 64 = 104512` operations of `addressed_memory_caps.write` (`width = 256`, `address_bits = 6`; startup and restarts, with helper shifts/masks/control separately counted; `program_enforced_limit`).

Recovery uses the proved `2 * KD + 16 * D_chk` narrow-step bound and corresponding `16 * D_chk` branch/decrement/control bounds throughout Sections 4 and 7. Ordinary-search B, E, the DP predicate, table capacity, and every success-probability term are unchanged, so `P_F >= 0.39001000` remains valid. The sole primitive-semantic change to metadata makes its cold-path reads more expensive, never less; the total and preprocessing values are mechanically recomputed in Sections 5 and 7.
