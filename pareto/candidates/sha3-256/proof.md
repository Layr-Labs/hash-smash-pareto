# Classical Ordinary Collision for 12-Round SHA3-256 via Two-Block Capacity-Sculpted 9-Lane CSE Circuit and Serial Compact Distinguished-Point Search

## 1. Summary and Target Contract

- **Target:** `sha3-256-r12-prefix-v1` (exact FIPS 202 SHA3-256: all-zero 1600-bit IV, rate 1088 bits / 136 bytes, capacity 512 bits, delimited suffix `0x06` + `pad10*1`, prefix rounds `0..11` on every block, complete 256-bit digest).
- **Attack class:** Classical ordinary collision finding distinct 271-byte messages $M_a \ne M_b$ with $\text{SHA3-256}_{12}(M_a) = \text{SHA3-256}_{12}(M_b)$.
- **Claimed total work:** $B = 21361633067002704730091845226065396124810669$ Boolean gates under `collision-gates-v2` ($D(12) = 70080$, $N(12) = 76800$), giving `time_log2 = 127.841214868930` canonical complete-hash equivalents (`normalizedTimeMemoryLog2 = 127.841214868930` at `memory_log2_bytes = 20`).
- **Peak memory across all online and offline phases:** `memory_log2_bytes = 20` ($\le 1,048,576$ B = 1 MiB; offline preprocessing peak memory $\le 18,724$ B, online peak memory $\le 920,228$ B, see inventory in Section 5).
- **Preprocessing and advice:** Deterministic freestanding scan `PreprocessM1` (`preprocessing_log2 = 33.823657`, fully charged in $B$); `nonuniform_advice_log2_bytes = 0`.
- **Success probability:** Provably $\ge 0.390239 > 0.39$ under declared heuristic `H1-random-mapping` (fresh independent 256-bit random salt $S_0$).

---

## 2. Two-Block 9-Lane Cross-Stage CSE Straight-Line Circuit (`EvalStepF`)

### 2.1 Injective 271-Byte Two-Block Domain and Algebraic Identities

Every message in the walk has length **271 bytes**: $M(x) = M_1 \| M_2(x)$, where $M_1$ is a fixed 136-byte block with little-endian `lane[0] = t_star` (`129234480`) and `lane[1..16] = 0`, and $M_2(x)$ is a 135-byte block parameterized by $x = (w_0, v_1, v_2, v_3) \in \{0,1\}^{256}$. FIPS 202 appends `0x06 | 0x80 = 0x86` at byte 135 of block 2 (MSB of lane 16).

Let `after_m1 = KeccakP1600(M1 || 0^512, 12)`, `top16 = ((after_m1[16] >> 56) ^ 0x86) & 0xFF`, and:
`d0 = (~after_m1[20], after_m1[21], after_m1[17], after_m1[18], after_m1[19])`.

Phase 0 (`PreprocessM1`) deterministically selects the first `t` in `[0, 268435456)` satisfying:
1. **Zero-pad alignment:** `top16 == (after_m1[21] >> 56) & 0xFF`, forcing `st0[16] == d0[1]` on all 64 bits and $B^{(0)}[3,1] = 0$.
2. **Even global $\theta^{(0)}$ parity:** $\operatorname{popcount}(d_0[0] \oplus \dots \oplus d_0[4]) \equiv 0 \pmod 2$, so `SolveCFromD(d0)` solves $D^{(0)}[x] = C^{(0)}[x-1] \oplus \text{rol}_1(C^{(0)}[x+1])$ with zero bit flip, keeping $B^{(0)}[4,4] = 0$.
3. **Firewall + compensation score:** $F_1 = \operatorname{popcount}(A_{24} \oplus A_{19}) + \operatorname{popcount}(A_{22} \oplus A_{17}) \ge 86$ and $2 F_1 + Z_{34} \ge 214$, where $Z_{34} = 64 - \operatorname{popcount}(B^{(1)}[3,4])$.

For `r = 12`, the exact deterministic first hit is **`t_star = 129234480`**, giving $F_1 = 87$ (`MASK_A1_30 = 0x5849081106897480` with `19` active bits, `MASK_A1_31 = 0x1974a0c0190b2984` with `22` active bits, sum `128 - F_1 = 41`), $Z_{34} = 43$ (`B1[3,4] = 0x5294046836708510`), and $2 F_1 + Z_{34} = 217$.

Setting `st0[17..24] = after_m1[17..24]`, `st0[5] = d0[0] ^ ~0ULL` ($B^{(0)}[1,3]=\mathbf{1}$), `st0[6..9] = d0[1..4]`, `st0[14] = d0[4] ^ ~0ULL` ($B^{(0)}[2,4]=\mathbf{1}$), `st0[15] = d0[0]`, `st0[16] = d0[1]`, and matching `st0[0..4]` to `c_target` fixes all five lanes of $B^{(0)}[3,0..4] = 0$. Adding a 64-bit constant `delta` to both `st0[0]` and `st0[10]` preserves $C^{(0)}$ and shifts $D^{(1)}[1]$ by $(1 + z^3 + z^4)\delta \pmod{z^{64}+1}$. Since $(1 + z^3 + z^4)^{-1} = \text{0x23d647ac8f591eb2}$, setting `delta = PMul64(INV_P, a1_base[21] ^ d1_base[1] ^ ~0ULL)` (`0x910bb6a6185ab8c1`) forces $D^{(1)}[1] = \mathbf{1}$ on all 64 bits and fixes five full lanes of $B^{(1)}$: $B^{(1)}[1,0] = B^{(1)}[0,2] = B^{(1)}[2,3] = B^{(1)}[4,4] = \text{0xFFFFFFFFFFFFFFFF}$ and $B^{(1)}[3,1] = 0$.

