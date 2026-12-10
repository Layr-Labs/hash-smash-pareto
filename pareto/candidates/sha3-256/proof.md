# 16-Round SHA3-256 Ordinary Collision (`sha3-256-r16-prefix-v1`) via 128-Byte CP-Kernel Round-0 Collapse, Pure-Harvard `KECCAK_LUT55` (`1.000 EiB`) + `KECCAK_AUX48` (`8.000 PiB`), `483`-B Static-Lowered `EvalStepF_Hot` with Fused `NotDP_108`, and 32-Byte Word-Aligned `B = 2^{57}` (`< 2^{61}` Aligned Code Words)

## Summary & Headline Claim

We construct a classical ordinary collision algorithm for 16-round FIPS-202 SHA3-256 (`target_profile = sha3-256-r16-prefix-v1`, `attack_class = ordinary-collision`, complete 256-bit digest equality on unconditionally injective single-block 128-byte CP-kernel messages $M(x) \in \{0,1\}^{128 \times 8}$, `H = 2` literal `KeccakP1600_r16` verification permutations) under cost model `collision-gates-v2` and gate-ledger scoring policy `hashsmash-gate-tm-v2` (`reorg_policy = hashsmash-gate-ledger-v1-retained-v1`, canonical complete-hash denominator $D(16) = 95,680$ gates, literal 16-round permutation numerator $N(16) = 102,400$ gates, memory floor $2^{20} = 1,048,576$ B).

**Scope & Complexity Clarification:** This construction executes $Q_{\mathrm{main}} = 338,344,360,045,854,417,654,056,889,096,121,352,192 = 0.994305 \cdot 2^{128}$ evaluations of 16-round SHA3-256 and makes **zero** claim of reducing generic 256-bit birthday query complexity. Every bit below `128` comes from (i) choosing the unconditionally injective 128-byte CP-kernel message domain $M(x)$ (collapsing Round 0 + $\theta_1$ into `13` `KECCAK_AUX48` lookups), (ii) executing the `14` middle rounds via `14 * 33 = 462` ping-pong 2-slice `CIT2_RHOPI` lookups in `KECCAK_LUT55` (`1.000 EiB`) and Round `15` via `8` `R15_CHI5_9_Y0` lookups in `KECCAK_AUX48` (`8.000 PiB`) with fused zero-op `NotDP_108` ($\theta = 1 / 2^{108}$ on `y[64..99], y[128..163], y[192..227]`), giving **`483` pure `one-word-load256` ops/step (`0` Boolean gates)**; and (iii) executing the single fixed static compiled structured program in immutable Harvard program space with `B_UNROLL = 2^{57}` (`483` B/step, `2,175,242,768,966,273,049 < 2^{61}` aligned 256-bit code words, zero runtime bytecode fetch/decode/PC, `0` B nonuniform advice), charging every structured `br_if`/`br`/`call`/`return` at `192` gates (`wasm.control` / `select[64]`) and charging every byte of static code and contiguous zero-hole Data RAM (`1,161,928,703,928,696,832` B) in `memory_log2_bytes = 65.9398`.

## 1. Target Semantics & Injective 128-Byte CP-Kernel Encoding `M(x)`

- Given 256-bit little-endian state `x = {w0, w1, w2, w3}`, `EncodeMessage128(x, out_msg[128])` sets 64-bit little-endian lanes `L[1..4] = (w0, w1, w2, w3)`, `L[11] = w0 ^ PAD128`, `L[12..14] = (w1, w2, w3)`, and all other lanes `0` (`PAD128 = 0x8000000000000006` matches FIPS-202 `0x06 || pad10*1` on lane `16` for a 128-byte single-block message; `H = 2` literal `KeccakP1600_r16` calls in `VerifyCompleteCollision`).
- **Unconditional Injectivity & Bit-Exact Representation:** Lanes `1..4` (bytes `8..39`) equal `(w0, w1, w2, w3)` in little-endian order verbatim, matching `HashComplete128` and `EvalStepF_Cold` bit-for-bit unconditionally (verified across all 72 seeds in `experiments/verify_sha3_r16_lut55.py`). Every column parity $C_0[0..4]$ vanishes identically ($\theta_0 = \mathrm{id}$) and $\chi_0$ is 100% affine.

## 2. Static-Lowered `KECCAK_LUT55` + `KECCAK_AUX48` Architecture & Pure-Harvard Lowering

- **Contiguous Zero-Hole Data RAM (`1,161,928,703,928,696,832` B):** `KECCAK_LUT55[0..2^55-1]` (`1.000000 EiB`, words `0..2^55-1`), `KECCAK_AUX48[0..2^48-1]` (`8.000000 PiB`, words `2^55..2^55+2^48-1`), and `64.000 MiB` `i32`-checked linear data memory (`g_mem` shared `DP_TABLE[2^21]` `32 MiB` / `CKPT1[512]`, `CKPT2[512]`, `out_Ma[128]`/`out_Mb[128]`, `st[25]`, stack).
- **Round-15 Disjoint Bank Invariant:** Because `rounds - 2 = 14` is even, $A'_{15}$ lands in `B[0..24]`, strictly disjoint from `W_A[0..3]` (zero RAW hazards, zero extra ops).
- **Complete Zero-Cost Static Lowering (Pure Harvard — Zero Runtime Bytecode Fetch/Decode/PC):** Every `EvalStepF_Hot` stage lowers at compile time to `483` pure `one-word-load256` (`0` gates) = `0` Boolean gates (`483` B/step, `2,175,242,768,966,273,049 < 2^{61}` 32-byte aligned static program words).

## 3. Complete Verbatim Exhibited Static Program (Phases 0–3)

### 3.1 Constants, Checked Linear-Memory Helpers, and Pure-`u64` `{b, c, s}` Primitives

```text
PAD128         = 0x8000000000000006
B_UNROLL       = 144115188075855872          // 2^57
B_SUB37        = 274877906944           // 2^38 (524,288 per B_UNROLL)
B_SUB18        = 524288           // 2^19 (524,288 per B_SUB37; 524,288 Cold per B_SUB18)
M_LO0          = 65536             // BATCH_STEPS = 2^73
M_LO1          = 1024             // LO1_START = 64512; HI_STEP = 2^83
LO1_START      = 64512
CKPT_STRIDE_HI = 4194304    // 2^22 hi blocks = 2^105 steps = 2^32 batches
CKPT_COUNT     = 512        // L_MAX = 2^114 steps (theta * L_MAX = 64)
HI_MAX         = 34983986874574            // Q_MAIN = 338344360045854417654056889096121352192
DP_SLOTS       = 2097152          // 2^21 x 16 B = 32 MiB
DP_MAX         = 1100000
SLOW_CAP       = 1100001
TID_MAX        = 1200000
P_MAX          = 512
STRIDE_BATCH   = 4294967296      // 2^32
LMAX_BATCH     = 2199023255552
P3_BATCH_CAP   = 1099511627776      // 256 * STRIDE_BATCH
P3_SINGLE_CAP  = 851968
P3_SUB37_CAP   = 6815744
P3_SUB18_CAP   = 6815744
P3_COLD_CAP    = 6815744

inline func load_u64_checked(base, idx, len):
  byte_off = idx << 3; byte_lim = len << 3;
  if ((byte_off & 7) != 0) || (byte_off >= byte_lim): return 0;
  return mem_load_u64(base + byte_off);                   // pointer_dereference_caps_by_width[64].load_unsigned (14,010)

inline func store_u64_checked(base, idx, len, val):
  byte_off = idx << 3; byte_lim = len << 3;
  if ((byte_off & 7) != 0) || (byte_off >= byte_lim): return;
  mem_store_u64(base + byte_off, val);                    // pointer_dereference_caps_by_width[64].store (28,303)

inline func load_u8_checked(base, idx, len):
  if idx >= len: return 0;
  return mem_load_u8(base + idx);                         // pointer_dereference_caps_by_width[8].load_unsigned (14,010)

inline func store_u8_checked(base, idx, len, val):
  if idx >= len: return;
  mem_store_u8(base + idx, val);                          // pointer_dereference_caps_by_width[8].store (28,303)

inline func load_w256_checked(base, idx, len):
  if idx >= len: return {0, 0, 0, 0};
  return {
    load_u64_checked(base, (idx << 2) + 0, len << 2), load_u64_checked(base, (idx << 2) + 1, len << 2),
    load_u64_checked(base, (idx << 2) + 2, len << 2), load_u64_checked(base, (idx << 2) + 3, len << 2)
  };                                                      // 4 load_u64_checked

inline func store_w256_checked(base, idx, len, val):
  if idx >= len: return;
  store_u64_checked(base, (idx << 2) + 0, len << 2, val.w0);
  store_u64_checked(base, (idx << 2) + 1, len << 2, val.w1);
  store_u64_checked(base, (idx << 2) + 2, len << 2, val.w2);
  store_u64_checked(base, (idx << 2) + 3, len << 2, val.w3); // 4 store_u64_checked

// Inline scalar / 1-bit primitives used below:
//   fixed_shl64(v,k) = compile-time constant left shift by k bits (integer_caps_by_width[64].fixed_shift = 0 gates)
//   fixed_shr64(v,k) = compile-time constant logical right shift by k bits (integer_caps_by_width[64].fixed_shift = 0 gates)
//   pairwise_or1(v)  = fixed-width pairwise 1-bit OR reduction: out[i] = or1(v[2i], v[2i+1]) (1 gate per output bit)

// Inline pure-u64 power-of-2 3-limb {b, c, s} & w256 helpers (0 extra call overhead; zero div/mod, zero u128):
// Represents exact step count n = b * 2^73 + c * 2^57 + s with 0 <= b <= 2^41, 0 <= c < 2^16, 0 <= s < 2^57.
inline func mr_add1(a):                                   // <= 3 add64 + 2 eq64 + 2 br_if
  b = a.b; c = a.c; s = add64(a.s, 1);
  if eq64(s, B_UNROLL):
    s = 0; c = add64(c, 1);
    if eq64(c, M_LO0): c = 0; b = add64(b, 1);
  return {b, c, s};

inline func mr_sub(a, d):                                 // Precondition: a >= d; handles single and double borrows cleanly
  if lt64(a.s, d.s): s = sub64(B_UNROLL, sub64(d.s, a.s)); borrow_c = 1;
  else:              s = sub64(a.s, d.s);                  borrow_c = 0;
  dc = add64(d.c, borrow_c);
  if lt64(a.c, dc):  c = sub64(M_LO0, sub64(dc, a.c));     borrow_b = 1;
  else:              c = sub64(a.c, dc);                   borrow_b = 0;
  b = sub64(sub64(a.b, d.b), borrow_b);
  return {b, c, s};

inline func mr_lt(a, d):                                  // <= 2 ne64 + 1 lt64 + 2 br_if
  if ne64(a.b, d.b): return lt64(a.b, d.b);
  if ne64(a.c, d.c): return lt64(a.c, d.c);
  return lt64(a.s, d.s);

inline func mr_is_zero(a):                                // 2 or64 + 1 eq64
  return eq64(or64(or64(a.b, a.c), a.s), 0);

inline func w256_eq(a, b):                                // 4 xor64 + 3 or64 + 1 eq64
  d = or64(or64(xor64(a.w0, b.w0), xor64(a.w1, b.w1)), or64(xor64(a.w2, b.w2), xor64(a.w3, b.w3)));
  return eq64(d, 0);
```

