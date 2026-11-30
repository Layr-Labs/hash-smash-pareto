# SHA-256 r40: shared NOT records, a searched first block, a generic-constant body and one-MiB phase reuse

This is a derivative of ca766f22-590b-42b9-9999-a51de66a7aab (the live R40 entry), a
credited derivative of a531b41b-1771-4cdb-99e0-f2d6ed1a725b and of
de42b4cc-7d45-4f4d-85bd-65fd00fad5aa. It keeps the walk, the bounded attempt, the packed table,
the persistent recovery, the random-function argument, the native machine prices and the
premises H1 and H2. It changes the circuit in two ways. First, the constants: the message gets a fixed,
searched 64-byte first block B1 (stored advice), which changes the chaining value that
enters the walk block, the eight steering words of the walk block and the two shear masks; the
register-allocation constants of the emitter change as well (they are the same for every candidate).
Second, the builder: the predecessor's generic builder spends one record on every Ch gate whose
two operands are stored with different polarity; this package replaces such repeated fixes by shared
NOT records, a fourth kind of body record that complements one plane (Section 9). For these constants and this
rule the generic builder, without any of the predecessor's constant-specific special cases and without its
four-edit stream peephole, emits a 43,346-record kernel (33,742 XOR, 5,674 AND, 3,778 OR and 152 NOT records)
instead of 43,537 records. Section 3.3 charges the offline search for B1. Section 8 lists the material
inherited submissions. No independence from that work is claimed. In the sentences new to this package
(this introduction and Sections 1, 3.3, 5, 6, 8 and 9) the predecessor is ca766f22; sentences inherited from earlier
entries keep their wording, where it may mean a531b41b or de42b4cc. The author's published entries
f7cac32e-79e4-4861-bef5-5bb30f54c579 (the live R40 entry, claim 123.90390) and 854b9966-59f5-4949-a688-de3c502ea9c6
(claim 123.90513) have the same structure with other B1 and without the rule of Section 9; f7cac32e is the closest
published relative of this package and is declared first in Section 8.

The live program computes

```
N = 57485589807379550215526544960902278890387 word operations
log2(N/2896) = 123.900478262400
time_log2 = 123.90048, rounded upward
peak = 1048576 bytes
```

The new result is a credited derivative of live R40 entry
`ca766f22-590b-42b9-9999-a51de66a7aab`. It is 0.00633561584831932951 time bits below that entry's exact
ledger (123.906813878248476). This is a bounded generic collision construction under H1, not a
demonstrated full-width collision or a claim of a SHA-256 weakness. Two points differ from the
predecessor's evidence level and are stated again where they arise: B1 and the other search-selected
constants are stored advice of at most 256 bytes (Section 3.3), and the embedded C emitter source was edited and not recompiled by
this submission (Sections 3.3 and 5.1); its edits add the rule and the NOT record of Section 9, so its charged fuel and
static size are enlarged and not measured.

## 1. Target and relation

Target `sha256-r40-prefix-v1` (the Pareto lane `sha256`, round 40). The two colliding messages have 128 bytes each: M(x) = B1 || P(x), where B1 is the fixed 64-byte first block `0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000006323294ade2` (stored advice; Section 3.3 charges its search) and P(x) is the 64-byte block of the 16 big-endian words W0..W15 below. With x a 256-bit integer and y0..y7 its eight 32-bit words (big-endian, y0 the highest),
- W0..W7 = the steering words a9a4e732, 67c046d0, c84a5f51, ee06b2a5, 3bd03622, 4e1146b9, 4e27eb46, 47dc9e21 (8-digit hexadecimal; the steering is defined below),
- W8 = y0, W9 = y1, and W(8+k) = y_k - K(8+k) modulo 2^32 for k = 2..7.
FIPS 180-4 padding appends 0x80, 55 zero bytes and the 64-bit length 1024: the padded message is 192 bytes, three blocks. Block 1 is B1, block 2 is P(x), and block 3 is the same for every x. The target runs the steps 0 to 39 on each block: block 1 from the standard IV, giving cv1 = IV + (working state after step 39 of block 1) word by word; this chaining value is a constant of the program (`CV1` = fb03f30a 3031ea96 1d299db0 ec2e3f1e 14f7951b e5fe1445 f349a3f8 4ed58acf); block 2 from cv1, giving cv2 = cv1 + s(x), where s(x) is the working state after step 39 of block 2; and block 3 from cv2. The digest is the result of block 3 with its feed-forward (`verifier/hash_functions.py:digest(M(x), "sha256", 40)`). The profile's message domain is "finite byte strings of bit length below 2^64"; a 128-byte string is in it.
The steering. Write a_i, e_i for the a and e words after i steps of block 2 (a_0, a_(-1), a_(-2), a_(-3), e_0, e_(-1), e_(-2), e_(-3) are the words of cv1 in the standard order). W0..W7 are the unique words for which the working state after 8 steps of block 2 is the fixed state (a_8, a_7, a_6, a_5, e_8, e_7, e_6, e_5) = (0, 0, 0, 0, 0, 0, -K9, K9 - K8) modulo 2^32, whatever x is. The four words a_4, a_3, a_2, a_1 follow backwards from this state by a_(t-3) = e_(t+1) - a_(t+1) + Sigma0(a_t) + Maj(a_t, a_(t-1), a_(t-2)) for t = 7, 6, 5, 4; then, for t = 0..7, T1_t = a_(t+1) - Sigma0(a_t) - Maj(a_t, a_(t-1), a_(t-2)), e_(t+1) = a_(t-3) + T1_t and W_t = T1_t - e_(t-3) - Sigma1(e_t) - Ch(e_t, e_(t-1), e_(t-2)) - K_t. Step 8 of block 2 then has T1_8 = (K9 - K8) + Ch(0, 0, -K9) + K8 + W8 = y0, so a_9 = e_9 = y0 and the walk starts from the fixed state that the program assumes. The program checks this indirectly (its netlist assumes the fixed state and is compared with the scalar walk computed from cv1 and W0..W7) and directly in the sandbox check of Section 6.
With a_i, e_i as above, T1_i the T1 of the step that produces them and W_j the schedule word of step j of block 2, and the fixed 32-bit polarity masks `QM = 0xecefcdc8` and `XM = 0x3b549989`, f(x) is walk B (4684dfc2) with per-bit polarity-matched disjoint-support shears on Q and X: the eight words e_(40-3), e_(40-2), X = e_(40-5) + Ch(e_(40-2), XM, e_(40-4)) + W_38 (at bit j: `e_(40-2)[j] | e_(40-4)[j]` when `(XM >> j) & 1 == 1` and `~e_(40-2)[j] & e_(40-4)[j]` when `(XM >> j) & 1 == 0`; since `Ch(e2, e3, e4) = Ch(e2, XM, e4) + (e2 & e3 & ~XM) - (e2 & ~e3 & XM) mod 2^32`, the inverse adds `(e2 & e3 & ~XM) - (e2 & ~e3 & XM)`), T1_(40-4), Q = T1_(40-5) + Ch(a_(40-6) ^ a_(40-7), a_(40-8), QM) (at bit j: `~(a_(40-6)[j] ^ a_(40-7)[j]) | a_(40-8)[j]` when `(QM >> j) & 1 == 1` and `(a_(40-6)[j] ^ a_(40-7)[j]) & a_(40-8)[j]` when `(QM >> j) & 1 == 0`; since `Maj(a6, a7, a8) = Ch(a6 ^ a7, a8, QM) + (a6 & a7 & ~QM) - (~a6 & ~a7 & QM) mod 2^32`, the inverse adds `(a6 & a7 & ~QM) - (~a6 & ~a7 & QM)`), a_(40-6), a_(40-7), Y = e_(40-4) + W_39, in this order (permutation (6, 1, 7, 0, 5, 4, 2, 3) of bw, the order with no register move, the base-source appendix), as a 256-bit integer. These words determine s(x): the program's `enc_invert` recovers a_(40-5) = Q + (a_(40-6) & a_(40-7) & ~QM) - (~a_(40-6) & ~a_(40-7) & QM) + Sigma0(a_(40-6)), then a_(40-4), a_(40-3), a_(40-2), the T1 of steps 38 (= X + (e_(40-2) & e_(40-3) & ~XM) - (e_(40-2) & ~e_(40-3) & XM) + Sigma1(e_(40-2)) + K_38) and 39 and the whole state, by additions, subtractions and the round functions. The walk is g(x) = f(x) XOR q, q a fixed 256-bit mask (100 output planes that the generator leaves complemented; a NOT record on an output plane would cost one more record per plane).
So g(x) = g(y) gives s(x) = s(y), hence the same cv2, the same block 3 and equal digests. x != y gives M(x) != M(y), since x -> W8..W15 is a bijection and B1 is common. The attack outputs two distinct 128-byte messages with equal complete 256-bit digests.
The selftest (`python3 bssha.py --selftest`) compares the program with scalar g on 2,560 lanes, including all-zero and all-one inputs, checks four chained steps, checks the inverse on 10,000 random states, checks the recovery program and experiment digest network, and runs six width-16 search attempts. It also runs the independent ordinary builder and requires byte equality with the bounded emitter (`BoundedEmitter`, the Python builder that defines the body).



## 2. One attempt and its exact representation

The full-width plan has `Tp=2135`, `tmax=138297`, `KAPPA_256=48`,
`KR=1273/100`, and `B=1324409872293999000000000000000000000`. B is an explicit attempt parameter.
The program recomputes every resource bound and independently certifies that B
suffices. It does not load a stored ledger or a research result file.

There are 256 lanes. A point is distinguished when its low 20 bits are zero and
its next 102-bit window F is less than 2135. Its key is the same pair `(H,F)` as
the predecessor: 36 bits H above bit 121 and the 12-bit window value F. Trail t
starts at `r+t mod 2^256`, from one fresh uniform r. No attempt restarts.

1. Advance all 256 lanes with the unchanged bit-sliced program. Process stage-1
   flags in increasing lane order. The stage-1 hit budget is checked before extraction.
2. On a DP, increment the finished count, then scan trail slots in increasing
   order. The first equal key transfers to recovery. The capacity halt comes
   after this scan, so the ledger includes `tmax+1` completed events.
3. If no key matches, store the key in the current trail's slot, allocate the
   next trail number, and restart that lane from `r+t`. Zero slots remain empty.
4. Every `2^48` batches, cut lanes with age at least `c=ceil(48 L)`. The eighth
   cut halts. A stage-1 budget failure, table full, exhausted batch budget,
   failed recovery, and successful recovery all end the attempt.

The original 48-bit key has unused encodings because `F<Tp`. Use the exact digit

```
digit = 1 + H*Tp + F
R = 1 + Tp*2^36
block = digit[0] + R*digit[1] + ... + R^4*digit[4]
```

Legal key digits are 1 through R-1. Zero is the sole empty sentinel. Division
of `digit-1` by Tp recovers H and F exactly. All five-digit combinations fit in
236 bits. This is a bijection on the entire allowed domain, with no entropy or
randomness assumption. Equal digits are exactly equal old keys.

The 138,560 slots include 256 initial trails, 138,297 completed trails, and
seven cuts. There are 27,712 consecutive 236-bit groups: 6,540,032 payload bits, 0 bits
of final-word padding, and a 32-byte guard word, totaling 817,536 bytes.
Each native access reads two aligned words and masks the selected group. Stores
preserve neighboring bits. The scanner may stop at the next unused trail index,
since every later slot is zero and a query digit is positive. Its charged bound
still scans the entire allocated capacity.

## 3. Native instructions, controls, and ledger

Under H2, the machine is the predecessor's native 256-bit RAM with 884 data
registers and three pointer registers. The body has 43,346 native 32-bit records:
33,742 XOR, 5,674 AND, 3,778 OR and 152 NOT. A NOT record complements one plane (an XOR with the all-ones word,
the cost model's bitwise NOT) and uses the fourth value of the two-bit operation field of the record, which the
predecessor's encoder leaves unused; Section 9 states the rule that creates the NOT records. Every body record costs one word operation.
The body is the output of the generic builder for the constants of Section 1 and the rule of Section 9. None of
the predecessor's constant-specific code (the relocations of three additions, the
dispatch of four additions, the s23 schedule trick) and none of its four-edit stream
peephole is used. The bounded builder and the independent ordinary builder emit
byte-identical streams, and the stream hash and the 15 emitter metadata fields are pinned.
The fixed program has 20 live stage-1 polarity bits and every one is zero.
Its exact filter is therefore `ALL ^ (plane[0] | ... | plane[19])`:
19 OR operations and one XOR, for 20 operations. The generic implementation's
zero initialization and final merge are unnecessary for this fixed polarity. The planes that the body leaves are the planes of g = f XOR q (Section 1); the filter, the key extraction and the recovery program act on g (the recovery program applies q), so q changes which points of the walk are distinguished and nothing in the filter.
The main loop costs three, so the charged per-batch total is 43,369 (43,371 with the generic 22-operation filter). The embedded generic function remains the reference for every other plan.
The shipped native executable/module occupies 184,193 persistent code bytes in the ledger (184,203 in the arena,
Section 7), which include the 64 bytes of B1. Those module bytes remain resident throughout the scored attack and are
the `code` row of the one-MiB arena in Section 7; they are inside, rather than in
addition to, the 1,048,576-byte peak. The organizer experiment source is executed
only by the isolated experiment runner and is not a second resident attack module.
The full-width search executes the 32-bit body records from the live arena
against that arena's register file. The projected experiment has a separate
checked fast mirror; it does not supply the full-width computation path.
The body stream SHA-256 is
`249b6bf7186b337fdd8edbf8194aff0b549aa0c6b214c69f96c8266848ea8f6f`.

The new routines use native 40-bit records: a four-bit opcode and three ten-bit
fields, with six zero reserved bits. The opcode order in the shipped assembler
is `set, add, sub, and, or, xor, shl, shr, lt, jz, jmp, load, store, ret,
jif, jabs`.
Jumps name an instruction index relative to the routine entry. `ret` branches
through pointer register P2 to the retained caller. Every argument move, the
set of P2, and the entry branch is charged. Four routine calls require at most
14 caller operations; the ledger reserves 16. No return stack is allocated.

Generic SET uses the two source fields as one 20-bit literal. The table emitter
deliberately retains its ten-bit-chunk construction. JABS uses a 20-bit absolute
byte address, sufficient for this one-MiB image. Four call sites are encoded in
the retained controller allowance and executed by the interpreter: argument OR
moves, SET P2 to the continuation, and JABS to the routine. Their continuations
enter the inherited controller flow. The helper and caller register clobbers are
explicit: data registers 0..102 and P2 during table handling; input planes and
the main counter pointer survive.

Recovery uses the same generic opcode numbering. Bit 34 selects the counted
64-word recovery array for indexed loads/stores; bit 35 marks an immediate
arithmetic operand. JIF branches on a Boolean comparison result in register 127.
A tagged SET32 form has bit 39 set, a seven-bit destination, and a 32-bit literal.
It sets the word with that literal in bits 0..31 and 128..159. Every recovery
constant has exactly this form, checked by the encoder. This structured native
immediate uses the inherited one-word SET price; it needs no separate literal
pool or software decoding. All other unused flag bits are zero.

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

The scan has 165 records, insertion 273, and key conversion 30, totaling 468
records and 2,340 bytes. Their scratch is registers 0 through 99. A def-use
check proves that the body reads only input planes or registers it has already
written, so handler scratch does not require a hidden zeroing pass.

With G groups, group size g=5, and the operation bounds above, the added charges are:

```
scan   = G*(g*(4112+8)+80)+40
insert = 4112+g*(4112+2576+16)+240
key    = 2576+40
event  = scan+insert+2*key+16
setup  = 5*table_words+10+2*added_code_bytes+100
```

H2 retains the old event bound. Stage-1 extraction costs at most 2,800
operations per hit, completed-trail handling 3,800 plus six per allocated slot,
slice checks 1,300, and cuts 4,200. These inherited handler/code envelopes are
kept explicitly. The arena model reserves their full code capacity and marks
that reserve with canaries; it does not present those canaries as executable
native instructions. Their source control flow is executable. The new table
routines and rolled recovery records are actual encoded instructions read from
the arena. The inherited 1,279-record control allowance remains a declared
H2 accounting assumption, not a newly measured instruction listing.

The counter region has an 8,192-byte plane copy and 256 aligned 32-byte birth
words. Before recovery, the 2,048-byte recovery-array region holds 32 words of
trail IDs, eight 18-bit IDs per word, and 32 scalar words. The seed, next trail
index, and all early-halt counters are authoritative values in that arena.
The live main batch counter uses a pointer register. Restart metadata work fits
inside the retained 3,800-operation event allowance. A bit-insertion loop needs
at most 2,560 operations, 256 reloads, and fewer than 984 other operations.
Slice checking can unroll eight birth tests: 32 blocks of at most 27 operations,
plus setup, remain below 1,300. Cut processing is charged separately.

### 3.1 Persistent recovery

Recovery's 404 records execute 1,393 operations per paired step. Seven constants
are relocated into spare registers 32 through 38, keeping the record and operation
counts unchanged. Four initially zero state registers, 3, 4, 7, and 8, are
explicitly cleared between steps. The predecessor's cold-call mirror obscured
this requirement. Native tests now preserve registers and arrays between calls.

A packed two-lane DP screen costs 19 operations. It forms zero-prefix flags and
less-than-Tp flags with guarded subtraction at bits 64 and 192, so lane borrows
remain isolated. A persistent active-lane mask suppresses completed trails.
Two ANDs canonicalize the first two output limbs before the next head's rotations.
The other six inputs are canonicalized inside the head. The DP comparison masks
the low word and compares it to `Tp<<20`, while the zero-prefix test handles its
low 20 bits. Four zero clears, eight polarity XORs, two limb masks, 19 screen
operations, three checkpoint countdown operations, and three loop operations
total 39, exactly the charged allowance.
The at-most-two endpoint updates and initial constants fit the fixed 600-operation
allowance. The 76-record recovery initialization executes once.
The actual encoded recovery records execute against the arena's register file
and array region, including persistent state across successive calls.