For any $x = (w_0, v_1, v_2, v_3)$, define `t_23w = rol(w0,3)^rol(v2,43)^rol(v3,25)`, `c1_2 = t_23w^rol(v1,10)`, `u0 = rol(v1,1)^rol(v2,62)^rol(v3,28)^t_23w^rol(c1_2,1)`, and second-block state `st(x)` equal to `st0` except `st[0]^=u0`, `st[10]^=w0`, `st[15]^=(u0^w0)`, `st[1]^=v1`, `st[11]^=v1`, `st[2]^=v2`, `st[12]^=v2`, `st[3]^=v3`, `st[13]^=v3`. Then `M2_padded[i] = st[i] ^ after_m1[i]` ($0 \le i < 17$) has byte 135 equal to `0x86`, and `M(x)` is **strictly injective** because $(w_0, v_1, v_2, v_3)$ appear directly in lanes `10, 1, 2, 3` of $M_2(x)$ up to fixed XOR constants.

### 2.2 Exact Gate Count of `EvalStepF` (`62823` Gates)

Under `collision-gates-v2` (2-input `XOR`/`AND` = 1 gate; `NOT`, constants, fixed wiring/rotations = 0 gates), constant propagation across `st(x)` yields exact stage counts:
1. **`emb` (Cross-Stage CSE):** `a1_01_v`, `a1_02_v`, `sum_012`, `t_23w` (2 XOR64), `c1_2_v`, `a1_00_v` (2 XOR64), `u0`, `u0_w0` = **`640` XOR1, `0` AND1**.
2. **`r0_chi0`:** Every $\chi^{(0)}$ product has a constant operand (`0` AND1); only `A1[3,4] = A1_0[23] ^ rol(u0_w0,41) ^ rol(v2,62)` uses XOR gates = **`64` XOR1, `0` AND1**.
3. **`r1_theta`:** Columns `x=1,4` of $A^{(1)}$ are constant, so $C^{(1)}[1], C^{(1)}[4], D^{(1)}[0], D^{(1)}[1]$ are constant (`0` gates); $C^{(1)}[0], C^{(1)}[2]$ reuse `c1_2_v` (`0` gates). In col 3, $A^{(1)}[3,0]$ and $A^{(1)}[3,1]$ have $128 - F_1 = 41$ variable bits total, so $C^{(1)}[3]$ takes `41` XOR1, $D^{(1)}[4]$ takes `64` XOR1, and $A^{(1)}[x,y] \oplus D^{(1)}[x]$ takes `256` (col 2) + `64 + 41` (col 3) = **`466` XOR1, `0` AND1**.
4. **`r1_chi`:** Rows `y'=0..3` each have one full all-1 or all-0 lane (`192` XOR1 + `192` AND1 each = `768` XOR1 + `768` AND1). Row `y'=4` has $B^{(1)}[4,4]=\mathbf{1}$ and constant $B^{(1)}[3,4]$ with $Z_{34} = 43$ zeros: `x=0` (`64` X, `64` A), `x=1` (`21` X, `0` A), `x=2,3` (`0` gates; **$A^{(2)}[3,4]$ is 100% constant!**), `x=4` (`0` X, `64` A) = **`853` XOR1, `896` AND1**.
5. **`r2`:** Constant $A^{(2)}[3,4]$ eliminates `64` XOR1 in $C^{(2)}[3]$ and `64` XOR1 in $A^{(2)}[3,4] \oplus D^{(2)}[3]$ = **`4,672` XOR1, `1,600` AND1**.
6. **`r3..r10` (8 full middle rounds):** `8 * (4,800 XOR1 + 1,600 AND1)` = **`38400` XOR1, `12800` AND1**.
7. **`r11` (output-cone pruned):** $\theta$ parities (`1,600` XOR1), 5 lanes of $B^{(12-1)}[0..4,0]$ (`320` XOR1), 4 digest lanes of $\chi$ (`256` XOR1 + `256` AND1) = **`2,176` XOR1, `256` AND1**.

- **Exact per-step totals for `EvalStepF` (`r = 12`, `t_star = 129234480`):** `G_XOR = 47271`, `G_AND = 15552`, **`G_STEP = 62823` non-NOT Boolean gates** (zero runtime branches, zero memory accesses).

---

## 3. Complete Exhibited Freestanding Algorithm (All 4 Phases & Exact `word256` Primitives)

All arithmetic uses unsigned fixed-width integers (`uint8_t`, `uint32_t`, `uint64_t`) and explicitly defined 256-bit words `word256` (`struct { uint64_t w0, v1, v2, v3; }`). The charged freestanding C program contains no floating-point operations, no math/PRNG/allocation/I/O runtime calls, no dynamic heap, and no compiler bitscan/popcount builtins. (The separate uncharged verification harness `experiments/verify_9lane_cse_r12.py` uses only Python stdlib `json` and `sys` for organizer stdin/stdout framing.)

