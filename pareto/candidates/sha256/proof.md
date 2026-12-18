# sha256-r40: a 43,541-instruction native bit-sliced birthday walk

This package ports the round-40 package 27984c2d-fc4b-4285-a430-c5f364c10a7e (lineage f7b1dea4, fb8a3bce, b3f10279, ff37a322) to the 40-step target `sha256-r40-prefix-v1`, in the same way as the round-64 and round-52 ports 1f18d544-cd04-4177-8739-fad19d55a98a and 26d9ad0b-e6f1-4370-abb4-b36aa97ab9e6 (mpjunior92), whose program this package instantiates at round 40. That lineage's fused round kernel, `_adduc` constant folding, four-word carry fusion, `_ch3` tail and polarity-sheared walk-B encoding had not been applied to round 40; the earlier round-40 entry 27984c2d (time_log2 123.90836) uses a 43,541-record kernel with 5-byte records. At 40 steps the ported kernel has 34,096 XOR, 5,866 AND, and 3,579 OR native instructions, or 43,541 total. The implementation keeps both generators: the bounded Python generator and the freestanding C emitter build the same network, and the self-test requires byte equality, scalar equivalence, chained-walk equivalence, zero moves, recovery equivalence, and complete two-block digest agreement.

What changed relative to 26d9ad0b is round-specific data and the checkpoint recovery resolution of step 6 (Section 3.3; its loss is the term `P_rec` of Lemma 2); the rolled recovery program keeps its structure. `ROUNDS = 40` and `UNIT = C = 2896`; the round-constant table has the first 40 SHA-256 constants; the C emitter's `RND` is 40 and its schedule array has 40 words; the addition-choice table has one all-zero entry for each of the 56 nonconstant `addm` sites; the two per-bit tail shear masks were re-chosen for round 40 (`QM = 0x74a40866`, `XM = 0x46eb57e6`, Section 1.1); the register file has 898 data registers. The recovery loop runs four rounds per iteration and covers rounds 10 to ROUNDS - 7; at round 40 that is 24 rounds, a multiple of four, so the per-call program runs the unchanged loop body six times from memory offset 0 (Section 3.3). The digest-network guard in `Gen._baseline` (taken only when the absorbed constant is zero) is kept from 26d9ad0b; every kernel four-variable sum has zero constant, so the emitted body is unaffected (Section 6). The per-call recovery charge is itemized (Section 3.3), including the re-set of the registers a call overwrites.

The native body instruction remains exactly 32 bits: a 2-bit opcode and three 10-bit register fields. The machine executes it directly for one word operation. No decoder or interpreter runs in the priced path. The body occupies 174,164 bytes. Control and recovery use native fixed 5-byte instructions.

The six-offset search evaluates 1,641 complete builds. The ledger reserves one baseline and two passes over all 203 alternatives in the 56-site reduction inventory, or 407 complete builds. Every build is charged at `2^48` operations. The emitted selector is the all-zero baseline, so no unrecorded selector result affects the circuit. The final plan uses 136,192 completed trails in 136,455 48-bit sentinel slots. Search memory is 1,048,573 bytes.

The exact ledger is

```
N = 57750293778716598382544210517634122693149 word operations
log2(N / 2896) = 123.907106194023
```

The claim rounds upward to `time_log2 = 123.90711`, which is 0.00125 bit below the current best round-40 claim 123.90836 (27984c2d, sraiw). Setup memory is 623,009 bytes. H1, the fixed-function random-function comparison stated in Sections 4 and 5, is the only score-critical premise. Circuit changes, counts, and memory bounds are exact checked claims, not premises.

## 1. Target and relation

Target `sha256-r40-prefix-v1` (the Pareto lane `sha256`, round 40; the first 40 of the 64 SHA-256 steps on every block). The two colliding messages have 64 bytes each. With x a 256-bit integer and y0..y7 its eight 32-bit words (big-endian, y0 the highest), M(x) is the 16 big-endian words W0..W15 with
- W0..W7 = the constant words 3e73281c, 752d8ed2, ad19eff1, 7250fceb, d4095422, 44fdb519, 43f22c5b, d8d6aac4 (computed from the standard IV by `_anchor_prefix` so that the eight new a-words of steps 0..7 are K9 - K8, -K9, 0, 0, 0, 0, 0, 0; the working state after step 7 is therefore (a,b,c,d,e,f,g,h) = (0, 0, 0, 0, 0, 0, -K9, K9 - K8), which makes steps 8 and 9 cheap),
- W8 = y0, W9 = y1, and W(8+k) = y_k - K(8+k) modulo 2^32 for k = 2..7.
FIPS 180-4 padding appends 0x80, 55 zero bytes and the 64-bit length 512: the padded message is 128 bytes, two blocks, and block 2 is the same for every x. The target runs the steps 0 to 39 on each block, block 1 from the standard IV and block 2 from the chaining value cv1 = IV + s(x) word by word, where s(x) is the working state after step 39 of block 1; the digest is the result of block 2 with its feed-forward (`verifier/hash_functions.py:digest(M(x), "sha256", 40)`). The profile's message domain is "finite byte strings of bit length below 2^64"; a 64-byte string is in it.
Write a_i, e_i for the a and e words after i steps of block 1 (a_0, e_0 from the IV), T1_i for the T1 of the step that produces them and W_j for the schedule word of step j. With the fixed 32-bit polarity masks `QM = 0x74a40866` and `XM = 0x46eb57e6`, f(x) is walk B (4684dfc2) with per-bit polarity-matched disjoint-support shears on Q and X. Define the eight words bw = [e_37, e_38, a_33, a_34, Q, T1_36, X, Y] with X = e_35 + Ch(e_38, XM, e_36) + W_38 (at bit j: `e_38[j] | e_36[j]` when `(XM >> j) & 1 == 1` and `~e_38[j] & e_36[j]` when `(XM >> j) & 1 == 0`; since `Ch(e2, e3, e4) = Ch(e2, XM, e4) + (e2 & e3 & ~XM) - (e2 & ~e3 & XM) mod 2^32`, the inverse adds `(e2 & e3 & ~XM) - (e2 & ~e3 & XM)`), Q = T1_35 + Ch(a_34 ^ a_33, a_32, QM) (at bit j: `~(a_34[j] ^ a_33[j]) | a_32[j]` when `(QM >> j) & 1 == 1` and `(a_34[j] ^ a_33[j]) & a_32[j]` when `(QM >> j) & 1 == 0`; since `Maj(a6, a7, a8) = Ch(a6 ^ a7, a8, QM) + (a6 & a7 & ~QM) - (~a6 & ~a7 & QM) mod 2^32`, the inverse adds `(a6 & a7 & ~QM) - (~a6 & ~a7 & QM)`), and Y = e_36 + W_39. Then f(x) is the 256-bit integer whose eight 32-bit words, most significant first, are bw[6], bw[1], bw[7], bw[0], bw[5], bw[4], bw[2], bw[3] = X, e_38, Y, e_37, T1_36, Q, a_33, a_34 (the permutation PERM = (6, 1, 7, 0, 5, 4, 2, 3), the order with no register move, Section 3.2; `enc_words`, `words_of` and `int_of` in the program). In particular the low 32 bits of f(x), which hold the distinguished-point test bits of Section 2, are a_34, and the next word up is a_33. In the program these are bw = [E[r-3], E[r-2], A[r-7], A[r-6], ..., T[r-4], ...] with r = 40. These words determine s(x): the program's `enc_invert` recovers a_35 = Q + (a_34 & a_33 & ~QM) - (~a_34 & ~a_33 & QM) + Sigma0(a_34), then a_36, a_37, a_38, the T1 values of the 0-based steps 38 (= X + (e_38 & e_37 & ~XM) - (e_38 & ~e_37 & XM) + Sigma1(e_38) + K_38) and 39 and the whole state, by additions, subtractions and the round functions. The walk is g(x) = f(x) XOR q, q the fixed 256-bit mask `e7309a100cc5bf67eea64df025e3b2545785e20fdeb3df8208948c9c227bb195` (127 output planes that the generator leaves complemented instead of emitting a NOT).
So g(x) = g(y) gives s(x) = s(y), hence the same cv1, the same block 2 and equal digests. x != y gives M(x) != M(y), since x -> W8..W15 is a bijection. The construction outputs two distinct 64-byte messages with equal complete 256-bit digests.
The selftest (`python3 bssha.py --selftest`) compares the program with scalar g on 2,560 lanes, including all-zero and all-one inputs, checks four chained steps, checks the inverse on 10,000 random states, checks the recovery program and experiment digest network, and runs six width-16 search attempts. It also runs the independent ordinary builder and requires byte equality with the normative bounded emitter.

### 1.1 Choice of the tail shear masks

`QM` and `XM` only choose, bit by bit, which of two disjoint-support forms of Maj and Ch enters the encoded words Q and X; `enc_invert` adds back the exact difference, so every choice gives a bijective encoding of the same state and the same collision relation. For round 40 they were re-chosen by the same sequential single-bit pass as in 26d9ad0b (mask bits QM 0..31 then XM 0..31, a flip kept only when the kernel instruction count strictly decreases, at most two passes), starting from the round-52 values `QM = 0xbe79bcfb`, `XM = 0x3b6d8189`: 43,580 instructions with the starting masks, 43,541 with the shipped masks (39 flips in the first pass, none in the second; 129 count-only builds). This is a participant-side choice of two constants of the walk; its cost is covered by the charged envelopes of Section 3.2 at `2^48` operations per build, and no claim depends on its optimality.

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
The body uses this machine's native fixed 32-bit instruction: a 2-bit opcode and three 10-bit register fields. Opcode values 0, 1, and 2 mean XOR, AND, and OR; 3 is reserved. The machine fetches and executes each instruction directly for one operation. There is no decoder or interpreter in the priced path. `Prog.run`, `Prog.compile`, and `Prog.fast` are test mirrors only. All 43,541 kernel instructions use the native format, so the body occupies 174,164 bytes. Recovery and control use native fixed 40-bit instructions. Every executed instruction costs one word operation.

### 3.2 One batch = 43,566 operations for 256 trails
Representation is bit-sliced: one 256-bit machine word holds one bit position for 256 trails, and a SHA-256 rotation only renames planes. Signals carry a node and a free polarity bit. The pivot full adder costs five gates. `add3` carries the pair `(u,U)`, representing `1 if U else 2u`; its T0, T1, and T2 templates cost nine gates per ordinary column and eight at bit 30. The self-test exhausts all 32 input rows for each template relation.

The round fusion passes `h[0]` and `u[0] = h[0] XOR Ch[0]` into `add3`. Bit 0 combines the half-adder on the other two operands with the `h + Ch` carry in seven gates for either absorbed carry. At bit 1, `_add_u` begins from a carry-free root and may use the alternate `ch1 = f1 XOR (~e1 AND (f1 XOR g1))` form when its stored polarity avoids a penalty, while `_adduc` folds the round constant into `h + u` across suffix columns `m..31` using the 96-word `UCD` template table. The selector absorbs `c0 + 2c1 + delta` into the folded constant, and splits `W[16]` and `W[23]` into carry-saved sums plus deferred constants across steps 19..24. These are exact rearrangements of `h + Ch + Sigma1 + K + W` and are checked against scalar SHA-256.

For every four-variable sum with zero absorbed constant, `addm` orders `(A,B,D,C)`, computes `add3(A,B,C)` with the bit-0 half-adder carry `D0`, and then adds `[0,D1..D31]`. The outgoing bit-0 carry occupies the otherwise unused pair-carry slot at bit 1, so the second adder's bit 1 is a two-gate half adder. At round 40 there are 15 such sums (the 15 of round 40 plus the schedule words W38 to W37; at round 40, W38 and W39 are three-operand sums because their `sigma1` terms are deferred into X and Y).

The walk-B tail uses the per-bit shears `QM = 0x74a40866` and `XM = 0x46eb57e6`. `_ch3` fuses `B + Ch` into the first `add3`: each column forms `w5 = hg XOR (e AND (f XOR g))` and selects a polarity-matched multiset of `[W,a,Sigma1(e)]`. Its column relation is exhaustively checked. `enc_invert` applies the matching Q and X corrections, so equal walk values imply equal block-1 states and complete digests. The tail also defers the `sigma1` terms of W_38 and W_39 into X and Y (W_38 and W_39 are formed only as `W(i-16) + sigma0(W(i-15)) + W(i-7)`), which is exact because X and Y are the only consumers of W_38 and W_39.

The schedule advances `W[21]` and `s23_raw` to step 19, defers the constant adders for `W[22]` and `W[23]` until after their rounds, and advances `W[32]` to step 31. The streaming allocator routes short-lived nodes into idle output targets and otherwise takes a dying operand or the lowest free non-target register. The output permutation `(6,1,7,0,5,4,2,3)` needs zero moves. With 898 data registers the shipped allocator emits zero moves; 898 is the smallest count with that property in a scan of 880 through 1,000 data registers, and the register file is priced at that size.

The six offsets are preprocessing output. Their deterministic search evaluates exactly 1,641 complete candidates: 64 endpoint placements, one initial coordinate point, three complete sweeps of 192 bits, and 1,000 perturbations from the fixed xorshift seed `6a09e667bb67ae85`. Bits are visited by increasing word and then increasing bit. A strict improvement replaces the incumbent, so ties retain the earlier candidate. The shipped offsets are those of 27984c2d (`W(8+k) = y_k - K(8+k)`); the 1,641-build envelope is charged as an upper bound on offset-selection work and is not claimed to reproduce them. All other count-only work done for round 40 is covered by the two charged envelopes (1,641 + 407 = 2,048 builds at `2^48` each): a second single-bit mask pass from the round-64 values (129 builds), the shipped mask pass of Section 1.1 (129 builds), the register-count scan (121 allocator runs, 880 through 1,000 data registers) and a few dimension probes, together fewer than 1,000 builds. The addition-choice selector is the all-zero baseline of 26d9ad0b; no selector search was run for round 40.

The addition audit is also charged preprocessing. Among 56 nonconstant `addm` sites, 31 have exactly three operands (24 three-variable sums and 7 two-variable sums with a constant) and admit one three-of-three reduction. 17 have four operands (15 four-variable sums and 2 three-variable sums with a constant) and admit four three-of-four reductions plus six unordered pair-first reductions; the two with a constant also admit the constant-carry form. The remaining eight sites have fewer than three operands. One complete pass therefore has

```text
31 + 17 * 10 + 2 = 203 alternatives.
```

The charged validation envelope contains the deterministic fused baseline and all 203 alternatives in two complete passes. The candidate does not depend on an unshipped winning alternative: its emitted hint table is the all-zero baseline. The envelope is `1 + 2 * 203 = 407` complete builds.

Both searches use a count-only builder with an eight-probe CSE table and an eight-entry recent-gate ring. One complete build has at most two builder passes, 160 multiword sums, 64 first-triple masks per sum, 32 columns, 13 current-column forms, 13 lookahead forms, and 12 trial gates per form. Charging 1,024 word operations for each trial gate, including lookup, rollback, and bookkeeping, gives

```text
2 * 160 * 64 * 32 * 13 * 13 * 12 * 1024
= 1,360,967,761,920 < 2^41 operations.
```

One more copy covers the rest of the network, scoring, comparisons, loop control, and deterministic candidate generation. The round-40 build has 56 multiword sums, below the 160 of the envelope, and the bounded emitter performs 174,430 helper calls for both passes together. The package charges `2^48` operations per complete build, more than 100 times that doubled structural bound (2^48 / (2 * 1,360,967,761,920) = 103.4). The exact search charges are

```text
offsets:  1641 * 2^48 = 461900436782186496 operations
selector:  407 * 2^48 = 114560315521236992 operations.
```

These bounds follow the loops and fixed array limits. They do not rely on a development call counter or an unshipped trace.

Executed per batch: 34,096 XOR + 5,866 AND + 3,579 OR = 43,541 gates; zero NOT, set, move, load, store, or control instructions. Per lane evaluation (one evaluation of g in one lane) this is 170.082 operations.
Validation is by the bounded emitter, its stream hash, the independent builder comparison, the exhaustive algebraic checks inherited from the frontier, and the scalar and end-to-end tests described in Sections 1 and 6.
The generator runs once at the start; its work is charged in the setup row (3.3), its code and peak storage in Sections 3.6 and 7.

### 3.3 Loop, stage 1, handlers and the other events
One batch: 43,541 body instructions + stage-1 test 22 + loop control 3 = 43,566 operations. Stage 1 uses 19 ORs, one NOT, one comparison, and one branch. A DP has all 20 low bits zero, so its lane is flagged.
Loop control of the batch loop: counter increment, compare with the next slice limit, branch back: 3 operations.
Handlers are charged per event at the stated operation bounds and stored as fixed 5-byte control records:
- Stage-1 hit: store the 256 planes to an 8 KiB copy (256 stores), extract the lane (9 per plane, 2,304), find the lane in the mask (at most 8 halving steps of 5), window test of F < Tp (at most 15), counters. Below 2,800; charged **2,800** per hit. The hit budget e2max is enforced by a halt.
- Finished trail: key formation, sentinel encoding, the slot write, the new start, insertion of its 256 bits, reload of the planes, lane arrays, and counters fit below 3,800 operations. The key scan is charged six operations per slot, including extraction, comparison, and branch. The source increments the counter and scans before its `finished > tmax` halt, so the ledger charges `tmax + 1` handled events. At most `tmax` keys are stored.
- Slice check (every 2^48 batches): charged **1,300** each. Cut trail: charged **4,200**; at most 7 cut trails (`CMAX = 7`).
- Recovery program (`RecProg`): a second program evaluates g for two chain values at once, in bits 0..31 and 128..159 of each word. The message and constant array has 64 words (40 schedule words and the 24 constants K10..K33 of the rounds before the tail), or 2,048 bytes. Preloaded tail constants and masks remove repeated setup; the preloaded offsets and the state registers that a call overwrites are re-set before each call and charged in the recovery batch below. The loop body (four rounds and four schedule words per iteration, with the live-register permutation of 26d9ad0b) needs a multiple of four rounds; at round 40 the rounds before the tail are 10..33, 24 rounds, a multiple of four, so the per-call program runs the unchanged loop body six times with its memory pointer starting at 0 (rounds 10..33, schedule words W16..W39). There are 404 fixed 5-byte records in total (76 one-time initialization records and 328 records of the per-call program) and 1,393 executed records per call. The self-test compares this program with scalar g.
- Recovery batch and the checkpoint cost. One recovery call runs 1,393 records plus at most 76 surrounding operations, or 1,469 operations per batch, the same in both passes. The checkpoint recovery is charged `c_r * (1,393 + 76) + kchk * 80 + 17 * D * (1,393 + 76) + 16 * 100 + 600 + 76`, with c_r = 31335412828389651756667694957179226, kchk = 12,791 checkpoint pairs and D = ceil(c_r / kchk) = 2449801643998878254762543581986: pass 1 is at most c_r recovery batches (both trails walked together); the at most kchk checkpoint pairs stored are charged 80 operations each (one 64-byte pair store); pass 2 is at most 17 D recovery batches (16 single-lane checkpoint walks of at most D - 1 steps and one joint walk of at most D) and 16 bisection probes at 100 operations each; 600 + 76 are the call and setup plus the one-time initialization records. The 76 surrounding operations are itemized as: 10 re-sets of registers whose start value the call reads and that a call overwrites (registers 5, 6, 10, 11, 12 hold the offsets `-K10..-K14`, register 30 holds `W0`, and registers 3, 4, 7, 8 must start at zero; the participant found this set by perturbing every non-input register before a call, and checked at round 40 that perturbing any other register leaves the output unchanged (the eight it reads are preloaded constants that no call overwrites) and that five consecutive calls with exactly these ten re-sets reproduce scalar g), 8 copies saving the predecessor pair, 34 for the two-lane equality test (per word: shift by 128, XOR, mask, OR-accumulate; then compare and branch), 18 for the pass-1 DP test (mask, compare, branch, window test of at most 15), 3 for counter increment, cap comparison and branch, and 3 spare. Every recovery batch is charged all 76 regardless of pass.
- Setup and emitter: fixed work is 813,600. Section 3.6 gives the participant-measured 83,642,321 wasm operators. Charging two word operations per measured operator plus one gives `813600 + 2 * 83642321 + 1 = 168098243` operations.
Code size: 174,164 bytes of body instructions, 2,020 bytes for 404 recovery instructions, and 6,395 bytes for the other 1,279 control instructions. Total code is 182,579 bytes.

### 3.4 Total
All counts are upper bounds enforced by halts (Section 2, step 5). The exact integers are printed by the program of Appendix A.
| item | bound (operations) |
| --- | --- |
| main loop: B * 43,566 | 57,702,390,062,913,309,240,000,000,000,000,000,000,000 |
| slice checks: ceil(B / 2^48) * 1,300 | 6,117,157,683,027,876,657,889,600 |
| stage-1 hits: e2max * 2,800 | 1,810,815,461,923,042,968,750,000,000,000,179,200 |
| finished events: 136,193 * (3,800 + 6 * 136,455) | 112,022,828,290 |
| cut trails: 7 * 4,200 | 29,400 |
| recovery: c_r (1,393 + 76) + kchk * 80 + 17 D (1,393 + 76) + 16 * 100 + 600 + 76 | 46,092,900,341,359,982,417,201,028,892,970,244,928 |
| setup and generator | 168,098,243 |
| charged offset search | 461,900,436,782,186,496 |
| charged selector search | 114,560,315,521,236,992 |
N = 57,750,293,778,716,598,382,544,210,517,634,122,693,149 operations.
N / 2896 has log2 123.907106194023. Claim `time_log2` = 123.90711, rounded upward. The walk never computes block 2: equal block-1 states give equal digests, so one evaluation of g is one block-1 compression of 40 steps, priced by its instructions.

### 3.5 Register file and smaller files
Declared prices: the machine has 901 registers of 256 bits: 898 data registers (Section 3.2) and three pointers. The register file is counted as 28,832 bytes.

### 3.6 Bounded emitter and peak setup storage

The freestanding C source embedded in `experiments/bssha.py` as `GEN_C` is the normative setup implementation. `python3 experiments/bssha.py --gen-c` prints its exact 25,566 bytes. Its SHA-256 is `7ca1e82fbd15eda0cf0253a3f1534b4361af4754878c5cce8e9200645d95505c`. Pass 0 counts uses and output nodes. Pass 1 rebuilds the same network, allocates registers online, and writes native 32-bit instructions directly to the final code buffer. The emitter enforces `MAX_NODES = 43,798`, `MAX_RECORDS = 43,541`, 898 data registers, a 1,024-slot CSE table, at most 900 occupied slots, and every packed-field bound.

The C emitter reports the 15-field tuple

```text
(records=43541, registers=898, nodes=43798, calls=174430,
 moves=0, error=0, XOR=34096, AND=5866, OR=3579,
 code=174164, counters=16384, uses=43798, state=28928,
 choices=56, constants=640).
```

The emitted byte stream has SHA-256 `692ec1daa20ed4b9220cafc64e09be1d31084d2df80e9555c3c66797c23ff122`. Its polarity mask is `e7309a100cc5bf67eea64df025e3b2545785e20fdeb3df8208948c9c227bb195`. Before every experiment, the organizer-run Python mirror checks all 15 fields, the C source hash, stream hash, polarity mask, and equality with the independent builder. The participant also compiled `GEN_C` natively with gcc 15.2.0 against a small driver that calls `run()` and writes the code buffer: it reported the same 15 fields and polarity mask and wrote the byte stream with the SHA-256 above.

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
free and deferred register maps                                  256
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

Search memory is code 182,579 + counters 16,384 + registers 28,832 + recovery array 2,048 + table 818,730 = 1,048,573 bytes. The count-only searches rebuild each candidate and do not retain DAGs. Their 10,000-instruction image is 360,000 bytes. With 77,518 bytes of builder scratch and 65,536 bytes of trial state, the offset and selector peaks are 503,102 and 503,110 bytes (the parts above plus 48 bytes of offset-search words and the 56-byte selector table, respectively). All phases run sequentially. Search is the overall peak, 1,048,573 bytes (`<= 2^20` bytes).

### 3.7 Preprocessing

No work is free or nonuniform. Final emission plus fixed setup costs 168,098,243 operations. The offset search costs 461,900,436,782,186,496 operations and the selector audit costs 114,560,315,521,236,992. Total preprocessing is 576,460,752,471,521,731 operations, included in N. In target-compression units,

