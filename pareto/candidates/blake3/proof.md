# 0. This entry: the same program at 3 rounds (supersedes every round-dependent constant below)

**Target: `blake3-r3-prefix-v1`.** This entry is my seven-round package 0752bd05-02f6-4ddd-942b-37789bd0afee
(valid at [7, 124.90449141436]), run at ROUNDS = 3 on a first block P chosen for 3 rounds. Sections 1 to 14
and Appendices A and B below are that package's complete argument. They are written for seven rounds and the
seven-round P, but every step is round-generic: the program `experiments/bsrho.py` takes the round count from
its constant `ROUNDS` (now 3, and `#define ROUNDS 3` in the embedded generator GEN_C), builds the 3-round
network, and computes every count below from it. This section lists every number that changes. Where a section
below quotes a seven-round number (44,142 / 44,132 gates, 43,800 fixed gates, C = 1470, Tp = 2027, tmax
131,190, B, the ledger rows, the P and K of Sections 13 and 14, q, CV, the packed circuit of 1,546 / 1,564
operations, "7 rounds"), the 3-round number of this section replaces it. Nothing else changes: the walk
g = f XOR q, the two-block message form P || K || x, the bit-sliced step and its generator, the four-level
filter and loop control of Section 11, the packed DP predicate (in the 12-bit-window form of 0.4), the slot layout and 5-candidate recovery of Section 12, the machine convention H3, the model premise H1
and the proof of Lemma 2 (Section 4, whose statement is in terms of Tp, L, B, Q, tmax and c and is re-evaluated
below at the 3-round values).

## 0.1 Target and messages

The target is the benchmark's BLAKE3 profile at 3 rounds: the first 3 rounds in every chunk, parent and root
compression, unkeyed, standard IV, CHUNK_START on block 1, CHUNK_END | ROOT on block 2, counter 0, block
length 64, all 256 root output bits with output counter 0. The two colliding messages are the 128-byte strings
M(x) = P || K || LE256(x) (one chunk of two 64-byte blocks, the second is the root), exactly as in Section 1, with

- P = block 1, the words (P_INDEX mod 2^32, floor(P_INDEX / 2^32), P_SEED, 0, ..., 0), P_SEED = 1003,
  P_INDEX = 49017191984611; hex
  `e3ed50b4942c0000eb03000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000`;
- K = words m0..m7 of block 2 = (0, 0x80000000, 0, 0, 0, 0x80000000, 0x80000000, 0) (every K word 0 or 2^31);
- CV = chain value of P at 3 rounds (flags 1, counter 0, length 64) =
  0926F90A DE1317A5 FDF8A493 8B0D3528 1A793D32 2C24A1EC 4F0CB8BA 4BB62F3F.

Every evaluation of the search is one 3-round compression of block 2 = K || x with chaining value CV and flag
word 10; block 1 is compressed once per attempt (CV_OPS in the setup row) and is inside the scan charge. A
check of the program's scalar function against the organizer reference `verifier/blake3.py:blake3(M(x), 3)`
on 256 random complete 128-byte messages gave 0 differences; the selftest checks the bit-sliced step against
the scalar compression (below).

## 0.2 The first block P and the scan (replaces Sections 3.7, 13.1 and 14 for the choice of P and K)

P and K are the result of Section 3.7's procedure SCAN_REF (Appendix B, the same C program; its arguments are
the round count, the range, the seed and TX) on the three-round i-line with seed 1003 and TX = 30: candidate i
gives block 1 = (i mod 2^32, floor(i / 2^32), 1003, 0, ..., 0); CV is its 3-round chain value; for each column
c the options are m(2c) a multiple of 2^30 (0, 2^30, 2^31, 3 2^30) and m(2c + 1) in {0, 2^31} (8 options per
column, 8^4 option vectors), and the objective is the eight round-0 constant costs plus the prefix price
(R - 1) * sum cst(K_j) = 2 * sum cst(K_j), minimised exactly by Section 3.7's pass over o0 and dynamic
programming around the column cycle. This scan and its run were published by geeknik in
d8230af2-507f-4f7e-b3c1-dc7bd9beaae4 (the current three-round row), extending mpjunior92's earlier three-round
scan on the same i-line, and I use the same P and K. Its run: SCANV over the 128 parts
[2^41 + k 2^40, 2^41 + (k + 1) 2^40), k = 0..127 (2^47 = 140,737,488,355,328 candidates), each process started
with the bound 334, all parts completed; result i = 49017191984611, objective 332 (T = 332, prefix price 0),
K = (0, 0x80000000, 0, 0, 0, 0x80000000, 0x80000000, 0); two later 332s in their parts (i = 59468379367159 and
89451834029918) lose the tie to the first index. I re-ran SCAN_REF on [49017191984609, +4) at 3 rounds with
TX = 30: it prints objective 332 at i = 49017191984611 with this K. The earlier candidates of mpjunior92's scans
on [0, 2^41) of this i-line are charged as well: SCAN_COUNT = 2^47 + 2^41 = 142,936,511,610,880.

As in Section 3.7, no number of the claim depends on whether the scan is optimal; it depends only on the gate
count of the chosen P and K. `python3 -B bsrho.py --scan-check` recomputes the objective 332 = T 332 + prefix 0
with the program's own `scan_candidate` (SCAN_TX = 30) and checks that the generator's gate count equals
16,088 + objective on P, K and three random candidates with random options (True).