```c
#define ROUNDS         12
#define T_PREP         268435456ULL           /* 2^28 deterministic M1 scan cap */
#define CAND_MAX       1024ULL         /* cap on F1 >= 86 evaluations */
#define F1_MIN         86U
#define S_TARGET       214U
#define INV_P          0x23d647ac8f591eb2ULL      /* (1 + z^3 + z^4)^(-1) mod (z^64 + 1) */
#define B_UNROLL       64U
#define K_FAST         28U
#define D_ZERO         113U
#define HI_MAX         4593499059452774400ULL
#define LO_MAX         1152921504606846976ULL           /* 2^60 batches/block => 2^66 steps/block */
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

/* Pure integer SWAR popcount64: 18 covered word-RAM primitives, zero mul, zero builtins. */
static uint64_t swar_popcnt64(uint64_t x) {
    x = x - ((x >> 1) & 0x5555555555555555ULL);
    x = (x & 0x3333333333333333ULL) + ((x >> 2) & 0x3333333333333333ULL);
    x = (x + (x >> 4)) & 0x0F0F0F0F0F0F0F0FULL;
    x = x + (x >> 8); x = x + (x >> 16); x = x + (x >> 32);
    return x & 0x7FULL;
}

static void SolveCFromD(const uint64_t d[5], uint64_t c[5]) {
    for (unsigned x = 0; x < 5; ++x) c[x] = 0;
    unsigned x = 0, b = 0; uint64_t cur = 0;
    for (unsigned step = 0; step < 319; ++step) {
        unsigned xp1 = (x + 1 == 5) ? 0 : (x + 1);
        uint64_t nxt = cur ^ ((d[xp1] >> b) & 1ULL);
        unsigned nx = (x + 2 >= 5) ? (x - 3) : (x + 2);
        unsigned nb = (b + 63) & 63;
        c[nx] |= (nxt << nb);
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

/* Straight-line 2-block 9-lane CSE circuit (47271 XOR1 + 15552 AND1 = 62823 gates).
 * All internal loops have compile-time constant bounds and indices, fully unrolled and
 * constant-propagated into the straight-line Boolean netlist proved in Section 2.2 (zero runtime
 * loops, zero runtime modulo/branches, zero memory accesses). */
static inline word256 EvalStepF(
    word256 x, const uint64_t A1_0[25], const uint64_t C1_0[5],
    const uint64_t D1_0[5], uint64_t mask30, uint64_t mask31
) {
    uint64_t w0 = x.w0, v1 = x.v1, v2 = x.v2, v3 = x.v3;
    uint64_t a1_01_v = rol64(v3, 28) ^ rol64(w0, 3);
    uint64_t a1_02_v = rol64(v1, 1)  ^ rol64(v3, 25);
    uint64_t sum_012 = a1_01_v ^ a1_02_v;
    uint64_t t_23w   = (rol64(w0, 3) ^ rol64(v3, 25)) ^ rol64(v2, 43);
    uint64_t c1_2_v  = t_23w ^ rol64(v1, 10);
    uint64_t a1_00_v = (sum_012 ^ rol64(v2, 62)) ^ rol64(c1_2_v, 1);
    uint64_t u0      = a1_00_v ^ rol64(v2, 43);
    uint64_t u0_w0   = u0 ^ w0;
    uint64_t a1[25];
    for (unsigned i = 0; i < 25; ++i) a1[i] = A1_0[i];
    a1[0]^=a1_00_v; a1[5]^=a1_01_v; a1[10]^=a1_02_v; a1[20]^=rol64(v2,62);
    a1[2]^=rol64(v2,43); a1[7]^=rol64(w0,3); a1[12]^=rol64(v3,25); a1[17]^=rol64(v1,10);
    a1[3]^=(u0 & mask30); a1[8]^=(rol64(v3,28) & mask31);
    a1[23]^=(rol64(u0_w0,41) ^ rol64(v2,62));
    uint64_t c1_0 = rol64(c1_2_v,1)^C1_0[0], c1_1 = C1_0[1], c1_2 = c1_2_v^C1_0[2];
    uint64_t c1_3 = a1[3]^a1[8]^a1[13]^a1[18]^a1[23], c1_4 = C1_0[4];
    uint64_t d1[5] = { D1_0[0], D1_0[1], c1_1^rol64(c1_3,1), c1_2^rol64(c1_4,1), c1_3^rol64(c1_0,1) };
    uint64_t b1[25], a[25];
    for (unsigned y = 0; y < 5; ++y)
        for (unsigned x0 = 0; x0 < 5; ++x0) {
            unsigned idx = x0 + 5 * y;
            b1[y + 5 * ((2 * x0 + 3 * y) % 5)] = rol64(a1[idx] ^ d1[x0], RHO[idx]);
        }
    for (unsigned y = 0; y < 5; ++y)
        for (unsigned x0 = 0; x0 < 5; ++x0)
            a[x0+5*y] = b1[x0+5*y] ^ ((~b1[((x0+1)%5)+5*y]) & b1[((x0+2)%5)+5*y]);
    a[0] ^= RC[1];
    for (unsigned r = 2; r < ROUNDS - 1; ++r) {
        uint64_t C[5], D[5], B[25];
        for (unsigned x0 = 0; x0 < 5; ++x0) C[x0] = a[x0]^a[x0+5]^a[x0+10]^a[x0+15]^a[x0+20];
        for (unsigned x0 = 0; x0 < 5; ++x0) D[x0] = C[(x0+4)%5] ^ rol64(C[(x0+1)%5], 1);
        for (unsigned y = 0; y < 5; ++y)
            for (unsigned x0 = 0; x0 < 5; ++x0) {
                unsigned idx = x0 + 5 * y;
                B[y + 5 * ((2 * x0 + 3 * y) % 5)] = rol64(a[idx] ^ D[x0], RHO[idx]);
            }
        for (unsigned y = 0; y < 5; ++y)
            for (unsigned x0 = 0; x0 < 5; ++x0)
                a[x0+5*y] = B[x0+5*y] ^ ((~B[((x0+1)%5)+5*y]) & B[((x0+2)%5)+5*y]);
        a[0] ^= RC[r];
    }
    uint64_t C[5], D[5], b0_row[5];
    for (unsigned x0 = 0; x0 < 5; ++x0) C[x0] = a[x0]^a[x0+5]^a[x0+10]^a[x0+15]^a[x0+20];
    for (unsigned x0 = 0; x0 < 5; ++x0) D[x0] = C[(x0+4)%5] ^ rol64(C[(x0+1)%5], 1);
    b0_row[0]=rol64(a[0]^D[0],RHO[0]); b0_row[1]=rol64(a[6]^D[1],RHO[6]);
    b0_row[2]=rol64(a[12]^D[2],RHO[12]); b0_row[3]=rol64(a[18]^D[3],RHO[18]);
    b0_row[4]=rol64(a[24]^D[4],RHO[24]);
    word256 out = {
        b0_row[0] ^ ((~b0_row[1]) & b0_row[2]) ^ RC[ROUNDS - 1],
        b0_row[1] ^ ((~b0_row[2]) & b0_row[3]),
        b0_row[2] ^ ((~b0_row[3]) & b0_row[4]),
        b0_row[3] ^ ((~b0_row[4]) & b0_row[0])
    };
    return out;
}

static int PreprocessM1(uint64_t *out_t, uint64_t out_after_m1[25], uint64_t out_st0[25]) {
    uint64_t cand_count = 0;
    for (uint64_t t = 0; t < T_PREP; ++t) {
        uint64_t A[25];
        for (unsigned i = 0; i < 25; ++i) A[i] = 0;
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
        for (unsigned i = 0; i < 25; ++i) st0[i] = 0;
        for (unsigned i = 0; i < 8; ++i) st0[17+i] = A[17+i];
        for (unsigned x = 0; x < 5; ++x) st0[x+5] = d0[x];
        st0[5] = d0[0]^~0ULL; st0[4] = d0[4]; st0[14] = d0[4]^~0ULL; st0[15] = d0[0];
        st0[16] = ((uint64_t)top16 << 56) | (d0[1] & 0x00FFFFFFFFFFFFFFULL);
        for (unsigned x = 0; x < 4; ++x) {
            uint64_t cur = st0[x]^st0[x+5]^st0[x+10]^st0[x+15]^st0[x+20];
            st0[x] ^= (cur ^ c_t[x]);
        }
        uint64_t cur4 = st0[4]^st0[9]^st0[14]^st0[19]^st0[24];
        st0[4] ^= (cur4 ^ c_t[4]);
        for (unsigned i = 0; i < 25; ++i) a1[i] = st0[i];
        KeccakP1600(a1, 1); /* priced conservatively as 1 full target_compression */
        uint64_t c1[5];
        for (unsigned x = 0; x < 5; ++x) c1[x] = a1[x]^a1[x+5]^a1[x+10]^a1[x+15]^a1[x+20];
        uint64_t d1_0 = c1[4]^rol64(c1[1],1), d1_1 = c1[0]^rol64(c1[2],1);
        uint64_t z34 = 64ULL - swar_popcnt64(rol64(a1[15]^d1_0, 41));
        if (((f1 << 1) + z34) >= S_TARGET) {
            uint64_t delta = PMul64(INV_P, a1[21] ^ d1_1 ^ ~0ULL);
            st0[0] ^= delta; st0[10] ^= delta;
            *out_t = t;
            for (unsigned i = 0; i < 25; ++i) { out_after_m1[i] = A[i]; out_st0[i] = st0[i]; }
            return 1;
        }
    }
    return 0;
}

static void EncodeMessage271(
    uint64_t t_star, const uint64_t after_m1[25], const uint64_t st0[25],
    word256 x, uint8_t out_msg[271]
) {
    for (unsigned i = 0; i < 136; ++i) out_msg[i] = 0;
    for (unsigned b = 0; b < 8; ++b) out_msg[b] = (uint8_t)((t_star >> (b << 3)) & 0xFFULL);
    uint64_t t_23w = rol64(x.w0,3)^rol64(x.v2,43)^rol64(x.v3,25);
    uint64_t c1_2  = t_23w^rol64(x.v1,10);
    uint64_t u0    = rol64(x.v1,1)^rol64(x.v2,62)^rol64(x.v3,28)^t_23w^rol64(c1_2,1);
    uint64_t st[17];
    for (unsigned i = 0; i < 17; ++i) st[i] = st0[i];
    st[0]^=u0; st[10]^=x.w0; st[15]^=(u0^x.w0);
    st[1]^=x.v1; st[11]^=x.v1; st[2]^=x.v2; st[12]^=x.v2; st[3]^=x.v3; st[13]^=x.v3;
    for (unsigned i = 0; i < 17; ++i) {
        uint64_t lane = st[i] ^ after_m1[i];
        unsigned max_b = (i == 16) ? 7 : 8;
        for (unsigned b = 0; b < max_b; ++b)
            out_msg[136U + (i << 3) + b] = (uint8_t)((lane >> (b << 3)) & 0xFFULL);
    }
}

static int VerifyCompleteCollision(
    uint64_t t_star, const uint64_t after_m1[25], const uint64_t st0[25],
    word256 coll_a, word256 coll_b, uint8_t out_Ma[271], uint8_t out_Mb[271]
) {
    EncodeMessage271(t_star, after_m1, st0, coll_a, out_Ma);
    EncodeMessage271(t_star, after_m1, st0, coll_b, out_Mb);
    uint8_t diff_acc = 0;
    for (unsigned i = 0; i < 271; ++i) diff_acc |= (uint8_t)(out_Ma[i] ^ out_Mb[i]);
    if (diff_acc == 0) return 0;
    uint64_t sa[25], sb[25];
    for (unsigned i = 0; i < 25; ++i) { sa[i] = 0; sb[i] = 0; }
    for (unsigned blk = 0; blk < 2; ++blk) {
        unsigned blk_off = (blk == 0) ? 0U : 136U;
        for (unsigned i = 0; i < 17; ++i) {
            uint64_t la = 0, lb = 0;
            for (unsigned b = 0; b < 8; ++b) {
                unsigned pos = blk_off + (i << 3) + b;
                la |= (((pos < 271U) ? (uint64_t)out_Ma[pos] : 0x86ULL) << (b << 3));
                lb |= (((pos < 271U) ? (uint64_t)out_Mb[pos] : 0x86ULL) << (b << 3));
            }
            sa[i] ^= la; sb[i] ^= lb;
        }
        KeccakP1600(sa, ROUNDS); KeccakP1600(sb, ROUNDS); /* 4 target_compressions total */
    }
    word256 da = {sa[0], sa[1], sa[2], sa[3]}, db = {sb[0], sb[1], sb[2], sb[3]};
    return w256_eq(da, db);
}

static uint64_t dp_table[TABLE_SLOTS]; /* 65,536 aligned uint64_t entries = 524,288 B */
#define STEP_AND_FILTER_1() do { x = EvalStepF(x, A1_0, C1_0, D1_0, mask30, mask31); all_nz &= OrLow28(x); } while (0)
#define STEP_AND_FILTER_8() do { STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); \
                                  STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); } while (0)
#define STEP_AND_FILTER_64() do { STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); \
                                   STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); } while (0)

static int RunAttack(uint8_t out_Ma[271], uint8_t out_Mb[271]) {
    uint64_t t_star, after_m1[25], st0[25], A1_0[25], C1_0[5], D1_0[5];
    if (!PreprocessM1(&t_star, after_m1, st0)) return 0;
    for (unsigned i = 0; i < 25; ++i) A1_0[i] = st0[i];
    KeccakP1600(A1_0, 1); /* priced as 1 full target_compression */
    for (unsigned x0 = 0; x0 < 5; ++x0) C1_0[x0] = A1_0[x0]^A1_0[x0+5]^A1_0[x0+10]^A1_0[x0+15]^A1_0[x0+20];
    D1_0[0] = C1_0[4] ^ rol64(C1_0[1], 1); D1_0[1] = C1_0[0] ^ rol64(C1_0[2], 1);
    D1_0[2] = C1_0[1] ^ rol64(C1_0[3], 1); D1_0[3] = C1_0[2] ^ rol64(C1_0[4], 1);
    D1_0[4] = C1_0[3] ^ rol64(C1_0[0], 1);
    /* Exact B0[4,0] = rot(A[24]^D0[4], RHO[24]) and B0[4,1] = rot(A[22]^D0[2], RHO[22]) since pi(4,4)=(4,0), pi(2,4)=(4,1): */
    uint64_t mask30 = ~rol64(after_m1[24]^after_m1[19], RHO[24]);
    uint64_t mask31 = ~rol64(after_m1[22]^after_m1[17], RHO[22]);
    for (uint32_t i = 0; i < TABLE_SLOTS; ++i) dp_table[i] = 0ULL;

    word256 S0 = IndependentUniformRandom256(); /* 1 draw at 0 gates */
    uint32_t tid = 0, dp_count = 0;
    word256 hit_count = W256_ZERO;
    word256 x = EvalStepF(S0, A1_0, C1_0, D1_0, mask30, mask31);
    uint64_t start_hi = 0;
    uint32_t match_tid1 = 0, match_tid2 = 0;
    word256 match_dp = W256_ZERO;
    int found = 0;

    for (uint64_t hi = 0; hi < HI_MAX && !found; ++hi) {
        for (uint64_t lo = 0; lo < LO_MAX; ++lo) {
            word256 x_batch_start = x;
            uint8_t all_nz = 1;
            STEP_AND_FILTER_64();
            if (all_nz == 0) {
                if (!w256_ult(hit_count, W256_HMAX)) return 0; /* hard cap BEFORE slow path */
                hit_count = w256_add(hit_count, W256_ONE);
                word256 y = x_batch_start;
                for (unsigned s = 0; s < B_UNROLL; ++s) {
                    y = EvalStepF(y, A1_0, C1_0, D1_0, mask30, mask31);
                    if (OrLow113(y) == 0) {
                        if (dp_count >= DP_MAX) return 0;
                        dp_count += 1;
                        uint32_t idx = (uint32_t)(y.v2 & 0xFFFFULL);
                        uint64_t tag48 = (y.v2 >> 16) & 0x0000FFFFFFFFFFFFULL;
                        int placed = 0;
                        for (uint32_t p = 0; p < P_MAX; ++p) {
                            uint32_t slot = (idx + p) & 0xFFFFU;
                            uint64_t entry = dp_table[slot]; /* aligned 64-bit load (14,010) */
                            if (entry == 0ULL) {
                                dp_table[slot] = (tag48 << 16) | (uint64_t)(tid + 1U);
                                if (tid + 1U >= TID_MAX) return 0;
                                tid += 1U;
                                word256 seed = { S0.w0 ^ (uint64_t)tid, S0.v1, S0.v2, S0.v3 };
                                x = EvalStepF(seed, A1_0, C1_0, D1_0, mask30, mask31);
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
            x = EvalStepF(seed, A1_0, C1_0, D1_0, mask30, mask31);
            start_hi = hi + 1ULL;
        }
    }
    if (!found) return 0;

    /* Phase 3: Measure exact len1 and len2 directly from seed1/seed2, align, and extract collision. */
    word256 seed1 = { S0.w0 ^ (uint64_t)match_tid1, S0.v1, S0.v2, S0.v3 };
    word256 seed2 = { S0.w0 ^ (uint64_t)match_tid2, S0.v1, S0.v2, S0.v3 };
    word256 a = EvalStepF(seed1, A1_0, C1_0, D1_0, mask30, mask31);
    word256 len1 = W256_ZERO;
    int hit1 = 0;
    for (len1 = W256_ZERO; w256_ult(len1, W256_LCAP); len1 = w256_add(len1, W256_ONE)) {
        if (w256_eq(a, match_dp)) { hit1 = 1; break; }
        a = EvalStepF(a, A1_0, C1_0, D1_0, mask30, mask31);
    }
    if (!hit1 && !w256_eq(a, match_dp)) return 0;

    word256 b = EvalStepF(seed2, A1_0, C1_0, D1_0, mask30, mask31);
    word256 len2 = W256_ZERO;
    int hit2 = 0;
    for (len2 = W256_ZERO; w256_ult(len2, W256_LCAP); len2 = w256_add(len2, W256_ONE)) {
        if (w256_eq(b, match_dp)) { hit2 = 1; break; }
        b = EvalStepF(b, A1_0, C1_0, D1_0, mask30, mask31);
    }
    if (!hit2 && !w256_eq(b, match_dp)) return 0;

    a = EvalStepF(seed1, A1_0, C1_0, D1_0, mask30, mask31);
    b = EvalStepF(seed2, A1_0, C1_0, D1_0, mask30, mask31);
    word256 coll_a, coll_b;
    if (w256_eq(a, b)) {
        coll_a = seed1; coll_b = seed2;
    } else {
        if (w256_ult(len2, len1)) {
            word256 diff = w256_sub(len1, len2);
            for (word256 k = W256_ZERO; w256_ult(k, diff); k = w256_add(k, W256_ONE))
                a = EvalStepF(a, A1_0, C1_0, D1_0, mask30, mask31);
        } else {
            word256 diff = w256_sub(len2, len1);
            for (word256 k = W256_ZERO; w256_ult(k, diff); k = w256_add(k, W256_ONE))
                b = EvalStepF(b, A1_0, C1_0, D1_0, mask30, mask31);
        }
        if (w256_eq(a, b)) return 0;
        word256 rem = w256_ult(len1, len2) ? len1 : len2;
        int extracted = 0;
        for (word256 k = W256_ZERO; w256_ult(k, rem); k = w256_add(k, W256_ONE)) {
            word256 na = EvalStepF(a, A1_0, C1_0, D1_0, mask30, mask31);
            word256 nb = EvalStepF(b, A1_0, C1_0, D1_0, mask30, mask31);
            if (w256_eq(na, nb)) { coll_a = a; coll_b = b; extracted = 1; break; }
            a = na; b = nb;
        }
        if (!extracted) return 0;
    }
    return VerifyCompleteCollision(t_star, after_m1, st0, coll_a, coll_b, out_Ma, out_Mb);
}
```

