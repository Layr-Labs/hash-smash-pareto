# sha256-r40: a 43,258-instruction native bit-sliced birthday walk

This package ports the round-40 package 27984c2d-fc4b-4285-a430-c5f364c10a7e (lineage f7b1dea4, fb8a3bce, b3f10279, ff37a322) to the 40-step target `sha256-r40-prefix-v1`, in the same way as the round-64 and round-52 ports 1f18d544-cd04-4177-8739-fad19d55a98a and 26d9ad0b-e6f1-4370-abb4-b36aa97ab9e6 (mpjunior92), whose program this package instantiates at round 40. That lineage's fused round kernel, `_adduc` constant folding, four-word carry fusion, `_ch3` tail and polarity-sheared walk-B encoding had not been applied to round 40; the earlier round-40 entry 27984c2d (time_log2 123.90836) uses a 43,541-record kernel with 5-byte records. At 40 steps the ported kernel has 34,096 XOR, 5,866 AND, and 3,579 OR native instructions, or 43,541 total. The implementation keeps both generators: the bounded Python generator and the freestanding C emitter build the same network, and the self-test requires byte equality, scalar equivalence, chained-walk equivalence, zero moves, recovery equivalence, and complete two-block digest agreement.

What changed relative to 26d9ad0b is round-specific data and the checkpoint recovery resolution of step 6 (Section 3.3; its loss is the term `P_rec` of Lemma 2); the rolled recovery program keeps its structure. `ROUNDS = 40` and `UNIT = C = 2896`; the round-constant table has the first 40 SHA-256 constants; the C emitter's `RND` is 40 and its schedule array has 40 words; the addition-choice table has one all-zero entry for each of the 56 nonconstant `addm` sites; the two per-bit tail shear masks were re-chosen for round 40 (`QM = 0x74a40866`, `XM = 0x46eb57e6`, Section 1.1); the register file has 898 data registers. The recovery loop runs four rounds per iteration and covers rounds 10 to ROUNDS - 7; at round 40 that is 24 rounds, a multiple of four, so the per-call program runs the unchanged loop body six times from memory offset 0 (Section 3.3). The digest-network guard in `Gen._baseline` (taken only when the absorbed constant is zero) is kept from 26d9ad0b; every kernel four-variable sum has zero constant, so the emitted body is unaffected (Section 6). The per-call recovery charge is itemized (Section 3.3), including the re-set of the registers a call overwrites.

The native body instruction remains exactly 32 bits: a 2-bit opcode and three 10-bit register fields. The fourth opcode now means a two-input AND with the second input inverted. Its fixed, straight-line circuit occupies 173,032 bytes. Control and recovery use fixed 5-byte records; the postpass and its charge are described in Section 3.8.

The offsets, masks and all-zero addition hints are fixed public data of this attack. The six offsets come from the cited prior round-40 entry 27984c2d; no candidate selection is executed in this attack. The only live builder is the bounded native final emitter, charged by the direct setup component in the "Bounded native emitter setup charge" subsection below. The final plan stores 136,192 completed trails in 136,455 slots; search memory is 1,048,573 bytes.

The historical collision-frontier-v5 word-operation ledger (not the present gate score) is

```
N = 57750293778716598382544210517634122693149 word operations
historical v5 word-operation log2(N / 2896) = 123.907106194023
```

The historical v5 claim rounded upward to the separately archived v5 score. The current gate-ledger claim appears in the final operation-split section. Setup memory is 623,009 bytes. H1 is the score-critical success premise.

## 1. Target and relation

Target `sha256-r40-prefix-v1` (the Pareto lane `sha256`, round 40; the first 40 of the 64 SHA-256 steps on every block). The two colliding messages have 64 bytes each. With x a 256-bit integer and y0..y7 its eight 32-bit words (big-endian, y0 the highest), M(x) is the 16 big-endian words W0..W15 with
- W0..W7 = the constant words 3e73281c, 752d8ed2, ad19eff1, 7250fceb, d4095422, 44fdb519, 43f22c5b, d8d6aac4 (computed from the standard IV by `_anchor_prefix` so that the eight new a-words of steps 0..7 are K9 - K8, -K9, 0, 0, 0, 0, 0, 0; the working state after step 7 is therefore (a,b,c,d,e,f,g,h) = (0, 0, 0, 0, 0, 0, -K9, K9 - K8), which makes steps 8 and 9 cheap),
- W8 = y0, W9 = y1, and W(8+k) = y_k - K(8+k) modulo 2^32 for k = 2..7.
FIPS 180-4 padding appends 0x80, 55 zero bytes and the 64-bit length 512: the padded message is 128 bytes, two blocks, and block 2 is the same for every x. The target runs the steps 0 to 39 on each block, block 1 from the standard IV and block 2 from the chaining value cv1 = IV + s(x) word by word, where s(x) is the working state after step 39 of block 1; the digest is the result of block 2 with its feed-forward (`verifier/hash_functions.py:digest(M(x), "sha256", 40)`). The profile's message domain is "finite byte strings of bit length below 2^64"; a 64-byte string is in it.
Write a_i, e_i for the a and e words after i steps of block 1 (a_0, e_0 from the IV), T1_i for the T1 of the step that produces them and W_j for the schedule word of step j. With the fixed 32-bit polarity masks `QM = 0x74a40866` and `XM = 0x46eb57e6`, f(x) is walk B (4684dfc2) with per-bit polarity-matched disjoint-support shears on Q and X. Define the eight words bw = [e_37, e_38, a_33, a_34, Q, T1_36, X, Y] with X = e_35 + Ch(e_38, XM, e_36) + W_38 (at bit j: `e_38[j] | e_36[j]` when `(XM >> j) & 1 == 1` and `~e_38[j] & e_36[j]` when `(XM >> j) & 1 == 0`; since `Ch(e2, e3, e4) = Ch(e2, XM, e4) + (e2 & e3 & ~XM) - (e2 & ~e3 & XM) mod 2^32`, the inverse adds `(e2 & e3 & ~XM) - (e2 & ~e3 & XM)`), Q = T1_35 + Ch(a_34 ^ a_33, a_32, QM) (at bit j: `~(a_34[j] ^ a_33[j]) | a_32[j]` when `(QM >> j) & 1 == 1` and `(a_34[j] ^ a_33[j]) & a_32[j]` when `(QM >> j) & 1 == 0`; since `Maj(a6, a7, a8) = Ch(a6 ^ a7, a8, QM) + (a6 & a7 & ~QM) - (~a6 & ~a7 & QM) mod 2^32`, the inverse adds `(a6 & a7 & ~QM) - (~a6 & ~a7 & QM)`), and Y = e_36 + W_39. Then f(x) is the 256-bit integer whose eight 32-bit words, most significant first, are bw[6], bw[1], bw[7], bw[0], bw[5], bw[4], bw[2], bw[3] = X, e_38, Y, e_37, T1_36, Q, a_33, a_34 (the permutation PERM = (6, 1, 7, 0, 5, 4, 2, 3), the order with no register move, Section 3.2; `enc_words`, `words_of` and `int_of` in the program). In particular the low 32 bits of f(x), which hold the distinguished-point test bits of Section 2, are a_34, and the next word up is a_33. In the program these are bw = [E[r-3], E[r-2], A[r-7], A[r-6], ..., T[r-4], ...] with r = 40. These words determine s(x): the program's `enc_invert` recovers a_35 = Q + (a_34 & a_33 & ~QM) - (~a_34 & ~a_33 & QM) + Sigma0(a_34), then a_36, a_37, a_38, the T1 values of the 0-based steps 38 (= X + (e_38 & e_37 & ~XM) - (e_38 & ~e_37 & XM) + Sigma1(e_38) + K_38) and 39 and the whole state, by additions, subtractions and the round functions. The walk is g(x) = f(x) XOR q, q the fixed 256-bit mask `e7309a100cc5bf67eea64df025e3b2545785e20fdeb3df8208948c9c227bb195` (127 output planes that the generator leaves complemented instead of spending a NOT).
So g(x) = g(y) gives s(x) = s(y), hence the same cv1, the same block 2 and equal digests. x != y gives M(x) != M(y), since x -> W8..W15 is a bijection. The construction outputs two distinct 64-byte messages with equal complete 256-bit digests.
The selftest (`python3 bssha.py --selftest`) compares the program with scalar g on 2,560 lanes, including all-zero and all-one inputs, checks four chained steps, checks the inverse on 10,000 random states, checks the recovery program and experiment digest network, and runs six width-16 search attempts. It also runs the independent ordinary builder and requires byte equality with the normative bounded emitter.

### 1.1 Choice of the tail shear masks

`QM` and `XM` choose two disjoint-support forms of Maj and Ch; `enc_invert` undoes the exact shear, so either public fixed mask gives a bijective encoding of the same state and collision relation. This package fixes QM=0x74a40866 and XM=0x46eb57e6 in its source. The historic choice of these design constants is not a selection loop in the attack. The public prior entries cited in dependencies.json supply the inherited encoding and all-zero hint baseline.

## 2. The construction (program `experiments/bssha.py`, sections 4 to 6)

Parameters for n = 256: N = 2^256, 256 lanes. A point x is distinguished when its low 20 bits are zero and the 102-bit number F = (x >> 20) mod 2^102 is below Tp = 2104. Thus D = 122, theta = 2104 / 2^122, and L = 664613997892457936451903530140172288 / 263 = 2^110.96108. The key is the 36 bits of x above bit 121 followed by the 12-bit encoding of F. It has 48 bits; F < 2104 < 2^12.
One fresh uniform 256-bit word r (one operation).
Trail t (t = 0, 1, 2, ...) starts at s_t = r + t mod 2^256 and follows x -> g(x) until a DP.
1. 256 trails run in the 256 lanes: lane l of the bit planes holds the current point of its trail. A batch is one evaluation of g for all 256 lanes by the generated program of Section 3.2. The start of a trail is the point of its lane before the batch in which it was inserted.
2. After every batch the stage-1 test (Section 3.3) forms the 256-bit mask of lanes whose 20 low planes are all zero. If it is zero, the next batch runs at once.
3. For each set bit of the mask, the lane is extracted and the window test F < Tp decides whether it is a DP. If `key + 1` is in the table, go to step 6. Otherwise write `key + 1` into 48-bit slot t and start the next trail in that lane. Zero is the unwritten sentinel. The slot position is t, so neither t nor the length is stored.
4. At every multiple of S = 2^48 batches: a lane whose trail has age >= c = ceil(17 L) batches is restarted with a new index (a cut trail).
5. The search halts (failure) after B batches, after e2max stage-1 hits, when the table holds 136,192 keys, when an eighth trail would be cut (`CMAX = 7`), or if step 6 finds no pair.
6. Recovery (checkpoint resolution). The two finished trails share a distinguished-point key. Pass 1 walks both from their starts together (two lanes of one batch per step) until each reaches a distinguished point, at most c_r = ceil(12.4 L) = 31335412828389651756667694957179226 steps (else a halt), keeping every D-th point of each trail in the table region, with D = ceil(c_r / kchk) and kchk = 12,791 stored checkpoints per trail. Pass 2: with A the longer trail and d the difference of the two lengths, a bisection over the stored checkpoints brackets the first index at which A (shifted by d) meets the shorter trail B, and then both walk together at most D steps to the first equal outputs. Unequal ends, or B starting on A, mean no pair (a false key match, charged in Section 4). The first predecessor pair a != b with g(a) = g(b) is returned. The rolled two-lane program is unchanged: 404 fixed 5-byte records in total, of which 76 are one-time initialization records, executing 1,393 records per call. Pass 1 runs at most c_r steps; pass 2 at most 17 D batches (16 single-lane checkpoint walks of at most D - 1 steps and one joint walk of at most D) and 16 bisection probes.
Constants printed by `--ledger`: Tp = 2104, L = 664613997892457936451903530140172288 / 263, B = 1324482166435140000000000000000000000, Q = 339067434607395840000000000000000000000, e2max = 646719807829658203125000000000064, c = 42959840167953554827689581796132810, capr = 42959840167953554827971056772843466, c_r = 31335412828389651756667694957179226, kchk = 12,791 (D = 2449801643998878254762543581986), and tmax = 136,192. The 136,455 total slots cover 256 initial trails, all stored trails, and seven cut trails. The maximum trail number is 136,454 < 2^18; the boundary test asserts it.
Per attempt: one fresh r; no restart, no amplification, no stored collision; no nonuniform advice (the mask q is a constant of the program).

## 3. Operation ledger

### 3.1 Machine
Machine model of this entry (declared cost-model prices). The benchmark's cost model reads (collision-frontier-v5, `cost_model`): "Classical probabilistic 256-bit word RAM. One selected-round target compression or sponge permutation costs one unit; every other primitive word operation costs 1/C units"; its primitive operations are "256-bit load or store", "addition/subtraction modulo 2^256", "bitwise AND/OR/XOR/NOT", "shift or rotation", "comparison", "conditional branch", "independent uniform random 256-bit word"; its memory includes "code", "working state", "tables". It fixes the word size and prices operations and memory; it gives no register count and no instruction size. For round 40 the organizer contract sets `reference_operation_cost = 2896` (`python3 scripts/pareto_candidate.py --family sha256 --rounds 40 --show-contract`).
This entry declares a load/store machine with 256-bit words and 901 registers, 898 data registers and three pointer registers. Charged, one operation each: every XOR, AND, OR and NOT of a 256-bit register, every register move, every set of a register to a constant, every load and store, every pointer addition, comparison and conditional branch, and the one random word. Nothing is free except renaming a bit-sliced rotation.
The body uses a fixed 32-bit record with a 2-bit opcode and three 10-bit register fields. Opcode values 0, 1, 2 and 3 mean XOR, AND, OR and AND with inverted second input. At setup, the fixed record list is lowered to a straight-line Boolean circuit; no trial-dependent PC fetch or instruction selection occurs online. The gate-ledger prices the resulting two-input gates, with inversion free under the activated Pareto gate policy. `Prog.run`, `Prog.compile`, and `Prog.fast` are test mirrors only. All 43,258 kernel records occupy 173,032 bytes.

### 3.2 One batch = 43,283 operations for 256 trails
Representation is bit-sliced: one 256-bit machine word holds one bit position for 256 trails, and a SHA-256 rotation only renames planes. Signals carry a node and a free polarity bit. The pivot full adder costs five gates. `add3` carries the pair `(u,U)`, representing `1 if U else 2u`; its T0, T1, and T2 templates cost nine gates per ordinary column and eight at bit 30. The self-test exhausts all 32 input rows for each template relation.

The round fusion passes `h[0]` and `u[0] = h[0] XOR Ch[0]` into `add3`. Bit 0 combines the half-adder on the other two operands with the `h + Ch` carry in seven gates for either absorbed carry. At bit 1, `_add_u` begins from a carry-free root and may use the alternate `ch1 = f1 XOR (~e1 AND (f1 XOR g1))` form when its stored polarity avoids a penalty, while `_adduc` folds the round constant into `h + u` across suffix columns `m..31` using the 96-word `UCD` template table. The selector absorbs `c0 + 2c1 + delta` into the folded constant, and splits `W[16]` and `W[23]` into carry-saved sums plus deferred constants across steps 19..24. These are exact rearrangements of `h + Ch + Sigma1 + K + W` and are checked against scalar SHA-256.

For every four-variable sum with zero absorbed constant, `addm` orders `(A,B,D,C)`, computes `add3(A,B,C)` with the bit-0 half-adder carry `D0`, and then adds `[0,D1..D31]`. The outgoing bit-0 carry occupies the otherwise unused pair-carry slot at bit 1, so the second adder's bit 1 is a two-gate half adder. At round 40 there are 15 such sums (the 15 of round 40 plus the schedule words W38 to W37; at round 40, W38 and W39 are three-operand sums because their `sigma1` terms are deferred into X and Y).

The walk-B tail uses the per-bit shears `QM = 0x74a40866` and `XM = 0x46eb57e6`. `_ch3` fuses `B + Ch` into the first `add3`: each column forms `w5 = hg XOR (e AND (f XOR g))` and selects a polarity-matched multiset of `[W,a,Sigma1(e)]`. Its column relation is exhaustively checked. `enc_invert` applies the matching Q and X corrections, so equal walk values imply equal block-1 states and complete digests. The tail also defers the `sigma1` terms of W_38 and W_39 into X and Y (W_38 and W_39 are formed only as `W(i-16) + sigma0(W(i-15)) + W(i-7)`), which is exact because X and Y are the only consumers of W_38 and W_39.

The schedule advances `W[21]` and `s23_raw` to step 19, defers the constant adders for `W[22]` and `W[23]` until after their rounds, and advances `W[32]` to step 31. The streaming allocator routes short-lived nodes into idle output targets and otherwise takes a dying operand or the lowest free non-target register. The output permutation `(6,1,7,0,5,4,2,3)` needs zero moves. With 898 data registers the shipped allocator emits zero moves; 898 is the smallest count with that property in a scan of 880 through 1,000 data registers, and the register file is priced at that size.

The normative round-40 attack starts from public fixed prefix and offset words, masks and all-zero hints.
The six offset constants `-K10..-K15` are the published round-40 choice of 27984c2d.
No offset candidate loop, mask scan, selector audit or register-count scan runs in the attack.
These were design-history explorations, not per-attempt or executed preprocessing steps.
The final source embeds the constants; no input-dependent advice or mutable candidate list is supplied.

The final network is built exactly once by the bounded freestanding native C emitter `GEN_C`.
Its complete source is recoverable from the experiment by `bssha.py --gen-c`.
The C program uses static arrays: `code[43541][4]`, `uses[43798]`, CSE slots and recent ring,
plus fixed output/order arrays of 256 entries. It calls no allocator or library sort.
Output ordering uses `sortent`, an explicit insertion sort on at most 256 entries.
For each entry, the while-loop shifts at most the number previously inserted; hence
there are at most sum(i, i=0..255)=32640 32-bit key comparisons and 32640 two-array shifts.
Counting two reads per comparison, two reads/two writes per shift, two final stores,
and two `onode` reads per tested entry gives at most 196864 addressed array accesses.
All these operations are inside the native emitter's metered 2^100-gate direct component.
The emitter has a 2^32 basic-block fuel counter; each block is bounded below 2^16
native instructions; each instruction, including a full gate-RAM array selection,
is overcharged at 2^48 Boolean gates on the <=2^20-byte fixed state.
Thus its complete supported circuit is below 2^96 gates, with 2^100 charged.
Fixed-array writes/reads are implemented by the same explicit byte-selector circuit
described in the "Bounded native emitter setup charge" subsection below; they are included in that direct component, not in neutral K.
The final builder's recorded output is 43541 instructions and 898 data registers.
No unsupported Python sort/container operation appears in the priced native path.


Executed per batch: 33,813 XOR + 5,583 AND + 283 AND-with-inverted-input + 3,579 OR = 43,258 two-input gates. Inversion, constants and wiring are free under the Pareto gate policy. Per lane evaluation this is 168.977 gates before the 25 controls.
Validation is by the bounded emitter, its stream hash, the independent builder comparison, the exhaustive algebraic checks inherited from the frontier, and the scalar and end-to-end tests described in Sections 1 and 6.
The generator runs once at the start; its work is charged in the setup row (3.3), its code and peak storage in Sections 3.6 and 7.

### 3.3 Loop, stage 1, handlers and the other events
One batch: 43,258 body gates + stage-1 test 22 + loop control 3 = 43,283 gates. Stage 1 uses 19 ORs, one free NOT, one comparison, and one branch; its gate-ledger categories remain conservative. A DP has all 20 low bits zero, so its lane is flagged.
Loop control of the batch loop: counter increment, compare with the next slice limit, branch back: 3 operations.
Handlers are charged per event at the stated operation bounds and stored as fixed 5-byte control records:
- Stage-1 hit: store the 256 planes to an 8 KiB copy (256 stores), extract the lane (9 per plane, 2,304), find the lane in the mask (at most 8 halving steps of 5), window test of F < Tp (at most 15), counters. Below 2,800; charged **2,800** per hit. The hit budget e2max is enforced by a halt.
- Finished trail: key formation, sentinel encoding, the slot write, the new start, insertion of its 256 bits, reload of the planes, lane arrays, and counters fit below 3,800 operations. The key scan is charged six operations per slot, including extraction, comparison, and branch. The source increments the counter and scans before its `finished > tmax` halt, so the ledger charges `tmax + 1` handled events. At most `tmax` keys are stored.
- Slice check (every 2^48 batches): charged **1,300** each. Cut trail: charged **4,200**; at most 7 cut trails (`CMAX = 7`).
- Historical compact recovery reference (`RecProg`): a second program evaluates g for two chain values at once, in bits 0..31 and 128..159 of each word. The message and constant array has 64 words (40 schedule words and the 24 constants K10..K33 of the rounds before the tail), or 2,048 bytes. Preloaded tail constants and masks remove repeated setup; the preloaded offsets and the state registers that a call overwrites are re-set before each call and charged in the recovery batch below. The loop body (four rounds and four schedule words per iteration, with the live-register permutation of 26d9ad0b) needs a multiple of four rounds; at round 40 the rounds before the tail are 10..33, 24 rounds, a multiple of four, so the per-call program runs the unchanged loop body six times with its memory pointer starting at 0 (rounds 10..33, schedule words W16..W39). There are 404 fixed 5-byte records in total (76 one-time initialization records and 328 records of the per-call program) and 1,393 executed records per call. The self-test compares this program with scalar g.
- Conservative recovery batch charge and checkpoint cost for OS7. One recovery call runs 1,393 records plus at most 76 surrounding operations, or 1,469 operations per batch, the same in both passes. The checkpoint recovery is charged `c_r * (1,393 + 76) + kchk * 80 + 17 * D * (1,393 + 76) + 16 * 100 + 600 + 76`, with c_r = 31335412828389651756667694957179226, kchk = 12,791 checkpoint pairs and D = ceil(c_r / kchk) = 2449801643998878254762543581986: pass 1 is at most c_r recovery batches (both trails walked together); the at most kchk checkpoint pairs stored are charged 80 operations each (one 64-byte pair store); pass 2 is at most 17 D recovery batches (16 single-lane checkpoint walks of at most D - 1 steps and one joint walk of at most D) and 16 bisection probes at 100 operations each; 600 + 76 are the call and setup plus the one-time initialization records. The 76 surrounding operations are itemized as: 10 re-sets of registers whose start value the call reads and that a call overwrites (registers 5, 6, 10, 11, 12 hold the offsets `-K10..-K14`, register 30 holds `W0`, and registers 3, 4, 7, 8 must start at zero; the participant found this set by perturbing every non-input register before a call, and checked at round 40 that perturbing any other register leaves the output unchanged (the eight it reads are preloaded constants that no call overwrites) and that five consecutive calls with exactly these ten re-sets reproduce scalar g), 8 copies saving the predecessor pair, 34 for the two-lane equality test (per word: shift by 128, XOR, mask, OR-accumulate; then compare and branch), 18 for the pass-1 DP test (mask, compare, branch, window test of at most 15), 3 for counter increment, cap comparison and branch, and 3 spare. Every recovery batch is charged all 76 regardless of pass.
- Historical v5 setup and emitter only: fixed work was 813,600; Section 3.6 gives 83,642,321 measured wasm operators. The old word-operation ledger charged `813600 + 2 * 83642321 + 1 = 168098243` operations. The current gate ledger instead charges the guarded native emitter at its separate `2^100` gate cap.
Code size: 173,032 bytes of body records, 2,020 bytes for 404 recovery instructions, and 6,395 bytes for the other 1,279 control instructions. Total fixed code is 181,447 bytes.

### 3.4 Historical collision-frontier-v5 total
All counts are upper bounds enforced by halts (Section 2, step 5). The exact integers are printed by the program of Appendix A.
| item | bound (operations) |
| --- | --- |
| main loop: B * 43,283 | 57,338,157,467,143,645,740,000,000,000,000,000,000,000 |
| slice checks: ceil(B / 2^48) * 1,300 | 6,117,157,683,027,876,657,889,600 |
| stage-1 hits: e2max * 2,800 | 1,810,815,461,923,042,968,750,000,000,000,179,200 |
| finished events: 136,193 * (3,800 + 6 * 136,455) | 112,022,828,290 |
| cut trails: 7 * 4,200 | 29,400 |
| recovery: c_r (1,393 + 76) + kchk * 80 + 17 D (1,393 + 76) + 16 * 100 + 600 + 76 | 46,092,900,341,359,982,417,201,028,892,970,244,928 |
| setup and generator | 168,098,243 |
| historical offset exploration (v5 archive only; absent from current gate ledger) | 461,900,436,782,186,496 |
| historical selector exploration (v5 archive only; absent from current gate ledger) | 114,560,315,521,236,992 |
N = 57,750,293,778,716,598,382,544,210,517,634,122,693,149 operations.
The preceding N/2896 is the historical v5 word-operation score. The current gate-ledger numerator and 60,998-gate denominator are given below. The walk never computes block 2: equal block-1 states give equal digests.

### 3.5 Register file and smaller files
Declared prices: the machine has 901 registers of 256 bits: 898 data registers (Section 3.2) and three pointers. The register file is counted as 28,832 bytes.

### 3.6 Bounded emitter and peak setup storage

The freestanding C source decoded by `experiments/bssha.py` from the included immutable `certificates/gen_c.b85` blob as `GEN_C` is the normative setup implementation. `python3 experiments/bssha.py --gen-c` prints its exact 25,566 bytes. Its SHA-256 is `7ca1e82fbd15eda0cf0253a3f1534b4361af4754878c5cce8e9200645d95505c`. Pass 0 counts uses and output nodes. Pass 1 rebuilds the same network, allocates registers online, and writes native 32-bit instructions directly to the final code buffer. The emitter enforces `MAX_NODES = 43,798`, `MAX_RECORDS = 43,541`, 898 data registers, a 1,024-slot CSE table, at most 900 occupied slots, and every packed-field bound.

The C emitter reports the 15-field tuple

```text
(records=43541, registers=898, nodes=43798, calls=174430,
 moves=0, error=0, XOR=34096, AND=5866, OR=3579,
 code=174164, counters=16384, uses=43798, state=28928,
 choices=56, constants=640).
```

The original bounded emitter produces 174,164 bytes with SHA-256 `692ec1daa20ed4b9220cafc64e09be1d31084d2df80e9555c3c66797c23ff122`. The charged fixed postpass produces 173,032 bytes with SHA-256 `bd3ccdd1c38b2ce44d3ef666cdf1f0198706afcf59eacfc21f9584cfa585c185`; the polarity mask remains `e7309a100cc5bf67eea64df025e3b2545785e20fdeb3df8208948c9c227bb195`. The Python experiment checks both hashes and all 15 original emitter fields before its scalar and end-to-end checks.

The participant compiled `GEN_C` with wasi-sdk 34 (clang 23.1.0-rc3 and its wasm-ld) using the flags of 26d9ad0b:

```sh
clang --target=wasm32 -Oz -ffreestanding -fno-builtin -nostdlib -c emitter.c -o emitter.o
wasm-ld --no-entry --allow-undefined --strip-all emitter.o -o emitter.wasm
```

The stripped 20,630-byte module has SHA-256 `c680c771732128a0337e342f9012a1546a13e5b79d8bc1ef941965374389ddc2`. `llvm-objdump -d` counts 8,768 static instructions. Participant measurement with the Wasmtime Python runtime 49.0.0 and fuel enabled reports exactly 83,642,321 fuel units consumed by exported function `run` (initial minus remaining fuel); the module reported the same 15 fields, polarity mask and stream hash as the Python mirror. Charging two word operations per fuel unit plus one covers the measured and structural operators:

```text
2 * 83642321 + 1 = 167284643 operations.
```

The organizer does not compile or execute the wasm module. The compiler version, module hash, static instruction count, and fuel count are participant-run setup accounting. The organizer runs the Python mirror and checks the emitted bytes. The setup row is negligible: any bound below 2^100 operations would leave the claimed `time_log2` unchanged.

The emitter image has 8,768 instructions at 36 bytes, or 315,648 bytes. Its scratch is 77,518 bytes:

```text
use counts                                                   43,798
recent gates                                                    128
CSE keys and values                                           8,192
free and pending register maps                                  256
W array (40 words)                                            5,120
WS array and WCV words                                        2,112
V and Y arrays                                                2,304
14 one-word scratch arrays                                    1,792
X2, AM, and A3 scratch arrays                                   384
TB carry arrays                                               1,408
four tail scratch arrays                                        512
AW pointers                                                      32
six output and allocator arrays                               6,144
output polarities                                               256
info block                                                       92
17 scalar globals                                                68
alignment allowance                                             128
state subtotal (the preceding 16 rows)                       28,928
addition choices                                                 56
IV, K, PW, PERM, and UCD constants                              640
shadow stack                                                  4,096
total                                                       77,518
```

`experiments/bssha.py` computes the 28,928-byte state and 640-byte constant subtotals from named arrays and compares them with the C report. Complete setup memory is

```text
182579 program bytes + 16384 counters + 28832 registers
+ 2048 recovery arrays + 315648 emitter image + 77518 scratch
= 623009 bytes.
```

Search memory is code 182,579 + counters 16,384 + registers 28,832 + recovery array 2,048 + table 818,730 = 1,048,573 bytes. The executed native final-emitter setup stays below 412,257 bytes (see the "Bounded native emitter setup charge" subsection below); the historical count-only candidate explorations are not attack runtime or ledger rows.

### 3.7 Preprocessing

The current gate ledger charges the executed native final emitter and fixed initializer as direct components, with full memory-selection and control coverage. The older v5 figures below are an archival comparison only; no candidate-selection loop runs in this attack. Public fixed constants are part of the algorithm description.

```text
historical_v5_discovery_log2 = 47.50015411333749 (archival, not an OS5 charge).
```

The historical v5 preprocessing claim rounded this upward to 47.50016; the present gate-ledger value is in claim.json.

## 4. Success probability

Heuristic H1 (model premise, Section 5). Let F be a uniformly random function from 256-bit values to 256-bit values and N = 2^256. Write A_F for the procedure with every evaluation of g replaced by an evaluation of F (lazy sampling), and P_F for its success probability over the fresh word r and over F. H1 states that the probability that the single attempt succeeds on the fixed target is at least P_F. The premise compares two success events; it is not a statement about the entropy of r or about the target as a random object, and it is declared, not proved. Lemma 2 below is a theorem about F with no premise: its inputs are Lemma 1 (a statement about g itself) and the lazy-sampling facts of Step 1 (statements about F, exact for the adaptive choices of the program: which trails finish, are cut or abort depend on earlier outputs). H1 enters only in the passage from A_F to the real attempt; its clause (d) (Section 5) says that g has the collision hazard that F has by construction. The numbers below are printed by `python3 bssha.py --loss` (the function `_lossq`); Appendix A recomputes them with its own copy.