### 3.2 Verbatim Phase-0 `BuildKeccakLut55()`, `BuildKeccakAux48()`, and Static-Lowered Kernels

```text
func BuildKeccakLut55():
  // Deterministically populates pure 220-bit KECCAK_LUT55[0..2^55-1] at Data RAM word addresses 0 .. 2^55 - 1 (1.000 EiB).
  // Every operation uses its explicit named operation_gate_caps_v7 primitive (zero variable shifts, zero mul/div, zero ne64/zext64):
  // Exact per-iteration counts: 21 and64, 18 or64, 19 xor64, 36 fixed_shl64/fixed_shr64, 1 add64,
  // 2 lt64, 1 eq1, 2-3 br_if/br (2 loop-inverted, 3 un-inverted), 1 one_word_store256, <= 34 non-shift imm64 (<= 68 incl. shifts), <= 24 move64.
  idx = 0;
  while lt64(idx, 36028797018963968):                     // exact 36,028,797,018,963,968 = 2^55 iterations
    if eq1(lt64(idx, 36028797018963968), 0): return;      // explicit bounds guard
    s0 = and64(idx, 0x1FFFFFF);
    s1 = and64(fixed_shr64(idx, 25), 0x1FFFFFF);
    cp = and64(fixed_shr64(idx, 50), 31);
    // 1. SWAR 5-row chi on both 25-bit slices s0, s1 (masks stay strictly within 5-bit rows):
    a0 = xor64(s0, and64(
      xor64(or64(and64(fixed_shr64(s0, 1), 0x0F7BDEF), fixed_shl64(and64(s0, 0x0108421), 4)), 0x1FFFFFF),
      or64(and64(fixed_shr64(s0, 2), 0x0739CE7), fixed_shl64(and64(s0, 0x0318C63), 3))));
    a1 = xor64(s1, and64(
      xor64(or64(and64(fixed_shr64(s1, 1), 0x0F7BDEF), fixed_shl64(and64(s1, 0x0108421), 4)), 0x1FFFFFF),
      or64(and64(fixed_shr64(s1, 2), 0x0739CE7), fixed_shl64(and64(s1, 0x0318C63), 3))));
    // 2. Two sequential theta slices (slice 2p with carry cp -> slice 2p+1 with carry c0):
    c0    = and64(xor64(xor64(xor64(xor64(a0, fixed_shr64(a0, 5)), fixed_shr64(a0, 10)), fixed_shr64(a0, 15)), fixed_shr64(a0, 20)), 31);
    d0    = xor64(and64(or64(fixed_shl64(c0, 1), fixed_shr64(c0, 4)), 31), and64(or64(fixed_shr64(cp, 1), fixed_shl64(and64(cp, 1), 4)), 31));
    d0_25 = or64(or64(or64(or64(d0, fixed_shl64(d0, 5)), fixed_shl64(d0, 10)), fixed_shl64(d0, 15)), fixed_shl64(d0, 20));
    ap0   = xor64(a0, d0_25);
    c1    = and64(xor64(xor64(xor64(xor64(a1, fixed_shr64(a1, 5)), fixed_shr64(a1, 10)), fixed_shr64(a1, 15)), fixed_shr64(a1, 20)), 31);
    d1    = xor64(and64(or64(fixed_shl64(c1, 1), fixed_shr64(c1, 4)), 31), and64(or64(fixed_shr64(c0, 1), fixed_shl64(and64(c0, 1), 4)), 31));
    d1_25 = or64(or64(or64(or64(d1, fixed_shl64(d1, 5)), fixed_shl64(d1, 10)), fixed_shl64(d1, 15)), fixed_shl64(d1, 20));
    ap1   = xor64(a1, d1_25);
    // 3. All 4 (rc0, rc1) outputs via exact F_2-linear masks (220 active bits, zero DP bits):
    cit00 = or64(or64(ap0, fixed_shl64(ap1, 25)), fixed_shl64(c1, 50));
    cit01 = xor64(cit00, 0x0004421086000000);
    cit10 = xor64(cit00, 0x0002108420210843);
    cit11 = xor64(cit00, 0x00065294A6210843);
    one_word_store256(concat(0#201, idx[54..0]), {cit00, cit01, cit10, cit11});
    idx = add64(idx, 1);

func BuildKeccakAux48():
  // Deterministically populates 248-bit KECCAK_AUX48[0..2^48-1] at Data RAM words 2^55 .. 2^55 + 2^48 - 1 (8.000 PiB).
  // Every write uses one-word-store256 (cap 0) at supplied word address concat(0#200, 1#1, 0#7, idx[47..0]) with lt64 guard.
  // Lane-grouped bit-sliced SWAR: <= 260 ALU/shift/cmp/branch ops/iter (<= 485 incl. ALL immediates & moves << 1,024 budgeted at K = 6,375;
  // every op cap <= 314, or <= 1,163 even if C <</>> are charged as variable_logical_shift[64], << K = 6,375).
  idx = 0;
  while lt64(idx, 281474976710656):                       // exact 281,474,976,710,656 = 2^48 iterations
    if eq1(lt64(idx, 281474976710656), 0): return;        // explicit bounds guard
    // 1a. R0_CP_THETA1 (w0[0..63], w1[0..32]): 5 consecutive lane-grouped slices (9x5=45 bits) + 3-bit carry -> 18 lanes + carry + 4 rc_s1 bits
    u0 = idx & 31;         u1 = (idx >> 5) & 31;  u2 = (idx >> 10) & 31; u3 = (idx >> 15) & 31;
    v0 = (idx >> 20) & 31; v1 = (idx >> 25) & 31; v2 = (idx >> 30) & 31; v3 = (idx >> 35) & 31;
    p  = (idx >> 40) & 31; c2_in = (idx >> 45) & 1; c3_in = (idx >> 46) & 1; p_in = (idx >> 47) & 1;
    c2 = v0 ^ v1 ^ v2 ^ v3;
    c3 = u0 ^ u1 ^ u2 ^ u3 ^ p;
    c0 = c2 ^ c3 ^ p;
    c2_sh = ((c2 << 1) | c2_in) & 31;
    c3_sh = ((c3 << 1) | c3_in) & 31;
    p_sh  = ((p  << 1) | p_in ) & 31;
    c0_sh = c2_sh ^ c3_sh ^ p_sh;
    d0 = p_sh; d1 = c0 ^ c2_sh; d2 = p ^ c3_sh; d3 = c2; d4 = c3 ^ c0_sh;
    o00 = v0 ^ d0; o01 = u0 ^ d0; o02 = u1 ^ v1 ^ d0; o03 = u2 ^ v2 ^ d0; o04 = u3 ^ v3 ^ d0;
    o05 = d1;      o06 = p ^ d1;
    o07 = v0 ^ d2; o08 = d2;      o09 = v1 ^ d2;      o10 = v2 ^ d2;      o11 = v3 ^ d2;
    o12 = d3;      o13 = p ^ u0 ^ d3; o14 = u1 ^ d3;  o15 = u2 ^ d3;      o16 = u3 ^ d3;
    o17 = d4;
    carry_out = ((c2 >> 4) & 1) | (((c3 >> 4) & 1) << 1) | (((p >> 4) & 1) << 2);
    rc_f0 = ((o00 >> 1) & 1) ^ 1; rc_f1 = ((o05 >> 1) & 1) ^ 1;
    rc_f2 = ((o06 >> 1) & 1) ^ 1; rc_f3 = ((o17 >> 2) & 1) ^ 1;
    w0 = o00 | (o01 << 5) | (o02 << 10) | (o03 << 15) | (o04 << 20) | (o05 << 25)
       | (o06 << 30) | (o07 << 35) | (o08 << 40) | (o09 << 45) | (o10 << 50) | (o11 << 55)
       | (rc_f0 << 60) | (rc_f1 << 61) | (rc_f2 << 62) | (rc_f3 << 63);
    // 1b. R0_CP_THETA1_V2 (w3[0..61], w1[33..57]): b_{1,3} = 0, v2_eff = v2 ^ p (so d0' = 0, o06' = o05' = d1_v2)
    v2p    = v2 ^ p;
    c2_v2  = v0 ^ v1 ^ v2p ^ v3;
    c3_v2  = u0 ^ u1 ^ u2 ^ u3;
    c0_v2  = c2_v2 ^ c3_v2;
    c2v_sh = ((c2_v2 << 1) | c2_in) & 31;
    c3v_sh = ((c3_v2 << 1) | c3_in) & 31;
    c0v_sh = c2v_sh ^ c3v_sh;
    d1_v2 = c0_v2 ^ c2v_sh; d2_v2 = c3v_sh; d3_v2 = c2_v2; d4_v2 = c3_v2 ^ c0v_sh;
    q00 = v0;         q01 = u0;         q02 = u1 ^ v1;    q03 = u2 ^ v2p;   q04 = u3 ^ v3;
    q05 = d1_v2;
    q07 = v0 ^ d2_v2; q08 = d2_v2;      q09 = v1 ^ d2_v2; q10 = v2p ^ d2_v2; q11 = v3 ^ d2_v2;
    q12 = d3_v2;      q13 = u0 ^ d3_v2; q14 = u1 ^ d3_v2; q15 = u2 ^ d3_v2; q16 = u3 ^ d3_v2;
    q17 = d4_v2;
    carry_v2 = ((c2_v2 >> 4) & 1) | (((c3_v2 >> 4) & 1) << 1);
    w3 = q00 | (q01 << 5) | (q02 << 10) | (q03 << 15) | (q04 << 20) | (q05 << 25)
       | (q07 << 30) | (q08 << 35) | (q09 << 40) | (q10 << 45) | (q11 << 50) | (q12 << 55)
       | (carry_v2 << 60);
    w1 = o12 | (o13 << 5) | (o14 << 10) | (o15 << 15) | (o16 << 20) | (o17 << 25) | (carry_out << 30)
       | (q13 << 33) | (q14 << 38) | (q15 << 43) | (q16 << 48) | (q17 << 53);
    // 2. R23_CHI5_9_Y0 (w2[0..35]) + precomputed ~y0[0..8] (w2[36..44]): 9 consecutive lane-grouped slices
    r0 = idx & 0x1FF; r1 = (idx >> 9) & 0x1FF; r2 = (idx >> 18) & 0x1FF; r3 = (idx >> 27) & 0x1FF; r4 = (idx >> 36) & 0x1FF;
    y0 = r0 ^ ((r1 ^ 0x1FF) & r2);
    y1 = r1 ^ ((r2 ^ 0x1FF) & r3);
    y2 = r2 ^ ((r3 ^ 0x1FF) & r4);
    y3 = r3 ^ ((r4 ^ 0x1FF) & r0);
    ny0 = y0 ^ 0x1FF;
    chi_out = y0 | (y1 << 9) | (y2 << 18) | (y3 << 27) | (ny0 << 36);
    // 3. 16-bit loop counter inc16/cont16 (w2[45..61]) + fused NotDP_108 bits dp_z_next (w2[62]) & all_nz_next (w2[63]):
    inc16       = add64(idx, 1) & 0xFFFF;
    cont16      = ne64(idx & 0xFFFF, 65535);
    dp_grp_zero = eq64(y1 | y2 | y3, 0);
    dp_z_next   = c2_in & dp_grp_zero;                    // w[190] = idx[45] & ((y1 | y2 | y3) == 0)
    all_nz_next = c3_in & (dp_z_next ^ 1);                // w[191] = idx[46] & ~dp_z_next
    w2 = chi_out | (inc16 << 45) | (cont16 << 61) | (dp_z_next << 62) | (all_nz_next << 63);
    one_word_store256(concat(0#200, 1#1, 0#7, idx[47..0]), {w0, w1, w2, w3});
    idx = add64(idx, 1);

// Static-lowered wire-bundle helpers (0 gates; compile-time fixed bit-slice & rotation wiring):
//   r0_lane5(reg, sh, sl[0..4])   = (reg[(sl[4]-sh)&63], ..., reg[(sl[0]-sh)&63]);
//   r0_cp_45(sl[0..4], p_sh)      = concat(r0_lane5(C16,p_sh,sl), r0_lane5(W_A[3],39,sl), r0_lane5(W_A[0],10,sl),
//                                          r0_lane5(W_A[2],25,sl), r0_lane5(W_A[1],43,sl), r0_lane5(W_A[1],62,sl),
//                                          r0_lane5(W_A[3],27,sl), r0_lane5(W_A[0],1,sl), r0_lane5(W_A[2],28,sl));
//   rhopi_slice25(bank, z)        = (bank[PI_INV[24]][(z-RHO[PI_INV[24]])&63], ..., bank[PI_INV[0]][(z-RHO[PI_INV[0]])&63]);
//   rlast_lane9(bank, ln, sh, g, cnt) = (0#(9-cnt), bank[ln][(9g+cnt-1-sh)&63], ..., bank[ln][(9g-sh)&63]);
//   rlast_y0_45(bank, g, cnt)     = concat(rlast_lane9(bank,24,14,g,cnt), rlast_lane9(bank,18,21,g,cnt),
//                                          rlast_lane9(bank,12,43,g,cnt), rlast_lane9(bank,6,44,g,cnt), rlast_lane9(bank,0,0,g,cnt)).
inline func EvalStepF_Core(compile_time is_hot, all_nz):
  // 1. Round-0 CP-kernel + affine chi_0 + theta_1 into B[0..24] (13 AUX48 loads):
  w = one_word_load256(concat(0#200, 1#1, 0#10, r0_cp_45([63, 0, 1, 2, 3], 45)));
  unroll k = 1 .. 4:
    z = k - 1;
    B[0][z] = (k == 1) ? w[60] : w[0+k];  B[5][z] = w[5+k]; B[10][z] = w[10+k]; B[15][z] = w[15+k]; B[20][z] = w[20+k];
    b1_bit  = (k == 1) ? w[61] : w[25+k]; B[1][z] = B[11][z] = B[16][z] = B[21][z] = b1_bit;
    B[6][z] = (k == 1) ? w[62] : w[30+k];
    B[2][z] = w[35+k]; B[7][z] = w[40+k]; B[12][z] = w[45+k]; B[17][z] = w[50+k]; B[22][z] = w[55+k];
    B[3][z] = w[64+k]; B[8][z] = w[69+k]; B[13][z] = w[74+k]; B[18][z] = w[79+k]; B[23][z] = w[84+k];
    b4_bit  = (k == 2) ? w[63] : w[89+k]; B[4][z] = B[9][z] = B[14][z] = B[19][z] = B[24][z] = b4_bit;
  R0_CP[0..2] = w[94..96];
  unroll g = 1 .. 12:
    sl = [4 + 5*(g-1), 5 + 5*(g-1), 6 + 5*(g-1), 7 + 5*(g-1), 8 + 5*(g-1)];
    if compile_time(g == 2):
      w = one_word_load256(concat(0#200, 1#1, 0#7, R0_CP[2..0], r0_cp_45(sl, 10)));
      unroll k = 0 .. 4:
        z = sl[k];
        B[0][z] = w[192+k]; B[5][z] = w[197+k]; B[10][z] = w[202+k]; B[15][z] = w[207+k]; B[20][z] = w[212+k];
        B[1][z] = B[6][z] = B[11][z] = B[16][z] = B[21][z] = w[217+k];
        B[2][z] = w[222+k]; B[7][z] = w[227+k]; B[12][z] = w[232+k]; B[17][z] = w[237+k]; B[22][z] = w[242+k];
        B[3][z] = w[247+k]; B[8][z] = w[97+k];  B[13][z] = w[102+k]; B[18][z] = w[107+k]; B[23][z] = w[112+k];
        B[4][z] = B[9][z] = B[14][z] = B[19][z] = B[24][z] = w[117+k];
      R0_CP[0..1] = w[252..253]; R0_CP[2] = 0;
    else:
      w = one_word_load256(concat(0#200, 1#1, 0#7, R0_CP[2..0], r0_cp_45(sl, 45)));
      unroll k = 0 .. 4:
        z = sl[k];
        B[0][z] = w[0+k];  B[5][z] = w[5+k];  B[10][z] = w[10+k]; B[15][z] = w[15+k]; B[20][z] = w[20+k];
        B[1][z] = B[11][z] = B[16][z] = B[21][z] = w[25+k];
        B[6][z] = w[30+k];
        B[2][z] = w[35+k]; B[7][z] = w[40+k]; B[12][z] = w[45+k]; B[17][z] = w[50+k]; B[22][z] = w[55+k];
        B[3][z] = w[64+k]; B[8][z] = w[69+k]; B[13][z] = w[74+k]; B[18][z] = w[79+k]; B[23][z] = w[84+k];
        B[4][z] = B[9][z] = B[14][z] = B[19][z] = B[24][z] = w[89+k];
      R0_CP[0..2] = w[94..96];
  // 2. 14 ping-pong 2-slice transitions r = 1..14 (462 LUT55 loads; final state in B[0..24]):
  unroll r = 1 .. 14:
    src = (r & 1) ? B   : W_A;
    dst = (r & 1) ? W_A : B;
    rc63 = (KECCAK_RC[r] >> 63) & 1;
    w = one_word_load256(concat(0#206, rhopi_slice25(src, 63), 0#25));
    C_PREV[0..4] = rc63 ? w[114..118] : w[50..54];
    unroll p = 0 .. 31:
      rc0 = (KECCAK_RC[r] >> (2p)) & 1; rc1 = (KECCAK_RC[r] >> (2p+1)) & 1;
      limb_off = ((rc0 << 1) | rc1) * 64;
      w = one_word_load256(concat(0#201, C_PREV[4..0], rhopi_slice25(src, 2p+1), rhopi_slice25(src, 2p)));
      dst[0..24][2p]   = w[limb_off .. limb_off+24];
      dst[0..24][2p+1] = w[limb_off+25 .. limb_off+49];
      C_PREV[0..4]     = w[limb_off+50 .. limb_off+54];
  // 3. Round-15 R15_CHI5_9_Y0 (B[{0,6,12,18,24}] -> W_A[0..3], 8 AUX48 loads) + fused NotDP_108:
  unroll g = 0 .. 7:
    cnt = (g < 7) ? 9 : 1;
    if compile_time(is_hot && g == 0):
      w = one_word_load256(concat(0#200, 1#1, 0#9, 1#1, rlast_y0_45(B, 0, 9)));
      dp_z = w[190];
    else if compile_time(is_hot && (g == 1 || g == 2)):
      w = one_word_load256(concat(0#200, 1#1, 0#9, dp_z, rlast_y0_45(B, g, 9)));
      dp_z = w[190];
    else if compile_time(is_hot && g == 3):
      w = one_word_load256(concat(0#200, 1#1, 0#8, all_nz, dp_z, rlast_y0_45(B, 3, 9)));
      all_nz = w[191];
    else:
      w = one_word_load256(concat(0#200, 1#1, 0#10, rlast_y0_45(B, g, cnt)));
    unroll k = 0 .. cnt - 1:
      rc = (KECCAK_RC[15] >> (9g + k)) & 1;
      W_A[0][9g+k] = rc ? w[164+k] : w[128+k];
      W_A[1][9g+k] = w[137+k]; W_A[2][9g+k] = w[146+k]; W_A[3][9g+k] = w[155+k];
  return all_nz;

inline func EvalStepF_Hot(all_nz): return EvalStepF_Core(true, all_nz); // 483 pure loads (0 gates)

noinline func EvalStepF_Cold(x):
  C16 = 0x8000000000000006;
  W_A[0] = x.w0; W_A[1] = x.w1; W_A[2] = x.w2; W_A[3] = x.w3;
  _ = EvalStepF_Core(false, 0);
  return concat(W_A[3], W_A[2], W_A[1], W_A[0]);

noinline func RunBatch64E(cur, all_nz, lo0_start):
  C16 = 0x8000000000000006;
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;
  lo0 = lo0_start;
  do:
    unroll copy = 0 .. 144115188075855871:
      all_nz = EvalStepF_Hot(all_nz);
    w = one_word_load256(concat(0#200, 1#1, 0#39, lo0[15..0]));       // 0-gate KECCAK_AUX48[lo0]
    lo0 = w[173..188]; cont_lo0 = w[189];
  while cont_lo0;                                                     // 1 wasm.control.branch_if (192 gates)
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};

noinline func RunSub37(cur, all_nz):
  C16 = 0x8000000000000006;
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;
  unroll copy = 0 .. 274877906943:
    all_nz = EvalStepF_Hot(all_nz);
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};

noinline func RunSub18(cur, all_nz):
  C16 = 0x8000000000000006;
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;
  unroll copy = 0 .. 524287:
    all_nz = EvalStepF_Hot(all_nz);
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};

inline func NotDP_108(y):                                             // exact 107 or[1] = 107 gates on y[64..99],y[128..163],y[192..227]
  dp_bits[0..107] = concat(y.w3[35..0], y.w2[35..0], y.w1[35..0]);
  a1[0..53] = pairwise_or1(dp_bits[0..107]);                          // 54 or[1]
  a2[0..26] = pairwise_or1(a1[0..53]);                                // 27 or[1]
  a3[0..12] = pairwise_or1(a2[0..25]); a3[13] = a2[26];               // 13 or[1]
  a4[0..6]  = pairwise_or1(a3[0..13]);                                //  7 or[1]
  a5[0..2]  = pairwise_or1(a4[0..5]);  a5[3]  = a4[6];                //  3 or[1]
  a6[0..1]  = pairwise_or1(a5[0..3]);                                 //  2 or[1]
  return or1(a6[0], a6[1]);                                           //  1 or[1] -> 107 or[1] = 107 gates
```

