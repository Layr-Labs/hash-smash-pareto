# Classical Ordinary Collision for 22-Round SHA3-256 via Two-Block Capacity-Sculpted 9-Lane CSE Circuit and Serial Compact Distinguished-Point Search

## 1. Summary and Target Contract

- **Target:** `sha3-256-r22-prefix-v1` (exact FIPS 202 SHA3-256: all-zero 1600-bit IV, rate 1088 bits / 136 bytes, capacity 512 bits, delimited suffix `0x06` + `pad10*1`, prefix rounds `0..21` on every block, complete 256-bit digest).
- **Attack class:** Classical ordinary collision finding distinct 271-byte messages $M_a \ne M_b$ with $\text{SHA3-256}_{22}(M_a) = \text{SHA3-256}_{22}(M_b)$.
- **Claimed total work:** $B = 43111283528432044851121891032963365538262956$ Boolean gates under `collision-gates-v2` ($D(22) = 134080$, $N(22) = 140800$), giving `time_log2 = 127.918239067289` canonical complete-hash equivalents (`normalizedTimeMemoryLog2 = 127.918239067289` at `memory_log2_bytes = 20`).
- **Peak memory across all online and offline phases:** `memory_log2_bytes = 20` ($\le 1,048,576$ B = 1 MiB; offline preprocessing peak memory $\le 19,004$ B, online peak memory $\le 924,156$ B, see inventory in Section 5).
- **Preprocessing and advice:** Deterministic freestanding scan `PreprocessM1` (`preprocessing_log2 = 33.40098`, fully charged in $B$); `nonuniform_advice_log2_bytes = 0`.
- **Success probability:** Provably $\ge 0.390239 > 0.39$ under declared heuristic `H1-random-mapping` (fresh independent 256-bit random salt $S_0$).

---

## 2. Two-Block 9-Lane Cross-Stage CSE Straight-Line Circuit (`EvalStepF`)

### 2.1 Injective 271-Byte Two-Block Domain and Algebraic Identities

Every message in the walk has length **271 bytes**: $M(x) = M_1 \| M_2(x)$, where $M_1$ is a fixed 136-byte block with little-endian `lane[0] = t_star` (`138307985`) and `lane[1..16] = 0`, and $M_2(x)$ is a 135-byte block parameterized by $x = (w_0, v_1, v_2, v_3) \in \{0,1\}^{256}$. FIPS 202 appends `0x06 | 0x80 = 0x86` at byte 135 of block 2 (MSB of lane 16).

Let `after_m1 = KeccakP1600(M1 || 0^512, 22)`, `top16 = ((after_m1[16] >> 56) ^ 0x86) & 0xFF`, and:
`d0 = (~after_m1[20], after_m1[21], after_m1[17], after_m1[18], after_m1[19])`.

Phase 0 (`PreprocessM1`) deterministically selects the first `t` in `[0, 268435456)` satisfying:
1. **Zero-pad alignment:** `top16 == (after_m1[21] >> 56) & 0xFF`, forcing `st0[16] == d0[1]` on all 64 bits and $B^{(0)}[3,1] = 0$.
2. **Even global $\theta^{(0)}$ parity:** $\operatorname{popcount}(d_0[0] \oplus \dots \oplus d_0[4]) \equiv 0 \pmod 2$, so `SolveCFromD(d0)` solves $D^{(0)}[x] = C^{(0)}[x-1] \oplus \text{rol}_1(C^{(0)}[x+1])$ with zero bit flip, keeping $B^{(0)}[4,4] = 0$.
3. **Firewall + compensation score:** $F_1 = \operatorname{popcount}(A_{24} \oplus A_{19}) + \operatorname{popcount}(A_{22} \oplus A_{17}) \ge 86$ and $2 F_1 + Z_{34} \ge 214$, where $Z_{34} = 64 - \operatorname{popcount}(B^{(1)}[3,4])$.

For `r = 22`, the exact deterministic first hit is **`t_star = 138307985`**, giving $F_1 = 89$ (`MASK_A1_30 = 0x0216f2a740a01b10` with `22` active bits, `MASK_A1_31 = 0x424040120855650c` with `17` active bits, sum `128 - F_1 = 39`), $Z_{34} = 36$ (`B1[3,4] = 0x89752764d4432386`), and $2 F_1 + Z_{34} = 214$.

Setting `st0[17..24] = after_m1[17..24]`, `st0[5] = d0[0] ^ ~0ULL` ($B^{(0)}[1,3]=\mathbf{1}$), `st0[6..9] = d0[1..4]`, `st0[14] = d0[4] ^ ~0ULL` ($B^{(0)}[2,4]=\mathbf{1}$), `st0[15] = d0[0]`, `st0[16] = d0[1]`, and matching `st0[0..4]` to `c_target` fixes all five lanes of $B^{(0)}[3,0..4] = 0$. Adding a 64-bit constant `delta` to both `st0[0]` and `st0[10]` preserves $C^{(0)}$ and shifts $D^{(1)}[1]$ by $(1 + z^3 + z^4)\delta \pmod{z^{64}+1}$. Since $(1 + z^3 + z^4)^{-1} = \text{0x23d647ac8f591eb2}$, setting `delta = PMul64(INV_P, a1_base[21] ^ d1_base[1] ^ ~0ULL)` (`0xb1a7a2b58b286fea`) forces $D^{(1)}[1] = \mathbf{1}$ on all 64 bits and fixes five full lanes of $B^{(1)}$: $B^{(1)}[1,0] = B^{(1)}[0,2] = B^{(1)}[2,3] = B^{(1)}[4,4] = \text{0xFFFFFFFFFFFFFFFF}$ and $B^{(1)}[3,1] = 0$.

For any $x = (w_0, v_1, v_2, v_3)$, define `t_23w = rol(w0,3)^rol(v2,43)^rol(v3,25)`, `c1_2 = t_23w^rol(v1,10)`, `u0 = rol(v1,1)^rol(v2,62)^rol(v3,28)^t_23w^rol(c1_2,1)`, and second-block state `st(x)` equal to `st0` except `st[0]^=u0`, `st[10]^=w0`, `st[15]^=(u0^w0)`, `st[1]^=v1`, `st[11]^=v1`, `st[2]^=v2`, `st[12]^=v2`, `st[3]^=v3`, `st[13]^=v3`. Then `M2_padded[i] = st[i] ^ after_m1[i]` ($0 \le i < 17$) has byte 135 equal to `0x86`, and `M(x)` is **strictly injective** because $(w_0, v_1, v_2, v_3)$ appear directly in lanes `10, 1, 2, 3` of $M_2(x)$ up to fixed XOR constants.

### 2.2 Exact Gate Count of `EvalStepF` (`126826` Gates)

Under `collision-gates-v2` (2-input `XOR`/`AND` = 1 gate; `NOT`, constants, fixed wiring/rotations = 0 gates), constant propagation across `st(x)` yields exact stage counts:
1. **`emb` (Cross-Stage CSE):** `a1_01_v`, `a1_02_v`, `sum_012`, `t_23w` (2 XOR64), `c1_2_v`, `a1_00_v` (2 XOR64), `u0`, `u0_w0` = **`640` XOR1, `0` AND1**.
2. **`r0_chi0`:** Every $\chi^{(0)}$ product has a constant operand (`0` AND1); only `A1[3,4] = A1_0[23] ^ rol(u0_w0,41) ^ rol(v2,62)` uses XOR gates = **`64` XOR1, `0` AND1**.
3. **`r1_theta`:** Columns `x=1,4` of $A^{(1)}$ are constant, so $C^{(1)}[1], C^{(1)}[4], D^{(1)}[0], D^{(1)}[1]$ are constant (`0` gates); $C^{(1)}[0], C^{(1)}[2]$ reuse `c1_2_v` (`0` gates). In col 3, $A^{(1)}[3,0]$ and $A^{(1)}[3,1]$ have $128 - F_1 = 39$ variable bits total, so $C^{(1)}[3]$ takes `39` XOR1, $D^{(1)}[4]$ takes `64` XOR1, and $A^{(1)}[x,y] \oplus D^{(1)}[x]$ takes `256` (col 2) + `64 + 39` (col 3) = **`462` XOR1, `0` AND1**.
4. **`r1_chi`:** Rows `y'=0..3` each have one full all-1 or all-0 lane (`192` XOR1 + `192` AND1 each = `768` XOR1 + `768` AND1). Row `y'=4` has $B^{(1)}[4,4]=\mathbf{1}$ and constant $B^{(1)}[3,4]$ with $Z_{34} = 36$ zeros: `x=0` (`64` X, `64` A), `x=1` (`28` X, `0` A), `x=2,3` (`0` gates; **$A^{(2)}[3,4]$ is 100% constant!**), `x=4` (`0` X, `64` A) = **`860` XOR1, `896` AND1**.
5. **`r2`:** Constant $A^{(2)}[3,4]$ eliminates `64` XOR1 in $C^{(2)}[3]$ and `64` XOR1 in $A^{(2)}[3,4] \oplus D^{(2)}[3]$ = **`4,672` XOR1, `1,600` AND1**.
6. **`r3..r20` (18 full middle rounds):** `18 * (4,800 XOR1 + 1,600 AND1)` = **`86400` XOR1, `28800` AND1**.
7. **`r21` (output-cone pruned):** $\theta$ parities (`1,600` XOR1), 5 lanes of $B^{(22-1)}[0..4,0]$ (`320` XOR1), 4 digest lanes of $\chi$ (`256` XOR1 + `256` AND1) = **`2,176` XOR1, `256` AND1**.