Charge (Section 3.7's rule: 1,000,000 word operations per candidate, at least 8 times the measured wasm fuel of
SCAN_REF's evaluation): SCAN_COUNT = 142,936,511,610,880 candidates plus the unchanged development allowance of 2^41
candidates (which also covers this entry's own re-runs and checks) plus 2*10^9: scan row 145,135,534,868,432,000,000
operations, inside time_log2. With the setup row, preprocessing_log2 = log2((2,253,919,600 + 145,135,534,868,432,000,000) / 638)
= 57.6585.

Round-0 constants of the chosen P and K (`round0_constants`; costs 61 - 2 ctz, Section 3.2):

| diagonal call | k1 = a + b | ctz | gates | c | ctz | gates |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| 4 (v0, v5, v10, v15) | 0xA79A1000 | 12 | 37 | 0xF2813000 | 12 | 37 |
| 5 (v1, v6, v11, v12) | 0xBE3A0000 | 17 | 27 | 0xE883D6D0 | 4 | 53 |
| 6 (v2, v7, v8, v13) | 0x272C1448 | 3 | 55 | 0x2F66D200 | 9 | 43 |
| 7 (v3, v4, v9, v14) | 0x89A00000 | 21 | 19 | 0xDA1F6509 | 0 | 61 |

T = 332, prefix price 0 (2 x the sum of the K-word costs), objective 332.

## 0.3 The step, the generator and the code

At 3 rounds the network has 16,088 + T + prefix price = 16,088 + 332 = **16,420 gates** (13,426 XOR,
1,242 AND, 1,752 OR; no complement), the same construction as Section 3.2 at 3 rounds (the fixed part
16,088 is the round-generic count of Section 3.2 at 3 rounds; `--scan-check` verifies the decomposition on the
generator itself). The selftest reports 0 shared and 0 unused gates. The register allocation uses 773
registers, output plane j in register j, no moves. The mask q (weight 139) is
q = 7f3ba25ed8a0940cf74f12265c4c51fd2f5ef3acf8d46c74a1f227f7be05b69b (hex, as printed by `--ledger`).
The packed recovery circuit (the 3-round compression of block 2 with the constants folded and the XORs of q)
has **609 operations**. Loop body: 16,420 + 10 (unconditional filter) + 2 (loop control) = **16,432
operations per batch**; the weighted filter work of Section 11 is charged separately, unchanged in form.

GEN_C with `#define ROUNDS 3` and the new CV and KEY tables, compiled natively (gcc -O1, x86-64) with a small
driver that calls `run()` and prints the records, emits the identical program: err 0 ninst 16420 nreg 773 nodes 16677 calls 489784; its records equal one by
one (op, dst and the unordered operand pair) to the register-allocated code of the Python generator (`allocate`),
with the same q. The wasm image of GEN_C is charged at 2,221 instructions as in Section 3.6 (only constants and
the round count change; the measurements of the earlier 3-round entries with the same toolchain are at most
2,221), 79,956 bytes. The generator row: 500 * (2 * 244,892 + 16,420) = 253,102,000 operations; setup row
2,253,919,600.

Code image (Section 7 / 12 formula with the 3-round counts): (16,420 + 23) gate words of 4 bytes + 609
packed words of 4 bytes + the other instructions, immediates, the 900-byte initializer allowance and the 384-byte
pool exactly as in Sections 11 and 12 = **83,785 bytes**.

## 0.4 Table, Tp and the DP predicate

With the smaller code image the largest table that fits is **tmax = 149,537 keys in 149,538 slots** of 50 bits
(`table_bytes(149,538)`), search phase **1,048,574 bytes** (code 83,785 + advice 96 + counters 5,248 +
register file 24,832 + table), at most 2^20 = 1,048,576; setup phase 493,778 bytes. Trail numbers stay below
2^18 (256 + 149,537 + 1 + 1 = 149,795 < 2^18) and below 5 * 2^15 = 163,840, so the 15-bit stored residue of
Section 12 still leaves at most CAND_MAX = 5 candidates (asserted by `_plan`).

**Tp = 2312 = 9 * 256 + 8, a 12-bit window.** The window F < Tp now needs fb = 12 bits (2048 < Tp < 4096),
so the 49-bit key is kb + fb = 37 + 12 bits (the 37 bits of x above bit 121, then the 12 low bits of F; the slot
layout of Section 12.1 is unchanged: quotient 17 bits, remainder 32 bits, 15-bit stored residue, 3 filter
bits). The key false-match term below uses this split (`keybits(tmax) - fb`). The program's DP test is the same
`F < Tp` (`is_dp`, `dp_key`).

The packed DP predicate of the opening section (written for the 11-bit window 2027) becomes, for a 12-bit
window with h = floor(Tp / 256) = 9 and l = Tp mod 256 = 8 (R = sum(2^(36 j), j = 0..6), Mn = R (2^n - 1),
constants from the pool):

    z = (w1 & (M32 XOR M4)) OR w2 OR (w3 & M26)       #4  F bits 12..97 (x bits 36..121) nonzero
    z = z OR ((w0 XOR M24) & M24)                    #3  a low 24 bit not one
    A = (w0 + R*((256 - l)*2^24)) & (R*2^32)         #2  carry into slot bit 32 iff highbyte(w0) >= l
    S = (w1 + R*(15 - h)) + (A >> 32)                #3  low4(w1) + (15 - h) + carry
    z = z OR (S & (R*2^4))                           #2  slot bit 4 iff low4(w1) + carry >= h + 1
    for each tested lane: AND z with its slot mask, branch on zero   #2 each

Correctness: after the first line passes, w1 has only its 4 low bits, F = highbyte(w0) + 256 low4(w1), and
F >= Tp iff low4(w1) > h, or low4(w1) = h and highbyte(w0) >= l, iff low4(w1) + [highbyte(w0) >= l] >= h + 1.
S = low4(w1) + (15 - h) + carry is at most 15 + 7 + 1 = 23 < 32, so its bit 4 is set exactly when S >= 16, that
is when F >= Tp. Every per-slot sum stays below 2^33 (w1 < 2^32 plus at most 8; w0 < 2^32 plus less than 2^32),
so no carry crosses a 36-bit slot, and A >> 32 moves only the masked slot bit 32 to slot bit 0. When the first
line fails, z is already nonzero for that slot whatever S holds. The z part is 14 operations (the 11-bit form
had 13), so the recovery DP handler REC_DPH_OPS = 30 (Section 12.2: packed z 13, unfinished-lane mask 2, six lane
tests 12, branch back 1, 2 spare) now reads packed z 14, mask 2, lane tests 12, branch back 1, 1 spare: still 30
operations per handler run, and still one code record per operation inside the existing allowance (the added
operation replaces one of the two spare records). The 4-operation 24-bit prefilter of 11.9 is unchanged. The
program ships the predicate as `packed_dp_z` and its selftest compares it with the definition on 140,000 random
7-slot words biased to the boundary (half the lanes with 24 low ones and a short F, a third with the window
value within 2 of Tp): True. A separate run over 2,240,000 lanes and Tp in (2049, 2098, 2169, 2241, 2303, 2304,
2312, 4095) found no mismatch.

Tp is chosen to minimise the time at this table size, with B re-chosen for each Tp: Tp - 1 = 2311 gives
124.68264977522, Tp = 2312 gives 124.68264881563 and Tp + 1 = 2313 gives 124.68264882851 (unrounded log2(N / C)). L = 2^122 / 2312,
theta = 2312 / 2^122. Clause (c) of H1 reads 2312 / 2^122 in place of 2027 / 2^122.

Recovery (Sections 11.7, 11.9 and 12 unchanged in form): the dead region at recovery (table, mainline gate
records, trail arrays and upper registers) is 1,026,241 bytes and holds KCHK6 + 1 = 5,345 six-lane checkpoint
sets of 192 bytes (KCHK6 = 5,344 < 2^14, so the 14-bit quotient arithmetic and the bisection probes are
unchanged; `_plan` asserts both); c_r = ceil(12.57 L) = 28907259354699641042216011674262857,
D = ceil(c_r / 5,344) = 5409292543918346003408684819286. The recovery row is
K6 D (609 + 7) + e2max 30 + 5,345 * 230 + 5 (15 D (609 + 4) + D (609 + 29) + 1,600) + 4,796 + 5,000 = 18073426376503218533391950344306665190.

## 0.5 The plan, B and the success probability

c = ceil(20 L) = 45994048297055912557225157795167633, S = 2^48, kappa = 20. B is the least multiple of 10^24
with P_lower >= 0.390000001 (the program's `_b256`; it first locates the maximum of P_lower over q in
[tmax / 2, tmax], where the table-capacity term starts to dominate, and bisects on the increasing side, then
steps by 10^24; with this rule the program reproduces the seven-round entry's pinned B exactly):

    B = 1324163921986000000000000000000000000
    Q = 256 B = 338985964028416000000000000000000000000, q = Q / L = 147404.2736
    e2max = 20224869549805670976638793945377, pmax (unused at full width) = 80314884344769511953105843906659421

Lemma 2 terms (`python3 -B bsrho.py --loss`; an independent re-evaluation of the same formulas, bins and
cutoffs in Python `decimal` at 60 significant digits gives the same values, and the same decimal code
reproduces the seven-round entry's 0.390000001000150971945437366494792088738811720722354674900074):

    collision 6.088414003509858e-01   delay 1.052476701294712e-03   own 6.732470630870360e-06
    long 4.098061720091549e-08        age 2.147752353419231e-08     rec 4.679320073791008e-05
    dist 3.340634904269538e-06        finished 9.094947017729282e-13 cut 1.351256465891221e-05
    key 3.518574557123725e-05         table 4.948718494817297e-07   tiny 8.077947836218269e-28
    P_F >= 0.390000001000316605350415381052734399573480773083899284482461 (decimal, 60 digits)
    P_F >= 0.3900000010003166 (float program)

The key false-match term is tmax (tmax - 1) / 2 * 2^-37 / 2312 with the 49-bit key; the table term is
e^-q (e q / k)^k with k = tmax - 59. Step 7's side conditions hold at these values: M = c + S + 3,000 =
4.5994e+34, 240 M = 1.1039e+37 <= Q = 3.3899e+38; for the filter levels j = 12, 14, 17: 2 M / 2^j + 3,001 P_j =
2.2458e+31, 5.6145e+30, 7.0181e+29 <= 2^-11 B P_j = 3.9178e+31, 1.0024e+31, 1.2616e+30; the hit budget 2 M / 2^24 + 1 = 5.4829e+27 <=
2^-11 mu2 = 9.8658e+27; 0.108 mu2 = 2.182e+30 > 1000 and 2^-22 mu3 / 3 = 6.377e+27 > 1000.

## 0.6 Ledger and score

    main        21758661566073952000000000000000049296000   (16,432 x (B + 3,000))
    stage1_rest 2207182454903594989403771000333952540
    slices      6148618489148212518102839
    stage1_hits 56629634739455878734588623047055600
    events      1789485801691
    cuts        4203
    recovery    18073426376503218533391950344306665190
    setup       2253919600
    scan        145135534868432000000
    total N = 21778998804540104418165154994840426797663 word operations
    log2(N / 638) = 124.6826488156317848592487935766662321636861789012865654322535...
    claim time_log2 = 124.68264881564 (rounded up at 11 decimals)

C = 638 is the organizer's reference operation count of one 3-round compression (the cost model's unit).
Memory: search phase 1,048,574 bytes <= 2^20, memory_log2_bytes = 20, normalized term 0: the score is
[3, 124.68264881564]. Against the current 3-round row d8230af2-507f-4f7e-b3c1-dc7bd9beaae4 ([3, 124.68296139552], the same P and K) this is
-3.1258e-04 bit, from Sections 11 and 12 (the four-level filter, loop-counter slice limits, in-place prefiltered
recovery, the 15-bit stored residue and 49-bit key), the table size that the 3-round code image leaves, and the
12-bit window of 0.4.

## 0.7 Checks run on the shipped program

- `python3 -B bsrho.py --ledger`: N above; code 83,785 bytes, tmax 149,537, key bits 49, search phase
  1,048,574 bytes, fits True; recovery circuit 609 operations, 773 registers, q as above.
- `python3 -B bsrho.py --loss`: P_lower = 0.3900000010003166.
- `python3 -B bsrho.py --scan-check`: True (objective 332; gates 16,420 = 16,088 + 332).
- `python3 -B bsrho.py --selftest`: True (0 shared, 0 unused gates; allocated code equals the step; 4,096 lanes
  step vs scalar compression True; 4,096 lanes chained for 7 steps True; n = 18 chain True; packed recovery
  circuit (609 ops) vs scalar True; transpose True; quotient filter vs dictionary True; recovery with two
  checkpoint spacings agree on 20 pairs True; the n = 18 search: 4 of 6 attempts returned a verified pair).
- The organizer intake (`pareto_pipeline.py intake --family blake3`, Docker, pinned python image) ran both
  declared experiments (Section 6, unchanged; they now assert 16,420 = 16,088 + 332 before any trial)
  and reports mechanically_valid.

---

# Full search table and reclaimed upper recovery registers

Direct derivative of published submission51e51ba9-6668-42b2-b68b-bb82b142da12,
AI-qualified at [7,124.9051134], still awaiting human acceptance. This revision
uses its complete corrected packed-DP construction and recovery encoding.

The197971-byte code image leaves820429 bytes for the search table. Allocate
131268 slots of50 bits,820425 bytes, holding131267 keys. Search peak becomes
1048572 bytes,4 below2^20. The table is not allowed to exceed this limit.
Use the independently certified B=1324689921494000000000000000000000000.
The full table-capacity tail and the slightly increased key-false-match term
are both recomputed, not discarded. AppendixA encloses every success loss term
at130 decimal digits, using the same22000 bins and outward inflation1e-40.
It gives P_F>=0.3900000010003965474593. H1 remains explicitly required.
Independent arithmetic reproduces the predecessor's P_F bound before changing
these parameters; no participant code or hash was executed for this calculation.

After search, recovery uses only registers0..127, as required by the packed
format. Retain those128 registers (4096 bytes), all other resident code,
128 counter bytes and advice. Registers128..775 are dead:648*32=20736 bytes.
Place the low128 registers, upper648 registers, discarded mainline, table and
trail arrays in that order, with the other live regions before them. The whole
776-register file is contiguous during search. During recovery the upper648
registers adjoin the discarded mainline/table/trail arrays in one dead region:
20736+176660+820425+5120=1022941 bytes. This holds15983 checkpoint pairs
(1022912 bytes), with29 spare bytes. Set KCHK15982 and D=ceil(cr/15982).
All15983*80 checkpoint charges remain included.15983<16384 preserves14
bisection probes and14-bit quotient arithmetic, and16D covers pass2 as before.

At entry, capture r and the two selected trail numbers into retained control
registers96..127 before any arrays or upper registers are overwritten. These
moves are covered by the original600 fixed recovery allowance plus the100
counter/control allowance. Constant initialization, packed instructions, DP
handlers, output moves, checkpoint addressing and all recovery counters use
only registers0..127. No search routine is called after checkpoint writes begin.
Writes to the upper register area are ordinary addressable-memory stores under
H3, charged exactly as all other checkpoint stores; the native arithmetic never
uses those high-numbered registers again. This increases no peak allocation.

The larger table and shorter B change the random-function calculation, not the
message target or the fixed P,K,q. Every cost row is recomputed from integer B,
including pmax, e2max, slices, events and recovery. The time bound is124.90509660023,
with total58546107079961853842496125918622556855240 word operations /1470.
The raw memory exponent remains20. These are analytical bounds, not a full-scale
execution or unconditional proof of the fixed-target model premise.

# Explicit packed distinguished-point predicate and recovery encoding

This revision resolves an inherited accounting omission: packed output words are
not contiguous lane points. Full extraction is charged only for checkpoints;
DP tests below operate directly on raw packed words. Let R=sum(2^(36j),j=0..6)
and Mn=R*(2^n-1). Each output wi has32 live bits per36-bit slot.

    z = (w1 & (M32 XOR M3)) OR w2 OR (w3 & M26)       #4
    z = z OR ((w0 XOR M24) & M24)                    #3
    A = (w0 + R*(21*2^24)) & (R*2^32)                #2
    B = w1 + R                                     #1
    z = z OR ((A >> 29) & B)                        #3
    for lane i=0,1: AND z with ((2^32-1)<<36i), branch on zero #2 each

Total17 operations, using precomputed mask registers. The first line detects
nonzero input bits35..121. The second detects any low24 bit not equal to one.
After those checks, threshold failure is exactly highbyte(w0)>=235 and
low3(w1)==7, since2027=7*256+235. A detects the highbyte condition through its
carry into slot bit32. B detects all three low bits through carry into bit3
when original bit3 is zero; original bit3=1 is already rejected by line1.
The masked A shifts bit32 to bit3 in the same slot; masking B to bit3 is redundant and omitted. All additions stay below
2^33 per slot, so no carry crosses36-bit boundaries. The final two tests inspect
only the two recovery lanes. Thus this is exactly the original DP predicate.
No contiguous point extraction is required for these per-step tests.

The17-operation predicate replaces the unsupported16-operation DP allowance.
The two downcounter savings remain, so pass1 overhead is37. The fixed recovery
allowance is4796: original600, countdown100, and4096 operations to initialize
the constant registers at recovery entry. All search and probability parameters
remain unchanged; the semantic recovery checkpoints and length results match.

Packed recovery instructions now use a4-byte encoding:8-bit opcode and three
7-bit operand/destination fields (29bits total). Constant operands refer to
registers0..63. Shift counts fit the7-bit source field under dedicated immediate
shift opcodes. Working registers64..95 hold the straight-line circuit; registers
96..127 are reserved for control. The included recovery_layout checker parses
every emitted straight-line operation, counts constants and performs a last-use
register allocation, asserting that32 working registers suffice and that the
packed constants plus9 DP/slot constants fit64. It runs before the packed
function is used by organizer experiments. No result of this new check is claimed
here: participant code has not been run on the host. Failure refutes this layout.
Inputs have8 registers; the analytic liveness bound is16 state words plus8
input words plus at most6 transient expression results, below32. Constant folding
leaves at most16 first-diagonal constants,9 mask patterns, one nonzero key word,
and8 output-mask words; adding9 DP constants is at most43, below64.

Constants reside in the already counted776-register file. At most64 six-byte
pool records encode a36-bit pattern k and a type: R*k, k, or k<<36. R itself is
replicated by six shift/OR pairs. A bounded loop loads/extracts each six-byte
record (at most two256-bit loads), replicates its pattern with six shift/OR
pairs, and writes its register;32 charged operations per entry plus setup are
below4096. A100-instruction code allowance (900bytes) and384bytes for the pool
are added, without relying on unused old instruction or immediate slots. Pool
construction and operand allocation use at most a quadratic pass over1546
records. An additional billion word operations in setup covers their construction
and finite audit. Up to250000 additional setup bytes cover assembler code,
records and scratch, yielding setup peak607964, below2^20. The original scan and
main generator are unchanged. These finite allowances are not empirical counts.

Search code bytes are198233-1546+900+384=197971; the reduction1546 comes from
1546 packed instructions shrinking from5 to4 bytes. Search memory is1048572,
4bytes below2^20. The table now has131268 slots; the complete probability bound is recalculated in AppendixA. The same discarded mainline/table/trail-array region holds
15983 checkpoint pairs. Recovery code, pool and registers remain outside that
region. Main search instructions and its773-register allocation retain their
original formats. The new format applies only to recovery instructions. H3 now
includes this explicit recovery format and bounded allocator, not an assumed
extra register bank or uncharged wide immediate.

The source's Python functions are semantic experiment code, not machine-cost
measurements. The native algorithm and its encoding are specified above. In
particular Python f2 still constructs contiguous integers for the experiment;
those semantic conversions do not establish a native instruction count.

## 1. Target and relation

Target `blake3-r7-prefix-v1` (the benchmark's blake3 profile at 7 rounds: the first 7 rounds in every chunk, parent and root compression). The two colliding messages are 128 bytes, M(x) = P || K || LE32(x), where
- P is block 1, the 16 little-endian words (P_INDEX mod 2^32, floor(P_INDEX / 2^32), P_SEED, 0, ..., 0) with P_INDEX = 12019076564510 and P_SEED = 1007; hex 1e06ca68ee0a0000ef03000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000;
- K is the 32-byte prefix of block 2, words m0..m7 = (0x80000000, 0, 0, 0, 0, 0, 0, 0); hex 0000008000000000000000000000000000000000000000000000000000000000;
- x is a 256-bit integer, the words m8..m15 of block 2, little endian.
A 128-byte message is one chunk (at most 1,024 bytes) of two 64-byte blocks, so the BLAKE3 tree has a single chunk whose last compression is the root. Block 1 is compressed with chaining value IV, counter 0, block length 64, flags CHUNK_START = 1, 7 rounds; its chain value (the first 8 output words v[i] XOR v[i+8]) is CV = (0x052863D7, 0xA943150C, 0x0008086E, 0x3FF38839, 0x16C0B4C1, 0x94185E3F, 0xDBB2A948, 0xBA1C7198). Block 2 is compressed with chaining value CV, counter 0, block length 64, flags CHUNK_END | ROOT = 10, 7 rounds with the BLAKE3 message permutation between rounds; the digest is its 8 words v[i] XOR v[i+8] (i < 8), little endian, with root output counter 0. This is `verifier/blake3.py:blake3(M(x), 7)`. Write f(x) for the digest read as a 256-bit little-endian integer. The messages are byte strings of 1,024 bits, inside the profile's domain (finite byte strings of bit length below 2^64); the IV, padding, flags, counters, round selection, tree mode and output length are those of the profile.
The walk is on g(x) = f(x) XOR q, where q is the fixed 256-bit mask (weight 116) of the polarities of the 256 digest planes of the circuit that the generator of Section 3.2 builds; q is printed by `python3 bsrho.py --ledger`. g(x) = g(y) if and only if f(x) = f(y): XOR with a constant is a bijection. The search outputs x != y with g(x) = g(y), hence f(x) = f(y), and M(x) != M(y) are two distinct 128-byte messages with equal complete 256-bit digests.
Block 1 is the same for every message of the search, so its compression is computed once (by the scan, Section 3.7; its result CV is a constant table of the generator, Section 3.6); every evaluation of the search is one compression of block 2, which is what the ledger counts. The cost model says "BLAKE3 must charge all chunk/parent/root compressions": every compression the algorithm executes is charged. The attempt's setup compresses P once (CV_OPS = 4,000 operations in the setup row, Section 3.3) and writes CV into the generator's constant table, so CV is computed by the attempt, not supplied as advice; block 1's compression of every scanned candidate is inside the scan's charge (Section 3.7). A compression is not repeated for every hashed message because block 1 is the same bytes P in every message the search hashes, and its chain value is the same constant: a hash evaluation of P || K || x consists of that one shared compression and one compression of block 2, and the search executes the latter once per evaluation. This is the treatment of the two-block entries 3356413f and fc39027a. The predecessor reports that its program was compared outside the shipped experiments (a local script, not shipped, reported by the predecessor) with the organizer reference `verifier/blake3.py:blake3(P || K || x, 7)` on the complete 128-byte messages: scalar 2048 diffs 0 | bit-sliced 2048 lanes diffs 0 | packed 448 diffs 0. The program's selftest (`python3 bsrho.py --selftest`) compares the step with the scalar compression on 4,096 lanes and on 4,096 lanes chained for 7 steps, executes the register-allocated code on a register file, checks the width-18 chain, the packed circuit, the table against a dictionary and the recovery with two checkpoint spacings, and prints the numbers of shared and unused gates of the generator (both 0). Both organizer experiments (Section 6) return the complete 128-byte messages, and the organizer recomputes their digests with its own reference.

## 2. The search (program `experiments/bsrho.py`, sections 3 to 6)

Parameters for n = 256: N = 2^256, 256 lanes. A point x is distinguished (a DP) when its low 24 bits are all ones and the 98-bit number F = (x >> 24) mod 2^98 is below Tp = 2027. The density is theta = 2027 / 2^122 and L = 1 / theta = 2^122/2027. The key of a DP is the 35 bits of x above bit 121 followed by the 11 low bits of F (F < 2027 <= 2^11, so those 11 bits are F): 46 bits.
One fresh uniform 256-bit word r (one operation). Trail t (t = 0, 1, 2, ...) starts at s_t = r + t mod 2^256 and follows x -> g(x) until a DP.
1. 256 trails run in the 256 lanes: lane l of the bit planes holds the current point of its trail. A batch is one evaluation of g for all 256 lanes by the generated straight line of Section 3.2. Batch counter b = 0, 1, ...; the start of a trail is the point of its lane before the batch in which it was inserted.
2. After every batch the stage-1 test (Section 3.3) ANDs the 12 lowest planes. If the AND is zero (no lane has those 12 bits all ones) the batch ends. Otherwise (a passing batch) it ANDs the other12 of the 24 low planes; the lanes with all 24 low bits ones are the stage-1 hits; then the batch counter is compared with the next limit (steps 4 and 5).
3. For each hit the lane is extracted and the window test F < Tp decides whether it is a DP. A lane at a DP ends its trail. If its key is in the table, go to 6. Otherwise store t under the key (Section 7) and start trail t' = next index in that lane (insert the 256 bits of r + t' into the lane).
4. Slice checks: when the batch counter has passed the next multiple of S = 2^48 (compared on passing batches, so at the first passing batch at or after it), a lane whose trail has age >= c = 20 L batches is restarted with a new index (a cut trail).
5. The search halts (failure) at the first passing batch after B batches, when the batch counter reaches zero (after B + 3,000 batches), after pmax passing batches, after e2max stage-1 hits, when the table holds tmax = 131,267 keys, when a second trail would be cut, or if step 6 halts or finds no pair.
6. Recovery of the two trails A, B with the same key. Pass 1: both walk together from their starts r + t, r + t' (two lanes of one packed circuit, one step per batch); after each step a lane that has not finished stores its point as a checkpoint when the step number is a multiple of D = ceil(c_r / 15982) and is tested for being a DP; the step at which a lane first is a DP is its length. More than c_r = ceil(12.57 L) steps halts the run. Each trail has at most 15982 noninitial checkpoints plus its starting checkpoint, kept in the discarded contiguous mainline-code, table and trail-array region (Section 7). Pass 2: let A be the longer trail, d = l1 - l2 >= 0 and A_j, B_j the points after j steps. P(j): A_(j+d) = B_j is false and then true (a merge persists). If the two DP points differ (a key match without a merge) or P(0) holds (the start of B lies on A), there is no pair. Otherwise a bisection over the checkpoint indices i keeps P(lo D) false and P(min(hi D, l2)) true, starting from lo = 0, hi = floor(l2 / D) + 1; a probe of index i loads checkpoint i + floor(d / D) of A, walks it d mod D steps (one lane) and compares with checkpoint i of B. At the end the two lanes walk together from A_(lo D + d), B_(lo D) for at most D steps; at the first step with g(a) = g(b) and a != b the pair (a, b) is output, as the two messages P || K || a and P || K || b. The packed circuit (1,546 operations: the compression of block 2 with the constants CV, K, the flag word 10 folded, and one XOR of each of the 8 output words with the 32-bit word of q) evaluates both lanes.
Constants (fixed by `plan(256)` and the explicit B override, with remaining quantities computed from the stated formulas, printed by `python3 bsrho.py --ledger`): Tp = 2027, L = 2^122 / 2027, B = 1324689921494000000000000000000000000, Q = 256 B = 0.99661 * 2^128 evaluations, e2max = 2 B 256 / 2^24 + 64 = 40426365904235839843750000000064, pmax = ceil((1 + 2^-10) B P12) + 64 = 80346862935008969301994222459908207 with P12 = 1 - (1 - 2^-12)^256 = 0.0605941 (the probability that 256 uniform lanes pass the first 12 planes), c = ceil(20 L) = 52460897712280843528517298876382618, c_r = ceil(12.57 L) = 32971674212168510157673122343806476, D = 2106412458453236450372013182381, table capacity tmax = 131,267 keys in 131,268 slots of 50 bits. The trail numbers t stay below 2^18 (256 starts, at most 131,267 finished trails, at most 1 cut trail: t <= 256 + 131,267 + 1 < 2^18), so the 18-bit field never overflows (the program asserts LANES + tmax + CMAX < 2^18 in its plan and t < 2^18 when it stores an entry); no length is stored.
Per attempt: one fresh r; no restart, no amplification, no stored collision. The mask q is derived by the generator at setup and is written into the recovery circuit as immediates. The advice is P and K.

## 3. Operation ledger

### 3.1 Machine
Machine model declared by 7f3e749d-2c1e-4555-8c34-5e4ac9011927 and kept here (H3). The benchmark's cost model reads (collision-frontier-v5): "Classical probabilistic 256-bit word RAM. One selected-round target compression or sponge permutation costs one unit; every other primitive word operation costs 1/C units"; its primitive operations are "256-bit load or store", "addition/subtraction modulo 2^256", "bitwise AND/OR/XOR/NOT", "shift or rotation", "comparison", "conditional branch", "independent uniform random 256-bit word"; its memory includes "code", "nonuniform advice", "working state", "tables". It fixes the word size and prices loads and stores, and it gives no register count.
The entry declares a load/store machine with 256-bit words, 256-bit immediates and R = 776 registers (a declared convention, H3, supporting). Charged: every addition, AND, OR, XOR, shift, comparison, conditional branch and the one random word; every load and every store of a word, one operation each; every register move, one operation each. A conditional branch tests one register for zero (branch if zero or if nonzero, as RISC-V beqz and bnez); a comparison is a separate operation, charged wherever a branch needs one. The register file is memory (it is counted in Section 7) and is addressable: a load or store may name register j by its address.
The main loop has no loads, stores or moves: the generated straight line needs 773 registers (`allocate` assigns them; output plane j is written into the register that held input plane j, so the next batch reads the same registers); the batch counter, next-limit register and passing-budget counter take3 more: R=776. Between batches only registers 0 to 255 (the planes), the batch counter, next limit and passing-budget counter are live, so the stage-1 accumulator and the handlers' temporaries use registers 256 to 772, and the handlers read and write the planes in their registers 0 to 255 by address. The file of 776 registers is counted as memory: 24,832 bytes (Section 7).
Constants are immediates. The organizer's reference count C(r7) = 1,470 (14 + 208 r) is used only as the unit: Unit = 1,470 operations. Code is memory, and the cost model does not fix its format; the entry prices it. A gate of the step, of the stage-1 test or of the recovery circuit (XOR, AND or OR of two registers into a register) is one native 32-bit record of 4 bytes: a 2-bit opcode (XOR, AND, OR) and three 10-bit register numbers (776 registers are below 1,024), except the 1,546 packed recovery instructions, which use four-byte records with 8-bit opcode and three 7-bit operands; constants use the explicitly charged register pool and initialization described above. The generator writes exactly the 4-byte records (Section 3.6). Every other instruction (the branches of the stage-1 test, the limit compare and branch, loop control, handlers, setup, cut and slice, the recovery besides its circuit) is charged 9 bytes: an 8-bit opcode, three 10-bit register numbers and a 32-bit immediate (70 bits); at most 64 of them carry a 256-bit immediate instead (masks and constants of the handlers and the recovery), charged 37 bytes each. The WebAssembly images of the generator and of the scan are charged 36 bytes per wasm instruction. The 4-byte and 9-byte words are prices stated by the entry (H3), not measurements.

### 3.2 Circuit and split-filter main batch (44,155 operations)
Representation: a 32-bit word is 32 planes; plane j is a 256-bit integer whose bit l is bit j of the word of lane l. A rotation is a renaming of planes (no operation). XOR of words is 32 gates. Constants (the chaining value CV, the IV words of row c, the prefix words m0..m7 of K, the length and the flag word 10) are folded at build time. Each signal is a pair (node, polarity): the register holds the node's value and the true plane is that value XOR polarity, so complements are free.
Two-addend sums (`Gen.add`) are a ripple of full adders. The full adder is the pivot adder of 6ae36351 (`Gen.fa`): of three variable inputs two have the same polarity; with the third as the pivot p and the two equal ones x, y: u = x XOR p, sum = u XOR y, carry = (u AND (y XOR p)) XOR p; u and y XOR p have equal polarity, so the AND is one gate (an AND of two upright planes or an OR of two inverted ones): 5 gates. With one constant input k: sum = x XOR y XOR k, carry = x AND y (k = 0) or x OR y (k = 1). For k = 1 and x, y of opposite stored polarity the carry is built as yy OR (x XOR y), yy the operand whose polarity equals that of x XOR y, which reuses the sum's XOR: 2 gates. With two constants the plane passes through.
Three-addend sums (`Gen.add3`, the column of 10ce9f59 and 1b7bd746). BLAKE3 computes a = a + b + m twice per G call. When all 96 planes of a, b and m are variable (52 times at 7 rounds: the second sum of each diagonal call of round 0 and every sum with a word of x in rounds 1 to 6; every sum with a word of K uses two two-addend ripples; a K word k costs 61 - 2 ctz(k) gates in each of rounds 1 to 6 by the constant-fold rule below: nothing for 0 and 2^31 (adding 2^31 complements plane 31), 1 gate for 2^30 and 3 * 2^30), the three words are added in one ripple whose carry between columns is a pair of planes (u, U) standing for the value U ? 1 : 2u. Bit 0 is a pivot full adder whose carry enters as the pair (0, k). A column takes the three addend bits x, y, z and the incoming pair and returns the sum bit and the outgoing pair, x + y + z + c = s + 2 c':
- template 0: n5 = z ^ U, n9 = x ^ n5, s = y ^ n9, n6 = x ^ y, n8 = U | (z ^ u), n11 = !n6 & n9, u' = n5 ^ n11, U' = n8 ^ n11;
- template 1: w = y ^ U, n8 = z ^ w, s = x ^ n8, n6 = U | (y ^ u), u' = n6 ^ w, U' = n6 ^ ((z ^ w) & (x ^ w));
- form 2: for the four stored-polarity contexts in which both templates need 10 gates, a fixed circuit of AND, OR and XOR gates on the stored planes from an exact synthesis (table `COLLIB` of the program; each checked on all 32 input rows, and by the selftest through the whole step).
For each of bits 1 to 30 the generator builds the six addend orders with the three forms as dry trials (the new gates are removed again) and keeps the first with the fewest new gates; bit 30 builds only U'; bit 31 is s = x ^ y ^ z ^ U (3 gates). Every such sum costs 5 + 8 + 28 * 9 + 8 + 3 = 276 gates (two two-addend ripples: 308): the census of the 1,560 columns of bits 1 to 30 in this network is 1,456 columns of 9 gates (1,006 template 0, 418 template 1, 32 form 2) and 104 columns of 8 gates (74 template 0, 28 template 1, 2 form 2).
The constants of round 0 (from 4ea93391-bf85-4892-8244-ab531b900101). The four column calls of round 0 of block 2 have constant inputs (CV, IV, the d-row words 0, 0, 64, 10) and constant messages (K), so their outputs are constants. Diagonal call j = 4..7 has the constant inputs a, b, c, d and the variable messages (x words) mx, my. Its first sum a + b + mx is (a + b) + mx: two constants fold into k1 = a + b mod 2^32, then one two-addend ripple adds k1 to the variable word mx. Its first c + d adds the constant c to the variable d = (d XOR a) >>> 16 (the XOR with a constant is a complement of planes, free). By the constant-fold rules above, adding a constant k to a variable word costs: nothing below the lowest set bit j of k (carry 0); at bit j the sum is the complemented plane and the carry is the plane itself (no gate); 2 gates at each bit j + 1 .. 30 (one XOR for the sum, one AND or OR for the carry); 1 gate at bit 31 (the sum only). In total 2 (30 - j) + 1 = 61 - 2 ctz(k) gates for j <= 30, and 0 when k = 0 or k = 2^31 (j >= 31). The rest of each diagonal call (the all-variable a + b + my: 276, the c + d of two variables: 154, two XORs of words: 64) and every later round do not depend on the constants: the network has exactly 43,800 + T + 6 * sum_j cst(K_j) gates, where T is the sum of the eight costs and cst(K_j) the cost of a K word (61 - 2 ctz(K_j), 0 when K_j mod 2^31 = 0; the prefix price, here 0). The program's `--scan-check` verifies this on the generator itself (not on the formula) for the chosen P, K and three random candidates. The chosen P and K give (`round0_constants`):

| diagonal call (a, b, c, d) | k1 = a + b | ctz | gates | c | ctz | gates |
| --- | --- | --- | --- | --- | --- | --- |
| 4 (v0, v5, v10, v15) | 0x5C052000 | 13 | 35 | 0x8555D800 | 11 | 39 |
| 5 (v1, v6, v11, v12) | 0x891D4B00 | 8 | 45 | 0xE44AE900 | 8 | 45 |
| 6 (v2, v7, v8, v13) | 0x3410C0A0 | 5 | 51 | 0xD4C01D15 | 0 | 61 |
| 7 (v3, v4, v9, v14) | 0x549E0000 | 17 | 27 | 0xDC9B0800 | 11 | 39 |

T = 342, prefix price 0 (K = (0x80000000, 0, 0, 0, 0, 0, 0, 0)): objective 342, the scan's least (the row reference: T = 346 with a free prefix).
The generator builds the straight line at run time. No two gates of the network are equal and every gate is used (the reference generator `Gen`/`Step`, which would share equal gates and drop unused ones, finds none: the selftest prints 0 shared and 0 unused gates), so the machine generator of Section 3.6 builds the network in two passes and keeps no node table.
The mask walk: the circuit's 256 output planes are stored in registers exactly as the circuit produces them and are the 256 input planes of the next batch, so no operation complements a plane and the chain is x -> g(x) = f(x) XOR q. Equality under g is equivalent to equality under f (Section 1).
The generated line (`python3 bsrho.py --ledger`, `--selftest`): 44,142 gates = 36,215 XOR + 3,264 AND + 4,663 OR = **44,142 operations**, no complement operation. Per trail 172.48 operations including the stage-1 test and loop control, the gates alone 0.1173 unit, against 1 unit for a compression.
The generator runs once at the start of the attempt; its work is charged in the setup row (Section 3.3), its code and peak storage in Sections 3.6 and 7.

### 3.3 Loop, stage 1, handlers and the other events
Current loop body:44,142 + first11-plane filter11 + loop control2 =44,155 operations. The following paragraph records the inherited filter, superseded by Section10 for the current full-width algorithm. Stage 1 (`stage1`, `stage1_ops`): a DP has its 24 low bits all ones. The 12 lowest planes of digest word 0 (stored planes, upright: they are the planes of the next point) are ANDed (11 ANDs) into a register, and a conditional branch on that register being zero skips the passing-batch work and goes to the loop control: 12 operations (the AND is zero exactly when no lane has those 12 bits all ones, so no comparison is needed). On a passing batch the other12 planes are ANDed into it (12) and a branch on zero skips the hit handler (1); the result is the hit mask (a lane is a stage-1 hit when its 24 low bits are all ones), so the handler needs no complement. Then the batch counter is compared with the next limit and a branch goes to the slice check or the halt (2), and the passing-budget down-counter is decremented and tested for zero by one branch (2): 17 more operations, including the two operations of the passing-budget guard. The passing counter is explicit storage in register776 (one-based numbering), loaded with pmax + 1; its initialization uses the setup allowance and an existing immediate slot. Decrementing and branching on zero is the same two-operation pattern as the loop counter of the next paragraph, which the convention prices at two (the branch tests the register for zero; no separate comparison is charged). The halt occurs at the (pmax + 1)-th passing batch, exactly the halt point of the predecessor's increment, comparison and branch. The code row retains the predecessor's three-instruction (27-byte) allowance although the guard now uses two instructions. The stage-1 circuit is 8 AND words shorter (23 instead of 31), so the code image falls to 197,971 bytes and the largest table that fits grows to 131,225 keys; the plan keeps the certified table size tmax = 131,267 keys in 131,268 slots, with the same B and every probability term, and the memory peak falls to 1,048,572 bytes (Section 7). The test loses no event: a DP has all 24 low bits ones, so its batch passes and its lane is a hit. Passing batches are counted and halt the run beyond pmax = ceil((1 + 2^-10) B P12) + 64 (Lemma 2, Step 7); they are charged at the budget: pmax * 17.
Loop control, 2 operations in every batch: the batch counter is a down-counter loaded with B + 3,000 at the start; it is decremented (1 operation) and a conditional branch on it being nonzero (1 operation) is the branch back to the top of the loop (the stage-1 branch of a non-passing batch goes to the decrement; a passing batch reaches it after its handlers). When the counter reaches zero the loop falls through to the halt (a batch limit, a failure): the main loop runs at most B + 3,000 batches in every run, whatever the outputs of g, and the main row below is charged for exactly that many batches. The next limit (the next multiple of 2^48 or B, whichever is smaller; the number of batches done is B + 3,000 minus the counter) is compared only on passing batches (the 2 operations above), so a slice check and the halt at B come at the first passing batch at or after their batch, or at the hard stop: at most 3,000 batches late except with probability below 2^-134 (Section 4, Step 7), an event that bears on the success bound and not on the time bound. The main row is charged for B + 3,000 batches and the slice row for ceil((B + 3,000) / 2^48) checks.
Handlers (charged per event at the stated bounds; instruction sequences use the same registers):
- Stage-1 hit: per plane, read in place from its register (Section 3.1): load, shift right by the lane number, AND 1, shift left by the plane number, OR into the accumulator, address increment, plane counter increment, compare, branch (9 per plane, 2,304), find the lane in the mask (at most 8 halving steps of 5), window test of F < Tp (3 extractions and at most 12 further operations), counters. Total below 2,800; charged **2,800** per hit. The hit budget e2max is enforced by a halt.
- Finished trail (a DP, new start): key formation, the new start r + t' (1 add), insertion of the 256 bits of the new start in the lane, in the plane registers: per plane load, shift, AND 1, shift left by the lane number, AND with the complement of the lane bit, OR, store, address and counter increments, compare, branch (12 per plane, 3,072), lane arrays and counters (below 200). Total below 3,300; charged **3,800**. The table walk is charged separately per slot of the table: a lookup visits at most 3 S slots (the walk back to the start of the cluster, the walk forward over the runs, the scan of the key's run; S = tmax + 1 slots) and an insertion moves at most S entries one slot to the right; the 50-bit slot i lies at bit 50 i and spans at most two words, so a visit is at most 15 operations (offset arithmetic 6: 50 i = 32 i + 16 i + 2 i is three shifts and two additions of i; 2 loads, 2 shifts, OR, mask, test, branch, increment) and a move at most 27 (a read and a two-word read-modify-write, offset arithmetic included); charged **80 (S)** per finished trail (3 * 15 + 27 = 72 <= 80). At most tmax finished trails (a halt on a full table).
- Slice check (every 2^48 batches): the 256 births (load, subtract, compare, branch: 1,024), slice counter: charged **1,300** each. Cut trail: insertion of the new start as above plus bookkeeping, charged **4,200**; at most 1 cut trail (a halt on the second).
- Recovery. A pass-1 batch: the packed circuit on two lanes (1,546 operations, the last 8 of them the XORs with q), then the loop decrement and zero-test branch (2), call, return and the 8 moves of the digest (10), the direct packed two-lane DP predicate (17 operations, specified and derived in the opening section), the two finished flags (6), and the checkpoint countdown (decrement, zero-test branch: 2): **1,546 + 37**. A stored checkpoint pair: per lane the 256-bit point is extracted from the 8 packed words (shift, AND, shift, OR per word: 32), stored (1) and its address advanced (1); with the countdown reset, **80** per pair, at most 15,983 pairs including the initial pair. A pass-2 batch: the packed circuit plus the equality test of lane 0 and lane 1 on the 8 output words (8 shifts, 8 XORs, 7 ORs, 1 AND with the lane-0 mask, 1 zero-test branch = 25), countdown loop 2, call 2 and 8 moves: **1,546 + 37** (a single-lane walk needs no equality test and costs only 1,546 + 12: countdown loop 2, call/return 2, digest moves 8). Single-lane walks are charged separately from the final joint walk. Pass 2 runs at most 15 single-lane walks of at most D - 1 batches (the probe of P(0), at most ceil(log2(15,983)) = 14 bisection probes, with the last false aligned point retained) and one joint walk of at most D batches: at most 16 D batches. A probe besides its walk (midpoint, two checkpoint addresses and loads, insertion into lane 0 of the 8 packed words 24, extraction 32, compare, branch, update, loop): below 100, charged **100**, 16 probes. Call, d = l1 - l2, the quotient and remainder of d by D (14-bit quotient; a fixed 14-iteration binary long division uses at most 140 primitive operations, included in the 600-operation allowance), the final walk length and the output (the two 128-byte messages, written from P, K and the two points): **4796** (including100 for countdown bookkeeping and4096 for constant initialization). Pass 1 is bounded by its halt at c_r; pass 2 by the bisection.
- Setup and generator: 1 random word; the 256 starts r + t inserted in memory (256 x 3,100 = 793,600, each at most 12 x 256 + 28) and one reload; counters; fixed part charged 813,600, with the compression of P 817,600. The compression of P (block 1, 7 rounds: 8 * 7 G calls of 14 operations, the message schedule and the 8 output XORs, below 4,000) writes CV into the generator's constant table: charged 4,000. The generator: 1,279,048 primitive calls (two passes of 639,524 gate-constructor calls each, the dry trials of the three-addend columns included) and 44,142 emitted lines, each charged 500 word operations (at least 8 times the wasm fuel of the generator's measured run per call, Section 3.6, 8 word operations per wasm instruction as in Section 3.7): 661,595,000. Original setup and generator together662,412,600 operations; two billion added assembly/audit operations give the binding setup row2,662,412,600.
- Scan for P and K (offline, once; Section 3.7): 14,328,010,899,456,000,000 operations, charged in the time bound.
Code: 44,165 gate words of 4 bytes (the step 44,142 and the 23 ANDs of stage 1) and 1,546 packed-recovery words of 4 bytes, and 1,339 other instructions (loop control 2, the branches of stage 1 2, the limit compare and branch 2, passing-budget guard3 (the retained allowance; the guard uses2), handlers 1,060: the plane loops, the event logic and 60 for the table walk; the recovery besides its circuit 108; split-filter additions2: passes, checkpoints, bisection and moves; setup, cut and slice 160), of which at most 64 carry a 256-bit immediate.

### 3.4 Total
Every cost row is charged at its enforced cap, including failed trials, recovery, preprocessing and the development/analysis allowance. Let pmax = ceil((1+2^-10) B [1-(4095/4096)^256])+64, e2max = floor(2 B 256/2^24)+64, c_r = ceil(12.57 L), D = ceil(c_r/15982). The recovery charge is c_r*(1546+37)+15983*80+15*D*(1546+12)+D*(1546+37)+16*100+4796. The main row is 44155*(B+3000), the stage-1 row is U+21 (Section10), slices cost ceil((B+3000)/2^48)*1300, hits cost 2800*e2max, finished trails cost 131267*(3800+80*131268). Remaining rows are listed below. All processors' work is charged, not elapsed wall time.

```json
{
  "main": 58491683483567570000000000000000132465000,
  "stage1_rest": 2064763096660309973171650293804048431,
  "slices": 6118117205539164160654800,
  "hits": 113193718877661132812500000000179200,
  "finished": 1378991339080,
  "cut": 4200,
  "recovery": 52245639578739753258608216881349751929,
  "setup": 2662412600,
  "scan": 14328010901456000000
}
```
Total word operations = 58546107079961853842496125918622556855240. Divide by C(7)=1470. The submitted raw time upper bound is 124.90509660023. Memory <= 2^20 gives zero normalized memory penalty. The main computation and recovery are both charged; increasing recovery is not treated as free.

### 3.5 Register file
Convention H3: the machine has 776 registers of 256 bits. The generated line needs 773 (`allocate` gives the registers, 0 moves; the selftest executes the allocated code on a register file and compares it with the step); the batch counter and the limit take the other3. The claim assumes R >= 776; 776 is declared and counted as 24,832 bytes of memory. The file is addressable (Section 3.1); the handlers use it to read and write the planes in place.

### 3.6 Generator code and peak storage of the setup
The generator that builds the straight line at the start of the run is part of the machine code. It is the freestanding C program `GEN_C` embedded in `experiments/bsrho.py` (`python3 bsrho.py --gen-c`), the program of 7f3e749d-2c1e-4555-8c34-5e4ac9011927 with two changes: a constant table CV (the 8 words of the chaining value of block 2) initialises v0..v7 instead of the IV, and the flag word is 10. It builds the network of Section 3.2 (pivot adders, the constant-bit carry, the three-addend columns with their dry trials) and allocates the registers in two passes with no node table. Pass 0 builds the network and counts the uses of every node (8 bits per node). Pass 1 builds it again; every signal carries its register, an operand whose use count reaches zero frees its register (registers 256 and above; output plane j is pinned to register j), the result takes the lowest free register or a new one, and the 4-byte record (2-bit op, then dst, a, b as 10-bit fields) is written. A dry trial sets a flag under which a gate is counted and given a fresh node number but nothing is recorded, and the node counter is restored afterwards, as `Gen.add3` removes its trial nodes. This is possible because the network has no shared and no unused gate (Section 3.2) and its output gates are the last 256 gates in order (the generator checks the second, the selftest the first). The code of the generator is charged at its size compiled to WebAssembly, reported for the predecessor's constants with the toolchain of the earlier measurements: 2,221 instructions (clang 18.1.3, `clang --target=wasm32 -Os -mbulk-memory -nostdlib -Wl,--no-entry -Wl,-z,stack-size=2048`, `llvm-objdump -d`; the source of the row reference measures 2,221 with the same command); 36 bytes each = 79,956 bytes.
Its scratch (`gen_scratch`): use counts NMAX + 1 = 45,057 bytes (NMAX = 45,056, above the 44,399 nodes of the network); signal state 2,400 (16 x 32 state words 2,048, two 32-word temporaries 256, the free-register bitmap 96); constant tables 288 (IV, CV, K, permutation, G-call indices, the four synthesis columns); shadow stack 2,048; result record 68: 49,861 bytes.
Layout. The setup phase holds the main code (at its final size, 197,971 bytes; it is written as the generator emits it), the advice P and K (96), the counters (5,248), the register file (24,832, used by the setup to insert the 256 starts), the generator's code image (79,956) and its scratch (49,861): 358,226 bytes. The scan of Section 3.7 runs before it in the same region (its image and state are smaller than the generator's image and scratch; asserted by the program). In the search phase the same region holds the table (820,425 bytes) and the register file (24,832): main code + advice + counters + register file + table = 1,048,572 bytes. The memory of the entry is the larger of the two, 1,048,572 bytes.
Check of the generator (not the machine model, which is the byte account above): `GEN_C` with this entry's constants, compiled natively (clang 18.1.3 -O1, x86-64) with a small driver that calls `run()` and prints the records, emits the identical program: error 0, ninst 44142 nreg 773 nodes 44399 calls 1279048; the 4-byte instruction records equal one by one (op, dst and the unordered operand pair) to the register-allocated code of the Python generator (`allocate`). Its WebAssembly image run in wasmtime 25.0.3 with the linear memory capped at 2^20 bytes (`-W max-memory-size=1048576`) returns 0 (no error) with 80,054,943 fuel, against 661,595,000 operations charged for the generator in the setup row.
No other run determines a number of the claim: the circuit, its size, its registers, q and the instruction count come from the generator; the plan (Tp, B, c, c_r, tmax) is a deterministic computation of `plan(256)` from the stated formulas; the experiments and checks of Sections 1, 5 and 6 test the program and select nothing. P and K are the output of the scan of Section 3.7, a stated procedure that is charged.

