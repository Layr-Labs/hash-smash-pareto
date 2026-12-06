# BLAKE3 r5: a 64-lane bit-sliced distinguished-point collision search with a gate ledger

## 0. Summary

This entry finds a collision of the complete 5-round BLAKE3 digest (`blake3-r5-prefix-v1`) between two distinct 128-byte messages P || K || x and P || K || y. It is a single attempt of a parallel collision search (van Oorschot and Wiener) on the walk g(x) = f(x) XOR q, evaluated 256 points at a time by a generated bit-sliced straight line of 30,280 gates (XOR, AND and OR of 256-bit words). Distinguished points (DPs) are recorded in a quotient-filter table that fits, with the code, the counters and the register file, in 2^20 bytes. A key match is resolved by a two-lane recovery that evaluates g with the same gate records, executed at width 1 on one lane at a time (pass 1 lane by lane); its cap covers every possible trail length, so every genuine key match yields a pair. The claim is conditional on one declared model premise, H1 (Section 9), and the success probability is at least 0.39 (Section 5, Appendix A).

Every executed operation is charged in the gate ledger `gate-ledger.json`. Each category cites one line of Section 6 that states the count and the cap, and Sections 3, 4, 7 and 8 justify those lines. The engine bound is B_total = 10268915334905994661083259473901332441036145 gates. With D = 34,676 (the canonical complete-hash denominator of blake3-r5), that gives time_log2 = 127.799542015964 canonical complete-hash equivalents. The memory is 1,048,570 bytes (memory_log2_bytes = 20).

This is a consolidated, self-contained description. It is a revision of this account's earlier five-round entry 5bc9b398-f148-45fd-a59a-c442a9f01786 (the 256-lane version), which it supersedes, and is re-accounted for the gate-ledger policy. It is the five-round instance of the design of this account's seven-round entries (0752bd05 and its gate-ledger revisions): the same program and proof structure with the five-round P, K and step. The main change against the 256-lane version 5bc9b398 is running the bit-sliced search at L = 64 lanes with native 64-bit plane words (charged at `integer_caps_by_width` width 64 = 64) instead of 256; the smaller 6,280-byte register file leaves room for a larger distinguished-point table (143,572 slots against 139,990), which lowers B and the gate bound. The design against add40ef9 is otherwise the following.
- The main loop runs exactly B batches. The loop counter is a one-hot word shifted once per batch (fixed shifts, cap 0). Its top bit marks the end of each block of 256 batches, and a blocks-left register and a slices-left counter place the slice checks exactly, so no late limit exists. One branch per batch tests the stage-1 register and the block end together.
- A batch with stage-1 hits is tested for DPs bit-sliced, on all 64 lanes at once; only DP lanes are extracted.
- The stage-1 filter is a single guarded level.
- Each table slot holds the whole 18-bit trail number, so a key match names exactly one stored trail.
- Recovery evaluates g on two lanes by the narrow code: the step's gate records executed as width-1 operations (`integer_caps_by_width` 1, cap 1 per gate), so a lane-step costs 30,280 gates instead of a 59,115-gate compression call, and a pass-1 lane-step has one loop branch, the one-hot block counter of the main loop doing the step countdown. Its cap c_r = c + S + 3,000 is at least every trail length, and its pass-1 DP test has a program-enforced budget.
- The table holds 143,571 keys (5bc9b398, the 256-lane version: 139,989, with a 24,832-byte register file), and the DP threshold is Tp = 2,048 (5bc9b398: 2,048); Tp and B are selected by SEL (Section 8.3).
The first block P and the prefix K come from this account's extension of mpjunior92's scan (c444331d) to [0, 48 * 2^40); the step, the search and the success analysis are those of 64f3385f with the parameters re-derived.

## 1. Target and relation

Target `blake3-r5-prefix-v1` is the benchmark's BLAKE3 profile at 5 rounds: the first 5 rounds in every chunk, parent and root compression. The two colliding messages are 128 bytes, M(x) = P || K || x, where:
- P is block 1, the 16 little-endian 32-bit words (P_INDEX mod 2^32, floor(P_INDEX / 2^32), 1005, 0, ..., 0) with P_INDEX = 25645971293181;
- K is the first 32 bytes of block 2, the words m0..m7 = (3 * 2^30, 0, 2^30, 2^31, 3 * 2^30, 0, 2^30, 2^31);
- x is a 256-bit integer, the words m8..m15 of block 2, little endian.
A 128-byte message is one chunk of two 64-byte blocks, so the tree has a single chunk whose last compression is the root.
- Block 1 is compressed with chaining value IV, counter 0, block length 64, flags CHUNK_START = 1, 5 rounds. Its chaining value is CV = 5C15784D 104AD327 8F09C0E7 FC0CE984 CA0B4D52 2ABAC1AF 9BA1185F 7AAF7A70.
- Block 2 is compressed with chaining value CV, counter 0, block length 64, flags CHUNK_END | ROOT = 10, 5 rounds with the message permutation between rounds. The digest is the 8 words v[i] XOR v[i+8], i < 8, little endian.
This is `verifier/blake3.py:blake3(M(x), 5)`. Write f(x) for the digest read as a 256-bit little-endian integer.

The walk is on g(x) = f(x) XOR q, where q is the fixed 256-bit mask (weight 130) of the stored polarities of the 256 output planes of the circuit of Section 3: q = 49827ac1502e43bbf69db3b0aecc13b136be8eb5d700bed74631101ee3ba53da (hex, most significant byte first). g(x) = g(y) if and only if f(x) = f(y). The search outputs x != y with g(x) = g(y), so M(x) != M(y) are two distinct 128-byte messages with equal complete digests.

Block 1 is the same bytes in every message the search hashes, so its compression is the same constant in every hash. The attempt computes it once, in its setup (Section 4.1), and charges that compression in the `compressions` category (Section 6). Every evaluation of g in the main loop is the compression of block 2 computed by the circuit of Section 3, and its gates are charged in categories. Every evaluation in the recovery is the same circuit executed at width 1 on one lane (the narrow code, Section 4.6), and its gates are charged in categories too.

The program `experiments/b3gl.py` uses the Python standard library only. Its `--selftest` compares the bit-sliced step with the scalar compression and XOR q on 4,096 lanes, and on 4,096 lanes chained for 7 steps. It also:
- executes the register-allocated code on a register file;
- checks the recovery's narrow step (the step records at width 1, on one and on two lanes) against the scalar compression and XOR q;
- checks the transpose and the table against a dictionary;
- checks the recovery with two checkpoint spacings;
- runs the search at width 18.
The selftest passes ("selftest True").

## 2. Machine and code conventions

Gate-ledger cost model: every executed operation is charged at the gate cap of the operation it is (`hashsmash-operation-gate-caps-v7`). The lane-plane operations of the search are 64-bit bit-sliced word operations on the L = 64 lanes, charged at `integer_caps_by_width` width 64: XOR, AND and OR at 64. The control operations act on 256-bit words (the one-hot block counter, and the blocks-left and passing-budget counters), charged at `old_word_ram_primitive_caps`: add and subtract mod 2^256 at 1,274; equal at 511; conditional branch at 1,532; fixed shift at 0. Aggregates of several old primitives are priced at the neutral cap K = 6,375, the largest old-primitive cap, valid for any covered primitive. The preprocessing programs are C programs on 32- and 64-bit integers; every C operation they execute is priced at `integer_caps_by_width` 256 `signed_divide` = 790,259, the largest integer cap, which is at least the cap of every integer, comparison, branch, load and store operation of any width up to 256. Narrow gates: the recovery executes the step's gate records as width-1 operations, an XOR, AND or OR of two 1-bit values held in registers (bit 0, the other bits zero) that writes its 1-bit result into bit 0 of the destination register and clears the other 255 bits, each charged at `integer_caps_by_width` 1 (`xor`, `and`, `or` = 1). Compressions: the setup's compression of P (chaining value IV, flags 1) is a complete 5-round BLAKE3 compression with an arbitrary chaining value, block, counter, length and flags. It is charged at `hash_caps` `blake3-compression` = 59,115 gates, whose definition is the 7-round function with every input variable (all 16 output words). A 5-round compression is priced at that cap from above: the organizer's own construction of the cap (`scripts/reference_library_hash_gate_caps_v1.py`, `blake3_compression_circuit`, every input variable) with its round loop `range(7)` replaced by `range(5)` has 42,283 live gates (8,416 per round plus 203; 59,115 at 7 rounds), below 59,115, and it computes the 5-round compression for an arbitrary chaining value, block, counter, length and flags. The recovery calls no compression. The ledger counts no literal target compressions: H = 0.

Machine convention (H3, supporting, inherited from 7f3e749d-2c1e-4555-8c34-5e4ac9011927). The entry uses a load/store machine with 64-bit lane-plane words and 256-bit control words, 256-bit immediates and R = 776 registers (773 64-bit plane registers and 3 256-bit control registers: the one-hot block counter and the blocks-left and passing-budget counters), and a conditional branch tests one register for zero.
- The register file is memory: it is counted, 6,280 bytes, and is addressable by loads and stores.
- Moves, loads and stores are old primitives of cap 0 and are not charged in the hot categories, which execute none. Where they occur in an aggregate, they are inside its K-priced count.
- The main loop executes no memory load, store or move; its only immediate load is h = 1 at a block end (`block_reload`, cap 0), and the slices-left load and store at a segment end are in `segments` (K). The generated straight line needs 773 registers, and output plane j is written into the register of input plane j. The other three registers are the one-hot register h, the blocks-left register and the passing-budget counter.
Code is memory. A gate of the step or of the stage-1 test is one 4-byte record: a 2-bit opcode and three 10-bit register numbers. A narrow record (recovery) is 5 bytes: an 8-bit opcode (width-1 XOR, AND or OR) and three 10-bit register numbers. Every other instruction is charged 9 bytes, and at most 64 of them carry a 256-bit immediate at 37 bytes.

## 3. The step circuit (30,280 gates)

Representation. A 32-bit word is 32 planes, and plane j is a 256-bit word whose bit l is bit j of the word of lane l. A rotation renames planes (no operation). XOR of two words is 32 gates. Constants are folded at build time: CV, the IV words, K, the length 64 and the flag word 10. A signal is a pair (node, polarity): the register holds the node's value, and the true plane is that value XOR polarity, so complements are free.

Two-addend sums are a ripple of pivot full adders (6ae36351). Of three variable inputs, two have equal polarity; with the third as the pivot p and the two equal ones x and y:
- u = x XOR p;
- sum = u XOR y;
- carry = (u AND (y XOR p)) XOR p.
That is 5 gates. With one constant input the sum is x XOR y XOR k, and the carry is x AND y (k = 0) or x OR y (k = 1). With two constants the plane passes through.

Three-addend sums. Where the three words of a + b + m are all variable, they are added in one ripple whose carry between columns is a pair of planes (u, U) standing for U ? 1 : 2u (10ce9f59 and 1b7bd746). Bit 0 is a pivot full adder. Bits 1 to 30 each use one of three column forms (two templates and a synthesised form-2 table for four polarity contexts). The generator tries the six addend orders with the three forms as dry trials and keeps the cheapest. Bit 31 is 3 gates. When a K word is constant, the sum is two two-addend ripples.

Adding a constant k to a variable word costs 61 - 2 ctz(k) gates, and 0 when k mod 2^31 = 0: nothing below the lowest set bit, 2 gates per bit up to bit 30, and 1 at bit 31. The column calls of round 0 have constant inputs and constant messages (K), so their outputs are constants. Diagonal call j = 4..7 of round 0 adds two constants: k1 = a + b to the variable message word, and c to the variable d. The network therefore has exactly 29,944 + T + 4 * sum_j cst(K_j) gates, where T is the sum of the eight constant costs. For this P and K (`round0_constants`):

| diagonal call | k1 = a + b | ctz | gates | c | ctz | gates |
| --- | --- | --- | --- | --- | --- | --- |
| 4 | 0x41600000 | 21 | 19 | 0x4E0DC348 | 3 | 55 |
| 5 | 0x85B1A780 | 7 | 47 | 0xB67B890A | 1 | 59 |
| 6 | 0x7E400000 | 22 | 17 | 0x1770AD80 | 7 | 47 |
| 7 | 0x9F380000 | 19 | 23 | 0x7227B4D0 | 4 | 53 |

T = 320 and the prefix price is 16 = 4 * sum_j cst(K_j) (cst(2^30) = cst(3 * 2^30) = 1), so the step has 29,944 + 336 = 30,280 gates. `python3 b3gl.py --scan-check` verifies gates = 29,944 + objective on the generator itself, for P and K and for three random candidates.

The generated line (`--ledger`, `--selftest`) has 30,280 gates = 24,828 XOR + 2,280 AND + 3,172 OR. No two gates are equal, every gate is used, and the generator reports 0 shared and 0 dead gates. Register allocation uses 773 registers with no moves. The 256 output planes are stored as produced and are the input planes of the next batch, so the walk is x -> g(x) = f(x) XOR q with no complement operation.

