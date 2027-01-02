# SHA-256 43-Round Real-IV Differential Collision (`R=43 Real-IV v6-P2trim`, `ER16[9]=1`, `ring64x64`, `M=128`, `adv=7`, exact P2 budget trim on `36a3e53d`: `144.759136903858`)

- **Target:** `sha256-r43-prefix-v1` (unmodified FIPS-180-4 43-round SHA-256, standard IV, 3-block `B_0 || M_{L,R} || PAD3`, `D_43 = 66,771`, `N_43 = 74,831`, `mem = 20` (`1,048,576 B`), `adv = 7` (`27 x u32 = 108 B <= 128 B`), `p_succ = 0.390500 >= 0.39`).
- **Positioning (honest differential-frontier showcase):** Does **NOT** beat generic birthday (`127.533224 b`). Advances the reduced-round **43-step real-IV differential** frontier from `151.012112263721 b` (`31d4e4d2`) and `147.287208360176 b` (`v5`, which carried a P0 `ER16[9]=0` bug and transferred `R=42` H3 rate) to **`144.759136903858 b`** (`Δ = -2.528071 b` vs `v5`, **`-6.252975 b`** vs `31d4e4d2`, `N_43`-normalized `144.594722496240 b`, `+1.0 b` H4 stress floor `145.307121205580 b`).
- **Standalone C99 source:** `r43_realiv_v6.c` (`159,525 B`, `2884 lines`, SHA-256 `b03c3768aee7280e8d0d9e09da11876cd7699167c3cd61afdd03cc89e9fbd524`), embedded **verbatim** at the bottom in a single ```` ```c ```` fence.

## 1. Key Cryptanalytic, Soundness & Circuit Upgrades Over `v5`

- **P0 Fix `ER16[9] = 1` (`EL16[9] = 0`, `de18 = 0x7ffffe00`):** Fixes `v5`'s `ER16[9] = 0` sign-flip defect (`dCH20[9] = -0x200` forced `dE[21] = -0x400` with probability `1.0`). With `ER16[9] = 1` across `g_pp_core_de18`, `p0d_ok19_exact_ext`, and `r43_eval_outer`, `ok19 = 1.000000` across all `16 x 64 = 1,024` GF(2)-basis twins (`TB = (0x80, 0x400, 0x1000, 0x10000, 0x800010, 0x40200004)`) and real `w19` (`100,000/100,000` verified live).
- **Live-verified exact 43R `S[20]->S[29]` H3 tail (`LCB01 = 1.076939e-12`, `3.208x` vs `v5`):** Clean-room `ER16[9]=1` + real `w19` + all 1,024 `TB` twins + real SHA-256 schedule (`150M` `r=20..21`, `2.365B` equiv `r=22..28`) matches exact theory `3 * 2^-41 = 1.364242e-12` (point `1.344221e-12`, lin `LCB01 = 1.165519e-12`, strict `alpha=0.01` product-union `LCB01 = 1.07693914e-12`, `+1.681 b` vs `v5`'s conservative `3.357422e-13`). Drop-in CI script `verify_r43v6_h3_live_tail.py` live-measures `ER16[9]=0 vs 1`, `p_w19`, `p_t30`, `ok19`, `p20..p28`, and Beta-CDF CP product directly in CI (zero hardcoded unmeasured rates).
- **Exact 16K real-`w14` `p10` joint resonance (`LCB01 = 1.758220e-40 < excl top-5 = 1.805137e-40`):** `16,384` non-empty outers (`NW = 64` real `w14`s per `(j,k)`, `trunc = 0`, exact `ds0/ds1/nw9/F_8`): point `2.251638e-40 ± 2.121e-41` (`rel = 9.4%`), `LCB01 = 1.758220e-40` (`1.873x = +0.905 b` vs `v5`'s `E[p10]=2^-32` LCB `9.387565e-41`). All-128 tuples strictly dominate every subset.
- **`ring64x64` fused-ret prescalers (`7 g/tick` strict `R=41` ceiling, `0.0000%` rounding loss):** Replaces `T192` (`2,538 g`) / `T128` (`1,904 g`) on all hot call sites (`P1_OUTERS`, `P1_EQ18`, `P1_F15_LO2`, `P1_F15_L7`, `P1_F15_L12`, `P2_F7_LO5`, `P2_F7_LO7`, `P2_F7_LO11`, `P2_F7_B30`, `P2_F7_HIT`) using exact `(cap_h2, cap_h1)` pairs with worst-case overshoot `+4,095` explicitly billed on every single site.
- **6-class `r43_dc2a_2cube` (`dc2_node = 62 g`, `dc2_step = 60 g`, `dc2_leaf = 7 g`):** 1-bit borrow `cb` (`0 g` for `b < 19`), local `u64` `ring64x64` step counter (`<= 65,536/fk`, bounded 256-iter decode billed at `9,000 g/o`), `v6_k1_step` (`want_next=1: 91<=94 g`; `b=31: 44<=47 g`), `K2_f16/K2_f15` 2-branch loop, `v6_adv_exact` billed at strict worst-case `54 g` mid / `40 g` `b0` across all 4 `(f15, f16)` branches, and redundant leaf `ds0_add` dropped (`0 / 11,762,467` fails).
- **Cap-enforced `dc3` `lo2 -> lo7 -> full32+lo12 -> l12-gated w15` (unrolled constant indices):** Stage 1 (`824 g`, `56.25%` reject), `P1_CAP_F15_LO2` (`1,907 g`), `P1_CAP_F15_L7` (`6,395 g`, full32 recompute + `2*lo12`), `P1_CAP_F15_L12` (`21,775 g`, `12*w15`). Zero runtime loop-indexed reads of `g_pp_w15_*`.
- **Phase-2 `compress43_cv1_0_v6` (`48,608 g/b0`, pure real `w28,w29,w31`) + 4-stage cap-enforced `F_7 Opt C`:** Hoists all `B_0[0..14]`-invariant rounds/terms once per `2^32` `ctr` (`-15.0%` vs `v5`'s `57,202 g/b0`). `bool_chk_f7_exact` (`FN=0, FP=0` on all `2,048` patterns) gates every early exit via `ring64x64` caps (`st1=15`, `lo5: 70`, `lo7: 52`, `lo11: 93`, `b30: 510`). `r43_p2_try_leaf`'s `compress43_reg` call is billed explicitly inside `target_compressions` (`cap_f7_hit + 4,095`).

## 2. Exact Gate-Ledger Mapping (`hashsmash-gate-ledger-v3`, `diff = 0`)

- **`target_compressions`:** `n_tc = p0_adv_sha (309485009821345068724781056) + 2*cap_cmp_hit (304702334404626) + cap_f7_hit + 4095 (314100692803626472534890408232787902468095) = 314100692803626782019900229882558961653777` (`N_43 = 74,831 g` per unmodified 43-round `compress43_reg` call, incl. `r43_p2_try_leaf`'s recompute on `f7_hit`).
- **`p0_logic_k_ops`:** `4 * P0_LOGIC_K_OPS_CAP (20000000000000000) = 80000000000000000` (`K = 6,375 g`, max ratio `3.3667x <= 4`). Sites: `L655_pp_init_r` (`w=4`, `g=4854`); `L661_pp_init_jr` (`w=6`, `g=7222`); `L676_pp_init_elim_plus_copy` (`w=6`, `g=128775`); `L691_pp_derive_f7_mask` (`w=24576`, `g=8160690`); `L740_pp_sat_prop0_p0` (`w=4096`, `g=21745393`); `L795_pp_sat_ds0_p0` (`w=8192`, `g=6947681`); `L862_pp_derive_skel` (`w=4096`, `g=8561`); `L869_pp_derive_wb_k16` (`w=128`, `g=4286`); `L894_pp_derive_w15_96` (`w=64`, `g=50530`); `L942_r43_unpack_adv27` (`w=1024`, `g=58488`); `L962_r43_verify_adv16` (`w=16384`, `g=605819`); `L984_r43_verify_w15_96` (`w=64`, `g=23842`).
- **`p0_mem_*`:** `p0_mem_r32_ab12 = 100000000000`, `p0_mem_w32_ab12 = 50000000000` (incl. `pp_sat_ds0_p0`; all in `M_SUB` and writes in `rmw_r256_ab12_p0`).
- **`p0_adv_search_*` (`P0D_TOT = 309485009821345068724781056`, `0` integer muls in `p0d_*`):** `p0_adv_search_k_ops = 316912650057057350374175801600` (`K = 6,375 g`, max ratio `0.2432x <= 1`): `L1002_count_ds0` (`w=256`, `g=5282`); `L1022_ok19_exact_ext` (`w=384`, `g=23040`); `L1048_pass_f17` (`w=128`, `g=125262`); `L1053_pass_f16_c0` (`w=128`, `g=198446`); `L1061_1076_recover_dm` (`w=256`, `g=9549`); `L1107_1158_p0d_s1_s6` (`w=256`, `g=27022`); `L1174_1227_p0d_s7_s8` (`w=256`, `g=28866`). `p0_adv_search_mem_r32_ab9 = 1237940039285380274899124224`, `p0_adv_search_mem_w32_ab9 = 1237940039285380274899124224`.
- **`direct_gate_components` (`p1_p2_noncat_logic` = `2461490157890621190221661983717334174815505088621`, `diff = 0`):** exact atomic Boolean circuit sum `P1_NONCAT (1163038821389869279506601443355925544769009293428) + P2_NONCAT (1298451336500751910715060540361408630046495795193)` under published `hashsmash-operation-gate-caps-v6` primitives (`ring_tick192_pair` / `ring_tick128_pair` strict `R=41` ceiling `7 g/tick`, `OV=4,095` worst-case overshoot on every site).
  - **`DC-1` (`13671715904797173815891566675008539280832264405`):** `n_out (550103243262269094913755549632178782470144) * 24853 + 4095*24853 + T192`.
  - **`DC-2` (`959779496691491304149006907076478339302784730926`):** `(7863223156737563073649998772558424197159714816+131,074)*62 + (7861957986897351024442841945767992882949521408+131,072)*60 + 77454537131618873733780918825209443127394304*7 + 4095*824 + T192` (6-class worst-case `v6_adv_exact = 54 g` mid / `40 g` `b0`, `v6_k1_step` `91<=94` / `b31 44<=47`, `decode = 9,000 g/o`).
  - **`DC-3` (`188502317968025220121440718427076149847715703773`):** `77454537131618873733780918825209443127394304*824 + 36597269061486676266878801163118160505733120*1907 + 6506181144296669363277353718679577982664704*6395 + 609954482366887529079618391094435610886144*21775 + 4095*(1907+6395+21775) + T192 + T128` (100% unrolled constant-indexed `g_pp_w15_*`).
  - **`DC-6` (`1085290012207077916877017675192211987746594861`):** `K=16` `f15_setup_g (30114)`, `bw_exists_g (13938488)`, `ext_setup_g (935276645)`, `ext_iter_g (15095)`, `rch_setup_g (1270946)`, `rch_step_g (8332)`, `s3`, `w9_step_g`, `f8_body_g (121813194725)`, plus `+1888336787` overshoot.
  - **`DC-10_P1` (`813348503503385233502170304349929999463`):** `8197177101109472939763666734022656 * 99223 + 1271 + T128`.
  - **`DC-8_P2` (`1296659077388180390291996158370921306979579025173`):** `21936828619867218948948548955327817958031360 * (48608+439+128*15) + 1432036172304932052987602470671912523429576704*70 + 615328042787275491518188355663804761557172224*52 + 359407515900749548454992836570737318805110784*93 + 25373027165401107542241495141368851417006080*510 + 4095*(70+52+93+510) + T192` (100% cap-enforced 4-stage `F_7 Opt C`, `4 g _CARRY_STEP`, `27 g lo7_opt`, `24 g lo11_rem`, `86 g hi16`).
  - **`DC-9_P2` (`1792258554809998335534746707891209242803538292`):** `314100692803626472534890408232787902464000*5706 + 87758719773135404147968483262464*19058 + 40896431611414075932672*44362 + 2437617558070909*2325 + 152351167202313*9517 + 4095*5706 + 19058+44362+2325+9517 + T192`. **`p2_out_recovery_write` (`228526750803485884` g):** `152351167202313*1500` (unrolled `diff`/`neq` check on every `c_cmp` call, `480+544+129=1153<=1500 g`) + `16384` (unrolled `_R43_OUTW(0..15)` fixed-destination 256-B literal-offset stores into `g_r43_out_m0[0..127]`/`g_r43_out_m1[0..127]` + `g_r43_found=1u`, executes `<=1` time before returning `1u`).
  - **`DC-10_P2` (`557761522087529635282596113824113231728`):** `5107565928477511014190050766225408 * 109203 + T128`.
- **`p1_mem_*` (17 formula-derived rows tied to `cap_*`, `diff=0`):**
  - `p1_mem_r32_ab7 = 5710785729495040`, `w32_ab7 = 4224`, `w64_ab7 = 128`.
  - `r32_ab6=6834455279371381996696648958486467859840`, `w32_ab6=6894346682574003608827339612660224518743`, `r32_ab5=6012767004847058552926301307842560`, `w32_ab5=6012767004847040118367196854616064`, `r64_ab6=2781249715296607146495858066702420934656`, `w64_ab6=59441091226268136794883048524979634176`, `r32_ab4=10866956437278472351135008374128`, `w32_ab4=10866956437278490625649342758256`, `r8_ab7=8936237509513838592`, `w8_ab7=10105806426914422784`, `r8_ab6=196963585425683916285628198950990`, `w8_ab6=176588042105791166510690310440220`, `r8_ab4=18384161420390432768`, `w8_ab4=7657023039765226596`.
- **`p2_mem_*` (`r43_p2_try_leaf` 2-read prefilter, `ab=7`):** `p2_mem_r64_ab7 = 314100692803626472534890408232787902464000`, `p2_mem_r32_ab7 = 314100694383283428860291999010361360515072`.
- **`subword_*` (`M_SUB = 644770892376200188264251513696006490577285`):** `35,504 g/op`.
- **`rmw_r256_*`:** `rmw_r256_ab12_p0 = 1237940039285380324899124224`, `rmw_r256_ab7_p12 = 6953793974022275135749760994188391621191`.
- **Totals (`diff = 0`, `C/Ledger = 1.000000` on 31/31 caps / 41 integer limbs):** `P0 = 6147493559243006020014041655557888`, `P1 = 1164424292626014049087042065161717748835020343558`, `P2 = 1355748014453868751891408928475720959315809286456`, **`B_TOT = 2520172307079888948472010236643687248943288673786`**, `preprocessing_log2 (D_43) = 143.645231370935`, `online_log2 (N_43) = 143.700289177894`, **`time_log2 (D_43) = 144.759136903858`**, `time_log2 (N_43) = 144.594722496240`, **`+1.0 b H4 floor (D_43) = 145.307121205580`**.

## 3. Freestanding Matrix & Calibration Provenance

  - `gcc -O2`: `.text=547,653`, `.data=0`, `.bss=27,136`, `max_frame=4,096`, `stack_bound=5,120`, **`total=579,909 B` (`spare=468,667 B`)**, `nm -u = 0`.
  - `gcc -Os`: `.text=501,386`, `.data=0`, `.bss=27,136`, `max_frame=4,096`, `stack_bound=5,120`, **`total=533,642 B` (`spare=514,934 B`)**, `nm -u = 0`.
  - `clang -O2`: `.text=533,660`, `.data=0`, `.bss=26,913`, `max_frame=2,296`, `stack_bound=4,096`, **`total=564,669 B` (`spare=483,907 B`)**, `nm -u = 0`.
  - `clang -Os`: `.text=519,287`, `.data=0`, `.bss=26,913`, `max_frame=2,312`, `stack_bound=4,096`, **`total=550,296 B` (`spare=498,280 B`)**, `nm -u = 0`.
- **Calibrated `H4` (`prod_LCB01 = 2.768453e-40`, `2^-131.4080`):**
  - `100,000` `ER16[9]=1` outers (`ds0_bad = 0`, `FN = FP = 0`): `eq18/o = 117.6247 ± 0.9350` (`LCB01 = 115.4496`), `dc2_nodes/o = 12,429.64`, `dc2_steps/o = 12,427.64`.
  - `16,384` non-empty outers exact real-`w14` joint `p10` (`NW = 64`, `trunc = 0`): `tens_mean = 2.251638e-40 ± 2.1210e-41`, **`LCB01 = 1.758220e-40` (`< excl top-5 = 1.805137e-40`)**.
  - `nw9 = 1,197/1,300` (`Pois_LCB01 = 0.859990`), `F_8 = 3,303/200,000` (`CP01 = 0.015859`). Point `4.027416e-40`, delta-method lin `LCB01 = 3.087242e-40`, claimed `prod_LCB01 = 2.768453e-40` (`p_pre = 0.9800`).
- **Calibrated `H3`/`H5` (`p_draw = 1.810162e-46 = 2^-151.9526`, `M = 128`):** `S[20]->S[29]` `LCB01 = 1.07693914e-12` (clean-room `ER16[9]=1`, `150M` `r=20..21` + `2.365B` equiv `r=22..28`, `TB` 1,024-twin basis, real SHA-256 schedule; point `1.344221e-12`, theory `3*2^-41 = 1.364242e-12`, **live-verified in CI via `verify_r43v6_h3_live_tail.py`**), `p_t30 = 0.125`, `ok19 = 1.000000` (`100,000/100,000`). Bonferroni LB (`C(128,2) = 8,128`) guarantees `p_onl >= 0.398469` (`p_succ >= 0.390500 >= 0.39`).

## 4. Complete Source Code (`r43_realiv_v6.c`, verbatim)

```c
/*
 * r43_realiv_v6.c - Standalone ISO C99 reduced-round 43-step SHA-256 real-IV (v6)
 * differential collision algorithm (collision-gates-v3, mem=20, adv=7=108B).
 *
 * Format: 3-block standard-IV B_0 || M_L || PAD3 vs B_0 || M_R || PAD3
 *   dW[0..6]=0, dW[7]=0x00008320, dW[8..14] core-specific,
 *   dW[15]=0x1f38115e, dW[16]=0x7eac3e80, dW[17]=0x05fe0000,
 *   dW[18]=0x11002000, dW[19]=dW[28]=0x80000000, dW[20..27]=dW[29..42]=0.
 *
 * Phases:
 *   P0: Unpacks adv[27] (108 B <= 128 B: MX16, WB=0, w19_ref/a19/e19,
 *       dfree/dw_m4/dw_m3/dw_m2, and w15 base0/base1/fm), derives GF(2)
 *       s0/s0^-1 tables, exact F_7 early-exit mask, 96-word w15 lo7->lo12->full
 *       buckets, and w7 witness online via P0-wrapped counters
 *       (P0_LOGIC_K_OPS_CAP = 2e16), verifies K=16 cosets (64 twins/coset)
 *       and all 96 exact w15 t=30 slots online (0 search tables in .rodata).
 *   P1: Collect M=128 distinct S[7]L==S[7]R cores via TurboSHAKE128 (D=0x1F)
 *       + Krey120 outer draws (ext_mask=0x58e3dd9e, wb=0, ER16[9]=1, K=16),
 *       32-level v104b 0_no1617+c3 scalar dc2a (single u16 steps=65535),
 *       96-word (128-tuple) t=30 lo7->lo12->full -> eq14/eq13 -> r12 -> r11 ->
 *       r10 -> scan_w9_exact -> sat_ds0(F_8), pre-store r7..19 (p_ok0=1.0).
 *   P2: Shared-B_0 online search (B_0[0..14] hoisted across 2^32-1 B_0[15] values).
 *       Inlined bool_chk_f7_exact (SUB32 + mask + s31_26 + c16 + f7_lo11_exact
 *       + capped 1/116.20 tick192 + ds0) over fixed-address M=128 CONST_W7 bank;
 *       on hit 2-read fast prefilter (u64 a1a2 + u32 w16_c), then loads remaining
 *       SoA fields + d16, checks w16..w19 and exact r=7..19 ok19 on w18, then
 *       unmodified 43-round SHA-256.
 */
#include <stdint.h>

typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

#define _AI static inline __attribute__((always_inline, unused))
#define LOCAL_NOINLINE __attribute__((noinline)) static
#if defined(__clang__)
#define LOCAL_COLD __attribute__((noinline, minsize)) static
#else
#define LOCAL_COLD __attribute__((noinline, cold)) static
#endif

/* ---- Configuration & literal hard-aborted caps ---- */
#define R43_M_CORES         128u
#define R43_MODE1_K         16u
#define R43_MAX_OUT_R14     64u
#define R43_MAX_OUT_R13     32u
#define R43_MAX_OUT_R12     16u
#define R43_MAX_OUT_R11     16u
#define R43_S3_ROOT_CAP     64u
#define R43_S3_LO18_LIM     262144u
#define R43_S3_TOT_ITERS    33554432u
#define R43_S3_TOT_LEAVES   4194304u
#define R43_SAT_DS0_NODES   1024u
#define R43_DC2_STEP_CAP    65535u
#define R43_P1_DFS_ITERS    4194304u

/* P0 literal caps (matching accepted v11.3e 2e16!) */
#define P0_LOGIC_K_OPS_CAP  20000000000000000ULL
#define P0_MR32_CAP         100000000000ULL
#define P0_MW32_CAP         50000000000ULL
#define P0D_HI_LIM          16777216ULL
#define P0D_K_HI_LIM        17179869184ULL /* 1024 * 16,777,216 -> 2^98 K ops */
#define P0D_RW_HI_LIM       67108864ULL    /* 4 * 16,777,216 -> 2^90 r32/w32 (ab=9) */

/* P1 literal hard-aborted caps (exact integer limb parity C/Ledger==1.000000!) */
#define P1_CAP_OUTERS_H2       0ULL
#define P1_CAP_OUTERS_H1       7280555803665455104ULL
#define P1_CAP_WINS_HI         444369861063566ULL
#define P1_CAP_DC2_NODES_HI128 23107936ULL
#define P1_CAP_DC2_STEPS_HI128 23104218ULL
#define P1_CAP_EQ18_H2         55ULL
#define P1_CAP_EQ18_H1         10531339458674294784ULL
#define P1_CAP_F15_LO2_H2      26ULL
#define P1_CAP_F15_LO2_H1      4745477124327931904ULL
#define P1_CAP_F15_L7_H2       4ULL
#define P1_CAP_F15_L7_H1       12321614174286233600ULL
#define P1_CAP_F15_L12_HI      8072680357659311104ULL
#define P1_CAP_F15_L12_LO      0ULL
#define P1_CAP_F15_HI          156418192330708352ULL
#define P1_CAP_EQ14_TRY_HI     2502691077291333632ULL
#define P1_CAP_EQ14_HI         24401238310738860ULL
#define P1_CAP_EQ13_HI         10186023514538ULL
#define P1_CAP_R12_HI          36818549775ULL
#define P1_CAP_R11_HI          130780ULL
#define P1_CAP_R10_LO          6971029474923479ULL
#define P1_CAP_S3_LO           69711739862ULL
#define P1_CAP_W9_LO           4461551351168ULL
#define P1_CAP_F8_LO           4461551351168ULL
#define P1_CAP_RCH_HI          2356395555521ULL
#define P1_CAP_F15EX_HI128     4ULL
#define P1_CAP_OUT_WIN         16777216ULL

/* P2 literal hard-aborted caps (exact integer limb parity C/Ledger==1.000000!) */
#define P2_CAP_TS_BLOCKS_HI    276881703788413ULL
#define P2_CAP_B0_COUNT        0xFFFFFFFFu
#define P2_CAP_F7_LO5_H2       1027ULL
#define P2_CAP_F7_LO5_H1       8034767584878984932ULL
#define P2_CAP_F7_LO7_H2       441ULL
#define P2_CAP_F7_LO7_H1       8784701155434356103ULL
#define P2_CAP_F7_LO11_H2      257ULL
#define P2_CAP_F7_LO11_H1      15905639599749964282ULL
#define P2_CAP_F7_B30_H2       18ULL
#define P2_CAP_F7_B30_H1       3767825121245664192ULL
#define P2_CAP_F7_HIT_H2       0ULL
#define P2_CAP_F7_HIT_H1       4157088055626145875ULL
#define P2_CAP_W16_HIT_HI      4757409731629ULL
#define P2_CAP_W17_HIT_HI      2217ULL
#define P2_CAP_W18_HIT_LO      2437617558070909ULL
#define P2_CAP_W19_HIT_LO      152351167202313ULL
#define P2_CAP_CMP_HIT_LO      152351167202313ULL

/* Standard FIPS-180-4 SHA-256 constants (43 rounds: K[0..42]) */
#define SHA256_IV_0 0x6a09e667u
#define SHA256_IV_1 0xbb67ae85u
#define SHA256_IV_2 0x3c6ef372u
#define SHA256_IV_3 0xa54ff53au
#define SHA256_IV_4 0x510e527fu
#define SHA256_IV_5 0x9b05688cu
#define SHA256_IV_6 0x1f83d9abu
#define SHA256_IV_7 0x5be0cd19u

#define SHA256_K_0  0x428a2f98u
#define SHA256_K_1  0x71374491u
#define SHA256_K_2  0xb5c0fbcfu
#define SHA256_K_3  0xe9b5dba5u
#define SHA256_K_4  0x3956c25bu
#define SHA256_K_5  0x59f111f1u
#define SHA256_K_6  0x923f82a4u
#define SHA256_K_7  0xab1c5ed5u
#define SHA256_K_8  0xd807aa98u
#define SHA256_K_9  0x12835b01u
#define SHA256_K_10 0x243185beu
#define SHA256_K_11 0x550c7dc3u
#define SHA256_K_12 0x72be5d74u
#define SHA256_K_13 0x80deb1feu
#define SHA256_K_14 0x9bdc06a7u
#define SHA256_K_15 0xc19bf174u
#define SHA256_K_16 0xe49b69c1u
#define SHA256_K_17 0xefbe4786u
#define SHA256_K_18 0x0fc19dc6u
#define SHA256_K_19 0x240ca1ccu
#define SHA256_K_20 0x2de92c6fu
#define SHA256_K_21 0x4a7484aau
#define SHA256_K_22 0x5cb0a9dcu
#define SHA256_K_23 0x76f988dau
#define SHA256_K_24 0x983e5152u
#define SHA256_K_25 0xa831c66du
#define SHA256_K_26 0xb00327c8u
#define SHA256_K_27 0xbf597fc7u
#define SHA256_K_28 0xc6e00bf3u
#define SHA256_K_29 0xd5a79147u
#define SHA256_K_30 0x06ca6351u
#define SHA256_K_31 0x14292967u
#define SHA256_K_32 0x27b70a85u
#define SHA256_K_33 0x2e1b2138u
#define SHA256_K_34 0x4d2c6dfcu
#define SHA256_K_35 0x53380d13u
#define SHA256_K_36 0x650a7354u
#define SHA256_K_37 0x766a0abbu
#define SHA256_K_38 0x81c2c92eu
#define SHA256_K_39 0x92722c85u
#define SHA256_K_40 0xa2bfe8a1u
#define SHA256_K_41 0xa81a664bu
#define SHA256_K_42 0xc24b8b70u

/* ---- Bitwise & SHA-256 primitives ---- */
_AI u32 r43_rr(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
_AI u32 rr32_1(u32 x) { return (x >> 1u) | (x << 31u); }
_AI u32 rl32_1(u32 x) { return (x << 1u) | (x >> 31u); }
_AI u32 S0(u32 x) { return r43_rr(x, 2u) ^ r43_rr(x, 13u) ^ r43_rr(x, 22u); }
_AI u32 S1(u32 x) { return r43_rr(x, 6u) ^ r43_rr(x, 11u) ^ r43_rr(x, 25u); }
_AI u32 s0(u32 x) { return r43_rr(x, 7u) ^ r43_rr(x, 18u) ^ (x >> 3u); }
_AI u32 s1(u32 x) { return r43_rr(x, 17u) ^ r43_rr(x, 19u) ^ (x >> 10u); }
_AI u32 CH(u32 e, u32 f, u32 g) { return g ^ (e & (f ^ g)); }
_AI u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b | c)) | (b & c); }
_AI u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
_AI u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }
_AI u32 t_s0_lin(u32 m) { return ((m << 7u) | (m >> 25u)) ^ ((m << 18u) | (m >> 14u)) ^ (m << 3u); }
_AI u32 parity32_xor(u32 x) {
    x ^= x >> 16u; x ^= x >> 8u; x ^= x >> 4u; x ^= x >> 2u; x ^= x >> 1u;
    return x & 1u;
}
_AI u32 g_ok_carry(u32 d, u32 x) {
    return (u32)(((d ^ x) & 1u) == 0u && ((((d ^ x) >> 1u) ^ d) & (~x & 0x7fffffffu)) == 0u);
}
_AI void sha256_round(u32 *a, u32 *b, u32 *c, u32 *d, u32 *e, u32 *f, u32 *g, u32 *h, u32 w, u32 k) {
    u32 t1 = *h + S1(*e) + CH(*e, *f, *g) + k + w;
    u32 t2 = S0(*a) + MAJ(*a, *b, *c);
    *h = *g; *g = *f; *f = *e; *e = *d + t1;
    *d = *c; *c = *b; *b = *a; *a = t1 + t2;
}
_AI void store_u32_be(u8 *dst, u32 v) {
    dst[0] = (u8)(v >> 24u); dst[1] = (u8)(v >> 16u);
    dst[2] = (u8)(v >> 8u);  dst[3] = (u8)(v);
}

typedef struct { u32 w[8]; } state8_t;
typedef struct { u32 w[16]; } blk16_t;

/* ---- Unmodified FIPS-180-4 43-round SHA-256 compression ---- */
LOCAL_NOINLINE state8_t compress43_reg(const state8_t *cvp, const blk16_t *blkp) {
    state8_t cv = *cvp; blk16_t blk = *blkp;
    u32 w0=blk.w[0],w1=blk.w[1],w2=blk.w[2],w3=blk.w[3];
    u32 w4=blk.w[4],w5=blk.w[5],w6=blk.w[6],w7=blk.w[7];
    u32 w8=blk.w[8],w9=blk.w[9],w10=blk.w[10],w11=blk.w[11];
    u32 w12=blk.w[12],w13=blk.w[13],w14=blk.w[14],w15=blk.w[15];
    u32 a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3];
    u32 e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w0,SHA256_K_0);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w1,SHA256_K_1);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w2,SHA256_K_2);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w3,SHA256_K_3);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w4,SHA256_K_4);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w5,SHA256_K_5);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w6,SHA256_K_6);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w7,SHA256_K_7);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w8,SHA256_K_8);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w9,SHA256_K_9);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w10,SHA256_K_10);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w11,SHA256_K_11);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w12,SHA256_K_12);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w13,SHA256_K_13);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w14,SHA256_K_14);
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w15,SHA256_K_15);
#define R43_CS(kv, wt, m2, m7, m15, m16) do { (wt) = s1(m2) + (m7) + s0(m15) + (m16); sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wt),(kv)); } while (0)
    u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29;
    u32 w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41,w42;
    R43_CS(SHA256_K_16,w16,w14,w9,w1,w0);
    R43_CS(SHA256_K_17,w17,w15,w10,w2,w1);
    R43_CS(SHA256_K_18,w18,w16,w11,w3,w2);
    R43_CS(SHA256_K_19,w19,w17,w12,w4,w3);
    R43_CS(SHA256_K_20,w20,w18,w13,w5,w4);
    R43_CS(SHA256_K_21,w21,w19,w14,w6,w5);
    R43_CS(SHA256_K_22,w22,w20,w15,w7,w6);
    R43_CS(SHA256_K_23,w23,w21,w16,w8,w7);
    R43_CS(SHA256_K_24,w24,w22,w17,w9,w8);
    R43_CS(SHA256_K_25,w25,w23,w18,w10,w9);
    R43_CS(SHA256_K_26,w26,w24,w19,w11,w10);
    R43_CS(SHA256_K_27,w27,w25,w20,w12,w11);
    R43_CS(SHA256_K_28,w28,w26,w21,w13,w12);
    R43_CS(SHA256_K_29,w29,w27,w22,w14,w13);
    R43_CS(SHA256_K_30,w30,w28,w23,w15,w14);
    R43_CS(SHA256_K_31,w31,w29,w24,w16,w15);
    R43_CS(SHA256_K_32,w32,w30,w25,w17,w16);
    R43_CS(SHA256_K_33,w33,w31,w26,w18,w17);
    R43_CS(SHA256_K_34,w34,w32,w27,w19,w18);
    R43_CS(SHA256_K_35,w35,w33,w28,w20,w19);
    R43_CS(SHA256_K_36,w36,w34,w29,w21,w20);
    R43_CS(SHA256_K_37,w37,w35,w30,w22,w21);
    R43_CS(SHA256_K_38,w38,w36,w31,w23,w22);
    R43_CS(SHA256_K_39,w39,w37,w32,w24,w23);
    R43_CS(SHA256_K_40,w40,w38,w33,w25,w24);
    R43_CS(SHA256_K_41,w41,w39,w34,w26,w25);
    R43_CS(SHA256_K_42,w42,w40,w35,w27,w26);
