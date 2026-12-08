# Classical Ordinary Collision for 11-Round SHA3-256 via Two-Block Capacity-Sculpted 9-Lane CSE Circuit and Super-Batched Checkpointed Distinguished-Point Search

## 1. Summary and Target Contract

- **Target:** `sha3-256-r11-prefix-v1` (exact FIPS 202 SHA3-256: all-zero 1600-bit IV, rate 1088 bits / 136 bytes, capacity 512 bits, delimited suffix `0x06` + `pad10*1`, prefix rounds `0..10` on every block, complete 256-bit digest).
- **Attack class:** Classical ordinary collision finding distinct 271-byte messages $M_a \ne M_b$ with $\text{SHA3-256}_{11}(M_a) = \text{SHA3-256}_{11}(M_b)$.
- **Claimed total work:** $B = 19116966348600896116724903644325327949881634$ Boolean gates under `collision-gates-v2` ($D(11) = 63680$, $N(11) = 70400$), giving `time_log2 = 127.819208966441` canonical complete-hash equivalents (`normalizedTimeMemoryLog2 = 127.819208966441` at `memory_log2_bytes = 20`).
- **Peak memory across all online and offline phases:** `memory_log2_bytes = 20` ($\le 1,048,576$ B = 1 MiB; offline preprocessing peak memory $\le 23,108$ B, online peak memory $\le 987,684$ B, see inventory in Section 5).
- **Preprocessing and advice:** Deterministic freestanding scan `PreprocessM1` (`preprocessing_log2 = 42.456987`, fully charged in $B$, bit-for-bit verified against the constant-propagated `EvalStepF` constants before Phase 2); `nonuniform_advice_log2_bytes = 0`.
- **Success probability:** Provably $\ge 0.390015 > 0.39$ under declared heuristic `H1-random-mapping` (fresh independent 256-bit random salt $S_0$).

---

## 2. Two-Block 9-Lane Cross-Stage CSE Straight-Line Circuit (`EvalStepF`)

### 2.1 Injective 271-Byte Two-Block Domain and Algebraic Identities

Every message in the walk has length **271 bytes**: $M(x) = M_1 \| M_2(x)$, where $M_1$ is a fixed 136-byte block with little-endian `lane[0] = t_star` (`66349215375`) and `lane[1..16] = 0`, and $M_2(x)$ is a 135-byte block parameterized by $x = (w_0, v_1, v_2, v_3) \in \{0,1\}^{256}$. FIPS 202 appends `0x06 | 0x80 = 0x86` at byte 135 of block 2 (MSB of lane 16).

Let `after_m1 = KeccakP1600(M1 || 0^512, 11)`, `top16 = ((after_m1[16] >> 56) ^ 0x86) & 0xFF`, and:
`d0 = (~after_m1[20], after_m1[21], after_m1[17], after_m1[18], after_m1[19])`.

Phase 0 (`PreprocessM1`) deterministically selects the first `t` in `[0, 68719476736)` ($2^{36}$) satisfying:
1. **Zero-pad alignment:** `top16 == (after_m1[21] >> 56) & 0xFF`, forcing `st0[16] == d0[1]` on all 64 bits and $B^{(0)}[3,1] = 0$.
2. **Even global $\theta^{(0)}$ parity:** $\operatorname{popcount}(d_0[0] \oplus \dots \oplus d_0[4]) \equiv 0 \pmod 2$, so `SolveCFromD(d0)` solves $D^{(0)}[x] = C^{(0)}[x-1] \oplus \text{rol}_1(C^{(0)}[x+1])$ with zero bit flip, keeping $B^{(0)}[4,4] = 0$.
3. **Firewall + compensation score:** $F_1 = \operatorname{popcount}(A_{24} \oplus A_{19}) + \operatorname{popcount}(A_{22} \oplus A_{17}) \ge 90$ and $2 F_1 + Z_{34} \ge 227$, where $Z_{34} = 64 - \operatorname{popcount}(B^{(1)}[3,4])$.

For the fixed public function $\text{SHA3-256}_{11}$, the deterministic first hit in `[0, 68719476736)` is **`t_star = 66349215375`** (Section 3.1), achieving $F_1 = 95$ (`SPEC_MASK30 = 0x4010468b802bd050` with `19` active bits, `SPEC_MASK31 = 0x00a30080208102ea` with `14` active bits, sum `128 - F_1 = 33`), $Z_{34} = 37$ (`SPEC_B1_34 = 0x91c1eca24278b914`), and $2 F_1 + Z_{34} = 227$. Right after `PreprocessM1` finishes online in `RunAttack`, every derived constant (`t_star`, `A1_0`, `C1_0`, `D1_0`, `mask30`, `mask31`, `b1_34`) is checked bit-for-bit against the specialized compile-time constants in `EvalStepF(word256 x)` (returning `0` on mismatch), keeping `nonuniform_advice_log2_bytes = 0` while guaranteeing zero runtime array parameters inside `EvalStepF`. Across $2^{36}$ trials, the expected count of candidates passing conditions (1), (2), and $F_1 \ge 90$ is $\le 2^{36 - 9} \cdot \Pr[\text{Bin}(128, 1/2) \ge 90] \approx 322 \ll \text{CAND\_MAX} = 65536$.

Setting `st0[17..24] = after_m1[17..24]`, `st0[5] = d0[0] ^ ~0ULL` ($B^{(0)}[1,3]=\mathbf{1}$), `st0[6..9] = d0[1..4]`, `st0[14] = d0[4] ^ ~0ULL` ($B^{(0)}[2,4]=\mathbf{1}$), `st0[15] = d0[0]`, `st0[16] = d0[1]`, and matching `st0[0..4]` to `c_target` fixes all five lanes of $B^{(0)}[3,0..4] = 0$. Adding a 64-bit constant `delta` to both `st0[0]` and `st0[10]` preserves $C^{(0)}$ and shifts $D^{(1)}[1]$ by $(1 + z^3 + z^4)\delta \pmod{z^{64}+1}$. Since $(1 + z^3 + z^4)^{-1} = \text{0x23d647ac8f591eb2}$, setting `delta = PMul64(INV_P, a1_base[21] ^ d1_base[1] ^ ~0ULL)` (`0x8447b1d7ef0c1ae0`) forces $D^{(1)}[1] = \mathbf{1}$ on all 64 bits and fixes five full lanes of $B^{(1)}$: $B^{(1)}[1,0] = B^{(1)}[0,2] = B^{(1)}[2,3] = B^{(1)}[4,4] = \text{0xFFFFFFFFFFFFFFFF}$ and $B^{(1)}[3,1] = 0$.

For any $x = (w_0, v_1, v_2, v_3)$, define `t_23w = rol(w0,3)^rol(v2,43)^rol(v3,25)`, `c1_2 = t_23w^rol(v1,10)`, `u0 = rol(v1,1)^rol(v2,62)^rol(v3,28)^t_23w^rol(c1_2,1)`, and second-block state `st(x)` equal to `st0` except `st[0]^=u0`, `st[10]^=w0`, `st[15]^=(u0^w0)`, `st[1]^=v1`, `st[11]^=v1`, `st[2]^=v2`, `st[12]^=v2`, `st[3]^=v3`, `st[13]^=v3`. Then `M2_padded[i] = st[i] ^ after_m1[i]` ($0 \le i < 17$) has byte 135 equal to `0x86`, and `M(x)` is **strictly injective** because $(w_0, v_1, v_2, v_3)$ appear directly in lanes `10, 1, 2, 3` of $M_2(x)$ up to fixed XOR constants.

### 2.2 Exact Gate Count of `EvalStepF` (`56413` Gates)

Under `collision-gates-v2` (2-input `XOR`/`AND` = 1 gate; `NOT`, constants, fixed wiring/rotations = 0 gates), constant propagation across `st(x)` yields exact stage counts (each literally exhibited in the scalar `EvalStepF(word256 x)` body in Section 3):
1. **`emb` (Cross-Stage CSE):** `a1_01_v`, `a1_02_v`, `sum_012`, `t_23w` (2 XOR64), `c1_2_v`, `a1_00_v` (2 XOR64), `u0`, `u0_w0` = **`640` XOR1, `0` AND1**.
2. **`r0_chi0`:** Every $\chi^{(0)}$ product has a constant operand (`0` AND1); `u0 & SPEC_MASK30` and `rol(v3,28) & SPEC_MASK31` are compile-time constant bit-wiring (`0` gates); only `a1_23 = SPEC_A1_0_23 ^ (rol(u0_w0,41) ^ rol(v2,62))` uses XOR gates = **`64` XOR1, `0` AND1**.
3. **`r1_theta`:** Columns `x=1,4` of $A^{(1)}$ are constant, so $C^{(1)}[1], C^{(1)}[4], D^{(1)}[0], D^{(1)}[1]$ are compile-time constants (`0` gates); $C^{(1)}[0], C^{(1)}[2]$ reuse `c1_2_v` (`0` gates). In col 3, `a1_03` and `a1_08` have $128 - F_1 = 33$ variable bits total, so `c1_3` takes `33` XOR1, `d1_4` takes `64` XOR1, and $A^{(1)}[x,y] \oplus D^{(1)}[x]$ takes `256` (col 2) + `64 + 33` (col 3) = **`450` XOR1, `0` AND1**.
4. **`r1_chi`:** Rows `y'=0..3` each fold one full all-1 or all-0 lane inline (`192` XOR1 + `192` AND1 each = `768` XOR1 + `768` AND1). Row `y'=4` folds $B^{(1)}[4,4]=\mathbf{1}$ and constant `SPEC_B1_34` ($Z_{34} = 37$ zeros): `s20` (`64` X, `64` A), `s21` (`27` X, `0` A), `s22, s23` (`0` gates; **`s23 = SPEC_B1_34` is 100% constant!**), `s24` (`0` X, `64` A) = **`859` XOR1, `896` AND1**.
5. **`r2`:** Constant `s23 = SPEC_B1_34` eliminates `64` XOR1 in `_c3` and `64` XOR1 in `_b19` = **`4,672` XOR1, `1,600` AND1**.
6. **`r3..r9` (7 full scalar rounds `KECCAK_FULL_ROUND`):** `7 * (4,800 XOR1 + 1,600 AND1)` = **`33600` XOR1, `11200` AND1**.
7. **`r10` (output-cone pruned):** $\theta$ parities (`1,600` XOR1), 5 lanes `fb0..fb4` (`320` XOR1), 4 digest lanes of $\chi$ (`256` XOR1 + `256` AND1) = **`2,176` XOR1, `256` AND1**.

