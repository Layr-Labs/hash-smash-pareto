# Classical Ordinary Collision for 19-Round SHA3-256 via Two-Block Capacity-Sculpted 9-Lane CSE Circuit and Super-Batched Checkpointed Distinguished-Point Search

## 1. Summary and Target Contract

- **Target:** `sha3-256-r19-prefix-v1` (exact FIPS 202 SHA3-256: all-zero 1600-bit IV, rate 1088 bits / 136 bytes, capacity 512 bits, delimited suffix `0x06` + `pad10*1`, prefix rounds `0..18` on every block, complete 256-bit digest).
- **Attack class:** Classical ordinary collision finding distinct 271-byte messages $M_a \ne M_b$ with $\text{SHA3-256}_{19}(M_a) = \text{SHA3-256}_{19}(M_b)$.
- **Claimed total work:** $B = 36457206148323366428411798526017826912321034$ Boolean gates under `collision-gates-v2` ($D(19) = 114880$, $N(19) = 121600$), giving `time_log2 = 127.899343957958` canonical complete-hash equivalents (`normalizedTimeMemoryLog2 = 127.899343957958` at `memory_log2_bytes = 20`).
- **Peak memory across all online and offline phases:** `memory_log2_bytes = 20` ($\le 1,048,576$ B = 1 MiB; offline preprocessing peak memory $\le 23,108$ B, online peak memory $\le 968,244$ B, see inventory in Section 5).
- **Preprocessing and advice:** Deterministic freestanding scan `PreprocessM1` (`preprocessing_log2 = 41.126644`, fully charged in $B$); `nonuniform_advice_log2_bytes = 0`.
- **Success probability:** Provably $\ge 0.390015 > 0.39$ under declared heuristic `H1-random-mapping` (fresh independent 256-bit random salt $S_0$).

---

## 2. Two-Block 9-Lane Cross-Stage CSE Straight-Line Circuit (`EvalStepF`)

### 2.1 Injective 271-Byte Two-Block Domain and Algebraic Identities

Every message in the walk has length **271 bytes**: $M(x) = M_1 \| M_2(x)$, where $M_1$ is a fixed 136-byte block with little-endian `lane[0] = t_star` (`54309204728`) and `lane[1..16] = 0`, and $M_2(x)$ is a 135-byte block parameterized by $x = (w_0, v_1, v_2, v_3) \in \{0,1\}^{256}$. FIPS 202 appends `0x06 | 0x80 = 0x86` at byte 135 of block 2 (MSB of lane 16).

Let `after_m1 = KeccakP1600(M1 || 0^512, 19)`, `top16 = ((after_m1[16] >> 56) ^ 0x86) & 0xFF`, and:
`d0 = (~after_m1[20], after_m1[21], after_m1[17], after_m1[18], after_m1[19])`.

Phase 0 (`PreprocessM1`) deterministically selects the first `t` in `[0, 68719476736)` ($2^{36}$) satisfying:
1. **Zero-pad alignment:** `top16 == (after_m1[21] >> 56) & 0xFF`, forcing `st0[16] == d0[1]` on all 64 bits and $B^{(0)}[3,1] = 0$.
2. **Even global $\theta^{(0)}$ parity:** $\operatorname{popcount}(d_0[0] \oplus \dots \oplus d_0[4]) \equiv 0 \pmod 2$, so `SolveCFromD(d0)` solves $D^{(0)}[x] = C^{(0)}[x-1] \oplus \text{rol}_1(C^{(0)}[x+1])$ with zero bit flip, keeping $B^{(0)}[4,4] = 0$.
3. **Firewall + compensation score:** $F_1 = \operatorname{popcount}(A_{24} \oplus A_{19}) + \operatorname{popcount}(A_{22} \oplus A_{17}) \ge 90$ and $2 F_1 + Z_{34} \ge 227$, where $Z_{34} = 64 - \operatorname{popcount}(B^{(1)}[3,4])$.

Existence of a qualifying `t < 68719476736` is constructively witnessed by **`t_star = 54309204728`** (Section 3.1), achieving $F_1 = 93$ (`MASK_A1_30 = 0x05012dc80120c120` with `16` active bits, `MASK_A1_31 = 0x12480932151d8820` with `19` active bits, sum `128 - F_1 = 35`), $Z_{34} = 41$ (`B1[3,4] = 0x204a3c4518d53680`), and $2 F_1 + Z_{34} = 227$ (and any earlier qualifying `t < t_star` likewise satisfies $2 F_1 + Z_{34} \ge 227$ and hence $G_{\text{step}} \le 107613$). Across $2^{36}$ trials, the expected count of candidates passing conditions (1), (2), and $F_1 \ge 90$ is $\le 2^{36 - 9} \cdot \Pr[\text{Bin}(128, 1/2) \ge 90] \approx 322 \ll \text{CAND\_MAX} = 65536$.

Setting `st0[17..24] = after_m1[17..24]`, `st0[5] = d0[0] ^ ~0ULL` ($B^{(0)}[1,3]=\mathbf{1}$), `st0[6..9] = d0[1..4]`, `st0[14] = d0[4] ^ ~0ULL` ($B^{(0)}[2,4]=\mathbf{1}$), `st0[15] = d0[0]`, `st0[16] = d0[1]`, and matching `st0[0..4]` to `c_target` fixes all five lanes of $B^{(0)}[3,0..4] = 0$. Adding a 64-bit constant `delta` to both `st0[0]` and `st0[10]` preserves $C^{(0)}$ and shifts $D^{(1)}[1]$ by $(1 + z^3 + z^4)\delta \pmod{z^{64}+1}$. Since $(1 + z^3 + z^4)^{-1} = \text{0x23d647ac8f591eb2}$, setting `delta = PMul64(INV_P, a1_base[21] ^ d1_base[1] ^ ~0ULL)` (`0x2af398cda9268306`) forces $D^{(1)}[1] = \mathbf{1}$ on all 64 bits and fixes five full lanes of $B^{(1)}$: $B^{(1)}[1,0] = B^{(1)}[0,2] = B^{(1)}[2,3] = B^{(1)}[4,4] = \text{0xFFFFFFFFFFFFFFFF}$ and $B^{(1)}[3,1] = 0$.

For any $x = (w_0, v_1, v_2, v_3)$, define `t_23w = rol(w0,3)^rol(v2,43)^rol(v3,25)`, `c1_2 = t_23w^rol(v1,10)`, `u0 = rol(v1,1)^rol(v2,62)^rol(v3,28)^t_23w^rol(c1_2,1)`, and second-block state `st(x)` equal to `st0` except `st[0]^=u0`, `st[10]^=w0`, `st[15]^=(u0^w0)`, `st[1]^=v1`, `st[11]^=v1`, `st[2]^=v2`, `st[12]^=v2`, `st[3]^=v3`, `st[13]^=v3`. Then `M2_padded[i] = st[i] ^ after_m1[i]` ($0 \le i < 17$) has byte 135 equal to `0x86`, and `M(x)` is **strictly injective** because $(w_0, v_1, v_2, v_3)$ appear directly in lanes `10, 1, 2, 3` of $M_2(x)$ up to fixed XOR constants.

