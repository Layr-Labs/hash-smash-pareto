/*
 * mine_m1_r40_avx2_v2.c — 16-core AVX2 (8-wide) SHA-256 R40 Block-1 M_1 prefix miner
 * WITH EXACT PER-WORD DECOUPLED OFFSET CHOICE (pos in 10..15)!
 * Dropping pos from OFFSET saves flat bonus_tz[pos] = {1, 1, 2, 1, 2, 2} (2,2,4,2,4,4 gates!),
 * while keeping pos in OFFSET unlocks use_y (c_b = c_a - K[pos]) for W[pos+7]!
 * Also includes exact couple_zero / indep scoring for (W16, W23) AND W[17..22] splits!
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <immintrin.h>
#include <math.h>
#include <omp.h>

static const uint32_t IV[8] = {
    0x6a09e667u, 0xbb67ae85u, 0x3c6ef372u, 0xa54ff53au,
    0x510e527fu, 0x9b05688cu, 0x1f83d9abu, 0x5be0cd19u
};

static const uint32_t K[40] = {
    0x428a2f98u, 0x71374491u, 0xb5c0fbcfu, 0xe9b5dba5u,
    0x3956c25bu, 0x59f111f1u, 0x923f82a4u, 0xab1c5ed5u,
    0xd807aa98u, 0x12835b01u, 0x243185beu, 0x550c7dc3u,
    0x72be5d74u, 0x80deb1feu, 0x9bdc06a7u, 0xc19bf174u,
    0xe49b69c1u, 0xefbe4786u, 0x0fc19dc6u, 0x240ca1ccu,
    0x2de92c6fu, 0x4a7484aau, 0x5cb0a9dcu, 0x76f988dau,
    0x983e5152u, 0xa831c66du, 0xb00327c8u, 0xbf597fc7u,
    0xc6e00bf3u, 0xd5a79147u, 0x06ca6351u, 0x14292967u,
    0x27b70a85u, 0x2e1b2138u, 0x4d2c6dfcu, 0x53380d13u,
    0x650a7354u, 0x766a0abbu, 0x81c2c92eu, 0x92722c85u
};

static inline uint32_t ror32(uint32_t x, int n) { return (x >> n) | (x << (32 - n)); }
static inline uint32_t s0_32(uint32_t x) { return ror32(x, 7) ^ ror32(x, 18) ^ (x >> 3); }
static inline uint32_t s1_32(uint32_t x) { return ror32(x, 17) ^ ror32(x, 19) ^ (x >> 10); }
static inline uint32_t S0_32(uint32_t x) { return ror32(x, 2) ^ ror32(x, 13) ^ ror32(x, 22); }
static inline uint32_t S1_32(uint32_t x) { return ror32(x, 6) ^ ror32(x, 11) ^ ror32(x, 25); }
static inline uint32_t ch32(uint32_t e, uint32_t f, uint32_t g) { return (e & f) ^ (~e & g); }
static inline uint32_t maj32(uint32_t a, uint32_t b, uint32_t c) { return (a & b) ^ (a & c) ^ (b & c); }
static inline int tz32(uint32_t x) { return x ? __builtin_ctz(x) : 31; }
static inline int tzb32(uint32_t x) { int a = tz32(x), b = tz32(x - 1u); return a > b ? a : b; }

static inline __m256i vror(__m256i x, int n) { return _mm256_or_si256(_mm256_srli_epi32(x, n), _mm256_slli_epi32(x, 32 - n)); }
static inline __m256i vS0(__m256i x) { return _mm256_xor_si256(_mm256_xor_si256(vror(x, 2), vror(x, 13)), vror(x, 22)); }
static inline __m256i vS1(__m256i x) { return _mm256_xor_si256(_mm256_xor_si256(vror(x, 6), vror(x, 11)), vror(x, 25)); }
static inline __m256i vs0(__m256i x) { return _mm256_xor_si256(_mm256_xor_si256(vror(x, 7), vror(x, 18)), _mm256_srli_epi32(x, 3)); }
static inline __m256i vs1(__m256i x) { return _mm256_xor_si256(_mm256_xor_si256(vror(x, 17), vror(x, 19)), _mm256_srli_epi32(x, 10)); }
static inline __m256i vch(__m256i e, __m256i f, __m256i g) { return _mm256_xor_si256(_mm256_and_si256(e, f), _mm256_andnot_si256(e, g)); }
static inline __m256i vmaj(__m256i a, __m256i b, __m256i c) { return _mm256_or_si256(_mm256_and_si256(a, b), _mm256_and_si256(c, _mm256_or_si256(a, b))); }

static uint32_t ST14[8];
static void init_st14(void) {
    uint32_t a=IV[0], b=IV[1], c=IV[2], d=IV[3], e=IV[4], f=IV[5], g=IV[6], h=IV[7];
    for (int r = 0; r < 14; r++) {
        uint32_t t1 = h + S1_32(e) + ch32(e,f,g) + K[r];
        uint32_t t2 = S0_32(a) + maj32(a,b,c);
        h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2;
    }
    ST14[0]=a; ST14[1]=b; ST14[2]=c; ST14[3]=d;
    ST14[4]=e; ST14[5]=f; ST14[6]=g; ST14[7]=h;
}

/* Exact decoupled score in tz-units (1 tz-unit = 2 B_2 gates!) */
static const int NO_OFF_BONUS[6] = { 1, 1, 2, 1, 2, 2 }; /* for pos = 10,11,12,13,14,15 */

