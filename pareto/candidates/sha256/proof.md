# SHA-256 R=40 `S7 K=512` Zero-Trie 9-Bit Algebraic Cube + Shared `k_p=4` Pre-Filter + `16.000 B/core` (`M=61,440`) — `107.407377977103` @ `mem=20`

## 1. Executive Summary & Exact Ledger Result
- **Target:** `sha256-r40` (unmodified 40-round FIPS-180-4 SHA-256, standard IV, Davies-Meyer feed-forward, two distinct 128-byte messages `B_0||M_L` and `B_0||M_R` + FIPS padding `len=1024b`), `D_40=60998`, `N_40=69058`, cost model `collision-gates-v3` (`hashsmash-gate-ledger-v3`).
- **Result:** `absolute_gate_work_bound = 13126777450546630997603733837845193856` gates, **`time_log2 = 107.407377977103`**, **`memory_log2_bytes = 20`** (`PEAK_RAM = 1,038,200 B <= 1,048,576 B`, `10,376 B` spare), `preprocessing_log2 = 104.255179725175`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39` (`bonf10_beta16_1f >= 0.427500 >> 0.39` via exact MVT concavity).
- **Gain vs Predecessor `f88b8365-4678-4d4a-850b-99437f467fbc` (`108.962170648134`):** **`-1.554793 b`** (`2^1.5548x` fewer canonical gate equivalents!).
- **Standalone Freestanding C99 Engine:** `r40_s7_k512_kp4.c` (`141,669` bytes, `2,432` lines, `sha256 = ccc18b0abb24a4643032182f4b3b6b6d5dd11b27ef3270cb8f10ae4b69c3d98e`, `gcc -Os -std=c99 -ffreestanding -Wall -Wextra -Werror`, `nm -u` EMPTY, `.text=85,034 B`, `.data=4 B`, `.bss=1,032,900 B`, `.rodata+.cst16=640 B`, zero lookup tables, zero advice).
- **Core Breakthroughs:** (1) Zero-trie `S7 K=512` 9-bit algebraic GF(2) cube (`t0..t8`, `0 B` `.bss` trie) cutting `F_13` from `9,472/2^32` (`18.790547 b`) to `512*8,192=2^22/2^32` (`10.000000 b`, `-8.790547 b` exact!) with parity-forced `eq13` (`t0@3,t1@6,t2@10,t3@14,t4@16,t7@26,t8@27` forced, `t5@18,t6@20` eliminated) and twin-parameterized `extract_f12_bitslice` (constant `f12_vm=0e0ba674`, 3 constant affine rows `21,29,31`, cutting max `eq12` steps `2x` to `198,784`); (2) Shared `k_p=4` (`A38[31:28]==0`) pre-filter spending `+4.00 b` of Phase-1's spare headroom to eliminate `15/16` of Phase-2 draws before `ab=7` compaction (`B=32,768`, `Bs=1,024`, `cap=128`, deterministic `batch_cnt<2560`) and `8x`-unrolled Batcher `sort(4096)` + `15x merge(4096,2560)`; (3) Compact `16.000 B/core` layout (`g_pay0=win_lo[31:0], g_pay1=win_lo[63:32], g_pay2=a39[31:0], g_pay3=a38[27:0]|(win_hi[3:0]<<28)`) scaling `M` from `36,864` to **`61,440 = 15 x 4,096`** (`-0.737 b`!) inside `mem=20` with full 64-bit `(a38,a39)` match and window-replay reconstruction.
- **Cross-Round Note:** The same multi-way `dW[12]` zero-trie algebraic-cube superposition (`K=128..512+`) applies directly to `R=41` and `R=39` differential schedules as future work without changing this `R=40` construction.

## 2. Zero-Trie `S7 K=512` Algebraic Cube & Twin-Parameterized `F_12`
All `512 = 2^9` `dW[12]` twins share the exact `f88b8365` `S7` differential constants (`dw15=eeffe000, dw14=0a020000, dw13=7cfc3e80, dw11=ffe03000, dw10=0c03b998, dw9=4001843f, dw4=8303c180, img6=ffe03000, f12_vm=0e0ba674, f13_vm0=05045e80, w16_ref=d758a53a, w15_l=95393ca9, w14_l=cb105a25, w4_ref=b1804e88, w5_ref=55555555`). Parameterizing `t in {0..511}` (`t0..t8`, `p78=t7|t8`):
- `rc(t) = (1<<2)|(t0<<3)|((t0^1)<<4)|(t0<<5)|((t1^1)<<6)|(t1<<7)|(3<<8)|((t2^1)*0x1C00)|(t2<<13)|(t3<<14)|((t4^1)<<16)|(t4<<17)|(t5<<18)|(1<<19)|((t6^1)*0xF00000)|(t6<<24)|((t7^1)<<26)|((t7^t8^1)<<27)|((p78^1)*0x70000000)|(p78<<31)`, `d12(t) = rc(t) - dw4`.
- `f12_vv(t) = ((t0^1)<<2)|(t0<<4)|((t1^1)<<5)|(t1<<6)|((t2^1)<<9)|(t2<<10)|(t3<<13)|((t4^1)<<15)|(t4<<16)|(t5<<17)|(t6<<19)|(t7<<25)|((t8^1)<<26)|(t8<<27)`.
- **Constructive Runtime Verification (`bind_preproc_sel()`, zero advice):** Loops `t=0..511` verifying `pp_build_sheet(0,d12(t),x12,-dw11-img6)` gives `g_pp_vm==x12`, `g_pp_vv==f12_vv(t)`, `g_pp_gf.pv==0xAE2BA674`, and constant `F_12` affine rows `21` (`w21=w17^w0^1`), `29` (`w29=w25^w8`), `31` (`w31=w20^w16^1`), plus both `F_13` (`dw13, x13=f13_vm0|0x80000000, -d12(t)`) and `F_4` (`dw4, x13, -d12(t)`) sheets succeed and `dw12_base=0x01f59e2c` occurs in `{d12(t)}`. Live check: `512/512` distinct twins, `512/512` `g12/g13/g4` valid, `512/512` unmodified 40R `expand40` differential equations satisfied, `0/20,000` mismatches vs exact `3,866`-node GF(2) trie.
- **Parity-Forced `eq13`:** Fixed `w` bits: `w7=w9=w10=w11=w14=0`, `w12=w18=1`, `w20=w5^t0`, `w21=w6^t0`, `w22=1^w1^t4`, `w23=1^w8^t1`, `w24=w20^w3^t5`, `w26=w22^w5^t6`, `w27=1^w16^t2`, `w28=w0^t7`, `w29=1^w1^t8`, `w31=w20^w16^t3`. Free `t` bits are solved without branching by `eq13_step_force_rcb` (`t0@3, t1@6, t2@10, t3@14, t4@16, t7@26, t8@27`), and `t5@18=w5^w3^t0`, `t6@20=w5^w1^t4` are eliminated directly.
- **Twin-Parameterized `extract_f12_bitslice`:** Under `u=~w`, fixed bits come from `f12_vv(t9)` and the three constant affine rows yield `u21=u17^u0`, `u29=u25^u8^1`, `u31=u20^u16`, reducing `m2` from `32` to `16` and halving worst-case steps from `395,392` to `198,784` (`8,746,496 g/call`).
- **Measured `F_12 | F_13` Parity (`N=100M` each, 4-core):** `f88_base`: `bw=601 (6.01e-6), n12_pos=177 (19.108 b), sum_n12=1,800 (15.762 b, avg|pos=10.17)`; `s7_cube512`: `bw=600 (6.00e-6), n12_pos=188 (19.021 b), sum_n12=1,988 (15.618 b, avg|pos=10.57)` — statistical parity confirming full `S7` `F_12|F_13` transfer.
- **Real `phase1_run_window` Census (`N=268,435,456` `B=1` 148b Kreyvium outers):** `nb1=0.747942, nb2=0.584647, nb3=nb4=0.473605, nb6=0.399766, nb12=0.113908, nlo2=3.000025 (max=14), hi20=4.782608 (max=6600), f13=261,683 (ratio=0.9982 vs 2^22/2^32, bad_ds0=0)`. `67.1M` census: `f13 Fano=7.3251, nb12 Fano=0.9366`.

## 3. Shared `k_p=4` Pre-Filter, `16.000 B/core` Memory Envelope & `H1/H4/H6/H7/H8`
- **Memory Layout (`memory_log2_bytes = 20`, `1,048,576 B` cap):** `g_pay0..3[7680]` (`blk8_u32_t`, 32B aligned, `983,040 B` = `16.000 B/core` for `M=61,440=15x4,096`), aliased `g_buf[6656]` (`26,624 B`), `g_draw_k[2560]` (`10,240 B`), `g_draw_bi[4096]` (`u16`, `8,192 B`), `g_sub_k[128]+g_sub_bi[128]` (`768 B`), `g_r11_r10_union+g_s3_union` (`1,536 B`), `ext/f6/out` arrays (`928 B`), structs/scalars (`1,432 B`), alignment pad (`140 B`) = `.bss=1,032,900 B` exact. Compiled `gcc -Os -std=c99 -ffreestanding -Wall -Wextra -Werror -fstack-usage`: `.data=4 B, .bss=1,032,900 B, .rodata+.cst16=640 B`, deepest call-chain stack (`attack:16 + phase2:32 + sw:464 + batch:272 + ch:192 + verify_pair:144 + chk2:240 + recon:16 + p1:1064 + hi20:432 + on_f13:320 + close:704 + confirm:608 + c40:152`) = `4,656 B`, **`PEAK_RAM = 1,038,200 B <= 1,048,576 B` (`10,376 B` spare)**.
- **Phase-2 Batching & `H1` 12-Wise Exact Rational Moment Bounds:** `B_WIN=65,536` draws/sw = `2` batches x `32,768` draws (`bi` in `0..32,767`, `15` bits, bijective `w15 = (batch<<16)|((bi&0x7FC0)<<11)|((bi&0x3F)<<26)`). Each batch has `32` sub-batches x `1,024` draws (`mu=64`), `ab=7` cap `128` (`d_rem=63` exact 1-hit reserve): exact rational `12`-wise Markov `E[(X-mu)^12]/63^12 = 1.523e-7/sub` (`4.872e-6` union over 32 sub-batches; i.i.d. KL tail `2.066e-12`). Deterministic `batch_cnt < 2560` caps `ab=7` writes at `5,120/sw` (`mu=2,048, d_rem=511`: `12`-wise Markov `1.654e-9`, KL tail `2.545e-28`). Pairwise Chebyshev on `CAP_A32=34T` (`mu=32.985T`): `3.204e-11`. Total peeled tail `<= 4.88e-6 << 5e-5`.
- **Paid `H4` & `P1_G_WIN`:** `H4 = 10.000000 (F_13) + 16.221700 (F_12|F_13) + 10.938600 (F_11|F_12) + 15.159200 (F_10|F_11) + 0.501692 (S3) + 0 (R5) + 32.004239 (F_6) + 1.500000 (paid margin, rho_eff>=0.406126) = 86.325431 b`. `p_win_s7 = 1.134111376445e-14`, `p_win_kp4 = p_win_s7/16 = 7.088196102779e-16`, `lam_LCB = 35959.5177 * (61440/36864) = 59932.5295`, **`P1_G_WIN = 84552583804085731328`** (`N_P1_SUP = 4921608128` super-windows of `2^34` wins = `2^74` outers).
- **Archival `288`-Core `2q-SG` `0p` Panel (`H3/H5/H6/H9/H10`, Exact MVT Concavity Bound):** With `R40_G_MACRO = 122668595865390 = (3/5) * 204447659775650` and `M = 61440 = (5/3) * 36864`, `R40_G_MACRO * M == f88` exact, `fac_prod_new = (3/5) * 287.6322230035 = 172.5793338021`, and `lam_new = (5/3) * 35959.5177 = 59932.5295`. Each core's hit probability satisfies `g_i^new = 1 - exp(-c*u_i) = h(g_i^f88)` where `h(y) = 1 - (1-y)^c` (`c = 3/5`). Because `h'(y) = c*(1-y)^(c-1) >= c` for all `y in [0,1)`, the Mean Value Theorem gives `g_(k)^new - g_(k-1)^new >= c*(g_(k)^f88 - g_(k-1)^f88)` term-by-term across all 16 Beta-integral knots, so `q_LCB_new >= (3/5) * q_LCB_f88 = 9.307631230392e-06` unconditionally (without assuming any knot-weight sign beyond `q_k >= 0`). Therefore `lam_new * q_LCB_new >= lam_f88 * q_LCB_f88` and **`bonf10_beta16_1f_new >= 0.427500 >> 0.39`** across all `512` twins (identical `S_17->r=17` `2q-SG` & `25b-CG` conditions). `N_P2_SUP = 116985890` super-macros of `2^20` macros (`2^20 * 16,384 recon == 2^34 wins == 2^74 outers`, exact match to `P1_SUPER_WINS`).
- **Declared Heuristics (`H1..H11`):** Same scoped `H-PRG` (`c3 MSB=0` P1, `c3 MSB=1` P2, total calls `<< 2^127`), `H2` online fiber independence, `H3/H6/H9/H10` archival 288-core `2q-SG` panel (`0p`), `H4` paid `+1.50 b` transfer (`rho_eff>=0.406126`), `H7/H8` whole-unit `B_det` cap bounds (LFSR4 `nb1..12, nlo2, hi20`, LFSR8 `nlo1` counting every single `b=4..11` step 1-to-1!), `H11` public-seed organizer replication scripts enter no bound.

## 4. Complete `collision-gates-v3` 2-Input Boolean Circuits & Lowering Tables (All 14 Direct Components)
Basis: 2-input `AND/XOR/OR = 1 g`; `NOT`, constants, fixed wiring/shifts/rotates, fanout = `0 g`. `HA=2 g`, `FA=5 g`, `POP5=12 g`, `ADD_W/SUB_W(w)=5w-6 g`, `MUX2=3 g`, `dc=3 g/bit`, `wb=3w g`, `uframe(K_f,W_a,W_r)=3(K_f-1)W_a+3K_f W_r+3K_f`. Class-77 callee-disjoint; Class-78 `compress40_reg` strictly once in `target_compressions`; Class-94 65 conditional recovery output stores itemized separately in `p2_out_w_stores_direct`; Class-97 constructive zero-hardcode preprocessing. Zero `int8/int16` categories; `w64` arrays strictly in `r64/w64` rows.

### 4.1 Direct Component Summary (`P1_G_WIN=84552583804085731328`, `R40_G_MACRO=122668595865390`, `N_P1_SUP=4921608128`, `N_P2_SUP=116985890`)
1. **`p1_bool_kreyvium`** (`L341-L355`, `L1585-L1586`): `16,777,216 * (36*32*14=16,128) + 2^40 * ((4*32+20)*16=2,368) = 2,603,914,117,513,216 g/win` (x `P1_G_WIN + R40_G_MACRO*CAP_G1`).
2. **`p1_bool_lazydag4`** (`L1587-L1630`): Fixed-FA zero-memo 7-tier `Core(2683)+T0(4293)+T1(387)+T2(388)+T3(397)+T4(787)+T6(1825)+T12(4322)=15,082 g` (`11,977` XOR + `3,105` AND/OR). Exact win sum: `2^40*6976 + 825439027200*387 + 648271626240*388 + 523449139200*397 + 523449139200*787 + 442918502400*1825 + 128849018880*4322 = 10226142917165056 g/win`.
3. **`p1_bool_eq13_bs`** (`L934-L1014`, `L1479-L1536`, `L1620-L1730`): `eq13_step_u`: `b=0` pair=`39 g`, 2-branch=`56 g`, const `u`=`32 g`, var `u`=`44 g`. `eq13_step_force_rcb`: `4*FA(20)+A..D(8)+POP5(12)+rcb/ncr_FA(5)+nq(2)=47 g`. Per-win: `2^40*39 + 3350074490880*94 + 26832808181760*47 + 5411658792960*47 = 1873277903437824 g/win`. Per-super (`N_SUP_TOT=5038594018`): `300000000000000000*(198,784*44=8,746,496) = 2623948800000000000000000 g/sup`.
4. **`p1_bool_p1_caps_inc`** (`L41-L50`, `L1570-L1730`): `idx++`+guard=`30 g`, `nb1` (`4+4+53/15`), `nb2` (`2+4+53/15`), `nb3` (`1+4+53/15`), `nb4` (`3+4+53/15`), `nb6` (`3+4+49/15`), `nb12` (`2+4+41/15`), `nlo2` (`3+4+57/15`), `nlo1` (`LFSR8`: `2+10+53/255`), `hi20` (`2+4+49/15`), `stg` (`13 g`). Exact sum: `527745415118848 g/win`.
5. **`p2_bool_a3a_q6_32b`** (`L2324-L2388`): Exact zero-memo all-`1,024` `w15_0` derivation: `base(87)+q_top6(327)+r16(24,067)+r17(73,344)+r18(69,504)+r19..25(513,408)+r26..36(912,384)+w26..36(137,984)+r37(96,256)+64*(r38_32b:1,350 + nor4:3) = 1913953 g/64 dr` (`29905.5156 g/dr`). `r38_32b = s1(54)+S1(64)+CH(96)+xn(32)+S0(64)+MAJ(64)+8in_32b(63+157+157+152+154+149+144=976)=1,350`. Exact: `K_MACRO*1,024*1913953 = 68957424140837143445504 g/macro`.
6. **`p2_bool_ce_w_4b`** (`L2018-L2073`): `CE_DRAW_32B_BI16 = 32 XOR + 94 cmp + 93 key_swap + 2 MSB + 48 bi_swap = 269 g`; `CE_MRG_32B = 32+94+93+2 = 221 g`. `oddeven_sort(4096)=139263` CEs, `oddeven_merge(4096,2560)=39681` CEs. Exact: `2*(139263*269 + 15*39681*221)*K_MACRO = 11892617677612901203968 g/macro`.
7. **`p2_bool_oe_ctrl15`** (`L2018-L2388`): `ADD15(69)+UCMP15(58)=127 g/iter` (strictly dominates `12`-bit sort & `13`-bit merge indices). `8x`-unrolled batch iters: `sb(33)+clr(4128)+bl(544)+qg(4608)+ql(20480)+copy_sub(544)+sort(198257)+save(321)+15*(513+321+merge:33636+find_next:106) = 747555`. Hit iters: `find_next(65)+find_draws(2561)+find_cores(531)+verify(384) = 3541`. Exact: `(K_MACRO*2*747555+34000000000000*3541)*127 = 6696062370324168663040 g/macro`.
8. **`p2_bool_adj_a32`** (`L2099-L2115`): `ADJ_A32 = 32 XOR + 31 AND = 63 g/pair` + `63/64` OR-reduce (`<=64 g/pair`). Exact: `K_MACRO*2*15*6655*64 + 34000000000000*64*63 = 449708920802259763200 g/macro`.
9. **`p2_bool_a3e_3x2`** (`L1771-L2008`): `a32_find_draws` (`2560*(32+31+8)+2560*3*(15+1)*3 = 550400`) + literal-bank `a32_find_cores_ch0..14` (`4096*(28+27+5)+4096*2*(12+4+1)*3 = 663552`) = `1213952 g/call` (full per-slot mux upper bound). Exact: `34000000000000*1213952 = 41274368000000000000 g/macro`.
10. **`p1_ctrl_wb_frame_direct`** (`L1569-L1742`, Class-77 disjoint): per-win `3*dc(242494256395392) + 3*wb(394917031172096) + frame(25679234568486) = 1937913097270950` (itemized: `dc=12*2^40+2*sum(nb)+4*nlo2+6*nlo1+9*hi20+D0..D3`, `wb=48*2^40+sum(12..40*nb)+6*nlo2+8*nlo1+10*hi20+D0..D3`, `frame=krey_init+chacha+lazy+hi20+on_f13+ext12+close+p1_win+cold_*`). Per-super (`N_P1_SUP=4921608128`): `3*dc(70773200720000000000000)+3*wb(150506401440000000000000)+frame(1767460920170400000000000) = 2431299726650400000000000`.
11. **`p2_ctrl_wb_frame_direct`** (`L2123-L2423`, Class-77/78/94 disjoint, excl. `compress40_reg` & 256 byte + 1 flag output stores): per-macro `3*dc(54203087365842280448) + 3*wb(136166700096160399360) + frame(11261404163518341120) = 582370766549526380544` (plus `CAP_G1*B_P1_RECON_WIN` already bundled with P1 rows above via `P1_G_WIN + R40_G_MACRO*CAP_G1`). Per-super (`N_P2_SUP=116985890`): `5055248526650400000000000` (exact `2^74`-outer match to `P1_SUP`, incl. `extract_f12_bitslice` recon calls).
12. **`top_level_dispatcher`** (`L2296-L2323`, `L2424-L2432`, `count=1`): 256b coin latch + `phase1_sort_cores_global_asc` (`SORT_PAD=65,536, M=61,440, ce_tot=3997695, ce_val=3743744`): `3*5042312 + 3*30195968 + 6548759222 = 6654474062`.
13. **`preprocessing_path_witness_generation`** (`L599-L859`, Class-97 zero-hardcode): 21 `pp_*` callees (`2958385640912`) + `bind_preproc_sel()` 512-twin verify loop (`512*(s7_rc:60+s7_vv:40+3*pp_build_sheet:47,785,947+pp_gf_fixed_u:7,735,390+3*pp_gf_get:18,738+200) = 28436672000`) = `2986822312912`.
14. **`p2_out_w_stores_direct`** (`L872-L877`, `L1347-L1350`, Class-94): `256` `u8` writes to `g_r40_out_m0/m1[128]` (`ab=7, w=8`, `write_gates(128,8)=3,326 g`) + `1` `u32` write to `g_r40_found` (`96 g`) = `851552 g/call` x `16384` = `13951827968 g/macro`.

### 4.2 Exact Gate-Ledger Anchor Lines
[LEDGER-CITE:GLOBAL] sha256-r40 D_40=60998, N_40=69058, mem=20 (PEAK_RAM=1038200<=1048576), M=61440, K=512, kp=4, P1_G_WIN=84552583804085731328, R40_G_MACRO=122668595865390, N_P1_SUP=4921608128, N_P2_SUP=116985890, B_total=13126777450546630997603733837845193856, time_log2=107.407377977103, preproc_log2=104.255179725175.
[LEDGER-CITE:p1_bool_kreyvium] p1_bool_kreyvium: 225401019156071708691848144258859008 gates (1.717109%).
[LEDGER-CITE:p1_bool_lazydag4] p1_bool_lazydag4: 885199331292057875498921469755260928 gates (6.743463%).
[LEDGER-CITE:p1_bool_eq13_bs] p1_bool_eq13_bs: 175376417837383848272311334587072512 gates (1.336020%).
[LEDGER-CITE:p1_bool_p1_caps_inc] p1_bool_p1_caps_inc: 45682902374804889762349811838746624 gates (0.348013%).
[LEDGER-CITE:p2_bool_a3a_q6_32b] p2_bool_a3a_q6_32b: 8458910393850639787512490313184706560 gates (64.440114%).
[LEDGER-CITE:p2_bool_ce_w_4b] p2_bool_ce_w_4b: 1458850711676689956593991557861867520 gates (11.113548%).
[LEDGER-CITE:p2_bool_oe_ctrl15] p2_bool_oe_ctrl15: 821396568794740879092977548108185600 gates (6.257412%).
[LEDGER-CITE:p2_bool_adj_a32] p2_bool_adj_a32: 55165161862953080949844280475648000 gates (0.420249%).
[LEDGER-CITE:p2_bool_a3e_3x2] p2_bool_a3e_3x2: 5063068767791385323520000000000000 gates (0.038571%).
[LEDGER-CITE:p1_ctrl_wb_frame_direct] p1_ctrl_wb_frame_direct: 179716286209309880996771572496793600 gates (1.369082%).
[LEDGER-CITE:p2_ctrl_wb_frame_direct] p2_ctrl_wb_frame_direct: 72029996953742622443918450138972160 gates (0.548726%).
[LEDGER-CITE:top_level_dispatcher] top_level_dispatcher: 6654474062 gates (0.000000%).
[LEDGER-CITE:preprocessing_path_witness_generation] preprocessing_path_witness_generation: 2986822312912 gates (0.000000%).
[LEDGER-CITE:p2_out_w_stores_direct] p2_out_w_stores_direct: 1711451146590037365227520 gates (0.000000%).
[LEDGER-CITE:target_compressions] target_compressions: 12512197035524471156294369280 = 122668595865390*(34000000000000*3+16384*128) compress40_reg @ 69058 g = 864067302879248929111376553738240 gates.
[LEDGER-CITE:p1_int32_add] p1_int32_add: 10238494310529184565816830722048 @ 154 g = 1576728123821494423135791931195392 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_and] p1_int32_and: 189410258651848375114014758273024 @ 32 g = 6061128276859148003648472264736768 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_equal] p1_int32_equal: 7319256932421943379088637952 @ 63 g = 461113186742582432882584190976 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_or] p1_int32_or: 72338273795643231076698130743296 @ 32 g = 2314824761460583394454340183785472 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_select] p1_int32_select: 57679561663071467653398604546048 @ 96 g = 5537237919654860894726266036420608 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_subtract] p1_int32_subtract: 3329449055746741283487744000000 @ 154 g = 512735154584998157657112576000000 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_ucompare] p1_int32_ucompare: 9996844247397560278927143862272 @ 125 g = 1249605530924695034865892982784000 gates (program_enforced_limit).
[LEDGER-CITE:p1_int32_xor] p1_int32_xor: 89806861562921303567031630561280 @ 32 g = 2873819570013481714145012177960960 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_add] p1_int64_add: 173124772157488562176 @ 314 g = 54361178457451408523264 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_and] p1_int64_and: 27733203501625532524255280562176 @ 64 g = 1774925024104034081552337955979264 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_equal] p1_int64_equal: 8868143329168318881060912562176 @ 127 g = 1126254202804376497894735895396352 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_or] p1_int64_or: 37163656090415124710948864000000 @ 64 g = 2378473989786567981500727296000000 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_select] p1_int64_select: 27733203501452407752097792000000 @ 192 g = 5324775072278862288402776064000000 gates (program_enforced_limit).
[LEDGER-CITE:p1_int64_ucompare] p1_int64_ucompare: 259687158236232843264 @ 253 g = 65700851033766909345792 gates (program_enforced_limit).
[LEDGER-CITE:p1_mem_r256_ab5] p1_mem_r256_ab5: 129843579118116421632000000 @ 23808 g = 3091315931644115766214656000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_int32_add] sup_int32_add: 459699384622113615126400000000000 @ 154 g = 70793705231805496729465600000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_int32_and] sup_int32_and: 411650860155585669411600000000000 @ 32 g = 13172827524978741421171200000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_int32_equal] sup_int32_equal: 304186445333992157771200000000000 @ 63 g = 19163746056041505939585600000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_int32_or] sup_int32_or: 316252239976310406828800000000000 @ 32 g = 10120071679241933018521600000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_int32_select] sup_int32_select: 328586785555816399294000000000000 @ 96 g = 31544331413358374332224000000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_int32_subtract] sup_int32_subtract: 66010041994722181498400000000000 @ 154 g = 10165546467187215950753600000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_int32_ucompare] sup_int32_ucompare: 502786092743045947329200000000000 @ 125 g = 62848261592880743416150000000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_int32_xor] sup_int32_xor: 110471347329488352561600000000000 @ 32 g = 3535083114543627281971200000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_int64_add] sup_int64_add: 4228192291576450689400000000000 @ 314 g = 1327652379555005516471600000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_int64_and] sup_int64_and: 4226726182147328523200000000000 @ 64 g = 270510475657429025484800000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_int64_equal] sup_int64_equal: 213451403957157764200000000000 @ 127 g = 27108328302559036053400000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_int64_or] sup_int64_or: 4411650680636234252800000000000 @ 64 g = 282345643560718992179200000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_int64_select] sup_int64_select: 32504977728921600000000000 @ 192 g = 6240955723952947200000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_int64_ucompare] sup_int64_ucompare: 1515300718660498400000000000 @ 253 g = 383371081821106095200000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_mem_r256_ab11] sup_mem_r256_ab11: 6971398683304800000000000 @ 1572096 g = 10959707984428742860800000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_mem_r256_ab13] sup_mem_r256_ab13: 92895550191062400000000000 @ 6290688 g = 584376922840313946931200000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_mem_r256_ab4] sup_mem_r256_ab4: 3234777359556000000000000 @ 11520 g = 37264635182085120000000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_mem_r256_ab5] sup_mem_r256_ab5: 48375328538150440400000000000 @ 23808 g = 1151719821836285685043200000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_mem_r32_ab5] sup_mem_r32_ab5: 1255774091737922150400000000000 @ 2976 g = 3737183697012056319590400000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_mem_r64_ab5] sup_mem_r64_ab5: 213450740374325593600000000000 @ 5952 g = 1270458806707985933107200000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_mem_r8_ab5] sup_mem_r8_ab5: 1469221381683064217600000000000 @ 744 g = 1093100707972199777894400000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_mem_w256_ab11] sup_mem_w256_ab11: 6046312821600000000000 @ 1576958 g = 9534781374524692800000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_mem_w256_ab13] sup_mem_w256_ab13: 24185251286400000000000 @ 6307838 g = 152556647103902803200000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_mem_w256_ab4] sup_mem_w256_ab4: 3224700171520000000000000 @ 12318 g = 39721856712783360000000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_mem_w256_ab5] sup_mem_w256_ab5: 48373759519973235200000000000 @ 24638 g = 1191832687053100568857600000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_mem_w32_ab5] sup_mem_w32_ab5: 193482010291200000000000 @ 3134 g = 606372620252620800000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_mem_w64_ab5] sup_mem_w64_ab5: 3450429183526400000000000 @ 6206 g = 21413363512964838400000000000 gates (program_enforced_limit).
[LEDGER-CITE:sup_mem_w8_ab5] sup_mem_w8_ab5: 2938442769412441256800000000000 @ 830 g = 2438907498612326243144000000000000 gates (program_enforced_limit).
[LEDGER-CITE:p1_sort_int32_add] p1_sort_int32_add: 9040007 @ 154 g = 1392161078 gates (program_enforced_limit).
[LEDGER-CITE:p1_sort_int32_and] p1_sort_int32_and: 15097856 @ 32 g = 483131392 gates (program_enforced_limit).
[LEDGER-CITE:p1_sort_int32_equal] p1_sort_int32_equal: 15097856 @ 63 g = 951164928 gates (program_enforced_limit).
[LEDGER-CITE:p1_sort_int32_or] p1_sort_int32_or: 7487488 @ 32 g = 239599616 gates (program_enforced_limit).
[LEDGER-CITE:p1_sort_int32_select] p1_sort_int32_select: 59899904 @ 96 g = 5750390784 gates (program_enforced_limit).
[LEDGER-CITE:p1_sort_int32_ucompare] p1_sort_int32_ucompare: 8056830 @ 125 g = 1007103750 gates (program_enforced_limit).
[LEDGER-CITE:p1_sort_mem_r256_ab13] p1_sort_mem_r256_ab13: 67633156 @ 6290688 g = 425459082851328 gates (program_enforced_limit).
[LEDGER-CITE:p1_sort_mem_w256_ab13] p1_sort_mem_w256_ab13: 30195712 @ 6307838 g = 190469659590656 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_add] p2_int32_add: 1431175018674873396327402700800 @ 154 g = 220400952875930503034420015923200 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_and] p2_int32_and: 463518490734202702724302602240 @ 32 g = 14832591703494486487177683271680 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_equal] p2_int32_equal: 282242024670359230851552215040 @ 63 g = 17781247554232631543647789547520 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_or] p2_int32_or: 956414069831167906922538270720 @ 32 g = 30605250234597373021521224663040 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_select] p2_int32_select: 276225122978832468568915968000 @ 96 g = 26517611805967916982615932928000 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_subtract] p2_int32_subtract: 3978496443177335869846221127680 @ 154 g = 612688452249309723956318053662720 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_ucompare] p2_int32_ucompare: 44814039219507889029616899194880 @ 125 g = 5601754902438486128702112399360000 gates (program_enforced_limit).
[LEDGER-CITE:p2_int32_xor] p2_int32_xor: 1035870627816769048469600993280 @ 32 g = 33147860090136609551027231784960 gates (program_enforced_limit).
[LEDGER-CITE:p2_int64_add] p2_int64_add: 8486749779965945730186055260 @ 314 g = 2664839430909306959278421351640 gates (program_enforced_limit).
[LEDGER-CITE:p2_int64_and] p2_int64_and: 12948052565647171065491803740 @ 64 g = 828675364201418948191475439360 gates (program_enforced_limit).
[LEDGER-CITE:p2_int64_equal] p2_int64_equal: 368005787596170 @ 127 g = 46736735024713590 gates (program_enforced_limit).
[LEDGER-CITE:p2_int64_or] p2_int64_or: 2009802274658549760 @ 64 g = 128627345578147184640 gates (program_enforced_limit).
[LEDGER-CITE:p2_int64_ucompare] p2_int64_ucompare: 339948387295019018969974824120 @ 253 g = 86006941985639811799403630502360 gates (program_enforced_limit).
[LEDGER-CITE:p2_mem_w32_ab7] p2_mem_w32_ab7: 22098009705177294812130941337600 @ 12542 g = 277153237722333631533746266256179200 gates (program_enforced_limit).
[LEDGER-CITE:p2_mem_w16_ab7] p2_mem_w16_ab7: 22098009705177294812130941337600 @ 6398 g = 141383066093724332208013762677964800 gates (program_enforced_limit).
[LEDGER-CITE:p2_mem_r256_ab13] p2_mem_r256_ab13: 8341464526885729098634199040 @ 6290688 g = 52473550801705733412028972290539520 gates (program_enforced_limit).

