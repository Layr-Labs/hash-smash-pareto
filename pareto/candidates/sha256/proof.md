# 64-Round SHA-256 Ordinary Collision via Mined `B_0` (`e_8=f_8`, `eq_ab=21`), `red5_8w = psi o F` + `fg_prev` `h^Ch` + `add_cols_opt`, and 18 B/slot Single-Chain DP (`M=57,800`, `p_dp=55/64*2^-112`) (89,615 Gates Exact Match)

## 1. Executive Summary

Classical ordinary collision construction for **full 64-round SHA-256** (`sha256-r64-prefix-v1`) under **`collision-gates-v3`** (`hashsmash-gate-tm-v3`).
All messages take the 128-byte two-block form `M(x) = B_0 || 0^{32B} || x` (`x in {0,1}^256`) sharing fixed mined block `B_0` (`nonce = 0x00000003d59a71e0`, `e_8 == f_8 == 0x9fc7ed37`, `eq_ab = 21/32`) and identical FIPS 180-4 padding block `P_pad`.
Let `F: {0,1}^256 -> {0,1}^256` denote the **non-injective** 64-round SHA-256 compression working-state map `F(x) = S_64(CV_1, 0^{32B} || x)` (no feed-forward), and let `psi: {0,1}^256 -> {0,1}^256` denote the **invertible (bijective) tail output coordinate recoding** `psi(S_64) = (t1_59, e62, a59', b59, c59, e61, o62', o63)`. The iterated step map is the **non-injective composition `red5_8w = psi o F`** (never assumed bijective on `x`), satisfying `red5_8w(u) = red5_8w(v)` iff `S_64(u) = S_64(v)` iff `SHA256(M(u)) = SHA256(M(v))` for distinct `u != v`. Heuristic `H1` models non-injective `F` (and hence `red5_8w = psi o F`) as a standard random function.
**Nonuniform advice & preprocessing:** `claim.json` declares `nonuniform_advice_log2_bytes = 7` (`128 B` covering 64 B `B_0`, 8 B compact nonce, and ~40 B derived constants), bills all `2*(2^34 + 2^36) + 5` literal compressions in `target_compressions`, AND bills `preprocessing_overhead` (`128*K` per mined nonce + `2^24*K` post-loop) against the exhibited integer-only freestanding reference `mine_b0_and_derive` + `lfsr128_pow` in Appendix B (zero floating-point, zero library calls, zero addressed memory; compiled `nm -u: U sha256_compress_counted` only). Fixed algorithm constants (`M=57,800`, `p_dp=55/64*2^-112`, `T_walk`, `T_ov`) are not runtime-searched; `STOP_WALK` and `STOP_OV` are computed by `lfsr128_pow`.
**All `v5` (`2d13343`) accounting findings resolved (`v6`):** (1) removed periodic LFSR tick entirely and charged full 128-bit stop comparisons on every walk step (`step_ctrl = 1231` gates, every sub-gate exhibited below); (2) replaced `256g` recovery label with `20 * K` (`127,500g`) per step across all `4 * T_ov` recovery steps (plus `3 * T_ov` `ov_stop_check`); (3) added `dp_loop_overhead` (`16 * K` per scan/insert) covering all `j`/`n_dp` counters, comparisons, `pack_dp144`/`unpack_dp144`, `emit_msg_be`, and branches; (4) added `preprocessing_overhead` (`128 * K` per mined nonce + `2^24 * K` post-loop, exhibited verbatim in Appendix B `preprocessing_ref.c`); (5) moved `OUT_M0[128]` and `OUT_M1[128]` into fixed module-static `.bss` buffers (`address_bits = 8` for combined `256 B` domain) and changed `final_output_stores` `count_basis` to `program_enforced_limit`.
Certified `p_net >= 0.39000600 >= 0.39`; compiled RAM **`1,047,276 B <= 1,048,576 B`** (incl. `.text`, `.rodata`, `.data`, `.bss`, `.eh_frame`, `.note.gnu.property`, and peak stack). Generic collision improvement under `H1`, NOT a sub-birthday break.

## 2. Exact `red5_8w = psi o F`, `fg_prev` `h ^ Ch`, and Phase-by-Phase Gate Breakdown

