# BLAKE3 r7: a 256-lane bit-sliced distinguished-point collision search with a gate ledger

## 0. Summary

This entry finds a collision of the complete 7-round BLAKE3 digest (`blake3-r7-prefix-v1`) between two distinct 128-byte messages P || K || x and P || K || y. It is a single attempt of a parallel collision search (van Oorschot and Wiener) on the walk g(x) = f(x) XOR q, evaluated 256 points at a time by a generated bit-sliced straight line of 44,132 gates (XOR, AND and OR of 256-bit words). Distinguished points (DPs) are recorded in a quotient-filter table that fits, with the code, the counters and the register file, in 2^20 bytes. A key match is resolved by a two-lane recovery that evaluates the BLAKE3 compression itself; its cap covers every possible trail length, so every genuine key match yields a pair. The claim is conditional on one declared model premise, H1 (Section 9), and the success probability is at least 0.39 (Section 5, Appendix A).

Every executed operation is charged in the gate ledger `gate-ledger.json`. Each category cites one line of Section 6 that states the count and the cap, and Sections 3, 4, 7 and 8 justify those lines. The engine bound is B_total = 14982254383186481437491978096618445481666764 gates. With D = 49,044 (the canonical complete-hash denominator of blake3-r7), that gives time_log2 = 127.844373774193 canonical complete-hash equivalents. The memory is 1,048,572 bytes (memory_log2_bytes = 20).

This is a consolidated, self-contained description. It is a revision of this account's earlier entry 0752bd05-02f6-4ddd-942b-37789bd0afee, which it supersedes, and is re-accounted for the gate-ledger policy. The algorithmic changes against that entry are the following.
- The main loop runs exactly B batches. The loop counter is a segment down-counter, so the slice checks fall exactly on their batches and no late limit exists.
- The stage-1 filter is a single guarded level.
- Each table slot holds the whole 18-bit trail number, so a key match names exactly one stored trail.
- Recovery evaluates the compression on two lanes, priced at `hash_caps` `blake3-compression`. Its cap c_r = c + S + 3,000 is at least every trail length, and its pass-1 DP test has a program-enforced budget.
- The table holds 131,479 keys.
The first block P, the prefix K, the step and the success analysis are those of 0752bd05 with the parameters re-derived.

## 1. Target and relation

Target `blake3-r7-prefix-v1` is the benchmark's BLAKE3 profile at 7 rounds: the first 7 rounds in every chunk, parent and root compression. The two colliding messages are 128 bytes, M(x) = P || K || x, where:
- P is block 1, the 16 little-endian 32-bit words (P_INDEX mod 2^32, floor(P_INDEX / 2^32), 1007, 0, ..., 0) with P_INDEX = 115149544291968;
- K is the first 32 bytes of block 2, the words m0..m7 = (2^31, 0, 2^31, 0, 2^31, 0, 2^31, 0);
- x is a 256-bit integer, the words m8..m15 of block 2, little endian.
A 128-byte message is one chunk of two 64-byte blocks, so the tree has a single chunk whose last compression is the root.
- Block 1 is compressed with chaining value IV, counter 0, block length 64, flags CHUNK_START = 1, 7 rounds. Its chaining value is CV = 35F48385 7F4BE808 AD3EE1D1 0CA619BF 48BF0F58 DB396D0F E3500030 6C1F291A.
- Block 2 is compressed with chaining value CV, counter 0, block length 64, flags CHUNK_END | ROOT = 10, 7 rounds with the message permutation between rounds. The digest is the 8 words v[i] XOR v[i+8], i < 8, little endian.
This is `verifier/blake3.py:blake3(M(x), 7)`. Write f(x) for the digest read as a 256-bit little-endian integer.

The walk is on g(x) = f(x) XOR q, where q is the fixed 256-bit mask (weight 120) of the stored polarities of the 256 output planes of the circuit of Section 3: q = c3a52029c5ee1d12c4591c0c064f6af4b617f4d8f7c5a203745f51b71e08a813 (hex, most significant byte first). g(x) = g(y) if and only if f(x) = f(y). The search outputs x != y with g(x) = g(y), so M(x) != M(y) are two distinct 128-byte messages with equal complete digests.

Block 1 is the same bytes in every message the search hashes, so its compression is the same constant in every hash. The attempt computes it once, in its setup (Section 4.1), and charges that compression in the `compressions` category (Section 6). Every evaluation of g in the main loop is the compression of block 2 computed by the circuit of Section 3, and its gates are charged in categories. Every evaluation in the recovery is one call of a compression routine (Section 4.6), charged in the same category.

The program `experiments/b3gl.py` uses the Python standard library only. Its `--selftest` compares the bit-sliced step with the scalar compression and XOR q on 4,096 lanes, and on 4,096 lanes chained for 7 steps. It also:
- executes the register-allocated code on a register file;
- checks the recovery's scalar step against the bit-sliced step;
- checks the transpose and the table against a dictionary;
- checks the recovery with two checkpoint spacings;
- runs the search at width 18.
The selftest passes ("selftest True").

## 2. Machine and code conventions

Gate-ledger cost model: every executed operation is charged at the gate cap of the operation it is (`hashsmash-operation-gate-caps-v7`). The word operations of the search are 256-bit word operations at `old_word_ram_primitive_caps`: XOR, AND and OR at 256; add and subtract mod 2^256 at 1,274; equal at 511; conditional branch at 1,532. Aggregates of several old primitives are priced at the neutral cap K = 6,375, the largest old-primitive cap, valid for any covered primitive. The preprocessing programs are C programs on 32- and 64-bit integers; every C operation they execute is priced at `integer_caps_by_width` 256 `signed_divide` = 790,259, the largest integer cap, which is at least the cap of every integer, comparison, branch, load and store operation of any width up to 256. Compressions: the setup's compression of P (chaining value IV, flags 1) and every recovery step's compression of block 2 (chaining value CV, flags 10) are complete 7-round BLAKE3 compressions with an arbitrary chaining value, block, counter, length and flags. Each is charged at `hash_caps` `blake3-compression` = 59,115 gates per call, whose definition covers exactly that function (all 16 output words). The ledger counts no literal target compressions: H = 0.

Machine convention (H3, supporting, inherited from 7f3e749d-2c1e-4555-8c34-5e4ac9011927). The entry uses a load/store machine with 256-bit words, 256-bit immediates and R = 776 registers, and a conditional branch tests one register for zero.
- The register file is memory: it is counted, 24,832 bytes, and is addressable by loads and stores.
- Moves, loads and stores are old primitives of cap 0 and are not charged in the hot categories, which execute none. Where they occur in an aggregate, they are inside its K-priced count.
- The main loop has no load, store or move. The generated straight line needs 773 registers, and output plane j is written into the register of input plane j. The other three registers are the batch down-counter, the slices-left counter and the passing-budget counter.
Code is memory. A gate of the step or of the stage-1 test is one 4-byte record: a 2-bit opcode and three 10-bit register numbers. Every other instruction is charged 9 bytes, and at most 64 of them carry a 256-bit immediate at 37 bytes.

## 3. The step circuit (44,132 gates)

Representation. A 32-bit word is 32 planes, and plane j is a 256-bit word whose bit l is bit j of the word of lane l. A rotation renames planes (no operation). XOR of two words is 32 gates. Constants are folded at build time: CV, the IV words, K, the length 64 and the flag word 10. A signal is a pair (node, polarity): the register holds the node's value, and the true plane is that value XOR polarity, so complements are free.

Two-addend sums are a ripple of pivot full adders (6ae36351). Of three variable inputs, two have equal polarity; with the third as the pivot p and the two equal ones x and y:
- u = x XOR p;
- sum = u XOR y;
- carry = (u AND (y XOR p)) XOR p.
That is 5 gates. With one constant input the sum is x XOR y XOR k, and the carry is x AND y (k = 0) or x OR y (k = 1). With two constants the plane passes through.

Three-addend sums. Where the three words of a + b + m are all variable, they are added in one ripple whose carry between columns is a pair of planes (u, U) standing for U ? 1 : 2u (10ce9f59 and 1b7bd746). Bit 0 is a pivot full adder. Bits 1 to 30 each use one of three column forms (two templates and a synthesised form-2 table for four polarity contexts). The generator tries the six addend orders with the three forms as dry trials and keeps the cheapest. Bit 31 is 3 gates. When a K word is constant, the sum is two two-addend ripples.

Adding a constant k to a variable word costs 61 - 2 ctz(k) gates, and 0 when k mod 2^31 = 0: nothing below the lowest set bit, 2 gates per bit up to bit 30, and 1 at bit 31. The column calls of round 0 have constant inputs and constant messages (K), so their outputs are constants. Diagonal call j = 4..7 of round 0 adds two constants: k1 = a + b to the variable message word, and c to the variable d. The network therefore has exactly 43,800 + T + 6 * sum_j cst(K_j) gates, where T is the sum of the eight constant costs. For this P and K (`round0_constants`):

| diagonal call | k1 = a + b | ctz | gates | c | ctz | gates |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | 0x09800000 | 23 | 15 | 0xAE61E3D0 | 4 | 53 |
| 5 | 0xBCBCE600 | 9 | 43 | 0x4829BC7D | 0 | 61 |
| 6 | 0xB5ABA400 | 10 | 41 | 0xD517E840 | 6 | 49 |
| 7 | 0xE4000000 | 26 | 9 | 0x10CF7EDD | 0 | 61 |

T = 332 and the prefix price is 0 (every K word is 0 or 2^31), so the step has 43,800 + 332 = 44,132 gates. `python3 b3gl.py --scan-check` verifies gates = 43,800 + objective on the generator itself, for P and K and for three random candidates.

The generated line (`--ledger`, `--selftest`) has 44,132 gates = 36,210 XOR + 3,264 AND + 4,658 OR. No two gates are equal, every gate is used, and the generator reports 0 shared and 0 dead gates. Register allocation uses 773 registers with no moves. The 256 output planes are stored as produced and are the input planes of the next batch, so the walk is x -> g(x) = f(x) XOR q with no complement operation.

## 4. The search (program `experiments/b3gl.py`, functions `search`, `stage1`, `recover`)

### 4.1 Parameters and setup