## 5. Complete Verbatim Freestanding C99 Source (`r40_s7_k512_kp4.c`)
- `sha256 = ccc18b0abb24a4643032182f4b3b6b6d5dd11b27ef3270cb8f10ae4b69c3d98e` (`141,669` bytes, `2,432` lines).

```c
#include <stdint.h>
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

/* ---- Phase-1 & Phase-2 architectural constants (S7 K=512, kp=4, M=61,440, mem=20) ---- */
#define P1_SUPER_WINS 17179869184ULL
#define P1_BLK_PAIRS 32768u
#define P1_KREY_OUTERS 65536u
#define P1_KP_BITS 4u
#define P1_A38_MASK 0x0FFFFFFFu
#define P1_CAP_B1_HI 0x0CD00000u
#define P1_CAP_B2_HI 0x0A100000u
#define P1_CAP_B3_HI 0x08200000u
#define P1_CAP_B4_HI 0x08200000u
#define P1_CAP_B6_HI 0x06E00000u
#define P1_CAP_B12_HI 0x02000000u
#define P1_CAP_NLO2_HI 0x34000000u
#define P1_CAP_NLO1_HI 0x18800000u
#define P1_CAP_HI20_HI 0x54000000u
#define P1_CAP_F13_WIN 1600000000u
#define P1_CAP_F12_BW 1500000u
/* Super-window (2^34 wins = 2^74 outers -> 2^64 f13) & super-macro (2^20 macros) caps (fit cleanly in u64!) */
#define P1_SUP_EQ12 300000000000000000ULL
#define P1_SUP_EXT11 10000000000000ULL
#define P1_SUP_BW_EQ10 5000000000000ULL
#define P1_SUP_EQ10 100000000000ULL
#define P1_SUP_S3_CALLS 20000000000000ULL
#define P1_SUP_CHEQ2 2000000000000ULL
#define P1_SUP_R5 1200000000000ULL
/* 16,384 recon wins/macro x 2^20 macros/super = 2^34 wins = 2^74 outers (EXACT match to P1_SUPER_WINS!) */
#define P2_SUP_RECON_E12 300000000000000000ULL
#define P2_SUP_RECON_F12 300000000000000ULL
#define P2_SUP_RECON_E11 10000000000000ULL
#define P2_SUP_RECON_B10 5000000000000ULL
#define P2_SUP_RECON_E10 100000000000ULL
#define P2_SUP_RECON_S3C 20000000000000ULL
#define P2_SUP_RECON_CH2 2000000000000ULL
#define P2_SUP_RECON_R5 1200000000000ULL
#define LFSR4_TICK(lo4, hi) do { \
(lo4)=((lo4)>>1u)|((((lo4)^((lo4)>>1u))&1u)<<3u);\
if((lo4)==1u) (hi)++;\
} while(0)
/* LFSR8 period 255 (x^8+x^6+x^5+x^4+1): keeps nlo1_hi cleanly in u32! */
#define LFSR8_TICK(lo8, hi) do { \
u32 _fb=((lo8)^((lo8)>>2u)^((lo8)>>3u)^((lo8)>>4u))&1u;\
(lo8)=((lo8)>>1u)|(_fb<<7u);\
if((lo8)==1u) (hi)++;\
} while(0)
#ifndef P1_WIN_SUBWINS
#define P1_WIN_SUBWINS 16u
#endif
#ifndef P1_WIN_BLOCKS
#define P1_WIN_BLOCKS 16u
#endif
#ifndef P1_WIN_TRIALS
#define P1_WIN_TRIALS 268435456u
#endif
#ifndef P1_CAP_I12
#define P1_CAP_I12 32u
#endif
#ifndef P1_CAP_I11
#define P1_CAP_I11 64u
#endif
#ifndef P1_CAP_I10
#define P1_CAP_I10 64u
#endif
#ifndef P1_CAP_F12
#define P1_CAP_F12 1500000u
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3 256u
#endif
#ifndef P1_S3_CAP
#define P1_S3_CAP 32u
#endif
#ifndef P1_S3_BTUP
#define P1_S3_BTUP 64u
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST 65536u
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST 4194304u
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK 0xFFFFFFFFu
#endif
#ifndef P1_R5_MASK
#define P1_R5_MASK 0xFFFFFFFFu
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM 262144u
#define P1_S3_TOT_ITERS 41943040u
#define P1_S3_TOT_LEAVES 6400000u
#endif
#ifndef P1_W6_DFS_CAP
#define P1_W6_DFS_CAP 33554432u
#define P1_W6_DFS_ITERS 207692544u
#endif

/* Phase-2 geometry: kp=4 (A38[31:28]==0), 2 batches x 32,768 draws = 65,536 draws/sw,
 * 32 sub-batches x 1,024 draws = 32,768 draws/batch, ab=7 128-slot compaction
 * (12-wise Markov exact 1-hit reserve d_rem=63: 1.52e-7/sub, union 4.86e-6; KL tail 6.6e-11),
 * S=4,096 sort, W_d=2,560 merge (12-wise 1.6e-9, KL tail 2.5e-28) into 15 chunks x 4,096 = 61,440 cores @ 16.000 B/core! */
#define R40_WIN_DRAWS 65536u
#define R40_BATCH_DRAWS 32768u
#define R40_BATCHES_WIN 2u
#define R40_SUB_DRAWS 1024u
#define R40_SUB_BATCHES 32u
#define R40_SUB_CAP 128u
#define R40_DRAW_SLOTS 4096u
#define R40_CORE_CHUNKS 15u
#define R40_CHUNK_CORES 4096u
#define R40_WIN_CHUNK_D 2560u
#define R40_MRG_ACTIVE 6656u
#define R40_MAX_CORES 61440u
#define R40_SORT_PAD 65536u
#define R40_CORE_W256 7680u
#define R40_CHUNK_W256 512u
#define R40_CAP_A32_MACRO 34000000000000ULL
#define R40_CAP_G1_MACRO 16384u
#define R40_K_MACRO 35184372088832ULL
#define R40_CAP_W15_COMP 64u
/* Placeholder loop limits -- overwritten after exact gate-ledger calculation! */
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI 0x0000000000000004ULL
#define P1_G_WIN_LO 0x95671EFDB3FA0000ULL
#endif
#ifndef R40_G_MACRO_HI
#define R40_G_MACRO_HI 0x0000000000000000ULL
#define R40_G_MACRO_LO 0x00006F910214E72EULL
#endif
#define SHA256_IV_0 0x6a09e667u
#define SHA256_IV_1 0xbb67ae85u
#define SHA256_IV_2 0x3c6ef372u
#define SHA256_IV_3 0xa54ff53au
#define SHA256_IV_4 0x510e527fu
#define SHA256_IV_5 0x9b05688cu
#define SHA256_IV_6 0x1f83d9abu
#define SHA256_IV_7 0x5be0cd19u
#define SHA256_K40_0 0x428a2f98u
#define SHA256_K40_1 0x71374491u
#define SHA256_K40_2 0xb5c0fbcfu
#define SHA256_K40_3 0xe9b5dba5u
#define SHA256_K40_4 0x3956c25bu
#define SHA256_K40_5 0x59f111f1u
#define SHA256_K40_6 0x923f82a4u
#define SHA256_K40_7 0xab1c5ed5u
#define SHA256_K40_8 0xd807aa98u
#define SHA256_K40_9 0x12835b01u
#define SHA256_K40_10 0x243185beu
#define SHA256_K40_11 0x550c7dc3u
#define SHA256_K40_12 0x72be5d74u
#define SHA256_K40_13 0x80deb1feu
#define SHA256_K40_14 0x9bdc06a7u
#define SHA256_K40_15 0xc19bf174u
#define SHA256_K40_16 0xe49b69c1u
#define SHA256_K40_17 0xefbe4786u
#define SHA256_K40_18 0x0fc19dc6u
#define SHA256_K40_19 0x240ca1ccu
#define SHA256_K40_20 0x2de92c6fu
#define SHA256_K40_21 0x4a7484aau
#define SHA256_K40_22 0x5cb0a9dcu
#define SHA256_K40_23 0x76f988dau
#define SHA256_K40_24 0x983e5152u
#define SHA256_K40_25 0xa831c66du
#define SHA256_K40_26 0xb00327c8u
#define SHA256_K40_27 0xbf597fc7u
#define SHA256_K40_28 0xc6e00bf3u
#define SHA256_K40_29 0xd5a79147u
#define SHA256_K40_30 0x06ca6351u
#define SHA256_K40_31 0x14292967u
#define SHA256_K40_32 0x27b70a85u
#define SHA256_K40_33 0x2e1b2138u
#define SHA256_K40_34 0x4d2c6dfcu
#define SHA256_K40_35 0x53380d13u
#define SHA256_K40_36 0x650a7354u
#define SHA256_K40_37 0x766a0abbu
#define SHA256_K40_38 0x81c2c92eu
#define SHA256_K40_39 0x92722c85u
#define B31_DK 0x80000000u

typedef struct { u32 v[8];} blk8_u32_t;
_Static_assert(sizeof(blk8_u32_t)==32u,"blk8_u32_t must be 32 B");
typedef struct {
u32 AL8,AR8,AL7,AR7,AL6,AR6;u32 EL11,ER11,EL10,ER10;u32 T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R,T1_9_L,T1_9_R;u32 T1_8_Lb,T1_8_Rb,CE8_Lb,CE8_Rb;u32 EL9_b,ER9_b;u64 win_lo;u32 win_hi,w13,w12,i12,d12;
} f12_surv_t;
typedef struct { u32 ok,A0,B0;} ver_res_t;
typedef struct { u32 ok,w,cap_hit;} root1_t;
typedef struct { u32 p0,p1,p2,p3;} core128_t;
typedef struct { u32 w[8];} state8_t;
typedef struct { u32 w[16];} blk16_t;
typedef struct { u32 ok;state8_t s4;blk16_t wl,wr;u32 A0,B0;} recon_res_t;
typedef struct { u32 a0,a1,a2,b0,b1,b2,c0,c1,c2,c3,k0,k1,k2,k3,v0,v1,v2,v3;} krey32_t;
typedef struct {
u32 a1_mb,a1_mx,a2_mb,a2_mx,e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;
} eq_words_t;
typedef struct {
eq_words_t w;u32 i_A15,i_AL14,i_EL15,i_EL14,i_ER13,i_AL13;u32 d_st12,d_cr12,d_wlo12,d_t12,d_mode,d_A0,d_B0;u32 AL8,AR8,AL7,AR7,AL6,AR6,EL11,ER11,EL10,ER10;u32 T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R,T1_9_L,T1_9_R;u32 s0_AL7,s0_AR7,s1_EL11,s1_ER11,EL9_b1,ER9_b1;u64 win_lo;u32 win_hi;
} eq13_hi_ctx_t;
#define PREPROC_P0_TR 32u
#define PREPROC_P2_Q10 512u
#define PREPROC_P2_Q9 128u
#define PREPROC_P3_M13 32768u
#define PREPROC_P3_Q13 1024u
#define PREPROC_P3_Q12 1024u
#define PREPROC_P5_W16_LIM 8192u
#define PREPROC_P5_RING 256u
#define PREPROC_E3_CAP 24u
#define PREPROC_REF2_CAP 256u
typedef struct {
u32 ring_ca,ring_ce,ring_apm,w16_ref,w15_l,w14_l,w4_ref,w5_ref;u32 dw15,dw14,dw13,dw12,dw11,dw10,dw9,dw4;u32 f13_vm0,f13_vv0,f13_vm1,f13_vv1,f13_vm2,f13_vv2,f12_vm,f12_vv;u32 core_xa,core_me4_2q,core_ve4_2q,core_m_a19,core_a1_19,core_a2_19;u32 core_m_e20,core_e1_20,core_e2_20,core_m_e19,core_e1_19,core_e2_19,core_de18,core_de18_xor;u32 cg25_mask_u0,cg25_val_u0,cg25_mask_u2,cg25_val_u2,cg25_mask_u4;u32 k6_0,k6_1,k6_2,k6_3,k6_4,k6_5;u32 img0,img1,img2,img3,img4,img5,img6,img7;
} preproc_sel_t;
typedef struct {
u32 r0,r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14,r15;u32 r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28,r29,r30,r31;u32 pv,rhs;
} pp_gf32_t;
static preproc_sel_t g_pre_sel;
static pp_gf32_t g_pp_gf;
static u32 g_pp_vm,g_pp_vv;
static u32 g_pre_ring_ca,g_pre_ring_ce,g_pre_ring_apm,g_pre_w16_ref,g_pre_w15_l,g_pre_w14_l,g_pre_w4_ref,g_pre_w5_ref;
static u32 g_pre_dw15,g_pre_dw14,g_pre_dw13,g_pre_dw12,g_pre_dw11,g_pre_dw10,g_pre_dw9,g_pre_dw4;
static u32 g_pre_f13_vm0,g_pre_f13_vv0,g_pre_f13_vm1,g_pre_f13_vv1,g_pre_f13_vm2,g_pre_f13_vv2,g_pre_f12_vm,g_pre_f12_vv;
static u32 g_pre_core_xa,g_pre_core_me4_2q,g_pre_core_ve4_2q,g_pre_core_m_a19,g_pre_core_a1_19,g_pre_core_a2_19;
static u32 g_pre_core_m_e20,g_pre_core_e1_20,g_pre_core_e2_20,g_pre_core_m_e19,g_pre_core_e1_19,g_pre_core_e2_19;
static u32 g_pre_core_de18,g_pre_core_de18_xor;
static u32 g_pre_cg25_mask_u0,g_pre_cg25_val_u0,g_pre_cg25_mask_u2,g_pre_cg25_val_u2,g_pre_cg25_mask_u4;
static u32 g_pre_k6_0,g_pre_k6_1,g_pre_k6_2,g_pre_k6_3,g_pre_k6_4,g_pre_k6_5;
static u32 g_pre_img0,g_pre_img1,g_pre_img2,g_pre_img3,g_pre_img4,g_pre_img5,g_pre_img6,g_pre_img7;
static u32 g_pre_u0_keep,g_pre_u0_set,g_pre_m_a19_inv,g_pre_u2_keep,g_pre_m_e19_inv;
static u32 g_pre_kw15l,g_pre_kw15r,g_pre_kw14l,g_pre_kw14r,g_pre_kw13r_m1,g_pre_rhs_c;

static f12_surv_t g_surv_f12;
static eq13_hi_ctx_t g_eq13_ctx;
static eq_words_t g_eq12_w;
static recon_res_t g_recon_tmp;
static u32 g_coin0=0u,g_coin1=0u,g_coin2=0u,g_coin3=0u;
static u32 g_coin4=0u,g_coin5=0u,g_coin6=0u,g_coin7=0u;
/* Exact 16.000 B/core layout: 4 x 7680 x 32 B = 983,040 B (0 B g_c_A38 / g_a39_hi8!) */
static blk8_u32_t g_pay0[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_pay1[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_pay2[R40_CORE_W256] __attribute__((aligned(32)));
static blk8_u32_t g_pay3[R40_CORE_W256] __attribute__((aligned(32)));
static u32 g_ncores=0u;
/* Compact kp=4 draw buffers (aliased g_buf[6656] + g_draw_k[2560] saves 6,144 B vs separate!) */
static u32 g_sub_k[R40_SUB_CAP] __attribute__((aligned(32)));
static u16 g_sub_bi[R40_SUB_CAP] __attribute__((aligned(32)));
static u32 g_buf[R40_MRG_ACTIVE] __attribute__((aligned(32)));
static u32 g_draw_k[R40_WIN_CHUNK_D] __attribute__((aligned(32)));
static u16 g_draw_bi[R40_DRAW_SLOTS] __attribute__((aligned(32)));
static blk8_u32_t g_r11_r10_union[32] __attribute__((aligned(32)));
static blk8_u32_t g_s3_union[16] __attribute__((aligned(32)));
static u64 g_ext_reach[32] __attribute__((aligned(32)));
static u64 g_ext_valid[32] __attribute__((aligned(32)));
static u8 g_ext_stk_su[32] __attribute__((aligned(32)));
static u32 g_f6_vnext[32] __attribute__((aligned(32)));
static u8 g_f6_stk_su[32] __attribute__((aligned(32)));
static u32 g_blk_hi20_l4=1u;
static u32 g_blk_hi20_hi=0u;
static u32 g_win_f13=0u;
static u32 g_win_f12=0u;
static u64 g_sup_eq12=0ULL;
static u64 g_sup_f12_p2=0ULL;
static u64 g_sup_ext11=0ULL;
static u64 g_sup_bw_eq10=0ULL;
static u64 g_sup_eq10=0ULL;
static u64 g_sup_s3_calls=0ULL;
static u64 g_sup_cheq2=0ULL;
static u64 g_sup_r5=0ULL;
static u32 g_macro_g1=0u;
static u64 g_macro_a32=0ULL;
static blk16_t g_recon_b0;
static state8_t g_recon_cv1;
u8 g_r40_out_m0[128];u8 g_r40_out_m1[128];u32 g_r40_found=0u;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE __attribute__((noinline)) static
ALWAYS_INLINE u32 ror1(u32 x){ return (x>>1u)|(x<<31u);}
ALWAYS_INLINE u32 rol1(u32 x){ return (x<<1u)|(x>>31u);}
ALWAYS_INLINE u32 S0(u32 x){ return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
ALWAYS_INLINE u32 S1(u32 x){ return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
ALWAYS_INLINE u32 s0(u32 x){ return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
ALWAYS_INLINE u32 s1(u32 x){ return ((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g){ return (e&f)^((~e)&g);}
ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c){ return (a&(b|c))|(b&c);}
ALWAYS_INLINE u32 ds0_add(u32 w,u32 d){ return s0(w+d)-s0(w);}
ALWAYS_INLINE u32 ds1_add(u32 w,u32 d){ return s1(w+d)-s1(w);}
ALWAYS_INLINE u32 bit_u64_const(u64 x,u32 idx){
u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;x32=((idx>>4u)&1u)?(x32>>16u):x32;x32=((idx>>3u)&1u)?(x32>>8u):x32;x32=((idx>>2u)&1u)?(x32>>4u):x32;x32=((idx>>1u)&1u)?(x32>>2u):x32;x32=( idx&1u)?(x32>>1u):x32;
return x32&1u;
}
ALWAYS_INLINE u32 bit_u16_const(u32 x,u32 idx){
x=((idx>>3u)&1u)?(x>>8u):x;x=((idx>>2u)&1u)?(x>>4u):x;x=((idx>>1u)&1u)?(x>>2u):x;x=( idx&1u)?(x>>1u):x;
return x&1u;
}

LOCAL_NOINLINE u32 sel8_u32(blk8_u32_t w,u32 lane){
u32 l0=(lane&1u)?w.v[1]:w.v[0],l1=(lane&1u)?w.v[3]:w.v[2];u32 l2=(lane&1u)?w.v[5]:w.v[4],l3=(lane&1u)?w.v[7]:w.v[6];u32 m0=(lane&2u)?l1:l0,m1=(lane&2u)?l3:l2;
return (lane&4u)?m1:m0;
}
ALWAYS_INLINE blk8_u32_t upd8_u32(blk8_u32_t w,u32 lane,u32 val){
w.v[0]=(lane==0u)?val:w.v[0];w.v[1]=(lane==1u)?val:w.v[1];w.v[2]=(lane==2u)?val:w.v[2];w.v[3]=(lane==3u)?val:w.v[3];w.v[4]=(lane==4u)?val:w.v[4];w.v[5]=(lane==5u)?val:w.v[5];w.v[6]=(lane==6u)?val:w.v[6];w.v[7]=(lane==7u)?val:w.v[7];
return w;
}
ALWAYS_INLINE u32 rd_r11_10(u32 idx){ return sel8_u32(g_r11_r10_union[(idx>>3u)&31u],idx&7u);}
ALWAYS_INLINE void wr_r11_10(u32 idx,u32 val){ u32 w=(idx>>3u)&31u;g_r11_r10_union[w]=upd8_u32(g_r11_r10_union[w],idx&7u,val);}
ALWAYS_INLINE u32 rd_s3(u32 idx){ return sel8_u32(g_s3_union[(idx>>3u)&15u],idx&7u);}
ALWAYS_INLINE void wr_s3(u32 idx,u32 val){ u32 w=(idx>>3u)&15u;g_s3_union[w]=upd8_u32(g_s3_union[w],idx&7u,val);}
ALWAYS_INLINE u32 rd_c_pay2(u32 idx){ return sel8_u32(g_pay2[idx>>3u],idx&7u);}
ALWAYS_INLINE u32 rd_c_pay3(u32 idx){ return sel8_u32(g_pay3[idx>>3u],idx&7u);}
LOCAL_NOINLINE core128_t rd_core_pay(u32 idx){
u32 w=idx>>3u,l=idx&7u;core128_t p;p.p0=sel8_u32(g_pay0[w],l);p.p1=sel8_u32(g_pay1[w],l);p.p2=sel8_u32(g_pay2[w],l);p.p3=sel8_u32(g_pay3[w],l);
return p;
}
LOCAL_NOINLINE void wr_core_slot(u32 idx,core128_t p){
u32 w=idx>>3u,l=idx&7u;g_pay0[w]=upd8_u32(g_pay0[w],l,p.p0);g_pay1[w]=upd8_u32(g_pay1[w],l,p.p1);g_pay2[w]=upd8_u32(g_pay2[w],l,p.p2);g_pay3[w]=upd8_u32(g_pay3[w],l,p.p3);
}
ALWAYS_INLINE core128_t pack_core128(u32 win_hi,u64 win_lo,u32 a39,u32 a38_lo28){
core128_t p;p.p0=(u32)win_lo;p.p1=(u32)(win_lo>>32u);p.p2=a39;p.p3=(a38_lo28&P1_A38_MASK)|((win_hi&0xFu)<<28u);
return p;
}
#define CHACHA20_QR(a, b, c, d) do { \
(a)+=(b);(d)^=(a);(d)=((d)<<16u)|((d)>>16u);\
(c)+=(d);(b)^=(c);(b)=((b)<<12u)|((b)>>20u);\
(a)+=(b);(d)^=(a);(d)=((d)<<8u)|((d)>>24u);\
(c)+=(d);(b)^=(c);(b)=((b)<<7u)|((b)>>25u);\
} while(0)
LOCAL_NOINLINE blk16_t chacha20_ctr_block(u32 c0,u32 c1,u32 c2,u32 c3){
u32 st0=0x61707865u,st1=0x3320646eu,st2=0x79622d32u,st3=0x6b206574u;u32 st4=g_coin0,st5=g_coin1,st6=g_coin2,st7=g_coin3;u32 st8=g_coin4,st9=g_coin5,st10=g_coin6,st11=g_coin7;u32 st12=c0,st13=c1,st14=c2,st15=c3;u32 x0=st0,x1=st1,x2=st2,x3=st3,x4=st4,x5=st5,x6=st6,x7=st7;u32 x8=st8,x9=st9,x10=st10,x11=st11,x12=st12,x13=st13,x14=st14,x15=st15;
for (u32 r=0u;r<10u;r++){
CHACHA20_QR(x0,x4,x8,x12);CHACHA20_QR(x1,x5,x9,x13);CHACHA20_QR(x2,x6,x10,x14);CHACHA20_QR(x3,x7,x11,x15);CHACHA20_QR(x0,x5,x10,x15);CHACHA20_QR(x1,x6,x11,x12);CHACHA20_QR(x2,x7,x8,x13);CHACHA20_QR(x3,x4,x9,x14);
}
blk16_t out;out.w[0]=x0+st0;out.w[1]=x1+st1;out.w[2]=x2+st2;out.w[3]=x3+st3;out.w[4]=x4+st4;out.w[5]=x5+st5;out.w[6]=x6+st6;out.w[7]=x7+st7;out.w[8]=x8+st8;out.w[9]=x9+st9;out.w[10]=x10+st10;out.w[11]=x11+st11;out.w[12]=x12+st12;out.w[13]=x13+st13;out.w[14]=x14+st14;out.w[15]=x15+st15;
return out;
}
#undef CHACHA20_QR
ALWAYS_INLINE u32 bitrev32_c(u32 x){
x=((x&0x55555555u)<<1u)|((x>>1u)&0x55555555u);x=((x&0x33333333u)<<2u)|((x>>2u)&0x33333333u);x=((x&0x0F0F0F0Fu)<<4u)|((x>>4u)&0x0F0F0F0Fu);x=((x&0x00FF00FFu)<<8u)|((x>>8u)&0x00FF00FFu);
return (x<<16u)|(x>>16u);
}
ALWAYS_INLINE u32 krey32_step(krey32_t *s){
u32 a65=(s->a2>>30u)|(s->a1<<2u),a92=(s->a2>>3u)|(s->a1<<29u);u32 a90=(s->a2>>5u)|(s->a1<<27u),a91=(s->a2>>4u)|(s->a1<<28u),a68=(s->a2>>27u)|(s->a1<<5u);u32 b68=(s->b2>>27u)|(s->b1<<5u),b83=(s->b2>>12u)|(s->b1<<20u);u32 b81=(s->b2>>14u)|(s->b1<<18u),b82=(s->b2>>13u)|(s->b1<<19u),b77=(s->b2>>18u)|(s->b1<<14u);u32 c65=(s->c2>>30u)|(s->c1<<2u),c110=(s->c3>>17u)|(s->c2<<15u);u32 c108=(s->c3>>19u)|(s->c2<<13u),c109=(s->c3>>18u)|(s->c2<<14u),c86=(s->c2>>9u)|(s->c1<<23u);u32 kw=s->k0,vw=s->v0;u32 t1=a65^a92,t2=b68^b83,t3=c65^c110^kw;u32 z=t1^t2^t3;u32 n1=t1^(a90&a91)^b77^vw;u32 n2=t2^(b81&b82)^c86;u32 n3=t3^(c108&c109)^a68;s->a2=s->a1;s->a1=s->a0;s->a0=n3;s->b2=s->b1;s->b1=s->b0;s->b0=n1;s->c3=s->c2;s->c2=s->c1;s->c1=s->c0;s->c0=n2;
u32 tk=s->k0;s->k0=s->k1;s->k1=s->k2;s->k2=s->k3;s->k3=tk;u32 tv=s->v0;s->v0=s->v1;s->v1=s->v2;s->v2=s->v3;s->v3=tv;
return z;
}
ALWAYS_INLINE u32 krey32_step20(krey32_t *s){
u32 a65=(s->a2>>30u)|(s->a1<<2u),a92=(s->a2>>3u)|(s->a1<<29u);u32 a90=(s->a2>>5u)|(s->a1<<27u),a91=(s->a2>>4u)|(s->a1<<28u),a68=(s->a2>>27u)|(s->a1<<5u);u32 b68=(s->b2>>27u)|(s->b1<<5u),b83=(s->b2>>12u)|(s->b1<<20u);u32 b81=(s->b2>>14u)|(s->b1<<18u),b82=(s->b2>>13u)|(s->b1<<19u),b77=(s->b2>>18u)|(s->b1<<14u);u32 c65=(s->c2>>30u)|(s->c1<<2u),c110=(s->c3>>17u)|(s->c2<<15u);u32 c108=(s->c3>>19u)|(s->c2<<13u),c109=(s->c3>>18u)|(s->c2<<14u),c86=(s->c2>>9u)|(s->c1<<23u);u32 kw=s->k0,vw=s->v0;u32 t1=a65^a92,t2=b68^b83,t3=c65^c110^kw;u32 z=(t1^t2^t3)&0xFFFFFu;u32 n1=(t1^(a90&a91)^b77^vw)&0xFFFFFu;u32 n2=(t2^(b81&b82)^c86)&0xFFFFFu;u32 n3=(t3^(c108&c109)^a68)&0xFFFFFu;s->a2=(s->a2>>20u)|(s->a1<<12u);s->a1=(s->a1>>20u)|(s->a0<<12u);s->a0=(s->a0>>20u)|(n3<<12u);
s->b2=(s->b2>>20u)|(s->b1<<12u);s->b1=(s->b1>>20u)|(s->b0<<12u);s->b0=(s->b0>>20u)|(n1<<12u);s->c3=(s->c3>>20u)|(s->c2<<12u);s->c2=(s->c2>>20u)|(s->c1<<12u);s->c1=(s->c1>>20u)|(s->c0<<12u);s->c0=(s->c0>>20u)|(n2<<12u);u32 rk0=(s->k0>>20u)|(s->k1<<12u),rk1=(s->k1>>20u)|(s->k2<<12u);u32 rk2=(s->k2>>20u)|(s->k3<<12u),rk3=(s->k3>>20u)|(s->k0<<12u);s->k0=rk0;s->k1=rk1;s->k2=rk2;s->k3=rk3;u32 rv0=(s->v0>>20u)|(s->v1<<12u),rv1=(s->v1>>20u)|(s->v2<<12u);u32 rv2=(s->v2>>20u)|(s->v3<<12u),rv3=(s->v3>>20u)|(s->v0<<12u);s->v0=rv0;s->v1=rv1;s->v2=rv2;s->v3=rv3;
return z;
}
LOCAL_NOINLINE krey32_t krey32_init_val(u32 kw0,u32 kw1,u32 kw2,u32 kw3,u32 vw0,u32 vw1,u32 vw2,u32 vw3){
krey32_t s;u32 rk0=bitrev32_c(kw0),rk1=bitrev32_c(kw1),rk2=bitrev32_c(kw2);u32 rv0=bitrev32_c(vw0),rv1=bitrev32_c(vw1),rv2=bitrev32_c(vw2),rv3=bitrev32_c(vw3);s.a0=rk0;s.a1=rk1;s.a2=rk2&0xFFFFFFF8u;s.b0=rv0;s.b1=rv1;s.b2=rv2&0xFFFFF000u;s.c0=(rv2<<20u)|(rv3>>12u);s.c1=(rv3<<20u)|0x000FFFFFu;s.c2=0xFFFFFFFFu;s.c3=0xFFFC0000u;s.k0=kw0;s.k1=kw1;s.k2=kw2;s.k3=kw3;s.v0=vw0;s.v1=vw1;s.v2=vw2;s.v3=vw3;
for (u32 r=0u;r<36u;r++) (void)krey32_step(&s);
return s;
}
typedef struct { u32 A15,AL14,AR14,EL15,ER15,EL14,ER14,ER13,EL13,AL13,AR13;} p1_outer_t;
ALWAYS_INLINE p1_outer_t unpack_outer_148b(u32 z0,u32 z1,u32 z2,u32 z3,u32 z4){
p1_outer_t o;u32 u0=(((z4>>8u)&0x1u)<<1u)|(((z4>>9u)&0x1u)<<3u)|(((z4>>10u)&0x1u)<<5u)|(((z4>>11u)&0x1u)<<8u)|(((z4>>12u)&0x1u)<<11u)|(((z4>>13u)&0x7u)<<13u)|(((z4>>16u)&0x1u)<<17u)|(((z4>>17u)&0x1u)<<22u)|(((z4>>18u)&0x1u)<<24u)|(((z4>>19u)&0x1u)<<26u);u32 u1=((z2>>27u)&0x1Fu)|((z3&0x1u)<<5u)|(((z3>>1u)&0x3u)<<7u)|(((z3>>3u)&0xFFu)<<10u)|(((z3>>11u)&0x1u)<<19u)|(((z3>>12u)&0xFu)<<21u)|(((z3>>16u)&0x7u)<<26u)|(((z3>>19u)&0x3u)<<30u);u32 u2=((z3>>21u)&0x3u)|(((z3>>23u)&0x1u)<<3u)|(((z3>>24u)&0x3u)<<5u)|(((z3>>26u)&0x1u)<<8u)|(((z3>>27u)&0x1u)<<11u)|(((z3>>28u)&0x3u)<<14u)|(((z3>>30u)&0x3u)<<17u)|((z4&0x1u)<<20u)|(((z4>>1u)&0x1u)<<22u)|(((z4>>2u)&0xFu)<<24u)|(((z4>>6u)&0x1u)<<29u)|(((z4>>7u)&0x1u)<<31u);
u32 u3=((z1>>30u)&0x3u)|((z2&0x7Fu)<<2u)|(((z2>>7u)&0xFFu)<<10u)|(((z2>>15u)&0x3FFu)<<19u)|(((z2>>25u)&0x3u)<<30u);u32 u4=(z1&0x1FFu)|(((z1>>9u)&0xFFFFFu)<<10u)|(((z1>>29u)&0x1u)<<31u);o.A15=(u0&g_pre_u0_keep)|g_pre_u0_set;u32 db=u1&g_pre_m_a19_inv;o.AL14=db|g_pre_core_a1_19;o.AR14=db|g_pre_core_a2_19;u32 gb=(u2&g_pre_u2_keep)|g_pre_cg25_val_u2;o.EL15=gb|g_pre_core_e1_20;o.ER15=gb|g_pre_core_e2_20;u32 hb=u3&g_pre_m_e19_inv;o.EL14=hb|g_pre_core_e1_19;o.ER14=hb;o.ER13=u4|g_pre_cg25_mask_u4;o.EL13=o.ER13^g_pre_core_de18_xor;o.AL13=z0;o.AR13=z0^B31_DK;
return o;
}
ALWAYS_INLINE void sha256_round(u32 *a,u32 *b,u32 *c,u32 *d,u32 *e,u32 *f,u32 *g,u32 *h,u32 w,u32 k){
u32 t1=*h+S1(*e)+CH(*e,*f,*g)+k+w;u32 t2=S0(*a)+MAJ(*a,*b,*c);*h=*g;*g=*f;*f=*e;*e=*d+t1;*d=*c;*c=*b;*b=*a;*a=t1+t2;
}
LOCAL_NOINLINE u32 cold_S0(u32 x){ return S0(x);}
LOCAL_NOINLINE u32 cold_S1(u32 x){ return S1(x);}
LOCAL_NOINLINE u32 cold_MAJ(u32 a,u32 b,u32 c){ return MAJ(a,b,c);}
LOCAL_NOINLINE u32 cold_CH(u32 e,u32 f,u32 g){ return CH(e,f,g);}
LOCAL_NOINLINE u32 cold_ds0(u32 w,u32 d){ return ds0_add(w,d);}
LOCAL_NOINLINE state8_t sha256_round_val(state8_t st,u32 w,u32 k){
sha256_round(&st.w[0],&st.w[1],&st.w[2],&st.w[3],&st.w[4],&st.w[5],&st.w[6],&st.w[7],w,k);
return st;
}
ALWAYS_INLINE u32 pp_s0_T(u32 m){ return ((m<<7u)|(m>>25u))^((m<<18u)|(m>>14u))^(m<<3u);}
ALWAYS_INLINE u32 pp_s1_T(u32 m){ return ((m<<17u)|(m>>15u))^((m<<19u)|(m>>13u))^(m<<10u);}
LOCAL_NOINLINE u32 pp_carry_compat(u32 d,u32 x){
u32 c=d^x;
return (u32)((c&1u)==0u)&(u32)((((c>>1u)^d)&((~x)&0x7FFFFFFFu))==0u);
}
LOCAL_NOINLINE u32 pp_popcnt32(u32 x){
x=x-((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x=x+(x>>8u);x=x+(x>>16u);
return x&63u;
}
ALWAYS_INLINE u32 pp_parity32(u32 x){
x^=x>>16u;x^=x>>8u;x^=x>>4u;x^=x>>2u;x^=x>>1u;
return x&1u;
}
LOCAL_NOINLINE u32 pp_msb32(u32 x){
x|=x>>1u;x|=x>>2u;x|=x>>4u;x|=x>>8u;x|=x>>16u;
return x^(x>>1u);
}
LOCAL_NOINLINE u32 pp_pow2_dim(void){
u32 dim=32u-pp_popcnt32(g_pp_gf.pv),res=1u;
for (u32 k=0u;k<dim&&k<31u;k++) res <<= 1u;
return res;
}
LOCAL_NOINLINE u32 pp_scatter(u32 free_mask,u32 idx){
u32 res=0u,bit=1u;
for (u32 k=0u;k<32u;k++){
if(free_mask&bit){ if(idx&1u) res|=bit;idx >>= 1u;}
bit <<= 1u;
}
return res;
}
LOCAL_NOINLINE u32 pp_carry_path_ref(u32 d,u32 c_ref,u32 flip_mask){
u32 x=0u,c=0u,bit=1u;
for (u32 b=0u;b<31u;b++){
u32 db=(d&bit)!=0u?1u:0u;u32 xb=db^c;
if(xb){
x|=bit;u32 rn=(c_ref&(bit<<1u))!=0u?1u:0u;c=((flip_mask&bit)!=0u)?(rn^1u):rn;
} else {
c=db;
}
bit <<= 1u;
}
if(((d>>31u)^c)&1u) x|=0x80000000u;
return x;
}
LOCAL_NOINLINE u32 pp_gf_get(u32 i){
if(i<16u){
if(i<8u){
if(i<4u) return (i<2u)?((i==0u)?g_pp_gf.r0:g_pp_gf.r1):((i==2u)?g_pp_gf.r2:g_pp_gf.r3);
return (i<6u)?((i==4u)?g_pp_gf.r4:g_pp_gf.r5):((i==6u)?g_pp_gf.r6:g_pp_gf.r7);
}
if(i<12u) return (i<10u)?((i==8u)?g_pp_gf.r8:g_pp_gf.r9):((i==10u)?g_pp_gf.r10:g_pp_gf.r11);
return (i<14u)?((i==12u)?g_pp_gf.r12:g_pp_gf.r13):((i==14u)?g_pp_gf.r14:g_pp_gf.r15);
}
if(i<24u){
if(i<20u) return (i<18u)?((i==16u)?g_pp_gf.r16:g_pp_gf.r17):((i==18u)?g_pp_gf.r18:g_pp_gf.r19);
return (i<22u)?((i==20u)?g_pp_gf.r20:g_pp_gf.r21):((i==22u)?g_pp_gf.r22:g_pp_gf.r23);
}
if(i<28u) return (i<26u)?((i==24u)?g_pp_gf.r24:g_pp_gf.r25):((i==26u)?g_pp_gf.r26:g_pp_gf.r27);
return (i<30u)?((i==28u)?g_pp_gf.r28:g_pp_gf.r29):((i==30u)?g_pp_gf.r30:g_pp_gf.r31);
}
LOCAL_NOINLINE void pp_gf_set(u32 i,u32 val){
if(i==0u) g_pp_gf.r0=val;else if(i==1u) g_pp_gf.r1=val;
else if(i==2u) g_pp_gf.r2=val;else if(i==3u) g_pp_gf.r3=val;
else if(i==4u) g_pp_gf.r4=val;else if(i==5u) g_pp_gf.r5=val;
else if(i==6u) g_pp_gf.r6=val;else if(i==7u) g_pp_gf.r7=val;
else if(i==8u) g_pp_gf.r8=val;else if(i==9u) g_pp_gf.r9=val;
else if(i==10u) g_pp_gf.r10=val;else if(i==11u) g_pp_gf.r11=val;
else if(i==12u) g_pp_gf.r12=val;else if(i==13u) g_pp_gf.r13=val;
else if(i==14u) g_pp_gf.r14=val;else if(i==15u) g_pp_gf.r15=val;
else if(i==16u) g_pp_gf.r16=val;else if(i==17u) g_pp_gf.r17=val;
else if(i==18u) g_pp_gf.r18=val;else if(i==19u) g_pp_gf.r19=val;
else if(i==20u) g_pp_gf.r20=val;else if(i==21u) g_pp_gf.r21=val;
else if(i==22u) g_pp_gf.r22=val;else if(i==23u) g_pp_gf.r23=val;
else if(i==24u) g_pp_gf.r24=val;else if(i==25u) g_pp_gf.r25=val;
else if(i==26u) g_pp_gf.r26=val;else if(i==27u) g_pp_gf.r27=val;
else if(i==28u) g_pp_gf.r28=val;else if(i==29u) g_pp_gf.r29=val;
else if(i==30u) g_pp_gf.r30=val;else g_pp_gf.r31=val;
}
LOCAL_NOINLINE void pp_gf_init(void){
g_pp_gf.r0=0u;g_pp_gf.r1=0u;g_pp_gf.r2=0u;g_pp_gf.r3=0u;g_pp_gf.r4=0u;g_pp_gf.r5=0u;g_pp_gf.r6=0u;g_pp_gf.r7=0u;g_pp_gf.r8=0u;g_pp_gf.r9=0u;g_pp_gf.r10=0u;g_pp_gf.r11=0u;g_pp_gf.r12=0u;g_pp_gf.r13=0u;g_pp_gf.r14=0u;g_pp_gf.r15=0u;g_pp_gf.r16=0u;g_pp_gf.r17=0u;g_pp_gf.r18=0u;g_pp_gf.r19=0u;g_pp_gf.r20=0u;g_pp_gf.r21=0u;g_pp_gf.r22=0u;g_pp_gf.r23=0u;g_pp_gf.r24=0u;g_pp_gf.r25=0u;g_pp_gf.r26=0u;g_pp_gf.r27=0u;g_pp_gf.r28=0u;g_pp_gf.r29=0u;g_pp_gf.r30=0u;g_pp_gf.r31=0u;g_pp_gf.pv=0u;g_pp_gf.rhs=0u;
}
LOCAL_NOINLINE u32 pp_gf_add(u32 m,u32 v){
u32 vm=0u-(v&1u),bm=0x80000000u;
for (u32 k=0u;k<32u;k++){
u32 idx=31u-k;
if(m&bm){
if(g_pp_gf.pv&bm){
m^=pp_gf_get(idx);vm^=(0u-(u32)((g_pp_gf.rhs&bm)!=0u));
} else {
pp_gf_set(idx,m);g_pp_gf.pv|=bm;g_pp_gf.rhs|=vm&bm;
return 1u;
}
}
bm >>= 1u;
}
return (u32)(vm==0u);
}
LOCAL_NOINLINE u32 pp_gf_solve(u32 free_bits){
u32 x=free_bits&(~g_pp_gf.pv),bm=1u;
for (u32 idx=0u;idx<32u;idx++){
if(g_pp_gf.pv&bm){
u32 row=pp_gf_get(idx);
if(((u32)((g_pp_gf.rhs&bm)!=0u)^pp_parity32(row&x))!=0u) x|=bm;
}
bm <<= 1u;
}
return x;
}
LOCAL_NOINLINE void pp_gf_fixed_u(void){
u32 w0=pp_gf_solve(0u),fm=~g_pp_gf.pv,vary=0u,bit=1u;
for (u32 b=0u;b<32u;b++){
if(fm&bit) vary|=(pp_gf_solve(bit)^w0);
bit <<= 1u;
}
u32 vm=~vary;g_pp_vm=vm;g_pp_vv=(~w0)&vm;
}
LOCAL_NOINLINE u32 pp_apply_s0_poly(u32 im,u32 y){
u32 a=0u,c=y;
for (u32 k=0u;k<32u;k++){
if(im&1u) a^=c;
im >>= 1u;c=s0(c);
}
return a;
}
LOCAL_NOINLINE u32 pp_signed_pat(u32 mask,u32 pat){
u32 res=0u,bit=1u;
for (u32 b=0u;b<32u;b++){
if(mask&bit){ res=(pat&1u)?(res-bit):(res+bit);pat >>= 1u;}
bit <<= 1u;
}
return res;
}
LOCAL_NOINLINE u32 pp_build_sheet(u32 is_s1,u32 d,u32 x,u32 tgt){
u32 y=is_s1?s1(x):s0(x);
if(!pp_carry_compat(d,x)||!pp_carry_compat(tgt,y)) return 0u;
pp_gf_init();u32 cx=d^x,cy=tgt^y,bit=1u;
for (u32 b=0u;b<31u;b++){
if(x&bit){ if(!pp_gf_add(bit,((cx>>1u)&bit)!=0u?1u:0u)) return 0u;}
if(y&bit){ if(!pp_gf_add(is_s1?pp_s1_T(bit):pp_s0_T(bit),((cy>>1u)&bit)!=0u?1u:0u)) return 0u;}
bit <<= 1u;
}
return 1u;
}
LOCAL_NOINLINE u32 pp_build_both(u32 d,u32 x,u32 t0,u32 t1){
u32 y0=s0(x),y1=s1(x);
if(!pp_carry_compat(d,x)||!pp_carry_compat(t0,y0)||!pp_carry_compat(t1,y1)) return 0u;
pp_gf_init();u32 cx=d^x,c0=t0^y0,c1=t1^y1,bit=1u;
for (u32 b=0u;b<31u;b++){
if(x&bit){ if(!pp_gf_add(bit,((cx>>1u)&bit)!=0u?1u:0u)) return 0u;}
if(y0&bit){ if(!pp_gf_add(pp_s0_T(bit),((c0>>1u)&bit)!=0u?1u:0u)) return 0u;}
if(y1&bit){ if(!pp_gf_add(pp_s1_T(bit),((c1>>1u)&bit)!=0u?1u:0u)) return 0u;}
bit <<= 1u;
}
return 1u;
}
LOCAL_NOINLINE u32 pp_sheet_cnt(u32 d_path,u32 xk,u32 d_other,u32 im_s0){
u32 ok=im_s0?pp_build_sheet(0u,d_other,pp_apply_s0_poly(im_s0,xk),d_path)
: pp_build_sheet(0u,d_path,xk,d_other);
return ok?pp_pow2_dim():0u;
}
LOCAL_NOINLINE u32 pp_carry_union(u32 d_path,u32 c_ref,u32 d_other,u32 im_s0,u32 cap){
u32 tot=0u,ns=0u;u32 x0=pp_carry_path_ref(d_path,c_ref,0u);tot+=pp_sheet_cnt(d_path,x0,d_other,im_s0);u32 bit1=1u;
for (u32 b1=0u;b1<31u&&ns<cap;b1++){
if(x0&bit1){
u32 x1=pp_carry_path_ref(d_path,c_ref,bit1);ns++;tot+=pp_sheet_cnt(d_path,x1,d_other,im_s0);u32 bit2=bit1<<1u;
for (u32 b2=b1+1u;b2<31u&&ns<cap;b2++){
if(x1&bit2){
u32 m12=bit1|bit2;u32 x2=pp_carry_path_ref(d_path,c_ref,m12);ns++;tot+=pp_sheet_cnt(d_path,x2,d_other,im_s0);u32 bit3=bit2<<1u;
for (u32 b3=b2+1u;b3<31u&&ns<cap;b3++){
if(x2&bit3){
u32 m123=m12|bit3;u32 x3=pp_carry_path_ref(d_path,c_ref,m123);ns++;tot+=pp_sheet_cnt(d_path,x3,d_other,im_s0);
if(im_s0){
u32 bit4=bit3<<1u;
for (u32 b4=b3+1u;b4<31u&&ns<cap;b4++){
if(x3&bit4){
u32 x4=pp_carry_path_ref(d_path,c_ref,m123|bit4);ns++;tot+=pp_sheet_cnt(d_path,x4,d_other,im_s0);
}
bit4 <<= 1u;
}
}
}
bit3 <<= 1u;
}
}
bit2 <<= 1u;
}
}
bit1 <<= 1u;
}
return tot;
}
LOCAL_NOINLINE u32 pp_sheet_union_2c(u32 d,u32 x,u32 tgt){
u32 tot=0u;
if(pp_build_sheet(0u,d,x,tgt)) tot+=pp_pow2_dim();
u32 bit=1u;
for (u32 b=0u;b<31u;b++){
u32 b1=bit<<1u;
if(x&bit){
if((x&b1)==0u){
u32 x1=x^b1;
if(pp_build_sheet(0u,d,x1,tgt)) tot+=pp_pow2_dim();
if(b<30u){
u32 x2=x1^(bit<<2u);
if(pp_build_sheet(0u,d,x2,tgt)) tot+=pp_pow2_dim();
}
} else if(b<30u&&(x&(bit<<2u))==0u){
u32 xc=x^b1^(bit<<2u);
if(pp_build_sheet(0u,d,xc,tgt)) tot+=pp_pow2_dim();
if(b<29u&&(x&(bit<<3u))==0u){
u32 xc3=xc^(bit<<3u);
if(pp_build_sheet(0u,d,xc3,tgt)) tot+=pp_pow2_dim();
}
}
}
bit <<= 1u;
}
return tot;
}
ALWAYS_INLINE u32 pp_try_k6(u32 w15_0,u32 dw15,u32 t15_0,u32 t15_1,u32 v,u32 cg_forbid,u32 s1_e1){
if((v&cg_forbid)!=0u||(S1(v)&s1_e1)!=0u) return 0u;
if(ds0_add(w15_0^v,dw15)!=t15_0||ds1_add(w15_0^v,dw15)!=t15_1) return 0u;
u32 opv=g_pp_gf.pv;(void)pp_gf_add(v,0u);
return (u32)(g_pp_gf.pv!=opv);
}
LOCAL_NOINLINE u32 preprocess_select_path_and_witness(void){
u32 dk=B31_DK;u32 im_s0=0u,seed=1u;
for (u32 tr=0u;tr<PREPROC_P0_TR;tr++){
pp_gf_init();u32 bit=1u;
for (u32 b=0u;b<32u;b++){
u32 row=0u,cur=s0(seed),kbit=1u;
for (u32 k=0u;k<32u;k++){
if(cur&bit) row|=kbit;
cur=s0(cur);kbit <<= 1u;
}
(void)pp_gf_add(row,(seed&bit)!=0u?1u:0u);bit <<= 1u;
}
if(g_pp_gf.pv==0xFFFFFFFFu){ im_s0=pp_gf_solve(0u);break;}
seed=(seed<<1u)^0x1du;
}
if(im_s0==0u) return 0u;
u32 ms0=s0(dk),ms1=s1(dk);u32 r2_dk=(dk>>2u)|(dk<<30u),r11_dk=(dk>>11u)|(dk<<21u);u32 s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk);g_pre_sel.core_m_e19=s0_dk;g_pre_sel.core_e1_19=s0_dk;g_pre_sel.core_e2_19=0u;g_pre_sel.core_m_e20=s1s1_dk;g_pre_sel.core_e1_20=s1s1_dk&s0_dk;g_pre_sel.core_e2_20=s1s1_dk&(~s0_dk);g_pre_sel.core_de18=dk-g_pre_sel.core_e1_20;g_pre_sel.core_de18_xor=dk|g_pre_sel.core_e1_20;g_pre_sel.core_m_a19=s0_dk|s1_dk;g_pre_sel.ring_apm=dk|g_pre_sel.core_m_a19;g_pre_sel.core_xa=g_pre_sel.ring_apm;g_pre_sel.core_a2_19=s0_dk|r11_dk;g_pre_sel.core_a1_19=s1_dk&(~r11_dk);u32 core_ve4_1q=g_pre_sel.core_a2_19&(~g_pre_sel.core_e1_20);u32 core_me4_1q=core_ve4_1q|g_pre_sel.core_e2_20;g_pre_sel.core_ve4_2q=core_ve4_1q&(~r11_dk);
g_pre_sel.core_me4_2q=core_me4_1q&(~r11_dk);g_pre_sel.cg25_mask_u4=(dk>>1u)|g_pre_sel.core_e1_20;u32 b_hi=pp_msb32(ms1),b_lo=ms1&(0u-ms1),b_mid=ms1^b_hi^b_lo;g_pre_sel.img0=b_hi+b_mid+b_lo;g_pre_sel.img1=b_hi-b_mid+b_lo;g_pre_sel.img2=b_hi+b_mid-b_lo;g_pre_sel.img3=b_hi-b_mid-b_lo;g_pre_sel.img4=(0u-b_hi)+b_mid+b_lo;g_pre_sel.img5=(0u-b_hi)-b_mid+b_lo;g_pre_sel.img6=(0u-b_hi)+b_mid-b_lo;g_pre_sel.img7=(0u-b_hi)-b_mid-b_lo;u32 dw15=0u-ms0,dw14=s0(ms0);g_pre_sel.dw15=dw15;g_pre_sel.dw14=dw14;u32 dw11=g_pre_sel.img6;u32 x11=dw11^(0u-(b_hi<<1u));u32 x12=pp_apply_s0_poly(im_s0,x11<<1u);u32 x14_msb=pp_msb32(dw14),x14=dw14^(x14_msb<<1u)^(x14_msb>>1u);g_pre_sel.dw11=dw11;u32 x10=s1(ms0),y10=s0(x10);u32 top0_d10=0u,top0_f11=0u,top0_p10=33u;
u32 top1_d10=0u,top1_f11=0u,top1_p10=33u;
for (u32 q10=0u;q10<PREPROC_P2_Q10;q10++){
u32 d10=pp_signed_pat(x10,q10);
if((d10&dk)!=0u||!pp_carry_compat(d10,x10)) continue;
if(!pp_build_both(dw15,ms0,0u-dw14,0u-d10)) continue;
u32 f11=pp_carry_union(dw11,dw11,0u-d10,0u,PREPROC_E3_CAP);u32 p10=pp_popcnt32(d10);
if(f11>top0_f11||(f11==top0_f11&&(p10<top0_p10||(p10==top0_p10&&d10<top0_d10)))){
top1_f11=top0_f11;top1_p10=top0_p10;top1_d10=top0_d10;top0_f11=f11;top0_p10=p10;top0_d10=d10;
} else if(f11>top1_f11||(f11==top1_f11&&(p10<top1_p10||(p10==top1_p10&&d10<top1_d10)))){
top1_f11=f11;top1_p10=p10;top1_d10=d10;
}
}
if(top0_f11==0u) return 0u;
u32 best_dw10=0u,best_dw9=0u,best_t16=0u,best_prod=0u;
for (u32 c_i=0u;c_i<2u;c_i++){
u32 d10_c=(c_i==0u)?top0_d10:top1_d10;u32 f11_c=(c_i==0u)?top0_f11:top1_f11;
if(f11_c==0u) continue;
u32 c_dw9=0u,c_t16=0u,c_dim10=0u,c_popd9=33u;
for (u32 q9=0u;q9<PREPROC_P2_Q9;q9++){
u32 t16=pp_signed_pat(y10,q9);
if((t16&dk)!=0u) continue;
if(!pp_build_sheet(1u,dw14,x14,t16)) continue;
if(!pp_build_sheet(0u,d10_c,x10,t16)) continue;
u32 dim10=32u-pp_popcnt32(g_pp_gf.pv);u32 d9=dk-t16,popd9=pp_popcnt32(d9);
if(dim10>c_dim10||(dim10==c_dim10&&(popd9<c_popd9||(popd9==c_popd9&&d9<c_dw9)))){
c_dim10=dim10;c_popd9=popd9;c_dw9=d9;c_t16=t16;
}
}
if(c_dim10==0u) continue;
u32 f10_c=pp_carry_union(c_t16,c_t16^y10,d10_c,im_s0,PREPROC_REF2_CAP);u32 ma_c=f11_c>>8u,mb_c=f10_c>>4u,prod_c=0u;
for (u32 mk=0u;mk<16u;mk++){ if(mb_c&1u) prod_c+=ma_c;ma_c <<= 1u;mb_c >>= 1u;}
if(prod_c>best_prod){
best_prod=prod_c;best_dw10=d10_c;best_dw9=c_dw9;best_t16=c_t16;
}
}
if(best_prod==0u) return 0u;
g_pre_sel.dw10=best_dw10;g_pre_sel.dw9=best_dw9;u32 lsb12=x12&(0u-x12),mask_y13=x12|(lsb12<<1u);u32 y13=0u,x13=0u;
for (u32 m=1u;m<PREPROC_P3_M13;m++){
u32 cy=pp_scatter(mask_y13,m);
if(pp_popcnt32(cy)>11u) continue;
u32 cx=pp_apply_s0_poly(im_s0,cy);
if(pp_popcnt32(cx)>11u) continue;
u32 has12=0u,has13=0u;
for (u32 q=0u;q<PREPROC_P3_Q12&&!has12;q++){
u32 d12=pp_signed_pat(cy,q);
if((d12&dk)==0u&&pp_carry_compat(d12,x12)&&pp_carry_compat(0u-d12,cy)){
if(pp_build_sheet(0u,d12,x12,0u-dw11-g_pre_sel.img6)) has12=1u;
}
}
if(!has12) continue;
for (u32 q=0u;q<PREPROC_P3_Q13&&!has13;q++){
u32 d13=pp_signed_pat(cx,q);
if((d13&dk)==0u&&pp_carry_compat(d13,cx)){
if(pp_build_both(dw14,x14,0u-d13,best_t16)) has13=1u;
}
}
if(has13){ y13=cy;x13=cx;break;}
}
if(x13==0u||y13==0u) return 0u;
u32 best_dw13=0u,best_dim14=0u,best_pop4=33u;
for (u32 q13=0u;q13<PREPROC_P3_Q13;q13++){
u32 d13=pp_signed_pat(x13,q13);
if((d13&dk)!=0u||!pp_carry_compat(d13,x13)) continue;
if(!pp_build_both(dw14,x14,0u-d13,best_t16)) continue;
u32 dim14=32u-pp_popcnt32(g_pp_gf.pv);u32 dw4_c=0u-d13,pop4=pp_popcnt32(dw4_c);
if(dim14>best_dim14||(dim14==best_dim14&&(pop4<best_pop4||(pop4==best_pop4&&dw4_c<(0u-best_dw13))))){
best_dim14=dim14;best_pop4=pop4;best_dw13=d13;
}
}
if(best_dim14==0u) return 0u;
u32 dw13=best_dw13,dw4=0u-dw13;u32 best_dw12=0u,best_f13=0u,best_dim4=0u,best_f12=0u,best_msb12=0xFFFFFFFFu,best_popn12=33u,best_cw12=99u;
for (u32 q12=0u;q12<PREPROC_P3_Q12;q12++){
u32 d12=pp_signed_pat(y13,q12);
if((d12&dk)!=0u||!pp_carry_compat(d12,x12)||!pp_carry_compat(0u-d12,y13)) continue;
u32 pc12=pp_popcnt32(d12^x12),pc13=pp_popcnt32((0u-d12)^y13);
if(pc12>17u||pc13>17u) continue;
if(!pp_build_sheet(0u,d12,x12,0u-dw11-g_pre_sel.img6)) continue;
u32 f12_c=pp_pow2_dim();
if(!pp_build_sheet(0u,dw4,x13,0u-d12)) continue;
u32 dim4=32u-pp_popcnt32(g_pp_gf.pv);u32 f13_c=pp_sheet_union_2c(dw13,x13,0u-d12);u32 msb12=pp_msb32(d12),popn12=pp_popcnt32(0u-d12),cw12=pc12+pc13;u32 better=0u;
if(f13_c!=best_f13) better=(f13_c>best_f13);
else if(dim4!=best_dim4) better=(dim4>best_dim4);
else if(f12_c!=best_f12) better=(f12_c>best_f12);
else if(msb12!=best_msb12) better=(msb12<best_msb12);
else if(popn12!=best_popn12) better=(popn12<best_popn12);
else if(cw12!=best_cw12) better=(cw12<best_cw12);
else better=(d12<best_dw12);
if(better){
best_f13=f13_c;best_dim4=dim4;best_f12=f12_c;best_msb12=msb12;best_popn12=popn12;best_cw12=cw12;best_dw12=d12;
}
}
if(best_f13==0u) return 0u;
u32 dw12=best_dw12;g_pre_sel.dw13=dw13;g_pre_sel.dw4=dw4;g_pre_sel.dw12=dw12;{
if(!pp_build_sheet(0u,dw13,x13,0u-dw12)) return 0u;
pp_gf_fixed_u();g_pre_sel.f13_vm0=g_pp_vm;g_pre_sel.f13_vv0=g_pp_vv;u32 nbr=0u,bit=1u;g_pre_sel.f13_vm1=0u;g_pre_sel.f13_vv1=0u;g_pre_sel.f13_vm2=0u;g_pre_sel.f13_vv2=0u;
for (u32 b=0u;b<31u;b++){
u32 b1=bit<<1u;
if((x13&bit)&&((x13&b1)==0u)){
u32 x1=x13^b1;
if(pp_build_sheet(0u,dw13,x1,0u-dw12)){
pp_gf_fixed_u();
if(nbr==0u){ g_pre_sel.f13_vm1=g_pp_vm&0x7FFFFFFFu;g_pre_sel.f13_vv1=g_pp_vv&0x7FFFFFFFu;}
else if(nbr==1u){ g_pre_sel.f13_vm2=g_pp_vm&0x7FFFFFFFu;g_pre_sel.f13_vv2=g_pp_vv&0x7FFFFFFFu;}
nbr++;
}
if(b<30u&&(x13&(bit<<2u))){
u32 x2=x1^(bit<<2u);
if(pp_build_sheet(0u,dw13,x2,0u-dw12)){
pp_gf_fixed_u();
if(nbr==0u){ g_pre_sel.f13_vm1=g_pp_vm&0x7FFFFFFFu;g_pre_sel.f13_vv1=g_pp_vv&0x7FFFFFFFu;}
else if(nbr==1u){ g_pre_sel.f13_vm2=g_pp_vm&0x7FFFFFFFu;g_pre_sel.f13_vv2=g_pp_vv&0x7FFFFFFFu;}
nbr++;
}
}
}
bit <<= 1u;
}
if(nbr!=2u) return 0u;
if(!pp_build_sheet(0u,dw12,x12,0u-dw11-g_pre_sel.img6)) return 0u;
pp_gf_fixed_u();g_pre_sel.f12_vm=g_pp_vm;g_pre_sel.f12_vv=g_pp_vv;
}
{
if(!pp_build_both(dw15,ms0,0u-dw14,0u-g_pre_sel.dw10)) return 0u;
u32 w15_0=pp_gf_solve(0u),t15_0=0u-dw14,t15_1=0u-g_pre_sel.dw10;u32 forbid=g_pre_sel.core_xa|g_pre_sel.core_m_e20|core_me4_1q;u32 cg_forbid=forbid|(r2_dk>>2u)|(g_pre_sel.core_e1_20>>1u)|((g_pre_sel.core_m_e20&(~g_pre_sel.core_e1_20))<<1u);u32 s1_e1=S1(g_pre_sel.core_e1_20),k6_sup=0u,nk6=0u;g_pre_sel.k6_0=0u;g_pre_sel.k6_1=0u;g_pre_sel.k6_2=0u;g_pre_sel.k6_3=0u;g_pre_sel.k6_4=0u;g_pre_sel.k6_5=0u;pp_gf_init();u32 m1=1u;
for (u32 i=0u;i<32u;i++){
if(pp_try_k6(w15_0,dw15,t15_0,t15_1,m1,cg_forbid,s1_e1)){
if(nk6==0u) g_pre_sel.k6_0=m1;else if(nk6==1u) g_pre_sel.k6_1=m1;
else if(nk6==2u) g_pre_sel.k6_2=m1;else if(nk6==3u) g_pre_sel.k6_3=m1;
nk6++;k6_sup|=m1;
}
m1 <<= 1u;
}
m1=1u;
for (u32 i=0u;i<32u;i++){
u32 m2=m1<<1u;
for (u32 j=i+1u;j<32u;j++){
u32 v=m1|m2;
if(pp_try_k6(w15_0,dw15,t15_0,t15_1,v,cg_forbid,s1_e1)){ g_pre_sel.k6_4=v;nk6++;k6_sup|=v;}
m2 <<= 1u;
}
m1 <<= 1u;
}
m1=1u;
for (u32 i=0u;i<32u;i++){
u32 m2=m1<<1u;
for (u32 j=i+1u;j<32u;j++){
u32 m3=m2<<1u;
for (u32 l=j+1u;l<32u;l++){
u32 v=m1|m2|m3;
if(pp_try_k6(w15_0,dw15,t15_0,t15_1,v,cg_forbid,s1_e1)){ g_pre_sel.k6_5=v;nk6++;k6_sup|=v;}
m3 <<= 1u;
}
m2 <<= 1u;
}
m1 <<= 1u;
}
if(nk6!=6u) return 0u;
u32 wm=w15_0;
if(wm&pp_msb32(g_pre_sel.k6_5)) wm^=g_pre_sel.k6_5;
if(wm&pp_msb32(g_pre_sel.k6_4)) wm^=g_pre_sel.k6_4;
if(wm&g_pre_sel.k6_3) wm^=g_pre_sel.k6_3;
if(wm&g_pre_sel.k6_2) wm^=g_pre_sel.k6_2;
if(wm&g_pre_sel.k6_1) wm^=g_pre_sel.k6_1;
if(wm&g_pre_sel.k6_0) wm^=g_pre_sel.k6_0;
wm^=g_pre_sel.k6_0^g_pre_sel.k6_1^g_pre_sel.k6_2^g_pre_sel.k6_3;g_pre_sel.w15_l=wm;u32 b0=S1(1u<<6u)&S1(1u<<25u);g_pre_sel.cg25_mask_u2=k6_sup|(r2_dk>>1u);g_pre_sel.cg25_val_u2=(wm&k6_sup)|(r2_dk>>1u);g_pre_sel.cg25_mask_u0=g_pre_sel.cg25_mask_u2|(r11_dk>>1u)|(r2_dk>>2u)|b0;g_pre_sel.cg25_val_u0=g_pre_sel.cg25_val_u2|(r11_dk>>1u)|b0;
}
{
if(!pp_build_both(dw14,x14,0u-dw13,best_t16)) return 0u;
g_pre_sel.w14_l=pp_gf_solve(0u);
if(!pp_build_sheet(0u,dw4,x13,0u-dw12)) return 0u;
g_pre_sel.w4_ref=pp_gf_solve(0u);g_pre_sel.w5_ref=0x55555555u;u32 ring_ca=SHA256_K40_16;u32 ring_ce=SHA256_K40_16+SHA256_IV_3;u32 w16_ok=0u,w16_sel=0u;
for (u32 t=0u;t<PREPROC_P5_W16_LIM;t++){
u32 a_c=(s0(t+SHA256_K40_0)&(~g_pre_sel.core_xa))|g_pre_sel.ring_apm;u32 w_c=a_c-ring_ca;u32 e_c=ring_ce+w_c;
if((e_c&g_pre_sel.core_me4_2q)==g_pre_sel.core_ve4_2q &&
ds0_add(w_c,dk)==(0u-dw15)&&ds1_add(w_c,dk)==(0u-dw11)){
w16_sel=w_c;w16_ok=1u;break;
}
}
if(!w16_ok) return 0u;
g_pre_sel.w16_ref=w16_sel;g_pre_sel.ring_ca=ring_ca;g_pre_sel.ring_ce=ring_ce;
}
{
if(ds0_add(g_pre_sel.w14_l,dw14)!=(0u-dw13)||ds1_add(g_pre_sel.w14_l,dw14)!=best_t16) return 0u;
if(ds0_add(g_pre_sel.w4_ref,dw4)!=(0u-dw12)) return 0u;
u32 ring_ok=0u;
for (u32 cid=0u;cid<PREPROC_P5_RING;cid++){
u32 u0=s0(cid+SHA256_K40_1),u1=s0(cid+SHA256_K40_2),u2=s0(cid+SHA256_K40_3);u32 u3=s0(cid+SHA256_K40_4),u4=s0(cid+SHA256_K40_5),u5=s0(cid+SHA256_K40_6);u32 w17=u0+u1;u32 aL=g_pre_sel.ring_ca+g_pre_sel.w16_ref;u32 bL=(u0&(~(g_pre_sel.core_xa|g_pre_sel.cg25_mask_u0)))|(g_pre_sel.ring_apm|g_pre_sel.cg25_val_u0);u32 cL=(u1&(~g_pre_sel.core_m_a19))|g_pre_sel.core_a1_19;u32 cR=(u1&(~g_pre_sel.core_m_a19))|g_pre_sel.core_a2_19;u32 dL=u5,dR=u5^dk;u32 eL=g_pre_sel.ring_ce+g_pre_sel.w16_ref;u32 fB=(u2&(~(g_pre_sel.core_m_e20|g_pre_sel.cg25_mask_u2)))|g_pre_sel.cg25_val_u2;u32 fL=fB|g_pre_sel.core_e1_20,fR=fB|g_pre_sel.core_e2_20;u32 gB=u3&(~g_pre_sel.core_m_e19);u32 gL=gB|g_pre_sel.core_e1_19,gR=gB;u32 hR=u4|g_pre_sel.cg25_mask_u4,hL=hR+g_pre_sel.core_de18;
u32 t2L=S0(aL)+MAJ(aL,bL,cL),t2R=S0(aL)+MAJ(aL,bL,cR);u32 t1L=hL+S1(eL)+CH(eL,fL,gL)+SHA256_K40_17+w17;u32 t1R=hR+S1(eL)+CH(eL,fR,gR)+SHA256_K40_17+w17;u32 bad=(t2L^t2R)|((((dL+t1L)-(t1L+t2L))^((dR+t1R)-(t1R+t2R)))^dk);u32 kw_g=g_pre_sel.w15_l^((cid&1u)?g_pre_sel.k6_0:0u)^((cid&2u)?g_pre_sel.k6_1:0u)
^ ((cid&4u)?g_pre_sel.k6_2:0u)^((cid&8u)?g_pre_sel.k6_3:0u)
^ ((cid&16u)?g_pre_sel.k6_4:0u)^((cid&32u)?g_pre_sel.k6_5:0u);bad|=(ds0_add(kw_g,dw15)^(0u-dw14))|(ds1_add(kw_g,dw15)^(0u-g_pre_sel.dw10));
if(bad==0u) ring_ok++;
}
if(ring_ok!=PREPROC_P5_RING) return 0u;
}
if((g_pre_sel.cg25_mask_u0&g_pre_sel.core_xa)!=0u||(g_pre_sel.cg25_mask_u2&g_pre_sel.core_m_e20)!=0u) return 0u;
return 1u;
}

/* Zero-trie S7 K=512 9-bit algebraic cube decoder (verified 512/512 against pp_build_sheet in bind_preproc_sel!) */
ALWAYS_INLINE u32 s7_rc_from_t(u32 t){
u32 t0=t&1u,t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t4=(t>>4u)&1u;
u32 t5=(t>>5u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u,p78=t7|t8;
return (1u<<2u)|(t0<<3u)|((t0^1u)<<4u)|(t0<<5u)|((t1^1u)<<6u)|(t1<<7u)|(3u<<8u)
| ((t2^1u)*0x1C00u)|(t2<<13u)|(t3<<14u)|((t4^1u)<<16u)|(t4<<17u)|(t5<<18u)|(1u<<19u)
| ((t6^1u)*0xF00000u)|(t6<<24u)|((t7^1u)<<26u)|((t7^t8^1u)<<27u)|((p78^1u)*0x70000000u)|(p78<<31u);
}
ALWAYS_INLINE u32 s7_vv_from_t(u32 t){
u32 t0=t&1u,t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t4=(t>>4u)&1u;
u32 t5=(t>>5u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
return ((t0^1u)<<2u)|(t0<<4u)|((t1^1u)<<5u)|(t1<<6u)|((t2^1u)<<9u)|(t2<<10u)
| (t3<<13u)|((t4^1u)<<15u)|(t4<<16u)|(t5<<17u)|(t6<<19u)|(t7<<25u)|((t8^1u)<<26u)|(t8<<27u);
}
LOCAL_NOINLINE u32 bind_preproc_sel(void){
g_pre_u0_keep=0xFFFFFFFFu;g_pre_u0_set=0u;g_pre_m_a19_inv=0xFFFFFFFFu;g_pre_core_a1_19=0u;g_pre_core_a2_19=0u;g_pre_u2_keep=0xFFFFFFFFu;g_pre_cg25_val_u2=0u;g_pre_core_e1_20=0u;g_pre_core_e2_20=0u;g_pre_m_e19_inv=0xFFFFFFFFu;g_pre_core_e1_19=0u;g_pre_cg25_mask_u4=0u;g_pre_core_de18_xor=0u;p1_outer_t fm=unpack_outer_148b(0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu);u32 wbad=((~fm.A15)^(g_pre_sel.core_xa|g_pre_sel.cg25_mask_u0))
| ((~fm.AL14)^g_pre_sel.core_m_a19)
| ((~fm.EL15)^(g_pre_sel.core_m_e20|g_pre_sel.cg25_mask_u2))
| ((~fm.ER14)^g_pre_sel.core_m_e19)
| ((~fm.ER13)^g_pre_sel.cg25_mask_u4);
if(wbad!=0u) return 0u;
/* Constructively verify ALL 512/512 S7 dW[12] twins against pp_build_sheet (f12, f13, f4) AND f12's 3 constant GF(2) rows (21,29,31)! */
u32 x12=g_pre_sel.f12_vm, x13=g_pre_sel.f13_vm0|B31_DK;
u32 base_found=0u, tw_ok=0u;
u32 d12_base=g_pre_sel.dw12, d4=g_pre_sel.dw4, d13=g_pre_sel.dw13, d11=g_pre_sel.dw11, im6=g_pre_sel.img6;
for (u32 t=0u;t<512u;t++){
u32 rc=s7_rc_from_t(t), vv=s7_vv_from_t(t), d12=rc-d4;
if(!pp_build_sheet(0u,d12,x12,0u-d11-im6)) return 0u;
pp_gf_fixed_u();
if(g_pp_vm!=x12||g_pp_vv!=vv) return 0u;
if(g_pp_gf.pv!=0xAE2BA674u) return 0u;
if(pp_gf_get(21u)!=0x00220001u||((g_pp_gf.rhs>>21u)&1u)!=1u) return 0u;
if(pp_gf_get(29u)!=0x22000100u||((g_pp_gf.rhs>>29u)&1u)!=0u) return 0u;
if(pp_gf_get(31u)!=0x80110000u||((g_pp_gf.rhs>>31u)&1u)!=1u) return 0u;
if(!pp_build_sheet(0u,d13,x13,0u-d12)) return 0u;
if(!pp_build_sheet(0u,d4,x13,0u-d12)) return 0u;
if(d12==d12_base) base_found=1u;
tw_ok++;
}
if(!base_found||tw_ok!=512u) return 0u;
g_pre_ring_ca=g_pre_sel.ring_ca;g_pre_ring_ce=g_pre_sel.ring_ce;g_pre_ring_apm=g_pre_sel.ring_apm;g_pre_w16_ref=g_pre_sel.w16_ref;g_pre_w15_l=g_pre_sel.w15_l;g_pre_w14_l=g_pre_sel.w14_l;g_pre_w4_ref=g_pre_sel.w4_ref;g_pre_w5_ref=g_pre_sel.w5_ref;g_pre_dw15=g_pre_sel.dw15;g_pre_dw14=g_pre_sel.dw14;g_pre_dw13=g_pre_sel.dw13;g_pre_dw12=g_pre_sel.dw12;g_pre_dw11=g_pre_sel.dw11;g_pre_dw10=g_pre_sel.dw10;g_pre_dw9=g_pre_sel.dw9;g_pre_dw4=g_pre_sel.dw4;g_pre_f13_vm0=g_pre_sel.f13_vm0;g_pre_f13_vv0=g_pre_sel.f13_vv0;g_pre_f13_vm1=g_pre_sel.f13_vm1;g_pre_f13_vv1=g_pre_sel.f13_vv1;g_pre_f13_vm2=g_pre_sel.f13_vm2;g_pre_f13_vv2=g_pre_sel.f13_vv2;g_pre_f12_vm=g_pre_sel.f12_vm;g_pre_f12_vv=g_pre_sel.f12_vv;
g_pre_core_xa=g_pre_sel.core_xa;g_pre_core_me4_2q=g_pre_sel.core_me4_2q;g_pre_core_ve4_2q=g_pre_sel.core_ve4_2q;g_pre_core_m_a19=g_pre_sel.core_m_a19;g_pre_core_a1_19=g_pre_sel.core_a1_19;g_pre_core_a2_19=g_pre_sel.core_a2_19;g_pre_core_m_e20=g_pre_sel.core_m_e20;g_pre_core_e1_20=g_pre_sel.core_e1_20;g_pre_core_e2_20=g_pre_sel.core_e2_20;g_pre_core_m_e19=g_pre_sel.core_m_e19;g_pre_core_e1_19=g_pre_sel.core_e1_19;g_pre_core_e2_19=g_pre_sel.core_e2_19;g_pre_core_de18=g_pre_sel.core_de18;g_pre_core_de18_xor=g_pre_sel.core_de18_xor;g_pre_cg25_mask_u0=g_pre_sel.cg25_mask_u0;g_pre_cg25_val_u0=g_pre_sel.cg25_val_u0;g_pre_cg25_mask_u2=g_pre_sel.cg25_mask_u2;g_pre_cg25_val_u2=g_pre_sel.cg25_val_u2;g_pre_cg25_mask_u4=g_pre_sel.cg25_mask_u4;
g_pre_k6_0=g_pre_sel.k6_0;g_pre_k6_1=g_pre_sel.k6_1;g_pre_k6_2=g_pre_sel.k6_2;g_pre_k6_3=g_pre_sel.k6_3;g_pre_k6_4=g_pre_sel.k6_4;g_pre_k6_5=g_pre_sel.k6_5;g_pre_img0=g_pre_sel.img0;g_pre_img1=g_pre_sel.img1;g_pre_img2=g_pre_sel.img2;g_pre_img3=g_pre_sel.img3;g_pre_img4=g_pre_sel.img4;g_pre_img5=g_pre_sel.img5;g_pre_img6=g_pre_sel.img6;g_pre_img7=g_pre_sel.img7;g_pre_u0_keep=~(g_pre_sel.core_xa|g_pre_sel.cg25_mask_u0);g_pre_u0_set=g_pre_sel.ring_apm|g_pre_sel.cg25_val_u0;g_pre_m_a19_inv=~g_pre_sel.core_m_a19;g_pre_u2_keep=~(g_pre_sel.core_m_e20|g_pre_sel.cg25_mask_u2);g_pre_m_e19_inv=~g_pre_sel.core_m_e19;g_pre_kw15l=SHA256_K40_15+g_pre_sel.w15_l;g_pre_kw15r=g_pre_kw15l+g_pre_sel.dw15;g_pre_kw14l=SHA256_K40_14+g_pre_sel.w14_l;g_pre_kw14r=g_pre_kw14l+g_pre_sel.dw14;
g_pre_kw13r_m1=(SHA256_K40_13+g_pre_sel.dw13)-1u;g_pre_rhs_c=g_pre_sel.dw4+g_pre_sel.dw12;
return 1u;
}
LOCAL_NOINLINE u32 sha256_k40_at(u32 r){
return ((r<=19u)?((r<=9u)?((r<=4u)?((r<=2u)?((r<=1u)?((r<=0u)?SHA256_K40_0:SHA256_K40_1):SHA256_K40_2):((r<=3u)?SHA256_K40_3:SHA256_K40_4)):((r<=7u)?((r<=6u)?((r<=5u)?SHA256_K40_5:SHA256_K40_6):SHA256_K40_7):((r<=8u)?SHA256_K40_8:SHA256_K40_9))):((r<=14u)?((r<=12u)?((r<=11u)?((r<=10u)?SHA256_K40_10:SHA256_K40_11):SHA256_K40_12):((r<=13u)?SHA256_K40_13:SHA256_K40_14)):((r<=17u)?((r<=16u)?((r<=15u)?SHA256_K40_15:SHA256_K40_16):SHA256_K40_17):((r<=18u)?SHA256_K40_18:SHA256_K40_19)))):((r<=29u)?((r<=24u)?((r<=22u)?((r<=21u)?((r<=20u)?SHA256_K40_20:SHA256_K40_21):SHA256_K40_22):((r<=23u)?SHA256_K40_23:SHA256_K40_24)):((r<=27u)?((r<=26u)?((r<=25u)?SHA256_K40_25:SHA256_K40_26):SHA256_K40_27):((r<=28u)?SHA256_K40_28:SHA256_K40_29))):((r<=34u)?((r<=32u)?((r<=31u)?((r<=30u)?SHA256_K40_30:SHA256_K40_31):SHA256_K40_32):((r<=33u)?SHA256_K40_33:SHA256_K40_34)):((r<=37u)?((r<=36u)?((r<=35u)?SHA256_K40_35:SHA256_K40_36):SHA256_K40_37):((r<=38u)?SHA256_K40_38:SHA256_K40_39)))));
}
LOCAL_NOINLINE state8_t compress40_reg(state8_t cv,blk16_t m){
u32 a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3];u32 e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];u32 w0=m.w[0],w1=m.w[1],w2=m.w[2],w3=m.w[3],w4=m.w[4],w5=m.w[5],w6=m.w[6],w7=m.w[7];u32 w8=m.w[8],w9=m.w[9],w10=m.w[10],w11=m.w[11],w12=m.w[12],w13=m.w[13],w14=m.w[14],w15=m.w[15];
for (u32 r=0u;r<40u;r++){
u32 wr=(r<16u)?w0:(s1(w14)+w9+s0(w1)+w0);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,wr,sha256_k40_at(r));w0=w1;w1=w2;w2=w3;w3=w4;w4=w5;w5=w6;w6=w7;w7=w8;w8=w9;w9=w10;w10=w11;w11=w12;w12=w13;w13=w14;w14=w15;w15=wr;
}
state8_t out;out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;
return out;
}
ALWAYS_INLINE void store_out_m0_u32(u32 off,u32 v){
g_r40_out_m0[off]=(u8)(v>>24u);g_r40_out_m0[off+1u]=(u8)(v>>16u);g_r40_out_m0[off+2u]=(u8)(v>>8u);g_r40_out_m0[off+3u]=(u8)(v);
}
ALWAYS_INLINE void store_out_m1_u32(u32 off,u32 v){
g_r40_out_m1[off]=(u8)(v>>24u);g_r40_out_m1[off+1u]=(u8)(v>>16u);g_r40_out_m1[off+2u]=(u8)(v>>8u);g_r40_out_m1[off+3u]=(u8)(v);
}
typedef struct {
u32 a1p,a1q,a2p,a2q;u32 e1p,e1q,e2p,e2q;u32 CA1,CA2,CE1,CE2;u32 rhs;
} lsbeq_t;
typedef struct {
u32 a1_mb,a1_mx,a2_mb,a2_mx;u32 e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;u64 cur;
} bw_stream_t;
ALWAYS_INLINE u64 bw_lsb_step_u(u32 E_lanes,u32 O_lanes,u16 A,u16 B,u16 C,u16 D,u16 br_m,
u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u16 p1=(u16)(A^B),g1=(u16)(A&B),p2=(u16)(C^D),g2=(u16)(C&D);u16 s0_=(u16)(p1^p2),c_ab=(u16)(p1&p2),gx=(u16)(g1^g2);u16 k1=(u16)(gx^c_ab),k2=(u16)((g1&g2)|(c_ab&gx));u16 p_odd=(u16)(s0_^br_m);u16 g_sub=(u16)(((u16)(~s0_))&br_m);u16 t1=(u16)(k1^g_sub);u16 t2=(u16)(k2^((u16)(~k1)&g_sub));u32 p_odd32=(u32)p_odd|((u32)p_odd<<16u);u32 t1_32=(u32)t1|((u32)t1<<16u),t2_32=(u32)t2|((u32)t2<<16u);u32 is_O=O_lanes&p_odd32;u32 act=(E_lanes&~p_odd32)|is_O;u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);u32 an2=act&~u2,ay2=act&u2;u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;u32 nxt_lo=m00|(m11>>16u)|(m01<<16u);u32 nxt_hi=m10|(m01>>16u)|(m11<<16u);u64 nxt=(u64)nxt_lo|((u64)nxt_hi<<32u);
if(u==0u){
nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);
} else {
nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;
}
return nxt;
}
ALWAYS_INLINE u64 bw_lsb_rev_step_u(u64 v_nxt,u16 A,u16 B,u16 C,u16 D,u16 br_m,
u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u64 v=v_nxt;
if(u==0u){
{ u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1u));}
{ u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2u));}
{ u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4u));}
{ u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8u));}
} else {
{ u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1u)):v;}
{ u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2u)):v;}
{ u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4u)):v;}
{ u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8u)):v;}
}
u16 p1=(u16)(A^B),g1=(u16)(A&B),p2=(u16)(C^D),g2=(u16)(C&D);u16 s0_=(u16)(p1^p2),c_ab=(u16)(p1&p2),gx=(u16)(g1^g2);u16 k1=(u16)(gx^c_ab),k2=(u16)((g1&g2)|(c_ab&gx));u16 p_odd=(u16)(s0_^br_m),g_sub=(u16)(((u16)(~s0_))&br_m);u16 t1=(u16)(k1^g_sub),t2=(u16)(k2^((u16)(~k1)&g_sub));u16 v0=(u16)(v&0xFFFFULL),v1=(u16)((v>>16u)&0xFFFFULL);u16 v2=(u16)((v>>32u)&0xFFFFULL),v3=(u16)((v>>48u)&0xFFFFULL);u16 m00=(u16)(~t2&~t1),m01=(u16)(~t2&t1);u16 m10=(u16)( t2&~t1),m11=(u16)( t2&t1);u16 c0=(u16)((u16)(~p_odd)&(u16)((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11)));u16 mid=(u16)((v1&m00)|(v2&m01)|(v3&m10)|(v0&m11));u16 c2=(u16)((u16)(~p_odd)&mid);u16 c1=(u16)( p_odd&mid);u16 c3=(u16)( p_odd&(u16)((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11)));
return (u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);
}
ALWAYS_INLINE u32 pack_bw_flags(u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,
u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,
u32 ca1,u32 ca2,u32 ce1,u32 ce2,u32 rhs,
u32 vfix,u32 vval){
return ((ca1&1u)<<0u)|((ca2&1u)<<1u)|((ce1&1u)<<2u)|((ce2&1u)<<3u)
| ((rhs&1u)<<4u)|((a1_mb&1u)<<5u)| ((a1_mx&1u)<<6u)| ((a2_mb&1u)<<7u)
| ((a2_mx&1u)<<8u)| ((e1_cb&1u)<<9u)| ((e1_ce&1u)<<10u)| ((e2_cb&1u)<<11u)
| ((e2_ce&1u)<<12u)| ((vfix&1u)<<13u)| ((vval&1u)<<14u);
}
LOCAL_NOINLINE u64 bw_ext_fwd1(u64 cur,u32 f){
u32 ba1_=(f>>0u)&1u,ba2_=(f>>1u)&1u,be1_=(f>>2u)&1u,be2_=(f>>3u)&1u,br_=(f>>4u)&1u;u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);u16 br_m=br_?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((f>>6u)&1u)?(u16)0xFFFFu:(u16)0u,A0=((f>>5u)&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1_?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((f>>12u)&1u)?(u16)0xFFFFu:(u16)0u,B0=((f>>11u)&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2_?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((f>>8u)&1u)?(u16)0xFFFFu:(u16)0u,C0=(u16)(~(((f>>7u)&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2_?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=((f>>10u)&1u)?(u16)0xFFFFu:(u16)0u,D0=(u16)(~(((f>>9u)&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1_?(u16)0x3333u:(u16)0xCCCCu))));
u32 vf=(f>>13u)&1u,vv=(f>>14u)&1u;u64 n0=(!vf||vv==0u)?bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u):0ULL;u64 n1=(!vf||vv!=0u)?bw_lsb_step_u(E_lanes,O_lanes,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1_,ba2_,be1_,be2_,1u):0ULL;
return n0|n1;
}
LOCAL_NOINLINE u64 bw_ext_rev1(u64 vnext,u32 f){
u32 ba1_=(f>>0u)&1u,ba2_=(f>>1u)&1u,be1_=(f>>2u)&1u,be2_=(f>>3u)&1u,br_=(f>>4u)&1u;u16 br_m=br_?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((f>>6u)&1u)?(u16)0xFFFFu:(u16)0u,A0=((f>>5u)&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1_?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((f>>12u)&1u)?(u16)0xFFFFu:(u16)0u,B0=((f>>11u)&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2_?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((f>>8u)&1u)?(u16)0xFFFFu:(u16)0u,C0=(u16)(~(((f>>7u)&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2_?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=((f>>10u)&1u)?(u16)0xFFFFu:(u16)0u,D0=(u16)(~(((f>>9u)&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1_?(u16)0x3333u:(u16)0xCCCCu))));u32 vf=(f>>13u)&1u,vv=(f>>14u)&1u;u64 r0=(!vf||vv==0u)?bw_lsb_rev_step_u(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u):0ULL;
u64 r1=(!vf||vv!=0u)?bw_lsb_rev_step_u(vnext,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1_,ba2_,be1_,be2_,1u):0ULL;
return r0|r1;
}
ALWAYS_INLINE u32 bit_u32_const(u32 x,u32 idx){
x=((idx>>4u)&1u)?(x>>16u):x;x=((idx>>3u)&1u)?(x>>8u):x;x=((idx>>2u)&1u)?(x>>4u):x;x=((idx>>1u)&1u)?(x>>2u):x;x=(idx&1u)?(x>>1u):x;
return x&1u;
}
ALWAYS_INLINE u32 eq13_step_u(u32 st6,u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,
u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 br,u32 ubit){
u32 c0=(st6>>2u)&1u,c1=(st6>>3u)&1u,c2=(st6>>4u)&1u,c3=(st6>>5u)&1u;u32 sa1=ba1+ubit+c0,sa2=ba2+ubit+c1;u32 se1=be1+ubit+c2,se2=be2+ubit+c3;u32 sm=(6u+(st6&3u)+(a1_mb^(a1_mx&(sa1&1u)))+(e2_cb^(e2_ce&(se2&1u))))
- ((a2_mb^(a2_mx&(sa2&1u)))+(e1_cb^(e1_ce&(se1&1u)))+br);
if(sm&1u) return 0x80u;
return (((sm>>1u)-2u)&3u)|((sa1&2u)<<1u)|((sa2&2u)<<2u)|((se1&2u)<<3u)|((se2&2u)<<4u);
}
ALWAYS_INLINE bw_stream_t bw_step1(bw_stream_t st,u8 vfix,u8 vval){
u32 E_lanes=(u32)(st.cur&0xFFFFULL)|(u32)((st.cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((st.cur>>16u)&0xFFFFULL)|(u32)((st.cur>>32u)&0xFFFF0000ULL);u8 ba1=(u8)((u8)st.ca1&1u),ba2=(u8)((u8)st.ca2&1u),be1=(u8)((u8)st.ce1&1u),be2=(u8)((u8)st.ce2&1u),br=(u8)((u8)st.rhs&1u);u16 br_m=br?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((u8)((u8)st.a1_mx&1u))?(u16)0xFFFFu:(u16)0u;u16 A0=((u8)((u8)st.a1_mb&1u))?(u16)0xFFFFu:(u16)(a1_mx&(ba1?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((u8)((u8)st.e2_ce&1u))?(u16)0xFFFFu:(u16)0u;u16 B0=((u8)((u8)st.e2_cb&1u))?(u16)0xFFFFu:(u16)(e2_ce&(be2?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((u8)((u8)st.a2_mx&1u))?(u16)0xFFFFu:(u16)0u;u16 C0=(u16)(~(((u8)((u8)st.a2_mb&1u))?(u16)0xFFFFu:(u16)(a2_mx&(ba2?(u16)0x0F0Fu:(u16)0xF0F0u))));
u16 e1_ce=((u8)((u8)st.e1_ce&1u))?(u16)0xFFFFu:(u16)0u;u16 D0=(u16)(~(((u8)((u8)st.e1_cb&1u))?(u16)0xFFFFu:(u16)(e1_ce&(be1?(u16)0x3333u:(u16)0xCCCCu))));u64 n0=(!vfix||vval==0u)?bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,(u32)ba1,(u32)ba2,(u32)be1,(u32)be2,0u):0ULL;u64 n1=(!vfix||vval!=0u)?bw_lsb_step_u(E_lanes,O_lanes,(u16)(A0^a1_mx),(u16)(B0^e2_ce),
(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,(u32)ba1,(u32)ba2,(u32)be1,(u32)be2,1u):0ULL;st.cur=n0|n1;st.a1_mb >>= 1u;st.a1_mx >>= 1u;st.a2_mb >>= 1u;st.a2_mx >>= 1u;st.e1_cb >>= 1u;st.e1_ce >>= 1u;st.e2_cb >>= 1u;st.e2_ce >>= 1u;st.ca1 >>= 1u;st.ca2 >>= 1u;st.ce1 >>= 1u;st.ce2 >>= 1u;st.rhs >>= 1u;
return st;
}
ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq){
bw_stream_t st;st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;st.cur=1ULL<<32u;
return st;
}
#define SH_EQ12(X) ((sh_id==0u)?(X):((sh_id==1u)?((X)>>8u):((sh_id==2u)?((X)>>16u):((sh_id==3u)?((X)>>24u):((X)>>28u)))))
LOCAL_NOINLINE u32 eq12_run_chunk(u32 st,u32 sh_id,u32 uword,u32 nbits){
u32 a1m=SH_EQ12(g_eq12_w.a1_mb),a1x=SH_EQ12(g_eq12_w.a1_mx),a2m=SH_EQ12(g_eq12_w.a2_mb),a2x=SH_EQ12(g_eq12_w.a2_mx);u32 e1b=SH_EQ12(g_eq12_w.e1_cb),e1e=SH_EQ12(g_eq12_w.e1_ce),e2b=SH_EQ12(g_eq12_w.e2_cb),e2e=SH_EQ12(g_eq12_w.e2_ce);u32 c1=SH_EQ12(g_eq12_w.ca1),c2=SH_EQ12(g_eq12_w.ca2),ce1=SH_EQ12(g_eq12_w.ce1),ce2=SH_EQ12(g_eq12_w.ce2),rw=SH_EQ12(g_eq12_w.rhs);
for (u32 k=0u;k<nbits;k++){
st=eq13_step_u(st,a1m&1u,a1x&1u,a2m&1u,a2x&1u,e1b&1u,e1e&1u,e2b&1u,e2e&1u,
c1&1u,c2&1u,ce1&1u,ce2&1u,rw&1u,uword&1u);
if(st&0x80u) break;
a1m>>=1u;a1x>>=1u;a2m>>=1u;a2x>>=1u;e1b>>=1u;e1e>>=1u;e2b>>=1u;e2e>>=1u;c1>>=1u;c2>>=1u;ce1>>=1u;ce2>>=1u;rw>>=1u;uword>>=1u;
}
return st;
}
#undef SH_EQ12

/* Parity-forced single-bit eq13 step (eliminates 2x branch at free t_k positions!) */
ALWAYS_INLINE u32 eq13_step_force_rcb(u32 st6,u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,
u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ba1,u32 ba2,u32 be1,u32 be2,
u32 brhs_b,u32 c_rhs,u32 ubit,u32 *out_rcb,u32 *out_ncr){
u32 c0=(st6>>2u)&1u,c1=(st6>>3u)&1u,c2=(st6>>4u)&1u,c3=(st6>>5u)&1u;
u32 sa1=ba1+ubit+c0,sa2=ba2+ubit+c1,se1=be1+ubit+c2,se2=be2+ubit+c3;
u32 lhs=6u+(st6&3u)+(a1_mb^(a1_mx&(sa1&1u)))+(e2_cb^(e2_ce&(se2&1u)))
- ((a2_mb^(a2_mx&(sa2&1u)))+(e1_cb^(e1_ce&(se1&1u))));
u32 rbit=lhs&1u,rcb=rbit^brhs_b^c_rhs;
*out_rcb=rcb;*out_ncr=(brhs_b+rcb+c_rhs)>>1u;
return ((((lhs-rbit)>>1u)-2u)&3u)|((sa1&2u)<<1u)|((sa2&2u)<<2u)|((se1&2u)<<3u)|((se2&2u)<<4u);
}
LOCAL_NOINLINE u32 extract_f12_bitslice(lsbeq_t eq_not,u32 f12_vv,u32 use_eq12_cap){
u32 a1_mb=eq_not.a1p&eq_not.a1q,a1_mx=eq_not.a1p^eq_not.a1q;u32 a2_mb=eq_not.a2p&eq_not.a2q,a2_mx=eq_not.a2p^eq_not.a2q;u32 e1_cb=eq_not.e1p&eq_not.e1q,e1_ce=~eq_not.e1p;u32 e2_cb=eq_not.e2p&eq_not.e2q,e2_ce=~eq_not.e2p;u32 ca1=eq_not.CA1,ca2=eq_not.CA2,ce1=eq_not.CE1,ce2=eq_not.CE2,rhs=eq_not.rhs;u32 a1m=a1_mb,a1x=a1_mx,a2m=a2_mb,a2x=a2_mx,e1b=e1_cb,e1e=e1_ce,e2b=e2_cb,e2e=e2_ce;u32 c1w=ca1,c2w=ca2,ce1w=ce1,ce2w=ce2,rw=rhs,vm=g_pre_f12_vm,vv=f12_vv;u64 cur=1ULL<<32u;
for (u32 b=0u;b<32u;b++){
cur=bw_ext_fwd1(cur,pack_bw_flags(a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,c1w,c2w,ce1w,ce2w,rw,vm,vv));
if(!cur) return 0u;
a1m=ror1(a1m);a1x=ror1(a1x);a2m=ror1(a2m);a2x=ror1(a2x);e1b=ror1(e1b);e1e=ror1(e1e);e2b=ror1(e2b);e2e=ror1(e2e);c1w=ror1(c1w);c2w=ror1(c2w);ce1w=ror1(ce1w);ce2w=ror1(ce2w);rw=ror1(rw);vm=ror1(vm);vv=ror1(vv);
}
u64 lim_e12=use_eq12_cap?P1_SUP_EQ12:P2_SUP_RECON_E12;
if(g_sup_eq12>=lim_e12) return 0u;
g_sup_eq12++;g_eq12_w.a1_mb=a1_mb;g_eq12_w.a1_mx=a1_mx;g_eq12_w.a2_mb=a2_mb;g_eq12_w.a2_mx=a2_mx;g_eq12_w.e1_cb=e1_cb;g_eq12_w.e1_ce=e1_ce;g_eq12_w.e2_cb=e2_cb;g_eq12_w.e2_ce=e2_ce;g_eq12_w.ca1=ca1;g_eq12_w.ca2=ca2;g_eq12_w.ce1=ce1;g_eq12_w.ce2=ce2;g_eq12_w.rhs=rhs;u32 cnt=0u;
/* Twin-parameterized F_12 affine parameterization (vm=0x0e0ba674, fixed=f12_vv, u21=u17^u0, u29=u25^u8^1, u31=u20^u16)! */
u32 fb0=f12_vv&0x74u,fb1=(f12_vv>>8u)&0xA6u,fb2=(f12_vv>>16u)&0x0Bu,fb3=(f12_vv>>24u)&0x0Eu;
u32 u16_f=(f12_vv>>16u)&1u,u17_f=(f12_vv>>17u)&1u,u25_f=(f12_vv>>25u)&1u;
for (u32 m0=0u;m0<16u&&cnt<P1_CAP_I12;m0++){
u32 ub0=fb0|(m0&3u)|((m0&4u)<<1u)|((m0&8u)<<4u);u32 s8=eq12_run_chunk(2u,0u,ub0,8u);if(s8&0x80u) continue;
u32 u21_f=u17_f^(m0&1u);
for (u32 m1=0u;m1<16u&&cnt<P1_CAP_I12;m1++){
u32 ub1=fb1|(m1&1u)|((m1&6u)<<2u)|((m1&8u)<<3u);u32 s16=eq12_run_chunk(s8,1u,ub1,8u);if(s16&0x80u) continue;
u32 u29_f=u25_f^(m1&1u)^1u;
for (u32 m2=0u;m2<16u&&cnt<P1_CAP_I12;m2++){
u32 ub2=fb2|((m2&1u)<<2u)|((m2&2u)<<3u)|(u21_f<<5u)|((m2&12u)<<4u);u32 s24=eq12_run_chunk(s16,2u,ub2,8u);if(s24&0x80u) continue;
u32 u31_f=u16_f^((m2>>1u)&1u);
for (u32 m3=0u;m3<2u&&cnt<P1_CAP_I12;m3++){
u32 ub3=fb3|m3;u32 s28=eq12_run_chunk(s24,3u,ub3,4u);if(s28&0x80u) continue;
for (u32 m4=0u;m4<4u&&cnt<P1_CAP_I12;m4++){
u32 ub4=(m4&1u)|(u29_f<<1u)|((m4&2u)<<1u)|(u31_f<<3u);u32 s32=eq12_run_chunk(s28,4u,ub4,4u);if(s32&0x80u) continue;u32 uval=ub0|(ub1<<8u)|(ub2<<16u)|(ub3<<24u)|(ub4<<28u);wr_r11_10(128u+cnt,~uval);cnt++;
}
}
}
}
}
return cnt;
}
LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq){
bw_stream_t st=bw_stream_init(eq);
for (u32 b=0u;b<32u;b++) st=bw_step1(st,0u,0u);
return (st.cur!=0ULL)?1u:0u;
}
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,u32 base_off,u32 out_cap,u32 d_max,u32 max_iters){
u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32u;
for (u32 b=0u;b<32u;b++){
g_ext_reach[b]=cur;cur=bw_ext_fwd1(cur,pack_bw_flags(a1_mb_w,a1_mx_w,a2_mb_w,a2_mx_w,e1_cb_w,e1_ce_w,
e2_cb_w,e2_ce_w,ca1_w,ca2_w,ce1_w,ce2_w,rhs_w,0u,0u));
if(!cur) return 0u;
a1_mb_w=ror1(a1_mb_w);a1_mx_w=ror1(a1_mx_w);a2_mb_w=ror1(a2_mb_w);a2_mx_w=ror1(a2_mx_w);e1_cb_w=ror1(e1_cb_w);e1_ce_w=ror1(e1_ce_w);e2_cb_w=ror1(e2_cb_w);e2_ce_w=ror1(e2_ce_w);ca1_w=ror1(ca1_w);ca2_w=ror1(ca2_w);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);
}
u64 vnext=cur;
for (u32 step=0u;step<32u;step++){
u32 b=31u-step;g_ext_valid[b]=vnext;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);u64 rev=bw_ext_rev1(vnext,pack_bw_flags(a1_mb_w,a1_mx_w,a2_mb_w,a2_mx_w,e1_cb_w,e1_ce_w,
e2_cb_w,e2_ce_w,ca1_w,ca2_w,ce1_w,ce2_w,rhs_w,0u,0u));vnext=g_ext_reach[b]&rev;
}
if((vnext&(1ULL<<32u))==0ULL) return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;g_ext_stk_su[0]=2u;
for (u32 iter=0u;iter<max_iters&&sp<=32u;iter++){
if(sp==32u){
if(vis>=d_max){ high_deg=1u;break;}
vis++;u32 w=0u-acc;u32 ok=0u;
if(fmode==11u){
ok=(((ds0_add(w,g_pre_dw11)+g_pre_dw10)&P1_FIBER_MASK)==0u)?1u:0u;
} else if(fmode==10u){
ok=(((ds0_add(w,g_pre_dw10)+g_pre_dw9-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;
}
if(ok&&cnt<out_cap){ wr_r11_10((base_off+cnt)&255u,w);cnt++;}
sp--;acc <<= 1u;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);continue;
}
u32 packed=(u32)g_ext_stk_su[sp];u32 u=packed>>6u;
if(u>=2u){
sp--;
if(sp<=32u){
acc <<= 1u;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);
}
continue;
}
u32 s=packed&63u;g_ext_stk_su[sp]=(u8)(((u+1u)<<6u)|s);u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;u32 sa1=(ca1_w&1u)+u+c_a1,sa2=(ca2_w&1u)+u+c_a2;u32 se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)
+ ((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))
+ ((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))
- ((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))
- ((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))
- (rhs_w&1u);
if((sum_u&1u)==0u){
u32 nceq=((sum_u>>1u)-2u)&3u;u32 lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u);u32 sw=(nceq<<4u)|lane;
if(bit_u64_const(g_ext_valid[sp],sw)){
sp++;
if(sp<32u) g_ext_stk_su[sp]=(u8)((lane<<2u)|nceq);
acc=(acc>>1u)|(u<<31u);a1_mb_w=ror1(a1_mb_w);a1_mx_w=ror1(a1_mx_w);a2_mb_w=ror1(a2_mb_w);a2_mx_w=ror1(a2_mx_w);e1_cb_w=ror1(e1_cb_w);e1_ce_w=ror1(e1_ce_w);e2_cb_w=ror1(e2_cb_w);e2_ce_w=ror1(e2_ce_w);ca1_w=ror1(ca1_w);ca2_w=ror1(ca2_w);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);
}
}
}
if(high_deg||sp<=32u) return 0u;
return cnt;
}
ALWAYS_INLINE u32 s3_nib_fwd(u32 src4,u32 delta){
u32 odd=delta&1u;u32 s2=odd?(src4>>1u):src4;u32 out=(s2&1u)|((s2>>1u)&2u);u32 q0=(((delta+odd)>>1u)-2u)&3u;out=(q0&1u)?(out<<1u):out;out=(q0&2u)?(out<<2u):out;
return out;
}
ALWAYS_INLINE u32 s3_nib_bwd(u32 dst4,u32 delta){
u32 odd=delta&1u;u32 q0=(((delta+odd)>>1u)-2u)&3u;u32 t=(q0&1u)?(dst4>>1u):dst4;t=(q0&2u)?(t>>2u):t;u32 p4=(t&1u)|((t&2u)<<1u);
return odd?(p4<<1u):p4;
}
LOCAL_NOINLINE u32 s3_step_fwd(u32 cur,u32 p){
u32 dch_u=p&15u,s0L_b=(p>>4u)&1u,s0R_b=(p>>5u)&1u,dw_hi_b=(p>>6u)&1u;u32 lo4=cur&0xFu,hi4=(cur>>4u)&0xFu;u32 d_00=dch_u+s0L_b-(s0R_b^dw_hi_b);u32 d_01=dch_u+(s0L_b^1u)-(s0R_b^(dw_hi_b^1u));u32 d_10=dch_u+s0L_b-(s0R_b^(dw_hi_b^1u));u32 d_11=dch_u+(s0L_b^1u)-(s0R_b^dw_hi_b);u32 o00=s3_nib_fwd(lo4,d_00),o01=s3_nib_fwd(lo4,d_01);u32 o10=s3_nib_fwd(hi4,d_10),o11=s3_nib_fwd(hi4,d_11);u32 n_lo=o00|(dw_hi_b?0u:(o01|o10));u32 n_hi=o11|(dw_hi_b?(o01|o10):0u);
return n_lo|(n_hi<<4u);
}
LOCAL_NOINLINE u32 s3_step_bwd(u32 vnxt,u32 p){
u32 dch_u=p&15u,s0L_b=(p>>4u)&1u,s0R_b=(p>>5u)&1u,dw_hi_b=(p>>6u)&1u;u32 n_lo=vnxt&0xFu,n_hi=(vnxt>>4u)&0xFu;u32 d_00=dch_u+s0L_b-(s0R_b^dw_hi_b);u32 d_01=dch_u+(s0L_b^1u)-(s0R_b^(dw_hi_b^1u));u32 d_10=dch_u+s0L_b-(s0R_b^(dw_hi_b^1u));u32 d_11=dch_u+(s0L_b^1u)-(s0R_b^dw_hi_b);u32 t_mid=dw_hi_b?n_hi:n_lo;u32 p_lo=s3_nib_bwd(n_lo,d_00)|s3_nib_bwd(t_mid,d_01);u32 p_hi=s3_nib_bwd(t_mid,d_10)|s3_nib_bwd(n_hi,d_11);
return p_lo|(p_hi<<4u);
}
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,
u32 base_off,u32 out_cap){
u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa;u32 dW_lo18=dW&0x3FFFFu;u32 dw_hi_0=dW>>18u,k_lo_0=K_tgt;u32 n_found=0u,tot_it=0u,tot_leaves=0u;
for (u32 lo=0u;lo<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES;lo++){
u32 r_sum=lo+dW_lo18,r_lo18=r_sum&0x3FFFFu,cw18=r_sum>>18u;u32 chR=cR^(mR&(CER-r_lo18)),chL=cL^(mL&(CEL-lo));u32 s0L=(lo>>7u)^(lo>>3u),s0R=(r_lo18>>7u)^(r_lo18>>3u);u32 init_s=(cw18<<2u)|2u;u32 dp_cur=cw18?0x40u:0x04u;u64 dp_lo=0ULL;u32 dp_hi=0u;u32 dw_w=dw_hi_0,kl_w=k_lo_0,cr_w=chR,cl_w=chL,sl_w=s0L,sr_w=s0R;
for (u32 b=0u;b<11u;b++){
dp_hi=(dp_hi<<8u)|(u32)(dp_lo>>56u);dp_lo=(dp_lo<<8u)|(u64)dp_cur;u32 db=6u+(cr_w&1u)-(cl_w&1u)-(kl_w&1u);dp_cur=s3_step_fwd(dp_cur,db|((sl_w&1u)<<4u)|((sr_w&1u)<<5u)|((dw_w&1u)<<6u));dw_w=ror1(dw_w);kl_w=ror1(kl_w);cr_w=ror1(cr_w);cl_w=ror1(cl_w);sl_w=ror1(sl_w);sr_w=ror1(sr_w);
}
if(!dp_cur) continue;
u32 v_cur=dp_cur;u64 v_lo=0ULL;u32 v_hi=0u;
for (u32 step=0u;step<11u;step++){
v_hi=(v_hi<<8u)|(u32)(v_lo>>56u);v_lo=(v_lo<<8u)|(u64)v_cur;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);u32 dp_b=(u32)(dp_lo&0xFFULL);dp_lo=(dp_lo>>8u)|((u64)(dp_hi&0xFFu)<<56u);dp_hi >>= 8u;u32 db=6u+(cr_w&1u)-(cl_w&1u)-(kl_w&1u);v_cur=dp_b&s3_step_bwd(v_cur,db|((sl_w&1u)<<4u)|((sr_w&1u)<<5u)|((dw_w&1u)<<6u));
}
if(!v_cur) continue;
u64 stk_su=(u64)init_s;u32 sp=0u,hi_acc=0u;
for (;tot_it<P1_S3_TOT_ITERS&&sp<=11u&&tot_leaves<P1_S3_TOT_LEAVES;tot_it++){
if(sp==11u){
tot_leaves++;u32 base=lo|((hi_acc>>21u)<<18u);
for (u32 hi3=0u;hi3<8u;hi3++){
u32 w=base|(hi3<<29u);u32 r=w+dW;u32 lhs=(cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r);
if(lhs==K_tgt){
if(n_found<out_cap){ wr_s3((base_off+n_found)&127u,w);n_found++;}
}
}
sp--;stk_su >>= 5u;hi_acc <<= 1u;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);continue;
}
u32 top=(u32)(stk_su&31ULL);u32 wb=top>>3u;
if(wb>=2u){
sp--;stk_su >>= 5u;
if(sp<=11u){
hi_acc <<= 1u;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);
}
continue;
}
u32 s=top&7u;stk_su+=8ULL;u32 cw=(s>>2u)&1u;u32 sr=wb+(dw_w&1u)+cw;u32 rb=sr&1u,ncw=sr>>1u;u32 sum_u=6u+(s&3u)+(cr_w&1u)-(cl_w&1u)-(kl_w&1u)
+ ((sl_w&1u)^wb)-((sr_w&1u)^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);u32 ok_v=(sp<8u)?bit_u64_const(v_lo,(sp<<3u)|ns)
: bit_u64_const((u64)v_hi,((sp-8u)<<3u)|ns);
if(ok_v){
sp++;stk_su=(stk_su<<5u)|(u64)ns;hi_acc=(hi_acc>>1u)|(wb<<31u);dw_w=ror1(dw_w);kl_w=ror1(kl_w);cr_w=ror1(cr_w);cl_w=ror1(cl_w);sl_w=ror1(sl_w);sr_w=ror1(sr_w);
}
}
}
}
return n_found;
}
ALWAYS_INLINE u32 pack_f6_flags(u32 be1,u32 be2,u32 br,u32 c1b,u32 c1e,u32 c2b,u32 c2e,u32 rm){
return (be1&1u)|((be2&1u)<<1u)|((br&1u)<<2u)|((c1b&1u)<<3u)
| ((c1e&1u)<<4u)|((c2b&1u)<<5u)|((c2e&1u)<<6u)|((rm&1u)<<7u);
}
LOCAL_NOINLINE u32 f6_step_fwd(u32 cur,u32 f){
u32 be1=f&1u,be2=(f>>1u)&1u,br=(f>>2u)&1u,c1b=(f>>3u)&1u;u32 c1e=(f>>4u)&1u,c2b=(f>>5u)&1u,c2e=(f>>6u)&1u,rm=(f>>7u)&1u;u32 nx=0u;u32 n0=cur&0xFu,n1=(cur>>4u)&0xFu,n2=(cur>>8u)&0xFu,n3=(cur>>12u)&0xFu;
#define F6_TR(src, ce1, ce2, u) do { \
u32 se1=be1+(u)+(ce1),se2=be2+(u)+(ce2);\
u32 out4;\
if(rm){ \
u32 del=6u+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br;\
out4=s3_nib_fwd((src),del);\
} else { \
out4=((src)!=0u)?4u:0u;\
} \
u32 o16=(se2>>1u)?(out4<<4u):out4;\
o16=(se1>>1u)?(o16<<8u):o16;\
nx|=o16;\
} while(0)
F6_TR(n0,0u,0u,0u);F6_TR(n0,0u,0u,1u);F6_TR(n1,0u,1u,0u);F6_TR(n1,0u,1u,1u);F6_TR(n2,1u,0u,0u);F6_TR(n2,1u,0u,1u);F6_TR(n3,1u,1u,0u);F6_TR(n3,1u,1u,1u);
#undef F6_TR
return nx;
}
ALWAYS_INLINE u32 f6_step_bwd(u32 vnxt,u32 be1,u32 be2,u32 br,u32 c1b,u32 c1e,u32 c2b,u32 c2e,u32 rm){
u32 p0=0u,p1=0u,p2=0u,p3=0u;u32 t0=vnxt&0xFu,t1=(vnxt>>4u)&0xFu,t2=(vnxt>>8u)&0xFu,t3=(vnxt>>12u)&0xFu;
#define F6_BK(outv, ce1, ce2, u) do { \
u32 se1=be1+(u)+(ce1),se2=be2+(u)+(ce2);\
u32 nce1=se1>>1u,nce2=se2>>1u;\
u32 dst=nce1?(nce2?t3:t2):(nce2?t1:t0);\
u32 p4;\
if(rm){ \
u32 del=6u+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br;\
p4=s3_nib_bwd(dst,del);\
} else { \
p4=((dst&4u)!=0u)?0xFu:0u;\
} \
(outv)|=p4;\
} while(0)
F6_BK(p0,0u,0u,0u);F6_BK(p0,0u,0u,1u);F6_BK(p1,0u,1u,0u);F6_BK(p1,0u,1u,1u);F6_BK(p2,1u,0u,0u);F6_BK(p2,1u,0u,1u);F6_BK(p3,1u,1u,0u);F6_BK(p3,1u,1u,1u);
#undef F6_BK
return p0|(p1<<4u)|(p2<<8u)|(p3<<12u);
}
LOCAL_NOINLINE u32 cheq2_exists(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK;u32 ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4;u32 cur=4u;
for (u32 b=0u;b<32u;b++){
cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));
if(!cur) return 0u;
ce1_w >>= 1u;ce2_w >>= 1u;rhs_w >>= 1u;msk_w >>= 1u;ec1 >>= 1u;ee1 >>= 1u;ec2 >>= 1u;ee2 >>= 1u;
}
return 1u;
}
LOCAL_NOINLINE root1_t solve_cheq2_f6(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs,u32 dW6){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK;u32 ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4;u32 cur=4u;root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;
for (u32 b=0u;b<32u;b++){
g_ext_reach[b]=(u64)cur;cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));
if(!cur) return res;
ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);
}
u32 vnext=cur;
for (u32 step=0u;step<32u;step++){
u32 b=31u-step;g_f6_vnext[b]=vnext;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);vnext=(u32)g_ext_reach[b]&f6_step_bwd(vnext,ce1_w&1u,ce2_w&1u,rhs_w&1u,
ec1&1u,ee1&1u,ec2&1u,ee2&1u,msk_w&1u);
}
if((vnext&4u)==0u) return res;
u32 sp=0u,acc=0u,vis=0u;g_f6_stk_su[0]=2u;
for (u32 iter=0u;iter<P1_W6_DFS_ITERS&&sp<=32u&&vis<P1_W6_DFS_CAP;iter++){
if(sp==32u){
vis++;u32 w6=0u-acc;
if(((ds0_add(w6,dW6)+g_pre_dw14)&P1_FIBER_MASK)==0u){
res.ok=1u;res.w=w6;return res;
}
sp--;acc <<= 1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);continue;
}
u32 packed=(u32)g_f6_stk_su[sp];u32 u=packed>>4u;
if(u>=2u){
sp--;
if(sp<=32u){
acc <<= 1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);
}
continue;
}
u32 s=packed&15u;g_f6_stk_su[sp]=(u8)(((u+1u)<<4u)|s);u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;u32 se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)+((ec2&1u)^((ee2&1u)&(se2&1u)))
- ((ec1&1u)^((ee1&1u)&(se1&1u)))-(rhs_w&1u);u32 rm=msk_w&1u;
if(!rm||(sum_u&1u)==0u){
u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(rm?(((sum_u>>1u)-2u)&3u):2u);
if(bit_u16_const(g_f6_vnext[sp],ns)){
sp++;
if(sp<32u) g_f6_stk_su[sp]=(u8)ns;
acc=(acc>>1u)|(u<<31u);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);
}
}
}
if(sp<=32u) res.cap_hit=1u;
return res;
}

LOCAL_NOINLINE ver_res_t verify_phase1_core(u32 d12_twin){
ver_res_t vr;vr.ok=0u;vr.A0=0u;vr.B0=0u;state8_t stL=g_recon_tmp.s4,stR=g_recon_tmp.s4;
u32 ql0=g_recon_tmp.wl.w[4],ql1=g_recon_tmp.wl.w[5],ql2=g_recon_tmp.wl.w[6],ql3=g_recon_tmp.wl.w[7],ql4=g_recon_tmp.wl.w[8],ql5=g_recon_tmp.wl.w[9];
u32 ql6=g_recon_tmp.wl.w[10],ql7=g_recon_tmp.wl.w[11],ql8=g_recon_tmp.wl.w[12],ql9=g_recon_tmp.wl.w[13],ql10=g_recon_tmp.wl.w[14],ql11=g_recon_tmp.wl.w[15];
u32 qr0=g_recon_tmp.wr.w[4],qr1=g_recon_tmp.wr.w[5],qr2=g_recon_tmp.wr.w[6],qr3=g_recon_tmp.wr.w[7],qr4=g_recon_tmp.wr.w[8],qr5=g_recon_tmp.wr.w[9];
u32 qr6=g_recon_tmp.wr.w[10],qr7=g_recon_tmp.wr.w[11],qr8=g_recon_tmp.wr.w[12],qr9=g_recon_tmp.wr.w[13],qr10=g_recon_tmp.wr.w[14],qr11=g_recon_tmp.wr.w[15];
for (u32 r=4u;r<16u;r++){
u32 kr=sha256_k40_at(r);stL=sha256_round_val(stL,ql0,kr);stR=sha256_round_val(stR,qr0,kr);
ql0=ql1;ql1=ql2;ql2=ql3;ql3=ql4;ql4=ql5;ql5=ql6;ql6=ql7;ql7=ql8;ql8=ql9;ql9=ql10;ql10=ql11;
qr0=qr1;qr1=qr2;qr2=qr3;qr3=qr4;qr4=qr5;qr5=qr6;qr6=qr7;qr7=qr8;qr8=qr9;qr9=qr10;qr10=qr11;
}
stL=sha256_round_val(stL,g_pre_w16_ref,SHA256_K40_16);stR=sha256_round_val(stR,g_pre_w16_ref+B31_DK,SHA256_K40_16);
u32 bad=0u;bad|=(stL.w[0]^stR.w[0])|(stL.w[1]^stR.w[1])|(stL.w[4]^stR.w[4]);
bad|=((stL.w[0]&g_pre_core_xa)^g_pre_ring_apm)|((stL.w[1]&g_pre_core_xa)^g_pre_ring_apm);
bad|=((stL.w[4]&g_pre_core_me4_2q)^g_pre_core_ve4_2q);
bad|=((stL.w[2]&g_pre_core_m_a19)^g_pre_core_a1_19)|((stR.w[2]&g_pre_core_m_a19)^g_pre_core_a2_19)|((stL.w[2]^stR.w[2])^g_pre_core_m_a19);
bad|=((stL.w[3]^stR.w[3])^B31_DK);
bad|=((stL.w[5]&g_pre_core_m_e20)^g_pre_core_e1_20)|((stR.w[5]&g_pre_core_m_e20)^g_pre_core_e2_20)|((stL.w[5]^stR.w[5])^g_pre_core_m_e20);
bad|=((stL.w[6]&g_pre_core_m_e19)^g_pre_core_e1_19)|((stR.w[6]&g_pre_core_m_e19)^g_pre_core_e2_19)|((stL.w[6]^stR.w[6])^g_pre_core_m_e19);
bad|=((stL.w[7]-stR.w[7])^g_pre_core_de18);
bad|=((stL.w[0]-g_pre_w16_ref)^g_pre_ring_ca)|((stL.w[4]-g_pre_w16_ref)^g_pre_ring_ce);
bad|=((stL.w[1]&g_pre_cg25_mask_u0)^g_pre_cg25_val_u0)|((stL.w[5]&g_pre_cg25_mask_u2)^g_pre_cg25_val_u2)|((stR.w[7]&g_pre_cg25_mask_u4)^g_pre_cg25_mask_u4);
bad|=((g_recon_tmp.wl.w[5]^g_recon_tmp.wr.w[5])&P1_R5_MASK);
if(bad!=0u) return vr;
u32 st0=g_recon_tmp.s4.w[0],st1=g_recon_tmp.s4.w[1],st2=g_recon_tmp.s4.w[2],st3=g_recon_tmp.s4.w[3];
u32 st4=g_recon_tmp.s4.w[4],st5=g_recon_tmp.s4.w[5],st6=g_recon_tmp.s4.w[6],st7=g_recon_tmp.s4.w[7];
for (u32 r=0u;r<4u;r++){
u32 _t1=st0-cold_S0(st1)-cold_MAJ(st1,st2,st3);u32 _nh=_t1-cold_S1(st5)-cold_CH(st5,st6,st7)-sha256_k40_at(3u-r);
st0=st1;st1=st2;st2=st3;st3=st4-_t1;st4=st5;st5=st6;st6=st7;st7=_nh;
}
u32 A0=st0,B0=st1;u32 a2=g_recon_tmp.s4.w[2],a1=g_recon_tmp.s4.w[3],e2s=g_recon_tmp.s4.w[6],e1s=g_recon_tmp.s4.w[7];
u32 T2_1=cold_S0(a1)+cold_MAJ(a1,A0,B0);u32 cv2=e2s-a2+T2_1;u32 T2_0=cold_S0(A0)+cold_MAJ(A0,B0,cv2);u32 cv3=e1s-a1+T2_0;
state8_t sst={{A0,B0,cv2,cv3,0x11111111u,0x22222222u,0x33333333u,0u}};
u32 tg0=g_recon_tmp.s4.w[3],tg1=g_recon_tmp.s4.w[2],tg2=g_recon_tmp.s4.w[1],tg3=g_recon_tmp.s4.w[0];u32 ml0=0u,ml1=0u,ml2=0u,ml3=0u;
for (u32 r=0u;r<4u;r++){
u32 kr=sha256_k40_at(r);u32 _t2=cold_S0(sst.w[0])+cold_MAJ(sst.w[0],sst.w[1],sst.w[2]),_t1=tg0-_t2;
u32 _wr=_t1-sst.w[7]-cold_S1(sst.w[4])-cold_CH(sst.w[4],sst.w[5],sst.w[6])-kr;
sst=sha256_round_val(sst,_wr,kr);ml0=ml1;ml1=ml2;ml2=ml3;ml3=_wr;tg0=tg1;tg1=tg2;tg2=tg3;
}
ml0=g_pre_w16_ref-s1(g_recon_tmp.wl.w[14])-g_recon_tmp.wl.w[9]-s0(ml1);u32 mr0=ml0,mr1=ml1,mr2=ml2,mr3=ml3;
u32 ml4=g_recon_tmp.wl.w[4],ml5=g_recon_tmp.wl.w[5],ml6=g_recon_tmp.wl.w[6],ml7=g_recon_tmp.wl.w[7],ml8=g_recon_tmp.wl.w[8],ml9=g_recon_tmp.wl.w[9],ml10=g_recon_tmp.wl.w[10],ml11=g_recon_tmp.wl.w[11];
u32 ml12=g_recon_tmp.wl.w[12],ml13=g_recon_tmp.wl.w[13],ml14=g_recon_tmp.wl.w[14],ml15=g_recon_tmp.wl.w[15];
u32 mr4=g_recon_tmp.wr.w[4],mr5=g_recon_tmp.wr.w[5],mr6=g_recon_tmp.wr.w[6],mr7=g_recon_tmp.wr.w[7],mr8=g_recon_tmp.wr.w[8],mr9=g_recon_tmp.wr.w[9],mr10=g_recon_tmp.wr.w[10],mr11=g_recon_tmp.wr.w[11];
u32 mr12=g_recon_tmp.wr.w[12],mr13=g_recon_tmp.wr.w[13],mr14=g_recon_tmp.wr.w[14],mr15=g_recon_tmp.wr.w[15];
u32 sbad=0u;u32 m20=(g_recon_tmp.wl.w[5]==g_recon_tmp.wr.w[5])?P1_FIBER_MASK:0u;
for (u32 t=16u;t<27u;t++){
u32 nwl=s1(ml14)+ml9+s0(ml1)+ml0;u32 nwr=s1(mr14)+mr9+s0(mr1)+mr0;u32 d=nwr-nwl;
if(t==16u) sbad|=(d^B31_DK)&P1_FIBER_MASK;
else if(t<20u) sbad|=d&P1_FIBER_MASK;
else if(t<25u) sbad|=d&m20;
else if(t==25u) sbad|=(d^B31_DK)&m20;
else sbad|=d&m20;
ml0=ml1;ml1=ml2;ml2=ml3;ml3=ml4;ml4=ml5;ml5=ml6;ml6=ml7;ml7=ml8;ml8=ml9;ml9=ml10;ml10=ml11;ml11=ml12;ml12=ml13;ml13=ml14;ml14=ml15;ml15=nwl;
mr0=mr1;mr1=mr2;mr2=mr3;mr3=mr4;mr4=mr5;mr5=mr6;mr6=mr7;mr7=mr8;mr8=mr9;mr9=mr10;mr10=mr11;mr11=mr12;mr12=mr13;mr13=mr14;mr14=mr15;mr15=nwr;
}
u32 y12=cold_ds0(g_recon_tmp.wl.w[12],d12_twin)+g_pre_dw11;u32 f12_ok=0u;
if(((y12+g_pre_img0)&P1_FIBER_MASK)==0u||((y12+g_pre_img1)&P1_FIBER_MASK)==0u
|| ((y12+g_pre_img2)&P1_FIBER_MASK)==0u||((y12+g_pre_img3)&P1_FIBER_MASK)==0u
|| ((y12+g_pre_img4)&P1_FIBER_MASK)==0u||((y12+g_pre_img5)&P1_FIBER_MASK)==0u
|| ((y12+g_pre_img6)&P1_FIBER_MASK)==0u||((y12+g_pre_img7)&P1_FIBER_MASK)==0u) f12_ok=1u;
if(!f12_ok) sbad|=1u;
sbad|=(cold_ds0(g_recon_tmp.wl.w[13],g_pre_dw13)+d12_twin)&P1_FIBER_MASK;
sbad|=(cold_ds0(g_recon_tmp.wl.w[14],g_pre_dw14)+g_pre_dw13)&P1_FIBER_MASK;
sbad|=(cold_ds0(g_recon_tmp.wl.w[15],g_pre_dw15)+g_pre_dw14)&P1_FIBER_MASK;
sbad|=(cold_ds0(g_pre_w16_ref,B31_DK)+g_pre_dw15)&P1_FIBER_MASK;
if(sbad!=0u) return vr;
vr.ok=1u;vr.A0=A0;vr.B0=B0;
return vr;
}
LOCAL_NOINLINE u32 dedup_check_blk8_60(u32 w,u32 a38_lo28,u32 a39_cv){
u32 dup=0u,base_m=w<<3u;blk8_u32_t p2_blk=g_pay2[w];blk8_u32_t p3_blk=g_pay3[w];
for (u32 l=0u;l<8u;l++){
u32 pv2=sel8_u32(p2_blk,l);u32 pv3=sel8_u32(p3_blk,l)&P1_A38_MASK;
if((base_m+l)<g_ncores&&pv3==a38_lo28&&pv2==a39_cv) dup=1u;
}
return dup;
}
LOCAL_NOINLINE u32 confirm_full_collision(u32 A0_tgt,u32 B0_tgt,u32 d12_twin){
blk16_t b0=g_recon_b0;state8_t cv1=g_recon_cv1;
u32 s4_0=g_recon_tmp.s4.w[0],s4_1=g_recon_tmp.s4.w[1],s4_2=g_recon_tmp.s4.w[2],s4_3=g_recon_tmp.s4.w[3];
u32 s4_4=g_recon_tmp.s4.w[4],s4_5=g_recon_tmp.s4.w[5],s4_6=g_recon_tmp.s4.w[6],s4_7=g_recon_tmp.s4.w[7];
u32 T2_1=cold_S0(s4_3)+cold_MAJ(s4_3,A0_tgt,B0_tgt);u32 e2=s4_2-T2_1+cv1.w[2];u32 w5p=g_pre_w5_ref+s4_6-e2;
u32 T2_0=cold_S0(A0_tgt)+cold_MAJ(A0_tgt,B0_tgt,cv1.w[2]);u32 e1=s4_3-T2_0+cv1.w[3];
u32 w4p=g_pre_w4_ref+(s4_7+cold_CH(s4_4,s4_5,s4_6))-(e1+cold_CH(s4_4,s4_5,e2));
if(cold_ds0(w4p,g_pre_dw4)!=(0u-d12_twin)) return 0u;
state8_t sst=cv1;u32 rtg0=s4_3,rtg1=s4_2,rtg2=s4_1,rtg3=s4_0;u32 b0w=0u,b1w=0u,b2w=0u,b3w=0u;
for (u32 rr=0u;rr<4u;rr++){
u32 kr=sha256_k40_at(rr);u32 _t2=cold_S0(sst.w[0])+cold_MAJ(sst.w[0],sst.w[1],sst.w[2]),_t1=rtg0-_t2;
u32 _wr=_t1-sst.w[7]-cold_S1(sst.w[4])-cold_CH(sst.w[4],sst.w[5],sst.w[6])-kr;
sst=sha256_round_val(sst,_wr,kr);b0w=b1w;b1w=b2w;b2w=b3w;b3w=_wr;rtg0=rtg1;rtg1=rtg2;rtg2=rtg3;
}
g_recon_tmp.wl.w[0]=b0w;g_recon_tmp.wr.w[0]=b0w;g_recon_tmp.wl.w[1]=b1w;g_recon_tmp.wr.w[1]=b1w;
g_recon_tmp.wl.w[2]=b2w;g_recon_tmp.wr.w[2]=b2w;g_recon_tmp.wl.w[3]=b3w;g_recon_tmp.wr.w[3]=b3w;
g_recon_tmp.wl.w[4]=w4p;g_recon_tmp.wr.w[4]=w4p+g_pre_dw4;g_recon_tmp.wl.w[5]=w5p;g_recon_tmp.wr.w[5]=w5p;
u32 w16=s1(g_recon_tmp.wl.w[14])+g_recon_tmp.wl.w[9]+s0(g_recon_tmp.wl.w[1])+g_recon_tmp.wl.w[0];
if(cold_ds0(w16,B31_DK)!=(0u-g_pre_dw15)||ds1_add(w16,B31_DK)!=(0u-g_pre_dw11)) return 0u;
state8_t stL=sst,stR=sst;
u32 ql0=g_recon_tmp.wl.w[4],ql1=g_recon_tmp.wl.w[5],ql2=g_recon_tmp.wl.w[6],ql3=g_recon_tmp.wl.w[7],ql4=g_recon_tmp.wl.w[8],ql5=g_recon_tmp.wl.w[9],ql6=g_recon_tmp.wl.w[10],ql7=g_recon_tmp.wl.w[11],ql8=g_recon_tmp.wl.w[12],ql9=g_recon_tmp.wl.w[13],ql10=g_recon_tmp.wl.w[14];
u32 qr0=g_recon_tmp.wr.w[4],qr1=g_recon_tmp.wr.w[5],qr2=g_recon_tmp.wr.w[6],qr3=g_recon_tmp.wr.w[7],qr4=g_recon_tmp.wr.w[8],qr5=g_recon_tmp.wr.w[9],qr6=g_recon_tmp.wr.w[10],qr7=g_recon_tmp.wr.w[11],qr8=g_recon_tmp.wr.w[12],qr9=g_recon_tmp.wr.w[13],qr10=g_recon_tmp.wr.w[14];
for (u32 rr=4u;rr<15u;rr++){
u32 kr=sha256_k40_at(rr);stL=sha256_round_val(stL,ql0,kr);stR=sha256_round_val(stR,qr0,kr);
ql0=ql1;ql1=ql2;ql2=ql3;ql3=ql4;ql4=ql5;ql5=ql6;ql6=ql7;ql7=ql8;ql8=ql9;ql9=ql10;
qr0=qr1;qr1=qr2;qr2=qr3;qr3=qr4;qr4=qr5;qr5=qr6;qr6=qr7;qr7=qr8;qr8=qr9;qr9=qr10;
}
u32 aL=stL.w[0],bL=stL.w[1],cL=stL.w[2],dL=stL.w[3],eL=stL.w[4],fL=stL.w[5],gL=stL.w[6],hL=stL.w[7];
u32 aR=stR.w[0],bR=stR.w[1],cR=stR.w[2],dR=stR.w[3],eR=stR.w[4],fR=stR.w[5],gR=stR.w[6],hR=stR.w[7];
u32 t1_15L_b=hL+cold_S1(eL)+cold_CH(eL,fL,gL)+SHA256_K40_15;u32 a15L_b=t1_15L_b+cold_S0(aL)+cold_MAJ(aL,bL,cL);u32 e15L_b=dL+t1_15L_b;
u32 t1_15R_b=hR+cold_S1(eR)+cold_CH(eR,fR,gR)+SHA256_K40_15+g_pre_dw15;u32 a15R_b=t1_15R_b+cold_S0(aR)+cold_MAJ(aR,bR,cR);u32 e15R_b=dR+t1_15R_b;
u32 r16L_k=gL+SHA256_K40_16+w16;u32 r16R_k=gR+SHA256_K40_16+w16+B31_DK;u32 w15=g_pre_w15_l;u32 n_comp=0u;
for (u32 hi=0u;hi<4u;hi++){
if(hi>0u) w15^=((hi&1u)?g_pre_k6_4:g_pre_k6_5);
for (u32 lo=0u;lo<16u;lo++){
u32 a15L=a15L_b+w15,a15R=a15R_b+w15,e15L=e15L_b+w15,e15R=e15R_b+w15;
u32 ok15=(u32)(a15L==a15R)&(u32)((a15L&g_pre_core_xa)==g_pre_ring_apm)&(u32)((e15L&g_pre_core_m_e20)==g_pre_core_e1_20)&(u32)((e15R&g_pre_core_m_e20)==g_pre_core_e2_20)&(u32)((e15L^e15R)==g_pre_core_m_e20);
u32 t1_16L=r16L_k+cold_S1(e15L)+cold_CH(e15L,eL,fL),t1_16R=r16R_k+cold_S1(e15R)+cold_CH(e15R,eR,fR);
u32 a16L=t1_16L+cold_S0(a15L)+cold_MAJ(a15L,aL,bL),a16R=t1_16R+cold_S0(a15R)+cold_MAJ(a15R,aR,bR);
u32 e16L=cL+t1_16L,e16R=cR+t1_16R;
u32 ok16=ok15&(u32)(a16L==a16R)&(u32)(e16L==e16R)&(u32)((a16L&g_pre_core_xa)==g_pre_core_xa)&(u32)((e16L&g_pre_core_me4_2q)==g_pre_core_ve4_2q);
if(ok16&&n_comp<R40_CAP_W15_COMP){
n_comp++;g_recon_tmp.wl.w[15]=w15;g_recon_tmp.wr.w[15]=w15+g_pre_dw15;
state8_t hl=compress40_reg(cv1,g_recon_tmp.wl),hr=compress40_reg(cv1,g_recon_tmp.wr);
u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
if(diff==0u){
for (u32 wi=0u;wi<16u;wi++){ store_out_m0_u32(4u*wi,b0.w[wi]);store_out_m1_u32(4u*wi,b0.w[wi]);store_out_m0_u32(64u+4u*wi,g_recon_tmp.wl.w[wi]);store_out_m1_u32(64u+4u*wi,g_recon_tmp.wr.w[wi]); }
g_r40_found=1u;return 1u;
}
}
u32 s=lo+1u;u32 d=(s&1u)?g_pre_k6_0:((s&2u)?g_pre_k6_1:((s&4u)?g_pre_k6_2:((s&8u)?g_pre_k6_3:0u)));w15^=d;
}
}
return 0u;
}
LOCAL_NOINLINE u32 close_f12_inner(u32 mode_recon,u32 A0_tgt,u32 B0_tgt){
u32 d12_tw=g_surv_f12.d12;
u32 EL9=g_surv_f12.EL9_b-g_surv_f12.w13,ER9=g_surv_f12.ER9_b-g_surv_f12.w13;
u32 AL5=EL9-g_surv_f12.T1_9_L,AR5=ER9-g_surv_f12.T1_9_R;
u32 T1_8_L=g_surv_f12.T1_8_Lb-cold_MAJ(g_surv_f12.AL7,g_surv_f12.AL6,AL5);
u32 T1_8_R=g_surv_f12.T1_8_Rb-cold_MAJ(g_surv_f12.AR7,g_surv_f12.AR6,AR5);
u32 CE8_L=g_surv_f12.CE8_Lb-cold_CH(g_surv_f12.EL11,g_surv_f12.EL10,EL9);
u32 CE8_R=g_surv_f12.CE8_Rb-cold_CH(g_surv_f12.ER11,g_surv_f12.ER10,ER9);
u32 EL8=CE8_L-g_surv_f12.w12,ER8=CE8_R-(g_surv_f12.w12+d12_tw);
u32 AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;
u32 T1_7_L=g_surv_f12.AL7-cold_S0(g_surv_f12.AL6)-cold_MAJ(g_surv_f12.AL6,AL5,AL4);
u32 T1_7_R=g_surv_f12.AR7-cold_S0(g_surv_f12.AR6)-cold_MAJ(g_surv_f12.AR6,AR5,AR4);
u32 CE7_L=g_surv_f12.T1_11_L-cold_S1(g_surv_f12.EL10)-cold_CH(g_surv_f12.EL10,EL9,EL8)-SHA256_K40_11;
u32 CE7_R=g_surv_f12.T1_11_R-cold_S1(g_surv_f12.ER10)-cold_CH(g_surv_f12.ER10,ER9,ER8)-SHA256_K40_11;
u32 rhs11=((g_surv_f12.AR6-g_surv_f12.AL6)-(cold_S0(AR5)-cold_S0(AL5)))-((g_surv_f12.T1_10_R-g_surv_f12.T1_10_L)-(cold_S1(ER9)-cold_S1(EL9))-g_pre_dw10);
lsbeq_t eq11={AR5,AR4,AL5,AL4,ER9,ER8,EL9,EL8,CE7_R-T1_7_R-g_pre_dw11,CE7_L-T1_7_L,CE7_R-g_pre_dw11,CE7_L,rhs11};
if(!bitwave_lsb_exists_full(eq11)) return 0u;
u64 lim_ext11=mode_recon?P2_SUP_RECON_E11:P1_SUP_EXT11,lim_bwe10=mode_recon?P2_SUP_RECON_B10:P1_SUP_BW_EQ10;
u64 lim_eq10=mode_recon?P2_SUP_RECON_E10:P1_SUP_EQ10,lim_s3c=mode_recon?P2_SUP_RECON_S3C:P1_SUP_S3_CALLS;
u64 lim_ch2=mode_recon?P2_SUP_RECON_CH2:P1_SUP_CHEQ2,lim_r5=mode_recon?P2_SUP_RECON_R5:P1_SUP_R5;
if(g_sup_ext11>=lim_ext11) return 0u;
g_sup_ext11++;u32 n11=extract_lsbeq_fiber(eq11,11u,0u,P1_CAP_I11,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
if(n11==0u) return 0u;
for (u32 i11=0u;i11<n11&&i11<P1_CAP_I11&&g_sup_bw_eq10<lim_bwe10&&g_sup_eq10<lim_eq10&&g_sup_s3_calls<lim_s3c&&g_sup_cheq2<lim_ch2&&g_sup_r5<lim_r5;i11++){
u32 w11=rd_r11_10(i11);u32 EL7=CE7_L-w11,ER7=CE7_R-(w11+g_pre_dw11);u32 AL3=EL7-T1_7_L,AR3=ER7-T1_7_R;
if(AL3!=AR3) continue;
u32 T1_6_L=g_surv_f12.AL6-cold_S0(AL5)-cold_MAJ(AL5,AL4,AL3),T1_6_R=g_surv_f12.AR6-cold_S0(AR5)-cold_MAJ(AR5,AR4,AR3);
u32 CE6_L=g_surv_f12.T1_10_L-cold_S1(EL9)-cold_CH(EL9,EL8,EL7)-SHA256_K40_10,CE6_R=g_surv_f12.T1_10_R-cold_S1(ER9)-cold_CH(ER9,ER8,ER7)-SHA256_K40_10;
u32 rhs10=((AR5-AL5)-(cold_S0(AR4)-cold_S0(AL4)))-((g_surv_f12.T1_9_R-g_surv_f12.T1_9_L)-(cold_S1(ER8)-cold_S1(EL8))-g_pre_dw9);
lsbeq_t eq10={AR4,AR3,AL4,AL3,ER8,ER7,EL8,EL7,CE6_R-T1_6_R-g_pre_dw10,CE6_L-T1_6_L,CE6_R-g_pre_dw10,CE6_L,rhs10};
g_sup_bw_eq10++;if(!bitwave_lsb_exists_full(eq10)) continue;
g_sup_eq10++;u32 n10=extract_lsbeq_fiber(eq10,10u,64u,P1_CAP_I10,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
for (u32 i10=0u;i10<n10&&i10<P1_CAP_I10&&g_sup_s3_calls<lim_s3c&&g_sup_cheq2<lim_ch2&&g_sup_r5<lim_r5;i10++){
u32 w10=rd_r11_10(64u+i10);u32 EL6=CE6_L-w10,ER6=CE6_R-(w10+g_pre_dw10);u32 AL2=EL6-T1_6_L,AR2=ER6-T1_6_R;
if(AL2!=AR2) continue;
u32 T1_5_L=AL5-cold_S0(AL4)-cold_MAJ(AL4,AL3,AL2),T1_5_R=AR5-cold_S0(AR4)-cold_MAJ(AR4,AR3,AL2);
u32 CE5_L=g_surv_f12.T1_9_L-cold_S1(EL8)-cold_CH(EL8,EL7,EL6)-SHA256_K40_9,CE5_R=g_surv_f12.T1_9_R-cold_S1(ER8)-cold_CH(ER8,ER7,ER6)-SHA256_K40_9;
if((CE5_R-CE5_L-g_pre_dw9)!=(T1_5_R-T1_5_L)) continue;
u32 s3_tup=0u;u32 K9=(T1_8_R-T1_8_L)-(cold_S1(ER7)-cold_S1(EL7))-g_pre_dw4;g_sup_s3_calls++;
u32 n9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,g_pre_dw9,K9,0u,P1_S3_CAP);
for (u32 i9=0u;i9<n9&&s3_tup<P1_S3_BTUP&&g_sup_s3_calls<lim_s3c&&g_sup_cheq2<lim_ch2&&g_sup_r5<lim_r5;i9++){
u32 w9=rd_s3(i9),w9_R=w9+g_pre_dw9,dW8=0u-cold_ds0(w9,g_pre_dw9);u32 EL5=CE5_L-w9,ER5=CE5_R-w9_R,A1=EL5-T1_5_L;
u32 T1_4_L=AL4-cold_S0(AL3)-cold_MAJ(AL3,AL2,A1),T1_4_R=AR4-cold_S0(AR3)-cold_MAJ(AR3,AR2,A1);
u32 CE4_L=T1_8_L-cold_S1(EL7)-cold_CH(EL7,EL6,EL5)-SHA256_K40_8,CE4_R=T1_8_R-cold_S1(ER7)-cold_CH(ER7,ER6,ER5)-SHA256_K40_8;
if((CE4_R-CE4_L-dW8)!=(T1_4_R-T1_4_L)) continue;
u32 K8=(T1_7_R-T1_7_L)-(cold_S1(ER6)-cold_S1(EL6))-B31_DK;g_sup_s3_calls++;
u32 n8=scan_ch_s0_all(ER6,ER5,EL6,EL5,CE4_R,CE4_L,dW8,K8,32u,P1_S3_CAP);
for (u32 i8=0u;i8<n8&&s3_tup<P1_S3_BTUP&&g_sup_s3_calls<lim_s3c&&g_sup_cheq2<lim_ch2&&g_sup_r5<lim_r5;i8++){
u32 w8=rd_s3(32u+i8),w8_R=w8+dW8,dW7=B31_DK-cold_ds0(w8,dW8);u32 EL4=CE4_L-w8,ER4=CE4_R-w8_R;
if((ER4-EL4)!=g_pre_dw4) continue;
u32 rhs6=(T1_5_R-T1_5_L)-(cold_S1(ER4)-cold_S1(EL4));if((rhs6&0x7Fu&P1_R5_MASK)!=0u) continue;
u32 A0_s4=EL4-T1_4_L;u32 CE3_L=T1_7_L-cold_S1(EL6)-cold_CH(EL6,EL5,EL4)-SHA256_K40_7,CE3_R=T1_7_R-cold_S1(ER6)-cold_CH(ER6,ER5,ER4)-SHA256_K40_7;
if((CE3_R-CE3_L)!=dW7) continue;
u32 K7=(T1_6_R-T1_6_L)-(cold_S1(ER5)-cold_S1(EL5))+g_pre_dw15;g_sup_s3_calls++;
u32 n7=scan_ch_s0_all(ER5,ER4,EL5,EL4,CE3_R,CE3_L,dW7,K7,64u,P1_S3_CAP);
for (u32 i7=0u;i7<n7&&s3_tup<P1_S3_BTUP&&g_sup_cheq2<lim_ch2&&g_sup_r5<lim_r5;i7++){
u32 w7=rd_s3(64u+i7),w7_R=w7+dW7,dW6=0u-g_pre_dw15-cold_ds0(w7,dW7);u32 E3=CE3_L-w7;
u32 CE2_L=T1_6_L-cold_S1(EL5)-cold_CH(EL5,EL4,E3)-SHA256_K40_6,CE2_R=T1_6_R-cold_S1(ER5)-cold_CH(ER5,ER4,E3)-SHA256_K40_6;
if((CE2_R-CE2_L)!=dW6) continue;
s3_tup++;g_sup_cheq2++;if(!cheq2_exists(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6)) continue;
g_sup_r5++;root1_t r6=solve_cheq2_f6(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6,dW6);if(!r6.ok) continue;
u32 w6=r6.w,w6_R=w6+dW6,E2=CE2_L-w6,dW5_res=rhs6-(cold_CH(ER4,E3,E2)-cold_CH(EL4,E3,E2));
u32 E1=(T1_5_L-cold_S1(EL4)-cold_CH(EL4,E3,E2)-SHA256_K40_5)-g_pre_w5_ref;
u32 E0=(T1_4_L-cold_S1(E3)-cold_CH(E3,E2,E1)-SHA256_K40_4)-g_pre_w4_ref;
g_recon_tmp.s4.w[0]=AL3;g_recon_tmp.s4.w[1]=AL2;g_recon_tmp.s4.w[2]=A1;g_recon_tmp.s4.w[3]=A0_s4;
g_recon_tmp.s4.w[4]=E3;g_recon_tmp.s4.w[5]=E2;g_recon_tmp.s4.w[6]=E1;g_recon_tmp.s4.w[7]=E0;
g_recon_tmp.wl.w[4]=g_pre_w4_ref;g_recon_tmp.wl.w[5]=g_pre_w5_ref;g_recon_tmp.wl.w[6]=w6;g_recon_tmp.wl.w[7]=w7;g_recon_tmp.wl.w[8]=w8;g_recon_tmp.wl.w[9]=w9;g_recon_tmp.wl.w[10]=w10;g_recon_tmp.wl.w[11]=w11;g_recon_tmp.wl.w[12]=g_surv_f12.w12;g_recon_tmp.wl.w[13]=g_surv_f12.w13;g_recon_tmp.wl.w[14]=g_pre_w14_l;g_recon_tmp.wl.w[15]=g_pre_w15_l;
g_recon_tmp.wr.w[4]=g_pre_w4_ref+g_pre_dw4;g_recon_tmp.wr.w[5]=g_pre_w5_ref+dW5_res;g_recon_tmp.wr.w[6]=w6_R;g_recon_tmp.wr.w[7]=w7_R;g_recon_tmp.wr.w[8]=w8_R;g_recon_tmp.wr.w[9]=w9_R;g_recon_tmp.wr.w[10]=w10+g_pre_dw10;g_recon_tmp.wr.w[11]=w11+g_pre_dw11;g_recon_tmp.wr.w[12]=g_surv_f12.w12+d12_tw;g_recon_tmp.wr.w[13]=g_surv_f12.w13+g_pre_dw13;g_recon_tmp.wr.w[14]=g_pre_w14_l+g_pre_dw14;g_recon_tmp.wr.w[15]=g_pre_w15_l+g_pre_dw15;
ver_res_t vr=verify_phase1_core(d12_tw);if(!vr.ok) continue;
if(mode_recon){
if(vr.A0==A0_tgt&&vr.B0==B0_tgt){ return confirm_full_collision(A0_tgt,B0_tgt,d12_tw); }
continue;
}
u32 A39_cv=vr.A0-SHA256_IV_0,A38_cv=vr.B0-SHA256_IV_1;
/* kp=4 shared pre-filter: retain only cores with A38[31:28] == 0! */
if((A38_cv>>28u)!=0u) return 1u;
u32 a38_lo28=A38_cv&P1_A38_MASK;u32 dup=0u;
for (u32 w=0u;w<R40_CORE_W256;w++){ dup|=dedup_check_blk8_60(w,a38_lo28,A39_cv); }
if(!dup&&g_ncores<R40_MAX_CORES){
core128_t pk=pack_core128(g_surv_f12.win_hi,g_surv_f12.win_lo,A39_cv,a38_lo28);wr_core_slot(g_ncores,pk);g_ncores++;
}
return 1u;
}
}
}
}
}
return 0u;
}
LOCAL_NOINLINE u32 on_f13_root(u32 w13,u32 t9,u32 mode_recon,u32 A0_tgt,u32 B0_tgt){
if(!mode_recon){
if(g_win_f13>=P1_CAP_F13_WIN||g_win_f12>=P1_CAP_F12_BW) return 0u;
g_win_f13++;
} else if(g_sup_f12_p2>=P2_SUP_RECON_F12||g_sup_r5>=P2_SUP_RECON_R5){
return 0u;
}
u32 d12_tw=s7_rc_from_t(t9)-g_pre_dw4,f12_vv=s7_vv_from_t(t9);
u32 EL9_b=g_eq13_ctx.EL9_b1-1u,ER9_b=g_eq13_ctx.ER9_b1-1u;
u32 T1_8_Lb=g_eq13_ctx.AL8-g_eq13_ctx.s0_AL7,T1_8_Rb=g_eq13_ctx.AR8-g_eq13_ctx.s0_AR7;
u32 CE8_Lb=g_eq13_ctx.T1_12_L-g_eq13_ctx.s1_EL11-SHA256_K40_12,CE8_Rb=g_eq13_ctx.T1_12_R-g_eq13_ctx.s1_ER11-SHA256_K40_12;
u32 EL9=EL9_b-w13,ER9=ER9_b-w13;u32 AL5=EL9-g_eq13_ctx.T1_9_L,AR5=ER9-g_eq13_ctx.T1_9_R;
u32 T1_8_L=T1_8_Lb-cold_MAJ(g_eq13_ctx.AL7,g_eq13_ctx.AL6,AL5),T1_8_R=T1_8_Rb-cold_MAJ(g_eq13_ctx.AR7,g_eq13_ctx.AR6,AR5);
u32 CE8_L=CE8_Lb-cold_CH(g_eq13_ctx.EL11,g_eq13_ctx.EL10,EL9),CE8_R=CE8_Rb-cold_CH(g_eq13_ctx.ER11,g_eq13_ctx.ER10,ER9);
u32 rhs12=((g_eq13_ctx.AR7-g_eq13_ctx.AL7)-(cold_S0(g_eq13_ctx.AR6)-cold_S0(g_eq13_ctx.AL6)))-((g_eq13_ctx.T1_11_R-g_eq13_ctx.T1_11_L)-(cold_S1(g_eq13_ctx.ER10)-cold_S1(g_eq13_ctx.EL10))-g_pre_dw11);
lsbeq_t eq12_not={g_eq13_ctx.AR6,AR5,g_eq13_ctx.AL6,AL5,g_eq13_ctx.ER10,ER9,g_eq13_ctx.EL10,EL9,(CE8_R-T1_8_R-d12_tw)+1u,(CE8_L-T1_8_L)+1u,(CE8_R-d12_tw)+1u,CE8_L+1u,rhs12};
u32 n12=extract_f12_bitslice(eq12_not,f12_vv,mode_recon?0u:1u);
if(n12==0u) return 0u;
g_surv_f12.AL8=g_eq13_ctx.AL8;g_surv_f12.AR8=g_eq13_ctx.AR8;g_surv_f12.AL7=g_eq13_ctx.AL7;g_surv_f12.AR7=g_eq13_ctx.AR7;g_surv_f12.AL6=g_eq13_ctx.AL6;g_surv_f12.AR6=g_eq13_ctx.AR6;
g_surv_f12.EL11=g_eq13_ctx.EL11;g_surv_f12.ER11=g_eq13_ctx.ER11;g_surv_f12.EL10=g_eq13_ctx.EL10;g_surv_f12.ER10=g_eq13_ctx.ER10;
g_surv_f12.T1_12_L=g_eq13_ctx.T1_12_L;g_surv_f12.T1_12_R=g_eq13_ctx.T1_12_R;g_surv_f12.T1_11_L=g_eq13_ctx.T1_11_L;g_surv_f12.T1_11_R=g_eq13_ctx.T1_11_R;
g_surv_f12.T1_10_L=g_eq13_ctx.T1_10_L;g_surv_f12.T1_10_R=g_eq13_ctx.T1_10_R;g_surv_f12.T1_9_L=g_eq13_ctx.T1_9_L;g_surv_f12.T1_9_R=g_eq13_ctx.T1_9_R;
g_surv_f12.T1_8_Lb=T1_8_Lb;g_surv_f12.T1_8_Rb=T1_8_Rb;g_surv_f12.CE8_Lb=CE8_Lb;g_surv_f12.CE8_Rb=CE8_Rb;g_surv_f12.EL9_b=EL9_b;g_surv_f12.ER9_b=ER9_b;
g_surv_f12.win_lo=g_eq13_ctx.win_lo;g_surv_f12.win_hi=g_eq13_ctx.win_hi;g_surv_f12.w13=w13;g_surv_f12.d12=d12_tw;
for (u32 i12=0u;i12<n12&&i12<P1_CAP_I12&&(mode_recon?(g_sup_f12_p2<P2_SUP_RECON_F12):(g_win_f12<P1_CAP_F12_BW));i12++){
g_surv_f12.w12=rd_r11_10(128u+i12);g_surv_f12.i12=i12;
if(mode_recon) g_sup_f12_p2++;else g_win_f12++;
if(close_f12_inner(mode_recon,A0_tgt,B0_tgt)) return 1u;
}
return 0u;
}
/* Iterative parity-forced S7 K=512 eq13 b=12..31 DFS (ZERO trie, ZERO recursion, t5@18 & t6@20 forced!) */
LOCAL_NOINLINE u32 eq13_s7_hi20_dfs(void){
u8 stk_st[24],stk_cr[24],stk_wb[24];u32 stk_w[24],stk_t[24];
u32 sp=0u,mode_recon=g_eq13_ctx.d_mode,A0_tgt=g_eq13_ctx.d_A0,B0_tgt=g_eq13_ctx.d_B0;
u32 a1m=g_eq13_ctx.w.a1_mb,a1x=g_eq13_ctx.w.a1_mx,a2m=g_eq13_ctx.w.a2_mb,a2x=g_eq13_ctx.w.a2_mx;
u32 e1b=g_eq13_ctx.w.e1_cb,e1e=g_eq13_ctx.w.e1_ce,e2b=g_eq13_ctx.w.e2_cb,e2e=g_eq13_ctx.w.e2_ce;
u32 c1=g_eq13_ctx.w.ca1,c2=g_eq13_ctx.w.ca2,ce1=g_eq13_ctx.w.ce1,ce2=g_eq13_ctx.w.ce2,brhs=g_eq13_ctx.w.rhs;
stk_st[0]=(u8)g_eq13_ctx.d_st12;stk_cr[0]=(u8)g_eq13_ctx.d_cr12;stk_w[0]=g_eq13_ctx.d_wlo12;stk_t[0]=g_eq13_ctx.d_t12;stk_wb[0]=0u;
while(1){
u32 b=12u+sp,st=(u32)stk_st[sp],cr=(u32)stk_cr[sp],w=stk_w[sp],t=stk_t[sp],wi=(u32)stk_wb[sp];
u32 t0=t&1u,t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t4=(t>>4u)&1u,t5=(t>>5u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
u32 wlo=0u,whi=1u;
if(b==14u) wlo=whi=0u;
else if(b==12u||b==18u) wlo=whi=1u;
else if(b==20u) wlo=whi=((w>>5u)&1u)^t0;
else if(b==21u) wlo=whi=((w>>6u)&1u)^t0;
else if(b==22u) wlo=whi=1u^((w>>1u)&1u)^t4;
else if(b==23u) wlo=whi=1u^((w>>8u)&1u)^t1;
else if(b==24u) wlo=whi=((w>>20u)&1u)^((w>>3u)&1u)^t5;
else if(b==26u) wlo=whi=((w>>22u)&1u)^((w>>5u)&1u)^t6;
else if(b==27u) wlo=whi=1u^((w>>16u)&1u)^t2;
else if(b==28u) wlo=whi=(w&1u)^t7;
else if(b==29u) wlo=whi=1u^((w>>1u)&1u)^t8;
else if(b==31u) wlo=whi=((w>>20u)&1u)^((w>>16u)&1u)^t3;
u32 wb=wlo+wi;
if(wb>whi){ if(sp==0u) return 0u; sp--; continue; }
stk_wb[sp]=(u8)(wi+1u);
if(!mode_recon&&(g_blk_hi20_hi&P1_CAP_HI20_HI)==P1_CAP_HI20_HI) return 0u;
if(!mode_recon) LFSR4_TICK(g_blk_hi20_l4,g_blk_hi20_hi);
u32 is_free=(u32)(b==14u||b==16u||b==26u||b==27u);
u32 nst,ncr,nt=t;
if(is_free){
u32 rcb=0u;
nst=eq13_step_force_rcb(st,(a1m>>b)&1u,(a1x>>b)&1u,(a2m>>b)&1u,(a2x>>b)&1u,(e1b>>b)&1u,(e1e>>b)&1u,(e2b>>b)&1u,(e2e>>b)&1u,(c1>>b)&1u,(c2>>b)&1u,(ce1>>b)&1u,(ce2>>b)&1u,(brhs>>b)&1u,cr,wb^1u,&rcb,&ncr);
u32 tv=(b==27u)?(rcb^t7^1u):((b==14u)?rcb:(rcb^1u));
u32 tidx=(b==14u)?3u:((b==16u)?4u:((b==26u)?7u:8u));
nt|=tv<<tidx;
} else {
u32 rf=0u;
if(b==12u) rf=t2^1u;
else if(b==13u) rf=t2;
else if(b==17u) rf=t4;
else if(b==18u){ u32 ft5=((w>>5u)&1u)^((w>>3u)&1u)^t0;rf=ft5;nt|=ft5<<5u; }
else if(b==19u) rf=1u;
else if(b==20u){ u32 ft6=((w>>5u)&1u)^((w>>1u)&1u)^t4;rf=ft6^1u;nt|=ft6<<6u; }
else if(b>=21u&&b<=23u) rf=t6^1u;
else if(b==24u) rf=t6;
else if(b>=28u&&b<=30u) rf=(t7|t8)^1u;
else if(b==31u) rf=t7|t8;
u32 sr=((brhs>>b)&1u)+rf+cr;ncr=sr>>1u;
nst=eq13_step_u(st,(a1m>>b)&1u,(a1x>>b)&1u,(a2m>>b)&1u,(a2x>>b)&1u,(e1b>>b)&1u,(e1e>>b)&1u,(e2b>>b)&1u,(e2e>>b)&1u,(c1>>b)&1u,(c2>>b)&1u,(ce1>>b)&1u,(ce2>>b)&1u,sr&1u,wb^1u);
if(nst&0x80u) continue;
}
if(b==31u){ if(on_f13_root(w|(wb<<31u),nt,mode_recon,A0_tgt,B0_tgt)) return 1u; }
else {
sp++;stk_st[sp]=(u8)nst;stk_cr[sp]=(u8)ncr;stk_w[sp]=w|(wb<<b);stk_t[sp]=nt;stk_wb[sp]=0u;
}
}
}
LOCAL_NOINLINE void lazy_eval_full32_to_ctx(void){
u32 A15=g_eq13_ctx.i_A15,AL14=g_eq13_ctx.i_AL14,EL15=g_eq13_ctx.i_EL15;u32 EL14=g_eq13_ctx.i_EL14,ER13=g_eq13_ctx.i_ER13,AL13=g_eq13_ctx.i_AL13;
const u32 A16_M=0u,E16_M=SHA256_IV_3;
u32 KW15L=g_pre_kw15l,KW15R=g_pre_kw15r,KW14L=g_pre_kw14l,KW14R=g_pre_kw14r,KW13RM1=g_pre_kw13r_m1,RHSC=g_pre_rhs_c;
u32 AR14=(AL14&g_pre_m_a19_inv)|g_pre_core_a2_19;u32 ER15=(EL15&(~g_pre_core_m_e20))|g_pre_core_e2_20;u32 ER14=EL14&g_pre_m_e19_inv;
u32 EL13=ER13^g_pre_core_de18_xor,AR13=AL13^B31_DK;
u32 a16s=A16_M-S0(A15);u32 T16aL=a16s-MAJ(A15,AL14,AL13),T16aRp=a16s-MAJ(A15,AR14,AR13),T16aR=T16aRp^B31_DK;
u32 AL12=E16_M-T16aL,AR12=E16_M-T16aRp;u32 EL12=(T16aL-CH(EL15,EL14,EL13))-S1(EL15),ER12=(T16aR-CH(ER15,ER14,ER13))-S1(ER15);
u32 T15L=A15-(S0(AL14)+MAJ(AL14,AL13,AL12)),T15R=A15-(S0(AR14)+MAJ(AR14,AR13,AR12));u32 AL11=EL15-T15L,AR11=ER15-T15R;
u32 EL11=T15L-(KW15L+S1(EL14))-CH(EL14,EL13,EL12),ER11=T15R-(KW15R+S1(ER14))-CH(ER14,ER13,ER12);
u32 AL10=(EL14-AL14)+S0(AL13)+MAJ(AL13,AL12,AL11),AR10=(ER14-AR14)+S0(AR13)+MAJ(AR13,AR12,AR11);
u32 EL10=(EL14-AL10)-(KW14L+S1(EL13))-CH(EL13,EL12,EL11),ER10=(ER14-AR10)-(KW14R+S1(ER13))-CH(ER13,ER12,ER11);
u32 T13L=AL13-(S0(AL12)+MAJ(AL12,AL11,AL10)),T13R=AR13-(S0(AR12)+MAJ(AR12,AR11,AR10));u32 AL9=EL13-T13L,AR9=ER13-T13R;
u32 T12L=AL12-(S0(AL11)+MAJ(AL11,AL10,AL9)),T12R=AR12-(S0(AR11)+MAJ(AR11,AR10,AR9));u32 AL8=EL12-T12L,AR8=ER12-T12R;
u32 T11L=AL11-(S0(AL10)+MAJ(AL10,AL9,AL8)),T11R=AR11-(S0(AR10)+MAJ(AR10,AR9,AR8));u32 AL7=EL11-T11L,AR7=ER11-T11R;
u32 T10L=AL10-(S0(AL9)+MAJ(AL9,AL8,AL7)),T10R=AR10-(S0(AR9)+MAJ(AR9,AR8,AR7));u32 AL6=EL10-T10L,AR6=ER10-T10R;
u32 T9L=AL9-(S0(AL8)+MAJ(AL8,AL7,AL6)),T9R=AR9-(S0(AR8)+MAJ(AR8,AR7,AR6));
u32 EL9_b1=T13L-(SHA256_K40_13-1u)-S1(EL12)-CH(EL12,EL11,EL10);u32 ER9_b1=T13R-KW13RM1-S1(ER12)-CH(ER12,ER11,ER10);
u32 s0_AL7=S0(AL7),s0_AR7=S0(AR7),s1_EL11=S1(EL11),s1_ER11=S1(ER11);
/* rhs13 uses pure brhs (without rc_0 = dw4 + dw12) because S7 K=512 adds rc(t) bit-by-bit! */
(void)RHSC;
u32 brhs=0u-T12R+s1_ER11+T12L-s1_EL11+AR8-s0_AR7-AL8+s0_AL7;
g_eq13_ctx.w.a1_mb=AR7&AR6;g_eq13_ctx.w.a1_mx=AR7^AR6;g_eq13_ctx.w.a2_mb=AL7&AL6;g_eq13_ctx.w.a2_mx=AL7^AL6;
g_eq13_ctx.w.e1_cb=ER11&ER10;g_eq13_ctx.w.e1_ce=~ER11;g_eq13_ctx.w.e2_cb=EL11&EL10;g_eq13_ctx.w.e2_ce=~EL11;
g_eq13_ctx.w.ca1=ER9_b1-T9R;g_eq13_ctx.w.ca2=EL9_b1-T9L;g_eq13_ctx.w.ce1=ER9_b1;g_eq13_ctx.w.ce2=EL9_b1;g_eq13_ctx.w.rhs=brhs;
g_eq13_ctx.AL8=AL8;g_eq13_ctx.AR8=AR8;g_eq13_ctx.AL7=AL7;g_eq13_ctx.AR7=AR7;g_eq13_ctx.AL6=AL6;g_eq13_ctx.AR6=AR6;
g_eq13_ctx.EL11=EL11;g_eq13_ctx.ER11=ER11;g_eq13_ctx.EL10=EL10;g_eq13_ctx.ER10=ER10;
g_eq13_ctx.T1_12_L=T12L;g_eq13_ctx.T1_12_R=T12R;g_eq13_ctx.T1_11_L=T11L;g_eq13_ctx.T1_11_R=T11R;
g_eq13_ctx.T1_10_L=T10L;g_eq13_ctx.T1_10_R=T10R;g_eq13_ctx.T1_9_L=T9L;g_eq13_ctx.T1_9_R=T9R;
g_eq13_ctx.s0_AL7=s0_AL7;g_eq13_ctx.s0_AR7=s0_AR7;g_eq13_ctx.s1_EL11=s1_EL11;g_eq13_ctx.s1_ER11=s1_ER11;
g_eq13_ctx.EL9_b1=EL9_b1;g_eq13_ctx.ER9_b1=ER9_b1;
}
LOCAL_NOINLINE u32 phase1_run_window(u64 win_hi,u64 win_lo,u32 mode_recon,u32 A0_tgt,u32 B0_tgt){
g_win_f13=0u;g_win_f12=0u;const u32 A16_M=0u,E16_M=SHA256_IV_3;
u32 KW15L=g_pre_kw15l,KW15R=g_pre_kw15r,KW14L=g_pre_kw14l,KW14R=g_pre_kw14r,KW13RM1=g_pre_kw13r_m1;
for (u32 sub=0u;sub<P1_WIN_SUBWINS&&(mode_recon||g_win_f12<P1_CAP_F12_BW);sub++){
for (u32 blk=0u;blk<P1_WIN_BLOCKS&&(mode_recon||g_win_f12<P1_CAP_F12_BW);blk++){
g_blk_hi20_l4=1u;g_blk_hi20_hi=0u;u32 nb1_l4=1u,nb1_hi=0u,nb2_l4=1u,nb2_hi=0u,nb3_l4=1u,nb3_hi=0u;
u32 nb4_l4=1u,nb4_hi=0u,nb6_l4=1u,nb6_hi=0u,nb12_l4=1u,nb12_hi=0u;u32 nlo2_l4=1u,nlo2_hi=0u,nlo1_l4=1u,nlo1_hi=0u;
for (u32 pair=0u;pair<P1_BLK_PAIRS&&(mode_recon||g_win_f12<P1_CAP_F12_BW);pair++){
u32 c0=(pair<<8u)|(sub<<4u)|blk|(((u32)win_lo&0x1FFu)<<23u);u32 c1=(u32)(win_lo>>9u);
u32 c2=(u32)(win_lo>>41u)|((u32)win_hi<<23u);u32 c3=((u32)(win_hi>>9u))&0x7FFFFFFFu;
blk16_t cb=chacha20_ctr_block(c0,c1,c2,c3);
for (u32 half=0u;half<2u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);half++){
krey32_t ks=half?krey32_init_val(cb.w[8],cb.w[9],cb.w[10],cb.w[11],cb.w[12],cb.w[13],cb.w[14],cb.w[15])
:krey32_init_val(cb.w[0],cb.w[1],cb.w[2],cb.w[3],cb.w[4],cb.w[5],cb.w[6],cb.w[7]);
for (u32 idx=0u;idx<P1_KREY_OUTERS&&(mode_recon||g_win_f12<P1_CAP_F12_BW);idx++){
u32 z0=0u,z1=0u,z2=0u,z3=0u;
for (u32 kr=0u;kr<4u;kr++){ z0=z1;z1=z2;z2=z3;z3=krey32_step(&ks);}
u32 z4=krey32_step20(&ks);p1_outer_t o=unpack_outer_148b(z0,z1,z2,z3,z4);
u32 A15=o.A15,AL14=o.AL14,AR14=o.AR14,EL15=o.EL15,ER15=o.ER15;
u32 EL14=o.EL14,ER14=o.ER14,ER13=o.ER13,EL13=o.EL13,AL13=o.AL13,AR13=o.AR13;
u32 a16s=A16_M-S0(A15);u32 xL14_13=AL14^AL13,xR14_13=AR14^AR13;
u32 T16aL=a16s-(((A15^AL14)&xL14_13)^AL14),T16aRp=a16s-(((A15^AR14)&xR14_13)^AR14);u32 T16aR=T16aRp^B31_DK;
u32 AL12=E16_M-T16aL,AR12=E16_M-T16aRp;u32 xL13_12=AL13^AL12,xR13_12=AR13^AR12;
u32 T1_15_L=A15-(S0(AL14)+((xL14_13&xL13_12)^AL13)),T1_15_R=A15-(S0(AR14)+((xR14_13&xR13_12)^AR13));
u32 AL11=EL15-T1_15_L,AR11=ER15-T1_15_R;u32 xL12_11=AL12^AL11,xR12_11=AR12^AR11;
u32 AL10=(EL14-AL14)+S0(AL13)+((xL13_12&xL12_11)^AL12),AR10=(ER14-AR14)+S0(AR13)+((xR13_12&xR12_11)^AR12);
u32 xL11_10=AL11^AL10,xR11_10=AR11^AR10;u32 T1_14_L=EL14-AL10,T1_14_R=ER14-AR10;
u32 EL11=0u,ER11=0u,AL7=0u,AR7=0u,EL10=0u,ER10=0u,AL6=0u,AR6=0u,xL7_6=0u,xR7_6=0u,EL9_b1=0u,ER9_b1=0u,brhs=0u,ca1=0u,ca2=0u;
u32 s_a[8]={2u,0x80u,0x80u,0x80u,0x80u,0x80u,0x80u,0x80u};
u32 t0_a[16]={0u},cr4_a[16]={0u},s4_a[16]={0x80u,0x80u,0x80u,0x80u,0x80u,0x80u,0x80u,0x80u,0x80u,0x80u,0x80u,0x80u,0x80u,0x80u,0x80u,0x80u};
u32 ME=0x03FFFFFFu,MA=0x007FFFFFu,MV=1u;
for (u32 stg=0u;stg<5u;stg++){
u32 EL12=((T16aL-CH(EL15,EL14,EL13))-S1(EL15))&ME,ER12=((T16aR-CH(ER15,ER14,ER13))-S1(ER15))&ME;
EL11=(T1_15_L-(KW15L+S1(EL14))-CH(EL14,EL13,EL12))&ME;ER11=(T1_15_R-(KW15R+S1(ER14))-CH(ER14,ER13,ER12))&ME;
u32 T1_13_L=(AL13-(S0(AL12)+((xL12_11&xL11_10)^AL11)))&MA,T1_13_R=(AR13-(S0(AR12)+((xR12_11&xR11_10)^AR11)))&MA;
u32 AL9=(EL13-T1_13_L)&MA,AR9=(ER13-T1_13_R)&MA;
u32 T1_12_L=(AL12-(S0(AL11)+((xL11_10&(AL10^AL9))^AL10)))&MA,T1_12_R=(AR12-(S0(AR11)+((xR11_10&(AR10^AR9))^AR10)))&MA;
u32 AL8=(EL12-T1_12_L)&MA,AR8=(ER12-T1_12_R)&MA;
u32 T1_11_L=(AL11-(S0(AL10)+(((AL10^AL9)&(AL9^AL8))^AL9)))&MA,T1_11_R=(AR11-(S0(AR10)+(((AR10^AR9)&(AR9^AR8))^AR9)))&MA;
AL7=(EL11-T1_11_L)&MA;AR7=(ER11-T1_11_R)&MA;
EL10=(T1_14_L-(KW14L+S1(EL13))-CH(EL13,EL12,EL11))&MV;ER10=(T1_14_R-(KW14R+S1(ER13))-CH(ER13,ER12,ER11))&MV;
EL9_b1=(T1_13_L-(SHA256_K40_13-1u)-S1(EL12)-CH(EL12,EL11,EL10))&MV;ER9_b1=(T1_13_R-KW13RM1-S1(ER12)-CH(ER12,ER11,ER10))&MV;
u32 T1_10_L=(AL10-(S0(AL9)+(((AL9^AL8)&(AL8^AL7))^AL8)))&MV,T1_10_R=(AR10-(S0(AR9)+(((AR9^AR8)&(AR8^AR7))^AR8)))&MV;
AL6=(EL10-T1_10_L)&MV;AR6=(ER10-T1_10_R)&MV;xL7_6=(AL7^AL6)&MV;xR7_6=(AR7^AR6)&MV;
u32 T1_9_L=(AL9-(S0(AL8)+(((AL8^AL7)&xL7_6)^AL7)))&MV,T1_9_R=(AR9-(S0(AR8)+(((AR8^AR7)&xR7_6)^AR7)))&MV;
brhs=(0u-T1_12_R+S1(ER11)+T1_12_L-S1(EL11)+AR8-S0(AR7)-AL8+S0(AL7))&MV;
ca1=(ER9_b1-T1_9_R)&MV;ca2=(EL9_b1-T1_9_L)&MV;
ME=(stg==3u)?0x7FFFFFFFu:((ME<<1u)|1u);MA=(stg==3u)?0x0FFFFFFFu:((MA<<1u)|1u);MV=(stg==3u)?0x0000003Fu:((MV<<1u)|1u);
if(stg<=2u){
u32 n_in=(stg==0u)?1u:((stg==1u)?2u:4u);u32 rc_b=(stg==2u)?1u:0u;
u32 ba1m=((AR7&AR6)>>stg)&1u,ba1x=(xR7_6>>stg)&1u,ba2m=((AL7&AL6)>>stg)&1u,ba2x=(xL7_6>>stg)&1u;
u32 be1b=((ER11&ER10)>>stg)&1u,be1e=((~ER11)>>stg)&1u,be2b=((EL11&EL10)>>stg)&1u,be2e=((~EL11)>>stg)&1u;
u32 bca1=(ca1>>stg)&1u,bca2=(ca2>>stg)&1u,bce1=(ER9_b1>>stg)&1u,bce2=(EL9_b1>>stg)&1u,brb=((brhs>>stg)&1u)^rc_b;
u32 n_a[8]={0x80u,0x80u,0x80u,0x80u,0x80u,0x80u,0x80u,0x80u};u32 any=0u;
for (u32 j=0u;j<n_in;j++){
u32 ps=s_a[j];if(ps&0x80u) continue;
if(stg>0u){ if(!mode_recon&&(nlo2_hi&P1_CAP_NLO2_HI)==P1_CAP_NLO2_HI) goto p1_next_tr; if(!mode_recon) LFSR4_TICK(nlo2_l4,nlo2_hi); }
for (u32 ub=0u;ub<2u;ub++){
u32 rv=eq13_step_u(ps,ba1m,ba1x,ba2m,ba2x,be1b,be1e,be2b,be2e,bca1,bca2,bce1,bce2,brb,ub);
n_a[(j<<1u)|ub]=rv;if(!(rv&0x80u)) any=1u;
}
}
for (u32 j=0u;j<8u;j++) s_a[j]=n_a[j];
if(!any) goto p1_next_tr;
if(!mode_recon){
if(stg==0u){ if((nb1_hi&P1_CAP_B1_HI)==P1_CAP_B1_HI) goto p1_next_tr;LFSR4_TICK(nb1_l4,nb1_hi); }
else if(stg==1u){ if((nb2_hi&P1_CAP_B2_HI)==P1_CAP_B2_HI) goto p1_next_tr;LFSR4_TICK(nb2_l4,nb2_hi); }
else { if((nb3_hi&P1_CAP_B3_HI)==P1_CAP_B3_HI) goto p1_next_tr;LFSR4_TICK(nb3_l4,nb3_hi); }
}
} else if(stg==3u){
/* b=3 parity-forces t0 (cr=0 -> ncr=(brhs[3]&t0))! Both wb=0,1 survive -> 8->16 states! */
u32 ba1m=((AR7&AR6)>>3u)&1u,ba1x=(xR7_6>>3u)&1u,ba2m=((AL7&AL6)>>3u)&1u,ba2x=(xL7_6>>3u)&1u;
u32 be1b=((ER11&ER10)>>3u)&1u,be1e=((~ER11)>>3u)&1u,be2b=((EL11&EL10)>>3u)&1u,be2e=((~EL11)>>3u)&1u;
u32 bca1=(ca1>>3u)&1u,bca2=(ca2>>3u)&1u,bce1=(ER9_b1>>3u)&1u,bce2=(EL9_b1>>3u)&1u,brh=(brhs>>3u)&1u;
for (u32 j=0u;j<8u;j++){
u32 ps=s_a[j];if(ps&0x80u) continue;
if(!mode_recon&&(nlo2_hi&P1_CAP_NLO2_HI)==P1_CAP_NLO2_HI) goto p1_next_tr;
if(!mode_recon) LFSR4_TICK(nlo2_l4,nlo2_hi);
for (u32 wb=0u;wb<2u;wb++){
u32 rcb=0u,ncr=0u;
u32 rv=eq13_step_force_rcb(ps,ba1m,ba1x,ba2m,ba2x,be1b,be1e,be2b,be2e,bca1,bca2,bce1,bce2,brh,0u,wb^1u,&rcb,&ncr);
u32 dst=(j<<1u)|wb;s4_a[dst]=rv;t0_a[dst]=rcb;cr4_a[dst]=ncr;
}
}
if(!mode_recon){ if((nb4_hi&P1_CAP_B4_HI)==P1_CAP_B4_HI) goto p1_next_tr;LFSR4_TICK(nb4_l4,nb4_hi); }
}
}
/* b=4..5 (MV=6b), then T6 at b=6, b=6..11, then T12 at b=12 -> eq13_s7_hi20_dfs! */
u32 have_t6=0u,have_t12=0u;
for (u32 k4=0u;k4<16u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);k4++){
u32 st4=s4_a[k4];if(st4&0x80u) continue;
u32 j3=k4>>1u,wb3=k4&1u,t0=t0_a[k4],cr4=cr4_a[k4];
u32 w04=(((j3>>2u)&1u)^1u)|((((j3>>1u)&1u)^1u)<<1u)|(((j3&1u)^1u)<<2u)|(wb3<<3u);
for (u32 wb4=0u;wb4<2u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);wb4++){
u32 sr4=((brhs>>4u)&1u)+(t0^1u)+cr4;
if(!mode_recon&&(nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
if(!mode_recon) LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st5=eq13_step_u(st4,((AR7&AR6)>>4u)&1u,(xR7_6>>4u)&1u,((AL7&AL6)>>4u)&1u,(xL7_6>>4u)&1u,
((ER11&ER10)>>4u)&1u,((~ER11)>>4u)&1u,((EL11&EL10)>>4u)&1u,((~EL11)>>4u)&1u,
(ca1>>4u)&1u,(ca2>>4u)&1u,(ER9_b1>>4u)&1u,(EL9_b1>>4u)&1u,sr4&1u,wb4^1u);
if(st5&0x80u) continue;
u32 cr5=sr4>>1u;
for (u32 wb5=0u;wb5<2u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);wb5++){
u32 sr5=((brhs>>5u)&1u)+t0+cr5;
if(!mode_recon&&(nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
if(!mode_recon) LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st6=eq13_step_u(st5,((AR7&AR6)>>5u)&1u,(xR7_6>>5u)&1u,((AL7&AL6)>>5u)&1u,(xL7_6>>5u)&1u,
((ER11&ER10)>>5u)&1u,((~ER11)>>5u)&1u,((EL11&EL10)>>5u)&1u,((~EL11)>>5u)&1u,
(ca1>>5u)&1u,(ca2>>5u)&1u,(ER9_b1>>5u)&1u,(EL9_b1>>5u)&1u,sr5&1u,wb5^1u);
if(st6&0x80u) continue;
u32 cr6=sr5>>1u,w06=w04|(wb4<<4u)|(wb5<<5u);
if(!have_t6){
if(!mode_recon){ if((nb6_hi&P1_CAP_B6_HI)==P1_CAP_B6_HI) goto p1_next_tr;LFSR4_TICK(nb6_l4,nb6_hi); }
g_eq13_ctx.i_A15=A15;g_eq13_ctx.i_AL14=AL14;g_eq13_ctx.i_EL15=EL15;g_eq13_ctx.i_EL14=EL14;g_eq13_ctx.i_ER13=ER13;g_eq13_ctx.i_AL13=AL13;
lazy_eval_full32_to_ctx();
g_eq13_ctx.win_lo=win_lo;g_eq13_ctx.win_hi=(u32)win_hi;g_eq13_ctx.d_mode=mode_recon;g_eq13_ctx.d_A0=A0_tgt;g_eq13_ctx.d_B0=B0_tgt;have_t6=1u;
}
u32 a1m=g_eq13_ctx.w.a1_mb,a1x=g_eq13_ctx.w.a1_mx,a2m=g_eq13_ctx.w.a2_mb,a2x=g_eq13_ctx.w.a2_mx;
u32 e1b=g_eq13_ctx.w.e1_cb,e1e=g_eq13_ctx.w.e1_ce,e2b=g_eq13_ctx.w.e2_cb,e2e=g_eq13_ctx.w.e2_ce;
u32 c1w=g_eq13_ctx.w.ca1,c2w=g_eq13_ctx.w.ca2,ce1w=g_eq13_ctx.w.ce1,ce2w=g_eq13_ctx.w.ce2,rw=g_eq13_ctx.w.rhs;
/* b=6: t1 parity-forced, wb6 free; b=7: w7=0, rc7=t1 */
for (u32 wb6=0u;wb6<2u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);wb6++){
u32 rcb6=0u,cr7=0u;
if(!mode_recon&&(nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
if(!mode_recon) LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st7=eq13_step_force_rcb(st6,(a1m>>6u)&1u,(a1x>>6u)&1u,(a2m>>6u)&1u,(a2x>>6u)&1u,(e1b>>6u)&1u,(e1e>>6u)&1u,(e2b>>6u)&1u,(e2e>>6u)&1u,(c1w>>6u)&1u,(c2w>>6u)&1u,(ce1w>>6u)&1u,(ce2w>>6u)&1u,(rw>>6u)&1u,cr6,wb6^1u,&rcb6,&cr7);
u32 t1=rcb6^1u;
u32 sr7=((rw>>7u)&1u)+t1+cr7;
if(!mode_recon&&(nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
if(!mode_recon) LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st8=eq13_step_u(st7,(a1m>>7u)&1u,(a1x>>7u)&1u,(a2m>>7u)&1u,(a2x>>7u)&1u,(e1b>>7u)&1u,(e1e>>7u)&1u,(e2b>>7u)&1u,(e2e>>7u)&1u,(c1w>>7u)&1u,(c2w>>7u)&1u,(ce1w>>7u)&1u,(ce2w>>7u)&1u,sr7&1u,1u);
if(st8&0x80u) continue;
u32 cr8=sr7>>1u;
/* b=8: wb8 free, rc8=1; b=9: w9=0, rc9=1 */
for (u32 wb8=0u;wb8<2u&&(mode_recon||g_win_f12<P1_CAP_F12_BW);wb8++){
u32 sr8=((rw>>8u)&1u)+1u+cr8;
if(!mode_recon&&(nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
if(!mode_recon) LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st9=eq13_step_u(st8,(a1m>>8u)&1u,(a1x>>8u)&1u,(a2m>>8u)&1u,(a2x>>8u)&1u,(e1b>>8u)&1u,(e1e>>8u)&1u,(e2b>>8u)&1u,(e2e>>8u)&1u,(c1w>>8u)&1u,(c2w>>8u)&1u,(ce1w>>8u)&1u,(ce2w>>8u)&1u,sr8&1u,wb8^1u);
if(st9&0x80u) continue;
u32 cr9=sr8>>1u,sr9=((rw>>9u)&1u)+1u+cr9;
if(!mode_recon&&(nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
if(!mode_recon) LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st10=eq13_step_u(st9,(a1m>>9u)&1u,(a1x>>9u)&1u,(a2m>>9u)&1u,(a2x>>9u)&1u,(e1b>>9u)&1u,(e1e>>9u)&1u,(e2b>>9u)&1u,(e2e>>9u)&1u,(c1w>>9u)&1u,(c2w>>9u)&1u,(ce1w>>9u)&1u,(ce2w>>9u)&1u,sr9&1u,1u);
if(st10&0x80u) continue;
u32 cr10=sr9>>1u,rcb10=0u,cr11=0u;
/* b=10: w10=0, t2 parity-forced; b=11: w11=0, rc11=t2^1 */
if(!mode_recon&&(nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
if(!mode_recon) LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st11=eq13_step_force_rcb(st10,(a1m>>10u)&1u,(a1x>>10u)&1u,(a2m>>10u)&1u,(a2x>>10u)&1u,(e1b>>10u)&1u,(e1e>>10u)&1u,(e2b>>10u)&1u,(e2e>>10u)&1u,(c1w>>10u)&1u,(c2w>>10u)&1u,(ce1w>>10u)&1u,(ce2w>>10u)&1u,(rw>>10u)&1u,cr10,1u,&rcb10,&cr11);
u32 t2=rcb10^1u,sr11=((rw>>11u)&1u)+(t2^1u)+cr11;
if(!mode_recon&&(nlo1_hi&P1_CAP_NLO1_HI)==P1_CAP_NLO1_HI) goto p1_next_tr;
if(!mode_recon) LFSR8_TICK(nlo1_l4,nlo1_hi);
u32 st12=eq13_step_u(st11,(a1m>>11u)&1u,(a1x>>11u)&1u,(a2m>>11u)&1u,(a2x>>11u)&1u,(e1b>>11u)&1u,(e1e>>11u)&1u,(e2b>>11u)&1u,(e2e>>11u)&1u,(c1w>>11u)&1u,(c2w>>11u)&1u,(ce1w>>11u)&1u,(ce2w>>11u)&1u,sr11&1u,1u);
if(st12&0x80u) continue;
if(!have_t12){
if(!mode_recon){ if((nb12_hi&P1_CAP_B12_HI)==P1_CAP_B12_HI) goto p1_next_tr;LFSR4_TICK(nb12_l4,nb12_hi); }
have_t12=1u;
}
g_eq13_ctx.d_st12=st12;g_eq13_ctx.d_cr12=sr11>>1u;g_eq13_ctx.d_wlo12=w06|(wb6<<6u)|(wb8<<8u);g_eq13_ctx.d_t12=t0|(t1<<1u)|(t2<<2u);
if(eq13_s7_hi20_dfs()) return 1u;
}
}
}
}
}
p1_next_tr: ;
}
}
}
}
}
return 0u;
}
LOCAL_NOINLINE u32 reconstruct_and_confirm_core(blk16_t b0,state8_t cv1,u32 core_idx){
if(core_idx>=R40_MAX_CORES) return 0u;
core128_t pk=rd_core_pay(core_idx);
u64 win_lo=(u64)pk.p0|((u64)pk.p1<<32u);u64 win_hi=(u64)(pk.p3>>28u);
g_recon_b0=b0;g_recon_cv1=cv1;g_recon_tmp.ok=0u;
return phase1_run_window(win_hi,win_lo,1u,cv1.w[0],cv1.w[1]);
}
typedef struct { u32 fc0,ci0,hi0,fc1,ci1,hi1;} a32_core2_t;
typedef struct { u32 fd0,bi0,fd1,bi1,fd2,bi2;} a32_draw3_t;
LOCAL_NOINLINE u32 a32_check_draw_vs_2cores(blk16_t b0,u32 w15_val,u32 ch,a32_core2_t c2){
if(g_macro_a32>=R40_CAP_A32_MACRO) return 0u;
state8_t iv={{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};
b0.w[15]=w15_val;state8_t cv1=compress40_reg(iv,b0);
u32 d_a39=cv1.w[0]-SHA256_IV_0;
for (u32 slot=0u;slot<2u;slot++){
u32 fc=slot?c2.fc1:c2.fc0,ci=slot?c2.ci1:c2.ci0;
if(fc){
if(g_macro_a32>=R40_CAP_A32_MACRO) return 0u;
g_macro_a32++;u32 gidx=(ch<<12u)|ci;
/* Full 64-bit collision check: a38[31:0] already matched (a38[31:28]==0 + 28b key); compare all 32b of a39! */
if(rd_c_pay2(gidx)==d_a39&&g_macro_g1<R40_CAP_G1_MACRO){
g_macro_g1++;
if(reconstruct_and_confirm_core(b0,cv1,gidx)) return 1u;
}
}
}
return 0u;
}
LOCAL_NOINLINE a32_draw3_t a32_find_draws(u32 k28){
u32 tgt=k28<<1u;a32_draw3_t d3={0u,0u,0u,0u,0u,0u};
for (u32 i=0u;i<R40_WIN_CHUNK_D;i++){
if(g_draw_k[i]==tgt){
u32 bi=(u32)g_draw_bi[i];
if(!d3.fd0){ d3.fd0=1u;d3.bi0=bi; }
else if(!d3.fd1){ d3.fd1=1u;d3.bi1=bi; }
else if(!d3.fd2){ d3.fd2=1u;d3.bi2=bi; }
}
}
return d3;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch0(u32 k28){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[0u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k28)|(u32)((bk.v[1]&P1_A38_MASK)==k28)|(u32)((bk.v[2]&P1_A38_MASK)==k28)|(u32)((bk.v[3]&P1_A38_MASK)==k28)|(u32)((bk.v[4]&P1_A38_MASK)==k28)|(u32)((bk.v[5]&P1_A38_MASK)==k28)|(u32)((bk.v[6]&P1_A38_MASK)==k28)|(u32)((bk.v[7]&P1_A38_MASK)==k28);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k28){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>28u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>28u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch1(u32 k28){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[512u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k28)|(u32)((bk.v[1]&P1_A38_MASK)==k28)|(u32)((bk.v[2]&P1_A38_MASK)==k28)|(u32)((bk.v[3]&P1_A38_MASK)==k28)|(u32)((bk.v[4]&P1_A38_MASK)==k28)|(u32)((bk.v[5]&P1_A38_MASK)==k28)|(u32)((bk.v[6]&P1_A38_MASK)==k28)|(u32)((bk.v[7]&P1_A38_MASK)==k28);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k28){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>28u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>28u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch2(u32 k28){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[1024u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k28)|(u32)((bk.v[1]&P1_A38_MASK)==k28)|(u32)((bk.v[2]&P1_A38_MASK)==k28)|(u32)((bk.v[3]&P1_A38_MASK)==k28)|(u32)((bk.v[4]&P1_A38_MASK)==k28)|(u32)((bk.v[5]&P1_A38_MASK)==k28)|(u32)((bk.v[6]&P1_A38_MASK)==k28)|(u32)((bk.v[7]&P1_A38_MASK)==k28);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k28){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>28u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>28u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch3(u32 k28){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[1536u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k28)|(u32)((bk.v[1]&P1_A38_MASK)==k28)|(u32)((bk.v[2]&P1_A38_MASK)==k28)|(u32)((bk.v[3]&P1_A38_MASK)==k28)|(u32)((bk.v[4]&P1_A38_MASK)==k28)|(u32)((bk.v[5]&P1_A38_MASK)==k28)|(u32)((bk.v[6]&P1_A38_MASK)==k28)|(u32)((bk.v[7]&P1_A38_MASK)==k28);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k28){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>28u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>28u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch4(u32 k28){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[2048u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k28)|(u32)((bk.v[1]&P1_A38_MASK)==k28)|(u32)((bk.v[2]&P1_A38_MASK)==k28)|(u32)((bk.v[3]&P1_A38_MASK)==k28)|(u32)((bk.v[4]&P1_A38_MASK)==k28)|(u32)((bk.v[5]&P1_A38_MASK)==k28)|(u32)((bk.v[6]&P1_A38_MASK)==k28)|(u32)((bk.v[7]&P1_A38_MASK)==k28);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k28){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>28u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>28u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch5(u32 k28){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[2560u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k28)|(u32)((bk.v[1]&P1_A38_MASK)==k28)|(u32)((bk.v[2]&P1_A38_MASK)==k28)|(u32)((bk.v[3]&P1_A38_MASK)==k28)|(u32)((bk.v[4]&P1_A38_MASK)==k28)|(u32)((bk.v[5]&P1_A38_MASK)==k28)|(u32)((bk.v[6]&P1_A38_MASK)==k28)|(u32)((bk.v[7]&P1_A38_MASK)==k28);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k28){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>28u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>28u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch6(u32 k28){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[3072u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k28)|(u32)((bk.v[1]&P1_A38_MASK)==k28)|(u32)((bk.v[2]&P1_A38_MASK)==k28)|(u32)((bk.v[3]&P1_A38_MASK)==k28)|(u32)((bk.v[4]&P1_A38_MASK)==k28)|(u32)((bk.v[5]&P1_A38_MASK)==k28)|(u32)((bk.v[6]&P1_A38_MASK)==k28)|(u32)((bk.v[7]&P1_A38_MASK)==k28);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k28){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>28u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>28u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch7(u32 k28){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[3584u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k28)|(u32)((bk.v[1]&P1_A38_MASK)==k28)|(u32)((bk.v[2]&P1_A38_MASK)==k28)|(u32)((bk.v[3]&P1_A38_MASK)==k28)|(u32)((bk.v[4]&P1_A38_MASK)==k28)|(u32)((bk.v[5]&P1_A38_MASK)==k28)|(u32)((bk.v[6]&P1_A38_MASK)==k28)|(u32)((bk.v[7]&P1_A38_MASK)==k28);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k28){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>28u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>28u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch8(u32 k28){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[4096u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k28)|(u32)((bk.v[1]&P1_A38_MASK)==k28)|(u32)((bk.v[2]&P1_A38_MASK)==k28)|(u32)((bk.v[3]&P1_A38_MASK)==k28)|(u32)((bk.v[4]&P1_A38_MASK)==k28)|(u32)((bk.v[5]&P1_A38_MASK)==k28)|(u32)((bk.v[6]&P1_A38_MASK)==k28)|(u32)((bk.v[7]&P1_A38_MASK)==k28);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k28){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>28u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>28u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch9(u32 k28){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[4608u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k28)|(u32)((bk.v[1]&P1_A38_MASK)==k28)|(u32)((bk.v[2]&P1_A38_MASK)==k28)|(u32)((bk.v[3]&P1_A38_MASK)==k28)|(u32)((bk.v[4]&P1_A38_MASK)==k28)|(u32)((bk.v[5]&P1_A38_MASK)==k28)|(u32)((bk.v[6]&P1_A38_MASK)==k28)|(u32)((bk.v[7]&P1_A38_MASK)==k28);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k28){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>28u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>28u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch10(u32 k28){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[5120u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k28)|(u32)((bk.v[1]&P1_A38_MASK)==k28)|(u32)((bk.v[2]&P1_A38_MASK)==k28)|(u32)((bk.v[3]&P1_A38_MASK)==k28)|(u32)((bk.v[4]&P1_A38_MASK)==k28)|(u32)((bk.v[5]&P1_A38_MASK)==k28)|(u32)((bk.v[6]&P1_A38_MASK)==k28)|(u32)((bk.v[7]&P1_A38_MASK)==k28);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k28){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>28u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>28u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch11(u32 k28){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[5632u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k28)|(u32)((bk.v[1]&P1_A38_MASK)==k28)|(u32)((bk.v[2]&P1_A38_MASK)==k28)|(u32)((bk.v[3]&P1_A38_MASK)==k28)|(u32)((bk.v[4]&P1_A38_MASK)==k28)|(u32)((bk.v[5]&P1_A38_MASK)==k28)|(u32)((bk.v[6]&P1_A38_MASK)==k28)|(u32)((bk.v[7]&P1_A38_MASK)==k28);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k28){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>28u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>28u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch12(u32 k28){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[6144u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k28)|(u32)((bk.v[1]&P1_A38_MASK)==k28)|(u32)((bk.v[2]&P1_A38_MASK)==k28)|(u32)((bk.v[3]&P1_A38_MASK)==k28)|(u32)((bk.v[4]&P1_A38_MASK)==k28)|(u32)((bk.v[5]&P1_A38_MASK)==k28)|(u32)((bk.v[6]&P1_A38_MASK)==k28)|(u32)((bk.v[7]&P1_A38_MASK)==k28);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k28){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>28u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>28u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch13(u32 k28){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[6656u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k28)|(u32)((bk.v[1]&P1_A38_MASK)==k28)|(u32)((bk.v[2]&P1_A38_MASK)==k28)|(u32)((bk.v[3]&P1_A38_MASK)==k28)|(u32)((bk.v[4]&P1_A38_MASK)==k28)|(u32)((bk.v[5]&P1_A38_MASK)==k28)|(u32)((bk.v[6]&P1_A38_MASK)==k28)|(u32)((bk.v[7]&P1_A38_MASK)==k28);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k28){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>28u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>28u;} }
}
}
}
return c2;
}
LOCAL_NOINLINE a32_core2_t a32_find_cores_ch14(u32 k28){
a32_core2_t c2={0u,0u,0u,0u,0u,0u};
for (u32 w=0u;w<512u;w++){
blk8_u32_t bk=g_pay3[7168u|w];
u32 mm=(u32)((bk.v[0]&P1_A38_MASK)==k28)|(u32)((bk.v[1]&P1_A38_MASK)==k28)|(u32)((bk.v[2]&P1_A38_MASK)==k28)|(u32)((bk.v[3]&P1_A38_MASK)==k28)|(u32)((bk.v[4]&P1_A38_MASK)==k28)|(u32)((bk.v[5]&P1_A38_MASK)==k28)|(u32)((bk.v[6]&P1_A38_MASK)==k28)|(u32)((bk.v[7]&P1_A38_MASK)==k28);
if(!c2.fc1&&mm){
u32 b0i=w<<3u,v0=bk.v[0],v1=bk.v[1],v2=bk.v[2],v3=bk.v[3],v4=bk.v[4],v5=bk.v[5],v6=bk.v[6],v7=bk.v[7];
for (u32 l=0u;l<8u;l++){
u32 _ka=v0;v0=v1;v1=v2;v2=v3;v3=v4;v4=v5;v5=v6;v6=v7;
if((_ka&P1_A38_MASK)==k28){ if(!c2.fc0){ c2.fc0=1u;c2.ci0=b0i|l;c2.hi0=_ka>>28u;} else if(!c2.fc1){ c2.fc1=1u;c2.ci1=b0i|l;c2.hi1=_ka>>28u;} }
}
}
}
return c2;
}

LOCAL_NOINLINE u32 a32_verify_pair(blk16_t b0,u32 batch_off,u32 ch,a32_draw3_t d3,a32_core2_t c2){
if(!d3.fd0||!c2.fc0) return 0u;
for (u32 s=0u;s<3u;s++){
u32 fd=(s==0u)?d3.fd0:((s==1u)?d3.fd1:d3.fd2);u32 bi=(s==0u)?d3.bi0:((s==1u)?d3.bi1:d3.bi2);
if(fd&&a32_check_draw_vs_2cores(b0,batch_off|((bi&0x7FC0u)<<11u)|((bi&0x3Fu)<<26u),ch,c2)) return 1u;
}
return 0u;
}
/* Batcher odd-even mergesort on 4,096 (g_buf[u32], g_draw_bi[u16]) pairs + merge(4096, 2560) using aliased g_buf[6656] */
#define CE_DRAW_ASC(a, b) do { \
u32 _ka=g_buf[(a)],_kb=g_buf[(b)];u16 _ba=g_draw_bi[(a)],_bb=g_draw_bi[(b)];\
u32 _sw=(u32)(_kb<_ka);\
g_buf[(a)]=_sw?_kb:_ka;g_buf[(b)]=_sw?_ka:_kb;\
g_draw_bi[(a)]=_sw?_bb:_ba;g_draw_bi[(b)]=_sw?_ba:_bb;\
} while(0)
#define CE_MRG_ASC(a, b) do { \
u32 _ka=g_buf[(a)],_kb=g_buf[(b)];\
u32 _lo=(_ka<_kb)?_ka:_kb,_hi=(_ka<_kb)?_kb:_ka;\
g_buf[(a)]=_lo;g_buf[(b)]=_hi;\
} while(0)
LOCAL_NOINLINE void oddeven_sort_4096_draws_asc(void){
for (u32 p=1u;p<R40_DRAW_SLOTS;p<<=1u){
u32 blk=p<<1u;
for (u32 g=0u;g<R40_DRAW_SLOTS;g+=blk){
u32 t=0u;
for (;t+8u<=p;t+=8u){
CE_DRAW_ASC(g+t,g+t+p);CE_DRAW_ASC(g+t+1u,g+t+p+1u);CE_DRAW_ASC(g+t+2u,g+t+p+2u);CE_DRAW_ASC(g+t+3u,g+t+p+3u);
CE_DRAW_ASC(g+t+4u,g+t+p+4u);CE_DRAW_ASC(g+t+5u,g+t+p+5u);CE_DRAW_ASC(g+t+6u,g+t+p+6u);CE_DRAW_ASC(g+t+7u,g+t+p+7u);
}
for (;t<p;t++){ CE_DRAW_ASC(g+t,g+t+p); }
}
for (u32 k=p>>1u;k>0u;k>>=1u){
u32 lim=blk-k,step=k<<1u;
for (u32 g=0u;g<R40_DRAW_SLOTS;g+=blk){
for (u32 s=k;s<lim;s+=step){
u32 t=0u;
for (;t+8u<=k;t+=8u){
CE_DRAW_ASC(g+s+t,g+s+t+k);CE_DRAW_ASC(g+s+t+1u,g+s+t+k+1u);CE_DRAW_ASC(g+s+t+2u,g+s+t+k+2u);CE_DRAW_ASC(g+s+t+3u,g+s+t+k+3u);
CE_DRAW_ASC(g+s+t+4u,g+s+t+k+4u);CE_DRAW_ASC(g+s+t+5u,g+s+t+k+5u);CE_DRAW_ASC(g+s+t+6u,g+s+t+k+6u);CE_DRAW_ASC(g+s+t+7u,g+s+t+k+7u);
}
for (;t<k;t++){ CE_DRAW_ASC(g+s+t,g+s+t+k); }
}
}
}
}
}
LOCAL_NOINLINE void oddeven_merge_4096_2560_asc(void){
for (u32 t=0u;t<R40_WIN_CHUNK_D;t+=8u){
CE_MRG_ASC(t,t+4096u);CE_MRG_ASC(t+1u,t+4097u);CE_MRG_ASC(t+2u,t+4098u);CE_MRG_ASC(t+3u,t+4099u);
CE_MRG_ASC(t+4u,t+4100u);CE_MRG_ASC(t+5u,t+4101u);CE_MRG_ASC(t+6u,t+4102u);CE_MRG_ASC(t+7u,t+4103u);
}
for (u32 k=2048u;k>0u;k>>=1u){
u32 lim=R40_MRG_ACTIVE-k,step=k<<1u;
for (u32 s=k;s<lim;s+=step){
u32 max_t=((s+k)<=lim)?k:(lim-s),t=0u;
for (;t+8u<=max_t;t+=8u){
CE_MRG_ASC(s+t,s+t+k);CE_MRG_ASC(s+t+1u,s+t+k+1u);CE_MRG_ASC(s+t+2u,s+t+k+2u);CE_MRG_ASC(s+t+3u,s+t+k+3u);
CE_MRG_ASC(s+t+4u,s+t+k+4u);CE_MRG_ASC(s+t+5u,s+t+k+5u);CE_MRG_ASC(s+t+6u,s+t+k+6u);CE_MRG_ASC(s+t+7u,s+t+k+7u);
}
for (;t<max_t;t++){ CE_MRG_ASC(s+t,s+t+k); }
}
}
}
#undef CE_MRG_ASC
#undef CE_DRAW_ASC
LOCAL_NOINLINE void save_draw_2560(void){
for (u32 i=0u;i<R40_WIN_CHUNK_D;i+=8u){
g_draw_k[i]=g_buf[i];g_draw_k[i+1u]=g_buf[i+1u];g_draw_k[i+2u]=g_buf[i+2u];g_draw_k[i+3u]=g_buf[i+3u];
g_draw_k[i+4u]=g_buf[i+4u];g_draw_k[i+5u]=g_buf[i+5u];g_draw_k[i+6u]=g_buf[i+6u];g_draw_k[i+7u]=g_buf[i+7u];
}
}
LOCAL_NOINLINE void copy_draw_2560(void){
for (u32 i=0u;i<R40_WIN_CHUNK_D;i+=8u){
g_buf[4096u+i]=g_draw_k[i];g_buf[4097u+i]=g_draw_k[i+1u];g_buf[4098u+i]=g_draw_k[i+2u];g_buf[4099u+i]=g_draw_k[i+3u];
g_buf[4100u+i]=g_draw_k[i+4u];g_buf[4101u+i]=g_draw_k[i+5u];g_buf[4102u+i]=g_draw_k[i+6u];g_buf[4103u+i]=g_draw_k[i+7u];
}
}
LOCAL_NOINLINE void copy_sub_128(u32 sb){
u32 base=sb<<7u;
for (u32 j=0u;j<R40_SUB_CAP;j+=8u){
g_buf[base+j]=g_sub_k[j];g_draw_bi[base+j]=g_sub_bi[j];
g_buf[base+j+1u]=g_sub_k[j+1u];g_draw_bi[base+j+1u]=g_sub_bi[j+1u];
g_buf[base+j+2u]=g_sub_k[j+2u];g_draw_bi[base+j+2u]=g_sub_bi[j+2u];
g_buf[base+j+3u]=g_sub_k[j+3u];g_draw_bi[base+j+3u]=g_sub_bi[j+3u];
g_buf[base+j+4u]=g_sub_k[j+4u];g_draw_bi[base+j+4u]=g_sub_bi[j+4u];
g_buf[base+j+5u]=g_sub_k[j+5u];g_draw_bi[base+j+5u]=g_sub_bi[j+5u];
g_buf[base+j+6u]=g_sub_k[j+6u];g_draw_bi[base+j+6u]=g_sub_bi[j+6u];
g_buf[base+j+7u]=g_sub_k[j+7u];g_draw_bi[base+j+7u]=g_sub_bi[j+7u];
}
}
#define ADJ_OR(idx) ((u32)((g_buf[(idx)] ^ g_buf[(idx) + 1u]) == 1u))
#define ADJ_OR8(p) (ADJ_OR((p)+0u) | ADJ_OR((p)+1u) | ADJ_OR((p)+2u) | ADJ_OR((p)+3u) | ADJ_OR((p)+4u) | ADJ_OR((p)+5u) | ADJ_OR((p)+6u) | ADJ_OR((p)+7u))
LOCAL_NOINLINE u32 find_next_a32_hit(u32 start_q){
u32 p=start_q&~63u;
if(start_q>p){
for (u32 q=start_q;q<p+64u&&q<R40_MRG_ACTIVE-1u;q++){ if((g_buf[q]^g_buf[q+1u])==1u) return q; }
p+=64u;
}
for (;p+64u<=R40_MRG_ACTIVE-1u;p+=64u){
u32 hit=ADJ_OR8(p)|ADJ_OR8(p+8u)|ADJ_OR8(p+16u)|ADJ_OR8(p+24u)|ADJ_OR8(p+32u)|ADJ_OR8(p+40u)|ADJ_OR8(p+48u)|ADJ_OR8(p+56u);
if(hit){ for (u32 q=p;q<p+64u;q++) if((g_buf[q]^g_buf[q+1u])==1u) return q; }
}
for (u32 q=(p>start_q?p:start_q);q<R40_MRG_ACTIVE-1u;q++){ if((g_buf[q]^g_buf[q+1u])==1u) return q; }
return R40_MRG_ACTIVE;
}
#undef ADJ_OR8
#undef ADJ_OR
#define COPY_CORE8(OFF, W_IDX) do { \
blk8_u32_t _ka0=g_pay3[(OFF)|(W_IDX)];u32 _o=(W_IDX)<<3u;\
g_buf[_o+0u]=((_ka0.v[0]&P1_A38_MASK)<<1u)|1u;g_buf[_o+1u]=((_ka0.v[1]&P1_A38_MASK)<<1u)|1u;\
g_buf[_o+2u]=((_ka0.v[2]&P1_A38_MASK)<<1u)|1u;g_buf[_o+3u]=((_ka0.v[3]&P1_A38_MASK)<<1u)|1u;\
g_buf[_o+4u]=((_ka0.v[4]&P1_A38_MASK)<<1u)|1u;g_buf[_o+5u]=((_ka0.v[5]&P1_A38_MASK)<<1u)|1u;\
g_buf[_o+6u]=((_ka0.v[6]&P1_A38_MASK)<<1u)|1u;g_buf[_o+7u]=((_ka0.v[7]&P1_A38_MASK)<<1u)|1u;\
} while(0)
LOCAL_NOINLINE u32 run_chunk_ch0(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(0u,w); }
copy_draw_2560();oddeven_merge_4096_2560_asc();u32 q=0u;
while(g_macro_a32<R40_CAP_A32_MACRO){
q=find_next_a32_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a32++;u32 k28=g_buf[q]>>1u;a32_draw3_t d3=a32_find_draws(k28);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch0(k28);if(a32_verify_pair(b0,batch_off,0u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch1(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(512u,w); }
copy_draw_2560();oddeven_merge_4096_2560_asc();u32 q=0u;
while(g_macro_a32<R40_CAP_A32_MACRO){
q=find_next_a32_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a32++;u32 k28=g_buf[q]>>1u;a32_draw3_t d3=a32_find_draws(k28);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch1(k28);if(a32_verify_pair(b0,batch_off,1u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch2(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(1024u,w); }
copy_draw_2560();oddeven_merge_4096_2560_asc();u32 q=0u;
while(g_macro_a32<R40_CAP_A32_MACRO){
q=find_next_a32_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a32++;u32 k28=g_buf[q]>>1u;a32_draw3_t d3=a32_find_draws(k28);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch2(k28);if(a32_verify_pair(b0,batch_off,2u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch3(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(1536u,w); }
copy_draw_2560();oddeven_merge_4096_2560_asc();u32 q=0u;
while(g_macro_a32<R40_CAP_A32_MACRO){
q=find_next_a32_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a32++;u32 k28=g_buf[q]>>1u;a32_draw3_t d3=a32_find_draws(k28);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch3(k28);if(a32_verify_pair(b0,batch_off,3u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch4(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(2048u,w); }
copy_draw_2560();oddeven_merge_4096_2560_asc();u32 q=0u;
while(g_macro_a32<R40_CAP_A32_MACRO){
q=find_next_a32_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a32++;u32 k28=g_buf[q]>>1u;a32_draw3_t d3=a32_find_draws(k28);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch4(k28);if(a32_verify_pair(b0,batch_off,4u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch5(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(2560u,w); }
copy_draw_2560();oddeven_merge_4096_2560_asc();u32 q=0u;
while(g_macro_a32<R40_CAP_A32_MACRO){
q=find_next_a32_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a32++;u32 k28=g_buf[q]>>1u;a32_draw3_t d3=a32_find_draws(k28);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch5(k28);if(a32_verify_pair(b0,batch_off,5u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch6(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(3072u,w); }
copy_draw_2560();oddeven_merge_4096_2560_asc();u32 q=0u;
while(g_macro_a32<R40_CAP_A32_MACRO){
q=find_next_a32_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a32++;u32 k28=g_buf[q]>>1u;a32_draw3_t d3=a32_find_draws(k28);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch6(k28);if(a32_verify_pair(b0,batch_off,6u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch7(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(3584u,w); }
copy_draw_2560();oddeven_merge_4096_2560_asc();u32 q=0u;
while(g_macro_a32<R40_CAP_A32_MACRO){
q=find_next_a32_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a32++;u32 k28=g_buf[q]>>1u;a32_draw3_t d3=a32_find_draws(k28);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch7(k28);if(a32_verify_pair(b0,batch_off,7u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch8(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(4096u,w); }
copy_draw_2560();oddeven_merge_4096_2560_asc();u32 q=0u;
while(g_macro_a32<R40_CAP_A32_MACRO){
q=find_next_a32_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a32++;u32 k28=g_buf[q]>>1u;a32_draw3_t d3=a32_find_draws(k28);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch8(k28);if(a32_verify_pair(b0,batch_off,8u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch9(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(4608u,w); }
copy_draw_2560();oddeven_merge_4096_2560_asc();u32 q=0u;
while(g_macro_a32<R40_CAP_A32_MACRO){
q=find_next_a32_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a32++;u32 k28=g_buf[q]>>1u;a32_draw3_t d3=a32_find_draws(k28);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch9(k28);if(a32_verify_pair(b0,batch_off,9u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch10(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(5120u,w); }
copy_draw_2560();oddeven_merge_4096_2560_asc();u32 q=0u;
while(g_macro_a32<R40_CAP_A32_MACRO){
q=find_next_a32_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a32++;u32 k28=g_buf[q]>>1u;a32_draw3_t d3=a32_find_draws(k28);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch10(k28);if(a32_verify_pair(b0,batch_off,10u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch11(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(5632u,w); }
copy_draw_2560();oddeven_merge_4096_2560_asc();u32 q=0u;
while(g_macro_a32<R40_CAP_A32_MACRO){
q=find_next_a32_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a32++;u32 k28=g_buf[q]>>1u;a32_draw3_t d3=a32_find_draws(k28);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch11(k28);if(a32_verify_pair(b0,batch_off,11u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch12(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(6144u,w); }
copy_draw_2560();oddeven_merge_4096_2560_asc();u32 q=0u;
while(g_macro_a32<R40_CAP_A32_MACRO){
q=find_next_a32_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a32++;u32 k28=g_buf[q]>>1u;a32_draw3_t d3=a32_find_draws(k28);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch12(k28);if(a32_verify_pair(b0,batch_off,12u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch13(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(6656u,w); }
copy_draw_2560();oddeven_merge_4096_2560_asc();u32 q=0u;
while(g_macro_a32<R40_CAP_A32_MACRO){
q=find_next_a32_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a32++;u32 k28=g_buf[q]>>1u;a32_draw3_t d3=a32_find_draws(k28);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch13(k28);if(a32_verify_pair(b0,batch_off,13u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
LOCAL_NOINLINE u32 run_chunk_ch14(blk16_t b0,u32 batch_off){
for (u32 w=0u;w<512u;w++){ COPY_CORE8(7168u,w); }
copy_draw_2560();oddeven_merge_4096_2560_asc();u32 q=0u;
while(g_macro_a32<R40_CAP_A32_MACRO){
q=find_next_a32_hit(q);if(q>=R40_MRG_ACTIVE) break;
g_macro_a32++;u32 k28=g_buf[q]>>1u;a32_draw3_t d3=a32_find_draws(k28);
if(d3.fd0){ a32_core2_t c2=a32_find_cores_ch14(k28);if(a32_verify_pair(b0,batch_off,14u,d3,c2)) return 1u; }
q++;
}
return 0u;
}
#undef COPY_CORE8
LOCAL_NOINLINE void ce_core_asc(u32 ia,u32 ib){
if(ib>=R40_MAX_CORES) return;
u32 ka=rd_c_pay3(ia),kb=rd_c_pay3(ib);
if((ka&P1_A38_MASK)>(kb&P1_A38_MASK)){
core128_t pa=rd_core_pay(ia),pb=rd_core_pay(ib);wr_core_slot(ia,pb);wr_core_slot(ib,pa);
}
}
LOCAL_NOINLINE void phase1_sort_cores_global_asc(void){
if(g_ncores==0u) return;
core128_t p_0=rd_core_pay(0u);
for (u32 m=g_ncores;m<R40_MAX_CORES;m++){ wr_core_slot(m,p_0); }
for (u32 p=1u;p<R40_SORT_PAD;p<<=1u){
u32 blk=p<<1u;
for (u32 g=0u;g<R40_SORT_PAD;g+=blk){ for (u32 t=0u;t<p;t++){ ce_core_asc(g+t,g+t+p); } }
for (u32 k=p>>1u;k>0u;k>>=1u){
u32 lim=blk-k,step=k<<1u;
for (u32 g=0u;g<R40_SORT_PAD;g+=blk){ for (u32 s=k;s<lim;s+=step){ for (u32 t=0u;t<k;t++){ ce_core_asc(g+s+t,g+s+t+k); } } }
}
}
}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){
const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
if((lo&0x3FFFFFFFFULL)==0ULL){
g_sup_eq12=0ULL;g_sup_ext11=0ULL;g_sup_bw_eq10=0ULL;g_sup_eq10=0ULL;g_sup_s3_calls=0ULL;g_sup_cheq2=0ULL;g_sup_r5=0ULL;
}
(void)phase1_run_window(hi,lo,0u,0u,0u);lo++;
if(lo==0ULL) hi++;
}
phase1_sort_cores_global_asc();
return (g_ncores>0u)?1u:0u;
}
typedef struct {
blk16_t b0;u32 a15,b15,c15,e15,f15,g15;u32 a16_base,e16_base,c26,c27,c28,c29,w14;u32 c_r16,c_r17,c_r18;
} sw_hoist_t;
LOCAL_NOINLINE u32 run_batch_p2(sw_hoist_t sw,u32 batch){
u32 a15=sw.a15,b15=sw.b15,c15=sw.c15,e15=sw.e15,f15=sw.f15,g15=sw.g15;
u32 c26=sw.c26,c27=sw.c27,c28=sw.c28,c29=sw.c29,w14=sw.w14;
u32 c_r16=sw.c_r16,c_r17=sw.c_r17,c_r18=sw.c_r18;
u32 batch_off=batch<<16u;u32 a16_b=sw.a16_base+batch_off,e16_b=sw.e16_base+batch_off;
#define R40_RND_MAJ(w, k) do { \
u32 _t1=(h+(k))+(w)+S1(e)+CH(e,f,g);u32 _xn=a^b;u32 _t2=S0(a)+((_xn&xab)^b);xab=_xn;\
h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_t1+_t2;\
} while(0)
u32 batch_cnt=0u;
for (u32 sb=0u;sb<R40_SUB_BATCHES;sb++){
for (u32 j=0u;j<R40_SUB_CAP;j++){ g_sub_k[j]=0xFFFFFFFFu;g_sub_bi[j]=0u; }
u32 sub_cnt=0u,bi_base=sb<<4u;
for (u32 bl=0u;bl<16u;bl++){
u32 bi_lo=bi_base|bl;u32 bi17_0=bi_lo<<17u,w15_0=batch_off|bi17_0;
u32 a16_0=a16_b+bi17_0,e16_0=e16_b+bi17_0,c29_0=c29+w15_0;u32 e16_0_k19=e16_0+SHA256_K40_19;
for (u32 qg=0u;qg<8u;qg++){
#define A3A_ONE_LANE(QL_V) do { \
u32 q=(qg<<3u)|(QL_V);u32 q26=q<<26u,_bi=(bi_lo<<6u)|q;u32 _w15=w15_0|q26,_c29w=c29_0+q26;\
u32 a=a16_0+q26,b=a15,c=b15,d=c15;u32 e=e16_0+q26,f=e15,g=f15,h=g15;\
u32 w17=s1(_w15),w19=s1(w17),w21=s1(w19),w23=s1(w21),w24=w17<<1u,w25=s1(w23);\
u32 s1w24=s1(w24),s1w25=s1(w25);u32 s0w15=s0(_w15),s0w17=s0(w17),s0w19=s0(w19),s0w21=s0(w21),s0w23=s0(w23);\
u32 xab=a^b;\
{ u32 t1=c_r16+S1(e)+CH(e,f,g),t2=S0(a)+((xab&(b^c))^b);h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2; } \
{ u32 t1=c_r17+w17+S1(e)+CH(e,f,g),xn=a^b,t2=S0(a)+((xn&xab)^b);xab=xn;h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2; } \
{ u32 t1=c_r18+S1(e)+CH(e,f,g),xn=a^b,t2=S0(a)+((xn&xab)^b);xab=xn;h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2; } \
{ u32 t1=(e16_0_k19+q26)+w19+S1(e)+CH(e,f,g),xn=a^b,t2=S0(a)+((xn&xab)^b);xab=xn;h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2; } \
{ u32 t1=(h+SHA256_K40_20)+S1(e)+CH(e,f,g),xn=a^b,t2=S0(a)+((xn&xab)^b);xab=xn;h=g;g=f;f=e;e=d+t1;d=c;c=b;b=a;a=t1+t2; } \
R40_RND_MAJ(w21,SHA256_K40_21);R40_RND_MAJ(_w15,SHA256_K40_22);R40_RND_MAJ(w23,SHA256_K40_23);R40_RND_MAJ(w24,SHA256_K40_24);R40_RND_MAJ(w25,SHA256_K40_25);\
u32 w26=s1w24+w19+c26;R40_RND_MAJ(w26,SHA256_K40_26);u32 w27=s1w25+c27;R40_RND_MAJ(w27,SHA256_K40_27);\
u32 w28=s1(w26)+w21+c28;R40_RND_MAJ(w28,SHA256_K40_28);u32 w29=s1(w27)+_c29w;R40_RND_MAJ(w29,SHA256_K40_29);\
u32 w30=s1(w28)+w23+s0w15+w14;R40_RND_MAJ(w30,SHA256_K40_30);u32 w31=s1(w29)+w24+_w15;R40_RND_MAJ(w31,SHA256_K40_31);\
u32 w32=s1(w30)+w25+s0w17;R40_RND_MAJ(w32,SHA256_K40_32);u32 w33=s1(w31)+w26+w17;R40_RND_MAJ(w33,SHA256_K40_33);\
u32 w34=s1(w32)+w27+s0w19;R40_RND_MAJ(w34,SHA256_K40_34);u32 w35=s1(w33)+w28+w19;R40_RND_MAJ(w35,SHA256_K40_35);\
u32 w36=s1(w34)+w29+s0w21;R40_RND_MAJ(w36,SHA256_K40_36);u32 w37=s1(w35)+w30+w21+s0w15;R40_RND_MAJ(w37,SHA256_K40_37);\
u32 w38=s1(w36)+w31+s0w23+_w15;u32 xn_38=a^b;\
u32 a38_full=(h+SHA256_K40_38)+w38+S1(e)+CH(e,f,g)+S0(a)+((xn_38&xab)^b);\
if((a38_full>>28u)==0u&&sub_cnt<R40_SUB_CAP&&batch_cnt<R40_WIN_CHUNK_D){ g_sub_k[sub_cnt]=a38_full<<1u;g_sub_bi[sub_cnt]=(u16)_bi;sub_cnt++;batch_cnt++; }\
} while(0)
for (u32 ql=0u;ql<8u;ql+=2u){ A3A_ONE_LANE(ql);A3A_ONE_LANE(ql|1u); }
#undef A3A_ONE_LANE
}
}
copy_sub_128(sb);
}
#undef R40_RND_MAJ
oddeven_sort_4096_draws_asc();
save_draw_2560();
if(run_chunk_ch0(sw.b0,batch_off)) return 1u;
if(run_chunk_ch1(sw.b0,batch_off)) return 1u;
if(run_chunk_ch2(sw.b0,batch_off)) return 1u;
if(run_chunk_ch3(sw.b0,batch_off)) return 1u;
if(run_chunk_ch4(sw.b0,batch_off)) return 1u;
if(run_chunk_ch5(sw.b0,batch_off)) return 1u;
if(run_chunk_ch6(sw.b0,batch_off)) return 1u;
if(run_chunk_ch7(sw.b0,batch_off)) return 1u;
if(run_chunk_ch8(sw.b0,batch_off)) return 1u;
if(run_chunk_ch9(sw.b0,batch_off)) return 1u;
if(run_chunk_ch10(sw.b0,batch_off)) return 1u;
if(run_chunk_ch11(sw.b0,batch_off)) return 1u;
if(run_chunk_ch12(sw.b0,batch_off)) return 1u;
if(run_chunk_ch13(sw.b0,batch_off)) return 1u;
if(run_chunk_ch14(sw.b0,batch_off)) return 1u;
return 0u;
}
LOCAL_NOINLINE u32 run_subwindow_p2(u64 mi_hi,u64 mi_lo,u64 sw_idx){
u32 p2_c0=(u32)sw_idx;u32 p2_c1=((u32)(sw_idx>>32u)&0x1FFFu)|((u32)(mi_lo&0x0007FFFFULL)<<13u);
u32 p2_c2=(u32)(mi_lo>>19u);u32 p2_c3=0x80000000u|((u32)(mi_lo>>51u))|((u32)(mi_hi&0x0003FFFFULL)<<13u);
blk16_t b0;b0.w[7]=0u;b0.w[8]=0u;b0.w[9]=0u;b0.w[10]=0u;
b0.w[11]=p2_c0^g_coin0;b0.w[12]=p2_c1^g_coin1;b0.w[13]=p2_c2^g_coin2;b0.w[14]=p2_c3^g_coin3;b0.w[15]=0u;
b0.w[6]=0u;b0.w[5]=0u-b0.w[14];b0.w[4]=0u-b0.w[13]-s0(b0.w[5]);b0.w[3]=0u-b0.w[12]-s0(b0.w[4]);
b0.w[2]=0u-b0.w[11]-s0(b0.w[3]);b0.w[1]=0u-s0(b0.w[2]);b0.w[0]=0u-s1(b0.w[14])-s0(b0.w[1]);
state8_t st15={{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};
u32 qb0=b0.w[0],qb1=b0.w[1],qb2=b0.w[2],qb3=b0.w[3],qb4=b0.w[4],qb5=b0.w[5],qb6=b0.w[6],qb7=b0.w[7];
u32 qb8=b0.w[8],qb9=b0.w[9],qb10=b0.w[10],qb11=b0.w[11],qb12=b0.w[12],qb13=b0.w[13],qb14=b0.w[14];
for (u32 r=0u;r<15u;r++){
st15=sha256_round_val(st15,qb0,sha256_k40_at(r));
qb0=qb1;qb1=qb2;qb2=qb3;qb3=qb4;qb4=qb5;qb5=qb6;qb6=qb7;qb7=qb8;qb8=qb9;qb9=qb10;qb10=qb11;qb11=qb12;qb12=qb13;qb13=qb14;
}
sw_hoist_t swh;swh.b0=b0;swh.a15=st15.w[0];swh.b15=st15.w[1];swh.c15=st15.w[2];swh.e15=st15.w[4];swh.f15=st15.w[5];swh.g15=st15.w[6];
u32 t1_15_base=st15.w[7]+S1(st15.w[4])+CH(st15.w[4],st15.w[5],st15.w[6])+SHA256_K40_15;
u32 t2_15=S0(st15.w[0])+MAJ(st15.w[0],st15.w[1],st15.w[2]);
swh.a16_base=t1_15_base+t2_15;swh.e16_base=st15.w[3]+t1_15_base;
swh.c26=s0(b0.w[11]);swh.c27=s0(b0.w[12])+b0.w[11];swh.c28=s0(b0.w[13])+b0.w[12];swh.c29=s0(b0.w[14])+b0.w[13];swh.w14=b0.w[14];
swh.c_r16=st15.w[6]+SHA256_K40_16;swh.c_r17=st15.w[5]+SHA256_K40_17;swh.c_r18=st15.w[4]+SHA256_K40_18;
for (u32 batch=0u;batch<R40_BATCHES_WIN;batch++){ if(run_batch_p2(swh,batch)) return 1u; }
return 0u;
}
LOCAL_NOINLINE u32 phase2_online_p2(void){
const u64 lim_hi=R40_G_MACRO_HI,lim_lo=R40_G_MACRO_LO;u64 mi_hi=0ULL,mi_lo=0ULL;
while(mi_hi<lim_hi||(mi_hi==lim_hi&&mi_lo<lim_lo)){
if((mi_lo&0xFFFFFULL)==0ULL){
g_sup_eq12=0ULL;g_sup_f12_p2=0ULL;g_sup_ext11=0ULL;g_sup_bw_eq10=0ULL;g_sup_eq10=0ULL;g_sup_s3_calls=0ULL;g_sup_cheq2=0ULL;g_sup_r5=0ULL;
}
g_macro_g1=0u;g_macro_a32=0ULL;
for (u64 sw=0ULL;sw<R40_K_MACRO;sw++){ if(run_subwindow_p2(mi_hi,mi_lo,sw)) return 1u; }
u64 nlo=mi_lo+1ULL;if(nlo<mi_lo) mi_hi++;mi_lo=nlo;
}
return 0u;
}
u32 r40_s7_k512_kp4_attack(u32 coin0,u32 coin1,u32 coin2,u32 coin3,u32 coin4,u32 coin5,u32 coin6,u32 coin7){
g_coin0=coin0;g_coin1=coin1;g_coin2=coin2;g_coin3=coin3;
g_coin4=coin4;g_coin5=coin5;g_coin6=coin6;g_coin7=coin7;
g_r40_found=0u;g_ncores=0u;
if(!preprocess_select_path_and_witness()||!bind_preproc_sel()) return 0u;
phase1_collect_routeB_cores();
if(g_ncores==0u) return 0u;
return phase2_online_p2();
}
```