Lemma 1 (a statement about g itself, no premise). Let x != y be evaluated inputs on two different finished trails with g(x) = g(y), both trails of length at most c_r = ceil(12.4 L). Both trails continue identically from g(x), so they end at the same DP with the same key and step 6 runs on them. Pass 1 reaches both DPs within c_r steps and keeps the D-spaced checkpoints. With A the longer trail and d = l1 - l2 the difference of the lengths, the predicate P(j): A_(j + d) = B_j holds at j = l2 (the common DP) and, once true, stays true (A_(j + 1 + d) = g(A_(j + d)) = g(B_j) = B_(j + 1)); P(0) is false, because if the start of B were A_d every point of B would be a point of A, and as a finished trail repeats no point, g(x) = g(y) would force x = y. The bisection keeps P(lo D) false and P(min(hi D, l2)) true, so the first j with P(j) true lies in (lo D, min(hi D, l2)], and the joint walk from A_(lo D + d), B_(lo D) reaches it within D steps; the pair returned there satisfies g(x) = g(y) with x != y, so f(x) = f(y); the recovery checks equality before it returns.
The key determines F because F < 2104 < 2^12 and the low 12 key bits hold F. Equal keys of two DPs can differ only above bit 157. The lanes do not interact.
The stage-1 test loses no event. A 48-bit key match without a merge ends the run; its probability and one recovery are charged.