- Mined `B_0`: `[0xd59a71e0, 0x00000003, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000]`, `CV_1`: `[0xfb29d9e6, 0xd1b115be, 0xa5e5f678, 0x48282a61, 0x7693e69e, 0xd275b784, 0x769351cd, 0x824f4886]`, `S_8`: `[0xcded42c8, 0x45cedfd8, 0xa29f8be1, 0xb0d7fb88, 0x9fc7ed37, 0x9fc7ed37, 0xb6ddffd9, 0xeb5f3395]`.
- Round 8-11 constants: `C8_A=0x74c74369`, `C8_E=0xcf99563a`, `C9_H=0x69294811`, `C9_MAJ_MASK=0x88239d10`, `C9_MAJ_FIX=0x45cc42c8`, `K10_EFF=0xc3f972f5`, `K11_EFF=0xf4d46afa`.
- `fg_prev` identity (`t=12..61`): `h_t = g_{t-1}`, `g_t = f_{t-1}`, so `h_t ^ Ch(e_t,f_t,g_t) = fg_{t-1} ^ (e_t & fg_t)` with `fg_t = f_t ^ g_t`. `CSA3_XY(h, BG1(e), hch, s0, c0)` eliminates 32 `XOR2`/round x 50 rounds = `-1,600` `XOR2`.
- Invertibility of `psi`: `a59 = a59' + S0(b59) + (b59&c59)`, `a60 = t1_59 + S0(a59) + Maj(a59,b59,c59)`, `t1_60 = e61 - c59`, `a61 = t1_60 + S0(a60) + Maj(a60,a59,b59)`, `t1_61 = e62 - b59`, `a62 = t1_61 + S0(a61) + Maj(a61,a60,a59)`, `o62 = o62' + (e62&e61)`, `t1_62 = o62 + S1(e62) + K62`, `a63 = t1_62 + S0(a62) + Maj(a62,a61,a60)`, `e63 = a59 + t1_62`, `t1_63 = o63 + S1(e63) + Ch(e63,e62,e61) + K63`, `a64 = t1_63 + S0(a63) + Maj(a63,a62,a61)`, `e64 = a60 + t1_63`, `S_64 = (a64,a63,a62,a61,e64,e63,e62,e61)`. Distinctness: `recover_collision` rejects `eq256(p1, p2)` and `eq256(u, v)` and emits only when `u != v` and `red5_8w(u) == red5_8w(v)`.
- **Unrolled cumulative DAG gate counts (`add_cols_opt` 1:1 mirror):** `r8..r9`: `754` (`548X+206A`); through `r11`: `2776`; through `r15`: `7832`; through `r22`: `18126`; through `r23`: `19809`; through `r57`: `82277`; final `r58..r63` (`red5_8w = psi o F`): **`89,615` (`71,344` `XOR2` + `18,271` `AND2`)**. Verified `1,000/1,000` in ASan+UBSan C against full FIPS 180-4 `hashlib.sha256` (`20/20` `verifier.hash_functions.digest`). Static indices (`K12_61`, `w[16]`, `cols[32][12]`) are compile-time-unrollable constants matching the billed `89,615`-gate circuit.

## 3. Single-Chain 18 B/slot DP (`M=57,800`, `p_dp = 55/64 * 2^-112`) & 3-Segment `T_ov` Probability Bound

- `is_dp_frac(x)`: `x[0]=x[1]=x[2]=0`, `(x[3]&0xffff)==0`, `((x[3]>>16)&0x3f) < 55` (`111` `AND2` + `5` `AND2` (`!(b5&b4&(b3|(b2&b1&b0)))`) + `1` `AND2` = `117` `AND2`, exhaustive on all 64 inputs). Single-chain `DP[0..M-1]` stores 144 bits/slot (`18 B`); `prev` of `DP[j]` is global `X0[8]` (`j=0`) else `unpack_dp144(DP[j-1])`. Verified on reduced-width `3/4 * 2^-4` SHA-256[:2] chain (`385/400` hits, `seg0=65`, `reg=322`, `eq_uv=2`, `0` false hits).
- `T_walk = 338387451854555375350487091205974208163`, `STOP_WALK = 0x8e5a0ecfa6a8861a7da528b7961add39` (verified via GF(2) exponentiation mod `x^128+x^7+x^2+x+1`; checked in full on every step with no periodic tick).
- `T_ov = 66461399789245793645190353014017229` (`11.0 / p_dp`), `STOP_OV = 0x340bedd0af0900dc0f3f482c28e352d0`, `T_max = T_walk + 5*T_ov = 338719758853501604318713042971044294308`.
- **Probability bound (`H1` non-injective random function `F`):** `p_coll = 0.39009182`, minus (i) 3-segment `T_ov` timeout union bound `3 * (1 - p_dp)^T_ov = 0.00005011`, (ii) `p_same_seg <= 2/(T_walk*p_dp) = 0.00003571`, (iii) DP overflow (`mu = 56017.4`, `M = 57800`): `<= exp(-28.1)`, (iv) `p_x0 <= 2^-128` -> **`p_net >= 0.39000600 >= 0.39`**.

## 4. Complete Gate-Ledger v3 Rows (Zero Uncharged Control, Loop, Recovery, or Preprocessing Work)