```text
log2(576460752471521731 / 2896) = 47.50015411333749.
```

The claim rounds this upward to `preprocessing_log2 = 47.50016`. There is no nonuniform advice.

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

Support of H1 (stated; it is not measured at width 256):

1. H1 is the generic premise of parallel collision search with distinguished points. Paul C. van Oorschot and Michael J. Wiener, "Parallel Collision Search with Cryptanalytic Applications", *Journal of Cryptology* 12(1):1-28, 1999, DOI 10.1007/PL00003816, model a fixed compression function iterated from fresh starts, without a chosen input difference, by a random function. The generic entries of this track use the same premise: mitchuski 3017c952, 1884db5b, and 4684dfc2; lamb356 3642e1cd; dariolina 6b678689; and 0xplemonade's 7523902c, 7347a2b6, 60dbf898, 332b47e1, 5ed693e8, ff37a322, c9ae3732 (round 64), and Jbenisek's bfcaad61 (round 40); 27984c2d is the current best round-40 entry.
2. Clause (d) fails in the adverse direction only if `g`, along its own iterates, collides less often than a random function by a constant factor `1 - eps`. Such a property would separate this 40-step function from a random function in a way that no published result shows. This entry chooses no input difference and uses no differential property.
3. A deviation that raises the collision hazard helps. Section 4 prices a deficit exactly: 0.00725089 bit for `eps = 0.01`, 0.03700420 bit for `eps = 0.05`, 0.07592903 bit for `eps = 0.10`, and 0.20745402 bit for `eps = 0.25`.
4. The program checks agree with random-function reference values at their scopes. For `proj-k0-w256`, 256 independent uniform 16-bit projections contain a pair with probability 0.392678 per trial, or 100.53 of 256 trials. The expected number of equal pairs is `C(256,2)/2^16 = 0.498047` per trial, or 127.50 over 256 trials. For the exact seven-batch `plan(16)` (unchanged from the round-40 package), the credited lazy-random-function reference over 10,000,000 complete mappings gave probability 0.6958435 with standard error 0.00014548, or 178.14 successes per 256 trials. A participant-run replay of both declared experiments, using the organizer request format and organizer-style per-trial seeds derived from a substitute commitment (not the organizer's own seed material), returned 189 checked width-16 search pairs in 256 trials for `bssha-n16` and 97 checked full-width projection pairs in 256 trials for `proj-k0-w256`; every returned pair was recomputed with `verifier/hash_functions.py:digest(..., "sha256", 40)` and satisfied the declared low-16-bit event. These are within about 1.5 standard deviations of the references (sd about 7.4 and 7.8 trials). The organizer's own counts are produced by its executor at evaluation time. These are consistency checks that can expose implementation-level deviations. No count is used to change the score.

Limitation: H1 cannot be measured at width 256, so these experiments do not measure the full-width collision hazard or the success probability at `2^128` scale.

## 6. Experiments

Two organizer consistency checks run `experiments/bssha.py`. Before dispatch, `bounded_check` runs the byte-exact mirror of the normative C emitter. The organizer recomputes the complete digest of every returned message pair.
`bssha-n16`: per trial, one attempt of the 256-lane search at width 16 (DP = low 2 bits zero, plan(16): 7 batches, cut rule, table, recovery) on the walk g16(x) = the low 16 bits of the complete digest of M(x), x < 2^16. Each batch runs the shipped program on the 256 planes (the 240 high input planes zero), then the experiment's digest network (`DigestNet`, bit-sliced, experiment code only, not in the ledger) inverts walk B, forms cv1 = IV + state and runs block 2; the recovery runs the rolled recovery program and the same inverse and block 2 in scalar form. The trials run side by side: the planes of trial i occupy bits 256 i to 256 i + 255 of each word, so one pass of the program and of the digest network serves every live trial, and each bitwise record acts on every trial's 256 bits alone. The trial returns M(x), M(y) when the attempt succeeded and two nulls otherwise. Checked event: the messages are distinct and their complete 40-step digests agree in the low 16 bits. This is exact, because at width 16 the walk is those 16 digest bits. The width-16 walk differs from the width-256 walk g only in the map after the program (inverse, block 2, low 16 bits); it runs the same program, search, table and recovery.
`proj-k0-w256`: per trial, 256 points at width 256 (source by trial index mod 3: uniform from the seed, counter r + i, iterates of g from 256 seed-derived starts) evaluated with the shipped program; their complete digests are formed by the digest network; the trial returns two points whose digests agree in the low 16 bits when the set holds such a pair. Checked event: as above. It checks at full width the program, the inverse of walk B, the chaining value, block 2 and the message construction.
The experiments check execution, witnesses, and agreement with the scope-matched reference values in Section 5. Their counts do not enter the cost or success bound.
The digest network is built with the same `Gen` class as the kernel. Its inverse of walk B contains a four-variable sum with the nonzero constant `1 + K_38`. In the round-64 port the inherited four-word carry-fusion branch of `Gen._baseline` dropped the corresponding constant `1 + K_62` (the branch is reached when the chosen carry-in count is zero), so the branch is guarded by `not cv` (taken only when the absorbed constant is zero). The guard is kept unchanged from 26d9ad0b and 1f18d544; whether or not the branch is reached at round 40, the self-test checks the guarded digest network against scalar SHA-256. The guard does not change the kernel: all 15 kernel four-variable sums have zero constant, and the emitted stream hash is unchanged by it. The normative C emitter's `addm` contains the same branch (`nv == 4 && !bb`) without the guard; it is unaffected for the same reason, since the kernel has no four-variable sum with a nonzero constant (the C and Python streams are byte-identical). The self-test checks the digest network against scalar SHA-256 on 256 random full-width lanes.

## 7. Memory

Table: 136,455 slots * 48 bits = 818,730 bytes. Slot t belongs to trail t and stores `key + 1`; zero is empty. The maximum key is 281,474,976,708,663, so the sentinel transform fits.
Code: 43,541 body instructions * 4 bytes = 174,164 bytes. The 404 recovery records use 2,020 bytes. The other 1,279 fixed 5-byte instructions use 6,395 bytes. Total code is 182,579 bytes.
Counters and copies use 16,384 bytes; this area holds the fresh word r, the trail counter t, the batch and slice counters, the per-lane age records, the 8 KiB stage-1 plane copy, and the recovery predecessor copies. The 901 registers use 28,832 bytes. The 64-word recovery array uses 2,048 bytes. No advice. Memory peak is `max(623009,1048573) = 1048573` bytes, below `2^20`.
The table size is the largest that fits: `floor(8 * (2^20 - 182579 - 28832 - 16384 - 2048) / 48) - 263 = 136192`. Appendix A derives Tp = 2104 and certifies `P_F >= 0.39`.

## 8. Heuristics, conventions and what is credited

The premise is H1. The 901-register file and native formats are declared machine prices, not statistical premises. Lemma 2 proves the cut count. There is no advice.

Direct dependency: 26d9ad0b-e6f1-4370-abb4-b36aa97ab9e6 (mpjunior92, round 52) supplies the complete program `experiments/bssha.py` (kernel generator, normative C emitter, allocator, rolled recovery, search, table, plan, probability certificate and experiments), its round-port method and the structure and wording of this proof; its round-64 instance 1f18d544-cd04-4177-8739-fad19d55a98a supplies the recovery itemization and the digest-network guard. Through them, 27984c2d-fc4b-4285-a430-c5f364c10a7e (sraiw, round 40) supplies the program, f7b1dea4-2883-45d6-9c0c-89a5d4ad1b1a the recovery compaction, fb8a3bce-1839-4b9a-ab67-76670b4a05c9 the baseline package, b3f10279-3fa4-4d7b-9011-3faa2ae352c8 the fused kernel, schedule, allocator, and recovery design, and ff37a322-c5e7-4656-bb89-02f1a5d0e213 the native-4-byte machine and accounting base. New here: the round-40 instantiation (constants, emitter dimensions, register count, recovery array), the recovery-program prologue for a round count with (ROUNDS - 16) mod 4 = 3, re-chosen tail masks, the checkpoint recovery resolution (pass 1 walks both trails together to their distinguished points keeping D-spaced checkpoints, pass 2 bisects over them; its loss is the term P_rec of Lemma 2, Step 4 (f)), the round-40 wasm build and fuel measurement, and the re-derived round-40 plan, ledger and certificate. The current best round-40 entry is 27984c2d (sraiw, time_log2 123.90836), the round-40 package of the lineage this port carries (Section 8).

## Appendix A. Exact ledger program and its output

The program uses integers and fractions only (the floating-point Chernoff bounds only select B and Tp; the printed rows do not depend on rounding). It prints the exact integer N and the certificate, and `certify` recomputes the bound of Lemma 2 in exact rationals and 60-digit decimals with outward rounding: the line `P_lower certified` is a proved lower bound on P_F, asserted >= 0.39. The same numbers come from `python3 bssha.py --ledger`.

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
        ("charged offset search", OFFSET_SEARCH),
        ("charged selector search", SELECTOR_SEARCH)]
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
residual P_same-batch     7.46702096787298124275444604614274708487297786188764036792347E-37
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
setup and generator                                  168098243
charged offset search                                461900436782186496
charged selector search                              114560315521236992
N = 57750293778716598382544210517634122693149
certificate: 2^12390710 * 2896^100000 <= N^100000 < 2^12390711 * 2896^100000
log2(N/C) = 123.9071061940
time_log2 = 123.90711
```



## Gate-model and addressed-memory accounting (`collision-gates-v3` / `hashsmash-gate-ledger-v3`)

The legacy word-operation summary above is retained from the predecessor filing solely for lineage provenance; all scored work bounds, memory-access prices, compiled stack lowerings, preprocessing programs, and probabilities for the submitted 128-byte (three-block) algorithm are defined and accounted below and in `gate-ledger.json` under `collision-gates-v3` / `hashsmash-gate-ledger-v3` in canonical complete-hash equivalents (`D = 60,998`). Every data-dependent memory read and write and every automatic-storage (compiled call-stack frame) read and write across online event handlers, scalar recovery, fixed setup, final colliding-message assembly, guarded setup emission, count-only builder parameter search (`offsets`, `selectors`, `wiggle_param_search`), and Block-1 prefix mining is priced explicitly via `addressed_memory_caps` with hard `#define` runtime meter caps matching each ledger row (`rows == caps`), and all three freestanding C translation units — `wiggle_emitter_capped.c` (Appendix B.1), `m1_prefix_search_bounded.c` (Appendix B.2), and `fixed_setup_and_assembly_bounded.c` (Appendix B.3), together with their 49-function `gcc-13 -O2 -ffreestanding -fno-builtin -fno-jump-tables -fstack-usage` `.su` / `objdump -dr` / Tarjan-SCC lowering audit (Appendix B.4) — are exhibited verbatim inside this proof and mirrored in `experiments/r40_plain_experiment.py`.

## Complete Dereference-Metered Preprocessing & Setup Lowering, Straight-Line Scalar `M_1` Prefix Circuit, `43,071`-Gate `B_2` Kernel, `192`-Gate `branch_if` Circuit, and Addressed-Memory Ledger

Three-block message family and collision bijection: using fixed 64-byte Block-1 prefix `M_1 = (0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x3027aea4,0x00001903)` under the standard 40-step SHA-256 IV, one startup 40-step target compression (`target_compressions = 1`, `69,058` gates) produces `IV_2 = Compress_40(IV, M_1) = (0x0c0e6639, 0x89639b05, 0xa85e18c5, 0x492eb378, 0x6011d5d4, 0x4daa0538, 0x7a144ca5, 0x1273b69a)`, and exact 8-step algebraic inversion (`fx_solve_pw_from_iv2` in Appendix B.3) yields Block-2 constant prefix `PW[0..7] = (0xd3f1d5d7, 0xad6b9ef1, 0xed9cdafa, 0xc423ddbb, 0xb856127b, 0x810e5f24, 0x35fb3fe5, 0x36d22af2)` forcing the identical Step-8 working state `(0, 0, 0, 0, 0, 0, -K_9, K_9 - K_8)`. For each 256-bit state `x` with big-endian 32-bit words `y_0..y_7`, Block 2 has `W_0..W_7 = PW[0..7]` and `W_{8+k} = (y_k - 1_{8+k in {10,11}} K_{8+k}) mod 2^32` (`OFFSET = {10, 11}`, `cfg_off_mask = 0x03`, `cfg_cb_mask = 0x02`), and `M(x) = M_1 || M_2(x)` is a 128-byte (1,024-bit) message whose FIPS 180-4 padding appends the fixed 64-byte final block `PAD3 = 0x80 || 0^55 || uint64_be(1024)`. Because `x -> M_2(x)` is a bijection on `{0,1}^256`, `x != y` implies `M(x) != M(y)`; and because `enc_invert` bijectively recovers the 40-step Block-2 working state `s_2(x)` from the walk output `g(x) = f(x) XOR q`, `g(x) = g(y)` implies `s_2(x) = s_2(y)`, hence equal chaining values `CV_2 = IV_2 + s_2` and equal complete 3-block 40-step SHA-256 digests `Compress_40(CV_2, PAD3)`. With `couple_zero(cfg_cb = 2)` `W[16]/W[23]` carry fusion and `W[17..22]` splits `[272742526, 4030620218, 3690159672, 3524711316, 0, 2739885604]`, the 4-opcode `B_2` kernel executes `43071` instructions per batch (`33708` XOR, `4625` AND, `3652` OR, `1086` ANDN; `0` MOVs), `top_reg = 924` (`<= 1024`), packed body `172284` B, `slp_sha256 = 5a24f5f7aa8ff4210b627c56bd81401e791126eef9f064dd3b117eccff9cdf3b`, verified `256/256` bit-exact in `experiments/r40_plain_experiment.py` (`64944` bytes `<= 65,536` B, `sha256 = c366b17b5effb8ff1e595efddd481104bbc844271a2cca4cf207f3d87292403b`).

In-candidate straight-line register-only scalar Block-1 `M_1` prefix circuit and compiled stack lowering (`m1_prefix_mining`, `m1_prefix_stack_loads`, `m1_prefix_stack_stores`, `m1_hitbuf_loads`, `m1_hitbuf_stores`): `M_1` is selected inside the candidate by `mine_m1_bounded(0x30261218, 106496, 65536, 100, out_hits)` in `m1_prefix_search_bounded.c` (8269 B, `sha256 = 0928b196f8717e08a41bdf5b9a2995b3ea5b9efd39782e78678b4d0da85f2282`, Appendix B.2; compiled object `m1_miner.o` `sha256 = 4ed92ca9e7ee89f5a469638cfb8ee34cb09d40e6cc7e539c32eaddee67698e21`, flat-arena ELF `__st_e = 0x006f80 <= 0x100000` with `16,384` B = `2^9`-word `.stack` region, `address_bits = 9`) and `experiments/r40_plain_experiment.py`. Inside `score_m1_pair_scalar(u32 m14, u32 m15)`, all 24 message-expansion words, 40 SHA-256 rounds, 8-step `solve_pw` inversion, 3 `W[16]/W[23]` carry tests, and `6 * 5 = 30` split-carry tests are unrolled into a single straight-line scalar 32-bit body (`0` C arrays, `0` constant tables, `0` pointers, `0` loops, and `0` `[` or `]` tokens even after `gcc-13 -E -P`). In the compiled x86-64 object `m1_miner.o` (Appendix B.4), `score_m1_pair_scalar` has static `.su = 56` B, `0` CFG cycles (`0` Tarjan SCCs), `3,160` total instructions (`<= 3,584` charged at entry by `m1_step(3584, 64, 64)`), `43` total frame stack loads (`<= 64`), and `27` total frame stack stores (`<= 64`), while `mine_m1_bounded` has static `.su = 80` B (total stack `56 + 80 = 136` B `< 16,384` B = `2^9 * 32` B) and `1` inner-loop Tarjan SCC of `99` instructions (`<= 512` charged per iteration by `m1_step(512, 64, 64)`), `4` stack loads (`<= 64`, entry+loop `<= 13 <= 64`), and `1` stack store (`<= 64`, entry+loop `<= 11 <= 64`). Across `106,496 * 65,536 = 6,979,321,856` evaluations, runtime meter `m1_step` enforces `M1_EVAL_NM_CAP = 6979321856 * 4096 = 28587302322176` (`m1_prefix_mining`, priced at `signed_divide[64] = 50,099`), `M1_STK_LD_CAP = 6979321856 * 128 = 893353197568` (`m1_prefix_stack_loads`, `load_unsigned`, `width = 64, address_bits = 9`), and `M1_STK_ST_CAP = 6979321856 * 128 = 893353197568` (`m1_prefix_stack_stores`, `store`, `width = 64, address_bits = 9`). Every retained hit write goes through `M1_HST` enforcing `M1_HIT_ST_CAP = 256` (`m1_hitbuf_stores = 256` at `store(width = 32, address_bits = 5)` in the `1,024`-byte = `2^5`-word hit buffer), and every hit read at the entry of `search_wiggle_params_bounded` goes through `HLD_SC/HLD_MK/HLD_14/HLD_15` enforcing `HITBUF_LD_CAP = 256` (`m1_hitbuf_loads = 256` at `load_unsigned(width = 32, address_bits = 5)`).

Complete dereference-instrumented count-only parameter search and compiled x86-64 stack lowering (`offsets`, `selectors`, `wiggle_param_search`, `builder_search_loads`, `builder_search_stores`, `builder_search_stack_loads`, `builder_search_stack_stores`): Appendix B.1 (`wiggle_emitter_capped.c`, 61204 B, `sha256 = 5414b1692d71398d26632dd4b66080d1aed5398147f11678175ca4efa212dd2d`; compiled freestanding object `emitter.o` `sha256 = 252e2673d120658ae8254782f79c0e7796bf6b5702926e5bc4013e47b6ea133f`, `.text = 164712` B, `.data + .bss = 266824` B `< 2^15 * 32` B [`address_bits = 15`], flat-arena ELF `__st_e = 0x06ca00 <= 0x100000` with `16,384` B = `2^9`-word `.stack` [`address_bits = 9`]) eliminates all automatic C arrays and all raw `[` / `]` array subscripts in every function body (`0` raw `[` or `]` tokens exist in any of the `42` function bodies). During parameter search (`cur_phase in {1, 2, 3}`), every static-arena read and write — both inside `count_only_build` and all its callees AND inside all three outer search drivers (`search_offsets_bounded`, `search_selectors_bounded`, `search_wiggle_params_bounded`, including `AH`, `PW`, `cfg_splits`, `wig_spw/ssp/bsp`, `srch_hit_*`, `srch_pw_bank`, and `srch_top_*`) — executes `ALD/ALD2/PLD` (`m_ld(1ULL)`) or `AST/AST2/PST` (`m_st(1ULL)`), incrementing the single cumulative global search counters `srch_ld` and `srch_st` checked on every dereference against `SRCH_LD_CAP = 2^56 = 72057594037927936` (`builder_search_loads`, `load_unsigned`, `width = 64, address_bits = 15`) and `SRCH_ST_CAP = 2^56 = 72057594037927936` (`builder_search_stores`, `store`, `width = 64, address_bits = 15`; measured 32-build run: `srch_ld = 42,797,198` [`~1.34M`/build], `srch_st = 15,141,167` [`~0.47M`/build]). All `42` functions carry `__attribute__((noinline, noclone))` with `<= 6` register arguments (`100%` `static` `.su` frames, `0` dynamic frames, `0` indirect jumps, `nm -u` empty); summing all `42` `.su` frame sizes gives `3760` B and recursive `XOR -> XOR_impl` (`96` B/level) is hard-capped at `XOR_DEPTH_LIMIT = 64`, proving peak stack usage `<= 3760 + 64 * 96 = 9904` B `< 16,384` B (`2^9` aligned 256-bit words, `address_bits = 9`). Every function entry executes `MFN(nm, sld, sst)` strictly dominating (`>=`) that function's total static `objdump -dr` instruction count, total frame stack loads (`pop`/`leave`/`ret`/`%rsp`/`%rbp`), and total frame stack stores (`call`/`push`/`%rsp`/`%rbp`) across all `42/42` functions (Appendix B.4), and every `for`/`while` loop body executes `MLP(768, 80, 64)` strictly dominating the worst-case Tarjan-SCC cycle across the entire compiled object (`87` SCCs audited: max `(700 insns, 61 sld, 47 sst) <= (768, 80, 64)`). Phase-specific non-memory meters `off_nm`, `sel_nm`, `wig_nm` and cumulative search stack meters `srch_sld`, `srch_sst` enforce hard runtime caps matching the ledger (`rows == caps`): `offsets = OFFSETS_NM_CAP = 1641 * 2^48 = 461900436782186496`, `selectors = SELECTORS_NM_CAP = 407 * 2^48 = 114560315521236992`, `wiggle_param_search = WIGGLE_NM_CAP = 14336 * 2^48 = 4035225266123964416` (all at `signed_divide[64] = 50,099`), `builder_search_stack_loads = SRCH_STK_LD_CAP = 2^56` (`load_unsigned`, `width = 64, address_bits = 9`), and `builder_search_stack_stores = SRCH_STK_ST_CAP = 2^56` (`store`, `width = 64, address_bits = 9`).

Plan, exact 60-digit outward-rounded probability certificate, and 1 MiB memory partition: with 3-stage bit-sliced DP filter (`s1_a = 11`, `s1_b = 15`, `s1 = 26`, `W = 96`, `D = 122`), `Tp = 2113`, `kappa = 13`, `tmax = 136757`, `cmax = 7`, `Sb = 2^48`, and `B = 1324518119931912000000000000000000000` (`B_outer = 308388406394960358738899231`), `_B` caches the literal integer `B` and `inflight_m` is lazy (`n != 256` only), so zero floating-point, `exp`, or `log` operations execute during module initialization or the filed `n = 256` attack. Re-evaluating Lemma 2's exact rational / 60-digit outward-rounded `certify(Tp = 2113, B = 1324518119931912000000000000000000000)` on these exact parameters (`S1 = 26, W = 96, KAPPA = 13, tmax = 136757`; `P_rec = 0` identically because `capr = ceil(13 L) + 2^48` bounds every non-cut trail and all three filter caps `e1a_max = 165564930556253991489000000000000064`, `e1b_max = 10347808159765874468062500000000064`, `e2max = 10105271300750061035156250000064` have Chernoff failure `< 3 * e^-1000` inside the `2^-90` reserve) certifies `P_F >= 0.390000001000385926 > 0.39` (`no_collision <= 0.608679780970585922`, `delay <= 0.001151598419336983`, `table_capacity <= 8.548967667730412072`, `cut_halt <= 1.662407675252005888`, `key_false_match <= 0.000064400111334892`). Search memory peak is unchanged at `1048573 <= 1048576` bytes (`3` B headroom, `memory_log2_bytes = 20`): `code = 172284 + 1630 + 6235 = 180149` B; `927` 256-bit registers = `29664` B; `137020` packed 6-byte trail-table slots = `822120` B (`25692 <= 2^15` aligned 256-bit words, `address_bits = 15`); `COUNTERS = 16384` B (`512 = 2^9` aligned 256-bit words, `address_bits = 9`, partitioned disjointly into bytes `0..8191` for the `8 KiB = 2^8`-word Stage-1 hit-copy buffer, `8192..12287` for `births[0..255]` `uint128`, `12288..14335` for `ts[0..255]` `uint64`, and `14336..16383` for scalar counters and `r`); and `ARRAYS = 256` B (`64` aligned 32-bit slots, `address_bits = 6`) for `RecProg32`.