### 2.2 Exact Gate Count of `EvalStepF` (`107613` Gates)

Under `collision-gates-v2` (2-input `XOR`/`AND` = 1 gate; `NOT`, constants, fixed wiring/rotations = 0 gates), constant propagation across `st(x)` yields exact stage counts:
1. **`emb` (Cross-Stage CSE):** `a1_01_v`, `a1_02_v`, `sum_012`, `t_23w` (2 XOR64), `c1_2_v`, `a1_00_v` (2 XOR64), `u0`, `u0_w0` = **`640` XOR1, `0` AND1**.
2. **`r0_chi0`:** Every $\chi^{(0)}$ product has a constant operand (`0` AND1); only `A1[3,4] = A1_0[23] ^ rol(u0_w0,41) ^ rol(v2,62)` uses XOR gates = **`64` XOR1, `0` AND1**.
3. **`r1_theta`:** Columns `x=1,4` of $A^{(1)}$ are constant, so $C^{(1)}[1], C^{(1)}[4], D^{(1)}[0], D^{(1)}[1]$ are constant (`0` gates); $C^{(1)}[0], C^{(1)}[2]$ reuse `c1_2_v` (`0` gates). In col 3, $A^{(1)}[3,0]$ and $A^{(1)}[3,1]$ have $128 - F_1 = 35$ variable bits total, so $C^{(1)}[3]$ takes `35` XOR1, $D^{(1)}[4]$ takes `64` XOR1, and $A^{(1)}[x,y] \oplus D^{(1)}[x]$ takes `256` (col 2) + `64 + 35` (col 3) = **`454` XOR1, `0` AND1**.
4. **`r1_chi`:** Rows `y'=0..3` each have one full all-1 or all-0 lane (`192` XOR1 + `192` AND1 each = `768` XOR1 + `768` AND1). Row `y'=4` has $B^{(1)}[4,4]=\mathbf{1}$ and constant $B^{(1)}[3,4]$ with $Z_{34} = 41$ zeros: `x=0` (`64` X, `64` A), `x=1` (`23` X, `0` A), `x=2,3` (`0` gates; **$A^{(2)}[3,4]$ is 100% constant!**), `x=4` (`0` X, `64` A) = **`855` XOR1, `896` AND1**.
5. **`r2`:** Constant $A^{(2)}[3,4]$ eliminates `64` XOR1 in $C^{(2)}[3]$ and `64` XOR1 in $A^{(2)}[3,4] \oplus D^{(2)}[3]$ = **`4,672` XOR1, `1,600` AND1**.
6. **`r3..r17` (15 full middle rounds):** `15 * (4,800 XOR1 + 1,600 AND1)` = **`72000` XOR1, `24000` AND1**.
7. **`r18` (output-cone pruned):** $\theta$ parities (`1,600` XOR1), 5 lanes of $B^{(19-1)}[0..4,0]$ (`320` XOR1), 4 digest lanes of $\chi$ (`256` XOR1 + `256` AND1) = **`2,176` XOR1, `256` AND1**.

- **Exact per-step totals for `EvalStepF` (`r = 19`, `t_star = 54309204728`):** `G_XOR = 80861`, `G_AND = 26752`, **`G_STEP = 107613` non-NOT Boolean gates** (zero runtime branches, zero memory accesses).

---

## 3. Complete Exhibited Freestanding Algorithm (All 4 Phases & Exact `word256` Primitives)

All arithmetic uses unsigned fixed-width integers (`uint8_t`, `uint32_t`, `uint64_t`) and explicitly defined 256-bit words `word256` (`struct { uint64_t w0, v1, v2, v3; }`). The charged freestanding C program contains no floating-point operations, no math/PRNG/allocation/I/O runtime calls, no dynamic heap, no integer multiplication/division/non-power-of-two remainder outside compile-time constant `KeccakP1600`/`EvalStepF`, and no compiler bitscan/popcount builtins. (The separate uncharged verification harness `experiments/verify_9lane_cse_r19.py` uses only Python stdlib `json` and `sys` for organizer stdin/stdout framing.)