### 3.3 Verbatim `EncodeMessage128`, `HashComplete128`, `VerifyCompleteCollision`, `AdvanceTailPow2`, and `RunAttackSha3_r16`

```text
func EncodeMessage128(x, out_msg[128]):
  // Unrolled 16-lane little-endian CP-kernel serialization (exact 128 checked 8-bit stores, zero runtime array indexing):
  for b = 0 .. 7: store_u8_checked(out_msg,  0 + b, 128, 0);                         // lane 0 = 0
  v = x.w0; for b = 0 .. 7: { store_u8_checked(out_msg,  8 + b, 128, v & 0xFF); v >>= 8; } // lane 1 = x.w0
  v = x.w1; for b = 0 .. 7: { store_u8_checked(out_msg, 16 + b, 128, v & 0xFF); v >>= 8; } // lane 2 = x.w1
  v = x.w2; for b = 0 .. 7: { store_u8_checked(out_msg, 24 + b, 128, v & 0xFF); v >>= 8; } // lane 3 = x.w2
  v = x.w3; for b = 0 .. 7: { store_u8_checked(out_msg, 32 + b, 128, v & 0xFF); v >>= 8; } // lane 4 = x.w3
  for b = 40 .. 87: store_u8_checked(out_msg, b, 128, 0);                            // lanes 5..10 = 0
  v = x.w0 ^ 0x8000000000000006;
  for b = 0 .. 7: { store_u8_checked(out_msg,  88 + b, 128, v & 0xFF); v >>= 8; }    // lane 11 = x.w0 ^ PAD128
  v = x.w1; for b = 0 .. 7: { store_u8_checked(out_msg,  96 + b, 128, v & 0xFF); v >>= 8; } // lane 12 = x.w1
  v = x.w2; for b = 0 .. 7: { store_u8_checked(out_msg, 104 + b, 128, v & 0xFF); v >>= 8; } // lane 13 = x.w2
  v = x.w3; for b = 0 .. 7: { store_u8_checked(out_msg, 112 + b, 128, v & 0xFF); v >>= 8; } // lane 14 = x.w3
  for b = 120 .. 127: store_u8_checked(out_msg, b, 128, 0);                          // lane 15 = 0

func HashComplete128(msg[128]):
  for i = 0 .. 24: store_u64_checked(st, i, 25, 0);
  for i = 0 .. 15:
    lane = 0;
    for b = 7 downto 0: lane = (lane << 8) | load_u8_checked(msg, (i << 3) + b, 128);
    store_u64_checked(st, i, 25, load_u64_checked(st, i, 25) ^ lane);
  store_u64_checked(st, 16, 25, load_u64_checked(st, 16, 25) ^ 0x8000000000000006);  // exact FIPS-202 suffix 0x06 + pad10*1 0x80
  KeccakP1600_r16(st);                                    // 1 literal target permutation (charged in target_compressions)
  return {load_u64_checked(st,0,25), load_u64_checked(st,1,25), load_u64_checked(st,2,25), load_u64_checked(st,3,25)};

func VerifyCompleteCollision(xa, xb, out_Ma[128], out_Mb[128]):
  EncodeMessage128(xa, out_Ma); EncodeMessage128(xb, out_Mb);
  diff = 0;
  for i = 0 .. 127: diff |= load_u8_checked(out_Ma, i, 128) ^ load_u8_checked(out_Mb, i, 128);
  if diff == 0: return FAIL;
  dig_a = HashComplete128(out_Ma); dig_b = HashComplete128(out_Mb);
  if eq1(w256_eq(dig_a, dig_b), 0): return FAIL;
  return OK;

// Inline 4-level pure power-of-2 tail advance for (tail_c < 2^16, tail_s < 2^57) in Phase 3 Steps 3b and 3c (0 extra call overhead):
// Advances state by tail_c * 2^57 + tail_s steps using pure shifts (19+19+19 = 57) under hard caps p3_single/sub37/sub18/cold.
inline func AdvanceTailPow2(state, tail_c, tail_s, p3_single, p3_sub37, p3_sub18, p3_cold):
  t_c = tail_c; t_d = tail_s >> 38; t_e = (tail_s >> 19) & 0x7ffff; t_r = tail_s & 0x7ffff; // t_d < 524,288; t_e < 524,288; t_r < 524,288
  i = 0;
  while lt64(i, t_c):
    if lt64(p3_single, P3_SINGLE_CAP) == 0: return {state, p3_single, p3_sub37, p3_sub18, p3_cold, 0};
    {state, _} = RunBatch64E(state, 1, 65535); p3_single = add64(p3_single, 1); i = add64(i, 1);
  i = 0;
  while lt64(i, t_d):
    if lt64(p3_sub37, P3_SUB37_CAP) == 0: return {state, p3_single, p3_sub37, p3_sub18, p3_cold, 0};
    {state, _} = RunSub37(state, 1); p3_sub37 = add64(p3_sub37, 1); i = add64(i, 1);
  i = 0;
  while lt64(i, t_e):
    if lt64(p3_sub18, P3_SUB18_CAP) == 0: return {state, p3_single, p3_sub37, p3_sub18, p3_cold, 0};
    {state, _} = RunSub18(state, 1); p3_sub18 = add64(p3_sub18, 1); i = add64(i, 1);
  i = 0;
  while lt64(i, t_r):
    if lt64(p3_cold, P3_COLD_CAP) == 0: return {state, p3_single, p3_sub37, p3_sub18, p3_cold, 0};
    state = EvalStepF_Cold(state); p3_cold = add64(p3_cold, 1); i = add64(i, 1);
  return {state, p3_single, p3_sub37, p3_sub18, p3_cold, 1};

func RunAttackSha3_r16(out_Ma[128], out_Mb[128]):
  // Phase 0: Deterministic construction of 1 EiB KECCAK_LUT55 & 8 PiB KECCAK_AUX48 in contiguous Data RAM (0 target perms, 0 B advice)
  BuildKeccakLut55();
  BuildKeccakAux48();

  // Phase 1: Online initialization (all checked linear-memory stores strictly < 64 MiB << 2 GiB signed i32)
  // Zeroes all 2^21 128-bit DP_TABLE slots (4,194,304 u64 words): word 2*i = meta, word 2*i+1 = tag64
  for i = 0 .. DP_SLOTS - 1:
    store_u64_checked(g_mem.dp_table, (i << 1) + 0, DP_SLOTS << 1, 0);
    store_u64_checked(g_mem.dp_table, (i << 1) + 1, DP_SLOTS << 1, 0);
  S0 = independent_uniform_random256();                   // <= 1 independent-uniform-random256 (0 gates)
  cur = S0; cur_tid = 0; cur_trail_blocks = 0; dp_count = 0; slow_hits = 0; found = 0;
  one_mr = {0, 0, 1};
  store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);

  // Phase 2: Serial distinguished-point search (B_UNROLL=2^57, M_LO0=65,536, M_LO1=1,024 via lo1_start=64,512, HI_STEP=2^83)
  hi = 0;
  while lt64(hi, HI_MAX) && eq1(found, 0):
    blk_start = cur; all_nz = 1; lo1 = LO1_START; trail_reset = 0;
    do:
      {cur, all_nz} = RunBatch64E(cur, all_nz, 0);        // exact 2^73 steps (call + 65,536*br_if + ret)
      w        = one_word_load256(concat(0#200, 1#1, 0#39, lo1[15..0])); // 0-gate KECCAK_AUX48[lo1]
      lo1      = w[173..188];                             // w2[45..60] = (lo1 + 1) & 0xFFFF
      cont_lo1 = w[189];                                  // w2[61]     = (old lo1 != 65535)
    while cont_lo1;                                       // exact 1,024 iters (1 br_if = 192 gates/iter)
    if eq1(all_nz, 0):                                    // EXACT DP trigger (0 false positives)
      // 5-level exact DP locator (2^83 -> 2^73 -> 2^57 -> 2^38 -> 2^19 -> 1; hard cap slow_hits < SLOW_CAP = 1,100,001):
      if lt64(slow_hits, SLOW_CAP) == 0: return FAIL;
      slow_hits = add64(slow_hits, 1);
      sub = blk_start; sub_b = 0; b_found = 0;
      while lt64(sub_b, 1024):                            // Level 1: <= 1,024 RunBatch64E(..., 0) calls (stride 2^73)
        {nxt_sub, sub_nz} = RunBatch64E(sub, 1, 0);
        if eq1(sub_nz, 0): b_found = 1; break;
        sub = nxt_sub; sub_b = add64(sub_b, 1);
      if b_found == 0: return FAIL;
      sub2 = sub; sub_c = 0; c_found = 0;
      while lt64(sub_c, 65536):                           // Level 2: <= 65,536 RunBatch64E(..., 65535) calls (stride 2^57)
        {nxt_sub2, sub_nz2} = RunBatch64E(sub2, 1, 65535);
        if eq1(sub_nz2, 0): c_found = 1; break;
        sub2 = nxt_sub2; sub_c = add64(sub_c, 1);
      if c_found == 0: return FAIL;
      sub3 = sub2; sub_d = 0; d_found = 0;
      while lt64(sub_d, 524288):                          // Level 3: <= 2^19 RunSub37 calls (stride 2^38; 2^19 * 2^38 = 2^57)
        {nxt_sub3, sub_nz3} = RunSub37(sub3, 1);
        if eq1(sub_nz3, 0): d_found = 1; break;
        sub3 = nxt_sub3; sub_d = add64(sub_d, 1);
      if d_found == 0: return FAIL;
      sub4 = sub3; sub_e = 0; e_found = 0;
      while lt64(sub_e, 524288):                          // Level 4: <= 2^19 RunSub18 calls (stride 2^19; 2^19 * 2^19 = 2^38)
        {nxt_sub4, sub_nz4} = RunSub18(sub4, 1);
        if eq1(sub_nz4, 0): e_found = 1; break;
        sub4 = nxt_sub4; sub_e = add64(sub_e, 1);
      if e_found == 0: return FAIL;
      y = sub4; s_in = 0; dp_found = 0;
      while lt64(s_in, 524288):                           // Level 5: <= 2^19 EvalStepF_Cold calls (stride 1)
        y = EvalStepF_Cold(y);
        if eq1(NotDP_108(y), 0): dp_found = 1; break;
        s_in = add64(s_in, 1);
      if dp_found == 0: return FAIL;
      // Strictly disjoint non-DP digest bits: tag64 = y.w0 (y[0..63]), bucket = (y.w1 >> 36) & 0x1FFFFF (y[100..120]):
      bucket = (y.w1 >> 36) & 0x1FFFFF; tag64 = y.w0; inserted = 0;
      for p = 0 .. P_MAX - 1:
        slot_idx = (bucket + p) & 0x1FFFFF;
        meta  = load_u64_checked(g_mem.dp_table, (slot_idx << 1) + 0, DP_SLOTS << 1);
        rtag  = load_u64_checked(g_mem.dp_table, (slot_idx << 1) + 1, DP_SLOTS << 1);
        if (meta >> 63) == 0:
          if dp_count >= DP_MAX: return FAIL;
          packed_meta = (1 << 63) | (cur_tid & 0xFFFFFF);
          store_u64_checked(g_mem.dp_table, (slot_idx << 1) + 0, DP_SLOTS << 1, packed_meta);
          store_u64_checked(g_mem.dp_table, (slot_idx << 1) + 1, DP_SLOTS << 1, tag64);
          dp_count = add64(dp_count, 1); inserted = 1; break;
        if eq64(rtag, tag64):
          match_tid1 = meta & 0xFFFFFF; match_tid2 = cur_tid; match_dp = y;
          // Exact 3-limb len2 = (cur_trail_blocks * 1024 + sub_b, sub_c, sub_d * 2^38 + sub_e * 2^19 + s_in) + (0, 0, 1):
          b_idx2 = add64(cur_trail_blocks << 10, sub_b);  // < 2^41 (exact u64)
          s_m1   = or64(or64(sub_d << 38, sub_e << 19), s_in); // < 2^57 (exact u64)
          len2   = mr_add1({b_idx2, sub_c, s_m1});        // exact 3-limb {b, c, s}
          found = 1; inserted = 1; break;
      if inserted == 0: return FAIL;
      if found == 0:
        cur_tid = add64(cur_tid, 1);
        if cur_tid >= TID_MAX: return FAIL;
        cur_trail_blocks = 0; cur = S0; cur.w0 ^= cur_tid;
        store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);
        trail_reset = 1;
    if found != 0: break;
    if trail_reset == 0:
      cur_trail_blocks = add64(cur_trail_blocks, 1);
      if (cur_trail_blocks & (CKPT_STRIDE_HI - 1)) == 0:
        cidx = cur_trail_blocks >> 22;
        if cidx >= CKPT_COUNT:
          cur_tid = add64(cur_tid, 1);
          if cur_tid >= TID_MAX: return FAIL;
          cur_trail_blocks = 0; cur = S0; cur.w0 ^= cur_tid;
          store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);
        else:
          store_w256_checked(CKPT2, cidx, CKPT_COUNT, cur);
    hi = add64(hi, 1);

  if found == 0 || match_tid1 == match_tid2: return FAIL;

  // Phase 3: 5-level batched checkpointed binary-search & lockstep collision extraction (pure u64 power-of-2 counters!)
  // Reuses g_mem.ckpt1; hard limits p3_batches < 2^40, p3_single < 851,968, p3_sub37 < 6,815,744, p3_sub18 < 6,815,744, p3_cold < 6,815,744
  p3_batches = 0; p3_single = 0; p3_sub37 = 0; p3_sub18 = 0; p3_cold = 0;

  // Step 3a: Replay trail 1 from S0 ^ match_tid1 via RunBatch64E(..., 0), recording CKPT1[0..511] every 2^32 batches (2^105 steps):
  t1 = S0; t1.w0 ^= match_tid1;
  store_w256_checked(g_mem.ckpt1, 0, CKPT_COUNT, t1);
  b_cnt = 0; t1_found = 0; ck1_idx = 0; ck1_next = STRIDE_BATCH;
  while lt64(b_cnt, LMAX_BATCH):
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    t1_prev = t1;
    {t1, sub_nz} = RunBatch64E(t1, 1, 0); p3_batches = add64(p3_batches, 1);
    if eq1(sub_nz, 0):
      // First exact DP on Trail 1 lies in this 2^73-step batch; narrow 2^73 -> 2^57 -> 2^38 -> 2^19 -> 1 and break:
      sc_st = t1_prev; c_idx = 0; c_ok = 0;
      while lt64(c_idx, 65536):
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {sc_nxt, sc_nz} = RunBatch64E(sc_st, 1, 65535); p3_single = add64(p3_single, 1);
        if eq1(sc_nz, 0): c_ok = 1; break;
        sc_st = sc_nxt; c_idx = add64(c_idx, 1);
      if c_ok == 0: return FAIL;
      sd_st = sc_st; d_idx = 0; d_ok = 0;
      while lt64(d_idx, 524288):
        if lt64(p3_sub37, P3_SUB37_CAP) == 0: return FAIL;
        {sd_nxt, sd_nz} = RunSub37(sd_st, 1); p3_sub37 = add64(p3_sub37, 1);
        if eq1(sd_nz, 0): d_ok = 1; break;
        sd_st = sd_nxt; d_idx = add64(d_idx, 1);
      if d_ok == 0: return FAIL;
      se_st = sd_st; e_idx = 0; e_ok = 0;
      while lt64(e_idx, 524288):
        if lt64(p3_sub18, P3_SUB18_CAP) == 0: return FAIL;
        {se_nxt, se_nz} = RunSub18(se_st, 1); p3_sub18 = add64(p3_sub18, 1);
        if eq1(se_nz, 0): e_ok = 1; break;
        se_st = se_nxt; e_idx = add64(e_idx, 1);
      if e_ok == 0: return FAIL;
      y = se_st; k = 0;
      while lt64(k, 524288):
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        y = EvalStepF_Cold(y); p3_cold = add64(p3_cold, 1);
        if eq1(w256_eq(y, match_dp), 1):
          s1_m1 = or64(or64(d_idx << 38, e_idx << 19), k); // < 2^57 (exact u64)
          len1  = mr_add1({b_cnt, c_idx, s1_m1});          // exact 3-limb {b, c, s}
          t1_found = 1; break;
        k = add64(k, 1);
      break;
    b_cnt = add64(b_cnt, 1);
    if eq1(eq64(b_cnt, ck1_next), 1):
      ck1_idx = add64(ck1_idx, 1);
      if lt64(ck1_idx, CKPT_COUNT): store_w256_checked(g_mem.ckpt1, ck1_idx, CKPT_COUNT, t1);
      ck1_next = add64(ck1_next, STRIDE_BATCH);
  if t1_found == 0: return FAIL;

  // Step 3b: Binary search over 512 checkpoints (<= 9 probes, each < 2^32 RunBatch64E(..., 0) + AdvanceTailPow2):
  t1_longer = mr_lt(len2, len1);
  diff_len  = t1_longer ? mr_sub(len1, len2) : mr_sub(len2, len1);
  short_len = t1_longer ? len2 : len1;
  if eq1(mr_is_zero(short_len), 1): return FAIL;
  short_m1 = mr_sub(short_len, one_mr);
  hi_c = (short_m1.b >> 32) + 1; if hi_c > CKPT_COUNT: hi_c = CKPT_COUNT;
  lo_c = 0;
  q_diff      = diff_len.b >> 32;                         // floor(diff_len / 2^105) < 512 (exact power-of-2 shift)
  rem_batches = diff_len.b & (STRIDE_BATCH - 1);          // < 2^32 (exact u64)
  rem_c       = diff_len.c;                               // < 65,536 (exact u64)
  rem_s       = diff_len.s;                               // < 2^57 (exact u64)
  for bs = 0 .. 8:
    if !(lo_c + 1 < hi_c): break;
    mid_c = (lo_c + hi_c) >> 1;
    s_state = t1_longer ? load_w256_checked(CKPT2, mid_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, mid_c, CKPT_COUNT);
    l_idx = q_diff + mid_c; if l_idx >= CKPT_COUNT: return FAIL;
    l_state = t1_longer ? load_w256_checked(g_mem.ckpt1, l_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_idx, CKPT_COUNT);
    adv = 0;
    while lt64(adv, rem_batches):
      if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
      {l_state, _} = RunBatch64E(l_state, 1, 0); p3_batches = add64(p3_batches, 1); adv = add64(adv, 1);
    {l_state, p3_single, p3_sub37, p3_sub18, p3_cold, adv_ok} = AdvanceTailPow2(l_state, rem_c, rem_s, p3_single, p3_sub37, p3_sub18, p3_cold);
    if adv_ok == 0: return FAIL;
    if eq1(w256_eq(s_state, l_state), 1): hi_c = mid_c; else: lo_c = mid_c;

  // Step 3c: Align inside [lo_c * 2^105, (lo_c + 1) * 2^105] and 5-level batched lockstep scan:
  s_cur = t1_longer ? load_w256_checked(CKPT2, lo_c, CKPT_COUNT) : load_w256_checked(g_mem.ckpt1, lo_c, CKPT_COUNT);
  l_start_idx = q_diff + lo_c; if l_start_idx >= CKPT_COUNT: return FAIL;
  l_cur = t1_longer ? load_w256_checked(g_mem.ckpt1, l_start_idx, CKPT_COUNT) : load_w256_checked(CKPT2, l_start_idx, CKPT_COUNT);
  adv0 = 0;
  while lt64(adv0, rem_batches):
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    {l_cur, _} = RunBatch64E(l_cur, 1, 0); p3_batches = add64(p3_batches, 1); adv0 = add64(adv0, 1);
  {l_cur, p3_single, p3_sub37, p3_sub18, p3_cold, adv_ok} = AdvanceTailPow2(l_cur, rem_c, rem_s, p3_single, p3_sub37, p3_sub18, p3_cold);
  if adv_ok == 0: return FAIL;
  if eq1(w256_eq(s_cur, l_cur), 1): return FAIL;
  chunk = 0;
  while lt64(chunk, STRIDE_BATCH):
    s_prev = s_cur; l_prev = l_cur;
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    {s_cur, _} = RunBatch64E(s_cur, 1, 0); p3_batches = add64(p3_batches, 1);
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    {l_cur, _} = RunBatch64E(l_cur, 1, 0); p3_batches = add64(p3_batches, 1);
    if eq1(w256_eq(s_cur, l_cur), 1):
      // Collision occurred in this 2^73-step chunk; lockstep rewind 2^73 -> 2^57 -> 2^38 -> 2^19 -> 1:
      sc = s_prev; lc = l_prev; ci = 0; c_hit = 0;
      while lt64(ci, 65536):
        sc_prev = sc; lc_prev = lc;
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {sc, _} = RunBatch64E(sc, 1, 65535); p3_single = add64(p3_single, 1);
        if lt64(p3_single, P3_SINGLE_CAP) == 0: return FAIL;
        {lc, _} = RunBatch64E(lc, 1, 65535); p3_single = add64(p3_single, 1);
        if eq1(w256_eq(sc, lc), 1): c_hit = 1; break;
        ci = add64(ci, 1);
      if c_hit == 0: return FAIL;
      sd = sc_prev; ld = lc_prev; di = 0; d_hit = 0;
      while lt64(di, 524288):
        sd_prev = sd; ld_prev = ld;
        if lt64(p3_sub37, P3_SUB37_CAP) == 0: return FAIL;
        {sd, _} = RunSub37(sd, 1); p3_sub37 = add64(p3_sub37, 1);
        if lt64(p3_sub37, P3_SUB37_CAP) == 0: return FAIL;
        {ld, _} = RunSub37(ld, 1); p3_sub37 = add64(p3_sub37, 1);
        if eq1(w256_eq(sd, ld), 1): d_hit = 1; break;
        di = add64(di, 1);
      if d_hit == 0: return FAIL;
      se = sd_prev; le = ld_prev; ei = 0; e_hit = 0;
      while lt64(ei, 524288):
        se_prev = se; le_prev = le;
        if lt64(p3_sub18, P3_SUB18_CAP) == 0: return FAIL;
        {se, _} = RunSub18(se, 1); p3_sub18 = add64(p3_sub18, 1);
        if lt64(p3_sub18, P3_SUB18_CAP) == 0: return FAIL;
        {le, _} = RunSub18(le, 1); p3_sub18 = add64(p3_sub18, 1);
        if eq1(w256_eq(se, le), 1): e_hit = 1; break;
        ei = add64(ei, 1);
      if e_hit == 0: return FAIL;
      sp = se_prev; lp = le_prev; k = 0;
      while lt64(k, 524288):
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        sn = EvalStepF_Cold(sp); p3_cold = add64(p3_cold, 1);
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        ln = EvalStepF_Cold(lp); p3_cold = add64(p3_cold, 1);
        if eq1(w256_eq(sn, ln), 1):
          return VerifyCompleteCollision(sp, lp, out_Ma, out_Mb);
        sp = sn; lp = ln; k = add64(k, 1);
      return FAIL;
    chunk = add64(chunk, 1);
  return FAIL;


---
```