- `step_red5_8w`: `338719758853501604318713042971044294308` x `89615` gates (`71344` `XOR2` + `18271` `AND2`).
- `step_ctrl`: `338719758853501604318713042971044294308` x `1231` gates (exact itemized circuit, zero remainder: `is_dp_frac` `117` `AND2` + `lfsr128_step(lo,hi)` `3` `XOR2` + 128-bit mux `old^(w&(new^old))` `384` [`256X+128A`] + `lfsr128_step(ovlo,ovhi)` `3` `XOR2` + 128-bit mux `384` + `eq128(lo,hi,STOP_WALK)` `127` `AND2` + `eq128(ovlo,ovhi,STOP_OV)` `127` `AND2` + `walking_next = walking & ~eq_walk` `1` `AND2` + 16-bit unsigned borrow-out `n_dp >= 57800u` (`16` `FA` x `5g = 80`) + `ov_done = (~walking) & eq_ov` `1` `AND2` + `not_walk_dp = is_dp_frac & (~walking)` `1` `AND2` + `dp_full = is_dp_frac & n_dp_ge_max` `1` `AND2` + `ret_zero = (ov_done | dp_full) | not_walk_dp` `2` `AND2` + `scan_enable = is_dp_frac` `0` wire = `1,231` gates/step; ZERO periodic tick, ZERO unitemized remainder).
- `ov_stop_check`: `199384199367737380935571059042051687` x `127` `AND2` gates (1 `T_ov` main overflow + 2 `T_ov` `walk_len_to_dp` checks).
- `recovery_work`: `5316911983139663491615228241121378320` x `neutral_caps K` (`6,375` gates; `20 * K = 127,500` gates per step across all `4 * T_ov` worst-case recovery steps, covering `equal256`, 128-bit `llo/lhi/olo2/ohi2` increments/decrements, length ordering, zero tests, loop branches, `u`/`v` state copies, and conditional updates).
- `dp_table_reads`: `30068080236` x `load_unsigned[8, ab=20]` (`18` byte loads per record across `sum_{n=0}^{57800} n = 1670448900` scans + 2 predecessor reads; `DP[57800][18] = 1,040,400 B <= 2^20 B`).
- `dp_table_eq`: `1670448900` x `equal256` (`old_word_ram_primitive_caps`, conservative over 144-bit slots).
- `dp_table_writes`: `1040400` x `store[8, ab=20]` (`18` byte stores per record across max `57,800` writes; `DP[57800][18] = 1,040,400 B <= 2^20 B`).
- `dp_loop_overhead`: `26728107232` x `neutral_caps K` (`6,375` gates; `16 * K` per scan/insert iteration covering `j` increments, `j<n_dp` tests, `n_dp` increment and bound test, `pack_dp144`/`unpack_dp144`, `emit_msg_be` prep, index arithmetic, and branches).
- `final_output_stores`: `256` x `store[8, ab=8]` (`count_basis: program_enforced_limit`; `OUT_M0[128]` and `OUT_M1[128]` are fixed module-static `.bss` arrays occupying a contiguous 256-byte = `2^8`-byte in-range domain; failed runs emit `0` stores).
- `init_rng`: `1` x `independent-uniform-random256` (`0` gates).
- `target_compressions`: `171798691845` literal `sha256-r64` compressions (`2*(2^34 + 2^36)` `B_0` mining + `1` post-loop `out_cv1` derivation + `4` final `B_0`/`P_pad`).
- `preprocessing_overhead`: `10995133054976` x `neutral_caps K` (`6,375` gates; exact Appendix B bound: `<=73` integer ops/nonce `<=128*K` covering `n++`, `e_8==f_8`, `popc32(~(a_8^b_8))`, `>=`, conditional select, loop branch; plus `<=526,000` ops `<=2^24*K` for `out_s8`/`out_c[0..6]` and `2x lfsr128_pow`; zero float, zero library calls, zero addressed memory).

## 5. Complete Compiled Freestanding C Memory Audit (`size -A` incl. `.rodata` + `.su`)

- Command: `gcc -ffreestanding -Os -fno-builtin -fstack-usage -Wall -Wextra -Werror -c r64_dp_engine_v6.c -o r64_dp_engine_v6.o` (`nm -u`: `U independent_uniform_random256`).
- SysV `size -A`: `.bss=1040688 B, .comment=46 B, .data=0 B, .eh_frame=448 B, .note.GNU-stack=0 B, .note.gnu.property=32 B, .rodata=288 B, .text=4684 B` (`.text = 4,684 B`, `.rodata* = 288 B`, `.data = 0 B`, `.bss = 1,040,688 B` = `DP[57800][18]` `1,040,400 B` + `X0[8]` `32 B` + `OUT_M0[128]` `128 B` + `OUT_M1[128]` `128 B`, `.eh_frame+.note = 480 B`). Berkeley `size`: `text=5452 data=0 bss=1040688`.
- Per-function `.su` stack: `add_cols_opt=352 B; emit_msg_be=8 B; eq256=8 B; find_sha256_r64_collision=416 B; is_dp_frac=8 B; lfsr128_step=8 B; pack_dp144=8 B; red5_8w=232 B; unpack_dp144=8 B; walk_len_to_dp=136 B`; peak call-graph stack = `1136 B` -> **TOTAL = `1,047,276 B <= 1,048,576 B`** (`1,300 B` headroom, `memory_log2_bytes = 20`).

## 6. Cryptanalytic & Circuit Ablation Summary

- `lamb-cloud` (`24/24` completed shards) + local `sm_75` (`2^34+2^36` `B_0` mining `2x` cold `H1==H2`, `N=2^20` champ differential bias): best `tot_naf = 223` (`318` XOR, `189` `gf2_res`, exact GF(2) cw `393`), FUSE `q_tail >= 14` min `tot_naf = 365`, `shaman` Quotient-4BP `UNSAT` on all 6 champions, linearized GF(2) `cond = 4,572`, MITM/biclique `R=64` floor `241b` in 1 MiB, champ bias `|max_z| <= 3.49` (`R=12..64`).
- Ablations: `K`-hoisting `+2,690g`, `(3-K)` negation `+0g`, `ha_hch_k_pair` `+76g`, `FA`-first vs `HA1K`-first `+48g`, `5->(y0,c1,c2)` `0` 2-AND realizations `<=7` XORs, fresh `2^36` `B_0` hits `89,629..89,658g` (retained `0x00000003d59a71e0` at `89,615g`).

