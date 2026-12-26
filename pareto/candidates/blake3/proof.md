# Full-Round (7-Round) BLAKE3 Ordinary Collision under `collision-gates-v3`: 2-Block Prefix-Optimized `44,112`-Gate `OptDag` MDFA Step Circuit, `K = 64` Bitslicing, `11`-Bit LFSR, and `51`-Bit Quotient Filter (`130,900` DPs)

## 1. Executive Summary & Target Contract

This submission constructs a classical ordinary-collision algorithm for **`blake3-r7-prefix-v1`** (complete unkeyed 7-round BLAKE3, standard IV, 1024-byte chunks, 64-byte blocks, counter `0`, actual block lengths, `CHUNK_START | CHUNK_END | ROOT` flags, feed-forward, complete 256-bit root digest) evaluated under **`hashsmash-gate-tm-v3`** (`collision-gates-v3`, canonical 32-byte complete-hash denominator `D_7 = 49,044` gates, 64-byte single-block numerator `N_7 = 57,668` gates, one-MiB memory floor `2^20 = 1,048,576` B).

The algorithm outputs two distinct valid 128-byte messages `M(m_1) != M(m_2)` satisfying `blake3(M(m_1), 7) == blake3(M(m_2), 7)` on all 256 output bits, with:
- **Resident Peak Memory:** `1,042,496 B <= 1,048,576 B` (`6,080 B` headroom, `memory_log2_bytes = 20`, zero memory penalty).
- **Uniformity & Preprocessing:** `nonuniform_advice_log2_bytes = 0`; Phase 0 deterministically scans `ctr = 0 .. 127509134` and compiles the `44,112`-gate step circuit, with every compression, `ctz[32]`, scratch access, code write, and control operation fully charged in `gate-ledger.json`.
- **Success Probability:** Under the sole declared score-critical heuristic `H1-random-function-model`, our stopping-time martingale proof with coupled active-lane late-tail accounting certifies `P_ideal = Pr[Y_F = 1] >= 0.390055 > 0.39` (with explicit additive deviation sensitivity table in Section 7). Work and memory bounds hold unconditionally on every execution path.

## 2. Complete 2-Block Message Domain & Equivalence to `blake3-r7`

Every message in the attack domain has length exactly `128` bytes (`2` full 64-byte blocks in chunk `0`, `128 <= 1024`, bit length `1,024 < 2^64`):

```text
M(x)   = B_0 || B_1(x),   x = (x[0], ..., x[7]) in (Z / 2^32 Z)^8  (256 bits)
B_0    = le32[16](ctr*, 0, 0, ..., 0)             [offset 0,  len 64, flags = CHUNK_START = 1]
B_1(x) = le32[16](m[0..7], x[0..7])               [offset 64, len 64, flags = CHUNK_END | ROOT = 10]
```

Matching `verifier/blake3.py:blake3(data, rounds=7)` line-by-line:
1. `chunk_count = 1`, `counter = 0`, `last_offset = 64`, `stack = []`.
2. Block 0 (`offset = 0 < last_offset`) invokes `_compress(IV, B_0, counter=0, block_len=64, flags=1, rounds=7)[:8]`, producing the fixed chaining value `CV_1`.
3. Block 1 (`offset = 64 == last_offset`) invokes `_compress(CV_1, B_1(x), counter=0, block_len=64, flags=CHUNK_END|ROOT=10, rounds=7)[:8]`, returning the 32 little-endian root digest bytes `v[i] ^ v[i+8]` (`i = 0..7`).
4. Define `f(x) = blake3(M(x), 7)` as a 256-bit little-endian integer. Since `x != x'` implies `B_1(x) != B_1(x')` and `M(x) != M(x')`, any pair `m_1 != m_2` with `f(m_1) == f(m_2)` is a valid ordinary collision on complete 7-round BLAKE3.

Constructive Phase-0 witness values (verified bit-exact in `experiments/verify_blake3_r7.py`):
- `ctr* = 127509134` (`N_PREP = 127509135`, stopping threshold `R0_const_add <= 360`)
- `CV_1 = [0x713090f9, 0xbecc4fab, 0xb7d3a591, 0x06809542, 0x397f9303, 0x0b46b338, 0x1dd6a574, 0x60d3a6b2]`
- `m[0..7] = [0x40000001, 0x40000001, 0x40000001, 0x40000000, 0x40000000, 0x40000000, 0xc0000001, 0xc0000000]` (all eight words belong to `S_153 = {0x40000000, 0x40000001, 0xC0000000, 0xC0000001}`)

## 3. Exact `44,112`-Gate `OptDag` MDFA Step Circuit & 4-Opcode 32-Bit Native ISA

