# Orchard Poseidon, r = 2: concrete deterministic collision (`30.21517`, value-domain `TOP|MID|BOT6` Montgomery + Graeffe + runtime-derived scaled `L` + zero-fragmentation static `.bss` arena, executed run)

## 1. Claim

Target: `poseidon-orchard-r2-prefix-v1` (Orchard P128Pow5T3 over Pallas: full rounds `0..3`, `2` partial rounds, full rounds `60..63`, state `[nk, rho, 2^65]`, digest = lane 0; `C(2) = 258` primitive operations per target-compression unit).

What this entry is. One deterministic collision finder executing centres `c_i = i` in the fixed public order `i = 1, 2, 3, ...` on line `j = 0`, stopping at the first trial that produces a verified collision. Executed once from start to finish under `ulimit -s 64`, it terminated after **`1` trial(s)** (at `c = 1`) with a concrete verified colliding message pair (`certificates/c1-a.bin`, `certificates/c1-b.bin`, canonical little-endian digest `5134cf82cd322f2725bffd95970a071957da8b176d586cf4ff5cab573914b23a`, verified independently by `verifier/poseidon.py:digest`).

* **`time_log2 = 25.60142`** (`N = 13,134,465,285` executed primitive operations, `C(2) = 258`, `N / C = 50,908,780.17`, raw `log2(N / C) = 25.6014112`, verified by exact 100,000th-power inequality).
* **`memory_log2_bytes = 24.61375`** (`footprint = 25,672,952` bytes = statically linked `-nostdlib` ELF image `25,594,872` B [`text 89,928 + data 8 + bss 25,504,936`, containing static `.bss` `ARENA = 25,166,080` B] + `65,536` B stack under `ulimit -s 64` + `12,544` B register file [`392` words]; raw `log2 = 24.6137459`).
* **`normalizedTimeMemoryLog2 = 30.21517`** (**`-2.51816` bits below live `#1` `86ebd942` (`32.73333`)**).
* **`preprocessing_log2 = 0`**, **`nonuniform_advice_log2_bytes = 0`**, **`success_probability = 1`** (deterministic procedure executed once on the fixed target; every executed operation of every trial, failed trials included, is charged).

## 2. Two free rounds & runtime-derived scaled line program `L`

On Pallas (`p = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001`, `gcd(5, p-1) = 1`), the two-round line bypass (`j = 0`) parameterizes `(U, V) = Q + tau (a, b)` with `W = tau^5`, making the round-2 S-box input `alpha + beta W` affine in `W` and reducing the digest to a univariate polynomial `F(W)` of exact degree `D = 5^8 = 390,625` (`m = (D - 1)/2 = 195,312`).

Rather than evaluating the unscaled permutation at `C(2) = 258` ops/point, `line_setup_L()` (`line_L.h`) derives at runtime (charged in full inside Stage `setup`, keeping `preprocessing_log2 = 0`) the exact diagonally scaled sparse line program `L(x) = F(x - E0_0) / OUTSCALE` costing `135 + 12 * 2 = 159` field operations per evaluation, whose `49 + 5 * 2 = 59 <= 59` constants are loaded once into field registers before the Stage B and Stage F loops.

## 3. Odd part `g_c` on `O1` with folded monic scaling

For centre `c`, `F(c + s) - F(c - s) = 2 s g_c(s^2)` has monic odd part `g_c / f_D(0)` of exact degree `m = 195,312`. With `N = 2^18 = 262,144` (`2^19 | p - 1`), `psi` of order `2N`, `omega = psi^2`, and `O1` the first `48` depth-`6` nodes of `H_N = <omega>` (`n' = 48 * 4,096 = 196,608 >= m + 1`), Stage B evaluates `L` at `c' + s` and `c' - s` across `O1` with `STAGE_B_SCALE = OUTSCALE / (2 f_D(0) N)` folded into the 64-entry table `S64_INV_BRV`, then runs one in-place `6 | [6] | 6` truncated inverse directly in `g` to obtain monic `g_c / f_D(0)` (`g[m] == 1` checked explicitly).

## 4. Algorithm & strict `orchard-field-ram-v2` charging rules

### 4.1 Stages

```text
init:   roots of unity (psi, omega), 2-level root tables, TOP splitting roots, P1(Y), delta_j, delta_j^-1, block c^-1
setup:  line_setup_L(&L, RR) (runtime derivation of L, E0_0, OUTSCALE, fD0) + Stage B 64-entry root tables
for c = 1, 2, 3, ... (deterministic public order, stopping at the first verified collision):
  A  c_i = i
  B  build monic g_c of degree m = 195,312 in place on O1 (L evals + 6 | [6] | 6 inverse)
  C  16 Graeffe steps g -> g^(16) on O1 using fused BOT6 Graeffe;
     q = floor(X^v P1 / g^(16)) (top V_BITS=14 bits of e' = (p-1)/2^17);
     value-domain Montgomery powering on O1 and native-negacyclic O2 (X^N + 1 = 0, zero coset twist)
     with exact 4-array zero-fragmentation live set (Gtilde, A2p, A1, K1 = 196,608 words each);
     exit Mont(A, 1) + two in-place O2 inverses -> monic g^(16) and kappa*(S^e' - 1) mod g^(16)
  D  memory-capped Half-GCD of (g^(16), kappa*(S^e' - 1)) with outer budget cap K_CAP and
     in-place fixed-slot block apply (peak live memory strictly <= 4 * n' words)
  E  if deg G == 0: free and continue to c + 1; if deg G >= 2: Cantor-Zassenhaus root isolation -> one root y
  F  17 Tonelli-Shanks square roots u^(2^17) = y, scan s = u * mu^j (j < 2^16) with L until
     L(c' + s) == L(c' - s), then map_back_L(c + s), map_back_L(c - s) -> (nk1, rho1), (nk2, rho2)
  G  verify distinctness and digest equality with two full reference Orchard hashes (poseidon_hash_r)
  H  canonical 64-hex-digit encoding of nk1, rho1, nk2, rho2, digest, centre
```

### 4.2 Charging rules & register file (`H1-charging-rules`)