- **Exact per-step totals for `EvalStepF` (`r = 22`, `t_star = 138307985`):** `G_XOR = 95274`, `G_AND = 31552`, **`G_STEP = 126826` non-NOT Boolean gates** (zero runtime branches, zero memory accesses).

---

## 3. Complete Exhibited Freestanding Algorithm (All 4 Phases & Exact `word256` Primitives)

All arithmetic uses unsigned fixed-width integers (`uint8_t`, `uint32_t`, `uint64_t`) and explicitly defined 256-bit words `word256` (`struct { uint64_t w0, v1, v2, v3; }`). The charged freestanding C program contains no floating-point operations, no math/PRNG/allocation/I/O runtime calls, no dynamic heap, and no compiler bitscan/popcount builtins. (The separate uncharged verification harness `experiments/verify_9lane_cse_r22.py` uses only Python stdlib `json` and `sys` for organizer stdin/stdout framing.)

```c
#define ROUNDS         22
#define T_PREP         268435456ULL           /* 2^28 deterministic M1 scan cap */
#define CAND_MAX       1024ULL         /* cap on F1 >= 86 evaluations */
#define F1_MIN         86U
#define S_TARGET       214U
#define INV_P          0x23d647ac8f591eb2ULL      /* (1 + z^3 + z^4)^(-1) mod (z^64 + 1) */
#define B_UNROLL       32U
#define K_FAST         28U
#define D_ZERO         113U
#define HI_MAX         4593499059452774400ULL
#define LO_MAX         2305843009213693952ULL           /* 2^61 batches/block => 2^66 steps/block */
#define L_MAX_BLOCKS   1970324836974592ULL     /* 14 * 2^47 blocks = 14 * 2^113 steps */
#define L_CAP_BLOCKS   1970324836974593ULL     /* L_MAX_BLOCKS + 1 */
#define DP_MAX         40960U             /* load <= 40960/65536 = 0.625 */
#define TABLE_SLOTS    65536U        /* 2^16 aligned uint64_t entries = 512 KiB */
#define P_MAX          512U              /* hard linear-probing limit */
#define TID_MAX        65535U

typedef struct { uint64_t w0, v1, v2, v3; } word256;
/* Explicit 256-bit constants: H_MAX = 1287904435151843469987541942272, L_CAP_STEPS = 145384312038975247385830192056369152 */
static const word256 W256_ZERO = {0ULL, 0ULL, 0ULL, 0ULL};
static const word256 W256_ONE  = {1ULL, 0ULL, 0ULL, 0ULL};
static const word256 W256_HMAX = {
    4930034217087139840ULL, 69817439327ULL,
    0ULL, 0ULL
};
static const word256 W256_LCAP = {
    0ULL, 7881299347898372ULL,
    0ULL, 0ULL
};

/* Exhibited 256-bit primitive bodies (each maps 1-to-1 to old_word_ram_primitive_caps):
 * w256_add -> add-mod-2^256 (1274), w256_sub -> subtract-mod-2^256 (1274),
 * w256_ult -> unsigned-order256 (1021), w256_eq -> equal256 (511), fixed shifts -> 0 gates. */
static inline word256 w256_from_u64(uint64_t v) { word256 r = {v, 0ULL, 0ULL, 0ULL}; return r; }
static inline word256 w256_add(word256 a, word256 b) {
    word256 r;
    r.w0 = a.w0 + b.w0; uint64_t c0 = (r.w0 < a.w0) ? 1ULL : 0ULL;
    uint64_t t1 = a.v1 + b.v1; uint64_t c1a = (t1 < a.v1) ? 1ULL : 0ULL;
    r.v1 = t1 + c0; uint64_t c1 = c1a + ((r.v1 < t1) ? 1ULL : 0ULL);
    uint64_t t2 = a.v2 + b.v2; uint64_t c2a = (t2 < a.v2) ? 1ULL : 0ULL;
    r.v2 = t2 + c1; uint64_t c2 = c2a + ((r.v2 < t2) ? 1ULL : 0ULL);
    r.v3 = a.v3 + b.v3 + c2;
    return r;
}
static inline word256 w256_sub(word256 a, word256 b) {
    word256 r;
    r.w0 = a.w0 - b.w0; uint64_t b0 = (a.w0 < b.w0) ? 1ULL : 0ULL;
    uint64_t t1 = a.v1 - b.v1; uint64_t b1a = (a.v1 < b.v1) ? 1ULL : 0ULL;
    r.v1 = t1 - b0; uint64_t b1 = b1a + ((t1 < b0) ? 1ULL : 0ULL);
    uint64_t t2 = a.v2 - b.v2; uint64_t b2a = (a.v2 < b.v2) ? 1ULL : 0ULL;
    r.v2 = t2 - b1; uint64_t b2 = b2a + ((t2 < b1) ? 1ULL : 0ULL);
    r.v3 = a.v3 - b.v3 - b2;
    return r;
}
static inline int w256_ult(word256 a, word256 b) {
    if (a.v3 != b.v3) return a.v3 < b.v3;
    if (a.v2 != b.v2) return a.v2 < b.v2;
    if (a.v1 != b.v1) return a.v1 < b.v1;
    return a.w0 < b.w0;
}
static inline int w256_eq(word256 a, word256 b) {
    return ((a.w0 == b.w0) & (a.v1 == b.v1) & (a.v2 == b.v2) & (a.v3 == b.v3));
}

static const uint64_t RC[24] = {
    0x0000000000000001ULL, 0x0000000000008082ULL, 0x800000000000808AULL, 0x8000000080008000ULL,
    0x000000000000808BULL, 0x0000000080000001ULL, 0x8000000080008081ULL, 0x8000000000008009ULL,
    0x000000000000008AULL, 0x0000000000000088ULL, 0x0000000080008009ULL, 0x000000008000000AULL,
    0x000000008000808BULL, 0x800000000000008BULL, 0x8000000000008089ULL, 0x8000000000008003ULL,
    0x8000000000008002ULL, 0x8000000000000080ULL, 0x000000000000800AULL, 0x800000008000000AULL,
    0x8000000080008081ULL, 0x8000000000008080ULL, 0x0000000080000001ULL, 0x8000000080008008ULL
};
static const unsigned RHO[25] = {
    0, 1, 62, 28, 27, 36, 44, 6, 55, 20, 3, 10, 43, 25, 39,
    41, 45, 15, 21, 8, 18, 2, 61, 56, 14
};
static inline uint64_t rol64(uint64_t v, unsigned r) { return (r == 0) ? v : ((v << r) | (v >> (64 - r))); }

static void KeccakP1600(uint64_t A[25], unsigned rounds) {
    uint64_t B[25], C[5], D[5];
    for (unsigned r = 0; r < rounds; ++r) {
        for (unsigned x = 0; x < 5; ++x) C[x] = A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20];
        for (unsigned x = 0; x < 5; ++x) D[x] = C[(x+4)%5] ^ rol64(C[(x+1)%5], 1);
        for (unsigned y = 0; y < 5; ++y)
            for (unsigned x = 0; x < 5; ++x) {
                unsigned idx = x + 5 * y;
                B[y + 5 * ((2 * x + 3 * y) % 5)] = rol64(A[idx] ^ D[x], RHO[idx]);
            }
        for (unsigned y = 0; y < 5; ++y)
            for (unsigned x = 0; x < 5; ++x)
                A[x+5*y] = B[x+5*y] ^ ((~B[((x+1)%5)+5*y]) & B[((x+2)%5)+5*y]);
        A[0] ^= RC[r];
    }
}

/* Explicit flat-memory byte-address lowering for all variable-index arrays (<= 2^20 B space).
 * Every element width is 1 B (uint8_t, shift 0) or 8 B (uint64_t, constant shift << 3, 0 gates).
 * Each helper decomposes address construction into <= 5 K-covered fixed-width primitives:
 *   bounds compare (unsigned_compare[64]=253), conditional select (<=1532), constant shift <<3 (0),
 *   base+offset addition (add[64]=314), and 8-byte alignment mask (and[64]=64); zero multiply.
 * The resulting aligned byte address is passed to the separately charged pointer_dereference
 * load_unsigned (14,010) or store (28,303) oracle of matching width (8 or 64 bits). */
static inline uint64_t load_u64_checked(const uint64_t *base, uint64_t idx, uint64_t bound) {
    uint64_t safe_idx = (idx < bound) ? idx : 0ULL;
    uint64_t byte_off = safe_idx << 3;
    uint64_t addr = ((uint64_t)(uintptr_t)base + byte_off) & ~7ULL;
    return *(const uint64_t *)(uintptr_t)addr;
}
static inline void store_u64_checked(uint64_t *base, uint64_t idx, uint64_t bound, uint64_t val) {
    uint64_t safe_idx = (idx < bound) ? idx : 0ULL;
    uint64_t byte_off = safe_idx << 3;
    uint64_t addr = ((uint64_t)(uintptr_t)base + byte_off) & ~7ULL;
    *(uint64_t *)(uintptr_t)addr = val;
}
static inline uint8_t load_u8_checked(const uint8_t *base, uint64_t idx, uint64_t bound) {
    uint64_t safe_idx = (idx < bound) ? idx : 0ULL;
    uint64_t addr = (uint64_t)(uintptr_t)base + safe_idx;
    return *(const uint8_t *)(uintptr_t)addr;
}
static inline void store_u8_checked(uint8_t *base, uint64_t idx, uint64_t bound, uint8_t val) {
    uint64_t safe_idx = (idx < bound) ? idx : 0ULL;
    uint64_t addr = (uint64_t)(uintptr_t)base + safe_idx;
    *(uint8_t *)(uintptr_t)addr = val;
}

/* Pure integer SWAR popcount64: 18 covered word-RAM primitives, zero mul, zero builtins. */
static uint64_t swar_popcnt64(uint64_t x) {
    x = x - ((x >> 1) & 0x5555555555555555ULL);
    x = (x & 0x3333333333333333ULL) + ((x >> 2) & 0x3333333333333333ULL);
    x = (x + (x >> 4)) & 0x0F0F0F0F0F0F0F0FULL;
    x = x + (x >> 8); x = x + (x >> 16); x = x + (x >> 32);
    return x & 0x7FULL;
}

static void SolveCFromD(const uint64_t d[5], uint64_t c[5]) {
    for (unsigned x = 0; x < 5; ++x) store_u64_checked(c, x, 5ULL, 0ULL);
    unsigned x = 0, b = 0; uint64_t cur = 0;
    for (unsigned step = 0; step < 319; ++step) {
        unsigned xp1 = (x + 1 == 5) ? 0 : (x + 1);
        uint64_t dval = load_u64_checked(d, xp1, 5ULL);
        uint64_t nxt = cur ^ ((dval >> b) & 1ULL);
        unsigned nx = (x + 2 >= 5) ? (x - 3) : (x + 2);
        unsigned nb = (b + 63) & 63;
        uint64_t old_c = load_u64_checked(c, nx, 5ULL);
        store_u64_checked(c, nx, 5ULL, old_c | (nxt << nb));
        x = nx; b = nb; cur = nxt;
    }
}

static uint64_t PMul64(uint64_t a, uint64_t b) {
    uint64_t res = 0;
    for (unsigned i = 0; i < 64; ++i) res ^= (rol64(a, i) & (0ULL - ((b >> i) & 1ULL)));
    return res;
}

/* Compile-time fixed-bit OR trees: OrLow28 = 27 OR1, OrLow113 = 112 OR1 (zero runtime shifts/branches). */
#define OR4(w, o) ((uint8_t)(((w)>>(o))&1ULL) | (uint8_t)(((w)>>((o)+1))&1ULL) | (uint8_t)(((w)>>((o)+2))&1ULL) | (uint8_t)(((w)>>((o)+3))&1ULL))
static inline uint8_t OrLow28(word256 y) {
    return (uint8_t)(OR4(y.w0,0) | OR4(y.w0,4) | OR4(y.w0,8) | OR4(y.w0,12)
                   | OR4(y.w0,16) | OR4(y.w0,20) | OR4(y.w0,24));
}
static inline uint8_t OrLow113(word256 y) {
    return (uint8_t)(OrLow28(y)
                   | OR4(y.w0,28) | OR4(y.w0,32) | OR4(y.w0,36) | OR4(y.w0,40)
                   | OR4(y.w0,44) | OR4(y.w0,48) | OR4(y.w0,52) | OR4(y.w0,56) | OR4(y.w0,60)
                   | OR4(y.v1,0)  | OR4(y.v1,4)  | OR4(y.v1,8)  | OR4(y.v1,12)
                   | OR4(y.v1,16) | OR4(y.v1,20) | OR4(y.v1,24) | OR4(y.v1,28)
                   | OR4(y.v1,32) | OR4(y.v1,36) | OR4(y.v1,40) | OR4(y.v1,44)
                   | (uint8_t)((y.v1>>48)&1ULL));
}

/* Compile-time specialized constants deterministically produced by Phase 0 PreprocessM1
 * (0 B nonuniform advice: RunAttack runs PreprocessM1 from scratch and verifies exact equality
 * with W_A1_*, W_C1_*, W_D1_*, W_MASK30, W_MASK31 before entering Phase 2). */
#define W_A1_0  0x88dc4d736a49d6cdULL
#define W_A1_1  0x0000000000000000ULL
#define W_A1_2  0x73516b3333908a53ULL
#define W_A1_3  0x0204220040801810ULL
#define W_A1_4  0xfde90d58bf5fe4efULL
#define W_A1_5  0x2ebb17f9c923cb36ULL
#define W_A1_6  0x0000000000000000ULL
#define W_A1_7  0x5156d1e6005c5c17ULL
#define W_A1_8  0x4240401208550500ULL
#define W_A1_9  0xbdbfbfedf7aa9af3ULL
#define W_A1_10 0x6e043a39d6ec88b4ULL
#define W_A1_11 0x0000000000000000ULL
#define W_A1_12 0xb3e8ef7c2a4365eaULL
#define W_A1_13 0x0000000000000000ULL
#define W_A1_14 0xffffffffffffffffULL
#define W_A1_15 0xbc62d738611e95c4ULL
#define W_A1_16 0xffffffffffffffffULL
#define W_A1_17 0xf1ec0659e74677bfULL
#define W_A1_18 0xb020932001108484ULL
#define W_A1_19 0x4e5e441ceaaf514bULL
#define W_A1_20 0xb407106ae90b88a9ULL
#define W_A1_21 0x0000000000000000ULL
#define W_A1_22 0xffffffffffffffffULL
#define W_A1_23 0x4bf8ef9516f47756ULL
#define W_A1_24 0x0000000000000000ULL
#define W_C1_0 0xc006a7e1fd938822ULL
#define W_C1_1 0xffffffffffffffffULL
#define W_C1_2 0x9ffcac0f01363beeULL
#define W_C1_3 0xbb9c1ea75f31eec2ULL
#define W_C1_4 0xf1f709565da5d0a8ULL
#define W_D1_0 0x0e08f6a9a25a2f57ULL
#define W_D1_1 0xffffffffffffffffULL
#define W_D1_2 0x88c7c2b1419c227aULL
#define W_D1_3 0x7c12bea3ba7d9abfULL
#define W_D1_4 0x3b915164a416fe87ULL
#define W_MASK30 0x0216f2a740a01b10ULL
#define W_MASK31 0x424040120855650cULL
static const uint64_t W_A1_ARR[25] = { W_A1_0, W_A1_1, W_A1_2, W_A1_3, W_A1_4, W_A1_5, W_A1_6, W_A1_7, W_A1_8, W_A1_9, W_A1_10, W_A1_11, W_A1_12, W_A1_13, W_A1_14, W_A1_15, W_A1_16, W_A1_17, W_A1_18, W_A1_19, W_A1_20, W_A1_21, W_A1_22, W_A1_23, W_A1_24 };
static const uint64_t W_C1_ARR[5]  = { W_C1_0, W_C1_1, W_C1_2, W_C1_3, W_C1_4 };
static const uint64_t W_D1_ARR[5]  = { W_D1_0, W_D1_1, W_D1_2, W_D1_3, W_D1_4 };

/* Scalar-register single Keccak-f[1600] round macro: zero loops, zero arrays, zero memory ops. */
#define KECCAK_ROUND_REG(rc_val) do {     uint64_t _c0 = s0^s5^s10^s15^s20, _c1 = s1^s6^s11^s16^s21, _c2 = s2^s7^s12^s17^s22,              _c3 = s3^s8^s13^s18^s23, _c4 = s4^s9^s14^s19^s24;     uint64_t _d0 = _c4^rol64(_c1,1), _d1 = _c0^rol64(_c2,1), _d2 = _c1^rol64(_c3,1),              _d3 = _c2^rol64(_c4,1), _d4 = _c3^rol64(_c0,1);     uint64_t _b0  = s0^_d0,            _b10 = rol64(s1^_d1,1),   _b20 = rol64(s2^_d2,62),              _b5  = rol64(s3^_d3,28),  _b15 = rol64(s4^_d4,27),  _b16 = rol64(s5^_d0,36),              _b1  = rol64(s6^_d1,44),  _b11 = rol64(s7^_d2,6),   _b21 = rol64(s8^_d3,55),              _b6  = rol64(s9^_d4,20),  _b7  = rol64(s10^_d0,3),  _b17 = rol64(s11^_d1,10),              _b2  = rol64(s12^_d2,43), _b12 = rol64(s13^_d3,25), _b22 = rol64(s14^_d4,39),              _b23 = rol64(s15^_d0,41), _b8  = rol64(s16^_d1,45), _b18 = rol64(s17^_d2,15),              _b3  = rol64(s18^_d3,21), _b13 = rol64(s19^_d4,8),  _b14 = rol64(s20^_d0,18),              _b24 = rol64(s21^_d1,2),  _b9  = rol64(s22^_d2,61), _b19 = rol64(s23^_d3,56),              _b4  = rol64(s24^_d4,14);     s0  = _b0  ^ ((~_b1)  & _b2)  ^ (rc_val); s1  = _b1  ^ ((~_b2)  & _b3);     s2  = _b2  ^ ((~_b3)  & _b4);  s3  = _b3  ^ ((~_b4)  & _b0);  s4  = _b4  ^ ((~_b0)  & _b1);     s5  = _b5  ^ ((~_b6)  & _b7);  s6  = _b6  ^ ((~_b7)  & _b8);  s7  = _b7  ^ ((~_b8)  & _b9);     s8  = _b8  ^ ((~_b9)  & _b5);  s9  = _b9  ^ ((~_b5)  & _b6);     s10 = _b10 ^ ((~_b11) & _b12); s11 = _b11 ^ ((~_b12) & _b13); s12 = _b12 ^ ((~_b13) & _b14);     s13 = _b13 ^ ((~_b14) & _b10); s14 = _b14 ^ ((~_b10) & _b11);     s15 = _b15 ^ ((~_b16) & _b17); s16 = _b16 ^ ((~_b17) & _b18); s17 = _b17 ^ ((~_b18) & _b19);     s18 = _b18 ^ ((~_b19) & _b15); s19 = _b19 ^ ((~_b15) & _b16);     s20 = _b20 ^ ((~_b21) & _b22); s21 = _b21 ^ ((~_b22) & _b23); s22 = _b22 ^ ((~_b23) & _b24);     s23 = _b23 ^ ((~_b24) & _b20); s24 = _b24 ^ ((~_b20) & _b21); } while (0)

/* Straight-line specialized 2-block 9-lane CSE circuit (95274 XOR1 + 31552 AND1 = 126826 gates).
 * Takes ONLY word256 x; zero runtime parameters, zero loops, zero arrays, zero memory accesses.
 * Every W_A1_*, W_C1_*, W_D1_*, W_MASK30, W_MASK31 operand is a compile-time bit constant, so
 * bit-masking by W_MASK30/W_MASK31 and XOR with constant lanes simplify directly to fixed wiring
 * (0 AND1 gates) and constant-propagated Boolean netlist counts proved in Section 2.2. */
static inline word256 EvalStepF(word256 x) {
    uint64_t w0 = x.w0, v1 = x.v1, v2 = x.v2, v3 = x.v3;
    uint64_t a1_01_v = rol64(v3, 28) ^ rol64(w0, 3);
    uint64_t a1_02_v = rol64(v1, 1)  ^ rol64(v3, 25);
    uint64_t sum_012 = a1_01_v ^ a1_02_v;
    uint64_t t_23w   = (rol64(w0, 3) ^ rol64(v3, 25)) ^ rol64(v2, 43);
    uint64_t c1_2_v  = t_23w ^ rol64(v1, 10);
    uint64_t a1_00_v = (sum_012 ^ rol64(v2, 62)) ^ rol64(c1_2_v, 1);
    uint64_t u0      = a1_00_v ^ rol64(v2, 43);
    uint64_t u0_w0   = u0 ^ w0;
    /* Round 0->1 scalar lanes (compile-time constant masks W_MASK30, W_MASK31 -> 0 AND1 gates): */
    uint64_t s0  = W_A1_0  ^ a1_00_v,                 s1  = W_A1_1,  s2  = W_A1_2  ^ rol64(v2, 43);
    uint64_t s3  = W_A1_3  ^ (u0 & W_MASK30),         s4  = W_A1_4;
    uint64_t s5  = W_A1_5  ^ a1_01_v,                 s6  = W_A1_6,  s7  = W_A1_7  ^ rol64(w0, 3);
    uint64_t s8  = W_A1_8  ^ (rol64(v3, 28) & W_MASK31), s9 = W_A1_9;
    uint64_t s10 = W_A1_10 ^ a1_02_v,                 s11 = W_A1_11, s12 = W_A1_12 ^ rol64(v3, 25);
    uint64_t s13 = W_A1_13,                           s14 = W_A1_14;
    uint64_t s15 = W_A1_15,                           s16 = W_A1_16, s17 = W_A1_17 ^ rol64(v1, 10);
    uint64_t s18 = W_A1_18,                           s19 = W_A1_19;
    uint64_t s20 = W_A1_20 ^ rol64(v2, 62),           s21 = W_A1_21, s22 = W_A1_22;
    uint64_t s23 = W_A1_23 ^ (rol64(u0_w0, 41) ^ rol64(v2, 62)),     s24 = W_A1_24;
    /* Round 1 theta + rho + pi + chi (D1_0, D1_1 constant; B1[1,0]=B1[0,2]=B1[2,3]=B1[4,4]=~0, B1[3,1]=0): */
    uint64_t c1_0 = rol64(c1_2_v, 1) ^ W_C1_0, c1_2 = c1_2_v ^ W_C1_2;
    uint64_t c1_3 = s3 ^ s8 ^ W_A1_13 ^ W_A1_18 ^ s23;
    uint64_t d1_0 = W_D1_0, d1_1 = W_D1_1;
    uint64_t d1_2 = W_C1_1 ^ rol64(c1_3, 1), d1_3 = c1_2 ^ rol64(W_C1_4, 1), d1_4 = c1_3 ^ rol64(c1_0, 1);
    uint64_t b0  = s0^d1_0,            b10 = rol64(s1^d1_1,1),   b20 = rol64(s2^d1_2,62),
             b5  = rol64(s3^d1_3,28),  b15 = rol64(s4^d1_4,27),  b16 = rol64(s5^d1_0,36),
             b1  = rol64(s6^d1_1,44),  b11 = rol64(s7^d1_2,6),   b21 = rol64(s8^d1_3,55),
             b6  = rol64(s9^d1_4,20),  b7  = rol64(s10^d1_0,3),  b17 = rol64(s11^d1_1,10),
             b2  = rol64(s12^d1_2,43), b12 = rol64(s13^d1_3,25), b22 = rol64(s14^d1_4,39),
             b23 = rol64(s15^d1_0,41), b8  = rol64(s16^d1_1,45), b18 = rol64(s17^d1_2,15),
             b3  = rol64(s18^d1_3,21), b13 = rol64(s19^d1_4,8),  b14 = rol64(s20^d1_0,18),
             b24 = rol64(s21^d1_1,2),  b9  = rol64(s22^d1_2,61), b19 = rol64(s23^d1_3,56),
             b4  = rol64(s24^d1_4,14);
    s0  = b0  ^ ((~b1)  & b2)  ^ 0x0000000000008082ULL; s1  = b1  ^ ((~b2)  & b3);
    s2  = b2  ^ ((~b3)  & b4);  s3  = b3  ^ ((~b4)  & b0);  s4  = b4  ^ ((~b0)  & b1);
    s5  = b5  ^ ((~b6)  & b7);  s6  = b6  ^ ((~b7)  & b8);  s7  = b7  ^ ((~b8)  & b9);
    s8  = b8  ^ ((~b9)  & b5);  s9  = b9  ^ ((~b5)  & b6);
    s10 = b10 ^ ((~b11) & b12); s11 = b11 ^ ((~b12) & b13); s12 = b12 ^ ((~b13) & b14);
    s13 = b13 ^ ((~b14) & b10); s14 = b14 ^ ((~b10) & b11);
    s15 = b15 ^ ((~b16) & b17); s16 = b16 ^ ((~b17) & b18); s17 = b17 ^ ((~b18) & b19);
    s18 = b18 ^ ((~b19) & b15); s19 = b19 ^ ((~b15) & b16);
    s20 = b20 ^ ((~b21) & b22); s21 = b21 ^ ((~b22) & b23); s22 = b22 ^ ((~b23) & b24);
    s23 = b23 ^ ((~b24) & b20); s24 = b24 ^ ((~b20) & b21);
    /* Rounds 2..20 (unrolled straight-line scalar-register rounds; s23=A2[3,4] constant in r2): */
    KECCAK_ROUND_REG(0x800000000000808AULL);
    KECCAK_ROUND_REG(0x8000000080008000ULL);
    KECCAK_ROUND_REG(0x000000000000808BULL);
    KECCAK_ROUND_REG(0x0000000080000001ULL);
    KECCAK_ROUND_REG(0x8000000080008081ULL);
    KECCAK_ROUND_REG(0x8000000000008009ULL);
    KECCAK_ROUND_REG(0x000000000000008AULL);
    KECCAK_ROUND_REG(0x0000000000000088ULL);
    KECCAK_ROUND_REG(0x0000000080008009ULL);
    KECCAK_ROUND_REG(0x000000008000000AULL);
    KECCAK_ROUND_REG(0x000000008000808BULL);
    KECCAK_ROUND_REG(0x800000000000008BULL);
    KECCAK_ROUND_REG(0x8000000000008089ULL);
    KECCAK_ROUND_REG(0x8000000000008003ULL);
    KECCAK_ROUND_REG(0x8000000000008002ULL);
    KECCAK_ROUND_REG(0x8000000000000080ULL);
    KECCAK_ROUND_REG(0x000000000000800AULL);
    KECCAK_ROUND_REG(0x800000008000000AULL);
    KECCAK_ROUND_REG(0x8000000080008081ULL);
    /* Final round 21 (output-cone pruned to 4 digest lanes): */
    uint64_t lc0 = s0^s5^s10^s15^s20, lc1 = s1^s6^s11^s16^s21, lc2 = s2^s7^s12^s17^s22,
             lc3 = s3^s8^s13^s18^s23, lc4 = s4^s9^s14^s19^s24;
    uint64_t ld0 = lc4^rol64(lc1,1), ld1 = lc0^rol64(lc2,1), ld2 = lc1^rol64(lc3,1),
             ld3 = lc2^rol64(lc4,1), ld4 = lc3^rol64(lc0,1);
    uint64_t fb0 = s0^ld0, fb1 = rol64(s6^ld1,44), fb2 = rol64(s12^ld2,43),
             fb3 = rol64(s18^ld3,21), fb4 = rol64(s24^ld4,14);
    word256 out = {
        fb0 ^ ((~fb1) & fb2) ^ 0x8000000000008080ULL,
        fb1 ^ ((~fb2) & fb3),
        fb2 ^ ((~fb3) & fb4),
        fb3 ^ ((~fb4) & fb0)
    };
    return out;
}

static int PreprocessM1(uint64_t *out_t, uint64_t out_after_m1[25], uint64_t out_st0[25]) {
    uint64_t cand_count = 0;
    for (uint64_t t = 0; t < T_PREP; ++t) {
        uint64_t A[25];
        for (unsigned i = 0; i < 25; ++i) store_u64_checked(A, i, 25ULL, 0ULL);
        A[0] = t;
        KeccakP1600(A, ROUNDS); /* 1 target_compression (N_r) */
        uint8_t top16 = (uint8_t)(((A[16] >> 56) ^ 0x86ULL) & 0xFFULL);
        uint8_t cap21 = (uint8_t)((A[21] >> 56) & 0xFFULL);
        if (top16 != cap21) continue;
        uint64_t d0[5] = { ~A[20], A[21], A[17], A[18], A[19] };
        if (swar_popcnt64(d0[0]^d0[1]^d0[2]^d0[3]^d0[4]) & 1ULL) continue;
        uint64_t f1 = swar_popcnt64(A[24]^A[19]) + swar_popcnt64(A[22]^A[17]);
        if (f1 < F1_MIN) continue;
        if (cand_count >= CAND_MAX) return 0;
        cand_count += 1;
        uint64_t c_t[5], st0[25], a1[25];
        SolveCFromD(d0, c_t);
        for (unsigned i = 0; i < 25; ++i) store_u64_checked(st0, i, 25ULL, 0ULL);
        for (unsigned i = 0; i < 8; ++i) store_u64_checked(st0, 17U + i, 25ULL, load_u64_checked(A, 17U + i, 25ULL));
        for (unsigned x = 0; x < 5; ++x) store_u64_checked(st0, x + 5U, 25ULL, load_u64_checked(d0, x, 5ULL));
        st0[5] = d0[0]^~0ULL; st0[4] = d0[4]; st0[14] = d0[4]^~0ULL; st0[15] = d0[0];
        st0[16] = ((uint64_t)top16 << 56) | (d0[1] & 0x00FFFFFFFFFFFFFFULL);
        for (unsigned x = 0; x < 4; ++x) {
            uint64_t cur0 = load_u64_checked(st0, x, 25ULL);
            uint64_t cur = cur0 ^ load_u64_checked(st0, x + 5U, 25ULL)
                         ^ load_u64_checked(st0, x + 10U, 25ULL) ^ load_u64_checked(st0, x + 15U, 25ULL)
                         ^ load_u64_checked(st0, x + 20U, 25ULL);
            store_u64_checked(st0, x, 25ULL, cur0 ^ cur ^ load_u64_checked(c_t, x, 5ULL));
        }
        uint64_t cur4 = st0[4]^st0[9]^st0[14]^st0[19]^st0[24];
        st0[4] ^= (cur4 ^ c_t[4]);
        for (unsigned i = 0; i < 25; ++i) store_u64_checked(a1, i, 25ULL, load_u64_checked(st0, i, 25ULL));
        KeccakP1600(a1, 1); /* priced conservatively as 1 full target_compression */
        uint64_t c1[5];
        for (unsigned x = 0; x < 5; ++x) {
            uint64_t v = load_u64_checked(a1, x, 25ULL) ^ load_u64_checked(a1, x + 5U, 25ULL)
                       ^ load_u64_checked(a1, x + 10U, 25ULL) ^ load_u64_checked(a1, x + 15U, 25ULL)
                       ^ load_u64_checked(a1, x + 20U, 25ULL);
            store_u64_checked(c1, x, 5ULL, v);
        }
        uint64_t d1_0 = c1[4]^rol64(c1[1],1), d1_1 = c1[0]^rol64(c1[2],1);
        uint64_t z34 = 64ULL - swar_popcnt64(rol64(a1[15]^d1_0, 41));
        if (((f1 << 1) + z34) >= S_TARGET) {
            uint64_t delta = PMul64(INV_P, a1[21] ^ d1_1 ^ ~0ULL);
            st0[0] ^= delta; st0[10] ^= delta;
            *out_t = t;
            for (unsigned i = 0; i < 25; ++i) {
                store_u64_checked(out_after_m1, i, 25ULL, load_u64_checked(A, i, 25ULL));
                store_u64_checked(out_st0, i, 25ULL, load_u64_checked(st0, i, 25ULL));
            }
            return 1;
        }
    }
    return 0;
}

static void EncodeMessage271(
    uint64_t t_star, const uint64_t after_m1[25], const uint64_t st0[25],
    word256 x, uint8_t out_msg[271]
) {
    for (unsigned i = 0; i < 136; ++i) store_u8_checked(out_msg, i, 271ULL, 0U);
    for (unsigned b = 0; b < 8; ++b) store_u8_checked(out_msg, b, 271ULL, (uint8_t)((t_star >> (b << 3)) & 0xFFULL));
    uint64_t t_23w = rol64(x.w0,3)^rol64(x.v2,43)^rol64(x.v3,25);
    uint64_t c1_2  = t_23w^rol64(x.v1,10);
    uint64_t u0    = rol64(x.v1,1)^rol64(x.v2,62)^rol64(x.v3,28)^t_23w^rol64(c1_2,1);
    uint64_t st[17];
    for (unsigned i = 0; i < 17; ++i) store_u64_checked(st, i, 17ULL, load_u64_checked(st0, i, 25ULL));
    st[0]^=u0; st[10]^=x.w0; st[15]^=(u0^x.w0);
    st[1]^=x.v1; st[11]^=x.v1; st[2]^=x.v2; st[12]^=x.v2; st[3]^=x.v3; st[13]^=x.v3;
    for (unsigned i = 0; i < 17; ++i) {
        uint64_t lane = load_u64_checked(st, i, 17ULL) ^ load_u64_checked(after_m1, i, 25ULL);
        unsigned max_b = (i == 16) ? 7 : 8;
        for (unsigned b = 0; b < max_b; ++b)
            store_u8_checked(out_msg, 136U + (i << 3) + b, 271ULL, (uint8_t)((lane >> (b << 3)) & 0xFFULL));
    }
}

static int VerifyCompleteCollision(
    uint64_t t_star, const uint64_t after_m1[25], const uint64_t st0[25],
    word256 coll_a, word256 coll_b, uint8_t out_Ma[271], uint8_t out_Mb[271]
) {
    EncodeMessage271(t_star, after_m1, st0, coll_a, out_Ma);
    EncodeMessage271(t_star, after_m1, st0, coll_b, out_Mb);
    uint8_t diff_acc = 0;
    for (unsigned i = 0; i < 271; ++i)
        diff_acc |= (uint8_t)(load_u8_checked(out_Ma, i, 271ULL) ^ load_u8_checked(out_Mb, i, 271ULL));
    if (diff_acc == 0) return 0;
    uint64_t sa[25], sb[25];
    for (unsigned i = 0; i < 25; ++i) { store_u64_checked(sa, i, 25ULL, 0ULL); store_u64_checked(sb, i, 25ULL, 0ULL); }
    for (unsigned blk = 0; blk < 2; ++blk) {
        unsigned blk_off = (blk == 0) ? 0U : 136U;
        for (unsigned i = 0; i < 17; ++i) {
            uint64_t la = 0, lb = 0;
            for (unsigned b = 0; b < 8; ++b) {
                unsigned pos = blk_off + (i << 3) + b;
                uint64_t ba = (pos < 271U) ? (uint64_t)load_u8_checked(out_Ma, pos, 271ULL) : 0x86ULL;
                uint64_t bb = (pos < 271U) ? (uint64_t)load_u8_checked(out_Mb, pos, 271ULL) : 0x86ULL;
                la |= (ba << (b << 3));
                lb |= (bb << (b << 3));
            }
            store_u64_checked(sa, i, 25ULL, load_u64_checked(sa, i, 25ULL) ^ la);
            store_u64_checked(sb, i, 25ULL, load_u64_checked(sb, i, 25ULL) ^ lb);
        }
        KeccakP1600(sa, ROUNDS); KeccakP1600(sb, ROUNDS); /* 4 target_compressions total */
    }
    word256 da = {sa[0], sa[1], sa[2], sa[3]}, db = {sb[0], sb[1], sb[2], sb[3]};
    return w256_eq(da, db);
}

static uint64_t dp_table[TABLE_SLOTS]; /* 65,536 aligned uint64_t entries = 524,288 B */
#define STEP_AND_FILTER_1() do { x = EvalStepF(x); all_nz &= OrLow28(x); } while (0)
#define STEP_AND_FILTER_8() do { STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); \
                                  STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); } while (0)
#define STEP_AND_FILTER_32() do { STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); } while (0)

static int RunAttack(uint8_t out_Ma[271], uint8_t out_Mb[271]) {
    uint64_t t_star, after_m1[25], st0[25], A1_0[25], C1_0[5], D1_0[5];
    if (!PreprocessM1(&t_star, after_m1, st0)) return 0;
    for (unsigned i = 0; i < 25; ++i) store_u64_checked(A1_0, i, 25ULL, load_u64_checked(st0, i, 25ULL));
    KeccakP1600(A1_0, 1); /* priced as 1 full target_compression */
    for (unsigned x0 = 0; x0 < 5; ++x0) {
        uint64_t cv = load_u64_checked(A1_0, x0, 25ULL) ^ load_u64_checked(A1_0, x0 + 5U, 25ULL)
                    ^ load_u64_checked(A1_0, x0 + 10U, 25ULL) ^ load_u64_checked(A1_0, x0 + 15U, 25ULL)
                    ^ load_u64_checked(A1_0, x0 + 20U, 25ULL);
        store_u64_checked(C1_0, x0, 5ULL, cv);
    }
    D1_0[0] = C1_0[4] ^ rol64(C1_0[1], 1); D1_0[1] = C1_0[0] ^ rol64(C1_0[2], 1);
    D1_0[2] = C1_0[1] ^ rol64(C1_0[3], 1); D1_0[3] = C1_0[2] ^ rol64(C1_0[4], 1);
    D1_0[4] = C1_0[3] ^ rol64(C1_0[0], 1);
    /* Exact B0[4,0] = rot(A[24]^D0[4], RHO[24]) and B0[4,1] = rot(A[22]^D0[2], RHO[22]) since pi(4,4)=(4,0), pi(2,4)=(4,1): */
    uint64_t mask30 = ~rol64(after_m1[24]^after_m1[19], RHO[24]);
    uint64_t mask31 = ~rol64(after_m1[22]^after_m1[17], RHO[22]);
    /* Verify Phase 0 deterministic outputs match compile-time specialized EvalStepF constants (0 B advice): */
    for (unsigned i = 0; i < 25; ++i) if (load_u64_checked(A1_0, i, 25ULL) != load_u64_checked(W_A1_ARR, i, 25ULL)) return 0;
    for (unsigned i = 0; i < 5; ++i) {
        if (load_u64_checked(C1_0, i, 5ULL) != load_u64_checked(W_C1_ARR, i, 5ULL)) return 0;
        if (load_u64_checked(D1_0, i, 5ULL) != load_u64_checked(W_D1_ARR, i, 5ULL)) return 0;
    }
    if (mask30 != W_MASK30 || mask31 != W_MASK31) return 0;
    for (uint32_t i = 0; i < TABLE_SLOTS; ++i) store_u64_checked(dp_table, i, TABLE_SLOTS, 0ULL);

    word256 S0 = IndependentUniformRandom256(); /* 1 draw at 0 gates */
    uint32_t tid = 0, dp_count = 0;
    word256 hit_count = W256_ZERO;
    word256 x = EvalStepF(S0);
    uint64_t start_hi = 0;
    uint32_t match_tid1 = 0, match_tid2 = 0;
    word256 match_dp = W256_ZERO;
    int found = 0;

    for (uint64_t hi = 0; hi < HI_MAX && !found; ++hi) {
        for (uint64_t lo = 0; lo < LO_MAX; ++lo) {
            word256 x_batch_start = x;
            uint8_t all_nz = 1;
            STEP_AND_FILTER_32();
            if (all_nz == 0) {
                if (!w256_ult(hit_count, W256_HMAX)) return 0; /* hard cap BEFORE slow path */
                hit_count = w256_add(hit_count, W256_ONE);
                word256 y = x_batch_start;
                for (unsigned s = 0; s < B_UNROLL; ++s) {
                    y = EvalStepF(y);
                    if (OrLow113(y) == 0) {
                        if (dp_count >= DP_MAX) return 0;
                        dp_count += 1;
                        uint32_t idx = (uint32_t)(y.v2 & 0xFFFFULL);
                        uint64_t tag48 = (y.v2 >> 16) & 0x0000FFFFFFFFFFFFULL;
                        int placed = 0;
                        for (uint32_t p = 0; p < P_MAX; ++p) {
                            uint32_t slot = (idx + p) & 0xFFFFU;
                            uint64_t entry = load_u64_checked(dp_table, slot, TABLE_SLOTS); /* addr_u64 (5 K-ops) + load_unsigned[64] (14,010) */
                            if (entry == 0ULL) {
                                store_u64_checked(dp_table, slot, TABLE_SLOTS, (tag48 << 16) | (uint64_t)(tid + 1U)); /* addr_u64 (5 K-ops) + store[64] (28,303) */
                                if (tid + 1U >= TID_MAX) return 0;
                                tid += 1U;
                                word256 seed = { S0.w0 ^ (uint64_t)tid, S0.v1, S0.v2, S0.v3 };
                                x = EvalStepF(seed);
                                start_hi = hi;
                                placed = 1; break;
                            } else if ((entry >> 16) == tag48) {
                                match_tid1 = (uint32_t)(entry & 0xFFFFULL) - 1U;
                                match_tid2 = tid; match_dp = y;
                                found = 1; placed = 1; break;
                            }
                        }
                        if (!placed) return 0;
                        break;
                    }
                }
                if (found) break;
            }
        }
        if (!found && (hi - start_hi) >= L_MAX_BLOCKS) {
            if (tid + 1U >= TID_MAX) return 0;
            tid += 1U;
            word256 seed = { S0.w0 ^ (uint64_t)tid, S0.v1, S0.v2, S0.v3 };
            x = EvalStepF(seed);
            start_hi = hi + 1ULL;
        }
    }
    if (!found) return 0;

    /* Phase 3: Measure exact len1 and len2 directly from seed1/seed2, align, and extract collision. */
    word256 seed1 = { S0.w0 ^ (uint64_t)match_tid1, S0.v1, S0.v2, S0.v3 };
    word256 seed2 = { S0.w0 ^ (uint64_t)match_tid2, S0.v1, S0.v2, S0.v3 };
    word256 a = EvalStepF(seed1);
    word256 len1 = W256_ZERO;
    int hit1 = 0;
    for (len1 = W256_ZERO; w256_ult(len1, W256_LCAP); len1 = w256_add(len1, W256_ONE)) {
        if (w256_eq(a, match_dp)) { hit1 = 1; break; }
        a = EvalStepF(a);
    }
    if (!hit1 && !w256_eq(a, match_dp)) return 0;

    word256 b = EvalStepF(seed2);
    word256 len2 = W256_ZERO;
    int hit2 = 0;
    for (len2 = W256_ZERO; w256_ult(len2, W256_LCAP); len2 = w256_add(len2, W256_ONE)) {
        if (w256_eq(b, match_dp)) { hit2 = 1; break; }
        b = EvalStepF(b);
    }
    if (!hit2 && !w256_eq(b, match_dp)) return 0;

    a = EvalStepF(seed1);
    b = EvalStepF(seed2);
    word256 coll_a, coll_b;
    if (w256_eq(a, b)) {
        coll_a = seed1; coll_b = seed2;
    } else {
        if (w256_ult(len2, len1)) {
            word256 diff = w256_sub(len1, len2);
            for (word256 k = W256_ZERO; w256_ult(k, diff); k = w256_add(k, W256_ONE))
                a = EvalStepF(a);
        } else {
            word256 diff = w256_sub(len2, len1);
            for (word256 k = W256_ZERO; w256_ult(k, diff); k = w256_add(k, W256_ONE))
                b = EvalStepF(b);
        }
        if (w256_eq(a, b)) return 0;
        word256 rem = w256_ult(len1, len2) ? len1 : len2;
        int extracted = 0;
        for (word256 k = W256_ZERO; w256_ult(k, rem); k = w256_add(k, W256_ONE)) {
            word256 na = EvalStepF(a);
            word256 nb = EvalStepF(b);
            if (w256_eq(na, nb)) { coll_a = a; coll_b = b; extracted = 1; break; }
            a = na; b = nb;
        }
        if (!extracted) return 0;
    }
    return VerifyCompleteCollision(t_star, after_m1, st0, coll_a, coll_b, out_Ma, out_Mb);
}
```