Exhibited `192`-gate `branch_if` circuit and published `select[64] = 192` cap identity (`batch_branches_v11`, `recovery_branches_v11`): every conditional branch in the fixed-record control and recovery machines selects the next 64-bit program counter `PC'[0..63]` between fall-through `PC_fall[0..63]` and target `PC_target[0..63]` from 1-bit condition wire `cond` via the explicit 2:1 Boolean multiplexer circuit `d_i = PC_target[i] XOR PC_fall[i]`, `m_i = cond AND d_i`, `PC'[i] = PC_fall[i] XOR m_i` for `i = 0..63` (fanout of `cond` is free wiring), using `64` two-input `AND` gates and `128` two-input `XOR` gates = `192` Boolean gates, which equals the published `integer_caps_by_width` entry `select` at `width = 64` (`value = 192`). In the main loop, Stage-1a runs `10` `or256`, `1` `not[256]`, `1` `equal[256]` (`511`), and `1` `branch_if` (`B` times); Stage-1b runs `4` `or256`, `1` `not[256]` (`0g`), `1` `equal[256]`, `1` `add[128]` (`634`), `1` `unsigned_compare[128]` (`509`), and `2` `branch_if` (`e1a_max = 165564930556253991489000000000000064` times); Stage-1c runs `11` `or256`, `1` `not[256]` (`0g`), `1` `equal[256]`, `1` `add[128]`, `1` `unsigned_compare[128]`, and `2` `branch_if` (`e1b_max = 10347808159765874468062500000000064` times); inner loop control runs `1` `add[32]` (`154`), `1` `unsigned_compare[32]` (`125`), and `1` `branch_if` (`B` times); outer loop control runs `1` `add[128]`, `1` `unsigned_compare[128]`, and `1` `branch_if` (`B_outer = 308388406394960358738899231` times), giving `batch_branches_v11 = 2*B + 2*e1a_max + 2*e1b_max + B_outer = 3000861717604252138309085358738899487` invocations at `select[64] = 192` gates.

Online event-handler `addressed_memory_caps` and `ctz[256]` accounting (`slice_lane_loads`, `stage1_hit_ctz256`, `stage1_hit_copy_writes`, `stage1_hit_copy_reads`, `finished_table_loads`, `finished_table_stores`, `finished_lane_loads`, `finished_lane_stores`, `cut_lane_loads`, `cut_lane_stores`, `event_plane_reads`, `event_plane_writes`): one-hot lane selection on each of `e2max = 10105271300750061035156250000064` Stage-1c hits is priced directly in `stage1_hit_ctz256 = 10105271300750061035156250000064` at `integer_caps_by_width` `ctz(width = 256) = 1526` gates, while the retained `K = 6,375` rows (`slice_checks = 6117323735251594030161100`, `stage1_hits = 28294759642100170898437500000179200`, `finished_events = 112951167360`, `cut_trails = 29400`) price exclusively non-memory old word-RAM primitives (`add256`, `sub256`, `and256`, `or256`, `xor256`, `not256`, `variable-shift256 = 6,137..6,375`, `comparison256`, `conditional-branch`). Every memory access is charged separately in `addressed_memory_caps`: (a) on each of `slice_n = 4705633642501226177047` slice checks, reading all `256` 128-bit `births[0..255]` entries (`512` 64-bit limbs in the `512`-word `COUNTERS` region, `0 <= addr < 16384 = 2^9 * 32`) is charged as `slice_lane_loads = 2409284424960627802648064` at `load_unsigned(width = 64, address_bits = 9)`; (b) on each of `e2max = 10105271300750061035156250000064` Stage-1c hits, storing all `256` bit-planes into the dedicated `8 KiB` (`256` aligned 256-bit words, `address_bits = 8`, word index `0 <= j < 256`) hit-copy buffer and reading all `256` planes back during lane extraction are charged as `stage1_hit_copy_writes = 2586949452992015625000000000016384` at `write(width = 256, address_bits = 8)` (`197,118` g) and `stage1_hit_copy_reads = 2586949452992015625000000000016384` at `read(width = 256, address_bits = 8)` (`195,840` g); (c) on each of `fin_n = 136758` (`tmax + 1`) finished events, scanning all `137020` packed 6-byte slots in the `822,120`-byte (`25,692 <= 2^15` 256-bit words, byte offset `0 <= 6*s + b < 822120 < 2^15 * 32`) trail table and writing one 6-byte slot are charged as `finished_table_loads = 112431486960` at `load_unsigned(width = 8, address_bits = 15)` and `finished_table_stores = 820548` at `store(width = 8, address_bits = 15)`, while reading and updating the selected lane's `births[l]` (2 x 64-bit) and `ts[l]` (1 x 64-bit) metadata inside `COUNTERS` (`address_bits = 9`) are overcharged by `8` limb loads and `8` limb stores per event (`finished_lane_loads = 1094064`, `finished_lane_stores = 1094064` at `width = 64, address_bits = 9`), and likewise `cut_lane_loads = 56`, `cut_lane_stores = 56` for `cmax = 7` cut events, plus `event_plane_reads = 35011840` and `event_plane_writes = 35011840` (`width = 256, address_bits = 8`) for plane buffer reload/writeback across all finished and cut events.

Scalar `RecProg32` and 2-pass checkpoint-bisection recovery (`recovery_array_reads`, `recovery_array_writes`, `recovery_ram_addr_add8`, `recovery_ram_addr_and8`, `recovery_branches_v11`, `recovery_checkpoint_stores`, `recovery_checkpoint_loads`): `recover()` in `experiments/r40_plain_experiment.py` directly executes the 2-pass checkpoint schedule with `KCHK = 12791`, `D_chk = ceil(capr / 12791) = 2557400980361865793354566506139`, `capr = 32711715939808625362798260180013031`: Pass 1 walks both trails up to `capr` steps storing at most `12,791` 64-byte (`8` x 64-bit limb) checkpoint pairs in the reused `822,120`-byte (`address_bits = 15`) table region (`12791 * 64 = 818624 <= 822120` B); Pass 2 runs `1` initial alignment walk (`<= D_chk - 1` steps), at most `14 <= 16` bisection steps on `[0, 12791]` (caching `alo` so each step runs `1` single-lane walk of `<= D_chk - 1` steps and `1` stored-checkpoint probe), and `1` joint walk of `<= D_chk` steps, totaling `<= capr + 15*(D_chk - 1) + D_chk < capr + 17*D_chk = NB = 32755191756474777081285287810617394` two-lane steps (`2*NB = 65510383512949554162570575621234788` lane calls). `RecProg32` (`326` 5-byte records: `71` init = `40` `S` + `31` `T`; `255` per-lane; `1060` executed records/lane: `313` xor32, `54` and32, `0` or32 at `32` g, `269` add32 at `154` g, `258` rot32/`48` shr32/`18` mov32 at `0` g, `2` `R` at `0` g, `6` `A` at `34` g, `6` `C` at `29` g, `6` `J` branches) initializes `mem[1..7]` and `mem[40..63]` (`31` `T` stores) once; per-call `head` writes `mem[8..15]` (`8` `T`) and the `6` loop iterations (`p[0] = 0,4,8,12,16,20`) read `mem[40..63]` (`24` `L`) and `mem[1..24]` (`24` `L`) and write `mem[16..39]` (`24` `T`), so no call ever reads prior-call data and `f_one` resets only the `10` overwritten scalar registers (`0` `mem` copies, verified across `256` consecutive calls in `--selftest`). Every `L`/`T` computes `idx = (p[z] + imm) & 63` in `0..63` (charged in `recovery_ram_addr_add8` at `add[8] = 34` and `recovery_ram_addr_and8` at `and[8] = 8` for all `5240830681035964333005646049698783071` accesses) and accesses the `256`-byte (`2,048`-wire, `64` x 32-bit aligned slot, `M = 2^6 = 64`, `width = 32`) array, charged as `recovery_array_reads = 3144498408621578599803387629819269824` at `addressed_memory_caps` `read(width = 32, address_bits = 6)` (`3*32*63 = 6,048` g, matching a 63-node `select[32]` mux tree over the `2,048` state wires) and `recovery_array_writes = 2096332272414385733202258419879513247` at `write(width = 32, address_bits = 6)` (`2*63 + 3*32*64 = 6,270` g, bounding a `124`-AND 6-bit one-hot decoder driving `64` `select[32]` write-enable muxes = `6,268` g). Surrounding per-step ops (`NB` times `8` xor256, `10` and256, `8` or256, `17` eq256, `1` add128, `1` ucmp128, `3` spare `K`, `26` moves), `recovery_branches_v11 = 15*NB = 491327876347121656219279317159260910` at `select[64] = 192`, `recovery_residual = 1025551` `K`-ops, `recovery_checkpoint_stores = 102328` (`store`, `width = 64, address_bits = 15`), and `recovery_checkpoint_loads = 1024` (`load_unsigned`, `width = 64, address_bits = 15`) complete recovery.

Complete dereference-instrumented setup emitter (`run()`, `cur_phase == 0`) and exhibited fixed-setup zeroing/packing/assembly program (`fixed_setup`, `fixed_setup_mem_reads`, `fixed_setup_mem_writes`, `fixed_setup_stack_loads`, `fixed_setup_stack_stores`, `wasm_setup`, `builder_setup_loads`, `builder_setup_stores`, `builder_setup_stack_loads`, `builder_setup_stack_stores`): (1) In `wiggle_emitter_capped.c` (Appendix B.1, `61204` B, `sha256 = 5414b1692d71398d26632dd4b66080d1aed5398147f11678175ca4efa212dd2d`), `run()` sets `cur_phase = 0` and executes through the identical `42` `NOINLINE` functions, `ALD/AST/ALD2/AST2/PLD/PST` dereference macros, and `MFN`/`MLP(768, 80, 64)` compiled-frame stack and instruction meters audited in Appendix B.4 (`0` raw `[` or `]` subscripts, `0` automatic arrays, peak stack `9904 < 16,384` B = `2^9` words at `address_bits = 9`, static arena `266824 < 1,048,576` B = `2^15` words at `address_bits = 15`), checking `setup_nm`, `setup_ld`, `setup_st`, `setup_sld`, and `setup_sst` on every step against hard `#define` runtime caps matching the ledger (`rows == caps`): `wasm_setup = SETUP_NM_CAP = 2^40 = 1099511627776` (`signed_divide[64] = 50,099`; measured `setup_nm = 1,869,817,820`), `builder_setup_loads = SETUP_LD_CAP = 2^32 = 4294967296` (`load_unsigned`, `width = 64, address_bits = 15`; measured `setup_ld = 3,583,742`), `builder_setup_stores = SETUP_ST_CAP = 2^32 = 4294967296` (`store`, `width = 64, address_bits = 15`; measured `setup_st = 1,174,931`), `builder_setup_stack_loads = SETUP_STK_LD_CAP = 2^32 = 4294967296` (`load_unsigned`, `width = 64, address_bits = 9`; measured `setup_sld = 203,804,800`), and `builder_setup_stack_stores = SETUP_STK_ST_CAP = 2^32 = 4294967296` (`store`, `width = 64, address_bits = 9`; measured `setup_sst = 149,108,224`), emitting `43,071` records (`924` registers, `174,034` calls, `0` moves, `xor_peak = 1`, `slp_sha256 = 5a24f5f7aa8ff4210b627c56bd81401e791126eef9f064dd3b117eccff9cdf3b`). (2) Appendix B.3 (`fixed_setup_and_assembly_bounded.c`, `9788` B, `sha256 = a8451428dd3773dbfeefa54c75722bdacfb78395bf1b1dbc6e34cf5c8ff3c577`; compiled object `fixed_setup.o` `sha256 = f059853c38b36da20a7dfe11b8cff5af6eb20f007f6f69671912122da6f6a76a`, `.data + .bss = 16896` B `< 1` MiB [`ab = 15`], flat-arena ELF `__st_e = 0x0091e0 <= 0x100000` with `16,384` B `.stack` [`ab = 9`], total `.su = 272` B `< 16,384` B, `0` raw `[` or `]` subscripts in any function body) exhibits `run_fixed_setup_and_assembly_bounded` verbatim across all four fixed-setup and output-assembly routines with exact closed-form and runtime-metered counts (`rows == caps`): `fx_zero_live_state` writes `25,692 + 927 + 512 + 8 = 27,139` 256-bit zero words (`0` reads, `160 + 27,139 * 16 = 434,384` non-mem ops, `(16, 16)` stack ops, `0` loop stack spills); `fx_init_and_pack_256_lanes` reads `1` (`r`) `+ 1` (`pin`) `+ 128 * 256` (`x_t`) `= 32,770` 256-bit words and writes `2 + 64 + 256 + 128 * 2 = 578` 256-bit words (packing `256` initial lanes into `256` bit-planes in `128` 2-plane blocks using 8 scalar GPR accumulators: `256 + 64*12 + 256*10 + 128*(256*40 + 24) = 1,317,376` non-mem ops, `64 + 32,768 * 8 = 262,208` stack loads dominating `scc_rds = 7 <= 8`, `32` stack stores dominating `scc_wrs = 0`); `fx_solve_pw_from_iv2` executes `1` read, `1` write, `320` non-mem ops, and `(16, 16)` stack ops (`0` loops); `fx_assemble_colliding_messages` executes `3` reads, `2 * 4 = 8` writes (`128`-byte colliding pair `M(xa), M(xb)`), `320 + 2 * 192 = 704` non-mem ops, `48 + 2 * 32 = 112` stack loads (`scc_rds = 30 <= 32`), and `32 + 2 * 24 = 80` stack stores (`scc_wrs = 1 <= 24`); plus `run_fixed_setup_and_assembly_bounded` wrapper `(96` non-mem, `16` sld, `16` sst), giving exact totals `fx_nm = 1,752,880 <= FIXED_NM_CAP = 1,835,008` (`fixed_setup`, `signed_divide[64] = 50,099`), `fx_rd = 32,774 <= FIXED_MEM_RD_CAP = 65,536` (`fixed_setup_mem_reads`, `read`, `w = 256, ab = 15`), `fx_wr = 27,726 <= FIXED_MEM_WR_CAP = 65,536` (`fixed_setup_mem_writes`, `write`, `w = 256, ab = 15`), `fx_sld = 262,368 <= FIXED_STK_LD_CAP = 524,288` (`fixed_setup_stack_loads`, `load_unsigned`, `w = 64, ab = 9`), and `fx_sst = 160 <= FIXED_STK_ST_CAP = 512` (`fixed_setup_stack_stores`, `store`, `w = 64, ab = 9`). Total charged work is `absolute_gate_work_bound = 14648220576009487880539147520209996101151098` gates (`time_log2 = 127.497159181003`, `preprocessing_log2 = 67.32762046395`).

### Appendix B.1. In-Candidate Freestanding Dereference- and Stack-Metered Parameter Search (`offsets`, `selectors`, `wiggle_param_search`) and Setup Emitter (`wiggle_emitter_capped.c`)