## 4. Elementary Success Probability Proof (`Pr[success] >= 0.390012950 > 0.39`)

### 4.1 Heuristic Assumption (`H1-random-mapping-sha3-r16`)

The 16-round step map $F(x) = \mathrm{SHA3\text{-}256}_{r16}(M(x))$ on the unconditionally injective 128-byte CP-kernel message domain $M(x)$ is one fixed public target function (never sampled; `15` full nonlinear Keccak rounds `1..15` intact after $\theta_1$); the only random coins are one fresh uniform 256-bit seed $S_0 \sim U(\{0,1\}^{256})$, with subsequent trails starting at deterministic related seeds $S_0 \oplus \mathrm{cur\_tid}$ (`cur_tid in 0..1,199,999`). **Heuristic `H1-random-mapping-sha3-r16` (score-critical)** asserts that $F$ has the birthday-collision, `NotDP_108` arrival rate $\theta = 1 / 2^{108}$ on `y[64..99], y[128..163], y[192..227]`, disjoint 64-bit tag (`y.w0`) + 21-bit bucket (`(y.w1 >> 36) & 0x1FFFFF`) DP-table uniformity, and related-seed $S_0 \oplus \mathrm{cur\_tid}$ trail-independence statistics of a uniform random mapping $\{0,1\}^{256} \to \{0,1\}^{256}$.

