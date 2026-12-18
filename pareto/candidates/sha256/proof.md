# sha256-r40: 128-Byte Three-Block Birthday Walk and Dereference-Metered 43,071-Gate Coupled-Wiggle B_2 Kernel (`collision-gates-v3`)

This candidate establishes an ordinary collision attack on `sha256-r40-prefix-v1` (the first 40 of the 64 SHA-256 steps on every block, from the standard SHA-256 initial value, with standard FIPS 180-4 Merkle-Damgard padding, feed-forward, and full 256-bit digest equality) under `collision-gates-v3 / hashsmash-gate-ledger-v3` (`D = 60,998` gates per canonical 40-step compression). Two distinct 128-byte (1,024-bit, three-padded-block) messages `M(x) = M_1 || M_2(x)` and `M(y) = M_1 || M_2(y)` share a fixed 64-byte Block-1 prefix `M_1` found by an in-candidate straight-line register-only scalar prefix circuit (Appendix B.2) and collide at the 40-step Block-2 chaining value `CV_2` via a 256-lane bit-sliced distinguished-point walk `g` compiled to a 4-opcode `43,071`-gate Boolean register circuit (`33,708` XOR, `4,625` AND, `3,652` OR, `1,086` ANDN; `0` MOVs; `924` data registers `<= 1,024`). Every data-dependent memory access and every compiled automatic-storage (stack-frame) access across online event handlers, native 32-bit `RecProg32` checkpoint-bisection recovery, fixed setup, final 128-byte message assembly, guarded setup emission, count-only builder parameter search (`offsets`, `selectors`, `wiggle_param_search`), and Block-1 prefix mining is priced explicitly via `addressed_memory_caps` with hard `#define` runtime meter caps matching each ledger row (`rows == caps`). All three freestanding C translation units — `wiggle_emitter_capped.c` (Appendix B.1), `m1_prefix_search_bounded.c` (Appendix B.2), and `fixed_setup_and_assembly_bounded.c` (Appendix B.3), together with their 49-function `gcc-13 -O2 -ffreestanding -fno-builtin -fno-jump-tables -fstack-usage` `.su` / `objdump -dr` / Tarjan-SCC lowering audit (Appendix B.4) — are exhibited verbatim inside this proof and mirrored in `experiments/r40_plain_experiment.py`. Total charged work is `absolute_gate_work_bound = 14648220576009487880539147520209996101151098` gates, giving `time_log2 = 127.497159181003` canonical-complete-hash-equivalents (`preprocessing_log2 = 67.32762046395`, `memory_log2_bytes = 20` with online search peak `1,048,573 <= 1,048,576` B, `nonuniform_advice_log2_bytes = 0`), and Section 4 + Appendix A prove the exact 60-digit outward-rounded random-function success lower bound `P_F >= 0.390000340527757918 > 0.39` on the current `Tp = 2113` plan, transferred to the fixed target solely via the single declared score-critical heuristic `H1-random-function-model` (Section 5).

## 1. Target, 128-Byte Three-Block Message Family, and Walk-B Bijection

Three-block message family and collision bijection: using fixed 64-byte Block-1 prefix `M_1 = (0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x3027aea4,0x00001903)` under the standard 40-step SHA-256 IV, one startup 40-step target compression (`target_compressions = 1`, `69,058` gates) produces `IV_2 = Compress_40(IV, M_1) = (0x0c0e6639, 0x89639b05, 0xa85e18c5, 0x492eb378, 0x6011d5d4, 0x4daa0538, 0x7a144ca5, 0x1273b69a)`, and exact 8-step algebraic inversion (`fx_solve_pw_from_iv2` in Appendix B.3) yields Block-2 constant prefix `PW[0..7] = (0xd3f1d5d7, 0xad6b9ef1, 0xed9cdafa, 0xc423ddbb, 0xb856127b, 0x810e5f24, 0x35fb3fe5, 0x36d22af2)` forcing the identical Step-8 working state `(0, 0, 0, 0, 0, 0, -K_9, K_9 - K_8)`. For each 256-bit state `x` with big-endian 32-bit words `y_0..y_7`, Block 2 has `W_0..W_7 = PW[0..7]` and `W_{8+k} = (y_k - 1_{8+k in {10,11}} K_{8+k}) mod 2^32` (`OFFSET = {10, 11}`, `cfg_off_mask = 0x03`, `cfg_cb_mask = 0x02`), and `M(x) = M_1 || M_2(x)` is a 128-byte (1,024-bit) message whose FIPS 180-4 padding appends the fixed 64-byte final block `PAD3 = 0x80 || 0^55 || uint64_be(1024)`. Because `x -> M_2(x)` is a bijection on `{0,1}^256`, `x != y` implies `M(x) != M(y)`; and because `enc_invert` bijectively recovers the 40-step Block-2 working state `s_2(x)` from the walk output `g(x) = f(x) XOR q`, `g(x) = g(y)` implies `s_2(x) = s_2(y)`, hence equal chaining values `CV_2 = IV_2 + s_2` and equal complete 3-block 40-step SHA-256 digests `Compress_40(CV_2, PAD3)`. With `couple_zero(cfg_cb = 2)` `W[16]/W[23]` carry fusion and `W[17..22]` splits `[272742526, 4030620218, 3690159672, 3524711316, 0, 2739885604]`, the 4-opcode `B_2` kernel executes `43071` instructions per batch (`33708` XOR, `4625` AND, `3652` OR, `1086` ANDN; `0` MOVs), `top_reg = 924` (`<= 1024`), packed body `172284` B, `slp_sha256 = 5a24f5f7aa8ff4210b627c56bd81401e791126eef9f064dd3b117eccff9cdf3b`, verified `256/256` bit-exact in `experiments/r40_plain_experiment.py` (`64944` bytes `<= 65,536` B, `sha256 = c366b17b5effb8ff1e595efddd481104bbc844271a2cca4cf207f3d87292403b`).

Walk-B state encoding and exact algebraic inverse (`QM = 0x74a40866`, `XM = 0x46eb57e6`): write `a_i, e_i` for the `a` and `e` words after `i` steps of Block 2 from `IV_2`, `T1_i` for the `T1` sum of the step producing them, and `W_j` for schedule word `j` of Block 2 (`j = 0..39`). With the fixed 32-bit polarity-shear masks `QM = 0x74a40866` and `XM = 0x46eb57e6` (re-chosen by sequential single-bit passes covered inside the charged count-only search envelopes of Section 3.1; every choice of `QM, XM` defines an exact bijection), define the eight 32-bit words `bw = [e_37, e_38, a_33, a_34, Q, T1_36, X, Y]` where `X = (e_35 + Ch(e_38, XM, e_36) + W_38) mod 2^32`, `Q = (T1_35 + Ch(a_34 ^ a_33, a_32, QM)) mod 2^32`, and `Y = (e_36 + W_39) mod 2^32` (deferring the `sigma_1` terms of `W_38` and `W_39` directly into their unique consumers `X` and `Y`). Using `PERM = (6, 1, 7, 0, 5, 4, 2, 3)` (which requires zero output-register moves), `f(x)` packs `(X, e_38, Y, e_37, T1_36, Q, a_33, a_34)` most-significant word first, placing `a_34` in bits `0..31` and `a_33` in bits `32..63`. Because `Ch(e_2, e_3, e_4) = Ch(e_2, XM, e_4) + (e_2 & e_3 & ~XM) - (e_2 & ~e_3 & XM) (mod 2^32)` and `Maj(a_6, a_7, a_8) = Ch(a_6 ^ a_7, a_8, QM) + (a_6 & a_7 & ~QM) - (~a_6 & ~a_7 & QM) (mod 2^32)`, `enc_invert` recovers `a_35 = Q + (a_34 & a_33 & ~QM) - (~a_34 & ~a_33 & QM) + Sigma_0(a_34)`, then `a_36, a_37, a_38`, `T1_38 = X + (e_38 & e_37 & ~XM) - (e_38 & ~e_37 & XM) + Sigma_1(e_38) + K_38`, `e_39 = a_35 + T1_38`, `a_39`, `T1_39 = Y + Sigma_1(e_39) + Ch(e_39, e_38, e_37) + K_39`, and all eight words of the 40-step Block-2 working state `s_2(x)` uniquely. The walk is `g(x) = f(x) XOR q` where `q` is the fixed 256-bit output-polarity mask emitted deterministically by `run()`, so `g(x) = g(y)` iff `f(x) = f(y)` iff `s_2(x) = s_2(y)`, yielding `CV_2(x) = CV_2(y)` and equal 256-bit 40-step digests `verifier/hash_functions.py:digest(M(x), "sha256", 40) == digest(M(y), "sha256", 40)` on distinct 128-byte messages.

## 2. Distinguished-Point Parallel Walk, 3-Stage Filter, and 2-Pass Checkpoint-Bisection Recovery