```c
/* wiggle_emitter_capped.c -- Complete Dereference-Metered & Stack-Lowered Guarded Setup Emitter + Count-Only Parameter Search */
typedef unsigned char u8;
typedef unsigned short u16;
typedef unsigned int u32;
typedef unsigned long long u64;

#define NOINLINE __attribute__((noinline, noclone))
#define AINLINE static inline __attribute__((always_inline))
#define NMAX 43451u
#define NREC 43194u
#define RND 40
#define NST 256u
#define IR(j) (256u+32u*(7u-((j)>>5))+((j)&31u))
#define NODE(s) (((s)>>1)&0x3FFFFu)
#define REG(s) ((s)>>19)
#define ZERO 0u
#define ONE 1u

/* Hard runtime caps == gate-ledger.json category counts (rows == caps): */
#define SETUP_NM_CAP     (1ULL<<40)
#define SETUP_LD_CAP     (1ULL<<32)
#define SETUP_ST_CAP     (1ULL<<32)
#define SETUP_STK_LD_CAP (1ULL<<32)
#define SETUP_STK_ST_CAP (1ULL<<32)

#define OFFSETS_BUILD_CAP      1641u
#define SELECTORS_BUILD_CAP     407u
#define WIGGLE_BUILD_CAP      14336u
#define TOTAL_SEARCH_BUILD_CAP 16384u

#define OFFSETS_NM_CAP   (1641ULL<<48)
#define SELECTORS_NM_CAP (407ULL<<48)
#define WIGGLE_NM_CAP    (14336ULL<<48)
#define SRCH_LD_CAP      (1ULL<<56)
#define SRCH_ST_CAP      (1ULL<<56)
#define SRCH_STK_LD_CAP  (1ULL<<56)
#define SRCH_STK_ST_CAP  (1ULL<<56)
#define HITBUF_LD_CAP    256ULL

/* Single < 1 MiB (<= 2^15 x 256-bit word, address_bits = 15) static builder & search arena (ZERO automatic C arrays): */
static u8 code[NREC][4];
__attribute__((used)) static u8 counters[16384];
static u8 uses[NMAX], oneg[NST], AH[56], info_q[32];
static u32 fb[32], pb[32], W[RND][32], WS[16][32], WCV[16], Wt[32], V[10][32];
static u32 ab[32], mj[32], ch[32], S0[32], s0[32], s1[32], T1[32], T2[32], KW[32], NA[32], NE[32];
static u32 Y[8][32], X2[32], AM[32], A3[32], cse_k[1024], cse_v[1024], ncse, last_cv;
static u32 rec_op[8], rec_a[8], rec_b[8], rec_node[8], rn;
static u32 TB[11][32], FG[32], TT[32], UU[32], SG[32];
static const u32 *AW[8];
static const u32 PERM[8] = {6u,1u,7u,0u,5u,4u,2u,3u};
static u32 oid[NST], oix[NST], oreg[NST], onode[NST], mvi[NST], mvs[NST];
static u32 pass, nn, nin, nO, nE, co, calls, err, kk, nmov, n0, n1, n2, n3, ahi;
static struct { u32 ninst,nreg,nodes,calls,moves,err,xors,ands,ors,sz_code,sz_counters,sz_uses,sz_state,sz_choices,sz_constants; } info;
static const u32 K[RND] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u
};
static u32 PW[8] = {0xd3f1d5d7u,0xad6b9ef1u,0xed9cdafau,0xc423ddbbu,0xb856127bu,0x810e5f24u,0x35fb3fe5u,0x36d22af2u};
static u32 cfg_off_mask = 0x03u, cfg_cb_mask = 0x02u, cfg_cb = 2u, cfg_sel1 = 0x74a40866u, cfg_sel2 = 0x46eb57e6u;
static u32 cfg_splits[6] = {272742526u,4030620218u,3690159672u,3524711316u,0u,2739885604u};

/* Non-recursive static scratch & argument-staging scalars (<= 6 args per fn -> 0 stack-passed args, 100% static .su): */
static u32 xor_depth, xor_peak, xor_gx[65][3], xor_gy[65][3];
static u32 fa_ops[3], fa_vs[3], fa_cs3[3], col_o[3], a3x_r[3], a3x_t[3];
static u32 a3x_d0, a3x_h0, a3x_u0, adduc_ch1;
static u32 a2c_s[32], a2c_C[32], a2c_r[3], a2c_t[3], cb2_s, cb2_un, cb2_Un;
static const u32 *t1_e, *t1_f, *t1_g, *t1_h, *t1_hg, *t1_w0, *t1_w1, *t1_wsp;
static u32 t1_spcv; static int t1_hd;
static const u32 *ch3_B, *ch3_e, *ch3_f, *ch3_g; static u32 ch3_kv;
static const u32 *t1_wd[2], *t1_ws[4], *rnd_ws[3], *ch3_ws[4], *wst_ws[4], *tr_ws4[4], *tr_ws3[3], *tr_bw[8];
static u32 ch3_R1[32], ch3_R2[32], ch3_s[32];
static u32 wig_spw[8], wig_ssp[6], wig_bsp[6];

struct m1_hit_rec { int score, mask; u32 m14, m15; };
static int srch_hit_score[64], srch_hit_mask[64];
static u32 srch_hit_m14[64], srch_hit_m15[64];
static u32 srch_pw_bank[64][8], srch_top_idx[8], srch_top_mask[8], srch_top_cb[8], srch_top_gates[8];
static u32 srch_off_builds, srch_sel_builds, srch_wig_builds, srch_tot_builds;

/* Phase meters (0 = setup run(), 1 = offsets, 2 = selectors, 3 = wiggle_param_search): */
static u32 cur_phase;
static u64 setup_nm, setup_ld, setup_st, setup_sld, setup_sst;
static u64 off_nm, sel_nm, wig_nm, srch_ld, srch_st, srch_sld, srch_sst, hitbuf_ld;

AINLINE void m_nm(u64 n) {
    if (cur_phase == 0u) { setup_nm += n; if (setup_nm > SETUP_NM_CAP) err = 22u; }
    else if (cur_phase == 1u) { off_nm += n; if (off_nm > OFFSETS_NM_CAP) err = 22u; }
    else if (cur_phase == 2u) { sel_nm += n; if (sel_nm > SELECTORS_NM_CAP) err = 22u; }
    else { wig_nm += n; if (wig_nm > WIGGLE_NM_CAP) err = 22u; }
}
AINLINE void m_ld(u64 n) {
    if (cur_phase == 0u) { setup_ld += n; if (setup_ld > SETUP_LD_CAP) err = 22u; }
    else { srch_ld += n; if (srch_ld > SRCH_LD_CAP) err = 22u; }
}
AINLINE void m_st(u64 n) {
    if (cur_phase == 0u) { setup_st += n; if (setup_st > SETUP_ST_CAP) err = 22u; }
    else { srch_st += n; if (srch_st > SRCH_ST_CAP) err = 22u; }
}
AINLINE void m_sld(u64 n) {
    if (cur_phase == 0u) { setup_sld += n; if (setup_sld > SETUP_STK_LD_CAP) err = 22u; }
    else { srch_sld += n; if (srch_sld > SRCH_STK_LD_CAP) err = 22u; }
}
AINLINE void m_sst(u64 n) {
    if (cur_phase == 0u) { setup_sst += n; if (setup_sst > SETUP_STK_ST_CAP) err = 22u; }
    else { srch_sst += n; if (srch_sst > SRCH_STK_ST_CAP) err = 22u; }
}
AINLINE void m_hld(u64 n) {
    hitbuf_ld += n;
    if (hitbuf_ld > HITBUF_LD_CAP) err = 22u;
}

/* Complete static-arena dereference & compiled-frame stack-access instrumentation macros: */
#define MFN(nm, sld, sst) do { m_nm(nm); m_sld(sld); m_sst(sst); } while (0)
#define MLP(nm, sld, sst) do { m_nm(nm); m_sld(sld); m_sst(sst); } while (0)
#define ALD(a, i)         (m_ld(1ULL), (a)[(i)])
#define AST(a, i, v)      do { m_st(1ULL); (a)[(i)] = (v); } while (0)
#define ALD2(a, i, j)     (m_ld(1ULL), (a)[(i)][(j)])
#define AST2(a, i, j, v)  do { m_st(1ULL); (a)[(i)][(j)] = (v); } while (0)
#define AROW(a, i)        (m_nm(1ULL), (a)[(i)])
#define PLD(p, i)         (m_ld(1ULL), (p)[(i)])
#define PST(p, i, v)      do { m_st(1ULL); (p)[(i)] = (v); } while (0)
#define HLD_SC(p, i)      (m_hld(1ULL), (p)[(i)].score)
#define HLD_MK(p, i)      (m_hld(1ULL), (p)[(i)].mask)
#define HLD_14(p, i)      (m_hld(1ULL), (p)[(i)].m14)
#define HLD_15(p, i)      (m_hld(1ULL), (p)[(i)].m15)

static NOINLINE void emit(u32 op, u32 d, u32 a, u32 b) {
    MFN(384ULL, 16ULL, 16ULL);
    if (kk >= NREC) { err = 5u; return; }
    if (op != '^' && op != '&' && op != '|' && op != 'd') { err = 17u; return; }
    u32 idx = kk++;
    u32 opc = op == '^' ? 0u : op == '&' ? 1u : op == '|' ? 2u : 3u;
    u32 w = opc | (d << 2) | (a << 12) | (b << 22);
    AST2(code, idx, 0, (u8)w);
    AST2(code, idx, 1, (u8)(w >> 8));
    AST2(code, idx, 2, (u8)(w >> 16));
    AST2(code, idx, 3, (u8)(w >> 24));
    if (op == '^') n0++; else if (op == '&') n1++; else if (op == '|') n2++; else n3++;
}

static NOINLINE int isfree(u32 r) {
    MFN(160ULL, 16ULL, 16ULL);
    return (int)((ALD(fb, r >> 5) >> (r & 31u)) & 1u);
}

static NOINLINE void release(u32 r) {
    MFN(192ULL, 16ULL, 16ULL);
    u32 w = r >> 5;
    AST(fb, w, ALD(fb, w) | (1u << (r & 31u)));
}

static NOINLINE int okp(u32 r, int sh, u32 id) {
    MFN(224ULL, 16ULL, 16ULL);
    u32 w = r >> 5, in_pb = (ALD(pb, w) >> (r & 31u)) & 1u;
    return sh ? (int)(in_pb && w >= 9u && (w != 14u || id + 260u < ALD(oid, 0u))) : (int)(!in_pb);
}

static NOINLINE u32 take(int prefer, int sh, u32 id) {
    MFN(1536ULL, 256ULL, 224ULL);
    u32 r = 0u, w = 0u;
    if (prefer >= 0 && isfree((u32)prefer)) {
        u32 pw = ((u32)prefer) >> 5;
        AST(fb, pw, ALD(fb, pw) & ~(1u << (((u32)prefer) & 31u)));
        return (u32)prefer;
    }
    if (sh) {
        for (w = 9u; w < 16u; w++) {
            MLP(768ULL, 80ULL, 64ULL);
            u32 m = ALD(fb, w) & ALD(pb, w);
            if ((w != 14u || id + 260u < ALD(oid, 0u)) && m) { r = 32u * w + (u32)__builtin_ctz(m); break; }
        }
        if (w == 16u) w = 32u;
    } else {
        for (w = 0u; w < 32u; w++) {
            MLP(768ULL, 80ULL, 64ULL);
            u32 m = ALD(fb, w) & ~ALD(pb, w);
            if (m) { r = 32u * w + (u32)__builtin_ctz(m); break; }
        }
    }
    if (w == 32u) for (w = 0u; w < 32u; w++) { MLP(768ULL, 80ULL, 64ULL); u32 f = ALD(fb, w); if ((w >> 1) != 7u && f) { r = 32u * w + (u32)__builtin_ctz(f); break; } }
    if (w == 32u) for (w = 0u; w < 32u; w++) { MLP(768ULL, 80ULL, 64ULL); u32 f = ALD(fb, w); if (w != 14u && f) { r = 32u * w + (u32)__builtin_ctz(f); break; } }
    if (w == 32u) for (w = 0u; w < 32u; w++) { MLP(768ULL, 80ULL, 64ULL); u32 f = ALD(fb, w); if (f) { r = 32u * w + (u32)__builtin_ctz(f); break; } }
    if (w == 32u) { err = 8u; return 0u; }
    AST(fb, r >> 5, ALD(fb, r >> 5) & ~(1u << (r & 31u)));
    return r;
}

AINLINE u32 tgt(u32 i) { m_nm(2ULL); return 256u + i; }

static NOINLINE u32 mk(u32 op, u32 x, u32 y) {
    MFN(2816ULL, 416ULL, 160ULL);
    if (++calls > (1u << 20)) { err = 21u; return ZERO; }
    if (op != 3u && NODE(x) > NODE(y)) { u32 t = x; x = y; y = t; }
    u32 a = NODE(x), b = NODE(y), ck = 0u, cs = 0u, probes = 1u;
    if (a <= nin && b <= nin) {
        ck = op | (a << 2) | (b << 11);
        for (cs = (ck * 2654435761u) >> 22; ALD(cse_k, cs); cs = (cs + 1u) & 1023u) {
            MLP(768ULL, 80ULL, 64ULL);
            if (ALD(cse_k, cs) == ck) return ALD(cse_v, cs);
            if (++probes > 8u) { err = 16u; return ZERO; }
        }
        if (++ncse > 900u) { err = 10u; return 0u; }
    } else {
        u32 lim = rn < 8u ? rn : 8u;
        for (u32 d = 0u; d < lim; d++) {
            MLP(768ULL, 80ULL, 64ULL);
            u32 p = (rn - 1u - d) & 7u;
            if (ALD(rec_op, p) == op && ALD(rec_a, p) == a && ALD(rec_b, p) == b) return ALD(rec_node, p);
        }
    }
    u32 id = nn++;
    if (id >= NMAX) { err = 1u; return 0u; }
    if (pass == 0u) {
        u8 ua = ALD(uses, a), ub = ALD(uses, b);
        if (ua == 255u || ub == 255u) { err = 6u; return 0u; }
        AST(uses, a, (u8)(ua + 1u));
        AST(uses, b, (u8)(ALD(uses, b) + 1u));
        u32 ret = id << 1;
        if (ck) { AST(cse_k, cs, ck); AST(cse_v, cs, ret); }
        u32 sl = rn & 7u;
        AST(rec_op, sl, op); AST(rec_a, sl, a); AST(rec_b, sl, b); AST(rec_node, sl, ret);
        rn++;
        return ret;
    }
    u32 rx = REG(x), ry = REG(y);
    int want = -1, dst = -1;
    u8 ua1 = (u8)(ALD(uses, a) - 1u); AST(uses, a, ua1); u32 dx = (ua1 == 0u);
    u8 ub1 = (u8)(ALD(uses, b) - 1u); AST(uses, b, ub1); u32 dy = (ub1 == 0u);
    if (co < nE && ALD(oid, co) == id) want = (int)tgt(ALD(oix, co));
    int sh = (ALD(uses, id) <= 3u && id + 260u < ALD(oid, 32u) && want < 0);
    if (want >= 0) {
        if (isfree((u32)want)) dst = (int)take(want, 0, 0u);
        else { if (dx && rx == (u32)want) dst = want; if (dy && ry == (u32)want) dst = want; }
    }
    if (dst < 0) {
        if (dx && (okp(rx, sh, id) || rx == (u32)want)) dst = (int)rx;
        else if (dy && (okp(ry, sh, id) || ry == (u32)want)) dst = (int)ry;
    }
    if (dx && rx != (u32)dst) release(rx);
    if (dy && ry != (u32)dst) release(ry);
    if (dst < 0) dst = (int)take(-1, sh, id);
    if (dst == want) { u32 dw = ((u32)dst) >> 5; AST(pb, dw, ALD(pb, dw) & ~(1u << (((u32)dst) & 31u))); }
    emit(op == 0u ? '^' : op == 1u ? '&' : op == 2u ? '|' : 'd', (u32)dst, rx, ry);
    while (co < nE && ALD(oid, co) == id) {
        MLP(768ULL, 80ULL, 64ULL);
        u32 ix = ALD(oix, co); co++;
        AST(oreg, ix, (u32)dst);
    }
    if (ALD(uses, id) == 0u) { err = 9u; release((u32)dst); }
    u32 ret = (id << 1) | (((u32)dst) << 19);
    if (ck) { AST(cse_k, cs, ck); AST(cse_v, cs, ret); }
    u32 sl = rn & 7u;
    AST(rec_op, sl, op); AST(rec_a, sl, a); AST(rec_b, sl, b); AST(rec_node, sl, ret);
    rn++;
    return ret;
}

static NOINLINE int gate_of(u32 s, u32 *out) {
    MFN(512ULL, 64ULL, 48ULL);
    u32 lim = rn < 8u ? rn : 8u;
    for (u32 d = 0u; d < lim; d++) {
        MLP(768ULL, 80ULL, 64ULL);
        u32 p = (rn - 1u - d) & 7u;
        if (NODE(ALD(rec_node, p)) == NODE(s)) {
            PST(out, 0, ALD(rec_op, p));
            PST(out, 1, ALD(rec_a, p) << 1);
            PST(out, 2, ALD(rec_b, p) << 1);
            return 1;
        }
    }
    return 0;
}

static NOINLINE u32 XOR(u32 x, u32 y);

static NOINLINE u32 XOR_impl(u32 x, u32 y) {
    MFN(768ULL, 32ULL, 32ULL);
    if (++calls > (1u << 20)) { err = 21u; return ZERO; }
    if (!NODE(x)) return y ^ (x & 1u);
    if (!NODE(y)) return x ^ (y & 1u);
    if (NODE(x) == NODE(y)) return (x ^ y) & 1u;
    u32 dp = xor_depth, inv = (x ^ y) & 1u;
    u32 *gx = AROW(xor_gx, dp), *gy = AROW(xor_gy, dp);
    int hx = gate_of(x, gx), hy = gate_of(y, gy);
    if (hx && PLD(gx, 0) == 0u) {
        u32 gx1 = PLD(gx, 1), gx2 = PLD(gx, 2);
        if (NODE(gx1) == NODE(y) || NODE(gx2) == NODE(y)) {
            u32 r = NODE(gx1) == NODE(y) ? gx2 : gx1;
            return (r & ~1u) | inv;
        }
    }
    if (hy && PLD(gy, 0) == 0u) {
        u32 gy1 = PLD(gy, 1), gy2 = PLD(gy, 2);
        if (NODE(gy1) == NODE(x) || NODE(gy2) == NODE(x)) {
            u32 r = NODE(gy1) == NODE(x) ? gy2 : gy1;
            return (r & ~1u) | inv;
        }
    }
    if (hx && hy && PLD(gx, 0) == 0u && PLD(gy, 0) == 0u) {
        u32 gx1 = PLD(gx, 1), gx2 = PLD(gx, 2), gy1 = PLD(gy, 1), gy2 = PLD(gy, 2);
        u32 c = 0u, l = 0u, r = 0u;
        if (NODE(gx1) == NODE(gy1))      { c = gx1; l = gx2; r = gy2; }
        else if (NODE(gx1) == NODE(gy2)) { c = gx1; l = gx2; r = gy1; }
        else if (NODE(gx2) == NODE(gy1)) { c = gx2; l = gx1; r = gy2; }
        else if (NODE(gx2) == NODE(gy2)) { c = gx2; l = gx1; r = gy1; }
        if (c) {
            u32 z = XOR(l & ~1u, r & ~1u);
            return (z & ~1u) | ((z ^ inv) & 1u);
        }
    }
    return mk(0u, x, y) ^ ((x ^ y) & 1u);
}

static NOINLINE u32 XOR(u32 x, u32 y) {
    MFN(160ULL, 16ULL, 16ULL);
    if (++xor_depth > 64u) { err = 20u; xor_depth--; return ZERO; }
    if (xor_depth > xor_peak) xor_peak = xor_depth;
    u32 z = XOR_impl(x, y);
    xor_depth--;
    return z;
}

static NOINLINE u32 AND(u32 x, u32 y) {
    MFN(192ULL, 16ULL, 16ULL);
    if (++calls > (1u << 20)) { err = 21u; return ZERO; }
    if (!NODE(x)) return (x & 1u) == 0u ? ZERO : y;
    if (!NODE(y)) return (y & 1u) == 0u ? ZERO : x;
    if (NODE(x) == NODE(y)) return x == y ? x : ZERO;
    if (!(x & 1u) && !(y & 1u)) return mk(1u, x, y);
    if ((x & 1u) && (y & 1u)) return mk(2u, x, y) | 1u;
    u32 p = (x & 1u) == 0u ? x : y, q = (x & 1u) == 0u ? y : x;
    return mk(3u, p, q ^ 1u);
}

AINLINE u64 pack_sc(u32 s, u32 c) { return ((u64)s) | (((u64)c) << 32); }

static NOINLINE u64 fa(u32 a, u32 b, u32 c) {
    MFN(1152ULL, 64ULL, 48ULL);
    AST(fa_ops, 0, a); AST(fa_ops, 1, b); AST(fa_ops, 2, c);
    AST(fa_cs3, 0, 0u); AST(fa_cs3, 1, 0u); AST(fa_cs3, 2, 0u);
    u32 nv = 0u, k = 0u, nc = 0u;
    for (u32 i = 0u; i < 3u; i++) {
        MLP(768ULL, 80ULL, 64ULL);
        u32 oi = ALD(fa_ops, i);
        if (!NODE(oi)) { AST(fa_cs3, nc, oi & 1u); nc++; k ^= oi & 1u; }
        else { AST(fa_vs, nv, oi); nv++; }
    }
    if (nv == 3u) {
        u32 p = 0u, x = 0u, y = 0u;
        for (u32 pi = 0u; pi < 3u; pi++) {
            MLP(768ULL, 80ULL, 64ULL);
            u32 o0 = ALD(fa_vs, pi == 0u ? 1u : 0u), o1 = ALD(fa_vs, pi == 2u ? 1u : 2u);
            if ((o0 & 1u) == (o1 & 1u)) { p = ALD(fa_vs, pi); x = o0; y = o1; break; }
        }
        u32 u = XOR(x, p), s = XOR(u, y), w = XOR(y, p), an = AND(u, w);
        return pack_sc(s, XOR(an, p));
    }
    if (nv == 2u) {
        u32 x = ALD(fa_vs, 0), y = ALD(fa_vs, 1), t = XOR(x, y), s = t ^ k;
        if ((x & 1u) == (y & 1u)) {
            if (k == 0u) return pack_sc(s, AND(x, y));
            return pack_sc(s, AND(x ^ 1u, y ^ 1u) ^ 1u);
        }
        u32 nt = t ^ 1u;
        u32 xx = (x & 1u) == (nt & 1u) ? x : y, xt = (x & 1u) == (t & 1u) ? x : y;
        if (k == 0u) return pack_sc(s, AND(xx, nt));
        return pack_sc(s, AND(xt ^ 1u, t ^ 1u) ^ 1u);
    }
    if (nv == 1u) {
        u32 x = ALD(fa_vs, 0), k1 = ALD(fa_cs3, 0), k2 = ALD(fa_cs3, 1);
        return pack_sc(x ^ k, (k1 == 1u && k2 == 1u) ? ONE : (k1 == 0u && k2 == 0u) ? ZERO : x);
    }
    u32 kk3 = ALD(fa_cs3, 0) + ALD(fa_cs3, 1) + ALD(fa_cs3, 2);
    return pack_sc((kk3 % 2u == 0u) ? ZERO : ONE, kk3 >= 2u ? ONE : ZERO);
}

static NOINLINE void constw(u32 *w, u32 val) {
    MFN(320ULL, 48ULL, 48ULL);
    for (u32 i = 0u; i < 32u; i++) { MLP(768ULL, 80ULL, 64ULL); PST(w, i, (val >> i) & 1u); }
}

static NOINLINE void addc(const u32 *A, const u32 *B, u32 *out, u32 c) {
    MFN(384ULL, 32ULL, 32ULL);
    for (u32 i = 0u; i < 32u; i++) {
        MLP(768ULL, 80ULL, 64ULL);
        if (i == 31u) PST(out, i, XOR(XOR(PLD(A, i), PLD(B, i)), c));
        else { u64 sc = fa(PLD(A, i), PLD(B, i), c); PST(out, i, (u32)sc); c = (u32)(sc >> 32); }
    }
}

static NOINLINE void add(const u32 *A, const u32 *B, u32 *out) { MFN(128ULL, 16ULL, 16ULL); addc(A, B, out, ZERO); }
AINLINE u32 tz(u32 v) { m_nm(4ULL); return v ? (u32)__builtin_ctz(v) : 32u; }
static NOINLINE u32 OR(u32 x, u32 y) { MFN(128ULL, 16ULL, 16ULL); return AND(x ^ 1u, y ^ 1u) ^ 1u; }

static NOINLINE void colr(const u32 *t, u32 u, u32 U, int oU, int rev, u32 *r) {
    MFN(1408ULL, 96ULL, 48ULL);
    u32 t0 = PLD(t, 0), t1 = PLD(t, 1), t2 = PLD(t, 2), pt = (U ^ u) & 1u;
    AST(col_o, 0, t0); AST(col_o, 1, t1); AST(col_o, 2, t2);
    int tm = 1;
    if ((t0 & 1u) == (t1 & 1u) && (t1 & 1u) == (t2 & 1u)) tm = ((t0 & 1u) == pt) ? 1 : 2;
    else for (int zi = 0; zi < 3; zi++) {
        MLP(768ULL, 80ULL, 64ULL);
        u32 z = (u32)(rev ? 2 - zi : zi), tz_v = PLD(t, z);
        if ((tz_v & 1u) == pt) {
            u32 a = PLD(t, z == 0u ? 1u : 0u), b = PLD(t, 2u - (z == 2u ? 1u : 0u)), up = (u & 1u) ^ 1u;
            AST(col_o, 0, (a & 1u) == up ? b : a);
            AST(col_o, 1, (a & 1u) == up ? a : (b & 1u) == up ? b : tz_v);
            AST(col_o, 2, ((a & 1u) == up || (b & 1u) == up) ? tz_v : b);
            tm = ((a & 1u) != up && (b & 1u) != up) ? 1 : 0;
            break;
        }
    }
    u32 x = ALD(col_o, 0), y = ALD(col_o, 1), z = ALD(col_o, 2);
    if (tm == 1) {
        u32 w = XOR(y, U), n8 = XOR(z, w);
        PST(r, 0, XOR(x, n8));
        u32 n6 = OR(U, XOR(y, u));
        PST(r, 1, oU ? 0u : XOR(n6, w));
        PST(r, 2, XOR(n6, AND(n8, XOR(x, w))));
        return;
    }
    if (tm == 2) {
        u32 w5 = XOR(x, y), w6 = XOR(z, w5);
        PST(r, 0, XOR(U, w6));
        u32 w9 = XOR(u, w6), w10 = OR(U, w9 ^ 1u), w11 = OR(w5, XOR(x, z));
        PST(r, 1, oU ? 0u : XOR(w6, w10 ^ 1u));
        PST(r, 2, XOR(w10, w11 ^ 1u));
        return;
    }
    u32 n5 = XOR(z, U), n9 = XOR(x, n5);
    PST(r, 0, XOR(y, n9));
    u32 n6 = XOR(x, y), n8 = OR(U, XOR(z, u)), n11 = AND(n6 ^ 1u, n9);
    PST(r, 1, oU ? 0u : XOR(n5, n11));
    PST(r, 2, XOR(n8, n11));
}

static NOINLINE void col(const u32 *t, u32 u, u32 U, int oU, u32 *r) {
    MFN(128ULL, 16ULL, 16ULL);
    colr(t, u, U, oU, 0, r);
}

/* flags: bits 0..1 = cin, bit 2 = has_d0 (a3x_d0), bit 3 = has_h0 (a3x_h0, a3x_u0) -> 5 args total (0 stack args) */
static NOINLINE void add3x(const u32 *A, const u32 *B, const u32 *C, u32 *out, u32 flags) {
    MFN(1408ULL, 80ULL, 64ULL);
    u32 cin = flags & 3u, u = 0u, U = 0u;
    if (flags & 8u) {
        u64 sc = fa(PLD(B, 0), PLD(C, 0), cin ? ONE : ZERO);
        u32 sw0 = (u32)sc, h0_v = a3x_h0, u0_v = a3x_u0; u = (u32)(sc >> 32);
        PST(out, 0, XOR(u0_v, sw0));
        u32 w = XOR(h0_v, sw0), cm;
        if (NODE(u0_v) && NODE(w) && NODE(u0_v) != NODE(w) && (u0_v & 1u) != (w & 1u)) cm = XOR(AND(u0_v ^ 1u, w), sw0);
        else cm = XOR(AND(u0_v, w), h0_v);
        U = XOR(u, cm);
    } else if (cin == 0u) {
        u64 sc = fa(PLD(A, 0), PLD(B, 0), PLD(C, 0));
        u32 o0 = (u32)sc; U = (u32)(sc >> 32);
        if (flags & 4u) {
            u64 sc2 = fa(o0, a3x_d0, ZERO);
            o0 = (u32)sc2; u = (u32)(sc2 >> 32);
            U = XOR(U, u);
        }
        PST(out, 0, o0);
    } else if (cin == 2u) {
        u64 sc = fa(PLD(A, 0), PLD(B, 0), PLD(C, 0));
        PST(out, 0, (u32)sc);
        u = ONE; U = ((u32)(sc >> 32)) ^ 1u;
    } else {
        AST(a3x_t, 0, PLD(A, 0)); AST(a3x_t, 1, PLD(B, 0)); AST(a3x_t, 2, PLD(C, 0));
        u32 p = 0u, x = 0u, y = 0u;
        for (u32 pi = 0u; pi < 3u; pi++) {
            MLP(768ULL, 80ULL, 64ULL);
            u32 o0 = ALD(a3x_t, pi == 0u ? 1u : 0u), o1 = ALD(a3x_t, pi == 2u ? 1u : 2u);
            if ((o0 & 1u) == (o1 & 1u)) { p = ALD(a3x_t, pi); x = o0; y = o1; break; }
        }
        u32 u0 = XOR(x, p);
        PST(out, 0, XOR(u0, y ^ 1u));
        u = p; U = OR(u0, XOR(y, p));
    }
    for (u32 i = 1u; i < 31u; i++) {
        MLP(768ULL, 80ULL, 64ULL);
        AST(a3x_t, 0, PLD(A, i)); AST(a3x_t, 1, PLD(B, i)); AST(a3x_t, 2, PLD(C, i));
        col(a3x_t, u, U, i == 30u, a3x_r);
        PST(out, i, ALD(a3x_r, 0)); u = ALD(a3x_r, 1); U = ALD(a3x_r, 2);
    }
    PST(out, 31, XOR(XOR(XOR(PLD(A, 31), PLD(B, 31)), PLD(C, 31)), U));
}

static NOINLINE void add3(const u32 *A, const u32 *B, const u32 *C, u32 *out, u32 cin) {
    MFN(128ULL, 16ULL, 16ULL);
    add3x(A, B, C, out, cin & 3u);
}

static NOINLINE void add2c(const u32 *A, const u32 *B, u32 *out, u32 cv) {
    MFN(1792ULL, 160ULL, 112ULL);
    u32 cin = tz(cv - 1u) > tz(cv) ? 1u : 0u, cv2 = cv - cin;
    if (!cv2) { addc(A, B, out, cin ? ONE : ZERO); return; }
    u32 k = tz(cv2), c = cin ? ONE : ZERO;
    for (u32 i = 0u; i < k; i++) {
        MLP(768ULL, 80ULL, 64ULL);
        u64 sc = fa(PLD(A, i), PLD(B, i), c);
        AST(a2c_s, i, (u32)sc); c = (u32)(sc >> 32);
    }
    if (k == 31u) {
        AST(a2c_s, 31, XOR(XOR(PLD(A, 31), PLD(B, 31)), c ^ 1u));
        for (u32 i = 0u; i < 32u; i++) { MLP(768ULL, 80ULL, 64ULL); PST(out, i, ALD(a2c_s, i)); }
        return;
    }
    u32 ak = PLD(A, k), bk = PLD(B, k), u0 = XOR(ak, c), u = c;
    AST(a2c_s, k, XOR(u0, bk ^ 1u));
    u32 U = OR(u0, XOR(bk, c));
    constw(a2c_C, cv2);
    for (u32 i = k + 1u; i < 30u; i++) {
        MLP(768ULL, 80ULL, 64ULL);
        AST(a2c_t, 0, ALD(a2c_C, i)); AST(a2c_t, 1, PLD(A, i)); AST(a2c_t, 2, PLD(B, i));
        colr(a2c_t, u, U, 0, 1, a2c_r);
        AST(a2c_s, i, ALD(a2c_r, 0)); u = ALD(a2c_r, 1); U = ALD(a2c_r, 2);
    }
    if (k < 30u) {
        u32 a = PLD(A, 30), b = PLD(B, 30), g0, g1, g2, g3, g4, g5;
        if ((cv2 >> 30) & 1u) {
            g0 = XOR(a, b); g1 = XOR(a, u); g2 = AND(U ^ 1u, g1 ^ 1u);
            g3 = XOR(U, g0); g4 = AND(b, g3); g5 = XOR(g2, g4);
            AST(a2c_s, 30, g3 ^ 1u); U = g5 ^ 1u;
        } else {
            g0 = XOR(a, U); g1 = XOR(b, g0); g2 = XOR(u, g0);
            g3 = AND(b ^ 1u, g1); g4 = AND(U ^ 1u, g2 ^ 1u); g5 = XOR(g3, g4);
            AST(a2c_s, 30, g1); U = g5 ^ 1u;
        }
    }
    AST(a2c_s, 31, XOR(XOR(XOR(PLD(A, 31), PLD(B, 31)), ALD(a2c_C, 31)), U));
    for (u32 i = 0u; i < 32u; i++) { MLP(768ULL, 80ULL, 64ULL); PST(out, i, ALD(a2c_s, i)); }
}

static NOINLINE void addm_fb(u32 *out, const u32 *const *ws, int n, int force_bb) {
    MFN(3072ULL, 416ULL, 320ULL);
    u32 cv = 0u, bb = 0u, used_b = 0u; int nv = 0;
    for (int k = 0; k < n; k++) {
        MLP(768ULL, 80ULL, 64ULL);
        const u32 *wk = PLD(ws, k);
        int c = 1;
        for (u32 i = 0u; i < 32u; i++) { MLP(768ULL, 80ULL, 64ULL); if (NODE(PLD(wk, i))) { c = 0; break; } }
        if (c) {
            u32 v = 0u;
            for (u32 i = 0u; i < 32u; i++) { MLP(768ULL, 80ULL, 64ULL); v |= (PLD(wk, i) & 1u) << i; }
            cv += v;
        } else {
            AST(AW, nv, wk); nv++;
        }
    }
    if (!nv) { constw(out, cv); last_cv = 0u; return; }
    u32 cid = ahi;
    if (ahi >= 56u) { err = 18u; return; }
    ahi++;
    u8 ahv = ALD(AH, cid);
    if (force_bb < 0 && ahv) force_bb = (int)(ahv - 1u);
    if (nv == 2 && cv && force_bb < 0) {
        if (cid == 20u || cid == 23u || cid == 24u || cid == 27u) {
            add2c(ALD(AW, 0), ALD(AW, 1), out, cv); last_cv = 0u;
            for (u32 i = 0u; i < 32u; i++) { MLP(768ULL, 80ULL, 64ULL); AST(X2, i, PLD(out, i)); }
            return;
        }
        if (cid == 16u || cid == 18u || cid == 22u) {
            u32 rem = cid == 18u ? 0u - ALD(K, 17) : cid == 22u ? 4u - ALD(K, 19) : 6u - ALD(PW, 7) - ALD(K, 23);
            add2c(ALD(AW, 0), ALD(AW, 1), X2, cv - rem); last_cv = rem;
            constw(KW, rem); add(X2, KW, out); return;
        }
    }
    if (force_bb >= 0) bb = (u32)force_bb;
    else if (cv) for (u32 k = 1u; k < (u32)nv; k++) { MLP(768ULL, 80ULL, 64ULL); if (tz(cv - k) > tz(cv - bb)) bb = k; }
    if (nv == 4 && !bb) {
        const u32 *aw2 = ALD(AW, 2);
        a3x_d0 = PLD(aw2, 0);
        add3x(ALD(AW, 0), ALD(AW, 1), ALD(AW, 3), AM, 4u);
        for (u32 i = 0u; i < 32u; i++) { MLP(768ULL, 80ULL, 64ULL); AST(KW, i, i ? PLD(aw2, i) : ZERO); }
        add(AM, KW, out); last_cv = 0u;
        for (u32 i = 0u; i < 32u; i++) { MLP(768ULL, 80ULL, 64ULL); AST(X2, i, PLD(out, i)); }
        return;
    }
    while (nv > 2) {
        MLP(768ULL, 80ULL, 64ULL);
        u32 c3 = bb - used_b; if (c3 > 2u) c3 = 2u;
        used_b += c3;
        add3(ALD(AW, 0), ALD(AW, 1), ALD(AW, 2), A3, c3);
        AST(AW, 0, A3);
        for (int k = 1; k < nv - 2; k++) { MLP(768ULL, 80ULL, 64ULL); AST(AW, k, ALD(AW, k + 2)); }
        nv -= 2;
    }
    const u32 *aw0 = ALD(AW, 0);
    for (u32 i = 0u; i < 32u; i++) { MLP(768ULL, 80ULL, 64ULL); AST(AM, i, PLD(aw0, i)); }
    for (int k = 1; k < nv; k++) {
        MLP(768ULL, 80ULL, 64ULL);
        u32 c1 = used_b < bb ? 1u : 0u; used_b += c1;
        addc(AM, ALD(AW, k), AM, c1 ? ONE : ZERO);
    }
    cv -= used_b; last_cv = cv;
    for (u32 i = 0u; i < 32u; i++) { MLP(768ULL, 80ULL, 64ULL); AST(X2, i, ALD(AM, i)); }
    if (cv) { constw(KW, cv); add(AM, KW, AM); }
    for (u32 i = 0u; i < 32u; i++) { MLP(768ULL, 80ULL, 64ULL); PST(out, i, ALD(AM, i)); }
}

static NOINLINE void addm(u32 *out, const u32 *const *ws, int n) { MFN(128ULL, 16ULL, 16ULL); addm_fb(out, ws, n, -1); }

static NOINLINE void sigma(u32 *out, const u32 *A, int r1, int r2, int r3, int shift) {
    MFN(384ULL, 32ULL, 32ULL);
    for (int j = 0; j < 32; j++) {
        MLP(768ULL, 80ULL, 64ULL);
        u32 t = XOR(PLD(A, (j + r1) & 31), PLD(A, (j + r2) & 31));
        u32 z = shift ? (j + r3 < 32 ? PLD(A, j + r3) : ZERO) : PLD(A, (j + r3) & 31);
        PST(out, j, XOR(t, z));
    }
}

AINLINE u32 inp(u32 j) { m_nm(4ULL); return ((1u + j) << 1) | (IR(j) << 19); }

static NOINLINE void outp(u32 i, u32 s) {
    MFN(224ULL, 16ULL, 16ULL);
    if (pass == 0u) { AST(onode, i, NODE(s)); AST(oneg, i, (u8)(s & 1u)); }
}

static NOINLINE void addu(const u32 *A, const u32 *u, u32 c1, int has_ch1, u32 ch1_v, u32 *out) {
    MFN(640ULL, 48ULL, 32ULL);
    u32 c = ZERO; PST(out, 0, ZERO);
    if (has_ch1) { u64 sc = fa(PLD(A, 1), ch1_v, c1 ? ONE : ZERO); PST(out, 1, (u32)sc); c = (u32)(sc >> 32); }
    else { u32 u1 = PLD(u, 1), a1 = PLD(A, 1); PST(out, 1, u1 ^ c1); c = c1 ? OR(a1, u1) : AND(a1, u1 ^ 1u); }
    for (u32 i = 2u; i < 31u; i++) {
        MLP(768ULL, 80ULL, 64ULL);
        u32 ui = PLD(u, i), ai = PLD(A, i);
        PST(out, i, XOR(ui, c));
        u32 w = XOR(ai, c);
        if (NODE(ui) && NODE(w) && NODE(ui) != NODE(w) && (ui & 1u) != (w & 1u)) c = XOR(AND(ui ^ 1u, w), c);
        else c = XOR(AND(ui, w), ai);
    }
    PST(out, 31, XOR(PLD(u, 31), c));
}

static NOINLINE void col_uc_b2(u32 h, u32 u, u32 uc, u32 U, u32 cb, u32 oU) {
    MFN(320ULL, 32ULL, 32ULL);
    u32 g0, g1, g2, g3;
    if (oU) {
        if (!cb) { g0 = AND(h ^ 1u, u ^ 1u); g1 = XOR(u, uc); g2 = AND(U ^ 1u, g1); g3 = XOR(u, U); cb2_s = g3; cb2_un = ZERO; cb2_Un = XOR(g0, g2) ^ 1u; }
        else     { g0 = AND(h, u ^ 1u); g1 = XOR(u, uc); g2 = XOR(u, U); g3 = AND(U ^ 1u, g1 ^ 1u); cb2_s = g2 ^ 1u; cb2_un = ZERO; cb2_Un = XOR(g0, g3) ^ 1u; }
    } else {
        if (!cb) { g0 = XOR(u, U); g1 = XOR(h, U); g2 = AND(uc, U ^ 1u); g3 = AND(u ^ 1u, g1); cb2_s = g0; cb2_un = g2; cb2_Un = XOR(g3, XOR(U, g2)); }
        else     { g0 = AND(uc, U ^ 1u); g1 = XOR(h, U); g2 = AND(u ^ 1u, g1 ^ 1u); cb2_s = XOR(u, U) ^ 1u; cb2_un = XOR(U, g0); cb2_Un = XOR(g0, g2) ^ 1u; }
    }
}

/* 6 args total (ch1_v passed in adduc_ch1) -> 0 stack args */
static NOINLINE u32 adduc(const u32 *A, const u32 *u, u32 cv, u32 c1, int has_ch1, u32 *out) {
    MFN(1024ULL, 64ULL, 32ULL);
    u32 ch1_v = adduc_ch1;
    if (!cv) { addu(A, u, c1, has_ch1, ch1_v, out); return 0u; }
    u32 k = tz(cv);
    if (k <= 1u || k >= 31u) { addu(A, u, c1, has_ch1, ch1_v, out); return cv; }
    u32 c = ZERO; PST(out, 0, ZERO);
    if (has_ch1) { u64 sc = fa(PLD(A, 1), ch1_v, c1 ? ONE : ZERO); PST(out, 1, (u32)sc); c = (u32)(sc >> 32); }
    else if (c1) { u32 u1 = PLD(u, 1); PST(out, 1, u1 ^ 1u); c = OR(PLD(A, 1), u1); }
    else         { u32 u1 = PLD(u, 1); PST(out, 1, u1); c = AND(PLD(A, 1), u1 ^ 1u); }
    for (u32 i = 2u; i < k; i++) {
        MLP(768ULL, 80ULL, 64ULL);
        u32 ui = PLD(u, i), ai = PLD(A, i);
        PST(out, i, XOR(ui, c));
        u32 w = XOR(ai, c);
        c = XOR(AND(ui, w), ai);
    }
    u32 uk = PLD(u, k), ak = PLD(A, k);
    PST(out, k, XOR(uk, c) ^ 1u);
    u32 U = OR(uk, XOR(ak, c)), uc = k < 30u ? ak : ZERO;
    for (u32 i = k + 1u; i < 31u; i++) {
        MLP(768ULL, 80ULL, 64ULL);
        col_uc_b2(PLD(A, i), PLD(u, i), uc, U, (cv >> i) & 1u, i == 30u);
        PST(out, i, cb2_s); uc = cb2_un; U = cb2_Un;
    }
    PST(out, 31, XOR(PLD(u, 31), U) ^ ((cv >> 31) & 1u));
    return 0u;
}

/* Inputs t1_e..t1_hd staged in static scalars -> 1 arg total (0 stack args) */
static NOINLINE u32 t1hg_run(u32 *o) {
    MFN(2048ULL, 192ULL, 176ULL);
    const u32 *e = t1_e, *f = t1_f, *g = t1_g, *h = t1_h, *hg = t1_hg, *w0 = t1_w0, *w1 = t1_w1, *w_sp = t1_wsp;
    u32 sp_cv = t1_spcv; int has_d = t1_hd;
    for (u32 j = 0u; j < 32u; j++) { MLP(768ULL, 80ULL, 64ULL); AST(FG, j, XOR(PLD(f, j), PLD(g, j))); }
    u32 has_h = 0u, ch1 = 0u; int has_ch1 = 0;
    for (u32 j = 0u; j < 32u; j++) { MLP(768ULL, 80ULL, 64ULL); if (NODE(PLD(h, j))) has_h = 1u; }
    u32 e1 = PLD(e, 1), fg1 = ALD(FG, 1);
    if (has_h && NODE(e1) && NODE(fg1) && (e1 & 1u) != (fg1 & 1u)) { ch1 = XOR(PLD(f, 1), AND(e1 ^ 1u, fg1)); has_ch1 = 1; }
    for (u32 j = 0u; j < 32u; j++) { MLP(768ULL, 80ULL, 64ULL); AST(TT, j, (j == 1u && has_ch1) ? 0u : AND(PLD(e, j), ALD(FG, j))); }
    for (u32 j = 0u; j < 32u; j++) { MLP(768ULL, 80ULL, 64ULL); AST(UU, j, (j == 1u && has_ch1) ? 0u : XOR(PLD(hg, j), ALD(TT, j))); }
    sigma(SG, e, 6, 11, 25, 0);
    AST(t1_wd, 0, w0); AST(t1_wd, 1, w1);
    const u32 *vs1 = 0; u32 cv = 0u, nvar = 1u;
    for (u32 k = 0u; k < 2u; k++) {
        MLP(768ULL, 80ULL, 64ULL);
        const u32 *wk = ALD(t1_wd, k);
        if (wk) {
            int c = 1;
            for (u32 i = 0u; i < 32u; i++) { MLP(768ULL, 80ULL, 64ULL); if (NODE(PLD(wk, i))) { c = 0; break; } }
            if (c) {
                u32 v = 0u;
                for (u32 i = 0u; i < 32u; i++) { MLP(768ULL, 80ULL, 64ULL); v |= (PLD(wk, i) & 1u) << i; }
                cv += v;
            } else { vs1 = wk; nvar++; }
        }
    }
    if (has_h && nvar == 2u) {
        if (!cv) {
            addu(h, UU, 0u, has_ch1, ch1, T2);
            a3x_h0 = PLD(h, 0); a3x_u0 = ALD(UU, 0);
            add3x(T2, SG, vs1, o, 8u);
            return 0u;
        }
        u32 h1 = PLD(h, 1), uu1 = ALD(UU, 1);
        u32 pref1 = (NODE(h1) && NODE(uu1) && (h1 & 1u) == (uu1 & 1u)) ? 1u : 0u;
        u32 b_sc = 0u, b_tot = ~0u, b_d = ~0u, b_c0 = 0u, b_c1 = 0u, b_cv = cv;
        const u32 *b_w = vs1;
        for (int cand = 0; cand < (w_sp ? 2 : 1); cand++) {
            const u32 *wc = cand ? w_sp : vs1; u32 cvc = cand ? (cv + sp_cv) : cv;
            for (u32 c0 = 0u; c0 < 2u; c0++) for (u32 c1 = 0u; c1 < 2u; c1++) for (u32 d_ = 0u; d_ <= (has_d ? 1u : 0u); d_++) {
                MLP(768ULL, 80ULL, 64ULL);
                u32 tot = c0 + 2u * c1 + d_, b1 = (has_ch1 || c1 == pref1) ? 1u : 0u, sc = 2u * tz(cvc - tot) + b1;
                if (b_tot == ~0u || sc > b_sc || (sc == b_sc && (tot < b_tot || (tot == b_tot && d_ < b_d)))) {
                    b_sc = sc; b_tot = tot; b_d = d_; b_c0 = c0; b_c1 = c1; b_w = wc; b_cv = cvc;
                }
            }
        }
        u32 cv2 = b_cv - b_c0 - 2u * b_c1 - b_d;
        adduc_ch1 = ch1;
        u32 rem = adduc(h, UU, cv2, b_c1, has_ch1, T2);
        a3x_h0 = PLD(h, 0); a3x_u0 = ALD(UU, 0);
        add3x(T2, SG, b_w, o, 8u | (b_c0 & 3u));
        if (rem) { constw(KW, rem); add(o, KW, o); }
        return b_d;
    }
    AST(t1_ws, 0, UU); AST(t1_ws, 1, SG); AST(t1_ws, 2, w0); AST(t1_ws, 3, w1);
    addm(o, t1_ws, w1 ? 4 : 3);
    return 0u;
}

static NOINLINE void rnd(const u32 *w0, const u32 *w1, const u32 *w_sp, u32 sp_cv) {
    MFN(1920ULL, 144ULL, 128ULL);
    int has_d = 0;
    for (u32 j = 0u; j < 32u; j++) { MLP(768ULL, 80ULL, 64ULL); if (NODE(ALD2(V, 3, j))) has_d = 1; }
    t1_e = AROW(V, 4); t1_f = AROW(V, 5); t1_g = AROW(V, 6); t1_h = AROW(V, 7); t1_hg = AROW(V, 9);
    t1_w0 = w0; t1_w1 = w1; t1_wsp = w_sp; t1_spcv = sp_cv; t1_hd = has_d;
    u32 delta = t1hg_run(T1);
    for (u32 j = 0u; j < 32u; j++) { MLP(768ULL, 80ULL, 64ULL); AST(ch, j, ALD(FG, j)); }
    sigma(S0, AROW(V, 0), 2, 13, 22, 0);
    for (u32 j = 0u; j < 32u; j++) {
        MLP(768ULL, 80ULL, 64ULL);
        u32 v0 = ALD2(V, 0, j), v1 = ALD2(V, 1, j), v2 = ALD2(V, 2, j), v8 = ALD2(V, 8, j);
        u32 abj = XOR(v0, v1);
        AST(ab, j, abj);
        if (v2 == ZERO) AST(mj, j, AND(v0, v1));
        else if (NODE(abj) && NODE(v8) && NODE(abj) != NODE(v8) && (abj & 1u) != (v8 & 1u)) AST(mj, j, XOR(AND(abj ^ 1u, v8), v2));
        else AST(mj, j, XOR(AND(abj, v8), v1));
    }
    addc(AROW(V, 3), T1, NE, delta ? ONE : ZERO);
    if (delta) add3(T1, S0, mj, NA, delta);
    else { AST(rnd_ws, 0, T1); AST(rnd_ws, 1, S0); AST(rnd_ws, 2, mj); addm(NA, rnd_ws, 3); }
    for (u32 j = 0u; j < 32u; j++) {
        MLP(768ULL, 80ULL, 64ULL);
        AST2(V, 3, j, ALD2(V, 2, j)); AST2(V, 2, j, ALD2(V, 1, j)); AST2(V, 1, j, ALD2(V, 0, j)); AST2(V, 0, j, ALD(NA, j));
        AST2(V, 7, j, ALD2(V, 6, j)); AST2(V, 6, j, ALD2(V, 5, j)); AST2(V, 5, j, ALD2(V, 4, j)); AST2(V, 4, j, ALD(NE, j));
        AST2(V, 8, j, ALD(ab, j)); AST2(V, 9, j, ALD(ch, j));
    }
}

/* ch3_B, ch3_e, ch3_f, ch3_g, ch3_kv staged in static scalars -> 4 args total (0 stack args) */
static NOINLINE void ch3_run(u32 *out, const u32 *c0, const u32 *c1, const u32 *c2) {
    MFN(1152ULL, 96ULL, 48ULL);
    const u32 *B = ch3_B, *e = ch3_e, *f = ch3_f, *g = ch3_g; u32 kv = ch3_kv;
    u32 u = ONE, U = ZERO;
    for (u32 j = 0u; j < 32u; j++) { MLP(768ULL, 80ULL, 64ULL); AST(UU, j, ALD(FG, j)); AST(FG, j, XOR(PLD(f, j), PLD(g, j))); }
    for (u32 i = 0u; i < 32u; i++) {
        MLP(768ULL, 80ULL, 64ULL);
        u32 z = PLD(c0, i), x = PLD(B, i), w5 = XOR(ALD(UU, i), AND(PLD(e, i), ALD(FG, i)));
        AST(ch3_R1, i, PLD(c1, i)); AST(ch3_R2, i, PLD(c2, i));
        if (i == 0u) { u32 u0 = XOR(z, x); AST(ch3_s, 0, XOR(z, w5)); U = XOR(AND(u0, w5), x) ^ 1u; }
        else if (i == 31u) { AST(ch3_s, 31, XOR(XOR(z, w5), U)); }
        else if (i == 30u) {
            u32 g0 = XOR(z, U), g1 = XOR(w5, g0), g2 = XOR(x, g1), g3 = XOR(u, g0);
            u32 g4 = AND(U ^ 1u, g3 ^ 1u), g5 = AND(w5 ^ 1u, g2);
            AST(ch3_s, 30, g1); u = ZERO; U = XOR(g4, g5) ^ 1u;
        } else {
            u32 w6 = XOR(z, w5);
            AST(ch3_s, i, XOR(U, w6));
            u32 w11 = OR(w5, XOR(x, z)), w9 = XOR(u, w6), w10 = OR(U, w9 ^ 1u);
            u = XOR(w6, w10 ^ 1u); U = XOR(w10, w11 ^ 1u);
        }
    }
    constw(Wt, kv);
    AST(ch3_ws, 0, ch3_s); AST(ch3_ws, 1, ch3_R1); AST(ch3_ws, 2, ch3_R2); AST(ch3_ws, 3, Wt);
    addm(out, ch3_ws, 4);
}

AINLINE u32 ror32c(u32 v, u32 n) { m_nm(4ULL); return (v >> n) | (v << (32u - n)); }
AINLINE u32 s0c(u32 v) { m_nm(8ULL); return ror32c(v, 7u) ^ ror32c(v, 18u) ^ (v >> 3); }

static NOINLINE void add2c_split(const u32 *A, const u32 *B, u32 cv, u32 rem, u32 *out, u32 *raw) {
    MFN(384ULL, 64ULL, 48ULL);
    u32 sub = cv - rem;
    if (sub) add2c(A, B, raw, sub); else add(A, B, raw);
    if (rem) { constw(KW, rem); add(raw, KW, out); }
    else for (u32 j = 0u; j < 32u; j++) { MLP(768ULL, 80ULL, 64ULL); PST(out, j, PLD(raw, j)); }
}

static NOINLINE void wmsg(int i, u32 *o) {
    MFN(512ULL, 80ULL, 48ULL);
    if (i < 8) { constw(o, ALD(PW, i)); return; }
    if (!(i >= 10 && i <= 15 && ((cfg_off_mask >> (i - 10)) & 1u))) {
        for (u32 j = 0u; j < 32u; j++) { MLP(768ULL, 80ULL, 64ULL); PST(o, j, ALD2(Y, i - 8, j)); }
        return;
    }
    constw(KW, 0u - ALD(K, i));
    add(AROW(Y, i - 8), KW, o);
}

static NOINLINE void wstep(int i) {
    MFN(2048ULL, 64ULL, 32ULL);
    if (i >= RND - 2) {
        sigma(s0, AROW(W, i - 15), 7, 18, 3, 1);
        add3(AROW(W, i - 16), s0, AROW(W, i - 7), AROW(W, i), 0u);
        AST(WCV, i & 15, 0u); return;
    }
    if (i == 16) {
        sigma(s1, AROW(W, 14), 17, 19, 10, 1);
        u32 cv = ALD(PW, 0) + s0c(ALD(PW, 1)), rem = cfg_cb - ALD(PW, 7);
        add2c_split(AROW(W, 9), s1, cv, rem, AROW(W, 16), AROW(WS, 0));
        AST(WCV, 0, rem); return;
    }
    if (i >= 17 && i <= 22) {
        sigma(s1, AROW(W, i - 2), 17, 19, 10, 1);
        u32 cv = ALD(PW, i - 16) + s0c(ALD(PW, i - 15));
        const u32 *source = AROW(W, i - 7);
        if ((cfg_cb_mask >> (i - 17)) & 1u) { source = AROW(Y, i - 15); cv -= ALD(K, i - 7); }
        u32 rem = ALD(cfg_splits, i - 17);
        add2c_split(source, s1, cv, rem, AROW(W, i), AROW(WS, i & 15));
        AST(WCV, i & 15, rem); return;
    }
    sigma(s0, AROW(W, i - 15), 7, 18, 3, 1);
    sigma(s1, AROW(W, i - 2), 17, 19, 10, 1);
    AST(wst_ws, 0, AROW(W, i - 16)); AST(wst_ws, 1, s0); AST(wst_ws, 2, AROW(W, i - 7)); AST(wst_ws, 3, s1);
    addm_fb(AROW(W, i), wst_ws, 4, -1);
    AST(WCV, i & 15, 0u);
}

static NOINLINE void trace(void) {
    MFN(6656ULL, 448ULL, 320ULL);
    nn = 1u + nin; ncse = 0u; ahi = 0u; rn = 0u;
    for (u32 k = 0u; k < 1024u; k++) { MLP(768ULL, 80ULL, 64ULL); AST(cse_k, k, 0u); }
    for (u32 k = 0u; k < 16u; k++)   { MLP(768ULL, 80ULL, 64ULL); AST(WCV, k, 0u); }
    for (u32 k = 0u; k < 8u; k++) for (u32 b = 0u; b < 32u; b++) { MLP(768ULL, 80ULL, 64ULL); AST2(Y, k, b, inp(32u * (7u - k) + b)); }
    for (int i = 0; i < 16; i++) { MLP(768ULL, 80ULL, 64ULL); wmsg(i, AROW(W, i)); }
    for (u32 i = 0u; i < 10u; i++) for (u32 j = 0u; j < 32u; j++) { MLP(768ULL, 80ULL, 64ULL); AST2(V, i, j, ZERO); }
    for (u32 j = 0u; j < 32u; j++) { MLP(768ULL, 80ULL, 64ULL); u32 y0 = ALD2(Y, 0, j); AST2(V, 0, j, y0); AST2(V, 4, j, y0); }
    constw(AROW(V, 7), 0u - ALD(K, 9));
    constw(AROW(V, 9), 0u - ALD(K, 9));
    for (int i = 9; i < RND; i++) {
        MLP(768ULL, 80ULL, 64ULL);
        if (i >= 16) {
            if (i == 19) {
                wstep(19); wstep(21);
                sigma(s0, AROW(W, 8), 7, 18, 3, 1);
                sigma(s1, AROW(W, 21), 17, 19, 10, 1);
                add3(s0, AROW(WS, 0), s1, AROW(WS, 7), cfg_cb);
                AST(WCV, 7, 0u);
            } else if (i == 23) {
                for (u32 b = 0u; b < 32u; b++) { MLP(768ULL, 80ULL, 64ULL); AST2(W, 23, b, ALD2(WS, 7, b)); }
            } else if (i != 21 && i != 32) {
                wstep(i); if (i == 31) wstep(32);
            }
        }
        if (i < RND - 6) {
            if (i >= 10 && i <= 15 && ((cfg_off_mask >> (i - 10)) & 1u)) rnd(AROW(Y, i - 8), 0, 0, 0u);
            else {
                constw(Wt, ALD(K, i));
                u32 wcv = ALD(WCV, i & 15);
                rnd(Wt, AROW(W, i), wcv ? AROW(WS, i & 15) : 0, wcv);
            }
        }
    }
    enum { T5, E5, QQ, T4, E4, T3, E3, T2_E, E2, XX, YY };
    constw(Wt, ALD(K, RND - 6) - 1u);
    t1_e = AROW(V, 4); t1_f = AROW(V, 5); t1_g = AROW(V, 6); t1_h = AROW(V, 7); t1_hg = AROW(V, 9);
    t1_w0 = Wt; t1_w1 = AROW(W, RND - 6); t1_wsp = 0; t1_spcv = 0u; t1_hd = 0;
    (void)t1hg_run(AROW(TB, T5));
    for (u32 j = 0u; j < 32u; j++) { MLP(768ULL, 80ULL, 64ULL); AST(X2, j, ALD(FG, j)); }
    addc(AROW(V, 3), AROW(TB, T5), AROW(TB, E5), ONE);
    for (u32 j = 0u; j < 32u; j++) {
        MLP(768ULL, 80ULL, 64ULL);
        u32 abj = XOR(ALD2(V, 0, j), ALD2(V, 1, j)), v2 = ALD2(V, 2, j);
        AST(mj, j, ((cfg_sel1 >> j) & 1u) ? OR(abj ^ 1u, v2) : AND(abj, v2));
    }
    addc(AROW(TB, T5), mj, AROW(TB, QQ), ONE);
    constw(Wt, ALD(K, RND - 5));
    t1_e = AROW(TB, E5); t1_f = AROW(V, 4); t1_g = AROW(V, 5); t1_h = AROW(V, 6); t1_hg = X2;
    t1_w0 = Wt; t1_w1 = AROW(W, RND - 5); t1_wsp = 0; t1_spcv = 0u; t1_hd = 0;
    (void)t1hg_run(AROW(TB, T4));
    add(AROW(V, 2), AROW(TB, T4), AROW(TB, E4));
    sigma(SG, AROW(TB, E4), 6, 11, 25, 0);
    ch3_B = AROW(V, 5); ch3_e = AROW(TB, E4); ch3_f = AROW(TB, E5); ch3_g = AROW(V, 4); ch3_kv = ALD(K, RND - 4) - 2u;
    ch3_run(AROW(TB, E3), AROW(W, RND - 4), AROW(V, 1), SG);
    sigma(SG, AROW(TB, E3), 6, 11, 25, 0);
    ch3_B = AROW(V, 4); ch3_e = AROW(TB, E3); ch3_f = AROW(TB, E4); ch3_g = AROW(TB, E5); ch3_kv = ALD(K, RND - 3) - 2u;
    ch3_run(AROW(TB, E2), AROW(W, RND - 3), AROW(V, 0), SG);
    sigma(s1, AROW(W, RND - 4), 17, 19, 10, 1);
    for (u32 j = 0u; j < 32u; j++) {
        MLP(768ULL, 80ULL, 64ULL);
        u32 e2j = ALD2(TB, E2, j), e4j = ALD2(TB, E4, j);
        AST(TT, j, ((cfg_sel2 >> j) & 1u) ? OR(e2j, e4j) : AND(e2j ^ 1u, e4j));
    }
    AST(tr_ws4, 0, AROW(W, RND - 2)); AST(tr_ws4, 1, s1); AST(tr_ws4, 2, AROW(TB, E5)); AST(tr_ws4, 3, TT);
    addm(AROW(TB, XX), tr_ws4, 4);
    sigma(s1, AROW(W, RND - 3), 17, 19, 10, 1);
    AST(tr_ws3, 0, AROW(W, RND - 1)); AST(tr_ws3, 1, s1); AST(tr_ws3, 2, AROW(TB, E4));
    addm(AROW(TB, YY), tr_ws3, 3);
    AST(tr_bw, 0, AROW(TB, E3)); AST(tr_bw, 1, AROW(TB, E2)); AST(tr_bw, 2, AROW(V, 1)); AST(tr_bw, 3, AROW(V, 0));
    AST(tr_bw, 4, AROW(TB, QQ)); AST(tr_bw, 5, AROW(TB, T4)); AST(tr_bw, 6, AROW(TB, XX)); AST(tr_bw, 7, AROW(TB, YY));
    for (u32 w = 0u; w < 8u; w++) {
        const u32 *bww = ALD(tr_bw, ALD(PERM, w));
        for (u32 j = 0u; j < 32u; j++) { MLP(768ULL, 80ULL, 64ULL); outp(32u * w + j, PLD(bww, j)); }
    }
}

static NOINLINE void sortent(void) {
    MFN(640ULL, 96ULL, 96ULL);
    nE = 0u;
    for (u32 i = 0u; i < nO; i++) {
        MLP(768ULL, 80ULL, 64ULL);
        u32 oni = ALD(onode, i);
        if (oni) {
            u32 t = nE++;
            while (t && ALD(oid, t - 1u) > oni) {
                MLP(768ULL, 80ULL, 64ULL);
                AST(oid, t, ALD(oid, t - 1u));
                AST(oix, t, ALD(oix, t - 1u));
                t--;
            }
            AST(oid, t, oni); AST(oix, t, i);
        }
    }
}

int NOINLINE run(void) {
    cur_phase = 0u;
    setup_nm = 0ULL; setup_ld = 0ULL; setup_st = 0ULL; setup_sld = 0ULL; setup_sst = 0ULL;
    MFN(1408ULL, 160ULL, 112ULL);
    info.sz_code = sizeof code; info.sz_counters = sizeof counters; info.sz_uses = sizeof uses;
    info.sz_state = 28928u; info.sz_choices = sizeof AH;
    info.sz_constants = sizeof K + sizeof PW + sizeof PERM;
    err = 0u; calls = 0u; kk = 0u; nmov = 0u; n0 = 0u; n1 = 0u; n2 = 0u; n3 = 0u;
    nin = 256u; nO = 256u; co = 0u; xor_depth = 0u; xor_peak = 0u;
    for (u32 i = 0u; i < 32u; i++)   { MLP(768ULL, 80ULL, 64ULL); AST(info_q, i, 0u); }
    for (u32 m = 0u; m < NMAX; m++)  { MLP(768ULL, 80ULL, 64ULL); AST(uses, m, 0u); }
    pass = 0u; trace();
    if (nn > NMAX) { err = 1u; return (int)err; }
    info.nodes = nn;
    sortent();
    for (u32 e = 0u; e < nE; e++) { MLP(768ULL, 80ULL, 64ULL); u32 id = ALD(oid, e); AST(uses, id, (u8)(ALD(uses, id) + 1u)); }
    pass = 1u;
    for (u32 w = 0u; w < 32u; w++) { MLP(768ULL, 80ULL, 64ULL); AST(fb, w, 0u); AST(pb, w, 0u); }
    for (u32 r = 0u; r < 924u; r++) { MLP(768ULL, 80ULL, 64ULL); if (r < 256u || r >= 512u) release(r); }
    for (u32 i = 0u; i < nO; i++) {
        MLP(768ULL, 80ULL, 64ULL);
        if (ALD(onode, i)) { u32 t = tgt(i), tw = t >> 5; AST(pb, tw, ALD(pb, tw) | (1u << (t & 31u))); }
    }
    while (co < nE && ALD(oid, co) <= nin) {
        MLP(768ULL, 80ULL, 64ULL);
        AST(oreg, ALD(oix, co), IR(ALD(oid, co) - 1u)); co++;
    }
    for (u32 n = 1u; n <= nin; n++) { MLP(768ULL, 80ULL, 64ULL); if (!ALD(uses, n)) release(IR(n - 1u)); }
    trace();
    {
        u32 nt = 0u;
        for (u32 i = 0u; i < nO; i++) {
            MLP(768ULL, 80ULL, 64ULL);
            if (ALD(onode, i) && ALD(oreg, i) != tgt(i)) { AST(mvi, nt, i); AST(mvs, nt, ALD(oreg, i)); nt++; }
        }
        while (nt) {
            MLP(768ULL, 80ULL, 64ULL);
            u32 k = nt;
            for (u32 m = 0u; m < nt && k == nt; m++) {
                MLP(768ULL, 80ULL, 64ULL);
                u32 hit = 0u, tm = tgt(ALD(mvi, m));
                for (u32 j = 0u; j < nt; j++) { MLP(768ULL, 80ULL, 64ULL); if (ALD(mvs, j) == tm) hit = 1u; }
                if (!hit) k = m;
            }
            if (k == nt) {
                u32 s = ALD(mvs, 0), tmp = take(-1, 0, 0u);
                emit('M', tmp, s, 0u); nmov++;
                for (u32 j = 0u; j < nt; j++) { MLP(768ULL, 80ULL, 64ULL); if (ALD(mvs, j) == s) AST(mvs, j, tmp); }
                continue;
            }
            u32 i = ALD(mvi, k), s = ALD(mvs, k);
            for (u32 j = k; j + 1u < nt; j++) { MLP(768ULL, 80ULL, 64ULL); AST(mvi, j, ALD(mvi, j + 1u)); AST(mvs, j, ALD(mvs, j + 1u)); }
            nt--;
            emit('M', tgt(i), s, 0u); nmov++;
        }
    }
    for (u32 i = 0u; i < nO; i++) {
        MLP(768ULL, 80ULL, 64ULL);
        if (ALD(onode, i) && ALD(oneg, i)) { u32 b = 32u * (7u - (i >> 5)) + (i & 31u), qb = b >> 3; AST(info_q, qb, (u8)(ALD(info_q, qb) | (u8)(1u << (b & 7u)))); }
    }
    for (u32 i = 0u; i < nO; i++) { MLP(768ULL, 80ULL, 64ULL); if (!ALD(onode, i)) emit('S', tgt(i), ALD(oneg, i) ? 1u : 0u, 0u); }
    info.calls = calls; info.ninst = kk; info.err = err; info.moves = nmov;
    info.xors = n0; info.ands = n1; info.ors = n2;
    {
        u32 top = 0u;
        for (u32 k = 0u; k < kk; k++) {
            MLP(768ULL, 80ULL, 64ULL);
            u32 w = (u32)ALD2(code, k, 0) | ((u32)ALD2(code, k, 1) << 8) | ((u32)ALD2(code, k, 2) << 16) | ((u32)ALD2(code, k, 3) << 24);
            u32 d = (w >> 2) & 1023u, a = (w >> 12) & 1023u, b = (w >> 22) & 1023u, m = d > a ? d : a;
            m = m > b ? m : b;
            if (m + 1u > top) top = m + 1u;
        }
        info.nreg = top;
    }
    if (setup_nm > SETUP_NM_CAP || setup_ld > SETUP_LD_CAP || setup_st > SETUP_ST_CAP || setup_sld > SETUP_STK_LD_CAP || setup_sst > SETUP_STK_ST_CAP) err = 22u;
    info.err = err;
    return (int)err;
}

AINLINE u32 m1_ror(u32 x, int n) { return (x >> n) | (x << (32 - n)); }
AINLINE u32 m1_s0(u32 x) { return m1_ror(x, 7) ^ m1_ror(x, 18) ^ (x >> 3); }
AINLINE u32 m1_s1(u32 x) { return m1_ror(x, 17) ^ m1_ror(x, 19) ^ (x >> 10); }
AINLINE u32 m1_S0(u32 x) { return m1_ror(x, 2) ^ m1_ror(x, 13) ^ m1_ror(x, 22); }
AINLINE u32 m1_S1(u32 x) { return m1_ror(x, 6) ^ m1_ror(x, 11) ^ m1_ror(x, 25); }
AINLINE u32 m1_ch(u32 e, u32 f, u32 g) { return (e & f) ^ (~e & g); }
AINLINE u32 m1_maj(u32 a, u32 b, u32 c) { return (a & b) ^ (a & c) ^ (b & c); }
#define M1_RND(a,b,c,d,e,f,g,h,wv,kv) {u32 t1_=(h)+m1_S1(e)+m1_ch((e),(f),(g))+(kv)+(wv),t2_=m1_S0(a)+m1_maj((a),(b),(c));(h)=(g);(g)=(f);(f)=(e);(e)=(d)+t1_;(d)=(c);(c)=(b);(b)=(a);(a)=t1_+t2_;}
#define M1_WEXP(r,x0,x1,x2,x3) u32 w##r=w##x0+m1_s0(w##x1)+w##x2+m1_s1(w##x3)
#define M1_SOLVE_PW8_SCALAR(m14_in,m15_in) \
    const u32 w0=0u,w1=0u,w2=0u,w3=0u,w4=0u,w5=0u,w6=0u,w7=0u,w8=0u,w9=0u,w10=0u,w11=0u,w12=0u,w13=0u,w14=(m14_in),w15=(m15_in); \
    M1_WEXP(16,0,1,9,14);M1_WEXP(17,1,2,10,15);M1_WEXP(18,2,3,11,16);M1_WEXP(19,3,4,12,17); \
    M1_WEXP(20,4,5,13,18);M1_WEXP(21,5,6,14,19);M1_WEXP(22,6,7,15,20);M1_WEXP(23,7,8,16,21); \
    M1_WEXP(24,8,9,17,22);M1_WEXP(25,9,10,18,23);M1_WEXP(26,10,11,19,24);M1_WEXP(27,11,12,20,25); \
    M1_WEXP(28,12,13,21,26);M1_WEXP(29,13,14,22,27);M1_WEXP(30,14,15,23,28);M1_WEXP(31,15,16,24,29); \
    M1_WEXP(32,16,17,25,30);M1_WEXP(33,17,18,26,31);M1_WEXP(34,18,19,27,32);M1_WEXP(35,19,20,28,33); \
    M1_WEXP(36,20,21,29,34);M1_WEXP(37,21,22,30,35);M1_WEXP(38,22,23,31,36);M1_WEXP(39,23,24,32,37); \
    u32 a=0x6a09e667u,b=0xbb67ae85u,c=0x3c6ef372u,d=0xa54ff53au,e=0x510e527fu,f=0x9b05688cu,g=0x1f83d9abu,h=0x5be0cd19u; \
    M1_RND(a,b,c,d,e,f,g,h,w0,0x428a2f98u) M1_RND(a,b,c,d,e,f,g,h,w1,0x71374491u) \
    M1_RND(a,b,c,d,e,f,g,h,w2,0xb5c0fbcfu) M1_RND(a,b,c,d,e,f,g,h,w3,0xe9b5dba5u) \
    M1_RND(a,b,c,d,e,f,g,h,w4,0x3956c25bu) M1_RND(a,b,c,d,e,f,g,h,w5,0x59f111f1u) \
    M1_RND(a,b,c,d,e,f,g,h,w6,0x923f82a4u) M1_RND(a,b,c,d,e,f,g,h,w7,0xab1c5ed5u) \
    M1_RND(a,b,c,d,e,f,g,h,w8,0xd807aa98u) M1_RND(a,b,c,d,e,f,g,h,w9,0x12835b01u) \
    M1_RND(a,b,c,d,e,f,g,h,w10,0x243185beu) M1_RND(a,b,c,d,e,f,g,h,w11,0x550c7dc3u) \
    M1_RND(a,b,c,d,e,f,g,h,w12,0x72be5d74u) M1_RND(a,b,c,d,e,f,g,h,w13,0x80deb1feu) \
    M1_RND(a,b,c,d,e,f,g,h,w14,0x9bdc06a7u) M1_RND(a,b,c,d,e,f,g,h,w15,0xc19bf174u) \
    M1_RND(a,b,c,d,e,f,g,h,w16,0xe49b69c1u) M1_RND(a,b,c,d,e,f,g,h,w17,0xefbe4786u) \
    M1_RND(a,b,c,d,e,f,g,h,w18,0x0fc19dc6u) M1_RND(a,b,c,d,e,f,g,h,w19,0x240ca1ccu) \
    M1_RND(a,b,c,d,e,f,g,h,w20,0x2de92c6fu) M1_RND(a,b,c,d,e,f,g,h,w21,0x4a7484aau) \
    M1_RND(a,b,c,d,e,f,g,h,w22,0x5cb0a9dcu) M1_RND(a,b,c,d,e,f,g,h,w23,0x76f988dau) \
    M1_RND(a,b,c,d,e,f,g,h,w24,0x983e5152u) M1_RND(a,b,c,d,e,f,g,h,w25,0xa831c66du) \
    M1_RND(a,b,c,d,e,f,g,h,w26,0xb00327c8u) M1_RND(a,b,c,d,e,f,g,h,w27,0xbf597fc7u) \
    M1_RND(a,b,c,d,e,f,g,h,w28,0xc6e00bf3u) M1_RND(a,b,c,d,e,f,g,h,w29,0xd5a79147u) \
    M1_RND(a,b,c,d,e,f,g,h,w30,0x06ca6351u) M1_RND(a,b,c,d,e,f,g,h,w31,0x14292967u) \
    M1_RND(a,b,c,d,e,f,g,h,w32,0x27b70a85u) M1_RND(a,b,c,d,e,f,g,h,w33,0x2e1b2138u) \
    M1_RND(a,b,c,d,e,f,g,h,w34,0x4d2c6dfcu) M1_RND(a,b,c,d,e,f,g,h,w35,0x53380d13u) \
    M1_RND(a,b,c,d,e,f,g,h,w36,0x650a7354u) M1_RND(a,b,c,d,e,f,g,h,w37,0x766a0abbu) \
    M1_RND(a,b,c,d,e,f,g,h,w38,0x81c2c92eu) M1_RND(a,b,c,d,e,f,g,h,w39,0x92722c85u) \
    u32 A3_=a+0x6a09e667u,A2_=b+0xbb67ae85u,A1_=c+0x3c6ef372u,A0_=d+0xa54ff53au; \
    u32 E3_=e+0x510e527fu,E2_=f+0x9b05688cu,E1_=g+0x1f83d9abu,E0_=h+0x5be0cd19u; \
    u32 A11_=0u,A10_=0u,A9_=0u,A8_=0u,E11_=0u,E10_=0u,E9_=0u-0x12835b01u,E8_=0x12835b01u-0xd807aa98u; \
    u32 A7_=E11_-(A11_-(m1_S0(A10_)+m1_maj(A10_,A9_,A8_))); \
    u32 A6_=E10_-(A10_-(m1_S0(A9_)+m1_maj(A9_,A8_,A7_))); \
    u32 A5_=E9_-(A9_-(m1_S0(A8_)+m1_maj(A8_,A7_,A6_))); \
    u32 A4_=E8_-(A8_-(m1_S0(A7_)+m1_maj(A7_,A6_,A5_))); \
    u32 t1_0=A4_-(m1_S0(A3_)+m1_maj(A3_,A2_,A1_)),E4_=A0_+t1_0,pw0=t1_0-(E0_+m1_S1(E3_)+m1_ch(E3_,E2_,E1_)+0x428a2f98u); \
    u32 t1_1=A5_-(m1_S0(A4_)+m1_maj(A4_,A3_,A2_)),E5_=A1_+t1_1,pw1=t1_1-(E1_+m1_S1(E4_)+m1_ch(E4_,E3_,E2_)+0x71374491u); \
    u32 t1_2=A6_-(m1_S0(A5_)+m1_maj(A5_,A4_,A3_)),E6_=A2_+t1_2,pw2=t1_2-(E2_+m1_S1(E5_)+m1_ch(E5_,E4_,E3_)+0xb5c0fbcfu); \
    u32 t1_3=A7_-(m1_S0(A6_)+m1_maj(A6_,A5_,A4_)),E7_=A3_+t1_3,pw3=t1_3-(E3_+m1_S1(E6_)+m1_ch(E6_,E5_,E4_)+0xe9b5dba5u); \
    u32 t1_4=A8_-(m1_S0(A7_)+m1_maj(A7_,A6_,A5_)),pw4=t1_4-(E4_+m1_S1(E7_)+m1_ch(E7_,E6_,E5_)+0x3956c25bu); \
    u32 t1_5=A9_-(m1_S0(A8_)+m1_maj(A8_,A7_,A6_)),pw5=t1_5-(E5_+m1_S1(E8_)+m1_ch(E8_,E7_,E6_)+0x59f111f1u); \
    u32 t1_6=A10_-(m1_S0(A9_)+m1_maj(A9_,A8_,A7_)),pw6=t1_6-(E6_+m1_S1(E9_)+m1_ch(E9_,E8_,E7_)+0x923f82a4u); \
    u32 t1_7=A11_-(m1_S0(A10_)+m1_maj(A10_,A9_,A8_)),pw7=t1_7-(E7_+m1_S1(E10_)+m1_ch(E10_,E9_,E8_)+0xab1c5ed5u);

static NOINLINE void solve_m1_pw8_into_bank(u32 idx, u32 m14, u32 m15) {
    MFN(2048ULL, 64ULL, 48ULL);
    M1_SOLVE_PW8_SCALAR(m14, m15)
    AST2(srch_pw_bank, idx, 0, pw0); AST2(srch_pw_bank, idx, 1, pw1);
    AST2(srch_pw_bank, idx, 2, pw2); AST2(srch_pw_bank, idx, 3, pw3);
    AST2(srch_pw_bank, idx, 4, pw4); AST2(srch_pw_bank, idx, 5, pw5);
    AST2(srch_pw_bank, idx, 6, pw6); AST2(srch_pw_bank, idx, 7, pw7);
}

static NOINLINE u32 count_only_build(u32 kind, u32 kind_cap) {
    MFN(384ULL, 48ULL, 32ULL);
    u32 cur_k = (kind == 1u) ? srch_off_builds : (kind == 2u) ? srch_sel_builds : srch_wig_builds;
    if (cur_k >= kind_cap || srch_tot_builds >= TOTAL_SEARCH_BUILD_CAP) { err = 23u; return ~0u; }
    if (kind == 1u) srch_off_builds++; else if (kind == 2u) srch_sel_builds++; else srch_wig_builds++;
    srch_tot_builds++;
    err = 0u; calls = 0u; kk = 0u; nmov = 0u; n0 = 0u; n1 = 0u; n2 = 0u; n3 = 0u;
    nin = 256u; nO = 256u; co = 0u; xor_depth = 0u; xor_peak = 0u;
    for (u32 m = 0u; m < NMAX; m++) { MLP(768ULL, 80ULL, 64ULL); AST(uses, m, 0u); }
    pass = 0u; trace();
    if (err || nn > NMAX) return ~0u;
    return nn - (1u + nin);
}

u32 NOINLINE search_offsets_bounded(u32 max_builds) {
    cur_phase = 1u;
    MFN(256ULL, 32ULL, 32ULL);
    if (max_builds > OFFSETS_BUILD_CAP) max_builds = OFFSETS_BUILD_CAP;
    u32 best_g = count_only_build(1u, max_builds), best_om = cfg_off_mask, best_cm = cfg_cb_mask, best_cb = cfg_cb;
    for (u32 om = 0u; om < 64u && srch_off_builds < max_builds; om++) {
        for (u32 cb = 0u; cb <= 2u && srch_off_builds < max_builds; cb++) {
            MLP(768ULL, 80ULL, 64ULL);
            cfg_off_mask = om; cfg_cb_mask = om & 0x02u; cfg_cb = cb;
            u32 g = count_only_build(1u, max_builds);
            if (g < best_g) { best_g = g; best_om = om; best_cm = cfg_cb_mask; best_cb = cb; }
        }
    }
    for (u32 cm = 0u; cm < 64u && srch_off_builds < max_builds; cm++) {
        MLP(768ULL, 80ULL, 64ULL);
        if ((cm & ~best_om) == 0u) {
            cfg_off_mask = best_om; cfg_cb_mask = cm; cfg_cb = best_cb;
            u32 g = count_only_build(1u, max_builds);
            if (g < best_g) { best_g = g; best_cm = cm; }
        }
    }
    cfg_off_mask = best_om; cfg_cb_mask = best_cm; cfg_cb = best_cb;
    return best_g;
}

u32 NOINLINE search_selectors_bounded(u32 max_builds) {
    cur_phase = 2u;
    MFN(384ULL, 32ULL, 32ULL);
    if (max_builds > SELECTORS_BUILD_CAP) max_builds = SELECTORS_BUILD_CAP;
    for (u32 k = 0u; k < 56u; k++) { MLP(768ULL, 80ULL, 64ULL); AST(AH, k, 0u); }
    u32 best_g = count_only_build(2u, max_builds), best_s1 = cfg_sel1, best_s2 = cfg_sel2;
    for (u32 pass_i = 0u; pass_i < 2u && srch_sel_builds < max_builds; pass_i++) {
        for (u32 bit = 0u; bit < 32u && srch_sel_builds < max_builds; bit++) {
            MLP(768ULL, 80ULL, 64ULL);
            cfg_sel1 = best_s1 ^ (1u << bit);
            u32 g = count_only_build(2u, max_builds);
            if (g < best_g) { best_g = g; best_s1 = cfg_sel1; } else cfg_sel1 = best_s1;
        }
        for (u32 bit = 0u; bit < 32u && srch_sel_builds < max_builds; bit++) {
            MLP(768ULL, 80ULL, 64ULL);
            cfg_sel2 = best_s2 ^ (1u << bit);
            u32 g = count_only_build(2u, max_builds);
            if (g < best_g) { best_g = g; best_s2 = cfg_sel2; } else cfg_sel2 = best_s2;
        }
        for (u32 cid = 0u; cid < 56u && srch_sel_builds < max_builds; cid++) {
            for (u8 hv = 1u; hv <= 3u && srch_sel_builds < max_builds; hv++) {
                MLP(768ULL, 80ULL, 64ULL);
                AST(AH, cid, hv);
                u32 g = count_only_build(2u, max_builds);
                if (g < best_g) best_g = g; else AST(AH, cid, 0u);
            }
        }
    }
    cfg_sel1 = best_s1; cfg_sel2 = best_s2;
    return best_g;
}

u32 NOINLINE search_wiggle_params_bounded(const struct m1_hit_rec *in_hits, u32 nh, u32 max_builds) {
    cur_phase = 3u;
    MFN(1536ULL, 224ULL, 144ULL);
    if (nh > 64u) nh = 64u;
    if (max_builds > WIGGLE_BUILD_CAP) max_builds = WIGGLE_BUILD_CAP;
    for (u32 h = 0u; h < nh; h++) {
        MLP(768ULL, 80ULL, 64ULL);
        AST(srch_hit_score, h, HLD_SC(in_hits, h));
        AST(srch_hit_mask,  h, HLD_MK(in_hits, h));
        u32 m14 = HLD_14(in_hits, h), m15 = HLD_15(in_hits, h);
        AST(srch_hit_m14, h, m14); AST(srch_hit_m15, h, m15);
        solve_m1_pw8_into_bank(h, m14, m15);
    }
    for (u32 t = 0u; t < 8u; t++) {
        MLP(768ULL, 80ULL, 64ULL);
        AST(srch_top_gates, t, ~0u); AST(srch_top_idx, t, 0u);
        AST(srch_top_mask, t, 0x03u); AST(srch_top_cb, t, 2u);
    }
    for (u32 j = 0u; j < 8u; j++) { MLP(768ULL, 80ULL, 64ULL); AST(wig_spw, j, ALD(PW, j)); }
    for (u32 j = 0u; j < 6u; j++) { MLP(768ULL, 80ULL, 64ULL); u32 sp = ALD(cfg_splits, j); AST(wig_ssp, j, sp); AST(wig_bsp, j, sp); }
    u32 best_g = count_only_build(3u, max_builds), best_om = cfg_off_mask, best_cm = cfg_cb_mask, best_cb = cfg_cb, best_h = ~0u;
    for (u32 h = 0u; h < nh && srch_wig_builds < max_builds; h++) {
        for (u32 j = 0u; j < 8u; j++) { MLP(768ULL, 80ULL, 64ULL); AST(PW, j, ALD2(srch_pw_bank, h, j)); }
        u32 hmk = (u32)ALD(srch_hit_mask, h), om = hmk | 0x01u;
        for (u32 cb = 0u; cb <= 2u && srch_wig_builds < max_builds; cb++) {
            MLP(768ULL, 80ULL, 64ULL);
            cfg_off_mask = om; cfg_cb_mask = hmk & om; cfg_cb = cb;
            u32 g = count_only_build(3u, max_builds);
            if (g < ALD(srch_top_gates, 7)) {
                u32 pos = 7u;
                while (pos > 0u && g < ALD(srch_top_gates, pos - 1u)) {
                    MLP(768ULL, 80ULL, 64ULL);
                    AST(srch_top_gates, pos, ALD(srch_top_gates, pos - 1u));
                    AST(srch_top_idx,   pos, ALD(srch_top_idx,   pos - 1u));
                    AST(srch_top_mask,  pos, ALD(srch_top_mask,  pos - 1u));
                    AST(srch_top_cb,    pos, ALD(srch_top_cb,    pos - 1u));
                    pos--;
                }
                AST(srch_top_gates, pos, g); AST(srch_top_idx, pos, h);
                AST(srch_top_mask, pos, om); AST(srch_top_cb, pos, cb);
            }
            if (g < best_g) { best_g = g; best_h = h; best_om = om; best_cm = cfg_cb_mask; best_cb = cb; }
        }
    }
    for (u32 t = 0u; t < 8u && ALD(srch_top_gates, t) != ~0u && srch_wig_builds < max_builds; t++) {
        MLP(768ULL, 80ULL, 64ULL);
        u32 h = ALD(srch_top_idx, t);
        for (u32 j = 0u; j < 8u; j++) { MLP(768ULL, 80ULL, 64ULL); AST(PW, j, ALD2(srch_pw_bank, h, j)); }
        cfg_off_mask = ALD(srch_top_mask, t); cfg_cb_mask = cfg_off_mask & 0x02u; cfg_cb = ALD(srch_top_cb, t);
        for (u32 j = 0u; j < 6u; j++) { MLP(768ULL, 80ULL, 64ULL); AST(cfg_splits, j, ALD(wig_ssp, j)); }
        for (u32 idx = 0u; idx < 6u && srch_wig_builds < max_builds; idx++) {
            u32 cur_best = ALD(cfg_splits, idx);
            for (u32 dv = 0u; dv <= 5u && srch_wig_builds < max_builds; dv++) {
                MLP(768ULL, 80ULL, 64ULL);
                u32 sv = (dv == 5u) ? 0u : (dv - ALD(K, 17u + idx));
                AST(cfg_splits, idx, sv);
                u32 g = count_only_build(3u, max_builds);
                if (g < best_g) {
                    best_g = g; best_h = h; best_om = cfg_off_mask; best_cm = cfg_cb_mask; best_cb = cfg_cb;
                    cur_best = sv;
                    for (u32 j = 0u; j < 6u; j++) { MLP(768ULL, 80ULL, 64ULL); AST(wig_bsp, j, ALD(cfg_splits, j)); }
                }
            }
            AST(cfg_splits, idx, cur_best);
        }
        for (u32 om = 0u; om < 64u && srch_wig_builds < max_builds; om++) {
            MLP(768ULL, 80ULL, 64ULL);
            cfg_off_mask = om; cfg_cb_mask = om & 0x02u;
            u32 g = count_only_build(3u, max_builds);
            if (g < best_g) {
                best_g = g; best_h = h; best_om = om; best_cm = cfg_cb_mask; best_cb = cfg_cb;
                for (u32 j = 0u; j < 6u; j++) { MLP(768ULL, 80ULL, 64ULL); AST(wig_bsp, j, ALD(cfg_splits, j)); }
            }
        }
    }
    if (best_h == ~0u) { for (u32 j = 0u; j < 8u; j++) { MLP(768ULL, 80ULL, 64ULL); AST(PW, j, ALD(wig_spw, j)); } }
    else               { for (u32 j = 0u; j < 8u; j++) { MLP(768ULL, 80ULL, 64ULL); AST(PW, j, ALD2(srch_pw_bank, best_h, j)); } }
    for (u32 j = 0u; j < 6u; j++) { MLP(768ULL, 80ULL, 64ULL); AST(cfg_splits, j, ALD(wig_bsp, j)); }
    cfg_off_mask = best_om; cfg_cb_mask = best_cm; cfg_cb = best_cb;
    return best_g;
}

int NOINLINE run_bounded_search_and_emit(const struct m1_hit_rec *in_hits, u32 nh, u32 max_off, u32 max_sel, u32 max_wig) {
    srch_off_builds = 0u; srch_sel_builds = 0u; srch_wig_builds = 0u; srch_tot_builds = 0u;
    off_nm = 0ULL; sel_nm = 0ULL; wig_nm = 0ULL;
    srch_ld = 0ULL; srch_st = 0ULL; srch_sld = 0ULL; srch_sst = 0ULL; hitbuf_ld = 0ULL;
    cur_phase = 1u; MFN(128ULL, 32ULL, 16ULL);
    (void)search_offsets_bounded(max_off);
    if (err) return (int)err;
    (void)search_selectors_bounded(max_sel);
    if (err) return (int)err;
    (void)search_wiggle_params_bounded(in_hits, nh, max_wig);
    if (err) return (int)err;
    return run();
}
```