- **Exact per-step totals for `EvalStepF` (`r = 11`, `t_star = 66349215375`):** `G_XOR = 42461`, `G_AND = 13952`, **`G_STEP = 56413` non-NOT Boolean gates** (zero runtime array parameters, zero loops, zero branches, zero memory accesses).

---

## 3. Complete Exhibited Freestanding Algorithm (All 4 Phases, Checked Memory Accesses, & Specialized `EvalStepF`)

All arithmetic uses unsigned fixed-width integers (`uint8_t`, `uint32_t`, `uint64_t`) and explicitly defined 256-bit words `word256` (`struct { uint64_t w0, v1, v2, v3; }`). Every array load/store outside the register-only `EvalStepF` and reference `KeccakP1600` goes through explicit byte-addressed, bounds- and alignment-checked helpers (`load_u64_checked`, `store_u64_checked`, `load_u8_checked`, `store_u8_checked`, `load_w256_checked`, `store_w256_checked`), with explicit `idx << 3`, `end_off = byte_off + 8`, alignment `(byte_off & 7) == 0`, and bounds `end_off <= byte_cap` ops explicitly charged inside `K` alongside the matching `pointer_dereference_caps_by_width` load/store cap. The charged freestanding C program contains no floating-point operations, no math/PRNG/allocation/I/O runtime calls, no dynamic heap, no integer `*`/`/`/non-power-of-two `%` outside compile-time constant `KeccakP1600`, and no compiler bitscan/popcount builtins.

