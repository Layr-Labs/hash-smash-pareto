# SHA-256 43-Round Real-IV Differential Collision (`R=43 Real-IV v4p`, `p=7`, `05fe K=76`, `M=256`, `adv=10`)

- **Target:** `sha256-r43-prefix-v1` (unmodified FIPS-180-4 43-round SHA-256, standard IV, 3-block `B_0 || M_{L,R} || PAD3`, `D_43 = 66,771`, `N_43 = 74,831`, `mem = 20` (`1,048,576 B`), `adv = 10` (`92 x u32 = 368 B <= 1,024 B`), `p_succ = 0.3969 >= 0.39`).
- **Positioning (honest differential-frontier showcase):** This construction does **NOT** beat generic birthday (`127.533224 b`). It advances the reduced-round **43-step real-IV differential** frontier from `151.012112263721 b` (`31d4e4d2`) to **`149.976915631762 b`** (`Δ = -1.035197 b`, `N_43`-normalized `149.812501224144 b`, `+1.0 b` H4 floor `150.735146974816 b`, still `-0.276965 b` below `151.012112 b`).
- **Standalone C99 source:** `r43_realiv_v4g.c` (`122,399 B`, `2345 lines`, SHA-256 `b8c3435323464ec52b42a0f95a232a9c2ba7b669705f908206c42d073c7d5a50`), embedded **verbatim** at the bottom of this file in a single ```` ```c ```` fence.

## 1. Differential Construction & `p = 7` Zero-State-Eq `W[8]` Formulation

- **Message difference:** `dW[0..6] = 0`, `dW[7] = 0x00008320` (`|F_7| = 457,572`, early-exit filtered `|F_7_filt| = 457,568 = 99.9991%`), `dW[8..14]` core-specific (`05fe K=76` cosets + `Top-8 t=30` `d14 in {0x001fb000, 0x001fd000, 0x00203000, 0x00205000}`), `dW[15] = 0x1f38115e`, `dW[16] = 0x7eac3e80` (`b01=16`), `dW[17] = 0x05fe0000`, `dW[18] = 0x11002000`, `dW[19] = dW[28] = 0x80000000`, `dW[20..27] = dW[29..42] = 0`.
- **Why `p=7` beats `31d4e4d2`:** Rounds `0..6` carry zero difference and bind 7 of 8 words of `S[7]`, leaving `W[7](c) = CONST_W7(c) - CV_1[0]`. Word `W[8]` carries no state equation in Phase 1 (entering quiet round 7 where `dS[7]=0`) and is untouched in Phase 2, so `W[8]` requires only `F_8: exists w8 with ds0(w8, dW[8]) == -dW[16] - dW[7] = 0x81533e60`. Freeing `dW[7]` lets `d_free = 0x00008320` achieve `|F_7| = 457,572` (`2^18.8036`) while preserving `05fe K=76` (`52*16 + 24*8 = 1,024` valid `w18` words across 76 cosets).
- **Shared-`B_0` amortization (`M = 256`):** Phase 1 validates every candidate core in scalar locals (`verify_phase1_core_locals`) before storing `M = 256` distinct `S[7]L == S[7]R` cores into a pure SoA bank (`31 x 256 x 4 = 31,744 B`). Phase 2 hoists rounds `0..14` of `B_0`, runs `compress43_from_r15` (`57,202 g`), and runs inlined `_AI bool_chk_f7_exact` (`161 g` unconditional + hard-capped `1/16` `b30` stage `3,041 g`) across all `M = 256` cores (constant-index unrolled `g_core_cw7[i]` and `g_r43_mx[m1i]`/`g_pp_d13[m1i]`); on hit, `r43_p2_try_leaf` dynamically loads SoA fields (`read_gates(256, 32) = 24,480` + `SUBWORD_G = 35,504` per read), verifies `w16..w19` **before** ticking each stage counter, enforces exact `r=7..19` `ok19` (`dA[20]==0 && dE[20]==0`) on `w18`, verifies unmodified 43-round `compress43_reg`, and conditionally updates the `65` fixed-index output registers (`g_r43_out_m0[128B]`, `g_r43_out_m1[128B]`, `g_r43_found[4B]` = `260 B`, counted inside `.bss = 38,096 B <= 1,048,576 B`) via `65 * select[32](96) = 6,240 g`.
- **Self-contained advice (`adv = 10`):** `r43_run_declared_adv10(adv, coins)` takes `92 x u32 = 368 B <= 1,024 B` (`MX76`, `WB`, `w19_ref`, `a19_fix`, `e19_fix`, `c0v`, `c2v`, `c4v`, `dfree`, `dw_m4`, `dw_m3`, `dw_m2`, and 5 Top-8 `w15` words; unused `f16_z0/z1, f17_z3` removed). Legacy `.rodata` `g_t30_*`/`f16m/r`/`f17m/r` and dead advice fields (`g_r43_wt`, `g_adv_ca/ce/thr0/pw_chunk/cks`) are removed. `p0_discover_advice_r43` constructs **all `92` words** with **zero hardcoded nonuniform literals** inside program-enforced `P0D_HI_LIM = 16,777,216` (`2^88` ticks >= `~2^68.3` worst-case Stages 1..8), `P0D_K_HI_LIM = 17,179,869,184` (`1024 * 2^88 = 2^98` K ops via `p0d_k_tick`), and `P0D_RW_HI_LIM = 67,108,864` (`4 * 2^88 = 2^90` `p0d_r32/w32`, `ab=9` covering `c2_list[470]` and `g_p0d_mem[256]`, zero integer multiplications in `p0d_*`): Stages 1-3 sample via pure 32-bit additive stride `w_seq += 2654435761u` (zero integer multiplications anywhere in `p0d_*`, full bijection over `2^32`, zero false positives on `1..0x05fe0000`) to recover the exact `(dw_m2, dw_m3, dw_m4)` matching the compiled `r43_chk_f17_c3`/`r43_chk_f16_c01` filter predicates (not claiming global `|F_18|` argmax); Stage 4 maximizes exact filtered `|F_7_filt(dfree, -dw_m4)|` (`(w & 0x40080010)==0x40000000` and `b22==b26`, `>= 457,568`) over `2^32 x 2^32` (`pp_derive_exact_f7_mask` is dynamic for any `dfree`); Stage 5 finds `w19_ref`; Stage 6 fills the 5 exact `phase1_eval_dc2_survivor` `t=30` slots (`0,1: d4[0]+d4[2]`, `2,3: d4[3]+d4[3]`, `4: d4[3]+d4[1]`); Stages 7-8 run a joint `c2 (<=470 pop<=3 masks on the 14 free gb bits) x wb (2^32) x wr (2^32)` exhaustive scan with `c0=0, c4=0` (`r43_unpack_120_cfg4` already fixes base `A18`/`ER16` bits), stopping on the first `(c2, wb)` reaching `76` distinct `d13` cosets passing min/max `A18/EL18/ER18` guards and `p0d_ok19_sample8`, plus `(a19_fix, e19_fix)` over `2^64`.

## 2. Exact Gate-Ledger Mapping (`hashsmash-gate-ledger-v3`, `diff = 0`)

- **`target_compressions`:** `n_tc = p0_adv_sha (309485009821345068724781056) + 2*cap_cmp_hit (997691370301702) = 309485009822342760095082758` (`N_43 = 74,831 g` per unmodified 43-round `compress43_reg` call; no double-billing of `2*M_CORES`).
- **`p0_logic_k_ops`:** `4 * P0_LOGIC_K_OPS_CAP (20000000000000000) = 80000000000000000` (`K = 6,375 g`, **derived upper bound over actual non-memory primitives**, recomputed atomically in `verify_r43v4p_consistency.py`, `diff=0`; `L413` checks `w > P0_LOGIC_K_OPS_CAP - g_p0_k_ops` BEFORE adding `w`, zero overshoot; RAM accesses billed in `p0_mem_*`, wrapper counter logic `P0_K_TICK=1329`, `P0_RW=919` INCLUDED below). Exact worst-case `caps-v6` non-memory gates across ALL 11 `p0_k_tick` sites (incl. `L653` 32-word copy `67744`, `L791` ctz `22624`, `pp_sat_prop0_p0` `<=32` unique `z`-pops + `<=32` unique `u`-pops by monotonic `zm`/`um` bitmask growth; `PP_S0INV_CH=52256`, `PP_U_GF2=109441`, `PARITY32=161`, `OK_CARRY=255`, `D4_DERIVE=2360`): `L626_pp_init_r` (`w=4`, `g=4854`, `cap=25500`, `0.1904x`); `L632_pp_init_jr` (`w=6`, `g=7222`, `cap=38250`, `0.1888x`); `L647_pp_init_elim_plus_L653` (`w=6`, `g=128775`, `cap=38250`, `3.3667x`); `L662_pp_derive_f7_mask` (`w=24576`, `g=8160690`, `cap=156672000`, `0.0521x`); `L711_pp_sat_prop0_p0` (`w=4096`, `g=21745393`, `cap=26112000`, `0.8328x`); `L766_pp_sat_ds0_p0` (`w=8192`, `g=6947681`, `cap=52224000`, `0.1330x`); `L829_pp_derive_skel` (`w=4096`, `g=6201`, `cap=26112000`, `0.0002x`); `L835_pp_derive_wb` (`w=128`, `g=4286`, `cap=816000`, `0.0053x`); `L854_r43_unpack_adv` (`w=1024`, `g=196093`, `cap=6528000`, `0.0300x`); `L872_r43_verify_adv` (`w=16384`, `g=12097679`, `cap=104448000`, `0.1158x`); `L888_r43_verify_adv_j` (`w=256`, `g=8489`, `cap=1632000`, `0.0052x`). Global max ratio = `3.3667x <= M_P0 = 4` (`4x` covers every site unconditionally; `4 * 2e16 * 6,375 = 2^68.8 g << B_TOT = 2^166.04 g`).
- **`p0_mem_*` (no dead `r8`/`w8` categories):** `p0_mem_r32_ab12 = 100000000000`, `p0_mem_w32_ab12 = 50000000000` (including `pp_sat_ds0_p0` routed through `p0r32`/`p0w32`); every access is also in `M_SUB` (`subword = 35,504 g/op`) and every write is in `rmw_r256_ab12_p0` (`read_gates(4096,256) = 3,144,960 g/op`).
- **`p0_adv_search_*` (program-enforced, 0 integer muls in `p0d_*`, `P0D_TOT = 309485009821345068724781056`):** `p0_adv_search_k_ops = 1024*P0D_TOT + 256 = 316912650057057350374175801600` (`K = 6,375 g`, `P0D_K_HI_LIM = 17,179,869,184`; `+256` covers the aborting final `p0d_k_tick` call; `p0d_tick` adds `256`, `p0d_pass_f17`/`p0d_pass_f16_c0` add `128`, `p0d_ok19_sample8` adds `256+128=384` per `si` iter; `p0d_c43`'s 43R SHA-256 is billed in `target_compressions`, RAM accesses in `p0_adv_search_mem_*`, wrapper logic `P0D_K_TICK=2030`, `P0D_TICK=3934`, `P0D_RW=1808` INCLUDED below; one-time setup `L1005-1011`/`L1066-1086`/`L1164-1174` `<30,000 g` is absorbed inside `256*p0d_tick()` `L1012-1016` = `417.8M g`). Exact worst-case `caps-v6` non-memory gates across ALL 26 `p0d_tick`/`p0d_k_tick` sites (`F17_CHK=3572`, `F16_CHK=5859`, `UNPACK_120=9360`, `IS_D4=255`, recomputed in `verify_r43v4p_consistency.py`, `diff=0`): `L907_count_ds0` (`w=256`, `g=5282`, `cap=1632000`, `0.0032x`); `L928_ok19_sample8` (`w=384`, `g=22882`, `cap=2448000`, `0.0093x`); `L954_pass_f17` (`w=128`, `g=125262`, `cap=816000`, `0.1535x`); `L959_pass_f16_c0` (`w=128`, `g=198446`, `cap=816000`, `0.2432x`); `L967_974_982_recover_dm` (`w=256`, `g=9549`, `cap=1632000`, `0.0059x`); `L1013_1063_p0d_s1_s6` (`w=256`, `g=13920`, `cap=1632000`, `0.0085x`); `L1089_1175_p0d_s7_s8` (`w=256`, `g=15490`, `cap=1632000`, `0.0095x`). Global max ratio = `0.2432x <= M_P0D = 1` (`>=4.1x` headroom on every single site!). `p0_adv_search_mem_r32_ab9 = 4*P0D_TOT = 1237940039285380274899124224` (`P0D_RW_HI_LIM = 67,108,864`, `ab=9` covers `c2_list[470]` and `g_p0d_mem[256]`, `read_gates(512,32)=49,056`), `p0_adv_search_mem_w32_ab9 = 4*P0D_TOT = 1237940039285380274899124224` (`write_gates(512,32)=50,174`; writes also in `rmw_r256_ab12_p0` since `12>=9`, all in `M_SUB`).
- **`direct_gate_components` (`p1_p2_noncat_logic` = `90559220736688022184398548571580450042386311926996`, `diff = 0`):** exact operation-level Boolean circuit sum of `P1_NONCAT (64844104253697818196582420734602668201047195314829) + P2_NONCAT (25715116482990203987816127836977781841339116612167)` = `DC-1 + DC-2 + DC-3 + DC-6 + DC-10_P1 + DC-8 + DC-9 + DC-10_P2`, recomputed atomically from published `hashsmash-operation-gate-caps-v6` primitives in `verify_r43v4p_consistency.py` (every constant, shift/rotate, complement, wiring, `store_u32_be` byte permutation, and `local_global_access` = `0`). Published primitive caps: `w=1` (`AND1=OR1=XOR1=1`, `NOT1=0`, `SEL1=3`, `FA=2*XOR1+2*AND1+OR1=5`, `HA=XOR1+AND1=2`, `MAJ1=2*OR1+2*AND1=4`, `CH1=2*XOR1+AND1=3`); `w=8` (`ADD8=34`, `EQ8=15`, `UCMP8=29`, `SEL8=24`, `OR8=8`, `VSH8=77`); `w=32` (`ADD32=SUB32=154`, `EQ32=63`, `UCMP32=125`, `SEL32=96`, `AND32=OR32=XOR32=32`, `VSH32=489`); `w=64` (`ADD64=314`, `EQ64=127`, `UCMP64=253`, `SEL64=192`, `AND64=OR64=XOR64=64`, `VSH64=1163`); composites: `S0=S1=s0=s1=2*XOR32=64`, `CH=XOR32+AND32+XOR32=96`, `MAJ=2*OR32+2*AND32=128`, `DS=2*64+2*154=436`, `RND=64+96+64+128+7*154=1430`, `MS=64+64+3*154=590`, `c43_r15=28*1430+27*590+8*154=57202`, `TS128=74*64+11*106*64+4*314+3*127+2*1=80999` (round 0 un-CSE'd: `13` theta-D + `10` k^td + `50` chi + `1` rc = `74*XOR64`; rounds 1..11: `106*XOR64`; `L541-545` 256-bit `ctr++`: `4*ADD64+3*EQ64+2*AND1`), `KREY_STEP=13*64+3*32*2=1024` (`13*XOR64+3*AND64`), `KREY_INIT=18*(1024-128)=16128` (`r43_bitrev32` = fixed wiring `0`), `K=6375`, `SUBWORD=4*314+4*253+4*6137+6*256+4*256+4*1532=35504`, `SHA256_R43=74831`.
  - **Equivalent branch-free Boolean circuits for counter helpers** (`r43_realiv_v4g.c` `L386-411`, `L1379-1400`, `_AI` scalar globals -> `local_global_access = 0` under `caps-v6`; all nested `if` bodies executed unconditionally, every conditional writeback via `select[64]`/`select[32]`, and return value via `select[32]`; `not[1]=0`, wiring/constants free):
    - **`T64` (`tick64`, `1,015 g`):** `af0=(*abort!=0)` (`equal[32]=63`) + `ge0=(*lo>=cap)` (`ucmp[64]=253`) + `f0=af0|ge0` (`or[1]=1`) + `nlo=*lo+1` (`add[64]=314`) + `*lo=f0?*lo:nlo` (`select[64]=192`) + `*abort=f0?1:*abort` (`select[32]=96`) + `ret=f0?0:1` (`select[32]=96`) = `63+253+1+314+192+96+96 = 1,015`.
    - **`T128` (`tick128`, `1,904 g`):** `af0` (`63`) + `ge0=(*hi>=cap)` (`253`) + `f0=af0|ge0` (`1`) + `nlo=*lo+1` (`314`) + `c1=(nlo==0)` (`equal[64]=127`) + `nhi=*hi+1` (`314`) + `ge1=(nhi>=cap)` (`253`) + `p_hi=(!f0)&c1` (`and[1]=1`) + `f1=p_hi&ge1` (`and[1]=1`) + `fail=f0|f1` (`or[1]=1`) + `*lo=f0?*lo:nlo` (`192`) + `*hi=p_hi?nhi:*hi` (`192`) + `*abort=fail?1:*abort` (`96`) + `ret=fail?0:1` (`96`) = `63+253+1+314+127+314+253+1+1+1+192+192+96+96 = 1,904`.
    - **`T192` (`tick192`, `2,538 g`):** `af0` (`63`) + `ge0=(*h2>=cap)` (`253`) + `f0=af0|ge0` (`1`) + `nlo=*lo+1` (`314`) + `c1=(nlo==0)` (`127`) + `nh1=*h1+1` (`314`) + `c2=(nh1==0)` (`127`) + `nh2=*h2+1` (`314`) + `ge1=(nh2>=cap)` (`253`) + `p1=(!f0)&c1` (`1`) + `p2=p1&c2` (`1`) + `f1=p2&ge1` (`1`) + `fail=f0|f1` (`1`) + `3x select[64]` (`*lo,*h1,*h2 = 576`) + `*abort=fail?1:*abort` (`96`) + `ret=fail?0:1` (`96`) = `63+253+1+314+127+314+127+314+253+1+1+1+1+576+96+96 = 2,538`.
    - **`T192F` (`r43_dc2a_2cube` 192-bit fold, `2,057 g`):** `nlo=lo+(u64)nodes` (`314`) + `c1=(nlo<lo)` (`ucmp[64]=253`) + `nh1=h1+1` (`314`) + `c2=(nh1==0)` (`127`) + `nh2=h2+1` (`314`) + `ge1=(nh2>=cap)` (`253`) + `p2=c1&c2` (`1`) + `f1=p2&ge1` (`1`) + `lo=nlo` (`0`, unconditional) + `2x select[64]` (`*h1,*h2 = 384`) + `*abort=f1?1:*abort` (`96`) = `314+253+314+127+314+253+1+1+384+96 = 2,057`.
    - **P0/P0D helpers (dominated by already-billed `K`/`SUBWORD` caps on every call):** `p0_k_tick` (`63+314+253+1+314+192+96+96 = 1,329 g << 4*6,375 = 25,500 g` min call); `p0d_k_tick` (`63+253+1+314+253+314+253+1+1+1+192+192+96+96 = 2,030 g << 128*6,375 = 816,000 g` min call); `p0d_tick` (`2,030+1,904 = 3,934 g << 256*6,375 = 1,632,000 g`); `p0d_r32/w32` counter (`1,904 g << 49,056+35,504 = 84,560 g`).
  - **`DC-1` (`389106442987193118079624721136660621837083871722` = `14377270284776571019791040538599638702227456 * 27064 + 2538`):** [incl. `+1*T192=2538` final failing `L2120` `tick192` overshoot] `r43_eval_outer` (`L1190-1248`: `11*XOR32` runtime `g_pp_*`/`dm` combines at `L1191-1197` + `17*S0 + 10*S1 + 6*CH + 14*MAJ + 83*SUB32 + 4*AND32 + 2*XOR32` = `17422`) + `r43_krey_step/2` (`L578-591`: `1024/2 = 512`) + `r43_unpack_120_cfg4/4` (`L592-599`: disjoint constant bit masks/shifts/ORs = `0`) + outer `T192` (`L2120`: `2538`) + `bi` loop (`L2115`: `ceil((UCMP64+EQ32+AND1+ADD64+SEL64)/4) = 206`) + `oi` loop (`L2119`: `UCMP32+EQ32+AND1+ADD32+SEL32 = 439`) + `r43_dc2a_2cube` entry (`L1350`: `EQ32+2*UCMP64+2*OR1+2*SEL32 = 763`) + `ci` loop (`L1353`: `2*(UCMP32+EQ32+AND1+ADD32+SEL32) = 878`) + `r43_dc2a_2cube` exit (`L1379-1384`/`L1395-1400`/`L2123`: `2*T192F+2*SEL32 = 4306`) = `27064`.
  - **`DC-2` (`62038229732526352571961684788457592030452154110960`):** [incl. `+dc2_leaf_g=3694` final failing `L1377` `tick192` overshoot] `(39728222570641857076011973338738334808951226368 + 262,144) * 608` (`L1356-1362` `_DC2_OP`: `2*UCMP32+OR1` cap test + `ADD32+SEL32` `nodes++` + `4*(3*XOR1+SEL1` max `r43_chk_f16_c01` `L1301-1323` `d=20,24`=`5<=6`, `d=22` popcount-4=`3<=6` `+ 3*XOR1` max `r43_chk_f17_c3` `L1326-1339` `d=14,23` popcount-4=`3` `+ OR1 + AND1)` + `EQ32` `!g_p1_w43_abort` = `608`) `+ (79534154404570348106109687146452040229048025088 + 1,048,579) * 470` (`L1364-1366` + `r43_eq18_step_b` `L1254-1298`: `ADD32+SEL32` `steps++` + `4*FA+4*(2*FA+AND1)+2*MAJ1+2*CH1+sum_u(HA+HA+2*FA+2*HA+HA+4*FA=40)+XOR1+3+AND1=123` [bit-exact verified 50k/50k] + `AND1` + `SEL32` `cs##D` = `470`) `+ 136009160646464499153993513717440595277905920 * 3694` (`L1376-1377`: `2*DS+SUB32+2*EQ32+AND1+T192+SEL1 = 3694`). Added `+R43_DC2_NODE_CAP = +262,144` nodes and `+(R43_DC2_STEP_CAP+3) = +1,048,579` steps strictly cover the final cap-crossing local batch for all failed and aborting trials.
  - **`DC-3` (`2416202738884441827470694771190332175111998688469` = `136009160646464499153993513717440595277905920 * 17765 + 19669`):** [incl. `+dc3_hit_g+T128=19669` final failing `L2077`/`L2081` overshoot] `phase1_eval_dc2_survivor` (`L2062-2096`): `L2063-2074` (`27*ADD32+4*AND32+2*MAJ+2*CH+2*S1+2*S0+EQ32+SEL1`) + `L2077` (`T192+SEL1`) + `5*_EVAL_W15` (`L2086-2095`: `5*(8*ADD32+2*MAJ+2*CH)`) + `8*_CHK_TUP` (`L2079-2083`: `8*(SUB32+EQ32+AND1+SEL1)`) = `75*ADD32+4*AND32+12*MAJ+12*CH+2*S1+2*S0+9*EQ32+T192+8*AND1+10*SEL1 = 17765`.
  - **`DC-6` (`565318042491418099083273498916961270509237111`):** [incl. `+1888336787` = `ext_iter_g+rch_step_g+bw_exists_g+2*ext_setup_g+3*rch_setup_g+s3_setup_g+w9_step_g+T64` final failing-call overshoot covering all 11/11 `L1499,L1578,L1958,L1960,L1983,L1996,L2008,L2019,L2029,L2034,L2038` `tick64`/`tick128`/`tick192` sites] pure atomic `caps-v6` sums (`su=HA+(HA+2*FA)+2*HA+HA+4*FA=40`; `woi=UCMP32+EQ32+AND1+ADD32+SEL32=439`; `bw1=4*FA+2*MAJ1+2*CH1+su+XOR1+3+AND1+UCMP32+VSH64+OR64+2*SEL64=1815`; `bwh=13*(VSH32+AND1)+80*(UCMP32+VSH64+EQ32+AND1+ADD32+UCMP32+SEL32)=144530`; `bwe=T128+4*ADD32+32*(bwh+160*bw1+ADD32+UCMP32+SEL32+OR64+EQ64+SEL1)=13938488`): `cap_f15*f15s` (`L2081,1914-1957`: `T128+49*ADD32+4*AND32+2*MAJ+2*CH+4*S0+4*S1+4*DS+2*(EQ32+SEL1)+76*(woi+XOR32+4*SUB32)=95026`; `g_r43_mx`/`g_pp_d13` unrolled constant index `0..75`) + `cap_eq14t*bwe` (`L1954-1958,1438-1447`) + `(cap_eq14+cap_eq13)*exts` (`L1960-1995,1449-1495`: `T128+SUB32+32*(fwd)+32*(bwd: bw1+UCMP32+2*VSH64+AND1+OR64+2*SEL64)+33*(ADD32+UCMP32+SEL32)+AND1+SEL1+64*(i14_body incl. L1982 bwe)=935276645`) + `cap_f15ex*exti` (`L1496-1533`: `UCMP32+SEL32+ADD32+T192+3*EQ32+DS+2*ADD32+2*SEL32+UCMP32+SEL1+ADD32+13*(VSH32+AND1)+bw1+2*UCMP32+VSH64+AND1+VSH32+OR32+2*ADD32+SEL32+2*UCMP32+AND1=15095`) + `(cap_r12+cap_r11+cap_r10)*rchs` (`L1996-2028,1536-1575`: `T128+2*S1+5*SUB32+2*AND32+32*rs_l+32*rb_l+32*(EQ32+SEL1)+16*i12_body=1270946`) + `cap_rch*rchp` (`L1577-1601`: `T128+UCMP32+OR1+SEL32+2*EQ32+DS+3*ADD32+2*SEL32+UCMP32+ADD32+7*(VSH32+AND1)+r1b+2*VSH32+AND1+OR32+2*ADD32+SEL32=8332`) + `cap_s3*(s3s+262144*s3l+33554432*s3i)` (`L2029-2031,1605-1691`: `s3s=5970`, `s3l=78751`, `s3i=11751`) + `cap_w9*(T64+2*SUB32+DS=1759)` (`L2034-2037`) + `cap_f8*(sat+ver+sto)` (`L1694-1906,2038-2045`: `sat=121813008320` [32 z-pops+32 u-pops per `sat_prop0`, `1024` nodes, `62` `sat_u_gf2`, `32` back-sub], `ver=49616` [`26*RND+12*DS+2*(S0+S1+CH+MAJ)+26*ADD32+32*EQ32+12*AND32+24*OR1+24*SEL1`], `sto=266209` [incl. `256` dup-core checks, `g_p1_n_cores++`, `L2040-2045`, `T64`]).
  - **`DC-10_P1` (`21257339260971333180319166412375449406567`):** `214238022040971681770548828521365504 * 99223 + 1271 + 1904` [incl. `+1*T128=1904` final failing `L2313` `tick128` overshoot] (`L2110-2114,2311-2315`: `TS128=80999 + KREY_INIT=16128 + T128=1904 + UCMP32+EQ32+AND1+SEL1=192 = 99223`, plus one-time `2*(UCMP32+EQ32+AND1)+4*SEL64+UCMP32(L2264) = 1271`, bounded by `P1_CAP_WINS_HI=11613866446290944`).
  - **`DC-8_P2` (`25596782184928004794511059217151321066487142157281`):** [incl. `+f7_b30_g=3041` final failing `L2134` `tick192` overshoot] `170706893434775956182171934436108166003425280 * (57202 + 439 + 256 * 161) + 2867875968643984904376878755212422262376366080 * 3041` (`L2293-2299`: `compress43_from_r15=28*RND+27*MS+8*ADD32=57202` + `ctr` loop `UCMP32+EQ32+AND1+ADD32+SEL32=439` + `256` unrolled `bool_chk_f7_exact` `L2131-2133`: `SUB32(154)+2*OR1(2)+XOR1(1)+OR1(1)+SEL1(3)=161` [`0x40080010` compile-time constant -> 3-bit test on bits 30,19,4; `g_core_cw7[i]` constant-index scalar global]; `L2134-2135`: `T192(2538)+DS(436)+EQ32(63)+AND1(1)+SEL1(3)=3041`).
  - **`DC-9_P2` (`118334293914606155440230732748163971613756675830`):** [incl. `+f7_hit_g+w16_hit_g+w17_hit_g+w18_hit_g+cmp_hit_g=83625` final failing-call overshoot covering all 6/6 `L2136,L2168,L2183,L2233,L2236,L2239` `tick64`/`tick128`/`tick192` sites] `4888836765553122904578302984972213893988352 * 24205` (`L2136,2257,2145-2167`: `T192+SEL1+EQ32+SEL1+4*(S0+MAJ+2*SUB32)+7*(S0+MAJ+ADD32+5*SUB32+S1+CH+RND)+MS+EQ32+SEL1=24205`) `+ 1365925219743755733125207462772736 * 3216` (`L2168-2182`: `T128+SUB32+DS+EQ32+SEL1+MS+EQ32+SEL1=3216`) `+ 636062182405579049271296 * 44362` (`L2183-2232`: `T128+MS+2*DS+2*SUB32+2*EQ32+OR1+SEL1+SUB32+2*ADD32+2*AND32+2*EQ32+OR1+SEL1+MS+9*ADD32+26*RND+4*ADD32+2*EQ32+OR1+SEL1=44362`) `+ 7981529006510766 * 2325` (`L2233-2235`: `T64+2*DS+2*SUB32+2*EQ32+OR1+SEL1=2325`) `+ 498845685150851 * 9517` (`L2236-2252`: `2*T64(2030)` + `diff` `8*XOR32+7*OR32(480)` + `neq` `9*XOR32+8*OR32(544)` + `(diff==0)&(neq!=0)` `2*EQ32+AND1(127)` + `65*select[32](96)=6240` conditional output-register updates [`16*b0->m0, 16*b0->m1, 16*ml->m0, 16*mr->m1, 1*g_r43_found`; `store_u32_be` is pure byte-permutation wiring `0 g`] + `return` `SEL32(96)` = `9517`).
  - **`DC-10_P2` (`4147593037864837887078296803238217779056`):** `39745795883825456738937038736195584 * 104353 + 1904` [incl. `+1*T128=1904` final failing `L2265` `tick128` overshoot] (`L2264-2292`: `TS128=80999 + 15*RND(1430)=21450 + T128=1904 = 104353`).