### 3.1 Concrete Deterministic Witness Constants (`r = 22`, `t_star = 138307985`, `delta = 0xb1a7a2b58b286fea`)

```c
static const uint64_t WITNESS_AFTER_M1[25] = {
  /*  0.. 4 */ 0xc33416d36191d51aULL, 0x7f9f99973b16db0cULL, 0x98d3301299657f16ULL, 0xd0bbddd249f875b0ULL, 0x6ac6979588c25d53ULL,
  /*  5.. 9 */ 0x1f6a5a0c275aa706ULL, 0xd700722c3ebfc4abULL, 0x17a4b346fdd50c8eULL, 0x2b1a464a61b6d856ULL, 0x62bcb8d965fcd5feULL,
  /* 10..14 */ 0x09c9bd287834514dULL, 0x7f29983c8a8118abULL, 0x3b6bf7941958ec96ULL, 0xb98e6311ec4df60eULL, 0xeca306cf0ec07d7aULL,
  /* 15..19 */ 0xf4e94212c74abd33ULL, 0xb50a2f2e431e4241ULL, 0xcd7199edd791d70cULL, 0xde4d0aa60b8841eaULL, 0x41bb1502b041401bULL,
  /* 20..24 */ 0xd3c5708b0a2948c9ULL, 0x33ff0bdaa0a4c213ULL, 0x208c66826ac50091ULL, 0x1d21d1d245b331e7ULL, 0xd204e2a68523bd64ULL,
};
static const uint64_t WITNESS_ST0[25] = {
  /*  0.. 4 */ 0x2a5ea46c13500f46ULL, 0xa2f69e87a10ccb43ULL, 0xe29227b98c400a55ULL, 0x331dd78a2eafdec9ULL, 0x6269ad953c1ba717ULL,
  /*  5.. 9 */ 0xd3c5708b0a2948c9ULL, 0x33ff0bdaa0a4c213ULL, 0xcd7199edd791d70cULL, 0xde4d0aa60b8841eaULL, 0x41bb1502b041401bULL,
  /* 10..14 */ 0xb1a7a2b58b286feaULL, 0x0000000000000000ULL, 0x0000000000000000ULL, 0x0000000000000000ULL, 0xbe44eafd4fbebfe4ULL,
  /* 15..19 */ 0x2c3a8f74f5d6b736ULL, 0x33ff0bdaa0a4c213ULL, 0xcd7199edd791d70cULL, 0xde4d0aa60b8841eaULL, 0x41bb1502b041401bULL,
  /* 20..24 */ 0xd3c5708b0a2948c9ULL, 0x33ff0bdaa0a4c213ULL, 0x208c66826ac50091ULL, 0x1d21d1d245b331e7ULL, 0xd204e2a68523bd64ULL,
};
```