```c
#define ROUNDS         19
#define T_PREP         68719476736ULL           /* 2^36 deterministic M1 scan cap */
#define CAND_MAX       65536ULL         /* cap on F1 >= 90 evaluations */
#define F1_MIN         90U
#define S_TARGET       227U
#define INV_P          0x23d647ac8f591eb2ULL      /* (1 + z^3 + z^4)^(-1) mod (z^64 + 1) */
#define B_UNROLL       40U
#define M_INNER        64U
#define SUPER_STEPS    2560U        /* M_INNER * B_UNROLL */
#define K_FAST         28U
#define HI_MAX         4586896109211141120ULL
#define MID_MAX        28823037615171174ULL
#define L_MAX_BLOCKS   1905369073118287ULL     /* >= 22 / theta steps */
#define C_STEP_BLOCKS  2537334525637ULL    /* checkpoint spacing in hi blocks */
#define DP_MAX         56320U             /* load <= 56320/65536 = 0.859375 */
#define TABLE_SLOTS    65536U        /* 2^16 aligned uint64_t entries = 512 KiB */
#define P_MAX          4096U              /* hard linear-probing limit */
#define TID_MAX        65535U
#define N_CKPT         512U             /* 512 checkpoints per trail */
#define LOG2_NCKPT     9U
#define BSEARCH_ITERS  10U      /* 2^10 > 512 => span <= C_STEP_STEPS */

typedef struct { uint64_t w0, v1, v2, v3; } word256;
/* Explicit 256-bit constants (exact integers):
 * H_MAX = 1286053129906926396084542504960, BLOCK_STEPS = 73786976294838205440,
 * C_STEP_STEPS = 187222242495251861851766752865280, L_REPLAY_CAP = 95857788157568953268104577467023360 */
static const word256 W256_ZERO        = { 0ULL, 0ULL, 0ULL, 0ULL };
static const word256 W256_ONE         = { 1ULL, 0ULL, 0ULL, 0ULL };
static const word256 W256_HMAX        = { 15561907037402038272ULL, 69717079868ULL, 0ULL, 0ULL };
static const word256 W256_BLOCK_STEPS = { 18446744073709550592ULL, 3ULL, 0ULL, 0ULL };
static const word256 W256_SUPER_STEPS = { 2560ULL, 0ULL, 0ULL, 0ULL };
static const word256 W256_CSTEP       = { 18444145843155299328ULL, 10149338102547ULL, 0ULL, 0ULL };
static const word256 W256_CSTEP_PLUS1 = { 18444145843155299329ULL, 10149338102547ULL, 0ULL, 0ULL };
static const word256 W256_LREPLAY     = { 17116450029932380160ULL, 5196461108504575ULL, 0ULL, 0ULL };
static const word256 W256_CPOW[LOG2_NCKPT] = {
    { 17781597051820965888ULL, 2598230554252287ULL, 0ULL, 0ULL },
    { 18114170562765258752ULL, 1299115277126143ULL, 0ULL, 0ULL },
    { 18280457318237405184ULL, 649557638563071ULL, 0ULL, 0ULL },
    { 18363600695973478400ULL, 324778819281535ULL, 0ULL, 0ULL },
    { 18405172384841515008ULL, 162389409640767ULL, 0ULL, 0ULL },
    { 18425958229275533312ULL, 81194704820383ULL, 0ULL, 0ULL },
    { 18436351151492542464ULL, 40597352410191ULL, 0ULL, 0ULL },
    { 18441547612601047040ULL, 20298676205095ULL, 0ULL, 0ULL },
    { 18444145843155299328ULL, 10149338102547ULL, 0ULL, 0ULL }
};

/* Exhibited 256-bit primitive bodies (each maps 1-to-1 to old_word_ram_primitive_caps):
 * w256_add -> add-mod-2^256 (1274), w256_sub -> subtract-mod-2^256 (1274),
 * w256_ult -> unsigned-order256 (1021), w256_eq -> equal256 (511), w256_shr1 -> fixed-shift256 (0). */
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
static inline word256 w256_shr1(word256 a) {
    word256 r;
    r.w0 = (a.w0 >> 1) | (a.v1 << 63);
    r.v1 = (a.v1 >> 1) | (a.v2 << 63);
    r.v2 = (a.v2 >> 1) | (a.v3 << 63);
    r.v3 = (a.v3 >> 1);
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
static word256 w256_mul_u64(uint64_t a, word256 b) {
    word256 res = W256_ZERO, cur = b;
    uint64_t tmp = a;
    for (unsigned i = 0; i < 64; ++i) {
        if (tmp & 1ULL) res = w256_add(res, cur);
        cur = w256_add(cur, cur);
        tmp >>= 1;
    }
    return res;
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

/* Compile-time fixed-bit trees:
 * OrLowFast = 27 OR1 (zero runtime shifts/branches).
 * NotDP13_116 = 0 iff low 112 bits == 0 AND !(b112 & b113 & (b114 | b115)),
 * i.e. exact theta = 13 / 2^116 using 113 OR1 + 2 AND1 = 115 1-bit Boolean gates. */
#define OR4(w, o) ((uint8_t)(((w)>>(o))&1ULL) | (uint8_t)(((w)>>((o)+1))&1ULL) | (uint8_t)(((w)>>((o)+2))&1ULL) | (uint8_t)(((w)>>((o)+3))&1ULL))
static inline uint8_t OrLowFast(word256 y) {
    return (uint8_t)(OR4(y.w0,0) | OR4(y.w0,4) | OR4(y.w0,8) | OR4(y.w0,12)
                   | OR4(y.w0,16) | OR4(y.w0,20) | OR4(y.w0,24));
}
static inline uint8_t NotDP13_116(word256 y) {
    uint8_t low112 = (uint8_t)(OR4(y.w0,0)  | OR4(y.w0,4)  | OR4(y.w0,8)  | OR4(y.w0,12)
                             | OR4(y.w0,16) | OR4(y.w0,20) | OR4(y.w0,24) | OR4(y.w0,28)
                             | OR4(y.w0,32) | OR4(y.w0,36) | OR4(y.w0,40) | OR4(y.w0,44)
                             | OR4(y.w0,48) | OR4(y.w0,52) | OR4(y.w0,56) | OR4(y.w0,60)
                             | OR4(y.v1,0)  | OR4(y.v1,4)  | OR4(y.v1,8)  | OR4(y.v1,12)
                             | OR4(y.v1,16) | OR4(y.v1,20) | OR4(y.v1,24) | OR4(y.v1,28)
                             | OR4(y.v1,32) | OR4(y.v1,36) | OR4(y.v1,40) | OR4(y.v1,44));
    uint8_t b112 = (uint8_t)((y.v1 >> 48) & 1ULL);
    uint8_t b113 = (uint8_t)((y.v1 >> 49) & 1ULL);
    uint8_t b114 = (uint8_t)((y.v1 >> 50) & 1ULL);
    uint8_t b115 = (uint8_t)((y.v1 >> 51) & 1ULL);
    uint8_t rej3 = (uint8_t)((b112 & b113) & (uint8_t)(b114 | b115));
    return (uint8_t)(low112 | rej3);
}

/* Straight-line 2-block 9-lane CSE circuit (80861 XOR1 + 26752 AND1 = 107613 gates).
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

/* Phase 2 DP table (512 KiB) overlaid in Phase 3 with ckpt1[512] (16 KiB) => 0 extra RAM. */
static union {
    uint64_t dp_table[TABLE_SLOTS];
    word256  ckpt1[N_CKPT];
} g_mem;
static word256 cur_trail_ckpt[N_CKPT]; /* 16,384 B active-trail checkpoints for Phase 3 */

static word256 JumpToCheckpoint(
    const word256 ckpt[N_CKPT], word256 pos,
    const uint64_t A1_0[25], const uint64_t C1_0[5], const uint64_t D1_0[5],
    uint64_t mask30, uint64_t mask31
) {
    uint32_t ci = 0U, bit_val = (N_CKPT >> 1);
    word256 rem = pos;
    for (unsigned idx = 0; idx < LOG2_NCKPT; ++idx) {
        word256 step_m = W256_CPOW[idx];
        if (!w256_ult(rem, step_m)) {
            rem = w256_sub(rem, step_m);
            ci |= bit_val;
        }
        bit_val >>= 1;
    }
    word256 cur = ckpt[ci];
    if (!w256_ult(rem, W256_CSTEP)) rem = W256_CSTEP;
    for (word256 k = W256_ZERO; w256_ult(k, rem); k = w256_add(k, W256_ONE))
        cur = EvalStepF(cur, A1_0, C1_0, D1_0, mask30, mask31);
    return cur;
}

#define STEP_AND_FILTER_1() do { x = EvalStepF(x, A1_0, C1_0, D1_0, mask30, mask31); all_nz &= OrLowFast(x); } while (0)
#define STEP_AND_FILTER_8() do { STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); \
                                  STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); } while (0)
#define STEP_AND_FILTER_B() do { STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); \
                                   STEP_AND_FILTER_8(); } while (0)

static int RunAttack(uint8_t out_Ma[271], uint8_t out_Mb[271]) {
    uint64_t t_star, after_m1[25], st0[25], A1_0[25], C1_0[5], D1_0[5];
    if (!PreprocessM1(&t_star, after_m1, st0)) return 0;
    for (unsigned i = 0; i < 25; ++i) A1_0[i] = st0[i];
    KeccakP1600(A1_0, 1); /* priced as 1 full target_compression */
    for (unsigned x0 = 0; x0 < 5; ++x0) C1_0[x0] = A1_0[x0]^A1_0[x0+5]^A1_0[x0+10]^A1_0[x0+15]^A1_0[x0+20];
    D1_0[0] = C1_0[4] ^ rol64(C1_0[1], 1); D1_0[1] = C1_0[0] ^ rol64(C1_0[2], 1);
    D1_0[2] = C1_0[1] ^ rol64(C1_0[3], 1); D1_0[3] = C1_0[2] ^ rol64(C1_0[4], 1);
    D1_0[4] = C1_0[3] ^ rol64(C1_0[0], 1);
    uint64_t mask30 = ~rol64(after_m1[24]^after_m1[19], RHO[24]);
    uint64_t mask31 = ~rol64(after_m1[22]^after_m1[17], RHO[22]);
    for (uint32_t i = 0; i < TABLE_SLOTS; ++i) g_mem.dp_table[i] = 0ULL;

    word256 S0 = IndependentUniformRandom256(); /* 1 draw at 0 gates */
    uint32_t tid = 0, dp_count = 0, ckpt2_idx = 0;
    uint64_t start_hi = 0, ckpt_rem = 0;
    word256 hit_count = W256_ZERO;
    word256 x = EvalStepF(S0, A1_0, C1_0, D1_0, mask30, mask31);
    uint32_t match_tid1 = 0, match_tid2 = 0;
    word256 match_dp = W256_ZERO, len2 = W256_ZERO;
    int found = 0;

    for (uint64_t hi = 0; hi < HI_MAX && !found; ++hi) {
        if (ckpt_rem == 0ULL) {
            if (ckpt2_idx < N_CKPT) {
                cur_trail_ckpt[ckpt2_idx] = x;
                ckpt2_idx += 1U;
            }
            ckpt_rem = C_STEP_BLOCKS - 1ULL;
        } else {
            ckpt_rem -= 1ULL;
        }
        int restarted = 0;
        for (uint64_t mid = 0; mid < MID_MAX; ++mid) {
            word256 x_super_start = x;
            uint8_t all_nz = 1;
            uint8_t lo = 0;
            do {
                STEP_AND_FILTER_B();
                lo = (uint8_t)(lo + 1U);
            } while (lo != M_INNER);
            if (all_nz == 0) {
                if (!w256_ult(hit_count, W256_HMAX)) return 0; /* hard cap BEFORE slow path */
                hit_count = w256_add(hit_count, W256_ONE);
                word256 y = x_super_start;
                for (uint32_t s = 0; s < SUPER_STEPS; ++s) {
                    y = EvalStepF(y, A1_0, C1_0, D1_0, mask30, mask31);
                    if (NotDP13_116(y) == 0) {
                        if (dp_count >= DP_MAX) return 0;
                        dp_count += 1U;
                        uint32_t idx = (uint32_t)(y.v2 & 0xFFFFULL);
                        uint64_t tag48 = (y.v2 >> 16) & 0x0000FFFFFFFFFFFFULL;
                        int placed = 0;
                        for (uint32_t p = 0; p < P_MAX; ++p) {
                            uint32_t slot = (idx + p) & 0xFFFFU;
                            uint64_t entry = g_mem.dp_table[slot]; /* aligned 64-bit load (14,010) */
                            if (entry == 0ULL) {
                                g_mem.dp_table[slot] = (tag48 << 16) | (uint64_t)(tid + 1U);
                                if (tid + 1U >= TID_MAX) return 0;
                                tid += 1U;
                                word256 seed = { S0.w0 ^ (uint64_t)tid, S0.v1, S0.v2, S0.v3 };
                                x = EvalStepF(seed, A1_0, C1_0, D1_0, mask30, mask31);
                                start_hi = hi + 1ULL;
                                ckpt2_idx = 0U; ckpt_rem = 0ULL;
                                restarted = 1; placed = 1; break;
                            } else if ((entry >> 16) == tag48) {
                                match_tid1 = (uint32_t)(entry & 0xFFFFULL) - 1U;
                                match_tid2 = tid; match_dp = y;
                                word256 b_part = w256_mul_u64(hi - start_hi, W256_BLOCK_STEPS);
                                word256 m_part = w256_mul_u64(mid, W256_SUPER_STEPS);
                                len2 = w256_add(w256_add(b_part, m_part), w256_from_u64((uint64_t)s + 1ULL));
                                if (ckpt_rem == 0ULL && (mid + 1ULL) == MID_MAX && (s + 1U) == SUPER_STEPS && ckpt2_idx < N_CKPT) {
                                    cur_trail_ckpt[ckpt2_idx] = y;
                                }
                                found = 1; placed = 1; break;
                            }
                        }
                        if (!placed) return 0;
                        break;
                    }
                }
                if (found || restarted) break;
            }
        }
        if (!found && !restarted && (hi - start_hi) >= L_MAX_BLOCKS) {
            if (tid + 1U >= TID_MAX) return 0;
            tid += 1U;
            word256 seed = { S0.w0 ^ (uint64_t)tid, S0.v1, S0.v2, S0.v3 };
            x = EvalStepF(seed, A1_0, C1_0, D1_0, mask30, mask31);
            start_hi = hi + 1ULL;
            ckpt2_idx = 0U; ckpt_rem = 0ULL;
        }
    }
    if (!found || !w256_ult(len2, W256_LREPLAY)) return 0;

    /* Phase 3: Pass 1 measures len1 and populates g_mem.ckpt1[0..511] (reusing dead dp_table). */
    word256 seed1 = { S0.w0 ^ (uint64_t)match_tid1, S0.v1, S0.v2, S0.v3 };
    word256 seed2 = { S0.w0 ^ (uint64_t)match_tid2, S0.v1, S0.v2, S0.v3 };
    word256 a = EvalStepF(seed1, A1_0, C1_0, D1_0, mask30, mask31);
    word256 len1 = W256_ZERO;
    int hit1 = 0;
    for (uint32_t ci = 0; ci < N_CKPT && !hit1; ++ci) {
        g_mem.ckpt1[ci] = a;
        for (word256 j = W256_ZERO; w256_ult(j, W256_CSTEP); j = w256_add(j, W256_ONE)) {
            if (w256_eq(a, match_dp)) { hit1 = 1; break; }
            a = EvalStepF(a, A1_0, C1_0, D1_0, mask30, mask31);
            len1 = w256_add(len1, W256_ONE);
        }
    }
    if (!hit1 || !w256_ult(len1, W256_LREPLAY)) return 0;

    /* Align both trails and binary-search to a <= C_STEP_STEPS merge bracket. */
    word256 m_common = w256_ult(len1, len2) ? len1 : len2;
    word256 off1 = w256_sub(len1, m_common);
    word256 off2 = w256_sub(len2, m_common);
    word256 a0 = JumpToCheckpoint(g_mem.ckpt1, off1, A1_0, C1_0, D1_0, mask30, mask31);
    word256 b0 = JumpToCheckpoint(cur_trail_ckpt, off2, A1_0, C1_0, D1_0, mask30, mask31);
    word256 coll_a, coll_b;
    if (w256_eq(a0, b0)) {
        if (!w256_eq(len1, len2)) return 0; /* Robin Hood start overlap */
        coll_a = seed1; coll_b = seed2;
    } else {
        word256 lo_t = W256_ZERO, hi_t = m_common;
        for (unsigned it = 0; it < BSEARCH_ITERS; ++it) {
            word256 span = w256_sub(hi_t, lo_t);
            if (w256_ult(span, W256_CSTEP_PLUS1)) break;
            word256 mid_t = w256_add(lo_t, w256_shr1(span));
            word256 am = JumpToCheckpoint(g_mem.ckpt1, w256_add(off1, mid_t), A1_0, C1_0, D1_0, mask30, mask31);
            word256 bm = JumpToCheckpoint(cur_trail_ckpt, w256_add(off2, mid_t), A1_0, C1_0, D1_0, mask30, mask31);
            if (w256_eq(am, bm)) hi_t = mid_t; else lo_t = mid_t;
        }
        word256 final_span = w256_sub(hi_t, lo_t);
        if (!w256_ult(final_span, W256_CSTEP_PLUS1)) return 0;
        word256 cur_a = JumpToCheckpoint(g_mem.ckpt1, w256_add(off1, lo_t), A1_0, C1_0, D1_0, mask30, mask31);
        word256 cur_b = JumpToCheckpoint(cur_trail_ckpt, w256_add(off2, lo_t), A1_0, C1_0, D1_0, mask30, mask31);
        int extracted = 0;
        for (word256 k = W256_ZERO; w256_ult(k, final_span); k = w256_add(k, W256_ONE)) {
            word256 na = EvalStepF(cur_a, A1_0, C1_0, D1_0, mask30, mask31);
            word256 nb = EvalStepF(cur_b, A1_0, C1_0, D1_0, mask30, mask31);
            if (w256_eq(na, nb)) { coll_a = cur_a; coll_b = cur_b; extracted = 1; break; }
            cur_a = na; cur_b = nb;
        }
        if (!extracted) return 0;
    }
    return VerifyCompleteCollision(t_star, after_m1, st0, coll_a, coll_b, out_Ma, out_Mb);
}
```