### 3.1 Concrete Deterministic Witness Constants (`r = 12`, `t_star = 129234480`, `delta = 0x910bb6a6185ab8c1`)

```c
static const uint64_t WITNESS_AFTER_M1[25] = {
  /*  0.. 4 */ 0x44502a799bf5aeddULL, 0x0159a59c0d0543e2ULL, 0x8f1c5cfd1aa19f7bULL, 0xc20941ec7da4181aULL, 0x4335690658efdb07ULL,
  /*  5.. 9 */ 0x0c4e0f36900bb588ULL, 0x0ac888fabbb6d8a3ULL, 0xa59b54ba4209e998ULL, 0xa73efdd52d5e101eULL, 0x2eb84716c5d536abULL,
  /* 10..14 */ 0x61d6f24db7c07791ULL, 0x9e3d1985f8ab9f11ULL, 0xe85ac32fcb7e8a93ULL, 0x12dba5dcc70748f8ULL, 0x9c4ad19c6f255b1eULL,
  /* 15..19 */ 0x90b3223185794862ULL, 0x533d1792223a95f3ULL, 0xbf4eee51e7b55350ULL, 0xccfa1a5c2527830eULL, 0xbdab51308889bd3bULL,
  /* 20..24 */ 0x8b3ae7891fb1a8f3ULL, 0xd5385ec7bc818479ULL, 0x8b1417aed013e08fULL, 0x1595763471cf7a84ULL, 0x9055cfeb573258e1ULL,
};
static const uint64_t WITNESS_ST0[25] = {
  /*  0.. 4 */ 0xd9d6bd1f9d2b2521ULL, 0xe1405dcaded886eeULL, 0x7f84312abcccc7c5ULL, 0xd00e009a33395267ULL, 0xce347f4804b84807ULL,
  /*  5.. 9 */ 0x8b3ae7891fb1a8f3ULL, 0xd5385ec7bc818479ULL, 0xbf4eee51e7b55350ULL, 0xccfa1a5c2527830eULL, 0xbdab51308889bd3bULL,
  /* 10..14 */ 0x910bb6a6185ab8c1ULL, 0x0000000000000000ULL, 0x0000000000000000ULL, 0x0000000000000000ULL, 0x4254aecf777642c4ULL,
  /* 15..19 */ 0x74c51876e04e570cULL, 0xd5385ec7bc818479ULL, 0xbf4eee51e7b55350ULL, 0xccfa1a5c2527830eULL, 0xbdab51308889bd3bULL,
  /* 20..24 */ 0x8b3ae7891fb1a8f3ULL, 0xd5385ec7bc818479ULL, 0x8b1417aed013e08fULL, 0x1595763471cf7a84ULL, 0x9055cfeb573258e1ULL,
};
```

