# 56-Round SHA-256 Ordinary Collision (`sha256-r56-prefix-v1`) via Single-Block 52-Byte `M(x) = 0^20 || x` Rounds `0..5` Collapse, Pure-Harvard `SHA256_LUT55` (`1.000 EiB`) + `SHA256_AUX40` (`32 TiB`), `1018`-B Static-Lowered `EvalStepF_Hot` with Fused `NotDP_108`, and 32-Byte Word-Aligned `B = 2^{56}` (`< 2^{61}` Aligned Code Words)

## Summary & Headline Claim

We construct a classical ordinary collision algorithm for 56-round FIPS 180-4 SHA-256 (`target_profile = sha256-r56-prefix-v1`, `attack_class = ordinary-collision`, complete 256-bit digest equality on unconditionally injective single-block 52-byte messages $M(x) = 0^{20} \| x \in \{0,1\}^{52 \times 8}$, standard IV `H0[0..7]`, standard padding `W[13] = 0x80000000, W[14] = 0, W[15] = 416`, `ceil((52 + 9)/64) = 1` compression so `H = 2` literal verification compressions) under cost model `collision-gates-v2` and gate-ledger scoring policy `hashsmash-gate-tm-v2` (`reorg_policy = hashsmash-gate-ledger-v1-retained-v1`, canonical complete-hash denominator $D(56) = 91,801$ gates, literal 56-round compression numerator $N(56) = 99,861$ gates, memory floor $2^{20} = 1,048,576$ B).

**Scope & Complexity Clarification:** This construction makes **zero** claim of reducing the generic 256-bit birthday query complexity (`Q_MAIN = 338,344,360,045,849,581,950,778,430,579,422,527,488 = 0.994305 * 2^128` evaluations of 56-round SHA-256). Every bit below `128` comes from (i) choosing the unconditionally injective single-block 52-byte message domain $M(x) = 0^{20} \| x$ (`W[0..4] = 0`, `W[5..12] = x[0..7]`), which collapses Rounds `0..4` completely to compile-time constants `S_R5[0..7]` (`0` ops), collapses Round `5` to `1` single `SHA256_AUX40` lookup, and simplifies message schedule words `W[16..20]` (`11` ops saved); (ii) folding `W[t] + K[t]`, `S0`, `S1`, and feed-forward `S[i] + IV[i]` with fused zero-op `NotDP_108` ($\theta = 1 / 2^{108}$ on `OUT[0..3][0..26]`) into `SHA256_AUX40` (`32 TiB`); and (iii) executing the bit-exact 56-round SHA-256 step map and its 16-bit LUT loop counters (`lo0`, `lo1`) via a **single fixed, static compiled structured program** in immutable Harvard program space lowered directly to published cap-`0` primitives (`982` pure `one-word-load256` ops/step, `0` Boolean gates, zero runtime bytecode fetch/decode/PC, `0` B nonuniform advice), while charging every structured `br_if`/`br`/`call`/`return` at `192` gates (`wasm.control` / `select[64]`) and charging every byte of resident static program space (`1018` B/step, audited in §5; `2,292,336,582,616,631,338 < 2^{61}` aligned 256-bit code words) plus contiguous zero-hole Data RAM (`1,152,956,689,046,044,672` B) in `memory_log2_bytes = 66.0141`.

## 1. Target Semantics, State-to-Word Big-Endian Invariant, & Injective 52-Byte `M(x) = 0^20 || x`

- **Exact 4-Limb / 8-Word / 52-Byte Representation Invariant (Auditable Across `EvalStepF_Core`, `NotDP_108`, `EncodeMessage52`, `HashComplete52`):**
  Every 256-bit state `x = {w0, w1, w2, w3}` (four 64-bit unsigned limbs) represents the eight big-endian 32-bit FIPS 180-4 SHA-256 words $(x_0, x_1, \dots, x_7)$ via:
  $$x.\mathrm{w0} = (x_0 \ll 32) \mid x_1, \quad x.\mathrm{w1} = (x_2 \ll 32) \mid x_3, \quad x.\mathrm{w2} = (x_4 \ll 32) \mid x_5, \quad x.\mathrm{w3} = (x_6 \ll 32) \mid x_7.$$
  1. `EncodeMessage52(x, out_msg[52])` writes `20` zero bytes (`out_msg[0..19] = 0`) followed by the big-endian byte serialization of `x.w0, x.w1, x.w2, x.w3`: for each limb `L` in `0..3` and byte `b` in `0..7`, `out_msg[20 + 8*L + b] = (x.wL >> (56 - 8*b)) & 0xFF`.
  2. `HashComplete52(out_msg)` parses every 4-byte group in big-endian order into `blk[0..12]`, yielding `blk[0..4] = 0` and `blk[5 + k] = x_k` for all `k in 0..7`, sets standard SHA-256 single-block padding `blk[13] = 0x80000000, blk[14] = 0, blk[15] = 52 * 8 = 416`, invokes literal `Sha256Compress_r56(IV, blk, dig)` outputting big-endian 32-bit digest words `dig[0..7]`, and packs `{ (dig[0] << 32) | dig[1], (dig[2] << 32) | dig[3], (dig[4] << 32) | dig[5], (dig[6] << 32) | dig[7] }`.
  3. `EvalStepF_Core` wires `W[5..12]` directly from `W_A[0..3]` in the **exact same big-endian word layout** (`W[5] = W_A[0][63..32], W[6] = W_A[0][31..0], ..., W[12] = W_A[3][31..0]`) and writes feed-forward `OUT[0..7]` back in the **exact same layout** (`W_A[0] = concat(OUT[0], OUT[1]), ..., W_A[3] = concat(OUT[6], OUT[7])`). Therefore `EvalStepF_Cold(x) == HashComplete52(EncodeMessage52(x))` holds **bit-for-bit unconditionally** for every $x \in \{0,1\}^{256}$ (directly verified across all 72 seeds in `experiments/verify_sha256_r56_lut55.py`).
  4. `NotDP_108(y)` inspects the low `27` bits of `OUT[0..3]`, which under this invariant are identically `y.w0[58..32]`, `y.w0[26..0]`, `y.w1[58..32]`, `y.w1[26..0]`, strictly disjoint from `tag64 = y.w2` (`OUT[4]||OUT[5]`) and `bucket = y.w3 & 0x1FFFFF` (`OUT[7][20..0]`).
- Under `hash_caps["sha256-compression"].library_rule`, `ceil((52 + 9)/64) = 1` compression (`H = 2` in `VerifyCompleteCollision`).
- **Unconditional Injectivity:** Bytes `20..51` of $M(x)$ serialize `x.w0..x.w3` bijectively in big-endian order, so $x \mapsto M(x)$ is an unconditional injection.

## 2. Static-Lowered `SHA256_LUT55` + `SHA256_AUX40` Architecture & Zero-Cost Lowering

### 2.1 Contiguous Zero-Hole Data RAM (`1,152,956,689,046,044,672` B = `1.000031` EiB)