### Appendix B.2. In-Candidate Freestanding Straight-Line Register-Only Scalar Block-1 `M_1` Prefix Miner (`m1_prefix_search_bounded.c`)

```c
/* m1_prefix_search_bounded.c -- Straight-Line Register-Only Scalar Block-1 M_1 Prefix Circuit & Metered Hit-Buffer Miner */
typedef unsigned int u32;
typedef unsigned long long u64;
#define NOINLINE __attribute__((noinline, noclone))
#define AINLINE static inline __attribute__((always_inline))
#define M1_EVAL_NM_CAP (6979321856ULL * 4096ULL)
#define M1_STK_LD_CAP  (6979321856ULL * 128ULL)
#define M1_STK_ST_CAP  (6979321856ULL * 128ULL)
#define M1_HIT_ST_CAP  256ULL

struct m1_hit { int score, mask; u32 m14, m15; };
static u64 m1_nm, m1_sld, m1_sst, m1_hst;
static u32 m1_err;
AINLINE void m1_step(u64 nm, u64 sld, u64 sst) {
    m1_nm += nm; m1_sld += sld; m1_sst += sst;
    if (m1_nm > M1_EVAL_NM_CAP || m1_sld > M1_STK_LD_CAP || m1_sst > M1_STK_ST_CAP) m1_err = 1u;
}
#define M1_HST(a, i, fld, v) do { m1_hst += 1ULL; if (m1_hst > M1_HIT_ST_CAP) m1_err = 2u; (a)[(i)].fld = (v); } while (0)

AINLINE u32 m1_ror(u32 x, int n) { return (x >> n) | (x << (32 - n)); }
AINLINE u32 m1_s0(u32 x) { return m1_ror(x, 7) ^ m1_ror(x, 18) ^ (x >> 3); }
AINLINE u32 m1_s1(u32 x) { return m1_ror(x, 17) ^ m1_ror(x, 19) ^ (x >> 10); }
AINLINE u32 m1_S0(u32 x) { return m1_ror(x, 2) ^ m1_ror(x, 13) ^ m1_ror(x, 22); }
AINLINE u32 m1_S1(u32 x) { return m1_ror(x, 6) ^ m1_ror(x, 11) ^ m1_ror(x, 25); }
AINLINE u32 m1_ch(u32 e, u32 f, u32 g) { return (e & f) ^ (~e & g); }
AINLINE u32 m1_maj(u32 a, u32 b, u32 c) { return (a & b) ^ (a & c) ^ (b & c); }
AINLINE int m1_tz(u32 x) { return x ? (int)__builtin_ctz(x) : 31; }
AINLINE int m1_tzb(u32 x) { int a = m1_tz(x), b = m1_tz(x - 1u); return a > b ? a : b; }
#define M1_RND(a,b,c,d,e,f,g,h,wv,kv) {u32 t1_=(h)+m1_S1(e)+m1_ch((e),(f),(g))+(kv)+(wv),t2_=m1_S0(a)+m1_maj((a),(b),(c));(h)=(g);(g)=(f);(f)=(e);(e)=(d)+t1_;(d)=(c);(c)=(b);(b)=(a);(a)=t1_+t2_;}
#define M1_WEXP(r,x0,x1,x2,x3) u32 w##r=w##x0+m1_s0(w##x1)+w##x2+m1_s1(w##x3)
#define M1_SOLVE_PW8_SCALAR(m14_in,m15_in) \
    const u32 w0=0u,w1=0u,w2=0u,w3=0u,w4=0u,w5=0u,w6=0u,w7=0u,w8=0u,w9=0u,w10=0u,w11=0u,w12=0u,w13=0u,w14=(m14_in),w15=(m15_in); \
    M1_WEXP(16,0,1,9,14);M1_WEXP(17,1,2,10,15);M1_WEXP(18,2,3,11,16);M1_WEXP(19,3,4,12,17); \
    M1_WEXP(20,4,5,13,18);M1_WEXP(21,5,6,14,19);M1_WEXP(22,6,7,15,20);M1_WEXP(23,7,8,16,21); \
    M1_WEXP(24,8,9,17,22);M1_WEXP(25,9,10,18,23);M1_WEXP(26,10,11,19,24);M1_WEXP(27,11,12,20,25); \
    M1_WEXP(28,12,13,21,26);M1_WEXP(29,13,14,22,27);M1_WEXP(30,14,15,23,28);M1_WEXP(31,15,16,24,29); \
    M1_WEXP(32,16,17,25,30);M1_WEXP(33,17,18,26,31);M1_WEXP(34,18,19,27,32);M1_WEXP(35,19,20,28,33); \
    M1_WEXP(36,20,21,29,34);M1_WEXP(37,21,22,30,35);M1_WEXP(38,22,23,31,36);M1_WEXP(39,23,24,32,37); \
    u32 a=0x6a09e667u,b=0xbb67ae85u,c=0x3c6ef372u,d=0xa54ff53au,e=0x510e527fu,f=0x9b05688cu,g=0x1f83d9abu,h=0x5be0cd19u; \
    M1_RND(a,b,c,d,e,f,g,h,w0,0x428a2f98u) M1_RND(a,b,c,d,e,f,g,h,w1,0x71374491u) \
    M1_RND(a,b,c,d,e,f,g,h,w2,0xb5c0fbcfu) M1_RND(a,b,c,d,e,f,g,h,w3,0xe9b5dba5u) \
    M1_RND(a,b,c,d,e,f,g,h,w4,0x3956c25bu) M1_RND(a,b,c,d,e,f,g,h,w5,0x59f111f1u) \
    M1_RND(a,b,c,d,e,f,g,h,w6,0x923f82a4u) M1_RND(a,b,c,d,e,f,g,h,w7,0xab1c5ed5u) \
    M1_RND(a,b,c,d,e,f,g,h,w8,0xd807aa98u) M1_RND(a,b,c,d,e,f,g,h,w9,0x12835b01u) \
    M1_RND(a,b,c,d,e,f,g,h,w10,0x243185beu) M1_RND(a,b,c,d,e,f,g,h,w11,0x550c7dc3u) \
    M1_RND(a,b,c,d,e,f,g,h,w12,0x72be5d74u) M1_RND(a,b,c,d,e,f,g,h,w13,0x80deb1feu) \
    M1_RND(a,b,c,d,e,f,g,h,w14,0x9bdc06a7u) M1_RND(a,b,c,d,e,f,g,h,w15,0xc19bf174u) \
    M1_RND(a,b,c,d,e,f,g,h,w16,0xe49b69c1u) M1_RND(a,b,c,d,e,f,g,h,w17,0xefbe4786u) \
    M1_RND(a,b,c,d,e,f,g,h,w18,0x0fc19dc6u) M1_RND(a,b,c,d,e,f,g,h,w19,0x240ca1ccu) \
    M1_RND(a,b,c,d,e,f,g,h,w20,0x2de92c6fu) M1_RND(a,b,c,d,e,f,g,h,w21,0x4a7484aau) \
    M1_RND(a,b,c,d,e,f,g,h,w22,0x5cb0a9dcu) M1_RND(a,b,c,d,e,f,g,h,w23,0x76f988dau) \
    M1_RND(a,b,c,d,e,f,g,h,w24,0x983e5152u) M1_RND(a,b,c,d,e,f,g,h,w25,0xa831c66du) \
    M1_RND(a,b,c,d,e,f,g,h,w26,0xb00327c8u) M1_RND(a,b,c,d,e,f,g,h,w27,0xbf597fc7u) \
    M1_RND(a,b,c,d,e,f,g,h,w28,0xc6e00bf3u) M1_RND(a,b,c,d,e,f,g,h,w29,0xd5a79147u) \
    M1_RND(a,b,c,d,e,f,g,h,w30,0x06ca6351u) M1_RND(a,b,c,d,e,f,g,h,w31,0x14292967u) \
    M1_RND(a,b,c,d,e,f,g,h,w32,0x27b70a85u) M1_RND(a,b,c,d,e,f,g,h,w33,0x2e1b2138u) \
    M1_RND(a,b,c,d,e,f,g,h,w34,0x4d2c6dfcu) M1_RND(a,b,c,d,e,f,g,h,w35,0x53380d13u) \
    M1_RND(a,b,c,d,e,f,g,h,w36,0x650a7354u) M1_RND(a,b,c,d,e,f,g,h,w37,0x766a0abbu) \
    M1_RND(a,b,c,d,e,f,g,h,w38,0x81c2c92eu) M1_RND(a,b,c,d,e,f,g,h,w39,0x92722c85u) \
    u32 A3_=a+0x6a09e667u,A2_=b+0xbb67ae85u,A1_=c+0x3c6ef372u,A0_=d+0xa54ff53au; \
    u32 E3_=e+0x510e527fu,E2_=f+0x9b05688cu,E1_=g+0x1f83d9abu,E0_=h+0x5be0cd19u; \
    u32 A11_=0u,A10_=0u,A9_=0u,A8_=0u,E11_=0u,E10_=0u,E9_=0u-0x12835b01u,E8_=0x12835b01u-0xd807aa98u; \
    u32 A7_=E11_-(A11_-(m1_S0(A10_)+m1_maj(A10_,A9_,A8_))); \
    u32 A6_=E10_-(A10_-(m1_S0(A9_)+m1_maj(A9_,A8_,A7_))); \
    u32 A5_=E9_-(A9_-(m1_S0(A8_)+m1_maj(A8_,A7_,A6_))); \
    u32 A4_=E8_-(A8_-(m1_S0(A7_)+m1_maj(A7_,A6_,A5_))); \
    u32 t1_0=A4_-(m1_S0(A3_)+m1_maj(A3_,A2_,A1_)),E4_=A0_+t1_0,pw0=t1_0-(E0_+m1_S1(E3_)+m1_ch(E3_,E2_,E1_)+0x428a2f98u); \
    u32 t1_1=A5_-(m1_S0(A4_)+m1_maj(A4_,A3_,A2_)),E5_=A1_+t1_1,pw1=t1_1-(E1_+m1_S1(E4_)+m1_ch(E4_,E3_,E2_)+0x71374491u); \
    u32 t1_2=A6_-(m1_S0(A5_)+m1_maj(A5_,A4_,A3_)),E6_=A2_+t1_2,pw2=t1_2-(E2_+m1_S1(E5_)+m1_ch(E5_,E4_,E3_)+0xb5c0fbcfu); \
    u32 t1_3=A7_-(m1_S0(A6_)+m1_maj(A6_,A5_,A4_)),E7_=A3_+t1_3,pw3=t1_3-(E3_+m1_S1(E6_)+m1_ch(E6_,E5_,E4_)+0xe9b5dba5u); \
    u32 t1_4=A8_-(m1_S0(A7_)+m1_maj(A7_,A6_,A5_)),pw4=t1_4-(E4_+m1_S1(E7_)+m1_ch(E7_,E6_,E5_)+0x3956c25bu); \
    u32 t1_5=A9_-(m1_S0(A8_)+m1_maj(A8_,A7_,A6_)),pw5=t1_5-(E5_+m1_S1(E8_)+m1_ch(E8_,E7_,E6_)+0x59f111f1u); \
    u32 t1_6=A10_-(m1_S0(A9_)+m1_maj(A9_,A8_,A7_)),pw6=t1_6-(E6_+m1_S1(E9_)+m1_ch(E9_,E8_,E7_)+0x923f82a4u); \
    u32 t1_7=A11_-(m1_S0(A10_)+m1_maj(A10_,A9_,A8_)),pw7=t1_7-(E7_+m1_S1(E10_)+m1_ch(E10_,E9_,E8_)+0xab1c5ed5u);
#define M1_BB1(bb) {u32 r_=pw7-(bb);int z_=(r_==0u)?31:m1_tz(r_);if(z_>tz23)tz23=z_;}
#define M1_BB2(bb) {u32 rm_=(bb)-pw7;int sc_=m1_tzb(c16-rm_)+(rm_==0u?31:m1_tz(rm_))+5;if(sc_>best1623)best1623=sc_;}
#define M1_DV(dv,ca,cb,ki,bn,by) {u32 rm_=(dv)-(ki);int tr_=m1_tz(rm_),sa_=m1_tzb((ca)-rm_)+tr_-1,sb_=m1_tzb((cb)-rm_)+tr_-1;if(sa_>(bn))(bn)=sa_;if(sa_>(by))(by)=sa_;if(sb_>(by))(by)=sb_;}
#define M1_SC6(pwa,pwb,kpos,ki,bon,bit) {u32 ca_=(pwa)+m1_s0(pwb),cb_=ca_-(kpos);int bn_=m1_tzb(ca_),by_=m1_tzb(cb_);if(bn_>by_)by_=bn_;M1_DV(0u,ca_,cb_,ki,bn_,by_) M1_DV(1u,ca_,cb_,ki,bn_,by_) M1_DV(2u,ca_,cb_,ki,bn_,by_) M1_DV(3u,ca_,cb_,ki,bn_,by_) M1_DV(4u,ca_,cb_,ki,bn_,by_) bn_+=(bon);if(by_>bn_){sum17_22+=by_;mask|=(bit);}else sum17_22+=bn_;}

u32 NOINLINE score_m1_pair_scalar(u32 m14, u32 m15) {
    m1_step(3584ULL, 64ULL, 64ULL);
    M1_SOLVE_PW8_SCALAR(m14, m15)
    u32 c16 = pw0 + m1_s0(pw1);
    int tz16 = m1_tzb(c16), tz23 = 0;
    M1_BB1(0u) M1_BB1(1u) M1_BB1(2u)
    int best1623 = tz16 + tz23;
    M1_BB2(0u) M1_BB2(1u) M1_BB2(2u)
    int sum17_22 = 0, mask = 0;
    M1_SC6(pw1,pw2,0x243185beu,0xefbe4786u,1,1)
    M1_SC6(pw2,pw3,0x550c7dc3u,0x0fc19dc6u,1,2)
    M1_SC6(pw3,pw4,0x72be5d74u,0x240ca1ccu,2,4)
    M1_SC6(pw4,pw5,0x80deb1feu,0x2de92c6fu,1,8)
    M1_SC6(pw5,pw6,0x9bdc06a7u,0x4a7484aau,2,16)
    M1_SC6(pw6,pw7,0xc19bf174u,0x5cb0a9dcu,2,32)
    return (((u32)(best1623 + sum17_22)) << 8) | ((u32)mask & 63u);
}

int NOINLINE mine_m1_bounded(u32 m14_base, u32 num_m14, u32 max_m15, int min_score, struct m1_hit *out_hits) {
    m1_nm = 0ULL; m1_sld = 0ULL; m1_sst = 0ULL; m1_hst = 0ULL; m1_err = 0u;
    if (num_m14 > 106496u) num_m14 = 106496u;
    if (max_m15 > 65536u) max_m15 = 65536u;
    int nh = 0;
    for (u32 dm = 0u; dm < num_m14; dm++) {
        u32 m14 = m14_base + dm;
        for (u32 m15 = 0u; m15 < max_m15; m15++) {
            m1_step(512ULL, 64ULL, 64ULL);
            u32 sm = score_m1_pair_scalar(m14, m15);
            int sc = (int)(sm >> 8), mk = (int)(sm & 63u);
            if (sc >= min_score && nh < 64) {
                M1_HST(out_hits, nh, score, sc);
                M1_HST(out_hits, nh, mask,  mk);
                M1_HST(out_hits, nh, m14,   m14);
                M1_HST(out_hits, nh, m15,   m15);
                nh++;
            }
        }
    }
    return m1_err ? -1 : nh;
}
```