### 3.7 Preprocessing: the scan for P and K
The block P and the prefix K are the result of a fixed procedure, the scalar C program SCAN_REF of Appendix B (`scan_ref ROUNDS START COUNT SEED TX`), run as `scan_ref 7 S C 1007 31` over the twenty parts (S, C) listed in the run over the candidates i in 0 .. 2^42 - 1 (twelve parts), the four parts [2^42 + k * 2^40, 2^42 + k * 2^40 + 210 * 2^32) and the four parts [2^43 + k * 2^40, 2^43 + k * 2^40 + 240 * 2^32), k = 0 .. 3 (12,128,987,643,904 candidates): block 1 is the 16 words (i mod 2^32, floor(i / 2^32), 1007, 0, ..., 0); CV is its chain value (7 rounds, flags 1, counter 0, length 64); for each column c = 0..3 of block 2 and each option o = 0..3 (m(2c) = floor(o / 2) * 2^31, m(2c + 1) = 2^31 if o is odd, else 0) the column call of round 0 is evaluated on (CV[c], CV[4 + c], IV[c], d_c) with d = (0, 0, 64, 10); the objective of an option vector is the sum of the costs of the eight constants of Section 3.2 (the c-outputs of the four columns and the four sums a(column c) + b(column c + 1 mod 4); diagonal call 4 + c takes a from column c and b from column c + 1), each 61 - 2 ctz(k) (0 when k mod 2^31 = 0), plus the prefix price (7 - 1) * cst(m(2c)) of each column (Section 3.2; m(2c + 1) is free). The least objective over the 4^4 option vectors is found by a pass over o0 and dynamic programming around the column cycle (the first strict minimum in loop order). A candidate is printed when its least objective is strictly below every earlier one; the result is the first index with the least objective. With TX = 31 the options are those of the scan of 4ea93391-bf85-4892-8244-ab531b900101 (only their numbering inside a column differs) and the price is 0.
The run. The procedure was evaluated by the AVX-512 program SCANV of Appendix B (gcc 13.3 `-O3 -march=native`, Intel Xeon Platinum 8488C, 16 consecutive candidates per 512-bit vector) in 20 processes, one per part: `scanv 7 0 274877906944 1007 31` (done ... best=350 (i=213435642504)); `scanv 7 274877906944 274877906944 1007 31` (done ... best=356); `scanv 7 549755813888 274877906944 1007 31` (done ... best=358); `scanv 7 824633720832 274877906944 1007 31` (done ... best=356); `scanv 7 1099511627776 274877906944 1007 31 350` (starting bound 350; done ... best=350, no line); `scanv 7 1374389534720 274877906944 1007 31 350` (starting bound 350; done ... best=350, no line); `scanv 7 1649267441664 274877906944 1007 31 350` (starting bound 350; done ... best=350, no line); `scanv 7 1924145348608 274877906944 1007 31 350` (starting bound 350; done ... best=350, no line); `scanv 7 2199023255552 549755813888 1007 31 350` (starting bound 350; i=2460998611770 cost=348); `scanv 7 2748779069440 549755813888 1007 31 350` (starting bound 350; done ... best=350, no line); `scanv 7 3298534883328 549755813888 1007 31 350` (starting bound 350; done ... best=350, no line); `scanv 7 3848290697216 549755813888 1007 31 350` (starting bound 350; done ... best=350, no line); `scanv 7 4398046511104 901943132160 1007 31 348` (starting bound 348; i=5290785637257 cost=346, stopped after its first 210 * 2^32 candidates); `scanv 7 5497558138880 901943132160 1007 31 348` (starting bound 348; no line, stopped after its first 210 * 2^32 candidates); `scanv 7 6597069766656 901943132160 1007 31 348` (starting bound 348; no line, stopped after its first 210 * 2^32 candidates); `scanv 7 7696581394432 901943132160 1007 31 348` (starting bound 348; no line, stopped after its first 210 * 2^32 candidates); `scanv 7 8796093022208 1030792151040 1007 31 346` (starting bound 346; no line, stopped after its first 240 * 2^32 candidates); `scanv 7 9895604649984 1030792151040 1007 31 346` (starting bound 346; no line, stopped after its first 240 * 2^32 candidates); `scanv 7 10995116277760 1030792151040 1007 31 346` (starting bound 346; i=12019076564510 cost=342, stopped after its first 240 * 2^32 candidates); `scanv 7 12094627905536 1030792151040 1007 31 346` (starting bound 346; no line, stopped after its first 240 * 2^32 candidates). Parts 1-12 are those of my 38e181d8 (parts 5-12 with the starting bound 350), parts 13-16 those of my 67f6192b (starting bound 348), and parts 17-20 were run with the starting bound 346 (the least objective of parts 1-16); a starting bound only suppresses lines whose objective is not below it, which cannot be the result. Each process of parts 13-20 was started on a range of 2^40 and stopped right after it reported that its stated number of candidates was done; only those candidates are part of the scanned set (the few evaluated beyond are charged as development runs). Before the dynamic programme SCANV compares a cheaper bound with the running best and skips the group when it is not below it for any of its 16 candidates. SCANV computes for every candidate a lower bound of its least objective: the same dynamic programme over the first-word options only (m(2c + 1) = 0), with every cost term whose constant has 16 or more trailing zeros counted as 0. It is a lower bound: setting m(2c + 1) = 2^31 instead of 0 changes the column's a-output only in bit 31, its c-output only in bits 23 and above and its b-output only in bits 16 and above (the second addition of the column call enters after the rotations by 16 and 12), so every cost term whose constant has fewer than 16 trailing zeros is the same for both values, and the others are at least 0. A 16-candidate group with a candidate whose bound is strictly below the running best is re-evaluated candidate by candidate with the scalar code of SCAN_REF, which prints; no candidate whose least objective is strictly below the running best is skipped, so the printed lines and the tie-breaking are those of SCAN_REF. SCANV's output was compared byte for byte with SCAN_REF's on the first 2^20 candidates and 2^23 candidates from i = 7 * 10^9 at 4 rounds with TX = 30 (seed 1004), 2^22 candidates from i = 3,000,000 at 6 rounds with TX = 31 (seed 1006), and 2^22 candidates from 0 at 7 rounds with TX = 31 (seed 1007), with identical output (as in my 38e181d8). The result is the least objective over the outputs of the processes and, among equal objectives, the least index, which is the first index of the scanned set with the least objective, exactly as SCAN_REF run over the parts in increasing order would give. Result: i = 12019076564510 with objective 342 (T = 342, prefix price 0), K = (0x80000000, 0, 0, 0, 0, 0, 0, 0). The Python function `scan_candidate` re-implements the evaluation of one candidate with the same tie-breaking, and `python3 bsrho.py --scan-check` checks that it returns K and the objective 342 for P_INDEX, and that the generator's gate count equals 43,800 + T + prefix price for P, K and for three random candidates with random options (so the scan's objective is exactly the step's gate count minus a constant). No number of the claim depends on whether the scan is optimal: the claim depends only on the gate count of the chosen P and K, a deterministic property of the generator (printed by `--ledger`, checked by `--selftest` and `--scan-check`).
Charge. SCAN_REF's evaluation was compiled to WebAssembly as a freestanding function with the same arithmetic and tie-breaking (the best candidate kept in a record instead of printed; clang 18.1.3 `--target=wasm32 -Os -mbulk-memory -nostdlib`): 1,201 instructions. Run in wasmtime 25.0.3 with fuel metering at 7 rounds and TX = 31, it uses 17,733 fuel (wasm instructions) per candidate (the difference of the least sufficient fuel for 300 and for 100 candidates, found by bisection, divided by 200). On the declared machine (256-bit words, Section 3.1) each wasm instruction is emulated by at most 8 word operations (a 32-bit addition is an addition and a mask with 2^32 - 1, a 32-bit rotation two shifts, an OR and a mask, a load or store with its address arithmetic at most 4, a comparison and branch at most 3, an i64 operation at most 4 (a 256-bit operation and a mask, with a carry fix for additions), a local get or set, call or return at most 2, and the trailing-zero count is written as a loop of shifts and tests whose wasm instructions are each counted by the fuel). The entry charges 1,000,000 word operations per candidate (at least 8 times the measured fuel), for the 12,128,987,643,904 candidates of the run and 2,199,023,255,552 further candidates for development runs and checks (the tail measurements of Section 0, the comparisons of SCANV with SCAN_REF, test runs and the evaluations of processes past the end of their parts): (12,128,987,643,904 + 2,199,023,255,552) * 1,000,000 = 14,328,010,899,456,000,000 operations, a row of N (3.4).
Memory of the scan: its image (1,201 wasm instructions, 43,236 bytes) and state (below 4,096 bytes: CV, the outputs and costs of at most 16 options per column, the dynamic programme, the result record and a 2,048-byte shadow stack) run in the setup region before the generator and are smaller than the generator's image and scratch (asserted in `phase_bytes`), so the peak of the preprocessing is the setup phase, 358,258 bytes, below 2^20. The scan leaves P and K (the advice); CV is recomputed from P by the attempt's setup (Section 3.3).
The claim declares preprocessing_log2 = 53.12: log2((662,412,600 + 14,328,010,899,456,000,000) / 1470) = 53.1139, the setup and generator row and the scan, both inside time_log2. The memory figure covers the preprocessing.