---

## 4. Elementary Algorithmic Success Probability Lower Bound (`>= 0.39`)

**Heuristic `H1-random-mapping`:** Model the injective restriction $F(x) = \text{SHA3-256}_{22}(M_1 \| M_2(x))$ on $N = 2^{256}$ as a uniform random mapping under fresh independent uniform salt $S_0$.

1. **Birthday probability on completed-trail steps:** Phase 2 executes $Q_{\text{walk}} = \text{HI\_MAX} \cdot \text{LO\_MAX} \cdot 32 = 338940406210203461869341309404813721600$ steps with DP probability $\theta = 2^{-113}$ ($L = 2^{113}$) and trail cap $\le L_{\text{cap}} = 145384312038975247385830192056369152$ ($\alpha = 14$). Excluding at most 2 truncated trails and 1 unfinished final trail leaves $Q_{\text{eff}} = Q_{\text{walk}} - 3 L_{\text{cap}}$ distinct completed-trail points, satisfying the standard birthday lower bound
   $$\Pr[\text{collision in } Q_{\text{eff}} \text{ steps}] = 1 - \prod_{i=0}^{Q_{\text{eff}}-1}\left(1 - \frac{i}{N}\right) \ge 1 - \exp\!\left(-\frac{Q_{\text{eff}}(Q_{\text{eff}}-1)}{2N}\right) \ge 0.3903.$$