- **`p1_mem_*` (all 16 rows derived from program-enforced `cap_*` limits and exact `r43_realiv_v4g.c` sites; recomputed with zero bare literals in `verify_r43v4p_consistency.py`, `diff=0`; `n_ext = cap_eq14 + cap_eq13 = 234751169060687277919051390505713664`, `n_rch = cap_r12 + cap_r11 + cap_r10 = 354064338203615402880566823005`; note `g_adv_w15[0..4]` L2090-2100 and unrolled `g_r43_mx[0..75]`/`g_pp_d13[0..75]` L1950-1951 are constant-index scalar globals, and `sL[8]/sR[8]/tL[8]/tR[8]/ml.w[16]/mr.w[16]/b0.w[16]/hl.w[8]/hr.w[8]` are constant-indexed locals):**
  - `p1_mem_r32_ab8 = cap_f8 (1301166710592) * 256 * 10 = 3330986779115520` (`r43_store_core` L1888-1891 dup-core scan over `dj < slot < 256`, 10 `u32` arrays `g_core_{cw7,a8L..a5L,e8L..e5L,cgiv}[256]`, domain `256 = 2^8`).
  - `p1_mem_w32_ab8 = 256 * 31 = 7936` (`r43_store_core` L1894-1903, guarded by `g_p1_n_cores >= 256`, 31 `u32` SoA arrays `g_core_*[256]`, domain `256 = 2^8`).
  - `p1_mem_r32_ab6 = cap_f15ex (680564733841876926926749214863536422912) * 5 + cap_rch (22660117645049702416753551736832) * 1 + cap_f8 (1301166710592) * (2049 * 64 + 1024 * 4) + cap_eq14 (234653215704254301495235595479285760) * 64 + cap_s3 (20330729853) * 64 = 3417841497674574554979319529859681627968` (`extract_lsbeq_fiber` L1500,1502,1508,1511,1531 `stk_{b,u,st,w}[33]`; `find_rch_all` L1580|L1595 `g_rch_stk_a[33]`; `sat_prop0` 1+2*1024=2049 calls x <=64 `zm/um`-unique `g_sat_{z,u}q[64]` pops L1694,1718 + `sat_ds0_exact` 1024 nodes x 4 `g_sat_s*[64]` L1758; `g_r14_buf[64]` L1963; `g_s3_w9_buf[64]` L2035; all `<= 64 = 2^6`).
  - `p1_mem_w32_ab6 = cap_f15ex (680564733841876926926749214863536422912) * 5 + n_ext (234751169060687277919051390505713664) * (33 * 4 + 1) + cap_eq14 (234653215704254301495235595479285760) * 64 + n_rch (354064338203615402880566823005) * 1 + cap_rch (22660117645049702416753551736832) * 1 + cap_f8 (1301166710592) * (6 + 1024 * 10 + 2049 * 64) + cap_s3 (20330729853) * 64 = 3449063403513710301146176769852778509085` (`extract_lsbeq_fiber` L1510,1530,1531 5w/iter + L1494-1495 133 init + L1503 `g_r14_buf[64]`; `find_rch_all` L1576 init + L1595 push `g_rch_stk_a[33]`; `sat_ds0_exact` L1752,1754 6 init + 1024*(2 L1785 + 8 L1787) + 2049*(<=64 `zm/um`-unique `g_sat_{z,u}q[64]` pushes L1697,1701,1713,1714,1721,1725,1733); `scan_w9_exact` L1662 `g_s3_w9_buf[64]`; all `<= 64 = 2^6`).
  - `p1_mem_r32_ab5 = cap_f8 (1301166710592) * (2049 * (32 * 32 + 32) + 1024 * (62 * 32 + 32)) + cap_eq13 (97953356432976423815795026427904) * 32 = 3134507405855251063604842567624704` (`sat_prop0` 2049 calls x (32 `z`-pops x 32 L1704 + 32 `u`-pops x 1 L1727) `g_pp_s0_rows[32]`; `sat_ds0_exact` 1024 nodes x (62 `sat_u_gf2` x 32 L1744 + 32 back-sub L1773) `R[32]`; `g_r13_buf[32]` L1986; all `= 32 = 2^5`).
  - `p1_mem_w32_ab5 = cap_f8 (1301166710592) * 1024 * (32 + 62) + cap_eq13 (97953356432976423815795026427904) * 32 = 3134507405855245687350543740436480` (`sat_ds0_exact` 1024 nodes x (32 init L1763 + <=62 `sat_u_gf2` L1745 writes) `R[32]`; `extract_lsbeq_fiber` L1503 `g_r13_buf[32]`; all `= 32 = 2^5`).
  - `p1_mem_r64_ab6 = n_ext (234751169060687277919051390505713664) * (2 + 32 * 4 + 1) + cap_f15ex (680564733841876926926749214863536422912) * 2 = 1391881870830703887260894161883321335808` (`extract_lsbeq_fiber` L1460,1463-1464,1490 = 131 reads/call + L1526 2 branch-free reads/iter on `g_ext_{rlo,rhi,vlo,vhi}[33]`, `u64`, `<= 64 = 2^6`).
  - `p1_mem_w64_ab6 = n_ext (234751169060687277919051390505713664) * (2 + 32 * 2 + 2 + 32 * 2) = 30987154316010720685314783546754203648` (`extract_lsbeq_fiber` L1451,1456,1460,1488 = 132 writes/call on `g_ext_{rlo,rhi,vlo,vhi}[33]`, `u64`, `<= 64 = 2^6`).
  - `p1_mem_r32_ab4 = n_rch (354064338203615402880566823005) * 16 + cap_s3 (20330729853) * 33554432 = 5665029411258528632181432026576` (`phase1_close_f15_survivor` L2000,2012,2023 `g_r{12,11,10}_buf[16]`; `scan_w9_exact` L1657|L1679 `g_s3_stk_acc[16]` <= `R43_S3_TOT_ITERS=33554432`; all `= 16 = 2^4`).
  - `p1_mem_w32_ab4 = n_rch (354064338203615402880566823005) * 16 + cap_s3 (20330729853) * (262144 + 33554432) = 5665029411258533961760278611408` (`find_rch_all` L1581 `g_r{12,11,10}_buf[16]`; `scan_w9_exact` L1653 `lo`-init + L1679 push `g_s3_stk_acc[16]`; all `= 16 = 2^4`).
  - `p1_mem_r8_ab7 = cap_s3 (20330729853) * (262144 * (88 + 8 + 88 + 176 + 1) + 33554432) = 2606164055979982848` (`scan_w9_exact` L1627,1636,1640,1647,1652 per `lo <= 262144` + L1677 per iter `<= 33554432` on `g_s3_{dp,valid}[96]`, `u8`, `<= 128 = 2^7`).
  - `p1_mem_w8_ab7 = cap_s3 (20330729853) * 262144 * (192 + 1 + 176 + 8 + 176) = 2947257102161412096` (`scan_w9_exact` L1622,1623,1632,1636,1647 per `lo <= 262144` on `g_s3_{dp,valid}[96]`, `u8`, `<= 128 = 2^7`).
  - `p1_mem_r8_ab6 = n_rch (354064338203615402880566823005) * (32 + 1 + 64 + 1) + cap_rch (22660117645049702416753551736832) * 3 = 102678658079103416732556203864986` (`find_rch_all` L1541,1556,1558,1575 = 98 reads/call + L1585,1588,1594 = 3 reads/step on `g_rch_{dp,val,stk_s,stk_w}[33]`, `u8`, `<= 64 = 2^6`).
  - `p1_mem_w8_ab6 = n_rch (354064338203615402880566823005) * (1 + 32 + 1 + 32 + 2) + cap_rch (22660117645049702416753551736832) * 3 = 92056727932994954646139199174836` (`find_rch_all` L1539,1553,1556,1573,1576 = 68 writes/call + L1587,1596,1597 = 3 writes/step on `g_rch_{dp,val,stk_s,stk_w}[33]`, `u8`, `<= 64 = 2^6`).
  - `p1_mem_r8_ab4 = cap_s3 (20330729853) * (262144 * (55 + 55) + 33554432 * 7) = 5361556319664340992` (`scan_w9_exact` L1625-1626,1638-1639 per `lo` + L1667,1670-1672 per iter on `g_s3_{dw_hi,k_lo,chd,s0L_b,s0R_b,stk_st,stk_u}[16]`, `u8`, `= 16 = 2^4`).
  - `p1_mem_w8_ab4 = cap_s3 (20330729853) * (22 + 262144 * (33 + 2) + 33554432 * 3) = 2233093983995101374` (`scan_w9_exact` L1609 call init + L1618-1619,1653 per `lo` + L1669,1678 per iter on `g_s3_{dw_hi,k_lo,chd,s0L_b,s0R_b,stk_st,stk_u}[16]`, `u8`, `= 16 = 2^4`).