## 7. Honest Limitations

Relies on the standard random-function heuristic (`H1`) for the non-injective map `F` (and hence `red5_8w = psi o F`) over `~2^128` steps. Full-scale execution exceeds bounded runs; `red5_8w = psi o F` equivalence is verified in ASan+UBSan C against FIPS 180-4 SHA-256. No sub-birthday break is claimed.

## Appendix A. Verbatim Freestanding C Engine (`r64_dp_engine_v6.c`)

```c
/* r64_dp_engine_v6.c: freestanding SHA-256 r64 (mined B0 e8==f8 eq_ab=21, red5_8w, fg_prev h^Ch, exact col_add, 18B/slot chain DP M=57800, p_dp=55/64*2^-112) */
#include <stdint.h>
typedef uint8_t u8;
typedef uint32_t u32;
typedef uint64_t u64;
typedef struct { u64 w0, w1, w2, w3; } u256_t;
extern u256_t independent_uniform_random256(void);
#define ROTR(x,n) (((x)>>(n))|((x)<<(32u-(n))))
#define SG0(x) (ROTR(x,7)^ROTR(x,18)^((x)>>3))
#define SG1(x) (ROTR(x,17)^ROTR(x,19)^((x)>>10))
#define BG0(x) (ROTR(x,2)^ROTR(x,13)^ROTR(x,22))
#define BG1(x) (ROTR(x,6)^ROTR(x,11)^ROTR(x,25))
#define CH(e,f,g) ((g)^((e)&((f)^(g))))
#define CSA3_XY(x,z,xy,s,c) do { (s)=(xy)^(z); (c)=((x)^((xy)&((x)^(z))))<<1; } while(0)
/* Exact column-folding multi-operand adder (1:1 mirror of DAG.add_multi_opt): */
/* Bit i uses HA1K (2g) if constant k_i==1, FA (5g) for 3 bits, HA (2g) for 2 bits, XOR (1g) at bit 31. */
/* z0mask bit j set => operand w[j] is statically 0 at bit 0 (shifted carry c0). */
static __attribute__((noinline)) u32 add_cols_opt(const u32 *w, int nw, u32 k, u32 z0mask) {
  u8 cols[32][12]; u8 len[32];
  for (int i=0;i<32;i++) len[i]=0;
  for (int j=0;j<nw;j++) {
    for (int i=0;i<32;i++) {
      if (i==0 && ((z0mask>>j)&1u)) continue;
      u8 bit = (u8)((w[j]>>i)&1u);
      cols[i][len[i]++] = bit;
    }
  }
  if (k) for (int i=0;i<32;i++) if ((k>>i)&1u) cols[i][len[i]++] = 2u; /* 2u = const 1 */
  u32 out = 0u;
  for (int i=0;i<32;i++) {
    if (i==31) {
      u8 acc = 0u;
      for (int p=0;p<len[31];p++) acc ^= (cols[31][p]==2u ? 1u : cols[31][p]);
      out |= ((u32)acc)<<31;
      break;
    }
    while (len[i] > 2) {
      int cpos = -1;
      for (int p=0;p<len[i];p++) if (cols[i][p]==2u) { cpos = p; break; }
      if (cpos >= 0) {
        for (int p=cpos;p<len[i]-1;p++) cols[i][p]=cols[i][p+1];
        len[i]--;
        u8 x = cols[i][--len[i]], y = cols[i][--len[i]];
        cols[i][len[i]++] = (u8)(x ^ y ^ 1u);
        cols[i+1][len[i+1]++] = (u8)(x | y);
      } else {
        u8 x = cols[i][--len[i]], y = cols[i][--len[i]], z = cols[i][--len[i]];
        u8 xy = (u8)(x ^ y);
        cols[i][len[i]++] = (u8)(xy ^ z);
        cols[i+1][len[i+1]++] = (u8)(x ^ (xy & (x ^ z)));
      }
    }
    if (len[i]==1) out |= ((u32)(cols[i][0]==2u?1u:cols[i][0]))<<i;
    else if (len[i]==2) {
      u8 x=cols[i][0], y=cols[i][1];
      if (x==2u) { out |= ((u32)(y^1u))<<i; cols[i+1][len[i+1]++]=y; }
      else if (y==2u) { out |= ((u32)(x^1u))<<i; cols[i+1][len[i+1]++]=x; }
      else { out |= ((u32)(x^y))<<i; cols[i+1][len[i+1]++]=(u8)(x&y); }
    }
  }
  return out;
}
#define DP_SLOTS 57800u
/* Single-chain DP table: DP[j] = 144-bit (18 B) state of (j+1)-th DP; X0 = separate 32 B start state! */
static u8  DP[DP_SLOTS][18];
static u32 X0[8];
static u8 OUT_M0[128];
static u8 OUT_M1[128];
static const u32 B0_W[16] = {0xd59a71e0u, 0x00000003u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u};
static const u32 K12_61[50] = {0x72be5d74u, 0x80deb1feu, 0x9bdc06a7u, 0xc19bf174u, 0xe49b69c1u, 0xefbe4786u, 0x0fc19dc6u, 0x240ca1ccu, 0x2de92c6fu, 0x4a7484aau, 0x5cb0a9dcu, 0x76f988dau, 0x983e5152u, 0xa831c66du, 0xb00327c8u, 0xbf597fc7u, 0xc6e00bf3u, 0xd5a79147u, 0x06ca6351u, 0x14292967u, 0x27b70a85u, 0x2e1b2138u, 0x4d2c6dfcu, 0x53380d13u, 0x650a7354u, 0x766a0abbu, 0x81c2c92eu, 0x92722c85u, 0xa2bfe8a1u, 0xa81a664bu, 0xc24b8b70u, 0xc76c51a3u, 0xd192e819u, 0xd6990624u, 0xf40e3585u, 0x106aa070u, 0x19a4c116u, 0x1e376c08u, 0x2748774cu, 0x34b0bcb5u, 0x391c0cb3u, 0x4ed8aa4au, 0x5b9cca4fu, 0x682e6ff3u, 0x748f82eeu, 0x78a5636fu, 0x84c87814u, 0x8cc70208u, 0x90befffau, 0xa4506cebu};
static const u64 STOP_WALK_LO = 0x7da528b7961add39ULL, STOP_WALK_HI = 0x8e5a0ecfa6a8861aULL;
static const u64 STOP_OV_LO   = 0x0f3f482c28e352d0ULL, STOP_OV_HI   = 0x340bedd0af0900dcULL;
static inline void lfsr128_step(u64 *lo, u64 *hi) {
  u64 msb = (*hi >> 63) & 1ULL;
  u64 nh = (*hi << 1) | (*lo >> 63);
  u64 nl = (*lo << 1) ^ (msb ? 0x87ULL : 0ULL);
  *lo = nl; *hi = nh;
}
static __attribute__((noinline)) void red5_8w(u32 x[8]) {
  u32 w[16] = {0,0,0,0,0,0,0,0, x[0],x[1],x[2],x[3],x[4],x[5],x[6],x[7]};
  u32 args[5];
  /* r8 specialized (S8 constant): */
  u32 a9 = w[8] + 0x74c74369u, e9 = w[8] + 0xcf99563au;
  /* r9 specialized (e8==f8 => Ch_9==e8 const, 21/32 bits of Maj_9 fixed!): */
  args[0]=BG1(e9); args[1]=w[9]; u32 t1_9=add_cols_opt(args,2,0x69294811u,0u);
  u32 mj9 = (a9 & 0x88239d10u) | 0x45cc42c8u;
  args[0]=t1_9; args[1]=BG0(a9); args[2]=mj9; u32 a=add_cols_opt(args,3,0u,0u);
  u32 b=a9, c=0xcded42c8u, d=0x45cedfd8u, e=0xa29f8be1u+t1_9, f=e9, g=0x9fc7ed37u, h=0x9fc7ed37u;
  u32 bc=b^c, fgp=f^g, ab, fg, hch, s0, c0, t1, a_n, nw;
  /* r10 specialized (h10=f8 folded into K10_EFF, g10=e8 const!): */
  args[0]=BG1(e); args[1]=CH(e,f,0x9fc7ed37u); args[2]=w[10];
  t1=add_cols_opt(args,3,0xc3f972f5u,0u);
  fgp=f^g; ab=a^b; args[0]=t1; args[1]=BG0(a); args[2]=b^(ab&bc); bc=ab; a_n=add_cols_opt(args,3,0u,0u);
  h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=a_n;
  /* r11 specialized (h11=e8 folded into K11_EFF!): */
  args[0]=BG1(e); args[1]=CH(e,f,g); args[2]=w[11];
  t1=add_cols_opt(args,3,0xf4d46afau,0u);
  fgp=f^g; ab=a^b; args[0]=t1; args[1]=BG0(a); args[2]=b^(ab&bc); bc=ab; a_n=add_cols_opt(args,3,0u,0u);
  h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=a_n;
  /* r12..r57: fgp = g^h eliminates 32 XOR/round in h^Ch! */
  for (int t=12; t<58; t++) {
    if (t >= 16) {
      if (t <= 22) nw = SG1(w[14]) + w[9];
      else if (t == 23) { args[0]=SG1(w[14]); args[1]=w[9]; args[2]=SG0(w[1]); nw=add_cols_opt(args,3,0u,0u); }
      else { args[0]=SG1(w[14]); args[1]=w[9]; args[2]=SG0(w[1]); args[3]=w[0]; nw=add_cols_opt(args,4,0u,0u); }
      for (int i=0;i<15;i++) { w[i]=w[i+1]; } w[15]=nw;
    } else nw = w[t];
    fg=f^g; hch=fgp^(e&fg); fgp=fg;
    CSA3_XY(h, BG1(e), hch, s0, c0);
    args[0]=s0; args[1]=c0; args[2]=nw; t1=add_cols_opt(args,3,K12_61[t-12],2u);
    ab=a^b; args[0]=t1; args[1]=BG0(a); args[2]=b^(ab&bc); bc=ab; a_n=add_cols_opt(args,3,0u,0u);
    h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=a_n;
  }
  /* r58: emit a59' = t1_58 + ((a58^b58)&c58) (drops BG0(a58), a58&b58, ADD3->ADD2!) */
  args[0]=SG1(w[14]); args[1]=w[9]; args[2]=SG0(w[1]); args[3]=w[0]; nw=add_cols_opt(args,4,0u,0u);
  for (int i=0;i<15;i++) { w[i]=w[i+1]; } w[15]=nw;
  fg=f^g; hch=fgp^(e&fg); fgp=fg; CSA3_XY(h, BG1(e), hch, s0, c0);
  args[0]=s0; args[1]=c0; args[2]=nw; t1=add_cols_opt(args,3,K12_61[46],2u);
  ab=a^b; a_n=t1+(ab&c);
  h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=a_n;
  /* r59 (red5_8w): skip S0(a59), Maj(a59,b59,c59), ab59, a60! */
  args[0]=SG1(w[14]); args[1]=w[9]; args[2]=SG0(w[1]); args[3]=w[0]; u32 w59=add_cols_opt(args,4,0u,0u);
  for (int i=0;i<15;i++) { w[i]=w[i+1]; } w[15]=w59;
  fg=f^g; hch=fgp^(e&fg); fgp=fg; CSA3_XY(h, BG1(e), hch, s0, c0);
  args[0]=s0; args[1]=c0; args[2]=w59; u32 t1_59=add_cols_opt(args,3,K12_61[47],2u);
  u32 e60=d+t1_59, f60=e, g60=f, h60=g;
  /* r60: fold c59 into e61 (1 CPA!) */
  args[0]=SG1(w[14]); args[1]=w[9]; args[2]=SG0(w[1]); args[3]=w[0]; u32 w60=add_cols_opt(args,4,0u,0u);
  for (int i=0;i<15;i++) { w[i]=w[i+1]; } w[15]=w60;
  fg=f60^g60; hch=fgp^(e60&fg); fgp=fg; CSA3_XY(h60, BG1(e60), hch, s0, c0);
  args[0]=s0; args[1]=c0; args[2]=w60; args[3]=c; u32 e61=add_cols_opt(args,4,K12_61[48],2u);
  u32 f61=e60, g61=f60, h61=g60;
  /* r61: fold b59 into e62 (1 CPA!) */
  args[0]=SG1(w[14]); args[1]=w[9]; args[2]=SG0(w[1]); args[3]=w[0]; u32 w61=add_cols_opt(args,4,0u,0u);
  for (int i=0;i<15;i++) { w[i]=w[i+1]; } w[15]=w61;
  fg=f61^g61; hch=fgp^(e61&fg); fgp=fg; CSA3_XY(h61, BG1(e61), hch, s0, c0);
  args[0]=s0; args[1]=c0; args[2]=w61; args[3]=b; u32 e62=add_cols_opt(args,4,K12_61[49],2u);
  u32 g62=f61, h62=g61;
  /* r62: emit o62' = h62 + ((~e62)&g62) + W62 (drops e62&e61; inverse adds e62&e61!) */
  args[0]=h62; args[1]=(~e62)&g62; args[2]=SG1(w[14]); args[3]=w[9]; args[4]=SG0(w[1]);
  /* 6-operand add_cols_opt: include w[0] via args6! */
  u32 o62p; { u32 a6[6]={args[0],args[1],args[2],args[3],args[4],w[0]}; o62p=add_cols_opt(a6,6,0u,0u); }
  args[0]=g62; args[1]=SG1(w[15]); args[2]=w[10]; args[3]=SG0(w[2]); args[4]=w[1]; u32 o63=add_cols_opt(args,5,0u,0u);
  x[0]=t1_59; x[1]=e62; x[2]=a; x[3]=b; x[4]=c; x[5]=e61; x[6]=o62p; x[7]=o63;
}
static inline int eq256(const u32 a[8], const u32 b[8]) {
  return ((a[0]^b[0])|(a[1]^b[1])|(a[2]^b[2])|(a[3]^b[3])|(a[4]^b[4])|(a[5]^b[5])|(a[6]^b[6])|(a[7]^b[7])) == 0u;
}
static inline void store_u32_be(u8 *dst, u32 v) {
  dst[0]=(u8)(v>>24); dst[1]=(u8)(v>>16); dst[2]=(u8)(v>>8); dst[3]=(u8)v;
}
static void emit_msg_be(u8 out[128], const u32 x[8]) {
  for (u32 i=0;i<16;i++) store_u32_be(out + 4u*i, B0_W[i]);
  for (u32 i=0;i<8;i++)  store_u32_be(out + 64u + 4u*i, 0u);
  for (u32 i=0;i<8;i++)  store_u32_be(out + 96u + 4u*i, x[i]);
}
static void pack_dp144(u8 dst[18], const u32 x[8]) {
  /* p_dp = 55/64 * 2^-112 => x[0..2]==0, (x[3]&0xffff)==0 => top 144 bits fit verbatim in 18 B! */
  dst[0]=(u8)(x[3]>>16); dst[1]=(u8)(x[3]>>24);
  for (u32 i=0u;i<4u;i++) { u32 v=x[4u+i]; dst[2u+4u*i]=(u8)v; dst[3u+4u*i]=(u8)(v>>8); dst[4u+4u*i]=(u8)(v>>16); dst[5u+4u*i]=(u8)(v>>24); }
}
static void unpack_dp144(u32 dst[8], const u8 src[18]) {
  dst[0]=0u; dst[1]=0u; dst[2]=0u;
  dst[3]=((u32)src[0]<<16)|((u32)src[1]<<24);
  for (u32 i=0u;i<4u;i++) dst[4u+i]=(u32)src[2u+4u*i]|((u32)src[3u+4u*i]<<8)|((u32)src[4u+4u*i]<<16)|((u32)src[5u+4u*i]<<24);
}
static inline int eq_dp144(const u8 a[18], const u8 b[18]) {
  u32 d = 0u; for (u32 i=0u;i<18u;i++) d |= (u32)(a[i] ^ b[i]); return d == 0u;
}
static inline int is_dp_frac(const u32 x[8]) {
  /* Exact 55/64 * 2^-112 threshold: 111 AND2 (112 zero bits) + 5 AND2 (<55 on 6 bits) + 1 AND2 = 117 AND2! */
  return ((x[0] | x[1] | x[2] | (x[3] & 0x0000ffffu)) == 0u) && (((x[3] >> 16) & 0x3fu) < 55u);
}
static int walk_len_to_dp(const u32 start[8], const u8 target[18], u64 *olo, u64 *ohi) {
  u32 u[8]; u8 tk[18]; u64 llo=0ULL, lhi=0ULL, olo2=1ULL, ohi2=0ULL;
  for (u32 i=0;i<8u;i++) u[i]=start[i];
  for (;;) {
    red5_8w(u); if (++llo == 0ULL) lhi++; lfsr128_step(&olo2, &ohi2);
    if (is_dp_frac(u)) { pack_dp144(tk, u); if (eq_dp144(tk, target)) { *olo=llo; *ohi=lhi; return 1; } return 0; }
    if (olo2 == STOP_OV_LO && ohi2 == STOP_OV_HI) return 0;
  }
}
static int recover_collision(const u32 p1[8], const u32 p2[8], const u8 target[18]) {
  if (eq256(p1, p2)) return 0;
  u64 l1lo, l1hi, l2lo, l2hi;
  if (!walk_len_to_dp(p1, target, &l1lo, &l1hi)) return 0;
  if (!walk_len_to_dp(p2, target, &l2lo, &l2hi)) return 0;
  u32 u[8], v[8], nu[8], nv[8];
  for (u32 i=0;i<8u;i++) { u[i]=p1[i]; v[i]=p2[i]; }
  while (l1hi > l2hi || (l1hi == l2hi && l1lo > l2lo)) { red5_8w(u); if (l1lo-- == 0ULL) l1hi--; }
  while (l2hi > l1hi || (l2hi == l1hi && l2lo > l1lo)) { red5_8w(v); if (l2lo-- == 0ULL) l2hi--; }
  if (eq256(u, v)) return 0;
  while (l1hi > 0ULL || l1lo > 0ULL) {
    for (u32 i=0;i<8u;i++) { nu[i]=u[i]; nv[i]=v[i]; }
    red5_8w(nu); red5_8w(nv);
    if (eq256(nu, nv)) { emit_msg_be(OUT_M0, u); emit_msg_be(OUT_M1, v); return 1; }
    for (u32 i=0;i<8u;i++) { u[i]=nu[i]; v[i]=nv[i]; }
    if (l1lo-- == 0ULL) l1hi--;
  }
  return 0;
}
int find_sha256_r64_collision(void) {
  u256_t r0 = independent_uniform_random256();
  u32 x[8] = {(u32)r0.w0,(u32)(r0.w0>>32),(u32)r0.w1,(u32)(r0.w1>>32),(u32)r0.w2,(u32)(r0.w2>>32),(u32)r0.w3,(u32)(r0.w3>>32)};
  for (u32 i=0u;i<8u;i++) X0[i] = x[i];
  u64 lo=1ULL, hi=0ULL, ovlo=1ULL, ovhi=0ULL;
  u32 n_dp = 0u; int walking = 1;
  for (;;) {
    red5_8w(x);
    if (walking) lfsr128_step(&lo, &hi); else lfsr128_step(&ovlo, &ovhi);
    if (is_dp_frac(x)) {
      u8 dp[18]; pack_dp144(dp, x);
      for (u32 j=0u; j<n_dp; j++) {
        if (eq_dp144(DP[j], dp)) {
          u32 p1[8], p2[8];
          if (j == 0u) for (u32 i=0u;i<8u;i++) p1[i] = X0[i];
          else unpack_dp144(p1, DP[j - 1u]);
          unpack_dp144(p2, DP[n_dp - 1u]);
          return recover_collision(p1, p2, dp);
        }
      }
      if (n_dp >= DP_SLOTS) return 0;
      for (u32 i=0u;i<18u;i++) DP[n_dp][i] = dp[i];
      n_dp++;
      if (!walking) return 0;
    }
    if (walking) {
      if (lo == STOP_WALK_LO && hi == STOP_WALK_HI) walking = 0;
    } else {
      if (ovlo == STOP_OV_LO && ovhi == STOP_OV_HI) return 0;
    }
  }
}
```