Plan, exact 60-digit outward-rounded probability certificate, and 1 MiB memory partition: with 3-stage bit-sliced DP filter (`s1_a = 11`, `s1_b = 15`, `s1 = 26`, `W = 96`, `D = 122`), `Tp = 2113`, `kappa = 13`, `tmax = 136757`, `cmax = 7`, `Sb = 2^48`, and `B = 1324518119931912000000000000000000000` (`B_outer = 308388406394960358738899231`), `_B` caches the literal integer `B` and `inflight_m` is lazy (`n != 256` only), so zero floating-point, `exp`, or `log` operations execute during module initialization or the filed `n = 256` attack. A 256-bit state `z` is a distinguished point (DP) iff its low `s1 = 26` bits are zero and its next `W = 96` bits satisfy `F = (z >> 26) mod 2^96 < Tp = 2113` (`theta = 2113 / 2^122`, mean trail length `L = 2^122 / 2113`, `fb = 12` bits since `2113 < 2^12`). Each DP's 48-bit table key concatenates the `kb = 36` bits of `z` above bit `121` (`(z >> 122) mod 2^36`) with the 12-bit value `F`, stored in 6-byte slot `t` as nonzero sentinel `key + 1` (`0` = empty; `max_trail = tmax + 256 + cmax - 1 = 137,019 < 2^18`). Re-evaluating Lemma 2's exact rational / 60-digit outward-rounded `certify_current_r40(Tp = 2113, B = 1324518119931912000000000000000000000)` in Section 4 and Appendix A (`P_rec = 0` identically because `capr = c + 2^48` bounds every non-cut finished trail, and all three filter caps `e1a_max = 165564930556253991489000000000000064`, `e1b_max = 10347808159765874468062500000000064`, `e2max = 10105271300750061035156250000064` have Chernoff + replay failure `< 6 * exp(-1000)` inside the `2^-90` reserve) certifies `P_F >= 0.390000340527757918 > 0.39` with every component bound strictly in `(0, 1)` (`P_coll <= 0.608679780970585923`, `P_delay <= 0.001151598419336984`, `P_table <= 0.0000005153693947739`, `P_cut_fresh <= 0.000000001662407675253`, `P_key <= 0.000064400111334893`). Search memory peak is `1048573 <= 1048576` bytes (`3` B headroom, `memory_log2_bytes = 20`): `code = 172284 + 1630 + 6235 = 180149` B; `927` 256-bit registers = `29664` B; `137020` packed 6-byte trail-table slots = `822120` B (`25692 <= 2^15` aligned 256-bit words, `address_bits = 15`); `COUNTERS = 16384` B (`512 = 2^9` aligned 256-bit words, `address_bits = 9`); and `ARRAYS = 256` B (`64` aligned 32-bit slots, `address_bits = 6`) for `RecProg32`.

Single-attempt execution rules (Steps 1 to 6): one fresh uniform 256-bit word `r` is sampled (`no restart`, `no amplification`, `no stored collision`, `no nonuniform advice`). Trail `t` (`t = 0, 1, 2, ...`) starts at `s_t = (r + t) mod 2^256` and iterates `z -> g(z)`: (1) `256` trails advance in parallel across the `256` bit-sliced lanes (`Q = 256 B = 339076638702569472000000000000000000000` evaluations total); (2) after each batch, the 3-stage short-circuit filter tests whether any lane has low `11` bits zero (incrementing `stage1a_batches`, halting if `> e1a_max = 165564930556253991489000000000000064`), if so whether any lane has low `15` bits zero (incrementing `stage1b_batches`, halting if `> e1b_max = 10347808159765874468062500000000064`), and if so forms the 256-bit mask `hit` of lanes whose low `26` bits are all zero; (3) for each set lane bit in `hit` (incrementing `stage1_hits`, halting if `> e2max = 10105271300750061035156250000064`), the lane is extracted and tested for `F < 2113`; on a DP, `finished` increments (halting after scanning if `finished > tmax = 136,757`), the 137,020-slot table is scanned for `key + 1`, and either Step 6 recovery runs on a match or `key + 1` is written to slot `ts[l]` and the next trail `nxt` starts in lane `l`; (4) at every multiple of `Sb = 2^48` batches, any lane of age `>= c = ceil(13 L) = 32711715939808625362516785203302375` is cut and restarted (`cut <= CMAX = 7`, halting on an eighth cut); (5) if Step 6 finds a matching key `(t_0, t_1)`, Pass 1 walks both trails from `(r + t_0) mod 2^256` and `(r + t_1) mod 2^256` for at most `capr = c + 2^48 = 32711715939808625362798260180013031` steps storing `D_chk = ceil(capr / 12791) = 2557400980361865793354566506139`-spaced 64-byte checkpoint pairs (`<= KCHK = 12,791` pairs = `818,624 <= 822,120` B in the reused table region), and Pass 2 aligns the longer trail by `d = l_a - l_b`, bisects in `<= 14 <= 16` steps over `[0, KCHK]` caching `alo`, and walks both trails jointly `<= D_chk` steps to the first distinct pair `x != y` with `g(x) = g(y)`, returning the distinct 128-byte messages `M(x), M(y)` (`fx_assemble_colliding_messages` in Appendix B.3).

## 3. Gate-Model Circuit, Dereference-Metered Preprocessing, Compiled Stack Lowering, and Addressed-Memory Ledger (`collision-gates-v3` / `hashsmash-gate-ledger-v3`)

### 3.1 Machine, 4-Opcode 43,071-Gate Coupled-Wiggle B_2 Kernel, Straight-Line M_1 Prefix Circuit, and Parameter-Search Envelopes

Bit-sliced 4-opcode `B_2` kernel and count-only search envelopes (`offsets = 1641 * 2^48`, `selectors = 407 * 2^48`, `wiggle_param_search = 14336 * 2^48`): each 256-bit register holds one bit position across 256 lanes, rotations rename wires for zero gates, signals carry free polarity bits, and every native 32-bit body record encodes one 2-bit opcode (`XOR`, `AND`, `OR`, `ANDN`) and three 10-bit register indices (`< 1,024`). Inside `B_2`, `add3` pair-carry templates (`T0, T1, T2`), `_adduc` constant folding (`96`-word `UCD` table), `addm` zero-constant four-operand bit-0 carry absorption, `_ch3` polarity-sheared tail fusion, and `couple_zero(cfg_cb = 2)` `W[16]/W[23]` carry-saved split fusion across `W[17..22]` produce `43,071` records with `924` data registers and `0` register moves (`172,284` B). Deterministic count-only parameter search uses an 8-probe `1,024`-slot CSE table and 8-entry recent-gate ring across three bounded phases: `1,641` offset builds (`64` endpoint placements, `1` initial point, `3 * 192` coordinate flips, and `1,000` xorshift perturbations -> `offsets = 1641 * 2^48 = 461900436782186496`), `407` addition-selector builds (`31` three-operand sites + `17 * 10` four-operand reductions + `2` constant-carry forms = `203` alternatives in two validation passes plus baseline = `1 + 2 * 203 = 407`, retaining the all-zero selector baseline -> `selectors = 407 * 2^48 = 114560315521236992`), and `14,336` coupled-wiggle builds (`<= 64` retained `M_1` hits times `224` mask/split trials -> `wiggle_param_search = 14336 * 2^48 = 4035225266123964416`), each enforced at runtime by `MFN`/`MLP` and `ALD`/`AST` in Appendix B.1.

In-candidate straight-line register-only scalar Block-1 `M_1` prefix circuit and compiled stack lowering (`m1_prefix_mining`, `m1_prefix_stack_loads`, `m1_prefix_stack_stores`, `m1_hitbuf_loads`, `m1_hitbuf_stores`): `M_1` is selected inside the candidate by `mine_m1_bounded(0x30261218, 106496, 65536, 100, out_hits)` in `m1_prefix_search_bounded.c` (8269 B, `sha256 = 0928b196f8717e08a41bdf5b9a2995b3ea5b9efd39782e78678b4d0da85f2282`, Appendix B.2; compiled object `m1_miner.o` `sha256 = 4ed92ca9e7ee89f5a469638cfb8ee34cb09d40e6cc7e539c32eaddee67698e21`, flat-arena ELF `__st_e = 0x006f80 <= 0x100000` with `16,384` B = `2^9`-word `.stack` region, `address_bits = 9`) and `experiments/r40_plain_experiment.py`. Inside `score_m1_pair_scalar(u32 m14, u32 m15)`, all 24 message-expansion words, 40 SHA-256 rounds, 8-step `solve_pw` inversion, 3 `W[16]/W[23]` carry tests, and `6 * 5 = 30` split-carry tests are unrolled into a single straight-line scalar 32-bit body (`0` C arrays, `0` constant tables, `0` pointers, `0` loops, and `0` `[` or `]` tokens even after `gcc-13 -E -P`). In the compiled x86-64 object `m1_miner.o` (Appendix B.4), `score_m1_pair_scalar` has static `.su = 56` B, `0` CFG cycles (`0` Tarjan SCCs), `3,160` total instructions (`<= 3,584` charged at entry by `m1_step(3584, 64, 64)`), `43` total frame stack loads (`<= 64`), and `27` total frame stack stores (`<= 64`), while `mine_m1_bounded` has static `.su = 80` B (total stack `56 + 80 = 136` B `< 16,384` B = `2^9 * 32` B) and `1` inner-loop Tarjan SCC of `99` instructions (`<= 512` charged per iteration by `m1_step(512, 64, 64)`), `4` stack loads (`<= 64`, entry+loop `<= 13 <= 64`), and `1` stack store (`<= 64`, entry+loop `<= 11 <= 64`). Across `106,496 * 65,536 = 6,979,321,856` evaluations, runtime meter `m1_step` enforces `M1_EVAL_NM_CAP = 6979321856 * 4096 = 28587302322176` (`m1_prefix_mining`, priced at `signed_divide[64] = 50,099`), `M1_STK_LD_CAP = 6979321856 * 128 = 893353197568` (`m1_prefix_stack_loads`, `load_unsigned`, `width = 64, address_bits = 9`), and `M1_STK_ST_CAP = 6979321856 * 128 = 893353197568` (`m1_prefix_stack_stores`, `store`, `width = 64, address_bits = 9`). Every retained hit write goes through `M1_HST` enforcing `M1_HIT_ST_CAP = 256` (`m1_hitbuf_stores = 256` at `store(width = 32, address_bits = 5)` in the `1,024`-byte = `2^5`-word hit buffer), and every hit read at the entry of `search_wiggle_params_bounded` goes through `HLD_SC/HLD_MK/HLD_14/HLD_15` enforcing `HITBUF_LD_CAP = 256` (`m1_hitbuf_loads = 256` at `load_unsigned(width = 32, address_bits = 5)`).