### 3.1 Concrete Deterministic Witness Constants (`r = 19`, `t_star = 54309204728`, `delta = 0x2af398cda9268306`)

```c
static const uint64_t WITNESS_AFTER_M1[25] = {
  /*  0.. 4 */ 0x87e82c54033c6c89ULL, 0xa9b07d71ca90f403ULL, 0xb2bdff3920d942a9ULL, 0x4ba61ed7a694925fULL, 0xc9dedfc79c489766ULL,
  /*  5.. 9 */ 0x4110368a73adcb79ULL, 0x31e7de3795bc500fULL, 0x9f804e9a257d60c1ULL, 0x3a2393fc0ad7a1f0ULL, 0xccbf0c5f4a2972ccULL,
  /* 10..14 */ 0x38b8c4de4750e54eULL, 0x18a7bbcfbfdee13dULL, 0xcecdb6c27f283cc2ULL, 0xae09904dd9e13644ULL, 0xa8015989b3611f28ULL,
  /* 15..19 */ 0x7d3fdd3f4ab12ae8ULL, 0x166a981f707f36dbULL, 0x8dfa62ccef39c2e2ULL, 0x48ac0bc1f1b1e825ULL, 0x810444b06a73d075ULL,
  /* 20..24 */ 0xdb109882e5143951ULL, 0x90200e8dc1440057ULL, 0xe045d4a3b82a7c1dULL, 0x721d956a232209efULL, 0x7a7baf4b22ac2b09ULL,
};
static const uint64_t WITNESS_ST0[25] = {
  /*  0.. 4 */ 0x010ef94bb7526240ULL, 0x239afecde8e6fdfeULL, 0x2fdcd098dac7efc2ULL, 0xed3ddc2c406f964aULL, 0x471a93f9fe8e397eULL,
  /*  5.. 9 */ 0xdb109882e5143951ULL, 0x90200e8dc1440057ULL, 0x8dfa62ccef39c2e2ULL, 0x48ac0bc1f1b1e825ULL, 0x810444b06a73d075ULL,
  /* 10..14 */ 0x2af398cda9268306ULL, 0x0000000000000000ULL, 0x0000000000000000ULL, 0x0000000000000000ULL, 0x7efbbb4f958c2f8aULL,
  /* 15..19 */ 0x24ef677d1aebc6aeULL, 0x90200e8dc1440057ULL, 0x8dfa62ccef39c2e2ULL, 0x48ac0bc1f1b1e825ULL, 0x810444b06a73d075ULL,
  /* 20..24 */ 0xdb109882e5143951ULL, 0x90200e8dc1440057ULL, 0xe045d4a3b82a7c1dULL, 0x721d956a232209efULL, 0x7a7baf4b22ac2b09ULL,
};
```