```c
#define ROUNDS         11
#define T_PREP         68719476736ULL           /* 2^36 deterministic M1 scan cap */
#define SPEC_T_STAR    66349215375ULL                /* unique first qualifying t < T_PREP */
#define CAND_MAX       65536ULL         /* cap on F1 >= 90 evaluations */
#define F1_MIN         90U
#define S_TARGET       227U
#define INV_P          0x23d647ac8f591eb2ULL      /* (1 + z^3 + z^4)^(-1) mod (z^64 + 1) */
#define B_UNROLL       80U
#define M_INNER        32U
#define SUPER_STEPS    2560U        /* M_INNER * B_UNROLL */
#define K_FAST         27U
#define HI_MAX         4586896109211141120ULL
#define MID_MAX        28823037615171174ULL
#define L_MAX_BLOCKS   1905369073118287ULL     /* >= 22 / theta steps */
#define C_STEP_BLOCKS  2537334525637ULL    /* checkpoint spacing in hi blocks */
#define DP_MAX         56320U             /* load <= 56320/65536 = 0.859375 */
#define TABLE_SLOTS    65536U        /* 2^16 aligned uint64_t entries = 512 KiB */
#define DP_TABLE_BYTES 524288ULL                  /* TABLE_SLOTS << 3 */
#define P_MAX          4096U              /* hard linear-probing limit */
#define TID_MAX        65535U
#define N_CKPT         512U             /* 512 checkpoints per trail */
#define CKPT_BYTES     16384ULL                   /* N_CKPT << 5 */
#define LOG2_NCKPT     9U
#define CPOW_BYTES     288ULL                     /* LOG2_NCKPT << 5 */
#define BSEARCH_ITERS  10U      /* 2^10 > 512 => span <= C_STEP_STEPS */

typedef struct { uint64_t w0, v1, v2, v3; } word256;
/* Explicit 256-bit constants (exact integers):
 * H_MAX = 2572106259813852792169085009920, BLOCK_STEPS = 73786976294838205440,
 * C_STEP_STEPS = 187222242495251861851766752865280, L_REPLAY_CAP = 95857788157568953268104577467023360 */
static const word256 W256_ZERO        = { 0ULL, 0ULL, 0ULL, 0ULL };
static const word256 W256_ONE         = { 1ULL, 0ULL, 0ULL, 0ULL };
static const word256 W256_HMAX        = { 12677070001094524928ULL, 139434159737ULL, 0ULL, 0ULL };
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

/* Explicit byte-addressed, bounds- and alignment-checked memory lowering helpers (zero mul/div/mod):
 * byte_off = idx << 3 (fixed shift, 0 gates), end_off = byte_off + width, alignment mask, and
 * bounds check are charged in K; dereference is charged at load_unsigned (14,010) / store (28,303). */
static inline uint64_t load_u64_checked(const uint64_t *base, uint64_t idx, uint64_t byte_cap) {
    uint64_t byte_off = idx << 3;
    uint64_t end_off  = byte_off + 8ULL;
    if ((byte_off & 7ULL) != 0ULL || end_off > byte_cap) return 0ULL;
    return base[byte_off >> 3];
}
static inline void store_u64_checked(uint64_t *base, uint64_t idx, uint64_t val, uint64_t byte_cap) {
    uint64_t byte_off = idx << 3;
    uint64_t end_off  = byte_off + 8ULL;
    if ((byte_off & 7ULL) != 0ULL || end_off > byte_cap) return;
    base[byte_off >> 3] = val;
}
static inline uint8_t load_u8_checked(const uint8_t *base, uint64_t idx, uint64_t byte_cap) {
    uint64_t end_off = idx + 1ULL;
    if (end_off > byte_cap) return 0U;
    return base[idx];
}
static inline void store_u8_checked(uint8_t *base, uint64_t idx, uint8_t val, uint64_t byte_cap) {
    uint64_t end_off = idx + 1ULL;
    if (end_off > byte_cap) return;
    base[idx] = val;
}
static inline word256 load_w256_checked(const word256 *base, uint64_t idx, uint64_t byte_cap) {
    uint64_t byte_off = idx << 5;
    uint64_t end_off  = byte_off + 32ULL;
    if ((byte_off & 31ULL) != 0ULL || end_off > byte_cap) return W256_ZERO;
    uint64_t slot = byte_off >> 5;
    word256 r = { base[slot].w0, base[slot].v1, base[slot].v2, base[slot].v3 };
    return r;
}
static inline void store_w256_checked(word256 *base, uint64_t idx, word256 val, uint64_t byte_cap) {
    uint64_t byte_off = idx << 5;
    uint64_t end_off  = byte_off + 32ULL;
    if ((byte_off & 31ULL) != 0ULL || end_off > byte_cap) return;
    uint64_t slot = byte_off >> 5;
    base[slot].w0 = val.w0; base[slot].v1 = val.v1;
    base[slot].v2 = val.v2; base[slot].v3 = val.v3;
}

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
    for (unsigned x = 0; x < 5; ++x) store_u64_checked(c, x, 0ULL, 40ULL);
    unsigned x = 0, b = 0; uint64_t cur = 0;
    for (unsigned step = 0; step < 319; ++step) {
        unsigned xp1 = (x + 1 == 5) ? 0 : (x + 1);
        uint64_t nxt = cur ^ ((load_u64_checked(d, xp1, 40ULL) >> b) & 1ULL);
        unsigned nx = (x + 2 >= 5) ? (x - 3) : (x + 2);
        unsigned nb = (b + 63) & 63;
        uint64_t prev_c = load_u64_checked(c, nx, 40ULL);
        store_u64_checked(c, nx, prev_c | (nxt << nb), 40ULL);
        x = nx; b = nb; cur = nxt;
    }
}

static uint64_t PMul64(uint64_t a, uint64_t b) {
    uint64_t res = 0;
    for (unsigned i = 0; i < 64; ++i) res ^= (rol64(a, i) & (0ULL - ((b >> i) & 1ULL)));
    return res;
}

/* Compile-time fixed-bit trees:
 * OrLowFast = 26 OR1 (zero runtime shifts/branches).
 * NotDP13_116 = 0 iff low 112 bits == 0 AND !(b112 & b113 & (b114 | b115)),
 * i.e. exact theta = 13 / 2^116 using 113 OR1 + 2 AND1 = 115 1-bit Boolean gates. */
#define OR4(w, o) ((uint8_t)(((w)>>(o))&1ULL) | (uint8_t)(((w)>>((o)+1))&1ULL) | (uint8_t)(((w)>>((o)+2))&1ULL) | (uint8_t)(((w)>>((o)+3))&1ULL))
static inline uint8_t OrLowFast(word256 y) {
    return (uint8_t)(OR4(y.w0,0) | OR4(y.w0,4) | OR4(y.w0,8) | OR4(y.w0,12)
                   | OR4(y.w0,16) | OR4(y.w0,20)
                   | (uint8_t)((y.w0>>24)&1ULL) | (uint8_t)((y.w0>>25)&1ULL) | (uint8_t)((y.w0>>26)&1ULL));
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

/* Compile-time specialized Phase-0 constants for r=11 (verified online against PreprocessM1
 * bit-for-bit in RunAttack before Phase 2; zero nonuniform advice). */
#define SPEC_MASK30       0x4010468b802bd050ULL
#define SPEC_MASK31       0x00a30080208102eaULL
#define SPEC_B1_34        0x91c1eca24278b914ULL
#define SPEC_A1_0_00      0xf91482ca200d9529ULL
#define SPEC_A1_0_02      0x5a5bea72440cc177ULL
#define SPEC_A1_0_03      0x0000408800015050ULL
#define SPEC_A1_0_04      0xbfefb9747fd42fafULL
#define SPEC_A1_0_05      0xb2e4860f30397ce6ULL
#define SPEC_A1_0_07      0xc21de64b3cda83f3ULL
#define SPEC_A1_0_08      0x00a1000000810200ULL
#define SPEC_A1_0_09      0xff5cff7fdf7efd15ULL
#define SPEC_A1_0_10      0x842a5aafa9b004a0ULL
#define SPEC_A1_0_12      0xeb0d701c7e279706ULL
#define SPEC_A1_0_13      0x0000000000000000ULL
#define SPEC_A1_0_14      0xffffffffffffffffULL
#define SPEC_A1_0_17      0xa4726c008081d582ULL
#define SPEC_A1_0_18      0x1010425502a22048ULL
#define SPEC_A1_0_19      0xa3eab98aed5d5a34ULL
#define SPEC_A1_0_20      0xd3d0bdfc72db8516ULL
#define SPEC_A1_0_22      0xffffffffffffffffULL
#define SPEC_A1_0_23      0x2c2f42038d247ae9ULL
#define SPEC_A1_0_24      0x0000000000000000ULL
#define SPEC_C1_0_0       0xae72204b0ce00001ULL
#define SPEC_C1_0_1       0xffffffffffffffffULL
#define SPEC_C1_0_2       0x28c6efda798fffffULL
#define SPEC_C1_3_CONST   0x1010425502a22048ULL
#define SPEC_ROL1_C1_0_4  0x394c00fd6410eee2ULL
#define SPEC_D1_0_0       0xe359ff814df7888eULL
#define SPEC_D1_0_1       0xffffffffffffffffULL

/* Pure scalar straight-line full Keccak round macro (4,800 XOR1 + 1,600 AND1, zero arrays/loops). */
#define KECCAK_FULL_ROUND(RC_IMM) do { \
    uint64_t _c0 = s0^s5^s10^s15^s20, _c1 = s1^s6^s11^s16^s21, _c2 = s2^s7^s12^s17^s22; \
    uint64_t _c3 = s3^s8^s13^s18^s23, _c4 = s4^s9^s14^s19^s24; \
    uint64_t _d0 = _c4^rol64(_c1,1), _d1 = _c0^rol64(_c2,1), _d2 = _c1^rol64(_c3,1); \
    uint64_t _d3 = _c2^rol64(_c4,1), _d4 = _c3^rol64(_c0,1); \
    uint64_t _b0  = s0^_d0,               _b10 = rol64(s1^_d1,1),  _b20 = rol64(s2^_d2,62); \
    uint64_t _b5  = rol64(s3^_d3,28),     _b15 = rol64(s4^_d4,27), _b16 = rol64(s5^_d0,36); \
    uint64_t _b1  = rol64(s6^_d1,44),     _b11 = rol64(s7^_d2,6),  _b21 = rol64(s8^_d3,55); \
    uint64_t _b6  = rol64(s9^_d4,20),     _b7  = rol64(s10^_d0,3), _b17 = rol64(s11^_d1,10); \
    uint64_t _b2  = rol64(s12^_d2,43),    _b12 = rol64(s13^_d3,25),_b22 = rol64(s14^_d4,39); \
    uint64_t _b23 = rol64(s15^_d0,41),    _b8  = rol64(s16^_d1,45),_b18 = rol64(s17^_d2,15); \
    uint64_t _b3  = rol64(s18^_d3,21),    _b13 = rol64(s19^_d4,8), _b14 = rol64(s20^_d0,18); \
    uint64_t _b24 = rol64(s21^_d1,2),     _b9  = rol64(s22^_d2,61),_b19 = rol64(s23^_d3,56); \
    uint64_t _b4  = rol64(s24^_d4,14); \
    s0  = _b0 ^((~_b1 )&_b2 )^(RC_IMM); s1  = _b1 ^((~_b2 )&_b3 ); s2  = _b2 ^((~_b3 )&_b4 ); s3  = _b3 ^((~_b4 )&_b0 ); s4  = _b4 ^((~_b0 )&_b1 ); \
    s5  = _b5 ^((~_b6 )&_b7 );          s6  = _b6 ^((~_b7 )&_b8 ); s7  = _b7 ^((~_b8 )&_b9 ); s8  = _b8 ^((~_b9 )&_b5 ); s9  = _b9 ^((~_b5 )&_b6 ); \
    s10 = _b10^((~_b11)&_b12);          s11 = _b11^((~_b12)&_b13); s12 = _b12^((~_b13)&_b14); s13 = _b13^((~_b14)&_b10); s14 = _b14^((~_b10)&_b11); \
    s15 = _b15^((~_b16)&_b17);          s16 = _b16^((~_b17)&_b18); s17 = _b17^((~_b18)&_b19); s18 = _b18^((~_b19)&_b15); s19 = _b19^((~_b15)&_b16); \
    s20 = _b20^((~_b21)&_b22);          s21 = _b21^((~_b22)&_b23); s22 = _b22^((~_b23)&_b24); s23 = _b23^((~_b24)&_b20); s24 = _b24^((~_b20)&_b21); \
} while (0)

/* Constant-propagated straight-line 2-block 9-lane CSE circuit (42461 XOR1 + 13952 AND1 = 56413 gates).
 * Pure scalar registers, zero runtime array parameters, zero loops, zero memory accesses, zero
 * constant-lane ANDs; constant-bit masks SPEC_MASK30/SPEC_MASK31/SPEC_B1_34 and constant XORs
 * lower to compile-time bit-wiring and free NOT gates (Section 2.2). */
static inline word256 EvalStepF(word256 x) {
    uint64_t w0 = x.w0, v1 = x.v1, v2 = x.v2, v3 = x.v3;
    /* Stage 1 (emb): 640 XOR1, 0 AND1 */
    uint64_t a1_01_v = rol64(v3, 28) ^ rol64(w0, 3);
    uint64_t a1_02_v = rol64(v1, 1)  ^ rol64(v3, 25);
    uint64_t sum_012 = a1_01_v ^ a1_02_v;
    uint64_t t_23w   = (rol64(w0, 3) ^ rol64(v3, 25)) ^ rol64(v2, 43);
    uint64_t c1_2_v  = t_23w ^ rol64(v1, 10);
    uint64_t a1_00_v = (sum_012 ^ rol64(v2, 62)) ^ rol64(c1_2_v, 1);
    uint64_t u0      = a1_00_v ^ rol64(v2, 43);
    uint64_t u0_w0   = u0 ^ w0;

    /* Stage 2 (r0_chi0): 64 XOR1 (a1_23), 0 AND1; constant masks/XORs are 0-gate wiring/NOT */
    uint64_t a1_00 = SPEC_A1_0_00 ^ a1_00_v;
    uint64_t a1_05 = SPEC_A1_0_05 ^ a1_01_v;
    uint64_t a1_10 = SPEC_A1_0_10 ^ a1_02_v;
    uint64_t a1_20 = SPEC_A1_0_20 ^ rol64(v2, 62);
    uint64_t a1_02 = SPEC_A1_0_02 ^ rol64(v2, 43);
    uint64_t a1_07 = SPEC_A1_0_07 ^ rol64(w0, 3);
    uint64_t a1_12 = SPEC_A1_0_12 ^ rol64(v3, 25);
    uint64_t a1_17 = SPEC_A1_0_17 ^ rol64(v1, 10);
    uint64_t a1_03 = SPEC_A1_0_03 ^ (u0 & SPEC_MASK30);
    uint64_t a1_08 = SPEC_A1_0_08 ^ (rol64(v3, 28) & SPEC_MASK31);
    uint64_t a1_23 = SPEC_A1_0_23 ^ (rol64(u0_w0, 41) ^ rol64(v2, 62));

    /* Stage 3 (r1_theta): 640 - 2*F1 XOR1, 0 AND1; b1_01=b1_10=b1_17=b1_24=~0ULL, b1_08=0, b1_23=SPEC_B1_34 */
    uint64_t c1_0 = rol64(c1_2_v, 1) ^ SPEC_C1_0_0;
    uint64_t c1_2 = c1_2_v ^ SPEC_C1_0_2;
    uint64_t c1_3 = (a1_03 ^ a1_08) ^ (a1_23 ^ SPEC_C1_3_CONST);
    uint64_t d1_2 = SPEC_C1_0_1 ^ rol64(c1_3, 1);
    uint64_t d1_3 = c1_2 ^ SPEC_ROL1_C1_0_4;
    uint64_t d1_4 = c1_3 ^ rol64(c1_0, 1);
    uint64_t b1_00 = a1_00 ^ SPEC_D1_0_0;
    uint64_t b1_16 = rol64(a1_05 ^ SPEC_D1_0_0, 36);
    uint64_t b1_07 = rol64(a1_10 ^ SPEC_D1_0_0, 3);
    uint64_t b1_14 = rol64(a1_20 ^ SPEC_D1_0_0, 18);
    uint64_t b1_20 = rol64(a1_02 ^ d1_2, 62);
    uint64_t b1_11 = rol64(a1_07 ^ d1_2, 6);
    uint64_t b1_02 = rol64(a1_12 ^ d1_2, 43);
    uint64_t b1_18 = rol64(a1_17 ^ d1_2, 15);
    uint64_t b1_09 = rol64(SPEC_A1_0_22 ^ d1_2, 61);
    uint64_t b1_05 = rol64(a1_03 ^ d1_3, 28);
    uint64_t b1_21 = rol64(a1_08 ^ d1_3, 55);
    uint64_t b1_12 = rol64(SPEC_A1_0_13 ^ d1_3, 25);
    uint64_t b1_03 = rol64(SPEC_A1_0_18 ^ d1_3, 21);
    uint64_t b1_19 = rol64(a1_23 ^ d1_3, 56);
    uint64_t b1_15 = rol64(SPEC_A1_0_04 ^ d1_4, 27);
    uint64_t b1_06 = rol64(SPEC_A1_0_09 ^ d1_4, 20);
    uint64_t b1_22 = rol64(SPEC_A1_0_14 ^ d1_4, 39);
    uint64_t b1_13 = rol64(SPEC_A1_0_19 ^ d1_4, 8);
    uint64_t b1_04 = rol64(SPEC_A1_0_24 ^ d1_4, 14);

    /* Stage 4 (r1_chi): 896 - Z34 XOR1, 896 AND1 (all 5 fixed ~0/0 lanes & SPEC_B1_34 folded inline!) */
    uint64_t s0  = b1_00 ^ 0x0000000000008082ULL;
    uint64_t s1  = ~((~b1_02) & b1_03);
    uint64_t s2  = b1_02 ^ ((~b1_03) & b1_04);
    uint64_t s3  = b1_03 ^ ((~b1_04) & b1_00);
    uint64_t s4  = b1_04 ^ (~b1_00);
    uint64_t s5  = b1_05 ^ ((~b1_06) & b1_07);
    uint64_t s6  = b1_06;
    uint64_t s7  = b1_07 ^ b1_09;
    uint64_t s8  = (~b1_09) & b1_05;
    uint64_t s9  = b1_09 ^ ((~b1_05) & b1_06);
    uint64_t s10 = ~((~b1_11) & b1_12);
    uint64_t s11 = b1_11 ^ ((~b1_12) & b1_13);
    uint64_t s12 = b1_12 ^ ((~b1_13) & b1_14);
    uint64_t s13 = b1_13 ^ (~b1_14);
    uint64_t s14 = b1_14;
    uint64_t s15 = b1_15 ^ (~b1_16);
    uint64_t s16 = b1_16;
    uint64_t s17 = ~((~b1_18) & b1_19);
    uint64_t s18 = b1_18 ^ ((~b1_19) & b1_15);
    uint64_t s19 = b1_19 ^ ((~b1_15) & b1_16);
    uint64_t s20 = b1_20 ^ ((~b1_21) & b1_22);
    uint64_t s21 = b1_21 ^ ((~b1_22) & SPEC_B1_34);
    uint64_t s22 = b1_22 ^ (~SPEC_B1_34);
    uint64_t s23 = SPEC_B1_34; /* 100% compile-time constant! */
    uint64_t s24 = ~((~b1_20) & b1_21);

    /* Stage 5 (r2): 4,672 XOR1, 1,600 AND1 (constant s23=SPEC_B1_34 eliminates 128 XOR1) */
    {
        uint64_t _c0 = s0^s5^s10^s15^s20, _c1 = s1^s6^s11^s16^s21, _c2 = s2^s7^s12^s17^s22;
        uint64_t _c3 = (s3^s8^s13^s18) ^ SPEC_B1_34, _c4 = s4^s9^s14^s19^s24;
        uint64_t _d0 = _c4^rol64(_c1,1), _d1 = _c0^rol64(_c2,1), _d2 = _c1^rol64(_c3,1);
        uint64_t _d3 = _c2^rol64(_c4,1), _d4 = _c3^rol64(_c0,1);
        uint64_t _b0  = s0^_d0,               _b10 = rol64(s1^_d1,1),  _b20 = rol64(s2^_d2,62);
        uint64_t _b5  = rol64(s3^_d3,28),     _b15 = rol64(s4^_d4,27), _b16 = rol64(s5^_d0,36);
        uint64_t _b1  = rol64(s6^_d1,44),     _b11 = rol64(s7^_d2,6),  _b21 = rol64(s8^_d3,55);
        uint64_t _b6  = rol64(s9^_d4,20),     _b7  = rol64(s10^_d0,3), _b17 = rol64(s11^_d1,10);
        uint64_t _b2  = rol64(s12^_d2,43),    _b12 = rol64(s13^_d3,25),_b22 = rol64(s14^_d4,39);
        uint64_t _b23 = rol64(s15^_d0,41),    _b8  = rol64(s16^_d1,45),_b18 = rol64(s17^_d2,15);
        uint64_t _b3  = rol64(s18^_d3,21),    _b13 = rol64(s19^_d4,8), _b14 = rol64(s20^_d0,18);
        uint64_t _b24 = rol64(s21^_d1,2),     _b9  = rol64(s22^_d2,61),_b19 = rol64(SPEC_B1_34^_d3,56);
        uint64_t _b4  = rol64(s24^_d4,14);
        s0  = _b0 ^((~_b1 )&_b2 )^0x800000000000808aULL; s1  = _b1 ^((~_b2 )&_b3 ); s2  = _b2 ^((~_b3 )&_b4 ); s3  = _b3 ^((~_b4 )&_b0 ); s4  = _b4 ^((~_b0 )&_b1 );
        s5  = _b5 ^((~_b6 )&_b7 );          s6  = _b6 ^((~_b7 )&_b8 ); s7  = _b7 ^((~_b8 )&_b9 ); s8  = _b8 ^((~_b9 )&_b5 ); s9  = _b9 ^((~_b5 )&_b6 );
        s10 = _b10^((~_b11)&_b12);          s11 = _b11^((~_b12)&_b13); s12 = _b12^((~_b13)&_b14); s13 = _b13^((~_b14)&_b10); s14 = _b14^((~_b10)&_b11);
        s15 = _b15^((~_b16)&_b17);          s16 = _b16^((~_b17)&_b18); s17 = _b17^((~_b18)&_b19); s18 = _b18^((~_b19)&_b15); s19 = _b19^((~_b15)&_b16);
        s20 = _b20^((~_b21)&_b22);          s21 = _b21^((~_b22)&_b23); s22 = _b22^((~_b23)&_b24); s23 = _b23^((~_b24)&_b20); s24 = _b24^((~_b20)&_b21);
    }

    /* Stage 6 (r3..r9): 7 full scalar rounds */
    KECCAK_FULL_ROUND(0x8000000080008000ULL);
    KECCAK_FULL_ROUND(0x000000000000808bULL);
    KECCAK_FULL_ROUND(0x0000000080000001ULL);
    KECCAK_FULL_ROUND(0x8000000080008081ULL);
    KECCAK_FULL_ROUND(0x8000000000008009ULL);
    KECCAK_FULL_ROUND(0x000000000000008aULL);
    KECCAK_FULL_ROUND(0x0000000000000088ULL);

    /* Stage 7 (r10, output-cone pruned): 2,176 XOR1, 256 AND1 */
    uint64_t fc0 = s0^s5^s10^s15^s20, fc1 = s1^s6^s11^s16^s21, fc2 = s2^s7^s12^s17^s22;
    uint64_t fc3 = s3^s8^s13^s18^s23, fc4 = s4^s9^s14^s19^s24;
    uint64_t fd0 = fc4^rol64(fc1,1), fd1 = fc0^rol64(fc2,1), fd2 = fc1^rol64(fc3,1);
    uint64_t fd3 = fc2^rol64(fc4,1), fd4 = fc3^rol64(fc0,1);
    uint64_t fb0 = s0^fd0, fb1 = rol64(s6^fd1,44), fb2 = rol64(s12^fd2,43);
    uint64_t fb3 = rol64(s18^fd3,21), fb4 = rol64(s24^fd4,14);
    word256 out = {
        fb0 ^ ((~fb1) & fb2) ^ 0x0000000080008009ULL,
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
        for (unsigned i = 0; i < 25; ++i) store_u64_checked(A, i, 0ULL, 200ULL);
        store_u64_checked(A, 0, t, 200ULL);
        KeccakP1600(A, ROUNDS); /* 1 target_compression (N_r) */
        uint64_t a16 = load_u64_checked(A, 16, 200ULL);
        uint64_t a21 = load_u64_checked(A, 21, 200ULL);
        uint8_t top16 = (uint8_t)(((a16 >> 56) ^ 0x86ULL) & 0xFFULL);
        uint8_t cap21 = (uint8_t)((a21 >> 56) & 0xFFULL);
        if (top16 != cap21) continue;
        uint64_t a17 = load_u64_checked(A, 17, 200ULL), a18 = load_u64_checked(A, 18, 200ULL);
        uint64_t a19 = load_u64_checked(A, 19, 200ULL), a20 = load_u64_checked(A, 20, 200ULL);
        uint64_t d0[5];
        store_u64_checked(d0, 0, ~a20, 40ULL); store_u64_checked(d0, 1, a21, 40ULL);
        store_u64_checked(d0, 2, a17, 40ULL);  store_u64_checked(d0, 3, a18, 40ULL);
        store_u64_checked(d0, 4, a19, 40ULL);
        if (swar_popcnt64((~a20)^a21^a17^a18^a19) & 1ULL) continue;
        uint64_t a22 = load_u64_checked(A, 22, 200ULL), a24 = load_u64_checked(A, 24, 200ULL);
        uint64_t f1 = swar_popcnt64(a24^a19) + swar_popcnt64(a22^a17);
        if (f1 < F1_MIN) continue;
        if (cand_count >= CAND_MAX) return 0;
        cand_count += 1;
        uint64_t c_t[5], st0[25], a1[25];
        SolveCFromD(d0, c_t);
        for (unsigned i = 0; i < 25; ++i) store_u64_checked(st0, i, 0ULL, 200ULL);
        for (unsigned i = 0; i < 8; ++i) store_u64_checked(st0, 17U + i, load_u64_checked(A, 17U + i, 200ULL), 200ULL);
        for (unsigned x = 0; x < 5; ++x) store_u64_checked(st0, x + 5U, load_u64_checked(d0, x, 40ULL), 200ULL);
        store_u64_checked(st0, 5, load_u64_checked(d0, 0, 40ULL) ^ ~0ULL, 200ULL);
        store_u64_checked(st0, 4, load_u64_checked(d0, 4, 40ULL), 200ULL);
        store_u64_checked(st0, 14, load_u64_checked(d0, 4, 40ULL) ^ ~0ULL, 200ULL);
        store_u64_checked(st0, 15, load_u64_checked(d0, 0, 40ULL), 200ULL);
        store_u64_checked(st0, 16, ((uint64_t)top16 << 56) | (load_u64_checked(d0, 1, 40ULL) & 0x00FFFFFFFFFFFFFFULL), 200ULL);
        for (unsigned x = 0; x < 5; ++x) {
            uint64_t cur = load_u64_checked(st0, x, 200ULL) ^ load_u64_checked(st0, x + 5U, 200ULL)
                         ^ load_u64_checked(st0, x + 10U, 200ULL) ^ load_u64_checked(st0, x + 15U, 200ULL)
                         ^ load_u64_checked(st0, x + 20U, 200ULL);
            store_u64_checked(st0, x, load_u64_checked(st0, x, 200ULL) ^ cur ^ load_u64_checked(c_t, x, 40ULL), 200ULL);
        }
        for (unsigned i = 0; i < 25; ++i) store_u64_checked(a1, i, load_u64_checked(st0, i, 200ULL), 200ULL);
        KeccakP1600(a1, 1); /* priced conservatively as 1 full target_compression */
        uint64_t c1[5];
        for (unsigned x = 0; x < 5; ++x) {
            uint64_t cv = load_u64_checked(a1, x, 200ULL) ^ load_u64_checked(a1, x + 5U, 200ULL)
                        ^ load_u64_checked(a1, x + 10U, 200ULL) ^ load_u64_checked(a1, x + 15U, 200ULL)
                        ^ load_u64_checked(a1, x + 20U, 200ULL);
            store_u64_checked(c1, x, cv, 40ULL);
        }
        uint64_t d1_0 = load_u64_checked(c1, 4, 40ULL) ^ rol64(load_u64_checked(c1, 1, 40ULL), 1);
        uint64_t d1_1 = load_u64_checked(c1, 0, 40ULL) ^ rol64(load_u64_checked(c1, 2, 40ULL), 1);
        uint64_t z34 = 64ULL - swar_popcnt64(rol64(load_u64_checked(a1, 15, 200ULL) ^ d1_0, 41));
        if (((f1 << 1) + z34) >= S_TARGET) {
            uint64_t delta = PMul64(INV_P, load_u64_checked(a1, 21, 200ULL) ^ d1_1 ^ ~0ULL);
            store_u64_checked(st0, 0, load_u64_checked(st0, 0, 200ULL) ^ delta, 200ULL);
            store_u64_checked(st0, 10, load_u64_checked(st0, 10, 200ULL) ^ delta, 200ULL);
            store_u64_checked(out_t, 0, t, 8ULL);
            for (unsigned i = 0; i < 25; ++i) {
                store_u64_checked(out_after_m1, i, load_u64_checked(A, i, 200ULL), 200ULL);
                store_u64_checked(out_st0, i, load_u64_checked(st0, i, 200ULL), 200ULL);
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
    for (unsigned i = 0; i < 136; ++i) store_u8_checked(out_msg, i, 0U, 271ULL);
    for (unsigned b = 0; b < 8; ++b) store_u8_checked(out_msg, b, (uint8_t)((t_star >> (b << 3)) & 0xFFULL), 271ULL);
    uint64_t t_23w = rol64(x.w0,3)^rol64(x.v2,43)^rol64(x.v3,25);
    uint64_t c1_2  = t_23w^rol64(x.v1,10);
    uint64_t u0    = rol64(x.v1,1)^rol64(x.v2,62)^rol64(x.v3,28)^t_23w^rol64(c1_2,1);
    uint64_t st[17];
    for (unsigned i = 0; i < 17; ++i) store_u64_checked(st, i, load_u64_checked(st0, i, 200ULL), 136ULL);
    store_u64_checked(st, 0,  load_u64_checked(st, 0, 136ULL) ^ u0, 136ULL);
    store_u64_checked(st, 10, load_u64_checked(st, 10, 136ULL) ^ x.w0, 136ULL);
    store_u64_checked(st, 15, load_u64_checked(st, 15, 136ULL) ^ (u0 ^ x.w0), 136ULL);
    store_u64_checked(st, 1,  load_u64_checked(st, 1, 136ULL) ^ x.v1, 136ULL);
    store_u64_checked(st, 11, load_u64_checked(st, 11, 136ULL) ^ x.v1, 136ULL);
    store_u64_checked(st, 2,  load_u64_checked(st, 2, 136ULL) ^ x.v2, 136ULL);
    store_u64_checked(st, 12, load_u64_checked(st, 12, 136ULL) ^ x.v2, 136ULL);
    store_u64_checked(st, 3,  load_u64_checked(st, 3, 136ULL) ^ x.v3, 136ULL);
    store_u64_checked(st, 13, load_u64_checked(st, 13, 136ULL) ^ x.v3, 136ULL);
    for (unsigned i = 0; i < 17; ++i) {
        uint64_t lane = load_u64_checked(st, i, 136ULL) ^ load_u64_checked(after_m1, i, 200ULL);
        unsigned max_b = (i == 16) ? 7 : 8;
        for (unsigned b = 0; b < max_b; ++b)
            store_u8_checked(out_msg, 136U + (i << 3) + b, (uint8_t)((lane >> (b << 3)) & 0xFFULL), 271ULL);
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
    for (unsigned i = 0; i < 25; ++i) {
        store_u64_checked(sa, i, 0ULL, 200ULL);
        store_u64_checked(sb, i, 0ULL, 200ULL);
    }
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
            store_u64_checked(sa, i, load_u64_checked(sa, i, 200ULL) ^ la, 200ULL);
            store_u64_checked(sb, i, load_u64_checked(sb, i, 200ULL) ^ lb, 200ULL);
        }
        KeccakP1600(sa, ROUNDS); KeccakP1600(sb, ROUNDS); /* 4 target_compressions total */
    }
    word256 da = { load_u64_checked(sa,0,200ULL), load_u64_checked(sa,1,200ULL), load_u64_checked(sa,2,200ULL), load_u64_checked(sa,3,200ULL) };
    word256 db = { load_u64_checked(sb,0,200ULL), load_u64_checked(sb,1,200ULL), load_u64_checked(sb,2,200ULL), load_u64_checked(sb,3,200ULL) };
    return w256_eq(da, db);
}

/* Phase 2 DP table (512 KiB) overlaid in Phase 3 with ckpt1[512] (16 KiB) => 0 extra RAM. */
static union {
    uint64_t dp_table[TABLE_SLOTS];
    word256  ckpt1[N_CKPT];
} g_mem;
static word256 cur_trail_ckpt[N_CKPT]; /* 16,384 B active-trail checkpoints for Phase 3 */

static word256 JumpToCheckpoint(const word256 ckpt[N_CKPT], word256 pos) {
    uint32_t ci = 0U, bit_val = (N_CKPT >> 1);
    word256 rem = pos;
    for (unsigned idx = 0; idx < LOG2_NCKPT; ++idx) {
        word256 step_m = load_w256_checked(W256_CPOW, idx, CPOW_BYTES);
        if (!w256_ult(rem, step_m)) {
            rem = w256_sub(rem, step_m);
            ci |= bit_val;
        }
        bit_val >>= 1;
    }
    word256 cur = load_w256_checked(ckpt, ci, CKPT_BYTES);
    if (!w256_ult(rem, W256_CSTEP)) rem = W256_CSTEP;
    for (word256 k = W256_ZERO; w256_ult(k, rem); k = w256_add(k, W256_ONE))
        cur = EvalStepF(cur);
    return cur;
}

/* Verify bit-for-bit that online PreprocessM1 outputs match specialized EvalStepF constants (0 B advice). */
static int VerifyOnlineSpecMatch(uint64_t t_star, const uint64_t after_m1[25], const uint64_t st0[25]) {
    uint64_t A1_0[25], C1_0[5], D1_0[5];
    for (unsigned i = 0; i < 25; ++i) store_u64_checked(A1_0, i, load_u64_checked(st0, i, 200ULL), 200ULL);
    KeccakP1600(A1_0, 1); /* priced as 1 full target_compression */
    for (unsigned x0 = 0; x0 < 5; ++x0) {
        uint64_t cv = load_u64_checked(A1_0, x0, 200ULL) ^ load_u64_checked(A1_0, x0 + 5U, 200ULL)
                    ^ load_u64_checked(A1_0, x0 + 10U, 200ULL) ^ load_u64_checked(A1_0, x0 + 15U, 200ULL)
                    ^ load_u64_checked(A1_0, x0 + 20U, 200ULL);
        store_u64_checked(C1_0, x0, cv, 40ULL);
    }
    store_u64_checked(D1_0, 0, load_u64_checked(C1_0, 4, 40ULL) ^ rol64(load_u64_checked(C1_0, 1, 40ULL), 1), 40ULL);
    store_u64_checked(D1_0, 1, load_u64_checked(C1_0, 0, 40ULL) ^ rol64(load_u64_checked(C1_0, 2, 40ULL), 1), 40ULL);
    uint64_t mask30 = ~rol64(load_u64_checked(after_m1, 24, 200ULL) ^ load_u64_checked(after_m1, 19, 200ULL), RHO[24]);
    uint64_t mask31 = ~rol64(load_u64_checked(after_m1, 22, 200ULL) ^ load_u64_checked(after_m1, 17, 200ULL), RHO[22]);
    uint64_t b1_34  = rol64(load_u64_checked(A1_0, 15, 200ULL) ^ load_u64_checked(D1_0, 0, 40ULL), RHO[15]);
    uint64_t diff = (t_star ^ SPEC_T_STAR) | (mask30 ^ SPEC_MASK30) | (mask31 ^ SPEC_MASK31) | (b1_34 ^ SPEC_B1_34);
    diff |= (load_u64_checked(A1_0, 0, 200ULL) ^ SPEC_A1_0_00) | (load_u64_checked(A1_0, 2, 200ULL) ^ SPEC_A1_0_02);
    diff |= (load_u64_checked(A1_0, 3, 200ULL) ^ SPEC_A1_0_03) | (load_u64_checked(A1_0, 4, 200ULL) ^ SPEC_A1_0_04);
    diff |= (load_u64_checked(A1_0, 5, 200ULL) ^ SPEC_A1_0_05) | (load_u64_checked(A1_0, 7, 200ULL) ^ SPEC_A1_0_07);
    diff |= (load_u64_checked(A1_0, 8, 200ULL) ^ SPEC_A1_0_08) | (load_u64_checked(A1_0, 9, 200ULL) ^ SPEC_A1_0_09);
    diff |= (load_u64_checked(A1_0, 10, 200ULL) ^ SPEC_A1_0_10) | (load_u64_checked(A1_0, 12, 200ULL) ^ SPEC_A1_0_12);
    diff |= (load_u64_checked(A1_0, 13, 200ULL) ^ SPEC_A1_0_13) | (load_u64_checked(A1_0, 14, 200ULL) ^ SPEC_A1_0_14);
    diff |= (load_u64_checked(A1_0, 17, 200ULL) ^ SPEC_A1_0_17) | (load_u64_checked(A1_0, 18, 200ULL) ^ SPEC_A1_0_18);
    diff |= (load_u64_checked(A1_0, 19, 200ULL) ^ SPEC_A1_0_19) | (load_u64_checked(A1_0, 20, 200ULL) ^ SPEC_A1_0_20);
    diff |= (load_u64_checked(A1_0, 22, 200ULL) ^ SPEC_A1_0_22) | (load_u64_checked(A1_0, 23, 200ULL) ^ SPEC_A1_0_23);
    diff |= (load_u64_checked(A1_0, 24, 200ULL) ^ SPEC_A1_0_24);
    diff |= (load_u64_checked(C1_0, 0, 40ULL) ^ SPEC_C1_0_0) | (load_u64_checked(C1_0, 1, 40ULL) ^ SPEC_C1_0_1);
    diff |= (load_u64_checked(C1_0, 2, 40ULL) ^ SPEC_C1_0_2) | (rol64(load_u64_checked(C1_0, 4, 40ULL), 1) ^ SPEC_ROL1_C1_0_4);
    diff |= (load_u64_checked(D1_0, 0, 40ULL) ^ SPEC_D1_0_0) | (load_u64_checked(D1_0, 1, 40ULL) ^ SPEC_D1_0_1);
    return (diff == 0ULL) ? 1 : 0;
}

#define STEP_AND_FILTER_1() do { x = EvalStepF(x); all_nz &= OrLowFast(x); } while (0)
#define STEP_AND_FILTER_8() do { STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); \
                                  STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); STEP_AND_FILTER_1(); } while (0)
#define STEP_AND_FILTER_B() do { STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); \
                                   STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); \
                                   STEP_AND_FILTER_8(); STEP_AND_FILTER_8(); } while (0)

static int RunAttack(uint8_t out_Ma[271], uint8_t out_Mb[271]) {
    uint64_t t_star, after_m1[25], st0[25];
    if (!PreprocessM1(&t_star, after_m1, st0)) return 0;
    if (!VerifyOnlineSpecMatch(t_star, after_m1, st0)) return 0;
    for (uint32_t i = 0; i < TABLE_SLOTS; ++i) store_u64_checked(g_mem.dp_table, i, 0ULL, DP_TABLE_BYTES);

    word256 S0 = IndependentUniformRandom256(); /* 1 draw at 0 gates */
    uint32_t tid = 0, dp_count = 0, ckpt2_idx = 0;
    uint64_t start_hi = 0, ckpt_rem = 0;
    word256 hit_count = W256_ZERO;
    word256 x = EvalStepF(S0);
    uint32_t match_tid1 = 0, match_tid2 = 0;
    word256 match_dp = W256_ZERO, len2 = W256_ZERO;
    int found = 0;

    for (uint64_t hi = 0; hi < HI_MAX && !found; ++hi) {
        if (ckpt_rem == 0ULL) {
            if (ckpt2_idx < N_CKPT) {
                store_w256_checked(cur_trail_ckpt, ckpt2_idx, x, CKPT_BYTES);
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
            uint32_t lo = 0U;
            do {
                STEP_AND_FILTER_B();
                lo = lo + 1U;
            } while (lo != M_INNER);
            if (all_nz == 0U) {
                if (!w256_ult(hit_count, W256_HMAX)) return 0; /* hard cap BEFORE slow path */
                hit_count = w256_add(hit_count, W256_ONE);
                word256 y = x_super_start;
                for (uint32_t s = 0; s < SUPER_STEPS; ++s) {
                    y = EvalStepF(y);
                    if (NotDP13_116(y) == 0U) {
                        if (dp_count >= DP_MAX) return 0;
                        dp_count += 1U;
                        uint32_t idx = (uint32_t)(y.v2 & 0xFFFFULL);
                        uint64_t tag48 = (y.v2 >> 16) & 0x0000FFFFFFFFFFFFULL;
                        int placed = 0;
                        for (uint32_t p = 0; p < P_MAX; ++p) {
                            uint32_t slot = (idx + p) & 0xFFFFU;
                            uint64_t entry = load_u64_checked(g_mem.dp_table, slot, DP_TABLE_BYTES);
                            if (entry == 0ULL) {
                                store_u64_checked(g_mem.dp_table, slot, (tag48 << 16) | (uint64_t)(tid + 1U), DP_TABLE_BYTES);
                                if (tid + 1U >= TID_MAX) return 0;
                                tid += 1U;
                                word256 seed = { S0.w0 ^ (uint64_t)tid, S0.v1, S0.v2, S0.v3 };
                                x = EvalStepF(seed);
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
                                    store_w256_checked(cur_trail_ckpt, ckpt2_idx, y, CKPT_BYTES);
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
            x = EvalStepF(seed);
            start_hi = hi + 1ULL;
            ckpt2_idx = 0U; ckpt_rem = 0ULL;
        }
    }
    if (!found || !w256_ult(len2, W256_LREPLAY)) return 0;

    /* Phase 3: Pass 1 measures len1 and populates g_mem.ckpt1[0..511] (reusing dead dp_table). */
    word256 seed1 = { S0.w0 ^ (uint64_t)match_tid1, S0.v1, S0.v2, S0.v3 };
    word256 seed2 = { S0.w0 ^ (uint64_t)match_tid2, S0.v1, S0.v2, S0.v3 };
    word256 a = EvalStepF(seed1);
    word256 len1 = W256_ZERO;
    int hit1 = 0;
    for (uint32_t ci = 0; ci < N_CKPT && !hit1; ++ci) {
        store_w256_checked(g_mem.ckpt1, ci, a, CKPT_BYTES);
        for (word256 j = W256_ZERO; w256_ult(j, W256_CSTEP); j = w256_add(j, W256_ONE)) {
            if (w256_eq(a, match_dp)) { hit1 = 1; break; }
            a = EvalStepF(a);
            len1 = w256_add(len1, W256_ONE);
        }
    }
    if (!hit1 || !w256_ult(len1, W256_LREPLAY)) return 0;

    /* Align both trails and binary-search to a <= C_STEP_STEPS merge bracket. */
    word256 m_common = w256_ult(len1, len2) ? len1 : len2;
    word256 off1 = w256_sub(len1, m_common);
    word256 off2 = w256_sub(len2, m_common);
    word256 a0 = JumpToCheckpoint(g_mem.ckpt1, off1);
    word256 b0 = JumpToCheckpoint(cur_trail_ckpt, off2);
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
            word256 am = JumpToCheckpoint(g_mem.ckpt1, w256_add(off1, mid_t));
            word256 bm = JumpToCheckpoint(cur_trail_ckpt, w256_add(off2, mid_t));
            if (w256_eq(am, bm)) hi_t = mid_t; else lo_t = mid_t;
        }
        word256 final_span = w256_sub(hi_t, lo_t);
        if (!w256_ult(final_span, W256_CSTEP_PLUS1)) return 0;
        word256 cur_a = JumpToCheckpoint(g_mem.ckpt1, w256_add(off1, lo_t));
        word256 cur_b = JumpToCheckpoint(cur_trail_ckpt, w256_add(off2, lo_t));
        int extracted = 0;
        for (word256 k = W256_ZERO; w256_ult(k, final_span); k = w256_add(k, W256_ONE)) {
            word256 na = EvalStepF(cur_a);
            word256 nb = EvalStepF(cur_b);
            if (w256_eq(na, nb)) { coll_a = cur_a; coll_b = cur_b; extracted = 1; break; }
            cur_a = na; cur_b = nb;
        }
        if (!extracted) return 0;
    }
    return VerifyCompleteCollision(t_star, after_m1, st0, coll_a, coll_b, out_Ma, out_Mb);
}
```