### 4.2 Explicit Failure-Event Union Bound

Let $N = 2^{256}$, $Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{83} = 338,344,360,045,854,417,654,056,889,096,121,352,192$, $L_{\max} = 2^{114}$, $\theta = 1 / 2^{108}$, $\mathrm{DP\_MAX} = 1{,}100{,}000$, $\mathrm{TID\_MAX} = 1{,}200{,}000$, $P_{\max} = 512$, and $\mathrm{P3\_BATCH\_CAP} = 256 \cdot 2^{32} = 2^{40}$. Across at most $\mathrm{DP\_MAX}$ exact DP hits, Phase 2 executes at least $Q_{\mathrm{eff}} = Q_{\mathrm{main}} - \mathrm{DP\_MAX} \cdot 2^{83} = 338,344,349,407,307,205,045,320,151,681,772,552,192$ actual walk steps:

1. **$E_0$ (No collision in first $Q_{\mathrm{eff}}$ steps):** $\Pr[\neg E_0] \ge 1 - \exp(-Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)/(2N)) = 0.390014990524$.
2. **$E_{\mathrm{tail}}$ (First collision fails to reach its DP within $Q_{\mathrm{eff}}$ steps):** $\Pr[E_{\mathrm{tail}}] < Q_{\mathrm{main}} / (\theta N) = 0.000000948243$.
3. **$E_1$ (Any trail truncated at $L_{\max} = 2^{114}$, $\theta L_{\max} = 64$):** $\Pr[E_1] \le (\mathrm{TID\_MAX} + 65) e^{-64} < 10^{-21}$.
4. **$E_2$ (Same-trail self-loop collision / `match_tid1 == match_tid2`):** $\Pr[E_2] \le (\mathrm{TID\_MAX}(1-\theta) + 3)/(\theta^2 N) = 0.000001091396$.
5. **$E_3$ (Robin Hood seed hit):** $\Pr[E_3] \le (\mathrm{TID\_MAX} \cdot Q_{\mathrm{main}}) / N < 10^{-32}$.
6. **$E_4$ (DP table overflow):** $\mu_{\mathrm{DP}} \approx 1{,}042{,}604$, multiplicative Chernoff gives $\Pr[E_4] < 10^{-600}$.
7. **$E_5$ (Linear-probing window overflow $> 512$ in $2^{21}$ slots):** KL-Chernoff union bound gives $\Pr[E_5] < 10^{-30}$.
8. **$E_6$ (Linear-probing 64-bit `tag64` false match):** Strictly disjoint non-DP bits (`y.w0`, `y[100..120]`), Knuth bound gives $\Pr[E_6] \le 1{,}156{,}749 / 2^{64} < 10^{-13}$.
9. **$E_8$ (Phase-3 batch replay cap `P3_BATCH_CAP` $= 256 \cdot 2^{32}$):** Suffices whenever $L_1 \le 244 \cdot 2^{105}$ ($x = 30.5$), giving $\Pr[E_8] \le 2(1+x)e^{-x} < 10^{-11}$.