## 4. The search (program `experiments/b3gl.py`, functions `search`, `stage1`, `recover`)

### 4.1 Parameters and setup

- Width and DP rule. N = 2^256 with 64 lanes. A point x is a DP when its low 24 bits are all ones and F = (x >> 24) mod 2^98 is below Tp = 2,048. The density is theta = 2,048 / 2^122, and L = 1 / theta.
- Key. The key of a DP is the 35 bits of x at positions 122..156, followed by the 11 low bits of F: 46 bits in all. F < 2,048 <= 2^11, so the key determines F.
- Constants (`plan(256)`, printed by `python3 b3gl.py --ledger`):
  - B = 5290645787782000000000000000000000000 batches, so Q = 256 B = 338601330418048000000000000000000000000 evaluations;
  - c = ceil(kappa L) = 46730671726813448656774466962980864, the cut age, with kappa = 18;
  - c_r = c + S + 3,000 = 46730671726813448657055941939694520 = M, the recovery cap. It is at least every trail length: a trail of age >= c is cut at the next slice check, at most S batches later (4.5);
  - S = 2^48 batches per slice;
  - pmax = ceil((1 + 2^-10) B P12) + 64 = 82113907648061647686356648069152604, with P12 = 1 - (1 - 2^-12)^64;
  - e2max = ceil((1 + 2^-10) Q / 2^24) + 64 = 20201921211468242108821868896549;
  - table capacity tmax = 143,571 keys in 143,572 slots;
  - CMAX = 1 cut trail;
  - KCHK = 11,099 checkpoint intervals of D = 256 * ceil(c_r / (256 * 11,099)) = 4210349736626132863956747629568 steps (a multiple of 256).
  All of these are fixed immediates of the program: the attempt derives none of them at run time. Tp and B are the output of the parameter selection SEL (Section 8.3, Appendix D), which is charged as preprocessing; SEL also computes tmax and KCHK by the formulas of Section 7 and every constant above in exact multiword integers. kappa, Tp and B are selected together by SEL; S = 2^48, the 3,000 margin, the 2^-10 slack, CMAX = 1 and the slot layout are design literals; no computation selects them. Appendix A certifies the probability bound at the selected B; that check selects nothing.
- Setup. Draw one fresh uniform 256-bit word r. Compress P once (block 1, chaining value IV, flags 1) to obtain CV, and write it into the generator's constant table. Run the generator (Section 8.2), which writes the 30,280 gate records of the step and the 23 stage-1 AND records; the handler, setup and recovery code is a fixed image (no run-time assembly). Clear the table region (897,325 bytes, 27,342 words), the trail-number and birth arrays (160 words) and the 128 counter bytes, at most 3 operations per word (store, pointer step, branch): below 80,000 operations. Load the counters:
  - the passing-budget counter with pmax + 1;
  - the stage-1 hit counter with e2max;
  - the cut counter with CMAX + 1;
  - the slices-left counter with ceil(B / S) - 1;
  - the one-hot register h with 1, and the blocks-left register with (B mod S) / 256 - 1 (B mod S = 251,746,387,492,864 is nonzero and a multiple of 256, because B is a multiple of 10^24 and so of 2^24).
  Trail t starts at r + t mod 2^256, and trails 0..255 are inserted into lanes 0..255.

### 4.2 The main loop (exactly B batches)

