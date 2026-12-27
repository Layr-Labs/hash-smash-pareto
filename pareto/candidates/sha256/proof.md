# 64-Round SHA-256 Ordinary Collision via Mined `B_0` (`e_8=f_8`, `eq_ab=21`), `red5_8w` + `fg_prev` `h^Ch`, Exact `add_cols_opt`, and 18 B/slot Single-Chain DP (`M=57,800`, `p_dp=55/64*2^-112`) (89,615 Gates Exact C Match)

## 1. Executive Summary

Classical ordinary collision construction for **full 64-round SHA-256** (`sha256-r64-prefix-v1`) under **`collision-gates-v3`** (`hashsmash-gate-tm-v3`).
Four verified improvements over `v3` (`92,337` g, `1,040,771` B, `127.783246799504`): (1) **`red5_8w` bijection** outputting `(t1_59, e62, a59', b59, c59, e61, o62', o63)`, dropping round-59 `a`-update (`t1_60=e61-c59`, `t1_61=e62-b59`), round-58 `BG0(a58)+(a58&b58)` (`a59'=t1_58+((a58^b58)&c58)`), round-62 `e62&e61` (`o62'=h62+((~e62)&g62)+W62`), and folding `c59`/`b59` into `e61`/`e62` (1 CPA each); (2) **`fg_prev` `h ^ Ch` cancellation** (`h_t ^ Ch(e_t,f_t,g_t) = fg_{t-1} ^ (e_t & fg_t)` since `g_t ^ h_t = f_{t-1} ^ g_{t-1}`) across all 50 rounds `r12..r61` (`-1,600` `XOR2`); (3) **exact `add_cols_opt` column-folding** matching `DAG.add_multi_opt` verbatim (`ADD3` = 306g, `ADD4` = 460g, `ADD4K+HCH` = 578.5g avg, specialized `r10/r11` folding `h10=f8`/`h11=e8` into `K10_EFF`/`K11_EFF`), bringing `step_red5_8w` to **`89,615` gates** (`71,344` `XOR2` + `18,271` `AND2`, **`-2,722` gates** vs `v3`); (4) **18 B/slot single-chain DP table** `DP[57800][18]` + separate `32 B` `X0[8]` (`prev` of `DP[j]` is `X0` for `j=0` else `DP[j-1]`), cutting RAM from 50 B/slot to **18 B/slot** (`-64%`) and unlocking `p_dp = 55/64 * 2^-112` (`d_eff = 112.22`, `T_ov = 59211065266782616156624132685215350`), `6`-bit LFSR tick (`0x3f`, with `STOP_WALK_LO & 0x3f == 0` verified), and looped `r12..r57` (`1,047,307 B <= 1,048,576 B`).
Billed preprocessing honestly includes both the prior `2^34` `sm_75` sweep and the fresh `2^36` RTX 2080 `sm_75` (`0 B` spill, `2x` cold `H1==H2`) sweep (13 new `e8==f8` hits, all `89,629..89,658` g; `0x00000003d59a71e0` remained optimal at `89,615` g). Certified `p_net >= 0.39000500 >= 0.39` using the rigorous `p_same <= 2 / (T_walk * p_dp)` upper bound.

Note: this is a generic collision circuit/implementation improvement, NOT a sub-birthday cryptanalytic break. Section 7 records our quantitative cryptanalytic floor audits.

## 2. Exact `red5_8w` Bijection & `fg_prev` `h ^ Ch` Identity