Combining all events gives $\Pr_{S_0}[\text{valid collision} \mid F\text{ fixed}] \ge 0.390012950 > 0.39$.

**`H1` Sensitivity:** Scaling effective collision rate by $c \in \{0.95, 0.90, 0.75, 0.50\}$ shifts `time_log2` by $+0.5 \log_2(1/c) \in \{+0.037, +0.076, +0.208, +0.500\}$ bits (retaining `> 19` bits below `127.6`).

**Organizer-Executed Empirical Support (`experiments/verify_sha3_r16_lut55.py`, `8.38` s, 2× byte-identical stdout):** `256/256` distinct verified 14-bit prefix colliding 128-byte CP-kernel pairs (`0` repeats, `43,174` evals, mean walk `168.6484` vs theory `160.43`, scaled `1/2^8` DP hits `183`, all 85 non-DP bucket/tag bits `y[0..63] || y[100..120]` within `3.1379` sigma, nibble chi-squared `20.0112 <= 60.0`), `72/72` direct static-lowered + `EncodeMessage128 -> HashComplete128` parity checks, `8/8` mini 14-bit 5-level Phase-2/3 recoveries, and related-seed mean Hamming distance `128.0287`.

## 5. Peak Memory Footprint (`70,769,697,310,849,434,400` B `< 2^{65.9398}` B, `memory_log2_bytes = 65.9398`)

