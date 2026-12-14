# SHA3-256 on twelve prefix rounds with a fixed zero first block

This is a classical ordinary-collision construction for sha3-256-r12-prefix-v1. One attempt uses one uniform 256-bit seed. It returns two different 271-byte strings with equal 256-bit digests or declares failure. Every returned pair is checked using the complete target hash. The claimed success bound of 0.39 is conditional on H1, the fixed-map approximation in the probability section. The gate bound and memory cap apply even on failure. There is no claim that a full-scale run has been carried out.

The main simplification is to accept an 8,000-gate prefix and derive it directly from the zero state. This removes the first-block search and target optimization. The second simplification is to spend a bounded amount on direct replay, so that the table contains no checkpoints. The only variable-index array in the repeated walk is the packed endpoint table. I use the extra work margin to extend the main budget and bound the loss on spurious matches by a union bound over a fixed probe limit.

The clustered slice layout, recurrence, cancellation principle, prefilter and distinguished-point framework build on soispoke's public 24-round entry 61542a9f-99d1-4215-96b8-9dc17e541b83. I also used the public 12-round work of gbotrel, 955b8927-fe6c-4d4f-a1f7-244955fca49f, to compare ledgers and design the short-walk evidence check. The fixed constants, cost calculation and evidence here are specific to this choice of twelve rounds and zero input block. The following gives the construction without requiring access to either predecessor.

## The fixed zero first block and the 61,632-gate step

This construction uses the clustered eight-slice layout of soispoke's 24-round submission 61542a9f-99d1-4215-96b8-9dc17e541b83. The changes here are to use twelve prefix rounds throughout, take the first block to be 136 zero bytes, and fix both second-round parity targets to all ones. No block or target selection is needed. All constants below follow from the chosen input positions and the twelve-round image of zero.

### Notation and target

A lane is a 64-bit little-endian word. Write $L_n$ for rotation left through $n\bmod 64$ bits, including negative $n$. Use $U=2^{64}-1$, $\bar a=U\oplus a$, juxtaposition for bitwise AND, and bit indices 0 through 63 beginning at the low bit. Lane $(x,y)$ has index $i=x+5y$. Subscripts on five-element arrays are taken modulo five. The rate is 17 lanes and the capacity is eight lanes. For the state $A_j$ entering round $j$ define
$$
 C_j[x]=\bigoplus_y A_j[x,y],\quad D_j[x]=C_j[x-1]\oplus L_1 C_j[x+1],\quad
 B_j[y,2x+3y]=L_{r_i}(A_j[x,y]\oplus D_j[x]).
$$
Then $A_{j+1}[x,y]=B_j[x,y]\oplus\overline{B_j[x+1,y]}B_j[x+2,y]$, with the round constant XORed into lane zero. Each permutation uses rounds 0 through 11 in order. The rotation offsets by lane index and the hexadecimal round constants are

~~~text
r = 0 1 62 28 27   36 44 6 55 20   3 10 43 25 39   41 45 15 21 8   18 2 61 56 14
RC =
0000000000000001 0000000000008082 800000000000808a 8000000080008000
000000000000808b 0000000080000001 8000000080008081 8000000000008009
000000000000008a 0000000000000088 0000000080008009 000000008000000a
~~~

Write $P$ for this permutation. The 271-byte message consists of a zero block followed by 135 bytes. The all-zero IV and first block give $S=P(0^{1600})$. The second padded block has final byte 86 in hexadecimal, combining the SHA3 suffix and final padding bit. Thus its input state $A_0$ has $A_0[i]=S[i]$ for $i=17,\ldots,24$, and the top byte of $A_0[16]\oplus S[16]$ must equal 86 in hexadecimal. The output is the first four lanes of $A_{12}=P(A_0)$, in little-endian order.

### Fixed constants and legal rate positions

Use the two complementary masks $Z=\texttt{fc00000000000003}$ and $J=U\oplus Z$. The active bits are $58,\ldots,63,0,1$. The other bits $2,\ldots,57$ are frozen. Start with $d[x]=\overline{S[20+x]}$. For $x=1,2,3,4$ replace the bits selected by the following masks with the corresponding bits of $S[15+x]$, except that for $x=1$ first XOR the high byte of that source with hexadecimal 86.

~~~text
x       1                2                3                4
mask    ff00000000000000 e00000000000001f 00000000000003fc 0003f00000000000
~~~

If the XOR of all five $d$ words has odd Hamming weight, flip bit 40 of $d[0]$. After rotation, all changes on input row four lie in $Z$ by the rotation offsets. Thus $B_0[4,y]$ is one on $J$ in every row. In lane 16 the $+45$ rotation carries high-byte positions into positions 37 through 44, disjoint from $Z$. Setting $B_0[3,1]$ to zero on $J$ therefore implements the required high byte exactly.

To force $D_0=d$ take the column targets $c$ as follows. Let $e=d[0]\oplus L_1d[2]\oplus L_2d[4]\oplus L_3d[1]\oplus L_4d[3]$. Solve $c[4]=e\oplus L_5c[4]$ with bit zero fixed to zero, proceeding through bit positions $5h\bmod64$ for $h=1,\ldots,63$. This is consistent because five is coprime to 64 and the parity of $e$ is even. In order $i=2,0,3,1$ set $c[i]=d[i+1]\oplus L_1 c[i+2]$. This gives the five required relations $d[x]=c[x-1]\oplus L_1 c[x+1]$.