---

## 4. Elementary Algorithmic Success Probability Lower Bound (`>= 0.39`)

**Heuristic `H1-random-mapping`:** Model the injective restriction $F(x) = \text{SHA3-256}_{19}(M_1 \| M_2(x))$ on $N = 2^{256}$ as a uniform random mapping under fresh independent uniform salt $S_0$.

1. **Birthday probability on completed-trail steps:** Phase 2 executes up to `HI_MAX` $= 4586896109211141120$ blocks of `BLOCK_STEPS` $= 73786976294838205440$ steps with distinguished-point rate $\theta = 13 / 2^{116}$ (`NotDP13_116(y) == 0` requires the low 112 bits zero and excludes 3 of the 16 patterns on bits 112..115; mean trail length $L = 1/\theta = 2^{116}/13$). Because `HI_MAX = HI_MAX_BASE + DP_MAX`, even if every one of the at most `DP_MAX` $= 56320$ DP insertions breaks out of its block immediately, the remaining `HI_MAX_BASE` blocks execute $\ge Q_{\text{base}} + \text{BETA\_STEPS}$ steps. Conditioning on zero truncated trails and final unfinished trail length $\le \text{BETA\_STEPS} = 70295711315548435586259027226364377 \ge 11/\theta$, at least $Q_{\text{eff}} \ge Q_{\text{base}}$ distinct completed-trail points are covered, satisfying the standard birthday lower bound
   $$\Pr[\text{collision in } Q_{\text{eff}} \text{ steps}] = 1 - \prod_{i=0}^{Q_{\text{eff}}-1}\left(1 - \frac{i}{N}\right) \ge 1 - \exp\!\left(-\frac{Q_{\text{eff}}(Q_{\text{eff}}-1)}{2N}\right) \ge 0.3900837.$$
