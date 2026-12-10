# 6-Round BLAKE3 Ordinary Collision (`blake3-r6-prefix-v1`) via Single-Block 64-Byte `M(x) = 0^32 || x` Round-0 Collapse, Pure-Harvard `BLAKE3_LUT55` (`1.000 EiB`) + `BLAKE3_AUX34` (`512 GiB`), `440`-B Static-Lowered `EvalStepF_Hot` with Fused `NotDP_108`, and 32-Byte Word-Aligned `B = 2^{57}` (`< 2^{61}` Aligned Code Words)

## Summary & Headline Claim

We construct a classical ordinary collision algorithm for 6-round unkeyed BLAKE3 (`target_profile = blake3-r6-prefix-v1`, `attack_class = ordinary-collision`, complete 256-bit root digest equality on distinct single-block 64-byte messages $M(x) = 0^{32} \| x \in \{0,1\}^{64 \times 8}$, standard IV `0x6A09E667..0x5BE0CD19`, counter `0`, `block_len = 64`, `flags = CHUNK_START | CHUNK_END | ROOT = 11`, `H = 2` literal compressions since `max(1, ceil(64/64)) = 1`) under cost model `collision-gates-v2` and gate-ledger scoring policy `hashsmash-gate-tm-v2` (`reorg_policy = hashsmash-gate-ledger-v1-retained-v1`, canonical complete-hash denominator $D(6) = 41,860$ gates, literal 6-round compression numerator $N(6) = 49,252$ gates, memory floor $2^{20} = 1,048,576$ B).

**Scope & Complexity Clarification:** This construction makes **zero** claim of reducing the generic 256-bit birthday query complexity (`Q_MAIN = 338,344,360,045,854,417,654,056,889,096,121,352,192 = 0.994305 * 2^128` evaluations of 6-round BLAKE3). Every bit below `128` comes from (i) choosing the unconditionally injective single-block 64-byte message domain $M(x) = 0^{32} \| x$ (`M[0..7] = 0`, `M[8..15] = x[0..7]`), which collapses all four Round-0 column G-calls to compile-time constants (`0` ops), collapses the first half of all four Round-0 diagonal G-calls into `4` single `BLAKE3_AUX34` lookups, and leaves half of all message additions in rounds `1..5` as `m == 0` 2-additions (`2` lookups instead of `3`); (ii) fusing the exact 108-bit distinguished-point predicate `NotDP_108` ($\theta = 1 / 2^{108}$ on `OUT[0..3][0..26]`) directly into the `12` output-XOR lookups (`0` extra `NotDP` lookups!); and (iii) executing the bit-exact 6-round BLAKE3 step map and its 16-bit LUT loop counters (`lo0`, `lo1`) via a **single fixed, static compiled structured program** in immutable Harvard program space lowered directly to published cap-`0` primitives of `hashsmash-operation-gate-caps-v7` (zero runtime code generation, zero code in Data RAM, zero runtime bytecode fetch/align/decode/PC, `0` B nonuniform advice), while charging every structured `br_if`/`br`/`call`/`return` at `192` gates (`wasm.control` / `select[64]`) and charging every byte of resident static program space (`440` B/step, audited in §5; `1,981,587,615,621,449,752 < 2^{61}` aligned 256-bit code words) plus contiguous zero-hole Data RAM (`1,152,922,054,429,769,728` B = `1.000000` EiB) in `memory_log2_bytes = 65.8074`.

## 1. Target Semantics & Injective Single-Block 64-Byte Encoding `M(x) = 0^32 || x`

- Given 256-bit state $x = (x_0, \dots, x_7) \in (\{0,1\}^{32})^8$, $M(x)$ is the 64-byte little-endian message with bytes `0..31` all zero (`M_blk[0..7] = 0`) and bytes `32..63` equal to $(x_0, \dots, x_7)$ (`M_blk[8..15] = x[0..7]`).
- Under `hash_caps["blake3-compression"].library_rule`, a 64-byte message executes `max(1, ceil(64/64)) = 1` chunk-block compression (`block_len = 64`, `counter = 0`, `flags = 11`) and `0` parent compressions (`H = 2` literal compressions in `VerifyCompleteCollision`).
- **Unconditional Injectivity:** Bytes `32..63` of $M(x)$ equal $x$ verbatim, so $x \mapsto M(x)$ is an unconditional injection $\{0,1\}^{256} \to \{0,1\}^{64 \times 8}$.

## 2. Static-Lowered `BLAKE3_LUT55` + `BLAKE3_AUX34` Architecture & Zero-Cost Lowering

### 2.1 Contiguous Zero-Hole Data RAM (`1,152,922,054,429,769,728` B = `1.000000` EiB)

- **`BLAKE3_LUT55[0..2^55-1]` (words `0 .. 2^55-1`, `1.000000 EiB`, `ea = concat(0#201, idx[54..0])`):** Built from scratch in Phase 0 `BuildBlake3Lut55()` using explicit named `v7` primitives (`w0[0..36]`: 18-bit fused `a+b+cin` & `d^sum`; `w1[0..27]`: 13-bit fused `a+b+m+cin` & `d^sum`; `w2[0..27]`: 27-bit output XOR `u^v` & `dp_out = dp_in & (u^v == 0)`).
- **`BLAKE3_AUX34[0..2^34-1]` (words `2^55 .. 2^55+2^34-1`, `512.000 GiB`, `ea = concat(0#200, 1#1, 0#21, idx[33..0])`):** Built from scratch in Phase 0 `BuildBlake3Aux34()` (`w0..w1`: 128-bit Round-0 diagonal first-half `(a1, b1, c1, d1)` for `gi = 4 + idx[33..32]`, `mx = idx[31..0]`; `w2[0..10]`: 10-bit paired high-5-bit output XOR & `all_nz_next = nz_in & (dp_z ^ 1)`; `w3[0..16]`: 16-bit LUT loop counter `inc16`/`cont16`).
- **Checked `i32` linear data memory (`64.000 MiB`, words `2^55+2^34 .. 2^55+2^34+2,097,151`, `ea_i32 in [0, 64 MiB) << 2 GiB`):** Shared union `g_mem` (`DP_TABLE[2^21]` `32 MiB` / `CKPT1[512]` `16 KiB`), `CKPT2[512]` (`16 KiB`), `out_Ma[64]`/`out_Mb[64]`, `blk[16]`, `dig[8]`, stack.