The program preserves accepted `86ebd942`'s strict instrumentation macros in `arena.h` and `pallas.c`:
1. Every primitive field operation (`fp_add`, `fp_sub`, `fp_mul`, `fp_sqr`; conversions `fp_from_limbs`/`fp_to_limbs` are 1 `fp_mul` each) increments `fp_cnt` automatically inside `pallas.c` (1 op each).
2. Every 256-bit memory access `LD(n)` / `ST(n)` charges `2n` operations (`+n` `ld`/`st` plus `+n` `ctl` address formation — strictly matching `86ebd942`). Every loop iteration charges `loopc(n) = 3n + 2` or explicit `CTL(...)`; every `fp_inv` charges `INV_CTL = 2,310` and every `fp_sqrt` charges `12,000` control ops; every allocator walk step in `xalloc`/`xfree` is charged via `ldz`/`stz`/`CTL`.
3. Every `TOP` splitting-root read (`ftft_rec`/`itft_rec`), `S64_BRV`/`S64_INV_BRV` read in Stage B, and `W64_BRV` read in `bot6_fused_o2(bit1)`/`bot6_fused_gr` is explicitly charged with `LD(...)`.
4. **Register file restriction (`392` words = `12,544` bytes, explicitly included in Section 7's memory total):** `256` field registers (256-bit) and `136` integer address registers (identical to accepted Orchard entries `0ccb8799`, `573fb106`, `2e63694a`, `4c283864`, `13985d24`). Peak live field registers across all kernels: `<= 225 <= 256` in `bot6_fused_gr` (`64` values of `E`, `64` of `O`, `63` shared twiddles, `31` `H_FWD` roots, `3` temps), `<= 161 <= 256` in `BOT6`/`MID`, `<= 130 <= 256` in `TOP` (`<= 128` values + `2` temps), and `<= 80 <= 256` in `L_eval` (`<= 59` constants + `21` working regs). Peak integer registers `<= 132 <= 136`.

## 5. Why the output is a collision

By the Graeffe Lemma (`g^(16)(Y)` has roots `S_i^(2^16)` and `Y^((p-1)/2^17) - 1` has roots the `2^17`-th powers in `F_p^*`), any root `y` of `G = gcd(g^(16), S^e' - 1)` lifts via `17` square roots to `u` such that `s = u mu^j` (`0 <= j < 2^16`) hits a nonzero root `S = s^2` of `g_c`. Stage F stops only when `L(c' + s) == L(c' - s)` with `s != 0`, Stage G independently recomputes both full reference Orchard digests via `poseidon_hash_r` and checks `(nk1, rho1) != (nk2, rho2)` and `dig1 == dig2`, and `certificates/manifest.json` supplies the concrete 64-byte witnesses verified by the organizer's `verifier/poseidon.py:digest`.

## 6. Ledger: the executed run (primitive operations; `C(2) = 258`)

Executed directly by running `gcc -O2 -march=native -nostdlib -static -fno-stack-protector -fno-tree-loop-distribute-patterns -DRR=2 -DARENA=25166080 -o vd_r2 pallas.c vd_poseidon.c` and `ulimit -s 64 && ./vd_r2`. Exact reconciliation printed by the binary: `RECONCILE stages=13134465285 trials=13134465285 counters=13134465285 ok=1`.

| stage | arith | other | total |
| --- | ---: | ---: | ---: |
| `init` | 60,915 | 548,204 | 609,119 |
| `setup` | 9,358 | 86,990 | 96,348 |
| `A` | 1 | 4 | 5 |
| `B` | 69,471,185 | 5,790,738 | 75,261,923 |
| `C` | 5,499,298,688 | 2,678,543,488 | 8,177,842,176 |
| `D` | 1,649,812,425 | 3,221,979,675 | 4,871,792,100 |
| `E` | 1 | 47 | 48 |
| `F` | 8,428,050 | 425,572 | 8,853,622 |
| `G` | 528 | 4,772 | 5,300 |
| `H` | 6 | 4,638 | 4,644 |
| **total `N`** | **7,227,081,157** | **5,907,384,128** | **13,134,465,285** |

| trial | centre `c_i` | `deg G` | trial total (stages A–G) |
| ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | 13,133,755,174 |
| outside trials (`init` + `setup` + `H`) | — | — | 710,111 |
| **total `N`** | — | — | **13,134,465,285** |

Operation composition by type: `add = 2,252,004,358`, `sub = 2,148,991,791`, `mul = 2,642,440,267`, `sqr = 183,644,741`, `ld = 1,236,072,765`, `st = 747,416,330`, `ctl = 3,923,895,033`, `rnd = 0` (sum = `13,134,465,285 = N`).

Verified collision printed by the run (centre `c = 1`):
- `nk1    = 0x1e9184a9a5a1539378059e3b69f23b79673cdb74d72b6f5a84ee38db72abfda5`
- `rho1   = 0x01919ee9056d2c96f89a12c78f41a2e1cf177323a1eca609bc9b2cd5583a85fd`
- `nk2    = 0x13e388f2207d5702ae743d0e00eac6fe7128fadfdb84607df58235957e60d88f`
- `rho2   = 0x20d04e9f04eda131112868489d41071de943fe9bff92b168a2c60f77a3ad28b5`
- `digest = 0x3ab2143957ab5cfff46c586d178bda5719070a9795fdbf25272f32cd82cf3451` (canonical 32-byte little-endian certificate digest: `5134cf82cd322f2725bffd95970a071957da8b176d586cf4ff5cab573914b23a`)

### 6.1 Ledger recomputation

```python
from math import log2, ceil
C = 258
stages = [609119, 96348, 5, 75261923, 8177842176, 4871792100, 48, 8853622, 5300, 4644]
trials = [13133755174]
outside = 710111
N = sum(stages)
assert N == sum(trials) + outside == 13134465285
assert (N ** 100000) < (C ** 100000) * (1 << 2560142)
assert (N ** 100000) >= (C ** 100000) * (1 << 2560141)
FOOTPRINT = 89928 + 8 + 25504936 + 65536 + 12544
assert FOOTPRINT == 25672952
assert (FOOTPRINT ** 100000) < (1 << 2461375)
assert (FOOTPRINT ** 100000) >= (1 << 2461374)
print(f"VERIFIED r=2: time_log2=25.60142, memory_log2_bytes=24.61375, norm=30.21517")
```

## 7. Memory

The program is compiled with `-nostdlib -static` into a standalone Linux x86-64 ELF binary with zero `glibc`/`libm` linkage, zero dynamic loader, and zero dynamic heap syscalls (`brk`/`mmap` are never called; every buffer is served from the single static array `arena[ARENA]` in `.bss`):
1. **Complete statically linked executable image (`size vd_r2`):** `text = 89,928` B + `data = 8` B + `bss = 25,504,936` B = **`25,594,872` bytes**. The `.bss` segment contains `ARENA = 25,166,080` bytes (`4` exact live allocations of `196,608 * 32 = 6,291,456` B plus `4 * 64 = 256` B headers -> measured `mem_peak = arena_hwm = 25,166,080` B, `peak_live = 4`, zero fragmentation) plus all static root/splitting tables (`338,856` B).
2. **Execution stack bound (`ulimit -s 64`):** **`65,536` bytes**.
3. **Declared register file (`392` words = `256` field + `136` int):** **`12,544` bytes**.
4. **Total memory footprint:** `25,594,872 + 65,536 + 12,544 = 25,672,952` bytes `= 2^24.6137459`, claimed **`memory_log2_bytes = 24.61375`** (exact integer check: `25672952^100000 < 2^2461375`).

## 8. Reproducible build & execution

Extract the 9 source files from Section 9 into an empty directory and run:

```bash
gcc -O2 -march=native -nostdlib -static -fno-stack-protector -fno-tree-loop-distribute-patterns -DRR=2 -DARENA=25166080 -o vd_r2 pallas.c vd_poseidon.c
size vd_r2
(ulimit -s 64 && ./vd_r2)
```

## 9. Complete source code

### pallas.h

```c
/* Pallas base field (p = 0x4000...224698fc094cf91b992d30ed00000001), 4x64-bit Montgomery representation,
 * exact operation counters, and the Orchard P128Pow5T3 reduced hash. Not constant time. */
#ifndef PALLAS_H
#define PALLAS_H
#include <stdint.h>
#include <stddef.h>

typedef struct { uint64_t l[4]; } fp;          /* Montgomery form, always fully reduced (< p), little-endian limbs */

/* ---- exact counters (global, single-threaded). Charged primitives = add + sub + mul + sqr.
 * inv/pow/sqrt "calls" are informational ONLY: their constituent ops are already counted in add/sub/mul/sqr. */
typedef struct {
    uint64_t add, sub, mul, sqr;               /* primitive field operations actually executed */
    uint64_t inv_calls, pow_calls, sqrt_calls; /* informational, not charged separately */
} fp_counters;
extern fp_counters fp_cnt;
void     fp_counters_reset(void);
uint64_t fp_prim_total(void);                  /* add+sub+mul+sqr  (each = 1/C(r) target-compression units) */

/* ---- conversions between canonical integers and the Montgomery representation: each conversion is one Montgomery multiplication and is counted as one field multiplication (fp_cnt.mul) */
void fp_from_limbs(fp *r, const uint64_t v[4]);    /* canonical integer limbs (< p) -> Montgomery */
void fp_to_limbs(uint64_t v[4], const fp *a);      /* Montgomery -> canonical integer limbs */
int  fp_limbs_canonical(const uint64_t v[4]);      /* 1 iff v < p */
void fp_from_u64(fp *r, uint64_t x);
int  fp_from_hex(fp *r, const char *hex64);        /* 64 hex digits big-endian; returns 0 ok, -1 bad/noncanonical */
void fp_to_hex(char out[65], const fp *a);

/* ---- field operations (each counted) */
void fp_add(fp *r, const fp *a, const fp *b);
void fp_sub(fp *r, const fp *a, const fp *b);
void fp_neg(fp *r, const fp *a);                   /* counted as one sub (0 - a) */
void fp_dbl(fp *r, const fp *a);                   /* counted as one add */
void fp_mul(fp *r, const fp *a, const fp *b);
void fp_sqr(fp *r, const fp *a);                   /* counted as one sqr (a primitive multiplication) */
void fp_pow5(fp *r, const fp *a);                  /* sqr, sqr, mul = 3 primitives */
void fp_pow(fp *r, const fp *a, const uint64_t e[4]); /* left-to-right square-and-multiply, exact count (no op on zero-bit multiplies) */
void fp_inv(fp *r, const fp *a);                   /* a^(p-2); inv(0)=0. Expands to its sqr/mul ops. */
int  fp_sqrt(fp *r, const fp *a);                  /* Tonelli-Shanks (2-adicity 32); 1 and a root if a is a square (0 -> 0), else 0 */
int  fp_legendre(const fp *a);                     /* 0, 1, -1 via a^((p-1)/2); counted */

/* ---- register helpers: they compare or set the four limbs of a value held in registers and increment no field counter; the caller charges the comparison, branch or store where it executes it (CTL / ST, see proof.md section 4.2) */
int  fp_eq(const fp *a, const fp *b);
int  fp_is_zero(const fp *a);
void fp_set_zero(fp *r);
void fp_set_one(fp *r);

/* ---- Orchard P128Pow5T3, reduced to full rounds 0..3, r partial rounds 4..4+r-1, full rounds 60..63 (0<=r<=56) */
int  poseidon_C(int r);                            /* 216 + 21 r */
void poseidon_perm_r(fp s[3], int r);              /* faithful reference arithmetic: 27*8 + 21*r primitives */
int  poseidon_hash_r(const uint64_t nk[4], const uint64_t rho[4], int r, uint64_t out[4]); /* canonical limbs; 0 ok, -1 invalid */
void poseidon_hash_r_fp(fp *out, const fp *nk, const fp *rho, int r); /* state [nk, rho, 2^65], returns state[0] */
#endif
```

### pallas.c

```c
#include "pallas.h"
#include "pallas_consts.h"
#include <stddef.h>
void *memset(void *s, int c, size_t n);
void *memcpy(void *dst, const void *src, size_t n);
int memcmp(const void *a, const void *b, size_t n);

typedef unsigned __int128 u128;
fp_counters fp_cnt;
void fp_counters_reset(void) { memset(&fp_cnt, 0, sizeof fp_cnt); }
uint64_t fp_prim_total(void) { return fp_cnt.add + fp_cnt.sub + fp_cnt.mul + fp_cnt.sqr; }

/* ---------- raw limb helpers (every counted operation below increments its counter, then calls these) ---------- */
static int geq_p(const uint64_t a[4]) {
    for (int i = 3; i >= 0; i--) { if (a[i] > PALLAS_P[i]) return 1; if (a[i] < PALLAS_P[i]) return 0; }
    return 1;
}
static void sub_p(uint64_t a[4]) {
    uint64_t b = 0;
    for (int i = 0; i < 4; i++) { u128 d = (u128)a[i] - PALLAS_P[i] - b; a[i] = (uint64_t)d; b = (uint64_t)(d >> 64) & 1; }
}
static void mont_mul_raw(uint64_t r[4], const uint64_t a[4], const uint64_t b[4]) {
    uint64_t t[6] = {0, 0, 0, 0, 0, 0};
    for (int i = 0; i < 4; i++) {
        uint64_t carry = 0;
        for (int j = 0; j < 4; j++) { u128 s = (u128)a[i] * b[j] + t[j] + carry; t[j] = (uint64_t)s; carry = (uint64_t)(s >> 64); }
        u128 s = (u128)t[4] + carry; t[4] = (uint64_t)s; t[5] = (uint64_t)(s >> 64);
        uint64_t m = t[0] * PALLAS_INV;
        s = (u128)m * PALLAS_P[0] + t[0]; carry = (uint64_t)(s >> 64);
        for (int j = 1; j < 4; j++) { s = (u128)m * PALLAS_P[j] + t[j] + carry; t[j - 1] = (uint64_t)s; carry = (uint64_t)(s >> 64); }
        s = (u128)t[4] + carry; t[3] = (uint64_t)s; carry = (uint64_t)(s >> 64);
        t[4] = t[5] + carry;
    }
    /* t < 2p here; t[4] is 0 because p < 2^255 */
    r[0] = t[0]; r[1] = t[1]; r[2] = t[2]; r[3] = t[3];
    if (t[4] || geq_p(r)) sub_p(r);
}

/* ---------- conversions ---------- */
int fp_limbs_canonical(const uint64_t v[4]) { return !geq_p(v); }
void fp_from_limbs(fp *r, const uint64_t v[4]) { fp_cnt.mul++; /* a conversion is one Montgomery multiplication: charged as one field multiplication */ uint64_t t[4]; mont_mul_raw(t, v, PALLAS_R2); memcpy(r->l, t, 32); }
void fp_to_limbs(uint64_t v[4], const fp *a) { fp_cnt.mul++; /* charged as one field multiplication */ static const uint64_t one[4] = {1, 0, 0, 0}; uint64_t t[4]; mont_mul_raw(t, a->l, one); memcpy(v, t, 32); }
void fp_from_u64(fp *r, uint64_t x) { uint64_t v[4] = {x, 0, 0, 0}; fp_from_limbs(r, v); }
int fp_from_hex(fp *r, const char *hex) {
    uint64_t v[4] = {0, 0, 0, 0};
    for (int i = 0; i < 64; i++) {
        char c = hex[i]; int d;
        if (c >= '0' && c <= '9') d = c - '0'; else if (c >= 'a' && c <= 'f') d = c - 'a' + 10; else if (c >= 'A' && c <= 'F') d = c - 'A' + 10; else return -1;
        int pos = 63 - i;                       /* nibble index from least significant */
        v[pos / 16] |= (uint64_t)d << (4 * (pos % 16));
    }
    if (!fp_limbs_canonical(v)) return -1;
    fp_from_limbs(r, v); return 0;
}
void fp_to_hex(char out[65], const fp *a) {
    static const char hx[] = "0123456789abcdef";
    uint64_t v[4]; fp_to_limbs(v, a);
    for (int i = 0; i < 64; i++) {
        int pos = 63 - i;
        out[i] = hx[(v[pos >> 4] >> (4 * (pos & 15))) & 15];
    }
    out[64] = 0;
}

/* ---------- counted field ops ---------- */
void fp_add(fp *r, const fp *a, const fp *b) {
    fp_cnt.add++;
    uint64_t t[4], c = 0;
    for (int i = 0; i < 4; i++) { u128 s = (u128)a->l[i] + b->l[i] + c; t[i] = (uint64_t)s; c = (uint64_t)(s >> 64); }
    if (c || geq_p(t)) sub_p(t);
    memcpy(r->l, t, 32);
}
void fp_dbl(fp *r, const fp *a) { fp_add(r, a, a); }
void fp_sub(fp *r, const fp *a, const fp *b) {
    fp_cnt.sub++;
    uint64_t t[4], br = 0;
    for (int i = 0; i < 4; i++) { u128 d = (u128)a->l[i] - b->l[i] - br; t[i] = (uint64_t)d; br = (uint64_t)(d >> 64) & 1; }
    if (br) { uint64_t c = 0; for (int i = 0; i < 4; i++) { u128 s = (u128)t[i] + PALLAS_P[i] + c; t[i] = (uint64_t)s; c = (uint64_t)(s >> 64); } }
    memcpy(r->l, t, 32);
}
void fp_neg(fp *r, const fp *a) { fp z; fp_set_zero(&z); fp_sub(r, &z, a); }
void fp_mul(fp *r, const fp *a, const fp *b) { fp_cnt.mul++; uint64_t t[4]; mont_mul_raw(t, a->l, b->l); memcpy(r->l, t, 32); }
void fp_sqr(fp *r, const fp *a) { fp_cnt.sqr++; uint64_t t[4]; mont_mul_raw(t, a->l, a->l); memcpy(r->l, t, 32); }
void fp_pow5(fp *r, const fp *a) { fp t; fp_sqr(&t, a); fp_sqr(&t, &t); fp_mul(r, &t, a); }

void fp_set_zero(fp *r) { memset(r, 0, sizeof *r); }
void fp_set_one(fp *r) { memcpy(r->l, PALLAS_ONE_M, 32); }
int fp_eq(const fp *a, const fp *b) { return memcmp(a->l, b->l, 32) == 0; }
int fp_is_zero(const fp *a) { return (a->l[0] | a->l[1] | a->l[2] | a->l[3]) == 0; }

void fp_pow(fp *r, const fp *a, const uint64_t e[4]) {
    fp_cnt.pow_calls++;
    int top = -1;
    for (int i = 255; i >= 0; i--) if ((e[i / 64] >> (i % 64)) & 1) { top = i; break; }
    if (top < 0) { fp_set_one(r); return; }
    fp base = *a, acc = *a;                    /* leading 1 bit: acc = a, no operation */
    for (int i = top - 1; i >= 0; i--) {
        fp_sqr(&acc, &acc);
        if ((e[i / 64] >> (i % 64)) & 1) fp_mul(&acc, &acc, &base);
    }
    *r = acc;
}
void fp_inv(fp *r, const fp *a) { fp_cnt.inv_calls++; fp_pow(r, a, PALLAS_PM2); }
int fp_legendre(const fp *a) {
    if (fp_is_zero(a)) return 0;
    fp t, one; fp_pow(&t, a, PALLAS_PM1H); fp_set_one(&one);
    return fp_eq(&t, &one) ? 1 : -1;
}
/* Tonelli-Shanks with p-1 = 2^32 * q. Invariant: x^2 = a*t, z has order 2^m, t has order dividing 2^(m-1) iff a is a square. */
int fp_sqrt(fp *r, const fp *a) {
    fp_cnt.sqrt_calls++;
    if (fp_is_zero(a)) { fp_set_zero(r); return 1; }
    fp one; fp_set_one(&one);
    fp z, t, x, b;
    memcpy(z.l, PALLAS_Z_M, 32);                /* z = 5^q, order 2^32 */
    fp_pow(&t, a, PALLAS_Q);                    /* t = a^q   */
    fp_pow(&x, a, PALLAS_QP1H);                 /* x = a^((q+1)/2) */
    unsigned m = 32;
    while (!fp_eq(&t, &one)) {
        unsigned i = 0; fp u = t;
        while (!fp_eq(&u, &one)) { fp_sqr(&u, &u); i++; if (i >= m) return 0; }   /* i == m: t has order 2^m => non-residue */
        b = z;
        for (unsigned k = 0; k + i + 1 < m; k++) fp_sqr(&b, &b);                  /* b = z^(2^(m-i-1)) */
        fp_mul(&x, &x, &b);
        fp_sqr(&z, &b);
        fp_mul(&t, &t, &z);
        m = i;
    }
    *r = x; return 1;
}

/* ---------- Poseidon ---------- */
int poseidon_C(int r) { return 216 + 21 * r; }
static void mds_mul(fp s[3]) {
    fp o[3], t;
    for (int i = 0; i < 3; i++) {
        fp_mul(&o[i], &POSEIDON_MDS_M[i][0], &s[0]);
        fp_mul(&t, &POSEIDON_MDS_M[i][1], &s[1]); fp_add(&o[i], &o[i], &t);
        fp_mul(&t, &POSEIDON_MDS_M[i][2], &s[2]); fp_add(&o[i], &o[i], &t);
    }
    s[0] = o[0]; s[1] = o[1]; s[2] = o[2];
}
static void round_fn(fp s[3], int idx, int full) {
    for (int i = 0; i < 3; i++) fp_add(&s[i], &s[i], &POSEIDON_RC_M[idx][i]);
    if (full) for (int i = 0; i < 3; i++) fp_pow5(&s[i], &s[i]); else fp_pow5(&s[0], &s[0]);
    mds_mul(s);
}
void poseidon_perm_r(fp s[3], int r) {
    for (int i = 0; i < 4; i++) round_fn(s, i, 1);
    for (int i = 0; i < r; i++) round_fn(s, 4 + i, 0);
    for (int i = 60; i < 64; i++) round_fn(s, i, 1);
}
void poseidon_hash_r_fp(fp *out, const fp *nk, const fp *rho, int r) {
    fp s[3]; s[0] = *nk; s[1] = *rho; memcpy(s[2].l, POSEIDON_CAP_M, 32);
    poseidon_perm_r(s, r);
    *out = s[0];
}
int poseidon_hash_r(const uint64_t nk[4], const uint64_t rho[4], int r, uint64_t out[4]) {
    if (r < 0 || r > 56 || !fp_limbs_canonical(nk) || !fp_limbs_canonical(rho)) return -1;
    fp a, b, o; fp_from_limbs(&a, nk); fp_from_limbs(&b, rho);
    poseidon_hash_r_fp(&o, &a, &b, r); fp_to_limbs(out, &o); return 0;
}
```

### pallas_consts.h

```c
/* GENERATED by gen_c_consts.py from the organizer JSON; limbs little-endian, values in Montgomery form */
#ifndef PALLAS_CONSTS_H
#define PALLAS_CONSTS_H
#define PALLAS_INV 0x992d30ecffffffffULL /* -p^{-1} mod 2^64 */
static const uint64_t PALLAS_P[4] = {0x992d30ed00000001ULL,0x224698fc094cf91bULL,0x0000000000000000ULL,0x4000000000000000ULL};
static const uint64_t PALLAS_R2[4] = {0x8c78ecb30000000fULL,0xd7d30dbd8b0de0e7ULL,0x7797a99bc3c95d18ULL,0x096d41af7b9cb714ULL};
static const uint64_t PALLAS_ONE_M[4] = {0x34786d38fffffffdULL,0x992c350be41914adULL,0xffffffffffffffffULL,0x3fffffffffffffffULL};
/* q = (p-1)/2^32, odd */
static const uint64_t PALLAS_Q[4] = {0x094cf91b992d30edULL,0x00000000224698fcULL,0x0000000000000000ULL,0x0000000040000000ULL};
/* (q+1)/2 */
static const uint64_t PALLAS_QP1H[4] = {0x04a67c8dcc969877ULL,0x0000000011234c7eULL,0x0000000000000000ULL,0x0000000020000000ULL};
/* (p-1)/2 */
static const uint64_t PALLAS_PM1H[4] = {0xcc96987680000000ULL,0x11234c7e04a67c8dULL,0x0000000000000000ULL,0x2000000000000000ULL};
/* p-2 */
static const uint64_t PALLAS_PM2[4] = {0x992d30ecffffffffULL,0x224698fc094cf91bULL,0x0000000000000000ULL,0x4000000000000000ULL};
/* Z = 5^q, primitive 2^32-th root of unity (Montgomery form) */
static const uint64_t PALLAS_Z_M[4] = {0xa28db849bad6dbf0ULL,0x9083cd03d3b539dfULL,0xfba6b9ca9dc8448eULL,0x3ec928747b89c6daULL};
static const uint64_t POSEIDON_CAP_M[4] = {0x992d30ed00000001ULL,0x58dd1194094cf913ULL,0xedcb381fb5983723ULL,0x3ffffffffffffffeULL}; /* 2^65 */
static const fp POSEIDON_RC_M[64][3] = {
  {{{0x2d6110568f8fb1cdULL,0xe436f09787ae5fc6ULL,0x51ea32d50f7be93fULL,0x3ee3b205efa6ab5dULL}},{{0x5564975171925a88ULL,0x4ccc244f2b4cee87ULL,0xa473a9e22140ab94ULL,0x293983c6cd66b132ULL}},{{0x1650a1e8d6eb3b9dULL,0xe1d084ae973c80a4ULL,0xc6b0e48a821b7324ULL,0x26f40bdecf47ed19ULL}}},
  {{{0xc6687b9c41161a23ULL,0x7132cacb8362ca7aULL,0xd85a41c272c6bbb5ULL,0x201e196e95c1d5a7ULL}},{{0xfac81e29844529d7ULL,0x55cd21dd6e3519aaULL,0xdac6e75068b2d6e6ULL,0x1db160cfe68f1791ULL}},{{0xd0380768fd7d233eULL,0x1e9be9783f636613ULL,0x072a39e85b32c9c0ULL,0x12451bc216857272ULL}}},
  {{{0x28238cb2f9610a03ULL,0xa5bf3dbbb71c1a95ULL,0xcfa2634c3dcdc1cfULL,0x30d475d91c9d2660ULL}},{{0xe54edcbe9506d50dULL,0x6336d456820cd730ULL,0x62f946f09a61cd4cULL,0x3dbf6a7660d1c1f2ULL}},{{0xa1f0f09ab6b52ec7ULL,0xa0256009a9a655c0ULL,0x02d87cd8131e6863ULL,0x1d82928e0581f03dULL}}},
  {{{0xd40988e46aa0d84aULL,0xcb83b98a6c3311b6ULL,0x1faecd3d4f5ba6feULL,0x21816a2ace1e6ceeULL}},{{0x12966345b9eb55e6ULL,0xe7207d68cede2273ULL,0xc5e2cfe134e17a59ULL,0x3b77812fa31cbea0ULL}},{{0x7c6cf91aa5ec91b8ULL,0x788439799fc5e819ULL,0x420b62303e699297ULL,0x03cf4743b88562d7ULL}}},
  {{{0x62a23ec7246945beULL,0xf0ce22ea72865fbdULL,0x656887c5d7179774ULL,0x0387c6accf862ddbULL}},{{0x3a8498acade3e889ULL,0x11837e2c04524a39ULL,0x1d734b9714471abcULL,0x123cb78b6fa1e7f0ULL}},{{0xd9e655459801f98aULL,0xfc579cc290c7c6f9ULL,0x2027d70ac2d2c545ULL,0x347d84f327297c50ULL}}},
  {{{0x0c514cbe25cd5dceULL,0xecce789089b36388ULL,0xe8ae18e6cf5c2d28ULL,0x09508b80b79c153cULL}},{{0xf1c79b4f210c1577ULL,0x39d1fa61fe64ebd8ULL,0xb8d92fd604863955ULL,0x16356b23d117fcf8ULL}},{{0x075b151491dd1191ULL,0x61dc8c496394e6dbULL,0x3db07ac8572c1d58ULL,0x0cd7d3fd2c41152eULL}}},
  {{{0xf2f6633139c4b05eULL,0x01dbcb2916c3253dULL,0xf1172b5fa58201e9ULL,0x16ce288f5de472a7ULL}},{{0x74b411041f0f061bULL,0x119ca91c82f60867ULL,0x88a45446cea98b5fULL,0x3f947ecf9f672579ULL}},{{0x9bc2a35b9de62d46ULL,0x040c50a583d292a1ULL,0x1f62387715c339a0ULL,0x2b0e1ed4a55c9b51ULL}}},
  {{{0x0988c91b9e85fef9ULL,0xe8ad133faa5d1bcdULL,0xd8df562e7b09d6efULL,0x0ce401a7279eeb38ULL}},{{0xc4dfd87b16cb67c7ULL,0x63d16458323b64bcULL,0xc8c653cf8e63bcccULL,0x11242b4450a3daa4ULL}},{{0x6768a64cd32ee7f7ULL,0xc2e49f96bbd21fb0ULL,0x97aae974ebac14cbULL,0x01d1a1069ea732f8ULL}}},
  {{{0xd11a4d50cdf5c831ULL,0xf0141a1730a04151ULL,0x4839556e137af540ULL,0x337fc238de198aacULL}},{{0x65126e84b58b3ba7ULL,0xc8d56c47b3b29eeeULL,0x8f7755c67ad08f38ULL,0x032b374daf0f5daeULL}},{{0x03c37d36570461bdULL,0xf7af83659d08e8f8ULL,0x5ab5a972d3ed3a2cULL,0x3ea0dc7d347f4499ULL}}},
  {{{0x6c9388c1bf9426b6ULL,0x6ef2023f27f48878ULL,0x4858081b3f9d5fc7ULL,0x022a53a4a03a61b2ULL}},{{0x8d8bbf6d29f2c488ULL,0xf1fb6efb14f6c308ULL,0x12566c68cdf47685ULL,0x2874c6e0c2f51250ULL}},{{0x0cbd4d8959832848ULL,0x0be4c3aaeae1eec8ULL,0x8ff6a34de0e0041bULL,0x35a497e0ae1c0c6fULL}}},
  {{{0xf265123421944696ULL,0x58c83e93fd718498ULL,0xf5d679bbfa9b691dULL,0x16394bccd2d2fddaULL}},{{0x6b0b7673c8d01fe1ULL,0x43d92fddf33b2e84ULL,0xc2c2fb35e711d5baULL,0x3310e80bcf0c079cULL}},{{0xba2001a87d410461ULL,0x92db1732f98ac5bfULL,0x46b53d2f258b21a0ULL,0x2431dc11acaf9487ULL}}},
  {{{0x4e5eac0c7809dac9ULL,0x88d278a88757b06dULL,0xb1caa105e8cfd525ULL,0x38c5e465b0998789ULL}},{{0x8d582cd16028d0b6ULL,0x02f5f6f2049341fbULL,0x14da884cd65b6d4cULL,0x175b5e71ccbd92ccULL}},{{0x7a4f279b84faae3fULL,0xdc9cf712aa7020eaULL,0xd282adb6f153c7ceULL,0x3dc87f51bee14157ULL}}},
  {{{0x54cf83685b98d9ecULL,0xf982055b2e3f539fULL,0xa9150eebebecca51ULL,0x101de276dcdc3feaULL}},{{0x07ff3281e556dffaULL,0x8e411f5f9f08c47aULL,0x901151014e2336c7ULL,0x051670efbebe0450ULL}},{{0x9e49643f069395b7ULL,0x28bf9db3e38928cdULL,0x8c02c832008df673ULL,0x079d4a1265f1f9b8ULL}}},
  {{{0x174d2c5549935069ULL,0xf449d64ba7afd980ULL,0x17489be3cbeb8217ULL,0x3dde70f1a49ecc6cULL}},{{0x7dfd80ab7fad4deeULL,0x8f7d70f1057b7365ULL,0x432c8e8ae0ea2f2dULL,0x21a4f21cbad39e96ULL}},{{0x97383a22729d1abaULL,0x4120a9e5df48c0aeULL,0x0ac4c5efc2eedad4ULL,0x1b96fd1670bdf887ULL}}},
  {{{0x663798be9e2ca816ULL,0x74a1d330e5c2746dULL,0xaf106b2043e0b1cdULL,0x1d3b129ea32c0690ULL}},{{0x623d1657253b3822ULL,0xde6cd3acc6c1e3daULL,0x1bbcb5725404e77dULL,0x1555343383b9e912ULL}},{{0x5e942b15b6542262ULL,0x99c8b631c5e985c4ULL,0x22cd0b12f24838eaULL,0x342e25680ac0f457ULL}}},
  {{{0xacee1be8258f1974ULL,0x330f1daa7a0a82d3ULL,0x30cf05803e57f42fULL,0x05af97ff16360de2ULL}},{{0xf60d13bc70fb7261ULL,0x89323aa335da65e0ULL,0xa230cf39306ada27ULL,0x37ec8d60f94c0e00ULL}},{{0x77cb61b22f0fef36ULL,0x97b9c176aa4f29dcULL,0x753951ba534b64ccULL,0x39d864f4db0d66e5ULL}}},
  {{{0x1c93a280de7e6390ULL,0x89bbe99192d5942bULL,0xd298630838ac97b4ULL,0x1fdee9515ec23733ULL}},{{0x1b1500ea3ea52e7cULL,0xab66b5200e504be8ULL,0xf2ca2fc2dd1238ceULL,0x2e99ac0058887a8eULL}},{{0x797a75c017355c08ULL,0x95753d5fbfe4b639ULL,0x99d90146a1022ee1ULL,0x18c6c282437c0106ULL}}},
  {{{0x28c41cb0f6a427aaULL,0x7a6274209547e747ULL,0x409958bab0ce8004ULL,0x0f5c9a21669c3561ULL}},{{0x4f458041d5a49e9aULL,0x70bf9be212724995ULL,0x16bb868a425b1357ULL,0x11bbfdbd72e6c273ULL}},{{0x840d988bb266eb39ULL,0x32ee4645ac430194ULL,0xdf94525d6b695073ULL,0x26f7032e169d741eULL}}},
  {{{0xed032a7242155f1cULL,0xd3bf87a6d0fc1c34ULL,0x6e6b7f2bba883e7aULL,0x03bee947acf8d869ULL}},{{0x54124791da75f84cULL,0xdea3fdd86d09154cULL,0xa8b1b78ee689124bULL,0x08cc569a704f8ae7ULL}},{{0x16e420feed279927ULL,0xd4e9f90a2430cadeULL,0xbda76f8c724ed3c4ULL,0x26f0c2eb7941a2edULL}}},
  {{{0xfa8bcd50c49a6dc1ULL,0x1b75bef3f3b40443ULL,0x16306d7f83e6e86fULL,0x2cb265185a682f74ULL}},{{0x816198532054502fULL,0xa53e572f12c3401fULL,0xe9a8f617740903c3ULL,0x2c9ba61ca6f41275ULL}},{{0xf5b6a307021d72c4ULL,0xf9b09e3b204957faULL,0x1ef85c62ca5473eeULL,0x0efc66dcec9a30aeULL}}},
  {{{0x005b369d1ddec201ULL,0x1a842b0d7196bbe6ULL,0x737adf896a50cea4ULL,0x236df79cb9f4188bULL}},{{0xea5b61d7bd606ab0ULL,0xccb039d4615a540eULL,0x1408af70b00d1a59ULL,0x225863cd3b10bb9dULL}},{{0x6cb2f4bcc26de564ULL,0xbb358e5aee7406abULL,0xf08ffcbb81863becULL,0x00f144f53402205fULL}}},
  {{{0x47dac6922bd0e686ULL,0x7d618f7ba9d32c8eULL,0x6118919ff121628cULL,0x074faa94927b7786ULL}},{{0x3af193a3ff7b9d4dULL,0x5b4be86fcf9052b0ULL,0xa9433b495aa64416ULL,0x041c30de6dcc571eULL}},{{0x3d90f898029f92e2ULL,0xfcbb9e4743c48e1dULL,0x20bc4ddedcf505afULL,0x0ce8a49fa10949e7ULL}}},
  {{{0x6bb524c3db961189ULL,0xe93f7a4d2c5cd069ULL,0xc7c572085a58c1f2ULL,0x157be04d9af4f4b7ULL}},{{0xcce74e4ac292398dULL,0xaed371d912fb1d56ULL,0x356e0c2dbf7bc066ULL,0x3514dcf22466a19fULL}},{{0xfd1e5928b50de13cULL,0x00f1d7fb3cb6d5ffULL,0xfe3bd8a8f595d931ULL,0x2aef30e01461acebULL}}},
  {{{0xa86cd7f133554ebbULL,0x094a97d9d8908309ULL,0x3de9cf716c0e5531ULL,0x2a215295d3b86a1cULL}},{{0xd53c009bb1e61c5cULL,0xfb9b2a40c066fa76ULL,0xfc69157a958ea7d9ULL,0x2a396665f94e134fULL}},{{0xf86e48d38ebb1402ULL,0x06e4f55e6bfb3e89ULL,0x16bf492bbf874eb3ULL,0x335d71a30027eccdULL}}},
  {{{0x1e4bb73ffb93a6d1ULL,0x9ef465a03f553915ULL,0xa986466f8cb39340ULL,0x344b522709d83fd6ULL}},{{0x54d1385a73cedc14ULL,0x554f9d50f1aa4237ULL,0x6c40c2c46e70eb08ULL,0x08d14481b53d311cULL}},{{0x1424438d34dfc1daULL,0x2409171b46a1ca37ULL,0x1a1c4cfb701efcc3ULL,0x3238d087fe0f487bULL}}},
  {{{0xe4e41151ef95cfa8ULL,0x5ac9a18bf328f9a7ULL,0xa74bc957b4f0312fULL,0x2a7229e81bd17e27ULL}},{{0x128b64e508a63bd9ULL,0xbc72e63f546c4584ULL,0x88cf7accb6e0e0eeULL,0x113c3d59a596d700ULL}},{{0xf4d7b2de93df79c1ULL,0xd48511fd9b630fa2ULL,0x66d2195a8ed94ca5ULL,0x1c0c0ca45eee2c44ULL}}},
  {{{0x466d86d03c2466caULL,0x8227a59ab7462664ULL,0xd2fd28964ffc5f0eULL,0x047b0867cd0bb8bcULL}},{{0xd789d21c1d4ea83cULL,0x7401f29ebae79841ULL,0xe0abd0eb46b46cb8ULL,0x28e0786cd4de5a8fULL}},{{0x7402eeab3141e20fULL,0xd768b71e6068c79bULL,0x3db2195fe3a15590ULL,0x2ae0bdb635468021ULL}}},
  {{{0xc16e17aec4c8c257ULL,0xcbe2e0daf07542ffULL,0xbfe62521350c02fbULL,0x1228614aa1224324ULL}},{{0x75e7f93077ae107aULL,0x4393dd80790be351ULL,0xdff377ea2fa44416ULL,0x1e8508e864d3a7c5ULL}},{{0xb1ec20078a1957fdULL,0x763ab46a70baa519ULL,0x7738685a419fd1cbULL,0x2a5e0a5a9db64745ULL}}},
  {{{0xc22212c67483d82eULL,0xa75cc24295d6ff8dULL,0x7992eb54a6a2ed5dULL,0x07404560d0b2cbd5ULL}},{{0x2a285911ee339ba5ULL,0x8893e0badb13c939ULL,0xd83525d7431b9b62ULL,0x25f63b980e96e6dbULL}},{{0xa15a39ed0b3d0589ULL,0xd368b459a4b900e0ULL,0x4efa56d549364219ULL,0x0b5ca2beedd7dd3eULL}}},
  {{{0xeb7ba4127d2e6354ULL,0x6986145a2941fb14ULL,0x0e3e7c6c97a14312ULL,0x1ed53f1aa1bf808fULL}},{{0xaf8ab4c0d2b2669dULL,0x7e7a7326eb971e3fULL,0xa2d3848e9ce2fc69ULL,0x29ea52e7093a43d4ULL}},{{0x1e72622bdb4569a9ULL,0x874356996d93fcdeULL,0x5c7c464758b32bc2ULL,0x105fe2acbcc84897ULL}}},
  {{{0x0653a67e86f62c0fULL,0xda058f0b6767498aULL,0xa49ef164a0280442ULL,0x348a3f44e29a1db3ULL}},{{0x4ebc09df098dddf4ULL,0x7953e2582fc1806cULL,0x4c7c4749054887c8ULL,0x0ea7f29878781fb8ULL}},{{0x9e9e28ff373a00a1ULL,0x59d68a2c32f0aeaeULL,0x030aa50eb0d116f4ULL,0x265063100e234ee0ULL}}},
  {{{0xc65436d24cba466aULL,0x461c6791d1c4df7bULL,0x44a880f485ffa101ULL,0x3fbc3cf75118c62eULL}},{{0xd77ac655ca67b1c2ULL,0x76d88fda6b1d115cULL,0x089c758c1ba6ef20ULL,0x0964db39bd4b200bULL}},{{0xbd5667e04c034a11ULL,0x5d4c63fffa29c3a1ULL,0xf6831d76df36eaa1ULL,0x255644c108880d6dULL}}},
  {{{0xafa80ea9d8392946ULL,0xb374fe3c3d852b90ULL,0x6ac7be0421200289ULL,0x20e4c096c4dd72e6ULL}},{{0x7896f449e943831eULL,0x1ce40ea3c4383e92ULL,0xb49ab8f65a18dfb3ULL,0x022f6ae3e0d1f236ULL}},{{0x3befcfdbe8dd042cULL,0x1f23c41b8459e28cULL,0x9d3df3e0c372ff8aULL,0x18dc26fa862b191eULL}}},
  {{{0x56dd436505fd7a95ULL,0xde6df28980a2b7d9ULL,0x0363df341e40f38bULL,0x07e2bca200e16abaULL}},{{0xd411d472d8dc23daULL,0xf50cfab4071be3cfULL,0x3c259a5e3e76eb62ULL,0x0ac0b7df209f51acULL}},{{0x5ed3556cb6eccdaaULL,0x5a77f234139d70b3ULL,0xfcb189da416e3bcaULL,0x0cafd03316e3da67ULL}}},
  {{{0x3ded6d76360a45beULL,0x6c429cb169faa590ULL,0x2fb017c34a83a077ULL,0x31f542859f15f500ULL}},{{0x3429130c2c719a28ULL,0x2c9ef140b71e34edULL,0x483fc18d0a310a87ULL,0x1495571d0705997cULL}},{{0x3af7365d394648aeULL,0x5cf1b21e24262136ULL,0xc0fc62acf9bb6f72ULL,0x1115c26a2fa746d9ULL}}},
  {{{0x8099beda71efd72fULL,0xd36c358a6cb42b28ULL,0xeec3d42dc5d22579ULL,0x22193d634f4398d4ULL}},{{0x69fa4c8431c72241ULL,0x3d493a2870de9ecaULL,0xfa85379fa7f96e96ULL,0x06ed1793aac4bac5ULL}},{{0x469e500151fe112eULL,0xf15b462bf229e21fULL,0xf700e5a684cc210eULL,0x208c794ee061495bULL}}},
  {{{0x42e1de787c5ac045ULL,0xdaf7f483c5ac2542ULL,0x3a179e90ac57dc06ULL,0x3ccede2a70073e55ULL}},{{0x9907bebdd515efcdULL,0x5c5759cc9d41d88aULL,0x3674aac584e9815eULL,0x256eccb4ae6815a8ULL}},{{0xfbecb087cd94ed86ULL,0xe2c856bd76367ef6ULL,0x4eb80ed90b2de128ULL,0x259f3b2f4d72a341ULL}}},
  {{{0x8aee7138a3e493efULL,0xc097e3916e39d301ULL,0x3f4edaab5fade903ULL,0x26341785bebb55d1ULL}},{{0x81743dbd685bfc78ULL,0x51e1df5405018bb4ULL,0x5e7f09f43fab73dcULL,0x300dc575584e1165ULL}},{{0xcf5e72012088079fULL,0x5ee47f6039ea45b0ULL,0x1376a4ad287da55cULL,0x15c592ab8709a775ULL}}},
  {{{0xd1ba83ae61ab349cULL,0x54c4ebfa46c6c5ddULL,0x6811f417646c4a9bULL,0x0304e5f3b22fd1e6ULL}},{{0x96b0a28615104eebULL,0xddc28384fa498de1ULL,0x2e588de186363997ULL,0x35279da4cf2bc018ULL}},{{0xd0533b7b914aa30eULL,0xf91091f7f642e389ULL,0xe768cc728d9ffd9fULL,0x3512143a077d0fa6ULL}}},
  {{{0xa64b6584aa7777b6ULL,0xa9ecd008c97413bdULL,0x42db693e89469246ULL,0x000f9bd1021c5922ULL}},{{0x0208b8d66e15fe3bULL,0xeb7cb55bbc327ae8ULL,0x63a2418e20a3ba6cULL,0x38a5ea6f82db3d5dULL}},{{0x9a649745f40e953eULL,0x9d6406d52cb622f5ULL,0x200a4cbd0f1f267cULL,0x3db51a34b6e9fe06ULL}}},
  {{{0x17c83056e2c382a1ULL,0x2f4c8b882d658eb4ULL,0x96acd13fcc26bf82ULL,0x000c6a1b1bf90012ULL}},{{0xf616d545a5d3e939ULL,0x2af7464619d365cbULL,0xf097308d468c947dULL,0x291ffc707a48e2ccULL}},{{0xd3b637e65a834971ULL,0x8fa7365afde54fe7ULL,0x118cc5ff60f24404ULL,0x1430b62cbd021f4aULL}}},
  {{{0xab3d6c0df3ce0ca0ULL,0x08144b4c79d86499ULL,0xf91d2462d75a2286ULL,0x2bf52870c017cf4eULL}},{{0xe5e5488d5162898eULL,0xe83c6c0ca21e9962ULL,0x66f17a5cce9bd5eeULL,0x0faa86932fc9ec52ULL}},{{0x6a601060296db14dULL,0xecf3cf47c1dc4442ULL,0x6a950536b5584542ULL,0x313de4b333fc8118ULL}}},
  {{{0xc2bb2bdb161c0d43ULL,0xe42240232ae44172ULL,0x305435bec7528b04ULL,0x2da4e7173aee4d48ULL}},{{0x923370757c286129ULL,0xbf9fcef7fa21e1f3ULL,0x0e1971e6add36a32ULL,0x05f07747dffb6336ULL}},{{0xb63765a7f3c491d9ULL,0xc6da1f9e3e9828c7ULL,0xde242a4e2279090dULL,0x2cca495816249692ULL}}},
  {{{0x1ff64be92cab7091ULL,0x3d79404b46d72eb9ULL,0x1710f1c5af14541aULL,0x0ebaf248a381fe31ULL}},{{0xa40aa7f2f4be8e45ULL,0x135a66ac8749ce1cULL,0xd8d76ea87865c570ULL,0x044ec20c80c90b04ULL}},{{0x4a9da72cba665450ULL,0xd5295d8e27bb7bfbULL,0x3626ca8c336dd990ULL,0x022408a1fb0b3800ULL}}},
  {{{0x8446ea40f76089b3ULL,0xdbfa50f0a581e128ULL,0xd7685cd42f8f7c21ULL,0x398f3c2662df6e9aULL}},{{0x37d44d6ed12e5836ULL,0xdd62ee99a8b6cc55ULL,0xaf6d348d1857a659ULL,0x1f9c9041980969afULL}},{{0xf749702efd480758ULL,0x323710fe973ef206ULL,0xddb2efafff6e26bfULL,0x3281013f35baa4d1ULL}}},
  {{{0x36f8bf09755e3fd1ULL,0x5d77e2be7cd25b26ULL,0xb3f18051ec66d481ULL,0x228b840f19b7f6edULL}},{{0x1e20bd7e9007dc99ULL,0x7f9c083ce884876dULL,0xb113ce50640f20f6ULL,0x2bf716d6b3cd9a18ULL}},{{0xe0f986df949e09f8ULL,0x32d8dd9249948d2eULL,0x9ae905c32961e96fULL,0x30553eb90e4d277aULL}}},
  {{{0x2acddfb558ce6fd8ULL,0xc70f8fcddfdb34a1ULL,0xfa66e72c6937e86fULL,0x385df4d2ddcdcaa5ULL}},{{0x3e7465e402206318ULL,0xf6ead3f9d9e048b3ULL,0x619112a188adb41eULL,0x2c34febcf9def460ULL}},{{0xe8a7c82fa2625b3fULL,0xaebb23cc8147e2bdULL,0xf587afa348f34bf0ULL,0x07ccc87a97eee0b3ULL}}},
  {{{0xd679b84eef1994b9ULL,0x7def28d56667062cULL,0xac3068742ec64b40ULL,0x14479d04a6999fefULL}},{{0x1bf627000bfe0e4aULL,0x1c54cb5d1844ccffULL,0x76ba72dfe568a18aULL,0x1eb61f5d4af67fbdULL}},{{0x48f5e53e337b002aULL,0xa2cd1072d615602fULL,0x6bb93f9dad34bed7ULL,0x320e9200e22d4464ULL}}},
  {{{0x5aa93dae91a2e4b9ULL,0xfaacb53728337d8aULL,0x1081dbb00247523bULL,0x397bf21666510308ULL}},{{0x8f7f76f47d9ff019ULL,0x24de8ffa0fad4008ULL,0x2018e79b576a6bc7ULL,0x158acea556828e27ULL}},{{0xe905f10b227bbf42ULL,0xc2edbfc5a426c09fULL,0xd95d18ff73154263ULL,0x040333330a351778ULL}}},
  {{{0x91a0adc20b096a81ULL,0x8ed3f92a943f4990ULL,0x09dca1eb774a58aaULL,0x3190de39a08e30d0ULL}},{{0xa186477461610158ULL,0x49dcf00c9a3f4cdcULL,0xc24bd4292b6300a8ULL,0x2353ebbae73e6b0bULL}},{{0xd86fe6c3fd5d72d6ULL,0xcb092c676b2faf59ULL,0x41de6a751b2ab6b8ULL,0x36d1c42ec123b236ULL}}},
  {{{0x6eeb8c14a580493fULL,0xa63fafe1762d0433ULL,0x2535874ab3d5feb7ULL,0x3f9fd0c9caf16f44ULL}},{{0x097b1331d5d5fdcdULL,0xb69a099bd2707e4bULL,0xa00d654aab61139bULL,0x04a51f72fbc8f91eULL}},{{0xec1ba969b57bc21aULL,0x757b333a7ffa3b3dULL,0x0e597273fe4ac666ULL,0x114d73316180d61bULL}}},
  {{{0x042ec88c94422adfULL,0x84669dfab8f97048ULL,0xdcc347c19ad69842ULL,0x293316fbfcb11e39ULL}},{{0x63d9ab3880316efeULL,0xd06d752adf2b43fcULL,0xa236c0995704aa60ULL,0x286ce110716c2974ULL}},{{0x25fd65694898efb4ULL,0x99cb620dfc63fbcdULL,0xf3a0a1e1aedec074ULL,0x097462528778299bULL}}},
  {{{0x418c3f6d880e3244ULL,0x20a933100425e4d5ULL,0x5366e37bd79dd77dULL,0x1c5640c60b10f088ULL}},{{0x062556e677ce1aeeULL,0x551bb969a99a27d8ULL,0xbd64e65f6d50ce56ULL,0x3670f79b1ebd37eaULL}},{{0x6340a6e40b2cb449ULL,0x75a66980082192d0ULL,0xf26997d2e59968b8ULL,0x1ba8ef4ddba030a2ULL}}},
  {{{0x9e81ed6bcca99ca8ULL,0xe283e6741c1c8c1aULL,0x4dcbab4c903e7d6cULL,0x144287df706d7d35ULL}},{{0xf307d19656785140ULL,0xf2359f3af40af740ULL,0x073120eaab4c104dULL,0x372a560cedb19147ULL}},{{0x0917ef782f366a32ULL,0x118e0d62997e0761ULL,0x85a794632bd1186eULL,0x3fd8af8f75a55735ULL}}},
  {{{0x45f1327d29d5bb47ULL,0x1d267c203c076406ULL,0x54568d3ebb89dbacULL,0x050c1e7fd4e0840aULL}},{{0x8918a0f53d47ef87ULL,0xd801c477ffe38754ULL,0x6f614c3c03eab522ULL,0x3e22c9f862e9d961ULL}},{{0x0a6c3b558ff7fb9dULL,0x916c06f103a297bfULL,0xfe331bfa4f477e45ULL,0x02fda085e0882d39ULL}}},
  {{{0xe00d560c1922bd80ULL,0xbe5fb99f7823e7ceULL,0x9b8ab20ee58d07d2ULL,0x3cf282a530973229ULL}},{{0x61f5e4a62789d305ULL,0xe79e5db989d235c2ULL,0x779fd5723b0e4c8cULL,0x1fb84c68e272aacdULL}},{{0x9f8bc8af370f0e1fULL,0x628b777da9608e7aULL,0x56f3fce27af86d3dULL,0x3ed0ea844bce3f7cULL}}},
  {{{0xa81ca9ad3596718eULL,0xa2e243ebc26d8786ULL,0xbdd0c75e49311133ULL,0x0491f56bad943b95ULL}},{{0x662a89747f07eb48ULL,0xbfd2949f2198be29ULL,0x61faee803ba6ad21ULL,0x0d92b19df57965e5ULL}},{{0x74c0170dcb26b9a3ULL,0x6e043841ae89ad9cULL,0x9c21986513bb6c95ULL,0x32c850785ef8c550ULL}}},
  {{{0xed4d002f16bc787fULL,0x06ebf8cb07196aa9ULL,0x14eb45e365573e2bULL,0x25032cef4a7000efULL}},{{0x3b118891deafe0c1ULL,0x13f9c32f82aa94f5ULL,0xa02a82d122209fb7ULL,0x1ce89d10d60cb6f5ULL}},{{0xf371d6ce33fea695ULL,0x5505eca4ffdb4f3aULL,0x2c1c430f4a00cc14ULL,0x18679130f2053d1bULL}}},
  {{{0x8f93a25b2e5c3ac9ULL,0xf65309c16f7c2122ULL,0x448ec71a1bb9c43fULL,0x1c9901bfdaead7bbULL}},{{0xce3903ea34b01eb4ULL,0x3743ef7a61a75b0dULL,0xc4b3b804343ab52cULL,0x21525c6921c10348ULL}},{{0x3e58ceccf33d9fd6ULL,0x0a4405f0f3f9ecddULL,0x5e439182f7d467e3ULL,0x2fdbb7666a8d4e93ULL}}},
  {{{0xd95c47374d92d769ULL,0x6e7a4d28152762eeULL,0x70aca0ccc8b1e64cULL,0x00224355557620cdULL}},{{0xd546a4caccd86c58ULL,0x94e61f808ca9e38fULL,0xd4dcc0ca96cc3b32ULL,0x19e80175f12ee906ULL}},{{0xdd1c43055a2df184ULL,0x21ea7e74be932b7bULL,0xeb9bd9f6301efde3ULL,0x204f1be7c3153361ULL}}},
  {{{0x669a1bfa4452e5b9ULL,0xb50119f9ba5913e4ULL,0x376e862381f50e26ULL,0x2fb4218313d636abULL}},{{0x79c6708a2d8292c2ULL,0x2684a5342d6e29c4ULL,0x77efae4ea0f85e94ULL,0x26a86c00b42234b5ULL}},{{0xacb8a62ec21f1790ULL,0xa532d1c96fd777b0ULL,0xbce6beb99cd715c5ULL,0x2205f95b96860426ULL}}},
  {{{0xeea18d332c6ba201ULL,0x7e49750fe17b0c48ULL,0x84b958e355658851ULL,0x1af476c6c11beb7cULL}},{{0xac7444171b9ed2a4ULL,0xb13b491258203302ULL,0x7bbd82c67d980d63ULL,0x288fef4833b6612bULL}},{{0xdb2f5426a3ce3a28ULL,0xe35f66b7b35fd095ULL,0xc2911efe8acaa8d3ULL,0x20adef5e2b2bc83fULL}}},
  {{{0x668c5c60dc165271ULL,0xa20833455f8c9082ULL,0x7ea98ee735477650ULL,0x3742df583c401d58ULL}},{{0x76bb56ba0777dd32ULL,0x57ae5691adfd5bb6ULL,0xc25cd5eaaad89961ULL,0x0ba64c73d78f268aULL}},{{0x77f195a810966117ULL,0x5a4fa67cbe740274ULL,0xc195daea12525beaULL,0x116979774227425cULL}}},
  {{{0x5d58cfd09c2210bbULL,0x4ba345d05d37c73aULL,0x6e8d9dd33f2a5189ULL,0x1a0e98c3ef88d4cfULL}},{{0x561643bef1c2f375ULL,0xd28ed380885331acULL,0xba76d3ad613a46f5ULL,0x3ef76bf14ed05706ULL}},{{0x0fe0d46abf50f962ULL,0xb8c8c797af9d04b6ULL,0xd19d4f33430a128fULL,0x11ffb1bc451c07d1ULL}}},
};
static const fp POSEIDON_MDS_M[3][3] = {
  {{{0x7c1a669d208e8b4dULL,0x5f51868647bdf2a3ULL,0x00fcf9354819f613ULL,0x3103a7de3b678ebdULL}},{{0xd02c6b7336d40cfaULL,0x3a1a0851864fb4a7ULL,0x2282de236a32af60ULL,0x0e799762bd549615ULL}},{{0xb3624a21289b4249ULL,0xca6c5877b9c3c7c5ULL,0xb02a2a0100ebb202ULL,0x117cb780c908530aULL}}},
  {{{0xe3ff3f5c313a6a34ULL,0x51c6f61bd721544dULL,0x8ed31b47cae66704ULL,0x02087f41039c75bbULL}},{{0xd2f9d522444ac1a0ULL,0xe69ac4d3b9d1c5a0ULL,0x6edec07987aaee83ULL,0x1e43c65722df71bdULL}},{{0x10a0d86e38d77e7bULL,0xf0b93da384af65e0ULL,0x62ed3679f9a91794ULL,0x2345494383dd3fb8ULL}}},
  {{{0x1ff15b66b7bbe66dULL,0x75ecdd64110a734fULL,0x78f0280d37007108ULL,0x376408280c7418bcULL}},{{0x934d00845da6461dULL,0x930aa4624cdae4b4ULL,0xdcd1ebac0098612dULL,0x2de64334636be38dULL}},{{0x0f957fede68e9322ULL,0x14ac4b874d7324dbULL,0x4007b97b032e6d5dULL,0x22011675ded37456ULL}}},
};
#endif
```

### sysio.h

```c
/* Minimal standalone Linux x86-64 I/O & memory primitives so the statically linked binary
 * has ZERO glibc/libm bloat (~35 KiB text+data instead of ~1 MiB). */
#ifndef SYSIO_H
#define SYSIO_H
#include <stdint.h>
#include <stddef.h>

#ifdef USE_LIBC
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static void sys_write_fd(int fd, const char *s, size_t n) { (void)fwrite(s, 1, n, fd == 2 ? stderr : stdout); }
static void sys_exit_proc(int code) { exit(code); }
#else
static long sys_syscall3(long nr, long a1, long a2, long a3) {
    long ret;
    __asm__ volatile("syscall" : "=a"(ret) : "a"(nr), "D"(a1), "S"(a2), "d"(a3) : "rcx", "r11", "memory");
    return ret;
}
static void sys_write_fd(int fd, const char *s, size_t n) {
    while (n > 0) {
        long w = sys_syscall3(1, fd, (long)s, (long)n);
        if (w <= 0) break;
        s += (size_t)w; n -= (size_t)w;
    }
}
static __attribute__((noreturn)) void sys_exit_proc(int code) {
    sys_syscall3(231, code, 0, 0);
    for (;;) {}
}
void *memset(void *s, int c, size_t n) {
    unsigned char *p = (unsigned char *)s;
    for (size_t i = 0; i < n; i++) p[i] = (unsigned char)c;
    return s;
}
void *memcpy(void *dst, const void *src, size_t n) {
    unsigned char *d = (unsigned char *)dst;
    const unsigned char *s = (const unsigned char *)src;
    for (size_t i = 0; i < n; i++) d[i] = s[i];
    return dst;
}
int memcmp(const void *a, const void *b, size_t n) {
    const unsigned char *p = (const unsigned char *)a, *q = (const unsigned char *)b;
    for (size_t i = 0; i < n; i++) if (p[i] != q[i]) return (int)p[i] - (int)q[i];
    return 0;
}
size_t strlen(const char *s) { size_t n = 0; while (s[n]) n++; return n; }
#endif

static size_t cstr_len(const char *s) { size_t n = 0; while (s[n]) n++; return n; }
static void out_fd(int fd, const char *s) { sys_write_fd(fd, s, cstr_len(s)); }
static void out_str(const char *s) { out_fd(1, s); }
static void err_str(const char *s) { out_fd(2, s); }
static void out_u64_fd(int fd, uint64_t v) {
    char b[32]; int i = 0;
    if (!v) b[i++] = '0';
    else while (v) { b[i++] = (char)('0' + (v % 10)); v /= 10; }
    char r[32]; for (int j = 0; j < i; j++) r[j] = b[i - 1 - j];
    sys_write_fd(fd, r, (size_t)i);
}
static void out_u64(uint64_t v) { out_u64_fd(1, v); }
static void out_nl(void) { sys_write_fd(1, "\n", 1); }
static void die(const char *msg, int code) { err_str("FATAL: "); err_str(msg); err_str("\n"); sys_exit_proc(code); }

#endif
```

### arena.h

```c
/* Exact orchard-field-ram-v2 operation counters and static .bss arena allocator,
 * preserving accepted 86ebd942's strict LD(n) = +n ld +n ctl and ST(n) = +n st +n ctl rules verbatim. */
#ifndef ARENA_H
#define ARENA_H
#include "pallas.h"
#include "sysio.h"

typedef struct { uint64_t ld, st, ctl, rnd, perm; } xcnt_t;
static xcnt_t X;

#define LD(n)  do { X.ld  += (uint64_t)(n); X.ctl += (uint64_t)(n); } while (0)
#define ST(n)  do { X.st  += (uint64_t)(n); X.ctl += (uint64_t)(n); } while (0)
#define CTL(n) (X.ctl += (uint64_t)(n))
static inline void loopc(size_t nel) { X.ctl += 3 * (uint64_t)nel + 2; }
#define INV_CTL 2310

typedef struct { uint64_t add, sub, mul, sqr, ld, st, ctl, rnd, perm; } snap_t;
static snap_t snap(void) {
    snap_t s = { fp_cnt.add, fp_cnt.sub, fp_cnt.mul, fp_cnt.sqr, X.ld, X.st, X.ctl, X.rnd, X.perm };
    return s;
}
static snap_t snap_sub(snap_t a, snap_t b) {
    snap_t d = { a.add - b.add, a.sub - b.sub, a.mul - b.mul, a.sqr - b.sqr,
                 a.ld - b.ld, a.st - b.st, a.ctl - b.ctl, a.rnd - b.rnd, a.perm - b.perm };
    return d;
}
static uint64_t snap_arith(snap_t s) { return s.add + s.sub + s.mul + s.sqr; }
static uint64_t snap_total(snap_t s) { return s.add + s.sub + s.mul + s.sqr + s.ld + s.st + s.ctl + s.rnd + s.perm; }

/* Static .bss arena allocator (exact 86ebd942 free-list block design, zero dynamic heap syscalls). */
#ifndef ARENA
#define ARENA 26214400
#endif
typedef struct { size_t size, prev, used, pad[5]; } bhdr_t; /* 64 bytes */
static char arena[ARENA] __attribute__((aligned(64)));
static int arena_ready = 0;
static size_t mem_used = 0, mem_peak = 0, arena_hwm = 0;
static size_t mem_live = 0, mem_peak_live = 0, mem_peak_pay = 0;

static inline size_t ldz(const size_t *p) { X.ld++; X.ctl++; return *p; }
static inline void   stz(size_t *p, size_t v) { X.st++; X.ctl++; *p = v; }

static void *xalloc(size_t bytes) {
    size_t pay = (bytes + 63) & ~(size_t)63; if (!pay) pay = 64;
    size_t need = pay + 64;
    CTL(6);
    if (!arena_ready) {
        bhdr_t *h0 = (bhdr_t *)arena;
        stz(&h0->size, ARENA); stz(&h0->prev, 0); stz(&h0->used, 0);
        arena_ready = 1; X.st++; X.ctl++;
    }
    char *p = arena, *cand = NULL; size_t csz = 0;
    for (;;) {
        CTL(2); if (p >= arena + ARENA) break;
        bhdr_t *h = (bhdr_t *)p; size_t sz = ldz(&h->size), us = ldz(&h->used);
        CTL(5); if (!us && sz >= need) { cand = p; csz = sz; break; }
        p += sz; CTL(2);
    }
    CTL(2); if (!cand) { err_str("OOM need="); out_u64_fd(2, need); err_str("\n"); die("arena exhausted", 2); }
    p = cand; size_t sz = csz; bhdr_t *h = (bhdr_t *)p;
    CTL(4);
    if (sz - need >= 128) {
        stz(&h->size, need); stz(&h->used, 1);
        bhdr_t *nh = (bhdr_t *)(p + need); size_t rem = sz - need;
        stz(&nh->size, rem); stz(&nh->prev, need); stz(&nh->used, 0);
        char *nn = p + sz; CTL(3);
        if (nn < arena + ARENA) stz(&((bhdr_t *)nn)->prev, rem);
    } else {
        need = sz; stz(&h->used, 1);
    }
    mem_used += need; mem_live++;
    size_t end_off = (size_t)(p - arena) + need;
    if (end_off > arena_hwm) arena_hwm = end_off;
    if (mem_used > mem_peak) { mem_peak = mem_used; mem_peak_live = mem_live; mem_peak_pay = mem_used - mem_live * 64; }
    CTL(10);
    return p + 64;
}

static void xfree(void *ptr) {
    CTL(2); if (!ptr) return;
    char *p = (char *)ptr - 64; bhdr_t *h = (bhdr_t *)p;
    size_t sz = ldz(&h->size), pv = ldz(&h->prev);
    mem_used -= sz; mem_live--;
    stz(&h->used, 0);
    char *n = p + sz; CTL(4);
    if (n < arena + ARENA) {
        bhdr_t *nh = (bhdr_t *)n;
        if (!ldz(&nh->used)) {
            size_t nsz = ldz(&nh->size); sz += nsz; stz(&h->size, sz);
            char *nn = p + sz; CTL(3);
            if (nn < arena + ARENA) stz(&((bhdr_t *)nn)->prev, sz);
        }
    }
    CTL(3);
    if (pv) {
        char *pr = p - pv; bhdr_t *ph = (bhdr_t *)pr;
        if (!ldz(&ph->used)) {
            size_t psz = ldz(&ph->size) + sz; stz(&ph->size, psz);
            char *nn = pr + psz; CTL(3);
            if (nn < arena + ARENA) stz(&((bhdr_t *)nn)->prev, psz);
        }
    }
    CTL(6);
}

#define NEW_FP(n) ((fp *)xalloc((size_t)(n) * sizeof(fp)))
#endif
```

### line_L.h

```c
/* Runtime derivation & exact evaluation of the scaled line program L(x) = F(x - E0_0) / OUTSCALE
 * for Orchard Poseidon r in {0, 1, 2} (134 + 12*r field ops: 134 at r=0, 146 at r=1, 158 at r=2).
 * All constants are derived at runtime from POSEIDON_MDS_M / POSEIDON_RC_M (preprocessing_log2 = 0). */
#ifndef LINE_L_H
#define LINE_L_H
#include "arena.h"
#include "pallas_consts.h"

/* e = 5^{-1} mod (p-1) */
static const uint64_t E5INV[4] = {
    0xe0f0f3f0cccccccdULL, 0x4e9ee0c9a10a60e2ULL, 0x3333333333333333ULL, 0x3333333333333333ULL
};

typedef struct {
    fp UQ, VQ, a, b;
    fp alpha[3], beta[3];
    fp E0_0, OUTSCALE, fD0;
    fp d_in[2];                /* y1 = x + d_in[0], y2 = x + d_in[1] */
    fp M2p[3][3], C2p[3];      /* Round 2 (diagonal 1) */
    fp M3p[3][3], C3p[3];      /* Round 3 (diagonal 1) */
    fp pr_c1[4], pr_c2[4], pr_ck[4], pr_v1[4], pr_v2[4]; /* r <= 2 partial rounds */
    fp Mfp[3][3][3], Cfp[3][3];/* Full rounds 60, 61, 62 (diagonal 1) */
    fp out_k1, out_k2;         /* Round 63 row 0 (z0 coeff = 1) */
    int r;
} line_L_t;

static void m2_mul(fp C[2][2], const fp A[2][2], const fp B[2][2]) {
    fp t0, t1;
    for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) {
        fp_mul(&t0, &A[i][0], &B[0][j]); fp_mul(&t1, &A[i][1], &B[1][j]); fp_add(&C[i][j], &t0, &t1);
    }
}
static void m2_inv(fp I[2][2], const fp A[2][2]) {
    fp t0, t1, det, id;
    fp_mul(&t0, &A[0][0], &A[1][1]); fp_mul(&t1, &A[0][1], &A[1][0]); fp_sub(&det, &t0, &t1);
    fp_inv(&id, &det); CTL(INV_CTL);
    fp_mul(&I[0][0], &A[1][1], &id);
    fp_neg(&t0, &A[0][1]); fp_mul(&I[0][1], &t0, &id);
    fp_neg(&t0, &A[1][0]); fp_mul(&I[1][0], &t0, &id);
    fp_mul(&I[1][1], &A[0][0], &id);
}
static void m3_mul(fp C[3][3], const fp A[3][3], const fp B[3][3]) {
    fp acc, t;
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) {
        fp_mul(&acc, &A[i][0], &B[0][j]);
        fp_mul(&t, &A[i][1], &B[1][j]); fp_add(&acc, &acc, &t);
        fp_mul(&t, &A[i][2], &B[2][j]); fp_add(&acc, &acc, &t);
        C[i][j] = acc;
    }
}

static void line_setup_L(line_L_t *L, int r) {
    const fp (*M)[3] = POSEIDON_MDS_M;
    L->r = r;
    snap_t s0 = snap();

    /* 1. Line j = 0 bypass of rounds 0..1 */
    fp cap, K, base[3], t, u, det, idet, n1, n2, e1, e2, kappa, d1, d2, v0, v1_1, v1_2;
    memcpy(cap.l, POSEIDON_CAP_M, 32);
    fp_add(&t, &cap, &POSEIDON_RC_M[0][2]);
    fp_pow5(&K, &t);
    for (int k = 0; k < 3; k++) { fp_mul(&t, &M[k][2], &K); fp_add(&base[k], &t, &POSEIDON_RC_M[1][k]); }
    fp_mul(&t, &M[1][0], &M[2][1]); fp_mul(&u, &M[1][1], &M[2][0]); fp_sub(&det, &t, &u);
    fp_inv(&idet, &det);
    fp_neg(&n1, &base[1]); fp_neg(&n2, &base[2]);
    fp_mul(&t, &n1, &M[2][1]); fp_mul(&u, &M[1][1], &n2); fp_sub(&e1, &t, &u); fp_mul(&L->UQ, &e1, &idet);
    fp_mul(&t, &M[1][0], &n2); fp_mul(&u, &n1, &M[2][0]); fp_sub(&e2, &t, &u); fp_mul(&L->VQ, &e2, &idet);
    L->a = M[0][1]; fp_neg(&L->b, &M[0][0]);
    fp_mul(&t, &M[0][0], &L->UQ); fp_mul(&u, &M[0][1], &L->VQ); fp_add(&t, &t, &u); fp_add(&kappa, &t, &base[0]);
    fp_mul(&t, &M[1][0], &L->a); fp_mul(&u, &M[1][1], &L->b); fp_add(&d1, &t, &u);
    fp_mul(&t, &M[2][0], &L->a); fp_mul(&u, &M[2][1], &L->b); fp_add(&d2, &t, &u);
    fp_pow5(&v0, &kappa); fp_pow5(&v1_1, &d1); fp_pow5(&v1_2, &d2);
    for (int k = 0; k < 3; k++) {
        fp_mul(&t, &M[k][0], &v0); fp_add(&L->alpha[k], &t, &POSEIDON_RC_M[2][k]);
        fp_mul(&t, &M[k][1], &v1_1); fp_mul(&u, &M[k][2], &v1_2); fp_add(&L->beta[k], &t, &u);
    }

    /* 2. Leading coefficient fD0 = coeff of W^(5^(6+r)) in F(W) */
    fp lc[3], nl[3];
    for (int k = 0; k < 3; k++) lc[k] = L->beta[k];
    for (int rd = 0; rd < 2; rd++) {
        for (int k = 0; k < 3; k++) fp_pow5(&lc[k], &lc[k]);
        for (int i = 0; i < 3; i++) {
            fp_mul(&nl[i], &M[i][0], &lc[0]);
            fp_mul(&t, &M[i][1], &lc[1]); fp_add(&nl[i], &nl[i], &t);
            fp_mul(&t, &M[i][2], &lc[2]); fp_add(&nl[i], &nl[i], &t);
        }
        for (int k = 0; k < 3; k++) lc[k] = nl[k];
    }
    for (int rd = 0; rd < r; rd++) {
        fp z0; fp_pow5(&z0, &lc[0]);
        for (int i = 0; i < 3; i++) fp_mul(&lc[i], &M[i][0], &z0);
    }
    for (int rd = 0; rd < 4; rd++) {
        for (int k = 0; k < 3; k++) fp_pow5(&lc[k], &lc[k]);
        for (int i = 0; i < 3; i++) {
            fp_mul(&nl[i], &M[i][0], &lc[0]);
            fp_mul(&t, &M[i][1], &lc[1]); fp_add(&nl[i], &nl[i], &t);
            fp_mul(&t, &M[i][2], &lc[2]); fp_add(&nl[i], &nl[i], &t);
        }
        for (int k = 0; k < 3; k++) lc[k] = nl[k];
    }
    L->fD0 = lc[0];

    /* 3. Scaled line program L(x) = F(x - E0_0) / OUTSCALE (c_val = 1 -> 135 + 12*r ops, zero offline work!) */
    fp E0[3], ib;
    for (int k = 0; k < 3; k++) { fp_inv(&ib, &L->beta[k]); fp_mul(&E0[k], &L->alpha[k], &ib); }
    L->E0_0 = E0[0];
    fp_sub(&L->d_in[0], &E0[1], &E0[0]);
    fp_sub(&L->d_in[1], &E0[2], &E0[0]);
    fp s[3], s5[3], s_next[3], isn[3];
    for (int k = 0; k < 3; k++) s[k] = L->beta[k];

    /* Round 2 (full) -> RC[3] */
    for (int k = 0; k < 3; k++) fp_pow5(&s5[k], &s[k]);
    for (int i = 0; i < 3; i++) { fp_mul(&s_next[i], &M[i][i], &s5[i]); fp_inv(&isn[i], &s_next[i]); }
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) { fp_mul(&t, &M[i][j], &s5[j]); fp_mul(&L->M2p[i][j], &t, &isn[i]); }
        fp_mul(&L->C2p[i], &POSEIDON_RC_M[3][i], &isn[i]);
    }
    for (int k = 0; k < 3; k++) s[k] = s_next[k];

    /* Partial rounds 2x2 block powers B = MDS[1..2][1..2] */
    fp B[2][2] = {{M[1][1], M[1][2]}, {M[2][1], M[2][2]}}, Binv[2][2];
    m2_inv(Binv, B);
    fp Bpow[5][2][2], Bipow[5][2][2];
    fp one, zero; fp_set_one(&one); fp_set_zero(&zero);
    Bpow[0][0][0] = one; Bpow[0][0][1] = zero; Bpow[0][1][0] = zero; Bpow[0][1][1] = one;
    Bipow[0][0][0] = one; Bipow[0][0][1] = zero; Bipow[0][1][0] = zero; Bipow[0][1][1] = one;
    for (int t_i = 0; t_i < r; t_i++) {
        m2_mul(Bpow[t_i + 1], Bpow[t_i], B);
        m2_mul(Bipow[t_i + 1], Bipow[t_i], Binv);
    }
    fp shift[5][2];
    shift[r][0] = zero; shift[r][1] = zero;
    for (int t_i = r - 1; t_i >= 0; t_i--) {
        int nidx = (t_i + 1 < r) ? (4 + t_i + 1) : 60;
        const fp *ct = &POSEIDON_RC_M[nidx][1];
        fp b0, b1;
        fp_mul(&t, &Bpow[r - 1 - t_i][0][0], &ct[0]); fp_mul(&u, &Bpow[r - 1 - t_i][0][1], &ct[1]); fp_add(&b0, &t, &u);
        fp_mul(&t, &Bpow[r - 1 - t_i][1][0], &ct[0]); fp_mul(&u, &Bpow[r - 1 - t_i][1][1], &ct[1]); fp_add(&b1, &t, &u);
        fp_add(&shift[t_i][0], &shift[t_i + 1][0], &b0);
        fp_add(&shift[t_i][1], &shift[t_i + 1][1], &b1);
    }

    /* Round 3 (full) -> enters partial round 0 (if r > 0) or directly round 60 (if r == 0) */
    fp Tp0[3][3] = {
        {one, zero, zero},
        {zero, Bpow[r][0][0], Bpow[r][0][1]},
        {zero, Bpow[r][1][0], Bpow[r][1][1]}
    };
    fp M3e[3][3], C3e[3];
    m3_mul(M3e, Tp0, M);
    int r3_rc_idx = (r > 0) ? 4 : 60;
    C3e[0] = POSEIDON_RC_M[r3_rc_idx][0];
    fp_mul(&t, &Tp0[1][1], &POSEIDON_RC_M[r3_rc_idx][1]); fp_mul(&u, &Tp0[1][2], &POSEIDON_RC_M[r3_rc_idx][2]);
    fp_add(&t, &t, &u); fp_add(&C3e[1], &t, &shift[0][0]);
    fp_mul(&t, &Tp0[2][1], &POSEIDON_RC_M[r3_rc_idx][1]); fp_mul(&u, &Tp0[2][2], &POSEIDON_RC_M[r3_rc_idx][2]);
    fp_add(&t, &t, &u); fp_add(&C3e[2], &t, &shift[0][1]);
    for (int k = 0; k < 3; k++) fp_pow5(&s5[k], &s[k]);
    for (int i = 0; i < 3; i++) { fp_mul(&s_next[i], &M3e[i][i], &s5[i]); fp_inv(&isn[i], &s_next[i]); }
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) { fp_mul(&t, &M3e[i][j], &s5[j]); fp_mul(&L->M3p[i][j], &t, &isn[i]); }
        fp_mul(&L->C3p[i], &C3e[i], &isn[i]);
    }
    fp sx = s_next[0], sy1 = s_next[1], sy2 = s_next[2];
    fp isy1, isy2; fp_inv(&isy1, &sy1); fp_inv(&isy2, &sy2);

    /* r partial rounds */
    for (int t_i = 0; t_i < r; t_i++) {
        int nidx = (t_i + 1 < r) ? (4 + t_i + 1) : 60;
        fp sx5, sx_next, isxn;
        fp_pow5(&sx5, &sx);
        fp_mul(&sx_next, &M[0][0], &sx5);
        fp_inv(&isxn, &sx_next);
        fp rBi0, rBi1;
        fp_mul(&t, &M[0][1], &Bipow[r - t_i][0][0]); fp_mul(&u, &M[0][2], &Bipow[r - t_i][1][0]); fp_add(&rBi0, &t, &u);
        fp_mul(&t, &M[0][1], &Bipow[r - t_i][0][1]); fp_mul(&u, &M[0][2], &Bipow[r - t_i][1][1]); fp_add(&rBi1, &t, &u);
        fp dot, ck_raw;
        fp_mul(&t, &rBi0, &shift[t_i][0]); fp_mul(&u, &rBi1, &shift[t_i][1]); fp_add(&dot, &t, &u);
        fp_sub(&ck_raw, &POSEIDON_RC_M[nidx][0], &dot);
        fp_mul(&t, &rBi0, &sy1); fp_mul(&L->pr_c1[t_i], &t, &isxn);
        fp_mul(&t, &rBi1, &sy2); fp_mul(&L->pr_c2[t_i], &t, &isxn);
        fp_mul(&L->pr_ck[t_i], &ck_raw, &isxn);
        fp wp0, wp1;
        fp_mul(&t, &Bpow[r - 1 - t_i][0][0], &M[1][0]); fp_mul(&u, &Bpow[r - 1 - t_i][0][1], &M[2][0]); fp_add(&wp0, &t, &u);
        fp_mul(&t, &Bpow[r - 1 - t_i][1][0], &M[1][0]); fp_mul(&u, &Bpow[r - 1 - t_i][1][1], &M[2][0]); fp_add(&wp1, &t, &u);
        fp_mul(&t, &wp0, &sx5); fp_mul(&L->pr_v1[t_i], &t, &isy1);
        fp_mul(&t, &wp1, &sx5); fp_mul(&L->pr_v2[t_i], &t, &isy2);
        sx = sx_next;
    }

    /* Full rounds 60, 61, 62 */
    s[0] = sx; s[1] = sy1; s[2] = sy2;
    for (int f_i = 0; f_i < 3; f_i++) {
        for (int k = 0; k < 3; k++) fp_pow5(&s5[k], &s[k]);
        for (int i = 0; i < 3; i++) { fp_mul(&s_next[i], &M[i][i], &s5[i]); fp_inv(&isn[i], &s_next[i]); }
        for (int i = 0; i < 3; i++) {
            for (int j = 0; j < 3; j++) { fp_mul(&t, &M[i][j], &s5[j]); fp_mul(&L->Mfp[f_i][i][j], &t, &isn[i]); }
            fp_mul(&L->Cfp[f_i][i], &POSEIDON_RC_M[61 + f_i][i], &isn[i]);
        }
        for (int k = 0; k < 3; k++) s[k] = s_next[k];
    }

    /* Final round 63 row 0 */
    for (int k = 0; k < 3; k++) fp_pow5(&s5[k], &s[k]);
    fp_mul(&L->OUTSCALE, &M[0][0], &s5[0]);
    fp ios; fp_inv(&ios, &L->OUTSCALE);
    fp_mul(&t, &M[0][1], &s5[1]); fp_mul(&L->out_k1, &t, &ios);
    fp_mul(&t, &M[0][2], &s5[2]); fp_mul(&L->out_k2, &t, &ios);

    /* Charge conservative mem/ctrl bound for the runtime setup (like 86ebd942 bound_mem_since) */
    uint64_t aops = snap_arith(snap_sub(snap(), s0));
    X.ld += 2 * aops; X.st += aops; X.ctl += 6 * aops;
}

/* Evaluate scaled L(x) = F(x - E0_0) / OUTSCALE in exactly 135 + 12*r field ops (constants stay in field registers). */
static inline void L_eval(fp *out, const line_L_t *L, const fp *x) {
    fp y0 = *x, y1, y2, z0, z1, z2, t1, t2, n0, n1, n2;
    fp_add(&y1, &y0, &L->d_in[0]);
    fp_add(&y2, &y0, &L->d_in[1]);
    /* Round 2 */
    fp_pow5(&z0, &y0); fp_pow5(&z1, &y1); fp_pow5(&z2, &y2);
    fp_mul(&t1, &L->M2p[0][1], &z1); fp_mul(&t2, &L->M2p[0][2], &z2); fp_add(&n0, &z0, &t1); fp_add(&n0, &n0, &t2); fp_add(&n0, &n0, &L->C2p[0]);
    fp_mul(&t1, &L->M2p[1][0], &z0); fp_mul(&t2, &L->M2p[1][2], &z2); fp_add(&n1, &z1, &t1); fp_add(&n1, &n1, &t2); fp_add(&n1, &n1, &L->C2p[1]);
    fp_mul(&t1, &L->M2p[2][0], &z0); fp_mul(&t2, &L->M2p[2][1], &z1); fp_add(&n2, &z2, &t1); fp_add(&n2, &n2, &t2); fp_add(&n2, &n2, &L->C2p[2]);
    y0 = n0; y1 = n1; y2 = n2;
    /* Round 3 */
    fp_pow5(&z0, &y0); fp_pow5(&z1, &y1); fp_pow5(&z2, &y2);
    fp_mul(&t1, &L->M3p[0][1], &z1); fp_mul(&t2, &L->M3p[0][2], &z2); fp_add(&n0, &z0, &t1); fp_add(&n0, &n0, &t2); fp_add(&n0, &n0, &L->C3p[0]);
    fp_mul(&t1, &L->M3p[1][0], &z0); fp_mul(&t2, &L->M3p[1][2], &z2); fp_add(&n1, &z1, &t1); fp_add(&n1, &n1, &t2); fp_add(&n1, &n1, &L->C3p[1]);
    fp_mul(&t1, &L->M3p[2][0], &z0); fp_mul(&t2, &L->M3p[2][1], &z1); fp_add(&n2, &z2, &t1); fp_add(&n2, &n2, &t2); fp_add(&n2, &n2, &L->C3p[2]);
    y0 = n0; y1 = n1; y2 = n2;
    /* r partial rounds (12 field ops each) */
    for (int t_i = 0; t_i < L->r; t_i++) {
        fp_pow5(&z0, &y0);
        fp_mul(&t1, &L->pr_c1[t_i], &y1); fp_mul(&t2, &L->pr_c2[t_i], &y2);
        fp_add(&n0, &z0, &t1); fp_add(&n0, &n0, &t2); fp_add(&y0, &n0, &L->pr_ck[t_i]);
        fp_mul(&t1, &L->pr_v1[t_i], &z0); fp_add(&y1, &y1, &t1);
        fp_mul(&t2, &L->pr_v2[t_i], &z0); fp_add(&y2, &y2, &t2);
    }
    /* Full rounds 60, 61, 62 */
    for (int f_i = 0; f_i < 3; f_i++) {
        fp_pow5(&z0, &y0); fp_pow5(&z1, &y1); fp_pow5(&z2, &y2);
        fp_mul(&t1, &L->Mfp[f_i][0][1], &z1); fp_mul(&t2, &L->Mfp[f_i][0][2], &z2); fp_add(&n0, &z0, &t1); fp_add(&n0, &n0, &t2); fp_add(&n0, &n0, &L->Cfp[f_i][0]);
        fp_mul(&t1, &L->Mfp[f_i][1][0], &z0); fp_mul(&t2, &L->Mfp[f_i][1][2], &z2); fp_add(&n1, &z1, &t1); fp_add(&n1, &n1, &t2); fp_add(&n1, &n1, &L->Cfp[f_i][1]);
        fp_mul(&t1, &L->Mfp[f_i][2][0], &z0); fp_mul(&t2, &L->Mfp[f_i][2][1], &z1); fp_add(&n2, &z2, &t1); fp_add(&n2, &n2, &t2); fp_add(&n2, &n2, &L->Cfp[f_i][2]);
        y0 = n0; y1 = n1; y2 = n2;
    }
    /* Round 63 row 0 */
    fp_pow5(&z0, &y0); fp_pow5(&z1, &y1); fp_pow5(&z2, &y2);
    fp_mul(&t1, &L->out_k1, &z1); fp_mul(&t2, &L->out_k2, &z2);
    fp_add(&n0, &z0, &t1); fp_add(out, &n0, &t2);
}

static void map_back_L(fp *nk, fp *rho, const line_L_t *L, const fp *W) {
    fp tau, tt, U, V, t;
    fp_pow(&tau, W, E5INV);
    fp_mul(&t, &tau, &L->a); fp_add(&U, &L->UQ, &t);
    fp_mul(&t, &tau, &L->b); fp_add(&V, &L->VQ, &t);
    fp_pow(&tt, &U, E5INV); fp_sub(nk, &tt, &POSEIDON_RC_M[0][0]);
    fp_pow(&tt, &V, E5INV); fp_sub(rho, &tt, &POSEIDON_RC_M[0][1]);
}
#endif
```

### vd_fft.h

```c
/* Value-domain truncated transform engine (TOP | MID | BOT6) + power-of-2 FFT for Stage B/C/D.
 * Parameters selected by RR in {0, 1, 2}:
 *   RR=0: Nb=13 (N=8192),   TOP_B=7 (M=128, n0=123), MID_B=0, BOT_B=6 -> n'=7,872,   GR=12, V_BITS=10
 *   RR=1: Nb=16 (N=65536),  TOP_B=7 (M=128, n0=77),  MID_B=3, BOT_B=6 -> n'=39,424,  GR=14, V_BITS=12
 *   RR=2: Nb=18 (N=262144), TOP_B=6 (M=64,  n0=48),  MID_B=6, BOT_B=6 -> n'=196,608, GR=16, V_BITS=14
 * Zero partial rows, zero coset twists, strictly in-place closed-form FTFT/ITFT, BOT6 transpose-inverse. */
#ifndef VD_FFT_H
#define VD_FFT_H
#include "arena.h"
#include "pallas_consts.h"

#ifndef RR
#define RR 0
#endif

#if RR == 0
#define NB_BITS   13
#define TOP_B     7
#define MID_B     0
#define N0_ROWS   123
#define M_DEG     7812
#define GR_STEPS  12
#define V_BITS    10
#define C_UNIT    216
#elif RR == 1
#define NB_BITS   16
#define TOP_B     7
#define MID_B     3
#define N0_ROWS   77
#define M_DEG     39062
#define GR_STEPS  14
#define V_BITS    12
#define C_UNIT    237
#elif RR == 2
#define NB_BITS   18
#define TOP_B     6
#define MID_B     6
#define N0_ROWS   48
#define M_DEG     195312
#define GR_STEPS  16
#define V_BITS    14
#define C_UNIT    258
#else
#error "RR must be 0, 1, or 2"
#endif

#define BOT_B     6
#define N_TR      ((size_t)1 << NB_BITS)
#define M_TOP     ((size_t)1 << TOP_B)
#define M_MID     ((size_t)1 << MID_B)
#define ROW_LEN   ((size_t)1 << (MID_B + BOT_B))
#define N_PTS     ((size_t)N0_ROWS * ROW_LEN)
#define N_BLK6    (N_PTS >> 6)

/* Two-level table of (2*N_TR)-th roots of unity: psi^(hi*TW_STRIDE + lo) */
#define TW_LO_B   9
#define TW_LO_N   (1 << TW_LO_B)
#define TW_HI_N   ((2 * N_TR) >> TW_LO_B)

static fp FP_ONE, FP_ZERO, FP_INV2, FP_N_TR, FP_INV_N, FP_INV_N3, FP_NEG_INV_N3, FP_NEG_INV_N2;
static fp PSI_2N, OMEGA_N, PSI_64, PSI_ROW, W_TOP, W_MID_FULL, W64_POW[64], W64_BRV[64], W64_INV_BRV[64];
static fp TW_LO[TW_LO_N], TW_HI[TW_HI_N];
static fp TW_LO_INV[TW_LO_N], TW_HI_INV[TW_HI_N];
/* Fixed H_(2^t) bit-reversed powers for t=1..6 (for k-layer block twiddles, k <= 6) */
static fp H_FWD[7][32], H_INV[7][32];
/* Precomputed TOP tree splitting roots for O1 (coset 0) and O2 (coset 1): indexed by (depth d, node m) -> idx = (1<<d)+m */
static fp TOP_S[2][M_TOP], TOP_SINV[2][M_TOP], TOP_SH[2][M_TOP];
/* Node roots r1[j], r2[j] (j=0..N0_ROWS-1) and P1(Y) coefficients, delta_j = 1/P1(r2[j]), delta_inv_j = P1(r2[j]) */
static fp R1_NODE[N0_ROWS], R2_NODE[N0_ROWS], P1_COEFF[N0_ROWS + 1];
static fp DELTA[N0_ROWS], DELTA_INV[N0_ROWS];
/* Per-block c^-1 = r_deep^(-64) for O1 and O2 (for RR=0..2: <= 3072 words; computed via 2-level table or tiny array) */
static fp BLOCK_CINV_O1[N_BLK6], BLOCK_CINV_O2[N_BLK6];

static inline size_t bitrev_u(size_t x, int bits) {
    size_t r = 0;
    for (int i = 0; i < bits; i++) { r = (r << 1) | (x & 1); x >>= 1; }
    CTL(4 * (uint64_t)bits + 2);
    return r;
}

/* Lookup psi^e (0 <= e < 2*N_TR) from 2-level table (2 loads + 1 mul) */
static inline void psi_pow_2lvl(fp *out, size_t e) {
    size_t lo = e & (TW_LO_N - 1), hi = e >> TW_LO_B;
    fp_mul(out, &TW_HI[hi], &TW_LO[lo]);
    LD(2); CTL(2);
}
static inline void psi_inv_pow_2lvl(fp *out, size_t e) {
    size_t lo = e & (TW_LO_N - 1), hi = e >> TW_LO_B;
    fp_mul(out, &TW_HI_INV[hi], &TW_LO_INV[lo]);
    LD(2); CTL(2);
}

static void limbs_sub1_v(uint64_t r[4], const uint64_t a[4]) {
    for (int i = 0; i < 4; i++) r[i] = a[i];
    for (int i = 0; i < 4; i++) { if (r[i]) { r[i]--; break; } r[i] = ~(uint64_t)0; }
}
static void limbs_shr_v(uint64_t r[4], const uint64_t a[4], int s) {
    int ws = s / 64, bs = s % 64;
    for (int i = 0; i < 4; i++) {
        uint64_t v = 0;
        if (i + ws < 4) v = a[i + ws] >> bs;
        if (bs && i + ws + 1 < 4) v |= a[i + ws + 1] << (64 - bs);
        r[i] = v;
    }
}

/* Build splitting roots recursively for TOP tree (depth d, node m, size M_cur, root0, w_cur) */
static void init_top_tree(int coset, int d, size_t m, size_t M_cur, const fp *r0, const fp *w_cur) {
    if (M_cur <= 1) return;
    size_t h = M_cur >> 1;
    fp s = *r0;
    for (size_t k = 1; k < h; k <<= 1) fp_sqr(&s, &s); /* s = r0^h since h is power of 2 */
    size_t idx = ((size_t)1 << d) + m;
    TOP_S[coset][idx] = s;
    fp_inv(&TOP_SINV[coset][idx], &s); CTL(INV_CTL);
    fp_mul(&TOP_SH[coset][idx], &s, &FP_INV2);
    ST(3);
    fp w2, r0_r; fp_sqr(&w2, w_cur); fp_mul(&r0_r, r0, w_cur);
    init_top_tree(coset, d + 1, 2 * m, h, r0, &w2);
    init_top_tree(coset, d + 1, 2 * m + 1, h, &r0_r, &w2);
}

static void vd_fft_init(void) {
    fp_set_one(&FP_ONE); fp_set_zero(&FP_ZERO);
    fp two; fp_from_u64(&two, 2); fp_inv(&FP_INV2, &two); CTL(INV_CTL);
    fp_from_u64(&FP_N_TR, (uint64_t)N_TR);
    fp_inv(&FP_INV_N, &FP_N_TR); CTL(INV_CTL);
    fp inv_n2; fp_sqr(&inv_n2, &FP_INV_N);
    fp_mul(&FP_INV_N3, &inv_n2, &FP_INV_N);
    fp_neg(&FP_NEG_INV_N3, &FP_INV_N3);
    fp_neg(&FP_NEG_INV_N2, &inv_n2);

    /* Primitive (2*N_TR)-th root of unity: psi = 5^((p-1)/(2*N_TR)) */
    uint64_t pm1[4], e[4];
    limbs_sub1_v(pm1, PALLAS_P);
    limbs_shr_v(e, pm1, NB_BITS + 1);
    fp five; fp_from_u64(&five, 5);
    fp_pow(&PSI_2N, &five, e); CTL(INV_CTL + 200);
    fp_sqr(&OMEGA_N, &PSI_2N);

    /* 2-level tables for psi^k and psi^(-k) */
    fp ipsi; fp_inv(&ipsi, &PSI_2N); CTL(INV_CTL);
    TW_LO[0] = FP_ONE; TW_LO_INV[0] = FP_ONE; ST(2);
    for (size_t i = 1; i < TW_LO_N; i++) {
        fp_mul(&TW_LO[i], &TW_LO[i - 1], &PSI_2N);
        fp_mul(&TW_LO_INV[i], &TW_LO_INV[i - 1], &ipsi);
        LD(2); ST(2);
    }
    loopc(TW_LO_N);
    fp step_hi, step_hi_i;
    fp_mul(&step_hi, &TW_LO[TW_LO_N - 1], &PSI_2N);
    fp_mul(&step_hi_i, &TW_LO_INV[TW_LO_N - 1], &ipsi);
    TW_HI[0] = FP_ONE; TW_HI_INV[0] = FP_ONE; ST(2);
    for (size_t i = 1; i < TW_HI_N; i++) {
        fp_mul(&TW_HI[i], &TW_HI[i - 1], &step_hi);
        fp_mul(&TW_HI_INV[i], &TW_HI_INV[i - 1], &step_hi_i);
        LD(2); ST(2);
    }
    loopc(TW_HI_N);

    /* Powers of psi for MID, TOP, BOT6 */
    psi_pow_2lvl(&PSI_64, 64);
    psi_pow_2lvl(&PSI_ROW, ROW_LEN);
    psi_pow_2lvl(&W_TOP, 2 * ROW_LEN);       /* omega^(ROW_LEN), order M_TOP */
    psi_pow_2lvl(&W_MID_FULL, 2 * 64);       /* omega^64, order N_TR/64 */

    /* H_(2^t) bit-reversed roots for t = 1..6 */
    fp w64; psi_pow_2lvl(&w64, 2 * (N_TR >> 6));
    fp iw64; fp_inv(&iw64, &w64); CTL(INV_CTL);
    W64_POW[0] = FP_ONE; ST(1);
    for (int i = 1; i < 64; i++) { fp_mul(&W64_POW[i], &W64_POW[i - 1], &w64); LD(1); ST(1); }
    for (int i = 0; i < 64; i++) {
        size_t br = bitrev_u((size_t)i, 6);
        W64_BRV[i] = W64_POW[br];
        W64_INV_BRV[i] = W64_POW[(64 - br) & 63];
        LD(2); ST(2);
    }
    for (int t = 1; t <= 6; t++) {
        int m_cnt = 1 << (t - 1);
        size_t stride = (size_t)64 >> t; /* w_{2^t} = w64^stride */
        for (int m = 0; m < m_cnt; m++) {
            size_t br = bitrev_u((size_t)m, t - 1);
            size_t pw = (br * stride) & 63;
            H_FWD[t][m] = W64_POW[pw];
            H_INV[t][m] = W64_POW[(64 - pw) & 63];
            LD(2); ST(2);
        }
    }

    /* TOP tree splitting roots for O1 (root0 = 1) and O2 (root0 = PSI_ROW) */
    init_top_tree(0, 0, 0, M_TOP, &FP_ONE, &W_TOP);
    init_top_tree(1, 0, 0, M_TOP, &PSI_ROW, &W_TOP);

    /* Node roots R1_NODE[j], R2_NODE[j] */
    for (size_t j = 0; j < N0_ROWS; j++) {
        size_t br = bitrev_u(j, TOP_B);
        psi_pow_2lvl(&R1_NODE[j], 2 * ROW_LEN * br);
        fp_mul(&R2_NODE[j], &PSI_ROW, &R1_NODE[j]);
        ST(2);
    }
    loopc(N0_ROWS);

    /* P1(Y) = prod_{j=0}^{N0_ROWS-1} (Y - R1_NODE[j]) */
    for (size_t k = 0; k <= N0_ROWS; k++) P1_COEFF[k] = FP_ZERO;
    P1_COEFF[0] = FP_ONE; ST(N0_ROWS + 1);
    for (size_t j = 0; j < N0_ROWS; j++) {
        fp nr; fp_neg(&nr, &R1_NODE[j]); LD(1);
        for (size_t k = j + 1; k > 0; k--) {
            fp t; fp_mul(&t, &P1_COEFF[k], &nr);
            fp_add(&P1_COEFF[k], &P1_COEFF[k - 1], &t);
            LD(2); ST(1);
        }
        fp_mul(&P1_COEFF[0], &P1_COEFF[0], &nr); LD(1); ST(1);
        loopc(j + 1);
    }
    /* Evaluate DELTA_INV[j] = P1(R2_NODE[j]) by Horner, then batch-invert to get DELTA[j] */
    fp pref[N0_ROWS];
    for (size_t j = 0; j < N0_ROWS; j++) {
        fp x = R2_NODE[j], acc = P1_COEFF[N0_ROWS]; LD(2);
        for (size_t k = N0_ROWS; k-- > 0;) {
            fp_mul(&acc, &acc, &x); fp_add(&acc, &acc, &P1_COEFF[k]); LD(1);
        }
        loopc(N0_ROWS);
        DELTA_INV[j] = acc; ST(1);
        if (j == 0) pref[0] = acc; else fp_mul(&pref[j], &pref[j - 1], &acc);
        LD(1); ST(1);
    }
    fp inv_all; fp_inv(&inv_all, &pref[N0_ROWS - 1]); CTL(INV_CTL);
    for (size_t j = N0_ROWS; j-- > 0;) {
        if (j > 0) { fp_mul(&DELTA[j], &inv_all, &pref[j - 1]); fp_mul(&inv_all, &inv_all, &DELTA_INV[j]); LD(2); ST(1); }
        else { DELTA[0] = inv_all; ST(1); }
    }
    loopc(N0_ROWS);

    /* Per-block c^-1 = (r_deep)^(-64) for BOT6 transpose-inverse on O1 and O2 */
    fp ipsi64; fp_inv(&ipsi64, &PSI_64); CTL(INV_CTL);
    for (size_t g = 0; g < N_BLK6; g++) {
        size_t br = bitrev_u(g, TOP_B + MID_B);
        size_t e_o1 = (2 * 64 * br) & (2 * N_TR - 1);
        psi_inv_pow_2lvl(&BLOCK_CINV_O1[g], e_o1);
        fp_mul(&BLOCK_CINV_O2[g], &BLOCK_CINV_O1[g], &ipsi64);
        ST(2);
    }
    loopc(N_BLK6);
}

/* ---------- Strictly in-place closed-form TOP FTFT / ITFT (A[0..M_TOP-1] in registers) ---------- */
static void ftft_rec(fp *A, size_t off, int d, size_t m_node, size_t M, size_t n, size_t z, int coset) {
    if (M <= 1 || n == 0) return;
    size_t h = M >> 1;
    size_t both = z > h ? z - h : 0;
    size_t lim = z < h ? z : h;
    const fp *s = &TOP_S[coset][((size_t)1 << d) + m_node];
    if (both) LD(1);
    if (n <= h) {
        for (size_t i = 0; i < both; i++) { fp t; fp_mul(&t, s, &A[off + h + i]); fp_add(&A[off + i], &A[off + i], &t); }
        ftft_rec(A, off, d + 1, 2 * m_node, h, n, lim, coset);
        return;
    }
    for (size_t i = 0; i < both; i++) {
        fp u = A[off + i], v; fp_mul(&v, s, &A[off + h + i]);
        fp_add(&A[off + i], &u, &v); fp_sub(&A[off + h + i], &u, &v);
    }
    for (size_t i = both; i < lim; i++) { A[off + h + i] = A[off + i]; CTL(1); }
    ftft_rec(A, off, d + 1, 2 * m_node, h, h, lim, coset);
    ftft_rec(A, off + h, d + 1, 2 * m_node + 1, h, n - h, lim, coset);
}

static void itft_rec(fp *A, size_t off, int d, size_t m_node, size_t M, size_t n, int coset, int tail_nz) {
    if (M <= 1 || n == 0) return;
    size_t h = M >> 1;
    size_t idx = ((size_t)1 << d) + m_node;
    const fp *sinv = &TOP_SINV[coset][idx];
    const fp *sh = &TOP_SH[coset][idx];
    LD(2);
    if (n == M) {
        itft_rec(A, off, d + 1, 2 * m_node, h, h, coset, 0);
        itft_rec(A, off + h, d + 1, 2 * m_node + 1, h, h, coset, 0);
        for (size_t i = 0; i < h; i++) {
            fp u = A[off + i], v = A[off + h + i], df;
            fp_add(&A[off + i], &u, &v); fp_sub(&df, &u, &v); fp_mul(&A[off + h + i], &df, sinv);
        }
        return;
    }
    if (n > h) {
        itft_rec(A, off, d + 1, 2 * m_node, h, h, coset, 0);
        for (size_t i = n - h; i < h; i++) {
            if (tail_nz) {
                fp w, t; fp_mul(&w, sh, &A[off + h + i]); fp_sub(&t, &A[off + i], &w);
                fp_sub(&A[off + h + i], &t, &w); fp_add(&A[off + i], &t, &t);
            } else {
                A[off + h + i] = A[off + i]; fp_add(&A[off + i], &A[off + i], &A[off + i]); CTL(1);
            }
        }
        itft_rec(A, off + h, d + 1, 2 * m_node + 1, h, n - h, coset, 1);
        for (size_t i = 0; i < n - h; i++) {
            fp u = A[off + i], v = A[off + h + i], df;
            fp_add(&A[off + i], &u, &v); fp_sub(&df, &u, &v); fp_mul(&A[off + h + i], &df, sinv);
        }
        return;
    }
    if (tail_nz) {
        for (size_t i = n; i < h; i++) {
            fp t1, t2; fp_mul(&t1, &A[off + i], &FP_INV2); fp_mul(&t2, sh, &A[off + h + i]);
            fp_add(&A[off + i], &t1, &t2);
        }
        itft_rec(A, off, d + 1, 2 * m_node, h, n, coset, 1);
        for (size_t i = 0; i < n; i++) {
            fp w, t; fp_mul(&w, sh, &A[off + h + i]); fp_sub(&t, &A[off + i], &w);
            fp_add(&A[off + i], &t, &t);
        }
        return;
    }
    itft_rec(A, off, d + 1, 2 * m_node, h, n, coset, 0);
    for (size_t i = 0; i < n; i++) fp_add(&A[off + i], &A[off + i], &A[off + i]);
}

/* TOP passes across all ROW_LEN offsets */
static void top_fused_switch(fp *buf, int src_coset, int dst_coset) {
    fp A[M_TOP];
    for (size_t off = 0; off < ROW_LEN; off++) {
        for (size_t r = 0; r < N0_ROWS; r++) A[r] = buf[r * ROW_LEN + off];
        LD(N0_ROWS);
        itft_rec(A, 0, 0, 0, M_TOP, N0_ROWS, src_coset, 0);
        ftft_rec(A, 0, 0, 0, M_TOP, N0_ROWS, N0_ROWS, dst_coset);
        for (size_t r = 0; r < N0_ROWS; r++) buf[r * ROW_LEN + off] = A[r];
        ST(N0_ROWS);
        CTL(3);
    }
    CTL(2);
}

static void top_fwd(fp *dst, const fp *src, size_t z_rows, int coset) {
    fp A[M_TOP];
    for (size_t off = 0; off < ROW_LEN; off++) {
        for (size_t r = 0; r < z_rows; r++) A[r] = src[r * ROW_LEN + off];
        LD(z_rows);
        ftft_rec(A, 0, 0, 0, M_TOP, N0_ROWS, z_rows, coset);
        for (size_t r = 0; r < N0_ROWS; r++) dst[r * ROW_LEN + off] = A[r];
        ST(N0_ROWS);
        CTL(3);
    }
    CTL(2);
}

static void top_inv(fp *dst, const fp *src, int coset) {
    fp A[M_TOP];
    for (size_t off = 0; off < ROW_LEN; off++) {
        for (size_t r = 0; r < N0_ROWS; r++) A[r] = src[r * ROW_LEN + off];
        LD(N0_ROWS);
        itft_rec(A, 0, 0, 0, M_TOP, N0_ROWS, coset, 0);
        for (size_t r = 0; r < N0_ROWS; r++) dst[r * ROW_LEN + off] = A[r];
        ST(N0_ROWS);
        CTL(3);
    }
    CTL(2);
}

/* Pruned Graeffe forward TOP reading E (even coeffs) & O (odd coeffs) at stride 2 from g[0..M_DEG] */
static void top_gr_fwd(fp *dstE, fp *dstO, const fp *g) {
    const size_t zE = ((M_DEG / 2 + 1) + ROW_LEN - 1) / ROW_LEN;
    const size_t zO = ((M_DEG / 2) + ROW_LEN - 1) / ROW_LEN;
    fp A[M_TOP];
    for (size_t off = 0; off < ROW_LEN; off++) {
        /* E: g[2 * (r * ROW_LEN + off)] */
        for (size_t r = 0; r < zE; r++) {
            size_t idx = 2 * (r * ROW_LEN + off);
            A[r] = (idx <= M_DEG) ? g[idx] : FP_ZERO;
        }
        LD(zE); CTL(zE);
        ftft_rec(A, 0, 0, 0, M_TOP, N0_ROWS, zE, 0);
        for (size_t r = 0; r < N0_ROWS; r++) dstE[r * ROW_LEN + off] = A[r];
        ST(N0_ROWS);
        /* O: g[2 * (r * ROW_LEN + off) + 1] */
        for (size_t r = 0; r < zO; r++) {
            size_t idx = 2 * (r * ROW_LEN + off) + 1;
            A[r] = (idx <= M_DEG) ? g[idx] : FP_ZERO;
        }
        LD(zO); CTL(zO);
        ftft_rec(A, 0, 0, 0, M_TOP, N0_ROWS, zO, 0);
        for (size_t r = 0; r < N0_ROWS; r++) dstO[r * ROW_LEN + off] = A[r];
        ST(N0_ROWS);
        CTL(6);
    }
    CTL(2);
}

/* ---------- k-layer in-register block helpers (k <= 6, twiddles built from r_deep) ---------- */
static inline void build_tw_k(fp tw[6][32], int k, const fp *r_deep, int is_inv) {
    fp pows[6];
    pows[k - 1] = *r_deep;
    for (int t = k - 2; t >= 0; t--) fp_sqr(&pows[t], &pows[t + 1]);
    for (int t = 0; t < k; t++) {
        int cnt = 1 << t;
        tw[t][0] = pows[t];
        const fp *ht = is_inv ? H_INV[t + 1] : H_FWD[t + 1];
        for (int m = 1; m < cnt; m++) fp_mul(&tw[t][m], &pows[t], &ht[m]);
    }
}

static inline void blk_fwd_k(fp *a, int k, const fp tw[6][32]) {
    int M = 1 << k;
    for (int t = 0; t < k; t++) {
        int step = M >> t, half = step >> 1, cnt = 1 << t;
        for (int m = 0; m < cnt; m++) {
            const fp *s = &tw[t][m];
            int base = m * step;
            for (int i = 0; i < half; i++) {
                fp u = a[base + i], v; fp_mul(&v, s, &a[base + half + i]);
                fp_add(&a[base + i], &u, &v); fp_sub(&a[base + half + i], &u, &v);
            }
        }
    }
}

static inline void blk_inv_k(fp *a, int k, const fp tw_inv[6][32]) {
    int M = 1 << k;
    for (int t = k - 1; t >= 0; t--) {
        int step = M >> t, half = step >> 1, cnt = 1 << t;
        for (int m = 0; m < cnt; m++) {
            const fp *si = &tw_inv[t][m];
            int base = m * step;
            for (int i = 0; i < half; i++) {
                fp u = a[base + i], v = a[base + half + i], df;
                fp_add(&a[base + i], &u, &v); fp_sub(&df, &u, &v); fp_mul(&a[base + half + i], &df, si);
            }
        }
    }
}

/* Transpose-inverse of 6-layer block reusing EXACT forward twiddles! */
static inline void blk_tinv_6(fp a[64], const fp tw[6][32], const fp *e_scale, const fp *c_inv) {
    for (int t = 5; t >= 0; t--) {
        int step = 64 >> t, half = step >> 1, cnt = 1 << t;
        for (int m = 0; m < cnt; m++) {
            const fp *s = &tw[t][m];
            int base = m * step;
            for (int i = 0; i < half; i++) {
                fp u = a[base + i], v = a[base + half + i], df;
                fp_add(&a[base + i], &u, &v); fp_sub(&df, &u, &v); fp_mul(&a[base + half + i], &df, s);
            }
        }
    }
    fp out[64], ec;
    if (e_scale) {
        fp_mul(&out[0], &a[0], e_scale);
        fp_mul(&ec, e_scale, c_inv);
    } else {
        out[0] = a[0];
        ec = *c_inv;
    }
    for (int i = 1; i < 64; i++) fp_mul(&out[i], &a[64 - i], &ec);
    for (int i = 0; i < 64; i++) a[i] = out[i];
}

/* ---------- MID pass (layers TOP_B .. TOP_B + MID_B - 1; no-op when MID_B == 0) ---------- */
static void mid_pass(fp *buf, int coset, int is_inv) {
#if MID_B > 0
    fp tw[6][32], blk[M_MID];
    for (size_t j = 0; j < N0_ROWS; j++) {
        size_t br = bitrev_u(j, TOP_B);
        size_t e_2n = (2 * 64 * br) + (coset ? 64 : 0);
        fp rd;
        if (!is_inv) psi_pow_2lvl(&rd, e_2n);
        else psi_inv_pow_2lvl(&rd, e_2n);
        build_tw_k(tw, MID_B, &rd, is_inv);
        CTL(5);
        fp *row = buf + j * ROW_LEN;
        for (size_t off = 0; off < 64; off++) {
            for (size_t b = 0; b < M_MID; b++) blk[b] = row[(b << 6) + off];
            LD(M_MID);
            if (!is_inv) blk_fwd_k(blk, MID_B, tw);
            else blk_inv_k(blk, MID_B, tw);
            for (size_t b = 0; b < M_MID; b++) row[(b << 6) + off] = blk[b];
            ST(M_MID);
            CTL(3);
        }
        CTL(2);
    }
    CTL(4);
#else
    (void)buf; (void)coset; (void)is_inv;
#endif
}

/* ---------- BOT6 passes (64-point contiguous blocks, 130..194 field regs) ---------- */
static void bot6_fwd(fp *buf, int coset) {
    fp tw[6][32], a[64];
    for (size_t g = 0; g < N_BLK6; g++) {
        size_t br = bitrev_u(g, TOP_B + MID_B);
        fp rd; psi_pow_2lvl(&rd, (2 * br) + (coset ? 1 : 0));
        build_tw_k(tw, 6, &rd, 0);
        fp *p = buf + (g << 6);
        for (int i = 0; i < 64; i++) a[i] = p[i];
        LD(64);
        blk_fwd_k(a, 6, tw);
        for (int i = 0; i < 64; i++) p[i] = a[i];
        ST(64); CTL(3);
    }
    CTL(4);
}

/* Standalone BOT6 transpose-inverse: on O1 e=1 (or scale_all), on O2 e=DELTA_INV[node]*extra_scale */
static void bot6_tinv(fp *buf, int coset, const fp *extra_node_scale) {
    fp tw[6][32], a[64];
    for (size_t g = 0; g < N_BLK6; g++) {
        size_t node = g >> MID_B;
        size_t br = bitrev_u(g, TOP_B + MID_B);
        fp rd; psi_pow_2lvl(&rd, (2 * br) + (coset ? 1 : 0));
        build_tw_k(tw, 6, &rd, 0);
        fp *p = buf + (g << 6);
        for (int i = 0; i < 64; i++) a[i] = p[i];
        LD(64);
        const fp *cinv = coset ? &BLOCK_CINV_O2[g] : &BLOCK_CINV_O1[g];
        LD(1);
        if (coset) {
            fp es = extra_node_scale ? extra_node_scale[node] : DELTA_INV[node];
            LD(1);
            blk_tinv_6(a, tw, &es, cinv);
        } else {
            blk_tinv_6(a, tw, extra_node_scale, cinv);
        }
        for (int i = 0; i < 64; i++) p[i] = a[i];
        ST(64); CTL(4);
    }
    CTL(4);
}

/* Fused BOT6 on O1: fwd(A1) -> U = A1^2 * k1 -> transpose-inv(U) */
static void bot6_fused_o1(fp *A1, const fp *K1) {
    fp tw[6][32], a[64];
    for (size_t g = 0; g < N_BLK6; g++) {
        size_t br = bitrev_u(g, TOP_B + MID_B);
        fp rd; psi_pow_2lvl(&rd, 2 * br);
        build_tw_k(tw, 6, &rd, 0);
        fp *p = A1 + (g << 6);
        const fp *kp = K1 + (g << 6);
        for (int i = 0; i < 64; i++) a[i] = p[i];
        LD(64);
        blk_fwd_k(a, 6, tw);
        for (int i = 0; i < 64; i++) { fp sq; fp_sqr(&sq, &a[i]); fp_mul(&a[i], &sq, &kp[i]); }
        LD(64);
        blk_tinv_6(a, tw, NULL, &BLOCK_CINV_O1[g]);
        LD(1);
        for (int i = 0; i < 64; i++) p[i] = a[i];
        ST(64); CTL(4);
    }
    CTL(4);
}

/* Fused BOT6 on O2: fwd(U_buf) -> B2' = (A2'^2 + U*g~) * (bit1 ? x_k : 1), store to A2', tinv(e=DELTA_INV[j]) to U_buf */
static void bot6_fused_o2(fp *U_buf, fp *A2p, const fp *Gtilde, int bit1) {
    fp tw[6][32], a[64];
    for (size_t g = 0; g < N_BLK6; g++) {
        size_t node = g >> MID_B;
        size_t br = bitrev_u(g, TOP_B + MID_B);
        fp rd; psi_pow_2lvl(&rd, (2 * br) + 1);
        build_tw_k(tw, 6, &rd, 0);
        fp *up = U_buf + (g << 6), *ap = A2p + (g << 6);
        const fp *gp = Gtilde + (g << 6);
        for (int i = 0; i < 64; i++) a[i] = up[i];
        LD(64);
        blk_fwd_k(a, 6, tw);
        for (int i = 0; i < 64; i++) {
            fp sq, pr, b2;
            fp_sqr(&sq, &ap[i]);
            fp_mul(&pr, &a[i], &gp[i]);
            fp_add(&b2, &sq, &pr);
            if (bit1) {
                fp xk;
                if (i == 0) xk = rd; else { fp_mul(&xk, &rd, &W64_BRV[i]); LD(1); }
                fp_mul(&b2, &b2, &xk);
            }
            ap[i] = b2;
            a[i] = b2;
        }
        LD(128); ST(64);
        fp di = DELTA_INV[node]; LD(2);
        blk_tinv_6(a, tw, &di, &BLOCK_CINV_O2[g]);
        for (int i = 0; i < 64; i++) up[i] = a[i];
        ST(64); CTL(5);
    }
    CTL(4);
}

/* Fused BOT6 Graeffe on O1: fwd(E), fwd(O), G = (E^2 - x_k O^2)/N, tinv(G) into E */
static void bot6_fused_gr(fp *E_buf, const fp *O_buf) {
    fp tw[6][32], e[64], o[64];
    for (size_t g = 0; g < N_BLK6; g++) {
        size_t br = bitrev_u(g, TOP_B + MID_B);
        fp rd; psi_pow_2lvl(&rd, 2 * br);
        build_tw_k(tw, 6, &rd, 0);
        fp *ep = E_buf + (g << 6);
        const fp *op = O_buf + (g << 6);
        for (int i = 0; i < 64; i++) { e[i] = ep[i]; o[i] = op[i]; }
        LD(128);
        blk_fwd_k(e, 6, tw);
        blk_fwd_k(o, 6, tw);
        for (int i = 0; i < 64; i++) {
            fp xk; if (i == 0) xk = rd; else { fp_mul(&xk, &rd, &W64_BRV[i]); LD(1); }
            fp e2, o2, yo2;
            fp_sqr(&e2, &e[i]); fp_sqr(&o2, &o[i]); fp_mul(&yo2, &xk, &o2);
            fp_sub(&e[i], &e2, &yo2);
        }
        /* Fold 1/N into transpose-inverse e_scale! */
        LD(1);
        blk_tinv_6(e, tw, &FP_INV_N, &BLOCK_CINV_O1[g]);
        for (int i = 0; i < 64; i++) ep[i] = e[i];
        ST(64); CTL(5);
    }
    CTL(4);
}

/* Full standalone transforms */
static void vd_fwd(fp *dst, const fp *src, size_t z_rows, int coset) {
    top_fwd(dst, src, z_rows, coset);
    mid_pass(dst, coset, 0);
    bot6_fwd(dst, coset);
}
static void vd_inv(fp *dst, fp *buf, int coset, const fp *extra_scale) {
    bot6_tinv(buf, coset, extra_scale);
    mid_pass(buf, coset, 1);
    top_inv(dst, buf, coset);
}

/* ---------- General power-of-2 FFT (size 2^logN <= N_TR) for Stage C q & Stage D half-gcd ---------- */
static void p2_fft(fp *buf, int logN, int is_inv) {
    size_t N = (size_t)1 << logN;
    /* Split logN into passes of k <= 6 layers (top-down for fwd, bottom-up for inv) */
    int passes[8], np = 0, rem = logN;
    while (rem > 0) { int k = rem >= 6 ? 6 : rem; passes[np++] = k; rem -= k; }
    fp tw[6][32], blk[64];
    if (!is_inv) {
        int d0 = 0;
        for (int p = 0; p < np; p++) {
            int k = passes[p];
            size_t ngrp = (size_t)1 << d0;
            size_t stride = N >> (d0 + k);
            size_t shift_e = (size_t)1 << (NB_BITS + 1 - (d0 + k)); /* 2*N_TR / 2^(d0+k) */
            for (size_t grp = 0; grp < ngrp; grp++) {
                size_t br = bitrev_u(grp, d0);
                fp rd; psi_pow_2lvl(&rd, br * shift_e);
                build_tw_k(tw, k, &rd, 0);
                fp *base = buf + grp * (stride << k);
                for (size_t off = 0; off < stride; off++) {
                    for (int b = 0; b < (1 << k); b++) blk[b] = base[(size_t)b * stride + off];
                    LD((size_t)1 << k);
                    blk_fwd_k(blk, k, tw);
                    for (int b = 0; b < (1 << k); b++) base[(size_t)b * stride + off] = blk[b];
                    ST((size_t)1 << k); CTL(3);
                }
                CTL(4);
            }
            d0 += k;
        }
    } else {
        int d0 = logN;
        for (int p = np - 1; p >= 0; p--) {
            int k = passes[p];
            d0 -= k;
            size_t ngrp = (size_t)1 << d0;
            size_t stride = N >> (d0 + k);
            size_t shift_e = (size_t)1 << (NB_BITS + 1 - (d0 + k));
            for (size_t grp = 0; grp < ngrp; grp++) {
                size_t br = bitrev_u(grp, d0);
                fp rd; psi_inv_pow_2lvl(&rd, br * shift_e);
                build_tw_k(tw, k, &rd, 1);
                fp *base = buf + grp * (stride << k);
                for (size_t off = 0; off < stride; off++) {
                    for (int b = 0; b < (1 << k); b++) blk[b] = base[(size_t)b * stride + off];
                    LD((size_t)1 << k);
                    blk_inv_k(blk, k, tw);
                    for (int b = 0; b < (1 << k); b++) base[(size_t)b * stride + off] = blk[b];
                    ST((size_t)1 << k); CTL(3);
                }
                CTL(4);
            }
        }
    }
}

static fp P2_INV_TAB[20];
static int P2_INV_READY[20];
static void p2_get_invN(fp *out, int logN) {
    if (!P2_INV_READY[logN]) {
        fp Nf; fp_from_u64(&Nf, (uint64_t)1 << logN);
        fp_inv(&P2_INV_TAB[logN], &Nf); CTL(INV_CTL);
        P2_INV_READY[logN] = 1;
    }
    *out = P2_INV_TAB[logN]; LD(1);
}

static void poly_mul_naive_vd(fp *r, const fp *a, size_t la, const fp *b, size_t lb) {
    if (!la || !lb) return;
    size_t lr = la + lb - 1;
    for (size_t k = 0; k < lr; k++) {
        size_t lo = k >= lb ? k - lb + 1 : 0, hi = k < la ? k : la - 1;
        fp acc = FP_ZERO; int first = 1;
        for (size_t i = lo; i <= hi; i++) {
            fp t; fp_mul(&t, &a[i], &b[k - i]);
            if (first) { acc = t; first = 0; } else fp_add(&acc, &acc, &t);
            LD(2); CTL(5);
        }
        r[k] = acc; ST(1); CTL(6);
    }
    CTL(2);
}

static void poly_mul_p2(fp *r, const fp *a, size_t la, const fp *b, size_t lb) {
    if (!la || !lb) return;
    if (la <= 24 || lb <= 24) { poly_mul_naive_vd(r, a, la, b, lb); return; }
    size_t len = la + lb - 1;
    int logN = 1; while (((size_t)1 << logN) < len) logN++;
    size_t N = (size_t)1 << logN;
    fp *A = NEW_FP(N), *B = NEW_FP(N);
    for (size_t i = 0; i < la; i++) A[i] = a[i];
    for (size_t i = la; i < N; i++) A[i] = FP_ZERO;
    for (size_t i = 0; i < lb; i++) B[i] = b[i];
    for (size_t i = lb; i < N; i++) B[i] = FP_ZERO;
    LD(la + lb); ST(2 * N); loopc(2 * N);
    p2_fft(A, logN, 0);
    p2_fft(B, logN, 0);
    for (size_t i = 0; i < N; i++) fp_mul(&A[i], &A[i], &B[i]);
    LD(2 * N); ST(N); loopc(N);
    xfree(B);
    p2_fft(A, logN, 1);
    fp invN; p2_get_invN(&invN, logN);
    for (size_t i = 0; i < len; i++) fp_mul(&r[i], &A[i], &invN);
    LD(len); ST(len); loopc(len);
    xfree(A);
}

#endif
```

### vd_hgcd.h

```c
/* Memory-capped Half-GCD (Stage D) and Cantor-Zassenhaus root isolation (Stage E),
 * using the unified power-of-2 FFT of vd_fft.h with in-place fixed-slot block apply
 * so peak live memory stays strictly <= 4 * N_PTS words across all stages. */
#ifndef VD_HGCD_H
#define VD_HGCD_H
#include "vd_fft.h"

typedef struct { fp *e[4]; size_t len[4]; size_t h; } mat_t;

static size_t trimlen(const fp *c, size_t len) {
    size_t it = 1;
    while (len > 0 && fp_is_zero(&c[len - 1])) { len--; it++; }
    CTL(9 * it); LD(it);
    return len;
}
static fp *dupv(const fp *c, size_t len) {
    fp *r = NEW_FP(len ? len : 1);
    if (len) memcpy(r, c, len * sizeof(fp));
    LD(len); ST(len); loopc(len);
    return r;
}

static void poly_divrem_naive(fp *q, size_t *lq, fp *r, size_t *lr, const fp *a, size_t la, const fp *b, size_t lb) {
    if (la < lb) { *lq = 0; memcpy(r, a, la * sizeof(fp)); LD(la); ST(la); *lr = trimlen(r, la); return; }
    CTL(3);
    if (la == lb + 1 && lb >= 2) {
        fp iv; fp_inv(&iv, &b[lb - 1]); CTL(INV_CTL);
        fp q1, q0, t; fp_mul(&q1, &a[lb], &iv);
        fp_mul(&t, &q1, &b[lb - 2]); fp_sub(&t, &a[lb - 1], &t); fp_mul(&q0, &t, &iv);
        LD(3); q[0] = q0; q[1] = q1; ST(2); *lq = 2; CTL(6);
        fp prev = FP_ZERO;
        for (size_t k = 0; k + 1 < lb; k++) {
            fp bk = b[k], x, y;
            fp_mul(&x, &q0, &bk); fp_sub(&x, &a[k], &x);
            if (k) { fp_mul(&y, &q1, &prev); fp_sub(&x, &x, &y); }
            r[k] = x; prev = bk;
        }
        LD(2 * (lb - 1)); ST(lb - 1); loopc(lb - 1); CTL(4 + 2 * (lb - 1));
        *lr = trimlen(r, lb - 1);
        return;
    }
    fp *w = r;
    if (w != a) { memcpy(w, a, la * sizeof(fp)); LD(la); ST(la); loopc(la); }
    fp iv; fp_inv(&iv, &b[lb - 1]); CTL(INV_CTL);
    *lq = la - lb + 1;
    for (size_t i = la - lb + 1; i-- > 0;) {
        fp qi; fp_mul(&qi, &w[i + lb - 1], &iv); LD(1);
        q[i] = qi; ST(1);
        for (size_t j = 0; j + 1 < lb; j++) { fp t; fp_mul(&t, &qi, &b[j]); fp_sub(&w[i + j], &w[i + j], &t); }
        LD(2 * (lb - 1)); ST(lb - 1); loopc(lb - 1); CTL(lb - 1 + 7);
    }
    *lr = trimlen(w, lb - 1);
}

/* Reversed Newton series inverse g = 1/f mod x^k (used both in Stage C for q and Stage D divrem_fast) */
static void series_inverse(fp *g, const fp *f, size_t lf, size_t k) {
    fp iv; fp_inv(&iv, &f[0]); CTL(INV_CTL); LD(1);
    g[0] = iv; ST(1);
    size_t t = 1;
    while (t < k) {
        size_t t2 = 2 * t < k ? 2 * t : k;
        CTL(8);
        size_t lft = lf < t2 ? lf : t2;
        fp *e = NEW_FP(lft + t - 1);
        poly_mul_p2(e, f, lft, g, t);
        size_t m2 = t2 - t;
        fp *mid = NEW_FP(m2), *h = NEW_FP(2 * m2 - 1);
        for (size_t i = 0; i < m2; i++) mid[i] = (t + i < lft + t - 1) ? e[t + i] : FP_ZERO;
        LD(m2); ST(m2); loopc(m2); CTL(3 * m2);
        xfree(e);
        poly_mul_p2(h, g, m2, mid, m2);
        for (size_t i = 0; i < m2; i++) fp_neg(&g[t + i], &h[i]);
        LD(m2); ST(m2); loopc(m2); CTL(m2);
        xfree(h); xfree(mid);
        t = t2;
    }
}

static void divrem_fast(fp *q, size_t *lq, fp *r, size_t *lr, const fp *a, size_t la, const fp *b, size_t lb) {
    size_t k = la - lb + 1;
    fp *ar = NEW_FP(k), *br = NEW_FP(k), *g = NEW_FP(k);
    for (size_t i = 0; i < k; i++) ar[i] = a[la - 1 - i];
    LD(k); ST(k); loopc(k); CTL(k);
    size_t lbr = lb < k ? lb : k;
    for (size_t i = 0; i < lbr; i++) br[i] = b[lb - 1 - i];
    LD(lbr); ST(lbr); loopc(lbr); CTL(lbr);
    series_inverse(g, br, lbr, k);
    xfree(br);
    fp *qr = NEW_FP(2 * k - 1);
    poly_mul_p2(qr, ar, k, g, k);
    for (size_t i = 0; i < k; i++) q[k - 1 - i] = qr[i];
    LD(k); ST(k); loopc(k); CTL(k);
    *lq = k;
    xfree(ar); xfree(g); xfree(qr);
    fp *pr = NEW_FP(la);
    poly_mul_p2(pr, q, k, b, lb);
    for (size_t i = 0; i + 1 < lb; i++) fp_sub(&r[i], &a[i], &pr[i]);
    LD(2 * (lb - 1)); ST(lb - 1); loopc(lb - 1);
    xfree(pr);
    *lr = trimlen(r, lb - 1);
}

static void divrem_any(fp *q, size_t *lq, fp *r, size_t *lr, const fp *a, size_t la, const fp *b, size_t lb) {
    CTL(3);
    if (la - lb + 1 <= 64 || lb <= 64) { poly_divrem_naive(q, lq, r, lr, a, la, b, lb); return; }
    divrem_fast(q, lq, r, lr, a, la, b, lb);
}

static void mat_set_identity(mat_t *R) {
    for (int i = 0; i < 4; i++) { R->e[i] = NEW_FP(1); R->len[i] = 0; }
    R->e[0][0] = FP_ONE; R->len[0] = 1; R->e[3][0] = FP_ONE; R->len[3] = 1; ST(2); R->h = 0;
}
static void mat_free(mat_t *R) { for (int i = 0; i < 4; i++) { if (R->e[i]) xfree(R->e[i]); R->e[i] = NULL; } }

static size_t mul_add_q2(fp **res, const fp *e, size_t le, const fp *q, const fp *f, size_t lf) {
    size_t lt = le ? le + 1 : 0, lo = lt > lf ? lt : lf;
    fp *o = NEW_FP(lo ? lo : 1), prev = FP_ZERO;
    for (size_t k = 0; k < lo; k++) {
        fp acc = FP_ZERO, t; int have = 0;
        if (k < le) { fp ek = e[k]; fp_mul(&acc, &ek, &q[0]); have = 1; if (k) { fp_mul(&t, &prev, &q[1]); fp_add(&acc, &acc, &t); } prev = ek; }
        else if (k == le && le) { fp_mul(&acc, &prev, &q[1]); have = 1; }
        if (k < lf) { if (have) fp_add(&acc, &acc, &f[k]); else acc = f[k]; }
        o[k] = acc;
    }
    LD(le + lf); ST(lo); loopc(lo); CTL(8 + 8 * lo);
    *res = o; return trimlen(o, lo);
}
static size_t poly_mul_add_small(fp **res, const fp *e, size_t le, const fp *q, size_t lq, const fp *f, size_t lf) {
    size_t lt = (le && lq) ? le + lq - 1 : 0, lo = lt > lf ? lt : lf;
    fp *o = NEW_FP(lo ? lo : 1);
    for (size_t i = 0; i < lo; i++) o[i] = FP_ZERO;
    ST(lo); loopc(lo);
    if (lt) {
        fp *t = NEW_FP(lt);
        poly_mul_p2(t, e, le, q, lq);
        for (size_t i = 0; i < lt; i++) o[i] = t[i];
        LD(lt); ST(lt); loopc(lt); xfree(t);
    }
    for (size_t i = 0; i < lf; i++) fp_add(&o[i], &o[i], &f[i]);
    LD(2 * lf); ST(lf); loopc(lf);
    *res = o; return trimlen(o, lo);
}
static void mat_mulQ(mat_t *R, const fp *q, size_t lq) {
    fp *n0, *n2; size_t l0, l2;
    if (lq == 2) {
        CTL(2);
        l0 = mul_add_q2(&n0, R->e[0], R->len[0], q, R->e[1], R->len[1]);
        l2 = mul_add_q2(&n2, R->e[2], R->len[2], q, R->e[3], R->len[3]);
    } else {
        l0 = poly_mul_add_small(&n0, R->e[0], R->len[0], q, lq, R->e[1], R->len[1]);
        l2 = poly_mul_add_small(&n2, R->e[2], R->len[2], q, lq, R->e[3], R->len[3]);
    }
    xfree(R->e[1]); xfree(R->e[3]);
    R->e[1] = R->e[0]; R->len[1] = R->len[0];
    R->e[3] = R->e[2]; R->len[3] = R->len[2];
    R->e[0] = n0; R->len[0] = l0; R->e[2] = n2; R->len[2] = l2;
    R->h++;
}

/* Matrix multiply out = A * B using power-of-2 shared spectra (very lean: 2N + 2N + 4*L) */
static void mat_mul_p2(mat_t *out, const mat_t *A, const mat_t *B) {
    size_t Lmax = 1, L[4];
    for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) {
        size_t l = 0;
        for (int t = 0; t < 2; t++) {
            size_t la = A->len[2 * i + t], lb = B->len[2 * t + j];
            if (la && lb && la + lb - 1 > l) l = la + lb - 1;
        }
        L[2 * i + j] = l; if (l > Lmax) Lmax = l;
    }
    out->h = A->h + B->h; CTL(60);
    if (Lmax <= 48) {
        for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) {
            size_t l = L[2 * i + j]; fp *o = NEW_FP(l ? l : 1);
            for (size_t u = 0; u < l; u++) o[u] = FP_ZERO;
            ST(l); loopc(l);
            for (int t = 0; t < 2; t++) {
                size_t la = A->len[2 * i + t], lb = B->len[2 * t + j];
                if (!la || !lb) continue;
                fp *tmp = NEW_FP(la + lb - 1);
                poly_mul_naive_vd(tmp, A->e[2 * i + t], la, B->e[2 * t + j], lb);
                for (size_t u = 0; u < la + lb - 1; u++) fp_add(&o[u], &o[u], &tmp[u]);
                LD(2 * (la + lb - 1)); ST(la + lb - 1); loopc(la + lb - 1); xfree(tmp);
            }
            out->e[2 * i + j] = o; out->len[2 * i + j] = trimlen(o, l);
        }
        return;
    }
    int logN = 1; while (((size_t)1 << logN) < Lmax) logN++;
    size_t N = (size_t)1 << logN;
    fp *SA[4], *SB[4];
    for (int k = 0; k < 4; k++) {
        SA[k] = NEW_FP(N);
        for (size_t u = 0; u < A->len[k]; u++) SA[k][u] = A->e[k][u];
        for (size_t u = A->len[k]; u < N; u++) SA[k][u] = FP_ZERO;
        LD(A->len[k]); ST(N); loopc(N);
        if (A->len[k]) p2_fft(SA[k], logN, 0);
    }
    for (int k = 0; k < 4; k++) {
        SB[k] = NEW_FP(N);
        for (size_t u = 0; u < B->len[k]; u++) SB[k][u] = B->e[k][u];
        for (size_t u = B->len[k]; u < N; u++) SB[k][u] = FP_ZERO;
        LD(B->len[k]); ST(N); loopc(N);
        if (B->len[k]) p2_fft(SB[k], logN, 0);
    }
    fp invN; p2_get_invN(&invN, logN);
    fp *tmp = NEW_FP(N);
    for (int i = 0; i < 2; i++) for (int j = 0; j < 2; j++) {
        int idx = 2 * i + j;
        for (size_t u = 0; u < N; u++) {
            fp p0, p1;
            fp_mul(&p0, &SA[2 * i][u], &SB[j][u]);
            fp_mul(&p1, &SA[2 * i + 1][u], &SB[2 + j][u]);
            fp_add(&tmp[u], &p0, &p1);
        }
        LD(4 * N); ST(N); loopc(N);
        p2_fft(tmp, logN, 1);
        size_t l = L[idx]; fp *o = NEW_FP(l ? l : 1);
        for (size_t u = 0; u < l; u++) fp_mul(&o[u], &tmp[u], &invN);
        LD(l); ST(l); loopc(l);
        out->e[idx] = o; out->len[idx] = trimlen(o, l);
    }
    xfree(tmp);
    for (int k = 0; k < 4; k++) { xfree(SA[k]); xfree(SB[k]); }
}

/* In-place fixed-slot block apply (a, b) := R^{-1}(a, b) = (-1)^h * (r22 a - r12 b, r11 b - r21 a).
 * Uses ONLY 6 * N_blk words of scratch (with N_blk <= N_TR/4), overwriting a and b in place from
 * highest block down to block 0 so peak live memory NEVER exceeds 4 * N_PTS words! */
static void apply_inv_inplace(fp *a, size_t *la_p, fp *b, size_t *lb_p, mat_t *R, int consume_R) {
    if (R->h == 0) { if (consume_R) mat_free(R); return; }
    size_t la = *la_p, lb = *lb_p;
    size_t max_r = 1;
    for (int k = 0; k < 4; k++) if (R->len[k] > max_r) max_r = R->len[k];
    size_t h_deg = max_r - 1;
    /* Choose transform size N_blk >= 2 * max_r, capped at N_TR / 16 (RR>=1) or N_TR / 8 (RR==0) so Stage D <= 4 * N_PTS! */
#if RR == 0
    size_t cap_blk = (N_TR >> 3);
#else
    size_t cap_blk = (N_TR >> 4);
#endif
    size_t target = la < cap_blk ? la : cap_blk;
    if (target < 2 * max_r) target = 2 * max_r;
    int logN = 1; while (((size_t)1 << logN) < target) logN++;
    size_t N = (size_t)1 << logN;
    size_t B = (N >= la) ? la : (N - h_deg);
    if (B == 0) die("apply_inv_inplace B==0", 9);

    /* Transform 4 matrix entries into S[0..3] of size N; free R immediately if consume_R! */
    fp *S[4];
    for (int k = 0; k < 4; k++) {
        S[k] = NEW_FP(N);
        for (size_t u = 0; u < R->len[k]; u++) S[k][u] = R->e[k][u];
        for (size_t u = R->len[k]; u < N; u++) S[k][u] = FP_ZERO;
        LD(R->len[k]); ST(N); loopc(N);
        if (R->len[k]) p2_fft(S[k], logN, 0);
    }
    int sgn = (R->h & 1) ? -1 : 1;
    if (consume_R) mat_free(R);

    fp invN; p2_get_invN(&invN, logN);
    fp sc = invN; if (sgn < 0) fp_neg(&sc, &invN);

    fp *WA = NEW_FP(N), *WB = NEW_FP(N);
    size_t nblk = (la + B - 1) / B;
    /* Process blocks from highest (nblk-1) down to 0 so overwriting [blk*B ..) never clobbers lower inputs! */
    for (size_t blk = nblk; blk-- > 0;) {
        size_t out_lo = blk * B;
        size_t out_hi = out_lo + B; if (out_hi > la) out_hi = la;
        size_t in_lo = (out_lo > h_deg) ? (out_lo - h_deg) : 0;
        size_t drop = out_lo - in_lo; /* <= h_deg; cyclic wrap lands strictly in [0 .. h_deg-1] < drop! */
        size_t win_a = (out_hi > in_lo) ? (out_hi - in_lo) : 0;
        size_t win_b = (lb > in_lo) ? ((out_hi < lb ? out_hi : lb) - in_lo) : 0;
        if (N >= la && blk == 0) {
            /* Whole-pair direct cyclic fold mod X^N - 1 (exact since deg c, deg d < la <= N!) */
            for (size_t u = 0; u < N; u++) { WA[u] = u < la ? a[u] : FP_ZERO; WB[u] = u < lb ? b[u] : FP_ZERO; }
            LD(la + lb); ST(2 * N); loopc(2 * N);
        } else {
            for (size_t u = 0; u < win_a; u++) WA[u] = a[in_lo + u];
            for (size_t u = win_a; u < N; u++) WA[u] = FP_ZERO;
            for (size_t u = 0; u < win_b; u++) WB[u] = b[in_lo + u];
            for (size_t u = win_b; u < N; u++) WB[u] = FP_ZERO;
            LD(win_a + win_b); ST(2 * N); loopc(2 * N);
        }
        p2_fft(WA, logN, 0);
        p2_fft(WB, logN, 0);
        for (size_t u = 0; u < N; u++) {
            fp A_u = WA[u], B_u = WB[u], p0, p1, c_u, d_u;
            /* c = sgn * (r22 a - r12 b), d = sgn * (r11 b - r21 a) */
            fp_mul(&p0, &S[3][u], &A_u); fp_mul(&p1, &S[1][u], &B_u); fp_sub(&c_u, &p0, &p1);
            fp_mul(&p0, &S[0][u], &B_u); fp_mul(&p1, &S[2][u], &A_u); fp_sub(&d_u, &p0, &p1);
            WA[u] = c_u; WB[u] = d_u;
        }
        LD(6 * N); ST(2 * N); loopc(N);
        p2_fft(WA, logN, 1);
        p2_fft(WB, logN, 1);
        size_t cnt = out_hi - out_lo;
        for (size_t u = 0; u < cnt; u++) {
            fp_mul(&a[out_lo + u], &WA[drop + u], &sc);
            fp_mul(&b[out_lo + u], &WB[drop + u], &sc);
        }
        LD(2 * cnt); ST(2 * cnt); loopc(cnt); CTL(12);
    }
    xfree(WA); xfree(WB);
    for (int k = 0; k < 4; k++) xfree(S[k]);
    *la_p = trimlen(a, la);
    *lb_p = trimlen(b, la);
}

static void hgcd_base(mat_t *R, fp **c, size_t *lc, fp **d, size_t *ld, const fp *a, size_t la, const fp *b, size_t lb, size_t k, int want_mat) {
    fp *x = dupv(a, la), *y = dupv(b, lb);
    size_t lx = la, ly = lb, sum = 0;
    if (want_mat) mat_set_identity(R);
    while (ly > 0) {
        size_t dq = lx - ly; CTL(6);
        if (dq > k - sum) break;
        fp *q = NEW_FP(dq + 1), *r = NEW_FP(lx); size_t lq, lr;
        poly_divrem_naive(q, &lq, r, &lr, x, lx, y, ly);
        if (want_mat) mat_mulQ(R, q, lq);
        sum += dq;
        xfree(x); x = y; lx = ly; y = r; ly = lr; xfree(q);
    }
    if (c) { *c = x; *lc = lx; } else xfree(x);
    if (d) { *d = y; *ld = ly; } else xfree(y);
}

static void hgcd_rec(mat_t *R, const fp *a, size_t la, const fp *b, size_t lb, size_t k) {
    CTL(24);
    size_t n = la - 1;
    if (lb == 0 || n - (lb - 1) > k) { mat_set_identity(R); return; }
    if (k <= 64) { hgcd_base(R, NULL, NULL, NULL, NULL, a, la, b, lb, k, 1); return; }
    size_t k1 = (k + 1) / 2; if (2 * k1 > n) k1 = n / 2;
    size_t s = n - 2 * k1;
    mat_t R1;
    hgcd_rec(&R1, a + s, la - s, b + s, lb > s ? lb - s : 0, k1);
    fp *cc = dupv(a, la), *dd = NEW_FP(la);
    for (size_t i = 0; i < lb; i++) dd[i] = b[i];
    for (size_t i = lb; i < la; i++) dd[i] = FP_ZERO;
    LD(lb); ST(la); loopc(la);
    size_t lcc = la, ldd = lb;
    apply_inv_inplace(cc, &lcc, dd, &ldd, &R1, 0);
    if (ldd == 0 || (lcc - 1) - (ldd - 1) + (n - (lcc - 1)) > k) {
        *R = R1; xfree(cc); xfree(dd); return;
    }
    /* One division step */
    size_t dq = lcc - ldd;
    fp *q = NEW_FP(dq + 1), *r = NEW_FP(lcc); size_t lq, lr;
    divrem_any(q, &lq, r, &lr, cc, lcc, dd, ldd);
    mat_mulQ(&R1, q, lq); xfree(q); xfree(cc);
    size_t done = n - (ldd - 1);
    if (lr == 0 || done >= k) { *R = R1; xfree(dd); xfree(r); return; }
    size_t k2 = k - done;
    size_t n2 = ldd - 1;
    size_t s2 = (n2 > 2 * k2) ? (n2 - 2 * k2) : 0;
    mat_t R2;
    hgcd_rec(&R2, dd + s2, ldd - s2, r + s2, lr > s2 ? lr - s2 : 0, k2);
    xfree(dd); xfree(r);
    mat_mul_p2(R, &R1, &R2);
    mat_free(&R1); mat_free(&R2);
}

/* Memory-capped outer GCD: a (la <= M_DEG+1) and b (lb <= M_DEG) are mutated in place (caller-owned buffers of size >= M_DEG+1).
 * Outer step budget k <= N_TR / 8 so hgcd_rec + apply_inv_inplace NEVER exceed 4 * N_PTS words! */
static size_t gcd_lean_inplace(fp *a, size_t la, fp *b, size_t lb) {
#if RR == 0
    const size_t K_CAP = (N_TR >> 4);
#else
    const size_t K_CAP = (N_TR >> 5); /* window 2k <= N_TR/16, mat_mul <= 9*N_TR/16 -> STRICTLY <= 4 * N_PTS! */
#endif
    la = trimlen(a, la); lb = trimlen(b, lb);
    while (lb > 0) {
        CTL(10);
        if (la < lb) {
            for (size_t i = 0; i < lb; i++) { fp t = a[i]; a[i] = b[i]; b[i] = t; }
            LD(2 * lb); ST(2 * lb); loopc(lb);
            size_t tl = la; la = lb; lb = tl;
        }
        size_t n = la - 1;
        if (lb <= 96 || (n - (lb - 1)) > n / 2) {
            size_t dq = la - lb;
            fp *q = NEW_FP(dq + 1), *r = NEW_FP(la); size_t lq, lr;
            divrem_any(q, &lq, r, &lr, a, la, b, lb);
            xfree(q);
            for (size_t i = 0; i < lb; i++) a[i] = b[i];
            for (size_t i = 0; i < lr; i++) b[i] = r[i];
            LD(lb + lr); ST(lb + lr); loopc(lb + lr);
            xfree(r); la = lb; lb = lr; continue;
        }
        size_t k = n / 2; if (k > K_CAP) k = K_CAP;
        size_t s = n - 2 * k;
        mat_t R1;
        hgcd_rec(&R1, a + s, la - s, b + s, lb > s ? lb - s : 0, k);
        if (R1.h > 0) {
            apply_inv_inplace(a, &la, b, &lb, &R1, 1);
        } else {
            mat_free(&R1);
        }
        if (lb == 0) break;
        /* One division step */
        size_t dq = la - lb;
        fp *q = NEW_FP(dq + 1), *r = NEW_FP(la); size_t lq, lr;
        divrem_any(q, &lq, r, &lr, a, la, b, lb);
        xfree(q);
        for (size_t i = 0; i < lb; i++) a[i] = b[i];
        for (size_t i = 0; i < lr; i++) b[i] = r[i];
        LD(lb + lr); ST(lb + lr); loopc(lb + lr);
        xfree(r); la = lb; lb = lr;
    }
    /* Make monic */
    if (la > 0) {
        fp il; fp_inv(&il, &a[la - 1]); CTL(INV_CTL); LD(1);
        for (size_t i = 0; i + 1 < la; i++) fp_mul(&a[i], &a[i], &il);
        a[la - 1] = FP_ONE; LD(la - 1); ST(la); loopc(la);
    }
    return la;
}

/* ---------- Stage E: Cantor-Zassenhaus root isolation (only runs if deg G >= 2) ---------- */
static uint64_t cz_rng = 0x9e3779b97f4a7c15ULL;
static void cz_rnd_fp(fp *a) {
    uint64_t v[4];
    for (int i = 0; i < 4; i++) { cz_rng ^= cz_rng << 13; cz_rng ^= cz_rng >> 7; cz_rng ^= cz_rng << 17; v[i] = cz_rng; }
    v[3] &= 0x3fffffffffffffffULL;
    fp_from_limbs(a, v); X.rnd++; CTL(10);
}
static void poly_mod_small(fp *r, size_t *lr, const fp *a, size_t la, const fp *g, size_t lg) {
    fp *w = dupv(a, la);
    if (la >= lg) {
        fp *q = NEW_FP(la - lg + 1); size_t lq;
        poly_divrem_naive(q, &lq, w, lr, w, la, g, lg);
        xfree(q);
    } else *lr = trimlen(w, la);
    for (size_t i = 0; i < *lr; i++) r[i] = w[i];
    LD(*lr); ST(*lr); loopc(*lr); xfree(w);
}
static void poly_gcd_small(fp *out, size_t *lo, const fp *a, size_t la, const fp *b, size_t lb) {
    fp *x = dupv(a, la), *y = dupv(b, lb); size_t lx = trimlen(x, la), ly = trimlen(y, lb);
    while (ly > 0) {
        fp *q = NEW_FP(lx >= ly ? lx - ly + 1 : 1), *r = NEW_FP(lx ? lx : 1); size_t lq, lr;
        poly_divrem_naive(q, &lq, r, &lr, x, lx, y, ly);
        xfree(q); xfree(x); x = y; lx = ly; y = r; ly = lr;
    }
    xfree(y);
    if (lx > 0) {
        fp il; fp_inv(&il, &x[lx - 1]); CTL(INV_CTL);
        for (size_t i = 0; i + 1 < lx; i++) fp_mul(&out[i], &x[i], &il);
        out[lx - 1] = FP_ONE; LD(lx); ST(lx); loopc(lx);
    }
    *lo = lx; xfree(x);
}
static void isolate_one_root(fp *root, const fp *G, size_t lG) {
    size_t d = lG - 1;
    if (d == 1) { fp_neg(root, &G[0]); LD(1); CTL(2); return; }
    fp *H = dupv(G, lG); size_t lH = lG;
    uint64_t pm1[4], half[4]; limbs_sub1_v(pm1, PALLAS_P); limbs_shr_v(half, pm1, 1);
    while (lH > 2) {
        fp sh; cz_rnd_fp(&sh);
        fp *res = NEW_FP(lH), *base = NEW_FP(lH), *prod = NEW_FP(2 * lH);
        res[0] = FP_ONE; size_t lres = 1;
        base[0] = sh; base[1] = FP_ONE; size_t lbase = 2; ST(3);
        for (int bit = 0; bit < 254; bit++) {
            if ((half[bit >> 6] >> (bit & 63)) & 1) {
                poly_mul_naive_vd(prod, res, lres, base, lbase);
                poly_mod_small(res, &lres, prod, lres + lbase - 1, H, lH);
            }
            poly_mul_naive_vd(prod, base, lbase, base, lbase);
            poly_mod_small(base, &lbase, prod, 2 * lbase - 1, H, lH);
            CTL(8);
        }
        if (lres > 0) fp_sub(&res[0], &res[0], &FP_ONE); else { fp_neg(&res[0], &FP_ONE); lres = 1; }
        lres = trimlen(res, lres);
        fp *T = NEW_FP(lH); size_t lT = 0;
        poly_gcd_small(T, &lT, H, lH, res, lres);
        xfree(res); xfree(base); xfree(prod);
        if (lT >= 2 && lT < lH) { xfree(H); H = T; lH = lT; } else xfree(T);
    }
    fp_neg(root, &H[0]); LD(1); xfree(H);
}

#endif
```

### vd_poseidon.c

```c
/* Orchard Poseidon (r = RR in {0, 1, 2}) deterministic collision finder:
 *   - Exact runtime-derived scaled line program L (135 + 12*r ops, preprocessing_log2 = 0)
 *   - Truncated TOP | MID | BOT6 transforms on O1 and native-negacyclic O2 (zero partial rows, zero twists)
 *   - Value-domain Graeffe prefix (s = 12/14/16 steps) + Montgomery powering (4*n' words peak live set)
 *   - Memory-capped Half-GCD with in-place fixed-slot block apply (Stage D <= 4*n' words)
 *   - Strict 86ebd942 operation counting (LD=2, ST=2, pallas.c field counters) + static .bss ARENA. */
#include "line_L.h"
#include "vd_hgcd.h"

static fp S64_BRV[64], S64_INV_BRV[64];
static fp STAGE_B_SCALE;

static void stage_b_tables_init(const line_L_t *L) {
    /* STAGE_B_SCALE = OUTSCALE / (2 * fD0 * N_TR) */
    fp two, den, iden;
    fp_from_u64(&two, 2);
    fp_mul(&den, &two, &L->fD0);
    fp_mul(&den, &den, &FP_N_TR);
    fp_inv(&iden, &den); CTL(INV_CTL);
    fp_mul(&STAGE_B_SCALE, &L->OUTSCALE, &iden);

    /* S64_BRV[i] = psi^((N_TR >> 6) * bitrev(i, 6)); squares to W64_BRV[i] */
    for (int i = 0; i < 64; i++) {
        size_t br = bitrev_u((size_t)i, 6);
        size_t e = (N_TR >> 6) * br;
        psi_pow_2lvl(&S64_BRV[i], e);
        fp si; psi_inv_pow_2lvl(&si, e);
        fp_mul(&S64_INV_BRV[i], &STAGE_B_SCALE, &si);
        ST(2);
    }
    loopc(64);
}

/* Stage B: evaluate monic g_c directly in place in g_out[0..N_PTS-1] on O1 using L + folded STAGE_B_SCALE */
static void build_g_o1(fp *g_out, const line_L_t *L, const fp *c) {
    fp cp; fp_add(&cp, c, &L->E0_0);
    LD(59);
    for (size_t g = 0; g < N_BLK6; g++) {
        size_t br = bitrev_u(g, TOP_B + MID_B);
        fp s_blk, si_blk;
        psi_pow_2lvl(&s_blk, br);
        psi_inv_pow_2lvl(&si_blk, br);
        fp *dst = g_out + (g << 6);
        for (int i = 0; i < 64; i++) {
            fp s, si, x1, x2, f1, f2, df;
            fp_mul(&s, &s_blk, &S64_BRV[i]);
            fp_mul(&si, &si_blk, &S64_INV_BRV[i]);
            LD(2);
            fp_add(&x1, &cp, &s);
            fp_sub(&x2, &cp, &s);
            L_eval(&f1, L, &x1);
            L_eval(&f2, L, &x2);
            fp_sub(&df, &f1, &f2);
            fp_mul(&dst[i], &df, &si);
            ST(1); CTL(5);
        }
        CTL(4);
    }
    CTL(2);
    vd_inv(g_out, g_out, 0, NULL);
    CTL(10);
    if (!fp_eq(&g_out[M_DEG], &FP_ONE)) die("build_g_o1: g[M_DEG] != 1!", 7);
}

static int ebit_u(const uint64_t E[4], int i) { return (int)((E[i >> 6] >> (i & 63)) & 1); }

/* Stage C: GR_STEPS Graeffe steps + value-domain Montgomery powering.
 * Frees *g_ptr right after transforming g^(s) into O1/O2, and re-allocates *g_ptr & *R_ptr after freeing K1 & A1,
 * so peak live set across ALL of Stage C is STRICTLY 4 arrays of N_PTS words! */
static void stage_c_vd(fp **g_ptr, fp **R_ptr) {
    fp *g_io = *g_ptr;
    /* 1. Graeffe prefix (GR_STEPS steps) using two temporary N_PTS buffers E_buf and O_buf (live = 3*N_PTS) */
    fp *E_buf = NEW_FP(N_PTS), *O_buf = NEW_FP(N_PTS);
    for (int st = 0; st < GR_STEPS; st++) {
        top_gr_fwd(E_buf, O_buf, g_io);
        mid_pass(E_buf, 0, 0);
        mid_pass(O_buf, 0, 0);
        bot6_fused_gr(E_buf, O_buf);
        mid_pass(E_buf, 0, 1);
        top_inv(E_buf, E_buf, 0);
        for (size_t i = 0; i <= M_DEG; i++) g_io[i] = E_buf[i];
        LD(M_DEG + 1); ST(M_DEG + 1); loopc(M_DEG + 1);
        CTL(10);
    }
    xfree(O_buf); xfree(E_buf);

    /* 2. Exponent e' = (p - 1) / 2^(GR_STEPS + 1) and top V_BITS prefix v */
    uint64_t pm1[4], ep[4];
    limbs_sub1_v(pm1, PALLAS_P);
    limbs_shr_v(ep, pm1, GR_STEPS + 1);
    int top_bit = 255;
    while (top_bit > 0 && !ebit_u(ep, top_bit)) { top_bit--; CTL(6); }
    size_t v = 0;
    for (int b = top_bit; b > top_bit - V_BITS; b--) { v = (v << 1) | (size_t)ebit_u(ep, b); CTL(6); }
    size_t ell = v + N_PTS - M_DEG + 1;

    /* 3. Allocate A2p in slot 1 BEFORE q temps so [2*N_PTS .. 4*N_PTS) stays 100% unfragmented! */
    fp *A2p = NEW_FP(N_PTS);
    fp *gr = NEW_FP(ell), *inv_gr = NEW_FP(ell);
    for (size_t i = 0; i < ell; i++) gr[i] = (i <= M_DEG) ? g_io[M_DEG - i] : FP_ZERO;
    LD(ell); ST(ell); loopc(ell);
    series_inverse(inv_gr, gr, ell, ell);
    xfree(gr);
    fp *p1r = NEW_FP(ell), *qr = NEW_FP(2 * ell - 1);
    for (size_t i = 0; i < ell; i++) {
        if ((i % ROW_LEN) == 0 && (i / ROW_LEN) <= N0_ROWS) {
            p1r[i] = P1_COEFF[N0_ROWS - (i / ROW_LEN)]; LD(1);
        } else {
            p1r[i] = FP_ZERO;
        }
        ST(1); CTL(4);
    }
    loopc(ell);
    poly_mul_p2(qr, p1r, ell, inv_gr, ell);
    xfree(p1r); xfree(inv_gr);
    for (size_t i = 0; i < ell; i++) A2p[i] = qr[ell - 1 - i];
    for (size_t i = ell; i < N_PTS; i++) A2p[i] = FP_ZERO;
    LD(ell); ST(N_PTS); loopc(N_PTS);
    xfree(qr);

    /* 4. Transform g^(s) to O1 (in K1) and O2 (in Gtilde), then FREE g_io BEFORE allocating A1 -> STRICTLY 4*N_PTS! */
    fp *Gtilde = NEW_FP(N_PTS), *K1 = NEW_FP(N_PTS);
    for (size_t i = 0; i <= M_DEG; i++) { Gtilde[i] = g_io[i]; K1[i] = g_io[i]; }
    for (size_t i = M_DEG + 1; i < N_PTS; i++) { Gtilde[i] = FP_ZERO; K1[i] = FP_ZERO; }
    LD(M_DEG + 1); ST(2 * N_PTS); loopc(N_PTS);
    xfree(g_io); *g_ptr = NULL;
    vd_fwd(K1, K1, N0_ROWS, 0);
    vd_fwd(Gtilde, Gtilde, N0_ROWS, 1);

    /* Forward-transform q (in A2p) onto O2 */
    size_t z_q = (ell + ROW_LEN - 1) / ROW_LEN;
    vd_fwd(A2p, A2p, z_q, 1);

    /* 5. Build A1 = (X^v P1) on O2 using single-monomial node identity */
    fp *A1 = NEW_FP(N_PTS);
    for (size_t i = 0; i < N_PTS; i++) A1[i] = FP_ZERO;
    ST(N_PTS); loopc(N_PTS);
    size_t q_v = v / ROW_LEN, r_v = v % ROW_LEN;
    for (size_t j = 0; j < N0_ROWS; j++) {
        fp pw = FP_ONE, base = R2_NODE[j]; LD(2);
        size_t e_qv = q_v;
        while (e_qv) { if (e_qv & 1) fp_mul(&pw, &pw, &base); e_qv >>= 1; if (e_qv) fp_sqr(&base, &base); CTL(4); }
        fp_mul(&A1[j * ROW_LEN + r_v], &pw, &DELTA_INV[j]); ST(1);
    }
    mid_pass(A1, 1, 0);
    bot6_fwd(A1, 1);

    /* 6. Form A0' = DELTA[j] * (X^v P1 - q * g) on O2 (in A2p) and g~ = DELTA[j]^2 * g on O2 (in Gtilde) */
    for (size_t j = 0; j < N0_ROWS; j++) {
        fp d1 = DELTA[j], d2; fp_sqr(&d2, &d1); LD(1);
        size_t base = j * ROW_LEN;
        for (size_t i = 0; i < ROW_LEN; i++) {
            fp qg, a0;
            fp_mul(&qg, &A2p[base + i], &Gtilde[base + i]);
            fp_sub(&a0, &A1[base + i], &qg);
            fp_mul(&A2p[base + i], &a0, &d1);
            fp_mul(&Gtilde[base + i], &Gtilde[base + i], &d2);
        }
        LD(3 * ROW_LEN); ST(2 * ROW_LEN); loopc(ROW_LEN);
    }

    /* 7. Move A0' -> A1 = N * A0 on O1 (leave BOT6_fwd to loop) */
    for (size_t i = 0; i < N_PTS; i++) A1[i] = A2p[i];
    LD(N_PTS); ST(N_PTS); loopc(N_PTS);
    bot6_tinv(A1, 1, NULL);
    mid_pass(A1, 1, 1);
    top_fused_switch(A1, 1, 0);
    mid_pass(A1, 0, 0);

    /* 8. Compute K1 = -1 / (N^3 * g) on O1 by chunked batch inversion (chunk = 256 words) */
    fp ch_pref[256];
    for (size_t base = 0; base < N_PTS; base += 256) {
        size_t cnt = (N_PTS - base < 256) ? (N_PTS - base) : 256;
        ch_pref[0] = K1[base]; LD(1);
        for (size_t i = 1; i < cnt; i++) { fp_mul(&ch_pref[i], &ch_pref[i - 1], &K1[base + i]); LD(1); }
        CTL(10); if (fp_is_zero(&ch_pref[cnt - 1])) die("g^(s) vanished on O1!", 8);
        fp iv; fp_inv(&iv, &ch_pref[cnt - 1]); CTL(INV_CTL);
        fp_mul(&iv, &iv, &FP_NEG_INV_N3);
        for (size_t i = cnt; i-- > 0;) {
            if (i > 0) {
                fp gv = K1[base + i]; LD(1);
                fp_mul(&K1[base + i], &iv, &ch_pref[i - 1]); ST(1);
                fp_mul(&iv, &iv, &gv);
            } else {
                K1[base] = iv; ST(1);
            }
        }
        loopc(2 * cnt);
    }

    /* 9. Value-domain Montgomery squaring loop */
    fp alpha = FP_ONE;
    for (int bit = top_bit - V_BITS; bit >= 0; bit--) {
        int b1 = ebit_u(ep, bit); CTL(8);
        bot6_fused_o1(A1, K1);
        mid_pass(A1, 0, 1);
        top_fused_switch(A1, 0, 1);
        mid_pass(A1, 1, 0);
        bot6_fused_o2(A1, A2p, Gtilde, b1);
        mid_pass(A1, 1, 1);
        top_fused_switch(A1, 1, 0);
        mid_pass(A1, 0, 0);
        fp_sqr(&alpha, &alpha);
    }

    /* 10. Exit step Mont(A, 1) */
    bot6_fwd(A1, 0);
    for (size_t i = 0; i < N_PTS; i++) {
        fp nk; fp_mul(&nk, &K1[i], &FP_N_TR);
        fp_mul(&A1[i], &A1[i], &nk);
    }
    LD(2 * N_PTS); ST(N_PTS); loopc(N_PTS);
    xfree(K1);

    bot6_tinv(A1, 0, NULL);
    mid_pass(A1, 0, 1);
    top_fused_switch(A1, 0, 1);
    mid_pass(A1, 1, 0);
    bot6_fwd(A1, 1);

    for (size_t j = 0; j < N0_ROWS; j++) {
        fp d1 = DELTA[j]; LD(1);
        size_t base = j * ROW_LEN;
        for (size_t i = 0; i < ROW_LEN; i++) {
            fp t1, t2;
            fp_mul(&t1, &d1, &A2p[base + i]);
            fp_mul(&t2, &A1[base + i], &Gtilde[base + i]);
            fp_add(&A2p[base + i], &t1, &t2);
        }
        LD(3 * ROW_LEN); ST(ROW_LEN); loopc(ROW_LEN);
    }
    xfree(A1);

    /* 11. Two in-place O2 inverses: A2p -> kappa*(R - 1), Gtilde -> monic g^(s)! Hand both N_PTS buffers directly to Stage D! */
    vd_inv(A2p, A2p, 1, NULL);
    fp kappa; fp_mul(&kappa, &FP_N_TR, &alpha);
    fp_sub(&A2p[0], &A2p[0], &kappa);

    fp g_scale[N0_ROWS];
    for (size_t j = 0; j < N0_ROWS; j++) {
        fp d2; fp_sqr(&d2, &DELTA_INV[j]); fp_mul(&g_scale[j], &d2, &FP_INV_N);
        LD(1); ST(1);
    }
    loopc(N0_ROWS);
    vd_inv(Gtilde, Gtilde, 1, g_scale);
    /* Verify monic g^(s) leading coeff == 1 */
    CTL(10); if (!fp_eq(&Gtilde[M_DEG], &FP_ONE)) die("stage_c_vd: recovered g^(s)[M_DEG] != 1!", 8);

    *g_ptr = Gtilde;
    *R_ptr = A2p;
}

/* Stage F: (GR_STEPS + 1) Tonelli-Shanks square roots of y + scan j = 0..2^GR_STEPS-1 using L */
static int stage_f_recover(fp *nk1, fp *rho1, fp *nk2, fp *rho2, const line_L_t *L, const fp *c, const fp *y_root) {
    fp u = *y_root;
    for (int k = 0; k <= GR_STEPS; k++) {
        CTL(12000);
        if (!fp_sqrt(&u, &u)) return 0;
    }
    /* Primitive 2^(GR_STEPS + 1)-th root of unity mu = 5^((p-1)/2^(GR_STEPS + 1)) */
    uint64_t pm1[4], emu[4];
    limbs_sub1_v(pm1, PALLAS_P);
    limbs_shr_v(emu, pm1, GR_STEPS + 1);
    fp five, mu; fp_from_u64(&five, 5); fp_pow(&mu, &five, emu); CTL(INV_CTL + 200);

    fp cp; fp_add(&cp, c, &L->E0_0);
    fp s = u;
    size_t max_j = (size_t)1 << GR_STEPS;
    LD(59); /* L constants in registers */
    for (size_t j = 0; j < max_j; j++) {
        fp x1, x2, f1, f2;
        fp_add(&x1, &cp, &s); fp_sub(&x2, &cp, &s);
        L_eval(&f1, L, &x1); L_eval(&f2, L, &x2);
        CTL(8);
        if (fp_eq(&f1, &f2)) {
            fp W1, W2;
            fp_add(&W1, c, &s); fp_sub(&W2, c, &s);
            map_back_L(nk1, rho1, L, &W1);
            map_back_L(nk2, rho2, L, &W2);
            CTL(4 * INV_CTL);
            return 1;
        }
        fp_mul(&s, &s, &mu);
    }
    return 0;
}

static int run_solver(void) {
    snap_t st_init, st_setup, st_A, st_B, st_C, st_D, st_E, st_F, st_G, st_H;
    memset(&st_A, 0, sizeof st_A); memset(&st_B, 0, sizeof st_B); memset(&st_C, 0, sizeof st_C);
    memset(&st_D, 0, sizeof st_D); memset(&st_E, 0, sizeof st_E); memset(&st_F, 0, sizeof st_F);
    memset(&st_G, 0, sizeof st_G); memset(&st_H, 0, sizeof st_H);

    snap_t s0 = snap();
    vd_fft_init();
    st_init = snap_sub(snap(), s0);

    s0 = snap();
    line_L_t L;
    line_setup_L(&L, RR);
    stage_b_tables_init(&L);
    st_setup = snap_sub(snap(), s0);

    fp nk1, rho1, nk2, rho2, dig1, dig2, win_c;
    int found = 0, success = 0, trials = 0;
    size_t win_degG = 0;
    uint64_t trial_tot[32]; uint64_t trial_c[32]; size_t trial_deg[32];

    for (uint64_t ci = 1; ci <= 30 && !found; ci++) {
        trials++;
        snap_t tr0 = snap();

        /* Stage A: c_i = i */
        s0 = snap();
        fp c; fp_from_u64(&c, ci); CTL(4);
        snap_t dA = snap_sub(snap(), s0);
        st_A.add += dA.add; st_A.sub += dA.sub; st_A.mul += dA.mul; st_A.sqr += dA.sqr;
        st_A.ld += dA.ld; st_A.st += dA.st; st_A.ctl += dA.ctl; st_A.rnd += dA.rnd; st_A.perm += dA.perm;

        /* Stage B: build monic g (allocated at exact N_PTS size so xfree(g) slot is reused by A1 with ZERO fragmentation!) */
        s0 = snap();
        fp *g = NEW_FP(N_PTS);
        build_g_o1(g, &L, &c);
        snap_t dB = snap_sub(snap(), s0);
        st_B.add += dB.add; st_B.sub += dB.sub; st_B.mul += dB.mul; st_B.sqr += dB.sqr;
        st_B.ld += dB.ld; st_B.st += dB.st; st_B.ctl += dB.ctl; st_B.rnd += dB.rnd; st_B.perm += dB.perm;

        /* Stage C: Graeffe + value-domain Montgomery powering (strictly 4*N_PTS words peak!) */
        fp *R = NULL;
        s0 = snap();
        stage_c_vd(&g, &R);
        snap_t dC = snap_sub(snap(), s0);
        st_C.add += dC.add; st_C.sub += dC.sub; st_C.mul += dC.mul; st_C.sqr += dC.sqr;
        st_C.ld += dC.ld; st_C.st += dC.st; st_C.ctl += dC.ctl; st_C.rnd += dC.rnd; st_C.perm += dC.perm;

        /* Stage D: memory-capped half-gcd of (g^(s), R) */
        s0 = snap();
        size_t lG = gcd_lean_inplace(g, M_DEG + 1, R, M_DEG);
        xfree(R);
        snap_t dD = snap_sub(snap(), s0);
        st_D.add += dD.add; st_D.sub += dD.sub; st_D.mul += dD.mul; st_D.sqr += dD.sqr;
        st_D.ld += dD.ld; st_D.st += dD.st; st_D.ctl += dD.ctl; st_D.rnd += dD.rnd; st_D.perm += dD.perm;

        size_t degG = lG > 0 ? lG - 1 : 0;
        trial_c[trials] = ci; trial_deg[trials] = degG;

        /* Stage E: root isolation if degG >= 1 */
        s0 = snap();
        fp y_root;
        int has_root = 0;
        CTL(4);
        if (degG >= 1) {
            isolate_one_root(&y_root, g, lG);
            has_root = 1;
        }
        xfree(g);
        snap_t dE = snap_sub(snap(), s0);
        st_E.add += dE.add; st_E.sub += dE.sub; st_E.mul += dE.mul; st_E.sqr += dE.sqr;
        st_E.ld += dE.ld; st_E.st += dE.st; st_E.ctl += dE.ctl; st_E.rnd += dE.rnd; st_E.perm += dE.perm;

        if (has_root) {
            /* Stage F: square roots + L scan + map_back */
            s0 = snap();
            int okF = stage_f_recover(&nk1, &rho1, &nk2, &rho2, &L, &c, &y_root);
            snap_t dF = snap_sub(snap(), s0);
            st_F.add += dF.add; st_F.sub += dF.sub; st_F.mul += dF.mul; st_F.sqr += dF.sqr;
            st_F.ld += dF.ld; st_F.st += dF.st; st_F.ctl += dF.ctl; st_F.rnd += dF.rnd; st_F.perm += dF.perm;

            if (okF) {
                /* Stage G: verify with two full reference Orchard hashes */
                s0 = snap();
                uint64_t nk1_l[4], rho1_l[4], nk2_l[4], rho2_l[4], d1_l[4], d2_l[4];
                fp_to_limbs(nk1_l, &nk1); fp_to_limbs(rho1_l, &rho1);
                fp_to_limbs(nk2_l, &nk2); fp_to_limbs(rho2_l, &rho2);
                int ok1 = (poseidon_hash_r(nk1_l, rho1_l, RR, d1_l) == 0);
                int ok2 = (poseidon_hash_r(nk2_l, rho2_l, RR, d2_l) == 0);
                fp_from_limbs(&dig1, d1_l); fp_from_limbs(&dig2, d2_l);
                int diff = !fp_eq(&nk1, &nk2) || !fp_eq(&rho1, &rho2);
                int eqd = ok1 && ok2 && fp_eq(&dig1, &dig2);
                uint64_t gops = snap_arith(snap_sub(snap(), s0));
                X.ld += 2 * gops; X.st += gops; X.ctl += 6 * gops + 20;
                snap_t dG = snap_sub(snap(), s0);
                st_G.add += dG.add; st_G.sub += dG.sub; st_G.mul += dG.mul; st_G.sqr += dG.sqr;
                st_G.ld += dG.ld; st_G.st += dG.st; st_G.ctl += dG.ctl; st_G.rnd += dG.rnd; st_G.perm += dG.perm;
                if (diff && eqd) { found = 1; success = 1; win_c = c; win_degG = degG; }
            }
        }
        trial_tot[trials] = snap_total(snap_sub(snap(), tr0));
    }

    /* Stage H: canonical hex encoding */
    char hx[6][65];
    s0 = snap();
    if (success) {
        fp_to_hex(hx[0], &nk1); fp_to_hex(hx[1], &rho1);
        fp_to_hex(hx[2], &nk2); fp_to_hex(hx[3], &rho2);
        fp_to_hex(hx[4], &dig1); fp_to_hex(hx[5], &win_c);
        CTL(4638);
    }
    st_H = snap_sub(snap(), s0);

    uint64_t tot_stages = snap_total(st_init) + snap_total(st_setup) + snap_total(st_A) + snap_total(st_B)
                        + snap_total(st_C) + snap_total(st_D) + snap_total(st_E) + snap_total(st_F)
                        + snap_total(st_G) + snap_total(st_H);
    uint64_t tot_out = snap_total(st_init) + snap_total(st_setup) + snap_total(st_H);
    uint64_t tot_trials = tot_out;
    for (int t = 1; t <= trials; t++) tot_trials += trial_tot[t];
    snap_t all = snap();
    uint64_t tot_cnt = snap_total(all);

    out_str("RR="); out_u64(RR); out_str(" M_DEG="); out_u64(M_DEG); out_str(" N_PTS="); out_u64(N_PTS);
    out_str(" GR="); out_u64(GR_STEPS); out_str(" V_BITS="); out_u64(V_BITS); out_nl();

    const char *names[10] = {"init", "setup", "A", "B", "C", "D", "E", "F", "G", "H"};
    snap_t arr[10] = {st_init, st_setup, st_A, st_B, st_C, st_D, st_E, st_F, st_G, st_H};
    for (int i = 0; i < 10; i++) {
        out_str("STAGE "); out_str(names[i]); out_str(" arith="); out_u64(snap_arith(arr[i]));
        out_str(" other="); out_u64(snap_total(arr[i]) - snap_arith(arr[i]));
        out_str(" total="); out_u64(snap_total(arr[i])); out_nl();
    }
    for (int t = 1; t <= trials; t++) {
        out_str("TRIAL "); out_u64((uint64_t)t); out_str(" c="); out_u64(trial_c[t]);
        out_str(" degG="); out_u64((uint64_t)trial_deg[t]); out_str(" total="); out_u64(trial_tot[t]); out_nl();
    }
    out_str("OUTSIDE "); out_u64(tot_out); out_nl();
    out_str("RECONCILE stages="); out_u64(tot_stages); out_str(" trials="); out_u64(tot_trials);
    out_str(" counters="); out_u64(tot_cnt); out_str(" ok="); out_u64((tot_stages == tot_trials && tot_trials == tot_cnt) ? 1 : 0); out_nl();
    out_str("SUMMARY total_all="); out_u64(tot_cnt); out_str(" total_arith="); out_u64(snap_arith(all));
    out_str(" mem_peak="); out_u64((uint64_t)mem_peak); out_str(" arena_hwm="); out_u64((uint64_t)arena_hwm);
    out_str(" peak_live="); out_u64((uint64_t)mem_peak_live); out_str(" peak_pay="); out_u64((uint64_t)mem_peak_pay); out_nl();
    out_str("TYPES add="); out_u64(all.add); out_str(" sub="); out_u64(all.sub); out_str(" mul="); out_u64(all.mul);
    out_str(" sqr="); out_u64(all.sqr); out_str(" ld="); out_u64(all.ld); out_str(" st="); out_u64(all.st);
    out_str(" ctl="); out_u64(all.ctl); out_str(" rnd="); out_u64(all.rnd); out_nl();
    if (success) {
        out_str("COLLISION nk1    0x"); out_str(hx[0]); out_nl();
        out_str("COLLISION rho1   0x"); out_str(hx[1]); out_nl();
        out_str("COLLISION nk2    0x"); out_str(hx[2]); out_nl();
        out_str("COLLISION rho2   0x"); out_str(hx[3]); out_nl();
        out_str("COLLISION digest 0x"); out_str(hx[4]); out_nl();
        out_str("COLLISION centre 0x"); out_str(hx[5]); out_nl();
        out_str("WIN_DEGG "); out_u64((uint64_t)win_degG); out_nl();
    }
    return success ? 0 : 1;
}

#ifdef USE_LIBC
int main(void) { return run_solver(); }
#else
void _start(void) {
    int rc = run_solver();
    sys_exit_proc(rc);
}
#endif
```