Complete dereference-instrumented count-only parameter search and compiled x86-64 stack lowering (`offsets`, `selectors`, `wiggle_param_search`, `builder_search_loads`, `builder_search_stores`, `builder_search_stack_loads`, `builder_search_stack_stores`): Appendix B.1 (`wiggle_emitter_capped.c`, 61204 B, `sha256 = 5414b1692d71398d26632dd4b66080d1aed5398147f11678175ca4efa212dd2d`; compiled freestanding object `emitter.o` `sha256 = 252e2673d120658ae8254782f79c0e7796bf6b5702926e5bc4013e47b6ea133f`, `.text = 164712` B, `.data + .bss = 266824` B `< 2^15 * 32` B [`address_bits = 15`], flat-arena ELF `__st_e = 0x06ca00 <= 0x100000` with `16,384` B = `2^9`-word `.stack` [`address_bits = 9`]) eliminates all automatic C arrays and all raw `[` / `]` array subscripts in every function body (`0` raw `[` or `]` tokens exist in any of the `42` function bodies). During parameter search (`cur_phase in {1, 2, 3}`), every static-arena read and write — both inside `count_only_build` and all its callees AND inside all three outer search drivers (`search_offsets_bounded`, `search_selectors_bounded`, `search_wiggle_params_bounded`, including `AH`, `PW`, `cfg_splits`, `wig_spw/ssp/bsp`, `srch_hit_*`, `srch_pw_bank`, and `srch_top_*`) — executes `ALD/ALD2/PLD` (`m_ld(1ULL)`) or `AST/AST2/PST` (`m_st(1ULL)`), incrementing the single cumulative global search counters `srch_ld` and `srch_st` checked on every dereference against `SRCH_LD_CAP = 2^56 = 72057594037927936` (`builder_search_loads`, `load_unsigned`, `width = 64, address_bits = 15`) and `SRCH_ST_CAP = 2^56 = 72057594037927936` (`builder_search_stores`, `store`, `width = 64, address_bits = 15`; measured 32-build run: `srch_ld = 42,797,198` [`~1.34M`/build], `srch_st = 15,141,167` [`~0.47M`/build]). All `42` functions carry `__attribute__((noinline, noclone))` with `<= 6` register arguments (`100%` `static` `.su` frames, `0` dynamic frames, `0` indirect jumps, `nm -u` empty); summing all `42` `.su` frame sizes gives `3760` B and recursive `XOR -> XOR_impl` (`96` B/level) is hard-capped at `XOR_DEPTH_LIMIT = 64`, proving peak stack usage `<= 3760 + 64 * 96 = 9904` B `< 16,384` B (`2^9` aligned 256-bit words, `address_bits = 9`). Every function entry executes `MFN(nm, sld, sst)` strictly dominating (`>=`) that function's total static `objdump -dr` instruction count, total frame stack loads (`pop`/`leave`/`ret`/`%rsp`/`%rbp`), and total frame stack stores (`call`/`push`/`%rsp`/`%rbp`) across all `42/42` functions (Appendix B.4), and every `for`/`while` loop body executes `MLP(768, 80, 64)` strictly dominating the worst-case Tarjan-SCC cycle across the entire compiled object (`87` SCCs audited: max `(700 insns, 61 sld, 47 sst) <= (768, 80, 64)`). Phase-specific non-memory meters `off_nm`, `sel_nm`, `wig_nm` and cumulative search stack meters `srch_sld`, `srch_sst` enforce hard runtime caps matching the ledger (`rows == caps`): `offsets = OFFSETS_NM_CAP = 1641 * 2^48 = 461900436782186496`, `selectors = SELECTORS_NM_CAP = 407 * 2^48 = 114560315521236992`, `wiggle_param_search = WIGGLE_NM_CAP = 14336 * 2^48 = 4035225266123964416` (all at `signed_divide[64] = 50,099`), `builder_search_stack_loads = SRCH_STK_LD_CAP = 2^56` (`load_unsigned`, `width = 64, address_bits = 9`), and `builder_search_stack_stores = SRCH_STK_ST_CAP = 2^56` (`store`, `width = 64, address_bits = 9`).

### 3.2 192-Gate `branch_if` Multiplexer Circuit and Main-Loop 3-Stage Filter Accounting

Exhibited `192`-gate `branch_if` circuit and published `select[64] = 192` cap identity (`batch_branches_v11`, `recovery_branches_v11`): every conditional branch in the fixed-record control and recovery machines selects the next 64-bit program counter `PC'[0..63]` between fall-through `PC_fall[0..63]` and target `PC_target[0..63]` from 1-bit condition wire `cond` via the explicit 2:1 Boolean multiplexer circuit `d_i = PC_target[i] XOR PC_fall[i]`, `m_i = cond AND d_i`, `PC'[i] = PC_fall[i] XOR m_i` for `i = 0..63` (fanout of `cond` is free wiring), using `64` two-input `AND` gates and `128` two-input `XOR` gates = `192` Boolean gates, which equals the published `integer_caps_by_width` entry `select` at `width = 64` (`value = 192`). In the main loop, Stage-1a runs `10` `or256`, `1` `not[256]`, `1` `equal[256]` (`511`), and `1` `branch_if` (`B` times); Stage-1b runs `4` `or256`, `1` `not[256]` (`0g`), `1` `equal[256]`, `1` `add[128]` (`634`), `1` `unsigned_compare[128]` (`509`), and `2` `branch_if` (`e1a_max = 165564930556253991489000000000000064` times); Stage-1c runs `11` `or256`, `1` `not[256]` (`0g`), `1` `equal[256]`, `1` `add[128]`, `1` `unsigned_compare[128]`, and `2` `branch_if` (`e1b_max = 10347808159765874468062500000000064` times); inner loop control runs `1` `add[32]` (`154`), `1` `unsigned_compare[32]` (`125`), and `1` `branch_if` (`B` times); outer loop control runs `1` `add[128]`, `1` `unsigned_compare[128]`, and `1` `branch_if` (`B_outer = 308388406394960358738899231` times), giving `batch_branches_v11 = 2*B + 2*e1a_max + 2*e1b_max + B_outer = 3000861717604252138309085358738899487` invocations at `select[64] = 192` gates.

### 3.3 Online Event Handlers, Native 32-Bit `RecProg32` Recovery, and Addressed-Memory Accounting

Online event-handler non-memory envelopes, `addressed_memory_caps`, and `ctz[256]` accounting (`slice_checks`, `slice_lane_loads`, `stage1_hits`, `stage1_hit_ctz256`, `stage1_hit_copy_writes`, `stage1_hit_copy_reads`, `finished_events`, `finished_table_loads`, `finished_table_stores`, `finished_lane_loads`, `finished_lane_stores`, `cut_trails`, `cut_lane_loads`, `cut_lane_stores`, `event_plane_reads`, `event_plane_writes`): non-memory arithmetic, bit shifts/masks, comparisons, and control for the four bounded handlers are charged at `neutral_caps` `K = 6,375` gates per word operation using conservative structural envelopes: `SLICE_OPS = 1,300` per `2^48`-batch age check (`slice_checks = 6117323735251594030161100`), `HIT_OPS = 2,800` per Stage-1c hit (`256 * 9 = 2,304` lane-bit shift/mask ops, window test `F < 2113` `<= 15`, and counter/control ops < `2,800`; `stage1_hits = 28294759642100170898437500000179200`), `EVENT_OPS + 6 * slots = 3,800 + 6 * 137,020` per finished event (`<= 3,800` for key/sentinel formation, start arithmetic, 256-bit lane insertion, and counters plus `6` non-memory ops per scanned slot across `fin_n = tmax + 1 = 136758` events; `finished_events = 112951167360`), and `CUT_OPS = 4,200` per cut trail across `cmax = 7` cuts (`cut_trails = 29400`). Lowest-set-bit lane selection on each Stage-1c hit is priced directly in `stage1_hit_ctz256 = 10105271300750061035156250000064` at `integer_caps_by_width` `ctz(width = 256) = 1526` gates, and every memory access is charged separately in `addressed_memory_caps`: (a) on each of `slice_n = 4705633642501226177047` slice checks, reading all `256` 128-bit `births[0..255]` entries (`512` 64-bit limbs in `16,384`-byte `COUNTERS`, `address_bits = 9`) is charged as `slice_lane_loads = 2409284424960627802648064` at `load_unsigned(width = 64, address_bits = 9)`; (b) on each of `e2max = 10105271300750061035156250000064` Stage-1c hits, storing and reading all `256` bit-planes in the `8 KiB` (`256` x 256-bit words, `address_bits = 8`, `COUNTERS[0..8191]`) hit-copy buffer are charged as `stage1_hit_copy_writes = 2586949452992015625000000000016384` at `write(width = 256, address_bits = 8)` (`197,118` g) and `stage1_hit_copy_reads = 2586949452992015625000000000016384` at `read(width = 256, address_bits = 8)` (`195,840` g); (c) on each of `fin_n = 136758` finished events, scanning all `137020` packed 6-byte slots in the `822,120`-byte (`25,692 <= 2^15` 256-bit words, `address_bits = 15`) trail table and writing one 6-byte slot are charged as `finished_table_loads = 112431486960` at `load_unsigned(width = 8, address_bits = 15)` and `finished_table_stores = 820548` at `store(width = 8, address_bits = 15)`, while reading/updating `births[l]` (`2` x 64-bit) and `ts[l]` (`1` x 64-bit) in `COUNTERS` (`COUNTERS[8192..16383]`, `address_bits = 9`) are overcharged by `8` limb loads and `8` limb stores per event (`finished_lane_loads = 1094064`, `finished_lane_stores = 1094064` at `width = 64, address_bits = 9`), and likewise `cut_lane_loads = 56`, `cut_lane_stores = 56` for `cmax = 7` cuts, plus `event_plane_reads = 35011840` and `event_plane_writes = 35011840` (`width = 256, address_bits = 8`) for plane buffer reload/writeback across all finished and cut events.