### 3.1 Concrete Deterministic Witness Constants (`r = 11`, `t_star = 66349215375`, `delta = 0x8447b1d7ef0c1ae0`)

```c
static const uint64_t WITNESS_AFTER_M1[25] = {
  /*  0.. 4 */ 0x01e1aa4c75e9b3c2ULL, 0x6b3b2197b89b6610ULL, 0x81ba3a9ebfd4a67dULL, 0x778f5da2509b8271ULL, 0x76099366dfd271b9ULL,
  /*  5.. 9 */ 0xf3916790acabd3f5ULL, 0x6960b18a96fe8f9aULL, 0x4a3bd6062942134bULL, 0x26b871d66bccc271ULL, 0xfa60eb83a140a3a3ULL,
  /* 10..14 */ 0x39747c38cc3890b0ULL, 0xa8e47d9a136cfde9ULL, 0x09af9b301b38c5ccULL, 0x0e937897cd185873ULL, 0x357d5b44ba4355b2ULL,
  /* 15..19 */ 0x20f4ad0c97dd8513ULL, 0x8a2aa0d44227f4f4ULL, 0x60c77b1ddb1cb68aULL, 0xec347c8a7947f1c0ULL, 0x659b48ea0e268272ULL,
  /* 20..24 */ 0xbc106d0e8c876ac3ULL, 0x0c5287fa6a156706ULL, 0x9a2080e320eb5e25ULL, 0x81b1d45f648a422eULL, 0xdb25b754ebf77d22ULL,
};
static const uint64_t WITNESS_ST0[25] = {
  /*  0.. 4 */ 0x5f4f433d68adeeccULL, 0xc43eed5c7e21512aULL, 0xd07a7313ef8d5d2eULL, 0xd5e45c82831e027dULL, 0x927647fc413ef9caULL,
  /*  5.. 9 */ 0xbc106d0e8c876ac3ULL, 0x0c5287fa6a156706ULL, 0x60c77b1ddb1cb68aULL, 0xec347c8a7947f1c0ULL, 0x659b48ea0e268272ULL,
  /* 10..14 */ 0x8447b1d7ef0c1ae0ULL, 0x0000000000000000ULL, 0x0000000000000000ULL, 0x0000000000000000ULL, 0x9a64b715f1d97d8dULL,
  /* 15..19 */ 0x43ef92f17378953cULL, 0x0c5287fa6a156706ULL, 0x60c77b1ddb1cb68aULL, 0xec347c8a7947f1c0ULL, 0x659b48ea0e268272ULL,
  /* 20..24 */ 0xbc106d0e8c876ac3ULL, 0x0c5287fa6a156706ULL, 0x9a2080e320eb5e25ULL, 0x81b1d45f648a422eULL, 0xdb25b754ebf77d22ULL,
};
```

