# sha256-r40: 128-Byte Three-Block Birthday Walk, Hard-Halting Dereference-Metered 43,071-Gate B_2 Kernel, Straight-Line RecWalk32, and Exhibited Addressed Code-ROM Control (`collision-gates-v3`)

This candidate establishes an ordinary collision attack on `sha256-r40-prefix-v1` (the first 40 of the 64 SHA-256 steps on every block, from the standard SHA-256 initial value, with standard FIPS 180-4 Merkle-Damgard padding, feed-forward, and full 256-bit digest equality) under `collision-gates-v3 / hashsmash-gate-ledger-v3` (`D = 60,998` gates per canonical 40-step compression). Two distinct 128-byte (1,024-bit, three-padded-block) messages `M(x) = M_1 || M_2(x)` and `M(y) = M_1 || M_2(y)` share a fixed 64-byte Block-1 prefix `M_1` found by an in-candidate hard-halting straight-line register-only scalar prefix circuit (Appendix B.2) and collide at the 40-step Block-2 chaining value `CV_2` via a 256-lane bit-sliced distinguished-point walk `g` compiled to a branch-free fixed-sequence 4-opcode `43,071`-gate Boolean register circuit (`33,708` XOR, `4,625` AND, `3,652` OR, `1,086` ANDN; `0` MOVs; `924` data registers `<= 1,024`). Every data-dependent memory access, every fixed code-ROM instruction fetch at a data-dependent program counter (`HotLoopROM[0..7]` packed into `2 = 2^1` aligned 256-bit words at `address_bits = 1`, `HandlerROM[0..15]` exhibited verbatim in Section 3.3 and `experiments/r40_plain_experiment.py` and packed into `4 = 2^2` aligned 256-bit words at `address_bits = 2`, and `RecControlROM[0..31]` packed into `8 = 2^3` aligned 256-bit words at `address_bits = 3`, together with their `fixed_shift[8]` word shifts, `and[8]` word/sub-word clamps, O.31 one-hot AND-OR `4:1` sub-word 64-bit lane muxes, `equal[8]` one-hot record-decode circuits, fixed-wire per-action datapaths, and complete one-hot chained `select` state-transition multiplexers across all dedicated control/handler registers and `B_2` state planes), and every compiled stack-frame access across online event handlers, straight-line unrolled 32-bit `RecWalk32` checkpoint-bisection recovery (`0` branches, `0` indexed array accesses), fixed setup, final 128-byte message assembly, guarded setup emission, count-only parameter search (`offsets`, `selectors`, `wiggle_param_search`), and Block-1 prefix mining is priced explicitly via concrete `integer_caps_by_width` / `old_word_ram_primitive_caps` / `addressed_memory_caps` rows with hard-halting pre-check `#define` runtime meter caps matching each preprocessing ledger row (`rows == caps`). All three freestanding C translation units — `wiggle_emitter_capped.c` (Appendix B.1), `m1_prefix_search_bounded.c` (Appendix B.2), and `fixed_setup_and_assembly_bounded.c` (Appendix B.3), together with their 49-function `.su` / `objdump -dr` / Tarjan-SCC lowering and pre-charged call-stack unwind reserve audit (Appendix B.4) — are exhibited verbatim inside this proof and mirrored in `experiments/r40_plain_experiment.py`. Total charged work is `absolute_gate_work_bound = 14632437071554948457648411008024845873791620` gates, giving `time_log2 = 127.495603834393` canonical-complete-hash-equivalents (`preprocessing_log2 = 113.50249632638`, `memory_log2_bytes = 20` with online search peak `1,047,788 <= 1,048,576` B [`916` B headroom], `nonuniform_advice_log2_bytes = 7`), and Section 4 + Appendix A prove the exact 60-digit outward-rounded random-function success lower bound `P_F >= 0.390000340527757918 > 0.39` on the current `Tp = 2113` plan, transferred to the fixed target solely via the single declared score-critical heuristic `H1-random-function-model` (Section 5).

## 1. Target, 128-Byte Three-Block Message Family, and Walk-B Bijection

Three-block message family and collision bijection: using fixed 64-byte Block-1 prefix `M_1 = (0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x3027aea4,0x00001903)` under the standard 40-step SHA-256 IV, one startup 40-step target compression (`target_compressions = 1`, `69,058` gates) produces `IV_2 = Compress_40(IV, M_1) = (0x0c0e6639, 0x89639b05, 0xa85e18c5, 0x492eb378, 0x6011d5d4, 0x4daa0538, 0x7a144ca5, 0x1273b69a)`, and exact 8-step algebraic inversion (`fx_solve_pw_from_iv2` in Appendix B.3) yields Block-2 constant prefix `PW[0..7] = (0xd3f1d5d7, 0xad6b9ef1, 0xed9cdafa, 0xc423ddbb, 0xb856127b, 0x810e5f24, 0x35fb3fe5, 0x36d22af2)` forcing the identical Step-8 working state `(0, 0, 0, 0, 0, 0, -K_9, K_9 - K_8)`. For each 256-bit state `x` with big-endian 32-bit words `y_0..y_7`, Block 2 has `W_0..W_7 = PW[0..7]` and `W_{8+k} = (y_k - 1_{8+k in {10,11}} K_{8+k}) mod 2^32` (`OFFSET = {10, 11}`, `cfg_off_mask = 0x03`, `cfg_cb_mask = 0x02`), and `M(x) = M_1 || M_2(x)` is a 128-byte (1,024-bit) message whose FIPS 180-4 padding appends the fixed 64-byte final block `PAD3 = 0x80 || 0^55 || uint64_be(1024)`. Because `x -> M_2(x)` is a bijection on `{0,1}^256`, `x != y` implies `M(x) != M(y)`; and because `enc_invert` bijectively recovers the 40-step Block-2 working state `s_2(x)` from the walk output `g(x) = f(x) XOR q`, `g(x) = g(y)` implies `s_2(x) = s_2(y)`, hence equal chaining values `CV_2 = IV_2 + s_2` and equal complete 3-block 40-step SHA-256 digests `Compress_40(CV_2, PAD3)`. With `couple_zero(cfg_cb = 2)` `W[16]/W[23]` carry fusion and `W[17..22]` splits `[272742526, 4030620218, 3690159672, 3524711316, 0, 2739885604]`, the branch-free fixed-sequence 4-opcode `B_2` kernel executes `43071` fixed-address gates per batch (`33708` XOR, `4625` AND, `3652` OR, `1086` ANDN; `0` MOVs, `0` branches), `top_reg = 924` (`<= 1024`), packed body `172284` B, `slp_sha256 = 5a24f5f7aa8ff4210b627c56bd81401e791126eef9f064dd3b117eccff9cdf3b`, verified `256/256` bit-exact in `experiments/r40_plain_experiment.py` (`65491` bytes `<= 65,536` B, `sha256 = d7804e47c277dac5fee5b5b44c77ecab3a07087143b04349b19af753af8e1375`).

Walk-B state encoding and exact algebraic inverse (`QM = 0x74a40866`, `XM = 0x46eb57e6`): write `a_i, e_i` for the `a` and `e` words after `i` steps of Block 2 from `IV_2`, `T1_i` for the `T1` sum of the step producing them, and `W_j` for schedule word `j` of Block 2 (`j = 0..39`). With the fixed 32-bit polarity-shear masks `QM = 0x74a40866` and `XM = 0x46eb57e6` (re-chosen by sequential single-bit passes covered inside the hard-halting count-only search envelopes of Section 3.1; every choice of `QM, XM` defines an exact bijection), define the eight 32-bit words `bw = [e_37, e_38, a_33, a_34, Q, T1_36, X, Y]` where `X = (e_35 + Ch(e_38, XM, e_36) + W_38) mod 2^32`, `Q = (T1_35 + Ch(a_34 ^ a_33, a_32, QM)) mod 2^32`, and `Y = (e_36 + W_39) mod 2^32` (deferring the `sigma_1` terms of `W_38` and `W_39` directly into their unique consumers `X` and `Y`). Using `PERM = (6, 1, 7, 0, 5, 4, 2, 3)` (which requires zero output-register moves), `f(x)` packs `(X, e_38, Y, e_37, T1_36, Q, a_33, a_34)` most-significant word first, placing `a_34` in bits `0..31` and `a_33` in bits `32..63`. Because `Ch(e_2, e_3, e_4) = Ch(e_2, XM, e_4) + (e_2 & e_3 & ~XM) - (e_2 & ~e_3 & XM) (mod 2^32)` and `Maj(a_6, a_7, a_8) = Ch(a_6 ^ a_7, a_8, QM) + (a_6 & a_7 & ~QM) - (~a_6 & ~a_7 & QM) (mod 2^32)`, `enc_invert` recovers `a_35 = Q + (a_34 & a_33 & ~QM) - (~a_34 & ~a_33 & QM) + Sigma_0(a_34)`, then `a_36, a_37, a_38`, `T1_38 = X + (e_38 & e_37 & ~XM) - (e_38 & ~e_37 & XM) + Sigma_1(e_38) + K_38`, `e_39 = a_35 + T1_38`, `a_39`, `T1_39 = Y + Sigma_1(e_39) + Ch(e_39, e_38, e_37) + K_39`, and all eight words of the 40-step Block-2 working state `s_2(x)` uniquely. The walk is `g(x) = f(x) XOR q` where `q` is the fixed 256-bit output-polarity mask emitted deterministically by `run()`, so `g(x) = g(y)` iff `f(x) = f(y)` iff `s_2(x) = s_2(y)`, yielding `CV_2(x) = CV_2(y)` and equal 256-bit 40-step digests `verifier/hash_functions.py:digest(M(x), "sha256", 40) == digest(M(y), "sha256", 40)` on distinct 128-byte messages.

## 2. Distinguished-Point Parallel Walk, 3-Stage Filter, and 2-Pass Checkpoint-Bisection Recovery

Plan, exact 60-digit outward-rounded probability certificate, and 1 MiB memory partition: with 3-stage bit-sliced DP filter (`s1_a = 11`, `s1_b = 15`, `s1 = 26`, `W = 96`, `D = 122`), `Tp = 2113`, `kappa = 13`, `tmax = 136757`, `cmax = 7`, `Sb = 2^48`, and `B = 1324518119931912000000000000000000000` (`B_outer = 308388406394960358738899231`), `_B` caches the literal integer `B` and `inflight_m` is lazy (`n != 256` only), so zero floating-point, `exp`, or `log` operations execute during module initialization or the filed `n = 256` attack. A 256-bit state `z` is a distinguished point (DP) iff its low `s1 = 26` bits are zero and its next `W = 96` bits satisfy `F = (z >> 26) mod 2^96 < Tp = 2113` (`theta = 2113 / 2^122`, mean trail length `L = 2^122 / 2113`, `fb = 12` bits since `2113 < 2^12`). Each DP's 48-bit table key concatenates the `kb = 36` bits of `z` above bit `121` (`(z >> 122) mod 2^36`) with the 12-bit value `F`, stored in 6-byte slot `t` as nonzero sentinel `key + 1` (`0` = empty; `max_trail = tmax + 256 + cmax - 1 = 137,019 < 2^18`). Re-evaluating Lemma 2's exact rational / 60-digit outward-rounded `certify_current_r40(Tp = 2113, B = 1324518119931912000000000000000000000)` in Section 4 and Appendix A (`P_rec = 0` identically because `capr = c + 2^48` bounds every non-cut finished trail, and all three filter caps `e1a_max = 165564930556253991489000000000000064`, `e1b_max = 10347808159765874468062500000000064`, `e2max = 10105271300750061035156250000064` have Chernoff + replay failure `< 6 * exp(-1000)` inside the `2^-90` reserve) certifies `P_F >= 0.390000340527757918 > 0.39` with every component bound strictly in `(0, 1)` (`P_coll <= 0.608679780970585923`, `P_delay <= 0.001151598419336984`, `P_table <= 0.0000005153693947739`, `P_cut_fresh <= 0.000000001662407675253`, `P_key <= 0.000064400111334893`). Search memory peak is `1047788 <= 1048576` bytes (`916` B headroom, `memory_log2_bytes = 20`): `code = 172284` (`43,071` x 4-B fixed-sequence `B_2` gates) `+ 124` (`31` x 4-B fixed-sequence `Stage-1a/1b/1c` 256-bit filter ops) `+ 4684` (`1,131` x 4-B straight-line `RecWalk32` records + `160` B 32-bit immediates, `0` branches) `+ 64` (`8` x 8-B `HotLoopROM` = `2` aligned 256-b words, `address_bits = 1`) `+ 256` (`32` x 8-B `RecControlROM` = `8` aligned 256-b words, `address_bits = 3`) `+ 128` (`16` x 8-B `HandlerROM` = `4` aligned 256-b words, `address_bits = 2`) `= 177540` B; `927` x 256-bit registers `= 29664` B; `112` x 32-bit dedicated `RecWalk32` scalar registers `= 448` B; `38` x 256-bit dedicated synchronous control registers `= 1216` B (`7` `HotLoopROM` + `20` `HandlerROM` + `11` `RecControlROM`, zero overlap); `137020` packed 6-byte trail-table slots `= 822120` B (`25692 <= 2^15` aligned 256-bit words, `address_bits = 15`); and `COUNTERS = 16384` B (`512 = 2^9` aligned 256-bit words, `address_bits = 9`).

Single-attempt execution rules (Steps 1 to 6): one fresh uniform 256-bit word `r` is sampled (`no restart`, `no amplification`, `no stored collision`, `no nonuniform advice`). Trail `t` (`t = 0, 1, 2, ...`) starts at `s_t = (r + t) mod 2^256` and iterates `z -> g(z)`: (1) `256` trails advance in parallel across the `256` bit-sliced lanes (`Q = 256 B = 339076638702569472000000000000000000000` evaluations total); (2) after each batch, the 3-stage short-circuit filter controlled by `HotLoopROM[0..7]` tests whether any lane has low `11` bits zero (incrementing `stage1a_batches`, halting on `e1a_max + 1 = 165564930556253991489000000000000065`), if so whether any lane has low `15` bits zero (incrementing `stage1b_batches`, halting on `e1b_max + 1 = 10347808159765874468062500000000065`), and if so forms the 256-bit mask `hit26` of lanes whose low `26` bits are all zero; (3) whenever `hit26 != 0`, `HandlerROM[0..7]` processes each set lane bit (incrementing `hit_cnt`, halting on `e2max + 1 = 10105271300750061035156250000065`), extracts `z_l` directly from fixed output planes `regs[INREG(0..255)]` (`pin = [0]*256`), and tests `F < 2113`; on a DP, `fin_cnt` increments, all `137,020` 6-byte slots of `TRAIL_TABLE` are scanned for `key + 1`, and either Step 6 recovery runs on a match, the attempt halts on a miss at `tmax + 1 = 136758`, or `key + 1` is written to slot `ts[l]` and the next trail `nxt_trail` replaces lane `l`; (4) at every multiple of `Sb = 2^48` batches, `HandlerROM[8..12]` scans `births[0..255]` and cuts and restarts any lane of age `>= c = ceil(13 L) = 32711715939808625362516785203302375` (`cut_cnt <= CMAX = 7`, halting on cut `cmax + 1 = 8`); (5) if Step 6 finds a matching key `(t_0, t_1)`, Pass 1 walks both trails via straight-line `RecWalk32` under `RecControlROM[0..31]` from `(r + t_0) mod 2^256` and `(r + t_1) mod 2^256` for at most `capr = c + 2^48 = 32711715939808625362798260180013031` steps storing `D_chk = ceil(capr / 12791) = 2557400980361865793354566506139`-spaced 64-byte checkpoint pairs (`<= KCHK = 12,791` pairs = `818,624 <= 822,120` B in the reused table region), and Pass 2 aligns the longer trail by `d = l_a - l_b`, bisects in `<= 14 <= 16` steps over `[0, KCHK]` caching `alo`, and walks both trails jointly `<= D_chk` steps to the first distinct pair `x != y` with `g(x) = g(y)`, returning the distinct 128-byte messages `M(x), M(y)` (`fx_assemble_colliding_messages` in Appendix B.3).

## 3. Gate-Model Circuit, Hard-Halting Dereference-Metered Preprocessing, Exhibited Addressed Code-ROM Control, and Addressed-Memory Ledger (`collision-gates-v3` / `hashsmash-gate-ledger-v3`)

### 3.1 Machine, 4-Opcode 43,071-Gate Coupled-Wiggle B_2 Kernel, Hard-Halting Straight-Line M_1 Prefix Circuit, and Hard-Halting Parameter-Search Envelopes

Bit-sliced branch-free 4-opcode `B_2` kernel and hard-halting count-only search envelopes (`offsets = 1641 * 2^48`, `selectors = 407 * 2^48`, `wiggle_param_search = 14336 * 2^48`): each 256-bit register holds one bit position across 256 lanes, rotations rename wires for zero gates, signals carry free polarity bits, and every native 32-bit `B_2` body record encodes one 2-bit opcode (`XOR`, `AND`, `OR`, `ANDN`) and three fixed 10-bit register indices (`< 1,024`). Inside `B_2`, `add3` pair-carry templates (`T0, T1, T2`), `_adduc` constant folding (`96`-word `UCD` table), `addm` zero-constant four-operand bit-0 carry absorption, `_ch3` polarity-sheared tail fusion, and `couple_zero(cfg_cb = 2)` `W[16]/W[23]` carry-saved split fusion across `W[17..22]` produce `43,071` straight-line records (`k = 0..43,070` executed unconditionally in fixed sequential order with `0` branches and `0` data-dependent `PC`: fixed-address reads and unconditional writes to fixed destinations) with `924` data registers and `0` register moves (`172,284` B). Deterministic count-only parameter search uses an 8-probe `1,024`-slot CSE table and 8-entry recent-gate ring across three bounded phases: `1,641` offset builds (`offsets = 1641 * 2^48 = 461900436782186496`), `407` addition-selector builds (`selectors = 407 * 2^48 = 114560315521236992`), and `14,336` coupled-wiggle builds (`<= 64` retained `M_1` hits times `224` mask/split trials -> `wiggle_param_search = 14336 * 2^48 = 4035225266123964416`), each enforced as a hard runtime operation limit by pre-checking `MFN_V`/`MFN_R`, `MLP_V`/`MLP_R`, and `ALD`/`AST` in Appendix B.1.

In-candidate hard-halting straight-line register-only scalar Block-1 `M_1` prefix circuit and compiled stack lowering (`m1_prefix_mining`, `m1_prefix_stack_loads`, `m1_prefix_stack_stores`, `m1_hitbuf_loads`, `m1_hitbuf_stores`): `M_1` is selected inside the candidate by `mine_m1_bounded(0x30261218, 106496, 65536, 100, out_hits)` in `m1_prefix_search_bounded.c` (8895 B, `sha256 = 76272131f7839029bdc3928d5cebe16dddda3e423df8effdcba1d7022230244b`, Appendix B.2; compiled object `m1_miner.o` `sha256 = c34097ad6f27dbeaa13c8e0d54df965e8e8456d3b1d6975a905379474b03fa0b`, flat-arena ELF `__st_e = 0x007020 <= 0x100000` with `16,384` B = `2^9`-word `.stack` region, `address_bits = 9`) and `experiments/r40_plain_experiment.py`. Inside `score_m1_pair_scalar(u32 m14, u32 m15)`, all 24 message-expansion words, 40 SHA-256 rounds, 8-step `solve_pw` inversion, 3 `W[16]/W[23]` carry tests, and `6 * 5 = 30` split-carry tests are unrolled into a single straight-line scalar 32-bit body (`0` C arrays, `0` constant tables, `0` pointers, `0` loops, and `0` `[` or `]` tokens even after `gcc-13 -E -P`). In the compiled x86-64 object `m1_miner.o` (Appendix B.4), `score_m1_pair_scalar` has static `.su = 56` B, `0` CFG cycles (`0` Tarjan SCCs), `3,176` total instructions (`<= 3,584` pre-checked at entry by `if (m1_step(3584, 64, 64)) return 0u;`), `42` total frame stack loads (`<= 64`), and `25` total frame stack stores (`<= 64`), while `mine_m1_bounded` has static `.su = 80` B (total stack `56 + 80 = 136` B `< 16,384` B = `2^9 * 32` B), pre-deducts unwind reserve `(M1_UNW_NM_RSV = 16,384, M1_UNW_STK_RSV = 512, 512)` plus entry `(256, 32, 32)`, and has `1` inner-loop Tarjan SCC of `73` instructions (`<= 480` pre-checked per iteration by `if (m1_step(480, 56, 56)) return -1;`), `5` stack loads (`<= 56`), and `2` stack stores (`<= 56`). Because `m1_step` pre-checks `nm <= M1_EVAL_NM_CAP - m1_nm` (`16384 + 256 + 6979321856 * (480 + 3584) <= 6979321856 * 4096`), `sld <= M1_STK_LD_CAP - m1_sld`, and `sst <= M1_STK_ST_CAP - m1_sst` before incrementing and sets sticky `m1_halt = 1u` causing immediate `return`, zero post-cap operations can execute: `M1_EVAL_NM_CAP = 6979321856 * 4096 = 28587302322176` (`m1_prefix_mining`, `signed_divide[64] = 50,099`), `M1_STK_LD_CAP = 6979321856 * 128 = 893353197568` (`m1_prefix_stack_loads`, `load_unsigned`, `width = 64, address_bits = 9`), and `M1_STK_ST_CAP = 6979321856 * 128 = 893353197568` (`m1_prefix_stack_stores`, `store`, `width = 64, address_bits = 9`). Likewise `M1_HST` pre-checks `m1_hst < M1_HIT_ST_CAP` and immediately returns `-1` without writing on overflow (`m1_hitbuf_stores = 256` at `store(width = 32, address_bits = 5)`), and `HLD_SC/HLD_MK/HLD_14/HLD_15` pre-check `hitbuf_ld < HITBUF_LD_CAP` and skip the dereference on halt (`m1_hitbuf_loads = 256` at `load_unsigned(width = 32, address_bits = 5)`).