static inline int score_pw_v2(const uint32_t pw[8], int *out_mask) {
    uint32_t c16 = pw[0] + s0_32(pw[1]);
    uint32_t pw7 = pw[7];

    int tz16_ind = tzb32(c16);
    int tz23_ind = 0;
    for (int bb = 0; bb <= 2; bb++) {
        uint32_t r = pw7 - (uint32_t)bb;
        int z = (r == 0) ? 31 : tz32(r);
        if (z > tz23_ind) tz23_ind = z;
    }
    int best1623 = tz16_ind + tz23_ind;
    for (int bb = 0; bb <= 2; bb++) {
        uint32_t rem16 = (uint32_t)bb - pw7;
        uint32_t csub = c16 - rem16;
        int sc = tzb32(csub) + (rem16 == 0 ? 31 : tz32(rem16));
        if (sc > best1623) best1623 = sc;
    }

    int sum17_22 = 0;
    int mask = 0;
    for (int idx = 0; idx < 6; idx++) {
        int i = 17 + idx;
        int pos = 10 + idx;
        uint32_t ca = pw[i - 16] + s0_32(pw[i - 15]);
        uint32_t cb = ca - K[pos];

        /* Best without offset on pos (only ca + splits!) + flat bonus */
        int b_no = tzb32(ca);
        /* Best with offset on pos (ca or cb + splits!) */
        int b_yes = tzb32(cb);
        if (b_no > b_yes) b_yes = b_no;

        for (int d = 0; d <= 4; d++) {
            uint32_t rem = (uint32_t)d - K[i];
            int tr = tz32(rem);
            int sa = tzb32(ca - rem) + tr - 1;
            int sb = tzb32(cb - rem) + tr - 1;
            if (sa > b_no) b_no = sa;
            if (sa > b_yes) b_yes = sa;
            if (sb > b_yes) b_yes = sb;
        }
        b_no += NO_OFF_BONUS[idx];
        if (b_yes > b_no) { sum17_22 += b_yes; mask |= (1 << idx); }
        else { sum17_22 += b_no; }
    }
    *out_mask = mask;
    return best1623 + sum17_22;
}