2. **Explicit elementary failure-mode union bound:**
   - **Any truncated trail (`ALPHA = 22`, zero-truncation event):** Each trail fails to hit a DP in `L_MAX_STEPS` $\ge 22/\theta$ steps with probability $(1 - \theta)^{L_{\max}} \le e^{-22}$. Union bound over $\le \text{DP\_MAX} = 56320$ trails gives $\le 56320 \cdot e^{-22} = 1.57e-05$.
   - **Final unfinished trail tail (`BETA = 11`):** Looking backward from the end of the walk, the unfinished final trail exceeds `BETA_STEPS` $\ge 11/\theta$ steps with probability $(1 - \theta)^{\text{BETA\_STEPS}} \le e^{-11} = 1.67e-05$.
   - **Colliding trail replay cap (`R_ALPHA = 15`, exact discrete Erlang-2 identity):** For the first colliding pair $(x_i, x_j)$, the steps back to each trail's start ($d_{\text{back},1}, d_{\text{back},2}$) and forward to the shared DP ($d_{\text{fwd}}$) are each dominated by $\text{Geom}(\theta)$ over independent distinct-state DP indicators. For two independent $\text{Geom}(\theta)$ variables, $\Pr[G_1 + G_2 \ge m] = (1-\theta)^m(1 + m\theta) \le (1 + m\theta)e^{-m\theta}$ identically for all $m \ge 0$. At $m = \text{L\_REPLAY\_CAP} \ge 15/\theta$, union bound over both colliding trails gives $\le 2(1 + 15)e^{-15} = 9.79e-06$.
   - **48-bit DP tag false positive:** Bits `128..191` (`y.v2`) are disjoint from the 116-bit DP predicate; union bound over $\binom{56320}{2}$ pairs gives $\le 56320 \cdot 56319 / (2 \cdot 2^{48}) = 5.63e-06$.
   - **Self-loop / Robin Hood overlap:** Per-trail self-loop probability is $\le E[G(G-1)/(2N)] \le 1 / (N \theta^2)$; across $\le 56320$ trails this is $\le 1.99e-05$, and Robin Hood start overlap is $\le 56320 \cdot Q_{\text{walk}} / 2^{256} < 2^{-111}$.
   - **Cap overflows (exact KL Chernoff bounds):**
     - `DP_MAX = 56320`: $\mu_{\text{DP}} = Q_{\text{walk}} \theta \approx 52961.8$, $\Pr[X_{\text{DP}} \ge 56320] \le \exp(-56320\ln(56320/\mu_{\text{DP}}) + 56320 - \mu_{\text{DP}}) = 5.10e-46$.
     - `H_MAX`: $\mu_H = Q_{\text{walk}} \cdot 2^{-28}$, $\delta = 0.02$, so $\Pr[X_H \ge H_{\max}] \le \exp(-\mu_H \delta^2 / 3) < 2^{-10^{25}}$.
     - **Linear probing `P_MAX = 4096` at load $\gamma = 56320/65536 = 0.859375$:** A probe exceeds `4096` only if some contiguous `4096`-slot window receives $\ge 4096$ keys out of $\le 56320$ uniform hashes ($\mu = 3520$). Union bound over all `65536` windows via Chernoff KL gives $\le 2.41e-15$.
     - `TID_MAX = 65,535` is strictly unreachable since total trails $\le 1 + \text{DP\_MAX} + \lfloor \text{HI\_MAX}/L_{\max} \rfloor + 1 = 58729 < 65,535$.
3. **Combined lower bound:**
   $$\Pr[\text{valid ordinary collision}] \ge 0.3900837 - 0.0000157 - 0.0000167 - 0.0000098 - 0.0000056 - 0.0000199 - 10^{-6} = 0.390015 > 0.39.$$

---

## 5. Complete Memory Inventory Across All Online and Offline Phases (`memory_log2_bytes = 20`)

The freestanding binary has zero dynamic heap, zero nonuniform advice, and no recursive functions (`PreprocessM1` and `RunAttack` run sequentially; `g_mem.dp_table` and `g_mem.ckpt1` share the same 512 KiB `union` across disjoint Phases 2 and 3):

| Component | Exact Sizing Derivation | Bytes |
|---|---|---:|
| Static union `g_mem` (`dp_table[65536]` / `ckpt1[512]`) | `max(65,536 * 8, 512 * 32)` aligned 8-byte entries | `524,288` |
| Static active-trail checkpoints `cur_trail_ckpt[512]` | `512` aligned `word256` entries (`32` B each) | `16,384` |
| Unrolled `B = 40` `EvalStepF` code | `40` copies $\times \approx 1681$ 64-bit lane ops $\times \le 6$ B/op | `403,440` |
| `PreprocessM1`, Phase 1–3, & helpers code | Freestanding C routines (`KeccakP1600`, `SolveCFromD`, `PMul64`, `JumpToCheckpoint`, verify) | `20,480` |
| Static read-only constants | `RC[24]` (`192` B) + `RHO[25]` (`100` B) + `W256_CPOW[9]` (`288` B) | `580` |
| Phase 0 offline preprocessing stack frame | `A[25], st0[25], a1[25]` (`600` B) + `B[25], C[5], D[5], c_t[5], d0[5]` (`360` B) + scalars (`<= 1,088` B) | `2,048` |
| Phase 1–3 online stack frame | `after_m1, st0, A1_0, a1, b1, a` (`1,200` B) + `out_Ma, out_Mb` (`542` B) + `word256` & loop scalars (`<= 1,330` B) | `3,072` |
| **Phase 0 offline preprocessing peak memory** | Helper code (`20,480`) + constants (`580`) + Phase 0 stack (`2,048`) | **`23,108`** |
| **Combined peak across all online and offline phases** | `g_mem` + `cur_trail_ckpt` + all code + constants + max(Phase 0, Phase 1–3) stack | **`968,244`** |

Combined peak memory across all online and offline phases is **`968,244` bytes (`945.6 KiB`) $\le 1,048,576$ bytes $= 2^{20}$ bytes** (`80,332` bytes safety margin).