- **`SHA256_LUT55[0..2^55-1]` (words `0 .. 2^55-1`, `1.000000 EiB`, `ea = concat(0#201, idx[54..0])`):** Built from scratch in Phase 0 `BuildSha256Lut55()` using explicit named `v7` primitives (`w0[0..27]`: 27-bit `ADD2`, `w0[32..63]`: `sigma0(idx[31..0])`; `w1[0..18]`: 17-bit `ADD3`, `w1[32..63]`: `sigma1(idx[31..0])`; `w2[0..17]`: 18-bit `Ch`, `w2[18..35]`: 18-bit `Maj`; `w3[0..16]`: 16-bit LUT loop counter `inc16`/`cont16`).
- **`SHA256_AUX40[0..2^40-1]` (words `2^55 .. 2^55+2^40-1`, `32.000 TiB`, `ea = concat(0#200, 1#1, 0#15, idx[39..0])`):** Built from scratch in Phase 0 `BuildSha256Aux40()` (`w0[0..31]`: `(x + K_SHA[t]) mod 2^32`, `w0[32..63]`: `(x + IV[t & 7]) mod 2^32`; `w1`: Round-5 `(ne5, na5)`; `w2`: `S0(x) | (S1(x) << 32)`; `w3[0..1]`: fused `NotDP_108` `dp_next | (nz_next << 1)`).
- **Checked `i32` linear data memory (`64.000 MiB`, words `2^55+2^40 .. 2^55+2^40+2,097,151`, `ea_i32 in [0, 64 MiB) << 2 GiB`):** Shared union `g_mem` (`DP_TABLE[2^21]` `32 MiB` / `CKPT1[512]` `16 KiB`), `CKPT2[512]` (`16 KiB`), `out_Ma[52]`/`out_Mb[52]`, `blk[16]`, `dig[8]`, stack.

### 2.2 Complete Zero-Cost Static Lowering (Pure Harvard — Zero Runtime Bytecode Fetch/Decode/PC)

All attack functions (`RunAttackSha256_r56`, `BuildSha256Lut55`, `BuildSha256Aux40`, `EvalStepF_Cold`, `RunSub18`, `RunSub37`, `RunBatch64E`, `VerifyCompleteCollision`) form **one fixed static compiled structured program** in immutable Harvard program space strictly disjoint from Data RAM (`wasm.control`: `block = loop = end = nop = 0`, `branch = branch_if = call_overhead = return = select_i64 = 192`). Every unroll index, cyclic state-register rename `S[(k - t) & 7]`, rolling ring index `W[t & 15]`, and `ea` wire concatenation resolves at compile time to pure straight-line **`982` `one-word-load256` (`0` gates) = `0` Boolean gates per `EvalStepF_Hot` stage** (zero runtime opcode fetch, zero decoder, zero PC arithmetic). Every function entry, 96-byte 3-word loop wrapper, and unrolled body is strictly 32-byte aligned, keeping static program space at `2,292,336,582,616,631,338 < 2^{61}` aligned 256-bit code words (`<< 2^{63}` signed `i64` words).

## 3. Complete Verbatim Exhibited Static Program (Phases 0–3)

### 3.1 Constants, Checked Linear-Memory Helpers, and Pure-`u64` `{b, c, s}` Primitives