- Width and DP rule. N = 2^256 with 256 lanes. A point x is a DP when its low 24 bits are all ones and F = (x >> 24) mod 2^98 is below Tp = 2,027. The density is theta = 2,027 / 2^122, and L = 1 / theta.
- Key. The key of a DP is the 35 bits of x at positions 122..156, followed by the 11 low bits of F: 46 bits in all. F < 2,027 <= 2^11, so the key determines F.
- Constants (`plan(256)`, printed by `python3 b3gl.py --ledger`):
  - B = 1324586850888000000000000000000000000 batches, so Q = 256 B = 339094233827328000000000000000000000000 evaluations;
  - c = ceil(20 L) = 52460897712280843528517298876382618, the cut age;
  - c_r = c + S + 3,000 = 52460897712280843528798773853096274 = M, the recovery cap. It is at least every trail length: a trail of age >= c is cut at the next slice check, at most S batches later (4.5);
  - S = 2^48 batches per slice;
  - pmax = ceil((1 + 2^-10) B P12) + 64 = 80340536369633054102596224388530073, with P12 = 1 - (1 - 2^-12)^256;
  - e2max = ceil((1 + 2^-10) Q / 2^24) + 64 = 20231329234841465950012207031314;
  - table capacity tmax = 131,479 keys in 131,480 slots;
  - CMAX = 1 cut trail;
  - KCHK = 16,002 checkpoint intervals of D = ceil(c_r / 16,002) = 3278396307479117830821070731978 steps.
  All of these are fixed immediates of the program: the attempt derives none of them at run time. B, Tp and the other constants were chosen offline by the calculation of Appendix A, which is evidence analysis about the published inequality, outside the attack.
- Setup. Draw one fresh uniform 256-bit word r. Compress P once (block 1, chaining value IV, flags 1) to obtain CV, and write it into the generator's constant table. Run the generator (Section 8.2), which writes the 44,132 gate records of the step and the 23 stage-1 AND records; the handler, setup and recovery code is a fixed image (no run-time assembly). Clear the table region (821,750 bytes, 25,680 words), the trail-number and birth arrays (160 words) and the 128 counter bytes, at most 3 operations per word (store, pointer step, branch): below 80,000 operations. Load the counters:
  - the passing-budget counter with pmax + 1;
  - the stage-1 hit counter with e2max + 1;
  - the cut counter with CMAX + 1;
  - the slices-left counter with ceil(B / S) - 1;
  - the batch down-counter with B mod S (B mod S = 5,570,471,919,616 is not 0).
  Trail t starts at r + t mod 2^256, and trails 0..255 are inserted into lanes 0..255.

### 4.2 The main loop (exactly B batches)

One batch is the following sequence.
- (a) The 44,132 gates of the step.
- (b) Stage 1: the AND of the 12 lowest planes, 11 ANDs into a register, then a branch on zero. If the AND is zero, no lane has those 12 bits all ones and control goes to (d).
- (c) Passing batch: decrement the passing-budget counter and branch on zero. Reaching zero halts the run, so the (pmax + 1)-th passing batch halts. Then AND the other 12 of the 24 low planes into the register (12 ANDs) and branch on zero. If the result is nonzero, it is the hit mask, and the hit handler (4.3) runs for each set lane.
- (d) Decrement the batch down-counter, then branch back to (a) if it is nonzero.
When the counter reaches zero, the segment ends. The slices-left counter is decremented and tested: if it was zero, the loop exits after exactly B batches (failure). Otherwise the slice check (4.5) runs, the down-counter is reloaded with S, and the loop continues. So the slice checks run after batches B mod S + i S, i = 0, 1, ..., and the loop executes exactly B batches on every path that does not halt earlier. A DP is never missed: its 24 low bits are all ones, so its batch passes (b) and its lane is a hit.
Per batch: 44,132 gates + 11 ANDs + 2 branches + 1 decrement. Per passing batch, in addition: 1 decrement, 1 or 2 branches and 12 ANDs.

### 4.3 Stage-1 hit handler (at most e2max + 1 runs, charged 4,000 operations each)

For each set bit of the hit mask:
- decrement the hit counter and branch on zero (a halt: the (e2max + 1)-th hit halts), 2 operations;
- isolate the lowest set bit h AND (0 - h) and clear it with h AND (h - 1), 4 operations;
- find its lane number l by 8 halving steps of at most 4 operations, 32 in all;
- extract the 256-bit point of lane l, 2,048 operations. For each of the 256 planes: load its register by address, shift right by l, AND 1, shift left by the plane number, OR into the accumulator (5), and the loop's address step, compare and branch (3);
- window test F < Tp: shift, AND, compare, branch, 4 operations;
- if not a DP, branch back to the mask loop, 2 operations.
Total at most 2,092 plus the mask-loop test. It is charged 4,000, all at K.

### 4.4 Finished trails and the table (at most tmax + 1 runs)

A DP ends its trail. The key formation takes 7 operations (shift, mask, shift, mask, OR, and the quotient/remainder split), then the table lookup runs.
- On a match, recovery (4.6) runs with the new trail t1 and the stored trail number t0.
- Otherwise, if the table holds tmax keys the run halts (table full). If not, the handler stores the 18-bit trail number under the key and starts trail t' = next in that lane. That takes the new start r + t' (1 operation), the insertion of its 256 bits into lane l, and the bookkeeping. The insertion costs 2,560 operations: for each plane, load, AND with the complement of the lane bit, shift right by the plane number, AND 1, shift left by l, OR, store (7), and the loop step (3). The bookkeeping covers the trail number, the birth batch and the absolute batch number B - S * slices_left - counter (3 operations), all below 200.
The total, besides the table walk, is below 2,800. It is charged 6,000 + 3.

The table is a quotient filter (Bender et al., VLDB 2012) of S_T = tmax + 1 = 131,480 slots of 50 bits, packed with slot i at bit 50 i. The 46-bit key splits into the quotient (its top 17 bits, 17 = floor(log2 S_T)), which is the home slot, and a 29-bit remainder. A slot holds:
- the remainder;
- the whole 18-bit trail number;
- three bits (occupied, continuation, shifted).
Trail numbers stay below 256 + 131,479 + 1 < 2^18. A lookup visits at most 3 S_T slots: the walk back to the start of the cluster, the walk over the runs, and the scan of the key's run. An insertion moves at most S_T entries one slot right. A visit costs at most 15 operations: offset arithmetic 6, 2 loads, 2 shifts, OR, mask, test, branch, increment. A move costs at most 27. One finished trail therefore costs at most 3 * 15 * S_T + 27 * S_T = 72 S_T table operations, charged 200 S_T. At most tmax keys are stored, so a slot is always empty and every walk ends. Equal stored keys return the stored trail number exactly (class `QF`, checked against a dictionary by the selftest).

### 4.5 Slice checks and cuts

At each segment end (4.2), at most ceil(B / S) times, the program does the following.
- It computes the absolute batch number b = B - S * slices_left - counter (3 operations, before the decrement) and the threshold b - c.
- It decrements the slices-left counter and branches on zero, reloads the down-counter and jumps back (4 operations).
- For each lane: load its birth, compare it with the threshold (unsigned order), branch, step the pointer, and branch on zero for the loop (5 operations each, 1,280 in all).
This costs below 1,300 and is charged 3,000 + 4 + 3 per segment.
A lane whose trail has age >= c is cut. The cut counter is decremented and tested, and the second cut halts the run. The trail number is kept in a control register (`cutset`, with at most CMAX = 1 element) and a new trail is inserted as in 4.4. This costs below 3,000 and is charged 6,000 + 3. At most CMAX + 1 = 2 cut events run.

### 4.6 Recovery (one run per attempt)

Recovery is called with the new trail t1, whose DP was just found, and the stored trail t0 with the same key. The 18-bit stored number is the whole trail number, so there is exactly one candidate. The lanes are two 256-bit words, a0 for t1 and a1 for t0, started at r + t1 and r + t0. One step of a lane computes a <- C(a) XOR q, where C(a) is one call of the compression routine on block 2 = K || a with chaining value CV, counter 0, length 64 and flags 10 (Section 2), returning the digest as one 256-bit word; so the step is g.

Pass 1. Pass 1 is KCHK = 16,002 outer iterations of D inner steps, K D = 52460897712280843528798773853111956 >= c_r steps in all.
- Each inner step advances both lanes. A finished lane is skipped by a branch, but it is charged as if it ran.
- Each lane-step is one compression call (category `compressions`), one XOR with q, and the 24-ones prefilter: an AND with 2^24 - 1, an XOR with 2^24 - 1, and a branch on zero. Per lane that is 2 XOR, 1 AND and 2 branches; the step also decrements the inner countdown and branches.
- A prefilter pass on an unfinished lane decrements the prefilter-pass counter, loaded with e2max + 1, and branches on zero, which halts the run. It then runs the window test F < Tp. If the point is a DP, the lane is finished and its length (the step number, from the two countdowns) and its DP are stored. This is at most 40 operations per pass (K).
- After each outer iteration the lanes not finished before its last step store their points as a checkpoint set (2 stores, 2 address increments), the all-finished test branches out of pass 1 when both lanes are finished, the inner countdown is reloaded and the outer countdown is decremented and tested: at most 30 operations (K). There are KCHK + 1 sets, including the starts.
- If lane 0 is not finished after K D steps, the run halts (recovery length). If lane 1 is not finished or its DP differs from lane 0's (a key false match), the run halts with no pair.
The recovery-length halt never fires: both trails are finished, so their lengths are at most c + S <= c_r <= K D. The prefilter-pass counter never reaches zero on a run: the points of t1 and t0 up to their DPs are exactly points those trails produced in the main loop, and each such point with 24 low ones was a stage-1 hit there, of which there are at most e2max.

Pass 2 runs once. Let A be the longer trail, d = l1 - l2 (subtract), and qd, rd its quotient and remainder by D (14-step binary long division, below 140 operations). The predicate is P(j): A_(j+d) = B_j.
- One probe of index i loads checkpoint i + qd of A, walks it rd < D single-lane steps, and compares it with checkpoint i of B.
- The run makes at most 15 probes: P(0), then a bisection over lo = 0, hi = floor(l2 / D) + 1 <= KCHK + 1 = 16,003 < 2^14, which needs at most 14 probes.
- A single-lane step is one compression (H), one XOR with q, a countdown decrement and a branch.
- The final joint walk from A_(lo D + d), B_(lo D) takes at most D steps, each of 2 compressions (H), 2 XORs with q, one equality test (equal256), one countdown decrement and 2 branches. At the first step with C(a) XOR q = C(b) XOR q and a != b it outputs the pair (P || K || a, P || K || b).
- Each probe besides its walk (midpoint, two checkpoint addresses and loads, comparison, update) is at most 100 operations (K). The recovery entry, d, the division, the final walk length and the output messages are at most 5,000 (K). The candidate bookkeeping (t0 compared with the 256 active trail numbers and the cut register, lane setup, end comparisons) is at most 5,000 (K).

Compression calls:
2 K D (pass 1) + 15 D (probes) + 2 D (joint walk) + 1 (the compression of P in the setup) = 104977528161788832060721505908667539, each at hash_caps blake3-compression = 59,115.