static inline void eval8_avx2(uint32_t m14, const uint32_t st15[8], uint32_t m15_base, uint32_t pw_out[8][8]) {
    __m256i W[40];
    __m256i vz = _mm256_setzero_si256();
    for (int i = 0; i < 14; i++) W[i] = vz;
    W[14] = _mm256_set1_epi32((int)m14);
    W[15] = _mm256_add_epi32(_mm256_set1_epi32((int)m15_base), _mm256_setr_epi32(0,1,2,3,4,5,6,7));
    W[16] = _mm256_set1_epi32((int)s1_32(m14));
    for (int i = 17; i < 40; i++) {
        __m256i t = _mm256_add_epi32(W[i-16], vs0(W[i-15]));
        t = _mm256_add_epi32(t, W[i-7]);
        W[i] = _mm256_add_epi32(t, vs1(W[i-2]));
    }
    __m256i a=_mm256_set1_epi32((int)st15[0]), b=_mm256_set1_epi32((int)st15[1]),
            c=_mm256_set1_epi32((int)st15[2]), d=_mm256_set1_epi32((int)st15[3]),
            e=_mm256_set1_epi32((int)st15[4]), f=_mm256_set1_epi32((int)st15[5]),
            g=_mm256_set1_epi32((int)st15[6]), h=_mm256_set1_epi32((int)st15[7]);
    for (int r = 15; r < 40; r++) {
        __m256i t1 = _mm256_add_epi32(h, vS1(e));
        t1 = _mm256_add_epi32(t1, vch(e, f, g));
        t1 = _mm256_add_epi32(t1, _mm256_set1_epi32((int)K[r]));
        t1 = _mm256_add_epi32(t1, W[r]);
        __m256i t2 = _mm256_add_epi32(vS0(a), vmaj(a, b, c));
        h=g; g=f; f=e; e=_mm256_add_epi32(d, t1);
        d=c; c=b; b=a; a=_mm256_add_epi32(t1, t2);
    }
    __m256i iv2[8] = {
        _mm256_add_epi32(a,_mm256_set1_epi32((int)IV[0])), _mm256_add_epi32(b,_mm256_set1_epi32((int)IV[1])),
        _mm256_add_epi32(c,_mm256_set1_epi32((int)IV[2])), _mm256_add_epi32(d,_mm256_set1_epi32((int)IV[3])),
        _mm256_add_epi32(e,_mm256_set1_epi32((int)IV[4])), _mm256_add_epi32(f,_mm256_set1_epi32((int)IV[5])),
        _mm256_add_epi32(g,_mm256_set1_epi32((int)IV[6])), _mm256_add_epi32(h,_mm256_set1_epi32((int)IV[7]))
    };
    __m256i A[12], E[12];
    A[3]=iv2[0]; A[2]=iv2[1]; A[1]=iv2[2]; A[0]=iv2[3];
    E[3]=iv2[4]; E[2]=iv2[5]; E[1]=iv2[6]; E[0]=iv2[7];
    A[11]=A[10]=A[9]=A[8]=E[11]=E[10]=vz;
    E[9]=_mm256_set1_epi32((int)(0u-K[9])); E[8]=_mm256_set1_epi32((int)(K[9]-K[8]));
    for (int r = 7; r >= 4; r--) {
        __m256i t2 = _mm256_add_epi32(vS0(A[r+3]), vmaj(A[r+3], A[r+2], A[r+1]));
        __m256i t1 = _mm256_sub_epi32(A[r+4], t2);
        A[r] = _mm256_sub_epi32(E[r+4], t1);
    }
    __m256i PW[8];
    for (int r = 0; r < 8; r++) {
        __m256i t2 = _mm256_add_epi32(vS0(A[r+3]), vmaj(A[r+3], A[r+2], A[r+1]));
        __m256i t1 = _mm256_sub_epi32(A[r+4], t2);
        if (r < 4) E[r+4] = _mm256_add_epi32(A[r], t1);
        __m256i rhs = _mm256_add_epi32(E[r], vS1(E[r+3]));
        rhs = _mm256_add_epi32(rhs, vch(E[r+3], E[r+2], E[r+1]));
        rhs = _mm256_add_epi32(rhs, _mm256_set1_epi32((int)K[r]));
        PW[r] = _mm256_sub_epi32(t1, rhs);
    }
    uint32_t tmp[8][8];
    for (int r = 0; r < 8; r++) _mm256_storeu_si256((__m256i*)tmp[r], PW[r]);
    for (int lane = 0; lane < 8; lane++)
        for (int r = 0; r < 8; r++)
            pw_out[lane][r] = tmp[r][lane];
}