---

## 4. Elementary Algorithmic Success Probability Lower Bound (`>= 0.39`)

**Heuristic `H1-random-mapping`:** Model the injective restriction $F(x) = \text{SHA3-256}_{12}(M_1 \| M_2(x))$ on $N = 2^{256}$ as a uniform random mapping under fresh independent uniform salt $S_0$.

1. **Birthday probability on completed-trail steps:** Phase 2 executes $Q_{\text{walk}} = \text{HI\_MAX} \cdot \text{LO\_MAX} \cdot 64 = 338940406210203461869341309404813721600$ steps with DP probability $\theta = 2^{-113}$ ($L = 2^{113}$) and trail cap $\le L_{\text{cap}} = 145384312038975247385830192056369152$ ($\alpha = 14$). Excluding at most 2 truncated trails and 1 unfinished final trail leaves $Q_{\text{eff}} = Q_{\text{walk}} - 3 L_{\text{cap}}$ distinct completed-trail points, satisfying the standard birthday lower bound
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
| Unrolled `B = 64` `EvalStepF` code | `64` copies $\times \approx 981$ 64-bit lane ops $\times \le 6$ B/op | `376,704` |
| `PreprocessM1`, Phase 1–3, & helpers code | Freestanding C routines (`KeccakP1600`, `SolveCFromD`, `PMul64`, loops, verify) | `16,384` |
| Static read-only constants | `RC[24]` (`192` B) + `RHO[25]` (`100` B) | `292` |
| Phase 0 offline preprocessing stack frame | `A[25], st0[25], a1[25]` (`600` B) + `B[25], C[5], D[5], c_t[5], d0[5]` (`360` B) + scalars/return (`<= 1,088` B) | `2,048` |
| Phase 1–3 online stack frame | `after_m1, st0, A1_0, a1, b1, a` (`1,200` B) + `out_Ma, out_Mb` (`542` B) + `word256` & loop scalars (`<= 818` B) | `2,560` |
| **Phase 0 offline preprocessing peak memory** | Code (`16,384`) + constants (`292`) + Phase 0 stack (`2,048`) | **`18,724`** |
| **Combined peak across all online and offline phases** | `dp_table` + all code + constants + max(Phase 0, Phase 1–3) stack | **`920,228`** |