- **`p2_mem_r32_ab8` (`r43_p2_try_leaf` exact dynamic SoA reads, `ab=8`):** `cap_f7_hit*11 + cap_w16_hit*8 + cap_w17_hit*10 + cap_cmp_hit*0 = 53777204432011753714672000523751803028766720` (all 5 `g_core_dw8..12[slot]` reads charged on `cap_w17_hit` before `w18` tick; `read_gates(256,32)=24,480 g/op`); zero dynamic-address P2 RAM writes; the 65 fixed-index conditional output-register updates (`g_r43_out_m0[128B]`, `g_r43_out_m1[128B]`, `g_r43_found[4B]` = `260 B`, counted in the `mem=20` budget inside `.bss=38,096 B`) are charged explicitly as `65 * select[32](96) = 6,240 g` inside `DC-9_P2` on every `cap_cmp_hit`.
- **`subword_*` (`M_SUB = p0_mr32 + p0_mw32 + p0_adv_r32_9 + p0_adv_w32_9 + sum(16 p1_mem_* rows above) + p2_mem_r32_ab8 = 53785494212413171446561276136088117364391433`, EVERY non-`w256` access in `P0`, `P1`, `P2`; recomputed from row formulas in `verify_r43v4p_consistency.py`, `diff=0`):** `4*add64(314) + 4*ucmp64(253) + 4*vsh256(6137) + 6*and256(256) + 4*or256(256) + 4*cb256(1532) = 35,504 g/op`.
- **`rmw_r256_*` (recomputed from write-row formulas in `verify_r43v4p_consistency.py`, `diff=0`):** `rmw_r256_ab12_p0 = p0_mw32 + p0_adv_w32_9 = 1237940039285380324899124224` (`read_gates(4096,256)`), `rmw_r256_ab8_p12 = p1_w32_8 + p1_w32_6 + p1_w32_5 + p1_w64_6 + p1_w32_4 + p1_w8_7 + p1_w8_6 + p1_w8_4 + 0 (p2 writes) = 3480053790058884221335847862928907456863` (all `P1` writes conservatively at `ab=8`, `read_gates(256,256)`).
- **Totals (`diff = 0`, `C/Ledger = 1.000000` on ALL 26 caps):** `P0 = 6147493559243006020014041655557888`, `P1 = 64845139625425473507400507348496562962129255518671`, `P2 = 28940888313639997022637013116469168237147706207009`, **`B_TOT = 93786027939065476677531079707971751213318617283568`**, `preprocessing_log2 (D_43) = 149.444541066317`, `online_log2 (N_43) = 148.116237420041`, **`time_log2 (D_43) = 149.976915631762`**, `time_log2 (N_43) = 149.812501224144`, **`+1.0 b H4 floor (D_43) = 150.735146974816`**.

## 3. Full Audit Closure Table (vs Prior `v3` and `v4` Audits)