### Appendix B.3. In-Candidate Freestanding Metered Fixed-Setup Zeroing, 2-Plane 256-Lane Packing, `solve_pw`, and 128-Byte Message Assembly (`fixed_setup_and_assembly_bounded.c`)

```c
/* fixed_setup_and_assembly_bounded.c -- Exhibited Freestanding Fixed-Setup Zeroing, 2-Plane 0-Spill 256-Lane Bit-Plane Packing & 128-Byte Message Assembly */
typedef unsigned char u8;
typedef unsigned int u32;
typedef unsigned long long u64;

#define NOINLINE __attribute__((noinline, noclone))
#define AINLINE static inline __attribute__((always_inline))
#define FIXED_NM_CAP    1835008ULL
#define FIXED_MEM_RD_CAP  65536ULL
#define FIXED_MEM_WR_CAP  65536ULL
#define FIXED_STK_LD_CAP 524288ULL
#define FIXED_STK_ST_CAP    512ULL

typedef struct { u64 v0, v1, v2, v3; } u256_w;

static u256_w fx_table[25692];
static u256_w fx_regs[927];
static u256_w fx_counters[512];
static u256_w fx_recmem[8];
static u256_w fx_io[14];

static u64 fx_nm, fx_rd, fx_wr, fx_sld, fx_sst;
static u32 fx_err;

AINLINE void fx_m_nm(u64 n) { fx_nm += n; if (fx_nm > FIXED_NM_CAP) fx_err = 1u; }
AINLINE void fx_m_stk(u64 ld, u64 st) { fx_sld += ld; fx_sst += st; if (fx_sld > FIXED_STK_LD_CAP || fx_sst > FIXED_STK_ST_CAP) fx_err = 4u; }
#define FX_RD(a, i)    (fx_rd += 1ULL, (fx_rd > FIXED_MEM_RD_CAP ? (fx_err = 2u) : 0u), (a)[(i)])
#define FX_WR(a, i, v) do { fx_wr += 1ULL; if (fx_wr > FIXED_MEM_WR_CAP) fx_err = 3u; (a)[(i)] = (v); } while (0)

AINLINE u32 fx_ror32(u32 x, int n) { return (x >> n) | (x << (32 - n)); }
AINLINE u32 fx_S0(u32 x) { return fx_ror32(x, 2) ^ fx_ror32(x, 13) ^ fx_ror32(x, 22); }
AINLINE u32 fx_S1(u32 x) { return fx_ror32(x, 6) ^ fx_ror32(x, 11) ^ fx_ror32(x, 25); }
AINLINE u32 fx_ch(u32 e, u32 f, u32 g) { return (e & f) ^ (~e & g); }
AINLINE u32 fx_maj(u32 a, u32 b, u32 c) { return (a & b) ^ (a & c) ^ (b & c); }
AINLINE u256_w fx_zero256(void) { u256_w z = {0ULL, 0ULL, 0ULL, 0ULL}; return z; }

AINLINE u256_w fx_add256_u32(u256_w r, u32 t) {
    u256_w o;
    u64 s0 = r.v0 + (u64)t, c0 = (s0 < r.v0) ? 1ULL : 0ULL;
    u64 s1 = r.v1 + c0,     c1 = (s1 < c0) ? 1ULL : 0ULL;
    u64 s2 = r.v2 + c1,     c2 = (s2 < c1) ? 1ULL : 0ULL;
    o.v0 = s0; o.v1 = s1; o.v2 = s2; o.v3 = r.v3 + c2;
    return o;
}

/* (1) Zero-clear all live search memory: 25,692 + 927 + 512 + 8 = 27,139 writes, 0 reads, 81,425 non-mem ops */
void NOINLINE fx_zero_live_state(void) {
    fx_m_nm(160ULL); fx_m_stk(16ULL, 16ULL);
    u256_w z = fx_zero256();
    for (u32 i = 0u; i < 25692u; i++) { fx_m_nm(16ULL); FX_WR(fx_table, i, z); }
    for (u32 i = 0u; i < 927u; i++)   { fx_m_nm(16ULL); FX_WR(fx_regs, i, z); }
    for (u32 i = 0u; i < 512u; i++)   { fx_m_nm(16ULL); FX_WR(fx_counters, i, z); }
    for (u32 i = 0u; i < 8u; i++)     { fx_m_nm(16ULL); FX_WR(fx_recmem, i, z); }
}

/* (2) Initialize births/ts/nxt & pack 256 initial lanes x_t = (r + t) mod 2^256 into 256 bit-sliced input planes
 *     fx_regs 256..511 via 128 blocks of 2 bit-planes (8 scalar u64 accumulators in CPU GPRs -> 0 loop stack spills!):
 *     - Reads: 1 (seed r) + 1 (pin) + 128 * 256 (x_t) = 32,770 reads (<= 65,536)
 *     - Writes: 2 (r, meta) + 64 (ts) + 256 (x_t) + 128 * 2 (planes) = 578 writes
 *     - Non-mem ops: 16 + 64*12 + 256*10 + 128*(256*18 + 24) = 596,240 ops */
void NOINLINE fx_init_and_pack_256_lanes(void) {
    fx_m_nm(256ULL); fx_m_stk(64ULL, 32ULL);
    u256_w r = FX_RD(fx_io, 0u);
    u256_w meta = {256ULL, 0ULL, 0ULL, 0ULL};
    FX_WR(fx_counters, 448u, r);
    FX_WR(fx_counters, 449u, meta);
    for (u32 w = 0u; w < 64u; w++) {
        u64 base = (u64)(w * 4u);
        u256_w tw = {base, base + 1ULL, base + 2ULL, base + 3ULL};
        fx_m_nm(12ULL);
        FX_WR(fx_counters, 384u + w, tw);
    }
    for (u32 t = 0u; t < 256u; t++) {
        fx_m_nm(10ULL);
        u256_w xt = fx_add256_u32(r, t);
        FX_WR(fx_counters, t, xt);
    }
    u256_w pin_w = FX_RD(fx_io, 3u);
    for (u32 blk = 0u; blk < 128u; blk++) {
        u64 a0 = 0ULL, a1 = 0ULL, a2 = 0ULL, a3 = 0ULL;
        u64 b0 = 0ULL, b1 = 0ULL, b2 = 0ULL, b3 = 0ULL;
        u32 limb_idx = blk >> 5;
        u32 bit_base = (blk & 31u) * 2u;
        for (u32 t = 0u; t < 256u; t++) {
            fx_m_nm(40ULL); fx_m_stk(8ULL, 0ULL);
            u256_w xt = FX_RD(fx_counters, t);
            u64 limb = (limb_idx == 0u) ? xt.v0 : (limb_idx == 1u) ? xt.v1 : (limb_idx == 2u) ? xt.v2 : xt.v3;
            u64 src = limb >> bit_base;
            u32 tl = t >> 6, tb = t & 63u;
            u64 ma = (src & 1ULL) << tb, mb = ((src >> 1) & 1ULL) << tb;
            if (tl == 0u)      { a0 |= ma; b0 |= mb; }
            else if (tl == 1u) { a1 |= ma; b1 |= mb; }
            else if (tl == 2u) { a2 |= ma; b2 |= mb; }
            else               { a3 |= ma; b3 |= mb; }
        }
        fx_m_nm(24ULL);
        u64 plimb = (limb_idx == 0u) ? pin_w.v0 : (limb_idx == 1u) ? pin_w.v1 : (limb_idx == 2u) ? pin_w.v2 : pin_w.v3;
        u64 pm = plimb >> bit_base;
        u64 inv0 = (pm & 1ULL) ? ~0ULL : 0ULL, inv1 = ((pm >> 1) & 1ULL) ? ~0ULL : 0ULL;
        u32 j0 = blk * 2u, j1 = j0 + 1u;
        u32 ir0 = 256u + 32u * (7u - (j0 >> 5)) + (j0 & 31u);
        u32 ir1 = 256u + 32u * (7u - (j1 >> 5)) + (j1 & 31u);
        u256_w w0 = {a0 ^ inv0, a1 ^ inv0, a2 ^ inv0, a3 ^ inv0};
        u256_w w1 = {b0 ^ inv1, b1 ^ inv1, b2 ^ inv1, b3 ^ inv1};
        FX_WR(fx_regs, ir0, w0);
        FX_WR(fx_regs, ir1, w1);
    }
}

/* (3) Startup algebraic inversion solve_pw(IV_2) -> PW 0..7: 1 read, 1 write, 256 non-mem ops */
void NOINLINE fx_solve_pw_from_iv2(void) {
    fx_m_nm(320ULL); fx_m_stk(16ULL, 16ULL);
    u256_w iv = FX_RD(fx_io, 1u);
    u32 A3 = (u32)iv.v0, A2 = (u32)(iv.v0 >> 32), A1 = (u32)iv.v1, A0 = (u32)(iv.v1 >> 32);
    u32 E3 = (u32)iv.v2, E2 = (u32)(iv.v2 >> 32), E1 = (u32)iv.v3, E0 = (u32)(iv.v3 >> 32);
    u32 A11 = 0u, A10 = 0u, A9 = 0u, A8 = 0u, E11 = 0u, E10 = 0u, E9 = 0u - 0x12835b01u, E8 = 0x12835b01u - 0xd807aa98u;
    u32 A7 = E11 - (A11 - (fx_S0(A10) + fx_maj(A10, A9, A8)));
    u32 A6 = E10 - (A10 - (fx_S0(A9)  + fx_maj(A9, A8, A7)));
    u32 A5 = E9  - (A9  - (fx_S0(A8)  + fx_maj(A8, A7, A6)));
    u32 A4 = E8  - (A8  - (fx_S0(A7)  + fx_maj(A7, A6, A5)));
    u32 t1_0 = A4 - (fx_S0(A3) + fx_maj(A3, A2, A1)), E4 = A0 + t1_0, pw0 = t1_0 - (E0 + fx_S1(E3) + fx_ch(E3, E2, E1) + 0x428a2f98u);
    u32 t1_1 = A5 - (fx_S0(A4) + fx_maj(A4, A3, A2)), E5 = A1 + t1_1, pw1 = t1_1 - (E1 + fx_S1(E4) + fx_ch(E4, E3, E2) + 0x71374491u);
    u32 t1_2 = A6 - (fx_S0(A5) + fx_maj(A5, A4, A3)), E6 = A2 + t1_2, pw2 = t1_2 - (E2 + fx_S1(E5) + fx_ch(E5, E4, E3) + 0xb5c0fbcfu);
    u32 t1_3 = A7 - (fx_S0(A6) + fx_maj(A6, A5, A4)), E7 = A3 + t1_3, pw3 = t1_3 - (E3 + fx_S1(E6) + fx_ch(E6, E5, E4) + 0xe9b5dba5u);
    u32 t1_4 = A8 - (fx_S0(A7) + fx_maj(A7, A6, A5)), pw4 = t1_4 - (E4 + fx_S1(E7) + fx_ch(E7, E6, E5) + 0x3956c25bu);
    u32 t1_5 = A9 - (fx_S0(A8) + fx_maj(A8, A7, A6)), pw5 = t1_5 - (E5 + fx_S1(E8) + fx_ch(E8, E7, E6) + 0x59f111f1u);
    u32 t1_6 = A10 - (fx_S0(A9) + fx_maj(A9, A8, A7)), pw6 = t1_6 - (E6 + fx_S1(E9) + fx_ch(E9, E8, E7) + 0x923f82a4u);
    u32 t1_7 = A11 - (fx_S0(A10) + fx_maj(A10, A9, A8)), pw7 = t1_7 - (E7 + fx_S1(E10) + fx_ch(E10, E9, E8) + 0xab1c5ed5u);
    u256_w pw_out = {
        (u64)pw0 | ((u64)pw1 << 32), (u64)pw2 | ((u64)pw3 << 32),
        (u64)pw4 | ((u64)pw5 << 32), (u64)pw6 | ((u64)pw7 << 32)
    };
    FX_WR(fx_io, 2u, pw_out);
}

/* (4) Final 128-byte (4 x 256b) colliding message-pair assembly M(xa), M(xb): 3 reads, 8 writes, 256 non-mem ops */
AINLINE u32 fx_bswap32(u32 v) {
    return ((v & 0xffu) << 24) | ((v & 0xff00u) << 8) | ((v >> 8) & 0xff00u) | ((v >> 24) & 0xffu);
}

void NOINLINE fx_assemble_colliding_messages(u32 m14, u32 m15, u32 off_mask) {
    fx_m_nm(320ULL); fx_m_stk(48ULL, 32ULL);
    u256_w pw = FX_RD(fx_io, 2u);
    u256_w xa = FX_RD(fx_io, 4u);
    u256_w xb = FX_RD(fx_io, 5u);
    u256_w z = fx_zero256();
    u256_w m1_hi = {0ULL, 0ULL, 0ULL, (u64)fx_bswap32(m14) | ((u64)fx_bswap32(m15) << 32)};
    u256_w pw_be = {
        (u64)fx_bswap32((u32)pw.v0) | ((u64)fx_bswap32((u32)(pw.v0 >> 32)) << 32),
        (u64)fx_bswap32((u32)pw.v1) | ((u64)fx_bswap32((u32)(pw.v1 >> 32)) << 32),
        (u64)fx_bswap32((u32)pw.v2) | ((u64)fx_bswap32((u32)(pw.v2 >> 32)) << 32),
        (u64)fx_bswap32((u32)pw.v3) | ((u64)fx_bswap32((u32)(pw.v3 >> 32)) << 32)
    };
    for (u32 idx = 0u; idx < 2u; idx++) {
        fx_m_nm(192ULL); fx_m_stk(32ULL, 24ULL);
        u256_w x = (idx == 0u) ? xa : xb;
        u32 y0 = (u32)(x.v3 >> 32), y1 = (u32)x.v3, y2 = (u32)(x.v2 >> 32), y3 = (u32)x.v2;
        u32 y4 = (u32)(x.v1 >> 32), y5 = (u32)x.v1, y6 = (u32)(x.v0 >> 32), y7 = (u32)x.v0;
        if (off_mask & 0x01u) y2 -= 0x243185beu;
        if (off_mask & 0x02u) y3 -= 0x550c7dc3u;
        if (off_mask & 0x04u) y4 -= 0x72be5d74u;
        if (off_mask & 0x08u) y5 -= 0x80deb1feu;
        if (off_mask & 0x10u) y6 -= 0x9bdc06a7u;
        if (off_mask & 0x20u) y7 -= 0xc19bf174u;
        u256_w m2_hi = {
            (u64)fx_bswap32(y0) | ((u64)fx_bswap32(y1) << 32),
            (u64)fx_bswap32(y2) | ((u64)fx_bswap32(y3) << 32),
            (u64)fx_bswap32(y4) | ((u64)fx_bswap32(y5) << 32),
            (u64)fx_bswap32(y6) | ((u64)fx_bswap32(y7) << 32)
        };
        u32 base = 6u + idx * 4u;
        FX_WR(fx_io, base + 0u, z);
        FX_WR(fx_io, base + 1u, m1_hi);
        FX_WR(fx_io, base + 2u, pw_be);
        FX_WR(fx_io, base + 3u, m2_hi);
    }
}

int NOINLINE run_fixed_setup_and_assembly_bounded(u32 m14, u32 m15, u32 off_mask) {
    fx_nm = 0ULL; fx_rd = 0ULL; fx_wr = 0ULL; fx_sld = 0ULL; fx_sst = 0ULL; fx_err = 0u;
    fx_m_nm(96ULL); fx_m_stk(16ULL, 16ULL);
    fx_zero_live_state();
    fx_init_and_pack_256_lanes();
    fx_solve_pw_from_iv2();
    fx_assemble_colliding_messages(m14, m15, off_mask);
    if (fx_err || fx_nm > FIXED_NM_CAP || fx_rd > FIXED_MEM_RD_CAP || fx_wr > FIXED_MEM_WR_CAP || fx_sld > FIXED_STK_LD_CAP || fx_sst > FIXED_STK_ST_CAP) return 1;
    return 0;
}
```