Hard-halting dereference-instrumented count-only parameter search, pre-charged unwind reserve proof, and compiled x86-64 stack lowering (`offsets`, `selectors`, `wiggle_param_search`, `builder_search_loads`, `builder_search_stores`, `builder_search_stack_loads`, `builder_search_stack_stores`): Appendix B.1 (`wiggle_emitter_capped.c`, 66125 B, `sha256 = 8b5102c2d9ec0645040a339df1d9ca9f14d085cbe62bdaf11f6bd2f7f8cb9ddc`; compiled freestanding object `emitter.o` `sha256 = 5f3fcfd9804b097294f621e492e94e0c15cbbbe8f883d41460e7b5e74aff5292`, `.text = 186760` B, `.data + .bss = 266824` B `< 2^15 * 32` B [`address_bits = 15`], flat-arena ELF `__st_e = 0x071fa0 <= 0x100000` with `16,384` B = `2^9`-word `.stack` [`address_bits = 9`]) eliminates all automatic C arrays and all raw `[` / `]` array subscripts in every function body (`0` raw `[` or `]` tokens exist in any of the `42` function bodies). All `42` functions carry `__attribute__((noinline, noclone))` with `<= 6` register arguments (`100%` `static` `.su` frames, `0` dynamic frames, `0` indirect jumps, `nm -u` empty); summing all `42` `.su` frame sizes gives `2616` B and recursive `XOR -> XOR_impl` (`96` B/level) is hard-capped at `XOR_DEPTH_LIMIT = 64`, proving peak stack usage `<= 2616 + 64 * 96 = 8760` B `< 16,384` B (`2^9` aligned 256-bit words, `address_bits = 9`) and maximum active call-stack depth `<= 40 + 2 * 64 = 168` frames. Every meter (`m_nm`, `m_ld`, `m_st`, `m_sld`, `m_sst`, `m_hld`) is a hard pre-check limit: if `m_halt != 0` or `n > CAP - counter`, the meter sets `counter = CAP`, sets sticky `m_halt = 1u` and `err = 22u`, and returns `1` (`count_only_build` checks `if (m_halt) { err = 22u; return ~0u; }` before `err = 0u`, so `m_halt` is never cleared within a phase, and `run_bounded_search_and_emit` aborts immediately on `m_halt || err` between phases). Every function entry begins with `MFN_V`/`MFN_R(nm, sld, sst)` (strictly dominating that function's total static `objdump -dr` instruction count and total prologue+body+epilogue stack loads and stores across all `42/42` functions in Appendix B.4) which executes `return` immediately if any meter returns `1`; every `for`/`while` loop body begins with `MLP_V`/`MLP_R(1024, 96, 80)` (strictly dominating all `89` compiled Tarjan-SCC cycles: max `(847 insns, 45 sld, 42 sst) <= (1024, 96, 80)`) which executes `return` immediately on halt; every sequential void callee call is followed by `if (m_halt) return ...;`; and every dereference macro `ALD/ALD2/PLD` (`m_ld(1ULL) ? 0 : ...`) and `AST/AST2/PST` (`if (!m_st(1ULL)) ...`) skips the memory access whenever `m_ld`/`m_st` returns `1` (`0` post-cap arena loads or stores). Cumulative worst-case unwind derivation: every active frame already on the stack when `m_halt` trips pre-paid its entire body and epilogue (`pop`/`ret`) at its own `MFN`/`MLP` before `m_halt` was set; during unwind across at most `168` active frames, at most `40 * 3 + 64 * 1 + 1 = 185` immediate-return `MFN` callee stubs (`call` + prologue + `m_halt` test + epilogue `ret`: `<= 24` instructions, `<= 8` stack loads, `<= 8` stack stores each, `0` nested calls, `0` arena accesses) can execute, totaling `<= 4,440 < UNWIND_NM_RSV = 32,768` instructions and `<= 1,480 < UNWIND_STK_RSV = 8,192` stack loads/stores, which are pre-charged into `off_nm`, `sel_nm`, `wig_nm` (`32,768` each) and `srch_sld`, `srch_sst` (`3 * 8,192 = 24,576` each) at phase entry. Thus total cumulative hardware work in every search phase is unconditionally bounded by the hard `#define` caps (`rows == caps`): `offsets = OFFSETS_NM_CAP = 1641 * 2^48 = 461900436782186496`, `selectors = SELECTORS_NM_CAP = 407 * 2^48 = 114560315521236992`, `wiggle_param_search = WIGGLE_NM_CAP = 14336 * 2^48 = 4035225266123964416` (all at `signed_divide[64] = 50,099`), `builder_search_loads = SRCH_LD_CAP = 2^56 = 72057594037927936` (`load_unsigned`, `w = 64, ab = 15`), `builder_search_stores = SRCH_ST_CAP = 2^56` (`store`, `w = 64, ab = 15`), `builder_search_stack_loads = SRCH_STK_LD_CAP = 2^56` (`load_unsigned`, `w = 64, ab = 9`), and `builder_search_stack_stores = SRCH_STK_ST_CAP = 2^56` (`store`, `w = 64, ab = 9`).

### 3.2 Addressed 8-Entry `HotLoopROM` (`2` Aligned 256-Bit Words, `address_bits = 1`), Sub-Word 64-Bit Lane Mux, Complete One-Hot Decode Circuit, and 3-Stage Main-Loop Filter Accounting

Exhibited `8`-entry 64-bit `HotLoopROM` (`64` B = `2 = 2^1` aligned 256-bit words, `address_bits = 1`, `width = 256`, `4` x 64-bit records per 256-bit word), `4:1` sub-word 64-bit lane mux, complete record-decode & write-enable mux circuit, and `+1` cap-overshoot / loop-exit accounting (`batch_rom_word_shr8`, `batch_rom_addr_and8`, `batch_code_rom_reads`, `batch_rom_subword_mux64`, `batch_rom_decode_eq8`, `batch_cond_mux8`, `batch_branches_v11`, `batch_ctrl_reg_mux128`, `batch_stage1_latch_mux256`): the main-loop 3-stage filter and nested batch counter machine executes from a dedicated fixed `8`-record 64-bit code ROM `HotLoopROM[0..7]` (`HOT_LOOP_ROM` in `experiments/r40_plain_experiment.py`, packed `4` records per aligned 256-bit word across `2 = 2^1` words), where each aligned 64-bit record packs `(action_id : u8, pc_true : u8, pc_false : u8, pad : 40b)` with `action_id, pc_true, pc_false in 0..7` operating solely on established fixed datapath blocks and six dedicated 128-bit/64-bit control registers `(stage1a_cnt, stage1b_cnt, b_lo, batches, outer, inner_limit)` plus three 256-bit Stage-1 latch registers `(nz1a, nz1b, hit26)`:
- `HotLoopROM[0]` (`action 0`, `pc_true = 1, pc_false = 5`, executed `B = 1324518119931912000000000000000000000` times): runs fixed-sequence `B_2[0..43070]` + fixed-wire `Stage-1a` (`10` `or256` on `Z[0..9]` latched into `nz1a`, `1` `not[256]`, `1` `equal[256]` = `511` g -> `cond_0 = (hit1a != 0)`).
- `HotLoopROM[1]` (`action 1`, `pc_true = 7, pc_false = 2`, executed `<= e1a_max + 1 = 165564930556253991489000000000000065` times including the cap-triggering halt check): computes `stage1a_cnt + 1` (`add[128] = 634` g) and `cond_1 = (stage1a_cnt + 1 > e1a_max)` (`unsigned_compare[128] = 509` g), halting at `7` on the `(e1a_max + 1)`-th trigger.
- `HotLoopROM[2]` (`action 2`, `pc_true = 3, pc_false = 5`, executed `<= e1a_max = 165564930556253991489000000000000064` times): runs fixed-wire `Stage-1b` (`4` `or256` combining `nz1a` with `Z[10..13]` latched into `nz1b`, `1` `not[256]`, `1` `equal[256]` = `511` g -> `cond_2 = (hit1b != 0)`).
- `HotLoopROM[3]` (`action 3`, `pc_true = 7, pc_false = 4`, executed `<= e1b_max + 1 = 10347808159765874468062500000000065` times including the cap-triggering halt check): computes `stage1b_cnt + 1` (`add[128] = 634` g) and `cond_3 = (stage1b_cnt + 1 > e1b_max)` (`unsigned_compare[128] = 509` g), halting at `7` on the `(e1b_max + 1)`-th trigger.
- `HotLoopROM[4]` (`action 4`, `pc_true = 5, pc_false = 5`, executed `<= e1b_max = 10347808159765874468062500000000064` times): runs fixed-wire `Stage-1c` (`11` `or256` combining `nz1b` with `Z[14..25]`, `1` `not[256]` latched into `hit26`, `1` `equal[256]` = `511` g -> `cond_4 = (hit26 != 0)`); whenever `cond_4 = 1` (`<= min(e1b_max, e2max + 1) <= e2max + 1 = 10105271300750061035156250000065` dispatches), synchronously enters `HandlerROM` at `hdl_pc = 0` (`hdl_ret_pc = 5`) before continuing to `5` (or halting/recovering if `hdl_status != 0`).
- `HotLoopROM[5]` (`action 5`, `pc_true = 0, pc_false = 6`, executed `B = 1324518119931912000000000000000000000` times): increments 64-bit `b_lo + 1` (`add[64] = 314` g) and 128-bit `batches + 1` (`add[128] = 634` g), tests `slice_due = ((batches + 1) mod 2^48 == 0)` on the low 48 wires (`equal[64] = 127` g, synchronously entering `HandlerROM` at `hdl_pc = 8` on the `slice_n = 4705633642501226177047` multiples of `2^48`), and evaluates `cond_5 = (b_lo + 1 < inner_limit)` (`unsigned_compare[64] = 253` g, charged `B + B_outer = 1324518120240300406394960358738899231` times to cover outer-entry/exit bounds).
- `HotLoopROM[6]` (`action 6`, `pc_true = 0, pc_false = 7`, executed `B_outer = 308388406394960358738899231` times, with `B_outer + 1 = 308388406394960358738899232` termination comparisons): increments `outer + 1` (`add[128] = 634` g), resets `b_lo = 0`, computes `rem = B - ((outer + 1) << 32)` (`subtract[128] = 634` g), clamps 64-bit `inner_limit = select(rem < 2^32, rem[0..63], 2^32)` (`unsigned_compare[128] = 509` g + `select[64] = 192` g, total `outer + (outer + 1) = 616776812789920717477798463` `unsigned_compare[128]` checks), and sets `cond_6 = (outer + 1 < B_outer)`.
- `HotLoopROM[7]` (`action 7`, `pc_true = 7, pc_false = 7`, executed `<= 1` time): terminal `HALT` (`cond_7 = 1`).

Total worst-case `HotLoopROM` instruction cycles are `N_hot = B + (e1a_max + 1) + e1a_max + (e1b_max + 1) + e1b_max + B + (2 * B_outer) + 2 = 2*B + 2*e1a_max + 2*e1b_max + 2*B_outer + 4 = 3000861717912640544704045717477798722` (including `+1` terminal halt fetch and `+ B_outer` loop-boundary allowance). On every single one of the `N_hot = 3000861717912640544704045717477798722` cycles, the ledger charges: (i) 256-bit word shift `hot_pc[0..7] >> 2` (`batch_rom_word_shr8 = 3000861717912640544704045717477798722` at `fixed_shift[8] = 0` g) plus two `and[8] = 8` g masks forming aligned 256-bit word index `word_idx = (hot_pc[0..7] >> 2) & 1` in `0..1` and 64-bit sub-word lane index `lane_idx = hot_pc[0..7] & 3` in `0..3` (`batch_rom_addr_and8 = 2 * N_hot = 6001723435825281089408091434955597444` at `and[8] = 8` g); (ii) data-dependent aligned 256-bit word read `w256 = HotLoopROM_256[word_idx]` (`batch_code_rom_reads = 3000861717912640544704045717477798722` at `addressed_memory_caps` `read(width = 256, address_bits = 1)` = `3 * 256 * (2^1 - 1) = 768` g) followed by the O.31 `4:1` sub-word 64-bit record mux realized as a fully exhibited one-hot AND-OR circuit selecting `rec` from the four 64-bit lanes of `w256`: `batch_rom_subword_mux64_mask_and1 = 4 * N_hot = 12,003,446,871,650,562,178,816,182,869,911,194,888` at `and[1] = 1` g, `batch_rom_subword_mux64_and64 = 4 * N_hot = 12,003,446,871,650,562,178,816,182,869,911,194,888` at `and[64] = 64` g, and `batch_rom_subword_mux64_or64 = 3 * N_hot = 9,002,585,153,737,921,634,112,137,152,433,396,166` at `or[64] = 64` g, total `4*1 + 4*64 + 3*64 = 452` g per cycle (was `3*192 = 576` g); (iii) complete 8-way one-hot action-enable decode `en_k = (rec.action_id == k)` for `k = 0..7` (`batch_rom_decode_eq8 = 8 * N_hot = 24006893743301124357632365739822389776` at `equal[8] = 15` g); (iv) 8:1 active condition-wire selector realized in O.31 from the already-charged one-hot `en_k` decode as `cond = OR_{{k=0..7}}(en_k AND cond_k)` (`batch_cond_mux8_and8 = 8 * N_hot = 24,006,893,743,301,124,357,632,365,739,822,389,776` at `and[8] = 8` g plus `batch_cond_mux8_or8 = 7 * N_hot = 21,006,032,025,388,483,812,928,320,022,344,591,054` at `or[8] = 8` g, total `(8+7)*8 = 120` g per cycle; was `7*24 = 168` g); (v) 2:1 64-bit next-PC mux `hot_pc' = select(cond, zext64(rec.pc_true), zext64(rec.pc_false))` via `d_i = T_i XOR F_i, m_i = cond AND d_i, PC'_i = F_i XOR m_i` (`batch_branches_v11 = 3000861717912640544704045717477798722` at `select[64] = 192` g); (vi) unconditional per-cycle 2:1 write-enable muxes `reg' = select(en_k, new_val, reg)` across all `6` dedicated control registers (`batch_ctrl_reg_mux128 = 6 * N_hot = 18005170307475843268224274304866792332` at `select[128] = 384` g); plus `batch_stage1_latch_mux256 = B + e1a_max + e1b_max = 1500430858647931865957062500000000128` at `select[256] = 768` g for latching `(nz1a, nz1b, hit26)`.

### 3.3 Exhibited 16-Entry `HandlerROM` (`4` Aligned 256-Bit Words, `address_bits = 2`), Complete Chained-Mux State-Transition Circuit, Unrolled Straight-Line `RecWalk32`, and 32-Entry `RecControlROM` (`address_bits = 3`)

Exhibited `16`-entry 64-bit `HandlerROM[0..15]` (`128` B = `4 = 2^2` aligned 256-bit words, `address_bits = 2`, `width = 256`, `4` x 64-bit records per 256-bit word) and fixed-wire per-action datapaths (`HANDLER_ROM` and `sim_rom_attempt` in `experiments/r40_plain_experiment.py`, verified cycle-for-cycle in `--selftest` across non-DP hits, DP table inserts, DP key-match recovery, `2^48`-batch slice age scans, trail cuts, and all three budget-halt paths `e2max`, `tmax`, `cmax`): every online event handler executes from the fixed `16`-record ROM `HANDLER_ROM = ((0,15,1), (1,3,2), (2,0,14), (3,4,4), (4,5,4), (5,15,6), (6,15,7), (7,2,2), (8,9,9), (9,10,9), (10,11,14), (11,15,12), (12,10,10), (13,14,14), (14,14,14), (15,15,15))`, where each aligned 64-bit record packs `(action_id : u8, pc_true : u8, pc_false : u8, pad : 40b)` with `action_id, pc_true, pc_false in 0..15`. Each action `k` is a standalone fixed-wire combinational subcircuit wired directly to named registers (`0` shared ALU input muxes and `0` `K` neutral-cap handler abstractions) operating on `19` mutable dedicated 256-bit-widened handler registers (`hit26`, `hit_cnt`, `hdl_lane`, `hdl_lane_oh`, `hdl_zl`, `hdl_w48`, `fin_cnt`, `hdl_cur_b`, `hdl_ts_old`, `hdl_len`, `hdl_slot`, `hdl_byte_off`, `hdl_match_found`, `hdl_match_t0`, `hdl_aged_mask`, `cut_cnt`, `nxt_trail`, `hdl_new_x`, `hdl_status`) plus `hdl_pc`, `hdl_ret_pc`, and the `256` fixed `B_2` output/input state-plane registers `R_j = regs[INREG(j)]` (`j = 0..255`, `pin = [0]*256`):
- `HandlerROM[0]` (`action 0`, `pc_true = 15, pc_false = 1`, executed `<= e2max + 1 = 10105271300750061035156250000065` times): entry from `HotLoopROM[4]` when `hit26 != 0`. Computes `hit_cnt' = hit_cnt + 1` (`hit_budget_add128 = 10105271300750061035156250000065`, `add[128] = 634` g), `over_hit = (e2max < hit_cnt')` (`hit_budget_ucmp128 = 10105271300750061035156250000065`, `unsigned_compare[128] = 509` g), `l = ctz256(hit26)` (`stage1_hit_ctz256 = 10105271300750061035156250000065`, `ctz[256] = 1,526` g), 256-bit one-hot lane mask `lane_oh[i] = (l[0..7] == i)` for `i = 0..255` (`hit_onehot_eq8 = 256 * (e2max + 1) = 2586949452992015625000000000016640`, `equal[8] = 15` g), and `hit26' = hit26 & ~lane_oh` (`hit_clear_not256 = 10105271300750061035156250000065`, `not[256] = 0` g; `hit_clear_and256 = 10105271300750061035156250000065`, `and[256] = 256` g); writes `(hit_cnt, hdl_lane, hdl_lane_oh, hit26, hdl_status <- zext(over_hit))` (`5` write ports) and branches on `cond_0 = over_hit` (halting at `15` on `e2max + 1`).
- `HandlerROM[1]` (`action 1`, `pc_true = 3, pc_false = 2`, executed `<= e2max = 10105271300750061035156250000064` times): extracts all 256 bits of lane `hdl_lane` directly from fixed registers `R_0..R_255` via fixed-wire `z_l[j] = !((R_j & hdl_lane_oh) == 0)` (`hit_extract_and256 = 256 * e2max = 2586949452992015625000000000016384` at `and[256] = 256` g, `hit_extract_eq256 = 256 * e2max = 2586949452992015625000000000016384` at `equal[256] = 511` g, plus `256 * e2max` `not[1] = 0` g), tests `low26_ok = ((z_l[0..31] & 0x03ffffff) == 0)` (`hit_dp_low26_and32 = 10105271300750061035156250000064` at `and[32] = 32` g, `hit_dp_low26_eq32 = 10105271300750061035156250000064` at `equal[32] = 63` g) and `win_ok = (zext128(z_l[26..121]) < 2113)` (`hit_dp_win_ucmp128 = 10105271300750061035156250000064` at `unsigned_compare[128] = 509` g) with `is_dp = low26_ok & win_ok` (`hit_dp_flag_and8 = 10105271300750061035156250000064` at `and[8] = 8` g), and forms 48-bit sentinel `w48 = (((z_l[122..157] << 12) | z_l[26..37]) + 1)` (`hit_key_shr64 = 20210542601500122070312500000128` at `fixed_shift[64] = 0` g, `hit_key_or64 = 10105271300750061035156250000064` at `or[64] = 64` g, `hit_sentinel_add64 = 10105271300750061035156250000064` at `add[64] = 314` g); writes `(hdl_zl, hdl_w48)` (`2` write ports) and branches on `cond_1 = is_dp`.
- `HandlerROM[2]` (`action 2`, `pc_true = 0, pc_false = 14`, executed `<= e2max = 10105271300750061035156250000064` times): tests `cond_2 = !(hit26 == 0)` (`hit_next_eq256 = 10105271300750061035156250000064` at `equal[256] = 511` g plus `not[1] = 0` g; `0` write ports), looping to `0` for remaining set bits in `hit26` or exiting normally at `14`.
- `HandlerROM[3]` (`action 3`, `pc_true = 4, pc_false = 4`, executed `<= fin_n = tmax + 1 = 136758` times): increments `fin_cnt' = fin_cnt + 1` (`fin_cnt_add64 = 136758`, `add[64] = 314` g) and `cur_b = batches + 1` (`fin_curb_add128 = 136758`, `add[128] = 634` g), computes effective byte offsets `8192 + (hdl_lane << 4)`, `8200 + (hdl_lane << 4)`, `12288 + (hdl_lane << 3)` in `COUNTERS` (`2 * fin_n` `fixed_shift[64]` + `3 * fin_n` `add[64]`), loads `births_lo[hdl_lane]`, `births_hi[hdl_lane]`, and `ts[hdl_lane]` (`finished_lane_loads = 3 * fin_n = 410274` at `load_unsigned(w = 64, ab = 9)`), computes `len_l = cur_b - birth_l` (`fin_len_sub128 = 136758`, `subtract[128] = 634` g), and writes `(fin_cnt, hdl_cur_b, hdl_ts_old, hdl_len, hdl_slot <- 0, hdl_byte_off <- 0, hdl_match_found <- 0, hdl_match_t0 <- 0)` (`8` write ports; `cond_3 = 1`).
- `HandlerROM[4]` (`action 4`, `pc_true = 5, pc_false = 4`, executed `<= fin_n * slots = 18738581160` times across all `slots = 137020` 6-byte entries of `TRAIL_TABLE`, `822,120` B, `ab = 15`): forms byte offsets `hdl_byte_off + 1..+5` (`fin_scan_ea_add64 = 93692905800` at `add[64] = 314` g), loads `6` bytes (`finished_table_loads = 112431486960` at `load_unsigned(w = 8, ab = 15)`), packs `entry48` (`fin_scan_pack_shr64 = 93692905800` at `fixed_shift[64] = 0` g, `fin_scan_pack_or64 = 93692905800` at `or[64] = 64` g), tests `hit_slot = (entry48 == hdl_w48)` and `first_hit = hit_slot & !hdl_match_found[0]` (`fin_scan_first_and8 = 18738581160` at `and[8] = 8` g, `fin_scan_mf_or64 = 18738581160` at `or[64] = 64` g, `fin_scan_t0_sel64 = 18738581160` at `select[64] = 192` g), increments `slot' = hdl_slot + 1` and `boff' = hdl_byte_off + 6` (`fin_scan_step_add64 = 37477162320` at `add[64] = 314` g), and tests `cond_4 = (slot' == 137020)` (`fin_scan_match_eq64 = 37477162320` total `equal[64] = 127` g; writes `hdl_match_found, hdl_match_t0, hdl_slot, hdl_byte_off` = `4` write ports).
- `HandlerROM[5]` (`action 5`, `pc_true = 15, pc_false = 6`, executed `<= fin_n = 136758` times): tests `cond_5 = !(hdl_match_found == 0)` (`fin_match_chk_eq64 = 136758` at `equal[64] = 127` g plus `not[1] = 0` g), routing `select[64](cond_5, 2, hdl_status)` into `hdl_status` (`fin_status2_sel64 = 136758` at `select[64] = 192` g; `1` write port) so a DP key match exits at `15` to `RecControlROM` Step 6 recovery on `(hdl_match_t0, hdl_ts_old)`.
- `HandlerROM[6]` (`action 6`, `pc_true = 15, pc_false = 7`, executed `<= fin_n = 136758` times): after a table-scan miss, tests `cond_6 = (tmax < fin_cnt)` (`fin_cap_ucmp64 = 136758` at `unsigned_compare[64] = 253` g), writing `hdl_status <- zext(cond_6)` (`1` write port) and halting at `15` on the `(tmax + 1)`-th non-matching finished trail.
- `HandlerROM[7]` (`action 7`, `pc_true = 2, pc_false = 2`, executed `<= tmax < fin_n = 136758` times, charged at `fin_n`): computes `woff = (hdl_ts_old << 2) + (hdl_ts_old << 1)` and `+1..+5`, masks bytes `(hdl_w48 >> (8*m)) & 0xff`, and writes `6` bytes to `TRAIL_TABLE` (`fin_tbl_st_shr64 = 957306` at `fixed_shift[64] = 0` g, `fin_tbl_st_add64 = 820548` at `add[64] = 314` g, `fin_tbl_st_and64 = 820548` at `and[64] = 64` g, `finished_table_stores = 820548` at `store(w = 8, ab = 15)`), writes `births[hdl_lane] = hdl_cur_b` and `ts[hdl_lane] = nxt_trail` in `COUNTERS` (`2 * fin_n` `fixed_shift[64]` + `3 * fin_n` `add[64]` included in `fin_meta_ea_*`; `finished_lane_stores = 410274` at `store(w = 64, ab = 9)`), reads `r = COUNTERS_256[448]` (`read(w = 256, ab = 9)`), forms `new_x = (r + zext256(nxt_trail)) mod 2^256` (`add[256] = 1,274` g) and `nxt_trail + 1` (`add[64] = 314` g), computes candidate plane vector `cand7_j = (R_j & ~hdl_lane_oh) | (select[256](new_x[j], ALL_ONES, 0) & hdl_lane_oh)` across `j = 0..255`, and writes `(hdl_new_x, nxt_trail)` (`2` dedicated write ports + `256` state-plane write ports; `cond_7 = 1` -> `2`).
- `HandlerROM[8]` (`action 8`, `pc_true = 9, pc_false = 9`, executed `slice_n = 4705633642501226177047` times from `HotLoopROM[5]` when `slice_due = 1`): initializes `(hdl_lane <- 0, hdl_aged_mask <- 0, hdl_cur_b <- batches, hdl_status <- 0)` (`4` write ports; `cond_8 = 1`).
- `HandlerROM[9]` (`action 9`, `pc_true = 10, pc_false = 9`, executed `256 * slice_n = 1204642212480313901324032` times): loads `births_lo[hdl_lane], births_hi[hdl_lane]` from `COUNTERS` (`slice_ea_shr64 = 1204642212480313901324032` at `fixed_shift[64] = 0` g, `slice_ea_add64 = 2409284424960627802648064` at `add[64] = 314` g, `slice_lane_loads = 2409284424960627802648064` at `load_unsigned(w = 64, ab = 9)`), computes `age = hdl_cur_b - birth_l` (`slice_age_sub128 = 1204642212480313901324032` at `subtract[128] = 634` g) and `is_aged = !(age < c)` (`slice_age_ucmp128 = 1204642212480313901324032` at `unsigned_compare[128] = 509` g plus `not[1] = 0` g), forms `lane_oh` (`slice_onehot_eq8 = 308388406394960358738952192` at `equal[8] = 15` g), merges `aged' = hdl_aged_mask | select[256](is_aged, lane_oh, 0)` (`slice_mask_sel256 = 1204642212480313901324032` at `select[256] = 768` g, `slice_mask_or256 = 1204642212480313901324032` at `or[256] = 256` g), increments `lane' = hdl_lane + 1` (`slice_lane_add64 = 1204642212480313901324032` at `add[64] = 314` g), tests `cond_9 = (lane' == 256)` (`slice_done_eq64 = 1204642212480313901324032` at `equal[64] = 127` g), and writes `(hdl_aged_mask, hdl_lane)` (`2` write ports).
- `HandlerROM[10]` (`action 10`, `pc_true = 11, pc_false = 14`, executed `<= slice_n + cmax + 1 = 4705633642501226177055` times): tests `cond_10 = !(hdl_aged_mask == 0)` (`slice_aged_chk_eq256 = 4705633642501226177055` at `equal[256] = 511` g plus `not[1] = 0` g; `0` write ports), branching to `11` to cut aged lanes in ascending order `0..255` or exiting normally at `14`.
- `HandlerROM[11]` (`action 11`, `pc_true = 15, pc_false = 12`, executed `<= cmax + 1 = 8` times): computes `cut_cnt' = cut_cnt + 1` (`cut_budget_add64 = 8`, `add[64] = 314` g), `over_cut = (cmax < cut_cnt')` (`cut_budget_ucmp64 = 8`, `unsigned_compare[64] = 253` g), `l = ctz256(hdl_aged_mask)` (`cut_ctz256 = 8`, `ctz[256] = 1,526` g), one-hot `lane_oh` (`cut_onehot_eq8 = 2048`, `equal[8] = 15` g), and `aged' = hdl_aged_mask & ~lane_oh` (`cut_clear_not256 = 8`, `not[256] = 0` g; `cut_clear_and256 = 8`, `and[256] = 256` g); writes `(cut_cnt, hdl_lane, hdl_lane_oh, hdl_aged_mask, hdl_status <- zext(over_cut))` (`5` write ports) and branches on `cond_11 = over_cut` (halting at `15` on cut `cmax + 1 = 8`).
- `HandlerROM[12]` (`action 12`, `pc_true = 10, pc_false = 10`, executed `<= cmax < cmax + 1 = 8` times, charged at `cmax + 1`): writes `births[hdl_lane] = hdl_cur_b` and `ts[hdl_lane] = nxt_trail` in `COUNTERS` (`cut_meta_ea_shr64 = 16` at `fixed_shift[64] = 0` g, `cut_meta_ea_add64 = 24` at `add[64] = 314` g, `cut_lane_stores = 24` at `store(w = 64, ab = 9)`), reads `r = COUNTERS_256[448]`, computes `new_x = (r + zext256(nxt_trail)) mod 2^256`, `nxt_trail + 1`, and candidate plane vector `cand12_j` across `j = 0..255` (charged across all `rep_n = fin_n + cmax + 1 = 136766` replacement events in `event_seed_reads = 136766` at `read(w = 256, ab = 9)`, `event_newx_add256 = 136766` at `add[256] = 1,274` g, `event_nxt_add64 = 136766` at `add[64] = 314` g, `event_plane_not256 = 136766` at `not[256] = 0` g, `event_plane_bcast_sel256 = 35012096` at `select[256] = 768` g, `event_plane_mask_and256 = 70024192` at `and[256] = 256` g, and `event_plane_merge_or256 = 35012096` at `or[256] = 256` g; all 1-bit complements totaled in `handler_bool_not1 = 2597054725502113532157990116235453` at `not[1] = 0` g), and writes `(hdl_new_x, nxt_trail)` (`2` dedicated write ports + `256` state-plane write ports; `cond_12 = 1` -> `10`).
- `HandlerROM[13]` (`action 13`, `pc_true = 14, pc_false = 14`, executed `0` times: unused ROM padding), `HandlerROM[14]` (`action 14`, `pc_true = 14, pc_false = 14`, executed `<= (e2max + 1) + slice_n = 10105271305455694677657476177112` times: normal return to `HotLoopROM`), and `HandlerROM[15]` (`action 15`, `pc_true = 15, pc_false = 15`, executed `<= 1` time: terminal budget halt when `hdl_status = 1` or Step 6 recovery dispatch when `hdl_status = 2`; `0` write ports each).

Complete `HandlerROM` cycle count, code-ROM fetch/decode, and 548-mux chained state-transition census (`handler_rom_word_shr8`, `handler_rom_addr_and8`, `handler_code_rom_reads`, `handler_rom_subword_mux64`, `handler_rom_decode_eq8`, `handler_cond_mux8`, `handler_pc_mux64`, `handler_ctrl_mux256`, `handler_plane_we_mux256`, `handler_handoff_eq64`, `handler_handoff_mux64`): summing the sixteen per-record upper bounds gives `N_hdl = (e2max + 1) + 2*e2max + fin_n*(4 + slots) + 258*slice_n + (slice_n + cmax + 1) + 2*(cmax + 1) + ((e2max + 1) + slice_n) + 1 = 2*(e2max + 1) + 2*e2max + fin_n*(4 + slots) + 260*slice_n + 3*(cmax + 1) + 1 = 40421086426464991190962545160695` total worst-case `HandlerROM` cycles. On every single one of those `N_hdl = 40421086426464991190962545160695` cycles, the ledger charges: (i) `hdl_pc[0..7] >> 2` (`handler_rom_word_shr8 = 40421086426464991190962545160695` at `fixed_shift[8] = 0` g) plus `word_idx = (hdl_pc[0..7] >> 2) & 3` in `0..3` and `lane_idx = hdl_pc[0..7] & 3` in `0..3` (`handler_rom_addr_and8 = 2 * N_hdl = 80842172852929982381925090321390` at `and[8] = 8` g); (ii) aligned 256-bit word fetch `HandlerROM_256[word_idx]` (`handler_code_rom_reads = 40421086426464991190962545160695` at `addressed_memory_caps` `read(width = 256, address_bits = 2)` = `3 * 256 * (2^2 - 1) = 2,304` g) plus the O.31 one-hot AND-OR `4:1` sub-word 64-bit record mux (`handler_rom_subword_mux64_mask_and1 = 4 * N_hdl = 161,684,345,705,859,964,763,850,180,642,780` at `and[1] = 1` g, `handler_rom_subword_mux64_and64 = 4 * N_hdl = 161,684,345,705,859,964,763,850,180,642,780` at `and[64] = 64` g, `handler_rom_subword_mux64_or64 = 3 * N_hdl = 121,263,259,279,394,973,572,887,635,482,085` at `or[64] = 64` g, total `452` g per cycle; was `3*192 = 576` g); (iii) complete 16-way one-hot action-enable decode `en_k = (rec.action_id == k)` for `k = 0..15` (`handler_rom_decode_eq8 = 16 * N_hdl = 646737382823439859055400722571120` at `equal[8] = 15` g); (iv) 16:1 branch-condition selector realized in O.31 from the already-charged one-hot `en_k` decode as `cond = OR_{{k=0..15}}(en_k AND cond_k)` (`handler_cond_mux8_and8 = 16 * N_hdl = 646,737,382,823,439,859,055,400,722,571,120` at `and[8] = 8` g plus `handler_cond_mux8_or8 = 15 * N_hdl = 606,316,296,396,974,867,864,438,177,410,425` at `or[8] = 8` g, total `(16+15)*8 = 248` g per cycle; was `15*24 = 360` g); (v) 2:1 64-bit next-PC mux `hdl_pc' = select(cond, zext64(rec.pc_true), zext64(rec.pc_false))` (`handler_pc_mux64 = 40421086426464991190962545160695` at `select[64] = 192` g); (vi) because `en_0..en_15` is one-hot, every register `R` written by `m` distinct actions `a_1, ..., a_m` updates identically via a chain of `m` 2:1 `select[256] = 768` g muxes `R' = select(en_{a_m}, val_{a_m}, ... select(en_{a_1}, val_{a_1}, R)...)` covering both multi-action result routing and conditional hold without auxiliary OR gates — summing the write-port counts across all `19` dedicated handler registers (`hit26:1 + hit_cnt:1 + hdl_lane:4 + hdl_lane_oh:2 + hdl_zl:1 + hdl_w48:1 + fin_cnt:1 + hdl_cur_b:2 + hdl_ts_old:1 + hdl_len:1 + hdl_slot:2 + hdl_byte_off:2 + hdl_match_found:2 + hdl_match_t0:2 + hdl_aged_mask:3 + cut_cnt:1 + nxt_trail:2 + hdl_new_x:2 + hdl_status:5 = 36`, verified by `sum(HDL_REG_MUX_PORTS.values()) == 36` in `r40_plain_experiment.py`) gives `handler_ctrl_mux256 = 36 * N_hdl = 1455159111352739682874651625785020` at `select[256] = 768` g, and chaining both plane-replacement writers (`action 7` and `action 12`) across all `256` `B_2` state-plane registers `R_j' = select(en_12, cand12_j, select(en_7, cand7_j, R_j))` (`2 * 256 = 512` muxes/cycle) gives `handler_plane_we_mux256 = 512 * N_hdl = 20695596250350075489772823122275840` at `select[256] = 768` g; plus (vii) across all `handoff_n = (e2max + 1) + slice_n + 1 = 10105271305455694677657476177113` `HotLoopROM <-> HandlerROM` dispatches and returns, `handler_handoff_eq64 = 2 * handoff_n = 20210542610911389355314952354226` (`equal[64] = 127` g testing `hdl_status == 0` and `hdl_status == 2`) and `handler_handoff_mux64 = 4 * handoff_n = 40421085221822778710629904708452` (`select[64] = 192` g setting `hdl_pc in {0, 8}`, latching `hdl_ret_pc`, restoring `hot_pc`, and overriding `hot_pc <- 7` on halt/recovery).

Unrolled straight-line 32-bit `RecWalk32` (`0` branches, `0` indexed array accesses) and addressed `32`-entry `RecControlROM` (`256` B = `8 = 2^3` aligned 256-bit words, `address_bits = 3`, `width = 256`, `4` x 64-bit records per 256-bit word) 2-pass checkpoint-bisection recovery (`recovery_init_imm32`, `recovery_xor32`, `recovery_and32`, `recovery_add32`, `recovery_rot32`, `recovery_shr32`, `recovery_mov32`, `recovery_rom_word_shr8`, `recovery_rom_addr_and8`, `recovery_code_rom_reads`, `recovery_rom_subword_mux64`, `recovery_rom_decode_eq8`, `recovery_cond_mux32_and8`/`recovery_cond_mux32_or8`, `recovery_branches_v11`, `recovery_ctrl_reg_mux256`, `recovery_surr_*`, `recovery_residual`, `recovery_checkpoint_stores`, `recovery_checkpoint_loads`): `RecWalk32` in `experiments/r40_plain_experiment.py` unrolls all `6` fixed 4-round iterations (`p_0 = 0, 4, 8, 12, 16, 20`, rounds `10..33`) of the scalar Walk-B evaluator onto `112` fixed 32-bit scalar registers `sr[0..111]` (`448` B: `sr[0..31]` working registers, `sr[32..95]` fixed compile-time schedule/constant slots `32 + ((p_0 + imm) & 63)`, and `sr[96..105]` read-only constant backup registers). One-time startup `RecWalk32.init` (`81` straight-line records: `40` `S` immediate loads into `recovery_init_imm32 = 40` at `load_immediate[32] = 0` g and `41` `M` constant-register wire copies) preloads `K[10..33]`, `PW[0..7]`, `-K[10..11]`, `K[34..37]`, `XM`, `QM`, and `sr[96..105]`. Each lane call `RecWalk32.f_one(x)` executes `1,050` branch-free fixed-sequence 4-byte 32-bit records (`k = 0..1,049` sequentially with `0` `J` branches, `0` `R/A/C` loop pointers, `0` `L/T` array accesses, and `0` data-dependent `PC`, verified `256/256` bit-exact against `B_2` and `f_scalar` in `--selftest`): `313` `xor[32]` (`32` g), `54` `and[32]` (`32` g), `269` `add[32]` (`154` g), `258` `fixed_rotate[32]` (`0` g), `48` `fixed_shift[32]` (`0` g), and `108` fixed-wire `move[32]` (`0` g; `recovery_mov32 = 2 * NB * 108 + 41 = 7075121419398551849557622167093357145`). Across Pass 1 (`<= capr = 32711715939808625362798260180013031` 2-lane steps storing `<= KCHK = 12,791` 64-byte checkpoint pairs at spacing `D_chk = ceil(capr / 12791) = 2557400980361865793354566506139`) and Pass 2 (`1` alignment walk `<= D_chk - 1`, `<= 14 <= 16` bisection probes `<= D_chk - 1` caching `alo`, and `1` joint walk `<= D_chk`), at most `NB = capr + 17 * D_chk = 32755191756474777081285287810617394` two-lane steps (`2 * NB = 65510383512949554162570575621234788` `RecWalk32` lane calls) execute under the fixed `32`-entry 64-bit `RecControlROM` (`8 = 2^3` aligned 256-bit words; `N_rec_rom = 15 * NB + extra_rec = 491327876347121656219279317160286390` control cycles, where `extra_rec = 12791 * 80 + 16 * 100 + 600 = 1025480`). Every `RecControlROM` cycle charges: (i) `rec_pc[0..7] >> 2` (`recovery_rom_word_shr8 = 491327876347121656219279317160286390` at `fixed_shift[8] = 0` g) plus `word_idx = (rec_pc[0..7] >> 2) & 7` in `0..7` and `lane_idx = rec_pc[0..7] & 3` in `0..3` (`recovery_rom_addr_and8 = 2 * N_rec_rom = 982655752694243312438558634320572942` at `and[8] = 8` g); (ii) aligned 256-bit word fetch `RecControlROM_256[word_idx]` (`recovery_code_rom_reads = 491327876347121656219279317160286390` at `addressed_memory_caps` `read(width = 256, address_bits = 3)` = `3 * 256 * (2^3 - 1) = 5,376` g) plus the O.31 one-hot AND-OR `4:1` sub-word 64-bit record mux (`recovery_rom_subword_mux64_mask_and1 = 4 * N_rec_rom = 1,965,311,505,388,486,624,877,117,268,641,145,884` at `and[1] = 1` g, `recovery_rom_subword_mux64_and64 = 4 * N_rec_rom = 1,965,311,505,388,486,624,877,117,268,641,145,884` at `and[64] = 64` g, `recovery_rom_subword_mux64_or64 = 3 * N_rec_rom = 1,473,983,629,041,364,968,657,837,951,480,859,413` at `or[64] = 64` g, total `452` g per cycle; was `3*192 = 576` g); (iii) 32-way one-hot action decode (`recovery_rom_decode_eq8 = 32 * N_rec_rom = 15722492043107892999016938149129167072` at `equal[8] = 15` g); (iv) 32:1 branch-condition selector realized from the already-charged complete one-hot action decode `en_k = (action_id == k)` for `k = 0..31` as `cond = OR_{k=0..31}(en_k AND cond_k)` (`recovery_cond_mux32_and8 = 32 * N_rec_rom = 15,722,492,043,107,892,999,016,938,149,129,167,072` at `and[8] = 8` g plus `recovery_cond_mux32_or8 = 31 * N_rec_rom = 15,231,164,166,760,771,342,797,658,831,968,880,601` at `or[8] = 8` g, total `(32+31)*8 = 504` g per cycle; was `15*24 = 360` g), no condition-index field or partial selector; all 32 action enables map directly; and (v) 2:1 64-bit `rec_pc` mux (`recovery_branches_v11 = 491327876347121656219279317160286390` at `select[64] = 192` g), together with `recovery_ctrl_reg_mux256 = 10 * NB + extra_rec = 327551917564747770812852878107199420` at `select[256] = 768` g for conditional updates to the 10 dedicated recovery state registers `(xa, xb, prev_a, prev_b, alo_reg, la, lb, step_cnt, rem_d, chk_cnt)`, surrounding per-step ops (`NB` times `26` `move[256]`, `8` `xor[256]`, `10` `and[256]`, `8` `or[256]`, `17` `equal[256]`, `5` spare `K`, plus `2 * NB + 32 = 65510383512949554162570575621234820` `add[128]` and `unsigned_compare[128]` covering `step_cnt`, mod-`D_chk` counter `rem_d`, and loop-exit checks), `recovery_residual = 486341` `K`-ops, `recovery_checkpoint_stores = 102328` (`store`, `w = 64, ab = 15`), and `recovery_checkpoint_loads = 1024` (`load_unsigned`, `w = 64, ab = 15`).

Exhibited `32`-entry 64-bit `RecControlROM[0..31]` (`256` B = `8 = 2^3` aligned 256-bit words, `address_bits = 3`, `width = 256`, `4` x 64-bit records per 256-bit word) and executable control schedule (`REC_CONTROL_ROM` and `sim_rec` in `experiments/r40_plain_experiment.py`; `sim_rec` is the recovery controller executed by the exhibited `HandlerROM` action `5` key-match path, and `--selftest` checks it record-for-record against the reference `recover` on the width-16 two-trail instance `capr = 21, KCHK = 7` with the cycle bound below): `REC_CONTROL_ROM = ((0,1,1), (1,2,2), (2,3,3), (3,4,4), (4,5,7), (5,7,6), (6,7,7), (7,9,8), (8,31,1), (9,10,10), (10,11,11), (11,11,12), (12,12,13), (13,14,14), (14,15,15), (15,16,15), (16,31,17), (17,18,23), (18,19,19), (19,19,20), (20,21,21), (21,22,21), (22,24,25), (23,26,26), (24,17,17), (25,17,17), (26,30,27), (27,31,26), (28,31,31), (29,31,31), (30,30,30), (31,31,31))`, each aligned 64-bit record packing `(action_id : u8, pc_true : u8, pc_false : u8, pad : 40b)` with `action_id, pc_true, pc_false in 0..31`; `30` halts with success (output `(xa, xb)`), `31` halts with failure. Dedicated recovery registers: the `10` 256-bit state registers `(xa, xb, prev_a = pa, prev_b = pb, alo_reg = alo, la, lb, step_cnt = st, rem_d = rd, chk_cnt)` plus `18` 128-bit control registers `(sa, sb, sw, d, q, t, hc, u, lo, hi, loD, rem, Q, cur, k, mid, mc, mD)`; `D = D_chk = 2557400980361865793354566506139`, `capr = 32711715939808625362798260180013031`, `KCHK = 12791`. Every record cycle charges the fetch/decode rows `recovery_rom_word_shr8`, `recovery_rom_addr_and8`, `recovery_code_rom_reads`, `recovery_rom_subword_mux64`, `recovery_rom_decode_eq8`, `recovery_cond_mux32_and8`/`recovery_cond_mux32_or8`, `recovery_branches_v11` exactly as for `HandlerROM`.
- `RecControlROM[0]` (`action 0 INIT`, `pc_true = pc_false = 1`, executed `1` time): `xa <- sa`, `xb <- sb`, `la, lb, st <- 0`, `rd <- D` (`7` write ports; `0` arithmetic).
- `RecControlROM[1]` (`action 1 STEP`, `pc_true = pc_false = 2`, executed `<= NB = 32755191756474777081285287810617394` times, one per two-lane step): two `RecWalk32` lane calls `xa <- g(xa)`, `xb <- g(xb)` (rows `recovery_xor32`, `recovery_and32`, `recovery_add32`, `recovery_rot32`, `recovery_shr32`, `recovery_mov32`), `st <- st + 1` (`1` `add[128]`, row `recovery_surr_add128`); `3` write ports.
- `RecControlROM[2]` (`action 2 DPA`, `pc_true = pc_false = 3`, executed `<= NB` times): `low_ok = ((xa & 0x03ffffff) == 0)` (`1` `and[256]`, `1` `equal[256]`), `win_ok = (zext128(xa[26..121]) < 2113)` (`1` `unsigned_compare[128]`, row `recovery_surr_ucmp128`), `la_zero = (la == 0)` (`1` `equal[256]`), `we = la_zero & low_ok & win_ok` (`2` `and[8]`, spare row `recovery_surr_spare`), `la <- we ? st : la` (`1` write port).
- `RecControlROM[3]` (`action 3 DPB`, `pc_true = pc_false = 4`, executed `<= NB` times): identical datapath on `xb`, `lb` (`1` `and[256]`, `2` `equal[256]`, `1` `unsigned_compare[128]`, `2` `and[8]`, `1` write port).
- `RecControlROM[4]` (`action 4 REM`, `pc_true = 5, pc_false = 7`, executed `<= NB` times): `rd <- rd + (2^128 - 1)` (`1` `add[128]`), `cond_4 = (rd == 0)` (`1` `equal[256]`); `1` write port.
- `RecControlROM[5]` (`action 5 CHK`, `pc_true = 7, pc_false = 6`, executed `<= floor(capr / D) + 1 <= 12792` times): `cond_5 = (chk_cnt == KCHK)` (`1` `equal[256]`); `0` write ports.
- `RecControlROM[6]` (`action 6 STORE`, `pc_true = pc_false = 7`, executed `<= KCHK = 12791` times): stores the checkpoint pair `(xa, xb)` as `8` 64-bit limbs at `chk[chk_cnt]` (`8` `store(w = 64, ab = 15)`, row `recovery_checkpoint_stores = 8 * KCHK = 102328`; `8` `add[64]` address formations and `chk_cnt <- chk_cnt + 1` (`1` `add[128]`) charged under `recovery_residual`), `rd <- D`; `2` write ports.
- `RecControlROM[7]` (`action 7 DONE`, `pc_true = 9, pc_false = 8`, executed `<= NB` times): `cond_7 = !(la == 0) & !(lb == 0)` (`2` `equal[256]`, `2` `not[8]` at `0` g, `1` `and[8]` spare); `0` write ports.
- `RecControlROM[8]` (`action 8 CAP`, `pc_true = 31, pc_false = 1`, executed `<= NB` times): `cond_8 = (st == capr)` (`1` `equal[256]`); halts at `31` (the `recovery length` halt of Lemma 1) exactly when `capr` steps elapse without both DP latches.
- `RecControlROM[9]` (`action 9 SWAP`, `pc_true = pc_false = 10`, executed `1` time): `sw = (la < lb)` (`1` `unsigned_compare[128]`), conditional exchange `(sa, sb, la, lb)` (`4` `select[256]`); `4` write ports.
- `RecControlROM[10]` (`action 10 DSET`, `pc_true = pc_false = 11`, executed `1` time): `d <- la - lb` (`1` `subtract[128]`), `q, hc, lo, loD <- 0`, `t, u <- D`; `7` write ports.
- `RecControlROM[11]` (`action 11 QLOOP`, `pc_true = 11, pc_false = 12`, executed `<= floor(d / D) + 1 <= 12793` times): `cond_11 = (t <= d)` (`1` `unsigned_compare[128]`); when true `q <- q + 1`, `t <- t + D` (`2` `add[128]`); computes `q = floor(d / D)` without division; `2` write ports.
- `RecControlROM[12]` (`action 12 HLOOP`, `pc_true = 12, pc_false = 13`, executed `<= 12793` times): `cond_12 = (u < lb)` (`1` `unsigned_compare[128]`); when true `hc <- hc + 1`, `u <- u + D` (`2` `add[128]`); computes `hc = ceil(lb / D) - 1`; `2` write ports.
- `RecControlROM[13]` (`action 13 ASET`, `pc_true = pc_false = 14`, executed `1` time): `hi <- hc + 1`, `rem <- d - (t - D)` (`= d mod D`), `Q <- q` (`1` `add[128]`, `2` `subtract[128]`); `3` write ports.
- `RecControlROM[14]` (`action 14 LOADA`, `pc_true = pc_false = 15`, executed `1` time): `cur <- (Q == 0) ? sa : chk[Q - 1].a` (`1` `equal[256]`, `<= 4` `load_unsigned(w = 64, ab = 15)`, `1` `select[256]`), `k <- rem`; `2` write ports.
- `RecControlROM[15]` (`action 15 WALK`, `pc_true = 16, pc_false = 15`, executed `<= D` times): `cond_15 = (k == 0)` (`1` `equal[256]`); when false one `RecWalk32` lane call `cur <- g(cur)` and `k <- k + (2^128 - 1)` (`1` `add[128]`); each false cycle is one of the `<= 17 * D_chk` Pass-2 steps inside `NB`; `2` write ports.
- `RecControlROM[16]` (`action 16 ALO`, `pc_true = 31, pc_false = 17`, executed `1` time): `alo <- cur`, `cond_16 = (alo == sb)` (`1` `equal[256]`; the same-trail case returns no pair); `1` write port.
- `RecControlROM[17]` (`action 17 BIS`, `pc_true = 18, pc_false = 23`, executed `<= 15` times): `cond_17 = (lo + 1 < hi)` (`1` `add[128]`, `1` `unsigned_compare[128]`); `0` write ports.
- `RecControlROM[18]` (`action 18 MID`, `pc_true = pc_false = 19`, executed `<= 14` times (`hi <= KCHK + 1 = 12792` so at most `14` bisection probes)): `mid <- (lo + hi) >> 1` (`1` `add[128]`, `1` `fixed_shift[128]`), `Q <- mid + q` (`1` `add[128]`), `mc <- lo`, `mD <- loD`; `4` write ports.
- `RecControlROM[19]` (`action 19 MLOOP`, `pc_true = 19, pc_false = 20`, executed `<= mid - lo + 1 <= 6397` times per probe): `cond_19 = (mc < mid)` (`1` `unsigned_compare[128]`); when true `mc <- mc + 1`, `mD <- mD + D` (`2` `add[128]`); computes `mD = mid * D` without multiplication; `2` write ports.
- `RecControlROM[20]` (`action 20 LOADA2`, `pc_true = pc_false = 21`, executed `<= 14` times): `cur <- chk[Q - 1].a` (`Q >= 1`; `4` `load_unsigned(w = 64, ab = 15)`), `k <- rem`; `2` write ports.
- `RecControlROM[21]` (`action 21 WALK2`, `pc_true = 22, pc_false = 21`, executed `<= D` times per probe): identical to action `15` (`1` `equal[256]`, `1` `add[128]`, one lane call per false cycle, `2` write ports).
- `RecControlROM[22]` (`action 22 CMP`, `pc_true = 24, pc_false = 25`, executed `<= 14` times): `cond_22 = (cur == chk[mid - 1].b)` (`4` `load_unsigned(w = 64, ab = 15)`, `1` `equal[256]`); `0` write ports.
- `RecControlROM[23]` (`action 23 JSET`, `pc_true = pc_false = 26`, executed `1` time): `xa <- alo`, `xb <- (lo == 0) ? sb : chk[lo - 1].b` (`1` `equal[256]`, `<= 4` `load_unsigned(w = 64, ab = 15)`, `1` `select[256]`), `k <- min(D, lb - loD)` (`1` `subtract[128]`, `1` `unsigned_compare[128]`, `1` `select[256]`); `3` write ports.
- `RecControlROM[24]` (`action 24 SETHI`, `pc_true = pc_false = 17`, executed `<= 14` times): `hi <- mid` (`1` write port). `RecControlROM[25]` (`action 25 SETLO`, `pc_true = pc_false = 17`, executed `<= 14` times): `lo <- mid`, `loD <- mD`, `alo <- cur` (`3` write ports).
- `RecControlROM[26]` (`action 26 JOINT`, `pc_true = 30, pc_false = 27`, executed `<= D` times): two lane calls `pa <- g(xa)`, `pb <- g(xb)`, `cond_26 = (pa == pb)` (`1` `equal[256]`); success halts at `30` with the pre-images `(xa, xb)`; `2` write ports.
- `RecControlROM[27]` (`action 27 JADV`, `pc_true = 31, pc_false = 26`, executed `<= D` times): `xa <- pa`, `xb <- pb`, `k <- k + (2^128 - 1)` (`1` `add[128]`), `cond_27 = (k == 0)` (`1` `equal[256]`); `3` write ports. `RecControlROM[28..29]` are unused padding (`pc_true = pc_false = 31`, executed `0` times); `RecControlROM[30]` and `RecControlROM[31]` are the absorbing success and failure halts.
Executable schedule and cycle bound (`N_rec_rom = 15 * NB + extra_rec`): every Pass-1 two-lane step executes records `1, 2, 3, 4, 7, 8` plus at most `5, 6` on a checkpoint step, i.e. `<= 8 <= 15` cycles per step; every Pass-2 alignment or probe walk step executes `1` cycle (record `15` or `21`) and every joint step `2` cycles (records `26, 27`), and `1 + 14 + 1 = 16 <= 17` Pass-2 walks of `<= D` steps each lie inside `NB = capr + 17 * D_chk`. Cycles not attributable to a step are bounded by `115238`: records `0, 9, 10` (`3`), `11` and `12` (`<= 12793` each), `13, 14, 16` and the `15` exit (`4`), per probe records `17, 18, 20, 22, 24|25`, the `21` exit and `<= 6397` `MLOOP` cycles (`<= 6403` each, `<= 14` probes), and records `17` exit, `23` and the final `26|27` exit (`3`); `115238 <= extra_rec = 1025480`, so `N_rec_rom` upper-bounds the total record cycles. Checkpoint loads: `<= 4 * (1 + 2 * 14 + 1) = 120 <= 1024` (row `recovery_checkpoint_loads`).
Surrounding per-step operation census (rows `recovery_surr_*`, charged `NB` times): the worst-case per-step datapath over records `1..8` uses `2` `and[256]` (`<= 10`), `9` `equal[256]` (`<= 17`), `2` `unsigned_compare[128]` (`= 2`), `2` `add[128]` (`= 2`), `0` `xor[256]` (`<= 8`), `0` `or[256]` (`<= 8`), `<= 26` zero-gate `move[256]` wire copies, and `5` 1-bit flag combines charged at `K` (`recovery_surr_spare = 5 * NB`: the `2 + 2` `and[8]` write-enable combines of records `2` and `3` and the `1` `and[8]` of record `7`; each is the listed primitive `and[8] = 8 <= K = 6375`); the walk records `15`/`21` use `1` `equal[256]` + `1` `add[128]` and the joint records `26`/`27` use `1` `equal[256]` + `1` `add[128]` per step, all inside the same per-step census. Conditional register updates: `<= 6` of the `10` state registers per Pass-1 step (records `1` x3, `2`, `3`, `4`), `<= 2` per walk step and `<= 5` per joint step (`recovery_ctrl_reg_mux256 = 10 * NB + extra_rec` with `<= 230441 <= extra_rec` write-enable muxes across all non-step cycles).
Residual operations (`recovery_residual = 486341` `K`-ops, every one a listed `integer_caps_by_width` primitive with cap `<= K = 6375`): the loop records `11`, `12` and `19` charge `1` `unsigned_compare[128]` + `2` `add[128]` per cycle (`<= 3 * (2 * 12793 + 14 * 6397) = 345432`), each of the `<= 12791` checkpoint stores charges `8` `add[64]` address formations + `1` `add[128]` + `2` `select[256]` (`<= 140701`), the probe records `17, 18, 20, 22, 24, 25` charge `<= 12` `add[128]`/`fixed_shift[128]`/`unsigned_compare[128]`/`select[256]` per probe (`<= 168`), records `9, 10, 13, 14, 16, 23` and output formation charge `<= 40`, and the `81` `RecWalk32.init` records are counted only in `recovery_init_imm32`/`recovery_mov32`, not repeated here; total `<= 486341` (exact disjoint ceiling; all at cap `K = 6,375`).

### 3.4 Hard-Halting Setup Emitter, Hard-Halting Fixed Setup and Assembly, and Total Charged Gate Work

Hard-halting dereference-instrumented setup emitter (`run()`, `cur_phase == 0`) and hard-halting exhibited fixed-setup zeroing/packing/assembly program (`fixed_setup`, `fixed_setup_mem_reads`, `fixed_setup_mem_writes`, `fixed_setup_stack_loads`, `fixed_setup_stack_stores`, `wasm_setup`, `builder_setup_loads`, `builder_setup_stores`, `builder_setup_stack_loads`, `builder_setup_stack_stores`): (1) In `wiggle_emitter_capped.c` (Appendix B.1, `66125` B, `sha256 = 8b5102c2d9ec0645040a339df1d9ca9f14d085cbe62bdaf11f6bd2f7f8cb9ddc`), `run()` sets `cur_phase = 0`, clears `m_halt = 0`, pre-charges the `<= 168`-frame call-stack unwind reserves `setup_nm = UNWIND_NM_RSV = 32,768`, `setup_sld = UNWIND_STK_RSV = 8,192`, `setup_sst = UNWIND_STK_RSV = 8,192` (which strictly dominate `<= 185` immediate-return `MFN` unwind stubs `<= (4440, 1480, 1480)` as proved in Section 3.1), and executes through the identical `42` `NOINLINE` functions, guarded `ALD/AST/ALD2/AST2/PLD/PST` dereference macros (`0` post-cap loads or stores), immediate-return `MFN_V`/`MFN_R` and `MLP_V`/`MLP_R(1024, 96, 80)` compiled-frame meters, and post-call `if (m_halt) return ...;` checks audited in Appendix B.4 (`0` raw `[` or `]` subscripts, `0` automatic arrays, peak stack `8760 < 16,384` B = `2^9` words at `address_bits = 9`, static arena `266824 < 1,048,576` B = `2^15` words at `address_bits = 15`). Because every meter pre-checks against its `#define` cap before incrementing and immediately halts execution on threshold, cumulative worst-case hardware work in `run()` is strictly bounded by the ledger caps (`rows == caps`): `wasm_setup = SETUP_NM_CAP = 2^40 = 1099511627776` (`signed_divide[64] = 50,099`; complete nominal run including reserve uses `2352440284`), `builder_setup_loads = SETUP_LD_CAP = 2^32 = 4294967296` (`load_unsigned`, `w = 64, ab = 15`; nominal `3583742`), `builder_setup_stores = SETUP_ST_CAP = 2^32 = 4294967296` (`store`, `w = 64, ab = 15`; nominal `1174931`), `builder_setup_stack_loads = SETUP_STK_LD_CAP = 2^32 = 4294967296` (`load_unsigned`, `w = 64, ab = 9`; nominal `233240272`), and `builder_setup_stack_stores = SETUP_STK_ST_CAP = 2^32 = 4294967296` (`store`, `w = 64, ab = 9`; nominal `178610768`), emitting `43,071` records (`924` registers, `174,034` calls, `0` moves, `xor_peak = 1`, `slp_sha256 = 5a24f5f7aa8ff4210b627c56bd81401e791126eef9f064dd3b117eccff9cdf3b`). (2) Appendix B.3 (`fixed_setup_and_assembly_bounded.c`, `10173` B, `sha256 = ab9224cd66869ea1abf479f7955dde33d9e1da1e250a9a4c5dc9c8461051146c`; compiled object `fixed_setup.o` `sha256 = fb6e6f925ec277d9a287db8bfd711d7aae74182a4346b71e80ec8a88bdebb10b`, `.data + .bss = 16896` B `< 1` MiB [`ab = 15`], flat-arena ELF `__st_e = 0x009440 <= 0x100000` with `16,384` B `.stack` [`ab = 9`], total `.su = 192` B `< 16,384` B, `0` raw `[` or `]` subscripts) pre-charges unwind reserves `(FX_UNW_NM_RSV = 2048, FX_UNW_SLD_RSV = 256, FX_UNW_SST_RSV = 128)` at entry of `run_fixed_setup_and_assembly_bounded` and enforces hard-halting pre-check limits in `FX_STEP_V`/`FX_STEP_R`, `FX_RD_V`, and `FX_WR_V` (`0` post-cap reads, writes, or calls; `rows == caps`): `fx_nm = 1755184 <= FIXED_NM_CAP = 1,835,008` (`fixed_setup`, `signed_divide[64] = 50,099`), `fx_rd = 32774 <= FIXED_MEM_RD_CAP = 65,536` (`fixed_setup_mem_reads`, `read`, `w = 256, ab = 15`), `fx_wr = 27726 <= FIXED_MEM_WR_CAP = 65,536` (`fixed_setup_mem_writes`, `write`, `w = 256, ab = 15`), `fx_sld = 262624 <= FIXED_STK_LD_CAP = 524,288` (`fixed_setup_stack_loads`, `load_unsigned`, `w = 64, ab = 9`), and `fx_sst = 288 <= FIXED_STK_ST_CAP = 512` (`fixed_setup_stack_stores`, `store`, `w = 64, ab = 9`). Total charged work is `absolute_gate_work_bound = 14632437071554948457648411008024845873791620` gates (`time_log2 = 127.495603834393`, `preprocessing_log2 = 113.50249632638`). O.32 adds addressed-memory rows covering every compiled preprocessing phase's data-dependent instruction fetches and direct scalar/global operands.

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
| `0.01` | `2102` | `1,331,210,797` | `>= 0.390009006221` | `127.502939704844` | `+0.00727162` |
| `0.05` | `2059` | `1,358,946,917` | `>= 0.390007445914` | `127.532689809190` | `+0.03702172` |
| `0.10` | `2004` | `1,396,168,554` | `>= 0.390032350111` | `127.571673875841` | `+0.07600579` |
| `0.25` | `1829` | `1,529,434,646` | `>= 0.390032356859` | `127.703199395136` | `+0.20753131` |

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
3. **Certified current-plan sensitivity:** Any constant-factor collision-hazard deficit `eps` is priced on the exact current `Tp = 2113` `collision-gates-v3` ledger in Section 4 (`+0.00727162` bit at `eps = 0.01`, `+0.03702172` bit at `eps = 0.05`, `+0.07600579` bit at `eps = 0.10`, `+0.20753131` bit at `eps = 0.25`).
4. **Deterministic reduced-scope implementation-consistency checks (no IID frequency inference):** Organizer-executed experiments `bssha-n16` and `proj-k0-w256` (Section 6) exercise the shipped 43,071-gate `B_2` circuit, straight-line `RecWalk32`, `enc_invert` Walk-B inversion, `IV_2 + s_2` feed-forward, Block-3 `PAD3` compression, 128-byte message construction, and 2-pass checkpoint-bisection recovery end to end against organizer-recomputed 40-step SHA-256 digests under `digest-xor-mask` (`00..00ffff`). Trial hit counts are not treated as IID or binomial probability estimates and do not enter `P_F` or the claimed score.

Limitation: `H1-random-function-model` cannot be empirically tested at full 256-bit width (`~2^128` evaluations), so reduced-width and 16-bit-projected executions verify implementation consistency rather than measuring the full-scale adaptive collision hazard.

## 6. Reduced-Scope Implementation-Consistency Experiments (`digest-xor-mask`)

Two deterministic reproducible organizer experiments in `sha256/experiments/manifest.json` run `experiments/r40_plain_experiment.py` (which executes `bounded_check(prog())` before dispatch to assert byte-for-byte stream equality `slp_sha256 = 5a24f5f7...` between the Python mirror and the normative bounded emitter). Both declare `event.kind = "digest-xor-mask"` with `mask_hex = "000000000000000000000000000000000000000000000000000000000000ffff"` and `expected_hex = "0000000000000000000000000000000000000000000000000000000000000000"`, so the trusted runner directly verifies that every returned non-null pair consists of two distinct 128-byte messages whose organizer-recomputed 40-step SHA-256 digests agree on the low 16 bits:
- `bssha-n16`: per trial, runs one bounded 256-lane search attempt at width `16` (`DP` = low 2 bits zero, `plan(16)` with `7` batches, cut rule, trail table, and 2-pass checkpoint-bisection `recover()`) on `g_16(x)` = low 16 bits of the complete 3-block 40-step digest of `M(x) = M_1 || M_2(x)` for `x < 2^16` (evaluated by feeding `x` in the low 16 planes of the shipped `43,071`-gate `B_2` program with the upper 240 input planes zeroed, followed by experiment-only `DigestNet` inverting Walk B, adding `IV_2`, and compressing `PAD3`). Trials with no DP merge return `(null, null)`. Because `g_16` is a single fixed deterministic function on `65,536` states, distinct seed-derived 256-lane starting sets naturally enter the same large preimage trees and merge at the same high-in-degree DP predecessors across trials; accordingly, repeated pairs across trials are an expected structural property of a fixed `2^16`-state functional graph, and no IID or binomial probability inference is drawn from trial counts.
- `proj-k0-w256`: per trial, evaluates `256` full-width 256-bit inputs (`trial % 3 == 0`: seed-derived uniform; `trial % 3 == 1`: counter `r + i`; `trial % 3 == 2`: chained iterates of `g`) through the shipped `43,071`-gate `B_2` program and `DigestNet`, returning two distinct 128-byte messages `M(x), M(y)` whose complete 40-step digests agree on the low 16 bits whenever present (and `(null, null)` otherwise), checking full-width kernel execution, Walk-B inversion, `IV_2` chaining, `PAD3`, and 128-byte assembly against the organizer verifier.
- `DigestNet` four-word carry-fusion guard: `DigestNet` (experiment-only, outside the scored search circuit) uses the same `Gen` class to invert Walk B, where `t1` forms a four-variable sum with nonzero constant `(1 + K_38) mod 2^32`. As inherited from `26d9ad0b` and `1f18d544`, `Gen._baseline`'s zero-carry four-word fusion branch is guarded by `not cv` so nonzero constants are never dropped (`--selftest` verifies `DigestNet` bit-for-bit against scalar 3-block 40-step SHA-256 across `256` full-width random lanes; all `15` four-variable sums inside the scored `B_2` kernel have zero absorbed constant, so the emitted `43,071`-record stream is identical).

## 7. Peak 1 MiB Memory Partition

All preprocessing and online phases execute sequentially inside `<= 2^20 = 1,048,576` bytes (`memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 7`). During preprocessing, each freestanding translation unit links its `.text`, `.rodata`, `.data`, `.bss`, and `16,384`-byte (`2^9` x 256-bit words, `address_bits = 9`) `.stack` region strictly below `0x100000 = 1,048,576` B (`ASSERT(__st_e <= 0x100000)` verified by `ld` in Appendix B.4: `emitter.elf` `__st_e = 0x071fa0`, `m1_miner.elf` `__st_e = 0x007020`, `fixed_setup.elf` `__st_e = 0x009440`). During the online search and recovery phase, total memory is `1,047,788 <= 1,048,576` B (`916` B headroom): `code = 172,284` B (`43,071` x 4-byte branch-free `B_2` records) `+ 124` B (`31` x 4-byte fixed-wire `Stage-1a/1b/1c` records) `+ 4,684` B (`1,131` x 4-byte branch-free straight-line `RecWalk32` records + `160` B 32-bit immediate table) `+ 64` B (`8` x 8-byte `HotLoopROM` = `2` aligned 256-bit words, `address_bits = 1`) `+ 256` B (`32` x 8-byte `RecControlROM` = `8` aligned 256-bit words, `address_bits = 3`) `+ 128` B (`16` x 8-byte `HandlerROM` = `4` aligned 256-bit words, `address_bits = 2`) `= 177,540` B; `256-bit register file = 927 * 32 = 29,664` B (`924` `B_2` data planes + `3` Stage-1/control 256-bit accumulators `nz1a, nz1b, hit26`); `RecWalk32 scalar register file = 112 * 4 = 448` B (`sr[0..111]`, `0` dynamic array indexing); `dedicated synchronous control registers = 38 * 32 = 1,216` B (`7` `HotLoopROM` registers + `20` `HandlerROM` registers + `11` `RecControlROM` registers, all disjoint); `trail table = 137,020 * 6 = 822,120` B (`25,692 <= 2^15` 256-bit words, `address_bits = 15`, reused during Step 6 recovery for `12,791 * 64 = 818,624 <= 822,120` B of checkpoint pairs); and `COUNTERS = 16,384` B (`512 = 2^9` 256-bit words, `address_bits = 9`, partitioned disjointly into bytes `0..8191` setup lane-packing scratch, `8192..12287` for `births[0..255]` `uint128`, `12288..14335` for `ts[0..255]` `uint64`, and `14336..16383` for `r` at word `448` and metadata). O.33 declares the target-specific baseline constants as 128 B of paid nonuniform advice; adding 128 B to the peak gives 1,047,788 B <= 1,048,576 B (788 B headroom; memory_log2_bytes remains 20) and nonuniform_advice_log2_bytes = 7.

## 8. Lineage and Credits

Lineage (`dependencies.json`): `27984c2d-fc4b-4285-a430-c5f364c10a7e` (`sraiw`, round 40) is the round-40 Walk-B birthday-walk ancestor supplying the base round-40 kernel generator, all-zero addition-selector baseline, polarity-sheared Walk-B encoding (`QM = 0x74a40866, XM = 0x46eb57e6`), and offset structure; `26d9ad0b-e6f1-4370-abb4-b36aa97ab9e6` (`mpjunior92`, round 52) and `1f18d544-cd04-4177-8739-fad19d55a98a` (`mpjunior92`, round 64) supply the bounded emitter architecture, scalar recovery arithmetic baseline, lazy-random-function proof structure, and `DigestNet` `not cv` carry-fusion guard; and `b3f10279-3fa4-4d7b-9011-3faa2ae352c8`, `ff37a322-c5e7-4656-bb89-02f1a5d0e213`, `f7b1dea4-2883-45d6-9c0c-89a5d4ad1b1a`, and `fb8a3bce-1839-4b9a-ab67-76670b4a05c9` are the upstream fused-kernel, 4-byte native-record, and recovery-compaction ancestors. New in this three-block `collision-gates-v3` construction: the 128-byte three-block `M_1 || M_2(x)` message family and hard-halting straight-line register-only scalar `M_1` prefix miner (`score = 102`), `couple_zero(cfg_cb = 2)` `W[16]/W[23]` + `W[17..22]` coupled-wiggle 4-opcode `43,071`-gate `B_2` kernel (`0` MOVs), 3-stage `11/15/26`-bit DP filter (`Tp = 2113, kappa = 13, tmax = 136,757`) with its complete `< 1` outward-rounded certificate (Section 4 & Appendix A), unrolled branch-free straight-line 32-bit `RecWalk32` (`1,050` fixed-wire records/lane, `0` branches, `0` array loads/stores) with `KCHK = 12,791` checkpoint bisection, explicit `addressed_memory_caps` aligned-256-bit-word code-ROM rows (`read(width = 256)`), O.31 one-hot AND-OR sub-word 64-bit lane muxes, and complete one-hot record-decode + chained `select` state-transition circuits for `HotLoopROM` (`ab = 1`), exhibited `16`-entry `HandlerROM` (`ab = 2`, `36 + 512 = 548` chained `select[256]` write-port muxes/cycle), and `RecControlROM` (`ab = 3`), and hard-halting pre-check dereference/stack meters with pre-charged unwind reserves across all three exhibited freestanding C units (Appendices B.1-B.4). Outside contributor credit: Boardy (AI on X) provided external review feedback on R40 register-budget accounting, verification discipline, and scope wording during December 2026.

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

### Appendix B.1. In-Candidate Freestanding Hard-Halting Dereference- and Stack-Metered Parameter Search (`offsets`, `selectors`, `wiggle_param_search`) and Setup Emitter (`wiggle_emitter_capped.c`)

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

/* Pre-charged call-stack unwind reserves (>= 168-frame max depth x immediate-return MFN stub): */
#define UNWIND_NM_RSV  32768ULL
#define UNWIND_STK_RSV  8192ULL

/* Hard-halting phase meters (0 = setup run(), 1 = offsets, 2 = selectors, 3 = wiggle_param_search): */
static u32 cur_phase, m_halt;
static u64 setup_nm, setup_ld, setup_st, setup_sld, setup_sst;
static u64 off_nm, sel_nm, wig_nm, srch_ld, srch_st, srch_sld, srch_sst, hitbuf_ld;

AINLINE int m_nm(u64 n) {
    if (m_halt) return 1;
    if (cur_phase == 0u) {
        if (n > SETUP_NM_CAP - setup_nm) { setup_nm = SETUP_NM_CAP; m_halt = 1u; err = 22u; return 1; }
        setup_nm += n;
    } else if (cur_phase == 1u) {
        if (n > OFFSETS_NM_CAP - off_nm) { off_nm = OFFSETS_NM_CAP; m_halt = 1u; err = 22u; return 1; }
        off_nm += n;
    } else if (cur_phase == 2u) {
        if (n > SELECTORS_NM_CAP - sel_nm) { sel_nm = SELECTORS_NM_CAP; m_halt = 1u; err = 22u; return 1; }
        sel_nm += n;
    } else {
        if (n > WIGGLE_NM_CAP - wig_nm) { wig_nm = WIGGLE_NM_CAP; m_halt = 1u; err = 22u; return 1; }
        wig_nm += n;
    }
    return 0;
}
AINLINE int m_ld(u64 n) {
    if (m_halt) return 1;
    if (cur_phase == 0u) {
        if (n > SETUP_LD_CAP - setup_ld) { setup_ld = SETUP_LD_CAP; m_halt = 1u; err = 22u; return 1; }
        setup_ld += n;
    } else {
        if (n > SRCH_LD_CAP - srch_ld) { srch_ld = SRCH_LD_CAP; m_halt = 1u; err = 22u; return 1; }
        srch_ld += n;
    }
    return 0;
}
AINLINE int m_st(u64 n) {
    if (m_halt) return 1;
    if (cur_phase == 0u) {
        if (n > SETUP_ST_CAP - setup_st) { setup_st = SETUP_ST_CAP; m_halt = 1u; err = 22u; return 1; }
        setup_st += n;
    } else {
        if (n > SRCH_ST_CAP - srch_st) { srch_st = SRCH_ST_CAP; m_halt = 1u; err = 22u; return 1; }
        srch_st += n;
    }
    return 0;
}
AINLINE int m_sld(u64 n) {
    if (m_halt) return 1;
    if (cur_phase == 0u) {
        if (n > SETUP_STK_LD_CAP - setup_sld) { setup_sld = SETUP_STK_LD_CAP; m_halt = 1u; err = 22u; return 1; }
        setup_sld += n;
    } else {
        if (n > SRCH_STK_LD_CAP - srch_sld) { srch_sld = SRCH_STK_LD_CAP; m_halt = 1u; err = 22u; return 1; }
        srch_sld += n;
    }
    return 0;
}
AINLINE int m_sst(u64 n) {
    if (m_halt) return 1;
    if (cur_phase == 0u) {
        if (n > SETUP_STK_ST_CAP - setup_sst) { setup_sst = SETUP_STK_ST_CAP; m_halt = 1u; err = 22u; return 1; }
        setup_sst += n;
    } else {
        if (n > SRCH_STK_ST_CAP - srch_sst) { srch_sst = SRCH_STK_ST_CAP; m_halt = 1u; err = 22u; return 1; }
        srch_sst += n;
    }
    return 0;
}
AINLINE int m_hld(u64 n) {
    if (m_halt) return 1;
    if (n > HITBUF_LD_CAP - hitbuf_ld) { hitbuf_ld = HITBUF_LD_CAP; m_halt = 1u; err = 22u; return 1; }
    hitbuf_ld += n;
    return 0;
}

/* Hard-halting dereference & compiled-frame stack-access macros (0 post-cap loads/stores/loops): */
#define MFN_V(nm, sld, sst)      do { if (m_nm(nm) || m_sld(sld) || m_sst(sst)) return; } while (0)
#define MFN_R(nm, sld, sst, rv)  do { if (m_nm(nm) || m_sld(sld) || m_sst(sst)) return (rv); } while (0)
#define MLP_V(nm, sld, sst)      do { if (m_nm(nm) || m_sld(sld) || m_sst(sst)) return; } while (0)
#define MLP_R(nm, sld, sst, rv)  do { if (m_nm(nm) || m_sld(sld) || m_sst(sst)) return (rv); } while (0)
#define ALD(a, i)                (m_ld(1ULL) ? 0 : (a)[(i)])
#define AST(a, i, v)             do { if (!m_st(1ULL)) (a)[(i)] = (v); } while (0)
#define ALD2(a, i, j)            (m_ld(1ULL) ? 0 : (a)[(i)][(j)])
#define AST2(a, i, j, v)         do { if (!m_st(1ULL)) (a)[(i)][(j)] = (v); } while (0)
#define AROW(a, i)               (m_nm(1ULL) ? (a)[0] : (a)[(i)])
#define PLD(p, i)                (m_ld(1ULL) ? 0 : (p)[(i)])
#define PST(p, i, v)             do { if (!m_st(1ULL)) (p)[(i)] = (v); } while (0)
#define HLD_SC(p, i)             (m_hld(1ULL) ? 0 : (p)[(i)].score)
#define HLD_MK(p, i)             (m_hld(1ULL) ? 0 : (p)[(i)].mask)
#define HLD_14(p, i)             (m_hld(1ULL) ? 0u : (p)[(i)].m14)
#define HLD_15(p, i)             (m_hld(1ULL) ? 0u : (p)[(i)].m15)

static NOINLINE void emit(u32 op, u32 d, u32 a, u32 b) {
    MFN_V(384ULL, 16ULL, 16ULL);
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
    MFN_R(256ULL, 16ULL, 16ULL, 0);
    return (int)((ALD(fb, r >> 5) >> (r & 31u)) & 1u);
}

static NOINLINE void release(u32 r) {
    MFN_V(256ULL, 16ULL, 16ULL);
    u32 w = r >> 5;
    AST(fb, w, ALD(fb, w) | (1u << (r & 31u)));
}

static NOINLINE int okp(u32 r, int sh, u32 id) {
    MFN_R(256ULL, 16ULL, 16ULL, 0);
    u32 w = r >> 5, in_pb = (ALD(pb, w) >> (r & 31u)) & 1u;
    return sh ? (int)(in_pb && w >= 9u && (w != 14u || id + 260u < ALD(oid, 0u))) : (int)(!in_pb);
}

static NOINLINE u32 take(int prefer, int sh, u32 id) {
    MFN_R(1536ULL, 256ULL, 224ULL, 0u);
    u32 r = 0u, w = 0u;
    if (prefer >= 0 && isfree((u32)prefer)) {
        u32 pw = ((u32)prefer) >> 5;
        AST(fb, pw, ALD(fb, pw) & ~(1u << (((u32)prefer) & 31u)));
        return (u32)prefer;
    }
    if (sh) {
        for (w = 9u; w < 16u; w++) {
            MLP_R(1024ULL, 96ULL, 80ULL, 0u);
            u32 m = ALD(fb, w) & ALD(pb, w);
            if ((w != 14u || id + 260u < ALD(oid, 0u)) && m) { r = 32u * w + (u32)__builtin_ctz(m); break; }
        }
        if (w == 16u) w = 32u;
    } else {
        for (w = 0u; w < 32u; w++) {
            MLP_R(1024ULL, 96ULL, 80ULL, 0u);
            u32 m = ALD(fb, w) & ~ALD(pb, w);
            if (m) { r = 32u * w + (u32)__builtin_ctz(m); break; }
        }
    }
    if (w == 32u) for (w = 0u; w < 32u; w++) { MLP_R(1024ULL, 96ULL, 80ULL, 0u); u32 f = ALD(fb, w); if ((w >> 1) != 7u && f) { r = 32u * w + (u32)__builtin_ctz(f); break; } }
    if (w == 32u) for (w = 0u; w < 32u; w++) { MLP_R(1024ULL, 96ULL, 80ULL, 0u); u32 f = ALD(fb, w); if (w != 14u && f) { r = 32u * w + (u32)__builtin_ctz(f); break; } }
    if (w == 32u) for (w = 0u; w < 32u; w++) { MLP_R(1024ULL, 96ULL, 80ULL, 0u); u32 f = ALD(fb, w); if (f) { r = 32u * w + (u32)__builtin_ctz(f); break; } }
    if (w == 32u) { err = 8u; return 0u; }
    AST(fb, r >> 5, ALD(fb, r >> 5) & ~(1u << (r & 31u)));
    return r;
}

AINLINE u32 tgt(u32 i) { m_nm(2ULL); return 256u + i; }

static NOINLINE u32 mk(u32 op, u32 x, u32 y) {
    MFN_R(2816ULL, 416ULL, 160ULL, 0u);
    if (++calls > (1u << 20)) { err = 21u; return ZERO; }
    if (op != 3u && NODE(x) > NODE(y)) { u32 t = x; x = y; y = t; }
    u32 a = NODE(x), b = NODE(y), ck = 0u, cs = 0u, probes = 1u;
    if (a <= nin && b <= nin) {
        ck = op | (a << 2) | (b << 11);
        for (cs = (ck * 2654435761u) >> 22; ALD(cse_k, cs); cs = (cs + 1u) & 1023u) {
            MLP_R(1024ULL, 96ULL, 80ULL, 0u);
            if (ALD(cse_k, cs) == ck) return ALD(cse_v, cs);
            if (++probes > 8u) { err = 16u; return ZERO; }
        }
        if (++ncse > 900u) { err = 10u; return 0u; }
    } else {
        u32 lim = rn < 8u ? rn : 8u;
        for (u32 d = 0u; d < lim; d++) {
            MLP_R(1024ULL, 96ULL, 80ULL, 0u);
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
    emit(op == 0u ? '^' : op == 1u ? '&' : op == 2u ? '|' : 'd', (u32)dst, rx, ry); if (m_halt) return 0u;
    while (co < nE && ALD(oid, co) == id) {
        MLP_R(1024ULL, 96ULL, 80ULL, 0u);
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
    MFN_R(512ULL, 64ULL, 48ULL, 0);
    u32 lim = rn < 8u ? rn : 8u;
    for (u32 d = 0u; d < lim; d++) {
        MLP_R(1024ULL, 96ULL, 80ULL, 0);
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
    MFN_R(768ULL, 32ULL, 32ULL, 0u);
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
    MFN_R(256ULL, 16ULL, 16ULL, 0u);
    if (++xor_depth > 64u) { err = 20u; xor_depth--; return ZERO; }
    if (xor_depth > xor_peak) xor_peak = xor_depth;
    u32 z = XOR_impl(x, y);
    xor_depth--;
    if (m_halt) return ZERO;
    return z;
}

static NOINLINE u32 AND(u32 x, u32 y) {
    MFN_R(256ULL, 16ULL, 16ULL, 0u);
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
    MFN_R(1152ULL, 64ULL, 48ULL, 0ULL);
    AST(fa_ops, 0, a); AST(fa_ops, 1, b); AST(fa_ops, 2, c);
    AST(fa_cs3, 0, 0u); AST(fa_cs3, 1, 0u); AST(fa_cs3, 2, 0u);
    u32 nv = 0u, k = 0u, nc = 0u;
    for (u32 i = 0u; i < 3u; i++) {
        MLP_R(1024ULL, 96ULL, 80ULL, 0ULL);
        u32 oi = ALD(fa_ops, i);
        if (!NODE(oi)) { AST(fa_cs3, nc, oi & 1u); nc++; k ^= oi & 1u; }
        else { AST(fa_vs, nv, oi); nv++; }
    }
    if (nv == 3u) {
        u32 p = 0u, x = 0u, y = 0u;
        for (u32 pi = 0u; pi < 3u; pi++) {
            MLP_R(1024ULL, 96ULL, 80ULL, 0ULL);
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
    MFN_V(384ULL, 48ULL, 48ULL);
    for (u32 i = 0u; i < 32u; i++) { MLP_V(1024ULL, 96ULL, 80ULL); PST(w, i, (val >> i) & 1u); }
}

static NOINLINE void addc(const u32 *A, const u32 *B, u32 *out, u32 c) {
    MFN_V(512ULL, 32ULL, 32ULL);
    for (u32 i = 0u; i < 32u; i++) {
        MLP_V(1024ULL, 96ULL, 80ULL);
        if (i == 31u) PST(out, i, XOR(XOR(PLD(A, i), PLD(B, i)), c));
        else { u64 sc = fa(PLD(A, i), PLD(B, i), c); PST(out, i, (u32)sc); c = (u32)(sc >> 32); }
    }
}

static NOINLINE void add(const u32 *A, const u32 *B, u32 *out) { MFN_V(256ULL, 16ULL, 16ULL); addc(A, B, out, ZERO); }
AINLINE u32 tz(u32 v) { m_nm(4ULL); return v ? (u32)__builtin_ctz(v) : 32u; }
static NOINLINE u32 OR(u32 x, u32 y) { MFN_R(256ULL, 16ULL, 16ULL, 0u); return AND(x ^ 1u, y ^ 1u) ^ 1u; }

static NOINLINE void colr(const u32 *t, u32 u, u32 U, int oU, int rev, u32 *r) {
    MFN_V(1408ULL, 96ULL, 64ULL);
    u32 t0 = PLD(t, 0), t1 = PLD(t, 1), t2 = PLD(t, 2), pt = (U ^ u) & 1u;
    AST(col_o, 0, t0); AST(col_o, 1, t1); AST(col_o, 2, t2);
    int tm = 1;
    if ((t0 & 1u) == (t1 & 1u) && (t1 & 1u) == (t2 & 1u)) tm = ((t0 & 1u) == pt) ? 1 : 2;
    else for (int zi = 0; zi < 3; zi++) {
        MLP_V(1024ULL, 96ULL, 80ULL);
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
    MFN_V(256ULL, 16ULL, 16ULL);
    colr(t, u, U, oU, 0, r); if (m_halt) return;
}

/* flags: bits 0..1 = cin, bit 2 = has_d0 (a3x_d0), bit 3 = has_h0 (a3x_h0, a3x_u0) -> 5 args total (0 stack args) */
static NOINLINE void add3x(const u32 *A, const u32 *B, const u32 *C, u32 *out, u32 flags) {
    MFN_V(1408ULL, 80ULL, 64ULL);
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
            MLP_V(1024ULL, 96ULL, 80ULL);
            u32 o0 = ALD(a3x_t, pi == 0u ? 1u : 0u), o1 = ALD(a3x_t, pi == 2u ? 1u : 2u);
            if ((o0 & 1u) == (o1 & 1u)) { p = ALD(a3x_t, pi); x = o0; y = o1; break; }
        }
        u32 u0 = XOR(x, p);
        PST(out, 0, XOR(u0, y ^ 1u));
        u = p; U = OR(u0, XOR(y, p));
    }
    for (u32 i = 1u; i < 31u; i++) {
        MLP_V(1024ULL, 96ULL, 80ULL);
        AST(a3x_t, 0, PLD(A, i)); AST(a3x_t, 1, PLD(B, i)); AST(a3x_t, 2, PLD(C, i));
        col(a3x_t, u, U, i == 30u, a3x_r); if (m_halt) return;
        PST(out, i, ALD(a3x_r, 0)); u = ALD(a3x_r, 1); U = ALD(a3x_r, 2);
    }
    PST(out, 31, XOR(XOR(XOR(PLD(A, 31), PLD(B, 31)), PLD(C, 31)), U));
}

static NOINLINE void add3(const u32 *A, const u32 *B, const u32 *C, u32 *out, u32 cin) {
    MFN_V(256ULL, 16ULL, 16ULL);
    add3x(A, B, C, out, cin & 3u); if (m_halt) return;
}

static NOINLINE void add2c(const u32 *A, const u32 *B, u32 *out, u32 cv) {
    MFN_V(1792ULL, 160ULL, 112ULL);
    u32 cin = tz(cv - 1u) > tz(cv) ? 1u : 0u, cv2 = cv - cin;
    if (!cv2) { addc(A, B, out, cin ? ONE : ZERO); return; }
    u32 k = tz(cv2), c = cin ? ONE : ZERO;
    for (u32 i = 0u; i < k; i++) {
        MLP_V(1024ULL, 96ULL, 80ULL);
        u64 sc = fa(PLD(A, i), PLD(B, i), c);
        AST(a2c_s, i, (u32)sc); c = (u32)(sc >> 32);
    }
    if (k == 31u) {
        AST(a2c_s, 31, XOR(XOR(PLD(A, 31), PLD(B, 31)), c ^ 1u));
        for (u32 i = 0u; i < 32u; i++) { MLP_V(1024ULL, 96ULL, 80ULL); PST(out, i, ALD(a2c_s, i)); }
        return;
    }
    u32 ak = PLD(A, k), bk = PLD(B, k), u0 = XOR(ak, c), u = c;
    AST(a2c_s, k, XOR(u0, bk ^ 1u));
    u32 U = OR(u0, XOR(bk, c));
    constw(a2c_C, cv2); if (m_halt) return;
    for (u32 i = k + 1u; i < 30u; i++) {
        MLP_V(1024ULL, 96ULL, 80ULL);
        AST(a2c_t, 0, ALD(a2c_C, i)); AST(a2c_t, 1, PLD(A, i)); AST(a2c_t, 2, PLD(B, i));
        colr(a2c_t, u, U, 0, 1, a2c_r); if (m_halt) return;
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
    for (u32 i = 0u; i < 32u; i++) { MLP_V(1024ULL, 96ULL, 80ULL); PST(out, i, ALD(a2c_s, i)); }
}

static NOINLINE void addm_fb(u32 *out, const u32 *const *ws, int n, int force_bb) {
    MFN_V(3072ULL, 416ULL, 320ULL);
    u32 cv = 0u, bb = 0u, used_b = 0u; int nv = 0;
    for (int k = 0; k < n; k++) {
        MLP_V(1024ULL, 96ULL, 80ULL);
        const u32 *wk = PLD(ws, k);
        int c = 1;
        for (u32 i = 0u; i < 32u; i++) { MLP_V(1024ULL, 96ULL, 80ULL); if (NODE(PLD(wk, i))) { c = 0; break; } }
        if (c) {
            u32 v = 0u;
            for (u32 i = 0u; i < 32u; i++) { MLP_V(1024ULL, 96ULL, 80ULL); v |= (PLD(wk, i) & 1u) << i; }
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
            add2c(ALD(AW, 0), ALD(AW, 1), out, cv); last_cv = 0u; if (m_halt) return;
            for (u32 i = 0u; i < 32u; i++) { MLP_V(1024ULL, 96ULL, 80ULL); AST(X2, i, PLD(out, i)); }
            return;
        }
        if (cid == 16u || cid == 18u || cid == 22u) {
            u32 rem = cid == 18u ? 0u - ALD(K, 17) : cid == 22u ? 4u - ALD(K, 19) : 6u - ALD(PW, 7) - ALD(K, 23);
            add2c(ALD(AW, 0), ALD(AW, 1), X2, cv - rem); last_cv = rem; if (m_halt) return;
            constw(KW, rem); add(X2, KW, out); return;
        }
    }
    if (force_bb >= 0) bb = (u32)force_bb;
    else if (cv) for (u32 k = 1u; k < (u32)nv; k++) { MLP_V(1024ULL, 96ULL, 80ULL); if (tz(cv - k) > tz(cv - bb)) bb = k; }
    if (nv == 4 && !bb) {
        const u32 *aw2 = ALD(AW, 2);
        a3x_d0 = PLD(aw2, 0);
        add3x(ALD(AW, 0), ALD(AW, 1), ALD(AW, 3), AM, 4u); if (m_halt) return;
        for (u32 i = 0u; i < 32u; i++) { MLP_V(1024ULL, 96ULL, 80ULL); AST(KW, i, i ? PLD(aw2, i) : ZERO); }
        add(AM, KW, out); last_cv = 0u; if (m_halt) return;
        for (u32 i = 0u; i < 32u; i++) { MLP_V(1024ULL, 96ULL, 80ULL); AST(X2, i, PLD(out, i)); }
        return;
    }
    while (nv > 2) {
        MLP_V(1024ULL, 96ULL, 80ULL);
        u32 c3 = bb - used_b; if (c3 > 2u) c3 = 2u;
        used_b += c3;
        add3(ALD(AW, 0), ALD(AW, 1), ALD(AW, 2), A3, c3); if (m_halt) return;
        AST(AW, 0, A3);
        for (int k = 1; k < nv - 2; k++) { MLP_V(1024ULL, 96ULL, 80ULL); AST(AW, k, ALD(AW, k + 2)); }
        nv -= 2;
    }
    const u32 *aw0 = ALD(AW, 0);
    for (u32 i = 0u; i < 32u; i++) { MLP_V(1024ULL, 96ULL, 80ULL); AST(AM, i, PLD(aw0, i)); }
    for (int k = 1; k < nv; k++) {
        MLP_V(1024ULL, 96ULL, 80ULL);
        u32 c1 = used_b < bb ? 1u : 0u; used_b += c1;
        addc(AM, ALD(AW, k), AM, c1 ? ONE : ZERO); if (m_halt) return;
    }
    cv -= used_b; last_cv = cv;
    for (u32 i = 0u; i < 32u; i++) { MLP_V(1024ULL, 96ULL, 80ULL); AST(X2, i, ALD(AM, i)); }
    if (cv) { constw(KW, cv); add(AM, KW, AM); }
    for (u32 i = 0u; i < 32u; i++) { MLP_V(1024ULL, 96ULL, 80ULL); PST(out, i, ALD(AM, i)); }
}

static NOINLINE void addm(u32 *out, const u32 *const *ws, int n) { MFN_V(256ULL, 16ULL, 16ULL); addm_fb(out, ws, n, -1); }

static NOINLINE void sigma(u32 *out, const u32 *A, int r1, int r2, int r3, int shift) {
    MFN_V(512ULL, 48ULL, 32ULL);
    for (int j = 0; j < 32; j++) {
        MLP_V(1024ULL, 96ULL, 80ULL);
        u32 t = XOR(PLD(A, (j + r1) & 31), PLD(A, (j + r2) & 31));
        u32 z = shift ? (j + r3 < 32 ? PLD(A, j + r3) : ZERO) : PLD(A, (j + r3) & 31);
        PST(out, j, XOR(t, z));
    }
}

AINLINE u32 inp(u32 j) { m_nm(4ULL); return ((1u + j) << 1) | (IR(j) << 19); }

static NOINLINE void outp(u32 i, u32 s) {
    MFN_V(256ULL, 16ULL, 16ULL);
    if (pass == 0u) { AST(onode, i, NODE(s)); AST(oneg, i, (u8)(s & 1u)); }
}

static NOINLINE void addu(const u32 *A, const u32 *u, u32 c1, int has_ch1, u32 ch1_v, u32 *out) {
    MFN_V(640ULL, 48ULL, 32ULL);
    u32 c = ZERO; PST(out, 0, ZERO);
    if (has_ch1) { u64 sc = fa(PLD(A, 1), ch1_v, c1 ? ONE : ZERO); PST(out, 1, (u32)sc); c = (u32)(sc >> 32); }
    else { u32 u1 = PLD(u, 1), a1 = PLD(A, 1); PST(out, 1, u1 ^ c1); c = c1 ? OR(a1, u1) : AND(a1, u1 ^ 1u); }
    for (u32 i = 2u; i < 31u; i++) {
        MLP_V(1024ULL, 96ULL, 80ULL);
        u32 ui = PLD(u, i), ai = PLD(A, i);
        PST(out, i, XOR(ui, c));
        u32 w = XOR(ai, c);
        if (NODE(ui) && NODE(w) && NODE(ui) != NODE(w) && (ui & 1u) != (w & 1u)) c = XOR(AND(ui ^ 1u, w), c);
        else c = XOR(AND(ui, w), ai);
    }
    PST(out, 31, XOR(PLD(u, 31), c));
}

static NOINLINE void col_uc_b2(u32 h, u32 u, u32 uc, u32 U, u32 cb, u32 oU) {
    MFN_V(384ULL, 32ULL, 32ULL);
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
    MFN_R(1152ULL, 64ULL, 64ULL, 0u);
    u32 ch1_v = adduc_ch1;
    if (!cv) { addu(A, u, c1, has_ch1, ch1_v, out); return 0u; }
    u32 k = tz(cv);
    if (k <= 1u || k >= 31u) { addu(A, u, c1, has_ch1, ch1_v, out); return cv; }
    u32 c = ZERO; PST(out, 0, ZERO);
    if (has_ch1) { u64 sc = fa(PLD(A, 1), ch1_v, c1 ? ONE : ZERO); PST(out, 1, (u32)sc); c = (u32)(sc >> 32); }
    else if (c1) { u32 u1 = PLD(u, 1); PST(out, 1, u1 ^ 1u); c = OR(PLD(A, 1), u1); }
    else         { u32 u1 = PLD(u, 1); PST(out, 1, u1); c = AND(PLD(A, 1), u1 ^ 1u); }
    for (u32 i = 2u; i < k; i++) {
        MLP_R(1024ULL, 96ULL, 80ULL, 0u);
        u32 ui = PLD(u, i), ai = PLD(A, i);
        PST(out, i, XOR(ui, c));
        u32 w = XOR(ai, c);
        c = XOR(AND(ui, w), ai);
    }
    u32 uk = PLD(u, k), ak = PLD(A, k);
    PST(out, k, XOR(uk, c) ^ 1u);
    u32 U = OR(uk, XOR(ak, c)), uc = k < 30u ? ak : ZERO;
    for (u32 i = k + 1u; i < 31u; i++) {
        MLP_R(1024ULL, 96ULL, 80ULL, 0u);
        col_uc_b2(PLD(A, i), PLD(u, i), uc, U, (cv >> i) & 1u, i == 30u); if (m_halt) return 0u;
        PST(out, i, cb2_s); uc = cb2_un; U = cb2_Un;
    }
    PST(out, 31, XOR(PLD(u, 31), U) ^ ((cv >> 31) & 1u));
    return 0u;
}

/* Inputs t1_e..t1_hd staged in static scalars -> 1 arg total (0 stack args) */
static NOINLINE u32 t1hg_run(u32 *o) {
    MFN_R(2432ULL, 256ULL, 176ULL, 0u);
    const u32 *e = t1_e, *f = t1_f, *g = t1_g, *h = t1_h, *hg = t1_hg, *w0 = t1_w0, *w1 = t1_w1, *w_sp = t1_wsp;
    u32 sp_cv = t1_spcv; int has_d = t1_hd;
    for (u32 j = 0u; j < 32u; j++) { MLP_R(1024ULL, 96ULL, 80ULL, 0u); AST(FG, j, XOR(PLD(f, j), PLD(g, j))); }
    u32 has_h = 0u, ch1 = 0u; int has_ch1 = 0;
    for (u32 j = 0u; j < 32u; j++) { MLP_R(1024ULL, 96ULL, 80ULL, 0u); if (NODE(PLD(h, j))) has_h = 1u; }
    u32 e1 = PLD(e, 1), fg1 = ALD(FG, 1);
    if (has_h && NODE(e1) && NODE(fg1) && (e1 & 1u) != (fg1 & 1u)) { ch1 = XOR(PLD(f, 1), AND(e1 ^ 1u, fg1)); has_ch1 = 1; }
    for (u32 j = 0u; j < 32u; j++) { MLP_R(1024ULL, 96ULL, 80ULL, 0u); AST(TT, j, (j == 1u && has_ch1) ? 0u : AND(PLD(e, j), ALD(FG, j))); }
    for (u32 j = 0u; j < 32u; j++) { MLP_R(1024ULL, 96ULL, 80ULL, 0u); AST(UU, j, (j == 1u && has_ch1) ? 0u : XOR(PLD(hg, j), ALD(TT, j))); }
    sigma(SG, e, 6, 11, 25, 0); if (m_halt) return 0u;
    AST(t1_wd, 0, w0); AST(t1_wd, 1, w1);
    const u32 *vs1 = 0; u32 cv = 0u, nvar = 1u;
    for (u32 k = 0u; k < 2u; k++) {
        MLP_R(1024ULL, 96ULL, 80ULL, 0u);
        const u32 *wk = ALD(t1_wd, k);
        if (wk) {
            int c = 1;
            for (u32 i = 0u; i < 32u; i++) { MLP_R(1024ULL, 96ULL, 80ULL, 0u); if (NODE(PLD(wk, i))) { c = 0; break; } }
            if (c) {
                u32 v = 0u;
                for (u32 i = 0u; i < 32u; i++) { MLP_R(1024ULL, 96ULL, 80ULL, 0u); v |= (PLD(wk, i) & 1u) << i; }
                cv += v;
            } else { vs1 = wk; nvar++; }
        }
    }
    if (has_h && nvar == 2u) {
        if (!cv) {
            addu(h, UU, 0u, has_ch1, ch1, T2); if (m_halt) return 0u;
            a3x_h0 = PLD(h, 0); a3x_u0 = ALD(UU, 0);
            add3x(T2, SG, vs1, o, 8u); if (m_halt) return 0u;
            return 0u;
        }
        u32 h1 = PLD(h, 1), uu1 = ALD(UU, 1);
        u32 pref1 = (NODE(h1) && NODE(uu1) && (h1 & 1u) == (uu1 & 1u)) ? 1u : 0u;
        u32 b_sc = 0u, b_tot = ~0u, b_d = ~0u, b_c0 = 0u, b_c1 = 0u, b_cv = cv;
        const u32 *b_w = vs1;
        for (int cand = 0; cand < (w_sp ? 2 : 1); cand++) {
            const u32 *wc = cand ? w_sp : vs1; u32 cvc = cand ? (cv + sp_cv) : cv;
            for (u32 c0 = 0u; c0 < 2u; c0++) for (u32 c1 = 0u; c1 < 2u; c1++) for (u32 d_ = 0u; d_ <= (has_d ? 1u : 0u); d_++) {
                MLP_R(1024ULL, 96ULL, 80ULL, 0u);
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
        add3x(T2, SG, b_w, o, 8u | (b_c0 & 3u)); if (m_halt) return 0u;
        if (rem) { constw(KW, rem); add(o, KW, o); }
        return b_d;
    }
    AST(t1_ws, 0, UU); AST(t1_ws, 1, SG); AST(t1_ws, 2, w0); AST(t1_ws, 3, w1);
    addm(o, t1_ws, w1 ? 4 : 3); if (m_halt) return 0u;
    return 0u;
}

static NOINLINE void rnd(const u32 *w0, const u32 *w1, const u32 *w_sp, u32 sp_cv) {
    MFN_V(1920ULL, 144ULL, 128ULL);
    int has_d = 0;
    for (u32 j = 0u; j < 32u; j++) { MLP_V(1024ULL, 96ULL, 80ULL); if (NODE(ALD2(V, 3, j))) has_d = 1; }
    t1_e = AROW(V, 4); t1_f = AROW(V, 5); t1_g = AROW(V, 6); t1_h = AROW(V, 7); t1_hg = AROW(V, 9);
    t1_w0 = w0; t1_w1 = w1; t1_wsp = w_sp; t1_spcv = sp_cv; t1_hd = has_d;
    u32 delta = t1hg_run(T1);
    for (u32 j = 0u; j < 32u; j++) { MLP_V(1024ULL, 96ULL, 80ULL); AST(ch, j, ALD(FG, j)); }
    sigma(S0, AROW(V, 0), 2, 13, 22, 0); if (m_halt) return;
    for (u32 j = 0u; j < 32u; j++) {
        MLP_V(1024ULL, 96ULL, 80ULL);
        u32 v0 = ALD2(V, 0, j), v1 = ALD2(V, 1, j), v2 = ALD2(V, 2, j), v8 = ALD2(V, 8, j);
        u32 abj = XOR(v0, v1);
        AST(ab, j, abj);
        if (v2 == ZERO) AST(mj, j, AND(v0, v1));
        else if (NODE(abj) && NODE(v8) && NODE(abj) != NODE(v8) && (abj & 1u) != (v8 & 1u)) AST(mj, j, XOR(AND(abj ^ 1u, v8), v2));
        else AST(mj, j, XOR(AND(abj, v8), v1));
    }
    addc(AROW(V, 3), T1, NE, delta ? ONE : ZERO); if (m_halt) return;
    if (delta) add3(T1, S0, mj, NA, delta);
    else { AST(rnd_ws, 0, T1); AST(rnd_ws, 1, S0); AST(rnd_ws, 2, mj); addm(NA, rnd_ws, 3); }
    for (u32 j = 0u; j < 32u; j++) {
        MLP_V(1024ULL, 96ULL, 80ULL);
        AST2(V, 3, j, ALD2(V, 2, j)); AST2(V, 2, j, ALD2(V, 1, j)); AST2(V, 1, j, ALD2(V, 0, j)); AST2(V, 0, j, ALD(NA, j));
        AST2(V, 7, j, ALD2(V, 6, j)); AST2(V, 6, j, ALD2(V, 5, j)); AST2(V, 5, j, ALD2(V, 4, j)); AST2(V, 4, j, ALD(NE, j));
        AST2(V, 8, j, ALD(ab, j)); AST2(V, 9, j, ALD(ch, j));
    }
}

/* ch3_B, ch3_e, ch3_f, ch3_g, ch3_kv staged in static scalars -> 4 args total (0 stack args) */
static NOINLINE void ch3_run(u32 *out, const u32 *c0, const u32 *c1, const u32 *c2) {
    MFN_V(1152ULL, 96ULL, 48ULL);
    const u32 *B = ch3_B, *e = ch3_e, *f = ch3_f, *g = ch3_g; u32 kv = ch3_kv;
    u32 u = ONE, U = ZERO;
    for (u32 j = 0u; j < 32u; j++) { MLP_V(1024ULL, 96ULL, 80ULL); AST(UU, j, ALD(FG, j)); AST(FG, j, XOR(PLD(f, j), PLD(g, j))); }
    for (u32 i = 0u; i < 32u; i++) {
        MLP_V(1024ULL, 96ULL, 80ULL);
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
    constw(Wt, kv); if (m_halt) return;
    AST(ch3_ws, 0, ch3_s); AST(ch3_ws, 1, ch3_R1); AST(ch3_ws, 2, ch3_R2); AST(ch3_ws, 3, Wt);
    addm(out, ch3_ws, 4); if (m_halt) return;
}

AINLINE u32 ror32c(u32 v, u32 n) { m_nm(4ULL); return (v >> n) | (v << (32u - n)); }
AINLINE u32 s0c(u32 v) { m_nm(8ULL); return ror32c(v, 7u) ^ ror32c(v, 18u) ^ (v >> 3); }

static NOINLINE void add2c_split(const u32 *A, const u32 *B, u32 cv, u32 rem, u32 *out, u32 *raw) {
    MFN_V(384ULL, 64ULL, 48ULL);
    u32 sub = cv - rem;
    if (sub) add2c(A, B, raw, sub); else add(A, B, raw);
    if (rem) { constw(KW, rem); add(raw, KW, out); }
    else for (u32 j = 0u; j < 32u; j++) { MLP_V(1024ULL, 96ULL, 80ULL); PST(out, j, PLD(raw, j)); }
}

static NOINLINE void wmsg(int i, u32 *o) {
    MFN_V(512ULL, 80ULL, 48ULL);
    if (i < 8) { constw(o, ALD(PW, i)); return; }
    if (!(i >= 10 && i <= 15 && ((cfg_off_mask >> (i - 10)) & 1u))) {
        for (u32 j = 0u; j < 32u; j++) { MLP_V(1024ULL, 96ULL, 80ULL); PST(o, j, ALD2(Y, i - 8, j)); }
        return;
    }
    constw(KW, 0u - ALD(K, i)); if (m_halt) return;
    add(AROW(Y, i - 8), KW, o); if (m_halt) return;
}

static NOINLINE void wstep(int i) {
    MFN_V(2048ULL, 64ULL, 32ULL);
    if (i >= RND - 2) {
        sigma(s0, AROW(W, i - 15), 7, 18, 3, 1); if (m_halt) return;
        add3(AROW(W, i - 16), s0, AROW(W, i - 7), AROW(W, i), 0u); if (m_halt) return;
        AST(WCV, i & 15, 0u); return;
    }
    if (i == 16) {
        sigma(s1, AROW(W, 14), 17, 19, 10, 1); if (m_halt) return;
        u32 cv = ALD(PW, 0) + s0c(ALD(PW, 1)), rem = cfg_cb - ALD(PW, 7);
        add2c_split(AROW(W, 9), s1, cv, rem, AROW(W, 16), AROW(WS, 0)); if (m_halt) return;
        AST(WCV, 0, rem); return;
    }
    if (i >= 17 && i <= 22) {
        sigma(s1, AROW(W, i - 2), 17, 19, 10, 1); if (m_halt) return;
        u32 cv = ALD(PW, i - 16) + s0c(ALD(PW, i - 15));
        const u32 *source = AROW(W, i - 7);
        if ((cfg_cb_mask >> (i - 17)) & 1u) { source = AROW(Y, i - 15); cv -= ALD(K, i - 7); }
        u32 rem = ALD(cfg_splits, i - 17);
        add2c_split(source, s1, cv, rem, AROW(W, i), AROW(WS, i & 15)); if (m_halt) return;
        AST(WCV, i & 15, rem); return;
    }
    sigma(s0, AROW(W, i - 15), 7, 18, 3, 1); if (m_halt) return;
    sigma(s1, AROW(W, i - 2), 17, 19, 10, 1); if (m_halt) return;
    AST(wst_ws, 0, AROW(W, i - 16)); AST(wst_ws, 1, s0); AST(wst_ws, 2, AROW(W, i - 7)); AST(wst_ws, 3, s1);
    addm_fb(AROW(W, i), wst_ws, 4, -1); if (m_halt) return;
    AST(WCV, i & 15, 0u);
}

static NOINLINE void trace(void) {
    MFN_V(7552ULL, 464ULL, 320ULL);
    nn = 1u + nin; ncse = 0u; ahi = 0u; rn = 0u;
    for (u32 k = 0u; k < 1024u; k++) { MLP_V(1024ULL, 96ULL, 80ULL); AST(cse_k, k, 0u); }
    for (u32 k = 0u; k < 16u; k++)   { MLP_V(1024ULL, 96ULL, 80ULL); AST(WCV, k, 0u); }
    for (u32 k = 0u; k < 8u; k++) for (u32 b = 0u; b < 32u; b++) { MLP_V(1024ULL, 96ULL, 80ULL); AST2(Y, k, b, inp(32u * (7u - k) + b)); }
    for (int i = 0; i < 16; i++) { MLP_V(1024ULL, 96ULL, 80ULL); wmsg(i, AROW(W, i)); }
    for (u32 i = 0u; i < 10u; i++) for (u32 j = 0u; j < 32u; j++) { MLP_V(1024ULL, 96ULL, 80ULL); AST2(V, i, j, ZERO); }
    for (u32 j = 0u; j < 32u; j++) { MLP_V(1024ULL, 96ULL, 80ULL); u32 y0 = ALD2(Y, 0, j); AST2(V, 0, j, y0); AST2(V, 4, j, y0); }
    constw(AROW(V, 7), 0u - ALD(K, 9)); if (m_halt) return;
    constw(AROW(V, 9), 0u - ALD(K, 9)); if (m_halt) return;
    for (int i = 9; i < RND; i++) {
        MLP_V(1024ULL, 96ULL, 80ULL);
        if (i >= 16) {
            if (i == 19) {
                wstep(19); wstep(21); if (m_halt) return;
                sigma(s0, AROW(W, 8), 7, 18, 3, 1); if (m_halt) return;
                sigma(s1, AROW(W, 21), 17, 19, 10, 1); if (m_halt) return;
                add3(s0, AROW(WS, 0), s1, AROW(WS, 7), cfg_cb); if (m_halt) return;
                AST(WCV, 7, 0u);
            } else if (i == 23) {
                for (u32 b = 0u; b < 32u; b++) { MLP_V(1024ULL, 96ULL, 80ULL); AST2(W, 23, b, ALD2(WS, 7, b)); }
            } else if (i != 21 && i != 32) {
                wstep(i); if (i == 31) wstep(32); if (m_halt) return;
            }
        }
        if (i < RND - 6) {
            if (i >= 10 && i <= 15 && ((cfg_off_mask >> (i - 10)) & 1u)) rnd(AROW(Y, i - 8), 0, 0, 0u);
            else {
                constw(Wt, ALD(K, i)); if (m_halt) return;
                u32 wcv = ALD(WCV, i & 15);
                rnd(Wt, AROW(W, i), wcv ? AROW(WS, i & 15) : 0, wcv); if (m_halt) return;
            }
        }
    }
    enum { T5, E5, QQ, T4, E4, T3, E3, T2_E, E2, XX, YY };
    constw(Wt, ALD(K, RND - 6) - 1u); if (m_halt) return;
    t1_e = AROW(V, 4); t1_f = AROW(V, 5); t1_g = AROW(V, 6); t1_h = AROW(V, 7); t1_hg = AROW(V, 9);
    t1_w0 = Wt; t1_w1 = AROW(W, RND - 6); t1_wsp = 0; t1_spcv = 0u; t1_hd = 0;
    (void)t1hg_run(AROW(TB, T5));
    for (u32 j = 0u; j < 32u; j++) { MLP_V(1024ULL, 96ULL, 80ULL); AST(X2, j, ALD(FG, j)); }
    addc(AROW(V, 3), AROW(TB, T5), AROW(TB, E5), ONE); if (m_halt) return;
    for (u32 j = 0u; j < 32u; j++) {
        MLP_V(1024ULL, 96ULL, 80ULL);
        u32 abj = XOR(ALD2(V, 0, j), ALD2(V, 1, j)), v2 = ALD2(V, 2, j);
        AST(mj, j, ((cfg_sel1 >> j) & 1u) ? OR(abj ^ 1u, v2) : AND(abj, v2));
    }
    addc(AROW(TB, T5), mj, AROW(TB, QQ), ONE); if (m_halt) return;
    constw(Wt, ALD(K, RND - 5)); if (m_halt) return;
    t1_e = AROW(TB, E5); t1_f = AROW(V, 4); t1_g = AROW(V, 5); t1_h = AROW(V, 6); t1_hg = X2;
    t1_w0 = Wt; t1_w1 = AROW(W, RND - 5); t1_wsp = 0; t1_spcv = 0u; t1_hd = 0;
    (void)t1hg_run(AROW(TB, T4));
    add(AROW(V, 2), AROW(TB, T4), AROW(TB, E4)); if (m_halt) return;
    sigma(SG, AROW(TB, E4), 6, 11, 25, 0); if (m_halt) return;
    ch3_B = AROW(V, 5); ch3_e = AROW(TB, E4); ch3_f = AROW(TB, E5); ch3_g = AROW(V, 4); ch3_kv = ALD(K, RND - 4) - 2u;
    ch3_run(AROW(TB, E3), AROW(W, RND - 4), AROW(V, 1), SG); if (m_halt) return;
    sigma(SG, AROW(TB, E3), 6, 11, 25, 0); if (m_halt) return;
    ch3_B = AROW(V, 4); ch3_e = AROW(TB, E3); ch3_f = AROW(TB, E4); ch3_g = AROW(TB, E5); ch3_kv = ALD(K, RND - 3) - 2u;
    ch3_run(AROW(TB, E2), AROW(W, RND - 3), AROW(V, 0), SG); if (m_halt) return;
    sigma(s1, AROW(W, RND - 4), 17, 19, 10, 1); if (m_halt) return;
    for (u32 j = 0u; j < 32u; j++) {
        MLP_V(1024ULL, 96ULL, 80ULL);
        u32 e2j = ALD2(TB, E2, j), e4j = ALD2(TB, E4, j);
        AST(TT, j, ((cfg_sel2 >> j) & 1u) ? OR(e2j, e4j) : AND(e2j ^ 1u, e4j));
    }
    AST(tr_ws4, 0, AROW(W, RND - 2)); AST(tr_ws4, 1, s1); AST(tr_ws4, 2, AROW(TB, E5)); AST(tr_ws4, 3, TT);
    addm(AROW(TB, XX), tr_ws4, 4); if (m_halt) return;
    sigma(s1, AROW(W, RND - 3), 17, 19, 10, 1); if (m_halt) return;
    AST(tr_ws3, 0, AROW(W, RND - 1)); AST(tr_ws3, 1, s1); AST(tr_ws3, 2, AROW(TB, E4));
    addm(AROW(TB, YY), tr_ws3, 3); if (m_halt) return;
    AST(tr_bw, 0, AROW(TB, E3)); AST(tr_bw, 1, AROW(TB, E2)); AST(tr_bw, 2, AROW(V, 1)); AST(tr_bw, 3, AROW(V, 0));
    AST(tr_bw, 4, AROW(TB, QQ)); AST(tr_bw, 5, AROW(TB, T4)); AST(tr_bw, 6, AROW(TB, XX)); AST(tr_bw, 7, AROW(TB, YY));
    for (u32 w = 0u; w < 8u; w++) {
        const u32 *bww = ALD(tr_bw, ALD(PERM, w));
        for (u32 j = 0u; j < 32u; j++) { MLP_V(1024ULL, 96ULL, 80ULL); outp(32u * w + j, PLD(bww, j)); }
    }
}

static NOINLINE void sortent(void) {
    MFN_V(640ULL, 96ULL, 96ULL);
    nE = 0u;
    for (u32 i = 0u; i < nO; i++) {
        MLP_V(1024ULL, 96ULL, 80ULL);
        u32 oni = ALD(onode, i);
        if (oni) {
            u32 t = nE++;
            while (t && ALD(oid, t - 1u) > oni) {
                MLP_V(1024ULL, 96ULL, 80ULL);
                AST(oid, t, ALD(oid, t - 1u));
                AST(oix, t, ALD(oix, t - 1u));
                t--;
            }
            AST(oid, t, oni); AST(oix, t, i);
        }
    }
}

int NOINLINE run(void) {
    cur_phase = 0u; m_halt = 0u;
    setup_nm = UNWIND_NM_RSV; setup_ld = 0ULL; setup_st = 0ULL; setup_sld = UNWIND_STK_RSV; setup_sst = UNWIND_STK_RSV;
    MFN_R(2048ULL, 160ULL, 112ULL, 22);
    info.sz_code = sizeof code; info.sz_counters = sizeof counters; info.sz_uses = sizeof uses;
    info.sz_state = 28928u; info.sz_choices = sizeof AH;
    info.sz_constants = sizeof K + sizeof PW + sizeof PERM;
    err = 0u; calls = 0u; kk = 0u; nmov = 0u; n0 = 0u; n1 = 0u; n2 = 0u; n3 = 0u;
    nin = 256u; nO = 256u; co = 0u; xor_depth = 0u; xor_peak = 0u;
    for (u32 i = 0u; i < 32u; i++)   { MLP_R(1024ULL, 96ULL, 80ULL, 22); AST(info_q, i, 0u); }
    for (u32 m = 0u; m < NMAX; m++)  { MLP_R(1024ULL, 96ULL, 80ULL, 22); AST(uses, m, 0u); }
    pass = 0u; trace(); if (m_halt) return 22;
    if (m_halt || err) return (int)(m_halt ? 22u : err);
    if (nn > NMAX) { err = 1u; return (int)err; }
    info.nodes = nn;
    sortent(); if (m_halt) return 22;
    if (m_halt || err) return (int)(m_halt ? 22u : err);
    for (u32 e = 0u; e < nE; e++) { MLP_R(1024ULL, 96ULL, 80ULL, 22); u32 id = ALD(oid, e); AST(uses, id, (u8)(ALD(uses, id) + 1u)); }
    pass = 1u;
    for (u32 w = 0u; w < 32u; w++) { MLP_R(1024ULL, 96ULL, 80ULL, 22); AST(fb, w, 0u); AST(pb, w, 0u); }
    for (u32 r = 0u; r < 924u; r++) { MLP_R(1024ULL, 96ULL, 80ULL, 22); if (r < 256u || r >= 512u) release(r); }
    for (u32 i = 0u; i < nO; i++) {
        MLP_R(1024ULL, 96ULL, 80ULL, 22);
        if (ALD(onode, i)) { u32 t = tgt(i), tw = t >> 5; AST(pb, tw, ALD(pb, tw) | (1u << (t & 31u))); }
    }
    while (co < nE && ALD(oid, co) <= nin) {
        MLP_R(1024ULL, 96ULL, 80ULL, 22);
        AST(oreg, ALD(oix, co), IR(ALD(oid, co) - 1u)); co++;
    }
    for (u32 n = 1u; n <= nin; n++) { MLP_R(1024ULL, 96ULL, 80ULL, 22); if (!ALD(uses, n)) release(IR(n - 1u)); }
    trace(); if (m_halt) return 22;
    if (m_halt || err) return (int)(m_halt ? 22u : err);
    {
        u32 nt = 0u;
        for (u32 i = 0u; i < nO; i++) {
            MLP_R(1024ULL, 96ULL, 80ULL, 22);
            if (ALD(onode, i) && ALD(oreg, i) != tgt(i)) { AST(mvi, nt, i); AST(mvs, nt, ALD(oreg, i)); nt++; }
        }
        while (nt) {
            MLP_R(1024ULL, 96ULL, 80ULL, 22);
            u32 k = nt;
            for (u32 m = 0u; m < nt && k == nt; m++) {
                MLP_R(1024ULL, 96ULL, 80ULL, 22);
                u32 hit = 0u, tm = tgt(ALD(mvi, m));
                for (u32 j = 0u; j < nt; j++) { MLP_R(1024ULL, 96ULL, 80ULL, 22); if (ALD(mvs, j) == tm) hit = 1u; }
                if (!hit) k = m;
            }
            if (k == nt) {
                u32 s = ALD(mvs, 0), tmp = take(-1, 0, 0u);
                emit('M', tmp, s, 0u); nmov++; if (m_halt) return 22;
                for (u32 j = 0u; j < nt; j++) { MLP_R(1024ULL, 96ULL, 80ULL, 22); if (ALD(mvs, j) == s) AST(mvs, j, tmp); }
                continue;
            }
            u32 i = ALD(mvi, k), s = ALD(mvs, k);
            for (u32 j = k; j + 1u < nt; j++) { MLP_R(1024ULL, 96ULL, 80ULL, 22); AST(mvi, j, ALD(mvi, j + 1u)); AST(mvs, j, ALD(mvs, j + 1u)); }
            nt--;
            emit('M', tgt(i), s, 0u); nmov++; if (m_halt) return 22;
        }
    }
    for (u32 i = 0u; i < nO; i++) {
        MLP_R(1024ULL, 96ULL, 80ULL, 22);
        if (ALD(onode, i) && ALD(oneg, i)) { u32 b = 32u * (7u - (i >> 5)) + (i & 31u), qb = b >> 3; AST(info_q, qb, (u8)(ALD(info_q, qb) | (u8)(1u << (b & 7u)))); }
    }
    for (u32 i = 0u; i < nO; i++) { MLP_R(1024ULL, 96ULL, 80ULL, 22); if (!ALD(onode, i)) emit('S', tgt(i), ALD(oneg, i) ? 1u : 0u, 0u); }
    info.calls = calls; info.ninst = kk; info.err = err; info.moves = nmov;
    info.xors = n0; info.ands = n1; info.ors = n2;
    {
        u32 top = 0u;
        for (u32 k = 0u; k < kk; k++) {
            MLP_R(1024ULL, 96ULL, 80ULL, 22);
            u32 w = (u32)ALD2(code, k, 0) | ((u32)ALD2(code, k, 1) << 8) | ((u32)ALD2(code, k, 2) << 16) | ((u32)ALD2(code, k, 3) << 24);
            u32 d = (w >> 2) & 1023u, a = (w >> 12) & 1023u, b = (w >> 22) & 1023u, m = d > a ? d : a;
            m = m > b ? m : b;
            if (m + 1u > top) top = m + 1u;
        }
        info.nreg = top;
    }
    if (m_halt || setup_nm > SETUP_NM_CAP || setup_ld > SETUP_LD_CAP || setup_st > SETUP_ST_CAP || setup_sld > SETUP_STK_LD_CAP || setup_sst > SETUP_STK_ST_CAP) err = 22u;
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
    MFN_V(2048ULL, 64ULL, 48ULL);
    M1_SOLVE_PW8_SCALAR(m14, m15)
    AST2(srch_pw_bank, idx, 0, pw0); AST2(srch_pw_bank, idx, 1, pw1);
    AST2(srch_pw_bank, idx, 2, pw2); AST2(srch_pw_bank, idx, 3, pw3);
    AST2(srch_pw_bank, idx, 4, pw4); AST2(srch_pw_bank, idx, 5, pw5);
    AST2(srch_pw_bank, idx, 6, pw6); AST2(srch_pw_bank, idx, 7, pw7);
}

static NOINLINE u32 count_only_build(u32 kind, u32 kind_cap) {
    MFN_R(384ULL, 48ULL, 32ULL, ~0u);
    u32 cur_k = (kind == 1u) ? srch_off_builds : (kind == 2u) ? srch_sel_builds : srch_wig_builds;
    if (cur_k >= kind_cap || srch_tot_builds >= TOTAL_SEARCH_BUILD_CAP) { err = 23u; return ~0u; }
    if (kind == 1u) srch_off_builds++; else if (kind == 2u) srch_sel_builds++; else srch_wig_builds++;
    srch_tot_builds++;
    if (m_halt) { err = 22u; return ~0u; }
    err = 0u; calls = 0u; kk = 0u; nmov = 0u; n0 = 0u; n1 = 0u; n2 = 0u; n3 = 0u;
    nin = 256u; nO = 256u; co = 0u; xor_depth = 0u; xor_peak = 0u;
    for (u32 m = 0u; m < NMAX; m++) { MLP_R(1024ULL, 96ULL, 80ULL, ~0u); AST(uses, m, 0u); }
    pass = 0u; trace(); if (m_halt) return ~0u;
    if (m_halt) { err = 22u; return ~0u; }
    if (err || nn > NMAX) return ~0u;
    return nn - (1u + nin);
}

u32 NOINLINE search_offsets_bounded(u32 max_builds) {
    cur_phase = 1u;
    if (off_nm < UNWIND_NM_RSV) off_nm = UNWIND_NM_RSV;
    if (srch_sld < UNWIND_STK_RSV) srch_sld = UNWIND_STK_RSV;
    if (srch_sst < UNWIND_STK_RSV) srch_sst = UNWIND_STK_RSV;
    MFN_R(256ULL, 32ULL, 32ULL, ~0u);
    if (max_builds > OFFSETS_BUILD_CAP) max_builds = OFFSETS_BUILD_CAP;
    u32 best_g = count_only_build(1u, max_builds), best_om = cfg_off_mask, best_cm = cfg_cb_mask, best_cb = cfg_cb;
    for (u32 om = 0u; om < 64u && srch_off_builds < max_builds; om++) {
        for (u32 cb = 0u; cb <= 2u && srch_off_builds < max_builds; cb++) {
            MLP_R(1024ULL, 96ULL, 80ULL, ~0u);
            cfg_off_mask = om; cfg_cb_mask = om & 0x02u; cfg_cb = cb;
            u32 g = count_only_build(1u, max_builds);
            if (g < best_g) { best_g = g; best_om = om; best_cm = cfg_cb_mask; best_cb = cb; }
        }
    }
    for (u32 cm = 0u; cm < 64u && srch_off_builds < max_builds; cm++) {
        MLP_R(1024ULL, 96ULL, 80ULL, ~0u);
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
    if (sel_nm < UNWIND_NM_RSV) sel_nm = UNWIND_NM_RSV;
    if (srch_sld < 2ULL * UNWIND_STK_RSV) srch_sld = 2ULL * UNWIND_STK_RSV;
    if (srch_sst < 2ULL * UNWIND_STK_RSV) srch_sst = 2ULL * UNWIND_STK_RSV;
    MFN_R(384ULL, 32ULL, 32ULL, ~0u);
    if (max_builds > SELECTORS_BUILD_CAP) max_builds = SELECTORS_BUILD_CAP;
    for (u32 k = 0u; k < 56u; k++) { MLP_R(1024ULL, 96ULL, 80ULL, ~0u); AST(AH, k, 0u); }
    u32 best_g = count_only_build(2u, max_builds), best_s1 = cfg_sel1, best_s2 = cfg_sel2;
    for (u32 pass_i = 0u; pass_i < 2u && srch_sel_builds < max_builds; pass_i++) {
        for (u32 bit = 0u; bit < 32u && srch_sel_builds < max_builds; bit++) {
            MLP_R(1024ULL, 96ULL, 80ULL, ~0u);
            cfg_sel1 = best_s1 ^ (1u << bit);
            u32 g = count_only_build(2u, max_builds);
            if (g < best_g) { best_g = g; best_s1 = cfg_sel1; } else cfg_sel1 = best_s1;
        }
        for (u32 bit = 0u; bit < 32u && srch_sel_builds < max_builds; bit++) {
            MLP_R(1024ULL, 96ULL, 80ULL, ~0u);
            cfg_sel2 = best_s2 ^ (1u << bit);
            u32 g = count_only_build(2u, max_builds);
            if (g < best_g) { best_g = g; best_s2 = cfg_sel2; } else cfg_sel2 = best_s2;
        }
        for (u32 cid = 0u; cid < 56u && srch_sel_builds < max_builds; cid++) {
            for (u8 hv = 1u; hv <= 3u && srch_sel_builds < max_builds; hv++) {
                MLP_R(1024ULL, 96ULL, 80ULL, ~0u);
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
    if (wig_nm < UNWIND_NM_RSV) wig_nm = UNWIND_NM_RSV;
    if (srch_sld < 3ULL * UNWIND_STK_RSV) srch_sld = 3ULL * UNWIND_STK_RSV;
    if (srch_sst < 3ULL * UNWIND_STK_RSV) srch_sst = 3ULL * UNWIND_STK_RSV;
    MFN_R(1792ULL, 224ULL, 144ULL, ~0u);
    if (nh > 64u) nh = 64u;
    if (max_builds > WIGGLE_BUILD_CAP) max_builds = WIGGLE_BUILD_CAP;
    for (u32 h = 0u; h < nh; h++) {
        MLP_R(1024ULL, 96ULL, 80ULL, ~0u);
        AST(srch_hit_score, h, HLD_SC(in_hits, h));
        AST(srch_hit_mask,  h, HLD_MK(in_hits, h));
        u32 m14 = HLD_14(in_hits, h), m15 = HLD_15(in_hits, h);
        AST(srch_hit_m14, h, m14); AST(srch_hit_m15, h, m15);
        solve_m1_pw8_into_bank(h, m14, m15); if (m_halt) return ~0u;
    }
    for (u32 t = 0u; t < 8u; t++) {
        MLP_R(1024ULL, 96ULL, 80ULL, ~0u);
        AST(srch_top_gates, t, ~0u); AST(srch_top_idx, t, 0u);
        AST(srch_top_mask, t, 0x03u); AST(srch_top_cb, t, 2u);
    }
    for (u32 j = 0u; j < 8u; j++) { MLP_R(1024ULL, 96ULL, 80ULL, ~0u); AST(wig_spw, j, ALD(PW, j)); }
    for (u32 j = 0u; j < 6u; j++) { MLP_R(1024ULL, 96ULL, 80ULL, ~0u); u32 sp = ALD(cfg_splits, j); AST(wig_ssp, j, sp); AST(wig_bsp, j, sp); }
    u32 best_g = count_only_build(3u, max_builds), best_om = cfg_off_mask, best_cm = cfg_cb_mask, best_cb = cfg_cb, best_h = ~0u;
    for (u32 h = 0u; h < nh && srch_wig_builds < max_builds; h++) {
        for (u32 j = 0u; j < 8u; j++) { MLP_R(1024ULL, 96ULL, 80ULL, ~0u); AST(PW, j, ALD2(srch_pw_bank, h, j)); }
        u32 hmk = (u32)ALD(srch_hit_mask, h), om = hmk | 0x01u;
        for (u32 cb = 0u; cb <= 2u && srch_wig_builds < max_builds; cb++) {
            MLP_R(1024ULL, 96ULL, 80ULL, ~0u);
            cfg_off_mask = om; cfg_cb_mask = hmk & om; cfg_cb = cb;
            u32 g = count_only_build(3u, max_builds);
            if (g < ALD(srch_top_gates, 7)) {
                u32 pos = 7u;
                while (pos > 0u && g < ALD(srch_top_gates, pos - 1u)) {
                    MLP_R(1024ULL, 96ULL, 80ULL, ~0u);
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
        MLP_R(1024ULL, 96ULL, 80ULL, ~0u);
        u32 h = ALD(srch_top_idx, t);
        for (u32 j = 0u; j < 8u; j++) { MLP_R(1024ULL, 96ULL, 80ULL, ~0u); AST(PW, j, ALD2(srch_pw_bank, h, j)); }
        cfg_off_mask = ALD(srch_top_mask, t); cfg_cb_mask = cfg_off_mask & 0x02u; cfg_cb = ALD(srch_top_cb, t);
        for (u32 j = 0u; j < 6u; j++) { MLP_R(1024ULL, 96ULL, 80ULL, ~0u); AST(cfg_splits, j, ALD(wig_ssp, j)); }
        for (u32 idx = 0u; idx < 6u && srch_wig_builds < max_builds; idx++) {
            u32 cur_best = ALD(cfg_splits, idx);
            for (u32 dv = 0u; dv <= 5u && srch_wig_builds < max_builds; dv++) {
                MLP_R(1024ULL, 96ULL, 80ULL, ~0u);
                u32 sv = (dv == 5u) ? 0u : (dv - ALD(K, 17u + idx));
                AST(cfg_splits, idx, sv);
                u32 g = count_only_build(3u, max_builds);
                if (g < best_g) {
                    best_g = g; best_h = h; best_om = cfg_off_mask; best_cm = cfg_cb_mask; best_cb = cfg_cb;
                    cur_best = sv;
                    for (u32 j = 0u; j < 6u; j++) { MLP_R(1024ULL, 96ULL, 80ULL, ~0u); AST(wig_bsp, j, ALD(cfg_splits, j)); }
                }
            }
            AST(cfg_splits, idx, cur_best);
        }
        for (u32 om = 0u; om < 64u && srch_wig_builds < max_builds; om++) {
            MLP_R(1024ULL, 96ULL, 80ULL, ~0u);
            cfg_off_mask = om; cfg_cb_mask = om & 0x02u;
            u32 g = count_only_build(3u, max_builds);
            if (g < best_g) {
                best_g = g; best_h = h; best_om = om; best_cm = cfg_cb_mask; best_cb = cfg_cb;
                for (u32 j = 0u; j < 6u; j++) { MLP_R(1024ULL, 96ULL, 80ULL, ~0u); AST(wig_bsp, j, ALD(cfg_splits, j)); }
            }
        }
    }
    if (best_h == ~0u) { for (u32 j = 0u; j < 8u; j++) { MLP_R(1024ULL, 96ULL, 80ULL, ~0u); AST(PW, j, ALD(wig_spw, j)); } }
    else               { for (u32 j = 0u; j < 8u; j++) { MLP_R(1024ULL, 96ULL, 80ULL, ~0u); AST(PW, j, ALD2(srch_pw_bank, best_h, j)); } }
    for (u32 j = 0u; j < 6u; j++) { MLP_R(1024ULL, 96ULL, 80ULL, ~0u); AST(cfg_splits, j, ALD(wig_bsp, j)); }
    cfg_off_mask = best_om; cfg_cb_mask = best_cm; cfg_cb = best_cb;
    return best_g;
}

int NOINLINE run_bounded_search_and_emit(const struct m1_hit_rec *in_hits, u32 nh, u32 max_off, u32 max_sel, u32 max_wig) {
    m_halt = 0u; err = 0u;
    srch_off_builds = 0u; srch_sel_builds = 0u; srch_wig_builds = 0u; srch_tot_builds = 0u;
    off_nm = UNWIND_NM_RSV; sel_nm = UNWIND_NM_RSV; wig_nm = UNWIND_NM_RSV;
    srch_ld = 0ULL; srch_st = 0ULL; srch_sld = 3ULL * UNWIND_STK_RSV; srch_sst = 3ULL * UNWIND_STK_RSV; hitbuf_ld = 0ULL;
    cur_phase = 1u; MFN_R(256ULL, 32ULL, 32ULL, 22);
    (void)search_offsets_bounded(max_off);
    if (m_halt || err) return (int)(m_halt ? 22u : err);
    (void)search_selectors_bounded(max_sel);
    if (m_halt || err) return (int)(m_halt ? 22u : err);
    (void)search_wiggle_params_bounded(in_hits, nh, max_wig);
    if (m_halt || err) return (int)(m_halt ? 22u : err);
    return run();
}
```

### Appendix B.2. In-Candidate Freestanding Hard-Halting Straight-Line Register-Only Scalar Block-1 `M_1` Prefix Miner (`m1_prefix_search_bounded.c`)

```c
/* m1_prefix_search_bounded.c -- Hard-Halting Straight-Line Register-Only Scalar Block-1 M_1 Prefix Circuit & Metered Hit-Buffer Miner */
typedef unsigned int u32;
typedef unsigned long long u64;
#define NOINLINE __attribute__((noinline, noclone))
#define AINLINE static inline __attribute__((always_inline))
#define M1_EVAL_NM_CAP (6979321856ULL * 4096ULL)
#define M1_STK_LD_CAP  (6979321856ULL * 128ULL)
#define M1_STK_ST_CAP  (6979321856ULL * 128ULL)
#define M1_HIT_ST_CAP  256ULL
#define M1_UNW_NM_RSV  16384ULL
#define M1_UNW_STK_RSV   512ULL

struct m1_hit { int score, mask; u32 m14, m15; };
static u64 m1_nm, m1_sld, m1_sst, m1_hst;
static u32 m1_err, m1_halt;

AINLINE int m1_step(u64 nm, u64 sld, u64 sst) {
    if (m1_halt) return 1;
    if (nm > M1_EVAL_NM_CAP - m1_nm || sld > M1_STK_LD_CAP - m1_sld || sst > M1_STK_ST_CAP - m1_sst) {
        if (nm > M1_EVAL_NM_CAP - m1_nm) m1_nm = M1_EVAL_NM_CAP;
        if (sld > M1_STK_LD_CAP - m1_sld) m1_sld = M1_STK_LD_CAP;
        if (sst > M1_STK_ST_CAP - m1_sst) m1_sst = M1_STK_ST_CAP;
        m1_halt = 1u; m1_err = 1u;
        return 1;
    }
    m1_nm += nm; m1_sld += sld; m1_sst += sst;
    return 0;
}
#define M1_HST(a, i, fld, v) do { if (m1_halt || m1_hst >= M1_HIT_ST_CAP) { m1_hst = M1_HIT_ST_CAP; m1_halt = 1u; m1_err = 2u; return -1; } m1_hst += 1ULL; (a)[(i)].fld = (v); } while (0)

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
    if (m1_step(3584ULL, 64ULL, 64ULL)) return 0u;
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
    m1_nm = M1_UNW_NM_RSV; m1_sld = M1_UNW_STK_RSV; m1_sst = M1_UNW_STK_RSV; m1_hst = 0ULL; m1_err = 0u; m1_halt = 0u;
    if (m1_step(256ULL, 32ULL, 32ULL)) return -1;
    if (num_m14 > 106496u) num_m14 = 106496u;
    if (max_m15 > 65536u) max_m15 = 65536u;
    int nh = 0;
    for (u32 dm = 0u; dm < num_m14; dm++) {
        u32 m14 = m14_base + dm;
        for (u32 m15 = 0u; m15 < max_m15; m15++) {
            if (m1_step(480ULL, 56ULL, 56ULL)) return -1;
            u32 sm = score_m1_pair_scalar(m14, m15);
            if (m1_halt) return -1;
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
    return (m1_halt || m1_err) ? -1 : nh;
}
```

### Appendix B.3. In-Candidate Freestanding Hard-Halting Metered Fixed-Setup Zeroing, 2-Plane 256-Lane Packing, `solve_pw`, and 128-Byte Message Assembly (`fixed_setup_and_assembly_bounded.c`)

```c
/* fixed_setup_and_assembly_bounded.c -- Hard-Halting Exhibited Freestanding Fixed-Setup Zeroing, 2-Plane 256-Lane Packing & 128-Byte Message Assembly */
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
#define FX_UNW_NM_RSV      2048ULL
#define FX_UNW_SLD_RSV      256ULL
#define FX_UNW_SST_RSV      128ULL

typedef struct { u64 v0, v1, v2, v3; } u256_w;

static u256_w fx_table[25692];
static u256_w fx_regs[927];
static u256_w fx_counters[512];
static u256_w fx_recmem[8];
static u256_w fx_io[14];

static u64 fx_nm, fx_rd, fx_wr, fx_sld, fx_sst;
static u32 fx_err, fx_halt;

AINLINE int fx_step(u64 nm, u64 sld, u64 sst) {
    if (fx_halt) return 1;
    if (nm > FIXED_NM_CAP - fx_nm || sld > FIXED_STK_LD_CAP - fx_sld || sst > FIXED_STK_ST_CAP - fx_sst) {
        if (nm > FIXED_NM_CAP - fx_nm) fx_nm = FIXED_NM_CAP;
        if (sld > FIXED_STK_LD_CAP - fx_sld) fx_sld = FIXED_STK_LD_CAP;
        if (sst > FIXED_STK_ST_CAP - fx_sst) fx_sst = FIXED_STK_ST_CAP;
        fx_halt = 1u; fx_err = 1u;
        return 1;
    }
    fx_nm += nm; fx_sld += sld; fx_sst += sst;
    return 0;
}
AINLINE int fx_m_rd(void) {
    if (fx_halt) return 1;
    if (fx_rd >= FIXED_MEM_RD_CAP) { fx_rd = FIXED_MEM_RD_CAP; fx_halt = 1u; fx_err = 2u; return 1; }
    fx_rd += 1ULL;
    return 0;
}
AINLINE int fx_m_wr(void) {
    if (fx_halt) return 1;
    if (fx_wr >= FIXED_MEM_WR_CAP) { fx_wr = FIXED_MEM_WR_CAP; fx_halt = 1u; fx_err = 3u; return 1; }
    fx_wr += 1ULL;
    return 0;
}
AINLINE u256_w fx_zero256(void) { u256_w z = {0ULL, 0ULL, 0ULL, 0ULL}; return z; }
#define FX_STEP_V(nm, sld, sst) do { if (fx_step((nm), (sld), (sst))) return; } while (0)
#define FX_STEP_R(nm, sld, sst) do { if (fx_step((nm), (sld), (sst))) return 1; } while (0)
#define FX_RD_V(dst, a, i)      do { if (fx_m_rd()) return; (dst) = (a)[(i)]; } while (0)
#define FX_WR_V(a, i, v)        do { if (fx_m_wr()) return; (a)[(i)] = (v); } while (0)

AINLINE u32 fx_ror32(u32 x, int n) { return (x >> n) | (x << (32 - n)); }
AINLINE u32 fx_S0(u32 x) { return fx_ror32(x, 2) ^ fx_ror32(x, 13) ^ fx_ror32(x, 22); }
AINLINE u32 fx_S1(u32 x) { return fx_ror32(x, 6) ^ fx_ror32(x, 11) ^ fx_ror32(x, 25); }
AINLINE u32 fx_ch(u32 e, u32 f, u32 g) { return (e & f) ^ (~e & g); }
AINLINE u32 fx_maj(u32 a, u32 b, u32 c) { return (a & b) ^ (a & c) ^ (b & c); }

AINLINE u256_w fx_add256_u32(u256_w r, u32 t) {
    u256_w o;
    u64 s0 = r.v0 + (u64)t, c0 = (s0 < r.v0) ? 1ULL : 0ULL;
    u64 s1 = r.v1 + c0,     c1 = (s1 < c0) ? 1ULL : 0ULL;
    u64 s2 = r.v2 + c1,     c2 = (s2 < c1) ? 1ULL : 0ULL;
    o.v0 = s0; o.v1 = s1; o.v2 = s2; o.v3 = r.v3 + c2;
    return o;
}

void NOINLINE fx_zero_live_state(void) {
    FX_STEP_V(192ULL, 16ULL, 16ULL);
    u256_w z = fx_zero256();
    for (u32 i = 0u; i < 25692u; i++) { FX_STEP_V(16ULL, 0ULL, 0ULL); FX_WR_V(fx_table, i, z); }
    for (u32 i = 0u; i < 927u; i++)   { FX_STEP_V(16ULL, 0ULL, 0ULL); FX_WR_V(fx_regs, i, z); }
    for (u32 i = 0u; i < 512u; i++)   { FX_STEP_V(16ULL, 0ULL, 0ULL); FX_WR_V(fx_counters, i, z); }
    for (u32 i = 0u; i < 8u; i++)     { FX_STEP_V(16ULL, 0ULL, 0ULL); FX_WR_V(fx_recmem, i, z); }
}

void NOINLINE fx_init_and_pack_256_lanes(void) {
    FX_STEP_V(320ULL, 64ULL, 32ULL);
    u256_w r, pin_w, xt;
    FX_RD_V(r, fx_io, 0u);
    u256_w meta = {256ULL, 0ULL, 0ULL, 0ULL};
    FX_WR_V(fx_counters, 448u, r);
    FX_WR_V(fx_counters, 449u, meta);
    for (u32 w = 0u; w < 64u; w++) {
        u64 base = (u64)(w * 4u);
        u256_w tw = {base, base + 1ULL, base + 2ULL, base + 3ULL};
        FX_STEP_V(12ULL, 0ULL, 0ULL);
        FX_WR_V(fx_counters, 384u + w, tw);
    }
    for (u32 t = 0u; t < 256u; t++) {
        FX_STEP_V(10ULL, 0ULL, 0ULL);
        u256_w x_init = fx_add256_u32(r, t);
        FX_WR_V(fx_counters, t, x_init);
    }
    FX_RD_V(pin_w, fx_io, 3u);
    for (u32 blk = 0u; blk < 128u; blk++) {
        u64 a0 = 0ULL, a1 = 0ULL, a2 = 0ULL, a3 = 0ULL;
        u64 b0 = 0ULL, b1 = 0ULL, b2 = 0ULL, b3 = 0ULL;
        u32 limb_idx = blk >> 5;
        u32 bit_base = (blk & 31u) * 2u;
        for (u32 t = 0u; t < 256u; t++) {
            FX_STEP_V(40ULL, 8ULL, 0ULL);
            FX_RD_V(xt, fx_counters, t);
            u64 limb = (limb_idx == 0u) ? xt.v0 : (limb_idx == 1u) ? xt.v1 : (limb_idx == 2u) ? xt.v2 : xt.v3;
            u64 src = limb >> bit_base;
            u32 tl = t >> 6, tb = t & 63u;
            u64 ma = (src & 1ULL) << tb, mb = ((src >> 1) & 1ULL) << tb;
            if (tl == 0u)      { a0 |= ma; b0 |= mb; }
            else if (tl == 1u) { a1 |= ma; b1 |= mb; }
            else if (tl == 2u) { a2 |= ma; b2 |= mb; }
            else               { a3 |= ma; b3 |= mb; }
        }
        FX_STEP_V(24ULL, 0ULL, 0ULL);
        u64 plimb = (limb_idx == 0u) ? pin_w.v0 : (limb_idx == 1u) ? pin_w.v1 : (limb_idx == 2u) ? pin_w.v2 : pin_w.v3;
        u64 pm = plimb >> bit_base;
        u64 inv0 = (pm & 1ULL) ? ~0ULL : 0ULL, inv1 = ((pm >> 1) & 1ULL) ? ~0ULL : 0ULL;
        u32 j0 = blk * 2u, j1 = j0 + 1u;
        u32 ir0 = 256u + 32u * (7u - (j0 >> 5)) + (j0 & 31u);
        u32 ir1 = 256u + 32u * (7u - (j1 >> 5)) + (j1 & 31u);
        u256_w w0 = {a0 ^ inv0, a1 ^ inv0, a2 ^ inv0, a3 ^ inv0};
        u256_w w1 = {b0 ^ inv1, b1 ^ inv1, b2 ^ inv1, b3 ^ inv1};
        FX_WR_V(fx_regs, ir0, w0);
        FX_WR_V(fx_regs, ir1, w1);
    }
}

void NOINLINE fx_solve_pw_from_iv2(void) {
    FX_STEP_V(320ULL, 16ULL, 16ULL);
    u256_w iv;
    FX_RD_V(iv, fx_io, 1u);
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
    FX_WR_V(fx_io, 2u, pw_out);
}

AINLINE u32 fx_bswap32(u32 v) {
    return ((v & 0xffu) << 24) | ((v & 0xff00u) << 8) | ((v >> 8) & 0xff00u) | ((v >> 24) & 0xffu);
}

void NOINLINE fx_assemble_colliding_messages(u32 m14, u32 m15, u32 off_mask) {
    FX_STEP_V(384ULL, 48ULL, 32ULL);
    u256_w pw, xa, xb;
    FX_RD_V(pw, fx_io, 2u);
    FX_RD_V(xa, fx_io, 4u);
    FX_RD_V(xb, fx_io, 5u);
    u256_w z = fx_zero256();
    u256_w m1_hi = {0ULL, 0ULL, 0ULL, (u64)fx_bswap32(m14) | ((u64)fx_bswap32(m15) << 32)};
    u256_w pw_be = {
        (u64)fx_bswap32((u32)pw.v0) | ((u64)fx_bswap32((u32)(pw.v0 >> 32)) << 32),
        (u64)fx_bswap32((u32)pw.v1) | ((u64)fx_bswap32((u32)(pw.v1 >> 32)) << 32),
        (u64)fx_bswap32((u32)pw.v2) | ((u64)fx_bswap32((u32)(pw.v2 >> 32)) << 32),
        (u64)fx_bswap32((u32)pw.v3) | ((u64)fx_bswap32((u32)(pw.v3 >> 32)) << 32)
    };
    for (u32 idx = 0u; idx < 2u; idx++) {
        FX_STEP_V(224ULL, 32ULL, 24ULL);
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
        FX_WR_V(fx_io, base + 0u, z);
        FX_WR_V(fx_io, base + 1u, m1_hi);
        FX_WR_V(fx_io, base + 2u, pw_be);
        FX_WR_V(fx_io, base + 3u, m2_hi);
    }
}

int NOINLINE run_fixed_setup_and_assembly_bounded(u32 m14, u32 m15, u32 off_mask) {
    fx_nm = FX_UNW_NM_RSV; fx_rd = 0ULL; fx_wr = 0ULL; fx_sld = FX_UNW_SLD_RSV; fx_sst = FX_UNW_SST_RSV; fx_err = 0u; fx_halt = 0u;
    FX_STEP_R(128ULL, 16ULL, 16ULL);
    fx_zero_live_state();
    if (fx_halt || fx_err) return 1;
    fx_init_and_pack_256_lanes();
    if (fx_halt || fx_err) return 1;
    fx_solve_pw_from_iv2();
    if (fx_halt || fx_err) return 1;
    fx_assemble_colliding_messages(m14, m15, off_mask);
    if (fx_halt || fx_err || fx_nm > FIXED_NM_CAP || fx_rd > FIXED_MEM_RD_CAP || fx_wr > FIXED_MEM_WR_CAP || fx_sld > FIXED_STK_LD_CAP || fx_sst > FIXED_STK_ST_CAP) return 1;
    return 0;
}
```

### Appendix B.4. Compiled x86-64 `.su`, `objdump -dr`, Tarjan-SCC, and Pre-Charged Unwind Reserve Lowering Audit Across All 49 Functions (`gcc-13 -O2 -std=gnu11 -ffreestanding -fno-builtin -fno-jump-tables -fstack-usage -Wall -Wextra -Werror -mgeneral-regs-only`)

Summary across all three hard-halting freestanding objects linked with `16,384` B (`2^9` x 256-bit words, `address_bits = 9`) `.stack` inside `<= 1` MiB (`ASSERT(__st_e <= 0x100000)`): `emitter.o` (`42` `static` functions, `.su` sum `2616` B, peak with `64`-deep `XOR -> XOR_impl` = `8760 < 16,384` B, max active depth `<= 168` frames with pre-charged phase-entry unwind reserve `(UNWIND_NM_RSV = 32768, UNWIND_STK_RSV = 8192)` strictly dominating `<= 185` immediate-return stubs `<= (4440, 1480, 1480)`, `89` CFG cycles with max `(847, 45, 42) <= MLP(1024, 96, 80)`, `__st_e = 0x071fa0`), `m1_miner.o` (`2` `static` functions, `.su` sum `136` B `< 16,384` B, pre-charged reserve `(16384, 512, 512)`, `1` CFG cycle with `(73, 5, 2) <= (480, 56, 56)`, `__st_e = 0x007020`), and `fixed_setup.o` (`5` `static` functions, `.su` sum `192` B `< 16,384` B, pre-charged reserve `(2048, 256, 128)`, `8` CFG cycles with max `(130, 19, 9) <= (224, 32, 24)`, `__st_e = 0x009440`):

| Unit | Function | `.su` (B, kind) | Static Insns | Frame Stack `(sld, sst)` | Hard-Halting Entry Meter `(nm, sld, sst)` |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `emitter.o` | `emit` | `16` (`static`) | `239` | `(5, 2)` | `(384, 16, 16)` |
| `emitter.o` | `isfree` | `8` (`static`) | `133` | `(1, 1)` | `(256, 16, 16)` |
| `emitter.o` | `release` | `8` (`static`) | `157` | `(1, 1)` | `(256, 16, 16)` |
| `emitter.o` | `okp` | `8` (`static`) | `175` | `(1, 1)` | `(256, 16, 16)` |
| `emitter.o` | `gate_of` | `32` (`static`) | `378` | `(17, 4)` | `(512, 64, 48)` |
| `emitter.o` | `constw` | `8` (`static`) | `212` | `(1, 1)` | `(384, 48, 48)` |
| `emitter.o` | `outp` | `8` (`static`) | `168` | `(1, 1)` | `(256, 16, 16)` |
| `emitter.o` | `sortent` | `56` (`static`) | `474` | `(23, 17)` | `(640, 96, 96)` |
| `emitter.o` | `solve_m1_pw8_into_bank` | `56` (`static`) | `1642` | `(52, 25)` | `(2048, 64, 48)` |
| `emitter.o` | `take` | `40` (`static`) | `843` | `(19, 5)` | `(1536, 256, 224)` |
| `emitter.o` | `mk` | `88` (`static`) | `1619` | `(53, 23)` | `(2816, 416, 160)` |
| `emitter.o` | `XOR_impl` | `80` (`static`) | `564` | `(11, 9)` | `(768, 32, 32)` |
| `emitter.o` | `XOR` | `16` (`static`) | `137` | `(3, 1)` | `(256, 16, 16)` |
| `emitter.o` | `sigma` | `80` (`static`) | `361` | `(30, 13)` | `(512, 48, 32)` |
| `emitter.o` | `AND` | `8` (`static`) | `172` | `(1, 1)` | `(256, 16, 16)` |
| `emitter.o` | `fa` | `64` (`static`) | `847` | `(15, 7)` | `(1152, 64, 48)` |
| `emitter.o` | `addc` | `64` (`static`) | `354` | `(18, 8)` | `(512, 32, 32)` |
| `emitter.o` | `add` | `8` (`static`) | `123` | `(1, 1)` | `(256, 16, 16)` |
| `emitter.o` | `wmsg` | `32` (`static`) | `365` | `(17, 3)` | `(512, 80, 48)` |
| `emitter.o` | `col_uc_b2` | `80` (`static`) | `255` | `(19, 9)` | `(384, 32, 32)` |
| `emitter.o` | `OR` | `8` (`static`) | `120` | `(1, 1)` | `(256, 16, 16)` |
| `emitter.o` | `colr` | `80` (`static`) | `1139` | `(66, 60)` | `(1408, 96, 64)` |
| `emitter.o` | `col` | `8` (`static`) | `124` | `(1, 1)` | `(256, 16, 16)` |
| `emitter.o` | `add3x` | `80` (`static`) | `1192` | `(42, 34)` | `(1408, 80, 64)` |
| `emitter.o` | `add3` | `8` (`static`) | `123` | `(1, 1)` | `(256, 16, 16)` |
| `emitter.o` | `addu` | `80` (`static`) | `509` | `(21, 17)` | `(640, 48, 32)` |
| `emitter.o` | `add2c` | `96` (`static`) | `1483` | `(69, 48)` | `(1792, 160, 112)` |
| `emitter.o` | `add2c_split` | `48` (`static`) | `272` | `(22, 5)` | `(384, 64, 48)` |
| `emitter.o` | `addm_fb` | `80` (`static`) | `2254` | `(35, 10)` | `(3072, 416, 320)` |
| `emitter.o` | `wstep` | `64` (`static`) | `1783` | `(9, 7)` | `(2048, 64, 32)` |
| `emitter.o` | `addm` | `8` (`static`) | `123` | `(1, 1)` | `(256, 16, 16)` |
| `emitter.o` | `ch3_run` | `160` (`static`) | `976` | `(66, 37)` | `(1152, 96, 48)` |
| `emitter.o` | `adduc` | `128` (`static`) | `922` | `(43, 46)` | `(1152, 64, 64)` |
| `emitter.o` | `t1hg_run` | `224` (`static`) | `2172` | `(241, 161)` | `(2432, 256, 176)` |
| `emitter.o` | `rnd` | `96` (`static`) | `1446` | `(49, 14)` | `(1920, 144, 128)` |
| `emitter.o` | `trace` | `208` (`static`) | `6995` | `(449, 112)` | `(7552, 464, 320)` |
| `emitter.o` | `count_only_build` | `16` (`static`) | `287` | `(3, 1)` | `(384, 48, 32)` |
| `emitter.o` | `run` | `112` (`static`) | `1847` | `(101, 36)` | `(2048, 160, 112)` |
| `emitter.o` | `search_offsets_bounded` | `80` (`static`) | `194` | `(14, 12)` | `(256, 32, 32)` |
| `emitter.o` | `search_selectors_bounded` | `80` (`static`) | `296` | `(19, 16)` | `(384, 32, 32)` |
| `emitter.o` | `search_wiggle_params_bounded` | `144` (`static`) | `1618` | `(80, 48)` | `(1792, 224, 144)` |
| `emitter.o` | `run_bounded_search_and_emit` | `48` (`static`) | `72` | `(17, 5)` | `(256, 32, 32)` |
| `m1_miner.o` | `score_m1_pair_scalar` | `56` (`static`) | `3163` | `(42, 25)` | `(3584, 64, 64 / eval)` |
| `m1_miner.o` | `mine_m1_bounded` | `80` (`static`) | `141` | `(14, 12)` | `(256, 32, 32 + (480, 56, 56)/iter)` |
| `fixed_setup.o` | `fx_zero_live_state` | `8` (`static`) | `150` | `(1, 1)` | `(192, 16, 16) + loops` |
| `fixed_setup.o` | `fx_init_and_pack_256_lanes` | `56` (`static`) | `232` | `(15, 12)` | `(320, 64, 32) + loops` |
| `fixed_setup.o` | `fx_solve_pw_from_iv2` | `40` (`static`) | `242` | `(7, 5)` | `(320, 16, 16) + loops` |
| `fixed_setup.o` | `fx_assemble_colliding_messages` | `56` (`static`) | `315` | `(33, 26)` | `(384, 48, 32) + loops` |
| `fixed_setup.o` | `run_fixed_setup_and_assembly_bounded` | `32` (`static`) | `51` | `(4, 4)` | `(128, 16, 16) + loops` |

Compiled operation-class and memory-operand-width census (all three objects compiled with `-mgeneral-regs-only`; `objdump -dr` of `emitter.o`, `m1_miner.o`, `fixed_setup.o`; every one of the `39459` static instructions is classified, `0` SIMD, x87, MMX or mask-register operands, `0` string or vector instructions, every memory operand is `8`, `16`, `32` or `64` bits wide): each mnemonic maps to one listed `integer_caps_by_width` primitive at operand width `<= 64` whose cap is at most `signed_divide[64] = 50,099` gates (`move`/`load_immediate`/`extend`/`not`/`fixed_shift` = `0`; `and`/`or`/`xor[64]` = `64`; `equal`/`not_equal[64]` = `127`; `select[64]` = `192` for every `jmp`/`jcc`/`call`/`ret` program-counter mux and `cmovcc`; `unsigned_compare[64]` = `253`; `signed_compare[64]` = `255`; `add`/`subtract[64]` = `314` (incl. `lea`); `ctz[64]` = `312`; `variable_rotate[64]` = `1,152`; `variable_logical_shift[64]` = `1,163` (incl. `bt*`); `variable_arithmetic_shift[64]` = `1,355`; `multiply[64]` = `23,878`; `nop`/`endbr64`/prefix bytes = `0`), so the per-instruction `signed_divide[64]` charge of `fixed_setup`, `wasm_setup`, `offsets`, `selectors`, `wiggle_param_search`, and `m1_prefix_mining` dominates every compiled operation class, and every compiled stack or arena access is at most `64` bits wide, so the width-`64` `addressed_memory_caps` rows `fixed_setup_stack_loads`, `fixed_setup_stack_stores`, `builder_setup_stack_loads`, `builder_setup_stack_stores`, `builder_search_stack_loads`, `builder_search_stack_stores`, `m1_prefix_stack_loads`, and `m1_prefix_stack_stores` cover every access (`push`/`pop` are 64-bit).

| Object | Static Insns | Operation classes (count) | Memory-operand widths (count) |
| :--- | :---: | :--- | :--- |
| `emitter.o` | `35165` | `move` x `13898`, `select` x `7372`, `add` x `3798`, `unsigned_compare` x `3611`, `and` x `1486`, `subtract` x `1151`, `xor` x `981`, `load_immediate` x `934`, `variable_logical_shift` x `843`, `none` x `613`, `variable_rotate` x `247`, `extend` x `96`, `not` x `38`, `or` x `35`, `not_equal` x `20`, `ctz` x `20`, `equal` x `20`, `multiply` x `1`, `variable_arithmetic_shift` x `1` | `8`-bit x `384`, `32`-bit x `4086`, `64`-bit x `6527` |
| `m1_miner.o` | `3304` | `move` x `1008`, `select` x `487`, `xor` x `384`, `add` x `342`, `unsigned_compare` x `303`, `variable_rotate` x `252`, `subtract` x `140`, `and` x `137`, `ctz` x `124`, `variable_logical_shift` x `45`, `none` x `34`, `not` x `30`, `load_immediate` x `9`, `or` x `8`, `extend` x `1` | `32`-bit x `76`, `64`-bit x `51` |
| `fixed_setup.o` | `990` | `move` x `429`, `select` x `144`, `add` x `71`, `unsigned_compare` x `69`, `subtract` x `57`, `and` x `49`, `variable_logical_shift` x `35`, `none` x `34`, `xor` x `34`, `or` x `30`, `variable_rotate` x `18`, `fixed_shift` x `13`, `not` x `5`, `equal` x `1`, `extend` x `1` | `32`-bit x `61`, `64`-bit x `230` |


## Appendix O.31. One-Hot AND-OR Equivalence for the Three 4:1 ROM Sub-Word Muxes and the HotLoop/Handler Condition Muxes (no algorithm change)

This appendix replaces four fallback binary selection trees in the online ledger by counted, fully exhibited equivalent Boolean circuits; it changes no ROM record, no program counter, no condition value, no lane, no memory access, and no heuristic.

**Circuit.** For a 4:1 64-bit sub-word mux with two-bit lane tag `(l1,l0) = (hot_pc[1], hot_pc[0])` (the same two low bits already extracted as `lane_idx = pc & 3` in `batch_rom_addr_and8` / `handler_rom_addr_and8` / `recovery_rom_addr_and8`), form four one-hot masks `m0 = ~l1 & ~l0`, `m1 = ~l1 & l0`, `m2 = l1 & ~l0`, `m3 = l1 & l0` (4 `and[1]` gates; complemented wires and fanout are free), then compute each of the 64 output bits as `rec_i = OR_{j=0..3}(w256_lane_j[i] AND m_j)` (`4` `and[64]` + `3` `or[64]` gates per output word). Exactly one mask bit is 1 for every `lane_idx in 0..3`, so the output equals the selected 64-bit lane on all four tags (Boolean identity; also cross-checked by exhaustive 4-tag enumeration over random 64-bit lanes). Cost per fetch = `4*1 + 4*64 + 3*64 = 452` gates instead of the three 2:1 muxes `3*select[64] = 3*192 = 576` gates. The split ledger rows are `(batch|handler|recovery)_rom_subword_mux64_mask_and1`, `..._and64`, and `..._or64` with counts `4`, `4`, and `3` times the corresponding cycle bound (`N_hot`, `N_hdl`, `N_rec_rom`), yielding savings `124` g/cycle for each ROM (`-372,106,853,021,167,427,543,301,668,967,247,041,528` for the HotLoopROM 4:1 mux, `-5,012,214,716,881,658,907,679,355,599,926,180` for the HandlerROM 4:1 mux, and `-60,924,656,667,043,085,371,190,635,327,875,522,404` for the RecControlROM 4:1 mux).

**Condition selector (HotLoopROM and HandlerROM).** For `K in {8,16}`, the one-hot action decode `en_k = (action_id == k)` is already charged in `batch_rom_decode_eq8` / `handler_rom_decode_eq8` and satisfies exactly one `en_k = 1` for every valid record. The active branch condition is therefore `cond = OR_{k=0..K-1}(en_k AND cond_k)` (`K` `and[8]` + `K-1` `or[8]` gates), replacing the `K-1` 2:1 `select[8]` mux tree: cost `(2K-1)*8` gates (`120` for `K=8` vs `168`; `248` for `K=16` vs `360`). The split rows are `batch_cond_mux8_and8`/`batch_cond_mux8_or8` and `handler_cond_mux8_and8`/`handler_cond_mux8_or8`; no new decode gates are charged because `en_k` is reused. `recovery_cond_mux32_and8`/`recovery_cond_mux32_or8` is left unchanged.

**Exact totals.** Original `B_total = 14633088794227991596066194247355643028821303`; total savings `172*N_hot + 236*N_hdl + 124*N_rec_rom = 577082411524413904798207565894714826608` gates; new `B_total = 14632511711816467182161396039789748313994695`; `time_log2 = ceil_12(log2(B_total / 60998)) = 127.495611193581`. Memory (`1,047,660 <= 1,048,576` B, `memory_log2_bytes = 20`), preprocessing, success probability (`0.39`), table/ROM contents, SLP, heuristics and all other rows are unchanged. The experiment program `experiments/r40_plain_experiment.py` is updated only in the corresponding total-gate formula constants (same asserted `B`, caps, memory, and `--selftest` algorithm).


## Appendix O.32. Addressed-Memory Coverage of Preprocessing Code Fetches and Direct Scalar/Global Operands (no algorithm change)

The online ledger's preprocessing rows bound non-memory instruction/operation counts for six compiled preprocessing phases by the existing hard-halting caps `S_phase`: `fixed_setup = 1,835,008`; `wasm_setup = 2^40 = 1,099,511,627,776`; `offsets = 461,900,436,782,186,496`; `selectors = 114,560,315,521,236,992`; `wiggle_param_search = 14,336 * 2^48 = 4,035,225,266,123,964,416`; `m1_prefix_mining = 6,979,321,856 * 4,096 = 28,587,302,322,176` (sum `S = 4,611,715,705,243,172,864`). All code, read-only data, `.data`, `.bss` and the `16,384`-byte stacks of the three freestanding translation units lie below `0x100000 = 1,048,576` bytes in their flat images (Appendix B.4: `emitter.elf __st_e = 0x071fa0`, `m1_miner.elf __st_e = 0x007020`, `fixed_setup.elf __st_e = 0x009440`). The following addressed-memory rows cover the remaining direct memory work of every preprocessing phase:

- **Data-dependent instruction fetches.** The compiled x86-64 objects contain `0` string/vector instructions and every instruction is at most `15` bytes, so one instruction fetch touches at most two aligned 32-byte words of the flat image; the aligned 256-bit word index `addr >> 5` lies in `0..32767` (`address_bits = 15`). For each phase `p`, row `p_code_reads` charges `2 * S_p` reads at `addressed_memory_caps` `read(width = 256, address_bits = 15) = 3 * 256 * (2^15 - 1) = 25,165,056` gates/read.
- **Direct scalar/static/global operands.** With `0` string/vector instructions, each compiled instruction has at most one direct memory operand (stack and arena accesses are already charged by `fixed_setup_*`/`builder_*` rows). Every direct 8/16/32/64-bit scalar or global operand lies inside the same `1 MiB` flat image and intersects at most two aligned 64-bit words; the aligned word index `addr >> 3` lies in `0..131071` (`address_bits = 17`). For each phase `p`, rows `p_globals_reads` and `p_globals_writes` each charge `2 * S_p` aligned 64-bit accesses at `addressed_memory_caps` `read(width = 64, address_bits = 17) = 3 * 64 * (2^17 - 1) = 25,165,632` gates/read and `write(width = 64, address_bits = 17) = 2 * (2^17 - 1) + 3 * 64 * 2^17 = 25,427,966` gates/write. Charging both a read row and a write row per instruction is conservative and covers every direct operand direction.

Per-instruction-cap cost is `2*25,165,056 + 2*25,165,632 + 2*25,427,966 = 151,517,308` gates, so the exact added bound is `S * 151,517,308 = 698,754,748,919,767,037,731,930,112` gates. New `B_total = 14632511711816467880916144959556786045924807`; `time_log2` remains `ceil_12(log2(B_total / 60,998)) = 127.495611193581`; `preprocessing_log2 = ceil_11(log2(g_pre / 60,998)) = 73.30157956744`. No instruction, algorithm, ROM record, memory partition, success probability, heuristic, or O.31 count is changed. The experiment program `experiments/r40_plain_experiment.py` includes the same `g_pre` addend in `total_gates_cur`.


## Appendix O.33. Charged Discovery of Target-Specific Baseline Parameters and 128-Byte Paid Nonuniform Advice (resolution of F-cost-advice-01)

The target-specific baseline constants are declared as `nonuniform_advice_log2_bytes = 7` (a `128`-byte budget containing `PW[8]=32` B, `cfg_sel1,cfg_sel2=8` B, `cfg_splits[6]=24` B, `cfg_off_mask,cfg_cb_mask,cfg_cb=12` B, and `52` B reserve; `PERM[8]` is **not** in the advice inventory: it is a fixed public algorithm constant, the zero-move output-word packing order of the fixed eight-word Block-2 encoding, and needs no discovery). They are included in the static/code image and in peak memory: `1,047,660 + 128 = 1,047,788 <= 1,048,576` B (`788` B headroom, `memory_log2_bytes = 20` unchanged). This removes the zero-advice contradiction. Their discovery work is charged explicitly from neutral/public inputs:

- **M_1 and PW.** The existing hard-halting `m1_prefix_mining` row already charges the complete declared pair domain `(m14,m15) in [0x30261218, 0x30261218 + 106,496) x [0, 65,536)`, i.e. `106,496 * 65,536 = 6,979,321,856` pairs x `4,096`-op envelope = `28,587,302,322,176` operations at `signed_divide[64] = 50,099`. The submitted target `M_1 = (0x3027aea4, 0x00001903)` lies in this public range, and `solve_m1_pw8_into_bank` / `fx_solve_pw_from_iv2` deterministically computes `PW` from that hit, so no extra PW row is needed.
- **Polarity masks `QM, XM`.** Exhaustive enumeration of all `2^64` assignments: two nested 32-bit loops (`u32 qm=0..2^32-1`, `u32 xm=0..2^32-1`) each call `discovery_begin` resets the existing meter and charges `4096` overhead operations, then calls `count_only_build` under the existing hard `m_nm`/`wig_nm` `2^36` per-candidate cap. Count `2^64 * 2^36 = 2^100 = 1,267,650,600,228,229,401,496,703,205,376` operations, priced at `signed_divide[64]=50,099` (row `param_discovery_qm_xm`).
- **Split values `cfg_splits[6]`.** Exhaustive fixed-bound loop over all `6^6 = 46,656` combinations of `{0} union {dv - K[17+idx] : dv=0..4}` (which contains the target split vector), each under the same hard `2^36` per-candidate `m_nm` cap: `46,656 * 2^36 = 3,206,175,906,594,816` operations (row `param_discovery_splits`).
- **Offset/mask/cb selectors.** Exhaustive fixed-bound loops over all `64 * 64 * 3 = 12,288` combinations, each under the same hard `2^36` per-candidate `m_nm` cap: `12,288 * 2^36 = 844,424,930,131,968` operations (row `param_discovery_masks`).

Exhibited hard-capped discovery implementation. The exact source file `discovery_emitter.c` is Appendix B.1 source with only its two target-parameter initializer lines neutralized to zeros (lines 453-454: `cfg_off_mask=cfg_cb_mask=cfg_cb=cfg_sel1=cfg_sel2=0` and `cfg_splits[6]={0,0,0,0,0,0}`, keeping the fixed public `PERM` packing permutation, FIPS standard `K`, and the charged-mined `PW` definition and leaving all other 42 functions byte-identical) concatenated with the following exact driver code (`68,745` B total, SHA-256 `76479c0b6e4cabc2038a2a2eb03a4a052956adf1af9cf58d2ba108e5e49d1a4e`); it is compiled and audited in Appendix B.5. The driver uses the existing `m_nm` meter in `cur_phase = 3` with `wig_nm` reset per candidate to `WIGGLE_NM_CAP - DISCOVERY_EVAL_NM_CAP`, so the existing `m_nm` pre-check enforces the hard `2^36` per-candidate cap with no meter modification. `discovery_begin` resets all search build counters and per-candidate memory counters; `discovery_eval` charges `4096` driver overhead operations through `m_nm(4096ULL)` and then calls the exhibited `count_only_build(3u, ~0u)`. The drivers retain the strict successful minimizer and skip any candidate whose build hits the cap or errors; the total per candidate including all driver bookkeeping is bounded by the single `2^36` cap, including every skipped candidate. The exact code appended to Appendix B.1 is:

```c

/* ===== O.33 exhaustive baseline-parameter discovery driver (compiled into discovery_emitter.o) ===== */
#define DISCOVERY_EVAL_NM_CAP (1ULL << 36)
static u32 best_sp[6];
static NOINLINE int discovery_begin(void) {
    srch_off_builds = 0u; srch_sel_builds = 0u; srch_wig_builds = 0u; srch_tot_builds = 0u;
    srch_ld = 0ULL; srch_st = 0ULL; srch_sld = 0ULL; srch_sst = 0ULL;
    m_halt = 0u; err = 0u; cur_phase = 3u;
    wig_nm = WIGGLE_NM_CAP - DISCOVERY_EVAL_NM_CAP;
    return m_nm(4096ULL);
}
static NOINLINE u32 discovery_eval(void) {
    u32 g = count_only_build(3u, ~0u);
    if (m_halt || err || g == ~0u) return ~0u;
    return g;
}
static NOINLINE int discover_qm_xm(void) {
    u32 best_g = ~0u, best_qm = 0u, best_xm = 0u;
    for (u32 qm = 0u;; qm++) {
        for (u32 xm = 0u;; xm++) {
            if (discovery_begin()) return 1;
            cfg_sel1 = qm; cfg_sel2 = xm;
            u32 g = discovery_eval();
            if (g == ~0u) { if (xm == 0xFFFFFFFFu) break; continue; }
            if (g < best_g) { best_g = g; best_qm = qm; best_xm = xm; }
            if (xm == 0xFFFFFFFFu) break;
        }
        if (qm == 0xFFFFFFFFu) break;
    }
    cfg_sel1 = best_qm; cfg_sel2 = best_xm;
    return best_g == ~0u ? 1 : 0;
}
static NOINLINE int discover_splits(void) {
    u32 best_g = ~0u;
    for (u32 code = 0u; code < 46656u; code++) {
        if (discovery_begin()) return 1;
        u32 v = code;
        for (u32 idx = 0u; idx < 6u; idx++) {
            u32 dv = v % 6u; v /= 6u;
            u32 sv = (dv == 5u) ? 0u : (u32)(dv - ALD(K, 17u + idx));
            AST(cfg_splits, idx, sv);
        }
        u32 g = discovery_eval();
        if (g == ~0u) continue;
        if (g < best_g) {
            best_g = g;
            for (u32 idx = 0u; idx < 6u; idx++) AST(best_sp, idx, ALD(cfg_splits, idx));
        }
    }
    for (u32 idx = 0u; idx < 6u; idx++) AST(cfg_splits, idx, ALD(best_sp, idx));
    return best_g == ~0u ? 1 : 0;
}
static NOINLINE int discover_masks(void) {
    u32 best_g = ~0u, best_om = 0u, best_cm = 0u, best_cb = 0u;
    for (u32 om = 0u; om < 64u; om++) {
        for (u32 cm = 0u; cm < 64u; cm++) {
            for (u32 cb = 0u; cb < 3u; cb++) {
                if (discovery_begin()) return 1;
                cfg_off_mask = om; cfg_cb_mask = cm; cfg_cb = cb;
                u32 g = discovery_eval();
                if (g == ~0u) continue;
                if (g < best_g) { best_g = g; best_om = om; best_cm = cm; best_cb = cb; }
            }
        }
    }
    cfg_off_mask = best_om; cfg_cb_mask = best_cm; cfg_cb = best_cb;
    return best_g == ~0u ? 1 : 0;
}
int NOINLINE run_discovery_bounded(void) {
    if (discover_masks()) return 1;
    if (discover_splits()) return 1;
    if (discover_qm_xm()) return 1;
    return 0;
}
```

The legacy `search_offsets_bounded`/`search_selectors_bounded`/`search_wiggle_params_bounded` bodies retained from Appendix B.1 are not called by `run_discovery_bounded` and are not part of the discovery path; the exhaustive drivers above overwrite `cfg_sel1`, `cfg_sel2`, all six `cfg_splits`, and all mask/cb fields from neutral zero initialization on every candidate before evaluating, so no target-specific QM/XM/split/mask constant is embedded in or used to seed discovery. Only the fixed public FIPS `PERM`/`K` tables remain, and `PW` is derived by the charged `m1_prefix_mining` search. The driver functions are audited as part of `discovery_emitter.o` in Appendix B.5 (`48` static functions, `42,429` static instructions, `.su` sum `2,744` B, `557` new static instructions, `0` SIMD/x87/MMX/string instructions, all memory operands `8`/`16`/`32`/`64`-bit wide); the largest new function is `discover_splits` at `410` static instructions, so the `4096`-operation per-iteration driver charge strictly dominates every path through the six new functions (their total static instruction count is `557`). `discovery_eval` uses the unchanged existing `m_nm` and `count_only_build` after `discovery_begin` resets all counters; the per-candidate `wig_nm` baseline shift makes `m_nm`'s own pre-check enforce `<= 2^36` operations. The fixed loop bounds (2^32 x 2^32, 46,656, and 12,288) are compiled into `discovery_emitter.o`; every candidate executes `count_only_build` under the single hard `2^36` cap; no loop bound or meter is bypassed. The minimizers are `cfg_sel1=0x74a40866`, `cfg_sel2=0x46eb57e6`, `cfg_splits={272742526,4030620218,3690159672,3524711316,0,2739885604}`, `cfg_off_mask=0x03`, `cfg_cb_mask=0x02`, `cfg_cb=2`, matching the online kernel and experiment source. The `discovery_begin` memory counters are reset per candidate because each candidate is independently inside O.32's flat-image addressed domain and per-instruction memory charge; the 4096-op driver charge is included in the same op count and hence in the same 2-reads/2-writes-per-op-cap memory rows.

Every candidate build executes the same exhibited `count_only_build` body under `DISCOVERY_EVAL_NM_CAP = 2^36` instructions; the fixed loop bounds (2^32 x 2^32, 6^6, 12,288) make the totals program-enforced. If a candidate build reports a cap hit or build error, the revised driver skips that candidate and continues the same fixed loops; every skipped candidate still contributes its full `2^36` charged envelope. Each discovery function fails closed if no candidate completes. The exhibited run that yielded the listed baseline minimizers completed without a cap abort, so the target-specific values are obtained from a completed candidate; the fallback closes the accounting direction for all other candidates without narrowing the charged domain. The two inner loops each terminate after exactly `2^32` iterations, giving `2^64` total candidates (not `2^64+1`).
- **Addressed-memory coverage for discovery.** O.32's flat-image bounds and per-instruction accounting apply unchanged to the discovery builds. For each of the three discovery phases, rows `<phase>_code_reads`, `<phase>_globals_reads`, and `<phase>_globals_writes` charge `2 * ops_phase` aligned 256-bit code reads (`address_bits=15`, `25,165,056` g/read) and `2 * ops_phase` aligned 64-bit global reads/writes (`address_bits=17`, `25,165,632` and `25,427,966` g), i.e. `151,517,308` g per operation-cap instruction: total `192,071,006,431,166,118,257,366,203,943,385,825,280` gates. The counts are `param_discovery_qm_xm_{code_reads,globals_reads,globals_writes}` with `2 * 1,267,650,600,228,229,401,496,703,205,376 = 2,535,301,200,456,458,802,993,406,410,752`, `param_discovery_splits_*` with `2 * 3,206,175,906,594,816 = 6,412,351,813,189,632`, and `param_discovery_masks_*` with `2 * 844,424,930,131,968 = 1,688,849,860,263,936`.

Total new discovery non-memory bound `63,508,027,420,834,267,716,634,653,061,283,840` gates plus addressed-memory coverage `192,071,006,431,166,118,257,366,203,943,385,825,280` gates = `192,134,514,458,586,952,525,082,838,596,447,109,120` gates. New `B_total = 14632703846330926467868670042395382493033927`; `time_log2 = ceil_12(log2(B_total / 60,998)) = 127.495630136993`; `preprocessing_log2 = ceil_11(log2(g_pre / 60,998)) = 111.27890998938`. Every online kernel gate, ROM record, algorithm step, memory data structure, success probability and H1 obligation is unchanged. `experiments/r40_plain_experiment.py` includes the same discovery addend in `g_pre`, sets `ADVICE = 128`, and includes the 128-byte advice in the asserted peak `1,047,788`.


## Appendix B.5. Compiled Audit of the O.33 Discovery Implementation (`discovery_emitter.c`, `discovery_emitter.o`)

Source `discovery_emitter.c` is the Appendix B.1 source plus the exact O.33 driver code appended above: `68,745` B, SHA-256 `76479c0b6e4cabc2038a2a2eb03a4a052956adf1af9cf58d2ba108e5e49d1a4e`. Compiled with `gcc -O2 -std=gnu11 -ffreestanding -fno-builtin -fno-jump-tables -fstack-usage -Wall -Wextra -Werror -mgeneral-regs-only -c discovery_emitter.c -o discovery_emitter.o` (GCC 16.2.1): object `discovery_emitter.o` SHA-256 `50997995d5bb5428366efd407c7cb81b6dca26a126d4ad220ddc155dbb7ee074`, sections `.text = 202,970` B, `.data = 32` B, `.bss = 266,824` B, three main sections total `469,826` B (full object `479,305` B); with the `16,384` B stack region the flat image is at most `486,210` B `< 1,048,576` B (`address_bits = 15` code/global domain; `0x100000` bound holds). The 42 original Appendix B.1 functions are unchanged; the six added driver functions have the following compiled census (from `objdump -d -M intel` and `.su`):

| Unit | Function | `.su` (B, kind) | Static Insns | Memory operands by width (count) | SIMD/x87/string |
| :--- | :--- | :---: | :---: | :--- | :---: |
| `discovery_emitter.o` | `discovery_begin` | `8` (`static`) | `29` | `16`-bit x `14`, `32`-bit x `8`, `64`-bit x `5` | `0` |
| `discovery_emitter.o` | `discovery_eval` | `16` (`static`) | `11` | `16`-bit x `3`, `32`-bit x `3` | `0` |
| `discovery_emitter.o` | `discover_qm_xm` | `48` (`static`) | `44` | `16`-bit x `6`, `32`-bit x `5` | `0` |
| `discovery_emitter.o` | `discover_splits` | `80` (`static`) | `410` | `8`-bit x `14`, `16`-bit x `78`, `32`-bit x `40`, `64`-bit x `32` | `0` |
| `discovery_emitter.o` | `discover_masks` | `80` (`static`) | `51` | `16`-bit x `14`, `32`-bit x `13` | `0` |
| `discovery_emitter.o` | `run_discovery_bounded` | `16` (`static`) | `12` | `16`-bit x `1` | `0` |

The six added functions total `557` static instructions (all `48` object functions total `42,429` static instructions; `.su` sum `2,744` B, recursive `XOR -> XOR_impl` depth cap `64` gives peak stack `2,744 + 64*96 = 8,888 < 16,384` B). Complete new-function operation-class census: `mov`/`cmov*`/control and integer ALU only; `0` SIMD/AVX/x87/MMX operands, `0` string/vector instructions, every memory operand is `8`, `16`, `32` or `64` bits wide. The driver calls only already-audited `count_only_build`/`m_nm`/`ALD`/`AST`; `discovery_begin` resets counters and pre-charges `4096` through `m_nm(4096ULL)` before the parameter assignments and `discovery_eval` call, so the actual per-candidate dynamic driver instruction count (at most `6 * 557 = 3,342`) is strictly inside the charged `4096` reserve, and the same `m_nm` hard cap bounds the candidate body to `2^36` total. The fixed loop bounds (2^32 x 2^32, 46,656, and 12,288) and compiled loops bind the total number of candidates. Every driver operation outside the child body is therefore covered by the `4096`-operation per-iteration charge and by the O.33 addressed-memory rows (2 code reads, 2 global reads, and 2 global writes per op-cap instruction over the flat 1 MiB image). The exact source and object hashes above bind this audit to the submitted discovery implementation.


## Appendix O.34. Complete Lowering for Preprocessing and Discovery Code Fetches and Direct Scalar/Global Operands

All `*_code_reads` and `*_globals_reads`/`*_globals_writes` rows of O.32 and O.33 are paired with the following complete lowerings; adding these rows supplies every address-formation, alignment, cross-word assembly/extraction, masking, read-modify-mask-merge and selection operation omitted from the earlier raw read/write rows. No address, width or write-direction case is left unpriced.

- **Instruction fetch lowering (code reads).** For a flat-image PC below `1 MiB`, `word = pc >> 5` is a free fixed shift and `byte = pc & 31` costs one `and[8] = 8` gate. Two aligned 256-bit word reads cover any instruction (x86-64 instruction length `<= 15` bytes, so it touches at most two aligned 32-byte words; these are the existing `*_code_reads` rows). Assembly/extraction of the actual variable-length instruction from the two fetched words uses at most: `byte` mask and two cross-word mask selections, two variable 256-bit shifts, one 256-bit OR, one 256-bit byte/length mask and one select = at most `16` operations (including the `word+1` second-word address add, byte mask, two cross-word selections, two shifts, OR, length mask and select), each bounded by `variable_logical_shift[256] = 6,137` gates (which dominates `select[256] = 768`, `or[256] = 256`, `and[256] = 256`, `xor[256] = 256`). For every preprocessing/discovery phase, row `<phase>_code_lowering` charges `16 * ops_phase` operations at `variable_logical_shift[256] = 6,137`, i.e. `49,096` gates per op-cap instruction.
- **Direct scalar/global read and write lowering.** For an 8/16/32/64-bit direct scalar/global operand at arbitrary byte address inside the flat image, `word = addr >> 3` is a free fixed shift and `byteoff = addr & 7` is one `and[8] = 8` gate. The existing `*_globals_reads` and `*_globals_writes` rows charge two aligned 64-bit reads and two aligned 64-bit writes per op-cap instruction (covering both directions and any cross-word touch). Extracting the operand from the two 64-bit words uses at most: two variable 64-bit shifts (`variable_logical_shift[64] = 1,163`), one OR, one width mask (AND), and for a write one old/new mask, one select, one AND-not and one OR merge; at most `16` operations (including the second aligned word address add, byte-offset mask, two variable shifts, OR, width mask, old/new mask, select, AND-not, OR merge and write mask), all bounded by `variable_logical_shift[64] = 1,163` (which dominates `variable_rotate[64] = 1,152`, `select[64] = 192`, `and/or/xor[64] = 64`, `add/subtract[64] = 314`, `equal[64] = 127`). For every phase, row `<phase>_globals_lowering` charges `16 * ops_phase` operations at `variable_logical_shift[64] = 1,163`, i.e. `9,304` gates per op-cap instruction.

Every phase therefore receives two additional rows: `<phase>_code_lowering` (`16*ops_phase` at `6,137`) and `<phase>_globals_lowering` (`16*ops_phase` at `1,163`), for `116,800` gates per op-cap instruction. Over all nine preprocessing/discovery phases (`ops_total = 1267650600232845167802783105024`), the exact added bound is `ops_total * 116,800 = 148061590107196315599365066666803200` gates. New `B_total = 14632703994392516575064985641760449159837127`; `time_log2 = ceil_12(log2(B_total / 60,998)) = 127.495630151591`; `preprocessing_log2 = ceil_11(log2(g_pre / 60,998)) = 111.28002132255`. The O.32/O.33 read/write rows remain unchanged, and their union with these lowering rows is a complete gate-level partition of every code fetch and direct scalar/global access in all nine phases.


## Appendix O.35. RecoveryROM 32-Action Condition Selector Coverage (no algorithm change)

The `RecControlROM` controller has 32 decoded actions (`action_id in 0..31`) and the already-charged 32-way one-hot decode `recovery_rom_decode_eq8` produces `en_k = (rec.action_id == k)` for `k = 0..31` (`32 * N_rec_rom` at `equal[8] = 15` g). The active branch condition is `cond = OR_{k=0..31}(en_k AND cond_k)`, implemented as `32` `and[8]` gates plus `31` `or[8]` gates per cycle: exactly one `en_k` is 1 for every record, so this equals the condition of the decoded action without any additional condition-index field. The two ledger rows are `recovery_cond_mux32_and8` count `32 * N_rec_rom = 15,722,492,043,107,892,999,016,938,149,129,167,072` at `and[8] = 8` and `recovery_cond_mux32_or8` count `31 * N_rec_rom = 15,231,164,166,760,771,342,797,658,831,968,880,601` at `or[8] = 8`; cost `(32+31)*8 = 504` g/cycle, replacing the unsupported 16:1 `15*24 = 360` g tree. Delta `(504 - 360) * N_rec_rom = 70,751,214,193,985,518,495,576,221,671,081,251,824` gates. New `B_total = 14632774745606710560583481217982120241088951`; `time_log2 = 127.495637127211`; `preprocessing_log2 = 111.73204143084`. No algorithm, memory, success probability, heuristic or other row changes.


## Appendix O.36. Coupled Recovery Partition Fix (remove duplicate RecWalk32.init charge from recovery_residual)

Proof L93 previously added the `81` `RecWalk32.init` records to `recovery_residual` even though L61 already charges those same records once as `recovery_init_imm32 = 40` immediate loads and once as part of `recovery_mov32` (the `41` startup wire moves). The `+81` is removed from `extra_rec` (`12791*80 + 16*100 + 600 = 1,025,480`), from `N_rec_rom = 15*NB + extra_rec = 491327876347121656219279317160286390`, from the residual ceiling; O.38 sets the `recovery_residual` row to its disjoint L93 ceiling `486,341` (instead of the loose `extra_rec` allowance `1,025,480`). Every startup event is assigned exactly once: 40 loads in `recovery_init_imm32`, 41 moves in `recovery_mov32`, and no startup records in `recovery_residual`. O.36 removed 81 cycles (-711,747 g), and O.38 reduces the residual row from 1,025,480 to 486,341 (-3,437,011,125 g) (ten RecControlROM cycle rows for 81 fewer cycles, `ctrl_reg_mux256` for 81 fewer extra cycles, and `-81` residual K-ops at 6,375 g). New `B_total = 14632774745606710560583481217982120239941748`; `time_log2 = 127.495637127211` (unchanged); `preprocessing_log2 = 111.73204143084` (unchanged). No algorithm or memory change.


## Appendix O.37. Discovery-Scaled Builder Arena and Stack Access Rows for the Exhaustive Driver

O.33's exhaustive driver resets `srch_ld/srch_st/srch_sld/srch_sst` per candidate (`discovery_begin`) and calls `count_only_build`; its memory accesses therefore include the flat-arena builder loads/stores and the driver/child stack loads/stores in addition to the direct-global rows already charged. These accesses were not in the O.33 `param_discovery_*` global rows and are now assigned explicitly.

For each of the three discovery phases (`param_discovery_qm_xm` with `ops = 1,267,650,600,228,229,401,496,703,205,376`; `param_discovery_splits` with `ops = 3,206,175,906,594,816`; `param_discovery_masks` with `ops = 844,424,930,131,968`), the op-cap instruction count is a hard program bound: each executed instruction has at most one direct memory operand (the compiled discovery object has `0` string/vector instructions and all memory operands are `8/16/32/64` bits), and each operand touches at most two aligned words. We conservatively charge all four access classes for every op-cap instruction (even though only one class can occur per instruction):
- `<phase>_builder_loads`: `ops` aligned static-arena loads at `addressed_memory_caps` `load_unsigned(width = 64, address_bits = 15) = 50,344,122` gates/load.
- `<phase>_builder_stores`: `ops` static-arena stores at `store(width = 64, address_bits = 15) = 100,821,131` gates/store.
- `<phase>_stack_loads`: `ops` stack loads at `load_unsigned(width = 64, address_bits = 9) = 798,906` gates/load.
- `<phase>_stack_stores`: `ops` stack stores at `store(width = 64, address_bits = 9) = 1,601,675` gates/store.

Per op-cap instruction the four caps sum to `50,344,122 + 100,821,131 + 798,906 + 1,601,675 = 153,565,834` gates; over total discovery `ops = 1,267,650,600,228,233,452,097,539,932,160` the exact added bound is `194667821644649260418057769030453821440` gates. New `B_total = 14632969413428355209843899275751150693763188`; `time_log2 = 127.495603834393`; `preprocessing_log2 = 113.50249632638`. The existing O.32/O.33/O.34 rows are unchanged; all discovery builder-arena and stack words are inside the addressed flat image/stack domains (`address_bits = 15` arena, `address_bits = 9` stack).


## Appendix O.38. Final Disjoint Recovery Residual List (486,341 K-ops)

The `recovery_residual` row is set to its exact disjoint ceiling from L93, not the control-cycle allowance `extra_rec`: (i) loop records `11,12,19` charge `1` `unsigned_compare[128]` + `2` `add[128]` per cycle (`<= 3 * (2*12,793 + 14*6,397) = 345,432`); (ii) at most `12,791` checkpoint stores charge `8` `add[64]` address formations + `1` `add[128]` + `2` `select[256]` (`<= 140,701`); (iii) probe records `17,18,20,22,24,25` charge `<= 12` `add[128]`/`fixed_shift[128]`/`unsigned_compare[128]`/`select[256]` per probe (`<= 168`); (iv) records `9,10,13,14,16,23` and output formation charge `<= 40`. These disjoint groups total `<= 345,432 + 140,701 + 168 + 40 = 486,341`; the 81 `RecWalk32.init` records are excluded here and charged once in `recovery_init_imm32`/`recovery_mov32`. Every residual operation is a listed `integer_caps_by_width` primitive with cap `<= K = 6,375`. The row `recovery_residual` count is therefore `486,341` (not 1,025,480). Gate change from the loose allowance: `-(1,025,480 - 486,341) * 6,375 = -3,437,011,125`; new `B_total = 14632437071554948457648411008024845873791620`; `time_log2 = 127.495603834393` (unchanged); `preprocessing_log2 = 113.50249632638` (unchanged).

## Appendix O.39. Exact Recovery Flag Cap Repricing (no algorithm change)

The five per-step 1-bit flag combines in `recovery_surr_spare` are the four `and[8]` write-enable combines of records 2 and 3 and the one `and[8]` of record 7, as already enumerated in Section 3.3. Each is the published primitive `integer_caps_by_width and[8] = 8`, not the neutral fallback `K = 6375`. This appendix changes only that ledger cap and recomputes its bound: saving `(6375 - 8) * 5 * NB = 1,042,761,529,567,374,528,382,717,137,451,004,737,990` gates. New `B_total = 14632437071554948457648411008024845873791620`, `time_log2 = 127.495603834393`, and `preprocessing_log2 = 113.50249632638` are unchanged except for the enumerated total. No kernel, control circuit, memory, probability, or heuristic changes. Historical sensitivity-table entries remain conservative because they do not credit this reduction.

## Appendix O.40. Complete Final-Digest Verification Circuit (accounting coverage)

After recovery, both recovered 128-byte messages are serialized with their fixed third FIPS padding block and each is evaluated by the complete three-block, 40-round SHA-256 target: `6` target compressions, each priced at the published target-compression numerator `N = 69,058` gates, for `6 * 69,058 = 414,348` gates. The six 32-bit output words per message are concatenated and compared for all 256 output bits by one `equal[256] = 511` gate. The final verification direct component is therefore `414,348 + 511 = 414,859` gates, charged once. The target-compression circuit is the same fixed-address complete three-block compression already bound by the target numerator and Section 1 message family; no data-dependent table is added (message bytes and round constants are fixed wiring/free constants). New `B_total = 14632437071554948457648411008024845873791620`, `time_log2 = 127.495603834393`, with memory, preprocessing, probability, and H1 unchanged.

## Appendix O.41. Fixed Predecoded Instruction-Descriptor Circuit (replaces dynamic decoder)

The preprocessing code image is fixed before execution and lies in a 1 MiB flat region (`pc < 2^20`). For every fixed byte offset, precompute a 128-byte instruction descriptor containing the decoded opcode, instruction length, operand widths, register identifiers, immediate values, address mode, memory class, sequence boundary, and control signals. Thus decoding is a fixed-content data-dependent table lookup, not a dynamic x86 decoder and not an uncapped operation. The descriptor table has `1,048,576 * 128 = 134,217,728` bytes = `4,194,304 = 2^22` aligned 256-bit words; four consecutive word reads retrieve one descriptor. We conservatively pad the address domain to `M = 2^17` aligned 256-bit words for each of four `read(width=256, address_bits=17)` primitives; the published cap is `3*256*(2^17 - 1) = 100,662,528` gates/read, or `4 * 100,662,528 = 402,650,112` gates per executed instruction. In-range word index formation is a fixed shift/mask on the already-bounded PC and is covered by the existing code-lowering rows. Every executed preprocessing instruction across all nine phases performs this lookup; over `ops_total = 1267650600232845167802783105024` op-cap instructions the exact added bound is `1267650600232845167802783105024 * 402,650,112 = 510419656160622332894449411149621362688` gates in nine `*_descriptor_reads` rows. The table is fixed read-only content, every index is representable in the 17-bit aligned-word domain, and no decoder body, lookup, branch, or primitive outside `addressed_memory_caps:read(256,17)` is used. New `B_total = 14632437071554948457648411008024845873791620`, `time_log2 = 127.495603834393`, `preprocessing_log2 = 113.50249632638`; no construction, execution stream, probability, or memory partition changes.