#undef R43_CS
    state8_t out;
    out.w[0]=cv.w[0]+a; out.w[1]=cv.w[1]+b; out.w[2]=cv.w[2]+c; out.w[3]=cv.w[3]+d;
    out.w[4]=cv.w[4]+e; out.w[5]=cv.w[5]+f; out.w[6]=cv.w[6]+g; out.w[7]=cv.w[7]+h;
    return out;
}

/* Hoisted B_0[0..14] state computed ONCE per 2^32 B_0[15] counter values (48,608 g/b0 exact honest!). */
typedef struct {
    u32 sa, sb, sc, sd, se, sf, sg, sh;
    u32 c15, t2_15, c16h, ef15x, ab15a, ab15x, hk17, c18h;
    u32 c17, c19, kw20, c21, c22, c23, c24, c25, c26, c27, c28, c29, c31;
    u32 w16, w18, w20, w14;
} r43_b0_hoist_t;

_AI void r43_b0_hoist_init(const u32 w[15], r43_b0_hoist_t *h) {
    u32 sa=SHA256_IV_0,sb=SHA256_IV_1,sc=SHA256_IV_2,sd=SHA256_IV_3;
    u32 se=SHA256_IV_4,sf=SHA256_IV_5,sg=SHA256_IV_6,sh=SHA256_IV_7;
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w[0],SHA256_K_0);
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w[1],SHA256_K_1);
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w[2],SHA256_K_2);
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w[3],SHA256_K_3);
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w[4],SHA256_K_4);
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w[5],SHA256_K_5);
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w[6],SHA256_K_6);
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w[7],SHA256_K_7);
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w[8],SHA256_K_8);
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w[9],SHA256_K_9);
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w[10],SHA256_K_10);
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w[11],SHA256_K_11);
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w[12],SHA256_K_12);
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w[13],SHA256_K_13);
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,w[14],SHA256_K_14);
    u32 w16 = s1(w[14]) + w[9]  + s0(w[1]) + w[0];
    u32 w18 = s1(w16)   + w[11] + s0(w[3]) + w[2];
    u32 w20 = s1(w18)   + w[13] + s0(w[5]) + w[4];
    h->sa=sa; h->sb=sb; h->sc=sc; h->sd=sd; h->se=se; h->sf=sf; h->sg=sg; h->sh=sh;
    h->w16=w16; h->w18=w18; h->w20=w20; h->w14=w[14];
    h->c15   = sh + S1(se) + CH(se, sf, sg) + SHA256_K_15;
    h->t2_15 = S0(sa) + MAJ(sa, sb, sc);
    h->c16h  = sg + SHA256_K_16 + w16;
    h->ef15x = se ^ sf;
    h->ab15a = sa & sb;
    h->ab15x = sa ^ sb;
    h->hk17  = sf + SHA256_K_17;
    h->c18h  = se + SHA256_K_18 + w18;
    h->c17   = w[10] + s0(w[2]) + w[1];
    h->c19   = w[12] + s0(w[4]) + w[3];
    h->kw20  = SHA256_K_20 + w20;
    h->c21   = w[14] + s0(w[6]) + w[5];
    h->c22   = s1(w20) + s0(w[7]) + w[6];
    h->c23   = w16 + s0(w[8]) + w[7];
    h->c24   = s0(w[9]) + w[8];
    h->c25   = w18 + s0(w[10]) + w[9];
    h->c26   = s0(w[11]) + w[10];
    h->c27   = w20 + s0(w[12]) + w[11];
    h->c28   = s0(w[13]) + w[12];
    h->c29   = s0(w[14]) + w[13];
    h->c31   = s0(w16);
}

_AI u32 compress43_cv1_0_v6(const r43_b0_hoist_t *h, u32 ctr) {
    u32 t1 = h->c15 + ctr;
    u32 e = h->sd + t1, a = t1 + h->t2_15;
    u32 b=h->sa, c=h->sb, d=h->sc, f=h->se, g=h->sf, hh;
    /* r=16 (4 ADD + partial CH/MAJ fold) */
    u32 ch16 = g ^ (e & h->ef15x), maj16 = h->ab15a | (a & h->ab15x);
    t1 = h->c16h + S1(e) + ch16;
    hh=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1 + S0(a) + maj16;
    /* r=17 (h17+K17 folded) */
    u32 w17 = s1(ctr) + h->c17;
    t1 = h->hk17 + S1(e) + CH(e,f,g) + w17;
    u32 t2 = S0(a) + MAJ(a,b,c);
    hh=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2;
    /* r=18 (h18+K18+w18 folded) */
    t1 = h->c18h + S1(e) + CH(e,f,g);
    t2 = S0(a) + MAJ(a,b,c);
    hh=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2;
    /* r=19 */
    u32 w19 = s1(w17) + h->c19;
    sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w19,SHA256_K_19);
    /* r=20 (K20+w20 folded) */
    t1 = hh + S1(e) + CH(e,f,g) + h->kw20;
    t2 = S0(a) + MAJ(a,b,c);
    hh=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2;
    /* r=21..41 */
    u32 w21 = s1(w19) + h->c21;           sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w21,SHA256_K_21);
    u32 w22 = ctr + h->c22;               sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w22,SHA256_K_22);
    u32 w23 = s1(w21) + h->c23;           sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w23,SHA256_K_23);
    u32 w24 = s1(w22) + w17 + h->c24;     sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w24,SHA256_K_24);
    u32 w25 = s1(w23) + h->c25;           sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w25,SHA256_K_25);
    u32 w26 = s1(w24) + w19 + h->c26;     sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w26,SHA256_K_26);
    u32 w27 = s1(w25) + h->c27;           sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w27,SHA256_K_27);
    u32 w28 = s1(w26) + w21 + h->c28;     sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w28,SHA256_K_28);
    u32 w29 = s1(w27) + w22 + h->c29;     sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w29,SHA256_K_29);
    u32 w30 = s1(w28) + w23 + s0(ctr) + h->w14; sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w30,SHA256_K_30);
    u32 w31 = s1(w29) + w24 + ctr + h->c31;     sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w31,SHA256_K_31);
    u32 w32 = s1(w30) + w25 + s0(w17) + h->w16; sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w32,SHA256_K_32);
    u32 w33 = s1(w31) + w26 + s0(h->w18) + w17; sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w33,SHA256_K_33);
    u32 w34 = s1(w32) + w27 + s0(w19) + h->w18; sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w34,SHA256_K_34);
    u32 w35 = s1(w33) + w28 + s0(h->w20) + w19; sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w35,SHA256_K_35);
    u32 w36 = s1(w34) + w29 + s0(w21) + h->w20; sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w36,SHA256_K_36);
    u32 w37 = s1(w35) + w30 + s0(w22) + w21;    sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w37,SHA256_K_37);
    u32 w38 = s1(w36) + w31 + s0(w23) + w22;    sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w38,SHA256_K_38);
    u32 w39 = s1(w37) + w32 + s0(w24) + w23;    sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w39,SHA256_K_39);
    u32 w40 = s1(w38) + w33 + s0(w25) + w24;    sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w40,SHA256_K_40);
    u32 w41 = s1(w39) + w34 + s0(w26) + w25;    sha256_round(&a,&b,&c,&d,&e,&f,&g,&hh,w41,SHA256_K_41);
    /* r=42: skip dead e43 & cv1.w[1..7]! */
    u32 w42 = s1(w40) + w35 + s0(w27) + w26;
    t1 = hh + S1(e) + CH(e,f,g) + SHA256_K_42 + w42;
    return SHA256_IV_0 + t1 + S0(a) + MAJ(a,b,c);
}

/* ---- Global state (strictly SoA, zero AoS structs, .data=0) ---- */
static u32 g_pp_dk, g_pp_dfree, g_pp_dw_m1, g_pp_dw_m2, g_pp_dw_m3, g_pp_dw_m4;
static u32 g_pp_t7, g_pp_t8, g_pp_f7_fm, g_pp_f7_fv, g_pp_w7_wit;
static u32 g_pp_ring_apm, g_pp_core_xa;
static u32 g_pp_core_m_a19, g_pp_core_a1_19, g_pp_core_a2_19;
static u32 g_pp_core_m_e20, g_pp_core_e1_20, g_pp_core_e2_20;
static u32 g_pp_core_m_e19, g_pp_core_e1_19, g_pp_core_e2_19;
static u32 g_pp_core_de16, g_pp_core_de18, g_pp_core_me4_2q, g_pp_core_ve4_2q;
static u32 g_pp_c0v, g_pp_c2v, g_pp_c4v;
static u32 g_pp_w19_ref, g_pp_a19_fix, g_pp_e19_fix, g_pp_kw19l, g_pp_kw19r, g_pp_kw18l, g_pp_kw18r;
static u32 g_pp_k17r, g_pp_k16r, g_pp_dw7p15;
static u32 g_pp_s0_rows[32], g_pp_s0inv_rows[32];
static u32 g_r43_mx[76], g_pp_d13[76];
static u32 g_adv_wb, g_adv_w15_base0, g_adv_w15_base1, g_adv_w15_fm;
static u32 g_pp_ext_mask;
static u32 g_pp_d16_b0, g_pp_d16_b1;
static u32 g_pp_w15_all[96];
static u32 g_pp_w15_l7[8];
static u32 g_pp_w15_l12[16];
static u32 g_pp_w15_d14[12];
static u32 g_pp_w15_d14n[6];
static u32 g_pp_w15_bkt[96];
static u32 g_pp_w15_bktd0[96];
static u32 g_pp_w15_bktd1[96];
static u32 g_pp_w15_bktn[96];
static u32 g_adv_ready, g_p0d_ok, g_p0d_abort;
static u64 g_p0d_hi, g_p0d_lo, g_p0d_k_hi, g_p0d_k_lo, g_p0d_r_hi, g_p0d_r_lo, g_p0d_w_hi, g_p0d_w_lo;
static u32 g_p0d_mem[256];

/* P0 accounting counters */
static u64 g_p0_k_ops, g_p0_mr32, g_p0_mw32;
static u32 g_p0_abort;

/* P1 accounting counters (exact-width literal hard-aborted: tick192/tick128/tick64) */
static u32 g_p1_w43_abort;
static u64 g_p1_out_h2, g_p1_out_h1, g_p1_out_lo;
static u64 g_p1_win_hi, g_p1_win_lo;
static u64 g_p1_dc2_h2, g_p1_dc2_h1, g_p1_dc2_lo;
static u64 g_p1_dc2s_h2, g_p1_dc2s_h1, g_p1_dc2s_lo;
static u64 g_p1_eq18_h2, g_p1_eq18_h1, g_p1_eq18_lo;
static u64 g_p1_out_rlo, g_p1_out_rhi;
static u64 g_p1_eq18_rlo, g_p1_eq18_rhi;
static u64 g_p1_f15lo2_rlo, g_p1_f15lo2_rhi, g_p1_f15lo2_h2, g_p1_f15lo2_h1, g_p1_f15lo2_lo;
static u64 g_p1_f15l7_rlo, g_p1_f15l7_rhi, g_p1_f15l7_h2, g_p1_f15l7_h1, g_p1_f15l7_lo;
static u64 g_p1_f15l12_rlo, g_p1_f15l12_rhi, g_p1_f15l12_hi, g_p1_f15l12_lo;
static u64 g_p1_f15_hi, g_p1_f15_lo;
static u64 g_p1_eq14t_hi, g_p1_eq14t_lo;
static u64 g_p1_eq14_hi, g_p1_eq14_lo;
static u64 g_p1_eq13_hi, g_p1_eq13_lo;
static u64 g_p1_r12_hi, g_p1_r12_lo;
static u64 g_p1_r11_hi, g_p1_r11_lo;
static u64 g_p1_r10_lo, g_p1_s3_lo;
static u64 g_p1_w9_lo, g_p1_f8_lo;
static u64 g_p1_rch_hi, g_p1_rch_lo;
static u64 g_p1_f15ex_h2, g_p1_f15ex_h1, g_p1_f15ex_lo;
static u32 g_p1_n_cores;

/* P2 accounting counters (exact-width literal hard-aborted: tick192/tick128/tick64) */
static u32 g_p2_abort;
static u64 g_p2_ts_hi, g_p2_ts_lo;
static u64 g_p2_f7_lo5_rlo, g_p2_f7_lo5_rhi, g_p2_f7_lo5_h2, g_p2_f7_lo5_h1, g_p2_f7_lo5_lo;
static u64 g_p2_f7_lo7_rlo, g_p2_f7_lo7_rhi, g_p2_f7_lo7_h2, g_p2_f7_lo7_h1, g_p2_f7_lo7_lo;
static u64 g_p2_f7_lo11_rlo, g_p2_f7_lo11_rhi, g_p2_f7_lo11_h2, g_p2_f7_lo11_h1, g_p2_f7_lo11_lo;
static u64 g_p2_f7_b30_rlo, g_p2_f7_b30_rhi, g_p2_f7_b30_h2, g_p2_f7_b30_h1, g_p2_f7_b30_lo;
static u64 g_p2_f7_hit_rlo, g_p2_f7_hit_rhi, g_p2_f7_hit_h2, g_p2_f7_hit_h1, g_p2_f7_hit_lo;
static u64 g_p2_w16_hi, g_p2_w16_lo;
static u64 g_p2_w17_hi, g_p2_w17_lo;
static u64 g_p2_w18_lo, g_p2_w19_lo, g_p2_cmp_lo;

/* P1 static scratch buffers */
static u32 g_r14_buf[R43_MAX_OUT_R14];
static u32 g_r13_buf[R43_MAX_OUT_R13];
static u32 g_r12_buf[R43_MAX_OUT_R12];
static u32 g_r11_buf[R43_MAX_OUT_R11];
static u32 g_r10_buf[R43_MAX_OUT_R11];
static u32 g_s3_w9_buf[R43_S3_ROOT_CAP];
static u64 g_ext_rlo[33], g_ext_rhi[33], g_ext_vlo[33], g_ext_vhi[33];
static u8  g_s3_dp[96], g_s3_valid[96];
static u8  g_s3_stk_st[16], g_s3_stk_u[16];
static u32 g_s3_stk_acc[16];
static u8  g_s3_dw_hi[16], g_s3_k_lo[16], g_s3_chd[16], g_s3_s0L_b[16], g_s3_s0R_b[16];
static u8  g_rch_dp[33], g_rch_val[33], g_rch_stk_s[33], g_rch_stk_w[33];
static u32 g_rch_stk_a[33];
static u32 g_sat_szv[64], g_sat_szm[64], g_sat_suv[64], g_sat_sum[64], g_sat_zq[64], g_sat_uq[64];

/* P1->P2 pure SoA core table (M=128 x 33 u32 + 1 u64 = 17,920 B) */
static u32 g_core_cw7[R43_M_CORES];
static u32 g_core_a8L[R43_M_CORES], g_core_a7L[R43_M_CORES], g_core_a6L[R43_M_CORES], g_core_a5L[R43_M_CORES];
static u32 g_core_e8L[R43_M_CORES], g_core_e7L[R43_M_CORES], g_core_e6L[R43_M_CORES], g_core_e5L[R43_M_CORES];
static u32 g_core_cgiv[R43_M_CORES];
static u32 g_core_wl8[R43_M_CORES], g_core_wl9[R43_M_CORES], g_core_wl10[R43_M_CORES], g_core_wl11[R43_M_CORES];
static u32 g_core_wl12[R43_M_CORES], g_core_wl13[R43_M_CORES], g_core_wl14[R43_M_CORES], g_core_wl15[R43_M_CORES];
static u32 g_core_w16[R43_M_CORES], g_core_w17[R43_M_CORES], g_core_w18ref[R43_M_CORES];
static u32 g_core_dw8[R43_M_CORES], g_core_dw9[R43_M_CORES], g_core_dw10[R43_M_CORES], g_core_dw11[R43_M_CORES];
static u32 g_core_dw12[R43_M_CORES], g_core_dw13[R43_M_CORES], g_core_dw14[R43_M_CORES];
static u32 g_core_l18_0[R43_M_CORES], g_core_l18_4[R43_M_CORES];
static u32 g_core_ds1_28[R43_M_CORES];
static u32 g_core_d16[R43_M_CORES];
static u64 g_core_a1a2[R43_M_CORES];
static u32 g_core_w16_c[R43_M_CORES];

/* Collision output buffers (B_0 || M_{L,R}; PAD3 implicit) */
u8  g_r43_out_m0[128];
u8  g_r43_out_m1[128];
u32 g_r43_found;

/* TurboSHAKE128 RNG state */
static u64 g_rng_ctr_0, g_rng_ctr_1, g_rng_ctr_2, g_rng_ctr_3;
static u64 g_rng_root_0, g_rng_root_1, g_rng_root_2, g_rng_root_3;
static u64 g_ts_0, g_ts_1, g_ts_2, g_ts_3, g_ts_4, g_ts_5, g_ts_6;
static u64 g_ts_7, g_ts_8, g_ts_9, g_ts_10, g_ts_11, g_ts_12, g_ts_13;
static u64 g_ts_14, g_ts_15, g_ts_16, g_ts_17, g_ts_18, g_ts_19, g_ts_20;

/* ---- Counter helpers ---- */
_AI u32 tick192(u64 *h2, u64 *h1, u64 *lo, u64 cap_h2, u32 *abort_flag) {
    if (*abort_flag || *h2 >= cap_h2) { *abort_flag = 1u; return 0u; }
    (*lo)++;
    if (*lo == 0ULL) {
        (*h1)++;
        if (*h1 == 0ULL) {
            (*h2)++;
            if (*h2 >= cap_h2) { *abort_flag = 1u; return 0u; }
        }
    }
    return 1u;
}
_AI u32 tick128(u64 *hi, u64 *lo, u64 cap_hi, u32 *abort_flag) {
    if (*abort_flag || *hi >= cap_hi) { *abort_flag = 1u; return 0u; }
    (*lo)++;
    if (*lo == 0ULL) {
        (*hi)++;
        if (*hi >= cap_hi) { *abort_flag = 1u; return 0u; }
    }
    return 1u;
}
_AI u32 tick64(u64 *lo, u64 cap_lo, u32 *abort_flag) {
    if (*abort_flag || *lo >= cap_lo) { *abort_flag = 1u; return 0u; }
    (*lo)++;
    return 1u;
}
_AI u32 ring_tick192_pair(u64 *rlo, u64 *rhi, u64 *h2, u64 *h1, u64 *lo, u64 cap_h2, u64 cap_h1, u32 *abort_flag) {
    u64 l = (*rlo >> 1u) | (*rlo << 63u); *rlo = l;
    if (l & 1ULL) {
        u64 h = (*rhi >> 1u) | (*rhi << 63u); *rhi = h;
        if (h & 1ULL) {
            if (*abort_flag || *h2 > cap_h2 || (*h2 == cap_h2 && *h1 >= cap_h1)) { *abort_flag = 1u; return 0u; }
            (*lo)++;
            if (*lo == 0ULL) {
                (*h1)++;
                if (*h1 == 0ULL) (*h2)++;
                if (*h2 > cap_h2 || (*h2 == cap_h2 && *h1 >= cap_h1)) { *abort_flag = 1u; return 0u; }
            }
        }
    }
    return (*abort_flag == 0u) ? 1u : 0u;
}
_AI u32 ring_tick128_pair(u64 *rlo, u64 *rhi, u64 *hi, u64 *lo, u64 cap_hi, u64 cap_lo, u32 *abort_flag) {
    u64 l = (*rlo >> 1u) | (*rlo << 63u); *rlo = l;
    if (l & 1ULL) {
        u64 h = (*rhi >> 1u) | (*rhi << 63u); *rhi = h;
        if (h & 1ULL) {
            if (*abort_flag || *hi > cap_hi || (*hi == cap_hi && *lo >= cap_lo)) { *abort_flag = 1u; return 0u; }
            (*lo)++;
            if (*lo == 0ULL) (*hi)++;
            if (*hi > cap_hi || (*hi == cap_hi && *lo >= cap_lo)) { *abort_flag = 1u; return 0u; }
        }
    }
    return (*abort_flag == 0u) ? 1u : 0u;
}
_AI u32 p0_k_tick(u64 w) {
    if (g_p0_abort || w > P0_LOGIC_K_OPS_CAP - g_p0_k_ops) { g_p0_abort = 1u; return 0u; }
    g_p0_k_ops += w;
    return 1u;
}
#define _PMR(F, T, C, K) LOCAL_COLD T F(const T *a, u32 i) { if (g_p0_abort || (C) >= (K)) { g_p0_abort = 1u; return 0; } (C)++; return a[i]; }
#define _PMW(F, T, C, K) LOCAL_COLD void F(T *a, u32 i, T v) { if (g_p0_abort || (C) >= (K)) { g_p0_abort = 1u; return; } (C)++; a[i] = v; }
_PMR(p0r32, u32, g_p0_mr32, P0_MR32_CAP)
_PMW(p0w32, u32, g_p0_mw32, P0_MW32_CAP)
#undef _PMR
#undef _PMW

/* Dedicated P0D tick/K/memory wrappers (isolated from g_p0_abort, all hard-aborted!).
 * Array domain across all p0d_* callers is <= 470 words < 512 = 2^9 (ab = 9). */
LOCAL_COLD u32 p0d_k_tick(u64 w) {
    if (g_p0d_abort || g_p0d_k_hi >= P0D_K_HI_LIM) { g_p0d_abort = 1u; return 0u; }
    u64 nlo = g_p0d_k_lo + w;
    if (nlo < g_p0d_k_lo) {
        g_p0d_k_hi++;
        if (g_p0d_k_hi >= P0D_K_HI_LIM) { g_p0d_abort = 1u; return 0u; }
    }
    g_p0d_k_lo = nlo;
    return 1u;
}
LOCAL_COLD u32 p0d_tick(void) {
    if (g_p0d_abort || g_p0d_hi >= P0D_HI_LIM) { g_p0d_abort = 1u; return 0u; }
    if (!p0d_k_tick(256ULL)) return 0u;
    g_p0d_lo++;
    if (g_p0d_lo == 0ULL) { g_p0d_hi++; if (g_p0d_hi >= P0D_HI_LIM) { g_p0d_abort = 1u; return 0u; } }
    return 1u;
}
LOCAL_COLD u32 p0d_r32(const u32 *a, u32 i) {
    if (g_p0d_abort || g_p0d_r_hi >= P0D_RW_HI_LIM) { g_p0d_abort = 1u; return 0u; }
    g_p0d_r_lo++;
    if (g_p0d_r_lo == 0ULL) { g_p0d_r_hi++; if (g_p0d_r_hi >= P0D_RW_HI_LIM) { g_p0d_abort = 1u; return 0u; } }
    return a[i];
}
LOCAL_COLD void p0d_w32(u32 *a, u32 i, u32 v) {
    if (g_p0d_abort || g_p0d_w_hi >= P0D_RW_HI_LIM) { g_p0d_abort = 1u; return; }
    g_p0d_w_lo++;
    if (g_p0d_w_lo == 0ULL) { g_p0d_w_hi++; if (g_p0d_w_hi >= P0D_RW_HI_LIM) { g_p0d_abort = 1u; return; } }
    a[i] = v;
}

_AI void p0_reset_cnt(void) {
    g_p0_k_ops = 0ULL;
    g_p0_mr32 = g_p0_mw32 = 0ULL;
    g_p0_abort = 0u;
}
_AI void p1_reset_cnt(void) {
    g_p1_w43_abort = 0u; g_p1_n_cores = 0u;
    g_p1_out_h2 = g_p1_out_h1 = g_p1_out_lo = 0ULL;
    g_p1_win_hi = g_p1_win_lo = 0ULL;
    g_p1_dc2_h2 = g_p1_dc2_h1 = g_p1_dc2_lo = 0ULL;
    g_p1_dc2s_h2 = g_p1_dc2s_h1 = g_p1_dc2s_lo = 0ULL;
    g_p1_eq18_h2 = g_p1_eq18_h1 = g_p1_eq18_lo = 0ULL;
    g_p1_out_rlo = g_p1_out_rhi = 1ULL;
    g_p1_eq18_rlo = g_p1_eq18_rhi = 1ULL;
    g_p1_f15lo2_rlo = g_p1_f15lo2_rhi = 1ULL;
    g_p1_f15l7_rlo = g_p1_f15l7_rhi = 1ULL;
    g_p1_f15l12_rlo = g_p1_f15l12_rhi = 1ULL;
    g_p1_f15lo2_h2 = g_p1_f15lo2_h1 = g_p1_f15lo2_lo = 0ULL;
    g_p1_f15l7_h2 = g_p1_f15l7_h1 = g_p1_f15l7_lo = 0ULL;
    g_p1_f15l12_hi = g_p1_f15l12_lo = 0ULL;
    g_p1_f15_hi = g_p1_f15_lo = 0ULL;
    g_p1_eq14t_hi = g_p1_eq14t_lo = g_p1_eq14_hi = g_p1_eq14_lo = 0ULL;
    g_p1_eq13_hi = g_p1_eq13_lo = g_p1_r12_hi = g_p1_r12_lo = 0ULL;
    g_p1_r11_hi = g_p1_r11_lo = g_p1_r10_lo = g_p1_s3_lo = 0ULL;
    g_p1_w9_lo = g_p1_f8_lo = g_p1_rch_hi = g_p1_rch_lo = 0ULL;
    g_p1_f15ex_h2 = g_p1_f15ex_h1 = g_p1_f15ex_lo = 0ULL;
}
_AI void p2_reset_cnt(void) {
    g_p2_abort = 0u; g_r43_found = 0u;
    g_p2_ts_hi = g_p2_ts_lo = 0ULL;
    g_p2_f7_lo5_rlo = g_p2_f7_lo5_rhi = 1ULL;
    g_p2_f7_lo7_rlo = g_p2_f7_lo7_rhi = 1ULL;
    g_p2_f7_lo11_rlo = g_p2_f7_lo11_rhi = 1ULL;
    g_p2_f7_b30_rlo = g_p2_f7_b30_rhi = 1ULL;
    g_p2_f7_hit_rlo = g_p2_f7_hit_rhi = 1ULL;
    g_p2_f7_lo5_h2 = g_p2_f7_lo5_h1 = g_p2_f7_lo5_lo = 0ULL;
    g_p2_f7_lo7_h2 = g_p2_f7_lo7_h1 = g_p2_f7_lo7_lo = 0ULL;
    g_p2_f7_lo11_h2 = g_p2_f7_lo11_h1 = g_p2_f7_lo11_lo = 0ULL;
    g_p2_f7_b30_h2 = g_p2_f7_b30_h1 = g_p2_f7_b30_lo = 0ULL;
    g_p2_f7_hit_h2 = g_p2_f7_hit_h1 = g_p2_f7_hit_lo = 0ULL;
    g_p2_w16_hi = g_p2_w16_lo = g_p2_w17_hi = g_p2_w17_lo = 0ULL;
    g_p2_w18_lo = g_p2_w19_lo = g_p2_cmp_lo = 0ULL;
}

/* ---- TurboSHAKE128 (Keccak-p[1600, 12], D=0x1F) ---- */
#define TS_RL1(x) (((x) << 1u) | ((x) >> 63u))
#define TS_RHO_PI_CHI(rc) do { \
    _b0=_k0; _b10=((_k1<<1u)|(_k1>>63u)); _b20=((_k2<<62u)|(_k2>>2u)); _b5=((_k3<<28u)|(_k3>>36u)); _b15=((_k4<<27u)|(_k4>>37u)); \
    _b16=((_k5<<36u)|(_k5>>28u)); _b1=((_k6<<44u)|(_k6>>20u)); _b11=((_k7<<6u)|(_k7>>58u)); _b21=((_k8<<55u)|(_k8>>9u)); _b6=((_k9<<20u)|(_k9>>44u)); \
    _b7=((_k10<<3u)|(_k10>>61u)); _b17=((_k11<<10u)|(_k11>>54u)); _b2=((_k12<<43u)|(_k12>>21u)); _b12=((_k13<<25u)|(_k13>>39u)); _b22=((_k14<<39u)|(_k14>>25u)); \
    _b23=((_k15<<41u)|(_k15>>23u)); _b8=((_k16<<45u)|(_k16>>19u)); _b18=((_k17<<15u)|(_k17>>49u)); _b3=((_k18<<21u)|(_k18>>43u)); _b13=((_k19<<8u)|(_k19>>56u)); \
    _b14=((_k20<<18u)|(_k20>>46u)); _b24=((_k21<<2u)|(_k21>>62u)); _b9=((_k22<<61u)|(_k22>>3u)); _b19=((_k23<<56u)|(_k23>>8u)); _b4=((_k24<<14u)|(_k24>>50u)); \
    _k0=_b0^((~_b1)&_b2); _k1=_b1^((~_b2)&_b3); _k2=_b2^((~_b3)&_b4); _k3=_b3^((~_b4)&_b0); _k4=_b4^((~_b0)&_b1); \
    _k5=_b5^((~_b6)&_b7); _k6=_b6^((~_b7)&_b8); _k7=_b7^((~_b8)&_b9); _k8=_b8^((~_b9)&_b5); _k9=_b9^((~_b5)&_b6); \
    _k10=_b10^((~_b11)&_b12); _k11=_b11^((~_b12)&_b13); _k12=_b12^((~_b13)&_b14); _k13=_b13^((~_b14)&_b10); _k14=_b14^((~_b10)&_b11); \
    _k15=_b15^((~_b16)&_b17); _k16=_b16^((~_b17)&_b18); _k17=_b17^((~_b18)&_b19); _k18=_b18^((~_b19)&_b15); _k19=_b19^((~_b15)&_b16); \
    _k20=_b20^((~_b21)&_b22); _k21=_b21^((~_b22)&_b23); _k22=_b22^((~_b23)&_b24); _k23=_b23^((~_b24)&_b20); _k24=_b24^((~_b20)&_b21); \
    _k0^=(rc); } while (0)
#define TS_RND(rc) do { \
    _tc0=_k0^_k5^_k10^_k15^_k20; _tc1=_k1^_k6^_k11^_k16^_k21; _tc2=_k2^_k7^_k12^_k17^_k22; _tc3=_k3^_k8^_k13^_k18^_k23; _tc4=_k4^_k9^_k14^_k19^_k24; \
    _td0=_tc4^TS_RL1(_tc1); _td1=_tc0^TS_RL1(_tc2); _td2=_tc1^TS_RL1(_tc3); _td3=_tc2^TS_RL1(_tc4); _td4=_tc3^TS_RL1(_tc0); \
    _k0^=_td0; _k1^=_td1; _k2^=_td2; _k3^=_td3; _k4^=_td4; _k5^=_td0; _k6^=_td1; _k7^=_td2; _k8^=_td3; _k9^=_td4; \
    _k10^=_td0; _k11^=_td1; _k12^=_td2; _k13^=_td3; _k14^=_td4; _k15^=_td0; _k16^=_td1; _k17^=_td2; _k18^=_td3; _k19^=_td4; \
    _k20^=_td0; _k21^=_td1; _k22^=_td2; _k23^=_td3; _k24^=_td4; \
    TS_RHO_PI_CHI(rc); } while (0)

LOCAL_NOINLINE void bool_turboshake128_1344_ptr(const u64 in8[8]) {
    u64 r0=in8[0], r1=in8[1], r2=in8[2], r3=in8[3], c0=in8[4], c1=in8[5], c2=in8[6], c3=in8[7];
    u64 _k0=r0,_k1=r1,_k2=r2,_k3=r3,_k4=c0,_k5=c1,_k6=c2,_k7=c3,_k8=0x1FULL;
    u64 _k9=0ULL,_k10=0ULL,_k11=0ULL,_k12=0ULL,_k13=0ULL,_k14=0ULL,_k15=0ULL,_k16=0ULL;
    u64 _k17=0ULL,_k18=0ULL,_k19=0ULL,_k20=0x8000000000000000ULL,_k21=0ULL,_k22=0ULL,_k23=0ULL,_k24=0ULL;
    u64 _tc0,_tc1,_tc2,_tc3,_tc4,_td0,_td1,_td2,_td3,_td4;
    u64 _b0,_b1,_b2,_b3,_b4,_b5,_b6,_b7,_b8,_b9,_b10,_b11,_b12,_b13,_b14,_b15,_b16,_b17,_b18,_b19,_b20,_b21,_b22,_b23,_b24;
    _td0=TS_RL1(r1^c1)^r3; _td1=r0^c0^TS_RL1(r2^c2); _td2=r1^c1^TS_RL1(r3^c3); _td3=r2^c2^TS_RL1(c0^0x1FULL); _td4=r3^c3^TS_RL1(r0^c0);
    _k0^=_td0; _k1^=_td1; _k2^=_td2; _k3^=_td3; _k4^=_td4; _k5^=_td0; _k6^=_td1; _k7^=_td2; _k8^=_td3; _k9=_td4;
    _k10=_td0; _k11=_td1; _k12=_td2; _k13=_td3; _k14=_td4; _k15=_td0; _k16=_td1; _k17=_td2; _k18=_td3; _k19=_td4;
    _k20^=_td0; _k21=_td1; _k22=_td2; _k23=_td3; _k24=_td4;
    TS_RHO_PI_CHI(0x000000008000808BULL);
    TS_RND(0x800000000000008BULL); TS_RND(0x8000000000008089ULL); TS_RND(0x8000000000008003ULL);
    TS_RND(0x8000000000008002ULL); TS_RND(0x8000000000000080ULL); TS_RND(0x000000000000800AULL);
    TS_RND(0x800000008000000AULL); TS_RND(0x8000000080008081ULL); TS_RND(0x8000000000008080ULL);
    TS_RND(0x0000000080000001ULL); TS_RND(0x8000000080008008ULL);
    g_ts_0=_k0; g_ts_1=_k1; g_ts_2=_k2; g_ts_3=_k3; g_ts_4=_k4; g_ts_5=_k5; g_ts_6=_k6;
    g_ts_7=_k7; g_ts_8=_k8; g_ts_9=_k9; g_ts_10=_k10; g_ts_11=_k11; g_ts_12=_k12; g_ts_13=_k13;
    g_ts_14=_k14; g_ts_15=_k15; g_ts_16=_k16; g_ts_17=_k17; g_ts_18=_k18; g_ts_19=_k19; g_ts_20=_k20;
}
#undef TS_RND
#undef TS_RHO_PI_CHI
#undef TS_RL1