Pass 1 advances both trails until their first DPs, for at most `cr=ceil(KR L)`
steps. It stores both states at every multiple of D. States after a lane's first
DP are never read. Checkpoint record zero holds the starts. For k noninitial
records, `floor(cr/D)<=k`; the smallest feasible stride is
`D=floor(cr/(k+1))+1`. Thus

```
cr = 31702243346776541568272531854555104
kchk = 15519
D = 2042670318735601905172199217433
```

Pass 2 aligns the longer trail using its checkpoints, binary-searches the last
unequal aligned checkpoint pair, and advances the final interval to the first
merge. Fourteen binary-search probes, an initial comparison, and a final lookup
give at most 16 probes. Each replays fewer than D steps; the last interval costs
at most D. The bound is `cr+17*D` paired calls, `80*kchk` checkpoint work,
`16*100` probe work, and `600+76` fixed operations. The returned predecessors are
distinct and their next walk values agree. False keys and cap failures terminate.

### 3.2 Complete integer ledger

| Item | Word operations |
| --- | ---: |
| advice_search | 1208925819614629174706176 |
| cuts | 29400 |
| events | 115500957680 |
| main | 57438331751518442631000000000000000000000 |
| offset_search | 461900436782186496 |
| radix_events | 79262362101360 |
| radix_setup | 132530 |
| recovery | 45447339238823307018545777633473341676 |
| selector_search | 114560315521236992 |
| setup | 200309477 |
| slices | 6116823790528509263709400 |
| stage1_hits | 1810716622276951757812500000000179200 |
| Total | 57485589807379550215526544960902278890387 |

All rows are recomputed by `--ledger` from the emitted programs and live plan.
`EXPECTED_N` is an assertion oracle only. No row or total is loaded from saved
research output. Exact integer-power comparison gives
`2^12390047 * 2896^100000 <= N^100000 < 2^12390048 * 2896^100000`.

### 3.3 Setup and preprocessing