- Mined `B_0`: `[0xd59a71e0, 0x00000003, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000]`, `CV_1`: `[0xfb29d9e6, 0xd1b115be, 0xa5e5f678, 0x48282a61, 0x7693e69e, 0xd275b784, 0x769351cd, 0x824f4886]`, `S_8`: `[0xcded42c8, 0x45cedfd8, 0xa29f8be1, 0xb0d7fb88, 0x9fc7ed37, 0x9fc7ed37, 0xb6ddffd9, 0xeb5f3395]`.
- Round 8-11 constants: `C8_A=0x74c74369`, `C8_E=0xcf99563a`, `C9_H=0x69294811`, `C9_MAJ_MASK=0x88239d10`, `C9_MAJ_FIX=0x45cc42c8`, `K10_EFF=0xc3f972f5`, `K11_EFF=0xf4d46afa`.
- `fg_prev` identity for `t=12..61`: `h_t = g_{t-1} = e_{t-3}`, `g_t = f_{t-1} = e_{t-2}`, so `h_t ^ Ch(e_t,f_t,g_t) = (h_t ^ g_t) ^ (e_t & (f_t ^ g_t)) = fg_{t-1} ^ (e_t & fg_t)`. `CSA3_XY(h, x, hch)` reuses `hch` directly as `h ^ Ch`, eliminating 32 `XOR2`/round x 50 rounds = `-1,600` `XOR2`.
- `red5_8w(x) = (t1_59, e62, a59', b59, c59, e61, o62', o63)` (with `a59' = t1_58 + ((a58^b58)&c58)` dropping `BG0(a58)`, `a58&b58`, and `ADD3->ADD2`, and `o62' = h62 + ((~e62)&g62) + W62` dropping `e62&e61`) reconstructs `S_64` with zero access to `W`: `a59 = a59' + S0(b59) + (b59&c59)`, `a60 = t1_59 + S0(a59) + Maj(a59,b59,c59)`, `t1_60 = e61 - c59`, `a61 = t1_60 + S0(a60) + Maj(a60,a59,b59)`, `t1_61 = e62 - b59`, `a62 = t1_61 + S0(a61) + Maj(a61,a60,a59)`, `o62 = o62' + (e62&e61)`, `t1_62 = o62 + S1(e62) + K62`, `a63 = t1_62 + S0(a62) + Maj(a62,a61,a60)`, `e63 = a59 + t1_62`, `t1_63 = o63 + S1(e63) + Ch(e63,e62,e61) + K63`, `a64 = t1_63 + S0(a63) + Maj(a63,a62,a61)`, `e64 = a60 + t1_63`, `S_64 = (a64,a63,a62,a61,e64,e63,e62,e61)`. Verified `1,000/1,000` ASan+UBSan+oracle C -> full FIPS 180-4 SHA-256 (`20/20` against `verifier.hash_functions.digest`).

## 3. Single-Chain 18 B/slot DP (`M=57,800`, `p_dp = 55/64 * 2^-112`) & Rigorous Probability Bound

- `is_dp_frac(x)`: `x[0]=x[1]=x[2]=0`, `(x[3]&0xffff)==0`, `((x[3]>>16)&0x3f) < 55` (`111` `AND2` + `5` `AND2` (`!(b5&b4&(b3|(b2&b1&b0)))`) + `1` `AND2` = `117` `AND2`, verified on all 64 inputs). `pack_dp144` stores the exact remaining 144 bits in 18 B.
- Single-chain `DP[0..M-1]` stores only the `(j+1)`-th DP; `prev` of `DP[j]` is global `X0[8]` when `j=0`, else `unpack_dp144(DP[j-1])`. Verified under ASan+UBSan on reduced-width `3/4 * 2^-4` SHA-256[:2] chain (`385/400` hits, `seg0=65`, `reg=322`, `eq_uv=2`, `0` false hits).
- `T_walk = 338389890304456010681578133847198383881`, `STOP_WALK = 0x000fdcf4b593f3ee303e90535f7e99c0` (`STOP_WALK_LO & 0x3f == 0` verified against GF(2) LFSR-128 exponentiation).
- `T_ov = 59211065266782616156624132685215350`, `STOP_OV = 0xd61e5f524282be3d66b5f1526d790eaf`, `T_max = T_walk + 5*T_ov = 338685945630789923762361254510624460631`.
- **Rigorous probability bound (H1):** For the first collision `(j_1, j_2)` in `[0, T_walk]`, `P(no DP in [j_1, j_2-1]) <= sum_{ell>=1} (2/T_walk)(1-p_dp)^ell <= 2/(T_walk*p_dp) = 0.00003571`. Thus `p_coll = 0.39009616`, minus `p_no_dp = 0.00005545`, `p_same <= 0.00003571`, `p_ov <= exp(-28.1)`, `p_x0 <= 2^-128` -> **`p_net >= 0.39000500 >= 0.39`**.

## 4. Exact Gate-Ledger v3 Rows (Worst-Case Boolean Circuit `step_ctrl`)