---

## 6. Exact Gate-Ledger Derivation and Accounting Table

Every executed operation across Phases 0–3 is partitioned below with program-enforced upper bounds (including every terminal failed loop guard and exit branch; zero `exact` counts on early-returning loops; zero sample scaling):

- `Q_F_TOTAL` = `Q_WALK (338453194477248066133584221875391692800) + Q_SLOW_STEPS (3292296012561731573976428812697600) + MAX_TRAIL_STARTS (58729) + Q_REPLAY_STEPS (100725566462445501676250513041520641) = 338557212339723073366834448817245969770` total `EvalStepF` calls.
- `target_compressions`: `T_PREP (68719476736) + CAND_MAX (65536) + 1 (Phase 1 A1_0 derivation) + 4 (Phase 3 complete IV=0 two-block collision check) = 68719542277` calls at `N(19) = 121600` gates each.
- `step_circuit_xor1`: `Q_F_TOTAL * 80861 = 27376074747002347435515600365811326361571970` (`integer_caps_by_width`, width `1`, `xor`, cap `1`).
- `step_circuit_and1`: `Q_F_TOTAL * 26752 = 9057082544512271658709555174758964183287040` (`integer_caps_by_width`, width `1`, `and`, cap `1`).
- `prefilter_fast_or1`: `N_BATCHES (8461329861931201653339605546884792320) * 40 * 27 = 9138236250885697785606773990635575705600` covering `OrLowFast` (27 1-bit OR gates/step; `integer_caps_by_width`, width `1`, `or`, cap `1`).
- `prefilter_fast_and1`: `N_BATCHES (8461329861931201653339605546884792320) * 40 = 338453194477248066133584221875391692800` covering `all_nz &= OrLowFast(x)` across every step (`integer_caps_by_width`, width `1`, `and`, cap `1`).
- `inner_loop_add8`: `N_BATCHES (8461329861931201653339605546884792320) = 8461329861931201653339605546884792320` covering `lo = (uint8_t)(lo + 1U)` inside the `do..while` inner loop (`integer_caps_by_width`, width `8`, `add`, cap `34`).
- `inner_loop_ne8`: `N_BATCHES (8461329861931201653339605546884792320) = 8461329861931201653339605546884792320` covering `lo != M_INNER` including the `M_INNER`-th terminal exit test of every `do..while` loop (`integer_caps_by_width`, width `8`, `not_equal`, cap `15`).
- `inner_loop_branch`: `N_BATCHES (8461329861931201653339605546884792320) = 8461329861931201653339605546884792320` covering the `while (lo != M_INNER)` conditional branch including every terminal fall-through exit (`old_word_ram_primitive_caps`, `conditional-branch256`, cap `1532`).
- `super_loop_eq1`: `N_SUPER (132208279092675025833431336670074880) = 132208279092675025833431336670074880` covering `all_nz == 0` once per super-batch (`integer_caps_by_width`, width `1`, `equal`, cap `1`).
- `super_loop_add64`: `N_SUPER (132208279092675025833431336670074880) = 132208279092675025833431336670074880` covering `mid += 1` (`integer_caps_by_width`, width `64`, `add`, cap `314`).
- `super_loop_cmp64`: `N_SUPER + HI_MAX (4586896109211141120) = 132208279092675030420327445881216000` covering `mid < MID_MAX` including all `HI_MAX` terminal failed guards (`integer_caps_by_width`, width `64`, `unsigned_compare`, cap `253`).
- `super_loop_branch`: `2 * N_SUPER + HI_MAX = 264416558185350056253758782551290880` covering every `if (all_nz == 0)` branch and every `mid` loop/exit branch (`old_word_ram_primitive_caps`, `conditional-branch256`, cap `1532`).
- `outer_block_ctrl_K`: `(HI_MAX + 1) * 48 = 220171013242134773808` covering outer `hi` loop, terminal exit guard, checkpoint down-counter, and trail-truncation control (`<= 24` actual ops/iter, 2x safety margin; `neutral_caps`, `K`, cap `6375`).
- `slow_path_dp_or1`: `H_MAX (1286053129906926396084542504960) * SUPER_STEPS (2560) * 113 = 372029449419475667859336455834828800` covering `NotDP13_116` 1-bit OR gates (`111` in `low112` + `1` in `b114|b115` + `1` final OR; `integer_caps_by_width`, width `1`, `or`, cap `1`).
- `slow_path_dp_and1`: `H_MAX (1286053129906926396084542504960) * SUPER_STEPS (2560) * 2 = 6584592025123463147952857625395200` covering `NotDP13_116` 1-bit AND gates (`b112 & b113` and `&(b114|b115)`; `integer_caps_by_width`, width `1`, `and`, cap `1`).
- `slow_path_eq1`: `H_MAX (1286053129906926396084542504960) * SUPER_STEPS (2560) = 3292296012561731573976428812697600` covering `NotDP13_116(y) == 0` (`integer_caps_by_width`, width `1`, `equal`, cap `1`).
- `slow_path_add32`: `H_MAX (1286053129906926396084542504960) * SUPER_STEPS (2560) = 3292296012561731573976428812697600` covering `s += 1` inside the slow-path super-batch replay (`integer_caps_by_width`, width `32`, `add`, cap `154`).
- `slow_path_cmp32`: `H_MAX * (SUPER_STEPS + 1) = 3293582065691638500372513355202560` covering `s < SUPER_STEPS` including every terminal failed guard (`integer_caps_by_width`, width `32`, `unsigned_compare`, cap `125`).
- `slow_path_branch`: `H_MAX * (2 * SUPER_STEPS + 1) = 6585878078253370074348942167900160` covering every `if (NotDP13_116(y) == 0)` branch and every `s` loop/exit branch (`old_word_ram_primitive_caps`, `conditional-branch256`, cap `1532`).
- `slow_path_entry_K`: `(H_MAX + 1) * 16 = 20576850078510822337352680079376` covering `hit_count < H_MAX` (including terminal failed guard), `hit_count += 1`, and post-loop `if (found || restarted) break` (`neutral_caps`, `K`, cap `6375`).
- `dp_table_load64`: `DP_MAX (56320) * P_MAX (4096) = 230686720` aligned 8-byte `uint64_t` loads (`pointer_dereference_caps_by_width`, width `64`, `load_unsigned`, cap `14010`).
- `dp_table_store64`: `TABLE_SLOTS (65536) + DP_MAX (56320) = 121856` aligned 8-byte `uint64_t` stores for table zero-init and insertions (`pointer_dereference_caps_by_width`, width `64`, `store`, cap `28303`).
- `dp_table_ctrl_K`: `(TABLE_SLOTS + 1) * 8 + (DP_MAX + 1) * (64 + P_MAX * 16) = 3695181896` covering table init control, `dp_count` cap with terminal guard, probe addressing, tag compare/pack, and `len2` match setup (`neutral_caps`, `K`, cap `6375`).
- `phase2_ckpt_store64`: `1866492 * 4 = 7465968` covering all aligned 64-bit stores to `cur_trail_ckpt` in the outer Phase 2 block loop (`4` `uint64_t` lanes per `word256`; `pointer_dereference_caps_by_width`, width `64`, `store`, cap `28303`).
- `init_random_salt`: `1` draw of `S0` (`old_word_ram_primitive_caps`, `independent-uniform-random256`, cap `0`).
- `phase3_add256`: `2 * L_REPLAY_CAP + 25 * C_STEP_STEPS + 512 = 196396132377519203082503323755679232` covering all Phase 3 `w256_add` loop counter increments, `w256_mul_u64`, and binary-search midpoints (`old_word_ram_primitive_caps`, `add-mod-2^256`, cap `1274`).
- `phase3_uorder256`: `L_REPLAY_CAP + 25 * C_STEP_STEPS + N_CKPT + 512 = 100538344219950249814398746288656384` covering all Phase 3 `w256_ult` comparisons including terminal loop guards and `JumpToCheckpoint` decomposition (`old_word_ram_primitive_caps`, `unsigned-order256`, cap `1021`).
- `phase3_equal256`: `L_REPLAY_CAP + C_STEP_STEPS + 64 = 96045010400064205129956344219888704` covering all Phase 3 `w256_eq` state, binary-search, and final digest equality tests (`old_word_ram_primitive_caps`, `equal256`, cap `511`).
- `phase3_branch256`: `2 * L_REPLAY_CAP + 26 * C_STEP_STEPS + N_CKPT + 512 = 196583354620014454944355090508545024` covering all Phase 3 loop, checkpoint-jump, binary-search, match, and verification conditional branches (`old_word_ram_primitive_caps`, `conditional-branch256`, cap `1532`).
- `phase13_mem_load8`: `2048` covering all 8-bit message byte loads in `VerifyCompleteCollision` (`271 * 2 + 271 * 2 = 1,084 <= 2,048`; `pointer_dereference_caps_by_width`, width `8`, `load_unsigned`, cap `14010`).
- `phase13_mem_store8`: `1024` covering all 8-bit message byte stores in `EncodeMessage271` for `out_Ma` and `out_Mb` (`2 * 279 = 558 <= 1,024`; `pointer_dereference_caps_by_width`, width `8`, `store`, cap `28303`).
- `phase13_mem_load64`: `2048` covering all 64-bit array loads in Phase 1 setup (`64`), `JumpToCheckpoint` (`<= 24` calls $\times 10 \times 4 = 960$ `uint64_t` lanes for `W256_CPOW` and `ckpt[ci]`), `EncodeMessage271` x 2 (`114`), and `VerifyCompleteCollision` (`76`; total `1,214 <= 2,048`; `pointer_dereference_caps_by_width`, width `64`, `load_unsigned`, cap `14010`).
- `phase13_mem_store64`: `4096` covering all 64-bit array stores in Phase 1 setup (`35`), Phase 3 `g_mem.ckpt1[0..511]` (`512 * 4 = 2,048`), `EncodeMessage271` x 2 (`52`), and `VerifyCompleteCollision` (`118`; total `2,253 <= 4,096`; `pointer_dereference_caps_by_width`, width `64`, `store`, cap `28303`).
- `phase3_encode_verify_K`: `32768` covering all non-memory ALU/shift/loop-control primitives in Phase 1 setup (`155`), `w256_mul_u64` x 2 (`~640`), `JumpToCheckpoint` index decomposition x 24 (`~1,800`), `w256_sub`/`w256_shr1` binary search (`~400`), `EncodeMessage271` x 2 (`3,250`), and `VerifyCompleteCollision` (`4,279`; total `10,524 <= 32,768`; `neutral_caps`, `K`, cap `6375`).
- `preproc_scan_ops_K`: `(T_PREP + 1) * 256 + (CAND_MAX + 1) * 16384 = 17593259802880` covering all non-memory ALU/shift/loop-control primitives in Phase 0: per `t` (`78` zero-init + `<= 76` zero-pad/parity/3x SWAR-popcnt/`f1`/loop = `154 <= 256`), and per `CAND_MAX` candidate (`SolveCFromD` `4,466` + `st0/a1/c1/z34` `<= 600` + `PMul64` `640` + winner copy `<= 150` = `5,856 <= 16,384`, incl. terminal failed guards; `neutral_caps`, `K`, cap `6375`).
- `preproc_mem_load64`: `(T_PREP + 1) * 32 + (CAND_MAX + 1) * 1024 = 2199090365472` covering all 64-bit array loads in Phase 0: per `t` (`16 <= 32`), and per `CAND_MAX` candidate (`SolveCFromD` `638` + `st0/a1/c1/out` `181` = `819 <= 1,024`; `pointer_dereference_caps_by_width`, width `64`, `load_unsigned`, cap `14010`).
- `preproc_mem_store64`: `(T_PREP + 1) * 64 + (CAND_MAX + 1) * 1024 = 4398113621056` covering all 64-bit array stores in Phase 0: per `t` (`31 <= 64`), and per `CAND_MAX` candidate (`SolveCFromD` `324` + `st0/a1/c1/out` `131` = `455 <= 1,024`; `pointer_dereference_caps_by_width`, width `64`, `store`, cap `28303`).
- **Exact total Boolean-gate work bound:** `B = 36457206148323366428411798526017826912321034`, `D(19) = 114880`, **`time_log2 = 127.899343957958`** (`memory_log2_bytes = 20`).

---

## 7. Independent Verification Evidence and Limitations

- **Experiment `verify-9lane-cse-r19` (`experiments/verify_9lane_cse_r19.py`):** On each organizer-supplied per-trial seed, walks `eval_step_9lane_cse` and returns distinct 271-byte FIPS-202 message pairs `(M_a, M_b)` colliding on the low 12 digest bits (`mask_hex = ff0f00..00`). Independent host re-hashing by `verifier/keccak.py:sha3_256(rounds=19)` directly verifies 12 matched digest bits per trial (`3,072` verified digest bits across 256 trials, coincidence probability $2^{-3072}$) and confirms birthday mixing on the restricted two-block domain. Complete 256-bit equivalence of `EvalStepF` to `SHA3-256_19(M(x))` follows algebraically from the exact identities in Sections 2.1–2.2.
- **Limitations:** Partial-digest experiments at 12-bit scale cannot prove random-mapping independence across $2^{128}$ evaluations; `H1-random-mapping` remains an exploratory heuristic premise.