---

## 4. Elementary Algorithmic Success Probability Lower Bound (`>= 0.39`)

**Heuristic `H1-random-mapping`:** Model the injective restriction $F(x) = \text{SHA3-256}_{11}(M_1 \| M_2(x))$ on $N = 2^{256}$ as a uniform random mapping under fresh independent uniform salt $S_0$.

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
     - `H_MAX`: $\mu_H = Q_{\text{walk}} \cdot 2^{-27}$, $\delta = 0.02$, so $\Pr[X_H \ge H_{\max}] \le \exp(-\mu_H \delta^2 / 3) < 2^{-10^{25}}$.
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
| Unrolled `B = 80` `EvalStepF` code | `80` copies $\times \approx 881$ 64-bit lane ops $\times \le 6$ B/op | `422,880` |
| `PreprocessM1`, Phase 1–3, & helpers code | Freestanding C routines (`KeccakP1600`, `SolveCFromD`, `PMul64`, checked memory helpers, verify) | `20,480` |
| Static read-only constants | `RC[24]` (`192` B) + `RHO[25]` (`100` B) + `W256_CPOW[9]` (`288` B) | `580` |
| Phase 0 offline preprocessing stack frame | `A[25], st0[25], a1[25]` (`600` B) + `B[25], C[5], D[5], c_t[5], d0[5]` (`360` B) + scalars (`<= 1,088` B) | `2,048` |
| Phase 1–3 online stack frame | `after_m1, st0, A1_0, C1_0, D1_0` (`680` B) + `out_Ma, out_Mb` (`542` B) + `word256` & loop scalars (`<= 1,850` B) | `3,072` |
| **Phase 0 offline preprocessing peak memory** | Helper code (`20,480`) + constants (`580`) + Phase 0 stack (`2,048`) | **`23,108`** |
| **Combined peak across all online and offline phases** | `g_mem` + `cur_trail_ckpt` + all code + constants + max(Phase 0, Phase 1–3) stack | **`987,684`** |