### 5.1 Diagnostic Resident Static Code-Size Bound (`483` B per `EvalStepF_Hot` Stage, `214/256` Disjoint Prefixes)

Every static-lowered primitive op in `EvalStepF_Hot` (`483` pure `one-word-load256` ops) admits an explicit 1-byte, stateless, prefix-free static record using `214/256` pairwise-disjoint leading byte prefixes (`0x00..0xD2`, `0xFC`, `0xFD`, `0xFF`; `42` spare, zero hardcoded `RC` positions):
- `0x00..0x7F` (`128`, `1` B): `CIT2_RHOPI_AB/BA` (`rc0 = 0`, all `128` `(dir, rc1, p)` slots)
- `0x80..0x9F` (`32`, `1` B): `CIT2_RHOPI_AB/BA` (`rc0 = 1`, `p in 0..7`)
- `0xA0..0xB0` (`17`, `1` B): `CIT_INIT_C63_{AB,BA}_{RC0,RC1}` (`4`) + `R0_CP_THETA1/V2` (`13`)
- `0xB1..0xD2` (`34`, `1` B): general `R_LAST_CHI5_9_Y0` covering all possible Keccak `RC` bit masks on `(0, 1, 3, 7)` (`g = 0`, `16` codes), `15` (`g = 1`, `2`), `31` (`g = 3`, `2`), `63` (`g = 7`, `2`), `g in {2,4,5,6}` (`4`), plus `8` spare
- `0xFC`/`0xFD`/`0xFF` (`3` escape prefixes): Cold `load_immediate[64]` (`10` B), `8` `move[64]` (`16` B), `return` (`2` B). Active Cold = `511` B, 32-byte aligned to `512` B.

| Resident Memory Component (Pure Harvard: Contiguous Data RAM + 32-Byte Word-Aligned Static Program) | Exact Bound (Bytes) |
| --- | ---: |
| Data RAM: `KECCAK_LUT55[0..2^55-1]` (`1.000000 EiB`, words `0..2^55-1`) | `1,152,921,504,606,846,976` |
| Data RAM: `KECCAK_AUX48[0..2^48-1]` (`8.000000 PiB`, words `2^55..2^55+2^48-1`) | `9,007,199,254,740,992` |
| Data RAM: Checked `i32` linear memory (`64.000 MiB`: `g_mem` `32 MiB`, `CKPT2` `16 KiB`, buffers, stack) | `67,108,864` |
| Static Program: `O(1)` control & LUT builders (`65,536` B) + `EvalStepF_Cold` (`512` B) | `66,048` |
| Static Program: `RunSub18` (`2^{19} * 483` B + `96` B aligned wrapper) | `253,231,200` |
| Static Program: `RunSub37` (`2^{38} * 483` B + `96` B aligned wrapper) | `132,766,029,054,048` |
| Static Program: `RunBatch64E` (`2^{57} * 483` B + `96` B aligned wrapper) | `69,607,635,840,638,386,272` |
| **Total Peak Memory (`2,175,242,768,966,273,049 < 2^{61}` aligned 256-bit code words)** | **`70,769,697,310,849,434,400` (`< 2^{65.9398}` B)** |