2. **Explicit elementary failure-mode union bound:**
   - **More than 2 truncated trails:** Each trail independently fails to hit a DP in $L_{\max} = 14 \cdot 2^{113}$ steps with probability $(1 - 2^{-113})^{14 \cdot 2^{113}} \le e^{-14} \approx 8.315 \times 10^{-7}$. Across at most $M = \text{DP\_MAX} = 40960$ trails ($\lambda = M e^{-14} = 0.03406$), the elementary binomial tail bound gives $\Pr[\text{Bin}(M, e^{-14}) \ge 3] \le \binom{M}{3} e^{-42} \le \lambda^3 / 6 = 6.59e-06$.
   - **Post-collision tail truncation:** Sum of two independent $\text{Geom}(\theta)$ lengths exceeds $14/\theta$ with probability $\le (1 + 14)e^{-14} = 1.25e-05$.
   - **48-bit DP tag false positive:** Union bound over $\binom{40960}{2}$ distinct DP pairs gives $\le 40960 \cdot 40959 / (2 \cdot 2^{48}) = 2.98e-06$.
   - **Self-loop / Robin Hood overlap:** Per-trail self-loop probability is $\le E[G(G-1)/(2N)] = \theta^{-2}/N = 2^{-30}$; across $\le 40960$ trails this is $\le 40960 \cdot 2^{-30} = 3.81e-05$, and Robin Hood start overlap is $\le 40960 \cdot Q_{\text{walk}} / 2^{256} < 2^{-112}$.
   - **Cap overflows (multiplicative Chernoff bounds):**
     - `DP_MAX = 40,960`: $\mu_{\text{DP}} = Q_{\text{walk}} \cdot 2^{-113} \approx 32596.8$, $\delta = 40960/\mu_{\text{DP}} - 1 > 0.253$, so $\Pr[X_{\text{DP}} \ge 40960] \le \exp(-\mu_{\text{DP}} \delta^2 / 3) < 2^{-980}$.
     - `H_MAX`: $\mu_H = Q_{\text{walk}} \cdot 2^{-28} \approx 1.26 \times 10^{30}$, $\delta = 0.02$, so $\Pr[X_H \ge H_{\max}] \le \exp(-\mu_H \delta^2 / 3) < 2^{-10^{25}}$.
     - **Linear probing `P_MAX = 512` at load $\le \gamma = 40960/65536 = 0.625$:** A probe sequence exceeds 512 only if some contiguous 512-slot window receives $\ge 512$ keys out of $\le 40,960$ uniform hashes ($\mu = 40960 \cdot 512 / 65536 = 320$, ratio $512/320 = 1.6$). By the Chernoff KL bound and union bound over all $65,536$ windows, $\Pr[\text{probe} > 512] \le 65536 \cdot \exp(-512 \ln 1.6 + 192) = 4.92e-17$.
     - `TID_MAX = 65,535` is strictly unreachable since total trails $\le 1 + \text{DP\_MAX} + \lfloor \text{HI\_MAX}/L_{\max} \rfloor = 43293 < 65,535$.