One batch is the following sequence.
- (a) The 30,280 gates of the step.
- (b) Stage 1: the AND of the 12 lowest planes, 11 ANDs into a register A. If A is zero, no lane has those 12 bits all ones.
- (c) Loop test: z = h >> 255 (a fixed shift), h = h shifted left by 1 (a fixed shift; the bit shifted out of bit 255 is dropped), A' = A OR z, and branch back to (a) if A' = 0. A, z and A' are three distinct registers among the 773 - 256 registers of the straight line other than the 256 plane registers; those are written before they are read in every step, so they are free between steps, and A and z survive to (d) - (f). The one-hot register h holds 2^k before the k-th batch (k = 0, ..., 255) of a block of 256 batches, so z = 1 exactly in the block's last batch, and h = 2^(k+1) mod 2^256 after the shift.
- (d) Handler entry (A' != 0, so A != 0 or z = 1): branch on A, to (f) if A = 0.
- (e) Passing batch (A != 0): decrement the passing-budget counter and branch on zero. Reaching zero halts the run, so the (pmax + 1)-th passing batch halts. Then AND the other 12 of the 24 low planes into A (12 ANDs) and branch on zero. If the result is nonzero, it is the hit mask, and the hit-batch handler (4.3) runs once.
- (f) Branch back to (a) if z = 0. Otherwise the block ends: h = 1 (load-immediate), then a branch to the segment end if the blocks-left register is zero; otherwise it is decremented and the loop jumps back to (a).
Blocks and segments. A segment of S = 2^48 batches is 2^40 blocks. The first segment has B mod S batches, (B mod S) / 256 blocks. At the segment end the slices-left counter (a counter word in memory) is loaded and tested: if it is zero, the loop exits after exactly B batches (failure). Otherwise the slice check (4.5) runs, the counter is decremented and stored, the blocks-left register is reloaded with 2^40 - 1, and the loop continues. So the slice checks run after batches B mod S + i S, i = 0, 1, ..., and the loop executes exactly B batches on every path that does not halt earlier. There are exactly NBLK = B / 256 blocks. A DP is never missed: its 24 low bits are all ones, so A != 0 in its batch, the handler is entered, its lane is in the hit mask, and the DP test of 4.3 selects it.
Per batch: 30,280 gates + 11 ANDs + 2 fixed shifts + 1 OR + 1 branch. The handler is entered at most pmax + 1 + NBLK times (at most pmax + 1 passing batches and NBLK block ends), each time with the branch on A, and with the branch on z unless the run halts at the guard. Per passing batch, in addition: 1 decrement, 1 or 2 branches and 12 ANDs. Per block end, in addition: 1 load-immediate, the branch on the blocks-left register, and at most 1 decrement and 1 jump.

### 4.3 Hit-batch handler (at most e2max + 1 runs, charged 600 operations each)

The handler runs once per batch with a nonzero hit mask H (the lanes whose 24 low bits are all ones):
- the number of hit lanes, popcount(H), by 8 halving levels of at most 4 operations (shift, AND, AND, add) and 2 more: 34 operations;
- the stage-1 hit counter (in memory, loaded with e2max at setup): load, subtract popcount(H), take its top bit (fixed shift by 255), branch on it, store: 5 operations. The top bit is 1 exactly when more than e2max hit lanes have been counted in all, and then the run halts. So the run halts when, and only when, the count of stage-1 hit lanes exceeds e2max, and every run of this handler but the halting one counts at least one new hit lane: at most e2max + 1 runs;
- the DP test of all 64 lanes at once (the program's `dp_mask`). A hit lane is a DP exactly when its window F = bits 24 .. 121 is below Tp; since Tp <= 2^fb with fb = 11, that is when the window bits 35 .. 121 are all zero and the 11 low window bits 24 .. 34 are below Tp. O = the OR of the 87 planes 35 .. 121, a loop of 5 operations per plane (load the plane's register by address, OR, address step, compare with the end, branch): 435 operations, after 7 operations of initialisation (O, lt, eq, the loop pointer and its end, entry and exit). The 11 low planes are compared with the constant Tp from the most significant bit, bit-sliced: with lt = 0 and eq = all ones, a bit of Tp that is 1 sets lt = lt OR (eq AND NOT x) and eq = eq AND x (4 operations), and a bit that is 0 sets eq = eq AND NOT x (2): at most 4 fb = 44 operations, and none when Tp = 2^fb (then lt = all ones). Then M = H AND lt AND NOT O and a branch on M: 4 operations.
Total at most 34 + 5 + 7 + 435 + 44 + 4 = 529 operations. It is charged 600, all at K. Each set lane of M is a DP and runs the finished-trail handler (4.4).

### 4.4 Finished trails and the table (at most tmax + 1 runs)

A DP ends its trail. The handler takes the lowest set lane of M (isolate M AND (0 - M) and clear it with M AND (M - 1), 4 operations), finds its lane number l by 8 halving steps of at most 4 operations (32), and extracts the 256-bit point of lane l: for each of the 256 planes, load its register by address, shift right by l, AND 1, shift left by the plane number, OR into the accumulator (5), and the loop's address step, compare and branch (3), 2,048 operations; the mask loop's test and branch back take 2 more. The key formation takes 7 operations (shift, mask, shift, mask, OR, and the quotient/remainder split), then the table lookup runs.
- On a match, recovery (4.6) runs with the new trail t1 and the stored trail number t0.
- Otherwise, if the table holds tmax keys the run halts (table full). If not, the handler stores the 18-bit trail number under the key and starts trail t' = next in that lane. That takes the new start r + t' (1 operation), the insertion of its 256 bits into lane l, and the bookkeeping. The insertion costs 2,560 operations: for each plane, load, AND with the complement of the lane bit, shift right by the plane number, AND 1, shift left by l, OR, store (7), and the loop step (3). The bookkeeping covers the trail number and the birth batch, below 200 operations. The birth is the absolute batch number, the batches done including the current one: (B - 256) - S * slices_left - 256 * blocks_left + log2(h) mod 2^256, where h = 2^(k+1) mod 2^256 after the shift of (c) and log2(0) is read as 256. It takes below 50 operations: the slices-left load, a zero test of h, the bit index of h by 8 halving steps of at most 4 operations, 2 fixed shifts and 3 additions or subtractions (B - 256 an immediate).
The total, besides the table walk and the batch number, is below 2,086 + 2,800 = 4,886. It is charged 6,000 + 50.

The table is a quotient filter (Bender et al., VLDB 2012) of S_T = tmax + 1 = 143,572 slots of 50 bits, packed with slot i at bit 50 i. The 46-bit key splits into the quotient (its top 17 bits, 17 = floor(log2 S_T)), which is the home slot, and a 29-bit remainder. A slot holds:
- the remainder;
- the whole 18-bit trail number;
- three bits (occupied, continuation, shifted).
Trail numbers stay below 256 + 143,571 + 1 < 2^18. The table routines are listed operation by operation in Appendix C: the slot addressing across word boundaries, the extraction, the masking and merge of the stores, the cyclic index steps that keep every index in [0, S_T), and the loops of the lookup and the insertion (the algorithm of the program's class `QF`). A lookup walks back to the start of the cluster, over the runs to the key's run, and along that run; an insertion moves at most S_T entries one slot right. Appendix C bounds one lookup by 151 S_T + 200 operations and one insertion by 73 S_T + 130 (calls and returns included), so one finished trail costs at most 224 S_T + 330 table operations; the ledger charges 400 S_T, and the 330 are inside the 6,050 above. At most tmax keys are stored, so a slot is always empty and every walk ends. Equal stored keys return the stored trail number exactly (class `QF`, checked against a dictionary by the selftest).

### 4.5 Slice checks and cuts

At each segment end (4.2), at most ceil(B / S) times, the program does the following.
- It loads the slices-left counter and branches on zero (the exit of 4.2), and computes the absolute batch number b = B - S * slices_left (a fixed shift and a subtraction; at most 50 operations are charged for it).
- It decrements and stores the slices-left counter, reloads the blocks-left register with 2^40 - 1 and jumps back (4 operations; 6 with the load and branch).
- For each lane: load its birth, subtract it from b (births are at most b, so the age b - birth does not wrap), compare the age with c (unsigned order), branch, step the pointer, compare it with the end and branch for the loop (7 operations each, 1,792 in all).
This costs below 1,900 and is charged 3,000 + 6 + 50 per segment.
A lane whose trail has age >= c is cut. The cut counter is decremented and tested, and the second cut halts the run. The trail number is kept in a control register (`cutset`, with at most CMAX = 1 element) and a new trail is inserted as in 4.4. This costs below 3,000 and is charged 6,000 + 50. At most CMAX + 1 = 2 cut events run.

### 4.6 Recovery (one run per attempt)

Recovery is called with the new trail t1, whose DP was just found, and the stored trail t0 with the same key. The 18-bit stored number is the whole trail number, so there is exactly one candidate. Lane 0 follows t1 and lane 1 follows t0, from the starts r + t1 and r + t0.

The narrow code. At recovery entry the program reads t0 from its slot and computes the two starts. A generation loop then reads each of the 30,280 step records and writes its narrow record (Section 2: the same three register numbers, with the width-1 opcode of the same operation) into the dead table region, twice: the loop copy, followed by the pass-1 loop tail (23 width-1 AND records, 2 fixed shifts, 1 width-1 OR record, the branch back to the copy's first record and an unconditional jump to the handler entry, which is fixed recovery code), and the subroutine copy, followed by a return. The narrow code is therefore the circuit of Section 3 with each gate executed as a width-1 operation, at `integer_caps_by_width` 1 (cap 1). Run on registers holding the 256 bits of a point a (input plane j in the register of plane j, as in the main loop, each register holding 0 or 1), it leaves the 256 bits of g(a) in the same registers: the stored polarities of the outputs are g's bits, so no XOR with q is needed. The narrow step computes exactly g on that lane, because each lane of the bit-sliced main loop is the same circuit on that lane's bits (`--selftest` checks the narrow step against the scalar compression of block 2 XOR q). The narrow code reads and writes registers only: it executes no load or store.

Packs and unpacks. The same generation loop writes two straight lines of 9-byte instructions on fixed registers and immediate shift amounts, each ending in a return: the pack line, which forms one 256-bit word from the 256 bit registers by 255 fixed shifts and 255 ORs (or256), and the unpack line, which writes bit j of a word into the register of plane j by 256 fixed shifts and 256 ANDs with the immediate 1 (and256). The generation is at most 100 operations per narrow record or line instruction (K), 2 * 30,280 + 24 + 4 + 1 + 1,022 + 2 of them (the narrow records of the two copies, the loop tail of 24 width-1 records (23 ANDs and the OR) and 4 instructions (2 shifts, the branch and the jump), the subroutine return, the 1,022 line instructions and the 2 line returns): a read of a 4-byte step record from its word, the opcode map, and the masked read-modify-write of a 5-byte record that may straddle two 32-byte words, with the pointer updates and the loop branch. Each call and return of a line or of the subroutine copy is charged 4 operations (K). There are at most PACKS = 2 * (KCHK + 1) + e2max + 15 + 2 * NB = 20201921211468242108821868918968 packs (one per lane and checkpoint, one per prefilter pass, one per probe end, 2 walk ends per level of the final bisection) and UNPACKS = 2 + 15 + 2 * NB = 221 unpacks (the 2 starts, the 15 probe starts, 2 walk starts per level of the final bisection), where NB = bitlen(D) = 102 bounds the levels of the final bisection.

Pass 1 runs lane 0, then lane 1. A lane's walk unpacks its start into the registers, sets h = 1, loads the block countdown with D / 256 and the outer countdown with KCHK, and sets the checkpoint pointer (inside its start checkpoint's 30 operations); it is KCHK = 11,099 outer iterations of D inner steps, K D = 46730671726813448657055941940575232 >= c_r steps at most. The lane's bits stay in the registers for the whole walk.
- Each pass-1 lane-step runs the loop copy once, inline with no call: the narrow code (30,280 width-1 gates: 24,828 XOR, 2,280 AND, 3,172 OR), then 23 width-1 ANDs of the 24 low output bits into A (A = 1 exactly when they are all ones: the 24-ones prefilter), z = h >> 255 and h = h shifted left by 1 (two fixed shifts of the one-hot register h; the bit shifted out of bit 255 is dropped), A' = A OR z (a width-1 OR), and a branch back to the copy's first record if A' = 0; otherwise execution falls through to the tail's jump to the handler entry. Per lane-step: 1 narrow run, 23 width-1 ANDs, 1 width-1 OR, 2 fixed shifts, 1 branch. As in the main loop (4.2), h holds 2^k before the k-th step (k = 0, ..., 255) of a block of 256 steps, so z = 1 exactly at a block's last step; A, z and A' are registers of the straight line other than the 256 plane registers, free between steps.
- Handler entry (A' != 0, so A = 1 or z = 1): the tail's jump to the handler, then a branch on A, to the block end if A = 0. If A = 1, the prefilter pass runs; if the lane is not finished, a branch on z follows, back to the copy's first record if z = 0 and to the block end otherwise. Each entry executes the jump and at most 2 branches (3, all charged as branches). The entries are at most e2max + 1 with A = 1 (the (e2max + 1)-th halts the run) and the block ends, at most BLK = 2 K D / 256 = 365,083,372,865,730,067,633,249,546,421,500 on the two lanes.
- At a block end: h = 1 (load-immediate, charged at K), the decrement of the block countdown (a spare register, loaded with D / 256 at the start of each outer iteration), a branch on zero to the end of the outer iteration, and otherwise a jump back to the copy's first record: per block end 1 decrement and 2 branches besides the load-immediate. So the inner loop of an outer iteration is exactly D = 256 * (D / 256) steps.
- A prefilter pass on the lane (a nonzero AND; it ends with a jump back into the loop) decrements the prefilter-pass counter, loaded with e2max + 1 once for both lanes, and branches on zero, which halts the run. It calls the pack line and runs the window test F < Tp on the packed word. If the point is a DP, the lane is finished: its DP and the triple (outer countdown, block countdown, position of the bit of h) are stored and the walk ends. The position is 256 if h = 0 (a DP at a block's last step, after h was shifted out; a zero test and a branch), and is otherwise found by 8 halving tests on h (an AND with a fixed mask, a branch, an add of the half-width to the position: 3 operations each). The length, (KCHK - outer) * D + 256 * (D / 256 - block) + position, is computed from the triple once per lane after pass 1, inside the fixed 8,000: the product by D is a shift-and-add over the at most 14 bits of KCHK - outer (at most 3 operations per bit), at most 150 operations per lane. This is at most 80 operations per pass (K) besides its pack.
- After each outer iteration that ends unfinished, or ends with a DP at its last step, the lane is packed and stored as a checkpoint (the checkpoint pointer loaded, 1 store, the pointer incremented and stored back), the block countdown is reloaded with D / 256, h = 1, and the outer countdown is loaded, decremented, stored and tested: at most 30 operations (K) besides the pack. Each lane has at most KCHK + 1 checkpoints, including its start.
- If lane 0 is not finished after K D steps, the run halts (recovery length). If lane 1 is not finished or its DP differs from lane 0's (a key false match), the run halts with no pair.
The recovery-length halt never fires: both trails are finished, so their lengths are at most c + S <= c_r <= K D. The prefilter-pass counter never reaches zero on a run: the points of t1 and t0 up to their DPs are exactly points those trails produced in the main loop, and each such point with 24 low ones was a stage-1 hit lane there, counted by the hit counter of 4.3, of which there are at most e2max on a run that does not halt.

Pass 2 runs once. Let A be the longer trail, d = l1 - l2 (subtract), and qd, rd its quotient and remainder by D (14-step binary long division, below 140 operations). The predicate is P(j): A_(j+d) = B_j.
- One probe of index i loads checkpoint i + qd of A, unpacks it, walks it rd < D single-lane steps, packs it and compares it with checkpoint i of B.
- The run makes at most 15 probes: P(0), then a bisection over lo = 0, hi = floor(l2 / D) + 1 <= KCHK + 1 = 11,100 < 2^14, which needs at most 14 probes.
- A single-lane step calls the subroutine copy once (call and return, 4 operations, K), then decrements the countdown and branches.
- The final bisection from A_(lo D + d), B_(lo D). Let x = A_(lo D + d), y = B_(lo D) (packed words, x != y by the bisection over checkpoints) and L = min(hi D, l2) - lo D <= D. The predicate Q(s): g^s(x) = g^s(y) is false at s = 0 and true at s = L (at hi D <= l2 by the checkpoint bisection, and at l2 because A_(l2 + d) and B_(l2) are the two trails' DPs, which are equal), and it stays true once true. With slo = 0 and shi = L, while shi - slo > 1: m = floor((shi - slo) / 2); x' = g^m(x) and y' = g^m(y) by two single-lane walks (each: an unpack, m single-lane steps, a pack); if x' = y' then shi = slo + m, else slo = slo + m, x = x', y = y'. The length shi - slo goes from n to at most ceil(n / 2), so there are at most bitlen(L) <= NB levels, and the walks take at most 2 * (L - 1) <= 2 D single-lane steps in all (each level shrinks shi - slo by at least m, so the m of all levels sum to at most L - 1). At the end shi = slo + 1, x != y (Q(slo) is false) and g(x) = g(y) (Q(slo + 1) is true), so the run outputs the pair (P || K || x, P || K || y), already packed. Each level besides its walks, unpacks and packs (m, the comparison x' = y' by an equal256, the branch and the update) is at most 100 operations (K). No stash is used.
- Each probe besides its walk, its unpack and its pack (midpoint, two checkpoint addresses and loads, comparison, update) is at most 100 operations (K). The recovery entry, the two lane lengths from their stored triples (at most 300), d, the division, L and the output messages are at most 8,000 (K). The candidate bookkeeping (t0 compared with the 256 active trail numbers and the cut register, lane setup, end comparisons) is at most 5,000 (K).

Lane-steps of the narrow code: LS = 2 K D (pass 1) + 15 D (probes) + 2 D (final bisection) = 93532919399149541572799148590853120.

Compression calls:
1, the compression of P in the setup (4.1), at hash_caps blake3-compression = 59,115. The recovery calls no compression.

### 4.7 Halts

The run ends with failure at any of the following:
- the end of the B batches;
- the (pmax + 1)-th passing batch;
- more than e2max stage-1 hit lanes (checked once per hit batch, 4.3);
- a full table;
- a second cut;
- the recovery prefilter budget and the recovery length (never reached, 4.6);
- a recovery with no pair.
Each halt is a counter or test in the program, so every count in Section 6 bounds every path. There is no restart, no amplification and no stored collision.

## 5. Success probability

Heuristic H1 (Section 9). Let F be a uniformly random function on 256-bit values, and P_F the success probability of the same procedure with every evaluation of g replaced by F (lazy sampling). H1 states that the single attempt on the fixed target succeeds with probability at least P_F. Lemma 2 is a theorem about F with no premise. Its inputs are Lemma 1 (a statement about g) and the lazy-sampling facts (L1)-(L5).

Lemma 1 (a statement about g itself, no premise). Let x != y be evaluated inputs on two different finished trails with g(x) = g(y), both trails of length at most c_r. Both trails continue identically from g(x), so they end at the same DP with the same key, and the recovery runs on them: the slot of the earlier one holds its whole trail number t0, and the later one is t1. Pass 1 reaches both DPs within K D >= c_r steps and keeps the checkpoints. Let A be the longer trail, d = l1 - l2, and P(j): A_(j+d) = B_j.
- P(l2) holds (the common DP), and once true P stays true: A_(j+1+d) = g(A_(j+d)) = g(B_j) = B_(j+1).
- P(0) is false. If the start of B were A_d, every point of B would be a point of A; a finished trail repeats no point, so g(x) = g(y) would force x = y.
The bisection keeps P(lo D) false and P(min(hi D, l2)) true. The first j with P(j) true therefore lies in (lo D, min(hi D, l2)], and the final bisection from x = A_(lo D + d), y = B_(lo D) locates it: Q(s): g^s(x) = g^s(y) is false at s = 0, true at s = L = min(hi D, l2) - lo D, and stays true once true, and the bisection keeps Q(slo) false and Q(shi) true until shi = slo + 1. The pair returned there is a merge pair: a != b (Q(slo) false) and g(a) = g(b) (Q(slo + 1) true), so f(a) = f(b).
The key determines F (F < 2048 <= 2^11, and the key holds its 11 low bits), so two DPs with equal keys differ only if their bits above 156 differ. The table returns the stored trail number of a key exactly: the slot of an entry and the run structure give its 17 quotient bits, and the slot stores the 29 remainder bits and the whole 18-bit trail number (Section 4.4). The lanes do not interact: the generated step applies the same function to every lane (Section 3), so lane l holds g^b of its start after b batches, exactly as a scalar chain would. The recovery's step C(a) XOR q is the same function g (selftest: "recovery step (scalar compression of block 2, XOR q) vs the bit-sliced step: True").
The stage-1 test loses no event: a DP has its 24 low bits all ones, so its batch passes the first 12 planes and its lane is a hit. A 46-bit key match without a merge ends the run (a failure, counted in P_key; its cost is that of one recovery).
Corollary (any detected match). Every finished trail has length at most c + S <= c_r (4.6). So when a key match is detected between two finished trails that end at the same DP, pass 1 reaches both DPs, and the argument above yields a pair unless the start of one trail lies on the other (P(0) true), which is the event E1 of Lemma 2. A key match whose DPs differ is a key false match (P_key). Whichever key match the run detects first, it outputs a pair or fails in one of these counted events.

Lemma 2 (for the random function F; no premise). Notation:
- LANES = 256, B batches, Q = 256 B evaluations numbered t = 1, ..., Q batch by batch and lane by lane, b(t) = ceil(t / 256);
- N = 2^256, theta = 2,048 / 2^122 = 1 / L, c = ceil(kappa L) with kappa = 18, S = 2^48;
- M = c + S + 3,000, an upper bound on every trail length (a trail of age >= c is cut at the next segment end, at most S batches later), and c_r = M;
- N' = (1 - theta) N, q = Q / L, tmax = 139,989, CMAX = 1;
- Pi_m = prod_(i<m) (1 - i / N'), PP = Q (Q - 1) / (2 N'), H = (Q (Q - 1) / 2 + 2^18 Q) / N';
- k = 133317, the least integer with e^-q (e q / k)^k <= 2^-40, and n2 = k + 257;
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
- P_cut = 1 - (1 - p)^n2 - n2 p (1 - p)^(n2-1) + (Q L / N')(1 + (2 + kappa) e^(-kappa/2) + 2 PP) + PP p (3 + 2 kappa), that is (1 + 20 e^-9 + 2 PP) and (3 + 36) at kappa = 18;
- P_key = C(tmax + 1, 2) / (2^35 * 2048) (the tmax stored keys and the (tmax + 1)-th DP, which is looked up before the table-full halt);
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
(i) K_A. A trail counted by K_A has c fresh evaluations with non-DP outputs at c consecutive positions of its lane, so xi = 0 there; different such trails of a lane use disjoint positions. Scan each lane with trials: a trial starts at the current position u and succeeds if the c positions u, ..., u + c - 1 are all 0 (next trial at u + c); otherwise it fails at its first 1 (next trial after that 1). The scan of a lane stops at the first trial that would start after the run. Inside a maximal run of 0s the trials start at its first position and succeed floor(length / c) times, the largest number of disjoint length-c windows it holds; so K_A on a lane is at most the successes on that lane. Every failure but the last of a lane ends at a 1 of the run, so the failures are at most N1 + 256 <= k - 1 + 256 on N1 <= k - 1. Trial outcomes are independent Bernoulli(p'), p' = (1 - theta)^c <= p = e^(-c/L) (disjoint positions of an i.i.d. lottery; lanes concatenated as in (L3)). All successes therefore occur before failure number k + 64 of an infinite i.i.d. trial sequence, and two successes before that failure mean two successes among the first n2 = k + 257 trials:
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
- a key false match: the DPs looked up are at most tmax + 1 (tmax stored ends, then the DP whose lookup precedes the table-full halt), fresh DP values uniform on the DP class, and a false match needs two of them with equal F to agree in the 35 key bits above F (P_key = C(tmax + 1, 2) / (2^35 * 2048));
- the stage-1 budget e2max = ceil((1 + 2^-10) mu2) + 64, mu2 = Q / 2^24:
  - the fresh stage-1 hits are at most the sum of eta_t = 1[low 24 bits of V_t all ones] over the Q evaluations, dominated by Binomial(Q, 2^-24), above (1 + 2^-11) mu2 with probability at most exp(-2^-22 mu2 / 3);
  - the repeated hits after merges come from at most 60 colliding trails, each repeating at most M points that lie in at most 60 lane windows of total length at most M, and every such union of windows holds more than 2 M / 2^24 hits with probability at most e^(-0.386 M / 2^24);
  - since 2 M / 2^24 <= 2^-11 mu2 (Appendix A), the hits are at most e2max except with probability below e^-1000;
- the passing-batch budget pmax = ceil((1 + 2^-10) mu3) + 64, mu3 = B P12, P12 = 1 - (1 - 2^-12)^64:
  - a batch passes the first 12 planes only if one of its evaluations returns a value with the 12 low bits all ones; given the history, a batch has such a fresh evaluation with probability at most P12 (at most 64 fresh evaluations, each uniform and independent of the history), so these batches among the B batches are dominated by Binomial(B, P12), above (1 + 2^-11) mu3 with probability at most exp(-2^-22 mu3 / 3) (Chernoff);
  - the repeated evaluations are the at most 60 windows above, which hold more than 2 M / 2^12 values with the 12 low bits all ones with probability at most e^(-0.386 M / 2^12);
  - since 2 M / 2^12 + 3,001 P12 <= 2^-11 mu3 (Appendix A), the passing batches are at most pmax except with probability below e^-1000;
- the recovery prefilter budget, which never fires (Section 4.6);
- a recovery with no pair: a key false match (counted above) or a start lying on another trail (event E1).
There are no late limits: the blocks-left register and the slices-left counter place every slice check exactly on its batch, and the loop runs exactly B batches, so Step 3's condition rho(y) <= B - b(t) is exactly the condition of the run.
The number of collisions: every fresh evaluation with xi = 0 is a collision with conditional probability at most (t - 1 + 2^18) / N' (L1). So E w^(number of collisions) <= exp((w - 1) H) for w = e^5, and P(60 or more collisions) <= exp(-300 + (e^5 - 1) H).
P_tiny collects:
- Q 2^18 / N (E1);
- k^2 L / N' (E2);
- 255 Q / N' (Step 4 (b));
- exp(-300 + (e^5 - 1) H);
- 2^-90 for everything else of this step (the stage-1 and passing-batch budgets), for the rounding of the factors 1 - kQ/N' and of the enclosures of Pi (each below 2^-96), and for the differences between the exact Step 6 sums E_J2a, E_X, E_Y and their terms in the evaluated P_cut expression (each below 2^-100: they differ by O(theta) and O(1/N') relative terms).
This proves the lemma. QED.

Evaluation (Appendix A; the Decimal evaluator `loss_dec` of the program (`python3 b3gl.py --loss-dec B 143571 35 2048 18`) at 80 digits with outward rounding, and the program's `_lossq` in floating point as a cross-check): P_F >= 0.3900000010003640835182 > 0.39 at the B selected by SEL (Section 8.3).

## 6. Gate ledger

Each line below is cited by its category in `gate-ledger.json`. Notation:
- B = 5290645787782000000000000000000000000;
- pmax = 82113907648061647686356648069152604;
- e2max = 20201921211468242108821868896549;
- tmax = 143571, S_T = 143572;
- KD = 46730671726813448657055941940575232, the pass-1 steps;
- D = 4210349736626132863956747629568;
- SEG = 18796149659941363552207 = ceil(B / 2^48), the segment ends.
The counts are worst-case bounds over every path, from the program's counters and halts (Section 4.7).

- Ledger `step_xor`: the XOR gates of the step, 24,828 per batch (Section 3), at most B batches (4.2): B * 24828 = 131356153619051496000000000000000000000000, at `integer_caps_by_width` width 64 `xor` = 64.
- Ledger `step_and`: the AND gates of the step, 2,280 per batch (Section 3), at most B batches: B * 2280 = 12062672396142960000000000000000000000000, at `integer_caps_by_width` width 64 `and` = 64.
- Ledger `step_or`: the OR gates of the step, 3,172 per batch (Section 3), at most B batches: B * 3172 = 16781928438844504000000000000000000000000, at `integer_caps_by_width` width 64 `or` = 64.
- Ledger `filter_and`: stage-1 ANDs (4.2 (b), (e)): 11 per batch and 12 per passing batch that does not halt (at most pmax, the guard halts the (pmax + 1)-th before its 12 ANDs): B * 11 + pmax * 12 = 59182470557378739772236279776829831248, at `integer_caps_by_width` width 64 `and` = 64.
- Ledger `batch_or`: the OR of the stage-1 register with z = h >> 255, the top bit of the one-hot register h (4.2 (c)), 1 per batch: B = 5290645787782000000000000000000000000, at `integer_caps_by_width` width 64 `or` = 64.
- Ledger `batch_shift`: the two fixed shifts of the one-hot register h (4.2 (c): z = h >> 255 and h shifted left by 1), 2 per batch: 2 * B = 10581291575564000000000000000000000000, at fixed-shift256 = 0.
- Ledger `batch_branch`: branches of the loop (4.2): the loop branch of every batch (B); the branch on A of at most pmax + 1 + NBLK handler entries (pmax + 1 passing batches, NBLK = B / 256 = 20666585108523437500000000000000000 block ends); the guard branch of at most pmax + 1 passing batches; the hit branch of at most pmax; the branch on z of at most pmax + NBLK entries that do not halt; the blocks-left branch and the jump back of at most NBLK block ends: B + (pmax + 1 + NBLK) + (pmax + 1) + pmax + (pmax + NBLK) + 2 * NBLK = B + 4 * pmax + 4 * NBLK + 2 = 5701767758808340340745426592276610418, at conditional-branch256 = 1532.
- Ledger `batch_decrement`: decrements of the loop (4.2): the blocks-left register at most once per block end (NBLK) and the passing-budget counter of at most pmax + 1 passing batches: NBLK + pmax + 1 = 102780492756585085186356648069152605, at subtract-mod-2^256 = 1274.
- Ledger `block_reload`: the load h = 1 at every block end (4.2 (f)): NBLK = 20666585108523437500000000000000000, at load-immediate256 = 0.
- Ledger `segments`: segment ends (4.2, 4.5): at most SEG = ceil(B / 2^48) = 18796149659941363552207, each at most 3,000 (slice check) + 6 (slices-left load, branch, decrement and store, blocks-left reload, jump) + 50 (batch number) = 3,056 operations: SEG * 3056 = 57441033360780807015544592, at K = 6375.
- Ledger `hits`: hit batches (4.3): at most e2max + 1 runs (the hit counter halts the run once more than e2max hit lanes are counted, and every other run counts at least one), each at most 600 operations: (e2max + 1) * 600 = 12121152726880945265293121337930000, at K = 6375.
- Ledger `finished_trails`: finished trails (4.4): at most tmax + 1 = 143,572 (tmax stored keys, then a match or the table-full halt), each at most 6,000 + 50 operations plus the table routines of at most 400 S_T (Appendix C: at most 224 S_T + 330), S_T = 143,572: 143572 * (6050 + 400 * 143572) = 8246036284200, at K = 6375.
- Ledger `cut_trails`: cut events (4.5): at most CMAX + 1 = 2 (the cut counter halts the second), each at most 6,000 + 50 operations: 2 * 6050 = 12100, at K = 6375.
- Ledger `rec_gate_xor`: recovery narrow XORs (4.6): the 24,828 XOR records of the step at width 1 in each of LS = 2 * KD + 15 * D + 2 * D = 93532919399149541572799148590853120 lane-steps (2 lanes of at most KD pass-1 steps each, 15 probes of at most D single-lane steps, the final bisection's single-lane walks of at most 2 * D steps in all): LS * 24828 = 2322235322842084818169457261213701263360, at integer_caps_by_width 1 xor = 1.
- Ledger `rec_gate_and`: recovery narrow ANDs (4.6): the 2,280 AND records of the step at width 1 in each of the LS = 93532919399149541572799148590853120 lane-steps, and the prefilter's 23 ANDs of the 24 low output bits per pass-1 lane-step (2 lanes of at most KD): LS * 2280 + 2 * KD * 23 = 215404667129494373424206632116411574272, at integer_caps_by_width 1 and = 1.
- Ledger `rec_gate_or`: recovery narrow ORs (4.6): the 3,172 OR records of the step at width 1 in each of the LS = 93532919399149541572799148590853120 lane-steps, and the OR A' = A OR z per pass-1 lane-step (2 lanes of at most KD): LS * 3172 + 2 * KD = 296779881677555972766233011214067247104, at integer_caps_by_width 1 or = 1.
- Ledger `rec_pack_or`: recovery packs (4.6): the pack line's 255 ORs per pack, PACKS = 2 * (KCHK + 1) + e2max + 15 + 2 * NB = 20201921211468242108821868918968 (one per lane and checkpoint, at most e2max prefilter passes, 15 probe ends, 2 walk ends per level of the final bisection, NB = bitlen(D) = 102 levels at most): PACKS * 255 = 5151489908924401737749576574336840, at or256 = 256.
- Ledger `rec_unpack_and`: recovery unpacks (4.6): the unpack line's 256 ANDs with 1 per unpack, UNPACKS = 2 + 15 + 2 * NB = 221 (the 2 starts, the 15 probe starts, 2 walk starts per level of the final bisection, NB = 102 levels at most): UNPACKS * 256 = 56576, at and256 = 256.
- Ledger `rec_shift`: recovery fixed shifts (4.6): 255 in the pack line and 256 in the unpack line, and the 2 shifts of the one-hot register h per pass-1 lane-step (z = h >> 255, h = h shifted left by 1; 2 lanes of at most KD): PACKS * 255 + UNPACKS * 256 + 2 * KD * 2 = 192074176816178196365973344336694344, at fixed-shift256 = 0.
- Ledger `rec_branch`: recovery branches (4.6): the loop branch of every pass-1 lane-step (2 lanes of at most KD), the tail's jump to the handler and the branches on A and on z of at most e2max + 1 + BLK handler entries (at most e2max + 1 with A != 0, the prefilter-pass counter halting the (e2max + 1)-th, and BLK = 2 * KD / 256 = 365083372865730067633249546410744 block ends), the countdown branch and the jump back of each block end, and 1 per single-lane step of 15 probes of at most D steps and of the final bisection (at most 2 * D steps): 2 * KD + 3 * (e2max + 1 + BLK) + 2 * BLK + 17 * D = 95418942027112596637291861929596490, at conditional-branch256 = 1532 (the jump is charged as a branch).
- Ledger `rec_decrement`: recovery countdown decrements (4.6): 1 per pass-1 block end (BLK = 2 * KD / 256 = 365083372865730067633249546410744) and 1 per single-lane step of 15 probes of at most D steps and of the final bisection (at most 2 * D): BLK + 17 * D = 436659318388374326320514256113400, at subtract-mod-2^256 = 1274.
- Ledger `rec_control`: recovery aggregates (4.6): at most e2max prefilter passes of at most 80 operations besides their packs (the prefilter-pass counter, loaded with e2max + 1, halts the (e2max + 1)-th pass at its decrement and branch, inside the fixed 8,000), the load-immediate h = 1 of each of the BLK block ends, 2 * (KCHK + 1) = 22,200 lane checkpoints of at most 30 besides their packs, 16 probe overheads of at most 100, the recovery entry, division and output at most 8,000, the candidate bookkeeping at most 5,000, the generation of 2 * 30280 + 24 + 4 + 1 + 1,022 + 2 records and line instructions (the two copies, the loop tail of 24 width-1 records and 4 instructions, the subroutine return, the two lines and their 2 returns) at most 100 each, 4 per call and return of the pack line, the unpack line or the subroutine copy (PACKS + UNPACKS + 17 * D calls), and at most 100 per level of the final bisection besides its walks, unpacks and packs (NB = 102 levels): e2max * 80 + BLK + 2 * 11100 * 30 + 1600 + 13000 + (2 * 30280 + 1053) * 100 + (PACKS + UNPACKS + 17 * D) * 4 + NB * 100 = 2348348536719639439523345379474144, at K = 6375.
- Ledger `setup`: setup (4.1): the 64 starts r + t inserted into their lanes, at most 4,000 each (2,560 for the insertion as in 4.4 and bookkeeping), the random word, the counter loads and constant initialisation at most 20,000, and the clearing of the table, trail and birth arrays and counter bytes (below 80,000) charged 300,000: 64 * 4000 + 20000 + 300000 = 576000, at K = 6375.
- Ledger `generator`: the generator GEN_C (8.2): one deterministic run of at most 378,412,800 C-level operations (below 1.7 * 10^9 with every array access and call counted as 3), charged 10000000000, at integer_caps_by_width 256 signed_divide = 790259.
- Ledger `scan`: the scan for P and K (8.1): 52,776,558,133,248 + 2^41 = 54975581388800 candidates of SCAN_REF at 1,000,000 C operations each (below 28,000 executed, below 84,000 counting each array access as three, per 8.1): 54975581388800000000, at integer_caps_by_width 256 signed_divide = 790259.
- Ledger `parameter_selection`: the parameter selection SEL (8.3): one run below 6 * 10^13 C operations, so 1,000 runs below 6 * 10^16; charged 10^17 = 100000000000000000 C operations, at integer_caps_by_width 256 signed_divide = 790259.
- Ledger `compressions`: compression calls (4.1): the compression of P in the setup, 1, at hash_caps blake3-compression = 59115. Recovery calls no compression (4.6).
- Ledger `target_compressions`: none: H = 0. Every compression call is in the `compressions` category at hash_caps.

Total: B_total = N * H + sum of cap * count = 10268915334905994661083259473901332441036145 gates; time_log2 = ceil12(log2(B_total / 34676)) = 127.799542015964.

Coverage:
- Main loop: every batch and every passing batch, at most B and pmax + 1.
- Handlers: hits, finished trails with their table walks, segment ends, cuts.
- Recovery: both passes, the probes, the checkpoints and the fixed parts.
- Setup: the random word, the starts, the counters and constant initialisation.
- Preprocessing: the scan for P and K, the generator and the parameter selection SEL.
Failed attempts end at a halt whose work is inside these bounds. There is a single attempt, so there is nothing to restart. Reporting and the test harnesses of the experiments are outside the attack.

## 7. Memory

The search phase occupies 1,048,570 bytes in all, at most 2^20. That is code 143,461 + table 897,325 + register file 6,280 + counters 1,408 + advice 96, where:
- Code: 143,461 bytes. The 30,280 step gates and the 23 stage-1 ANDs are 4-byte records (121,212 bytes). The other instructions are 2,273 at 9 bytes (20,457): loop control 4 (2 fixed shifts, OR, branch), handler entry, guard, stage-1 and block end 9 (branch on A, guard decrement and branch, hit branch, branch on z, load h, branch and decrement of the blocks-left register, jump back), the hit-batch handler 100 (popcount 34, hit counter 5, initialisation 5, the OR loop 5, the compare at most 44, the mask 4, entry and exit 2: at most 99), handlers 1,200 (the plane loops and the event logic 1,000, and the table routines of Appendix C 200: GET and PUT as subroutines, START, LOOKUP and INSERT, below 170 instructions as listed), setup, cut and slice 160, and recovery 800 (recovery control, the generation loop of the narrow code and the pack and unpack lines, and the looped 5-round compression routine that the setup uses once for P). At most 64 of them carry a 256-bit immediate (+1,792).
- Table: 143,572 slots * 50 bits = 897,325 bytes.
- Register file: 773 * 8 + 3 * 32 = 6,280 bytes (773 64-bit plane registers and 3 256-bit control registers).
- Counters: 1,408 bytes, for the trail numbers (64 * 4), the births (64 * 16) and 128 bytes holding r (32), CV (32, written by the setup), the next trail number (4), the cut-trail register (4), the stage-1 hit counter (16; e2max < 2^106; a negative result is never stored, because the run halts), the slices-left counter (16; ceil(B / S) < 2^73) and the cut counter (1): 105 bytes used. The one-hot register, the blocks-left register and the passing-budget counter are the three registers of Section 2.
- Advice: 96 bytes, for P and K.

Recovery reuses dead memory. When recovery starts, the table and the trail arrays are dead, and once the generation loop has written the two narrow copies and the two lines, the step and stage-1 records are dead too: 897,325 + 121,212 + 5,120 = 1,023,657 bytes. They hold the two narrow copies (2 * 30,280 * 5 = 302,800 bytes, plus the loop tail and the return: 24 five-byte records and 5 nine-byte instructions, 165 bytes), the pack and unpack lines with their returns (1,024 * 9 = 9,216 bytes), 1,024 bytes of recovery state (the countdowns, pointers, lengths, DPs, d, qd, rd, lo, hi, slo, shi, m and the points x, y, x' and y'), and the checkpoints, (KCHK + 1) * 2 * 32 = 710,400 bytes, which fits; KCHK = 11,099 is the largest that fits (KCHK < 2^14). The generation loop writes into the table region after t0 has been read from its slot, and writes only there: the two narrow copies with the tail and the return and the two lines (302,800 + 9,381 bytes) are placed at the start of the table region, which is 897,325 bytes, so no step or stage-1 record is overwritten while the loop reads them. The recovery state and the checkpoints are placed after them, and only then may they extend over the step and stage-1 records. The narrow code uses the register file as the step does (Section 2), and h and the block countdown are two of the three spare registers. The live recovery code and the advice lie outside the region.

Setup phase: main code 143,461 + advice 96 + counters 1,408 + register file 6,280 + generator code + generator scratch. The generator code is charged at 79,956 bytes, its WebAssembly image size of 2,221 instructions at 36 bytes, as reported for this generator in 7f3e749d. Natively, gcc -Os x86-64 text is 5,042 bytes. The generator scratch is 49,861 bytes: use counts 45,057, state 2,400, constant tables 288, stack 2,048 and result record 68. The setup phase is therefore 281,062 bytes. The scan (Section 8.1) runs before it in the same region: native text 2,601 bytes and static state 34,820 bytes, below the generator's image and scratch.

## 8. Preprocessing

### 8.1 The scan for P and K

P and K are the output of the fixed procedure SCAN_REF (Appendix B; its arguments are the round count, the range, the seed and TX) on the five-round i-line with seed 1005 and TX = 30. For each candidate i:
- block 1 is (i mod 2^32, floor(i / 2^32), 1005, 0, ..., 0), and CV is its chaining value (5 rounds, flags 1);
- each column c = 0..3 of block 2 has eight prefix options: m(2c) a multiple of 2^30 (0, 2^30, 2^31, 3 * 2^30) and m(2c + 1) in {0, 2^31};
- the objective is the eight round-0 constant costs of Section 3 plus the prefix price 4 * sum_j cst(K_j) (cst(2^30) = cst(3 * 2^30) = 1), minimised over the 8^4 option vectors by a pass over o0 and dynamic programming around the column cycle.
The result is the first index with the least objective.

mpjunior92's scan c444331d evaluated the first part [0, 2^40) (best 338). This account (yukonautominer) extended the declared range to [0, 48 * 2^40) = 52,776,558,133,248 candidates, running Appendix B's SCANV (gcc -O3 -march=native -DNXC=4, AVX-512) on the 47 parts `scanv 5 START 1099511627776 1005 30 338`, START = k * 2^40 for k = 1..47, each process started with the bound 338. Part k = 23 ([23 * 2^40, 24 * 2^40)) printed objective 336 at i = 25645971293181; the other 46 parts printed no candidate below 338. So over [0, 48 * 2^40) the first index with the least objective (336) is i = 25645971293181, K = (0xc0000000, 0, 0x40000000, 0x80000000, 0xc0000000, 0, 0x40000000, 0x80000000), T = 320, prefix price 16, objective 336. SCAN_REF compiled with gcc -O2 reproduces it on the window [25645971293168, +32) at 5 rounds with TX = 30: it prints objective 336 at i = 25645971293181 with this K. A bound argument of SCANV only skips candidates whose lower bound is not below the current best, so it does not change the first index with the least objective among the evaluated candidates. The charged procedure is SCAN_REF with its parameters (rounds 5, seed 1005, TX 30, and the part's start and count) as constants instead of the `atoi`/`strtoull`/`strtoul` parsing of `main`, and with every `printf`/`fflush` replaced by a write of (best, i, options) into a record; printing is reporting. SCANV executes, per group of 16 candidates, its vector lower-bound path (each 512-bit vector operation is 16 lane operations of the same kinds as SCAN_REF's, and the path computes a subset of SCAN_REF's per-candidate quantities) plus, on a group that passes the prefilter, SCAN_REF's own scalar code for each of the 16 lanes; so its per-candidate work is also below the charge below. No number of the claim depends on whether the scan is optimal, only on the gate count of the chosen P and K, which the generator determines.

Charge, worst case per candidate at TX = 30 and 5 rounds. Every loop of SCAN_REF has a constant trip count (n = 2^(33 - TX) = 8 options per column, 5 rounds, 16 permutation entries). Its C operations are 32- and 64-bit additions, XORs, shifts, ORs, comparisons, branches, loads, stores, index arithmetic and ctz. The tally:
- `compress`: initialisation 100; per round, 8 G calls of 22 arithmetic operations and 10 array accesses (256) plus the permutation and its loops (150); 5 rounds come to at most 2,940; output 40. Below 3,200 in all.
- The column loop: 32 options of at most 70 operations, 2,240.
- The cycle DP: per o0 at most 128 + 1,152 + 1,240 + 48 plus 8 record updates of 30 (2,808); 8 values of o0 give 22,464.
- The candidate loop: 30.
The total is below 28,000; counting every array access as 3 operations (index add, multiply, load or store) it is below 84,000. The charge is 1,000,000 C operations per candidate. The scan count is 52,776,558,133,248 candidates (8.1). The development allowance adds 2,199,023,255,552 = 2^41 candidates: comparisons of SCANV with SCAN_REF, test runs, and evaluations past the end of parts. Every C operation is charged at 790,259.

### 8.2 The generator

GEN_C (`python3 b3gl.py --gen-c`) is the freestanding C generator of 7f3e749d with this entry's CV and K tables. It builds the network of Section 3 twice (pass 0 counts uses; pass 1 allocates registers and writes the 4-byte records), with no node table. It is deterministic. GEN_C compiled natively by gcc 13 -O1 with a driver that calls `run()` emits the identical program: error 0, 30,280 records, 773 registers, 30,537 nodes, 885,432 = 2 * 442,716 gate-constructor calls, and the same q.

Worst-case C-operation bound of that run. Per pass:
- 40 G calls, each executing at most 300,000 operations of its own besides gate-constructor calls. The two three-addend sums are at most 30 columns * 19 column builds * 215 operations plus 400 for the all-variable tests, each below 131,000. The two ripples are below 2,200 each, the four XOR-rotations below 700 each, and the two message loads below 200 each.
- At most 400 operations per gate-constructor call: `mk` with its free-register search over 24 words and 32 bits, and `XOR`/`AND`/`OR`.
- At most 20,000 for the trace's constants, permutations and output loop.
`run` adds below 200,000 (clearing 45,057 use counts). Total: 2 * (40 * 300,000 + 442,716 * 400 + 20,000) + 200,000 = 378,412,800 C-level operations; counting every array access and every call or return as 3 operations, below 3 * 378,412,800 < 1.7 * 10^9. It is charged 10,000,000,000 C operations at 790,259.

### 8.3 The parameter selection SEL

Tp, B and the exact constants of Section 4.1 are the output of SEL, a freestanding C program listed in Appendix D. It makes no library call: its exponential and logarithm are exhibited in it as binary64 polynomial and series evaluations (`fexp`, `flog`, `flog1p`, `fexpm1`), its multiword integers are exhibited 32-bit-limb routines (`bmul_small`, `badd`, `bsub`, `bdiv_small`, `bmul`, `bshr_ceil`), and it uses only binary64 arithmetic, comparisons and conversions and 64-bit integer operations. SEL:
- computes tmax and KCHK from the step's XOR, AND and OR counts by the formulas of Section 7;
- for every kappa in [16, 21] and every Tp in [1025, 4096] (F has fb = 11 bits for Tp <= 2048 and fb = 12 above, and the key keeps 46 - fb bits above F), computes B(Tp): 40 halvings of the expected number of trails q in [120,000, tmax - 1,500] on the float bound `lossq` (the function of the program's `_lossq`, Lemma 2's terms in binary64), then the least multiple of 10^24 at or above hi L / 256 with lossq >= 0.390000001 (at most 64 steps; the program gives up beyond);
- computes a binary64 estimate of the ledger total of Section 6 at (kappa, Tp, B(Tp)) and keeps the pair (kappa, Tp) with the least estimate (the first on ties);
- computes, in exact multiword integers, B = B(Tp) * 10^24, c = ceil(kappa * 2^122 / Tp), c_r = c + 2^48 + 3,000, D = 256 * ceil(c_r / (256 * KCHK)), K D, e2max = ceil(1025 B / 2^26) + 64, pmax = ceil(1025 B (2^768 - 4095^64) / 2^778) + 64 (that is ceil((1 + 2^-10) B P12) + 64 with P12 = 1 - (4095 / 4096)^64 exactly), ceil(B / 2^48) and B mod 2^48.
Compiled with gcc -O2 (x86-64), it outputs kappa = 18, Tp = 2048, B / 10^24 = 5290645787782, tmax = 143571, KCHK = 11099, and the constants of Section 4.1, which are equal to those of the program's `plan(256)` and `gate_ledger` (checked by the package builder). The program's `_b256` reproduces the same B at this Tp. Its `fexp` and `flog` agree with the C library's exp and log to a relative 6.1 * 10^-15 and 2.1 * 10^-16 over the ranges used. No number of the claim depends on whether SEL's choice is optimal: Appendix A certifies P_F >= 0.39 at the selected B, and Section 6 charges the selected plan exactly.

Charge. Every executed C operation is counted: arithmetic, comparison, logical, shift, conversion, branch and jump, array access (counted as 3), call and return. `fexp` executes at most 200 operations (14 Horner steps of at most 8, and below 60 more), `flog` at most 200 (12 series steps of at most 7, and below 80 more), and `tail_log2` at most 210. One `lossq` executes:
- its k loop, at most 65,536 iterations of at most 230 (the program returns -1 at that limit);
- its 22,000 bins, at most 450 each (two `fexp` and below 50 more);
- its terms, at most 5,000.
That is below 2.6 * 10^7. One B(Tp) is at most 104 `lossq` and 300 more, below 2.71 * 10^9. The ledger estimate is below 4,000 (the 256-step loop for P12 and below 1,000 more). The 6 values of kappa and 3,072 of Tp give 18,432 values of B(Tp), below 5.1 * 10^13. The exact constants take below 10^6: 256 multiplications of at most 97 limbs by 4,095, one product of at most 6 by 97 limbs, and divisions and shifts of at most 104 limbs, at most 20 operations per limb step. One run of SEL is below 6 * 10^13 C operations. An instrumented build counted 1,484,181 `lossq` calls and at most 2,781 iterations of the k loop. 1,000 runs, for this entry's runs of SEL and its tests, are below 6 * 10^16 C operations, and the charge is 10^17 C operations. Each operation is an integer operation of width at most 64 or a binary64 operation. It is charged at `integer_caps_by_width` 256 `signed_divide` = 790,259, which is at least every integer cap of width up to 256 and every `floating_point_caps` entry (the largest is `f64.fma` = 63,270).

Preprocessing total: scan 54975581388800000000 + generator 10,000,000,000 + parameter selection 10^17 C operations at 790,259, plus setup 576000 operations at 6,375. That is 43523973880634292872000000 gates, so preprocessing_log2 = log2(43523973880634292872000000 / 34676) = 70.0884 (declared 70.09), all inside time_log2.

## 9. Heuristics, experiments, limitations

H1 (score-critical model premise). H1 is stated for this g: block 2 with chaining value CV, prefix K, flag word 10 and the mask q. It cannot be tested at width 256. It is declared and not proved. In the terms Lemma 2 uses, its content is four clauses:
- (a) distinct evaluated inputs collide with probability 2^-256;
- (b) the iterates from the starts r + t have the first-collision law of a random mapping;
- (c) a point is a DP with probability 2048 / 2^122, independently of the collision events;
- (d) adaptivity: given the whole history of the run and which later outputs are DPs, a fresh evaluation equals a given earlier non-DP output with probability at least 2^-256, the lazy-sampling hazard (L1) that F has by construction.
P and K were selected only by the gate count of the round-0 constants, not by any output of g. If the real collision hazard is lower than assumed, the bound can fail and the budget must be recalculated. The certified margin above 0.39 is about 1.0004e-09.

H3 (supporting convention): the 776-register machine of Section 2, with the zero-test branch, the addressable register file and the code-record prices.

Experiments (`experiments/manifest.json`, program `experiments/b3gl.py`, standard library only):
- `bsrho-n18` runs one attempt of the 64-lane search at width 18 per trial: plan(18), stage 1, the table, the cut rule and the two-lane recovery on the step circuit. Pairs are rechecked on the complete 128-byte messages by the organizer's reference.
- `proj-k0-w256` evaluates 1,024 full-width points with the bit-sliced circuit and returns a pair agreeing in the low 20 digest bits.
Both assert 30,280 = 29,944 + 336 before any trial. A local emulation (256 trials each, seeds from SHA-256 of the id and trial number, every pair rechecked with `verifier/blake3.py` at 5 rounds) gave:
- bsrho-n18: 173 verified, 0 bad, 83 null;
- proj-k0-w256: 110 verified, 0 bad, 146 null.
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
- The five-round first block P and prefix K (objective 336) come from this account's extension of mpjunior92's scan (c444331d) to [0, 48 * 2^40).
- This account's 64f3385f is the predecessor on this row; this account's seven-round 0752bd05 and its gate-ledger revisions contributed the program structure, the explicit-budget certificate and the gate-ledger accounting.
New here:
- exactly B batches with a one-hot block counter, tested together with stage 1 by one branch per batch, and the bit-sliced DP test of hit batches;
- the single guarded filter;
- 18-bit stored trail numbers with a single-candidate, two-lane recovery that runs the step's own gate records at width 1 (no compression call), with a cap covering every trail length and a program-enforced prefilter budget;
- tmax = 143,571;
- the gate-ledger accounting.

## Appendix A. Independent evaluation of the bound

The evaluator `loss_dec` (in `experiments/b3gl.py`, run as `python3 b3gl.py --loss-dec 5290645787782000000000000000000000000 143571 35 2048 18`) is a Decimal computation at 80 digits, independent of the program's floating-point `_lossq`. It computes:
- the upper and lower enclosures of Pi_m: exp(-m(m-1)/(2N')) and exp(-m(m-1)/(2N') - (m-1)m(2m-1)/(6N'^2));
- the delay sum, with 2,000 bins up to Q - 120 * 64 * L and 20,000 bins after, the edges rounded down to integers, each bin using the upper Pi at its left edge and the lower Pi at its right, and the exponent B - ceil(right / 256);
- each term inflated by a relative 10^-40.
At B = 5290645787782000000000000000000000000, tmax = 143571, 35 key bits above F and Tp = 2048:

```json
{
  "B": "5290645787782000000000000000000000000",
  "Tp": 2048,
  "tmax": 143571,
  "key_bits_above_F": 35,
  "c": "46730671726813448656774466962980864",
  "cr": "46730671726813448657055941939694520",
  "KCHK": 11099,
  "D": "4210349736626132863956747629568",
  "e2max": "20201921211468242108821868896549",
  "pmax": "82113907648061647686356648069152604",
  "k": 133124,
  "n2": 133189,
  "q": "130424.488292295051251926773941653099",
  "terms": {
    "collision": "6.0952697093419143662309690E-1",
    "delay": "2.9703806955266130587135254E-4",
    "own": "7.5917043893304101221686447E-6",
    "long": "2.7157095919644268596290273E-7",
    "age": "1.4325881729629950248829009E-7",
    "rec": "2.8651763459259900494715085E-7",
    "dist": "3.7584408837001189102188821E-6",
    "cut": "1.7475922811587014644696268E-5",
    "finished": "9.0949470177292823791503906E-13",
    "key": "1.4646257974959553394000977E-4",
    "table": "8.1931590178317738671249394E-277",
    "tiny": "8.0779473159920586824003601E-28"
  },
  "P_lower": "0.3900000010001011089504483247071535318932"
}
```

Side conditions of Step 7:
- 0.108 mu2 > 1000;
- 240 M <= Q, since M = 46730671726813448657055941939694520 and 240 M = 11215361214435227677693426065526684800 <= Q = 338601330418048000000000000000000000000;
- 2^-22 mu3 / 3 > 1000, with mu3 = B P12 = 8.203380E+34;
- 2 M / 2^12 + 3001 P12 = 2.281771E+31 <= 2^-11 B P12 = 4.005556E+31;
- 2 M / 2^24 = 5.570730E+27 <= 2^-11 mu2 = 9.854596E+27, with mu2 = Q / 2^24 = 2.018221E+31;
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




## Appendix C. The table routines (Section 4.4)

The table is W_T = ceil(50 S_T / 256) consecutive 256-bit words from the word address TB, an immediate of the code; S_T = 143572. Slot s, 0 <= s < S_T, is bits 50 s .. 50 s + 49 of the table read as one little-endian bit string. It lies in word floor(50 s / 256) from bit o = 50 s mod 256, and it continues into the next word exactly when o > 206. That next word is inside the table, because bit 50 s + 49 < 50 S_T <= 256 W_T. Every index the routines use stays in [0, S_T) (C.5), so every address is inside the table.

Slot layout, from bit 0: the remainder (29 bits), the trail number (18 bits), the occupied bit (OCC, bit 47), the continuation bit (CONT, bit 48) and the shifted bit (SHF, bit 49): 29 + 18 + 3 = 50 bits. The masks M50 = 2^50 - 1, M_R = 2^29 - 1, M18 = 2^18 - 1 and the flag words are immediates.

Below, every executed operation is listed with its old word-RAM primitive. Fixed shifts, loads, stores, moves, NOT and load-immediate have cap 0 but are counted all the same, and every listed operation is charged at K = 6,375 in the ledger category `finished_trails`. A jump back to a loop head is counted as one branch. GET, PUT, START, LOOKUP and INSERT are subroutines; every call is charged 2 more operations (the call and the return), so a call of GET costs at most 21 and a call of PUT at most 30. ADDR, the field operations, INC and DEC are inline.

C.1 ADDR(s) gives (a, o, sp), 10 operations:
- u = s << 5, v = s << 4, w = s << 1 (3 fixed shifts);
- u = u + v, u = u + w (2 adds): u = 50 s < 2^24;
- a = u >> 8 (fixed shift), o = u AND 255 (and), a = a + TB (add): a is the word address and o the bit offset;
- e = o + 50 (add), sp = (256 < e) (unsigned-order): sp = 1 exactly when the slot spans two words.

C.2 GET(s) gives the 50-bit slot word x, at most 19 operations:
- ADDR(s) (10);
- y = load [a]; x = y >> o (variable-logical-shift); branch to the last step if sp = 0;
- a = a + 1 (add); y = load [a]; k = 256 - o (subtract; 1 <= k <= 49 here); y = y << k (variable-logical-shift; bits above 255 are dropped); x = x OR y;
- x = x AND M50.

C.3 PUT(s, x) with x < 2^50, at most 28 operations:
- ADDR(s) (10);
- y = load [a]; m = M50 << o (variable-logical-shift); m = NOT m; y = y AND m; z = x << o (variable-logical-shift); y = y OR z; store [a] = y; branch to the end if sp = 0 (8);
- a = a + 1; y = load [a]; k = 256 - o (subtract); m = M50 >> k (variable-logical-shift); m = NOT m; y = y AND m; z = x >> k (variable-logical-shift); y = y OR z; store [a] = y (9, at most 10 with the branch above counted).
The bits of the two words outside the slot are kept: the mask m clears exactly the slot's bits in each word, and z has no bit outside them.

C.4 Fields of a slot word x: the remainder is x AND M_R (1 operation); the trail number is (x >> 29) AND M18 (2); each flag is (x >> its bit) AND 1 (2); setting a flag is x OR (its flag word) (1) and clearing it is x AND (the complement immediate) (1).

C.5 Cyclic steps. INC(s): s = s + 1 (add); z = (s = S_T) (equal); branch over the next step if z = 0; s = 0 (load-immediate): 4 operations. DEC(s): z = (s = 0) (equal); branch over the next step if z = 0; s = S_T (load-immediate); s = s - 1 (subtract): 4 operations. If 0 <= s < S_T before, the same holds after.

C.6 START(h) gives the start of the run of the home slot h (the program's `QF._start`). b = h (move). Loop A: x = GET(b) (21); f = SHF(x) (2); leave the loop if f = 0 (1); DEC(b) (4); jump back (1): 29 per iteration. y = b (move). Loop B: z = (b != h) (not-equal); leave if z = 0 (2); INC(y) (4); Loop C: x = GET(y); f = CONT(x); leave if f = 0; INC(y); jump back: 29 per iteration. INC(b) (4); Loop D: x = GET(b); f = OCC(x); leave if f != 0; INC(b); jump back: 29 per iteration. Jump back to Loop B (1). The walks never leave the cluster of h, the maximal cyclic run of nonempty slots that contains h, and a cluster has fewer than S_T slots because the table always holds an empty slot. Loop A moves b back over at most S_T slots; Loops B and D move b forward from the cluster start to h, at most S_T slots in all; Loop C moves y forward inside the cluster, at most S_T slots in all. So a call of START executes at most 29 S_T (A) + 29 S_T (C) + 29 S_T (D) + 11 S_T (B's test, INC(y), INC(b) and jump) + 70 = 98 S_T + 70 operations, counting each loop's exit iteration and the call.

C.7 LOOKUP(key) (the program's `QF.find`). h = key >> 29 (fixed shift); r = key AND M_R (and); x = GET(h) (21); f = OCC(x) (2); branch on f (1).
- If f = 0, the key is absent. x = x OR OCC, PUT(h, x) (31); y = START(h); x = GET(h), x = x AND NOT OCC, PUT(h, x) (52): the run start y is the insertion point, returned as (h, y, 0). At most 98 S_T + 200 operations.
- If f = 1: y = START(h). Loop E: x = GET(y) (21); u = x AND M_R (1); z = (u = r) (equal); branch to the match if z = 1 (1); INC(y) (4); x = GET(y) (21); f = CONT(x) (2); return absent at (h, y, 1) if f = 0 (1); jump back (1): at most 53 per iteration, at most S_T iterations (y stays in the cluster). On the match, t0 = (x >> 29) AND M18 (2). At most 98 S_T + 53 S_T + 200 = 151 S_T + 200 operations.
So a lookup, with its call, executes at most 151 S_T + 200 operations.

C.8 INSERT at (h, y, c) with remainder r and trail number t (the program's `QF.put`). e = r OR (t << 29) OR (c << 48) OR ((y != h) << 49) (at most 8 operations). x = GET(h); x = x OR OCC; PUT(h, x) (52). Loop F at slot y: x = GET(y) (21); g = CONT(x) OR SHF(x) (5); w = OCC(x) (2); z = (y != h) OR c (2); g = g OR (w AND z) (2); leave if g = 0 (1); e' = (e AND NOT OCC) OR (x AND OCC) (3); PUT(y, e') (30); e = (x AND NOT OCC) OR SHF (2); INC(y) (4); jump back (1): at most 73 per iteration. Each iteration moves one entry one slot right; the loop stops at the first slot that is empty, and the table holds one, so it runs at most S_T times. Then x = GET(y), e' = (e AND NOT OCC) OR (x AND OCC), PUT(y, e') (at most 54). The occupied bit stays with its slot index; the other fields move with the entry. With its call, at most 73 S_T + 130 operations.

C.9 One finished trail runs one LOOKUP and at most one INSERT: at most 151 S_T + 200 + 73 S_T + 130 = 224 S_T + 330 operations. The ledger charges 400 S_T per finished trail for the table, besides the 6,050 of Section 4.4, which cover the 330.

Code size: GET 20 instructions with its return, PUT 29, START 41, LOOKUP 35 and INSERT 40 (with INC, DEC, ADDR and the field operations inline): 165 instructions, inside the 200 reserved for the table routines in Section 7.

## Appendix D. The parameter selection SEL (Section 8.3)

Compiled as `gcc -O2 -DGX=24828 -DGA=2280 -DGO=3172 -DREPORT sel.c -lm` (add -DCOUNT for the instrumented build; the REPORT and COUNT blocks are reporting and instrumentation, outside the charged procedure `sel`, and only REPORT's check mode calls the C library). For this entry, GX, GA and GO are the step's XOR, AND and OR counts 24,828, 2,280 and 3,172 (Section 3).
```c
/* SEL: the parameter selection of the entry (proof Section 8.3).  Freestanding: no library call, no libm; every
   function body is below.  Inputs are compile-time constants of the round: the step's XOR/AND/OR counts GX, GA, GO
   (from the generator) and the denominator is not needed (the selection compares totals).  Output: the record
   sel_out = {kappa, Tp, Bm (B = Bm * 10^24), tmax, KCHK, total (double estimate)}.
   For every kappa in [KLO, KHI] and Tp in [TPLO, TPHI]: B(Tp) = the bisection of the float bound P_lower (function lossq) for the least
   multiple of 10^24 with lossq >= P_MIN, then the ledger total (function total_est); the selected plan is the (kappa, Tp)
   with the least total (first on ties).  All arithmetic is IEEE-754 binary64 (+, -, *, /, comparisons, conversions)
   and 64-bit integers. */
typedef unsigned long long u64;
typedef long long i64;

#ifndef GX
#define GX 36210
#define GA 3264
#define GO 4658
#endif
#ifndef TPLO
#define TPLO 1025
#define TPHI 4096
#endif
#define LANES 256
#define KLO 16
#define KHI 21
static int KAPPA;   /* the cut multiplier kappa: c = ceil(kappa L); selected with Tp */
#define SB 281474976710656.0  /* S = 2^48 */
#define DELAY 3000.0
#define TBITS 18
#define P_MIN 0.390000001
#define COARSE 2000
#define FINE 20000
#define KLOOP_MAX 65536
#define STEPUP_MAX 64

static const double LN2_HI = 6.93147180369123816490e-01, LN2_LO = 1.90821492927058770002e-10, LN2 = 0.6931471805599453094;
static const double INV_LN2 = 1.44269504088896338700e+00;

typedef union { double d; u64 u; } du;

static double ldexp2(i64 n) {           /* 2^n for -1022 <= n <= 1023 */
  du x; x.u = (u64)(n + 1023) << 52; return x.d;
}

static double fexp(double x) {          /* e^x: x = n ln2 + r, |r| <= ln2 / 2, Taylor to degree 14 */
  if (x < -740.0) return 0.0;
  if (x > 709.0) x = 709.0;
  double t = x * INV_LN2;
  i64 n = (i64)(t >= 0 ? t + 0.5 : t - 0.5);
  double r = (x - (double)n * LN2_HI) - (double)n * LN2_LO;
  double p = 1.0 / 87178291200.0;       /* 1/14! */
  static const double C[14] = {1.0 / 6227020800.0, 1.0 / 479001600.0, 1.0 / 39916800.0, 1.0 / 3628800.0, 1.0 / 362880.0,
                               1.0 / 40320.0, 1.0 / 5040.0, 1.0 / 720.0, 1.0 / 120.0, 1.0 / 24.0, 1.0 / 6.0, 0.5, 1.0, 1.0};
  for (int i = 0; i < 14; i++) p = p * r + C[i];
  if (n < -1000) return p * ldexp2(n + 1000) * ldexp2(-1000);
  return p * ldexp2(n);
}

static double flog(double x) {          /* ln x for normal x > 0: x = 2^e m, m in [sqrt(1/2), sqrt 2), atanh series */
  du v; v.d = x;
  i64 e = (i64)((v.u >> 52) & 0x7ff) - 1023;
  v.u = (v.u & 0x000fffffffffffffULL) | 0x3ff0000000000000ULL;
  double m = v.d;
  if (m > 1.4142135623730951) { m = m * 0.5; e = e + 1; }
  double s = (m - 1.0) / (m + 1.0), s2 = s * s, p = 1.0 / 25.0;
  for (int k = 23; k >= 1; k -= 2) p = p * s2 + 1.0 / (double)k;
  return (double)e * LN2_HI + ((double)e * LN2_LO + 2.0 * s * p);
}

static double flog1p(double x) {        /* ln(1 + x); series for |x| < 1e-4 */
  if (x > -1e-4 && x < 1e-4) { double p = 0.0; for (int k = 8; k >= 1; k--) p = p * x + ((k & 1) ? 1.0 : -1.0) / (double)k; return p * x; }
  return flog(1.0 + x);
}

static double fexpm1(double y) {        /* e^y - 1; series for |y| < 1e-2 */
  if (y > -1e-2 && y < 1e-2) { double p = 0.0, f = 1.0; double c[10]; for (int k = 1; k <= 10; k++) { f = f * k; c[k - 1] = 1.0 / f; }
    for (int k = 9; k >= 0; k--) p = p * y + c[k];
    return p * y;
  }
  return fexp(y) - 1.0;
}

static double fceil(double x) {         /* ceil for 0 <= x < 2^63, or x >= 2^52 (already an integer) */
  if (x >= 4503599627370496.0) return x;
  i64 n = (i64)x; return ((double)n < x) ? (double)(n + 1) : (double)n;
}

static double tail_log2(double mean, double k) { return (-mean + k * (1.0 + flog(mean / k))) / LN2; }

static int ilog2(i64 v) { int b = -1; while (v) { v >>= 1; b++; } return b; }
static int bitlen(i64 v) { int b = 0; while (v) { v >>= 1; b++; } return b; }

static i64 TMAX, KCHK, KB, KBT;
#ifdef COUNT
static i64 cnt_kmax, cnt_lossq;
#endif

/* the float bound of Lemma 2 (the program's _lossq): q = expected trails, returns P_lower */
static double lossq(int Tp, double q) {
  double L = 5316911983139663491615228241121378304.0 / (double)Tp;   /* 2^122 / Tp */
  double cf = fceil(KAPPA * L);       /* c = ceil(kappa L): the exact integer c rounded to binary64 (proof 8.3) */
  double th = (double)Tp / 5316911983139663491615228241121378304.0;
  double kr = cf + SB + DELAY;
  double Q = q * L, B = Q / LANES, Np = 115792089237316195423570985008687907853269984665640564039457584007913129639936.0;
  double k = (double)(i64)q + 1.0;
  int it = 0;
  while (tail_log2(q, k) > -40.0) { k = k + 1.0; if (++it >= KLOOP_MAX) return -1.0; }
#ifdef COUNT
  if (it > cnt_kmax) cnt_kmax = it;
  cnt_lossq++;
#endif
  double n2 = k + LANES + 1, shift = 1.0 / (1.0 - k * Q / Np);
  double split = Q - 120.0 * LANES * L; if (split < 1.0) split = 1.0;
  double delay = 0.0, pa = 1.0;
  for (int i = 1; i <= COARSE + FINE; i++) {
    double b = (i <= COARSE) ? split * i / COARSE : split + (Q - split) * (i - COARSE) / FINE;
    double pb = fexp(-b * (b - 1.0) / (2.0 * Np));
    double ex = B - b / LANES; if (ex < 0.0) ex = 0.0;
    delay += (pa - pb) * fexp(-th * ex);
    pa = pb;
  }
  double p = fexp(-cf * th), ql = Q * L / Np, hq = Q * (Q - 1.0) / (2.0 * Np);
  double p2 = fexp(-(cf - 1.0) * th) * (1.0 + (cf - 1.0) * th / (1.0 - th));
  double hh = (Q * (Q - 1.0) / 2.0 + 262144.0 * Q) / Np;
  double l1p = flog1p(-p);
  double t = 0.0;
  t += fexp(-Q * (Q - 1.0) / (2.0 * Np)) * shift;                                   /* collision */
  t += delay * shift;                                                                /* delay */
  t += ql;                                                                           /* own trail */
  t += (cf + SB + DELAY) * Q * p * (q + LANES) / ((1.0 - p) * Np);                    /* long partner */
  t += hq * p2;                                                                      /* age cap */
  t += 2.0 * hq * fexp(-(kr - 1.0) * th) * (1.0 + (kr - 1.0) * th / (1.0 - th));     /* recovery cap */
  t += hq * L * (Q + 262144.0) / Np;                                                 /* disturbance */
  t += 9.094947017729282e-13;                                                        /* finished count 2^-40 */
  t += -fexpm1(n2 * l1p) - n2 * p * fexp((n2 - 1.0) * l1p)
       + ql * (1.0 + (2.0 + KAPPA) * fexp(-KAPPA / 2.0) + 2.0 * hq) + hq * p * (3.0 + 2.0 * KAPPA);   /* cut / halt */
  t += (double)(TMAX + 1) * (double)TMAX / 2.0 * fexp(-((double)KBT + flog((double)Tp) / LN2) * LN2);  /* key false match */
  t += fexp(tail_log2(q, (double)(TMAX - 59)) * LN2);                                 /* table capacity */
  double hx = -300.0 + (fexp(5.0) - 1.0) * hh; if (hx > 700.0) hx = 700.0;
  t += Q * 262144.0 / Np + k * k * L / Np + 255.0 * Q / Np + fexp(hx) + 8.077935669463161e-28;   /* tiny (2^-90) */
  return 1.0 - t;
}

/* the ledger total (proof 6) as a binary64 estimate, for comparing plans */
static double total_est(int Tp, double B) {
  double L = 5316911983139663491615228241121378304.0 / (double)Tp, c = fceil(KAPPA * L);
  double pk = 1.0; for (int i = 0; i < 256; i++) pk = pk * (4095.0 / 4096.0); pk = 1.0 - pk;
  double pmax = fceil(1.0009765625 * B * pk) + 64.0, e2max = fceil(1.0009765625 * B * LANES / 16777216.0) + 64.0;
  double cr = c + SB + DELAY, K = (double)KCHK, D = 256.0 * fceil(cr / (256.0 * K)), s1 = K * D, blk = 2.0 * s1 / 256.0, segs = fceil(B / SB), nblk = B / 256.0, ST = (double)(TMAX + 1);
  double t = B * (double)(GX + GA + GO) * 256.0 + (B * 11.0 + pmax * 12.0) * 256.0 + B * 256.0 + (B + 4.0 * pmax + 4.0 * nblk + 2.0) * 1532.0
           + (nblk + pmax + 1.0) * 1274.0 + segs * 3056.0 * 6375.0 + (e2max + 1.0) * 600.0 * 6375.0
           + ST * (6050.0 + 400.0 * ST) * 6375.0 + 12100.0 * 6375.0
           + (2.0 * s1 + 17.0 * D) * (double)(GX + GA + GO) + 48.0 * s1                               /* narrow gates, width 1 */
           + (2.0 * (K + 1.0) + e2max + 15.0 + 208.0) * 255.0 * 256.0 + (17.0 + 208.0) * 256.0 * 256.0                    /* lane packs and unpacks */
           + (2.0 * s1 + 3.0 * (e2max + 1.0) + 5.0 * blk + 17.0 * D) * 1532.0 + (blk + 17.0 * D) * 1274.0
           + (e2max * 80.0 + blk + 2.0 * (K + 1.0) * 30.0 + 14600.0 + 100.0 * (2.0 * (double)(GX + GA + GO) + 1053.0)
              + 4.0 * (2.0 * (K + 1.0) + e2max + 32.0 + 416.0 + 17.0 * D) + 104.0 * 100.0) * 6375.0 + 59115.0;
  return t;
}

/* B(Tp): bisection on q, then the least multiple of 10^24 passing (the program's _b256) */
static i64 bfind(int Tp) {
  double L = 5316911983139663491615228241121378304.0 / (double)Tp;
  double lo = 120000.0, hi = (double)(TMAX - 1500);
  for (int i = 0; i < 40; i++) {
    double mid = (lo + hi) / 2.0;
    if (lossq(Tp, mid) >= P_MIN) hi = mid; else lo = mid;
  }
  double x = hi * L / LANES;                    /* int(hi L / 256), then rounded up to a multiple of 10^24 */
  double bm = fceil(x / 1e24);
  i64 Bm = (i64)bm;
  for (int s = 0; s < STEPUP_MAX; s++) {
    if (lossq(Tp, (double)Bm * 1e24 * LANES / L) >= P_MIN) return Bm;
    Bm = Bm + 1;
  }
  return -1;
}

/* Exact constants of the selected plan (proof 4.1), in multiword integers of 32-bit limbs (little endian). */
#define NL 104
typedef struct { int n; u64 l[NL]; } big;          /* each limb below 2^32 */
static void bset(big *a, u64 v) { a->n = 0; while (v) { a->l[a->n++] = v & 0xffffffffULL; v >>= 32; } }
static void bmul_small(big *a, u64 m) {           /* a = a * m, m < 2^32 */
  u64 carry = 0;
  for (int i = 0; i < a->n; i++) { u64 t = a->l[i] * m + carry; a->l[i] = t & 0xffffffffULL; carry = t >> 32; }
  while (carry) { a->l[a->n++] = carry & 0xffffffffULL; carry >>= 32; }
}
static void badd_small(big *a, u64 v) {           /* a = a + v, v < 2^32 */
  u64 carry = v;
  for (int i = 0; i < a->n && carry; i++) { u64 t = a->l[i] + carry; a->l[i] = t & 0xffffffffULL; carry = t >> 32; }
  if (carry) a->l[a->n++] = carry;
}
static void badd(big *a, const big *b) {          /* a = a + b */
  u64 carry = 0; int n = a->n > b->n ? a->n : b->n;
  for (int i = 0; i < n; i++) { u64 t = (i < a->n ? a->l[i] : 0) + (i < b->n ? b->l[i] : 0) + carry; a->l[i] = t & 0xffffffffULL; carry = t >> 32; }
  a->n = n; if (carry) a->l[a->n++] = carry;
}
static void bsub(big *a, const big *b) {          /* a = a - b, a >= b */
  i64 borrow = 0;
  for (int i = 0; i < a->n; i++) { i64 t = (i64)a->l[i] - (i64)(i < b->n ? b->l[i] : 0) - borrow; borrow = t < 0; a->l[i] = (u64)(t + (borrow << 32)); }
  while (a->n && a->l[a->n - 1] == 0) a->n--;
}
static u64 bdiv_small(big *a, u64 d) {            /* a = floor(a / d), returns a mod d; d < 2^32 */
  u64 r = 0;
  for (int i = a->n - 1; i >= 0; i--) { u64 t = (r << 32) | a->l[i]; a->l[i] = t / d; r = t % d; }
  while (a->n && a->l[a->n - 1] == 0) a->n--;
  return r;
}
static void bmul(const big *a, const big *b, big *o) {   /* o = a * b */
  o->n = a->n + b->n; for (int i = 0; i < o->n; i++) o->l[i] = 0;
  for (int i = 0; i < a->n; i++) { u64 carry = 0;
    for (int j = 0; j < b->n; j++) { u64 t = a->l[i] * b->l[j] + o->l[i + j] + carry; o->l[i + j] = t & 0xffffffffULL; carry = t >> 32; }
    o->l[i + b->n] += carry; }
  while (o->n && o->l[o->n - 1] == 0) o->n--;
}
static void bshr_ceil(big *a, int k) {            /* a = ceil(a / 2^k), k a multiple of 32 plus r */
  int w = k / 32, r = k % 32, nz = 0;
  for (int i = 0; i < w && i < a->n; i++) if (a->l[i]) nz = 1;
  if (r && w < a->n && (a->l[w] & ((1ULL << r) - 1))) nz = 1;
  int n = a->n - w; if (n < 0) n = 0;
  for (int i = 0; i < n; i++) { u64 lo = a->l[i + w] >> r, hi = (r && i + w + 1 < a->n) ? (a->l[i + w + 1] << (32 - r)) & 0xffffffffULL : 0; a->l[i] = lo | hi; }
  a->n = n; while (a->n && a->l[a->n - 1] == 0) a->n--;
  if (nz) badd_small(a, 1);
}
static void bpow2(big *a, int k) { a->n = k / 32 + 1; for (int i = 0; i < a->n; i++) a->l[i] = 0; a->l[k / 32] = 1ULL << (k % 32); }

struct { i64 kappa, Tp, Bm, tmax, kchk; double total; big B, c, cr, D, KD, pmax, e2max, seg, bmods; } sel_out;

static void sel_constants(void) {
  big *B = &sel_out.B, t, u, v;
  bset(B, (u64)sel_out.Bm); for (int i = 0; i < 24; i++) bmul_small(B, 10);          /* B = Bm 10^24 */
  bpow2(&t, 122); bmul_small(&t, (u64)KAPPA); badd_small(&t, (u64)sel_out.Tp - 1);
  bdiv_small(&t, (u64)sel_out.Tp); sel_out.c = t;                                        /* c = ceil(kappa 2^122 / Tp) */
  bpow2(&u, 48); badd(&t, &u); badd_small(&t, 3000); sel_out.cr = t;                    /* c_r = c + 2^48 + 3000 */
  badd_small(&t, 256 * (u64)sel_out.kchk - 1); bdiv_small(&t, 256 * (u64)sel_out.kchk); bmul_small(&t, 256); sel_out.D = t;   /* D = 256 ceil(c_r / (256 KCHK)) */
  bmul_small(&t, (u64)sel_out.kchk); sel_out.KD = t;                                    /* K D */
  u = *B; bmul_small(&u, 1025); bshr_ceil(&u, 26); badd_small(&u, 64); sel_out.e2max = u;   /* ceil(1025 B / 2^26) + 64 */
  bset(&v, 1); for (int i = 0; i < 256; i++) bmul_small(&v, 4095);                    /* 4095^64 */
  bpow2(&t, 3072); bsub(&t, &v);                                                        /* 2^768 - 4095^64 */
  u = *B; bmul_small(&u, 1025); bmul(&u, &t, &v); bshr_ceil(&v, 3082); badd_small(&v, 64); sel_out.pmax = v;   /* ceil(1025 B (2^768 - 4095^64) / 2^778) + 64 */
  u = *B; bshr_ceil(&u, 48); sel_out.seg = u;                                           /* ceil(B / 2^48) */
  u = *B; for (int i = 0; i < u.n; i++) if (i >= 2) u.l[i] = 0; u.l[1] &= 0xffffULL;    /* B mod 2^48 */
  while (u.n && u.l[u.n - 1] == 0) u.n--;
  sel_out.bmods = u;
}

void sel(void) {
  i64 G = GX + GA + GO;
  i64 code = (G + 23) * 4 + (4 + 9 + 100 + 1200 + 160 + 800) * 9 + 64 * 28;      /* proof 7 */
  TMAX = 8 * (1048576 - code - 776 * 32 - 1408 - 96) / 50 - 1;
  i64 table = (50 * (TMAX + 1) + 7) / 8, dead = table + (G + 23) * 4 + 5120 - 2 * G * 5 - 165 - 1024 - 1024 * 9;
  KCHK = dead / 64 - 1; if (KCHK > 16383) KCHK = 16383;
  KB = 50 - 18 - 3 + ilog2(TMAX + 1);
  double best = 0.0;
  for (int k = KLO; k <= KHI; k++) {
    KAPPA = k;
    for (int Tp = TPLO; Tp <= TPHI; Tp++) {
      KBT = KB - bitlen(Tp - 1);    /* key bits above F: F has 11 bits for Tp in (1024, 2048], 12 in (2048, 4096] */
      i64 Bm = bfind(Tp);
      if (Bm < 0) continue;
      double tot = total_est(Tp, (double)Bm * 1e24);
      if (sel_out.Tp == 0 || tot < best) { best = tot; sel_out.kappa = k; sel_out.Tp = Tp; sel_out.Bm = Bm; }
    }
  }
  KAPPA = (int)sel_out.kappa;
  sel_out.tmax = TMAX; sel_out.kchk = KCHK; sel_out.total = best;
  sel_constants();
}

#ifdef REPORT
#include <stdio.h>
#include <math.h>
int main(int argc, char **argv) {
  if (argc > 1) {   /* check mode: compare fexp/flog with libm and print lossq at a given Tp, Bm */
    double me = 0, ml = 0;
    for (double x = -740; x < 700; x += 0.0137) { double a = fexp(x), b = exp(x); double r = fabs(a - b) / b; if (r > me) me = r; }
    for (double x = 1e-300; x < 1e300; x *= 1.37) { double a = flog(x), b = log(x); double r = fabs(a - b) / (fabs(b) + 1e-300); if (r > ml && fabs(b) > 1e-3) ml = r; }
    printf("max rel err exp %.3e log %.3e\n", me, ml);
    return 0;
  }
  sel();
#ifdef COUNT
  printf("lossq calls %lld max k-loop %lld\n", cnt_lossq, cnt_kmax);
#endif
  printf("kappa %lld\n", sel_out.kappa);
  printf("Tp %lld Bm %lld tmax %lld kchk %lld total %.17e\n", sel_out.Tp, sel_out.Bm, sel_out.tmax, sel_out.kchk, sel_out.total);
  const big *o[9] = {&sel_out.B, &sel_out.c, &sel_out.cr, &sel_out.D, &sel_out.KD, &sel_out.pmax, &sel_out.e2max, &sel_out.seg, &sel_out.bmods};
  const char *nm[9] = {"B", "c", "cr", "D", "KD", "pmax", "e2max", "seg", "bmods"};
  for (int k = 0; k < 9; k++) { printf("%s 0x", nm[k]); if (!o[k]->n) printf("0"); for (int i = o[k]->n - 1; i >= 0; i--) printf(i == o[k]->n - 1 ? "%llx" : "%08llx", o[k]->l[i]); printf("\n"); }
  return 0;
}
#endif
```