### 4.7 Halts

The run ends with failure at any of the following:
- the end of the B batches;
- the (pmax + 1)-th passing batch;
- the (e2max + 1)-th stage-1 hit;
- a full table;
- a second cut;
- recovery length (lane 0 not finished within K D steps);
- the recovery prefilter budget and the recovery length (never reached, 4.6);
- a recovery with no pair.
Each halt is a counter or test in the program, so every count in Section 6 bounds every path. There is no restart, no amplification and no stored collision.

## 5. Success probability

Heuristic H1 (Section 9). Let F be a uniformly random function on 256-bit values, and P_F the success probability of the same procedure with every evaluation of g replaced by F (lazy sampling). H1 states that the single attempt on the fixed target succeeds with probability at least P_F. Lemma 2 is a theorem about F with no premise. Its inputs are Lemma 1 (a statement about g) and the lazy-sampling facts (L1)-(L5).

Lemma 1 (a statement about g itself, no premise). Let x != y be evaluated inputs on two different finished trails with g(x) = g(y), both trails of length at most c_r. Both trails continue identically from g(x), so they end at the same DP with the same key, and the recovery runs on them: the slot of the earlier one holds its whole trail number t0, and the later one is t1. Pass 1 reaches both DPs within K D >= c_r steps and keeps the checkpoints. Let A be the longer trail, d = l1 - l2, and P(j): A_(j+d) = B_j.
- P(l2) holds (the common DP), and once true P stays true: A_(j+1+d) = g(A_(j+d)) = g(B_j) = B_(j+1).
- P(0) is false. If the start of B were A_d, every point of B would be a point of A; a finished trail repeats no point, so g(x) = g(y) would force x = y.
The bisection keeps P(lo D) false and P(min(hi D, l2)) true. The first j with P(j) true therefore lies in (lo D, min(hi D, l2)], and the joint walk from the retained A_(lo D + d), B_(lo D) reaches it within D steps. The pair returned there is a merge pair: a != b and g(a) = g(b), so f(a) = f(b). The recovery checks equality before it returns.
The key determines F (F < 2027 <= 2^11, and the key holds its 11 low bits), so two DPs with equal keys differ only if their bits above 156 differ. The table returns the stored trail number of a key exactly: the slot of an entry and the run structure give its 17 quotient bits, and the slot stores the 29 remainder bits and the whole 18-bit trail number (Section 4.4). The lanes do not interact: the generated step applies the same function to every lane (Section 3), so lane l holds g^b of its start after b batches, exactly as a scalar chain would. The recovery's step C(a) XOR q is the same function g (selftest: "recovery step (scalar compression of block 2, XOR q) vs the bit-sliced step: True").
The stage-1 test loses no event: a DP has its 24 low bits all ones, so its batch passes the first 12 planes and its lane is a hit. A 46-bit key match without a merge ends the run (a failure, counted in P_key; its cost is that of one recovery).
Corollary (any detected match). Every finished trail has length at most c + S <= c_r (4.6). So when a key match is detected between two finished trails that end at the same DP, pass 1 reaches both DPs, and the argument above yields a pair unless the start of one trail lies on the other (P(0) true), which is the event E1 of Lemma 2. A key match whose DPs differ is a key false match (P_key). Whichever key match the run detects first, it outputs a pair or fails in one of these counted events.

Lemma 2 (for the random function F; no premise). Notation:
- LANES = 256, B batches, Q = 256 B evaluations numbered t = 1, ..., Q batch by batch and lane by lane, b(t) = ceil(t / 256);
- N = 2^256, theta = 2,027 / 2^122 = 1 / L, c = ceil(20 L), S = 2^48;
- M = c + S + 3,000, an upper bound on every trail length (a trail of age >= c is cut at the next segment end, at most S batches later), and c_r = M;
- N' = (1 - theta) N, q = Q / L, tmax = 131,479, CMAX = 1;
- Pi_m = prod_(i<m) (1 - i / N'), PP = Q (Q - 1) / (2 N'), H = (Q (Q - 1) / 2 + 2^18 Q) / N';
- k = 131962, the least integer with e^-q (e q / k)^k <= 2^-40, and n2 = k + 257;
- p = e^(-c/L), p2(x) = e^(-(x-1)/L) (1 + (x - 1) theta / (1 - theta)), and p2 = p2(c).
Then
    P_F >= 1 - P_coll - P_delay - P_own - P_long - P_age - P_rec - P_dist - P_cut - 2^-40 - P_key - P_table - P_tiny,