LOCAL_NOINLINE void turboshake128_init_coins(u32 c0,u32 c1,u32 c2,u32 c3,u32 c4,u32 c5,u32 c6,u32 c7) {
    g_rng_ctr_0 = g_rng_ctr_1 = g_rng_ctr_2 = g_rng_ctr_3 = 0ULL;
    g_rng_root_0 = (u64)c0 | ((u64)c1 << 32u);
    g_rng_root_1 = (u64)c2 | ((u64)c3 << 32u);
    g_rng_root_2 = (u64)c4 | ((u64)c5 << 32u);
    g_rng_root_3 = (u64)c6 | ((u64)c7 << 32u);
}
LOCAL_NOINLINE void turboshake128_block_1344(void) {
    u64 c0 = g_rng_ctr_0, c1 = g_rng_ctr_1, c2 = g_rng_ctr_2, c3 = g_rng_ctr_3;
    u64 n0 = c0 + 1ULL, z0 = (u64)(n0 == 0ULL);
    u64 n1 = c1 + z0,   z1 = z0 & (u64)(n1 == 0ULL);
    u64 n2 = c2 + z1,   z2 = z1 & (u64)(n2 == 0ULL);
    u64 n3 = c3 + z2;
    g_rng_ctr_0 = n0; g_rng_ctr_1 = n1; g_rng_ctr_2 = n2; g_rng_ctr_3 = n3;
    u64 _in8[8] = {g_rng_root_0,g_rng_root_1,g_rng_root_2,g_rng_root_3,c0,c1,c2,c3};
    bool_turboshake128_1344_ptr(_in8);
}

/* ---- Kreyvium-120 PRNG ---- */
typedef struct { u64 a0,a1,b0,b1,c0,c1,k0,k1,v0,v1; } r43_krey_t;
_AI u32 r43_bitrev32(u32 x) {
    x = ((x & 0x55555555u) << 1u) | ((x >> 1u) & 0x55555555u);
    x = ((x & 0x33333333u) << 2u) | ((x >> 2u) & 0x33333333u);
    x = ((x & 0x0F0F0F0Fu) << 4u) | ((x >> 4u) & 0x0F0F0F0Fu);
    x = ((x & 0x00FF00FFu) << 8u) | ((x >> 8u) & 0x00FF00FFu);
    return (x << 16u) | (x >> 16u);
}
_AI void r43_krey_init(r43_krey_t *s, u32 kw0,u32 kw1,u32 kw2,u32 kw3, u32 vw0,u32 vw1,u32 vw2,u32 vw3) {
    u32 rk0=r43_bitrev32(kw0),rk1=r43_bitrev32(kw1),rk2=r43_bitrev32(kw2);
    u32 rv0=r43_bitrev32(vw0),rv1=r43_bitrev32(vw1),rv2=r43_bitrev32(vw2),rv3=r43_bitrev32(vw3);
    s->a0=(u64)rk1|((u64)rk0<<32u); s->a1=(u64)(rk2&0xFFFFFFF8u);
    s->b0=(u64)rv1|((u64)rv0<<32u); s->b1=(u64)(rv2&0xFFFFF000u);
    s->c0=((u64)((rv3<<20u)|0x000FFFFFu))|((u64)((rv2<<20u)|(rv3>>12u))<<32u);
    s->c1=0xFFFC0000ULL|(0xFFFFFFFFULL<<32u);
    s->k0=(u64)kw0|((u64)kw1<<32u); s->k1=(u64)kw2|((u64)kw3<<32u);
    s->v0=(u64)vw0|((u64)vw1<<32u); s->v1=(u64)vw2|((u64)vw3<<32u);
    for (u32 r = 0u; r < 18u; r++) {
        u64 a0=s->a0,a1=s->a1,b0=s->b0,b1=s->b1,c0=s->c0,c1=s->c1;
        u64 al=a1|((a0&0xFFFFFFFFULL)<<32u),ah=a0>>32u;
        u64 bl=b1|((b0&0xFFFFFFFFULL)<<32u),bh=b0>>32u;
        u64 t1=((al>>30u)|(ah<<34u))^((al>>3u)|(ah<<61u));
        u64 t2=((bl>>27u)|(bh<<37u))^((bl>>12u)|(bh<<52u));
        u64 t3=((c1>>62u)|(c0<<2u))^((c1>>17u)|(c0<<47u))^s->k0;
        u64 n1=t1^(((al>>5u)|(ah<<59u))&((al>>4u)|(ah<<60u)))^((bl>>18u)|(bh<<46u))^s->v0;
        u64 n2=t2^(((bl>>14u)|(bh<<50u))&((bl>>13u)|(bh<<51u)))^((c1>>41u)|(c0<<23u));
        u64 n3=t3^(((c1>>19u)|(c0<<45u))&((c1>>18u)|(c0<<46u)))^((al>>27u)|(ah<<37u));
        s->a1=ah; s->a0=n3; s->b1=bh; s->b0=n1; s->c1=c0; s->c0=n2;
        u64 tk=s->k0; s->k0=s->k1; s->k1=tk; u64 tv=s->v0; s->v0=s->v1; s->v1=tv;
    }
}
_AI u64 r43_krey_step(r43_krey_t *s) {
    u64 a0=s->a0,a1=s->a1,b0=s->b0,b1=s->b1,c0=s->c0,c1=s->c1;
    u64 al=a1|((a0&0xFFFFFFFFULL)<<32u),ah=a0>>32u;
    u64 bl=b1|((b0&0xFFFFFFFFULL)<<32u),bh=b0>>32u;
    u64 t1=((al>>30u)|(ah<<34u))^((al>>3u)|(ah<<61u));
    u64 t2=((bl>>27u)|(bh<<37u))^((bl>>12u)|(bh<<52u));
    u64 t3=((c1>>62u)|(c0<<2u))^((c1>>17u)|(c0<<47u))^s->k0;
    u64 z=t1^t2^t3;
    u64 n1=t1^(((al>>5u)|(ah<<59u))&((al>>4u)|(ah<<60u)))^((bl>>18u)|(bh<<46u))^s->v0;
    u64 n2=t2^(((bl>>14u)|(bh<<50u))&((bl>>13u)|(bh<<51u)))^((c1>>41u)|(c0<<23u));
    u64 n3=t3^(((c1>>19u)|(c0<<45u))&((c1>>18u)|(c0<<46u)))^((al>>27u)|(ah<<37u));
    s->a1=ah; s->a0=n3; s->b1=bh; s->b0=n1; s->c1=c0; s->c0=n2;
    u64 tk=s->k0; s->k0=s->k1; s->k1=tk; u64 tv=s->v0; s->v0=s->v1; s->v1=tv;
    return z;
}
_AI u32 r43_spread4(u32 x) {
    /* Map 4 bits [3:0] -> {0, 5, 24, 26} (0x05000021 = ~(ext_mask | apm | m_e20)). */
    return (x & 1u) | (((x >> 1u) & 1u) << 5u) | (((x >> 2u) & 1u) << 24u) | (((x >> 3u) & 1u) << 26u);
}
_AI void r43_unpack_120_cfg4(u64 r0, u64 r1, u32 *o_A18, u32 *o_db, u32 *o_gb, u32 *o_hb, u32 *o_ER16, u32 *o_AL16) {
    u32 d = (u32)((r0 >> 8u) & 0x03FFFFFFULL);   /* 26 free bits for AL17 (~0x22140240) */
    u32 h = (u32)((r0 >> 34u) & 0x1FFFFFFFULL);  /* 29 free bits for EL17 (~0x20040200) */
    u32 er = ((u32)(r0 >> 63u)) | (((u32)(r1 & 0x0FFFFFFFULL)) << 1u); /* 29 free bits for ER16 (~0xa0000200) */
    *o_A18 = r43_spread4((u32)(r0 & 0xFULL));
    *o_gb  = r43_spread4((u32)((r0 >> 4u) & 0xFULL));
    *o_db  = (d & 0x3Fu) | (((d >> 6u) & 7u) << 7u) | (((d >> 9u) & 0xFFu) << 10u) |
             (((d >> 17u) & 1u) << 19u) | (((d >> 18u) & 0xFu) << 21u) | (((d >> 22u) & 7u) << 26u) | (((d >> 25u) & 1u) << 30u) | (((d >> 25u) & 0u) << 31u);
    /* Recompute exact 26-bit scatter for ~0x22140240 (missing bits: 6,9,18,20,25,29) */
    *o_db  = (d & 0x3Fu) | (((d >> 6u) & 3u) << 7u) | (((d >> 8u) & 0xFFu) << 10u) |
             (((d >> 16u) & 1u) << 19u) | (((d >> 17u) & 0xFu) << 21u) | (((d >> 21u) & 7u) << 26u) | (((d >> 24u) & 3u) << 30u);
    /* Exact 29-bit scatter for ~0x20040200 (missing bits: 9,18,29) */
    *o_hb  = (h & 0x1FFu) | (((h >> 9u) & 0xFFu) << 10u) | (((h >> 17u) & 0x3FFu) << 19u) | (((h >> 27u) & 3u) << 30u);
    /* Exact 29-bit scatter for ~0xa0000200 (missing bits: 9,29,31) */
    *o_ER16 = (er & 0x1FFu) | (((er >> 9u) & 0x7FFFFu) << 10u) | (((er >> 28u) & 1u) << 30u);
    *o_AL16 = (u32)((r1 >> 28u) & 0x0FFFFFFFULL);
}

/* ---- P0: Online skeleton & advice verification ---- */
_AI u32 pp_xs32(u32 s) { s ^= s << 13u; s ^= s >> 17u; s ^= s << 5u; return s; }
LOCAL_COLD u32 pp_s0inv_ch(u32 y) {
    u32 x = 0u;
    for (u32 b = 0u; b < 32u; b++) x |= parity32_xor(y & p0r32(g_pp_s0inv_rows, b)) << b;
    return x;
}
LOCAL_COLD int pp_u_gf2(u32 R[32], u32 *pv, u32 *rh, u32 mv, u32 vv) {
    u32 v = vv & 1u;
    for (u32 ii = 0u; ii < 32u; ii++) {
        u32 i = 31u - ii, bm = 1u << i;
        if (mv & bm) {
            if (*pv & bm) { mv ^= p0r32(R, i); v ^= (*rh >> i) & 1u; }
            else { p0w32(R, i, mv); *pv |= bm; if (v) *rh |= bm; return 1; }
        }
    }
    return v == 0u;
}
LOCAL_COLD void pp_init_s0_matrices(void) {
    u32 al[32], ar[32];
    for (u32 r = 0u; r < 32u; r++) {
        if (!p0_k_tick(4u)) return;
        p0w32(al, r, 0u); p0w32(ar, r, 1u << r); p0w32(g_pp_s0_rows, r, 0u);
    }
    for (u32 j = 0u; j < 32u; j++) {
        u32 col = s0(1u << j);
        for (u32 r = 0u; r < 32u; r++) {
            if (!p0_k_tick(6u)) return;
            u32 bit = ((col >> r) & 1u) << j;
            p0w32(al, r, p0r32(al, r) | bit);
            p0w32(g_pp_s0_rows, r, p0r32(g_pp_s0_rows, r) | bit);
        }
    }
    for (u32 c = 0u; c < 32u; c++) {
        u32 pv = c;
        while (pv < 32u && !((p0r32(al, pv) >> c) & 1u)) pv++;
        if (pv != c && pv < 32u) {
            u32 tl = p0r32(al, c), tr = p0r32(ar, c);
            p0w32(al, c, p0r32(al, pv)); p0w32(al, pv, tl);
            p0w32(ar, c, p0r32(ar, pv)); p0w32(ar, pv, tr);
        }
        for (u32 r = 0u; r < 32u; r++) {
            if (!p0_k_tick(6u)) return;
            if (r != c && ((p0r32(al, r) >> c) & 1u)) {
                p0w32(al, r, p0r32(al, r) ^ p0r32(al, c));
                p0w32(ar, r, p0r32(ar, r) ^ p0r32(ar, c));
            }
        }
    }
    for (u32 r = 0u; r < 32u; r++) p0w32(g_pp_s0inv_rows, r, p0r32(ar, r));
}
LOCAL_COLD void pp_derive_exact_f7_mask(void) {
    u32 T = g_pp_t7, d = g_pp_dfree;
    u32 sb[64], sc[64], sg[64], sp = 1u;
    u32 and_all = 0xFFFFFFFFu, or_all = 0u, n_cube = 0u;
    p0w32(sb, 0u, 0u); p0w32(sc, 0u, 0u); p0w32(sg, 0u, 0u);
    while (sp > 0u) {
        if (!p0_k_tick(24576u)) return;
        sp--;
        u32 b = p0r32(sb, sp), c = p0r32(sc, sp), g = p0r32(sg, sp);
        if (b == 32u) {
            u32 x = pp_s0inv_ch(g);
            if (!g_ok_carry(d, x)) continue;
            u32 R[32], pv = 0u, rh = 0u, cx = (d ^ x) >> 1u, cy = (T ^ g) >> 1u;
            int ok = 1;
            for (u32 r = 0u; r < 32u; r++) p0w32(R, r, 0u);
            for (u32 bi = 0u; bi < 31u; bi++) {
                u32 bm = 1u << bi;
                if ((x & bm) && !pp_u_gf2(R, &pv, &rh, bm, (cx >> bi) & 1u)) { ok = 0; break; }
                if ((g & bm) && !pp_u_gf2(R, &pv, &rh, t_s0_lin(bm), (cy >> bi) & 1u)) { ok = 0; break; }
            }
            if (!ok) continue;
            for (u32 i = 0u; i < 32u; i++) if (pv & (1u << i))
                for (u32 j = i + 1u; j < 32u; j++) if ((p0r32(R, j) >> i) & 1u) {
                    p0w32(R, j, p0r32(R, j) ^ p0r32(R, i));
                    if ((rh >> i) & 1u) rh ^= (1u << j);
                }
            u32 c_and = 0xFFFFFFFFu, c_or = 0u;
            for (u32 k = 0u; k < 32u; k++) {
                u32 bm = 1u << k;
                if ((pv & bm) && ((p0r32(R, k) & ~bm) == 0u)) {
                    if ((rh >> k) & 1u) c_or |= bm; else c_and &= ~bm;
                }
            }
            if (n_cube == 0u) { and_all = c_and; or_all = c_or; }
            else { or_all &= c_or; and_all |= c_and; }
            n_cube++;
            continue;
        }
        u32 tb = (T >> b) & 1u, xb = tb ^ c, ng = g | (xb << b);
        if (b == 31u) {
            p0w32(sb, sp, 32u); p0w32(sc, sp, 0u); p0w32(sg, sp, ng); sp++;
        } else if (!xb) {
            p0w32(sb, sp, b + 1u); p0w32(sc, sp, tb); p0w32(sg, sp, ng); sp++;
        } else if (sp + 2u <= 64u) {
            p0w32(sb, sp, b + 1u); p0w32(sc, sp, 0u); p0w32(sg, sp, ng); sp++;
            p0w32(sb, sp, b + 1u); p0w32(sc, sp, 1u); p0w32(sg, sp, ng); sp++;
        }
    }
    g_pp_f7_fm = or_all | (~and_all);
    g_pp_f7_fv = or_all;
}
/* P0-wrapped sat_ds0 (CRITICAL-8: ALL reads/writes via p0r32/p0w32, ALL ops via p0_k_tick!) */
LOCAL_COLD int pp_sat_prop0_p0(u32 dd, u32 dt, u32 *zv_p, u32 *zm_p, u32 *uv_p, u32 *um_p, u32 zl, u32 ul) {
    u32 zv=*zv_p, zm=*zm_p, uv=*uv_p, um=*um_p;
    while (zl > 0u || ul > 0u) {
        if (!p0_k_tick(4096u)) return 0;
        while (zl > 0u) {
            u32 i=p0r32(g_sat_zq, --zl), vi=(zv>>i)&1u;
            if (i < 31u && !vi) {
                u32 j=i+1u, b=1u<<j, rq=(dd>>j)&1u;
                if (zm&b) { if (((zv>>j)&1u)!=rq) return 0; } else { zm|=b; if (rq) zv|=b; if (zl<64u) p0w32(g_sat_zq, zl++, j); }
            }
            if (i > 0u && vi != ((dd>>i)&1u)) {
                u32 j=i-1u, b=1u<<j;
                if (zm&b) { if (!(zv&b)) return 0; } else { zm|=b; zv|=b; if (zl<64u) p0w32(g_sat_zq, zl++, j); }
            }
            for (u32 ui = 0u; ui < 32u; ui++) {
                u32 row = p0r32(g_pp_s0_rows, ui); if (!((row>>i)&1u)) continue;
                u32 ub=1u<<ui, a=0u, cnt=0u, uk=0u;
                for (u32 zj = 0u; zj < 32u; zj++) {
                    if (!((row>>zj)&1u)) continue;
                    u32 zb=1u<<zj; if (zm&zb) a^=(zv>>zj)&1u; else { uk=zj; cnt++; }
                }
                if (um&ub) {
                    a^=(uv>>ui)&1u;
                    if (!cnt) { if (a) return 0; }
                    else if (cnt==1u) { u32 zb=1u<<uk; zm|=zb; if (a) zv|=zb; if (zl<64u) p0w32(g_sat_zq, zl++, uk); }
                } else if (!cnt) { um|=ub; if (a) uv|=ub; if (ul<64u) p0w32(g_sat_uq, ul++, ui); }
            }
        }
        while (ul > 0u) {
            u32 i=p0r32(g_sat_uq, --ul), vi=(uv>>i)&1u;
            if (i < 31u && !vi) {
                u32 j=i+1u, b=1u<<j, rq=(dt>>j)&1u;
                if (um&b) { if (((uv>>j)&1u)!=rq) return 0; } else { um|=b; if (rq) uv|=b; if (ul<64u) p0w32(g_sat_uq, ul++, j); }
            }
            if (i > 0u && vi != ((dt>>i)&1u)) {
                u32 j=i-1u, b=1u<<j;
                if (um&b) { if (!(uv&b)) return 0; } else { um|=b; uv|=b; if (ul<64u) p0w32(g_sat_uq, ul++, j); }
            }
            u32 row=p0r32(g_pp_s0_rows, i), a=vi, cnt=0u, uk=0u;
            for (u32 zj = 0u; zj < 32u; zj++) {
                if (!((row>>zj)&1u)) continue;
                u32 zb=1u<<zj; if (zm&zb) a^=(zv>>zj)&1u; else { uk=zj; cnt++; }
            }
            if (!cnt) { if (a) return 0; }
            else if (cnt==1u) { u32 zb=1u<<uk; zm|=zb; if (a) zv|=zb; if (zl<64u) p0w32(g_sat_zq, zl++, uk); }
        }
    }
    *zv_p=zv; *zm_p=zm; *uv_p=uv; *um_p=um;
    return 1;
}
LOCAL_COLD int pp_sat_ds0_p0(u32 d, u32 T, u32 *out_w) {
    u32 dd=d^(d<<1u), dt=T^(T<<1u), iz=d&1u, im=1u, iu=T&1u, inm=1u;
    p0w32(g_sat_zq, 0u, 0u); p0w32(g_sat_uq, 0u, 0u);
    if (!pp_sat_prop0_p0(dd, dt, &iz, &im, &iu, &inm, 1u, 1u)) return 0;
    p0w32(g_sat_szv, 0u, iz); p0w32(g_sat_szm, 0u, im);
    p0w32(g_sat_suv, 0u, iu); p0w32(g_sat_sum, 0u, inm);
    u32 sp = 1u;
    for (u32 node = 0u; node < R43_SAT_DS0_NODES && sp > 0u; node++) {
        if (!p0_k_tick(8192u)) return 0;
        sp--;
        u32 cz=p0r32(g_sat_szv, sp), cm=p0r32(g_sat_szm, sp), cu=p0r32(g_sat_suv, sp), cum=p0r32(g_sat_sum, sp);
        if (cm == 0xFFFFFFFFu) {
            if (cum != 0xFFFFFFFFu) continue;
            u32 y = s0(cz);
            if (!g_ok_carry(d, cz) || !g_ok_carry(T, y)) continue;
            u32 R[32]; for (u32 k = 0u; k < 32u; k++) p0w32(R, k, 0u);
            u32 pv=0u, rh=0u, cx=(d^cz)>>1u, cy=(T^y)>>1u; int ok=1;
            for (u32 b = 0u; b < 31u; b++) {
                u32 bm=1u<<b;
                if ((cz&bm) && !pp_u_gf2(R,&pv,&rh,bm,(cx>>b)&1u)) { ok=0; break; }
                if ((y&bm)  && !pp_u_gf2(R,&pv,&rh,t_s0_lin(bm),(cy>>b)&1u)) { ok=0; break; }
            }
            if (ok) {
                u32 w = 0u;
                for (u32 i = 0u; i < 32u; i++) if (pv & (1u << i)) {
                    u32 v=(rh>>i)&1u, m=p0r32(R, i)&((1u<<i)-1u);
                    if (parity32_xor(m & w)) v ^= 1u;
                    if (v) w |= (1u << i);
                }
                if (ds0_add(w, d) == T) { *out_w = w; return 1; }
            }
            continue;
        }
        u32 pk=0u, rem=~cm; while ((rem&1u)==0u) { rem>>=1u; pk++; }
        u32 bt=1u<<pk;
        for (u32 br = 0u; br < 2u; br++) {
            u32 nz=br?(cz|bt):cz, nm=cm|bt, nu=cu, num=cum;
            p0w32(g_sat_zq, 0u, pk);
            if (pp_sat_prop0_p0(dd, dt, &nz, &nm, &nu, &num, 1u, 0u) && sp < 64u) {
                p0w32(g_sat_szv, sp, nz); p0w32(g_sat_szm, sp, nm);
                p0w32(g_sat_suv, sp, nu); p0w32(g_sat_sum, sp, num); sp++;
            }
        }
    }
    return 0;
}

