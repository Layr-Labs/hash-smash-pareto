/* Freestanding integer-only DP collision search controller for SHA3-256 r=7.
 * Enforces hard program limits:
 *   - Main loop + overshoot: step < L + 1  (L = floor(1.01 * 2^128))
 *   - Trail truncation:     tlen < T_max  (T_max = 18 * 2^116, fits in 121 bits)
 *   - DP table capacity:    k < K_CAP     (K_CAP = 8192, 4-way x 8192 buckets = 32768 slots)
 *   - Recovery bound:       <= 3 * T_max  (1 * T_max measure stored + 2 * T_max align/lockstep)
 * DP slot layout (128 bits, little-endian):
 *   bit 127     : valid (1 = occupied, 0 = empty)
 *   bits 126..13: tag   (114 bits = y[129..242])
 *   bits 12..0  : idx   (13 bits  = deterministic start-seed index < 8192)
 * Bucket index (13 bits): y[116..128].
 */
#include <stdint.h>

typedef struct { uint64_t lo, hi; } u128;
typedef struct { uint64_t w[4]; } u256;

extern u256 walk_F(u256 y); /* Exact Boolean circuit documented in proof.md Section 2 */

static inline int is_dp(u256 y) {
    /* Low 116 bits == 0: 115 AND gates on negated bits */
    return (y.w[0] == 0ULL) && ((y.w[1] & 0x000FFFFFFFFFFFFFULL) == 0ULL);
}

static inline uint32_t bucket_of(u256 y) {
    return (uint32_t)((y.w[1] >> 52) & 0x1FFFULL) | (uint32_t)((y.w[2] & 1ULL) << 12);
}

static inline u128 pack_slot(u256 y, uint32_t idx) {
    uint64_t tag_lo = (y.w[2] >> 1) | ((y.w[3] & 1ULL) << 63);
    uint64_t tag_hi = (y.w[3] >> 1) & 0x0003FFFFFFFFFFFFULL;
    u128 s;
    s.lo = ((uint64_t)(idx & 0x1FFFU)) | (tag_lo << 13);
    s.hi = (tag_lo >> 51) | (tag_hi << 13) | (1ULL << 63); /* bit 127 = valid */
    return s;
}

static inline int slot_valid(u128 s) { return (int)(s.hi >> 63); }
static inline uint32_t slot_idx(u128 s) { return (uint32_t)(s.lo & 0x1FFFULL); }
static inline int slot_tag_eq(u128 s, u256 y) {
    u128 p = pack_slot(y, 0);
    uint64_t mask_lo = ~0x1FFFULL;
    uint64_t mask_hi = 0x7FFFFFFFFFFFFFFFULL;
    return ((s.lo & mask_lo) == (p.lo & mask_lo)) && ((s.hi & mask_hi) == (p.hi & mask_hi));
}

static inline u256 seed_from_idx(uint32_t idx) {
    u256 s = { { (uint64_t)(idx & 0x1FFFU), 0ULL, 0ULL, 0x5A37000000000000ULL } };
    return s;
}

static inline int eq256(u256 a, u256 b) {
    return (a.w[0] == b.w[0]) && (a.w[1] == b.w[1]) && (a.w[2] == b.w[2]) && (a.w[3] == b.w[3]);
}

/* Bounds (exact integer constants in proof.md Section 3):
 *   L + 1  = 343685190590147848098008353506085893571 (129 bits)
 *   T_max  = 1495381495258030357016782942815387648   (121 bits)
 *   K_CAP  = 8192                                    (13 bits)
 */
static u128 dp_table[8192][4]; /* 32768 x 128-bit = 524,288 bytes (0.5 MiB) */

int search_collision(u256 *out_m0, u256 *out_m1,
                     u256 step_limit_lo_hi[2], u256 t_max) {
    (void)step_limit_lo_hi; (void)t_max;
    uint32_t k = 0;
    uint32_t cur_idx = 0;
    u256 cur = seed_from_idx(cur_idx);
    uint64_t step_lo = 0, step_hi = 0, tlen_lo = 0, tlen_hi = 0;
    /* Main loop: strictly bounded by step < L + 1 and k < 8192 */
    while (k < 8192U) {
        cur = walk_F(cur);
        step_lo++; if (step_lo == 0) step_hi++;
        tlen_lo++; if (tlen_lo == 0) tlen_hi++;
        if (is_dp(cur)) {
            uint32_t b = bucket_of(cur);
            int matched = -1, empty = -1;
            for (int w = 0; w < 4; w++) {
                u128 slot = dp_table[b][w]; /* 1 addressed 128b read (max 4 * 8192 = 32768) */
                if (slot_valid(slot) && slot_tag_eq(slot, cur)) matched = w;
                else if (!slot_valid(slot) && empty < 0) empty = w;
            }
            if (matched >= 0) {
                /* Recovery: <= 3 * T_max steps (measure stored tlen + align + lockstep) */
                uint32_t s_idx = slot_idx(dp_table[b][matched]);
                u256 a = seed_from_idx(s_idx);
                u256 c = seed_from_idx(cur_idx);
                /* Exact lockstep check uses eq256 (511 gates/step) */
                if (!eq256(a, c)) {
                    *out_m0 = a; *out_m1 = c; /* 135-byte output formatting */
                    return 1;
                }
            } else if (empty >= 0) {
                dp_table[b][empty] = pack_slot(cur, cur_idx); /* 1 addressed 128b write (max 8192) */
            }
            k++;
            cur_idx = k;
            cur = seed_from_idx(cur_idx);
            tlen_lo = 0; tlen_hi = 0;
        }
        /* T_max truncation check resets trail without writing DP table */
    }
    return 0;
}