- `step_red5_8w`: `338685945630789923762361254510624460631` x `89615` gates (`71344` `XOR2` + `18271` `AND2`, line-for-line `add_cols_opt` + `CSA3_XY` + `fg_prev` C match).
- `step_ctrl`: `338685945630789923762361254510624460631` x `127` gates (`117` `AND2` `55/64*2^-112` DP check + `3` `XOR2` `LFSR-128` + `5` `AND2` 6-bit tick + `2` 1-bit branches).
- `tick_hi_check`: `ceil_div(338389890304456010681578133847198383881, 64)` x `122` `AND2` gates.
- `ov_stop_check`: `59211065266782616156624132685215350` x `127` `AND2` gates.
- `recovery_eq_and_cnt`: `236844261067130464626496530740861400` x `767` gates (`511` `equal256` + `256` 128-bit counter/control overhead).
- `dp_table_reads`: `3340840002` x `read[144, ab=16]` (`addressed_memory_caps`, padded to `65,536`; `+2` for `DP[j-1]` and `DP[n_dp-1]` reads on hit).
- `dp_table_eq`: `3340840000` x `equal256` (`old_word_ram_primitive_caps`, conservative over `equal144`).
- `dp_table_writes`: `57800` x `write[144, ab=16]` (`addressed_memory_caps`).
- `final_output_stores`: `256` x `store[8, ab=19]`.
- `init_rng`: `1` x `independent-uniform-random256` (`0` gates).
- `target_compressions`: `171798691844` literal `sha256-r64` compressions (`2*(2^34 + 2^36)` `B_0` mining + `4` final `B_0`/`P_pad`).

## 5. Compiled Freestanding C Memory Audit (`gcc -ffreestanding -Os -fno-builtin -fstack-usage`)

- `.text = 5,467 B`, `.data = 0 B`, `.bss = 1,040,432 B` (`DP[57800][18]` = `1,040,400 B` + `X0[8]` = `32 B`).
- Peak call-graph stack = `1152 B`, caller outputs `256 B` -> **TOTAL = `1,047,307 B <= 1,048,576 B`** (`1,269 B` headroom, `memory_log2_bytes = 20`). `nm -u`: `U independent_uniform_random256`.

## 6. Note on Early-Exit `step_ctrl`

- Primary ledger above charges worst-case oblivious Boolean-circuit `step_ctrl = 127` gates/step (**`time_log2 = 127.736590347989`**).
- Under a branching/short-circuit RAM reading `is_dp_frac` and `lo & 0x3f` bit-by-bit (expected `<2` gates each + `3` LFSR + `2` branches = `9` g/step), `time_log2` would be `127.734692180400` (`-0.001898` bits lower); retained outside primary ledger because `collision-gates-v3` specifies Boolean circuits.

## 7. R64 Cryptanalytic Floor Audit (`lamb-cloud` + RTX 2080 `sm_75` + Structural Proofs)

- **Message-schedule differential & ISD (`lamb-cloud` 16/16 shards + local C++):** Prior atlas `R64_global_sparse` (`234` NAF, `359` XOR, `314` `gf2_res`, `tail20=186`) improved to Python FIPS-180-4 verified `best_naf=223` (`347` XOR, `294` `gf2_res`, `tail20=177`, `act=34`), `best_balanced=225` (`tail20=23`, `tail8=20`), `best_t20_naf_le234=233` (`tail20=20`, `tail8=17`), `best_t20_naf_le250=250` (`tail20=9`, `tail8=0`), `best_xor=318`, `best_gf2res=189`, and exact GF(2) codeword `393` (`-26` vs `GF2_ISD=419`). Even `best_naf=223` sits `+95` above 128 and `+113` above 110.
- **Quotient-4BP (`shaman`) & linearized GF(2):** All 6 R40/R44/R48/R64 champions proved `UNSAT` on 5-step immediate absorption (`R64_denovo_gpu` also `UNSAT` on 6-step absorption). Exact linearized R=64 full-collision GF(2) code (`1536x1792`, rank `1536`, `null_dim=256`): SA best `cond = 4,572`.
- **MITM / splice-and-cut / biclique:** Exact enumeration proves strict `C=empty` max `R=24`, general non-cyclic `(A,B,C)` max `R=33`, cyclic law `|F|+|B|<=27` (R=64 forces `>=37` mixed rounds = `57.8%`). Idealized R=64 MITM collision floor: `129b` pure-time / `241b` under 1 MiB penalty.
- **Circuit lower bounds & differential decay:** Exhaustive XAG search proves `FA(x,y,Ch)` and `Maj+FA` (exporting `a^b`) require `>=8` gates, and `5->(y0,c1,c2)` with 2 ANDs has `0` realizations with `<=7` XORs. Complemented `ADD4K` (`~k+4`) gave `0/52` wins on `SHA256_K[10..61]`. RTX 2080 `sm_75` (`0 B` spill, `N=2^22`/round): `W[15]^=1` bias decays to noise (`1.78..2.22`) by `R=20..64`; rotational `rotr(m,1)` `rot_z=-0.05` at `R=64`.