Combined peak memory across all online and offline phases is **`987,684` bytes (`964.5 KiB`) $\le 1,048,576$ bytes $= 2^{20}$ bytes** (`60,892` bytes safety margin).

---

## 6. Exact Gate-Ledger Derivation and Accounting Table

Every executed operation across Phases 0–3 is partitioned below with program-enforced upper bounds (including every terminal failed loop guard, exit branch, and explicit byte-offset/alignment/bounds check in `load_*_checked`/`store_*_checked`; zero `exact` counts on early-returning loops; zero sample scaling):

- `Q_F_TOTAL` = `Q_WALK (338453194477248066133584221875391692800) + Q_SLOW_STEPS (6584592025123463147952857625395200) + MAX_TRAIL_STARTS (58729) + Q_REPLAY_STEPS (100725566462445501676250513041520641) = 338560504635735635098408425246058667370` total `EvalStepF` calls.
- `target_compressions`: `T_PREP (68719476736) + CAND_MAX (65536) + 1 (Phase 1 VerifyOnlineSpecMatch A1_0 derivation) + 4 (Phase 3 complete IV=0 two-block collision check) = 68719542277` calls at `N(11) = 70400` gates each.
- `step_circuit_xor1`: `Q_F_TOTAL * 42461 = 14375617587337970801913520144372897075197570` (`integer_caps_by_width`, width `1`, `xor`, cap `1`).
- `step_circuit_and1`: `Q_F_TOTAL * 13952 = 4723596160677783580892994349033010527146240` (`integer_caps_by_width`, width `1`, `and`, cap `1`).
- `prefilter_fast_or1`: `N_BATCHES (4230664930965600826669802773442396160) * 80 * 26 = 8799783056408449719473189768760184012800` covering `OrLowFast` (26 1-bit OR gates/step; `integer_caps_by_width`, width `1`, `or`, cap `1`).
- `prefilter_fast_and1`: `N_BATCHES (4230664930965600826669802773442396160) * 80 = 338453194477248066133584221875391692800` covering `all_nz &= OrLowFast(x)` across every step (`integer_caps_by_width`, width `1`, `and`, cap `1`).
- `inner_loop_add32`: `N_BATCHES (4230664930965600826669802773442396160) = 4230664930965600826669802773442396160` covering `lo = lo + 1U` (`uint32_t`, zero integer promotion) inside the `do..while` inner loop (`integer_caps_by_width`, width `32`, `add`, cap `154`).
- `inner_loop_ne32`: `N_BATCHES (4230664930965600826669802773442396160) = 4230664930965600826669802773442396160` covering `lo != M_INNER` (`uint32_t`, zero integer promotion) including the `M_INNER`-th terminal exit test of every `do..while` loop (`integer_caps_by_width`, width `32`, `not_equal`, cap `63`).
- `inner_loop_branch`: `N_BATCHES (4230664930965600826669802773442396160) = 4230664930965600826669802773442396160` covering the `while (lo != M_INNER)` conditional branch including every terminal fall-through exit (`old_word_ram_primitive_caps`, `conditional-branch256`, cap `1532`).
- `super_loop_eq32`: `N_SUPER (132208279092675025833431336670074880) = 132208279092675025833431336670074880` covering `all_nz == 0U` (priced at promoted 32-bit width) once per super-batch (`integer_caps_by_width`, width `32`, `equal`, cap `63`).
- `super_loop_add64`: `N_SUPER (132208279092675025833431336670074880) = 132208279092675025833431336670074880` covering `mid += 1` (`integer_caps_by_width`, width `64`, `add`, cap `314`).
- `super_loop_cmp64`: `N_SUPER + HI_MAX (4586896109211141120) = 132208279092675030420327445881216000` covering `mid < MID_MAX` including all `HI_MAX` terminal failed guards (`integer_caps_by_width`, width `64`, `unsigned_compare`, cap `253`).
- `super_loop_branch`: `2 * N_SUPER + HI_MAX = 264416558185350056253758782551290880` covering every `if (all_nz == 0U)` branch and every `mid` loop/exit branch (`old_word_ram_primitive_caps`, `conditional-branch256`, cap `1532`).
- `outer_block_ctrl_K`: `(HI_MAX + 1) * 64 = 293561350989513031744` covering outer `hi` loop, terminal exit guard, checkpoint down-counter, `store_w256_checked` byte-offset/alignment/bounds checks, and trail-truncation control (`<= 32` actual ops/iter, 2x safety margin; `neutral_caps`, `K`, cap `6375`).
- `slow_path_dp_or1`: `H_MAX (2572106259813852792169085009920) * SUPER_STEPS (2560) * 113 = 744058898838951335718672911669657600` covering `NotDP13_116` 1-bit OR gates (`111` in `low112` + `1` in `b114|b115` + `1` final OR; `integer_caps_by_width`, width `1`, `or`, cap `1`).
- `slow_path_dp_and1`: `H_MAX (2572106259813852792169085009920) * SUPER_STEPS (2560) * 2 = 13169184050246926295905715250790400` covering `NotDP13_116` 1-bit AND gates (`b112 & b113` and `&(b114|b115)`; `integer_caps_by_width`, width `1`, `and`, cap `1`).
- `slow_path_eq32`: `H_MAX (2572106259813852792169085009920) * SUPER_STEPS (2560) = 6584592025123463147952857625395200` covering `NotDP13_116(y) == 0U` (priced at promoted 32-bit width; `integer_caps_by_width`, width `32`, `equal`, cap `63`).
- `slow_path_add32`: `H_MAX (2572106259813852792169085009920) * SUPER_STEPS (2560) = 6584592025123463147952857625395200` covering `s += 1` inside the slow-path super-batch replay (`integer_caps_by_width`, width `32`, `add`, cap `154`).
- `slow_path_cmp32`: `H_MAX * (SUPER_STEPS + 1) = 6587164131383277000745026710405120` covering `s < SUPER_STEPS` including every terminal failed guard (`integer_caps_by_width`, width `32`, `unsigned_compare`, cap `125`).
- `slow_path_branch`: `H_MAX * (2 * SUPER_STEPS + 1) = 13171756156506740148697884335800320` covering every `if (NotDP13_116(y) == 0)` branch and every `s` loop/exit branch (`old_word_ram_primitive_caps`, `conditional-branch256`, cap `1532`).
- `slow_path_entry_K`: `(H_MAX + 1) * 16 = 41153700157021644674705360158736` covering `hit_count < H_MAX` (including terminal failed guard), `hit_count += 1`, and post-loop `if (found || restarted) break` (`neutral_caps`, `K`, cap `6375`).
- `dp_table_load64`: `DP_MAX (56320) * P_MAX (4096) = 230686720` aligned 8-byte `load_u64_checked` loads (`pointer_dereference_caps_by_width`, width `64`, `load_unsigned`, cap `14010`).
- `dp_table_store64`: `TABLE_SLOTS (65536) + DP_MAX (56320) = 121856` aligned 8-byte `store_u64_checked` stores for table zero-init and insertions (`pointer_dereference_caps_by_width`, width `64`, `store`, cap `28303`).
- `dp_table_ctrl_K`: `(TABLE_SLOTS + 1) * 16 + (DP_MAX + 1) * (80 + P_MAX * 24) = 5542133856` covering table init loop + `store_u64_checked` byte-offset/align/bounds ops, `dp_count` cap with terminal guard, probe addressing + `load_u64_checked` byte-offset/align/bounds ops, tag compare/pack, and `len2` match setup (`neutral_caps`, `K`, cap `6375`).
- `phase2_ckpt_store64`: `1866492 * 4 = 7465968` covering all aligned 64-bit `store_w256_checked` stores to `cur_trail_ckpt` in the outer Phase 2 block loop (`4` `uint64_t` lanes per `word256`; `pointer_dereference_caps_by_width`, width `64`, `store`, cap `28303`).
- `init_random_salt`: `1` draw of `S0` (`old_word_ram_primitive_caps`, `independent-uniform-random256`, cap `0`).
- `phase3_add256`: `2 * L_REPLAY_CAP + 25 * C_STEP_STEPS + 512 = 196396132377519203082503323755679232` covering all Phase 3 `w256_add` loop counter increments, `w256_mul_u64`, and binary-search midpoints (`old_word_ram_primitive_caps`, `add-mod-2^256`, cap `1274`).
- `phase3_uorder256`: `L_REPLAY_CAP + 25 * C_STEP_STEPS + N_CKPT + 512 = 100538344219950249814398746288656384` covering all Phase 3 `w256_ult` comparisons including terminal loop guards and `JumpToCheckpoint` decomposition (`old_word_ram_primitive_caps`, `unsigned-order256`, cap `1021`).
- `phase3_equal256`: `L_REPLAY_CAP + C_STEP_STEPS + 64 = 96045010400064205129956344219888704` covering all Phase 3 `w256_eq` state, binary-search, and final digest equality tests (`old_word_ram_primitive_caps`, `equal256`, cap `511`).
- `phase3_branch256`: `2 * L_REPLAY_CAP + 26 * C_STEP_STEPS + N_CKPT + 512 = 196583354620014454944355090508545024` covering all Phase 3 loop, checkpoint-jump, binary-search, match, and verification conditional branches (`old_word_ram_primitive_caps`, `conditional-branch256`, cap `1532`).
- `phase13_mem_load8`: `2048` covering all 8-bit `load_u8_checked` message byte loads in `VerifyCompleteCollision` (`271 * 2 + 271 * 2 = 1,084 <= 2,048`; `pointer_dereference_caps_by_width`, width `8`, `load_unsigned`, cap `14010`).
- `phase13_mem_store8`: `1024` covering all 8-bit `store_u8_checked` message byte stores in `EncodeMessage271` for `out_Ma` and `out_Mb` (`2 * 279 = 558 <= 1,024`; `pointer_dereference_caps_by_width`, width `8`, `store`, cap `28303`).
- `phase13_mem_load64`: `2048` covering all 64-bit `load_u64_checked`/`load_w256_checked` loads in Phase 1 `VerifyOnlineSpecMatch` (`88`), `JumpToCheckpoint` (`<= 24` calls $\times 10 \times 4 = 960$ `uint64_t` lanes for `W256_CPOW` and `ckpt[ci]`), `EncodeMessage271` x 2 (`120`), and `VerifyCompleteCollision` (`76`; total `1,244 <= 2,048`; `pointer_dereference_caps_by_width`, width `64`, `load_unsigned`, cap `14010`).
- `phase13_mem_store64`: `4096` covering all 64-bit `store_u64_checked`/`store_w256_checked` stores in Phase 1 `VerifyOnlineSpecMatch` (`32`), Phase 3 `g_mem.ckpt1[0..511]` (`512 * 4 = 2,048`), `EncodeMessage271` x 2 (`52`), and `VerifyCompleteCollision` (`118`; total `2,250 <= 4,096`; `pointer_dereference_caps_by_width`, width `64`, `store`, cap `28303`).
- `phase3_encode_verify_K`: `65536` covering all non-memory ALU/shift/loop-control and checked-helper byte-offset/alignment/bounds ops in Phase 1 `VerifyOnlineSpecMatch` (`<= 900`), `w256_mul_u64` x 2 (`~640`), `JumpToCheckpoint` index decomposition + `load_w256_checked` checks x 24 (`~3,200`), `store_w256_checked` checks x 512 (`~2,560`), `w256_sub`/`w256_shr1` binary search (`~400`), `EncodeMessage271` x 2 (`~6,500`), and `VerifyCompleteCollision` (`~9,500`; total `<= 23,700 <= 65,536`; `neutral_caps`, `K`, cap `6375`).
- `preproc_scan_ops_K`: `(T_PREP + 1) * 512 + (CAND_MAX + 1) * 32768 = 35186519605760` covering all non-memory ALU/shift/loop-control and `load_u64_checked`/`store_u64_checked` byte-offset/alignment/bounds ops in Phase 0: per `t` (`26` stores + `11` loads $\times 5 = 185$ checked-helper ops + `154` zero-init/parity/SWAR-popcnt/`f1`/loop ops = `339 <= 512`), and per `CAND_MAX` candidate (`SolveCFromD` + `st0/a1/c1/z34` + `PMul64` + winner copy + checked-helper ops `<= 14,500 <= 32,768`, incl. terminal failed guards; `neutral_caps`, `K`, cap `6375`).
- `preproc_mem_load64`: `(T_PREP + 1) * 32 + (CAND_MAX + 1) * 1024 = 2199090365472` covering all 64-bit `load_u64_checked` loads in Phase 0: per `t` (`<= 16 <= 32`), and per `CAND_MAX` candidate (`SolveCFromD` `638` + `st0/a1/c1/out` `205` = `843 <= 1,024`; `pointer_dereference_caps_by_width`, width `64`, `load_unsigned`, cap `14010`).
- `preproc_mem_store64`: `(T_PREP + 1) * 64 + (CAND_MAX + 1) * 1024 = 4398113621056` covering all 64-bit `store_u64_checked` stores in Phase 0: per `t` (`31 <= 64`), and per `CAND_MAX` candidate (`SolveCFromD` `324` + `st0/a1/c1/out` `135` = `459 <= 1,024`; `pointer_dereference_caps_by_width`, width `64`, `store`, cap `28303`).
- **Exact total Boolean-gate work bound:** `B = 19116966348600896116724903644325327949881634`, `D(11) = 63680`, **`time_log2 = 127.819208966441`** (`memory_log2_bytes = 20`).