The embedded normative C emitter is the predecessor's source (27,033 bytes, SHA-256
`0838d00e6b24114617a61f90592b5f0b7232bc986d8106e345f5270e620672fa`) with the textual edits of the diff below: 27,014 source bytes, SHA-256
`50d8bbfbae66daaf11d7599ad96e36ce4e9b4bb7faf33ea4a133e84e588069db`. The edits are constants (the array sizes NMAX, NREC and AH, the eight steering
words PW, the two shear masks, the declared state size, and five register-allocation constants of the emitter (four of them changed): the
register word excluded from the pending-target preference, now 12 instead of 8; the word
reserved by the second preference, now 14 (14 in the predecessor); the distance threshold
of that reservation, now 0 instead of 1800; the use-count limit, now 2 instead of 3; and the
distance threshold of the shear test, now 6000 instead of 1800) and the removal of the
predecessor's constant-specific code: the relocations of three additions, the dispatch of four
additions to the two-operand constant add, and the s23 schedule trick. The generic
two-operand-plus-constant path now serves every addition of two variable words and a
constant. The edits also add the rule of Section 9: the record kind `~` in `emit` and `mk` (the gate
kind 3, counted among the XOR records and written with the value 3 of the two-bit field), the four lists
CNF, CNG, CNW and CEV of 32 words, the loop at the start of `t1hg`, the use of CEV in the Ch AND, the reset of
CNF and CNG in `trace`, and the declared state size `sz_state` (28,928 plus the 512 bytes of the four lists). The edited C source was not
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
+#define NMAX 43641
+#define NREC 43346
@@ -17 +17 @@
-static u32 TB[11][32],FG[32],TT[32],UU[32],SG[32];
+static u32 TB[11][32],FG[32],TT[32],UU[32],SG[32],CNF[32],CNG[32],CNW[32],CEV[32];
@@ -29,2 +29,2 @@
-static const u32 PW[8]={0x3e73281cu,0x752d8ed2u,0xad19eff1u,0x7250fcebu,0xd4095422u,0x44fdb519u,0x43f22c5bu,0xd8d6aac4u};
-static const u8 AH[56]={0};
+static const u32 PW[8]={0xa9a4e732u,0x67c046d0u,0xc84a5f51u,0xee06b2a5u,0x3bd03622u,0x4e1146b9u,0x4e27eb46u,0x47dc9e21u};
+static const u8 AH[57]={0};
@@ -34,2 +34,2 @@
-if(op!='^'&&op!='&'&&op!='|'){err=17;return;}
-u8*r=code[kk++];u32 opc=op=='^'?0u:op=='&'?1u:2u,w=opc|(d<<2)|(a<<12)|(b<<22);
+if(op!='^'&&op!='&'&&op!='|'&&op!='~'){err=17;return;}
+u8*r=code[kk++];u32 opc=op=='^'?0u:op=='&'?1u:op=='|'?2u:3u,w=opc|(d<<2)|(a<<12)|(b<<22);
@@ -37 +37 @@
-if(op=='^')n0++;else if(op=='&')n1++;else n2++;
+if(op=='^'||op=='~')n0++;else if(op=='&')n1++;else n2++;
@@ -41 +41 @@
-static int okp(u32 r,int sh,u32 id){u32 w=r>>5,in_pb=(pb[w]>>(r&31))&1u;return sh?(in_pb&&w>=9u&&(w!=14u||id+1800u<oid[0])):!in_pb;}
+static int okp(u32 r,int sh,u32 id){u32 w=r>>5,in_pb=(pb[w]>>(r&31))&1u;return sh?(in_pb&&w!=12u&&(w!=14u||id+0u<oid[0])):!in_pb;}
@@ -46 +46 @@
-if(sh){PICK((w>=9u&&w<16u&&(w!=14u||id+1800u<oid[0]))?(fb[w]&pb[w]):0u)}
+if(sh){PICK((w>=8u&&w<16u&&w!=12u&&(w!=14u||id+0u<oid[0]))?(fb[w]&pb[w]):0u)}
@@ -82 +82 @@
-int sh=(uses[id]<=3&&id+1800u<oid[32]&&want<0),hi=0;
+int sh=(uses[id]<=2&&id+6000u<oid[32]&&want<0),hi=0;
@@ -92 +92 @@
-emit(op==0?'^':op==1?'&':'|',(u32)dst,rx,ry);
+emit(op==0?'^':op==1?'&':op==2?'|':'~',(u32)dst,rx,ry);
@@ -246,2 +246 @@
-if(cid==20u||cid==23u||cid==24u||cid==27u){add2c(AW[0],AW[1],out,cv);last_cv=0;for(int i=0;i<32;i++)X2[i]=out[i];return;}
-if(cid==16u||cid==18u||cid==22u){u32 rem=cid==18u?0u-K[17]:cid==22u?4u-K[19]:6u-PW[7]-K[23];add2c(AW[0],AW[1],X2,cv-rem);last_cv=rem;constw(KW,rem);add(X2,KW,out);return;}
+{add2c(AW[0],AW[1],out,cv);last_cv=0;for(int i=0;i<32;i++)X2[i]=out[i];return;}
@@ -359 +358,4 @@
-for(int j=0;j<32;j++)FG[j]=XOR(f[j],g[j]);u32 has_h=0,ch1=0,has_ch1=0;for(int j=0;j<32;j++)if(NODE(h[j]))has_h=1;
+for(int j=0;j<32;j++){CEV[j]=e[j];CNW[j]=0;if(j!=1&&NODE(e[j])>256u&&NODE(f[j])&&NODE(g[j])&&((e[j]^f[j]^g[j])&1u)){
+if(CNF[j])FG[j]=XOR(CNF[j]^((f[j]&1u)^1u),g[j]);else if(CNG[j])FG[j]=XOR(f[j],CNG[j]^((g[j]&1u)^1u));
+else{FG[j]=XOR(f[j],g[j]);CNW[j]=mk(3,e[j],e[j]);CEV[j]=CNW[j]^((e[j]&1u)^1u);}}else FG[j]=XOR(f[j],g[j]);}
+for(int j=0;j<32;j++){CNG[j]=CNF[j];CNF[j]=CNW[j];}u32 has_h=0,ch1=0,has_ch1=0;for(int j=0;j<32;j++)if(NODE(h[j]))has_h=1;
@@ -361 +363 @@
-for(int j=0;j<32;j++)UU[j]=(j==1&&has_ch1)?0:XOR(hg[j],AND(e[j],FG[j]));
+for(int j=0;j<32;j++)UU[j]=(j==1&&has_ch1)?0:XOR(hg[j],AND(CEV[j],FG[j]));
@@ -415 +417 @@
-static void trace(void){nn=1+nin;ncse=0;ahi=0;rn=0;for(int k=0;k<1024;k++)cse_k[k]=0;for(int k=0;k<16;k++)WCV[k]=0;
+static void trace(void){nn=1+nin;ncse=0;ahi=0;rn=0;for(int k=0;k<32;k++)CNF[k]=CNG[k]=0;for(int k=0;k<1024;k++)cse_k[k]=0;for(int k=0;k<16;k++)WCV[k]=0;
@@ -417,3 +419,2 @@
-for(int j=0;j<32;j++)V[0][j]=V[4][j]=Y[0][j];constw(V[7],0u-K[9]);constw(V[9],0u-K[9]);for(int i=9;i<RND;i++){if(i>=16){if(i==19){wstep(19);wstep(21);
-add3m(W[8],3,WS[0],0,W[21],4,WS[7],2,0,0,0);WCV[7]=4u-K[23];}else if(i==23){for(int b=0;b<32;b++)W[23][b]=WS[7][b];}else if(i!=21&&i!=32){wstep(i);if(i==31)wstep(32);}}if(i<RND-6){
-if(i>=10&&i<16)rnd(Y[i-8],0,0,0);else if(i==23){constw(Wt,4u);rnd(Wt,W[23],WS[7],WCV[7]);constw(KW,WCV[7]);add(WS[7],KW,W[23]);}else{constw(Wt,K[i]);rnd(Wt,W[i],WCV[i&15]?WS[i&15]:0,WCV[i&15]);}}}
+for(int j=0;j<32;j++)V[0][j]=V[4][j]=Y[0][j];constw(V[7],0u-K[9]);constw(V[9],0u-K[9]);for(int i=9;i<RND;i++){if(i>=16){if(i!=32){wstep(i);if(i==31)wstep(32);}}if(i<RND-6){
+if(i>=10&&i<16)rnd(Y[i-8],0,0,0);else{constw(Wt,K[i]);rnd(Wt,W[i],WCV[i&15]?WS[i&15]:0,WCV[i&15]);}}}
@@ -422 +423 @@
-for(int j=0;j<32;j++){u32 ab=XOR(V[0][j],V[1][j]);mj[j]=((0x74a40866u>>j)&1u)?OR(ab^1u,V[2][j]):AND(ab,V[2][j]);}addc(B_[T5],mj,B_[QQ],ONE);
+for(int j=0;j<32;j++){u32 ab=XOR(V[0][j],V[1][j]);mj[j]=((0xecefcdc8u>>j)&1u)?OR(ab^1u,V[2][j]):AND(ab,V[2][j]);}addc(B_[T5],mj,B_[QQ],ONE);
@@ -426 +427 @@
-for(int j=0;j<32;j++)TT[j]=((0x46eb57e6u>>j)&1u)?OR(B_[E2][j],B_[E4][j]):AND(B_[E2][j]^1u,B_[E4][j]);
+for(int j=0;j<32;j++)TT[j]=((0x3b549989u>>j)&1u)?OR(B_[E2][j],B_[E4][j]):AND(B_[E2][j]^1u,B_[E4][j]);
@@ -429 +430 @@
-for(int w=0;w<8;w++)for(int j=0;j<32;j++)outp(32*w+j,bw[PERM[w]][j]);}if(ahi!=56)err=19;}
+for(int w=0;w<8;w++)for(int j=0;j<32;j++)outp(32*w+j,bw[PERM[w]][j]);}if(ahi!=57)err=19;}
@@ -442 +443 @@
-info.sz_state=28928;
+info.sz_state=29440;
```

The charged fuel upper bound is 99,747,938 operators, at two word operations per operator
plus one under H2: the predecessor's bound of 89,747,938 operators plus 10,000,000 for the code that this package
adds to the emitter (Section 9). The predecessor measured 88,683,456 fuel units
for the unedited source (Ubuntu clang 18.1.3, `-Os -ffreestanding -fno-builtin -nostdlib`,
`--target=wasm32`, LLD 22.1.2, Wasmtime 50.0.1, a 22,515-byte module with 9,708 static
instructions) over 174,430 builder calls; the charged static instruction count is raised
from 9,708 to 10,708 for the same reason. The code that this package adds to the emitter executes more operators than the unedited source in these places, with their
multiplicities in one run of the two passes: the 32-iteration loop at the start of `t1hg` (27 calls per pass, 1,728 iterations) and the
32-iteration loop that shifts the lists after it (1,728 iterations); the reset of CNF and CNG in `trace` (64 iterations); the 152 calls of `mk` that create
NOT records in each pass (304 calls); and one more comparison in the choice of the record kind, in `emit` (43,346 calls) and in `mk` (at most 170,680 calls,
the builder calls of the two passes). Charging 100 operators to every loop iteration, 10 to every extra comparison and 4,000 to every created NOT record gives an estimate of at most
172,800 + 172,800 + 6,400 + 1,216,000 + 2,140,260 = 3,708,260 operators for these additions, against the charge of 10,000,000; the charge of 1,000
instructions covers the source text added. The other edits (constants, thresholds, deleted special cases) were not measured either. These charges, the operator count of the edited source and its static size were not
measured: they are assumptions inside H2, and the bounds stand conditional on them. The Python bounded builder reports 170,680 builder calls and 43,603 nodes for this
package (the predecessor's: 174,430 and 43,798), and the C emitter is expected to report the same
metadata fields, as the predecessor's did. This remains participant setup
accounting, distinct from the organizer's Python correctness experiments.

The emitter produces a temporary body image in the unused table
region. An eight-word unrolled copy relocates it to its final address. The live
`setup_bound` includes that copy, all starts, plane/birth clears, trail IDs,
scalar initialization, reloads, and phase work (783,598 operations in total). It is below the retained 813,600
fixed-setup allowance. The separate 132,530-operation radix setup charge remains
in full. Temporary body storage rounds to 173,408 bytes; setup peaks at 867,810
bytes including both temporary and final images, below one MiB. The setup storage of the ledger is 694,402 bytes: the code row 184,193,
the registers 28,384, the plane copy and birth words 16,384, the arrays 2,048, the two paddings 20 and 11, the static instructions of the emitter
(10,708 at 36 bytes: 385,488) and the scratch of the emitter (MAX_NODES 43,641, the declared state 29,440, the hint count 57, the constants 640 and 4,096: 77,874); the temporary body image adds 173,408 bytes.

The 1,641-build offset search and 407-build selector envelope of the predecessor remain
charged at `2^48` operations per build. The search for the first block is charged on top.

B1 is the 64-byte block whose words W0..W13 are zero and whose last two big-endian words are
W14 = 1586 and W15 = 848604642. The pair identifies B1; it is not a count of candidates.

The search had two stages. Stage 1 enumerated 1.3x10^13 candidates (W14 fixed per pass, W15 over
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
set bit by bit by polarity matching during that run) and ran the allocator on it. The five allocator
constants are the same for every candidate (excluded word 12, reserved word 14, thresholds 0
and 6000, use limit 2; they were chosen once, from grid scans of 75,264 settings on a few candidates,
as the setting that most often gives a register assignment without move records). A candidate was
eligible if the allocator needs no move record for it. B1 is the eligible candidate of smallest exact
size among those built. The claim rests on that exact build, not on the heuristic: the program rebuilds
the body and checks its size, stream hash and metadata at the start of every declared experiment run
(`bounded_check`), in the organizer's executor, and the participant checks of Section 6 ran the same
code. No claim is made that no smaller B1 exists.

Charge. The ledger row `advice_search` is an aggregate allowance for this whole offline work. The
program writes it as 2^32 evaluations at `2^48` operations each, that is 2^80 operations; one unit
is not one tested B1. A direct bound that does not depend on the unit: at most 2^45 stage-1 screens
(this work, discarded and earlier runs included), each at most 2^20 word operations including
enumeration, scoring and bookkeeping, make at most 2^65 operations; at most 2^28 exact builds (all
runs included), each with its allocator at most 1.51x10^13 < 2^43.8 operations, make at most 2^71.8.
That per-build figure follows `search_envelopes`: one build and a 75,265-setting allocator grid, each
run at most 199,495,877 word operations (the emitter charge of this package, which bounds the builder
and the allocator work used offline), plus 2^20 operations for the compression and the steering, in
all 1.5015x10^13, checked at twice its value against `2^48`. The total is below 2^72 operations,
against 2^80 charged. Run inventory: stage 1 (1.3x10^13 screens in all), stage 2 (3.2x10^6 exact builds in each of two runs, without and with the rule of Section 9),
the measurement sample of 1.6x10^6 exact builds, the earlier counter searches (about 10^8 exact builds)
and the allocator grids (a few hundred candidates, 75,264 settings each); all are inside the bound.
As a cross-check on the host, in machine instructions and not in model operations: all searches of this
work together (the earlier counter searches and the measurement sample of 1.6x10^6 exact builds included) used under 6x10^5 CPU-seconds, that is under 1.2x10^16 instructions at about 2x10^10 per
second per core (below 2^54, a vector instruction counted once), far below the 2^72 operations of the bound above, which prices the same work in model operations.
Total preprocessing is 1208926396075381678571671 operations, with upward-rounded `preprocessing_log2=68.50016`
(the base-2 logarithm of that total divided by C = 2896, rounded up at five decimals).

Stored advice. The advice counted here is every literal that the construction uses as data and that the offline search selected
or that follows from the selected block by fixed rules, whether or not the program could recompute it: B1 (64 bytes); `CV1` (32 bytes,
one compression of B1); the steering words W0..W7 (32 bytes, the recurrence of Section 1); the shear masks QM and XM (8 bytes) and the
polarity mask q (32 bytes), both from polarity matching of the netlist built for those words; and the five allocator constants above
together with the output permutation of Section 1 (at most 64 bytes as 32-bit immediates; the constants were chosen once from the grid
scans and are the same for every candidate). In all this is at most 232 bytes, so `nonuniform_advice_log2_bytes=8` (256 bytes) bounds the
advice. The array sizes NMAX, NREC and the hint count (12 bytes, inside the 24 spare bytes) are not listed; the stream hash, the emitter metadata
fields and EXPECTED_N are checks that the program compares with what it computes: none was chosen by search and none is advice. Counting the
advice changes no term of the ledger and no probability, table or recovery quantity; its search work is the `advice_search` allowance above.
B1's 64 bytes are the 64 bytes in the code row of the one-MiB peak; the other literals are encoded in instructions and emitter storage that the memory
ledger already counts (setup storage, retained code, the controller allowance of H2), so no separate 232-byte buffer exists. The offline search is not excluded from the memory bound. Its charged schedule is sequential and streaming, and every search of the run inventory above has that shape, a sequence of independent candidate evaluations of which only a small summary is kept:
stage 1 is a function of the counter and keeps the compression state, the 40 schedule words and c16..c23 (under 1 KiB of data); a candidate with Z >= 50 is passed at once to stage 2, which is the emitter above (its allocator included), modified to take the steering words, the hint-count check and the array bounds from the candidate (at most 44,500 records and 44,500 nodes, 5,475 bytes more than the arrays of the setup (4,616 for the record array and 859 for the node array)) and to choose the two shear masks by polarity matching during the run. Under H2 this run fits the setup budget of 867,810 bytes (above, temporary and final body images included; the offline run needs neither the final body image nor the retained arrays).
The datum carried from one candidate to the next in the search for B1 is the best eligible triple so far (counter, size, Z: 24 bytes), and no survivor list is kept; the measurement sample and the allocator grids keep only running summaries (counts and sums by Z; the zero-move settings of one candidate), a few KiB. With the code and data of stage 1 and these summaries under 64 KiB, the peak of the sequential procedure is below 867,810 + 5,475 + 65,536 + 24 = 938,845 bytes, below 2^20 = 1,048,576 bytes, under H2 like the other storage.
The author's earlier runs executed the same two stages on many processes in parallel; the procedure above is their sequential composition (the same candidate set and the same selection rule), and a run of it with the stages connected by a pipe and no intermediate file, over the pass W14 = 1586 (2^32 counters, 1,061 builds), returned B1 with 43,346 records; the next-lowest record counts of that pass, 43,358 (three builds) and 43,361 (two), fail the allocator. No collision, near-collision or precomputed collision data is stored.

## 4. Success probability

Heuristic H1 (model premise, Section 5). Let F be a uniformly random function from 256-bit values to 256-bit values and N = 2^256. Write A_F for the procedure with every evaluation of g replaced by an evaluation of F (lazy sampling), and P_F for its success probability over the fresh word r and over F. H1 states that the probability that the single attempt succeeds on the fixed target is at least P_F. The premise compares two success events; it is not a statement about the entropy of r or about the target as a random object, and it is declared, not proved. Lemma 2 below is a theorem about F with no premise: its inputs are Lemma 1 (a statement about g itself) and the lazy-sampling facts of Step 1 (statements about F, exact for the adaptive choices of the program: which trails finish, are cut or abort depend on earlier outputs). H1 enters only in the passage from A_F to the real attempt; its clause (d) (Section 5) says that g has the collision hazard that F has by construction. The numbers below are printed by `python3 bssha.py --details` (the function `_lossq`); the probability-certificate unit below recomputes them with its own copy.

Lemma 1 (a statement about g itself, no premise). A pair x != y of evaluated inputs on two different finished trails with g(x) = g(y) is output: both trails continue identically from g(x), so they end at the same DP with the same key and
when both trails have length <= cr, pass 1 of step 6 records every D-th point of each walk and the terminal lengths l0, l1 <= cr, and pass 2 aligns the longer walk via its checkpoints and binary-searches the floor(min(l0, l1) / D) + 1 checkpoint intervals (at most 16 probes of < D steps) before stepping the two walks together for at most D steps to the first merge pair, found within cr + 17 D batches. The returned pair satisfies g(x) = g(y) with x != y, so f(x) = f(y); the recovery checks equality before it returns.
The key determines F because F < 2135 < 2^12 and the low 12 key bits hold F. Equal keys of two DPs can differ only above bit 157. The lanes do not interact.
The stage-1 test loses no event. A 48-bit key match without a merge ends the run; its probability and one recovery are charged.

Lemma 2 (for the random function F; no premise). Let LANES = 256, B batches, Q = 256 B evaluations, N = 2^256, theta = Tp / 2^122 = 1 / L, c = ceil(48 L), cr = ceil((1273/100) L), S = 2^48, M = c + S, N' = (1 - theta) N, q = Q / L = 136144.7137, tmax = 138,297, and CMAX = 7. Let Pi_m = product from i = 0 to m - 1 of (1 - i/N'), PP = Q(Q - 1)/(2N'), and H = (Q(Q - 1)/2 + 2^18 Q)/N'. Let k = 138902 be the least integer with e^-q (e q / k)^k <= 2^-40, n2 = k + 263, p = e^(-c/L), and p2 = e^(-(c-1)/L) (1 + (c - 1) theta / (1 - theta)). Let F be uniformly random on 256-bit values and P_F the success probability when every evaluation of g is replaced by lazy sampling from F. Then
    P_F >= 1 - P_coll - P_delay - P_own - P_long - P_age - P_rec - P_dist - P_cut - 2^-40 - P_key - P_table - P_tiny,
where the component bounds for the present plan have the following approximate values.
These rounded planner values are descriptive; the outward-rounded certificate
below decides feasibility.

| Component | Bound |
| --- | ---: |
| P_rec | 4.03596732910087e-05 |
| cut_halt | 1.45311794334339e-05 |
| delay | 0.00113973114158798 |
| finished_count | 9.09494701772928e-13 |
| key_false_match | 6.51800455100205e-05 |
| misc | 8.07794750226303e-28 |
| no_collision | 0.608729174052162 |
| partner_cut_trail | 6.80405515042588e-20 |
| partner_own_trail | 7.29197341009303e-06 |
| rest_of_path | 3.61960300478834e-06 |
| table_capacity | 1.11330690769682e-07 |
| too_old | 3.4663851251049e-20 |

Step 7 derives every component and proves that the two remaining stage-1 tails fit together inside the charged `2^-90` reserve. the probability-certificate unit below evaluates each component with outward rounding.
The numbers are printed by `python3 bssha.py --details` (the function `_lossq`) and the probability-certificate unit below recomputes the whole bound in exact rationals and 60-digit decimals (`probability_certificate`, outward rounding) and asserts the result >= 0.39: P_F >= 0.390000001000 (the program's float value, planned at the target 0.390000001, is 0.390000001). B is a fixed multiple of 10^21; the certificate proves sufficiency without claiming global minimality. H1 (Section 5) states that the real attempt succeeds at least as often as A_F; H2 separately covers resource accounting.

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

Step 3 (a first collision with a good partner is output). Say that the pair (t, y) with tau = t and V_t = V_y is good when (G1) y is not on the trail of t, (G2) b(y) < b(t), (G3) the trail of y is short, (G4) rho(y) <= B - b(t) and a(t) + rho(y) <= c - 1, (G5) a(t) + rho(y) <= cr - 1 and a(y) + rho(y) <= cr - 1, and that it is undisturbed when no fresh evaluation of the trail of y after t, up to its first DP, is a collision. Claim. On a good undisturbed pair, if the run does not halt early (eighth cut, table full, stage-1 budget, key false match, recovery cap) and is outside E1 and E2, the program outputs a pair. Proof. Let X and Y be the trails of t and y. The input of X after t is V_t = V_y, the input of Y after y, so the evaluations that X performs after t are the evaluations Y performs after y, the j-th of them in batch b(t) + j for X and in batch b(y) + j for Y (Y does not restart before its DP, because its trail is short, hence never cut, and its first DP is the (rho(y))-th evaluation after y). By (G2) Y evaluates each of them strictly before X, so X only repeats points. Undisturbed, Y reaches its DP first and stores the key; X later repeats it before any cut. By (G5) both trails have length <= cr, so pass 1 reaches both DPs and pass 2 returns the distinct predecessor pair. QED.

Step 4 (the pairs that are not good, and the disturbance). Let W(t, y) be the event (tau = t, V_t = V_y) with xi_t = xi_y = 0 and work on N1 <= k - 1 outside E1 and E2. By Step 2, P(W(t, y) | xi) <= Pi_(t-1) / ((1 - kQ/N') N') <= 1 / ((1 - kQ/N') N'), and sum over t of P(W(t, y) | xi) is at most the sum over t of 1 / N', so at most Q / N'. A pair that is not good fails one of the following; each failure is bounded by the expected number of pairs of that kind times the hazard.
(a) (G1) fails: y is among the a(t) earlier evaluations of the trail of t; a(t) is at most g(t), the number of consecutive 0 coins just before t on its lane (g(t) as in Step 6 (ii)), E g(t) <= sum over i >= 1 of (1 - theta)^i <= L - 1, so the failure has probability at most Q L / N' = P_own.
(b) (G2) fails: y is in the batch of t before t, at most 255 pairs per t: 255 Q / N' (charged in P_tiny).
(c) (G3) fails: y is on a long trail. A long trail has at most M evaluations (it is cut at the first slice check at age >= c, or finishes before), a y has at most Q partners t, and the number of long trails is at most the number of successes of the scan of Step 6 (i) (disjoint windows of c coins 0), with expectation at most p (q + 256) / (1 - p) there: M Q p (q + 256) / ((1 - p) N') = P_long.
(d) (G4) fails. rho(y) > B - b(t) means that the B - b(t) coins after y on its lane are all 0 (they lie in the batches b(y) + 1, ..., b(y) + B - b(t) <= B, inside the run), probability (1 - theta)^(B - b(t)) <= e^(-theta (B - b(t))) for each y. By Step 2 the pairs (t, y) with y < t contribute at most sum over t of (t - 1) Pi_(t-1) / ((1 - kQ/N') N') e^(-theta (B - b(t))), and (t - 1) Pi_(t-1) / N' = Pi_(t-1) - Pi_t, so, with b(t) <= ceil(b / 256) for t <= b and the sum of Pi_(t-1) - Pi_t over t in (a, b] equal to Pi_a - Pi_b, at most (1 - kQ/N')^-1 sum over the bins (a, b] (Pi_a - Pi_b) e^(-theta (B - ceil(b / 256))) = P_delay (the bins and the enclosures of Pi are in the probability-certificate unit below). The second part, a(t) + rho(y) >= c: a(t) <= g(t) and rho(y) >= 1, so it requires g(t) + (rho(y) - 1) >= c - 1. If t and y are on different lanes the two coin sets are disjoint and g(t), rho(y) - 1 are dominated by independent geometric variables with values in 0, 1, 2, ...; the sum of two such variables is at least c - 1 only if a single i.i.d. sequence of coins has at most one 1 among its first c coins, hence among its first c - 1 coins: probability at most (1 - theta)^(c-1) + (c - 1) theta (1 - theta)^(c-2) <= p2. If they are on the same lane and (G1) and (G3) hold, y is on an earlier trail of the lane that is short, so it ended with a 1 before the start of the trail of t, and the two coin sets (those of rho(y) up to that 1, those of g(t) after it) are disjoint: the same bound. At most Q (Q - 1) / 2 pairs, each with hazard at most 1 / N': PP p2 = P_age.
(e) Disturbance. For a good pair let r' be the number of evaluations of the lane of y with index > t up to and including the first with xi = 1; the coins there are independent of F_t (L5, t is a stopping time) and r' is dominated by a geometric variable of mean L. The evaluations of Y after t and before its DP are at most r' fresh evaluations, each a collision with conditional probability at most (Q + 2^18) / N' given the history (L1; the last one, a DP-valued evaluation, is covered by E2, and counting it here only overcounts). For this bound W(t, y) is taken without the restriction to N1 <= k - 1 and outside E1, E2: it is the event (tau = t, V_t = V_y), which is F_t-measurable, so P(W(t, y) and disturbed) <= P(W(t, y)) L (Q + 2^18) / N'; the events W(t, y) for different (t, y) are disjoint (the values V_y are distinct before tau), so the sum of P(W(t, y)) is at most P(tau <= Q) <= sum over t of (t - 1)/N' = PP: PP L (Q + 2^18) / N' = P_dist.
(f) (G5) fails. The first part, a(t) + rho(y) >= cr, is the second part of (d) with cr in place of c: probability at most p2(cr) = e^(-(cr-1)/L) (1 + (cr - 1) theta / (1 - theta)) per pair. The second part, a(y) + rho(y) >= cr: the g(y) coins 0 before y, the coin of y and the rho(y) - 1 coins 0 after it form a run of 0s of length at least cr among coins disjoint and dominated by independent geometric variables, so the probability is again at most p2(cr). At most Q (Q - 1) / 2 pairs, each with hazard at most 1 / N': 2 PP p2(cr) <= P_rec (cr = ceil(12.73 L), and p2(cr) <= p2(12.73 L)). The union bound runs over all Q (Q - 1) / 2 pairs, so it covers every collision pair, in particular the pair behind the first detected key match, not only the first collision.

Step 5 (the sum). With P(tau <= Q, N1 <= k - 1) >= 1 - Pi_(Q-k+1) - 2^-40 and the failure bounds above (including the recovery-cap failure (f), P_rec), the early halts are charged in Step 6 (eighth cut) and Step 7 (table full, key false match, stage-1 budget, recovery cap).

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
- S: the inputs of T before and at t are a(t) + 1 <= g(t) + 1 values; the bound is `Q L / N' = 7.291973410093e-06`.
- X: the same-lane and different-lane geometric-tail calculation gives `E_X <= (Q L/N') exp(-(c-2)/(2L)) (2+(c-1)/L) + PP p2`.
- J2a: two collisions, t (joining onto e') and t' on T' at a position in [e', f'(e')). If t' < t: for a given t', the e' with t' in [e', f'(e')) on the same lane are at most g(t') + 1, so the targets of t are at most the sum over collisions t' < t of g(t') + 1, and E_J2a1 <= Q L H / N'. If t' > t: the positions in the windows [e', f'(e')) of earlier joining targets number at most the sum of sigma(e') over collisions t, with expectation at most L Q (Q - 1) / (2 N') (E sigma = L), and each such position is a collision with probability at most (Q + 2^18) / N': E_J2a2 <= (Q + 2^18) L Q (Q - 1) / (2 N'^2). E_J2a <= E_J2a1 + E_J2a2.
- J2b: P(e' lies in a run of 0s of length >= c) <= (1 - theta) p2 (the 0s before and after e' are dominated by two independent geometric variables), so E_J2b <= PP (1 - theta) p2.
- Y: P(g(t'') >= c - 1) <= (1 - theta)^(c - 1) <= e^(-(c-1)/L), times the collision hazard summed over t'': E_Y <= e^(-(c-1)/L) H.
Combining the fresh tail with the same S, X, J2a, J2b, and Y root-event bounds gives `P_cut = 1.453117943343e-05`. There is no cut-count premise.

Step 7 (the early halts and residual events). The early halts are the eighth cut, table full, key false match, stage-1 budget, or recovery failure.

Table capacity and key matches. Outside `P_60`, fewer than 60 collisions occur. The number of finished trails is then at most `N1 + 59`, so filling `tmax` entries requires `N1 >= tmax - 59`. The Chernoff bound is `P_table = 1.113306907697e-07`. A false 48-bit key match costs `P_key = 6.518004551002e-05`, using key space `2^36 * 2135`.

Sixty collisions. At a fresh evaluation t, the collision probability is at most `(t - 1 + 2^18) / N'`. For `w = e^5`, multiplication of the conditional moment bounds gives

```text
E[w^C] <= exp((w - 1) H),
P(C >= 60) <= exp(-300 + (e^5 - 1) H)
             = P_60 = 3.092982542746e-99.
```

Stage-1 budget. Let `eta_t` mark that the low 20 bits of the independent uniform value `V_t` are zero, and let `mu2 = Q / 2^20 = 323342253978027099609375000000000`. Fresh stage-1 hits are at most `sum eta_t`, which is `Binomial(Q, 2^-20)`. The multiplicative Chernoff bound gives

```text
P(fresh hits > 1.5 mu2) <= exp(-0.108 mu2)
                            = exp(-34920963429626926757812500000000)
                            < exp(-1000).
```

Repeated-hit partition. Work on `N1 <= k - 1` outside E1 and E2, as in Steps 2 through 6. Outside `P_60`, fewer than 60 fresh collisions occur, so there are at most 60 maximal replay windows. A replay window starts after a trail joins a previously evaluated orbit and ends at its next DP, cut, or halt. Split these windows into non-simple and simple windows according to whether an input repeats before the terminal DP.

Non-simple replay lemma. A non-simple replay is contained in the root-event union `S union X union J2a union J2b union Y` already charged inside `P_cut`. To see this, choose the non-simple replay whose first joining collision t is earliest, and call its target e'. If e' is on the trail of t, event S holds. Otherwise use the target trail T' from Step 6 (ii). If `a(t) + sigma(e') >= c`, event X holds. If T' has a fresh collision between e' and `f'(e')`, event J2a holds. Assume neither event occurs. If T' evaluates the segment from e' through `f'(e')` freshly, T replays that distinct segment and reaches its DP before age c. That contradicts non-simplicity. The observed non-simple replay occurs before the run ends, so T' either is cut before `f'(e')` or has a nonfresh evaluation before e'. In the first case, an all-zero run of length c through e' gives J2b. If the trail was already nonfresh, take its first earlier joining collision. At age at least `c - 1`, that collision gives Y. Below age `c - 1`, if T' is cut before the downstream repeat, then T' is a nonfresh cut trail in `K_B`, and Step 6 (ii) gives S, X, J2a, J2b, or Y. If T' is not cut before the observed repeat, its replay follows the same DP-free suffix to that repeated input, so it is an earlier non-simple replay, contrary to the choice of t. This is the same exhaustive descent used in Step 6 (ii), with non-simplicity replacing the assumption that T is cut. A DP-free cycle is the direct special case: the collision that closes it is S when it closes on the same trail, and otherwise the descent gives X, J2a, J2b, or Y. The cycle contains no DP because the first traversal would have ended there. Step 6 bounds the occurrence of each root event, not only the final cut halt, so this use adds no second charge.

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
         = 44003803880147324310981212137.1814164253236237371706080936417
         > 1000.
```