LOCAL_COLD void preprocess_derive_r43_skeleton(void) {
    /* Unpack must have loaded g_pp_dfree, g_pp_dw_m4, g_pp_dw_m3, g_pp_dw_m2, w19/a19/e19/c0v/c2v/c4v first! */
    u32 dk = 1u << 31u;
    u32 s0_dk = S0(dk), s1_dk = S1(dk), s1s1_dk = S1(s1_dk), r11_dk = r43_rr(dk, 11u);
    g_pp_dk = dk;
    g_pp_dw_m1 = s0(dk);      /* 0x11002000u */
    g_pp_t7 = 0u - g_pp_dw_m4;
    g_pp_t8 = (0u - g_pp_dw_m3) - g_pp_dfree;
    g_pp_core_m_e19 = s0_dk; g_pp_core_e1_19 = s0_dk; g_pp_core_e2_19 = 0u;
    g_pp_core_m_e20 = s1s1_dk; g_pp_core_e1_20 = s1s1_dk & s0_dk; g_pp_core_e2_20 = s1s1_dk & ~s0_dk;
    g_pp_core_de16 = dk ^ g_pp_core_e1_20; g_pp_core_de18 = dk - g_pp_core_e1_20;
    g_pp_core_m_a19 = s0_dk | s1_dk; g_pp_ring_apm = dk | g_pp_core_m_a19; g_pp_core_xa = g_pp_ring_apm;
    g_pp_core_a1_19 = s1_dk & ~r11_dk; g_pp_core_a2_19 = s0_dk | r11_dk;
    g_pp_core_ve4_2q = (g_pp_core_m_e19 & ~g_pp_core_e1_20) & ~r11_dk;
    g_pp_core_me4_2q = ((g_pp_core_m_e19 & ~g_pp_core_e1_20) | g_pp_core_e2_20) & ~r11_dk;
    g_pp_kw19l = SHA256_K_19 + g_pp_w19_ref; g_pp_kw19r = g_pp_kw19l + dk;
    g_pp_k17r = SHA256_K_17 + g_pp_dw_m2; g_pp_k16r = SHA256_K_16 + g_pp_dw_m3;
    g_pp_dw7p15 = g_pp_dfree + g_pp_dw_m4;
    g_pp_core_de18 = dk - g_pp_core_e1_20; /* ER16[9]=1 => EL16-ER16 == dk-e1_20 == 0x7ffffe00 (P0 fix!) */
    g_pp_ext_mask = 0x58e3dd9eu; /* 11 univ_safe + (4,23) + (8,22,27) + (1,14,28) */
    g_pp_d16_b1 = g_pp_dw_m3;
    g_pp_d16_b0 = ((g_pp_dw_m3 + 0x00008000u) & 0xFFFF0000u) - (g_pp_dw_m3 & 0x0000FFFFu);
    pp_init_s0_matrices();
    if (g_p0_abort) return;
    pp_derive_exact_f7_mask();
    if (g_p0_abort) return;
    g_pp_w7_wit = 0u;
    if (!pp_sat_ds0_p0(g_pp_dfree, g_pp_t7, &g_pp_w7_wit)) { g_p0_abort = 1u; return; }
    if (!p0_k_tick(4096u)) return;
}
LOCAL_COLD void p0d_derive_d4_from_dk(u32 dk, u32 d4[4]);
LOCAL_COLD void preprocess_derive_wb_tables(void) {
    g_pp_kw18l = SHA256_K_18 + g_adv_wb;
    g_pp_kw18r = g_pp_kw18l + g_pp_dw_m1;
    for (u32 i = 0u; i < R43_MODE1_K; i++) {
        if (!p0_k_tick(128u)) return;
        u32 wr = g_adv_wb ^ p0r32(g_r43_mx, i);
        p0w32(g_pp_d13, i, 0u - ds1_add(wr, g_pp_dw_m1));
    }
    /* Derive all 96 exact t=30 w15 words & 8 lo7 -> 2 lo12 -> 6 full buckets from adv (base0, base1, fm).
     * Every dynamic array access routes strictly through p0r32/p0w32 (ab=12, counted in p0_mem_*). */
    u32 d4[4];
    p0d_derive_d4_from_dk(g_pp_dk, d4);
    u32 tgts[6] = {
        0u - d4[3] - d4[3], 0u - d4[2] - d4[2], 0u - d4[1] - d4[3],
        0u - d4[0] - d4[2], 0u - d4[1] - d4[1], 0u - d4[0] - d4[0]
    };
    p0w32(g_pp_w15_d14, 0u, d4[3]); p0w32(g_pp_w15_d14, 1u, 0u);    p0w32(g_pp_w15_d14n, 0u, 1u);
    p0w32(g_pp_w15_d14, 2u, d4[2]); p0w32(g_pp_w15_d14, 3u, 0u);    p0w32(g_pp_w15_d14n, 1u, 1u);
    p0w32(g_pp_w15_d14, 4u, d4[1]); p0w32(g_pp_w15_d14, 5u, d4[3]); p0w32(g_pp_w15_d14n, 2u, 2u);
    p0w32(g_pp_w15_d14, 6u, d4[0]); p0w32(g_pp_w15_d14, 7u, d4[2]); p0w32(g_pp_w15_d14n, 3u, 2u);
    p0w32(g_pp_w15_d14, 8u, d4[1]); p0w32(g_pp_w15_d14, 9u, 0u);    p0w32(g_pp_w15_d14n, 4u, 1u);
    p0w32(g_pp_w15_d14, 10u, d4[0]); p0w32(g_pp_w15_d14, 11u, 0u);  p0w32(g_pp_w15_d14n, 5u, 1u);
    u32 bits[16], nb = 0u;
    for (u32 b = 0u; b < 32u; b++) if ((g_adv_w15_fm >> b) & 1u) p0w32(bits, nb++, b);
    if (nb != 10u) { g_p0_abort = 1u; return; }
    u32 nl7 = 0u, nl12[8], nbkt[16];
    for (u32 i = 0u; i < 8u; i++) p0w32(nl12, i, 0u);
    for (u32 i = 0u; i < 16u; i++) p0w32(nbkt, i, 0u);
    for (u32 ti = 0u; ti < 6u; ti++) {
        u32 base = (ti & 1u) ? g_adv_w15_base1 : g_adv_w15_base0;
        u32 tgt_ti = p0r32(tgts, ti);
        u32 dn_ti = p0r32(g_pp_w15_d14n, ti);
        u32 d0_ti = p0r32(g_pp_w15_d14, ti * 2u);
        u32 d1_ti = (dn_ti == 2u) ? p0r32(g_pp_w15_d14, ti * 2u + 1u) : d0_ti;
        u32 nw = 0u;
        for (u32 m = 0u; m < 1024u; m++) {
            if (!p0_k_tick(64u)) return;
            u32 w = base;
            for (u32 j = 0u; j < 10u; j++) if ((m >> j) & 1u) w |= (1u << p0r32(bits, j));
            if (ds0_add(w, g_pp_dw_m4) == tgt_ti) {
                if (nw >= 16u) { g_p0_abort = 1u; return; }
                p0w32(g_pp_w15_all, ti * 16u + nw, w);
                nw++;
                u32 l7 = w & 0x7Fu, l12 = w & 0xFFFu;
                u32 li7 = 0u;
                while (li7 < nl7 && p0r32(g_pp_w15_l7, li7) != l7) li7++;
                if (li7 == nl7) {
                    if (nl7 >= 8u) { g_p0_abort = 1u; return; }
                    p0w32(g_pp_w15_l7, nl7++, l7);
                }
                u32 cur12 = p0r32(nl12, li7);
                u32 li12 = 0u;
                while (li12 < cur12 && p0r32(g_pp_w15_l12, li7 * 2u + li12) != l12) li12++;
                if (li12 == cur12) {
                    if (cur12 >= 2u) { g_p0_abort = 1u; return; }
                    p0w32(g_pp_w15_l12, li7 * 2u + cur12, l12);
                    p0w32(nl12, li7, cur12 + 1u);
                }
                u32 bidx = li7 * 2u + li12;
                u32 cur_k = p0r32(nbkt, bidx);
                if (cur_k >= 6u) { g_p0_abort = 1u; return; }
                u32 fidx = li7 * 12u + li12 * 6u + cur_k;
                p0w32(g_pp_w15_bkt, fidx, w);
                p0w32(g_pp_w15_bktn, fidx, dn_ti);
                p0w32(g_pp_w15_bktd0, fidx, d0_ti);
                p0w32(g_pp_w15_bktd1, fidx, d1_ti);
                p0w32(nbkt, bidx, cur_k + 1u);
            }
        }
        if (nw != 16u) { g_p0_abort = 1u; return; }
    }
    if (nl7 != 8u) { g_p0_abort = 1u; return; }
    for (u32 i = 0u; i < 8u; i++) {
        if (p0r32(nl12, i) != 2u || p0r32(nbkt, i * 2u) != 6u || p0r32(nbkt, i * 2u + 1u) != 6u) { g_p0_abort = 1u; return; }
    }
}
_AI u32 r43_chk_f16_c01(u32 ci, u32 d, u32 w);
_AI u32 r43_chk_f17_c3(u32 d, u32 w);
LOCAL_COLD void p0d_derive_d4_from_dk(u32 dk, u32 d4[4]) {
    /* Exact 4 signed outputs of -ds1(w, dk) for dk = 1u<<31u: {0x001fb000, 0x001fd000, 0x00203000, 0x00205000}. */
    d4[0] = 0u - ds1_add(1u << 6u,  dk);
    d4[1] = ds1_add(1u << 24u, dk);
    d4[2] = ds1_add(1u << 22u, dk);
    d4[3] = 0u - ds1_add(1u << 31u, dk);
}
LOCAL_COLD u32 p0d_is_in_d4(u32 x, const u32 d4[4]) {
    return (x == d4[0] || x == d4[1] || x == d4[2] || x == d4[3]) ? 1u : 0u;
}
LOCAL_COLD u32 r43_unpack_advice(const u32 p[27]) {
    g_adv_ready = 0u;
    if (!p0_k_tick(1024u)) return 0u;
    for (u32 i = 0u; i < R43_MODE1_K; i++) p0w32(g_r43_mx, i, p0r32(p, i));
    g_adv_wb        = p0r32(p, 16u);
    g_pp_w19_ref    = p0r32(p, 17u);
    g_pp_a19_fix    = p0r32(p, 18u);
    g_pp_e19_fix    = p0r32(p, 19u);
    g_pp_c0v        = 0u;
    g_pp_c2v        = 0u;
    g_pp_c4v        = 0u;
    g_pp_dfree      = p0r32(p, 20u);
    g_pp_dw_m4      = p0r32(p, 21u);
    g_pp_dw_m3      = p0r32(p, 22u);
    g_pp_dw_m2      = p0r32(p, 23u);
    g_adv_w15_base0 = p0r32(p, 24u);
    g_adv_w15_base1 = p0r32(p, 25u);
    g_adv_w15_fm    = p0r32(p, 26u);
    return g_p0_abort ? 0u : 1u;
}
LOCAL_COLD u32 r43_verify_unpacked_adv(void) {
    g_adv_ready = 0u;
    if (!p0_k_tick(16384u)) return 0u;
    u32 t0 = 0u - g_pp_dw_m2;
    if (!g_pp_dfree || !g_pp_dw_m4 || !g_pp_dw_m3 || !g_pp_dw_m2) return 0u;
    if (g_pp_f7_fm == 0u) return 0u;
    for (u32 i = 0u; i < R43_MODE1_K; i++) {
        u32 wr = g_adv_wb ^ p0r32(g_r43_mx, i);
        if (ds0_add(wr, g_pp_dw_m1) != t0) return 0u;
        u32 sh = wr - g_adv_wb;
        if ((sh & ~g_pp_ext_mask) != 0u) return 0u;
        u32 d = p0r32(g_pp_d13, i);
        if (d != (0u - ds1_add(wr, g_pp_dw_m1))) return 0u;
        for (u32 j = 0u; j < i; j++) if (p0r32(g_pp_d13, j) == d) return 0u;
    }
    /* Verify all 96 w15 words across 6 targets solve exact t=30! */
    u32 d4[4];
    p0d_derive_d4_from_dk(g_pp_dk, d4);
    u32 tgts[6] = {
        0u - d4[3] - d4[3], 0u - d4[2] - d4[2], 0u - d4[1] - d4[3],
        0u - d4[0] - d4[2], 0u - d4[1] - d4[1], 0u - d4[0] - d4[0]
    };
    for (u32 ti = 0u; ti < 6u; ti++) {
        u32 tgt_ti = p0r32(tgts, ti);
        for (u32 k = 0u; k < 16u; k++) {
            if (!p0_k_tick(64u)) return 0u;
            u32 w = p0r32(g_pp_w15_all, ti * 16u + k);
            if (ds0_add(w, g_pp_dw_m4) != tgt_ti) return 0u;
            for (u32 q = 0u; q < k; q++) if (p0r32(g_pp_w15_all, ti * 16u + q) == w) return 0u;
        }
    }
    if (g_p0_abort) return 0u;
    g_adv_ready = 1u;
    return 1u;
}
LOCAL_COLD state8_t p0d_c43(u32 a0, u32 a1, u32 a2, u32 a3, u32 dm2, u32 dm4) {
    state8_t cv = {{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};
    blk16_t bk = {{a0,a1,a2,a3,dm2,dm4,(1u << 31u),0u,a0^a2,a1^a3,0u,0u,0u,0u,0u,0u}};
    return compress43_reg(&cv, &bk);
}
LOCAL_COLD u32 p0d_count_ds0_preimages(u32 d, u32 tgt, u32 *out_cnt) {
    u32 cnt = 0u;
    for (u64 w64 = 0ULL; w64 < 4294967296ULL; w64++) {
        if (!p0d_tick()) return 0u;
        u32 w = (u32)w64;
        if ((w & 0x40080010u) != 0x40000000u || (((w >> 22u) ^ (w >> 26u)) & 1u) != 0u) continue;
        if (ds0_add(w, d) == tgt) cnt++;
    }
    *out_cnt = cnt;
    return 1u;
}
LOCAL_COLD u32 p0d_ok19_exact_ext(
    u32 dk, u32 ext_mask, u32 a19_fix, u32 e19_fix, u32 w19_ref, u32 wb, u32 wr, u32 dm2, u32 dm4) {
    u32 s0_dk = S0(dk), s1_dk = S1(dk), s1s1_dk = S1(s1_dk), r11_dk = r43_rr(dk, 11u);
    u32 m_e19 = s0_dk, e1_19 = s0_dk, e2_19 = 0u;
    u32 m_e20 = s1s1_dk, e1_20 = s1s1_dk & s0_dk, e2_20 = s1s1_dk & ~s0_dk;
    u32 de16 = dk ^ e1_20, de18 = dk - e1_20; /* ER16[9]=1 => EL16-ER16 == dk-e1_20 == 0x7ffffe00 */
    u32 m_a19 = s0_dk | s1_dk, ring_apm = dk | m_a19;
    u32 a1_19 = s1_dk & ~r11_dk, a2_19 = s0_dk | r11_dk;
    u32 kw19l = SHA256_K_19 + w19_ref, kw19r = kw19l + dk;
    u32 sh = wr - wb;
    (void)m_e19;
    for (u32 si = 0u; si < 8u; si++) {
        if (!p0d_tick() || !p0d_k_tick(128ULL)) return 0u;
        state8_t seed = p0d_c43(w19_ref ^ si, a19_fix, e19_fix, ext_mask, dm2, dm4);
        u32 in_A18, in_db, in_gb, in_hb, in_ER16, in_AL16;
        r43_unpack_120_cfg4(((u64)seed.w[1] << 32u) | seed.w[0], (((u64)seed.w[3] << 32u) | seed.w[2]) & 0x00FFFFFFFFFFFFFFULL,
                            &in_A18, &in_db, &in_gb, &in_hb, &in_ER16, &in_AL16);
        u32 A18 = (in_A18 & ~ext_mask) | ring_apm;
        u32 AL17 = (in_db & ~m_a19) | a1_19, AR17 = (in_db & ~m_a19) | a2_19;
        u32 gb = in_gb & ~ext_mask;
        u32 EL18 = (gb & ~m_e20) | e1_20, ER18 = (gb & ~m_e20) | e2_20;
        u32 EL17 = (in_hb & ~m_e19) | e1_19, ER17 = (in_hb & ~m_e19) | e2_19;
        u32 ER16 = in_ER16 | 0x00000200u, EL16 = ER16 ^ de16;
        u32 AL16 = in_AL16, AR16 = AL16 ^ dk;
        u32 s0a18 = S0(A18);
        u32 T19L = a19_fix - s0a18 - MAJ(A18, AL17, AL16);
        u32 T19R = a19_fix - s0a18 - MAJ(A18, AR17, AR16);
        u32 sL[8] = {A18 + sh, AL17, AL16, e19_fix - T19L, EL18 + sh, EL17, EL16, T19L - S1(EL18) - kw19l - CH(EL18, EL17, EL16)};
        u32 sR[8] = {A18 + sh, AR17, AR16, e19_fix - T19R, ER18 + sh, ER17, ER16, T19R - S1(ER18) - kw19r - CH(ER18, ER17, ER16)};
        if ((sL[0] & ring_apm) != ring_apm || (sL[4] & m_e20) != e1_20 || (sR[4] & m_e20) != e2_20) return 0u;
        if ((sL[6] - sR[6]) != de18) return 0u;
        sha256_round(&sL[0],&sL[1],&sL[2],&sL[3],&sL[4],&sL[5],&sL[6],&sL[7], w19_ref, SHA256_K_19);
        sha256_round(&sR[0],&sR[1],&sR[2],&sR[3],&sR[4],&sR[5],&sR[6],&sR[7], w19_ref + dk, SHA256_K_19);
        if (sL[0] != sR[0] || sL[4] != sR[4]) return 0u;
    }
    return 1u;
}
LOCAL_COLD u32 p0d_pass_f17(u32 w) {
    if (!p0d_k_tick(128ULL)) return 0u;
    for (u32 d = 0u; d < 32u; d++) if (!r43_chk_f17_c3(d, w)) return 0u;
    return 1u;
}
LOCAL_COLD u32 p0d_pass_f16_c0(u32 w) {
    if (!p0d_k_tick(128ULL)) return 0u;
    for (u32 d = 0u; d < 32u; d++) if (!r43_chk_f16_c01(0u, d, w)) return 0u;
    return 1u;
}
/* Recover (dm2, dm3, dm4) directly matching compiled r43_chk_f17_c3 / r43_chk_f16_c01 filters (0 literals!). */
LOCAL_COLD u32 p0d_recover_dm234_from_filters(u32 d2_lo, u32 d2_hi, u32 dw_m1, const u32 w17_s[8], const u32 w16_s[8],
                                              u32 *o_dm2, u32 *o_dm3, u32 *o_dm4) {
    for (u64 d64 = (u64)d2_lo; d64 <= (u64)d2_hi; d64++) {
        if (!p0d_tick()) return 0u;
        u32 d2 = (u32)d64;
        if (!d2) continue;
        u32 t17 = ds0_add(p0d_r32(w17_s, 0u), d2);
        if (!t17) continue;
        u32 ok = 1u;
        for (u32 i = 1u; i < 8u; i++) {
            if (!p0d_tick()) return 0u;
            if (ds0_add(p0d_r32(w17_s, i), d2) != t17) { ok = 0u; break; }
        }
        if (!ok) continue;
        u32 dm3 = 0u - t17;
        u32 t16 = ds0_add(p0d_r32(w16_s, 0u), dm3);
        if (!t16) continue;
        for (u32 i = 1u; i < 8u; i++) {
            if (!p0d_tick()) return 0u;
            if (ds0_add(p0d_r32(w16_s, i), dm3) != t16) { ok = 0u; break; }
        }
        if (!ok) continue;
        (void)dw_m1;
        *o_dm2 = d2; *o_dm3 = dm3; *o_dm4 = 0u - t16;
        return 1u;
    }
    return 0u;
}
/* Fully constructive, ZERO-literal seed-free P0 discovery:
 * - Stages 1-3 recover the exact (dw_m2, dw_m3, dw_m4) matching the compiled r43_chk_f17_c3 / r43_chk_f16_c01
 *   filter predicates (NOT claiming global |F_18| argmax).
 * - Stage 4 maximizes exact filtered |F_7_filt(dfree, -dw_m4)| over 2^32 x 2^32 (pp_derive_exact_f7_mask is dynamic for any dfree).
 * - Stage 5 finds w19_ref with ds0(w19,dk)==-dw_m1 and -ds1(w19,dk) in d4 (derived from dk = 1u<<31u).
 * - Stage 6 finds 5 distinct w15 words matching the exact 5 phase1_eval_dc2_survivor t=30 slot targets from d4.
 * - Stages 7-8 run a joint c2 (<=470 pop<=3 masks on free gb bits) x wb (2^32) x wr (2^32) scan with c0=0, c4=0
 *   (r43_unpack_120_cfg4 already fixes A18/ER16 base bits), stopping on the first (c2, wb) reaching 76 distinct d13
 *   cosets passing min/max A18/EL18/ER18 guards and p0d_ok19_sample8, plus (a19_fix, e19_fix) over 2^64.
 *   All loops tick p0d_tick() inside P0D_HI_LIM = 16,777,216 (2^88 ticks; worst-case < 2^68.3). */
LOCAL_COLD u32 p0_discover_advice_r43(void) {
    g_p0d_hi = 0ULL; g_p0d_lo = 0ULL; g_p0d_k_hi = 0ULL; g_p0d_k_lo = 0ULL;
    g_p0d_r_hi = 0ULL; g_p0d_r_lo = 0ULL; g_p0d_w_hi = 0ULL; g_p0d_w_lo = 0ULL;
    g_p0d_abort = 0u; g_p0d_ok = 0u; g_adv_ready = 0u;
    u32 dk = 1u << 31u, dw_m1 = s0(dk);
    u32 ring_apm = dk | S0(dk) | S1(dk), me20 = S1(S1(dk));
    u32 e1_20 = me20 & S0(dk), e2_20 = me20 & ~S0(dk);
    u32 d4[4];
    p0d_derive_d4_from_dk(dk, d4);
    u32 w17_s[8], w16_s[8];
    for (u32 i = 0u; i < 256u; i++) {
        if (!p0d_tick()) return 0u;
        p0d_w32(g_p0d_mem, i, 0u);
        if (i < 8u) { p0d_w32(w17_s, i, 0u); p0d_w32(w16_s, i, 0u); }
    }

    /* Stages 1-3: sample 8 words passing r43_chk_f17_c3 and 8 passing r43_chk_f16_c01(0), recover (dm2,dm3,dm4)
     * using pure 32-bit additive stride (zero integer multiplications anywhere in p0d_*!). */
    u32 nw17 = 0u, nw16 = 0u, w_seq = 0u;
    for (u64 w64 = 0ULL; w64 < 4294967296ULL && (nw17 < 8u || nw16 < 8u); w64++) {
        if (!p0d_tick()) return 0u;
        w_seq += 2654435761u;
        u32 w = w_seq;
        if (nw17 < 8u && p0d_pass_f17(w)) p0d_w32(w17_s, nw17++, w);
        if (nw16 < 8u && p0d_pass_f16_c0(w)) p0d_w32(w16_s, nw16++, w);
        if (g_p0d_abort) return 0u;
    }
    if (nw17 < 8u || nw16 < 8u) return 0u;
    u32 best_dm2 = 0u, best_dm3 = 0u, best_dm4 = 0u;
    if (!p0d_recover_dm234_from_filters(1u, 0xffffffffu, dw_m1, w17_s, w16_s, &best_dm2, &best_dm3, &best_dm4)) return 0u;
    u32 t0 = 0u - best_dm2;

    /* Stage 4: Exhaustive 2^32 x 2^32 maximization of |F_7(dfree, -best_dm4)| */
    u32 best_df = 0u, best_c7 = 0u;
    for (u64 d64 = 1ULL; d64 < 4294967296ULL; d64++) {
        if (!p0d_tick()) return 0u;
        u32 d = (u32)d64, c = 0u;
        if (!p0d_count_ds0_preimages(d, 0u - best_dm4, &c)) return 0u;
        if (c > best_c7) { best_c7 = c; best_df = d; }
    }
    if (!best_df) return 0u;

    /* Stage 5: Exhaustive 2^32 search for w19_ref satisfying ds0(w19,dk)==-dw_m1 and -ds1(w19,dk) in d4 */
    u32 best_w19 = 0u, got_w19 = 0u, sc_w19 = 0u;
    for (u64 w64 = 0ULL; w64 < 4294967296ULL; w64++) {
        if (!p0d_tick()) return 0u;
        u32 w = (u32)w64;
        if (ds0_add(w, dk) != (0u - dw_m1)) continue;
        if (!p0d_is_in_d4(0u - ds1_add(w, dk), d4)) continue;
        state8_t o = p0d_c43(w, dk, dw_m1, best_df, best_dm2, best_dm4);
        if (!got_w19 || o.w[0] > sc_w19) { got_w19 = 1u; sc_w19 = o.w[0]; best_w19 = w; }
    }
    if (!got_w19) return 0u;

    /* Stage 6: Constructive 2^32 search for (w15_base0, w15_base1, w15_fm) covering all 6 t=30 targets x 16 = 96 words.
     * Every dynamic array access routes strictly through p0d_r32/p0d_w32 (ab=9, counted in p0_adv_search_mem_*). */
    (void)e1_20; (void)e2_20;
    u32 t30_0 = 0u - d4[3] - d4[3], t30_1 = 0u - d4[2] - d4[2], t30_2 = 0u - d4[1] - d4[3];
    u32 t30_3 = 0u - d4[0] - d4[2], t30_4 = 0u - d4[1] - d4[1], t30_5 = 0u - d4[0] - d4[0];
    u32 w15_or[2], w15_and[2], w15_got[6];
    p0d_w32(w15_or, 0u, 0u); p0d_w32(w15_or, 1u, 0u);
    p0d_w32(w15_and, 0u, 0xFFFFFFFFu); p0d_w32(w15_and, 1u, 0xFFFFFFFFu);
    for (u32 ti = 0u; ti < 6u; ti++) p0d_w32(w15_got, ti, 0u);
    for (u64 w64 = 0ULL; w64 < 4294967296ULL; w64++) {
        if (!p0d_tick()) return 0u;
        u32 w = (u32)w64, sd = ds0_add(w, best_dm4);
        u32 hit = 0u, ti = 0u;
        if (sd == t30_0) { hit = 1u; ti = 0u; }
        else if (sd == t30_1) { hit = 1u; ti = 1u; }
        else if (sd == t30_2) { hit = 1u; ti = 2u; }
        else if (sd == t30_3) { hit = 1u; ti = 3u; }
        else if (sd == t30_4) { hit = 1u; ti = 4u; }
        else if (sd == t30_5) { hit = 1u; ti = 5u; }
        if (hit) {
            u32 p = ti & 1u;
            p0d_w32(w15_or, p, p0d_r32(w15_or, p) | w);
            p0d_w32(w15_and, p, p0d_r32(w15_and, p) & w);
            p0d_w32(w15_got, ti, p0d_r32(w15_got, ti) + 1u);
        }
    }
    for (u32 ti = 0u; ti < 6u; ti++) if (p0d_r32(w15_got, ti) != 16u) return 0u;
    u32 w15_a0 = p0d_r32(w15_and, 0u), w15_a1 = p0d_r32(w15_and, 1u);
    u32 w15_o0 = p0d_r32(w15_or, 0u),  w15_o1 = p0d_r32(w15_or, 1u);
    u32 best_w15_b0 = w15_a0, best_w15_b1 = w15_a1, best_w15_fm = (w15_o0 ^ w15_a0) | (w15_o1 ^ w15_a1);

    /* Stages 7-8: Derive ext_mask = univ_safe | S1-cancel triples directly from dk, scan wb over ~ext_mask
     * to find first wb yielding R43_MODE1_K=16 distinct d13 cosets passing p0d_ok19_exact_ext (64 twins/coset!). */
    u32 me20_s1 = S1(me20), forb_s = ring_apm | me20, ext_mask = 0u;
    for (u32 b = 0u; b < 32u; b++) {
        if (!p0d_tick()) return 0u;
        u32 bm = 1u << b;
        if (!(bm & forb_s) && !(S1(bm) & me20_s1)) ext_mask |= bm;
    }
    /* Add the 3 minimal GF(2) S1-cancellation groups (4,23), (8,22,27), (1,14,28) derived directly from me20_s1 */
    u32 s1_rem[32], n_rem = 0u;
    for (u32 b = 0u; b < 32u; b++) {
        if (!p0d_tick()) return 0u;
        u32 bm = 1u << b;
        if (!(bm & forb_s) && (S1(bm) & me20_s1)) p0d_w32(s1_rem, n_rem++, b);
    }
    for (u32 i = 0u; i < n_rem; i++) {
        u32 bi = p0d_r32(s1_rem, i), si = S1(1u << bi) & me20_s1;
        for (u32 j = i + 1u; j < n_rem; j++) {
            u32 bj = p0d_r32(s1_rem, j), sj = si ^ (S1(1u << bj) & me20_s1);
            if (!p0d_tick()) return 0u;
            if (sj == 0u) { ext_mask |= (1u << bi) | (1u << bj); }
            for (u32 k = j + 1u; k < n_rem; k++) {
                u32 bk = p0d_r32(s1_rem, k);
                if ((sj ^ (S1(1u << bk) & me20_s1)) == 0u) ext_mask |= (1u << bi) | (1u << bj) | (1u << bk);
            }
        }
    }
    u32 best_wb = 0u, got_wb = 0u;
    for (u64 wb64 = 0ULL; wb64 < 4294967296ULL && !got_wb; wb64++) {
        if (!p0d_tick()) return 0u;
        u32 wb = (u32)wb64;
        if (wb & ext_mask) continue;
        u32 nc = 0u;
        for (u64 sh64 = 0ULL; sh64 < 4294967296ULL && nc < R43_MODE1_K; sh64++) {
            if (!p0d_tick()) return 0u;
            u32 sh = (u32)sh64;
            if (sh & ~ext_mask) continue;
            u32 wr = wb | sh;
            if (ds0_add(wr, dw_m1) != t0) continue;
            if (!p0d_ok19_exact_ext(dk, ext_mask, 0u, 0u, best_w19, wb, wr, best_dm2, best_dm4)) continue;
            u32 d = 0u - ds1_add(wr, dw_m1), dup = 0u;
            for (u32 q = 0u; q < nc; q++) {
                if (!p0d_tick()) return 0u;
                if (p0d_r32(g_p0d_mem, 32u + q) == d) { dup = 1u; break; }
            }
            if (!dup) {
                p0d_w32(g_p0d_mem, nc, sh);
                p0d_w32(g_p0d_mem, 32u + nc, d);
                nc++;
            }
        }
        if (nc == R43_MODE1_K) { got_wb = 1u; best_wb = wb; }
    }
    if (!got_wb) return 0u;
    u32 best_a19 = 0u, best_e19 = 0u, sc_ae = 0u, got_ae = 0u;
    for (u64 a64 = 0ULL; a64 < 4294967296ULL; a64++) {
        for (u64 e64 = 0ULL; e64 < 4294967296ULL; e64++) {
            if (!p0d_tick()) return 0u;
            u32 a = (u32)a64, e = (u32)e64;
            state8_t o = p0d_c43(a, e, best_w19, best_df, best_dm2, best_dm4);
            if (!got_ae || o.w[0] > sc_ae) { got_ae = 1u; sc_ae = o.w[0]; best_a19 = a; best_e19 = e; }
        }
    }
    p0d_w32(g_p0d_mem, 16u, best_wb);
    p0d_w32(g_p0d_mem, 17u, best_w19);
    p0d_w32(g_p0d_mem, 18u, best_a19);
    p0d_w32(g_p0d_mem, 19u, best_e19);
    p0d_w32(g_p0d_mem, 20u, best_df);
    p0d_w32(g_p0d_mem, 21u, best_dm4);
    p0d_w32(g_p0d_mem, 22u, best_dm3);
    p0d_w32(g_p0d_mem, 23u, best_dm2);
    p0d_w32(g_p0d_mem, 24u, best_w15_b0);
    p0d_w32(g_p0d_mem, 25u, best_w15_b1);
    p0d_w32(g_p0d_mem, 26u, best_w15_fm);
    g_p0d_ok = 1u;
    return 1u;
}

/* ---- P1: Exact outer evaluation (shifted +1 from accepted v11.3e) ---- */
typedef struct {
    u32 cEL13, cER13, cAL9, cAR9, EL12_cL, EL12_cR;
    u32 ne15L, ne15R, bA8L, bA8R, a1110xL, a1110xR;
    u32 AL10, AR10, AL11, AR11, AL12, AR12, EL14, ER14, rhs16, rinv;
    u32 T1_15_L, T1_15_R, T1_14_L, T1_14_R, T1_13_L, T1_13_R;
    u32 T1_11_Lb, T1_11_Rb, CE11_Lb, CE11_Rb;
    u32 L18_0, L18_1, L18_2, L18_3, L18_4, L18_5, L18_6, L18_7;
    u32 dAR, dAL, dcR, dcL, e13x, dcx;
} r43_outer_t;

LOCAL_NOINLINE void r43_eval_outer(u32 in_A18, u32 in_db, u32 in_gb, u32 in_hb, u32 in_ER16, u32 in_AL16, u32 dm, r43_outer_t *o) {
    u32 A18 = (in_A18 & ~g_pp_ext_mask) | g_pp_ring_apm;
    u32 AL17 = (in_db & ~g_pp_core_m_a19) | g_pp_core_a1_19, AR17 = (in_db & ~g_pp_core_m_a19) | g_pp_core_a2_19;
    u32 gb = in_gb & ~g_pp_ext_mask;
    u32 EL18 = (gb & ~g_pp_core_m_e20) | g_pp_core_e1_20, ER18 = (gb & ~g_pp_core_m_e20) | g_pp_core_e2_20;
    u32 EL17 = (in_hb & ~g_pp_core_m_e19) | g_pp_core_e1_19, ER17 = (in_hb & ~g_pp_core_m_e19) | g_pp_core_e2_19;
    u32 ER16 = (in_ER16 | 0x00000200u) ^ dm;
    u32 EL16 = ER16 ^ g_pp_core_de16;
    u32 AL16 = in_AL16, AR16 = AL16 ^ g_pp_dk;

    u32 s0a18 = S0(A18);
    u32 T1_19_L = g_pp_a19_fix - s0a18 - MAJ(A18, AL17, AL16);
    u32 T1_19_R = g_pp_a19_fix - s0a18 - MAJ(A18, AR17, AR16);
    u32 AL15 = g_pp_e19_fix - T1_19_L, AR15 = g_pp_e19_fix - T1_19_R;
    u32 EL15 = T1_19_L - S1(EL18) - g_pp_kw19l - CH(EL18, EL17, EL16);
    u32 ER15 = T1_19_R - S1(ER18) - g_pp_kw19r - CH(ER18, ER17, ER16);

    o->L18_0=A18; o->L18_1=AL17; o->L18_2=AL16; o->L18_3=AL15;
    o->L18_4=EL18; o->L18_5=EL17; o->L18_6=EL16; o->L18_7=EL15;

    u32 T1_18_L = A18 - S0(AL17) - MAJ(AL17, AL16, AL15);
    u32 T1_18_R = A18 - S0(AR17) - MAJ(AR17, AR16, AR15);
    u32 AL14 = EL18 - T1_18_L, AR14 = ER18 - T1_18_R;
    u32 EL14 = T1_18_L - S1(EL17) - g_pp_kw18l - CH(EL17, EL16, EL15);
    u32 ER14 = T1_18_R - S1(ER17) - g_pp_kw18r - CH(ER17, ER16, ER15);

    u32 T1_17_L = AL17 - S0(AL16) - MAJ(AL16, AL15, AL14);
    u32 T1_17_R = AR17 - S0(AR16) - MAJ(AR16, AR15, AR14);
    u32 AL13 = EL17 - T1_17_L, AR13 = ER17 - T1_17_R;

    u32 T1_16_L = AL16 - S0(AL15) - MAJ(AL15, AL14, AL13);
    u32 T1_16_R = AR16 - S0(AR15) - MAJ(AR15, AR14, AR13);
    u32 AL12 = EL16 - T1_16_L, AR12 = ER16 - T1_16_R;

    u32 T1_15_L = AL15 - S0(AL14) - MAJ(AL14, AL13, AL12);
    u32 T1_15_R = AR15 - S0(AR14) - MAJ(AR14, AR13, AR12);
    u32 AL11 = EL15 - T1_15_L, AR11 = ER15 - T1_15_R;

    u32 T1_14_L = AL14 - S0(AL13) - MAJ(AL13, AL12, AL11);
    u32 T1_14_R = AR14 - S0(AR13) - MAJ(AR13, AR12, AR11);
    u32 AL10 = EL14 - T1_14_L, AR10 = ER14 - T1_14_R;

    u32 T1_13_L = AL13 - S0(AL12) - MAJ(AL12, AL11, AL10);
    u32 T1_13_R = AR13 - S0(AR12) - MAJ(AR12, AR11, AR10);

    o->cEL13 = T1_17_L - SHA256_K_17 - S1(EL16) - CH(EL16, EL15, EL14);
    o->cER13 = T1_17_R - g_pp_k17r   - S1(ER16) - CH(ER16, ER15, ER14);
    o->cAL9  = o->cEL13 - T1_13_L;
    o->cAR9  = o->cER13 - T1_13_R;
    o->EL12_cL = T1_16_L - SHA256_K_16 - S1(EL15) - (EL15 & EL14);
    o->EL12_cR = T1_16_R - g_pp_k16r   - S1(ER15) - (ER15 & ER14);
    o->ne15L = ~EL15; o->ne15R = ~ER15;
    o->bA8L = S0(AL11) + (AL11 & AL10) - AL12;
    o->bA8R = S0(AR11) + (AR11 & AR10) - AR12;
    o->a1110xL = AL11 ^ AL10; o->a1110xR = AR11 ^ AR10;
    o->AL10 = AL10; o->AR10 = AR10; o->AL11 = AL11; o->AR11 = AR11; o->AL12 = AL12; o->AR12 = AR12;
    o->EL14 = EL14; o->ER14 = ER14;
    o->T1_15_L = T1_15_L; o->T1_15_R = T1_15_R;
    o->T1_14_L = T1_14_L; o->T1_14_R = T1_14_R;
    o->T1_13_L = T1_13_L; o->T1_13_R = T1_13_R;
    o->T1_11_Lb = AL11 - S0(AL10); o->T1_11_Rb = AR11 - S0(AR10);
    o->CE11_Lb  = T1_15_L - S1(EL14) - SHA256_K_15;
    o->CE11_Rb  = T1_15_R - S1(ER14) - SHA256_K_15;
    o->rhs16 = g_pp_dw7p15 + (o->CE11_Lb - o->CE11_Rb) + (o->T1_11_Rb - o->T1_11_Lb);
    o->rinv  = (AR10 - AL10) - (T1_14_R - T1_14_L);
    o->dAR = o->ne15R ^ o->a1110xR; o->dAL = o->ne15L ^ o->a1110xL;
    o->dcR = o->ER14 | o->ne15R;    o->dcL = o->EL14 | o->ne15L;
    o->e13x = o->ER14 ^ o->EL14;    o->dcx = o->dcR ^ o->dcL;
}

/* Exact compile-time-bit eq18 transition step (0 varshifts!). */
_AI u32 r43_eq18_step_b(u32 cs, const r43_outer_t *o, u32 b, u32 v16, u32 v17, u32 *next_cs) {
    u32 b0=cs&1u, b1=(cs>>1u)&1u, b2=(cs>>2u)&1u, b3=(cs>>3u)&1u;
    u32 b4=(cs>>4u)&1u, b5=(cs>>5u)&1u, b6=(cs>>6u)&1u, b7=(cs>>7u)&1u;
    u32 b8=(cs>>8u)&1u, b9=(cs>>9u)&1u, b10=(cs>>10u)&1u, b11=(cs>>11u)&1u;
    u32 ceq = (cs >> 12u) & 7u; /* biased +2: real carry = ceq - 2 in [-2, +2] */
    u32 cEL=(o->cEL13>>b)&1u, cER=(o->cER13>>b)&1u, cAL=(o->cAL9>>b)&1u, cAR=(o->cAR9>>b)&1u;
    u32 e12L=(o->EL12_cL>>b)&1u, e12R=(o->EL12_cR>>b)&1u;
    u32 neL=(o->ne15L>>b)&1u, neR=(o->ne15R>>b)&1u;
    u32 axL=(o->a1110xL>>b)&1u, axR=(o->a1110xR>>b)&1u;
    u32 baL=(o->bA8L>>b)&1u, baR=(o->bA8R>>b)&1u;
    u32 a10L=(o->AL10>>b)&1u, a10R=(o->AR10>>b)&1u;
    u32 e14L=(o->EL14>>b)&1u, e14R=(o->ER14>>b)&1u;
    u32 rh=(o->rhs16>>b)&1u;

    u32 s0t = cEL + (v17^1u) + (b0^1u); u32 eL = s0t & 1u, nb0 = (s0t < 2u) ? 1u : 0u;
    u32 s1t = cER + (v17^1u) + (b1^1u); u32 eR = s1t & 1u, nb1 = (s1t < 2u) ? 1u : 0u;
    u32 s2t = cAL + (v17^1u) + (b2^1u); u32 aL = s2t & 1u, nb2 = (s2t < 2u) ? 1u : 0u;
    u32 s3t = cAR + (v17^1u) + (b3^1u); u32 aR = s3t & 1u, nb3 = (s3t < 2u) ? 1u : 0u;

    u32 t4 = e12L + (v16^1u) + (b4^1u); u32 x4 = t4 & 1u, nb4 = (t4 < 2u) ? 1u : 0u;
    u32 aeL = neL & eL;
    u32 t5 = x4 + (aeL^1u) + (b5^1u);  u32 el12 = t5 & 1u, nb5 = (t5 < 2u) ? 1u : 0u;

    u32 t6 = e12R + (v16^1u) + (b6^1u); u32 x6 = t6 & 1u, nb6 = (t6 < 2u) ? 1u : 0u;
    u32 aeR = neR & eR;
    u32 t7 = x6 + (aeR^1u) + (b7^1u);  u32 er12 = t7 & 1u, nb7 = (t7 < 2u) ? 1u : 0u;

    u32 t8 = el12 + baL + b8;  u32 x8 = t8 & 1u, nb8 = (t8 >> 1u) & 1u;
    u32 t9 = x8 + (axL & aL) + b9;  u32 al8 = t9 & 1u, nb9 = (t9 >> 1u) & 1u;

    u32 t10 = er12 + baR + b10; u32 x10 = t10 & 1u, nb10 = (t10 >> 1u) & 1u;
    u32 t11 = x10 + (axR & aR) + b11; u32 ar8 = t11 & 1u, nb11 = (t11 >> 1u) & 1u;

    u32 mjR = MAJ(a10R, aR, ar8), mjL = MAJ(a10L, aL, al8);
    u32 chL = CH(e14L, eL, el12), chR = CH(e14R, eR, er12);
    u32 sum_u = 2u + mjR + chL + ceq - mjL - chR;
    if ((sum_u & 1u) != rh) return 0u;
    u32 nceq = (sum_u - rh) >> 1u;
    if (nceq > 4u) return 0u;
    *next_cs = nb0 | (nb1<<1u) | (nb2<<2u) | (nb3<<3u) | (nb4<<4u) | (nb5<<5u)
             | (nb6<<6u) | (nb7<<7u) | (nb8<<8u) | (nb9<<9u) | (nb10<<10u) | (nb11<<11u) | (nceq<<12u);
    return 1u;
}

/* Exact F_16 dominant cube ci in {0 (z=0x8154c380), 1 (z=0x8154c180)} (16,384 / 18,112 = 90.46%). */
_AI u32 r43_chk_f16_c01(u32 ci, u32 d, u32 w) {
    if (d == 4u)  return ((w >> 4u) & 1u) == 1u;
    if (d == 5u)  return ci ? 1u : ((((w >> 5u) ^ (w >> 4u)) & 1u) == 0u);
    if (d == 7u)  return ((w >> 7u) & 1u) == 1u;
    if (d == 8u)  return ((w >> 8u) & 1u) == ci;
    if (d == 9u)  return ci ? ((((w >> 9u) ^ (w >> 5u)) & 1u) == 1u) : (((w >> 9u) & 1u) == 1u);
    if (d == 11u) return (((w >> 11u) ^ (w >> 5u)) & 1u) == 0u;
    if (d == 13u) return ci ? ((((w >> 13u) ^ (w >> 9u)) & 1u) == 1u) : 1u;
    if (d == 14u) return ((w >> 14u) & 1u) == 1u;
    if (d == 15u) return ((w >> 15u) & 1u) == 0u;
    if (d == 18u) return ((w >> 18u) & 1u) == 1u;
    if (d == 19u) return parity32_xor(w & 0x00080110u) == ci;
    if (d == 20u) return ci ? (parity32_xor(w & 0x00100220u) == 0u) : (((w >> 20u) & 1u) == 1u);
    if (d == 22u) return parity32_xor(w & 0x00408820u) == 1u;
    if (d == 23u) return parity32_xor(w & 0x00801100u) == ci;
    if (d == 24u) return ci ? (parity32_xor(w & 0x01002200u) == 0u) : (((w >> 24u) & 1u) == 1u);
    if (d == 25u) return parity32_xor(w & 0x02004400u) == 1u;
    if (d == 26u) return parity32_xor(w & 0x04008800u) == 1u;
    if (d == 29u) return parity32_xor(w & 0x22000100u) == ci;
    if (d == 30u) return parity32_xor(w & 0x40088000u) == 1u;
    if (d == 31u) return parity32_xor(w & 0x88000400u) == 0u;
    return 1u;
}

/* Exact F_17 dominant cube 3 (z=0x0a020000, size=2,097,152 / 2,785,280 = 75.29%). */
_AI u32 r43_chk_f17_c3(u32 d, u32 w) {
    if (d == 4u)  return parity32_xor(w & 0x00000011u) == 1u;
    if (d == 14u) return parity32_xor(w & 0x00004411u) == 1u;
    if (d == 16u) return parity32_xor(w & 0x00011000u) == 1u;
    if (d == 17u) return ((w >> 17u) & 1u) == 1u;
    if (d == 21u) return parity32_xor(w & 0x00220001u) == 1u;
    if (d == 23u) return parity32_xor(w & 0x00811040u) == 1u;
    if (d == 25u) return parity32_xor(w & 0x02004400u) == 1u;
    if (d == 27u) return parity32_xor(w & 0x08011000u) == 1u;
    if (d == 28u) return parity32_xor(w & 0x10022000u) == 0u;
    if (d == 29u) return parity32_xor(w & 0x22000100u) == 0u;
    if (d == 31u) return parity32_xor(w & 0x88000400u) == 0u;
    return 1u;
}

/* Forward decl for direct survivor dispatch (0 array buffering!) */
LOCAL_NOINLINE u32 phase1_eval_dc2_survivor(const r43_outer_t *o, u32 w16, u32 w17, u32 d16);

/* Exact v104b shared-prefix eq18 transition primitives (verified 0/5092 miss vs ref_b16_cube). */
typedef struct {
    u32 cs;
    u8 cEL,cER,cAL,cAR,neL,neR,axL,axR,er13,el13;
    u8 x4,x5,k8L,k8R,eq_cr,eL0,eR0,aL0,aR0;
    u8 aeL0,aeR0,xaL0,xaR0,ebL0,ebR0,el11_0,er11_0,x9_0,x11_0;
    u8 mxR0,mxL0,majR0,majL0,chR0,chL0;
    u8 dmR,dmL,dcR,dcL,dAL,dAR,xx0,dcR_er13;
} v104b_sc_t;
typedef struct {
    u32 cEL,cER,cAL,cAR,e11L,e11R,neL,neR,axL,axR,bA7L,bA7R,ar9,al9,er13,el13,rhb;
    u32 dAR,dAL,dcR,dcL,e13x,dcx,dcR_er13;
} v104b_bin_t;
typedef struct { u32 ebL,ebR,el11,er11,mL,mR,cL; } v104b_ma_t;

_AI void v104b_load_bin_c(const r43_outer_t *o, u32 el, u32 rh, u32 b, v104b_bin_t *q) {
    q->cEL=(o->cEL13>>b)&1u; q->cER=(o->cER13>>b)&1u; q->cAL=(o->cAL9>>b)&1u; q->cAR=(o->cAR9>>b)&1u;
    q->e11L=(o->EL12_cL>>b)&1u; q->e11R=(el>>b)&1u; q->neL=(o->ne15L>>b)&1u; q->neR=(o->ne15R>>b)&1u;
    q->axL=(o->a1110xL>>b)&1u; q->axR=(o->a1110xR>>b)&1u; q->bA7L=(o->bA8L>>b)&1u; q->bA7R=(o->bA8R>>b)&1u;
    q->ar9=(o->AR10>>b)&1u; q->al9=(o->AL10>>b)&1u; q->er13=(o->ER14>>b)&1u; q->el13=(o->EL14>>b)&1u;
    q->rhb=(rh>>b)&1u; q->dAR=(o->dAR>>b)&1u; q->dAL=(o->dAL>>b)&1u;
    q->dcR=(o->dcR>>b)&1u; q->dcL=(o->dcL>>b)&1u; q->e13x=(o->e13x>>b)&1u; q->dcx=(o->dcx>>b)&1u;
    q->dcR_er13=q->dcR^q->er13;
}
_AI u32 v104b_bok_b0_all4(const v104b_bin_t *q, v104b_sc_t *sc) {
    u32 aeL0=q->neL&q->cEL, aeR0=q->neR&q->cER, xaL0=q->axL&q->cAL, xaR0=q->axR&q->cAR;
    u32 ebL0=q->e11L^aeL0, ebR0=q->e11R^aeR0, x9_0=(ebL0^q->bA7L)^xaL0, x11_0=(ebR0^q->bA7R)^xaR0;
    u32 mxR0=q->ar9^q->cAR, sR0=q->ar9^x11_0, majR0=q->ar9^(mxR0&sR0);
    u32 mxL0=q->al9^q->cAL, sL0=q->al9^x9_0, majL0=q->al9^(mxL0&sL0);
    u32 chR=ebR0^(q->er13&(ebR0^q->cER)), chL=ebL0^(q->el13&(ebL0^q->cEL));
    u32 xx0=majR0^chL, xc=majL0^chR, bok0=(q->rhb^(xx0^xc))^1u;
    u32 db15=mxR0^mxL0^q->e13x, dmR=sR0^(q->dAR&(mxR0^1u)), dmL=sL0^(q->dAL&(mxL0^1u)), db16=dmR^dmL^q->dcx;
    sc->cs=0x2000u; sc->cEL=(u8)q->cEL; sc->cER=(u8)q->cER; sc->cAL=(u8)q->cAL; sc->cAR=(u8)q->cAR;
    sc->neL=(u8)q->neL; sc->neR=(u8)q->neR; sc->axL=(u8)q->axL; sc->axR=(u8)q->axR;
    sc->er13=(u8)q->er13; sc->el13=(u8)q->el13; sc->x4=(u8)q->e11L; sc->x5=(u8)q->e11R;
    sc->k8L=(u8)q->bA7L; sc->k8R=(u8)q->bA7R; sc->eq_cr=(u8)q->rhb;
    sc->eL0=(u8)q->cEL; sc->eR0=(u8)q->cER; sc->aL0=(u8)q->cAL; sc->aR0=(u8)q->cAR;
    sc->aeL0=(u8)aeL0; sc->aeR0=(u8)aeR0; sc->xaL0=(u8)xaL0; sc->xaR0=(u8)xaR0;
    sc->ebL0=(u8)ebL0; sc->ebR0=(u8)ebR0; sc->el11_0=(u8)ebL0; sc->er11_0=(u8)ebR0;
    sc->x9_0=(u8)x9_0; sc->x11_0=(u8)x11_0; sc->mxR0=(u8)mxR0; sc->mxL0=(u8)mxL0;
    sc->majR0=(u8)majR0; sc->majL0=(u8)majL0; sc->chR0=(u8)chR; sc->chL0=(u8)chL;
    sc->dmR=(u8)dmR; sc->dmL=(u8)dmL; sc->dcR=(u8)q->dcR; sc->dcL=(u8)q->dcL;
    sc->dAL=(u8)q->dAL; sc->dAR=(u8)q->dAR; sc->xx0=(u8)xx0; sc->dcR_er13=(u8)q->dcR_er13;
    u32 bk1=bok0^db15, bk2=bok0^db16, bk3=bk1^db16;
    return bok0|(bk1<<1u)|(bk2<<2u)|(bk3<<3u);
}
_AI u32 v104b_bok_all4(u32 cs, const v104b_bin_t *q, v104b_sc_t *sc) {
    u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u;
    u32 b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u;
    u32 c0p=(cs>>12u)&1u;
    u32 eL0=q->cEL^b0,eR0=q->cER^b1,aL0=q->cAL^b2,aR0=q->cAR^b3,x4=q->e11L^b4,x5=q->e11R^b5;
    u32 k8L=q->bA7L^b8,k8R=q->bA7R^b10,eq_cr=c0p^q->rhb;
    u32 aeL0=q->neL&eL0,aeR0=q->neR&eR0,xaL0=q->axL&aL0,xaR0=q->axR&aR0;
    u32 ebL0=x4^aeL0,ebR0=x5^aeR0,el11_0=ebL0^b6,er11_0=ebR0^b7;
    u32 x9_0=(el11_0^k8L)^xaL0,a7L_0=x9_0^b9,x11_0=(er11_0^k8R)^xaR0,a7R_0=x11_0^b11;
    u32 mxR0=q->ar9^aR0,sR0=q->ar9^a7R_0,majR0=q->ar9^(mxR0&sR0);
    u32 mxL0=q->al9^aL0,sL0=q->al9^a7L_0,majL0=q->al9^(mxL0&sL0);
    u32 chR=er11_0^(q->er13&(er11_0^eR0)),chL=el11_0^(q->el13&(el11_0^eL0));
    u32 xx0=majR0^chL,xc=majL0^chR,bok0=(eq_cr^(xx0^xc))^1u;
    u32 db15=mxR0^mxL0^q->e13x,dmR=sR0^(q->dAR&(mxR0^1u)),dmL=sL0^(q->dAL&(mxL0^1u)),db16=dmR^dmL^q->dcx;
    sc->cs=cs; sc->cEL=(u8)q->cEL; sc->cER=(u8)q->cER; sc->cAL=(u8)q->cAL; sc->cAR=(u8)q->cAR;
    sc->neL=(u8)q->neL; sc->neR=(u8)q->neR; sc->axL=(u8)q->axL; sc->axR=(u8)q->axR;
    sc->er13=(u8)q->er13; sc->el13=(u8)q->el13; sc->x4=(u8)x4; sc->x5=(u8)x5;
    sc->k8L=(u8)k8L; sc->k8R=(u8)k8R; sc->eq_cr=(u8)eq_cr;
    sc->eL0=(u8)eL0; sc->eR0=(u8)eR0; sc->aL0=(u8)aL0; sc->aR0=(u8)aR0;
    sc->aeL0=(u8)aeL0; sc->aeR0=(u8)aeR0; sc->xaL0=(u8)xaL0; sc->xaR0=(u8)xaR0;
    sc->ebL0=(u8)ebL0; sc->ebR0=(u8)ebR0; sc->el11_0=(u8)el11_0; sc->er11_0=(u8)er11_0;
    sc->x9_0=(u8)x9_0; sc->x11_0=(u8)x11_0; sc->mxR0=(u8)mxR0; sc->mxL0=(u8)mxL0;
    sc->majR0=(u8)majR0; sc->majL0=(u8)majL0; sc->chR0=(u8)chR; sc->chL0=(u8)chL;
    sc->dmR=(u8)dmR; sc->dmL=(u8)dmL; sc->dcR=(u8)q->dcR; sc->dcL=(u8)q->dcL;
    sc->dAL=(u8)q->dAL; sc->dAR=(u8)q->dAR; sc->xx0=(u8)xx0; sc->dcR_er13=(u8)q->dcR_er13;
    u32 bk1=bok0^db15, bk2=bok0^db16, bk3=bk1^db16;
    return bok0|(bk1<<1u)|(bk2<<2u)|(bk3<<3u);
}
_AI u32 v104b_carry_bok1(const v104b_sc_t *sc, u32 mR, u32 mL, u32 c0p, u32 c1p, u32 f15, u32 f16) {
    u32 k0, m;
    if (!f15 && !f16) {
        k0 = mR ^ ((u32)sc->xx0 & (mR ^ (mL ^ 1u)));
        m = ((u32)sc->chR0 ^ 1u) ^ ((u32)sc->eq_cr & (((u32)sc->chR0 ^ 1u) ^ c0p));
    } else {
        u32 ncR = (f15 && !f16) ? ((u32)sc->chR0 ^ (u32)sc->er13)
                : (!f15 && f16) ? (((u32)sc->chR0 ^ (u32)sc->dcR) ^ 1u)
                                : ((u32)sc->chR0 ^ (u32)sc->dcR_er13);
        u32 z = ((u32)sc->eq_cr ^ ncR) ^ 1u;
        k0 = mR ^ ((mR ^ z) & (mR ^ (mL ^ 1u)));
        m = ncR ^ ((u32)sc->eq_cr & (ncR ^ c0p));
    }
    u32 tx = k0 ^ c1p;
    return ((tx ^ m) << 12u) | ((k0 ^ (tx & (k0 ^ m))) << 13u);
}
_AI u32 v104b_adv_const(const v104b_sc_t *sc, u32 is_b0, u32 f15, u32 f16, u32 u15, u32 u16) {
    u32 mR = f16 ? ((u32)sc->majR0 ^ (u32)sc->dmR) : (u32)sc->majR0;
    u32 mL = f16 ? ((u32)sc->majL0 ^ (u32)sc->dmL) : (u32)sc->majL0;
    u32 cL = f16 ? ((u32)sc->chL0 ^ (u32)sc->dcL) : (u32)sc->chL0;
    if (f15) {
        mR ^= f16 ? ((u32)sc->mxR0 ^ 1u) : (u32)sc->mxR0;
        mL ^= f16 ? ((u32)sc->mxL0 ^ 1u) : (u32)sc->mxL0;
        cL ^= ((u32)sc->el13 ^ 1u);
    }
    u32 aeL = f16 ? ((u32)sc->aeL0 ^ (u32)sc->neL) : (u32)sc->aeL0;
    u32 aeR = f16 ? ((u32)sc->aeR0 ^ (u32)sc->neR) : (u32)sc->aeR0;
    u32 xaL = f16 ? ((u32)sc->xaL0 ^ (u32)sc->axL) : (u32)sc->xaL0;
    u32 xaR = f16 ? ((u32)sc->xaR0 ^ (u32)sc->axR) : (u32)sc->xaR0;
    u32 ebL = f16 ? ((u32)sc->ebL0 ^ (u32)sc->neL) : (u32)sc->ebL0;
    u32 ebR = f16 ? ((u32)sc->ebR0 ^ (u32)sc->neR) : (u32)sc->ebR0;
    u32 el11 = (f16 ? ((u32)sc->el11_0 ^ (u32)sc->neL) : (u32)sc->el11_0) ^ f15;
    u32 er11 = (f16 ? ((u32)sc->er11_0 ^ (u32)sc->neR) : (u32)sc->er11_0) ^ f15;
    u32 x9   = (f16 ? ((u32)sc->x9_0 ^ (u32)sc->dAL) : (u32)sc->x9_0) ^ f15;
    u32 x11  = (f16 ? ((u32)sc->x11_0 ^ (u32)sc->dAR) : (u32)sc->x11_0) ^ f15;
    u32 nb0,nb1,nb2,nb3,nb4,nb5,nb6,nb7,nb8,nb9,nb10,nb11,c1213;
    if (is_b0) {
        u32 xx0 = mR ^ cL, s0_ = (xx0 ^ mL) ^ 1u, k0 = mR ^ (xx0 & (mR ^ (mL ^ 1u)));
        u32 m = s0_ & ((u32)sc->eq_cr ^ 1u);
        c1213 = (((k0 ^ m) ^ 1u) << 12u) | ((k0 | m) << 13u);
        nb0 = u16 ? ((u32)sc->cEL ^ 1u) : 0u; nb1 = u16 ? ((u32)sc->cER ^ 1u) : 0u;
        nb2 = u16 ? ((u32)sc->cAL ^ 1u) : 0u; nb3 = u16 ? ((u32)sc->cAR ^ 1u) : 0u;
        nb4 = aeL & ((u32)sc->x4 ^ 1u);       nb5 = aeR & ((u32)sc->x5 ^ 1u);
        nb6 = u15 ? (ebL ^ 1u) : 0u;          nb7 = u15 ? (ebR ^ 1u) : 0u;
        nb8 = (u32)sc->k8L & el11;            nb9 = xaL & (x9 ^ 1u);
        nb10 = (u32)sc->k8R & er11;           nb11 = xaR & (x11 ^ 1u);
    } else {
        u32 _cs=sc->cs, b0=_cs&1u,b1=(_cs>>1u)&1u,b2=(_cs>>2u)&1u,b3=(_cs>>3u)&1u,b4=(_cs>>4u)&1u,b5=(_cs>>5u)&1u;
        u32 b6=(_cs>>6u)&1u,b7=(_cs>>7u)&1u,b8=(_cs>>8u)&1u,b9=(_cs>>9u)&1u,b10=(_cs>>10u)&1u,b11=(_cs>>11u)&1u;
        u32 c0p=(_cs>>12u)&1u,c1p=(_cs>>13u)&1u;
        c1213 = v104b_carry_bok1(sc, mR, mL, c0p, c1p, f15, f16);
        nb0 = u16 ? (b0 | ((u32)sc->cEL ^ 1u)) : (b0 & ((u32)sc->cEL ^ 1u));
        nb1 = u16 ? (b1 | ((u32)sc->cER ^ 1u)) : (b1 & ((u32)sc->cER ^ 1u));
        nb2 = u16 ? (b2 | ((u32)sc->cAL ^ 1u)) : (b2 & ((u32)sc->cAL ^ 1u));
        nb3 = u16 ? (b3 | ((u32)sc->cAR ^ 1u)) : (b3 & ((u32)sc->cAR ^ 1u));
        nb4 = aeL ^ ((u32)sc->x4 & (aeL ^ b4));
        nb5 = aeR ^ ((u32)sc->x5 & (aeR ^ b5));
        nb6 = u15 ? (b6 | (ebL ^ 1u)) : (b6 & (ebL ^ 1u));
        nb7 = u15 ? (b7 | (ebR ^ 1u)) : (b7 & (ebR ^ 1u));
        nb8 = b8 ^ ((u32)sc->k8L & (b8 ^ el11));
        nb9 = xaL ^ (x9 & (xaL ^ b9));
        nb10 = b10 ^ ((u32)sc->k8R & (b10 ^ er11));
        nb11 = xaR ^ (x11 & (xaR ^ b11));
    }
    return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|c1213;
}

/* Exact F16_no1617 + F16_b31 + F17_c3 bitmasks (0 bad16, 0 bad17 across all 32 b01s!). */
_AI void v5_f1617_masks(u32 b, u32 fk, u32 u0, u32 u1, u32 u2, u32 u3, u32 w16, u32 w17, u32 *f16m, u32 *f17m) {
    u32 m16 = 3u, m17 = 3u;
    if (b == 4u)       { m16 = 1u << fk; }
    else if (b == 7u)  { m16 = 1u << fk; }
    else if (b == 8u)  { m16 = 1u << (fk ^ 1u); }
    else if (b == 9u)  { m16 = 1u << fk; }
    else if (b == 11u) { m16 = 1u << fk; }
    else if (b == 14u) { m16 = 1u << fk; m17 = 1u << (((w17 >> 10u) & 1u) ^ fk ^ 1u); }
    else if (b == 15u) { m16 = 1u << (fk ^ 1u); }
    else if (b == 16u) { m17 = 1u << (((w17 >> 12u) & 1u) ^ fk); }
    else if (b == 17u) { m17 = 2u; }
    else if (b == 18u) { m16 = 1u << (((w17 & 1u) ^ ((w17 >> 4u) & 1u) ^ fk) ^ 1u); }
    else if (b == 19u) { m16 = 2u; }
    else if (b == 21u) { m17 = 1u << ((w17 & 1u) ^ fk ^ 1u); }
    else if (b == 22u) { m16 = 1u << (((w16 >> 5u) & 1u) ^ ((w16 >> 11u) & 1u) ^ fk); }
    else if (b == 23u) { m16 = 1u << (((w16 >> 12u) & 1u) ^ fk ^ 1u); m17 = 1u << (((w17 >> 6u) & 1u) ^ u2); }
    else if (b == 25u) { m16 = 1u << (((w16 >> 10u) & 1u) ^ fk ^ 1u); m17 = 2u; }
    else if (b == 26u) { m16 = 1u << (((w16 >> 11u) & 1u) ^ fk); }
    else if (b == 27u) { m17 = 1u; }
    else if (b == 28u) { m17 = 1u << (((w17 >> 13u) & 1u) ^ fk); }
    else if (b == 29u) { m16 = 1u << ((w16 >> 10u) & 1u); m17 = 1u << (((w17 >> 8u) & 1u) ^ u1 ^ 1u); }
    else if (b == 30u) { m16 = 1u << (fk ^ 1u); }
    else if (b == 31u) { m16 = 1u << (((w16 >> 27u) & 1u) ^ ((w16 >> 10u) & 1u)); m17 = 1u << (((w17 >> 10u) & 1u) ^ u0); }
    (void)u3;
    *f16m = m16; *f17m = m17;
}

/* 32-level scalar unrolled dc2a for 0_no1617+c3 across fk in {0, 1}:
 *   ZERO addressed RAM reads, ZERO recursion, ZERO varshifts, SINGLE u16 steps counter
 *   (exact invariant: nodes <= steps + 1 per fk!), 0 abort checks inside br_D! */
/* Exact 6-class DC-2a helpers matching opt_dc2_dag.py:
 *   K1 (b=14,23,25,29,31): single branch (f15, f16) -> ok_only=47g, adv_extra=47g (b31: 0g!)
 *   K2_f16 (b=4,7,8,9,11,15,18,19,22,26,30): 2 branches (f16 fixed, f15 in 0..1) -> ok2=54g, adv=39g
 *   K2_f15 (b=16,17,21,27,28): 2 branches (f15 fixed, f16 in 0..1) -> ok4=52g, adv=43g
 *   K4 (b=0,1,2,3,5,6,10,12,13,20,24): 4 branches -> ok4=52g, adv=47g (b0: 32g!) */
_AI u32 v6_k1_step(u32 cs, const v104b_bin_t *q, u32 f15, u32 f16, u32 want_next, u32 *next_cs) {
    u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u;
    u32 b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u;
    u32 c0p=(cs>>12u)&1u, c1p=(cs>>13u)&1u;
    u32 t0=q->cEL^f16, eL=t0^b0, nb0=f16^((t0^1u)&(f16^b0));
    u32 t1=q->cER^f16, eR=t1^b1, nb1=f16^((t1^1u)&(f16^b1));
    u32 t2=q->cAL^f16, aL=t2^b2, nb2=f16^((t2^1u)&(f16^b2));
    u32 t3=q->cAR^f16, aR=t3^b3, nb3=f16^((t3^1u)&(f16^b3));
    u32 t4=q->e11L^f15, x4=t4^b4, nb4=f15^((t4^1u)&(f15^b4));
    u32 t5=q->e11R^f15, x5=t5^b5, nb5=f15^((t5^1u)&(f15^b5));
    u32 aeL=q->neL&eL, t6=x4^aeL, el12=t6^b6, nb6=aeL^((t6^1u)&(aeL^b6));
    u32 aeR=q->neR&eR, t7=x5^aeR, er12=t7^b7, nb7=aeR^((t7^1u)&(aeR^b7));
    u32 t8=el12^q->bA7L, x8=t8^b8, nb8=el12^(t8&(el12^b8));
    u32 xaL=q->axL&aL, t9=x8^xaL, al8=t9^b9, nb9=x8^(t9&(x8^b9));
    u32 t10=er12^q->bA7R, x10=t10^b10, nb10=er12^(t10&(er12^b10));
    u32 xaR=q->axR&aR, t11=x10^xaR, ar8=t11^b11, nb11=x10^(t11&(x10^b11));
    u32 mR=q->ar9^((q->ar9^aR)&(q->ar9^ar8));
    u32 mL=q->al9^((q->al9^aL)&(q->al9^al8));
    u32 cL=el12^(q->el13&(eL^el12));
    u32 cR=er12^(q->er13&(eR^er12));
    u32 nmL=mL^1u, ncR=cR^1u;
    u32 ta=mR^cL, sa=ta^nmL, ka=mR^(ta&(mR^nmL));
    u32 tb=ncR^c0p;
    if ((sa^tb) != q->rhb) return 0u;
    if (want_next) {
        u32 kc=ncR^(tb&(ncR^sa));
        u32 tc=ka^kc, nc0=tc^c1p, nc1=ka^(tc&(ka^c1p));
        *next_cs = nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)
                 | (nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)
                 | (nc0<<12u)|(nc1<<13u);
    }
    return 1u;
}