where:
- P_coll = Pi_Q / (1 - kQ/N');
- P_delay is the bin sum of Step 4(d);
- P_own = Q L / N';
- P_long = M Q p (q + 256) / ((1 - p) N');
- P_age = PP p2(c);
- P_rec = 2 PP p2(c_r);
- P_dist = PP L (Q + 2^18) / N';
- P_cut = 1 - (1 - p)^n2 - n2 p (1 - p)^(n2-1) + (Q L / N')(1 + 22 e^-10 + 2 PP) + PP p (3 + 40);
- P_key = C(tmax + 1, 2) / (2^35 * 2027) (the tmax stored keys and the (tmax + 1)-th DP, which is looked up before the table-full halt);
- P_table = e^-q (e q / (tmax - 59))^(tmax - 59);
- P_tiny = Q 2^18 / N' + k^2 L / N' + 255 Q / N' + exp(-300 + (e^5 - 1) H) + 2^-90.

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

Step 3 (a first collision with a good partner is output). Say that the pair (t, y) with tau = t and V_t = V_y is good when (G1) y is not on the trail of t, (G2) b(y) < b(t), (G3) the trail of y is short, (G4) rho(y) <= B - b(t) and a(t) + rho(y) <= c - 1, (G5) a(t) + rho(y) <= c_r - 1 and a(y) + rho(y) <= c_r - 1, and that it is undisturbed when no fresh evaluation of the trail of y after t, up to its first DP, is a collision. Claim. On a good undisturbed pair, if the run does not halt early (second cut, table full, stage-1 or passing-batch budget, key false match) and is outside E1 and E2, the program outputs a pair. Proof. Let X and Y be the trails of t and y. The input of X after t is V_t = V_y, the input of Y after y, so the evaluations that X performs after t are the evaluations Y performs after y, the j-th of them in batch b(t) + j for X and in batch b(y) + j for Y (Y does not restart before its DP, because its trail is short, hence never cut, and its first DP is the (rho(y))-th evaluation after y). By (G2) Y evaluates each of them strictly before X, so X only repeats points (they are not fresh). Undisturbed: the evaluations of Y after t are fresh and not collisions (those before t are not collisions, tau being the first), so the lottery of the lane of Y decides the DP: Y ends with a DP at its rho(y)-th evaluation after y, in batch b(y) + rho(y) < b(t) + rho(y) <= B (G4), inside the run, and the key of the DP is stored (the table is not full). X repeats it in batch b(t) + rho(y) <= B with the same DP and the same key; X has then done a(t) + rho(y) + 1 <= c evaluations, so no slice check cut it (a slice check cuts a trail of age >= c, and the age before its last evaluation is a(t) + rho(y) <= c - 1). The two trails are different (G1), finished, with the same key, of lengths a(t) + 1 + rho(y) and a(y) + 1 + rho(y), both at most c_r (G5), and the inputs of t and of y are different (t is fresh) with g(t) = g(y): Lemma 1 applies. If the run detects a key match of two other finished trails first, the Corollary of Lemma 1 applies to that match: it is either a key false match (counted in P_key) or a genuine one, and a genuine one yields a pair outside E1. In both orders the program outputs a pair or fails in a counted event. QED.

Step 4 (the pairs that are not good, and the disturbance). Let W(t, y) be the event (tau = t, V_t = V_y) with xi_t = xi_y = 0 and work on N1 <= k - 1 outside E1 and E2. By Step 2, P(W(t, y) | xi) <= Pi_(t-1) / ((1 - kQ/N') N') <= 1 / ((1 - kQ/N') N'), and sum over t of P(W(t, y) | xi) is at most the sum over t of 1 / N', so at most Q / N'. A pair that is not good fails one of the following; each failure is bounded by the expected number of pairs of that kind times the hazard.
(a) (G1) fails: y is among the a(t) earlier evaluations of the trail of t; a(t) is at most g(t), the number of consecutive 0 coins just before t on its lane (g(t) as in Step 6 (ii)), E g(t) <= sum over i >= 1 of (1 - theta)^i <= L - 1, so the failure has probability at most Q L / N' = P_own.
(b) (G2) fails: y is in the batch of t before t, at most 255 pairs per t: 255 Q / N' (charged in P_tiny).
(c) (G3) fails: y is on a long trail. A long trail has at most M evaluations (it is cut at the first slice check at age >= c, at most S batches after it reaches age c, or finishes before), a y has at most Q partners t, and the number of long trails is at most the number of successes of the scan of Step 6 (i) (disjoint windows of c coins 0), with expectation at most p (q + 256) / (1 - p) there: M Q p (q + 256) / ((1 - p) N') = P_long.
(d) (G4) fails. rho(y) > B - b(t) means that the B - b(t) coins after y on its lane are all 0 (they lie in the batches b(y) + 1, ..., b(y) + B - b(t) <= B, inside the run), probability (1 - theta)^(B - b(t)) <= e^(-theta (B - b(t))) for each y. By Step 2 the pairs (t, y) with y < t contribute at most sum over t of (t - 1) Pi_(t-1) / ((1 - kQ/N') N') e^(-theta (B - b(t))), and (t - 1) Pi_(t-1) / N' = Pi_(t-1) - Pi_t, so, with b(t) <= ceil(b / 256) for t <= b and the sum of Pi_(t-1) - Pi_t over t in (a, b] equal to Pi_a - Pi_b, at most (1 - kQ/N')^-1 sum over the bins (a, b] (Pi_a - Pi_b) e^(-theta (B - ceil(b / 256))) = P_delay (the bins and the enclosures of Pi are in Appendix A). The second part, a(t) + rho(y) >= c: a(t) <= g(t) and rho(y) >= 1, so it requires g(t) + (rho(y) - 1) >= c - 1. If t and y are on different lanes the two coin sets are disjoint and g(t), rho(y) - 1 are dominated by independent geometric variables with values in 0, 1, 2, ...; the sum of two such variables is at least c - 1 only if a single i.i.d. sequence of coins has at most one 1 among its first c coins, hence among its first c - 1 coins: probability at most (1 - theta)^(c-1) + (c - 1) theta (1 - theta)^(c-2) <= p2. If they are on the same lane and (G1) and (G3) hold, y is on an earlier trail of the lane that is short, so it ended with a 1 before the start of the trail of t, and the two coin sets (those of rho(y) up to that 1, those of g(t) after it) are disjoint: the same bound. At most Q (Q - 1) / 2 pairs, each with hazard at most 1 / N': PP p2 = P_age.
(f) (G5) fails. The first part, a(t) + rho(y) >= c_r, is the second part of (d) with c_r in place of c: probability at most p2(c_r) per pair. The second part, a(y) + rho(y) >= c_r: the evaluations of the trail of y up to y are fresh and not DPs, so a(y) <= g(y), and xi_y = 0; the g(y) coins 0 before y, the coin of y and the rho(y) - 1 coins 0 after it form a run of 0s of length at least c_r, and the coins before and after y are disjoint and dominated by independent geometric variables, so the probability is at most p2(c_r) as in (d). At most Q (Q - 1) / 2 pairs, each with hazard at most 1 / N': 2 PP p2(c_r) = P_rec (with c_r = M this term is far below the others; it is kept).
(e) Disturbance. For a good pair let r' be the number of evaluations of the lane of y with index > t up to and including the first with xi = 1; the coins there are independent of F_t (L5, t is a stopping time) and r' is dominated by a geometric variable of mean L. The evaluations of Y after t and before its DP are at most r' fresh evaluations, each a collision with conditional probability at most (Q + 2^18) / N' given the history (L1; the last one, a DP-valued evaluation, is covered by E2, and counting it here only overcounts). For this bound W(t, y) is taken without the restriction to N1 <= k - 1 and outside E1, E2: it is the event (tau = t, V_t = V_y), which is F_t-measurable, so P(W(t, y) and disturbed) <= P(W(t, y)) L (Q + 2^18) / N'; the events W(t, y) for different (t, y) are disjoint (the values V_y are distinct before tau), so the sum of P(W(t, y)) is at most P(tau <= Q) <= sum over t of (t - 1)/N' = PP: PP L (Q + 2^18) / N' = P_dist.

Step 5 (the sum). With P(tau <= Q, N1 <= k - 1) >= 1 - Pi_(Q-k+1) - 2^-40 >= 1 - P_coll - 2^-40 (Pi_(Q-k+1) <= Pi_Q / (1 - kQ/N'): n0(Q) >= Q - k + 1 on N1 <= k - 1 and Pi decreases) and Step 3, the attempt succeeds unless one of the failures (a) to (f) occurs for the first collision, or E1, E2, N1 >= k occur, or the run halts early: P_F >= 1 - P_coll - 2^-40 - P_own - P_long - P_delay - P_age - P_rec - P_dist - 255 Q / N' - P(E1) - P(E2) - P(early halt). The early halts are charged in Step 6 (second cut) and Step 7 (table full, key false match, stage-1 and passing-batch budgets).

Step 6 (the cut count and the long trails; no premise). Let K be the number of trails that the run cuts or would cut (the second one halts the run). Split K = K_A + K_B: K_A counts the cut trails whose first c evaluations are all fresh, K_B the others.
(i) K_A. A trail counted by K_A has c fresh evaluations with non-DP outputs at c consecutive positions of its lane, so xi = 0 there; different such trails of a lane use disjoint positions. Scan each lane with trials: a trial starts at the current position u and succeeds if the c positions u, ..., u + c - 1 are all 0 (next trial at u + c); otherwise it fails at its first 1 (next trial after that 1). The scan of a lane stops at the first trial that would start after the run. Inside a maximal run of 0s the trials start at its first position and succeed floor(length / c) times, the largest number of disjoint length-c windows it holds; so K_A on a lane is at most the successes on that lane. Every failure but the last of a lane ends at a 1 of the run, so the failures are at most N1 + 256 <= k - 1 + 256 on N1 <= k - 1. Trial outcomes are independent Bernoulli(p'), p' = (1 - theta)^c <= p = e^(-c/L) (disjoint positions of an i.i.d. lottery; lanes concatenated as in (L3)). All successes therefore occur before failure number k + 256 of an infinite i.i.d. trial sequence, and two successes before that failure mean two successes among the first n2 = k + 257 trials:
    P(K_A >= 2, N1 <= k - 1) <= P(Binomial(n2, p) >= 2) = 1 - (1 - p)^n2 - n2 p (1 - p)^(n2 - 1)
(the tail increases with p, so p = e^(-c/L) is allowed).
The same scan counts the long trails of Step 2: a long trail of the free run is a window of c coins 0 at its start, the windows of different trails of a lane are disjoint, and a run of 0s holds at most floor(length / c) disjoint windows, which is what the scan finds; so the number of long trails is at most the number S_c of successes. The trial outcomes form one i.i.d. Bernoulli(p') sequence read in a stopping-time order (L3), so Wald's identity gives E S_c = p' E T, T = S_c + F_c the number of trials, with F_c <= N1 + 256 the number of failures, E F_c <= q + 256: E S_c <= p (q + 256) / (1 - p) (used in Step 4 (c)).
(ii) K_B. A trail T in K_B has a first non-fresh evaluation at age <= c - 1. Its previous evaluation t (age a(t) <= c - 2, T fresh up to t, so a(t) <= g(t), where g(t) is the number of consecutive 0s of the lottery just before t on its lane) is fresh, and V_t equals the input of an earlier fresh evaluation e' (the first evaluation of that input; a start is excluded). Call t the joining collision of T and e' its target. For a lane position e let sigma(e) be the number of positions from e to the first 1 at or after e (inclusive), and f'(e) that position: sigma is a function of the lottery, so it is determined by G. Choose T in K_B with the earliest joining collision. One of the following root events occurs:
- S: e' is on T itself. T then cycles through its own non-DP points and is cut.
- X: e' is on another trail T' and a(t) + sigma(e') >= c (hence g(t) + sigma(e') >= c).
- J2a: e' on T', a(t) + sigma(e') <= c - 1, and T' has a collision at a fresh position in [e', f'(e')).
- J2b: e' on T', and e' lies in a run of 0s of length >= c of its lane.
- Y: some trail has a collision at a fresh evaluation t'' while it has been fresh for at least c - 1 evaluations (g(t'') >= c - 1).
Proof that one occurs. Suppose not S, X, J2a. T evaluates the inputs evaluated by T' from e' on, one batch later or more, so T repeats them (non-fresh) while T' is ahead. If T' evaluates e', e' + 256, ..., f'(e') freshly (no collision there by not-J2a, and every non-fresh evaluation of T' is preceded by a collision of T'), the output at f'(e') is a DP (fresh, xi = 1), and T outputs the same DP at age a(t) + sigma(e') <= c - 1, before any slice check can cut it: T is not cut, a contradiction. If the run ends first, T, which is behind, is not cut either. So T' is cut before f'(e'), with all its evaluations from e' to the cut fresh. If all evaluations of T' from its start to the cut are fresh, they are >= c consecutive 0s containing e': J2b. Otherwise T' has a non-fresh evaluation before e', hence a joining collision before e' and before t; if it is at age <= c - 1, T' is in K_B with an earlier joining collision than T, against the choice of T; if not, the first c evaluations of T' were fresh and T' collided at age >= c - 1 while fresh: Y. QED.
Expected numbers of root events, each from the hazard (L1) (a collision of t with a given earlier value has conditional probability at most 1 / N' given G_(t-1), which includes the lottery, so lottery conditions can be attached):
- S: the inputs of T before and at t are a(t) + 1 <= g(t) + 1 values; E[g(t) + 1] <= sum for i >= 0 of (1 - theta)^i = L, so E_S <= Q L / N'.
- X: E_X <= sum over pairs e' < t of P(sigma(e') + g(t) >= c) / N'. Different lanes: sigma(e') - 1 and g(t) are independent and dominated by geometric variables on {0, 1, ...}, so the probability is at most P(at most one 1 in c - 1 Bernoulli trials) = (1 - theta)^(c-1) + (c - 1) theta (1 - theta)^(c-2) <= p2. Same lane, e' = t - j 256: if a 1 lies between them the two runs of 0s are disjoint and the same bound p2 holds; if the j positions are all 0, the probability is at most (1 - theta)^j T(c - 1 - 2j) with T the tail above (T = 1 below 1); the sum over j of these is at most L e^(-(c - 2)/(2L)) (2 + (c - 1)/L). Hence E_X <= (Q / N') L e^(-(c-2)/(2L)) (2 + (c-1)/L) + PP p2.
- J2a: two collisions, t (joining onto e') and t' on T' at a position in [e', f'(e')). If t' < t: for a given t', the e' with t' in [e', f'(e')) on the same lane are at most g(t') + 1, so the targets of t are at most the sum over collisions t' < t of g(t') + 1, and E_J2a1 <= Q L H / N'. If t' > t: the positions in the windows [e', f'(e')) of earlier joining targets number at most the sum of sigma(e') over collisions t, with expectation at most L Q (Q - 1) / (2 N') (E sigma = L), and each such position is a collision with probability at most (Q + 2^18) / N': E_J2a2 <= (Q + 2^18) L Q (Q - 1) / (2 N'^2). E_J2a.
- J2b: P(e' lies in a run of 0s of length >= c) <= (1 - theta) p2 (the 0s before and after e' are dominated by two independent geometric variables), so E_J2b <= PP (1 - theta) p2.
- Y: P(g(t'') >= c - 1) <= (1 - theta)^(c - 1) <= e^(-(c-1)/L), times the collision hazard summed over t'': E_Y <= e^(-(c-1)/L) H.
So P(K >= 2) <= P(K_A >= 2, N1 <= k - 1) + P(N1 >= k) + P(K_B >= 1) <= P(Binomial(n2, p) >= 2) + E_S + E_X + E_J2a + E_J2b + E_Y + [P(N1 >= k), charged once as 2^-40]; P_cut as in Lemma 2 (the program's `cut_halt`; the values are in Appendix A). There is no premise about K: the number of cut trails is bounded by this argument, and it needs no distribution of K. The bounds on S and J2a are not small (about Q L / N' each); they are the real cost of trails that close a cycle or join a path that is itself disturbed.

Step 7 (the early halts and the small terms). The attempt can end before it outputs the pair of Step 3 only by an early halt or by the events E1, E2, N1 >= k:
- the second cut (P_cut, Step 6);
- the recovery cap (P_rec, Step 4 (f)): pass 1 runs K D >= c_r = M steps, so every finished trail is reached, and the recovery-length halt never fires;
- table full: the finished trails are at most N1 + 59 outside 60 or more collisions, so tmax keys need N1 >= tmax - 59 (P_table);
- a key false match: the DPs looked up are at most tmax + 1 (tmax stored ends, then the DP whose lookup precedes the table-full halt), fresh DP values uniform on the DP class, and a false match needs two of them with equal F to agree in the 35 key bits above F (P_key = C(tmax + 1, 2) / (2^35 * 2027));
- the stage-1 budget e2max = ceil((1 + 2^-10) mu2) + 64, mu2 = Q / 2^24:
  - the fresh stage-1 hits are at most the sum of eta_t = 1[low 24 bits of V_t all ones] over the Q evaluations, dominated by Binomial(Q, 2^-24), above (1 + 2^-11) mu2 with probability at most exp(-2^-22 mu2 / 3);
  - the repeated hits after merges come from at most 60 colliding trails, each repeating at most M points that lie in at most 60 lane windows of total length at most M, and every such union of windows holds more than 2 M / 2^24 hits with probability at most e^(-0.386 M / 2^24);
  - since 2 M / 2^24 <= 2^-11 mu2 (Appendix A), the hits are at most e2max except with probability below e^-1000;
- the passing-batch budget pmax = ceil((1 + 2^-10) mu3) + 64, mu3 = B P12, P12 = 1 - (1 - 2^-12)^256:
  - a batch passes the first 12 planes only if one of its evaluations returns a value with the 12 low bits all ones; given the history, a batch has such a fresh evaluation with probability at most P12 (at most 256 fresh evaluations, each uniform and independent of the history), so these batches among the B batches are dominated by Binomial(B, P12), above (1 + 2^-11) mu3 with probability at most exp(-2^-22 mu3 / 3) (Chernoff);
  - the repeated evaluations are the at most 60 windows above, which hold more than 2 M / 2^12 values with the 12 low bits all ones with probability at most e^(-0.386 M / 2^12);
  - since 2 M / 2^12 + 3,001 P12 <= 2^-11 mu3 (Appendix A), the passing batches are at most pmax except with probability below e^-1000;
- the recovery prefilter budget, which never fires (Section 4.6);
- a recovery with no pair: a key false match (counted above) or a start lying on another trail (event E1).
There are no late limits: the segment down-counter places every slice check exactly on its batch, and the loop runs exactly B batches, so Step 3's condition rho(y) <= B - b(t) is exactly the condition of the run.
The number of collisions: every fresh evaluation with xi = 0 is a collision with conditional probability at most (t - 1 + 2^18) / N' (L1). So E w^(number of collisions) <= exp((w - 1) H) for w = e^5, and P(60 or more collisions) <= exp(-300 + (e^5 - 1) H).
P_tiny collects:
- Q 2^18 / N (E1);
- k^2 L / N' (E2);
- 255 Q / N' (Step 4 (b));
- exp(-300 + (e^5 - 1) H);
- 2^-90 for everything else of this step (the stage-1 and passing-batch budgets), for the rounding of the factors 1 - kQ/N' and of the enclosures of Pi (each below 2^-96), and for the differences between the exact Step 6 sums E_J2a, E_X, E_Y and their terms in the evaluated P_cut expression (each below 2^-100: they differ by O(theta) and O(1/N') relative terms).
This proves the lemma. QED.

Evaluation (Appendix A; the Decimal evaluator `loss_dec` of the program (`python3 b3gl.py --loss-dec B 131479 35`) at 80 digits with outward rounding, and the program's `_lossq` in floating point as a cross-check): P_F >= 0.3900000010004452362719 > 0.39. B is the least multiple of 10^24 with this bound at least 0.390000001 (B - 10^24 gives 0.3900000009999...).

## 6. Gate ledger

Each line below is cited by its category in `gate-ledger.json`. Notation:
- B = 1324586850888000000000000000000000000;
- pmax = 80340536369633054102596224388530073;
- e2max = 20231329234841465950012207031314;
- tmax = 131479, S_T = 131480;
- KD = 52460897712280843528798773853111956, the pass-1 steps;
- D = 3278396307479117830821070731978;
- SEG = 4705877823909077051213 = ceil(B / 2^48), the segment ends.
The counts are worst-case bounds over every path, from the program's counters and halts (Section 4.7).

- Ledger `step_xor`: the XOR gates of the step, 36,210 per batch (Section 3), at most B batches (4.2): B * 36210 = 47963289870654480000000000000000000000000, at xor256 = 256.
- Ledger `step_and`: the AND gates of the step, 3,264 per batch (Section 3), at most B batches: B * 3264 = 4323451481298432000000000000000000000000, at and256 = 256.
- Ledger `step_or`: the OR gates of the step, 4,658 per batch (Section 3), at most B batches: B * 4658 = 6169925551436304000000000000000000000000, at or256 = 256.
- Ledger `filter_and`: stage-1 ANDs (4.2 (b), (c)): 11 per batch and 12 per passing batch that does not halt (at most pmax, the guard halts the (pmax + 1)-th before its 12 ANDs): B * 11 + pmax * 12 = 15534541796203596649231154692662360876, at and256 = 256.
- Ledger `batch_branch`: branches of the loop (4.2): the stage-1 branch and the loop branch of every batch (2 B), the guard branch of at most pmax + 1 passing batches and the hit branch of at most pmax: B * 2 + (pmax + 1) + pmax = 2809854774515266108205192448777060147, at conditional-branch256 = 1532.
- Ledger `batch_decrement`: decrements of the loop (4.2): the batch down-counter of every batch (B) and the passing-budget counter of at most pmax + 1 passing batches: B + pmax + 1 = 1404927387257633054102596224388530074, at subtract-mod-2^256 = 1274.
- Ledger `segments`: segment ends (4.2, 4.5): at most SEG = ceil(B / 2^48) = 4705877823909077051213, each at most 3,000 (slice check) + 4 (slices-left decrement and branch, reload, jump) + 3 (batch number) = 3,007 operations: SEG * 3007 = 14150574616494594692997491, at K = 6375.
- Ledger `hits`: stage-1 hit lanes (4.3): at most e2max + 1 (the hit counter halts the (e2max + 1)-th), each at most 4,000 operations: (e2max + 1) * 4000 = 80925316939365863800048828125260000, at K = 6375.
- Ledger `finished_trails`: finished trails (4.4): at most tmax + 1 = 131,480 (tmax stored keys, then a match or the table-full halt), each at most 6,000 + 3 operations plus a table walk of at most 200 S_T, S_T = 131,480: 131480 * (6003 + 200 * 131480) = 3458187354440, at K = 6375.
- Ledger `cut_trails`: cut events (4.5): at most CMAX + 1 = 2 (the cut counter halts the second), each at most 6,000 + 3 operations: 2 * 6003 = 12006, at K = 6375.
- Ledger `rec_xor`: recovery XORs (4.6): 2 per lane-step of pass 1 (the q mask and the prefilter XOR) on 2 lanes for KD steps, 1 (q mask) per single-lane step of 15 probes of at most D steps, 2 per joint step for at most D steps: KD * 2 * 2 + 15 * D + D * 2 = 209899323586350519118319053614891450, at xor256 = 256.
- Ledger `rec_and`: recovery ANDs (4.6): the prefilter AND, 1 per lane-step of pass 1, 2 lanes, KD steps: KD * 2 = 104921795424561687057597547706223912, at and256 = 256.
- Ledger `rec_equal`: recovery equality tests (4.6): 1 per joint step of pass 2, at most D steps: D = 3278396307479117830821070731978, at equal256 = 511.
- Ledger `rec_branch`: recovery branches (4.6): per pass-1 step 2 per lane (finished skip, prefilter) on 2 lanes and the inner countdown branch, 1 per single-lane step of 15 probes of at most D steps, 2 per joint step: KD * (2 * 2 + 1) + 15 * D + D * 2 = 262360221298631362647117827468003406, at conditional-branch256 = 1532.
- Ledger `rec_decrement`: recovery countdown decrements (4.6): 1 per pass-1 step, 1 per single-lane step of 15 probes of at most D steps, 1 per joint step: KD + 15 * D + D = 52513352053200509414091910984823604, at subtract-mod-2^256 = 1274.
- Ledger `rec_control`: recovery aggregates (4.6): at most e2max prefilter passes (the prefilter-pass counter, loaded with e2max, halts) of at most 40 operations, KCHK + 1 = 16,003 checkpoint sets of at most 30, 16 probe overheads of at most 100, the recovery entry, division and output at most 5,000 and the candidate bookkeeping at most 5,000: e2max * 40 + 16003 * 30 + 16 * 100 + 5000 + 5000 = 809253169393658638000488281744250, at K = 6375.
- Ledger `setup`: setup (4.1): the 256 starts r + t inserted into their lanes, at most 4,000 each (2,560 for the insertion as in 4.4 and bookkeeping), the random word, the counter loads and constant initialisation at most 20,000, and the clearing of the table, trail and birth arrays and counter bytes (below 80,000) charged 300,000: 256 * 4000 + 20000 + 300000 = 1344000, at K = 6375.
- Ledger `generator`: the generator GEN_C (8.2): one deterministic run of at most 546,780,800 C-level operations (below 1.7 * 10^9 with every array access and call counted as 3), charged 10000000000, at integer_caps_by_width 256 signed_divide = 790259.
- Ledger `scan`: the scan for P and K (8.1): 12,128,987,643,904 + 2^47 + 2^41 = 155065499254784 candidates of SCAN_REF at 1,000,000 C operations each (below 25,000 executed): 155065499254784000000, at integer_caps_by_width 256 signed_divide = 790259.
- Ledger `compressions`: compression calls (4.1, 4.6): 2 lanes * KD pass-1 steps + 15 probes * D single-lane steps + 2 * D joint-walk calls + 1 (the compression of P in the setup): 2 * KD + 15 * D + 2 * D + 1 = 104977528161788832060721505908667539, at hash_caps blake3-compression = 59115.
- Ledger `target_compressions`: none: H = 0. Every compression call is in the `compressions` category at hash_caps.

Total: B_total = N * H + sum of cap * count = 14982254383186481437491978096618445481666764 gates; time_log2 = ceil12(log2(B_total / 49044)) = 127.844373774193.

Coverage:
- Main loop: every batch and every passing batch, at most B and pmax + 1.
- Handlers: hits, finished trails with their table walks, segment ends, cuts.
- Recovery: both passes, the probes, the checkpoints and the fixed parts.
- Setup: the random word, the starts, the counters and constant initialisation.
- Preprocessing: the scan for P and K, and the generator.
Failed attempts end at a halt whose work is inside these bounds. There is a single attempt, so there is nothing to restart. Reporting and the test harnesses of the experiments are outside the attack.

## 7. Memory

The search phase occupies 1,048,572 bytes in all, at most 2^20. That is code 196,646 + table 821,750 + register file 24,832 + counters 5,248 + advice 96, where:
- Code: 196,646 bytes. The 44,132 step gates and the 23 stage-1 ANDs are 4-byte records (176,620 bytes). The other instructions are 2,026 at 9 bytes (18,234): loop control 2, stage-1 branches and guard 4, handlers 1,060 (the plane loops, the event logic, the table walk), setup, cut and slice 160, and recovery 800 (including a looped compression routine of the 7-round block-2 compression). At most 64 of them carry a 256-bit immediate (+1,792).
- Table: 131,480 slots * 50 bits = 821,750 bytes.
- Register file: 776 * 32 = 24,832 bytes.
- Counters: 5,248 bytes, for the trail numbers (256 * 4), the births (256 * 16) and 128 bytes holding r (32), CV (32, written by the setup), the next trail number (4), the cut-trail register (4), the stage-1 hit counter (16; e2max < 2^105) and the cut counter (1): 89 bytes used. The batch down-counter, the slices-left counter and the passing-budget counter are the three registers of Section 2.
- Advice: 96 bytes, for P and K.

Recovery reuses dead memory. When recovery starts, the table, the step and stage-1 records, the trail arrays and registers 128..775 are dead: 821,750 + 176,620 + 5,120 + 20,736 = 1,024,226 bytes. The checkpoint sets need (KCHK + 1) * 2 * 32 = 1,024,192 bytes, which fits; KCHK = 16,002 is the largest that fits. The recovery first copies t0 (read from its slot), t1, r and CV into retained registers 0..127 (the 128 counter bytes lie outside the region; q is an immediate of the recovery code). Its compression routine works in registers 0..127. The live recovery code and the advice lie outside the region.

Setup phase: main code 196,646 + advice 96 + counters 5,248 + register file 24,832 + generator code + generator scratch. The generator code is charged at 79,956 bytes, its WebAssembly image size of 2,221 instructions at 36 bytes, as reported for this generator in 7f3e749d. Natively, gcc -Os x86-64 text is 5,042 bytes. The generator scratch is 49,861 bytes: use counts 45,057, state 2,400, constant tables 288, stack 2,048 and result record 68. The setup phase is therefore 356,639 bytes. The scan (Section 8.1) runs before it in the same region: native text 2,601 bytes and static state 34,820 bytes, below the generator's image and scratch.

## 8. Preprocessing

### 8.1 The scan for P and K

P and K are the output of the fixed procedure SCAN_REF (Appendix B) on the i-line with seed 1007 and TX = 31. For each candidate i:
- block 1 is (i mod 2^32, floor(i / 2^32), 1007, 0, ..., 0), and CV is its chaining value (7 rounds, flags 1);
- each column c = 0..3 of block 2 has four prefix options o (m(2c) = floor(o / 2) * 2^31, m(2c + 1) = 2^31 if o is odd, else 0);
- the objective is the eight round-0 constant costs of Section 3 plus the prefix price 6 * cst of the K words, minimised over the 4^4 option vectors by a pass over o0 and dynamic programming around the column cycle.
The result is the first index with the least objective.

The procedure was evaluated over 12,128,987,643,904 + 2^47 candidates: the twenty parts of 38e181d8 and 67f6192b and their continuation, then 128 parts [2^44 + k 2^40, 2^44 + (k + 1) 2^40). Part 88 printed `r=7 i=115149544291968 seed=1007 tx=31 cost=332 K=80000000,00000000,80000000,00000000,80000000,00000000,80000000,00000000`. SCAN_REF compiled with gcc -O2 reproduces this line on the window [115149544291952, +32) with objective 332. The run used SCANV (Appendix B), an AVX-512 evaluation whose output equals SCAN_REF's. The charged procedure is SCAN_REF with its parameters (rounds 7, seed 1007, TX 31, and the part's start and count) as constants instead of the `atoi`/`strtoull`/`strtoul` parsing of `main`, and with every `printf`/`fflush` replaced by a write of (best, i, options) into a record; printing is reporting. SCANV executes, per group of 16 candidates, its vector lower-bound path (each 512-bit vector operation is 16 lane operations of the same kinds as SCAN_REF's, and the path computes a subset of SCAN_REF's per-candidate quantities) plus, on a group that passes the prefilter, SCAN_REF's own scalar code for each of the 16 lanes; so its per-candidate work is also below the charge below. No number of the claim depends on whether the scan is optimal, only on the gate count of the chosen P and K, which the generator determines.

Charge, worst case per candidate at TX = 31 and 7 rounds. Every loop of SCAN_REF has a constant trip count (n = 4 options, 7 rounds, 16 permutation entries). Its C operations are 32- and 64-bit additions, XORs, shifts, ORs, comparisons, branches, loads, stores, index arithmetic and ctz. The tally:
- `compress`: initialisation 100; per round, 8 G calls of 22 arithmetic operations and 10 array accesses (256) plus the permutation and its loops (150); 7 rounds come to 2,940; output 40. Below 3,200 in all.
- The column loop: 16 options of at most 70 operations, 1,120.
- The cycle DP: per o0 at most 64 + 304 + 348 + 24 plus 4 record updates of 30 (860); 4 values of o0 give 3,440.
- The candidate loop: 30.
The total is below 7,800; counting every array access as 3 operations (index add, multiply, load or store) it is below 25,000. The charge is 1,000,000 C operations per candidate. The development allowance adds 2,199,023,255,552 = 2^41 candidates: comparisons of SCANV with SCAN_REF, test runs, and evaluations past the end of parts. Every C operation is charged at 790,259.

### 8.2 The generator

GEN_C (`python3 b3gl.py --gen-c`) is the freestanding C generator of 7f3e749d with this entry's CV and K tables. It builds the network of Section 3 twice (pass 0 counts uses; pass 1 allocates registers and writes the 4-byte records), with no node table. It is deterministic. GEN_C compiled natively by gcc 13 -O1 with a driver that calls `run()` emits the identical program: error 0, 44,132 records, 773 registers, 44,389 nodes, 1,282,352 = 2 * 641,176 gate-constructor calls, and the same q.

Worst-case C-operation bound of that run. Per pass:
- 56 G calls, each executing at most 300,000 operations of its own besides gate-constructor calls. The two three-addend sums are at most 30 columns * 19 column builds * 215 operations plus 400 for the all-variable tests, each below 131,000. The two ripples are below 2,200 each, the four XOR-rotations below 700 each, and the two message loads below 200 each.
- At most 400 operations per gate-constructor call: `mk` with its free-register search over 24 words and 32 bits, and `XOR`/`AND`/`OR`.
- At most 20,000 for the trace's constants, permutations and output loop.
`run` adds below 200,000 (clearing 45,057 use counts). Total: 2 * (56 * 300,000 + 641,176 * 400 + 20,000) + 200,000 = 546,780,800 C-level operations; counting every array access and every call or return as 3 operations, below 3 * 546,780,800 < 1.7 * 10^9. It is charged 10,000,000,000 C operations at 790,259.

Preprocessing total: scan 155065499254784000000 + generator 10,000,000,000 C operations at 790,259, plus setup 1344000 operations at 6,375. That is 122541906383488947624059115 gates, so preprocessing_log2 = log2(122541906383488947624059115 / 49044) = 71.0816 (declared 71.09), all inside time_log2.

## 9. Heuristics, experiments, limitations

H1 (score-critical model premise). H1 is stated for this g: block 2 with chaining value CV, prefix K, flag word 10 and the mask q. It cannot be tested at width 256. It is declared and not proved. In the terms Lemma 2 uses, its content is four clauses:
- (a) distinct evaluated inputs collide with probability 2^-256;
- (b) the iterates from the starts r + t have the first-collision law of a random mapping;
- (c) a point is a DP with probability 2027 / 2^122, independently of the collision events;
- (d) adaptivity: given the whole history of the run and which later outputs are DPs, a fresh evaluation equals a given earlier non-DP output with probability at least 2^-256, the lazy-sampling hazard (L1) that F has by construction.
P and K were selected only by the gate count of the round-0 constants, not by any output of g. If the real collision hazard is lower than assumed, the bound can fail and the budget must be recalculated. The certified margin above 0.39 is about 1.0004e-9.

H3 (supporting convention): the 776-register machine of Section 2, with the zero-test branch, the addressable register file and the code-record prices.

Experiments (`experiments/manifest.json`, program `experiments/b3gl.py`, standard library only):
- `bsrho-n18` runs one attempt of the 256-lane search at width 18 per trial: plan(18), stage 1, the table, the cut rule and the two-lane recovery. Pairs are rechecked on the complete 128-byte messages by the organizer's reference.
- `proj-k0-w256` evaluates 1,024 full-width points with the bit-sliced circuit and returns a pair agreeing in the low 20 digest bits.
Both assert 44,132 = 43,800 + 332 before any trial. A local emulation (256 trials each, seeds from SHA-256 of the id and trial number, every pair rechecked with `verifier/blake3.py` at 7 rounds) gave:
- bsrho-n18: 185 verified, 0 bad, 71 null;
- proj-k0-w256: 106 verified, 0 bad, 150 null.
These are program checks. No number of the claim is estimated from them.

Limitations:
- H1 is a premise about a fixed function.
- Reduced-width and projection experiments do not establish full-scale behaviour.
- The register-file convention is declared.
- The generator code size is the reported WebAssembly measurement of its predecessor's identical source; the native text is far smaller.

Credits:
- The program, search, handlers, recovery method, success proof and experiments come from Jbenisek's 7f3e749d-2c1e-4555-8c34-5e4ac9011927 and its lineage (2c5a749b, 3c2d1220, b9f7a2bc, a40617e4, 0a9640ed, 62cfd777, 3356413f, e479cbbf and others named there).
- The two-block form with the scanned first block, the round-0 constant analysis, the scan procedure and the generator with a chaining-value table come from mpjunior92's 4ea93391-bf85-4892-8244-ab531b900101.
- The three-addend column with the carry pair comes from mitchuski's 10ce9f59 and 1b7bd746. The pair encoding is the MDFA block of Demenkov, Kojevnikov, Kulikov and Yaroslavtsev, 2010.
- The column circuits per polarity context and the 4-byte gate record come from 0xplemonade's 11d961ad and c1e9a797.
- The pivot full adder and the mask walk come from jungjipdo's 6ae36351.
- The two-block form with a fixed first block declared as advice comes from Jbenisek's a72f48eb and fc39027a.
- The two-operation passing-budget guard comes from e6b316ce.
- The scan extension comes from 42172756.
- This account's 0752bd05 contributed the objective-332 block and the explicit-budget certificate.
New here:
- exactly B batches with segment down-counters;
- the single guarded filter;
- 18-bit stored trail numbers with a single-candidate, two-lane recovery on target compressions and a program-enforced prefilter budget;
- tmax = 131,479;
- the gate-ledger accounting.

## Appendix A. Independent evaluation of the bound

The evaluator `loss_dec` (in `experiments/b3gl.py`, run as `python3 b3gl.py --loss-dec 1324586850888000000000000000000000000 131479 35`) is a Decimal computation at 80 digits, independent of the program's floating-point `_lossq`. It computes:
- the upper and lower enclosures of Pi_m: exp(-m(m-1)/(2N')) and exp(-m(m-1)/(2N') - (m-1)m(2m-1)/(6N'^2));
- the delay sum, with 2,000 bins up to Q - 120 * 256 * L and 20,000 bins after, the edges rounded down to integers, each bin using the upper Pi at its left edge and the lower Pi at its right, and the exponent B - ceil(right / 256);
- each term inflated by a relative 10^-40.
At B = 1324586850888000000000000000000000000, tmax = 131479, 35 key bits above F and Tp = 2027:

```json
{
  "B": "1324586850888000000000000000000000000",
  "Tp": 2027,
  "tmax": 131479,
  "key_bits_above_F": 35,
  "c": "52460897712280843528517298876382618",
  "cr": "52460897712280843528798773853096274",
  "KCHK": 16002,
  "D": "3278396307479117830821070731978",
  "e2max": "20231329234841465950012207031314",
  "pmax": "80340536369633054102596224388530073",
  "k": 131962,
  "n2": 132219,
  "q": "129275.040502384568524977390348140344",
  "terms": {
    "collision": "6.0864841922084940461535733E-1",
    "delay": "1.2004568019947422737849034E-3",
    "own": "7.6815212648856818130481003E-6",
    "long": "4.1016769279678456423148466E-8",
    "age": "2.1491245273462696835391277E-8",
    "rec": "4.2982490546925393666389806E-8",
    "dist": "3.8139865849832849116144578E-6",
    "cut": "1.5398300158460849186781627E-5",
    "finished": "9.0949470177292823791503906E-13",
    "key": "1.2410306145465088761023365E-4",
    "table": "2.0615833041367134669470811E-8",
    "tiny": "8.0779472985487259991579962E-28"
  },
  "P_lower": "0.3900000010004452362718815612989951541684"
}
```

Side conditions of Step 7:
- 0.108 mu2 > 1000;
- 240 M <= Q, since M = 52460897712280843528798773853096274 and 240 M = 12590615450947402446911705724743105760 <= Q = 339094233827328000000000000000000000000;
- 2^-22 mu3 / 3 > 1000, with mu3 = B P12 = 8.026216E+34;
- 2 M / 2^12 + 3001 P12 = 2.561567E+31 <= 2^-11 B P12 = 3.919051E+31;
- 2 M / 2^24 = 6.253826E+27 <= 2^-11 mu2 = 9.868941E+27, with mu2 = Q / 2^24 = 2.021159E+31;
- 0.386 M / 2^24 > 1000.

## Appendix B. The scan programs (Section 8.1)

SCAN_REF defines the procedure (compiled with `gcc -O2`; its evaluation of one candidate is also the Python function `scan_candidate` of the program). SCANV is the AVX-512 evaluation used for the run (compiled with `gcc -O3 -march=native -DNXC=2`, NXC = 2^(32 - TX), the number of first-word options); its output was compared byte for byte with SCAN_REF's: the first 2^20 candidates and 2^23 candidates from i = 7 * 10^9 at 4 rounds with TX = 30 (seed 1004), 2^22 candidates from i = 3,000,000 at 6 rounds with TX = 31 (seed 1006), and 2^22 candidates from 0 at 7 rounds with TX = 31 (seed 1007), with identical output (as in my 38e181d8).
```c
/* SCAN_REF (scalar reference of the scan of proof 8.1; defines the procedure).  Generalised scan for P and K (block 1 = (i mod 2^32, i >> 32, seed, 0, ..., 0)).
   Prefix options per column c: m[2c] = x, a multiple of 2^TX (2^(32-TX) values), m[2c+1] = y in {0, 2^31}.
   Objective (= generator gates minus the fixed network): T(CV, K) + (ROUNDS - 1) * sum_j cst(K_j), cst(k) = 0 if k mod 2^31 = 0 else 61 - 2 ctz(k).
   Per candidate the least objective over the 2^(33-TX) options per column (4 columns) is found by a pass over o0 and dynamic programming around the column cycle.
   A line is printed when a candidate is strictly better than every earlier one.  usage: scan_ref ROUNDS START COUNT SEED TX */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
static const uint32_t IV[8]={0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19};
static const int PERM[16]={2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8};
#define ROR(x,k) (((x)>>(k))|((x)<<(32-(k))))
#define G(a,b,c,d,x,y) do{ a=a+b+(x); d=ROR(d^a,16); c=c+d; b=ROR(b^c,12); a=a+b+(y); d=ROR(d^a,8); c=c+d; b=ROR(b^c,7);}while(0)
static void compress(const uint32_t cv[8], const uint32_t m0[16], uint32_t flags, int rounds, uint32_t out[8]){
  uint32_t v[16], m[16], t[16];
  for(int i=0;i<8;i++) v[i]=cv[i];
  v[8]=IV[0];v[9]=IV[1];v[10]=IV[2];v[11]=IV[3];v[12]=0;v[13]=0;v[14]=64;v[15]=flags;
  for(int i=0;i<16;i++) m[i]=m0[i];
  for(int r=0;r<rounds;r++){
    G(v[0],v[4],v[8],v[12],m[0],m[1]); G(v[1],v[5],v[9],v[13],m[2],m[3]);
    G(v[2],v[6],v[10],v[14],m[4],m[5]); G(v[3],v[7],v[11],v[15],m[6],m[7]);
    G(v[0],v[5],v[10],v[15],m[8],m[9]); G(v[1],v[6],v[11],v[12],m[10],m[11]);
    G(v[2],v[7],v[8],v[13],m[12],m[13]); G(v[3],v[4],v[9],v[14],m[14],m[15]);
    for(int i=0;i<16;i++) t[i]=m[PERM[i]];
    for(int i=0;i<16;i++) m[i]=t[i];
  }
  for(int i=0;i<8;i++) out[i]=v[i]^v[i+8];
}
static inline int cst(uint32_t k){ if((k&0x7fffffffu)==0) return 0; return 61-2*__builtin_ctz(k); }
static int best=1<<30, TX;

static void scalar(uint64_t i, int rounds, uint32_t seed){
  uint32_t m[16]={0}; uint32_t cv[8];
  m[0]=(uint32_t)i; m[1]=(uint32_t)(i>>32); m[2]=seed;
  compress(IV,m,1,rounds,cv);
  int n=2<<(32-TX);
  static uint32_t Ya[4][512], Yb[4][512]; static int Cc[4][512];
  for(int c=0;c<4;c++) for(int o=0;o<n;o++){
    uint32_t x=(uint32_t)(o>>1)<<TX, y=(o&1)?0x80000000u:0;
    uint32_t a=cv[c],b=cv[4+c],cc=IV[c],d=(c==2?64:(c==3?10:0));
    G(a,b,cc,d,x,y);
    Ya[c][o]=a; Yb[c][o]=b; Cc[c][o]=cst(cc)+(rounds-1)*cst(x);
  }
  static int f1[512], f2[512], a2[512], f3[512], a3[512];
  for(int o0=0;o0<n;o0++){
    for(int o1=0;o1<n;o1++) f1[o1]=Cc[0][o0]+cst(Ya[0][o0]+Yb[1][o1])+Cc[1][o1];
    for(int o2=0;o2<n;o2++){ int b=1<<30,bi=0; for(int o1=0;o1<n;o1++){int t=f1[o1]+cst(Ya[1][o1]+Yb[2][o2]); if(t<b){b=t;bi=o1;}} f2[o2]=b+Cc[2][o2]; a2[o2]=bi; }
    for(int o3=0;o3<n;o3++){ int b=1<<30,bi=0; for(int o2=0;o2<n;o2++){int t=f2[o2]+cst(Ya[2][o2]+Yb[3][o3]); if(t<b){b=t;bi=o2;}} f3[o3]=b+Cc[3][o3]+cst(Ya[3][o3]+Yb[0][o0]); a3[o3]=bi; }
    for(int o3=0;o3<n;o3++) if(f3[o3]<best){ best=f3[o3]; int o2=a3[o3], o1=a2[o2]; int op[4]={o0,o1,o2,o3};
      printf("r=%d i=%llu seed=%u tx=%d cost=%d K=",rounds,(unsigned long long)i,seed,TX,best);
      for(int c=0;c<4;c++) printf("%08x,%08x%s",(uint32_t)(op[c]>>1)<<TX,(op[c]&1)?0x80000000u:0,c<3?",":"\n");
      fflush(stdout);}
  }
}
int main(int argc,char**argv){
  int rounds=atoi(argv[1]); uint64_t start=strtoull(argv[2],0,0), count=strtoull(argv[3],0,0); uint32_t seed=strtoul(argv[4],0,0);
  TX=atoi(argv[5]);
  for(uint64_t i=start;i<start+count;i++) scalar(i,rounds,seed);
  printf("done r=%d start=%llu count=%llu seed=%u tx=%d best=%d\n",rounds,(unsigned long long)start,(unsigned long long)count,seed,TX,best);
  return 0;
}
```

```c
/* SCANV: AVX-512 evaluation of the scan of proof 8.1 (SCAN_REF), with a lower-bound prefilter before the cycle DP; generalised scan for P and K (block 1 = (i mod 2^32, i >> 32, seed, 0, ..., 0)).
   Prefix options per column c: m[2c] = x, a multiple of 2^TX (2^(32-TX) values), m[2c+1] = y in {0, 2^31}.
   Objective (= generator gates minus the fixed network): T(CV, K) + (ROUNDS - 1) * sum_j cst(K_j), cst(k) = 0 if k mod 2^31 = 0 else 61 - 2 ctz(k).
   Exact: the vector path computes a lower bound (y = 0, every term whose ctz >= 16 counted as 0, which bounds every y variant from below);
   a 16-lane group with any lane whose bound is strictly below the running best is re-evaluated lane by lane exactly (scalar, all options).
   A line is printed when a candidate is strictly better than every earlier one.  usage: scanv ROUNDS START COUNT SEED TX [BOUND]  (compile with -DNXC=2^(32-TX); START, COUNT multiples of 16) */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <immintrin.h>
static const uint32_t IV[8]={0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19};
static const int PERM[16]={2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8};
#define ROR(x,k) (((x)>>(k))|((x)<<(32-(k))))
#define G(a,b,c,d,x,y) do{ a=a+b+(x); d=ROR(d^a,16); c=c+d; b=ROR(b^c,12); a=a+b+(y); d=ROR(d^a,8); c=c+d; b=ROR(b^c,7);}while(0)
static void compress(const uint32_t cv[8], const uint32_t m0[16], uint32_t flags, int rounds, uint32_t out[8]){
  uint32_t v[16], m[16], t[16];
  for(int i=0;i<8;i++) v[i]=cv[i];
  v[8]=IV[0];v[9]=IV[1];v[10]=IV[2];v[11]=IV[3];v[12]=0;v[13]=0;v[14]=64;v[15]=flags;
  for(int i=0;i<16;i++) m[i]=m0[i];
  for(int r=0;r<rounds;r++){
    G(v[0],v[4],v[8],v[12],m[0],m[1]); G(v[1],v[5],v[9],v[13],m[2],m[3]);
    G(v[2],v[6],v[10],v[14],m[4],m[5]); G(v[3],v[7],v[11],v[15],m[6],m[7]);
    G(v[0],v[5],v[10],v[15],m[8],m[9]); G(v[1],v[6],v[11],v[12],m[10],m[11]);
    G(v[2],v[7],v[8],v[13],m[12],m[13]); G(v[3],v[4],v[9],v[14],m[14],m[15]);
    for(int i=0;i<16;i++) t[i]=m[PERM[i]];
    for(int i=0;i<16;i++) m[i]=t[i];
  }
  for(int i=0;i<8;i++) out[i]=v[i]^v[i+8];
}
static inline int cst(uint32_t k){ if((k&0x7fffffffu)==0) return 0; return 61-2*__builtin_ctz(k); }
static int best=1<<30, TX;
#ifndef NXC
#define NXC 2
#endif
#define NX NXC
static void scalar(uint64_t i, int rounds, uint32_t seed){
  uint32_t m[16]={0}; uint32_t cv[8];
  m[0]=(uint32_t)i; m[1]=(uint32_t)(i>>32); m[2]=seed;
  compress(IV,m,1,rounds,cv);
  int n=2*NX;
  static uint32_t Ya[4][512], Yb[4][512]; static int Cc[4][512];
  for(int c=0;c<4;c++) for(int o=0;o<n;o++){
    uint32_t x=(uint32_t)(o>>1)<<TX, y=(o&1)?0x80000000u:0;
    uint32_t a=cv[c],b=cv[4+c],cc=IV[c],d=(c==2?64:(c==3?10:0));
    G(a,b,cc,d,x,y);
    Ya[c][o]=a; Yb[c][o]=b; Cc[c][o]=cst(cc)+(rounds-1)*cst(x);
  }
  static int f1[512], f2[512], a2[512], f3[512], a3[512];
  for(int o0=0;o0<n;o0++){
    for(int o1=0;o1<n;o1++) f1[o1]=Cc[0][o0]+cst(Ya[0][o0]+Yb[1][o1])+Cc[1][o1];
    for(int o2=0;o2<n;o2++){ int b=1<<30,bi=0; for(int o1=0;o1<n;o1++){int t=f1[o1]+cst(Ya[1][o1]+Yb[2][o2]); if(t<b){b=t;bi=o1;}} f2[o2]=b+Cc[2][o2]; a2[o2]=bi; }
    for(int o3=0;o3<n;o3++){ int b=1<<30,bi=0; for(int o2=0;o2<n;o2++){int t=f2[o2]+cst(Ya[2][o2]+Yb[3][o3]); if(t<b){b=t;bi=o2;}} f3[o3]=b+Cc[3][o3]+cst(Ya[3][o3]+Yb[0][o0]); a3[o3]=bi; }
    for(int o3=0;o3<n;o3++) if(f3[o3]<best){ best=f3[o3]; int o2=a3[o3], o1=a2[o2]; int op[4]={o0,o1,o2,o3};
      printf("r=%d i=%llu seed=%u tx=%d cost=%d K=",rounds,(unsigned long long)i,seed,TX,best);
      for(int c=0;c<4;c++) printf("%08x,%08x%s",(uint32_t)(op[c]>>1)<<TX,(op[c]&1)?0x80000000u:0,c<3?",":"\n");
      fflush(stdout);}
  }
}
typedef uint32_t V __attribute__((vector_size(64)));
typedef int32_t VI __attribute__((vector_size(64)));
#define RV(x,k) ((V)_mm512_ror_epi32((__m512i)(x),k))
#define GV(a,b,c,d,x,y) do{ a=a+b+(x); d=RV(d^a,16); c=c+d; b=RV(b^c,12); a=a+b+(y); d=RV(d^a,8); c=c+d; b=RV(b^c,7);}while(0)
/* lower-bound term: 0 if k mod 2^31 = 0 or ctz(k) >= 16, else 61 - 2 ctz(k) = 2 lzcnt(lowbit) - 1 */
static inline VI lbt(V k){
  V low=k&0x7fffffffu; V iso=low&(0u-low);
  VI lz=(VI)_mm512_lzcnt_epi32((__m512i)iso);
  VI t=2*lz-1;
  return ((lz>15)&(lz<32))&t;
}
static inline VI vmin(VI a, VI b){ return (VI)_mm512_min_epi32((__m512i)a,(__m512i)b); }
int main(int argc,char**argv){
  int rounds=atoi(argv[1]); uint64_t start=strtoull(argv[2],0,0), count=strtoull(argv[3],0,0); uint32_t seed=strtoul(argv[4],0,0);
  TX=atoi(argv[5]); if((1<<(32-TX))!=NX){fprintf(stderr,"compile with -DNXC=%d\n",1<<(32-TX));return 1;}
  if(argc>6) best=atoi(argv[6]);  /* optional starting bound (no line is printed for totals >= it) */
  const int n=NX;
  int pen[512]; for(int o=0;o<n;o++) pen[o]=(rounds-1)*cst((uint32_t)o<<TX);
  const V lane={0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15};
  const V Z={0};
  for(uint64_t i=start;i<start+count;i+=16){
    V m[16]; for(int k=0;k<16;k++) m[k]=Z;
    m[0]=(uint32_t)i+lane; m[1]=Z+(uint32_t)(i>>32); m[2]=Z+seed;
    V v[16];
    for(int k=0;k<8;k++) v[k]=Z+IV[k];
    for(int k=0;k<4;k++) v[8+k]=Z+IV[k];
    v[12]=Z; v[13]=Z; v[14]=Z+64u; v[15]=Z+1u;
    for(int r=0;r<rounds;r++){
      GV(v[0],v[4],v[8],v[12],m[0],m[1]); GV(v[1],v[5],v[9],v[13],m[2],m[3]);
      GV(v[2],v[6],v[10],v[14],m[4],m[5]); GV(v[3],v[7],v[11],v[15],m[6],m[7]);
      GV(v[0],v[5],v[10],v[15],m[8],m[9]); GV(v[1],v[6],v[11],v[12],m[10],m[11]);
      GV(v[2],v[7],v[8],v[13],m[12],m[13]); GV(v[3],v[4],v[9],v[14],m[14],m[15]);
      if(r+1<rounds){ V t[16]; for(int k=0;k<16;k++) t[k]=m[PERM[k]]; for(int k=0;k<16;k++) m[k]=t[k]; }
    }
    V cv[8]; for(int k=0;k<8;k++) cv[k]=v[k]^v[k+8];
    V Ya[4][NX], Yb[4][NX]; VI Cc[4][NX];
    for(int c=0;c<4;c++) for(int o=0;o<n;o++){
      V a=cv[c],b=cv[4+c],cc=Z+IV[c],d=Z+(uint32_t)(c==2?64:(c==3?10:0));
      V x=Z+((uint32_t)o<<TX);
      GV(a,b,cc,d,x,Z);
      Ya[c][o]=a; Yb[c][o]=b; VI t=lbt(cc); Cc[c][o]=t+pen[o];
    }
    VI tot=(VI){0}+(1<<30);
    if(n==2){
      VI Ac[4][2][2];
      for(int c=0;c<4;c++) for(int o=0;o<2;o++) for(int p=0;p<2;p++) Ac[c][o][p]=lbt(Ya[c][o]+Yb[(c+1)&3][p]);
      for(int o0=0;o0<2;o0++) for(int o1=0;o1<2;o1++){ VI s1=Cc[0][o0]+Ac[0][o0][o1]+Cc[1][o1];
        for(int o2=0;o2<2;o2++){ VI s2=s1+Ac[1][o1][o2]+Cc[2][o2];
          for(int o3=0;o3<2;o3++) tot=vmin(tot,s2+Ac[2][o2][o3]+Cc[3][o3]+Ac[3][o3][o0]); } }
    } else {
      VI Ac[4][NX][NX];
      VI lb=(VI){0};
      for(int c=0;c<4;c++){ VI mc=Cc[c][0], ma=(VI){0}+(1<<30); for(int o=1;o<n;o++) mc=vmin(mc,Cc[c][o]);
        for(int o=0;o<n;o++) for(int p=0;p<n;p++){ Ac[c][o][p]=lbt(Ya[c][o]+Yb[(c+1)&3][p]); ma=vmin(ma,Ac[c][o][p]); }
        lb+=mc+ma; }
      if(!_mm512_cmplt_epi32_mask((__m512i)lb,_mm512_set1_epi32(best))) goto next;
      for(int o0=0;o0<n;o0++){
        VI f1[NX],f2[NX];
        for(int o1=0;o1<n;o1++) f1[o1]=Cc[0][o0]+Ac[0][o0][o1]+Cc[1][o1];
        for(int o2=0;o2<n;o2++){ VI b=f1[0]+Ac[1][0][o2]; for(int o1=1;o1<n;o1++) b=vmin(b,f1[o1]+Ac[1][o1][o2]); f2[o2]=b+Cc[2][o2]; }
        for(int o3=0;o3<n;o3++){ VI b=f2[0]+Ac[2][0][o3]; for(int o2=1;o2<n;o2++) b=vmin(b,f2[o2]+Ac[2][o2][o3]);
          tot=vmin(tot,b+Cc[3][o3]+Ac[3][o3][o0]); }
      }
    }
    __mmask16 hit=_mm512_cmplt_epi32_mask((__m512i)tot,_mm512_set1_epi32(best));
    if(hit){ for(int l=0;l<16;l++) scalar(i+l,rounds,seed); }
    next:
    if(((i-start)&((1ull<<32)-1))==0 && i>start){ fprintf(stderr,"progress %llu best %d\n",(unsigned long long)(i-start),best); }
  }
  printf("done r=%d start=%llu count=%llu seed=%u tx=%d best=%d\n",rounds,(unsigned long long)start,(unsigned long long)count,seed,TX,best);
  return 0;
}
```