Scalar `RecProg32` and 2-pass checkpoint-bisection recovery (`recovery_array_reads`, `recovery_array_writes`, `recovery_ram_addr_add8`, `recovery_ram_addr_and8`, `recovery_branches_v11`, `recovery_checkpoint_stores`, `recovery_checkpoint_loads`, `recovery_surr_*`, `recovery_residual`): `recover()` in `experiments/r40_plain_experiment.py` directly executes the 2-pass checkpoint schedule with `KCHK = 12791`, `D_chk = ceil(capr / 12791) = 2557400980361865793354566506139`, `capr = 32711715939808625362798260180013031`: Pass 1 walks both trails up to `capr` steps storing at most `12,791` 64-byte (`8` x 64-bit limb) checkpoint pairs in the reused `822,120`-byte (`address_bits = 15`) table region (`12791 * 64 = 818624 <= 822120` B); Pass 2 runs `1` initial alignment walk (`<= D_chk - 1` steps), at most `14 <= 16` bisection steps on `[0, 12791]` (caching `alo` so each step runs `1` single-lane walk of `<= D_chk - 1` steps and `1` stored-checkpoint probe), and `1` joint walk of `<= D_chk` steps, totaling `<= capr + 15*(D_chk - 1) + D_chk < capr + 17*D_chk = NB = 32755191756474777081285287810617394` two-lane steps (`2*NB = 65510383512949554162570575621234788` lane calls). `RecProg32` (`326` 5-byte records = `1,630` B: `71` init = `40` `S` + `31` `T`; `255` per-lane; `1060` executed records/lane: `313` xor32, `54` and32, `0` or32 at `32` g, `269` add32 at `154` g, `258` rot32/`48` shr32/`18` mov32 at `0` g, `2` `R` at `0` g, `6` `A` at `34` g, `6` `C` at `29` g, `6` `J` branches) initializes `mem[1..7]` and `mem[40..63]` (`31` `T` stores) once; per-call `head` writes `mem[8..15]` (`8` `T`) and the `6` loop iterations (`p[0] = 0,4,8,12,16,20`, covering rounds `10..33` = `24` rounds, a multiple of `4`) read `mem[40..63]` (`24` `L`) and `mem[1..24]` (`24` `L`) and write `mem[16..39]` (`24` `T`), so no call ever reads prior-call data and `f_one` resets only the `10` overwritten scalar registers (`[3,4,5,6,7,8,10,11,12,30]`, `0` `mem` copies, verified across `256` consecutive calls in `--selftest`). Every `L`/`T` computes `idx = (p[z] + imm) & 63` in `0..63` (charged in `recovery_ram_addr_add8` at `add[8] = 34` and `recovery_ram_addr_and8` at `and[8] = 8` for all `5240830681035964333005646049698783071` accesses) and accesses the `256`-byte (`2,048`-wire, `64` x 32-bit aligned slot, `M = 2^6 = 64`, `width = 32`) array, charged as `recovery_array_reads = 3144498408621578599803387629819269824` at `addressed_memory_caps` `read(width = 32, address_bits = 6)` (`3*32*63 = 6,048` g) and `recovery_array_writes = 2096332272414385733202258419879513247` at `write(width = 32, address_bits = 6)` (`2*63 + 3*32*64 = 6,270` g). Surrounding per-step ops (`NB` times `26` zero-gate register resets/copies/shifts [`10` scalar register resets + `8` predecessor saves + `8` shifts], `8` xor256, `10` and256, `8` or256, `17` eq256, `1` add128, `1` ucmp128, `3` spare `K`), `recovery_branches_v11 = 15*NB = 491327876347121656219279317159260910` at `select[64] = 192`, `recovery_residual = KCHK*80 + 16*100 + 600 + 71 = 1025551` `K`-ops, `recovery_checkpoint_stores = 102328` (`store`, `width = 64, address_bits = 15`), and `recovery_checkpoint_loads = 1024` (`load_unsigned`, `width = 64, address_bits = 15`) complete recovery.

### 3.4 Setup Emitter, Exhibited Fixed Setup and Assembly, and Total Charged Gate Work

Complete dereference-instrumented setup emitter (`run()`, `cur_phase == 0`) and exhibited fixed-setup zeroing/packing/assembly program (`fixed_setup`, `fixed_setup_mem_reads`, `fixed_setup_mem_writes`, `fixed_setup_stack_loads`, `fixed_setup_stack_stores`, `wasm_setup`, `builder_setup_loads`, `builder_setup_stores`, `builder_setup_stack_loads`, `builder_setup_stack_stores`): (1) In `wiggle_emitter_capped.c` (Appendix B.1, `61204` B, `sha256 = 5414b1692d71398d26632dd4b66080d1aed5398147f11678175ca4efa212dd2d`), `run()` sets `cur_phase = 0` and executes through the identical `42` `NOINLINE` functions, `ALD/AST/ALD2/AST2/PLD/PST` dereference macros, and `MFN`/`MLP(768, 80, 64)` compiled-frame stack and instruction meters audited in Appendix B.4 (`0` raw `[` or `]` subscripts, `0` automatic arrays, peak stack `9904 < 16,384` B = `2^9` words at `address_bits = 9`, static arena `266824 < 1,048,576` B = `2^15` words at `address_bits = 15`), checking `setup_nm`, `setup_ld`, `setup_st`, `setup_sld`, and `setup_sst` on every step against hard `#define` runtime caps matching the ledger (`rows == caps`): `wasm_setup = SETUP_NM_CAP = 2^40 = 1099511627776` (`signed_divide[64] = 50,099`; measured `setup_nm = 1,869,817,820`), `builder_setup_loads = SETUP_LD_CAP = 2^32 = 4294967296` (`load_unsigned`, `width = 64, address_bits = 15`; measured `setup_ld = 3,583,742`), `builder_setup_stores = SETUP_ST_CAP = 2^32 = 4294967296` (`store`, `width = 64, address_bits = 15`; measured `setup_st = 1,174,931`), `builder_setup_stack_loads = SETUP_STK_LD_CAP = 2^32 = 4294967296` (`load_unsigned`, `width = 64, address_bits = 9`; measured `setup_sld = 203,804,800`), and `builder_setup_stack_stores = SETUP_STK_ST_CAP = 2^32 = 4294967296` (`store`, `width = 64, address_bits = 9`; measured `setup_sst = 149,108,224`), emitting `43,071` records (`924` registers, `174,034` calls, `0` moves, `xor_peak = 1`, `slp_sha256 = 5a24f5f7aa8ff4210b627c56bd81401e791126eef9f064dd3b117eccff9cdf3b`). (2) Appendix B.3 (`fixed_setup_and_assembly_bounded.c`, `9788` B, `sha256 = a8451428dd3773dbfeefa54c75722bdacfb78395bf1b1dbc6e34cf5c8ff3c577`; compiled object `fixed_setup.o` `sha256 = f059853c38b36da20a7dfe11b8cff5af6eb20f007f6f69671912122da6f6a76a`, `.data + .bss = 16896` B `< 1` MiB [`ab = 15`], flat-arena ELF `__st_e = 0x0091e0 <= 0x100000` with `16,384` B `.stack` [`ab = 9`], total `.su = 272` B `< 16,384` B, `0` raw `[` or `]` subscripts in any function body) exhibits `run_fixed_setup_and_assembly_bounded` verbatim across all four fixed-setup and output-assembly routines with exact closed-form and runtime-metered counts (`rows == caps`): `fx_zero_live_state` writes `25,692 + 927 + 512 + 8 = 27,139` 256-bit zero words (`0` reads, `160 + 27,139 * 16 = 434,384` non-mem ops, `(16, 16)` stack ops, `0` loop stack spills); `fx_init_and_pack_256_lanes` reads `1` (`r`) `+ 1` (`pin`) `+ 128 * 256` (`x_t`) `= 32,770` 256-bit words and writes `2 + 64 + 256 + 128 * 2 = 578` 256-bit words (packing `256` initial lanes into `256` bit-planes in `128` 2-plane blocks using 8 scalar GPR accumulators: `256 + 64*12 + 256*10 + 128*(256*40 + 24) = 1,317,376` non-mem ops, `64 + 32,768 * 8 = 262,208` stack loads dominating `scc_rds = 7 <= 8`, `32` stack stores dominating `scc_wrs = 0`); `fx_solve_pw_from_iv2` executes `1` read, `1` write, `320` non-mem ops, and `(16, 16)` stack ops (`0` loops); `fx_assemble_colliding_messages` executes `3` reads, `2 * 4 = 8` writes (`128`-byte colliding pair `M(xa), M(xb)`), `320 + 2 * 192 = 704` non-mem ops, `48 + 2 * 32 = 112` stack loads (`scc_rds = 30 <= 32`), and `32 + 2 * 24 = 80` stack stores (`scc_wrs = 1 <= 24`); plus `run_fixed_setup_and_assembly_bounded` wrapper `(96` non-mem, `16` sld, `16` sst), giving exact totals `fx_nm = 1,752,880 <= FIXED_NM_CAP = 1,835,008` (`fixed_setup`, `signed_divide[64] = 50,099`), `fx_rd = 32,774 <= FIXED_MEM_RD_CAP = 65,536` (`fixed_setup_mem_reads`, `read`, `w = 256, ab = 15`), `fx_wr = 27,726 <= FIXED_MEM_WR_CAP = 65,536` (`fixed_setup_mem_writes`, `write`, `w = 256, ab = 15`), `fx_sld = 262,368 <= FIXED_STK_LD_CAP = 524,288` (`fixed_setup_stack_loads`, `load_unsigned`, `w = 64, ab = 9`), and `fx_sst = 160 <= FIXED_STK_ST_CAP = 512` (`fixed_setup_stack_stores`, `store`, `w = 64, ab = 9`). Total charged work is `absolute_gate_work_bound = 14648220576009487880539147520209996101151098` gates (`time_log2 = 127.497159181003`, `preprocessing_log2 = 67.32762046395`).

## 4. Lazy-Random-Function Theorem (Lemma 1 & Lemma 2) and Complete Current-Parameter Certificate (`Tp = 2113`)

Heuristic `H1-random-function-model` (declared in Section 5) compares the single bounded attempt on the fixed walk `g` with the identical bounded procedure `A_F` in which every evaluation of `g` is replaced by lazy sampling of a uniformly random function `F : {0,1}^256 -> {0,1}^256`, stating that the real attempt succeeds with probability at least `P_F`. Lemma 1 below is an unconditional deterministic theorem about `g` itself, and Lemma 2 below is an unconditional probability theorem about `A_F` on the exact submitted parameters (`Tp = 2113`, `s1_a = 11`, `s1_b = 15`, `s1 = 26`, `W = 96`, `D = 122`, `kappa = 13`, `c = ceil(13 L)`, `Sb = 2^48`, `M = capr = c + 2^48`, `tmax = 136,757`, `CMAX = 7`, `B = 1324518119931912000000000000000000000`, `Q = 256 B = 339076638702569472000000000000000000000`), with no heuristic premise; Appendix A exhibits the standalone 60-digit outward-rounded rational/decimal verifier `certify_current_r40()` and its complete verbatim output.