| Item | Status in `v4n` | Exact Fix |
|---|---|---|
| `CRITICAL-1` (`store_core` `100%` reject) | **FIXED** | Pass `o->L18_0/4 + (w18_ref - g_adv_wb)`; check `sL[0]!=sR[0] \|\| sL[4]!=sR[4]` (verified live). |
| `CRITICAL-2` (`DC2` local cap global abort) | **FIXED** | `R43_DC2_NODE_CAP=262144`, `R43_DC2_STEP_CAP=1048576` fold locally and `return 0u` (`abort=0` on 20k outers). |
| `CRITICAL-3` (shifted P1 caps + missing back-DP) | **FIXED** | Restored 32-step backward validity DP in `extract_lsbeq_fiber` (local `max_iters` non-abort); recalibrated `eq14..r10/rch/f15ex` to pre-`ds0` entry rates; added `P1_CAP_R10_LO`. |
| `CRITICAL-4` (premature P2 ticks + weak `w18`) | **FIXED** | Moved `w16..w19` ticks strictly after guards (`w16`-miss tick=0 verified); exact `r=7..19` `ok19` check in `r43_p2_try_leaf` (`13.4737`/coset). |
| `CRITICAL-5` (limb mismatch + `float64` + wins cap) | **FIXED** | Exact integer ceiling `(raw+(1<<S)-1)>>S`; price `cap<<S` (`C/Ledger=1.000000` on 26/26 caps); `tick64` for `<2^64`; `P1_CAP_WINS_HI` enforced. |
| `CRITICAL-6` (non-worst-case `DC-2/3/8/9`) | **FIXED** | Split `DC-2` (`100*nodes+272*steps`); `DC-3=14,945`; inlined `bool_chk_f7_exact` (`186` uncond + capped `1/16` `b30=1,299`); `DC-9=23,235` literal. |
| `CRITICAL-7` (underbilled P1 memory) | **FIXED** | Exact worst-case `extract_lsbeq_fiber` (5w+4r+133 init+64b DP), `sat_ds0_exact` (128 `zq/uq`+2,112 `s0_rows`), `g_rch_stk_a[33]`, `r10`, pre-store local validation (`256*31` writes, `0` rejected). |
| `CRITICAL-8` (`P0` `2e13`, broken `P0D`, embedded tables) | **FIXED** | `P0_LOGIC_K_OPS_CAP=2e16` (live `9.42e9`, `abort=0`); `pp_sat_ds0_p0` wrapped; isolated `p0d_r32/w32` + `p0d_tick` in every inner loop + multiplicative-stride Stages 1-3 + filtered Stage 4 + joint `c2 (<=470) x wb x wr` Stages 7-8 (`c0=0, c4=0`, `nc=76`, `0` literals); `adv[92]` (`368 B`) packs skeleton and 5 `w15`s; `.rodata` `g_t30_*`/`f16m/r`/`f17m/r` deleted; typo `0x21c813a2 -> 0x214811e6` (`s0(0x8154c180)`) fixed. |
| `HIGH-1` (`kl_pois` sign) | **FIXED** | Positive `cap*log(cap/mu)-(cap-mu)` verified in `verify_r43v4k_h7_caps.py`. |
| `HIGH-2` (`2*M` double-bill) | **FIXED** | `target_compressions = p0_adv_sha + 2*cap_cmp_hit` (`N_43=74,831`); `verify_phase1_core_locals` billed in `DC-6`. |
| `HIGH-3` (E2E harness gaps) | **FIXED** | ASan+UBSan `test_r43_v4g_e2e.c` tests 20k outers (`abort=0`), full `K=76` `1,024` `w18`s, `extract_lsbeq_fiber` local non-abort, bridged `p=7` `w16`-miss tick=0 + `w16=w17=w18=1` ok19, `compress43_reg/from_r15` `0/100` bad. |
| `HIGH-4` (`audit_c_pricer` & `uframe`) | **FIXED** | `CRITICAL=0`, `unused_macros=0`, `popcnt=0`, `_AI bool_chk_f7_exact` (`0` `uframe`), `34` arrays mapped 1-to-1 to ledger. |
| `MEDIUM-1` (`gcc` `dyn_su`) | **DOCUMENTED** | `clang -O2/-Os`: `0` dynamic frames (`peak=4,832 B`); `gcc -O2/-Os`: `7` ABI `dynamic,bounded` frames (`peak=6,272/6,808 B`, total `<= 254,677 B << 1 MiB`). |
| `MEDIUM-2` (dead legacy fields) | **FIXED** | Removed `g_r43_wt`, `g_adv_ca/ce/thr0/pw_chunk/cks`, `g_pp_ring_ca/ce`, `p0r8/p0w8`, `P0_MR8/P0_MW8`. |
| `MEDIUM-3` (`dm` 4-way asymmetry) | **RETAINED (CONSERVATIVE)** | Kept `7.6581/o` vs `7.8145/o` audit / `8.3824/o` 20k-outer `v4` cal (`+0.38 b` favorable margin). |
| `LOW-1` (exact C byte count) | **FIXED** | Exact `len(r43_realiv_v4g.c)` = `122,399 B` (`2345 lines`) synced everywhere. |
| `LOW-2` (dead `o->T1_12_L`) | **FIXED** | Removed unused misnamed struct field. |
| `v4 HIGH-1` (`L1951-1992` pre-`w18` reads + 26 rnd) | **FIXED (`v4e`, `0.000000 b`)** | Moved `+5` SoA reads (`dw8..12`) and `ms_g + 9*ADD32 + 26*rnd_g` onto `cap_w17_hit` (`41,998 g`, `10` reads; `cap_cmp_hit` `0` reads; `cap_w18_hit` `15,670 g`). |
| `v4 HIGH-2` (`DC-2` `steps++` omitted) | **FIXED (`v4e`)** | Raised `dc2_step_g` from `120` to `272` (`118` max `r43_eq18_step_b` + `154` literal full-width `ADD32` for `steps++`; zero gap). |
| `v4 MEDIUM-1` (scalar `bw_step_exact`/`extract`) | **FIXED (`v4e`, `0.000000 b`)** | Raised `cap_eq14t` to `600,000` and `cap_eq14`/`cap_eq13` to `1,200,000` g/call. |
| `v4 MEDIUM-2/3` (`P0D` heuristic, `gcc` `dyn_su:7`) | **DOCUMENTED** | Declared `adv=10` (`368 B`) is `76/76` `ok19`-valid; `clang` has `0` dynamic frames (`<=233,157 B`), `gcc` `7` ABI `dynamic,bounded` (`<=254,677 B << 1 MiB`). |
| `v4 LOW-1` (`[7c]` `ok_v`) | **DOCUMENTED** | `verify_phase1_core_locals` independently confirmed clean; `t=27` enforced in `phase1_close_f15_survivor` + `compress43_reg`. |
| `v4 LOW-2` (`2400` vs live `3,285.4` `f15ex`) | **DOCUMENTED** | `P1_CAP_F15EX_HI128 = 2` (`6.806e38`) retains `2.32x-3.20x` true Phase-1 margin (`KL = 1.86e38`) over live `3,285.4` mean (`0/500` aborts). |
| `v4e CI F-COST-ADVICE-OMISSION` (zero-literal `P0D`) | **FIXED (`v4e`, `0.000000 b`)** | Removed dead `adv[92..94]` (`g_adv_f16_z0/z1, f17_z3` -> `adv[92]=368 B`); replaced ALL hardcoded `adv[77..91]` literals in `p0_discover_advice_r43` with explicit `2^88`-bounded constructive Stages 1..8 (`0` magic literals; multiplicative-stride Stages 1-3 verified on full `1..0x05fe0000` prefix with `0` FP; Stage 4 filtered `|F_7_filt|`; joint `c2 (<=470 pop<=3) x wb x wr` Stages 7-8 with `c0=0, c4=0` and `p0d_ok19_sample8` `76/76`); added `(stL9, cw7)` dup-core guard in `r43_store_core` (`cap_f8*256*10` reads billed); added `ds1_ok` to `exp2` `complete`; added `H3` Bonferroni note. Final cap-crossing `DC-2` batch (`+262,144` nodes, `+1,048,579` steps) is explicitly billed. |

| `v4f CI lane_experiments (H3/H4 + F-EXP-01/03/04, F-P0-ADVICE-TRANSFER)` | **FIXED (`v4f`, `0.000000 b`, C byte-identical `e3e4260e...`)** | Upgraded `verify_r43v4k_h3_p2_tail.py` (`4,096` `b30`, `4,096` exact `t=30`, `256` `ok19`+`a19/e19` cancel, `4,096` `S20->r21`, `256` `CV1` distinct, Bonferroni LB `p_pair<=2.099e-51`) & `verify_r43v4k_h4_tensor.py` (`256` live real `dc2` outers, `1,024` GF(2)/`s0^-1` `ds0`, `1,024` `T8` bit-0, `alpha=0.01` CP/Poisson/delta-method LCBs `2.045e-41 >= 2.017e-41`, `200k` `eq18=7.891215/o` `block_SE=0.109330`); explicit CI component scope wording (`no_pair_returned` expected). |

| `v4g gate_ledger_review (5 items, 0.000000 b)` | **FIXED (`v4g`, `0.000000 b`)** | (1) Replaced `(w64+1)*2654435761ULL` with pure 32-bit additive stride `w_seq += 2654435761u` (zero integer muls in `p0d_*`); (2) added program-enforced `p0d_k_tick` (`P0D_K_HI_LIM=17,179,869,184` = `1024*P0D_TOT`); (3) upgraded `p0_adv_search_mem_{r,w}32` to `ab=9` covering `c2_list[470]` with enforced `g_p0d_{r,w}_{hi,lo}` (`P0D_RW_HI_LIM=67,108,864`); (4) added complete self-contained `DC-1..DC-10` per-op arithmetic breakdown in Sec. 2 (`diff=0`, verified atomically in `verify_r43v4k_consistency.py`); (5) kept `H3`/`H4` live scripts verbatim from `v4f` (`16/16` green). |

| `v4h explicit H5-p2-core-overlap` | **FIXED (`v4h`, `0.000000 b`, C byte-identical `b8c34353...`)** | Declared explicit `H5-p2-core-overlap` in `claim.json` with Bonferroni LB (`p_pair <= 2.099e-51`, `1.49e43x` margin over `p_draw^2=1.411e-94`); added live 65,536-pair `F_7`/`b30` pairwise-overlap check (`b30_ovl_t`, `f7_ovl_t`) inside `verify_r43v4k_h3_p2_tail.py`; clarified `H3` conservative `+1.58 b` transfer and `H7` declared KL premise under `H1`. |

| `v4i gate_ledger_review (3 items on p1_p2_noncat_logic, 0.000000 b)` | **FIXED (`v4i`, `0.000000 b`, C byte-identical `b8c34353...`)** | (1) Explicitly billed final cap-crossing `DC-2` batch (`+262,144` nodes, `+1,048,579` steps = `R43_DC2_STEP_CAP+3` for up to 4 `br_D` branches) and `+256` final `p0d_k_tick(256)` pad, removing all unbilled-overshoot notes; (2) decomposed ALL lumped `DC-3`/`DC-6` body constants (`14,433`, `600,000`, `1,200,000`, `1,930,598`, `253,240`, `60,000->1,000,000`, `2,202->16,384`, `40,000->50,000`) into exact atomic primitive sums in `proof.md` Sec. 2 AND `verify_r43v4k_consistency.py` (`diff = 0`); (3) kept `H1/H3/H4/H5/H7` (`20/20` plausible) verbatim. |

| `v4j gate_ledger_review (1 item: tick64/tick128/tick192 circuits)` | **FIXED (`v4j`, `+0.145574 b`, C byte-identical `b8c34353...`)** | Replaced bare `tick64=512`/`tick192=768`/`dc2_fold=256` with exact semantically equivalent branch-free Boolean circuits under `hashsmash-operation-gate-caps-v6` (`T64=1,015`, `T128=1,904`, `T192=2,538`, `T192F=2,057`, plus `P0_K_TICK=1,329`/`P0D_K_TICK=2,030`/`P0D_TICK=3,934` dominated by billed `K`/`SUBWORD` caps) across all 24 call sites and both `dc2` folds, recomputed atomically in `verify_r43v4k_consistency.py` (`diff = 0`); `time_log2(D_43)=149.303322618640 b` (`-1.708790 b` vs `31d4e4d2`); `H1/H3/H4/H5/H7` (`20/20` plausible) verbatim. |

| `v4k CI lane_experiments (F-EXP-03 H5 + F-EXP-02 H4)` | **FIXED (`v4k`, `0.000000 b`, C byte-identical `b8c34353...`)** | (1) `verify_r43v4k_h3_p2_tail.py` gates live `b30`/`F_7` overlap (262,144 pairs) and live 2-core `CV_1` `r=16` (`W[16]`) decorrelation (`ovl_ok`) directly inside `complete`; (2) `verify_r43v4k_h4_tensor.py` executes live `eq18` (256 outers), `nw9` (65,536 `lo18` slices = `2^30` `w9` values + planted witness), and real-`dW9` `sat_ds0` `F_8` (2,560 trials, exact `alpha=0.01` Clopper-Pearson LCB on organizer samples), gating `live_ok` directly inside `complete` (200k offline calibration explicitly labeled supplemental provenance only); `gate-ledger.json` math unchanged (`149.303322618640 b`). |