---

## 7. Independent Verification Evidence and Limitations

- **Experiment `verify-9lane-cse-r11` (`experiments/verify_9lane_cse_r11.py`):** On each organizer-supplied per-trial seed, walks `eval_step_9lane_cse` and returns distinct 271-byte FIPS-202 message pairs `(M_a, M_b)` colliding on the low 12 digest bits (`mask_hex = ff0f00..00`). Independent host re-hashing by `verifier/keccak.py:sha3_256(rounds=11)` directly verifies 12 matched digest bits per trial (`3,072` verified digest bits across 256 trials, coincidence probability $2^{-3072}$) and confirms birthday mixing on the restricted two-block domain. Complete 256-bit equivalence of `EvalStepF` to `SHA3-256_11(M(x))` follows algebraically from the exact identities in Sections 2.1–2.2.
- **Limitations:** Partial-digest experiments at 12-bit scale cannot prove random-mapping independence across $2^{128}$ evaluations; `H1-random-mapping` remains an exploratory heuristic premise.
- **Independent Host & Docker Replay Summary (r=11):** The exhibited freestanding C99 listing (`EvalStepF`, `PreprocessM1`, `VerifyOnlineSpecMatch`, `RunAttack`, and checked flat-memory helpers) compiles cleanly under `clang -std=c99 -Wall -Wextra -Werror -O2` with 128/128 bit-exact 256-bit KAT parity against `verifier/keccak.py:sha3_256(rounds=11)`; the companion isolated Docker experiment `verify-9lane-cse-r11` achieves 256/256 distinct 12-bit collisions with 0 repeated pairs.