### 3.8 Memory and the scalar score
The scoring policy is `hashsmash-scalar-tm-v1`: score = timeLog2 + log2(memoryUnits) with memoryUnits = max(1, memory bytes / 2^20), that is time_log2 + max(0, memory_log2_bytes - 20). The program, its registers, counters, advice and table are 1,048,572 bytes (Section 7), not above 2^20 = 1,048,576; the claim states memory_log2_bytes = 20, and the term is 0: the scalar score is 124.90509660023

## 4. Success probability

Heuristic H1 (model premise, Section 5). Let F be a uniformly random function from 256-bit values to 256-bit values and N = 2^256. Write A_F for the procedure with every evaluation of g replaced by an evaluation of F (lazy sampling), and P_F for its success probability over the fresh word r and over F. H1 states that the probability that the single attempt succeeds on the fixed target is at least P_F. The premise compares two success events; it is not a statement about the entropy of r or about the target as a random object, and it is declared, not proved. Lemma 2 below is a theorem about F with no premise: its inputs are Lemma 1 (a statement about g itself) and the lazy-sampling facts of Step 1 (statements about F, exact for the adaptive choices of the program: which trails finish, are cut or abort depend on earlier outputs). H1 enters only in the passage from A_F to the real attempt; its clause (d) (Section 5) says that g has the collision hazard that F has by construction. The numbers below are printed by `python3 bsrho.py --loss` (the function `_lossq`); Appendix A recomputes them with its own copy.

Lemma 1 (a statement about g itself, no premise). Let x != y be evaluated inputs on two different finished trails with g(x) = g(y), both trails of length at most c_r. Both trails continue identically from g(x), so they end at the same DP with the same key and step 6 runs on them. Pass 1 reaches both DPs within c_r steps and keeps the checkpoints. With A the longer trail and d = l1 - l2, P(j): A_(j+d) = B_j holds for j = l2 (the common DP) and, once true, stays true (A_(j+1+d) = g(A_(j+d)) = g(B_j) = B_(j+1)); P(0) is false: if the start of B were A_d, every point of B would be a point of A, and as a finished trail repeats no point, g(x) = g(y) would force x = y. The bisection keeps P(lo D) false and P(min(hi D, l2)) true, so the first j with P(j) true lies in (lo D, min(hi D, l2)], and the joint walk from the retained A_(lo D + d), B_(lo D) reaches it within D steps; the pair returned there is a merge pair: a != b and g(a) = g(b), so f(a) = f(b). The recovery checks equality before it returns. Pass 2 needs at most 16 D batches (Section 3.3).
The key determines F (F < 2027 <= 2^11 and the key holds its 11 low bits), so equal keys of two DPs differ only if their bits above 156 differ. The table returns the stored trail number of a key exactly: the slot of an entry and the run structure give its 17 quotient bits, the slot stores the other39 (Section 7). The lanes do not interact: the generated step applies the same function to every lane (Section 3.2), so lane l holds g^b of its start after b batches, exactly as a single scalar chain would.
The stage-1 test loses no event: a DP has its 24 low bits all ones, so its batch passes the first 12 planes and its lane is a hit. A 46-bit key match without a merge ends the run (failure, cost bounded by one recovery).

Lemma 2 (for the random function F; no premise). Let LANES = 256, B batches, Q = 256 B = 0.99661 * 2^128 evaluations numbered t = 1, ..., Q batch by batch and lane by lane inside a batch, b(t) = ceil(t / 256) the batch of t; N = 2^256, theta = Tp / 2^122 = 1 / L, c = ceil(20 L) = 52460897712280843528517298876382618, c_r = ceil(12.57 L), S = 2^48, M = c + S + 3,000 (a slice check is at most 3,000 batches late, Step 7), N' = (1 - theta) N, q = Q / L = 129285.09983277602049850053727751755098218649547828673802840615536524637718684971332550048828125, tmax = 131,267, CMAX = 1 (the program halts when a second trail would be cut). Pi_m = (1 - 0/N')(1 - 1/N') ... (1 - (m-1)/N') is the probability that m independent uniform values of a set of N' elements are distinct. PP = Q (Q - 1) / (2 N') = 0.49660, H = (Q (Q - 1) / 2 + 2^18 Q) / N' = 0.49660. Let k = 131972 be the least integer with e^-q (e q / k)^k <= 2^-40, n2 = k + 257, p = e^(-c/L) >= (1 - theta)^c, p2(x) = e^(-(x-1)/L) (1 + (x - 1) theta / (1 - theta)) (decreasing for x > 2), p2 = p2(c). Let F be a uniformly random function on 256-bit values and P_F the success probability of the attempt when every evaluation of g is replaced by F (lazy sampling). Then, with no premise,
    P_F >= 1 - P_coll - P_delay - P_own - P_long - P_age - P_rec - P_dist - P_cut - 2^-40 - P_key - P_table - P_tiny,