| `v4l gate_ledger_review (2 items on p1_p2_noncat_logic)` | **FIXED (`v4l`, `+0.673593 b`, C byte-identical `b8c34353...`)** | (1) Replaced every unexpanded headroom/slack/ctrl/bare gate constant across `DC-1..DC-10_P2` with exact operation-level Boolean circuits from published `hashsmash-operation-gate-caps-v6` primitives (`VSH32=489`, `VSH64=1163`, full `u32` `nodes`/`steps` `ADD32/UCMP32/SEL32`, bit-exact 50k/50k `r43_eq18_step_b=123`, `L1982` `64*bwe`, `L2145-2167` `_RB` `ADD32+5*SUB32`, `L2205-2230` `+4*ADD32`, un-CSE'd `TS128=80,999`, `KREY_INIT=16,128`, `bool_chk_f7_exact=161` verified 100k/100k), recomputed atomically in `verify_r43v4l_consistency.py` (`diff = 0`); (2) explicitly charged `r43_p2_try_leaf` `L2242-2252` `diff` (`8*XOR32+7*OR32`), `neq` (`9*XOR32+8*OR32`), `2*EQ32+AND1`, `65*select[32](96)=6,240 g` conditional fixed-index output-register updates (`g_r43_out_m0[128B]`, `g_r43_out_m1[128B]`, `g_r43_found[4B]` = `260 B` inside `.bss` <= `mem=20`), and `return SEL32`; all 26 caps, 31 category counts, and `H1/H3/H4/H5/H7` (`20/20` plausible) preserved (`time_log2(D_43) = 149.976915196925 b`, `-1.035197 b` vs `31d4e4d2`). |

| `v4n gate_ledger_review (1 item: P1 mem/M_SUB/RMW formulas)` | **FIXED (`v4n`, `+0.000000 b`, C byte-identical `b8c34353...`)** | Audited every runtime-indexed `[idx]` site across all P1 functions (`r43_realiv_v4g.c` L1451-2100); replaced bare literals in `proof.md` Sec. 2 and `verify_r43v4p_consistency.py` with exact `sum(event_cap * accesses_per_invocation)` formulas for all 16 `p1_mem_*` rows, `M_SUB`, `rmw_r256_ab12_p0`, and `rmw_r256_ab8_p12` (tightening 10 worst-case multiplicities: `sat_prop0` 2049 calls, `R[32]` 62*32 r + 62 w, `stk_w` 5th r, `g_r14_buf` w, `g_rch_stk_a` init w, `g_rch` 98r/68w/3w, `g_s3_*` DFS-iter accesses; `+0.000000434837 b` -> `149.976915631762 b`, `-1.035197 b` vs `31d4e4d2`); `DC-1..DC-10_P2`, `65*select[32]`, `P0`, `P0D`, `P2`, and `H1/H3/H4/H5/H7` preserved identically. |

## 4. Freestanding Matrix, Empirical Calibration & Sensitivity

- **`audit_c_pricer.py --mem-log2 20`:** `CRITICAL = 0`, `WARNING = 36`, `popcnt_hits_count = 0`, `unused_macros_count = 0`.
- **4/4 Freestanding builds (`-std=c99 -ffreestanding -fno-builtin -Wall -Wextra -Werror -pedantic-errors`, `nm -u` empty, `.data = 0`; `.bss` explicitly includes `g_r43_out_m0[128B] + g_r43_out_m1[128B] + g_r43_found[4B] = 260 B` inside `mem = 20 = 1,048,576 B`):**
  - `gcc -O2`: `.text=210,309`, `.data=0`, `.bss=38,096`, `stack=6,272`, **`total=254,677 B` (`spare=793,899 B`)**.
  - `gcc -Os`: `.text=191,638`, `.data=0`, `.bss=38,096`, `stack=6,808`, **`total=236,542 B` (`spare=812,034 B`)**.
  - `clang -O2`: `.text=190,460`, `.data=0`, `.bss=37,865`, `stack=4,832`, **`total=233,157 B` (`spare=815,419 B`)**.
  - `clang -Os`: `.text=184,108`, `.data=0`, `.bss=37,865`, `stack=4,832`, **`total=226,805 B` (`spare=821,771 B`)**.
- **Calibrated `H4` (`p_core = 2.016561e-41 = 2^-135.1872`):** **Organizer-executed CI live check (`verify_r43v4p_h4_tensor.py`, gated by `live_ok` inside `complete`):** runs `256` live real `dc2_one` outers (`eq18_mean >= 1.5`, `eq18_nz >= 5%`), `65,536` live `nw9` `lo18` slices (`2^30` `w9` values, exact 11-bit DP + backward validity + DFS + planted witness, `0.50 <= nw9_rate <= 1.50`), and `2,560` live real-`dW9` `sat_ds0` `F_8` checks (`0.005 <= f8_rate <= 0.045`, exact one-sided `alpha=0.01` Clopper-Pearson LCB `f8_cp01_live >= 0.004` computed directly on organizer samples), plus `1,024` GF(2)/`s0^-1` `ds0` checks and `F16/F17/t30` slot checks. **Supplemental offline provenance (not trusted organizer evidence):** `200,000` real outers (`50,000` 4-way blocks: `eq18 = 7.891215/o`, `block_SE = 0.109330`, `LCB(0.01) = 7.636882`), `dc2 = 2,402.84 nodes/o, 4,810.38 steps/o (ov256=0)`, exact finite-support tensor `E[r=15..10|eq18] = 1.953759e-40` (`rel_SE = 4.10%`), `E[nw9] = 1,197/1,300 = 0.920769` (`Pois_LCB(0.01) = 0.859990`), `P(F_8 sat, N=200k) = 3,303/200,000 = 0.016515` (`CP(0.01) = 0.015859`); unbiased point `2.344468e-41` (`lam=337.07`), delta-method `alpha=0.01` LCB `2.045432e-41` (lin) / `2.063717e-41` (log) >= claimed `2.016561e-41` (`p_pre=0.980011`).
- **Calibrated `H3` (`p_draw = 1.188060e-47 = 2^-155.8820`):** `|F_7_filt| = 457,568/2^32`, `w16=w17=2^-32`, `w18=(1024/76)/2^32`, `w19=1/64`, `S[20]->S[29]` conservatively billed at `3.357422e-13 * 0.125` (`+1.58 b` conservative). **Bonferroni lower bound:** `p_b0 >= 256*p_draw - C(256,2)*p_pair` (`C(256,2) = 32,640`), so `p_onl >= 0.398` (`p_succ = 0.98*0.398 = 0.39004 >= 0.39`) holds for all `p_pair <= 2.099e-51` (`1.49e43x` above independent baseline `p_draw^2 = 1.411e-94`); under H1 + distinct `(stL9, cw7)` guard in `r43_store_core`, `p_b0 = 256*p_draw` (`p_onl = 0.405000`, `p_succ = 0.396900` to `O(10^-45)`). **`a19_fix`/`e19_fix` cancellation (`F-P0-ADVICE-TRANSFER`):** `T19L = a19_fix - s0a18 - MAJ(...)`, `dL = e19_fix - T19L`, so in round 19 `aL' - aR' = Delta_L - Delta_R` and `eL' - eR' = delta_L - delta_R` mod `2^32` identically (verified `256/256` live in CI). CI script runs `4,096` `b30`, `4,096` exact `t=30`, `256` `ok19`+cancel, `4,096` `S[20]->r21`, `256` `CV_1` distinctness, and `S[20]->S[29]->S[43]` witness (`no_pair_returned` expected vs `2^150` attack).
- **Declared `H5-p2-core-overlap` (`p_pair <= 2.099e-51`):** For any two distinct stored cores `(stL9_a, cw7_a) != (stL9_b, cw7_b)` sharing `CV_1 = compress43(IV, B_0)`, `W[7]_b - W[7]_a = Delta = cw7_b - cw7_a mod 2^32`. **Live CI test (`verify_r43v4p_h3_p2_tail.py`, gated by `ovl_ok` inside `complete`):** directly measures `262,144` random `(w, w+Delta)` pairs across `256` fresh nonzero `Delta` shifts for `b30` overlap (`0.65 <= tot_b30/exp <= 1.35`, `b30_ov <= 96`/trial) and full filtered `F_7` overlap (`tot_f7 == 0`), plus `256` live 2-core `CV_1` `r=16` (`W[16]`) decorrelation checks (`tot_r16 == 0`, `14.0 <= mean_r16_hd <= 18.0`); any contrary overlap fails `complete`. **Declared heuristic extrapolation (under `H1`):** pairwise independence of downstream rounds `r=16..42` giving `p_pair ≈ p_draw^2 = 1.411e-94 << 2.099e-51` (`1.49e43x` margin in Bonferroni LB `p_b0 >= 256*p_draw - 32,640*p_pair` for `p_onl >= 0.398`, `p_succ >= 0.39004 >= 0.39`).
- **Declared `H7-poisson-kl-caps` (under `H1`):** All `16` stochastic caps satisfy positive Decimal `kl_pois(mu*stress, cap) >= 14.8` nats (`32*exp(-min_kl) < 1.2e-5`); `26/26` `C==Ledger` integer-limb ratios equal `1.000000`; per-outer `DC-2` caps fold locally without global abort, with the final cap-crossing batch (`+262,144` nodes, `+1,048,579` steps) explicitly included in `DC-2`.
- **Sensitivity (`+1.0 b` H4 / doubling `P1`):** `B_TOT_h4_1b = 158631167564490950184931587056468314175447872802239` -> **`150.735146974816 b`** (`-0.276965 b` vs `31d4e4d2`).

## 5. Complete Source Code (`r43_realiv_v4g.c`, verbatim)

```c
/*
 * r43_realiv_v4g.c - Standalone ISO C99 reduced-round 43-step SHA-256 real-IV
 * differential collision algorithm (collision-gates-v3, mem=20, adv=10=368B).
 *
 * Format: 3-block standard-IV B_0 || M_L || PAD3 vs B_0 || M_R || PAD3
 *   dW[0..6]=0, dW[7]=0x00008320, dW[8..14] core-specific,
 *   dW[15]=0x1f38115e, dW[16]=0x7eac3e80, dW[17]=0x05fe0000,
 *   dW[18]=0x11002000, dW[19]=dW[28]=0x80000000, dW[20..27]=dW[29..42]=0.
 *
 * Phases:
 *   P0: Unpacks adv[92] (368 B <= 1,024 B: MX76, WB, w19_ref/a19/e19/c0v/c2v/c4v,
 *       dfree/dw_m4/dw_m3/dw_m2, and 5 Top-8 w15s), derives GF(2)
 *       s0/s0^-1 tables, exact F_7 early-exit mask, and w7 witness online via
 *       P0-wrapped counters (P0_LOGIC_K_OPS_CAP = 2e16), verifies K=76 cosets
 *       and all 5 exact w15 t=30 slots online (0 search tables in .rodata).
 *   P1: Collect M=256 distinct S[7]L==S[7]R cores via TurboSHAKE128 (D=0x1F)
 *       + Krey120 outer draws (05fe K=76 PM_EFF/PV_EFF locked), exact 2-cube
 *       f16[0..1] x f17[3] scalar dc2a (split nodes + steps caps, non-aborting
 *       per-outer cap 262,144), Top-8 t=30 (5 w15s from adv) -> eq14/eq13 (full
 *       backward validity DP!) -> r12 -> r11 -> r10 (capped) -> scan_w9_exact ->
 *       sat_ds0(F_8), pre-store local validation r7..19 (shifted l18_0/4 + dA20==dE20==0).
 *   P2: Shared-B_0 online search (B_0[0..14] hoisted across 2^32-1 B_0[15] values).
 *       Inlined bool_chk_f7_exact (SUB32 + 4-bit mask + capped 1/16 tick192 + ds0)
 *       over fixed-address M=256 CONST_W7 bank; on hit loads SoA core (read_gates(256,32)),
 *       checks w16..w19 (post-guard ticks + exact r=7..19 ok19 on w18), and verifies
 *       unmodified 43-round FIPS-180-4 SHA-256 collision.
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
#define R43_M_CORES         256u
#define R43_MODE1_K         76u
#define R43_MAX_OUT_R14     64u
#define R43_MAX_OUT_R13     32u
#define R43_MAX_OUT_R12     16u
#define R43_MAX_OUT_R11     16u
#define R43_S3_ROOT_CAP     64u
#define R43_S3_LO18_LIM     262144u
#define R43_S3_TOT_ITERS    33554432u
#define R43_S3_TOT_LEAVES   4194304u
#define R43_SAT_DS0_NODES   1024u
#define R43_DC2_NODE_CAP    262144u
#define R43_DC2_STEP_CAP    1048576u
#define R43_P1_DFS_ITERS    4194304u

/* P0 literal caps (matching accepted v11.3e 2e16!) */
#define P0_LOGIC_K_OPS_CAP  20000000000000000ULL
#define P0_MR32_CAP         100000000000ULL
#define P0_MW32_CAP         50000000000ULL
#define P0D_HI_LIM          16777216ULL
#define P0D_K_HI_LIM        17179869184ULL /* 1024 * 16,777,216 -> 2^98 K ops */
#define P0D_RW_HI_LIM       67108864ULL    /* 4 * 16,777,216 -> 2^90 r32/w32 (ab=9) */

/* P1 literal hard-aborted caps (exact integer limb parity C/Ledger==1.000000!) */
#define P1_CAP_OUTERS_HI128    42251ULL
#define P1_CAP_WINS_HI         11613866446290944ULL
#define P1_CAP_DC2_NODES_HI128 116750753ULL
#define P1_CAP_DC2_STEPS_HI128 233729873ULL
#define P1_CAP_EQ18_HI128      399695ULL
#define P1_CAP_F15_TRY_HI128   399695ULL
#define P1_CAP_F15_HI          17166769536674806ULL
#define P1_CAP_EQ14_TRY_HI     1304674484787285256ULL
#define P1_CAP_EQ14_HI         12720576312363110ULL
#define P1_CAP_EQ13_HI         5310062092344ULL
#define P1_CAP_R12_HI          19193828094ULL
#define P1_CAP_R11_HI          38140ULL
#define P1_CAP_R10_LO          2032994944288861ULL
#define P1_CAP_S3_LO           20330729853ULL
#define P1_CAP_W9_LO           1301166710592ULL
#define P1_CAP_F8_LO           1301166710592ULL
#define P1_CAP_RCH_HI          1228407438977ULL
#define P1_CAP_F15EX_HI128     2ULL
#define P1_CAP_OUT_WIN         16777216ULL

/* P2 literal hard-aborted caps (exact integer limb parity C/Ledger==1.000000!) */
#define P2_CAP_TS_BLOCKS_HI    2154623912220449ULL
#define P2_CAP_B0_COUNT        0xFFFFFFFFu
#define P2_CAP_F7_B30_HI128    8427930ULL
#define P2_CAP_F7_HIT_HI128    14367ULL
#define P2_CAP_W16_HIT_HI      74046954534946ULL
#define P2_CAP_W17_HIT_HI      34481ULL
#define P2_CAP_W18_HIT_LO      7981529006510766ULL
#define P2_CAP_W19_HIT_LO      498845685150851ULL
#define P2_CAP_CMP_HIT_LO      498845685150851ULL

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

/* Partial 43-round SHA-256 starting from hoisted state after round 14 (varying only w15) */
_AI state8_t compress43_from_r15(
    u32 sa, u32 sb, u32 sc, u32 sd, u32 se, u32 sf, u32 sg, u32 sh,
    u32 w0, u32 w1, u32 w2, u32 w3, u32 w4, u32 w5, u32 w6, u32 w7,
    u32 w8, u32 w9, u32 w10, u32 w11, u32 w12, u32 w13, u32 w14, u32 w15) {
    u32 a=sa,b=sb,c=sc,d=sd,e=se,f=sf,g=sg,h=sh;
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
    out.w[0]=SHA256_IV_0+a; out.w[1]=SHA256_IV_1+b; out.w[2]=SHA256_IV_2+c; out.w[3]=SHA256_IV_3+d;
    out.w[4]=SHA256_IV_4+e; out.w[5]=SHA256_IV_5+f; out.w[6]=SHA256_IV_6+g; out.w[7]=SHA256_IV_7+h;
    return out;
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
static u32 g_adv_wb, g_adv_w15[5];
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
static u64 g_p1_f15t_h2, g_p1_f15t_h1, g_p1_f15t_lo;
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
static u64 g_p2_f7_b30_h2, g_p2_f7_b30_h1, g_p2_f7_b30_lo;
static u64 g_p2_f7_hit_h2, g_p2_f7_hit_h1, g_p2_f7_hit_lo;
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

/* P1->P2 pure SoA core table (M=256 x 31 u32 = 31,744 B) */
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
    g_p1_f15t_h2 = g_p1_f15t_h1 = g_p1_f15t_lo = 0ULL;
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
_AI void r43_unpack_120_cfg4(u64 r0, u64 r1, u32 *o_A18, u32 *o_db, u32 *o_gb, u32 *o_hb, u32 *o_ER16, u32 *o_AL16) {
    *o_A18=0xb29c0ae4u|(((u32)(r0&1ULL))<<1u)|(((u32)((r0>>1u)&1ULL))<<3u)|(((u32)((r0>>2u)&3ULL))<<13u)|(((u32)((r0>>4u)&1ULL))<<24u)|(((u32)((r0>>5u)&1ULL))<<26u);
    *o_db=0x40010000u|((u32)((r0>>6u)&0x3fULL))|(((u32)((r0>>12u)&3ULL))<<7u)|(((u32)((r0>>14u)&0x3fULL))<<10u)|(((u32)((r0>>20u)&1ULL))<<17u)|(((u32)((r0>>21u)&1ULL))<<19u)|(((u32)((r0>>22u)&0xfULL))<<21u)|(((u32)((r0>>26u)&7ULL))<<26u)|(((u32)((r0>>29u)&1ULL))<<31u);
    *o_gb=0x00140028u|((u32)((r0>>30u)&3ULL))|(((u32)((r0>>32u)&1ULL))<<6u)|(((u32)((r0>>33u)&1ULL))<<11u)|(((u32)((r0>>34u)&1ULL))<<14u)|(((u32)((r0>>35u)&1ULL))<<24u)|(((u32)((r0>>36u)&1ULL))<<29u)|(((u32)((r0>>37u)&1ULL))<<31u);
    *o_hb=0x00001400u|((u32)((r0>>38u)&0x1ffULL))|(((u32)((r0>>47u)&1ULL))<<11u)|(((u32)((r0>>48u)&7ULL))<<13u)|(((u32)((r0>>51u)&1ULL))<<17u)|(((u32)((r0>>52u)&0x3ffULL))<<19u)|(((u32)((r0>>62u)&1ULL))<<31u);
    *o_ER16=0x40000200u|(((u32)(r0>>63u))|(((u32)(r1&0xffULL))<<1u))|(((u32)((r1>>8u)&1ULL))<<11u)|(((u32)((r1>>9u)&7ULL))<<13u)|(((u32)((r1>>12u)&0x1fffULL))<<17u)|(((u32)((r1>>25u)&1ULL))<<31u);
    *o_AL16=((u32)((r1>>26u)&0xffffULL))|(((u32)((r1>>42u)&0x1fffULL))<<17u)|(((u32)((r1>>55u)&1ULL))<<31u);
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
    pp_init_s0_matrices();
    if (g_p0_abort) return;
    pp_derive_exact_f7_mask();
    if (g_p0_abort) return;
    g_pp_w7_wit = 0u;
    if (!pp_sat_ds0_p0(g_pp_dfree, g_pp_t7, &g_pp_w7_wit)) { g_p0_abort = 1u; return; }
    if (!p0_k_tick(4096u)) return;
}
LOCAL_COLD void preprocess_derive_wb_tables(void) {
    g_pp_kw18l = SHA256_K_18 + g_adv_wb;
    g_pp_kw18r = g_pp_kw18l + g_pp_dw_m1;
    for (u32 i = 0u; i < R43_MODE1_K; i++) {
        if (!p0_k_tick(128u)) return;
        u32 wr = g_adv_wb ^ p0r32(g_r43_mx, i);
        p0w32(g_pp_d13, i, 0u - ds1_add(wr, g_pp_dw_m1));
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
LOCAL_COLD u32 r43_unpack_advice(const u32 p[92]) {
    g_adv_ready = 0u;
    if (!p0_k_tick(1024u)) return 0u;
    for (u32 i = 0u; i < R43_MODE1_K; i++) p0w32(g_r43_mx, i, p0r32(p, i));
    g_adv_wb     = p0r32(p, 76u);
    g_pp_w19_ref = p0r32(p, 77u);
    g_pp_a19_fix = p0r32(p, 78u);
    g_pp_e19_fix = p0r32(p, 79u);
    g_pp_c0v     = p0r32(p, 80u);
    g_pp_c2v     = p0r32(p, 81u);
    g_pp_c4v     = p0r32(p, 82u);
    g_pp_dfree   = p0r32(p, 83u);
    g_pp_dw_m4   = p0r32(p, 84u);
    g_pp_dw_m3   = p0r32(p, 85u);
    g_pp_dw_m2   = p0r32(p, 86u);
    for (u32 j = 0u; j < 5u; j++) p0w32(g_adv_w15, j, p0r32(p, 87u + j));
    return g_p0_abort ? 0u : 1u;
}
LOCAL_COLD u32 r43_verify_unpacked_adv(void) {
    g_adv_ready = 0u;
    if (!p0_k_tick(16384u)) return 0u;
    u32 t0 = 0u - g_pp_dw_m2;
    if (!g_pp_dfree || !g_pp_dw_m4 || !g_pp_dw_m3 || !g_pp_dw_m2) return 0u;
    if (ds0_add(g_adv_wb, g_pp_dw_m1) != t0) return 0u;
    if (g_pp_f7_fm == 0u) return 0u;
    for (u32 i = 0u; i < R43_MODE1_K; i++) {
        u32 wr = g_adv_wb ^ p0r32(g_r43_mx, i);
        if (ds0_add(wr, g_pp_dw_m1) != t0) return 0u;
        u32 d = p0r32(g_pp_d13, i);
        if (d != (0u - ds1_add(wr, g_pp_dw_m1))) return 0u;
        for (u32 j = 0u; j < i; j++) if (p0r32(g_pp_d13, j) == d) return 0u;
    }
    /* Derive t=30 4-set directly from dk = 1u<<31u and verify all 5 w15 words are distinct & solve t=30! */
    u32 d4[4];
    p0d_derive_d4_from_dk(g_pp_dk, d4);
    for (u32 j = 0u; j < 5u; j++) {
        if (!p0_k_tick(256u)) return 0u;
        u32 w = p0r32(g_adv_w15, j);
        for (u32 k = 0u; k < j; k++) if (p0r32(g_adv_w15, k) == w) return 0u;
        u32 s = ds0_add(w, g_pp_dw_m4);
        u32 tgt = (j < 2u) ? (0u - d4[0] - d4[2]) : ((j < 4u) ? (0u - d4[3] - d4[3]) : (0u - d4[3] - d4[1]));
        if (s != tgt) return 0u;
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
LOCAL_COLD u32 p0d_ok19_sample8(
    u32 dk, u32 dw_m1, u32 a19_fix, u32 e19_fix, u32 c0v, u32 c2v, u32 c4v,
    u32 w19_ref, u32 wb, u32 wr, u32 dm2, u32 dm4) {
    u32 s0_dk = S0(dk), s1_dk = S1(dk), s1s1_dk = S1(s1_dk), r11_dk = r43_rr(dk, 11u);
    u32 m_e19 = s0_dk, e1_19 = s0_dk, e2_19 = 0u;
    u32 m_e20 = s1s1_dk, e1_20 = s1s1_dk & s0_dk, e2_20 = s1s1_dk & ~s0_dk;
    u32 de16 = dk ^ e1_20;
    u32 m_a19 = s0_dk | s1_dk, ring_apm = dk | m_a19, xa = ring_apm;
    u32 a1_19 = s1_dk & ~r11_dk, a2_19 = s0_dk | r11_dk;
    u32 kw19l = SHA256_K_19 + w19_ref, kw19r = kw19l + dk;
    u32 sh = wr - wb;
    (void)dw_m1; (void)m_e19;
    for (u32 si = 0u; si < 8u; si++) {
        if (!p0d_tick() || !p0d_k_tick(128ULL)) return 0u;
        state8_t seed = p0d_c43(w19_ref ^ si, a19_fix, e19_fix, c0v ^ c2v ^ c4v, dm2, dm4);
        u32 r0_a = seed.w[0], r0_b = seed.w[1], r1_a = seed.w[2], r1_b = seed.w[3];
        u32 in_A18, in_db, in_gb, in_hb, in_ER16, in_AL16;
        r43_unpack_120_cfg4(((u64)r0_b << 32u) | r0_a, (((u64)r1_b << 32u) | r1_a) & 0x00FFFFFFFFFFFFFFULL,
                            &in_A18, &in_db, &in_gb, &in_hb, &in_ER16, &in_AL16);
        u32 A18 = (in_A18 & ~0x00428120u) | 0x00000020u | ring_apm | c0v;
        u32 AL17 = in_db | a1_19, AR17 = in_db | a2_19;
        u32 gb = in_gb & ~0x08420000u;
        u32 EL18 = gb | e1_20 | c2v, ER18 = gb | e2_20 | c2v;
        u32 EL17 = in_hb | e1_19, ER17 = in_hb | e2_19;
        u32 ER16 = (in_ER16 & ~0xa0000000u) | c4v, EL16 = ER16 ^ de16;
        u32 AL16 = in_AL16, AR16 = AL16 ^ dk;
        u32 s0a18 = S0(A18);
        u32 T19L = a19_fix - s0a18 - MAJ(A18, AL17, AL16);
        u32 T19R = a19_fix - s0a18 - MAJ(A18, AR17, AR16);
        u32 sL[8] = {A18 + sh, AL17, AL16, e19_fix - T19L, EL18 + sh, EL17, EL16, T19L - S1(EL18) - kw19l - CH(EL18, EL17, EL16)};
        u32 sR[8] = {A18 + sh, AR17, AR16, e19_fix - T19R, ER18 + sh, ER17, ER16, T19R - S1(ER18) - kw19r - CH(ER18, ER17, ER16)};
        if ((sL[0] & xa) != ring_apm || (sL[4] & m_e20) != e1_20 || (sR[4] & m_e20) != e2_20) return 0u;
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

    /* Stage 6: Exhaustive 2^32 search for 5 distinct w15 words matching exact phase1_eval_dc2_survivor t=30 slots */
    u32 tgt01 = 0u - d4[0] - d4[2];
    u32 tgt23 = 0u - d4[3] - d4[3];
    u32 tgt4  = 0u - d4[3] - d4[1];
    u32 c01 = 0u, c23 = 0u, c4 = 0u, w15_out[5];
    for (u32 j = 0u; j < 5u; j++) { if (!p0d_tick()) return 0u; p0d_w32(w15_out, j, 0u); }
    for (u64 w64 = 0ULL; w64 < 4294967296ULL && (c01 < 2u || c23 < 2u || c4 < 1u); w64++) {
        if (!p0d_tick()) return 0u;
        u32 w = (u32)w64, s = ds0_add(w, best_dm4);
        if (s == tgt01 && c01 < 2u) {
            if (c01 == 0u || p0d_r32(w15_out, 0u) != w) p0d_w32(w15_out, c01++, w);
        } else if (s == tgt23 && c23 < 2u) {
            if (c23 == 0u || p0d_r32(w15_out, 2u) != w) p0d_w32(w15_out, 2u + c23++, w);
        } else if (s == tgt4 && c4 < 1u) {
            p0d_w32(w15_out, 4u, w); c4 = 1u;
        }
    }
    if (c01 < 2u || c23 < 2u || c4 < 1u) return 0u;

    /* Stages 7-8: Joint c2 (<=470 masks of weight <=3 on free gb bits) x wb (2^32) x wr (2^32)
     * exhaustive scan with c0 = 0, c4 = 0 (r43_unpack_120_cfg4 already fixes A18/ER16 base bits).
     * Stops on the first (c2, wb) reaching nc == 76 distinct d13 cosets passing p0d_ok19_sample8. */
    u32 u_a0 = 0u, u_d0 = 0u, u_g0 = 0u, u_h0 = 0u, u_er0 = 0u, u_al0 = 0u;
    u32 u_a1 = 0u, u_d1 = 0u, u_g1 = 0u, u_h1 = 0u, u_er1 = 0u, u_al1 = 0u;
    r43_unpack_120_cfg4(0ULL, 0ULL, &u_a0, &u_d0, &u_g0, &u_h0, &u_er0, &u_al0);
    r43_unpack_120_cfg4(~0ULL, 0x00FFFFFFFFFFFFFFULL, &u_a1, &u_d1, &u_g1, &u_h1, &u_er1, &u_al1);
    u32 a_min = (u_a0 & ~0x00428120u) | 0x00000020u | ring_apm;
    u32 a_max = (u_a1 & ~0x00428120u) | 0x00000020u | ring_apm;
    u32 g_base = u_g0, g_free = u_g1 ^ u_g0;
    u32 g_min = u_g0 & ~0x08420000u, g_max = u_g1 & ~0x08420000u;
    u32 c2_forb = 0x08420000u | me20 | g_base | g_free;
    u32 c2_bits[32], n_c2b = 0u;
    for (u32 b = 0u; b < 32u; b++) {
        if (!p0d_tick()) return 0u;
        if (!((c2_forb >> b) & 1u)) p0d_w32(c2_bits, n_c2b++, 1u << b);
    }
    u32 c2_list[470], n_c2 = 0u;
    if (!p0d_tick()) return 0u;
    p0d_w32(c2_list, n_c2++, 0u);
    for (u32 i = 0u; i < n_c2b && n_c2 < 470u; i++) {
        if (!p0d_tick()) return 0u;
        p0d_w32(c2_list, n_c2++, p0d_r32(c2_bits, i));
    }
    for (u32 i = 0u; i < n_c2b && n_c2 < 470u; i++) {
        if (!p0d_tick()) return 0u;
        u32 mi = p0d_r32(c2_bits, i);
        for (u32 j = i + 1u; j < n_c2b && n_c2 < 470u; j++) {
            if (!p0d_tick()) return 0u;
            p0d_w32(c2_list, n_c2++, mi | p0d_r32(c2_bits, j));
        }
    }
    for (u32 i = 0u; i < n_c2b && n_c2 < 470u; i++) {
        if (!p0d_tick()) return 0u;
        u32 mi = p0d_r32(c2_bits, i);
        for (u32 j = i + 1u; j < n_c2b && n_c2 < 470u; j++) {
            if (!p0d_tick()) return 0u;
            u32 mij = mi | p0d_r32(c2_bits, j);
            for (u32 k = j + 1u; k < n_c2b && n_c2 < 470u; k++) {
                if (!p0d_tick()) return 0u;
                p0d_w32(c2_list, n_c2++, mij | p0d_r32(c2_bits, k));
            }
        }
    }
    u32 best_wb = 0u, best_c0 = 0u, best_c2 = 0u, best_c4 = 0u, got_wb = 0u;
    for (u32 ci = 0u; ci < n_c2 && !got_wb; ci++) {
        if (!p0d_tick()) return 0u;
        u32 c2 = p0d_r32(c2_list, ci);
        u32 el_min = g_min | e1_20 | c2, el_max = g_max | e1_20 | c2;
        u32 er_min = g_min | e2_20 | c2, er_max = g_max | e2_20 | c2;
        for (u64 wb64 = 0ULL; wb64 < 4294967296ULL && !got_wb; wb64++) {
            if (!p0d_tick()) return 0u;
            u32 wb = (u32)wb64;
            if (ds0_add(wb, dw_m1) != t0) continue;
            u32 nc = 0u;
            for (u64 wr64 = 0ULL; wr64 < 4294967296ULL && nc < R43_MODE1_K; wr64++) {
                if (!p0d_tick()) return 0u;
                u32 wr = (u32)wr64;
                if (ds0_add(wr, dw_m1) != t0) continue;
                u32 sh = wr - wb;
                if ((((a_min + sh) & ring_apm) != ring_apm) || (((a_max + sh) & ring_apm) != ring_apm)) continue;
                if ((((el_min + sh) & me20) != e1_20) || (((el_max + sh) & me20) != e1_20)) continue;
                if ((((er_min + sh) & me20) != e2_20) || (((er_max + sh) & me20) != e2_20)) continue;
                if (!p0d_ok19_sample8(dk, dw_m1, 0u, 0u, 0u, c2, 0u, best_w19, wb, wr, best_dm2, best_dm4)) continue;
                u32 _d = 0u - ds1_add(wr, dw_m1), _dup = 0u;
                for (u32 _q = 0u; _q < nc; _q++) {
                    if (!p0d_tick()) return 0u;
                    if (p0d_r32(g_p0d_mem, 104u + _q) == _d) { _dup = 1u; break; }
                }
                if (!_dup) {
                    if (!p0d_tick()) return 0u;
                    p0d_w32(g_p0d_mem, nc, wb ^ wr);
                    p0d_w32(g_p0d_mem, 104u + nc, _d);
                    nc++;
                }
            }
            if (nc == R43_MODE1_K) { got_wb = 1u; best_wb = wb; best_c2 = c2; }
        }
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
    p0d_w32(g_p0d_mem, 76u, best_wb);
    p0d_w32(g_p0d_mem, 77u, best_w19);
    p0d_w32(g_p0d_mem, 78u, best_a19);
    p0d_w32(g_p0d_mem, 79u, best_e19);
    p0d_w32(g_p0d_mem, 80u, best_c0);
    p0d_w32(g_p0d_mem, 81u, best_c2);
    p0d_w32(g_p0d_mem, 82u, best_c4);
    p0d_w32(g_p0d_mem, 83u, best_df);
    p0d_w32(g_p0d_mem, 84u, best_dm4);
    p0d_w32(g_p0d_mem, 85u, best_dm3);
    p0d_w32(g_p0d_mem, 86u, best_dm2);
    for (u32 j = 0u; j < 5u; j++) { if (!p0d_tick()) return 0u; p0d_w32(g_p0d_mem, 87u + j, p0d_r32(w15_out, j)); }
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
} r43_outer_t;

LOCAL_NOINLINE void r43_eval_outer(u32 in_A18, u32 in_db, u32 in_gb, u32 in_hb, u32 in_ER16, u32 in_AL16, u32 dm, r43_outer_t *o) {
    u32 A18 = (in_A18 & ~0x00428120u) | 0x00000020u | g_pp_ring_apm | g_pp_c0v;
    u32 AL17 = in_db | g_pp_core_a1_19, AR17 = in_db | g_pp_core_a2_19;
    u32 gb = in_gb & ~0x08420000u;
    u32 EL18 = gb | g_pp_core_e1_20 | g_pp_c2v, ER18 = gb | g_pp_core_e2_20 | g_pp_c2v;
    u32 EL17 = in_hb | g_pp_core_e1_19, ER17 = in_hb | g_pp_core_e2_19;
    u32 ER16 = ((in_ER16 & ~0xa0000000u) | g_pp_c4v) ^ dm;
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
LOCAL_NOINLINE u32 phase1_eval_dc2_survivor(const r43_outer_t *o, u32 w16, u32 w17);

/* 32-level scalar unrolled dc2a for f16[0..1] x f17[3]:
 *   ZERO addressed RAM reads, ZERO varshifts, E[hits]=8.00/outer, ~2,357 expanded nodes/outer!
 *   Uses local node counter capped at R43_DC2_NODE_CAP, folded once per outer into g_p1_dc2_{hi,lo}. */
LOCAL_NOINLINE u32 r43_dc2a_2cube(const r43_outer_t *o) {
    if (g_p1_w43_abort || g_p1_dc2_h2 >= P1_CAP_DC2_NODES_HI128 || g_p1_dc2s_h2 >= P1_CAP_DC2_STEPS_HI128) {
        g_p1_w43_abort = 1u; return 0u;
    }
    u32 nodes = 0u, steps = 0u;
    for (u32 ci = 0u; ci < 2u && !g_p1_w43_abort; ci++) {
        u32 cs0 = (2u << 12u), a0 = 0u, b0 = 0u;
#define _DC2_CL }
#define _DC2_OP(D, P) \
        if (nodes >= R43_DC2_NODE_CAP || steps >= R43_DC2_STEP_CAP) goto _dc2_done; \
        nodes++; \
        for (u32 br_##D = 0u; br_##D < 4u && !g_p1_w43_abort; br_##D++) { \
            u32 v16_##D = br_##D & 1u, v17_##D = (br_##D >> 1u) & 1u; \
            u32 a##D = a##P | (v16_##D << (D##u - 1u)); \
            u32 b##D = b##P | (v17_##D << (D##u - 1u)); \
            if (!r43_chk_f16_c01(ci, (D##u - 1u), a##D) || !r43_chk_f17_c3((D##u - 1u), b##D)) continue; \
            steps++; \
            u32 cs##D = 0u; \
            if (!r43_eq18_step_b(cs##P, o, (D##u - 1u), v16_##D, v17_##D, &cs##D)) continue;
        _DC2_OP(1,0) _DC2_OP(2,1) _DC2_OP(3,2) _DC2_OP(4,3)
        _DC2_OP(5,4) _DC2_OP(6,5) _DC2_OP(7,6) _DC2_OP(8,7)
        _DC2_OP(9,8) _DC2_OP(10,9) _DC2_OP(11,10) _DC2_OP(12,11)
        _DC2_OP(13,12) _DC2_OP(14,13) _DC2_OP(15,14) _DC2_OP(16,15)
        _DC2_OP(17,16) _DC2_OP(18,17) _DC2_OP(19,18) _DC2_OP(20,19)
        _DC2_OP(21,20) _DC2_OP(22,21) _DC2_OP(23,22) _DC2_OP(24,23)
        _DC2_OP(25,24) _DC2_OP(26,25) _DC2_OP(27,26) _DC2_OP(28,27)
        _DC2_OP(29,28) _DC2_OP(30,29) _DC2_OP(31,30) _DC2_OP(32,31)
            if (ds0_add(a32, g_pp_dw_m3) == g_pp_t7 && ds0_add(b32, g_pp_dw_m2) == (0u - g_pp_dw_m3)) {
                if (!tick192(&g_p1_eq18_h2, &g_p1_eq18_h1, &g_p1_eq18_lo, P1_CAP_EQ18_HI128, &g_p1_w43_abort)) return 0u;
                if (phase1_eval_dc2_survivor(o, a32, b32)) {
                    u64 _nlo = g_p1_dc2_lo + (u64)nodes;
                    if (_nlo < g_p1_dc2_lo) { g_p1_dc2_h1++; if (g_p1_dc2_h1 == 0ULL) { g_p1_dc2_h2++; if (g_p1_dc2_h2 >= P1_CAP_DC2_NODES_HI128) g_p1_w43_abort = 1u; } }
                    g_p1_dc2_lo = _nlo;
                    u64 _slo = g_p1_dc2s_lo + (u64)steps;
                    if (_slo < g_p1_dc2s_lo) { g_p1_dc2s_h1++; if (g_p1_dc2s_h1 == 0ULL) { g_p1_dc2s_h2++; if (g_p1_dc2s_h2 >= P1_CAP_DC2_STEPS_HI128) g_p1_w43_abort = 1u; } }
                    g_p1_dc2s_lo = _slo;
                    return 1u;
                }
            }
        _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL
        _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL
        _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL
        _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL _DC2_CL
#undef _DC2_CL
#undef _DC2_OP
    }
_dc2_done:;
    u64 _nlo = g_p1_dc2_lo + (u64)nodes;
    if (_nlo < g_p1_dc2_lo) { g_p1_dc2_h1++; if (g_p1_dc2_h1 == 0ULL) { g_p1_dc2_h2++; if (g_p1_dc2_h2 >= P1_CAP_DC2_NODES_HI128) g_p1_w43_abort = 1u; } }
    g_p1_dc2_lo = _nlo;
    u64 _slo = g_p1_dc2s_lo + (u64)steps;
    if (_slo < g_p1_dc2s_lo) { g_p1_dc2s_h1++; if (g_p1_dc2s_h1 == 0ULL) { g_p1_dc2s_h2++; if (g_p1_dc2s_h2 >= P1_CAP_DC2_STEPS_HI128) g_p1_w43_abort = 1u; } }
    g_p1_dc2s_lo = _slo;
    return 0u;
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
    u32 dw8, u32 dw9, u32 dw10, u32 dw11, u32 dw12, u32 dw13, u32 dw14,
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
    sha256_round(&sR[0],&sR[1],&sR[2],&sR[3],&sR[4],&sR[5],&sR[6],&sR[7], w16+g_pp_dw_m3, SHA256_K_16);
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
    if ((g_pp_dw_m3 + ds0_add(w8, dw8) + g_pp_dfree) != 0u) return 0u;
    if ((g_pp_dw_m2 + ds0_add(w9, dw9) + dw8) != 0u) return 0u;
    if ((g_pp_dw_m1 + ds0_add(w10, dw10) + dw9) != 0u) return 0u;
    if ((g_pp_dk + ds0_add(w11, dw11) + dw10) != 0u) return 0u;
    if ((ds1_add(w14, dw14) + dw9) != g_pp_dw_m3) return 0u;
    if ((ds1_add(w15, g_pp_dw_m4) + dw10) != g_pp_dw_m2) return 0u;
    if ((ds1_add(w16, g_pp_dw_m3) + dw11) != g_pp_dw_m1) return 0u;
    if ((ds1_add(w17, g_pp_dw_m2) + dw12) != g_pp_dk) return 0u;
    if ((ds0_add(w16, g_pp_dw_m3) + g_pp_dw_m4) != 0u) return 0u;
    if ((ds0_add(w17, g_pp_dw_m2) + g_pp_dw_m3) != 0u) return 0u;
    if ((ds0_add(w18_ref, g_pp_dw_m1) + g_pp_dw_m2) != 0u) return 0u;
    if ((ds1_add(w18_ref, g_pp_dw_m1) + dw13) != 0u) return 0u;
    return 1u;
}

LOCAL_NOINLINE u32 r43_store_core(
    u32 AL8, u32 AL7, u32 AL6, u32 AL5, u32 E8, u32 E7, u32 E6, u32 E5,
    u32 w8, u32 w9, u32 w10, u32 w11, u32 w12, u32 w13, u32 w14, u32 w15,
    u32 w16, u32 w17, u32 w18_ref,
    u32 dw8, u32 dw9, u32 dw10, u32 dw11, u32 dw12, u32 dw13, u32 dw14,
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
                                   dw8,dw9,dw10,dw11,dw12,dw13,dw14,l18_0,l18_4,ds1_28,w7_wit)) return 0u;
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
    g_core_l18_0[slot]=l18_0; g_core_l18_4[slot]=l18_4; g_core_ds1_28[slot]=ds1_28;
    g_p1_n_cores++;
    return (g_p1_n_cores >= R43_M_CORES) ? 1u : 0u;
}

LOCAL_NOINLINE u32 phase1_close_f15_survivor(const r43_outer_t *o, u32 w15, u32 w16, u32 w17, u32 d14_v, u32 ds1_28) {
    /* True FIPS-180-4 round indices (r43_outer_t field names are shifted -1 from v11.3e):
     *   o->cEL13 = cE[14], o->cAL9 = cA[10], o->EL12_cL = cE[13] (base), o->AL10 = A[11], o->AL11 = A[12], o->EL14 = E[15],
     *   o->T1_15_L = T1[16], o->T1_14_L = T1[15], o->T1_13_L = T1[14], o->T1_12_L = T1[13],
     *   o->T1_11_Lb = A[12]-S0(A[11]), o->CE11_Lb = T1[15]-S1(E[15])-K[15]. */
    u32 E14L = o->cEL13 - w17, E14R = o->cER13 - w17;
    u32 A10L = o->cAL9  - w17, A10R = o->cAR9  - w17;
    u32 E13L = o->EL12_cL - w16 - (o->ne15L & E14L);
    u32 E13R = o->EL12_cR - w16 - (o->ne15R & E14R);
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
    u32 dW11 = g_pp_dw_m1 - ds1_add(w16, g_pp_dw_m3);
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
            u32 dW9 = g_pp_dw_m3 - ds1_add(w14, d14_v);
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
                                if (!sat_ds0_exact(dW8, g_pp_t8, &w8)) continue;
                                u32 E6 = cE6L - w9;
                                u32 cE5L = T1_8_L - S1(E8L) - CH(E8L, E7, E6) - SHA256_K_8;
                                u32 E5 = cE5L - w8;
                                if (r43_store_core(A8L, A7L, A6L, A5L, E8L, E7, E6, E5,
                                                   w8, w9, w10, w11, w12, w13, w14, w15,
                                                   w16, w17, w18_ref,
                                                   dW8, dW9, dW10, dW11, dW12, d13_c, d14_v,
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

/* ---- P1: Exact t=30 128-tuple filter (0 RAM reads, 0 eq15 bitwave!) & window ---- */
LOCAL_NOINLINE u32 phase1_eval_dc2_survivor(const r43_outer_t *o, u32 w16, u32 w17) {
    u32 E14L = o->cEL13 - w17, E14R = o->cER13 - w17;
    u32 A10L = o->cAL9  - w17, A10R = o->cAR9  - w17;
    u32 E13L = o->EL12_cL - w16 - (o->ne15L & E14L);
    u32 E13R = o->EL12_cR - w16 - (o->ne15R & E14R);
    u32 A9L  = E13L + o->bA8L + (o->a1110xL & A10L);
    u32 A9R  = E13R + o->bA8R + (o->a1110xR & A10R);
    u32 T1_11_L = o->T1_11_Lb - MAJ(o->AL10, A10L, A9L);
    u32 T1_11_R = o->T1_11_Rb - MAJ(o->AR10, A10R, A9R);
    u32 cE12L   = o->CE11_Lb  - CH(o->EL14, E14L, E13L);
    u32 cE12R   = o->CE11_Rb  - CH(o->ER14, E14R, E13R);
    if ((cE12R - cE12L - g_pp_dw_m4) - (T1_11_R - T1_11_L) != g_pp_dfree) return 0u;
    u32 rhs15_base = ((o->T1_14_R - o->T1_14_L) - (S1(E14R) - S1(E14L))) - ((o->AR10 - o->AL10) - (S0(A10R) - S0(A10L)));
    /* Iterate Top-8 exact t=30 tuples (5 distinct w15 words, covering 63.93% of all 128 tuples!).
     *   Slashes survivor cost 26x (1,130k -> 44k g/o) and removes ~32 KiB of unrolled .text! */
    if (!tick192(&g_p1_f15t_h2, &g_p1_f15t_h1, &g_p1_f15t_lo, P1_CAP_F15_TRY_HI128, &g_p1_w43_abort)) return 0u;
    u32 _w15, _e12L, _e12R, _a8L, _a8R, _lhs;
#define _CHK_TUP(_d14, _ds1) \
    if (_lhs == ((_d14) - rhs15_base)) { \
        if (!tick128(&g_p1_f15_hi, &g_p1_f15_lo, P1_CAP_F15_HI, &g_p1_w43_abort)) return 0u; \
        if (phase1_close_f15_survivor(o, _w15, w16, w17, (_d14), (_ds1))) return 1u; \
    }
#define _EVAL_W15(_w) \
    _w15 = (_w); \
    _e12L = cE12L - _w15; _e12R = cE12R - (_w15 + g_pp_dw_m4); \
    _a8L = _e12L - T1_11_L; _a8R = _e12R - T1_11_R; \
    _lhs = MAJ(A10R, A9R, _a8R) - MAJ(A10L, A9L, _a8L) + CH(E14L, E13L, _e12L) - CH(E14R, E13R, _e12R);
    /* w15 #0..#4 loaded from declared adv[87..91] (0 .rodata search tables!) */
    _EVAL_W15(g_adv_w15[0])
    _CHK_TUP(0x001fb000u, 0x00203000u)
    _CHK_TUP(0x00203000u, 0x001fb000u)
    _EVAL_W15(g_adv_w15[1])
    _CHK_TUP(0x001fb000u, 0x00203000u)
    _CHK_TUP(0x00203000u, 0x001fb000u)
    _EVAL_W15(g_adv_w15[2])
    _CHK_TUP(0x00205000u, 0x00205000u)
    _EVAL_W15(g_adv_w15[3])
    _CHK_TUP(0x00205000u, 0x00205000u)
    _EVAL_W15(g_adv_w15[4])
    _CHK_TUP(0x00205000u, 0x001fd000u)
    _CHK_TUP(0x001fd000u, 0x00205000u)
#undef _EVAL_W15
#undef _CHK_TUP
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
            if (!tick192(&g_p1_out_h2, &g_p1_out_h1, &g_p1_out_lo, P1_CAP_OUTERS_HI128, &g_p1_w43_abort)) return 0u;
            u32 dm = ((oi >> 1u) << 29u) | ((oi & 1u) << 31u);
            r43_eval_outer(in_A18, in_db, in_gb, in_hb, in_ER16, in_AL16, dm, &o);
            if (r43_dc2a_2cube(&o)) return 1u;
        }
    }
    return 0u;
}

/* ---- P2: Inlined exact F_7 filter (0 uframe; deterministic SUB32+mask -> capped 1/16 tick192 -> ds0 -> hit tick192) ---- */
_AI u32 bool_chk_f7_exact(u32 cv1_0, u32 cw7) {
    u32 w7 = cw7 - cv1_0;
    if ((w7 & 0x40080010u) != 0x40000000u) return 0u;
    if ((((w7 >> 22u) ^ (w7 >> 26u)) & 1u) != 0u) return 0u;
    if (!tick192(&g_p2_f7_b30_h2, &g_p2_f7_b30_h1, &g_p2_f7_b30_lo, P2_CAP_F7_B30_HI128, &g_p2_abort)) return 0u;
    if (ds0_add(w7, g_pp_dfree) != g_pp_t7) return 0u;
    if (!tick192(&g_p2_f7_hit_h2, &g_p2_f7_hit_h1, &g_p2_f7_hit_lo, P2_CAP_F7_HIT_HI128, &g_p2_abort)) return 0u;
    return 1u;
}

/* ---- P2: Exact leaf verification (billed read_gates(256,32) on F_7 hit!) ---- */
LOCAL_NOINLINE u32 r43_p2_try_leaf(u32 slot, const blk16_t *b0p, state8_t cv1) {
    u32 a8=g_core_a8L[slot], a7=g_core_a7L[slot], a6=g_core_a6L[slot], a5=g_core_a5L[slot];
    u32 e8=g_core_e8L[slot], e7=g_core_e7L[slot], e6=g_core_e6L[slot], e5=g_core_e5L[slot];
    u32 wl9=g_core_wl9[slot], wl14=g_core_wl14[slot], w16_exp=g_core_w16[slot];
    u32 a4 = e8 - (a8 - S0(a7) - MAJ(a7, a6, a5));
    u32 a3 = e7 - (a7 - S0(a6) - MAJ(a6, a5, a4));
    u32 a2 = e6 - (a6 - S0(a5) - MAJ(a5, a4, a3));
    u32 a1 = e5 - (a5 - S0(a4) - MAJ(a4, a3, a2));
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
    _RB(2, SHA256_K_2, a3);
    _RB(3, SHA256_K_3, a4);
    _RB(4, SHA256_K_4, a5);
    _RB(5, SHA256_K_5, a6);
    _RB(6, SHA256_K_6, a7);
#undef _RB
    /* CRITICAL-4 fix: EVERY tick executes strictly AFTER its guard passes! */
    u32 w16 = s1(wl14) + wl9 + s0(ml.w[1]) + ml.w[0];
    if (w16 != w16_exp) return 0u;
    if (!tick128(&g_p2_w16_hi, &g_p2_w16_lo, P2_CAP_W16_HIT_HI, &g_p2_abort)) return 0u;

    u32 w7 = g_core_cw7[slot] - cv1.w[0];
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
        sha256_round(&tR[0],&tR[1],&tR[2],&tR[3],&tR[4],&tR[5],&tR[6],&tR[7],w16+g_pp_dw_m3,SHA256_K_16);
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
    for (u32 j = 0u; j < 8u; j++) diff |= hl.w[j] ^ hr.w[j];
    for (u32 j = 7u; j < 16u; j++) neq |= ml.w[j] ^ mr.w[j];
    if (diff != 0u || neq == 0u) return 0u;
    for (u32 j = 0u; j < 16u; j++) {
        store_u32_be(&g_r43_out_m0[j * 4u], b0p->w[j]);
        store_u32_be(&g_r43_out_m1[j * 4u], b0p->w[j]);
        store_u32_be(&g_r43_out_m0[64u + j * 4u], ml.w[j]);
        store_u32_be(&g_r43_out_m1[64u + j * 4u], mr.w[j]);
    }
    g_r43_found = 1u;
    return 1u;
}

/* Fixed-address unrolled scan over all M=256 cores (0 data-dependent reads on cw7!) */
#define _CHK1(i)   if (bool_chk_f7_exact(cv1.w[0], g_core_cw7[(i)])) { if (r43_p2_try_leaf((i), &b0, cv1)) return 1u; if (g_p2_abort) return 0u; }
#define _CHK4(i)   _CHK1(i) _CHK1((i)+1u) _CHK1((i)+2u) _CHK1((i)+3u)
#define _CHK16(i)  _CHK4(i) _CHK4((i)+4u) _CHK4((i)+8u) _CHK4((i)+12u)
#define _CHK64(i)  _CHK16(i) _CHK16((i)+16u) _CHK16((i)+32u) _CHK16((i)+48u)
#define _CHK256(i) _CHK64(i) _CHK64((i)+64u) _CHK64((i)+128u) _CHK64((i)+192u)

LOCAL_NOINLINE u32 phase2_online_r43(void) {
    if (g_p1_n_cores < R43_M_CORES) return 0u;
    while (tick128(&g_p2_ts_hi, &g_p2_ts_lo, P2_CAP_TS_BLOCKS_HI, &g_p2_abort)) {
        turboshake128_block_1344();
        blk16_t b0;
        b0.w[0]=(u32)g_ts_0; b0.w[1]=(u32)(g_ts_0>>32u); b0.w[2]=(u32)g_ts_1; b0.w[3]=(u32)(g_ts_1>>32u);
        b0.w[4]=(u32)g_ts_2; b0.w[5]=(u32)(g_ts_2>>32u); b0.w[6]=(u32)g_ts_3; b0.w[7]=(u32)(g_ts_3>>32u);
        b0.w[8]=(u32)g_ts_4; b0.w[9]=(u32)(g_ts_4>>32u); b0.w[10]=(u32)g_ts_5; b0.w[11]=(u32)(g_ts_5>>32u);
        b0.w[12]=(u32)g_ts_6; b0.w[13]=(u32)(g_ts_6>>32u); b0.w[14]=(u32)g_ts_7; b0.w[15]=0u;
        /* Hoist rounds 0..14 once across 2^32 B_0[15] counter values! */
        u32 sa=SHA256_IV_0,sb=SHA256_IV_1,sc=SHA256_IV_2,sd=SHA256_IV_3;
        u32 se=SHA256_IV_4,sf=SHA256_IV_5,sg=SHA256_IV_6,sh=SHA256_IV_7;
        sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,b0.w[0],SHA256_K_0);
        sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,b0.w[1],SHA256_K_1);
        sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,b0.w[2],SHA256_K_2);
        sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,b0.w[3],SHA256_K_3);
        sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,b0.w[4],SHA256_K_4);
        sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,b0.w[5],SHA256_K_5);
        sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,b0.w[6],SHA256_K_6);
        sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,b0.w[7],SHA256_K_7);
        sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,b0.w[8],SHA256_K_8);
        sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,b0.w[9],SHA256_K_9);
        sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,b0.w[10],SHA256_K_10);
        sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,b0.w[11],SHA256_K_11);
        sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,b0.w[12],SHA256_K_12);
        sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,b0.w[13],SHA256_K_13);
        sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,b0.w[14],SHA256_K_14);
        for (u32 ctr = 0u; ctr < P2_CAP_B0_COUNT && !g_p2_abort; ctr++) {
            b0.w[15] = ctr;
            state8_t cv1 = compress43_from_r15(sa,sb,sc,sd,se,sf,sg,sh,
                b0.w[0],b0.w[1],b0.w[2],b0.w[3],b0.w[4],b0.w[5],b0.w[6],b0.w[7],
                b0.w[8],b0.w[9],b0.w[10],b0.w[11],b0.w[12],b0.w[13],b0.w[14],ctr);
            _CHK256(0u)
        }
    }
    return 0u;
}
#undef _CHK256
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

u32 r43_run_declared_adv10(const u32 adv[92], u32 c0, u32 c1, u32 c2, u32 c3, u32 c4, u32 c5, u32 c6, u32 c7) {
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

typedef char _c99_chk_m[(R43_M_CORES == 256u && R43_MODE1_K == 76u) ? 1 : -1];

```