the probability-certificate unit below evaluates `A_replay` downward and charges the outward upper bound `P_replay-simple < exp(-1000)`. It also checks

```text
240 M = 28688911496847270924380167267346519280
      <= 339048927307263744000000000000000000000 = Q.
```

Outside the root-event union and the new `P_replay-simple` term, each of the 60 replay windows has at most `2 M / 2^20` hits. Thus the repeated hits are at most `120 M / 2^20 <= mu2 / 2`. Together with at most `1.5 mu2` fresh hits, this is at most `2 mu2`, below `e2max = 2 mu2 + 64`. The residual probability of the stage-1 budget halt is below `P_stage-fresh + P_replay-simple < 2 exp(-1000)`, in addition to `P_60` and the root-event union already charged in `P_cut`.

Recovery and the three small structural events. A recovery without a pair comes from a false key match, already charged by `P_key`, or from one of the fewer than `2^18` starts lying on an evaluated trail. The latter event is `P_start = Q 2^18 / N = 7.675795694288e-34`. Outside those events, Lemma 1 returns a pair within `cr + 17 D` calls (when both trails have length <= cr; longer colliding trails are charged in `P_rec`). A repeated DP-valued output costs `P_DP-repeat = k^2 L / N' = 4.149537557375e-34`. A partner in the same batch costs `P_same-batch = 255 Q / N' = 7.466613395856e-37`.

The outward-rounded certificate computes this subtotal and verifies the complete residual reserve. It adds `P_stage-fresh` and the new `P_replay-simple` term to `residual_actual`; each is below `exp(-1000)`. The total fits inside the charged `2^-90 = 8.077936e-28` reserve. The certificate uses outward rounding for every exponential and rational term, so it needs no probabilistic rounding allowance. This proves the lemma. QED.
The outward-rounded certificate gives `P_F >= 0.390000001000000281041515392568987624592637253119112594957182 >= 0.39`.


## 5. H1 and its scope

H1 is the predecessor's four-clause random-function comparison. It states that
this fixed SHA-256 attempt succeeds at least as often as the same bounded
algorithm using a uniformly random function. The clauses concern fresh-output
independence and collision hazard, random-mapping counter-start iterates, DP
probability `2135/2^122`, and the conditional collision hazard under adaptive
history and later DP flags. No differential property is assumed.

The original random-function proof is retained above with the new parameters.
It now applies to B=1324409872293999000000000000000000000 batches, Q=339048927307263744000000000000000000000 evaluations,
and L=5316911983139663491615228241121378304/2135. Packing is injective, the slot scan retains increasing trail
order and first-match selection, and recovery retains the first predecessor pair.
Code reuse changes no search event. The attempt's four terminal failure bounds
and recovery-cap bound are recomputed, not copied from the older numerical plan.

The 60-digit outward-rounded certificate gives
`P_F >= 0.390000001000000281041515392568987624592637253119112594957182` and checks the residual reserve explicitly.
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
the 1,279-record controller allowance, per-hit/event/slice/cut handler bounds,
the fixed setup and radix setup charges, emitter fuel conversion, preprocessing
search envelopes, and all code, register, table, checkpoint and temporary storage.
The resulting conditional bounds are N=57485589807379550215526544960902278890387 word operations,
time_log2=123.90048 and peak memory 1,048,576 bytes.

The support consists of the emitted body/table/recovery records, explicit
layouts, integer ledger and retained source-level envelope derivations. The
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
43,346-record stream, scalar walk, inverse encoding, chained batches, rolled
recovery, and complete three-block digests. The native interpreter additionally
checks arithmetic against Python integers, every packed-table boundary,
increasing first-match order, persistent recovery registers, and the DP screen.

One common acceptance gate runs the construction and twelve actual
instruction/control mutants. The mutants alter digit encoding, lookup index
direction, a packed shift, the radix, a checkpoint address, stride arithmetic,
the post-recovery branch, returned predecessors, the handoff position, a constant
register binding, a required zero clear, or the chained-call limb masks. Each mutated program fails the same
semantic or lifetime checks passed by the unmutated program. Truncation,
corruption, and legitimate early halts are separate negative controls.

Unified-arena tests run actual search-to-recovery transitions. A synthetic map
keeps the search live until a genuine key match, then recovery writes through
memory that held the search body. Tests also cover every terminal path, the last
checkpoint record, retained-code boundaries, dead-body/decoder fetches, and
capture of seed and trail IDs. A 100-call persistent chain checks each native
paired step against the scalar walk, including fresh probe inputs. Full-width
controls execute two arena body batches and force an actual native matched-key
handoff while rejecting calls to a detached engine. Independent retained leader search and recovery
check candidate order, counters, and returned pairs at width 16.

The ledger, probability certificate and native-image checks are also
participant-run. Section 3.3 reports the predecessor's emitter measurement, which was not
repeated for the edited emitter. None of these results is an organizer-authenticated execution or an
independent validation of every H2 accounting envelope.

The organizer executes only the two declared experiments below, with repeated
isolated requests and independent complete-digest checking of returned pairs.
`bssha-n16` uses the complete three-block digest projected to 16 bits, with the
original bounded seven-batch plan. It now uses the packed table and physical
arena. Batching eight independent trials at a time limits organizer host memory;
it changes no trial's inputs or ordering. `proj-k0-w256` retains the three source
types and complete-digest low-16 check. The organizer recomputes every returned
event. Neither experiment supplies a full-width probability estimate or changes
the score. Persistent-state and mutation tests are deterministic correctness checks.

Both experiments execute only the trials whose index is below 32; the program returns two
nulls for every other trial. The organizer's limit is 20 s per run and its host can be heavily
loaded, so the experiment programs are kept short. The organizer checks the returned events of
the executed trials as for any other trial, and no evidence beyond those trials is claimed.

The participant checks above were run by the author for this package inside the organizer's
Docker executor (the pinned Python image of the intake, reached through the organizer's standard
intake command on scratch copies of the repository, never directly on a host), executing exactly
the program units of the appendices. `kernel_selftest()` returned True: bounded builder, byte
equality of the independent builder, boundary test, scalar walk against the netlist on 2,560
lanes, chained batches, inverse encoding, recovery program, digest network and six width-16
attempts. `acceptance_suite()` passed in seven chunks: the gate with table, persistent recovery
and transitions, arithmetic parity, table boundaries, two full-width arena batches, twelve
mutants all rejected, the negative controls and eight whole-attempt parity cases. The ledger
and the probability certificate gave the numbers of Sections 3.2 and 4. The digests of 40
messages M(x) of 128 bytes computed by the program agree with an independent SHA-256
implementation with 40 steps on each block, `CV1` equals the independent compression of B1,
and the working state after eight steps of block 2 equals the steered state of Section 1 (checked
for x = 0 and for random x; changing one steering word makes this check fail). These checks execute the 152 NOT records as part
of the 43,346-record body. The edited C emitter source was not run (Section 3.3).

## 7. One-MiB arena and lifetimes

| Byte interval, end excluded | Bytes | Search | Recovery |
| --- | ---: | --- | --- |
| 0..817536 | 817536 | Table, final-word padding, guard | Checkpoints |
| 817536..990920 | 173384 | Body | Checkpoints |
| 990920..993260 | 2340 | Native table routines | Checkpoints |
| 993260..993280 | 20 | Padding | Checkpoints |
| 993280..1001759 | 8479 | Recovery, retained controller allowance and the 64 bytes of B1 | Retained |
| 1001759..1001760 | 1 | Padding/alignment | Alignment |
| 1001760..1018144 | 16384 | Plane copy and birth words | Retained allocation |
| 1018144..1020192 | 2048 | Trail IDs and scalars | Recovery arrays |
| 1020192..1048576 | 28384 | 887 registers | Same register file |

The arena's code is 184,203 bytes: the body (173,384), the native table routines (2,340) and the retained region
of 8,479 bytes (404*5 + 1279*5 + 64: recovery records, the 1,279-record controller allowance of H2 and B1). The ledger's
code row (Section 3) is 184,193 bytes because it counts 1,277 controller records (the 20-operation filter, the three loop
operations and 1,254 handler, setup and recovery-controller records; 8,469 retained bytes) where the arena keeps the 1,279
of the generic 22-operation filter; the 10 bytes of the two further records are part of the ledger's 31 bytes of padding
(20 before the retained region and 11 after it), which leaves 21 bytes (20 and 1) in the arena. Both views add up to the
same 1,048,576 bytes. Both search and recovery peak at
exactly 1,048,576 bytes. The 993,280-byte recovery pool has 15,520 records of
64 bytes. The table, body, and table routines are reused only after setup has
exited and a matched-key handler has captured r, t0, and t1 in retained registers.
The recovery array is then reinitialized. All recovery exits are terminal, so no
path resumes a body or decoder fetch. `Arena` enforces these phases in execution.
The main table and checkpoint pool are never added as simultaneous allocations.

Memory has no direct scoring credit below one MiB. The benefit comes from more
table entries, a larger recovery checkpoint capacity, and the re-optimized plan.
The native prices and legacy handler/setup/storage envelopes remain subject to
H2. Python interpreter objects and participant test instrumentation are
not proposed as the priced implementation.

## 8. Attribution and source binding