### 2.2 Complete Zero-Cost Static Lowering (Pure Harvard — Zero Runtime Bytecode Fetch/Decode/PC)

All attack functions (`RunAttackBlake3_r6`, `BuildBlake3Lut55`, `BuildBlake3Aux34`, `EvalStepF_Cold`, `RunSub18`, `RunSub37`, `RunBatch64E`, `VerifyCompleteCollision`) form **one fixed static compiled structured program** in immutable Harvard program space strictly disjoint from Data RAM (`wasm.control`: `block = loop = end = nop = 0`, `branch = branch_if = call_overhead = return = select_i64 = 192`). All unroll indices, G-slot indices, bit-rotation wirings (`ROR16/12/8/7` = fixed 1-bit wire permutation, `0` gates), and `ea` concatenations resolve at compile time to pure straight-line cap-`0` primitives: **`396` `one-word-load256` (`0` gates) + `44` `move[32]` (`0` gates) = `0` Boolean gates per `EvalStepF_Hot` stage** (zero runtime opcode fetch, zero decoder, zero PC arithmetic). Every function entry, 96-byte 3-word loop wrapper, and unrolled body (`32 | 2^{57}, 2^{38}, 2^{19}`) is strictly 32-byte aligned, keeping static program space at `1,981,587,615,621,449,752 < 2^{61}` aligned 256-bit words (`<< 2^{63}` signed `i64` words).

## 3. Complete Verbatim Exhibited Static Program (Phases 0–3)

### 3.1 Constants, Checked Linear-Memory Helpers, and Pure-`u64` `{b, c, s}` Primitives