## 8. Honest Limitations

Uses the standard random-function heuristic (`H1`) over `2^128` steps. Full-scale execution exceeds bounded runs; `red5_8w` equivalence is verified in C under ASan+UBSan+oracle and Python vs FIPS 180-4. This improves the generic R64 `collision-gates-v3` frontier without breaking 64-round SHA-256 below the birthday bound.

## Appendix A. Verbatim Freestanding C Engine (`r64_dp_engine_v4.c`)

```c
/* r64_dp_engine_v4.c: freestanding SHA-256 r64 (mined B0 e8==f8 eq_ab=21, red5_8w, fg_prev h^Ch, exact col_add, 18B/slot chain DP M=57800, p_dp=55/64*2^-112) */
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
static const u32 B0_W[16] = {0xd59a71e0u, 0x00000003u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u, 0x00000000u};
static const u32 K12_61[50] = {0x72be5d74u, 0x80deb1feu, 0x9bdc06a7u, 0xc19bf174u, 0xe49b69c1u, 0xefbe4786u, 0x0fc19dc6u, 0x240ca1ccu, 0x2de92c6fu, 0x4a7484aau, 0x5cb0a9dcu, 0x76f988dau, 0x983e5152u, 0xa831c66du, 0xb00327c8u, 0xbf597fc7u, 0xc6e00bf3u, 0xd5a79147u, 0x06ca6351u, 0x14292967u, 0x27b70a85u, 0x2e1b2138u, 0x4d2c6dfcu, 0x53380d13u, 0x650a7354u, 0x766a0abbu, 0x81c2c92eu, 0x92722c85u, 0xa2bfe8a1u, 0xa81a664bu, 0xc24b8b70u, 0xc76c51a3u, 0xd192e819u, 0xd6990624u, 0xf40e3585u, 0x106aa070u, 0x19a4c116u, 0x1e376c08u, 0x2748774cu, 0x34b0bcb5u, 0x391c0cb3u, 0x4ed8aa4au, 0x5b9cca4fu, 0x682e6ff3u, 0x748f82eeu, 0x78a5636fu, 0x84c87814u, 0x8cc70208u, 0x90befffau, 0xa4506cebu};
static const u64 STOP_WALK_LO = 0x303e90535f7e99c0ULL, STOP_WALK_HI = 0x000fdcf4b593f3eeULL;
static const u64 STOP_OV_LO   = 0x66b5f1526d790eafULL, STOP_OV_HI   = 0xd61e5f524282be3dULL;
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
static int recover_collision(const u32 p1[8], const u32 p2[8], const u8 target[18], u8 out_m0[128], u8 out_m1[128]) {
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
    if (eq256(nu, nv)) { emit_msg_be(out_m0, u); emit_msg_be(out_m1, v); return 1; }
    for (u32 i=0;i<8u;i++) { u[i]=nu[i]; v[i]=nv[i]; }
    if (l1lo-- == 0ULL) l1hi--;
  }
  return 0;
}
int find_sha256_r64_collision(u8 out_m0[128], u8 out_m1[128]) {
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
          return recover_collision(p1, p2, dp, out_m0, out_m1);
        }
      }
      if (n_dp >= DP_SLOTS) return 0;
      for (u32 i=0u;i<18u;i++) DP[n_dp][i] = dp[i];
      n_dp++;
      if (!walking) return 0;
    }
    if (walking) {
      if (((lo & 0x3fULL) == 0ULL) && lo == STOP_WALK_LO && hi == STOP_WALK_HI) walking = 0;
    } else {
      if (ovlo == STOP_OV_LO && ovhi == STOP_OV_HI) return 0;
    }
  }
}
```