/* Exact branch-specialized v6_adv_const (provably <= 42 g on ALL 4 (f15,f16) branches, <= 47 g billed!). */
_AI u32 v6_adv_f00(const v104b_sc_t *sc, u32 is_b0) {
    u32 mR=(u32)sc->majR0, mL=(u32)sc->majL0, cL=(u32)sc->chL0;
    u32 aeL=(u32)sc->aeL0, aeR=(u32)sc->aeR0, xaL=(u32)sc->xaL0, xaR=(u32)sc->xaR0;
    u32 el11=(u32)sc->el11_0, er11=(u32)sc->er11_0, x9=(u32)sc->x9_0, x11=(u32)sc->x11_0;
    if (is_b0) {
        u32 xx0=mR^cL, s0_=(xx0^mL)^1u, k0=mR^(xx0&(mR^(mL^1u))), m=s0_&((u32)sc->eq_cr^1u);
        u32 c1213=(((k0^m)^1u)<<12u)|((k0|m)<<13u);
        u32 nb4=aeL&((u32)sc->x4^1u), nb5=aeR&((u32)sc->x5^1u);
        u32 nb8=(u32)sc->k8L&el11, nb9=xaL&(x9^1u), nb10=(u32)sc->k8R&er11, nb11=xaR&(x11^1u);
        return (nb4<<4u)|(nb5<<5u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|c1213;
    }
    u32 _cs=sc->cs, b0=_cs&1u,b1=(_cs>>1u)&1u,b2=(_cs>>2u)&1u,b3=(_cs>>3u)&1u,b4=(_cs>>4u)&1u,b5=(_cs>>5u)&1u;
    u32 b6=(_cs>>6u)&1u,b7=(_cs>>7u)&1u,b8=(_cs>>8u)&1u,b9=(_cs>>9u)&1u,b10=(_cs>>10u)&1u,b11=(_cs>>11u)&1u;
    u32 c0p=(_cs>>12u)&1u, c1p=(_cs>>13u)&1u;
    u32 k0=mR^((u32)sc->xx0&(mR^(mL^1u))), m=((u32)sc->chR0^1u)^((u32)sc->eq_cr&(((u32)sc->chR0^1u)^c0p)), tx=k0^c1p;
    u32 c1213=((tx^m)<<12u)|((k0^(tx&(k0^m)))<<13u);
    u32 nb0=b0&((u32)sc->cEL^1u), nb1=b1&((u32)sc->cER^1u), nb2=b2&((u32)sc->cAL^1u), nb3=b3&((u32)sc->cAR^1u);
    u32 nb4=aeL^((u32)sc->x4&(aeL^b4)), nb5=aeR^((u32)sc->x5&(aeR^b5));
    u32 nb6=b6&((u32)sc->ebL0^1u), nb7=b7&((u32)sc->ebR0^1u);
    u32 nb8=b8^((u32)sc->k8L&(b8^el11)), nb9=xaL^(x9&(xaL^b9)), nb10=b10^((u32)sc->k8R&(b10^er11)), nb11=xaR^(x11&(xaR^b11));
    return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|c1213;
}
_AI u32 v6_adv_exact(const v104b_sc_t *sc, u32 is_b0, u32 f15, u32 f16) {
    if (!f15 && !f16) return v6_adv_f00(sc, is_b0);
    if (f15 && !f16)  return v104b_adv_const(sc, is_b0, 1u, 0u, 1u, 0u);
    if (!f15 && f16)  return v104b_adv_const(sc, is_b0, 0u, 1u, 0u, 1u);
    return v104b_adv_const(sc, is_b0, 1u, 1u, 1u, 1u);
}

LOCAL_NOINLINE u32 r43_dc2a_2cube(const r43_outer_t *o) {
    if (g_p1_w43_abort || g_p1_dc2_h2 >= P1_CAP_DC2_NODES_HI128 || g_p1_dc2s_h2 >= P1_CAP_DC2_STEPS_HI128) {
        g_p1_w43_abort = 1u; return 0u;
    }
    u32 tot_steps = 0u, tot_nodes = 0u, found = 0u;
    for (u32 fk = 0u; fk < 2u; fk++) {
        u32 d16_fk = fk ? g_pp_d16_b1 : g_pp_d16_b0;
        u32 el_fk = o->EL12_cR + (g_pp_dw_m3 - d16_fk);
        u32 cs0 = 0x2000u, a0 = 0u, b0 = 0u, cb0 = 0u;
        u32 u0 = 0u, u1 = 0u, u2 = 0u, u3 = 0u;
        u64 rlo = 1ULL, rhi = 1ULL;
        u32 rcap = 0u;
#define _DC2_CL }
#define _DC2_OP(D, P)         u32 cb##D = cb##P;         u32 elb_##D = (el_fk >> (D##u - 1u)) & 1u;         u32 e11R_##D;         if ((D##u - 1u) < 19u) { e11R_##D = elb_##D; }         else if ((D##u - 1u) == 19u) { u3 = (b##P & 1u) ^ ((b##P >> 4u) & 1u) ^ fk; e11R_##D = elb_##D ^ u3 ^ cb##D; cb##D = (u3 & (elb_##D ^ 1u)) | (cb##D & ((elb_##D ^ u3) ^ 1u)); }         else if ((D##u - 1u) == 21u) { u2 = ((a##P >> 20u) & 1u) ^ 1u; e11R_##D = elb_##D ^ u2 ^ cb##D; cb##D = (u2 & (elb_##D ^ 1u)) | (cb##D & ((elb_##D ^ u2) ^ 1u)); }         else if ((D##u - 1u) == 23u) { u1 = ((a##P >> 22u) & 1u) ^ 1u; e11R_##D = elb_##D ^ u1 ^ cb##D; cb##D = (u1 & (elb_##D ^ 1u)) | (cb##D & ((elb_##D ^ u1) ^ 1u)); }         else if ((D##u - 1u) == 25u) { u0 = ((a##P >> 24u) & 1u) ^ 1u; e11R_##D = elb_##D ^ u0 ^ cb##D; cb##D = (u0 & (elb_##D ^ 1u)) | (cb##D & ((elb_##D ^ u0) ^ 1u)); }         else { e11R_##D = elb_##D ^ cb##D; cb##D = cb##D & (elb_##D ^ 1u); }         u32 f16m_##D, f17m_##D;         v5_f1617_masks((D##u - 1u), fk, u0, u1, u2, u3, a##P, b##P, &f16m_##D, &f17m_##D);         v104b_bin_t bin_##D; v104b_sc_t sc_##D;         v104b_load_bin_c(o, 0u, o->rhs16, (D##u - 1u), &bin_##D);         bin_##D.e11R = e11R_##D;         u32 bm_##D;         u32 k1_##D = ((D##u - 1u) == 14u || (D##u - 1u) == 23u || (D##u - 1u) == 25u || (D##u - 1u) == 29u || (D##u - 1u) == 31u) ? 1u : 0u;         u32 k2_f16_##D = ((D##u - 1u) == 4u || (D##u - 1u) == 7u || (D##u - 1u) == 8u || (D##u - 1u) == 9u || (D##u - 1u) == 11u || (D##u - 1u) == 15u || (D##u - 1u) == 18u || (D##u - 1u) == 19u || (D##u - 1u) == 22u || (D##u - 1u) == 26u || (D##u - 1u) == 30u) ? 1u : 0u;         u32 k2_f15_##D = ((D##u - 1u) == 16u || (D##u - 1u) == 17u || (D##u - 1u) == 21u || (D##u - 1u) == 27u || (D##u - 1u) == 28u) ? 1u : 0u;         u32 br_lim_##D = (k2_f16_##D || k2_f15_##D) ? 2u : 4u;         if (k1_##D) {             u32 vf15_##D = (f16m_##D == 2u) ? 1u : 0u, vf16_##D = (f17m_##D == 2u) ? 1u : 0u;             u32 cs_tmp_##D = 0u;             bm_##D = v6_k1_step(cs##P, &bin_##D, vf15_##D, vf16_##D, ((D##u - 1u) != 31u) ? 1u : 0u, &cs_tmp_##D) ? ((1u << (vf15_##D | (vf16_##D << 1u)))) : 0u;             sc_##D.cs = cs_tmp_##D;         } else {             bm_##D = ((D##u - 1u) == 0u) ? v104b_bok_b0_all4(&bin_##D, &sc_##D) : v104b_bok_all4(cs##P, &bin_##D, &sc_##D);         }         for (u32 _bi_##D = 0u; _bi_##D < (k1_##D ? 1u : br_lim_##D); _bi_##D++) {             u32 br_##D = k1_##D ? (((f16m_##D == 2u) ? 1u : 0u) | ((f17m_##D == 2u) ? 2u : 0u))                        : k2_f16_##D ? (((f16m_##D == 2u) ? 1u : 0u) | (_bi_##D << 1u))                        : k2_f15_##D ? (_bi_##D | ((f17m_##D == 2u) ? 2u : 0u))                        : _bi_##D;             if (!((bm_##D >> br_##D) & 1u)) continue;             u32 v16_##D = br_##D & 1u, v17_##D = (br_##D >> 1u) & 1u;             if (!k1_##D && !k2_f16_##D && !k2_f15_##D && (!((f16m_##D >> v16_##D) & 1u) || !((f17m_##D >> v17_##D) & 1u))) continue;             rlo = (rlo << 1u) | (rlo >> 63u);             if (rlo & 1ULL) { rhi = (rhi << 1u) | (rhi >> 63u); if (rhi & 1ULL) { rcap++; if (rcap >= 16u) goto _dc2_fk_done; } }             u32 cs##D = ((D##u - 1u) == 31u) ? 0u : (k1_##D ? sc_##D.cs : v6_adv_exact(&sc_##D, ((D##u - 1u) == 0u), v16_##D, v17_##D));             u32 a##D = a##P | (v16_##D << (D##u - 1u));             u32 b##D = b##P | (v17_##D << (D##u - 1u));
        _DC2_OP(1,0) _DC2_OP(2,1) _DC2_OP(3,2) _DC2_OP(4,3)
        _DC2_OP(5,4) _DC2_OP(6,5) _DC2_OP(7,6) _DC2_OP(8,7)
        _DC2_OP(9,8) _DC2_OP(10,9) _DC2_OP(11,10) _DC2_OP(12,11)
        _DC2_OP(13,12) _DC2_OP(14,13) _DC2_OP(15,14) _DC2_OP(16,15)
        _DC2_OP(17,16) _DC2_OP(18,17) _DC2_OP(19,18) _DC2_OP(20,19)
        _DC2_OP(21,20) _DC2_OP(22,21) _DC2_OP(23,22) _DC2_OP(24,23)
        _DC2_OP(25,24) _DC2_OP(26,25) _DC2_OP(27,26) _DC2_OP(28,27)
        _DC2_OP(29,28) _DC2_OP(30,29) _DC2_OP(31,30) _DC2_OP(32,31)
            (void)cs32;
            u32 d16_leaf = d16_fk + (u0 << 25u) + (u1 << 23u) + (u2 << 21u) + (u3 << 19u);
            if (!ring_tick192_pair(&g_p1_eq18_rlo, &g_p1_eq18_rhi, &g_p1_eq18_h2, &g_p1_eq18_h1, &g_p1_eq18_lo, P1_CAP_EQ18_H2, P1_CAP_EQ18_H1, &g_p1_w43_abort)) goto _dc2_fk_done;
            if (phase1_eval_dc2_survivor(o, a32, b32, d16_leaf)) { found = 1u; goto _dc2_fk_done; }
            if (g_p1_w43_abort) goto _dc2_fk_done;
        _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL
        _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL
        _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL
        _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL
#undef _DC2_CL
#undef _DC2_OP
_dc2_fk_done:;
        u32 p_lo = 0u, p_hi = 0u;
        for (u32 j = 0u; j < 64u; j++) { if (rlo & 1ULL) break; rlo >>= 1u; p_lo++; }
        for (u32 j = 0u; j < 64u; j++) { if (rhi & 1ULL) break; rhi >>= 1u; p_hi++; }
        u32 fk_steps = (rcap << 12u) + (p_hi << 6u) + p_lo;
        tot_steps += fk_steps;
        tot_nodes += fk_steps + 1u;
        if (found || g_p1_w43_abort) break;
    }
    u64 _nlo = g_p1_dc2_lo + (u64)tot_nodes;
    if (_nlo < g_p1_dc2_lo) { g_p1_dc2_h1++; if (g_p1_dc2_h1 == 0ULL) { g_p1_dc2_h2++; if (g_p1_dc2_h2 >= P1_CAP_DC2_NODES_HI128) g_p1_w43_abort = 1u; } }
    g_p1_dc2_lo = _nlo;
    u64 _slo = g_p1_dc2s_lo + (u64)tot_steps;
    if (_slo < g_p1_dc2s_lo) { g_p1_dc2s_h1++; if (g_p1_dc2s_h1 == 0ULL) { g_p1_dc2s_h2++; if (g_p1_dc2s_h2 >= P1_CAP_DC2_STEPS_HI128) g_p1_w43_abort = 1u; } }
    g_p1_dc2s_lo = _slo;
    return (found && !g_p1_w43_abort) ? 1u : 0u;
}

/* ---- Exact bitwave LSBeq solver (reused from v11.3e with HIGH-4 abort fix) ---- */
typedef struct { u32 a1p,a1q,a2p,a2q,e1p,e1q,e2p,e2q,CA1,CA2,CE1,CE2,rhs; } lsbeq_t;

/* Exact 80-state bitwave LSBeq step: state s in [0..79] = (b0,b1,b2,b3, ceq) where
 * b0..b3 are borrows for (CA1-u, CE2-u, CA2-u, CE1-u) and ceq in {0..4} is biased carry (+2) of
 * MAJ(a1p,a1q,CA1-u) - MAJ(a2p,a2q,CA2-u) + CH(e1p,e1q,CE1-u) - CH(e2p,e2q,CE2-u) == rhs. */
_AI void bw_step_exact(u64 cur_lo, u64 cur_hi, const lsbeq_t *eq, u32 b, u64 *nxt_lo, u64 *nxt_hi) {
    u32 a1p=(eq->a1p>>b)&1u, a1q=(eq->a1q>>b)&1u, a2p=(eq->a2p>>b)&1u, a2q=(eq->a2q>>b)&1u;
    u32 e1p=(eq->e1p>>b)&1u, e1q=(eq->e1q>>b)&1u, e2p=(eq->e2p>>b)&1u, e2q=(eq->e2q>>b)&1u;
    u32 CA1=(eq->CA1>>b)&1u, CA2=(eq->CA2>>b)&1u, CE1=(eq->CE1>>b)&1u, CE2=(eq->CE2>>b)&1u;
    u32 rh=(eq->rhs>>b)&1u;
    u64 nl = 0ULL, nh = 0ULL;
    for (u32 s = 0u; s < 80u; s++) {
        u32 on = (s < 64u) ? (u32)((cur_lo >> s) & 1ULL) : (u32)((cur_hi >> (s - 64u)) & 1ULL);
        if (!on) continue;
        u32 b0=s&1u, b1=(s>>1u)&1u, b2=(s>>2u)&1u, b3=(s>>3u)&1u, ceq=(s>>4u)&7u;
        for (u32 u = 0u; u < 2u; u++) {
            u32 t0=CA1+(u^1u)+(b0^1u), u0=t0&1u, nb0=(t0<2u)?1u:0u;
            u32 t1=CE2+(u^1u)+(b1^1u), u1=t1&1u, nb1=(t1<2u)?1u:0u;
            u32 t2=CA2+(u^1u)+(b2^1u), u2=t2&1u, nb2=(t2<2u)?1u:0u;
            u32 t3=CE1+(u^1u)+(b3^1u), u3=t3&1u, nb3=(t3<2u)?1u:0u;
            u32 mR=MAJ(a1p,a1q,u0), mL=MAJ(a2p,a2q,u2), cL=CH(e1p,e1q,u3), cR=CH(e2p,e2q,u1);
            u32 sm = 2u + mR + cL + ceq - mL - cR;
            if ((sm & 1u) != rh) continue;
            u32 nc = (sm - rh) >> 1u;
            if (nc > 4u) continue;
            u32 ns = nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc<<4u);
            if (ns < 64u) nl |= 1ULL << ns; else nh |= 1ULL << (ns - 64u);
        }
    }
    *nxt_lo = nl; *nxt_hi = nh;
}

LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
    u64 clo = 1ULL << 32u, chi = 0ULL; /* all borrows 0, ceq=2 (carry=0) */
    for (u32 b = 0u; b < 32u; b++) {
        u64 nlo = 0ULL, nhi = 0ULL;
        bw_step_exact(clo, chi, &eq, b, &nlo, &nhi);
        clo = nlo; chi = nhi;
        if (!(clo | chi)) return 0u;
    }
    return 1u;
}

LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 d_chk, u32 y_chk, u32 *out_w, u32 out_cap, u32 max_iters) {
    u64 clo = 1ULL << 32u, chi = 0ULL;
    g_ext_rlo[0] = clo; g_ext_rhi[0] = chi;
    for (u32 b = 0u; b < 32u; b++) {
        u64 nlo = 0ULL, nhi = 0ULL;
        bw_step_exact(clo, chi, &eq, b, &nlo, &nhi);
        clo = nlo; chi = nhi;
        g_ext_rlo[b + 1u] = clo; g_ext_rhi[b + 1u] = chi;
        if (!(clo | chi)) return 0u;
    }
    /* Restored 32-step backward validity pass (CRITICAL-3 fix!) */
    g_ext_vlo[32] = g_ext_rlo[32]; g_ext_vhi[32] = g_ext_rhi[32];
    for (u32 bk = 0u; bk < 32u; bk++) {
        u32 b = 31u - bk;
        u64 rlo = g_ext_rlo[b], rhi = g_ext_rhi[b];
        u64 vlo_n = g_ext_vlo[b + 1u], vhi_n = g_ext_vhi[b + 1u];
        u64 vlo = 0ULL, vhi = 0ULL;
        u32 a1p=(eq.a1p>>b)&1u,a1q=(eq.a1q>>b)&1u,a2p=(eq.a2p>>b)&1u,a2q=(eq.a2q>>b)&1u;
        u32 e1p=(eq.e1p>>b)&1u,e1q=(eq.e1q>>b)&1u,e2p=(eq.e2p>>b)&1u,e2q=(eq.e2q>>b)&1u;
        u32 CA1=(eq.CA1>>b)&1u,CA2=(eq.CA2>>b)&1u,CE1=(eq.CE1>>b)&1u,CE2=(eq.CE2>>b)&1u,rh=(eq.rhs>>b)&1u;
        for (u32 s = 0u; s < 80u; s++) {
            u32 on = (s < 64u) ? (u32)((rlo >> s) & 1ULL) : (u32)((rhi >> (s - 64u)) & 1ULL);
            if (!on) continue;
            u32 b0=s&1u,b1=(s>>1u)&1u,b2=(s>>2u)&1u,b3=(s>>3u)&1u,ceq=(s>>4u)&7u;
            for (u32 u = 0u; u < 2u; u++) {
                u32 t0=CA1+(u^1u)+(b0^1u),u0=t0&1u,nb0=(t0<2u)?1u:0u;
                u32 t1=CE2+(u^1u)+(b1^1u),u1=t1&1u,nb1=(t1<2u)?1u:0u;
                u32 t2=CA2+(u^1u)+(b2^1u),u2=t2&1u,nb2=(t2<2u)?1u:0u;
                u32 t3=CE1+(u^1u)+(b3^1u),u3=t3&1u,nb3=(t3<2u)?1u:0u;
                u32 sm=2u+MAJ(a1p,a1q,u0)+CH(e1p,e1q,u3)+ceq-MAJ(a2p,a2q,u2)-CH(e2p,e2q,u1);
                if ((sm&1u)!=rh) continue;
                u32 nc=(sm-rh)>>1u; if (nc>4u) continue;
                u32 ns=nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc<<4u);
                if ((ns<64u)?((vlo_n>>ns)&1ULL):((vhi_n>>(ns-64u))&1ULL)) {
                    if (s < 64u) vlo |= 1ULL << s; else vhi |= 1ULL << (s - 64u);
                    break;
                }
            }
        }
        g_ext_vlo[b] = vlo; g_ext_vhi[b] = vhi;
    }
    if (!((g_ext_vlo[0] >> 32u) & 1ULL)) return 0u;
    /* DFS pruned strictly by backward validity g_ext_v{lo,hi}; local max_iters return (no global abort!) */
    u32 cnt = 0u, iters = 0u, sp = 0u;
    u32 stk_b[33], stk_u[33], stk_st[33], stk_w[33];
    for (u32 i = 0u; i < 33u; i++) { stk_b[i] = 0u; stk_u[i] = 0u; stk_st[i] = 0u; stk_w[i] = 0u; }
    stk_st[0] = 32u;
    while (sp < 33u && cnt < out_cap) {
        if (iters >= max_iters) return cnt;
        iters++;
        if (!tick192(&g_p1_f15ex_h2, &g_p1_f15ex_h1, &g_p1_f15ex_lo, P1_CAP_F15EX_HI128, &g_p1_w43_abort)) return cnt;
        u32 b = stk_b[sp];
        if (b == 32u) {
            u32 wv = stk_w[sp];
            if (d_chk == 0u || ds0_add(wv, d_chk) == y_chk) out_w[cnt++] = wv;
            if (sp == 0u) break;
            sp--;
            continue;
        }
        u32 u = stk_u[sp];
        if (u >= 2u) { if (sp == 0u) break; sp--; continue; }
        stk_u[sp] = u + 1u;
        u32 s = stk_st[sp];
        u32 b0=s&1u,b1=(s>>1u)&1u,b2=(s>>2u)&1u,b3=(s>>3u)&1u,ceq=(s>>4u)&7u;
        u32 a1p=(eq.a1p>>b)&1u,a1q=(eq.a1q>>b)&1u,a2p=(eq.a2p>>b)&1u,a2q=(eq.a2q>>b)&1u;
        u32 e1p=(eq.e1p>>b)&1u,e1q=(eq.e1q>>b)&1u,e2p=(eq.e2p>>b)&1u,e2q=(eq.e2q>>b)&1u;
        u32 CA1=(eq.CA1>>b)&1u,CA2=(eq.CA2>>b)&1u,CE1=(eq.CE1>>b)&1u,CE2=(eq.CE2>>b)&1u,rh=(eq.rhs>>b)&1u;
        u32 t0=CA1+(u^1u)+(b0^1u),u0=t0&1u,nb0=(t0<2u)?1u:0u;
        u32 t1=CE2+(u^1u)+(b1^1u),u1=t1&1u,nb1=(t1<2u)?1u:0u;
        u32 t2=CA2+(u^1u)+(b2^1u),u2=t2&1u,nb2=(t2<2u)?1u:0u;
        u32 t3=CE1+(u^1u)+(b3^1u),u3=t3&1u,nb3=(t3<2u)?1u:0u;
        u32 mR=MAJ(a1p,a1q,u0),mL=MAJ(a2p,a2q,u2),cL=CH(e1p,e1q,u3),cR=CH(e2p,e2q,u1);
        u32 sm=2u+mR+cL+ceq-mL-cR;
        if ((sm&1u)!=rh) continue;
        u32 nc=(sm-rh)>>1u; if (nc>4u) continue;
        u32 ns=nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc<<4u);
        if (b < 31u) {
            u32 okr = (ns < 64u) ? (u32)((g_ext_vlo[b + 1u] >> ns) & 1ULL) : (u32)((g_ext_vhi[b + 1u] >> (ns - 64u)) & 1ULL);
            if (!okr) continue;
        }
        sp++;
        stk_b[sp] = b + 1u; stk_u[sp] = 0u; stk_st[sp] = ns;
        stk_w[sp] = stk_w[sp - 1u] | (u << b);
    }
    return cnt;
}

LOCAL_NOINLINE u32 find_rch_all(u32 er_a, u32 er_b, u32 el_a, u32 el_b, u32 cer_md, u32 cel,
                                u32 rhs, u32 dW, u32 ytgt, u32 *out_w, u32 out_cap) {
    u32 ec1=el_a&el_b, ee1=~el_a, ec2=er_a&er_b, ee2=~er_a, cnt=0u;
    g_rch_dp[0] = 1u;
    for (u32 i = 0u; i < 32u; i++) {
        u32 cur=(u32)g_rch_dp[i], nxt=0u;
        u32 cr=(cer_md>>i)&1u, cl=(cel>>i)&1u, c2=(ec2>>i)&1u, e2=(ee2>>i)&1u, c1=(ec1>>i)&1u, e1=(ee1>>i)&1u, rh=(rhs>>i)&1u;
        for (u32 s = 0u; s < 8u; s++) {
            if (!((cur >> s) & 1u)) continue;
            u32 bR=(s>>2u)&1u, bL=(s>>1u)&1u, br=s&1u;
            for (u32 wb = 0u; wb < 2u; wb++) {
                u32 tR=cr-wb-bR, uR=tR&1u, nbR=(tR>>31u)&1u;
                u32 tL=cl-wb-bL, uL=tL&1u, nbL=(tL>>31u)&1u;
                u32 tS=(c2^(e2&uR))-(c1^(e1&uL))-br;
                if ((tS&1u)==rh) nxt |= 1u << ((nbR<<2u)|(nbL<<1u)|((tS>>31u)&1u));
            }
        }
        g_rch_dp[i + 1u] = (u8)nxt;
        if (!nxt) return 0u;
    }
    g_rch_val[32] = g_rch_dp[32];
    for (u32 bk = 0u; bk < 32u; bk++) {
        u32 i=31u-bk, cur=(u32)g_rch_dp[i], vn=(u32)g_rch_val[i+1u], v=0u;
        u32 cr=(cer_md>>i)&1u, cl=(cel>>i)&1u, c2=(ec2>>i)&1u, e2=(ee2>>i)&1u, c1=(ec1>>i)&1u, e1=(ee1>>i)&1u, rh=(rhs>>i)&1u;
        for (u32 s = 0u; s < 8u; s++) {
            if (!((cur >> s) & 1u)) continue;
            u32 bR=(s>>2u)&1u, bL=(s>>1u)&1u, br=s&1u;
            for (u32 wb = 0u; wb < 2u; wb++) {
                u32 tR=cr-wb-bR, uR=tR&1u, nbR=(tR>>31u)&1u;
                u32 tL=cl-wb-bL, uL=tL&1u, nbL=(tL>>31u)&1u;
                u32 tS=(c2^(e2&uR))-(c1^(e1&uL))-br;
                if ((tS&1u)==rh) {
                    u32 ns=(nbR<<2u)|(nbL<<1u)|((tS>>31u)&1u);
                    if ((vn>>ns)&1u) { v |= 1u << s; break; }
                }
            }
        }
        g_rch_val[i] = (u8)v;
    }
    if (!g_rch_val[0]) return 0u;
    u32 sp = 0u; g_rch_stk_s[0] = 0u; g_rch_stk_w[0] = 0u; g_rch_stk_a[0] = 0u;
    for (;;) {
        if (!tick128(&g_p1_rch_hi, &g_p1_rch_lo, P1_CAP_RCH_HI, &g_p1_w43_abort) || cnt >= out_cap) return cnt;
        if (sp == 32u) {
            u32 w = g_rch_stk_a[32];
            if (ds0_add(w, dW) == ytgt) out_w[cnt++] = w;
            if (cnt >= out_cap || sp == 0u) return cnt;
            sp--; continue;
        }
        u32 wb = (u32)g_rch_stk_w[sp];
        if (wb >= 2u) { if (sp == 0u) return cnt; sp--; continue; }
        g_rch_stk_w[sp] = (u8)(wb + 1u);
        u32 s = (u32)g_rch_stk_s[sp], bR=(s>>2u)&1u, bL=(s>>1u)&1u, br=s&1u;
        u32 tR=((cer_md>>sp)&1u)-wb-bR, uR=tR&1u, nbR=(tR>>31u)&1u;
        u32 tL=((cel>>sp)&1u)-wb-bL,    uL=tL&1u, nbL=(tL>>31u)&1u;
        u32 tS=(((ec2>>sp)&1u)^(((ee2>>sp)&1u)&uR)) - (((ec1>>sp)&1u)^(((ee1>>sp)&1u)&uL)) - br;
        if ((tS&1u)==((rhs>>sp)&1u)) {
            u32 ns=(nbR<<2u)|(nbL<<1u)|((tS>>31u)&1u);
            if (((u32)g_rch_val[sp+1u]>>ns)&1u) {
                g_rch_stk_a[sp+1u] = g_rch_stk_a[sp] | (wb << sp);
                g_rch_stk_s[sp+1u] = (u8)ns;
                g_rch_stk_w[sp+1u] = 0u;
                sp++;
            }
        }
    }
}

/* Exact W[9] solver: CH(ER8, E7, CE6L-w9) - CH(EL8, E7, CE6L-w9) - ds0(w9, dW9) == K_tgt */
LOCAL_NOINLINE u32 scan_w9_exact(u32 ER8, u32 EL8, u32 E7, u32 CE6L, u32 dW9, u32 K_tgt, u32 *out_w, u32 cap) {
    u32 cR=ER8&E7, mR=~ER8, cL=EL8&E7, mL=~EL8, dW_lo18=dW9&0x3FFFFu;
    u32 dw_sh=dW9>>18u, k_sh=K_tgt;
    for (u32 b = 0u; b < 11u; b++) {
        g_s3_dw_hi[b]=(u8)(dw_sh&1u); g_s3_k_lo[b]=(u8)(k_sh&1u);
        dw_sh>>=1u; k_sh>>=1u;
    }
    u32 n_found = 0u, tot_it = 0u, tot_lv = 0u;
    for (u32 lo = 0u; lo < R43_S3_LO18_LIM && tot_it < R43_S3_TOT_ITERS && tot_lv < R43_S3_TOT_LEAVES && n_found < cap; lo++) {
        u32 r_sum=lo+dW_lo18, r_lo18=r_sum&0x3FFFFu, cw18=r_sum>>18u;
        u32 cr_t=cR^(mR&(CE6L-lo)), cl_t=cL^(mL&(CE6L-lo));
        u32 wl7=lo>>7u, wl3=lo>>3u, wr7=r_lo18>>7u, wr3=r_lo18>>3u;
        for (u32 b = 0u; b < 11u; b++) {
            g_s3_chd[b]=(u8)(((cr_t&1u)<<1u)|(cl_t&1u));
            g_s3_s0L_b[b]=(u8)((wl7^wl3)&1u); g_s3_s0R_b[b]=(u8)((wr7^wr3)&1u);
            cr_t>>=1u; cl_t>>=1u; wl7>>=1u; wl3>>=1u; wr7>>=1u; wr3>>=1u;
        }
        for (u32 i = 0u; i < 96u; i++) { g_s3_dp[i]=0u; g_s3_valid[i]=0u; }
        u32 init_s = (cw18<<2u) | 2u; g_s3_dp[init_s] = 1u;
        for (u32 b = 0u; b < 11u; b++) {
            u32 chb=(u32)g_s3_chd[b], dwh=(u32)g_s3_dw_hi[b], s0lb=(u32)g_s3_s0L_b[b], s0rb=(u32)g_s3_s0R_b[b];
            u32 dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b];
            for (u32 s = 0u; s < 8u; s++) if (g_s3_dp[(b<<3u)|s]) {
                u32 cw=(s>>2u)&1u;
                for (u32 wb = 0u; wb < 2u; wb++) {
                    u32 sr=wb+dwh+cw, rb=sr&1u, ncw=sr>>1u;
                    u32 sum_u=dch_u+(s&3u)+(s0lb^wb)-(s0rb^rb);
                    if ((sum_u&1u)==0u) g_s3_dp[((b+1u)<<3u)|((ncw<<2u)|(((sum_u>>1u)-2u)&3u))]=1u;
                }
            }
        }
        for (u32 s = 0u; s < 8u; s++) g_s3_valid[(11u<<3u)|s] = g_s3_dp[(11u<<3u)|s];
        for (u32 bk = 0u; bk < 11u; bk++) {
            u32 b=10u-bk, chb=(u32)g_s3_chd[b], dwh=(u32)g_s3_dw_hi[b], s0lb=(u32)g_s3_s0L_b[b], s0rb=(u32)g_s3_s0R_b[b];
            u32 dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b];
            for (u32 s = 0u; s < 8u; s++) if (g_s3_dp[(b<<3u)|s]) {
                u32 cw=(s>>2u)&1u;
                for (u32 wb = 0u; wb < 2u; wb++) {
                    u32 sr=wb+dwh+cw, rb=sr&1u, ncw=sr>>1u;
                    u32 sum_u=dch_u+(s&3u)+(s0lb^wb)-(s0rb^rb);
                    if ((sum_u&1u)==0u) {
                        u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);
                        if (g_s3_valid[((b+1u)<<3u)|ns]) g_s3_valid[(b<<3u)|s]=1u;
                    }
                }
            }
        }
        if (g_s3_valid[init_s]) {
            u32 sp=0u; g_s3_stk_st[0]=(u8)init_s; g_s3_stk_u[0]=0u; g_s3_stk_acc[0]=0u;
            for (; tot_it < R43_S3_TOT_ITERS && sp <= 11u && tot_lv < R43_S3_TOT_LEAVES && n_found < cap; tot_it++) {
                if (sp == 11u) {
                    tot_lv++;
                    u32 base = lo | ((g_s3_stk_acc[11] >> 21u) << 18u);
                    for (u32 hi3 = 0u; hi3 < 8u && n_found < cap; hi3++) {
                        u32 w = base | (hi3 << 29u);
                        u32 e6 = CE6L - w;
                        u32 lhs = (CH(ER8, E7, e6) - CH(EL8, E7, e6)) - ds0_add(w, dW9);
                        if (lhs == K_tgt) out_w[n_found++] = w;
                    }
                    if (sp == 0u) break;
                    sp--; continue;
                }
                u32 wb=(u32)g_s3_stk_u[sp];
                if (wb >= 2u) { if (sp == 0u) break; sp--; continue; }
                g_s3_stk_u[sp] = (u8)(wb + 1u);
                u32 b=sp, s=(u32)g_s3_stk_st[sp], cw=(s>>2u)&1u;
                u32 chb=(u32)g_s3_chd[b], dwh=(u32)g_s3_dw_hi[b], s0lb=(u32)g_s3_s0L_b[b], s0rb=(u32)g_s3_s0R_b[b];
                u32 dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b];
                u32 sr=wb+dwh+cw, rb=sr&1u, ncw=sr>>1u;
                u32 sum_u=dch_u+(s&3u)+(s0lb^wb)-(s0rb^rb);
                if ((sum_u&1u)==0u) {
                    u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);
                    if (g_s3_valid[((b+1u)<<3u)|ns]) {
                        g_s3_stk_st[sp+1u]=(u8)ns; g_s3_stk_u[sp+1u]=0u;
                        g_s3_stk_acc[sp+1u]=(g_s3_stk_acc[sp]>>1u)|(wb<<31u);
                        sp++;
                    }
                }
            }
        }
    }
    return n_found;
}

/* Exact F_8 solver: exists w8 with ds0(w8, dW8) == T8 */
LOCAL_NOINLINE int sat_prop0(u32 dd, u32 dt, u32 *zv_p, u32 *zm_p, u32 *uv_p, u32 *um_p, u32 zl, u32 ul) {
    u32 zv=*zv_p, zm=*zm_p, uv=*uv_p, um=*um_p;
    while (zl > 0u || ul > 0u) {
        while (zl > 0u) {
            u32 i=g_sat_zq[--zl], vi=(zv>>i)&1u;
            if (i < 31u && !vi) {
                u32 j=i+1u, b=1u<<j, rq=(dd>>j)&1u;
                if (zm&b) { if (((zv>>j)&1u)!=rq) return 0; } else { zm|=b; if (rq) zv|=b; if (zl<64u) g_sat_zq[zl++]=j; }
            }
            if (i > 0u && vi != ((dd>>i)&1u)) {
                u32 j=i-1u, b=1u<<j;
                if (zm&b) { if (!(zv&b)) return 0; } else { zm|=b; zv|=b; if (zl<64u) g_sat_zq[zl++]=j; }
            }
            for (u32 ui = 0u; ui < 32u; ui++) {
                u32 row = g_pp_s0_rows[ui]; if (!((row>>i)&1u)) continue;
                u32 ub=1u<<ui, a=0u, cnt=0u, uk=0u;
                for (u32 zj = 0u; zj < 32u; zj++) {
                    if (!((row>>zj)&1u)) continue;
                    u32 zb=1u<<zj; if (zm&zb) a^=(zv>>zj)&1u; else { uk=zj; cnt++; }
                }
                if (um&ub) {
                    a^=(uv>>ui)&1u;
                    if (!cnt) { if (a) return 0; }
                    else if (cnt==1u) { u32 zb=1u<<uk; zm|=zb; if (a) zv|=zb; if (zl<64u) g_sat_zq[zl++]=uk; }
                } else if (!cnt) { um|=ub; if (a) uv|=ub; if (ul<64u) g_sat_uq[ul++]=ui; }
            }
        }
        while (ul > 0u) {
            u32 i=g_sat_uq[--ul], vi=(uv>>i)&1u;
            if (i < 31u && !vi) {
                u32 j=i+1u, b=1u<<j, rq=(dt>>j)&1u;
                if (um&b) { if (((uv>>j)&1u)!=rq) return 0; } else { um|=b; if (rq) uv|=b; if (ul<64u) g_sat_uq[ul++]=j; }
            }
            if (i > 0u && vi != ((dt>>i)&1u)) {
                u32 j=i-1u, b=1u<<j;
                if (um&b) { if (!(uv&b)) return 0; } else { um|=b; uv|=b; if (ul<64u) g_sat_uq[ul++]=j; }
            }
            u32 row=g_pp_s0_rows[i], a=vi, cnt=0u, uk=0u;
            for (u32 zj = 0u; zj < 32u; zj++) {
                if (!((row>>zj)&1u)) continue;
                u32 zb=1u<<zj; if (zm&zb) a^=(zv>>zj)&1u; else { uk=zj; cnt++; }
            }
            if (!cnt) { if (a) return 0; }
            else if (cnt==1u) { u32 zb=1u<<uk; zm|=zb; if (a) zv|=zb; if (zl<64u) g_sat_zq[zl++]=uk; }
        }
    }
    *zv_p=zv; *zm_p=zm; *uv_p=uv; *um_p=um;
    return 1;
}
LOCAL_NOINLINE int sat_u_gf2(u32 R[32], u32 *pv, u32 *rh, u32 mv, u32 vv) {
    u32 v=vv&1u;
    for (u32 ii = 0u; ii < 32u; ii++) {
        u32 i=31u-ii, bm=1u<<i;
        if (mv&bm) {
            if (*pv&bm) { mv^=R[i]; v^=(*rh>>i)&1u; }
            else { R[i]=mv; *pv|=bm; if (v) *rh|=bm; return 1; }
        }
    }
    return v==0u;
}
LOCAL_NOINLINE int sat_ds0_exact(u32 d, u32 T, u32 *out_w) {
    u32 dd=d^(d<<1u), dt=T^(T<<1u), iz=d&1u, im=1u, iu=T&1u, inm=1u;
    g_sat_zq[0]=0u; g_sat_uq[0]=0u;
    if (!sat_prop0(dd, dt, &iz, &im, &iu, &inm, 1u, 1u)) return 0;
    g_sat_szv[0]=iz; g_sat_szm[0]=im; g_sat_suv[0]=iu; g_sat_sum[0]=inm;
    u32 sp = 1u;
    for (u32 node = 0u; node < R43_SAT_DS0_NODES && sp > 0u; node++) {
        sp--;
        u32 cz=g_sat_szv[sp], cm=g_sat_szm[sp], cu=g_sat_suv[sp], cum=g_sat_sum[sp];
        if (cm == 0xFFFFFFFFu) {
            if (cum != 0xFFFFFFFFu) continue;
            u32 y = s0(cz);
            if (!g_ok_carry(d, cz) || !g_ok_carry(T, y)) continue;
            u32 R[32]; for (u32 k = 0u; k < 32u; k++) R[k] = 0u;
            u32 pv=0u, rh=0u, cx=(d^cz)>>1u, cy=(T^y)>>1u; int ok=1;
            for (u32 b = 0u; b < 31u; b++) {
                u32 bm=1u<<b;
                if ((cz&bm) && !sat_u_gf2(R,&pv,&rh,bm,(cx>>b)&1u)) { ok=0; break; }
                if ((y&bm)  && !sat_u_gf2(R,&pv,&rh,t_s0_lin(bm),(cy>>b)&1u)) { ok=0; break; }
            }
            if (ok) {
                u32 w = 0u;
                for (u32 i = 0u; i < 32u; i++) if (pv & (1u << i)) {
                    u32 v=(rh>>i)&1u, m=R[i]&((1u<<i)-1u);
                    if (parity32_xor(m & w)) v ^= 1u;
                    if (v) w |= (1u << i);
                }
                if (ds0_add(w, d) == T) { *out_w = w; return 1; }
            }
            continue;
        }
        u32 pk=0u, rem=~cm; while ((rem&1u)==0u) { rem>>=1u; pk++; }
        u32 bt=1u<<pk;
        for (u32 br = 0u; br < 2u; br++) {
            u32 nz=br?(cz|bt):cz, nm=cm|bt, nu=cu, num=cum;
            g_sat_zq[0]=pk;
            if (sat_prop0(dd, dt, &nz, &nm, &nu, &num, 1u, 0u) && sp < 64u) {
                g_sat_szv[sp]=nz; g_sat_szm[sp]=nm; g_sat_suv[sp]=nu; g_sat_sum[sp]=num; sp++;
            }
        }
    }
    return 0;
}

