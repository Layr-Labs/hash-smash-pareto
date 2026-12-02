# SHA-256 r40: verified key matches and 34-bit table keys on the 989499b1 construction (a peephole rule, a straight-line pair-packed recovery, a stage-1 cascade, a pin tag, shared NOT records, a searched first block and one-MiB phase reuse)

This is a derivative of 989499b1-f63c-415a-82a7-7c4bcf652dfc (the author's published R40 entry, claim 123.898), itself a credited
derivative of 3763e810-51cc-469e-b9be-5b62fad98217 (the author's, claim 123.89902), of 5bb69188-d106-4efd-9207-49c38790e6bb, of f7cac32e-79e4-4861-bef5-5bb30f54c579,
of 854b9966-59f5-4949-a688-de3c502ea9c6 and, through them, of ca766f22-590b-42b9-9999-a51de66a7aab (the R40 entry on which that line was built), of a531b41b-1771-4cdb-99e0-f2d6ed1a725b and of
de42b4cc-7d45-4f4d-85bd-65fd00fad5aa. It keeps every component of 989499b1: the walk g, the first block B1, the pin tag of Section 10, the 43,288-record body (with the shared NOT records of Section 9 and the
peephole rule R1 of Section 11), the straight-line pair-packed recovery of Section 3.1, the stage-1 cascade, the DP pattern and the recovery screen of Section 3.4, the native machine prices and the premises H1 and H2.
The body stream, the recovery program and the cascade are byte-identical to those of 989499b1. It changes one thing, the handling of a key match of the table, and with it the size of the keys and the plan.

In 989499b1, as in every earlier entry of this line, the first table slot whose 48-bit key equals the key of a new distinguished point hands the run off to the recovery, and the recovery
ends the run whether or not the two trails merge. A false key match therefore ends the attempt, and its probability (6.48x10^-5 for 989499b1) is charged; the keys have to be long, 47.05 bits per slot.
In this package a key match is verified before any handoff (Section 2). The lane that found the match walks the matched slot's trail again from its start, as an ordinary lane of the batch,
and compares the distinguished point that it reaches with the 256-bit distinguished point of its own trail, which it keeps in its birth word. Equal points hand the two trails to the unchanged recovery.
Unequal points are a false match: the lane looks for the next matching slot and, when there is none, starts a new trail; the run continues with the table intact. A verification executes no operation of the ledger
beyond its event handling: it occupies a lane of the batch, so it replaces fresh evaluations by repeated ones. Section 4 charges that, the probability that a verification is still running when
the batch budget ends, and a cap of 256 verifications per attempt.

Because a false match no longer ends the run, the key is short: the 22 bits above bit 121 and the 12-bit window value, so that a slot holds one digit below 1 + 2976 x 2^22, 33.54 bits instead of 47.05.
The table of 812,928 bytes then holds 193,448 completed trails instead of 137,672, and the plan is optimised again (Tp = 2976, Section 2). The mean trail length L is shorter by about the same factor (2976/2127 = 1.40), which reduces the two largest losses
of the attempt: the probability of the detection delay is 8.18x10^-4 instead of 1.144x10^-3, and the recovery row of the ledger is 2.536x10^37 operations instead of 3.549x10^37. The false-key term disappears, and the verification terms add
3.2x10^-5 (Section 4). In this text "the predecessor" is ca766f22, as in the earlier entries. Sentences inherited from 989499b1 keep their wording, and in them "the previous entry" is 3763e810 (in a few inherited inventories "the predecessor" is a531b41b or de42b4cc, as stated there); the new sentences of this package name 989499b1. The author's published entries 989499b1-f63c-415a-82a7-7c4bcf652dfc (claim 123.898), 3763e810-51cc-469e-b9be-5b62fad98217 (claim 123.89902),
5bb69188-d106-4efd-9207-49c38790e6bb (claim 123.90048), f7cac32e-79e4-4861-bef5-5bb30f54c579 (claim 123.90390) and 854b9966-59f5-4949-a688-de3c502ea9c6 (claim 123.90513) have the same structure; none of them verifies a key match.
989499b1 is the direct predecessor of this package and is declared first in Section 8. The descriptions below of the components inherited from 989499b1 (the first four changes of that entry relative to 3763e810: the rule R1, the recovery program,
the cascade and the plan of its time) are kept with their numbers where the numbers are unchanged; the numbers of the plan are those of this package.

The components inherited from 989499b1 are, in its words: First, the circuit. A peephole rule R1 of the builder (Section 11) removes one record from some additions that start with a run of constant bits. The pin tag tau and the register-allocation
constants of the emitter were selected again for it (Sections 3.3 and 10). With these constants and the rules of Sections 9 and 11 the generic builder, without any of the
predecessor's constant-specific special cases and without its four-edit stream peephole, emits a 43,288-record kernel (33,727 XOR, 5,631 AND, 3,789 OR and 141 NOT records)
instead of the 43,302 records of 3763e810. Second, the recovery. The recovery program of 3763e810 was a loop of 406 records that executed 1,394 operations per paired step; the straight-line program of
1,150 records executes 1,093 operations per step (Section 3.1). The message expansion of the walk block is computed on pairs of words, so that every shift, xor and addition of the
expansion acts on four words at once; the loop, the loads and stores and the constant loads are gone; the first two steps, which have zero state words, and the constant part of the
expansion are specialised; and the program needs no zero clear. A static abstract interpretation of the program, run by the acceptance suite, proves for every clean input and every state reachable through the persistent calls that no addition carries across a 64-bit slot.
The persistent recovery also screens its distinguished-point test (Section 3.4): its outer implementation costs 21 operations per step. Third, the stage-1 filter (Section 3.4). The 20-bit pattern of the distinguished points is all ones, so that the filter is a chain of ANDs, and the filter is a cascade of three levels of
which only the first runs on every batch (10 operations per batch). The other two run when some lane passes the previous level; their executions are counted (5 operations per count, in scalar words), their budgets are charged
and the probability of exceeding them is added to the residual reserve (Section 4). Fourth, the plan, which this package changes as stated above. Section 3.3 charges the offline search for B1, tau and the allocator constants. Section 8 lists the material inherited submissions. No independence from
that work is claimed.

The live program computes

```
N = 57342576859576163773377775376614294277303 word operations
log2(N/2896) = 123.896884646247
time_log2 = 123.89689, rounded upward
peak = 1048576 bytes
```

The new result is a credited derivative of 989499b1-f63c-415a-82a7-7c4bcf652dfc. It is 0.001112156278703389 time bits below that entry's exact ledger (123.897996802526174), 0.002131158690529396 time bits below the exact ledger of 3763e810 (123.899015804938) and 0.009929232001005396 time bits below the
exact ledger of the entry ca766f22 (123.906813878248476). This is a bounded generic collision construction under H1, not a demonstrated full-width collision or a claim of a SHA-256 weakness. Four points differ
from the evidence level of the earlier entries and are stated again where they arise: B1, the pin tag and the other search-selected constants are stored advice of at most 256 bytes (Section 3.3); the embedded
C emitter source was edited and not recompiled by this submission (Sections 3.3 and 5.1), and its edits now add the rule R1 of Section 11 to the rule and the NOT record of Section 9, so its charged fuel and static
size are enlarged and not measured; the recovery program, the cascade counters and the recovery screen are executed only by the participant-run tests of Section 6 and priced under H2 (Section 5.1); and the verification of key matches (Section 2) is executed by the participant-run tests at the widths 16 and 256 and by the organizer's width-16 experiment, and its controller records are priced under H2 like the rest of the controller.

## 1. Target and relation

Target `sha256-r40-prefix-v1` (the Pareto lane `sha256`, round 40). The two colliding messages have 128 bytes each: M(x) = B1 || P(x), where B1 is the fixed 64-byte first block `0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000016066d6f0ad2` (stored advice; Section 3.3 charges its search) and P(x) is the 64-byte block of the 16 big-endian words W0..W15 below. With x a 256-bit integer and y0..y7 its eight 32-bit words (big-endian, y0 the highest),
- W0..W7 = the steering words 96e91339, a53ce266, 37ce2721, 546c92f5, 2a1db72b, 0c0e6f71, 86fe5156, ac627fc2 (8-digit hexadecimal; the steering is defined below),
- W8 = y0, W9 = y1, W(8+k) = y_k - K(8+k) modulo 2^32 for k = 2..6, and W15 = (y_7 XOR tau) - K15 modulo 2^32 with tau = 2768954d (Section 10).
FIPS 180-4 padding appends 0x80, 55 zero bytes and the 64-bit length 1024: the padded message is 192 bytes, three blocks. Block 1 is B1, block 2 is P(x), and block 3 is the same for every x. The target runs the steps 0 to 39 on each block: block 1 from the standard IV, giving cv1 = IV + (working state after step 39 of block 1) word by word; this chaining value is a constant of the program (`CV1` = 967e1169 cae08584 e7f93988 bcac923f 2fc6ab69 e0363db5 92c5e1f5 a8a30979); block 2 from cv1, giving cv2 = cv1 + s(x), where s(x) is the working state after step 39 of block 2; and block 3 from cv2. The digest is the result of block 3 with its feed-forward (`verifier/hash_functions.py:digest(M(x), "sha256", 40)`). The profile's message domain is "finite byte strings of bit length below 2^64"; a 128-byte string is in it.
The steering. Write a_i, e_i for the a and e words after i steps of block 2 (a_0, a_(-1), a_(-2), a_(-3), e_0, e_(-1), e_(-2), e_(-3) are the words of cv1 in the standard order). W0..W7 are the unique words for which the working state after 8 steps of block 2 is the fixed state (a_8, a_7, a_6, a_5, e_8, e_7, e_6, e_5) = (0, 0, 0, 0, 0, 0, -K9, K9 - K8) modulo 2^32, whatever x is. The four words a_4, a_3, a_2, a_1 follow backwards from this state by a_(t-3) = e_(t+1) - a_(t+1) + Sigma0(a_t) + Maj(a_t, a_(t-1), a_(t-2)) for t = 7, 6, 5, 4; then, for t = 0..7, T1_t = a_(t+1) - Sigma0(a_t) - Maj(a_t, a_(t-1), a_(t-2)), e_(t+1) = a_(t-3) + T1_t and W_t = T1_t - e_(t-3) - Sigma1(e_t) - Ch(e_t, e_(t-1), e_(t-2)) - K_t. Step 8 of block 2 then has T1_8 = (K9 - K8) + Ch(0, 0, -K9) + K8 + W8 = y0, so a_9 = e_9 = y0 and the walk starts from the fixed state that the program assumes. The program checks this indirectly (its netlist assumes the fixed state and is compared with the scalar walk computed from cv1 and W0..W7) and directly in the sandbox check of Section 6.
With a_i, e_i as above, T1_i the T1 of the step that produces them and W_j the schedule word of step j of block 2, and the fixed 32-bit polarity masks `QM = 0x87e59890` and `XM = 0xc59f7b7d`, f(x) is walk B (4684dfc2) with per-bit polarity-matched disjoint-support shears on Q and X: the eight words (listed in the order of their definitions) e_(40-3), e_(40-2), X = e_(40-5) + Ch(e_(40-2), XM, e_(40-4)) + W_38 (at bit j: `e_(40-2)[j] | e_(40-4)[j]` when `(XM >> j) & 1 == 1` and `~e_(40-2)[j] & e_(40-4)[j]` when `(XM >> j) & 1 == 0`; since `Ch(e2, e3, e4) = Ch(e2, XM, e4) + (e2 & e3 & ~XM) - (e2 & ~e3 & XM) mod 2^32`, the inverse adds `(e2 & e3 & ~XM) - (e2 & ~e3 & XM)`), T1_(40-4), Q = T1_(40-5) + Ch(a_(40-6) ^ a_(40-7), a_(40-8), QM) (at bit j: `~(a_(40-6)[j] ^ a_(40-7)[j]) | a_(40-8)[j]` when `(QM >> j) & 1 == 1` and `(a_(40-6)[j] ^ a_(40-7)[j]) & a_(40-8)[j]` when `(QM >> j) & 1 == 0`; since `Maj(a6, a7, a8) = Ch(a6 ^ a7, a8, QM) + (a6 & a7 & ~QM) - (~a6 & ~a7 & QM) mod 2^32`, the inverse adds `(a6 & a7 & ~QM) - (~a6 & ~a7 & QM)`), a_(40-6), a_(40-7), Y = e_(40-4) + W_39, as a 256-bit integer, most significant word first, in the order X, e_(40-2), Y, e_(40-3), T1_(40-4), Q, a_(40-7), a_(40-6): the permutation (6, 1, 7, 0, 5, 4, 2, 3) of the list bw = (e_(40-3), e_(40-2), a_(40-7), a_(40-6), Q, T1_(40-4), X, Y) of the base-source appendix, the order with no register move. The scalar walk `f_scalar`, the body and the recovery program use this order, and the low limb a_(40-6) carries the 20 bits of the DP test. These words determine s(x): the program's `enc_invert` recovers a_(40-5) = Q + (a_(40-6) & a_(40-7) & ~QM) - (~a_(40-6) & ~a_(40-7) & QM) + Sigma0(a_(40-6)), then a_(40-4), a_(40-3), a_(40-2), the T1 of steps 38 (= X + (e_(40-2) & e_(40-3) & ~XM) - (e_(40-2) & ~e_(40-3) & XM) + Sigma1(e_(40-2)) + K_38) and 39 and the whole state, by additions, subtractions and the round functions. The walk is g(x) = f(x) XOR q, q a fixed 256-bit mask (140 output planes that the generator leaves complemented; a NOT record on an output plane would cost one more record per plane).
So g(x) = g(y) gives s(x) = s(y), hence the same cv2, the same block 3 and equal digests. x != y gives M(x) != M(y), since x -> W8..W15 is a bijection (an XOR with a constant and a subtraction of a constant are bijections of the 32-bit words) and B1 is common. The attack outputs two distinct 128-byte messages with equal complete 256-bit digests.
The selftest (`python3 bssha.py --selftest`) compares the program with scalar g on 2,560 lanes, including all-zero and all-one inputs, checks four chained steps, checks the inverse on 10,000 random states, checks the recovery program and experiment digest network, and runs six width-16 search attempts. It also runs the independent ordinary builder and requires byte equality with the bounded emitter (`BoundedEmitter`, the Python builder that defines the body).



## 2. One attempt and its exact representation

The full-width plan has `Tp=2976`, `tmax=193448`, `KAPPA_256=48`,
`KR=1273/100`, `KEYH=22`, `VMAX=256` and `B=1323625150395642000000000000000000000`. B is an explicit attempt parameter.
The program recomputes every resource bound and independently certifies that B
suffices. It does not load a stored ledger or a research result file.

There are 256 lanes. A point is distinguished when its low 20 bits are all ones and
its next 102-bit window F is less than 2976. Its key is the pair `(H,F)`: the 22 bits H
above bit 121 (bits 122 to 143) and the 12-bit window value F (F < Tp < 2^12). Trail t
starts at `r+t mod 2^256`, from one fresh uniform r. No attempt restarts.

1. Advance all 256 lanes with the unchanged bit-sliced program. Process stage-1
   flags in increasing lane order. The stage-1 hit budget is checked before extraction.
2. On a DP of an ordinary lane, whose trail is t: increment the finished count, scan the
   trail slots in increasing order for the first slot s whose key equals the key of the DP,
   apply the capacity halt (finished count above tmax; the ledger includes `tmax+1` completed
   events), and store the key in slot t. If no slot matched, allocate the next trail number
   and restart the lane from `r` plus that number. If slot s matched, the lane becomes a verifier
   for t: its birth word receives the DP of trail t and t + 1 (the verifier state below),
   its trail field receives s, the verification counter (scalar word 9) is incremented, the run
   halts if it exceeds `VMAX`, and the lane restarts from `r+s`.
3. A verifier lane walks trail s again. The walk is deterministic, so the lane reaches the DP
   that ended trail s, at the length of trail s. On that DP (a verifier event) the lane compares
   the DP with its birth word. Equal values: trails s and t end at the same point, and the run
   hands (s, t) to the recovery. Unequal values: the match was false. The lane scans for the
   first slot after s, other than t, whose key equals the key of the DP of trail t; if there is
   one, the verification counter is incremented (with the same halt) and the lane walks that
   slot's trail from its start in the same way; otherwise it starts a new trail as in step 2,
   with a fresh birth word. A verifier event changes no slot and no finished count.
4. Every `2^48` batches, cut the ordinary lanes with age at least `c=ceil(48 L)`. Verifier lanes
   are not cut: a verifier walks a stored trail, which was not cut and so is shorter than
   `c+2^48`. The eighth cut halts. A stage-1, cascade, recovery-screen or verification budget
   failure, table full, failed recovery, and successful recovery all end the attempt.
5. When the batch budget is exhausted and some lane is a verifier, the run hands the pair
   (s, t) of the verifier lane of smallest index to the recovery; otherwise it ends.

The recovery of Section 3.1 is entered once: from step 3 with a verified match, or from step 5.

The key has unused encodings because `F<Tp`. Use the exact digit

```
digit = 1 + H*Tp + F
R = 1 + Tp*2^22 = 12482248705
block = digit[0] + R*digit[1] + ... + R^6*digit[6]
```

Legal key digits are 1 through R-1. Zero is the sole empty sentinel. Division
of `digit-1` by Tp recovers H and F exactly. All seven-digit combinations fit in
235 bits (`layout_for` takes the largest group of at most eight digits whose packed
value stays below 2^256). This is a bijection on the entire allowed domain, with no entropy or
randomness assumption. Equal digits are exactly equal keys.

The 193,711 slots include 256 initial trails, 193,448 completed trails, and
seven cuts. There are 27,673 consecutive 235-bit groups: 6,503,155 payload bits, 13 bits
of final-word padding, and a 32-byte guard word, totaling 812,928 bytes.
Each native access reads two aligned words and masks the selected group. Stores
preserve neighboring bits. The scanner takes a start index (register 13, moved from the
caller's register 103); a slot below the start index is not a match, and the second scan of
step 3 starts after s and is repeated after t when it finds t. The scanner may stop at the
next unused trail index, since every later slot is zero and a query digit is positive. Its
charged bound still scans the entire allocated capacity.

Verifier state. A lane's 32-byte birth word holds, for an ordinary lane, the batch in which its
trail started (below 2^121, so bits 236 and up are zero). A verifier lane for trail t holds there
the DP of trail t shifted right by 20 (its low 20 bits are all ones, like those of every DP) in
bits 0 to 235, and t + 1 in bits 236 to 253. The test of a DP's lane is one load, a shift right by
236 and a branch; the comparison of step 3 is a mask, a shift of the new DP, an XOR and a branch.
The cut test of an ordinary lane compares the batch counter with birth + c, so a verifier lane, whose
birth word is at least 2^236, is never cut, and the slice check needs no further test. Leaving the
verifier state writes a fresh birth word. No storage is added. (The Python mirror tests the verifier field
before it computes the age; the priced native test is the comparison with birth + c.)

## 3. Native instructions, controls, and ledger

Under H2, the machine is the predecessor's native 256-bit RAM with 884 data
registers and three pointer registers. The body has 43,288 native 32-bit records:
33,727 XOR, 5,631 AND, 3,789 OR and 141 NOT. A NOT record complements one plane (an XOR with the all-ones word,
the cost model's bitwise NOT) and uses the fourth value of the two-bit operation field of the record, which the
predecessor's encoder leaves unused; Section 9 states the rule that creates the NOT records. Every body record costs one word operation.
The body is the output of the generic builder for the constants of Section 1, the pin tag of Section 10 and the rules of Sections 9 and 11. None of
the predecessor's constant-specific code (the relocations of three additions, the
dispatch of four additions, the s23 schedule trick) and none of its four-edit stream
peephole is used. The bounded builder and the independent ordinary builder emit
byte-identical streams, and the stream hash and the 15 emitter metadata fields are pinned.
The fixed program has 20 live stage-1 polarity bits and every one is zero. The planes that the body leaves are the planes of g = f XOR q (Section 1); the filter, the key extraction and the recovery program act on g (the recovery program applies q), so q changes which points of the walk are distinguished and nothing in the filter.
The filter of this package is the cascade of Section 3.4: its first level is the AND of the first 11 planes, 10 operations on every batch, and its later levels run on some batches only and are separate rows of the ledger. The main loop costs three, so the charged per-batch total of the body row is 43,301 (43,288 + 10 + 3). The embedded generic function remains the reference for every other plan.
The shipped native executable/module occupies 188,801 persistent code bytes in the ledger and in the arena
(Section 7), which include the 64 bytes of B1. Those module bytes remain resident throughout the scored attack and are
the `code` row of the one-MiB arena in Section 7; they are inside, rather than in
addition to, the 1,048,576-byte peak. The organizer experiment source is executed
only by the isolated experiment runner and is not a second resident attack module.
The full-width search executes the 32-bit body records from the live arena
against that arena's register file. The projected experiment has a separate
checked fast mirror; it does not supply the full-width computation path.
The body stream SHA-256 is
`a237cb66e9b6e953592acf35d7374c5f560ef9ce5cba950fa57f4a97fcc992eb`.

The new routines use native 40-bit records: a four-bit opcode and three ten-bit
fields, with six zero reserved bits. The opcode order in the shipped assembler
is `set, add, sub, and, or, xor, shl, shr, lt, jz, jmp, load, store, ret,
jif, jabs`.
Jumps name an instruction index relative to the routine entry. `ret` branches
through pointer register P2 to the retained caller. Every argument move, the
set of P2, and the entry branch is charged. The four routine calls of an ordinary event require at most
15 caller operations (the scan call moves a third argument, the start index); the ledger reserves 16. A verifier calls the key conversion and the scan through two call sites of its own (8 caller operations per lookup, charged in the row `verify`). No return stack is allocated.

Generic SET uses the two source fields as one 20-bit literal. The table emitter
deliberately retains its ten-bit-chunk construction. JABS uses a 20-bit absolute
byte address, sufficient for this one-MiB image. Six call sites are encoded in
the retained controller allowance and executed by the interpreter: argument OR
moves, SET P2 to the continuation, and JABS to the routine. The continuations of
the four sites of an ordinary event enter the inherited controller flow; the two sites of a verifier (key conversion and scan, Section 2) return into the verifier path. The helper and caller register clobbers are
explicit: data registers 0..103 and P2 during table handling; input planes and
the main counter pointer survive.

Recovery uses the same generic opcode numbering. Bit 34 selects the counted
64-word recovery array for indexed loads/stores; bit 35 marks an immediate
arithmetic operand. JIF branches on a Boolean comparison result in register 127.
A tagged SET32 form has bit 39 set, a seven-bit destination, and a 32-bit literal.
It sets the word with that literal in bits 0..31 and 128..159. Every SET32 literal of the recovery has exactly this form, checked by the encoder; the pair constants and the slot masks are built from such literals by shifts and ORs in the initialization records. This structured native
immediate uses the inherited one-word SET price; it needs no separate literal
pool or software decoding. All other unused flag bits are zero. The straight-line recovery of Section 3.1 uses only the arithmetic, shift and tagged SET32 forms.

Every opcode other than `jz` costs one listed primitive operation. `jz` is
conservatively charged two: a zero comparison and a conditional branch.
Explicit comparisons followed by branches therefore receive no hidden discount.
The native instruction fetch/execute convention is inherited; no software
decoder runs in the priced path. `Arena.native_call` is the counted test interpreter.

Multiplication uses shift-and-add, bounded by 2,576 operations. Restoring division
uses 256 iterations, bounded by 4,112 operations. Its divisors are below `2^49`,
so no doubled remainder overflows a word. Constants are built from ten-bit
immediates. Group addresses are expanded into shifts and additions. There is no
multiply/divide primitive or excluded unpacking work.

The scan has 230 records, insertion 342, and key conversion 30, totaling 602
records and 3,010 bytes. Their scratch is registers 0 through 99. A def-use
check proves that the body reads only input planes or registers it has already
written, so handler scratch does not require a hidden zeroing pass.

With G groups, group size g=7, and the operation bounds above, the added charges are (per digit the scan executes at most 7 records besides the division, 10 operations with jz counted twice: the limit test, the comparison with the query, and for an equal digit the comparison with the start index and its branch, or one jump; the allowance is 12):

```
scan   = G*(g*(4112+12)+80)+40
insert = 4112+g*(4112+2576+16)+240
key    = 2576+40
event  = scan+insert+2*key+16
setup  = 5*table_words+10+2*added_code_bytes+100
```

H2 retains the old event bound. Stage-1 extraction costs at most 2,800
operations per hit, completed-trail handling 3,800 plus six per allocated slot and four for the test of the birth word that tells ordinary and verifier lanes apart (`VERIFY_TEST_OPS`),
slice checks 1,300, and cuts 4,200. These inherited handler/code envelopes are
kept explicitly. The arena model reserves their full code capacity and marks
that reserve with canaries; it does not present those canaries as executable
native instructions. Their source control flow is executable. The new table
routines and the straight-line recovery records are actual encoded instructions read from
the arena. The controller allowance of 989499b1, 1,313 records (the 1,277 records of the previous entry's ledger: the 20-operation filter, the three loop operations and 1,254 handler, setup and recovery-controller records; the filter is replaced by the 10-operation level 0 and 46 records are added: 16 and 20 for the levels 1 and 2 of Section 3.4, 8 for the recovery screen and its counter and 2 for the initialization of the level counters)
and 52 records for the verification of key matches (Section 2: the test of the birth word at a DP, 3; the comparison of a verifier's DP, 4; the start of a verification, the birth-word write, the trail field and the counter with its halt, 14; a refuted verification, the reconstruction of the DP of trail t, the key conversion and the scan with its start index through the two call stubs of the verifier (3 and 5 records), the test of the result against t and the repeated scan, the next walk or the fresh birth word, 21; the sweep of the birth words at the end of the batch budget, 10), 1,365 records in all,
remain a declared H2 accounting assumption, not a newly measured instruction listing.

The counter region has an 8,192-byte plane copy and 256 aligned 32-byte birth
words. Before recovery, the 2,048-byte recovery-array region holds 32 words of
trail IDs, eight 18-bit IDs per word, and 32 scalar words. The seed, next trail
index, the verification counter (scalar word 9) and all early-halt counters are authoritative values in that arena.
The live main batch counter uses a pointer register. Restart metadata work fits
inside the retained 3,800-operation event allowance. A bit-insertion loop needs
at most 2,560 operations, 256 reloads, and fewer than 984 other operations.
Slice checking can unroll eight birth tests: 32 blocks of at most 27 operations,
plus setup, remain below 1,300 (the comparison with birth + c exempts verifier lanes, Section 2). Cut processing is charged separately.
The ledger row `verify` charges, for each of at most VMAX counted verifications, a full event allowance (3,800 + 6 x 193,711 operations), two scans and two key conversions (the lookup of a refuted verification and its repetition after t) and 48 operations: the test of the birth word (4), the comparison (5), the start of the next walk with the birth-word write, the trail field and the counter (at most 16), the reconstruction of the DP of trail t (2) and the caller operations of the two lookups (16); with the event allowance this covers the verifier event and the work that the starting event adds. The row adds 256 x 8 operations for the sweep of the birth words at the end of the batch budget.

### 3.1 Persistent recovery

The recovery is a straight-line program of 1,150 records: 57 initialization records, which execute once, and 1,093 records, which execute once per paired step. The program of the previous entry was a loop
of 406 records that executed 1,394 operations per paired step. The straight-line block computes the function f of Section 1 (with the pin tag of Section 10) on two trails
at once; the eight polarity XORs of the controller (below) complete the scalar walk g = f XOR q. The eight words of the state are the registers `fin[0]` to `fin[7]`, in the order of Section 1 with the most significant word first: X, e_(40-2), Y, e_(40-3), T1_(40-4), Q, a_(40-7), a_(40-6) (word k is bits 32 (7 - k) to 32 (7 - k) + 31 of the 256-bit integer; this is the order of `f_scalar`, of the body and of the persistent chain test of Section 6, and the DP test reads the last word, a_(40-6), for the low 20 bits). A register has 256 bits; the two trails are its two 128-bit lanes; each lane has two 64-bit slots, A at bit 0 and B at bit 64. A word is canonical when it is a 32-bit value in the low half of its slot.
The program uses only the record kinds of Section 3 (xor, and, or, add, shl, shr and the tagged SET32 immediate): there is no load, store, jump or counter inside a step. Every constant is a register that the
initialization records set once and that no record of the step writes (K10..K33 in registers 64..87, the offsets -K10..-K15 in 32..37, the tag tau in 39, the masks in 0, 40 and 41, W_7 in 42, the constants of the last
steps in 13, 14, 16, 18, 23 and 29, and the constants of the expansion below).

Message expansion on pairs. For k >= 0 let P_k = (W_2k, W_2k+1) and U_k = (W_2k+1, W_2k+2), each word in the slots A and B of both lanes. The expansion W_t = sigma1(W_(t-2)) + W_(t-7) + sigma0(W_(t-15)) + W_(t-16)
has only the lags 2, 7, 15 and 16, so the words 2k and 2k+1 do not depend on each other, and

```
P_k = sigma1(P_(k-1)) + U_(k-4) + sigma0(U_(k-8)) + P_(k-8)        (k = 8..19, sums modulo 2^32 in every slot)
```

A pair register is rotated by duplication: the register ORed with itself shifted left by 32 holds each word twice in its slot, a rotation is one shift right of that register, and the shift-right term of sigma uses the
unduplicated register, whose upper half is zero. A sigma is two operations of duplication, five of shifts and xors, and one mask to the low 32 bits of every slot (8 operations for four words). The mask is needed because a shift
right moves the low bits of the next slot into the top bits of a slot; with it, every term of a sum is canonical. U_j is built from P_j and P_(j+1) by two shifts by 64, two masks (one for the A slots, one for the B slots; they also
remove the words that cross from the second lane into the first) and one OR: 5 operations, for j <= 15 only (the later odd-numbered words are the B slots of P_j and are shifted right by 64 where a step uses them). A pair sum has three additions
and one mask (P_19 has no mask: nothing duplicates it, only its low 32 bits per slot are consumed, modulo 2^32, and the controller and the head canonicalize the live outputs). The expansion costs 257 operations: 16 for each of the pairs 8, 9 and 10, 25 for each of the pairs 11 to 16, 20 for each of 17 and 18 and 19 for P_19.
The pairs 8, 9 and 10 meet, besides the pins, only the constant words W_0..W_7: their constant terms sigma0(W_(t-15)) + W_(t-16) are computed by the generator and set by initialization records, which saves a sigma0 and an addition in each of the three.

The head, the rounds and the tail. The head turns the eight stored state words into the pair registers P_4..P_7 and U_3..U_6 (U_3 = (W_7, W_8) uses the constant W_7 held in a register): six additions of the offsets -K10..-K15 with six masks, one XOR with tau for the
word of y_7 (Section 10), eight shifts by 64 and eight additions that place the second word of each pair: 29 operations. The state after step 9 is (a, y0, 0, 0, e, y0, 0, 0) (Section 1): 16 operations compute a and e from y0 and y1. Steps 10 and 11 omit the operations on the
zero words (25 and 28 operations); steps 12..33 cost 30 operations each (a sigma of e, 7; a sigma of a with its mask, 8; Ch, 3; Maj in the ping-pong form of the predecessor, 3; seven additions, the constant K coming from its register; two masks); the tail of 77 operations computes the
last six steps' e-chain, the shear words and the shifts of the odd-numbered words. The total is 29 + 16 + 257 + 53 + 661 + 77 = 1,093 (661 = 22 x 30 + 1 shift). Every value that lives across several operations has its own register (the temporaries T0, T1, E0 and the sum registers are reused only after their last use; the outputs are written to
the registers that the next head reads), so there are no register moves.

Carries and junk. Bits above bit 31 are left in several registers (a sum is masked only where a word is duplicated or output). `recovery_slot_audit` (recovery_native unit) interprets the straight-line program over sets of bits that may be one. For every addition it
propagates, bit by bit, whether a carry can reach bit 64, 128 or 192, the boundaries of the slots; it reports any such addition and every duplication (shift left by 32 of a rotation operand) whose source is not canonical. The input sets of a step are the output sets of the previous step after the
polarity XOR and the mask of the first two words, iterated to a fixed point; the clean inputs of the first call are included. A clean input has its two words in the bits 0..31 and 128..159 (the slots A of the two lanes) and zeros elsewhere, the slots B included. The audit resets every register other than the eight state registers to its initial abstract value at each iteration; this is justified by the def-use property of the straight-line program, which writes each scratch and sum register before its first read in a step and writes the constants only in the initialization. The audit reports no hazard. As a negative control the acceptance gate replaces the first mask after a sigma by a copy: the audit then reports hazards (6 of them). The same replacement of each one of the 32 pair-expansion masks (the records `&` with the right operand 40) is reported every time; the author's probes ran it once for each mask, outside the acceptance suite, because one audit takes about two seconds. The audit proves that the arithmetic of one step is slot-exact for every clean input (canonical words in the low halves of the slots) and for every state that the persistent calls can reach (the fixed point above); the proof covers two classes of inputs, the clean inputs (the words in the slots A, zeros elsewhere) and the persistent inputs that the fixed point allows, which can carry bits above bit 31 in the registers that the controller does not mask, and it makes no statement about other patterns of upper bits. The functional claim, that the program computes g, is the one of the tests below.

Per step outside the program. The controller applies the polarity XOR to the eight output registers (8 operations), two ANDs canonicalize the first two output words before the next head duplicates them (the other six inputs are canonicalized inside the head), the DP screen costs 5
operations (Section 3.4), three operations count down to the next checkpoint and three are the loop: 21 in all, exactly the charged allowance `RECOVER_EXTRA`. Nothing is cleared between steps. The screen reads the retained register `alive20` (register 137, the scalar slot 9 of the recovery phase), which holds `alive << 20` for the active-lane mask `alive` of the lanes that have not reached a DP. The Python mirror recomputes the active mask and its shift at every screen call; under H2 the native controller retains `alive20`, initializes it with one shift left by 20 of the inherited active-lane mask (which the full test already needs), and rewrites it only at the at most two moments when a lane reaches its first DP, by one shift of the updated mask. One `set` record clears the counter register 136 (slot 8, Section 3.4). These records belong to the recovery controller of the inherited allowance (`RECOVERY_CODE`, 94 records) and their execution to the fixed 600-operation allowance, together with the other endpoint updates and the initial constants; `DP_EXTRA_CODE` holds only the screen (5 records) and the counter update (3). The 57-record initialization executes once. The actual encoded recovery records execute against the arena's register file, including persistent state across successive calls; the persistent chain of Section 6 checks the whole step against the scalar walk.

Pass 1 advances both trails until their first DPs, for at most `cr=ceil(KR L)`
steps. It stores both states at every multiple of D. States after a lane's first
DP are never read. Checkpoint record zero holds the starts. For k noninitial
records, `floor(cr/D)<=k`; the smallest feasible stride is
`D=floor(cr/(k+1))+1`. Thus

```
cr = 22743376863362875083421322415818262
kchk = 15454
D = 1471586985659196058454954540008
```

Pass 2 aligns the longer trail using its checkpoints, binary-searches the last
unequal aligned checkpoint pair, and advances the final interval to the first
merge. Fourteen binary-search probes, an initial comparison, and a final lookup
give at most 16 probes. Each replays fewer than D steps; the last interval costs
at most D. The bound is `cr+17*D` paired calls, `80*kchk` checkpoint work,
`16*100` probe work, and `600+57` fixed operations. The 21 outer operations are charged at each of the `cr+17*D` paired calls, which covers pass 2: the alignment replays and the probes (at most 16 of fewer than D steps) need only the 8 polarity XORs, the 2 limb masks and the 3 loop operations (13), and the final interval (at most D steps) also compares the two lanes after every step (8 copies of the previous outputs, 8 shifts by 128, 8 XORs, 7 ORs, one mask, a comparison and a branch: 34 operations), 47 in all; the outer work of pass 2 is at most `16 D x 13 + D x 47 = 255 D`, against the `17 D x 21 = 357 D` charged, and the comparison at a probe and the reads of the checkpoints are in the `16*100` probe work (the stores of pass 1 are in the `80*kchk` work). The returned predecessors are
distinct and their next walk values agree. Cap failures terminate. The recovery is entered only with a verified key match or with the pending verification at the end of the batch budget (Section 2); every recovery exit is terminal.

### 3.2 Complete integer ledger

| Item | Word operations |
| --- | ---: |
| advice_search | 1208925819614629174706176 |
| cuts | 29400 |
| dp_slow | 1995459243230232722925912536465 |
| events | 225575075430 |
| main | 57314292637281694242000000000000000000000 |
| offset_search | 461900436782186496 |
| radix_events | 154978681818828 |
| radix_setup | 133150 |
| recovery | 25363990740120656697886373100301453949 |
| selector_search | 114560315521236992 |
| setup | 200309477 |
| slices | 6113199530639457890402600 |
| stage1_hits | 256237204972258002305571204756800 |
| stage1_l1 | 2912477338963748599784875904530920448 |
| stage1_l2 | 7495982713588465942228658066885940 |
| verify | 410451825152 |
| Total | 57342576859576163773377775376614294277303 |

All rows are recomputed by `--ledger` from the emitted programs and live plan.
`EXPECTED_N` is an assertion oracle only. No row or total is loaded from saved
research output. Exact integer-power comparison gives
`2^12389688 * 2896^100000 <= N^100000 < 2^12389689 * 2896^100000`.

### 3.3 Setup and preprocessing

The embedded normative C emitter is the predecessor's source (27,033 bytes, SHA-256
`0838d00e6b24114617a61f90592b5f0b7232bc986d8106e345f5270e620672fa`) with the textual edits of the diff below: 28,116 source bytes, SHA-256
`7c1a64809a241c47eddca826f1cef45d5622747b02cadfd9bb91686faa3c2b06`. The edits are constants (the array sizes NMAX, NREC and AH, the eight steering
words PW, the two shear masks, the pin tag word TAU7, the declared state size, and five register-allocation constants of the emitter (four of them changed): the
register word excluded from the pending-target preference, now 10 instead of 8; the word
reserved by the second preference, now 14 (14 in the predecessor); the distance threshold
of that reservation, now 900 instead of 1800; the use-count limit, now 2 instead of 3; and the
distance threshold of the shear test, now 900 instead of 1800) and the removal of the
predecessor's constant-specific code: the relocations of three additions, the dispatch of four
additions to the two-operand constant add, and the s23 schedule trick. The generic
two-operand-plus-constant path now serves every addition of two variable words and a
constant. The edits also add the rule of Section 9: the record kind `~` in `emit` and `mk` (the gate
kind 3, counted among the XOR records and written with the value 3 of the two-bit field), the four lists
CNF, CNG, CNW and CEV of 32 words, the loop at the start of `t1hg`, the use of CEV in the Ch AND, the reset of
CNF and CNG in `trace`, and the declared state size `sz_state` (28,928 plus the 512 bytes of the four lists), and the rule R1 of Section 11: the functions `mk_exists` and `xor_plain` and the
branch of the start column of `adduc`, which replaces the three records of a mixed-polarity OR by two when the conditions of Section 11 hold. The edited C source was not
compiled or executed by this submission and no WebAssembly toolchain was used. The body is
defined by the Python bounded builder and the independent ordinary builder, which the checks of
Section 6 execute; the equivalence of the edited C text with them rests on the line-by-line
correspondence of the edits shown below, not on a measurement.

```diff
--- predecessor GEN_C
+++ this package GEN_C
@@ -2,2 +2,2 @@
-#define NMAX 43836
-#define NREC 43541
+#define NMAX 43583
+#define NREC 43288
@@ -17 +17 @@
-static u32 TB[11][32],FG[32],TT[32],UU[32],SG[32];
+static u32 TB[11][32],FG[32],TT[32],UU[32],SG[32],CNF[32],CNG[32],CNW[32],CEV[32];
@@ -29,2 +29,3 @@
-static const u32 PW[8]={0x3e73281cu,0x752d8ed2u,0xad19eff1u,0x7250fcebu,0xd4095422u,0x44fdb519u,0x43f22c5bu,0xd8d6aac4u};
-static const u8 AH[56]={0};
+#define TAU7 0x2768954du
+static const u32 PW[8]={0x96e91339u,0xa53ce266u,0x37ce2721u,0x546c92f5u,0x2a1db72bu,0x0c0e6f71u,0x86fe5156u,0xac627fc2u};
+static const u8 AH[58]={0};
@@ -34,2 +35,2 @@
-if(op!='^'&&op!='&'&&op!='|'){err=17;return;}
-u8*r=code[kk++];u32 opc=op=='^'?0u:op=='&'?1u:2u,w=opc|(d<<2)|(a<<12)|(b<<22);
+if(op!='^'&&op!='&'&&op!='|'&&op!='~'){err=17;return;}
+u8*r=code[kk++];u32 opc=op=='^'?0u:op=='&'?1u:op=='|'?2u:3u,w=opc|(d<<2)|(a<<12)|(b<<22);
@@ -37 +38 @@
-if(op=='^')n0++;else if(op=='&')n1++;else n2++;
+if(op=='^'||op=='~')n0++;else if(op=='&')n1++;else n2++;
@@ -41 +42 @@
-static int okp(u32 r,int sh,u32 id){u32 w=r>>5,in_pb=(pb[w]>>(r&31))&1u;return sh?(in_pb&&w>=9u&&(w!=14u||id+1800u<oid[0])):!in_pb;}
+static int okp(u32 r,int sh,u32 id){u32 w=r>>5,in_pb=(pb[w]>>(r&31))&1u;return sh?(in_pb&&w!=10u&&(w!=14u||id+900u<oid[0])):!in_pb;}
@@ -46 +47 @@
-if(sh){PICK((w>=9u&&w<16u&&(w!=14u||id+1800u<oid[0]))?(fb[w]&pb[w]):0u)}
+if(sh){PICK((w>=8u&&w<16u&&w!=10u&&(w!=14u||id+900u<oid[0]))?(fb[w]&pb[w]):0u)}
@@ -82 +83 @@
-int sh=(uses[id]<=3&&id+1800u<oid[32]&&want<0),hi=0;
+int sh=(uses[id]<=2&&id+900u<oid[32]&&want<0),hi=0;
@@ -92 +93 @@
-emit(op==0?'^':op==1?'&':'|',(u32)dst,rx,ry);
+emit(op==0?'^':op==1?'&':op==2?'|':'~',(u32)dst,rx,ry);
@@ -122,0 +124,15 @@
+static int mk_exists(u32 op,u32 x,u32 y){
+if(NODE(x)>NODE(y)){u32 t=x;x=y;y=t;}
+u32 a=NODE(x),b=NODE(y);
+if(b<=nin){u32 ck=(op+1)|(a<<2)|(b<<11);for(u32 cs=(ck*2654435761u)>>22;cse_k[cs];cs=(cs+1)&1023u)if(cse_k[cs]==ck)return 1;return 0;}
+for(u32 d=0;d<(rn<8?rn:8);d++){u32 p=(rn-1-d)&7u;if(recent[p].op==op&&recent[p].a==a&&recent[p].b==b)return 1;}
+return 0;
+}
+static int xor_plain(u32 x,u32 y){
+if(!NODE(x)||!NODE(y)||NODE(x)==NODE(y))return 0;
+u32 gx[3],gy[3];int hx=gate_of(x,gx),hy=gate_of(y,gy);
+if(hx&&gx[0]==0&&(NODE(gx[1])==NODE(y)||NODE(gx[2])==NODE(y)))return 0;
+if(hy&&gy[0]==0&&(NODE(gy[1])==NODE(x)||NODE(gy[2])==NODE(x)))return 0;
+if(hx&&hy&&gx[0]==0&&gy[0]==0&&(NODE(gx[1])==NODE(gy[1])||NODE(gx[1])==NODE(gy[2])||NODE(gx[2])==NODE(gy[1])||NODE(gx[2])==NODE(gy[2])))return 0;
+return !mk_exists(0,x,y);
+}
@@ -246,2 +262 @@
-if(cid==20u||cid==23u||cid==24u||cid==27u){add2c(AW[0],AW[1],out,cv);last_cv=0;for(int i=0;i<32;i++)X2[i]=out[i];return;}
-if(cid==16u||cid==18u||cid==22u){u32 rem=cid==18u?0u-K[17]:cid==22u?4u-K[19]:6u-PW[7]-K[23];add2c(AW[0],AW[1],X2,cv-rem);last_cv=rem;constw(KW,rem);add(X2,KW,out);return;}
+{add2c(AW[0],AW[1],out,cv);last_cv=0;for(int i=0;i<32;i++)X2[i]=out[i];return;}
@@ -339 +354,3 @@
-out[k]=XOR(u[k],c)^1u;Ucs=OR(u[k],XOR(A[k],c));
+u32 s0=XOR(u[k],c);out[k]=s0^1u;
+if(NODE(u[k])>nin&&NODE(A[k])>nin&&NODE(c)>nin&&NODE(u[k])!=NODE(A[k])&&NODE(u[k])!=NODE(c)&&NODE(A[k])!=NODE(c)&&(u[k]&1u)==1u&&((A[k]^c)&1u)==0u&&xor_plain(A[k],c)){u32 t2=mk(0,A[k],s0);Ucs=mk(1,u[k],t2)^1u;}
+else Ucs=OR(u[k],XOR(A[k],c));
@@ -359 +376,4 @@
-for(int j=0;j<32;j++)FG[j]=XOR(f[j],g[j]);u32 has_h=0,ch1=0,has_ch1=0;for(int j=0;j<32;j++)if(NODE(h[j]))has_h=1;
+for(int j=0;j<32;j++){CEV[j]=e[j];CNW[j]=0;if(j!=1&&NODE(e[j])>256u&&NODE(f[j])&&NODE(g[j])&&((e[j]^f[j]^g[j])&1u)){
+if(CNF[j])FG[j]=XOR(CNF[j]^((f[j]&1u)^1u),g[j]);else if(CNG[j])FG[j]=XOR(f[j],CNG[j]^((g[j]&1u)^1u));
+else{FG[j]=XOR(f[j],g[j]);CNW[j]=mk(3,e[j],e[j]);CEV[j]=CNW[j]^((e[j]&1u)^1u);}}else FG[j]=XOR(f[j],g[j]);}
+for(int j=0;j<32;j++){CNG[j]=CNF[j];CNF[j]=CNW[j];}u32 has_h=0,ch1=0,has_ch1=0;for(int j=0;j<32;j++)if(NODE(h[j]))has_h=1;
@@ -361 +381 @@
-for(int j=0;j<32;j++)UU[j]=(j==1&&has_ch1)?0:XOR(hg[j],AND(e[j],FG[j]));
+for(int j=0;j<32;j++)UU[j]=(j==1&&has_ch1)?0:XOR(hg[j],AND(CEV[j],FG[j]));
@@ -415,5 +435,4 @@
-static void trace(void){nn=1+nin;ncse=0;ahi=0;rn=0;for(int k=0;k<1024;k++)cse_k[k]=0;for(int k=0;k<16;k++)WCV[k]=0;
-for(int k=0;k<8;k++)for(int b=0;b<32;b++)Y[k][b]=inp(32*(7-k)+b);for(int i=0;i<16;i++)wmsg(i,W[i]);for(int i=0;i<10;i++)for(int j=0;j<32;j++)V[i][j]=ZERO;
-for(int j=0;j<32;j++)V[0][j]=V[4][j]=Y[0][j];constw(V[7],0u-K[9]);constw(V[9],0u-K[9]);for(int i=9;i<RND;i++){if(i>=16){if(i==19){wstep(19);wstep(21);
-add3m(W[8],3,WS[0],0,W[21],4,WS[7],2,0,0,0);WCV[7]=4u-K[23];}else if(i==23){for(int b=0;b<32;b++)W[23][b]=WS[7][b];}else if(i!=21&&i!=32){wstep(i);if(i==31)wstep(32);}}if(i<RND-6){
-if(i>=10&&i<16)rnd(Y[i-8],0,0,0);else if(i==23){constw(Wt,4u);rnd(Wt,W[23],WS[7],WCV[7]);constw(KW,WCV[7]);add(WS[7],KW,W[23]);}else{constw(Wt,K[i]);rnd(Wt,W[i],WCV[i&15]?WS[i&15]:0,WCV[i&15]);}}}
+static void trace(void){nn=1+nin;ncse=0;ahi=0;rn=0;for(int k=0;k<32;k++)CNF[k]=CNG[k]=0;for(int k=0;k<1024;k++)cse_k[k]=0;for(int k=0;k<16;k++)WCV[k]=0;
+for(int k=0;k<8;k++)for(int b=0;b<32;b++)Y[k][b]=inp(32*(7-k)+b)|(k==7?((TAU7>>b)&1u):0u);for(int i=0;i<16;i++)wmsg(i,W[i]);for(int i=0;i<10;i++)for(int j=0;j<32;j++)V[i][j]=ZERO;
+for(int j=0;j<32;j++)V[0][j]=V[4][j]=Y[0][j];constw(V[7],0u-K[9]);constw(V[9],0u-K[9]);for(int i=9;i<RND;i++){if(i>=16){if(i!=32){wstep(i);if(i==31)wstep(32);}}if(i<RND-6){
+if(i>=10&&i<16)rnd(Y[i-8],0,0,0);else{constw(Wt,K[i]);rnd(Wt,W[i],WCV[i&15]?WS[i&15]:0,WCV[i&15]);}}}
@@ -422 +441 @@
-for(int j=0;j<32;j++){u32 ab=XOR(V[0][j],V[1][j]);mj[j]=((0x74a40866u>>j)&1u)?OR(ab^1u,V[2][j]):AND(ab,V[2][j]);}addc(B_[T5],mj,B_[QQ],ONE);
+for(int j=0;j<32;j++){u32 ab=XOR(V[0][j],V[1][j]);mj[j]=((0x87e59890u>>j)&1u)?OR(ab^1u,V[2][j]):AND(ab,V[2][j]);}addc(B_[T5],mj,B_[QQ],ONE);
@@ -426 +445 @@
-for(int j=0;j<32;j++)TT[j]=((0x46eb57e6u>>j)&1u)?OR(B_[E2][j],B_[E4][j]):AND(B_[E2][j]^1u,B_[E4][j]);
+for(int j=0;j<32;j++)TT[j]=((0xc59f7b7du>>j)&1u)?OR(B_[E2][j],B_[E4][j]):AND(B_[E2][j]^1u,B_[E4][j]);
@@ -429 +448 @@
-for(int w=0;w<8;w++)for(int j=0;j<32;j++)outp(32*w+j,bw[PERM[w]][j]);}if(ahi!=56)err=19;}
+for(int w=0;w<8;w++)for(int j=0;j<32;j++)outp(32*w+j,bw[PERM[w]][j]);}if(ahi!=58)err=19;}
@@ -442 +461 @@
-info.sz_state=28928;
+info.sz_state=29440;
```

The charged fuel upper bound is 99,747,938 operators, at two word operations per operator
plus one under H2: the bound of ca766f22, 89,747,938 operators, plus 10,000,000 for the code that the emitter gains (Sections 9 and 11). This is the bound of 3763e810, unchanged: the code of Section 11 is charged inside its 10,000,000 operators and adds only the 300 static instructions below to the 10,708 of 3763e810. The predecessor measured 88,683,456 fuel units
for the unedited source (Ubuntu clang 18.1.3, `-Os -ffreestanding -fno-builtin -nostdlib`,
`--target=wasm32`, LLD 22.1.2, Wasmtime 50.0.1, a 22,515-byte module with 9,708 static
instructions) over 174,430 builder calls; the charged static instruction count is raised
from 9,708 to 11,008: 1,000 for the code of Section 9 and 300 for the code of Section 11. The code that this package adds to the emitter executes more operators than the unedited source in these places, with their
multiplicities in one run of the two passes: the 32-iteration loop at the start of `t1hg` (27 calls per pass, 1,728 iterations) and the
32-iteration loop that shifts the lists after it (1,728 iterations); the reset of CNF and CNG in `trace` (64 iterations); the 141 calls of `mk` that create
NOT records in each pass (282 calls); the test of one tag bit in each of the 256 initializations of the planes of Y in each pass (512 iterations); three more comparisons in `emit` (the validation of the record kind, the choice of its code and the XOR/NOT counter of the metadata; 43,288 calls) and one more in `mk` (the choice of the kind passed to `emit`; at most 170,690 calls,
the builder calls of the two passes); and the attempts of the rule R1, one for each of the 27 calls of the column builder `adduc` in each pass (54 attempts), each of at most 1,000 operators (a bounded scan of at most eight nodes, a few comparisons and at most two calls of `mk`). Charging 100 operators to every loop iteration, 10 to every extra comparison and 4,000 to every created NOT record gives an estimate of at most
172,800 + 172,800 + 6,400 + 51,200 + 1,128,000 + 3,005,540 + 54,000 = 4,590,740 operators for these additions, against the charge of 10,000,000; the charge of 1,300
instructions covers the source text added. The other edits (constants, thresholds, deleted special cases) were not measured either. These charges, the operator count of the edited source and its static size were not
measured: they are assumptions inside H2, and the bounds stand conditional on them. The Python bounded builder reports 170,690 builder calls and 43,545 nodes for this
package (the predecessor's: 174,430 and 43,798), and the C emitter is expected to report the same
metadata fields, as the predecessor's did. This remains participant setup
accounting, distinct from the organizer's Python correctness experiments.

The emitter produces a temporary body image in the unused table
region. An eight-word unrolled copy relocates it to its final address. The live
`setup_bound` includes that copy, all starts, plane/birth clears, trail IDs,
scalar initialization, reloads, and phase work (782,838 operations in total). It is below the retained 813,600
fixed-setup allowance. The separate 133,150-operation radix setup charge remains
in full. Temporary body storage rounds to 173,152 bytes; setup peaks at 882,905
bytes including both temporary and final images, below one MiB. The setup storage of the ledger is 709,753 bytes: the code row 188,801,
the registers 28,384, the plane copy and birth words 16,384, the arrays 2,048, the two paddings 30 and 1, the static instructions of the emitter
(11,008 at 36 bytes: 396,288) and the scratch of the emitter (MAX_NODES 43,583, the declared state 29,440, the hint count 58, the constants 640 and 4,096: 77,817); the temporary body image adds 173,152 bytes.

The 1,641-build offset search and 407-build selector envelope of the predecessor remain
charged at `2^48` operations per build. The search for the first block is charged on top.

B1 is the 64-byte block whose words W0..W13 are zero and whose last two big-endian words are
W14 = 5638 and W15 = 1835993810. The pair identifies B1; it is not a count of candidates. It is the B1 of the previous entry 3763e810.

The search had four stages. Stages 1 to 3 are those of the previous entry and selected B1. Stage 1 enumerated 1.3x10^13 candidates (W14 fixed per pass, W15 over
all 2^32 values). A candidate costs one compression of its block, the steering of Section 1 and the
number Z defined next: a few thousand word operations (the cap used below is 2^20). The generic
builder derives eight constants of additions from the steering words W0..W7, the constants of the
schedule additions W16..W23 that contain only the fixed words W0..W7 as constant terms:
c16 = W0 + sigma0(W1), c17 = W1 + sigma0(W2) - K10, c18 = W2 + sigma0(W3), c19 = W3 + sigma0(W4),
c20 = W4 + sigma0(W5), c21 = W5 + sigma0(W6) - K14, c22 = W6 + sigma0(W7) - K15 and c23 = W7
(sigma0 is the schedule function; the terms -K10, -K14, -K15 appear in the additions that add the
word y - K directly, W17, W21 and W22; the other additions use the already built words). The additions
for c16..c22 have two variable words and the constant, the addition for c23 (W23 = c23 + sigma0(W8) +
W16 + sigma1(W21)) has three. The builder's two-operand-plus-constant addition starts with a run of
columns for the trailing zero bits of the constant, after a carry-in adjustment (the builder chooses
a carry-in j = 0 or 1 for the two-variable additions and j = 0, 1 or 2 for the three-variable one),
and those columns need fewer gates than the general columns. Define etz(c) as the largest trailing-zero
count of c - j modulo 2^32 over j in {0, 1} for c16..c22 and over j in {0, 1, 2} for c23, with tz(0) = 32,
and Z = etz(c16) + ... + etz(c23). Over 1.6 million random steered prefixes the exact size of the
generic builder of the predecessor (without the rule of Section 9) with polarity-matched masks was fitted by 43,625 - 2Z gates on average, with a residual
standard deviation of 13.6 gates (the author's measurement). Z is therefore only a heuristic for
choosing which candidates to build; it is cheap because it needs no circuit. Candidates with Z >= 50 were passed to stage 2 (3.2x10^6 of them).
Stage 2 built each such candidate exactly (3.2x10^6 builds, with the generic builder and the rule of Section 9; the shear masks are
set bit by bit by polarity matching during that run) and ran the allocator on it. A candidate was
eligible if the allocator needs no move record for it. Stage 3 chose the pin tag of the previous entry for the candidates of largest Z (13 candidates with Z >= 72, all 2^32 values of the tag for each of them); the candidate with Z = 77 (the B1 above) was among them
and its best pair there was a 43,302-record body.

Stage 4 (this package) repeats the choice of the tag for the B1 above with the rule R1 of Section 11 in the builder, and chooses the allocator constants for the chosen pair. For a given tau the number of NOT records that the rule of Section 9 creates
is a function of the tag words of the walk and of fixed masks, one for each call of the Ch step, that say at which bits e is a gate signal and f and g are not constants (the masks do not depend on tau). A word-level simulation of the 27 calls of the Ch step on 32-bit tag words with these masks
(the author's tool; it is not part of the program, and no claim about the selected body rests on it) gives that number as a prediction; it agreed with the exact builder on 16 random pairs checked before the run. The prediction only decides which pairs are built exactly: the size of every selected body is the exact one, and no claim is made that the screen is complete.
All 2^32 values of tau were simulated; every value with a predicted number of at most 146 NOT records (7,638,276 pairs) was built exactly, with the generic builder, the rules of Sections 9 and 11 and shear masks set by polarity matching, and its gate count was recorded. The pair of smallest exact gate count
was selected: tau = 0x2768954d with 43,288 records (141 NOT, 289 mismatches of the rule of Section 9: 141 handled by a new NOT record and 148 by a NOT copy of an earlier call; 6 applications of R1); the next sizes are 43,289 (tau = 0xcd5c0062) and 43,291 (tau = 0xd4890502).
For the selected pair the allocator was then run with each of its 75,264 settings of the constant grid; 176 of them need no move record (so the number of records equals the number of gates), and the setting (excluded word 10, reserved word 14, thresholds 900 and 900, use limit 2) is one of them (no tie rule is needed for the claim: every one of the 176 settings gives a body with as many records as gates, and the tuple above is the one that the program contains). The allocator constants are therefore selected for the pair
and are part of the stored advice (they are literals of the emitters). An additional search over a second tag word (the tag of the word y_6, 540 values of that tag times 2^32 values of tau, 355,223 exact builds with at most 138 NOT records) found no body below 43,288 records among the pairs built, and its one equal body was not used. The pair (B1, tau) of this package is the pair of
smallest exact size among those built (43,288 records). The claim rests on that exact build, not on the heuristic or the simulation: the program rebuilds
the body and checks its size, stream hash and metadata at the start of every declared experiment run
(`bounded_check`), in the organizer's executor, and the participant checks of Section 6 ran the same
code. No claim is made that no smaller B1 or tau exists.

Charge. The ledger row `advice_search` is an aggregate allowance for this whole offline work. The
program writes it as 2^32 evaluations at `2^48` operations each, that is 2^80 operations; one unit
is not one tested B1. A direct bound that does not depend on the unit: at most 2^45 stage-1 screens
(this work, discarded and earlier runs included), each at most 2^20 word operations including
enumeration, scoring and bookkeeping, make at most 2^65 operations; at most 2^28 exact builds (all
runs included), each with its allocator at most 1.51x10^13 < 2^43.8 operations, make at most 2^71.8.
That per-build figure follows `search_envelopes`: one build and an allocator grid of 75,264 settings (75,265 runs in all), each
run at most 199,495,877 word operations (the emitter charge of this package, which bounds the builder
and the allocator work used offline), plus 2^20 operations for the compression and the steering, in
all 15,015,058,230,981 (75,265 x 199,495,877 + 2^20; about 1.5015x10^13), checked at twice its value against `2^48`. The simulations of the tag words (13 sweeps in stage 3, one in stage 4 and 540 in the second search, each of 2^32 values at most 3,270 operations: at most 554 x 2^32 x 3,270 < 2^53 operations) add less than 2^53. The total, below 2^65 + 2^71.8 + 2^53 < 2^72 operations,
is far below the 2^80 charged. Run inventory: stage 1 (1.3x10^13 screens in all), stage 2 (3.2x10^6 exact builds in each of two runs, without and with the rule of Section 9),
stage 3 (13 x 2^32 simulations of tag words, below 2^36, each of 27 rounds of at most 100 word operations and 19 schedule words of at most 30, 3,270 in all, below 2^12, so below 2^48 operations, and 2.79x10^6 exact builds),
stage 4 (2^32 simulations of tag words as in stage 3, 7.6x10^6 exact builds, and one 75,264-setting allocator grid), the second tag-word search (540 x 2^32 simulations, 3.6x10^5 exact builds),
the measurement sample of 1.6x10^6 exact builds, the earlier counter searches (about 10^8 exact builds)
and the allocator grids (a few hundred candidates, 75,264 settings each); all are inside the bound.
As a cross-check on the host, in machine instructions and not in model operations: all searches of this
work together (the earlier counter searches, the measurement sample of 1.6x10^6 exact builds and the searches of stage 4 included) used under 10^6 CPU-seconds, that is under 2x10^16 instructions at about 2x10^10 per
second per core (below 2^55, a vector instruction counted once), far below the 2^72 operations of the bound above, which prices the same work in model operations.
Total preprocessing is 1208926396075381678572291 operations, with upward-rounded `preprocessing_log2=68.50016`
(the base-2 logarithm of that total divided by C = 2896, rounded up at five decimals).

Stored advice. The advice counted here is every literal that the construction uses as data and that the offline search selected
or that follows from the selected block by fixed rules, whether or not the program could recompute it. The offline search is the search of this section (stages 1 to 4 and the grid scan of the allocator constants). The plan numbers of Section 2 (Tp, B and the other parameters of the attempt) are public parameters of the attempt, not outputs of that search: the program takes them as constants and recomputes the ledger and the probability certificate from them, so they are checked and not trusted. As an advice string it consists of: B1 (64 bytes); `CV1` (32 bytes,
one compression of B1); the steering words W0..W7 (32 bytes, the recurrence of Section 1); the shear masks QM and XM (8 bytes) and the
polarity mask q (32 bytes), both from polarity matching of the netlist built for those words and tau; the pin tag word tau of Section 10 (4 bytes, selected with B1): 172 bytes so far;
the five allocator constants above (five 32-bit words, 20 bytes, chosen for the pair in stage 4 from the grid scan); the output permutation of Section 1 (eight values below 8, one byte each: 8 bytes);
the array sizes NMAX and NREC and the hint count (three 32-bit words, 12 bytes); and the six folded constants of the initialization of the recovery program, the constant terms of its pairs 8, 9 and 10 (Section 3.1; they follow from W0..W7 by the schedule
recurrence; six 32-bit words, 24 bytes). The other literals of the recovery initialization are not additional advice: `P3`, `W_7`, tau, QM and XM repeat the words above, and the round constants K and the slot masks are fixed by SHA-256 and by the layout. In all this is 172 + 20 + 8 + 12 + 24 = 236 bytes, so `nonuniform_advice_log2_bytes=8` (256 bytes) bounds the
advice, with 20 bytes to spare; the stream hash, the emitter metadata
fields and EXPECTED_N are checks that the program compares with what it computes: none was chosen by search and none is advice. Counting the
advice changes no term of the ledger and no probability, table or recovery quantity; its search work is the `advice_search` allowance above.
B1's 64 bytes are the 64 bytes in the code row of the one-MiB peak; the other literals are encoded in instructions and emitter storage that the memory
ledger already counts (setup storage, retained code, the controller allowance of H2), so no separate 236-byte buffer exists. The offline search is not excluded from the memory bound. Its charged schedule is sequential and streaming, and every search of the run inventory above has that shape, a sequence of independent candidate evaluations of which only a small summary is kept:
stage 1 is a function of the counter and keeps the compression state, the 40 schedule words and c16..c23 (under 1 KiB of data), and the simulation of stage 3 keeps the 40 schedule words and the eight tag words of the state of one value of tau (under 1 KiB of data); a candidate with Z >= 50 is passed at once to stage 2, and a candidate with Z >= 72 also to stage 3, each of which is the emitter above (its allocator included), modified to take the steering words, the tag word, the hint-count check and the array bounds from the candidate (at most 44,500 records and 44,500 nodes, 5,781 bytes more than the arrays of the setup (4,864 for the record array, rounded to 32 bytes as in the setup, and 917 for the node array)) and to choose the two shear masks by polarity matching during the run; stages 3 and 4 evaluate the simulation of the tag words for one value of tau at a time, build a pair exactly at once when its NOT count is at most 141 (stage 3) or 146 (stage 4), and keep no list of pairs. Under H2 the baseline of this run is the setup storage of 882,905 bytes (above, temporary and final body images included; the offline run needs neither the final body image nor the retained arrays), and its charged peak, with the offline workspace added, is the sequential envelope stated below.
The datum carried from one candidate to the next in the search for B1 is the best eligible quadruple so far (counter, tau, size, Z: 28 bytes), and no survivor list is kept; the measurement sample and the allocator grids keep only running summaries (counts and sums by Z; the zero-move settings of one candidate), a few KiB. With the code and data of stage 1 and these summaries under 64 KiB, the peak of the sequential procedure is below 882,905 + 5,781 + 65,536 + 28 = 954,250 bytes, below 2^20 = 1,048,576 bytes, under H2 like the other storage.
The author's runs executed the same stages on many processes in parallel; the procedure above is their sequential composition (the same candidate sets and the same selection rule). A run of the stages 1 to 3 on one process with the stages connected by a pipe, over the pass W14 = 5638 (2^32 counters, 1,033 candidates with Z >= 50, one of them with Z >= 72: W15 = 1835993810, Z = 77), built 213,691 pairs exactly in stage 3, 6,479 of them eligible, and returned B1 and tau = 0xd4126032 with 43,302 records, the pair of the previous entry; stage 4 ran as 20 parallel parts of the 2^32 values of tau for that B1 (the union of the parts is the sequential enumeration) and returned tau = 0x2768954d with 43,288 records. No collision, near-collision or precomputed collision data is stored.

### 3.4 The stage-1 cascade, the DP pattern and the recovery screen

DP pattern. A value is distinguished when its low 20 bits are all ones (the previous entries used zeros) and its next 102-bit window is below Tp. The set of distinguished values has the same size, `Tp 2^(256-122)`, and the same shape, so Lemma 1 and
Lemma 2 of Section 4, which use only the size and the shape of the set and the independence of the values of a random function, apply unchanged, with the new halting budgets charged separately (Section 4); the pattern changes the filter and the points at which the trails end, and the level-2 prefix test keeps every DP of the new predicate. In the planes of g the low 20 planes are stored with polarity zero, so the lanes that are distinguished in the low 20 bits are exactly the lanes in which the AND of the planes 0..19 is one:
an AND chain of 19 operations replaces the OR chain and the complement (19 + 1). The key uses the window and the 22 bits above bit 121 (Section 2); the packed table and the recovery are those of Section 2 and Section 3.1. The DP test of the Python mirror and of the recovery is `x & (2^20 - 1) == 2^20 - 1`
and `(x >> 20) & (2^102 - 1) < Tp`.

Levels. A DP also has bits 32..121 equal to zero (its 102-bit window is below Tp < 2^12), so the 12 planes 32..43 of a DP are all zero. In the live program the pin vector is zero for all 256 planes (`Prog.pin` and `Engine.pin`): plane j holds bit j of the walk value g(x) of each lane without complement, for the planes 32..43 as for the planes 0..19, `lane_value` reads the same bits, and the cascade gate uses the same convention (`pin = [0] * 256`). The filter has three levels, and the priced schedule of one batch is the following.
Level 0 is the AND of the planes 0..10: 10 operations on every batch, charged in the body row with the three loop operations (43,301 = 43,288 + 10 + 3 per batch). The dispatch on its result stands where the predecessor's dispatch on the result of its 20-operation filter stood (`while hit` in `_search`); the inherited accounting of the main loop (Section 3: the main loop costs three) covers that dispatch under H2 (Section 5.1), as it covered the predecessor's, and this package changes neither its place nor its price. The dispatches after the levels 1 and 2 are new and are charged below.
Level 1 runs on a batch when some lane passes level 0 (for the 256 independent lottery draws of a batch the probability is p0 = 0.117530, the exact rational of Section 4 rounded; the number of live batches is bounded in Section 4): the counter operations (5, see below), the AND of the planes 11..19 into the level-0 accumulator (9 operations) and a test and branch on the accumulator (2): `CASCADE_L1_OPS = 16` operations and 16 records.
Level 2 runs when some lane passes all 20 planes (for the 256 independent lottery draws of a batch the probability is p1 = 2.4411e-04, rounded; the number of live batches is bounded in Section 4): the counter operations (5), the OR of the planes 32..43 (11 operations), its complement (1), the AND with the accumulator (1) and a test and branch (2): `CASCADE_L2_OPS = 20` operations and 20 records. A nonzero result is the hit mask of Section 3 and enters the hit handler as before.
A lane is a hit when it passes the three levels; the function `stage1` computes exactly that set and every DP is a hit, so the filter loses no event. `_cascade` is the semantic mirror of the schedule in the arena: it computes the hit mask with `stage1`, recomputes the prefix conjunctions to decide which levels the batch reached and updates the counters of those levels; the acceptance gate exercises it with crafted planes (the three levels, the prefix planes 32..43, plane 44 outside the filter and both budgets). Its statements are not the priced operations: the priced operations are those of the schedule above, as for the other controller paths under H2. The acceptance gates are evidence for the behavior of the mirror; the schedule is the H2 mapping and not an executed listing.

Counters. The counters of the levels are early-halt counters, and like the other early-halt counters of the arena (Section 3) their authoritative values are words of the scalar array: the slots 5 and 6. A counter operation is a load, an addition, a store, a comparison with the budget and a conditional branch: 5 operations. The constant one, the budget and the slot index are operands of the controller, as the operands of the three loop operations are (H2). The counter is updated and compared before the work of its level, so the invocation that crosses the budget executes only the counter operations and the run halts there; the ledger rows nevertheless charge one invocation more than the budget lets complete: `stage1_l1 = (l1max + 1) x 16` and `stage1_l2 = (l2max + 1) x 20`. At most one budget is crossed in a run and the run halts there; the hit and cut counters keep the convention of the predecessor (the allowances of 2,800 and 4,200 operations per counted event), and the guard that detects the crossing of one of them executes 5 operations, which the unused extra invocation of `stage1_l1` (16 operations) pays, because a run that halts on another budget has completed at most `l1max` level-1 invocations.
The budgets are `l1max = ceil(1.000001 B p0) + ceil(632 M / 2^11) + 64` and `l2max = ceil(1.000001 B p1) + ceil(632 M / 2^20) + 64`, with p0 = 1 - (1 - 2^-11)^256 and p1 = 1 - (1 - 2^-20)^256 exact rationals and M = c + 2^48 as in Section 4 (the second term bounds the replayed passes: 632 = 2 (60 + VMAX), the 60 replay windows of the collisions and at most VMAX = 256 verifier walks, Section 4), so the rows are worst cases. Outside the structural events charged in Section 4 (`P_60` and the root-event union), a counter exceeds its budget only if the fresh part exceeds its Chernoff threshold (probability below exp(-1000), `P_cascade` and `P_cascade2`) or the replayed part exceeds the simple replay bound (charged in `P_replay-simple`); these terms are added to the residual reserve. The certificate verifies the tail inequalities, and `plan` supplies the ceilings `l1max`, `l2max` and `dpmax` from the same formulas. A hit costs at most 2,800 operations (Section 3); the hit budget is Section 4's.

Recovery screen. The DP test of a paired step (Section 3.1) has two parts: the packed full test of the previous entry (20 operations: zero-prefix flags and less-than-Tp flags with guarded subtraction at bits 64 and 192) and a screen of 5 operations in front of it. A lane can be a DP only if the
low 20 bits of its last output word are all ones, so the screen masks that field (1), adds one to the field of each lane (1), which sets bit 20 exactly when the field was all ones, and ANDs the result with the active-lane mask shifted by 20 (1), then compares with zero and branches (2). The full test runs only when the screen fires; the number of firings is counted
(scalar slot 8) and the run halts when it exceeds `dpmax = ceil(4 cr / 2^20) + 64`. In the recovery phase the scalar slots of the arena are registers (`Arena.scalar` returns the registers 128 to 159 after the handoff), so the update of this counter is an addition, a comparison and a branch: 3 operations. The counter is updated and compared before the full test, so the firing that crosses the budget executes only the counter operations; a firing costs the full test (20) and the three counter operations: `DP_SLOW_OPS = 23`, and the ledger row `dp_slow` is `(dpmax + 1) x 23`. The controller keeps 8 more records for the screen and its counter (`DP_EXTRA_CODE`) and 2 more records than 3763e810 for the initialization of the level counters; this package adds the 52 records of the verification (`HANDLER_CODE` = 1,054). The bound on the number of firings is Section 4's.

## 4. Success probability

Heuristic H1 (model premise, Section 5). Let F be a uniformly random function from 256-bit values to 256-bit values and N = 2^256. Write A_F for the procedure with every evaluation of g replaced by an evaluation of F (lazy sampling), and P_F for its success probability over the fresh word r and over F. H1 states that the probability that the single attempt succeeds on the fixed target is at least P_F. The premise compares two success events; it is not a statement about the entropy of r or about the target as a random object, and it is declared, not proved. Lemma 2 below is a theorem about F with no premise: its inputs are Lemma 1 (a statement about g itself) and the lazy-sampling facts of Step 1 (statements about F, exact for the adaptive choices of the program: which trails finish, are cut or abort depend on earlier outputs). H1 enters only in the passage from A_F to the real attempt; its clause (d) (Section 5) says that g has the collision hazard that F has by construction. The numbers below are printed by `python3 bssha.py --details` (the function `_lossq`); the probability-certificate unit below recomputes them with its own copy.

Lemma 1 (a statement about g itself, no premise). A pair x != y of evaluated inputs on two different finished trails with g(x) = g(y) is output: both trails continue identically from g(x), so they end at the same DP with the same key; the lane of the later trail finds the slot of the earlier one (in the scan of step 2 of Section 2, or in a scan of step 3 after it has verified and rejected other matching slots), walks the earlier trail again from its start, reaches the same DP and hands both trails to the recovery (or the batch budget ends with that verification pending and that lane is the verifier of smallest index, so that step 5 hands the pair off); and
when both trails have length <= cr, pass 1 of the recovery (Section 3.1) records every D-th point of each walk and the terminal lengths l0, l1 <= cr, and pass 2 aligns the longer walk via its checkpoints and binary-searches the floor(min(l0, l1) / D) + 1 checkpoint intervals (at most 16 probes of < D steps) before stepping the two walks together for at most D steps to the first merge pair, found within cr + 17 D batches, provided that the firings of the recovery screen stay within `dpmax` and the verifications within `VMAX` (Sections 2 and 3.4; the crossing of these budgets, and a pending verification of a false slot at the end of the batch budget, are charged in Step 7). The returned pair satisfies g(x) = g(y) with x != y, so f(x) = f(y); the recovery checks equality before it returns.
The key determines F because F < 2976 < 2^12 and the low 12 key bits hold F. Two DPs with equal keys can differ only above bit 143. The lanes interact only through the table.
The stage-1 test loses no event. A key match without a merge does not end the run: the verification of Section 2 rejects it, and only a verified match, or the pending verification at the end of the batch budget, enters the recovery (Step 7 charges the verification).

Lemma 2 (for the random function F; no premise). Let LANES = 256, B batches, Q = 256 B evaluations, N = 2^256, theta = Tp / 2^122 = 1 / L, c = ceil(48 L), cr = ceil((1273/100) L), S = 2^48, M = c + S, N' = (1 - theta) N, q = Q / L = 189661.1728, tmax = 193,448, slots = tmax + 263 = 193,711, CMAX = 7, VMAX = 256 and p' = 1 / (Tp 2^22) = 1 / 12482248704. Let Pi_m = product from i = 0 to m - 1 of (1 - i/N'), PP = Q(Q - 1)/(2N'), and H = (Q(Q - 1)/2 + 2^18 Q)/N'. Let k = 192912 be the least integer with e^-q (e q / k)^k <= 2^-40, n2 = k + 263, p = e^(-c/L), and p2 = e^(-(c-1)/L) (1 + (c - 1) theta / (1 - theta)). Let F be uniformly random on 256-bit values and P_F the success probability when every evaluation of g is replaced by lazy sampling from F. Then
    P_F >= 1 - P_coll - P_delay - P_own - P_long - P_age - P_rec - P_dist - P_cut - 2^-40 - P_verify - P_table - P_tiny,
where P_coll = Pi_Q e^(X1) / (1 - kQ/N') carries the factor e^(X1) of the verifier walks and P_verify = P_verify-end + P_verify-chain + P_verify-tail (Step 7), and the component bounds for the present plan have the following approximate values (`verify_fresh` is the part Pi_Q (e^(X1) - 1) / (1 - kQ/N') of P_coll).
These rounded planner values are descriptive; the outward-rounded certificate
below decides feasibility.

| Component | Bound |
| --- | ---: |
| P_rec | 4.031186069549e-05 |
| cut_halt | 1.041242848497e-05 |
| delay | 8.176507118013e-04 |
| finished_count | 9.094947017729e-13 |
| misc | 8.077949090331e-28 |
| no_collision | 6.090872394520e-01 |
| partner_cut_trail | 6.792395612227e-20 |
| partner_own_trail | 5.228205265109e-06 |
| rest_of_path | 2.592111604995e-06 |
| table_capacity | 1.558109622070e-16 |
| too_old | 3.462278628288e-20 |
| verify_chain | 2.722763757960e-06 |
| verify_end | 2.445470951528e-05 |
| verify_fresh | 9.386755962674e-06 |
| verify_tail | 1.856471626148e-16 |

Step 7 derives every component and proves that the remaining tails (the stage-1 hit tail, the three replay tails, the two fresh-batch tails of the cascade levels and the tail of the recovery screen) fit together inside the charged `2^-90` reserve. the probability-certificate unit below evaluates each component with outward rounding.
The numbers are printed by `python3 bssha.py --details` (the function `_lossq`) and the probability-certificate unit below recomputes the whole bound in exact rationals and 60-digit decimals (`probability_certificate`, outward rounding) and asserts the result >= 0.39: P_F >= 0.390000001000 (the program's float value, planned at the target 0.390000001, is 0.39000000100000165). B is a fixed multiple of 10^21; the certificate proves sufficiency without claiming global minimality. H1 (Section 5) states that the real attempt succeeds at least as often as A_F; H2 separately covers resource accounting.

Proof.
Step 0 (notation). A trail is the run of evaluations of one lane between two restarts; a(t) is the number of earlier evaluations of the trail of t (its age); the length of a trail is its number of evaluations. A trail is finished when an evaluation returns a distinguished point (DP; that evaluation is its last), cut when a slice check restarts it at age >= c, open when the halt comes first. Every length is at most M, and a trail of length at most c is never cut. An evaluation is fresh when its input has not been evaluated before. A collision is a fresh evaluation whose value equals an earlier value (an earlier output or a start). The starts r + t' (t' < 2^18) differ from every value the run produces except with probability Q 2^18 / N (r is uniform and independent of F); this event is excluded below and charged in P_tiny, so a non-fresh evaluation exists only after a collision on its trail or in the walk of a verifier lane, which repeats a stored trail from its start (Section 2, step 3).

Step 1 (lazy sampling with a lottery). Realise F by independent uniform values V_1, V_2, ...: the t-th evaluation returns V_t if it is fresh and the value stored for its input otherwise. This is the lazy sampling of F for every adaptive choice of the points. Put xi_t = 1 when V_t is a DP. The xi_t are independent Bernoulli(theta), one per evaluation index, fresh or not; given all of them the V_t are independent and uniform on their class (the theta N DP values, or the N' other values). Index t belongs to lane (t - 1) mod 256, and the lane positions of a lane are its indices in increasing order; the lottery is extended beyond Q by further independent draws (used in the proof only). G_t is the history of the first t evaluations together with the whole lottery; F_t is the history of the first t evaluations together with xi_1, ..., xi_t only.
(L1) If t is fresh and xi_t = 0, then P(V_t = v | G_(t-1)) = 1 / N' for every non-DP value v (and 0 for DP values), and the events for different v are disjoint.
(L2) Whether t is fresh, its input, its batch, its age and the trails before t are determined by G_(t-1).
(L3) The lottery of a lane is i.i.d. Bernoulli(theta); the lanes are independent. Scanning the lanes one after the other, a scan that takes from each lane a number of positions that is a stopping time of that lane (with further independent coins after the run) reads one i.i.d. Bernoulli(theta) sequence.
(L4) N1 = xi_1 + ... + xi_Q is exactly Binomial(Q, theta), so P(N1 >= k) <= e^-q (e q / k)^k <= 2^-40 (Chernoff: the binomial moment generating function is below the Poisson one); P(N1 >= k) is charged once, as 2^-40.
(L5) The run up to evaluation t is F_t-measurable (it depends on V_1, ..., V_t only, and V_s depends on xi_s and an independent uniform). If s is a stopping time of (F_t), the lottery after s is independent of F_s and i.i.d. (strong Markov property of an i.i.d. sequence).

Step 2 (the free run and the first collision). Given the whole lottery xi, the free run is the run in which every evaluation is fresh: the trail boundaries (a DP at every xi = 1, a restart of a trail of age >= c at a slice check), the ages a(t), the lengths and the batches are functions of xi alone, and so are the sets of long trails (a trail is long when its first c coins are all 0, i.e. when it has c evaluations without a DP; the other trails are short, of length at most c, and are never cut) and the numbers rho(y) = the number of evaluations of the lane of y after y up to and including the first with xi = 1. Let n0(t) be the number of s <= t with xi_s = 0. Let tau be the first t with xi_t = 0 whose value V_t equals V_y for some y < t with xi_y = 0 (the first collision of the non-DP class), E1 the event that a start equals a value of the run (Q 2^18 / N), E2 the event that some DP-valued evaluation equals an earlier DP value (on N1 <= k - 1 its probability is at most k^2 L / N': a DP-valued evaluation is uniform on the theta N DP values, at most k - 1 earlier DP values exist, and there are at most k - 1 such evaluations). Outside E1 and E2 the real run is the free run up to tau (every evaluation is fresh, except the walks of verifier lanes, which repeat stored trails and are treated in Step 7), and until then the non-DP values are independent uniform on the N' non-DP values (L1). In this package the free run also depends on the values of its DP-valued evaluations, through the key matches and the verifier walks that they start; these values are independent of the non-DP values (L1), and the statements of this step hold conditionally on them, with n0(t) counting only the fresh evaluations; Step 7 (V0) bounds the effect of the walks. Hence, for t with xi_t = 0 and y < t with xi_y = 0,
    P(tau = t, V_t = V_y | xi) = Pi_(n0(t) - 1) / N',    sum over y of that = Pi_(n0(t)-1) - Pi_(n0(t)),    P(tau <= Q | xi) = 1 - Pi_(n0(Q)).
On N1 <= k - 1, n0(t) - 1 >= t - k, and Pi_(t-k) <= Pi_(t-1) / (1 - kQ/N') for t <= Q (Pi_(t-1) = Pi_(t-k) times at most k - 1 factors that are each at least 1 - Q/N'; Pi_m = 1 for m <= 1). Pi_m is bounded by exp(-m (m - 1) / (2 N')) from above and by exp(-m (m - 1) / (2 N') - (m - 1) m (2m - 1) / (6 N'^2)) from below (ln (1 - x) >= -x - x^2 for 0 <= x <= 1/2).

Step 3 (a first collision with a good partner is output). Say that the pair (t, y) with tau = t and V_t = V_y is good when (G1) y is not on the trail of t, (G2) b(y) < b(t), (G3) the trail of y is short, (G4) rho(y) <= B - b(t) and a(t) + rho(y) <= c - 1, (G5) a(t) + rho(y) <= cr - 1 and a(y) + rho(y) <= cr - 1, and that it is undisturbed when no fresh evaluation of the trail of y after t, up to its first DP, is a collision. Claim. On a good undisturbed pair, if the run does not halt early (eighth cut, table full, stage-1 budget, the cascade budgets, the recovery screen budget, the verification budget, recovery cap), is outside E1 and E2, and, when the batch budget ends with a verification of the lane of X pending, that lane is the verifier of smallest index and is walking the trail of y (the complement is charged in Step 7, (V1)), the program outputs a pair. Proof. Let X and Y be the trails of t and y. The input of X after t is V_t = V_y, the input of Y after y, so the evaluations that X performs after t are the evaluations Y performs after y, the j-th of them in batch b(t) + j for X and in batch b(y) + j for Y (Y does not restart before its DP, because its trail is short, hence never cut, and its first DP is the (rho(y))-th evaluation after y). By (G2) Y evaluates each of them strictly before X, so X only repeats points. Undisturbed, Y reaches its DP first and stores the key; X later repeats it before any cut. At that DP the lane of X scans the table: the slots that match before the slot of Y are false matches, which the lane verifies one after the other and rejects (Section 2, step 3); then it walks Y again from its start, reaches the DP of Y, which equals the DP of X, and hands Y and X to the recovery, or the batch budget ends first and step 5 hands off the pending pair, which is (Y, X) under the condition of the claim. By (G5) both trails have length <= cr, so pass 1 reaches both DPs and pass 2 returns the distinct predecessor pair. QED.

Step 4 (the pairs that are not good, and the disturbance). Let W(t, y) be the event (tau = t, V_t = V_y) with xi_t = xi_y = 0 and work on N1 <= k - 1 outside E1 and E2. By Step 2, P(W(t, y) | xi) <= Pi_(t-1) / ((1 - kQ/N') N') <= 1 / ((1 - kQ/N') N'), and sum over t of P(W(t, y) | xi) is at most the sum over t of 1 / N', so at most Q / N'. A pair that is not good fails one of the following; each failure is bounded by the expected number of pairs of that kind times the hazard.
(a) (G1) fails: y is among the a(t) earlier evaluations of the trail of t; a(t) is at most g(t), the number of consecutive 0 coins just before t on its lane (g(t) as in Step 6 (ii)), E g(t) <= sum over i >= 1 of (1 - theta)^i <= L - 1, so the failure has probability at most Q L / N' = P_own.
(b) (G2) fails: y is in the batch of t before t, at most 255 pairs per t: 255 Q / N' (charged in P_tiny).
(c) (G3) fails: y is on a long trail. A long trail has at most M evaluations (it is cut at the first slice check at age >= c, or finishes before), a y has at most Q partners t, and the number of long trails is at most the number of successes of the scan of Step 6 (i) (disjoint windows of c coins 0), with expectation at most p (q + 256) / (1 - p) there: M Q p (q + 256) / ((1 - p) N') = P_long.
(d) (G4) fails. (With verifier walks, the index i_m of the m-th fresh non-DP evaluation satisfies i_m >= m, and m -> i_m is injective. The hazard h(m) = Pi_(m-1) - Pi_m = (m - 1) Pi_(m-1) / N' does not decrease in m for m <= Q, because m^2 - m <= N', and the weight of the sum below, e^(-theta (B - b)) for the batch b of the index, does not decrease in the index. So the sum over m of h(m) times the weight at i_m is at most the sum over m of h(i_m) times the same weight, which is at most the sum over all indices i <= Q of h(i) times the weight at i: the bound below holds as computed. The same argument applies to P_A and P_V of Step 7, whose weights also do not decrease in the index.) rho(y) > B - b(t) means that the B - b(t) coins after y on its lane are all 0 (they lie in the batches b(y) + 1, ..., b(y) + B - b(t) <= B, inside the run), probability (1 - theta)^(B - b(t)) <= e^(-theta (B - b(t))) for each y. By Step 2 the pairs (t, y) with y < t contribute at most sum over t of (t - 1) Pi_(t-1) / ((1 - kQ/N') N') e^(-theta (B - b(t))), and (t - 1) Pi_(t-1) / N' = Pi_(t-1) - Pi_t, so, with b(t) <= ceil(b / 256) for t <= b and the sum of Pi_(t-1) - Pi_t over t in (a, b] equal to Pi_a - Pi_b, at most (1 - kQ/N')^-1 sum over the bins (a, b] (Pi_a - Pi_b) e^(-theta (B - ceil(b / 256))) = P_delay (the bins and the enclosures of Pi are in the probability-certificate unit below). The second part, a(t) + rho(y) >= c: a(t) <= g(t) and rho(y) >= 1, so it requires g(t) + (rho(y) - 1) >= c - 1. If t and y are on different lanes the two coin sets are disjoint and g(t), rho(y) - 1 are dominated by independent geometric variables with values in 0, 1, 2, ...; the sum of two such variables is at least c - 1 only if a single i.i.d. sequence of coins has at most one 1 among its first c coins, hence among its first c - 1 coins: probability at most (1 - theta)^(c-1) + (c - 1) theta (1 - theta)^(c-2) <= p2. If they are on the same lane and (G1) and (G3) hold, y is on an earlier trail of the lane that is short, so it ended with a 1 before the start of the trail of t, and the two coin sets (those of rho(y) up to that 1, those of g(t) after it) are disjoint: the same bound. At most Q (Q - 1) / 2 pairs, each with hazard at most 1 / N': PP p2 = P_age.
(e) Disturbance. For a good pair let r' be the number of evaluations of the lane of y with index > t up to and including the first with xi = 1; the coins there are independent of F_t (L5, t is a stopping time) and r' is dominated by a geometric variable of mean L. The evaluations of Y after t and before its DP are at most r' fresh evaluations, each a collision with conditional probability at most (Q + 2^18) / N' given the history (L1; the last one, a DP-valued evaluation, is covered by E2, and counting it here only overcounts). For this bound W(t, y) is taken without the restriction to N1 <= k - 1 and outside E1, E2: it is the event (tau = t, V_t = V_y), which is F_t-measurable, so P(W(t, y) and disturbed) <= P(W(t, y)) L (Q + 2^18) / N'; the events W(t, y) for different (t, y) are disjoint (the values V_y are distinct before tau), so the sum of P(W(t, y)) is at most P(tau <= Q) <= sum over t of (t - 1)/N' = PP: PP L (Q + 2^18) / N' = P_dist.
(f) (G5) fails. The first part, a(t) + rho(y) >= cr, is the second part of (d) with cr in place of c: probability at most p2(cr) = e^(-(cr-1)/L) (1 + (cr - 1) theta / (1 - theta)) per pair. The second part, a(y) + rho(y) >= cr: the g(y) coins 0 before y, the coin of y and the rho(y) - 1 coins 0 after it form a run of 0s of length at least cr among coins disjoint and dominated by independent geometric variables, so the probability is again at most p2(cr). At most Q (Q - 1) / 2 pairs, each with hazard at most 1 / N': 2 PP p2(cr) <= P_rec (cr = ceil(12.73 L), and p2(cr) <= p2(12.73 L)). The union bound runs over all Q (Q - 1) / 2 pairs, so it covers every collision pair, in particular the pair behind the first verified key match, not only the first collision.

Step 5 (the sum). With P(tau <= Q, N1 <= k - 1) >= 1 - Pi_(Q-k+1) e^(X1) - 2^-40 (Step 7, (V0)) and the failure bounds above (including the recovery-cap failure (f), P_rec), the early halts are charged in Step 6 (eighth cut) and Step 7 (table full, the verification budget, a pending false verification at the end of the batch budget, stage-1 budget, the cascade budgets, the recovery screen budget, recovery cap).

Step 6 (the cut count and the long trails; no premise). Let K be the number of trails that the run cuts or would cut; the eighth one halts the run because `CMAX = 7`. Split K = K_A + K_B: K_A counts the cut trails whose first c evaluations are all fresh, K_B the others.
(i) K_A. The disjoint-window scan from the credited proof bounds eight fresh cut trails by the upper tail of `Binomial(n2,p)` with `n2 = k + 263` and `p = exp(-c/L)`. The certificate evaluates this tail from the live n2 and p.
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
- S: the inputs of T before and at t are a(t) + 1 <= g(t) + 1 values; the bound is `Q L / N' = 5.228205265109e-06`.
- X: the same-lane and different-lane geometric-tail calculation gives `E_X <= (Q L/N') exp(-(c-2)/(2L)) (2+(c-1)/L) + PP p2`.
- J2a: two collisions, t (joining onto e') and t' on T' at a position in [e', f'(e')). If t' < t: for a given t', the e' with t' in [e', f'(e')) on the same lane are at most g(t') + 1, so the targets of t are at most the sum over collisions t' < t of g(t') + 1, and E_J2a1 <= Q L H / N'. If t' > t: the positions in the windows [e', f'(e')) of earlier joining targets number at most the sum of sigma(e') over collisions t, with expectation at most L Q (Q - 1) / (2 N') (E sigma = L), and each such position is a collision with probability at most (Q + 2^18) / N': E_J2a2 <= (Q + 2^18) L Q (Q - 1) / (2 N'^2). E_J2a <= E_J2a1 + E_J2a2.
- J2b: P(e' lies in a run of 0s of length >= c) <= (1 - theta) p2 (the 0s before and after e' are dominated by two independent geometric variables), so E_J2b <= PP (1 - theta) p2.
- Y: P(g(t'') >= c - 1) <= (1 - theta)^(c - 1) <= e^(-(c-1)/L), times the collision hazard summed over t'': E_Y <= e^(-(c-1)/L) H.
Combining the fresh tail with the same S, X, J2a, J2b, and Y root-event bounds gives `P_cut = 1.041242848497e-05`. There is no cut-count premise.

Step 7 (the early halts and residual events). The early halts are the eighth cut, table full, the verification budget, the stage-1 budget (hits and the two cascade levels), the recovery screen budget, or recovery failure.

Table capacity. Outside `P_60`, fewer than 60 collisions occur. The number of finished trails is then at most `N1 + 59`, so filling `tmax` entries requires `N1 >= tmax - 59`. The Chernoff bound is `P_table = 1.558109622070e-16`.

Verification of key matches (Section 2). The verification adds three charged events and a factor on the collision term. Outside the event that five trails (stored, or the new one) share one key, charged in `P_verify-tail`, a key value belongs to at most four trails.
(V0) Fresh evaluations. Let W be the number of evaluations of verifier walks before tau. Given the lottery and the values of the DP-valued evaluations, the run up to tau is determined, W included, and the fresh non-DP values stay independent uniform on the N' non-DP values (L1). Among the first Q evaluations at least n0(Q) - W fresh non-DP ones remain, so the no-collision bound of Step 2 becomes `Pi_(Q-k+1-W) <= Pi_Q e^(lambda W) / (1 - kQ/N')` with `lambda = Q / (N' - Q)` (each of the at most W removed factors is at least 1 - Q/N'). W is a sum over the DP events of ordinary lanes before tau, at most `tmax + 1` of them; at each of them the DP value is fresh (E2 is excluded) and uniform on the DP class, so its key equals any given key with probability exactly `p' = 1/(Tp 2^22)`, whatever the earlier history. The walks that an event u adds are walks of the trails stored before u with the key of u (its own chain; at most three trails, so their total length `L_k <= 3 M` when u has key k) and walks of u's own trail by the running verifiers whose chain has the key of u (at most three of them, at most 256 verifiers in all, each adding the length `l_u <= M` of u's trail). With `a_k = lambda L_k` and `b_k = lambda n'_k l_u`, where `n'_k` is the number of running verifiers with key k, and `e^(a+b) - 1 <= a e^(3 lambda M) + b e^(3 lambda M) + a b e^(6 lambda M)`,
`E[exp(lambda dW_u) | history] <= 1 + p' sum_k (e^(a_k + b_k) - 1) <= exp(p' lambda (e^(3 lambda M) (Q + 256 l_u) + 3 lambda M e^(6 lambda M) Q))`, because `sum_k L_k <= Q` (the lengths of the stored trails sum to at most Q), `sum_k n'_k <= 256` and `sum_k L_k n'_k <= 3 Q`. Multiplying the conditional bounds over the events and using `sum_u l_u <= Q`, `E[exp(lambda W)] <= e^(X1)` with

```text
X1 = lambda p' Q ((tmax + 1) (e^(3 lambda M) + 3 lambda M e^(6 lambda M)) + 256 e^(3 lambda M)) = 1.541106597693e-05,
```

which the certificate computes upward and puts on the collision term. The walks also move the fresh evaluations to later indices; Step 4 (d) shows that P_delay, P_A and P_V below hold as computed. The other terms of Steps 4 to 6 sum hazards over pairs of fresh evaluations and are unchanged. A verifier walk repeats a stored trail, which was not cut and ended at its first DP, so it is a simple orbit of fewer than M evaluations: it creates no collision and no cut, and its stage-1, cascade and screen passes are bounded below as replay windows.
(V1) A verification pending at the end. Step 5 of Section 2 hands off the pair of the verifier of smallest index. For a good pair (t, y), X reaches its DP in batch `b(t) + rho(y)`, and a walk of Y then takes the length of Y, `a(y) + 1 + rho(y)` evaluations. With `R = B - b(t)` the walk of Y is unfinished at the end only if `2 rho(y) + a(y) + 1 > R`, and with `a(y) <= g(y)` and the independent geometric variables of Step 4 (d), `P(2 rho + g > R - 1) <= 2 e^(-theta (R - 2) / 2)`. Summed over the bins of P_delay this gives

```text
P_A = sum over the bins (Pi_a - Pi_b) min(1, 2 e^(-theta (R - 2) / 2)) = 2.762885129115e-03,
P_C = sum over the bins (Pi_a - Pi_b) = 3.909127605480e-01,
P_L = sum over the bins (Pi_a - Pi_b) min(1, p' (256 theta R + 190)) = 2.182780675106e-06.
```

The chain of X can also contain false slots: stored trails other than Y with the key of X (at most `slots p'` in expectation, the key of X's DP being the key of Y's, which was fresh at Y's event, against the stored trails before Y, and fresh at their events for those stored after), or trails that are stored after X's event with that key and meet its rescans (at each later DP event the key is fresh, and the DP events of the 256 lanes in the remaining R batches number at most `256 theta R + 190` in expectation, as counted below), whose expected number is the integrand of P_L. Hence the chain of X is unfinished at the end with probability at most `P_A + P_C slots p' + P_L` (over the pair).
(V1a) Another lane's false walk pending at the end. A walk of a stored trail s that covers the end started in the last `l_s` batches, at an ordinary DP event or at a verifier event whose chain key equals the key of s; that equality has probability p' given the history (the later of the two keys is fresh). The ordinary DP events in the last `l_s` batches number at most `256 l_s theta` (the fresh DP coins of the window) plus 2 (the lanes of the pair, whose coins the pair conditions) plus 60 (DPs reached after a collision, outside P_60) in expectation, and the verifier events at most VMAX in all. With `sum_s l_s <= Q`, the expected number of false walks that cover the end is at most `p' (256 q + (62 + VMAX) slots)`; the keys involved are fresh at their events and independent of the pair's collision and lottery, so

```text
P_verify-end = (P_A + P_C slots p' + P_L) p' (256 q + (62 + VMAX) slots) / (1 - kQ/N') = 2.445470951527e-05.
```

(V1b) X's own chain on a false slot at the end. Either `rho(y) > R/2` (covered by P_A) and X has a false stored slot (`slots p'`), or a stored false slot of X is longer than R/8 (at most two such slots precede Y, so with `rho(y) <= R/2` one of them covers more than R/8 of the remaining time; at most `8 Q / R` stored trails are longer than R/8, their lengths summing to at most Q), or a later-stored trail joins the chain (P_L). Hence

```text
P_V = sum over the bins (Pi_a - Pi_b) min(slots, 8 Q / R) = 6.205001894893e+03,
P_verify-chain = (p' (P_A slots + P_V) + P_L) / (1 - kQ/N') = 2.722763757960e-06.
```

(V2) Five equal keys and the verification budget. Five trails with one key have probability at most `C(slots, 5) p'^4`. Outside that event a DP event whose value is fresh starts at most three verifications of its own and is met by at most three running verifiers, at most six in all, and a DP event whose value is not fresh belongs to a trail that joined an earlier one through a collision (one collision per such trail) and adds at most seven. With F_f the verifications that follow fresh DP events and C the number of collisions, `F <= F_f + 7 C`, so the counter exceeds VMAX = 256 only if `F_f > 151` or `C >= 16`. At each fresh event the conditional moment generating function of the increment of F_f is at most `1 + p' (slots + 256) (e^(6s) - 1) / 6`, so `P(F_f > 151) <= exp(p' slots (slots + 256) (e^3 - 1) / 6 - 75.5)` at `s = 1/2` (the certificate uses `e^3 - 1 < 19.09`; the planner value in the table uses the exact constant), and the moment bound of the paragraph Sixty collisions below gives `P(C >= 16) <= 16^-16 e^(15 H)`. Hence

```text
P_verify-tail = C(slots, 5) p'^4 + exp(p' slots (slots + 256) (e^3 - 1) / 6 - 75.5) + 16^-16 e^(15 H) = 1.856471626148e-16.
```

The run halts when the counter exceeds VMAX (Section 2), and the ledger row `verify` charges VMAX verifier events. Every recovery that this package enters starts from a verified match or from the pending pair of step 5; the false pending pair is the only way in which a recovery starts on two trails with different DPs, and it is charged in (V1).

Sixty collisions. At a fresh evaluation t, the collision probability is at most `(t - 1 + 2^18) / N'`. For `w = e^5`, multiplication of the conditional moment bounds gives

```text
E[w^C] <= exp((w - 1) H),
P(C >= 60) <= exp(-300 + (e^5 - 1) H)
             = P_60 = 2.836157895001e-99.
```

Stage-1 budget. A hit is a lane whose value has its low 20 bits all ones and its bits 32..43 all zero (Section 3.4). Let `eta_t` mark that the independent uniform value `V_t` is such a value, so that `P(eta_t = 1) = 2^-20 2^-12 = 2^-32`, and let `mu2 = Q / 2^32 = 78894206905105233192443847656.25`. Fresh stage-1 hits are at most `sum eta_t`, which is `Binomial(Q, 2^-32)`. The multiplicative Chernoff bound `P(X > (1 + d) mu) <= exp(-d^2 mu / 3)` with `d = 10^-6` gives

```text
P(fresh hits > (1 + 10^-6) mu2) <= exp(-mu2 / (3 10^12))
                                 = exp(-26298068968368411.064147)
                                 < exp(-1000).
```

Repeated-hit partition. Work on `N1 <= k - 1` outside E1 and E2, as in Steps 2 through 6. Outside `P_60`, fewer than 60 fresh collisions occur, so there are at most 60 maximal replay windows of collisions; with the at most VMAX = 256 verifier walks (Section 2, each a simple orbit of a stored trail, (V0)), there are at most 316 replay windows. A replay window starts after a trail joins a previously evaluated orbit and ends at its next DP, cut, or halt. Split these windows into non-simple and simple windows according to whether an input repeats before the terminal DP.

Non-simple replay lemma. A non-simple replay is contained in the root-event union `S union X union J2a union J2b union Y` already charged inside `P_cut`. To see this, choose the non-simple replay whose first joining collision t is earliest, and call its target e'. If e' is on the trail of t, event S holds. Otherwise use the target trail T' from Step 6 (ii). If `a(t) + sigma(e') >= c`, event X holds. If T' has a fresh collision between e' and `f'(e')`, event J2a holds. Assume neither event occurs. If T' evaluates the segment from e' through `f'(e')` freshly, T replays that distinct segment and reaches its DP before age c. That contradicts non-simplicity. The observed non-simple replay occurs before the run ends, so T' either is cut before `f'(e')` or has a nonfresh evaluation before e'. In the first case, an all-zero run of length c through e' gives J2b. If the trail was already nonfresh, take its first earlier joining collision. At age at least `c - 1`, that collision gives Y. Below age `c - 1`, if T' is cut before the downstream repeat, then T' is a nonfresh cut trail in `K_B`, and Step 6 (ii) gives S, X, J2a, J2b, or Y. If T' is not cut before the observed repeat, its replay follows the same DP-free suffix to that repeated input, so it is an earlier non-simple replay, contrary to the choice of t. This is the same exhaustive descent used in Step 6 (ii), with non-simplicity replacing the assumption that T is cut. A DP-free cycle is the direct special case: the collision that closes it is S when it closes on the same trail, and otherwise the descent gives X, J2a, J2b, or Y. The cycle contains no DP because the first traversal would have ended there. Step 6 bounds the occurrence of each root event, not only the final cut halt, so this use adds no second charge.

Simple replay lemma. Fix any deterministic 256-bit point z. Expose the random-function orbit from z until either an input repeats or M outputs have been sampled. Each output at a distinct input is an independent uniform 256-bit value. Pad the sequence with independent uniform values after the first repeat. Its stage-1 indicators (low 20 bits all ones, bits 32..43 all zero) are then `M` independent `Bernoulli(2^-32)` variables. Every simple replay from z is a prefix of this sequence. A DP-ended prefix includes its terminal DP hit; a cut-ended or halt-ended prefix is shorter. In every case its stage-1 count is at most the count in the padded length-M sequence. Therefore its stage-1 count is bounded by `Binomial(M, 2^-32)`, and, since `2 ln 2 - 1 > 0.386`,

```text
P(a fixed simple replay has more than 2 M / 2^32 hits)
    <= exp(-0.386 M / 2^32).
```

The merge target may be selected adaptively from the earlier history. Rather than condition on that selection, take a union bound over all `N = 2^256` possible targets and all 316 replay windows (a verifier walk starts at a start r + s, also covered by the union over all targets). This simultaneous event covers every adaptive choice:

```text
P_replay(2^-32)
    <= 316 * 2^256 * exp(-0.386 M / 2^32)
    = exp(-A_replay),
A_replay = 0.386 M / 2^32 - 256 ln 2 - ln 316
         = 7707175083292851388913209.66980536960277
         > 1000.
```

the probability-certificate unit below evaluates `A_replay` downward and charges the outward upper bound `exp(-1000)` for each of the three rates that use the lemma (`2^-32` here, `2^-20` and `2^-11` in the cascade budgets below), that is `P_replay-simple = 3 u`, added once, where `u` is the certificate's outward upper bound of `exp(-1000)`; `P_replay(2^-32)` above is the failure probability of the lemma at the rate `2^-32`, and `P_replay-simple` is the aggregate charge of the three rates. It also checks

```text
2400 M = 205815947734438586772877923471384736800
       <= 338848038501284352000000000000000000000 = Q.
```

Outside the root-event union and the new `P_replay-simple` term, each of the 316 replay windows has at most `2 M / 2^32` hits. Thus the repeated hits are at most `632 M / 2^32` (the check `2400 M <= Q` shows that this is below `mu2 / 3`). Together with at most `(1 + 10^-6) mu2` fresh hits, the number of hits is at most `ceil((1 + 10^-6) mu2) + ceil(632 M / 2^32)`, which is `e2max - 64` for `e2max = ceil((1 + 10^-6) mu2) + ceil(632 M / 2^32) + 64 = 91513287490092143680561144556`. The residual probability of the stage-1 budget halt is below `P_stage-fresh + P_replay-simple < 4 exp(-1000)`, in addition to `P_60` and the root-event union already charged in `P_cut`.



Cascade budgets. Level 1 of the cascade (Section 3.4) runs on a batch when one of its 256 lanes passes level 0 (low 11 bits all ones, probability `2^-11` for a fresh value), level 2 when one of them passes all 20 planes (`2^-20`). The batches that run level 1 are of two kinds.
(i) Batches with a fresh lane that passes level 0. For a batch b let `H_b` mark that at least one of the lottery values `V_t` of its 256 evaluations (the independent uniform values of Step 1, whether the evaluation is fresh or not) has its low 11 bits all ones. A batch with a fresh lane that passes level 0 has `H_b = 1`, on every path and for every adaptive choice, because a fresh evaluation returns its lottery value. The marks of different batches are functions of disjoint sets of independent values, so they are independent with `P(H_b = 1) = p0 = 1 - (1 - 2^-11)^256` exactly (`p0` is about 0.117530), and the number of batches of the first kind is at most `Binomial(B, p0)`;
the Chernoff bound with `d = 10^-6` gives `P(Binomial(B, p0) > (1 + 10^-6) B p0) <= exp(-10^-12 B p0 / 3)`, and the certificate asserts `B p0 / (3 10^12) > 1000`. No conditioning on the class of the value is used; the fresh hits of the stage-1 budget above are bounded in the same pathwise way.
(ii) Batches with a replayed lane that passes level 0. Outside the root-event union and `P_60` there are at most 316 replay windows (60 of collisions and 256 verifier walks), and by the simple replay lemma with the probability `2^-11` each has at most `2 M / 2^11` passes, except with probability `316 2^256 exp(-0.386 M / 2^11)`, which is smaller than the bound `exp(-A_replay)` of the lemma at `2^-32`
because the exponent grows with the rate. The batches of the second kind are therefore at most `632 M / 2^11`.
The fresh batches are at most `ceil(1.000001 B p0)` and the replayed ones at most `ceil(632 M / 2^11)`, so level 1 runs at most `l1max = ceil(1.000001 B p0) + ceil(632 M / 2^11) + 64 = 182029833685234287486554744033182527` times, except with the fresh-batch probability below `exp(-1000)` that is charged as `P_cascade` and the replay probability that is charged in `P_replay-simple`. The same argument with `p1 = 1 - (1 - 2^-20)^256` (about 2.4411e-04), `2^-20` and the assertion `B p1 / (3 10^12) > 1000` bounds level 2 by
`l2max = ceil(1.000001 B p1) + ceil(632 M / 2^20) + 64 = 374799135679423297111432903344296`, with the fresh-batch tail `P_cascade2 < exp(-1000)`. The certificate adds `P_replay-simple = 3 u` once for the three rates (`2^-11`, `2^-20` and `2^-32`), since the exponent of the lemma at `2^-32` is the smallest of the three. A run that exceeds a budget halts (Section 3.4), and the ledger charges the invocation that crosses it, so the ledger rows are worst cases.

Recovery screen budget. Pass 1 of the recovery (Section 3.1) runs for at most `cr` paired steps and, at each step, screens the low 20 bits of the last output word of the lanes that have not reached a DP (Section 3.4); pass 2 makes no call of the screen. Each lane follows the orbit of the random function from its start `r + t0` or `r + t1`
until its first DP. The recovery is entered with two trails that the search observed to end at a DP (the trail of the lane that found the DP and the stored trail of the verified or pending match), and the inputs of an orbit are pairwise distinct up to its first DP: an input that repeated before a DP would make the deterministic orbit periodic, and it would never reach a DP. The active steps of a lane, through its first DP or the cap, are a prefix of that orbit, so they form a simple orbit also when the trail is longer than `cr` (the recovery then ends at the cap; the overlength case keeps its charge `P_rec`, and the pending false pair of the end of the batch budget, whose two trails end at different DPs and are still simple orbits, is charged in (V1)). By the simple replay lemma with `M = cr` and the probability `2^-20`, a fixed orbit has more than `2 cr / 2^20` screen firings with probability at most `exp(-0.386 cr / 2^20)`. A union bound over the `2^256` starts and the two lanes gives

```text
P_dpscreen <= 2 * 2^256 * exp(-0.386 cr / 2^20) = exp(-A_dp),
A_dp = 0.386 cr / 2^20 - 256 ln 2 - ln 2 = 8.3723e+27 > 1000,
```

which the certificate asserts (it uses `cr = 22743376863362875083421322415818262`) and charges as `P_dpscreen < exp(-1000)`. Outside this event at most `4 cr / 2^20` firings occur, below `dpmax = ceil(4 cr / 2^20) + 64 = 86759097531749248822865762454`, and the run halts when the counter exceeds it. The ledger row `dp_slow` charges `dpmax + 1` firings of 23 operations each (Section 3.4).

Recovery and the three small structural events. Apart from the recovery-cap and recovery-screen-budget halts, a recovery without a pair comes from the pending false pair at the end of the batch budget, charged in (V1), or from one of the fewer than `2^18` starts lying on an evaluated trail. The latter event is `P_start = Q 2^18 / N = 7.671247732894e-34`. Outside those events, if both trails have length <= cr and pass 1 stays within `dpmax`, Lemma 1 returns a pair within `cr + 17 D` calls (longer colliding trails are charged in `P_rec`, the screen halt in `P_dpscreen`). A repeated DP-valued output costs `P_DP-repeat = k^2 L / N' = 5.742158105635e-34`. A partner in the same batch costs `P_same-batch = 255 Q / N' = 7.462189376404e-37`.

The outward-rounded certificate computes this subtotal and verifies the complete residual reserve. It adds `P_stage-fresh`, `P_replay-simple`, `P_cascade` and `P_cascade2` (the fresh-batch tails of the two levels) and `P_dpscreen` to `residual_actual`; with `u` the certificate's outward upper bound of `exp(-1000)`, each of the four single-rate tails is charged `u` and `P_replay-simple` is charged `3 u` once. The total fits inside the charged `2^-90 = 8.077936e-28` reserve. The certificate uses outward rounding for every exponential and rational term, so it needs no probabilistic rounding allowance. This proves the lemma. QED.
The outward-rounded certificate, recomputed for this bounded attempt (its DP predicate, cascade, recovery screen and halting budgets included), gives `P_F >= 0.390000001000001612724690194081562024438437873830810846091236 >= 0.39`.


## 5. H1 and its scope

H1 is the predecessor's four-clause random-function comparison. It states that
this fixed SHA-256 attempt succeeds at least as often as the same bounded
algorithm using a uniformly random function. The clauses concern fresh-output
independence and collision hazard, random-mapping counter-start iterates, DP
probability `2976/2^122`, and the conditional collision hazard under adaptive
history and later DP flags. No differential property is assumed. The verifier walks of Section 2 evaluate g again at inputs that a stored trail evaluated; in the random-function analogue these evaluations return the stored values, as the lazy sampling of Section 4 does, so H1 is stated for the same bounded algorithm, verifications included.

The original random-function proof is retained above with the new parameters.
It now applies to B=1323625150395642000000000000000000000 batches, Q=338848038501284352000000000000000000000 evaluations,
and L=2^122/2976. Packing is injective, the slot scan retains increasing trail
order, a key match is verified by a walk of the matched trail before any handoff (Section 2), and recovery retains the first predecessor pair.
Code reuse changes no search event. The attempt's four terminal failure bounds
and recovery-cap bound are recomputed, not copied from the older numerical plan.

The 60-digit outward-rounded certificate gives
`P_F >= 0.390000001000001612724690194081562024438437873830810846091236` and checks the residual reserve explicitly.
H1 remains heuristic for the fixed target. The source of the generic premise is
van Oorschot and Wiener, Parallel Collision Search with Cryptanalytic
Applications, Journal of Cryptology 12, 1999, DOI 10.1007/PL00003816, together with
the credited same-challenge generic constructions. Their premise, not an
empirical full-width birthday experiment, is what the claim uses.

The first block B1 is a fixed constant of the program. It was selected offline by the exact size
of the emitted circuit among candidates with a move-free register allocation (Section 3.3); the selection statistic, the gate count of the generic
builder with the rule of Section 9 (predicted, before the rule, by the trailing-zero counts of eight additive constants of the circuit, which condition only the low bits of those constants and not the free words), has no known relation to the collision structure of g or to its distinguished-point flags, and the premise H1 is made
for the resulting fixed function g, as it was made for the predecessor's fixed function,
whose constants were also chosen by search. No probability bound of Section 4 uses the
selection.

### 5.1 H2: inherited native accounting

H2 is a separate score-critical accounting premise. For this exact r40 attempt,
assume that the native instruction mapping and phase implementation fit every
charged work and storage envelope in Sections 3 and 7. This includes native
word-operation and structured-immediate SET pricing, instruction fetch/execute,
the 1,365-record controller allowance (52 records of which handle the verification of key matches), per-hit/event/slice/cut/verifier handler bounds,
the fixed setup and radix setup charges, emitter fuel conversion, preprocessing
search envelopes, and all code, register, table, checkpoint and temporary storage.
The resulting conditional bounds are N=57342576859576163773377775376614294277303 word operations,
time_log2=123.89689 and peak memory 1,048,576 bytes.

The support consists of the emitted body/table/recovery records, explicit
layouts, integer ledger and retained source-level envelope derivations. The cascade counters, the recovery screen and its counter, and the verification counter and the verifier events are charged as worst cases
(Sections 3.4 and 4) and the straight-line recovery is priced with the same one-operation-per-record rule as the body and the table routines. The
participant-run tests described in Section 6 check bounded instances of that
implementation. The predecessor's emitter build checked one compiler/runtime setup
for the unedited source; the edited source was not rebuilt. These are useful checks, not an independent complete
native implementation or a proof of every inherited envelope. The organizer's
two experiments do not execute the acceptance suite or establish native costs.

The legacy controller has reserved canary capacity rather than a complete
emitted native listing. No full-width attempt at the claimed scale is executed.
H2 assumes that no omitted recurring work, native control, literal data or live
storage exceeds the charged envelopes. Underestimated recurring work or
controller storage invalidates the time or memory bound and requires a corrected
ledger. H1 does not repair an accounting failure. The emitter measurement applies
to the selected build only; other compiler builds can exceed its charged fuel. The edited
emitter source of this package has no measurement at all (Section 3.3).

## 6. Executable checks and organizer experiments

The following checks are participant-run, not organizer-executed evidence.
The original kernel tests check the bounded emitter, independent builder,
43,288-record stream, scalar walk, inverse encoding, chained batches, the straight-line
recovery, and complete three-block digests. The native interpreter additionally
checks arithmetic against Python integers, every packed-table boundary,
increasing first-match order and the start index of the scan, persistent recovery registers, the DP test and its quick screen (positive and negative values on both lanes under every active mask: low 20 bits all ones with the windows 0, Tp - 1 and Tp, and values with bit 32, 121 or 122 set), the slot audit of the recovery program (Section 3.1) and the cascade (Section 3.4).

One common acceptance gate runs the construction and fourteen actual
instruction/control mutants. The mutants alter digit encoding, lookup index
direction, a packed shift, the radix, a checkpoint address, stride arithmetic,
the post-recovery branch, returned predecessors, the handoff position, a constant
register binding, or the chained-call limb masks, or they hand a key match to the recovery without verification (`trust_key`, the handling of the earlier entries), never accept a verification (`skip_compare`), or stop after one refuted verification (`no_rescan`). Each mutated program fails the same
semantic or lifetime checks passed by the unmutated program. Truncation,
corruption, and legitimate early halts are separate negative controls.

Unified-arena tests run actual search-to-recovery transitions. A synthetic map
keeps the search live until a genuine key match, then recovery writes through
memory that held the search body; there the verification of the match is still pending when the batch budget ends, so the handoff of step 5 of Section 2 is exercised. Further synthetic maps give a false key match that the verification rejects while the search goes on to the end of its budget, the same map with a zero verification budget (the halt), and a false match followed by the true partner: three verifications, then the pair. Tests also cover every terminal path, the last
checkpoint record, retained-code boundaries, dead-body/decoder fetches, and
capture of seed and trail IDs. A 100-call persistent chain checks each native
paired step against the scalar walk, including fresh probe inputs; `Arena.rec_step` also checks on every call that the executed record count equals the operation count of the program (the capped meter of the gate is a trace of the one-time initialization). Full-width
controls execute two arena body batches and force an actual native handoff of a pending verification at the end of the batch budget (with degenerate keys, every lane of the batch matches) while rejecting calls to a detached engine; the checkpoints of the recovery overwrite the table words. A cascade gate feeds crafted planes to the stage-1 cascade of the live plan and checks the level counters, the exact hit mask
and both halting budgets, and the persistent gate runs the slot audit of the recovery program with its negative control (Section 3.1). An independent search (`reference_search`, rewritten for the verification of this package) and recovery
check candidate order, counters (verifications included), and returned pairs at width 16, where the keys have 12 bits and false matches occur.

The ledger, probability certificate and native-image checks are also
participant-run. Section 3.3 reports the predecessor's emitter measurement, which was not
repeated for the edited emitter. None of these results is an organizer-authenticated execution or an
independent validation of every H2 accounting envelope.

The organizer executes only the two declared experiments below, with repeated
isolated requests and independent complete-digest checking of returned pairs.
`bssha-n16` uses the complete three-block digest projected to 16 bits, with the
original bounded seven-batch plan. It now uses the packed table, physical
arena and the verification of key matches; at width 16 the key has 12 bits, fewer than the 14 free bits of a DP, so false matches occur and are verified. Batching eight independent trials at a time limits organizer host memory;
it changes no trial's inputs or ordering. `proj-k0-w256` retains the three source
types and complete-digest low-16 check. The organizer recomputes every returned
event. Neither experiment supplies a full-width probability estimate or changes
the score. Persistent-state and mutation tests are deterministic correctness checks.

Both experiments execute only the trials whose index is below 32; the program returns two
nulls for every other trial. The organizer's limit is 20 s per run and its host can be heavily
loaded, so the experiment programs are kept short. The organizer checks the returned events of
the executed trials as for any other trial, and no evidence beyond those trials is claimed.

The participant checks above were run by the author for this package inside network-isolated
containers of the official Python 3.12 image (`python:3.12-slim`, no network, the package mounted
read-only), never directly on a host, executing exactly the program units of the appendices. `kernel_selftest()` returned True: bounded builder, byte
equality of the independent builder, boundary test, scalar walk against the netlist on 2,560
lanes, chained batches, inverse encoding, recovery program, digest network and six width-16
attempts. `acceptance_suite()` passed in one run: the gate with table, persistent recovery with the slot audit
and eleven transitions (the verification scenarios included), arithmetic parity, table boundaries, two full-width arena batches and the pending-verification handoff, the cascade gate, fourteen
mutants all rejected, the negative controls and eight whole-attempt parity cases (with 2 to 19 verifications per case). The ledger
and the probability certificate gave the numbers of Sections 3.2 and 4. The digests of 40
messages M(x) of 128 bytes computed by the program agree with an independent SHA-256
implementation with 40 steps on each block, `CV1` equals the independent compression of B1,
and the working state after eight steps of block 2 equals the steered state of Section 1 (checked
for x = 0 and for random x; changing one steering word makes this check fail). These checks execute the 141 NOT records and the 6 applications of R1 as part
of the 43,288-record body, the tag word tau of Section 10 in `_build_ws` and in the pin tags of both builders, and the XOR record of the recovery head. The author also ran the organizer's standard intake command on a scratch copy of the repository with this package: its executor ran the two declared experiments and its checker accepted every returned pair (`bssha-n16` returned pairs in 22 of its 32 active trials). This rehearsal is participant-run, like the checks above. The edited C emitter source was not run (Section 3.3).

## 7. One-MiB arena and lifetimes

| Byte interval, end excluded | Bytes | Search | Recovery |
| --- | ---: | --- | --- |
| 0..812928 | 812928 | Table, final-word padding, guard | Checkpoints |
| 812928..986080 | 173152 | Body | Checkpoints |
| 986080..989090 | 3010 | Native table routines | Checkpoints |
| 989090..989120 | 30 | Padding | Checkpoints |
| 989120..1001759 | 12639 | Recovery, retained controller allowance and the 64 bytes of B1 | Retained |
| 1001759..1001760 | 1 | Padding/alignment | Alignment |
| 1001760..1018144 | 16384 | Plane copy and birth words (a verifier lane keeps its verifier state there) | Retained allocation |
| 1018144..1020192 | 2048 | Trail IDs and scalars | Recovery arrays |
| 1020192..1048576 | 28384 | 887 registers | Same register file |

The arena's code is 188,801 bytes: the body (173,152), the native table routines (3,010) and the retained region
of 12,639 bytes. The retained region holds, in this order, the 1,150 recovery records (5,750 bytes; Section 3.1), the 1,365 controller records of the ledger
(6,825 bytes: the 10-operation level 0, the 16 and 20 records of the levels 1 and 2 of Section 3.4, the three loop operations, the 8 records of the recovery screen and its counter and 1,308 handler, setup and recovery-controller records, two of which initialize the level counters and 52 of which handle the verification of key matches, canaries under H2 as in Section 3.2)
and the 64 bytes of B1: 2,515 records of 5 bytes and B1. The arena unit writes the same 12,639 bytes as `1150*5+1365*5+64`; the ledger's
split of the 2,515 records is the one stated here (the arena's source states 1,150 + 1,365, the same total).
The ledger's code row (Section 3) is therefore also 188,801 bytes, and both views have the paddings 30 and 1
and add up to the same 1,048,576 bytes. Both search and recovery peak at
exactly 1,048,576 bytes. The 989,120-byte recovery pool has 15,455 records of
64 bytes. The table, body, and table routines are reused only after setup has
exited and the handoff (a verified match, or the pending verification at the end of the batch budget) has captured r, t0, and t1 in retained registers.
The recovery array is then reinitialized. All recovery exits are terminal, so no
path resumes a body or decoder fetch. `Arena` enforces these phases in execution.
The main table and checkpoint pool are never added as simultaneous allocations.

Memory has no direct scoring credit below one MiB. The benefit comes from more
table entries, a larger recovery checkpoint capacity, and the re-optimized plan.
The native prices and legacy handler/setup/storage envelopes remain subject to
H2. Python interpreter objects and participant test instrumentation are
not proposed as the priced implementation.

## 8. Attribution and source binding

The immediate dependency is 989499b1-f63c-415a-82a7-7c4bcf652dfc (the author's published R40 entry, claim 123.898), a credited
derivative of 3763e810-51cc-469e-b9be-5b62fad98217 (the author's, claim 123.89902), itself a credited derivative of 5bb69188-d106-4efd-9207-49c38790e6bb (the author's, claim 123.90048), of
f7cac32e-79e4-4861-bef5-5bb30f54c579 (the author's, claim 123.90390), of
854b9966-59f5-4949-a688-de3c502ea9c6 (the author's, claim 123.90513), which is a credited derivative of
ca766f22-590b-42b9-9999-a51de66a7aab, itself a credited derivative of a531b41b-1771-4cdb-99e0-f2d6ed1a725b and of
de42b4cc-7d45-4f4d-85bd-65fd00fad5aa. The changes of this package are stated relative to 989499b1; the inherited
inventories state those of the earlier entries relative to ca766f22 (the predecessor of Sections 3 and 3.3) and to 3763e810. Their material lineage is retained in the accompanying
dependency declaration. No publication, contribution, or independence relationship is inferred
from a matching name. The public submission note identifies the reused components.

The dependency declaration of this package contains the immediate source, its predecessors, and
entries of the predecessor's published declaration, at most 20 entries in total:

- `989499b1-f63c-415a-82a7-7c4bcf652dfc`
- `3763e810-51cc-469e-b9be-5b62fad98217`
- `5bb69188-d106-4efd-9207-49c38790e6bb`
- `f7cac32e-79e4-4861-bef5-5bb30f54c579`
- `854b9966-59f5-4949-a688-de3c502ea9c6`
- `ca766f22-590b-42b9-9999-a51de66a7aab`
- `a531b41b-1771-4cdb-99e0-f2d6ed1a725b`
- `de42b4cc-7d45-4f4d-85bd-65fd00fad5aa`
- `068ba228-dd60-437d-b36d-6773fec1a7be`
- `27984c2d-fc4b-4285-a430-c5f364c10a7e`
- `6f66a099-7772-441d-ab2c-67d94c620e13`
- `87cb17fa-d025-4066-bd13-91d9936ce327`
- `93618c27-3783-4744-904a-5d688ff610f8`
- `a4c6ba2c-25e0-4d35-80e9-ae2ea22eb05d`
- `b3f10279-3fa4-4d7b-9011-3faa2ae352c8`
- `bfcaad61-9487-4edb-8778-b5408e713d01`
- `c83bda97-88bb-4125-b581-5b76c6c7de6a`
- `e7631f7c-9d3e-489d-b7fc-6baac3a2ed45`
- `f7b1dea4-2883-45d6-9c0c-89a5d4ad1b1a`
- `fb8a3bce-1839-4b9a-ab67-76670b4a05c9`

The entry `ff37a322-c5e7-4656-bb89-02f1a5d0e213` of the earlier declarations is credited here and in the note but not declared, to keep the declaration within 20 entries with 989499b1 added; its material reaches this package through 989499b1 and the declared entries of that line. The entries `95263e47-d61b-43a6-bb46-30ced2488280` (0xplemonade, SHA-256 round 64, an
86,782-record bit-sliced search of another round count), `26d9ad0b-e6f1-4370-abb4-b36aa97ab9e6` and `1f18d544-cd04-4177-8739-fad19d55a98a`
(mpjunior92, round ports of the fused kernel to other round counts) of the predecessor's declaration are credited here and in the note but
not declared: their material is the kernel of other round counts, which this round-40 package does not
reuse, and the declaration stays within the limit of 20 entries. The entries `d22ae1b2-2368-460a-b6d4-1e5e37ceb735` (Jbenisek, birthday search with 256 bit-sliced lanes and walk B) and
`a74a20c8-3a52-4742-8970-e20dc0ad8b76` (Jbenisek, a fused kernel port with checkpoint recovery) are credited here and in the note and not declared because the declaration is limited to 20 entries and their material reaches this package through the declared entries of the same author, `87cb17fa-d025-4066-bd13-91d9936ce327`, `bfcaad61-9487-4edb-8778-b5408e713d01` and `93618c27-3783-4744-904a-5d688ff610f8`, and through ca766f22.

Publication and same-benchmark membership were checked in the public standings data of the
Pareto benchmark downloaded for this work. Declared references are not described as verified
attribution edges.

The pinned source of the immediate dependency 989499b1, its `experiments/bssha.py`, has SHA-256
`23b8abf1169f254b417e37300c565ac4a76176e9cb2c849be8dfe6b90862f9d7`; that of 3763e810 has SHA-256
`6afe3ec1f40f86a1fbe7ece66ac4509c698f7bd58c103c8c3682425ed55a4fce`; that of 5bb69188 has SHA-256
`b9870bbb4dade99cd6d2c0394353b8d491ebb52282cffb30a1f4add9f317108b`; that of f7cac32e has SHA-256
`069f80d4b0a304e6ddf28c8731152c11295ae11be939f4aac173eccd145fa4ec`; that of 854b9966 has SHA-256
`150acbe713883c4634602109945e779dc4f081a3f222a8af672cdbb5e8ef0b1e` and that of the predecessor ca766f22 has SHA-256
`f6b4f417b8e1fbc75288bede5642386a7623f52adc146365e5d94fe7c56c5183`. The program of this
package, `experiments/bssha.py`, has SHA-256 `9d89c4b1c51ec52ceb84de9a964a89ff6c334bb351b28c394f741d0a5f0237fa`; it consists of the loader, the
hash-checked compressed helper units and the command-line entry points of the predecessor. The
predecessor's stage-1 specialization is kept inside the base unit, and its four-edit peephole
wrapper is removed. To fit the organizer's 64-KiB source-view limit, some helper units are
losslessly compressed, checked by SHA-256, and loaded into the same module. This is
organizer-test packaging only. It adds no decompression to the native attack. The full plaintext
of every loaded unit, of the embedded C emitter and of the live controller follows in the
appendices.

Edits of this package relative to the immediate dependency 989499b1 (the verification of key matches, the short keys and the plan of Section 2). To fit the 64-KiB source limit with the added code, the comments of the units `base`, `native`, `arena`, `recovery_native` and `acceptance` were removed (no statement changed); the line counts of the inventories above refer to the published files of the earlier entries.
`base`: `KEYH` (22) and `VMAX` (64) are new, `CFG` gives the key width `kh` of each plan (12 at the widths 16 and 18), `HANDLER_CODE` is 1,054 and `VERIFY_TEST_OPS` (4, the test of the birth word at a DP) is new; the planner `_lossq` has the verification terms in place of the key false match; `reference_search` implements the verification of Section 2.
`native`: `layout_for` chooses the group (seven digits here); `Layout.programs` accepts up to eight digits, and the scan compares an equal digit's index with the start index in register 13; its per-digit charge is 12 instead of 8.
`arena`: `LIVE_CODE_SIZE` and `REC_POOL_BYTES`; the layout comes from `layout_for`; `find` takes a start index, `match` skips the trail's own slot, `verifier`, `verify_begin` and `verify_dp` keep the verifier state in the birth word (Section 2); the scan's caller stub moves the start index (register 103 to 13); the packed-block checks use the group.
`control`: `TP_256`, `BATCHES_256` and `EXPECTED_N`; `_recover_pair` is the single handoff; `_search` verifies matches, skips verifier lanes in the cut check and hands off a pending verification at the end of the batch budget; the plan has the fields `kb = KEYH` and `vmax`; `_e2max`, `_l1max` and `_l2max` count `120 + 2 VMAX` replay windows; the ledger row `verify` is new and the row `events` adds `VERIFY_TEST_OPS` per event; the layouts use `layout_for`.
`probability`: the verification terms replace the key false match; the replay union bound counts `60 + VMAX` windows; the residual dictionary reports P_A, P_V, X1 and the three verification terms.
`acceptance`: the verification scenarios, the mutants `trust_key`, `skip_compare` and `no_rescan`, the key formats of the table tests and the full-width control of the pending handoff.
`recovery_native` is unchanged except for its comments.

The paragraphs from here to the end of this section describe the published files of the earlier entries, relative to ca766f22 and to one another; their statements that a unit is unchanged or identical refer to those entries, not to this package.

Edits of the program units relative to the predecessor ca766f22; every other line is identical (3763e810, 5bb69188, f7cac32e and 854b9966 carry these edits, except the constants of their own B1 and, for 5bb69188 and 3763e810, the edits listed below).
`base`: `PAD2` has the length 1024; `B1`, `_cmp40` and `CV1` are new and `CV1` replaces `IV` in
`_trace`, `digest_of_state` and `DigestNet`; `message` prepends `B1`; `QM`, `XM`; the generic
two-operand-plus-constant path of `_baseline` serves every addition and `_net_u` has no
constant-specific relocation or s23 trick; `_ADD_HINTS` has 57 entries; `_M8`, `_M14` and the
thresholds of `BoundedEmitter.alloc` and of the independent builder `_alloc`; `MAX_NODES`,
`MAX_RECORDS`; `EXPECTED_EMITTER_INFO`, `STATIC_SLP_SHA256`, `STATIC_C_SHA256`, `POLARITY_Q`;
`ADVICE=64` with the constants `ADVICE_SEARCH_EVALS`, `ADVICE_SEARCH_OPS` and one assertion in
`search_envelopes`; the unused constant `STATIC_WASM_SHA256` is renamed
`PREDECESSOR_WASM_SHA256`; `serve` runs only trials with index below 32; the embedded C
source is the one of Section 3.3. `control`: `TP_256`, `BATCHES_256`, `EXPECTED_N`; the code row
includes `ADVICE`; the setup scratch uses `MAX_NODES` and `len(_ADD_HINTS)`; the ledger has the
row `advice_search`. `arena`: `BODY_SIZE`, `LIVE_CODE_SIZE` (+64 bytes) and `REC_POOL_BYTES`.
`acceptance`: the record count of one return value. `native`, `probability` and
`recovery_native` are unchanged.

The inventories of edits below describe the earlier entries as published: their counts (57 hints, 406 recovery records, 43,302 records and the sizes of the earlier emitter) are historical, and the current values are those of Sections 3, 3.3 and 7.

Edits that 5bb69188, 3763e810 and this package carry relative to f7cac32e (the rule and the NOT record of Section 9 and the enlarged emitter bounds). Against the published files of f7cac32e, `base` differs in 23 lines (30 in 5bb69188), `arena` in 4, `control.py` in 3 and `acceptance` in 2; `native`, `probability` and `recovery_native` are byte-identical.
`base`: `_t1hg` implements the rule and `_net_u` creates the two lists `nf` and `ng`; the builders accept the gate kind `n`
(the NOT record: operation code 6 in `BoundedEmitter.emit` and `_alloc`, value 3 of the two-bit field in the stream);
`BoundedEmitter.run` counts NOT records among the XOR records and includes them in the register top; `_encode_body`,
`bounded_check`, `assemble`, `Prog.run` and `Prog.compile` map the record kind (as `~`); `kernel_selftest` accepts it;
`WASM_RUN_OPERATORS` is 99,747,938 and `WASM_EMITTER_INSTR` is 10,708; the embedded C source is the one of Section 3.3.

Edits of 3763e810 relative to 5bb69188, carried by this package (the pin tag of Section 10 and the constants of its B1 and tau). Against the published files of 5bb69188, `base` differs in 14 lines (16 in 3763e810), `arena` in 1, `control.py` in 2 and `acceptance` in 5; `native`, `probability` and `recovery_native` are byte-identical.
`base`: `TAU7` is new; `_build_ws` XORs it into the word of y_7; `Gen` and `BGen` give input j the tag bit j of `TAU7`; `RecProg` sets register 39 to the replicated `TAU7`, XORs the word of y_7 with it in its head and has 40 registers;
`QM` and `XM`; `B1`; `EXPECTED_EMITTER_INFO`, `STATIC_SLP_SHA256`, `STATIC_C_SHA256`, `POLARITY_Q`, `MAX_NODES` and `MAX_RECORDS`; the embedded C source is the one of Section 3.3.
`control`: `BATCHES_256` and `EXPECTED_N`. `arena`: `BODY_SIZE`. `acceptance`: the recovery counts (1,394 operations, 77 initialization records) and the record count of one return value.
`arena`: the body decoder executes the value 3 of the operation field as the complement of the source plane and the body image maps
the record kind. `control` and `acceptance`: the mapping of record kinds used for the stream encoding. In `experiments/bssha.py` the predecessor's four-edit peephole
wrapper around the builder is removed.

Edits of 989499b1 relative to 3763e810, carried by this package (the rule R1 of Section 11, the recovery program of Section 3.1, the cascade, the DP pattern and the screen of Sections 3.4 and 4, the new tau and allocator constants and the plan). Against the published files of 3763e810, `base` differs in 56 lines removed and 140 added (23 hunks), `arena` in 6 and 4,
`control.py` in 9 and 46, `probability` in 6 and 16, `recovery_native` in 5 and 42 and `acceptance` in 10 and 43; `native` is byte-identical.
`base`: `RecProg` is replaced by the straight-line program of Section 3.1 (its `run` and `f` keep the interpretation of the record kinds); `Gen` and `BGen` get the dry-run predicates `_exists` and `_xor_plain` and the branch of `_adduc` of Section 11; `TAU7`, `QM` and `XM`;
`_M8`, `_M14` and the thresholds of `BoundedEmitter.alloc` and of the independent builder `_alloc`; `STAGE1_HIT_BITS`, `CASCADE_K0`, `CASCADE_L1_OPS`, `CASCADE_L1_CODE`, `CASCADE_L2_PLANES`, `CASCADE_L2_OPS`, `CASCADE_L2_CODE`, `DP_SLOW_OPS` and `DP_EXTRA_CODE` are new and `RECOVER_EXTRA` is 21;
`is_dp` and the filter `stage1` use the all-ones pattern and the prefix planes; `HANDLER_CODE` is 1,002 (1,000 in 3763e810) and `WASM_EMITTER_INSTR` is 11,008; `MAX_NODES`, `MAX_RECORDS`, `_ADD_HINTS` (58 entries), `EXPECTED_EMITTER_INFO`, `STATIC_SLP_SHA256`, `STATIC_C_SHA256` and `POLARITY_Q`; the embedded C source is the one of Section 3.3.
`control`: `TP_256`, `BATCHES_256` and `EXPECTED_N`; `_e2max`, `_l1max`, `_l2max` and the field `dpmax` of the plan; the ledger rows `stage1_l1`, `stage1_l2` and `dp_slow`, each of which charges one invocation more than its budget lets complete; `_cascade` and the counters of `_search`; the screen in `recover`; the layout counts the code of the cascade levels and of the screen.
`arena`: `LIVE_CODE_SIZE` and `REC_POOL_BYTES`; `rec_step` no longer clears the registers 3, 4, 7 and 8 and the mutant for that clear is gone. `probability`: the exponents of the fresh and replayed hits use `2^-32` and three new residual terms (cascade levels, recovery screen) and the replay term counts three rates.
`recovery_native`: `packed_dp_quick`, `recovery_slot_audit` and the overhead bound of 21. `acceptance`: the recovery counts are read from the program, the cascade gate, the slot audit and its negative control, the quick screen test with positive, boundary and negative values on both lanes, and the list of mutants.

## 9. The covering rule and the NOT record

This section describes the rule of 5bb69188, which 3763e810 and this package carry (this package adds the rule R1 of Section 11). Its subject is the circuit of the walk, not the walk: f(x) is the same function of x as in
Section 1, and g = f XOR q differs from the walk of the entries before 3763e810 only through the constants of B1, the pin tag tau of Section 10, the shear masks QM and XM selected by polarity matching and the output mask q (for fixed message and shear constants the covering rule preserves the logical function).

9.1 Polarity in the builder. A signal of the builder is a pair (node, tag): the node is a plane computed or read by one record, and the
logical value of the signal is that plane XOR the tag, an all-zero or all-one word. XOR of two signals emits at most one record whatever the tags (none when the builder's cancellation or common-subexpression table finds the result), and
its tag is the XOR of the tags. AND of two signals costs one record if their tags are equal (an AND for tags 0, an OR for tags 1, since
a & b = ~(~a | ~b)); if the tags differ the predecessor's builder spends a second record (an AND and an XOR). The additions of the builder
(the full-adder column, the three-operand column and the constant columns of the predecessor's generic builder) have one form for each tag pattern of their operands and all forms have the same number of records,
and the Maj of a round has two equal-cost forms, one of which always has equal tags (the predecessor's `mb`). The AND whose tags the builder does not control is
the one of Ch(e, f, g) = g ^ (e & (f ^ g)) in `_t1hg`, which combines the stored plane of e_j with the plane of f_j ^ g_j: when tag(e_j) differs from
tag(f_j) XOR tag(g_j) the predecessor spends one more record. For the B1 and tau of this package the builder without the rule emits 43,490 gates (the author's measurement with a C++ model of the builder, which was not run in the executor for this pair without the rule; the gate, node and call counts and the stream hash of the model agreed with the Python builder run in the executor for the previous entries' B1 without the rule and for this pair with it).

9.2 The rule. The builder keeps two lists of 32 entries, `nf` and `ng` (CNF and CNG in the C source), initially zero, and each call of `_t1hg`
makes a third list `nw` (CNW) of the NOT nodes it creates; at the end of the call `ng` becomes `nf` and `nf` becomes `nw`. The calls of `_t1hg` follow
the rounds in order, the two calls of the last rounds included, so in a call with the words e, f, g (the e words of the last three rounds, newest first) the entries
of `nf` and `ng` belong to f and g. After the last call of `_rnd2` (which has the words E_k, E_(k-1), E_(k-2) and returns the new word E_(k+1)) the two calls of the last rounds are `_t1hg(E_(k+1), E_k, E_(k-1), ...)` and
`_t1hg(E_(k+2), E_(k+1), E_k, ...)`, with E_(k+2) the sum built between them, so in each of them f is the e of the previous call and g its f, as the lists assume. For each bit j in increasing order, with e_j, f_j, g_j the signals of that bit:

(a) if j = 1, or the node of e_j is a primary input plane or a constant, or f_j or g_j is a constant, or tag(e_j) = tag(f_j) XOR tag(g_j), then f_j ^ g_j is built as XOR(f_j, g_j) as before and
e_j is used as it is;

(b) otherwise, if `nf[j]` is nonzero, f_j ^ g_j is built from the NOT copy of f_j, that is XOR((nf[j], tag(f_j) XOR 1), g_j), and e_j is used as it is; else if `ng[j]` is nonzero,
f_j ^ g_j is built from the NOT copy of g_j in the same way; else f_j ^ g_j is built as XOR(f_j, g_j), one NOT record is created for the node of e_j (`nw[j]` is its node), and the AND
uses the signal (nw[j], tag(e_j) XOR 1) in place of e_j.

Then u_j = XOR(hg_j, AND(e'_j, fg_j)) as before, with e'_j the signal chosen above. In case (b) the tags of e'_j and of f_j ^ g_j are equal, so the AND costs one record; the NOT record costs one more and serves up to three calls:
the AND of its own call, the XOR f ^ g of the next call (where its node is f) and the XOR f ^ g of the call after (where its node is g). Bit 1 is skipped because the builder
treats its Ch term separately (`ch1`). The rule is greedy and online; no claim is made that it is optimal.

9.3 The function is unchanged. The builder's invariant is that every signal it returns for a named quantity (the words e_t, the Ch term, T1_t, the output words, and so on) has the logical value that the definition of f gives that quantity, whatever node and tag it carries. A NOT record creates a node n' whose plane is the complement of the plane of n; the signal (n', t XOR 1) has the logical value of (n, t), since (P XOR 1) XOR (t XOR 1) = P XOR t. The XOR of two signals has the XOR of their logical values, and the AND of two signals with equal tags t has their logical AND (for t = 1 the stored planes are the complements, P1 | P2 = ~(v1 & v2), and the tag 1 restores the value). The rule replaces, in some gates, a signal by a signal of the same logical value, so the invariant holds for every quantity, and the 256 output signals, read with their tags as before (the mask q), are the words of f. The checks of Section 6 exercise this on the executed program: its output equals the scalar walk on 256 random lanes, on 2,560 lanes in the self-test and in the digest of 40 messages M(x), and the independent ordinary builder, which implements the same rule, emits the same stream.

9.4 The record. The NOT record is the fourth value (3) of the two-bit operation field of the 32-bit body record; the predecessor's encoder never writes it and the arena's body decoder
of the predecessor rejects it. Here the decoder executes it as the complement of the plane a (the cost model's primitive bitwise NOT; the Python model of the arena writes it as `d = a XOR ALL`, ALL the all-ones word) and the field b repeats a; the builder writes b = a and the allocator
treats the record as a gate with two equal sources (their use counts are raised and lowered together, so the source is released only after its last read). The common-subexpression key of the builder includes the kind, so a NOT and an XOR of the same sources are different nodes, and the cancellation rules of XOR look only through XOR gates, so a NOT node is opaque to them. One NOT record costs one word operation, as the cost model prices bitwise NOT as one primitive operation. NOT
records are counted among the XOR records in the 15 metadata fields of the emitter (33,727 + 141 = 33,868 in the field of the XOR count), and the ledger charges every record of the body once per batch.

9.5 Effect. For the B1 and tau of this package the builder with the rule (and without the rule R1 of Section 11) emits 43,294 records, 141 of them NOT records (289 mismatches: 141 handled by a new NOT record and 148 by a NOT copy of an earlier call), and 43,288 records with R1 (Section 11), against 43,490 gates without either rule (43,487 with R1 only; the mismatch inventory belongs to the netlist built with the rule; the netlist without it has other tags from the first change on, so the gate counts are not related record by record). Over 5,000 random prefixes (eight random 32-bit words in place of the steering words) with generic constants and polarity-matched masks the mean number of gates is 43,591 without the rule and 43,455 with it, with standard deviations 15.8 and 11.3 (the author's
measurement). The claim does not use these statistics: it uses the exact body of this package, which `bounded_check` rebuilds and compares with the pinned size,
stream hash and metadata at the start of every declared experiment run (Section 3.3), and which `kernel_selftest`, a participant check of Section 6, rebuilds with the independent builder. The declared experiments execute the body records, through the arena's body decoder or the compiled mirror of the same records, and both implement the NOT record.

9.6 What is not claimed. The C source of the emitter was edited as listed in Section 3.3 and was neither compiled nor run; the equivalence of its added lines with the Python builder rests on their line-by-line correspondence
(the loop of `t1hg` and the two lines of `emit` and `mk` that write the record), and its operator count and static size are covered by the enlarged charges of Section 3.3 under H2, not measured. The rule is greedy and is not claimed to be optimal.

## 10. The pin tag

10.1 Definition. The word W15 of the message of Section 1 is (y_7 XOR tau) - K15 modulo 2^32 with tau = 0x2768954d in this package (0xd4126032 in 3763e810, which introduced the tag); the entries before 3763e810 have y_7 - K15 there. All other words of
the message block are given by Section 1 as before. The map x -> (W8, ..., W15) is a bijection of the 256-bit states onto the words of the message block, because an XOR with a constant and a subtraction of a constant
are bijections of the 32-bit words. The relation of Section 1 and Lemma 1 of Section 4 use the message only through this map or concern g itself, and H1 is a premise about g (Section 5), so they are
unchanged. In the base source `_build_ws` computes the message words of every function that needs them (`message`, `state_words`, `enc_words`, `f_scalar`, the experiments); it applies tau, so
every check of Section 6 and both declared experiments run with it.

10.2 The circuit. The planes that the program passes from one step to the next are the planes of x (Section 1) and the body reads the planes of y_7 as its inputs 0..31. The builder gives every
input signal a tag, the polarity in which the plane is stored: the logical value of an input is its stored plane XOR its tag. Every tag was 0 in the entries before 3763e810. Here the tag of input j is bit j of tau
for j < 32, in `Gen`, in the bounded builder `BGen` and in the C emitter (`#define TAU7 0x2768954du` and `Y[k][b]=inp(32*(7-k)+b)|(k==7?((TAU7>>b)&1u):0u)`). A tag costs no record. It changes the polarity
bookkeeping of the generic builder: the tags of all later signals follow from the tags of the inputs and the constants, so the gates whose two operands are stored with equal or different polarity (the Ch gates
of Section 9) change with tau, and with them the number of NOT records and the other gates that depend on polarity. The logical function that the body computes is f(x) with the message of Section 1 and the XOR
with tau, and the stored output planes are the planes of g = f XOR q, with q now the tag pattern of the output signals of this netlist (`POLARITY_Q`, pinned).

10.3 The recovery program. The persistent recovery of Section 3.1 evaluates g on two lanes with scalar word operations. Its head turns the eight stored state words into the message words; for the word y_7 it first
XORs the stored word with the constant tau held in the spare register 39 (one record of the head, an XOR) and then adds -K15 as before. One initialization record sets register 39, once. The program of Section 3.1 has 1,150 records (57 initialization records and 1,093 others) and executes 1,093 operations per paired step.
The program computes the `recovery` row of the ledger from the executed records, so the row contains this change; the retained region of Section 7 holds the recovery records and has 12,639 bytes in this package, with 1 byte of padding after it. The recovery parity check of Section 6 (the persistent recovery against the scalar walk with q applied) checks the head,
and the mutants of Section 6 (among them the clobbered recovery constant) are still rejected.

10.4 Selection. tau is selected offline for the B1 above (Section 3.3, stage 4) and is counted as stored advice (4 bytes, Section 3.3). It is a literal of the program; no other quantity of the program is derived from it except those that follow from
the netlist built with it (the tag pattern q, the shear masks, the record counts and the pinned hashes) and the message words of Section 1.

## 11. The peephole rule R1

This section is new in this package. Like Section 9 its subject is the circuit of the walk, not the walk: f(x) is the same function of x as in Section 1.

11.1 The pattern. The builder's addition of two variable words and a constant, `adduc` in the base source, builds the column at the start of the carry chain (the branch `bm == k` of `_adduc`; in the C source the line that writes `out[k]=XOR(u[k],c)^1u;Ucs=OR(u[k],XOR(A[k],c))`) from three signals u, A and c, as the XOR intermediate s0 = XOR(u, c) (the column writes `s0 ^ 1u` as its sum signal and the carry uses the stored plane of s0) and
the carry Ucs = OR(u, t) with t = XOR(A, c). A signal is a pair (node, tag) as in Section 9.1. When u has tag 1 and A and c have equal tags, t has tag 0 and the OR of the mixed polarities is built, by the rule of Section 9.1 for an AND whose tags differ, as the three records t = XOR(A, c), u & t and u ^ (u & t).

11.2 The rule. Write U, A and C for the stored planes of u, A and c and t = A ^ C for the stored plane of t. The carry that the builder needs is the signal (V, 1) with V = U & ~t: its logical value is ~V = ~U | t, which is the logical OR of u (logical value ~U) and t. Now U & (t ^ U) = (U & t) ^ U = U & ~t, and t ^ U = A ^ (C ^ U) = A ^ S0, where S0 = U ^ C is the plane of the sum bit s0, which the builder emits anyway. So V = U & (A ^ S0), two raw records on stored planes, XOR(A, s0) and AND(u, that), where the generic form needs three. The identity is between stored planes: S0 is the stored plane of the XOR intermediate s0 = XOR(u, c) (the column emits s0 with its tag flipped, `s0 ^ 1u`, as the sum bit, and the carry reads the intermediate), and the XOR builder keeps the parity invariant that the stored plane of XOR(a, b) is the XOR of the stored planes of a and b, whether the node is new, reused or supplied by a cancellation shortcut, so S0 = U ^ C in every case; the tags enter only through the condition of the rule (the tag of u is 1, the tags of A and c are equal).
The rule applies when u, A and c are gates (not input planes or constants) and three different nodes, the tag of u is 1, the tags of A and c are equal, and a dry run shows that the ordinary XOR builder would emit a new record for XOR(A, c) at this point: none of the builder's cancellation shortcuts applies to the pair and no gate with the same operation and the same sources is in the builder's current reuse tables (the table of the primary inputs, which gate operands never reach, and the cache of the eight most recent nodes; `_xor_plain` and `_exists` in `Gen` and
`BGen`; the dry run creates nothing, so the builder-call counters of the Python builders and of the emitter agree). The dry run decides only whether the rule saves a record; it is not a search of the whole netlist. If the ordinary builder can reuse the record t = XOR(A, c) from its current tables the generic form is kept. Then the builder emits the two raw records (`mk(0, A, s0)` and `mk(1, u, that)` in the C source: operations on stored planes that do not apply the tag rules of Section 9.1) and the carry is the node of the second with tag 1.

11.3 The function is unchanged. The new carry signal has the same logical value as the old one by the identity of 11.2, so the invariant of Section 9.3 holds and the 256 output signals, read with their tags, are the words of f. The checks of Section 6 exercise the rule: the body of this package contains 6 applications of it, `kernel_selftest` compares the scalar walk with the netlist
on 2,560 lanes and requires byte equality of the bounded builder and the independent builder, and `bounded_check` compares the stream hash and the metadata pinned in the program.

11.4 Effect. For the B1 and tau of this package the builder with the rules of Sections 9 and 11 emits 43,288 records, 6 fewer than the 43,294 records without R1. Over 20,000 random values of the pin tag at this B1 the rule applies 2.45 times on average and the mean size falls from 43,342.7 to 43,340.2 records (the author's measurement with a C++ model of the builder, not run in the executor).
The claim does not use these statistics: it uses the exact body of this package.

11.5 Origin and what is not claimed. The rule was found offline by SAT-based resynthesis of small windows of the netlist (the author's tool, not part of the program): sampled windows of up to eight gates in the interior of the round structure have no smaller replacement, and the improvements found sit at the boundaries of the adders. No claim rests on that search,
only on the identity of 11.2 and on the exact body. The C source of the emitter implements the rule with `mk_exists`, `xor_plain` and a branch in `adduc` (Section 3.3); it was neither compiled nor run, and its operator count and static size are covered by the charges of Section 3.3 under H2: the fuel allowance is that of 3763e810 (99,747,938 operators), unchanged, and the static count is 300 instructions above the 10,708 of 3763e810. The rule is local, greedy and not claimed to be optimal. The SAT search is the development of this fixed rule, not a part of the scored attack: it took no input beyond sampled windows of the netlist of this body and delivered the rule of 11.2, which is program text, not data; the stored data and the search work of the attack are those of Section 3.3.

## Appendix: base

SHA-256 `f538b876af02f66f4b9d1dfc626fc3d0c945f7e45428cf9f5f5ce2e9f1b18b27`.

```python
import sys
import json
import hashlib
from fractions import Fraction
from math import isqrt,log,log2,log1p,exp,comb
M32=0xFFFFFFFF
ROUNDS=40
UNIT=2896
LANES,ALL=256,(1<<256)- 1
GEN_C=__import__('lzma').decompress(__import__('base64').b85decode(b'{Wp48S^xk9=GL@E0stWa5C8xGsBn&k;BC_-82|t}AR8@j%2G2}dQK7?GASaecaEHE(ib>5DqP!a2_RjGrvU8c<?A_Y=bC$Y1&~*TJ95&Ip4Q0A8l&;xkb=FqM7mWZhb^x896ulTheoo$l?0s(?n!Y>{d2tLMWb_iVxJ<hqVOFTpG@@HeMJ3BV;{tEi-nFi1Oo>D_)pa?v{+$fHfuG{j?0A_SCJ!zvRPj7vSe?kN-`3lTX8{vIfJ<!^MRR~HAW{xF;s<!C@TehkQDKSZi<J;^wtpFF9K*~o0BR$ZyE_&({qTXVJ?$K1C3Irke;!#4%$auEVhb5>3n(l#Dz-2Al^@sz5p9OL4XA1s3<=%v)y*Tp85N)&5iV#lz1cl{Jx#zYq9Z5$?)WGEk}r+*GP4(Kf<Y|x8}e)&k?@R-UhllGa=7Em9`!@3jw=l<6HoxkS_ExNM{=u1NV7)z2~y0qQuAxkedPszwv|K)%7R;bbrX&5@5c;Q#C#(1X9zGt1Q>oa*WvzB>n}gOzf4*)VDJlO#*T9HLx0Vs_?QUCxMvv1m#@o-Wwq^&3r_B<E}U}&l-<t_acsdJ;Bb{t!lM7NbbSiqr5c$a~?kgnxZcrCo){<1>tYUcZ28V<zXKj&^o()Tlz84NS64*kE$-LJnA)Yhd}vHXSx+EsIzo6ssCMGkz#ODEN;f<jJ`3P`X}<HhatNM6aXlMD+PxcL0BlkRgnNNNq2EgIb;q3<a*B`|17#gYR?Yx(id=jS*g#J9Y6`ZWQZ{^3%>axUTQ5=xs=Om!0-9fg-?9S4X>=V;;RbKZnv-A^tNX`??b+KQ-B-Dd29!0<Bx35l?9YfAe%!;f~9SbBv>y=)Myj$?m5&#^QWxcWr)S>z*-fi{;_N^A~lObz#NQEV1v#$fj!gEC+3(wP!oSSqGfRR@|D8-Vi8Ihtrh7_v{Zec0*||E7|MT$uyX|9TnPHdY0a_tso+1)zr>(<m;39lUp5v0&lc=qby<<qPSUh~NP9P3s|7aQ#NHAWwOgdGp51gvT9WwsLS~eL5f2(^HNEu)hW74XxIdQVHw`tE_2nDtCMQEbi$Dq@xTg%0G9?beG^iUNK-RHS=nDF+psjw{j*%98p2ajPk)zqlAl&xJXXKymFRuyKdbWT!mMhai>SsA;=U8#}UzQ`_Xff=BhFh8)50<6b6*8V17d01id~I??+f|^rpFN!>=NPko4vX5RY;Mc1K#2fIC|Q3sk(qF=b9^;K4?p?0xY36!Bqxt@UE!SiNZ**b2I2m0dDxv>W8u4w;$s>tOXfA{+C7B0q0QnRsuB!15&a)u3_?;vq}7UEjPBs{ULiz`{aRvJfUDE+u`*SoWvtee<=)I}$}{)&1~taQqi*3Xu{3xf7{o8-Lhy=Xics9%5}!QGu%i@P%GYD+<NgEqB2!T?vs?%@^Eaq2ODlSuze+p2K#oP@gAEUnCFzjcWEU*<{Phc*mDOdb`bnBDx9B)qw#%Z2WF<xh`*|INlcFiP@y{}0H9xCFPnln4Uq9M{gz(x%(c=qcX_#mz7c-S_a^(mfkmZ(GY$lpf1cFCSElWIM$viIk3F`=q4daMFW5{g=RcI-vn0FSxW9UD6l}GSwBo)k@I^JsM+2Q^lQj?A*uTgF_W$ZSb+CF#LGdkVyzaQ*CxtkP`_%@5)+zIf`a8WyP*<%@BXnv_2l-rjnWtY?~*m1sC<Z9}uH${6c)1|gJ23gqh-EeMd1<T#V4GHkqr!kZdiKL+wH~H1f<v#9kLtp}Ta%#IfH0KOc{bh3ZJt{Kz8NGCRPY;oe`(1*?Pt-tNFwnGjKXHADeL@d4Q{9nt5%s!v^KZ>U-;zfL;goFHtZp39S5FpA7B$L4N)s(*#1l0(`*j_KXE8}tivxZ{5Te|aX<|TxH!^m(t@5A^&PmlL{58*KYDF6SGH#ptW4vIK;AE9=sdd3YG=y>>#Ui>TPvajakYV^>4_~r3OVQE67z`{A?~kvrXC{7iWWjJjW&cjKBXcg>*kM7ks7>4LfA41Dxq(9`4CqnPxEr`7O-)_f<Tr~~W=7IN=#kDexe+3F>KE(jY^C5VR`BtbbsHtIet8nWwx41comB*yiosLVh`S0*Y#HP9L|Y6*uAmV6n?_8+c297_bg$aVG>xF~p1Gt}aVw_U^BhQj*tf)3^kluZl*|PUpqgm8LL$yFNt>yL|Lz3!#v*>d?FcC;|5KkFCRWY;Lc=d$uTD4TfUHG|Wyh^Au!ZH&mc{1;MQYMN!E1Hjp%QSr#%aknHKFNWVF*&HaOpKzH2<On=ssb~>e!Ssi6!>ZGUqW8k-MY`izZ#ax-|}r>LythY=P{*+XndK?AP^N!)?2ZAnRX@aiJvO|1(PAH(s^(tqO?WJh$9V*?Sqi$&5;grh)Sxd>?WSXalw6&EmXsa;3Z!aVETeswsgN-MV(wo1Xv^X~fZmOG!K5hB3P=Xqmi)7mEn`P37n8`!eeK|DN>v5!@IRw09oIIt3-9&RozXRs>`eg|Jcou)n{1w;n}rDgbglK6Z3N3@Qg4kIsNnY0a)34YGr}VG*H2mKnSayJ!!V;r20r3-#a`(HEoKg*m`I)TaDs6W?|j<!!ZM)Soh6r4PZI999U`JhUM3#sgM!!4M0)9%g>CHF$FMF0cT~BFtd34cw#)Ipz;obw1Q<;U#>EyHzdg1+%+0rJ?xC?`w=p)SPKKJ@1c(=eEW<G06|Y74X8{{&W`}F?X?tfOQ9Oi%<$1B{3ko?4W++jB$%vt9rp4%XcPX6C1D2|F~%Y`on_HYeVR0LGMA{1-6IZ6u|g3{X4P1>xN?xv)($a6IY!UKj+$nLri$pdmR@Z**_Ec)p=Y${gw*sk2yW|HKp7A)p~I+qn|I3IALH5&8>{l3inGCB4`niGvz4BPnl4E>AP#K3hPCaN32NXm#Czd4|IhRkid5BZ)JaFN35zW7X0T`-o7knW|iIn7y5pypYX_O35*Ph@)LQPA~MJuyu0aCwUF&1b2!rV81p3E2vfjo*itrEoO%qlVjnwEz#{ygH%`-Ohc6BA<CH*U_GX!RB0?*4un;9_EQt|t?!`u#pZy@zR!jyv`jEBe+~FjLbK?yb$T8)-ar9t~_(0<7>FN*|O+`_qRnl1NU*No=dKz<V`BWI7P?F?lmu!@;xzV*z0~8C_A4gEm$4r%kBL`85y&^SmBWk11Hrzn+XE2KVVP}yj-F)2`7qP<WdlnX70Q%Q0wza4SA8>xw+?ikXkWET5Y3vLJLrMU;E6qm08gPw2Uf&)@fH6UEtVLK+lpTYFKg$OL@7})$p8>yx0oOTN3M4(dBl2ZBmCOu05d$re4R~^E)?fp<ZWKm+cZ}IgVti65QjNC0@ANc(qeH3A-T3f6jPqDOAACm;!^Q|$lE7}fGoRe#0*6Ka)hteslxz~!#i$9>5teLp7!gsapH8rJXPcqNk`ICx>uzKgiZz$hYGMBAbuT;DFD7o2&zKBagaxgH5bMrOGlJl2RtQfF*ZX}pK)*O_3-MlHM5{Z2P_X*2Hd1$s|M$fo^bqRGr$Af6ag%*pXEj3bsplka=jB*q>%F^+xKR4p07W{Ej}DHaQDms?N}C#isH^;4#5|AB09zBWWJX1a)|kS<Rz9@NuZ_&C$x@dki>=plCe<dU3?8i#^!#KO$Dw0!Hn1ERih*U>m&5aVuLSI*8K`gFom{I&O9T)vCXUH%XybsS)EoQ~z241!X??}_5mfv$6Wg-#_)KnCU23E4`qJ5VN6jN<|5#Y1e{?<UuXOX%y;W$kaZa9h!C7z@yxfWE9)g)JVS<V8UQ>E1@~JWhFlXg07HVN_NXT^l=9js98M-vt&FD~R`;B+R@L=)zi~*^tf@<A1{><DnzeRAh7aB3f3!8VT59#=bz=qu(PYxTydI25}JCmcvM;^}OuT^2yc@hN&(T^0(e6M}+O}R@d<opRMT0{CS-RF`5XPOZbnJr(yn0FsdsCs7)(W7TiX~V6|^W}~o2_IyeHz=q9@sMD(g_ApNW-ISDUb`O@WrHEVm&6eY4QcdBK+G+i{1c4Ao3=nn^`dunLcu}TQ_j1?I+qxwgz*!0jvG`|LDog-WmxDyOHa!#>k*NlOa`Rly$b>5>K2#VuuPQx3aCVY-M5}2d`hH0;|0)WhS5u`#j`zY5zLKNpx2LaWzlIV&L<30<QSHmgu*@ZKrFIT`2E&^#5b`QVU(qhzDi;~VkN)9QB#t?bLcOk;W5D^8wUr9z?2>9QqMPVgo|t%P(JHm<1XN}w~zf0rQWb~XyX${;9pv_#aBc(@DZWt1%E?k{_i-99Q*BtHD0bJvVWg5xSdLvrwQj6d3;qBaR<AmrfUKl)}hni`3I+kXLUekc9C5CKlXO@xkjau=|cE<SVbl9pGW{i*Y~KdMy;CN%&Ki^<CJXW`wWMaxC8(x_GQp3aSwPkDBiH3o-}K;PR=0NeS}N0apj;7oRVWpyR?9#-Mzf4U$f}vP@?={=GU=Vx%2?x*1B!Wp6!l$OksaO3i3+l4Jx5u^$Klw_$-ix>w7LXyssBU!)g}zglyfEQqd;NmB!a2QmMQyEaa=SY6z*j@MDE&3;qCgF@OnYB3=aFC509vBM-F}tlgkC2J!;TMxoJOji|QkM+?4h6Ngk0RvosgG$m{6_~PjHzjr&P&+jzM*pla!ppR=dAm~8g(xXZJO-eJW^p0A7!00U7+0wY2TfkdR)=M}V75(##y+xf=r`qe8dxSr53D`AVMu-jI&Kux4PY4jgL>}T2sBC-E%3Y5NOw7w08c&LFDt|T{*$(X}7kA@h6yopa)aIkScZA13LT}`tZ(&1jx6_8#iUziSW0)RKWMf4XD<+$QJaBN~=<gi;r;;B?YIR?m-w4xYi-eRZ7E7<$Ko(IAovEm;@CfJ#bny4S4RNtEY`TUJ@#ONBXm#KeDLn8(y~-#$4G4Crb`t3W;g&Ook+=@0jt%J1oaVfn0u{#M0n&_8U~rZcDgz<B^IR3<To1d^FN{$KI^9{dAR&Z+d-7NYR1a6ibr}7vpTSckPr#UwBFj&qXJfdc*bS+cSK=YY3&h{;Q%X*Ub+yK-TtPeh$G{7O@F*_8`^GCHO+ltc5n@8T$$FVv+tEo%)D+r@a28rd*blJtlCa1VW4Gao6TScmD27cd`r5e!`2Ef>Ih=<!g9Ns(Or#yjr_^M*5UDX(2iyXV42C1EFe+>3rsK_#_}iU#kW2pOGN~dd=OZZy;A=&s&YF@ACCETuA~>LzV|EDEi1QUtCCpjM+3oOGl60uaUHqs9h7*1fL%eo9y4s$CL|Gdny^rtEM*MHywRW6{eK?5_97XsLaWjhb!@&sSVjg^o%L})b2e!9$E=eQhro(SVAfgR*G0;i~8P5tl%3Ln@@CwyFj?wuST5q^FxoCZQg^qo%DvfX|Xc>^kHoS~cS<%}0ttMa0Y`AqP0O2CnfW4v;S6KVcn^k!Z+Q;iD8-i83>?-72mia8F7ux3iDuFcN$#aL%!Ay$2l)k!)e>%d3?XTsUz1Nm3o{{0(Z>>Xx<#s^!iRGVQX?WFe@RTTg@Ar4sy{UNPlG(;c#XYDqHxo7ee6pVnhyb=`Oq}b=fuwY1oe_VwMG@wWSgY*%AwNfQdAMq}vG+5ASqz$ya=Y0Z$5>fk`k2(o=3#$4ug9URuAyQT+?d47J=^Hoy~>d!=L5a16lg6O=?&4R4REIL#15FL<oX|r0|`_OjYU~UTI_T@`{uc_AHMo!4(A$WKc@KnTS9hn>Zh`L=lDGAZ+`es?;xGS%-aKL6OpoVGup~eWxJy##S5PAU&BmKXh`fOjWY|W<GbjuC&jTfG%<Tg&mSC3<@jcLfdU+(Dv=Z%7Zr<W-#a(SFl%Vr8kr)Oq<3i-cB(-Avs~f2J)tld*WQ*6zczvsirxIVpe0*>^iS?Kf2EYClM>f-yD5+MPe#scT4#HrL8*3o!R3Oy@$h+(rP;+-)J=uRuv4_x`#ymYiu7y5SMbC|-=drVaSxRJ8~b>qR)2}6<!2yUT=(Dn73~(1TT3)FvF>Rs%Pq$VDlv>y?jf0lO^#t1TZ}IAsEoTo(Y37V%zJdTWu<m<_PmUkb9vK{Ca!vd3Xyj3I)D$pWVYl`1M5cU9<^oe$o05fL9gLB6Mc2qc;kB<QBr8{T3*$emg>~)T`N9HPmPzDovZ)7!K$|}9te%e&<Nqlf(w+&&<m>iFyXyyp57{XI?^tTl=q-W4(SobQWPdRPnsWhlT&u@#eiFf!P5r@4fABr0??3Z(QcIl=&5a{reh!f*o$8IMD;ExYV!|C3h{_OU?{8QV0=C<2lgWCd%n{dy<b1hWD34~8?{9v<Z{>q@Q*fC`>_aGx}D-*EeI<}OtzzO_%Oa%Ylhs`0{FMoTNqxR*7-xD11n`wc?$)zEOEvZD2?RwVhH>B%q>YC3Ik&TjBZ$N+Nd2}$Ce<XwR1CF1n^MF#sJq+yA*b1DZNfGxU1Gof6ajQ_bmfth$n*2tEF!q@HcV90SFAebDb2MQt~k9BBWNl+U5(d$2N{9Pap%M7Xzulq=<dXe$=?8#r#c%(=K~I9Jy97?r~80h^8Rn_8`8G_FKR7>1<&(L#<7{mZ#?0FdvOz%|g%Wlz9u0b+bDtFP_K8KMdUJwG1Hf!l;yD@EW^H^7v}Nds{_*Q5u?D!S;|O)x&6w1ogZ7tXWvD+9QMtX4?!xN?r;Ug(A?F^lWT?BVH|?m}%y1vG-PO>4EO#v~6Jnw9LubyE!AHT~E%NIhfOwbzb6#-d}x~!ZQ@Xv>2|XGt5zP(}<!~{hKbolz<fEturj-b^VpOdX+RlU>vAA#_8C8yjww8rR+5`5-m2KA(g5EI20jU=UL`Wg--JJ^ch=WNd)fWKwoTtfX|}+<fefDkmRl8OUHQ7EongjtS>16FZpG^#_T)x`=eW7x7@1~90i%o?X5t~nH_Iqz*&Y=v#vb5kybJj3Kytj1vQVV)E}jOU}YD}&b6c?&!*4f7(Kgar7l?ah@Q}TL=_Bb9h^Q^;bvzB2=PZ3f9e$D-Awi3i&>eP0|5IMM0f8vRFP1XG3oKfB##M9zJ&m1*9Mf5V^0~JV#42v;FDyuhA(NjrwCNPQQ3LrJcr0uzM^{}kJQb4dc{;eh7~-PgsyeJApcsd@EBYUArpvubFj*T6T4g$H$11UURj!CHgKSEKbi;*p%@oVMq$)M!q^Tq;5}ZcHiLcgq+(zU@5SNGJH?IJg2tFoOF0X=xjQ!H5?}Ao?9Y1sfGAf%*4AAuB~$!zh}_wl(;GFed4lRS%K1h13M=XW<qHqW$EVgkAD`p_NWZM*$uod9VxS0-W;a%WR%w1SUkpGR^p7c{qRRl|x`RVZTIfPcmg@nLY~@n@x2^H6p%4l4y=r%v%1-z#_5Yed>It2UZd)-+tT`6TqNfd;LbuENTuy%3twq|?0wa+)HP>6Iq1r=PQzj|ASUGJ}u80M2Zcu%i*Hzf_dXkU(0{<%)uDr`SuE6xh6y}8zcMmLT1-mT2&N_b?eb8fmJb0Kzy(L7~LHZCqd-Q!|9XnHXC<464&M8Am900UmJKb`NjNixb@O|R3v!mEEBK2RZ#+@;MPl?Lkf<NF(*r#8@wp&J27YvcB^&on)UrEHDqZdJ;D^3Y4)K+8qy|W~M-&hrLhvV=O860$1)5N8XFa`<t*ddA6RC?L+qI%Ro=yrF4qGUbPkTZV#pee3RP}<S{qy>nj$z~H({Qw{IAnm=R5OJE5?V@jbhK&ELjG!0=I~%o4<)*^ZdiTy;|K_pG_&JtDbIKIkz#W3Rh@Ud^s0s1)tqJLWX+(!1n*uP)UoH(Fdu;ZL*{Ro+uOmw5N3H6(a8gH3>0KpFL=IoM3}`qnPK-i3T{@{Mmf1csq^7Ld26B|VHP{-eD?Fu)oMU%E@=08x9_u^^-Etal9wl+Kvq}n2HmmYW2WTut*2AzCAJ*e@Z#t2IhiQt#owrhr3)Y@=HjhT7sfO$|{~77?CH!Aq#B-9KTmwY5!K+N;PtlE#t^ipH!7&et?P@~zZ2UgL;=J&VQy0PQCjhSPYsHxY*toNTR5C$2py)M34ZgJUY)oT}XXVfX92J3;1I`0;v)Si)pq?E;U%r5vQu{G%J&@h~ezoB5ZjN`CxIUj!%81+=cw$MT>%=Vhi0G*hViWT`PXNa?<YpS@03mL`2HnXD+Tqeauw2A}eZz!IW{Y7OW8S2pZeB=@@{jHoKK!RM5mrC!B!czGnQnRh#?zqud^zncwd`YhzzjJY*C`<Xva{hGo34<<c=-=4v6Iq{p1Yb3QUuog1l~ITs~k4^(nZJE^C!~|ha#}Z)tit-X+ApW#o_1QdF)byi5+{>GF9V1_melga;>nW%E@i@trM_l5jkp=?(qhP$TokZO?;L1bxb=+5?kcaTf`V1`EtC7;pSu8>(}x+<wgI%(@whhF5S&xd*}E?bjV#IXGT(htG$!RMbm75Y(XYXbWS%yA~19ZPSN0xll;Z{|BxfA4ahKH6OJ#9b^9k4<GwN<eF_yhhoi;cmw=`s%HGQ=Eu66E!4w9SOSA#B9dSeFAnM=i!F@>cx^hb^sV?jD(73_ezMt-_1r9R2q{{Lb{#zS!xPd0kG_<(50iFiM3}ndd9fx{_^0yd&NmCLpvaj5%@9Q)Drq^wB4T3}g<Xdc1$n5w4Az-d`(@eB7+4z7qboYz^=)2_Jo}{v1gAIB#9Zex0Lob4+Rn0DFYYvA#)b}&OoSsp>OgwK4c}rZvO=0#uSb<1m`2su+y6)fn0Ks~gc{3_eAM)OPwSq5437)@(#TdS3k^2D-NDf?F2}>n>UtGZ`iddR<caQ>1eL~;Sv}T1*q7)hB$G!vhvKOCL2e!UIT{k}OI$R<Q5Bh7Wm(0e^ASVz<YPopC&rc9=aD-+Eiwf!Nx_^$jim8O!WvVj-;*c-jbEK(8u}ND?b=Aq3L^LTf4R>Vm%{EU(baiat@b$rN0>T40eBDdh>5oJGCG@a`8L4}}At{#?aZd!w+Y{zjzZ0Mzl^2+wh+^56m^L>Qj!avs-akvC4=F+V!8=kC6vWM51@(}=9M8cGc8UcxE0u)rGWDoJR{o*WU4p6rbDi8mmzl6<ZN&mSKnO*F3z|ji`eJ}ACd6;otP$!q%Dp#~Hcv9jbp{HGLt8vLfIgvYGKCx4q0=Al07eZ%BsihE=IuzhG8mvT#)l5J$e?*=o6}+%9htEHNCGOJ;ThR))|Q^HRcAtP14AVAMsQL|5E8D@m`cj25$x$s0H^E6appzCjDbrsATJU5Ja)oMKU1=dkdL`DhZonTz7=jc8E}E6PV;rph*k=vlGJ#M=2w);2h&P@IkIIj3-|)+@2%65Qab|q>&nj@t!=7`yCxGSZ7WIJ)Hq9{pyYPUeFbp7LC@_Y(A5#SmLA?9v<VbNCh7gv+B~W~*k0K2kwmvvnR*!MncE=2te%X&qaHFhv_hMv(><9~otWTY1s#cq*t&WFA5FMFlBxY03nLHWJPx$Oo)WRC(lUITU{sNO(uwM^?W&?A`Q4pd3yv#xXoj+>H%|Jf1TTVj8rLMW2zV3jp8t|xs&7=$ut*kM<k#z#WcBS7!dwQg3*QxeF?;jeydbpnxYh1|t+}^M(B$%Q`O12F<!eqQ({#qe?%Zp;sA=etr3$@w>_sojV{}_jZ)wjTcfZn&V5;$YB&|Q1IO?0>4&|r{(6ggLT5U%5^($L~#rhblT#H^UxCQgh;-yc{YfX<fKckKVAsITK1Jm{AP7d5&9_h<VpVy9oeLR#B%L#<MGf}ey-dzw%L$nM}qM<Zpd`(h&=Nr%Rv38e}ck`PIsTek~=Zk^X3vjrONlPW*Z=@4?N0{3sIgSZ2mC5o-!nmY~A*g}jXYK+D5Ms(Ft=Ay*9_Pt0>tx@7QJGxUc;V97c!Do|W8U(_1>oqH9SX_6{OkY))E@RDq9K-TuwhL{^iLyZaRH&utI0uRim3d4)LzTY3U*P|*oDKafr4ET2Z}T@JWm<Q;Ri)&%ncy4SApuuu`U=@?Mejhl<oS;<#(-hZ@TT#uG-=<*L~~YOgkS>w|Jv!7mU8Fg)B0KbdZm5se#;d#W+uZly>UbUJ-f9i*I+eS+rB<caQ38=68O2AX{^);?u?sF5f{@na`W71hGx1<M)V+VSO2Fxbitzz0&zw2{`h=Li`6!lv{tZnsn%~n4_lW0hhjkT~0+7LWM04?W*E=;nz-m4@SIegOL5aRA!V1<9D{2j-=wcqabE}f^^h||0b8HJM(=E{*KzX<$XcsThy6E=I_PAAcxf#Sz=<`=WQ=-MkjjB^A4gx5O21TzrWS-!BC^4?68ddFMD+ZC+O+<D<HH}<$8du4&&VXcnN~K|G9%*@%k*VgzLj_TF1M~5mh8rE#e;lV7kBGqRS*ezF>)M%Z`X9B1dB*dhwO*Ws!Z)F^t8D0p71MPqakBvV%)i;|E9vduXYZxPd)>;LTw<vOCu!!h)mTgg=TfOd)Nde}Ey$<yT3DtLPRWC0Vg|r#00rrb-_=ACT4e;3@@WJ7Wf7_Bns+^1b}G7?{8=Cn|<rZ>eb-Z@>6z58@3CrK%lB7F?TBbmGme8AZxgN~nZaj(lK<P)%|&bRF$(yowo_iCal9g`FnAqNf#-tyj*GDWO>puv@)zTStrPb~g@u9$yRtlc+!WI~0Fw01x>Z9uv9*?oI!Q@C~7wAu)=$&%z>1b%NzLzi{yN&PAqG&WaW8eOIW`M@mwW0x<R++*<%1UxP&(#gjIswplaW-Q11@3EtM6h~dVbJA^SXGj6B+IyH|0cRBmAK(mJ@`=QtuMHYXxMRE%=#-EYmR$`~hoS4#Y;TZx<+qZuwfz@w6qhVXV-mZE#G{KRNc;~0#K&4|n_+WSlocM}-o|eKIgzW81F+BpZXDqJFj^$HS5#`{|3@DAo+69rji0ieLrsG)h@a@3-pT!W%#~1Nl9wrse{navj48hy<wwRfI7;TaUA>+&KAG@LbUT#AP8m*=1OB%fvR77j%A;#>lwQJ_bh6p6({#26bDoo_i2Q`!S*m@cbTU+c|h$+(JV6^i+-xlp6y++gRvfTdsOtVTy$Y>s4xT+>RSc_d`OzqPYa6Y-skc44eUWweVi^fT%HQ=5n-H-&}e<!l7*8p2RmbI8(;3uYiq?fkf_+Fj;Y*gG~o%TDf?0kUcz^lTO`vpFi$L?$2BSVG45k&z%smZSi6;<dFq$f^M`#a*^;8-)8k%sG~lFLh@yqC7aS3QQN4=>US)+?HjV&i;t%w&vn)q6o-CD{g-20-zhgRo7fquEZo|K94H5HEV(b65V-P$^26A>ay(*yVBKDyU}M!%uHUd0K*Wi*;(F309q*lUilNm2Q9ty9CQZ{K1f20@w-kF?bDUON_aI*!jlO{Sll2Ke-C_e$4%;d&VJZkX5Xd7o{sKFwX&jEXbEcpRB3&qd8}I0<bF>=hY-_;>#zp1Eww$4@WDQ)a|hF-KQ(#G+re%cQ#L!)jvI<zDOLK$gTnrN<y293nd#kHv12&qKlP1(BBha5N53jJQ%oHGPOZ;_G%rliVkXB5HgP8b_^n-S??E;`0$C@8_k@ZYzx@!(jQ*YI$z#lOuv8ul1R4T=V)>68{-?5Bg=oFW$|Qu7U^`XJSLIv5zVl~J{EyOZ4aKqx)>&;U6W6J4;r|Dn7;1woh#rw<%C)BQv&;Di_<Xqo9jS4Od5~rD~`^|JototV(=x3Af^JNsB3vnVvKDl(~64>Vp~k!3rfq=BFIp%VU9jU4Clq_H7^oUkjI?+YSap@p>P)lL|mW)DN}{?)RNq?s@p~;Anu&LxNV~7zaw@PX_)4IF`ONnR{o`n!yl)FZOOHtrEAfb9a4nauOquOD#sbo+>oo?h5{g=G;GS^>f+<+>?CjP+?hX$;Lz0%iY%pj*RtA|wHNK}5_K_-6ALDw^DA~ohvkEot?SG^?jb^B?p~1kWAZ`UTl+cYS;|lmX<yA8TL3mA0(np9V?l?*TEk37Y;tSxGYgEdm;e<7Bq`+@8nBc+n|>SmHAeqPs)uveB$-ceJx0f!00BY5^5i1Y%j;{li`-whjlDQslw;g#;KjF=#h-N{6GAbv&#Ha%PKv}BJTMK<NzKS5u}{`G*<tUS_+W&KGR4emvYwy6_&_~#q$24&zydZb5k484w^r+$%?M)uNU;E|y@Y_K=EV%9`0~$(+1S!^OhtT!3h=p{6BF48mf9)R<~v<@00000g6=M1HcBB=00Fg1)Y}07t<&JDvBYQl0ssI200dcD')).decode()
_gc=lambda s:tuple(int(x.strip().rstrip("u"),0)for x in GEN_C.split(s+"={")[1].split("}")[0].split(","))
IV,K,PERM,PREFIX_WORDS,UCD=_gc("IV[8]"),_gc("K[RND]"),_gc("PERM[8]"),_gc("PW[8]"),_gc("UCD[96]")
PAD2=bytes([128])+bytes(55)+(1024).to_bytes(8,"big")
_fn=lambda*xs:(x if callable(x)else x.__getitem__ for x in xs)
def _ror(v,k):return((v>>k)|(v<<(32-k)))&M32
def words_of(x):return[(x>>(32*(7-i)))&M32 for i in range(8)]
def int_of(w):return sum(w[i]<<(32*(7-i))for i in range(8))
def _SIG0(a):return _ror(a,2)^_ror(a,13)^_ror(a,22)
def _SIG1(e):return _ror(e,6)^_ror(e,11)^_ror(e,25)
def _CH(e,f,g):return(e&f)^(~e&g)
def _MAJ(a,b,c):return(a&b)^(a&c)^(b&c)
def _exp40(ws):
	ws=list(ws)
	for i in range(16,ROUNDS):x,y=ws[i- 15],ws[i- 2];ws.append((ws[i- 16]+(_ror(x,7)^_ror(x,18)^(x>>3))+ws[i- 7]+(_ror(y,17)^_ror(y,19)^(y>>10)))&M32)
	return ws
B1=bytes.fromhex("0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000016066d6f0ad2")
def _cmp40(cv,blk):
	ws=_exp40([int.from_bytes(blk[4*i:4*i+4],"big")for i in range(16)]);a,b,c,d,e,f,g,h=cv
	for i in range(ROUNDS):t1=(h+_SIG1(e)+_CH(e,f,g)+K[i]+ws[i])&M32;t2=(_SIG0(a)+_MAJ(a,b,c))&M32;a,b,c,d,e,f,g,h=(t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g
	return tuple((u+v)&M32 for u,v in zip(cv,[a,b,c,d,e,f,g,h]))
CV1=_cmp40(IV,B1)
TAILB=1
CIN=1
NTAIL=6 if TAILB else 4
QM,XM=0x87e59890,0xc59f7b7d
TAU7=0x2768954d
PRE,VARBASE,TAILMAP,OFFSET=8,8,{},set(range(10,16))
def _build_ws(w,prefix=None):
	prefix=PREFIX_WORDS if prefix is None else prefix;ws=list(prefix[:PRE])+[0]*(16-PRE)
	for k in range(8):ws[VARBASE+k]=((w[k]^(TAU7 if k==7 else 0))-(K[VARBASE+k]if VARBASE+k in OFFSET else 0))&M32
	for pos,v in TAILMAP.items():ws[pos]=v
	return ws
def _trace(w,prefix=None):
	ws=_exp40(_build_ws(w,prefix));a,b,c,d,e,f,g,h=CV1;A,E,T={0:a,- 1:b,- 2:c,- 3:d},{0:e,- 1:f,- 2:g,- 3:h},{}
	for i in range(ROUNDS):t1=(h+_SIG1(e)+_CH(e,f,g)+K[i]+ws[i])&M32;t2=(_SIG0(a)+_MAJ(a,b,c))&M32;a,b,c,d,e,f,g,h=(t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g;A[i+1],E[i+1],T[i+1]=a,e,t1
	return ws,A,E,T
def state_words(w,prefix=None):_,A,E,_=_trace(w,prefix);r=ROUNDS;return[A[r],A[r- 1],A[r- 2],A[r- 3],E[r],E[r- 1],E[r- 2],E[r- 3]]
def enc_words(w,prefix=None):ws,A,E,T=_trace(w,prefix);r=ROUNDS;bw=[E[r- 3],E[r- 2],A[r- 7],A[r- 6],(T[r- 5]+_CH(A[r- 6]^A[r- 7],A[r- 8],QM))&M32,T[r- 4],(E[r- 5]+_CH(E[r- 2],XM,E[r- 4])+ws[r- 2])&M32,(E[r- 4]+ws[r- 1])&M32];return[bw[PERM[k]]for k in range(8)]
def enc_invert(enc):
	r,bw=ROUNDS,[0]*8
	for k in range(8):bw[PERM[k]]=enc[k]
	e3,e2,a7,a6,Q,T4,X,Y=bw;a5=(Q+(a6&a7&~QM)-(~a6&~a7&QM)+_SIG0(a6))&M32;a4=(T4+_SIG0(a5)+_MAJ(a5,a6,a7))&M32;a3=(e3-a7+_SIG0(a4)+_MAJ(a4,a5,a6))&M32;a2=(e2-a6+_SIG0(a3)+_MAJ(a3,a4,a5))&M32;t1=(X+(e2&e3&~XM)-(e2&~e3&XM)+_SIG1(e2)+K[r- 2])&M32;e1=(a5+t1)&M32;a1=(t1+_SIG0(a2)+_MAJ(a2,a3,a4))&M32;t0=(Y+_SIG1(e1)+_CH(e1,e2,e3)+K[r- 1])&M32;return[(t0+_SIG0(a1)+_MAJ(a1,a2,a3))&M32,a1,a2,a3,(a4+t0)&M32,e1,e2,e3]
def f_scalar(x,n=256):return int_of(enc_words(words_of(x)))&((1<<n)- 1)
PAD2W=tuple(int.from_bytes(PAD2[4*i:4*i+4],"big")for i in range(16))
_KW2=tuple((K[i]+w)&M32 for i,w in enumerate(_exp40(PAD2W)))
def digest_of_state(s):
	cv=[(u+v)&M32 for u,v in zip(CV1,s)];a,b,c,d,e,f,g,h=cv
	for kw in _KW2:t1=(h+_SIG1(e)+_CH(e,f,g)+kw)&M32;t2=(_SIG0(a)+_MAJ(a,b,c))&M32;a,b,c,d,e,f,g,h=(t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g
	return int_of([(u+v)&M32 for u,v in zip(cv,[a,b,c,d,e,f,g,h])])
def digest_of_g(o,qint):return digest_of_state(enc_invert(words_of(o^qint)))
def message(x):return B1+b"".join(v.to_bytes(4,"big")for v in _build_ws(words_of(x)))
RP,RMASK=128,M32|(M32<<128)
def _rep(v):return v|(v<<RP)
class RecProg:
	def __init__(self):
		n=ROUNDS;self.imm,self.init=[],[];MASK,T0,T1,E0,SG,MP,MB,C7,TAUR,XMR,QMR,X0,X1,TA,TB=0,11,12,28,61,40,41,42,39,23,29,57,58,59,60
		fin=list(range(1,9));self.fin=fin;nxt=[200];hregs=[32,33,34,35,36,37];KREG={i:64+i-10 for i in range(10,n-6)};out=[]
		def new():nxt[0]+=1;return nxt[0]
		def S(x,v):
			assert x<128 and x!=127 and v==_rep(v&M32);self.imm.append(v);self.init.append(("S",x,len(self.imm)-1,0))
		def const_pair(a,b):r=new();S(T0,_rep(a));S(T1,_rep(b));self.init.extend([("<",T1,T1,64),("|",r,T0,T1)]);return r
		def s0(x):return _ror(x,7)^_ror(x,18)^(x>>3)
		S(MASK,RMASK);self.init.extend([("<",MB,MASK,64),("|",MP,MASK,MB)])
		for i in range(10,n-6):S(KREG[i],_rep(K[i]))
		PW=PREFIX_WORDS;Cc={k:const_pair((s0(PW[2*k-15])+PW[2*k-16])&M32,(s0(PW[2*k-14])+PW[2*k-15])&M32)for k in(8,9,10)};P3=const_pair(PW[6],PW[7])
		S(C7,_rep(PW[7]))
		for j,k in enumerate(range(2,8)):S(hregs[j],_rep((-K[VARBASE+k])&M32))
		S(TAUR,_rep(TAU7))
		for rk,vk in zip((13,14,16,18,XMR,QMR),(K[n-6],K[n-5],K[n-4],K[n-3],XM,QM)):S(rk,_rep(vk))
		def sigma(dst,src,rs,shr,mask=True,dup=True):
			if dup:out.extend([("<",T0,src,32),("|",T0,src,T0)])
			out.extend([(">",dst,T0,rs[0]),(">",T1,T0,rs[1]),("^",dst,dst,T1),(">",T1,src,shr)if shr else(">",T1,T0,rs[2]),("^",dst,dst,T1)])
			if mask:out.append(("&",dst,dst,MASK))
		def rnd(st,P,wreg,kreg,da=None):
			a,b,c,d,e,f,g,h=st;PN,da,de=new(),da or new(),new()
			sigma(E0,e,(6,11,25),0,False);out.extend([("^",T1,f,g),("&",T1,e,T1),("^",T1,g,T1),("+",E0,h,E0),("+",E0,E0,T1),("+",E0,E0,wreg),("+",E0,E0,kreg)])
			sigma(SG,a,(2,13,22),0,True)
			out.extend([("^",PN,a,b),("&",T0,PN,P),("^",T0,T0,b),("+",T1,SG,T0),("+",de,d,E0),("&",de,de,MASK),("+",da,E0,T1),("&",da,da,MASK)])
			return[da,a,b,c,de,e,f,g],PN
		def sig_pair(dst,src,rs,shr):
			out.extend([("<",T0,src,32),("|",T0,src,T0),(">",dst,T0,rs[0]),(">",T1,T0,rs[1]),("^",dst,dst,T1),(">",T1,src,shr),("^",dst,dst,T1),("&",dst,dst,MP)])
		def build_u(dst,lo,hi):out.extend([(">",TA,lo,64),("&",TA,TA,MASK),("<",TB,hi,64),("&",TB,TB,MB),("|",dst,TA,TB)])
		W=[90+i for i in range(8)];SH=[100+i for i in range(8)]
		for k in range(8):
			if k<2:W[k]=fin[k]
			else:
				if k==7:out.extend([("^",W[k],fin[k],TAUR),("+",W[k],W[k],hregs[k-2]),("&",W[k],W[k],MASK)])
				else:out.extend([("+",W[k],fin[k],hregs[k-2]),("&",W[k],W[k],MASK)])
		out.extend(("<",SH[k],W[k],64)for k in range(8))
		P_,U_={3:P3},{}
		for name,k,a,b in((P_,4,W[0],SH[1]),(P_,5,W[2],SH[3]),(P_,6,W[4],SH[5]),(P_,7,W[6],SH[7]),(U_,3,C7,SH[0]),(U_,4,W[1],SH[2]),(U_,5,W[3],SH[4]),(U_,6,W[5],SH[6])):
			name[k]=new();out.append(("+",name[k],a,b))
		y0,y1=fin[0],fin[1];Er,Ar=new(),new()
		sigma(Er,y0,(6,11,25),0,False);out.extend([("+",Er,Er,y1),("&",Er,Er,MASK)])
		sigma(Ar,y0,(2,13,22),0,False,dup=False);out.extend([("+",Ar,Ar,Er),("&",Ar,Ar,MASK)])
		for k in range(8,20):
			r=P_[k]=new()
			if k<11:
				sig_pair(X1,P_[k-1],(17,19,0),10);out.extend([("+",X1,X1,U_[k-4]),("+",X1,X1,Cc[k])])
			else:
				sig_pair(X0,U_[k-8],(7,18,0),3);sig_pair(X1,P_[k-1],(17,19,0),10);out.extend([("+",X1,X1,U_[k-4]),("+",X1,X1,X0),("+",X1,X1,P_[k-8])])
			if k<19:out.append(("&",r,X1,MP))
			else:P_[k]=X1
			if k<17:U_[k-1]=new();build_u(U_[k-1],P_[k-1],P_[k])
		def word(t):
			if t%2==0:return P_[t//2]
			if t//2 in U_:return U_[t//2]
			r=new();out.append((">",r,P_[t//2],64));return r
		PN10,a10,e10=new(),new(),new();sigma(E0,Er,(6,11,25),0,False)
		out.extend([("&",T1,Er,y0),("+",E0,E0,T1),("+",E0,E0,word(10)),("+",E0,E0,KREG[10])]);sigma(SG,Ar,(2,13,22),0,True)
		out.extend([("^",PN10,Ar,y0),("&",T0,Ar,y0),("+",T1,SG,T0),("&",e10,E0,MASK),("+",a10,E0,T1),("&",a10,a10,MASK)])
		PN11,a11,e11=new(),new(),new();sigma(E0,e10,(6,11,25),0,False)
		out.extend([("^",T1,Er,y0),("&",T1,e10,T1),("^",T1,y0,T1),("+",E0,E0,T1),("+",E0,E0,word(11)),("+",E0,E0,KREG[11])]);sigma(SG,a10,(2,13,22),0,True)
		out.extend([("^",PN11,a10,Ar),("&",T0,PN11,PN10),("^",T0,T0,Ar),("+",T1,SG,T0),("&",e11,E0,MASK),("+",a11,E0,T1),("&",a11,a11,MASK)])
		st,P=[a11,a10,Ar,y0,e11,e10,Er,y0],PN11
		for t in range(12,n-6):st,P=rnd(st,P,word(t),KREG[t],da=fin[7]if t==n-7 else fin[6]if t==n-8 else None)
		ra,rb,rc,rd,re,rf,rg,rh=st;assert ra==fin[7]and rb==fin[6]
		def t1(dst,hr,er,fr,gr,wreg,kreg):
			sigma(E0,er,(6,11,25),0,False);out.extend([("^",T1,fr,gr),("&",T1,er,T1),("^",T1,gr,T1),("+",E0,hr,E0),("+",E0,E0,T1),("+",E0,E0,wreg),("+",dst,E0,kreg)])
		R5,QQ,E5,R4,E4,E3,E2,XX,YY=new(),fin[5],new(),fin[4],new(),fin[3],fin[1],fin[0],fin[2]
		t1(R5,rh,re,rf,rg,word(n-6),13);out.extend([("+",E5,rd,R5),("&",E5,E5,MASK)])
		t1(R4,rg,E5,re,rf,word(n-5),14);out.extend([("+",E4,rc,R4),("&",E4,E4,MASK)])
		t1(E0,rf,E4,E5,re,word(n-4),16);out.extend([("+",E3,rb,E0),("&",E3,E3,MASK)])
		t1(E0,re,E3,E4,E5,word(n-3),18);out.append(("+",E2,ra,E0))
		out.extend([("^",T1,E4,XMR),("&",T1,E2,T1),("^",T1,E4,T1),("+",XX,E5,T1),("+",XX,XX,word(n-2)),("+",YY,E4,word(n-1))])
		out.extend([("^",T0,ra,rb),("^",E0,rc,QMR),("&",T0,T0,E0),("^",T0,QMR,T0),("+",QQ,R5,T0)])
		self.flat=out;self.instr=len(self.init)+len(self.flat);self.mem,self.regs=[0]*64,[0]*320;self.run(self.init);self.mem0,self.regs0=list(self.mem),list(self.regs);self.ops=self.run(self.flat)
	def run(self,recs):
		r,mem,p,flag,pc,cnt=self.regs,self.mem,[0,0,0],False,0,0
		while pc<len(recs):
			op,x,y,z=recs[pc];pc+=1;cnt+=1
			if op=="^":r[x]=r[y]^r[z]
			elif op=="&":r[x]=r[y]&r[z]
			elif op=="|":r[x]=r[y]|r[z]
			elif op=="+":r[x]=(r[y]+r[z])&ALL
			elif op==">":r[x]=r[y]>>z
			elif op=="<":r[x]=(r[y]<<z)&ALL
			elif op=="S":(mem if z else r)[x]=self.imm[y]
			elif op=="L":r[x]=mem[p[z]+y]
			elif op=="T":mem[p[z]+x]=r[y]
			elif op=="R":p[x]=y
			elif op=="A":p[x]+=y
			elif op=="C":flag=p[x]<p[y]
			elif op=="J"and flag:pc=x
		return cnt
	def f(self,xs,fast=True):
		if fast:return[f_scalar(x)for x in xs]
		self.regs[:]=self.regs0
		for k in range(8):self.regs[self.fin[k]]=sum(((x>>(32*(7-k)))&M32)<<(RP*l)for l,x in enumerate(xs))
		self.run(self.flat);return[sum(((self.regs[self.fin[k]]>>(RP*l))&M32)<<(32*(7-k))for k in range(8))for l in range(len(xs))]
_REC=[]
def rec():
	if not _REC:_REC.append(RecProg())
	return _REC[0]
def packed_f(xs,n,qw=None):q=sum(qw[i]<<(32*i)for i in range(8))if qw else 0;return[(v^q)&((1<<n)- 1)for v in rec().f(xs)]
def packed_ops(qw=None):return rec().ops
ZERO,ONE=(0,0),(0,1)
_ADD_HINTS=(0,)*58
EXPECTED_EMITTER_INFO=(43288, 884, 43545, 170690, 0, 0, 33868, 5631, 3789, 173152, 16384, 43583, 29440, 58, 640)
STATIC_SLP_SHA256="a237cb66e9b6e953592acf35d7374c5f560ef9ce5cba950fa57f4a97fcc992eb"
STATIC_C_SHA256="7c1a64809a241c47eddca826f1cef45d5622747b02cadfd9bb91686faa3c2b06"
PREDECESSOR_WASM_SHA256="cf47b49441572ac2a150ea2ff942212d4446d65e93163cffcb6e806c9cf62d8b"
POLARITY_Q=int("a8ee72fa14dcd8cd7edd57f9f83976698518d3e073e7e29972ed31565cab21a9",16)
class Gen:
	def __init__(self,n):
		self.n,self.nodes,self.calls=n,[("c",)],0;self.ahi=0;self.inputs,self.cse=[],{}
		for j in range(n):self.nodes.append(("v",j));self.inputs.append((len(self.nodes)-1,(TAU7>>j)&1))
	def mk(self,op,a,b):
		self.calls+=1
		if a>b:a,b=b,a
		k=self.cse.get((op,a,b))
		if k is None:self.nodes.append((op,a,b));k=self.cse[(op,a,b)]=len(self.nodes)-1
		return k
	def _gate(self,node):
		if node<=self.n or node<len(self.nodes)-8:return None
		g=self.nodes[node];return g if g[0]in("x","a","o")else None
	def XOR(self,x,y):
		self.calls+=1
		if x[0]==0:return(y[0],y[1]^x[1])
		if y[0]==0:return(x[0],x[1]^y[1])
		if x[0]==y[0]:return(0,x[1]^y[1])
		gx,gy=self._gate(x[0]),self._gate(y[0]);inv=x[1]^y[1]
		if gx and gx[0]=="x"and y[0]in gx[1:]:return(gx[2]if gx[1]==y[0]else gx[1],inv)
		if gy and gy[0]=="x"and x[0]in gy[1:]:return(gy[2]if gy[1]==x[0]else gy[1],inv)
		if gx and gy and gx[0]==gy[0]=="x":
			cm=set(gx[1:])&set(gy[1:])
			if cm:c= min(cm);r=self.XOR((gx[2]if gx[1]==c else gx[1],0),(gy[2]if gy[1]==c else gy[1],0));return(r[0],r[1]^inv)
		return(self.mk("x",x[0],y[0]),x[1]^y[1])
	def AND(self,x,y):
		self.calls+=1
		if x[0]==0:return ZERO if x[1]==0 else y
		if y[0]==0:return ZERO if y[1]==0 else x
		if x[0]==y[0]:return x if x[1]==y[1]else ZERO
		if x[1]==0 and y[1]==0:return(self.mk("a",x[0],y[0]),0)
		if x[1]==1 and y[1]==1:return(self.mk("o",x[0],y[0]),1)
		p,q=(x,y)if x[1]==0 else(y,x);return self.XOR(p,(self.mk("a",p[0],q[0]),0))
	def fa(self,a,b,c):
		ops=(a,b,c);cs=[t for t in ops if t[0]==0];vs=[t for t in ops if t[0]!=0];k=0
		for t in cs:k^=t[1]
		if len(vs)==3:
			for pi in range(3):
				o=[vs[j]for j in range(3)if j!=pi]
				if o[0][1]==o[1][1]:p,x,y=vs[pi],o[0],o[1];break
			u=self.XOR(x,p);return self.XOR(u,y),self.XOR(self.AND(u,self.XOR(y,p)),p)
		if len(vs)==2:
			x,y=vs;t=self.XOR(x,y);s=(t[0],t[1]^k)
			if x[1]==y[1]:
				if k==0:return s,self.AND(x,y)
				cr=self.AND((x[0],x[1]^1),(y[0],y[1]^1));return s,(cr[0],cr[1]^1)
			nt=(t[0],t[1]^1);xx=x if x[1]==nt[1]else y
			if k==0:return s,self.AND(xx,nt)
			xx=x if x[1]==t[1]else y;cr=self.AND((xx[0],xx[1]^1),(t[0],t[1]^1));return s,(cr[0],cr[1]^1)
		if len(vs)==1:x=vs[0];k1,k2=cs[0][1],cs[1][1];return(x[0],x[1]^k),(ONE if k1==k2==1 else ZERO if k1==k2==0 else x)
		kk=cs[0][1]+cs[1][1]+cs[2][1];return(ZERO if kk%2==0 else ONE),(ONE if kk>=2 else ZERO)
	def add(self,A,B,cin=ZERO):
		a,b=_fn(A,B);s,c=[],cin
		for i in range(32):
			if i==31:s.append(self.XOR(self.XOR(a(i),b(i)),c))
			else:si,c=self.fa(a(i),b(i),c);s.append(si)
		return s
	def OR(self,x,y):r=self.AND((x[0],x[1]^1),(y[0],y[1]^1));return(r[0],r[1]^1)
	def _col(self,t,u,U,oU,rev=False):
		X,A,O,pt=self.XOR,self.AND,self.OR,U[1]^u[1]
		if t[0][1]==t[1][1]==t[2][1]:(x,y,z),tm=t,(1 if t[0][1]==pt else 2)
		else:
			for zi in((2,1,0)if rev else(0,1,2)):
				if t[zi][1]==pt:r0,r1=[t[j]for j in range(3)if j!=zi];(x,y,z),tm=((r1,r0,t[zi]),0)if r0[1]!=u[1]else((r0,r1,t[zi]),0)if r1[1]!=u[1]else((r0,t[zi],r1),1);break
		if tm==1:w=X(y,U);n8=X(z,w);s=X(x,n8);n6=O(U,X(y,u));return s,(ZERO if oU else X(n6,w)),X(n6,A(n8,X(x,w)))
		if tm==2:w5=X(x,y);w6=X(z,w5);s=X(U,w6);w9=X(u,w6);w10=O(U,(w9[0],w9[1]^1));w11=O(w5,X(x,z));return s,(ZERO if oU else X(w6,(w10[0],w10[1]^1))),X(w10,(w11[0],w11[1]^1))
		n5=X(z,U);n9=X(x,n5);s=X(y,n9);n6=X(x,y);n8=O(U,X(z,u));n11=A((n6[0],n6[1]^1),n9);return s,(ZERO if oU else X(n5,n11)),X(n8,n11)
	def add3(self,A,B,C,cin=0,d0=None,h0=None,u0=None):
		a,b,c=_fn(A,B,C);s=[None]*32
		if h0 is not None:
			sw0,u=self.fa(b(0),c(0),ONE if cin else ZERO);s[0]=self.XOR(u0,sw0);w=self.XOR(h0,sw0)
			if u0[0]and w[0]and u0[0]!=w[0]and u0[1]!=w[1]:cm=self.XOR(self.AND((u0[0],u0[1]^1),w),sw0)
			else:cm=self.XOR(self.AND(u0,w),h0)
			U=self.XOR(u,cm)
		elif cin==0:
			s[0],U=self.fa(a(0),b(0),c(0))
			if d0 is not None:s[0],u=self.fa(s[0],d0,ZERO);U=self.XOR(U,u)
			else:u=ZERO
		elif cin==2:s[0],c0=self.fa(a(0),b(0),c(0));u,U=ONE,(c0[0],c0[1]^1)
		else:
			ops=(a(0),b(0),c(0))
			for pi in range(3):
				o=[ops[j]for j in range(3)if j!=pi]
				if o[0][1]==o[1][1]:p,x,y=ops[pi],o[0],o[1];break
			u0=self.XOR(x,p);s[0]=self.XOR(u0,(y[0],y[1]^1));u,U=p,self.OR(u0,self.XOR(y,p))
		for i in range(1,31):s[i],u,U=self._col((a(i),b(i),c(i)),u,U,i==30)
		s[31]=self.XOR(self.XOR(self.XOR(a(31),b(31)),c(31)),U);return s
	def add2c(self,A,B,cv):
		a,b=_fn(A,B);cin=1 if _tz((cv-1)&M32)>_tz(cv)else 0;cv2=(cv-cin)&M32
		if not cv2:return self.add(a,b,ONE if cin else ZERO)
		k,s,c=_tz(cv2),[None]*32,ONE if cin else ZERO
		for i in range(k):s[i],c=self.fa(a(i),b(i),c)
		if k==31:s[31]=self.XOR(self.XOR(a(31),b(31)),(c[0],c[1]^1));return s
		ops=(a(k),b(k),c)
		for pi in range(3):
			o=[ops[j]for j in range(3)if j!=pi]
			if o[0][1]==o[1][1]:p,x,y=ops[pi],o[0],o[1];break
		u0=self.XOR(x,p);s[k]=self.XOR(u0,(y[0],y[1]^1));u,U,C=p,self.OR(u0,self.XOR(y,p)),_constw(cv2)
		for i in range(k+1,31):s[i],u,U=self._col((C[i],a(i),b(i)),u,U,i==30,True)
		s[31]=self.XOR(self.XOR(self.XOR(a(31),b(31)),C[31]),U);return s
	def _baseline(self,cv,vs,fb=None,cid=None):
		if len(vs)==2 and cv and fb is None:return self.add2c(vs[0],vs[1],cv)
		bb=fb if fb is not None else(max(range(len(vs)),key=lambda k:(_tz((cv-k)&M32),-k))if CIN and cv else 0)
		if len(vs)==4 and bb==0 and not cv:A,B,D,C=vs;s=self.add3(A,B,C,0,D[0]);return self.add(s,[ZERO]+D[1:])
		ub=0
		while len(vs)>2:c3=min(bb-ub,2);ub+=c3;vs=[self.add3(*vs[:3],c3)]+vs[3:]
		s=vs[0]
		for w in vs[1:]:c1=1 if ub<bb else 0;ub+=c1;s=self.add(s,w,ONE if c1 else ZERO)
		cv=(cv-ub)&M32
		if cv:
			out=self.add(s,_constw(cv));sp=getattr(self,"split",None)
			if sp is not None:sp[tuple(out)]=(s,cv)
			return out
		return s
	def _choice(self,op,mask):
		pick=[op[i]for i in range(len(op))if(mask>>i)&1];rest=[op[i]for i in range(len(op))if not((mask>>i)&1)];first=self.add3(*pick)
		if not rest:return first
		if len(rest)==1:return self.add(first,rest[0])
		if len(rest)==2:return self.add3(first,*rest)
		assert 0
	def addm(self,*ws,force_bb=None):
		cv,vs=0,[]
		for w in ws:
			if all(x[0]==0 for x in w):cv+=sum(x[1]<<i for i,x in enumerate(w))
			else:vs.append(w)
		cv&=M32
		if not vs:return _constw(cv)
		cid=self.ahi;self.ahi+=1;hint=_ADD_HINTS[cid]
		if hint and force_bb is None:op=list(vs)+([_constw(cv)]if cv else[]);assert hint<(1<<len(op))and hint.bit_count()==3;return self._choice(op,hint)
		return self._baseline(cv,list(vs),force_bb,cid)
	def xorw(self,A,B):return[self.XOR(a,b)for a,b in zip(A,B)]
	def _exists(self,op,a,b):
		if b<=self.n:return(op,a,b)in self.cse
		return any(self.nodes[i]==(op,a,b)for i in range(max(self.n+1,len(self.nodes)-8),len(self.nodes)))
	def _xor_plain(self,x,y):
		if x[0]==0 or y[0]==0 or x[0]==y[0]:return False
		gx,gy=self._gate(x[0]),self._gate(y[0])
		if gx and gx[0]=="x"and y[0]in gx[1:]:return False
		if gy and gy[0]=="x"and x[0]in gy[1:]:return False
		if gx and gy and gx[0]==gy[0]=="x"and set(gx[1:])&set(gy[1:]):return False
		return not self._exists("x",min(x[0],y[0]),max(x[0],y[0]))
def _tz(v):return 32 if v==0 else(v&-v).bit_length()-1
def _constw(v):return[ONE if(v>>i)&1 else ZERO for i in range(32)]
def _sigb(g,A,r1,r2,r3,shift,j):return g.XOR(g.XOR(A[(j+r1)%32],A[(j+r2)%32]),(A[j+r3]if j+r3<32 else ZERO)if shift else A[(j+r3)%32])
def _sigma(g,A,r1,r2,r3,shift):return[_sigb(g,A,r1,r2,r3,shift,j)for j in range(32)]
def _add_u(g,A,u,c1=0,ch1=None):
	s=[None]
	if ch1 is not None:s1,c=g.fa(A[1],ch1,ONE if c1 else ZERO);s.append(s1)
	elif c1:s.append((u[1][0],u[1][1]^1));c=g.OR(A[1],u[1])
	else:s.append(u[1]);c=g.AND(A[1],(u[1][0],u[1][1]^1))
	for i in range(2,31):
		s.append(g.XOR(u[i],c));w=g.XOR(A[i],c)
		if u[i][0]and w[0]and u[i][0]!=w[0]and u[i][1]!=w[1]:c=g.XOR(g.AND((u[i][0],u[i][1]^1),w),c)
		else:c=g.XOR(g.AND(u[i],w),A[i])
	s.append(g.XOR(u[31],c));return s
def _col_uc(g,hw,ui,u,U,cb,ch,oU):
	idx=(cb<<4)|hw[1]|(ui[1]<<1)|(u[1]<<2)|(U[1]<<3);code=UCD[64+idx]if oU else UCD[2*idx+ch]
	if not code:w6=(ui[0],ui[1]^cb);s=g.XOR(U,w6);w9=g.XOR(u,w6);w10=g.OR(U,(w9[0],w9[1]^1));w11=g.OR(ui,(hw[0],hw[1]^cb));return s,(ZERO if oU else g.XOR(w6,(w10[0],w10[1]^1))),g.XOR(w10,(w11[0],w11[1]^1))
	ops=("x","a","o");sr=g.mk("x",ui[0],U[0]);rs=[hw[0],ui[0],u[0],U[0],sr]if oU and((code>>26)&1)else[ui[0],u[0],U[0],sr,g.mk("a"if ui[1]else "o",hw[0],ui[0])]
	for q in range(3):c=(code>>(8*q))&255;rs.append(g.mk(ops[c&3],rs[(c>>2)&7],rs[c>>5]))
	a3=(code>>24)&3;Ur=g.mk("x",rs[4+a3],rs[7])if a3<3 else rs[7];return(sr,ui[1]^U[1]^cb),(ZERO if oU else(rs[4+((code>>26)&3)],(code>>28)&1)),(Ur,(code>>29)&1)
def _adduc(g,A,u,cv,c1=0,ch1=None):
	if not cv:return _add_u(g,A,u,c1,ch1),0
	k=_tz(cv)
	if k<=1 or k>=31:return _add_u(g,A,u,c1,ch1),cv
	dc,dh=[[[0,0],[0,0]]for _ in range(31)],[[[0,0],[0,0]]for _ in range(31)];cb30=(cv>>30)&1
	for pu in(0,1):
		for pU in(0,1):code=UCD[64+((cb30<<4)|A[30][1]|(u[30][1]<<1)|(pu<<2)|(pU<<3))];dc[30][pu][pU]=(5+((code>>27)&1))if code else 6
	for i in range(29,k,-1):
		cb=(cv>>i)&1
		for pu in(0,1):
			for pU in(0,1):
				idx=(cb<<4)|A[i][1]|(u[i][1]<<1)|(pu<<2)|(pU<<3)
				if not UCD[2*idx]:dc[i][pu][pU]=7+dc[i+1][cb][0]
				else:
					bc,bch=999,0
					for ch in(0,1):
						code=UCD[2*idx+ch]
						if code:
							tc=6+dc[i+1][(code>>28)&1][(code>>29)&1]
							if tc<bc:bc,bch=tc,ch
					dc[i][pu][pU],dh[i][pu][pU]=bc,bch
	out=[None]*32
	if ch1 is not None:out[1],c=g.fa(A[1],ch1,ONE if c1 else ZERO)
	elif c1:out[1],c=(u[1][0],u[1][1]^1),g.OR(A[1],u[1])
	else:out[1],c=u[1],g.AND(A[1],(u[1][0],u[1][1]^1))
	for i in range(2,k):
		out[i]=g.XOR(u[i],c);w=g.XOR(A[i],c)
		if u[i][0]and w[0]and u[i][0]!=w[0]and u[i][1]!=w[1]:c=g.XOR(g.AND((u[i][0],u[i][1]^1),w),c)
		else:c=g.XOR(g.AND(u[i],w),A[i])
	pw=A[k][1]^c[1];cck=3 if u[k][1]==pw else 4;pUk=0 if(u[k][1]==0 and pw==0)else 1;cmk=cck+(1 if k==30 else min(dc[k+1][A[k][1]][pUk],dc[k+1][c[1]][pUk])+1);base=6*(31-k);pcu,pcc=c[1],0;bm,bc=(k,cmk)if cmk<base else(31,base)
	for i in range(k,30):
		pti,pwi=u[i][1]^pcu,A[i][1]^pcu;pcun=(pwi^pcu)if u[i][1]!=pwi else(u[i][1]^A[i][1]);cb=(cv>>i)&1;pccn=pti if i==k else(pti if pti==pcc else cb);pcu,pcc=pcun,pccn;m,pUm=i+1,pcu^pcc;cm=6*(m-k)+min(dc[m][pcu][pUm],dc[m][pcc][pUm])
		if cm<bc:bc,bm=cm,m
	if bm==31:
		for i in range(k,31):
			out[i]=g.XOR(u[i],c);w=g.XOR(A[i],c)
			if u[i][0]and w[0]and u[i][0]!=w[0]and u[i][1]!=w[1]:c=g.XOR(g.AND((u[i][0],u[i][1]^1),w),c)
			else:c=g.XOR(g.AND(u[i],w),A[i])
		out[31]=g.XOR(u[31],c);return out,cv
	if bm==k:
		s0=g.XOR(u[k],c);out[k]=(s0[0],s0[1]^1)
		if u[k][0]>g.n and A[k][0]>g.n and c[0]>g.n and len({u[k][0],A[k][0],c[0]})==3 and u[k][1]==1 and A[k][1]==c[1]and g._xor_plain(A[k],c):t2=g.mk("x",A[k][0],s0[0]);Ucs=(g.mk("a",u[k][0],t2),1)
		else:Ucs=g.OR(u[k],g.XOR(A[k],c))
		ucs=(A[k]if dc[k+1][A[k][1]][Ucs[1]]<=dc[k+1][c[1]][Ucs[1]]else c)if k<30 else ZERO;sc=k+1
	else:
		cu,cc,cw=c,ZERO,_constw(cv)
		for i in range(k,bm):
			ti=g.XOR(u[i],cu);w=g.XOR(A[i],cu)
			if u[i][0]and w[0]and u[i][0]!=w[0]and u[i][1]!=w[1]:cu=g.XOR(g.AND((u[i][0],u[i][1]^1),w),cu)
			else:cu=g.XOR(g.AND(u[i],w),A[i])
			out[i],cc=g.fa(ti,cw[i],cc)
		Ucs=g.XOR(cu,cc);ucs=cu if dc[bm][cu[1]][Ucs[1]]<=dc[bm][cc[1]][Ucs[1]]else cc;sc=bm
	for i in range(sc,31):cb=(cv>>i)&1;ch=0 if i==30 else dh[i][ucs[1]][Ucs[1]];out[i],ucs,Ucs=_col_uc(g,A[i],u[i],ucs,Ucs,cb,ch,i==30)
	s31=g.XOR(u[31],Ucs);out[31]=(s31[0],s31[1]^((cv>>31)&1));return out,0
def _t1hg(g,e,f,gg,h,hg,Wd,d=None):
	sp=getattr(g,"split",{});nf,ng,nw,fg,ev=g.nf,g.ng,[0]*32,[None]*32,list(e)
	for j in range(32):
		if j!=1 and e[j][0]>256 and f[j][0]and gg[j][0]and e[j][1]!=f[j][1]^gg[j][1]:
			if nf[j]:fg[j]=g.XOR((nf[j],f[j][1]^1),gg[j])
			elif ng[j]:fg[j]=g.XOR(f[j],(ng[j],gg[j][1]^1))
			else:fg[j]=g.XOR(f[j],gg[j]);nw[j]=g.mk("n",e[j][0],e[j][0]);ev[j]=(nw[j],e[j][1]^1)
		else:fg[j]=g.XOR(f[j],gg[j])
	g.nf,g.ng=nw,nf;hh=any(x[0]!=0 for x in h);ch1=g.XOR(f[1],g.AND((e[1][0],e[1][1]^1),fg[1]))if(hh and e[1][0]and fg[1][0]and e[1][1]!=fg[1][1])else None;u=[None if(j==1 and ch1 is not None)else g.XOR(hg[j],g.AND(ev[j],fg[j]))for j in range(32)];s1=lambda j:_sigb(g,e,6,11,25,False,j);cv,vs=0,[s1]
	for w in Wd:
		if all(x[0]==0 for x in w):cv+=sum(x[1]<<i for i,x in enumerate(w))
		else:vs.append(w)
	cv&=M32;hd=d is not None and any(x[0]!=0 for x in d)
	if hh and len(vs)==2:
		if not cv:t=_add_u(g,h,u,0,ch1);return g.add3(t,vs[0],vs[1],0,None,h[0],u[0]),fg,0
		p1=None if ch1 is not None else(1 if(h[1][0]and u[1][0]and h[1][1]==u[1][1])else 0);cands=[(vs[1],cv)]
		if tuple(vs[1])in sp:sr,cr=sp[tuple(vs[1])];cands.append((sr,(cv+cr)&M32))
		best=None
		for wc,cc in cands:
			for c0 in(0,1):
				for c1 in(0,1):
					for d_ in((0,1)if hd else(0,)):
						tot=c0+2*c1+d_;b1=1 if(p1 is None or c1==p1)else 0;sc=(2*_tz((cc-tot)&M32)+b1,-tot,-d_)
						if best is None or sc>best[0]:best=(sc,c0,c1,d_,wc,cc)
		_,c0,c1,dl,wb,cb=best;cv2=(cb-c0-2*c1-dl)&M32;t,rem=_adduc(g,h,u,cv2,c1,ch1);s=g.add3(t,vs[0],wb,c0,None,h[0],u[0]);return(g.add(s,_constw(rem))if rem else s),fg,dl
	return g.addm(u,_sigma(g,e,6,11,25,False),*Wd),fg,0
def _rnd2(g,st,Wd):
	a,b,c,d,e,f,gg,h,prev,hg=st;t1,fg,delta=_t1hg(g,e,f,gg,h,hg,Wd,d);ne=g.add(d,t1,ONE if delta else ZERO);ab,mj=[None]*32,[None]*32
	def mb(j):
		ab[j]=g.XOR(a[j],b[j])
		if c[j]==ZERO:mj[j]=g.AND(a[j],b[j])
		elif ab[j][0]and prev[j][0]and ab[j][0]!=prev[j][0]and ab[j][1]!=prev[j][1]:mj[j]=g.XOR(g.AND((ab[j][0],ab[j][1]^1),prev[j]),c[j])
		else:mj[j]=g.XOR(g.AND(ab[j],prev[j]),b[j])
		return mj[j]
	if all(x[0]==0 for x in b):
		S0=_sigma(g,a,2,13,22,False)
		for j in range(32):mb(j)
		na=g.add3(t1,S0,mj,delta)if delta else g.addm(t1,S0,mj)
	else:g.ahi+=(not delta);na=g.add3(t1,lambda j:_sigb(g,a,2,13,22,False,j),mb,delta)
	return(na,a,b,c,ne,e,f,gg,ab,fg)
def _ch3(g,cs,B,e,f,gg,hg,kv):
	X,AN,OR=g.XOR,g.AND,g.OR;fg=[X(f[j],gg[j])for j in range(32)];s,R1,R2,u,U=[None]*32,[None]*32,[None]*32,ONE,ZERO
	for i in range(32):
		sm=not(e[i][0]and fg[i][0]and e[i][1]!=fg[i][1]);cp=(gg[i][1]^(e[i][1]&fg[i][1]))if sm else(f[i][1]^e[i][1]^1);z,R1[i],R2[i],x,pt,oU=cs[0][i],cs[1][i],cs[2][i],B[i],U[1]^u[1],i==30;pw5,ok,b1,b2=x[1]^cp,(i in(0,31)and sm),0,0
		if sm and 0<i<31:
			for k in range(3):
				w=cs[k][i];wb=w[1];pw6=wb^pw5;ca=(wb in(cp,x[1]))and(pw6!=pt or pw6!=u[1]);cb=wb==pt and cp!=u[1]
				if ca or cb or(u==ONE and wb==U[1]==pw5!=x[1]):z,R1[i],R2[i],ok,b1,b2=w,cs[k==0][i],cs[2-(k==2)][i],1,ca,cb;break
		w5=X(hg[i],AN(e[i],fg[i]))if ok else X(gg[i]if sm else f[i],AN(e[i]if sm else(e[i][0],e[i][1]^1),fg[i]))
		if i==0:
			if ok:u0=X(z,x);s[0]=X(z,w5);c0=X(AN(u0,w5),x)if z[1]==cp else X(AN(u0,(w5[0],w5[1]^1)),z)
			else:s[0],c0=g.fa(z,x,w5)
			U=(c0[0],c0[1]^1)
		elif i==31:s[31]=X(X(z,w5)if ok else X(X(z,x),w5),U)
		elif not ok:s[i],u,U=g._col((z,x,w5),u,U,oU)
		elif b1:
			w6=X(z,w5);s[i]=X(U,w6);w11=OR(w5,X(x,z)if z[1]==cp else X(x,w6))
			if(z[1]^pw5)!=pt:w9=X(u,w6);w10=OR(U,(w9[0],w9[1]^1));u,U=(ZERO if oU else X(w6,(w10[0],w10[1]^1))),X(w10,(w11[0],w11[1]^1))
			else:w9=X(u,s[i]);w10=AN((U[0],U[1]^1),w9);u,U=(ZERO if oU else X(w6,w11)),X(w10,w11)
		elif b2:n5=X(z,U);n9=X(x,n5);s[i]=X(w5,n5);n8=OR(U,X(z,u));n11=AN((w5[0],w5[1]^1),n9);u,U=(ZERO if oU else X(n5,n11)),X(n8,n11)
		else:n5=X(z,U);w5U=X(w5,U);s[i]=X(w5,n5);g1=OR((x[0],x[1]^1),w5);g2=AN(n5,w5U);u,U=(ZERO if oU else X(w5,(g1[0],g1[1]^1))),X(g1,g2)
	return g.addm(s,R1,R2,_constw(kv)),fg
def _net_u(G=Gen):
	g=G(256);g.split={};g.nf=g.ng=[0]*32;Y=[[g.inputs[32*(7-k)+j]for j in range(32)]for k in range(8)];W=[None]*ROUNDS
	for i in range(PRE):W[i]=_constw(PREFIX_WORDS[i])
	for k in range(8):pos=VARBASE+k;W[pos]=g.addm(Y[k],_constw((-K[pos])&M32))if pos in OFFSET else Y[k]
	for pos,val in TAILMAP.items():W[pos]=_constw(val)
	wd=lambda i:(Y[i-VARBASE],)if i in OFFSET else(_constw(K[i]),W[i]);z,nk9=_constw(0),_constw((-K[9])&M32);st=(Y[0],z,z,z,Y[0],z,z,nk9,z,nk9);r=ROUNDS;s0f=lambda A:lambda j:_sigb(g,A,7,18,3,True,j);s1f=lambda A:lambda j:_sigb(g,A,17,19,10,True,j)
	def make_w(i):
		if W[i]is not None:return
		if i>=r-2:W[i]=g.add3(W[i-16],s0f(W[i-15]),W[i-7]);return
		if i==21:s0=_sigma(g,W[6],7,18,3,True);v=sum(s0[b][1]<<b for b in range(32));g.ahi+=1;W[21]=g.add2c(Y[6],s1f(W[19]),(PREFIX_WORDS[5]+v-K[14])&M32);return
		if i>=24 and not _ADD_HINTS[g.ahi]:g.ahi+=1;s=g.add3(W[i-16],s0f(W[i-15]),s1f(W[i-2]),0,W[i-7][0]);W[i]=g.add(s,[ZERO]+W[i-7][1:]);return
		w_m7=(Y[i-15],_constw((-K[i-7])&M32))if i in(17,21,22)else(W[i-7],);W[i]=g.addm(W[i-16],_sigma(g,W[i-15],7,18,3,True),*w_m7,_sigma(g,W[i-2],17,19,10,True),force_bb=None)
	for i in range(9,r):
		if i>=16:
			make_w(i)
			if i==31:make_w(32)
		if i<r-NTAIL:
			st=_rnd2(g,st,wd(i))
	if TAILB:a6,a7,a8,a9,e6,e7,e8,e9,prev,hg=st;T5,fg,_=_t1hg(g,e6,e7,e8,e9,hg,(_constw(K[r-6]-1),W[r-6]));e5=g.add(a9,T5,ONE);mj=[g.OR((ab[0],ab[1]^1),a8[j])if(QM>>j)&1 else g.AND(ab,a8[j])for j in range(32)for ab in(g.XOR(a6[j],a7[j]),)];Q=g.add(T5,mj,ONE);T4,fg,_=_t1hg(g,e5,e6,e7,e8,fg,wd(r-5));e4=g.add(a8,T4);e3,fg=_ch3(g,[W[r-4],a7,_sigma(g,e4,6,11,25,False)],e7,e4,e5,e6,fg,K[r-4]-2);e2,_=_ch3(g,[W[r-3],a6,_sigma(g,e3,6,11,25,False)],e6,e3,e4,e5,fg,K[r-3]-2);X=g.addm(W[r-2],_sigma(g,W[r-4],17,19,10,True),e5,[g.OR(e2[j],e4[j])if(XM>>j)&1 else g.AND((e2[j][0],e2[j][1]^1),e4[j])for j in range(32)]);Y_out=g.addm(W[r-1],_sigma(g,W[r-3],17,19,10,True),e4);bw=[e3,e2,a7,a6,Q,T4,X,Y_out];out=[bw[PERM[k]]for k in range(8)];assert g.ahi==len(_ADD_HINTS);return g,[t for w in out for t in w]
MAX_NODES=43583
MAX_RECORDS=43288
CSE_PROBE_LIMIT=8
class BGen(Gen):
	def __init__(self,n,run,pas):self.n,self.run,self.pas,self.calls=n,run,pas,0;self.ahi=0;self.inputs=[(j+1,(TAU7>>j)&1)for j in range(n)];self.nn,self.rn,self.ncse,self.mp=n+1,0,0,0;self.recent,self.cse_k,self.cse_v=[None]*8,[0]*1024,[None]*1024
	def _gate(self,node):
		for d in range(min(8,self.rn)):
			r=self.recent[(self.rn-1-d)&7]
			if r[3]==node:return r[:3]
		return None
	def _new(self,op,a,b):
		k,self.nn=self.nn,self.nn+1
		if k>=MAX_NODES:self.run.err=1;return 0
		if self.pas==0:
			if self.run.uses[a]==255 or self.run.uses[b]==255:self.run.err=6
			self.run.uses[a]+=1;self.run.uses[b]+=1
		else:self.run.alloc(op,k,a,b)
		return k
	def mk(self,op,x,y):
		self.calls+=1
		if x>y:x,y=y,x
		a,b=x,y
		if b<=256:
			key=({"x":1,"a":2,"o":3}[op])|(a<<2)|(b<<11);p=((key*2654435761)&M32)>>22;prb=1
			while self.cse_k[p]:
				if self.cse_k[p]==key:self.mp=max(self.mp,prb);return self.cse_v[p]
				p=(p+1)&1023;prb+=1
				if prb>CSE_PROBE_LIMIT:self.run.err=16;return 0
			self.mp=max(self.mp,prb);self.ncse+=1
			if self.ncse>900:self.run.err=10
			s=self._new(op,a,b);self.cse_k[p],self.cse_v[p]=key,s
		else:
			for d in range(min(8,self.rn)):
				r=self.recent[(self.rn-1-d)&7]
				if r[:3]==(op,a,b):return r[3]
			s=self._new(op,a,b)
		self.recent[self.rn&7]=(op,a,b,s);self.rn+=1;return s
	def _exists(self,op,a,b):
		if b<=self.n:
			key=({"x":1,"a":2,"o":3}[op])|(a<<2)|(b<<11);p=((key*2654435761)&M32)>>22
			while self.cse_k[p]:
				if self.cse_k[p]==key:return True
				p=(p+1)&1023
			return False
		return any(self.recent[(self.rn-1-d)&7][:3]==(op,a,b)for d in range(min(8,self.rn)))
_M8,_M14=(1<<352)-(1<<320),(1<<480)-(1<<448)
_MF=((1<<512)-(1<<384),(1<<512)-(1<<416),(1<<512)-(1<<448),_M14,0)
def _pick(f,p):
	for q in(p,*_MF):
		if f&~q:m=f&~q;return(m&-m).bit_length()-1
	return-1
class BoundedEmitter:
	def __init__(self):self.uses,self.err,self.records=[0]*MAX_NODES,0,[]
	def emit(self,op,d,a,b):
		if len(self.records)>=MAX_RECORDS or max(d,a,b)>=1024:self.err=5;return
		self.records.append((op,d,a,b))
	def take(self,pf=None,p=0):
		r=pf if pf is not None and self.free>>pf&1 else _pick(self.free,p)
		if r<0:self.err=8;return 0
		self.free&=~(1<<r);return r
	def alloc(self,op,k,x,y):
		self.uses[x]-=1;self.uses[y]-=1;dx,dy=self.uses[x]==0,self.uses[y]==0;w=256+self.order[self.co][1]if self.co<len(self.order)and self.order[self.co][0]==k else None;b=~((self.pend if k<self.f0-900 else self.pend&~_M14)&~_M8)if self.uses[k]<=2 and k<self.f1-900 and w is None else self.pend;okx=dx and(not(b>>self.reg[x]&1)or self.reg[x]==w);oky=dy and(not(b>>self.reg[y]&1)or self.reg[y]==w);dst=self.take(w)if w is not None and self.free>>w&1 else w if(dx and self.reg[x]==w)or(dy and self.reg[y]==w)else self.reg[x]if okx else self.reg[y]if oky else None
		if dx and self.reg[x]!=dst:self.free|=1<<self.reg[x]
		if dy and self.reg[y]!=dst:self.free|=1<<self.reg[y]
		if dst is None:dst=self.take(p=b)
		if dst==w:self.pend&=~(1<<dst)
		self.emit({"x":1,"a":2,"o":3,"n":6}[op],dst,self.reg[x],self.reg[y]);self.reg[k]=dst
		while self.co<len(self.order)and self.order[self.co][0]==k:self.oreg[self.order[self.co][1]]=dst;self.co+=1
		if not self.uses[k]:self.err=9;self.free|=1<<dst
	def run(self):
		g0,out0=_net_u(lambda n:BGen(n,self,0));nodes,self.calls=g0.nn,g0.calls;self.onode=[x[0]for x in out0];self.oneg=[x[1]for x in out0];self.order=sorted((n,i)for i,n in enumerate(self.onode)if n)
		for n,_ in self.order:self.uses[n]+=1
		self.f0,self.f1=self.order[0][0],self.order[32][0];self.free=sum(1<<r for r in range(REGISTERS)if r<256 or r>=512);self.pend=sum(1<<(256+i)for i,n in enumerate(self.onode)if n);self.reg={n:INREG(n-1)for n in range(1,257)};self.oreg,self.co=[0]*256,0
		while self.co<len(self.order)and self.order[self.co][0]<=256:n,i=self.order[self.co];self.oreg[i]=INREG(n-1);self.co+=1
		for n in range(1,257):
			if not self.uses[n]:self.free|=1<<INREG(n-1)
		g1,out1=_net_u(lambda n:BGen(n,self,1));self.calls+=g1.calls;self.mp=max(g0.mp,g1.mp);assert out1==out0 and self.mp<=CSE_PROBE_LIMIT;todo=[(i,self.oreg[i])for i,n in enumerate(self.onode)if n and self.oreg[i]!=256+i];moves=0
		while todo:
			srcs=[s for _,s in todo];k=next((k for k,(i,s)in enumerate(todo)if 256+i not in srcs),None)
			if k is None:s,t=todo[0][1],self.take();self.emit(4,t,s,0);moves+=1;todo=[(i,t if r==s else r)for i,r in todo]
			else:i,s=todo.pop(k);self.emit(4,256+i,s,0);moves+=1
		for i,n in enumerate(self.onode):
			if not n:self.emit(5,256+i,self.oneg[i],0)
		top=max(max(r[1:4])if r[0]<=3 or r[0]==6 else max(r[1:3])if r[0]==4 else r[1]for r in self.records)+1;q=sum(self.oneg[i]<<(32*(7-i//32)+i%32)for i in range(256)if self.onode[i]);counts=[sum(r[0]==op or(op==1 and r[0]==6)for r in self.records)for op in(1,2,3)];info=(len(self.records),top,nodes,self.calls,moves,self.err,*counts,4*MAX_RECORDS,COUNTERS,MAX_NODES,GEN_STATE_BYTES,len(_ADD_HINTS),GEN_CONSTANT_BYTES);return info,q,self.records
def _encode_body(records):
	out=bytearray()
	for op,d,a,b in records:assert op in(1,2,3,6)and max(d,a,b)<1024;out+=((3 if op==6 else op-1)|(d<<2)|(a<<12)|(b<<22)).to_bytes(4,"little")
	return bytes(out)
def bounded_check(pr):info,q,records=BoundedEmitter().run();py=[({"^":1,"&":2,"|":3,"M":4,"S":5,"~":6}[o],d,a,b)for o,d,a,b in pr.recs];assert info==EXPECTED_EMITTER_INFO;assert q==pr.qint==POLARITY_Q and records==py;assert hashlib.sha256(GEN_C.encode()).hexdigest()==STATIC_C_SHA256;stream=_encode_body(records);digest=hashlib.sha256(stream).hexdigest();assert len(stream)==4*pr.instr and digest==STATIC_SLP_SHA256;return info,digest
def _alloc(g,nin,fixed,outs,tgt,free0,E):
	N=g.nodes;uses=[0]*len(N);want={}
	for _,x,y in N[nin+1:]:uses[x]+=1;uses[y]+=1
	for i,(n,_)in enumerate(outs):uses[n]+=1;want.setdefault(n,tgt[i])
	oids=sorted(want);f0,f1=oids[0],oids[32];reg=dict(fixed);free=sum(1<<r for r in free0 if r not in fixed.values())|sum(1<<r for v,r in fixed.items()if not uses[v]);pend=sum(1<<tgt[i]for i,(n,_)in enumerate(outs)if n)
	def take(w=None,p=0):nonlocal free;r=w if w is not None and free>>w&1 else _pick(free,p);free&=~(1<<r);return r
	for k in range(nin+1,len(N)):
		op,x,y=N[k];uses[x]-=1;uses[y]-=1;dying=[v for v in(x,y)if not uses[v]];w=want.get(k);p=~((pend if k<f0-900 else pend&~_M14)&~_M8)if(uses[k]<=2 and k<f1-900 and w is None)else pend;ok=[reg[v]for v in dying if not p>>reg[v]&1 or reg[v]==w];dst=take(w)if w is not None and free>>w&1 else w if any(reg[v]==w for v in dying)else ok[0]if ok else None
		for v in dying:
			if reg[v]!=dst:free|=1<<reg[v]
		if dst is None:dst=take(p=p)
		reg[k]=dst
		if dst==w:pend&=~(1<<w)
		E(({"x":"^","a":"&","o":"|","n":"~"}[op],dst,reg[x],reg[y]))
	return sum(reg[n]!=tgt[i]for i,(n,_)in enumerate(outs)if n)
def INREG(j):return 256+32*(7-j//32)+j%32
def assemble():info,q,records=BoundedEmitter().run();assert info[4:6]==(0,0);_QM[:]=[q];return[({1:"^",2:"&",3:"|",6:"~"}[op],d,a,b)for op,d,a,b in records],info[4],info[3]
class Prog:
	def __init__(self):self.recs,self.moves,self.calls=assemble();self.q,self.qint,self.pin=[0]*256,_QM[0],[0]*256;self.qwords=[(self.qint>>(32*i))&M32 for i in range(8)];self.instr=self.kernel=len(self.recs);self.nregs=max(max(r[1:4])for r in self.recs)+1;self.compile()
	def run(self,pc,end,regs):
		for op,d,a,b in self.recs[pc:end]:regs[d]=regs[a]^regs[b]if op=="^"else regs[a]&regs[b]if op=="&"else regs[a]|regs[b]if op=="|"else regs[a]^ALL
		return end-pc
	def compile(self):
		ns,fs={"ALL":ALL},[]
		for a in range(0,len(self.recs),4096):exec(compile("def c(r):\n"+"".join((" r[%d]=r[%d]^ALL\n"%(d,x))if o=="~"else(" r[%d]=r[%d]%sr[%d]\n"%(d,x,o,y))for o,d,x,y in self.recs[a:a+4096]),"<p>","exec"),ns);fs.append(ns["c"])
		self.ns=ns;self.fast=lambda r:[c(r)for c in fs]
	def step(self,*planes):
		regs=[0]*REGISTERS
		for j,pl in enumerate(planes):regs[INREG(j)]=pl
		self.fast(regs);return[regs[INREG(j)]for j in range(len(planes))]
_TM={1<<k:sum(1<<c for c in range(256)if not c>>k&1)for k in range(8)}
def transpose(rows):
	R=list(rows)+[0]*(256-len(rows));s=128
	while s:
		m=_TM[s]
		for i in range(256):
			if not i&s:t=((R[i]>>s)^R[i+s])&m;R[i+s]^=t;R[i]^=t<<s
		s>>=1
	return R
def pack_lanes(xs,n,pin):T=transpose(xs);return[T[j]^(ALL if pin[j]else 0)for j in range(n)]
def lanes_of(planes,n,pin):T=transpose([planes[j]^(ALL if pin[j]else 0)for j in range(n)]);return T[:256]
def lane_value(planes,l,pin,n):
	x=0
	for j in range(n):x|=(((planes[j]>>l)&1)^pin[j])<<j
	return x
def set_lane(planes,l,x,pin,n):bit=1<<l;return[(planes[j]&~bit)|((((x>>j)&1)^pin[j])<<l)for j in range(n)]
LAMBDA=Fraction(497,1000)
CUTLOSS=Fraction(15,100000)
TAIL_AGES=1e-6
CMAX=7
CUT_HALT_ORDER=CMAX+1
P_MIN=0.390000001
GRAIN=10**21
STAGE1_PLANES=20
CASCADE_K0=11
CASCADE_L1_OPS=16
CASCADE_L1_CODE=16
STAGE1_HIT_BITS=32
CASCADE_L2_PLANES=12
CASCADE_L2_OPS=20
CASCADE_L2_CODE=20
LOOP_OPS=3
HIT_OPS=2800
EVENT_OPS=3800
CUT_OPS=4200
SLICE_OPS=1300
RECOVER_EXTRA=21
DP_SLOW_OPS=23
DP_EXTRA_CODE=8
INSTR_BYTES=5
BODY_BYTES=4
REC_RECORD_BYTES=5
GEN_INSTR_BYTES=36
HANDLER_CODE,SETUP_CODE,RECOVERY_CODE=1054,160,94
REGISTERS=884
REGFILE=REGISTERS*32
COUNTERS=16384
ARRAYS=64*32
KEYH=22
VERIFY_TEST_OPS=4
KEYB=48
SLOTB=KEYB
MEM_LIMIT=1<<20
ADVICE=64
KAPPA_256=48
KR=Fraction(1273,100)
KCHK=8192
CHK_OPS=80
PROBE_OPS=100
WASM_RUN_OPERATORS=99747938
WASM_OPERATOR_FACTOR=2
WASM_EMITTER_INSTR=11008
GEN_STATE_BYTES,GEN_CONSTANT_BYTES=EXPECTED_EMITTER_INFO[12],EXPECTED_EMITTER_INFO[14]
SETUP_FIXED=256*3100+20000
OFFSET_SEARCH_EVALS=64+1+3*192+1000
SELECTOR_THREE_WORD_SITES=31
SELECTOR_FOUR_WORD_SITES=17
SELECTOR_ALTERNATIVES=SELECTOR_THREE_WORD_SITES+SELECTOR_FOUR_WORD_SITES*10+2
SELECTOR_SEARCH_EVALS=1+2*SELECTOR_ALTERNATIVES
SEARCH_EVAL_OPS=1<<48
OFFSET_SEARCH_OPS=OFFSET_SEARCH_EVALS*SEARCH_EVAL_OPS
SELECTOR_SEARCH_OPS=SELECTOR_SEARCH_EVALS*SEARCH_EVAL_OPS
ADVICE_SEARCH_EVALS=1<<32
ADVICE_SEARCH_OPS=ADVICE_SEARCH_EVALS*SEARCH_EVAL_OPS
CFG={16:dict(s1=2,W=0,Tp=1,kappa=12,Sb=4,kh=12),18:dict(s1=2,W=0,Tp=1,kappa=12,Sb=4,kh=12),256:dict(s1=20,W=102,kappa=KAPPA_256,Sb=1<<48,kh=KEYH)}
VMAX=256
def stage1_ops(pin,s1):
	npos=sum(1 for j in range(s1)if not pin[j]);nneg=s1-npos;ops=max(npos- 1,0)+max(nneg- 1,0)
	if nneg:ops+=2 if npos else 1
	return ops+1+2
def stage1(planes,s1,pin):
	nz=0;pos=[planes[j]for j in range(s1)if not pin[j]];neg=[planes[j]for j in range(s1)if pin[j]]
	if pos:
		acc=pos[0]
		for q in pos[1:]:acc|=q
		nz|=acc
	if neg:
		acc=neg[0]
		for q in neg[1:]:acc&=q
		nz|=acc^ALL
	return ALL^nz
def inflight_m(lanes=LANES,eps=TAIL_AGES):
	m=lanes
	while True:
		x=m/lanes
		if exp(-lanes*(x- 1-log(x)))<=eps:return m
		m+=1
INFLIGHT=inflight_m()
def tail_log2(mean,k):return(-mean+k*(1+log(mean/k)))/log(2)
_PROG=[]
_QM=[0]
def prog():
	global REGFILE
	if not _PROG:_PROG.append(Prog());REGFILE=32*(_PROG[0].nregs+3)
	return _PROG[0]
def table_bytes(tmax):return-(-(tmax+LANES+CMAX)*SLOTB//8)
def search_envelopes():gate_ops=1024;raw=2*160*64*32*13*13*12*gate_ops;assert 2*raw<SEARCH_EVAL_OPS;assert OFFSET_SEARCH_EVALS==1641 and SELECTOR_ALTERNATIVES==203 and SELECTOR_SEARCH_EVALS==407;adv=(1+75264)*(WASM_OPERATOR_FACTOR*WASM_RUN_OPERATORS+1)+(1<<20);assert 2*adv<SEARCH_EVAL_OPS and ADVICE_SEARCH_EVALS==1<<32;return raw,raw
TB=18
FINE,COARSE=20000,2000
def _lossq(Tp,q,tmax,kappa,Sb,rate=1.0):
	from math import expm1;D=122;L=Fraction(1<<D,Tp);c=-(-kappa*L.numerator//L.denominator);th,Lf,cf=Tp/2.0**D,float(L),float(c);Q,B,Np=q*Lf,q*Lf/LANES,2.0**256/rate;k=int(q)+1
	while tail_log2(q,k)>- 40:k+=1
	n2,shift=k+LANES+CMAX,1/(1-k*Q/Np);pi=lambda m:exp(-m*(m- 1)/(2*Np));split=max(1.0,Q- 120*LANES*Lf);edges=[split*i/COARSE for i in range(COARSE+1)]+[split+(Q-split)*i/FINE for i in range(1,FINE+1)];delay,pa,PA,PV,PC,PL=0.0,1.0,0.0,0.0,0.0,0.0
	for b in edges[1:]:pb=pi(b);R=max(0.0,B-b/LANES);delay+=(pa-pb)*exp(-th*R);PA+=(pa-pb)*min(1.0,2*exp(-th*(R-2)/2));PV+=(pa-pb)*min(tmax+263.0,8*Q/max(R,1.0));PC+=pa-pb;PL+=(pa-pb)*min(1.0,(256*th*R+190)/(Tp*2.0**KEYH));pa=pb
	p,ql,hq=exp(-cf*th),Q*Lf/Np,Q*(Q- 1)/(2*Np);p2=exp(-(cf-1)*th)*(1+(cf-1)*th/(1-th));kr=float(KR)*Lf;prec=2*hq*exp(-(kr-1)*th)*(1+(kr-1)*th/(1-th));hh=(Q*(Q- 1)/2+2.0**TB*Q)/Np;cuts=1-sum(comb(n2,j)*p**j*exp((n2-j)*log1p(-p))for j in range(CUT_HALT_ORDER));t=dict(no_collision=pi(Q)*shift,delay=delay*shift,partner_own_trail=ql,partner_cut_trail=(cf+Sb)*Q*p*(q+LANES)/((1-p)*Np),too_old=hq*p2,P_rec=prec,rest_of_path=hq*Lf*(Q+2.0**TB)/Np,finished_count=2.0**- 40,cut_halt=cuts+ql*(1+(2+kappa)*exp(-kappa/2)+2*hq)+hq*p*(3+2*kappa),verify_fresh=pi(Q)*shift*expm1((Q/Np)*1/(Tp*2.0**KEYH)*Q*((tmax+1)*(exp(3*(Q/Np)*(cf+Sb))+3*(Q/Np)*(cf+Sb)*exp(6*(Q/Np)*(cf+Sb)))+256*exp(3*(Q/Np)*(cf+Sb)))),verify_end=shift*(PA+PC*(tmax+263)*1/(Tp*2.0**KEYH)+PL)*1/(Tp*2.0**KEYH)*(256*q+(62+VMAX)*(tmax+263)),verify_chain=shift*((PA*(tmax+263)+PV)*1/(Tp*2.0**KEYH)+PL),verify_tail=comb(tmax+263,5)*(1/(Tp*2.0**KEYH))**4+exp(1/(Tp*2.0**KEYH)*(tmax+263)*(tmax+519)/6*(exp(3.0)-1)-0.5*(VMAX-105))+exp(15*hh-16*log(16)),table_capacity=2.0**tail_log2(q,tmax- 59),misc=Q*2.0**TB/Np+k*k*Lf/Np+255*Q/Np+exp(min(700.0,- 300+(exp(5)- 1)*hh))+2.0**- 90);t["sum"]=sum(t.values());t["P_lower"]=1-t["sum"];t.update(trails=q,k=k);return t
_B={}
def loss(p,rate=1.0):return _lossq(p["Tp"],float(p["Q"]/p["L"]),p["tmax"],p["kappa"],p["Sb"],rate)
class Halt(Exception):pass
class DigestNet:
	def __init__(self,qint):
		assert TAILB;g=Gen(256);E=[[(g.inputs[32*(7-k)+j][0],(qint>>(32*(7-k)+j))&1)for j in range(32)]for k in range(8)];S0=lambda x:_sigma(g,x,2,13,22,False);S1=lambda x:_sigma(g,x,6,11,25,False);mj=lambda a,b,c:[g.XOR(g.AND(g.XOR(a[j],b[j]),g.XOR(b[j],c[j])),b[j])for j in range(32)];ch=lambda e,f,gv:[g.XOR(gv[j],g.AND(e[j],g.XOR(f[j],gv[j])))for j in range(32)];neg=lambda x:[(s[0],s[1]^1)for s in x];bw=[None]*8
		for k in range(8):bw[PERM[k]]=E[k]
		e3,e2,a7,a6,Q,T4,X,Y=bw;a5=g.addm(Q,[ZERO if(QM>>j)&1 else g.AND(a6[j],a7[j])for j in range(32)],neg([g.AND((a6[j][0],a6[j][1]^1),(a7[j][0],a7[j][1]^1))if(QM>>j)&1 else ZERO for j in range(32)]),_constw(1),S0(a6));a4=g.addm(T4,S0(a5),mj(a5,a6,a7));a3=g.addm(e3,neg(a7),_constw(1),S0(a4),mj(a4,a5,a6));a2=g.addm(e2,neg(a6),_constw(1),S0(a3),mj(a3,a4,a5));t1=g.addm(X,[ZERO if(XM>>j)&1 else g.AND(e2[j],e3[j])for j in range(32)],neg([g.AND(e2[j],(e3[j][0],e3[j][1]^1))if(XM>>j)&1 else ZERO for j in range(32)]),_constw((1+K[ROUNDS- 2])&M32),S1(e2));e1=g.add(a5,t1);a1=g.addm(t1,S0(a2),mj(a2,a3,a4));t0=g.addm(Y,S1(e1),ch(e1,e2,e3),_constw(K[ROUNDS- 1]));st=[g.addm(t0,S0(a1),mj(a1,a2,a3)),a1,a2,a3,g.add(a4,t0),e1,e2,e3];cv=[g.addm(w,_constw(v))for w,v in zip(st,CV1)];a,b,c,d,e,f,gg,h=cv
		for kw in _KW2:t1=g.addm(h,S1(e),ch(e,f,gg),_constw(kw));t2=g.add(S0(a),mj(a,b,c));a,b,c,d,e,f,gg,h=g.add(t1,t2),a,b,c,g.add(d,t1),e,f,gg
		dw=[g.add(x,y)for x,y in zip(cv,[a,b,c,d,e,f,gg,h])];self.out=[dw[7-i//32][i%32]for i in range(256)];ops,N={"x":"^","a":"&","o":"|"},g.nodes;last,slot,free,src,m={},list(range(257))+[0]*(len(N)- 257),[],[],257
		for k in range(257,len(N)):last[N[k][1]]=last[N[k][2]]=k
		for s in self.out:last[s[0]]=len(N)
		for k in range(257,len(N)):
			o,x,y=N[k];free+=[slot[z]for z in{x,y}if last[z]==k]
			if free:slot[k]=free.pop()
			else:slot[k],m=m,m+1
			src.append("    v[%d] = v[%d] %s v[%d]"%(slot[k],slot[x],ops[o],slot[y]))
			if k not in last:free.append(slot[k])
		self.out=[(slot[s[0]],s[1])for s in self.out];ns,self.fs={},[]
		for i in range(0,len(src),4096):exec(compile("def c(v):"+chr(10)+chr(10).join(src[i:i+4096])+chr(10),"<digest>","exec"),ns);self.fs.append(ns["c"])
		self.nn=m
	def step(self,planes,k=256,a=ALL):
		v=[0]*self.nn;v[1:257]=planes
		for c in self.fs:c(v)
		return[v[s[0]]^(a if s[1]else 0)for s in self.out[:k]]
_DN=[]
def dnet():
	if not _DN:_DN.append(DigestNet(prog().qint))
	return _DN[0]
class Engine:
	def __init__(self,n):self.n,self.pr,self.pin=n,prog(),[0]*n
	def _low(self,o):return digest_of_g(o,self.pr.qint)&((1<<self.n)- 1)
	def step(self,*planes):return dnet().step(list(self.pr.step(*(list(planes)+[0]*(256-len(planes))))))[:self.n]
	def wstep(self,P):n,a,ns=self.n,(1<<256*len(P))- 1,self.pr.ns;W=[sum(q[j]<<256*i for i,q in enumerate(P))for j in range(n)];ns["ALL"]=a;o=dnet().step(self.pr.step(*(W+[0]*(256-n))),n,a);ns["ALL"]=ALL;return[[(x>>256*i)&ALL for x in o]for i in range(len(P))]
	def f2(self,xs):return[self._low(o)for o in packed_f(xs,256,self.pr.qwords)]
	def g_scalar(self,x):return digest_of_state(state_words(words_of(x)))&((1<<self.n)- 1)
def is_dp(x,p):m=(1<<p["s1"])- 1;return x&m==(m if p["s1"]==STAGE1_PLANES else 0)and(x>>p["s1"])&((1<<p["W"])- 1)<p["Tp"]
def dp_key(x,p):return(((x>>p["D"])&((1<<p["kb"])- 1))<<p["fb"])|((x>>p["s1"])&((1<<p["fb"])- 1))
def walk(xs,k,f2):
	for _ in range(k):xs=f2(xs)
	return xs
def reference_recover(p,r,t0,t1,f2,kchk=None):
	mask,cr=p["N"]-1,p["cr"];kchk=kchk or p["kchk"];D=-(-cr//kchk);xs,ls,ends=[(r+t0)&mask,(r+t1)&mask],[None,None],[None,None];ck=[[xs[0]],[xs[1]]]
	for k in range(1,cr+1):
		xs=f2(xs)
		for i in(0,1):
			if ls[i]is None:
				if k%D==0:ck[i].append(xs[i])
				if is_dp(xs[i],p):ls[i],ends[i]=k,xs[i]
		if None not in ls:break
	else:raise Halt()
	a=0 if ls[0]>=ls[1]else 1;lb,(qd,rd)=ls[1-a],divmod(abs(ls[0]-ls[1]),D);A=lambda i:walk([ck[a][i+qd]],rd,f2)[0]
	if ends[0]!=ends[1]or A(0)==ck[1-a][0]:return None
	lo,hi=0,lb//D+1
	while hi-lo>1:mid=(lo+hi)//2;lo,hi=(lo,mid)if A(mid)==ck[1-a][mid]else(mid,hi)
	x,y=A(lo),ck[1-a][lo]
	for _ in range(min(hi*D,lb)-lo*D):
		fx,fy=f2([x,y])
		if fx==fy:
			if p["n"]==256:s0,s1=enc_invert(words_of(f_scalar(x))),enc_invert(words_of(f_scalar(y)));assert s0==s1==state_words(words_of(x))
			return x,y
		x,y=fx,fy
	return None
	for _ in range(b[1]+1):
		ya,yb=f2(xs)
		if ya==yb:
			if p["n"]==256:s0,s1=enc_invert(words_of(f_scalar(xs[0]))),enc_invert(words_of(f_scalar(xs[1])));assert s0==s1==state_words(words_of(xs[0])),"encoding collision is not a state collision"
			return xs[0],xs[1]
		xs=[ya,yb]
	return None
def search(eng,p,r,cnt):
	g,x=_search(eng,p,r,cnt),None
	try:
		while True:x=g.send(x and eng.step(*x))
	except StopIteration as e:return e.value
def reference_search(eng,p,r,cnt):
	n,mask,pin=p["n"],p["N"]- 1,eng.pin;table,births,ts,nxt,vt=[],[0]*LANES,list(range(LANES)),LANES,[0]*LANES;planes=pack_lanes([(r+t)&mask for t in ts],n,pin);cnt["inserts"]+=LANES;batches=0
	def look(w,a,skip):return next((i for i in range(a,len(table))if table[i]==w and i!=skip),None)
	def rec(s,t):
		cnt["recoveries"]+=1;res=reference_recover(p,r,s,t,eng.f2)
		if res is None:raise Halt("recovery found no pair")
		return res
	while batches<p["B"]:
		planes=list((yield planes));batches+=1;cnt["batches"]+=1;hit=stage1(planes,p["s1"],pin)
		while hit:
			cnt["stage1_hits"]+=1
			if cnt["stage1_hits"]>p["e2max"]:raise Halt("stage-1 budget")
			l=(hit&-hit).bit_length()- 1;hit&=hit- 1;x=lane_value(planes,l,pin,n)
			if is_dp(x,p):
				if vt[l]:
					t=vt[l]- 1
					if x==births[l]:return rec(ts[l],t)
					s=look(dp_key(births[l],p)+1,ts[l]+1,t)
				else:
					key=dp_key(x,p);cnt["finished"]+=1;w=key+1;s=look(w,0,None)
					if cnt["finished"]>p["tmax"]:raise Halt("table full")
					t=ts[l];assert 0<w and t<p["tmax"]+LANES+p["cmax"];table+=[0]*(t+1-len(table));table[t]=w;births[l]=x
				if s is not None:
					cnt["verifications"]+=1
					if cnt["verifications"]>p["vmax"]:raise Halt("verification budget")
					vt[l],ts[l]=t+1,s
				else:vt[l],ts[l],nxt,births[l]=0,nxt,nxt+1,batches
				planes=set_lane(planes,l,(r+ts[l])&mask,pin,n);cnt["inserts"]+=1
		if batches%p["Sb"]==0:
			for l in range(LANES):
				if not vt[l]and batches-births[l]>=p["c"]:
					cnt["cut"]+=1
					if cnt["cut"]>p["cmax"]:raise Halt("cut budget")
					ts[l],nxt,births[l]=nxt,nxt+1,batches;planes=set_lane(planes,l,(r+ts[l])&mask,pin,n);cnt["inserts"]+=1
	for l in range(LANES):
		if vt[l]:return rec(ts[l],vt[l]- 1)
	return None
class Counters(dict):
	def __missing__(self,k):return 0
def derive(seed,tag,bits=256):return int.from_bytes(hashlib.shake_256(("%s/%s"%(seed,tag)).encode()).digest((bits+7)//8),"little")&((1<<bits)- 1)
def attempt(eng,p,seed,tag):
	cnt=Counters()
	try:res=search(eng,p,derive(seed,tag,p["n"]),cnt)
	except Halt as e:cnt["halt"]+=1;res=None
	return res,cnt
N_T3=16
M_T2,B_T2=256,16
def parallel_rows(trials):
	eng,p,G,C,R,cur=Engine(N_T3),plan(N_T3),{},{},{},{}
	def adv(i,v):
		try:cur[i]=G[i].send(v);return
		except StopIteration as e:R[i]=e.value
		except Halt:C[i]["halt"]+=1
		del cur[i]
	for i,t in enumerate(trials):C[i]=Counters();G[i]=_search(eng,p,derive(t["seed"],"t",p["n"]),C[i]);adv(i,None)
	while cur:
		ks=list(cur)
		for i,o in zip(ks,eng.wstep([cur[i]for i in ks])):adv(i,o)
	return[e1_obs(R.get(i),C[i])for i in range(len(trials))]
def e1_obs(res,cnt):obs=dict(target_ok=int(res is not None),batches=cnt["batches"],halt=cnt["halt"]);return(None,None,obs)if res is None else(message(res[0]),message(res[1]),obs)
def e2_trial(seed,tr,st):
	src,z=tr%3,[0]*256
	if src==0:xs=[derive(seed,"u%d"%i)for i in range(M_T2)]
	elif src==1:r=derive(seed,"r");xs=[(r+i)&ALL for i in range(M_T2)]
	else:
		xs,cur=[],[derive(seed,"c%d"%l)for l in range(LANES)]
		for _ in range(M_T2//LANES):cur=lanes_of(list(st.step(*pack_lanes(cur,256,st.pin))),256,st.pin);xs+=cur
	digs=[]
	for b in range(M_T2//LANES):digs+=lanes_of(dnet().step(list(st.step(*pack_lanes(xs[b*LANES:(b+1)*LANES],256,st.pin)))),256,z)
	first,pair={},None
	for i,d in enumerate(digs):
		c=d&((1<<B_T2)- 1)
		if c in first and xs[first[c]]!=xs[i]and pair is None:pair=(xs[first[c]],xs[i])
		first.setdefault(c,i)
	obs=dict(source=src,dup_w0=len(digs)-len(first));return(None,None,obs)if pair is None else(message(pair[0]),message(pair[1]),obs)
def serve(req):
	eid,out=req["experiment_id"],[];bounded_check(prog());tr=req["trials"];run=[t for t in tr if t["trial"]<32]
	if eid=="bssha-n16":rows=e1_rows(run)
	elif eid=="proj-k0-w256":st=prog();rows=[e2_trial(t["seed"],t["trial"],st)for t in run]
	else:raise ValueError("unknown experiment")
	rows+=[(None,None,dict(skipped=1))]*(len(tr)-len(run))
	for t,(a,b,obs)in zip(tr,rows):out.append({"trial":t["trial"],"message_a_hex":a.hex()if a else None,"message_b_hex":b.hex()if b else None,"observations":obs})
	return{"schema_version":1,"trials":out}
def kernel_selftest():
	import random;assert CUT_HALT_ORDER==CMAX+1==8;r=random.Random(3);p=prog();info,h=bounded_check(p);bt=boundary_test(p,plan(256));g,o=_net_u();ref=[];m=_alloc(g,256,{j+1:INREG(j)for j in range(256)},o,[256+i for i in range(256)],range(REGISTERS),ref.append);enc=lambda z:_encode_body([({"^":1,"&":2,"|":3,"~":6}[a],b,c,d)for a,b,c,d in z]);assert m==0 and enc(ref)==enc(p.recs);assert max(max(x[1:])for x in p.recs)<REGISTERS and all(x[0]in "^&|~"for x in p.recs)
	for xs in[[r.getrandbits(256)for _ in range(256)]for _ in range(8)]+[[0]*256,[ALL]*256]:assert lanes_of(list(p.step(*pack_lanes(xs,256,p.pin))),256,p.pin)==[f_scalar(x)^p.qint for x in xs]
	for _ in range(10000):w=[r.getrandbits(32)for _ in range(8)];assert enc_invert(enc_words(w))==state_words(w)
	regs=[0]*REGISTERS
	for j in range(256):regs[INREG(j)]=r.getrandbits(256)
	a=list(regs);assert p.run(0,len(p.recs),regs)==p.kernel;p.fast(a);assert[a[INREG(j)]for j in range(256)]==[regs[INREG(j)]for j in range(256)];cur=[r.getrandbits(256)for _ in range(256)];pl=pack_lanes(cur,256,p.pin)
	for _ in range(4):pl=list(p.step(*pl));cur=[f_scalar(x)^p.qint for x in cur]
	assert lanes_of(pl,256,p.pin)==cur;e=Engine(N_T3);xs=[r.getrandbits(N_T3)for _ in range(256)];pl=pack_lanes(xs,N_T3,e.pin)
	for _ in range(5):pl=list(e.step(*pl));xs=[e.g_scalar(x)for x in xs]
	assert lanes_of(pl,N_T3,e.pin)==xs;xs=[r.getrandbits(256)for _ in range(2)];f=[f_scalar(x)for x in xs];assert packed_f(xs,256)==f==rec().f(xs,False)and packed_f(xs[:1],256)==f[:1];assert rec().f([0,ALL])==[f_scalar(0),f_scalar(ALL)]and packed_f(xs,256,p.qwords)==[x^p.qint for x in f];rows=[r.getrandbits(256)for _ in range(256)];assert transpose(transpose(rows))==rows;assert(transpose(rows)[5]>>9)&1==(rows[9]>>5)&1;xs=[r.getrandbits(256)for _ in range(256)];assert lanes_of(dnet().step(list(p.step(*pack_lanes(xs,256,p.pin)))),256,[0]*256)==[digest_of_state(state_words(words_of(x)))for x in xs];q,found=plan(N_T3),0
	r0,ends,ckok,pairs=r.getrandbits(N_T3),{},True,0
	for t in range(400):
		xx,l=(r0+t)%q["N"],0
		while l<q["cr"]:
			xx,l=e.f2([xx])[0],l+1
			if is_dp(xx,q):
				if xx in ends and pairs<20:aa,bb=recover(q,r0,ends[xx],t,e.f2),recover(q,r0,ends[xx],t,e.f2,3);ckok&=aa==bb and(aa is None or(aa[0]!=aa[1]and e.g_scalar(aa[0])==e.g_scalar(aa[1])));pairs+=aa is not None
				ends.setdefault(xx,t);break
	assert ckok and pairs>0
	for s in range(6):
		z,_=attempt(e,q,"selftest/%d"%s,"t")
		if z is not None:found+=1;assert z[0]!=z[1]and e.g_scalar(z[0])==e.g_scalar(z[1])
	assert found;print(info,h,bt,p.instr,"ok",True);return True
def print_ledger(lg):
	print({k:(str(v)if isinstance(v,Fraction)else v)for k,v in lg["plan"].items()});print("body",lg["body"])
	for k,v in lg["parts"].items():print(k,v)
	print("N =",lg["total"]);print("time %.5f %.8f"%(log2(lg["total"]/UNIT)+5e-6,log2(lg["total"]/UNIT)))


_stage1_ops_generic = stage1_ops
_stage1_generic = stage1
def stage1_ops(pin,s1):
    if s1 > 0 and not any(pin[:s1]):
        return CASCADE_K0 - 1 if s1 == STAGE1_PLANES else s1
    return _stage1_ops_generic(pin,s1)
def stage1(planes,s1,pin):
    if s1 > 0 and not any(pin[:s1]):
        acc = planes[0]
        if s1 == STAGE1_PLANES:
            for q in planes[1:s1]:
                acc &= q
            if acc:
                o = 0
                for q in planes[32:32+CASCADE_L2_PLANES]:
                    o |= q
                acc &= ALL ^ o
            return acc
        for q in planes[1:s1]:
            acc |= q
        return ALL ^ acc
    return _stage1_generic(planes,s1,pin)
```

## Appendix: native

SHA-256 `77a93f8ec2cff425d76a856b078ffb8de034a6f705139aa2d6223403b03dad3b`.

```python
"""Exact mixed-radix table on the leader's primitive 256-bit word RAM.

Each emitted 40-bit table record is charged its allowed primitives. JZ includes
a comparison and a branch. All table constants are built from 10-bit
immediates, so there is no uncounted literal pool or multiply/divide opcode.
"""
from dataclasses import dataclass

MASK = (1 << 256) - 1
OPS = ('set', 'add', 'sub', 'and', 'or', 'xor', 'shl', 'shr', 'lt',
       'jz', 'jmp', 'load', 'store', 'ret', 'jif', 'jabs')


class Program:
    def __init__(self):
        self.code = []

    def emit(self, op, d=0, a=0, b=0):
        self.code.append((op, d, a, b))
        return len(self.code) - 1

    def patch(self, at, label):
        op, _, a, b = self.code[at]
        self.code[at] = op, label, a, b

    def const(self, dst, value):
        chunks = []
        while value >= 1024:
            chunks.append(value & 1023)
            value >>= 10
        self.emit('set', dst, value)
        if chunks:
            self.emit('set', 99, 10)
            for chunk in reversed(chunks):
                self.emit('shl', dst, dst, 99)
                self.emit('set', 98, chunk)
                self.emit('or', dst, dst, 98)

    def init(self):
        for r, v in ((0, 0), (1, 1), (2, 256), (3, 255)):
            self.const(r, v)

    def mul(self, dst, x, y):
        self.emit('or', 40, x, x)
        self.emit('or', 41, y, y)
        self.emit('set', dst, 0)
        top = len(self.code)
        stop = self.emit('jz', 0, 41)
        self.emit('and', 42, 41, 1)
        skip = self.emit('jz', 0, 42)
        self.emit('add', dst, dst, 40)
        self.patch(skip, len(self.code))
        self.emit('shl', 40, 40, 1)
        self.emit('shr', 41, 41, 1)
        self.emit('jmp', top)
        self.patch(stop, len(self.code))

    def div(self, quotient, remainder, x, divisor):
        self.emit('or', 43, x, x)
        self.emit('set', quotient, 0)
        self.emit('set', remainder, 0)
        self.emit('set', 44, 256)
        top = len(self.code)
        self.emit('sub', 44, 44, 1)
        self.emit('shl', remainder, remainder, 1)
        self.emit('shr', 45, 43, 44)
        self.emit('and', 45, 45, 1)
        self.emit('or', remainder, remainder, 45)
        self.emit('shl', quotient, quotient, 1)
        self.emit('lt', 46, remainder, divisor)
        take = self.emit('jz', 0, 46)
        join = self.emit('jmp', 0)
        self.patch(take, len(self.code))
        self.emit('sub', remainder, remainder, divisor)
        self.emit('or', quotient, quotient, 1)
        self.patch(join, len(self.code))
        stop = self.emit('jz', 0, 44)
        self.emit('jmp', top)
        self.patch(stop, len(self.code))

    def address(self, bits):
        self.emit('set', 30, 0)
        for bit in range(bits.bit_length()):
            if (bits >> bit) & 1:
                self.emit('set', 31, bit)
                self.emit('shl', 32, 10, 31)
                self.emit('add', 30, 30, 32)
        self.emit('set', 31, 8)
        self.emit('shr', 33, 30, 31)
        self.emit('and', 34, 30, 3)
        self.emit('sub', 35, 2, 34)
        self.emit('add', 36, 33, 1)
        self.emit('set', 37, bits)
        self.emit('shl', 38, 1, 37)
        self.emit('sub', 38, 38, 1)

    def read_block(self, bits):
        self.address(bits)
        self.emit('load', 14, 33)
        self.emit('load', 39, 36)
        self.emit('shr', 14, 14, 34)
        self.emit('shl', 39, 39, 35)
        self.emit('or', 14, 14, 39)
        self.emit('and', 14, 14, 38)

    def write_block(self, bits):
        self.address(bits)
        self.emit('set', 47, 0)
        self.emit('sub', 47, 47, 1)
        for address, shift, direction in ((33, 34, 'shl'), (36, 35, 'shr')):
            self.emit(direction, 48, 38, shift)
            self.emit('xor', 48, 48, 47)
            self.emit('load', 49, address)
            self.emit('and', 49, 49, 48)
            self.emit(direction, 50, 14, shift)
            self.emit('or', 49, 49, 50)
            self.emit('store', address, 49)

    def packed(self):
        out = bytearray()
        for op, d, a, b in self.code:
            assert 0 <= max(d, a, b) < 1024
            word = OPS.index(op) | (d << 4) | (a << 14) | (b << 24)
            out.extend(word.to_bytes(5, 'little'))
        assert len(self.code) < 1024
        return bytes(out)



def layout_for(tp, key_bits):
    group = 8
    while (((tp << (key_bits - (tp - 1).bit_length())) + 1) ** group - 1).bit_length() >= 256: group -= 1
    return Layout(group, tp, key_bits)


@dataclass(frozen=True)
class Layout:
    group: int
    tp: int
    key_bits: int = 48

    @property
    def fb(self): return (self.tp - 1).bit_length()

    @property
    def radix(self): return (self.tp << (self.key_bits - self.fb)) + 1

    @property
    def bits(self): return (self.radix ** self.group - 1).bit_length()

    def groups(self, slots): return (slots + self.group - 1) // self.group

    def words(self, slots):
        return (self.groups(slots) * self.bits + 255) // 256 + 1

    def table_bytes(self, slots): return 32 * self.words(slots)

    def digit(self, legacy_key):
        h, f = divmod(legacy_key, 1 << self.fb)
        if not 0 <= f < self.tp or not 0 <= h < 1 << (self.key_bits - self.fb):
            raise ValueError('not a valid distinguished-point key')
        return h * self.tp + f + 1

    def key(self, digit):
        if not 0 < digit < self.radix:
            raise ValueError('invalid digit')
        h, f = divmod(digit - 1, self.tp)
        return (h << self.fb) | f

    def programs(self):
        assert 1 <= self.group <= 8 and self.bits < 256
        scan = Program(); scan.init(); scan.const(60, self.radix)
        scan.const(10, 0); scan.const(15, 0)
        top = len(scan.code)
        scan.emit('lt', 25, 15, 11)
        stops = [scan.emit('jz', 0, 25)]
        scan.read_block(self.bits)
        for _ in range(self.group):
            scan.div(14, 24, 14, 60)
            scan.emit('lt', 25, 15, 11)
            stops.append(scan.emit('jz', 0, 25))
            scan.emit('xor', 25, 24, 12)
            equal = scan.emit('jz', 0, 25); other = scan.emit('jmp', 0)
            scan.patch(equal, len(scan.code)); scan.emit('lt', 26, 15, 13)
            stops.append(scan.emit('jz', 0, 26))
            scan.patch(other, len(scan.code))
            scan.emit('add', 15, 15, 1)
        scan.emit('add', 10, 10, 1); scan.emit('jmp', top)
        for stop in stops: scan.patch(stop, len(scan.code))
        scan.emit('ret')

        insert = Program(); insert.init(); insert.const(60, self.radix)
        insert.const(61, self.group); insert.div(10, 62, 15, 61)
        insert.read_block(self.bits)
        for i in range(self.group):
            insert.div(14, 70+i, 14, 60)
            insert.const(63, i); insert.emit('xor', 64, 62, 63)
            replace = insert.emit('jz', 0, 64); skip = insert.emit('jmp', 0)
            insert.patch(replace, len(insert.code)); insert.emit('or', 70+i, 12, 12)
            insert.patch(skip, len(insert.code))
        insert.const(14, 0)
        for i in reversed(range(self.group)):
            insert.mul(14, 14, 60); insert.emit('add', 14, 14, 70+i)
        insert.write_block(self.bits); insert.emit('ret')

        key = Program(); key.init(); key.const(60, self.tp)
        key.const(61, self.fb); key.const(62, (1 << self.fb)-1)
        key.emit('and', 63, 12, 62); key.emit('shr', 64, 12, 61)
        key.mul(12, 64, 60); key.emit('add', 12, 12, 63)
        key.emit('add', 12, 12, 1); key.emit('ret')
        return dict(scan=scan, insert=insert, key=key)

    def costs(self, slots):
        programs = self.programs()
        div_bound, mul_bound = 16*256+16, 10*256+16
        groups = self.groups(slots)
        return dict(code_bytes=sum(len(p.packed()) for p in programs.values()),
                    scan=groups*(self.group*(div_bound+12)+80)+40,
                    insert=div_bound+self.group*(div_bound+mul_bound+16)+240,
                    key=mul_bound+40, clear=5*self.words(slots)+10,
                    registers=100, div_bound=div_bound, mul_bound=mul_bound)
```

## Appendix: arena

SHA-256 `6ed4f11097e63d13e6a65b34acc8ced3315dd877511857598f0b564d6349a43e`.

```python
"""One physical arena for native search, table access, and recovery."""
ARENA_BYTES=1<<20
BODY_SIZE=43288*4
LIVE_CODE_SIZE=1150*5+1365*5+64
REG_BYTES=887*32
COUNTER_BYTES=16384
REC_ARRAY_BYTES=2048
REC_POOL_BYTES=989120
COUNTER_BASE=1001760
ARRAY_BASE=1018144
REG_BASE=1020192
POINTER2=886
_BODY_IMAGE=[]


def encode_recovery(records):
    output=bytearray()
    for op,x,y,z in records:
        if op=='S':
            value=rec().imm[y]
            assert z==0 and x<128 and value==_rep(value&M32)
            word=(1<<39)|(x<<32)|(value&M32)
        else:
            flags=0
            if op in ('+','&','|','^'):
                name={'+':'add','&':'and','|':'or','^':'xor'}[op];d,a,b=x,y,z
            elif op in ('<','>'):name='shl' if op=='<' else 'shr';d,a,b=x,y,z;flags=2
            elif op=='L':name='load';d,a,b=x,884+z,y;flags=1
            elif op=='T':name='store';d,a,b=884+z,y,x;flags=1
            elif op=='R':name='set';d,a,b=884+x,y,0
            elif op=='A':name='add';d,a,b=884+x,884+x,y;flags=2
            elif op=='C':name='lt';d,a,b=127,884+x,884+y
            elif op=='J':name='jif';d,a,b=x,127,0
            else:raise ValueError(op)
            assert max(d,a,b)<1024
            word=OPS.index(name)|(d<<4)|(a<<14)|(b<<24)|(flags<<34)
        output.extend(word.to_bytes(5,'little'))
    return bytes(output)


class Arena:
    def __init__(self,p,mutation=None,native=False):
        self.p=p;self.mutation=mutation;self.native=native
        self.data=bytearray(ARENA_BYTES);self.phase='setup';self.reason=None
        self.layout=layout_for(p['Tp'],p['kb']+p['fb']);self.vsh=20 if p['n']==256 else 0
        self.slots=p['tmax']+LANES+min(p['cmax'],7)
        self.table_size=self.layout.table_bytes(self.slots)
        self.programs=self.layout.programs();self.entries={};self.calls=0;self.operations=0
        self.high_slot=0;self.trace=[]
        if mutation=='zero_digit':
            program=self.programs['key']
            i=len(program.code)-2
            assert program.code[i]==('add',12,12,1)
            program.code[i]=('or',12,12,12)
        if mutation=='decrement_scan':
            program=self.programs['scan']
            i=next(i for i,r in enumerate(program.code) if r==('add',15,15,1))
            program.code[i]=('sub',15,15,1)
        if mutation=='wrong_shift':
            program=self.programs['scan']
            i=next(i for i,r in enumerate(program.code) if r[0]=='shr' and r[1]==14)
            op,d,a,b=program.code[i];program.code[i]=('shl',d,a,b)
        if mutation=='wrong_radix':
            self.programs=Layout(self.layout.group,p['Tp']-1,p['kb']+p['fb']).programs()
        if not _BODY_IMAGE:_BODY_IMAGE.append(_encode_body([({'^':1,'&':2,'|':3,'~':6}[op],d,a,b) for op,d,a,b in prog().recs]))
        body=_BODY_IMAGE[0]
        assert len(body)==BODY_SIZE
        self.body_start=self.table_size
        self.data[self.body_start:self.body_start+BODY_SIZE]=body
        at=self.body_start+BODY_SIZE
        for name,program in self.programs.items():
            image=program.packed();self.entries[name]=(at,len(image));self.data[at:at+len(image)]=image;at+=len(image)
        assert at<=REC_POOL_BYTES
        self.dead_padding=REC_POOL_BYTES-at
        recovery=rec().init+rec().flat
        if mutation=='clobbered_constant':
            recovery=[(op,5 if op=='S' and d==32 else d,
                       5 if i>=len(rec().init) and a==32 else a,
                       5 if i>=len(rec().init) and b==32 else b)
                      for i,(op,d,a,b) in enumerate(recovery)]
        retained=encode_recovery(recovery)
        retained+=bytes([0xA7])*(LIVE_CODE_SIZE-len(retained))
        self.data[REC_POOL_BYTES:REC_POOL_BYTES+LIVE_CODE_SIZE]=retained
        self.retained_hash=hashlib.sha256(retained).digest();self.body_hash=hashlib.sha256(body).digest()
        self.codec_hash=hashlib.sha256(self.data[self.body_start+BODY_SIZE:at]).digest()
        self.retpc=REC_POOL_BYTES+LIVE_CODE_SIZE-5
        self.callers={}
        self.link_caller('query_key','key',((12,100),))
        self.link_caller('scan','scan',((12,12),(11,102),(13,103)))
        self.link_caller('insert_key','key',((12,100),))
        self.link_caller('insert','insert',((12,12),(15,101)))
        self.link_caller('verify_key','key',((12,100),))
        self.link_caller('verify_scan','scan',((12,12),(11,102),(13,103)))
        self.trace.append('setup')

    def link_caller(self,site,name,mapping):
        if self.phase!='setup':raise ValueError('caller linked after setup')
        address=REC_POOL_BYTES+LIVE_CODE_SIZE-256+32*len(self.callers)
        target=self.entries[name][0];retpc=address+5*(len(mapping)+2)
        assert len(self.callers)<8 and target<1<<20 and retpc<1<<20
        records=[('or',dst,src,src) for dst,src in mapping]
        records+=[('set',POINTER2,retpc&1023,retpc>>10),('jabs',target&1023,target>>10,0)]
        image=b''.join((OPS.index(op)|(d<<4)|(a<<14)|(b<<24)).to_bytes(5,'little') for op,d,a,b in records)
        self.data[address:address+len(image)]=image
        self.callers[site]=(address,len(records),retpc,mapping)
        self.retained_hash=hashlib.sha256(self.data[REC_POOL_BYTES:REC_POOL_BYTES+LIVE_CODE_SIZE]).digest()

    def reg(self,index,value=None):
        if not 0<=index<887:raise ValueError('register field')
        at=REG_BASE+32*index
        if value is None:return int.from_bytes(self.data[at:at+32],'little')
        self.data[at:at+32]=(value&ALL).to_bytes(32,'little')

    def word(self,at,value=None):
        if at<0 or at+32>ARENA_BYTES or at%32:raise ValueError('unaligned or out-of-arena word')
        if value is None:return int.from_bytes(self.data[at:at+32],'little')
        self.data[at:at+32]=(value&ALL).to_bytes(32,'little')

    def scalar(self,index,value=None):
        if not 0<=index<32:raise ValueError('scalar slot')
        if self.phase in ('recovery','done'):return self.reg(128+index,value)
        return self.word(ARRAY_BASE+1024+32*index,value)

    def trail(self,lane,value=None):
        if self.phase!='search':raise ValueError('trail access after search')
        at=ARRAY_BASE+32*(lane>>3);shift=18*(lane&7);word=self.word(at)
        if value is None:return (word>>shift)&((1<<18)-1)
        if not 0<=value<1<<18:raise ValueError('trail field overflow')
        self.word(at,(word&~(((1<<18)-1)<<shift))|(value<<shift))

    def birth(self,lane,value=None):return self.word(COUNTER_BASE+8192+32*lane,value)

    def planes(self,values=None):
        if self.phase!='search':raise ValueError('planes after search')
        if values is None:return [self.word(COUNTER_BASE+32*i) for i in range(self.p['n'])]
        for i,value in enumerate(values):self.word(COUNTER_BASE+32*i,value)

    def begin(self,seed):
        if self.phase!='setup':raise ValueError('setup did not exit once')
        self.phase='search';self.trace.append('search');self.scalar(0,seed)
        for lane in range(LANES):self.trail(lane,lane);self.birth(lane,0)
        self.high_slot=LANES

    def body_fetch(self):
        if self.phase!='search':raise ValueError('fetch of dead body')
        if hashlib.sha256(self.data[self.body_start:self.body_start+BODY_SIZE]).digest()!=self.body_hash:
            raise ValueError('search body overwritten')

    def body_step(self):
        self.body_fetch()
        for pc in range(self.body_start,self.body_start+BODY_SIZE,4):
            raw=int.from_bytes(self.data[pc:pc+4],'little')
            op=raw&3;d=(raw>>2)&1023;a=(raw>>12)&1023;b=(raw>>22)&1023
            if max(d,a,b)>=884:raise ValueError('body instruction encoding')
            x,y=self.reg(a),self.reg(b)
            self.reg(d,x^y if op==0 else x&y if op==1 else x|y if op==2 else x^ALL)
        return [self.reg(INREG(j)) for j in range(256)]

    def retained_fetch(self):
        if hashlib.sha256(self.data[REC_POOL_BYTES:REC_POOL_BYTES+LIVE_CODE_SIZE]).digest()!=self.retained_hash:
            raise ValueError('live code overwritten')

    def handoff(self,t0,t1):
        if self.phase!='search':raise ValueError('recovery entered outside search')
        self.retained_fetch();seed=self.scalar(0)
        self.reg(128,seed);self.reg(129,t0);self.reg(130,t1)
        self.phase='recovery';self.trace.append('recovery')
        self.data[ARRAY_BASE:ARRAY_BASE+REC_ARRAY_BYTES]=bytes(REC_ARRAY_BYTES)
        for index in (884,885,886):self.reg(index,0)
        self.rec_ready=False;self.rec_last=None;self.rec_meter=[]
        return seed,t0,t1

    def rec_execute(self,start,records):
        pc=start;end=start+records*5;flag=False;count=0
        while pc<end:
            raw=int.from_bytes(self.data[pc:pc+5],'little');pc+=5;count+=1
            if raw>>39:self.reg((raw>>32)&127,_rep(raw&M32));continue
            if raw>>36 or (raw&15)>=len(OPS):raise ValueError('recovery instruction encoding')
            op=OPS[raw&15];x=(raw>>4)&1023;y=(raw>>14)&1023;z=(raw>>24)&1023;flags=(raw>>34)&3
            right=z if flags&2 else self.reg(z)
            if op=='xor':self.reg(x,self.reg(y)^right)
            elif op=='and':self.reg(x,self.reg(y)&right)
            elif op=='or':self.reg(x,self.reg(y)|right)
            elif op=='add':self.reg(x,self.reg(y)+right)
            elif op=='shr':self.reg(x,self.reg(y)>>right)
            elif op=='shl':self.reg(x,self.reg(y)<<right)
            elif op=='set':self.reg(x,y|(z<<10))
            elif op in ('load','store'):
                index=self.reg(y if op=='load' else x)+z
                if flags!=1 or not 0<=index<64:raise ValueError('recovery array boundary')
                if op=='load':self.reg(x,self.word(ARRAY_BASE+32*index))
                else:self.word(ARRAY_BASE+32*index,self.reg(y))
            elif op=='lt':self.reg(x,int(self.reg(y)<right))
            elif op=='jif':
                if self.reg(y):pc=start+5*x
            else:raise ValueError('unsupported recovery opcode')
            if not start<=pc<=end:raise ValueError('recovery branch escaped')
        return count

    def rec_step(self,values):
        if self.phase!='recovery':raise ValueError('recovery step before handoff')
        rp=rec();initial=seed=0
        if not self.rec_ready:
            initial=self.rec_execute(REC_POOL_BYTES,len(rp.init))
            self.rec_ready=True
        if tuple(values)!=self.rec_last:
            for k in range(8):self.reg(rp.fin[k],sum(((v>>(32*(7-k)))&M32)<<(128*lane) for lane,v in enumerate(values)))
            seed=48
        inner=self.rec_execute(REC_POOL_BYTES+5*len(rp.init),len(rp.flat))
        assert inner==rp.ops
        for k in range(8):self.reg(rp.fin[k],self.reg(rp.fin[k])^_rep(prog().qwords[7-k]))
        for index in rp.fin[:2]:
            if self.mutation!='missing_output_mask':self.reg(index,self.reg(index)&RMASK)
        output=[sum(((self.reg(rp.fin[k])>>(128*lane))&M32)<<(32*(7-k)) for k in range(8)) for lane in range(len(values))]
        self.rec_last=tuple(output)
        if len(self.rec_meter)<16:self.rec_meter.append(dict(initial=initial,seed=seed,inner=inner,clears=0,polarity=8))
        return output

    def finish(self,reason):
        if self.phase not in ('search','recovery'):raise ValueError('terminal transition twice')
        self.retained_fetch();self.phase='done';self.reason=reason;self.trace.append(reason)

    def checkpoint(self,lane,index,value=None):
        if self.phase!='recovery' or lane not in (0,1) or not 0<=index<=self.p['kchk']:
            raise ValueError('checkpoint lifetime or index')
        at=64*index+32*lane
        if self.mutation=='overwrite_live' and index==self.p['kchk']:at+=64
        if at+32>REC_POOL_BYTES and self.mutation!='overwrite_live':raise ValueError('checkpoint boundary')
        return self.word(at,value)

    def native_call(self,name,args,site=None):
        if self.phase!='search':raise ValueError('fetch of dead decoder')
        start,size=self.entries[name];pc=start;count=0
        site=site or ('query_key' if name=='key' else name)
        call_at,caller,retpc,mapping=self.callers[site]
        for dst,src in mapping:self.reg(src,args[dst])
        for i in range(caller):
            raw=int.from_bytes(self.data[call_at+5*i:call_at+5*i+5],'little')
            if raw>>34:raise ValueError('caller encoding')
            op=OPS[raw&15];d=(raw>>4)&1023;a=(raw>>14)&1023;b=(raw>>24)&1023
            if op=='or':self.reg(d,self.reg(a)|self.reg(b))
            elif op=='set':self.reg(d,a|(b<<10))
            elif op=='jabs':pc=d|(a<<10)
            else:raise ValueError('caller opcode')
        if pc!=start:raise ValueError('caller entry mismatch')
        while True:
            if not start<=pc<start+size or (pc-start)%5:raise ValueError('native branch target')
            raw=int.from_bytes(self.data[pc:pc+5],'little');pc+=5;count+=1
            if raw>>34 or (raw&15)>=len(OPS):raise ValueError('native instruction encoding')
            op=OPS[raw&15];d=(raw>>4)&1023;a=(raw>>14)&1023;b=(raw>>24)&1023
            if op=='jz':count+=1
            if op=='set':self.reg(d,a|(b<<10))
            elif op=='add':self.reg(d,self.reg(a)+self.reg(b))
            elif op=='sub':self.reg(d,self.reg(a)-self.reg(b))
            elif op=='and':self.reg(d,self.reg(a)&self.reg(b))
            elif op=='or':self.reg(d,self.reg(a)|self.reg(b))
            elif op=='xor':self.reg(d,self.reg(a)^self.reg(b))
            elif op=='shl':self.reg(d,self.reg(a)<<self.reg(b) if self.reg(b)<256 else 0)
            elif op=='shr':self.reg(d,self.reg(a)>>self.reg(b) if self.reg(b)<256 else 0)
            elif op=='lt':self.reg(d,int(self.reg(a)<self.reg(b)))
            elif op=='jz':
                if self.reg(a)==0:pc=start+5*d
            elif op=='jmp':pc=start+5*d
            elif op=='jif':
                if self.reg(a):pc=start+5*d
            elif op in ('load','store'):
                address=32*self.reg(a if op=='load' else d)
                if address<0 or address+32>self.table_size:raise ValueError('native table access escaped')
                if op=='load':self.reg(d,self.word(address))
                else:self.word(address,self.reg(a))
            elif op=='ret':
                pc=self.reg(POINTER2)
                if pc!=retpc:raise ValueError('return escaped retained control')
                self.retained_fetch();self.operations+=count+caller;self.calls+=1
                return count,caller
            if count>20_000_000:raise ValueError('native execution cap')

    def block(self,group,value=None):
        if self.phase!='search':raise ValueError('table after handoff')
        bit=group*self.layout.bits;at=bit//8;shift=bit%8;length=(shift+self.layout.bits+7)//8
        if at+length>self.table_size:raise ValueError('table block boundary')
        old=int.from_bytes(self.data[at:at+length],'little');mask=(1<<self.layout.bits)-1
        if value is None:return (old>>shift)&mask
        if not 0<=value<self.layout.radix**self.layout.group:raise ValueError('invalid packed block')
        self.data[at:at+length]=((old&~(mask<<shift))|(value<<shift)).to_bytes(length,'little')

    def find(self,key,start=0,verify=False):
        digit=self.layout.digit(key);g=self.layout.group
        if self.native:
            self.native_call('key',{12:key},'verify_key' if verify else None);self.native_call('scan',{12:self.reg(12),11:self.high_slot,13:start},'verify_scan' if verify else None)
            index=self.reg(15);return index if index<self.high_slot else None
        for group in range(self.layout.groups(self.high_slot)):
            block=self.block(group)
            for i in range(g):
                block,value=divmod(block,self.layout.radix);index=g*group+i
                if index>=self.high_slot:return None
                if value==digit and index>=start:return index
        return None

    def match(self,key,start,skip):
        s=self.find(key,start,True)
        if s is not None and s==skip:s=self.find(key,skip+1,True)
        return s

    def verifier(self,lane):
        return self.birth(lane)>>236

    def verify_begin(self,lane,x,t):
        if not 0<=t+1<1<<18 or x>>self.vsh>=1<<236:raise ValueError('verifier field overflow')
        self.birth(lane,(x>>self.vsh)|((t+1)<<236))

    def verify_dp(self,lane):
        return ((self.birth(lane)&((1<<236)-1))<<self.vsh)|((1<<self.vsh)-1)

    def insert(self,slot,key):
        if not 0<=slot<self.slots:raise ValueError('slot overflow')
        digit=self.layout.digit(key)
        if self.native:
            self.native_call('key',{12:key},'insert_key');self.native_call('insert',{12:self.reg(12),15:slot})
        else:
            group,i=divmod(slot,self.layout.group);value=self.block(group);power=self.layout.radix**i
            old=(value//power)%self.layout.radix;self.block(group,value+(digit-old)*power)
        self.high_slot=max(self.high_slot,slot+1)

    def snapshot(self):return bytes(self.data)

    def restore(self,blob):
        if len(blob)!=ARENA_BYTES:raise ValueError('truncated arena')
        self.data[:]=blob;self.retained_fetch()
        if self.phase=='search':
            self.body_fetch()
            end=self.body_start+BODY_SIZE+sum(size for _,size in self.entries.values())
            if hashlib.sha256(self.data[self.body_start+BODY_SIZE:end]).digest()!=self.codec_hash:
                raise ValueError('decoder corrupted')
            packed=int.from_bytes(self.data[:self.table_size],'little')
            for _ in range(self.layout.groups(self.slots)):
                value=packed&((1<<self.layout.bits)-1);packed>>=self.layout.bits
                if value>=self.layout.radix**self.layout.group:raise ValueError('noncanonical packed block')
            if packed:raise ValueError('nonzero table padding')
```

## Appendix: probability

SHA-256 `74514fe0545d37f1abdaae06dab433e5b606f5480119cfa310af38721c445e90`.

```python
def probability_certificate(p=None):           # Lemma 2 in exact rationals and 60-digit decimals (every exp and ln correctly rounded), results moved outward by 1e-40
    p=p or plan(256)
    Tp,B,KAPPA,tmax=p['Tp'],p['B'],p['kappa'],p['tmax']
    CRr=p['cr']
    N_BITS,S1,D,LANES,SB,TB,CMAX,CUT_HALT_ORDER,CK=256,20,122,256,1<<48,18,7,8,1
    pp=Fraction(1,Tp<<KEYH)                                     # a fresh DP has a given key with probability 1/(Tp 2^KEYH)
    Nn,FINE,COARSE=1<<256,20000,2000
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
    delay, PA, PV, PC, PL, pa = Dm(0), Dm(0), Dm(0), Dm(0), Dm(0), pi_up(E[0])
    for a, b in zip(E, E[1:]):
        pb = pi_lo(b)
        R = max(0, B - (-(-b // LANES)))
        delay += (pa - pb) * ex(-th * R)                         # sum over the bins (a, b] of (Pi_a - Pi_b) (1 - theta)^(B - ceil(b / 256)) <= e^(-theta R)
        PA += (pa - pb) * min(Dm(1), 2 * ex(-th * (R - 2) / 2))  # detected by B, verification of the partner unfinished: P(2 rho + g > R - 1) <= 2 e^(-theta (R - 2) / 2)
        PV += (pa - pb) * min(Dm(tmax + LANES + CMAX), fd(Fraction(8 * Q, max(R, 1)), True))   # stored trails longer than R / 8 number at most 8 Q / R
        PC += pa - pb
        PL += (pa - pb) * min(Dm(1), fd(pp * (256 * th * R + 190), True))   # a slot stored later joins the chain of X before the end
        pa = pi_up(b)
    PA, PV, PC, PL = up(PA), up(PV), up(PC), up(PL)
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
    fresh_exponent = Fraction(Q, 3 * 10 ** 12 * (1 << STAGE1_HIT_BITS))
    replay_raw_exponent = Fraction(386 * M, 1000 * (1 << STAGE1_HIT_BITS))
    replay_exponent = fd(replay_raw_exponent, False) - 256 * upr(Dm(2).ln()) - upr(Dm(60 + VMAX).ln())   # 60 collision replays and at most VMAX verifier re-walks
    assert fresh_exponent > 1000 and replay_exponent > 1000 and 2400 * M <= Q
    exp_minus_1000 = upr(Dm(-1000).exp())
    p_stage_fresh = exp_minus_1000
    p_replay_simple = 3 * exp_minus_1000                          # simple replays at the rates 2^-11, 2^-20 and 2^-32
    l1p0 = 1 - Fraction((1 << CASCADE_K0) - 1, 1 << CASCADE_K0) ** LANES
    assert Fraction(B) * l1p0 / (3 * 10 ** 12) > 1000             # Chernoff: P(X > (1 + 1e-6) E X) <= exp(-(1e-6)^2 E X / 3) < e^-1000
    p_cascade = exp_minus_1000
    dp_exponent = fd(Fraction(386 * CRr, 1000 * (1 << 20)), False) - 256 * upr(Dm(2).ln()) - upr(Dm(2).ln())
    assert dp_exponent > 1000
    p_dpscreen = exp_minus_1000
    l2p1 = 1 - Fraction((1 << 20) - 1, 1 << 20) ** LANES
    assert Fraction(B) * l2p1 / (3 * 10 ** 12) > 1000
    p_cascade2 = exp_minus_1000
    residual_actual = p_start + p_dp_repeat + p_same_batch + p_60 + p_stage_fresh + p_replay_simple + p_cascade + p_cascade2 + p_dpscreen
    residual_reserve = Dm(2) ** -90
    assert residual_actual < residual_reserve
    residual_slack = residual_reserve - residual_actual
    p_tiny = p_start + p_dp_repeat + p_same_batch + p_60 + residual_reserve
    lamv = Fraction(Q, Np - Q)                                   # Pi_(m - w) <= Pi_m exp(lamv w) for m <= Q
    X1 = fd(lamv * pp * Q, True) * ((tmax + 1) * (ex(3 * lamv * M) + fd(3 * lamv * M, True) * ex(6 * lamv * M)) + 256 * ex(3 * lamv * M))   # ln E exp(lamv W), W = verifier walk evaluations before tau
    v_end = up((PA + PC * (tmax + LANES + CMAX) * fd(pp, True) + PL) * shift * fd(pp * (256 * q + (62 + VMAX) * (tmax + LANES + CMAX)), True))   # another false walk pending at the end
    v_chain = up(((PA * (tmax + LANES + CMAX) + PV) * fd(pp, True) + PL) * shift)   # the detecting trail itself still verifying a false slot at the end
    v_tail = fd(comb(tmax + LANES + CMAX, 5) * pp ** 4, True) + ex(pp * (tmax + LANES + CMAX) * (tmax + LANES + CMAX + 256) * Fraction(1909, 600) - Fraction(VMAX - 105, 2)) + up(ex(15 * H) / Dm(16) ** 16)   # >= 5 equal keys; > VMAX - 105 verifications after fresh DP events; >= 16 collisions
    terms = [pi_up(Q) * shift * up(X1.exp()), delay,             # collision (no partner, fewer fresh evaluations), detection delay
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
             v_end, v_chain, v_tail,                             # verification of key matches (Section 4, Step 7)
             up((-qd + (tmax - 59) * (1 + (qu / (tmax - 59)).ln())).exp()),   # table capacity
             p_tiny]
    residual = {"P_start": p_start, "P_DP-repeat": p_dp_repeat,
                "P_same-batch": p_same_batch, "P_60": p_60,
                "fresh exponent": fd(fresh_exponent, False),
                "replay exponent": replay_exponent,
                "P_stage-fresh": p_stage_fresh,
                "P_replay-simple": p_replay_simple, "P_cascade": p_cascade, "P_dpscreen": p_dpscreen, "P_cascade2": p_cascade2,
                "residual actual": residual_actual,
                "2^-90 reserve": residual_reserve,
                "reserve slack": residual_slack, "P_tiny charged": p_tiny,
                "P_A": PA, "P_V": PV, "P_C": PC, "P_L": PL, "verify exponent X1": X1, "P_verify-end": v_end, "P_verify-chain": v_chain, "P_verify-tail": v_tail}
    return 1 - sum(terms), residual
```

## Appendix: recovery_native

SHA-256 `75b50b479b0a67d6c59d2d9a71e9ecad52684fea702cdc4b3bb628eac3155d5e`.

```python
"""Persistent recovery registers and the packed two-lane DP control."""


def persistent_recovery(xs,rp=None):
    rp=rp or rec()
    for k in range(8):
        rp.regs[rp.fin[k]]=sum(((value>>(32*(7-k)))&M32)<<(128*lane) for lane,value in enumerate(xs))
    operations=rp.run(rp.flat)
    result=[sum(((rp.regs[rp.fin[k]]>>(128*lane))&M32)<<(32*(7-k)) for k in range(8)) for lane in range(len(xs))]
    return result,operations


def packed_dp_flags(words,tp,alive):
    rep1=1|(1<<128);guard=(1<<64)|(1<<192)
    mask32=M32|(M32<<128);mask26=((1<<26)-1)*rep1
    mask20=((1<<20)-1)*rep1;mask12=4095*rep1
    count=0
    prefix=words[6]|words[5];count+=1
    prefix&=mask32;count+=1
    scratch=words[4]&mask26;count+=1
    prefix|=scratch;count+=1
    scratch=(words[7]^mask20)&mask20;count+=2
    prefix|=scratch;count+=1
    prefix|=guard;count+=1
    prefix=(prefix-rep1)&ALL;count+=1
    prefix>>=63;count+=1
    prefix&=rep1;count+=1
    window=words[7]&mask32;count+=1
    window|=guard;count+=1
    window=(window-(tp<<20)*rep1)&ALL;count+=1
    window>>=63;count+=1
    window&=rep1;count+=1
    flags=prefix&window;count+=1
    flags&=alive;count+=1
    count+=2
    assert count==20
    return flags,count

def packed_dp_quick(words,alive):
    rep1=1|(1<<128);mask20=((1<<20)-1)*rep1;count=0
    screen=words[7]&mask20;count+=1
    screen=(screen+rep1)&ALL;count+=1
    screen&=alive<<20;count+=1
    count+=2
    assert count==5
    return screen!=0,count


def recovery_overhead_bound():
    parts=dict(polarity_xor=8,canonical_input_limbs=2,packed_dp=5,
               checkpoint_countdown=3,step_limit_loop=3)
    assert sum(parts.values())==21==RECOVER_EXTRA
    return parts


def recovery_slot_audit(rp=None,mutate=None):
    rp=rp or rec();flat=list(rp.flat)
    if mutate is not None:flat[mutate[0]]=mutate[1]
    canon=M32|(M32<<128);pair=(M32|(M32<<64))*(1|(1<<128));masks=[canon]*8
    for _ in range(8):
        R=dict(enumerate(rp.regs0));hazards=[]
        for k in range(8):R[rp.fin[k]]=masks[k]
        for i,(op,x,y,z) in enumerate(flat):
            if op in('^','|'):R[x]=R[y]|R[z]
            elif op=='&':R[x]=R[y]&R[z]
            elif op=='>':R[x]=R[y]>>z
            elif op=='<':
                if z==32 and R[y]&~pair&ALL:hazards.append((i,'duplication source not canonical'))
                R[x]=(R[y]<<z)&ALL
            elif op=='+':
                a,b=R[y],R[z];res=carry=0
                for bit in range(256):
                    ai,bi=(a>>bit)&1,(b>>bit)&1;res|=(ai|bi|carry)<<bit;carry=(ai&bi)|(carry&(ai|bi))
                    if carry and (bit+1)%64==0 and bit<255:hazards.append((i,'carry across a slot boundary'))
                R[x]=res
            else:raise ValueError(op)
        new=[((R[rp.fin[k]]|canon)&(RMASK if k<2 else ALL))|masks[k] for k in range(8)]
        if new==masks:return hazards,masks
        masks=new
    raise AssertionError('slot audit: no fixed point')
```

## Appendix: control.py

SHA-256 `1e9cc02377b629b78084400ba69f2c47fc822210658bc6acee1ab421a76ddb7c`.

```python
"""Live plan, ledger, unified search, and checkpoint recovery."""
KAPPA_256=48
KR=Fraction(1273,100)
TP_256=2976
BATCHES_256=1323625150395642000000000000000000000
EXPECTED_N=57342576859576163773377775376614294277303
LAST_ARENAS=[]
TRACE_ARENAS=False


def _e2max(B,c):
    M=c+(1<<48)
    return -(-(B*256*1000001)//(10**6*(1<<STAGE1_HIT_BITS)))+(-(-((120+2*VMAX)*M)//(1<<STAGE1_HIT_BITS)))+64


def _l1max(B,c):
    p0=1-Fraction((1<<CASCADE_K0)-1,1<<CASCADE_K0)**LANES;M=c+(1<<48)
    return -(-(B*p0.numerator*1000001)//(p0.denominator*1000000))+(-(-((120+2*VMAX)*M)//(1<<CASCADE_K0)))+64


def _l2max(B,c):
    p1=1-Fraction((1<<20)-1,1<<20)**LANES;M=c+(1<<48)
    return -(-(B*p1.numerator*1000001)//(p1.denominator*1000000))+(-(-((120+2*VMAX)*M)//(1<<20)))+64


def live_layout(pr=None):
    pr=pr or prog();filt=stage1_ops(pr.pin,STAGE1_PLANES)
    base=pr.instr*4+rec().instr*5+(filt+CASCADE_L1_CODE+CASCADE_L2_CODE+LOOP_OPS+HANDLER_CODE+RECOVERY_CODE+SETUP_CODE+DP_EXTRA_CODE)*5+ADVICE
    layout=layout_for(TP_256,KEYH+(TP_256-1).bit_length());added=layout.costs(1)['code_bytes'];code=base+added
    regs=32*(pr.nregs+3);counter=16384;arrays=2048;live=base-pr.instr*4;pad=(-live)%32
    lo,hi=0,200000
    while hi-lo>1:
        mid=(lo+hi)//2
        if layout.table_bytes(mid+LANES+CMAX)+code+regs+counter+arrays+pad<=MEM_LIMIT:lo=mid
        else:hi=mid
    table=layout.table_bytes(lo+LANES+CMAX)
    pool=MEM_LIMIT-regs-counter-arrays-live-pad
    deadpad=pool-table-pr.instr*4-added
    assert deadpad>=0 and pool%64==0
    result=dict(code=code,body=pr.instr*4,added_code=added,retained_code=live,
        registers=regs,counters=counter,arrays=arrays,table=table,tmax=lo,
        slots=lo+LANES+CMAX,pool=pool,kchk=pool//64-1,dead_padding=deadpad,
        live_padding=pad,total_bytes=code+regs+counter+arrays+table+deadpad+pad)
    scratch=MAX_NODES+GEN_STATE_BYTES+len(_ADD_HINTS)+GEN_CONSTANT_BYTES+4096
    result['setup_bytes']=code+regs+counter+arrays+deadpad+pad+WASM_EMITTER_INSTR*36+scratch
    return result


def machine_constants(pr=None):
    pr=pr or prog();m=live_layout(pr);filt=stage1_ops(pr.pin,STAGE1_PLANES)
    return pr.kernel,filt,pr.kernel+filt+LOOP_OPS,m['code'],m['tmax']


def table_bytes(tmax):return layout_for(TP_256,KEYH+(TP_256-1).bit_length()).table_bytes(tmax+LANES+CMAX)


def plan(n,kappa=None,Tp=None):
    if n!=256:
        cfg=CFG[n];s1,W=cfg['s1'],cfg['W'];N=1<<n;tp=cfg['Tp'];L=Fraction(1<<(s1+W),tp)
        u=isqrt(2*N*LAMBDA.numerator//LAMBDA.denominator)+2
        num,den=u+INFLIGHT*L+1,CUTLOSS.denominator
        q=-(-(num*den)//(den-CUTLOSS.numerator));B=-(-q//LANES)
        cap=-(-cfg['kappa']*L.numerator//L.denominator);fb=(tp-1).bit_length()
        return dict(n=n,s1=s1,W=W,D=s1+W,Tp=tp,fb=fb,kb=min(cfg['kh'],n-s1-W),vmax=VMAX,
            L=L,N=N,Q=B*LANES,B=B,kappa=cfg['kappa'],Sb=cfg['Sb'],c=cap,
            capr=cap+cfg['Sb'],cr=cap+cfg['Sb'],kchk=KCHK,
            tmax=4*(B*LANES//int(L))+64,e2max=2*B*LANES//(1<<s1)+64,cmax=10**9)
    assert kappa in (None,KAPPA_256) and Tp in (None,TP_256)
    m=live_layout();L=Fraction(1<<122,TP_256);B=BATCHES_256
    c=-(-KAPPA_256*L.numerator//L.denominator)
    cr=-(-(KR*L.numerator)//L.denominator)
    k=m['kchk'];stride=cr//(k+1)+1
    return dict(n=256,s1=20,W=102,D=122,Tp=TP_256,fb=(TP_256-1).bit_length(),kb=KEYH,vmax=VMAX,L=L,N=1<<256,
        Q=256*B,B=B,kappa=KAPPA_256,Sb=1<<48,c=c,capr=c+(1<<48),cr=cr,
        kchk=k,checkpoint_stride=stride,tmax=m['tmax'],
        e2max=_e2max(B,c),l1max=_l1max(B,c),l2max=_l2max(B,c),dpmax=-(-4*cr//(1<<20))+64,cmax=CMAX)


def rec_ops(p,pk):
    D=p['cr']//(p['kchk']+1)+1;probes=p['kchk'].bit_length()+2
    return p['cr']*(pk+RECOVER_EXTRA)+p['kchk']*CHK_OPS+(probes+1)*D*(pk+RECOVER_EXTRA)+probes*PROBE_OPS+600+len(rec().init)


def ledger(p=None,pr=None):
    p=p or plan(256);pr=pr or prog();search_envelopes()
    ph,filt,body,code,_=machine_constants(pr);m=live_layout(pr)
    costs=layout_for(p['Tp'],p['kb']+p['fb']).costs(p['tmax']+LANES+CMAX)
    emitter=WASM_OPERATOR_FACTOR*WASM_RUN_OPERATORS+1
    parts=dict(main=body*p['B'],slices=-(-p['B']//p['Sb'])*SLICE_OPS,
        stage1_hits=p['e2max']*HIT_OPS,stage1_l1=(p['l1max']+1)*CASCADE_L1_OPS if 'l1max' in p else 0,stage1_l2=(p['l2max']+1)*CASCADE_L2_OPS if 'l2max' in p else 0,dp_slow=(p['dpmax']+1)*DP_SLOW_OPS if 'dpmax' in p else 0,
        events=(p['tmax']+1)*(EVENT_OPS+VERIFY_TEST_OPS+6*(p['tmax']+LANES+CMAX)),
        cuts=p['cmax']*CUT_OPS,recovery=rec_ops(p,packed_ops()),
        verify=p['vmax']*(EVENT_OPS+6*(p['tmax']+LANES+CMAX)+2*costs['scan']+2*costs['key']+48)+LANES*8,
        setup=SETUP_FIXED+emitter,offset_search=OFFSET_SEARCH_OPS,selector_search=SELECTOR_SEARCH_OPS,advice_search=ADVICE_SEARCH_OPS,
        radix_events=(p['tmax']+1)*(costs['scan']+costs['insert']+2*costs['key']+16),
        radix_setup=costs['clear']+2*costs['code_bytes']+100)
    assert sum(setup_bound(m).values())<=SETUP_FIXED
    return dict(parts=parts,total=sum(parts.values()),plan=p,body=body,emitter=emitter,memory=m)


def setup_bound(m):
    # Includes relocation of the unchanged emitter's temporary output. The
    # separately charged radix clearing/installation row is retained in full.
    return dict(start_lane_construction=256*2400,plane_clear=256*5,birth_clear=256*5,
        trail_ids=256*20,table_clear=5*(m['table']//32)+10,
        body_relocation=5*((m['body']+31)//32)+17,scalar_initialization=4096,
        plane_register_reload=512,phase_control=2048)


def boundary_test(pr,p):
    stream=_encode_body([({'^':1,'&':2,'|':3,'~':6}[op],d,a,b) for op,d,a,b in pr.recs])
    assert len(stream)==4*pr.instr and all(max(r[1:])<1024 for r in pr.recs)
    layout=layout_for(p['Tp'],p['kb']+p['fb']);m=live_layout(pr)
    largest=(((1<<p['kb'])-1)<<p['fb'])|(p['Tp']-1)
    assert layout.key(layout.digit(largest))==largest and layout.radix**layout.group<1<<256
    assert m['slots']<1<<18 and m['total_bytes']==1<<20 and m['table']==table_bytes(p['tmax'])
    assert (m['kchk']+1)*64==m['pool'] and p['cr']//p['checkpoint_stride']<=m['kchk']
    for image in layout.programs().values():assert len(image.packed())==5*len(image.code)
    return dict(body_bytes=len(stream),max_register=max(max(r[1:]) for r in pr.recs),
                table_bytes=m['table'],added_code=m['added_code'],total_bytes=m['total_bytes'])


def recover(p,r,t0,t1,f2,kchk=None,arena=None):
    kchk=kchk or p['kchk'];cap=p['cr'];D=cap//(kchk+1)+1
    if arena is None:
        arena=Arena(dict(p,kchk=kchk));arena.begin(r);arena.handoff(t0,t1)
    if arena.phase!='recovery':raise ValueError('missing recovery handoff')
    if p['n']==256:f2=arena.rec_step
    if arena.mutation=='bad_stride':D=max(1,cap//kchk)
    mask=p['N']-1;xs=[(r+t0)&mask,(r+t1)&mask];lengths=[None,None];ends=[None,None]
    for lane,x in enumerate(xs):arena.checkpoint(lane,0,x)
    arena.scalar(8,0)
    for distance in range(1,cap+1):
        xs=f2(xs)
        if distance%D==0:
            for lane in (0,1):arena.checkpoint(lane,distance//D,xs[lane])
        if p['n']==256 and (p['s1'],p['W'])==(20,102):
            alive=sum(1<<(128*i) for i in (0,1) if lengths[i] is None)
            words=[arena.reg(rec().fin[k]) for k in range(8)]
            if packed_dp_quick(words,alive)[0]:
                slow=arena.scalar(8)+1;arena.scalar(8,slow)
                if slow>p['dpmax']:raise Halt('recovery screen budget')
                flags,_=packed_dp_flags(words,p['Tp'],alive)
            else:flags=0
        else:flags=sum(int(is_dp(xs[i],p))<<(128*i) for i in (0,1))
        for lane in (0,1):
            if lengths[lane] is None:
                if (flags>>(128*lane))&1:lengths[lane],ends[lane]=distance,xs[lane]
        if None not in lengths:break
    else:raise Halt('recovery cap')
    long=0 if lengths[0]>=lengths[1] else 1;short=1-long
    lb=lengths[short];q,rem=divmod(abs(lengths[0]-lengths[1]),D)
    def aligned(index):return walk([arena.checkpoint(long,index+q)],rem,f2)[0]
    if ends[0]!=ends[1] or aligned(0)==arena.checkpoint(short,0):return None
    low,high=0,lb//D+1
    while high-low>1:
        mid=(low+high)//2
        if aligned(mid)==arena.checkpoint(short,mid):high=mid
        else:low=mid
    x,y=aligned(low),arena.checkpoint(short,low)
    for _ in range(min(high*D,lb)-low*D):
        fx,fy=f2([x,y])
        if fx==fy:
            if arena.mutation=='same_input':return x,x
            if arena.mutation=='resume_body':arena.body_fetch()
            return x,y
        x,y=fx,fy
    return None


def _cascade(planes,arena,cnt,p,pin):
    # levels 1 and 2 of the stage-1 cascade, counted in scalar slots 5 and 6 (proof 3.4)
    hit=stage1(planes,p['s1'],pin)
    if p.get('l1max') is not None:
        acc=ALL
        for q in planes[:CASCADE_K0]:acc&=q
        if acc:
            l1=arena.scalar(5)+1;arena.scalar(5,l1);cnt['stage1_l1']=l1
            if l1>p['l1max']:raise Halt('cascade budget')
            acc=ALL
            for q in planes[:STAGE1_PLANES]:acc&=q
            if acc:
                l2=arena.scalar(6)+1;arena.scalar(6,l2);cnt['stage1_l2']=l2
                if l2>p['l2max']:raise Halt('cascade budget')
    return hit

def _recover_pair(arena,p,s,t,eng,cnt):
    # The only handoff: a verified key match, or the pending verification at the end of the batch budget.
    seed,t0,t1=arena.handoff(s,t);cnt['recoveries']+=1
    result=recover(p,seed,t0,t1,eng.f2,arena=arena)
    if result is None:raise Halt('recovery found no pair')
    if result[0]==result[1]:raise ValueError('invalid recovered pair')
    arena.finish('success');return result

def _search(eng,p,r,cnt,mutation=None):
    n=p['n'];mask=p['N']-1;pin=eng.pin
    arena=Arena(p,mutation,native=n==256);arena.begin(r)
    if TRACE_ARENAS:LAST_ARENAS.append(arena)
    nxt=LANES;arena.scalar(1,nxt)
    for index in (2,3,4,5,6,9):arena.scalar(index,0)
    planes=pack_lanes([(r+t)&mask for t in range(LANES)],n,pin)
    for j,value in enumerate(planes):arena.reg(INREG(j),value)
    cnt['inserts']+=LANES;batches=0
    try:
        while batches<p['B']:
            if mutation=='early_handoff':arena.handoff(0,1)
            arena.body_fetch();planes=[arena.reg(INREG(j)) for j in range(n)]
            planes=arena.body_step() if n==256 else list((yield planes));batches+=1
            arena.reg(884,batches);cnt['batches']+=1;hit=_cascade(planes,arena,cnt,p,pin)
            for j,v in enumerate(planes):arena.reg(INREG(j),v)
            while hit:
                hits=arena.scalar(3)+1;arena.scalar(3,hits);cnt['stage1_hits']=hits
                if hits>p['e2max']:raise Halt('stage-1 budget')
                arena.planes(planes)
                lane=(hit&-hit).bit_length()-1;hit&=hit-1;x=lane_value(planes,lane,pin,n)
                if is_dp(x,p):
                    t=arena.verifier(lane)
                    if t:
                        # A verifier lane reached the DP of the matched slot: compare it with the stored DP of trail t.
                        t-=1;s=arena.trail(lane);v=arena.verify_dp(lane)
                        if x==v and mutation!='skip_compare':return _recover_pair(arena,p,s,t,eng,cnt)
                        if mutation=='trust_key':return _recover_pair(arena,p,s,t,eng,cnt)
                        s=arena.match(dp_key(v,p),s+1,t) if mutation!='no_rescan' else None
                    else:
                        key=dp_key(x,p);finished=arena.scalar(2)+1;arena.scalar(2,finished)
                        cnt['finished']=finished;s=arena.find(key)
                        if finished>p['tmax']:raise Halt('table full')
                        t=arena.trail(lane);arena.insert(t,key)
                        if mutation=='trust_key' and s is not None:return _recover_pair(arena,p,s,t,eng,cnt)
                    if s is not None:
                        v=arena.scalar(9)+1;arena.scalar(9,v);cnt['verifications']=v
                        if v>p['vmax']:raise Halt('verification budget')
                        arena.verify_begin(lane,x if not arena.verifier(lane) else arena.verify_dp(lane),t);arena.trail(lane,s)
                    else:
                        nxt=arena.scalar(1);arena.trail(lane,nxt);nxt+=1;arena.scalar(1,nxt)
                        arena.high_slot=nxt;arena.birth(lane,batches)
                    planes=set_lane(planes,lane,(r+arena.trail(lane))&mask,pin,n);cnt['inserts']+=1
                    for j,value in enumerate(planes):arena.reg(INREG(j),value)
            if batches%p['Sb']==0:
                for lane in range(LANES):
                    if not arena.verifier(lane) and batches-arena.birth(lane)>=p['c']:
                        cuts=arena.scalar(4)+1;arena.scalar(4,cuts);cnt['cut']=cuts
                        if cuts>p['cmax']:raise Halt('cut budget')
                        nxt=arena.scalar(1);arena.trail(lane,nxt);nxt+=1;arena.scalar(1,nxt)
                        arena.high_slot=nxt;arena.birth(lane,batches)
                        planes=set_lane(planes,lane,(r+arena.trail(lane))&mask,pin,n);cnt['inserts']+=1
                        for j,value in enumerate(planes):arena.reg(INREG(j),value)
        for lane in range(LANES):
            t=arena.verifier(lane)
            if t:return _recover_pair(arena,p,arena.trail(lane),t-1,eng,cnt)
        arena.finish('batch budget');return None
    except Halt as error:
        arena.finish(str(error) or 'failure');raise
    except BaseException:
        if arena.phase in ('search','recovery'):arena.finish('error')
        raise


def e1_rows(trials):
    # Keep a bounded number of physical one-MiB arenas in the organizer's
    # 128-MiB process. Batching changes only the test mirror's host scheduling.
    rows=[]
    for offset in range(0,len(trials),8):rows.extend(parallel_rows(trials[offset:offset+8]))
    return rows
```

## Appendix: acceptance

SHA-256 `d77363836d91f874afbad6c5c2240d91411f3a10ef5c78867a7debbb13edfa80`.

```python
"""One acceptance gate for the real program and instruction/control mutants."""


def _drive(engine,p,seed,mutation=None,reference=False):
    global TRACE_ARENAS
    counter=Counters();answer=None;TRACE_ARENAS=not reference;LAST_ARENAS[:]=[]
    gen=reference_search(engine,p,seed,counter) if reference else _search(engine,p,seed,counter,mutation)
    try:
        while True:
            planes=gen.send(answer);answer=engine.step(*planes)
    except StopIteration as stop:result=stop.value;reason='success' if result else 'batch budget'
    except Halt as error:result=None;reason=str(error) or 'failure'
    arena=LAST_ARENAS[-1] if LAST_ARENAS else None;TRACE_ARENAS=False
    return result,dict(counter),reason,arena


class ToyEngine:
    def __init__(self,mapping,n=16):self.mapping=mapping;self.n=n;self.pin=[0]*n
    def g(self,x):return self.mapping.get(x,x if x%4 else x+1)&((1<<self.n)-1)
    def f2(self,xs):return [self.g(x) for x in xs]
    def step(self,*planes):return pack_lanes(self.f2(lanes_of(planes,self.n,self.pin)),self.n,self.pin)


def _toy_plan(cap=64,count=64):
    p=plan(16);p.update(B=cap+4,cr=cap,kchk=count,tmax=128,c=10**6,Sb=10**6,cmax=7,e2max=10000)
    return p


def _toy_graph(length):
    a=[1]+[1001+4*i for i in range(5)]
    b=[2]+[2001+4*i for i in range(5)]
    shared=[3001+4*i for i in range(length-len(a))]+[0]
    graph={0:0}
    for path in (a+shared,b+shared):graph.update(zip(path,path[1:]))
    return graph,(a[-1],b[-1])


def _gate_table(mutation):
    p=plan(256);native=Arena(p,mutation,True);mirror=Arena(p,None,False)
    native.begin(17);mirror.begin(17)
    keys=[0,(7<<p['fb'])|4,(((1<<p['kb'])-1)<<p['fb'])|(p['Tp']-1)]
    slots=[0,8,11];costs=native.layout.costs(native.slots)
    for slot,key in zip(slots,keys):
        before=native.operations;native.insert(slot,key);mirror.insert(slot,key)
        assert native.data[:native.table_size]==mirror.data[:mirror.table_size],'native insertion parity'
        assert native.operations-before<=costs['key']+costs['insert']+8,'insertion operation cap'
    native.insert(9,keys[1]);mirror.insert(9,keys[1])
    for key,expected in zip(keys,slots):
        before=native.operations;found=native.find(key)
        assert found==expected,'native lookup/first-match order'
        assert native.operations-before<=costs['key']+costs['scan']+8,'scan operation cap'
    assert native.phase=='search'
    matched=native.find(keys[0]);seed,t0,t1=native.handoff(matched,1)
    assert (seed,t0,t1)==(17,0,1) and native.scalar(0)==17
    native.checkpoint(1,p['kchk'],ALL);native.retained_fetch()
    assert native.checkpoint(1,p['kchk'])==ALL
    try:native.body_fetch()
    except ValueError:pass
    else:raise AssertionError('dead body fetch accepted')
    try:native.native_call('key',{12:0})
    except ValueError:pass
    else:raise AssertionError('dead decoder fetch accepted')
    native.finish('boundary control')
    return dict(native_records=sum(len(v.code) for v in native.programs.values()),bytes=live_layout()['added_code'])


def _gate_persistent(mutation):
    import random
    rng=random.Random(912);p=plan(256);arena=Arena(p,mutation);arena.begin(1);arena.handoff(0,1)
    xs=None
    for i in range(100):
        if i<4:xs=[rng.getrandbits(256),rng.getrandbits(256)]
        got=arena.rec_step(xs)
        assert got==[f_scalar(x)^prog().qint for x in xs],'persistent recovery parity'
        assert arena.rec_meter[-1]['inner']==rec().ops
        xs=got
    assert sum(item['initial'] for item in arena.rec_meter)==len(rec().init),'initialization repeated'
    parts=recovery_overhead_bound();assert sum(parts.values())<=21
    rep1=1|(1<<128)
    m20=(1<<20)-1;values=[0,1,p['Tp']<<20,(p['Tp']-1)<<20,1<<32,1<<121,1<<122,ALL,m20,((p['Tp']-1)<<20)|m20,(p['Tp']<<20)|m20,(1<<122)|m20,(1<<32)|m20,(1<<121)|m20];seen=0
    for x in values:
        for y in values:
            words=[((x>>(32*(7-i)))&M32)|(((y>>(32*(7-i)))&M32)<<128) for i in range(8)]
            words[5]|=3<<32;words[5]|=5<<160
            for alive in (0,1,1<<128,rep1):
                flags,count=packed_dp_flags(words,p['Tp'],alive)
                expected=(int(is_dp(x,p))|(int(is_dp(y,p))<<128))&alive
                assert flags==expected and count==20,'packed DP screen'
                seen|=flags
                quick,qcount=packed_dp_quick(words,alive)
                low=((1<<20)-1)
                assert qcount==5 and quick==bool((int((x&low)==low) and (alive&1)) or (int((y&low)==low) and (alive>>128&1))),'packed DP quick screen'
                assert quick or not flags,'screen misses a DP'
    assert seen==rep1,'no positive full DP test';hazards,masks=recovery_slot_audit();assert not hazards,'recovery slot audit'
    at=[i for i,r in enumerate(rec().flat) if r[0]=='&' and r[3]==40][0];rr=rec().flat[at]
    neg,_=recovery_slot_audit(mutate=(at,('|',rr[1],rr[2],rr[2])));assert neg,'recovery slot audit negative control'
    arena.finish('persistent control')
    return dict(calls=100,inner=rec().ops,outer_bound=sum(parts.values()),audit_masks=len(masks),audit_negative_hazards=len(neg))


def _gate_full_width():
    class NativeOnly:
        pin=[0]*256
        def step(self,*planes):raise AssertionError('detached full-width body')
        def f2(self,xs):raise AssertionError('detached full-width recovery')
    engine=NativeOnly();p=plan(256);p['B']=2
    result,counters,reason,arena=_drive(engine,p,7)
    assert result is None and reason=='batch budget' and counters['batches']==2
    values=[7+i for i in range(256)]
    for _ in range(2):values=[f_scalar(x)^prog().qint for x in values]
    planes=[arena.reg(INREG(j)) for j in range(256)]
    assert lanes_of(planes,256,engine.pin)==values,'arena body execution'
    p=plan(256);p.update(B=1,s1=0,W=0,D=0,Tp=1,fb=0,kb=0,tmax=256,vmax=1000,cr=2,kchk=2)
    result,counters,reason,arena=_drive(engine,p,7)
    assert result is None and reason=='recovery found no pair'
    assert counters['recoveries']==1 and arena.trace==['setup','search','recovery',reason]
    assert (arena.scalar(0),arena.scalar(1),arena.scalar(2))==(7,0,1)
    assert len(arena.rec_meter)==1 and arena.rec_meter[0]['inner']==rec().ops
    assert [int.from_bytes(arena.data[i:i+32],'little') for i in (0,32)]==[7,8],'checkpoints reuse the table words'
    return dict(body_batches=2,body_records=2*43288,forced_native_recovery=True)


def _gate_transitions(mutation):
    checked=[]
    for cap,count in ((64,64),(32,7)):
        graph,expected=_toy_graph(cap);engine=ToyEngine(graph);p=_toy_plan(cap,count)
        result,counters,reason,arena=_drive(engine,p,1,mutation)
        assert result==expected and reason=='success','search/recovery result'
        assert arena.phase=='done' and arena.trace==['setup','search','recovery','success']
        assert arena.scalar(0)==1 and (arena.scalar(1),arena.scalar(2))==(0,1)
        if cap==64:
            assert hashlib.sha256(arena.data[arena.body_start:arena.body_start+BODY_SIZE]).digest()!=arena.body_hash,'body not reused'
        checked.append(reason)
    scenarios=[]
    p=_toy_plan();p['B']=0;scenarios.append((p,ToyEngine({}),'batch budget'))
    p=_toy_plan();p['e2max']=0;scenarios.append((p,ToyEngine({1:0,2:0}),'stage-1 budget'))
    p=_toy_plan();p['tmax']=0;scenarios.append((p,ToyEngine({1:0,2:0}),'table full'))
    p=_toy_plan();p.update(Sb=1,c=1);scenarios.append((p,ToyEngine({}),'cut budget'))
    p=_toy_plan();p['cr']=1;graph,_=_toy_graph(32);scenarios.append((p,ToyEngine(graph),'recovery cap'))
    false_match={1:0,2:16384,0:0,16384:16384}
    p=_toy_plan();scenarios.append((p,ToyEngine(false_match),'batch budget'))
    p=_toy_plan();p['vmax']=0;scenarios.append((p,ToyEngine(false_match),'verification budget'))
    p=_toy_plan();scenarios.append((p,ToyEngine({1:2,2:0,0:0}),'recovery found no pair'))
    for p,engine,expected in scenarios:
        result,counters,reason,arena=_drive(engine,p,1,mutation)
        assert result is None and reason==expected,(reason,expected)
        assert arena.phase=='done' and arena.reason==expected
        try:arena.body_fetch()
        except ValueError:pass
        else:raise AssertionError('body fetch after terminal exit')
        checked.append(reason)
    engine=ToyEngine({1:16384,16384:16384,2:1001,1001:0,0:0,3:1005,1005:1001})
    result,counters,reason,arena=_drive(engine,_toy_plan(),1,mutation)
    assert reason=='success' and set(result)=={2,1005} and counters['verifications']==3,'verification chain'
    checked.append('verification chain')
    return checked


def acceptance_gate(mutation=None):
    table=_gate_table(mutation);persistent=_gate_persistent(mutation)
    transitions=_gate_transitions(mutation)
    result=ledger();assert result['total']==EXPECTED_N and result['memory']['total_bytes']==1<<20
    return dict(table=table,persistent=persistent,transitions=transitions,total=result['total'])


def arithmetic_parity():
    import random
    rng=random.Random(47);p=plan(256);counts={}
    for name in ('mul','div'):
        program=Program();program.init()
        if name=='mul':program.mul(12,10,11)
        else:program.div(12,13,10,11)
        program.emit('ret');image=program.packed()
        arena=Arena(p);start,size=arena.entries['key'];assert len(image)<=size
        arena.data[start:start+len(image)]=image;arena.entries['arithmetic']=(start,len(image))
        arena.link_caller('arithmetic','arithmetic',((10,100),(11,101)));arena.begin(0)
        cases=[(0,1),(ALL,1),(ALL,(1<<48)+1),(ALL,ALL if name=='mul' else (1<<48)-1)]
        cases += [(rng.getrandbits(256),rng.randrange(1,1<<48)) for _ in range(12)]
        largest=0
        for a,b in cases:
            count,caller=arena.native_call('arithmetic',{10:a,11:b});largest=max(largest,count)
            if name=='mul':assert arena.reg(12)==a*b&ALL
            else:assert (arena.reg(12),arena.reg(13))==divmod(a,b)
            assert caller==4 and count<=(2576 if name=='mul' else 4112)
        counts[name]=dict(cases=len(cases),maximum_operations=largest)
    return counts


def table_boundary_parity():
    p=plan(256);arena=Arena(p,native=True);mirror=Arena(p);arena.begin(0);mirror.begin(0)
    offsets=set();count=0
    for group in range(64):
        g=arena.layout.group;slot=g*group+group%g;key=((group+1)<<p['fb'])|(group%p['Tp'])
        arena.insert(slot,key);mirror.insert(slot,key);offsets.add(group*arena.layout.bits%256);count+=1
        assert arena.data[:arena.table_size]==mirror.data[:mirror.table_size],'packed boundary insertion'
    slot=arena.slots-1;key=(((1<<p['kb'])-1)<<p['fb'])|(p['Tp']-1)
    arena.insert(slot,key);mirror.insert(slot,key);count+=1
    assert arena.data[:arena.table_size]==mirror.data[:mirror.table_size],'last allocated slot'
    assert len(offsets)==64 and not any(arena.data[arena.table_size-32:arena.table_size]),'guard word'
    for key in (p['Tp'],1<<(p['kb']+p['fb'])):
        try:arena.layout.digit(key)
        except ValueError:pass
        else:raise AssertionError('invalid key accepted')
    return dict(insertions=count,bit_offsets=len(offsets),last_slot=slot,guard_zero=True)


def _gate_cascade():
    p=plan(256);pin=[0]*256;arena=Arena(p);arena.begin(1);cnt={}
    def planes_with(ones):
        pl=[0]*256
        for j in ones:pl[j]=ALL
        return pl
    assert _cascade(planes_with(range(10)),arena,cnt,p,pin)==0 and (arena.scalar(5),arena.scalar(6))==(0,0),'level 0 fails'
    assert _cascade(planes_with(range(11)),arena,cnt,p,pin)==0 and (arena.scalar(5),arena.scalar(6))==(1,0),'level 1 only'
    assert _cascade(planes_with(range(20)),arena,cnt,p,pin)==ALL and (arena.scalar(5),arena.scalar(6))==(2,1),'level 2 hit'
    pl=planes_with(range(20));pl[37]=(1<<3)|(1<<7)
    assert _cascade(pl,arena,cnt,p,pin)==ALL^((1<<3)|(1<<7)) and (arena.scalar(5),arena.scalar(6))==(3,2),'prefix plane removes lanes'
    pl=planes_with(range(20));pl[43]=ALL
    assert _cascade(pl,arena,cnt,p,pin)==0 and arena.scalar(6)==3,'last prefix plane removes every lane'
    pl=planes_with(range(20));pl[44]=ALL
    assert _cascade(pl,arena,cnt,p,pin)==ALL,'plane 44 is not part of the filter'
    counts=(arena.scalar(5),arena.scalar(6));arena.finish('cascade control')
    for key in ('l1max','l2max'):
        other=Arena(p);other.begin(1);q=dict(p);q[key]=0
        try:_cascade(planes_with(range(20)),other,{},q,pin)
        except Halt:pass
        else:raise AssertionError('budget ignored: '+key)
        other.finish('cascade control')
    return dict(counters=counts,prefix_planes=CASCADE_L2_PLANES)


def acceptance_suite():
    import random
    result=acceptance_gate();result['native_arithmetic']=arithmetic_parity();result['table_boundaries']=table_boundary_parity();result['full_width']=_gate_full_width();result['cascade']=_gate_cascade();mutants=[]
    for name in ('zero_digit','decrement_scan','wrong_shift','wrong_radix','overwrite_live',
                 'bad_stride','resume_body','same_input','early_handoff','clobbered_constant','missing_output_mask',
                 'trust_key','skip_compare','no_rescan'):
        try:acceptance_gate(name)
        except (AssertionError,ValueError,IndexError,Halt) as error:mutants.append(dict(name=name,rejected=True,reason=str(error)))
        else:raise AssertionError('surviving mutant: '+name)
    p=plan(256);arena=Arena(p);arena.begin(2);snapshot=arena.snapshot();negative=[]
    for label,blob in [('truncated',snapshot[:-1]),('oversized',snapshot+b'\x00')]:
        try:arena.restore(blob)
        except ValueError:negative.append(label)
        else:raise AssertionError(label)
    for label,at in [('body corruption',arena.body_start),('decoder corruption',arena.entries['scan'][0]),
                     ('retained corruption',REC_POOL_BYTES),('guard corruption',arena.table_size-1)]:
        arena.data[:]=snapshot;bad=bytearray(snapshot);bad[at]^=128
        try:arena.restore(bad)
        except ValueError:negative.append(label)
        else:raise AssertionError(label)
    bad=bytearray(snapshot);size=(arena.layout.bits+7)//8
    bad[:size]=((1<<arena.layout.bits)-1).to_bytes(size,'little')
    try:arena.restore(bad)
    except ValueError:negative.append('noncanonical block')
    else:raise AssertionError('noncanonical block')
    engine=Engine(16);small=plan(16);parity=[]
    for i in range(8):
        seed=derive('official-port-parity',str(i),16)
        expected,c1,_,_=_drive(engine,small,seed,reference=True)
        actual,c2,_,_=_drive(engine,small,seed)
        assert actual==expected and c1==c2,'candidate-order parity'
        if actual is not None:assert actual[0]!=actual[1] and engine.g_scalar(actual[0])==engine.g_scalar(actual[1])
        parity.append(dict(seed=seed,pair=actual,counters=c2))
    pr=prog();defined={INREG(i) for i in range(256)}
    for op,d,a,b in pr.recs:assert {a,b}<=defined;defined.add(d)
    rng=random.Random(55);xs=[rng.getrandbits(256) for _ in range(256)]
    registers=[rng.getrandbits(256) for _ in range(REGISTERS)]
    for i,value in enumerate(pack_lanes(xs,256,pr.pin)):registers[INREG(i)]=value
    pr.fast(registers)
    assert lanes_of([registers[INREG(i)] for i in range(256)],256,pr.pin)==[f_scalar(x)^pr.qint for x in xs]
    result.update(mutants=mutants,negative_controls=negative,whole_attempt_parity=parity,
                  kernel_stream_sha256=hashlib.sha256(_encode_body([({'^':1,'&':2,'|':3,'~':6}[o],d,a,b) for o,d,a,b in pr.recs])).hexdigest())
    return result
```

## Appendix: C emitter (GEN_C)

SHA-256 `7c1a64809a241c47eddca826f1cef45d5622747b02cadfd9bb91686faa3c2b06`.

```c
typedef unsigned char u8;typedef unsigned short u16;typedef unsigned int u32;
#define NMAX 43583
#define NREC 43288
#define RND 40
#define NST 256
#define IR(j)(256+32*(7-((j)>>5))+((j)&31))
#define NODE(s)(((s)>>1)&0x3FFFFu)
#define REG(s)((s)>>19)
#define ZERO 0u
#define ONE 1u
static u8 code[NREC][4];
__attribute__((used))static u8 counters[16384];
static u8 uses[NMAX];
static u32 fb[32],pb[32],W[RND][32],WS[16][32],WCV[16],Wt[32],Wt2[32],V[10][32],ab[32],mj[32],ch[32],S0[32],S1[32],s0[32],s1[32],T1[32],T2[32],KW[32],NA[32],NE[32];
static u32 Y[8][32],X2[32],AM[32],A3[32],cse_k[1024],cse_v[1024],ncse,last_cv;
static struct{u32 op,a,b,node;}recent[8];static u32 rn;
static u32 TB[11][32],FG[32],TT[32],UU[32],SG[32],CNF[32],CNG[32],CNW[32],CEV[32];
static const u32*AW[8];
static const u32 PERM[8]={6,1,7,0,5,4,2,3};
static u32 oid[NST],oix[NST],oreg[NST],onode[NST],mvi[NST],mvs[NST];
static u8 oneg[NST];
static u32 pass,nn,nin,nO,nE,co,calls,err,kk,nmov,n0,n1,n2,ahi;
static struct{u32 ninst,nreg,nodes,calls,moves,err,xors,ands,ors,sz_code,sz_counters,sz_uses,sz_state,sz_choices,sz_constants;u8 q[32];}info;
static const u32 IV[8]={0x6A09E667u,0xBB67AE85u,0x3C6EF372u,0xA54FF53Au,0x510E527Fu,0x9B05688Cu,0x1F83D9ABu,0x5BE0CD19u};
static const u32 K[RND]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,
0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,
0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u};
#define TAU7 0x2768954du
static const u32 PW[8]={0x96e91339u,0xa53ce266u,0x37ce2721u,0x546c92f5u,0x2a1db72bu,0x0c0e6f71u,0x86fe5156u,0xac627fc2u};
static const u8 AH[58]={0};
static const u32 UCD[96]={0,0,751085856u,849970208u,44728352u,0,145391648u,0,682262560u,950683168u,313163808u,0,581534752u,1019521312u,783304258u,984630850u,145326112u,0,750823712u,849969184u,581600288u,1020045600u,617178240u,1037068613u,80307328u,0,751610144u,850035744u,581533728u,1019259168u,682197024u,950625824u,44728352u,0,682247712u,950698016u,716195394u,1051739714u,751085856u,849970208u,581534752u,1019521312u,0,0,413827104u,0,313163808u,0,581600288u,1020045600u,348742784u,0,682190368u,950632480u,750823712u,849969184u,581533728u,1019259168u,413761568u,0,768633157u,885613696u,751610144u,850035744u,0,644523616u,107652448u,64006688u,600877600u,178946080u,715752480u,716195394u,64006432u,683714848u,715818016u,600877412u,64006500u,684501280u,644457856u,600877344u,178946080u,600877600u,716195394u,683976992u,644523616u,0,64006688u,107652448u,715818016u,64006500u,600877344u,644457856u,715751456u,64006432u,634226721u,684501280u};
static void emit(u32 op,u32 d,u32 a,u32 b){
if(kk>=NREC){err=5;return;}
if(op!='^'&&op!='&'&&op!='|'&&op!='~'){err=17;return;}
u8*r=code[kk++];u32 opc=op=='^'?0u:op=='&'?1u:op=='|'?2u:3u,w=opc|(d<<2)|(a<<12)|(b<<22);
r[0]=(u8)w;r[1]=(u8)(w>>8);r[2]=(u8)(w>>16);r[3]=(u8)(w>>24);
if(op=='^'||op=='~')n0++;else if(op=='&')n1++;else n2++;
}
static int isfree(u32 r){return (fb[r>>5]>>(r&31))&1;}
static void release(u32 r){fb[r>>5]|=1u<<(r&31);}
static int okp(u32 r,int sh,u32 id){u32 w=r>>5,in_pb=(pb[w]>>(r&31))&1u;return sh?(in_pb&&w!=10u&&(w!=14u||id+900u<oid[0])):!in_pb;}
#define PICK(c) for(int i=0;i<32;i++){u32 w=hi?31u-(u32)i:(u32)i,m=(c);if(m){r=32u*w+(hi?31u-(u32)__builtin_clz(m):(u32)__builtin_ctz(m));goto ok;}}
static u32 take(int prefer,int sh,u32 id,int hi){
u32 r=0;
if(prefer>=0&&isfree((u32)prefer)){r=(u32)prefer;goto ok;}
if(sh){PICK((w>=8u&&w<16u&&w!=10u&&(w!=14u||id+900u<oid[0]))?(fb[w]&pb[w]):0u)}
else{PICK(fb[w]&~pb[w])}
PICK((w>>2)!=3u?fb[w]:0u)
PICK((w<13u||w>=16u)?fb[w]:0u)
PICK((w>>1)!=7u?fb[w]:0u)
PICK(w!=14u?fb[w]:0u)
PICK(fb[w])
err=8;return 0;
ok:fb[r>>5]&=~(1u<<(r&31));return r;
}
static u32 tgt(u32 i){return 256+i;}
static u32 mk(u32 op,u32 x,u32 y){
calls++;
if(NODE(x)>NODE(y)){u32 t=x;x=y;y=t;}
u32 a=NODE(x),b=NODE(y),ck=0,cs=0;
if(b<=nin){
ck=(op+1)|(a<<2)|(b<<11);
for(cs=(ck*2654435761u)>>22;cse_k[cs];cs=(cs+1)&1023u)if(cse_k[cs]==ck)return cse_v[cs];
if(++ncse>900){err=10;return 0;}
}else{
for(u32 d=0;d<(rn<8?rn:8);d++){u32 p=(rn-1-d)&7u;if(recent[p].op==op&&recent[p].a==a&&recent[p].b==b)return recent[p].node;}
}
u32 id=nn++;
if(id>=NMAX){err=1;return 0;}
if(pass==0){
if(uses[a]==255||uses[b]==255){err=6;return 0;}
uses[a]++;uses[b]++;
u32 ret=id<<1;
if(ck){cse_k[cs]=ck;cse_v[cs]=ret;}
recent[rn&7u]=(typeof(recent[0])){op,a,b,ret};rn++;
return ret;
}
u32 rx=REG(x),ry=REG(y);
int want=-1,dst=-1;
u32 dx=--uses[a]==0,dy=--uses[b]==0;
if(co<nE&&oid[co]==id)want=(int)tgt(oix[co]);
int sh=(uses[id]<=2&&id+900u<oid[32]&&want<0),hi=0;
if(want>=0){
if(isfree((u32)want))dst=(int)take(want,0,0,0);
else{if(dx&&rx==(u32)want)dst=want;if(dy&&ry==(u32)want)dst=want;}
}
if(dst<0){int ox=dx&&(okp(rx,sh,id)||rx==(u32)want),oy=dy&&(okp(ry,sh,id)||ry==(u32)want);if(ox&&oy&&hi&&ry>rx)dst=(int)ry;else if(ox)dst=(int)rx;else if(oy)dst=(int)ry;}
if(dx&&rx!=(u32)dst)release(rx);
if(dy&&ry!=(u32)dst)release(ry);
if(dst<0)dst=(int)take(-1,sh,id,hi);
if(dst==want)pb[dst>>5]&=~(1u<<(dst&31));
emit(op==0?'^':op==1?'&':op==2?'|':'~',(u32)dst,rx,ry);
while(co<nE&&oid[co]==id)oreg[oix[co++]]=dst;
if(uses[id]==0){err=9;release((u32)dst);}
u32 ret=(id<<1)|((u32)dst<<19);
if(ck){cse_k[cs]=ck;cse_v[cs]=ret;}
recent[rn&7u]=(typeof(recent[0])){op,a,b,ret};rn++;
return ret;
}
static int gate_of(u32 s,u32*out){
for(u32 d=0;d<(rn<8?rn:8);d++){u32 p=(rn-1-d)&7u;if(NODE(recent[p].node)==NODE(s)){out[0]=recent[p].op;out[1]=recent[p].a<<1;out[2]=recent[p].b<<1;return 1;}}
return 0;
}
static u32 XOR(u32 x,u32 y){
calls++;
if(!NODE(x))return y^(x&1);
if(!NODE(y))return x^(y&1);
if(NODE(x)==NODE(y))return (x^y)&1;
u32 gx[3],gy[3],inv=(x^y)&1u;
int hx=gate_of(x,gx),hy=gate_of(y,gy);
if(hx&&gx[0]==0&&(NODE(gx[1])==NODE(y)||NODE(gx[2])==NODE(y))){u32 r=NODE(gx[1])==NODE(y)?gx[2]:gx[1];return (r&~1u)|inv;}
if(hy&&gy[0]==0&&(NODE(gy[1])==NODE(x)||NODE(gy[2])==NODE(x))){u32 r=NODE(gy[1])==NODE(x)?gy[2]:gy[1];return (r&~1u)|inv;}
if(hx&&hy&&gx[0]==0&&gy[0]==0){
u32 c=0,l=0,r=0;
if(NODE(gx[1])==NODE(gy[1])){c=gx[1];l=gx[2];r=gy[2];}
else if(NODE(gx[1])==NODE(gy[2])){c=gx[1];l=gx[2];r=gy[1];}
else if(NODE(gx[2])==NODE(gy[1])){c=gx[2];l=gx[1];r=gy[2];}
else if(NODE(gx[2])==NODE(gy[2])){c=gx[2];l=gx[1];r=gy[1];}
if(c){u32 z=XOR(l&~1u,r&~1u);return (z&~1u)|((z^inv)&1u);}
}
return mk(0,x,y)^((x^y)&1);
}
static int mk_exists(u32 op,u32 x,u32 y){
if(NODE(x)>NODE(y)){u32 t=x;x=y;y=t;}
u32 a=NODE(x),b=NODE(y);
if(b<=nin){u32 ck=(op+1)|(a<<2)|(b<<11);for(u32 cs=(ck*2654435761u)>>22;cse_k[cs];cs=(cs+1)&1023u)if(cse_k[cs]==ck)return 1;return 0;}
for(u32 d=0;d<(rn<8?rn:8);d++){u32 p=(rn-1-d)&7u;if(recent[p].op==op&&recent[p].a==a&&recent[p].b==b)return 1;}
return 0;
}
static int xor_plain(u32 x,u32 y){
if(!NODE(x)||!NODE(y)||NODE(x)==NODE(y))return 0;
u32 gx[3],gy[3];int hx=gate_of(x,gx),hy=gate_of(y,gy);
if(hx&&gx[0]==0&&(NODE(gx[1])==NODE(y)||NODE(gx[2])==NODE(y)))return 0;
if(hy&&gy[0]==0&&(NODE(gy[1])==NODE(x)||NODE(gy[2])==NODE(x)))return 0;
if(hx&&hy&&gx[0]==0&&gy[0]==0&&(NODE(gx[1])==NODE(gy[1])||NODE(gx[1])==NODE(gy[2])||NODE(gx[2])==NODE(gy[1])||NODE(gx[2])==NODE(gy[2])))return 0;
return !mk_exists(0,x,y);
}
static u32 AND(u32 x,u32 y){
calls++;
if(!NODE(x))return (x&1)==0?ZERO:y;
if(!NODE(y))return (y&1)==0?ZERO:x;
if(NODE(x)==NODE(y))return x==y?x:ZERO;
if(!(x&1)&&!(y&1))return mk(1,x,y);
if((x&1)&&(y&1))return mk(2,x,y)|1;
u32 p=(x&1)==0?x:y,q=(x&1)==0?y:x;
return XOR(p,mk(1,p,q));
}
static void fa(u32 a,u32 b,u32 c,u32*sum,u32*carry){
u32 ops[3]={a,b,c},vs[3],nv=0,k=0,nc=0,cs3[3]={0,0,0};
for(int i=0;i<3;i++){
if(!NODE(ops[i])){cs3[nc++]=ops[i]&1;k^=ops[i]&1;}else vs[nv++]=ops[i];
}
if(nv==3){
u32 p=0,x=0,y=0;
for(int pi=0;pi<3;pi++){
u32 o0=vs[pi==0?1:0],o1=vs[pi==2?1:2];
if((o0&1)==(o1&1)){p=vs[pi];x=o0;y=o1;break;}
}
u32 u=XOR(x,p);
u32 s=XOR(u,y);
u32 w=XOR(y,p);
u32 an=AND(u,w);
*sum=s;*carry=XOR(an,p);return;
}
if(nv==2){
u32 x=vs[0],y=vs[1];
u32 t=XOR(x,y);
u32 s=t^k;
if((x&1)==(y&1)){
if(k==0){*sum=s;*carry=AND(x,y);return;}
*sum=s;*carry=AND(x^1,y^1)^1;return;
}
u32 nt=t^1;
u32 xx=(x&1)==(nt&1)?x:y,xt=(x&1)==(t&1)?x:y;
if(k==0){*sum=s;*carry=AND(xx,nt);return;}
*sum=s;*carry=AND(xt^1,t^1)^1;return;
}
if(nv==1){
u32 x=vs[0],k1=cs3[0],k2=cs3[1];
*sum=x^k;*carry=(k1==1&&k2==1)?ONE:(k1==0&&k2==0)?ZERO:x;return;
}
u32 kk3=cs3[0]+cs3[1]+cs3[2];
*sum=(kk3 % 2==0)?ZERO:ONE;*carry=kk3>=2?ONE:ZERO;
}
static void constw(u32*w,u32 val){for(int i=0;i<32;i++)w[i]=(val>>i)&1u;}
static void addc(const u32*A,const u32*B,u32*out,u32 c){
for(int i=0;i<32;i++){
if(i==31)out[i]=XOR(XOR(A[i],B[i]),c);
else{u32 si;fa(A[i],B[i],c,&si,&c);out[i]=si;}
}
}
static void add(const u32*A,const u32*B,u32*out){addc(A,B,out,ZERO);}
static u32 tz(u32 v){return v?(u32)__builtin_ctz(v):32u;}
static u32 OR(u32 x,u32 y){return AND(x^1,y^1)^1;}
static void colr(const u32*t,u32 u,u32 U,int oU,int rev,u32*r){u32 o[3]={t[0],t[1],t[2]},pt=(U^u)&1u;int tm=1;
if((t[0]&1u)==(t[1]&1u)&&(t[1]&1u)==(t[2]&1u))tm=((t[0]&1u)==pt)?1:2;else for(int zi=0;zi<3;zi++){int z=rev?2-zi:zi;if((t[z]&1u)==pt){u32 a=t[z==0],b=t[2-(z==2)],up=(u&1u)^1u;
o[0]=(a&1u)==up?b:a;o[1]=(a&1u)==up?a:(b&1u)==up?b:t[z];o[2]=(a&1u)==up||(b&1u)==up?t[z]:b;tm=(a&1u)!=up&&(b&1u)!=up;break;}}u32 x=o[0],y=o[1],z=o[2];
if(tm==1){u32 w=XOR(y,U),n8=XOR(z,w);r[0]=XOR(x,n8);u32 n6=OR(U,XOR(y,u));r[1]=oU?0:XOR(n6,w);r[2]=XOR(n6,AND(n8,XOR(x,w)));return;}
if(tm==2){u32 w5=XOR(x,y),w6=XOR(z,w5);r[0]=XOR(U,w6);u32 w9=XOR(u,w6),w10=OR(U,w9^1u),w11=OR(w5,XOR(x,z));r[1]=oU?0:XOR(w6,w10^1u);r[2]=XOR(w10,w11^1u);return;}
u32 n5=XOR(z,U),n9=XOR(x,n5);r[0]=XOR(y,n9);
u32 n6=XOR(x,y),n8=OR(U,XOR(z,u)),n11=AND(n6^1,n9);r[1]=oU?0:XOR(n5,n11);r[2]=XOR(n8,n11);
}
static void col(const u32*t,u32 u,u32 U,int oU,u32*r){colr(t,u,U,oU,0,r);}
static u32 sigb(const u32*A,int j,int r1,int r2,int r3,int sh){u32 t=XOR(A[(j+r1)&31],A[(j+r2)&31]);return XOR(t,sh?(j+r3<32?A[j+r3]:ZERO):A[(j+r3)&31]);}
static u32 opb(const u32*P,int m,int j){
if(!m)return P[j];
if(m==1)return sigb(P,j,6,11,25,0);
if(m==2)return sigb(P,j,2,13,22,0);
if(m==3)return sigb(P,j,7,18,3,1);
if(m==4)return sigb(P,j,17,19,10,1);
ab[j]=XOR(V[0][j],V[1][j]);
if(V[2][j]==ZERO)return AND(V[0][j],V[1][j]);
if(NODE(ab[j])&&NODE(V[8][j])&&NODE(ab[j])!=NODE(V[8][j])&&(ab[j]&1)!=(V[8][j]&1))return XOR(AND(ab[j]^1,V[8][j]),V[2][j]);
return XOR(AND(ab[j],V[8][j]),V[1][j]);
}
static void add3m(const u32*A,int mA,const u32*B,int mB,const u32*C,int mC,u32*out,u32 cin,const u32*d0,const u32*h0,const u32*u0){
u32 A0=opb(A,mA,0),B0=opb(B,mB,0),C0=opb(C,mC,0),u=0,U=0,r[3];if(h0){u32 sw0,w,cm;fa(B0,C0,cin?ONE:ZERO,&sw0,&u);out[0]=XOR(*u0,sw0);w=XOR(*h0,sw0);
if(NODE(*u0)&&NODE(w)&&NODE(*u0)!=NODE(w)&&((*u0)&1u)!=(w&1u))cm=XOR(AND((*u0)^1u,w),sw0);else cm=XOR(AND(*u0,w),*h0);U=XOR(u,cm);}else if(cin==0){
fa(A0,B0,C0,&out[0],&U);if(d0){fa(out[0],*d0,ZERO,&out[0],&u);U=XOR(U,u);}}
else if(cin==2){fa(A0,B0,C0,&out[0],&U);u=ONE;U^=1u;}
else{
u32 ops[3]={A0,B0,C0},p=0,x=0,y=0;
for(int pi=0;pi<3;pi++){
u32 o0=ops[pi==0?1:0],o1=ops[pi==2?1:2];
if((o0&1u)==(o1&1u)){p=ops[pi];x=o0;y=o1;break;}
}
u32 u0_=XOR(x,p);out[0]=XOR(u0_,y^1u);u=p;U=OR(u0_,XOR(y,p));
}
for(int i=1;i<31;i++){u32 ai=opb(A,mA,i),bi=opb(B,mB,i),ci=opb(C,mC,i),t[3]={ai,bi,ci};col(t,u,U,i==30,r);out[i]=r[0];u=r[1];U=r[2];}
u32 a31=opb(A,mA,31),b31=opb(B,mB,31),ab31=XOR(a31,b31),c31=opb(C,mC,31);
out[31]=XOR(XOR(ab31,c31),U);
}
static void add3x(const u32*A,const u32*B,const u32*C,u32*out,u32 cin,const u32*d0,const u32*h0,const u32*u0){add3m(A,0,B,0,C,0,out,cin,d0,h0,u0);}
static void add3(const u32*A,const u32*B,const u32*C,u32*out,u32 cin){add3m(A,0,B,0,C,0,out,cin,0,0,0);}
static void add2cm(const u32*A,int mA,const u32*B,int mB,u32*out,u32 cv){
u32 cin=tz(cv-1u)>tz(cv)?1u:0u,cv2=cv-cin;
if(!cv2){u32 c=cin?ONE:ZERO;for(int i=0;i<32;i++){u32 ai=opb(A,mA,i),bi=opb(B,mB,i);if(i==31)out[i]=XOR(XOR(ai,bi),c);else{u32 si;fa(ai,bi,c,&si,&c);out[i]=si;}}return;}
u32 k=tz(cv2),s[32],C[32],r[3],c=cin?ONE:ZERO;
for(u32 i=0;i<k;i++){u32 ai=opb(A,mA,(int)i),bi=opb(B,mB,(int)i);fa(ai,bi,c,&s[i],&c);}
if(k==31u){u32 a31=opb(A,mA,31),b31=opb(B,mB,31);s[31]=XOR(XOR(a31,b31),c^1u);for(int i=0;i<32;i++)out[i]=s[i];return;}
u32 Ak=opb(A,mA,(int)k),Bk=opb(B,mB,(int)k),ops[3]={Ak,Bk,c},p=0,x=0,y=0;
for(int pi=0;pi<3;pi++){u32 o0=ops[pi==0?1:0],o1=ops[pi==2?1:2];if((o0&1u)==(o1&1u)){p=ops[pi];x=o0;y=o1;break;}}
u32 u0=XOR(x,p);s[k]=XOR(u0,y^1u);u32 u=p,U=OR(u0,XOR(y,p));constw(C,cv2);
for(u32 i=k+1u;i<31u;i++){u32 ai=opb(A,mA,(int)i),bi=opb(B,mB,(int)i),t[3]={C[i],ai,bi};colr(t,u,U,i==30u,1,r);s[i]=r[0];u=r[1];U=r[2];}
u32 a31=opb(A,mA,31),b31=opb(B,mB,31),ab31=XOR(a31,b31);
s[31]=XOR(XOR(ab31,C[31]),U);
for(int i=0;i<32;i++)out[i]=s[i];
}
static void add2c(const u32*A,const u32*B,u32*out,u32 cv){add2cm(A,0,B,0,out,cv);}
static void addm_fb(u32*out,const u32*const*ws,int n,int force_bb){
u32 cv=0,bb=0,used_b=0;int nv=0;
for(int k=0;k<n;k++){
int c=1;
for(int i=0;i<32;i++)if(NODE(ws[k][i])){c=0;break;}
if(c){u32 v=0;for(int i=0;i<32;i++)v|=(ws[k][i]&1u)<<i;cv+=v;}
else AW[nv++]=ws[k];
}
if(!nv){constw(out,cv);last_cv=0;return;}
u32 cid=ahi;if(ahi>=sizeof AH){err=18;return;}ahi++;
if(nv==2&&cv&&force_bb<0){
{add2c(AW[0],AW[1],out,cv);last_cv=0;for(int i=0;i<32;i++)X2[i]=out[i];return;}
}
if(force_bb>=0)bb=(u32)force_bb;
else if(cv)for(u32 k=1;k<(u32)nv;k++)if(tz(cv-k)>tz(cv-bb))bb=k;
if(nv==4&&!bb){add3x(AW[0],AW[1],AW[3],AM,0,&AW[2][0],0,0);for(int i=0;i<32;i++)KW[i]=i?AW[2][i]:ZERO;add(AM,KW,out);last_cv=0;for(int i=0;i<32;i++)X2[i]=out[i];return;}
while(nv>2){
u32 c3=bb-used_b;if(c3>2u)c3=2u;
used_b+=c3;
add3(AW[0],AW[1],AW[2],A3,c3);AW[0]=A3;
for(int k=1;k<nv-2;k++)AW[k]=AW[k+2];
nv-=2;
}
for(int i=0;i<32;i++)AM[i]=AW[0][i];
for(int k=1;k<nv;k++){
u32 c1=used_b<bb?1u:0u;used_b+=c1;
addc(AM,AW[k],AM,c1?ONE:ZERO);
}
cv-=used_b;last_cv=cv;
for(int i=0;i<32;i++)X2[i]=AM[i];
if(cv){constw(KW,cv);add(AM,KW,AM);}
for(int i=0;i<32;i++)out[i]=AM[i];
}
static void addm(u32*out,const u32*const*ws,int n){addm_fb(out,ws,n,-1);}
static void sigma(u32*out,const u32*A,int r1,int r2,int r3,int shift){
for(int j=0;j<32;j++){
u32 t=XOR(A[(j+r1)&31],A[(j+r2)&31]);
u32 z=shift?(j+r3<32?A[j+r3]:ZERO):A[(j+r3)&31];
out[j]=XOR(t,z);
}
}
static u32 inp(u32 j){return ((1+j)<<1)|(IR(j)<<19);}
static void outp(u32 i,u32 s){if(pass==0){onode[i]=NODE(s);oneg[i]=(u8)(s&1);}}
static void addu(const u32*A,const u32*u,u32 c1,const u32*ch1,u32*out){u32 c=ZERO;out[0]=ZERO;if(ch1)fa(A[1],*ch1,c1?ONE:ZERO,&out[1],&c);
else{out[1]=u[1]^c1;c=c1?OR(A[1],u[1]):AND(A[1],u[1]^1u);}for(int i=2;i<31;i++){out[i]=XOR(u[i],c);u32 w=XOR(A[i],c);
if(NODE(u[i])&&NODE(w)&&NODE(u[i])!=NODE(w)&&(u[i]&1)!=(w&1))c=XOR(AND(u[i]^1,w),c);else c=XOR(AND(u[i],w),A[i]);}out[31]=XOR(u[31],c);}
static void col_uc(u32 h_w,u32 u_in,u32 ucs,u32 Ucs,u32 cb,u32 ch,int oU,u32*s_out,u32*u_out,u32*U_out){
u32 idx=(cb<<4)|(h_w&1u)|((u_in&1u)<<1)|((ucs&1u)<<2)|((Ucs&1u)<<3);
u32 code=oU?UCD[64u+idx]:UCD[2u*idx+ch];
if(!code){
u32 w6=u_in^cb,s=XOR(Ucs,w6),w9=XOR(ucs,w6),w10=OR(Ucs,w9^1u),w11=OR(u_in,h_w^cb);
*s_out=s;*u_out=oU?ZERO:XOR(w6,w10^1u);*U_out=XOR(w10,w11^1u);return;
}
u32 s_raw=mk(0,u_in,Ucs),is_w0=oU&&((code>>26)&1u),raws[9];
if(is_w0){raws[0]=h_w&~1u;raws[1]=u_in&~1u;raws[2]=ucs&~1u;raws[3]=Ucs&~1u;raws[4]=s_raw;}
else{raws[0]=u_in&~1u;raws[1]=ucs&~1u;raws[2]=Ucs&~1u;raws[3]=s_raw;raws[4]=mk((u_in&1u)?1u:2u,h_w,u_in);}
for(int q=0;q<3;q++){u32 c=(code>>(8*q))&255u;raws[5+q]=mk(c&3u,raws[(c>>2)&7u],raws[c>>5]);}
u32 a3=(code>>24)&3u,U_raw=a3<3u?mk(0,raws[4u+a3],raws[7]):raws[7];
*s_out=s_raw|((u_in^Ucs^cb)&1u);
*u_out=oU?ZERO:(raws[4u+((code>>26)&3u)]|((code>>28)&1u));
*U_out=U_raw|((code>>29)&1u);
}
static u32 adduc(const u32*A,const u32*u,u32 cv,u32 c1,const u32*ch1,u32*out){
if(!cv){addu(A,u,c1,ch1,out);return 0;}
u32 k=tz(cv);if(k<=1u||k>=31u){addu(A,u,c1,ch1,out);return cv;}
u32 dp_c[31][2][2],dp_ch[31][2][2],cb30=(cv>>30)&1u;
for(u32 pu=0;pu<2;pu++)for(u32 pU=0;pU<2;pU++){
u32 code=UCD[64u+((cb30<<4)|(A[30]&1u)|((u[30]&1u)<<1)|(pu<<2)|(pU<<3))];
dp_c[30][pu][pU]=code?(5u+((code>>27)&1u)):6u;dp_ch[30][pu][pU]=0;
}
for(int i=29;i>(int)k;i--){
u32 cb=(cv>>i)&1u;
for(u32 pu=0;pu<2;pu++)for(u32 pU=0;pU<2;pU++){
u32 idx=(cb<<4)|(A[i]&1u)|((u[i]&1u)<<1)|(pu<<2)|(pU<<3);
if(!UCD[2u*idx]){dp_c[i][pu][pU]=7u+dp_c[i+1][cb][0];dp_ch[i][pu][pU]=0;}
else{
u32 bc=999u,bch=0;
for(u32 ch=0;ch<2;ch++){u32 code=UCD[2u*idx+ch];if(code){u32 tc=6u+dp_c[i+1][(code>>28)&1u][(code>>29)&1u];if(tc<bc){bc=tc;bch=ch;}}}
dp_c[i][pu][pU]=bc;dp_ch[i][pu][pU]=bch;
}}}
u32 c=ZERO;out[0]=ZERO;
if(ch1)fa(A[1],*ch1,c1?ONE:ZERO,&out[1],&c);
else{out[1]=u[1]^c1;c=c1?OR(A[1],u[1]):AND(A[1],u[1]^1u);}
for(u32 i=2;i<k;i++){out[i]=XOR(u[i],c);u32 w=XOR(A[i],c);
if(NODE(u[i])&&NODE(w)&&NODE(u[i])!=NODE(w)&&((u[i]^w)&1u))c=XOR(AND(u[i]^1u,w),c);else c=XOR(AND(u[i],w),A[i]);}
u32 pw=(A[k]^c)&1u,cck=((u[k]&1u)==pw)?3u:4u,pUk=((u[k]&1u)==0&&pw==0)?0u:1u;
u32 d0=dp_c[k+1][A[k]&1u][pUk],d1=dp_c[k+1][c&1u][pUk],cmk=cck+(k==30u?1u:((d0<d1?d0:d1)+1u));
u32 base=6u*(31u-k),pcu=c&1u,pcc=0,bm=cmk<base?k:31u,bc=cmk<base?cmk:base;
for(u32 i=k;i<30u;i++){
u32 pti=(u[i]&1u)^pcu,pwi=(A[i]&1u)^pcu;
u32 pcun=((u[i]&1u)!=pwi)?(pwi^pcu):((u[i]^A[i])&1u);
u32 cb=(cv>>i)&1u,pccn=(i==k)?pti:(pti==pcc?pti:cb);
pcu=pcun;pcc=pccn;
u32 m=i+1u,pUm=pcu^pcc,m0=dp_c[m][pcu][pUm],m1=dp_c[m][pcc][pUm],cm=6u*(m-k)+(m0<m1?m0:m1);
if(cm<bc){bc=cm;bm=m;}
}
if(bm==31u){
for(u32 i=k;i<31u;i++){out[i]=XOR(u[i],c);u32 w=XOR(A[i],c);
if(NODE(u[i])&&NODE(w)&&NODE(u[i])!=NODE(w)&&((u[i]^w)&1u))c=XOR(AND(u[i]^1u,w),c);else c=XOR(AND(u[i],w),A[i]);}
out[31]=XOR(u[31],c);return cv;
}
u32 ucs=0,Ucs=0,sc=0;
if(bm==k){
u32 s0=XOR(u[k],c);out[k]=s0^1u;
if(NODE(u[k])>nin&&NODE(A[k])>nin&&NODE(c)>nin&&NODE(u[k])!=NODE(A[k])&&NODE(u[k])!=NODE(c)&&NODE(A[k])!=NODE(c)&&(u[k]&1u)==1u&&((A[k]^c)&1u)==0u&&xor_plain(A[k],c)){u32 t2=mk(0,A[k],s0);Ucs=mk(1,u[k],t2)^1u;}
else Ucs=OR(u[k],XOR(A[k],c));
if(k<30u)ucs=(dp_c[k+1][A[k]&1u][Ucs&1u]<=dp_c[k+1][c&1u][Ucs&1u])?A[k]:c;
sc=k+1u;
}else{
u32 cu=c,cc=ZERO,cw[32];constw(cw,cv);
for(u32 i=k;i<bm;i++){
u32 ti=XOR(u[i],cu),w=XOR(A[i],cu);
if(NODE(u[i])&&NODE(w)&&NODE(u[i])!=NODE(w)&&((u[i]^w)&1u))cu=XOR(AND(u[i]^1u,w),cu);else cu=XOR(AND(u[i],w),A[i]);
fa(ti,cw[i],cc,&out[i],&cc);
}
Ucs=XOR(cu,cc);ucs=(dp_c[bm][cu&1u][Ucs&1u]<=dp_c[bm][cc&1u][Ucs&1u])?cu:cc;sc=bm;
}
for(u32 i=sc;i<31u;i++){
u32 cb=(cv>>i)&1u,ch=(i==30u)?0u:dp_ch[i][ucs&1u][Ucs&1u],nu,nU;
col_uc(A[i],u[i],ucs,Ucs,cb,ch,i==30u,&out[i],&nu,&nU);ucs=nu;Ucs=nU;
}
out[31]=XOR(u[31],Ucs)^((cv>>31)&1u);
return 0;
}
static u32 t1hg(u32*o,const u32*e,const u32*f,const u32*g,const u32*h,const u32*hg,const u32*w0,const u32*w1,const u32*w_sp,u32 sp_cv,int has_d){
for(int j=0;j<32;j++){CEV[j]=e[j];CNW[j]=0;if(j!=1&&NODE(e[j])>256u&&NODE(f[j])&&NODE(g[j])&&((e[j]^f[j]^g[j])&1u)){
if(CNF[j])FG[j]=XOR(CNF[j]^((f[j]&1u)^1u),g[j]);else if(CNG[j])FG[j]=XOR(f[j],CNG[j]^((g[j]&1u)^1u));
else{FG[j]=XOR(f[j],g[j]);CNW[j]=mk(3,e[j],e[j]);CEV[j]=CNW[j]^((e[j]&1u)^1u);}}else FG[j]=XOR(f[j],g[j]);}
for(int j=0;j<32;j++){CNG[j]=CNF[j];CNF[j]=CNW[j];}u32 has_h=0,ch1=0,has_ch1=0;for(int j=0;j<32;j++)if(NODE(h[j]))has_h=1;
if(has_h&&NODE(e[1])&&NODE(FG[1])&&(e[1]&1u)!=(FG[1]&1u)){ch1=XOR(f[1],AND(e[1]^1u,FG[1]));has_ch1=1;}
for(int j=0;j<32;j++)UU[j]=(j==1&&has_ch1)?0:XOR(hg[j],AND(CEV[j],FG[j]));
const u32*wd[2]={w0,w1},*vs1=0;u32 cv=0,nvar=1;for(int k=0;k<2;k++)if(wd[k]){int c=1;for(int i=0;i<32;i++)if(NODE(wd[k][i])){c=0;break;}
if(c){u32 v=0;for(int i=0;i<32;i++)v|=(wd[k][i]&1u)<<i;cv+=v;}else{vs1=wd[k];nvar++;}}if(has_h&&nvar==2){const u32*p_ch1=has_ch1?&ch1:0;
if(!cv){addu(h,UU,0,p_ch1,T2);add3m(T2,0,e,1,vs1,0,o,0,0,&h[0],&UU[0]);return 0;}u32 pref1=(NODE(h[1])&&NODE(UU[1])&&(h[1]&1u)==(UU[1]&1u))?1u:0u;
u32 b_sc=0,b_tot=~0u,b_d=~0u,b_c0=0,b_c1=0,b_cv=cv;const u32*b_w=vs1;for(int cand=0;cand<(w_sp?2:1);cand++){
const u32*wc=cand?w_sp:vs1;u32 cvc=cand?(cv+sp_cv):cv;for(u32 c0=0;c0<2;c0++)for(u32 c1=0;c1<2;c1++)for(u32 d_=0;d_<=(has_d?1u:0u);d_++){
u32 tot=c0+2u*c1+d_,b1=(has_ch1||c1==pref1)?1u:0u,sc=2u*tz(cvc-tot)+b1;if(b_tot==~0u||sc>b_sc||(sc==b_sc&&(tot<b_tot||(tot==b_tot&&d_<b_d)))){
b_sc=sc;b_tot=tot;b_d=d_;b_c0=c0;b_c1=c1;b_w=wc;b_cv=cvc;}}}u32 cv2=b_cv-b_c0-2u*b_c1-b_d,rem=adduc(h,UU,cv2,b_c1,p_ch1,T2);add3m(T2,0,e,1,b_w,0,o,b_c0,0,&h[0],&UU[0]);
if(rem){constw(KW,rem);add(o,KW,o);}return b_d;}sigma(SG,e,6,11,25,0);const u32*ws[4]={UU,SG,w0,w1};addm(o,ws,w1?4:3);return 0;
}
static void rnd(const u32*w0,const u32*w1,const u32*w_sp,u32 sp_cv){
int has_d=0,c_bb=1;
for(int j=0;j<32;j++){if(NODE(V[3][j]))has_d=1;if(NODE(V[1][j]))c_bb=0;}
u32 delta=t1hg(T1,V[4],V[5],V[6],V[7],V[9],w0,w1,w_sp,sp_cv,has_d);
for(int j=0;j<32;j++)ch[j]=FG[j];
addc(V[3],T1,NE,delta?ONE:ZERO);
if(c_bb){
sigma(S0,V[0],2,13,22,0);
for(int j=0;j<32;j++){
ab[j]=XOR(V[0][j],V[1][j]);
if(V[2][j]==ZERO)mj[j]=AND(V[0][j],V[1][j]);
else if(NODE(ab[j])&&NODE(V[8][j])&&NODE(ab[j])!=NODE(V[8][j])&&(ab[j]&1)!=(V[8][j]&1))mj[j]=XOR(AND(ab[j]^1,V[8][j]),V[2][j]);
else mj[j]=XOR(AND(ab[j],V[8][j]),V[1][j]);
}
if(delta)add3(T1,S0,mj,NA,delta);
else{const u32*ws[3]={T1,S0,mj};addm(NA,ws,3);}
}else{if(!delta)ahi++;add3m(T1,0,V[0],2,0,5,NA,delta,0,0,0);}
for(int j=0;j<32;j++){
V[3][j]=V[2][j];V[2][j]=V[1][j];V[1][j]=V[0][j];V[0][j]=NA[j];
V[7][j]=V[6][j];V[6][j]=V[5][j];V[5][j]=V[4][j];V[4][j]=NE[j];V[8][j]=ab[j];V[9][j]=ch[j];
}
}
static void ch3(u32*out,const u32*c0,const u32*c1,const u32*c2,const u32*B,const u32*e,const u32*f,const u32*g,u32 kv){const u32*cs[3]={c0,c1,c2};
u32 R1[32],R2[32],s[32],u=ONE,U=0,r[3];for(int j=0;j<32;j++){UU[j]=FG[j];FG[j]=XOR(f[j],g[j]);}for(int i=0;i<32;i++){
int sm=!(NODE(e[i])&&NODE(FG[i])&&((e[i]^FG[i])&1u)),oU=(i==30),ok=((i==0||i==31)&&sm),b1=0,b2=0;
u32 cp=sm?((g[i]&1u)^(e[i]&FG[i]&1u)):((f[i]^e[i]^1u)&1u),z=cs[0][i],x=B[i],pt=(U^u)&1u,pw5=(x&1u)^cp;R1[i]=cs[1][i];R2[i]=cs[2][i];
if(sm&&i>0&&i<31)for(int k=0;k<3;k++){u32 w=cs[k][i],wb=w&1u,pw6=wb^pw5;int ca=i>0&&(wb==cp||wb==(x&1u))&&(pw6!=pt||pw6!=(u&1u)),cb=i>0&&wb==pt&&cp!=(u&1u);
if(ca||cb||(u==ONE&&wb==(U&1u)&&pw5==(U&1u)&&(x&1u)!=pw5)){z=w;R1[i]=cs[k==0][i];R2[i]=cs[2-(k==2)][i];ok=1;b1=ca;b2=cb;break;}}
u32 an=AND(ok||sm?e[i]:(e[i]^1u),FG[i]),w5=XOR(ok?UU[i]:sm?g[i]:f[i],an);if(i==0){if(ok){u32 u0=XOR(z,x);s[0]=XOR(z,w5);U=(((z&1u)==cp)?XOR(AND(u0,w5),x):XOR(AND(u0,w5^1u),z))^1u;}
else{fa(z,x,w5,&s[0],&U);U^=1u;}}else if(i==31){u32 t0=XOR(z,ok?w5:x);s[31]=XOR(ok?t0:XOR(t0,w5),U);}else if(!ok){
u32 t[3]={z,x,w5};col(t,u,U,oU,r);s[i]=r[0];u=r[1];U=r[2];}else if(b1){u32 w6=XOR(z,w5);s[i]=XOR(U,w6);u32 d=(z&1u)==cp?XOR(x,z):XOR(x,w6),w11=OR(w5,d);
if(((z&1u)^pw5)!=pt){u32 w9=XOR(u,w6),w10=OR(U,w9^1u);u=oU?0:XOR(w6,w10^1u);U=XOR(w10,w11^1u);}
else{u32 w9=XOR(u,s[i]),w10=AND(U^1u,w9);u=oU?0:XOR(w6,w11);U=XOR(w10,w11);}}else if(b2){
u32 n5=XOR(z,U),n9=XOR(x,n5);s[i]=XOR(w5,n5);u32 zu=XOR(z,u),n8=OR(U,zu),n11=AND(w5^1u,n9);u=oU?0:XOR(n5,n11);U=XOR(n8,n11);}else{
u32 n5=XOR(z,U),w5U=XOR(w5,U);s[i]=XOR(w5,n5);u32 g1=OR(x^1u,w5),g2=AND(n5,w5U);u=oU?0:XOR(w5,g1^1u);U=XOR(g1,g2);}}constw(Wt,kv);
{const u32*ws[4]={s,R1,R2,Wt};addm(out,ws,4);}}
static void wmsg(int i,u32*o){if(i<8)constw(o,PW[i]);else if(i<10)for(int b=0;b<32;b++)o[b]=Y[i-8][b];
else{constw(KW,0u-K[i]);const u32*ws[2]={Y[i-8],KW};addm(o,ws,2);for(int b=0;b<32;b++)WS[i][b]=X2[b];WCV[i]=last_cv;}}
static void wstep(int i){if(i>=RND-2){add3m(W[i-16],0,W[i-15],3,W[i-7],0,W[i],0,0,0,0);WCV[i&15]=0;return;}
if(i==21){sigma(s0,W[6],7,18,3,1);u32 v=0;for(int b=0;b<32;b++)v|=(s0[b]&1u)<<b;ahi++;add2cm(Y[6],0,W[19],4,W[21],PW[5]+v-K[14]);WCV[5]=0;return;}
if(i>=24&&!AH[ahi]){ahi++;add3m(W[i-16],0,W[i-15],3,W[i-2],4,AM,0,&W[i-7][0],0,0);for(int b=0;b<32;b++)KW[b]=b?W[i-7][b]:ZERO;add(AM,KW,W[i]);WCV[i&15]=0;return;}
if(i==20)constw(Wt,PW[5]);sigma(s0,i==20?Wt:W[i-15],7,18,3,1);sigma(s1,W[i-2],17,19,10,1);
if(i==17||i==22){constw(Wt2,0u-K[i-7]);const u32*ws[5]={W[i-16],s0,Y[i-15],Wt2,s1};addm_fb(W[i],ws,5,-1);}
else{const u32*ws[4]={W[i-16],s0,W[i-7],s1};addm_fb(W[i],ws,4,-1);}for(int b=0;b<32;b++)WS[i&15][b]=X2[b];WCV[i&15]=last_cv;}
static void trace(void){nn=1+nin;ncse=0;ahi=0;rn=0;for(int k=0;k<32;k++)CNF[k]=CNG[k]=0;for(int k=0;k<1024;k++)cse_k[k]=0;for(int k=0;k<16;k++)WCV[k]=0;
for(int k=0;k<8;k++)for(int b=0;b<32;b++)Y[k][b]=inp(32*(7-k)+b)|(k==7?((TAU7>>b)&1u):0u);for(int i=0;i<16;i++)wmsg(i,W[i]);for(int i=0;i<10;i++)for(int j=0;j<32;j++)V[i][j]=ZERO;
for(int j=0;j<32;j++)V[0][j]=V[4][j]=Y[0][j];constw(V[7],0u-K[9]);constw(V[9],0u-K[9]);for(int i=9;i<RND;i++){if(i>=16){if(i!=32){wstep(i);if(i==31)wstep(32);}}if(i<RND-6){
if(i>=10&&i<16)rnd(Y[i-8],0,0,0);else{constw(Wt,K[i]);rnd(Wt,W[i],WCV[i&15]?WS[i&15]:0,WCV[i&15]);}}}
enum{T5,E5,QQ,T4,E4,T3,E3,T2,E2,XX,YY};u32(*B_)[32]=TB;
constw(Wt,K[RND-6]-1u);t1hg(B_[T5],V[4],V[5],V[6],V[7],V[9],Wt,W[RND-6],0,0,0);for(int j=0;j<32;j++)X2[j]=FG[j];addc(V[3],B_[T5],B_[E5],ONE);
for(int j=0;j<32;j++){u32 ab=XOR(V[0][j],V[1][j]);mj[j]=((0x87e59890u>>j)&1u)?OR(ab^1u,V[2][j]):AND(ab,V[2][j]);}addc(B_[T5],mj,B_[QQ],ONE);
constw(Wt,K[RND-5]);t1hg(B_[T4],B_[E5],V[4],V[5],V[6],X2,Wt,W[RND-5],0,0,0);add(V[2],B_[T4],B_[E4]);
sigma(SG,B_[E4],6,11,25,0);ch3(B_[E3],W[RND-4],V[1],SG,V[5],B_[E4],B_[E5],V[4],K[RND-4]-2u);
sigma(SG,B_[E3],6,11,25,0);ch3(B_[E2],W[RND-3],V[0],SG,V[4],B_[E3],B_[E4],B_[E5],K[RND-3]-2u);sigma(s1,W[RND-4],17,19,10,1);
for(int j=0;j<32;j++)TT[j]=((0xc59f7b7du>>j)&1u)?OR(B_[E2][j],B_[E4][j]):AND(B_[E2][j]^1u,B_[E4][j]);
{const u32*ws[4]={W[RND-2],s1,B_[E5],TT};addm(B_[XX],ws,4);}sigma(s1,W[RND-3],17,19,10,1);
{const u32*ws[3]={W[RND-1],s1,B_[E4]};addm(B_[YY],ws,3);}{const u32*bw[8]={B_[E3],B_[E2],V[1],V[0],B_[QQ],B_[T4],B_[XX],B_[YY]};
for(int w=0;w<8;w++)for(int j=0;j<32;j++)outp(32*w+j,bw[PERM[w]][j]);}if(ahi!=58)err=19;}
static void sortent(void){
nE=0;
for(u32 i=0;i<nO;i++)if(onode[i]){
u32 t=nE++;
while(t&&oid[t-1]>onode[i]){oid[t]=oid[t-1];oix[t]=oix[t-1];t--;}
oid[t]=onode[i];oix[t]=i;
}
}
__attribute__((export_name("info_ptr")))u32 info_ptr(void){return (u32)(unsigned long)&info;}
__attribute__((export_name("code_ptr")))u32 code_ptr(void){return (u32)(unsigned long)code;}
__attribute__((export_name("run")))int run(void){
info.sz_code=sizeof code;info.sz_counters=sizeof counters;info.sz_uses=sizeof uses;
info.sz_state=29440;
info.sz_choices=sizeof AH;info.sz_constants=sizeof IV+sizeof K+sizeof PW+sizeof PERM+sizeof UCD;
err=0;calls=0;kk=0;nmov=0;n0=0;n1=0;n2=0;nin=256;nO=256;co=0;
for(u32 i=0;i<32;i++)info.q[i]=0;
for(u32 m=0;m<NMAX;m++)uses[m]=0;
pass=0;trace();
if(nn>NMAX){err=1;return (int)err;}
info.nodes=nn;
sortent();
for(u32 e=0;e<nE;e++)uses[oid[e]]++;
pass=1;
for(u32 w=0;w<32;w++){fb[w]=0;pb[w]=0;}
for(u32 r=0;r<884;r++)if(r<256||r>=512)release(r);
for(u32 i=0;i<nO;i++)if(onode[i]){u32 t=tgt(i);pb[t>>5]|=1u<<(t&31);}
while(co<nE&&oid[co]<=nin){oreg[oix[co]]=IR(oid[co]-1);co++;}
for(u32 n=1;n<=nin;n++)if(!uses[n])release(IR(n-1));
trace();
{u32 nt=0;
for(u32 i=0;i<nO;i++)if(onode[i]&&oreg[i]!=tgt(i)){mvi[nt]=i;mvs[nt]=oreg[i];nt++;}
while(nt){
u32 k=nt;
for(u32 m=0;m<nt&&k==nt;m++){u32 hit=0;for(u32 n2=0;n2<nt;n2++)if(mvs[n2]==tgt(mvi[m]))hit=1;if(!hit)k=m;}
if(k==nt){
u32 s=mvs[0],tmp=take(-1,0,0,0);
emit('M',tmp,s,0);nmov++;
for(u32 n2=0;n2<nt;n2++)if(mvs[n2]==s)mvs[n2]=tmp;
continue;
}
u32 i=mvi[k],s=mvs[k];
for(u32 n2=k;n2+1<nt;n2++){mvi[n2]=mvi[n2+1];mvs[n2]=mvs[n2+1];}
nt--;
emit('M',tgt(i),s,0);nmov++;
}
}
for(u32 i=0;i<nO;i++)if(onode[i]&&oneg[i]){u32 b=32*(7-(i>>5))+(i&31);info.q[b>>3]|=(u8)(1u<<(b&7));}
for(u32 i=0;i<nO;i++)if(!onode[i])emit('S',tgt(i),oneg[i]?1:0,0);
info.calls=calls;info.ninst=kk;info.err=err;info.moves=nmov;
info.xors=n0;info.ands=n1;info.ors=n2;
{u32 top=0;
for(u32 k=0;k<kk;k++){
u32 w=code[k][0]|(u32)code[k][1]<<8|(u32)code[k][2]<<16|(u32)code[k][3]<<24,d=(w>>2)&1023u,a=(w>>12)&1023u,b=(w>>22)&1023u,m=d>a?d:a;m=m>b?m:b;
if(m+1>top)top=m+1;
}
info.nreg=top;}
return (int)err;
}
```