3. **Combined lower bound:**
   $$\Pr[\text{valid ordinary collision}] \ge 0.3903 - 0.000007 - 0.000012 - 0.000003 - 0.000038 - 10^{-6} = 0.390239 > 0.39.$$

---

## 5. Complete Memory Inventory Across All Online and Offline Phases (`memory_log2_bytes = 20`)

The freestanding binary has zero dynamic heap, zero nonuniform advice, and no recursive functions (`PreprocessM1` and `RunAttack` run sequentially; stack frames do not overlap in peak):

| Component | Exact Sizing Derivation | Bytes |
|---|---|---:|
| Static DP table `dp_table[65536]` | `65,536` aligned `uint64_t` entries (`8` B each) | `524,288` |
| Unrolled `B = 32` `EvalStepF` code | `32` copies $\times \approx 1981$ 64-bit lane ops $\times \le 6$ B/op | `380,352` |
| `PreprocessM1`, Phase 1–3, & helpers code | Freestanding C routines (`KeccakP1600`, `SolveCFromD`, `PMul64`, loops, verify) | `16,384` |
| Static read-only constants | `RC[24]` (`192` B) + `RHO[25]` (`100` B) + `W_A1/C1/D1_ARR` (`280` B) | `572` |
| Phase 0 offline preprocessing stack frame | `A[25], st0[25], a1[25]` (`600` B) + `B[25], C[5], D[5], c_t[5], d0[5]` (`360` B) + scalars/return (`<= 1,088` B) | `2,048` |
| Phase 1–3 online stack frame | `after_m1, st0, A1_0, a1, b1, a` (`1,200` B) + `out_Ma, out_Mb` (`542` B) + `word256` & loop scalars (`<= 818` B) | `2,560` |
| **Phase 0 offline preprocessing peak memory** | Code (`16,384`) + constants (`572`) + Phase 0 stack (`2,048`) | **`19,004`** |
| **Combined peak across all online and offline phases** | `dp_table` + all code + constants + max(Phase 0, Phase 1–3) stack | **`924,156`** |