int main(int argc, char **argv) {
    double max_sec = (argc > 1) ? atof(argv[1]) : 90.0;
    uint32_t seed_base = (argc > 2) ? (uint32_t)strtoul(argv[2], NULL, 0) : 0xfaceb00cu;
    init_st14();

    /* CTRL: AVX2_88_c (0xdedf360b, 0x00007a91) */
    {
        uint32_t m14 = 0xdedf360bu, m15 = 0x00007a91u, st15[8], pw8[8][8];
        uint32_t a=ST14[0],b=ST14[1],c=ST14[2],d=ST14[3],e=ST14[4],f=ST14[5],g=ST14[6],h=ST14[7];
        uint32_t t1 = h + S1_32(e) + ch32(e,f,g) + K[14] + m14, t2 = S0_32(a) + maj32(a,b,c);
        st15[0]=t1+t2; st15[1]=a; st15[2]=b; st15[3]=c; st15[4]=d+t1; st15[5]=e; st15[6]=f; st15[7]=g;
        eval8_avx2(m14, st15, m15, pw8);
        int mask = 0;
        int sc = score_pw_v2(pw8[0], &mask);
        printf("CTRL AVX2_88_c: score_v2=%d mask=0x%02x\n", sc, mask);
        fflush(stdout);
    }

    double t0 = omp_get_wtime();
    int global_best = 93;
    uint64_t total_evals = 0;

    #pragma omp parallel reduction(+:total_evals)
    {
        int tid = omp_get_thread_num();
        uint64_t rng = 0x9e3779b97f4a7c15ULL * (uint64_t)(tid + 1) ^ ((uint64_t)seed_base << 32) ^ 0xcafebabeULL;
        uint32_t pw8[8][8];
        int local_best = 93;

        while (1) {
            if ((total_evals & 0x3fffffULL) == 0 && omp_get_wtime() - t0 >= max_sec) break;
            rng ^= rng >> 12; rng ^= rng << 25; rng ^= rng >> 27;
            uint32_t m14 = (uint32_t)(rng * 2685821657736338717ULL);
            uint32_t st15[8];
            uint32_t a=ST14[0],b=ST14[1],c=ST14[2],d=ST14[3],e=ST14[4],f=ST14[5],g=ST14[6],h=ST14[7];
            uint32_t t1 = h + S1_32(e) + ch32(e,f,g) + K[14] + m14, t2 = S0_32(a) + maj32(a,b,c);
            st15[0]=t1+t2; st15[1]=a; st15[2]=b; st15[3]=c; st15[4]=d+t1; st15[5]=e; st15[6]=f; st15[7]=g;

            for (uint32_t m15 = 0; m15 < 65536u; m15 += 8) {
                eval8_avx2(m14, st15, m15, pw8);
                for (int lane = 0; lane < 8; lane++) {
                    int mask = 0;
                    int sc = score_pw_v2(pw8[lane], &mask);
                    if (sc >= local_best) {
                        #pragma omp critical
                        {
                            if (sc >= global_best) {
                                if (sc > global_best) global_best = sc;
                                local_best = global_best - 1;
                                printf("HIT score_v2=%d mask=0x%02x m14=0x%08x m15=0x%08x t=%.1fs\n",
                                       sc, mask, m14, m15 + (uint32_t)lane, omp_get_wtime() - t0);
                                fflush(stdout);
                            }
                        }
                    }
                }
            }
            total_evals += 65536ULL;
        }
    }
    double dt = omp_get_wtime() - t0;
    printf("DONE: total_evals=%llu (2^%.2f) in %.2fs -> %.2fM/s | global_best=%d\n",
           (unsigned long long)total_evals, log2((double)total_evals), dt,
           (double)total_evals / dt / 1e6, global_best);
    return 0;
}