The immediate dependency is f7cac32e-79e4-4861-bef5-5bb30f54c579 (the author's live R40 entry, claim 123.90390), a
credited derivative of 854b9966-59f5-4949-a688-de3c502ea9c6 (the author's, claim 123.90513), which is a credited derivative of
ca766f22-590b-42b9-9999-a51de66a7aab, itself a credited derivative of a531b41b-1771-4cdb-99e0-f2d6ed1a725b and of
de42b4cc-7d45-4f4d-85bd-65fd00fad5aa. The changes of this package are stated relative to the
source of ca766f22 (the predecessor of Sections 3 and 3.3), as in the earlier entries. Their material lineage is retained in the accompanying
dependency declaration. No publication, contribution, or independence relationship is inferred
from a matching name. The public submission note identifies the reused components.

The dependency declaration of this package contains the immediate source, its predecessors, and
entries of the predecessor's published declaration, at most 20 entries in total:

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
- `a74a20c8-3a52-4742-8970-e20dc0ad8b76`
- `b3f10279-3fa4-4d7b-9011-3faa2ae352c8`
- `bfcaad61-9487-4edb-8778-b5408e713d01`
- `c83bda97-88bb-4125-b581-5b76c6c7de6a`
- `d22ae1b2-2368-460a-b6d4-1e5e37ceb735`
- `e7631f7c-9d3e-489d-b7fc-6baac3a2ed45`
- `f7b1dea4-2883-45d6-9c0c-89a5d4ad1b1a`
- `fb8a3bce-1839-4b9a-ab67-76670b4a05c9`
- `ff37a322-c5e7-4656-bb89-02f1a5d0e213`

The entries `95263e47-d61b-43a6-bb46-30ced2488280` (0xplemonade, SHA-256 round 64, an
86,782-record bit-sliced search of another round count), `26d9ad0b-e6f1-4370-abb4-b36aa97ab9e6` and `1f18d544-cd04-4177-8739-fad19d55a98a`
(mpjunior92, round ports of the fused kernel to other round counts) of the predecessor's declaration are credited here and in the note but
not declared: their material is the kernel of other round counts, which this round-40 package does not
reuse, and the declaration stays within the limit of 20 entries.

Publication and same-benchmark membership were checked in the public standings data of the
Pareto benchmark downloaded for this work. Declared references are not described as verified
attribution edges.

The pinned source of the immediate dependency, its `experiments/bssha.py`, has SHA-256
`069f80d4b0a304e6ddf28c8731152c11295ae11be939f4aac173eccd145fa4ec`; that of 854b9966 has SHA-256
`150acbe713883c4634602109945e779dc4f081a3f222a8af672cdbb5e8ef0b1e` and that of the predecessor ca766f22 has SHA-256
`f6b4f417b8e1fbc75288bede5642386a7623f52adc146365e5d94fe7c56c5183`. The program of this
package, `experiments/bssha.py`, has SHA-256 `b9870bbb4dade99cd6d2c0394353b8d491ebb52282cffb30a1f4add9f317108b`; it consists of the loader, the
hash-checked compressed helper units and the command-line entry points of the predecessor. The
predecessor's stage-1 specialization is kept inside the base unit, and its four-edit peephole
wrapper is removed. To fit the organizer's 64-KiB source-view limit, some helper units are
losslessly compressed, checked by SHA-256, and loaded into the same module. This is
organizer-test packaging only. It adds no decompression to the native attack. The full plaintext
of every loaded unit, of the embedded C emitter and of the live controller follows in the
appendices.

Edits of the program units relative to the predecessor ca766f22; every other line is identical (f7cac32e and 854b9966 carry these edits, except the constants of their own B1).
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

Edits of this package relative to the immediate dependency f7cac32e (the rule and the NOT record of Section 9, the enlarged emitter bounds, and the constants of the new B1). Against the published files of f7cac32e, `base` differs in 23 lines (30 in this package), `arena` in 4, `control.py` in 3 and `acceptance` in 2; `native`, `probability` and `recovery_native` are byte-identical.
`base`: `_t1hg` implements the rule and `_net_u` creates the two lists `nf` and `ng`; the builders accept the gate kind `n`
(the NOT record: operation code 6 in `BoundedEmitter.emit` and `_alloc`, value 3 of the two-bit field in the stream);
`BoundedEmitter.run` counts NOT records among the XOR records and includes them in the register top; `_encode_body`,
`bounded_check`, `assemble`, `Prog.run` and `Prog.compile` map the record kind (as `~`); `kernel_selftest` accepts it;
`WASM_RUN_OPERATORS` is 99,747,938 and `WASM_EMITTER_INSTR` is 10,708; the embedded C source is the one of Section 3.3.
`arena`: the body decoder executes the value 3 of the operation field as the complement of the source plane and the body image maps
the record kind. `control` and `acceptance`: the mapping of record kinds used for the stream encoding. In `experiments/bssha.py` the predecessor's four-edit peephole
wrapper around the builder is removed.

## 9. The covering rule and the NOT record

This section is new in this package. Its subject is the circuit of the walk, not the walk: f(x) is the same function of x as in
Section 1, and g = f XOR q differs from the walk of the earlier entries only through the constants of B1 and the polarity mask q.

9.1 Polarity in the builder. A signal of the builder is a pair (node, tag): the node is a plane computed or read by one record, and the
logical value of the signal is that plane XOR the tag, an all-zero or all-one word. XOR of two signals emits at most one record whatever the tags (none when the builder's cancellation or common-subexpression table finds the result), and
its tag is the XOR of the tags. AND of two signals costs one record if their tags are equal (an AND for tags 0, an OR for tags 1, since
a & b = ~(~a | ~b)); if the tags differ the predecessor's builder spends a second record (an AND and an XOR). The additions of the builder
(the full-adder column, the three-operand column and the constant columns of the predecessor's generic builder) have one form for each tag pattern of their operands and all forms have the same number of records,
and the Maj of a round has two equal-cost forms, one of which always has equal tags (the predecessor's `mb`). The AND whose tags the builder does not control is
the one of Ch(e, f, g) = g ^ (e & (f ^ g)) in `_t1hg`, which combines the stored plane of e_j with the plane of f_j ^ g_j: when tag(e_j) differs from
tag(f_j) XOR tag(g_j) the predecessor spends one more record. For the B1 of this package the builder without the rule emits 43,498 gates (the author's measurement with a C++ model of the builder, which was not run in the executor for this B1 without the rule; the gate, node and call counts and the stream hash of the model agreed with the Python builder run in the executor for the previous entry's B1 without the rule and for this B1 with it).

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
records are counted among the XOR records in the 15 metadata fields of the emitter (33,742 + 152 = 33,894 in the field of the XOR count), and the ledger charges every record of the body once per batch.

9.5 Effect. For the B1 of this package the builder with the rule emits 43,346 records, 152 of them NOT records (273 mismatches: 152 handled by a new NOT record and 121 by a NOT copy of an earlier call), against 43,498 gates without
the rule (the mismatch inventory belongs to the netlist built with the rule; the netlist without it has other tags from the first change on, so the two gate counts are not related record by record). Over 5,000 random prefixes (eight random 32-bit words in place of the steering words) with generic constants and polarity-matched masks the mean number of gates is 43,591 without the rule and 43,455 with it, with standard deviations 15.8 and 11.3 (the author's
measurement). The claim does not use these statistics: it uses the exact body of this package, which `bounded_check` rebuilds and compares with the pinned size,
stream hash and metadata at the start of every declared experiment run (Section 3.3), and which `kernel_selftest`, a participant check of Section 6, rebuilds with the independent builder. The declared experiments execute the body records, through the arena's body decoder or the compiled mirror of the same records, and both implement the NOT record.

9.6 What is not claimed. The C source of the emitter was edited as listed in Section 3.3 and was neither compiled nor run; the equivalence of its added lines with the Python builder rests on their line-by-line correspondence
(the loop of `t1hg` and the two lines of `emit` and `mk` that write the record), and its operator count and static size are covered by the enlarged charges of Section 3.3 under H2, not measured. The rule is greedy and is not claimed to be optimal.

## Appendix: base

SHA-256 `489e956de43440cc48dfd74c9e1e237ed9e5c685adbc921addd0bbf53bbe3598`.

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
GEN_C=__import__('lzma').decompress(__import__('base64').b85decode(b'{Wp48S^xk9=GL@E0stWa5C8xGsBn&k;Aw><RsaAxAR8@j%2G2}dQK7?GASaecaEHE(ib>5DqP!a2_RjGrvU8c<?A_Y=bC$Y1&~*TJ95&Ip4Q0A8mk5g<V&Jgm*Tr1us#%6y;voX^SeSgsc(2p!!cbEguKYmTDUl)`IkRSr*jdw@6C-{lY3t~1#~9w+#1tZN~USFCvm#;gQ+GsBq&w|;^$Na@XP5v75>8~Bg%Vp$(<cmZ8l^YxTc=3hHdUIq**i~FCNI-5bBcMXcNg@263GIvfc`c`wtsE4>k}JjEpV-(wkDCmGM|S@(f?|=2m1^TC^zY95FzDF^vI`;3Kv!vwblLGTUTiboGu1?KQ})oIbqbc=mFuvgM-Cm9?{n-pVIG{r02tg*?29lOgDL5w$3E5t@fQCosndNn@7cfypX{!zR=dsRdRw*P9Tgv3Lscz=xGL3!LB7wVA5N3<RBewH>MN@elS`hexxLbLYWemsgENe0cR)(+t1=ri{Uh9%|qA)0DR!cc~1?3KNY~>_XrWAIR(xqvk3-cdqmNV@M#RB04w%5pvLNuXM@21iPAE7yWs4E$zBMnht(gs7X#ihHh=rxv3!5kKkl9%E7%q&3X#2Iw2*$Y3mI_=w+asVPOnk=Q#Y{BI`2JV$Ycaq7Z($?eqtl<EmO9$=vn<b+2VL(|(_ABtHFBD2DYsOW!TsSkd?+E;$l-b^6Va=b;Kx)Ze93F)wtl3U75ebc?U|58Zp-DvV2JkVr=3`OBmWeckuEC;LG8wn>b9Sb>r+<Qj2`AlccF?|7`#w2J&m<n*MVjUPZ`%9atqUq)o}_QOaErj5EfOCiCKOG600(PaL7=rIs%)-c}8(>Lhi9)Ga|jd(M_kf#a?X1CKLqtvTrfb?>WR=A)%kOZcuX`0SxLSW?a(r*Y=4^VDc6t)PA4LOG@S&Jqn_Bq$Y;~|d*hN1z_k2Oz=a|;`9?yr~X*NG=j*rJj0$?swIxNYoZ>r=u2pB5JhCmLJ-uu?*YUit>&V3B0^NhAc5wFo;x?-J6Jf!^r4fP*80M`>W&_p)DFwRpOI-8;QLgMc{Qt#mx^%TPKWF}eJ+cfyOY<83koKF{AX86`M^&n7LWy(LQ0ZNdV>DDijTLa)y<B0yRuvli+EE9?6@X=(-l%-U3{8P*rcRY`zEq=IyQ-1hZn;s)mRjow;Mil4XT)*(@Ln{l5XM21OUQH=_E8(%0FiNlI?T9h^P?<$N=cbz<S(|aFyA}n_D{F2qc^Ffw2lg_L9jW8`%BhNTtgsSCWmr@%>@${{4?^&B-D%~;f+i-nsO)0sp&2|d>^dD;o%=x90;F0B89}lb_C)*P-+XeB_M{t&76RD4S8MBS9r^I1kMIzBfiRA=KTasHIsWG<7rDbL223~r#C-69j-xVUg=kzMkA#8S&gu4hnzHQzwDyh>YHj|9!idRaIpOb~faf;V$6rAb^LEUS@e>g8RV%`xk=^}mDEO_6Xl+D9Yn&wDP8AE)+qpZnzI(_jRpMJ`wx;Wh+nFZ8X(3VZXg=+Tqy~RuJ5L)qiEWsA&U4XKpi19tVQ-Xj3oTrmB%IX>V!TJ8>p1?+Z+R`PcASk8R4dC8pRMTKWq-wXp|928PPgLb@&2ACEJ`k0@gva~#YWRf)0a$GSf;3_^%=CwC`wvCRQOHNah5Dl;i56o~XyOCs*!|u+w=-dE1v>yl1vBQe@r;=E<d{0;&MHP}=fyd4f7cA6^5dxlMf}lVVQdrxQWF}AGvvOm-de*}*uhZ3oO>VnWR6nbcYfZJlE@~=0%OhkCR}2I=4!k-=Wm6=D%i%@FxN#D=%T4F@aT3`B+z0g?+u2w@};+wZbF}%MzUD8f2vR!jw|iQ%L0+b1WxBJLJ)qt0+O?ub#r(p-(Ri&;Da1u+u?(R-=o1SHjIy-)PV-@w_XKEj$R7s`@NXNB3t(stk|YB0MQ4bt;4@^O_TyVmBL8#C4!77G#b(!hO^B&sIJ<zIP)fbi!Y-zB)-Z~du->K;XJvwI9`lS76+8dfhi>u{Zso|*HO<~^>3R(%c0s1ZK0N1tG8qbHku7&-EK%ks(Gj7X7YJmZYrFt4YznAtfpDv0#o-NbsD1`784SXpgkEcFRpA@MPNn@d?Rk(tR%iVAR3-Q^7H1wvO;LS;_D8Q&#Dz4eu+EqHgqHLgw1}2qcK>%#q_8#LNk!8^?1JQSG-xBJxA5_K>0$FRkZ`VmD{;_H+P_>JKlre=7rf?95~R0NTt1Xao`uOqN@FyNQ#Y!mG7<s!QRaqSF3~=$QVY9_(JGPhzwU7uf>$1_LZqGN+6B+1dD))q2Qti@N73Zn2oW%e1<c@C`;V-Uh?|-Sm0G5dbp5?tC6u2S6+93fYR;3P>)*5V0Brls#czfeqVYz!#Wxnvnww+uVV|Z)G7~8q@EPp6S9rOpYE)Ng48L7?3|DRYddmiUz7Q>u{}MI9=*TEfC^TRX3D&yuk~z^h_9ARd7w#3P7%TOAeSKT{|o7hz&iN_NbIxNnX(4xn^q<;Klw2<%5a3Mf8UkaoCyvTJ)2)-@C{9zb<@qwyw71f*tC3vv+xi5fG=L+FvE_>@#Pv-p_83RQq~Ybt+jL&(pH+TL?mLd)12F8sm`ZjlL1JgWsv04Be?=;TKiv9JsbgK201qFHLSdq_c~GFU}4yVsyl4UiXs%Ep;>Y7Qma6$H(On=a1al4S^(Kuu<PV|I~@^+NmmW5UbbBt%Cs_x>O<fKWN2-u;fbiYoQ&ry?5JtxH=I}-==Vuy>)~F+3H}Oxr`~r7q{lFM*I<RXhNIpNK1F&lbavpXc->|h!J+S$c8L|=44OkkB1|dBCec<$BG1CEf@oc9$uLAakf&LT4Vh7$L7>bPdzJIhVEJ`;pFS>K$Qz#*;FhDZU4Me+R_x2BjcTQ<79?8nOjS8A;z7Yo;SBdj>D)gWPjxH{DtJ}6?(cNFb$p@j1*ev7^m+vI?yAxg9+AjF$vf(i1V|fkt~|z3<tyl}P^c$~{y5B8co1%n!ypX}e?L~$#641a6ZKC`^DUBoXttB{b)VwI8?l_?Uzv5JPwZNzO_+Ulj_B8XrOAUJ_b`UprW9rGo1IQQBeZZH$PAUV{C7aF>{#?2@>c+{yE^qYKLN8(p%Td=TNU`RF%X4@3LHC$icgrG6lWNQX>>S(B<j)#uugu|Y)TJa&@WXnfWyL)4eZ01V1qlWozm;ysjl#=V)g{<`4Z#FD(D9=ek!_Rej>+u-93~xGMo8QlR?J#3q9vdZ5UKn(3B0MaTv(FQKukPOApUi{OsOUiGLTSi@GEGSg4b;5?bwU_}klwY)4-h6~!=PEoq*R^PV?H^%k6_!XfJBrD#k>oKQ)&eBXF{K2S|m2ebhr@b8+Z(MX^K9WmE9-5Hy%r7i@H^&Go1q`H$t)J?+m{>yvd{BkS@!f?hHUHndiA}o+1rmQ%S#rs7{_2c3WTXuO`C~qC`w|P<v)cPRbSk=3zx^)oHTty)SNb$2+k_4#U8zsstnM>IV!o%<s>vXX;0MwLV8)-6PrLXRcw=%zowjiwLF2T|#yj1pIS<DQiAsT6n+3%FJ;^~Fx1|io^=JT(Cw5Xhf)Q?8bT3TD^f|i7*tY6(KvP~?9qC~lK5Z7PA`0YjUmmGHNpte<i%wvG^nEs6Vb2S+Ak!@N&%?Q!(&*J6CA2NfHLHhg;VVZ7cf5TJpa9?%HbJn7}tB*9h=KuhzTRjtDa|Helbt`U%H9nhgOlUdh?p-<-%I#g^-zGpvHy4WB77du4aD#e{HMwjm0>@-s;D;cEmgsy_H467i-66WRvqknVhS-RNeFBY=_4)Dgs=ximkVAxsYXa6uw<re<Sgss_vqWr|z^0Jt{*dmS^Nd{x14I(|THf%wK{RwZ^qiI7@oTm~KKv@mP}wZ@01|b<#BiLQze2>70r)MA4|2uxT?}z5o#-;Nn%(giDqpQ?jF<faV<1z0Jfx%BcJFp@8w|c9QX(wyId(D&FKC0tjk(92JQ8`8S<)E3^>D*$)#i!?vX)H)z+;MJ|1IXc(yJnmzFSL6^lz#$7*c?2g3{b4tBv_ZluRkMVq6|%S~t}vH!x%=p7>n7K9bg|pCNRp-AI>B{#q)d1qz`PO`&_zY?w&Q2TqN42t*67QDg<V!VAkrLKbkjDIYEev@vFC<TwHml%cZF`n!JYRWj=;>h^@@#PDMguruBzCO=t%cbO*(Tl+&|m?Rx@uN{w>dNdSVpP-{J6-<wm+3Ru073AHT3Sx*$j!Jr%>G-Bh1r)8SI%rZ(Fk9w82e$nb{u1OhK`>QN9Rhsr#U4k6buOnnGSrWOcRX0h@D68oh-%N&CbQZFL5@*KxyvQ|OZ(ABxH7BO+h)%}$d^GN{4vqP-l<v?+_>r#Vx}pK6&hKsT%*eW*S&<l6T(xICCU$!@v}oN;8!Zqo3@x(N?BzlMEknF<3ncy-~>Qmy5FoAsh=aC9*)D5;Ci4|Gj_|^^(aI4BH7QgFPd?8BygpCv_Xx)V*NjTiRAJbCdJ>ws-%-2^}$|($esc0?8YL?+udR?Kb%S6KvGW6LXeEB#YtpCG+eBGFfZe{HoF|$$c1sR?jWCT*l*?JcNt%0LnS{Mmy0u)bctPiV01E?!6|uojuh6x2AuE^X!C1Ye!?lMJ1AJdZ#AiA1CLP=T*>ToGUpda_bH#j^(<hdIgpgD$3QJLW^)ofmC=Y0+`IGljud9fQKxo@{JLJrfqvfqw9X9ucPmSi2I7Z_FR!0Z#t$6YhSZV5&4eY#FjdrdOV-R3tRcOJL}zRB92yR}(>ID#FFyrUsqitgqlK5s*=rO(rM`SjpRD7uM2?~wR$&0xup%f8?5^C~3_(-32bgK%-GoiS?H>s<MkP!r!2&hCCw5pbT;=f9;$otWQkTCUp+Bemu~~&UMh|iw_Kk*`Wc9PyMq$M&Yrpxe)9;)B@kXd=NX|&{?6v=*Yrl(W;|WQp&jZqckIH1wv~y}cmi09MHX8VL4pUnOe2TQrP^dI*NEgNhLeg9wmPnsG673$8AoOtSLz|Sc3^3Kh=6D@8ogd2263r8?PI_<R?JARgS*s~Ujl`}e46=uFEe;^j;5SED_@{gcgCzA;)%I34i|g&ZBxz{V1PVqRe;q^OkXX~+>H<bQEBGugC`B({yJ_{ffc(9sBl!#tn{u#bvYCu<)#{tu4Z&V#>_sI39v@H-9L_%A8MKgy2CtZL*p;}1o?PG&KNBg!<MIl-!;_f+Xz=E0t>?=YK<GLC77=PYuoNvjAZp-#w@+wpi1MC{wE)k_6MoX0L6lYb2C2aqX)-pp7U>_-7puIz40wdt0MW)~8rXV}+53|v4JJ1Dgb>XM*$H<h+yM;u^<=zxOJlJqHY{r&>nMJ>M7P9vc4Pcq-7_ZGqipt9F>6p?k{V(L&)Wc4X5F?YY04oxxjd-z4s`b)YSsnGBzemH$xNJo*AZm~;R7EHyu}WV6R)~2L?_L{4wSQR&pldfuql_NLTpaoJ$H2k-#<!QVm*=xIQP%D(3HoeIgd8HGbgcFV12^;PjovNjKyNEn0gu6%P|9hpvBlK8KbQ^r;f2=d9a}IaX<I)q^aphqD?|+>0nJ9G9<oMtcoYO$o}8(Cn)pvIJ~kkI?0F0OaEnazgb?zZHK+jmNzCWskQyrK2qIbJt}D;*<GzIl)mp?Th%=unWXD(>C~eO>s`qw3eOEX1{ZvBn(+to{C<Lga+A}+Sna1IsSdwvJ{K(Pb)(11kKRQ%IGH4!BFTl5Xc{tC;ne{$vvNA+hUIQ~-#|#u8EyWCKYU{j%PGKRcHJ>l<WkT%W7|T;eQ-b!@T@gAY=d_dv^4`RW-`qMkRGUz@M5Xn^>23WLHqrsBvRd~sJBT@-{YP_od##eJtGVf%p_rPF)(;3=&TW7PnyYK5E<t6x~wtQQ1L86&tFEieL6fsqM;5`>CWV_&q2lkj9oZMt@JRXtm!F}6((R12P4-J<y<&?);lLiJ$7JzaE-D3ON;+|t=7bt)O<oz!x%E*W?RwW{PFza%HZ5i4|_&A04&`b!w$gJwZ-tQ?fC=9iZ(Xe0g2Bdr3qhZk*dXGOiqBkR@4xEM60C1u#<&07U8V<<pxS592XMii>F^ezTCVsDLb_joezl$%DotYY>mLJI26K8XAQE_X01?{&Izcdf@^l>z8Sk+Ho9<iqxw7o^<u$k9O3zM(+t-Jkz-J)Y6&{^PNPpB>s=|OIfD*Dh<<K?2N~42j}HPsFV3Hx(JC}>vN2{lAvnysV+B&|DL&hdnk!q%mw#+07Q+Al7{afMR|xnpBKqU`Nr?H;I&DGp`+UoIM5F=J+WURYJdk$Kmi!S#k3m+?Fh&<m{ZNzb`nM}&_2!csRc02=ucBjcX(;)X966g=x$+dT=wv4MJD>0;4asmp5eI&D@mzgLWf}HX07(?wE99g&-%55$&$cQ^swShi&+=LXO%ODRk-M1l|4}pP0ID`HTI2uE!MDFhohw_liz5%tqH<UeGUFP$6VdZiw}!V!Z+xt2*JGsBda)Zc)8%Dc@#5Pn@~P<KN^fo@x+Kin^W?h@^?V{ThKe1h%KjSFohGKmK)V)?WsiiAE`ET6_XL5@$9}&2hT^TB1nA5_LupUtXa9rZrb6@54>KQeZbAS^>VinhjrFbxg7=~?|L_perq(KVfP-5zuj0B0Qjn8fb8b^%5g!j#)r%->^WNNH)sya}#93_v&lMo;qGwg}IXaNYuoVE*)rY%fBHWkBMPa0^7Q1vjq2+_@`WB19dF1zi0=FhK`z!ml2?ZWBHLii~zm+$Rc60oWuM*q)piRZXYYgtd@!h29;8tNi*t1}<-lEW|55p*P6+~#lcs$G+_X#clqNz`uJyS>S3rR7CQ#k1xC{@mS5R^4oEPb)QUx3AOrT>P$udfbM1+ko+S{1FI&w(>}65;uQG~|=+=8hd#^=<od2(`oszm2$FbW)pN-)Lmg)SN#uJV4Q80ckVx@8EWiYsZy}@05d{585=?o7P*#hO~r_pCAUZqW`MitOnP*^P)k3h@U02zZ1V5GU;XM@+Uq+_kT&_ZDpmt9z>h=RPYx+LbQ#)3^#&DI8jZH+aYG}Qg5{<az8>dGy9T#OGUv7sS=f*JK=KslYLL04s)7ijg{%LN0X)WZ~eQap?#N?G~dJ2x1&0ig{yb;>j;RSnn|MBcF?=M(_)^m5BQ&x`#sXLR0O{7D-E7nrtFs!=g_n`$cAjv8QVln1!trKkb~T$dmhPL-WNLLc#lVJ@{XP$noM3n2hr`fyGVTvw~q2Ce8E91ZuhWVy}dkjf{}RzX&?WoZWZ!1Py^9Iu)Z{#DwjH~LQ5=%gcL=weVFYbYgW~?<ZWcTkse6;H0AFd+(pTD1`E8p<eh)1y1u}{?%Ay!f=p?AY7Fez*hIO$rCsq1q>~;A(bG_fmVdAEkjnK<PHcAvO*xeVE9PLlbP!$ph?#{^9X3;2BXCQrP~DP9;^T&pa2UE-_XjKaW&i_HK5fWI2H~?C9BAd&+CKoN)VEIu<QqQM#}=HesuanUNnZsgO1>f$o@g+x=DaiexFC~CqKu25oS`G^1F<o%G?<#9tY-H&r-{rktWjQ_gvZF@!b`x$ZQqZfPua5K$!%kSJ&I{yhA-&&y!H~S!>xf)lwNnhs;JcJ1&w#Y<<K83k~s_w5!9ykm+}*iLU8E2Sgof%5I(sV#iqu!f?S*kE{5g6>~5pBvokyg?!OR;^568VkDUYm=X5HzCc+Y6jw~?|-rKDHf20xOpl+CLFut$v;pxmjAZlp^o96RE>d?TaCI>i@kOLeZKm0H(9io6sDglnqRO(Tjm8<$u-j<5Pi=SKxql$&Yr!<+JrHKjcU?*vgr5ZBBZS0`M$yH3yq9d-eu(87TCN!`19i&W2mG)0ACigWHnivb@iK#Bg16?mbn;XGT7)gqc)D_AXVv*EMfgDTHV9w3c)QKsRk~QbuVF1mMot*g~^K(M^xbweb6iC!~k=xmBQzhz6dV3pV?w<1izom)>V;Wz?a{lr2^Zp$-j^o?@B~r(j9z1J}mVQ+G{<eu}uj*Lq<FSS1JS8<R;kn|`W15T0a4Sq?xI-Hm0?ELMNC;1x%WVe88*n~tjs?oS^H^5uJ;&<4!yH!>X)+l3lVF|i&Jw3*%_%to+!f|OTDe&lf+)D{;1Js4;(^&b%W&iv`l3@t<`d>J;BHVy(Pu1CW2vHqi$OAe>A_%<oI{nK4>>`KP<9?ToaptVqYO#^ARjshsQ3)F1TNr)lHJ)xIHz20YkvSb?dJY9;MIy8Qr=-L2Svn+wpv}={QOjPL{>NA#6Hpy@A-Y*3tCD)@ESM-AN|?LABRsQhnpG1(WWh5ugxUOc|}O`hxJZpgKrjW)y+oWyClbyI02+W3{+kH-DA|9&}Q<`d9Zi5S`t;jkTVb|mcsFGkDMu$&&lo$J?Pd{cup+a;Ao2kM0U7;5zGheUH=$a<@QtYIY3vuKMC-gv(?9-8GzV{Z#O}oi6(jeYgJ3keR>>$#>isD`<NSP%Te&?wh3!%U8@YwO^B(asExbWP)^1x8p*`oOC4s3B&NYswDXg|y?<^h(S=eJPr9yJ$`gD#ux+*Ayp|buuS7X(vYPx48C$U&gUDj|nOwQ$VCIuhzj6yVtQk>Go9dHn($&LKix3ULO_`4Jj^~QGqx$x4l>cWR{GH`ZS0SLCDVFonvo7VbMn@Msc;Z{gq#s&5!ago<FVraXjOY1Sz}=Zoireth)CvR`s*Va;RFFP)sHR7}eglhywO1Apc<$v9MuxL7P5z52qFGCi$-ukN#`umfZhOSMPOYOi-ll<#;&i#wc0P$PRr9U1IL|WoDFJ1N+IRNIfIAHG%K)_wUQi~qe^p3ba`lz;YKLBc-YppB2p)rE*vGAb)k;a+MDoz&$?U;~eJYLyt%<v#kP@^;gD32O__{x=u~NF{+M$h1>islSL6!0R44>3CFSBmJ>ZR-sd>t`CBTEFyG80nwWw+A&WFQ#-a2*J2rERy~j7GvSXJ|d3{WWCGq2RMvUfgtIzA-DZs(*4R%+*r!Q5aO+Tw_^)OJ)TSx6+v;fXQYiBmI31FAfv@w>Kb=GI?)c4dddkiWsaqk+&E+%RrXl#xC{r*RM%_K|*$z1YNmX<s6fxeV{&-lF0fA+h)2Qgc{OWGPAnu6db}A2LWT_S&}J3Yo|i2yy51RdZ#x&xTB74KGLy<_y%y(=aItl52FPB{@Um%C2g{wwt|q)N%D{LIw3F&KvluQ1k8f1sQ2(aztKgJ@u=!=p1H5OnU%0GqERVN#Amz!`=qIo;d$J1O1b4I5G0`5yFL$GM2b&OgBQ4{o}T{sIGlREJR*~C@aV^9rsolK`S6@#hZ^!N%4H9S1wN*59str;2K>k_0{z;cJ9Z_(E$`cS@d!ksA~-rUnn^)-GU9l2O>MlIjHqNwEIJrTh)MSe`*R@|%!vyrdL-9g&AIyHp2YQ?f(z@!NPp#wI*HuI;4rQ8x9X9<2nCw~FmYg;EciGEMi_9(=5D$?p~eYltUXT}bA7v`jW$jhMptfpTICw|_VM-Egim&ee&1JX+miMp2-x&wcgSTtAWHjyudv$`HkWq53>6kY`h8A2L)=|(0>Ej6Vf<;;)H`aBw2ZTmp|a8+3aSeHIKKt4dy$h5AZZ#sOh&wU&4g)H&7@8HLvz1|6n^S?z9hs2hm~Zd>O#guP&hA*M<|P!1)CTrrX4sE;JiNJ3(Xc5W12<7hg8J^y$?kpoDeGjPltsXBZyVU&b>nlNTj&DgBMgj1M-hfo-|iwyid?oi)Vf-6%pYg-=yO|G{bS*+vQqIEqjCaI*qT6%jO|L3FCJqyT+s!i1tV$?GgS{=bW6qtUlS2&^h9hSITIi3}oZ>GPlsQLtkJx6~w<=ec6{Af)eDPKcGxC8CS!pGH#pB#D}r5@0$PiS**p(8Os7eTK14gUb4M-3+eyvoooKdAjna9Z8GK_w8Nb)xPaejt^w4C`rNCt-MYUN*Z*y|X@il0-Pw7{32z4~5QUlC`S{?eqZ6Mw5PsKvo43Md+YLr;O6x-Q^{t6;{Q;1MjqspW&2sYsmR>H2e38cDPV0%?3ttRK%6Gi7;9YR8dE&i)y2?KS<8G8>`wd>eyeilmU+Fct*8R^ISdErj+dP_2Qf+v~W)9CCa>Ltdu&poB6hB4#q+Jg1Cf~{sZR0efQ~HZ;W-$3rV6E2EwO-+<StQ#Ga|;0Ry^Pwy6Q6E2KK^_DTa~<mnTks`v&c6D#`3e@UAcpIEdZYAbz=E|hQk14$8KPFVKb^pCL+7y3lZTZUOlJ@qEel9uk_pD<SpDq?kJNw(y%4{rR=Bw=5^wEwGQ?y#YXW2_PusA6heL@&%!Z8MhN?Bbx?%3b#$`T*B5m8rsZtOcPm?)T!|eq5i3Vw%&CNm&|P2dpnH`bYf?B8N|iYDPOkmRkP~b;=805s-^dJP$|5W^Pt{oVvFGEH<aED%_FziuHNBD}-aYqJyGT+$@gcKGSMa^$TgsnCrlOOK4%)>5%Q%p{L_q93(O-c&#+6cTgE;1+JB~EN-fz$FjzgwTc2UbIeubY1*0uGs59#`r6lOhqr>cXsC*$79DBeg7zLz@}+4y~ke9&ecw|G&-9DF6#d#%$Z%?pf()>t!-?ljZje)D)s``G3-;GPlqsMpDVpT_ASj*^;Pi`;~9CCZuA+8232U2`5eYa5&Dav#+&%rXL_>}v{=OQQ%n+W!4hIY_$Wg8loxbyC39T&rz68(Xu`ysi2DJ1TqWp9vt5c-)U4c6=KnrvTa43P+!YGazd|Tii>&N*lT%5C9=x!ggLauN8%}H8E1lpBnS3S9S=J0yv)fj!T0uhYlS`1^}A(g{c9eS(ujFQ=Tg?c>)dV1}uf*-p<k|pyGzSBp+^_p~{nm_PR7B@Ptx+{p^t2drv1d!n4AG%@5Ct?Ry?N?&8#I`r4sMqmf~);}OuYV&!eHq4%T&gh!D*t)mTEavL{U$UnXA)H@ix>%A`}aBjWpoc2yLO!XF6JtB!o%;pljq5Lb`zs;TD6-=X)g`TW0xrL`T`g!2dv*cLAYx-9#*Nfjnou@$fZ~il6n|RKTLLpy$e0Se9fKbq>A}ZQkS`$^0JjC+o7bhsZO)Zx@P?ue6L>odH{t%GJkD!qUOdx}W4O%T`^cM_ky($V0?b-&Q`I|D)ko4Qci@1iBTxlRxsHR8q#A-onOFveR=l}4+(^J3)IkQAEI<}}YSAa^s^KC2pj*W}a18e_)$@9&E1YmDb!;3PPsN(nAB!PjqjNmdJ1Q-zJNQav>tyOPA<+saOr`b~l37|`m0i9#~`tTYGamZTgWFoz)`bZE4O3-%8%OlXe7;un=;${-$sto_#i}!pND4aRaAdeFNNvRquhN*OOJ3edhPt->60KG!e2nU*{Bt(@xn`cYQyZp3PW5-E|#vE+(tS%us6NxalX9TAHd#h^?t@5E3P(%5+OePHjv^^KMlod&Ufo9CNMrk&!E{>Y_SrvituO>t)^J$p+xaax4o8UkYJKS-ZXV+v+5$v9Wx7$3MDz&iV8_YKEZ@QCMda~cN|H<AdxNR@qNSj=M6gRJwoTqWb@!9|H&WL^A5d|@3u$~~kiR=2EZ{pGWHK^GypTMlvTfgw5ZO@*g=E#MWCwAgR4WXRXJMOnHhLe(4&mrSsdBW==_CXM$%B(49H`aV}{Dr>4R9fEvtlcPiN^QQBVbM!VaEN4l?P<~oA3C~RudH#{Oqg+W0ov5(4!nyeH;yCnY_=xNIY#P}U!c4k0WO?E%A+2}-~p#kHg8}kF5<ha1Gcq~VnxY2ybgMnBe0as1l=PYXDw$Wu$ETlqf%KCi8snh4m~Y*YO+<t=)o>Isst%Xi~rDI3m9|&n%Bd376)3({rEU*QR3$Nf2_D9Na_(<*ZYmhVt+yI-~f&#nv91BwiM}AdpCuSSQn`PGux*Y<tN<%6f7sQga7~l2pi(F#++jM00HtyhSLE6h%9QYvBYQl0ssI200dcD')).decode()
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
B1=bytes.fromhex("0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000006323294ade2")
def _cmp40(cv,blk):
	ws=_exp40([int.from_bytes(blk[4*i:4*i+4],"big")for i in range(16)]);a,b,c,d,e,f,g,h=cv
	for i in range(ROUNDS):t1=(h+_SIG1(e)+_CH(e,f,g)+K[i]+ws[i])&M32;t2=(_SIG0(a)+_MAJ(a,b,c))&M32;a,b,c,d,e,f,g,h=(t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g
	return tuple((u+v)&M32 for u,v in zip(cv,[a,b,c,d,e,f,g,h]))
CV1=_cmp40(IV,B1)
TAILB=1
CIN=1
NTAIL=6 if TAILB else 4
QM,XM=0xecefcdc8,0x3b549989
PRE,VARBASE,TAILMAP,OFFSET=8,8,{},set(range(10,16))
def _build_ws(w,prefix=None):
	prefix=PREFIX_WORDS if prefix is None else prefix;ws=list(prefix[:PRE])+[0]*(16-PRE)
	for k in range(8):ws[VARBASE+k]=(w[k]-(K[VARBASE+k]if VARBASE+k in OFFSET else 0))&M32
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
WM,KM=0,30
def _rep(v):return v|(v<<RP)
class RecProg:
	def __init__(self):
		n=ROUNDS;self.imm,self.init=[],[];MASK,T0,T1,T2,T3,T4=0,11,12,13,14,15;ST,PB=list(range(1,9)),[9,10];W0,W1,W2,W3,WC0,WC1,WC2,WC3,E0,E1,WN=19,20,21,22,24,25,26,27,28,29,30
		def S(out,x,v):self.imm.append(v);out.append(("S",x,len(self.imm)- 1,0))
		S(self.init,MASK,RMASK);S(self.init,38,_rep(PREFIX_WORDS[0]))
		for i in range(10,n- 6):S(self.init,T0,_rep(K[i]));self.init.append(("T",KM+i,T0,2))
		constpos={i:PREFIX_WORDS[i]for i in range(1,PRE)};constpos.update(TAILMAP)
		for i in sorted(constpos):S(self.init,T0,_rep(constpos[i]));self.init.append(("T",WM+i,T0,2))
		hregs=[32,33,34,35,36,37]
		for j,k in enumerate(range(2,8)):S(self.init,hregs[j],_rep((-K[VARBASE+k])&M32))
		for rk,vk in zip((13,14,16,18,23,29),(K[n- 6],K[n- 5],K[n- 4],K[n- 3],XM,QM)):S(self.init,rk,_rep(vk))
		def sigma(out,dst,src,rs,shr,mask=True,dup=True):
			if dup:out+=[("<",T0,src,32),("|",T0,src,T0)]
			out+=[(">",dst,T0,rs[0]),(">",T1,T0,rs[1]),("^",dst,dst,T1)];out+=[(">",T1,src,shr)if shr else(">",T1,T0,rs[2]),("^",dst,dst,T1)]
			if mask:out.append(("&",dst,dst,MASK))
		def rnd(out,st,pi,wreg,addrk):a,b,c,d,e,f,g,h=st;P,PN=PB[pi],PB[1-pi];sigma(out,E0,e,(6,11,25),0,False);out+=[("^",T1,f,g),("&",T1,e,T1),("^",T1,g,T1)];out+=[("L",T0,addrk+KM,0),("+",E0,h,E0),("+",E0,E0,T1),("+",E0,E0,wreg),("+",E0,E0,T0)];sigma(out,h,a,(2,13,22),0,True);out+=[("^",PN,a,b),("&",T0,PN,P),("^",T0,T0,b),("+",T1,h,T0)];out+=[("+",h,d,E0),("&",h,h,MASK),("+",d,E0,T1),("&",d,d,MASK)];return[d,a,b,c,h,e,f,g],1-pi
		assert WM==0;body=[];st,pi=list(ST),0;stl,pil=list(st),pi
		for j,wr in enumerate((WC0,WC1,W0,W1)):stl,pil=rnd(body,stl,pil,wr,10+j)
		assert stl==st and pil==pi,"the round loop does not rename back";body+=[("L",WN,4,0)];sigma(body,E0,WN,(7,18,0),3,True);body+=[("+",WC2,W0,E0),("L",W0,1,0)];sigma(body,E0,W0,(7,18,0),3,True);body+=[("+",E0,WC3,E0),("+",WC3,WN,W1),("+",W1,W0,WC0)];sigma(body,W0,W2,(17,19,0),10,False);body+=[("+",W0,W0,E0),("&",W0,W0,MASK),("T",16,W0,0),("|",WC0,W2,W2),("L",W2,2,0)];sigma(body,E0,W2,(7,18,0),3,True);body+=[("+",W1,W1,E0),("+",W2,W2,WC1)];sigma(body,E0,W3,(17,19,0),10,False);body+=[("+",W1,W1,E0),("&",W1,W1,MASK),("T",17,W1,0),("|",WC1,W3,W3),("L",W3,3,0)];sigma(body,E0,W3,(7,18,0),3,True);body+=[("+",W2,W2,E0),("+",W3,W3,WC2)];sigma(body,E0,W0,(17,19,0),10,False);body+=[("+",W2,W2,E0),("&",W2,W2,MASK),("T",18,W2,0)];sigma(body,E0,W1,(17,19,0),10,False);body+=[("+",W3,W3,E0),("&",W3,W3,MASK),("T",19,W3,0)];ra,rb,rc,rd,re,rf,rg,rh=st
		def t1(out,dst,hr,er,fr,gr,wi,wreg,kreg):
			sigma(out,E0,er,(6,11,25),0,False);out+=[("^",T1,fr,gr),("&",T1,er,T1),("^",T1,gr,T1)]
			if wreg is None:out.append(("L",T0,WM+wi,2));wreg=T0
			out+=[("+",E0,hr,E0),("+",E0,E0,T1),("+",E0,E0,wreg),("+",dst,E0,kreg)]
		tail=[]
		if TAILB:R5,QQ,E5,R4,E4,E3,E2,XX,YY=8,17,4,24,25,26,WC3,PB[0],31;t1(tail,R5,rh,re,rf,rg,n- 6,WC0,13);tail+=[("+",E5,rd,R5),("&",E5,E5,MASK)];t1(tail,R4,rg,E5,re,rf,n- 5,WC1,14);tail+=[("+",E4,rc,R4),("&",E4,E4,MASK)];t1(tail,E0,rf,E4,E5,re,n- 4,W0,16);tail+=[("+",E3,rb,E0),("&",E3,E3,MASK)];t1(tail,E0,re,E3,E4,E5,n- 3,W1,18);tail+=[("+",E2,ra,E0)];tail+=[("^",T1,E4,23),("&",T1,E2,T1),("^",T1,E4,T1),("+",XX,E5,T1),("+",XX,XX,W2)];tail+=[("+",YY,E4,W3)];tail+=[("^",T0,ra,rb),("^",E0,rc,29),("&",T0,T0,E0),("^",T0,29,T0),("+",QQ,R5,T0)];fb=[E3,E2,rb,ra,QQ,R4,XX,YY];self.fin=[fb[PERM[k]]for k in range(8)]
		head=[];wregs=(WC0,WC1,W0,W1,W2,W3)
		for k in range(7,- 1,- 1):
			if VARBASE+k in OFFSET:dst_reg=wregs[k- 2];head+=[("+",dst_reg,self.fin[k],hregs[k- 2]),("&",dst_reg,dst_reg,MASK)];head.append(("T",WM+VARBASE+k,dst_reg,2))
			else:head.append(("T",WM+VARBASE+k,self.fin[k],2))
		y0,y1=self.fin[0],self.fin[1];sigma(head,ST[4],y0,(6,11,25),0,False,dup=True);head+=[("+",ST[4],ST[4],y1),("&",ST[4],ST[4],MASK),("+",WC3,y1,38)];sigma(head,ST[0],y0,(2,13,22),0,False,dup=False);head+=[("+",ST[0],ST[0],ST[4]),("&",ST[0],ST[0],MASK)];head+=[("|",ST[1],y0,ST[2]),("|",ST[5],y0,ST[2])];self.blocks=[("S",head),("L",body,0,n- 16,4),("S",tail)];self.flat=[]
		for blk in self.blocks:
			if blk[0]=="S":self.flat+=blk[1]
			else:_,bd,start,count,stepw=blk;self.flat+=[("R",0,start,0),("R",1,start+count,0)];top=len(self.flat);self.flat+=bd+[("A",0,stepw,0),("C",0,1,0),("J",top,0,0)]
		self.instr=len(self.init)+len(self.flat);self.mem,self.regs=[0]*64,[0]*39;self.run(self.init);self.mem0,self.regs0=list(self.mem),list(self.regs);self.ops=self.run(self.flat)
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

		for i in(3,4,7,8):self.regs[i]=0
		for k in range(8):self.regs[self.fin[k]]=sum(((x>>(32*(7-k)))&M32)<<(RP*l)for l,x in enumerate(xs))
		self.run(self.flat);return[sum(((self.regs[self.fin[k]]>>(RP*l))&M32)<<(32*(7-k))for k in range(8))for l in range(len(xs))]
_REC=[]
def rec():
	if not _REC:_REC.append(RecProg())
	return _REC[0]
def packed_f(xs,n,qw=None):q=sum(qw[i]<<(32*i)for i in range(8))if qw else 0;return[(v^q)&((1<<n)- 1)for v in rec().f(xs)]
def packed_ops(qw=None):return rec().ops
ZERO,ONE=(0,0),(0,1)
_ADD_HINTS=(0,)*57
EXPECTED_EMITTER_INFO=(43346, 884, 43603, 170680, 0, 0, 33894, 5674, 3778, 173384, 16384, 43641, 29440, 57, 640)
STATIC_SLP_SHA256="249b6bf7186b337fdd8edbf8194aff0b549aa0c6b214c69f96c8266848ea8f6f"
STATIC_C_SHA256="50d8bbfbae66daaf11d7599ad96e36ce4e9b4bb7faf33ea4a133e84e588069db"
PREDECESSOR_WASM_SHA256="cf47b49441572ac2a150ea2ff942212d4446d65e93163cffcb6e806c9cf62d8b"
POLARITY_Q=int("99081852dd007699999580013a2e11b821085d4e9500636165cd86627180f80b",16)
class Gen:
	def __init__(self,n):
		self.n,self.nodes,self.calls=n,[("c",)],0;self.ahi=0;self.inputs,self.cse=[],{}
		for j in range(n):self.nodes.append(("v",j));self.inputs.append((len(self.nodes)-1,0))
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
	if bm==k:s0=g.XOR(u[k],c);out[k]=(s0[0],s0[1]^1);Ucs=g.OR(u[k],g.XOR(A[k],c));ucs=(A[k]if dc[k+1][A[k][1]][Ucs[1]]<=dc[k+1][c[1]][Ucs[1]]else c)if k<30 else ZERO;sc=k+1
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
MAX_NODES=43641
MAX_RECORDS=43346
CSE_PROBE_LIMIT=8
class BGen(Gen):
	def __init__(self,n,run,pas):self.n,self.run,self.pas,self.calls=n,run,pas,0;self.ahi=0;self.inputs=[(j+1,0)for j in range(n)];self.nn,self.rn,self.ncse,self.mp=n+1,0,0,0;self.recent,self.cse_k,self.cse_v=[None]*8,[0]*1024,[None]*1024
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
_M8,_M14=(1<<416)-(1<<384),(1<<480)-(1<<448)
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
		self.uses[x]-=1;self.uses[y]-=1;dx,dy=self.uses[x]==0,self.uses[y]==0;w=256+self.order[self.co][1]if self.co<len(self.order)and self.order[self.co][0]==k else None;b=~((self.pend if k<self.f0-0 else self.pend&~_M14)&~_M8)if self.uses[k]<=2 and k<self.f1-6000 and w is None else self.pend;okx=dx and(not(b>>self.reg[x]&1)or self.reg[x]==w);oky=dy and(not(b>>self.reg[y]&1)or self.reg[y]==w);dst=self.take(w)if w is not None and self.free>>w&1 else w if(dx and self.reg[x]==w)or(dy and self.reg[y]==w)else self.reg[x]if okx else self.reg[y]if oky else None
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
		op,x,y=N[k];uses[x]-=1;uses[y]-=1;dying=[v for v in(x,y)if not uses[v]];w=want.get(k);p=~((pend if k<f0-0 else pend&~_M14)&~_M8)if(uses[k]<=2 and k<f1-6000 and w is None)else pend;ok=[reg[v]for v in dying if not p>>reg[v]&1 or reg[v]==w];dst=take(w)if w is not None and free>>w&1 else w if any(reg[v]==w for v in dying)else ok[0]if ok else None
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
LOOP_OPS=3
HIT_OPS=2800
EVENT_OPS=3800
CUT_OPS=4200
SLICE_OPS=1300
RECOVER_EXTRA=39
INSTR_BYTES=5
BODY_BYTES=4
REC_RECORD_BYTES=5
GEN_INSTR_BYTES=36
HANDLER_CODE,SETUP_CODE,RECOVERY_CODE=1000,160,94
REGISTERS=884
REGFILE=REGISTERS*32
COUNTERS=16384
ARRAYS=64*32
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
WASM_EMITTER_INSTR=10708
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
CFG={16:dict(s1=2,W=0,Tp=1,kappa=12,Sb=4),18:dict(s1=2,W=0,Tp=1,kappa=12,Sb=4),256:dict(s1=20,W=102,kappa=KAPPA_256,Sb=1<<48)}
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
	n2,shift=k+LANES+CMAX,1/(1-k*Q/Np);pi=lambda m:exp(-m*(m- 1)/(2*Np));split=max(1.0,Q- 120*LANES*Lf);edges=[split*i/COARSE for i in range(COARSE+1)]+[split+(Q-split)*i/FINE for i in range(1,FINE+1)];delay,pa=0.0,1.0
	for b in edges[1:]:pb=pi(b);delay+=(pa-pb)*exp(-th*max(0.0,B-b/LANES));pa=pb
	p,ql,hq=exp(-cf*th),Q*Lf/Np,Q*(Q- 1)/(2*Np);p2=exp(-(cf-1)*th)*(1+(cf-1)*th/(1-th));kr=float(KR)*Lf;prec=2*hq*exp(-(kr-1)*th)*(1+(kr-1)*th/(1-th));hh=(Q*(Q- 1)/2+2.0**TB*Q)/Np;cuts=1-sum(comb(n2,j)*p**j*exp((n2-j)*log1p(-p))for j in range(CUT_HALT_ORDER));t=dict(no_collision=pi(Q)*shift,delay=delay*shift,partner_own_trail=ql,partner_cut_trail=(cf+Sb)*Q*p*(q+LANES)/((1-p)*Np),too_old=hq*p2,P_rec=prec,rest_of_path=hq*Lf*(Q+2.0**TB)/Np,finished_count=2.0**- 40,cut_halt=cuts+ql*(1+(2+kappa)*exp(-kappa/2)+2*hq)+hq*p*(3+2*kappa),key_false_match=tmax*(tmax- 1)/2*2.0**-(min(KEYB-(Tp- 1).bit_length(),256-D)+log2(Tp)),table_capacity=2.0**tail_log2(q,tmax- 59),misc=Q*2.0**TB/Np+k*k*Lf/Np+255*Q/Np+exp(min(700.0,- 300+(exp(5)- 1)*hh))+2.0**- 90);t["sum"]=sum(t.values());t["P_lower"]=1-t["sum"];t.update(trails=q,k=k);return t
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
def is_dp(x,p):return x&((1<<p["s1"])- 1)==0 and(x>>p["s1"])&((1<<p["W"])- 1)<p["Tp"]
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
	n,mask,pin=p["n"],p["N"]- 1,eng.pin;table,births,ts,nxt=[],[0]*LANES,list(range(LANES)),LANES;planes=pack_lanes([(r+t)&mask for t in ts],n,pin);cnt["inserts"]+=LANES;batches=0
	while batches<p["B"]:
		planes=list((yield planes));batches+=1;cnt["batches"]+=1;hit=stage1(planes,p["s1"],pin)
		while hit:
			cnt["stage1_hits"]+=1
			if cnt["stage1_hits"]>p["e2max"]:raise Halt("stage-1 budget")
			l=(hit&-hit).bit_length()- 1;hit&=hit- 1;x=lane_value(planes,l,pin,n)
			if is_dp(x,p):
				key=dp_key(x,p);cnt["finished"]+=1;w=key+1
				if w in table:
					t0=table.index(w);cnt["recoveries"]+=1;res=reference_recover(p,r,t0,ts[l],eng.f2)
					if res is None:raise Halt("recovery found no pair")
					return res
				if cnt["finished"]>p["tmax"]:raise Halt("table full")
				assert 0<w<1<<KEYB and ts[l]<p["tmax"]+LANES+p["cmax"];table+=[0]*(ts[l]+1-len(table));table[ts[l]]=w;ts[l],nxt,births[l]=nxt,nxt+1,batches;planes=set_lane(planes,l,(r+ts[l])&mask,pin,n);cnt["inserts"]+=1
		if batches%p["Sb"]==0:
			for l in range(LANES):
				if batches-births[l]>=p["c"]:
					cnt["cut"]+=1
					if cnt["cut"]>p["cmax"]:raise Halt("cut budget")
					ts[l],nxt,births[l]=nxt,nxt+1,batches;planes=set_lane(planes,l,(r+ts[l])&mask,pin,n);cnt["inserts"]+=1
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


# R40 credited derivative: all live stage-1 polarity bits are zero.  The
# generic references remain available for every other plan.  For this fixed
# all-positive filter, OR-reduce s1 planes (s1-1 ops) and complement once.
_stage1_ops_generic = stage1_ops
_stage1_generic = stage1
def stage1_ops(pin,s1):
    if s1 > 0 and not any(pin[:s1]):
        return s1
    return _stage1_ops_generic(pin,s1)
def stage1(planes,s1,pin):
    if s1 > 0 and not any(pin[:s1]):
        acc = planes[0]
        for q in planes[1:s1]:
            acc |= q
        return ALL ^ acc
    return _stage1_generic(planes,s1,pin)
```

## Appendix: native

SHA-256 `d6a55aec18040869b2e3ea806fd7ae5966457113d8769b56e0da674ddfc2ed98`.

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
        # Unsigned shift/add. Inputs copied before dst is overwritten.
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
        # Restoring division. The actual divisors are <2^49, so the
        # doubled remainder never overflows the 256-bit word.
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
        # r10 = block index. Compute bits*r10 with constant shifts/adds.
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
        # Full final word plus a guard word for every two-word read.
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
        assert 1 <= self.group <= 5 and self.bits < 256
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
            stops.append(scan.emit('jz', 0, 25))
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
        # Every loop iteration in division executes <=14 records, <=8 in
        # multiplication. These deliberately round to 16 and 10, including
        # setup and exits. Driver and address code are charged again per block.
        div_bound, mul_bound = 16*256+16, 10*256+16
        groups = self.groups(slots)
        return dict(code_bytes=sum(len(p.packed()) for p in programs.values()),
                    scan=groups*(self.group*(div_bound+8)+80)+40,
                    insert=div_bound+self.group*(div_bound+mul_bound+16)+240,
                    key=mul_bound+40, clear=5*self.words(slots)+10,
                    registers=100, div_bound=div_bound, mul_bound=mul_bound)
```

## Appendix: arena

SHA-256 `cdda85e437774df0579f2fcb41ff82f55337c1a5de559e37adb94c0091a144cf`.

```python
"""One physical arena for native search, table access, and recovery."""
ARENA_BYTES=1<<20
BODY_SIZE=43346*4
LIVE_CODE_SIZE=404*5+1279*5+64
REG_BYTES=887*32
COUNTER_BYTES=16384
REC_ARRAY_BYTES=2048
REC_POOL_BYTES=993280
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
        self.layout=Layout(5,p['Tp'],p['kb']+p['fb'])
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
            self.programs=Layout(5,p['Tp']-1,p['kb']+p['fb']).programs()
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
        # RecProg records are real encoded instructions. The inherited controller
        # byte allowance has canaries, not fabricated executable instructions.
        # Its source control flow executes below; its 1,279-record allowance is
        # the explicitly retained legacy accounting assumption.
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
        self.link_caller('scan','scan',((12,12),(11,102)))
        self.link_caller('insert_key','key',((12,100),))
        self.link_caller('insert','insert',((12,12),(15,101)))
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
        # Main scalar state shares the recovery array before recovery starts.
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
        # Reuse the main trail-ID/scalar array only after preserving these words.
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
        # This is the test mirror's explicit reload at entry and probe boundaries.
        # Consecutive loop calls already have their input in the output registers.
        if tuple(values)!=self.rec_last:
            for k in range(8):self.reg(rp.fin[k],sum(((v>>(32*(7-k)))&M32)<<(128*lane) for lane,v in enumerate(values)))
            seed=48
        for index in (3,4,7,8):
            if not(self.mutation=='missing_zero_clear' and index==3):self.reg(index,0)
        inner=self.rec_execute(REC_POOL_BYTES+5*len(rp.init),len(rp.flat))
        assert inner==rp.ops
        for k in range(8):self.reg(rp.fin[k],self.reg(rp.fin[k])^_rep(prog().qwords[7-k]))
        # The first two head inputs feed rotations before a mask. The other six
        # are masked by the head itself. Keep chained calls in that same domain.
        for index in rp.fin[:2]:
            if self.mutation!='missing_output_mask':self.reg(index,self.reg(index)&RMASK)
        output=[sum(((self.reg(rp.fin[k])>>(128*lane))&M32)<<(32*(7-k)) for k in range(8)) for lane in range(len(values))]
        self.rec_last=tuple(output)
        if len(self.rec_meter)<16:self.rec_meter.append(dict(initial=initial,seed=seed,inner=inner,clears=4,polarity=8))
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
        # These source values are outputs of the separately charged legacy
        # handler. Every new argument move/set/branch is decoded below.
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
            if op=='jz':count+=1  # comparison plus conditional branch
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
        if not 0<=value<self.layout.radix**5:raise ValueError('invalid packed block')
        self.data[at:at+length]=((old&~(mask<<shift))|(value<<shift)).to_bytes(length,'little')

    def find(self,key):
        digit=self.layout.digit(key)
        if self.native:
            self.native_call('key',{12:key});self.native_call('scan',{12:self.reg(12),11:self.high_slot})
            index=self.reg(15);return index if index<self.high_slot else None
        for group in range(self.layout.groups(self.high_slot)):
            block=self.block(group)
            for i in range(5):
                block,value=divmod(block,self.layout.radix);index=5*group+i
                if index>=self.high_slot:return None
                if value==digit:return index
        return None

    def insert(self,slot,key):
        if not 0<=slot<self.slots:raise ValueError('slot overflow')
        digit=self.layout.digit(key)
        if self.native:
            self.native_call('key',{12:key},'insert_key');self.native_call('insert',{12:self.reg(12),15:slot})
        else:
            group,i=divmod(slot,5);value=self.block(group);power=self.layout.radix**i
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
                if value>=self.layout.radix**5:raise ValueError('noncanonical packed block')
            if packed:raise ValueError('nonzero table padding')
```

## Appendix: probability

SHA-256 `cc402f129d052ad5b9403859aa97813e24ea9b9db7696a2c8efe6128cbf5fe55`.

```python
def probability_certificate(p=None):           # Lemma 2 in exact rationals and 60-digit decimals (every exp and ln correctly rounded), results moved outward by 1e-40
    p=p or plan(256)
    Tp,B,KAPPA,tmax=p['Tp'],p['B'],p['kappa'],p['tmax']
    N_BITS,S1,D,LANES,SB,TB,CMAX,CUT_HALT_ORDER,KEYB,CK=256,20,122,256,1<<48,18,7,8,48,1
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
```

## Appendix: recovery_native

SHA-256 `e6c0ac606e518d8713ff2bdb33bd14bb81392f2e851a796f5d8f70798e5394c9`.

```python
"""Persistent recovery registers and the packed two-lane DP control."""


def persistent_recovery(xs,rp=None):
    rp=rp or rec()
    for index in (3,4,7,8):rp.regs[index]=0
    for k in range(8):
        rp.regs[rp.fin[k]]=sum(((value>>(32*(7-k)))&M32)<<(128*lane) for lane,value in enumerate(xs))
    operations=rp.run(rp.flat)
    result=[sum(((rp.regs[rp.fin[k]]>>(128*lane))&M32)<<(32*(7-k)) for k in range(8)) for lane in range(len(xs))]
    return result,operations


def packed_dp_flags(words,tp,alive):
    # Inputs are the eight raw two-lane output registers after polarity XOR.
    # Every primitive operation below corresponds to one named record.
    rep1=1|(1<<128);guard=(1<<64)|(1<<192)
    mask32=M32|(M32<<128);mask26=((1<<26)-1)*rep1
    mask20=((1<<20)-1)*rep1;mask12=4095*rep1
    count=0
    prefix=words[6]|words[5];count+=1
    prefix&=mask32;count+=1
    scratch=words[4]&mask26;count+=1
    prefix|=scratch;count+=1
    scratch=words[7]&mask20;count+=1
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
    count+=2  # comparison with zero and branch using the resulting flag
    assert count==19
    return flags,count


def recovery_overhead_bound():
    parts=dict(clear_initial_zero_registers=4,polarity_xor=8,canonical_input_limbs=2,packed_dp=19,
               checkpoint_countdown=3,step_limit_loop=3)
    assert sum(parts.values())==39==RECOVER_EXTRA
    return parts
```

## Appendix: control.py

SHA-256 `29e90313b7983c9d8ad9de4e8f456dca5e1ba1299df3985f0eb44252a5421e8f`.

```python
"""Live plan, ledger, unified search, and checkpoint recovery."""
KAPPA_256=48
KR=Fraction(1273,100)
TP_256=2135
BATCHES_256=1324409872293999000000000000000000000
EXPECTED_N=57485589807379550215526544960902278890387
LAST_ARENAS=[]
TRACE_ARENAS=False


def live_layout(pr=None):
    pr=pr or prog();filt=stage1_ops(pr.pin,STAGE1_PLANES)
    base=pr.instr*4+rec().instr*5+(filt+LOOP_OPS+HANDLER_CODE+RECOVERY_CODE+SETUP_CODE)*5+ADVICE
    layout=Layout(5,TP_256);added=layout.costs(1)['code_bytes'];code=base+added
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


def table_bytes(tmax):return Layout(5,TP_256).table_bytes(tmax+LANES+CMAX)


def plan(n,kappa=None,Tp=None):
    if n!=256:
        cfg=CFG[n];s1,W=cfg['s1'],cfg['W'];N=1<<n;tp=cfg['Tp'];L=Fraction(1<<(s1+W),tp)
        u=isqrt(2*N*LAMBDA.numerator//LAMBDA.denominator)+2
        num,den=u+INFLIGHT*L+1,CUTLOSS.denominator
        q=-(-(num*den)//(den-CUTLOSS.numerator));B=-(-q//LANES)
        cap=-(-cfg['kappa']*L.numerator//L.denominator);fb=(tp-1).bit_length()
        return dict(n=n,s1=s1,W=W,D=s1+W,Tp=tp,fb=fb,kb=min(KEYB-fb,n-s1-W),
            L=L,N=N,Q=B*LANES,B=B,kappa=cfg['kappa'],Sb=cfg['Sb'],c=cap,
            capr=cap+cfg['Sb'],cr=cap+cfg['Sb'],kchk=KCHK,
            tmax=4*(B*LANES//int(L))+64,e2max=2*B*LANES//(1<<s1)+64,cmax=10**9)
    assert kappa in (None,KAPPA_256) and Tp in (None,TP_256)
    m=live_layout();L=Fraction(1<<122,TP_256);B=BATCHES_256
    c=-(-KAPPA_256*L.numerator//L.denominator)
    cr=-(-(KR*L.numerator)//L.denominator)
    k=m['kchk'];stride=cr//(k+1)+1
    return dict(n=256,s1=20,W=102,D=122,Tp=TP_256,fb=12,kb=36,L=L,N=1<<256,
        Q=256*B,B=B,kappa=KAPPA_256,Sb=1<<48,c=c,capr=c+(1<<48),cr=cr,
        kchk=k,checkpoint_stride=stride,tmax=m['tmax'],
        e2max=2*B*256//(1<<20)+64,cmax=CMAX)


def rec_ops(p,pk):
    D=p['cr']//(p['kchk']+1)+1;probes=p['kchk'].bit_length()+2
    return p['cr']*(pk+RECOVER_EXTRA)+p['kchk']*CHK_OPS+(probes+1)*D*(pk+RECOVER_EXTRA)+probes*PROBE_OPS+600+len(rec().init)


def ledger(p=None,pr=None):
    p=p or plan(256);pr=pr or prog();search_envelopes()
    ph,filt,body,code,_=machine_constants(pr);m=live_layout(pr)
    costs=Layout(5,p['Tp']).costs(p['tmax']+LANES+CMAX)
    emitter=WASM_OPERATOR_FACTOR*WASM_RUN_OPERATORS+1
    parts=dict(main=body*p['B'],slices=-(-p['B']//p['Sb'])*SLICE_OPS,
        stage1_hits=p['e2max']*HIT_OPS,
        events=(p['tmax']+1)*(EVENT_OPS+6*(p['tmax']+LANES+CMAX)),
        cuts=p['cmax']*CUT_OPS,recovery=rec_ops(p,packed_ops()),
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
    layout=Layout(5,p['Tp']);m=live_layout(pr)
    largest=(((1<<p['kb'])-1)<<p['fb'])|(p['Tp']-1)
    assert layout.key(layout.digit(largest))==largest and layout.radix**5<1<<256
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
    for distance in range(1,cap+1):
        xs=f2(xs)
        if distance%D==0:
            for lane in (0,1):arena.checkpoint(lane,distance//D,xs[lane])
        if p['n']==256 and (p['s1'],p['W'])==(20,102):
            alive=sum(1<<(128*i) for i in (0,1) if lengths[i] is None)
            flags,_=packed_dp_flags([arena.reg(rec().fin[k]) for k in range(8)],p['Tp'],alive)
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


def _search(eng,p,r,cnt,mutation=None):
    n=p['n'];mask=p['N']-1;pin=eng.pin
    arena=Arena(p,mutation,native=n==256);arena.begin(r)
    if TRACE_ARENAS:LAST_ARENAS.append(arena)
    nxt=LANES;arena.scalar(1,nxt)
    for index in (2,3,4):arena.scalar(index,0)
    planes=pack_lanes([(r+t)&mask for t in range(LANES)],n,pin)
    for j,value in enumerate(planes):arena.reg(INREG(j),value)
    cnt['inserts']+=LANES;batches=0
    try:
        while batches<p['B']:
            if mutation=='early_handoff':arena.handoff(0,1)
            arena.body_fetch();planes=[arena.reg(INREG(j)) for j in range(n)]
            planes=arena.body_step() if n==256 else list((yield planes));batches+=1
            arena.reg(884,batches);cnt['batches']+=1;hit=stage1(planes,p['s1'],pin)
            for j,v in enumerate(planes):arena.reg(INREG(j),v)
            while hit:
                hits=arena.scalar(3)+1;arena.scalar(3,hits);cnt['stage1_hits']=hits
                if hits>p['e2max']:raise Halt('stage-1 budget')
                arena.planes(planes)
                lane=(hit&-hit).bit_length()-1;hit&=hit-1;x=lane_value(planes,lane,pin,n)
                if is_dp(x,p):
                    key=dp_key(x,p);finished=arena.scalar(2)+1;arena.scalar(2,finished)
                    cnt['finished']=finished;t0=arena.find(key)
                    if t0 is not None:
                        t1=arena.trail(lane);seed,t0,t1=arena.handoff(t0,t1);cnt['recoveries']+=1
                        result=recover(p,seed,t0,t1,eng.f2,arena=arena)
                        if result is None:raise Halt('recovery found no pair')
                        if result[0]==result[1]:
                            raise ValueError('invalid recovered pair')
                        arena.finish('success');return result
                    if finished>p['tmax']:raise Halt('table full')
                    trail=arena.trail(lane);arena.insert(trail,key)
                    nxt=arena.scalar(1);arena.trail(lane,nxt);nxt+=1;arena.scalar(1,nxt)
                    arena.high_slot=nxt;arena.birth(lane,batches)
                    planes=set_lane(planes,lane,(r+arena.trail(lane))&mask,pin,n);cnt['inserts']+=1
                    for j,value in enumerate(planes):arena.reg(INREG(j),value)
            if batches%p['Sb']==0:
                for lane in range(LANES):
                    if batches-arena.birth(lane)>=p['c']:
                        cuts=arena.scalar(4)+1;arena.scalar(4,cuts);cnt['cut']=cuts
                        if cuts>p['cmax']:raise Halt('cut budget')
                        nxt=arena.scalar(1);arena.trail(lane,nxt);nxt+=1;arena.scalar(1,nxt)
                        arena.high_slot=nxt;arena.birth(lane,batches)
                        planes=set_lane(planes,lane,(r+arena.trail(lane))&mask,pin,n);cnt['inserts']+=1
                        for j,value in enumerate(planes):arena.reg(INREG(j),value)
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

SHA-256 `356f2ec481087949bb5efc946851232e1b80f62897417a49a4d95067d6880d2d`.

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
    keys=[0,(7<<12)|4,(((1<<36)-1)<<12)|(p['Tp']-1)]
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
    # Reach the same handoff through an actual table match before the last-slot write.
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
        assert arena.rec_meter[-1]['inner']==1393
        xs=got
    assert sum(item['initial'] for item in arena.rec_meter)==76,'initialization repeated'
    parts=recovery_overhead_bound();assert sum(parts.values())<=39
    # Check the packed DP screen on both lanes, all active masks, boundary windows,
    # and harmless carry bits above the 32-bit output limbs.
    rep1=1|(1<<128)
    values=[0,1,p['Tp']<<20,(p['Tp']-1)<<20,1<<32,1<<121,1<<122,ALL]
    for x in values:
        for y in values:
            words=[((x>>(32*(7-i)))&M32)|(((y>>(32*(7-i)))&M32)<<128) for i in range(8)]
            words[5]|=3<<32;words[5]|=5<<160
            for alive in (0,1,1<<128,rep1):
                flags,count=packed_dp_flags(words,p['Tp'],alive)
                expected=(int(is_dp(x,p))|(int(is_dp(y,p))<<128))&alive
                assert flags==expected and count==19,'packed DP screen'
    arena.finish('persistent control')
    return dict(calls=100,inner=1393,outer_bound=sum(parts.values()))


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
    p=plan(256);p.update(B=1,s1=0,W=0,D=0,Tp=1,fb=0,kb=0,tmax=4,cr=2,kchk=2)
    result,counters,reason,arena=_drive(engine,p,7)
    assert result is None and reason=='recovery found no pair'
    assert counters['recoveries']==1 and arena.trace==['setup','search','recovery',reason]
    assert (arena.scalar(0),arena.scalar(1),arena.scalar(2))==(7,0,1)
    assert len(arena.rec_meter)==1 and arena.rec_meter[0]['inner']==1393
    assert hashlib.sha256(arena.data[arena.body_start:arena.body_start+BODY_SIZE]).digest()!=arena.body_hash
    return dict(body_batches=2,body_records=2*43346,forced_native_recovery=True)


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
    p=_toy_plan();p['kb']=2;scenarios.append((p,ToyEngine({1:0,2:16,0:0,16:16}),'recovery found no pair'))
    p=_toy_plan();scenarios.append((p,ToyEngine({1:2,2:0,0:0}),'recovery found no pair'))
    for p,engine,expected in scenarios:
        result,counters,reason,arena=_drive(engine,p,1,mutation)
        assert result is None and reason==expected,(reason,expected)
        assert arena.phase=='done' and arena.reason==expected
        try:arena.body_fetch()
        except ValueError:pass
        else:raise AssertionError('body fetch after terminal exit')
        checked.append(reason)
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
        slot=5*group+group%5;key=((group+1)<<12)|(group%p['Tp'])
        arena.insert(slot,key);mirror.insert(slot,key);offsets.add(group*arena.layout.bits%256);count+=1
        assert arena.data[:arena.table_size]==mirror.data[:mirror.table_size],'packed boundary insertion'
    slot=arena.slots-1;key=(((1<<36)-1)<<12)|(p['Tp']-1)
    arena.insert(slot,key);mirror.insert(slot,key);count+=1
    assert arena.data[:arena.table_size]==mirror.data[:mirror.table_size],'last allocated slot'
    assert len(offsets)==64 and not any(arena.data[arena.table_size-32:arena.table_size]),'guard word'
    for key in (p['Tp'],1<<48):
        try:arena.layout.digit(key)
        except ValueError:pass
        else:raise AssertionError('invalid key accepted')
    return dict(insertions=count,bit_offsets=len(offsets),last_slot=slot,guard_zero=True)


def acceptance_suite():
    import random
    result=acceptance_gate();result['native_arithmetic']=arithmetic_parity();result['table_boundaries']=table_boundary_parity();result['full_width']=_gate_full_width();mutants=[]
    for name in ('zero_digit','decrement_scan','wrong_shift','wrong_radix','overwrite_live',
                 'bad_stride','resume_body','same_input','early_handoff','clobbered_constant','missing_zero_clear','missing_output_mask'):
        try:acceptance_gate(name)
        except (AssertionError,ValueError,IndexError,Halt) as error:mutants.append(dict(name=name,rejected=True,reason=str(error)))
        else:raise AssertionError('surviving mutant: '+name)
    # Corruption/truncation are negative controls, separately reported.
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
    # Exact whole-attempt parity against the independent retained leader search.
    engine=Engine(16);small=plan(16);parity=[]
    for i in range(8):
        seed=derive('official-port-parity',str(i),16)
        expected,c1,_,_=_drive(engine,small,seed,reference=True)
        actual,c2,_,_=_drive(engine,small,seed)
        assert actual==expected and c1==c2,'candidate-order parity'
        if actual is not None:assert actual[0]!=actual[1] and engine.g_scalar(actual[0])==engine.g_scalar(actual[1])
        parity.append(dict(seed=seed,pair=actual,counters=c2))
    # Scratch clobbering between batches must not introduce a hidden zero assumption.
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

SHA-256 `50d8bbfbae66daaf11d7599ad96e36ce4e9b4bb7faf33ea4a133e84e588069db`.

```c
typedef unsigned char u8;typedef unsigned short u16;typedef unsigned int u32;
#define NMAX 43641
#define NREC 43346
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
static const u32 PW[8]={0xa9a4e732u,0x67c046d0u,0xc84a5f51u,0xee06b2a5u,0x3bd03622u,0x4e1146b9u,0x4e27eb46u,0x47dc9e21u};
static const u8 AH[57]={0};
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
static int okp(u32 r,int sh,u32 id){u32 w=r>>5,in_pb=(pb[w]>>(r&31))&1u;return sh?(in_pb&&w!=12u&&(w!=14u||id+0u<oid[0])):!in_pb;}
#define PICK(c) for(int i=0;i<32;i++){u32 w=hi?31u-(u32)i:(u32)i,m=(c);if(m){r=32u*w+(hi?31u-(u32)__builtin_clz(m):(u32)__builtin_ctz(m));goto ok;}}
static u32 take(int prefer,int sh,u32 id,int hi){
u32 r=0;
if(prefer>=0&&isfree((u32)prefer)){r=(u32)prefer;goto ok;}
if(sh){PICK((w>=8u&&w<16u&&w!=12u&&(w!=14u||id+0u<oid[0]))?(fb[w]&pb[w]):0u)}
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
int sh=(uses[id]<=2&&id+6000u<oid[32]&&want<0),hi=0;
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
out[k]=XOR(u[k],c)^1u;Ucs=OR(u[k],XOR(A[k],c));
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
for(int k=0;k<8;k++)for(int b=0;b<32;b++)Y[k][b]=inp(32*(7-k)+b);for(int i=0;i<16;i++)wmsg(i,W[i]);for(int i=0;i<10;i++)for(int j=0;j<32;j++)V[i][j]=ZERO;
for(int j=0;j<32;j++)V[0][j]=V[4][j]=Y[0][j];constw(V[7],0u-K[9]);constw(V[9],0u-K[9]);for(int i=9;i<RND;i++){if(i>=16){if(i!=32){wstep(i);if(i==31)wstep(32);}}if(i<RND-6){
if(i>=10&&i<16)rnd(Y[i-8],0,0,0);else{constw(Wt,K[i]);rnd(Wt,W[i],WCV[i&15]?WS[i&15]:0,WCV[i&15]);}}}
enum{T5,E5,QQ,T4,E4,T3,E3,T2,E2,XX,YY};u32(*B_)[32]=TB;
constw(Wt,K[RND-6]-1u);t1hg(B_[T5],V[4],V[5],V[6],V[7],V[9],Wt,W[RND-6],0,0,0);for(int j=0;j<32;j++)X2[j]=FG[j];addc(V[3],B_[T5],B_[E5],ONE);
for(int j=0;j<32;j++){u32 ab=XOR(V[0][j],V[1][j]);mj[j]=((0xecefcdc8u>>j)&1u)?OR(ab^1u,V[2][j]):AND(ab,V[2][j]);}addc(B_[T5],mj,B_[QQ],ONE);
constw(Wt,K[RND-5]);t1hg(B_[T4],B_[E5],V[4],V[5],V[6],X2,Wt,W[RND-5],0,0,0);add(V[2],B_[T4],B_[E4]);
sigma(SG,B_[E4],6,11,25,0);ch3(B_[E3],W[RND-4],V[1],SG,V[5],B_[E4],B_[E5],V[4],K[RND-4]-2u);
sigma(SG,B_[E3],6,11,25,0);ch3(B_[E2],W[RND-3],V[0],SG,V[4],B_[E3],B_[E4],B_[E5],K[RND-3]-2u);sigma(s1,W[RND-4],17,19,10,1);
for(int j=0;j<32;j++)TT[j]=((0x3b549989u>>j)&1u)?OR(B_[E2][j],B_[E4][j]):AND(B_[E2][j]^1u,B_[E4][j]);
{const u32*ws[4]={W[RND-2],s1,B_[E5],TT};addm(B_[XX],ws,4);}sigma(s1,W[RND-3],17,19,10,1);
{const u32*ws[3]={W[RND-1],s1,B_[E4]};addm(B_[YY],ws,3);}{const u32*bw[8]={B_[E3],B_[E2],V[1],V[0],B_[QQ],B_[T4],B_[XX],B_[YY]};
for(int w=0;w<8;w++)for(int j=0;j<32;j++)outp(32*w+j,bw[PERM[w]][j]);}if(ahi!=57)err=19;}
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