Write the five columns of $B_0$ as $(b_y,u_y,v_y,w_y,r'_y)$, indexed by row $y$. Column four $r'$ and the three fixed rows $w_0,w_2,w_3$ follow by the forward rotation and permutation of $S[i]\oplus d[i\bmod5]$ for the eight capacity lanes. Write $m=(w_0,0,w_2,w_3,0)$, with the two zero placeholders for the variable rows. The derived words in increasing index order are

~~~text
d  8845250402bc29fd e05eccd646c387a0 c751eba520041f93 c992ae9b4470f79e bc7c9755f70e95ab
c  15d7f6dae2b570cc e8f71e6544ccf7f4 7ac49d06523b7bb6 97d37ae032647433 59ab19ce8b25c614
m  c95acf3080328674 0000000000000000 9c01aa13f1e4415c ce0b78d1db3003ec 0000000000000000
r' 83ffffffffffffff a7fffffffffffffc ffffffffffffffff 2bfffffffffffffc c3fffffffffffffe
~~~

### Encoding every 256-bit input

Use the low 192 bits, in successive 64-bit chunks, as $v_0,v_1,v_2$. Take the next seven bytes in order as $u_0,\ldots,u_4,w_1,w_4$, each zero-extended to a word and rotated by $+58$. Put the final byte into bits 6 through 13 of $v_3$. These are all free coordinates.

The five equations $C_0=c$ determine $b_y$. To see the constants, define
$$
 k_x=c[x]\oplus d[x]\oplus
 \bigoplus_{i\ge17,\ i<25,\ i\bmod5=x}(S[i]\oplus d[x]).
$$
Then $K=(k_0,L_{28}k_3,L_1k_1,L_{27}k_4,L_{62}k_2)$. Rotating the column equations into the coordinates of $B_0$ gives
$$
\begin{aligned}
 b_0 &= L_{-3}v_1 \oplus L_{-36}u_3 \oplus L_{-41}w_4 \oplus K_0,\\
 b_1 &= L_3v_2 \oplus L_{-27}u_4 \oplus K_1,\\
 b_2 &= L_{-9}v_3 \oplus L_{-43}u_0 \oplus L_{-44}w_1 \oplus K_2,\\
 b_3 &= L_{-12}v_4 \oplus L_7u_1 \oplus K_3,\\
 b_4 &= L_{-45}v_0 \oplus L_{-8}u_2 \oplus K_4 .
\end{aligned}
$$

Impose $C_1[2]=U$ everywhere and $C_1[0]J=J$. Since $A_1[2,y]=v_y\oplus\bar w_y r'_y$, the first condition gives
$$
 t=v_0\oplus v_1\oplus v_2,\quad h=w_1 r'_1\oplus w_4 r'_4,\quad
 K_v=U\oplus\bigoplus_y(\bar m_y r'_y),\quad
 v_4=t\oplus v_3\oplus h\oplus K_v.
$$
On $J$, $u_y=0$ so $A_1[0,y]$ is $b_y\oplus v_y$ with the round constant applied in row zero. Also $hJ=0$. Substitution into the second condition gives the following known right-hand side, independent of $v_3$ and $v_4$,
$$
\begin{aligned}
 K_R &= U\oplus K_v\oplus RC_0\oplus L_{-12}K_v\oplus K_2\oplus K_3,\\
 R &= J\big(b_0\oplus b_1\oplus b_4\oplus L_{-12}t\oplus L_{-12}h
        \oplus L_{-43}u_0\oplus L_{-44}w_1\oplus L_7u_1\oplus K_R\big).
\end{aligned}
$$

~~~text
K    626d2c211ff6a6ce e5f92fb87358d8dc 70ac5a99fbe11f57 74812a400a35ac06 216cc5529f18cb68
K_v  db501df2aae6c4c5
K_R  6cdf27d57be72606
~~~

Compute $b_0,b_1,b_4,t,h,R$ first. For each $z$ from 2 through 57 in order, assign $v_3[z+12]=v_3[z+9]\oplus R[z]$ with indices modulo 64. Each source is already known and every nonseed position is written once, first 14 through 63 and then 0 through 5. Compute $v_4,b_2,b_3$ last. The 320 column equations, 64 equations for $v_4$ and 56 recurrence equations have distinct solved coordinates, leaving exactly the given 256 independent bits among 696 positions.

To materialize the second block, compute
$$
 A_0[x,y]=L_{-r_{x+5y}}B_0[y,2x+3y]\oplus d[x].
$$
Append the first 135 little-endian bytes of $A_0\oplus S$ to the first block. The preceding capacity and padding constraints restore every omitted bit on absorption. The forward transformation then reproduces $B_0$ since $C_0=c$. Reading the 256 free coordinates from $B_0$ recovers the entire input, proving injectivity. Evaluating the repeated circuit can start directly at $B_0$. Materializing and verifying output messages is separate work.

### Exact circuit count

Use single-bit XOR and AND, free complemented wires, fixed routing and fanout. Treat a variable bit as unknown irrespective of correlations. A gate with two unknown operands costs one. An XOR with a constant is wiring or complementation. An AND with zero yields zero and an AND with one passes the other operand. No cross-expression simplification is needed. In computing $R$, restrict the inputs to $J$ before XORs. In $C_1[0]$ compute the five-way XOR only on $Z$ and fill $J$ with ones. Use $U$ directly for $C_1[2]$.

For the linear solver the five $b$ rows cost $16+8+16+8+8=56$ XORs, and $t$ costs 128. The support masks for the variable parts of $w_1r'_1$ and $w_4r'_4$ have intersection size 1 and union size 5, hence $h$ costs one XOR. The four full variable lanes of $R$ cost $3\cdot56=168$, and the four sparse terms contribute $5+8+8+7=28$ more. The recurrence costs 56. Computing $v_4$ costs $64+5$. The total is 506.

An explicit simplification in the next linear layer eliminates 22 additions. For each $y$ let
$$
 T_y=J(L_1J)m_y\prod_{j\ne y}\bar m_j,\qquad
 V=\overline{L_1\big(J\bigoplus_y m_y\big)} .
$$
On $T_y$, the unique variable bit of column 1 of $A_1$ is $\bar v_y$, while the corresponding column 2 bit is $v_y$. The preceding slice is frozen, so $L_1 C_1[3]$ is the rotation of the parity of the $m$ words there. Thus $A_1[2,y]\oplus D_1[2]$ equals $V$ on $T_y$. Wire these bits directly and form the XOR only off $T_y$ before rotation. The nonempty masks have weights 9, 6 and 7.

~~~text
T_0 0150052000028400
T_2 0000000220c44000
T_3 020010c00a000080
V   f95fc41aaa327677
~~~

For a reproducible count represent each lane by $(a,p)$, where $a$ marks unknown positions and $p$ marks fixed ones. For inputs $(a,p),(b,q)$ charge the population count of $ab$ in each operation. XOR returns $(a\lor b,(p\oplus q)\overline{(a\lor b)})$. AND returns $(ab\lor aq\lor pb,pq)$. Complement returns $(a,U\oplus a\oplus p)$. Rotate both masks together. Start $b_y,v_y$ with unknown mask $U$, $u_y,w_1,w_4$ with unknown mask $Z$, and all other lanes as the constants given above. Use the displayed round equations and the explicit replacements for $C_1$ and $T_y$. This gives the following upper count.

| Operation | XOR | AND | Total |
|---|---:|---:|---:|
| Linear solver for $B_0$ | 506 | 0 | 506 |
| Round 0 nonlinear layer | 363 | 96 | 459 |
| Round 1 linear layer | 778 | 0 | 778 |
| Round 1 nonlinear layer | 418 | 311 | 729 |
| Round 2 linear layer | 2,328 | 0 | 2,328 |
| Round 2 nonlinear layer | 1,600 | 1,600 | 3,200 |
| First three rounds | 5,993 | 2,007 | 8,000 |
| Rounds 3 through 10 | 38,400 | 12,800 | 51,200 |
| Round 11 output cone | 2,176 | 256 | 2,432 |
| **Complete repeated circuit** | **46,569** | **15,063** | **61,632** |

Each full round uses 1,280 column XORs, 320 for $D$, 1,600 for applying it, plus 1,600 XORs and 1,600 ANDs in the nonlinear layer. For the last round keep all column and $D$ words, then apply $D$ only for the five lanes feeding row zero of $B_{11}$. Compute four output lanes with 256 XORs and 256 ANDs, including the final round constant as free complements.

## Complete bounded procedure

Let E be the encoding above and F the 61,632-gate step. F maps a 256-bit integer to the little-endian integer of the first 32 digest bytes. All masks and shifts have the bit numbering given above. Use unsigned modular 256-bit addition for seeds. All loop limits below fit their stated counters. There is a single serial processor.

### Initialization and records

Compute S by one prefix-12 permutation on zero, derive the fixed words by the formulas above, and check them against the tabulated values. Abort on a mismatch. The checks are deterministic identities. No per-instance search, secret starting state, random function table or external advice is needed. The charged initial permutation and scalar setup cover deriving and comparing the constants, also the public constants embedded in the step. Draw S0 uniformly once. Seed(j) is S0+j modulo $2^{256}$.

Let L be $2^{117}$. A distinguished point (DP) is a word whose low 112 bits vanish and whose next four bits, interpreted as an unsigned nibble, are less than 13. Its home slot consists of bits 116 through 131 and its tag consists of bits 132 through 178. A record is one 64-bit integer with occupancy in bit 63, tag in bits 16 through 62 and trail number in bits 0 through 15. The table has 65,536 slots, initialized to zero. There is no deletion. In the following procedures, FAIL terminates the entire attempt. A match only requests recovery.

~~~text
Handle(y, tid):
    home = (y >> 116) & 65535
    tag  = (y >> 132) & ((1 << 47) - 1)
    for i = 0,...,4095:
        j = (home+i) & 65535
        w = load64(8*j)
        if w >> 63 == 0:
            if stored >= 56320: FAIL
            store64(8*j, (1 << 63) | (tag << 16) | tid)
            stored = stored+1
            return INSERTED
        if ((w >> 16) & ((1 << 47) - 1)) == tag:
            return MATCH(w & 65535, tid)
    FAIL
~~~

The home bucket determines the probe path, not a stored filter. Testing all encountered tags costs a false-match term covered below. The bound also covers keys displaced from a different home slot.

### Main schedule

Use 64-bit hi, mid and blocks, 32-bit lo, s, tid, stored, index variables and flags, and a 256-bit hits counter. Use H = 1263991317657402690137449562113. The 16 consecutive step calls below are an inlined fixed composition, with no data-dependent choice of round or lane. The flag update uses a fixed OR tree on the low 28 bits followed by one AND. The logical walk consumes outputs through the first DP, so a physical batch may contain unused speculative work.

~~~text
stored = hits = tid = blocks = found = 0
x = Seed(0)
for hi = 0,...,9189999999999999999:
    reset = 0
    mid = 0
    while mid < 2^54 and found == 0 and reset == 0:
        saved = x
        all_nz = 1
        lo = 0
        do:
            repeat exactly 16 times by fixed composition:
                x = F(x)
                all_nz = all_nz AND OR_reduce(x[0..27])
            lo = lo+1
        while lo != 128
        if all_nz == 0:
            if hits >= H: FAIL
            hits = hits+1
            y = saved
            for s = 0,...,2047:
                y = F(y)
                if DP(y):
                    result = Handle(y,tid)
                    if result is MATCH(i,j):
                        found = 1
                        keep (i,j) in fixed registers
                    else:
                        tid = tid+1
                        if tid >= 65535: FAIL
                        x = Seed(tid)
                        blocks = 0
                        reset = 1
                    break out of the s loop
        mid = mid+1
    if found: go to recovery with (i,j)
    if reset == 0:
        blocks = blocks+1
        if blocks == 2^52: FAIL
FAIL
~~~

A full outer block has $2^{54}\cdot2048=2^{65}$ steps. The per-trail count stops at $2^{52}$ complete blocks, exactly L steps. If a batch is flagged but contains no DP, the fast output x already equals the last replayed value. A reset starts at the next outer block. All discarded calls are included in the upper bound.

### Recovery and verification

Every recovery loop has a public length bound. Use 256-bit counters, fixed copies of the two identifiers and a single step subcircuit per sequential call. The recovery limit of $4L=2048\cdot 2^{108}$ follows from the loops themselves. No memory addressing by a replay length occurs.

~~~text
Measure(start):
    x = start
    for a = 1,...,L:
        x = F(x)
        if DP(x): return (a,x)
    FAIL

Recover(i,j):
    if i == j: FAIL
    x = Seed(i)
    y = Seed(j)
    (a,u) = Measure(x) using a copy, retaining x
    (b,v) = Measure(y) using a copy, retaining y
    if u != v: FAIL
    if b > a: exchange (x,a) with (y,b) by branching to the opposite assignment
    repeat a-b times:
        x = F(x)
    if x == y: FAIL
    repeat b times:
        u = F(x)
        v = F(y)
        if u == v:
            m = E(x)
            n = E(y)
            if m == n: FAIL
            compute both complete SHA3-256 prefix-12 digests from the all-zero IV
            if the 32 digest bytes do not agree: FAIL
            return (m,n)
        x = u
        y = v
    FAIL
~~~

Only two fixed pairs of 256-bit state and length registers have to be permuted at the single ordering decision. Even an explicit bitwise conditional exchange with three XOR/AND-type gates per output bit fits the fixed recovery allowance. Since F agrees with the target on E, no false table hit or spurious statistical event can cause a wrong pair to be returned.

## Storage and circuit representation

Use the Boolean circuit model with the charged control primitives. Code is represented hierarchically. The same public step description is connected sixteen times by static composition in a group and reused in replay. The bound charges every evaluation. There is no runtime instruction-table lookup, varying wiring pattern, data-dependent circuit compilation, or variable-depth stack. In particular a lane index in a formula for F is a compile-time index. No memory read is replaced by a free load. Each data-dependent selection or update of a table slot uses the v3 dereference charge.

Here is one concrete storage convention, in bytes.

| Allocation | Size |
|---|---:|
| Aligned table at offsets 0 through 524,287 | 524,288 |
| Step description, 61,632 five-byte records | 308,160 |
| Sixteen fixed composition sites, output indices and interface metadata | 8,192 |
| Control, verification, initialization and encoder description | 98,304 |
| Round and derived constants | 4,096 |
| Named work wires, states, counters, I/O and temporaries | 65,536 |
| Total | 1,008,576 |

For the step description number the 256 input bits, two constants and subsequent gate results in topological order. Fewer than 65,536 indices are needed. Two little-endian 16-bit inputs and one byte containing the gate kind and the two complemented-edge flags suffice per gate. Locally complemented results can be represented on outgoing edges. A 256-entry output list with 16-bit indices and individual complement flags fits 768 bytes. Each composition site needs only the step identifier, its fixed state input/output names and flag connections, below 128 bytes per site. The same ordered bit bus links one invocation to the next. These records describe fixed wiring. The records are counted in storage even though they are never interpreted by a runtime loop.

For a bound on the other program text, use fixed macro definitions of the one full permutation round, the target permutation by twelve fixed round connections, the displayed encoder and the scalar control blocks. A 16-byte scalar record holds an opcode, three 16-bit register indices, a control label and an immediate index. Repeated iterations use loop counters as specified. With constants held separately, 6,144 such records fit. A full round as a reusable 64-bit-lane description uses fewer than 256 operations (20 column XORs, 10 rotates or XORs for D, 25 XORs and 25 rotations, 25 complements, 25 ANDs, 25 XORs, one constant XOR and fixed assignments). Twelve static macro calls reference that one description. This describes only the separately priced verification and setup permutations. The fixed step has its own bit circuit. The five b formulas, R, h, t, the 56 one-bit recurrence assignments, inverse lane operations and generation of d, c and the constant masks fit 2,048 records using fixed rotations, bit extraction and scalar loops for the 64-bit recurrences. Each loop body for a bit update uses fewer than 32 primitive records. For scalar control, fewer than 150 displayed instruction lines, each expanded into at most 20 records for comparisons, shifts, masks, arithmetic, loads, stores, calls and branches, use at most 3,000 records. The remaining space exceeds 800 records for clearing, fixed input and output passes, short comparison loops, bounds guards and constants checking. The constants are fewer than 256 eight-byte words plus at most 32 wide constants.

The step can be evaluated in sequence with one named bit per gate, less than 8 KiB even without live-range recycling. Fixed groups connect outputs to the next invocation, so only one invocation's work bits need be live at a time. Even 512 extra 256-bit registers, 256 additional 64-bit lanes, both 271-byte messages and 8 KiB of aligned scratch fit in the remainder of the work allocation. This includes S0, both seeds, current and saved states, all counters, matched identifiers and both digest checks. All helper depths are fixed. The total is below the $2^{20}$-byte cap, even without overlaying setup or recovery storage on the table.

## Success probability, replay and the scope of H1

Let $F(x)$ be this specific 12-round restricted SHA3-256 map with the deterministically constructed first block at $t=0$. The algorithm draws one uniform 256-bit $S_0$. Trail $j$ starts at $S_0+j\bmod 2^{256}$. All other choices are deterministic. Its success probability is over $S_0$ with $F$ fixed. The analysis below first computes a lower bound in an ideal model and makes one explicit heuristic transfer at the end.

Use the following quantities.

* $N=2^{256}$, $L=2^{117}$ steps per trail, $n=56\,320$ stored endpoints, $M=65\,536$ slots, $P=4\,096$ probes.
* $Q=9\,190\,000\,000\,000\,000\,000\cdot2^{65}$, and $q=Q-L-n2^{65}=338885002575306366376714561473570930688$.
* A distinguished point (DP) has bits 0 through 111 zero and bits 112 through 115 forming an unsigned integer below 13. Its probability on a uniform word is $\theta=13/2^{116}$. The 16-bit home bucket uses bits 116 through 131 and the 47-bit tag uses bits 132 through 178. These three tests use disjoint bits. The prefilter asks for bits 0 through 27 zero, with probability $\rho=2^{-28}$, and accepts every DP.
* The slow-path cap is $H=Q\rho+Q2^{-40}+L\rho+1=1263991317657402690137449562113$.

### Logical walk and ideal experiment

Consider the logical walk that consumes successive outputs only through the first DP of each trail. Computing a super-batch beyond a DP has no effect on the logical trajectory. An extra replay occurs only if the prefilter fires, and a flagged batch necessarily has at least one logical prefilter hit. Even a hit in the discarded suffix is preceded by the DP itself, which qualifies. At most $n$ successful insertions restart a trail. Each restart discards at most $2^{65}$ step slots of the outer block. Thus a repeat among the first $q$ logical outputs leaves room for up to $L$ further logical steps.

For the model, draw a uniform random function on $N$ labels independently of the seed and reveal it lazily. Until the first repeated successor or a hit on a seed, each logical query is at a fresh input. Couple its answer to the next independent uniform word in a virtual sequence $Y_1,\ldots,Y_Q$. The virtual sequence continues independently even if the real walk stops. This is a coupling of the logical walk only. Speculative output evaluations after the first DP in a batch are ignored in the coupling and remain fully charged in the cost. Once a logical successor repeats, the walk follows the already determined suffix instead of drawing fresh outputs for it.

Let $I$ be the first repeat index in the virtual sequence, with $Y_I=Y_J$ for $J<I$. The chance that $I\le q$ is

$$
1-\prod_{i=0}^{q-1}(1-i/N)\ \ge\ 1-\exp[-q(q-1)/(2N)]\ >\ 0.3909786454.
$$

From this event subtract the following losses. Bounds on the virtual sequence apply without conditioning on a successful run, a fixed number of DPs, or the absence of previous losses.

### Losses in the ideal experiment

**E1. Trail truncation.** Up to the repeat, runs between DPs come from independent Bernoulli trials of rate $\theta$. The chance any of the first $n+1$ fresh runs would take more than $L$ steps is at most $(n+1)e^{-L\theta}$. On a cross-trail repeat the current run can inherit an old suffix. To bound its length, condition only on $I=i,J=j$. Then $Y_1,\ldots,Y_{i-1}$ are sampled uniformly without replacement. Let $h$ be the first DP index at or after $j$ and before $i$. If there is none, E2 applies. Write $s=h-j$. The repeated trail needs $s$ more steps after $i$. If $s\ge L$, the first $L$ positions starting at $j$ are non-DPs. Otherwise, if the entire repeated trail exceeds $L$, the $L-s$ positions immediately before $i$ must also be non-DPs. Those positions cannot include the DP at $h$, so they are disjoint from the $s$ non-DPs starting at $j$. Cases requiring indices outside the sequence are impossible. For fixed $s<L$ the probability of these specified $L$ non-DPs and one DP is at most $(1-\theta)^L\theta/(1-L/N)$ by exposing the non-DPs first. This bound is uniform in $i,j$. Thus, including the merged trail and using $L\theta=26$,

$$
\Pr[E1]\le (n+1+1+L\theta/(1-L/N))e^{-26}<0.000000288.
$$

**E2. Repeat within one trail.** A same-trail first repeat at $j<i$ requires no DP at positions $j,\ldots,i-1$ and $Y_i=Y_j$. For any fixed pair these events together have probability $(1-\theta)^{i-j}/N$ in the virtual sequence. Summing over all pairs through $Q$ gives at most $Q/(N\theta)<0.000018713$.

**E3. Seed hits.** For any fixed starting word the possible seeds are distinct. Union-bounding hits on any of the first 65,535 seed labels by any of the $Q$ virtual answers costs at most $65\,535Q/N<2\cdot10^{-34}$. This includes hits on seeds scheduled for later use.

**E4. Table or trail counter overflow.** Before the first repeat, the DP count is dominated by the count in $Q$ virtual draws. A merged suffix ends at a previously inserted endpoint. For $\mu=Q\theta<53\,056$, the chance of at least $n$ virtual DPs is at most $\exp[-(n-\mu)^2/(n+\mu)]<5\cdot10^{-43}$. Without earlier failures, at most $n+1$ trails are needed, below the identifier limit. Here and below the binomial bound $\Pr[X\ge b]\le\exp[-(b-\mu)^2/(b+\mu)]$ for $b\ge\mu$ follows by applying the exponential moment bound $\mathbb E e^{tX}\le\exp(\mu(e^t-1))$ at $t=\log(b/\mu)$ and using $\log u\ge 2(u-1)/(u+1)$ for $u\ge1$.

**E5. Probe overflow.** Among the first $n$ DP draws of the virtual sequence, extended if needed, home buckets are independent and uniform. A probe through $P$ occupied slots implies a maximal circular occupied run of some length $\ell\ge P$. Because insertion uses linear probing without deletion, all $\ell$ keys in the run have home buckets in that interval. For a fixed interval of length $\ell$ the mean count is $\gamma\ell$ with $\gamma=n/M$. Sum the preceding binomial bound over all starts and all $P\le\ell\le n$ to obtain

$$
\Pr[E5]\le M(n-P+1)\exp[-P(1-\gamma)^2/(1+\gamma)]<4.2\cdot10^{-10}.
$$

**E6. Spurious tag hit.** For each fresh virtual DP expose its bucket and all prior keys first. The incoming tag is still uniform. Its probe path, ignoring early exits on a tag match, encounters at most $P$ prior tags. A union bound over at most $n+1$ probes of incoming keys gives $(n+1)P/2^{47}<0.000001640$. When the true endpoint repeats, the probe sees the same occupied slots preceding its original insertion. Those slots never change. No earlier spurious match is possible then unless it already occurred on the original insertion.

**E7. Slow-path cap.** Prior to the first repeat, the prefilter-hit count is bounded by the count in $Q$ virtual words. From that repeat through the earlier endpoint, including the repeated word, the inherited portion consists of a contiguous segment of at most $L$ old words on the complement of E1. Its hit count is bounded by the largest hit count in any length-$L$ window of the virtual sequence. With $d=Q2^{-41}$, the sum of the two means plus $2d$ is $H-1$. The fixed-window mean is no larger than $Q\rho$. Even allowing overlap and adaptive choice of window, a union bound gives

$$
\Pr[E7]\le (Q+1)\exp[-d^2/(2Q\rho+d)] < 10^{-260},
$$

since the exponent magnitude exceeds 1,024 and $Q<2^{128}$.

### Extraction and transfer

On a first repeat through $q$ outside these losses, the old trail and the current trail have different starts and end at the same DP. Rerun from both seeds to determine the first DP lengths $a,b\le L$ and verify the endpoints agree. Align by advancing the longer trail by $|a-b|$ steps, then advance both together until their next states agree. Alignment cannot start at equal states because the starts are distinct and E3 excludes a trail hitting another start. Thus the two predecessors at the first agreement are distinct. Remeasurement and extraction together cost at most $a+b+|a-b|+2\min(a,b)=2(a+b)\le4L$ step calls. Injectivity of the message encoding gives distinct messages, and the step-map identity gives equality of the complete 256-bit digests. The final complete-hash check verifies both facts.

Subtracting the displayed upper bounds gives an ideal-model lower bound above **0.390958**. The numerical inequalities may be checked using rational arithmetic by replacing each $e^{-x}$ in an upper bound by $1/\sum_{j=0}^{320}x^j/j!$ for $x\ge0$. For E7 use $e^{-1024}<2^{-1024}$.

**H1 (score-critical heuristic).** Compare two distributions on a coarse walk summary. In one, draw the base seed uniformly and use the fixed restricted prefix-12 map. In the other, also sample a uniform random mapping. Record the first repeated logical successor in 16 equal time bins through q (plus a no-repeat bin), whether its two occurrences belong to different trails, whether a seed is hit, and flags for trail truncation, table saturation, probe overflow, false tag match and prefilter-budget exhaustion. Stop at the first failure, at q outputs without a repeat or when the repeated suffix reaches its first endpoint, as appropriate. Use an extra undefined value for statistics that cannot be observed at stopping. These are analytical observations on the trajectory, requiring no storage by the algorithm. Assume total variation distance at most 0.0009 for these coarse summaries. The event of a cross-trail repeat through q with its endpoint reached and none of these failures is determined by the summary. Its probability therefore drops by at most 0.0009. The recovery argument then applies deterministically.

This is a random-mapping heuristic on trajectory statistics. The ten rounds after the structured first two mix the constrained lanes with the other lanes by repeated column parity, rotations, transposition and nonlinear feedback. Round 2 already has two variable inputs at every counted nonlinear gate according to the conservative mask calculation. That observation motivates testing the approximation but does not prove independence. The input restriction and the reduced round count can introduce biases. Evidence for a different 24-round instance alone would not establish H1 here.

The declared experiment uses 256 organizer-seeded walks of up to 96 steps to test low-12-bit repeats in this exact 12-round instance. For 96 fresh uniform outputs, the benchmark probability of at least one such repeat is $1-\prod_{i=0}^{95}(1-i/4096)\simeq0.67438$. The 12-bit event tests short-range behavior only. It cannot measure 256-bit repeats at birthday scale, rare DP tails, or a 0.0009 deviation in full success probability. In particular, the tolerance is an explicit extrapolation assumption, not a confidence interval. Under H1 the fixed-map algorithmic success probability over $S_0$ exceeds $0.390958-0.0009=0.390058>0.39$. A larger adverse deviation than the model slack could invalidate the claim. No distribution over target functions is part of the algorithm's random coins.

## Finite evidence and its limits

The program in experiments/walk12.py implements E and an ordinary 25-lane permutation independently of the optimized cost schedule. It starts from the organizer's 256-bit trial seed interpreted as a hexadecimal integer, applies F successively, and stops at the first repeated low 12 bits among the first 96 outputs or at exhaustion. The initial seed is excluded from the comparison. Before each permutation on the second block the program independently computes the actual theta, rho and pi images from the padded message and checks the inverse on the 256 free positions. The zero first block is hashed once and its complete state reused. This check would detect, for example, a bad choice of capacity or padding that changed those positions.

The reported messages are the two predecessor encodings for a repeat. If none occurs the first and last predecessors give a negative test. An identical pair is reported as a failed trial. The target digest mask has bytes ff 0f followed by 30 zero bytes, with expected XOR zero. The organizer checks the complete selected-target hashes, pair distinctness and the masked event. In a local run of the organizer's pinned isolated executor using the default public seeds, 178 of 256 trials satisfied the mask. The ideal mean is about 172.64. The observed fraction 0.6953125 is consistent with the limited behavior being tested. The same program can be evaluated on different organizer seeds. There is no claim of a holdout or of a certified independent sampling interval.

The encoder test concerns a deterministic identity proved above. The short-walk data check only a marginal projection. They cannot test all output bits jointly, the long prefilter tails, or the asymptotic scale at a useful confidence level. In particular, a low-bit repeat does not certify a complete collision and its host runtime is not used as a gate price. The evidence program is a separate test of the scientific hypothesis and is never used to select a parameter, produce advice or supply a return value to the full construction.

## Resource accounting for the twelve-round construction

All bounds include aborts and unsuccessful executions. A charged maximum may exceed the number actually used. For instance, main batches, table operations and recovery are each charged to their own maximum even if the program stops early. All processors together execute the one serial schedule described above.

K = 6,375 bounds one non-memory word primitive. We use it for 256-bit additions and subtractions, comparisons, Boolean operations, shifts, rotates, branches, and control transfers in scalar aggregates. Operands narrower than 256 bits in those aggregates can be zero-extended with the required low result retained by wiring. No aggregate assumes K covers a memory access, a product, a division or a hash. Immediate constants, fixed bit connections and direct copies are wiring. Drawn randomness is accounted separately.

All charged dereferences use a byte address inside an aligned 1 MiB region, hence a 15-bit aligned-word index. Allocate each array wholly inside this region and check bounds before indexing. Packed 64-bit table records occupy offsets 8i with 0 ≤ i < 65,536 relative to an aligned base. A byte position b in the whole region uses word b >> 5 and byte offset b & 31. The 256-bit selector costs 25165056 gates per read and 25231358 per enabled write for 32,768 possible words. V3 charges 50344122 = 14,010 + 2 × 25165056 for load_unsigned and 100821131 = 28,303 + 2 × 25165056 + 2 × 25231358 for store, including the full-width selector costs. Even for byte operations we use this upper price because the published 8-bit and 64-bit dereference prices agree. Address arithmetic and explicit checks are charged separately.

Keep the fixed register state, the current and saved 256-bit values, seed, counters, flags and the step circuit on statically named wires. The round indices, rotations, lane indices, round constants and the circuit connections are fixed in the step routine. Control passes to statically specified code blocks, without fetching a data-indexed instruction or using a variable-depth stack. This counts a Boolean circuit implementation of the operations, with calls and returns charged as control transfers. The table uses dynamic selection and is priced explicitly.

Five target permutations cover one evaluation of the initial block at t = 0 and four for verifying both complete two-block messages, at two permutations each. There is no prefix search. Each target permutation costs N = 76,800 gates. No optimized step below consumes a second target charge. Padding, message formation, comparison and output work outside these permutations are included in the setup and verification allowances.

### Setup and final checks

Use the same loose envelope twice, once before the walk and once after recovery. Setup includes checking the fixed specialization, allocating the initial state and clearing the table. The final envelope includes encoding and comparing both messages, checking the two digests, and returning the result. The 65,536 table slots need one initializing write each. The two 271-byte messages, 25-lane states and their fixed input and output passes occupy under 2,048 scalar positions even with padding. Bound these by 256 passes of 2,048 positions, allowing up to four reads, four writes and 128 scalar primitives per position for byte extraction, masks, loop and address control and checks. Charge up to 128 scalar primitives per table slot separately. The remaining allowance exceeds one million reads and writes and 50 million scalar primitives per envelope for constant verification, straight-line encoding arithmetic, guards, and entry and exit work. There is no data-dependent generation loop for the constants.

- **setup_loads**. Allow up to 2^22 dereference reads for this envelope. The charge is 4194304 × 50344122 = 211158552281088 gates.
- **setup_stores**. Allow up to 2^22 dereference writes for this envelope. The charge is 4194304 × 100821131 = 422874473037824 gates.
- **setup_scalar**. Allow up to 2^27 scalar operations for this envelope. The charge is 134217728 × 6375 = 855638016000 gates.
- **finish_loads**. Allow up to 2^22 dereference reads for this envelope. The charge is 4194304 × 50344122 = 211158552281088 gates.
- **finish_stores**. Allow up to 2^22 dereference writes for this envelope. The charge is 4194304 × 100821131 = 422874473037824 gates.
- **finish_scalar**. Allow up to 2^27 scalar operations for this envelope. The charge is 134217728 × 6375 = 855638016000 gates.
- **random_base**. One independent uniform 256-bit word supplies the base seed. The charge is 1 × 0 = 0 gates.

### Repeated circuit and tests

There are at most 9190000000000000000 outer blocks, each with at most 2^54 batches. Thus there are at most J = 165552322302139432960000000000000000 batches. Each batch contains 2,048 calls, in groups of 16. Consequently there are at most A = 21190697254673847418880000000000000000 groups and Q = 339051156074781558702080000000000000000 main calls. The guard on slow batches permits at most H = 1263991317657402690137449562113 entries with at most 2,048 calls each. Recovery makes at most R = 2048 × 2^108 = 664613997892457936451903530140172288 calls including both length measurements, alignment and synchronous replay.

Use the circuit count derived above throughout. The first three rounds cost 8000 gates, rounds 3 through 10 cost 8 × 6,400, and round 11 restricted to the first four output lanes costs 2,432. This gives 61632 gates per computation of the step, including all data-dependent input formation within the circuit.

For each main output, OR its low 28 bits using 27 gates and AND the result into the batch flag with one gate. For the precise distinguished-point predicate, OR the low 112 bits with 111 gates. Write b3 through b0 for the next nibble in descending significance. The disqualifying values 13 through 15 have b3 AND b2 AND (b1 OR b0) set, costing three gates. The OR with the low-bit test costs one more. Thus 115 gates suffice. An OR uses one AND and complemented wires.

- **main_circuit**. One full step circuit for each call on this path. This gives at most 339051156074781558702080000000000000000 × 61632 = 20896400851200937025926594560000000000000000 gates.
- **main_filter**. Prefilter and batch accumulation per main call. This gives at most 339051156074781558702080000000000000000 × 28 = 9493432370093883643658240000000000000000 gates.
- **slow_circuit**. One full step circuit for each call on this path. This gives at most 2588654218562360709401496703207424 × 61632 = 159543936798435415241833044812079955968 gates.
- **slow_filter**. Allow one precise predicate on every call, even if a call skips it. This gives at most 2588654218562360709401496703207424 × 115 = 297695235134671481581172120868853760 gates.
- **recovery_circuit**. One full step circuit for each call on this path. This gives at most 664613997892457936451903530140172288 × 61632 = 40961489918107967539403718369599098454016 gates.
- **recovery_filter**. Allow one precise predicate on every call, even if a call skips it. This gives at most 664613997892457936451903530140172288 × 115 = 76430609757632662691968905966119813120 gates.

### Loop control

Use a 32-bit do-while counter on the 128 groups of each full batch. Initialize by wiring, then add one, test for inequality and branch once for every group including the last. The batch counter is an unsigned 64-bit word. Its header tests the limit and up to two status flags, with at most one final header check per outer block. One additional test and branch inspect the batch flag after a body.

- **group_inc**. One increment per group. The charge is 21190697254673847418880000000000000000 × 154 = 3263367377219772502507520000000000000000 gates.
- **group_cmp**. One inequality per group. The charge is 21190697254673847418880000000000000000 × 63 = 1335013927044452387389440000000000000000 gates.
- **group_branch**. One condition per group. The charge is 21190697254673847418880000000000000000 × 1532 = 32464148194160334245724160000000000000000 gates.
- **batch_cmp**. J plus one final test per outer block. The charge is 165552322302139442150000000000000000 × 253 = 41884737542441278863950000000000000000 gates.
- **batch_inc**. At most J increments. The charge is 165552322302139432960000000000000000 × 314 = 51983429202871781949440000000000000000 gates.
- **batch_flags**. Two header flags and one prefilter flag, at most 3J plus two per outer block. The charge is 496656966906418317260000000000000000 × 63 = 31289388915104353987380000000000000000 gates.
- **batch_branch**. At most four conditions per body and three final conditions per outer block. The charge is 662209289208557759410000000000000000 × 1532 = 1014504631067510487416120000000000000000 gates.
- **outer_control**. Allow 128 operations per outer block plus a terminal block check for loop tests and increments, block or trail resets, status flags and length or truncation checks. Each is a constant number of comparisons, additions and branches. No checkpoints are stored. The charge is 1176320000000000000128 × 6375 = 7499040000000000000816000 gates.
- **slow_entry**. Allow 32 operations per attempted slow entry, including one failed attempt. These cover the hit limit comparison, increment, initialization, branches, and register transfers. The charge is 40447722165036886084398385987648 × 6375 = 257854228802110148788039710671256000 gates.
- **slow_loop**. Allow 16 operations per slow iteration and one exit per admitted batch. This covers loop tests and increments, two calls and returns for the step and predicate, predicate and status checks, branches, and exit control. The batch starts from a saved register and the loop performs no dynamic memory access except in the separately charged table handler. The charge is 41438691358080289793466146444312592 × 6375 = 264171657407761847433346683582492774000 gates.

### Table handler

At most 56,320 inserts succeed. An attempted insertion after saturation, a detected match, or a failed probe sequence ends this phase. Allow 56,322 handler entries including terminal guards. Each uses at most 4,096 probes at circular positions masked to 16 bits, with one packed 64-bit load per probe and at most one successful 64-bit store per handler.

- **probes**. Bound the reads by 56,322 × 4,096. The charge is 230694912 × 50344122 = 11614132794507264 gates.
- **inserts**. Bound all insert writes by 56,322. The charge is 56322 × 100821131 = 5678447740182 gates.
- **handler_ops**. For each handler allow 128 primitives for each of 4,096 probes and 1,024 more for fixed overhead. Per probe this includes position, wrap mask, address, alignment, limit checks, shifts, tag extraction, equality tests and branches. The fixed allowance includes extracting the bucket and tag, overflow checks, record packing, length or trail updates, seed formation by modular addition, resets, terminal checks and exceptional exits. The charge is 29586622464 × 6375 = 188614718208000 gates.

### Recovery control

After the two trail identifiers are known, reconstruct both seeds by modular addition and replay both to their first distinguished points with a length limit of 2^117 each. Advance the longer by the length difference and compare from the aligned position. The synchronized scan uses at most twice the shorter length in calls. Hence the total is at most twice the sum of the lengths, bounded by 4 × 2^117. All intermediate counters fit 256 bits. Charge one extra exit for each length loop, the alignment loop, and the synchronized scan, padding these and terminal checks by 32 iterations. The scan has two calls per successful iteration, so a per-call allowance also bounds the number of iterations.

- **replay_add**. At most four additions per charged call or exit for length, position, call counter and scan progress. The charge is 2658455991569831745807614120560689280 × 1274 = 3386872933259965644158900389594318142720 gates.
- **replay_sub**. At most two subtractions per charged call or exit for any remaining length and countdown updates. The charge is 1329227995784915872903807060280344640 × 1274 = 1693436466629982822079450194797159071360 gates.
- **replay_cmp**. At most four unsigned comparisons per charged call or exit for loop bounds, call budget and length guards. The charge is 2658455991569831745807614120560689280 × 1021 = 2714283567392798212469574017092463754880 gates.
- **replay_test**. At most four equality tests per charged call or exit for predicate result, equal states and terminal checks. Branch on equality or its complemented bit. The charge is 2658455991569831745807614120560689280 × 511 = 1358471011692184022107690815606512222080 gates.
- **replay_control**. Allow twelve control transfers per charged call or exit, covering the eight possible tests and two call-return pairs. Circuit temporaries, state copies and pending predecessors occupy fixed wires. The charge is 7975367974709495237422842361682067840 × 1532 = 12218263737254946703731794498096927930880 gates.
- **replay_fixed**. Allow 4,096 further non-memory operations in total for two seed reconstructions, length ordering and subtraction, alignment setup, entering and exiting the four loops and dispatching the final checks. The charge is 4096 × 6375 = 26112000 gates.

### Total work

The setup envelope including its one target permutation costs at most 634888663411712 gates. Dividing by the canonical denominator D = 70,080 and taking the base-two logarithm gives an upward-rounded preprocessing bound of 33.076781791289. The entire bound including preprocessing is 21006929994643949015758079469209182026666054 gates. The upward-rounded log2 cost in canonical complete-hash equivalents is 127.817058264018. Peak memory of at most 2^20 bytes contributes zero score penalty.