### Appendix B.4. Compiled x86-64 `.su`, `objdump -dr`, and Tarjan-SCC Stack/Instruction Lowering Audit Across All 49 Functions (`gcc-13 -O2 -std=gnu11 -ffreestanding -fno-builtin -fno-jump-tables -fstack-usage -Wall -Wextra -Werror`)

Summary across all three freestanding objects linked with `16,384` B (`2^9` x 256-bit words, `address_bits = 9`) `.stack` inside `<= 1` MiB (`ASSERT(__st_e <= 0x100000)`): `emitter.o` (`42` `static` functions, `.su` sum `3760` B, peak with `64`-deep `XOR -> XOR_impl` = `9904 < 16,384` B, `87` CFG cycles with max `(700, 61, 47) <= MLP(768, 80, 64)`, `__st_e = 0x06ca00`), `m1_miner.o` (`2` `static` functions, `.su` sum `136` B `< 16,384` B, `2` CFG cycle with `(99, 4, 1) <= (512, 64, 64)`, `__st_e = 0x006f80`), and `fixed_setup.o` (`5` `static` functions, `.su` sum `272` B `< 16,384` B, `8` CFG cycles with max `(140, 30, 1) <= (192, 32, 24)`, `__st_e = 0x0091e0`):

| Unit | Function | `.su` (B, kind) | Static Insns | Frame Stack `(sld, sst)` | Entry Meter `(nm, sld, sst)` |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `emitter.o` | `emit` | `8` (`static`) | `286` | `(1, 1)` | `(384, 16, 16)` |
| `emitter.o` | `isfree` | `8` (`static`) | `109` | `(1, 1)` | `(160, 16, 16)` |
| `emitter.o` | `release` | `8` (`static`) | `127` | `(1, 1)` | `(192, 16, 16)` |
| `emitter.o` | `okp` | `8` (`static`) | `153` | `(1, 1)` | `(224, 16, 16)` |
| `emitter.o` | `gate_of` | `56` (`static`) | `413` | `(51, 29)` | `(512, 64, 48)` |
| `emitter.o` | `constw` | `56` (`static`) | `234` | `(31, 30)` | `(320, 48, 48)` |
| `emitter.o` | `outp` | `8` (`static`) | `147` | `(1, 1)` | `(224, 16, 16)` |
| `emitter.o` | `sortent` | `64` (`static`) | `480` | `(70, 73)` | `(640, 96, 96)` |
| `emitter.o` | `solve_m1_pw8_into_bank` | `56` (`static`) | `1760` | `(45, 25)` | `(2048, 64, 48)` |
| `emitter.o` | `take` | `224` (`static`) | `1290` | `(225, 173)` | `(1536, 256, 224)` |
| `emitter.o` | `mk` | `176` (`static`) | `2360` | `(363, 110)` | `(2816, 416, 160)` |
| `emitter.o` | `XOR_impl` | `80` (`static`) | `647` | `(11, 9)` | `(768, 32, 32)` |
| `emitter.o` | `XOR` | `16` (`static`) | `103` | `(3, 1)` | `(160, 16, 16)` |
| `emitter.o` | `sigma` | `80` (`static`) | `305` | `(15, 10)` | `(384, 32, 32)` |
| `emitter.o` | `AND` | `8` (`static`) | `143` | `(1, 1)` | `(192, 16, 16)` |
| `emitter.o` | `fa` | `80` (`static`) | `995` | `(54, 26)` | `(1152, 64, 48)` |
| `emitter.o` | `addc` | `80` (`static`) | `321` | `(14, 9)` | `(384, 32, 32)` |
| `emitter.o` | `add` | `8` (`static`) | `86` | `(0, 1)` | `(128, 16, 16)` |
| `emitter.o` | `wmsg` | `128` (`static`) | `396` | `(58, 31)` | `(512, 80, 48)` |
| `emitter.o` | `col_uc_b2` | `80` (`static`) | `215` | `(10, 8)` | `(320, 32, 32)` |
| `emitter.o` | `OR` | `8` (`static`) | `88` | `(1, 1)` | `(128, 16, 16)` |
| `emitter.o` | `colr` | `112` (`static`) | `1242` | `(74, 24)` | `(1408, 96, 48)` |
| `emitter.o` | `col` | `8` (`static`) | `86` | `(0, 1)` | `(128, 16, 16)` |
| `emitter.o` | `add3x` | `96` (`static`) | `1239` | `(56, 38)` | `(1408, 80, 64)` |
| `emitter.o` | `add3` | `8` (`static`) | `85` | `(0, 1)` | `(128, 16, 16)` |
| `emitter.o` | `addu` | `96` (`static`) | `478` | `(33, 10)` | `(640, 48, 32)` |
| `emitter.o` | `add2c` | `128` (`static`) | `1593` | `(132, 81)` | `(1792, 160, 112)` |
| `emitter.o` | `add2c_split` | `128` (`static`) | `277` | `(41, 29)` | `(384, 64, 48)` |
| `emitter.o` | `addm_fb` | `208` (`static`) | `2673` | `(353, 283)` | `(3072, 416, 320)` |
| `emitter.o` | `wstep` | `64` (`static`) | `1778` | `(34, 7)` | `(2048, 64, 32)` |
| `emitter.o` | `addm` | `8` (`static`) | `85` | `(0, 1)` | `(128, 16, 16)` |
| `emitter.o` | `ch3_run` | `144` (`static`) | `962` | `(70, 28)` | `(1152, 96, 48)` |
| `emitter.o` | `adduc` | `96` (`static`) | `866` | `(47, 20)` | `(1024, 64, 32)` |
| `emitter.o` | `t1hg_run` | `256` (`static`) | `1836` | `(160, 143)` | `(2048, 192, 176)` |
| `emitter.o` | `rnd` | `176` (`static`) | `1657` | `(113, 102)` | `(1920, 144, 128)` |
| `emitter.o` | `trace` | `240` (`static`) | `6062` | `(380, 262)` | `(6656, 448, 320)` |
| `emitter.o` | `count_only_build` | `96` (`static`) | `247` | `(32, 21)` | `(384, 48, 32)` |
| `emitter.o` | `run` | `224` (`static`) | `1223` | `(147, 85)` | `(1408, 160, 112)` |
| `emitter.o` | `search_offsets_bounded` | `80` (`static`) | `178` | `(18, 14)` | `(256, 32, 32)` |
| `emitter.o` | `search_selectors_bounded` | `80` (`static`) | `274` | `(13, 11)` | `(384, 32, 32)` |
| `emitter.o` | `search_wiggle_params_bounded` | `224` (`static`) | `1305` | `(152, 100)` | `(1536, 224, 144)` |
| `emitter.o` | `run_bounded_search_and_emit` | `48` (`static`) | `66` | `(12, 5)` | `(128, 32, 16)` |
| `m1_miner.o` | `score_m1_pair_scalar` | `56` (`static`) | `3160` | `(43, 27)` | `(3584, 64, 64)/iter` |
| `m1_miner.o` | `mine_m1_bounded` | `80` (`static`) | `163` | `(13, 11)` | `(512, 64, 64)/iter` |
| `fixed_setup.o` | `fx_zero_live_state` | `40` (`static`) | `121` | `(5, 5)` | `(160, 16, 16) + loops` |
| `fixed_setup.o` | `fx_init_and_pack_256_lanes` | `56` (`static`) | `239` | `(36, 21)` | `(256, 64, 32) + loops` |
| `fixed_setup.o` | `fx_solve_pw_from_iv2` | `40` (`static`) | `215` | `(7, 5)` | `(320, 16, 16) + loops` |
| `fixed_setup.o` | `fx_assemble_colliding_messages` | `104` (`static`) | `305` | `(43, 32)` | `(320, 48, 32) + loops` |
| `fixed_setup.o` | `run_fixed_setup_and_assembly_bounded` | `32` (`static`) | `50` | `(4, 4)` | `(96, 16, 16) + loops` |