**Lemma 1 (deterministic recovery correctness on `g`, no premise).** Let `x != y` be evaluated inputs on two different finished trails of the single attempt with `g(x) = g(y)`. Because every trail of age `>= c` is cut at the next `Sb = 2^48`-batch slice check, every finished trail has length at most `M = c + 2^48 = capr = 32711715939808625362798260180013031`. Both trails continue identically after `g(x) = g(y)`, so they terminate at the exact same DP (`F < 2113 < 2^12` is encoded in the low 12 bits of the 48-bit key) and trigger Step 6 recovery. Pass 1 reaches both DPs within `capr` steps without truncation and stores every `D_chk = ceil(capr / 12791)`-th state pair (`<= 12,791` checkpoint pairs). Ordering the trails so `l_1 >= l_2` with `d = l_1 - l_2`, the predicate `P(j) : A_{j+d} = B_j` is true at `j = l_2`, stays true once true (`A_{j+1+d} = g(A_{j+d}) = g(B_j) = B_{j+1}`), and is false at `j = 0` (if `B_0 = A_d`, every point of `B` would lie on `A`, and since a finished trail repeats no point before its DP, `g(x) = g(y)` would force `x = y`). Thus bisection maintains `P(lo * D_chk) = false` and `P(min(hi * D_chk, l_2)) = true`, bracketing the first merge index in `(lo * D_chk, min(hi * D_chk, l_2)]` in `<= 14 <= 16` steps, and the joint walk of `<= D_chk` steps from `(A_{lo*D_chk + d}, B_{lo*D_chk})` returns the first predecessor pair `a != b` with `g(a) = g(b)`, hence `f(a) = f(b)` and `M(a) != M(b)` with equal 3-block 40-step SHA-256 digests. A 48-bit key collision without a trail merge halts the attempt and is charged in `P_key` below.

**Lemma 2 (random-function lower bound for `A_F` at `Tp = 2113`, no premise).** Let `LANES = 256`, `B = 1324518119931912000000000000000000000`, `Q = 256 B = 339076638702569472000000000000000000000`, `N = 2^256`, `s1_a = 11`, `s1_b = 15`, `s1 = 26`, `W = 96`, `D = 122`, `theta = 2113 / 2^122 = 1 / L`, `c = ceil(13 L) = 32711715939808625362516785203302375`, `Sb = 2^48`, `M = capr = c + Sb = 32711715939808625362798260180013031`, `N' = (1 - theta) N`, `q = Q / L = 134752.815295...`, `tmax = 136,757`, and `CMAX = 7`. Let `Pi_m = prod_{i=0}^{m-1} (1 - i / N')`, `PP = Q(Q - 1) / (2 N')`, `H = (Q(Q - 1)/2 + 2^18 Q) / N'`, `k = 137496` be the least integer with `e^{-q} (e q / k)^k <= 2^{-40}`, `n_2 = k + 263 = 137759`, `p = e^{-c / L}`, and `p_2 = e^{-(c - 1)/L} (1 + (c - 1) theta / (1 - theta))`. Then for uniformly random `F : {0,1}^256 -> {0,1}^256`,

```text
P_F >= 1 - (P_coll + P_delay + P_own + P_long + P_age + P_dist + P_N1_tail
            + P_cut_fresh + P_cut_S + P_cut_X + P_cut_J2a + P_cut_J2b + P_cut_Y
            + P_key + P_table + P_tiny)
    >= 0.390000340527757918 > 0.39,
```

where every single one of the sixteen failure-event probability bounds (and every sub-component of `P_tiny`) is strictly inside `(0, 1)` under 60-digit outward rounding:

| Failure / Union-Bound Term | Formula / Event Meaning | Certified Upper Bound (`< 1`) |
| :--- | :--- | :---: |
| `P_coll` | `shift * Pi_Q` (no first non-DP collision in `Q` evaluations, `shift = (1 - k Q / N')^-1`) | `<= 0.608679780970585923` |
| `P_delay` | Detection-delay sum over `22,000` bins (`rho(y) > B - b(t)`) | `<= 0.001151598419336984` |
| `P_own` | Partner `y` lies on the same trail as `t` (`Q L / N'`) | `<= 0.000007368497716715` |
| `P_long` | Partner `y` lies on a long trail (`M Q E[S_c] / N'`) | `<= 0.000029231910258639` |
| `P_age` | Combined merge age reaches cut threshold (`a(t) + rho(y) >= c`, `PP * p_2`) | `<= 0.000015710377615988` |
| `P_dist` | Disturbance collision on partner suffix before DP (`PP * L * (Q + 2^18) / N'`) | `<= 0.000003658186192894` |
| `P_N1_tail` | Lottery DP count `N_1 = sum_{t=1}^Q xi_t >= k = 137496` (`2^-40`) | `<= 0.0000000000009094947017730` |
| `P_cut_fresh` | At least `8` fresh cut trails (`P(Binomial(137759, p) >= 8)`) | `<= 0.000000001662407675253` |
| `P_cut_S` | Non-fresh cut / non-simple replay root event `S` (self-loop `Q L / N'`) | `<= 0.000007368497716715` |
| `P_cut_X` | Non-fresh cut / non-simple replay root event `X` (`a(t) + sigma(e') >= c`) | `<= 0.000015876548939898` |
| `P_cut_J2a` | Non-fresh cut / non-simple replay root event `J2a` (collision on `[e', f'(e'))`) | `<= 0.000007316372385787` |
| `P_cut_J2b` | Non-fresh cut / non-simple replay root event `J2b` (`e'` in `>= c` zero run) | `<= 0.000015710377615988` |
| `P_cut_Y` | Non-fresh cut / non-simple replay root event `Y` (fresh collision at age `>= c - 1`) | `<= 0.000001122169829714` |
| `P_key` | False 48-bit DP key match (`C(136757, 2) / (2^36 * 2113)`) | `<= 0.000064400111334893` |
| `P_table` | Table capacity `136,757` reached with `C <= 24` collisions (`P(N_1 >= 136,733)`) | `<= 0.0000005153693947739` |
| `P_tiny` | `P_start + P_dp_repeat + P_same_batch + P_25 + 2^-90` (incl. `6` `< e^-1000` filter tails) | `<= 0.0000000000000000000000000008094780664892` |