where the exact formulas, including all tail and halt terms, are as follows. Let p2(x)=exp(-(x-1)/L)*(1+(x-1)*theta/(1-theta)), q=Q/L, and PP=Q*(Q-1)/(2N'). P_coll=Pi_Q/(1-kQ/N'); P_delay is the bin sum of Step4(d) with the same shift; P_own=Q*L/N'; P_long=M*Q*p*(q+256)/((1-p)*N'); P_age=PP*p2(c); P_rec=2*PP*p2(c_r); P_dist=PP*L*(Q+2^18)/N'. P_cut uses the upper bound in Step6; equivalently the conservative evaluated bound is 1-(1-p)^n2-n2*p*(1-p)^(n2-1)+(Q*L/N')*(1+(2+20)*exp(-10)+2*PP)+PP*p*(3+40). The finished-count loss is2^-40. P_key=choose(tmax,2)/(2^35*Tp); P_table=exp(-q)*(e*q/(tmax-59))^(tmax-59). P_tiny=Q*2^18/N'+k^2*L/N'+255*Q/N'+exp(-300+(exp(5)-1)*H)+2^-90. AppendixA gives each evaluated term.

The numbers are printed by `python3 bsrho.py --loss` (the function `_lossq`); Appendix A gives the bound evaluated in exact rationals and 130-digit decimals with outward rounding: P_F >= 0.39000000100039 >= 0.39 (the independently evaluated bound is 0.3900000010003956...). The program's B is an explicit integer selected to give a certified lower bound above 0.39, spending the margin of e6b316ce above 0.39. H1 (Section 5) is the only premise of this entry: it states that the real attempt succeeds at least as often as A_F.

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

Step 3 (a first collision with a good partner is output). Say that the pair (t, y) with tau = t and V_t = V_y is good when (G1) y is not on the trail of t, (G2) b(y) < b(t), (G3) the trail of y is short, (G4) rho(y) <= B - b(t) and a(t) + rho(y) <= c - 1, (G5) a(t) + rho(y) <= c_r - 1 and a(y) + rho(y) <= c_r - 1, and that it is undisturbed when no fresh evaluation of the trail of y after t, up to its first DP, is a collision. Claim. On a good undisturbed pair, if the run does not halt early (second cut, table full, stage-1 or passing-batch budget, key false match) and is outside E1 and E2, the program outputs a pair. Proof. Let X and Y be the trails of t and y. The input of X after t is V_t = V_y, the input of Y after y, so the evaluations that X performs after t are the evaluations Y performs after y, the j-th of them in batch b(t) + j for X and in batch b(y) + j for Y (Y does not restart before its DP, because its trail is short, hence never cut, and its first DP is the (rho(y))-th evaluation after y). By (G2) Y evaluates each of them strictly before X, so X only repeats points (they are not fresh). Undisturbed: the evaluations of Y after t are fresh and not collisions (those before t are not collisions, tau being the first), so the lottery of the lane of Y decides the DP: Y ends with a DP at its rho(y)-th evaluation after y, in batch b(y) + rho(y) < b(t) + rho(y) <= B (G4), inside the run, and the key of the DP is stored (the table is not full). X repeats it in batch b(t) + rho(y) <= B with the same DP and the same key; X has then done a(t) + rho(y) + 1 <= c evaluations, so no slice check cut it (a slice check cuts a trail of age >= c, and the age before its last evaluation is a(t) + rho(y) <= c - 1). The two trails are different (G1), finished, with the same key, of lengths a(t) + 1 + rho(y) and a(y) + 1 + rho(y), both at most c_r (G5), and the inputs of t and of y are different (t is fresh) with g(t) = g(y): Lemma 1 applies. QED.