### 3.1 Exact `B_2` Modular Addition Cells
1. **2-Operand Addition `add2(A, B)` (`154` gates):** Bit `0` is a 2-gate half adder (`a^b`, `a&b`); bits `1..30` use 5-gate full adders (`p=a^b`, `s=p^c`, `c'=a^(p&(a^c))`); bit `31` uses 2 XORs (`a^b^c`). Total `2 + 30*5 + 2 = 154` gates (Red'kin optimal), folding constants identically when an input or carry bit is constant.
2. **`S_153` Constant 3-Operand Addition `add3_S153(A, B, K)` (`153` gates):** For every `K in {0x40000000, 0x40000001, 0xC0000000, 0xC0000001}`, bits `K_1 = ... = K_29 = 0` and `K_30 = 1`, so carries remain single-bit through bit `30`. Bit `0` takes `2` gates (`a^b`, `a&b` if `K_0=0`; `~(a^b)`, `a|b` if `K_0=1`); bits `1..29` take `29*5 = 145` gates; bit `30` uses the exact 4-gate identity `s_30 = ~(a_30 ^ b_30 ^ c_30)`, `c_31_par = ((a_30 + b_30 + c_30 + 1) >> 1) mod 2 = (a_30 ^ b_30) | (a_30 ^ c_30)` (`p=a^b`, `s=~(p^c)`, `c_31 = p | (a^c)` -> `4` gates); bit `31` takes `2` XORs (+ free NOT if `K_31 = 1`). Total = `2 + 145 + 4 + 2 = 153` gates.
3. **Variable 3-Operand Addition `add3_var(A, B, X)` (`276` gates) via 8-Gate `MDFA`:** Carries into bit `i` use the token-pair encoding `(u_i, q_i)` where `q_i = u_i ^ v_i` and numeric carry `u_i + (u_i ^ q_i) in {0, 1, 2}`:
   - Bit `0`: 5-gate FA on `(a_0, b_0, x_0)` -> `(s_0, c_1)`, setting `(u_1, q_1) = (0, c_1)` (`5` gates).
   - Bit `1` (`u_1 = 0`): specialized 8-gate MDFA with `g5 = g1 ^ 0 = g1` (`p=a^b`, `g1=p^x`, `s=g1^q`, `g3=b^x`, `g4=~(p|g3)`, `g6=~q&g1`, `q'=~(g4^g6)`, `u'=~(g1^g4)`) (`8` gates).
   - Bits `2..29` (`28` bits): `1` XOR (`p=a^b`) + 8-gate Demenkov-Kojevnikov-Kulikov-Yaroslavtsev `MDFA` (`g1=p^x`, `s=g1^q`, `g3=b^x`, `g4=~(p|g3)`, `g5=g1^u`, `g6=~q&g5`, `q'=~(g4^g6)`, `u'=~(g1^g4)`) = `9` gates/bit (`252` gates). Truth-table identity: `g4 = (a==b==x)`, `u' = maj(a,b,x)`, and `q' = maj(a,b,x) ^ maj(g1, u, u^q)`, so `s + 2*(u' + (u'^q')) = a + b + x + u + (u^q)` identically on all 32 input combinations.
   - Bit `30`: `u_31` is unused (only `q_31` parity enters bit `31`), omitting `u'` -> `8` gates.
   - Bit `31`: `s_31 = a_31 ^ b_31 ^ x_31 ^ q_31` (`3` XOR gates).
   - Total per variable 3-operand add = `5 + 8 + 28*9 + 8 + 3 = 276` gates.

### 3.2 Exact Circuit Gate Count & 4-Opcode 32-Bit ISA (`PEAK_REGS = 773`)
- **Round 0 Column `G0..G3`:** All inputs (`CV_1`, `IV[0..3]`, `(0,0,64,10)`, `m[0..7]`) are constants -> `0` gates.
- **Round 0 Diagonal `G4..G7`:** The 8 constant additions `a1 = (v'[a]+v'[b]) + x[2i]` and `c1 = v'[c] + d1` total exactly `360` gates (vs `468` for single-block `[0xC0000001]^8`, saving `108` gates); `d1 = ror(v'[d]^a1, 16)` and `b1 = ror(v'[b]^c1, 12)` cost `0` gates (complemented wires only); the second half of `G4..G7` costs `4 * (276 + 32 + 154 + 32) = 1,976` gates -> Round 0 total = `2,336` gates.
- **Rounds `1..6` (`6` rounds):** Each round executes `8*276 + 8*153 + 16*154 + 32*32 = 6,920` gates -> `6 * 6,920 = 41,520` gates.
- **Feed-forward (`v[i] ^ v[i+8]`, `i=0..7`):** `256` XOR gates.
- **Total Step Circuit:** `44112` gates = `36176` `xor[64]` + `6327` `and[64]` (`2373` `AND` + `3954` `AND_NA`) + `1609` `or[64]` (`1609` `NOR`), plus `5685` zero-cap `not[64]` (`3954` from `AND_NA`, `1609` from `NOR`, `122` trailing output inversions).

Every `XOR` pushes input negations into its output polarity bit, and every `AND` with arbitrary input negations maps to `a & b` (`op=1`), `(~a) & b` (`op=2`, swapping operands for `a & ~b`), or `(~a) & (~b) = ~(a | b)` (`op=3`). Thus the entire straight-line step circuit encodes in fixed 32-bit (`4` B) 3-address native instructions `[op:2 | rd:10 | rs1:10 | rs2:10]`:
- Reserving registers `R[0..255]` exclusively for the 256 input/output bit-planes (last input read at gate `43636` strictly precedes first output write at gate `43856`), free-list register allocation achieves **`PEAK_REGS = 773 <= 1,024`** with zero-move direct writeback to `R[0..255]`, followed by `122` explicit `not[64]` instructions (`R[k] = ~R[k]`, `0` gates, `4` B each).
- Straight-line step code footprint = `(44112 + 122) * 4 = 176936` B; live `K = 64` bit-plane register file = `773 * 8 = 6184` B.

## 4. Complete Algorithm Specification & Explicit Pseudocode

### 4.1 Phase 0: Deterministic 2-Block Prefix Search & Circuit Compilation
```c
// Deterministic Phase 0: uniform, zero advice. Scans ctr = 0 .. N_PREP - 1 (N_PREP = 127509135).
const uint32_t S153[4] = {0x40000000u, 0x40000001u, 0xC0000000u, 0xC0000001u};
static inline int add_const_gates(uint32_t C) {
    if (C == 0u) return 0;
    int tz = ctz32(C);                                   // 1 ctz[32] = 137 gates
    return (tz == 31) ? 0 : (2 * (30 - tz) + 1);
}
for (uint32_t ctr = 0; ctr < 127509135u; ctr++) {
    uint32_t b0[16] = {ctr, 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0};
    uint32_t cv1[8]; blake3_r7_compress_chunk_start(IV, b0, cv1); // 1 literal target_compression
    // Compute 4 columns x 16 pairs in S153^2 -> ca[4][16], cb[4][16], cvc[4][16] (64 ctz[32])
    // Compute 4 edge tables e01,e12,e23,e30 (16x16 each -> 1,024 ctz[32]) in 8 KiB scratch (addr_bits=8)
    // Exact 4-cycle DP over i0,i1,i2,i3 in [0..15]: <= 16,384 read[256], <= 2,048 write[256], <= 32,768 K-ops
    int cost = eval_s153_r0(cv1, cand_m07);
    if (cost <= 360) { best_ctr = ctr; copy(best_cv1, cv1); copy(best_m07, cand_m07); break; }
}
// Compile straight-line 4-opcode circuit (zero CSE hash table; 44,112 nodes x 12 B = 529,344 B overlaid in
// QF_WORDS scratch before Phase 1 zeroes QF_WORDS: <= 500000 read[256] + <= 200000 write[256] at addr_bits=15)
// Emit 4-byte instructions into 5,530 aligned 256-bit code words (addr_bits=13):
// <= 44234 read[256] + 44234 write[256] (read-modify-write per 4-byte word) + <= 2,000,000 K-ops.
```
Because the constructive witness `ctr* = 127509134 < 127509135` achieves `cost == 360`, Phase 0 terminates deterministically within `N_PREP = 127509135` iterations with `nonuniform_advice_log2_bytes = 0`. Per candidate `ctr`, the `64` column `G` evaluations (`<= 640` ops), `1,088` `add_const_gates` calls (`<= 4,352` ops), and `4 * 4,096 = 16,384` DP transitions total `< 32,768` non-memory ops using `2,048 B <= 8,192 B` in the overlaid `CP` scratch buffer (`address_bits = 8`). The circuit compiler requires zero CSE hash table (exact zero CSE hits across all `44,112` nodes) and overlays its `529,344 B` node/liveness/register-allocation array inside the `838,880 B` `QF_WORDS` region (`address_bits = 15`) prior to Phase 1. Phase-0 worst-case counts: `127509135` literal compressions (plus `4` Phase-3 verification compressions = **`127509139`** `target_compressions`), `138729938880` `ctz[32]` (`1,088 * N_PREP`), `2089109667840` `read[256]` and `261138708480` `write[256]` at `address_bits = 8`, `500000` `read[256]` and `200000` `write[256]` at `address_bits = 15`, `44234` `read[256]` and `44234` `write[256]` at `address_bits = 13`, and `4178221335680` non-memory arithmetic/control ops at `K = 6,375`.

### 4.2 Phase 1: Random Salt & Quotient Filter Initialization
Draw `S_0 = independent_uniform_random256()` (`0` gates). Zero all `26215` aligned 256-bit words `QF_WORDS[0..26214]` (`26215` `write[256]` at `address_bits = 15`). Initialize `lane_tid[j] = j` (`64` `write[32]` at `address_bits = 6`, included in `dp_lane_tid_writes_32b`), `start_step[j] = 0` (`64` `write[128]` at `address_bits = 6`, included in `watchdog_meta_writes_128b`), and pack `x_0(j) = S_0 ^ j` for `j = 0..63` into bit-planes `R[0..255]`; set `next_tid = 64`, `dp_count = 0`, `trunc_count = 0`, `s2a_hits = 0`, `s2b_hits = 0`, `found = 0`. Phase-1 non-memory setup is conservatively bounded by `65536` ops at `K = 6,375`.

### 4.3 Phase 2: `K = 64` Parallel Bitsliced Walk, `11`-Bit LFSR, 2-Tier Filter & `51`-Bit Quotient Filter

#### Distinguished-Point Predicate & Disjoint Quotient/Remainder Fields
- **DP Predicate (`117` bits `y[0..116]`):** `DP(y) <=> (y[0..110] == 0) AND NOT(y[111] & y[112] & y[113] & y[114] & y[115] & y[116])`, giving exact density `theta = (63/64) * 2^-111 = 63 * 2^-117` and mean trail length `L = 1/theta = 2^117 / 63` (`L in [2637357134493880700205966389445128, 2637357134493880700205966389445129]`).
- **Implicit Quotient (`17` bits):** `q17(y) = y[117..133] in {0, ..., 131071}`.
- **Stored Remainder (`31` bits):** `rem31(y) = y[134..164] in {0, ..., 2^31 - 1}`.
The three bit ranges `{0..116}`, `{117..133}`, and `{134..164}` are pairwise disjoint; thus conditioned on `DP(y)`, `(q17(y), rem31(y))` is uniform over `{0,1}^48` (`48`-bit effective tag).

#### `11`-Bit Primitive Trinomial LFSR Inner Counter
Each epoch executes exactly `EPOCH_LEN = 2,047 = 2^11 - 1` batches via the primitive trinomial `x^11 + x^9 + 1` over `GF(2)`: starting from `lfsr = 0x001`, each batch computes `fb = lfsr[0] ^ lfsr[2]` (`1` `xor[1]` = `1` gate), shifts `lfsr = (lfsr >> 1) | (fb << 10)` (`0` gates, fixed wiring), and checks `ep_done = (lfsr == 0x001)` (`1` `equal[11]` = `21` gates). Because `N_BATCHES = 2,047 * N_EPOCHS` is an exact multiple of `2,047`, every epoch runs full period `2,047` with zero partial-epoch logic.

#### `51`-Bit Quotient Filter (`M = 2^17 = 131,072` Slots in `26,215` Aligned 256-Bit Words)
The DP table occupies `QF_WORDS[0..26214]` (`26,215 <= 2^15` aligned 256-bit words, `address_bits = 15`, `838,880 B`). Each 256-bit word stores `5` disjoint `51`-bit slots (`5 * 51 = 255 <= 256` bits): slot `s in 0..131071` maps to physical word `w = (s * 52429) >> 18` (`1` `multiply[32]` + fixed shift; exact equality `w == s // 5` for all `0 <= s < 131,072`) and sub-lane `lane = s - ((w << 2) + w) in {0,1,2,3,4}` (selected/merged via 5-way fixed constant-shift mux, zero division). Each 51-bit slot packs `[is_occupied:1 | is_continuation:1 | is_shifted:1 | trail_id:17 | rem31:31]`. Since `next_tid <= 64 + R_MAX + T_CUT_CAP = 131028 < 131,072 = 2^17`, every `trail_id` fits losslessly in 17 bits, and since `dp_count <= R_MAX = 130900 < 131,072`, at least `172` empty slots (`(slot & 7) == 0`) always exist, guaranteeing deterministic termination of every cluster scan and right-shift in `< M = 131,072` steps with zero overwrites:

```c
// Exact 51-bit Quotient Filter insertion / tag-collision lookup (M = 131072, mask = 0x1FFFF)
static inline uint64_t qf_get_slot(const uint256_t QF_WORDS[26215], uint32_t s) {
    uint32_t w = (s * 52429u) >> 18;                     // 1 multiply[32], exact s // 5
    uint32_t lane = s - ((w << 2) + w);                  // 0..4
    uint256_t word = QF_WORDS[w];                        // 1 read[256] (address_bits=15)
    return extract_51bit_lane_fixed_mux(word, lane);
}
static inline void qf_set_slot(uint256_t QF_WORDS[26215], uint32_t s, uint64_t val51) {
    uint32_t w = (s * 52429u) >> 18;                     // 1 multiply[32]
    uint32_t lane = s - ((w << 2) + w);
    uint256_t word = QF_WORDS[w];                        // 1 read[256] (address_bits=15)
    QF_WORDS[w] = merge_51bit_lane_fixed_mux(word, lane, val51); // 1 write[256] (address_bits=15)
}
int qf51_insert_or_find(uint256_t QF_WORDS[26215], uint32_t q, uint32_t rem, uint32_t tid) {
    const uint32_t mask = 0x1FFFFu;
    uint64_t hq = qf_get_slot(QF_WORDS, q);
    if ((hq & 7ULL) == 0ULL) { qf_set_slot(QF_WORDS, q, pack51(1,0,0,tid,rem)); return -1; }
    uint32_t hq_occ = (uint32_t)(hq & 1ULL);
    uint32_t b = q;
    while ((qf_get_slot(QF_WORDS, b) >> 2) & 1ULL) b = (b - 1u) & mask;  // <= M-1 reads
    uint32_t s = b;
    while (b != q) {
        do { s = (s + 1u) & mask; } while ((qf_get_slot(QF_WORDS, s) >> 1) & 1ULL);
        do { b = (b + 1u) & mask; } while (b != q && !(qf_get_slot(QF_WORDS, b) & 1ULL));
    }
    int at_run_start = 1;
    if (hq_occ) {
        for (;;) {
            uint64_t sv = qf_get_slot(QF_WORDS, s);
            uint32_t s_rem = (uint32_t)((sv >> 20) & 0x7FFFFFFFULL);
            if (s_rem == rem) return (int)((sv >> 3) & 0x1FFFFULL); // 48-bit tag match!
            if (s_rem > rem) break;
            at_run_start = 0; s = (s + 1u) & mask;
            if (!((qf_get_slot(QF_WORDS, s) >> 1) & 1ULL)) break;
        }
    }
    uint32_t cur_cont = at_run_start ? 0u : 1u, cur_sh = (s != q) ? 1u : 0u;
    if (!hq_occ) { qf_set_slot(QF_WORDS, q, qf_get_slot(QF_WORDS, q) | 1ULL); }
    uint32_t cur_tid = tid, cur_rem = rem, pos = s; int first = 1;
    for (;;) {
        uint64_t prev = qf_get_slot(QF_WORDS, pos);
        uint32_t p_occ = (uint32_t)(prev & 1ULL);
        qf_set_slot(QF_WORDS, pos, pack51(p_occ, cur_cont, cur_sh, cur_tid, cur_rem));
        if ((prev & 7ULL) == 0ULL) break; // empty slot reached; <= M shifts
        uint32_t p_cont = (uint32_t)((prev >> 1) & 1ULL);
        if (first && hq_occ && at_run_start) p_cont = 1u;
        first = 0; cur_cont = p_cont; cur_sh = 1u;
        cur_tid = (uint32_t)((prev >> 3) & 0x1FFFFULL);
        cur_rem = (uint32_t)((prev >> 20) & 0x7FFFFFFFULL);
        pos = (pos + 1u) & mask;
    }
    return -1;
}
```
Worst-case per-call bounds for `qf51_insert_or_find` (with `dp_count < R_MAX < M = 131072`): initial home-slot get (`1`), cluster-left scan (`<= M - 1` gets), run-right scan (`<= M` `s`-gets + `<= M` `b`-gets), match scan (`<= 2*M` gets), optional `hq_occ` RMW (`2` gets + `1` write), and shift-right loop (`<= M` gets + `<= M` sets = `<= 2*M` gets + `<= M` writes). Every `qf_get_slot` executes `1` `multiply[32]` + `1` `read[256]`; every `qf_set_slot` executes `1` `multiply[32]` + `1` `read[256]` + `1` `write[256]`. Hence per call strictly `<= 7*M + 3 < 8*M` reads, `<= M + 1 < 2*M` writes, and `< 8*M` `multiply[32]`. Total across all `<= R_MAX = 130900` calls: `<= 8 * R_MAX * M = 137258598400` `read[256]` (`address_bits = 15`), `<= 2 * R_MAX * M = 34314649600` `write[256]` (`address_bits = 15`), `<= 8 * R_MAX * M = 137258598400` `multiply[32]` (`cap = 5,798` for Barrett `s * 52429`), and `<= 2196271681536` non-memory ops at neutral `K = 6,375`.

#### Main Walk Loop Pseudocode & Exact Program-Enforced Bounds
```c
// Program-enforced Phase-2 limits:
//   N_EPOCHS   = 2585536602270161346798503085693539
//   EPOCH_LEN  = 2047  =>  N_BATCHES = 5292593424847020276896535816414674333,  E = 64 * N_BATCHES = 338725979190209297721378292250539157312
//   H_S2A_CAP  = 82738120649366309172421626317545027   (Stage-1 d1 = 12 hits)
//   H_S2B_CAP  = 5072647468539481523781794066903   (Stage-2a d2 = 26 hits)
//   R_MAX      = 130900,  L_TRIGGER = 55364227318288157316943546120053420,  CHECK_EPOCHS = 9903520314283042199192993792 (2^93)
//   L_MAX      = 55384499824371494704325294178347691,  N_WATCHDOG = 261073,  T_CUT_CAP = 64
uint128_t epoch = 0, cur_step = 0;
uint11_t  lfsr  = 0x001;
while (epoch < N_EPOCHS && !found) {
  INNER_LOOP:
    exec_blake3_r7_isa_k64(R);                       // 36176 xor[64], 6327 and[64], 1609 or[64], 5685 not[64]
    uint64_t or12 = R[0]|R[1]|...|R[11];             // 11 or[64]
    uint1_t  s1_hit = (or12 != 0xFFFFFFFFFFFFFFFFULL); // 1 not_equal[64]
    uint1_t  fb = lfsr_bit0 ^ lfsr_bit2;             // 1 xor[1]
    lfsr = (lfsr >> 1) | (fb << 10);                 // 0 gates (fixed wiring)
    uint1_t  ep_done = (lfsr == 0x001);              // 1 equal[11]
    if (!(s1_hit | ep_done)) goto INNER_LOOP;        // 1 or[1] + 1 conditional-branch256
    if (s1_hit) {                                   // <= H_S2A_CAP entries (branch charged to s2a/outer)
        s2a_hits += 1;                               // 1 add[128]
        if (s2a_hits == H_S2A_CAP) return ABORT;     // 1 equal[128] + 1 branch256
        uint64_t or26 = or12 | R[12] | ... | R[25];  // 14 or[64]
        if (or26 != 0xFFFFFFFFFFFFFFFFULL) {        // 1 not_equal[64] + 1 branch256
            s2b_hits += 1;                           // <= H_S2B_CAP entries
            if (s2b_hits == H_S2B_CAP) return ABORT;
            uint64_t or111 = or26 | R[26] | ... | R[110];
            uint64_t all6  = R[111]&R[112]&R[113]&R[114]&R[115]&R[116];
            uint64_t dp_mask = (~or111) & (~all6);
            if (dp_mask != 0ULL) {                  // <= R_MAX entries (guarded; <= 98 <= 256 K-ops on non-DP)
                for (int j = 0; j < 64; j++, dp_mask >>= 1) if (dp_mask & 1ULL) {
                    if (dp_count == R_MAX) return ABORT;
                    uint32_t q17 = extract_bits(R, j, 117, 17), rem31 = extract_bits(R, j, 134, 31); // 48 vsh[64]
                    uint32_t tid_j = lane_tid[j];    // 1 read[32] (addr_bits=6)
                    int old_tid = qf51_insert_or_find(QF_WORDS, q17, rem31, tid_j);
                    if (old_tid >= 0) { found = 1; found_tid1 = old_tid; found_tid2 = tid_j; break; }
                    dp_count += 1;
                    // reset_lane: bit_mask = 1ULL << j (1 vsh[64]); seed = S_0 ^ next_tid; next_tid++;
                    // lane_tid[j] = seed_tid (write[32], addr_bits=6); start_step[j] = cur_step (write[128], addr_bits=6);
                    // unrolled k=0..255: R[k] = (R[k] & ~bit_mask) | (((seed>>k)&1)?bit_mask:0) (256 and[64] + 256 or[64])
                    reset_lane(R, j, S_0, &next_tid, lane_tid, start_step, cur_step);
                }
            }
            if (found) break;
        }
        if (!ep_done) goto INNER_LOOP;               // 1 branch256
    }
    epoch += 1; cur_step += 2047;                    // 2 add[128] + 1 equal[128] + 1 and[128] + 1 equal[128] + 4 branch256
    if ((epoch & (CHECK_EPOCHS - 1)) == 0) {        // <= N_WATCHDOG = 261073 sweeps
        for (int j = 0; j < 64; j++) {              // start_step[0..63] in 64 words (addr_bits=6)
            if (cur_step - start_step[j] >= L_TRIGGER) {
                if (trunc_count == T_CUT_CAP) return ABORT;
                trunc_count += 1;
                reset_lane(R, j, S_0, &next_tid, lane_tid, start_step, cur_step);
            }
        }
    }
}
```
Exact Phase-2 program-enforced ledger counts: inner loop runs `<= N_BATCHES = 5292593424847020276896535816414674333` iterations (`5292593424847020276896535816414674333 * 36176` `xor[64]`, `5292593424847020276896535816414674333 * 6327` `and[64]`, `5292593424847020276896535816414674333 * 1609` `or[64]`, `5292593424847020276896535816414674333 * 5685` `not[64]`, `5292593424847020276896535816414674333 * 11` Stage-1 `or[64]`, `5292593424847020276896535816414674333` `not_equal[64]`, `5292593424847020276896535816414674333` `xor[1]`, `5292593424847020276896535816414674333` `equal[11]`, `5292593424847020276896535816414674333` `or[1]`, `5292593424847020276896535816414674333` `conditional-branch256`). Outer epoch runs `<= N_EPOCHS = 2585536602270161346798503085693539` iterations (`2` `add[128]`, `2` `equal[128]`, `1` `and[128]`, `4` `conditional-branch256` per epoch, covering `if (s1_hit)` on `s1_hit == 0`, `epoch < N_EPOCHS`, `!found`, and watchdog trigger). Stage-2a runs `<= H_S2A_CAP = 82738120649366309172421626317545027` times (`14` `or[64]`, `1` `not_equal[64]`, `1` `add[128]`, `1` `equal[128]`, `4` `conditional-branch256` per hit covering `if (s1_hit)` on `s1_hit == 1`, cap abort, Stage-2b trigger, and `!ep_done` loop-back). Stage-2b runs `<= H_S2B_CAP = 5072647468539481523781794066903` times (`<= 98 <= 256` neutral `K` ops per hit on the fast `dp_mask == 0` path). DP bit extraction & `lane_tid` metadata run `<= R_MAX = 130900` times (`<= 8377600` `variable_logical_shift[64]`, `<= 130900` `read[32]` and `<= 131028` `write[32]` at `address_bits = 6`, including Phase-1 initialization). Periodic watchdog + `start_step` metadata accesses run `<= 261073` sweeps (`<= 16839636` `read[128]` and `<= 131028` `write[128]` at `address_bits = 6`, including Phase-1 initialization, plus `<= 334392320` `K`-ops). Active-lane bit-plane resets run `<= R_MAX + T_CUT_CAP = 130964` times (`130964` `variable_logical_shift[64]` + `33526784` `and[64]` + `33526784` `or[64]`, updating fixed compile-time registers `R[0..255]` with zero dynamic RAM reads/writes).

### 4.4 Phase 3: Checkpointed Width-32 Retrace & Complete-Hash Verification
When `found == 1` with `found_tid1 != found_tid2`, Phase 3 recovers `(m_1, m_2)` using an unrolled width-32 `step_w32(x)` routine (`4` Round-0 diagonal `G` calls = `20 add[32] + 16 xor[32]`; `48` Round-`1..6` `G` calls = `288 add[32] + 192 xor[32]`; `8` feed-forward `xor[32]` -> **`308 add[32] + 216 xor[32]`**, `fixed_rotate = 0`, zero addressed memory) and `256` aligned 256-bit checkpoint words `CP[0..255]` (`address_bits = 8`, `8,192 B`): `CP[0..127]` for trail `1` and `CP[128..255]` for trail `2`, with compile-time power-of-two stride `Delta = 2^109 = 649037107316853453566312041152512` (`128 * Delta > L_MAX = 55384499824371494704325294178347691`, zero division/remainder):

```c
// Hard program-enforced step cap across ALL of Phase 3: R_LIM = 2 * L_MAX + 17 * Delta = 121802630473129498119277893056288086
// Pass 1a: x = S_0 ^ found_tid1; for d = 0 .. L_MAX - 1: if ((d & (Delta-1)) == 0) CP[d >> 109] = x;
//          x = step_w32(x); if (is_dp_w32(x)) { L1 = d + 1; end1 = x; break; }  (always L1 >= 1, <= L_MAX steps)
// Pass 1b: x = S_0 ^ found_tid2; for d = 0 .. L_MAX - 1: if ((d & (Delta-1)) == 0) CP[128 + (d >> 109)] = x;
//          x = step_w32(x); if (is_dp_w32(x)) { L2 = d + 1; end2 = x; break; }  (always L2 >= 1, <= L_MAX steps)
// If end1 != end2 or either trail misses DP within L_MAX: return ABORT (F_tag / F_cut).
// Pass 2 (cached-boundary 7-step binary search on k in [0..128], d_min = min(L1, L2) >= 1):
//   Initialize lo = 0 (dist 0: end1 == end2), hi = ((d_min - 1) >> 109) + 1 <= 128, hi_dist = d_min;
//   Evaluate hi_state1 = eval_at(CP, 0, L1 - d_min), hi_state2 = eval_at(CP, 128, L2 - d_min):
//     one of L1 - d_min, L2 - d_min is 0 (0 steps), the other seeks < Delta steps -> < Delta steps total.
//   If hi_state1 == hi_state2: return ABORT (F_head: shorter start lies on longer trail).
//   While hi - lo > 1 (<= 7 probes): mid = (lo + hi) >> 1 (1 <= mid*Delta < d_min <= min(L1,L2));
//     u1 = eval_at(CP, 0, L1 - mid*Delta), u2 = eval_at(CP, 128, L2 - mid*Delta) (< 2*Delta steps/probe -> <= 14*Delta).
//     If u1 == u2: lo = mid; else: hi = mid; hi_dist = mid * Delta; hi_state1 = u1; hi_state2 = u2;
// Pass 3 (final lockstep from cached hi_state1 != hi_state2 over hi_dist - lo*Delta <= Delta steps):
//   Advance (u1, u2) = (hi_state1, hi_state2) in lockstep (<= 2*Delta steps) until step_w32(u1) == step_w32(u2).
// Total Pass 1 + 2 + 3 steps strictly <= 2 * L_MAX + 17 * Delta = R_LIM.
// Final verify: compute literal complete 128-byte blake3(M(u1), 7) and blake3(M(u2), 7) (4 target_compressions).
```
Exact Phase-3 program-enforced counts (`step_cnt <= R_LIM = 121802630473129498119277893056288086`): `121802630473129498119277893056288086 * 308` `add[32]`, `121802630473129498119277893056288086 * 216` `xor[32]`, `121802630473129498119277893056288086 * 2` `add[128]` (step + distance increments), `121802630473129498119277893056288086 * 4` `equal256` (cap, DP, stride, and lockstep equality checks), `121802630473129498119277893056288086 * 2` `and256`, `121802630473129498119277893056288086` `or256`, `121802630473129498119277893056288086 * 4` `conditional-branch256`, `512` `read[256]` and `256` `write[256]` on `CP[0..255]` (`address_bits = 8`), `65,536` non-memory control ops at `K = 6,375`, plus `4` literal BLAKE3 compressions included in `target_compressions`.

## 5. Exact Resident Memory Budget (`<= 1 MiB`, `memory_log2_bytes = 20`)

| Region | Structure & Addressing | Size (Bytes) |
| --- | --- | ---: |
| Straight-line step ISA | `44112` 4-opcode gates + `122` `not[64]` at `4` B/inst (`<= 2^13` code words in Phase 0) | `176,936` |
| `51`-bit Quotient Filter / P0 DAG buf | `QF_WORDS[0..26214]`: `26,215 <= 2^15` aligned 256-bit words (`5` slots/word; overlaid by `529,344 B` P0 DAG compiler before Phase 1 zeroing, `addr_bits = 15`) | `838,880` |
| Retrace checkpoints / P0 scratch | `CP[0..255]`: `256 = 2^8` aligned 256-bit words (disjointly overlaid in Phase 0 & Phase 3, `addr_bits = 8`) | `8,192` |
| Live `K = 64` register file | `R[0..772]`: `773` 64-bit planes (fixed compile-time register wiring) | `6,184` |
| Active lane metadata & scalars | `lane_tid[64]` (`256` B, `addr_bits = 6`), `start_step[64]` (`1,024` B, `addr_bits = 6`), `S_0` (`32` B), cached `hi_state1/2` (`64` B), counters (`96` B) | `1,472` |
| Auxiliary code & constants | Unrolled `step_w32` (`2,128` B), Phase 0 (`3,072` B), Phase 1/2/QF (`3,072` B), Phase 3 (`2,048` B), consts (`512` B) | `10,832` |
| **Total Peak Resident RAM** | Strictly below `1 MiB = 1,048,576 B` (`6,080 B` spare headroom, `memory_log2_bytes = 20`) | **`1,042,496`** |

## 6. Exact Ideal-Function Probability Proof (`P_ideal >= 0.390055 > 0.39`)

Let `F: {0,1}^256 -> {0,1}^256` be a uniformly random function (the ideal model under `H1-random-function-model`), and let `tau in {1, 2, ..., E} U {+infty}` be the index of the first query `v` (in lane `i*` at batch `t* = ceil(v/64)`) whose output `y_v = F(x_v)` equals an earlier output `y_u = F(x_u)` (`1 <= u < v`) with `x_v != x_u`.

### 6.1 Exact Birthday Collision Lower Bound
On `{tau > E}`, all `E` outputs `y_1, ..., y_E` are distinct (the distinct starting points `S_0 ^ tid` prevent trivial input repeats on `not F_head`). Using `1 - z <= exp(-z)` for all `z >= 0`:
```text
Pr[tau <= E] = 1 - prod_{k=0}^{E-1} (1 - k / 2^256) >= 1 - exp(-E*(E-1) / 2^257) >= 0.390695202
```

### 6.2 Exhaustive Union Bound over All Failure Events
Suppose `tau <= E` occurs and none of the following bad events occurs:
1. **`F_dp_ov` (QF capacity `R_MAX = 130900` reached before `y*`):** Because the algorithm halts on the first tag match, every DP inserted prior to detecting the colliding DP `y*` arises from a fresh query (on `not F_cut`, no repeat hits a truncated trail, and the second arrival of `y*` matches `old_tid`'s existing slot without inserting a new slot). Hence occupied QF slots prior to detection are stochastically dominated by `Bin(E, theta)` with mean `mu = E * theta = 128433.87`. By the exact multiplicative Chernoff bound `Pr[Bin(E, theta) >= R_MAX] <= exp(-mu * (r*ln(r) - (r - 1)))` (`r = R_MAX / mu`), `Pr[F_dp_ov] <= 6.060e-11`.
2. **`F_s2a_ov` & `F_s2b_ov` (Filter caps exceeded):** Per batch of 64 fresh outputs, `Pr[s1_hit] <= 64 * 2^-12 = 1/64` and `Pr[s2a_hit] <= 64 * 2^-26 = 2^-20`. By Chernoff bounds on `H_S2A_CAP = ceil(1.0005 * N_BATCHES / 64)` and `H_S2B_CAP = ceil(1.005 * N_BATCHES / 2^20)`, both Chernoff exponents exceed `10^100`, giving `Pr[F_s2a_ov] + Pr[F_s2b_ov] <= 2 * 10^-30`.
3. **`F_cut` (Any trail reaches `L_TRIGGER = 55364227318288157316943546120053420`):** Each of the `<= R_MAX + 64` unmerged trails has geometric length `Geom(theta)` (`Pr[>= L_TRIGGER] <= exp(-theta * L_TRIGGER)`), and the colliding trail (concatenating `W_{i*}(tau)` before `tau` and `D_u` after `tau`) is bounded by `NegBin(2, theta)` (`Pr[>= L_TRIGGER] <= (1 + theta * L_TRIGGER) * exp(-theta * L_TRIGGER)`). Total `Pr[F_cut] <= 1.001e-04`.
4. **`F_self` (Self-cycle in lane `i*`):** At query `v`, let `W_v` be the `F_{v-1}`-measurable length of lane `j(v)`'s current active trail since its last DP. On `{tau >= v}`, `W_v` is stochastically dominated by `Geom_0(theta)` (`E[W_v] < L`), and `F(x_v)` is independent of `F_{v-1}`. Summing over `v = 1..E`: `Pr[F_self] <= (1 / 2^256) * sum_v E[1_{tau >= v} * W_v] <= E * L / 2^256 <= 7.715e-06`.
5. **`F_tail_cycle` (Second collision on shared post-merge tail before DP):** Conditioned on `tau` (hitting trail `T_u` in lane `j_u != i*`), lazily revealing the shared trajectory forward from `y_u` (or from `j_u`'s current head `z_0` if `T_u` is still active) until its first DP encounters at each fresh step `m >= 0` a repeat probability `<= E / 2^256` with survival probability `(1 - theta)^m`. Summing over `m >= 0`: `Pr[F_tail_cycle] <= E * L / 2^256 <= 7.715e-06`.
6. **`F_late_comp` (Collision into an already-completed trail with remaining distance `D_u > N_BATCHES - t*`):** Fix query `v` (in lane `i*` at batch `t*`, with `s = N_BATCHES - t* >= 0`) and any earlier query `u < v`. On `{tau >= v, T_u completed before t*, D_u > s}`, the entire sequence of `s + 1` distinct queries `x_u, y_u, F(y_u), ..., F^(s-1)(y_u)` along `T_u` occurred strictly before query `v` (hence is `F_{v-1}`-measurable) and produced `s + 1` consecutive i.i.d. uniform non-DP outputs (probability `(1 - theta)^(s+1)`), while `F(x_v)` is independent of `F_{v-1}` (`Pr[F(x_v) = y_u | F_{v-1}] = 2^-256`). Summing over `u < 64*t* <= E`, `64` lanes `i*`, and `s >= 0` yields `Pr[F_late_comp] <= (64 * E / 2^256) * sum_{s>=0} (1 - theta)^(s+1) = 64 * E * (1 - theta) * L / 2^256 <= 64 * E * L / 2^256 <= 4.938e-04`.
7. **`F_late_act` (Coupled active-lane late-tail bound for hitting another active lane `j != i*`):** Crucially, hitting an active lane `j != i*` at batch `t*` (`s = N_BATCHES - t* >= 0`) does *not* fail if both `j` and `i*` reach `y*` by batch `N_BATCHES`. For each integer backward offset `a = t* - t_u >= 0`, lane `j` has at most one earlier output `y_{t*-a, j}` on its current active trail, which requires `W_j(t*) >= a + 1` (probability `<= (1 - theta)^a`). Let `R_j >= 0` be the fresh number of additional batches after `t*` for lane `j` to reach `y*` (`Pr[R_j > k | F_{t*}] <= (1 - theta)^k` for `k >= 0`). Then lane `j` reaches `y*` at batch `t* + R_j` and lane `i*` reaches `y*` at batch `t* + a + R_j`, so failure occurs iff `a + R_j > s`, i.e., `R_j > max(0, s - a)` (with probability `<= (1 - theta)^max(0, s - a)`). Summing over `a >= 0`, `s >= 0`, `64` choices of `i*`, and `63` choices of `j != i*` gives the exact closed form `sum_{s>=0} sum_{a>=0} (1-theta)^a (1-theta)^max(0, s-a) = L^2 + (1 - theta) * L^2 = (2 - theta) * L^2 <= 2 * L^2`, hence `Pr[F_late_act] <= 64 * 63 * 2 * L^2 / 2^256 = 8,064 * L^2 / 2^256 <= 4.844e-07` (over `1,000x` smaller than uncoupled `63 * E * L / 2^256`!).
8. **`F_tag` (False `48`-bit QF tag collision):** Among `<= R_MAX` distinct DPs, `Pr[F_tag] <= R_MAX * (R_MAX - 1) / 2^49 <= 3.044e-05`.
9. **`F_head` (Robin-hood hit on a trail start point `S_0 ^ tid`):** Across `E` queries and `<= R_MAX + 64` start points, `Pr[F_head] <= E * (R_MAX + 64) / 2^256 <= 3.831e-34`.

Summing all failure probabilities: `Pr[F_fail] <= 0.000640202`. Therefore:
```text
P_ideal = Pr[Y_F = 1] >= 0.390695202 - 0.000640202 = 0.390055000 > 0.39
```
Whenever `tau <= E` and none of the above bad events occurs, both colliding trails complete within `L_MAX` steps by batch `N_BATCHES`, match on their 48-bit QF tag `(q17, rem31)` with no prior false tag match, and Phase 3 deterministically locates distinct preimages `m_1 != m_2` with `M(m_1) != M(m_2)` and `blake3(M(m_1), 7) == blake3(M(m_2), 7)` within `R_LIM` width-32 steps.

## 7. Heuristic Disclosure, Sensitivity Analysis & Scope of Experiments

This construction relies on **one** score-critical heuristic (`H1-random-function-model`) and **zero** machine-model heuristics:
- **Statement (`H1-random-function-model`):** For the fixed complete 2-block 7-round BLAKE3 step map `f: {0,1}^256 -> {0,1}^256` (`M(x) = B_0(ctr*) || B_1(x)`), the binary collision-success indicator `Y_f in {0,1}` of the random-salt algorithm satisfies `Pr_{S_0}[Y_f = 1] >= 0.39`, consistent with modeling `f` as a uniform random function `F` (`Pr_{S_0,F}[Y_F = 1] >= 0.390055`).
- **Sensitivity to Additive Heuristic Deviation `eps_H1 = |Pr[Y_f=1] - Pr[Y_F=1]|`:**

| Assumed `eps_H1` | Lower Bound `P_ideal - eps_H1` | Extra Work `Delta time_log2` to Keep `>= 0.39` |
| --- | ---: | ---: |
| `0.00005` | `0.390005` | `-0.000012` bits |
| `0.0005` | `0.389555` | `+0.001063` bits |
| `0.005` | `0.385055` | `+0.011768` bits |
| `0.01` | `0.380055` | `+0.023571` bits |

- **Empirical Evidence & Limitations (`experiments/verify_blake3_r7.py`):** The deterministic offline Python experiment verifies (i) the Phase-0 constructive witness `ctr* = 127,509,134` (`R0_const_add == 360`), (ii) bit-exact 64-lane equivalence of the compiled `44,112`-gate 4-opcode 32-bit ISA (`PEAK_REGS = 773`, `122` output NOTs, zero-move `R[0..255]` writeback) against literal 128-byte 7-round BLAKE3, (iii) full period `2,047` of the `11`-bit primitive trinomial LFSR `x^11 + x^9 + 1`, (iv) exact Barrett `q // 5` and 51-bit Quotient Filter correctness, and (v) `256/256` organizer-seeded end-to-end reduced-width (`10`-bit digest mask `ff0300...`) collisions using the exact QF + checkpointed width-32 retrace on real 128-byte messages. **Limitation:** No full 256-bit 7-round BLAKE3 collision is executed (`~2^127.84` hash equivalents), and reduced-width 10-bit mask collisions do not prove `H1-random-function-model` at full 256-bit width.

## 8. Exact Engine-Verified Gate-Ledger Summary (`hashsmash-gate-ledger-v3`)

- **Canonical Denominator (`blake3-r7`):** `D_7 = 49044` gates/hash
- **Target Compression Numerator (`blake3-r7`):** `N_7 = 57668` gates/compression
- **Absolute Gate Work Bound `B`:** `14963065390604251186864568071716504364431566` gates
- **Exact `time_log2 = ceil_12(log2(B / D_7))`:** **`127.842524812924`**
- **Resident Memory:** `1,042,496 B <= 1,048,576 B` (`memory_log2_bytes = 20`, `normalizedTimeMemoryLog2 = 127.842524812924`)

| Category ID | Basis | Count | Gates | Share |
| --- | --- | ---: | ---: | ---: |
| `phase0_ctz32` | `worst_case` | `138729938880` | `19006001626560` | `0.000000` |
| `phase0_dp_scratch_reads` | `worst_case` | `2089109667840` | `409131237349785600` | `0.000000` |
| `phase0_dp_scratch_writes` | `worst_case` | `261138708480` | `51475139938160640` | `0.000000` |
| `phase0_dag_buf_reads` | `worst_case` | `500000` | `12582528000000` | `0.000000` |
| `phase0_dag_buf_writes` | `worst_case` | `200000` | `5046271600000` | `0.000000` |
| `phase0_code_emit_reads` | `worst_case` | `44234` | `278262292992` | `0.000000` |
| `phase0_code_emit_writes` | `worst_case` | `44234` | `279020906092` | `0.000000` |
| `phase0_ctrl_k6375` | `worst_case` | `4178221335680` | `26636161014960000` | `0.000000` |
| `phase1_qf_zero_writes` | `exact` | `26215` | `661440049970` | `0.000000` |
| `phase1_init_k6375` | `worst_case` | `65536` | `417792000` | `0.000000` |
| `core_b3_xor64` | `program_enforced_limit` | `191464859737265805537009079694617258670608` | `12253751023185011554368581100455504554918912` | `0.818933` |
| `core_b3_and64` | `program_enforced_limit` | `33486238599007097291924382110455644504891` | `2143119270336454226683160455069161248313024` | `0.143227` |
| `core_b3_or64` | `program_enforced_limit` | `8515782820578855625526526128611211001797` | `545010100517046760033697672231117504115008` | `0.036424` |
| `core_b3_not64` | `program_enforced_limit` | `30088393620255310274156806116317423583105` | `0` | `0.000000` |
| `inner_s1_or64` | `program_enforced_limit` | `58218527673317223045861893980561417663` | `3725985771092302274935161214755930730432` | `0.000249` |
| `inner_s1_neq64` | `program_enforced_limit` | `5292593424847020276896535816414674333` | `672159364955571575165860048684663640291` | `0.000045` |
| `inner_lfsr_xor1` | `program_enforced_limit` | `5292593424847020276896535816414674333` | `5292593424847020276896535816414674333` | `0.000000` |
| `inner_lfsr_eq11` | `program_enforced_limit` | `5292593424847020276896535816414674333` | `111144461921787425814827252144708160993` | `0.000007` |
| `inner_exit_or1` | `program_enforced_limit` | `5292593424847020276896535816414674333` | `5292593424847020276896535816414674333` | `0.000000` |
| `inner_loop_branch` | `program_enforced_limit` | `5292593424847020276896535816414674333` | `8108253126865635064205492870747281078156` | `0.000542` |
| `outer_epoch_add128` | `program_enforced_limit` | `5171073204540322693597006171387078` | `3278460411678564587740501912659407452` | `0.000000` |
| `outer_epoch_and128` | `program_enforced_limit` | `2585536602270161346798503085693539` | `330948685090580652390208394968772992` | `0.000000` |
| `outer_epoch_eq128` | `program_enforced_limit` | `5171073204540322693597006171387078` | `1318623667157782286867236573703704890` | `0.000000` |
| `outer_epoch_branches` | `program_enforced_limit` | `10342146409080645387194012342774156` | `15844168298711548733181226909130006992` | `0.000001` |
| `stage2a_or64` | `program_enforced_limit` | `1158333689091128328413902768445630378` | `74133356101832213018489777180520344192` | `0.000005` |
| `stage2a_neq64` | `program_enforced_limit` | `82738120649366309172421626317545027` | `10507741322469521264897546542328218429` | `0.000001` |
| `stage2a_add128` | `program_enforced_limit` | `82738120649366309172421626317545027` | `52455968491698240015315311085323547118` | `0.000004` |
| `stage2a_eq128` | `program_enforced_limit` | `82738120649366309172421626317545027` | `21098220765588408838967514710973981885` | `0.000001` |
| `stage2a_branches` | `program_enforced_limit` | `330952482597465236689686505270180108` | `507019203339316742608599726073915925456` | `0.000034` |
| `stage2b_full_check_k6375` | `program_enforced_limit` | `1298597751946107270088139281127168` | `8278560668656433846811887917185696000` | `0.000001` |
| `dp_extract_vsh64` | `worst_case` | `8377600` | `9743148800` | `0.000000` |
| `dp_lane_tid_reads_32b` | `worst_case` | `130900` | `791683200` | `0.000000` |
| `dp_lane_tid_writes_32b` | `worst_case` | `131028` | `821545560` | `0.000000` |
| `dp_qf_reads_256b` | `worst_case` | `137258598400` | `3454120315217510400` | `0.000000` |
| `dp_qf_writes_256b` | `worst_case` | `34314649600` | `865805208702156800` | `0.000000` |
| `dp_qf_barrett_mul32` | `worst_case` | `137258598400` | `795825353523200` | `0.000000` |
| `dp_qf_ctrl_k6375` | `worst_case` | `2196271681536` | `14001231969792000` | `0.000000` |
| `watchdog_meta_reads_128b` | `worst_case` | `16839636` | `407384474112` | `0.000000` |
| `watchdog_meta_writes_128b` | `worst_case` | `131028` | `3236653656` | `0.000000` |
| `watchdog_ctrl_k6375` | `worst_case` | `334392320` | `2131751040000` | `0.000000` |
| `lane_reset_vsh64` | `worst_case` | `130964` | `152311132` | `0.000000` |
| `lane_reset_and64` | `worst_case` | `33526784` | `2145714176` | `0.000000` |
| `lane_reset_or64` | `worst_case` | `33526784` | `2145714176` | `0.000000` |
| `retrace_w32_add32` | `program_enforced_limit` | `37515210185723885420737591061336730488` | `5777342368601478354793589023445856495152` | `0.000386` |
| `retrace_w32_xor32` | `program_enforced_limit` | `26309368182195971593764024900158226576` | `841899781830271091000448796805063250432` | `0.000056` |
| `retrace_loop_add128` | `program_enforced_limit` | `243605260946258996238555786112576172` | `154445735439928203615244368395373293048` | `0.000010` |
| `retrace_loop_eq256` | `program_enforced_limit` | `487210521892517992477111572225152344` | `248964576687076694155804013407052847784` | `0.000017` |
| `retrace_loop_and256` | `program_enforced_limit` | `243605260946258996238555786112576172` | `62362946802242303037070281244819500032` | `0.000004` |
| `retrace_loop_or256` | `program_enforced_limit` | `121802630473129498119277893056288086` | `31181473401121151518535140622409750016` | `0.000002` |
| `retrace_loop_branches` | `program_enforced_limit` | `487210521892517992477111572225152344` | `746406519539337564474934928648933391008` | `0.000050` |
| `retrace_cp_reads_256b` | `worst_case` | `512` | `100270080` | `0.000000` |
| `retrace_cp_writes_256b` | `worst_case` | `256` | `50462208` | `0.000000` |
| `retrace_ctrl_k6375` | `worst_case` | `65536` | `417792000` | `0.000000` |
| `target_compressions` | `worst_case` | `127509139` | `7353197027852` | `0.000000` |