**Proof of Lemma 2 (Steps 0 to 7).**
1. **Step 0 (notation and start separation) & Step 1 (lazy sampling with a free-run table).** Realise `F` via i.i.d. uniform 256-bit draws `V_1, V_2, ..., V_Q` (extended by i.i.d. draws beyond `Q` for stopping-time scans): evaluation index `t` (`1 <= t <= Q`, lane `(t - 1) mod 256`, batch `b(t) = ceil(t / 256)`) outputs `V_t` if its input is fresh and the previously assigned `F`-value otherwise. Let `xi_t = 1{V_t is DP}`; the `xi_t` are i.i.d. `Bernoulli(theta)` (`theta = 2113 / 2^122`), and conditioned on `xi`, fresh draws with `xi_t = 0` are independent and uniform on the `N'` non-DP values (`L1`), while fresh draws with `xi_t = 1` are uniform on the `theta N` DP values. Because `r` is uniform on `{0,1}^256` and independent of `F`, the `< 2^18` starts `(r + t') mod 2^256` collide with any of the `<= Q` outputs with probability at most `P_start = Q 2^18 / N <= 0.0000000000000000000000000000000007676423058045` (`E_1`), outside which every non-fresh evaluation is preceded on its trail by a fresh collision. By the multiplicative Chernoff bound for `N_1 = sum_{t=1}^Q xi_t ~ Binomial(Q, theta)` (`E[N_1] = q`), `P(N_1 >= k) <= e^{-q} (e q / k)^k <= 2^{-40} = P_N1_tail` (`L4`).
2. **Step 2 (free run and first non-DP collision `tau`) & Step 3 (output on a good undisturbed pair).** Outside `E_1` and the DP-repeat event `E_2` (that some DP-valued draw equals one of `<= k - 1` earlier DP draws on `N_1 <= k - 1`, probability `P_dp_repeat <= k^2 L / N' <= 0.0000000000000000000000000000000004108291130291`), the real run coincides with the free run (determined by `xi` alone) up to the first non-DP collision `tau = min{t : xi_t = 0 and V_t = V_y for some y < t with xi_y = 0}`. Conditioning on `xi` with `N_1 <= k - 1`, `n_0(t) - 1 >= t - k`, so `P(tau = t, V_t = V_y | xi) = Pi_{n_0(t)-1} / N' <= shift * Pi_{t-1} / N'` where `shift = (1 - k Q / N')^{-1}`, and `Pi_m` satisfies `exp(-m(m-1)/(2N') - (m-1)m(2m-1)/(6N'^2)) <= Pi_m <= exp(-m(m-1)/(2N'))`. Call `(t, y)` *good* when `(G1)` `y` is not on the trail of `t`, `(G2)` `b(y) < b(t)`, `(G3)` the trail of `y` is short (its first `c` lottery coins contain a `1`, so it is never cut), and `(G4)` `rho(y) <= B - b(t)` and `a(t) + rho(y) <= c - 1` (where `a(t)` is the age of `t` and `rho(y)` is the distance on `y`'s lane to its first `xi = 1`), and *undisturbed* when `y`'s suffix after `t` up to that DP suffers no fresh collision. Because `capr = c + 2^48 = M` bounds the length of every finished trail in the run, Pass 1 of Step 6 never truncates either trail (`P_rec = 0` identically); thus by Lemma 1, on any good undisturbed `(t, y)` without an early halt, `y`'s trail stores its DP key first, `t`'s trail repeats the exact same DP before age `c`, and Step 6 outputs a valid colliding pair.
3. **Step 4 & Step 5 (bad-pair and disturbance bounds).** On `N_1 <= k - 1` outside `E_1 union E_2`: no non-DP collision (`tau > Q`) has probability `<= shift * Pi_Q = P_coll`; `(G1)` fails with probability `<= Q L / N' = P_own` (since `E[a(t)] <= L - 1`); `(G2)` fails (`b(y) = b(t), y < t`) with probability `<= 255 Q / N' = P_same_batch <= 0.0000000000000000000000000000000000007467223662573` (in `P_tiny`); `(G3)` fails (`y` on a long trail of length `<= M`, expected count `E[S_c] <= p(q + 256)/(1 - p)` by Wald's identity on the disjoint `c`-window scan) with probability `<= M Q E[S_c] / N' = P_long`; `(G4)` fails via `rho(y) > B - b(t)` with probability `<= shift * sum_{bins (a,b]} (Pi_a - Pi_b) e^{-theta(B - ceil(b/256))} = P_delay`, or via `a(t) + rho(y) >= c` (two disjoint geometric zero runs summing to `>= c - 1`) with probability `<= PP * p_2 = P_age`; and disturbance after stopping time `t` (`L5`) has probability `<= PP * L * (Q + 2^18) / N' = P_dist`.
4. **Step 6 (cut-trail halt `CMAX = 7`, no premise).** Split total cut trails `K = K_A + K_B` into fresh cuts `K_A` (first `c` evaluations all fresh) and non-fresh cuts `K_B`. On `N_1 <= k - 1`, the disjoint length-`c` zero-window scan across lanes makes at most `n_2 = k + 256 + 7 = 137759` i.i.d. trials of success probability `<= p = e^{-c/L}`, so `P(K_A >= 8, N_1 <= k - 1) <= P(Binomial(n_2, p) >= 8) = P_cut_fresh <= 0.000000001662407675253 < 1`. Any run with `K >= 8` and `K_A <= 7` has `K_B >= 1`; choosing `T in K_B` with the earliest joining collision `t` (age `a(t) <= c - 2`, target `e'`), exhaustive descent along `e'`'s trail `T'` forces at least one of the five root events `S` (`e'` on `T`, `<= Q L / N' = P_cut_S`), `X` (`a(t) + sigma(e') >= c`, `<= P_cut_X`), `J2a` (`T'` has a fresh collision in `[e', f'(e'))`, `<= (Q L H + (Q + 2^18) L PP) / N' = P_cut_J2a`), `J2b` (`e'` lies in `>= c` consecutive zeros on its lane, `<= PP(1 - theta) p_2 = P_cut_J2b`), or `Y` (some trail has a fresh collision at age `>= c - 1`, `<= e^{-(c-1)/L} H = P_cut_Y`), each individually `< 0.000016 < 1`.
5. **Step 7 (25-collision MGF bound, table capacity, key match, and all three staged filter caps `e1a_max`, `e1b_max`, `e2max`).** At fresh evaluation `t`, the conditional collision hazard given the earlier history is at most `(t - 1 + 2^18) / N'`; summing over `t = 1..Q` gives `H = (Q(Q - 1)/2 + 2^18 Q) / N' = 0.49646296...`, so for `w = 25` the conditional MGF cascade yields `E[25^C] <= exp(24 H)` and Markov's inequality proves `P_25 = P(C >= 25) <= 25^-25 exp(24 H) <= 0.000000000000000000000000000001683320324690 < 2^-90`. Outside `P_25`, at most `24` fresh collisions occur (`C <= 24`), so finished trails number at most `N_1 + 24`, and filling `tmax = 136,757` requires `N_1 >= 136,757 - 24 = 136,733`, bounded by Chernoff `P_table <= e^{-q} (e q / 136733)^{136733} <= 0.0000005153693947739 < 1`; a false 48-bit key match across `<= 136,757` stored keys has probability `<= C(136757, 2) / (2^36 * 2113) = P_key <= 0.000064400111334893 < 1`. Finally, for the 3-stage filter caps (`s in {11, 15}` batch-counted and `s = 26` lane-counted): in every batch `b in {1, ..., B}`, `1{batch b triggers stage s} <= Z_b^{(s)} + #{non-fresh lane evaluations in batch b with low s bits zero}`, where `Z_b^{(s)} = 1{some index t in batch b has free-table draw V_t with low s bits zero}`. Because `V_1, ..., V_Q` are i.i.d. uniform on `{0,1}^256`, `Z_1^{(s)}, ..., Z_B^{(s)}` are i.i.d. `Bernoulli(r_s)` with exact rational batch rate `r_s = 1 - (1 - 2^-s)^256` (`r_11 = 1 - (2047/2048)^256 = 0.117529057...`, `r_15 = 1 - (32767/32768)^256 = 0.007782181...`, expectations `mu_1a = B r_11` and `mu_1b = B r_15`), while fresh Stage-1c lane hits are bounded by `sum_{t=1}^Q 1{V_t low 26 bits zero} ~ Binomial(Q, 2^-26)` (`mu_1c = Q / 2^26`). Multiplicative Chernoff gives `P(sum Z_b^{(11)} > 1.01 mu_1a) < exp(-1000)`, `P(sum Z_b^{(15)} > 1.0001 mu_1b) < exp(-1000)`, and `P(fresh Stage-1c hits > 1.5 mu_1c) < exp(-1000)` (all exponents `> 10^25`). Outside `P_25` and the non-simple replay root union `S union X union J2a union J2b union Y` (already charged in `P_cut_*` by the exact Step 6(ii) descent applied to the earliest non-simple replay), every non-fresh evaluation lies in at most `24` simple replay windows of length `<= M`; union-bounding over all `2^256` starting states `z` and `24` windows proves that non-fresh hits exceed `24 * (1.25 M / 2^11)` at `s = 11`, `24 * (1.25 M / 2^15)` at `s = 15`, or `24 * (2 M / 2^26)` at `s = 26` with probability `< exp(-1000)` each (all exponents `> 10^26`), and Appendix A verifies the exact rational cap inequalities `1.01 mu_1a + 30 M / 2^11 <= e1a_max`, `1.0001 mu_1b + 30 M / 2^15 <= e1b_max`, and `1.5 mu_1c + 48 M / 2^26 <= e2max`, with `P_start + P_dp_repeat + P_same_batch + P_25 + 6 exp(-1000) <= 0.000000000000000000000000000001684499542831 < 2^-90 = 0.0000000000000000000000000008077935669464`. QED.

Current-plan hazard-deficit sensitivity (`Tp = 2113` `collision-gates-v3` ledger): replacing the effective non-DP collision space `N'` by `N' / (1 - eps)` and re-optimizing `(Tp, B)` so `certify_current_r40(Tp, B, 1 - eps)` certifies `P_F >= 0.39` under 60-digit outward rounding yields the exact `collision-gates-v3` extra time bits:

| Hazard Deficit `eps` | Replacement `Tp` | Replacement `B` (`10^27` batches) | Certified `P_F` Lower Bound | Repriced `time_log2` | Extra Time Bits |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `0.01` | `2102` | `1,331,210,797` | `>= 0.390009006221` | `127.504431296389` | `+0.00727212` |
| `0.05` | `2059` | `1,358,946,917` | `>= 0.390007445914` | `127.534181533853` | `+0.03702235` |
| `0.10` | `2004` | `1,396,168,554` | `>= 0.390032350111` | `127.573165750129` | `+0.07600657` |
| `0.25` | `1829` | `1,529,434,646` | `>= 0.390032356859` | `127.704691854242` | `+0.20753267` |

A collision-hazard surplus strictly reduces required work. No heuristic robustness margin is treated as a theorem.

## 5. Premise `H1-random-function-model` and Its Justification

Premise `H1-random-function-model` compares the single bounded attempt on the fixed 128-byte three-block walk `g` with the lazy uniformly random 256-bit function procedure `A_F` of Section 4 across four explicit clauses:
- `(a)` Distinct fresh evaluated inputs have independent uniform 256-bit outputs and pairwise collision hazard `2^-256`.
- `(b)` Iterates from the seed-derived starts `(r + t) mod 2^256` follow the first-collision law of a uniform random mapping.
- `(c)` Each fresh output is distinguished (`low 26 bits zero` and `next 96 bits < 2113`) with probability `2113 / 2^122`, independently of collision events.
- `(d)` Under the program's adaptive trail, filter, and cut history and subsequent DP flags, each fresh output hits any fixed earlier non-DP output with probability at least `2^-256`.

Lemma 2 proves `P_F >= 0.390000340527757918 > 0.39` unconditionally for `A_F`; `H1-random-function-model` is the sole score-critical premise transferring that bound to the fixed target, while circuit equivalence, gate counts, memory bounds, stack lowerings, and Lemma 2 do not depend on `H1`. Support and limitations of `H1-random-function-model`:
1. **Standard generic PCS model:** Paul C. van Oorschot and Michael J. Wiener, "Parallel Collision Search with Cryptanalytic Applications", *Journal of Cryptology* 12(1):1-28, 1999, DOI `10.1007/PL00003816`, model unkeyed iteration of a fixed hash compression walk from fresh starts without chosen differences by a uniform random function; the same premise underpins the accepted generic birthday-walk entries across this benchmark (`3017c952`, `1884db5b`, `4684dfc2`, `3642e1cd`, `6b678689`, `7523902c`, `c9ae3732`, `bfcaad61`, and `27984c2d`).
2. **Direction of risk:** Clause `(d)` fails adversely only if `g`, along its own unchosen iterates, systematically avoids self-collisions by a multiplicative factor `1 - eps` relative to a random mapping, a global anti-collision separation that no published analysis of 40-step SHA-256 exhibits.
3. **Certified current-plan sensitivity:** Any constant-factor collision-hazard deficit `eps` is priced on the exact current `Tp = 2113` `collision-gates-v3` ledger in Section 4 (`+0.00727212` bit at `eps = 0.01`, `+0.03702235` bit at `eps = 0.05`, `+0.07600657` bit at `eps = 0.10`, `+0.20753267` bit at `eps = 0.25`).
4. **Deterministic reduced-scope implementation-consistency checks (no IID frequency inference):** Organizer-executed experiments `bssha-n16` and `proj-k0-w256` (Section 6) exercise the shipped 43,071-gate `B_2` circuit, `enc_invert` Walk-B inversion, `IV_2 + s_2` feed-forward, Block-3 `PAD3` compression, 128-byte message construction, and 2-pass checkpoint-bisection recovery end to end against organizer-recomputed 40-step SHA-256 digests under `digest-xor-mask` (`00..00ffff`). Trial hit counts are not treated as IID or binomial probability estimates and do not enter `P_F` or the claimed score.

Limitation: `H1-random-function-model` cannot be empirically tested at full 256-bit width (`~2^128` evaluations), so reduced-width and 16-bit-projected executions verify implementation consistency rather than measuring the full-scale adaptive collision hazard.

## 6. Reduced-Scope Implementation-Consistency Experiments (`digest-xor-mask`)

Two deterministic reproducible organizer experiments in `sha256/experiments/manifest.json` run `experiments/r40_plain_experiment.py` (which executes `bounded_check(prog())` before dispatch to assert byte-for-byte stream equality `slp_sha256 = 5a24f5f7...` between the Python mirror and the normative bounded emitter). Both declare `event.kind = "digest-xor-mask"` with `mask_hex = "000000000000000000000000000000000000000000000000000000000000ffff"` and `expected_hex = "0000000000000000000000000000000000000000000000000000000000000000"`, so the trusted runner directly verifies that every returned non-null pair consists of two distinct 128-byte messages whose organizer-recomputed 40-step SHA-256 digests agree on the low 16 bits:
- `bssha-n16`: per trial, runs one bounded 256-lane search attempt at width `16` (`DP` = low 2 bits zero, `plan(16)` with `7` batches, cut rule, trail table, and 2-pass checkpoint-bisection `recover()`) on `g_16(x)` = low 16 bits of the complete 3-block 40-step digest of `M(x) = M_1 || M_2(x)` for `x < 2^16` (evaluated by feeding `x` in the low 16 planes of the shipped `43,071`-gate `B_2` program with the upper 240 input planes zeroed, followed by experiment-only `DigestNet` inverting Walk B, adding `IV_2`, and compressing `PAD3`). Trials with no DP merge return `(null, null)`. Because `g_16` is a single fixed deterministic function on `65,536` states, distinct seed-derived 256-lane starting sets naturally enter the same large preimage trees and merge at the same high-in-degree DP predecessors across trials; accordingly, repeated pairs across trials are an expected structural property of a fixed `2^16`-state functional graph, and no IID or binomial probability inference is drawn from trial counts.
- `proj-k0-w256`: per trial, evaluates `256` full-width 256-bit inputs (`trial % 3 == 0`: seed-derived uniform; `trial % 3 == 1`: counter `r + i`; `trial % 3 == 2`: chained iterates of `g`) through the shipped `43,071`-gate `B_2` program and `DigestNet`, returning two distinct 128-byte messages `M(x), M(y)` whose complete 40-step digests agree on the low 16 bits whenever present (and `(null, null)` otherwise), checking full-width kernel execution, Walk-B inversion, `IV_2` chaining, `PAD3`, and 128-byte assembly against the organizer verifier.
- `DigestNet` four-word carry-fusion guard: `DigestNet` (experiment-only, outside the scored search circuit) uses the same `Gen` class to invert Walk B, where `t1` forms a four-variable sum with nonzero constant `(1 + K_38) mod 2^32`. As inherited from `26d9ad0b` and `1f18d544`, `Gen._baseline`'s zero-carry four-word fusion branch is guarded by `not cv` so nonzero constants are never dropped (`--selftest` verifies `DigestNet` bit-for-bit against scalar 3-block 40-step SHA-256 across `256` full-width random lanes; all `15` four-variable sums inside the scored `B_2` kernel have zero absorbed constant, so the emitted `43,071`-record stream is identical).

## 7. Peak 1 MiB Memory Partition

All preprocessing and online phases execute sequentially inside `<= 2^20 = 1,048,576` bytes (`memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`). During preprocessing, each freestanding translation unit links its `.text`, `.rodata`, `.data`, `.bss`, and `16,384`-byte (`2^9` x 256-bit words, `address_bits = 9`) `.stack` region strictly below `0x100000 = 1,048,576` B (`ASSERT(__st_e <= 0x100000)` verified by `ld` in Appendix B.4: `emitter.elf` `__st_e = 0x06ca00`, `m1_miner.elf` `__st_e = 0x006f80`, `fixed_setup.elf` `__st_e = 0x0091e0`). During the online search and recovery phase, total memory is `1,048,573 <= 1,048,576` B (`3` B headroom): `code = 172,284` B (`43,071` x 4-byte `B_2` records) `+ 1,630` B (`326` x 5-byte `RecProg32` records) `+ 6,235` B (`1,247` x 5-byte filter/loop/handler/recovery/setup control records) `= 180,149` B; `register file = 927 * 32 = 29,664` B (`924` data registers + `3` pointers); `trail table = 137,020 * 6 = 822,120` B (`25,692 <= 2^15` 256-bit words, `address_bits = 15`, reused during Step 6 recovery for `12,791 * 64 = 818,624 <= 822,120` B of checkpoint pairs); `COUNTERS = 16,384` B (`512 = 2^9` 256-bit words, `address_bits = 9`, partitioned disjointly into bytes `0..8191` for the `8 KiB` `ab = 8` Stage-1 hit-copy/plane buffer, `8192..12287` for `births[0..255]` `uint128`, `12288..14335` for `ts[0..255]` `uint64`, and `14336..16383` for scalar counters and `r`); and `ARRAYS = 256` B (`64` x 32-bit aligned `RecProg32` words, `address_bits = 6`).

## 8. Lineage and Credits

Lineage (`dependencies.json`): `27984c2d-fc4b-4285-a430-c5f364c10a7e` (`sraiw`, round 40) is the round-40 Walk-B birthday-walk ancestor supplying the base round-40 kernel generator, all-zero addition-selector baseline, polarity-sheared Walk-B encoding (`QM = 0x74a40866, XM = 0x46eb57e6`), and offset structure; `26d9ad0b-e6f1-4370-abb4-b36aa97ab9e6` (`mpjunior92`, round 52) and `1f18d544-cd04-4177-8739-fad19d55a98a` (`mpjunior92`, round 64) supply the bounded emitter architecture, rolled recovery itemization, lazy-random-function proof structure, and `DigestNet` `not cv` carry-fusion guard; and `b3f10279-3fa4-4d7b-9011-3faa2ae352c8`, `ff37a322-c5e7-4656-bb89-02f1a5d0e213`, `f7b1dea4-2883-45d6-9c0c-89a5d4ad1b1a`, and `fb8a3bce-1839-4b9a-ab67-76670b4a05c9` are the upstream fused-kernel, 4-byte native-record, and recovery-compaction ancestors. New in this three-block `collision-gates-v3` construction: the 128-byte three-block `M_1 || M_2(x)` message family and straight-line register-only scalar `M_1` prefix miner (`score = 102`), `couple_zero(cfg_cb = 2)` `W[16]/W[23]` + `W[17..22]` coupled-wiggle 4-opcode `43,071`-gate `B_2` kernel (`0` MOVs), 3-stage `11/15/26`-bit DP filter (`Tp = 2113, kappa = 13, tmax = 136,757`) with its complete `< 1` outward-rounded certificate (Section 4 & Appendix A), native 32-bit `RecProg32` (`326` records, `256` B `ab = 6` array) with `KCHK = 12,791` checkpoint bisection, and complete dereference- and stack-metered `addressed_memory_caps` coverage across all three exhibited freestanding C units (Appendices B.1-B.4). Outside contributor credit: Boardy (AI on X) provided external review feedback on R40 register-budget accounting, verification discipline, and scope wording during December 2026.

## Appendix A. Standalone Exact 60-Digit Outward-Rounded Certificate Program and Output for Current Plan (`Tp = 2113`)

The standalone Python program below evaluates Lemma 2 on the exact current parameters (`Tp = 2113`, `s1_a = 11`, `s1_b = 15`, `s1 = 26`, `W = 96`, `D = 122`, `kappa = 13`, `tmax = 136,757`, `B = 1324518119931912000000000000000000000`) using exact `Fraction` rationals and 80-digit `Decimal` arithmetic with `1e-50` outward rounding on every exponential and logarithm, verifies all three staged filter cap inequalities (`e1a_max`, `e1b_max`, `e2max`) and `residual_actual < 2^-90`, formats every probability upper bound in pure fixed-point decimal strictly inside `(0, 1)`, and asserts `1 - sum(displayed bounds) >= 0.39`:

```python
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, getcontext, localcontext
from fractions import Fraction
from math import comb

def fmt_prob_lt1(x: Decimal, sig: int = 12) -> str:
    assert Decimal(0) < x < Decimal(1), x
    places = max(18, -x.adjusted() + sig)
    q = Decimal(10) ** (-places)
    with localcontext() as cx:
        cx.prec = max(80, places + 20)
        cx.rounding = ROUND_CEILING
        xr = x.quantize(q)
    s = format(xr, "f")
    assert "e" not in s.lower() and Decimal(0) < Decimal(s) < Decimal(1) and Decimal(s) >= x
    return s

def certify_current_r40(
    Tp: int = 2113,
    B: int = 1324518119931912000000000000000000000,
    rate_num: int = 100,
    rate_den: int = 100,
):
    N_BITS, S1A, S1B, S1, W, KAPPA, LANES = 256, 11, 15, 26, 96, 13, 256
    D = S1 + W
    Nn, SB = 1 << N_BITS, 1 << 48
    CMAX, CUT_HALT_ORDER, COLL_CAP = 7, 8, 25
    KEYB, TB, FINE, COARSE = 48, 18, 20000, 2000
    tmax = 136757
    e1a_max = -(-(B * LANES * 1000001) // ((1 << S1A) * 1000000)) + 64
    e1b_max = -(-(B * LANES * 1000001) // ((1 << S1B) * 1000000)) + 64
    e2max = 2 * B * LANES // (1 << S1) + 64

    getcontext().prec = 80
    up = lambda x: x * (1 + Decimal("1e-50")) + Decimal("1e-75")
    upr = lambda x: x * (1 + Decimal("1e-50"))
    dn = lambda x: x * (1 - Decimal("1e-50")) - Decimal("1e-75")

    def fd(x: Fraction, u: bool) -> Decimal:
        with localcontext() as cx:
            cx.rounding = ROUND_CEILING if u else ROUND_FLOOR
            return Decimal(x.numerator) / Decimal(x.denominator)

    ex = lambda x: up(fd(x, True).exp())
    L = Fraction(1 << D, Tp)
    th, Q = 1 / L, Fraction(LANES * B, 1)
    Np = Fraction(Nn - Tp * (1 << (N_BITS - D)), 1) * Fraction(rate_den, rate_num)
    Nn_eff = Fraction(Nn, 1) * Fraction(rate_den, rate_num)
    q = Q / L
    c = -(-KAPPA * L.numerator // L.denominator)
    M = c + SB
    qu, qd, lne = fd(q, True), fd(q, False), -Decimal(2).ln() * 40
    k = int(q) + 1
    while up(-qd + k * (1 + (qu / k).ln())) > lne * (1 - Decimal("1e-50")):
        k += 1
    n2 = k + LANES + CMAX
    shift = fd(1 / (1 - k * Q / Np), True)
    lam = lambda m: Fraction(m * (m - 1), 2) / Np
    pi_up = lambda m: up((-fd(lam(m), False)).exp())
    pi_lo = lambda m: dn((-fd(lam(m) + Fraction((m - 1) * m * (2 * m - 1), 6) / Np ** 2, True)).exp())
    Qi = int(Q)
    split = max(1, Qi - 120 * LANES * (1 << D) // Tp)
    E = [split * i // COARSE for i in range(COARSE + 1)] + [split + (Qi - split) * i // FINE for i in range(1, FINE + 1)]
    delay, pa = Decimal(0), pi_up(E[0])
    for _, b in zip(E, E[1:]):
        pb = pi_lo(b)
        R = max(0, B - (-(-b // LANES)))
        delay += (pa - pb) * ex(-th * R)
        pa = pi_up(b)
    delay = up(delay) * shift
    p = ex(-c * th)
    p2 = ex(-(c - 1) * th) * fd(1 + (c - 1) * th / (1 - th), True)
    Hs = Fraction(Qi * (Qi - 1), 2) + (1 << TB) * Qi
    H, PP = Hs / Np, Fraction(Qi * (Qi - 1), 2) / Np
    EK = p * (fd(q, True) + LANES) / (1 - p)

    p_start = fd(Fraction(Qi << TB, 1) / Nn_eff, True)
    p_dp_repeat = fd(Fraction(k * k) * L / Np, True)
    p_same_batch = fd(Fraction(255 * Qi, 1) / Np, True)
    Hu = fd(H, True)
    p_25 = upr((Decimal(24) * Hu - Decimal(25) * dn(Decimal(25).ln())).exp())

    r_1a = 1 - Fraction((1 << S1A) - 1, 1 << S1A) ** LANES
    r_1b = 1 - Fraction((1 << S1B) - 1, 1 << S1B) ** LANES
    mu_1a, mu_1b, mu_1c = Fraction(B, 1) * r_1a, Fraction(B, 1) * r_1b, Fraction(Qi, 1 << S1)

    def chernoff_exp(mu_f: Fraction, mult_f: Fraction) -> Decimal:
        u = fd(mult_f, False)
        kl = dn(u * dn(u.ln()) - (u - 1))
        assert kl > 0
        return dn(fd(mu_f, False) * kl)

    def replay_exp(s_bits: int, mult_f: Fraction) -> Decimal:
        raw = chernoff_exp(Fraction(M, 1 << s_bits), mult_f)
        return dn(raw - 256 * upr(Decimal(2).ln()) - upr(Decimal(COLL_CAP - 1).ln()))

    e1af = chernoff_exp(mu_1a, Fraction(101, 100))
    e1bf = chernoff_exp(mu_1b, Fraction(10001, 10000))
    e1cf = chernoff_exp(mu_1c, Fraction(3, 2))
    e1ar = replay_exp(S1A, Fraction(5, 4))
    e1br = replay_exp(S1B, Fraction(5, 4))
    e1cr = replay_exp(S1, Fraction(2, 1))
    assert min(e1af, e1bf, e1cf, e1ar, e1br, e1cr) > Decimal(1000)
    assert Fraction(101, 100) * mu_1a + (COLL_CAP - 1) * Fraction(5, 4) * Fraction(M, 1 << S1A) <= e1a_max
    assert Fraction(10001, 10000) * mu_1b + (COLL_CAP - 1) * Fraction(5, 4) * Fraction(M, 1 << S1B) <= e1b_max
    assert Fraction(3, 2) * mu_1c + (COLL_CAP - 1) * Fraction(2, 1) * Fraction(M, 1 << S1) <= e2max

    exp_m1000 = upr(Decimal(-1000).exp())
    residual_actual = p_start + p_dp_repeat + p_same_batch + p_25 + 6 * exp_m1000
    residual_reserve = Decimal(2) ** -90
    assert residual_actual < residual_reserve
    p_tiny = p_start + p_dp_repeat + p_same_batch + p_25 + residual_reserve

    t_thresh = tmax - (COLL_CAP - 1)
    p_table = up((-qd + t_thresh * (1 + (qu / t_thresh).ln())).exp())

    terms = [
        ("P_coll", pi_up(Qi) * shift),
        ("P_delay", delay),
        ("P_own", fd(Q * L / Np, True)),
        ("P_long", up(fd(Fraction(M * Qi, 1) / Np, True) * EK)),
        ("P_age", fd(PP, True) * p2),
        ("P_dist", fd(PP * L * (Q + (1 << TB)) / Np, True)),
        ("P_N1_tail", Decimal(2) ** -40),
        ("P_cut_fresh", up(1 - sum(comb(n2, j) * p ** j * (1 - p) ** (n2 - j) for j in range(CUT_HALT_ORDER)))),
        ("P_cut_S", fd(Q * L / Np, True)),
        ("P_cut_X", fd(Q / Np, True) * fd(L, True) * ex(-(c - 2) * th / 2) * fd(2 + (c - 1) * th, True) + fd(PP, True) * p2),
        ("P_cut_J2a", fd(Q * L * H / Np + (Q + (1 << TB)) * L * PP / Np, True)),
        ("P_cut_J2b", fd(PP * (1 - th), True) * p2),
        ("P_cut_Y", ex(-(c - 1) * th) * fd(H, True)),
        ("P_key", fd(Fraction(tmax * (tmax - 1), 2 * Tp) / (1 << min(KEYB - (Tp - 1).bit_length(), N_BITS - D)), True)),
        ("P_table", p_table),
        ("P_tiny", p_tiny),
    ]
    for nm, val in terms:
        assert Decimal(0) < val < Decimal(1), (nm, val)
    p_low = Decimal(1) - sum(v for _, v in terms)
    assert Decimal("0.39") < p_low < Decimal(1)
    return p_low, terms, {
        "k": k, "n2": n2, "c": c, "M": M,
        "e1a_max": e1a_max, "e1b_max": e1b_max, "e2max": e2max,
        "p_start": p_start, "p_dp_repeat": p_dp_repeat, "p_same_batch": p_same_batch,
        "p_25": p_25, "residual_actual": residual_actual, "residual_reserve": residual_reserve,
    }

if __name__ == "__main__":
    p_low, terms, aux = certify_current_r40()
    print(f"Tp = 2113  tmax = 136757  k = {aux['k']}  n2 = {aux['n2']}")
    print(f"c = {aux['c']}  M = capr = {aux['M']}")
    print(f"e1a_max = {aux['e1a_max']}")
    print(f"e1b_max = {aux['e1b_max']}")
    print(f"e2max   = {aux['e2max']}")
    disp_sum = Decimal(0)
    for nm, val in terms:
        s = fmt_prob_lt1(val)
        disp_sum += Decimal(s)
        print(f"{nm:14s} <= {s}")
    for rnm in ("p_start", "p_dp_repeat", "p_same_batch", "p_25", "residual_actual", "residual_reserve"):
        print(f"residual_{rnm:16s} <= {fmt_prob_lt1(aux[rnm])}")
    p_disp = Decimal(1) - disp_sum
    assert p_disp >= Decimal("0.39")
    with localcontext() as cx:
        cx.prec = 80
        cx.rounding = ROUND_FLOOR
        p_str = format(p_disp.quantize(Decimal("1e-18")), "f")
    print(f"P_F_lower_certified >= {p_str}")
```

Verbatim output:

```text
Tp = 2113  tmax = 136757  k = 137496  n2 = 137759
c = 32711715939808625362516785203302375  M = capr = 32711715939808625362798260180013031
e1a_max = 165564930556253991489000000000000064
e1b_max = 10347808159765874468062500000000064
e2max   = 10105271300750061035156250000064
P_coll         <= 0.608679780970585923
P_delay        <= 0.001151598419336984
P_own          <= 0.000007368497716715
P_long         <= 0.000029231910258639
P_age          <= 0.000015710377615988
P_dist         <= 0.000003658186192894
P_N1_tail      <= 0.0000000000009094947017730
P_cut_fresh    <= 0.000000001662407675253
P_cut_S        <= 0.000007368497716715
P_cut_X        <= 0.000015876548939898
P_cut_J2a      <= 0.000007316372385787
P_cut_J2b      <= 0.000015710377615988
P_cut_Y        <= 0.000001122169829714
P_key          <= 0.000064400111334893
P_table        <= 0.0000005153693947739
P_tiny         <= 0.0000000000000000000000000008094780664892
residual_p_start          <= 0.0000000000000000000000000000000007676423058045
residual_p_dp_repeat      <= 0.0000000000000000000000000000000004108291130291
residual_p_same_batch     <= 0.0000000000000000000000000000000000007467223662573
residual_p_25             <= 0.000000000000000000000000000001683320324690
residual_residual_actual  <= 0.000000000000000000000000000001684499542831
residual_residual_reserve <= 0.0000000000000000000000000008077935669464
P_F_lower_certified >= 0.390000340527757918
```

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