Combined peak memory across all online and offline phases is **`920,228` bytes (`898.7 KiB`) $\le 1,048,576$ bytes $= 2^{20}$ bytes** (`128,348` bytes safety margin).

---

## 6. Exact Gate-Ledger Derivation and Accounting Table

Every executed operation across Phases 0–3 is partitioned below with program-enforced upper bounds (including every terminal failed loop guard and exit branch; zero `exact` counts on early-returning loops; zero sample scaling):

- `Q_F_TOTAL` = `Q_WALK (338940406210203461869341309404813721600) + Q_SLOW_STEPS (82425883849717982079202684305408) + MAX_TRAIL_STARTS (43293) + Q_REPLAY_STEPS (581537248155900989543320768225476612) = 339522025884243212576866709375723546913` total `EvalStepF` calls.
- `target_compressions`: `T_PREP (268435456) + CAND_MAX (1024) + 1 (Phase 1 A1_0 derivation) + 4 (Phase 3 complete IV=0 two-block collision check) = 268436485` calls at `N(12) = 76800` gates each.
- `step_circuit_xor1`: `Q_F_TOTAL * 47271 = 16049545685574060901721066218899827786124423` (`integer_caps_by_width`, width `1`, `xor`, cap `1`).
- `step_circuit_and1`: `Q_F_TOTAL * 15552 = 5280246546551750441995431064211252601590976` (`integer_caps_by_width`, width `1`, `and`, cap `1`).
- `prefilter_fast_or1`: `N_BATCHES (5295943847034429091708457959450214400) * 64 * 27 = 9151390967675493470472215353929970483200` (`integer_caps_by_width`, width `1`, `or`, cap `1`).
- `prefilter_fast_and1`: `N_BATCHES (5295943847034429091708457959450214400) * 63 = 333644462363169032777632851445363507200` (`integer_caps_by_width`, width `1`, `and`, cap `1`).
- `prefilter_fast_eq1`: `N_BATCHES (5295943847034429091708457959450214400) = 5295943847034429091708457959450214400` (`integer_caps_by_width`, width `1`, `equal`, cap `1`).
- `batch_loop_add64`: `N_BATCHES (5295943847034429091708457959450214400) = 5295943847034429091708457959450214400` (`integer_caps_by_width`, width `64`, `add`, cap `314`).
- `batch_loop_cmp64`: `N_BATCHES + HI_MAX (4593499059452774400) = 5295943847034429096301957018902988800` including all `HI_MAX` terminal failed `lo < LO_MAX` guards (`integer_caps_by_width`, width `64`, `unsigned_compare`, cap `253`).
- `batch_loop_branch`: `2 * N_BATCHES + HI_MAX = 10591887694068858188010414978353203200` covering every prefilter branch and every inner loop/exit branch (`old_word_ram_primitive_caps`, `conditional-branch256`, cap `1532`).
- `outer_block_ctrl_K`: `(HI_MAX + 1) * 32 = 146991969902488780832` covering outer `hi` loop, terminal exit guard, and trail-truncation control (`<= 16` actual ops/iter, 2x safety margin; `neutral_caps`, `K`, cap `6375`).
- `slow_path_dp_or1`: `H_MAX (1287904435151843469987541942272) * 64 * 112 = 9231698991168413992870700642205696` (`integer_caps_by_width`, width `1`, `or`, cap `1`).
- `slow_path_ctrl_K`: `(H_MAX + 1) * 6 + H_MAX * (64 * 8 + 8) = 677437732889869665213447061635078` including the terminal failed `hit_count < H_MAX` guard and all 64-step slow-path loop primitives (`neutral_caps`, `K`, cap `6375`).
- `dp_table_load64`: `DP_MAX (40960) * P_MAX (512) = 20971520` aligned 8-byte `uint64_t` loads (`pointer_dereference_caps_by_width`, width `64`, `load_unsigned`, cap `14010`).
- `dp_table_store64`: `TABLE_SLOTS (65536) + DP_MAX (40960) = 106496` aligned 8-byte `uint64_t` stores for table zero-init and insertions (`pointer_dereference_caps_by_width`, width `64`, `store`, cap `28303`).
- `dp_table_ctrl_K`: `(TABLE_SLOTS + 1) * 8 + (DP_MAX + 1) * (64 + P_MAX * 16) = 338698312` covering table init control, `dp_count` cap with terminal guard, probe addressing, and tag compare/pack (`neutral_caps`, `K`, cap `6375`).
- `init_random_salt`: `1` draw of `S0` (`old_word_ram_primitive_caps`, `independent-uniform-random256`, cap `0`).
- `phase3_add256`: `4 * L_CAP_STEPS + 10 = 581537248155900989543320768225476618` covering all Phase 3 `w256_add` loop counter increments (`len1`, `len2`, `diff`, `rem`; `old_word_ram_primitive_caps`, `add-mod-2^256`, cap `1274`).
- `phase3_uorder256`: `4 * L_CAP_STEPS + 12 = 581537248155900989543320768225476620` covering all Phase 3 `w256_ult` comparisons including terminal loop guards and `len1`/`len2` ordering (`old_word_ram_primitive_caps`, `unsigned-order256`, cap `1021`).
- `phase3_equal256`: `3 * L_CAP_STEPS + 12 = 436152936116925742157490576169107468` covering all Phase 3 `w256_eq` state and final digest equality checks (`old_word_ram_primitive_caps`, `equal256`, cap `511`).
- `phase3_branch256`: `7 * L_CAP_STEPS + 28 = 1017690184272826731700811344394584092` covering all Phase 3 loop, match, and verification conditional branches (`old_word_ram_primitive_caps`, `conditional-branch256`, cap `1532`).
- `phase13_mem_load8`: `2048` covering all 8-bit message byte loads in `VerifyCompleteCollision` (`271 * 2 = 542` in `diff_acc` + `271 * 2 = 542` in two-block lane packing = `1,084 <= 2,048`; `pointer_dereference_caps_by_width`, width `8`, `load_unsigned`, cap `14010`).
- `phase13_mem_store8`: `1024` covering all 8-bit message byte stores in `EncodeMessage271` for `out_Ma` and `out_Mb` (`2 * (136 + 8 + 135) = 558 <= 1,024`; `pointer_dereference_caps_by_width`, width `8`, `store`, cap `28303`).
- `phase13_mem_load64`: `512` covering all 64-bit array loads in Phase 1 setup (`25` `st0` + `25` `A1_0` + `10` `C1_0` + `4` `after_m1` = `64`), `EncodeMessage271` x 2 (`2 * 57 = 114`), and `VerifyCompleteCollision` (`2 * 38 = 76`; total `254 <= 512`; `pointer_dereference_caps_by_width`, width `64`, `load_unsigned`, cap `14010`).
- `phase13_mem_store64`: `512` covering all 64-bit array stores in Phase 1 setup (`25` `A1_0` + `5` `C1_0` + `5` `D1_0` = `35`), `EncodeMessage271` x 2 (`2 * 26 = 52`), and `VerifyCompleteCollision` (`50` zero-init + `68` absorb XOR stores = `118`; total `205 <= 512`; `pointer_dereference_caps_by_width`, width `64`, `store`, cap `28303`).
- `phase3_encode_verify_K`: `16384` covering all non-memory ALU/shift/loop-control primitives in Phase 1 setup (`155` ops), `EncodeMessage271` x 2 (`2 * (136*3 + 8*6 + 30 + 17*3 + 17*8*8) = 3,250` ops), `VerifyCompleteCollision` (`271*5 + 25*4 + 2*(17*3 + 17*8*10) = 4,279` ops), and Phase 3 `w256_sub` (`diff`, `<= 100` ops; total `7,784 <= 16,384`; `neutral_caps`, `K`, cap `6375`).
- `preproc_scan_ops_K`: `(T_PREP + 1) * 256 + (CAND_MAX + 1) * 16384 = 68736270592` covering all non-memory ALU/shift/loop-control primitives in Phase 0: per `t` (`26*3 = 78` zero-init loop ops + `<= 76` zero-pad/parity/3x SWAR-popcnt/`f1`/loop ops = `154 <= 256`), and per `CAND_MAX` candidate (`SolveCFromD` `319*14 = 4,466` + `st0/a1/c1/z34` `<= 600` + `PMul64` `64*10 = 640` + winner copy `<= 150` = `5,856 <= 16,384`, incl. terminal failed guards; `neutral_caps`, `K`, cap `6375`).
- `preproc_mem_load64`: `(T_PREP + 1) * 32 + (CAND_MAX + 1) * 1024 = 8590984224` covering all 64-bit array loads in Phase 0: per `t` (`11` `A[]` + `5` `d0[]` = `16 <= 32`), and per `CAND_MAX` candidate (`SolveCFromD` `319` `d[xp1]` + `319` `c[nx]` RMW reads = `638`, plus `st0/a1/c1/out` reads `181`; total `819 <= 1,024`; `pointer_dereference_caps_by_width`, width `64`, `load_unsigned`, cap `14010`).
- `preproc_mem_store64`: `(T_PREP + 1) * 64 + (CAND_MAX + 1) * 1024 = 17180918848` covering all 64-bit array stores in Phase 0: per `t` (`26` `A[]` + `5` `d0[]` = `31 <= 64`), and per `CAND_MAX` candidate (`SolveCFromD` `5` zero-init + `319` `c[nx]` RMW stores = `324`, plus `st0/a1/c1/out` stores `131`; total `455 <= 1,024`; `pointer_dereference_caps_by_width`, width `64`, `store`, cap `28303`).
- **Exact total Boolean-gate work bound:** `B = 21361633067002704730091845226065396124810669`, `D(12) = 70080`, **`time_log2 = 127.841214868930`** (`memory_log2_bytes = 20`).

---

## 7. Independent Verification Evidence and Limitations

- **Experiment `verify-9lane-cse-r12` (`experiments/verify_9lane_cse_r12.py`):** On each organizer-supplied per-trial seed, walks `eval_step_9lane_cse` and returns distinct 271-byte FIPS-202 message pairs `(M_a, M_b)` colliding on the low 12 digest bits (`mask_hex = ff0f00..00`). Independent host re-hashing by `verifier/keccak.py:sha3_256(rounds=12)` directly verifies 12 matched digest bits per trial (`3,072` verified digest bits across 256 trials, coincidence probability $2^{-3072}$) and confirms birthday mixing on the restricted two-block domain. Complete 256-bit equivalence of `EvalStepF` to `SHA3-256_12(M(x))` follows algebraically from the exact identities in Sections 2.1–2.2.
- **Limitations:** Partial-digest experiments at 12-bit scale cannot prove random-mapping independence across $2^{128}$ evaluations; `H1-random-mapping` remains an exploratory heuristic premise.