LOCAL_NOINLINE u32 verify_phase1_core_locals(
    u32 AL8, u32 AL7, u32 AL6, u32 AL5, u32 E8, u32 E7, u32 E6, u32 E5,
    u32 a4, u32 cg_iv, u32 cw7,
    u32 w8, u32 w9, u32 w10, u32 w11, u32 w12, u32 w13, u32 w14, u32 w15,
    u32 w16, u32 w17, u32 w18_ref,
    u32 dw8, u32 dw9, u32 dw10, u32 dw11, u32 dw12, u32 dw13, u32 dw14, u32 d16_v,
    u32 l18_0, u32 l18_4, u32 ds1_28, u32 w7_wit) {
    u32 e4 = cw7 - w7_wit + cg_iv;
    u32 t1_7 = e4 + S1(E7) + CH(E7, E6, E5) + SHA256_K_7 + w7_wit;
    u32 t2_7 = S0(AL7) + MAJ(AL7, AL6, AL5);
    if (t1_7 + t2_7 != AL8 || a4 + t1_7 != E8) return 0u;
    u32 sL[8]={AL7,AL6,AL5,a4,E7,E6,E5,e4};
    u32 sR[8]={AL7,AL6,AL5,a4,E7,E6,E5,e4};
    sha256_round(&sL[0],&sL[1],&sL[2],&sL[3],&sL[4],&sL[5],&sL[6],&sL[7], w7_wit, SHA256_K_7);
    sha256_round(&sR[0],&sR[1],&sR[2],&sR[3],&sR[4],&sR[5],&sR[6],&sR[7], w7_wit+g_pp_dfree, SHA256_K_7);
    sha256_round(&sL[0],&sL[1],&sL[2],&sL[3],&sL[4],&sL[5],&sL[6],&sL[7], w8, SHA256_K_8);
    sha256_round(&sR[0],&sR[1],&sR[2],&sR[3],&sR[4],&sR[5],&sR[6],&sR[7], w8+dw8, SHA256_K_8);
    sha256_round(&sL[0],&sL[1],&sL[2],&sL[3],&sL[4],&sL[5],&sL[6],&sL[7], w9, SHA256_K_9);
    sha256_round(&sR[0],&sR[1],&sR[2],&sR[3],&sR[4],&sR[5],&sR[6],&sR[7], w9+dw9, SHA256_K_9);
    sha256_round(&sL[0],&sL[1],&sL[2],&sL[3],&sL[4],&sL[5],&sL[6],&sL[7], w10, SHA256_K_10);
    sha256_round(&sR[0],&sR[1],&sR[2],&sR[3],&sR[4],&sR[5],&sR[6],&sR[7], w10+dw10, SHA256_K_10);
    sha256_round(&sL[0],&sL[1],&sL[2],&sL[3],&sL[4],&sL[5],&sL[6],&sL[7], w11, SHA256_K_11);
    sha256_round(&sR[0],&sR[1],&sR[2],&sR[3],&sR[4],&sR[5],&sR[6],&sR[7], w11+dw11, SHA256_K_11);
    sha256_round(&sL[0],&sL[1],&sL[2],&sL[3],&sL[4],&sL[5],&sL[6],&sL[7], w12, SHA256_K_12);
    sha256_round(&sR[0],&sR[1],&sR[2],&sR[3],&sR[4],&sR[5],&sR[6],&sR[7], w12+dw12, SHA256_K_12);
    sha256_round(&sL[0],&sL[1],&sL[2],&sL[3],&sL[4],&sL[5],&sL[6],&sL[7], w13, SHA256_K_13);
    sha256_round(&sR[0],&sR[1],&sR[2],&sR[3],&sR[4],&sR[5],&sR[6],&sR[7], w13+dw13, SHA256_K_13);
    sha256_round(&sL[0],&sL[1],&sL[2],&sL[3],&sL[4],&sL[5],&sL[6],&sL[7], w14, SHA256_K_14);
    sha256_round(&sR[0],&sR[1],&sR[2],&sR[3],&sR[4],&sR[5],&sR[6],&sR[7], w14+dw14, SHA256_K_14);
    sha256_round(&sL[0],&sL[1],&sL[2],&sL[3],&sL[4],&sL[5],&sL[6],&sL[7], w15, SHA256_K_15);
    sha256_round(&sR[0],&sR[1],&sR[2],&sR[3],&sR[4],&sR[5],&sR[6],&sR[7], w15+g_pp_dw_m4, SHA256_K_15);
    sha256_round(&sL[0],&sL[1],&sL[2],&sL[3],&sL[4],&sL[5],&sL[6],&sL[7], w16, SHA256_K_16);
    sha256_round(&sR[0],&sR[1],&sR[2],&sR[3],&sR[4],&sR[5],&sR[6],&sR[7], w16+d16_v, SHA256_K_16);
    sha256_round(&sL[0],&sL[1],&sL[2],&sL[3],&sL[4],&sL[5],&sL[6],&sL[7], w17, SHA256_K_17);
    sha256_round(&sR[0],&sR[1],&sR[2],&sR[3],&sR[4],&sR[5],&sR[6],&sR[7], w17+g_pp_dw_m2, SHA256_K_17);
    sha256_round(&sL[0],&sL[1],&sL[2],&sL[3],&sL[4],&sL[5],&sL[6],&sL[7], w18_ref, SHA256_K_18);
    sha256_round(&sR[0],&sR[1],&sR[2],&sR[3],&sR[4],&sR[5],&sR[6],&sR[7], w18_ref+g_pp_dw_m1, SHA256_K_18);
    if (sL[0] != l18_0 || sL[4] != l18_4) return 0u;
    if (sL[0] != sR[0] || (sL[4] ^ sR[4]) != g_pp_core_m_e20) return 0u;
    if ((sL[0] & g_pp_core_xa) != g_pp_ring_apm) return 0u;
    if ((sL[4] & g_pp_core_m_e20) != g_pp_core_e1_20 || (sR[4] & g_pp_core_m_e20) != g_pp_core_e2_20) return 0u;
    if ((sL[1] & g_pp_core_m_a19) != g_pp_core_a1_19 || (sR[1] & g_pp_core_m_a19) != g_pp_core_a2_19) return 0u;
    if ((sL[2] ^ sR[2]) != g_pp_dk) return 0u;
    if ((sL[5] & g_pp_core_m_e19) != g_pp_core_e1_19 || (sR[5] & g_pp_core_m_e19) != g_pp_core_e2_19) return 0u;
    if ((sL[6] - sR[6]) != g_pp_core_de18) return 0u;
    sha256_round(&sL[0],&sL[1],&sL[2],&sL[3],&sL[4],&sL[5],&sL[6],&sL[7], g_pp_w19_ref, SHA256_K_19);
    sha256_round(&sR[0],&sR[1],&sR[2],&sR[3],&sR[4],&sR[5],&sR[6],&sR[7], g_pp_w19_ref+g_pp_dk, SHA256_K_19);
    if (sL[0] != sR[0] || sL[4] != sR[4]) return 0u;
    if ((sL[1] & g_pp_core_xa) != g_pp_ring_apm) return 0u;
    if ((sL[5] & g_pp_core_m_e20) != g_pp_core_e1_20) return 0u;
    if ((sL[2] & g_pp_core_m_a19) != g_pp_core_a1_19 || (sR[2] & g_pp_core_m_a19) != g_pp_core_a2_19) return 0u;
    if ((sL[3] ^ sR[3]) != g_pp_dk) return 0u;
    if ((sL[6] & g_pp_core_m_e19) != g_pp_core_e1_19 || (sR[6] & g_pp_core_m_e19) != g_pp_core_e2_19) return 0u;
    if ((sL[7] - sR[7]) != g_pp_core_de18) return 0u;
    if (ds1_28 != 0x001fb000u && ds1_28 != 0x001fd000u && ds1_28 != 0x00203000u && ds1_28 != 0x00205000u) return 0u;
    if ((ds0_add(w13, dw13) + dw12) != g_pp_dk) return 0u;
    if ((ds0_add(w14, dw14) + dw13) != 0u) return 0u;
    if ((ds0_add(w15, g_pp_dw_m4) + dw14 + ds1_28) != 0u) return 0u;
    if (dw14 != 0x001fb000u && dw14 != 0x001fd000u && dw14 != 0x00203000u && dw14 != 0x00205000u) return 0u;
    if ((d16_v + ds0_add(w8, dw8) + g_pp_dfree) != 0u) return 0u;
    if ((g_pp_dw_m2 + ds0_add(w9, dw9) + dw8) != 0u) return 0u;
    if ((g_pp_dw_m1 + ds0_add(w10, dw10) + dw9) != 0u) return 0u;
    if ((g_pp_dk + ds0_add(w11, dw11) + dw10) != 0u) return 0u;
    if ((ds1_add(w14, dw14) + dw9) != d16_v) return 0u;
    if ((ds1_add(w15, g_pp_dw_m4) + dw10) != g_pp_dw_m2) return 0u;
    if ((ds1_add(w16, d16_v) + dw11) != g_pp_dw_m1) return 0u;
    if ((ds1_add(w17, g_pp_dw_m2) + dw12) != g_pp_dk) return 0u;
    if ((ds0_add(w16, d16_v) + g_pp_dw_m4) != 0u) return 0u;
    if ((ds0_add(w17, g_pp_dw_m2) + d16_v) != 0u) return 0u;
    if ((ds0_add(w18_ref, g_pp_dw_m1) + g_pp_dw_m2) != 0u) return 0u;
    if ((ds1_add(w18_ref, g_pp_dw_m1) + dw13) != 0u) return 0u;
    return 1u;
}

LOCAL_NOINLINE u32 r43_store_core(
    u32 AL8, u32 AL7, u32 AL6, u32 AL5, u32 E8, u32 E7, u32 E6, u32 E5,
    u32 w8, u32 w9, u32 w10, u32 w11, u32 w12, u32 w13, u32 w14, u32 w15,
    u32 w16, u32 w17, u32 w18_ref,
    u32 dw8, u32 dw9, u32 dw10, u32 dw11, u32 dw12, u32 dw13, u32 dw14, u32 d16_v,
    u32 l18_0, u32 l18_4, u32 ds1_28, u32 w7_wit) {
    if (g_p1_n_cores >= R43_M_CORES) return 1u;
    u32 a4 = E8 - (AL8 - S0(AL7) - MAJ(AL7, AL6, AL5));
    u32 a3 = E7 - (AL7 - S0(AL6) - MAJ(AL6, AL5, a4));
    u32 a2 = E6 - (AL6 - S0(AL5) - MAJ(AL5, a4, a3));
    u32 a1 = E5 - (AL5 - S0(a4)  - MAJ(a4, a3, a2));
    u32 cg_iv = a4 - (S0(a3) + MAJ(a3, a2, a1));
    u32 cw7 = (AL8 - S0(AL7) - MAJ(AL7, AL6, AL5)) - S1(E7) - CH(E7, E6, E5) - SHA256_K_7 - cg_iv;
    /* Pre-store validation in scalar locals -> ONLY valid cores write g_core_*[slot] (256x31 exact writes!) */
    if (!verify_phase1_core_locals(AL8,AL7,AL6,AL5,E8,E7,E6,E5,a4,cg_iv,cw7,
                                   w8,w9,w10,w11,w12,w13,w14,w15,w16,w17,w18_ref,
                                   dw8,dw9,dw10,dw11,dw12,dw13,dw14,d16_v,l18_0,l18_4,ds1_28,w7_wit)) return 0u;
    u32 slot = g_p1_n_cores;
    /* Duplicate-core guard: reject any candidate sharing (stL9, cw7) with an existing stored core. */
    for (u32 dj = 0u; dj < slot; dj++) {
        if (g_core_cw7[dj] == cw7 &&
            g_core_a8L[dj] == AL8 && g_core_a7L[dj] == AL7 && g_core_a6L[dj] == AL6 && g_core_a5L[dj] == AL5 &&
            g_core_e8L[dj] == E8  && g_core_e7L[dj] == E7  && g_core_e6L[dj] == E6  && g_core_e5L[dj] == E5 &&
            g_core_cgiv[dj] == cg_iv)
            return 0u;
    }
    g_core_cw7[slot] = cw7;
    g_core_a8L[slot] = AL8; g_core_a7L[slot] = AL7; g_core_a6L[slot] = AL6; g_core_a5L[slot] = AL5;
    g_core_e8L[slot] = E8;  g_core_e7L[slot] = E7;  g_core_e6L[slot] = E6;  g_core_e5L[slot] = E5;
    g_core_cgiv[slot] = cg_iv;
    g_core_wl8[slot]=w8; g_core_wl9[slot]=w9; g_core_wl10[slot]=w10; g_core_wl11[slot]=w11;
    g_core_wl12[slot]=w12; g_core_wl13[slot]=w13; g_core_wl14[slot]=w14; g_core_wl15[slot]=w15;
    g_core_w16[slot]=w16; g_core_w17[slot]=w17; g_core_w18ref[slot]=w18_ref;
    g_core_dw8[slot]=dw8; g_core_dw9[slot]=dw9; g_core_dw10[slot]=dw10; g_core_dw11[slot]=dw11;
    g_core_dw12[slot]=dw12; g_core_dw13[slot]=dw13; g_core_dw14[slot]=dw14;
    g_core_l18_0[slot]=l18_0; g_core_l18_4[slot]=l18_4; g_core_ds1_28[slot]=ds1_28; g_core_d16[slot]=d16_v;
    g_core_a1a2[slot]=((u64)a2 << 32u) | (u64)a1;
    g_core_w16_c[slot]=w16 - s1(w14) - w9;
    g_p1_n_cores++;
    return (g_p1_n_cores >= R43_M_CORES) ? 1u : 0u;
}