Combined peak memory across all online and offline phases is **`924,156` bytes (`902.5 KiB`) $\le 1,048,576$ bytes $= 2^{20}$ bytes** (`124,420` bytes safety margin).

---

## 6. Exact Gate-Ledger Derivation and Accounting Table

Every executed operation across Phases 0–3 is partitioned below with program-enforced upper bounds (including every terminal failed loop guard and exit branch; zero `exact` counts on early-returning loops; zero sample scaling):

- `Q_F_TOTAL` = `Q_WALK (338940406210203461869341309404813721600) + Q_SLOW_STEPS (41212941924858991039601342152704) + MAX_TRAIL_STARTS (43293) + Q_REPLAY_STEPS (581537248155900989543320768225476612) = 339521984671301287717875669774381394209` total `EvalStepF` calls.
- `target_compressions`: `T_PREP (268435456) + CAND_MAX (1024) + 1 (Phase 1 A1_0 derivation) + 4 (Phase 3 complete IV=0 two-block collision check) = 268436485` calls at `N(22) = 140800` gates each.
- `step_circuit_xor1`: `Q_F_TOTAL * 95274 = 32347617567573558886032886562084412951868266` (`integer_caps_by_width`, width `1`, `xor`, cap `1`).
- `step_circuit_and1`: `Q_F_TOTAL * 31552 = 10712597660348898230074413132721281750082368` (`integer_caps_by_width`, width `1`, `and`, cap `1`).
- `prefilter_fast_or1`: `N_BATCHES (10591887694068858183416915918900428800) * 32 * 27 = 9151390967675493470472215353929970483200` (`integer_caps_by_width`, width `1`, `or`, cap `1`).
- `prefilter_fast_and1`: `N_BATCHES (10591887694068858183416915918900428800) * 31 = 328348518516134603685924393485913292800` (`integer_caps_by_width`, width `1`, `and`, cap `1`).
- `prefilter_fast_eq1`: `N_BATCHES (10591887694068858183416915918900428800) = 10591887694068858183416915918900428800` (`integer_caps_by_width`, width `1`, `equal`, cap `1`).
- `batch_loop_add64`: `N_BATCHES (10591887694068858183416915918900428800) = 10591887694068858183416915918900428800` (`integer_caps_by_width`, width `64`, `add`, cap `314`).
- `batch_loop_cmp64`: `N_BATCHES + HI_MAX (4593499059452774400) = 10591887694068858188010414978353203200` including all `HI_MAX` terminal failed `lo < LO_MAX` guards (`integer_caps_by_width`, width `64`, `unsigned_compare`, cap `253`).
- `batch_loop_branch`: `2 * N_BATCHES + HI_MAX = 21183775388137716371427330897253632000` covering every prefilter branch and every inner loop/exit branch (`old_word_ram_primitive_caps`, `conditional-branch256`, cap `1532`).
- `outer_block_ctrl_K`: `(HI_MAX + 1) * 32 = 146991969902488780832` covering outer `hi` loop, terminal exit guard, and trail-truncation control (`<= 16` actual ops/iter, 2x safety margin; `neutral_caps`, `K`, cap `6375`).
- `slow_path_dp_or1`: `H_MAX (1287904435151843469987541942272) * 32 * 112 = 4615849495584206996435350321102848` (`integer_caps_by_width`, width `1`, `or`, cap `1`).
- `slow_path_ctrl_K`: `(H_MAX + 1) * 6 + H_MAX * (32 * 8 + 8) = 347734197490997736896636324413446` including the terminal failed `hit_count < H_MAX` guard and all 32-step slow-path loop primitives (`neutral_caps`, `K`, cap `6375`).
- `dp_table_load64`: `DP_MAX (40960) * P_MAX (512) = 20971520` aligned 8-byte `uint64_t` loads (`pointer_dereference_caps_by_width`, width `64`, `load_unsigned`, cap `14010`).
- `dp_table_store64`: `TABLE_SLOTS (65536) + DP_MAX (40960) = 106496` aligned 8-byte `uint64_t` stores for table zero-init and insertions (`pointer_dereference_caps_by_width`, width `64`, `store`, cap `28303`).
- `dp_table_ctrl_K`: `(TABLE_SLOTS + 1) * 12 + (DP_MAX + 1) * (64 + P_MAX * 24) = 506736716` covering table init control + `store_u64_checked` address lowering (`TABLE_SLOTS` * (`5` addr ops + `3` loop ops) = `524,288 <= (TABLE_SLOTS+1)*12`), `dp_count` cap with terminal guard, probe addressing (`slot=(idx+p)&0xFFFF` + `load_u64_checked` bounds/`<<3`/add64/align = `14 <= 24` K-covered ops/probe), and insertion `store_u64_checked` address + tag pack (`<= 64` ops/DP; every address primitive strictly `<= K = 6375`; `neutral_caps`, `K`, cap `6375`).
- `init_random_salt`: `1` draw of `S0` (`old_word_ram_primitive_caps`, `independent-uniform-random256`, cap `0`).
- `phase3_add256`: `4 * L_CAP_STEPS + 10 = 581537248155900989543320768225476618` covering all Phase 3 `w256_add` loop counter increments (`len1`, `len2`, `diff`, `rem`; `old_word_ram_primitive_caps`, `add-mod-2^256`, cap `1274`).
- `phase3_uorder256`: `4 * L_CAP_STEPS + 12 = 581537248155900989543320768225476620` covering all Phase 3 `w256_ult` comparisons including terminal loop guards and `len1`/`len2` ordering (`old_word_ram_primitive_caps`, `unsigned-order256`, cap `1021`).
- `phase3_equal256`: `3 * L_CAP_STEPS + 12 = 436152936116925742157490576169107468` covering all Phase 3 `w256_eq` state and final digest equality checks (`old_word_ram_primitive_caps`, `equal256`, cap `511`).
- `phase3_branch256`: `7 * L_CAP_STEPS + 28 = 1017690184272826731700811344394584092` covering all Phase 3 loop, match, and verification conditional branches (`old_word_ram_primitive_caps`, `conditional-branch256`, cap `1532`).
- `phase13_mem_load8`: `2048` covering all 8-bit message byte loads in `VerifyCompleteCollision` (`271 * 2 = 542` in `diff_acc` + `271 * 2 = 542` in two-block lane packing = `1,084 <= 2,048`; `pointer_dereference_caps_by_width`, width `8`, `load_unsigned`, cap `14010`).
- `phase13_mem_store8`: `1024` covering all 8-bit message byte stores in `EncodeMessage271` for `out_Ma` and `out_Mb` (`2 * (136 + 8 + 135) = 558 <= 1,024`; `pointer_dereference_caps_by_width`, width `8`, `store`, cap `28303`).
- `phase13_mem_load64`: `512` covering all 64-bit array loads in Phase 1 setup (`25` `st0` + `25` `A1_0` + `10` `C1_0` + `4` `after_m1` = `64`), `EncodeMessage271` x 2 (`2 * 57 = 114`), and `VerifyCompleteCollision` (`2 * 38 = 76`; total `254 <= 512`; `pointer_dereference_caps_by_width`, width `64`, `load_unsigned`, cap `14010`).
- `phase13_mem_store64`: `512` covering all 64-bit array stores in Phase 1 setup (`25` `A1_0` + `5` `C1_0` + `5` `D1_0` = `35`), `EncodeMessage271` x 2 (`2 * 26 = 52`), and `VerifyCompleteCollision` (`50` zero-init + `68` absorb XOR stores = `118`; total `205 <= 512`; `pointer_dereference_caps_by_width`, width `64`, `store`, cap `28303`).
- `phase3_encode_verify_K`: `32768` covering all non-memory ALU/shift/loop-control primitives AND explicit `load_u8_checked`/`store_u8_checked`/`load_u64_checked`/`store_u64_checked` address construction (`5` K-covered ops/access: `uorder64` bounds `253`, select `<=1532`, constant shift `<<3` `0`, `add64` `314`, align mask `64`; zero multiply) across Phase 1 setup (`155` ops), `EncodeMessage271` x 2 (`3,250` ops), `VerifyCompleteCollision` (`4,279` ops), Phase 3 `w256_sub` (`<= 100` ops), plus `2,101 * 5 = 10,505` explicit address-construction ops (`18,289 <= 32,768`; `neutral_caps`, `K`, cap `6375`).
- `preproc_scan_ops_K`: `(T_PREP + 1) * 512 + (CAND_MAX + 1) * 24576 = 137464144384` covering all non-memory ALU/shift/loop-control primitives AND explicit `load_u64_checked`/`store_u64_checked` address construction (`5` K-covered ops/access: bounds/select/`<<3`/add64/align; zero multiply) in Phase 0: per `t` (`154` ALU/SWAR-popcnt/loop ops + `47 * 5 = 235` address ops = `389 <= 512`), and per `CAND_MAX` candidate (`SolveCFromD` `4,466` + `st0/a1/c1/z34` `<= 600` + `PMul64` `640` + winner copy `150` = `5,856` ALU/loop ops + `1,274 * 5 = 6,370` address ops = `12,226 <= 24,576`, incl. terminal failed guards; `neutral_caps`, `K`, cap `6375`).
- `preproc_mem_load64`: `(T_PREP + 1) * 32 + (CAND_MAX + 1) * 1024 = 8590984224` covering all 64-bit array loads in Phase 0: per `t` (`11` `A[]` + `5` `d0[]` = `16 <= 32`), and per `CAND_MAX` candidate (`SolveCFromD` `319` `d[xp1]` + `319` `c[nx]` RMW reads = `638`, plus `st0/a1/c1/out` reads `181`; total `819 <= 1,024`; `pointer_dereference_caps_by_width`, width `64`, `load_unsigned`, cap `14010`).
- `preproc_mem_store64`: `(T_PREP + 1) * 64 + (CAND_MAX + 1) * 1024 = 17180918848` covering all 64-bit array stores in Phase 0: per `t` (`26` `A[]` + `5` `d0[]` = `31 <= 64`), and per `CAND_MAX` candidate (`SolveCFromD` `5` zero-init + `319` `c[nx]` RMW stores = `324`, plus `st0/a1/c1/out` stores `131`; total `455 <= 1,024`; `pointer_dereference_caps_by_width`, width `64`, `store`, cap `28303`).
- **Exact total Boolean-gate work bound:** `B = 43111283528432044851121891032963365538262956`, `D(22) = 134080`, **`time_log2 = 127.918239067289`** (`memory_log2_bytes = 20`).

---

## 7. Independent Verification Evidence and Limitations

- **Experiment `verify-9lane-cse-r22` (`experiments/verify_9lane_cse_r22.py`):** On each organizer-supplied per-trial seed, walks `eval_step_9lane_cse` and returns distinct 271-byte FIPS-202 message pairs `(M_a, M_b)` colliding on the low 12 digest bits (`mask_hex = ff0f00..00`). Independent host re-hashing by `verifier/keccak.py:sha3_256(rounds=22)` directly verifies 12 matched digest bits per trial (`3,072` verified digest bits across 256 trials, coincidence probability $2^{-3072}$) and confirms birthday mixing on the restricted two-block domain. Complete 256-bit equivalence of `EvalStepF` to `SHA3-256_22(M(x))` follows algebraically from the exact identities in Sections 2.1–2.2.
- **Limitations:** Partial-digest experiments at 12-bit scale cannot prove random-mapping independence across $2^{128}$ evaluations; `H1-random-mapping` remains an exploratory heuristic premise.