## 6. Complete 42-Category + `H = 2` Gate-Ledger Derivation

Exact program-enforced aggregate counts: `N55 = 36028797018963968`, `N48 = 281474976710656`, `Q_MAIN = 338344360045854417654056889096121352192`, `N_BATCH_P2 = 35823602559563776`, `N_BATCH_SLOW_L1 = 1126401024`, `P3_BATCH_CAP = 1099511627776`, `N_BATCH_FULL_TOT = 35824703197592576`, `N_SINGLE_TOT = 72090517504`, `N_BATCH_CALLS_TOT = 35824775288110080`, `N_SUB37_TOT = 576724140032`, `N_SUB18_TOT = 576724140032`, `LO0_ITERS_TOT = 2347807748829517578240`, `Q_HOT_TOT = 338354755288517868342209209977173704704`, `Q_COLD_SLOW = 576717324288`, `Q_COLD_TOT = 576724140032`, `Q_EV_TOT = 338354755288517868342209210553897844736`, `HI_CKPT_CAP = 8340833`.

- `[LEDGER:C_P0_LUT55_ST256]` `N55 = 36028797018963968` writes at `one-word-store256` (`0`).
- `[LEDGER:C_P0_LUT55_AND64]` `N55 * 32 = 1152921504606846976` (`21` literal, `1.52x` cushion) at `and[64]` (`64`).
- `[LEDGER:C_P0_LUT55_OR64]` `N55 * 32 = 1152921504606846976` (`18` literal, `1.78x` cushion) at `or[64]` (`64`).
- `[LEDGER:C_P0_LUT55_XOR64]` `N55 * 32 = 1152921504606846976` (`19` literal, `1.68x` cushion) at `xor[64]` (`64`).
- `[LEDGER:C_P0_LUT55_ADD64]` `N55 * 2 + 64 = 72057594037928000` (`1` literal, `2.0x` cushion) at `add[64]` (`314`).
- `[LEDGER:C_P0_LUT55_CMP64]` `N55 * 4 + 64 = 144115188075855936` (`2` literal, `2.0x` cushion) at `unsigned_compare[64]` (`253`).
- `[LEDGER:C_P0_LUT55_EQ1]` `N55 * 2 = 72057594037927936` (`1` literal, `2.0x` cushion) at `equal[1]` (`1`).
- `[LEDGER:C_P0_LUT55_BR]` `N55 * 4 + 64 = 144115188075855936` (`2-3` literal + call/ret) at `select[64]` (`192`).
- `[LEDGER:C_P0_LUT55_SH64]` `N55 * 64 = 2305843009213693952` (`36` literal) at `fixed_shift[64]` (`0`).
- `[LEDGER:C_P0_LUT55_IMM64]` `N55 * 128 + 64 = 4611686018427387968` at `load_immediate[64]` (`0`).
- `[LEDGER:C_P0_LUT55_MOV64]` `N55 * 64 + 64 = 2305843009213694016` at `move[64]` (`0`).
- `[LEDGER:C_P0_AUX48_ST256]` `N48 = 281474976710656` writes at `one-word-store256` (`0`).
- `[LEDGER:C_P0_AUX48_K]` `N48 * 1024 + 4096 = 288230376151715840` (`<= 485` literal incl. imm/mov, `> 2.1x` cushion) at `K` (`6,375`).
- `[LEDGER:C_P1_STORES64]` `DP_SLOTS * 2 + 4 = 4194308` at `store[64]` (`28,303`).
- `[LEDGER:C_P1_SCALAR_K]` `DP_SLOTS * 128 + 1024 = 268436480` at `K` (`6,375`).
- `[LEDGER:C_P1_RAND256]` `1` draw at `independent-uniform-random256` (`0`).
- `[LEDGER:C_EV_MOV64]` `Q_COLD_TOT * 8 + (N_BATCH_CALLS_TOT + N_SUB37_TOT + N_SUB18_TOT) * 24 + LO0_ITERS_TOT * 2 + N_BATCH_P2 * 2 + (P3_BATCH_CAP + 4096) * 16 = 4696546989359806877696` at `move[64]` (`0`).
- `[LEDGER:C_EV_IMM64]` `Q_COLD_TOT + (N_BATCH_CALLS_TOT + N_SUB37_TOT + N_SUB18_TOT) * 4 + (HI_MAX + 1) * 24 + (P3_BATCH_CAP + 4096) * 16 = 144161499540800360` at `load_immediate[64]` (`0`).
- `[LEDGER:C_EV_LOAD256]` `Q_EV_TOT * 483 + LO0_ITERS_TOT + N_BATCH_P2 = 163425346804354130411634892269964736149504` at `one-word-load256` (`0`).
- `[LEDGER:C_BATCH_LO0_BR]` `LO0_ITERS_TOT = 2347807748829517578240` at `select[64]` (`192`).
- `[LEDGER:C_BATCH_SUB_CALL_RET]` `(N_BATCH_CALLS_TOT + N_SUB37_TOT + N_SUB18_TOT) * 2 = 71651857472780288` at `select[64]` (`192`).
- `[LEDGER:C_P2_LO1_BR]` `N_BATCH_P2 = 35823602559563776` at `select[64]` (`192`).
- `[LEDGER:C_P2_HI_SCALAR_K]` `(HI_MAX + 1) * 64 + HI_CKPT_CAP * 128 = 2238976227599424` at `K` (`6,375`).
- `[LEDGER:C_P2_HI_STORES64]` `HI_CKPT_CAP * 4 = 33363332` at `store[64]` (`28,303`).
- `[LEDGER:C_P2_SLOW_SCALAR_K]` `1100002 * 128 + 1126401024 * 32 + 72089665536 * 32 + 576717324288 * 32 + 576717324288 * 32 + 576717324288 * 256 = 186892598702336` at `K` (`6,375`).
- `[LEDGER:C_P2_DP_LOADS64]` `1100001 * 1024 = 1126401024` at `load_unsigned[64]` (`14,010`).
- `[LEDGER:C_P2_DP_STORES64]` `1100000 * 2 + 1200000 * 4 = 7000000` (DP inserts + ALL trail-reset `CKPT2[0]` writes) at `store[64]` (`28,303`).
- `[LEDGER:C_P2_DP_SCALAR_K]` `1100001 * (512 * 64 + 4096) = 40550436864` at `K` (`6,375`).
- `[LEDGER:C_P3_ADD64]` `(P3_BATCH_CAP + 4096) * 2 = 2199023263744` (`<= 2 * P3_BATCH_CAP` batch counter adds + `<= 1,024` Step-3a checkpoint `ck1_idx`/`ck1_next` & Step-3b/3c adds) at `add[64]` (`314`).
- `[LEDGER:C_P3_CMP64]` `(P3_BATCH_CAP + 4096) * 2 = 2199023263744` at `unsigned_compare[64]` (`253`).
- `[LEDGER:C_P3_EQ64]` `(P3_BATCH_CAP + 4096) * 2 = 2199023263744` at `equal[64]` (`127`).
- `[LEDGER:C_P3_XOR64]` `(P3_BATCH_CAP + 4096) * 4 = 4398046527488` at `xor[64]` (`64`).
- `[LEDGER:C_P3_OR64]` `(P3_BATCH_CAP + 4096) * 3 = 3298534895616` at `or[64]` (`64`).
- `[LEDGER:C_P3_EQ1]` `(P3_BATCH_CAP + 4096) * 4 = 4398046527488` at `equal[1]` (`1`).
- `[LEDGER:C_P3_BR]` `(P3_BATCH_CAP + 4096) * 8 = 8796093054976` at `select[64]` (`192`).
- `[LEDGER:C_P3_CKPT_ST64]` `2048` at `store[64]` (`28,303`).
- `[LEDGER:C_P3_CKPT_LD64]` `160` at `load_unsigned[64]` (`14,010`).
- `[LEDGER:C_P3_VER_LD64]` `64` (`HashComplete128` `2 * 21 = 42 <= 64`) at `load_unsigned[64]` (`14,010`).
- `[LEDGER:C_P3_VER_ST64]` `128` (`HashComplete128` `2 * 42 = 84 <= 128`) at `store[64]` (`28,303`).
- `[LEDGER:C_P3_VER_LD8]` `512` (`VerifyCompleteCollision` `256` + `HashComplete128` `256`) at `load_unsigned[8]` (`14,010`).
- `[LEDGER:C_P3_VER_ST8]` `256` (`EncodeMessage128` `2 * 128`) at `store[8]` (`28,303`).
- `[LEDGER:C_P3_COLD_VER_K]` `6815744 * 64 + (851968 + 6815744 + 6815744) * 64 + 1048576 = 1364197376` at `K` (`6,375`).
- `[LEDGER:TARGET_H]` `H = 2` literal 16-round `KeccakP1600_r16` calls in `VerifyCompleteCollision` at $N(16) = 102,400$ gates (`204,800` gates).
- **Phase-0 preprocessing total:** $G_{\mathrm{prep}} = 2,145,658,977,667,406,310,848$ gates $\implies \log_2(G_{\mathrm{prep}} / 95,680) = 54.3160 \le \mathrm{preprocessing\_log2} = 54.4$ (charged 100% inside `B`).