Lemma 2 (for the random function F; no premise). Let LANES = 256, B batches, Q = 256 B evaluations, N = 2^256, theta = Tp / 2^122 = 1 / L, c = ceil(17 L), c_r = ceil(12.4 L), S = 2^48, M = c + S, N' = (1 - theta) N, q = Q / L = 134175.2289, tmax = 136,192, and CMAX = 7. Let Pi_m = product from i = 0 to m - 1 of (1 - i/N'), PP = Q(Q - 1)/(2N'), and H = (Q(Q - 1)/2 + 2^18 Q)/N'. Let k = 136913 be the least integer with e^-q (e q / k)^k <= 2^-40, n2 = k + 263, p = e^(-c/L), and p2 = e^(-(c-1)/L) (1 + (c - 1) theta / (1 - theta)). Let F be uniformly random on 256-bit values and P_F the success probability when every evaluation of g is replaced by lazy sampling from F. Then
    P_F >= 1 - P_coll - P_delay - P_own - P_long - P_age - P_rec - P_dist - P_cut - 2^-40 - P_key - P_table - P_tiny,
where
    P_coll = 0.608696186450 (the no-useful-collision term shift * Pi_Q of Step 2, shift = 1/(1 - kQ/N')),
    P_delay = 0.001156523978,
    P_own = 7.399816e-06,
    P_long = 7.001061e-07,
    P_age = 3.699385e-07,
    P_rec = 2 PP e^(-(12.4 L - 1)/L) (1 + (12.4 L - 1) theta / (1 - theta)) = 5.479570e-05 (one of the two recovered trails is longer than c_r, so pass 1 of the recovery halts),
    P_dist = 3.673535e-06,
    P_cut = 1.553592e-05,
    P_key = C(tmax, 2) / (2^36 Tp) = 6.414229e-05,
    P_table = 6.712656e-07,
    P_tiny = P_start + P_DP-repeat + P_same-batch + P_60 + 2^-90,
    P_start = Q 2^18 / N = 7.676215e-34,
    P_DP-repeat = k^2 L / N' = 4.090950e-34,
    P_same-batch = 255 Q / N' = 7.467021e-37,
    P_60 = exp(-300 + (e^5 - 1) H) = 3.117790e-99.
Step 7 derives every component and proves that the two remaining stage-1 tails fit together inside the charged `2^-90` reserve. Appendix A evaluates each component with outward rounding.
The numbers are printed by `python3 bssha.py --loss` (the function `_lossq`) and Appendix A recomputes the whole bound in exact rationals and 60-digit decimals (`certify`, outward rounding) and asserts the result >= 0.39: P_F >= 0.390000001000 (the program's float value, planned at the target 0.390000001, is 0.390000001). The program's B is the least multiple of 10^21 for which the float bound reaches 0.390000001 (Appendix A). H1 (Section 5) is the only premise of this entry: it states that the real attempt succeeds at least as often as A_F.

Proof.
Step 0 (notation). A trail is the run of evaluations of one lane between two restarts; a(t) is the number of earlier evaluations of the trail of t (its age); the length of a trail is its number of evaluations. A trail is finished when an evaluation returns a distinguished point (DP; that evaluation is its last), cut when a slice check restarts it at age >= c, open when the halt comes first. Every length is at most M, and a trail of length at most c is never cut. An evaluation is fresh when its input has not been evaluated before. A collision is a fresh evaluation whose value equals an earlier value (an earlier output or a start). The starts r + t' (t' < 2^18) differ from every value the run produces except with probability Q 2^18 / N (r is uniform and independent of F); this event is excluded below and charged in P_tiny, so a non-fresh evaluation exists only after a collision on its trail.

Step 1 (lazy sampling with a lottery). Realise F by independent uniform values V_1, V_2, ...: the t-th evaluation returns V_t if it is fresh and the value stored for its input otherwise. This is the lazy sampling of F for every adaptive choice of the points. Put xi_t = 1 when V_t is a DP. The xi_t are independent Bernoulli(theta), one per evaluation index, fresh or not; given all of them the V_t are independent and uniform on their class (the theta N DP values, or the N' other values). Index t belongs to lane (t - 1) mod 256, and the lane positions of a lane are its indices in increasing order; the lottery is extended beyond Q by further independent draws (used in the proof only). G_t is the history of the first t evaluations together with the whole lottery; F_t is the history of the first t evaluations together with xi_1, ..., xi_t only.
(L1) If t is fresh and xi_t = 0, then P(V_t = v | G_(t-1)) = 1 / N' for every non-DP value v (and 0 for DP values), and the events for different v are disjoint.
(L2) Whether t is fresh, its input, its batch, its age and the trails before t are determined by G_(t-1).
(L3) The lottery of a lane is i.i.d. Bernoulli(theta); the lanes are independent. Scanning the lanes one after the other, a scan that takes from each lane a number of positions that is a stopping time of that lane (with further independent coins after the run) reads one i.i.d. Bernoulli(theta) sequence.
(L4) N1 = xi_1 + ... + xi_Q is exactly Binomial(Q, theta), so P(N1 >= k) <= e^-q (e q / k)^k <= 2^-40 (Chernoff: the binomial moment generating function is below the Poisson one); P(N1 >= k) is charged once, as 2^-40.
(L5) The run up to evaluation t is F_t-measurable (it depends on V_1, ..., V_t only, and V_s depends on xi_s and an independent uniform). If s is a stopping time of (F_t), the lottery after s is independent of F_s and i.i.d. (strong Markov property of an i.i.d. sequence).

Step 2 (the free run and the first collision). Given the whole lottery xi, the free run is the run in which every evaluation is fresh: the trail boundaries (a DP at every xi = 1, a restart of a trail of age >= c at a slice check), the ages a(t), the lengths and the batches are functions of xi alone, and so are the sets of long trails (a trail is long when its first c coins are all 0, i.e. when it has c evaluations without a DP; the other trails are short, of length at most c, and are never cut) and the numbers rho(y) = the number of evaluations of the lane of y after y up to and including the first with xi = 1. Let n0(t) be the number of s <= t with xi_s = 0. Let tau be the first t with xi_t = 0 whose value V_t equals V_y for some y < t with xi_y = 0 (the first collision of the non-DP class), E1 the event that a start equals a value of the run (Q 2^18 / N), E2 the event that some DP-valued evaluation equals an earlier DP value (on N1 <= k - 1 its probability is at most k^2 L / N': a DP-valued evaluation is uniform on the theta N DP values, at most k - 1 earlier DP values exist, and there are at most k - 1 such evaluations). Outside E1 and E2 the real run is the free run up to tau (every evaluation is fresh), and until then the non-DP values are independent uniform on the N' non-DP values (L1). Hence, for t with xi_t = 0 and y < t with xi_y = 0,
    P(tau = t, V_t = V_y | xi) = Pi_(n0(t) - 1) / N',    sum over y of that = Pi_(n0(t)-1) - Pi_(n0(t)),    P(tau <= Q | xi) = 1 - Pi_(n0(Q)).
On N1 <= k - 1, n0(t) - 1 >= t - k, and Pi_(t-k) <= Pi_(t-1) / (1 - kQ/N') for t <= Q (Pi_(t-1) = Pi_(t-k) times at most k - 1 factors that are each at least 1 - Q/N'; Pi_m = 1 for m <= 1). Pi_m is bounded by exp(-m (m - 1) / (2 N')) from above and by exp(-m (m - 1) / (2 N') - (m - 1) m (2m - 1) / (6 N'^2)) from below (ln (1 - x) >= -x - x^2 for 0 <= x <= 1/2).

Step 3 (a first collision with a good partner is output). Say that the pair (t, y) with tau = t and V_t = V_y is good when (G1) y is not on the trail of t, (G2) b(y) < b(t), (G3) the trail of y is short, (G4) rho(y) <= B - b(t) and a(t) + rho(y) <= c - 1, (G5) a(t) + rho(y) <= c_r - 1 and a(y) + rho(y) <= c_r - 1 (both recovered trails are then at most c_r long, so pass 1 does not halt), and that it is undisturbed when no fresh evaluation of the trail of y after t, up to its first DP, is a collision. Claim. On a good undisturbed pair, if the run does not halt early (eighth cut, table full, stage-1 budget, key false match, recovery cap) and is outside E1 and E2, the program outputs a pair. Proof. Let X and Y be the trails of t and y. The input of X after t is V_t = V_y, the input of Y after y, so the evaluations that X performs after t are the evaluations Y performs after y, the j-th of them in batch b(t) + j for X and in batch b(y) + j for Y (Y does not restart before its DP, because its trail is short, hence never cut, and its first DP is the (rho(y))-th evaluation after y). By (G2) Y evaluates each of them strictly before X, so X only repeats points. Undisturbed, Y reaches its DP first and stores the key; X later repeats it before any cut. Recovery returns the distinct predecessor pair. QED.

Step 4 (the pairs that are not good, and the disturbance). Let W(t, y) be the event (tau = t, V_t = V_y) with xi_t = xi_y = 0 and work on N1 <= k - 1 outside E1 and E2. By Step 2, P(W(t, y) | xi) <= Pi_(t-1) / ((1 - kQ/N') N') <= 1 / ((1 - kQ/N') N'), and sum over t of P(W(t, y) | xi) is at most the sum over t of 1 / N', so at most Q / N'. A pair that is not good fails one of the following; each failure is bounded by the expected number of pairs of that kind times the hazard.
(a) (G1) fails: y is among the a(t) earlier evaluations of the trail of t; a(t) is at most g(t), the number of consecutive 0 coins just before t on its lane (g(t) as in Step 6 (ii)), E g(t) <= sum over i >= 1 of (1 - theta)^i <= L - 1, so the failure has probability at most Q L / N' = P_own.
(b) (G2) fails: y is in the batch of t before t, at most 255 pairs per t: 255 Q / N' (charged in P_tiny).
(c) (G3) fails: y is on a long trail. A long trail has at most M evaluations (it is cut at the first slice check at age >= c, or finishes before), a y has at most Q partners t, and the number of long trails is at most the number of successes of the scan of Step 6 (i) (disjoint windows of c coins 0), with expectation at most p (q + 256) / (1 - p) there: M Q p (q + 256) / ((1 - p) N') = P_long.
(d) (G4) fails. rho(y) > B - b(t) means that the B - b(t) coins after y on its lane are all 0 (they lie in the batches b(y) + 1, ..., b(y) + B - b(t) <= B, inside the run), probability (1 - theta)^(B - b(t)) <= e^(-theta (B - b(t))) for each y. By Step 2 the pairs (t, y) with y < t contribute at most sum over t of (t - 1) Pi_(t-1) / ((1 - kQ/N') N') e^(-theta (B - b(t))), and (t - 1) Pi_(t-1) / N' = Pi_(t-1) - Pi_t, so, with b(t) <= ceil(b / 256) for t <= b and the sum of Pi_(t-1) - Pi_t over t in (a, b] equal to Pi_a - Pi_b, at most (1 - kQ/N')^-1 sum over the bins (a, b] (Pi_a - Pi_b) e^(-theta (B - ceil(b / 256))) = P_delay (the bins and the enclosures of Pi are in Appendix A). The second part, a(t) + rho(y) >= c: a(t) <= g(t) and rho(y) >= 1, so it requires g(t) + (rho(y) - 1) >= c - 1. If t and y are on different lanes the two coin sets are disjoint and g(t), rho(y) - 1 are dominated by independent geometric variables with values in 0, 1, 2, ...; the sum of two such variables is at least c - 1 only if a single i.i.d. sequence of coins has at most one 1 among its first c coins, hence among its first c - 1 coins: probability at most (1 - theta)^(c-1) + (c - 1) theta (1 - theta)^(c-2) <= p2. If they are on the same lane and (G1) and (G3) hold, y is on an earlier trail of the lane that is short, so it ended with a 1 before the start of the trail of t, and the two coin sets (those of rho(y) up to that 1, those of g(t) after it) are disjoint: the same bound. At most Q (Q - 1) / 2 pairs, each with hazard at most 1 / N': PP p2 = P_age.
(e) Disturbance. For a good pair let r' be the number of evaluations of the lane of y with index > t up to and including the first with xi = 1; the coins there are independent of F_t (L5, t is a stopping time) and r' is dominated by a geometric variable of mean L. The evaluations of Y after t and before its DP are at most r' fresh evaluations, each a collision with conditional probability at most (Q + 2^18) / N' given the history (L1; the last one, a DP-valued evaluation, is covered by E2, and counting it here only overcounts). For this bound W(t, y) is taken without the restriction to N1 <= k - 1 and outside E1, E2: it is the event (tau = t, V_t = V_y), which is F_t-measurable, so P(W(t, y) and disturbed) <= P(W(t, y)) L (Q + 2^18) / N'; the events W(t, y) for different (t, y) are disjoint (the values V_y are distinct before tau), so the sum of P(W(t, y)) is at most P(tau <= Q) <= sum over t of (t - 1)/N' = PP: PP L (Q + 2^18) / N' = P_dist.
(f) (G5) fails. The first part, a(t) + rho(y) >= c_r, is the second part of (d) with c_r in place of c: probability at most p2(c_r) = e^(-(c_r-1)/L) (1 + (c_r - 1) theta / (1 - theta)) per pair. The second part, a(y) + rho(y) >= c_r: the g(y) coins 0 before y, the coin of y and the rho(y) - 1 coins 0 after it form a run of 0s of length at least c_r among coins disjoint and dominated by independent geometric variables, so the probability is again at most p2(c_r). At most Q (Q - 1) / 2 pairs, each with hazard at most 1 / N': 2 PP p2(c_r) = P_rec (c_r = ceil(12.4 L), and p2(c_r) <= p2(12.4 L)).

Step 5 (the sum). With P(tau <= Q, N1 <= k - 1) >= 1 - Pi_(Q-k+1) - 2^-40 and the failure bounds above (including the recovery-cap failure (f), P_rec), the early halts are charged in Step 6 (eighth cut) and Step 7 (table full, key false match, stage-1 budget, recovery cap).

Step 6 (the cut count and the long trails; no premise). Let K be the number of trails that the run cuts or would cut; the eighth one halts the run because `CMAX = 7`. Split K = K_A + K_B: K_A counts the cut trails whose first c evaluations are all fresh, K_B the others.
(i) K_A. The disjoint-window scan from the credited proof bounds eight fresh cut trails by the upper tail of `Binomial(n2,p)` with `n2 = k + 263` and `p = exp(-c/L)`. Its value is `2.6692e-23`.
    P(K_A >= 8, N1 <= k - 1) <= P(Binomial(n2, p) >= 8) = 1 - sum_{j=0..7} C(n2, j) p^j (1 - p)^(n2 - j)
(the tail increases with p, so p = e^(-c/L) is allowed).
Any run with at least eight total cuts has either eight fresh cuts, or at least one non-fresh cut. The displayed order-8 tail covers the first case. Step 6 (ii) covers the second case through the S, X, J2a, J2b, and Y root events.
The same scan counts the long trails of Step 2: a long trail of the free run is a window of c coins 0 at its start, the windows of different trails of a lane are disjoint, and a run of 0s holds at most floor(length / c) disjoint windows, which is what the scan finds; so the number of long trails is at most the number S_c of successes. The trial outcomes form one i.i.d. Bernoulli(p') sequence read in a stopping-time order (L3), so Wald's identity gives E S_c = p' E T, T = S_c + F_c the number of trials, with F_c <= N1 + 256 the number of failures, E F_c <= q + 256: E S_c <= p (q + 256) / (1 - p) (used in Step 4 (c)).
(ii) K_B. A trail T in K_B has a first non-fresh evaluation at age <= c - 1. Its previous evaluation t (age a(t) <= c - 2, T fresh up to t, so a(t) <= g(t), where g(t) is the number of consecutive 0s of the lottery just before t on its lane) is fresh, and V_t equals the input of an earlier fresh evaluation e' (the first evaluation of that input; a start is excluded). Call t the joining collision of T and e' its target. For a lane position e let sigma(e) be the number of positions from e to the first 1 at or after e (inclusive), and f'(e) that position: sigma is a function of the lottery, so it is determined by G. Choose T in K_B with the earliest joining collision. One of the following root events occurs:
- S: e' is on T itself. T then cycles through its own non-DP points and is cut.
- X: e' is on another trail T' and a(t) + sigma(e') >= c (hence g(t) + sigma(e') >= c).
- J2a: e' on T', a(t) + sigma(e') <= c - 1, and T' has a collision at a fresh position in [e', f'(e')).
- J2b: e' on T', and e' lies in a run of 0s of length >= c of its lane.
- Y: some trail has a collision at a fresh evaluation t'' while it has been fresh for at least c - 1 evaluations (g(t'') >= c - 1).
Proof that one occurs. Suppose not S, X, J2a. T evaluates the inputs evaluated by T' from e' on, one batch later or more, so T repeats them (non-fresh) while T' is ahead. If T' evaluates e', e' + 256, ..., f'(e') freshly (no collision there by not-J2a, and every non-fresh evaluation of T' is preceded by a collision of T'), the output at f'(e') is a DP (fresh, xi = 1), and T outputs the same DP at age a(t) + sigma(e') <= c - 1, before any slice check can cut it: T is not cut, a contradiction. If the run ends first, T, which is behind, is not cut either. So T' is cut before f'(e'), with all its evaluations from e' to the cut fresh. If all evaluations of T' from its start to the cut are fresh, they are >= c consecutive 0s containing e': J2b. Otherwise T' has a non-fresh evaluation before e', hence a joining collision before e' and before t; if it is at age <= c - 1, T' is in K_B with an earlier joining collision than T, against the choice of T; if not, the first c evaluations of T' were fresh and T' collided at age >= c - 1 while fresh: Y. QED.
Expected numbers of root events, each from the hazard (L1) (a collision of t with a given earlier value has conditional probability at most 1 / N' given G_(t-1), which includes the lottery, so lottery conditions can be attached):
- S: the inputs of T before and at t are a(t) + 1 <= g(t) + 1 values; the bound is `Q L / N' = 7.400e-06`.
- X: the same-lane and different-lane geometric-tail calculation gives `E_X = 3.985455e-07`.
- J2a: two collisions, t (joining onto e') and t' on T' at a position in [e', f'(e')). If t' < t: for a given t', the e' with t' in [e', f'(e')) on the same lane are at most g(t') + 1, so the targets of t are at most the sum over collisions t' < t of g(t') + 1, and E_J2a1 <= Q L H / N'. If t' > t: the positions in the windows [e', f'(e')) of earlier joining targets number at most the sum of sigma(e') over collisions t, with expectation at most L Q (Q - 1) / (2 N') (E sigma = L), and each such position is a collision with probability at most (Q + 2^18) / N': E_J2a2 <= (Q + 2^18) L Q (Q - 1) / (2 N'^2). E_J2a = 7.347070e-06.
- J2b: P(e' lies in a run of 0s of length >= c) <= (1 - theta) p2 (the 0s before and after e' are dominated by two independent geometric variables), so E_J2b <= PP (1 - theta) p2 = 3.699385e-07.
- Y: P(g(t'') >= c - 1) <= (1 - theta)^(c - 1) <= e^(-(c-1)/L), times the collision hazard summed over t'': E_Y <= e^(-(c-1)/L) H = 2.055214e-08.
Combining the fresh tail with the same S, X, J2a, J2b, and Y root-event bounds gives `P_cut = 1.553592e-05`. There is no cut-count premise.

Step 7 (the early halts and residual events). The early halts are the eighth cut, table full, key false match, stage-1 budget, or recovery failure.

Table capacity and key matches. Outside `P_60`, fewer than 60 collisions occur. The number of finished trails is then at most `N1 + 59`, so filling `tmax` entries requires `N1 >= tmax - 59`. The Chernoff bound is `P_table = 6.712656e-07`. A false 48-bit key match costs `P_key = 6.414229e-05`, using key space `2^36 * 2104`.

Sixty collisions. At a fresh evaluation t, the collision probability is at most `(t - 1 + 2^18) / N'`. For `w = e^5`, multiplication of the conditional moment bounds gives

```text
E[w^C] <= exp((w - 1) H),
P(C >= 60) <= exp(-300 + (e^5 - 1) H)
             = P_60 = 3.117790e-99.
```

Stage-1 budget. Let `eta_t` mark that the low 20 bits of the independent uniform value `V_t` are zero, and let `mu2 = Q / 2^20 = 323359903914829101562500000000000`. Fresh stage-1 hits are at most `sum eta_t`, which is `Binomial(Q, 2^-20)`. The multiplicative Chernoff bound gives

```text
P(fresh hits > 1.5 mu2) <= exp(-0.108 mu2)
                            = exp(-34922869622801542968750000000000)
                            < exp(-1000).
```

Repeated-hit partition. Work on `N1 <= k - 1` outside E1 and E2, as in Steps 2 through 6. Outside `P_60`, fewer than 60 fresh collisions occur, so there are at most 60 maximal replay windows. A replay window starts after a trail joins a previously evaluated orbit and ends at its next DP, cut, or halt. Split these windows into non-simple and simple windows according to whether an input repeats before the terminal DP.

Non-simple replay lemma. A non-simple replay is contained in the root-event union `S union X union J2a union J2b union Y` already charged inside `P_cut`. To see this, choose the non-simple replay whose first joining collision t is earliest, and call its target e'. If e' is on the trail of t, event S holds. Otherwise use the target trail T' from Step 6 (ii). If `a(t) + sigma(e') >= c`, event X holds. If T' has a fresh collision between e' and `f'(e')`, event J2a holds. Assume neither event occurs. If T' evaluates the segment from e' through `f'(e')` freshly, T replays that distinct segment and reaches its DP before age c. That contradicts non-simplicity. The observed non-simple replay occurs before the run ends, so T' either is cut before `f'(e')` or has a nonfresh evaluation before e'. In the first case, an all-zero run of length c through e' gives J2b. If the trail was already nonfresh, take its first earlier joining collision. At age at least `c - 1`, that collision gives Y. Below age `c - 1`, if T' is cut before the downstream repeat, then T' is a nonfresh cut trail in `K_B`, and Step 6 (ii) gives S, X, J2a, J2b, or Y. If T' is not cut before the observed repeat, its replay follows the same DP-free suffix to that repeated input, so it is an earlier non-simple replay, contrary to the choice of t. This is the same exhaustive descent used in Step 6 (ii), with non-simplicity replacing the assumption that T is cut. A DP-free cycle is the direct special case: the collision that closes it is S when it closes on the same trail, and otherwise the descent gives X, J2a, J2b, or Y. The cycle cannot contain a DP because the first traversal would have ended there. Step 6 bounds the occurrence of each root event, not only the final cut halt, so this use adds no second charge.

Simple replay lemma. Fix any deterministic 256-bit point z. Expose the random-function orbit from z until either an input repeats or M outputs have been sampled. Each output at a distinct input is an independent uniform 256-bit value. Pad the sequence with independent uniform values after the first repeat. Its low-20-zero indicators are then `M` independent `Bernoulli(2^-20)` variables. Every simple replay from z is a prefix of this sequence. A DP-ended prefix includes its terminal DP hit; a cut-ended or halt-ended prefix is shorter. In every case its stage-1 count is at most the count in the padded length-M sequence. Therefore its stage-1 count is bounded by `Binomial(M, 2^-20)`, and, since `2 ln 2 - 1 > 0.386`,

```text
P(a fixed simple replay has more than 2 M / 2^20 hits)
    <= exp(-0.386 M / 2^20).
```

The merge target may be selected adaptively from the earlier history. Rather than condition on that selection, take a union bound over all `N = 2^256` possible targets and all 60 replay windows. This simultaneous event covers every adaptive choice:

```text
P_replay-simple
    <= 60 * 2^256 * exp(-0.386 M / 2^20)
    = exp(-A_replay),
A_replay = 0.386 M / 2^20 - 256 ln 2 - ln 60
         = 15814302735166618503186061595.8777112422944...
         > 1000.
```

Appendix A evaluates `A_replay` downward and charges the outward upper bound `P_replay-simple < exp(-1000)`. It also checks

```text
240 M = 10310361640308853158713053625482431840
      <= 339067434607395840000000000000000000000 = Q.
```

Outside the root-event union and the new `P_replay-simple` term, each of the 60 replay windows has at most `2 M / 2^20` hits. Thus the repeated hits are at most `120 M / 2^20 <= mu2 / 2`. Together with at most `1.5 mu2` fresh hits, this is at most `2 mu2`, below `e2max = 2 mu2 + 64`. The residual probability of the stage-1 budget halt is below `P_stage-fresh + P_replay-simple < 2 exp(-1000)`, in addition to `P_60` and the root-event union already charged in `P_cut`.

Recovery and the three small structural events. A recovery without a pair comes from a false key match, already charged by `P_key`, or from one of the fewer than `2^18` starts lying on an evaluated trail. The latter event is `P_start = Q 2^18 / N = 7.676215e-34`. Outside those events, Lemma 1 returns a pair within `c_r + 17 D` recovery batches. A repeated DP-valued output costs `P_DP-repeat = k^2 L / N' = 4.090950e-34`. A partner in the same batch costs `P_same-batch = 255 Q / N' = 7.467021e-37`.

The outward-rounded certificate gives `P_start + P_DP-repeat + P_same-batch + P_60 < 1.177464e-33`. It adds `P_stage-fresh` and the new `P_replay-simple` term to `residual_actual`; each is below `exp(-1000)`. The total fits inside the charged `2^-90 = 8.077936e-28` reserve. The certificate uses outward rounding for every exponential and rational term, so it needs no probabilistic rounding allowance. This proves the lemma. QED.
Consequently the printed float bound is

```text
1 - 0.608696186450 - 0.001156523978 - 7.399816e-06
  - 7.001061e-07 - 3.699385e-07 - 5.479570e-05
  - 3.673535e-06 - 1.553592e-05 - 2^-40
  - 6.414229e-05 - 6.712656e-07 - P_tiny
= 0.3900000010003989.
```

Appendix A independently certifies `P_F >= 0.390000001000 >= 0.39` with exact rationals and outward-rounded decimals.

Sensitivity is recomputed from the live plan by replacing N with `N/(1-eps)` and reoptimizing Tp and B:

| hazard deficit eps | replacement Tp | extra time bits to restore 0.39 |
| ---: | ---: | ---: |
| 0.01 | 2093 | 0.00725089 |
| 0.05 | 2051 | 0.03700420 |
| 0.10 | 1996 | 0.07592903 |
| 0.25 | 1822 | 0.20745402 |

A collision-hazard surplus helps. No robustness margin is treated as a theorem.

## 5. Premise H1 and its evidence

H1 compares this fixed function with a uniformly random function. Its four clauses are:

- (a) Distinct fresh evaluated inputs have independent uniform outputs and pair-collision hazard `2^-256`.
- (b) Iterates from the starts `r+t` have the first-collision law of a random mapping.
- (c) A fresh output is a DP with probability `2104/2^122`, independently of collision events.
- (d) Under the adaptive program history and later DP flags, a fresh output hits any fixed earlier non-DP output with probability at least `2^-256`.

Lemma 2 proves the bound for the random function. H1 transfers that bound to the fixed target. The circuit, ledger, memory, and random-function theorem are exact claims.

Support of H1 at the tested width-16 and projected full-width scopes:

1. H1 is the generic premise of parallel collision search with distinguished points. Paul C. van Oorschot and Michael J. Wiener, "Parallel Collision Search with Cryptanalytic Applications", *Journal of Cryptology* 12(1):1-28, 1999, DOI 10.1007/PL00003816, model a fixed compression function iterated from fresh starts, without a chosen input difference, by a random function. The generic entries of this track use the same premise: mitchuski 3017c952, 1884db5b, and 4684dfc2; lamb356 3642e1cd; dariolina 6b678689; and 0xplemonade's 7523902c, 7347a2b6, 60dbf898, 332b47e1, 5ed693e8, ff37a322, c9ae3732 (round 64), and Jbenisek's bfcaad61 (round 40); 27984c2d is a credited historical round-40 entry.
2. Clause (d) fails in the adverse direction only if `g`, along its own iterates, collides less often than a random function by a constant factor `1 - eps`. Such a property would separate this 40-step function from a random function in a way that no published result shows. This entry chooses no input difference and uses no differential property.
3. A deviation that raises the collision hazard helps. Section 4 prices a deficit exactly: 0.00725089 bit for `eps = 0.01`, 0.03700420 bit for `eps = 0.05`, 0.07592903 bit for `eps = 0.10`, and 0.20745402 bit for `eps = 0.25`.
4. The program checks agree with random-function reference values at their scopes. For `proj-k0-w256`, 256 independent uniform 16-bit projections contain a pair with probability 0.392678 per trial, or 100.53 of 256 trials. The expected number of equal pairs is `C(256,2)/2^16 = 0.498047` per trial, or 127.50 over 256 trials. For the exact seven-batch `plan(16)` (unchanged from the round-40 package), the credited lazy-random-function reference over 10,000,000 complete mappings gave probability 0.6958435 with standard error 0.00014548, or 178.14 successes per 256 trials. A participant-run replay of both declared experiments, using the organizer request format and organizer-style per-trial seeds derived from a substitute commitment (not the organizer's own seed material), returned 189 checked width-16 search pairs in 256 trials for `bssha-n16` and 97 checked full-width projection pairs in 256 trials for `proj-k0-w256`; every returned pair was recomputed with `verifier/hash_functions.py:digest(..., "sha256", 40)` and satisfied the declared low-16-bit event. These are within about 1.5 standard deviations of the references (sd about 7.4 and 7.8 trials). The organizer's own counts are produced by its executor at evaluation time. These are consistency checks that can expose implementation-level deviations. No count is used to change the score.

Scope: H1 is the declared comparison premise at width 256. The experiments measure width-16 complete attempts and 256-point full-width projections; Section 4 supplies the score bound.

## 6. Experiments

Two organizer consistency checks run `experiments/bssha.py`. Before dispatch, `bounded_check` runs the byte-exact mirror of the normative C emitter. The organizer recomputes the complete digest of every returned message pair.
`bssha-n16`: per trial, one attempt of the 256-lane search at width 16 (DP = low 2 bits zero, plan(16): 7 batches, cut rule, table, recovery) on the walk g16(x) = the low 16 bits of the complete digest of M(x), x < 2^16. Each batch runs the shipped program on the 256 planes (the 240 high input planes zero), then the experiment's digest network (`DigestNet`, bit-sliced, experiment code only, not in the ledger) inverts walk B, forms cv1 = IV + state and runs block 2; the recovery runs the rolled recovery program and the same inverse and block 2 in scalar form. The trials run side by side: the planes of trial i occupy bits 256 i to 256 i + 255 of each word, so one pass of the program and of the digest network serves every live trial, and each bitwise record acts on every trial's 256 bits alone. The trial returns M(x), M(y) when the attempt succeeded and two nulls otherwise. Checked event: the messages are distinct and their complete 40-step digests agree in the low 16 bits. This is exact, because at width 16 the walk is those 16 digest bits. The width-16 walk differs from the width-256 walk g only in the map after the program (inverse, block 2, low 16 bits); it runs the same program, search, table and recovery.
`proj-k0-w256`: per trial, 256 points at width 256 (source by trial index mod 3: uniform from the seed, counter r + i, iterates of g from 256 seed-derived starts) evaluated with the shipped program; their complete digests are formed by the digest network; the trial returns two points whose digests agree in the low 16 bits when the set holds such a pair. Checked event: as above. It checks at full width the program, the inverse of walk B, the chaining value, block 2 and the message construction.
The experiments check execution, witnesses, and agreement with the scope-matched reference values in Section 5. Their counts do not enter the cost or success bound.
The digest network is built with the same `Gen` class as the kernel. Its inverse of walk B contains a four-variable sum with the nonzero constant `1 + K_38`. In the round-64 port the inherited four-word carry-fusion branch of `Gen._baseline` dropped the corresponding constant `1 + K_62` (the branch is reached when the chosen carry-in count is zero), so the branch is guarded by `not cv` (taken only when the absorbed constant is zero). The guard is kept unchanged from 26d9ad0b and 1f18d544; whether or not the branch is reached at round 40, the self-test checks the guarded digest network against scalar SHA-256. The guard does not change the kernel: all 15 kernel four-variable sums have zero constant, and the emitted stream hash is unchanged by it. The normative C emitter's `addm` contains the same branch (`nv == 4 && !bb`) without the guard; it is unaffected for the same reason, since the kernel has no four-variable sum with a nonzero constant (the C and Python streams are byte-identical). The self-test checks the digest network against scalar SHA-256 on 256 random full-width lanes.

## 7. Memory

Table: 136,455 slots * 48 bits = 818,730 bytes. Slot t belongs to trail t and stores `key + 1`; zero is empty. The maximum key is 281,474,976,708,663, so the sentinel transform fits.
Code: 43,258 body records * 4 bytes = 173,032 bytes. The 404 recovery records use 2,020 bytes. The other 1,279 fixed 5-byte instructions use 6,395 bytes. Total fixed code is 181,447 bytes.
Counters and copies use 16,384 bytes; this area holds the fresh word r, the trail counter t, the batch and slice counters, the per-lane age records, the 8 KiB stage-1 plane copy, and the recovery predecessor copies. The 901 registers use 28,832 bytes. The 64-word recovery array uses 2,048 bytes. No advice. Memory peak is `max(623009,1048573) = 1048573` bytes, below `2^20`.
The table size is the largest that fits: `floor(8 * (2^20 - 182579 - 28832 - 16384 - 2048) / 48) - 263 = 136192`. Appendix A derives Tp = 2104 and certifies `P_F >= 0.39`.

## 8. Heuristics, conventions and what is credited

The premise is H1. The 901-register file and native formats are declared machine prices, not statistical premises. Lemma 2 proves the cut count. There is no advice.

Direct dependency: 26d9ad0b-e6f1-4370-abb4-b36aa97ab9e6 (mpjunior92, round 52) supplies the complete program `experiments/bssha.py` (kernel generator, normative C emitter, allocator, rolled recovery, search, table, plan, probability certificate and experiments), its round-port method and the structure and wording of this proof; its round-64 instance 1f18d544-cd04-4177-8739-fad19d55a98a supplies the recovery itemization and the digest-network guard. Through them, 27984c2d-fc4b-4285-a430-c5f364c10a7e (sraiw, round 40) supplies the program, f7b1dea4-2883-45d6-9c0c-89a5d4ad1b1a the recovery compaction, fb8a3bce-1839-4b9a-ab67-76670b4a05c9 the baseline package, b3f10279-3fa4-4d7b-9011-3faa2ae352c8 the fused kernel, schedule, allocator, and recovery design, and ff37a322-c5e7-4656-bb89-02f1a5d0e213 the native-4-byte machine and accounting base. New here: the round-40 instantiation (constants, emitter dimensions, register count, recovery array), the recovery-program prologue for a round count with (ROUNDS - 16) mod 4 = 3, re-chosen tail masks, the checkpoint recovery resolution (pass 1 walks both trails together to their distinguished points keeping D-spaced checkpoints, pass 2 bisects over them; its loss is the term P_rec of Lemma 2, Step 4 (f)), the round-40 wasm build and fuel measurement, and the re-derived round-40 plan, ledger and certificate. The historical round-40 entry 27984c2d is part of the credited lineage (Section 8).

## Appendix A. Exact ledger program and its output

The filed attempt has literal public Tp and B in its normative source. The floating-point Chernoff computations in this appendix are offline discovery/certificate calculations, not executed parameter selection. The exact certificate evaluates those fixed literals and recomputes the bound of Lemma 2 in rationals and outward-rounded decimals; it asserts P_F >= 0.39. The historical word-operation rows remain for lineage, while the OS2 gate ledger below prices the attack.

```python
from fractions import Fraction
CK = 1
KR = Fraction(62, 5)
REC1 = REC2 = 76
CHK, PROBE, RECFIX = 80, 100, 600
from math import log, exp, log2, log1p, comb, expm1

PH, FILT, LOOP, LANES = 43541, 22, 3, 256
INSTR_REC = 43541
PH7, EXTRA, RECINIT = 1393, 76, 76
N_BITS, S1, W, KAPPA = 256, 20, 102, 17         # width, stage-1 bits, window bits (D = 122), age cap in units of L
HIT, EVENT, CUTOPS, SLICE = 2800, 3800, 4200, 1300
SETUP_FIXED, CMAX = 256 * 3100 + 20000, 7
CUT_HALT_ORDER = CMAX + 1
assert CUT_HALT_ORDER == 8
WASM_RUN_OPERATORS, WASM_OPERATOR_FACTOR = 83642321, 2
BODYB, CTRLB, RECB, REC_RECORDS = 4, 5, 5, 404
CONTROL, REGFILE, COUNTERS, ADVICE, ARRAYS = 1207 + 47 * CK, 28832, 16384, 0, 2048
KEYB = SLOTB = 48                              # key+1; zero is the unwritten sentinel
SEARCH_EVAL_OPS = 1 << 48
OFFSET_SEARCH = 1641 * SEARCH_EVAL_OPS            # 64 endpoint + 1 initial + 3 * 192 coordinate + 1000 perturbation builds
SELECTOR_SEARCH = 407 * SEARCH_EVAL_OPS
P_MIN = 0.390000001                             # plan target: 1e-9 above 0.39 covers float rounding; certify() proves >= 0.39
GRAIN, TB = 10 ** 21, 18                        # B is a multiple of GRAIN; trail numbers are below 2^18
FINE, COARSE = 20000, 2000                      # bins of the detection-delay sum (last 120 L batches, earlier part)
body = PH + FILT + LOOP
code_bytes = INSTR_REC * BODYB + REC_RECORDS * RECB + (FILT + LOOP + CONTROL) * CTRLB
tmax = 8 * ((1 << 20) - code_bytes - REGFILE - COUNTERS - ADVICE - ARRAYS) // SLOTB - LANES - CMAX  # stored trails: one slot per trail number (LANES starts + tmax + CMAX cuts)
table_bytes = -(-(tmax + LANES + CMAX) * SLOTB // 8)
Nn, D, SB = 1 << N_BITS, S1 + W, 1 << 48
KCHK = table_bytes // 64 - 1
assert (KCHK + 1) * 64 <= table_bytes


def tail_log2(mean, k):                                        # Chernoff bound on P(count >= k)
    return (-mean + k * (1 + log(mean / k))) / log(2)


def plower(Tp, q):            # the lower bound of Lemma 2 on the success probability, q = Q / L (floats, as the program's _lossq; certify() below is the proof)
    L = Fraction(1 << D, Tp)
    c = -(-KAPPA * L.numerator // L.denominator)
    th, Lf, cf = Tp / 2.0 ** D, float(L), float(c)
    Q, B, Np = q * Lf, q * Lf / LANES, 2.0 ** N_BITS
    k = int(q) + 1
    while tail_log2(q, k) > -40:                               # N1 ~ Binomial(Q, theta) <= k - 1 except with probability 2^-40
        k += 1
    n2, shift = k + LANES + CMAX, 1 / (1 - k * Q / Np)
    pi = lambda m: exp(-m * (m - 1) / (2 * Np))
    split = max(1.0, Q - 120 * LANES * Lf)
    edges = [split * i / COARSE for i in range(COARSE + 1)] + [split + (Q - split) * i / FINE for i in range(1, FINE + 1)]
    delay, pa = 0.0, 1.0
    for b in edges[1:]:
        pb = pi(b)
        delay += (pa - pb) * exp(-th * max(0.0, B - b / LANES))
        pa = pb
    p, ql, hq = exp(-cf * th), Q * Lf / Np, Q * (Q - 1) / (2 * Np)
    p2 = exp(-(cf - 1) * th) * (1 + (cf - 1) * th / (1 - th))
    kr = float(KR) * Lf
    prec = CK * 2 * hq * exp(-(kr - 1) * th) * (1 + (kr - 1) * th / (1 - th))
    hh = (Q * (Q - 1) / 2 + 2.0 ** TB * Q) / Np
    cuts = 1 - sum(comb(n2, j) * p ** j * exp((n2 - j) * log1p(-p)) for j in range(CUT_HALT_ORDER))
    t = [pi(Q) * shift, delay * shift, ql, (cf + SB) * Q * p * (q + LANES) / ((1 - p) * Np), hq * p2, prec, hq * Lf * (Q + 2.0 ** TB) / Np, 2.0 ** -40,
         cuts + ql * (1 + (2 + KAPPA) * exp(-KAPPA / 2) + 2 * hq) + hq * p * (3 + 2 * KAPPA),
         tmax * (tmax - 1) / 2 * 2.0 ** -(min(KEYB - (Tp - 1).bit_length(), N_BITS - D) + log2(Tp)), 2.0 ** tail_log2(q, tmax - 59),
         Q * 2.0 ** TB / Np + k * k * Lf / Np + 255 * Q / Np + exp(min(700.0, -300 + (exp(5) - 1) * hh)) + 2.0 ** -90]
    return 1 - sum(t)


def plan_tp(Tp):              # the least B (a multiple of GRAIN) with plower >= 0.39
    L = Fraction(1 << D, Tp)
    lo, hi = 1.0, float(tmax - 59)
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if tail_log2(mid, tmax - 59) <= -15.5 else (lo, mid)
    q_hi = lo
    lo, hi = 1.0, q_hi
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if plower(Tp, mid) >= P_MIN else (mid, hi)
    b = -(-int(hi * L / LANES) // GRAIN) * GRAIN
    while plower(Tp, float(b * LANES / L)) < P_MIN:
        b += GRAIN
    return L, b, -(-KAPPA * L.numerator // L.denominator)


def certify(Tp, B):           # Lemma 2 in exact rationals and 60-digit decimals (every exp and ln correctly rounded), results moved outward by 1e-40
    from decimal import Decimal as Dm, getcontext, localcontext, ROUND_CEILING, ROUND_FLOOR
    getcontext().prec = 60
    up = lambda x: x * (1 + Dm("1e-40")) + Dm("1e-58")
    upr = lambda x: x * (1 + Dm("1e-40"))
    dn = lambda x: x * (1 - Dm("1e-40")) - Dm("1e-58")

    def fd(x, u):             # Fraction -> Decimal rounded up (u) or down
        with localcontext() as cx:
            cx.rounding = ROUND_CEILING if u else ROUND_FLOOR
            return Dm(x.numerator) / Dm(x.denominator)
    ex = lambda x: up(fd(x, True).exp())                         # upper bound on exp(x), x rational
    L = Fraction(1 << D, Tp)
    th, Q = 1 / L, LANES * B
    Np = Fraction(Nn - Tp * (1 << (N_BITS - D)))                 # N' = N (1 - theta), an integer
    q = Q / L
    c = -(-KAPPA * L.numerator // L.denominator)
    M = c + SB
    qu, qd, lne = fd(q, True), fd(q, False), -Dm(2).ln() * 40
    k = int(q) + 1                                               # P(N1 >= k) <= e^-q (e q / k)^k <= 2^-40
    while up(-qd + k * (1 + (qu / k).ln())) > lne * (1 - Dm("1e-40")):
        k += 1
    n2 = k + LANES + CMAX
    shift = fd(1 / (1 - k * Q / Np), True)                       # Pi_(t-k) <= Pi_(t-1) shift, t <= Q
    lam = lambda m: Fraction(m * (m - 1), 2) / Np
    pi_up = lambda m: up((-fd(lam(m), False)).exp())             # Pi_m <= exp(-m (m - 1) / (2 N'))
    pi_lo = lambda m: dn((-fd(lam(m) + Fraction((m - 1) * m * (2 * m - 1), 6) / Np ** 2, True)).exp())   # ln (1 - x) >= -x - x^2 for x <= 1/2
    split = max(1, Q - 120 * LANES * (1 << D) // Tp)
    E = [split * i // COARSE for i in range(COARSE + 1)] + [split + (Q - split) * i // FINE for i in range(1, FINE + 1)]
    delay, pa = Dm(0), pi_up(E[0])
    for a, b in zip(E, E[1:]):
        pb = pi_lo(b)
        R = max(0, B - (-(-b // LANES)))
        delay += (pa - pb) * ex(-th * R)                         # sum over the bins (a, b] of (Pi_a - Pi_b) (1 - theta)^(B - ceil(b / 256)) <= e^(-theta R)
        pa = pi_up(b)
    delay = up(delay) * shift
    p = ex(-c * th)                                              # (1 - 1/L)^c <= e^(-c / L)
    p2 = ex(-(c - 1) * th) * fd(1 + (c - 1) * th / (1 - th), True)
    Hs = Fraction(Q * (Q - 1), 2) + (1 << TB) * Q
    H, PP = Hs / Np, Fraction(Q * (Q - 1), 2) / Np
    EK = p * (fd(q, True) + LANES) / (1 - p)
    p_start = fd(Fraction(Q << TB, Nn), True)
    p_dp_repeat = fd(Fraction(k * k) * L / Np, True)
    p_same_batch = fd(Fraction(255 * Q, Np), True)
    exp5 = up(Dm(5).exp())
    p_60 = upr((-Dm(300) + (exp5 - 1) * fd(H, True)).exp())
    fresh_exponent = Fraction(108 * Q, 1000 * (1 << S1))
    replay_raw_exponent = Fraction(386 * M, 1000 * (1 << S1))
    replay_exponent = fd(replay_raw_exponent, False) - 256 * upr(Dm(2).ln()) - upr(Dm(60).ln())
    assert fresh_exponent > 1000 and replay_exponent > 1000 and 240 * M <= Q
    exp_minus_1000 = upr(Dm(-1000).exp())
    p_stage_fresh = exp_minus_1000
    p_replay_simple = exp_minus_1000
    residual_actual = p_start + p_dp_repeat + p_same_batch + p_60 + p_stage_fresh + p_replay_simple
    residual_reserve = Dm(2) ** -90
    assert residual_actual < residual_reserve
    residual_slack = residual_reserve - residual_actual
    p_tiny = p_start + p_dp_repeat + p_same_batch + p_60 + residual_reserve
    terms = [pi_up(Q) * shift, delay,                            # collision (no partner), detection delay
             fd(Q * L / Np, True),                               # the partner is on the trail of t
             up(fd(Fraction(M * Q) / Np, True) * EK),            # the partner is on a trail with c free evaluations
             fd(PP, True) * p2,                                  # trail of t too old when the DP is reached
             CK * 2 * fd(PP, True) * ex(-(KR * L - 1) * th) * fd(1 + (KR * L - 1) * th / (1 - th), True),   # P_rec
             fd(PP * L * (Q + (1 << TB)) / Np, True),            # a collision on the rest of the path
             Dm(2) ** -40,                                       # N1 >= k
             up(1 - sum(comb(n2, j) * p ** j * (1 - p) ** (n2 - j) for j in range(CUT_HALT_ORDER))),   # step 6: fresh cut trails, P(Bin(n2, p) >= CMAX + 1)
             fd(Q * L / Np, True),                               # S
             fd(Q / Np, True) * fd(L, True) * ex(-(c - 2) * th / 2) * fd(2 + (c - 1) * th, True) + fd(PP, True) * p2,   # X
             fd(Q * L * H / Np + (Q + (1 << TB)) * L * PP / Np, True),   # J2a
             fd(PP * (1 - th), True) * p2, ex(-(c - 1) * th) * fd(H, True),   # J2b, Y
             fd(Fraction(tmax * (tmax - 1), 2 * Tp) / (1 << min(KEYB - (Tp - 1).bit_length(), N_BITS - D)), True),   # key false match
             up((-qd + (tmax - 59) * (1 + (qu / (tmax - 59)).ln())).exp()),   # table capacity
             p_tiny]
    residual = {"P_start": p_start, "P_DP-repeat": p_dp_repeat,
                "P_same-batch": p_same_batch, "P_60": p_60,
                "fresh exponent": fd(fresh_exponent, False),
                "replay exponent": replay_exponent,
                "P_stage-fresh": p_stage_fresh,
                "P_replay-simple": p_replay_simple,
                "residual actual": residual_actual,
                "2^-90 reserve": residual_reserve,
                "reserve slack": residual_slack, "P_tiny charged": p_tiny}
    return 1 - sum(terms), residual


lo, hi = 1.0, float(tmax - 59)                                 # the largest mean number of trails the table holds (tail within 2^-20)
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if tail_log2(mid, tmax - 59) <= -20 else (lo, mid)
a, z = 1, 4097                                                 # bisection: a Tp that reaches 0.39 at that mean (any Tp is a valid plan; not claimed optimal)
while z - a > 1:
    m = (a + z) // 2
    a, z = (m, z) if plower(m, lo) >= P_MIN else (a, m)
Tp = a
L, B, c = plan_tp(Tp)
e2max = 2 * B * LANES // (1 << S1) + 64
capr = c + SB
cr = -(-(KR * L.numerator) // L.denominator)
DCK = -(-cr // KCHK)
emitter = WASM_OPERATOR_FACTOR * WASM_RUN_OPERATORS + 1
rows = [("main loop: B * %d" % body, body * B),
        ("slice checks: ceil(B / 2^48) * 1300", -(-B // SB) * SLICE),
        ("stage-1 hits: e2max * 2800", e2max * HIT),
        ("finished events: (tmax + 1) * (3800 + 6 * (tmax + 263))", (tmax + 1) * (EVENT + 6 * (tmax + LANES + CMAX))),
        ("cut trails: 7 * 4200", CMAX * CUTOPS),
        ("recovery", (cr * (PH7 + REC1) + KCHK * CHK + 17 * DCK * (PH7 + REC2) + 16 * PROBE + RECFIX + RECINIT) if CK else 2 * capr * (PH7 + EXTRA) + 600 + RECINIT),
        ("setup and generator", SETUP_FIXED + emitter),
        ("historical offset search (not charged in this ledger)", OFFSET_SEARCH),
        ("historical selector search (not charged in this ledger)", SELECTOR_SEARCH)]
N = int(sum(v for _, v in rows))
assert N == 57750293778716598382544210517634122693149
print("Tp =", Tp, " tmax =", tmax, " B =", B, " e2max =", e2max, " c =", c)
print("memory bytes =", table_bytes + code_bytes + REGFILE + COUNTERS + ADVICE + ARRAYS)
print("P_lower = %.5f" % plower(Tp, float(B * LANES / L)))
pc, residual = certify(Tp, B)
print("P_lower certified (exact rationals, 60-digit decimals) = %s" % str(pc)[:14])
assert pc >= Fraction(39, 100)
for name, value in residual.items():
    print("residual %-16s %s" % (name, value))
for k, v in rows:
    print(k.ljust(52), int(v))
print("N =", N)
P, C = 100000, 2896
a = (N ** P // C ** P).bit_length() - 1                        # 2^a * C^P <= N^P < 2^(a+1) * C^P
while (1 << (a + 1)) * C ** P <= N ** P:
    a += 1
while (1 << a) * C ** P > N ** P:
    a -= 1
print("certificate: 2^%d * %d^%d <= N^%d < 2^%d * %d^%d" % (a, C, P, P, a + 1, C, P))
print("log2(N/C) = %.10f" % (log2(N) - log2(C)))
print("time_log2 = %.5f" % ((a + 1) / P))
```

Output:

```
Tp = 2104  tmax = 136192  B = 1324482166435140000000000000000000000  e2max = 646719807829658203125000000000064  c = 42959840167953554827689581796132810
memory bytes = 1048573
P_lower = 0.39000
P_lower certified (exact rationals, 60-digit decimals) = 0.390000001000
residual P_start          7.67621468471409723490439805615703340087827814087686242833278E-34
residual P_DP-repeat      4.09095044661310188950815506567046477492288289310012749178280E-34
residual P_same-batch     7.46702096787298124283444604614274708487297786188764036792347E-37
residual P_60             3.11779032840988917645266938842727320882942630722130843942918E-99
residual fresh exponent   34922869622801542968750000000000
residual replay exponent  15814302735166618503186061595.8777112422944489324831080936417
residual P_stage-fresh    5.07595889754945676529180947957433691930610687878259230750892E-435
residual P_replay-simple  5.07595889754945676529180947957433691930610687878259230750892E-435
residual residual actual  1.17746321522950721056553075678736409228860340118388775604835E-33
residual 2^-90 reserve    8.07793566946316088741610050849573099185363389551639556884766E-28
residual reserve slack    8.07792389483100859234399485318816311821271100948238372997010E-28
residual P_tiny charged   8.07794744409531318248820616380329886549455678155040740772522E-28
main loop: B * 43566                                 57702390062913309240000000000000000000000
slice checks: ceil(B / 2^48) * 1300                  6117157683027876657889600
stage-1 hits: e2max * 2800                           1810815461923042968750000000000179200
finished events: (tmax + 1) * (3800 + 6 * (tmax + 263)) 112022828290
cut trails: 7 * 4200                                 29400
recovery                                             46092900341359982417201028892970244928
historical v5 setup and generator                    168098243
historical offset search                              461900436782186496
historical selector search                              114560315521236992
N = 57750293778716598382544210517634122693149
certificate: 2^12390710 * 2896^100000 <= N^100000 < 2^12390711 * 2896^100000
historical v5 word-operation log2(N/C) = 123.9071061940
legacy_v5_score = (historical v5 ledger output; current gate score is below)
```

## Draft participant gate accounting

The historical word-operation totals above refer to the original filing. The attached draft ledger prices its published work allowances in canonical complete-hash equivalents. The emitter setup is charged by the bounded native component below; retained aggregate allowances are itemized in the following accounting section.


## OS7 operation-split gate ledger

The archived RecProg source builds 76 initialization records and 328 flat records. Its loop executes exactly 1,393 records per recovery call. A direct trace of the native record sequence gives 313 XOR, 185 AND, 115 OR, 273 256-bit adds, 407 fixed shifts, 48 loads, 32 stores, and 20 small pointer/control records (2 R, 6 A, 6 C, 6 J). The 48 loads and 32 stores use a 64-word aligned gate-RAM array with observed indices 1..63. The trace is independent of the data values: R/A/C/J update only the fixed loop pointer and branch on the fixed six-iteration count. This count is in trace.log and reproducible by trace_recovery.py.

The v7 policy caps XOR/AND/OR at 256 gates, addition at 1,274, and immediate fixed shifts at zero. The compact reference has 407 literal shifts and 80 fixed-address L/T records. OS7 executes the same 1,293 computational operations as native wire instructions; it retains ordinary load/store, 16-bit-address and small-control rows conservatively, while deleting only OS6's separate six-way recovery-memory direct component. Fixed constant preloads and transition work are charged in the new direct component below.

The batch's 25 controls split as 19 256-bit ORs, one NOT, one 256-bit zero comparison, one stage-1 branch, one 128-bit batch-counter increment, one 128-bit unsigned comparison, and one loop branch. The v7 caps are respectively 256, zero, 511, K=6,375, 634, 509, K=6,375. The batch count is less than 2^128. This costs at most 19,268 gates per batch. The two branches retain K; this does not assume a free branch. The old 25 K charges and old 1,469 K charges are replaced by these explicit groups, with the original counts and all other ledger rows unchanged.

The archived operation split before OS5 setup and OS7 wire replacement had numerator 14851626997314682578776113850039251612917107. The current OS7 numerator and score appear in the bounded setup and transition sections; retained source-level operation envelopes are itemized below.


## Mapping of the retained aggregate allowances

The retained K=6,375 cap prices inherited non-memory old word-RAM primitives: arithmetic, bitwise, shifts, comparisons, branches and pointer/control work. Addressed rows still charge search-table and checkpoint access. The compact recovery's ordinary load/store and address rows remain overcharges; OS7 performs those accesses as wires and removes only the separate six-way direct memory circuit. Stage-1 and handler envelopes remain conservative.

For each finished event, the historical 3800+6S K envelope remains as a non-memory overcharge for key/sentinel formation, address arithmetic, comparison, branches and lane-bit replacement. The six-per-slot envelope is retained even though its historical load element has moved to explicit width-8 addressed table-read rows. The 1300-K slice allowance covers 256 fixed-index age tests plus control. Each of seven cut trails retains 4200 K for non-memory lane arithmetic and control; selected-lane metadata reads and writes are separately addressed in OS2.

For recovery, line 104's 76 surrounding non-memory primitives are 10 register resets, eight predecessor copies, 34 equality-test primitives, 18 DP-test primitives, three counter/cap/branch primitives and three spare. The three spare implement a shared next-checkpoint threshold test and branch: initialize next=D, compare the common pass-1 step counter to next each batch, and, on equality, advance next by D. Checkpoint-pair stores and bisection reads are charged in separate addressed-memory rows; the 80/100 K residual allowances overcharge only non-memory arithmetic and control. This is equivalent to the Python mirror's k%D==0 for positive k, without division per batch. The f_scalar assertion is only a consistency check. The direct 2^100 once-per-attempt emitter component also covers one optional final full-digest recomputation.

The OS7 ledger retains OS5's removal of the two historical candidate-build categories and their four associated addressed-memory categories. The sole executed builder is the bounded native final emitter in the "Bounded native emitter setup charge" subsection below, whose 2^100-gate component includes its fixed-array CSE, explicit insertion sort, rollback, static allocation, and all addressed reads/writes. None is assigned to K. The old unsupported 813600-K setup row remains replaced by the explicit 2^72 initializer circuit below.


## Bounded native emitter setup charge

The fixed normative setup program is `emitter_bounded.c`, obtained from the archived `GEN_C` by adding abort-only guards: all three helper-call counters stop above 262,144, and the sole recursive XOR simplification branch stops instead of recursing. A bounded-source replay obtained rc=0, 174,430 calls, 43,541 records and the archived emitted-code SHA-256 `692ec1daa20ed4b9220cafc64e09be1d31084d2df80e9555c3c66797c23ff122`. A separate depth audit observed zero uses of the recursive branch. The guards do not change the emitted bytes for this fixed input.

For a finite execution charge, the native C build instruments every basic-block entry with a 64-bit counter and aborts above 2^32 blocks. A guarded replay obtained the same archived stream hash, rc=0, with 8,003,763 counted blocks. Its complete ELF file occupies 47,824 bytes, below 2^16; one basic block contains fewer than 2^16 machine instructions. Charge each native instruction, including address calculation, memory selection, arithmetic, control and any bounded string operation, a gross 2^48 Boolean gates on the <=2^20-byte state. The enforced block budget is then below 2^32 * 2^16 * 2^48 = 2^96 gates. The direct ledger reserves 2^100 gates including static-module loading and copying the 174,164 emitted bytes into the search code region. Wasmtime and its JIT are not part of the priced native execution; the archived Wasm replay is an independent output check.

The bounded native build has no reachable recursive call; its C call graph has fewer than 41 functions, and the GCC stack-usage report lists at most 1,392 bytes for any frame. Overcharging 41 frames gives 57,072 stack bytes. Counting 182,579 final program bytes, 16,384 counters, 28,832 registers, 2,048 recovery-array bytes, 47,824 bytes for the full native ELF image, 77,518 emitter-scratch bytes and all 57,072 stack bytes gives 412,257 bytes, below 2^20. The emitter image, source and scratch are released before the search table is allocated; only the emitted body/control code survives. The original search peak 1,048,573 bytes remains the maximum. `audit_native_bounded.py` and `audit_native_fuel.py` reproduce the guarded source, instrumented ELF and stream hash.

The corrected OS9 gate ledger has exact absolute work numerator N=14739669599895019412645669199887652095124948 gates and canonical reference D=60998 gates, giving ceil_12(log2(N/D))=127.506137945951. The complete charged setup and transition subtotal (bounded native final emitter, fixed initializer, and fixed wire loader) is 2535301205178825285863051624448 gates, or preprocessing_log2=85.103525682715 canonical complete-hash equivalents. The once-per-run complete-message output charge is separate. There is no candidate-selection or candidate-build addressed-memory row in the current ledger.


The bounded source is reproducible from `experiments/bssha.py`'s exact `GEN_C`: replace each of its three `calls++;` statements by `if(++calls>262144u){err=21;return 0;}` and its unique `u32 z=XOR(l&~1u,r&~1u);return (z&~1u)|((z^inv)&1u);` by `err=20;return 0;`. The resulting C source SHA-256 is `49076fd6578f7bb049646c7f7dba691e4fa4c33b56b69911812da324f41a940a`. Compile with GCC `-O1 -fno-inline -fsanitize-coverage=trace-pc -fstack-usage`, defining `__sanitizer_cov_trace_pc` to increment a 64-bit counter and trap above 2^32. GCC documents that this flag inserts the callback into every basic block (GCC Instrumentation Options, https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html). The successful instrumented ELF SHA-256 is `de607fae1938686b9138b7a7d8f894b15de07418ba2b8b57e977c6be3f3ffa60`; the test driver writes the emitted bytes for hashing but is not part of the priced attack. The priced native source has no system call or dynamic-library use during its `run` function. The compiled setup image and emitted search code are counted in setup memory; the budget callback's own fixed work is included in the native instruction envelope. The C source text is a fixed description of that compiled image, not a live runtime buffer.

For each stage-1 hit, the 256-bit one-hot lane index is charged separately as one v7 `ctz(256)` at 1526 gates. There are at most 646719807829658203125000000000064 hits. The retained 2,800 K-priced primitives per hit cover mask update, lane extraction, distinguished-point checks and bounded control, excluding this index operation. Setup-only bit counting in the archived Python mirror is covered by the direct native setup or count-only preprocessing envelope, never by this online row.

The OS2 handler uses fixed-size arrays and one table scan. The old six-per-slot K count overcharges only comparison, address arithmetic and control; six byte reads per slot plus a possible six-byte packed write have separate addressed rows. The 3800-K fixed part overcharges key formation, lane-bit update and counters; variable selected-lane metadata reads/stores are separate addressed rows. The cut allowance overcharges the non-memory replacement arithmetic, while its variable metadata update is separately addressed. The Python dynamic list is only the organizer mirror; the normative table is allocated at its fixed maximum size.

The 2^48-gate gross native-instruction cap can be realized directly in the bounded gate-RAM memory model. The live image contains fewer than 2^20 bytes. Selecting and updating one byte by a 20-bit address through a linear scan takes fewer than 2^26 two-input Boolean gates, including address comparison and byte mask/merge. Even allowing 2^20 byte touches in one bounded string instruction gives fewer than 2^46 gates; fixed-width register arithmetic and control leave the total below 2^48. The guarded emitter's successful path makes no system call or external library call. This deliberately overprices the instruction stream while including address formation, byte lanes, and control.

## Inherited addressed accounting and historical OS3 recovery circuit

The filed round-40 attempt fixes public `Tp=2104`, `B=1324482166435140000000000000000000000`, `tmax=136192`, and `kappa=17`. In the normative OS3 source, `plan(256)` returns `Tp=2104` when the measured capacity is `136192`, and `_b256` reads the literal B from its cache. The `INFLIGHT` helper is lazy and invoked only by nonfiled small-width experiments. No floating bisection, logarithm or exponential is executed to choose these constants in the filed attack, including source initialization. The numerical and outward-rounded success certificate is a proof of this fixed plan, not attack work. Other experimental calls with nonfiled parameters remain outside the charged attempt.

The stage-1 256-plane copy writes to 256 unconditional fixed destinations. Its 256 source and destination words are wires in the gate circuit, with no addressed selection/update. The retained 2800 K envelope overcharges lane extraction, window tests and control only. Slice checks likewise visit the 256 fixed lane metadata locations in order; their retained K allowance covers arithmetic and tests. This does not claim K as a price for an addressed memory operation.

The OS2 baseline represented the 64-word recovery array as four 64-bit addressed banks and priced 48 L and 32 T per call under the v3 fallback. OS3 replaces exactly those two addressed categories with the explicit reusable circuit below; all other OS2 addressed categories remain. The same 2048-byte array, 404-record compact control description and 1,048,573-byte peak are retained. There is no expanded program or circuit netlist stored in RAM.

For a finished event, the packed table contains at most 136455 six-byte slots, hence under 2^20 bytes. A single linear scan reads each slot's six bytes once and derives the first equal-key index in the same pass; a duplicate goes to recovery. An insertion writes the six bytes of exactly one slot. Charge all 136193 possible finished events for six width-8 addressed reads at each of 136455 slots and six width-8 addressed stores per event, even when no insertion occurs. The key extraction, address increments, comparisons and branch are overcharged by the existing 3800+6S K non-memory allowance. The 256 fixed plane locations are wired directly; bit selection and replacement remain in its 2304 primitive allowance. The only variable lane metadata indices are `ts[l]` and `births[l]`: four width-64 banks of 256 entries hold each field (padding narrower values), so eight width-64 addressed reads and eight stores at `address_bits=8` per event overcharge their update. The same eight-read/eight-store allowance is charged for each of the seven cut events; its old 4200 K count covers the non-memory selection, tests and plane operations. These additions price table reads, packed writes, masking, selection and lane updates separately from K.

Checkpoint resolution stores at most 12791 64-byte checkpoint pairs, exactly eight 64-bit limbs per pair, in the already counted 818624-byte table region. Charge 102328 width-64 addressed stores with `address_bits=17` and 1024 width-64 addressed reads, covering both pairs at each of 16 bisection probes and final accesses. The old 80/100 K allowance is retained solely as an overcharge for non-memory arithmetic, comparisons, pointer formation and branches. All checkpoint indices are bounded by `kchk=12791`; the 17-bit limb index ranges over 102328 values, below 2^17.

The native final builder uses only fixed arrays, including its 256-entry `oid/oix` insertion sort (at most 32640 comparisons and 196864 addressed accesses), 1024 CSE slots and eight recent entries. Its program-enforced fuel and gross gate-RAM lowering are given in the "Bounded native emitter setup charge" subsection above and cover all final-emission memory operations under the 2^100 direct component. Historical candidate-build memory rows are removed because no such builds execute in this attack.

The old 813600-K fixed-setup row is removed. The replacement initializer has explicit fixed loops: clear each byte of the sub-2^20-byte live non-code state once; load the at most 2048 bytes of constants and control seeds; for each `t=0..255`, compute `(r+t) mod 2^256`, set `ts[t]=t` and `births[t]=0`, and for each of 256 plane positions set the corresponding lane bit from that start; finally set the bounded counters and the 31 recovery initialization destinations. This is below 2^22 primitive actions, each touching at most one 256-bit word or 32 consecutive bytes. A generic addressed circuit on the sub-2^20-byte state costs below 2^48 gates per action by the byte-selection construction above, so a direct `2^72`-gate component covers all fixed initialization including its memory, arithmetic and control. The code image and emitted body copy are already in the separate 2^100 native-emitter component; this initializer uses the previously counted live storage and no additional retained code table.

## Historical OS3/OS6 six-way recovery circuit (superseded in OS7)

The 404-record RecProg is a fixed public *description* of one call, with 76 initialization records and 328 flat records. The fixed control proof starts pointer 0 at zero, pointer 1 at 24 and pointer 2 at zero. The sole loop increments pointer 0 by four and branches while it is below 24. The six body visits therefore have offsets `0,4,8,12,16,20`; pointer 2 remains zero. Neither pointer nor program counter depends on either recovery input or a gate result. `recovery_fixed_map.json` enumerates every L/T record by program counter, loop visit and exact address: 48 L through pointer 0, 24 T through pointer 0, eight T through pointer 2, plus 31 fixed initialization writes. Its induction is the R/A/C/J transition just stated, and all addresses lie in `0..63`.

The complete per-call address sequence, grouped by loop offset and preserving order within each R and W column, is:

| offset | L reads | T writes |
|---:|---|---|
| 0 | 40,41,42,43,4,1,2,3 | 15,14,13,12,11,10,9,8,16,17,18,19 |
| 4 | 44,45,46,47,8,5,6,7 | 20,21,22,23 |
| 8 | 48,49,50,51,12,9,10,11 | 24,25,26,27 |
| 12 | 52,53,54,55,16,13,14,15 | 28,29,30,31 |
| 16 | 56,57,58,59,20,17,18,19 | 32,33,34,35 |
| 20 | 60,61,62,63,24,21,22,23 | 36,37,38,39 |

The eight writes to 15..8 at offset zero have pointer 2 and fixed destinations; the other 24 per-call writes have pointer 0. The 31 initialization T records write addresses 40..63 and 1..7, all fixed. This table covers every one of the 80 per-call array accesses and every initialization write.

The same ordered trace gives a memory dataflow proof. Of 48 per-call reads, 31 read addresses written by the one-time initialization and 17 read addresses written earlier in that same call; zero reads depend on contents left by a prior call. Hence the 64-word array need not be reset between calls. Only the ten itemized register resets are required. `recovery_dataflow_proof.py` checks this finite trace; a separate 258-call replay with no intervening memory reset matched scalar recovery on 516 lane inputs. The static trace, not the sample count, proves the no-reset claim for all inputs because the addresses and access order are input-independent.

For each fixed L/T opcode site with literal base `b`, write `d_i=[loop_offset=4i]` for `i=0..5`. A three-bit equality decoder produces all six one-hot `d_i` with at most 16 two-input Boolean gates. The 256-bit L circuit has, for each bit `t`, `out_t = OR_{i=0}^5(d_i AND mem[b+4i]_t)`. It uses six AND and five OR gates per bit, so at most `11*256+16=2832` gates including a fresh decoder. The T circuit sends the new 256-bit word to the selected one of six fixed candidate words: for every `i,t`, `mem'[b+4i]_t = (mem[b+4i]_t AND NOT d_i) OR (new_t AND d_i)`. It uses three gates per bit per candidate, so at most `3*6*256+16=4624` gates including decoder. One-hotness proves that all unselected words remain unchanged and the selected word receives exactly the source value. Negations may be taken at zero under the published policy; the stated caps have spare gates for them. Pointer-2 T writes have unconditional fixed destinations and are wiring, but charge 256 gates apiece as a reserve.

The historical OS6 per-call memory circuit cost was 48*2832 + 24*4624 + 8*256 = 248960 gates, multiplied by its recovery-call cap 31377059456337632686998658198072988 for 7811632722249817033755185944992251092480 gates. OS7 deletes that direct row. This paragraph documents the prior row only; the fixed-wire construction and terminal memory overlay are in the OS7 section below.

A separate participant replay of the exact one-hot formulas matched the compact 1,393-record interpreter and scalar reference on 324 lane inputs. That finite replay checks the construction; the one-hot algebra and fixed-pointer induction above establish equivalence for every input.

## OS7 accounting clarification

The charged search evaluates `Prog.step`; OS7 recovery executes the fixed native wire program proved equivalent to `RecProg.f` on the same encoded walk g. `Engine.step/f2` calls `DigestNet` only for the experiment manifest's complete-digest checks; it is not executed by the charged search. Equal g values imply equal block-1 states and hence equal standard-IV complete digests under the common fixed second block. All OS6 accounting rows other than the superseded six-way direct component remain charged, with the bounded wire-loader transition added.


## OS7 fixed-wire recovery and phase memory overlay

The 404-record recovery trace has input-independent control and addresses. Its 80 executed L/T memory operations comprise 48 reads and 32 writes. An ordered symbolic dataflow audit shows 31 reads from the one-time fixed initializer and 17 from earlier writes in the same call, with none from prior calls. Replace every L/T by a wire reference and unroll the fixed six-iteration loop. Induction on the 1,293-node arithmetic trace proves all eight outputs equal those of `RecProg.f` for every input. The 1,293 executed computational operations are still charged by the existing recovery categories; the old six-way addressed-memory direct component is removed. All other recovery and control rows remain as conservative charges.

The public native wire image has 1,293 fixed 40-bit records, 6,465 bytes and SHA-256 `15175b713f52ee9a29a2cf8033335872c1cd4eff0449f3ccbfa9c4f2d011eb6a`. Each record uses a 3-bit opcode (XOR, AND, OR, addition, right shift, left shift) and three 10-bit register/operand fields within 40 bits; shifts carry a literal count. The deterministic register allocator uses 84 of the declared 898 data registers, including 8 input and 46 fixed-constant registers. Appendix OS7.A `compile_native_wire.py` derives the image from the fixed `RecProg.flat` trace; Appendix OS7.C `recovery_loader.c` embeds it and the constant table. The 512-input replay compares the native-record evaluator, the compact interpreter and the scalar reference. The induction, not the finite replay, is the all-input equivalence argument.

The search-to-recovery transition is terminal: Section 2 step 5 halts after step 6 even if a repeated key is false. Thus the 173,032-byte search-body code is dead before recovery begins. The 6,465-byte wire image overwrites that same buffer. The table's 818,730-byte region is released when its two trail starts and hit key are retained in existing state; it holds a transient loader image during transition and then up to 12,791 checkpoint pairs (818,624 bytes). No table key is read during recovery. The existing 28,832-byte register file and other search allocations remain; every phase stays at or below the original 1,048,573-byte search peak, three bytes below 2^20. The freestanding GCC 15.2.0 `-ffreestanding -Os -fno-builtin -Wall -Wextra -Werror` loader object (the Appendix OS7.C compiled object, SHA-256 `6f6ef14afbc58c75d27989efd3b994d54367461f6beef95a69bb20c6952f0de04`) has SysV section total 8,278 bytes (`.text` 126, `.rodata` 8,033, other sections 119), no unresolved symbol, and uses no allocation or library call. It copies exactly 6,465 code bytes and 46*32 constant bytes into the reused buffers. The loader's code and data reside transiently in the vacated table region and are released before checkpoints are written.

The loader has two fixed loops: 6,465 byte copies and 46*32 constant-byte copies, with guards on the destination capacities. Its 126-byte `.text` has fewer than 126 instructions; even charging that entire count for each of fewer than 8,000 loop/guard iterations gives fewer than 2^20 loader instructions. Loading at most 8,278 object bytes adds fewer than 2^14 more transfer iterations; charging 126 instructions each gives fewer than 2^22 total native instructions. At 2^48 gates per instruction on the <=2^20-byte state, total is below 2^70 gates. The ledger deliberately charges 2^100 gates for this once-per-attempt transition, including module load, copies, bounds checks and fixed constant setup. A failed capacity guard halts; the declared buffer sizes make it unreachable. No runtime interpreter or uncharged opcode decoder is used: the six 256-bit word primitives are native 40-bit instructions and retain their existing gate caps.

The OS7-to-OS9 ledger lineage deletes OS6 `recovery_six_way_memory_circuit` (7,811,632,722,249,817,033,755,185,944,992,251,092,480 gates), adds `wire_recovery_transition` (2^100 gates), changes the body XOR row by 283 fixed deletions, and adds the once-per-run complete-message charge. Exact numerator N=`14739669599895019412645669199887652095124948`, D=60,998; upward-rounded score `127.506137945951`. The setup/transition subtotal is `2^101 + 2^72 = 2535301205178825285863051624448` gates, upward-rounded preprocessing_log2=`85.103525682715`.

## OS7 reproducibility artifacts

Extract each named block beside the unchanged `experiments/bssha.py` to replay the fixed native image. The 6,465-byte image is generated by `compile_native_wire.py`; its bytes are also embedded in `recovery_loader.c`, so no external binary is required. The source artifact `recovery_loader.c` compiles with GCC 15.2.0 using `-ffreestanding -Os -fno-builtin -Wall -Wextra -Werror -c` to an unlinked 9,656-byte object, SHA-256 `6f6ef14afbc58c75d27989efd3b994d54367461f6beef95a69bb20c6952f0de04`, with SysV 8,278 bytes and no unresolved symbols. The native-record evaluator, compact interpreter, and scalar reference matched on 512 inputs; the C loader byte-copy replay passed on all 6,465 code bytes, all 46 constant words, and the capacity guard.

### OS7.A fixed-trace SSA compiler: `compile_recovery_ssa.py`

```python
"""Independently linearize the fixed recovery trace into a wire circuit."""

import importlib.util
import hashlib
import json
import pathlib
import random
import sys

root = pathlib.Path(__file__).resolve().parent
source = root / "bssha.py"
if not source.exists():
    source = root / "pkg/sha256/experiments/bssha.py"
spec = importlib.util.spec_from_file_location("bssha_ssa", source)
mod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = mod
spec.loader.exec_module(mod)
rec = mod.RecProg()


def compile_trace():
    # A reference is (kind, payload): c=literal, i=input, n=gate node.
    regs = [("c", v) for v in rec.regs0]
    mem = [("c", v) for v in rec.mem0]
    for k, dst in enumerate(rec.fin):
        regs[dst] = ("i", k)
    nodes = []
    pointers = [0, 0, 0]
    pc = 0
    flag = False
    addresses = []
    while pc < len(rec.flat):
        op, x, y, z = rec.flat[pc]
        pc += 1
        if op in ("^", "&", "|", "+", ">", "<"):
            args = (regs[y], z if op in (">", "<") else regs[z])
            regs[x] = ("n", len(nodes))
            nodes.append((op, args))
        elif op == "S":
            regs[x] = ("c", rec.imm[y])
        elif op == "L":
            addr = pointers[z] + y
            regs[x] = mem[addr]
            addresses.append(("read", addr))
        elif op == "T":
            addr = pointers[z] + x
            mem[addr] = regs[y]
            addresses.append(("write", addr))
        elif op == "R":
            pointers[x] = y
        elif op == "A":
            pointers[x] += y
        elif op == "C":
            flag = pointers[x] < pointers[y]
        elif op == "J":
            if flag:
                pc = x
        else:
            raise AssertionError((op, pc))
    outputs = [regs[k] for k in rec.fin]
    return nodes, outputs, addresses


nodes, outputs, addresses = compile_trace()
map_path = root / "recovery_fixed_map.json"
if not map_path.exists():
    map_path = root.parent / "R40_OS2_1215/recovery_fixed_map.json"
expected = json.loads(map_path.read_text())
assert [(a["op"], a["address"]) for a in expected["per_call_memory_accesses"]] == addresses


def evaluate(xs):
    packed = [sum(((x >> (32 * (7-k))) & mod.M32) << (mod.RP * lane)
                  for lane, x in enumerate(xs)) for k in range(8)]
    values = []

    def val(ref):
        kind, payload = ref
        return payload if kind == "c" else packed[payload] if kind == "i" else values[payload]

    for op, (a, b) in nodes:
        x = val(a)
        y = b if op in (">", "<") else val(b)
        if op == "^": out = x ^ y
        elif op == "&": out = x & y
        elif op == "|": out = x | y
        elif op == "+": out = (x + y) & mod.ALL
        elif op == ">": out = x >> y
        else: out = (x << y) & mod.ALL
        values.append(out)
    words = [val(ref) for ref in outputs]
    return [sum(((words[k] >> (mod.RP * lane)) & mod.M32) << (32 * (7-k))
                for k in range(8)) for lane in range(len(xs))]


rng = random.Random(0x051A)
samples = [0, (1 << 256) - 1] + [rng.getrandbits(256) for _ in range(510)]
for i in range(0, len(samples), 2):
    xs = samples[i:i+2]
    assert evaluate(xs) == rec.f(xs, fast=False) == [mod.f_scalar(x) for x in xs]

from collections import Counter
counts = Counter(op for op, _ in nodes)
wire_sha256 = hashlib.sha256(json.dumps([nodes, outputs], separators=(",", ":")).encode()).hexdigest()
print(json.dumps({"samples": len(samples), "nodes": len(nodes), "counts": counts,
                  "wire_sha256": wire_sha256,
                  "memory_accesses_in_source": len(addresses),
                  "memory_accesses_in_circuit": 0,
                  "fixed_control_and_addresses": True,
                  "result": "PASS"}, indent=2))
```

### OS7.A fixed-address trace: `recovery_fixed_map.json`

```json
{
  "source_sha256": "95220d917810674ee1b4be1fb2d1a6c186608167774548ab086c80a03bae8b67",
  "init_store_addresses": [
    40,
    41,
    42,
    43,
    44,
    45,
    46,
    47,
    48,
    49,
    50,
    51,
    52,
    53,
    54,
    55,
    56,
    57,
    58,
    59,
    60,
    61,
    62,
    63,
    1,
    2,
    3,
    4,
    5,
    6,
    7
  ],
  "per_call_operations": 1393,
  "per_call_memory_accesses": [
    {
      "ordinal": 0,
      "pc": 2,
      "loop_offset": 0,
      "op": "write",
      "address": 15,
      "pointer_bank": 2
    },
    {
      "ordinal": 1,
      "pc": 5,
      "loop_offset": 0,
      "op": "write",
      "address": 14,
      "pointer_bank": 2
    },
    {
      "ordinal": 2,
      "pc": 8,
      "loop_offset": 0,
      "op": "write",
      "address": 13,
      "pointer_bank": 2
    },
    {
      "ordinal": 3,
      "pc": 11,
      "loop_offset": 0,
      "op": "write",
      "address": 12,
      "pointer_bank": 2
    },
    {
      "ordinal": 4,
      "pc": 14,
      "loop_offset": 0,
      "op": "write",
      "address": 11,
      "pointer_bank": 2
    },
    {
      "ordinal": 5,
      "pc": 17,
      "loop_offset": 0,
      "op": "write",
      "address": 10,
      "pointer_bank": 2
    },
    {
      "ordinal": 6,
      "pc": 18,
      "loop_offset": 0,
      "op": "write",
      "address": 9,
      "pointer_bank": 2
    },
    {
      "ordinal": 7,
      "pc": 19,
      "loop_offset": 0,
      "op": "write",
      "address": 8,
      "pointer_bank": 2
    },
    {
      "ordinal": 8,
      "pc": 51,
      "loop_offset": 0,
      "op": "read",
      "address": 40,
      "pointer_bank": 0
    },
    {
      "ordinal": 9,
      "pc": 82,
      "loop_offset": 0,
      "op": "read",
      "address": 41,
      "pointer_bank": 0
    },
    {
      "ordinal": 10,
      "pc": 113,
      "loop_offset": 0,
      "op": "read",
      "address": 42,
      "pointer_bank": 0
    },
    {
      "ordinal": 11,
      "pc": 144,
      "loop_offset": 0,
      "op": "read",
      "address": 43,
      "pointer_bank": 0
    },
    {
      "ordinal": 12,
      "pc": 165,
      "loop_offset": 0,
      "op": "read",
      "address": 4,
      "pointer_bank": 0
    },
    {
      "ordinal": 13,
      "pc": 175,
      "loop_offset": 0,
      "op": "read",
      "address": 1,
      "pointer_bank": 0
    },
    {
      "ordinal": 14,
      "pc": 196,
      "loop_offset": 0,
      "op": "write",
      "address": 16,
      "pointer_bank": 0
    },
    {
      "ordinal": 15,
      "pc": 198,
      "loop_offset": 0,
      "op": "read",
      "address": 2,
      "pointer_bank": 0
    },
    {
      "ordinal": 16,
      "pc": 218,
      "loop_offset": 0,
      "op": "write",
      "address": 17,
      "pointer_bank": 0
    },
    {
      "ordinal": 17,
      "pc": 220,
      "loop_offset": 0,
      "op": "read",
      "address": 3,
      "pointer_bank": 0
    },
    {
      "ordinal": 18,
      "pc": 240,
      "loop_offset": 0,
      "op": "write",
      "address": 18,
      "pointer_bank": 0
    },
    {
      "ordinal": 19,
      "pc": 250,
      "loop_offset": 0,
      "op": "write",
      "address": 19,
      "pointer_bank": 0
    },
    {
      "ordinal": 20,
      "pc": 51,
      "loop_offset": 4,
      "op": "read",
      "address": 44,
      "pointer_bank": 0
    },
    {
      "ordinal": 21,
      "pc": 82,
      "loop_offset": 4,
      "op": "read",
      "address": 45,
      "pointer_bank": 0
    },
    {
      "ordinal": 22,
      "pc": 113,
      "loop_offset": 4,
      "op": "read",
      "address": 46,
      "pointer_bank": 0
    },
    {
      "ordinal": 23,
      "pc": 144,
      "loop_offset": 4,
      "op": "read",
      "address": 47,
      "pointer_bank": 0
    },
    {
      "ordinal": 24,
      "pc": 165,
      "loop_offset": 4,
      "op": "read",
      "address": 8,
      "pointer_bank": 0
    },
    {
      "ordinal": 25,
      "pc": 175,
      "loop_offset": 4,
      "op": "read",
      "address": 5,
      "pointer_bank": 0
    },
    {
      "ordinal": 26,
      "pc": 196,
      "loop_offset": 4,
      "op": "write",
      "address": 20,
      "pointer_bank": 0
    },
    {
      "ordinal": 27,
      "pc": 198,
      "loop_offset": 4,
      "op": "read",
      "address": 6,
      "pointer_bank": 0
    },
    {
      "ordinal": 28,
      "pc": 218,
      "loop_offset": 4,
      "op": "write",
      "address": 21,
      "pointer_bank": 0
    },
    {
      "ordinal": 29,
      "pc": 220,
      "loop_offset": 4,
      "op": "read",
      "address": 7,
      "pointer_bank": 0
    },
    {
      "ordinal": 30,
      "pc": 240,
      "loop_offset": 4,
      "op": "write",
      "address": 22,
      "pointer_bank": 0
    },
    {
      "ordinal": 31,
      "pc": 250,
      "loop_offset": 4,
      "op": "write",
      "address": 23,
      "pointer_bank": 0
    },
    {
      "ordinal": 32,
      "pc": 51,
      "loop_offset": 8,
      "op": "read",
      "address": 48,
      "pointer_bank": 0
    },
    {
      "ordinal": 33,
      "pc": 82,
      "loop_offset": 8,
      "op": "read",
      "address": 49,
      "pointer_bank": 0
    },
    {
      "ordinal": 34,
      "pc": 113,
      "loop_offset": 8,
      "op": "read",
      "address": 50,
      "pointer_bank": 0
    },
    {
      "ordinal": 35,
      "pc": 144,
      "loop_offset": 8,
      "op": "read",
      "address": 51,
      "pointer_bank": 0
    },
    {
      "ordinal": 36,
      "pc": 165,
      "loop_offset": 8,
      "op": "read",
      "address": 12,
      "pointer_bank": 0
    },
    {
      "ordinal": 37,
      "pc": 175,
      "loop_offset": 8,
      "op": "read",
      "address": 9,
      "pointer_bank": 0
    },
    {
      "ordinal": 38,
      "pc": 196,
      "loop_offset": 8,
      "op": "write",
      "address": 24,
      "pointer_bank": 0
    },
    {
      "ordinal": 39,
      "pc": 198,
      "loop_offset": 8,
      "op": "read",
      "address": 10,
      "pointer_bank": 0
    },
    {
      "ordinal": 40,
      "pc": 218,
      "loop_offset": 8,
      "op": "write",
      "address": 25,
      "pointer_bank": 0
    },
    {
      "ordinal": 41,
      "pc": 220,
      "loop_offset": 8,
      "op": "read",
      "address": 11,
      "pointer_bank": 0
    },
    {
      "ordinal": 42,
      "pc": 240,
      "loop_offset": 8,
      "op": "write",
      "address": 26,
      "pointer_bank": 0
    },
    {
      "ordinal": 43,
      "pc": 250,
      "loop_offset": 8,
      "op": "write",
      "address": 27,
      "pointer_bank": 0
    },
    {
      "ordinal": 44,
      "pc": 51,
      "loop_offset": 12,
      "op": "read",
      "address": 52,
      "pointer_bank": 0
    },
    {
      "ordinal": 45,
      "pc": 82,
      "loop_offset": 12,
      "op": "read",
      "address": 53,
      "pointer_bank": 0
    },
    {
      "ordinal": 46,
      "pc": 113,
      "loop_offset": 12,
      "op": "read",
      "address": 54,
      "pointer_bank": 0
    },
    {
      "ordinal": 47,
      "pc": 144,
      "loop_offset": 12,
      "op": "read",
      "address": 55,
      "pointer_bank": 0
    },
    {
      "ordinal": 48,
      "pc": 165,
      "loop_offset": 12,
      "op": "read",
      "address": 16,
      "pointer_bank": 0
    },
    {
      "ordinal": 49,
      "pc": 175,
      "loop_offset": 12,
      "op": "read",
      "address": 13,
      "pointer_bank": 0
    },
    {
      "ordinal": 50,
      "pc": 196,
      "loop_offset": 12,
      "op": "write",
      "address": 28,
      "pointer_bank": 0
    },
    {
      "ordinal": 51,
      "pc": 198,
      "loop_offset": 12,
      "op": "read",
      "address": 14,
      "pointer_bank": 0
    },
    {
      "ordinal": 52,
      "pc": 218,
      "loop_offset": 12,
      "op": "write",
      "address": 29,
      "pointer_bank": 0
    },
    {
      "ordinal": 53,
      "pc": 220,
      "loop_offset": 12,
      "op": "read",
      "address": 15,
      "pointer_bank": 0
    },
    {
      "ordinal": 54,
      "pc": 240,
      "loop_offset": 12,
      "op": "write",
      "address": 30,
      "pointer_bank": 0
    },
    {
      "ordinal": 55,
      "pc": 250,
      "loop_offset": 12,
      "op": "write",
      "address": 31,
      "pointer_bank": 0
    },
    {
      "ordinal": 56,
      "pc": 51,
      "loop_offset": 16,
      "op": "read",
      "address": 56,
      "pointer_bank": 0
    },
    {
      "ordinal": 57,
      "pc": 82,
      "loop_offset": 16,
      "op": "read",
      "address": 57,
      "pointer_bank": 0
    },
    {
      "ordinal": 58,
      "pc": 113,
      "loop_offset": 16,
      "op": "read",
      "address": 58,
      "pointer_bank": 0
    },
    {
      "ordinal": 59,
      "pc": 144,
      "loop_offset": 16,
      "op": "read",
      "address": 59,
      "pointer_bank": 0
    },
    {
      "ordinal": 60,
      "pc": 165,
      "loop_offset": 16,
      "op": "read",
      "address": 20,
      "pointer_bank": 0
    },
    {
      "ordinal": 61,
      "pc": 175,
      "loop_offset": 16,
      "op": "read",
      "address": 17,
      "pointer_bank": 0
    },
    {
      "ordinal": 62,
      "pc": 196,
      "loop_offset": 16,
      "op": "write",
      "address": 32,
      "pointer_bank": 0
    },
    {
      "ordinal": 63,
      "pc": 198,
      "loop_offset": 16,
      "op": "read",
      "address": 18,
      "pointer_bank": 0
    },
    {
      "ordinal": 64,
      "pc": 218,
      "loop_offset": 16,
      "op": "write",
      "address": 33,
      "pointer_bank": 0
    },
    {
      "ordinal": 65,
      "pc": 220,
      "loop_offset": 16,
      "op": "read",
      "address": 19,
      "pointer_bank": 0
    },
    {
      "ordinal": 66,
      "pc": 240,
      "loop_offset": 16,
      "op": "write",
      "address": 34,
      "pointer_bank": 0
    },
    {
      "ordinal": 67,
      "pc": 250,
      "loop_offset": 16,
      "op": "write",
      "address": 35,
      "pointer_bank": 0
    },
    {
      "ordinal": 68,
      "pc": 51,
      "loop_offset": 20,
      "op": "read",
      "address": 60,
      "pointer_bank": 0
    },
    {
      "ordinal": 69,
      "pc": 82,
      "loop_offset": 20,
      "op": "read",
      "address": 61,
      "pointer_bank": 0
    },
    {
      "ordinal": 70,
      "pc": 113,
      "loop_offset": 20,
      "op": "read",
      "address": 62,
      "pointer_bank": 0
    },
    {
      "ordinal": 71,
      "pc": 144,
      "loop_offset": 20,
      "op": "read",
      "address": 63,
      "pointer_bank": 0
    },
    {
      "ordinal": 72,
      "pc": 165,
      "loop_offset": 20,
      "op": "read",
      "address": 24,
      "pointer_bank": 0
    },
    {
      "ordinal": 73,
      "pc": 175,
      "loop_offset": 20,
      "op": "read",
      "address": 21,
      "pointer_bank": 0
    },
    {
      "ordinal": 74,
      "pc": 196,
      "loop_offset": 20,
      "op": "write",
      "address": 36,
      "pointer_bank": 0
    },
    {
      "ordinal": 75,
      "pc": 198,
      "loop_offset": 20,
      "op": "read",
      "address": 22,
      "pointer_bank": 0
    },
    {
      "ordinal": 76,
      "pc": 218,
      "loop_offset": 20,
      "op": "write",
      "address": 37,
      "pointer_bank": 0
    },
    {
      "ordinal": 77,
      "pc": 220,
      "loop_offset": 20,
      "op": "read",
      "address": 23,
      "pointer_bank": 0
    },
    {
      "ordinal": 78,
      "pc": 240,
      "loop_offset": 20,
      "op": "write",
      "address": 38,
      "pointer_bank": 0
    },
    {
      "ordinal": 79,
      "pc": 250,
      "loop_offset": 20,
      "op": "write",
      "address": 39,
      "pointer_bank": 0
    }
  ],
  "loop_controls": [
    [
      39,
      "R",
      [
        0,
        0,
        0
      ]
    ],
    [
      40,
      "R",
      [
        0,
        24,
        0
      ]
    ],
    [
      251,
      "A",
      [
        4,
        24,
        0
      ]
    ],
    [
      252,
      "C",
      [
        4,
        24,
        0
      ],
      true
    ],
    [
      253,
      "J",
      [
        4,
        24,
        0
      ],
      true,
      41
    ],
    [
      251,
      "A",
      [
        8,
        24,
        0
      ]
    ],
    [
      252,
      "C",
      [
        8,
        24,
        0
      ],
      true
    ],
    [
      253,
      "J",
      [
        8,
        24,
        0
      ],
      true,
      41
    ],
    [
      251,
      "A",
      [
        12,
        24,
        0
      ]
    ],
    [
      252,
      "C",
      [
        12,
        24,
        0
      ],
      true
    ],
    [
      253,
      "J",
      [
        12,
        24,
        0
      ],
      true,
      41
    ],
    [
      251,
      "A",
      [
        16,
        24,
        0
      ]
    ],
    [
      252,
      "C",
      [
        16,
        24,
        0
      ],
      true
    ],
    [
      253,
      "J",
      [
        16,
        24,
        0
      ],
      true,
      41
    ],
    [
      251,
      "A",
      [
        20,
        24,
        0
      ]
    ],
    [
      252,
      "C",
      [
        20,
        24,
        0
      ],
      true
    ],
    [
      253,
      "J",
      [
        20,
        24,
        0
      ],
      true,
      41
    ],
    [
      251,
      "A",
      [
        24,
        24,
        0
      ]
    ],
    [
      252,
      "C",
      [
        24,
        24,
        0
      ],
      false
    ],
    [
      253,
      "J",
      [
        24,
        24,
        0
      ],
      false,
      254
    ]
  ],
  "address_stream": [
    15,
    14,
    13,
    12,
    11,
    10,
    9,
    8,
    40,
    41,
    42,
    43,
    4,
    1,
    16,
    2,
    17,
    3,
    18,
    19,
    44,
    45,
    46,
    47,
    8,
    5,
    20,
    6,
    21,
    7,
    22,
    23,
    48,
    49,
    50,
    51,
    12,
    9,
    24,
    10,
    25,
    11,
    26,
    27,
    52,
    53,
    54,
    55,
    16,
    13,
    28,
    14,
    29,
    15,
    30,
    31,
    56,
    57,
    58,
    59,
    20,
    17,
    32,
    18,
    33,
    19,
    34,
    35,
    60,
    61,
    62,
    63,
    24,
    21,
    36,
    22,
    37,
    23,
    38,
    39
  ],
  "address_counts": {
    "1": 1,
    "2": 1,
    "3": 1,
    "4": 1,
    "5": 1,
    "6": 1,
    "7": 1,
    "8": 2,
    "9": 2,
    "10": 2,
    "11": 2,
    "12": 2,
    "13": 2,
    "14": 2,
    "15": 2,
    "16": 2,
    "17": 2,
    "18": 2,
    "19": 2,
    "20": 2,
    "21": 2,
    "22": 2,
    "23": 2,
    "24": 2,
    "25": 1,
    "26": 1,
    "27": 1,
    "28": 1,
    "29": 1,
    "30": 1,
    "31": 1,
    "32": 1,
    "33": 1,
    "34": 1,
    "35": 1,
    "36": 1,
    "37": 1,
    "38": 1,
    "39": 1,
    "40": 1,
    "41": 1,
    "42": 1,
    "43": 1,
    "44": 1,
    "45": 1,
    "46": 1,
    "47": 1,
    "48": 1,
    "49": 1,
    "50": 1,
    "51": 1,
    "52": 1,
    "53": 1,
    "54": 1,
    "55": 1,
    "56": 1,
    "57": 1,
    "58": 1,
    "59": 1,
    "60": 1,
    "61": 1,
    "62": 1,
    "63": 1
  },
  "claim": "The R/A/C/J controls depend only on their initialized pointer registers. This trace enumerates all six loop iterations and every L/T address for one recovery call; it is independent of input data."
}
```

### OS7.A dataflow receipt: `recovery_dataflow_proof.json`

```json
{
  "init_written_addresses": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    40,
    41,
    42,
    43,
    44,
    45,
    46,
    47,
    48,
    49,
    50,
    51,
    52,
    53,
    54,
    55,
    56,
    57,
    58,
    59,
    60,
    61,
    62,
    63
  ],
  "call_written_addresses": [
    8,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
    19,
    20,
    21,
    22,
    23,
    24,
    25,
    26,
    27,
    28,
    29,
    30,
    31,
    32,
    33,
    34,
    35,
    36,
    37,
    38,
    39
  ],
  "reads_from_init_constants": 31,
  "reads_after_same_call_write": 17,
  "uninitialized_or_prior_call_reads": 0,
  "proof": "All memory addresses and control order are input-independent; the sequential dataflow audit covers every executed read, hence no per-call array reset is necessary."
}
```

### OS7.A native register allocator and replay: `compile_native_wire.py`

```python
"""Lower the fixed OS4 SSA graph into 40-bit native recovery records."""

import collections
import hashlib
import importlib.util
import json
import pathlib
import random
import sys

root = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("os4_ssa", root / "compile_recovery_ssa.py")
ssa = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = ssa
spec.loader.exec_module(ssa)

ops = {"^": 0, "&": 1, "|": 2, "+": 3, ">": 4, "<": 5}
nodes, outputs = ssa.nodes, ssa.outputs
refs = {r for _, args in nodes for r in args if isinstance(r, tuple)} | set(outputs)
inputs = sorted((r for r in refs if r[0] == "i"), key=lambda r: r[1])
constants = sorted((r for r in refs if r[0] == "c"), key=lambda r: r[1])
reg = {r: i for i, r in enumerate(inputs + constants)}
constant_registers = {reg[r]: r[1] for r in constants}
remaining = collections.Counter(r for _, args in nodes for r in args if isinstance(r, tuple))
remaining.update(outputs)
free = []
next_reg = len(reg)
records = []
for i, (op, args) in enumerate(nodes):
    src = [reg[args[0]], args[1] if isinstance(args[1], int) else reg[args[1]]]
    dying = [r for r in args if isinstance(r, tuple) and r[0] == "n" and remaining[r] == 1]
    if free:
        dst = free.pop()
    elif dying:
        dst = reg[dying[0]]
    else:
        dst = next_reg
        next_reg += 1
    assert dst < 898 and max(src) < 1024
    word = ops[op] | (dst << 3) | (src[0] << 13) | (src[1] << 23)
    records.append(word.to_bytes(5, "little"))
    for r in args:
        if isinstance(r, tuple):
            remaining[r] -= 1
            if remaining[r] == 0 and r[0] == "n":
                old = reg.pop(r)
                if old != dst:
                    free.append(old)
    out = ("n", i)
    if remaining[out]:
        reg[out] = dst
    else:
        free.append(dst)

output_registers = [reg[r] for r in outputs]
program = b"".join(records)
assert len(program) == 1293 * 5

def evaluate(xs):
    values = [0] * next_reg
    for r in inputs:
        k = r[1]
        values[reg[r]] = sum(((x >> (32 * (7-k))) & ssa.mod.M32) << (ssa.mod.RP * lane)
                             for lane, x in enumerate(xs))
    for k, value in constant_registers.items():
        values[k] = value
    for record in records:
        word = int.from_bytes(record, "little")
        op, d, a, b = word & 7, (word >> 3) & 1023, (word >> 13) & 1023, (word >> 23) & 1023
        va = values[a]
        if op == 0: out = va ^ values[b]
        elif op == 1: out = va & values[b]
        elif op == 2: out = va | values[b]
        elif op == 3: out = (va + values[b]) & ssa.mod.ALL
        elif op == 4: out = va >> b
        else: out = (va << b) & ssa.mod.ALL
        values[d] = out
    words = [values[k] for k in output_registers]
    return [sum(((words[k] >> (ssa.mod.RP * lane)) & ssa.mod.M32) << (32 * (7-k))
                for k in range(8)) for lane in range(len(xs))]

rng = random.Random(0x051A7)
samples = [0, (1 << 256) - 1] + [rng.getrandbits(256) for _ in range(510)]
for i in range(0, len(samples), 2):
    xs = samples[i:i+2]
    assert evaluate(xs) == ssa.rec.f(xs, fast=False) == [ssa.mod.f_scalar(x) for x in xs]
(root / "native_recovery.bin").write_bytes(program)
manifest = {
    "records": len(records), "record_bytes": 5, "code_bytes": len(program),
    "sha256": hashlib.sha256(program).hexdigest(), "max_register_count": next_reg,
    "input_registers": {str(r[1]): reg[r] for r in inputs},
    "constant_registers": {str(k): hex(v) for k, v in constant_registers.items()},
    "output_registers": output_registers, "replay_samples": len(samples),
}
(root / "native_recovery_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
print(json.dumps({k: manifest[k] for k in ("records", "code_bytes", "sha256", "max_register_count", "replay_samples")}, indent=2))
```

### OS7.B liveness probe: `native_layout_probe.py`

```python
"""Compute the register and code envelope for a wire-only recovery program."""

import collections
import importlib.util
import json
from pathlib import Path

root = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("os4_ssa", root / "compile_recovery_ssa.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
nodes = module.nodes
outputs = module.outputs

uses = collections.Counter(ref for _, args in nodes for ref in args if isinstance(ref, tuple))
uses.update(outputs)
live = set(ref for ref, count in uses.items() if count and ref[0] in {"c", "i"})
max_live = len(live)
max_nodes = 0
for idx, (_, args) in enumerate(nodes):
    out = ("n", idx)
    if uses[out]:
        live.add(out)
    for ref in args:
        if isinstance(ref, tuple):
            uses[ref] -= 1
            if uses[ref] == 0:
                live.discard(ref)
    max_live = max(max_live, len(live))
    max_nodes = max(max_nodes, sum(ref[0] == "n" for ref in live))

print(json.dumps({
    "nodes": len(nodes),
    "max_live_references": max_live,
    "max_live_node_results": max_nodes,
    "native_record_bytes_if_40bit": 5 * len(nodes),
    "available_body_code_bytes": 174164,
    "fits_declared_898_data_registers": max_live <= 898,
    "fits_repurposed_body_buffer": 5 * len(nodes) <= 174164,
}, indent=2))
```

### OS7.B liveness and object receipt: `liveness_receipt.json`

```json
{
  "nodes": 1293,
  "max_live_references": 57,
  "max_live_node_results": 30,
  "native_physical_registers": 84,
  "body_register_capacity": 898,
  "wire_program_bytes": 6465,
  "dead_body_buffer_bytes": 174164,
  "checkpoint_bytes": 818624,
  "table_region_bytes": 818730,
  "loader_object_sysv_bytes": 8278,
  "loader_object_file_bytes": 9656,
  "replay_inputs": 512,
  "source_sha256": {
    "native_layout_probe.py": "a4a9a2e45421f0940b45076a257dc683ccaa7e50bfc416170ba91e3a7834e7e3",
    "compile_recovery_ssa.py": "42f539cc67bdd348cfe162b8f987c7d0fa465b79188410db3afd9695d504de02",
    "compile_native_wire.py": "fc6b1c05df877840bcd5333f920d25d456ff279172806c7979e15b81dc7fa544",
    "recovery_loader.c": "0067522d533a9e04462d65f5a332a7d05ad3cb2afb92ed1bd075373ed3d47b96",
    "recovery_loader.o": "6f6ef14afbc58c75d27989efd3b994d54367461f6bef95a69bb20c6952f0de04"
  }
}
```

### OS7.B native image manifest: `native_recovery_manifest.json`

```json
{
  "records": 1293,
  "record_bytes": 5,
  "code_bytes": 6465,
  "sha256": "15175b713f52ee9a29a2cf8033335872c1cd4eff0449f3ccbfa9c4f2d011eb6a",
  "max_register_count": 84,
  "input_registers": {
    "0": 0,
    "1": 1,
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7
  },
  "constant_registers": {
    "8": "0x0",
    "9": "0x6ca635100000000000000000000000006ca6351",
    "10": "0xfc19dc60000000000000000000000000fc19dc6",
    "11": "0x1429296700000000000000000000000014292967",
    "12": "0x240ca1cc000000000000000000000000240ca1cc",
    "13": "0x243185be000000000000000000000000243185be",
    "14": "0x27b70a8500000000000000000000000027b70a85",
    "15": "0x2de92c6f0000000000000000000000002de92c6f",
    "16": "0x2e1b21380000000000000000000000002e1b2138",
    "17": "0x3e640e8c0000000000000000000000003e640e8c",
    "18": "0x3e73281c0000000000000000000000003e73281c",
    "19": "0x43f22c5b00000000000000000000000043f22c5b",
    "20": "0x44fdb51900000000000000000000000044fdb519",
    "21": "0x46eb57e600000000000000000000000046eb57e6",
    "22": "0x4a7484aa0000000000000000000000004a7484aa",
    "23": "0x4d2c6dfc0000000000000000000000004d2c6dfc",
    "24": "0x53380d1300000000000000000000000053380d13",
    "25": "0x550c7dc3000000000000000000000000550c7dc3",
    "26": "0x5cb0a9dc0000000000000000000000005cb0a9dc",
    "27": "0x6423f9590000000000000000000000006423f959",
    "28": "0x650a7354000000000000000000000000650a7354",
    "29": "0x7250fceb0000000000000000000000007250fceb",
    "30": "0x72be5d7400000000000000000000000072be5d74",
    "31": "0x74a4086600000000000000000000000074a40866",
    "32": "0x752d8ed2000000000000000000000000752d8ed2",
    "33": "0x766a0abb000000000000000000000000766a0abb",
    "34": "0x76f988da00000000000000000000000076f988da",
    "35": "0x7f214e020000000000000000000000007f214e02",
    "36": "0x80deb1fe00000000000000000000000080deb1fe",
    "37": "0x8d41a28c0000000000000000000000008d41a28c",
    "38": "0x983e5152000000000000000000000000983e5152",
    "39": "0x9bdc06a70000000000000000000000009bdc06a7",
    "40": "0xa831c66d000000000000000000000000a831c66d",
    "41": "0xaaf3823d000000000000000000000000aaf3823d",
    "42": "0xad19eff1000000000000000000000000ad19eff1",
    "43": "0xb00327c8000000000000000000000000b00327c8",
    "44": "0xbf597fc7000000000000000000000000bf597fc7",
    "45": "0xc19bf174000000000000000000000000c19bf174",
    "46": "0xc6e00bf3000000000000000000000000c6e00bf3",
    "47": "0xd4095422000000000000000000000000d4095422",
    "48": "0xd5a79147000000000000000000000000d5a79147",
    "49": "0xd8d6aac4000000000000000000000000d8d6aac4",
    "50": "0xdbce7a42000000000000000000000000dbce7a42",
    "51": "0xe49b69c1000000000000000000000000e49b69c1",
    "52": "0xefbe4786000000000000000000000000efbe4786",
    "53": "0xffffffff000000000000000000000000ffffffff"
  },
  "output_registers": [
    57,
    76,
    83,
    71,
    66,
    68,
    58,
    56
  ],
  "replay_samples": 512
}
```

### OS7.C loader generator: `make_recovery_loader.py`

```python
"""Emit a bounded freestanding C loader for the fixed native recovery image."""

import json
from pathlib import Path

root = Path(__file__).resolve().parent
wire = (root / "native_recovery.bin").read_bytes()
manifest = json.loads((root / "native_recovery_manifest.json").read_text(encoding="utf-8"))
assert len(wire) == 6465 and manifest["max_register_count"] <= 898
constants = [(int(k), int(v, 16).to_bytes(32, "little"))
             for k, v in manifest["constant_registers"].items()]

def bytes_c(data):
    return ",\n".join("  " + ", ".join(f"0x{v:02x}" for v in data[i:i+16])
                      for i in range(0, len(data), 16))

rows = []
for reg, value in constants:
    rows.append("  {" + str(reg) + ", {" + ", ".join(f"0x{b:02x}" for b in value) + "}}")
rows_text = ",\n".join(rows)

source = f'''/* OS7 fixed recovery image. Generated by make_recovery_loader.py. */
#include <stddef.h>
#include <stdint.h>

enum {{ OS7_IMAGE_BYTES = {len(wire)}, OS7_REGISTERS = {manifest['max_register_count']},
       OS7_CONSTANTS = {len(constants)} }};
static const uint8_t wire_image[OS7_IMAGE_BYTES] = {{
{bytes_c(wire)}
}};
struct constant_row {{ uint16_t reg; uint8_t value[32]; }};
static const struct constant_row fixed_constants[OS7_CONSTANTS] = {{
{rows_text}
}};

/* The caller releases the search table and body before this transition.
   body has the old 174164-byte body-code capacity; regs is the existing
   901-word register file. This loader makes no allocation or library call. */
int os7_load(uint8_t *body, size_t body_capacity,
             uint8_t *regs, size_t register_capacity) {{
  if (!body || !regs || body_capacity < OS7_IMAGE_BYTES ||
      register_capacity < (size_t)OS7_REGISTERS * 32) return 0;
  for (size_t i = 0; i < OS7_IMAGE_BYTES; ++i) body[i] = wire_image[i];
  for (size_t i = 0; i < OS7_CONSTANTS; ++i) {{
    size_t base = (size_t)fixed_constants[i].reg * 32;
    for (size_t j = 0; j < 32; ++j)
      regs[base + j] = fixed_constants[i].value[j];
  }}
  return 1;
}}
'''
(root / "recovery_loader.c").write_text(source, encoding="utf-8", newline="\n")
print(f"loader_source_bytes={len(source.encode())} wire_bytes={len(wire)} constants={len(constants)}")
```

### OS7.C bounded freestanding loader: `recovery_loader.c`

```c
/* OS7 fixed recovery image. Generated by make_recovery_loader.py. */
#include <stddef.h>
#include <stdint.h>

enum { OS7_IMAGE_BYTES = 6465, OS7_REGISTERS = 84,
       OS7_CONSTANTS = 46 };
static const uint8_t wire_image[OS7_IMAGE_BYTES] = {
  0xb3, 0xe1, 0x80, 0x08, 0x00, 0xb1, 0xc1, 0x86, 0x1a, 0x00, 0xbb, 0xc1, 0x80, 0x0d, 0x00, 0xb9,
  0xe1, 0x86, 0x1a, 0x00, 0xc3, 0xa1, 0x80, 0x11, 0x00, 0xc1, 0x01, 0x87, 0x1a, 0x00, 0xcb, 0x81,
  0x80, 0x12, 0x00, 0xc9, 0x21, 0x87, 0x1a, 0x00, 0xd3, 0x61, 0x80, 0x14, 0x00, 0xd1, 0x41, 0x87,
  0x1a, 0x00, 0xdb, 0x41, 0x00, 0x19, 0x00, 0xd9, 0x61, 0x87, 0x1a, 0x00, 0xe5, 0x01, 0x00, 0x10,
  0x00, 0xe2, 0x01, 0x00, 0x1e, 0x00, 0xec, 0x81, 0x07, 0x03, 0x00, 0xf4, 0x81, 0x87, 0x05, 0x00,
  0xe8, 0xa1, 0x07, 0x1f, 0x00, 0xf4, 0x81, 0x87, 0x0c, 0x00, 0xe8, 0xa1, 0x07, 0x1f, 0x00, 0xf3,
  0xa1, 0x87, 0x00, 0x00, 0xe9, 0xc1, 0x87, 0x1a, 0x00, 0xf3, 0x21, 0x00, 0x09, 0x00, 0xfc, 0x81,
  0x07, 0x01, 0x00, 0x04, 0x82, 0x87, 0x06, 0x00, 0xf8, 0xe1, 0x07, 0x20, 0x00, 0x04, 0x82, 0x07,
  0x0b, 0x00, 0xe0, 0xe1, 0x07, 0x20, 0x00, 0x03, 0x82, 0x87, 0x1e, 0x00, 0xe1, 0x01, 0x88, 0x1a,
  0x00, 0x02, 0x02, 0x00, 0x04, 0x00, 0xfa, 0x01, 0x00, 0x04, 0x00, 0x0d, 0xa2, 0x07, 0x10, 0x00,
  0x0a, 0xa2, 0x87, 0x20, 0x00, 0x14, 0x22, 0x08, 0x03, 0x00, 0x1c, 0x22, 0x88, 0x05, 0x00, 0x10,
  0x42, 0x88, 0x21, 0x00, 0x1c, 0x22, 0x88, 0x0c, 0x00, 0x08, 0x42, 0x88, 0x21, 0x00, 0x18, 0xe2,
  0x07, 0x04, 0x00, 0x11, 0xa2, 0x87, 0x21, 0x00, 0x18, 0x02, 0x01, 0x21, 0x00, 0x13, 0x02, 0x81,
  0x20, 0x00, 0x0b, 0x42, 0x88, 0x21, 0x00, 0x1b, 0x22, 0x88, 0x1d, 0x00, 0x0b, 0x62, 0x88, 0x06,
  0x00, 0x1d, 0x82, 0x07, 0x10, 0x00, 0x12, 0x82, 0x87, 0x21, 0x00, 0x1c, 0x42, 0x08, 0x01, 0x00,
  0x24, 0x42, 0x88, 0x06, 0x00, 0x18, 0x62, 0x08, 0x22, 0x00, 0x24, 0x42, 0x08, 0x0b, 0x00, 0x10,
  0x62, 0x08, 0x22, 0x00, 0x21, 0x42, 0x88, 0x1a, 0x00, 0x10, 0x82, 0x07, 0x20, 0x00, 0x19, 0x42,
  0x08, 0x00, 0x00, 0x18, 0x62, 0x08, 0x20, 0x00, 0x23, 0x82, 0x88, 0x21, 0x00, 0x1b, 0x02, 0x81,
  0x20, 0x00, 0x19, 0x62, 0x88, 0x1a, 0x00, 0x0b, 0x22, 0x08, 0x22, 0x00, 0x21, 0x22, 0x88, 0x1a,
  0x00, 0x0d, 0x62, 0x08, 0x10, 0x00, 0x0a, 0x62, 0x88, 0x20, 0x00, 0x2c, 0x22, 0x08, 0x03, 0x00,
  0x34, 0x22, 0x88, 0x05, 0x00, 0x28, 0xa2, 0x08, 0x23, 0x00, 0x34, 0x22, 0x88, 0x0c, 0x00, 0x08,
  0xa2, 0x08, 0x23, 0x00, 0x30, 0xa2, 0x87, 0x1f, 0x00, 0x29, 0x62, 0x08, 0x23, 0x00, 0x30, 0xe2,
  0x87, 0x22, 0x00, 0x2b, 0x02, 0x81, 0x20, 0x00, 0x0b, 0xa2, 0x08, 0x23, 0x00, 0x33, 0x22, 0x08,
  0x1d, 0x00, 0x0b, 0xc2, 0x88, 0x0c, 0x00, 0x35, 0x82, 0x08, 0x10, 0x00, 0x2a, 0x82, 0x08, 0x23,
  0x00, 0x34, 0xa2, 0x08, 0x01, 0x00, 0x3c, 0xa2, 0x88, 0x06, 0x00, 0x30, 0xc2, 0x88, 0x23, 0x00,
  0x3c, 0xa2, 0x08, 0x0b, 0x00, 0x28, 0xc2, 0x88, 0x23, 0x00, 0x39, 0xa2, 0x88, 0x1a, 0x00, 0x28,
  0x82, 0x08, 0x1e, 0x00, 0x31, 0xa2, 0x08, 0x21, 0x00, 0x10, 0xc2, 0x08, 0x1e, 0x00, 0x33, 0xe2,
  0x08, 0x21, 0x00, 0x13, 0x02, 0x81, 0x20, 0x00, 0x39, 0x42, 0x88, 0x1a, 0x00, 0x13, 0x22, 0x08,
  0x23, 0x00, 0x31, 0x42, 0x88, 0x1a, 0x00, 0x15, 0xe2, 0x08, 0x10, 0x00, 0x0a, 0xe2, 0x08, 0x21,
  0x00, 0x14, 0x22, 0x08, 0x03, 0x00, 0x44, 0x22, 0x88, 0x05, 0x00, 0x10, 0x42, 0x08, 0x24, 0x00,
  0x44, 0x22, 0x88, 0x0c, 0x00, 0x08, 0x42, 0x08, 0x24, 0x00, 0x40, 0x62, 0x88, 0x1e, 0x00, 0x11,
  0xe2, 0x08, 0x24, 0x00, 0x40, 0xa2, 0x07, 0x21, 0x00, 0x13, 0xe2, 0x87, 0x20, 0x00, 0x0b, 0x42,
  0x08, 0x24, 0x00, 0x43, 0x22, 0x88, 0x1c, 0x00, 0x0b, 0x02, 0x09, 0x0f, 0x00, 0x45, 0xc2, 0x08,
  0x10, 0x00, 0x12, 0xc2, 0x08, 0x24, 0x00, 0x44, 0x42, 0x08, 0x01, 0x00, 0xfc, 0x41, 0x88, 0x06,
  0x00, 0x40, 0x02, 0x89, 0x1f, 0x00, 0xfc, 0x41, 0x08, 0x0b, 0x00, 0x10, 0x02, 0x89, 0x1f, 0x00,
  0xf9, 0x41, 0x88, 0x1a, 0x00, 0x10, 0xc2, 0x08, 0x22, 0x00, 0x41, 0x42, 0x88, 0x22, 0x00, 0x28,
  0x02, 0x09, 0x22, 0x00, 0x43, 0xe2, 0x87, 0x22, 0x00, 0x2b, 0x02, 0x88, 0x20, 0x00, 0x01, 0xa2,
  0x88, 0x1a, 0x00, 0x2b, 0x22, 0x08, 0x24, 0x00, 0x41, 0xa2, 0x88, 0x1a, 0x00, 0x2d, 0x02, 0x08,
  0x10, 0x00, 0x0a, 0x02, 0x88, 0x22, 0x00, 0x2c, 0x22, 0x08, 0x03, 0x00, 0xfc, 0x21, 0x88, 0x05,
  0x00, 0x28, 0xa2, 0x88, 0x1f, 0x00, 0xfc, 0x21, 0x88, 0x0c, 0x00, 0x08, 0xa2, 0x88, 0x1f, 0x00,
  0xf8, 0xe1, 0x88, 0x21, 0x00, 0x29, 0x02, 0x88, 0x1f, 0x00, 0xf8, 0x61, 0x88, 0x22, 0x00, 0x2b,
  0xa2, 0x87, 0x20, 0x00, 0x0b, 0xa2, 0x88, 0x1f, 0x00, 0xfb, 0x21, 0x08, 0x1c, 0x00, 0x0b, 0xe2,
  0x07, 0x12, 0x00, 0xfd, 0x01, 0x09, 0x10, 0x00, 0x2a, 0x02, 0x89, 0x1f, 0x00, 0xfc, 0xa1, 0x08,
  0x01, 0x00, 0xec, 0xa1, 0x88, 0x06, 0x00, 0xf8, 0xe1, 0x87, 0x1e, 0x00, 0xec, 0xa1, 0x08, 0x0b,
  0x00, 0x28, 0xe2, 0x87, 0x1e, 0x00, 0xe9, 0xa1, 0x88, 0x1a, 0x00, 0x28, 0x02, 0x09, 0x23, 0x00,
  0xf9, 0xa1, 0x08, 0x21, 0x00, 0x10, 0xe2, 0x07, 0x23, 0x00, 0xfb, 0xa1, 0x07, 0x21, 0x00, 0x13,
  0x82, 0x87, 0x20, 0x00, 0xe1, 0x41, 0x88, 0x1a, 0x00, 0x13, 0x22, 0x88, 0x1f, 0x00, 0xf9, 0x41,
  0x88, 0x1a, 0x00, 0x15, 0xe2, 0x05, 0x10, 0x00, 0x0a, 0xe2, 0x05, 0x21, 0x00, 0x14, 0x22, 0x88,
  0x03, 0x00, 0xec, 0x21, 0x08, 0x09, 0x00, 0x08, 0x42, 0x88, 0x1e, 0x00, 0xec, 0xe1, 0x85, 0x01,
  0x00, 0x10, 0x22, 0x88, 0x1e, 0x00, 0xe9, 0x41, 0x88, 0x1a, 0x00, 0x13, 0x22, 0x87, 0x1e, 0x00,
  0xed, 0x01, 0x04, 0x10, 0x00, 0x0a, 0x02, 0x84, 0x1e, 0x00, 0xec, 0x21, 0x88, 0x03, 0x00, 0x0c,
  0x22, 0x08, 0x09, 0x00, 0xe8, 0xa1, 0x87, 0x20, 0x00, 0x0c, 0x02, 0x84, 0x01, 0x00, 0xe8, 0xa1,
  0x87, 0x20, 0x00, 0x09, 0xa2, 0x87, 0x1a, 0x00, 0xeb, 0xc1, 0x87, 0x20, 0x00, 0x0b, 0xe2, 0x05,
  0x1c, 0x00, 0xf3, 0x01, 0x84, 0x1d, 0x00, 0x4d, 0xe2, 0x06, 0x10, 0x00, 0x4a, 0xe2, 0x86, 0x24,
  0x00, 0x54, 0x22, 0x89, 0x08, 0x00, 0x4c, 0x22, 0x89, 0x09, 0x00, 0x50, 0x42, 0x89, 0x24, 0x00,
  0x4c, 0xe2, 0x06, 0x05, 0x00, 0x50, 0x42, 0x89, 0x24, 0x00, 0x4b, 0x42, 0x89, 0x1e, 0x00, 0xe9,
  0x21, 0x89, 0x1a, 0x00, 0x4a, 0xe2, 0x86, 0x1b, 0x00, 0x55, 0x42, 0x05, 0x10, 0x00, 0x52, 0x42,
  0x05, 0x25, 0x00, 0x5c, 0x42, 0x89, 0x03, 0x00, 0x54, 0x42, 0x09, 0x09, 0x00, 0x58, 0x62, 0x09,
  0x25, 0x00, 0x54, 0x42, 0x85, 0x01, 0x00, 0x58, 0x62, 0x09, 0x25, 0x00, 0x51, 0x62, 0x89, 0x1a,
  0x00, 0x5b, 0xc2, 0x07, 0x25, 0x00, 0x53, 0x42, 0x05, 0x1d, 0x00, 0xf5, 0xc1, 0x06, 0x10, 0x00,
  0xf2, 0xc1, 0x06, 0x1f, 0x00, 0x64, 0xc2, 0x87, 0x08, 0x00, 0xf4, 0xc1, 0x87, 0x09, 0x00, 0x60,
  0x82, 0x09, 0x1f, 0x00, 0xf4, 0xc1, 0x06, 0x05, 0x00, 0x60, 0x82, 0x09, 0x1f, 0x00, 0xf3, 0x61,
  0x09, 0x26, 0x00, 0x61, 0xc2, 0x87, 0x1a, 0x00, 0xf2, 0xc1, 0x06, 0x1b, 0x00, 0x5d, 0xa2, 0x03,
  0x10, 0x00, 0x5a, 0xa2, 0x83, 0x25, 0x00, 0x6c, 0x62, 0x89, 0x03, 0x00, 0x5c, 0x62, 0x09, 0x09,
  0x00, 0x68, 0xa2, 0x89, 0x25, 0x00, 0x5c, 0xa2, 0x83, 0x01, 0x00, 0x68, 0xa2, 0x89, 0x25, 0x00,
  0x59, 0xa2, 0x89, 0x1a, 0x00, 0x6b, 0x42, 0x89, 0x25, 0x00, 0x5b, 0xa2, 0x03, 0x21, 0x00, 0x15,
  0xa2, 0x07, 0x10, 0x00, 0x52, 0xa2, 0x07, 0x21, 0x00, 0x14, 0x42, 0x89, 0x08, 0x00, 0x54, 0x42,
  0x89, 0x09, 0x00, 0x10, 0x42, 0x08, 0x25, 0x00, 0x54, 0xa2, 0x07, 0x05, 0x00, 0x10, 0x42, 0x08,
  0x25, 0x00, 0x53, 0xa2, 0x09, 0x21, 0x00, 0x11, 0x42, 0x89, 0x1a, 0x00, 0x55, 0x82, 0x09, 0x10,
  0x00, 0x6a, 0x82, 0x09, 0x25, 0x00, 0x54, 0xa2, 0x89, 0x08, 0x00, 0x6c, 0xa2, 0x89, 0x09, 0x00,
  0x50, 0x42, 0x89, 0x26, 0x00, 0x6c, 0x82, 0x09, 0x05, 0x00, 0x50, 0x42, 0x89, 0x26, 0x00, 0x6b,
  0x62, 0x09, 0x25, 0x00, 0x51, 0xa2, 0x89, 0x1a, 0x00, 0x6d, 0x82, 0x07, 0x10, 0x00, 0x5a, 0x82,
  0x87, 0x26, 0x00, 0x6c, 0x62, 0x09, 0x03, 0x00, 0x74, 0x62, 0x89, 0x05, 0x00, 0x68, 0xa2, 0x09,
  0x27, 0x00, 0x74, 0x62, 0x89, 0x0c, 0x00, 0x58, 0xa2, 0x09, 0x27, 0x00, 0x70, 0x02, 0x88, 0x23,
  0x00, 0x69, 0x82, 0x07, 0x27, 0x00, 0x70, 0xe2, 0x88, 0x26, 0x00, 0x6b, 0x62, 0x88, 0x25, 0x00,
  0x5b, 0xa2, 0x09, 0x27, 0x00, 0x73, 0x62, 0x89, 0x24, 0x00, 0x5b, 0xc2, 0x89, 0x13, 0x00, 0x75,
  0xe2, 0x07, 0x10, 0x00, 0x6a, 0xe2, 0x07, 0x27, 0x00, 0x74, 0xa2, 0x09, 0x01, 0x00, 0x1c, 0xa2,
  0x89, 0x06, 0x00, 0x70, 0xc2, 0x89, 0x21, 0x00, 0x1c, 0xa2, 0x09, 0x0b, 0x00, 0x68, 0xc2, 0x89,
  0x21, 0x00, 0x19, 0xa2, 0x89, 0x1a, 0x00, 0x68, 0xe2, 0x07, 0x24, 0x00, 0x71, 0xa2, 0x89, 0x22,
  0x00, 0x28, 0xc2, 0x09, 0x24, 0x00, 0x73, 0x62, 0x88, 0x22, 0x00, 0x2b, 0x82, 0x88, 0x25, 0x00,
  0x21, 0xa2, 0x88, 0x1a, 0x00, 0x2b, 0x62, 0x09, 0x27, 0x00, 0x71, 0xa2, 0x88, 0x1a, 0x00, 0x2d,
  0x82, 0x08, 0x10, 0x00, 0x5a, 0x82, 0x88, 0x22, 0x00, 0x2c, 0x62, 0x09, 0x03, 0x00, 0x1c, 0x62,
  0x89, 0x05, 0x00, 0x28, 0xa2, 0x88, 0x21, 0x00, 0x1c, 0x62, 0x89, 0x0c, 0x00, 0x58, 0xa2, 0x88,
  0x21, 0x00, 0x18, 0x82, 0x07, 0x20, 0x00, 0x29, 0x82, 0x88, 0x21, 0x00, 0x18, 0x02, 0x88, 0x22,
  0x00, 0x2b, 0xe2, 0x88, 0x25, 0x00, 0x5b, 0xa2, 0x88, 0x21, 0x00, 0x1b, 0x62, 0x09, 0x1f, 0x00,
  0x5b, 0x62, 0x88, 0x16, 0x00, 0x1d, 0xc2, 0x09, 0x10, 0x00, 0x2a, 0xc2, 0x89, 0x21, 0x00, 0x1c,
  0xa2, 0x08, 0x01, 0x00, 0x3c, 0xa2, 0x88, 0x06, 0x00, 0x18, 0x62, 0x88, 0x23, 0x00, 0x3c, 0xa2,
  0x08, 0x0b, 0x00, 0x28, 0x62, 0x88, 0x23, 0x00, 0x39, 0xa2, 0x88, 0x1a, 0x00, 0x28, 0xc2, 0x89,
  0x1f, 0x00, 0x19, 0xa2, 0x88, 0x26, 0x00, 0x68, 0x62, 0x88, 0x1f, 0x00, 0x1b, 0xe2, 0x88, 0x26,
  0x00, 0x6b, 0xc2, 0x88, 0x25, 0x00, 0x31, 0xa2, 0x89, 0x1a, 0x00, 0x6b, 0x62, 0x89, 0x21, 0x00,
  0x19, 0xa2, 0x89, 0x1a, 0x00, 0x6d, 0xc2, 0x08, 0x10, 0x00, 0x5a, 0xc2, 0x88, 0x26, 0x00, 0x6c,
  0x62, 0x09, 0x03, 0x00, 0x3c, 0x62, 0x89, 0x05, 0x00, 0x68, 0xa2, 0x89, 0x23, 0x00, 0x3c, 0x62,
  0x89, 0x0c, 0x00, 0x58, 0xa2, 0x89, 0x23, 0x00, 0x38, 0x82, 0x08, 0x1e, 0x00, 0x69, 0xc2, 0x88,
  0x23, 0x00, 0x38, 0x82, 0x87, 0x26, 0x00, 0x6b, 0x02, 0x88, 0x25, 0x00, 0x5b, 0xa2, 0x89, 0x23,
  0x00, 0x3b, 0x62, 0x89, 0x1e, 0x00, 0x5b, 0xe2, 0x88, 0x19, 0x00, 0x3d, 0x62, 0x08, 0x10, 0x00,
  0x6a, 0x62, 0x88, 0x23, 0x00, 0x3c, 0xa2, 0x09, 0x01, 0x00, 0x04, 0xa2, 0x89, 0x06, 0x00, 0x38,
  0xe2, 0x08, 0x20, 0x00, 0x04, 0xa2, 0x09, 0x0b, 0x00, 0x68, 0xe2, 0x08, 0x20, 0x00, 0x01, 0xa2,
  0x89, 0x1a, 0x00, 0x68, 0x62, 0x08, 0x27, 0x00, 0x39, 0xa2, 0x89, 0x22, 0x00, 0x28, 0xe2, 0x08,
  0x27, 0x00, 0x3b, 0x02, 0x88, 0x22, 0x00, 0x2b, 0x02, 0x89, 0x25, 0x00, 0x41, 0xa2, 0x88, 0x1a,
  0x00, 0x2b, 0x62, 0x89, 0x23, 0x00, 0x39, 0xa2, 0x88, 0x1a, 0x00, 0x2d, 0x02, 0x09, 0x10, 0x00,
  0x5a, 0x02, 0x89, 0x22, 0x00, 0x2c, 0x62, 0x09, 0x03, 0x00, 0x04, 0x62, 0x89, 0x05, 0x00, 0x28,
  0xa2, 0x08, 0x20, 0x00, 0x04, 0x62, 0x89, 0x0c, 0x00, 0x58, 0xa2, 0x08, 0x20, 0x00, 0x00, 0xc2,
  0x08, 0x22, 0x00, 0x29, 0x02, 0x09, 0x20, 0x00, 0x00, 0x82, 0x88, 0x22, 0x00, 0x2b, 0x82, 0x87,
  0x25, 0x00, 0x5b, 0xa2, 0x08, 0x20, 0x00, 0x03, 0x62, 0x09, 0x26, 0x00, 0x5b, 0x02, 0x08, 0x1a,
  0x00, 0x05, 0xe2, 0x08, 0x10, 0x00, 0x2a, 0xe2, 0x08, 0x20, 0x00, 0x04, 0xa2, 0x08, 0x01, 0x00,
  0xe4, 0xa1, 0x88, 0x06, 0x00, 0x00, 0x02, 0x08, 0x1e, 0x00, 0xe4, 0xa1, 0x08, 0x0b, 0x00, 0x28,
  0x02, 0x08, 0x1e, 0x00, 0xe1, 0xa1, 0x88, 0x1a, 0x00, 0x28, 0xe2, 0x88, 0x21, 0x00, 0x01, 0xa2,
  0x88, 0x26, 0x00, 0x68, 0x02, 0x88, 0x21, 0x00, 0x03, 0x82, 0x87, 0x26, 0x00, 0x6b, 0xe2, 0x87,
  0x25, 0x00, 0xf9, 0xa1, 0x89, 0x1a, 0x00, 0x6b, 0x62, 0x09, 0x20, 0x00, 0x01, 0xa2, 0x89, 0x1a,
  0x00, 0x6d, 0x02, 0x00, 0x10, 0x00, 0x5a, 0x02, 0x80, 0x26, 0x00, 0x6c, 0x62, 0x89, 0x03, 0x00,
  0xe4, 0x61, 0x09, 0x09, 0x00, 0x58, 0xa2, 0x09, 0x1e, 0x00, 0xe4, 0x01, 0x80, 0x01, 0x00, 0x68,
  0x62, 0x09, 0x1e, 0x00, 0xe1, 0xa1, 0x89, 0x1a, 0x00, 0x6b, 0xa2, 0x07, 0x1e, 0x00, 0xe5, 0x81,
  0x02, 0x10, 0x00, 0x5a, 0x82, 0x02, 0x1e, 0x00, 0xe4, 0x61, 0x89, 0x03, 0x00, 0x5c, 0x62, 0x09,
  0x09, 0x00, 0xe0, 0x81, 0x87, 0x25, 0x00, 0x5c, 0x82, 0x82, 0x01, 0x00, 0xe0, 0x81, 0x87, 0x25,
  0x00, 0x59, 0x82, 0x87, 0x1a, 0x00, 0xe3, 0x21, 0x88, 0x25, 0x00, 0x5b, 0x02, 0x00, 0x26, 0x00,
  0x0b, 0x82, 0x82, 0x24, 0x00, 0x4d, 0x42, 0x08, 0x10, 0x00, 0x4a, 0x42, 0x88, 0x24, 0x00, 0x7c,
  0x22, 0x89, 0x08, 0x00, 0x4c, 0x22, 0x89, 0x09, 0x00, 0x78, 0xe2, 0x89, 0x24, 0x00, 0x4c, 0x42,
  0x08, 0x05, 0x00, 0x78, 0xe2, 0x89, 0x24, 0x00, 0x4b, 0xe2, 0x09, 0x1e, 0x00, 0xe1, 0x21, 0x89,
  0x1a, 0x00, 0x4a, 0x42, 0x08, 0x21, 0x00, 0x7d, 0x62, 0x02, 0x10, 0x00, 0x7a, 0x62, 0x82, 0x27,
  0x00, 0x84, 0xe2, 0x89, 0x03, 0x00, 0x7c, 0xe2, 0x09, 0x09, 0x00, 0x80, 0x02, 0x8a, 0x27, 0x00,
  0x7c, 0x62, 0x82, 0x01, 0x00, 0x80, 0x02, 0x8a, 0x27, 0x00, 0x79, 0x02, 0x8a, 0x1a, 0x00, 0x83,
  0x22, 0x88, 0x27, 0x00, 0x7b, 0x62, 0x02, 0x1f, 0x00, 0xf5, 0x41, 0x09, 0x10, 0x00, 0x0a, 0x42,
  0x09, 0x1f, 0x00, 0xf4, 0x21, 0x88, 0x08, 0x00, 0x0c, 0x22, 0x88, 0x09, 0x00, 0xf0, 0xc1, 0x87,
  0x20, 0x00, 0x0c, 0x42, 0x09, 0x05, 0x00, 0xf0, 0xc1, 0x87, 0x20, 0x00, 0x0b, 0x02, 0x0a, 0x1f,
  0x00, 0xf1, 0x21, 0x88, 0x1a, 0x00, 0x0a, 0x42, 0x09, 0x25, 0x00, 0x85, 0x22, 0x06, 0x10, 0x00,
  0x82, 0x22, 0x06, 0x28, 0x00, 0x8c, 0x02, 0x8a, 0x03, 0x00, 0x84, 0x02, 0x0a, 0x09, 0x00, 0x88,
  0x22, 0x0a, 0x28, 0x00, 0x84, 0x22, 0x86, 0x01, 0x00, 0x88, 0x22, 0x0a, 0x28, 0x00, 0x81, 0x22,
  0x8a, 0x1a, 0x00, 0x8b, 0xe2, 0x09, 0x28, 0x00, 0x83, 0x22, 0x86, 0x26, 0x00, 0x6d, 0x82, 0x07,
  0x10, 0x00, 0x7a, 0x82, 0x87, 0x26, 0x00, 0x6c, 0xe2, 0x89, 0x08, 0x00, 0x7c, 0xe2, 0x89, 0x09,
  0x00, 0x68, 0xa2, 0x89, 0x27, 0x00, 0x7c, 0x82, 0x07, 0x05, 0x00, 0x68, 0xa2, 0x89, 0x27, 0x00,
  0x7b, 0x22, 0x8a, 0x26, 0x00, 0x69, 0xe2, 0x89, 0x1a, 0x00, 0x7d, 0xc2, 0x07, 0x10, 0x00, 0x8a,
  0xc2, 0x87, 0x27, 0x00, 0x7c, 0x22, 0x8a, 0x08, 0x00, 0x8c, 0x22, 0x8a, 0x09, 0x00, 0x78, 0xe2,
  0x89, 0x28, 0x00, 0x8c, 0xc2, 0x07, 0x05, 0x00, 0x78, 0xe2, 0x89, 0x28, 0x00, 0x8b, 0x02, 0x8a,
  0x27, 0x00, 0x79, 0x22, 0x8a, 0x1a, 0x00, 0x8d, 0xe2, 0x07, 0x10, 0x00, 0x82, 0xe2, 0x87, 0x28,
  0x00, 0x8c, 0x02, 0x0a, 0x03, 0x00, 0x94, 0x02, 0x8a, 0x05, 0x00, 0x88, 0x22, 0x0a, 0x29, 0x00,
  0x94, 0x02, 0x8a, 0x0c, 0x00, 0x80, 0x22, 0x0a, 0x29, 0x00, 0x90, 0x02, 0x09, 0x23, 0x00, 0x89,
  0xe2, 0x07, 0x29, 0x00, 0x90, 0xc2, 0x88, 0x28, 0x00, 0x8b, 0x82, 0x08, 0x28, 0x00, 0x83, 0x22,
  0x0a, 0x29, 0x00, 0x93, 0x02, 0x8a, 0x24, 0x00, 0x83, 0x42, 0x0a, 0x05, 0x00, 0x95, 0x02, 0x08,
  0x10, 0x00, 0x8a, 0x02, 0x08, 0x29, 0x00, 0x94, 0x22, 0x0a, 0x01, 0x00, 0x24, 0x22, 0x8a, 0x06,
  0x00, 0x90, 0x42, 0x0a, 0x22, 0x00, 0x24, 0x22, 0x0a, 0x0b, 0x00, 0x88, 0x42, 0x0a, 0x22, 0x00,
  0x21, 0x22, 0x8a, 0x1a, 0x00, 0x88, 0x02, 0x88, 0x23, 0x00, 0x91, 0x22, 0x8a, 0x22, 0x00, 0x28,
  0x42, 0x8a, 0x23, 0x00, 0x93, 0x82, 0x88, 0x22, 0x00, 0x2b, 0xc2, 0x09, 0x28, 0x00, 0x71, 0xa2,
  0x88, 0x1a, 0x00, 0x2b, 0x02, 0x0a, 0x29, 0x00, 0x91, 0xa2, 0x88, 0x1a, 0x00, 0x2d, 0xc2, 0x09,
  0x10, 0x00, 0x82, 0xc2, 0x89, 0x22, 0x00, 0x2c, 0x02, 0x0a, 0x03, 0x00, 0x24, 0x02, 0x8a, 0x05,
  0x00, 0x28, 0xa2, 0x08, 0x22, 0x00, 0x24, 0x02, 0x8a, 0x0c, 0x00, 0x80, 0xa2, 0x08, 0x22, 0x00,
  0x20, 0xe2, 0x07, 0x24, 0x00, 0x29, 0xc2, 0x09, 0x22, 0x00, 0x20, 0x02, 0x89, 0x22, 0x00, 0x2b,
  0xc2, 0x08, 0x28, 0x00, 0x83, 0xa2, 0x08, 0x22, 0x00, 0x23, 0x02, 0x8a, 0x20, 0x00, 0x83, 0x82,
  0x08, 0x06, 0x00, 0x25, 0x42, 0x0a, 0x10, 0x00, 0x2a, 0x42, 0x0a, 0x22, 0x00, 0x24, 0xa2, 0x08,
  0x01, 0x00, 0x34, 0xa2, 0x88, 0x06, 0x00, 0x20, 0x82, 0x08, 0x23, 0x00, 0x34, 0xa2, 0x08, 0x0b,
  0x00, 0x28, 0x82, 0x08, 0x23, 0x00, 0x31, 0xa2, 0x88, 0x1a, 0x00, 0x28, 0x42, 0x0a, 0x20, 0x00,
  0x21, 0xa2, 0x88, 0x28, 0x00, 0x88, 0x82, 0x08, 0x20, 0x00, 0x23, 0xc2, 0x88, 0x28, 0x00, 0x8b,
  0x62, 0x08, 0x28, 0x00, 0x19, 0x22, 0x8a, 0x1a, 0x00, 0x8b, 0x02, 0x0a, 0x22, 0x00, 0x21, 0x22,
  0x8a, 0x1a, 0x00, 0x8d, 0x62, 0x08, 0x10, 0x00, 0x82, 0x62, 0x88, 0x28, 0x00, 0x8c, 0x02, 0x0a,
  0x03, 0x00, 0x34, 0x02, 0x8a, 0x05, 0x00, 0x88, 0x22, 0x0a, 0x23, 0x00, 0x34, 0x02, 0x8a, 0x0c,
  0x00, 0x80, 0x22, 0x0a, 0x23, 0x00, 0x30, 0xc2, 0x89, 0x1f, 0x00, 0x89, 0x62, 0x08, 0x23, 0x00,
  0x30, 0xe2, 0x87, 0x28, 0x00, 0x8b, 0x02, 0x09, 0x28, 0x00, 0x83, 0x22, 0x0a, 0x23, 0x00, 0x33,
  0x02, 0x0a, 0x1e, 0x00, 0x83, 0xc2, 0x88, 0x07, 0x00, 0x35, 0x82, 0x08, 0x10, 0x00, 0x8a, 0x82,
  0x08, 0x23, 0x00, 0x34, 0x22, 0x0a, 0x01, 0x00, 0x44, 0x22, 0x8a, 0x06, 0x00, 0x30, 0xc2, 0x08,
  0x24, 0x00, 0x44, 0x22, 0x0a, 0x0b, 0x00, 0x88, 0xc2, 0x08, 0x24, 0x00, 0x41, 0x22, 0x8a, 0x1a,
  0x00, 0x88, 0x82, 0x08, 0x29, 0x00, 0x31, 0x22, 0x8a, 0x22, 0x00, 0x28, 0xc2, 0x08, 0x29, 0x00,
  0x33, 0x02, 0x89, 0x22, 0x00, 0x2b, 0xe2, 0x08, 0x28, 0x00, 0x39, 0xa2, 0x88, 0x1a, 0x00, 0x2b,
  0x02, 0x0a, 0x23, 0x00, 0x31, 0xa2, 0x88, 0x1a, 0x00, 0x2d, 0xe2, 0x08, 0x10, 0x00, 0x82, 0xe2,
  0x88, 0x22, 0x00, 0x2c, 0x02, 0x0a, 0x03, 0x00, 0x44, 0x02, 0x8a, 0x05, 0x00, 0x28, 0xa2, 0x08,
  0x24, 0x00, 0x44, 0x02, 0x8a, 0x0c, 0x00, 0x80, 0xa2, 0x08, 0x24, 0x00, 0x40, 0x62, 0x08, 0x27,
  0x00, 0x29, 0xe2, 0x08, 0x24, 0x00, 0x40, 0xc2, 0x89, 0x22, 0x00, 0x2b, 0xe2, 0x07, 0x28, 0x00,
  0x83, 0xa2, 0x08, 0x24, 0x00, 0x43, 0x02, 0x0a, 0x1f, 0x00, 0x83, 0x02, 0x09, 0x0b, 0x00, 0x45,
  0xc2, 0x08, 0x10, 0x00, 0x2a, 0xc2, 0x08, 0x24, 0x00, 0x44, 0xa2, 0x08, 0x01, 0x00, 0xfc, 0xa1,
  0x88, 0x06, 0x00, 0x40, 0x02, 0x89, 0x1f, 0x00, 0xfc, 0xa1, 0x08, 0x0b, 0x00, 0x28, 0x02, 0x89,
  0x1f, 0x00, 0xf9, 0xa1, 0x88, 0x1a, 0x00, 0x28, 0xc2, 0x08, 0x22, 0x00, 0x41, 0xa2, 0x88, 0x28,
  0x00, 0x88, 0x02, 0x09, 0x22, 0x00, 0x43, 0xe2, 0x87, 0x28, 0x00, 0x8b, 0x02, 0x08, 0x28, 0x00,
  0x01, 0x22, 0x8a, 0x1a, 0x00, 0x8b, 0x02, 0x0a, 0x24, 0x00, 0x41, 0x22, 0x8a, 0x1a, 0x00, 0x8d,
  0x22, 0x07, 0x10, 0x00, 0x82, 0x22, 0x87, 0x28, 0x00, 0x8c, 0x02, 0x8a, 0x03, 0x00, 0xfc, 0x01,
  0x0a, 0x09, 0x00, 0x80, 0x22, 0x8a, 0x1f, 0x00, 0xfc, 0x21, 0x87, 0x01, 0x00, 0x88, 0x02, 0x8a,
  0x1f, 0x00, 0xf9, 0x21, 0x8a, 0x1a, 0x00, 0x8b, 0x82, 0x87, 0x1f, 0x00, 0xfd, 0x21, 0x00, 0x10,
  0x00, 0x82, 0x22, 0x80, 0x1f, 0x00, 0xfc, 0x01, 0x8a, 0x03, 0x00, 0x84, 0x02, 0x0a, 0x09, 0x00,
  0xf8, 0xe1, 0x07, 0x28, 0x00, 0x84, 0x22, 0x80, 0x01, 0x00, 0xf8, 0xe1, 0x07, 0x28, 0x00, 0x81,
  0xe2, 0x87, 0x1a, 0x00, 0xfb, 0x61, 0x09, 0x28, 0x00, 0x83, 0x22, 0x07, 0x1f, 0x00, 0xcb, 0x21,
  0x80, 0x24, 0x00, 0x4d, 0xa2, 0x09, 0x10, 0x00, 0x5a, 0xa2, 0x89, 0x24, 0x00, 0x4c, 0x62, 0x89,
  0x08, 0x00, 0x5c, 0x62, 0x89, 0x09, 0x00, 0x48, 0x22, 0x89, 0x25, 0x00, 0x5c, 0xa2, 0x09, 0x05,
  0x00, 0x48, 0x22, 0x89, 0x25, 0x00, 0x5b, 0x22, 0x89, 0x1f, 0x00, 0xf9, 0x61, 0x89, 0x1a, 0x00,
  0x5a, 0xa2, 0x89, 0x26, 0x00, 0x4d, 0x62, 0x07, 0x10, 0x00, 0x4a, 0x62, 0x87, 0x24, 0x00, 0x9c,
  0x22, 0x89, 0x03, 0x00, 0x4c, 0x22, 0x09, 0x09, 0x00, 0x98, 0x62, 0x8a, 0x24, 0x00, 0x4c, 0x62,
  0x87, 0x01, 0x00, 0x98, 0x62, 0x8a, 0x24, 0x00, 0x49, 0x62, 0x8a, 0x1a, 0x00, 0x9b, 0x22, 0x87,
  0x24, 0x00, 0x4b, 0x62, 0x87, 0x20, 0x00, 0x0d, 0xe2, 0x09, 0x10, 0x00, 0xda, 0xe1, 0x89, 0x20,
  0x00, 0x0c, 0x62, 0x87, 0x08, 0x00, 0xcc, 0x61, 0x87, 0x09, 0x00, 0xd8, 0x21, 0x88, 0x1c, 0x00,
  0xcc, 0xe1, 0x09, 0x05, 0x00, 0x08, 0x62, 0x87, 0x1c, 0x00, 0xcb, 0x61, 0x8a, 0x20, 0x00, 0x09,
  0x22, 0x87, 0x1a, 0x00, 0xca, 0xe1, 0x89, 0x27, 0x00, 0x9d, 0x42, 0x07, 0x10, 0x00, 0xda, 0x41,
  0x87, 0x29, 0x00, 0x9c, 0x62, 0x87, 0x03, 0x00, 0xdc, 0x61, 0x07, 0x09, 0x00, 0x98, 0x62, 0x8a,
  0x1d, 0x00, 0xdc, 0x41, 0x87, 0x01, 0x00, 0x98, 0x62, 0x8a, 0x1d, 0x00, 0xd9, 0x61, 0x8a, 0x1a,
  0x00, 0x9b, 0x22, 0x89, 0x1d, 0x00, 0xdb, 0x41, 0x87, 0x28, 0x00, 0x8d, 0xe2, 0x07, 0x10, 0x00,
  0xd2, 0xe1, 0x87, 0x28, 0x00, 0x8c, 0x42, 0x87, 0x08, 0x00, 0x4c, 0x42, 0x87, 0x09, 0x00, 0xd0,
  0x21, 0x8a, 0x24, 0x00, 0x4c, 0xe2, 0x07, 0x05, 0x00, 0x88, 0x42, 0x87, 0x24, 0x00, 0x4b, 0x62,
  0x8a, 0x28, 0x00, 0x89, 0x22, 0x89, 0x1a, 0x00, 0x4d, 0x22, 0x08, 0x10, 0x00, 0x9a, 0x22, 0x88,
  0x24, 0x00, 0x4c, 0x62, 0x8a, 0x08, 0x00, 0xd4, 0x61, 0x8a, 0x09, 0x00, 0x98, 0x22, 0x09, 0x1d,
  0x00, 0xd4, 0x21, 0x08, 0x05, 0x00, 0x48, 0x62, 0x0a, 0x1d, 0x00, 0xd3, 0x61, 0x87, 0x24, 0x00,
  0x49, 0x42, 0x87, 0x1a, 0x00, 0xd5, 0x01, 0x08, 0x10, 0x00, 0xda, 0x01, 0x08, 0x1d, 0x00, 0xd4,
  0x61, 0x07, 0x03, 0x00, 0x9c, 0x62, 0x87, 0x05, 0x00, 0xd0, 0x41, 0x87, 0x29, 0x00, 0x9c, 0x62,
  0x87, 0x0c, 0x00, 0xd8, 0x41, 0x87, 0x29, 0x00, 0x98, 0xe2, 0x88, 0x21, 0x00, 0xd1, 0x01, 0x88,
  0x29, 0x00, 0x98, 0x62, 0x08, 0x1d, 0x00, 0xd3, 0xc1, 0x89, 0x1d, 0x00, 0xdb, 0x41, 0x87, 0x29,
  0x00, 0x9b, 0x62, 0x87, 0x25, 0x00, 0xdb, 0x61, 0x0a, 0x0d, 0x00, 0x9d, 0x02, 0x09, 0x10, 0x00,
  0xd2, 0x01, 0x89, 0x29, 0x00, 0x9c, 0x42, 0x07, 0x01, 0x00, 0x74, 0x42, 0x87, 0x06, 0x00, 0x98,
  0x62, 0x0a, 0x27, 0x00, 0x74, 0x42, 0x07, 0x0b, 0x00, 0xd0, 0x61, 0x0a, 0x27, 0x00, 0x71, 0x42,
  0x87, 0x1a, 0x00, 0xd0, 0x01, 0x09, 0x23, 0x00, 0x99, 0x42, 0x87, 0x22, 0x00, 0x28, 0x62, 0x0a,
  0x23, 0x00, 0x9b, 0xc2, 0x89, 0x22, 0x00, 0x2b, 0x42, 0x8a, 0x1d, 0x00, 0x91, 0xa2, 0x88, 0x1a,
  0x00, 0x2b, 0x62, 0x87, 0x29, 0x00, 0x99, 0xa2, 0x88, 0x1a, 0x00, 0x2d, 0x42, 0x0a, 0x10, 0x00,
  0xda, 0x41, 0x8a, 0x22, 0x00, 0x2c, 0x62, 0x07, 0x03, 0x00, 0x74, 0x62, 0x87, 0x05, 0x00, 0x28,
  0xa2, 0x08, 0x27, 0x00, 0x74, 0x62, 0x87, 0x0c, 0x00, 0xd8, 0xa1, 0x08, 0x27, 0x00, 0x70, 0x02,
  0x88, 0x23, 0x00, 0x29, 0x42, 0x0a, 0x27, 0x00, 0x70, 0xe2, 0x88, 0x22, 0x00, 0x2b, 0x62, 0x88,
  0x1d, 0x00, 0xdb, 0xa1, 0x08, 0x27, 0x00, 0x73, 0x62, 0x87, 0x1c, 0x00, 0xdb, 0xc1, 0x09, 0x11,
  0x00, 0x75, 0x62, 0x0a, 0x10, 0x00, 0x2a, 0x62, 0x0a, 0x27, 0x00, 0x74, 0xa2, 0x08, 0x01, 0x00,
  0x1c, 0xa2, 0x88, 0x06, 0x00, 0x70, 0xc2, 0x89, 0x21, 0x00, 0x1c, 0xa2, 0x08, 0x0b, 0x00, 0x28,
  0xc2, 0x89, 0x21, 0x00, 0x19, 0xa2, 0x88, 0x1a, 0x00, 0x28, 0x62, 0x0a, 0x24, 0x00, 0x71, 0xa2,
  0x08, 0x1d, 0x00, 0xd0, 0xc1, 0x09, 0x24, 0x00, 0x73, 0x62, 0x08, 0x1d, 0x00, 0xd3, 0x81, 0x88,
  0x1d, 0x00, 0x21, 0x42, 0x87, 0x1a, 0x00, 0xd3, 0x61, 0x07, 0x27, 0x00, 0x71, 0x42, 0x87, 0x1a,
  0x00, 0xd5, 0x81, 0x08, 0x10, 0x00, 0xda, 0x81, 0x08, 0x1d, 0x00, 0xd4, 0x61, 0x07, 0x03, 0x00,
  0x1c, 0x62, 0x87, 0x05, 0x00, 0xd0, 0x41, 0x87, 0x21, 0x00, 0x1c, 0x62, 0x87, 0x0c, 0x00, 0xd8,
  0x41, 0x87, 0x21, 0x00, 0x18, 0x42, 0x0a, 0x20, 0x00, 0xd1, 0x81, 0x88, 0x21, 0x00, 0x18, 0x02,
  0x08, 0x1d, 0x00, 0xd3, 0xe1, 0x88, 0x1d, 0x00, 0xdb, 0x41, 0x87, 0x21, 0x00, 0x1b, 0x62, 0x87,
  0x1f, 0x00, 0xdb, 0x61, 0x08, 0x13, 0x00, 0x1d, 0xc2, 0x09, 0x10, 0x00, 0xd2, 0xc1, 0x89, 0x21,
  0x00, 0x1c, 0x42, 0x07, 0x01, 0x00, 0x3c, 0x42, 0x87, 0x06, 0x00, 0x18, 0x62, 0x88, 0x23, 0x00,
  0x3c, 0x42, 0x07, 0x0b, 0x00, 0xd0, 0x61, 0x88, 0x23, 0x00, 0x39, 0x42, 0x87, 0x1a, 0x00, 0xd0,
  0xc1, 0x89, 0x29, 0x00, 0x19, 0x42, 0x87, 0x22, 0x00, 0x28, 0x62, 0x88, 0x29, 0x00, 0x1b, 0xe2,
  0x88, 0x22, 0x00, 0x2b, 0xc2, 0x88, 0x1d, 0x00, 0x31, 0xa2, 0x88, 0x1a, 0x00, 0x2b, 0x62, 0x87,
  0x21, 0x00, 0x19, 0xa2, 0x88, 0x1a, 0x00, 0x2d, 0xc2, 0x08, 0x10, 0x00, 0xda, 0xc1, 0x88, 0x22,
  0x00, 0x2c, 0x62, 0x07, 0x03, 0x00, 0x3c, 0x62, 0x87, 0x05, 0x00, 0x28, 0xa2, 0x88, 0x23, 0x00,
  0x3c, 0x62, 0x87, 0x0c, 0x00, 0xd8, 0xa1, 0x88, 0x23, 0x00, 0x38, 0x82, 0x08, 0x29, 0x00, 0x29,
  0xc2, 0x88, 0x23, 0x00, 0x38, 0x42, 0x8a, 0x22, 0x00, 0x2b, 0x02, 0x88, 0x1d, 0x00, 0xdb, 0xa1,
  0x88, 0x23, 0x00, 0x3b, 0x62, 0x87, 0x20, 0x00, 0xdb, 0xe1, 0x08, 0x14, 0x00, 0x3d, 0x62, 0x08,
  0x10, 0x00, 0x2a, 0x62, 0x88, 0x23, 0x00, 0x3c, 0xa2, 0x08, 0x01, 0x00, 0x04, 0xa2, 0x88, 0x06,
  0x00, 0x38, 0xe2, 0x08, 0x20, 0x00, 0x04, 0xa2, 0x08, 0x0b, 0x00, 0x28, 0xe2, 0x08, 0x20, 0x00,
  0x01, 0xa2, 0x88, 0x1a, 0x00, 0x28, 0x62, 0x08, 0x27, 0x00, 0x39, 0xa2, 0x08, 0x1d, 0x00, 0xd0,
  0xe1, 0x08, 0x27, 0x00, 0x3b, 0x02, 0x08, 0x1d, 0x00, 0xd3, 0x01, 0x89, 0x1d, 0x00, 0x41, 0x42,
  0x87, 0x1a, 0x00, 0xd3, 0x61, 0x87, 0x23, 0x00, 0x39, 0x42, 0x87, 0x1a, 0x00, 0xd5, 0xa1, 0x07,
  0x10, 0x00, 0xda, 0xa1, 0x07, 0x1d, 0x00, 0xd4, 0x61, 0x87, 0x03, 0x00, 0x04, 0x62, 0x07, 0x09,
  0x00, 0xd8, 0x41, 0x07, 0x20, 0x00, 0x04, 0xa2, 0x87, 0x01, 0x00, 0xd0, 0x61, 0x07, 0x20, 0x00,
  0x01, 0x42, 0x87, 0x1a, 0x00, 0xd3, 0xe1, 0x07, 0x20, 0x00, 0x05, 0x02, 0x07, 0x10, 0x00, 0xda,
  0x01, 0x07, 0x20, 0x00, 0x04, 0x62, 0x87, 0x03, 0x00, 0xdc, 0x61, 0x07, 0x09, 0x00, 0x00, 0x02,
  0x88, 0x1d, 0x00, 0xdc, 0x01, 0x87, 0x01, 0x00, 0x00, 0x02, 0x88, 0x1d, 0x00, 0xd9, 0x01, 0x88,
  0x1a, 0x00, 0x03, 0x02, 0x8a, 0x1d, 0x00, 0xdb, 0xa1, 0x87, 0x20, 0x00, 0x0b, 0x02, 0x87, 0x25,
  0x00, 0x5d, 0x22, 0x0a, 0x10, 0x00, 0xc2, 0x21, 0x8a, 0x25, 0x00, 0x5c, 0x02, 0x87, 0x08, 0x00,
  0xec, 0x01, 0x87, 0x09, 0x00, 0xc0, 0x61, 0x89, 0x1e, 0x00, 0xec, 0x21, 0x0a, 0x05, 0x00, 0x58,
  0x02, 0x87, 0x1e, 0x00, 0xeb, 0x61, 0x09, 0x20, 0x00, 0x01, 0xa2, 0x87, 0x1a, 0x00, 0xea, 0x21,
  0x8a, 0x28, 0x00, 0x8d, 0xe2, 0x06, 0x10, 0x00, 0x5a, 0xe2, 0x86, 0x28, 0x00, 0x8c, 0x62, 0x89,
  0x03, 0x00, 0xc4, 0x61, 0x09, 0x09, 0x00, 0x58, 0x22, 0x0a, 0x1c, 0x00, 0xc4, 0xe1, 0x86, 0x01,
  0x00, 0x88, 0x62, 0x09, 0x1c, 0x00, 0xc1, 0x21, 0x8a, 0x1a, 0x00, 0x8b, 0x22, 0x08, 0x1c, 0x00,
  0xc3, 0xe1, 0x86, 0x1c, 0x00, 0xcd, 0x21, 0x09, 0x10, 0x00, 0xba, 0x21, 0x89, 0x1c, 0x00, 0xcc,
  0xe1, 0x86, 0x08, 0x00, 0x0c, 0xe2, 0x86, 0x09, 0x00, 0xb8, 0x21, 0x87, 0x20, 0x00, 0x0c, 0x22,
  0x09, 0x05, 0x00, 0xc8, 0xe1, 0x86, 0x20, 0x00, 0x0b, 0x22, 0x8a, 0x1c, 0x00, 0xc9, 0x21, 0x88,
  0x1a, 0x00, 0x0a, 0x22, 0x89, 0x24, 0x00, 0x4d, 0xc2, 0x06, 0x10, 0x00, 0x8a, 0xc2, 0x86, 0x24,
  0x00, 0x4c, 0x22, 0x8a, 0x03, 0x00, 0xbc, 0x21, 0x0a, 0x09, 0x00, 0x88, 0x22, 0x89, 0x1b, 0x00,
  0xbc, 0xc1, 0x86, 0x01, 0x00, 0x48, 0x22, 0x8a, 0x1b, 0x00, 0xb9, 0x21, 0x89, 0x1a, 0x00, 0x4b,
  0x02, 0x87, 0x1b, 0x00, 0xbb, 0xc1, 0x06, 0x1d, 0x00, 0xd5, 0x01, 0x08, 0x10, 0x00, 0xb2, 0x01,
  0x08, 0x1d, 0x00, 0xd4, 0xc1, 0x86, 0x08, 0x00, 0xc4, 0xc1, 0x86, 0x09, 0x00, 0xb0, 0x41, 0x07,
  0x1c, 0x00, 0xc4, 0x01, 0x08, 0x05, 0x00, 0xd0, 0xc1, 0x06, 0x1c, 0x00, 0xc3, 0x21, 0x09, 0x1d,
  0x00, 0xd1, 0x01, 0x87, 0x1a, 0x00, 0xc5, 0x21, 0x07, 0x10, 0x00, 0x4a, 0x22, 0x07, 0x1c, 0x00,
  0xc4, 0x21, 0x89, 0x08, 0x00, 0xb4, 0x21, 0x89, 0x09, 0x00, 0x48, 0x02, 0x07, 0x1b, 0x00, 0xb4,
  0x21, 0x07, 0x05, 0x00, 0xc0, 0x21, 0x09, 0x1b, 0x00, 0xb3, 0xe1, 0x06, 0x1c, 0x00, 0xc1, 0xc1,
  0x86, 0x1a, 0x00, 0xb5, 0x01, 0x09, 0x10, 0x00, 0xba, 0x01, 0x09, 0x1b, 0x00, 0xb4, 0xe1, 0x06,
  0x03, 0x00, 0x4c, 0xe2, 0x86, 0x05, 0x00, 0x88, 0xc2, 0x86, 0x24, 0x00, 0x4c, 0xe2, 0x86, 0x0c,
  0x00, 0xb8, 0x21, 0x8a, 0x24, 0x00, 0x48, 0xc2, 0x08, 0x22, 0x00, 0x89, 0x02, 0x89, 0x24, 0x00,
  0x48, 0x82, 0x88, 0x28, 0x00, 0x8b, 0x42, 0x8a, 0x1b, 0x00, 0xbb, 0x21, 0x8a, 0x24, 0x00, 0x4b,
  0xe2, 0x86, 0x1e, 0x00, 0xbb, 0x21, 0x89, 0x15, 0x00, 0x4d, 0xe2, 0x08, 0x10, 0x00, 0x8a, 0xe2,
  0x88, 0x24, 0x00, 0x4c, 0x22, 0x0a, 0x01, 0x00, 0x94, 0x22, 0x8a, 0x06, 0x00, 0xb0, 0x21, 0x09,
  0x29, 0x00, 0x94, 0x22, 0x0a, 0x0b, 0x00, 0x88, 0xc2, 0x06, 0x29, 0x00, 0x91, 0x22, 0x8a, 0x1a,
  0x00, 0x88, 0xe2, 0x88, 0x21, 0x00, 0xb1, 0x21, 0x8a, 0x22, 0x00, 0x28, 0xc2, 0x86, 0x21, 0x00,
  0xb3, 0x41, 0x8a, 0x22, 0x00, 0x2b, 0x62, 0x8a, 0x1b, 0x00, 0x99, 0xa2, 0x88, 0x1a, 0x00, 0x2b,
  0xe2, 0x06, 0x1b, 0x00, 0xb1, 0xa1, 0x88, 0x1a, 0x00, 0x2d, 0x62, 0x0a, 0x10, 0x00, 0xba, 0x61,
  0x8a, 0x22, 0x00, 0x2c, 0xe2, 0x06, 0x03, 0x00, 0x94, 0xe2, 0x86, 0x05, 0x00, 0x48, 0xa2, 0x08,
  0x29, 0x00, 0x94, 0xe2, 0x86, 0x0c, 0x00, 0xb8, 0x21, 0x09, 0x29, 0x00, 0x90, 0x02, 0x09, 0x23,
  0x00, 0x49, 0x62, 0x0a, 0x29, 0x00, 0x90, 0xc2, 0x88, 0x24, 0x00, 0x4b, 0x82, 0x88, 0x1b, 0x00,
  0xbb, 0x21, 0x09, 0x29, 0x00, 0x93, 0xe2, 0x86, 0x20, 0x00, 0xbb, 0x41, 0x0a, 0x16, 0x00, 0x95,
  0xc2, 0x06, 0x10, 0x00, 0x4a, 0xc2, 0x06, 0x29, 0x00, 0x94, 0x22, 0x09, 0x01, 0x00, 0x24, 0x22,
  0x89, 0x06, 0x00, 0x28, 0x42, 0x0a, 0x22, 0x00, 0x24, 0x22, 0x09, 0x0b, 0x00, 0x48, 0xa2, 0x08,
  0x22, 0x00, 0x21, 0x22, 0x89, 0x1a, 0x00, 0x48, 0xc2, 0x86, 0x23, 0x00, 0x29, 0x22, 0x89, 0x28,
  0x00, 0x88, 0xa2, 0x88, 0x23, 0x00, 0x2b, 0x82, 0x88, 0x28, 0x00, 0x8b, 0xc2, 0x89, 0x1b, 0x00,
  0x71, 0x22, 0x8a, 0x1a, 0x00, 0x8b, 0xe2, 0x86, 0x22, 0x00, 0x29, 0x22, 0x8a, 0x1a, 0x00, 0x8d,
  0xc2, 0x09, 0x10, 0x00, 0xba, 0xc1, 0x89, 0x28, 0x00, 0x8c, 0xe2, 0x06, 0x03, 0x00, 0x24, 0xe2,
  0x86, 0x05, 0x00, 0x90, 0x22, 0x0a, 0x22, 0x00, 0x24, 0xe2, 0x86, 0x0c, 0x00, 0xb8, 0x41, 0x0a,
  0x22, 0x00, 0x20, 0x62, 0x0a, 0x24, 0x00, 0x91, 0xc2, 0x09, 0x22, 0x00, 0x20, 0x02, 0x09, 0x29,
  0x00, 0x93, 0xc2, 0x88, 0x1b, 0x00, 0xbb, 0x41, 0x0a, 0x22, 0x00, 0x23, 0xe2, 0x06, 0x20, 0x00,
  0xbb, 0x81, 0x08, 0x17, 0x00, 0x25, 0xa2, 0x08, 0x10, 0x00, 0x92, 0xa2, 0x08, 0x22, 0x00, 0x24,
  0x42, 0x0a, 0x01, 0x00, 0x34, 0x42, 0x8a, 0x06, 0x00, 0x88, 0x82, 0x08, 0x23, 0x00, 0x34, 0x42,
  0x0a, 0x0b, 0x00, 0x90, 0x22, 0x0a, 0x23, 0x00, 0x31, 0x42, 0x8a, 0x1a, 0x00, 0x90, 0xa2, 0x08,
  0x1b, 0x00, 0x89, 0x42, 0x8a, 0x24, 0x00, 0x48, 0x22, 0x0a, 0x1b, 0x00, 0x8b, 0xc2, 0x88, 0x24,
  0x00, 0x4b, 0x62, 0x88, 0x1b, 0x00, 0x19, 0x22, 0x89, 0x1a, 0x00, 0x4b, 0xe2, 0x86, 0x28, 0x00,
  0x89, 0x22, 0x89, 0x1a, 0x00, 0x4d, 0x62, 0x08, 0x10, 0x00, 0xba, 0x61, 0x88, 0x24, 0x00, 0x4c,
  0xe2, 0x06, 0x03, 0x00, 0x34, 0xe2, 0x86, 0x05, 0x00, 0x20, 0x22, 0x09, 0x23, 0x00, 0x34, 0xe2,
  0x86, 0x0c, 0x00, 0xb8, 0x81, 0x08, 0x23, 0x00, 0x30, 0xc2, 0x89, 0x29, 0x00, 0x21, 0x62, 0x08,
  0x23, 0x00, 0x30, 0x62, 0x0a, 0x22, 0x00, 0x23, 0x02, 0x89, 0x1b, 0x00, 0xbb, 0x81, 0x08, 0x23,
  0x00, 0x33, 0xe2, 0x86, 0x1c, 0x00, 0xbb, 0xc1, 0x08, 0x18, 0x00, 0x35, 0x22, 0x0a, 0x10, 0x00,
  0x22, 0x22, 0x0a, 0x23, 0x00, 0x34, 0x82, 0x08, 0x01, 0x00, 0x44, 0x82, 0x88, 0x06, 0x00, 0x48,
  0xc2, 0x08, 0x24, 0x00, 0x44, 0x82, 0x08, 0x0b, 0x00, 0x20, 0x22, 0x09, 0x24, 0x00, 0x41, 0x82,
  0x88, 0x1a, 0x00, 0x20, 0x22, 0x8a, 0x22, 0x00, 0x49, 0x82, 0x08, 0x29, 0x00, 0x90, 0x22, 0x89,
  0x22, 0x00, 0x4b, 0x02, 0x09, 0x29, 0x00, 0x93, 0xe2, 0x88, 0x1b, 0x00, 0x39, 0x42, 0x8a, 0x1a,
  0x00, 0x93, 0xe2, 0x86, 0x24, 0x00, 0x49, 0x42, 0x8a, 0x1a, 0x00, 0x95, 0x82, 0x07, 0x10, 0x00,
  0xba, 0x81, 0x07, 0x29, 0x00, 0x94, 0xe2, 0x86, 0x03, 0x00, 0x44, 0xe2, 0x06, 0x09, 0x00, 0xb8,
  0x41, 0x0a, 0x24, 0x00, 0x44, 0x82, 0x87, 0x01, 0x00, 0x90, 0xe2, 0x06, 0x24, 0x00, 0x41, 0x42,
  0x8a, 0x1a, 0x00, 0x93, 0x02, 0x08, 0x24, 0x00, 0x45, 0x82, 0x09, 0x10, 0x00, 0x02, 0x82, 0x09,
  0x24, 0x00, 0x44, 0x02, 0x88, 0x03, 0x00, 0xbc, 0x01, 0x08, 0x09, 0x00, 0x00, 0x02, 0x89, 0x1b,
  0x00, 0xbc, 0x81, 0x89, 0x01, 0x00, 0x40, 0x02, 0x88, 0x1b, 0x00, 0xb9, 0x01, 0x89, 0x1a, 0x00,
  0x43, 0x62, 0x87, 0x1b, 0x00, 0xbb, 0x81, 0x87, 0x1c, 0x00, 0xcb, 0x81, 0x89, 0x1e, 0x00, 0xed,
  0x41, 0x07, 0x10, 0x00, 0x62, 0x42, 0x87, 0x1e, 0x00, 0xec, 0x81, 0x89, 0x08, 0x00, 0xe4, 0x81,
  0x89, 0x09, 0x00, 0x60, 0xa2, 0x07, 0x1e, 0x00, 0xe4, 0x41, 0x07, 0x05, 0x00, 0xe8, 0x81, 0x09,
  0x1e, 0x00, 0xe3, 0xa1, 0x07, 0x24, 0x00, 0x41, 0x82, 0x87, 0x1a, 0x00, 0xe2, 0x41, 0x07, 0x1d,
  0x00, 0xd5, 0x41, 0x08, 0x10, 0x00, 0xea, 0x41, 0x08, 0x1d, 0x00, 0xd4, 0xa1, 0x87, 0x03, 0x00,
  0x64, 0xa2, 0x07, 0x09, 0x00, 0xe8, 0x41, 0x07, 0x26, 0x00, 0x64, 0x42, 0x88, 0x01, 0x00, 0xd0,
  0xa1, 0x07, 0x26, 0x00, 0x61, 0x42, 0x87, 0x1a, 0x00, 0xd3, 0x21, 0x07, 0x26, 0x00, 0x63, 0x42,
  0x88, 0x20, 0x00, 0x0d, 0x02, 0x07, 0x10, 0x00, 0x12, 0x02, 0x87, 0x20, 0x00, 0x0c, 0x42, 0x88,
  0x08, 0x00, 0xcc, 0x41, 0x88, 0x09, 0x00, 0x10, 0x22, 0x88, 0x1c, 0x00, 0xcc, 0x01, 0x07, 0x05,
  0x00, 0x08, 0x42, 0x88, 0x1c, 0x00, 0xcb, 0x41, 0x87, 0x20, 0x00, 0x09, 0x22, 0x87, 0x1a, 0x00,
  0xca, 0x01, 0x07, 0x1c, 0x00, 0xc5, 0x41, 0x09, 0x10, 0x00, 0xd2, 0x41, 0x09, 0x1c, 0x00, 0xc4,
  0x41, 0x87, 0x03, 0x00, 0x14, 0x42, 0x07, 0x09, 0x00, 0xd0, 0x01, 0x07, 0x21, 0x00, 0x14, 0x42,
  0x89, 0x01, 0x00, 0xc0, 0x41, 0x07, 0x21, 0x00, 0x11, 0x02, 0x87, 0x1a, 0x00, 0xc3, 0x81, 0x09,
  0x21, 0x00, 0x13, 0x42, 0x09, 0x29, 0x00, 0x95, 0x02, 0x09, 0x10, 0x00, 0x52, 0x02, 0x09, 0x29,
  0x00, 0x94, 0x42, 0x89, 0x08, 0x00, 0x64, 0x42, 0x89, 0x09, 0x00, 0x50, 0x42, 0x0a, 0x26, 0x00,
  0x64, 0x02, 0x09, 0x05, 0x00, 0x90, 0x42, 0x09, 0x26, 0x00, 0x63, 0x02, 0x07, 0x29, 0x00, 0x91,
  0x82, 0x89, 0x1a, 0x00, 0x65, 0x22, 0x08, 0x10, 0x00, 0xc2, 0x21, 0x08, 0x26, 0x00, 0x64, 0x02,
  0x87, 0x08, 0x00, 0x54, 0x02, 0x87, 0x09, 0x00, 0xc0, 0x81, 0x09, 0x25, 0x00, 0x54, 0x22, 0x08,
  0x05, 0x00, 0x60, 0x02, 0x07, 0x25, 0x00, 0x53, 0x42, 0x08, 0x26, 0x00, 0x61, 0x42, 0x89, 0x1a,
  0x00, 0x55, 0xe2, 0x08, 0x10, 0x00, 0x12, 0xe2, 0x08, 0x25, 0x00, 0x54, 0x42, 0x08, 0x03, 0x00,
  0xc4, 0x41, 0x88, 0x05, 0x00, 0xd0, 0x41, 0x09, 0x1c, 0x00, 0xc4, 0x41, 0x88, 0x0c, 0x00, 0x10,
  0x42, 0x07, 0x1c, 0x00, 0xc0, 0x61, 0x08, 0x27, 0x00, 0xd1, 0xe1, 0x08, 0x1c, 0x00, 0xc0, 0xc1,
  0x09, 0x1d, 0x00, 0xd3, 0x61, 0x0a, 0x21, 0x00, 0x13, 0x42, 0x07, 0x1c, 0x00, 0xc3, 0x41, 0x08,
  0x1e, 0x00, 0x13, 0x02, 0x87, 0x04, 0x00, 0xc5, 0x21, 0x09, 0x10, 0x00, 0xd2, 0x21, 0x09, 0x1c,
  0x00, 0xc4, 0x41, 0x07, 0x01, 0x00, 0x9c, 0x42, 0x87, 0x06, 0x00, 0x50, 0x02, 0x87, 0x29, 0x00,
  0x9c, 0x42, 0x07, 0x0b, 0x00, 0xd0, 0x41, 0x89, 0x29, 0x00, 0x99, 0x42, 0x87, 0x1a, 0x00, 0xd0,
  0x21, 0x89, 0x28, 0x00, 0x51, 0x42, 0x07, 0x22, 0x00, 0x20, 0x42, 0x89, 0x28, 0x00, 0x53, 0x62,
  0x0a, 0x22, 0x00, 0x23, 0xc2, 0x06, 0x21, 0x00, 0xb1, 0x81, 0x88, 0x1a, 0x00, 0x23, 0x42, 0x08,
  0x25, 0x00, 0x51, 0x82, 0x88, 0x1a, 0x00, 0x25, 0xc2, 0x06, 0x10, 0x00, 0x12, 0xc2, 0x06, 0x22,
  0x00, 0x24, 0x42, 0x08, 0x03, 0x00, 0x9c, 0x42, 0x88, 0x05, 0x00, 0xc0, 0x81, 0x88, 0x29, 0x00,
  0x9c, 0x42, 0x88, 0x0c, 0x00, 0x10, 0x02, 0x87, 0x29, 0x00, 0x98, 0xe2, 0x88, 0x21, 0x00, 0xc1,
  0xc1, 0x86, 0x29, 0x00, 0x98, 0x62, 0x08, 0x1c, 0x00, 0xc3, 0xc1, 0x09, 0x21, 0x00, 0x13, 0x02,
  0x87, 0x29, 0x00, 0x9b, 0x42, 0x88, 0x1c, 0x00, 0x13, 0x62, 0x8a, 0x05, 0x00, 0x9d, 0x42, 0x09,
  0x10, 0x00, 0xc2, 0x41, 0x89, 0x29, 0x00, 0x9c, 0x02, 0x07, 0x01, 0x00, 0x74, 0x02, 0x87, 0x06,
  0x00, 0x20, 0x62, 0x0a, 0x27, 0x00, 0x74, 0x02, 0x07, 0x0b, 0x00, 0xc0, 0x81, 0x08, 0x27, 0x00,
  0x71, 0x02, 0x87, 0x1a, 0x00, 0xc0, 0x41, 0x89, 0x24, 0x00, 0x21, 0x02, 0x07, 0x1d, 0x00, 0xd0,
  0x81, 0x88, 0x24, 0x00, 0x23, 0xc2, 0x09, 0x1d, 0x00, 0xd3, 0xa1, 0x08, 0x21, 0x00, 0x29, 0x42,
  0x87, 0x1a, 0x00, 0xd3, 0x41, 0x08, 0x22, 0x00, 0x21, 0x42, 0x87, 0x1a, 0x00, 0xd5, 0xa1, 0x08,
  0x10, 0x00, 0x12, 0xa2, 0x08, 0x1d, 0x00, 0xd4, 0x41, 0x08, 0x03, 0x00, 0x74, 0x42, 0x88, 0x05,
  0x00, 0x98, 0x42, 0x07, 0x27, 0x00, 0x74, 0x42, 0x88, 0x0c, 0x00, 0x10, 0x62, 0x0a, 0x27, 0x00,
  0x70, 0xc2, 0x86, 0x23, 0x00, 0x99, 0xa2, 0x08, 0x27, 0x00, 0x70, 0xe2, 0x88, 0x29, 0x00, 0x9b,
  0x62, 0x08, 0x21, 0x00, 0x13, 0x62, 0x0a, 0x27, 0x00, 0x73, 0x42, 0x08, 0x24, 0x00, 0x13, 0xc2,
  0x09, 0x07, 0x00, 0x75, 0x82, 0x08, 0x10, 0x00, 0x9a, 0x82, 0x08, 0x27, 0x00, 0x74, 0x62, 0x0a,
  0x01, 0x00, 0x1c, 0x62, 0x8a, 0x06, 0x00, 0xd0, 0xc1, 0x89, 0x21, 0x00, 0x1c, 0x62, 0x0a, 0x0b,
  0x00, 0x98, 0x42, 0x87, 0x21, 0x00, 0x19, 0x62, 0x8a, 0x1a, 0x00, 0x98, 0x82, 0x08, 0x25, 0x00,
  0xd1, 0x61, 0x0a, 0x1c, 0x00, 0xc0, 0x41, 0x07, 0x25, 0x00, 0xd3, 0x61, 0x08, 0x1c, 0x00, 0xc3,
  0x21, 0x0a, 0x21, 0x00, 0x89, 0x02, 0x87, 0x1a, 0x00, 0xc3, 0x41, 0x08, 0x1d, 0x00, 0xd1, 0x01,
  0x87, 0x1a, 0x00, 0xc5, 0x21, 0x0a, 0x10, 0x00, 0x12, 0x22, 0x0a, 0x1c, 0x00, 0xc4, 0x41, 0x08,
  0x03, 0x00, 0x1c, 0x42, 0x88, 0x05, 0x00, 0x70, 0x02, 0x87, 0x21, 0x00, 0x1c, 0x42, 0x88, 0x0c,
  0x00, 0x10, 0xc2, 0x89, 0x21, 0x00, 0x18, 0xa2, 0x08, 0x1b, 0x00, 0x71, 0x22, 0x8a, 0x21, 0x00,
  0x18, 0xc2, 0x06, 0x27, 0x00, 0x73, 0xe2, 0x08, 0x21, 0x00, 0x13, 0xc2, 0x89, 0x21, 0x00, 0x1b,
  0x42, 0x88, 0x20, 0x00, 0x13, 0x62, 0x08, 0x08, 0x00, 0x1d, 0x42, 0x07, 0x10, 0x00, 0x72, 0x42,
  0x87, 0x21, 0x00, 0x1c, 0xc2, 0x09, 0x01, 0x00, 0x3c, 0xc2, 0x89, 0x06, 0x00, 0xc0, 0x61, 0x88,
  0x23, 0x00, 0x3c, 0xc2, 0x09, 0x0b, 0x00, 0x70, 0x02, 0x87, 0x23, 0x00, 0x39, 0xc2, 0x89, 0x1a,
  0x00, 0x70, 0x42, 0x07, 0x22, 0x00, 0xc1, 0xc1, 0x89, 0x29, 0x00, 0x98, 0x02, 0x07, 0x22, 0x00,
  0xc3, 0xe1, 0x88, 0x29, 0x00, 0x9b, 0x22, 0x09, 0x21, 0x00, 0x49, 0x62, 0x8a, 0x1a, 0x00, 0x9b,
  0x42, 0x08, 0x1c, 0x00, 0xc1, 0x61, 0x8a, 0x1a, 0x00, 0x9d, 0xe2, 0x07, 0x10, 0x00, 0x12, 0xe2,
  0x87, 0x29, 0x00, 0x9c, 0x42, 0x88, 0x03, 0x00, 0x3c, 0x42, 0x08, 0x09, 0x00, 0x10, 0x62, 0x8a,
  0x23, 0x00, 0x3c, 0xe2, 0x87, 0x01, 0x00, 0x98, 0x42, 0x88, 0x23, 0x00, 0x39, 0x62, 0x8a, 0x1a,
  0x00, 0x9b, 0x02, 0x89, 0x23, 0x00, 0x3d, 0xc2, 0x07, 0x10, 0x00, 0x42, 0xc2, 0x87, 0x23, 0x00,
  0x3c, 0x02, 0x89, 0x03, 0x00, 0x14, 0x02, 0x09, 0x09, 0x00, 0x40, 0xe2, 0x08, 0x21, 0x00, 0x14,
  0xc2, 0x87, 0x01, 0x00, 0x38, 0x02, 0x09, 0x21, 0x00, 0x11, 0xe2, 0x88, 0x1a, 0x00, 0x3b, 0xe2,
  0x06, 0x21, 0x00, 0x13, 0xe2, 0x87, 0x20, 0x00, 0x13, 0xc2, 0x07, 0x1e, 0x00, 0xe5, 0x41, 0x0a,
  0x10, 0x00, 0xf2, 0x41, 0x0a, 0x1e, 0x00, 0xe4, 0xc1, 0x87, 0x08, 0x00, 0x0c, 0xc2, 0x87, 0x09,
  0x00, 0xf0, 0x81, 0x87, 0x20, 0x00, 0x0c, 0x42, 0x0a, 0x05, 0x00, 0xe0, 0xc1, 0x87, 0x20, 0x00,
  0x0b, 0x82, 0x87, 0x23, 0x00, 0x39, 0x22, 0x88, 0x1a, 0x00, 0x0a, 0x42, 0x0a, 0x29, 0x00, 0x95,
  0xa2, 0x09, 0x10, 0x00, 0xe2, 0xa1, 0x09, 0x29, 0x00, 0x94, 0x82, 0x87, 0x03, 0x00, 0xf4, 0x81,
  0x07, 0x09, 0x00, 0xe0, 0x41, 0x0a, 0x1f, 0x00, 0xf4, 0xa1, 0x89, 0x01, 0x00, 0x90, 0x82, 0x07,
  0x1f, 0x00, 0xf1, 0x41, 0x8a, 0x1a, 0x00, 0x93, 0x42, 0x08, 0x1f, 0x00, 0xf3, 0xa1, 0x89, 0x1c,
  0x00, 0xcd, 0x81, 0x09, 0x10, 0x00, 0x6a, 0x82, 0x89, 0x1c, 0x00, 0xcc, 0xa1, 0x89, 0x08, 0x00,
  0x14, 0xa2, 0x89, 0x09, 0x00, 0x68, 0x22, 0x07, 0x21, 0x00, 0x14, 0x82, 0x09, 0x05, 0x00, 0xc8,
  0xa1, 0x09, 0x21, 0x00, 0x13, 0x42, 0x8a, 0x1c, 0x00, 0xc9, 0x41, 0x88, 0x1a, 0x00, 0x12, 0x82,
  0x09, 0x26, 0x00, 0x65, 0xe2, 0x09, 0x10, 0x00, 0x92, 0xe2, 0x09, 0x26, 0x00, 0x64, 0x42, 0x8a,
  0x03, 0x00, 0x6c, 0x42, 0x0a, 0x09, 0x00, 0x90, 0x82, 0x89, 0x26, 0x00, 0x6c, 0xe2, 0x89, 0x01,
  0x00, 0x60, 0x42, 0x8a, 0x26, 0x00, 0x69, 0x82, 0x89, 0x1a, 0x00, 0x63, 0xc2, 0x87, 0x26, 0x00,
  0x6b, 0xe2, 0x89, 0x29, 0x00, 0x9d, 0xe2, 0x08, 0x10, 0x00, 0x7a, 0xe2, 0x88, 0x29, 0x00, 0x9c,
  0xe2, 0x89, 0x08, 0x00, 0xf4, 0xe1, 0x89, 0x09, 0x00, 0x78, 0x62, 0x0a, 0x1f, 0x00, 0xf4, 0xe1,
  0x08, 0x05, 0x00, 0x98, 0xe2, 0x09, 0x1f, 0x00, 0xf3, 0x81, 0x89, 0x29, 0x00, 0x99, 0xc2, 0x87,
  0x1a, 0x00, 0xf5, 0x21, 0x07, 0x10, 0x00, 0x62, 0x22, 0x07, 0x1f, 0x00, 0xf4, 0x81, 0x89, 0x08,
  0x00, 0x7c, 0x82, 0x89, 0x09, 0x00, 0x60, 0xc2, 0x87, 0x27, 0x00, 0x7c, 0x22, 0x07, 0x05, 0x00,
  0xf0, 0x81, 0x89, 0x27, 0x00, 0x7b, 0xa2, 0x09, 0x1f, 0x00, 0xf1, 0xe1, 0x89, 0x1a, 0x00, 0x7d,
  0x22, 0x09, 0x10, 0x00, 0x6a, 0x22, 0x89, 0x27, 0x00, 0x7c, 0xa2, 0x09, 0x03, 0x00, 0x64, 0xa2,
  0x89, 0x05, 0x00, 0x90, 0xe2, 0x09, 0x26, 0x00, 0x64, 0xa2, 0x89, 0x0c, 0x00, 0x68, 0x42, 0x0a,
  0x26, 0x00, 0x60, 0x22, 0x8a, 0x22, 0x00, 0x91, 0x22, 0x09, 0x26, 0x00, 0x60, 0xa2, 0x08, 0x29,
  0x00, 0x93, 0xc2, 0x86, 0x26, 0x00, 0x6b, 0x42, 0x0a, 0x26, 0x00, 0x63, 0xa2, 0x89, 0x20, 0x00,
  0x0b, 0x82, 0x89, 0x0b, 0x00, 0x63, 0x42, 0x89, 0x20, 0x00, 0x51, 0x82, 0x89, 0x1a, 0x00, 0x65,
  0x42, 0x09, 0x10, 0x00, 0x6a, 0x42, 0x09, 0x26, 0x00, 0x64, 0xa2, 0x09, 0x03, 0x00, 0x94, 0xa2,
  0x89, 0x05, 0x00, 0xb0, 0x81, 0x09, 0x29, 0x00, 0x94, 0xa2, 0x89, 0x0c, 0x00, 0x68, 0xc2, 0x06,
  0x29, 0x00, 0x90, 0x22, 0x89, 0x28, 0x00, 0xb1, 0x41, 0x09, 0x29, 0x00, 0x90, 0x22, 0x0a, 0x1b,
  0x00, 0xb3, 0xa1, 0x88, 0x26, 0x00, 0x6b, 0xc2, 0x06, 0x29, 0x00, 0x93, 0xa2, 0x09, 0x21, 0x00,
  0x13, 0x42, 0x0a, 0x0c, 0x00, 0x93, 0x82, 0x08, 0x21, 0x00, 0x69, 0x42, 0x8a, 0x1a, 0x00, 0x95,
  0xa2, 0x09, 0x10, 0x00, 0xb2, 0xa1, 0x09, 0x29, 0x00, 0x94, 0xc2, 0x06, 0x03, 0x00, 0x2c, 0xc2,
  0x86, 0x05, 0x00, 0x60, 0x42, 0x8a, 0x22, 0x00, 0x2c, 0xc2, 0x86, 0x0c, 0x00, 0xb0, 0x81, 0x89,
  0x22, 0x00, 0x28, 0x42, 0x89, 0x24, 0x00, 0x61, 0xa2, 0x89, 0x22, 0x00, 0x28, 0x22, 0x09, 0x26,
  0x00, 0x63, 0x22, 0x0a, 0x1b, 0x00, 0xb3, 0x81, 0x89, 0x22, 0x00, 0x2b, 0xc2, 0x86, 0x23, 0x00,
  0x3b, 0xa2, 0x08, 0x0e, 0x00, 0x2b, 0x42, 0x87, 0x23, 0x00, 0x39, 0xa2, 0x88, 0x1a, 0x00, 0x2d,
  0xe2, 0x08, 0x10, 0x00, 0xb2, 0xe1, 0x88, 0x22, 0x00, 0x2c, 0xc2, 0x06, 0x03, 0x00, 0x64, 0xc2,
  0x86, 0x05, 0x00, 0x88, 0xa2, 0x08, 0x26, 0x00, 0x64, 0xc2, 0x86, 0x0c, 0x00, 0xb0, 0x21, 0x0a,
  0x26, 0x00, 0x60, 0xa2, 0x09, 0x25, 0x00, 0x89, 0xe2, 0x08, 0x26, 0x00, 0x60, 0x42, 0x89, 0x28,
  0x00, 0x8b, 0x22, 0x09, 0x1b, 0x00, 0xb3, 0x21, 0x0a, 0x26, 0x00, 0x63, 0xc2, 0x86, 0x1c, 0x00,
  0xcb, 0x81, 0x89, 0x10, 0x00, 0x63, 0x02, 0x87, 0x1c, 0x00, 0xc8, 0xa1, 0x89, 0x0a, 0x00, 0xb1,
  0x81, 0x89, 0x1c, 0x00, 0xc8, 0xa1, 0x09, 0x1b, 0x00, 0xb3, 0x41, 0x89, 0x1c, 0x00, 0xcb, 0xc1,
  0x86, 0x29, 0x00, 0x9b, 0xa2, 0x09, 0x1f, 0x00, 0xf0, 0x01, 0x07, 0x1d, 0x00, 0x68, 0x82, 0x88,
  0x0f, 0x00, 0x21, 0xc2, 0x87, 0x26, 0x00, 0x68, 0xe2, 0x03, 0x22, 0x00, 0x23, 0x22, 0x88, 0x26,
  0x00
};
struct constant_row { uint16_t reg; uint8_t value[32]; };
static const struct constant_row fixed_constants[OS7_CONSTANTS] = {
  {8, {0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {9, {0x51, 0x63, 0xca, 0x06, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x51, 0x63, 0xca, 0x06, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {10, {0xc6, 0x9d, 0xc1, 0x0f, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xc6, 0x9d, 0xc1, 0x0f, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {11, {0x67, 0x29, 0x29, 0x14, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x67, 0x29, 0x29, 0x14, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {12, {0xcc, 0xa1, 0x0c, 0x24, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xcc, 0xa1, 0x0c, 0x24, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {13, {0xbe, 0x85, 0x31, 0x24, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xbe, 0x85, 0x31, 0x24, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {14, {0x85, 0x0a, 0xb7, 0x27, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x85, 0x0a, 0xb7, 0x27, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {15, {0x6f, 0x2c, 0xe9, 0x2d, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x6f, 0x2c, 0xe9, 0x2d, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {16, {0x38, 0x21, 0x1b, 0x2e, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x38, 0x21, 0x1b, 0x2e, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {17, {0x8c, 0x0e, 0x64, 0x3e, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x8c, 0x0e, 0x64, 0x3e, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {18, {0x1c, 0x28, 0x73, 0x3e, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x1c, 0x28, 0x73, 0x3e, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {19, {0x5b, 0x2c, 0xf2, 0x43, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x5b, 0x2c, 0xf2, 0x43, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {20, {0x19, 0xb5, 0xfd, 0x44, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x19, 0xb5, 0xfd, 0x44, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {21, {0xe6, 0x57, 0xeb, 0x46, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xe6, 0x57, 0xeb, 0x46, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {22, {0xaa, 0x84, 0x74, 0x4a, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xaa, 0x84, 0x74, 0x4a, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {23, {0xfc, 0x6d, 0x2c, 0x4d, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xfc, 0x6d, 0x2c, 0x4d, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {24, {0x13, 0x0d, 0x38, 0x53, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x13, 0x0d, 0x38, 0x53, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {25, {0xc3, 0x7d, 0x0c, 0x55, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xc3, 0x7d, 0x0c, 0x55, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {26, {0xdc, 0xa9, 0xb0, 0x5c, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xdc, 0xa9, 0xb0, 0x5c, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {27, {0x59, 0xf9, 0x23, 0x64, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x59, 0xf9, 0x23, 0x64, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {28, {0x54, 0x73, 0x0a, 0x65, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x54, 0x73, 0x0a, 0x65, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {29, {0xeb, 0xfc, 0x50, 0x72, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xeb, 0xfc, 0x50, 0x72, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {30, {0x74, 0x5d, 0xbe, 0x72, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x74, 0x5d, 0xbe, 0x72, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {31, {0x66, 0x08, 0xa4, 0x74, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x66, 0x08, 0xa4, 0x74, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {32, {0xd2, 0x8e, 0x2d, 0x75, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xd2, 0x8e, 0x2d, 0x75, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {33, {0xbb, 0x0a, 0x6a, 0x76, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xbb, 0x0a, 0x6a, 0x76, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {34, {0xda, 0x88, 0xf9, 0x76, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xda, 0x88, 0xf9, 0x76, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {35, {0x02, 0x4e, 0x21, 0x7f, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x02, 0x4e, 0x21, 0x7f, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {36, {0xfe, 0xb1, 0xde, 0x80, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xfe, 0xb1, 0xde, 0x80, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {37, {0x8c, 0xa2, 0x41, 0x8d, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x8c, 0xa2, 0x41, 0x8d, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {38, {0x52, 0x51, 0x3e, 0x98, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x52, 0x51, 0x3e, 0x98, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {39, {0xa7, 0x06, 0xdc, 0x9b, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xa7, 0x06, 0xdc, 0x9b, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {40, {0x6d, 0xc6, 0x31, 0xa8, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x6d, 0xc6, 0x31, 0xa8, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {41, {0x3d, 0x82, 0xf3, 0xaa, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x3d, 0x82, 0xf3, 0xaa, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {42, {0xf1, 0xef, 0x19, 0xad, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xf1, 0xef, 0x19, 0xad, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {43, {0xc8, 0x27, 0x03, 0xb0, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xc8, 0x27, 0x03, 0xb0, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {44, {0xc7, 0x7f, 0x59, 0xbf, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xc7, 0x7f, 0x59, 0xbf, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {45, {0x74, 0xf1, 0x9b, 0xc1, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x74, 0xf1, 0x9b, 0xc1, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {46, {0xf3, 0x0b, 0xe0, 0xc6, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xf3, 0x0b, 0xe0, 0xc6, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {47, {0x22, 0x54, 0x09, 0xd4, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x22, 0x54, 0x09, 0xd4, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {48, {0x47, 0x91, 0xa7, 0xd5, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x47, 0x91, 0xa7, 0xd5, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {49, {0xc4, 0xaa, 0xd6, 0xd8, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xc4, 0xaa, 0xd6, 0xd8, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {50, {0x42, 0x7a, 0xce, 0xdb, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x42, 0x7a, 0xce, 0xdb, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {51, {0xc1, 0x69, 0x9b, 0xe4, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xc1, 0x69, 0x9b, 0xe4, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {52, {0x86, 0x47, 0xbe, 0xef, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x86, 0x47, 0xbe, 0xef, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}},
  {53, {0xff, 0xff, 0xff, 0xff, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xff, 0xff, 0xff, 0xff, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}}
};

/* The caller releases the search table and body before this transition.
   body has the old 174164-byte body-code capacity; regs is the existing
   901-word register file. This loader makes no allocation or library call. */
int os7_load(uint8_t *body, size_t body_capacity,
             uint8_t *regs, size_t register_capacity) {
  if (!body || !regs || body_capacity < OS7_IMAGE_BYTES ||
      register_capacity < (size_t)OS7_REGISTERS * 32) return 0;
  for (size_t i = 0; i < OS7_IMAGE_BYTES; ++i) body[i] = wire_image[i];
  for (size_t i = 0; i < OS7_CONSTANTS; ++i) {
    size_t base = (size_t)fixed_constants[i].reg * 32;
    for (size_t j = 0; j < 32; ++j)
      regs[base + j] = fixed_constants[i].value[j];
  }
  return 1;
}
```

### OS7.C loader replay: `test_loader.py`

```python
"""Independent byte-for-byte test of the generated freestanding OS7 loader."""

import ctypes
import json
import pathlib
import subprocess

root = pathlib.Path(__file__).resolve().parent
library = root / "recovery_loader_test.so"
subprocess.run(["gcc", "-shared", "-fPIC", "-ffreestanding", "-Os", "-fno-builtin",
                "-Wall", "-Wextra", "-Werror", str(root / "recovery_loader.c"),
                "-o", str(library)], check=True)
load = ctypes.CDLL(str(library)).os7_load
load.argtypes = [ctypes.POINTER(ctypes.c_uint8), ctypes.c_size_t,
                 ctypes.POINTER(ctypes.c_uint8), ctypes.c_size_t]
load.restype = ctypes.c_int
body = (ctypes.c_uint8 * 174164)()
regs = (ctypes.c_uint8 * 28832)()
assert load(body, len(body), regs, len(regs)) == 1
wire = (root / "native_recovery.bin").read_bytes()
assert bytes(body[:len(wire)]) == wire
manifest = json.loads((root / "native_recovery_manifest.json").read_text(encoding="utf-8"))
for number, hex_value in manifest["constant_registers"].items():
    offset = int(number) * 32
    assert bytes(regs[offset:offset+32]) == int(hex_value, 16).to_bytes(32, "little")
assert load(body, len(wire)-1, regs, len(regs)) == 0
print(f"PASS: {len(wire)} code bytes, {len(manifest['constant_registers'])} constants, capacity guard")
```


## 3.8 OS9-ANDNOT fixed postpass

The original bounded emitter and fixed initializer remain charged. After the emitter, the in-place three-pass `andnot_core.c` identifies 283 single-use motifs `t=x AND y; z=x XOR t` whose replacement has a physical register for `y`, either already live or restored by deleting the immediately preceding AND. It deletes each AND and replaces its XOR by `x AND NOT y`. Boolean algebra proves equality for every input; the deleted node has one use and the replacement operands are live at that exact site, so induction over the straight-line records proves every subsequent value and all 256 output bits unchanged. The pure Python `rewrite` function in `experiments/bssha.py` is an independent replay mirror of the C core. The original and rewritten image hashes are checked before each experiment.
The freestanding GCC 15.2.0 `-O2 -ffreestanding -fno-builtin -std=c11 -Wall -Wextra -Werror` postpass object (`certificates/andnot_core.o`, SHA-256 `5f7a8c553cd085fa4738044b44037863478269456e43463dafc39585c89bef15`) has 1,471 bytes of text, 787,892 bytes of BSS, no unresolved symbols and a 3,568-byte whole object. Three passes over 43,541 records, at most two arm calls per XOR and two 1,024-slot resets have fewer than 2^30 native instructions even if every text byte is charged for each pass/call/iteration. At 2^48 gates per instruction, core work is less than 2^78 gates. A fixed transfer of fewer than 2^20 bytes charged at 2^20 native instructions per byte is less than 2^88 gates. Together with the original emitter bound below 2^96, the postpass and transfer fit within the existing 2^100 `native_emitter_setup` reserve.
The postpass phase uses 787,892 BSS + 174,164 persistent body + 3,568 object + 4,096 stack = 969,720 bytes, below 2^20. The emitter copies its output into the persistent 174,164-byte byte buffer, then exits; the postpass takes that same buffer as `uint8_t body[43541][4]` and compacts it in place. The emitter phase including both its original code buffer and the persistent copy is bounded by 77,518 scratch + 174,164 code + 16,384 counters + 174,164 copy + 47,824 ELF + 4,096 stack = 494,150 bytes. Even if the 11,139-byte compressed `GEN_C` blob and its 25,566-byte decoded source are resident simultaneously, that phase is at most 530,855 bytes; both are released before the postpass. The postpass exits before the online table/register layout starts. Online fixed code shrinks by 1,132 bytes, giving a nominal peak of 1,047,441 bytes from OS7's 1,048,573-byte peak if no other region grows. The phase arithmetic and combined functional replay are completed below; the fixed online opcode-4 path is priced as an AND gate with one inverted input.
The original table plan is deliberately capped at tmax=136,192 even though the body shrink gives more physical room. Consequently B and all event/recovery caps remain exactly OS7's. The `body_xor256` ledger count falls by 283*B; `body_and256` still counts the 5,583 AND and 283 AND-with-inverted-input gates per batch. The exact isolated numerator is N=14739669599895019412645669199887652094076372, D=60,998, and upward-rounded time_log2=127.506137945951. The setup cap and all other rows are unchanged. The charged phase layout, fixed-gate semantics and memory peak are specified here.


The combined replay wrapper (`certificates/combined_setup_replay.c`) compiles the original exact `GEN_C` (`certificates/emitter_original.c`) and the freestanding byte-buffer postpass in one process, copies all 174,164 emitter bytes into a persistent host buffer, then invokes `rewrite_in_place` on that buffer. It returned the same 173,032-byte image with SHA-256 `bd3ccdd1c38b2ce44d3ef666cdf1f0198706afcf59eacfc21f9584cfa585c185` in a native combined replay. This combined process is a functional replay, not the charged phase-overlay implementation: it keeps both modules resident simultaneously. The charged layout unloads the emitter before loading the postpass and unloads the postpass before the search. The fixed copy, module loads and unloads are covered by the `2^100` setup reserve as bounded above.

For the online search, the postpass output occupies the first 173,032 bytes of the persistent body buffer; its trailing 1,132 bytes are released. The charged layout is exactly 181,447 fixed-code bytes (body, recovery and control) + 28,736 bytes for 898 data registers + 96 bytes for three pointer registers + 16,384 counters + 2,048 schedule arrays + 818,730 table bytes at the original capped `tmax=136192`, totaling **1,047,441 bytes**. The separate recovery phase uses OS7's original terminal overlay and stays under its old 1,048,573-byte peak. Therefore the maximum over emitter 530,855, postpass 969,720, online search 1,047,441 and recovery at most 1,048,573 remains below 2^20. No data-dependent PC selects a body record: the body is the fixed sequential list, and opcode 4 is an AND gate with the second input inverted, priced as one two-input AND gate under the active Boolean-gate rule. The native 2-bit opcode field and four-byte record width do not grow.


## 3.9 OS9 adjacent leaf restoration (eight further deletions)

OS9 retains OS8's cap `B=1324482166435140000000000000000000000` and every probability, recovery, setup and table row. The only new operation change is eight further single-use motifs in the fixed body, for 283 rather than 275 deletions. At each new site, the AND instruction is immediately before the XOR and overwrites the same physical register that supplied one of its own operands. Deleting that AND leaves the original operand in that register until the next instruction. The next instruction changes `x XOR (x AND y)` to `x AND NOT y`; thus the operand needed by the replacement is live in precisely the same register. The removed AND result has one use, namely this XOR. This proves by induction that the remaining registers and all 256 output bits equal the original fixed program on every input. The C postpass and independent Python mirror each enforce the adjacent-register condition, record 283 deletions and check the exact output image hash `bd3ccdd1c38b2ce44d3ef666cdf1f0198706afcf59eacfc21f9584cfa585c185`.

The resulting fixed stream has 43,258 four-byte records (173,032 bytes): 33,813 XOR, 5,583 ordinary AND, 283 AND with one free inverted input, and 3,579 OR. Relative to OS8, only `body_xor256` falls by `8*B` calls at 256 gates each. The AND total stays 5,866 per batch. The online fixed-code region falls another 32 bytes to 181,447 bytes; its charged search peak is at most 1,047,441 bytes. Postpass arrays do not grow; the freestanding C object has 1,471 text bytes, 787,892 BSS bytes and a 3,568-byte whole object, SHA-256 `5f7a8c553cd085fa4738044b44037863478269456e43463dafc39585c89bef15`. The postpass phase is 969,720 bytes, within the 2^20 cap. Before the complete-message charge of Section 3.10, the OS9 fixed-stream numerator was N=14739669599895019412645669199887652094076372 gates, D=60,998; preprocessing_log2 remains 85.103525682715. No 283-site claim is attributed to OS8.

## 3.10 Complete-message formation and corrected charge

After recovery of the final two words, forming the two complete 64-byte messages uses 12 modular 32-bit subtractions for W10..W15, at 154 gates each under the selected v3 cap, or 1,848 gates. The remaining prefix selection, fixed byte order, and assignments to four 256-bit output registers are fixed wiring. The direct component `message_formation_output` conservatively charges 2^20 = 1,048,576 gates once per run. It is separate from the recovery and setup rows. The four output registers reuse four of the 898 data registers after recovery, when the table and scratch are dead; the peak remains at most 1,048,573 bytes, below 2^20. The corrected absolute numerator is N=14739669599895019412645669199887652095124948 gates, with the same D=60,998 and memory_log2_bytes=20; the upward-rounded time_log2 remains 127.506137945951 at 12 decimals. This formation produces the two byte strings supplied to the verifier and output port.

## 3.11 OS10 one-site OR/XOR reduction (intermediate body)

Sections 3.2 through 3.10 give the exact OS9B intermediate body and charge. OS10 applies one further fixed, checked postpass; the selected online body and charge are those in this section. In the OS9B 43,258-record stream, zero-based records 40,472, 40,473 and 40,474 are respectively `(OR,730,730,517)`, `(XOR,516,517,516)` and `(XOR,517,517,730)`. The first OR's result has exactly one use, at record 40,474. The middle record neither reads nor writes register 730. Delete record 40,472, leaving its prior value y in register 730, and replace record 40,474 by `(AND_NOT,517,730,517)`. If register 517 holds x, the new result is `y AND NOT x = x XOR (x OR y)` bit by bit. No later record reads the removed OR result before its register is overwritten, by the one-use count. The replacement preserves register 517 and every subsequent value by induction. The record format and opcode-4 one-gate price are unchanged. The Python mirror finds 284 total deletions from the original 43,541 records and yields 43,257 records; eight deterministic 256-output replays match the original stream.

The charged implementation runs OS9's unchanged freestanding `andnot_core.o` (SHA-256 `5f7a8c553cd085fa4738044b44037863478269456e43463dafc39585c89bef15`) first, releases it, then runs the separate freestanding fixed-site `orxor_patch.o` (1,312-byte object, 171 text bytes, no BSS, SHA-256 `1d5b6912cddda246f189cd7b25ac8f115a2a7dd32bcbb99cf2484b9f6e3b64b7`). The latter validates all three exact records and compacts 2,785 four-byte records in place; its code has fixed loops and no unresolved symbol. The original postpass peak stays 969,720 bytes. The patch phase holds the same 174,164-byte persistent body buffer, its 1,312-byte object and at most 4,096 stack bytes, under 180,000 bytes. Even charging fewer than 2^20 patch instructions at 2^48 gates each plus fewer than 2^20 transferred bytes at 2^20 native instructions per byte and 2^48 gates per instruction puts the patch below 2^68 + 2^88 gates; together with the prior emitter/postpass bounds below 2^96 it remains inside the existing 2^100 `native_emitter_setup` reserve. The combined C replay emitted 173,028 bytes with SHA-256 `0ada0fc7c1d71e3cd0fa868db93cf9e2dc78e0e36a409c2da9e6cdd662e1d86d`, identical to the Python mirror.

The selected online body has 33,812 XOR, 5,583 ordinary AND, 284 AND-with-inverted-input and 3,578 OR records, totaling 43,257. Against OS9B, `body_xor256` and `body_or256` each fall by B, while `body_and256` rises by B; all have 256-gate caps, so the net reduction is exactly `256 B = 339067434607395840000000000000000000000` gates at `B=1324482166435140000000000000000000000`. The online code region and search peak each fall four bytes to 181,443 and 1,047,437 bytes. The old recovery peak remains at most 1,048,573 bytes; `memory_log2_bytes=20`. Every event, probability, table, recovery and complete-message row remains OS9B's. The selected numerator is `N=14739330532460412016805669199887652095124948`, denominator `D=60998`, and `ceil_12(log2(N/D))=127.506104758197`.

## 3.12 OS11 fixed three-gate reduction (selected final body)

Section 3.11 is the OS10 intermediate. In its 43,257-record stream, zero-based record 32,490 computes `a OR b` into register 480 from registers 646 and 378. Record 32,493 computes `b XOR c` into register 378 from registers 378 and 478. Record 32,494 computes their XOR into register 480. The intervening records 32,491 and 32,492 neither read nor write register 480; the exact five records are asserted in `three_gate_patch.c`. The value written by record 32,490 is used only at record 32,494. The value written by record 32,493 is also used only there. Replace record 32,490 with `a AND NOT b` into register 480, delete record 32,493 (leaving `b` in register 378), and change record 32,494 to XOR registers 480 and 478. Since `(a OR b) XOR (b XOR c) = (a AND NOT b) XOR c`, the root output is identical for every bit and every input. All live register values after the root therefore agree; induction gives identical later values and all 256 output bits. The independent Python patch checked 16 deterministic output-vector replays. The C combined replay produced the identical 173,024-byte body SHA-256 `62103619edb89ffb49208b311ee4f298415b37a433aa547d15ba4b6097ba08eb`.

The charged implementation runs the unchanged first two postpasses, releases each, then runs the fixed-site freestanding `three_gate_patch.o` (1,368-byte object, 219 text bytes, zero BSS, no unresolved symbols, SHA-256 `9c3ff0b995e6ee539d652ef3bf2e9cc45fe4093f8cec067c3160015500874173`). It validates the five exact records, rewrites two, and shifts at most 10,763 four-byte records in place. Its 174,164-byte persistent buffer, object and 4,096-byte stack total 179,628 bytes. Charging fewer than 2^20 patch instructions at 2^48 gates each plus fewer than 2^20 transferred bytes at 2^20 instructions per byte and 2^48 gates per instruction puts this phase below 2^68 + 2^88 gates. Combined with the earlier emitter and postpass bounds below 2^96, all setup fits in the retained 2^100 `native_emitter_setup` row. The combined C replay is functional evidence; the charged layout unloads each phase before the next. The online code is 181,439 bytes and its phase peak is 1,047,433 bytes. The separate recovery peak remains at most 1,048,573 bytes, below 2^20.

The selected online body has 33,811 XOR, 5,583 ordinary AND, 285 AND-with-inverted-input and 3,577 OR records, totaling 43,256. Relative to OS10, `body_xor256` and `body_or256` each fall by B, while `body_and256` rises by B. Each has a 256-gate cap; hence the net reduction is exactly `256 B = 339067434607395840000000000000000000000` gates. All other rows and the original batch cap `B=1324482166435140000000000000000000000` are unchanged. The selected numerator is `N=14738991465025804620965669199887652095124948`, denominator `D=60998`, and `ceil_12(log2(N/D))=127.506071569679`.