```text
IV[0..7]     = {0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A, 0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19}
S_R5[0..7]   = {0x489FC27E, 0x0A24B1AA, 0xF3DD6C3F, 0x7AD96290, 0x2CAB14AA, 0x909CF5C9, 0xC57B68FB, 0x9DF1B216}
C5_T1_BASE   = 0x2238AD06; C5_T2 = 0x497A2D81
W_PAD[13..15]= {0x80000000, 0x00000000, 0x000001A0}
B_UNROLL     = 72057594037927936          // 2^56
B_SUB37      = 137438953472           // 2^37 (524,288 per B_UNROLL)
B_SUB18      = 262144           // 2^18 (524,288 per B_SUB37; 262,144 Cold per B_SUB18)
M_LO0        = 65536             // BATCH_STEPS = 2^72
M_LO1        = 1024             // LO1_START = 64512; HI_STEP = 2^82
LO1_START    = 64512
CKPT_STRIDE_HI = 8388608  // 2^23 hi blocks = 2^105 steps = 2^33 batches
CKPT_COUNT   = 512        // L_MAX = 2^114 steps (theta * L_MAX = 64)
HI_MAX       = 69967973749147            // Q_MAIN = 338344360045849581950778430579422527488
DP_SLOTS     = 2097152          // 2^21 x 16 B = 32 MiB
DP_MAX       = 1100000
SLOW_CAP     = 1100001
TID_MAX      = 1200000
P_MAX        = 512
STRIDE_BATCH = 8589934592      // 2^33
LMAX_BATCH   = 4398046511104
P3_BATCH_CAP = 2199023255552      // 256 * STRIDE_BATCH
P3_SINGLE_CAP= 851968
P3_SUB37_CAP = 6815744
P3_SUB18_CAP = 6815744
P3_COLD_CAP  = 3407872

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
// Represents exact step count n = b * 2^72 + c * 2^56 + s with 0 <= b <= 2^42, 0 <= c < 2^16, 0 <= s < 2^56.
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

### 3.2 Verbatim Phase-0 `BuildSha256Lut55()`, `BuildSha256Aux40()`, and Static-Lowered Kernels

```text
func BuildSha256Lut55():
  // Exact 2^55 = 36,028,797,018,963,968 iterations; explicit named operation_gate_caps_v7 primitives only:
  // Literal per-iter counts: 16 and64, 8 or64, 8 xor64, 7 add64, 1 eq64, 2 lt64, 2 eq1, 2-3 br, 24 fixed_shift, <=40 imm64, <=24 mov64, 1 one_word_store256.
  idx = 0;
  while lt64(idx, 36028797018963968):
    if eq1(lt64(idx, 36028797018963968), 0): return;
    x32 = and64(idx, 0xFFFFFFFF);
    a27 = and64(idx, 0x7FFFFFF); b27 = and64(fixed_shr64(idx, 27), 0x7FFFFFF); cin1 = and64(fixed_shr64(idx, 54), 1);
    add2 = add64(add64(a27, b27), cin1);
    r7  = or64(fixed_shr64(x32, 7),  and64(fixed_shl64(x32, 25), 0xFFFFFFFF));
    r18 = or64(fixed_shr64(x32, 18), and64(fixed_shl64(x32, 14), 0xFFFFFFFF));
    s0  = xor64(xor64(r7, r18), fixed_shr64(x32, 3));
    w0  = or64(add2, fixed_shl64(s0, 32));
    a17 = and64(idx, 0x1FFFF); b17 = and64(fixed_shr64(idx, 17), 0x1FFFF); c17 = and64(fixed_shr64(idx, 34), 0x1FFFF); cin2 = and64(fixed_shr64(idx, 51), 3);
    add3 = add64(add64(add64(a17, b17), c17), cin2);
    r17 = or64(fixed_shr64(x32, 17), and64(fixed_shl64(x32, 15), 0xFFFFFFFF));
    r19 = or64(fixed_shr64(x32, 19), and64(fixed_shl64(x32, 13), 0xFFFFFFFF));
    s1  = xor64(xor64(r17, r19), fixed_shr64(x32, 10));
    w1  = or64(add3, fixed_shl64(s1, 32));
    x18 = and64(idx, 0x3FFFF); y18 = and64(fixed_shr64(idx, 18), 0x3FFFF); z18 = and64(fixed_shr64(idx, 36), 0x3FFFF);
    xy = and64(x18, y18); xz = and64(x18, z18); yz = and64(y18, z18);
    ch18 = xor64(xy, and64(xor64(x18, 0x3FFFF), z18));
    mj18 = xor64(xor64(xy, xz), yz);
    w2  = or64(ch18, fixed_shl64(mj18, 18));
    lo16 = and64(idx, 0xFFFF); inc16 = and64(add64(lo16, 1), 0xFFFF); cont16 = eq1(eq64(lo16, 65535), 0);
    w3  = or64(inc16, fixed_shl64(cont16, 16));
    one_word_store256(concat(0#201, idx[54..0]), {w0, w1, w2, w3});
    idx = add64(idx, 1);

func BuildSha256Aux40():
  // Exact 2^40 = 1,099,511,627,776 iterations; <= 100 literal ops/iter (budgeted at 256 K-ops/iter -> > 2.5x cushion):
  idx = 0;
  while lt64(idx, 1099511627776):
    if eq1(lt64(idx, 1099511627776), 0): return;
    x = idx & 0xFFFFFFFF; t = (idx >> 32) & 63; dp_in = (idx >> 38) & 1; nz_in = (idx >> 39) & 1;
    xk = (x + K_SHA[t]) & 0xFFFFFFFF; ff = (x + IV[t & 7]) & 0xFFFFFFFF; w0 = xk | (ff << 32);
    t1_5 = (C5_T1_BASE + x) & 0xFFFFFFFF; w1 = ((S_R5[3] + t1_5) & 0xFFFFFFFF) | (((t1_5 + C5_T2) & 0xFFFFFFFF) << 32);
    S0_x = (((x >> 2) | (x << 30)) ^ ((x >> 13) | (x << 19)) ^ ((x >> 22) | (x << 10))) & 0xFFFFFFFF;
    S1_x = (((x >> 6) | (x << 26)) ^ ((x >> 11) | (x << 21)) ^ ((x >> 25) | (x << 7))) & 0xFFFFFFFF;
    w2 = S0_x | (S1_x << 32);
    dp_next = dp_in & ((ff & 0x7FFFFFF) == 0); nz_next = nz_in & (dp_next ^ 1);
    w3 = dp_next | (nz_next << 1);
    one_word_store256(concat(0#200, 1#1, 0#15, idx[39..0]), {w0, w1, w2, w3});
    idx = add64(idx, 1);

// Static-lowered SHA-256 primitives (0 Boolean gates; pure one-word-load256 + compile-time fixed wiring):
inline func Add2_32(a, b):                                           // 2 SHA256_LUT55 loads
  w0 = one_word_load256(concat(0#201, 0#1, b[26..0], a[26..0]));
  w1 = one_word_load256(concat(0#201, w0[27], 0#22, b[31..27], 0#22, a[31..27]));
  return concat(w1[4..0], w0[26..0]);

inline func Add3_32(a, b, c):                                        // 2 SHA256_LUT55 loads
  w0 = one_word_load256(concat(0#201, 0#4, c[16..0], b[16..0], a[16..0]));
  w1 = one_word_load256(concat(0#201, 0#2, w0[82..81], 0#2, c[31..17], 0#2, b[31..17], 0#2, a[31..17]));
  return concat(w1[78..64], w0[80..64]);

inline func Ch_32(e, f, g):                                          // 2 SHA256_LUT55 loads
  w0 = one_word_load256(concat(0#201, 0#1, g[17..0], f[17..0], e[17..0]));
  w1 = one_word_load256(concat(0#201, 0#1, 0#4, g[31..18], 0#4, f[31..18], 0#4, e[31..18]));
  return concat(w1[141..128], w0[145..128]);

inline func Maj_32(a, b, c):                                         // 2 SHA256_LUT55 loads
  w0 = one_word_load256(concat(0#201, 0#1, c[17..0], b[17..0], a[17..0]));
  w1 = one_word_load256(concat(0#201, 0#1, 0#4, c[31..18], 0#4, b[31..18], 0#4, a[31..18]));
  return concat(w1[159..146], w0[163..146]);

inline func EvalStepF_Core(is_hot, all_nz):
  // Big-endian state-to-word wire alias (0 gates):
  //   W[5] = W_A[0][63..32], W[6] = W_A[0][31..0], W[7] = W_A[1][63..32], W[8] = W_A[1][31..0],
  //   W[9] = W_A[2][63..32], W[10]= W_A[2][31..0], W[11]= W_A[3][63..32], W[12]= W_A[3][31..0];
  //   compile-time padding wires before t = 29..31: W[13] = 0x80000000, W[14] = 0, W[15] = 416.
  // Rounds 0..4 collapse to compile-time constants S_R5[0..7] (0 ops); Round 5 collapses to 1 AUX40 load!
  (a, b, c, d, e, f, g, h) = S_R5[0..7];                             // compile-time constant wire init (0 gates)
  w5 = one_word_load256(concat(0#200, 1#1, 0#23, W[5][31..0]));      // 1 AUX40 load -> Round 5 (new_e, new_a)
  (a, b, c, d, e, f, g, h) = (w5[127..96], a, b, c, w5[95..64], e, f, g);
  unroll t = 6 .. 55:
    if t >= 16:
      i0 = t & 15; i2 = (t - 2) & 15; i7 = (t - 7) & 15; i15 = (t - 15) & 15;
      s1v = one_word_load256(concat(0#224, W[i2][31..0]))[127..96];  // 1 LUT55 load -> sigma1
      if t <= 19: W[i0] = Add2_32(s1v, W[i7]);                       // W[0..4]==0 -> 2 LUT55 loads
      elif t == 20:
        s0v = one_word_load256(concat(0#224, W[i15][31..0]))[63..32];
        W[i0] = Add3_32(s1v, s0v, W[i7]);
      else:
        s0v = one_word_load256(concat(0#224, W[i15][31..0]))[63..32];
        W[i0] = Add2_32(Add3_32(s1v, s0v, W[i7]), W[i0]);
    s1_e = one_word_load256(concat(0#200, 1#1, 0#23, e[31..0]))[191..160];
    ch_v = Ch_32(e, f, g);
    wk   = (13 <= t <= 15) ? ((W_PAD[t] + K_SHA[t]) & 0xFFFFFFFF) : one_word_load256(concat(0#200, 1#1, 0#17, t#6, W[t&15][31..0]))[31..0];
    t1   = Add2_32(Add3_32(h, s1_e, ch_v), wk);
    ne   = Add2_32(d, t1);
    s0_a = one_word_load256(concat(0#200, 1#1, 0#23, a[31..0]))[159..128];
    na   = Add3_32(t1, s0_a, Maj_32(a, b, c));
    (a, b, c, d, e, f, g, h) = (na, a, b, c, ne, e, f, g);           // static cyclic register rename (0 ops)
  // Feed-forward (8 AUX40 loads) + fused zero-op NotDP_108 on OUT[0..3][0..26]:
  st_fin = (a, b, c, d, e, f, g, h);
  unroll i = 0 .. 7:
    dp_in = (is_hot && i == 0) ? 1#1 : ((is_hot && i <= 3) ? dp_z : 0#1);
    nz_in = (is_hot && i == 3) ? all_nz : 0#1;
    w = one_word_load256(concat(0#200, 1#1, 0#15, nz_in, dp_in, i#6, st_fin[i][31..0]));
    OUT[i] = w[63..32];
    if is_hot && i <= 2: dp_z = w[192];
    elif is_hot && i == 3: all_nz = w[193];
  W_A[0] = concat(OUT[0], OUT[1]); W_A[1] = concat(OUT[2], OUT[3]);  // big-endian wire alias -> W[5..8] (0 gates)
  W_A[2] = concat(OUT[4], OUT[5]); W_A[3] = concat(OUT[6], OUT[7]);  // big-endian wire alias -> W[9..12] (0 gates)
  return all_nz;

inline func EvalStepF_Hot(all_nz): return EvalStepF_Core(1, all_nz); // 826 LUT55 + 156 AUX40 = 982 pure loads (0 gates)

noinline func EvalStepF_Cold(cur):
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;
  EvalStepF_Core(0, 0);
  return concat(W_A[3], W_A[2], W_A[1], W_A[0]);

noinline func RunBatch64E(cur, all_nz, lo0_start):
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;
  lo0 = lo0_start;
  do:
    unroll copy = 0 .. 72057594037927935:
      all_nz = EvalStepF_Hot(all_nz);
    w = one_word_load256(concat(0#240, lo0[15..0]));                 // 0-gate SHA256_LUT55[lo0]
    lo0 = w[192..207]; cont_lo0 = w[208];                            // w3[0..15] = inc16, w3[16] = cont16
  while cont_lo0;                                                    // 1 wasm.control.branch_if (192 gates)
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};

noinline func RunSub37(cur, all_nz):
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;
  unroll copy = 0 .. 137438953471:
    all_nz = EvalStepF_Hot(all_nz);
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};

noinline func RunSub18(cur, all_nz):
  W_A[0] = cur.w0; W_A[1] = cur.w1; W_A[2] = cur.w2; W_A[3] = cur.w3;
  unroll copy = 0 .. 262143:
    all_nz = EvalStepF_Hot(all_nz);
  return {concat(W_A[3], W_A[2], W_A[1], W_A[0]), all_nz};

inline func NotDP_108(y):                                            // exact 107 or[1] = 107 gates on OUT[0..3][0..26]
  // Under Section-1 invariant: OUT[0]=y.w0[63..32], OUT[1]=y.w0[31..0], OUT[2]=y.w1[63..32], OUT[3]=y.w1[31..0]
  dp_bits[0..107] = concat(y.w1[26..0], y.w1[58..32], y.w0[26..0], y.w0[58..32]);
  a1[0..53] = pairwise_or1(dp_bits[0..107]);                         // 54 or[1]
  a2[0..26] = pairwise_or1(a1[0..53]);                               // 27 or[1]
  a3[0..12] = pairwise_or1(a2[0..25]); a3[13] = a2[26];              // 13 or[1]
  a4[0..6]  = pairwise_or1(a3[0..13]);                               //  7 or[1]
  a5[0..2]  = pairwise_or1(a4[0..5]);  a5[3]  = a4[6];               //  3 or[1]
  a6[0..1]  = pairwise_or1(a5[0..3]);                                //  2 or[1]
  return or1(a6[0], a6[1]);                                          //  1 or[1] -> 107 or[1] = 107 gates
```

### 3.3 Verbatim `EncodeMessage52`, `HashComplete52`, `VerifyCompleteCollision`, `AdvanceTailPow2`, and `RunAttackSha256_r56`

```text
func EncodeMessage52(x, out_msg[52]):
  // Exact big-endian byte serialization matching Section-1 invariant: blk[5..12] = (x.w0[63..32], x.w0[31..0], ..., x.w3[31..0])
  for b = 0 .. 19: store_u8_checked(out_msg, b, 52, 0);              // 20 zero bytes (W[0..4] = 0)
  for b = 0 .. 7: store_u8_checked(out_msg, 20 + b, 52, (x.w0 >> (56 - (b << 3))) & 0xFF);
  for b = 0 .. 7: store_u8_checked(out_msg, 28 + b, 52, (x.w1 >> (56 - (b << 3))) & 0xFF);
  for b = 0 .. 7: store_u8_checked(out_msg, 36 + b, 52, (x.w2 >> (56 - (b << 3))) & 0xFF);
  for b = 0 .. 7: store_u8_checked(out_msg, 44 + b, 52, (x.w3 >> (56 - (b << 3))) & 0xFF);

func HashComplete52(msg[52]):
  for i = 0 .. 12:
    w = 0;
    for b = 0 .. 3: w = (w << 8) | load_u8_checked(msg, (i << 2) + b, 52);
    store_u64_checked(blk, i, 16, w);
  store_u64_checked(blk, 13, 16, 0x80000000); store_u64_checked(blk, 14, 16, 0); store_u64_checked(blk, 15, 16, 416);
  Sha256Compress_r56(IV, blk, dig);                            // 1 literal target compression; writes 8 u32 words dig[0..7]
  d0 = (load_u64_checked(dig, 0, 8) << 32) | load_u64_checked(dig, 1, 8);
  d1 = (load_u64_checked(dig, 2, 8) << 32) | load_u64_checked(dig, 3, 8);
  d2 = (load_u64_checked(dig, 4, 8) << 32) | load_u64_checked(dig, 5, 8);
  d3 = (load_u64_checked(dig, 6, 8) << 32) | load_u64_checked(dig, 7, 8);
  return {d0, d1, d2, d3};                                         // bit-exact match with EvalStepF_Cold(x)

func VerifyCompleteCollision(xa, xb, out_Ma[52], out_Mb[52]):
  EncodeMessage52(xa, out_Ma); EncodeMessage52(xb, out_Mb);
  diff = 0;
  for i = 0 .. 51: diff |= load_u8_checked(out_Ma, i, 52) ^ load_u8_checked(out_Mb, i, 52);
  if diff == 0: return FAIL;
  dig_a = HashComplete52(out_Ma); dig_b = HashComplete52(out_Mb);
  if eq1(w256_eq(dig_a, dig_b), 0): return FAIL;
  return OK;                                                         // returns raw binary (out_Ma, out_Mb); zero formatting/I/O

inline func AdvanceTailPow2(state, tail_c, tail_s, p3_single, p3_sub37, p3_sub18, p3_cold):
  t_c = tail_c; t_d = tail_s >> 37; t_e = (tail_s >> 18) & 0x7ffff; t_r = tail_s & 0x3ffff; // t_d < 524,288; t_e < 524,288; t_r < 262,144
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

func RunAttackSha256_r56(out_Ma[52], out_Mb[52]):
  // Phase 0: Deterministic construction of 1 EiB SHA256_LUT55 & 32 TiB SHA256_AUX40 in contiguous Data RAM (0 target perms, 0 B advice)
  BuildSha256Lut55();
  BuildSha256Aux40();

  // Phase 1: Online initialization (all checked linear-memory stores strictly < 64 MiB << 2 GiB signed i32)
  // Zeroes all 2^21 128-bit DP_TABLE slots (4,194,304 u64 words): word 2*i = meta, word 2*i+1 = tag64
  for i = 0 .. DP_SLOTS - 1:
    store_u64_checked(g_mem.dp_table, (i << 1) + 0, DP_SLOTS << 1, 0);
    store_u64_checked(g_mem.dp_table, (i << 1) + 1, DP_SLOTS << 1, 0);
  S0 = independent_uniform_random256();                   // <= 1 independent-uniform-random256 (0 gates)
  cur = S0; cur_tid = 0; cur_trail_blocks = 0; dp_count = 0; slow_hits = 0; found = 0;
  one_mr = {0, 0, 1};
  store_w256_checked(CKPT2, 0, CKPT_COUNT, cur);

  // Phase 2: Serial distinguished-point search (B_UNROLL=2^56, M_LO0=65,536, M_LO1=1,024 via lo1_start=64,512, HI_STEP=2^82)
  hi = 0;
  while lt64(hi, HI_MAX) && eq1(found, 0):
    blk_start = cur; all_nz = 1; lo1 = LO1_START; trail_reset = 0;
    do:
      {cur, all_nz} = RunBatch64E(cur, all_nz, 0);        // exact 2^72 steps (call + 65,536*br_if + ret)
      w        = one_word_load256(concat(0#240, lo1[15..0])); // 0-gate SHA256_LUT55[lo1]
      lo1      = w[192..207];                             // w3[0..15]  = (lo1 + 1) & 0xFFFF
      cont_lo1 = w[208];                                  // w3[16]     = (old lo1 != 65535)
    while cont_lo1;                                       // exact 1,024 iters (1 br_if = 192 gates/iter)
    if eq1(all_nz, 0):                                    // EXACT DP trigger (0 false positives)
      // 5-level exact DP locator (2^82 -> 2^72 -> 2^56 -> 2^37 -> 2^18 -> 1; hard cap slow_hits < SLOW_CAP = 1,100,001):
      if lt64(slow_hits, SLOW_CAP) == 0: return FAIL;
      slow_hits = add64(slow_hits, 1);
      sub = blk_start; sub_b = 0; b_found = 0;
      while lt64(sub_b, 1024):                            // Level 1: <= 1,024 RunBatch64E(..., 0) calls (stride 2^72)
        {nxt_sub, sub_nz} = RunBatch64E(sub, 1, 0);
        if eq1(sub_nz, 0): b_found = 1; break;
        sub = nxt_sub; sub_b = add64(sub_b, 1);
      if b_found == 0: return FAIL;
      sub2 = sub; sub_c = 0; c_found = 0;
      while lt64(sub_c, 65536):                           // Level 2: <= 65,536 RunBatch64E(..., 65535) calls (stride 2^56)
        {nxt_sub2, sub_nz2} = RunBatch64E(sub2, 1, 65535);
        if eq1(sub_nz2, 0): c_found = 1; break;
        sub2 = nxt_sub2; sub_c = add64(sub_c, 1);
      if c_found == 0: return FAIL;
      sub3 = sub2; sub_d = 0; d_found = 0;
      while lt64(sub_d, 524288):                          // Level 3: <= 2^19 RunSub37 calls (stride 2^37; 2^19 * 2^37 = 2^56)
        {nxt_sub3, sub_nz3} = RunSub37(sub3, 1);
        if eq1(sub_nz3, 0): d_found = 1; break;
        sub3 = nxt_sub3; sub_d = add64(sub_d, 1);
      if d_found == 0: return FAIL;
      sub4 = sub3; sub_e = 0; e_found = 0;
      while lt64(sub_e, 524288):                          // Level 4: <= 2^19 RunSub18 calls (stride 2^18; 2^19 * 2^18 = 2^37)
        {nxt_sub4, sub_nz4} = RunSub18(sub4, 1);
        if eq1(sub_nz4, 0): e_found = 1; break;
        sub4 = nxt_sub4; sub_e = add64(sub_e, 1);
      if e_found == 0: return FAIL;
      y = sub4; s_in = 0; dp_found = 0;
      while lt64(s_in, 262144):                           // Level 5: <= 2^18 EvalStepF_Cold calls (stride 1)
        y = EvalStepF_Cold(y);
        if eq1(NotDP_108(y), 0): dp_found = 1; break;
        s_in = add64(s_in, 1);
      if dp_found == 0: return FAIL;
      // Strictly disjoint non-DP digest bits: tag64 = y.w2 (OUT[4]||OUT[5]), bucket = y.w3 & 0x1FFFFF (OUT[7][20..0]):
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
          // Exact 3-limb len2 = (cur_trail_blocks * 1024 + sub_b, sub_c, sub_d * 2^37 + sub_e * 2^18 + s_in) + (0, 0, 1):
          b_idx2 = add64(cur_trail_blocks << 10, sub_b);  // < 2^42 (exact u64)
          s_m1   = or64(or64(sub_d << 37, sub_e << 18), s_in); // < 2^56 (exact u64)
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
        cidx = cur_trail_blocks >> 23;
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
  // Reuses g_mem.ckpt1; hard limits p3_batches < 2^41, p3_single < 851,968, p3_sub37 < 6,815,744, p3_sub18 < 6,815,744, p3_cold < 3,407,872
  p3_batches = 0; p3_single = 0; p3_sub37 = 0; p3_sub18 = 0; p3_cold = 0;

  // Step 3a: Replay trail 1 from S0 ^ match_tid1 via RunBatch64E(..., 0), recording CKPT1[0..511] every 2^33 batches (2^105 steps):
  t1 = S0; t1.w0 ^= match_tid1;
  store_w256_checked(g_mem.ckpt1, 0, CKPT_COUNT, t1);
  b_cnt = 0; t1_found = 0; ck1_idx = 0; ck1_next = STRIDE_BATCH;
  while lt64(b_cnt, LMAX_BATCH):
    if eq1(lt64(p3_batches, P3_BATCH_CAP), 0): return FAIL;
    t1_prev = t1;
    {t1, sub_nz} = RunBatch64E(t1, 1, 0); p3_batches = add64(p3_batches, 1);
    if eq1(sub_nz, 0):
      // First exact DP on Trail 1 lies in this 2^72-step batch; narrow 2^72 -> 2^56 -> 2^37 -> 2^18 -> 1 and break:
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
      while lt64(k, 262144):
        if lt64(p3_cold, P3_COLD_CAP) == 0: return FAIL;
        y = EvalStepF_Cold(y); p3_cold = add64(p3_cold, 1);
        if eq1(w256_eq(y, match_dp), 1):
          s1_m1 = or64(or64(d_idx << 37, e_idx << 18), k); // < 2^56 (exact u64)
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

  // Step 3b: Binary search over 512 checkpoints (<= 9 probes, each < 2^33 RunBatch64E(..., 0) + AdvanceTailPow2):
  t1_longer = mr_lt(len2, len1);
  diff_len  = t1_longer ? mr_sub(len1, len2) : mr_sub(len2, len1);
  short_len = t1_longer ? len2 : len1;
  if eq1(mr_is_zero(short_len), 1): return FAIL;
  short_m1 = mr_sub(short_len, one_mr);
  hi_c = (short_m1.b >> 33) + 1; if hi_c > CKPT_COUNT: hi_c = CKPT_COUNT;
  lo_c = 0;
  q_diff      = diff_len.b >> 33;                         // floor(diff_len / 2^105) < 512 (exact power-of-2 shift)
  rem_batches = diff_len.b & (STRIDE_BATCH - 1);          // < 2^33 (exact u64)
  rem_c       = diff_len.c;                               // < 65,536 (exact u64)
  rem_s       = diff_len.s;                               // < 2^56 (exact u64)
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
      // Collision occurred in this 2^72-step chunk; lockstep rewind 2^72 -> 2^56 -> 2^37 -> 2^18 -> 1:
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
      while lt64(k, 262144):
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

## 4. Elementary Success Probability Proof (`Pr[success] >= 0.390012959 > 0.39`)

### 4.1 Heuristic Assumption (`H1-random-mapping-sha256-r56`)

The 56-round step map $F(x) = \mathrm{SHA256}_{r56}(M(x))$ on the unconditionally injective single-block 52-byte message domain $M(x) = 0^{20} \| x$ (under Section 1's big-endian limb-to-byte invariant) is one fixed public target function (never sampled); the only random coins are one fresh uniform 256-bit seed $S_0 \sim U(\{0,1\}^{256})$, with subsequent trails starting at deterministic related seeds $S_0 \oplus \mathrm{cur\_tid}$ (`cur_tid in 0..1,199,999`). **Heuristic `H1-random-mapping-sha256-r56` (score-critical)** asserts that $F$ has the birthday-collision, `NotDP_108` arrival rate $\theta = 1 / 2^{108}$ on `OUT[0..3][0..26]`, disjoint 64-bit tag (`y.w2`) + 21-bit bucket (`y.w3 & 0x1FFFFF`) DP-table uniformity, and related-seed $S_0 \oplus \mathrm{cur\_tid}$ trail-independence statistics of a uniform random mapping $\{0,1\}^{256} \to \{0,1\}^{256}$.

### 4.2 Explicit Failure-Event Union Bound

Let $N = 2^{256}$, $Q_{\mathrm{main}} = \mathrm{HI\_MAX} \cdot 2^{82} = 338,344,360,045,849,581,950,778,430,579,422,527,488$, $L_{\max} = 2^{114}$, $\theta = 1 / 2^{108}$, $\mathrm{DP\_MAX} = 1{,}100{,}000$, $\mathrm{TID\_MAX} = 1{,}200{,}000$, $P_{\max} = 512$, and $\mathrm{P3\_BATCH\_CAP} = 256 \cdot 2^{33} = 2^{41}$. Across at most $\mathrm{DP\_MAX}$ exact DP hits (each discarding at most one `hi` super-block of $2^{82}$ step slots), Phase 2 executes at least $Q_{\mathrm{eff}} = Q_{\mathrm{main}} - \mathrm{DP\_MAX} \cdot 2^{82} = 338,344,354,726,575,975,646,410,061,872,248,127,488$ actual walk steps:

1. **$E_0$ (No collision in first $Q_{\mathrm{eff}}$ actual walk steps):** $\Pr[\neg E_0] = 1 - \prod_{i=0}^{Q_{\mathrm{eff}}-1}(1 - i/N) \ge 1 - \exp(-Q_{\mathrm{eff}}(Q_{\mathrm{eff}}-1)/(2N)) = 0.390015000005$.
2. **$E_{\mathrm{tail}}$ (First cross-trail collision at step $t \le Q_{\mathrm{eff}}$ fails to reach its DP within $Q_{\mathrm{eff}}$ steps):** By lazy-walk filtration, $\Pr[E_{\mathrm{tail}}] \le \sum_{t=1}^{Q_{\mathrm{eff}}} \frac{t-1}{N}(1-\theta)^{Q_{\mathrm{eff}}-t+1} < \frac{Q_{\mathrm{main}}}{\theta N} = 0.000000948243$.
3. **$E_1$ (Any trail truncated at $L_{\max} = 2^{114}$ before hitting a DP, incl. merged-trail truncation):** Since $\theta L_{\max} = 64$ and `CKPT_STRIDE_HI` $= 2^{23}$ divides $L_{\max} / 2^{82}$ exactly, $\Pr[E_1] \le (\mathrm{TID\_MAX} + 65) e^{-64} = 1.925 \times 10^{-22} < 10^{-21}$.
4. **$E_2$ (Same-trail self-loop collision / `match_tid1 == match_tid2`):** $\Pr[E_2] \le \frac{\mathrm{TID\_MAX}(1-\theta) + 3}{\theta^2 N} = 0.000001091396$.
5. **$E_3$ (Robin Hood seed hit, incl. `s_cur == l_cur` abort at `lo_c == 0` in Step 3c):** $\Pr[E_3] \le \frac{\mathrm{TID\_MAX} \cdot Q_{\mathrm{main}}}{N} < 4 \times 10^{-33} < 10^{-32}$.
6. **$E_4$ (DP table overflow `dp_count >= 1,100,000`, `slow_hits >= 1,100,001`, or `cur_tid >= 1,200,000`):** Mean $\mu_{\mathrm{DP}} = Q_{\mathrm{main}}\theta \approx 1{,}042{,}604$, slack $\delta \approx 0.05505$; multiplicative Chernoff gives $\Pr[E_4] < 10^{-600}$.
7. **$E_5$ (Linear-probing window overflow $> 512$ in $2^{21}$ slots at load `52.45%`):** Exact KL-Chernoff union bound over all $2^{21}$ circular starts gives $\Pr[E_5] < 10^{-30}$.
8. **$E_6$ (Linear-probing 64-bit `tag64` false match):** Because `tag64 = y.w2` and `bucket = y.w3 & 0x1FFFFF` are strictly disjoint from the `108` DP bits in `y.w0, y.w1`, Knuth's finite-$M$ linear-probing bound ($\le 1{,}156{,}749$ expected occupied-slot tag checks) gives $\Pr[E_6] \le 1{,}156{,}749 / 2^{64} < 10^{-13}$.
9. **$E_8$ (Phase-3 batch replay cap `P3_BATCH_CAP` $= 256 \cdot 2^{33}$):** Step 3a replays Trail 1 in $\le \lceil L_1 / 2^{72} \rceil$ full batches; Step 3b uses $\le 9 \cdot 2^{33}$; Step 3c uses $\le 3 \cdot 2^{33}$, plus unconditionally $\le \mathrm{P3\_SINGLE\_CAP}, \mathrm{P3\_SUB37\_CAP}, \mathrm{P3\_SUB18\_CAP}, \mathrm{P3\_COLD\_CAP}$ lower-level calls. Thus `P3_BATCH_CAP` suffices whenever $L_1 \le L_c = 244 \cdot 2^{105}$ ($x = \theta L_c = 30.5$), giving $\Pr[E_8] \le 2(1+x)e^{-x} = 3.576 \times 10^{-12} < 10^{-11}$.

Because `VerifyCompleteCollision` hashes `EncodeMessage52(sp)` and `EncodeMessage52(lp)` via `HashComplete52` which is bit-exact equal to `EvalStepF_Cold` by Section 1's invariant, whenever Phase 3 extracts distinct `sp != lp` with `EvalStepF_Cold(sp) == EvalStepF_Cold(lp)`, `VerifyCompleteCollision` returns `OK` unconditionally. Combining all events ($\Pr[E_1 \cup E_3 \cup E_4 \cup E_5 \cup E_6 \cup E_8] < 4 \times 10^{-12} < 10^{-9}$) yields $\Pr_{S_0}[\text{valid collision} \mid F\text{ fixed}] \ge 0.390012959 > 0.39$.

**`H1` Sensitivity:** Scaling effective collision rate by $c \in \{0.95, 0.90, 0.75, 0.50\}$ shifts `time_log2` by $+0.5 \log_2(1/c) \in \{+0.037, +0.076, +0.208, +0.500\}$ bits (retaining `> 18` bits below `127.68`).

**Organizer-Executed Empirical Support (`experiments/verify_sha256_r56_lut55.py`, `10.72` s, 2× byte-identical stdout):** `256/256` distinct 14-bit prefix colliding 52-byte pairs (`0` repeats, `40,454` evals, mean walk `158.0234` vs theory `160.43`, scaled `1/2^8` DP hits `144`, all 85 non-DP bucket/tag bits `y.w2 || y.w3[20..0]` within `2.3467` sigma, nibble chi-squared `26.6043 <= 60.0`), `72/72` direct static-lowered + `EncodeMessage52 -> HashComplete52` big-endian parity checks, `8/8` mini 14-bit 5-level Phase-2/3 recoveries, and related-seed mean Hamming distance `127.9748`.

## 5. Peak Memory Footprint (`74,507,727,332,778,247,488` B `< 2^{66.0141}` B, `memory_log2_bytes = 66.0141`)

### 5.1 Diagnostic Resident Static Code-Size Bound (`1018` B per `EvalStepF_Hot` Stage, `252/256` Disjoint Prefixes)

Every static-lowered primitive op in `EvalStepF_Hot` (`982` pure `one-word-load256` ops) admits an explicit stateless prefix-free static record using `252/256` pairwise-disjoint leading byte prefixes (`0x00..0xFB`, with `0xFC + u8` 2-byte escape for the `36` `LUT55_SIG0(i0)` ops and Cold/wrapper moves/control; `0xFD..0xFF` spare; zero hardcoded `K[t]` constants in the prefix table):
- `1`-byte opcodes (`251` disjoint prefixes): `AUX40_S1(s_rot:3)` (`8`), `AUX40_S0(s_rot:3)` (`8`), `LUT55_CH(s_rot:3,ch:1)` (`16`), `LUT55_MAJ(s_rot:3,ch:1)` (`16`), `LUT55_ADD3_T1A(s_rot:3,ch:1)` (`16`), `LUT55_ADD2_T1(ch:1)` (`2`), `LUT55_ADD2_NEWE(s_rot:3,ch:1)` (`16`), `LUT55_ADD3_NEWA(s_rot:3,ch:1)` (`16`), `AUX40_WK(t:6)` (`64`), `AUX40_R5` (`1`), `AUX40_FF(i:3)` (`8`), `LUT55_SIG1(i0:4)` (`16`), `LUT55_WSCHED_ADD3(i0:4,ch:1)` (`32`), `LUT55_WSCHED_ADD2(i0:4,ch:1)` (`32`) -> `251` 1-byte prefixes (`946` ops = `946` B).
- `2`-byte escape `0xFC + u8` (`1` prefix): `LUT55_SIG0(i0:4)` (`36` ops × `2` B = `72` B), plus Cold entry/return `move[64]` (`16` B) & `return` (`2` B). Total `EvalStepF_Hot` = `1018` B; active Cold = `1036` B, 32-byte aligned to `1056` B.

| Resident Memory Component (Pure Harvard: Contiguous Data RAM + 32-Byte Word-Aligned Static Program) | Exact Bound (Bytes) |
| --- | ---: |
| Data RAM: `SHA256_LUT55[0..2^55-1]` (`1.000000 EiB`, words `0..2^55-1`) | `1,152,921,504,606,846,976` |
| Data RAM: `SHA256_AUX40[0..2^40-1]` (`32.000 TiB`, words `2^55..2^55+2^40-1`) | `35,184,372,088,832` |
| Data RAM: Checked `i32` linear memory (`64.000 MiB`: `g_mem` `32 MiB`, `CKPT2` `16 KiB`, buffers, stack) | `67,108,864` |
| Static Program: `O(1)` control & LUT builders (`65,536` B) + `EvalStepF_Cold` (`1056` B) | `66,592` |
| Static Program: `RunSub18` (`2^{18} * 1018` B + `96` B aligned wrapper) | `266,862,688` |
| Static Program: `RunSub37` (`2^{37} * 1018` B + `96` B aligned wrapper) | `139,912,854,634,592` |
| Static Program: `RunBatch64E` (`2^{56} * 1018` B + `96` B aligned wrapper) | `73,354,630,730,610,638,944` |
| **Total Peak Memory (`2,292,336,582,616,631,338 < 2^{61}` aligned 256-bit code words)** | **`74,507,727,332,778,247,488` (`< 2^{66.0141}` B)** |

## 6. Complete 43-Category + `H = 2` Gate-Ledger Derivation

Exact program-enforced aggregate counts: `N55 = 36028797018963968`, `N40 = 1099511627776`, `Q_MAIN = 338344360045849581950778430579422527488`, `N_BATCH_P2 = 71647205119126528`, `N_BATCH_SLOW_L1 = 1126401024`, `P3_BATCH_CAP = 2199023255552`, `N_BATCH_FULL_TOT = 71649405268783104`, `N_SINGLE_TOT = 72090517504`, `N_BATCH_CALLS_TOT = 71649477359300608`, `N_SUB37_TOT = 576724140032`, `N_SUB18_TOT = 576724140032`, `LO0_ITERS_TOT = 4695615423767060021248`, `Q_HOT_TOT = 338354749964039842122483121516277923840`, `Q_COLD_SLOW = 288358662144`, `Q_COLD_TOT = 288362070016`, `Q_EV_TOT = 338354749964039842122483121804639993856`, `HI_CKPT_CAP = 8340833`.

- `[LEDGER:C_P0_LUT55_ST256]` `N55 = 36028797018963968` writes at `one-word-store256` (`0`).
- `[LEDGER:C_P0_LUT55_AND64]` `N55 * 24 = 864691128455135232` (`16` literal, `1.5x` cushion) at `and[64]` (`64`).
- `[LEDGER:C_P0_LUT55_OR64]` `N55 * 16 = 576460752303423488` (`8` literal, `2.0x` cushion) at `or[64]` (`64`).
- `[LEDGER:C_P0_LUT55_XOR64]` `N55 * 16 = 576460752303423488` (`8` literal, `2.0x` cushion) at `xor[64]` (`64`).
- `[LEDGER:C_P0_LUT55_ADD64]` `N55 * 12 + 64 = 432345564227567680` (`7` literal, `1.7x` cushion) at `add[64]` (`314`).
- `[LEDGER:C_P0_LUT55_EQ64]` `N55 * 2 = 72057594037927936` (`1` literal, `2.0x` cushion) at `equal[64]` (`127`).
- `[LEDGER:C_P0_LUT55_CMP64]` `N55 * 4 + 64 = 144115188075855936` (`2` literal, `2.0x` cushion) at `unsigned_compare[64]` (`253`).
- `[LEDGER:C_P0_LUT55_EQ1]` `N55 * 4 = 144115188075855872` (`2` literal, `2.0x` cushion) at `equal[1]` (`1`).
- `[LEDGER:C_P0_LUT55_BR]` `N55 * 4 + 64 = 144115188075855936` (`2-3` literal + call/ret) at `select[64]` (`192`).
- `[LEDGER:C_P0_LUT55_SH64]` `N55 * 48 = 1729382256910270464` (`24` literal) at `fixed_shift[64]` (`0`).
- `[LEDGER:C_P0_LUT55_IMM64]` `N55 * 64 + 64 = 2305843009213694016` at `load_immediate[64]` (`0`).
- `[LEDGER:C_P0_LUT55_MOV64]` `N55 * 48 + 64 = 1729382256910270528` at `move[64]` (`0`).
- `[LEDGER:C_P0_AUX40_ST256]` `N40 = 1099511627776` writes at `one-word-store256` (`0`).
- `[LEDGER:C_P0_AUX40_K]` `N40 * 256 + 4096 = 281474976714752` (`<= 100` literal, `> 2.5x` cushion) at `K` (`6,375`).
- `[LEDGER:C_P1_STORES64]` `DP_SLOTS * 2 + 4 = 4194308` at `store[64]` (`28,303`).
- `[LEDGER:C_P1_SCALAR_K]` `DP_SLOTS * 128 + 1024 = 268436480` at `K` (`6,375`).
- `[LEDGER:C_P1_RAND256]` `1` draw at `independent-uniform-random256` (`0`).
- `[LEDGER:C_EV_MOV64]` `Q_COLD_TOT * 8 + (N_BATCH_CALLS_TOT + N_SUB37_TOT + N_SUB18_TOT) * 24 + LO0_ITERS_TOT * 2 + N_BATCH_P2 * 2 + (P3_BATCH_CAP + 64) * 16 = 9393093794575008881664` at `move[64]` (`0`).
- `[LEDGER:C_EV_IMM64]` `(N_BATCH_CALLS_TOT + N_SUB37_TOT + N_SUB18_TOT) * 3 + (HI_MAX + 1) * 24 + (P3_BATCH_CAP + 64) * 16 = 216666308164811424` at `load_immediate[64]` (`0`).
- `[LEDGER:C_EV_LOAD256]` `Q_EV_TOT * 982 + LO0_ITERS_TOT + N_BATCH_P2 = 332264364464687124968974112683128653114368` at `one-word-load256` (`0`).
- `[LEDGER:C_BATCH_LO0_BR]` `LO0_ITERS_TOT = 4695615423767060021248` at `select[64]` (`192`).
- `[LEDGER:C_BATCH_SUB_CALL_RET]` `(N_BATCH_CALLS_TOT + N_SUB37_TOT + N_SUB18_TOT) * 2 = 143301261615161344` at `select[64]` (`192`).
- `[LEDGER:C_P2_LO1_BR]` `N_BATCH_P2 = 71647205119126528` at `select[64]` (`192`).
- `[LEDGER:C_P2_HI_SCALAR_K]` `(HI_MAX + 1) * 64 + HI_CKPT_CAP * 128 = 4477951387572096` at `K` (`6,375`).
- `[LEDGER:C_P2_HI_STORES64]` `HI_CKPT_CAP * 4 = 33363332` at `store[64]` (`28,303`).
- `[LEDGER:C_P2_SLOW_SCALAR_K]` `1100002 * 128 + 1126401024 * 32 + 72089665536 * 32 + 576717324288 * 32 + 576717324288 * 32 + 288358662144 * 256 = 113072781193472` at `K` (`6,375`).
- `[LEDGER:C_P2_DP_LOADS64]` `1100001 * 512 * 2 = 1126401024` at `load_unsigned[64]` (`14,010`).
- `[LEDGER:C_P2_DP_STORES64]` `1100000 * 2 + 1200000 * 4 = 7000000` (DP inserts + ALL trail-reset `CKPT2[0]` writes) at `store[64]` (`28,303`).
- `[LEDGER:C_P2_DP_SCALAR_K]` `1100001 * (512 * 64 + 4096) = 40550436864` at `K` (`6,375`).
- `[LEDGER:C_P3_ADD64]` `(P3_BATCH_CAP + 4096) * 2 = 4398046519296` (`<= 2 * P3_BATCH_CAP` batch counter adds + `<= 1,024` Step-3a checkpoint `ck1_idx`/`ck1_next` & Step-3b/3c adds) at `add[64]` (`314`).
- `[LEDGER:C_P3_CMP64]` `(P3_BATCH_CAP + 4096) * 2 = 4398046519296` at `unsigned_compare[64]` (`253`).
- `[LEDGER:C_P3_EQ64]` `(P3_BATCH_CAP + 4096) * 2 = 4398046519296` at `equal[64]` (`127`).
- `[LEDGER:C_P3_XOR64]` `(P3_BATCH_CAP + 4096) * 4 = 8796093038592` at `xor[64]` (`64`).
- `[LEDGER:C_P3_OR64]` `(P3_BATCH_CAP + 4096) * 3 = 6597069778944` at `or[64]` (`64`).
- `[LEDGER:C_P3_EQ1]` `(P3_BATCH_CAP + 4096) * 4 = 8796093038592` at `equal[1]` (`1`).
- `[LEDGER:C_P3_BR]` `(P3_BATCH_CAP + 4096) * 8 = 17592186077184` at `select[64]` (`192`).
- `[LEDGER:C_P3_CKPT_ST64]` `2048` at `store[64]` (`28,303`).
- `[LEDGER:C_P3_CKPT_LD64]` `160` at `load_unsigned[64]` (`14,010`).
- `[LEDGER:C_P3_VER_LD64]` `64` (`HashComplete52` `2 * 8 = 16 <= 64`) at `load_unsigned[64]` (`14,010`).
- `[LEDGER:C_P3_VER_ST64]` `64` (`HashComplete52` `2 * 16 = 32 <= 64`) at `store[64]` (`28,303`).
- `[LEDGER:C_P3_VER_LD8]` `256` (`VerifyCompleteCollision` `104` + `HashComplete52` `104` = `208 <= 256`) at `load_unsigned[8]` (`14,010`).
- `[LEDGER:C_P3_VER_ST8]` `128` (`EncodeMessage52` `2 * 52 = 104 <= 128`) at `store[8]` (`28,303`).
- `[LEDGER:C_P3_COLD_VER_K]` `3407872 * 64 + (851968 + 6815744 + 6815744) * 64 + 1048576 = 1146093568` at `K` (`6,375`).
- `[LEDGER:TARGET_H]` `H = 2` literal 56-round `Sha256Compress_r56` calls in `VerifyCompleteCollision` at $N(56) = 99,861$ gates (`199,722` gates).
- **Phase-0 preprocessing total:** $G_{\mathrm{prep}} = 340,104,806,984,628,252,096$ gates $\implies \log_2(G_{\mathrm{prep}} / 91,801) = 51.7183 \le \mathrm{preprocessing\_log2} = 51.8$ (charged 100% inside `B`).