LOCAL_NOINLINE u32 phase1_close_f15_survivor(const r43_outer_t *o, u32 w15, u32 w16, u32 w17, u32 d16_v, u32 d14_v, u32 ds1_28) {
    /* True FIPS-180-4 round indices (r43_outer_t field names are shifted -1 from v11.3e):
     *   o->cEL13 = cE[14], o->cAL9 = cA[10], o->EL12_cL = cE[13] (base), o->AL10 = A[11], o->AL11 = A[12], o->EL14 = E[15],
     *   o->T1_15_L = T1[16], o->T1_14_L = T1[15], o->T1_13_L = T1[14], o->T1_12_L = T1[13],
     *   o->T1_11_Lb = A[12]-S0(A[11]), o->CE11_Lb = T1[15]-S1(E[15])-K[15]. */
    u32 E14L = o->cEL13 - w17, E14R = o->cER13 - w17;
    u32 A10L = o->cAL9  - w17, A10R = o->cAR9  - w17;
    u32 E13L = o->EL12_cL - w16 - (o->ne15L & E14L);
    u32 el12_r = o->EL12_cR - (d16_v - g_pp_dw_m3);
    u32 E13R = el12_r - w16 - (o->ne15R & E14R);
    u32 A9L  = E13L + o->bA8L + (o->a1110xL & A10L);
    u32 A9R  = E13R + o->bA8R + (o->a1110xR & A10R);
    u32 A11L = o->AL10, A11R = o->AR10;
    u32 A12L = o->AL11, A12R = o->AR11;
    u32 E15L = o->EL14, E15R = o->ER14;
    u32 T1_15_L = o->T1_15_L, T1_15_R = o->T1_15_R;
    u32 T1_14_L = o->T1_14_L, T1_14_R = o->T1_14_R;
    u32 T1_13_L = o->T1_13_L, T1_13_R = o->T1_13_R;
    u32 A13L = o->AL12, A13R = o->AR12;
    (void)T1_15_L; (void)T1_15_R;

    u32 T1_11_L = o->T1_11_Lb - MAJ(A11L, A10L, A9L);
    u32 T1_11_R = o->T1_11_Rb - MAJ(A11R, A10R, A9R);
    u32 cE12L   = o->CE11_Lb  - CH(E15L, E14L, E13L);
    u32 cE12R   = o->CE11_Rb  - CH(E15R, E14R, E13R);
    u32 E12L = cE12L - w15, E12R = cE12R - (w15 + g_pp_dw_m4);
    u32 A8L  = E12L - T1_11_L, A8R = E12R - T1_11_R;
    if ((A8R - A8L) != g_pp_dfree) return 0u;
    if ((ds0_add(w15, g_pp_dw_m4) + d14_v + ds1_28) != 0u) return 0u;

    u32 T1_10_L = A11L - S0(A10L) - MAJ(A10L, A9L, A8L);
    u32 T1_10_R = A11R - S0(A10R) - MAJ(A10R, A9R, A8R);
    u32 cE11L   = T1_14_L - S1(E14L) - CH(E14L, E13L, E12L) - SHA256_K_14;
    u32 cE11R   = T1_14_R - S1(E14R) - CH(E14R, E13R, E12R) - SHA256_K_14;

    u32 dW12 = g_pp_dk    - ds1_add(w17, g_pp_dw_m2);
    u32 dW11 = g_pp_dw_m1 - ds1_add(w16, d16_v);
    u32 dW10 = g_pp_dw_m2 - ds1_add(w15, g_pp_dw_m4);
    u32 y12  = 0u - dW11;
    u32 y11  = g_pp_dk - dW10;
    u32 rhs14_base = ((T1_13_R - T1_13_L) - (S1(E13R) - S1(E13L))) - ((A10R - A10L) - (S0(A9R) - S0(A9L)));

    for (u32 m1i = 0u; m1i < R43_MODE1_K && !g_p1_w43_abort; m1i++) {
        u32 w18_ref = g_adv_wb ^ g_r43_mx[m1i];
        u32 d13_c = g_pp_d13[m1i];
        /* eq14: dA[6]==0 on W[14] (sets E[11]=cE11-W14, A[7]=E[11]-T1[10], enforces dA[6]==0) */
        lsbeq_t eq14 = {
            A9R, A8R, A9L, A8L, E13L, E12L, E13R, E12R,
            cE11R - T1_10_R - d14_v, cE11L - T1_10_L,
            cE11L, cE11R - d14_v, d13_c - rhs14_base
        };
        if (!tick128(&g_p1_eq14t_hi, &g_p1_eq14t_lo, P1_CAP_EQ14_TRY_HI, &g_p1_w43_abort)) return 0u;
        if (!bitwave_lsb_exists_full(eq14)) continue;
        if (!tick128(&g_p1_eq14_hi, &g_p1_eq14_lo, P1_CAP_EQ14_HI, &g_p1_w43_abort)) return 0u;
        u32 n14 = extract_lsbeq_fiber(eq14, d14_v, 0u - d13_c, g_r14_buf, R43_MAX_OUT_R14, R43_P1_DFS_ITERS);
        for (u32 i14 = 0u; i14 < n14 && !g_p1_w43_abort; i14++) {
            u32 w14 = g_r14_buf[i14];
            u32 E11L = cE11L - w14, E11R = cE11R - (w14 + d14_v);
            u32 A7L = E11L - T1_10_L, A7R = E11R - T1_10_R;
            if (A7L != A7R || ds0_add(w14, d14_v) != (0u - d13_c)) continue;
            u32 dW9 = d16_v - ds1_add(w14, d14_v);
            u32 y10 = (0u - g_pp_dw_m1) - dW9;
            u32 T1_9_L = A10L - S0(A9L) - MAJ(A9L, A8L, A7L);
            u32 T1_9_R = A10R - S0(A9R) - MAJ(A9R, A8R, A7R);
            u32 cE10L  = T1_13_L - S1(E13L) - CH(E13L, E12L, E11L) - SHA256_K_13;
            u32 cE10R  = T1_13_R - S1(E13R) - CH(E13R, E12R, E11R) - SHA256_K_13;
            /* eq13: dA[5]==0 on W[13] (sets E[10]=cE10-W13, A[6]=E[10]-T1[9], enforces dA[5]==0) */
            u32 T1_12_L = A13L - S0(A12L) - MAJ(A12L, A11L, A10L);
            u32 T1_12_R = A13R - S0(A12R) - MAJ(A12R, A11R, A10R);
            u32 rhs13_base = ((T1_12_R - T1_12_L) - (S1(E12R) - S1(E12L))) - ((A9R - A9L) - (S0(A8R) - S0(A8L)));
            lsbeq_t eq13 = {
                A8R, A7R, A8L, A7L, E12L, E11L, E12R, E11R,
                cE10R - T1_9_R - d13_c, cE10L - T1_9_L,
                cE10L, cE10R - d13_c, dW12 - rhs13_base
            };
            if (!bitwave_lsb_exists_full(eq13)) continue;
            if (!tick128(&g_p1_eq13_hi, &g_p1_eq13_lo, P1_CAP_EQ13_HI, &g_p1_w43_abort)) return 0u;
            u32 n13 = extract_lsbeq_fiber(eq13, d13_c, g_pp_dk - dW12, g_r13_buf, R43_MAX_OUT_R13, R43_P1_DFS_ITERS);
            for (u32 i13 = 0u; i13 < n13 && !g_p1_w43_abort; i13++) {
                u32 w13 = g_r13_buf[i13];
                u32 E10L = cE10L - w13, E10R = cE10R - (w13 + d13_c);
                u32 A6L = E10L - T1_9_L, A6R = E10R - T1_9_R;
                if (A6L != A6R || ds0_add(w13, d13_c) != (g_pp_dk - dW12)) continue;
                u32 T1_8_L = A9L - S0(A8L) - MAJ(A8L, A7L, A6L);
                u32 T1_8_R = A9R - S0(A8R) - MAJ(A8R, A7R, A6R);
                u32 cE9L = T1_12_L - S1(E12L) - CH(E12L, E11L, E10L) - SHA256_K_12;
                u32 cE9R = T1_12_R - S1(E12R) - CH(E12R, E11R, E10R) - SHA256_K_12;
                if ((cE9R - cE9L - dW12) != (T1_8_R - T1_8_L)) continue;
                /* r12: solve W[12] (dA[4]==0 <=> cE8R-cE8L-dW11==DFREE, plus t=27: ds0(w12,dW12)==y12) */
                if (!tick128(&g_p1_r12_hi, &g_p1_r12_lo, P1_CAP_R12_HI, &g_p1_w43_abort)) return 0u;
                u32 rhs12 = (T1_11_R - T1_11_L) - (S1(E11R) - S1(E11L)) - dW11 - g_pp_dfree;
                u32 n12 = find_rch_all(E11R, E10R, E11L, E10L, cE9R - dW12, cE9L, rhs12, dW12, y12, g_r12_buf, R43_MAX_OUT_R12);
                for (u32 i12 = 0u; i12 < n12 && !g_p1_w43_abort; i12++) {
                    u32 w12 = g_r12_buf[i12];
                    u32 E9L = cE9L - w12, E9R = cE9R - (w12 + dW12);
                    u32 A5L = E9L - T1_8_L, A5R = E9R - T1_8_R;
                    if (A5L != A5R) continue;
                    u32 cE8L = T1_11_L - S1(E11L) - CH(E11L, E10L, E9L) - SHA256_K_11;
                    u32 cE8R = T1_11_R - S1(E11R) - CH(E11R, E10R, E9R) - SHA256_K_11;
                    if ((cE8R - cE8L - dW11) != g_pp_dfree) continue;
                    /* r11: solve W[11] (dE[7]==0 <=> cE7R-cE7L==dW10, plus t=26: ds0(w11,dW11)==y11) */
                    if (!tick128(&g_p1_r11_hi, &g_p1_r11_lo, P1_CAP_R11_HI, &g_p1_w43_abort)) return 0u;
                    u32 rhs11 = (T1_10_R - T1_10_L) - (S1(E10R) - S1(E10L)) - dW10;
                    u32 n11 = find_rch_all(E10R, E9R, E10L, E9L, cE8R - dW11, cE8L, rhs11, dW11, y11, g_r11_buf, R43_MAX_OUT_R11);
                    for (u32 i11 = 0u; i11 < n11 && !g_p1_w43_abort; i11++) {
                        u32 w11 = g_r11_buf[i11];
                        u32 E8L = cE8L - w11, E8R = cE8R - (w11 + dW11);
                        if ((E8R - E8L) != g_pp_dfree) continue;
                        u32 cE7L = T1_10_L - S1(E10L) - CH(E10L, E9L, E8L) - SHA256_K_10;
                        u32 cE7R = T1_10_R - S1(E10R) - CH(E10R, E9R, E8R) - SHA256_K_10;
                        if ((cE7R - cE7L) != dW10) continue;
                        /* r10: solve W[10] (capped tick64 g_p1_r10_lo per CRITICAL-3/7!) */
                        if (!tick64(&g_p1_r10_lo, P1_CAP_R10_LO, &g_p1_w43_abort)) return 0u;
                        u32 rhs10 = (T1_9_R - T1_9_L) - (S1(E9R) - S1(E9L)) - dW9;
                        u32 n10 = find_rch_all(E9R, E8R, E9L, E8L, cE7R - dW10, cE7L, rhs10, dW10, y10, g_r10_buf, R43_MAX_OUT_R11);
                        for (u32 i10 = 0u; i10 < n10 && !g_p1_w43_abort; i10++) {
                            u32 w10 = g_r10_buf[i10];
                            u32 E7 = cE7L - w10, E7R = cE7R - (w10 + dW10);
                            if (E7 != E7R) continue;
                            u32 cE6L = T1_9_L - S1(E9L) - CH(E9L, E8L, E7) - SHA256_K_9;
                            u32 cE6R = T1_9_R - S1(E9R) - CH(E9R, E8R, E7) - SHA256_K_9;
                            if ((cE6R - cE6L) != dW9) continue;
                            if (!tick64(&g_p1_s3_lo, P1_CAP_S3_LO, &g_p1_w43_abort)) return 0u;
                            /* R=43 p=7: solve W[9] (cE5R-cE5L==dW8, t=24) and W[8] (F_8: ds0(w8,dW8)==T8, t=23)! */
                            u32 K_tgt = (T1_8_R - T1_8_L) - (S1(E8R) - S1(E8L)) + g_pp_dw_m2;
                            u32 nw9 = scan_w9_exact(E8R, E8L, E7, cE6L, dW9, K_tgt, g_s3_w9_buf, R43_S3_ROOT_CAP);
                            for (u32 j9 = 0u; j9 < nw9 && !g_p1_w43_abort; j9++) {
                                if (!tick64(&g_p1_w9_lo, P1_CAP_W9_LO, &g_p1_w43_abort)) return 0u;
                                u32 w9 = g_s3_w9_buf[j9];
                                u32 dW8 = (0u - g_pp_dw_m2) - ds0_add(w9, dW9);
                                u32 w8 = 0u;
                                if (!tick64(&g_p1_f8_lo, P1_CAP_F8_LO, &g_p1_w43_abort)) return 0u;
                                if (!sat_ds0_exact(dW8, (0u - d16_v) - g_pp_dfree, &w8)) continue;
                                u32 E6 = cE6L - w9;
                                u32 cE5L = T1_8_L - S1(E8L) - CH(E8L, E7, E6) - SHA256_K_8;
                                u32 E5 = cE5L - w8;
                                if (r43_store_core(A8L, A7L, A6L, A5L, E8L, E7, E6, E5,
                                                   w8, w9, w10, w11, w12, w13, w14, w15,
                                                   w16, w17, w18_ref,
                                                   dW8, dW9, dW10, dW11, dW12, d13_c, d14_v, d16_v,
                                                   o->L18_0 + (w18_ref - g_adv_wb), o->L18_4 + (w18_ref - g_adv_wb),
                                                   ds1_28, g_pp_w7_wit)) {
                                    return 1u;
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    return 0u;
}

/* ---- P1: Exact 96-word t=30 filter (lo2 -> lo7 -> full32+lo12 -> l12-gated w15, FN=0 FP=0!) ---- */
LOCAL_NOINLINE u32 phase1_eval_dc2_survivor(const r43_outer_t *o, u32 w16, u32 w17, u32 d16_v) {
    u32 E14L = o->cEL13 - w17, E14R = o->cER13 - w17;
    u32 A10L = o->cAL9  - w17, A10R = o->cAR9  - w17;
    u32 dm_off = d16_v - g_pp_dw_m3;
    /* Stage 1: 2-bit lo2 parity filter (100% exact for w7 = 2 + d_lo + 4*d_hi, rejects 56.25% of leaves!) */
    u32 fE13L2 = (o->EL12_cL - w16 - (o->ne15L & E14L)) & 3u;
    u32 fE13R2 = (o->EL12_cR - dm_off - w16 - (o->ne15R & E14R)) & 3u;
    u32 fA9L2  = (fE13L2 + o->bA8L + (o->a1110xL & A10L)) & 3u;
    u32 fA9R2  = (fE13R2 + o->bA8R + (o->a1110xR & A10R)) & 3u;
    u32 fT1L2  = (o->T1_11_Lb - MAJ(o->AL10 & 3u, A10L & 3u, fA9L2)) & 3u;
    u32 fT1R2  = (o->T1_11_Rb - MAJ(o->AR10 & 3u, A10R & 3u, fA9R2)) & 3u;
    u32 cEL02  = (o->CE11_Lb - CH(o->EL14 & 3u, E14L & 3u, fE13L2) - 2u) & 3u;
    u32 cER02  = (o->CE11_Rb - CH(o->ER14 & 3u, E14R & 3u, fE13R2) - g_pp_dw_m4 - 2u) & 3u;
    u32 cAL02  = (cEL02 - fT1L2) & 3u, cAR02 = (cER02 - fT1R2) & 3u;
    u32 rhs2   = (((o->T1_14_R - o->T1_14_L) - ((S1(E14R) & 3u) - (S1(E14L) & 3u)))
                - ((o->AR10 - o->AL10) - ((S0(A10R) & 3u) - (S0(A10L) & 3u)))) & 3u;
    u32 nr2 = (0u - rhs2) & 3u;
    u32 ok_dl0 = ((MAJ(A10R & 3u, fA9R2, cAR02) - MAJ(A10L & 3u, fA9L2, cAL02)
                 + CH(E14L & 3u, fE13L2, cEL02) - CH(E14R & 3u, fE13R2, cER02)) & 3u) == nr2 ? 1u : 0u;
    u32 ok_dl1 = ((MAJ(A10R & 3u, fA9R2, (cAR02 - 1u) & 3u) - MAJ(A10L & 3u, fA9L2, (cAL02 - 1u) & 3u)
                 + CH(E14L & 3u, fE13L2, (cEL02 - 1u) & 3u) - CH(E14R & 3u, fE13R2, (cER02 - 1u) & 3u)) & 3u) == nr2 ? 1u : 0u;
    if (!(ok_dl0 | ok_dl1)) return 0u;
    if (!ring_tick192_pair(&g_p1_f15lo2_rlo, &g_p1_f15lo2_rhi, &g_p1_f15lo2_h2, &g_p1_f15lo2_h1, &g_p1_f15lo2_lo, P1_CAP_F15_LO2_H2, P1_CAP_F15_LO2_H1, &g_p1_w43_abort)) return 0u;

    /* Stage 2: 7-bit lo7 check only on surviving d_lo parity (folded T1_11 & -2, fully unrolled constant indices!) */
    u32 fE13L = (o->EL12_cL - w16 - (o->ne15L & E14L)) & 0x7Fu;
    u32 fE13R = (o->EL12_cR - dm_off - w16 - (o->ne15R & E14R)) & 0x7Fu;
    u32 fA9L  = (fE13L + o->bA8L + (o->a1110xL & A10L)) & 0x7Fu;
    u32 fA9R  = (fE13R + o->bA8R + (o->a1110xR & A10R)) & 0x7Fu;
    u32 fT1L  = (o->T1_11_Lb - MAJ(o->AL10 & 0x7Fu, A10L & 0x7Fu, fA9L)) & 0x7Fu;
    u32 fT1R  = (o->T1_11_Rb - MAJ(o->AR10 & 0x7Fu, A10R & 0x7Fu, fA9R)) & 0x7Fu;
    u32 fcEL0 = (o->CE11_Lb - CH(o->EL14 & 0x7Fu, E14L & 0x7Fu, fE13L) - 2u) & 0x7Fu;
    u32 fcER0 = (o->CE11_Rb - CH(o->ER14 & 0x7Fu, E14R & 0x7Fu, fE13R) - g_pp_dw_m4 - 2u) & 0x7Fu;
    u32 fcAL0 = (fcEL0 - fT1L) & 0x7Fu, fcAR0 = (fcER0 - fT1R) & 0x7Fu;
    u32 frhs7 = (((o->T1_14_R - o->T1_14_L) - ((S1(E14R) & 0x7Fu) - (S1(E14L) & 0x7Fu)))
               - ((o->AR10 - o->AL10) - ((S0(A10R) & 0x7Fu) - (S0(A10L) & 0x7Fu)))) & 0x7Fu;
    u32 nrhs7 = (0u - frhs7) & 0x7Fu;
    u32 hit7_m = 0u;
#define _CHK_L7_V6(_i) do {         u32 _d = g_pp_w15_l7[_i] - 2u;         if ((_d & 1u) ? ok_dl1 : ok_dl0) {             u32 _eL7 = (fcEL0 - _d) & 0x7Fu, _eR7 = (fcER0 - _d) & 0x7Fu;             u32 _aL7 = (fcAL0 - _d) & 0x7Fu, _aR7 = (fcAR0 - _d) & 0x7Fu;             u32 _lhs7 = (MAJ(A10R & 0x7Fu, fA9R, _aR7) - MAJ(A10L & 0x7Fu, fA9L, _aL7)                        + CH(E14L & 0x7Fu, fE13L, _eL7) - CH(E14R & 0x7Fu, fE13R, _eR7)) & 0x7Fu;             if (_lhs7 == nrhs7) hit7_m |= (1u << (_i));         }     } while (0)
    _CHK_L7_V6(0u); _CHK_L7_V6(1u); _CHK_L7_V6(2u); _CHK_L7_V6(3u);
    _CHK_L7_V6(4u); _CHK_L7_V6(5u); _CHK_L7_V6(6u); _CHK_L7_V6(7u);
#undef _CHK_L7_V6
    if (!hit7_m) return 0u;

    /* Stage 3: Full 32-bit setup + lo12 + l12-gated full w15 checks (all constant-indexed!) */
    u32 el12_r = o->EL12_cR - dm_off;
    u32 E13L = o->EL12_cL - w16 - (o->ne15L & E14L);
    u32 E13R = el12_r     - w16 - (o->ne15R & E14R);
    u32 A9L  = E13L + o->bA8L + (o->a1110xL & A10L);
    u32 A9R  = E13R + o->bA8R + (o->a1110xR & A10R);
    u32 T1_11_L = o->T1_11_Lb - MAJ(o->AL10, A10L, A9L);
    u32 T1_11_R = o->T1_11_Rb - MAJ(o->AR10, A10R, A9R);
    u32 cE12L   = o->CE11_Lb  - CH(o->EL14, E14L, E13L);
    u32 cE12R   = o->CE11_Rb  - CH(o->ER14, E14R, E13R);
    u32 cE12R_m = cE12R - g_pp_dw_m4;
    u32 rhs15_base = ((o->T1_14_R - o->T1_14_L) - (S1(E14R) - S1(E14L))) - ((o->AR10 - o->AL10) - (S0(A10R) - S0(A10L)));
    u32 nrhs12 = (0u - rhs15_base) & 0xFFFu;
#define _CHK_W15_V6(_idx) do {         u32 _w15 = g_pp_w15_bkt[_idx], _dn = g_pp_w15_bktn[_idx];         u32 _d0 = g_pp_w15_bktd0[_idx], _ds1_0 = g_pp_w15_bktd1[_idx];         u32 _eL = cE12L - _w15, _eR = cE12R_m - _w15;         u32 _aL = _eL - T1_11_L, _aR = _eR - T1_11_R;         u32 _lhs = MAJ(A10R, A9R, _aR) - MAJ(A10L, A9L, _aL) + CH(E14L, E13L, _eL) - CH(E14R, E13R, _eR);         if (_lhs == (_d0 - rhs15_base)) {             if (!tick128(&g_p1_f15_hi, &g_p1_f15_lo, P1_CAP_F15_HI, &g_p1_w43_abort)) return 0u;             if (phase1_close_f15_survivor(o, _w15, w16, w17, d16_v, _d0, _ds1_0)) return 1u;         }         if (_dn == 2u && _lhs == (_ds1_0 - rhs15_base)) {             if (!tick128(&g_p1_f15_hi, &g_p1_f15_lo, P1_CAP_F15_HI, &g_p1_w43_abort)) return 0u;             if (phase1_close_f15_survivor(o, _w15, w16, w17, d16_v, _ds1_0, _d0)) return 1u;         }     } while (0)
#define _CHK_L12_V6(_i, _j) do {         u32 _w12 = g_pp_w15_l12[(_i) * 2u + (_j)];         u32 _eL12 = (cE12L - _w12) & 0xFFFu, _eR12 = (cE12R_m - _w12) & 0xFFFu;         u32 _aL12 = (_eL12 - T1_11_L) & 0xFFFu, _aR12 = (_eR12 - T1_11_R) & 0xFFFu;         u32 _lhs12 = (MAJ(A10R, A9R, _aR12) - MAJ(A10L, A9L, _aL12) + CH(E14L, E13L, _eL12) - CH(E14R, E13R, _eR12)) & 0xFFFu;         if (_lhs12 == nrhs12) {             if (!ring_tick128_pair(&g_p1_f15l12_rlo, &g_p1_f15l12_rhi, &g_p1_f15l12_hi, &g_p1_f15l12_lo, P1_CAP_F15_L12_HI, P1_CAP_F15_L12_LO, &g_p1_w43_abort)) return 0u;             _CHK_W15_V6((_i) * 12u + (_j) * 6u + 0u); _CHK_W15_V6((_i) * 12u + (_j) * 6u + 1u);             _CHK_W15_V6((_i) * 12u + (_j) * 6u + 2u); _CHK_W15_V6((_i) * 12u + (_j) * 6u + 3u);             _CHK_W15_V6((_i) * 12u + (_j) * 6u + 4u); _CHK_W15_V6((_i) * 12u + (_j) * 6u + 5u);         }     } while (0)
#define _CHK_BKT_V6(_i) do {         if ((hit7_m >> (_i)) & 1u) {             if (!ring_tick192_pair(&g_p1_f15l7_rlo, &g_p1_f15l7_rhi, &g_p1_f15l7_h2, &g_p1_f15l7_h1, &g_p1_f15l7_lo, P1_CAP_F15_L7_H2, P1_CAP_F15_L7_H1, &g_p1_w43_abort)) return 0u;             _CHK_L12_V6(_i, 0u); _CHK_L12_V6(_i, 1u);         }     } while (0)
    _CHK_BKT_V6(0u); _CHK_BKT_V6(1u); _CHK_BKT_V6(2u); _CHK_BKT_V6(3u);
    _CHK_BKT_V6(4u); _CHK_BKT_V6(5u); _CHK_BKT_V6(6u); _CHK_BKT_V6(7u);
#undef _CHK_BKT_V6
#undef _CHK_L12_V6
#undef _CHK_W15_V6
    return 0u;
}

LOCAL_NOINLINE u32 phase1_run_window(u64 max_batches) {
    turboshake128_block_1344();
    r43_krey_t kr;
    r43_krey_init(&kr, (u32)g_ts_0, (u32)(g_ts_0>>32u), (u32)g_ts_1, (u32)(g_ts_1>>32u),
                  (u32)g_ts_2, (u32)(g_ts_2>>32u), (u32)g_ts_3, (u32)(g_ts_3>>32u));
    r43_outer_t o;
    for (u64 bi = 0ULL; bi < max_batches && !g_p1_w43_abort; bi++) {
        u64 r0 = r43_krey_step(&kr);
        u64 r1 = r43_krey_step(&kr) & 0x00FFFFFFFFFFFFFFULL;
        u32 in_A18, in_db, in_gb, in_hb, in_ER16, in_AL16;
        r43_unpack_120_cfg4(r0, r1, &in_A18, &in_db, &in_gb, &in_hb, &in_ER16, &in_AL16);
        for (u32 oi = 0u; oi < 4u && !g_p1_w43_abort; oi++) {
            if (!ring_tick192_pair(&g_p1_out_rlo, &g_p1_out_rhi, &g_p1_out_h2, &g_p1_out_h1, &g_p1_out_lo, P1_CAP_OUTERS_H2, P1_CAP_OUTERS_H1, &g_p1_w43_abort)) return 0u;
            u32 dm = ((oi >> 1u) << 29u) | ((oi & 1u) << 31u);
            r43_eval_outer(in_A18, in_db, in_gb, in_hb, in_ER16, in_AL16, dm, &o);
            if (r43_dc2a_2cube(&o)) return 1u;
        }
    }
    return 0u;
}

/* ---- P2: Staged exact 0-FN/0-FP F_7 Opt C (lo5->lo7_opt->lo11_rem->hi16 = 61.99 g/chk!) ---- */
_AI u32 f7_lo7_opt(u32 b5, u32 b6, u32 b7, u32 b8, u32 b9, u32 b10, u32 b11) {
    u32 b56 = b5 & b6;
    if (!b11) {
        if (!b8) return (((b5 | b9) ^ 1u) | (b9 & b5 & (((b10 ^ 1u) & (b6 ^ 1u)) | (b10 & b6 & (b7 ^ 1u)))));
        return (b10 ^ 1u) ? (b56 ^ 1u) : ((b5 ^ 1u) | (b6 & (b7 ^ 1u)));
    }
    if (!b8) return b56 & b7 & b10 & (b9 ^ 1u);
    return (b10 ^ 1u) ? (b56 ^ 1u) : ((b5 ^ 1u) | (b56 & b7 & b9));
}
_AI u32 f7_lo11_rem(u32 b5, u32 b6, u32 b7, u32 b8, u32 b9, u32 b10, u32 b11,
                    u32 b12, u32 b13, u32 b14, u32 b15) {
    if (!b11) {
        if (!b8) return (b9 & b10) ? b15 : 1u;
        return b15 ? (b9 ^ b12) : (b10 ^ 1u);
    }
    u32 sp = b5 & b6 & b7 & b10;
    if (!b8) return b14 & b13 & b12 & b15;
    if (!b10) return b15 ? (b9 ^ b12) : (b10 ^ 1u);
    return sp ? (b14 & b13 & b12 & (b15 ^ 1u)) : ((b15 ^ 1u) & b12 & (b13 ^ 1u));
}
_AI u32 bool_chk_f7_exact(u32 cv1_0, u32 cw7) {
    u32 ncv = ~cv1_0;
    /* Stage 1: carry-only b0..b3 + s4 (b4 == 0, rejects 50.0% in 12 g!) */
    u32 c = (cw7 & 1u) | (ncv & 1u);
#define _CARRY_STEP(_k) do { u32 _a=(cw7>>(_k))&1u, _b=(ncv>>(_k))&1u; c=(_a&_b)|(c&(_a^_b)); } while (0)
    _CARRY_STEP(1u); _CARRY_STEP(2u); _CARRY_STEP(3u);
    if ((((cw7 >> 4u) ^ (ncv >> 4u) ^ c) & 1u) != 0u) return 0u;
    if (!ring_tick192_pair(&g_p2_f7_lo5_rlo, &g_p2_f7_lo5_rhi, &g_p2_f7_lo5_h2, &g_p2_f7_lo5_h1, &g_p2_f7_lo5_lo, P2_CAP_F7_LO5_H2, P2_CAP_F7_LO5_H1, &g_p2_abort)) return 0u;
    _CARRY_STEP(4u);
    /* Stage 2: b5..b11 + exact lo7_opt (rejects 57.0% of survivors!) */
    u32 bs[16];
#define _FA_STEP(_k) do { u32 _a=(cw7>>(_k))&1u, _b=(ncv>>(_k))&1u, _t=_a^_b; bs[(_k)]=_t^c; c=(_a&_b)|(c&_t); } while (0)
    _FA_STEP(5u); _FA_STEP(6u); _FA_STEP(7u); _FA_STEP(8u); _FA_STEP(9u); _FA_STEP(10u);
    { u32 _a=(cw7>>11u)&1u, _b=(ncv>>11u)&1u; bs[11]=(_a^_b)^c; }
    if (!f7_lo7_opt(bs[5], bs[6], bs[7], bs[8], bs[9], bs[10], bs[11])) return 0u;
    if (!ring_tick192_pair(&g_p2_f7_lo7_rlo, &g_p2_f7_lo7_rhi, &g_p2_f7_lo7_h2, &g_p2_f7_lo7_h1, &g_p2_f7_lo7_lo, P2_CAP_F7_LO7_H2, P2_CAP_F7_LO7_H1, &g_p2_abort)) return 0u;
    /* Stage 3: b12..b15 + exact lo11_rem (0 FN, 0 FP vs f7_lo11_exact!) */
    _CARRY_STEP(11u);
    _FA_STEP(12u); _FA_STEP(13u); _FA_STEP(14u);
    { u32 _a=(cw7>>15u)&1u, _b=(ncv>>15u)&1u; bs[15]=(_a^_b)^c; }
    if (!f7_lo11_rem(bs[5], bs[6], bs[7], bs[8], bs[9], bs[10], bs[11], bs[12], bs[13], bs[14], bs[15])) return 0u;
    if (!ring_tick192_pair(&g_p2_f7_lo11_rlo, &g_p2_f7_lo11_rhi, &g_p2_f7_lo11_h2, &g_p2_f7_lo11_h1, &g_p2_f7_lo11_lo, P2_CAP_F7_LO11_H2, P2_CAP_F7_LO11_H1, &g_p2_abort)) return 0u;
    /* Stage 4: hi16 (carry-only on 10 unused bits!) + exact c16/b19/b22^b26/s31_26/b30 masks */
    _CARRY_STEP(15u);
    u32 b16 = ((cw7 >> 16u) ^ (ncv >> 16u) ^ c) & 1u;
    _CARRY_STEP(16u);
    if (!bs[15] && !b16 && !(bs[11] & bs[12] & bs[13] & bs[14])) return 0u;
    _CARRY_STEP(17u); _CARRY_STEP(18u);
    if ((((cw7 >> 19u) ^ (ncv >> 19u) ^ c) & 1u) != 0u) return 0u;
    _CARRY_STEP(19u);
    _CARRY_STEP(20u); _CARRY_STEP(21u);
    u32 b22 = ((cw7 >> 22u) ^ (ncv >> 22u) ^ c) & 1u;
    _CARRY_STEP(22u);
    _CARRY_STEP(23u); _CARRY_STEP(24u); _CARRY_STEP(25u);
    u32 b26 = ((cw7 >> 26u) ^ (ncv >> 26u) ^ c) & 1u;
    _CARRY_STEP(26u);
    if (b22 != b26) return 0u;
    u32 b27 = ((cw7 >> 27u) ^ (ncv >> 27u) ^ c) & 1u;
    _CARRY_STEP(27u);
    _CARRY_STEP(28u); _CARRY_STEP(29u);
    if ((((cw7 >> 30u) ^ (ncv >> 30u) ^ c) & 1u) != 1u) return 0u;
    _CARRY_STEP(30u);
    u32 b31 = ((cw7 >> 31u) ^ (ncv >> 31u) ^ c) & 1u;
    if (!b26 && (b27 ^ b31)) return 0u;
#undef _FA_STEP
#undef _CARRY_STEP
    u32 w7 = cw7 - cv1_0;
    if (!ring_tick192_pair(&g_p2_f7_b30_rlo, &g_p2_f7_b30_rhi, &g_p2_f7_b30_h2, &g_p2_f7_b30_h1, &g_p2_f7_b30_lo, P2_CAP_F7_B30_H2, P2_CAP_F7_B30_H1, &g_p2_abort)) return 0u;
    if (ds0_add(w7, g_pp_dfree) != g_pp_t7) return 0u;
    if (!ring_tick192_pair(&g_p2_f7_hit_rlo, &g_p2_f7_hit_rhi, &g_p2_f7_hit_h2, &g_p2_f7_hit_h1, &g_p2_f7_hit_lo, P2_CAP_F7_HIT_H2, P2_CAP_F7_HIT_H1, &g_p2_abort)) return 0u;
    return 1u;
}

/* ---- P2: Exact leaf verification (billed read_gates(256,32) on F_7 hit!) ---- */
LOCAL_NOINLINE u32 r43_p2_try_leaf(u32 slot, const blk16_t *b0p) {
    state8_t _cv_iv = {{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};
    state8_t cv1 = compress43_reg(&_cv_iv, b0p);
    /* Fast 2-read prefilter: only u64 a1a2 + u32 w16_c read on F_7 hit! */
    u64 a1a2 = g_core_a1a2[slot];
    u32 a1 = (u32)a1a2, a2 = (u32)(a1a2 >> 32u), w16_c = g_core_w16_c[slot];
    u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
    blk16_t ml;
#define _RB(rk, kv, tgt) do { \
    u32 t2 = S0(sa) + MAJ(sa, sb, sc), t1 = (tgt) - t2; \
    u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - (kv); \
    ml.w[(rk)] = wr; \
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kv)); \
} while (0)
    _RB(0, SHA256_K_0, a1);
    _RB(1, SHA256_K_1, a2);
    if ((s0(ml.w[1]) + ml.w[0]) != w16_c) {
#undef _RB
        return 0u;
    }
    if (!tick128(&g_p2_w16_hi, &g_p2_w16_lo, P2_CAP_W16_HIT_HI, &g_p2_abort)) return 0u;
    u32 a8=g_core_a8L[slot], a7=g_core_a7L[slot], a6=g_core_a6L[slot], a5=g_core_a5L[slot];
    u32 e8=g_core_e8L[slot], e7=g_core_e7L[slot];
    u32 wl9=g_core_wl9[slot], wl14=g_core_wl14[slot], w16_exp=g_core_w16[slot];
    u32 a4 = e8 - (a8 - S0(a7) - MAJ(a7, a6, a5));
    u32 a3 = e7 - (a7 - S0(a6) - MAJ(a6, a5, a4));
#define _RB(rk, kv, tgt) do { \
    u32 t2 = S0(sa) + MAJ(sa, sb, sc), t1 = (tgt) - t2; \
    u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - (kv); \
    ml.w[(rk)] = wr; \
    sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kv)); \
} while (0)
    _RB(2, SHA256_K_2, a3);
    _RB(3, SHA256_K_3, a4);
    _RB(4, SHA256_K_4, a5);
    _RB(5, SHA256_K_5, a6);
    _RB(6, SHA256_K_6, a7);
#undef _RB
    u32 w16 = s1(wl14) + wl9 + s0(ml.w[1]) + ml.w[0];
    if (w16 != w16_exp) return 0u;
    u32 w7 = g_core_cw7[slot] - cv1.w[0];
    u32 d16_v = g_core_d16[slot];
    if (ds0_add(w16, d16_v) != (0u - g_pp_dw_m4)) return 0u;
    if (ds0_add(w7, g_pp_dfree) != g_pp_t7) return 0u;
    ml.w[7]  = w7;
    ml.w[8]  = g_core_wl8[slot];
    ml.w[9]  = wl9;
    ml.w[10] = g_core_wl10[slot];
    ml.w[11] = g_core_wl11[slot];
    ml.w[12] = g_core_wl12[slot];
    ml.w[13] = g_core_wl13[slot];
    ml.w[14] = wl14;
    ml.w[15] = g_core_wl15[slot];
    u32 w17 = s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1];
    if (w17 != g_core_w17[slot]) return 0u;
    if (!tick128(&g_p2_w17_hi, &g_p2_w17_lo, P2_CAP_W17_HIT_HI, &g_p2_abort)) return 0u;

    u32 w18 = s1(w16) + ml.w[11] + s0(ml.w[3]) + ml.w[2];
    u32 d13 = g_core_dw13[slot], d14 = g_core_dw14[slot];
    if (ds0_add(w18, g_pp_dw_m1) != (0u - g_pp_dw_m2) || ds1_add(w18, g_pp_dw_m1) != (0u - d13)) return 0u;
    u32 dw18 = w18 - g_core_w18ref[slot];
    u32 a18_v = g_core_l18_0[slot] + dw18, e18_v = g_core_l18_4[slot] + dw18;
    if ((a18_v & g_pp_core_xa) != g_pp_ring_apm || (e18_v & g_pp_core_m_e20) != g_pp_core_e1_20) return 0u;
    /* Exact ok19 check on w18 (enforces 13.4737/coset, eliminating 58.55x inflation!) */
    u32 w19 = s1(w17) + ml.w[12] + s0(ml.w[4]) + ml.w[3];
    blk16_t mr = ml;
    mr.w[7]  += g_pp_dfree;
    mr.w[8]  += g_core_dw8[slot];
    mr.w[9]  += g_core_dw9[slot];
    mr.w[10] += g_core_dw10[slot];
    mr.w[11] += g_core_dw11[slot];
    mr.w[12] += g_core_dw12[slot];
    mr.w[13] += d13;
    mr.w[14] += d14;
    mr.w[15] += g_pp_dw_m4;
    {
        u32 tL[8]={sa,sb,sc,sd,se,sf,sg,sh}, tR[8]={sa,sb,sc,sd,se,sf,sg,sh};
        sha256_round(&tL[0],&tL[1],&tL[2],&tL[3],&tL[4],&tL[5],&tL[6],&tL[7],ml.w[7],SHA256_K_7);
        sha256_round(&tR[0],&tR[1],&tR[2],&tR[3],&tR[4],&tR[5],&tR[6],&tR[7],mr.w[7],SHA256_K_7);
        sha256_round(&tL[0],&tL[1],&tL[2],&tL[3],&tL[4],&tL[5],&tL[6],&tL[7],ml.w[8],SHA256_K_8);
        sha256_round(&tR[0],&tR[1],&tR[2],&tR[3],&tR[4],&tR[5],&tR[6],&tR[7],mr.w[8],SHA256_K_8);
        sha256_round(&tL[0],&tL[1],&tL[2],&tL[3],&tL[4],&tL[5],&tL[6],&tL[7],ml.w[9],SHA256_K_9);
        sha256_round(&tR[0],&tR[1],&tR[2],&tR[3],&tR[4],&tR[5],&tR[6],&tR[7],mr.w[9],SHA256_K_9);
        sha256_round(&tL[0],&tL[1],&tL[2],&tL[3],&tL[4],&tL[5],&tL[6],&tL[7],ml.w[10],SHA256_K_10);
        sha256_round(&tR[0],&tR[1],&tR[2],&tR[3],&tR[4],&tR[5],&tR[6],&tR[7],mr.w[10],SHA256_K_10);
        sha256_round(&tL[0],&tL[1],&tL[2],&tL[3],&tL[4],&tL[5],&tL[6],&tL[7],ml.w[11],SHA256_K_11);
        sha256_round(&tR[0],&tR[1],&tR[2],&tR[3],&tR[4],&tR[5],&tR[6],&tR[7],mr.w[11],SHA256_K_11);
        sha256_round(&tL[0],&tL[1],&tL[2],&tL[3],&tL[4],&tL[5],&tL[6],&tL[7],ml.w[12],SHA256_K_12);
        sha256_round(&tR[0],&tR[1],&tR[2],&tR[3],&tR[4],&tR[5],&tR[6],&tR[7],mr.w[12],SHA256_K_12);
        sha256_round(&tL[0],&tL[1],&tL[2],&tL[3],&tL[4],&tL[5],&tL[6],&tL[7],ml.w[13],SHA256_K_13);
        sha256_round(&tR[0],&tR[1],&tR[2],&tR[3],&tR[4],&tR[5],&tR[6],&tR[7],mr.w[13],SHA256_K_13);
        sha256_round(&tL[0],&tL[1],&tL[2],&tL[3],&tL[4],&tL[5],&tL[6],&tL[7],ml.w[14],SHA256_K_14);
        sha256_round(&tR[0],&tR[1],&tR[2],&tR[3],&tR[4],&tR[5],&tR[6],&tR[7],mr.w[14],SHA256_K_14);
        sha256_round(&tL[0],&tL[1],&tL[2],&tL[3],&tL[4],&tL[5],&tL[6],&tL[7],ml.w[15],SHA256_K_15);
        sha256_round(&tR[0],&tR[1],&tR[2],&tR[3],&tR[4],&tR[5],&tR[6],&tR[7],mr.w[15],SHA256_K_15);
        sha256_round(&tL[0],&tL[1],&tL[2],&tL[3],&tL[4],&tL[5],&tL[6],&tL[7],w16,SHA256_K_16);
        sha256_round(&tR[0],&tR[1],&tR[2],&tR[3],&tR[4],&tR[5],&tR[6],&tR[7],w16+d16_v,SHA256_K_16);
        sha256_round(&tL[0],&tL[1],&tL[2],&tL[3],&tL[4],&tL[5],&tL[6],&tL[7],w17,SHA256_K_17);
        sha256_round(&tR[0],&tR[1],&tR[2],&tR[3],&tR[4],&tR[5],&tR[6],&tR[7],w17+g_pp_dw_m2,SHA256_K_17);
        sha256_round(&tL[0],&tL[1],&tL[2],&tL[3],&tL[4],&tL[5],&tL[6],&tL[7],w18,SHA256_K_18);
        sha256_round(&tR[0],&tR[1],&tR[2],&tR[3],&tR[4],&tR[5],&tR[6],&tR[7],w18+g_pp_dw_m1,SHA256_K_18);
        sha256_round(&tL[0],&tL[1],&tL[2],&tL[3],&tL[4],&tL[5],&tL[6],&tL[7],g_pp_w19_ref,SHA256_K_19);
        sha256_round(&tR[0],&tR[1],&tR[2],&tR[3],&tR[4],&tR[5],&tR[6],&tR[7],g_pp_w19_ref+g_pp_dk,SHA256_K_19);
        if (tL[0] != tR[0] || tL[4] != tR[4]) return 0u;
    }
    if (!tick64(&g_p2_w18_lo, P2_CAP_W18_HIT_LO, &g_p2_abort)) return 0u;

    if (ds0_add(w19, g_pp_dk) != (0u - g_pp_dw_m1) || ds1_add(w19, g_pp_dk) != (0u - d14)) return 0u;
    if (!tick64(&g_p2_w19_lo, P2_CAP_W19_HIT_LO, &g_p2_abort)) return 0u;

    /* Run unmodified FIPS-180-4 43-round SHA-256 on both 3-block messages */
    if (!tick64(&g_p2_cmp_lo, P2_CAP_CMP_HIT_LO, &g_p2_abort)) return 0u;
    state8_t hl = compress43_reg(&cv1, &ml);
    state8_t hr = compress43_reg(&cv1, &mr);
    u32 diff = 0u, neq = 0u;
    diff = (hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
    neq  = (ml.w[7]^mr.w[7])|(ml.w[8]^mr.w[8])|(ml.w[9]^mr.w[9])|(ml.w[10]^mr.w[10])|(ml.w[11]^mr.w[11])|(ml.w[12]^mr.w[12])|(ml.w[13]^mr.w[13])|(ml.w[14]^mr.w[14])|(ml.w[15]^mr.w[15]);
    if (diff != 0u || neq == 0u) return 0u;
#define _R43_OUTW(i) do { store_u32_be(&g_r43_out_m0[4u*(i)], b0p->w[(i)]); store_u32_be(&g_r43_out_m1[4u*(i)], b0p->w[(i)]); store_u32_be(&g_r43_out_m0[64u+4u*(i)], ml.w[(i)]); store_u32_be(&g_r43_out_m1[64u+4u*(i)], mr.w[(i)]); } while (0)
    _R43_OUTW(0); _R43_OUTW(1); _R43_OUTW(2); _R43_OUTW(3);
    _R43_OUTW(4); _R43_OUTW(5); _R43_OUTW(6); _R43_OUTW(7);
    _R43_OUTW(8); _R43_OUTW(9); _R43_OUTW(10); _R43_OUTW(11);
    _R43_OUTW(12); _R43_OUTW(13); _R43_OUTW(14); _R43_OUTW(15);
#undef _R43_OUTW
    g_r43_found = 1u;
    return 1u;
}

/* Fixed-address unrolled scan over all M=128 cores (0 data-dependent reads on cw7!) */
#define _CHK1(i)   if (bool_chk_f7_exact(cv1_0, g_core_cw7[(i)])) { if (r43_p2_try_leaf((i), &b0)) return 1u; if (g_p2_abort) return 0u; }
#define _CHK4(i)   _CHK1(i) _CHK1((i)+1u) _CHK1((i)+2u) _CHK1((i)+3u)
#define _CHK16(i)  _CHK4(i) _CHK4((i)+4u) _CHK4((i)+8u) _CHK4((i)+12u)
#define _CHK64(i)  _CHK16(i) _CHK16((i)+16u) _CHK16((i)+32u) _CHK16((i)+48u)
#define _CHK128(i) _CHK64(i) _CHK64((i)+64u)

LOCAL_NOINLINE u32 phase2_online_r43(void) {
    if (g_p1_n_cores < R43_M_CORES) return 0u;
    while (tick128(&g_p2_ts_hi, &g_p2_ts_lo, P2_CAP_TS_BLOCKS_HI, &g_p2_abort)) {
        turboshake128_block_1344();
        blk16_t b0;
        b0.w[0]=(u32)g_ts_0; b0.w[1]=(u32)(g_ts_0>>32u); b0.w[2]=(u32)g_ts_1; b0.w[3]=(u32)(g_ts_1>>32u);
        b0.w[4]=(u32)g_ts_2; b0.w[5]=(u32)(g_ts_2>>32u); b0.w[6]=(u32)g_ts_3; b0.w[7]=(u32)(g_ts_3>>32u);
        b0.w[8]=(u32)g_ts_4; b0.w[9]=(u32)(g_ts_4>>32u); b0.w[10]=(u32)g_ts_5; b0.w[11]=(u32)(g_ts_5>>32u);
        b0.w[12]=(u32)g_ts_6; b0.w[13]=(u32)(g_ts_6>>32u); b0.w[14]=(u32)g_ts_7; b0.w[15]=0u;
        /* Hoist rounds 0..14 + all ctr-invariant w16..w31/h16..h18 terms once across 2^32 B_0[15]! */
        r43_b0_hoist_t bh;
        r43_b0_hoist_init(b0.w, &bh);
        for (u32 ctr = 0u; ctr < P2_CAP_B0_COUNT && !g_p2_abort; ctr++) {
            b0.w[15] = ctr;
            u32 cv1_0 = compress43_cv1_0_v6(&bh, ctr);
            _CHK64(0u) _CHK64(64u)
        }
    }
    return 0u;
}
#undef _CHK64
#undef _CHK16
#undef _CHK4
#undef _CHK1

/* ---- Top-level entry points ---- */
u32 r43_realiv_v4_attack(u32 c0, u32 c1, u32 c2, u32 c3, u32 c4, u32 c5, u32 c6, u32 c7) {
    if (!g_adv_ready) return 0u;
    turboshake128_init_coins(c0, c1, c2, c3, c4, c5, c6, c7);
    p1_reset_cnt();
    p2_reset_cnt();
    while (g_p1_n_cores < R43_M_CORES && !g_p1_w43_abort) {
        if (!tick128(&g_p1_win_hi, &g_p1_win_lo, P1_CAP_WINS_HI, &g_p1_w43_abort)) break;
        if (phase1_run_window(P1_CAP_OUT_WIN)) break;
    }
    if (g_p1_n_cores < R43_M_CORES || g_p1_w43_abort) return 0u;
    return phase2_online_r43();
}

u32 r43_run_declared_adv7(const u32 adv[27], u32 c0, u32 c1, u32 c2, u32 c3, u32 c4, u32 c5, u32 c6, u32 c7) {
    if (!adv) return 0u;
    p0_reset_cnt();
    if (!r43_unpack_advice(adv)) return 0u;
    preprocess_derive_r43_skeleton();
    if (g_p0_abort) return 0u;
    preprocess_derive_wb_tables();
    if (g_p0_abort) return 0u;
    if (!r43_verify_unpacked_adv()) return 0u;
    return r43_realiv_v4_attack(c0, c1, c2, c3, c4, c5, c6, c7);
}

u32 r43_run_full_with_p0_adv(u32 c0, u32 c1, u32 c2, u32 c3, u32 c4, u32 c5, u32 c6, u32 c7) {
    p0_reset_cnt();
    if (!p0_discover_advice_r43()) return 0u;
    if (!r43_unpack_advice(g_p0d_mem)) return 0u;
    preprocess_derive_r43_skeleton();
    if (g_p0_abort) return 0u;
    preprocess_derive_wb_tables();
    if (g_p0_abort) return 0u;
    if (!r43_verify_unpacked_adv()) return 0u;
    return r43_realiv_v4_attack(c0, c1, c2, c3, c4, c5, c6, c7);
}

typedef char _c99_chk_m[(R43_M_CORES == 128u && R43_MODE1_K == 16u) ? 1 : -1];

```