Step 4 (the pairs that are not good, and the disturbance). Let W(t, y) be the event (tau = t, V_t = V_y) with xi_t = xi_y = 0 and work on N1 <= k - 1 outside E1 and E2. By Step 2, P(W(t, y) | xi) <= Pi_(t-1) / ((1 - kQ/N') N') <= 1 / ((1 - kQ/N') N'), and sum over t of P(W(t, y) | xi) is at most the sum over t of 1 / N', so at most Q / N'. A pair that is not good fails one of the following; each failure is bounded by the expected number of pairs of that kind times the hazard.
(a) (G1) fails: y is among the a(t) earlier evaluations of the trail of t; a(t) is at most g(t), the number of consecutive 0 coins just before t on its lane (g(t) as in Step 6 (ii)), E g(t) <= sum over i >= 1 of (1 - theta)^i <= L - 1, so the failure has probability at most Q L / N' = P_own.
(b) (G2) fails: y is in the batch of t before t, at most 255 pairs per t: 255 Q / N' (charged in P_tiny).
(c) (G3) fails: y is on a long trail. A long trail has at most M evaluations (it is cut at the first slice check at age >= c, at most S + 3,000 batches after it reaches age c, or finishes before), a y has at most Q partners t, and the number of long trails is at most the number of successes of the scan of Step 6 (i) (disjoint windows of c coins 0), with expectation at most p (q + 256) / (1 - p) there: M Q p (q + 256) / ((1 - p) N') = P_long.
(d) (G4) fails. rho(y) > B - b(t) means that the B - b(t) coins after y on its lane are all 0 (they lie in the batches b(y) + 1, ..., b(y) + B - b(t) <= B, inside the run), probability (1 - theta)^(B - b(t)) <= e^(-theta (B - b(t))) for each y. By Step 2 the pairs (t, y) with y < t contribute at most sum over t of (t - 1) Pi_(t-1) / ((1 - kQ/N') N') e^(-theta (B - b(t))), and (t - 1) Pi_(t-1) / N' = Pi_(t-1) - Pi_t, so, with b(t) <= ceil(b / 256) for t <= b and the sum of Pi_(t-1) - Pi_t over t in (a, b] equal to Pi_a - Pi_b, at most (1 - kQ/N')^-1 sum over the bins (a, b] (Pi_a - Pi_b) e^(-theta (B - ceil(b / 256))) = P_delay (the bins and the enclosures of Pi are in Appendix A). The second part, a(t) + rho(y) >= c: a(t) <= g(t) and rho(y) >= 1, so it requires g(t) + (rho(y) - 1) >= c - 1. If t and y are on different lanes the two coin sets are disjoint and g(t), rho(y) - 1 are dominated by independent geometric variables with values in 0, 1, 2, ...; the sum of two such variables is at least c - 1 only if a single i.i.d. sequence of coins has at most one 1 among its first c coins, hence among its first c - 1 coins: probability at most (1 - theta)^(c-1) + (c - 1) theta (1 - theta)^(c-2) <= p2. If they are on the same lane and (G1) and (G3) hold, y is on an earlier trail of the lane that is short, so it ended with a 1 before the start of the trail of t, and the two coin sets (those of rho(y) up to that 1, those of g(t) after it) are disjoint: the same bound. At most Q (Q - 1) / 2 pairs, each with hazard at most 1 / N': PP p2 = P_age.
(f) (G5) fails. The first part, a(t) + rho(y) >= c_r, is the second part of (d) with c_r in place of c: probability at most p2(c_r) per pair. The second part, a(y) + rho(y) >= c_r: the evaluations of the trail of y up to y are fresh and not DPs, so a(y) <= g(y), and xi_y = 0; the g(y) coins 0 before y, the coin of y and the rho(y) - 1 coins 0 after it form a run of 0s of length at least c_r, and the coins before and after y are disjoint and dominated by independent geometric variables, so the probability is at most p2(c_r) as in (d). At most Q (Q - 1) / 2 pairs, each with hazard at most 1 / N': 2 PP p2(c_r) <= 2 PP p2(12.57 L) = P_rec.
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
- S: the inputs of T before and at t are a(t) + 1 <= g(t) + 1 values; E[g(t) + 1] <= sum for i >= 0 of (1 - theta)^i = L, so E_S <= Q L / N' = 7.728e-06.
- X: E_X <= sum over pairs e' < t of P(sigma(e') + g(t) >= c) / N'. Different lanes: sigma(e') - 1 and g(t) are independent and dominated by geometric variables on {0, 1, ...}, so the probability is at most P(at most one 1 in c - 1 Bernoulli trials) = (1 - theta)^(c-1) + (c - 1) theta (1 - theta)^(c-2) <= p2. Same lane, e' = t - j 256: if a 1 lies between them the two runs of 0s are disjoint and the same bound p2 holds; if the j positions are all 0, the probability is at most (1 - theta)^j T(c - 1 - 2j) with T the tail above (T = 1 below 1); the sum over j of these is at most L e^(-(c - 2)/(2L)) (2 + (c - 1)/L). Hence E_X <= (Q / N') L e^(-(c-2)/(2L)) (2 + (c-1)/L) + PP p2 = 2.921e-08.
- J2a: two collisions, t (joining onto e') and t' on T' at a position in [e', f'(e')). If t' < t: for a given t', the e' with t' in [e', f'(e')) on the same lane are at most g(t') + 1, so the targets of t are at most the sum over collisions t' < t of g(t') + 1, and E_J2a1 <= Q L H / N'. If t' > t: the positions in the windows [e', f'(e')) of earlier joining targets number at most the sum of sigma(e') over collisions t, with expectation at most L Q (Q - 1) / (2 N') (E sigma = L), and each such position is a collision with probability at most (Q + 2^18) / N': E_J2a2 <= (Q + 2^18) L Q (Q - 1) / (2 N'^2). E_J2a = 7.676e-06.
- J2b: P(e' lies in a run of 0s of length >= c) <= (1 - theta) p2 (the 0s before and after e' are dominated by two independent geometric variables), so E_J2b <= PP (1 - theta) p2 = 2.15e-08.
- Y: P(g(t'') >= c - 1) <= (1 - theta)^(c - 1) <= e^(-(c-1)/L), times the collision hazard summed over t'': E_Y <= e^(-(c-1)/L) H = 1.024e-09.
So P(K >= 2) <= P(K_A >= 2, N1 <= k - 1) + P(N1 >= k) + P(K_B >= 1) <= P(Binomial(n2, p) >= 2) + E_S + E_X + E_J2a + E_J2b + E_Y + [P(N1 >= k), charged once as 2^-40]; P(Binomial(n2, p) >= 2) = 3.67e-08 and P_cut = 1.549e-05 (the program's `cut_halt`). There is no premise about K: the number of cut trails is bounded by this argument, and it needs no distribution of K. The bounds on S and J2a are not small (about Q L / N' each); they are the real cost of trails that close a cycle or join a path that is itself disturbed.

Step 7 (the early halts and the small terms). The attempt can end before it outputs the pair of Step 3 only by an early halt or by the events E1, E2, N1 >= k: the second cut (P_cut, Step 6); the recovery cap (P_rec, Step 4 (f)); the table full (finished trails are at most N1 + 59 outside 60 or more collisions, so tmax keys need N1 >= tmax - 59: P_table < 1.31414e-6); a key false match (P_key < 0.000123613: the stored ends are at most tmax fresh DP values, uniform on the DP class, and the key space is 2^35 * 2027 = 2^35 * 2027); the stage-1 budget e2max = 2 mu2 + 64, mu2 = Q / 2^24 = 2.021e+31: the fresh stage-1 hits are at most the sum of eta_t = 1[low 24 bits of V_t all ones] over the at most Q + 768,000 evaluations of the run (B + 3,000 batches, below), dominated by Binomial(Q + 768,000, 2^-24), above 1.5 (mu2 + 1) with probability at most e^(-0.108 mu2); the repeated hits after merges come from at most 60 colliding trails, each repeating at most M points that lie in at most 60 lane windows of total length at most M, and every such union of windows holds more than 2 M / 2^24 hits with probability at most e^(-0.386 M / 2^24), so with 240 M <= Q (checked: M < 5.247e+34, Q = 3.39e+38) the repeated hits are below mu2 / 2 except with probability below e^-1000; the passing-batch budget pmax = ceil((1 + 2^-10) mu3) + 64, mu3 = B P12 = 8.027e+34, P12 = 1 - (1 - 2^-12)^256: a batch passes the first 12 planes only if one of its evaluations returns a value with the 12 low bits all ones; given the history, a batch has such a fresh evaluation with probability at most P12 (at most 256 fresh evaluations, each uniform on 256-bit values and independent of the history), so these batches among the at most B + 3,000 batches are dominated by Binomial(B + 3,000, P12), above (1 + 2^-11)(mu3 + 3,000 P12) with probability at most exp(-2^-22 mu3 / 3) (Chernoff); the repeated evaluations are the at most 60 windows above, which hold more than 2 M / 2^12 values with the 12 low bits all ones with probability at most e^(-0.386 M / 2^12), so with 2 M / 2^12 + 3,001 P12 <= 2^-11 mu3 (checked: 2.563e31 < 3.919e31) the passing batches are at most pmax except with probability below e^-1000; the late limits: the batch counter is compared with the next limit (the next multiple of S, or B) only on passing batches; outside 60 or more collisions and E1 at most 60 lanes of a batch evaluate a non-fresh input (a non-fresh evaluation follows a collision on its trail), so a batch has at least 196 fresh evaluations, each uniform and independent of the history, and fails to pass with conditional probability at most (1 - 2^-12)^196; 3,000 consecutive batches without a passing batch have probability at most (1 - 2^-12)^588,000 < 2^-207, and with at most ceil((B + 3,000) / S) + 1 < 2^73 limits every slice check and the halt come at most 3,000 batches after their batch except with probability below 2^-134 (counted as a failure; the time bound N does not depend on this event, because the loop halts when its counter reaches zero, after at most B + 3,000 batches in every run, Section 3.3; a late slice check cuts only trails of age >= c, so Step 3 is unchanged, and M = c + S + 3,000 bounds every length); a recovery with no pair (a key false match, counted, or a start on another trail, 2^-100). The number of collisions: every fresh evaluation with xi = 0 is a collision with conditional probability at most (t - 1 + 2^18) / N' (L1), so E w^(number of collisions) <= exp((w - 1) H) for w = e^5 (the factor per evaluation is at most 1 + (w - 1)(t - 1 + 2^18)/N' <= e^((w-1)(t-1+2^18)/N')), and P(60 or more collisions) <= exp(-300 + (e^5 - 1) H). P_tiny collects Q 2^18 / N (E1), k^2 L / N' (E2), 255 Q / N' (Step 4 (b)), exp(-300 + (e^5 - 1) H), and 2^-90 for everything else of this step (the stage-1 and passing-batch budgets, the late limits, the recovery with no pair) and for the rounding of the factors 1 - kQ/N' and of the enclosures of Pi (each below 2^-96). This proves the lemma. QED.
Consequently the sum of the independently enclosed losses in AppendixA is below0.60999999953632, giving P_F>0.39000000100039>0.39. Rounded descriptive values elsewhere are not used as the bound; AppendixA's exact parameters and enclosed terms define the calculation.

Sensitivity to H1 (d): a collision hazard below the declared premise can invalidate the success bound. A new plan and resource calculation are required in that case; the older plan's numerical sensitivity values are not claimed for this revision.

## 5. Premise H1 and its evidence

H1 is the model premise of Section 4, stated for this entry's function g (block 2 with chaining value CV, prefix K and flag word 10). It is a premise about one fixed function g and about one attempt; it cannot be tested at width 256: the full 256-bit functional graph, trails longer than 2^40 and 2^128 evaluations cannot be observed. It is declared and not proved: an assumption, no proof is known. Its content, in the terms Lemma 2 uses, is four clauses: (a) for the inputs the search evaluates, the outputs behave as the outputs of F, uniform and independent, so that two distinct evaluated inputs collide with probability 2^-256 (this entry uses no input difference and does not claim that none exists); (b) the iterates of g from the starts r + t have the first-collision law of a random mapping; (c) whether an iterate is a DP is independent of the collision events and has probability 2027 / 2^122; (d) adaptivity: the program chooses its points, and which trails finish, are cut or abort, from earlier outputs of g; clause (d) is that this adaptivity does not lower the collision hazard, that is, for every fresh evaluation, given the whole history of the run and which later outputs are distinguished points, the output equals a given earlier non-distinguished output with probability at least 2^-256 (the lazy-sampling hazard that F has by construction, L1 of Section 4). Lemma 2 proves the bound for F from the hazard alone (the first collision of the run and the detection delay, no conditioning on which trails finish), and (d) is the premise that g has that hazard. P, K and the mask q fix the function g; H1 is stated for this g. The scan selected P and K by the gate count of the first round's constant additions only (a property of 8 constants of round 0, Section 3.2); it does not look at outputs of g, and the chosen chaining value is a 7-round compression output of an ordinary block. The selection fixes only low bits of eight constants of round 0 (a + b and c of the diagonal calls are multiples of high powers of 2): it changes how cheaply the first additions are computed, not the function they compute on x, which is still the full 7-round compression of block 2 with x entering every round through the words m8..m15 (in round 0 through the four diagonal calls, then through every later round); the collision hazard of g is a property of that function, about which H1 is the same premise as in 7f3e749d-2c1e-4555-8c34-5e4ac9011927. Nothing else in the success bound is heuristic: Lemma 1, the lazy-sampling facts, the first-collision bound, the Chernoff bounds, the budgets and the cut count are proved in Section 4 for F; Sections 3 and 7 are counts of the program. Sensitivity: if H1 overstates the target collision hazard, this plan need not achieve 0.39; a larger time budget and a fresh probability calculation are necessary. No quantitative retuned sensitivity values are asserted.
The two organizer experiments (Section 6) check that the program is right on the real target: the organizer recomputes every returned pair. They are program checks, reproducible observations consistent with the premise; no number of this entry is estimated from their counts, no interval is formed, and the entry does not rely on the independence of trials.
At width 18 a halt "recovery found no pair" (a trail start lying on another trail) is frequent; at width 256 it has probability below 2^-100 (Section 4). It happens equally for the ideal function.
Not tested: the full 256-bit functional graph; iterations of length above 2^40; the bit-sliced search above width 18. A deviation of g from H1 that raises the collision rate only helps; one that lowers it by eps requires a newly calculated larger budget.

## 6. Experiments

Two organizer experiments run the shipped program `experiments/bsrho.py` (it dispatches on the experiment id; the standard library only).
`bsrho-n18`: per trial, from the trial seed, one attempt of the 256-lane search at width n = 18 (DP = low 2 bits all ones, plan(18): 8 batches, the stage-1 test, the quotient-filter table, the cut rule, the recovery with checkpoints on the packed circuit) on the target chain g (block 2 = K || x after the block P, the low 18 bits of g); the trial returns the two 128-byte messages P || K || x, P || K || y when the attempt succeeded and two nulls otherwise. The checked event is that the complete 7-round digests (organizer reference, two-block chunk) agree in the low 18 bits and the messages are distinct. Observations (untrusted): the same attempt on an ideal function, and one family-law run with a fresh prefix at n = 12.
`proj-k0-w256`: per trial, 1024 points of the target at width 256 evaluated with the bit-sliced circuit (source by trial index mod 3: uniform inputs, counter inputs r + i, iterates of g), returning the two 128-byte messages of two points whose digests agree in the low 20 bits when the set contains such a pair. The digests are recovered from the stored planes by XOR with q. The checked event is that the digests agree in the low 20 bits and the messages are distinct. Observations (untrusted): the source and the number of equal pairs in the low 20 bits.
They check the circuit at full width, the bit-sliced search, lane insertion and extraction, the table, the recovery, the mask q and the message construction with P and K on the real target. They do not measure the cost or the success probability at width 256. Local emulation of the organizer request (`python3 -I bsrho.py`, JSON request on stdin, 256 trials of each experiment, the organizer's default trial count, with seeds derived from SHA-256 of the experiment id and trial number; every returned pair rechecked with `verifier/blake3.py` at 7 rounds on the complete 128-byte messages against the manifest's event): bsrho-n18 trials 256 pairs verified 171 bad 0 null 85 seconds 8.2; proj-k0-w256 trials 256 pairs verified 84 bad 0 null 172 seconds 5.1. Before any trial the program asserts that the generated step has 44142 gates = 43800 fixed + the scan objective 342 of P_INDEX (proof 3.2, 3.7), so the organizer's run of either experiment also checks the step's gate count and the prefix price; a failed assertion fails the run.

## 7. Memory

Table: 131,268 slots * 50 bits = 820,425 bytes (the table region is empty until the search starts; the slots are packed, slot i at bit 50 i). It is a quotient filter (Bender et al., VLDB 2012; the stored key bits implied by the slot as in eprint 2011/387 Section 2 and 2017/581): S = tmax + 1 = 131,268 slots, l = floor(log2 S) = 17. The 46-bit key is split into the quotient (its top 17 bits), which is the home slot, and the remainder (29 bits). A slot holds 50 bits: the remainder, the 18-bit trail number t and three bits (occupied: some stored key has this home slot; continuation: the entry continues the run of the slot before; shifted: the entry is not in its home slot). The entries of one quotient form a run; runs lie in quotient order, shifted right cyclically past used slots; a lookup walks back to the start of the cluster and forward one run per occupied home slot to the key's run and scans it, an insertion places the new entry at the end of its run and moves the following entries up to the first empty slot one slot right (class `QF` of the program, `find` and `put`; the selftest compares it with a dictionary). At most tmax = 131,267 keys are stored (a halt on a full table), so a slot is always empty and every walk ends. No length is stored (a length is at most c_r and is recomputed by pass 1 of the recovery).
Code: 44,165 gate words of 4 bytes (the step 44,142, the 23 ANDs of stage 1) + 1,546 packed-recovery words of 4 bytes + 1,339 other instructions * 9 bytes (loop control 2, the stage-1 branches 2, the limit compare and branch 2, passing-budget guard3 (the retained allowance; the guard uses2), handlers 1,060, recovery besides its circuit 108; split-filter additions2, setup, cut and slice 160) + 64 * 28 bytes (at most 64 of them with a 256-bit immediate, 37 bytes each) = 176,660 + 6,184 + 12,051 + 1,792 + 900 initializer code + 384 pool = 197,971 bytes.
Counters:5248 bytes, register file24832 bytes and advice96 bytes. Code197971 and table820425 give search1048572. Setup is at most607964. During recovery retain only registers0..127,4096 bytes; all code other than the discarded176660-byte mainline remains resident. The discarded upper648 registers20736 bytes, mainline176660, table820425 and trail arrays5120 form1022941 contiguous bytes, holding15983 checkpoint pairs1022912 bytes. All other live code,128 counter bytes and advice are outside that region. The entry captures its selected trail numbers and r into retained controls before overwriting. No high register is used by arithmetic after recovery starts.
The code image is197971 bytes. The certified table remains131267 keys in131268 slots (820425 bytes), giving the explicit peak1048572. Extra memory is not used to change the probability certificate. The C mainline generator's output array remains unchanged because it stores only44142 four-byte Boolean gates. The additional recovery assembler's code, scratch and output are charged explicitly in the opening section.

## 8. Heuristics, conventions and what is credited

The premises of this entry are those of 4ea93391-bf85-4892-8244-ab531b900101 and 7f3e749d-2c1e-4555-8c34-5e4ac9011927: H1 (the model premise of Sections 4 and 5, clauses (a) to (d), score-critical) and H3 (the 776-register machine convention with the zero-test branch and the addressable register file, and the instruction charges, 4 bytes per register-only gate of the step and of the stage-1 test, 4 bytes per packed-recovery instruction and 9 bytes per other instruction, 37 for at most 64 with a 256-bit immediate, 36 bytes per wasm instruction of the generator and scan images, supporting). P and K are declared advice (96 bytes); their choice is a stated procedure charged in the time bound. There is no polarity climb.
Credited: the whole program, the two-block form with the scanned first block, the constant analysis of round 0, the scan procedure, the generator with a chaining-value table, the wasm measurement method and the independent-recomputation method of Appendix A are mpjunior92's 4ea93391-bf85-4892-8244-ab531b900101 (B3R3cv, at 3 rounds), which credits Jbenisek's 7f3e749d-2c1e-4555-8c34-5e4ac9011927 for the program, search, handlers, recovery, ledger method, the success proof of Section 4 and the experiments (and its lineage: 2c5a749b, 3c2d1220, b9f7a2bc, a40617e4, 0a9640ed, 62cfd777, 3356413f, e479cbbf and others named there); the credits of 7f3e749d-2c1e-4555-8c34-5e4ac9011927 carry over: mitchuski's 10ce9f59 and 1b7bd746 (the three-addend column with the carry pair, its templates, the boundary columns, the choice by dry trial; the pair encoding is the MDFA block of Demenkov, Kojevnikov, Kulikov and Yaroslavtsev, 2010), 0xplemonade's 11d961ad (a column circuit per stored-polarity context; the four form-2 circuits are from Jbenisek's exact synthesis) and c1e9a797 (the 4-byte gate record), jungjipdo's 6ae36351 (the pivot full adder and the mask walk g = f XOR q), the constant-bit carry fold suggested by Grok (xAI). The two-block form with a fixed first block declared as advice is from Jbenisek's a72f48eb, fc39027a and 3356413f. The scan extension belongs to predecessor 42172756-d71b-4492-87f7-552ae82d7b92. New here is solely the reduction of the explicit batch budget B within the certified success margin above 0.39; the two-operation down-counter charge for the passing-budget guard is credited to e6b316ce. The independent arithmetic of Appendix A is retained and recomputed.

## Appendix A. Independent scalar bound calculation

No candidate imports, hash evaluations, collision searches, or participant experiments were run to obtain these numbers. Independent rational and Decimal arithmetic evaluated the stated ledger and Lemma 2 at 130-digit precision. This calculation is arithmetic about the published inequality, not empirical evidence for H1. Research and numerical planning work is covered by the inherited development allowance of 2,199,023,255,552 candidate-equivalents at 1,000,000 word operations each; the scalar calculation and its development consume only a negligible part of that allowance. The retained scan allowance is not reduced.

The cap is KR=1257/100, with L=2^122/2027. Passing-batch guard cost is17 operations total per passing batch (12 ANDs of the additional planes, the hit branch, the limit compare and branch, and the guard): the guard is a down-counter decremented and tested for zero by one branch, two operations (the predecessor's increment, comparison and branch cost three; the earlier 15 omitted the guard). The extra register is32 bytes, and the code row keeps the predecessor's three-instruction (27-byte) guard allowance; the stage-1 circuit is 8 AND words shorter, so the code image is197971 bytes and the memory peak1048572 bytes, while the updated table and probability terms are explicitly recalculated below. All ceilings below are integer ceilings. B is fixed explicitly rather than chosen by the floating-point helper. To bound Pi_m use upper exp(-m(m-1)/(2N')) and lower exp(-m(m-1)/(2N')-(m-1)m(2m-1)/(6N'^2)); m/N' is far below 1/2, so the second exponent safely bounds the logarithmic remainder. Delay uses 2,000 bins up to Q-120*256*L and 20,000 thereafter; all edges round down to integers, and each bin uses the upper Pi at its left endpoint and lower Pi at its right. The delay exponent uses B-ceil(right/256). Each final positive loss term is inflated by relative 10^-40, substantially exceeding accumulated rounding error at 130 digits. Subtract their sum from 1.

```json
{
  "B": 1324689921494000000000000000000000000,
  "Tp": 2027,
  "tmax": 131267,
  "c": 52460897712280843528517298876382618,
  "cr": 32971674212168510157673122343806476,
  "D": 2063050570151952831790334272545,
  "e2max": 40426328170593261718750000000064,
  "pmax": 80346787939897723213941365107801560,
  "k": 131972,
  "n2": 132229,
  "q": "129285.09983277602049850053727751755098218649547828673802840615536524637718684971332550048828125",
  "parts": {
    "main": 58491683483567570000000000000000132465000,
    "stage1_rest": 2064763096660309973171650293804048431,
    "slices": 6118117205539164160654800,
    "hits": 113193718877661132812500000000179200,
    "finished": 1378991339080,
    "cut": 4200,
    "recovery": 52245639578739753258608216881349751929,
    "setup": 2662412600,
    "scan": 14328010901456000000
  },
  "total": 58546107079961853842496125918622556855240,
  "time": "124.9050966002265089673048467825947079266101242206107063045392203305994182420966585786994284380800209",
  "P_lower": "0.3900000010003965474593",
  "terms": {
    "collision": "0.6086013883603424522498875691532016884822359872574163398770444072404098693799860010876266462471821124303602554847545978933102509013",
    "delay": "0.001200457815311507578891474297853239126917322036832834213247930385340972730495313815577044788687437480472901623728804371180611097591",
    "own": "0.000007682118990169790494704501740993125946858456137349837651866145315590936179537902629803668594054730648855738265018314737997657093915",
    "long": "4.102314652820313437285378811070850702628248698244972608902633483202912127336746558797091675515307227921574941162261187414318243755E-8",
    "age": "2.149459001730548219502147828193287772656250339184766215380315171171043048471679788467846544840945259158541973391954121349118238347E-8",
    "rec": "0.00004683038358019323869319701749905617675159259946840425217184752627246306775394135658389335975767753732987528173651298250653154475678",
    "dist": "0.000003814876992052489270509501910283737259894292488111837423281308450152664987404825530937266454866389525601113593728401641235463340878",
    "cut": "0.00001540069175944366203691090399385185911091428192900359960552110031651820003291553811939061752981552181542587432750856670299193751858",
    "finished": "9.0949470177292823791503906250000000000009094947017729282379150390625E-13",
    "key": "0.0001237012871816068828899870968006135915145658975090832322225761225379977722619634928465712876171682289097187962506166748889985199803",
    "table": "6.609467999864381424501994745450640917420549519545665527769737843453085248539410883543518677489002870066894049008032192405403232023E-7",
    "tiny": "8.077947299744557865498088134431973540606039210847874308757041219417642297756276123747104759772451131662896927391097802772087956307E-28"
  }
}
``````

In particular k=131972 is the smallest integer satisfying exp(-q)*(e*q/k)^k <= 2^-40, and n2=k+257=132229. This analytical Chernoff cutoff is distinct from tmax=131267. The proof never requires k<=tmax: k bounds the number of lottery DPs in the extended Q-evaluation process, while table-full is charged independently by P_table. At these parameters q<tmax-59, so that separate Chernoff tail is applicable. Both early halts remain part of the success union bound. The older planner first restricted q using k<=table capacity; removing that planning restriction does not remove the actual table-capacity failure term. P_table is now about1.31410e-6 and is fully charged. Probability bound >0.39000000100039, hence>0.39 for F; H1 transfers it to the fixed target. The time logarithm is<124.90509660023. The rounded bound is certified by the displayed 100-digit logarithm with more than ten guard digits. No human acceptance is implied.

The technical side conditions from Step 7 remain true: 0.108 Q/2^24 > 1000, 240 M <= Q, 2^-22 mu3/3 > 1000, 2 M/2^12+3001 P12 <= 2^-11 B P12, and 0.386 M/2^12 > 1000. For example M is below 5.278e34, Q is above 3.391e38, so 240 M < 1.267e37 < Q; the passing-batch inequality has left side below 2.578e31 and right side above 3.919e31. The larger c_r affects only recovery, not M or the cut bound. Memory and maximum trail count are unchanged. Reduced-width experiments use their original recovery cap c+Sb and are unaffected by KR.

## Appendix B. The scan (C programs of Section 3.7)

SCAN_REF defines the procedure (compiled with `gcc -O2`; its evaluation of one candidate is also the Python function `scan_candidate` of the program). SCANV is the AVX-512 evaluation used for the run (compiled with `gcc -O3 -march=native -DNXC=2`, NXC = 2^(32 - TX), the number of first-word options); its output was compared byte for byte with SCAN_REF's: the first 2^20 candidates and 2^23 candidates from i = 7 * 10^9 at 4 rounds with TX = 30 (seed 1004), 2^22 candidates from i = 3,000,000 at 6 rounds with TX = 31 (seed 1006), and 2^22 candidates from 0 at 7 rounds with TX = 31 (seed 1007), with identical output (as in my 38e181d8).
```c
/* SCAN_REF (scalar reference of the scan of proof 3.7; defines the procedure).  Generalised scan for P and K (block 1 = (i mod 2^32, i >> 32, seed, 0, ..., 0)).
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
/* SCANV: AVX-512 evaluation of the scan of proof 3.7 (SCAN_REF), with a lower-bound prefilter before the cycle DP; generalised scan for P and K (block 1 = (i mod 2^32, i >> 32, seed, 0, ..., 0)).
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



Historical predecessor refinement is preserved in its published archive; the present binding ledger is Section 3 and Appendix A.


## 9. Zero-test branches in pass-two recovery

Direct derivative of submission 127e4f1c-8ed6-4256-8f36-ff7e985f9a2e.
This revision changes only the pass-two control instruction ledger. Under the
existing H3 convention a conditional branch tests a word for zero directly.
The equality reduction already computes a masked word z whose value is zero
exactly when the two packed lanes agree. Branch directly on z: the additional
comparison previously charged before the branch is unnecessary. Thus equality
cost is 8 shifts + 8 XORs + 7 ORs + 1 AND + 1 zero-test branch = 25.

For each single-lane probe walk, initialize a remaining counter to rd, the
existing remainder of the alignment distance modulo D. The existing fixed
probe allowance covers that initialization. A zero length walk is bypassed
by the existing probe control. Each executed step uses one decrement and one
zero-test loop branch, replacing increment, comparison and branch. The
per-step overhead is therefore 12 (2 loop + 2 call/return + 8 digest moves).

For the final joint walk initialize its counter to min(hi*D,lb)-lo*D, already
computed by the existing fixed recovery allowance. Each nonterminal step uses
the same two-operation countdown. The equality branch on z exits on a match;
otherwise countdown controls termination at the identical bound. Its per-step
overhead is 25 + 2 + 2 + 8 = 37. The call/return and all eight moves remain
charged. No new routine, code allocation, table capacity or checkpoint is used.
The old static instruction allowances are retained conservatively.

The semantic Python experiment uses Python ranges for these bounded loops; it
already branches on equality directly. This change specifies the native
instruction sequence, rather than claiming Python runtime measurements.
Every branch executes the same number of hash steps and returns the same pair
as before, on every input, so the success certificate and H1 premise are
unchanged. The changes save 15D + 2D = 17D charged word operations, using the
predecessor's conservative walk caps. Zero-length paths and counter setup remain
within the unchanged fixed allowances. The search and setup memory bounds are
unchanged. No new empirical claim or full-scale collision is asserted.


## 10. Weighted split-filter work budget

Direct derivative of 0735ec89-f63e-4869-8a7e-9b8b67628324 (the prior
zero-test recovery submission). This section supersedes the inherited
12-plane first-stage implementation, its passing-count guard and its cost
row; all target, DP, search, table, recovery and probability parameters remain
unchanged. The first11 planes are ANDed (10 operations), followed by a branch
on zero (1). This is the unconditional11-operation filter. If it passes,
subtract5 from a remaining work counter, compare with zero, and branch if
negative (3 operations), then AND plane11 and branch on zero (2 operations).
These five operations are the first passing category. If the first12 planes
pass, subtract16 from the same counter (1), AND the remaining12 planes (12),
branch on zero to skip hits (1), and compare/branch for the next limit (2):
16 operations, the second category. The existing hit handlers, slice handlers
and their charges are unchanged. The counter replaces the old passing-budget
counter, in the same register. It may be a signed256-bit word: all bounds are
far below2^255. The main batch countdown remains unchanged.

Let Pj=1-(1-2^-j)^256 and pj=ceil((1+2^-10)*B*Pj)+64 for j=11,12.
Initialize the remaining work counter to U=5*p11+16*p12. If neither category
count exceeds its pj bound, the counter is never negative at a check. A
second-category debit may make it negative; the next first-category check
then halts. Between those points there can be arbitrarily many unconditional
main batches, all already charged under the hard B+3000 limit, but no further
second-category event. At most one16-operation category overshoots U, then
one5-operation category triggers the halt. Thus U+21 bounds guarded work on
every run, independently of probability. Guard arithmetic and comparisons
are included in the category weights. Even early guard exits are charged
the full five operations. Counter initialization uses the same existing
setup slot and allowance as before.

The old p12 analysis is unchanged. For p11 the identical Step7 argument
applies with11 in place of12: fresh passing batches are dominated by
Binomial(B+3000,P11), and at most60 repeated windows contribute at most
2M/2^11 except with probability exp(-0.386*M/2^11). Exact rational
arithmetic verifies 2M/2^11+3001*P11 <= 2^-11*B*P11 and
2^-22*B*P11/3>1000 for the retained M=c+S+3000. Therefore the added
category-tail probability is below2*exp(-1000). It is absorbed into the
existing2^-90 tiny-loss allowance: the originally enumerated tiny budget
events are bounded far below that allowance, and adding these two tails
does not exhaust it. No assumption of independence between the categories
is made; their failures are union-bounded. The original p12 guard no longer
exists, but its old tail remains in the union bound as a sufficient good
event. On that event and the p11 good event, all semantic search behavior is
identical to the predecessor. The same probability certificate therefore
continues to lower-bound success; the tiny allowance covers the additional
tails. Late limit detection still uses first12 passes, exactly as before.

Static code: the split first-stage branch adds one9-byte record. Replacing
the old three-record passing-guard allowance by a three-record first debit
and a one-record second debit adds one more record. Thus two extra9-byte
records suffice. Section9 removed three native records from recovery (two
loop comparisons and one equality comparison). Reclaim only two of those
records, reducing its allowance110 to108; retain the third as slack. The
total1,339 nine-byte records and197,971-byte code bound remain unchanged.
The23 Boolean AND records are unchanged:10+1+12 instead of11+12. The same
776-register file,131268-slot table and15983 recovery checkpoint pairs fit
the original1,048,572-byte peak. All memory and initialization bounds remain.

The semantic source implements the new full-width filter and weighted guard.
Reduced-width experiments retain their original filter, guard and parameters.
No claim is made that reduced-width runs test full-scale tail probabilities.
The exact integer ledger is:

{
  "total": 58546107079961853842496125918622556855240,
  "time": "124.9050966002265089673048467825947079266101242206107063045392203305994182420966585786994284380800209",
  "bound": "124.90509660023",
  "p11": 155842897924389280349717690415844690,
  "p12": 80346787939897723213941365107801560,
  "U": 2064763096660309973171650293804048410,
  "main": 58491683483567570000000000000000132465000,
  "stage1_rest": 2064763096660309973171650293804048431,
  "recovery": 52245639578739753258608216881349751929
}

All non-filter rows retain the previous integer values. Independent Decimal
arithmetic supplies the displayed logarithm and upward rounding. H1 and H3
remain explicitly required. This is an average-case random-function analysis
with an enforced worst-case operation budget, not a measurement of physical
hardware throughput or a proof of the fixed target's random behavior.


## 11. Slice limits from the loop counter, a four-level filter, an in-place recovery loop with a prefiltered DP test and a tighter hit budget (supersedes Section 10's filter and row, the passing-batch limit compare, the recovery step overheads and e2max)

Base: this entry's own 8e1af554-e906-4c7a-9097-b21a3c174235 (Sections 1 to 10 above) and its
successors f52b425c / 48f56646 / 90aa6343 (late-limit layouts, the loop-counter limits). The idea of moving a debit to a deeper plane
is the cascade of 441cc9d1-89b4-4882-b7c6-1d04cd49f595 (newjordan). The target, the walk
g = f XOR q, P, K, q, the DP predicate, B, Tp, c, c_r, the table, the checkpoints, the recovery,
the register count, the code records, the memory peak and the probability certificate are
unchanged. This section supersedes (i) the stage-1 filter, its guard, the per-batch filter count
and the stage1_rest row of Section 10 and of Sections 3.2-3.3, and (ii) the way the slice checks
and the halt at B are triggered (Section 3.3, "Loop control"; Step 7, "the late limits"). The
reduced-width experiments keep their filter, guard, loop, recovery cap and e2max (the program's
`n != 256` paths). It also supersedes (iii) the per-step overheads of the recovery walks (Section
3.3, "Recovery": 37, 37 and 12 operations) and (iv) the stage-1 hit budget e2max = 2 mu2 + 64 of
Step 7; see 11.7, 11.8 and 11.9.

### 11.1 Loop control: the down-counter ends each slice segment

Previously the batch counter was a down-counter loaded with B + 3,000 (zero = hard stop), and
the next limit (the next multiple of S = 2^48, or B) was compared with the batch count on every
passing batch (2 operations), so a slice check or the halt came at the first passing batch at
or after its batch (at most 3,000 late, Step 7).

Now the loop runs B batches split into segments: the first segment has B mod S =
273,613,408,174,080 batches, every later one S (B is not a multiple of S; there are
ceil(B / S) = 4,706,244,004,260,895,508,196 segments). The per-batch loop control is the same
two operations as before: decrement the down-counter, branch back if nonzero. When it reaches
zero the loop falls through to the segment handler instead of the halt: decrement the
slices-left register and branch on zero to the end of the search (2); run the slice check
(unchanged: cut every trail of age >= c, SLICE_OPS); reload the down-counter with S (1); jump
back (1). The handler replaces the old limit handler, which compared the batch count with B,
branched, ran the slice check, computed the next limit min(limit + S, B) and jumped back, so it
needs no more instruction records. The register that held the next limit now holds slices-left
(776 registers, unchanged). Where a handler needs the absolute batch number (a trail's birth at
a finished trail or a cut, the ages of a slice check), it computes
B - (slices_left << 48) - counter, 3 operations.

Consequences: (a) the 2-operation limit compare leaves the passing path; its 2 records are
dropped. (b) Slice checks occur exactly at batches B mod S + i S and the search ends at exactly B
batches in every run: no check is late, every gap between checks is at most S, so every trail
is cut by age c + S. Lemma 2 keeps M = c + S + 3,000 as an upper bound of every trail length (it
remains valid, with the same numbers); Step 7's "late limits" event now has probability 0. (c)
The main row and the slice row keep their charge of B + 3,000 batches (an upper bound of the B
executed). The slice row is charged per boundary at SLICE_OPS + 4 (segment control) + 3
(batch number) = 1,307 operations; the events row adds 3 operations per finished trail and the
cut row 3 per cut (the batch number). The reduced-width experiments keep their old loop.

### 11.2 The filter (native sequence, full width)

A batch "passes j" when the AND A_j of its first j stored planes is nonzero; P_j =
1 - (1 - 2^-j)^256 bounds the probability that 256 fresh lanes pass j (P10 = 0.221294,
P12 = 0.060594, P14 = 0.015504, P17 = 0.001951).

- Unconditional, every batch, 10 operations: AND planes 0..9 (9) and branch on zero (1). The
  batch body is 44,142 + 10 + 2 = 44,154 operations (was 44,155).
- First category, every first-10 pass, 6 operations: subtract 6 from the remaining-work
  counter, compare with zero and branch if negative to the halt (3); AND planes 10 and 11 (2);
  branch on zero (1).
- Second category, every first-12 pass, 4 operations: subtract 4 (1); AND planes 12, 13 (2);
  branch on zero (1).
- Third category, every first-14 pass, 5 operations: subtract 5 (1); AND planes 14, 15, 16 (3);
  branch on zero (1).
- Fourth category, every first-17 pass, 9 operations: subtract 9 (1); AND planes 17..23 (7);
  branch on zero to skip the hit handler (1).

The semantic `stage1` returns None unless the batch passes 17, and the hit mask A_24 (possibly
0) otherwise. A DP has its 24 low bits all ones, so its batch passes 17 and its lane is a hit: no
event is lost.

Static code. The 23 stage-1 AND gate records are unchanged (9 + 2 + 2 + 3 + 7). The 9-byte
records of the filter are: the branch after plane 9, the guard (3), the branch after plane 11,
the debit at 12, the branch after plane 13, the debit at 14, the branch after plane 16, the
debit at 17 and the hit branch: 11 records (STAGE1_CODE = 11). The two records beyond Section
10's 9 come from the recovery restructure of 11.7, which removes at least 7 records (RECOVERY_CODE
108 -> 106; Section 10's slack record is kept). The 1,339 nine-byte records, the 197,971-byte
image, the 776-register file, the 131,268-slot table and the 1,048,572-byte search peak are
unchanged (`--ledger`).

### 11.3 The work budget

Let p_j = ceil((1 + 2^-10) B P_j) + 64. The counter starts at U = 6 p10 + 4 p12 + 5 p14 + 9 p17.
The only check follows the first-category debit. If the counter is nonnegative at a check, the
debits so far are at most U; after that check the same batch can debit at most 4 + 5 + 9, and
the next first-10 pass debits 6 and halts. Every guarded operation executed is covered by a debit
(an early guard exit executes 3 of the 6), so the guarded work is at most U + 24 on every run,
independent of probability. That cap is the stage1_rest row:

    p10 = 293432659650916312312151483929310158
    p12 = 80346787939897723213941365107801560
    p14 = 20558092215047051416905897582205463
    p17 = 2587294041365704030504496490192312
    U   = 2208059217112615360087744320329825311
    row = U + 24 = 2208059217112615360087744320329825335

In expectation per batch the filter costs 10 + 6 P10 + 4 P12 + 5 P14 + 9 P17 = 11.6652
operations (Section 10: 12.5572; 441cc9d1: 12.4577). Over all layouts with at most 11 filter
records and no limit compare, (10, 12, 14, 17) is the least expected cost (three levels:
(10, 12, 15) at 11.7163; five levels would need 13 records for 11.6551).

### 11.4 Probability

The guard halts early only if, for some j in {10, 12, 14, 17}, the number of first-j passes
exceeds p_j. Step 7's argument applies verbatim with j in place of 12 (at most B + 3,000 batches, M = c
+ S + 3,000): fresh passing batches are dominated by Binomial(B + 3,000, P_j); the at most 60
repeated windows hold more than 2M / 2^j values with the j low bits all ones with probability at
most exp(-0.386 M / 2^j). Exact rational arithmetic checks:

    j = 10: 2M/2^10 + 3001 P10 = 1.0246e32 <= 2^-11 B P10 = 1.4314e32
    j = 12: 2M/2^12 + 3001 P12 = 2.5616e31 <= 2^-11 B P12 = 3.9194e31
    j = 14: 2M/2^14 + 3001 P14 = 6.4039e30 <= 2^-11 B P14 = 1.0028e31
    j = 17: 2M/2^17 + 3001 P17 = 8.0049e29 <= 2^-11 B P17 = 1.2621e30
    2^-22 B P_j / 3 > 1000 and 0.386 M / 2^j > 1000 for all four; 240 M <= Q.

Each tail is below 2 e^-1000; the four are union-bounded (no independence assumed) inside the
existing 2^-90 allowance of Step 7, which no longer has to cover late limits. On the
complementary event the search differs from Section 10's only in the schedule of the slice
checks (at B mod S + i S instead of the first passing batch at or after i S, and the end at
exactly B). Lemma 2 uses the slice schedule only through two facts, and both still hold: a trail
is cut only when its age is at least c (Step 3 and P_cut are unchanged), and every trail length is
at most M. The terms of Lemma 2 are therefore the same numbers, and `python3 -B bsrho.py --loss`
prints the same P_lower = 0.39000000100039656 (Appendix A: 0.3900000010003965). H1 and H3 are
unchanged (H3's loop body reads 44,154 operations with the weighted filter work charged
separately).

### 11.5 Ledger

    main        58490358793646076000000000000000132462000   (44,154 x (B + 3,000))
    stage1_rest 2208059217112615360087744320329825335
    slices      6151060913568990429212172                   (ceil((B + 3,000) / S) x 1,307)
    stage1_hits 56652129809376299381256103515805600         (e2max x 2,800, 11.8)
    events      1378991732881                               (tmax x (3,800 + 3 + 80 (tmax + 1)))
    cuts        4203
    recovery    51257277392883892635189777375897421784      (11.7, 11.9)
    setup       2662412600
    scan        14328010901456000000
    total N = 58543880782385888035369900359073414876575 word operations
    log2(N / 1470) = 124.9050417386874241406102002240739068822562775163...
    claim time_log2 = 124.90504173869 (rounded up at 11 decimals)

### 11.6 Checks run for this section

- `python3 -B bsrho.py --ledger`: N above, body 44,154, code 197,971 bytes, search phase
  1,048,572 bytes, tmax 131,267; `build_packed` asserts the in-place output allocation of 11.7.
- `python3 -B bsrho.py --loss`: P_lower = 0.39000000100039656.
- `python3 -B bsrho.py --selftest`: True.
- An equivalence check of the full-width `stage1` against the plain definition (None if
  A_17 = 0, else A_24) and of its debits (6, 4, 5, 9 per first-10, 12, 14, 17 pass) on 20,000
  random biased plane sets: no mismatch.
- A schedule check of the full-width loop of `search` with a small B = 1,000, S = 300, c = 1 on
  an ideal function: the slice checks ran at batches 100, 400 and 700 and the loop ended at
  exactly 1,000 batches.

### 11.7 Recovery: the packed circuit as an in-place loop body

Previously each recovery step called the packed circuit as a subroutine (call and return 2) and
moved its 8 output words back to the input registers (8 moves): 10 of the 37 pass-1 operations,
10 of the 37 joint pass-2 operations and 10 of the 12 single-walk operations. Now the 8 output
words are written in place: the last operation defining output word j writes the register of
input word j (registers 64..71). This is possible because every input word is dead before the
output words are formed (the message words are last used in round 6; the outputs are the final
XORs with q). `recovery_layout` now allocates the circuit this way, never recycling an input
register for a temporary, and asserts that each output lands in its input's register with the
same 24 working registers 72..95. The circuit is the body of one loop shared by all recovery
walks; after it a mode dispatch (2 operations: branch on the mode register, branch on a second
test) selects the pass-1, joint pass-2 or single-walk tail, each of which ends with its loop
branch back to the circuit. The mode register is one of the retained control registers 96..127
(Section 0), set once per walk.

Pass 1 is two nested loops: an inner down-counter of D steps (decrement, branch back: 2) and an
outer down-counter of KCHK = 15,982 checkpoint intervals (decrement and branch on zero to the cap
halt, reload of the inner counter, run per D steps and charged in the checkpoint pair: CHK_OPS
80 -> 83). The separate per-step cap counter of the old pass 1 is gone: pass 1 halts after
KCHK D = 32971674212168510157673122343814190 steps (>= c_r, 7,714 more; a longer cap only helps
Lemma 1, and P_rec still uses c_r). Per-step overheads besides the 1,546-operation circuit:

- pass 1: inner countdown 2, dispatch 2, the packed two-lane DP predicate 17, the two finished
  flags 6: 27 (was 37);
- joint pass-2 walk: equality test 25, countdown 2, dispatch 2: 29 (was 37);
- single-lane walk: countdown 2, dispatch 2: 4 (was 12).

The recovery row is KCHK D (1,546 + 27) + 15,983 x 83 + 15 D (1,546 + 4) + D (1,546 + 29) +
16 x 100 + 4,796 = 51915658766145088707069016495136983480. Code: the restructure removes the
three call instructions, the return and the 8 digest moves (12 records) and adds the 2 dispatch
branches and 3 mode-register sets (5 records); the two loop counters of pass 1 use the same 5
records as the old step counter and checkpoint countdown (2 + 2 + reload). At least 7 records
are freed; 2 of them fund the filter of 11.2 (RECOVERY_CODE 108 -> 106). The semantic `recover`
is unchanged except for the full-width cap KCHK D; reduced-width runs keep c_r.

### 11.8 A tighter stage-1 hit budget

The stage-1 hit counter halted the run beyond e2max = 2 mu2 + 64, mu2 = Q / 2^24 = 2.0213e31,
and the hit handler is charged at 2,800 operations per budgeted hit. Step 7's argument gives a
much tighter cap: the fresh hits over the at most Q + 768,000 evaluations are dominated by
Binomial(Q + 768,000, 2^-24) and exceed (1 + 2^-11)(mu2 + 768,000 / 2^24) with probability at
most exp(-2^-22 mu2 / 3) = exp(-1.6e24) (Chernoff); the repeated hits after merges are at most
2M / 2^24 = 6.2538e27 except with probability e^(-0.386 M / 2^24) (Step 7, unchanged). Exact
arithmetic checks 2M / 2^24 + (1 + 2^-11) 768,000 / 2^24 + 1 <= 2^-11 mu2 = 9.8697e27, so the
hits are at most (1 + 2^-10) mu2 except with probability below 2 e^-1000, union-bounded inside
the 2^-90 allowance. The new budget is e2max = ceil((1 + 2^-10) mu2) + 64 =
20232903503348678350448608398502 (was 40426328170593261718750000000064); the counter, its
register and its halt are unchanged, so neither code nor memory changes. Reduced-width runs keep
2 mu2 + 64.

### 11.9 Recovery pass 1: a 4-operation packed prefilter before the DP predicate

This supersedes the pass-1 overhead of 11.7 (27 operations). A DP has its 24 low bits all
ones, so the DP predicate (17 operations) and the finished flags (6) need to run only on the
steps on which an unfinished lane has its 24 low bits all ones. With R = sum(2^(36 j), j = 0..6),
M24 = R (2^24 - 1) (both already in the constant pool, used by the predicate) and the control
register F holding bit 24 of slot l for each unfinished lane l in {0, 1}, the prefilter is

    v = ((w0 & M24) + R) & F        # 3 operations
    branch to the DP handler if v != 0   # 1 operation

Per slot, (w0 & (2^24 - 1)) + 1 carries into slot bit 24 exactly when the 24 low bits are all
ones, and stays below 2^25, so no carry crosses a 36-bit slot; F keeps only the unfinished
recovery lanes. A random check over 200,000 packed words (7 slots, biased so that half the lanes
have the prefix) and random F found no mismatch with the definition. The DP handler runs the
unchanged 17-operation predicate and the finished flags, clearing a lane's bit of F when it
finishes (the flag update the old 6 operations already did), and branches back: charged
REC_DPH_OPS = 26 operations (17 + 6 + 1, and 2 spare).

Bound on the number of handler runs, deterministic. The pass-1 lanes re-evaluate exactly the
points of the two stored trails from their starts to their DPs (g is deterministic and the
starts are r + t). Every such point was evaluated during the search, and each one with its 24
low bits all ones was a stage-1 hit there, counted by the hit counter, which halts the search
beyond e2max (11.8). So each lane meets at most e2max prefilter passes, and pass 1 runs the
handler at most 2 e2max times in every run that reaches recovery. No probability term is added.

Per pass-1 step: the in-place circuit 1,546, the inner countdown 2, the mode dispatch 1 (pass 1
is the dispatch's fall-through; the pass-2 tails test a second register, still charged 2) and
the prefilter 4: 1,546 + 7 (was 1,546 + 27). Code: the prefilter adds 4 records and the
handler's branch back 1; these are 5 of the 7 records freed in 11.7 (11.7 used 2), so
RECOVERY_CODE stays 106 and the code image is unchanged. The semantic `recover` applies the same
24-bit prefilter before `is_dp` (an exact pre-test, so lengths and ends are unchanged).

The recovery row is KCHK D (1,546 + 7) + 2 e2max 26 + 15,983 x 83 + 15 D (1,546 + 4) +
D (1,546 + 29) + 16 x 100 + 4,796 = 51257277392883892635189777375897421784.

## 12. Fifteen-bit stored trail numbers, a 49-bit key and a re-planned budget (supersedes the table slot layout of Section 7, the recovery of 11.7/11.9 where stated, and the plan constants tmax, B, e2max, pmax and the ledger of 11.5)

Base: this entry's own 955bd761-dfa8-4434-bb36-cc5ad05fe49c (Sections 1 to 11). The target, the
walk, P, K, q, the step, the filter of 11.2, the loop control of 11.1, the DP predicate, Tp = 2027,
kappa, c, c_r, KR, the register file and the memory limit are unchanged. Reduced-width runs keep
their recovery (one candidate, see 12.2) and their plan.

### 12.1 Slot layout

A table slot is still 50 bits: the key remainder, the stored trail number and the 3
quotient-filter bits. The stored trail number is now t mod 2^15 (15 bits instead of 18), so the
key grows from 46 to 49 bits (quotient 17 bits, remainder 32 bits): kb = 38 key bits above the DP
window plus the fb = 11 window bits. Trail numbers themselves are unchanged (t < 256 + tmax +
CMAX + 1 = 131,453 < 2^18), and so are every Lemma 2 term that uses 2^18 (E1, the disturbance
term, the collision count H).

### 12.2 Recovery from a 15-bit residue

On a key match, the slot gives t' = t0 mod 2^15. The candidates are the trail numbers t < nxt
(the next unused trail number) with t = t' mod 2^15, excluding the 256 trails active in the lanes,
the cut trail (CMAX = 1; its number is kept in one retained control register) and t1. Every
started trail is active, cut or finished, so every candidate is a finished trail, stored in the
table; the true t0 is a candidate (it is finished, not active, not cut, and t0 != t1). Since
nxt <= 131,453 < 5 x 2^15, there are at most CAND_MAX = 5 candidates (t' + k 2^15, k = 0..4).
Building the list costs at most 5 x 256 trail-number compares plus the cut register, charged
in REC_CAND_FIXED = 5,000 operations together with the extraction and comparison of the
(at most 6) lane ends and the lane masks.

Pass 1 walks lane 0 = t1 and lanes 1..5 = the candidates jointly in the 7-slot packed circuit,
whose cost does not depend on the number of occupied slots (1,546 operations); the prefilter of
11.9 is unchanged (F now holds the bits of up to 6 unfinished lanes) and the per-step overhead
stays 7. The DP handler tests 6 lanes: packed z 13, masking of finished lanes 2, six lane tests
12, branch back 1, 2 spare: REC_DPH_OPS = 30. Bound on handler runs, deterministic: every lane
re-evaluates exactly the search's evaluations of one finished trail (or of t1) from its start to
its DP, these trails are distinct, and a finished lane is masked out by F; so the lanes together
meet at most as many 24-bit prefixes as the search counted stage-1 hits, at most e2max. The pass
ends when all lanes are finished or after KCHK6 D steps.

Checkpoints are stored for all 6 lanes: a set is 192 bytes, and the dead region at recovery
(table, mainline gate records, trail arrays and upper registers, Section 0) of
table_bytes(tmax + 1) + (44,142 + 23) x 4 + 5,120 + 648 x 32 = 1,022,491 bytes holds
KCHK6 + 1 = 5,325 sets (KCHK6 = 5,324 < 2^14, so the 14-bit quotient arithmetic and 13
bisection probes still apply); D = ceil(c_r / 5,324) = 6193026711526767497684658592000. A set
costs CHK6_OPS = 230 operations (6 x (32 extraction + 2 store and address) and 15 for the
countdown reset and outer loop, rounded up).

Pass 2 runs, in increasing trail number, for every candidate whose DP equals that of t1, with
that candidate's and t1's checkpoints and lengths (the unchanged procedure of Section 3.3 /
`_pass2`), and stops at the first pair found. Any pair it returns is a genuine collision (the
final joint walk returns x != y with g(x) = g(y)). The true t0 is among the candidates tried,
so on the success event of Lemma 2 (both trails of length at most c_r, A(0) different from B's
start) the pass 2 of t0 returns the pair unless an earlier candidate already did: the success
event is unchanged, and no probability term is added. At most 5 pass-2 runs: charged
5 x (15 D (1,546 + 4) + D (1,546 + 29) + 16 x 100).

Code: candidate enumeration, the residue arithmetic, the 6-lane checkpoint and handler loops, the
end comparisons and the outer loop over candidates are charged as 50 further 9-byte records
(RECOVERY_CODE 106 -> 156, +450 bytes): the code image is 198,421 bytes.

### 12.3 The table and the key false match

With the code 450 bytes larger, the largest table that fits is tmax = 131,195 keys in 131,196
slots (`table_bytes(131,196)` bytes), search phase 1,048,572 bytes, below 2^20. Of the Lemma 2
terms, P_key = tmax (tmax - 1) / 2 x 2^-38 / 2027 = 1.5446e-5 (was 1.2370e-4 at 46 key bits) and
P_table = e^-q (e q / k)^k with k = tmax - 59 = 1.3466e-6; all other terms are recomputed at the
new B below.

### 12.4 The plan: B re-chosen

With Tp = 2027 kept (a scan of Tp = 2024..2045 at this tmax gives the least time at 2027; Tp >= 2034
cannot reach 0.39 at any B), B is the least multiple of 10^24 with P_lower >= 0.390000001:

    B = 1324454115132000000000000000000000000   (was 1324689921494000000000000000000000000)
    Q = 256 B = 339060253473792000000000000000000000000, q = Q / L = 129262.0860
    e2max = ceil((1 + 2^-10) Q / 2^24) + 64 = 20229301870022714138031005859439
    pmax (unused at full width) = 80332485510736697418865797594504194

Lemma 2 terms at this B (program `--loss`, and an independent re-evaluation of the same formulas,
bins and cutoffs in Python `decimal` at 60 significant digits; the same re-evaluation reproduces
Appendix A's 0.3900000010003965474593 for the predecessor's parameters):

    collision 6.087089861776680e-01   delay 1.200455475649087e-03   own 7.680751505974e-06
    long 4.100855730084803e-08        age 2.148693824934e-08         rec 4.681371263050536e-05
    dist 3.812840110526849e-06        finished 9.094947017729e-13    cut 1.539522056276317e-05
    key 1.544570293420566e-05         table 1.346622331884553e-06    tiny 8.077947297e-28
    P_F >= 0.390000001000201972550837050856793810621675568843472036 (decimal, 60 digits)
    P_F >= 0.39000000100020205 (float program)

The Step 7 side conditions hold at the new B with the same margins to three digits (for example
j = 17: 2M/2^17 + 3001 P17 = 8.005e29 <= 2^-11 B P17 = 1.262e30; the hit budget:
2M/2^24 + 1 = 6.254e27 <= 2^-11 mu2 = 9.868e27).

### 12.5 Ledger

    main        58479946999538328000000000000000132462000
    stage1_rest 2207666163309895496716923067977458837
    slices      6149965971067402392692543
    stage1_hits 56642045236063599586486816406429200
    events      1377479672185
    cuts        4203
    recovery    51974326371122056971940608177842849716
    setup       2662412600
    scan        14328010901456000000
    total N = 58534185634118002166048543097746349981284 word operations
    log2(N / 1470) = 124.90480280166383212542833516847628846622022287...
    claim time_log2 = 124.90480280167 (rounded up at 11 decimals)

### 12.6 Checks

- `python3 -B bsrho.py --ledger`: N above, code 198,421 bytes, tmax 131,195, key bits 49, search
  phase 1,048,572 bytes; `_plan` asserts the candidate bound and the 6-lane checkpoint region.
- `python3 -B bsrho.py --loss`: P_lower = 0.39000000100020205.
- `python3 -B bsrho.py --selftest`: True; the recovery test now also runs `recover` with four extra
  random candidate trails besides the true one and checks that it returns a verified pair exactly
  when the single-candidate recovery does (20 pairs).

## 13. A better first block P from an extended scan (supersedes P, K, the step's gate count and q of Sections 3.2 and 3.7, and the plan constants and ledger of Section 12)

Base: Sections 1 to 12 above (this entry's own 039a305f-fc6f-4319-9672-704dfec6c846). Only the
advice (P, K), and therefore CV, the step's gate count, the mask q and the packed recovery
circuit, change; tmax, B and the ledger are recomputed for them. Everything else, including the
filter, the loop, the recovery of Sections 11 and 12, Tp = 2027, kappa, c, c_r and KR, is
unchanged.

### 13.1 The scan

The procedure is Section 3.7's SCAN_REF on the same i-line (seed 1007, TX = 31): block 1 =
(i mod 2^32, floor(i / 2^32), 1007, 0, ..., 0), objective = the eight round-0 constant costs plus
the prefix price, minimised over the 4^4 option vectors. It was evaluated by Section 3.7's SCANV
(Appendix B, `gcc 13.3 -O3 -march=native -DNXC=2`, Intel Xeon Platinum 8488C, 48 threads) over 64
new parts [2^44 + k 2^40, 2^44 + (k + 1) 2^40), k = 0..63 (2^46 candidates, disjoint from the
parts of Section 3.7), each process started with the bound 342 (the least objective of Section
3.7; a bound only suppresses lines that cannot improve on it). Part k = 23 printed

    r=7 i=43002891232970 seed=1007 tx=31 cost=334 K=80000000,00000000,00000000,00000000,00000000,80000000,00000000,00000000

so P_INDEX = 43002891232970 and K = (0x80000000, 0, 0, 0, 0, 0x80000000, 0, 0) (every K word 0 or
2^31: prefix price 0), objective T = 334. The other parts had not finished when this entry was
prepared; the charge below covers all 64 parts in full. As Section 3.7 already states, no number
of the claim depends on whether the scan is optimal: the claim depends only on the gate count of
the chosen P and K, a deterministic property of the generator. `python3 -B bsrho.py --scan-check`
recomputes the objective 334 = T 334 + prefix 0 for P_INDEX and K and checks gates = 43,800 +
objective on P, K and three random candidates (True).

Charge: SCAN_COUNT = 12,128,987,643,904 + 2^46 candidates at 1,000,000 word operations each,
plus the unchanged development allowance of 2^41 candidates: the scan row is
84,696,755,079,120,000,000 operations (inside time_log2); preprocessing_log2 =
log2((2,663,912,600 + 84,696,755,079,120,000,000) / 1470) = 55.68.

### 13.2 The new step

    CV (chain value of P, 7 rounds) = 481A8B53 AECCF788 A8ED43DD D1CF22D0 E69D2AA1 F6881D0C B86A447D 48296CBC
    step gates = 43,800 + 334 = 44,134 (was 44,142); batch body 44,134 + 10 + 2 = 44,146
    q = 07ed9b13e78b12f9a492d976545b136d122fbbeed690d556e528d000db0afadd (hex, as printed by --ledger)
    packed recovery circuit: 1,552 operations (the constants changed; was 1,546), 773 registers

GEN_C's CV and KEY tables are updated; GEN_C compiled natively (gcc -O1, x86-64) emits the
identical program: error 0, 44,134 instructions, 773 registers, 44,391 nodes, 1,282,056 calls over
its two passes (641,028 per pass, as the Python generator), and the same q. Both declared
experiments assert 44,134 = 43,800 + 334 before any trial.

### 13.3 Table, plan and probability

The step is 8 gate records (32 bytes) shorter: code 198,413 bytes, tmax = 131,196 (131,197 slots),
search phase 1,048,571 bytes. The recovery dead region is 1,022,466 bytes: KCHK6 = 5,324, D =
6193026711526767497684658592000. With Tp = 2027 (a check of 2026 and 2028 gives larger times),

    B = 1324454073282000000000000000000000000, Q = 339060242760192000000000000000000000000
    e2max = 20229301230818778276443481445377

Lemma 2 terms (`--loss`, and the independent 60-digit decimal re-evaluation of Section 12.4):
collision 0.6087090052737, delay 1.2004554752e-3, own 7.6807513e-6, long 4.1009e-8, age 2.1487e-8,
rec 4.68137097e-5, dist 3.8128397e-6, finished 9.09e-13, cut 1.53952196e-5, key 1.54459384e-5,
table 1.3272956e-6, tiny 8.08e-28;

    P_F >= 0.390000001000394414988751838364258647553172593502550276 (decimal, 60 digits)
    P_F >= 0.39000000100039445 (float program)

### 13.4 Ledger

    main        58469349519107172000000000000000132438000   (44,146 x (B + 3,000))
    stage1_rest 2207666093552228636879264960731773305
    slices      6149965776741247225346636
    stage1_hits 56642043446292579174041748047055600
    events      1377500667348
    cuts        4203
    recovery    52175129069197424763209687922297435856
    setup       2663912600
    scan        84696755079120000000
    total N = 58523788956313374096029736492337718633548 word operations
    log2(N / 1470) = 124.9045465314592198003129569744183218308466260...
    claim time_log2 = 124.90454653146 (rounded up at 11 decimals)

Checks: `--ledger` (fits), `--loss`, `--scan-check` (True) and `--selftest` (True; the n = 18
search returned 6 of 6 verified pairs) were run on the shipped program with these constants.

## 14. An objective-332 first block from the second scan batch (supersedes P, K, the gate count, q, the plan constants and the ledger of Section 13)

Everything of Section 13 is unchanged except the advice and what it determines. The scan of 13.1
was continued, on the same i-line (seed 1007, TX = 31) with the same SCANV, over 64 further parts
[2^44 + k 2^40, 2^44 + (k + 1) 2^40), k = 64..127 (another 2^46 candidates), each process
started with the bound 334. The first 64 parts (13.1) all completed; their least objective was
334 (part 23; the only other line printed was 340, in part 63). Part 88 printed

    r=7 i=115149544291968 seed=1007 tx=31 cost=332 K=80000000,00000000,80000000,00000000,80000000,00000000,80000000,00000000

and SCAN_REF reproduces it on the window [115149544291952, +32): objective 332, prefix price 0
(every K word 0 or 2^31). So P_INDEX = 115149544291968, K = (2^31, 0, 2^31, 0, 2^31, 0, 2^31, 0).
Parts 64..127 were still running when this entry was prepared; all 128 parts are charged in full:
SCAN_COUNT = 12,128,987,643,904 + 2^47, scan row 155,065,499,256,784,000,000 operations,
preprocessing_log2 = 56.55.

New constants: CV = 35F48385 7F4BE808 AD3EE1D1 0CA619BF 48BF0F58 DB396D0F E3500030 6C1F291A; step
44,132 gates (43,800 + 332), body 44,144; q = c3a52029c5ee1d12c4591c0c064f6af4b617f4d8f7c5a203745f51b71e08a813;
packed recovery circuit 1,564 operations (constants changed). GEN_C with the new CV and KEY tables,
compiled natively, emits the identical program (error 0, 44,132 instructions, 773 registers, 44,389
nodes, same q). Code 198,453 bytes, tmax = 131,190, search phase 1,048,573 bytes, recovery dead
region 1,022,420 bytes (KCHK6 = 5,324, D unchanged). Tp = 2027 (2026 and 2028 are not better),

    B = 1324454333494000000000000000000000000, e2max = 20229305205216258764266967773502

Lemma 2 terms: collision 0.6087088865397, delay 1.2004554779e-3, rec 4.6813728e-5, key
1.5444526e-5, cut 1.5395226e-5, own 7.680753e-6, dist 3.812842e-6, table 1.4474117e-6, the rest
below 1e-7;

    P_F >= 0.390000001000150971945437366494792088738811720722354675 (decimal, 60 digits)
    P_F >= 0.390000001000151 (float program)

Ledger: main 58466712097759136000000000000000132432000, stage1_rest
2207666527286565767872734289348603051, slices 6149966985008809672309688, stage1_hits
56642054574605524539947509765805600, events 1377374698770, cuts 4203, recovery
52576734465505744506314177367261295606, setup 2664059600, scan 155065499256784000000;

    total N = 58521553140806509065920777368613003208518 word operations
    log2(N / 1470) = 124.904491414358672344590551781075248352997833502...
    claim time_log2 = 124.90449141436 (rounded up at 11 decimals)

Checks on the shipped program: `--ledger` (fits), `--loss`, `--scan-check` (True), `--selftest`
(True; n = 18 search 5 of 6 verified pairs).