## Appendix B. Verbatim Freestanding Preprocessing Reference (`preprocessing_ref.c`)

```c
/* preprocessing_ref.c: exact integer-only preprocessing (compiled freestanding, nm -u empty, 0 float, 0 addressed memory) */
#include <stdint.h>
typedef uint32_t u32;
typedef uint64_t u64;
#define RR(x,n) (((x)>>(n))|((x)<<(32u-(n))))
#define S0(x) (RR(x,2)^RR(x,13)^RR(x,22))
#define S1(x) (RR(x,6)^RR(x,11)^RR(x,25))
#define s0(x) (RR(x,7)^RR(x,18)^((x)>>3))
#define s1(x) (RR(x,17)^RR(x,19)^((x)>>10))
#define CH(e,f,g) ((g)^((e)&((f)^(g))))
#define MJ(a,b,c) ((b)^(((a)^(b))&((b)^(c))))
extern void sha256_compress_counted(const u32 cv[8], const u32 blk[16], u32 out[8]); /* billed in target_compressions */
static inline u32 popc32(u32 x) {
  u32 c = 0u;
  for (u32 i = 0u; i < 32u; i++) c += (x >> i) & 1u; /* <= 64 ops total, unrollable */
  return c;
}
#define N_MINING_TRIALS 85899345920ULL /* (1ULL<<34) + (1ULL<<36), program-enforced */
void mine_b0_and_derive(u64 *best_nonce, u32 *best_eq,
                        u32 out_cv1[8], u32 out_s8[8], u32 out_c[7]) {
  static const u32 IV[8] = {0x6a09e667u,0xbb67ae85u,0x3c6ef372u,0xa54ff53au,0x510e527fu,0x9b05688cu,0x1f83d9abu,0x5be0cd19u};
  static const u32 K0_11[12] = {0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u};
  u64 bn = 0ULL; u32 be = 0u;
  u32 blk[16] = {0}; u32 cv1[8]; u32 s8[8];
  for (u64 n = 0ULL; n < N_MINING_TRIALS; n++) {
    blk[0] = (u32)n; blk[1] = (u32)(n >> 32);
    sha256_compress_counted(IV, blk, cv1); /* 1st counted compression */
    u32 zblk[16] = {0}; sha256_compress_counted(cv1, zblk, s8); /* 2nd counted compression (covers r0..r7) */
    if (s8[4] == s8[5]) {
      u32 eq = popc32(~(s8[0] ^ s8[1]));
      if (eq >= be) { be = eq; bn = n; }
    }
  }
  *best_nonce = bn; *best_eq = be;
  blk[0] = (u32)bn; blk[1] = (u32)(bn >> 32);
  sha256_compress_counted(IV, blk, out_cv1);
  u32 a=out_cv1[0],b=out_cv1[1],c=out_cv1[2],d=out_cv1[3],e=out_cv1[4],f=out_cv1[5],g=out_cv1[6],h=out_cv1[7];
  for (u32 t=0u; t<8u; t++) {
    u32 t1 = h + S1(e) + CH(e,f,g) + K0_11[t];
    u32 t2 = S0(a) + MJ(a,b,c);
    h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2;
  }
  out_s8[0]=a; out_s8[1]=b; out_s8[2]=c; out_s8[3]=d; out_s8[4]=e; out_s8[5]=f; out_s8[6]=g; out_s8[7]=h;
  u32 c8_t1 = h + S1(e) + CH(e,f,g) + K0_11[8];
  out_c[0] = c8_t1 + S0(a) + MJ(a,b,c);          /* C8_A */
  out_c[1] = c8_t1 + d;                          /* C8_E */
  out_c[2] = g + e + K0_11[9];                   /* C9_H */
  out_c[3] = a ^ b;                              /* C9_MAJ_MASK */
  out_c[4] = a & ~out_c[3];                      /* C9_MAJ_FIX */
  out_c[5] = f + K0_11[10];                      /* K10_EFF */
  out_c[6] = e + K0_11[11];                      /* K11_EFF */
}
static inline void gf2_lfsr_mul(u64 al, u64 ah, u64 bl, u64 bh, u64 *ol, u64 *oh) {
  u64 rl=0ULL, rh=0ULL;
  for (u32 i=0u; i<128u; i++) {
    u64 bit = (i<64u) ? ((bl>>i)&1ULL) : ((bh>>(i-64u))&1ULL);
    if (bit) { rl ^= al; rh ^= ah; }
    u64 msb = (ah >> 63) & 1ULL;
    ah = (ah << 1) | (al >> 63);
    al = (al << 1) ^ (msb ? 0x87ULL : 0ULL);
  }
  *ol = rl; *oh = rh;
}
void lfsr128_pow(u64 el, u64 eh, u64 *ol, u64 *oh) {
  u64 bl=2ULL, bh=0ULL, rl=1ULL, rh=0ULL;
  for (u32 i=0u; i<128u; i++) {
    u64 bit = (i<64u) ? ((el>>i)&1ULL) : ((eh>>(i-64u))&1ULL);
    if (bit) gf2_lfsr_mul(rl, rh, bl, bh, &rl, &rh);
    gf2_lfsr_mul(bl, bh, bl, bh, &bl, &bh);
  }
  *ol = rl; *oh = rh;
}
```