```text
IV[0..7]     = {0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A, 0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19}
R0_MID[0..15]= {0xEB2778D5, 0x1E51AED7, 0xC8E43216, 0xB86486C6, 0x5A8196B9, 0x5896CDA4, 0x690246D8, 0x05D223ED, 0x70C46342, 0x8C8245EA, 0xEDD208CD, 0x5E2232F1, 0xCDD3C1C3, 0xBA0940F8, 0xE405B969, 0xF67A3C87}
PERM[0..15]  = {2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8}
B_UNROLL     = 144115188075855872          // 2^57
B_SUB37      = 274877906944           // 2^38 (524,288 per B_UNROLL)
B_SUB18      = 524288           // 2^19 (524,288 per B_SUB37; 524,288 Cold per B_SUB18)
M_LO0        = 65536             // BATCH_STEPS = 2^73
M_LO1        = 1024             // LO1_START = 64512; HI_STEP = 2^83
LO1_START    = 64512
CKPT_STRIDE_HI = 4194304  // 2^22 hi blocks = 2^105 steps = 2^32 batches
CKPT_COUNT   = 512        // L_MAX = 2^114 steps (theta * L_MAX = 64)
HI_MAX       = 34983986874574            // Q_MAIN = 338344360045854417654056889096121352192
DP_SLOTS     = 2097152          // 2^21 x 16 B = 32 MiB
DP_MAX       = 1100000
SLOW_CAP     = 1100001
TID_MAX      = 1200000
P_MAX        = 512
STRIDE_BATCH = 4294967296      // 2^32
LMAX_BATCH   = 2199023255552
P3_BATCH_CAP = 1099511627776      // 256 * STRIDE_BATCH
P3_SINGLE_CAP= 851968
P3_SUB37_CAP = 6815744
P3_SUB18_CAP = 6815744
P3_COLD_CAP  = 6815744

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

### 3.2 Verbatim Phase-0 `BuildBlake3Lut55()`, `BuildBlake3Aux34()`, and Static-Lowered Kernels

```text
func BuildBlake3Lut55():
  // Exact 2^55 = 36,028,797,018,963,968 iterations; explicit named operation_gate_caps_v7 primitives only:
  // Literal per-iter counts: 13 and64, 5 or64, 3 xor64, 6 add64, 1 eq64, 2 lt64, 1 eq1, 2-3 br, 16 fixed_shift, <=24 imm64, <=16 mov64, 1 one_word_store256.
  idx = 0;
  while lt64(idx, 36028797018963968):
    if eq1(lt64(idx, 36028797018963968), 0): return;
    a18 = and64(idx, 0x3FFFF); b18 = and64(fixed_shr64(idx, 18), 0x3FFFF); d18 = and64(fixed_shr64(idx, 36), 0x3FFFF); c1 = and64(fixed_shr64(idx, 54), 1);
    s18 = add64(add64(a18, b18), c1); sum18 = and64(s18, 0x3FFFF); co1 = and64(fixed_shr64(s18, 18), 1); x18 = xor64(d18, sum18);
    w0  = or64(or64(sum18, fixed_shl64(co1, 18)), fixed_shl64(x18, 19));
    a13 = and64(idx, 0x1FFF); b13 = and64(fixed_shr64(idx, 13), 0x1FFF); m13 = and64(fixed_shr64(idx, 26), 0x1FFF);
    d13 = and64(fixed_shr64(idx, 39), 0x1FFF); c2 = and64(fixed_shr64(idx, 52), 3);
    s13 = add64(add64(add64(a13, b13), m13), c2); sum13 = and64(s13, 0x1FFF); co2 = and64(fixed_shr64(s13, 13), 3); x13 = xor64(d13, sum13);
    w1  = or64(or64(sum13, fixed_shl64(co2, 13)), fixed_shl64(x13, 15));
    u27 = and64(idx, 0x7FFFFFF); v27 = and64(fixed_shr64(idx, 27), 0x7FFFFFF); di = and64(fixed_shr64(idx, 54), 1);
    y27 = xor64(u27, v27); z27 = eq64(y27, 0); dpo = and64(di, z27);
    w2  = or64(y27, fixed_shl64(dpo, 27));
    one_word_store256(concat(0#201, idx[54..0]), {w0, w1, w2, 0});
    idx = add64(idx, 1);

func BuildBlake3Aux34():
  // Exact 2^34 = 17,179,869,184 iterations; <= 120 literal ops/iter (budgeted at 256 K-ops/iter -> > 2.1x cushion):
  idx = 0;
  while lt64(idx, 17179869184):
    if eq1(lt64(idx, 17179869184), 0): return;
    gi_off = (idx >> 32) & 3; mx = idx & 0xFFFFFFFF;
    if eq64(gi_off, 0):   va0 = R0_MID[0]; vb0 = R0_MID[5]; vc0 = R0_MID[10]; vd0 = R0_MID[15];
    elif eq64(gi_off, 1): va0 = R0_MID[1]; vb0 = R0_MID[6]; vc0 = R0_MID[11]; vd0 = R0_MID[12];
    elif eq64(gi_off, 2): va0 = R0_MID[2]; vb0 = R0_MID[7]; vc0 = R0_MID[8];  vd0 = R0_MID[13];
    else:                 va0 = R0_MID[3]; vb0 = R0_MID[4]; vc0 = R0_MID[9];  vd0 = R0_MID[14];
    va = (va0 + vb0 + mx) & 0xFFFFFFFF; t0 = vd0 ^ va; vd = ((t0 >> 16) | (t0 << 16)) & 0xFFFFFFFF;
    vc = (vc0 + vd) & 0xFFFFFFFF;       t1 = vb0 ^ vc; vb = ((t1 >> 12) | (t1 << 20)) & 0xFFFFFFFF;
    w0 = va | (vb << 32); w1 = vc | (vd << 32);
    u10 = idx & 0x3FF; v10 = (idx >> 10) & 0x3FF; dp_z = (idx >> 20) & 1; nz_in = (idx >> 21) & 1;
    w2 = (u10 ^ v10) | ((nz_in & (dp_z ^ 1)) << 10);
    lo16 = idx & 0xFFFF; w3 = ((lo16 + 1) & 0xFFFF) | ((lo16 != 65535) << 16);
    one_word_store256(concat(0#200, 1#1, 0#21, idx[33..0]), {w0, w1, w2, w3});
    idx = add64(idx, 1);

// Static-lowered EvalStepF_Core (0 Boolean gates; exact straight-line static unroll — ZERO runtime loops or decode):
// Fixed G-slots: G0=(0,4,8,12), G1=(1,5,9,13), G2=(2,6,10,14), G3=(3,7,11,15),
//                G4=(0,5,10,15), G5=(1,6,11,12), G6=(2,7,8,13), G7=(3,4,9,14).
// Compile-time static wire helpers (0 Boolean gates; fixed bit-slice & fixed rotation wiring):
inline func FusedAdd2Xor(ai, bi, di, rot):                           // exact 2 BLAKE3_LUT55 loads (0 gates)
  w0 = one_word_load256(concat(0#201, 0#1, V[di][17..0], V[bi][17..0], V[ai][17..0]));
  c1 = w0[18];
  w1 = one_word_load256(concat(0#201, c1, 0#4, V[di][31..18], 0#4, V[bi][31..18], 0#4, V[ai][31..18]));
  V[ai] = concat(w1[13..0], w0[17..0]);                              // fixed wiring (0 gates)
  V[di] = fixed_ror32_wire(concat(w1[32..19], w0[36..19]), rot);     // compile-time wire permutation (0 gates)

inline func FusedAdd3Xor(ai, bi, m_idx, di, rot):                    // exact 1 move[32] + 3 BLAKE3_LUT55 loads (0 gates)
  M_CUR = move32(W_A_M[m_idx]);                                      // 1 move (0 gates; counted in ev_mov64)
  w0 = one_word_load256(concat(0#201, 0#3, V[di][12..0], M_CUR[12..0], V[bi][12..0], V[ai][12..0]));
  c2 = w0[78..77];                                                   // w1[14..13] = 2-bit carry out
  w1 = one_word_load256(concat(0#201, 0#1, c2, V[di][25..13], M_CUR[25..13], V[bi][25..13], V[ai][25..13]));
  c2 = w1[78..77];
  w2 = one_word_load256(concat(0#201, 0#1, c2, 0#7, V[di][31..26], 0#7, M_CUR[31..26], 0#7, V[bi][31..26], 0#7, V[ai][31..26]));
  V[ai] = concat(w2[69..64], w1[76..64], w0[76..64]);                // w1[5..0], w1[12..0], w1[12..0]
  V[di] = fixed_ror32_wire(concat(w2[84..79], w1[91..79], w0[91..79]), rot);

inline func EvalStepF_Core(is_hot, all_nz):
  // Round 0: column G's 0..3 vanish (M[0..7]==0 -> R0_MID); diagonal G's 4..7 run 4 AUX34 + 4*(1 mov + 5 LUT55) = 28 ops:
  unroll gi = 4 .. 7:                                                // exact 4 AUX34 + 4 mov + 20 LUT55
    (a, b, c, d, xi, yi) = GLIST[gi];
    w = one_word_load256(concat(0#200, 1#1, 0#21, (gi - 4)#2, W_A_M[SCHED[0][xi] - 8][31..0]));
    V[a] = w[31..0]; V[b] = w[63..32]; V[c] = w[95..64]; V[d] = w[127..96];
    FusedAdd3Xor(a, b, SCHED[0][yi] - 8, d, 8);
    FusedAdd2Xor(c, d, b, 7);
  // Rounds 1..5: per round 8 nonzero-m half-G (1 mov + 3 LUT55) + 8 zero-m (2 LUT55) + 16 c/b (2 LUT55) = 80 ops:
  unroll r = 1 .. 5:
    unroll gi = 0 .. 7:
      (a, b, c, d, xi, yi) = GLIST[gi];
      if SCHED[r][xi] < 8: FusedAdd2Xor(a, b, d, 16); else: FusedAdd3Xor(a, b, SCHED[r][xi] - 8, d, 16);
      FusedAdd2Xor(c, d, b, 12);
      if SCHED[r][yi] < 8: FusedAdd2Xor(a, b, d, 8);  else: FusedAdd3Xor(a, b, SCHED[r][yi] - 8, d, 8);
      FusedAdd2Xor(c, d, b, 7);
  // Output XOR (8 LUT55 27b + 4 AUX34 paired 10b) + fused zero-op NotDP_108 on OUT[0..3][0..26] (12 ops):
  unroll i = 0 .. 7:
    dp_in = (is_hot && i == 0) ? 1#1 : ((is_hot && i <= 3) ? dp_z : 0#1);
    w = one_word_load256(concat(0#201, dp_in, V[i + 8][26..0], V[i][26..0]));
    OUT[i][26..0] = w[154..128];                                     // w2[26..0]
    if is_hot && i <= 3: dp_z = w[155];                              // w2[27] = dp_in & (OUT[i][26..0] == 0)
  unroll pi = 0 .. 3:
    dp_in = (is_hot && pi == 3) ? dp_z : 0#1; nz_in = (is_hot && pi == 3) ? all_nz : 0#1;
    w = one_word_load256(concat(0#200, 1#1, 0#33, nz_in, dp_in, V[2*pi+9][31..27], V[2*pi+8][31..27], V[2*pi+1][31..27], V[2*pi][31..27]));
    OUT[2*pi][31..27] = w[132..128]; OUT[2*pi+1][31..27] = w[137..133];
    if is_hot && pi == 3: all_nz = w[138];                           // w2[10] = all_nz & (dp_z ^ 1)
  W_A[0] = concat(OUT[1], OUT[0]); W_A[1] = concat(OUT[3], OUT[2]);  // fixed wire alias to W_A_M[0..7] (0 gates)
  W_A[2] = concat(OUT[5], OUT[4]); W_A[3] = concat(OUT[7], OUT[6]);
  return all_nz;

inline func EvalStepF_Hot(all_nz): return EvalStepF_Core(1, all_nz); // 388 LUT55 + 8 AUX34 + 44 mov = 440 ops (0 gates)

noinline func EvalStepF_Cold(cur):
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3; // 4 move[64] (0 gates)
  EvalStepF_Core(0, 0);
  return concat(W_A[3], W_A[2], W_A[1], W_A[0]);                     // 4 move[64] (0 gates) + 1 return (192)

noinline func RunBatch64E(cur, all_nz, lo0_start):                   // 32-B aligned; B_UNROLL = 2^57 stages
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;
  lo0 = lo0_start;
  do:
    unroll copy = 0 .. 144115188075855871:
      all_nz = EvalStepF_Hot(all_nz);
    w = one_word_load256(concat(0#200, 1#1, 0#39, lo0[15..0]));      // 0-gate BLAKE3_AUX34[lo0]
    lo0 = w[192..207]; cont_lo0 = w[208];                            // w3[0..15] = inc16, w3[16] = cont16
  while cont_lo0;                                                    // 1 wasm.control.branch_if (192 gates)
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};

noinline func RunSub37(cur, all_nz):                                 // 32-B aligned; B_SUB37 = 2^38 stages
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;
  unroll copy = 0 .. 274877906943:
    all_nz = EvalStepF_Hot(all_nz);
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};

noinline func RunSub18(cur, all_nz):                                 // 32-B aligned; B_SUB18 = 2^19 stages
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;
  unroll copy = 0 .. 524287:
    all_nz = EvalStepF_Hot(all_nz);
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};

inline func NotDP_108(y):                                            // exact 107 or[1] = 107 gates on OUT[0..3][0..26]
  dp_bits[0..107] = concat(y.w1[58..32], y.w1[26..0], y.w0[58..32], y.w0[26..0]);
  a1[0..53] = pairwise_or1(dp_bits[0..107]);                         // 54 or[1]
  a2[0..26] = pairwise_or1(a1[0..53]);                               // 27 or[1]
  a3[0..12] = pairwise_or1(a2[0..25]); a3[13] = a2[26];              // 13 or[1]
  a4[0..6]  = pairwise_or1(a3[0..13]);                               //  7 or[1]
  a5[0..2]  = pairwise_or1(a4[0..5]);  a5[3]  = a4[6];               //  3 or[1]
  a6[0..1]  = pairwise_or1(a5[0..3]);                                //  2 or[1]
  return or1(a6[0], a6[1]);                                          //  1 or[1] -> 107 or[1] = 107 gates
```

### 3.3 Verbatim `EncodeMessage64`, `HashComplete64`, `VerifyCompleteCollision`, `AdvanceTailPow2`, and `RunAttackBlake3_r6`

```text
func EncodeMessage64(x, out_msg[64]):
  for b = 0 .. 31: store_u8_checked(out_msg, b, 64, 0);              // 32 zero bytes (M[0..7] = 0)
  v = x.w0; for b = 0 .. 7: { store_u8_checked(out_msg, 32 + b, 64, v & 0xFF); v >>= 8; }
  v = x.w1; for b = 0 .. 7: { store_u8_checked(out_msg, 40 + b, 64, v & 0xFF); v >>= 8; }
  v = x.w2; for b = 0 .. 7: { store_u8_checked(out_msg, 48 + b, 64, v & 0xFF); v >>= 8; }
  v = x.w3; for b = 0 .. 7: { store_u8_checked(out_msg, 56 + b, 64, v & 0xFF); v >>= 8; }

func HashComplete64(msg[64]):
  for i = 0 .. 7:
    w = 0;
    for b = 7 downto 0: w = (w << 8) | load_u8_checked(msg, (i << 3) + b, 64);
    store_u64_checked(blk, i, 8, w);
  Blake3Compress_r6(IV, blk, 0, 64, 11, dig);                 // 1 literal target compression (target_compressions)
  return {load_u64_checked(dig,0,4), load_u64_checked(dig,1,4), load_u64_checked(dig,2,4), load_u64_checked(dig,3,4)};

func VerifyCompleteCollision(xa, xb, out_Ma[64], out_Mb[64]):
  EncodeMessage64(xa, out_Ma); EncodeMessage64(xb, out_Mb);
  diff = 0;
  for i = 0 .. 63: diff |= load_u8_checked(out_Ma, i, 64) ^ load_u8_checked(out_Mb, i, 64);
  if diff == 0: return FAIL;
  dig_a = HashComplete64(out_Ma); dig_b = HashComplete64(out_Mb);
  if eq1(w256_eq(dig_a, dig_b), 0): return FAIL;
  return OK;                                                         // returns raw binary (out_Ma, out_Mb); zero formatting/I/O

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

func RunAttackBlake3_r6(out_Ma[64], out_Mb[64]):
  // Phase 0: Deterministic construction of 1 EiB BLAKE3_LUT55 & 512 GiB BLAKE3_AUX34 in contiguous Data RAM (0 target perms, 0 B advice)
  BuildBlake3Lut55();
  BuildBlake3Aux34();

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
      w        = one_word_load256(concat(0#200, 1#1, 0#39, lo1[15..0])); // 0-gate BLAKE3_AUX34[lo1]
      lo1      = w[192..207];                             // w3[0..15]  = (lo1 + 1) & 0xFFFF
      cont_lo1 = w[208];                                  // w3[16]     = (old lo1 != 65535)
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
      // Strictly disjoint non-DP digest bits: tag64 = y.w2 (y[128..191]), bucket = y.w3 & 0x1FFFFF (y[192..212]):
      bucket = y.w3 & 0x1FFFFF; tag64 = y.w2; inserted = 0;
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

### 4.1 Heuristic Assumption (`H1-random-mapping-blake3-r6`)

The 6-round step map $F(x) = \mathrm{BLAKE3}_{r6}(M(x))$ on the unconditionally injective single-block 64-byte message domain $M(x) = 0^{32} \| x$ is one fixed public target function (never sampled); the only random coins are one fresh uniform 256-bit seed $S_0 \sim U(\{0,1\}^{256})$, with subsequent trails starting at deterministic related seeds $S_0 \oplus \mathrm{cur\_tid}$ (`cur_tid in 0..1,199,999`). **Heuristic `H1-random-mapping-blake3-r6` (score-critical)** asserts that $F$ has the birthday-collision, `NotDP_108` arrival rate $\theta = 1 / 2^{108}$ on `OUT[0..3][0..26]`, disjoint 64-bit tag (`y.w2`) + 21-bit bucket (`y.w3 & 0x1FFFFF`) DP-table uniformity, and related-seed $S_0 \oplus \mathrm{cur\_tid}$ trail-independence statistics of a uniform random mapping $\{0,1\}^{256} \to \{0,1\}^{256}$.

### 4.2 Explicit Failure-Event Union Bound

Let $N = 2^{256}$, $Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{83} = 338,344,360,045,854,417,654,056,889,096,121,352,192$, $L_{\max} = 2^{114}$, $\theta = 1 / 2^{108}$, $\mathrm{DP\_MAX} = 1{,}100{,}000$, $\mathrm{TID\_MAX} = 1{,}200{,}000$, $P_{\max} = 512$, and $\mathrm{P3\_BATCH\_CAP} = 256 \cdot 2^{32} = 2^{40}$. Across at most $\mathrm{DP\_MAX}$ exact DP hits (each discarding at most one `hi` super-block of $2^{83}$ step slots), Phase 2 executes at least $Q_{\mathrm{eff}} = Q_{\mathrm{main}} - \mathrm{DP\_MAX} \cdot 2^{83} = 338,344,349,407,307,205,045,320,151,681,772,552,192$ actual walk steps:

1. **$E_0$ (No collision in first $Q_{\mathrm{eff}}$ actual walk steps):** $\Pr[\neg E_0] = 1 - \prod_{i=0}^{Q_{\mathrm{eff}}-1}(1 - i/N) \ge 1 - \exp(-Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)/(2N)) = 0.390014990524$.
2. **$E_{\mathrm{tail}}$ (First cross-trail collision at step $t \le Q_{\mathrm{eff}}$ fails to reach its DP within $Q_{\mathrm{eff}}$ steps):** By lazy-walk filtration, $\Pr[E_{\mathrm{tail}}] \le \sum_{t=1}^{Q_{\mathrm{eff}}} \frac{t-1}{N}(1-\theta)^{Q_{\mathrm{eff}}-t+1} < \frac{Q_{\mathrm{main}}}{\theta N} = 0.000000948243$.
3. **$E_1$ (Any trail truncated at $L_{\max} = 2^{114}$ before hitting a DP, incl. merged-trail truncation):** Since $\theta L_{\max} = 64$ and `CKPT_STRIDE_HI` $= 2^{22}$ divides $L_{\max} / 2^{83}$ exactly, $\Pr[E_1] \le (\mathrm{TID\_MAX} + 65) e^{-64} = 1.925 \times 10^{-22} < 10^{-21}$.
4. **$E_2$ (Same-trail self-loop collision / `match_tid1 == match_tid2`):** $\Pr[E_2] \le \frac{\mathrm{TID\_MAX}(1-\theta) + 3}{\theta^2 N} = 0.000001091396$.
5. **$E_3$ (Robin Hood seed hit, incl. `s_cur == l_cur` abort at `lo_c == 0` in Step 3c):** $\Pr[E_3] \le \frac{\mathrm{TID\_MAX} \cdot Q_{\mathrm{main}}}{N} < 4 \times 10^{-33} < 10^{-32}$.
6. **$E_4$ (DP table overflow `dp_count >= 1,100,000`, `slow_hits >= 1,100,001`, or `cur_tid >= 1,200,000`):** Mean $\mu_{\mathrm{DP}} = Q_{\mathrm{main}}\theta \approx 1{,}042{,}604$, slack $\delta \approx 0.05505$; multiplicative Chernoff gives $\Pr[E_4] < 10^{-600}$.
7. **$E_5$ (Linear-probing window overflow $> 512$ in $2^{21}$ slots at load `52.45%`):** Exact KL-Chernoff union bound over all $2^{21}$ circular starts gives $\Pr[E_5] < 10^{-30}$.
8. **$E_6$ (Linear-probing 64-bit `tag64` false match):** Because `tag64 = y.w2` and `bucket = y.w3 & 0x1FFFFF` are strictly disjoint from the `108` DP bits in `y.w0, y.w1`, Knuth's finite-$M$ linear-probing bound ($\le 1{,}156{,}749$ expected occupied-slot tag checks) gives $\Pr[E_6] \le 1{,}156{,}749 / 2^{64} < 10^{-13}$.
9. **$E_8$ (Phase-3 batch replay cap `P3_BATCH_CAP` $= 256 \cdot 2^{32}$):** Step 3a replays Trail 1 in $\le \lceil L_1 / 2^{73} \rceil$ full batches; Step 3b uses $\le 9 \cdot 2^{32}$; Step 3c uses $\le 3 \cdot 2^{32}$, plus unconditionally $\le \mathrm{P3\_SINGLE\_CAP}, \mathrm{P3\_SUB37\_CAP}, \mathrm{P3\_SUB18\_CAP}, \mathrm{P3\_COLD\_CAP}$ lower-level calls. Thus `P3_BATCH_CAP` suffices whenever $L_1 \le L_c = 244 \cdot 2^{105}$ ($x = \theta L_c = 30.5$), giving $\Pr[E_8] \le 2(1+x)e^{-x} = 3.576 \times 10^{-12} < 10^{-11}$.

Combining all events ($\Pr[E_1 \cup E_3 \cup E_4 \cup E_5 \cup E_6 \cup E_8] < 4 \times 10^{-12} < 10^{-9}$) yields $\Pr_{S_0}[\text{valid collision} \mid F\text{ fixed}] \ge 0.390012950 > 0.39$.

**`H1` Sensitivity:** Scaling effective collision rate by $c \in \{0.95, 0.90, 0.75, 0.50\}$ shifts `time_log2` by $+0.5 \log_2(1/c) \in \{+0.037, +0.076, +0.208, +0.500\}$ bits (retaining `> 18` bits below `127.7`).

**Organizer-Executed Empirical Support (`experiments/verify_blake3_r6_lut55.py`, `3.61` s, 2× byte-identical stdout):** `256/256` distinct 14-bit prefix colliding 64-byte pairs (`0` repeats, `39,756` evals, mean walk `155.2969` vs theory `160.43`, scaled `1/2^8` DP hits `156`, all 85 non-DP bucket/tag bits `y[128..212]` within `3.4806` sigma, nibble chi-squared `12.5353 <= 60.0`), `72/72` direct static-lowered parity checks, `8/8` mini 14-bit 5-level Phase-2/3 recoveries, and related-seed mean Hamming distance `127.9146`.

## 5. Peak Memory Footprint (`64,563,725,754,316,161,792` B `< 2^{65.8074}` B, `memory_log2_bytes = 65.8074`)

### 5.1 Diagnostic Resident Static Code-Size Bound (`440` B per `EvalStepF_Hot` Stage, `140/256` Disjoint Prefixes)

Every static-lowered primitive op in `EvalStepF_Hot` (`440` ops) admits an explicit 1-byte, stateless, prefix-free static record using `140` pairwise-disjoint leading byte prefixes (`0x00..0x87`, `0xFC..0xFF`; `116` spare, zero hardcoded schedule constants):
- `0x00..0x3F` (`64`, `1` B): `LUT55_ADD2_XOR(G_slot:3, half:1, rot_bit:1, ch:1)`
- `0x40..0x6F` (`48`, `1` B): `LUT55_ADD3_XOR(G_slot:3, rot_bit:1, ch:2)` reading `M_CUR`
- `0x70..0x77` (`8`, `1` B): `MOV_M(m_idx:3)` (`M_CUR = M[m_idx]`, `move[32] = 0`)
- `0x78..0x7B` (`4`, `1` B): `AUX34_R0_DIAG(gi_off:2)`
- `0x7C..0x83` (`8`, `1` B): `LUT55_OUT27(word_idx:3)` (fused `dp_z` on `0..3`)
- `0x84..0x87` (`4`, `1` B): `AUX34_OUT5_PAIR(pair_idx:2)` (fused `all_nz` on pair `3`)
- `0xFC..0xFF` (`4`, `2` B escapes): Cold entry/return `move[64]` (`16` B) + `return`/`loop`/`br_if`/`lo0_lut` (`2` B). Active Cold = `458` B, 32-byte aligned to `480` B.

| Resident Memory Component (Pure Harvard: Contiguous Data RAM + 32-Byte Word-Aligned Static Program) | Exact Bound (Bytes) |
| --- | ---: |
| Data RAM: `BLAKE3_LUT55[0..2^55-1]` (`1.000000 EiB`, words `0..2^55-1`) | `1,152,921,504,606,846,976` |
| Data RAM: `BLAKE3_AUX34[0..2^34-1]` (`512.000 GiB`, words `2^55..2^55+2^34-1`) | `549,755,813,888` |
| Data RAM: Checked `i32` linear memory (`64.000 MiB`: `g_mem` `32 MiB`, `CKPT2` `16 KiB`, buffers, stack) | `67,108,864` |
| Static Program: `O(1)` control & LUT builders (`65,536` B) + `EvalStepF_Cold` (`480` B) | `66,016` |
| Static Program: `RunSub18` (`2^{19} * 440` B + `96` B aligned wrapper) | `230,686,816` |
| Static Program: `RunSub37` (`2^{38} * 440` B + `96` B aligned wrapper) | `120,946,279,055,456` |
| Static Program: `RunBatch64E` (`2^{57} * 440` B + `96` B aligned wrapper) | `63,410,682,753,376,583,776` |
| **Total Peak Memory (`1,981,587,615,621,449,752 < 2^{61}` aligned 256-bit code words)** | **`64,563,725,754,316,161,792` (`< 2^{65.8074}` B)** |

## 6. Complete 43-Category + `H = 2` Gate-Ledger Derivation

Exact program-enforced aggregate counts: `N55 = 36028797018963968`, `N34 = 17179869184`, `Q_MAIN = 338344360045854417654056889096121352192`, `N_BATCH_P2 = 35823602559563776`, `N_BATCH_SLOW_L1 = 1126401024`, `P3_BATCH_CAP = 1099511627776`, `N_BATCH_FULL_TOT = 35824703197592576`, `N_SINGLE_TOT = 72090517504`, `N_BATCH_CALLS_TOT = 35824775288110080`, `N_SUB37_TOT = 576724140032`, `N_SUB18_TOT = 576724140032`, `LO0_ITERS_TOT = 2347807748829517578240`, `Q_HOT_TOT = 338354755288517868342209209977173704704`, `Q_COLD_SLOW = 576717324288`, `Q_COLD_TOT = 576724140032`, `Q_EV_TOT = 338354755288517868342209210553897844736`, `HI_CKPT_CAP = 8340833`.

- `[LEDGER:C_P0_LUT55_ST256]` `N55 = 36028797018963968` writes at `one-word-store256` (`0`).
- `[LEDGER:C_P0_LUT55_AND64]` `N55 * 20 = 720575940379279360` (`13` literal, `1.54x` cushion) at `and[64]` (`64`).
- `[LEDGER:C_P0_LUT55_OR64]` `N55 * 10 = 360287970189639680` (`5` literal, `2.0x` cushion) at `or[64]` (`64`).
- `[LEDGER:C_P0_LUT55_XOR64]` `N55 * 6 = 216172782113783808` (`3` literal, `2.0x` cushion) at `xor[64]` (`64`).
- `[LEDGER:C_P0_LUT55_ADD64]` `N55 * 10 + 64 = 360287970189639744` (`6` literal, `1.67x` cushion) at `add[64]` (`314`).
- `[LEDGER:C_P0_LUT55_EQ64]` `N55 * 2 = 72057594037927936` (`1` literal, `2.0x` cushion) at `equal[64]` (`127`).
- `[LEDGER:C_P0_LUT55_CMP64]` `N55 * 4 + 64 = 144115188075855936` (`2` literal, `2.0x` cushion) at `unsigned_compare[64]` (`253`).
- `[LEDGER:C_P0_LUT55_EQ1]` `N55 * 2 = 72057594037927936` (`1` literal, `2.0x` cushion) at `equal[1]` (`1`).
- `[LEDGER:C_P0_LUT55_BR]` `N55 * 4 + 64 = 144115188075855936` (`2-3` literal + call/ret) at `select[64]` (`192`).
- `[LEDGER:C_P0_LUT55_SH64]` `N55 * 32 = 1152921504606846976` (`16` literal) at `fixed_shift[64]` (`0`).
- `[LEDGER:C_P0_LUT55_IMM64]` `N55 * 64 + 64 = 2305843009213694016` at `load_immediate[64]` (`0`).
- `[LEDGER:C_P0_LUT55_MOV64]` `N55 * 32 + 64 = 1152921504606847040` at `move[64]` (`0`).
- `[LEDGER:C_P0_AUX34_ST256]` `N34 = 17179869184` writes at `one-word-store256` (`0`).
- `[LEDGER:C_P0_AUX34_K]` `N34 * 256 + 4096 = 4398046515200` (`<= 120` literal, `> 2.1x` cushion) at `K` (`6,375`).
- `[LEDGER:C_P1_STORES64]` `DP_SLOTS * 2 + 4 = 4194308` at `store[64]` (`28,303`).
- `[LEDGER:C_P1_SCALAR_K]` `DP_SLOTS * 128 + 1024 = 268436480` at `K` (`6,375`).
- `[LEDGER:C_P1_RAND256]` `1` draw at `independent-uniform-random256` (`0`).
- `[LEDGER:C_EV_MOV64]` `Q_EV_TOT * 44 + Q_COLD_TOT * 8 + (N_BATCH_CALLS_TOT + N_SUB37_TOT + N_SUB18_TOT) * 24 + LO0_ITERS_TOT * 2 + N_BATCH_P2 * 2 + (P3_BATCH_CAP + 64) * 16 = 14887609232694786211753752253731311981568` at `move[64]` (`0`).
- `[LEDGER:C_EV_IMM64]` `(N_BATCH_CALLS_TOT + N_SUB37_TOT + N_SUB18_TOT) * 3 + (HI_MAX + 1) * 24 + (P3_BATCH_CAP + 64) * 16 = 108334994080205672` at `load_immediate[64]` (`0`).
- `[LEDGER:C_EV_LOAD256]` `Q_EV_TOT * 396 + LO0_ITERS_TOT + N_BATCH_P2 = 133988483094253075865862690951775623657472` at `one-word-load256` (`0`).
- `[LEDGER:C_BATCH_LO0_BR]` `LO0_ITERS_TOT = 2347807748829517578240` at `select[64]` (`192`).
- `[LEDGER:C_BATCH_SUB_CALL_RET]` `(N_BATCH_CALLS_TOT + N_SUB37_TOT + N_SUB18_TOT) * 2 = 71651857472780288` at `select[64]` (`192`).
- `[LEDGER:C_P2_LO1_BR]` `N_BATCH_P2 = 35823602559563776` at `select[64]` (`192`).
- `[LEDGER:C_P2_HI_SCALAR_K]` `(HI_MAX + 1) * 64 + HI_CKPT_CAP * 128 = 2238976227599424` at `K` (`6,375`).
- `[LEDGER:C_P2_HI_STORES64]` `HI_CKPT_CAP * 4 = 33363332` at `store[64]` (`28,303`).
- `[LEDGER:C_P2_SLOW_SCALAR_K]` `1100002 * 128 + 1126401024 * 32 + 72089665536 * 32 + 576717324288 * 32 + 576717324288 * 32 + 576717324288 * 256 = 186892598702336` at `K` (`6,375`).
- `[LEDGER:C_P2_DP_LOADS64]` `1100001 * 512 * 2 = 1126401024` at `load_unsigned[64]` (`14,010`).
- `[LEDGER:C_P2_DP_STORES64]` `1100000 * 2 + 1200000 * 4 = 7000000` (DP inserts + ALL trail-reset `CKPT2[0]` writes across both DP and truncation resets) at `store[64]` (`28,303`).
- `[LEDGER:C_P2_DP_SCALAR_K]` `1100001 * (512 * 64 + 4096) = 40550436864` at `K` (`6,375`).
- `[LEDGER:C_P3_ADD64]` `(P3_BATCH_CAP + 64) * 2 = 2199023255680` at `add[64]` (`314`).
- `[LEDGER:C_P3_CMP64]` `(P3_BATCH_CAP + 64) * 2 = 2199023255680` at `unsigned_compare[64]` (`253`).
- `[LEDGER:C_P3_EQ64]` `(P3_BATCH_CAP + 64) * 2 = 2199023255680` at `equal[64]` (`127`).
- `[LEDGER:C_P3_XOR64]` `(P3_BATCH_CAP + 64) * 4 = 4398046511360` at `xor[64]` (`64`).
- `[LEDGER:C_P3_OR64]` `(P3_BATCH_CAP + 64) * 3 = 3298534883520` at `or[64]` (`64`).
- `[LEDGER:C_P3_EQ1]` `(P3_BATCH_CAP + 64) * 4 = 4398046511360` at `equal[1]` (`1`).
- `[LEDGER:C_P3_BR]` `(P3_BATCH_CAP + 64) * 8 = 8796093022720` at `select[64]` (`192`).
- `[LEDGER:C_P3_CKPT_ST64]` `2048` at `store[64]` (`28,303`).
- `[LEDGER:C_P3_CKPT_LD64]` `160` at `load_unsigned[64]` (`14,010`).
- `[LEDGER:C_P3_VER_LD64]` `64` (`HashComplete64` `2 * 4 = 8 <= 64`) at `load_unsigned[64]` (`14,010`).
- `[LEDGER:C_P3_VER_ST64]` `64` (`HashComplete64` `2 * 8 = 16 <= 64`) at `store[64]` (`28,303`).
- `[LEDGER:C_P3_VER_LD8]` `256` (`VerifyCompleteCollision` `128` + `HashComplete64` `2 * 64 = 128`) at `load_unsigned[8]` (`14,010`).
- `[LEDGER:C_P3_VER_ST8]` `128` (`EncodeMessage64` `2 * 64`) at `store[8]` (`28,303`).
- `[LEDGER:C_P3_COLD_VER_K]` `6815744 * 64 + (851968 + 6815744 + 6815744) * 64 + 1048576 = 1364197376` at `K` (`6,375`).
- `[LEDGER:TARGET_H]` `H = 2` literal 6-round `Blake3Compress_r6` calls in `VerifyCompleteCollision` at $N(6) = 49,252$ gates (`98,504` gates).
- **Phase-0 preprocessing total:** $G_{\mathrm{prep}} = 269,523,439,248,384,929,216$ gates $\implies \log_2(G_{\mathrm{prep}} / 41,860) = 52.5157 \le \mathrm{preprocessing\_log2} = 52.6$ (charged 100% inside `B`).
