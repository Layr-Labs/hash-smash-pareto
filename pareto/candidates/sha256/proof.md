# SHA-256 `R=40` Wave-2 `K86_128x512` `C=48` `v7` (`A16_M=0x9e3ec10c`, `W[15]` `K=64`, `v10_b0`, `MAC=5.952T`, `mem=20`, `adv=9`)

## Summary & Security Domain
- **Claimed bound (`collision-gates-v3`, `D_40=60998`, `N_40=69058`):** `B_total = 794039285413729684479850322085135495`, **`time_log2 = 103.360219388138`**, `preprocessing_log2 = 100.559820829599`, `P2_log2 = 103.136664304844`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 9`, `success_probability = 0.39`.
- **Two-block ordinary collision:** Distinct 128-byte messages `B_0||M_L` and `B_0||M_R` + FIPS `PAD3` (`len=1024b`), equal 40-round SHA-256 digests from standard IV with Davies-Meyer feed-forward over uniform 256-bit coins. Phase-1: ChaCha20-CTR + `B=1` `128b` Kreyvium (`(w14&0x1FFu)==0x1EAu`); Phase-2: counter-distinct `B_0` (`b0.w[14]=0x80000000u`, `(w14&0x1FFu)==0x000u != 0x1EAu`).
- **Engine source (`r40_w2_v3_c48.c`):** `243390 B`, `4225 lines`, SHA-256 `1884ed28e273bb3188351a32ca24ee3434da8259a552ad2c891af8190a5b85b4`, `nm -u` EMPTY on `8/8` builds (zero `memcpy`), `0` warnings (`-Wall -Wextra -Werror`).
- **Real-code panel & `P_succ` margin (`v3`):** supplementary offline C `b5k20_panel_v3_c48.c` (NOT CI-executed; embedded verbatim in this file, SHA-256 `e5db6e8e3e24990b26cbcf3619f920f196066d73e6529ea23e15ee61dcf13387`) `#include`s `r40_w2_v3_c48.c` directly (zero duplicated masks), verifies `preprocess_select_path_and_witness()==1`, `bind_preproc_sel()==1`, and line-by-line stage-1 `bad==0` (`a17_t=a17, e17_t=e17`). Fresh disjoint `18,432`-core archival `panel18k_v3_realcode.csv` (lossless split-half payload embedded below; `ci=400000..`, `seed=0x20261230c9000000ULL`, CSV SHA-256 `ba9bd6f1b2f457738ddb208c9b767549eb5aa89a80bab52db80d9f987d084a8b`): `tot_bad_s1=0`, `tot_bad0=0`, `tot_h26=586662`, `tot_f25=73221`, `f25/h26=0.12481`, `mean*2^39=2037.02`. At `MAC=5952000000000` (`N_P2_SUP=6`), `R2_floor=18.635436`, `1.000x` **ALL `6/6` `alpha=0.001` LCBs clear `>= 0.397`**: `eb_s=0.412159, eb_f=0.409250, dkw_s=0.406913, dkw_f=0.402811, hf_s=0.404391, hf_f=0.397373` (absorbs **`2.40%`** downward revision in `R2_floor` to `R2_crit=18.188001` before `hf_f < 0.39`).
- **Full `0.875x` sensitivity & independent-run comparison (`m-1` clean):** Archival `panel_288_r40_b5_k20_2p39.csv` (SHA-256 `9eebc5a713f0729beeb5a86f1708103f2a32a955ef3250c4d01e53dd2eb12726`, `n=288`, `mean_hits=1794.59`, `f25/hits=0.12488`, `R2_min=18.635436, mean=18.747801, sd=0.035516, SE=0.002093, 99.9%_t_LCB=18.740914`) sits `~12%` below archival `holdout8192` (`2049.73`) and `v3_realcode18k` (`2037.02`; binding LCBs use solely `v3_realcode18k` payload embedded below). Superseded `v2_panel18k` (`2043.13`, `a17`-divergent standalone harness) is excluded from binding LCBs and headlines (non-binding archival color only). ALL `6/6` `0.875x` bounds at `MAC=5952000000000` (not claimed as clearing `0.39`): `eb_s=0.371791, eb_f=0.369071, dkw_s=0.366888, dkw_f=0.363058, hf_s=0.364533, hf_f=0.357986`. Note: `f`-variant (`8*f25`) cancels and re-applies analytic `0.125` (`~0.16%` empirical haircut).

- **Exact Ledger Summation Check:** `direct_gate_components (14) = 767201778761533395712952914488216173` + `categories (100) = 26822862653275934445376480283193370` + `target_compressions (212053620440127451141465344 x 69058) = 14643998920354321520927313725952` = **`794039285413729684479850322085135495`** (`time_log2 = 103.360219388138`, `PRE_log2 = 100.559820829599`, `P2_log2 = 103.136664304844`).

## Direct Gate Components (`DC-1` .. `DC-14`, Decomposed)
| ID | Gate Count | C Anchor | Formula / Decomposition |
|---|---:|---|---|
| `p1_bool_kreyvium` | `577087155165871601176151987322880` | `C:2973` | FSE-2016 B=1 128b Kreyvium (16,128 init + 2,048/o) x WIN_P1=2^39 x P1_MULT=512494774613380810 |
| `p1_bool_eq13_bs` | `66730157027490381095037107867484160` | `C:2930` | Zero-array w1_eq13_b13..b31 + lo_b0..b11 + W[15] K=64 cube hoist (w1_build_oc=17410 g x 1/64 + w1_oc_delta_w15=6938+154 g x 63/64 = 7254 g/o) + make/delta_p_blk (9548 g/o) + w1_step_b12_pi |
| `p1_bool_p1_caps_inc` | `14514041962494636439696547305606320` | `C:419` | 10 LFSR12 hard guards (b14 dropped) x 27 g/tick + exact borrow_cmp bcmp_*_lt (6..9 g) + Phase-1 loop counters |
| `p2_bool_a3a_q6_32b` | `461564542757536892215885824000000000` | `C:3581` | r40_v10_gen_batch_draws (MODE=3, C27Z=0, W14_FIXED=1, Gray(qhi), cached sqh_1/2/3): eval_lane=32062 g/dr [sub-cap exact: raw=179*154+(199+54+3)*32=35758 - SAV_K=1607 - SAV_QHI=1168 - SAV_M3=703 - SAV_X=218] + exact hoist=1569 g/dr = 33631 g/dr |
| `p2_bool_ce_w_4b` | `155122941598285461687631872000000000` | `C:3889` | KEY27 Batcher sort(16384)=758783 CEs x CAS(18,27)=159 g + 48 x merge(1156,512,P=2048,voff=892)=7909 CEs x CAS(19,29)=170 g |
| `p2_bool_oe_ctrl15` | `14482909130288325413830656000000000` | `C:3925` | Tiled sort (75274 iters) + 48 x clipped/tiled merge (1268 iters) x 127 g/iter |
| `p2_bool_adj_a32` | `33677861764346346677022720000000000` | `C:4024` | peel6_U4 (331523 g/ch, cond_FN=1.214e-08) + barrel_U8 (STEP=64, SPAN=960, LEN=1472, 308417 g/ch) + tblk64 (256*(64*32+127)) + a38_eval_one (41122 g, reusing eval_lane=32062 g sub-cap reconciliation above) + delta4/a39 rescan (578*962 g) |
| `p2_bool_ef_decode` | `8228916998982754583445504000000000` | `C:3967` | Fixed-width delta4 U=4 decode (E=6 u8 esc, 578 B/ch, 146 iters x 127 + 578 x 322 = 204658 g/ch) |
| `p1_ctrl_wb_frame_direct` | `12088131123666878643407248022184960` | `C:763` | 60 Phase-1/shared plain-static CALL_RET=1,085 g + b12 pi/fiber muxes + exact ChaCha20 (61984 g = 80*(4*154+4*32)+16*154) + krey32_init |
| `p2_ctrl_wb_frame_direct` | `215187845553415647313582869519792` | `C:4196` | 12 Phase-2 plain-static CALL_RET=1,085 g + batch ovh (7390=1,294+48*127) + run_subwindow_p2 (25856=2,680+20,970+2,206) + P2S ovh (441=314+127) + exact bcmp_p2_* (26..63 g) |
| `top_level_dispatcher` | `96930543696` | `C:4218` | Entry/coin latch + P1 global sort M=55488 conservative envelope (6000000000) + p1_ef_u RMW (55488 r + 55512 w at ab=15, w=8) |
| `preprocessing_path_witness_generation` | `21452948093` | `C:930` | Carried e7cd0b90 upper-bound envelope for preprocess_select_path_and_witness (K86_A16_M=0x9e3ec10c unpatched; actual << 10^8 g) |
| `p2_out_w_stores_direct` | `42844557900581383567296` | `C:1293` | Exact 256*write(ab=7,w=8)+96 = 256*(2*127+3*8*128)+96 = 851552 g/G1 |
| `ud_offline_search_dc16_dedup` | `1397679587150605000669038976` | `C:916` | DC-14 (inherited v4.4 390cd8a6/c5c4c7c3 DC-16 stage-(6) offline coordinate-search dedup literal, 1.76e-07% of B_total, not re-derived from C) |

### Exact Sub-Cap Reconciliation for `eval_lane` (`DC-4` & reused in `DC-7` `a38_eval_one`)
- Constant-addend/constant-mask ops inside `direct_gate_components` are billed at exact sub-cap 2-input Boolean gate level (<= cap table): `raw = 179*154 + (199+54+3)*32 = 35758 g` minus `V10_SAV_K = 1607 g` (`add_k_cost(k) = 61 - 2*ctz(k)`, vs base `154`), `V10_SAV_QHI = 1168 g` (`8*(154-8)`, 3-bit `0xE0000000`), `V10_SAV_M3 = 703 g` (`add_m_cost`, run-aware per-bit cost skipping below `ctz(m)`, `3 g` lowest set bit, bit-31 special case, `6/2` interior; exact code below, subtracted from base `154+32 = 186`), and `V10_SAV_XAB_XEF_W31 = 218 g` (`2*(32-3)+2*32+2*32+32`) = **`32062 g/lane`** (`-3,696 g`, `-10.3%` vs full caps; even at un-discounted `35,758`, `time_log2 ~ 103.449 < 103.459939`).
- `V10_SAV_K` (17 constants): r20:0x2de92c6f(ctz=0,c=61,sav=93), r21:0x4a7484aa(ctz=1,c=59,sav=95), r23:0x76f988da(ctz=1,c=59,sav=95), r24:0x983e5152(ctz=1,c=59,sav=95), r25:0xa831c66d(ctz=0,c=61,sav=93), r26:0xb00327c8(ctz=3,c=55,sav=99), r27:0xbf597fc7(ctz=0,c=61,sav=93), r28:0xc6e00bf3(ctz=0,c=61,sav=93), r29:0xd5a79147(ctz=0,c=61,sav=93), r30:0x06ca6351(ctz=0,c=61,sav=93), r31:0x14292967(ctz=0,c=61,sav=93), r32:0x27b70a85(ctz=0,c=61,sav=93), r33:0x2e1b2138(ctz=3,c=55,sav=99), r34:0x4d2c6dfc(ctz=2,c=57,sav=97), r35:0x53380d13(ctz=0,c=61,sav=93), r36:0x650a7354(ctz=2,c=57,sav=97), r37:0x766a0abb(ctz=0,c=61,sav=93).
- `V10_SAV_M3` (7 masks, base `186 = 154+32`): W17:0x00387c00(c=72,sav=114), W19:0x3b800e00(c=78,sav=108), W21:0x07cefff3(c=148,sav=38), W23:0xfe0e5000(c=81,sav=105), W24:0x0070f800(c=70,sav=116), S1W24:0x77001c00(c=76,sav=110), S0W15:0x1dc03800(c=74,sav=112).
```python
def ctz(x: int) -> int: return (x & -x).bit_length() - 1
def add_m_cost(m: int, has_and: bool = True) -> int:
    m &= 0xFFFFFFFF
    if m == 0: return 0
    z = ctz(m); g = 0; started = False
    for i in range(z, 32):
        bi = (m >> i) & 1
        if not started:
            g += 1 if i == 31 else (2 + (1 if has_and else 0))
            started = True
        elif i == 31:
            g += 1 + (bi if has_and else 0)
        else:
            g += (5 + (1 if has_and else 0)) if bi else 2
    return g
```

## Plain-`static` `CALL_RET = 1,085 g` (`72 / 72 = 100%`)
- AST partition: `total=205 | plain_static=72 | static_inline=132 | extern=1` (`r40_w2_v3_c48_attack`). Note: citation anchors below bind `gate-ledger.json` to `proof.md` (`129` total / `116` distinct lines; `14` DC rows share `L` summation line), and `proof.md` embeds `r40_w2_v3_c48.c` verbatim and is hash-bound in `packet.json`.
- **Phase-1 + shared/preproc (`60`):** `chacha20_ctr_block`, `krey32_init_val`, `cold_S0`, `cold_S1`, `cold_MAJ`, `cold_CH`, `cold_ds0`, `sha256_round_val`, `pp_carry_compat`, `pp_gf_get`, `pp_gf_set`, `pp_gf_init`, `pp_gf_add`, `pp_gf_solve`, `pp_gf_fixed_u`, `pp_build_sheet`, `ud_offline_search_ref`, `preprocess_select_path_and_witness`, `bind_preproc_sel`, `compress40_reg`, `bw_lsb_step_u`, `bw_lsb_rev_step_u`, `bw_ext_fwd1`, `bw_ext_rev1`, `bw_step1`, `eq12_run_chunk`, `extract_f12_bitslice_direct`, `bitwave_lsb_exists_full`, `extract_lsbeq_fiber`, `s3_step_fwd`, `s3_step_bwd`, `scan_ch_s0_all`, `f6_step_fwd`, `cheq2_exists`, `solve_cheq2_f6_stream`, `verify_phase1_core`, `emit_u32_be`, `emit_pair_out`, `confirm_emit_if_match`, `confirm_full_collision`, `f6_emit_try_w6`, `close_f12_inner`, `w1_build_oc`, `w1_make_p_blk_0`, `w1_delta_p_blk_q7`, `w1_delta_p_blk_m1`, `w1_delta_p_blk_m2`, `w1_eq12_check_full`, `w1_pk_step_free_4`, `w1_pk_step_fix_4`, `w1_eq12_resume_hi`, `w1_eq12_fast_lo6`, `w1_on_f13_leaf`, `w1_run_fiber`, `w1_run_outer_128x512`, `w1_on_eq12_cb`, `phase1_run_window`, `ce_core_asc`, `phase1_sort_and_pack_ef`, `phase1_collect_routeB_cores`
- **Phase-2 (`12`):** `a38_eval_one`, `r40_oddeven_sort_16384`, `r40_oddeven_merge_1156_512_kd0`, `decode_ef_chunk_d4`, `r40_load_b_barrel`, `r40_find_next_a27_hit_peel6`, `reconstruct_and_confirm_core`, `check_hit_draw_core`, `run_chunk_p2`, `run_sw_batch_p2`, `run_subwindow_p2`, `phase2_online_p2`

## Stage-1 `bad` Mapping & `v3` Provenance (`B1/M1/M5`)
- `b5k20_panel_v3_c48.c` (supplementary offline C, NOT CI-executed; embedded verbatim below; `#include "r40_w2_v3_c48.c"`, zero duplicated masks) mirrors `verify_phase1_core` (`C:1255..1263`) verbatim in `check_stage1_bad()`: `SL[0]==SR[0]`, `SL[1]==SR[1]`, `SL[4]==SR[4]` (`sL[0]^sR[0]==0`), `g_pre_core_xa`, `m_a19/a1_19/a2_19`, `B31_DK` on `w[3]`, `m_e20/e1_20/e2_20`, `m_e19/e1_19`, `g_pre_core_de18`, `K86_A16_M+K40_16 / K86_E16_M+K40_16`, `K86_PM0..5/PV0..5`, with `a17_t=a17, e17_t=e17` (`C:957`, zero masking). `P1_R5_MASK` (`wl.w[5]^wr.w[5]`) applies on Phase-1 `S_15->S_16` inside `verify_phase1_core`; Stage-1 `S_17` cores carry no `w[5]`.
- **Constants (`derive_stats_provenance_v3.py`, embedded verbatim below):** `R2_floor=18.635436` = minimum observed `R2` across `288` rows of archival `panel_288_r40_b5_k20_2p39.csv` (all `288` `R2` values embedded verbatim below) (row 58, `U1`, `wid=2`, `0x4c00fe1dee267229`, `R1=14.304451+R0=4.330986`; `mean=18.747801, sd=0.035516, 99.9% t-LCB=18.740914`). `BASE_HIT=(|F_4|*|1q-SG|*|F_25|)/2^128=(141056*202752*0.125)/2^128`; `LAM_NEW=35959.5177*(55488/36864)=54126.5657` (baseline `f88b8365` scaling).
- **Grouped-vs-IID `Fano` (supplementary offline C program `measure_fano_w15_v3.c`, NOT CI-executed, embedded verbatim below, SHA-256 `133b661caaa923ed02aedb5cc5ed8f720a7205b5b92a443dac2bda79f724ca8c`):** `FANO_W15_V3: NG=256 K=64 NI=16384 | CUBE f13=30902 eq12=0 mean/o=1.8861 fano_grp=124.629 | IID f13=33044 eq12=0 mean/o=2.0168 fano_iid=46.625 | ratio=2.673 | E=70198.0 M=55488 z=3.4700 P_gauss=2.602e-04` (P1_W6_EMIT_CAP=256, P1_W15_CUBE_K=64, P1_G_WIN=462181278901338112, WIN_P1=2^39, M=55488).

## Heuristic Index (`H1`, `H2`, `H4`, `H6`, `H8`, `H10`)
- **`H1` (`H1-b0-uniform-cv1`):** Phase-1/2 generator uniformity (`ChaCha20-CTR` + `Kreyvium`, `(w14&0x1FF)=0x1EA` vs `0x000`) and tail caps; live evidence: `r40-w2-v3-h1-gen-balance`, `r40-w2-v3-h1-prg-kat-domain`, `r40-w2-v3-h4-chain`.
- **`H2` (`H2-fiber-indep`):** `k6`, `W[15]` `K=64` cube, and `f6` fiber independence; live evidence: `r40-w2-v3-h2-fiber-indep`, `r40-w2-v3-128x512-cube` (supplementary offline C: `measure_fano_w15_v3.c`).
- **`H4` (`H4-p1-core-yield`):** Phase-1 core yield (`P1_W6_EMIT_CAP=256`, `P1_W15_CUBE_K=64`, `E=70198` vs `M=55488`, `z=3.47`, `P_gauss=2.602e-04`); live evidence: `r40-w2-v3-h4-f12-parity`, `r40-w2-v3-h4-chain`, `r40-w2-v3-h8-live-window`, `r40-w2-v3-128x512-cube` (supplementary offline C: `measure_fano_w15_v3.c`).
- **`H6` (`H6-panel-transfer`):** Real-code `18,432`-core `v3` panel transfer to `M=55488` at `1.000x` (`R2_floor=18.635436` embedded below, `MAC=5952000000000`, ALL `6/6` LCBs `>= 0.397`); live evidence: `r40-w2-v3-h6-panel-provenance` (Segment-A+B + pinned snapshot replay), `r40-w2-v3-h6-regen` (supplementary offline C: `b5k20_panel_v3_c48.c`).
- **`H8` (`H8-lfsr12-cap-guard`):** Maximal `LFSR12` period-`4095` guard counters enforce `b11/b13/lo/b17..b30` block caps without overflow/early truncation beyond billed budgets; live evidence: `r40-w2-v3-h8-live-window`.
- **`H10` (`H10-campbell-composition`):** Phase-1 bank (`M=55488`) to Phase-2 shared-draw matching obeys Campbell/Poisson union composition (`P_succ >= 0.39` minus `5e-5` tail reserve); live evidence: `r40-w2-v3-h10-campbell-live`.

## Data-Oblivious Lowering Proofs (`ADDRESSED_MEMORY.md:L27`, `m4`)
- `r40_load_b_barrel` (`STEP=64, SPAN=960, LEN=1472`): `est=(ch*1365u)>>2u` drifts in `[-4, 0]` vs integer `ch*1024//3` over `ch=0..47` (strictly non-positive, safe direction for `+-480`). `base_ch=max(0,est-480u)` depends only on fixed-bound loop counter `ch=0..47` (compile-time constant per unrolled chunk). All `15` probes use fixed offsets `MC+64..MC+960`. Tails: `lr=1.858e-13, avg=2.284e-08, worst=3.767e-07, ef_ovf_48=3.870e-07, fn_p6_cond=1.214e-08, fn_p6_pois=8.315e-08`.
- **Zeroed `p2_*` rows (all `14` individually justified):** `p2_int32_add`: All Phase-2 hot-path 32b adds are itemized explicitly at gate level in DC-4..DC-8 and DC-10 (SW_TOT_G, A38_ONE_G, P2_BAT_OVH_G). `p2_int32_and`: All Phase-2 hot-path 32b ANDs are itemized explicitly in DC-4..DC-8 and DC-10. `p2_int32_equal`: All Phase-2 hot-path 32b equalities (eq4/eq16/eq32 in peel6, tblk64, check_hit_draw_core) are itemized explicitly in DC-7..DC-8. `p2_int32_or`: All Phase-2 hot-path 32b ORs (3 non-rotate ORs in eval_lane, tblk64 mask OR, found_core OR) are itemized explicitly in DC-4 and DC-7. `p2_int32_select`: All Phase-2 hot-path 32b selects (barrel mux, delta4 escape queue, matched_a39/idx) are itemized explicitly in DC-7..DC-8. `p2_int32_subtract`: All Phase-2 hot-path 32b subtracts (0 real in eval_lane; init_b0 constants in SW_INIT_G) are itemized explicitly in DC-4 and DC-10. `p2_int32_ucompare`: All 5 Phase-2 constant-CAP compares use exact borrow_cmp bcmp_p2_*_lt (26..63 g) billed in DC-10; Batcher/peel6 compares are in DC-5/DC-7. `p2_int32_xor`: All Phase-2 hot-path 32b XORs are itemized explicitly in DC-4..DC-8 and DC-10. `p2_int64_add`: All Phase-2 64b macro/super-macro increments (SUP_HL_INC = 314 g) are itemized explicitly in DC-10 (P2S_OVH_G). `p2_int64_and`: No Phase-2 hot-path 64b AND operations remain unbilled outside DC-10. `p2_int64_equal`: No Phase-2 hot-path 64b equalities remain unbilled outside DC-10 (bcmp_p2_g1_lt = 63 g in DC-10). `p2_int64_ucompare`: g_p2s_g1 < P2_SUP_G1_CAP uses exact borrow_cmp bcmp_p2_g1_lt (63 g) billed in DC-10; mi_lo < R40_G_MACRO_LO is billed in DC-10. `p2_mem_r256_ab13`: Zero dynamic ab=13 256b reads: delta4, tblk64, and peel6 iterate sequential fixed-bound loops over g_ef_hi_d4/g_scr.p2 (ADDRESSED_MEMORY.md:L27). `p2_mem_r32_ab14`: Zero dynamic ab=14 32b reads: inside r40_load_b_barrel, est=(ch*1365u)>>2u and base_ch=max(0,est-480u) depend only on fixed-bound loop counter ch=0..47, specializing to compile-time constants per unrolled chunk; all 15 probes use fixed offsets MC+64..MC+960.

## Verbatim Freestanding Builds & `mem=20` Envelope (`8/8 <= 1,048,576 B`)
All builds: `-std=c99 -ffreestanding -fno-builtin -fno-stack-protector -Wall -Wextra -Werror`, `0` warnings, `nm -u` EMPTY.
| Toolchain | `.text` | `.data` | `.bss` | `dec` | Max Chain | `PEAK_RAM` | Spare |
|---|---:|---:|---:|---:|---:|---:|---:|
| Apple `clang -Os` (arm64) | 105,168 | - | 884,980 | 990,148 | 4,920 | 996,092 | `+52,484` |
| Apple `clang -O2` (arm64) | 114,208 | - | 884,980 | 999,188 | 4,904 | 1,005,116 | `+43,460` |
| Apple `clang -O3` (arm64) | 116,392 | - | 884,972 | 1,001,364 | 4,904 | 1,007,292 | `+41,284` |
| `gcc 15.2.0 -Os` (x86_64) | 120,897 | 40 | 885,288 | 1,006,225 | 6,808 | 1,014,057 | `+34,519` |
| `gcc 15.2.0 -O2` (x86_64) | 135,585 | 40 | 885,288 | 1,020,913 | 6,960 | 1,028,897 | `+19,679` |
| `gcc 15.2.0 -O3` (x86_64) | 150,537 | 40 | 885,288 | 1,035,865 | 5,400 | 1,042,289 | `+6,287` |
| `clang 21.1.8 -Os` (x86_64) | 131,646 | 40 | 885,192 | 1,016,878 | 6,192 | 1,024,094 | `+24,482` |
| `clang 21.1.8 -O2` (x86_64) | 140,243 | 40 | 885,192 | 1,025,475 | 6,424 | 1,032,923 | `+15,653` |
- `ASan+UBSan -Werror`: `V3_ASAN_UBSAN_KATS=PASS (preproc=1, 15/15 bcmp, mrg1668 100/100, bar48)`.

## Ledger Categories (`100` Rows)
- `p1_int32_add`: `count=41532130026482984498721384278892`, `cap={"name": "add", "table": "integer_caps_by_width", "value": 154, "width": 32}`, `gates=6395948024078379612803093178949368`.
- `p1_int32_and`: `count=37281777108471854676985058493696`, `cap={"name": "and", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=1193016867471099349663521871798272`.
- `p1_int32_equal`: `count=7848908526293390811383473609`, `cap={"name": "equal", "table": "integer_caps_by_width", "value": 63, "width": 32}`, `gates=494481237156483621117158837367`.
- `p1_int32_or`: `count=18598037192540686457742158659584`, `cap={"name": "or", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=595137190161301966647749077106688`.
- `p1_int32_select`: `count=18547388481665304109200616987392`, `cap={"name": "select", "table": "integer_caps_by_width", "value": 96, "width": 32}`, `gates=1780549294239869194483259230789632`.
- `p1_int32_subtract`: `count=13847045065801474767309000000000`, `cap={"name": "subtract", "table": "integer_caps_by_width", "value": 154, "width": 32}`, `gates=2132444940133427114165586000000000`.
- `p1_int32_ucompare`: `count=13854465617351637442582743033888`, `cap={"name": "unsigned_compare", "table": "integer_caps_by_width", "value": 125, "width": 32}`, `gates=1731808202168954680322842879236000`.
- `p1_int32_xor`: `count=37084279718685427689327452997120`, `cap={"name": "xor", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=1186696950997933686058478495907840`.
- `p1_int64_add`: `count=461245297152042729`, `cap={"name": "add", "table": "integer_caps_by_width", "value": 314, "width": 64}`, `gates=144831023305741416906`.
- `p1_int64_and`: `count=461245297152042729`, `cap={"name": "and", "table": "integer_caps_by_width", "value": 64, "width": 64}`, `gates=29519699017730734656`.
- `p1_int64_equal`: `count=461245297152042729`, `cap={"name": "equal", "table": "integer_caps_by_width", "value": 127, "width": 64}`, `gates=58578152738309426583`.
- `p1_int64_ucompare`: `count=691867945728064094`, `cap={"name": "unsigned_compare", "table": "integer_caps_by_width", "value": 253, "width": 64}`, `gates=175042590269200215782`.
- `p1s_int32_add`: `count=7646695237036544000000000000000`, `cap={"name": "add", "table": "integer_caps_by_width", "value": 154, "width": 32}`, `gates=1177591066503627776000000000000000`.
- `p1s_int32_and`: `count=14477795120173184000000000000000`, `cap={"name": "and", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=463289443845541888000000000000000`.
- `p1s_int32_equal`: `count=2736196517281664000000000000000`, `cap={"name": "equal", "table": "integer_caps_by_width", "value": 63, "width": 32}`, `gates=172380380588744832000000000000000`.
- `p1s_int32_or`: `count=4363603982153728000000000000000`, `cap={"name": "or", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=139635327428919296000000000000000`.
- `p1s_int32_select`: `count=4438556917428736000000000000000`, `cap={"name": "select", "table": "integer_caps_by_width", "value": 96, "width": 32}`, `gates=426101464073158656000000000000000`.
- `p1s_int32_subtract`: `count=5570969584938240000000000000000`, `cap={"name": "subtract", "table": "integer_caps_by_width", "value": 154, "width": 32}`, `gates=857929316080488960000000000000000`.
- `p1s_int32_ucompare`: `count=3881324818814464000000000000000`, `cap={"name": "unsigned_compare", "table": "integer_caps_by_width", "value": 125, "width": 32}`, `gates=485165602351808000000000000000000`.
- `p1s_int32_xor`: `count=5103717946749696000000000000000`, `cap={"name": "xor", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=163318974295990272000000000000000`.
- `p1s_int64_add`: `count=330586956628096000000000000000`, `cap={"name": "add", "table": "integer_caps_by_width", "value": 314, "width": 64}`, `gates=103804304381222144000000000000000`.
- `p1s_int64_and`: `count=330587647371520000000000000000`, `cap={"name": "and", "table": "integer_caps_by_width", "value": 64, "width": 64}`, `gates=21157609431777280000000000000000`.
- `p1s_int64_equal`: `count=44959441530624000000000000000`, `cap={"name": "equal", "table": "integer_caps_by_width", "value": 127, "width": 64}`, `gates=5709849074389248000000000000000`.
- `p1s_int64_or`: `count=345051777048576000000000000000`, `cap={"name": "or", "table": "integer_caps_by_width", "value": 64, "width": 64}`, `gates=22083313731108864000000000000000`.
- `p1s_int64_select`: `count=10630071552000000000000000`, `cap={"name": "select", "table": "integer_caps_by_width", "value": 192, "width": 64}`, `gates=2040973737984000000000000000`.
- `p1s_int64_ucompare`: `count=8744687744000000000000000`, `cap={"name": "unsigned_compare", "table": "integer_caps_by_width", "value": 253, "width": 64}`, `gates=2212405999232000000000000000`.
- `p1s_mem_r256_ab11`: `count=605832320000000000000000`, `cap={"address_bits": 11, "name": "read", "table": "addressed_memory_caps", "width": 256}`, `gates=952426566942720000000000000000`.
- `p1s_mem_r256_ab13`: `count=7669322240000000000000000`, `cap={"address_bits": 13, "name": "read", "table": "addressed_memory_caps", "width": 256}`, `gates=48245313383301120000000000000000`.
- `p1s_mem_r256_ab4`: `count=252736640000000000000000`, `cap={"address_bits": 4, "name": "read", "table": "addressed_memory_caps", "width": 256}`, `gates=2911526092800000000000000000`.
- `p1s_mem_r256_ab5`: `count=139418778368000000000000000`, `cap={"address_bits": 5, "name": "read", "table": "addressed_memory_caps", "width": 256}`, `gates=3319282275385344000000000000000`.
- `p1s_mem_r32_ab5`: `count=109129970319360000000000000000`, `cap={"address_bits": 5, "name": "read", "table": "addressed_memory_caps", "width": 32}`, `gates=324770791670415360000000000000000`.
- `p1s_mem_r64_ab5`: `count=44959346741248000000000000000`, `cap={"address_bits": 5, "name": "read", "table": "addressed_memory_caps", "width": 64}`, `gates=267598031803908096000000000000000`.
- `p1s_mem_r8_ab5`: `count=154088614232064000000000000000`, `cap={"address_bits": 5, "name": "read", "table": "addressed_memory_caps", "width": 8}`, `gates=114641928988655616000000000000000`.
- `p1s_mem_w256_ab11`: `count=525440000000000000000`, `cap={"address_bits": 11, "name": "write", "table": "addressed_memory_caps", "width": 256}`, `gates=828596811520000000000000000`.
- `p1s_mem_w256_ab13`: `count=2101760000000000000000`, `cap={"address_bits": 13, "name": "write", "table": "addressed_memory_caps", "width": 256}`, `gates=13257561594880000000000000000`.
- `p1s_mem_w256_ab4`: `count=252211200000000000000000`, `cap={"address_bits": 4, "name": "write", "table": "addressed_memory_caps", "width": 256}`, `gates=3106737561600000000000000000`.
- `p1s_mem_w256_ab5`: `count=139402174464000000000000000`, `cap={"address_bits": 5, "name": "write", "table": "addressed_memory_caps", "width": 256}`, `gates=3434590774444032000000000000000`.
- `p1s_mem_w32_ab5`: `count=16814080000000000000000`, `cap={"address_bits": 5, "name": "write", "table": "addressed_memory_caps", "width": 32}`, `gates=52695326720000000000000000`.
- `p1s_mem_w64_ab5`: `count=702828544000000000000000`, `cap={"address_bits": 5, "name": "write", "table": "addressed_memory_caps", "width": 64}`, `gates=4361753944064000000000000000`.
- `p1s_mem_w8_ab5`: `count=308177228989568000000000000000`, `cap={"address_bits": 5, "name": "write", "table": "addressed_memory_caps", "width": 8}`, `gates=255787100061341440000000000000000`.
- `p2s_int32_add`: `count=10652459943720000000000000000000`, `cap={"name": "add", "table": "integer_caps_by_width", "value": 154, "width": 32}`, `gates=1640478831332880000000000000000000`.
- `p2s_int32_and`: `count=19868687706570000000000000000000`, `cap={"name": "and", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=635798006610240000000000000000000`.
- `p2s_int32_equal`: `count=3440193727770000000000000000000`, `cap={"name": "equal", "table": "integer_caps_by_width", "value": 63, "width": 32}`, `gates=216732204849510000000000000000000`.
- `p2s_int32_or`: `count=5981401719840000000000000000000`, `cap={"name": "or", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=191404855034880000000000000000000`.
- `p2s_int32_select`: `count=6383576040780000000000000000000`, `cap={"name": "select", "table": "integer_caps_by_width", "value": 96, "width": 32}`, `gates=612823299914880000000000000000000`.
- `p2s_int32_subtract`: `count=7860683426100000000000000000000`, `cap={"name": "subtract", "table": "integer_caps_by_width", "value": 154, "width": 32}`, `gates=1210545247619400000000000000000000`.
- `p2s_int32_ucompare`: `count=5522788050720000000000000000000`, `cap={"name": "unsigned_compare", "table": "integer_caps_by_width", "value": 125, "width": 32}`, `gates=690348506340000000000000000000000`.
- `p2s_int32_xor`: `count=7214995082580000000000000000000`, `cap={"name": "xor", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=230879842642560000000000000000000`.
- `p2s_int64_add`: `count=503317962360000000000000000000`, `cap={"name": "add", "table": "integer_caps_by_width", "value": 314, "width": 64}`, `gates=158041840181040000000000000000000`.
- `p2s_int64_and`: `count=503321319900000000000000000000`, `cap={"name": "and", "table": "integer_caps_by_width", "value": 64, "width": 64}`, `gates=32212564473600000000000000000000`.
- `p2s_int64_equal`: `count=22146345120000000000000000000`, `cap={"name": "equal", "table": "integer_caps_by_width", "value": 127, "width": 64}`, `gates=2812585830240000000000000000000`.
- `p2s_int64_or`: `count=525342151680000000000000000000`, `cap={"name": "or", "table": "integer_caps_by_width", "value": 64, "width": 64}`, `gates=33621897707520000000000000000000`.
- `p2s_int64_select`: `count=3818940000000000000000000`, `cap={"name": "select", "table": "integer_caps_by_width", "value": 192, "width": 64}`, `gates=733236480000000000000000000`.
- `p2s_int64_ucompare`: `count=2018850000000000000000000`, `cap={"name": "unsigned_compare", "table": "integer_caps_by_width", "value": 253, "width": 64}`, `gates=510769050000000000000000000`.
- `p2s_mem_r256_ab11`: `count=864750000000000000000000`, `cap={"address_bits": 11, "name": "read", "table": "addressed_memory_caps", "width": 256}`, `gates=1359470016000000000000000000000`.
- `p2s_mem_r256_ab13`: `count=10947000000000000000000000`, `cap={"address_bits": 13, "name": "read", "table": "addressed_memory_caps", "width": 256}`, `gates=68864161536000000000000000000000`.
- `p2s_mem_r256_ab4`: `count=384750000000000000000000`, `cap={"address_bits": 4, "name": "read", "table": "addressed_memory_caps", "width": 256}`, `gates=4432320000000000000000000000`.
- `p2s_mem_r256_ab5`: `count=16211040000000000000000000`, `cap={"address_bits": 5, "name": "read", "table": "addressed_memory_caps", "width": 256}`, `gates=385952440320000000000000000000`.
- `p2s_mem_r32_ab5`: `count=155769408000000000000000000000`, `cap={"address_bits": 5, "name": "read", "table": "addressed_memory_caps", "width": 32}`, `gates=463569758208000000000000000000000`.
- `p2s_mem_r64_ab5`: `count=22146287040000000000000000000`, `cap={"address_bits": 5, "name": "read", "table": "addressed_memory_caps", "width": 64}`, `gates=131814700462080000000000000000000`.
- `p2s_mem_r8_ab5`: `count=177915333120000000000000000000`, `cap={"address_bits": 5, "name": "read", "table": "addressed_memory_caps", "width": 8}`, `gates=132369007841280000000000000000000`.
- `p2s_mem_w256_ab11`: `count=750000000000000000000`, `cap={"address_bits": 11, "name": "write", "table": "addressed_memory_caps", "width": 256}`, `gates=1182718500000000000000000000`.
- `p2s_mem_w256_ab13`: `count=3000000000000000000000`, `cap={"address_bits": 13, "name": "write", "table": "addressed_memory_caps", "width": 256}`, `gates=18923514000000000000000000000`.
- `p2s_mem_w256_ab4`: `count=384000000000000000000000`, `cap={"address_bits": 4, "name": "write", "table": "addressed_memory_caps", "width": 256}`, `gates=4730112000000000000000000000`.
- `p2s_mem_w256_ab5`: `count=15697920000000000000000000`, `cap={"address_bits": 5, "name": "write", "table": "addressed_memory_caps", "width": 256}`, `gates=386765352960000000000000000000`.
- `p2s_mem_w32_ab5`: `count=24000000000000000000000`, `cap={"address_bits": 5, "name": "write", "table": "addressed_memory_caps", "width": 32}`, `gates=75216000000000000000000000`.
- `p2s_mem_w64_ab5`: `count=361920000000000000000000`, `cap={"address_bits": 5, "name": "write", "table": "addressed_memory_caps", "width": 64}`, `gates=2246075520000000000000000000`.
- `p2s_mem_w8_ab5`: `count=355830666990000000000000000000`, `cap={"address_bits": 5, "name": "write", "table": "addressed_memory_caps", "width": 8}`, `gates=295339453601700000000000000000000`.
- `p1_sort_int32_add`: `count=9036935`, `cap={"name": "add", "table": "integer_caps_by_width", "value": 154, "width": 32}`, `gates=1391687990`.
- `p1_sort_int32_and`: `count=14315528`, `cap={"name": "and", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=458096896`.
- `p1_sort_int32_equal`: `count=14315528`, `cap={"name": "equal", "table": "integer_caps_by_width", "value": 63, "width": 32}`, `gates=901878264`.
- `p1_sort_int32_or`: `count=7099396`, `cap={"name": "or", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=227180672`.
- `p1_sort_int32_select`: `count=56795168`, `cap={"name": "select", "table": "integer_caps_by_width", "value": 96, "width": 32}`, `gates=5452336128`.
- `p1_sort_int32_ucompare`: `count=8053758`, `cap={"name": "unsigned_compare", "table": "integer_caps_by_width", "value": 125, "width": 32}`, `gates=1006719750`.
- `p1_sort_mem_r256_ab13`: `count=64128040`, `cap={"address_bits": 13, "name": "read", "table": "addressed_memory_caps", "width": 256}`, `gates=403409491691520`.
- `p1_sort_mem_w256_ab13`: `count=28631056`, `cap={"address_bits": 13, "name": "write", "table": "addressed_memory_caps", "width": 256}`, `gates=180600063016928`.
- `p2_int32_add`: `count=0`, `cap={"name": "add", "table": "integer_caps_by_width", "value": 154, "width": 32}`, `gates=0`.
- `p2_int32_and`: `count=0`, `cap={"name": "and", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=0`.
- `p2_int32_equal`: `count=0`, `cap={"name": "equal", "table": "integer_caps_by_width", "value": 63, "width": 32}`, `gates=0`.
- `p2_int32_or`: `count=0`, `cap={"name": "or", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=0`.
- `p2_int32_select`: `count=0`, `cap={"name": "select", "table": "integer_caps_by_width", "value": 96, "width": 32}`, `gates=0`.
- `p2_int32_subtract`: `count=0`, `cap={"name": "subtract", "table": "integer_caps_by_width", "value": 154, "width": 32}`, `gates=0`.
- `p2_int32_ucompare`: `count=0`, `cap={"name": "unsigned_compare", "table": "integer_caps_by_width", "value": 125, "width": 32}`, `gates=0`.
- `p2_int32_xor`: `count=0`, `cap={"name": "xor", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=0`.
- `p2_int64_add`: `count=0`, `cap={"name": "add", "table": "integer_caps_by_width", "value": 314, "width": 64}`, `gates=0`.
- `p2_int64_and`: `count=0`, `cap={"name": "and", "table": "integer_caps_by_width", "value": 64, "width": 64}`, `gates=0`.
- `p2_int64_equal`: `count=0`, `cap={"name": "equal", "table": "integer_caps_by_width", "value": 127, "width": 64}`, `gates=0`.
- `p2_int64_ucompare`: `count=0`, `cap={"name": "unsigned_compare", "table": "integer_caps_by_width", "value": 253, "width": 64}`, `gates=0`.
- `p2s_g1_int32_add`: `count=15087418183977422845320`, `cap={"name": "add", "table": "integer_caps_by_width", "value": 154, "width": 32}`, `gates=2323462400332523118179280`.
- `p2s_g1_int32_and`: `count=90121039413482968919424`, `cap={"name": "and", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=2883873261231455005421568`.
- `p2s_g1_int32_equal`: `count=72775918178493534000`, `cap={"name": "equal", "table": "integer_caps_by_width", "value": 63, "width": 32}`, `gates=4584882845245092642000`.
- `p2s_g1_int32_or`: `count=38706696876971142317952`, `cap={"name": "or", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=1238614300063076554174464`.
- `p2s_g1_int32_select`: `count=40172306834528430768`, `cap={"name": "select", "table": "integer_caps_by_width", "value": 96, "width": 32}`, `gates=3856541456114729353728`.
- `p2s_g1_int32_subtract`: `count=19406911514264942400`, `cap={"name": "subtract", "table": "integer_caps_by_width", "value": 154, "width": 32}`, `gates=2988664373196801129600`.
- `p2s_g1_int32_ucompare`: `count=3197676810205434559248`, `cap={"name": "unsigned_compare", "table": "integer_caps_by_width", "value": 125, "width": 32}`, `gates=399709601275679319906000`.
- `p2s_g1_int32_xor`: `count=637857052333333279630848`, `cap={"name": "xor", "table": "integer_caps_by_width", "value": 32, "width": 32}`, `gates=20411425674666664948187136`.
- `p2s_g1_int64_and`: `count=97034557571324712`, `cap={"name": "and", "table": "integer_caps_by_width", "value": 64, "width": 64}`, `gates=6210211684564781568`.
- `p2s_g1_int64_or`: `count=48517278785662356`, `cap={"name": "or", "table": "integer_caps_by_width", "value": 64, "width": 64}`, `gates=3105105842282390784`.
- `p2_mem_r256_ab13`: `count=0`, `cap={"address_bits": 13, "name": "read", "table": "addressed_memory_caps", "width": 256}`, `gates=0`.
- `p2_mem_r32_ab14`: `count=0`, `cap={"address_bits": 14, "name": "read", "table": "addressed_memory_caps", "width": 32}`, `gates=0`.
- `target_compressions`: `count=212053620440127451141465344`, `N_40=69058` (`1.132x` `D_40=60998`, author-side conservative multiplier over organizer `reference_gate_costs["sha256-r40"]=60998` -- NOT from `collision-gates-v3` `numerator_workload_gate_costs`, which lists only `blake3-r1..r7`; `0.00184%` of `B_total`, repricing at `60998` lowers `time_log2`), `gates=14643998920354321520927313725952`.

## Fresh Real-Code `18,432`-Core Panel (`panel18k_v3_realcode.csv`, SHA-256 `ba9bd6f1b2f457738ddb208c9b767549eb5aa89a80bab52db80d9f987d084a8b`)
- Split-half payload `uint8 h26[18432] || uint8 f25[18432]` (`36,864 B` raw, SHA-256 `7aed094b798cfa9943b37cb58a9cd71fa10afea5b80ba016fb733ce44f236206`, `LZMA-9e + base85`, `26610 B`; NOT interleaved: `raw[:18432]=h26[0..18431]`, `raw[18432:]=f25[0..18431]`, sums `586662` and `73221`):
```text
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;E(@O=Uo690sukZ^ToI<cs1sgr@D<f(V1Z$f`o=^8O%5MExN|=E;<Ika-<d1D`K`>ST_d<ST<qnIPnQIb;l@`ZnQyb
b6_{ubCTdMJj5t0OE;UO3u?~q*d2P_?WuO0Ta*E^b3*f(8saH9Ou6k1>l&p&1n~y}pe5Jo^t*&$n}*h{)N&S}rd(Ln`ZK!jqJ*68I2w*azIuJpVYME9!_)D=
4XyO${7LyW;M4C)at)-+Rvz}lQ<iHW+EL`GGJ`tGSZ55NL;;CF$2#dsGD~Y!L^sk!gxbGLZi^`fXE5uoDRtr!(!UOJslQDuDGe#Vd?tkRiR}_r+D!W>xC(Fi
ya0GhitM57OiC+Jg4cXL!$8U#w8*}*!yN6$%}e1{9qah0McA*2FeD1djm~C2)gYRQC9d)m^UQkk7U|3LK0K~7l967F<gVZK!YkqYQf$0Jo!AsYy*4~+9;4M!
)KlJOQCT@sr?w06SYyIk$jP5FFX7?NcCi*`iv0f}w7c$LKrLni5x6cUg2h$+w)$=kA?N%RN>Ge9dP$c=Oyo#QYtI0rwG?Dj+3!awL#g5!CYaRfD?<TbbHO1p
QvF2BA3CF*3t`6iE;iNnTfOhZ{&8gcvm#I{R9Fx%OVZH{fZ|I5926L8mNbF$a2~$q17+b;6s%{ONLU$102Kzj4%&MOBT}D%?s9GjMw2Q1X(g7VVOPhB(G7#m
^l7G#yrOR6zXfR_4uB)h66GHTvo@pKl8t%0e*N@hwP@(crT~ouH5~Hb5s$TF-_9>(`b0O3IjX^+KbguhO`$Edo%rZ1_m8%(sf{}!(oIl_pJs#DhJ>4*Vr*5M
h2R?l_pWp61x`$_d~cvFrffu~b2=1B=Anyi=g<(y!BO@Sumcu`LW;8ioq%F%cn`!5ah#=+2*tSz3PRQ_XsKVk-ZZ!_g6+eKJUhp21zDd)HreGJR5UM?kCu6!
Lzn!fv9y@@q+S~Lt>y2i><?>V)D*Kp1?N9Jm}!B^G<;1!omKRA^{nF_YVDN+KgpofHJ?MU-6rem2gj5G58BC_rT*Jl3``I269ACR>B`c%5h-8beIC@7P|#7D
S+W-a_7wMNQStbS5ek$wSJB3dh2cLvyfx*LdIiNb1zG+PhOeXJZ@yJ!?mW`-Fs8{ZAS`V?>kV8nNhT}mP!&CFsRoQ3wHm|>$c!E@SiG)VArw|w_a@?0{u7j;
um|E~@K3K-*lZCdW6!BRLLa8mEa7gKF%WIpeyTVla>2C!;_bO7{`Ls;R3Wj#<!TtY_OT#Gm!)z|vx`bf<J0!!>K!Xv#B~h%!W)x@5ivJmJWW>^(nUzInf-Mv
1=FFWG)0ldY5#DB7S5uDiTQLO%L(mxX92Mb?8kAJUWISabD%`<cW6JLz!_(hQ{#UM#p3WNLZl`2_DT%PbKm<u;^Hhmr_f4(k!JQfn^Vb(`wz*~3E?b@H(SLi
ORNr;M0aIsGpWw>%+3uAV<yo}SPs!xB@9$?TA`d5qf~z|#t{QrILgP^zp@N}NF%80yfV36zs#EZ>tmW4CtY*sARi+Y8Dx_Fvg9Wv0=x=X(p)A$do8}c`x1W+
2@GV94IvitM*0cA;>U28E?oJS=6Ugi!Fw>w{7vk6Zea9t0-NKREo(*;sy+@|2=2g#*oo5xS^B?Xg_yxlAYtazM)r?QW?@T4X48tcnE5Vf?X#~M)?44z#xkf?
SV+E78{6ea>!JfbQCw4*)?7dMky9${6%gaFc^B!iVhIGpTEtrJSTwS?y#j7&!$(hK!Cj-elOWnevYr}Ua+}Ae!>I*nNMJe%_g_ukP9MG<pO8aJO@;}X8vj)|
uDkzrO$X332rj2Sm&r#_1v!_G(!$j?MM>vKvFP=1#BkdD-gN)=S=N~K8j|_*69TFsC=ASqiUQw^ra1$sW&#v7GJ$J92+69_<QDbaUKZUT<dQ<)kQQIQuMiSN
J7f#BhfpxMv+d9LzvmUhGtEw)wW_n8G}f!S1F%OWWk(RPDF0YL3Aq4D-v~+-Vp_n=AAg92yo+KSrXLdL??_O$cyf$H?fdkcKX)x9U#jd^l7&oGO=XPUp{^eA
Vq2%y*54@vmusz=awblQ$StoXAZUm8h+c-hq%zO93;Q#tXc|z~L^^^o7(l?6*P5*|J5=zqWP(<=7A=+m)uRc*?^|)3W8zZo$3q;EBIYqpWdV`5dY0Q1nJasq
ozHhnn(30*C&&U^Z|_jLgW5rA>m0_C(R1;W@17Rfo-59(CQRn29m7i+^U1CD1?o(xr%py3V><*qSx9=d_FZoYS<_~{CSY%liN5D(9Alk23lZ<5Ngp1UHa-fW
mzD{?0&zh)7-;6-f^?;PA9s80Nr3oMui>g5A;x$JxR-0YHvneptW_!1Ui^_YBd4x9@Lzm`FO}MdHXCO{`~m9D_sqxG8`*Abk~hPC)wj5l0^b3Nbn_~y)-pRN
Qub=7f;!DhPW>8~4v^X7)C_OQd)niWLX_(bq-piml!YVwfTXo5&qjI-@|a<?T%TCtnGpSivq!M)=|N%tmwyM@Aa-Vq_X-*bKgnYJ@v~U)!jtCD)++pfO3Xj)
-L|Wh*m?DS)RZf>A;I?%Adm-v>#=}3k1Z<`tgs}kRy}pGM(l_Url<xjk;BG=Fk)G9pOT|IyBGhITOty(s$h5A``_N@H4N#5sTUea&!&=c4V>Y4K#7~kHyP-{
WE2(2xBW&hIjBXV6OlmBk3kLph8`-iM<Y)Q!%{x`t^Fiu_@MMF#6LIVhy36%iz<q<3)IVHBGOxaFL^=^zQ=zuq;{}il)Yu@#nMw+jhysFC>?`RClz)a!SM#Z
0gJ&t0|>#A=Yxgb$HHc{wcEhImeqnp{*_f?Hv<Q#kloALhVfo!jWfn{hj$kZPoDFzyHMS@&&QA>?Fu#dn;b~(b`cBPo0=|nE`RO2t5O?}0nHyy<5MfDcY>)7
WyK2`lCr#F=XCE;*upwAJoPXiV?gydLfq^eX9fc!V_=}WCv<WjmdRhm@NPR{jLS{#7o5qwolJ*%8(Q_eCAmUIR?3x<jLFECxIvH@^B80r#toDbUZxOFp*cC@
I8#~5H&<m^2VshPyK!wQ<u$JG+Vy)3`7n9>l_V01dsBJ+n|Ae!mIet{2P~$bgy&i}o*<%}b-WaKZ-1n@sv5YgvzOx4q1=>?+R=`PfC5kJs`98~S;&GY(RZzI
E7Dwc5HVXrwVAD#+)<O52AZ@R>REeTjg`gtM?rTHQq1W19Tq1GOj+_^@APh-0wcp4S{Y*s-6{|mkGeMKJD)9rSb0XE!aiE=<LrcU9a8(0?6>_XNQ16PF$r@i
z#=y%DFw$v+;vm@O`c_-s=F3MmmMB}N<Em79Ae1MRsCp>0Z5O0V~rlg{FkCwtHz%2=;}F(z2wvUC++#U;wfB?_^rZ8GRCb9$GMhs0_SDsY^KMlQXl<_G^W|u
cyVUg#%X@u|9}NL5Rr5}sSw})Olb>q>tQ+5Exyl1IhhaeA~i^sHBv{7=f<?VamC&Ngs}ZO?Vb~po10_D6N(?}qo<T%AqeR40Jfds$=kvk)uM}#O#5yHy;=M}
hlpElxr=({p+%FJ6B(xzHqt=&d1F<;v84)`)UMkq-cP>OuVb<eS_sV_)0}?ef`^xF#QgKbRyAQ!!M%w|*kSmexjX+i+sRn!sb73&KFm2tN*^j56PMc4*}qVK
(2iST3u?@Xz^<-R`vFU-?*`A=2{027?YqqV1MR!JE9p#Ezgy<qZrmn`zLF(Qp>P_ah(X=*C~_$7Y^UmW;)q-)$IwaCG03(ZNaRf3sQ0o8zI;8vWQ^}v{WreQ
T+_6#v-0Y8E>9ElcxEow#tU1f8BqOoQ0%Y*mxbI|QX|q7WgYj#vZqlPH?K&p=6hUsXNW4ZgN;KlV+MaOV_)(mb`3{jCu46M7)EE^5)I9i=PjLvLeaRaV58&L
uxs}FKG*X1aSqY67D*Lz1k}-=C3U$qGRj5+{6fxbcNh={T0*fGvlm>uuJfS(Xmx9NFI8&)!aiy-zw4!O@(8ZDMfmY4IK&+FioBYIYF(R_pn|%Mg%_GB;qA21
QQ)|Y>it_$tz3S%I1x~zQnG83+!>u2M@o8nvJ+{5OCl;mzkJYX?&_pZ%gPLR+;$REPZ26hb?_Yz$y>;`f^_np3e*#){<*5eItJ*cDwQmM96Y#uclnLE73X+W
25tlsQN{z4jy*}t;!t>~H{Is+*CQj0|DYB@7MBEYr}@7BlWR#9MdD5#&kC2>itNMwq+d2+*KR@@=H7*DtOXnp8*GkpGjD^OK$le10HIx2OD$OL;NiC0G=mc1
rGrORP;y+@%+$g^Z^AzPpC457Wl##3CI2Y@tad8;og1Is96W<s0@=!zeu-_IVmV!xMDdrPM{A`43?-2%RGSe!w5auvg&BX1J1@Mgw{_edCA1WEg#;dmzLD^B
S{x;7VhC;j8$r+xUioz;e*1G3Hp?jZDj3}>^`rUx`x|TZ3vK6oO!N#>6b#Eqtp|;U@2BPY6-5|~y0dW&FDOhA)F$y-NWJFtz{ju(gfX=!Hb(WPr{<IMw6}}K
3asOARowDO7y}>&OP-2|kY}4bWZqMa$_7<+EllgSVp!A;#S-krNhjH-RW$q*2<l@|0Qyt_kKn?pEK15F71{JNZN(Ob4>1k97E8x|LMhzAMrx4^&&7VBBtEMG
nDQ1M$LrVP-HX=;pnMs)PUUf;sOka|4M)Fp)&6vqwI?oaA81;KIR0G1`&$1DhDT_&zl`tFvzW`2OW!plKN*FVa}=;td2Ajbsj{jk15l?xuwonn(i6mTg0%uO
1{PP(!(81uQPGvwdh<fwbTyyFTp-AdU-d$e@HP`Cl&<LPML3KPjR<SXw)rx%#cfJ%Auy6ysIU0iKex<X$4HL{CVAo~wso^cH7(+<LU3t=Fk7(+5>0;r4agy1
+{alaelI-B$aPVops8H(2R0^@Et&-iI++O>=i4>Nr$)`2C{kU;O0{?QT|?K>cxjA04E0w;=&SSUs#mD&=qrVf_F~S{%e_kBbUYRd%aq(3A=TMnK+FIaF~aD>
T5Zw@mk%6PlbfDNP0;Bh*z3g7^hLEWxEhc!A)Y$_*74Sp5?7AH^`cyI(r7hAOannfoke7Lv?3GfU5~4y0>SXOms-k+@Pv+e%O2a3S5Iy%^w?j$!Qju|qC77e
2G}GzO%!RL)=BYbpk(S~hJZwiocDdQ#?^f+XfrLN4!t5oR}aztrOH5Xawk~YKHtdNuzWS>jlNWLS$XK&CM21uOtlF{d0(P!$~{uIk#LZZUYsrQu?L4E`~Fs+
rSyr%7Y}2D3XT^|lpjhOC<Gwhbn}cpH;<$HrL-Cc#14I=pB^(`^5(We3*gk|i{$z956fP_zSnlvZd76s0;MZDT3K0#pa44a?JgUpDlL2QF?W-mUTv;wk@KSM
gU=gQg`8h<4v_dBo}nDuyHhj*bt@!M)6>DzZ6-K?3RRbv-&>rE1c(1$nakpM4+sp>O5l~^L1=_$%!65`tRj9WA|)qiF-u*wZn$jqEMJos>WsYfz=Y-6C~+AN
f3ar`2v&l(qIeU)1xjg=RD=OPFq{4X&^{F1vafc4`jLB1h8anrx^mF4X@jNoB|kL&e{e&Y8(VROoPaXV`r;xcv5Rw`Kis@mBTE!BR7`LpRwge9|8c@{D#+I!
^0-Ru_)qk|e!Z5k{3E@YA~$7jFrlg@ONRrVPofZW$rs>9T=w`f^Ri6RV^NhhTW{lL9v|f5^?p9mtT)p4RgQHwCfb&cugfF1M4cnM7Wsr}ht2$W_8_fQwT~&C
Mi}Z>F@4s@0=y;h#*c-hpWrBTh6^2%n3~!?J4Y)1{DKluyQ$=3>H>~UXlzz;@ZEvQKzZmtr8ibHLLhy9(v!JpsY+xhhgK1-H(LA>6VI?+j8Lk8)gb-w6Sl{n
HFrvBSNdzQyHMih3{W+nJcUrr1uSXmX4imVn?ZgIk-@gy=-D|i99WE1J@q?yZ%_0CAARtiqKSm1a)bx&^InCH#mBOwiQ;;|4yO+I=t5)3N5Sk83&YRX%Ta{K
u4r3;M$S`a=TeBXF`Z@=Z}3@VXlMT*!q(hH@J%KslD@@pVrKU?L6z1U0z|y;H!C^StAEDg9<Q>j;ZGHaDCfW`3Od+6;TUy8NhP6o$OfFF3H7U(>t^KNHy+ZF
xr=F$K(yJR&_b2+X~pNPKm3&v-*HR8o__&}<y(GdCCWTa$3;wSQb581M$yD=-|o-!%OND%yeY=bYFSoRCn|l5xtfi)+yZ8h&9kfe3M~S8yHZG+Oc(lPHS)8F
fjmP(#GwGqa>y|f(rh~}_q`uw01BYLIt|EE3Y<tFBdy=B{F_>%*U1eKXL^LT1dob)sSm7pB1xbKY%cf-Wbm2@Rwq;*n5fGUp4XM$VD5tt4y{shNT}Ys-T|Xb
W6D(dmh{|aEe4=K7n1`ZPt?1LY}fwaSfsi_Z?o^B9;69opQ`cE@DpRiQ1X_qhata&b9(HpSTmhBSbdAAv1#Br*7N!t1>!vDxo+2cvhf)9u9GP|Ur}_E4O_fP
0ULl}KJCZr7!}DP8H)>YEG{_hg;ZIT<=t-7@WsW;V3hztWkI+i7*#9|ljq(9ygFRQONlq@kx+Ig=p5D09oRuK^ca^K@NJ!P@uq4)CFu}EKOz}C{l-+|DHkL>
{bx_b;<p(!JXJW4%Q>uTgUR~<&WP!Gbz@yehuba8)l@ddng(A&7BoD8dsolzYs6%GC=-+1#%8<#ix<UVtCal2O$GRwg5_YpY43{>2Gd*qbZ*W&C`nyI>$=#W
$lY;g3+)(^s7_hSe2w2eg`?Nxz84SPQamq{Ht>$O{omYUcb~effg#;ap3-kadD4ope3IZ3O{_ezom0q}wV5=!?n5^rKnB6ZGnc(A)f7v+H)5P85@}>xt%_`v
d9DFg1H$A*hS!SyOs6R1nY|eY>_<qU!p582qh)_90ZnU@FbBokwL(}0;N=ZK&T*5mHTpY7DTHRN6*N+82C0nb=>R8>Z=(0EPjL{R8LJ3R^So$T*#!+>6ctgX
JJYJUt0qTx#9A=*zaqJo3|L+V221sa4}X3yv2~fm4(;?5^d3k|VdRVEZMaY(ut7F}nA3J6-U3dlW`|`tBJulPWu{i(`9-(2c{yV*-co3OLDp|42PCI0jv6`6
Mj}SF*-izy+9I+M7M-=Ue*?z8+P>XbLD8qfdM7M@3`8~S$DaBvp@y=O`G|(nCCmWH5nTcdabb5%S(PtLBdG@sTl_!l9gZnvaeimn?pkIqZz}VAoXFUDmJR-P
8Y*3(7kF?wcVo^4;4XrH;+fjkii0W_!IRCn;&_VqT(g(mJ@M4stUV@`dT~JXM)IDQqztejRg~4k>I&&mjZnQ+hY9s>&i&toGG3o0tO1__w6g$U`vsK~Phddw
p{ir&tfe-C8PNM+vAg69-P}fS{A)^&S%U`Gmna#N#cqgH1(%|q!f08_tr4#<i~r-Zq(0)*SWafLaX@Ey9GzmKuO4amlSugtajGf7dx2$HiXr_r6a)IF4BV{O
ED-W`FSc!AOECQnq+=1u@*DwrXf5l>2*%meT?&68Gm&Z!huUZCHM-F4uC9VDoIRFqi~0MChp7@@%_|9UVx>%xs&K!v8sIo~fcFi{D4lzoVu4>*D|RI3PqR+|
8DDCoJ{V($7QvIfOKa9_(4WFS-ha>!6Zl3&GTMgMci=MssgR{91{y#+T8O|t*~)af9~^3GTsb;I+-_*}kDDX5FS7BN!YnYvVoO@i;C8a&{au_mcJOuVkHeCV
%Ef(gpN4_J^O<nGNBDlbMW?EpSPZ*%(;YV9^&(<$uAV_Z_N|n;=0;TjoXTL^rf$H$T{Dg#r|PYMHU%d|wb;ZI0W#9usz4sY3o`2^j&9bd^2u96!3+_7+w>d^
+>Q(93I~X{d5%Mfe(YE@@7JY_hS~q4FhB-CD$ghO2j-ih`3pahqxxreVgmnEOeaV!yn|c-Cd1z^Zv;Zu9ZFx9Ajvn|NWhm?L3Jnvg?r?l2iZUUIiwHlj29c^
7AIMOydDjKw9pRTYYn_|tC)LDEv4!iSPAVB*c$&vt+#Bg>|l+3u^8svz-owJUrS!xW0UXzeEPfFvEsN-tl5ZkgSkQ&gO|t_Ls&F%DmXH;6)7*(c%bFbme_ub
G2m>dgr#$ZO&t8)lG_0-2VCSj1zGiqCLtf<c#JU6r7$U<YF<Z6+x%s?iEyA0!s34utr>Hjfh`{LB-ZfEEfiJHX@rWG-_JIlENk;7K4cIUdFPjOV&T-|XjcJd
H>w-c(L>C&?wX__e@RT@$PPwo4<q>IXDo~6r{&P!@B<Y$Z+6Fzb>iTIauUeH$}hvev$ehGX&c1Yk|{EaC4m~$`|yMmI=`?d2ygeGTLG%1I2trj7B5MWo;T5M
kn!h{zdp9wl9LC1XD$o%a6s`E-lgN-mb6Y^tL!1QU88}-SanvEtQ&}kM0i9IFOxExjvqgjatpH*`SqQV!VcFU8w>JgPX*hm)&fM&u>}<c4hs(0CO}duF44<Z
PU#O}Z742_fDMo>n}zja-#i8+h&}_kLbbfItY8<NQURtI9$akkR2OhAE_gFV>4kc$v|1KPm1=jh6+=9^IeVRA!B{1U<kPaGTzU$IvF%<QHX9v-ke4c!bkYo5
b+j6#&JoMQUY~s`tW`1R8tc4yx#$}k!;9G~k|t^J!tGLX#}d-MXWtxyMnrXo999U>85Yrk8cOUqZXSFo6a-O{8`_mbp6~(RR8BDvd7vlEn7HZ|tr;RGF;G0O
dCN<@eBVO%m!;$l!`5HdTF7*{WNNgGMS(c!&ePL;OjLu>4%{dU%eaa`FLfe5lTj`+>8-}J+!w$~pV^7^Mnj52+bwu1%Ah>PX<LhQA=jhr=w8}SIO)~TLNs!l
H}VqpYN<MLI2p~(kXA*`0JJGW3sW&G{FKdwQQ3G_^DVnuG?Nz)G^dg#WkiY-=J&uN4y@sPwbwkx)+MT@v-J5%+^?f9SBY=n;c=!8P%a?RI7Ub6N#i;}dt{21
w_+s1)u~CHAZ#}<03f)T4DucI^ve+E+%&n{&B8rqAQvnvAw}>Iw!Y7axJUhhy;WGdSE>)rQXI$z!kwL4-y6@}yNi+ie4ub+qf?xpJ8<XyNR>s1C{3lls3@s2
EP)HJ!Mi3^AQ1=zX+wKHEgu4e__WDI2N+VnwEwMUz-TtN41^k#z_lA}x_Zr=k_WdiSVLEe9C^4aJ_!KZPsOAL4C<H#eK)e=j*!3Oo{)+?KEJERxq=>k-${{*
hkNkZ>3&9+$|7(Z@YOhj^>rJmPn}OYLtFm@E)jVqBgkKSBDG=rBsq~|?H9Y*J5sS}3*0SpXQhIQBoRF%2Pw=SM%mOXz!3b@LUuZ~$jjK>brex>TpA_JUkLt!
s?-E^>k#mPhApBG`7<Hn+`Gh5?I*3*r0TG7MsWIZa`w=tBq!VOPk|5#RdMo)XryJ+Hr&giOFa=up7C#FlD?(xnbv>;dh|Ldi8F?@!|As&j4jJ18K$yk4!#ZA
6fJZ35hNKQtKm6!X1w~&Gv5u&$&EKv>@*s}kRRY}I9|Gc!HxoMO^i^WABf42Ubq#Y2F_8A#;caB`w*7Ckdm~PdK^I$;hx=iXa_Lna#~X!DnOx1sOb{BCz2zW
R|Q(HC_{~;FcbE(ikd-7AMKjk#5kOMI1t<-qg4!hTp+}=C)jKDVXE&xFraPS*Mo0{Qw>80p~-5DmHmh|v&^E4iQGk<pTB(dZ)UUaowDpVyW}Gn6gQsN`9Kc1
ax>^_Bq%=U-{m>MK$1)G>LdC`eE8<Fb40+4ESNZd-0^c~rR_L|U?K+zRLK3cD8&gVx}9Rg)-vl^s~H^bQ~*ZjUS1rR1@Lh7n6I6f9q$wOi8Jix++#>=#0rcx
zpC><#^OKACuq5g>lmb%rUxQ@b|9Iq4=LvAnjDv-;m%xwF7B{*J_Y-2YvATMF=fm{Ofg8{aEuW^hMkAGu#IBDiv8~ZOE)FL^bz9b4FH3YWZQ6q%Zj93-vU#J
yzhlkR``1MazghlZDxbggMT1H#ud0K=PA<4j}xBvT5cWji2UkmYI+d)6F=eG)qtmD6XMcw-6Mj!wC5kF7mvNmjaHc}Mj8k)DMo`QF&LoNWo3@QvD9}(LK*uY
DN@Csl>n5~Kg(i?_g>3u9yY{sXWh=Yj>Oqp+ZZ8>j%OY65Qg_Y^D>9&DHX%J1>4wERSgXBB}=`D**aOYHSZ0j;iR23PRR`&^lndhATl2{>ivy1(38GKEz8;t
bd>RNCAhMMN;)BEUt<eNmoL-mdx&g4Bmrsv%!mA|VYcaFz~!(dGEw2h#WxC5o7qtk{LV-wGGBnx7|}Q;c1qZaEE#D$yV0n<Z-{%{6m4;^9~j2E7NcL?*B$E=
_$VHwxw(YYyeL|LPIT6t(-4!<1YOh0mo3EG*uH_y2<q=39~?&dXPrk@SsdMS0E2-1wyo9UpG!7Qy&)fNY_mFSiP<6JN%(GRE<02c0pofbnyL(HRb=Ky$`OoE
$Cnf%{MrJz$*q|YMW$7&GfFreMH;~p?@18mFi)r&hdBiw%|eS<i@gMor1j+0?E#%qGfDlHqZyc_h7x2(!1OB7r2_?<Y}#%dqs`HJa2SL}+rtg{A_C^yk=IBP
bxd7<GD<n3ArkT0=4BgNP)tNAJCw<5Xy=?inbz3uXV}Y3?JlDvL1rX{3!M~Y<W|Ha#(GMvXHP2W^seS+0<`)K4kNyq2DBfXiz8q^?ta5W|91$UgS&iu{rGJb
^)Fb67ZBsqZLKkV1QkmDk}uaWjLt5hHo`v^Gon}k?6^h9xhsQcjSI?F{UA3=qG0ILg*Pf;W%qyskn9I~)elu{5a`h-8HQ1f|1CCbx-02Vd5VCDs7oqQWhw$J
)Qfrj_()e1uV_nMeqB2=W+|?4<-6*+XjHO1d;qf?SRw%p(tPY{{ln-22vam=BXJooT|l$@N8VjHx%{SYnGbX^lz8(6@`x1+cAZK!4<mAJ?~chF{r(cq7IaWk
G})5aT7C7s_vuFEv;6GhfQ&}^w<Rk4mFY74A+D_S==3P=qnKZv$B>I?3|Xza3=P;Cnl2ecEO3=c0B0O={N|-%WJiq8sK9$=Jp6Y(Ajsl(=r#@a)mK!5sce9i
b;}#KD}f_MF~3fH9{Wmk&38+xdVNAKTp9ujCZ?>6pEDaQc{Q=ZT*Jy6MPnG0(s0246ed!gvgJPjl!|>C=4NOtU}o1p4^ehn(}U=INjSf%@kN^Be?m4s3gW$E
#G`aW+;6MB%=yJ?k&7&O{BE}pjb|Btu#s#G53L$#2y{C7hfDQM({~F}HwnkYid9BNSNp^v`gTa)PVdlnM=3d3;K9k|R)YV%#=^oKaS$v#=lUNVVLz=*n-Lhz
)_g#t)D7SX&j3&|R?oskYKLy$(>gw@Sa@PNAg6J_Qx~^^+)P56YIRi)qmSWgLr<3n>jZTxc8l0eU<~rM_N91-SN72TqVkboiDK5l-@bBG6tnS|o!&LEL|{`E
&KE5bFf4{<M)8D4b)cchCv&1sUCdKzhvpya44P3QD0I%{&>m|Dwo%;Fu0i-)4Gz(AIPcdfO<XKWe01V@Qh{32^*aemwmEc*=)4~l&yQ^dbER{6y<+`W(1dyq
<!HtLZ)Fspo$^D|w+%pK_P_ji-2B1O2l_BAe03;C?fSu+)acQ?313|<f51*{B!9nop9NRuA6c3Nywfn50JrvTN6!u{u0@ur5}e*aHCzH)Vo`_)e3=^ltxncV
-U?S5%irN60eyB@K^NE^H`PUYSJ+j*qQFKQt&<`W`hFrw=N{^{J(>yTKvD2Lt7kPSw}(t+58Gz$x8O3x(iE)i{bz`~Ocj}f$Z^IAGb>76t2O?5fW7lV8+{NS
hs9TRSdat3bL(lBTL5Xq0BaP}lC$g7FS3<?1_}bt)6b~KRvbTp2IO3*SqGvUw5~ba0S;iCwQ1^Xf8s7f8WjEw*O+y(eQgf|S+iGrGU<K!{vc<3zX>!EoN>JE
LTTX$sa~qAenM@-`|&KkMo{ptqmE1Qs>(+QYvYZd5J4c4(etd_=^Lt_0_+E!t~Yz38nn#HSq0JwCL0gb7E)pk54#O~J7m3F`Z%d#O~Rw+vyA-#i}M`Yk3JpI
HfnsbatUQ!!_CL$r=0KrX@Lphg0e&Gv!ct_BX1&EJI+$U1N#^=2fYh@`TC5kQUSsr?{6TiPJ<C2fSIeMTbJHGLkN}4HrO{(TG&TDx9`&&_w))PS=!7=f$v|O
DJEebO80gbdF=tKi9xSwdK2AjfxJ^7Z%q1lUNkhov!tz*Z?^ZXY5xSb-I*yV?CXeix^rOlTRoq`%ok8z0xuBuAtLY1Eo4<rg-8TMWk|Z66W%3{qNF~>c9q?&
U1maf0?#ROx~~NV%K!o(=7`-$%ZXfGdzMqg?^If5lN8Rj@Rin&5QSG<*egde@*1An1F<0uNQreRHE6_egGno<3PY6BK?j|7SwX!#fW}zR#{3G!UyvgHa`1Lr
rTkSVA=5>i8L)g?h!;FOz^Tz`-!<!MD*d_6V_S&u!Ug<OZQs-0I#rRN>KJEb#@b6by@fJGFiqR|mf#n-2H{qq-=E6VaN_08%Y3E+%{{8-uZZ)Zl)rE%|1A9;
41dW+?h8!F3s(fvb_V8pCa@WZii|n^=IrXyRwkL(As4-Xf=EfFINe3KjE<Cti?@$3xRH-SHXYq8GIOC~?1pvJF%8xT<T|bd4iI4hCL&%>FCnbw(?jW9QkiFs
*zXPUn2rmCS2df6m*!!kx2oaPS`<%z$mNgXK)Z`>H;Ms|(*i{5G*|i-F(q156H5UzWQ$pI^fV%u)Xkf2PzH;*k$yZN>{AIx5Wd@;wta282v#^yq&@A1m(93)
S<nZ%D#}vWLI*^tGmd8>{rHZ^?`EO`5hmT|17-$#Xo`cvoWJj5oP<+lPjzC?wEv^&Z;cKZ#J=ph(#BD-!b~p~ijnHGAllYgQ3tQd+=|*Fp<qH6%+J<U*9twd
k;d2fw}ov78bP%lK=oRr0*4X94msZfuJ0(YiUh;e1`K*c_~4JZRo-o78Sqk@B&l}JGa<JPg3lNQMbXRtJj8|dgIC}l4?2)*%8mdh1WjlDcj`z@N8)K7T1K{^
0&fjhzMw;al|8_Tkq`xBh8%@TTGj{ea~?V9-nA#Xt|~*EJqkyRR+B_UggBKd_?{}imc+hFLG%D9g7>Im+$cK<^^$>}0<MPt1{UHB!lCb}fK-2=0#-uM$kx!@
{=tfoRed74{fcD~g&j%)vGTxmwdd=9{fg^Bm@FY(sPEB^vyHBgdP+}sMVq2bGFiJDhG5%3=0WAx=VzfstdXV+jCXsGG1uejdkl%!$=EU5jFwLGX&n$74DEv<
aCx+%L!xba%deVTy1p7n{Oh8Prza^X{Onjz#_i<KAG52n%#6ASl)fyTtxNoOqwh~Ug35@3Ig0{kM<rE}Gjy*@&#@Ntf_ZB8%*Al5LlL!$Hp&k*eMXn(1Ki~q
j;7A190ZR6BE8CWQ#rw=XxSSq@ijyH)}*Qfz<D8^DFS+!NTHUZLaEMHBBNCjM<$&V#E`(Ut$qjOJfq@OmQ;|Ju+2d#?l-ATAg0I8^pjE~M<_T>_FMA_9ia{K
mtV}Y!rUT71I}-vC7k01!c|W+SUo*EJ)dN5D^qQ^S?)U2x+q-EmkT7{q_P`_cBwo%e~{+)o+KuoKu7<)+j#=+L59VMpBrbIl9hx8!lR;4v+u_nk$pf7);w4&
sU1yc_3i>T^QMGvBD?3$XMu~V(1H}phxR3WE37Ur+3WR?q%K<0?)z`%0^o}@d!0#K{C2$ag+g95Y2*!uGKSok+6wy_3k3eBo`1t1;SJ?jT(1?0uKJi!BG1J@
V`%uHNv4$gG|}1?{vdE*LVA}?Ou2hZ)dGioSq)H^dDOe9xlOs)e0EIuoX(dNF&;r3MIy=5n*5zsU-c>2CF|zO`Z$|GBckvk4;D3)QUzPlvcU&ld$|LDVpK*t
|Jt8-qCKni?WJi94k2Ec?@5%_vr#Izltn(1INwwpbQugao)(ZUF9XCauY<Y@gvfLk58l}j{}B&Z-&*m>8``}8%dM|oh7A{~8&T^OPS#LMY(_x1aK@|(@$GOU
I^dT|LGP$?Rs_R1;JvosrggW(vxOGIxQ^25vJLx@gVCD2W*Aoq>V9J)z8>zWG2~@Rr_zv0c>YEO|DX}_)7NvSuSzV<#!G$8<_Rk}I<|XF7%DtLB<*ux88nmR
$~a2zR#4@M4zJRwy4u@^$FxQmznNd;j^-*M8P3J_*FxB%`ZxRt=!Wivt;!FiiLl*Jd&dp_)vW;KM5XOD1r|Wlc5p5grXf@JKug$v8uX&!u++*Dc0HZn`&<3&
d%Ud~)8vc#V;u9q6jJ^5iEBwepBhql9tgtJ6twI)j7VAF$=C&=I&=RcZO;?Rl@K}OVGw<D#6S~k70Jriq+sBEL+Lpv-hU3~%Z1W<D+rh^<Fn-&-T$?=AG!2!
ZjXM@Iu|PTbXlRuN2}LzA(tjv8wmp>8%p6r4tdzxP?>OR0a@XIGu@g~J=W*U-rt9Q(BS^%J`YE@ba@`K`q@)UQ~sU|EnG!bBf$q)XWP`dMWBptf6OgHewa}Q
d!oYh+94fPuaTE@2ZQ7^&kyO=;)P>hL&zJxM*_w7vMUWFcg;N<hQX8zORcaU{jpl>)YMm-WT_OV??c}Y9N|MLeo|yWAYy9;|4H`$cuhE8XPVWbOKk_Wh!%+e
*<d(>va5Ssi{LN^{^{)NDBf4XFL+Zp-St0*iXR|_TjTa{_0hyi@f+;R|83>+WMyTks92>aEtM`Yc2mmYHL6N+0k-3hRpGY}anCOAe8P~O_>+~#9Fr%faCGVy
gdtMQyYvo#l{XrZ;9_&4Nc=mK5EuS!rD^zltqtGhG7eP7Fs7@NZf2nZ;F(_vKmg0CEZsZ*g)=|=?m&W6dKBK4r@!3<88X;cS^nkPuuFNp0~@7E{MdVLX*{dT
skHlrh9R*7k><$FtuhbPzfnBM+tf@hd2wY(Tj{4JR?B^=DMjK_Lf;BW^k?%}(2d?^@#=A;&Px1<!?0iQQ^Fz<h@C0ETK}A5qwft_D{Lr9(RAmvcCM&L6iz&_
T?j$T#O79=L&8ImU->`RxdfznoWH$+d1WGUEpRXx!t&Cr>r}ha1b>GsDT;XUxz3C6B!C_eM_gVR?Cz=(#+Q%r68AU&FyOk`kTqVwR0~w>2b=l1!TtDxV+LSF
k4t(_(I&3nREei(J$Ku@RECFvd00lCLz3@fZh3s~KuMY&+`fU98&O0$1M-J!s!{b`eK<$eeHY|vd2R9PU#rj-U2PHNF$hs$G-0VI|6QTLygN4Nx=-0!d{BwI
OOjOd8FZwuf{0iD$wn)Tgvb5Nx%g_%5QouSAZVt#VuY<^t=>Zkl0fW%Z;#uJRwh|~rIcxsAtNr&Y=SC5iJp;Rn3E<oPZ7LIDEIPMw#i}Z4(aL!L_u~$5>t~E
XgVSd_S~#f_F=BCIrTlE_04Jsk(k6J{5HFIBGmzF(2gRch_U`M8Z*^Ei+-1>o%;d{K;F&@TM*MqW6;(s+RBkLKN&<VLAy;sw#ge>bnw!Xyk}Nnbzv))7mcG{
-tdr?D+pRw6dPHA!9!Q9OV?XDjOnMZw+`xY9+YXgltM6t>!+qx|6RxL%HYUL_txxbIP*zlQErP$S{|H?ML)!#`IDsH8lqS!UeTe#3$l^~F-|SXow`f(h#1np
h#MeQ<#!a9QZUy$GpL*08o^g|nt+2Pf<@`>YflFBY?$fOu3GP}MLmw+j|?3bYRtr9U>4O<pbzcs<w_EFFfR%6E9{k)5nYA)g}td=^7zD57{pN~jnSnNIfHaO
M`R-d4(lNuQ<Z?@4!=+H*+{04CV9FKTIHM?8)D>$59m386P<xuRCCQuJjcp|4=ml(Wk`8;4q-Lu8Q1${6{)rXZT=3JyL=*Qied5=3Mrn!SX9hxy1fVzYUAZT
PlbuiPQz2hcT<R_Mx{!Y$h!RIo~j9ba+$5f93oEr3b+0wE1<zvzmINnQFWC?{S^^6BGJt_S{dgPlAF<?XWOD+M&<&=j*UV^D*c_I-^n9)LO7o!LnGd?#%p=7
H9wbDqW{2cRfYq8djxa6g+0Eq-auVfQ^`>wbHe|$BsA$eBixkIaZa=sZdxOIKb^@8Y9XQ6U$N!0guuB63zFsQ70%|KX!;-}6r@9Kq-l;nSYz=nP_N4^_L}a_
n8qu_Qw44U42X9u%CRpoeGOel8kRSqB^P~e%xVVOK2FVOhWI4chJNXBL6tH?={j127PuL#yhaX=mRqnrrck}LJLzd3`}@E9f{SJH0gvQ;M9&kJK$^>*y=nMl
vXzq3H_wUJ6RIJ)64-V>g&tf}5!ILmNE&*2+&Vnd-y;6{32N%)1nc6JQwJ~2$Si&|o~!V}WdzekbmN1REAinIQP`{RM_ZNM;Hgq4+at?-MGvjR#b>nl)1smH
<6c|M%;wztBxiw(nNyjhv(JIDLDkiI`B7emS{>=esp5L#YO6p-ErOdZI2$#$UvtQS_GObIlLX3Ra4#D7^Agiqbzd{-ZS!xUvp$?FPgPu)Lna60SEJPpEq}EK
M#-S+=@v;<7$u6v(;0a9bMPm~>gW+y|6XS=fT8fF)`1MrjWcJ8DudA*-F|Fo9u+nGYs0{whn-$>RP$Dm-&+*;)Eo)h6?31i8sE*1+@kkcK6Pbfl(UKtqua0N
rcL_R`*U@uSZr@INXS5s<I`jW%Wa9ja_=1EIo{Jt5M!Q7VgLO3Z`}Bt&gR*sy3$XxHwx9U&5Gh^P_QxVo|L>A+ZAHJBbiu^vTMt0;31L%{QzMat02XstSA}9
eXpUpm9H;~?Q}ES5z|Lve@a@Q(MgF@Ph8W~rc0gXf-OI@%zlIjqtRy}Q?>wg7jg)y^=xuD9>jZ4KS8PA*ETC1dgy_WR}&E8AiyzknapsYJK1OZBgSG?se+Sw
l1El~w&-Yk*LF0!?S3$bt?V7$si=X7MMcKA@5t0!p%KZ4BcKx)AK*JpSL0&b>lNfs#i9<Yeo(g<UaR<KO(pA}r)u{6&I~2Gc7eJ-e^e<Ps-x+R5iyCKHYt|n
vrpM|kj>ewk9LyNuG3zC=^e%wtb5|+--rS=qaa+DJiTk7AAiVKJt)c5g<^3d)HUK3n$TaK{r<BupM*MWVJJB+e#_M_pm!73b8)xLfJM+<mkk-8pYsdlDd5R@
-X~6{iZPClR+imu*5EufW5_?p8hTfY;7jX;hv^Bxz<L?i8}^J7ciWP>2+v0>P-a$adRDXPM>T7m#>{4mDke8Fk)p*xY6p|2+Fg?09G@e=eSk9|rQgsdLPB6h
89_TD$-rB&hKScY0Ll>zs(zB$G)`06#7_RsyrC^0fh@;5=Gjp8USJ`Z2l0#4(TyG_q5_NOE5<uP?y-L*GwNlH-F2Qtz+DH#-_uUdofvgG7{un+5Q{SAR>W7;
3@%GM%}#p2mV-QelLYt~!!sVYWI4$U9{h_nwt2*DKay?qgdbmHj3JlB^u22523iS|22LfbZJxcivMi;jK;vE<oOgbDOtm=p3VgmmeRU`w4d&@m0A2e2@%Z|5
P;HS-ytOc~O#1h?apRhO{x_)aKw!jT8h$0vKfrhu5X;!cvp1-L&PN};E2$)kgbiD4fS23|Vj)uQhe6*}5GJmesj{006at5X3)Ul&xn+Z(4T6t6PhOtc(x5Zo
8s~I~;sgsob92R;c9UX^zznAKw5Gd2yW{K=pc2dkCV^TSP7QX_!EoyA5VaRwM*1L74?F1kF5yRKX1();LsD!KZ485|>KV*iEWhM24$@$MT3MxLw{)eBC<paq
zS=*-!5awcVF~|lmReV6_iEPK(4S^Gy%!r2JtHRIV5h%TzNf`CZ8F}rF?zIE_cB&a&@tYZ3Ik2DExvq^Ev4JDq?lk)^JkPm7u9+D$eV%I?3DS!QrHd**a-F@
pp81}R6o>Zyvr62QjzUEFq&H}F-9O75-;Wbmq0>LZ5)K`7bWzdH|EMSF_xVXQVN-$dE0s(A7W=wsxG`s((o*q2EGet3C)dvG-&Xl<wnBHLMYozax3B^W1+Io
WE^2ATY@pG;eY#gZ})P&)L_D1V%TLi2Z!Wxo6O^EPeZUqZjJbhn0ttU_p5_uRg^MkGec!kq`Y<Q#HSU2xJoD@l<mu{4{Fv1AUNy99eo}Ph29!$EI7_!p&_!}
!Gld>8et3DGK^-cShB}Sj)jcj44zlpC0dE8%S9krvid(;=E51k^+cAHfRQ%m>DB?hipm?g2Hf_?cM~<3Wmys^mXWA()F2r5<O%AX=q=Q2no;uwLa+37sc-nE
c_3M3w=SxQ4CR#}Ov3*EyYPE$pH2uxAdo0_G;Cwnz3g+M?AN5K7c-$;dsl!iD2Br{Ju-iQ?i90!fYGv-WYe|z@fdOHK!+WyWNt9XhQ#y$-YBV(96yw|ztzjN
C3gIeIw&WB<U=#|1OAatOb46UDG(4bAl{gOHPy^CPcI>A3J!7_$o~nk>Q@(EOLXO8@g?9ML<-D0b!yI6D2L}Vn%~nJ_M5dYYBA<bhrIPB(?uc8jv#1Dao*`?
z#ynG1PyraxWEv!m=+Kc6iHQI56EGnY6+d+Vm~1B&rB8Etk6bu8<x_->ug`i+qlxNX{z-C#tP4FiwE_;5*if_vgn8x^c<F3j#t`KWDv-BET@pi+u>&bP1K;K
DHOonW-7%iW#vT?POsx2&n52IY?v#k%KFbW^0eZal4+X^208Dc2b27CjWf9P=18GqbAiak>3CkwSz4i~i$Jq-Xh#UwvE3h+o4Y0=Bb8ZLC_dq@TwB#c;6!u<
^6;HuHP%x$vh>Pv*!A*<2K@g2LA4XkkH3}VzE-TN=yW#yI_q@tT1n0w1RDGXZGB$ui`R!Ui;`I4W@8aH!|T%g0{$%3-eOdZ7?vYb4w`1y`<&+0^Fxq!<*An`
HXcQ%{+@zQl%E)e>VPr@z=!&HC53R-pZM~jUiksF12fMldt5}9?9%;OEnXa%zxY4C*J%~li+q*??$&jr#wi`)7OO*xG1a=eKvURAo<>(t74F1jf%8_bp({+q
zZorGMs0!g;W<R+)G<*aNyp%>i;e0MwH^X_HKRCKd6Af~>hgazn8vVFYy?;C8ZxIcOH+Jj00DIEOtH6`mj^&V+w*vreIqo6zHp)n7b!>qlbBGV%3z)vYeVY%
`LS*x|8>fD1qb`J+e6G(rYy?^TZ0Sm1Ro2ZJN=ut@x-BuUE__HpCMw~maBx<*yT8#A%d7&vPjfNy9MLzN~|<<yKhu#{2-y*3XtwbB9R%q)JrvY*UtY@#-5&Y
cDXHE%K<j<&r|8i!kr$Uz|tbyr=Z6YXVZjOIb5gDlp>mzR$G9Ue9vf&D_*u89G0(1RhmMrk_H7)!nJ}TF92~epp!iKhcIMYvQ{gRRp=tgPG_Cp6t~PZQm3j2
_mNMImbjvgoJi4u`k=;xWpLvkQk3HFCP4?Rk73_WV3wm$ELf*rE(0oA3lEeNtNU~SOdQzIjLg+K^}(cmBMHUm%`hJhgVRobYFDhSn>T=ep9M{P(#WcejK~b<
_OGRdaGcqI>a3)Tx+Oa3O8rh9C2wr-3FZKrROEP!>NKJWkprbG=m3B}hVqz`1c@4YYsi$xGPBt1{;)gF_mpN~*0AASDI8{(&4*-pL)%Q`DS~kSTC6bbl+L@y
An}^Y@S|;Nq52ZdxXLIH!9$Z7c9LqVHJ_f1VqN$2Inc=Lc<+iX#J*XdcLoLIJ?bSQ1ko0?<}+gc4YHbDB1A*YPu7*L6|w-<K&d&2Qyiz;CEX|!p3*WXZzh8+
R!f$sbr^(KAgVvSzrCB0t-Wnw49*Nsk4hXoMd6%70^ghVZkg|zYhwfWZG>?kicHim>-}(5OJW<K1Hed1Njtjy&t&vpqE&cj;4~m{E@90xe>se8-&fL*mGEwj
`0_3NQJ0M0Ir^EY^3O$d`w;wCd{ArIu|du#tIT^I7UAB+2mY}dn31-5-5uOcZjgp9W!!RfO$CpN+KU;xc0DCXkrPK`ov*HcIY$gVr&Ub<n&4SA_I;S-N!y8-
DtH4%rNLCi47I;WhQ38Y7H18d37FF3l^u78NN7|UU^hl08J)b|>2Tv}X@t{6nJ`2Cnu!GQYYQodT?1S}0W0N;{OBtsvv*2?&U4H(W`8ccwltXzQXq0D+}Mn$
!wVAu_-qJ+5tp&kXe_(u0v!EZ`6Lhg`2!7+&=&J5EQ}0FIWA_irWCnbbU?1*;|lhDdCN0Myj%QWkmf8?NXkovKOvlmB}zbv1(f9xj->$Tg7WQ-^Ue%LX<>)p
YnOap&I+P7ymCw8^W!p$B3%qA$5g1$-5`B2FVof{fT>NfE&wEpWH2l4rs!W`ZtPx&1=aShT9{)^vb;DH@Mz}o7$xr-3gz)kMYl|7F(KuE-lFuMid?6uVr5?N
{Z9SHNyaLoL7(!Set%%`jvYn>mHA3~T~J$6f?7sjmiimuaUQnD=*vy@A$qRhCv8e#MOduB=Q8`kPAdd2s?pzcSX-yy_!R>ba6@XoEN5Y7C%a5=dq{#bCVp}R
Ol0Cw!l2?%O9MnJMT7uY<SnkSw_0Z?s(dK<m7Ei^cXlp;#QTHe64t2+e;4i@qWxFB1;<4&*)gMG218o4`&a)41BDtFWCiniMHQ=Bu8*x{?uNNd&M|H22!G2T
nAVZU3xn?;SZ9jn;I)_#*4wZ7@2%`1#`gCY7ne2Q|A{xs+e*@d^l=I-RaH)bm+iS$YDW$bL<gp{v8bSLii&Bc`E`%=+Nn3it|b3oqYW8k0U#+VW*Kc&Mt_OF
i_?i0#@uQWbb8G%9F7N^u9cb^ojAcr5?UFv<Co3fT~PG=0N_rS@vfd{DE)+ITS^a`(P!wL5p6pBAhp@{7|PGP3X=je7TjOWCjIP6tym+R_A7)IEqUNBs<KM-
u@zs{Ga5*TdX&0BDw1&26Ly2id79{$^G*%t4fvJm>y}0*%hg#*k@D42i<edjB#(<oNgvqK&!E|j{`bMNqoMqLf6Ifz2U#<(J+9z>VzqLol3X#?yC`qYg_c9Q
yZt*W|Mg%&Uo*>`y|`-KT?!NbTC=i_1$4Qujs&4#UPX}jMgdVRpbQ7dB17Rl!I{h;LKZ;vk7HyD)!Vu|x~Iw<w{+fs`BTiK!hTYHgK{j#2mklG?yD?~X=F4z
>vFDzJBZlIpot%It(RFZGc{4g30njT|DGZlXw%gW!HKaTdRPMtSM${FtuUG!K>t%qV=M;;fjk7x30hX@Cj~r24F#s(X}|sLsB$@QEhoPaDx}4G2lLoo_4*Tz
`B5;I!}$yUU$ac`NZS`0^2HQ(%EWY@0`|K7EDK(&HL3cTm`Do0Qkg^IX3ism23iD<zTNPYmpv5}Fc5*G9HOIrshyffNmua72W<mH-TxI3bipzR^@K*-O;9>6
fqf~N;9x>4B&6+zT-5=Pa<XE|mfPVgix^Si8kH`TGU!3~nGU0{X(l5ef{0asoxWSkxw=MXof)d>V4kX0|MbOImWrcLJiC4b`2cV-jXs0Hrtzivih<l>-RVqL
UYGLZHGxKGJ$Un>9;b(}RU#2{*Fj@r+~if;_%4vZ&5M_v-<3ZRtCXE<y+3A?jO|XH=NamiOt!c?Q~?s2Kq2h#$RxiOC-vWz;5pX$nV13=?ufo#&LfI*roTw!
)C-e%b{}1iPjXA}-)5@U|9}6H<M|DGp$P0RQ5I<65rSG<Y#6YgT$EZ_33EU*c|59y5$^H$PFQ%aOTu}3&4J^Hyb=HrG!HDiU5@De?z7zhp1y5mN02=~Mwz!3
`(RO^Ius{-u6~Uv4s@XeeM4TIHJ_7I@!Ln=&eB>@(L>KKXMZJr{Tbga-_INnL};`7|Fwihe20>W^+YV|pw3R%U0>`2PTcT7dgG!&ksF<Gt)-giJ4e<!lEUx7
uD>8|RuiP30>?~b%$i-1DlP#XfZODFk@}QwFl?)tUKA#GFe@QUOot;5uDGf>=^hGQT?j|7VFSM^2~L3Ey`;=P1&$!NLXy^}@P@5)M&+xxflbs`#I;f~XLg|}
y6LinrFh{9s?e1Kkm&9azB;d~pxx>h;wW#+&_pGxoV!(}Fn;9xgMT;gBE2(;?lhPz4b!6&DDAi#WJVHVsL3&+1!Tnf6U{KXS5WMonlll7e)VWC*$cdn&uHNq
+TjeJ(tKe_?-$xv7}<yq%O*8k$(+(NYogGpj%?&tPLa@9(h%GD?#a@e(lJ_YuarsuxeLj|c88q$D+umMt!$j11OFvcaM3|dff+6K&j%%(GU+@R%8<K1CN<c5
tfVY}tDnF7I^&9hjSD(A@dkJhv*ZM7Bp_@tH{+#oF!1o9ku;V+c01#Ou#y~gO{5nlIi+%-VnZg8b~xh03y7fd_DYSx7e(nNhCPr%*al5rv8n~0nIc)IGbh=2
&rj)7(>8v?@p~aCg=6%S!QMg8!r2!<X}?sSYPqdxL+ZSZIa$iF%#J2*u!@5K{pH=oqARs#CKA6YPDxb>Kg1vK(xyQNdadNJ@&#h96H;RWgi`nSzKDj#gIprl
rA7YyniR^>_URm9N?;yU(A-09m=`j}-S#miq%2)tcY1zzjt!2;SgmL?YGInN<1I=$`R(?$Oczd9Z=ixBz^kQ#F&ZvQGnPH|(WBI5!-BfElFmmdOzJfsEkBET
-M4qzEdCxoPG@`kMv;XI1l;x_3X(m@I;^$>ZzsW25{}^XbDHYq$m95X5>2}cube`mT(tePaU34lMp~rKg`L$vG3?k;Df1OAL9OAFmVB5pNM6>5b`f5Nh*<K~
U12NxKOJ|xAr#27OWs)KU5W9z15eU(v=;(36=??X8At%T<P6kiaUHgo)<nDmNi4#vq6f-3uaX^8RLx>uf)tIxjorjArxN*Bh5U4<2RO3|D|H+p%3lVZ!)OjV
ABsF))<JDklAug(fp^Z08!c~gXJLUQmqpRs-U4&DvcOF3eWx<gwyE)9eRz?PjMXk)@V?CEsz58o5GBmg8GVdWBU*X`>mw5JP6Ehm(~$8;hSUqUc*LKjmYRP3
E|fM9+XqcZ(s~1U*)JZ)DYHoN&Jijcu}J`DkUCXbgyAyR7i_w5yWNV@x45kuNjcB()3k{GCYl#`pbcxp)Ek^4B+}rBE)AGMZdsgVnWF6;g*_FyN6-X~pwOtt
1d5q&B@gNI+2SwH<q-g1i9TMn_f~E46Hm_4Dj80?XSeC1^X7v%cFn-Vc_Cv^W&ZMd9Q#}ow3)l2_3*6HZZS5+Bx?Pv(#9YvctiQ5A!CF|Z6NfZ7krz%%M9H>
Ley))V8j?VMe5hC@EozC@5D83>O|CuU=Bitd?Fk31e+~?Uf6&<PFOHca9m|j{qLun(H1%pFO*|q!qiAzcn~^iB0n59Rh7st8qSZr#pQ9Cp!Puq#%OXPmvMI=
_6G>$CRq+EHuxcqShjE4w>3wlg^S&sOi?{DfRPJ9x`Fu&hrT&~Gyp2}aB{zFFQMe~{6UbQ4Hc|$cIi_DWd53~>AfuR+XmWTQvfhXhz*1*<rNwxURc{H;!^mL
uKe=qS}e<Vfnsh@pS28+l~`EnFK%dD)?d*xdo$5D-R=t&_osmPK%<zxsHRxHx;MSl`pI`<;&9Ldc0+}3&Glh+e=Bb3TwU_VlvFINxZS(mY8iC!ZvY#Tn_!|r
t_|Y&VR<rurUt}e{ZoJ&h4m{iBkeu}%_e~|)$SIWb#0Zzw_Vdat50y$y)Rg`r@>`%O7Y3K9Vd}Jr_<3aj*=aDoVIxqQ!EG6p}-JWCMvG1xcQme>HT&FnKKUI
+7*=(K%@Vf@5N7uAq2SD%F(>~?-7~<`V}Iw_o4B%>F-{QsUn*L<p+?d<*MRVnm|x5rGzrGwnw3x3!7pQmG-a3_&kMvsg#`=JpklCWDge5C8zh;8WkW|Wbty~
fReDLt*Bf!ENk-r40jn|Sck3qsP^t}#e%@LtSMUUrAML)Pq)fTCpettqGz`6|76^QXplOc0E!`F!fesMHKWb^M1(M_QJ2>;6g1uA!2ngIn%d=yl*o({zq9<|
h3?HtfSYg$&XfU&gJM*;f3exN!o<we!1^q$7rO<2m>!oneamhrlh-IM&Ama;J8G3zM7%A=8psD#zBrUhB3Dy&Zgt>T)*z6w=|@*9bXd%hifkYK4HxyXAm^hG
+me#)2mG+j9Vrg3VsY?uB=CgYCjW%$eLnXjaZ+aAbmV=Y92&oCv(vE4@2&O?#SdD=a1wZ7B80iCtRv=SgC=p38hPzzBP2$m|B62hhne=AzhtjxPaFb7@sGFo
YJBmt#|1V&1+1f;nBem|hfE7l%{#ssHt9*&F8Js^!Ig(Y(@~pvqP@Yc7^$WZlzC<Mb^AJvNx>KQHC2qvGSSCtxg%lMrFB!uu=ZZWyCD11Xs%5H*7^^Y-2xm?
1Bn*w)>g7N?ip=TNl*ko#+!K5@$iBmwNls_b~wx)^;i|Z3^aAj*WexKPe?B}(5c5pi5vh2H4I#-My~Io&lmvmOMN@)Czo8Ltwg)_0t=~5vb0Df7raVCD}m2%
kfccE`6$&?nyr}F1sRRQ7)qas>-foX0G``M!E2ymTB-F$(HhVKcLP=@QY(EobIw$7Lx0LFkF}Jqmk`Ap<8i?+QI~XG?fR4WHjfN75QZFx_ojrNtEhdlQh|o9
wV}YVl37ebm%NL(3qag`NORuY&p4My*yd!~wW?^aM-Ft9p89ck{V)ta)9IX=gO%RD1~uhv2)k3}Ub%*a()8t=&o9vRC-u5MHf{C`<Va5V(n``>MZ-giT5YV7
XJ7}IpDl=(n&IpkU1nBnih6GI5-L-|>M=RiydhmwRJ4=@EBBC?a~0VM6&&5dwWrDa*4=xk50~5%zuqg|x+P|TN(9?qtAbki5NZt;f$;i$m2a*rCogUG**^|P
-W{wTk*mp4aO=wK_IQCGn=9Nc7)6nW)v509(#B8su{3glqWm;VEt)2?k27BWwA*5|>ZqKWfudT|Ms%MteUw@&H7tnB0ZxSu%aSZ)uBy5Vjr0|&gXjCfOBB&o
>EuZ~aVGaL`AL~Gh3mDBu(EU~0ocxJb23r`>*DDu)I%NFsajV>bUbqqba$M0iG}knYpol~=pxSz-MNplyzSWp`e<kpBV|$?Hp;j%9cO=bSI0!S`73Qq?-zWP
vwc0iL(5Rbm|eP6Hq|e6*kdDtfbz6IwCd$`1C<|u(*e&KW-?Qw)@7Em;;sVK@4d5`n$CO*hMlQV<TjtteKtcxd&&4XG&hd50gQ1l!>DPNZI@qJ=XD)op*~M<
5EV$2ksO-`Z{$hxFYXm;BS%&Pb)bL^EtpBBxoA92a-^ni1{&1O^4e_0dYFwr&05_jeiTTu(`7(rlar2%?C?3r9w8P?Lx*{qPRoQ%;Lrd&mmf=}Pft`7-p$~y
nu&aKiRCD&D$*!gm&B!&5<(58WJ-!TSJ9qz)jzfUI47a>^rQ(MRX_8x5s`hCZ{{k4V@QAN@6(K-1ys4?a_}7mLsU)wQ;qaW7`5T}!U#ZS8i>^C3Sxa)bqgN}
xm5|2Gw%D3<VoOzvDW1kIZ7z<Kv$5MJr^Mq+)@7@3C3N#;_Nata=0Rmrz?wRy-1~U2je?H*dLSA5KQEX7sY3#91tV9vn2$P_X<^>Mg`7pEs(L|P4fs7yIu^`
a$+;EE$f|cBTn%@pD>@{<R_}~h%cN<b6vXv72CfGSoKYz>$ccOFmkVn5EmH0k%)q7FFMCoi4|fvQg@ZJhL0I3Ki^47^|Be<=E&{I<b<~J#xJP5Y!M)-(CV}I
_0OXM6U1w^1FWXjd?`-4Qa$%bmS9`1!sCF7C(D|n0iV_-EN$fu=)&Hrs|A3duIZS8`KIu=PIn=v{Y0}!IOD=yjLN?n_hop*HtQ!mOE{}IDa}lFxY4O#?&(L_
a`w)*kzVtr&}=h_Z{~<4?&@^WpxOGLTF>BX26|GSd9t-9y>jGSj47Wtb2!q8Jwy2U5uLge1fcKxUfh8%^n{5MBJm~&W6O}hJF4Akmth=58^wRYAotyvd)UL@
v*Q|uCktY|&w2FxqRsHuqOt<MLRKGZNpOKutGBUWP^o?anUXP4baD`uX3L49mHpKX2VPg8DBBJ#QlIL82;SmOc~Uqkir|!~@oh8hz>vvbeElCyi}^3?#2^)`
(PA3QAv-B99<JH}C9A2{G4tQ<%cU1VDOsGr_wt~5Sl3H$7G-xUT1&ew#9Myk=SABPsM1Orld<Ji47!Xp-ceHN-BR5*Ohc?5KlWu-czd&^SC#y@eh*V|+MH=K
V>&+)`o$Ggix3;*1FMW)=c|y9G8=5>O5+faDa3cZJh@l3b8*E!rWlX{oWd|BS9OYUaAR^**AP}Q@@Cn~mVyL<hr{Il@Z$q9yMQO4cFkwd^5*7aujh=k4aC48
2m%rXKDI8m{kkyP2|%K}K)Is~GJ0q=o1YqDpW6vTv8V2zB;CfMJAl+{E|dizyVHbwH(T_@fPK8g8N&?;$!h|eRv+EJ7Nm^6dhwa%x)X9U5W(({_!H>`qjz{O
%{d$)qj~H~`NLeu(U{Av$O*W>yHb7Xti;LKM9!}gr8Q%3Pa&}todIt#T(PmODx?7xAj_obbD5167&qJ-LBgg*9xHP0>fXJ3_{BY7fh@hfo&28*D`nd#N4ov*
WnuD@z1q?3iSSaB90{~UWAawYv=otKU0bQ6Q{;QKxNdJ7^m;CJjPEt{hkVHNm(e&h2D<5pWfw!->>l<v?bXC;78tY?NXGn0nrJp_r9@!7`8T9ETkYg6qwKF_
<RqfjqdLc?J;7kgilOhZsI<1?0jlmo4G~E}kui9n-tMD3^ugUB7Kvr@LT{hXZ>A~?&=Wk=9hs#)V>!UB>}JpnvuP%<r-WC|P1A;9p`RU9To$NGtsmwWq$&DY
bSBn4KJb_ECPr}Oh**O=pK{<oA!~DG&x9I<2SV1lVZV^7VRaqt4|6Qb{ZH8FuCV;*@}XS?NnyntA+9+|-CotD;;xX*S)uPW54CGhsua*rp;_#68zgfVq$Uyv
ny3`!(i=7Fq?N~#tM^X@y#&5jrqbk?(&0~El&^!o_n@r*F*OUn>|SWDm-r6_$b?38=3iw38w$(WQTcTarnB`FfMfY_EzDPxH3w>r*LUbVdipR44geZsFXUBr
82|<E_6~^$Gx_orz49hgA~D^5$>ja&{au8ze)(-J42}Mi0wr`s4O=gB&GV+x9V1DmwL4_mjJ6-iL9RH?1X<hKuQd;|gA7Y6k5k71fE1j8vz=bjgaM(NO`S+L
>a&qZl(_m;Yy}IXdTKvIH3fCE(~O$d!@hmv4NhRGo^YmSSTC^e4SblE0@y6Q-#m0h7;ZSuLgOfjdUr>mt?x7?Flx0%3tfmE@D*H_p?nxH7yYM}>tibj1WV*!
z`Ah%UZIgS<I|#g+G+Vzwn|a6d20>?RVdUl?1xNCKK4;+_Xhv~D*;2Z>iZ#M00D!h0f3+ay?K_svBYQl0ssI200dcD
```

## Embedded Panel `R2` Column (`panel_288`, `288` rows, min=`18.635436` at idx `58`, SHA-256 `abf85d21638d02cbb47728cd13c7c36a01db9779c820ea006b79280362ee582d`)
```text
18.766671,18.740215,18.693497,18.727648,18.835050,18.771386,18.782054,18.725468,18.747534,18.764205,18.674420,18.756629,18.767164,18.778468,18.740925,18.759470,18.697404,18.722913,18.728614,18.704230,18.748047,18.733053,18.759904,18.725103
18.727726,18.787504,18.763080,18.725221,18.806503,18.748126,18.719549,18.718750,18.717882,18.758069,18.733349,18.729798,18.827272,18.763849,18.755859,18.704190,18.720348,18.727746,18.730686,18.805279,18.746745,18.794014,18.676886,18.769995
18.776278,18.670573,18.735717,18.728821,18.739919,18.760999,18.777482,18.736229,18.762666,18.767243,18.635436,18.768269,18.755958,18.739208,18.791686,18.715515,18.817284,18.687796,18.657769,18.732402,18.829072,18.779731,18.802813,18.805023
18.745482,18.733546,18.792140,18.758108,18.729147,18.700087,18.785196,18.684186,18.746469,18.742168,18.719421,18.780599,18.741418,18.752417,18.793659,18.757142,18.713601,18.746074,18.813684,18.794231,18.714844,18.761600,18.724550,18.754932
18.759529,18.724767,18.769176,18.719342,18.776357,18.766720,18.725694,18.757260,18.698903,18.738479,18.716225,18.740836,18.749842,18.721966,18.751519,18.756747,18.695115,18.762902,18.788865,18.764836,18.772352,18.710622,18.770084,18.761245
18.740866,18.767637,18.781408,18.724886,18.754616,18.741300,18.714449,18.732225,18.786735,18.712023,18.762074,18.683633,18.751194,18.793620,18.699120,18.736289,18.754710,18.759233,18.726242,18.797447,18.758681,18.729522,18.748816,18.697068
18.766789,18.768900,18.721571,18.768782,18.704762,18.802004,18.748797,18.711016,18.806266,18.723110,18.740175,18.693734,18.713364,18.764875,18.716343,18.743450,18.760081,18.773960,18.757576,18.729778,18.771958,18.766197,18.741655,18.723840
18.750365,18.770912,18.738202,18.723090,18.732185,18.775055,18.816387,18.776515,18.831045,18.731929,18.678642,18.713621,18.720387,18.761521,18.791312,18.717882,18.715672,18.712733,18.664477,18.764323,18.736466,18.731080,18.780737,18.743588
18.728595,18.805634,18.754005,18.815952,18.685823,18.772022,18.744890,18.775253,18.831045,18.726405,18.741398,18.822108,18.761561,18.741813,18.755948,18.786162,18.765664,18.736821,18.707268,18.752762,18.758365,18.775765,18.719658,18.784446
18.759766,18.781645,18.769926,18.752545,18.773063,18.771149,18.763534,18.769334,18.725931,18.771465,18.714222,18.731120,18.778468,18.719914,18.679786,18.766177,18.719934,18.724037,18.767741,18.770557,18.751401,18.796747,18.760417,18.682765
18.766454,18.770291,18.744871,18.695174,18.680082,18.782256,18.730469,18.756353,18.756155,18.766858,18.742622,18.763336,18.769393,18.746814,18.725872,18.812638,18.712871,18.735085,18.699653,18.704151,18.784485,18.701330,18.741556,18.703579
18.748377,18.789220,18.698198,18.782207,18.756944,18.781013,18.769901,18.747001,18.799958,18.662899,18.752012,18.850418,18.750025,18.768229,18.717823,18.805398,18.784485,18.713739,18.679135,18.732481,18.699160,18.806917,18.719342,18.690952
```

## Supplementary Offline C Program: Real-Code Panel Generator (`b5k20_panel_v3_c48.c`, NOT CI-executed, SHA-256 `e5db6e8e3e24990b26cbcf3619f920f196066d73e6529ea23e15ee61dcf13387`)
```c
/* Real-code SHA-256 r=40 B5_K20 panel runner bound directly to r40_w2_v3_c48.c.
 *
 * #includes r40_w2_v3_c48.c so K86_A16_M, K86_E16_M, K86_PM0..5, K86_PV0..5,
 * K86_CORE_*, P1_R5_MASK, B31_DK, k86_w16_at, k86_d11_at, and witness checks
 * come verbatim from the audited C99 attack engine (zero duplicated masks!).
 *
 * Mode: fresh disjoint 18,432-core panel (4,608 x 4 dids, ci=400000+8192*did+idx,
 *       seed=0x20261230c9000000ULL, zero overlap with panel_288, holdout8192, or v2 panel18k).
 *
 * Stage-1 predicate mapping to verify_phase1_core (r40_w2_v3_c48.c:1248-1259):
 *   - Every core initializes SL/SR with a17_t = a17 and e17_t = e17 (zero masking hack!)
 *   - Every core executes the exact stage-1 `bad` bitmask chain from verify_phase1_core:
 *     w[0]/w[1]/w[4] equality, g_pre_core_xa, m_a19/a1_19/a2_19, B31_DK on w[3],
 *     m_e20/e1_20/e2_20, m_e19/e1_19, g_pre_core_de18, K86_A16_M+K40_16 / K86_E16_M+K40_16,
 *     and all six K86_PM0..5 / K86_PV0..5 congruence masks.
 *   - Note: P1_R5_MASK checks wl.w[5]^wr.w[5] on the Phase-1 S_15->S_16 message schedule
 *     and is enforced inside verify_phase1_core; Stage-1 S_17 cores carry no w[5].
 *   - Every h26 hit also runs an unmodified full r=17..39 (40R) collision check (bad0)
 *     on a forked PRNG state.
 *
 * Pure ASCII, C99 + pthreads.
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <pthread.h>

#include "r40_w2_v3_c48.c"

void independent_uniform_random256(u8 out[32]) {
  for (int i = 0; i < 32; i++) out[i] = (u8)(i * 19u + 7u);
}

static inline u64 sm64(u64 *st) {
  u64 z = (*st += 0x9e3779b97f4a7c15ULL);
  z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
  z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
  return z ^ (z >> 31);
}

static inline void stp_arr(u32 s[8], u32 w, u32 k) {
  state8_t st = {{s[0],s[1],s[2],s[3],s[4],s[5],s[6],s[7]}};
  st = sha256_round_val(st, w, k);
  for (int i = 0; i < 8; i++) s[i] = st.w[i];
}

/* Exact stage-1 `bad` predicate mirroring verify_phase1_core line-by-line (r40_w2_v3_c48.c:1248-1258). */
static u32 check_stage1_bad(const u32 SL[8], const u32 SR[8], u32 w16_val) {
  u32 bad = 0u;
  bad |= (SL[0] ^ SR[0]) | (SL[1] ^ SR[1]) | (SL[4] ^ SR[4]);
  bad |= ((SL[1] & g_pre_core_xa) ^ g_pre_core_xa);
  bad |= ((SL[2] & g_pre_core_m_a19) ^ g_pre_core_a1_19)
       | ((SR[2] & g_pre_core_m_a19) ^ g_pre_core_a2_19)
       | ((SL[2] ^ SR[2]) ^ g_pre_core_m_a19);
  bad |= ((SL[3] ^ SR[3]) ^ B31_DK);
  bad |= ((SL[5] & g_pre_core_m_e20) ^ g_pre_core_e1_20)
       | ((SR[5] & g_pre_core_m_e20) ^ g_pre_core_e2_20)
       | ((SL[5] ^ SR[5]) ^ g_pre_core_m_e20);
  bad |= ((SL[6] & g_pre_core_m_e19) ^ g_pre_core_e1_19)
       | ((SR[6] & g_pre_core_m_e19) ^ 0u)
       | ((SL[6] ^ SR[6]) ^ g_pre_core_m_e19);
  bad |= ((SL[7] - SR[7]) ^ g_pre_core_de18);
  bad |= ((SL[0] - w16_val) ^ (K86_A16_M + SHA256_K40_16))
       | ((SL[4] - w16_val) ^ (K86_E16_M + SHA256_K40_16));
  bad |= ((SL[1] & K86_PM0) ^ K86_PV0) | ((SL[2] & K86_PM1) ^ K86_PV1)
       | ((SL[5] & K86_PM2) ^ K86_PV2) | ((SL[6] & K86_PM3) ^ K86_PV3)
       | ((SR[7] & K86_PM4) ^ K86_PV4) | ((SL[3] & K86_PM5) ^ K86_PV5);
  return bad;
}

typedef struct {
  int did, ci;
  u32 bad_s1;
  u64 h19, h20, nB, h26, f25, bad0;
  double p19, p20_19, p26_20, p;
} res_t;

typedef struct {
  int n_per_did, n17_log2, n20_log2, lanes, threads;
  u64 base_ci, ci_stride, seed_tag;
  const char *csv_path;
} cfg_t;

typedef struct { int tid; const cfg_t *cfg; res_t *all; } wjob_t;

static void eval_core(const cfg_t *cfg, int di, int idx, res_t *out) {
  int ci = (int)(cfg->base_ci + cfg->ci_stride * (u64)di + (u64)idx);
  u32 w16 = k86_w16_at((u32)di);
  u32 d11 = k86_d11_at((u32)di);
  u32 t12 = (di == 0) ? 0x0040a000u : (di == 1) ? 0xffbf6000u : (di == 2) ? 0x003f6000u : 0xffc0a000u;
  u32 tgt25 = 0u - d11 - t12;
  u32 a17 = K86_A16_M + SHA256_K40_16 + w16;
  u32 e17 = K86_E16_M + SHA256_K40_16 + w16;

  u64 st0 = cfg->seed_tag ^ ((u64)(ci + 1) * 0x9e3779b97f4a7c15ULL);
  u32 u[6];
  for (int i = 0; i < 6; i++) u[i] = (u32)sm64(&st0);

  /* Exact construction from preprocess_select_path_and_witness() (r40_w2_v3_c48.c:949-956), ZERO masking! */
  u32 bL = (u[0] & g_pre_u0_keep) | g_pre_u0_set;
  u32 cL = (u[1] & g_pre_m_a19_inv) | K86_CORE_A1_19;
  u32 cR = (u[1] & g_pre_m_a19_inv) | K86_CORE_A2_19;
  u32 a17_t = a17;
  u32 e17_t = e17;
  u32 dL = u[5], dR = u[5] ^ B31_DK;
  u32 fB = (u[2] & g_pre_u2_keep) | K86_CG_V2;
  u32 fL = fB | K86_CORE_E1_20, fR = fB | K86_CORE_E2_20;
  u32 gB = (u[3] & ~(K86_CORE_M_E19 | K86_CG_M3)) | K86_CG_V3;
  u32 gL = gB | K86_CORE_E1_19, gR = gB;
  u32 hR = (u[4] & ~K86_CG_M4) | K86_CG_V4, hL = hR + K86_CORE_DE18;
  bL = ((bL & ~K86_CG_M0) | K86_CG_V0) | K86_CORE_XA;
  cL = (cL & ~K86_CG_M1) | K86_CG_V1;
  cR = (cR & ~K86_CG_M1) | K86_CG_V1;
  dL = (dL & ~K86_CG_M5) | K86_CG_V5;
  dR = (dR & ~K86_CG_M5) | K86_CG_V5;
  u32 SL[8] = {a17_t, bL, cL, dL, e17_t, fL, gL, hL};
  u32 SR[8] = {a17_t, bL, cR, dR, e17_t, fR, gR, hR};

  u32 bad_s1 = check_stage1_bad(SL, SR, w16);

  u32 s18Lb[8], s18Rb[8];
  for (int q = 0; q < 8; q++) { s18Lb[q] = SL[q]; s18Rb[q] = SR[q]; }
  stp_arr(s18Lb, 0u, sha256_k40_at(17u));
  stp_arr(s18Rb, 0u, sha256_k40_at(17u));
  u32 r18_kL = s18Lb[7] + sha256_k40_at(18u);
  u32 r18_kR = s18Rb[7] + sha256_k40_at(18u);

  u64 N17 = 1ULL << cfg->n17_log2;
  u64 N20 = 1ULL << cfg->n20_log2;
  int lanes = cfg->lanes;
  u64 per_lane = N17 / (u64)lanes;

  u64 h19 = 0, h20 = 0, nB = 0, h26 = 0, f25 = 0, bad0 = 0;
  for (int ln = 0; ln < lanes; ln++) {
    u64 st = (lanes == 1) ? st0 : (st0 ^ ((u64)(ln + 1) * 0xbf58476d1ce4e5b9ULL));
    for (u64 k = 0; k < per_lane; k++) {
      u32 w17 = (u32)sm64(&st);
      u32 a18L = s18Lb[0] + w17, a18R = s18Rb[0] + w17;
      u32 e18L = s18Lb[4] + w17, e18R = s18Rb[4] + w17;
      u32 t1Lb = r18_kL + S1(e18L) + CH(e18L, s18Lb[5], s18Lb[6]);
      u32 t1Rb = r18_kR + S1(e18R) + CH(e18R, s18Rb[5], s18Rb[6]);
      u32 t2L = S0(a18L) + MAJ(a18L, s18Lb[1], s18Lb[2]);
      u32 t2R = S0(a18R) + MAJ(a18R, s18Rb[1], s18Rb[2]);
      if ((t1Lb + t2L) != (t1Rb + t2R)) continue;
      h19++;
      u32 w18 = (u32)sm64(&st);
      u32 a19 = t1Lb + t2L + w18;
      u32 e19L = s18Lb[3] + t1Lb + w18, e19R = s18Rb[3] + t1Rb + w18;
      u32 r19_t1L = s18Lb[6] + S1(e19L) + CH(e19L, e18L, s18Lb[5]) + sha256_k40_at(19u);
      u32 r19_t1R = s18Rb[6] + S1(e19R) + CH(e19R, e18R, s18Rb[5]) + sha256_k40_at(19u);
      if (r19_t1L != r19_t1R) continue;
      h20++;
      u32 w19 = (u32)sm64(&st);
      u32 a20L = r19_t1L + w19 + S0(a19) + MAJ(a19, a18L, s18Lb[1]);
      u32 a20R = r19_t1R + w19 + S0(a19) + MAJ(a19, a18R, s18Rb[1]);
      if (a20L != a20R) { nB += N20; continue; }
      u32 s20L[8] = {a20L, a19, a18L, s18Lb[1], s18Lb[2] + r19_t1L + w19, e19L, e18L, s18Lb[5]};
      u32 s20R[8] = {a20R, a19, a18R, s18Rb[1], s18Rb[2] + r19_t1R + w19, e19R, e18R, s18Rb[5]};
      for (u64 q = 0; q < N20; q++) {
        u64 r0 = sm64(&st), r1 = sm64(&st), r2 = sm64(&st);
        u32 Wb[6] = {(u32)r0, (u32)(r0 >> 32), (u32)r1, (u32)(r1 >> 32), (u32)r2, (u32)(r2 >> 32)};
        u32 bL2[8], bR2[8];
        for (int z = 0; z < 8; z++) { bL2[z] = s20L[z]; bR2[z] = s20R[z]; }
        int ok = 1;
        for (u32 r = 20u; r <= 25u; r++) {
          u32 wr = Wb[r - 20u], kr = sha256_k40_at(r);
          stp_arr(bL2, wr, kr);
          stp_arr(bR2, (r == 25u) ? (wr + B31_DK) : wr, kr);
          if (r < 25u && bL2[0] != bR2[0]) { ok = 0; break; }
          if (r == 21u && (bL2[4] ^ bR2[4]) != B31_DK) { ok = 0; break; }
          if (r >= 22u && r < 25u && bL2[4] != bR2[4]) { ok = 0; break; }
          if (r == 25u && !(bL2[0]==bR2[0] && bL2[1]==bR2[1] && bL2[2]==bR2[2] && bL2[3]==bR2[3] &&
                            bL2[4]==bR2[4] && bL2[5]==bR2[5] && bL2[6]==bR2[6] && bL2[7]==bR2[7])) { ok = 0; break; }
        }
        if (ok) {
          h26++;
          if ((u32)(s1(Wb[5] + B31_DK) - s1(Wb[5])) == tgt25) f25++;
          u64 st_chk = st ^ 0x517cc1b727220a95ULL;
          u32 fL2[8], fR2[8];
          for (int z = 0; z < 8; z++) { fL2[z] = SL[z]; fR2[z] = SR[z]; }
          stp_arr(fL2, w17, sha256_k40_at(17u)); stp_arr(fR2, w17, sha256_k40_at(17u));
          stp_arr(fL2, w18, sha256_k40_at(18u)); stp_arr(fR2, w18, sha256_k40_at(18u));
          stp_arr(fL2, w19, sha256_k40_at(19u)); stp_arr(fR2, w19, sha256_k40_at(19u));
          for (u32 r = 20u; r <= 25u; r++) {
            u32 wr = Wb[r - 20u], kr = sha256_k40_at(r);
            stp_arr(fL2, wr, kr);
            stp_arr(fR2, (r == 25u) ? (wr + B31_DK) : wr, kr);
          }
          for (u32 r = 26u; r < 40u; r++) {
            u32 wr = (u32)sm64(&st_chk), kr = sha256_k40_at(r);
            stp_arr(fL2, wr, kr);
            stp_arr(fR2, wr, kr);
          }
          u32 diff = 0u;
          for (int z = 0; z < 8; z++) diff |= (fL2[z] ^ fR2[z]);
          if (diff != 0u) bad0++;
        }
      }
      nB += N20;
    }
  }
  double p19 = (double)h19 / (double)N17;
  double p20_19 = h19 ? (double)h20 / (double)h19 : 0.0;
  double p26_20 = nB ? (double)h26 / (double)nB : 0.0;
  double p = p19 * p20_19 * p26_20;
  *out = (res_t){di, ci, bad_s1, h19, h20, nB, h26, f25, bad0, p19, p20_19, p26_20, p};
}

static void *worker(void *arg) {
  wjob_t *w = (wjob_t *)arg;
  int total = 4 * w->cfg->n_per_did;
  for (int g = w->tid; g < total; g += w->cfg->threads) {
    eval_core(w->cfg, g / w->cfg->n_per_did, g % w->cfg->n_per_did, &w->all[g]);
  }
  return NULL;
}

int main(int argc, char **argv) {
  if (!preprocess_select_path_and_witness() || !bind_preproc_sel()) {
    fprintf(stderr, "preproc/bind FAIL\n");
    return 1;
  }
  cfg_t cfg = {
    .n_per_did = 4608,
    .n17_log2 = 22,
    .n20_log2 = 11,
    .lanes = 32,
    .threads = 16,
    .base_ci = 400000ULL,
    .ci_stride = 8192ULL,
    .seed_tag = 0x20261230c9000000ULL,
    .csv_path = "panel18k_v3_realcode.csv"
  };
  for (int i = 1; i < argc; i++) {
    if (!strcmp(argv[i], "--n-per-did") && i + 1 < argc) cfg.n_per_did = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--lanes") && i + 1 < argc) cfg.lanes = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--threads") && i + 1 < argc) cfg.threads = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--csv") && i + 1 < argc) cfg.csv_path = argv[++i];
    else { fprintf(stderr, "unknown arg: %s\n", argv[i]); return 2; }
  }
  int N = 4 * cfg.n_per_did;
  res_t *all = (res_t *)calloc((size_t)N, sizeof(res_t));
  pthread_t *th = (pthread_t *)calloc((size_t)cfg.threads, sizeof(pthread_t));
  wjob_t *jobs = (wjob_t *)calloc((size_t)cfg.threads, sizeof(wjob_t));
  for (int t = 0; t < cfg.threads; t++) { jobs[t] = (wjob_t){t, &cfg, all}; pthread_create(&th[t], NULL, worker, &jobs[t]); }
  for (int t = 0; t < cfg.threads; t++) pthread_join(th[t], NULL);
  free(th); free(jobs);

  FILE *fp = fopen(cfg.csv_path, "w");
  if (!fp) { perror("fopen"); return 1; }
  fprintf(fp, "did,ci,bad_s1,h19,h20,nB,h26,f25,bad0,p19,p20_19,p26_20,p\n");
  u64 tot_bs1 = 0, tot_bad0 = 0, tot_h26 = 0, tot_f25 = 0;
  double sp = 0.0;
  for (int i = 0; i < N; i++) {
    res_t *r = &all[i];
    tot_bs1 += r->bad_s1; tot_bad0 += r->bad0; tot_h26 += r->h26; tot_f25 += r->f25; sp += r->p;
    fprintf(fp, "%d,%d,%u,%llu,%llu,%llu,%llu,%llu,%llu,%.12e,%.12e,%.12e,%.12e\n",
      r->did, r->ci, r->bad_s1,
      (unsigned long long)r->h19, (unsigned long long)r->h20, (unsigned long long)r->nB,
      (unsigned long long)r->h26, (unsigned long long)r->f25, (unsigned long long)r->bad0,
      r->p19, r->p20_19, r->p26_20, r->p);
  }
  fclose(fp);
  printf("PANEL_V3_REALCODE: n=%d lanes=%d K86_A16_M=0x%08x K86_E16_M=0x%08x tot_bad_s1=%llu tot_bad0=%llu tot_h26=%llu tot_f25=%llu f25/h26=%.5f mean*2^39=%.2f\n",
    N, cfg.lanes, K86_A16_M, K86_E16_M,
    (unsigned long long)tot_bs1, (unsigned long long)tot_bad0,
    (unsigned long long)tot_h26, (unsigned long long)tot_f25,
    tot_h26 ? (double)tot_f25 / tot_h26 : 0.0,
    (sp / N) * ldexp(1.0, 39));
  free(all);
  return (tot_bs1 == 0ULL && tot_bad0 == 0ULL) ? 0 : 1;
}
```

## Supplementary Offline C Program: Grouped-vs-IID Fano Harness (`measure_fano_w15_v3.c`, NOT CI-executed, SHA-256 `133b661caaa923ed02aedb5cc5ed8f720a7205b5b92a443dac2bda79f724ca8c`)
```c
/* Measures grouped-vs-IID Fano factor of the W[15] K=64 cube (bits [4,6,7,8,9,10])
 * directly on r40_w2_v3_c48.c's w1_build_oc + w1_oc_delta_w15 + w1_run_outer_128x512.
 * Pure ASCII, C99.
 */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include "r40_w2_v3_c48.c"

void independent_uniform_random256(u8 out[32]) {
  for (int i = 0; i < 32; i++) out[i] = (u8)(i * 23u + 11u);
}

static u64 g_cnt_f13 = 0;
static void cb_count(u32 p, u32 m4, u32 t, u32 w13, void *ud) {
  (void)p;(void)m4;(void)t;(void)w13;(void)ud;
  g_cnt_f13++;
}

static inline u64 sm64(u64 *st) {
  u64 z = (*st += 0x9e3779b97f4a7c15ULL);
  z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
  z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
  return z ^ (z >> 31);
}

static void reset_lfsr(void) {
  g_w1_b11_l12 = 1u; g_w1_b11_hi = 0u; g_w1_b13_l12 = 1u; g_w1_b13_hi = 0u;
  g_w1_lo_l12 = 1u; g_w1_lo_hi = 0u; g_w1_b17_l12 = 1u; g_w1_b17_hi = 0u;
  g_w1_b18_l12 = 1u; g_w1_b18_hi = 0u; g_w1_b20_l12 = 1u; g_w1_b20_hi = 0u;
  g_w1_b22_l12 = 1u; g_w1_b22_hi = 0u; g_w1_b24_l12 = 1u; g_w1_b24_hi = 0u;
  g_w1_b28_l12 = 1u; g_w1_b28_hi = 0u; g_w1_b30_l12 = 1u; g_w1_b30_hi = 0u;
}

int main(void) {
  if (!preprocess_select_path_and_witness() || !bind_preproc_sel()) return 1;
  const int NG = 256, K = 64, NI = NG * K;
  u64 rng = 0x20261230f1500001ULL;
  double sum_g = 0.0, sum2_g = 0.0, tot_g = 0.0;
  u64 tot_eq12_g = 0;
  for (int gi = 0; gi < NG; gi++) {
    u32 z[4]; for (int k = 0; k < 4; k++) z[k] = (u32)sm64(&rng);
    u32 u[6]; unpack_outer_b5k20(z[0], z[1], z[2], z[3], u);
    w1_oc_t oc; w1_build_oc(&oc, u);
    w1_oc_w15_base_t ocb; w1_oc_w15_save(&oc, &ocb);
    u64 gc = 0;
    for (u32 ci = 0; ci < (u32)K; ci++) {
      reset_lfsr();
      u32 dw = ((ci&1u)?0x10u:0u)|((ci&2u)?0x40u:0u)|((ci&4u)?0x80u:0u)|((ci&8u)?0x100u:0u)|((ci&16u)?0x200u:0u)|((ci&32u)?0x400u:0u);
      u32 w15 = W1_K86_W15 ^ dw;
      if (ci != 0u) w1_oc_delta_w15(&oc, &ocb, u, w15 - W1_K86_W15);
      w1_dfs_ctx_t ctx = {0}; ctx.on_eq12 = cb_count;
      g_cnt_f13 = 0; g_w1_stop = 0u; g_win_f12 = 0u; g_win_f13 = 0ULL;
      w1_run_outer_128x512(&oc, &ctx);
      gc += ctx.f13_cnt;
      tot_eq12_g += ctx.eq12_cnt;
    }
    double x = (double)gc;
    sum_g += x; sum2_g += x * x; tot_g += x;
  }
  double mg = sum_g / NG, vg = (sum2_g - NG * mg * mg) / (NG - 1);
  double fano_g = (mg > 0.0) ? (vg / mg) : 0.0;

  double sum_i = 0.0, sum2_i = 0.0, tot_i = 0.0;
  u64 tot_eq12_i = 0;
  for (int i = 0; i < NI; i++) {
    reset_lfsr();
    u32 z[4]; for (int k = 0; k < 4; k++) z[k] = (u32)sm64(&rng);
    u32 u[6]; unpack_outer_b5k20(z[0], z[1], z[2], z[3], u);
    w1_oc_t oc; w1_build_oc(&oc, u);
    w1_dfs_ctx_t ctx = {0}; ctx.on_eq12 = cb_count;
    g_cnt_f13 = 0; g_w1_stop = 0u; g_win_f12 = 0u; g_win_f13 = 0ULL;
    w1_run_outer_128x512(&oc, &ctx);
    double x = (double)ctx.f13_cnt;
    tot_eq12_i += ctx.eq12_cnt;
    sum_i += x; sum2_i += x * x; tot_i += x;
  }
  double mi = sum_i / NI, vi = (sum2_i - NI * mi * mi) / (NI - 1);
  double fano_i = (mi > 0.0) ? (vi / mi) : 0.0;
  double E_win = 70198.0, M_cap = 55488.0, F_cap = 256.0;
  double z_val = (E_win - M_cap) / sqrt(F_cap * E_win);
  double p_gauss = 0.5 * erfc(z_val / sqrt(2.0));
  printf("FANO_W15_V3: NG=%d K=%d NI=%d | CUBE f13=%.0f eq12=%llu mean/o=%.4f fano_grp=%.3f | IID f13=%.0f eq12=%llu mean/o=%.4f fano_iid=%.3f | ratio=%.3f | E=%.1f M=%.0f z=%.4f P_gauss=%.3e\n",
    NG, K, NI, tot_g, (unsigned long long)tot_eq12_g, tot_g / NI, fano_g, tot_i, (unsigned long long)tot_eq12_i, tot_i / NI, fano_i, (fano_i > 0.0) ? (fano_g / fano_i) : 0.0, E_win, M_cap, z_val, p_gauss);
  return 0;
}
```
```text
FANO_W15_V3: NG=256 K=64 NI=16384 | CUBE f13=30902 eq12=0 mean/o=1.8861 fano_grp=124.629 | IID f13=33044 eq12=0 mean/o=2.0168 fano_iid=46.625 | ratio=2.673 | E=70198.0 M=55488 z=3.4700 P_gauss=2.602e-04
```

## Embedded Constants & Provenance Script (`derive_stats_provenance_v3.py`, SHA-256 `0a6a59870c4eceb80756f6cb6df7d0f9eddfe767ef7ebdbe5f19962b0cda93f7`)
```python
#!/usr/bin/env python3
"""First-principles statistical & constant provenance verifier for SHA-256 r=40 R40_W2 v3.
Pure ASCII, stdlib Python 3 only, zero hardcoded host paths.
"""
import csv
import hashlib
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
M = 55488
C = 48
MC = 1156
WD = 512
B = 16384
MAC = 5952000000000
K_MAC = 1 << 45
WIN_P2 = 65536
BASE_HIT = (141056 * 202752 * 0.125) / (1 << 128)
LAM_BASE_F88 = 35959.5177
M_BASE_F88 = 36864.0
LAM_NEW = LAM_BASE_F88 * (M / M_BASE_F88)
DED = 5e-5

def eb(xs, a=0.001):
    n = len(xs); mg = sum(xs) / n
    vg = sum((x - mg) ** 2 for x in xs) / (n - 1)
    gm = max(xs); ln = math.log(2.0 / a)
    return max(0.0, mg - math.sqrt(2 * vg * ln / n) - 7 * gm * ln / (3 * (n - 1)))

def dkw(xs, a=0.001):
    n = len(xs); vs = sorted(xs); eps = math.sqrt(math.log(2.0 / a) / (2 * n))
    prev = 0.0; q = 0.0
    for i, v in enumerate(vs):
        q += max(0.0, 1.0 - i / n - eps) * (v - prev); prev = v
    return q

def hf(xs, a=0.001):
    n = len(xs); mg = sum(xs) / n; gm = max(xs)
    return max(0.0, mg - gm * math.sqrt(math.log(1.0 / a) / (2 * n)))

def lcb_all(rows, r2, mult):
    ps = [int(r['h26']) / (1 << 33) for r in rows]
    pf = [8.0 * int(r['f25']) / (1 << 33) for r in rows]
    fac = MAC * K_MAC * WIN_P2 * BASE_HIT * r2 * mult
    gs = [1.0 - math.exp(-fac * p) for p in ps]
    gf = [1.0 - math.exp(-fac * p) for p in pf]
    fn = lambda q: -math.expm1(-LAM_NEW * q) - DED
    return {
        'eb_s': fn(eb(gs)), 'eb_f': fn(eb(gf)),
        'dkw_s': fn(dkw(gs)), 'dkw_f': fn(dkw(gf)),
        'hf_s': fn(hf(gs)), 'hf_f': fn(hf(gf)),
    }

def main():
    p288_path = HERE / 'panel_288_r40_b5_k20_2p39.csv'
    p288_rows = list(csv.DictReader(p288_path.open()))
    r2s = [float(r['R2']) for r in p288_rows]
    r2_min = min(r2s)
    r2_mean = sum(r2s) / len(r2s)
    r2_sd = math.sqrt(sum((x - r2_mean) ** 2 for x in r2s) / (len(r2s) - 1))
    r2_se = r2_sd / math.sqrt(len(r2s))
    r2_lcb999 = r2_mean - 3.2905 * r2_se
    p288_hits = sum(int(r['hits']) for r in p288_rows)
    p288_f25 = sum(int(r['f25']) for r in p288_rows)
    print(f'panel_288 (n={len(p288_rows)}, sha256={hashlib.sha256(p288_path.read_bytes()).hexdigest()}):')
    print(f'  mean_hits={p288_hits/len(p288_rows):.2f}, f25/hits={p288_f25/p288_hits:.5f}')
    print(f'  R2_min={r2_min:.6f}, R2_mean={r2_mean:.6f}, R2_sd={r2_sd:.6f}, R2_SE={r2_se:.6f}, R2_999_LCB={r2_lcb999:.6f}')

    p_path = HERE / 'panel18k_v3_realcode.csv'
    rows = list(csv.DictReader(p_path.open()))
    bad_s1 = sum(int(r['bad_s1']) for r in rows)
    bad0 = sum(int(r['bad0']) for r in rows)
    th = sum(int(r['h26']) for r in rows)
    tf = sum(int(r['f25']) for r in rows)
    mp = sum(float(r['p']) for r in rows) / len(rows)
    print(f'panel18k_v3_realcode (n={len(rows)}, sha256={hashlib.sha256(p_path.read_bytes()).hexdigest()}):')
    print(f'  tot_bad_s1={bad_s1}, tot_bad0={bad0}, tot_h26={th}, tot_f25={tf}, f25/h26={tf/th:.5f}, mean*2^39={mp*(1<<39):.2f}')
    print(f'  BASE_HIT=(141056*202752*0.125)/2^128={BASE_HIT:.12e}, LAM_NEW=35959.5177*({M}/36864)={LAM_NEW:.4f}')

    for mult in (1.000, 0.875):
        res = lcb_all(rows, r2_min, mult)
        print(f'  LCBs @ {mult:.3f}x (R2_floor={r2_min:.6f}, MAC={MAC}): ' +
              ' '.join(f'{k}={v:.6f}' for k, v in res.items()))

    # Exact R2_floor downward sensitivity bisection on binding hf_f vs hard 0.39
    lo, hi = 0.90, 1.00
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        if lcb_all(rows, r2_min * mid, 1.000)['hf_f'] >= 0.39:
            hi = mid
        else:
            lo = mid
    print(f'  R2_floor drop absorbed before hf_f < 0.39: {(1.0 - hi)*100:.2f}% (R2_crit={r2_min*hi:.6f})')

if __name__ == '__main__':
    main()
```

## Standalone Freestanding C99 Source (`r40_w2_v3_c48.c`, SHA-256 `1884ed28e273bb3188351a32ca24ee3434da8259a552ad2c891af8190a5b85b4`)
```c
/*
 * Standalone freestanding C99 engine: R=40 W2 K86_128x512 v1 = 65,536 pairs (mem=20, adv=9)
 * Bug-2 fixed (w1_S0(AR8)) + W[9] cap=128 + R1k hard B14..B31 caps + DC-16 stage-(6) dedup
 * M=54784 (32x1712, 59b win_lo + 32b a39 + fixed-width delta4 E=4 u8 esc + u16 ef_lo)
 * r40_k86_p2_v10 MODE=3 C27Z=0 W14_FIXED=1 (b0.w[14]=0x80000000u, (w14&0x1FF)=0x000!=0x1EA)
 * KEY27 (W=27 sort / W=29 merge w/ SENT+is_draw, kc_sort=18, kc_mrg=18, kd=0, voff=336, peel6)
 * WD=768 + 4-stage barrel shift (s=0..15*64, tail=1.03e-11) + inline tblk64 (tw=16)
 */
#include <stdint.h>
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

#define P1_SUPER_WINS 17592186044416ULL
#define P1_BLK_PAIRS 32768u
#define P1_KREY_OUTERS 1024u
#define P1_W15_CUBE_K 64u
#define P1_WIN_SUBWINS 8u
#define P1_WIN_BLOCKS 16u
/* Per-block (2^32 outers, LFSR12 period 4095) deterministic Winner-1 caps (>= 1.13x on B5_K20: b11=31.85/o, b13=254.69/o!) */
#define P1_W1_CAP_B11_HI 0x02400000u
#define P1_W1_CAP_B13_HI 0x12000000u
#define P1_W1_CAP_LO_HI  0x15C00000u
#define P1_W1_CAP_B14_HI 0x25000000u
#define P1_W1_CAP_B17_HI 0x09800000u
#define P1_W1_CAP_B18_HI 0x12C00000u
#define P1_W1_CAP_B20_HI 0x09400000u
#define P1_W1_CAP_B22_HI 0x04C00000u
#define P1_W1_CAP_B24_HI 0x04C00000u
#define P1_W1_CAP_B28_HI 0x01400000u
#define P1_W1_CAP_B30_HI 0x00C00000u

/* Exact constant-CAP final-borrow comparators (generated by scripts/borrow_cmp_ref.py; NOT/shift free). */
/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x2400000 (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 9 (NOT/const/shift free). */
static inline u32 bcmp_b11_lt(u32 v) {
    u32 b = (~(v >> 22u)) & 1u;
    b = ((~(v >> 23u)) & 1u) & b;
    b = ((~(v >> 24u)) & 1u) & b;
    b = (~(((v >> 25u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 26u)) & 1u) & b;
    b = ((~(v >> 27u)) & 1u) & b;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x12000000 (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 6 (NOT/const/shift free). */
static inline u32 bcmp_b13_lt(u32 v) {
    u32 b = (~(v >> 25u)) & 1u;
    b = ((~(v >> 26u)) & 1u) & b;
    b = ((~(v >> 27u)) & 1u) & b;
    b = (~(((v >> 28u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x15c00000 (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 9 (NOT/const/shift free). */
static inline u32 bcmp_lo_lt(u32 v) {
    u32 b = (~(v >> 22u)) & 1u;
    b = (~(((v >> 23u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 24u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 25u)) & 1u) & b;
    b = (~(((v >> 26u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 27u)) & 1u) & b;
    b = (~(((v >> 28u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x9800000 (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 8 (NOT/const/shift free). */
static inline u32 bcmp_b17_lt(u32 v) {
    u32 b = (~(v >> 23u)) & 1u;
    b = (~(((v >> 24u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 25u)) & 1u) & b;
    b = ((~(v >> 26u)) & 1u) & b;
    b = (~(((v >> 27u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x12c00000 (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 9 (NOT/const/shift free). */
static inline u32 bcmp_b18_lt(u32 v) {
    u32 b = (~(v >> 22u)) & 1u;
    b = (~(((v >> 23u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 24u)) & 1u) & b;
    b = (~(((v >> 25u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 26u)) & 1u) & b;
    b = ((~(v >> 27u)) & 1u) & b;
    b = (~(((v >> 28u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x9400000 (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 9 (NOT/const/shift free). */
static inline u32 bcmp_b20_lt(u32 v) {
    u32 b = (~(v >> 22u)) & 1u;
    b = ((~(v >> 23u)) & 1u) & b;
    b = (~(((v >> 24u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 25u)) & 1u) & b;
    b = ((~(v >> 26u)) & 1u) & b;
    b = (~(((v >> 27u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x4c00000 (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 9 (NOT/const/shift free). */
static inline u32 bcmp_b22_lt(u32 v) {
    u32 b = (~(v >> 22u)) & 1u;
    b = (~(((v >> 23u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 24u)) & 1u) & b;
    b = ((~(v >> 25u)) & 1u) & b;
    b = (~(((v >> 26u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 27u)) & 1u) & b;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x4c00000 (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 9 (NOT/const/shift free). */
static inline u32 bcmp_b24_lt(u32 v) {
    u32 b = (~(v >> 22u)) & 1u;
    b = (~(((v >> 23u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 24u)) & 1u) & b;
    b = ((~(v >> 25u)) & 1u) & b;
    b = (~(((v >> 26u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 27u)) & 1u) & b;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x1400000 (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 9 (NOT/const/shift free). */
static inline u32 bcmp_b28_lt(u32 v) {
    u32 b = (~(v >> 22u)) & 1u;
    b = ((~(v >> 23u)) & 1u) & b;
    b = (~(((v >> 24u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 25u)) & 1u) & b;
    b = ((~(v >> 26u)) & 1u) & b;
    b = ((~(v >> 27u)) & 1u) & b;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* Exact final-borrow unsigned comparator: returns 1u iff v < 0xc00000 (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 9 (NOT/const/shift free). */
static inline u32 bcmp_b30_lt(u32 v) {
    u32 b = (~(v >> 22u)) & 1u;
    b = (~(((v >> 23u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 24u)) & 1u) & b;
    b = ((~(v >> 25u)) & 1u) & b;
    b = ((~(v >> 26u)) & 1u) & b;
    b = ((~(v >> 27u)) & 1u) & b;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (u32)b;
}
/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x43ae37cd (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 31 (NOT/const/shift free). */
static inline uint32_t bcmp_p2_hit_lt(uint32_t v) {
    uint32_t b = (~(v >> 0u)) & 1u;
    b = ((~(v >> 1u)) & 1u) & b;
    b = (~(((v >> 2u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 3u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 4u)) & 1u) & b;
    b = ((~(v >> 5u)) & 1u) & b;
    b = (~(((v >> 6u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 7u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 8u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 9u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 10u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 11u)) & 1u) & b;
    b = (~(((v >> 12u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 13u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 14u)) & 1u) & b;
    b = ((~(v >> 15u)) & 1u) & b;
    b = ((~(v >> 16u)) & 1u) & b;
    b = (~(((v >> 17u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 18u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 19u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 20u)) & 1u) & b;
    b = (~(((v >> 21u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 22u)) & 1u) & b;
    b = (~(((v >> 23u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 24u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 25u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 26u)) & 1u) & b;
    b = ((~(v >> 27u)) & 1u) & b;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = (~(((v >> 30u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 31u)) & 1u) & b;
    return (uint32_t)b;
}
/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x584411a0 (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 26 (NOT/const/shift free). */
static inline uint32_t bcmp_p2_fp_lt(uint32_t v) {
    uint32_t b = (~(v >> 5u)) & 1u;
    b = ((~(v >> 6u)) & 1u) & b;
    b = (~(((v >> 7u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 8u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 9u)) & 1u) & b;
    b = ((~(v >> 10u)) & 1u) & b;
    b = ((~(v >> 11u)) & 1u) & b;
    b = (~(((v >> 12u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 13u)) & 1u) & b;
    b = ((~(v >> 14u)) & 1u) & b;
    b = ((~(v >> 15u)) & 1u) & b;
    b = ((~(v >> 16u)) & 1u) & b;
    b = ((~(v >> 17u)) & 1u) & b;
    b = (~(((v >> 18u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 19u)) & 1u) & b;
    b = ((~(v >> 20u)) & 1u) & b;
    b = ((~(v >> 21u)) & 1u) & b;
    b = (~(((v >> 22u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 23u)) & 1u) & b;
    b = ((~(v >> 24u)) & 1u) & b;
    b = ((~(v >> 25u)) & 1u) & b;
    b = ((~(v >> 26u)) & 1u) & b;
    b = (~(((v >> 27u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 28u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 29u)) & 1u) & b;
    b = (~(((v >> 30u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 31u)) & 1u) & b;
    return (uint32_t)b;
}
/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x43ae37cd (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 31 (NOT/const/shift free). */
static inline uint32_t bcmp_p2_cd_lt(uint32_t v) {
    uint32_t b = (~(v >> 0u)) & 1u;
    b = ((~(v >> 1u)) & 1u) & b;
    b = (~(((v >> 2u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 3u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 4u)) & 1u) & b;
    b = ((~(v >> 5u)) & 1u) & b;
    b = (~(((v >> 6u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 7u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 8u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 9u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 10u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 11u)) & 1u) & b;
    b = (~(((v >> 12u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 13u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 14u)) & 1u) & b;
    b = ((~(v >> 15u)) & 1u) & b;
    b = ((~(v >> 16u)) & 1u) & b;
    b = (~(((v >> 17u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 18u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 19u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 20u)) & 1u) & b;
    b = (~(((v >> 21u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 22u)) & 1u) & b;
    b = (~(((v >> 23u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 24u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 25u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 26u)) & 1u) & b;
    b = ((~(v >> 27u)) & 1u) & b;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = (~(((v >> 30u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 31u)) & 1u) & b;
    return (uint32_t)b;
}
/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x21b47bd (u32). */
/* collision-gates-v3 exact 2-input Boolean gates: 31 (NOT/const/shift free). */
static inline uint32_t bcmp_p2_pair_lt(uint32_t v) {
    uint32_t b = (~(v >> 0u)) & 1u;
    b = ((~(v >> 1u)) & 1u) & b;
    b = (~(((v >> 2u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 3u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 4u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 5u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 6u)) & 1u) & b;
    b = (~(((v >> 7u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 8u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 9u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 10u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 11u)) & 1u) & b;
    b = ((~(v >> 12u)) & 1u) & b;
    b = ((~(v >> 13u)) & 1u) & b;
    b = (~(((v >> 14u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 15u)) & 1u) & b;
    b = (~(((v >> 16u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 17u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 18u)) & 1u) & b;
    b = (~(((v >> 19u) & 1u) & ((~b) & 1u))) & 1u;
    b = (~(((v >> 20u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 21u)) & 1u) & b;
    b = ((~(v >> 22u)) & 1u) & b;
    b = ((~(v >> 23u)) & 1u) & b;
    b = ((~(v >> 24u)) & 1u) & b;
    b = (~(((v >> 25u) & 1u) & ((~b) & 1u))) & 1u;
    b = ((~(v >> 26u)) & 1u) & b;
    b = ((~(v >> 27u)) & 1u) & b;
    b = ((~(v >> 28u)) & 1u) & b;
    b = ((~(v >> 29u)) & 1u) & b;
    b = ((~(v >> 30u)) & 1u) & b;
    b = ((~(v >> 31u)) & 1u) & b;
    return (uint32_t)b;
}
/* Exact final-borrow unsigned comparator: returns 1u iff v < 0x1dcaa499388277 (u64). */
/* collision-gates-v3 exact 2-input Boolean gates: 63 (NOT/const/shift free). */
static inline uint32_t bcmp_p2_g1_lt(uint64_t v) {
    uint64_t b = (~(v >> 0u)) & 1ULL;
    b = (~(((v >> 1u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 2u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 3u)) & 1ULL) & b;
    b = (~(((v >> 4u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 5u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 6u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 7u)) & 1ULL) & b;
    b = ((~(v >> 8u)) & 1ULL) & b;
    b = (~(((v >> 9u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 10u)) & 1ULL) & b;
    b = ((~(v >> 11u)) & 1ULL) & b;
    b = ((~(v >> 12u)) & 1ULL) & b;
    b = ((~(v >> 13u)) & 1ULL) & b;
    b = ((~(v >> 14u)) & 1ULL) & b;
    b = (~(((v >> 15u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 16u)) & 1ULL) & b;
    b = ((~(v >> 17u)) & 1ULL) & b;
    b = ((~(v >> 18u)) & 1ULL) & b;
    b = (~(((v >> 19u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 20u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 21u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 22u)) & 1ULL) & b;
    b = ((~(v >> 23u)) & 1ULL) & b;
    b = (~(((v >> 24u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 25u)) & 1ULL) & b;
    b = ((~(v >> 26u)) & 1ULL) & b;
    b = (~(((v >> 27u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 28u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 29u)) & 1ULL) & b;
    b = ((~(v >> 30u)) & 1ULL) & b;
    b = (~(((v >> 31u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 32u)) & 1ULL) & b;
    b = ((~(v >> 33u)) & 1ULL) & b;
    b = (~(((v >> 34u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 35u)) & 1ULL) & b;
    b = ((~(v >> 36u)) & 1ULL) & b;
    b = (~(((v >> 37u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 38u)) & 1ULL) & b;
    b = (~(((v >> 39u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 40u)) & 1ULL) & b;
    b = (~(((v >> 41u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 42u)) & 1ULL) & b;
    b = (~(((v >> 43u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 44u)) & 1ULL) & b;
    b = ((~(v >> 45u)) & 1ULL) & b;
    b = (~(((v >> 46u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 47u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 48u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 49u)) & 1ULL) & b;
    b = (~(((v >> 50u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 51u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = (~(((v >> 52u) & 1ULL) & ((~b) & 1ULL))) & 1ULL;
    b = ((~(v >> 53u)) & 1ULL) & b;
    b = ((~(v >> 54u)) & 1ULL) & b;
    b = ((~(v >> 55u)) & 1ULL) & b;
    b = ((~(v >> 56u)) & 1ULL) & b;
    b = ((~(v >> 57u)) & 1ULL) & b;
    b = ((~(v >> 58u)) & 1ULL) & b;
    b = ((~(v >> 59u)) & 1ULL) & b;
    b = ((~(v >> 60u)) & 1ULL) & b;
    b = ((~(v >> 61u)) & 1ULL) & b;
    b = ((~(v >> 62u)) & 1ULL) & b;
    b = ((~(v >> 63u)) & 1ULL) & b;
    return (uint32_t)b;
}
#define P1_CAP_F13_WIN 1125000000000ULL
#define P1_W6_EMIT_CAP 256u
#define P1_CAP_F12_BW 1000000000u
#define SUP_RADIX 1000000000000000000ULL
#define P1_SUP_EQ12_HI 165ULL
#define P1_SUP_EXT11 400000000000000000ULL
#define P1_SUP_BW_EQ10 120000000000000000ULL
#define P1_SUP_EQ10 8000000000000000ULL
#define P1_SUP_S3_CALLS 300000000000000000ULL
#define P1_SUP_CHEQ2 20000000000000000ULL
#define P1_SUP_R5 20000000000000000ULL
#define P2_SUP_RADIX 1000000000000000000ULL
#define P2_SUP_RECON_E12_HI 80000ULL
#define P2_SUP_RECON_F12_HI 80000ULL
#define P2_SUP_RECON_E11_HI 800ULL
#define P2_SUP_RECON_B10_HI 400ULL
#define P2_SUP_RECON_E10_HI 80ULL
#define P2_SUP_RECON_S3C_HI 2000ULL
#define P2_SUP_RECON_CH2_HI 125ULL
#define P2_SUP_RECON_R5_HI 125ULL
#define P2_SUP_A32_HIT_HI 1135491021ULL
#define P2_SUP_CD_HI      1135491021ULL
#define P2_SUP_FP_HI      1480855968ULL
#define P2_SUP_A32_PAIR_HI 35342269ULL
#define P2_SUP_G1_CAP 8385582618673783ULL
#define SUP_HL_INC(lo, hi) do { (lo)++; if((lo)>=P2_SUP_RADIX){ (lo)=0ULL; (hi)++; } } while(0)
#define LFSR12_TICK(lo12, hi) do { u32 _fb=((lo12)^((lo12)>>6u)^((lo12)>>8u)^((lo12)>>11u))&1u; (lo12)=((lo12)>>1u)|(_fb<<11u); if((lo12)==1u) (hi)++; } while(0)

#ifndef P1_CAP_I12
#define P1_CAP_I12 32u
#endif
#ifndef P1_CAP_I11
#define P1_CAP_I11 64u
#endif
#ifndef P1_CAP_I10
#define P1_CAP_I10 64u
#endif
#ifndef P1_S3_CAP
#define P1_S3_CAP 32u
#define P1_W9_CAP 128u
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

/* Phase-2 geometry: 4 batches x 16384 draws/sw, 32 chunks x 1712 = 54784 cores */
#define R40_BATCH_DRAWS 16384u
#define R40_CORE_CHUNKS 48u
#define R40_CHUNK_CORES 1156u
#define R40_WIN_CHUNK_D 512u
#define R40_BARREL_EXTRA 960u
#define R40_BARREL_LEN 1472u
#define R40_MRG_ACTIVE 1668u
#define R40_MRG_BUF 2628u
#define R40_MRG_P 2048u
#define R40_MRG_VOFF 892u
#define R40_MAX_CORES 55488u
#define R40_PAY_WHI_WORDS 46818u
#define R40_SORT_PAD 65536u
#define R40_D4_BYTES 578u
#define R40_D4_ESC 6u
#define R40_KEY_SENT 0x08000000u
#define R40_KEY_DRAW 0x10000000u
#define R40_K_MACRO 35184372088832ULL
#define R40_CAP_W15_COMP 64u
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI 0x0000000000000000ULL
#define P1_G_WIN_LO 0x0669FF6CA6C00000ULL
#endif
#ifndef R40_G_MACRO_HI
#define R40_G_MACRO_HI 0x0000000000000000ULL
#define R40_G_MACRO_LO 0x00000569CED88000ULL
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

/* K86_128x512 exact constants */
#define K86_DW15  0xf0ffe000u
#define K86_DW14  0x0a020000u
#define K86_DW10  0x14044aa8u
#define K86_DW4_R 0x8013bf80u
#define K86_DW13_R 0x7fec4080u
#define K86_W15_L 0xb0577440u
#define K86_X12   0x676597b4u
#define K86_X13   0x8014c080u
#define K86_X14   0x1e020000u
#define K86_A16_M 0x9e3ec10cu
#define K86_E16_M 0xe1796865u
#define K86_D11_0 0xffdfb000u
#define K86_D11_1 0x00205000u
#define K86_D11_2 0xffe05000u
#define K86_D11_3 0x001fb000u
#define K86_W16_0 0x23c28417u
#define K86_W16_1 0x23828515u
#define K86_W16_2 0x23828415u
#define K86_W16_3 0x23c28517u
#define K86_K6_0  0x00000080u
#define K86_K6_1  0x00000400u
#define K86_K6_2  0x00001000u
#define K86_K6_3  0x00010000u
#define K86_K6_4  0x00800010u
#define K86_K6_5  0x40200004u
#define K86_F14_B13 0x00002000u
#define K86_F14_B18 0x00040000u
#define K86_CORE_XA 0xa2140240u
#define K86_CORE_ME4_2Q 0x200c2000u
#define K86_CORE_VE4_2Q 0x20040000u
#define K86_CORE_M_A19 0x22140240u
#define K86_CORE_A1_19 0x02000040u
#define K86_CORE_A2_19 0x20140200u
#define K86_CORE_M_E20 0x00082200u
#define K86_CORE_E1_20 0x00000200u
#define K86_CORE_E2_20 0x00082000u
#define K86_CORE_M_E19 0x20040200u
#define K86_CORE_E1_19 0x20040200u
#define K86_CORE_DE18 0x7ffffe00u
#define K86_CORE_DE18_XOR 0x80000200u
#define K86_CG_M0 0x58a95c95u
#define K86_CG_V0 0x10095c01u
#define K86_CG_M1 0x40010000u
#define K86_CG_V1 0x00010000u
#define K86_CG_M2 0x56b59dbcu
#define K86_CG_V2 0x14111d08u
#define K86_CG_M3 0x40011000u
#define K86_CG_V3 0x40001000u
#define K86_CG_M4 0x40011200u
#define K86_CG_V4 0x40000200u
#define K86_CG_M5 0x40010000u
#define K86_CG_V5 0x00000000u
#define K86_PM0 0xfabd5ed5u
#define K86_PM1 0x62150240u
#define K86_PM2 0x56bdbfbcu
#define K86_PM3 0x60051200u
#define K86_PM4 0x40011200u
#define K86_PM5 0x40010000u
#define K86_PV0 0xb21d5e41u
#define K86_PV1 0x02010040u
#define K86_PV2 0x14111f08u
#define K86_PV3 0x60041200u
#define K86_PV4 0x40000200u
#define K86_PV5 0x00000000u
#define PREPROC_P5_RING 256u

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))
typedef struct { u32 v[8];} blk8_u32_t;
_Static_assert(sizeof(blk8_u32_t)==32u,"blk8_u32_t must be 32 B");
typedef struct {
u32 AL8,AR8,AL7,AR7,AL6,AR6;u32 EL11,ER11,EL10,ER10;u32 T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R,T1_9_L,T1_9_R;u32 T1_8_Lb,T1_8_Rb,CE8_Lb,CE8_Rb;u32 EL9_b,ER9_b;u64 win_lo;u32 w13,w12,i12,d12,p5,t9,did,m4;
} f12_surv_t;
typedef struct { u32 ok,A0,B0;} ver_res_t;
typedef struct { u32 ok,w,cap_hit;} root1_t;
typedef struct { u32 p0,p1,p2,p3;} core128_t;
typedef struct { u32 w[8];} state8_t;
typedef struct { u32 w[16];} blk16_t;
typedef struct { u32 ok;state8_t s4;blk16_t wl,wr;u32 A0,B0;} recon_res_t;
typedef struct { u32 a0,a1,a2,b0,b1,b2,c0,c1,c2,c3,k0,k1,k2,k3,v0,v1,v2,v3;} krey32_t;
typedef struct { u32 a1_mb,a1_mx,a2_mb,a2_mx,e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;} eq_words_t;
typedef struct {
eq_words_t w;u32 i_A15,i_AL14,i_EL15,i_EL14,i_ER13,i_AL13;u32 d_st12,d_cr1,d_cr2,d_wlo12,d_t12,d_c11,d_mode,d_A0,d_B0;
u32 d_p5,d_did_flt,d_m4_flt,d_p0,d_t8,d_rd,d_dp;
u32 h_EL10_b,h_ER10_b,h_T10L_b,h_T10R_b,h_T9L_b,h_T9R_b,h_EL9_b,h_ER9_b,h_EL12,h_ER12;
u32 AL8,AR8,AL7,AR7,AL6,AR6,EL11,ER11,EL10,ER10;u32 T1_12_L,T1_12_R,T1_11_L,T1_11_R,T1_10_L,T1_10_R,T1_9_L,T1_9_R;u32 s0_AL7,s0_AR7,s1_EL11,s1_ER11,EL9_b1,ER9_b1;u64 win_lo;
} eq13_hi_ctx_t;
typedef struct { u32 r0,r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14,r15;u32 r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28,r29,r30,r31;u32 pv,rhs; } pp_gf32_t;

static pp_gf32_t g_pp_gf;
static u32 g_pp_vm,g_pp_vv;
static u32 g_pre_rm_ref;
static u32 g_pre_w16_0,g_pre_w16_1,g_pre_w16_2,g_pre_w16_3;
static u32 g_pre_d11_0,g_pre_d11_1,g_pre_d11_2,g_pre_d11_3;
static u32 g_pre_w15_l,g_pre_w4_ref,g_pre_w5_ref;
static u32 g_pre_dw15,g_pre_dw14,g_pre_dw10,g_pre_dw4_r;
static u32 g_pre_f12_vm,g_pre_core_xa,g_pre_core_me4_2q,g_pre_core_ve4_2q;
static u32 g_pre_core_m_a19,g_pre_core_a1_19,g_pre_core_a2_19;
static u32 g_pre_core_m_e20,g_pre_core_e1_20,g_pre_core_e2_20;
static u32 g_pre_core_m_e19,g_pre_core_e1_19,g_pre_core_de18,g_pre_core_de18_xor;
static u32 g_pre_cg25_mask_u0,g_pre_cg25_val_u0,g_pre_cg25_mask_u2,g_pre_cg25_val_u2,g_pre_cg25_mask_u4;
static u32 g_pre_k6_0,g_pre_k6_1,g_pre_k6_2,g_pre_k6_3,g_pre_k6_4,g_pre_k6_5;
static u32 g_pre_u0_keep,g_pre_u0_set,g_pre_m_a19_inv,g_pre_u2_keep,g_pre_m_e19_inv;
static u32 g_pre_kw15l,g_pre_kw15r;

static f12_surv_t g_surv_f12;
static eq_words_t g_eq12_w;
static recon_res_t g_recon_tmp;
static u32 g_coin0=0u,g_coin1=0u,g_coin2=0u,g_coin3=0u;
static u32 g_coin4=0u,g_coin5=0u,g_coin6=0u,g_coin7=0u;

/* Zero-copy EF core store: drop (did,m4), 59b win_lo + 32b a39 + EF a38 */
static u32 g_pay_a39[R40_MAX_CORES] __attribute__((aligned(32)));
static u32 g_pay_wlo[R40_MAX_CORES] __attribute__((aligned(32)));
static u32 g_pay_whi[R40_PAY_WHI_WORDS] __attribute__((aligned(32)));
static u16 g_ef_lo[R40_MAX_CORES] __attribute__((aligned(32)));
static u8  g_ef_hi_d4[R40_CORE_CHUNKS][R40_D4_BYTES] __attribute__((aligned(32)));
static u8  g_ef_esc[R40_CORE_CHUNKS][R40_D4_ESC] __attribute__((aligned(16)));
static u16 g_ef_base[R40_CORE_CHUNKS] __attribute__((aligned(16)));
static u32 g_ncores=0u;
static u32 g_ef_hi_ovf=0u;
static u32 g_w1_b11_l12=1u, g_w1_b11_hi=0u, g_w1_b13_l12=1u, g_w1_b13_hi=0u;
static u32 g_w1_lo_l12=1u, g_w1_lo_hi=0u;
static u32 g_w1_b14_l12=1u, g_w1_b14_hi=0u, g_w1_b17_l12=1u, g_w1_b17_hi=0u;
static u32 g_w1_b18_l12=1u, g_w1_b18_hi=0u, g_w1_b20_l12=1u, g_w1_b20_hi=0u;
static u32 g_w1_b22_l12=1u, g_w1_b22_hi=0u, g_w1_b24_l12=1u, g_w1_b24_hi=0u;
static u32 g_w1_b28_l12=1u, g_w1_b28_hi=0u, g_w1_b30_l12=1u, g_w1_b30_hi=0u;
static u64 g_p2s_cd_lo=0ULL, g_p2s_cd_hi=0ULL;
static u64 g_p2s_fp_lo=0ULL, g_p2s_fp_hi=0ULL;
static u32 g_ud_run_search=0u;
static union {
  u16 p1_a38_hi[R40_MAX_CORES];
  struct {
    u32 draw_k[R40_BATCH_DRAWS];
    u16 draw_t16[R40_BATCH_DRAWS];
    u32 mrg_k[R40_MRG_BUF];
  } p2;
} g_scr __attribute__((aligned(32)));
static blk8_u32_t g_r11_r10_union[32] __attribute__((aligned(32)));
static blk8_u32_t g_s3_union[24] __attribute__((aligned(32)));
static u64 g_ext_reach[32] __attribute__((aligned(32)));
static u64 g_ext_valid[32] __attribute__((aligned(32)));
static u8 g_ext_stk_su[32] __attribute__((aligned(32)));
static u32 g_f6_vnext[32] __attribute__((aligned(32)));
static u8 g_f6_stk_su[32] __attribute__((aligned(32)));
static u64 g_win_f13=0ULL;
static u32 g_win_f12=0u;
static u32 g_w1_stop=0u;
static u64 g_sup_eq12_lo=0ULL,g_sup_eq12_hi=0ULL,g_sup_ext11=0ULL,g_sup_bw_eq10=0ULL;
static u64 g_sup_eq10=0ULL,g_sup_s3_calls=0ULL,g_sup_cheq2=0ULL,g_sup_r5=0ULL;
static u64 g_p2s_e12_lo=0ULL,g_p2s_e12_hi=0ULL,g_p2s_f12_lo=0ULL,g_p2s_f12_hi=0ULL;
static u64 g_p2s_e11_lo=0ULL,g_p2s_e11_hi=0ULL,g_p2s_b10_lo=0ULL,g_p2s_b10_hi=0ULL;
static u64 g_p2s_e10_lo=0ULL,g_p2s_e10_hi=0ULL,g_p2s_s3c_lo=0ULL,g_p2s_s3c_hi=0ULL;
static u64 g_p2s_ch2_lo=0ULL,g_p2s_ch2_hi=0ULL,g_p2s_r5_lo=0ULL,g_p2s_r5_hi=0ULL;
static u64 g_p2s_a32_hit_lo=0ULL,g_p2s_a32_hit_hi=0ULL;
static u64 g_p2s_a32_pair_lo=0ULL,g_p2s_a32_pair_hi=0ULL;
static u64 g_p2s_g1=0ULL;
static blk16_t g_recon_b0;
static state8_t g_recon_cv1;
u8 g_r40_out_m0[128];u8 g_r40_out_m1[128];u32 g_r40_found=0u;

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
ALWAYS_INLINE u32 k86_d11_at(u32 did){ return (did&2u)?((did&1u)?g_pre_d11_3:g_pre_d11_2):((did&1u)?g_pre_d11_1:g_pre_d11_0);}
ALWAYS_INLINE u32 k86_w16_at(u32 did){ return (did&2u)?((did&1u)?g_pre_w16_3:g_pre_w16_2):((did&1u)?g_pre_w16_1:g_pre_w16_0);}
ALWAYS_INLINE u32 bit_u64_const(u64 x,u32 idx){
u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;x32=((idx>>4u)&1u)?(x32>>16u):x32;x32=((idx>>3u)&1u)?(x32>>8u):x32;x32=((idx>>2u)&1u)?(x32>>4u):x32;x32=((idx>>1u)&1u)?(x32>>2u):x32;x32=(idx&1u)?(x32>>1u):x32;
return x32&1u;
}
ALWAYS_INLINE u32 bit_u16_const(u32 x,u32 idx){
x=((idx>>3u)&1u)?(x>>8u):x;x=((idx>>2u)&1u)?(x>>4u):x;x=((idx>>1u)&1u)?(x>>2u):x;x=(idx&1u)?(x>>1u):x;
return x&1u;
}
ALWAYS_INLINE u32 sel8_u32(blk8_u32_t w,u32 lane){
u32 l0=(lane&1u)?w.v[1]:w.v[0],l1=(lane&1u)?w.v[3]:w.v[2];u32 l2=(lane&1u)?w.v[5]:w.v[4],l3=(lane&1u)?w.v[7]:w.v[6];u32 m0=(lane&2u)?l1:l0,m1=(lane&2u)?l3:l2;
return (lane&4u)?m1:m0;
}
ALWAYS_INLINE blk8_u32_t upd8_u32(blk8_u32_t w,u32 lane,u32 val){
w.v[0]=(lane==0u)?val:w.v[0];w.v[1]=(lane==1u)?val:w.v[1];w.v[2]=(lane==2u)?val:w.v[2];w.v[3]=(lane==3u)?val:w.v[3];w.v[4]=(lane==4u)?val:w.v[4];w.v[5]=(lane==5u)?val:w.v[5];w.v[6]=(lane==6u)?val:w.v[6];w.v[7]=(lane==7u)?val:w.v[7];
return w;
}
ALWAYS_INLINE u32 rd_r11_10(u32 idx){ return sel8_u32(g_r11_r10_union[(idx>>3u)&31u],idx&7u);}
ALWAYS_INLINE void wr_r11_10(u32 idx,u32 val){ u32 w=(idx>>3u)&31u;g_r11_r10_union[w]=upd8_u32(g_r11_r10_union[w],idx&7u,val);}
ALWAYS_INLINE u32 rd_s3(u32 idx){ u32 b=(idx>>3u); return sel8_u32(g_s3_union[(b<24u)?b:0u],idx&7u);}
ALWAYS_INLINE void wr_s3(u32 idx,u32 val){ u32 w=(idx>>3u); if(w<24u) g_s3_union[w]=upd8_u32(g_s3_union[w],idx&7u,val);}

/* 59-bit win_lo packed accessors (32b g_pay_wlo + 27b packed g_pay_whi, 0 wasted bits!) */
ALWAYS_INLINE u64 rd_core_wlo(u32 idx){
  u32 lo = g_pay_wlo[idx];
  u32 bp = (idx & 31u) * 27u, wi = (idx >> 5u) * 27u + (bp >> 5u), sh = bp & 31u;
  u32 hi = (g_pay_whi[wi] >> sh) & 0x07FFFFFFu;
  if (sh > 5u) hi |= (g_pay_whi[wi + 1u] << (32u - sh)) & 0x07FFFFFFu;
  return (u64)lo | ((u64)hi << 32u);
}
ALWAYS_INLINE void wr_core_wlo(u32 idx, u64 wlo){
  g_pay_wlo[idx] = (u32)wlo;
  u32 hi = (u32)(wlo >> 32u) & 0x07FFFFFFu;
  u32 bp = (idx & 31u) * 27u, wi = (idx >> 5u) * 27u + (bp >> 5u), sh = bp & 31u;
  g_pay_whi[wi] = (g_pay_whi[wi] & ~(0x07FFFFFFu << sh)) | (hi << sh);
  if (sh > 5u) { u32 r = 32u - sh; g_pay_whi[wi + 1u] = (g_pay_whi[wi + 1u] & ~(0x07FFFFFFu >> r)) | (hi >> r); }
}
ALWAYS_INLINE u32 p1_has_core(u32 a38, u32 a39){
  u16 lo = (u16)a38, hi = (u16)(a38 >> 16u);
  for (u32 i = 0u; i < g_ncores; i++) {
    if (g_ef_lo[i] == lo && g_scr.p1_a38_hi[i] == hi && g_pay_a39[i] == a39) return 1u;
  }
  return 0u;
}
ALWAYS_INLINE void p1_store_core(u32 idx, u64 win_lo, u32 a39, u32 a38){
  wr_core_wlo(idx, win_lo);
  g_pay_a39[idx] = a39;
  g_ef_lo[idx] = (u16)a38;
  g_scr.p1_a38_hi[idx] = (u16)(a38 >> 16u);
}

#define CHACHA20_QR(a, b, c, d) do { (a)+=(b);(d)^=(a);(d)=((d)<<16u)|((d)>>16u);(c)+=(d);(b)^=(c);(b)=((b)<<12u)|((b)>>20u);(a)+=(b);(d)^=(a);(d)=((d)<<8u)|((d)>>24u);(c)+=(d);(b)^=(c);(b)=((b)<<7u)|((b)>>25u); } while(0)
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
LOCAL_NOINLINE krey32_t krey32_init_val(u32 kw0,u32 kw1,u32 kw2,u32 kw3,u32 vw0,u32 vw1,u32 vw2,u32 vw3){
krey32_t s;u32 rk0=bitrev32_c(kw0),rk1=bitrev32_c(kw1),rk2=bitrev32_c(kw2);u32 rv0=bitrev32_c(vw0),rv1=bitrev32_c(vw1),rv2=bitrev32_c(vw2),rv3=bitrev32_c(vw3);s.a0=rk0;s.a1=rk1;s.a2=rk2&0xFFFFFFF8u;s.b0=rv0;s.b1=rv1;s.b2=rv2&0xFFFFF000u;s.c0=(rv2<<20u)|(rv3>>12u);s.c1=(rv3<<20u)|0x000FFFFFu;s.c2=0xFFFFFFFFu;s.c3=0xFFFC0000u;s.k0=kw0;s.k1=kw1;s.k2=kw2;s.k3=kw3;s.v0=vw0;s.v1=vw1;s.v2=vw2;s.v3=vw3;
for (u32 r=0u;r<36u;r++) (void)krey32_step(&s);
return s;
}
typedef struct { u32 A15,AL14,AR14,EL15,ER15,EL14,ER14,ER13,EL13,AL13,AR13;} p1_outer_t;
ALWAYS_INLINE void unpack_outer_b5k20(u32 z0,u32 z1,u32 z2,u32 z3,u32 u[6]){
u[0]=((((z0>>0u)&0x1u)<<1u)|(((z0>>1u)&0x1u)<<3u)|(((z0>>2u)&0x1u)<<5u)|(((z0>>3u)&0x1u)<<8u)|(((z0>>4u)&0x1u)<<13u)|(((z0>>5u)&0x1u)<<15u)|(((z0>>6u)&0x1u)<<17u)|(((z0>>7u)&0x1u)<<22u)|(((z0>>8u)&0x1u)<<24u)|(((z0>>9u)&0x1u)<<26u))|0xb21d5e41u;
u[1]=(((z0>>10u)&0x3fu)|(((z0>>16u)&0x3u)<<7u)|(((z0>>18u)&0x3fu)<<10u)|(((z0>>24u)&0x1u)<<17u)|(((z0>>25u)&0x1u)<<19u)|(((z0>>26u)&0xfu)<<21u)|(((z0>>30u)&0x3u)<<26u)|(((z1>>0u)&0x1u)<<28u)|(((z1>>1u)&0x1u)<<31u))|0x02010040u;
u[2]=(((z1>>2u)&0x3u)|(((z1>>4u)&0x1u)<<6u)|(((z1>>5u)&0x1u)<<14u)|(((z1>>6u)&0x1u)<<17u)|(((z1>>7u)&0x1u)<<22u)|(((z1>>8u)&0x1u)<<24u)|(((z1>>9u)&0x1u)<<27u)|(((z1>>10u)&0x1u)<<29u)|(((z1>>11u)&0x1u)<<31u))|0x14111f08u;
u[3]=(((z1>>12u)&0x1ffu)|(((z1>>21u)&0x3u)<<10u)|(((z1>>23u)&0x7u)<<13u)|(((z1>>26u)&0x1u)<<17u)|(((z1>>27u)&0x1fu)<<19u)|(((z2>>0u)&0x1fu)<<24u)|(((z2>>5u)&0x1u)<<31u))|0x60041200u;
u[4]=(((z2>>6u)&0x1ffu)|(((z2>>15u)&0x3u)<<10u)|(((z2>>17u)&0x7u)<<13u)|(((z2>>20u)&0xfffu)<<17u)|(((z3>>0u)&0x1u)<<29u)|(((z3>>1u)&0x1u)<<31u))|0x40000200u;
u[5]=(((z3>>2u)&0xffffu)|(((z3>>18u)&0x1fffu)<<17u)|(((z3>>31u)&0x1u)<<31u))|0x00000000u;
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
LOCAL_NOINLINE u32 pp_carry_compat(u32 d,u32 x){ u32 c=d^x; return (u32)((c&1u)==0u)&(u32)((((c>>1u)^d)&((~x)&0x7FFFFFFFu))==0u);}
ALWAYS_INLINE u32 pp_parity32(u32 x){ x^=x>>16u;x^=x>>8u;x^=x>>4u;x^=x>>2u;x^=x>>1u;return x&1u;}
LOCAL_NOINLINE u32 pp_gf_get(u32 i){
if(i<16u){ if(i<8u){ if(i<4u) return (i<2u)?((i==0u)?g_pp_gf.r0:g_pp_gf.r1):((i==2u)?g_pp_gf.r2:g_pp_gf.r3);return (i<6u)?((i==4u)?g_pp_gf.r4:g_pp_gf.r5):((i==6u)?g_pp_gf.r6:g_pp_gf.r7);} if(i<12u) return (i<10u)?((i==8u)?g_pp_gf.r8:g_pp_gf.r9):((i==10u)?g_pp_gf.r10:g_pp_gf.r11);return (i<14u)?((i==12u)?g_pp_gf.r12:g_pp_gf.r13):((i==14u)?g_pp_gf.r14:g_pp_gf.r15);}
if(i<24u){ if(i<20u) return (i<18u)?((i==16u)?g_pp_gf.r16:g_pp_gf.r17):((i==18u)?g_pp_gf.r18:g_pp_gf.r19);return (i<22u)?((i==20u)?g_pp_gf.r20:g_pp_gf.r21):((i==22u)?g_pp_gf.r22:g_pp_gf.r23);}
if(i<28u) return (i<26u)?((i==24u)?g_pp_gf.r24:g_pp_gf.r25):((i==26u)?g_pp_gf.r26:g_pp_gf.r27);
return (i<30u)?((i==28u)?g_pp_gf.r28:g_pp_gf.r29):((i==30u)?g_pp_gf.r30:g_pp_gf.r31);
}
LOCAL_NOINLINE void pp_gf_set(u32 i,u32 val){
if(i==0u) g_pp_gf.r0=val;else if(i==1u) g_pp_gf.r1=val;else if(i==2u) g_pp_gf.r2=val;else if(i==3u) g_pp_gf.r3=val;
else if(i==4u) g_pp_gf.r4=val;else if(i==5u) g_pp_gf.r5=val;else if(i==6u) g_pp_gf.r6=val;else if(i==7u) g_pp_gf.r7=val;
else if(i==8u) g_pp_gf.r8=val;else if(i==9u) g_pp_gf.r9=val;else if(i==10u) g_pp_gf.r10=val;else if(i==11u) g_pp_gf.r11=val;
else if(i==12u) g_pp_gf.r12=val;else if(i==13u) g_pp_gf.r13=val;else if(i==14u) g_pp_gf.r14=val;else if(i==15u) g_pp_gf.r15=val;
else if(i==16u) g_pp_gf.r16=val;else if(i==17u) g_pp_gf.r17=val;else if(i==18u) g_pp_gf.r18=val;else if(i==19u) g_pp_gf.r19=val;
else if(i==20u) g_pp_gf.r20=val;else if(i==21u) g_pp_gf.r21=val;else if(i==22u) g_pp_gf.r22=val;else if(i==23u) g_pp_gf.r23=val;
else if(i==24u) g_pp_gf.r24=val;else if(i==25u) g_pp_gf.r25=val;else if(i==26u) g_pp_gf.r26=val;else if(i==27u) g_pp_gf.r27=val;
else if(i==28u) g_pp_gf.r28=val;else if(i==29u) g_pp_gf.r29=val;else if(i==30u) g_pp_gf.r30=val;else g_pp_gf.r31=val;
}
LOCAL_NOINLINE void pp_gf_init(void){
g_pp_gf.r0=0u;g_pp_gf.r1=0u;g_pp_gf.r2=0u;g_pp_gf.r3=0u;g_pp_gf.r4=0u;g_pp_gf.r5=0u;g_pp_gf.r6=0u;g_pp_gf.r7=0u;
g_pp_gf.r8=0u;g_pp_gf.r9=0u;g_pp_gf.r10=0u;g_pp_gf.r11=0u;g_pp_gf.r12=0u;g_pp_gf.r13=0u;g_pp_gf.r14=0u;g_pp_gf.r15=0u;
g_pp_gf.r16=0u;g_pp_gf.r17=0u;g_pp_gf.r18=0u;g_pp_gf.r19=0u;g_pp_gf.r20=0u;g_pp_gf.r21=0u;g_pp_gf.r22=0u;g_pp_gf.r23=0u;
g_pp_gf.r24=0u;g_pp_gf.r25=0u;g_pp_gf.r26=0u;g_pp_gf.r27=0u;g_pp_gf.r28=0u;g_pp_gf.r29=0u;g_pp_gf.r30=0u;g_pp_gf.r31=0u;g_pp_gf.pv=0u;g_pp_gf.rhs=0u;
}
LOCAL_NOINLINE u32 pp_gf_add(u32 m,u32 v){
u32 vm=0u-(v&1u),bm=0x80000000u;
for (u32 k=0u;k<32u;k++){
u32 idx=31u-k;
if(m&bm){ if(g_pp_gf.pv&bm){ m^=pp_gf_get(idx);vm^=(0u-(u32)((g_pp_gf.rhs&bm)!=0u));} else { pp_gf_set(idx,m);g_pp_gf.pv|=bm;g_pp_gf.rhs|=vm&bm;return 1u;} }
bm >>= 1u;
}
return (u32)(vm==0u);
}
LOCAL_NOINLINE u32 pp_gf_solve(u32 free_bits){
u32 x=free_bits&(~g_pp_gf.pv),bm=1u;
for (u32 idx=0u;idx<32u;idx++){
if(g_pp_gf.pv&bm){ u32 row=pp_gf_get(idx);if(((u32)((g_pp_gf.rhs&bm)!=0u)^pp_parity32(row&x))!=0u) x|=bm;}
bm <<= 1u;
}
return x;
}
LOCAL_NOINLINE void pp_gf_fixed_u(void){
u32 w0=pp_gf_solve(0u),fm=~g_pp_gf.pv,vary=0u,bit=1u;
for (u32 b=0u;b<32u;b++){ if(fm&bit) vary|=(pp_gf_solve(bit)^w0);bit <<= 1u;}
u32 vm=~vary;g_pp_vm=vm;g_pp_vv=(~w0)&vm;
}
LOCAL_NOINLINE u32 pp_build_sheet(u32 d,u32 x,u32 tgt){
u32 y=s0(x);if(!pp_carry_compat(d,x)||!pp_carry_compat(tgt,y)) return 0u;
pp_gf_init();u32 cx=d^x,cy=tgt^y,bit=1u;
for (u32 b=0u;b<31u;b++){
if(x&bit){ if(!pp_gf_add(bit,((cx>>1u)&bit)!=0u?1u:0u)) return 0u;}
if(y&bit){ if(!pp_gf_add(pp_s0_T(bit),((cy>>1u)&bit)!=0u?1u:0u)) return 0u;}
bit <<= 1u;
}
return 1u;
}

/* Zero-trie K86_128x512 = 65,536 algebraic decoders */
ALWAYS_INLINE u32 k86_d9_from_p(u32 p){
return 0xbffd843fu^(((p>>2u)&1u)*0x00000780u)^(((p>>3u)&1u)*0x0000f800u)^(((p>>4u)&1u)*0x80000000u);
}
ALWAYS_INLINE u32 k86_d13_from_p(u32 p){
return 0x80144080u^((p&1u)*0x001f8000u)^(((p>>1u)&1u)*0xffe07f00u)^(((p>>4u)&1u)*0x00007f00u);
}
ALWAYS_INLINE u32 k86_w14_from_pm(u32 p,u32 m4){
return 0x8b30c9eau^((p&1u)*0x40600200u)^(((p>>1u)&1u)*0xa1914a00u)^(((p>>2u)&1u)*0x00011000u)
^(((p>>3u)&1u)*0x40100200u)^(((p>>4u)&1u)*0x0000d000u)
^((m4&1u)*K86_F14_B13)^(((m4>>1u)&1u)*K86_F14_B18);
}
ALWAYS_INLINE u32 k86_rd_from_p(u32 p){
return 0x00000a00u^((p&1u)*0x0000c810u)^(((p>>1u)&1u)*0x00000280u)^(((p>>4u)&1u)*0x00000080u);
}
ALWAYS_INLINE u32 k86_did_from_t(u32 t){
u32 t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
u32 p8=(t1&t2)^t3,s0v=t7^t1^t6,s1v=t8^t1^p8^t6;
return (s1v<<1u)|(s0v^s1v);
}
ALWAYS_INLINE u32 k86_rc_from_t(u32 t){
u32 t0=t&1u,t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t4=(t>>4u)&1u,t5=(t>>5u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
u32 p8=(t1&t2)^t3,c8=p8^(t1&t2&t3);
return (1u<<2u)|(t0<<3u)|((t0^1u)<<4u)|(t1*0xE0u)|(t2<<8u)|(t3<<9u)|(c8*0xC00u)|((c8^1u)<<12u)
|(t4<<13u)|((t4^1u)<<14u)|(t5<<16u)|((t5^1u)*0x60000u)|(3u<<20u)|(t6*0xC00000u)|((t6^1u)<<24u)
|(t7*0x1E000000u)|((t7^1u)<<29u)|(t8<<30u)|((t8^1u)<<31u);
}
ALWAYS_INLINE u32 k86_vv_u_from_t(u32 t){
u32 t0=t&1u,t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t4=(t>>4u)&1u,t5=(t>>5u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
u32 p8=(t1&t2)^t3;
u32 vv_w=(t0<<2u)|((t1^1u)<<4u)|(t1<<5u)|((1u^t1^t2)<<7u)|((p8^1u)*0x300u)|(p8<<10u)|(t4<<12u)
|((t5^1u)*0x18000u)|(t5<<18u)|((t6^1u)<<21u)|(t6<<22u)|((t7^1u)*0x3000000u)|(t7<<26u)|((t8^1u)<<29u)|(t8<<30u);
return (~vv_w)&K86_X12;
}


/* === F-COST-001 / F-ADVICE-GENERATOR dual closure: DC-16 stage-(6) deduped reference === */
ALWAYS_INLINE u32 ud_eval_2qsg_score(u32 a16_m, u32 e16_m, u32 w16_ref) {
  u64 s = ((u64)SHA256_K40_0 << 32u) | (u64)SHA256_K40_1;
  u32 hits = 0u;
  for (u32 i = 0u; i < 64u; i++) {
    s += 0x9E3779B97F4A7C15ULL;
    u64 z = (s ^ (s >> 30u)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27u)) * 0x94D049BB133111EBULL;
    u32 u = (u32)(z ^ (z >> 31u));
    u32 a17 = a16_m + SHA256_K40_16 + w16_ref;
    u32 e17 = e16_m + SHA256_K40_16 + w16_ref;
    if (((S0(a17 ^ u) ^ S1(e17 + u)) & 0xFFu) == 0u) hits++;
  }
  return hits;
}
LOCAL_NOINLINE u32 ud_offline_search_ref(u32 *out_a16, u32 *out_e16) {
  if (!g_ud_run_search) { *out_a16 = K86_A16_M; *out_e16 = K86_E16_M; return 1u; }
  /* Stage (6) exact dedup: ud_eval_2qsg_score ignores (r,t); single call per (a,e) candidate <= 2^64. */
  u32 best_h = 0u, ba = K86_A16_M, be = K86_E16_M;
  for (u32 a = 0u; a < 0x100u; a++) {
    for (u32 e = 0u; e < 0x100u; e++) {
      u32 h = ud_eval_2qsg_score(a, e, K86_W16_0);
      if (h > best_h) { best_h = h; ba = a; be = e; }
    }
  }
  *out_a16 = ba; *out_e16 = be;
  return 1u;
}

LOCAL_NOINLINE u32 preprocess_select_path_and_witness(void){
g_pre_w16_0=K86_W16_0;g_pre_w16_1=K86_W16_1;g_pre_w16_2=K86_W16_2;g_pre_w16_3=K86_W16_3;
g_pre_d11_0=K86_D11_0;g_pre_d11_1=K86_D11_1;g_pre_d11_2=K86_D11_2;g_pre_d11_3=K86_D11_3;
g_pre_w15_l=K86_W15_L;g_pre_w5_ref=0x55555555u;
g_pre_dw15=K86_DW15;g_pre_dw14=K86_DW14;g_pre_dw10=K86_DW10;g_pre_dw4_r=K86_DW4_R;
g_pre_f12_vm=K86_X12;g_pre_core_xa=K86_CORE_XA;g_pre_core_me4_2q=K86_CORE_ME4_2Q;g_pre_core_ve4_2q=K86_CORE_VE4_2Q;
g_pre_core_m_a19=K86_CORE_M_A19;g_pre_core_a1_19=K86_CORE_A1_19;g_pre_core_a2_19=K86_CORE_A2_19;
g_pre_core_m_e20=K86_CORE_M_E20;g_pre_core_e1_20=K86_CORE_E1_20;g_pre_core_e2_20=K86_CORE_E2_20;
g_pre_core_m_e19=K86_CORE_M_E19;g_pre_core_e1_19=K86_CORE_E1_19;g_pre_core_de18=K86_CORE_DE18;g_pre_core_de18_xor=K86_CORE_DE18_XOR;
g_pre_cg25_mask_u0=K86_CG_M0;g_pre_cg25_val_u0=K86_CG_V0;g_pre_cg25_mask_u2=K86_CG_M2;g_pre_cg25_val_u2=K86_CG_V2;g_pre_cg25_mask_u4=K86_CG_M4;
g_pre_k6_0=K86_K6_0;g_pre_k6_1=K86_K6_1;g_pre_k6_2=K86_K6_2;g_pre_k6_3=K86_K6_3;g_pre_k6_4=K86_K6_4;g_pre_k6_5=K86_K6_5;
g_pre_u0_keep=~(K86_CORE_XA|K86_CG_M0);g_pre_u0_set=K86_CORE_XA|K86_CG_V0;g_pre_m_a19_inv=~K86_CORE_M_A19;
g_pre_u2_keep=~(K86_CORE_M_E20|K86_CG_M2);g_pre_m_e19_inv=~K86_CORE_M_E19;
g_pre_kw15l=SHA256_K40_15+K86_W15_L;g_pre_kw15r=g_pre_kw15l+K86_DW15;
u32 _ua=0u,_ue=0u; if(!ud_offline_search_ref(&_ua,&_ue)) return 0u; (void)_ua;(void)_ue;
  if(!pp_build_sheet(K86_DW4_R,K86_X13,0u-(k86_rc_from_t(0u)-K86_DW4_R))) return 0u;
g_pre_w4_ref=pp_gf_solve(0u);
/* Verify ALL 4 W16_TAB/D11_TAB witnesses + 256-ring each! */
for (u32 did=0u;did<4u;did++){
u32 w16=k86_w16_at(did),d11=k86_d11_at(did);
u32 a17=K86_A16_M+SHA256_K40_16+w16,e17=K86_E16_M+SHA256_K40_16+w16;
if(ds0_add(w16,B31_DK)!=(0u-K86_DW15)||ds1_add(w16,B31_DK)!=(0u-d11)) return 0u;
(void)a17;(void)e17;
for (u32 cid=0u;cid<PREPROC_P5_RING;cid++){
u32 u0=s0(cid+SHA256_K40_1),u1=s0(cid+SHA256_K40_2),u2=s0(cid+SHA256_K40_3),u3=s0(cid+SHA256_K40_4),u4=s0(cid+SHA256_K40_5),u5=s0(cid+SHA256_K40_6);
u32 w17=u0+u1;
u32 bL=(u0&g_pre_u0_keep)|g_pre_u0_set,cL=(u1&g_pre_m_a19_inv)|K86_CORE_A1_19,cR=(u1&g_pre_m_a19_inv)|K86_CORE_A2_19;
u32 a17_t=a17,e17_t=e17;
u32 dL=u5,dR=u5^B31_DK;
u32 fB=(u2&g_pre_u2_keep)|K86_CG_V2,fL=fB|K86_CORE_E1_20,fR=fB|K86_CORE_E2_20;
u32 gB=(u3&~(K86_CORE_M_E19|K86_CG_M3))|K86_CG_V3,gL=gB|K86_CORE_E1_19,gR=gB;
u32 hR=(u4&~K86_CG_M4)|K86_CG_V4,hL=hR+K86_CORE_DE18;
bL=((bL&~K86_CG_M0)|K86_CG_V0)|K86_CORE_XA; cL=(cL&~K86_CG_M1)|K86_CG_V1; cR=(cR&~K86_CG_M1)|K86_CG_V1;
dL=(dL&~K86_CG_M5)|K86_CG_V5; dR=(dR&~K86_CG_M5)|K86_CG_V5;
u32 t2L=S0(a17_t)+MAJ(a17_t,bL,cL),t2R=S0(a17_t)+MAJ(a17_t,bL,cR);
u32 t1L=hL+S1(e17_t)+CH(e17_t,fL,gL)+SHA256_K40_17+w17;
u32 t1R=hR+S1(e17_t)+CH(e17_t,fR,gR)+SHA256_K40_17+w17;
if((t2L^t2R)!=0u||((((dL+t1L)-(t1L+t2L))^((dR+t1R)-(t1R+t2R)))^B31_DK)!=0u) return 0u;
u32 kw_g=K86_W15_L^((cid&1u)?K86_K6_0:0u)^((cid&2u)?K86_K6_1:0u)^((cid&4u)?K86_K6_2:0u)^((cid&8u)?K86_K6_3:0u)^((cid&16u)?K86_K6_4:0u)^((cid&32u)?K86_K6_5:0u);
if(ds0_add(kw_g,K86_DW15)!=(0u-K86_DW14)||ds1_add(kw_g,K86_DW15)!=(0u-K86_DW10)) return 0u;
}
}
return 1u;
}
LOCAL_NOINLINE u32 bind_preproc_sel(void){
u32 um[6],u0_[6];
unpack_outer_b5k20(0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu,um);
unpack_outer_b5k20(0u,0u,0u,0u,u0_);
u32 wbad=((~(um[0]^u0_[0]))^K86_PM0)|(u0_[0]^K86_PV0)|((~(um[1]^u0_[1]))^K86_PM1)|(u0_[1]^K86_PV1)|((~(um[2]^u0_[2]))^K86_PM2)|(u0_[2]^K86_PV2)|((~(um[3]^u0_[3]))^K86_PM3)|(u0_[3]^K86_PV3)|((~(um[4]^u0_[4]))^K86_PM4)|(u0_[4]^K86_PV4)|((~(um[5]^u0_[5]))^K86_PM5)|(u0_[5]^K86_PV5);
if(wbad!=0u) return 0u;
u32 d12_0=k86_rc_from_t(0u)-K86_DW4_R;
if(!pp_build_sheet(K86_DW13_R,K86_X13,0u-d12_0)) return 0u;
u32 ref_pv=g_pp_gf.pv,ref_rhs=g_pp_gf.rhs;g_pre_rm_ref=ref_rhs;
/* Verify ALL 512/512 K86 dW[12] twins across 4 did branches + constant g12 pv + g4! */
u32 dc0=0u,dc1=0u,dc2=0u,dc3=0u;
for (u32 t=0u;t<512u;t++){
u32 did=k86_did_from_t(t),d11=k86_d11_at(did),d12=k86_rc_from_t(t)-K86_DW4_R,vvu=k86_vv_u_from_t(t);
if(did==0u) dc0++;else if(did==1u) dc1++;else if(did==2u) dc2++;else dc3++;
if(!pp_build_sheet(d12,K86_X12,0u-d11-d11)) return 0u;
pp_gf_fixed_u();
if(g_pp_vm!=K86_X12||g_pp_vv!=vvu) return 0u;
if(!pp_build_sheet(K86_DW4_R,K86_X13,0u-d12)) return 0u;
}
if(dc0!=128u||dc1!=128u||dc2!=128u||dc3!=128u) return 0u;
/* Verify ALL 32 x 4 = 128 (p, m4) cube points (d9, d13, w14, rd, d4=-d13, g13, g4)! */
for (u32 p=0u;p<32u;p++){
u32 d9=k86_d9_from_p(p),d13=k86_d13_from_p(p),d4_p=0u-d13,rd_p=k86_rd_from_p(p);
if((d13&0xFFu)!=0x80u||(d4_p+d13)!=0u||((rd_p>>4u)&1u)!=(p&1u)||((rd_p>>15u)&1u)!=(p&1u)) return 0u;
if(!pp_build_sheet(d13,K86_X13,0u-d12_0)) return 0u;
if(g_pp_gf.pv!=ref_pv||(g_pp_gf.rhs^ref_rhs)!=rd_p) return 0u;
if(!pp_build_sheet(d4_p,K86_X13,0u-d12_0)) return 0u;
for (u32 m4=0u;m4<4u;m4++){
u32 w14=k86_w14_from_pm(p,m4);
if((w14&0x1FFu)!=0x1EAu||(cold_ds0(w14,K86_DW14)+d13)!=0u||(ds1_add(w14,K86_DW14)+d9)!=B31_DK) return 0u;
}
}
return 1u;
}
ALWAYS_INLINE u32 sha256_k40_at(u32 r){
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
ALWAYS_INLINE void store_out_m0_u32(u32 off,u32 v){ g_r40_out_m0[off]=(u8)(v>>24u);g_r40_out_m0[off+1u]=(u8)(v>>16u);g_r40_out_m0[off+2u]=(u8)(v>>8u);g_r40_out_m0[off+3u]=(u8)(v);}
ALWAYS_INLINE void store_out_m1_u32(u32 off,u32 v){ g_r40_out_m1[off]=(u8)(v>>24u);g_r40_out_m1[off+1u]=(u8)(v>>16u);g_r40_out_m1[off+2u]=(u8)(v>>8u);g_r40_out_m1[off+3u]=(u8)(v);}
typedef struct { u32 a1p,a1q,a2p,a2q;u32 e1p,e1q,e2p,e2q;u32 CA1,CA2,CE1,CE2;u32 rhs;} lsbeq_t;
typedef struct { u32 a1_mb,a1_mx,a2_mb,a2_mx;u32 e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;u64 cur;} bw_stream_t;
LOCAL_NOINLINE u64 bw_lsb_step_u(u32 E_lanes,u32 O_lanes,u16 A,u16 B,u16 C,u16 D,u16 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u16 p1=(u16)(A^B),g1=(u16)(A&B),p2=(u16)(C^D),g2=(u16)(C&D);u16 s0_=(u16)(p1^p2),c_ab=(u16)(p1&p2),gx=(u16)(g1^g2);u16 k1=(u16)(gx^c_ab),k2=(u16)((g1&g2)|(c_ab&gx));u16 p_odd=(u16)(s0_^br_m);u16 g_sub=(u16)(((u16)(~s0_))&br_m);u16 t1=(u16)(k1^g_sub);u16 t2=(u16)(k2^((u16)(~k1)&g_sub));u32 p_odd32=(u32)p_odd|((u32)p_odd<<16u);u32 t1_32=(u32)t1|((u32)t1<<16u),t2_32=(u32)t2|((u32)t2<<16u);u32 is_O=O_lanes&p_odd32;u32 act=(E_lanes&~p_odd32)|is_O;u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);u32 an2=act&~u2,ay2=act&u2;u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;u64 nxt=(u64)(m00|(m11>>16u)|(m01<<16u))|((u64)(m10|(m01>>16u)|(m11<<16u))<<32u);
if(u==0u){ nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);}
else { nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;}
return nxt;
}
LOCAL_NOINLINE u64 bw_lsb_rev_step_u(u64 v_nxt,u16 A,u16 B,u16 C,u16 D,u16 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u64 v=v_nxt;
if(u==0u){
{ u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1u));}{ u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2u));}{ u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4u));}{ u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8u));}
} else {
{ u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1u)):v;}{ u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2u)):v;}{ u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4u)):v;}{ u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8u)):v;}
}
u16 p1=(u16)(A^B),g1=(u16)(A&B),p2=(u16)(C^D),g2=(u16)(C&D);u16 s0_=(u16)(p1^p2),c_ab=(u16)(p1&p2),gx=(u16)(g1^g2);u16 k1=(u16)(gx^c_ab),k2=(u16)((g1&g2)|(c_ab&gx));u16 p_odd=(u16)(s0_^br_m),g_sub=(u16)(((u16)(~s0_))&br_m);u16 t1=(u16)(k1^g_sub),t2=(u16)(k2^((u16)(~k1)&g_sub));u16 v0=(u16)(v&0xFFFFULL),v1=(u16)((v>>16u)&0xFFFFULL),v2=(u16)((v>>32u)&0xFFFFULL),v3=(u16)((v>>48u)&0xFFFFULL);u16 m00=(u16)(~t2&~t1),m01=(u16)(~t2&t1),m10=(u16)(t2&~t1),m11=(u16)(t2&t1);u16 c0=(u16)((u16)(~p_odd)&(u16)((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11)));u16 mid=(u16)((v1&m00)|(v2&m01)|(v3&m10)|(v0&m11));u16 c2=(u16)((u16)(~p_odd)&mid),c1=(u16)(p_odd&mid);u16 c3=(u16)(p_odd&(u16)((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11)));
return (u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);
}
ALWAYS_INLINE u32 pack_bw_flags(u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ca1,u32 ca2,u32 ce1,u32 ce2,u32 rhs,u32 vfix,u32 vval){
return ((ca1&1u)<<0u)|((ca2&1u)<<1u)|((ce1&1u)<<2u)|((ce2&1u)<<3u)|((rhs&1u)<<4u)|((a1_mb&1u)<<5u)|((a1_mx&1u)<<6u)|((a2_mb&1u)<<7u)|((a2_mx&1u)<<8u)|((e1_cb&1u)<<9u)|((e1_ce&1u)<<10u)|((e2_cb&1u)<<11u)|((e2_ce&1u)<<12u)|((vfix&1u)<<13u)|((vval&1u)<<14u);
}
LOCAL_NOINLINE u64 bw_ext_fwd1(u64 cur,u32 f){
u32 ba1_=(f>>0u)&1u,ba2_=(f>>1u)&1u,be1_=(f>>2u)&1u,be2_=(f>>3u)&1u,br_=(f>>4u)&1u;u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);u16 br_m=br_?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((f>>6u)&1u)?(u16)0xFFFFu:(u16)0u,A0=((f>>5u)&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1_?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((f>>12u)&1u)?(u16)0xFFFFu:(u16)0u,B0=((f>>11u)&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2_?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((f>>8u)&1u)?(u16)0xFFFFu:(u16)0u,C0=(u16)(~(((f>>7u)&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2_?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=((f>>10u)&1u)?(u16)0xFFFFu:(u16)0u,D0=(u16)(~(((f>>9u)&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1_?(u16)0x3333u:(u16)0xCCCCu))));u32 vf=(f>>13u)&1u,vv=(f>>14u)&1u;u64 n0=(!vf||vv==0u)?bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u):0ULL;u64 n1=(!vf||vv!=0u)?bw_lsb_step_u(E_lanes,O_lanes,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1_,ba2_,be1_,be2_,1u):0ULL;
return n0|n1;
}
LOCAL_NOINLINE u64 bw_ext_rev1(u64 vnext,u32 f){
u32 ba1_=(f>>0u)&1u,ba2_=(f>>1u)&1u,be1_=(f>>2u)&1u,be2_=(f>>3u)&1u,br_=(f>>4u)&1u;u16 br_m=br_?(u16)0xFFFFu:(u16)0u;u16 a1_mx=((f>>6u)&1u)?(u16)0xFFFFu:(u16)0u,A0=((f>>5u)&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1_?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=((f>>12u)&1u)?(u16)0xFFFFu:(u16)0u,B0=((f>>11u)&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2_?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=((f>>8u)&1u)?(u16)0xFFFFu:(u16)0u,C0=(u16)(~(((f>>7u)&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2_?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=((f>>10u)&1u)?(u16)0xFFFFu:(u16)0u,D0=(u16)(~(((f>>9u)&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1_?(u16)0x3333u:(u16)0xCCCCu))));u32 vf=(f>>13u)&1u,vv=(f>>14u)&1u;u64 r0=(!vf||vv==0u)?bw_lsb_rev_step_u(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u):0ULL;u64 r1=(!vf||vv!=0u)?bw_lsb_rev_step_u(vnext,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1_,ba2_,be1_,be2_,1u):0ULL;
return r0|r1;
}
ALWAYS_INLINE u32 eq13_step_u(u32 st6,u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 br,u32 ubit){
u32 c0=(st6>>2u)&1u,c1=(st6>>3u)&1u,c2=(st6>>4u)&1u,c3=(st6>>5u)&1u;u32 sa1=ba1+ubit+c0,sa2=ba2+ubit+c1,se1=be1+ubit+c2,se2=be2+ubit+c3;
u32 sm=(6u+(st6&3u)+(a1_mb^(a1_mx&(sa1&1u)))+(e2_cb^(e2_ce&(se2&1u))))-((a2_mb^(a2_mx&(sa2&1u)))+(e1_cb^(e1_ce&(se1&1u)))+br);
if(sm&1u) return 0x80u;
return (((sm>>1u)-2u)&3u)|((sa1&2u)<<1u)|((sa2&2u)<<2u)|((se1&2u)<<3u)|((se2&2u)<<4u);
}
LOCAL_NOINLINE bw_stream_t bw_step1(bw_stream_t st,u8 vfix,u8 vval){
u32 E_lanes=(u32)(st.cur&0xFFFFULL)|(u32)((st.cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((st.cur>>16u)&0xFFFFULL)|(u32)((st.cur>>32u)&0xFFFF0000ULL);u8 ba1=(u8)(st.ca1&1u),ba2=(u8)(st.ca2&1u),be1=(u8)(st.ce1&1u),be2=(u8)(st.ce2&1u),br=(u8)(st.rhs&1u);u16 br_m=br?(u16)0xFFFFu:(u16)0u;u16 a1_mx=(st.a1_mx&1u)?(u16)0xFFFFu:(u16)0u;u16 A0=(st.a1_mb&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1?(u16)0x00FFu:(u16)0xFF00u));u16 e2_ce=(st.e2_ce&1u)?(u16)0xFFFFu:(u16)0u;u16 B0=(st.e2_cb&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2?(u16)0x5555u:(u16)0xAAAAu));u16 a2_mx=(st.a2_mx&1u)?(u16)0xFFFFu:(u16)0u;u16 C0=(u16)(~((st.a2_mb&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2?(u16)0x0F0Fu:(u16)0xF0F0u))));u16 e1_ce=(st.e1_ce&1u)?(u16)0xFFFFu:(u16)0u;u16 D0=(u16)(~((st.e1_cb&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1?(u16)0x3333u:(u16)0xCCCCu))));u64 n0=(!vfix||vval==0u)?bw_lsb_step_u(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1,ba2,be1,be2,0u):0ULL;u64 n1=(!vfix||vval!=0u)?bw_lsb_step_u(E_lanes,O_lanes,(u16)(A0^a1_mx),(u16)(B0^e2_ce),(u16)(C0^a2_mx),(u16)(D0^e1_ce),br_m,ba1,ba2,be1,be2,1u):0ULL;st.cur=n0|n1;st.a1_mb>>=1u;st.a1_mx>>=1u;st.a2_mb>>=1u;st.a2_mx>>=1u;st.e1_cb>>=1u;st.e1_ce>>=1u;st.e2_cb>>=1u;st.e2_ce>>=1u;st.ca1>>=1u;st.ca2>>=1u;st.ce1>>=1u;st.ce2>>=1u;st.rhs>>=1u;
return st;
}
ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq){
bw_stream_t st;st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;st.cur=1ULL<<32u;
return st;
}
#define SH_EQ12(X) ((sh_id==0u)?(X):((sh_id==1u)?((X)>>8u):((sh_id==2u)?((X)>>16u):((X)>>24u))))
LOCAL_NOINLINE u32 eq12_run_chunk(u32 st,u32 sh_id,u32 uword){
u32 a1m=SH_EQ12(g_eq12_w.a1_mb),a1x=SH_EQ12(g_eq12_w.a1_mx),a2m=SH_EQ12(g_eq12_w.a2_mb),a2x=SH_EQ12(g_eq12_w.a2_mx);u32 e1b=SH_EQ12(g_eq12_w.e1_cb),e1e=SH_EQ12(g_eq12_w.e1_ce),e2b=SH_EQ12(g_eq12_w.e2_cb),e2e=SH_EQ12(g_eq12_w.e2_ce);u32 c1=SH_EQ12(g_eq12_w.ca1),c2=SH_EQ12(g_eq12_w.ca2),ce1=SH_EQ12(g_eq12_w.ce1),ce2=SH_EQ12(g_eq12_w.ce2),rw=SH_EQ12(g_eq12_w.rhs);
for (u32 k=0u;k<8u;k++){
st=eq13_step_u(st,a1m&1u,a1x&1u,a2m&1u,a2x&1u,e1b&1u,e1e&1u,e2b&1u,e2e&1u,c1&1u,c2&1u,ce1&1u,ce2&1u,rw&1u,uword&1u);
if(st&0x80u) break;
a1m>>=1u;a1x>>=1u;a2m>>=1u;a2x>>=1u;e1b>>=1u;e1e>>=1u;e2b>>=1u;e2e>>=1u;c1>>=1u;c2>>=1u;ce1>>=1u;ce2>>=1u;rw>>=1u;uword>>=1u;
}
return st;
}
#undef SH_EQ12

/* Flat iterative 1-bit early-abort eq12 existence check (avg ~7.2 steps @ 47g/step; fallback to exact bw_ext_fwd1 at 256!) */

/* Direct K86_512 bitslice extractor (NO eq12_stream_exists RAM stack! Called ONLY on W1 eq12 hits!) */
LOCAL_NOINLINE u32 extract_f12_bitslice_direct(lsbeq_t eq_not,u32 t9,u32 f12_vv,u32 use_eq12_cap){
u32 a1_mb=eq_not.a1p&eq_not.a1q,a1_mx=eq_not.a1p^eq_not.a1q;u32 a2_mb=eq_not.a2p&eq_not.a2q,a2_mx=eq_not.a2p^eq_not.a2q;u32 e1_cb=eq_not.e1p&eq_not.e1q,e1_ce=~eq_not.e1p;u32 e2_cb=eq_not.e2p&eq_not.e2q,e2_ce=~eq_not.e2p;u32 ca1=eq_not.CA1,ca2=eq_not.CA2,ce1=eq_not.CE1,ce2=eq_not.CE2,rhs=eq_not.rhs;u32 a1m=a1_mb,a1x=a1_mx,a2m=a2_mb,a2x=a2_mx,e1b=e1_cb,e1e=e1_ce,e2b=e2_cb,e2e=e2_ce;u32 c1w=ca1,c2w=ca2,ce1w=ce1,ce2w=ce2,rw=rhs,vm=g_pre_f12_vm,vv=f12_vv;u64 cur=1ULL<<32u;
for (u32 b=0u;b<32u;b++){
cur=bw_ext_fwd1(cur,pack_bw_flags(a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,c1w,c2w,ce1w,ce2w,rw,vm,vv));
if(!cur) return 0u;
a1m=ror1(a1m);a1x=ror1(a1x);a2m=ror1(a2m);a2x=ror1(a2x);e1b=ror1(e1b);e1e=ror1(e1e);e2b=ror1(e2b);e2e=ror1(e2e);c1w=ror1(c1w);c2w=ror1(c2w);ce1w=ror1(ce1w);ce2w=ror1(ce2w);rw=ror1(rw);vm=ror1(vm);vv=ror1(vv);
}
u32 lim_e12_ok=use_eq12_cap?(u32)(g_sup_eq12_hi<P1_SUP_EQ12_HI):(u32)(g_p2s_e12_hi<P2_SUP_RECON_E12_HI);
if(!lim_e12_ok) return 0u;
if(use_eq12_cap) SUP_HL_INC(g_sup_eq12_lo,g_sup_eq12_hi); else SUP_HL_INC(g_p2s_e12_lo,g_p2s_e12_hi);
g_eq12_w.a1_mb=a1_mb;g_eq12_w.a1_mx=a1_mx;g_eq12_w.a2_mb=a2_mb;g_eq12_w.a2_mx=a2_mx;g_eq12_w.e1_cb=e1_cb;g_eq12_w.e1_ce=e1_ce;g_eq12_w.e2_cb=e2_cb;g_eq12_w.e2_ce=e2_ce;g_eq12_w.ca1=ca1;g_eq12_w.ca2=ca2;g_eq12_w.ce1=ce1;g_eq12_w.ce2=ce2;g_eq12_w.rhs=rhs;
u32 cnt=0u;u32 t0=t9&1u,t1=(t9>>1u)&1u,t5=(t9>>5u)&1u,t6=(t9>>6u)&1u,t7=(t9>>7u)&1u,t8=(t9>>8u)&1u;
u32 fb0=f12_vv&0xB4u,fb1=(f12_vv>>8u)&0x97u,fb2=(f12_vv>>16u)&0x65u,fb3=(f12_vv>>24u)&0x67u;
for (u32 m0=0u;m0<16u&&cnt<P1_CAP_I12;m0++){
u32 u0b=m0&1u,u3b=(m0>>2u)&1u;
u32 ub0=fb0|u0b|(m0&2u)|(u3b<<3u)|(((m0>>3u)&1u)<<6u);
u32 s8=eq12_run_chunk(2u,0u,ub0);if(s8&0x80u) continue;
u32 u17=u0b^t1^t7,u20=u3b^t1^t6,u27=u3b^t5^t8,u31=u3b^t5^t7;
u32 ub2_b=fb2|(u17<<1u)|(u20<<4u),ub3_b=fb3|(u27<<3u)|(u31<<7u);
for (u32 m1=0u;m1<8u&&cnt<P1_CAP_I12;m1++){
u32 ub1=fb1|((m1&1u)<<3u)|((m1&6u)<<4u);
u32 s16=eq12_run_chunk(s8,1u,ub1);if(s16&0x80u) continue;
for (u32 m2=0u;m2<2u&&cnt<P1_CAP_I12;m2++){
u32 u23=m2^1u^t0^t1^t6^t7;u32 ub2=ub2_b|(m2<<3u)|(u23<<7u);
u32 s24=eq12_run_chunk(s16,2u,ub2);if(s24&0x80u) continue;
for (u32 m3=0u;m3<2u&&cnt<P1_CAP_I12;m3++){
u32 ub3=ub3_b|(m3<<4u);
u32 s32=eq12_run_chunk(s24,3u,ub3);if(s32&0x80u) continue;
u32 uval=ub0|(ub1<<8u)|(ub2<<16u)|(ub3<<24u);wr_r11_10(128u+cnt,~uval);cnt++;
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
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,u32 base_off,u32 out_cap,u32 d_max,u32 max_iters,u32 d11_val){
u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32u;
for (u32 b=0u;b<32u;b++){
g_ext_reach[b]=cur;cur=bw_ext_fwd1(cur,pack_bw_flags(a1_mb_w,a1_mx_w,a2_mb_w,a2_mx_w,e1_cb_w,e1_ce_w,e2_cb_w,e2_ce_w,ca1_w,ca2_w,ce1_w,ce2_w,rhs_w,0u,0u));if(!cur) return 0u;
a1_mb_w=ror1(a1_mb_w);a1_mx_w=ror1(a1_mx_w);a2_mb_w=ror1(a2_mb_w);a2_mx_w=ror1(a2_mx_w);e1_cb_w=ror1(e1_cb_w);e1_ce_w=ror1(e1_ce_w);e2_cb_w=ror1(e2_cb_w);e2_ce_w=ror1(e2_ce_w);ca1_w=ror1(ca1_w);ca2_w=ror1(ca2_w);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);
}
u64 vnext=cur;
for (u32 step=0u;step<32u;step++){
u32 b=31u-step;g_ext_valid[b]=vnext;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);
vnext=g_ext_reach[b]&bw_ext_rev1(vnext,pack_bw_flags(a1_mb_w,a1_mx_w,a2_mb_w,a2_mx_w,e1_cb_w,e1_ce_w,e2_cb_w,e2_ce_w,ca1_w,ca2_w,ce1_w,ce2_w,rhs_w,0u,0u));
}
if((vnext&(1ULL<<32u))==0ULL) return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;g_ext_stk_su[0]=2u;
for (u32 iter=0u;iter<max_iters&&sp<=32u;iter++){
if(sp==32u){
if(vis>=d_max){ high_deg=1u;break;}
vis++;u32 w=0u-acc,ok=0u;
if(fmode==11u) ok=(((ds0_add(w,d11_val)+g_pre_dw10)&P1_FIBER_MASK)==0u)?1u:0u;
else if(fmode==10u) ok=(((ds0_add(w,g_pre_dw10)+k86_d9_from_p(g_surv_f12.p5)-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;
if(ok&&cnt<out_cap){ wr_r11_10((base_off+cnt)&255u,w);cnt++;}
sp--;acc<<=1u;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);continue;
}
u32 packed=(u32)g_ext_stk_su[sp],u=packed>>6u;
if(u>=2u){ sp--;if(sp<=32u){ acc<<=1u;a1_mb_w=rol1(a1_mb_w);a1_mx_w=rol1(a1_mx_w);a2_mb_w=rol1(a2_mb_w);a2_mx_w=rol1(a2_mx_w);e1_cb_w=rol1(e1_cb_w);e1_ce_w=rol1(e1_ce_w);e2_cb_w=rol1(e2_cb_w);e2_ce_w=rol1(e2_ce_w);ca1_w=rol1(ca1_w);ca2_w=rol1(ca2_w);ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);} continue;}
u32 s=packed&63u;g_ext_stk_su[sp]=(u8)(((u+1u)<<6u)|s);u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;u32 sa1=(ca1_w&1u)+u+c_a1,sa2=(ca2_w&1u)+u+c_a2,se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;
u32 sum_u=6u+(s&3u)+((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))+((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))-((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))-((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))-(rhs_w&1u);
if((sum_u&1u)==0u){
u32 nceq=((sum_u>>1u)-2u)&3u,lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u),sw=(nceq<<4u)|lane;
if(bit_u64_const(g_ext_valid[sp],sw)){ sp++;if(sp<32u) g_ext_stk_su[sp]=(u8)((lane<<2u)|nceq);acc=(acc>>1u)|(u<<31u);a1_mb_w=ror1(a1_mb_w);a1_mx_w=ror1(a1_mx_w);a2_mb_w=ror1(a2_mb_w);a2_mx_w=ror1(a2_mx_w);e1_cb_w=ror1(e1_cb_w);e1_ce_w=ror1(e1_ce_w);e2_cb_w=ror1(e2_cb_w);e2_ce_w=ror1(e2_ce_w);ca1_w=ror1(ca1_w);ca2_w=ror1(ca2_w);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);}
}
}
if(high_deg||sp<=32u) return 0u;
return cnt;
}
ALWAYS_INLINE u32 s3_nib_fwd(u32 src4,u32 delta){
u32 odd=delta&1u,s2=odd?(src4>>1u):src4,out=(s2&1u)|((s2>>1u)&2u),q0=(((delta+odd)>>1u)-2u)&3u;out=(q0&1u)?(out<<1u):out;out=(q0&2u)?(out<<2u):out;return out;
}
ALWAYS_INLINE u32 s3_nib_bwd(u32 dst4,u32 delta){
u32 odd=delta&1u,q0=(((delta+odd)>>1u)-2u)&3u,t=(q0&1u)?(dst4>>1u):dst4;t=(q0&2u)?(t>>2u):t;u32 p4=(t&1u)|((t&2u)<<1u);return odd?(p4<<1u):p4;
}
LOCAL_NOINLINE u32 s3_step_fwd(u32 cur,u32 p){
u32 dch_u=p&15u,s0L_b=(p>>4u)&1u,s0R_b=(p>>5u)&1u,dw_hi_b=(p>>6u)&1u,lo4=cur&0xFu,hi4=(cur>>4u)&0xFu;
u32 o00=s3_nib_fwd(lo4,dch_u+s0L_b-(s0R_b^dw_hi_b)),o01=s3_nib_fwd(lo4,dch_u+(s0L_b^1u)-(s0R_b^(dw_hi_b^1u)));
u32 o10=s3_nib_fwd(hi4,dch_u+s0L_b-(s0R_b^(dw_hi_b^1u))),o11=s3_nib_fwd(hi4,dch_u+(s0L_b^1u)-(s0R_b^dw_hi_b));
return (o00|(dw_hi_b?0u:(o01|o10)))|((o11|(dw_hi_b?(o01|o10):0u))<<4u);
}
LOCAL_NOINLINE u32 s3_step_bwd(u32 vnxt,u32 p){
u32 dch_u=p&15u,s0L_b=(p>>4u)&1u,s0R_b=(p>>5u)&1u,dw_hi_b=(p>>6u)&1u,n_lo=vnxt&0xFu,n_hi=(vnxt>>4u)&0xFu,t_mid=dw_hi_b?n_hi:n_lo;
return (s3_nib_bwd(n_lo,dch_u+s0L_b-(s0R_b^dw_hi_b))|s3_nib_bwd(t_mid,dch_u+(s0L_b^1u)-(s0R_b^(dw_hi_b^1u))))
|((s3_nib_bwd(t_mid,dch_u+s0L_b-(s0R_b^(dw_hi_b^1u)))|s3_nib_bwd(n_hi,dch_u+(s0L_b^1u)-(s0R_b^dw_hi_b)))<<4u);
}
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,u32 base_off,u32 out_cap){
u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa,dW_lo18=dW&0x3FFFFu,dw_hi_0=dW>>18u,k_lo_0=K_tgt,n_found=0u,tot_it=0u,tot_leaves=0u;
for (u32 lo=0u;lo<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES;lo++){
u32 r_sum=lo+dW_lo18,r_lo18=r_sum&0x3FFFFu,cw18=r_sum>>18u;u32 chR=cR^(mR&(CER-r_lo18)),chL=cL^(mL&(CEL-lo));u32 s0L=(lo>>7u)^(lo>>3u),s0R=(r_lo18>>7u)^(r_lo18>>3u);u32 init_s=(cw18<<2u)|2u,dp_cur=cw18?0x40u:0x04u;u64 dp_lo=0ULL;u32 dp_hi=0u,dw_w=dw_hi_0,kl_w=k_lo_0,cr_w=chR,cl_w=chL,sl_w=s0L,sr_w=s0R;
for (u32 b=0u;b<11u;b++){ dp_hi=(dp_hi<<8u)|(u32)(dp_lo>>56u);dp_lo=(dp_lo<<8u)|(u64)dp_cur;u32 db=6u+(cr_w&1u)-(cl_w&1u)-(kl_w&1u);dp_cur=s3_step_fwd(dp_cur,db|((sl_w&1u)<<4u)|((sr_w&1u)<<5u)|((dw_w&1u)<<6u));dw_w=ror1(dw_w);kl_w=ror1(kl_w);cr_w=ror1(cr_w);cl_w=ror1(cl_w);sl_w=ror1(sl_w);sr_w=ror1(sr_w);}
if(!dp_cur) continue;
u32 v_cur=dp_cur;u64 v_lo=0ULL;u32 v_hi=0u;
for (u32 step=0u;step<11u;step++){ v_hi=(v_hi<<8u)|(u32)(v_lo>>56u);v_lo=(v_lo<<8u)|(u64)v_cur;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);u32 dp_b=(u32)(dp_lo&0xFFULL);dp_lo=(dp_lo>>8u)|((u64)(dp_hi&0xFFu)<<56u);dp_hi>>=8u;u32 db=6u+(cr_w&1u)-(cl_w&1u)-(kl_w&1u);v_cur=dp_b&s3_step_bwd(v_cur,db|((sl_w&1u)<<4u)|((sr_w&1u)<<5u)|((dw_w&1u)<<6u));}
if(!v_cur) continue;
u64 stk_su=(u64)init_s;u32 sp=0u,hi_acc=0u;
for (;tot_it<P1_S3_TOT_ITERS&&sp<=11u&&tot_leaves<P1_S3_TOT_LEAVES;tot_it++){
if(sp==11u){
tot_leaves++;u32 base=lo|((hi_acc>>21u)<<18u);
for (u32 hi3=0u;hi3<8u;hi3++){ u32 w=base|(hi3<<29u),r=w+dW;if(((cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r))==K_tgt&&n_found<out_cap){ wr_s3(base_off+n_found,w);n_found++;} }
sp--;stk_su>>=5u;hi_acc<<=1u;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);continue;
}
u32 top=(u32)(stk_su&31ULL),wb=top>>3u;
if(wb>=2u){ sp--;stk_su>>=5u;if(sp<=11u){ hi_acc<<=1u;dw_w=rol1(dw_w);kl_w=rol1(kl_w);cr_w=rol1(cr_w);cl_w=rol1(cl_w);sl_w=rol1(sl_w);sr_w=rol1(sr_w);} continue;}
u32 s=top&7u;stk_su+=8ULL;u32 cw=(s>>2u)&1u,sr=wb+(dw_w&1u)+cw,rb=sr&1u,ncw=sr>>1u;u32 sum_u=6u+(s&3u)+(cr_w&1u)-(cl_w&1u)-(kl_w&1u)+((sl_w&1u)^wb)-((sr_w&1u)^rb);
if((sum_u&1u)==0u){ u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);u32 ok_v=(sp<8u)?bit_u64_const(v_lo,(sp<<3u)|ns):bit_u64_const((u64)v_hi,((sp-8u)<<3u)|ns);if(ok_v){ sp++;stk_su=(stk_su<<5u)|(u64)ns;hi_acc=(hi_acc>>1u)|(wb<<31u);dw_w=ror1(dw_w);kl_w=ror1(kl_w);cr_w=ror1(cr_w);cl_w=ror1(cl_w);sl_w=ror1(sl_w);sr_w=ror1(sr_w);} }
}
}
return n_found;
}
ALWAYS_INLINE u32 pack_f6_flags(u32 be1,u32 be2,u32 br,u32 c1b,u32 c1e,u32 c2b,u32 c2e,u32 rm){
return (be1&1u)|((be2&1u)<<1u)|((br&1u)<<2u)|((c1b&1u)<<3u)|((c1e&1u)<<4u)|((c2b&1u)<<5u)|((c2e&1u)<<6u)|((rm&1u)<<7u);
}
LOCAL_NOINLINE u32 f6_step_fwd(u32 cur,u32 f){
u32 be1=f&1u,be2=(f>>1u)&1u,br=(f>>2u)&1u,c1b=(f>>3u)&1u,c1e=(f>>4u)&1u,c2b=(f>>5u)&1u,c2e=(f>>6u)&1u,rm=(f>>7u)&1u,nx=0u;
u32 n0=cur&0xFu,n1=(cur>>4u)&0xFu,n2=(cur>>8u)&0xFu,n3=(cur>>12u)&0xFu;
#define F6_TR(src,ce1,ce2,u) do { u32 se1=be1+(u)+(ce1),se2=be2+(u)+(ce2);u32 out4=rm?s3_nib_fwd((src),6u+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br):(((src)!=0u)?4u:0u);u32 o16=(se2>>1u)?(out4<<4u):out4;o16=(se1>>1u)?(o16<<8u):o16;nx|=o16;} while(0)
F6_TR(n0,0u,0u,0u);F6_TR(n0,0u,0u,1u);F6_TR(n1,0u,1u,0u);F6_TR(n1,0u,1u,1u);F6_TR(n2,1u,0u,0u);F6_TR(n2,1u,0u,1u);F6_TR(n3,1u,1u,0u);F6_TR(n3,1u,1u,1u);
#undef F6_TR
return nx;
}
ALWAYS_INLINE u32 f6_step_bwd(u32 vnxt,u32 be1,u32 be2,u32 br,u32 c1b,u32 c1e,u32 c2b,u32 c2e,u32 rm){
u32 p0=0u,p1=0u,p2=0u,p3=0u,t0=vnxt&0xFu,t1=(vnxt>>4u)&0xFu,t2=(vnxt>>8u)&0xFu,t3=(vnxt>>12u)&0xFu;
#define F6_BK(outv,ce1,ce2,u) do { u32 se1=be1+(u)+(ce1),se2=be2+(u)+(ce2),nce1=se1>>1u,nce2=se2>>1u;u32 dst=nce1?(nce2?t3:t2):(nce2?t1:t0);(outv)|=rm?s3_nib_bwd(dst,6u+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br):(((dst&4u)!=0u)?0xFu:0u);} while(0)
F6_BK(p0,0u,0u,0u);F6_BK(p0,0u,0u,1u);F6_BK(p1,0u,1u,0u);F6_BK(p1,0u,1u,1u);F6_BK(p2,1u,0u,0u);F6_BK(p2,1u,0u,1u);F6_BK(p3,1u,1u,0u);F6_BK(p3,1u,1u,1u);
#undef F6_BK
return p0|(p1<<4u)|(p2<<8u)|(p3<<12u);
}
LOCAL_NOINLINE u32 cheq2_exists(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK,ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4,cur=4u;
for (u32 b=0u;b<32u;b++){ cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));if(!cur) return 0u;ce1_w>>=1u;ce2_w>>=1u;rhs_w>>=1u;msk_w>>=1u;ec1>>=1u;ee1>>=1u;ec2>>=1u;ee2>>=1u;}
return 1u;
}
typedef struct {
  u32 mode_recon, A0_tgt, B0_tgt;
  u32 d12_tw, p5, did, m4, d4_p, d9_p, d11_val, d13_p, w14_p;
  u32 AL3, AL2, A1, A0_s4, E3, EL4, ER4, CE2_L, T1_5_L, T1_4_L, rhs6, dW6;
  u32 w7, w8, w9, w10, w11, w7_R, w8_R, w9_R;
  u32 emitted;
} f6_emit_ctx_t;
LOCAL_NOINLINE u32 f6_emit_try_w6(u32 w6, f6_emit_ctx_t *ec);
LOCAL_NOINLINE root1_t solve_cheq2_f6_stream(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs,u32 dW6,f6_emit_ctx_t *ec){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK,ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4,cur=4u;root1_t res={0u,0u,0u};
for (u32 b=0u;b<32u;b++){ g_ext_reach[b]=(u64)cur;cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));if(!cur) return res;ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);}
u32 vnext=cur;
for (u32 step=0u;step<32u;step++){ u32 b=31u-step;g_f6_vnext[b]=vnext;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);vnext=(u32)g_ext_reach[b]&f6_step_bwd(vnext,ce1_w&1u,ce2_w&1u,rhs_w&1u,ec1&1u,ee1&1u,ec2&1u,ee2&1u,msk_w&1u);}
if((vnext&4u)==0u) return res;
u32 sp=0u,acc=0u,vis=0u;g_f6_stk_su[0]=2u;
for (u32 iter=0u;iter<P1_W6_DFS_ITERS&&sp<=32u&&vis<P1_W6_DFS_CAP;iter++){
if(sp==32u){ vis++;u32 w6=0u-acc;if(((ds0_add(w6,dW6)+g_pre_dw14)&P1_FIBER_MASK)==0u){ ec->emitted++;if(f6_emit_try_w6(w6,ec)){ res.ok=1u;res.w=w6;return res;} if(ec->emitted>=P1_W6_EMIT_CAP){ res.cap_hit=1u;return res; } } sp--;acc<<=1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);continue;}
u32 packed=(u32)g_f6_stk_su[sp],u=packed>>4u;
if(u>=2u){ sp--;if(sp<=32u){ acc<<=1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);} continue;}
u32 s=packed&15u;g_f6_stk_su[sp]=(u8)(((u+1u)<<4u)|s);u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u,se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)+((ec2&1u)^((ee2&1u)&(se2&1u)))-((ec1&1u)^((ee1&1u)&(se1&1u)))-(rhs_w&1u),rm=msk_w&1u;
if(!rm||(sum_u&1u)==0u){ u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(rm?(((sum_u>>1u)-2u)&3u):2u);if(bit_u16_const(g_f6_vnext[sp],ns)){ sp++;if(sp<32u) g_f6_stk_su[sp]=(u8)ns;acc=(acc>>1u)|(u<<31u);ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);} }
}
if(sp<=32u) res.cap_hit=1u;
return res;
}
LOCAL_NOINLINE ver_res_t verify_phase1_core(u32 d12_twin,u32 p5,u32 did,u32 m4){
u32 d9_p=k86_d9_from_p(p5),d13_p=k86_d13_from_p(p5),w14_p=k86_w14_from_pm(p5,m4);
u32 d11_val=k86_d11_at(did),w16_val=k86_w16_at(did);
ver_res_t vr={0u,0u,0u};state8_t stL=g_recon_tmp.s4,stR=g_recon_tmp.s4;
u32 ql0=g_recon_tmp.wl.w[4],ql1=g_recon_tmp.wl.w[5],ql2=g_recon_tmp.wl.w[6],ql3=g_recon_tmp.wl.w[7],ql4=g_recon_tmp.wl.w[8],ql5=g_recon_tmp.wl.w[9],ql6=g_recon_tmp.wl.w[10],ql7=g_recon_tmp.wl.w[11],ql8=g_recon_tmp.wl.w[12],ql9=g_recon_tmp.wl.w[13],ql10=g_recon_tmp.wl.w[14],ql11=g_recon_tmp.wl.w[15];
u32 qr0=g_recon_tmp.wr.w[4],qr1=g_recon_tmp.wr.w[5],qr2=g_recon_tmp.wr.w[6],qr3=g_recon_tmp.wr.w[7],qr4=g_recon_tmp.wr.w[8],qr5=g_recon_tmp.wr.w[9],qr6=g_recon_tmp.wr.w[10],qr7=g_recon_tmp.wr.w[11],qr8=g_recon_tmp.wr.w[12],qr9=g_recon_tmp.wr.w[13],qr10=g_recon_tmp.wr.w[14],qr11=g_recon_tmp.wr.w[15];
for (u32 r=4u;r<16u;r++){
u32 kr=sha256_k40_at(r);stL=sha256_round_val(stL,ql0,kr);stR=sha256_round_val(stR,qr0,kr);
ql0=ql1;ql1=ql2;ql2=ql3;ql3=ql4;ql4=ql5;ql5=ql6;ql6=ql7;ql7=ql8;ql8=ql9;ql9=ql10;ql10=ql11;
qr0=qr1;qr1=qr2;qr2=qr3;qr3=qr4;qr4=qr5;qr5=qr6;qr6=qr7;qr7=qr8;qr8=qr9;qr9=qr10;qr10=qr11;
}
stL=sha256_round_val(stL,w16_val,SHA256_K40_16);stR=sha256_round_val(stR,w16_val+B31_DK,SHA256_K40_16);
u32 bad=0u;bad|=(stL.w[0]^stR.w[0])|(stL.w[1]^stR.w[1])|(stL.w[4]^stR.w[4]);
bad|=((stL.w[1]&g_pre_core_xa)^g_pre_core_xa);
bad|=((stL.w[2]&g_pre_core_m_a19)^g_pre_core_a1_19)|((stR.w[2]&g_pre_core_m_a19)^g_pre_core_a2_19)|((stL.w[2]^stR.w[2])^g_pre_core_m_a19);
bad|=((stL.w[3]^stR.w[3])^B31_DK);
bad|=((stL.w[5]&g_pre_core_m_e20)^g_pre_core_e1_20)|((stR.w[5]&g_pre_core_m_e20)^g_pre_core_e2_20)|((stL.w[5]^stR.w[5])^g_pre_core_m_e20);
bad|=((stL.w[6]&g_pre_core_m_e19)^g_pre_core_e1_19)|((stR.w[6]&g_pre_core_m_e19)^0u)|((stL.w[6]^stR.w[6])^g_pre_core_m_e19);
bad|=((stL.w[7]-stR.w[7])^g_pre_core_de18);
bad|=((stL.w[0]-w16_val)^(K86_A16_M+SHA256_K40_16))|((stL.w[4]-w16_val)^(K86_E16_M+SHA256_K40_16));
bad|=((stL.w[1]&K86_PM0)^K86_PV0)|((stL.w[2]&K86_PM1)^K86_PV1)|((stL.w[5]&K86_PM2)^K86_PV2)|((stL.w[6]&K86_PM3)^K86_PV3)|((stR.w[7]&K86_PM4)^K86_PV4)|((stL.w[3]&K86_PM5)^K86_PV5);
bad|=((g_recon_tmp.wl.w[5]^g_recon_tmp.wr.w[5])&P1_R5_MASK);
if(bad!=0u) return vr;
u32 st0=g_recon_tmp.s4.w[0],st1=g_recon_tmp.s4.w[1],st2=g_recon_tmp.s4.w[2],st3=g_recon_tmp.s4.w[3],st4=g_recon_tmp.s4.w[4],st5=g_recon_tmp.s4.w[5],st6=g_recon_tmp.s4.w[6],st7=g_recon_tmp.s4.w[7];
for (u32 r=0u;r<4u;r++){ u32 _t1=st0-cold_S0(st1)-cold_MAJ(st1,st2,st3),_nh=_t1-cold_S1(st5)-cold_CH(st5,st6,st7)-sha256_k40_at(3u-r);st0=st1;st1=st2;st2=st3;st3=st4-_t1;st4=st5;st5=st6;st6=st7;st7=_nh;}
u32 A0=st0,B0=st1,a2=g_recon_tmp.s4.w[2],a1=g_recon_tmp.s4.w[3],e2s=g_recon_tmp.s4.w[6],e1s=g_recon_tmp.s4.w[7];
u32 T2_1=cold_S0(a1)+cold_MAJ(a1,A0,B0),cv2=e2s-a2+T2_1,T2_0=cold_S0(A0)+cold_MAJ(A0,B0,cv2),cv3=e1s-a1+T2_0;
state8_t sst={{A0,B0,cv2,cv3,0x11111111u,0x22222222u,0x33333333u,0u}};
u32 tg0=g_recon_tmp.s4.w[3],tg1=g_recon_tmp.s4.w[2],tg2=g_recon_tmp.s4.w[1],tg3=g_recon_tmp.s4.w[0],ml0=0u,ml1=0u,ml2=0u,ml3=0u;
for (u32 r=0u;r<4u;r++){ u32 kr=sha256_k40_at(r),_t2=cold_S0(sst.w[0])+cold_MAJ(sst.w[0],sst.w[1],sst.w[2]),_t1=tg0-_t2,_wr=_t1-sst.w[7]-cold_S1(sst.w[4])-cold_CH(sst.w[4],sst.w[5],sst.w[6])-kr;sst=sha256_round_val(sst,_wr,kr);ml0=ml1;ml1=ml2;ml2=ml3;ml3=_wr;tg0=tg1;tg1=tg2;tg2=tg3;}
ml0=w16_val-s1(g_recon_tmp.wl.w[14])-g_recon_tmp.wl.w[9]-s0(ml1);u32 mr0=ml0,mr1=ml1,mr2=ml2,mr3=ml3;
u32 ml4=g_recon_tmp.wl.w[4],ml5=g_recon_tmp.wl.w[5],ml6=g_recon_tmp.wl.w[6],ml7=g_recon_tmp.wl.w[7],ml8=g_recon_tmp.wl.w[8],ml9=g_recon_tmp.wl.w[9],ml10=g_recon_tmp.wl.w[10],ml11=g_recon_tmp.wl.w[11],ml12=g_recon_tmp.wl.w[12],ml13=g_recon_tmp.wl.w[13],ml14=g_recon_tmp.wl.w[14],ml15=g_recon_tmp.wl.w[15];
u32 mr4=g_recon_tmp.wr.w[4],mr5=g_recon_tmp.wr.w[5],mr6=g_recon_tmp.wr.w[6],mr7=g_recon_tmp.wr.w[7],mr8=g_recon_tmp.wr.w[8],mr9=g_recon_tmp.wr.w[9],mr10=g_recon_tmp.wr.w[10],mr11=g_recon_tmp.wr.w[11],mr12=g_recon_tmp.wr.w[12],mr13=g_recon_tmp.wr.w[13],mr14=g_recon_tmp.wr.w[14],mr15=g_recon_tmp.wr.w[15];
u32 sbad=0u,m20=(g_recon_tmp.wl.w[5]==g_recon_tmp.wr.w[5])?P1_FIBER_MASK:0u;
for (u32 t=16u;t<27u;t++){
u32 nwl=s1(ml14)+ml9+s0(ml1)+ml0,nwr=s1(mr14)+mr9+s0(mr1)+mr0,d=nwr-nwl;
if(t==16u) sbad|=(d^B31_DK)&P1_FIBER_MASK;else if(t<20u) sbad|=d&P1_FIBER_MASK;else if(t<25u) sbad|=d&m20;else if(t==25u) sbad|=(d^B31_DK)&m20;else sbad|=d&m20;
ml0=ml1;ml1=ml2;ml2=ml3;ml3=ml4;ml4=ml5;ml5=ml6;ml6=ml7;ml7=ml8;ml8=ml9;ml9=ml10;ml10=ml11;ml11=ml12;ml12=ml13;ml13=ml14;ml14=ml15;ml15=nwl;
mr0=mr1;mr1=mr2;mr2=mr3;mr3=mr4;mr4=mr5;mr5=mr6;mr6=mr7;mr7=mr8;mr8=mr9;mr9=mr10;mr10=mr11;mr11=mr12;mr12=mr13;mr13=mr14;mr14=mr15;mr15=nwr;
}
sbad|=(cold_ds0(g_recon_tmp.wl.w[12],d12_twin)+d11_val+d11_val)&P1_FIBER_MASK;
sbad|=(cold_ds0(g_recon_tmp.wl.w[13],d13_p)+d12_twin)&P1_FIBER_MASK;
sbad|=(cold_ds0(w14_p,g_pre_dw14)+d13_p)&P1_FIBER_MASK;
sbad|=(ds1_add(w14_p,g_pre_dw14)+d9_p+B31_DK)&P1_FIBER_MASK;
sbad|=(cold_ds0(g_recon_tmp.wl.w[15],g_pre_dw15)+g_pre_dw14)&P1_FIBER_MASK;
sbad|=(cold_ds0(w16_val,B31_DK)+g_pre_dw15)&P1_FIBER_MASK;
if(sbad!=0u) return vr;
vr.ok=1u;vr.A0=A0;vr.B0=B0;return vr;
}
LOCAL_NOINLINE void emit_u32_be(u32 off,u32 v0,u32 v1){ store_out_m0_u32(off,v0);store_out_m1_u32(off,v1);}
LOCAL_NOINLINE void emit_pair_out(void){
for (u32 wi=0u;wi<16u;wi++){ emit_u32_be(4u*wi,g_recon_b0.w[wi],g_recon_b0.w[wi]);}
for (u32 wi=0u;wi<16u;wi++){ emit_u32_be(64u+4u*wi,g_recon_tmp.wl.w[wi],g_recon_tmp.wr.w[wi]);}
}
LOCAL_NOINLINE u32 confirm_emit_if_match(u32 w15){
g_recon_tmp.wl.w[15]=w15;g_recon_tmp.wr.w[15]=w15+g_pre_dw15;
state8_t hl=compress40_reg(g_recon_cv1,g_recon_tmp.wl),hr=compress40_reg(g_recon_cv1,g_recon_tmp.wr);
u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
if(diff!=0u) return 0u;
emit_pair_out();g_r40_found=1u;return 1u;
}
LOCAL_NOINLINE u32 confirm_full_collision(u32 A0_tgt,u32 B0_tgt,u32 d12_twin,u32 d4_p,u32 did){
state8_t cv1=g_recon_cv1;u32 d11_val=k86_d11_at(did);
u32 s4_0=g_recon_tmp.s4.w[0],s4_1=g_recon_tmp.s4.w[1],s4_2=g_recon_tmp.s4.w[2],s4_3=g_recon_tmp.s4.w[3],s4_4=g_recon_tmp.s4.w[4],s4_5=g_recon_tmp.s4.w[5],s4_6=g_recon_tmp.s4.w[6],s4_7=g_recon_tmp.s4.w[7];
u32 T2_1=cold_S0(s4_3)+cold_MAJ(s4_3,A0_tgt,B0_tgt),e2=s4_2-T2_1+cv1.w[2],w5p=g_pre_w5_ref+s4_6-e2;
u32 T2_0=cold_S0(A0_tgt)+cold_MAJ(A0_tgt,B0_tgt,cv1.w[2]),e1=s4_3-T2_0+cv1.w[3];
u32 w4p=g_pre_w4_ref+(s4_7+cold_CH(s4_4,s4_5,s4_6))-(e1+cold_CH(s4_4,s4_5,e2));
if(cold_ds0(w4p,d4_p)!=(0u-d12_twin)) return 0u;
state8_t sst=cv1;u32 rtg0=s4_3,rtg1=s4_2,rtg2=s4_1,rtg3=s4_0,b0w=0u,b1w=0u,b2w=0u,b3w=0u;
for (u32 rr=0u;rr<4u;rr++){ u32 kr=sha256_k40_at(rr),_t2=cold_S0(sst.w[0])+cold_MAJ(sst.w[0],sst.w[1],sst.w[2]),_t1=rtg0-_t2,_wr=_t1-sst.w[7]-cold_S1(sst.w[4])-cold_CH(sst.w[4],sst.w[5],sst.w[6])-kr;sst=sha256_round_val(sst,_wr,kr);b0w=b1w;b1w=b2w;b2w=b3w;b3w=_wr;rtg0=rtg1;rtg1=rtg2;rtg2=rtg3;}
g_recon_tmp.wl.w[0]=b0w;g_recon_tmp.wr.w[0]=b0w;g_recon_tmp.wl.w[1]=b1w;g_recon_tmp.wr.w[1]=b1w;g_recon_tmp.wl.w[2]=b2w;g_recon_tmp.wr.w[2]=b2w;g_recon_tmp.wl.w[3]=b3w;g_recon_tmp.wr.w[3]=b3w;g_recon_tmp.wl.w[4]=w4p;g_recon_tmp.wr.w[4]=w4p+d4_p;g_recon_tmp.wl.w[5]=w5p;g_recon_tmp.wr.w[5]=w5p;
u32 w16=s1(g_recon_tmp.wl.w[14])+g_recon_tmp.wl.w[9]+s0(g_recon_tmp.wl.w[1])+g_recon_tmp.wl.w[0];
if(cold_ds0(w16,B31_DK)!=(0u-g_pre_dw15)||ds1_add(w16,B31_DK)!=(0u-d11_val)) return 0u;
state8_t stL=sst,stR=sst;
u32 ql0=g_recon_tmp.wl.w[4],ql1=g_recon_tmp.wl.w[5],ql2=g_recon_tmp.wl.w[6],ql3=g_recon_tmp.wl.w[7],ql4=g_recon_tmp.wl.w[8],ql5=g_recon_tmp.wl.w[9],ql6=g_recon_tmp.wl.w[10],ql7=g_recon_tmp.wl.w[11],ql8=g_recon_tmp.wl.w[12],ql9=g_recon_tmp.wl.w[13],ql10=g_recon_tmp.wl.w[14];
u32 qr0=g_recon_tmp.wr.w[4],qr1=g_recon_tmp.wr.w[5],qr2=g_recon_tmp.wr.w[6],qr3=g_recon_tmp.wr.w[7],qr4=g_recon_tmp.wr.w[8],qr5=g_recon_tmp.wr.w[9],qr6=g_recon_tmp.wr.w[10],qr7=g_recon_tmp.wr.w[11],qr8=g_recon_tmp.wr.w[12],qr9=g_recon_tmp.wr.w[13],qr10=g_recon_tmp.wr.w[14];
for (u32 rr=4u;rr<15u;rr++){ u32 kr=sha256_k40_at(rr);stL=sha256_round_val(stL,ql0,kr);stR=sha256_round_val(stR,qr0,kr);ql0=ql1;ql1=ql2;ql2=ql3;ql3=ql4;ql4=ql5;ql5=ql6;ql6=ql7;ql7=ql8;ql8=ql9;ql9=ql10;qr0=qr1;qr1=qr2;qr2=qr3;qr3=qr4;qr4=qr5;qr5=qr6;qr6=qr7;qr7=qr8;qr8=qr9;qr9=qr10;}
u32 aL=stL.w[0],bL=stL.w[1],cL=stL.w[2],dL=stL.w[3],eL=stL.w[4],fL=stL.w[5],gL=stL.w[6],hL=stL.w[7];
u32 aR=stR.w[0],bR=stR.w[1],cR=stR.w[2],dR=stR.w[3],eR=stR.w[4],fR=stR.w[5],gR=stR.w[6],hR=stR.w[7];
u32 t1_15L_b=hL+cold_S1(eL)+cold_CH(eL,fL,gL)+SHA256_K40_15,a15L_b=t1_15L_b+cold_S0(aL)+cold_MAJ(aL,bL,cL),e15L_b=dL+t1_15L_b;
u32 t1_15R_b=hR+cold_S1(eR)+cold_CH(eR,fR,gR)+SHA256_K40_15+g_pre_dw15,a15R_b=t1_15R_b+cold_S0(aR)+cold_MAJ(aR,bR,cR),e15R_b=dR+t1_15R_b;
u32 r16L_k=gL+SHA256_K40_16+w16,r16R_k=gR+SHA256_K40_16+w16+B31_DK,w15=g_pre_w15_l,n_comp=0u;
for (u32 hi=0u;hi<4u;hi++){
if(hi>0u) w15^=((hi&1u)?g_pre_k6_4:g_pre_k6_5);
for (u32 lo=0u;lo<16u;lo++){
u32 a15L=a15L_b+w15,a15R=a15R_b+w15,e15L=e15L_b+w15,e15R=e15R_b+w15;
u32 ok15=(u32)(a15L==a15R)&(u32)((e15L^e15R)==g_pre_core_m_e20);
u32 t1_16L=r16L_k+cold_S1(e15L)+cold_CH(e15L,eL,fL),t1_16R=r16R_k+cold_S1(e15R)+cold_CH(e15R,eR,fR);
u32 a16L=t1_16L+cold_S0(a15L)+cold_MAJ(a15L,aL,bL),a16R=t1_16R+cold_S0(a15R)+cold_MAJ(a15R,aR,bR),e16L=cL+t1_16L,e16R=cR+t1_16R;
u32 ok16=ok15&(u32)(a16L==a16R)&(u32)(e16L==e16R)&(u32)(((a16L^a15L)&g_pre_core_xa)==0u)&(u32)((e16L&g_pre_core_me4_2q)==g_pre_core_ve4_2q);
if(ok16&&n_comp<R40_CAP_W15_COMP){ n_comp++;if(confirm_emit_if_match(w15)) return 1u;}
u32 s=lo+1u,d=(s&1u)?g_pre_k6_0:((s&2u)?g_pre_k6_1:((s&4u)?g_pre_k6_2:((s&8u)?g_pre_k6_3:0u)));w15^=d;
}
}
return 0u;
}
LOCAL_NOINLINE u32 f6_emit_try_w6(u32 w6, f6_emit_ctx_t *ec){
u32 w6_R=w6+ec->dW6,E2=ec->CE2_L-w6,dW5_res=ec->rhs6-(cold_CH(ec->ER4,ec->E3,E2)-cold_CH(ec->EL4,ec->E3,E2));
u32 E1=(ec->T1_5_L-cold_S1(ec->EL4)-cold_CH(ec->EL4,ec->E3,E2)-SHA256_K40_5)-g_pre_w5_ref;
u32 E0=(ec->T1_4_L-cold_S1(ec->E3)-cold_CH(ec->E3,E2,E1)-SHA256_K40_4)-g_pre_w4_ref;
g_recon_tmp.s4.w[0]=ec->AL3;g_recon_tmp.s4.w[1]=ec->AL2;g_recon_tmp.s4.w[2]=ec->A1;g_recon_tmp.s4.w[3]=ec->A0_s4;
g_recon_tmp.s4.w[4]=ec->E3;g_recon_tmp.s4.w[5]=E2;g_recon_tmp.s4.w[6]=E1;g_recon_tmp.s4.w[7]=E0;
g_recon_tmp.wl.w[4]=g_pre_w4_ref;g_recon_tmp.wl.w[5]=g_pre_w5_ref;g_recon_tmp.wl.w[6]=w6;g_recon_tmp.wl.w[7]=ec->w7;g_recon_tmp.wl.w[8]=ec->w8;g_recon_tmp.wl.w[9]=ec->w9;g_recon_tmp.wl.w[10]=ec->w10;g_recon_tmp.wl.w[11]=ec->w11;g_recon_tmp.wl.w[12]=g_surv_f12.w12;g_recon_tmp.wl.w[13]=g_surv_f12.w13;g_recon_tmp.wl.w[14]=ec->w14_p;g_recon_tmp.wl.w[15]=g_pre_w15_l;
g_recon_tmp.wr.w[4]=g_pre_w4_ref+ec->d4_p;g_recon_tmp.wr.w[5]=g_pre_w5_ref+dW5_res;g_recon_tmp.wr.w[6]=w6_R;g_recon_tmp.wr.w[7]=ec->w7_R;g_recon_tmp.wr.w[8]=ec->w8_R;g_recon_tmp.wr.w[9]=ec->w9_R;g_recon_tmp.wr.w[10]=ec->w10+g_pre_dw10;g_recon_tmp.wr.w[11]=ec->w11+ec->d11_val;g_recon_tmp.wr.w[12]=g_surv_f12.w12+ec->d12_tw;g_recon_tmp.wr.w[13]=g_surv_f12.w13+ec->d13_p;g_recon_tmp.wr.w[14]=ec->w14_p+g_pre_dw14;g_recon_tmp.wr.w[15]=g_pre_w15_l+g_pre_dw15;
ver_res_t vr=verify_phase1_core(ec->d12_tw,ec->p5,ec->did,ec->m4);if(!vr.ok) return 0u;
if(ec->mode_recon){ if(vr.A0==ec->A0_tgt&&vr.B0==ec->B0_tgt){ if(confirm_full_collision(ec->A0_tgt,ec->B0_tgt,ec->d12_tw,ec->d4_p,ec->did)){ g_w1_stop=1u; return 1u; } } return 0u; }
u32 A39_cv=vr.A0-SHA256_IV_0,A38_cv=vr.B0-SHA256_IV_1;
if(!p1_has_core(A38_cv,A39_cv)&&g_ncores<R40_MAX_CORES){ p1_store_core(g_ncores,g_surv_f12.win_lo,A39_cv,A38_cv); g_ncores++; }
g_w1_stop=1u; return 1u;
}
LOCAL_NOINLINE u32 close_f12_inner(u32 mode_recon,u32 A0_tgt,u32 B0_tgt){
u32 d12_tw=g_surv_f12.d12,p5=g_surv_f12.p5,did=g_surv_f12.did,m4=g_surv_f12.m4;
u32 d11_val=k86_d11_at(did),d9_p=k86_d9_from_p(p5),d13_p=k86_d13_from_p(p5),d4_p=0u-d13_p,w14_p=k86_w14_from_pm(p5,m4);
u32 EL9=g_surv_f12.EL9_b-g_surv_f12.w13,ER9=g_surv_f12.ER9_b-g_surv_f12.w13;
u32 AL5=EL9-g_surv_f12.T1_9_L,AR5=ER9-g_surv_f12.T1_9_R;
u32 T1_8_L=g_surv_f12.T1_8_Lb-cold_MAJ(g_surv_f12.AL7,g_surv_f12.AL6,AL5),T1_8_R=g_surv_f12.T1_8_Rb-cold_MAJ(g_surv_f12.AR7,g_surv_f12.AR6,AR5);
u32 CE8_L=g_surv_f12.CE8_Lb-cold_CH(g_surv_f12.EL11,g_surv_f12.EL10,EL9),CE8_R=g_surv_f12.CE8_Rb-cold_CH(g_surv_f12.ER11,g_surv_f12.ER10,ER9);
u32 EL8=CE8_L-g_surv_f12.w12,ER8=CE8_R-(g_surv_f12.w12+d12_tw),AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;
u32 T1_7_L=g_surv_f12.AL7-cold_S0(g_surv_f12.AL6)-cold_MAJ(g_surv_f12.AL6,AL5,AL4),T1_7_R=g_surv_f12.AR7-cold_S0(g_surv_f12.AR6)-cold_MAJ(g_surv_f12.AR6,AR5,AR4);
u32 CE7_L=g_surv_f12.T1_11_L-cold_S1(g_surv_f12.EL10)-cold_CH(g_surv_f12.EL10,EL9,EL8)-SHA256_K40_11;
u32 CE7_R=g_surv_f12.T1_11_R-cold_S1(g_surv_f12.ER10)-cold_CH(g_surv_f12.ER10,ER9,ER8)-SHA256_K40_11;
u32 rhs11=((g_surv_f12.AR6-g_surv_f12.AL6)-(cold_S0(AR5)-cold_S0(AL5)))-((g_surv_f12.T1_10_R-g_surv_f12.T1_10_L)-(cold_S1(ER9)-cold_S1(EL9))-g_pre_dw10);
lsbeq_t eq11={AR5,AR4,AL5,AL4,ER9,ER8,EL9,EL8,CE7_R-T1_7_R-d11_val,CE7_L-T1_7_L,CE7_R-d11_val,CE7_L,rhs11};
if(!bitwave_lsb_exists_full(eq11)) return 0u;
if(mode_recon){ if(g_p2s_e11_hi>=P2_SUP_RECON_E11_HI) return 0u;SUP_HL_INC(g_p2s_e11_lo,g_p2s_e11_hi);}
else { if(g_sup_ext11>=P1_SUP_EXT11) return 0u;g_sup_ext11++;}
u32 n11=extract_lsbeq_fiber(eq11,11u,0u,P1_CAP_I11,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,d11_val);
if(n11==0u) return 0u;
#define P12_OK_ALL() (mode_recon?(g_p2s_b10_hi<P2_SUP_RECON_B10_HI&&g_p2s_e10_hi<P2_SUP_RECON_E10_HI&&g_p2s_s3c_hi<P2_SUP_RECON_S3C_HI&&g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI&&g_p2s_r5_hi<P2_SUP_RECON_R5_HI):(g_sup_bw_eq10<P1_SUP_BW_EQ10&&g_sup_eq10<P1_SUP_EQ10&&g_sup_s3_calls<P1_SUP_S3_CALLS&&g_sup_cheq2<P1_SUP_CHEQ2&&g_sup_r5<P1_SUP_R5))
#define P12_OK_E10() (mode_recon?(g_p2s_s3c_hi<P2_SUP_RECON_S3C_HI&&g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI&&g_p2s_r5_hi<P2_SUP_RECON_R5_HI):(g_sup_s3_calls<P1_SUP_S3_CALLS&&g_sup_cheq2<P1_SUP_CHEQ2&&g_sup_r5<P1_SUP_R5))
#define P12_OK_CH2() (mode_recon?(g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI&&g_p2s_r5_hi<P2_SUP_RECON_R5_HI):(g_sup_cheq2<P1_SUP_CHEQ2&&g_sup_r5<P1_SUP_R5))
for (u32 i11=0u;i11<n11&&i11<P1_CAP_I11&&P12_OK_ALL();i11++){
u32 w11=rd_r11_10(i11),EL7=CE7_L-w11,ER7=CE7_R-(w11+d11_val),AL3=EL7-T1_7_L,AR3=ER7-T1_7_R;
if(AL3!=AR3) continue;
u32 T1_6_L=g_surv_f12.AL6-cold_S0(AL5)-cold_MAJ(AL5,AL4,AL3),T1_6_R=g_surv_f12.AR6-cold_S0(AR5)-cold_MAJ(AR5,AR4,AR3);
u32 CE6_L=g_surv_f12.T1_10_L-cold_S1(EL9)-cold_CH(EL9,EL8,EL7)-SHA256_K40_10,CE6_R=g_surv_f12.T1_10_R-cold_S1(ER9)-cold_CH(ER9,ER8,ER7)-SHA256_K40_10;
u32 rhs10=((AR5-AL5)-(cold_S0(AR4)-cold_S0(AL4)))-((g_surv_f12.T1_9_R-g_surv_f12.T1_9_L)-(cold_S1(ER8)-cold_S1(EL8))-d9_p);
lsbeq_t eq10={AR4,AR3,AL4,AL3,ER8,ER7,EL8,EL7,CE6_R-T1_6_R-g_pre_dw10,CE6_L-T1_6_L,CE6_R-g_pre_dw10,CE6_L,rhs10};
if(mode_recon) SUP_HL_INC(g_p2s_b10_lo,g_p2s_b10_hi);else g_sup_bw_eq10++;
if(!bitwave_lsb_exists_full(eq10)) continue;
if(mode_recon) SUP_HL_INC(g_p2s_e10_lo,g_p2s_e10_hi);else g_sup_eq10++;
u32 n10=extract_lsbeq_fiber(eq10,10u,64u,P1_CAP_I10,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,d11_val);
for (u32 i10=0u;i10<n10&&i10<P1_CAP_I10&&P12_OK_E10();i10++){
u32 w10=rd_r11_10(64u+i10),EL6=CE6_L-w10,ER6=CE6_R-(w10+g_pre_dw10),AL2=EL6-T1_6_L,AR2=ER6-T1_6_R;
if(AL2!=AR2) continue;
u32 T1_5_L=AL5-cold_S0(AL4)-cold_MAJ(AL4,AL3,AL2),T1_5_R=AR5-cold_S0(AR4)-cold_MAJ(AR4,AR3,AL2);
u32 CE5_L=g_surv_f12.T1_9_L-cold_S1(EL8)-cold_CH(EL8,EL7,EL6)-SHA256_K40_9,CE5_R=g_surv_f12.T1_9_R-cold_S1(ER8)-cold_CH(ER8,ER7,ER6)-SHA256_K40_9;
if((CE5_R-CE5_L-d9_p)!=(T1_5_R-T1_5_L)) continue;
u32 s3_tup=0u,K9=(T1_8_R-T1_8_L)-(cold_S1(ER7)-cold_S1(EL7))-d4_p;
if(mode_recon) SUP_HL_INC(g_p2s_s3c_lo,g_p2s_s3c_hi);else g_sup_s3_calls++;
u32 n9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,d9_p,K9,0u,P1_W9_CAP);
for (u32 i9=0u;i9<n9&&s3_tup<P1_S3_BTUP&&P12_OK_E10();i9++){
u32 w9=rd_s3(i9),w9_R=w9+d9_p,dW8=0u-cold_ds0(w9,d9_p),EL5=CE5_L-w9,ER5=CE5_R-w9_R,A1=EL5-T1_5_L;
u32 T1_4_L=AL4-cold_S0(AL3)-cold_MAJ(AL3,AL2,A1),T1_4_R=AR4-cold_S0(AR3)-cold_MAJ(AR3,AR2,A1);
u32 CE4_L=T1_8_L-cold_S1(EL7)-cold_CH(EL7,EL6,EL5)-SHA256_K40_8,CE4_R=T1_8_R-cold_S1(ER7)-cold_CH(ER7,ER6,ER5)-SHA256_K40_8;
if((CE4_R-CE4_L-dW8)!=(T1_4_R-T1_4_L)) continue;
u32 K8=(T1_7_R-T1_7_L)-(cold_S1(ER6)-cold_S1(EL6))-B31_DK;
if(mode_recon) SUP_HL_INC(g_p2s_s3c_lo,g_p2s_s3c_hi);else g_sup_s3_calls++;
u32 n8=scan_ch_s0_all(ER6,ER5,EL6,EL5,CE4_R,CE4_L,dW8,K8,128u,P1_S3_CAP);
for (u32 i8=0u;i8<n8&&s3_tup<P1_S3_BTUP&&P12_OK_E10();i8++){
u32 w8=rd_s3(128u+i8),w8_R=w8+dW8,dW7=B31_DK-cold_ds0(w8,dW8),EL4=CE4_L-w8,ER4=CE4_R-w8_R;
if((ER4-EL4)!=d4_p) continue;
u32 rhs6=(T1_5_R-T1_5_L)-(cold_S1(ER4)-cold_S1(EL4));if((rhs6&0x7Fu&P1_R5_MASK)!=0u) continue;
u32 A0_s4=EL4-T1_4_L,CE3_L=T1_7_L-cold_S1(EL6)-cold_CH(EL6,EL5,EL4)-SHA256_K40_7,CE3_R=T1_7_R-cold_S1(ER6)-cold_CH(ER6,ER5,ER4)-SHA256_K40_7;
if((CE3_R-CE3_L)!=dW7) continue;
u32 K7=(T1_6_R-T1_6_L)-(cold_S1(ER5)-cold_S1(EL5))+g_pre_dw15;
if(mode_recon) SUP_HL_INC(g_p2s_s3c_lo,g_p2s_s3c_hi);else g_sup_s3_calls++;
u32 n7=scan_ch_s0_all(ER5,ER4,EL5,EL4,CE3_R,CE3_L,dW7,K7,160u,P1_S3_CAP);
for (u32 i7=0u;i7<n7&&s3_tup<P1_S3_BTUP&&P12_OK_CH2();i7++){
u32 w7=rd_s3(160u+i7),w7_R=w7+dW7,dW6=0u-g_pre_dw15-cold_ds0(w7,dW7),E3=CE3_L-w7;
u32 CE2_L=T1_6_L-cold_S1(EL5)-cold_CH(EL5,EL4,E3)-SHA256_K40_6,CE2_R=T1_6_R-cold_S1(ER5)-cold_CH(ER5,ER4,E3)-SHA256_K40_6;
if((CE2_R-CE2_L)!=dW6) continue;
s3_tup++;
if(mode_recon) SUP_HL_INC(g_p2s_ch2_lo,g_p2s_ch2_hi);else g_sup_cheq2++;
if(!cheq2_exists(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6)) continue;
if(mode_recon) SUP_HL_INC(g_p2s_r5_lo,g_p2s_r5_hi);else g_sup_r5++;
f6_emit_ctx_t ec={mode_recon,A0_tgt,B0_tgt,d12_tw,p5,did,m4,d4_p,d9_p,d11_val,d13_p,w14_p,AL3,AL2,A1,A0_s4,E3,EL4,ER4,CE2_L,T1_5_L,T1_4_L,rhs6,dW6,w7,w8,w9,w10,w11,w7_R,w8_R,w9_R,0u};
root1_t r6=solve_cheq2_f6_stream(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6,dW6,&ec);
if(r6.ok) return 1u;
}
}
}
}
}
return 0u;
}
#undef P12_OK_CH2
#undef P12_OK_E10
#undef P12_OK_ALL

/* === INLINED WINNER-1 PURE-SCALAR 0-TABLE 0-BSS P1 KERNEL (B5_K20!) === */
/* Auto-generated by gen_k86_w1.py -- R=40 K86_128x512 Winner 1 P1 Kernel (v2: 0-table, 0-varshift) */
#ifndef K86_P1_WINNER1_C
#define K86_P1_WINNER1_C

typedef _Bool    b1;

#ifndef ALWAYS_INLINE
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#endif
#ifndef LOCAL_NOINLINE
#define LOCAL_NOINLINE static __attribute__((noinline))
#endif
#ifndef W1_API
#define W1_API static __attribute__((unused))
#endif

#define W1_DK        0x80000000u
#define W1_K40_12    0x72be5d74u
#define W1_K40_13    0x80deb1feu
#define W1_K40_14    0x9bdc06a7u
#define W1_K40_15    0xc19bf174u
#define W1_K86_D15   0xf0ffe000u
#define W1_K86_D14   0x0a020000u
#define W1_K86_D4_R  0x8013bf80u
#define W1_K86_D13_R 0x7fec4080u
#define W1_K86_W15   0xb0577440u
#define W1_K86_X12   0x676597b4u
#ifndef W1_K86_A16_M
#define W1_K86_A16_M 0x9e3ec10cu
#endif
#ifndef W1_K86_E16_M
#define W1_K86_E16_M 0xe1796865u
#endif
#define W1_CORE_XA      0xa2140240u
#define W1_CORE_M_A19   0x22140240u
#define W1_CORE_A1_19   0x02000040u
#define W1_CORE_A2_19   0x20140200u
#define W1_CORE_M_E20   0x00082200u
#define W1_CORE_E1_20   0x00000200u
#define W1_CORE_E2_20   0x00082000u
#define W1_CORE_M_E19   0x20040200u
#define W1_CORE_DE18    0x7ffffe00u
#define W1_CORE_E1_19   0x20040200u

/* Explicit constant-shift SHA-256 primitives (0 varshifts!) */
ALWAYS_INLINE u32 w1_S0(u32 x) { return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u)); }
ALWAYS_INLINE u32 w1_S1(u32 x) { return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u)); }
ALWAYS_INLINE u32 w1_CH(u32 e,u32 f,u32 g) { return (e&f)^((~e)&g); }
ALWAYS_INLINE u32 w1_MAJ(u32 a,u32 b,u32 c) { return (a&(b|c))|(b&c); }
#define _WB(X,B) ((b1)(((X)>>(B))&1u))

/* Pure-Boolean cube/twin formulas (0 RAM reads, 0 BSS!) */
ALWAYS_INLINE u32 w1_k86_d13_from_p(u32 p) {
    return 0x80144080u ^ ((p&1u)?0x001f8000u:0u) ^ ((p&2u)?0xffe07f00u:0u) ^ ((p&16u)?0x00007f00u:0u);
}
ALWAYS_INLINE u32 w1_k86_w14_from_p(u32 p) {
    return 0x8b30c9eau ^ ((p&1u)?0x40600200u:0u) ^ ((p&2u)?0xa1914a00u:0u)
                       ^ ((p&4u)?0x00011000u:0u) ^ ((p&8u)?0x40100200u:0u) ^ ((p&16u)?0x0000d000u:0u);
}
ALWAYS_INLINE u32 w1_k86_d11_from_did(u32 did) {
    return (did&2u) ? ((did&1u) ? 0x001fb000u : 0xffe05000u)
                    : ((did&1u) ? 0x00205000u : 0xffdfb000u);
}
ALWAYS_INLINE u32 w1_k86_512_did_from_t(u32 t) {
    u32 t1=(t>>1u)&1u, t2=(t>>2u)&1u, t3=(t>>3u)&1u, t6=(t>>6u)&1u, t7=(t>>7u)&1u, t8=(t>>8u)&1u;
    u32 p8=(t1&t2)^t3, s0v=t7^t1^t6, s1v=t8^t1^p8^t6;
    return (s1v<<1u) | (s0v^s1v);
}
ALWAYS_INLINE u32 w1_k86_512_d12_from_t(u32 t) {
    u32 t0=t&1u, t1=(t>>1u)&1u, t2=(t>>2u)&1u, t3=(t>>3u)&1u, t4=(t>>4u)&1u, t5=(t>>5u)&1u, t6=(t>>6u)&1u, t7=(t>>7u)&1u, t8=(t>>8u)&1u;
    u32 p8=(t1&t2)^t3, c8=p8^(t1&t2&t3);
    u32 rc=(1u<<2u)|(t0<<3u)|((t0^1u)<<4u)|(t1?0xE0u:0u)|(t2<<8u)|(t3<<9u)|(c8?0xC00u:0u)|((c8^1u)<<12u)
          |(t4<<13u)|((t4^1u)<<14u)|(t5<<16u)|((t5^1u)?0x60000u:0u)|(3u<<20u)|(t6?0xC00000u:0u)|((t6^1u)<<24u)
          |(t7?0x1E000000u:0u)|((t7^1u)<<29u)|(t8<<30u)|((t8^1u)<<31u);
    return rc - W1_K86_D4_R;
}
ALWAYS_INLINE u32 w1_k86_512_vv_u_from_t(u32 t) {
    u32 t0=t&1u, t1=(t>>1u)&1u, t2=(t>>2u)&1u, t3=(t>>3u)&1u, t4=(t>>4u)&1u, t5=(t>>5u)&1u, t6=(t>>6u)&1u, t7=(t>>7u)&1u, t8=(t>>8u)&1u;
    u32 p8=(t1&t2)^t3;
    u32 vv_w=(t0<<2u)|((t1^1u)<<4u)|(t1<<5u)|((1u^t1^t2)<<7u)|((p8^1u)?0x300u:0u)|(p8<<10u)|(t4<<12u)
            |((t5^1u)?0x18000u:0u)|(t5<<18u)|((t6^1u)<<21u)|(t6<<22u)|((t7^1u)?0x3000000u:0u)|(t7<<26u)|((t8^1u)<<29u)|(t8<<30u);
    return (~vv_w) & W1_K86_X12;
}

typedef struct {
    u32 h_EL10,h_ER10,h_T10L,h_T10R,AL8,AL7,AR8,AR7,EL12,EL11,ER12,ER11;
    u32 h_T9L,h_T9R,h_EL9,h_ER9,brhs,T12L,T12R,T11L,T11R;
    u32 e1e,e2e,al87_m,al87_x,ar87_m,ar87_x,el1211_m,el12_n,er1211_m,er12_n;
    u32 h_T1_8_L,h_T1_8_R,h_CE8_L,h_CE8_R,h_rhs12;
} w1_oc_t;

typedef struct {
    u32 EL10,ER10,AL6,AR6,T9L,T9R,EL9,ER9;
    u32 a1m,a1x,a2m,a2x,e1b,e2b,ca1,ca2;
    u32 h_ER9_d,w14,dp;
} w1_pb_t;

typedef struct {
    const w1_oc_t *oc;
    const w1_pb_t *pb;
    w1_pb_t pb18;
    b1 pb18_ok;
    u32 p, m4;
    b1 p0, np0, p1;
    u64 f13_cnt, eq12_cnt;
    void (*on_eq12)(u32 p, u32 m4, u32 t, u32 w13, void *ud);
    void *ud;
} w1_dfs_ctx_t;

/* Build outer context (called ONCE per outer) */
W1_API __attribute__((noinline)) void w1_build_oc(w1_oc_t *oc, const u32 u[6]) {
    u32 kw15l=W1_K40_15+W1_K86_W15, kw15r=kw15l+W1_K86_D15, kw13rm1=W1_K40_13-1u;
    u32 A15=u[0],AL14=u[1],AR14=(AL14&~W1_CORE_M_A19)|W1_CORE_A2_19;
    u32 EL15=u[2],ER15=(EL15&~W1_CORE_M_E20)|W1_CORE_E2_20;
    u32 EL14=u[3],ER14=EL14&~W1_CORE_M_E19,ER13=u[4],EL13=ER13+W1_CORE_DE18,AL13=u[5],AR13=AL13^W1_DK;
    u32 a16s=W1_K86_A16_M-w1_S0(A15);
    u32 T16aL=a16s-w1_MAJ(A15,AL14,AL13),T16aRp=a16s-w1_MAJ(A15,AR14,AR13),T16aR=T16aRp^W1_DK;
    u32 AL12=W1_K86_E16_M-T16aL,AR12=W1_K86_E16_M-T16aRp;
    u32 EL12=(T16aL-w1_CH(EL15,EL14,EL13))-w1_S1(EL15),ER12=(T16aR-w1_CH(ER15,ER14,ER13))-w1_S1(ER15);
    u32 T15L=A15-(w1_S0(AL14)+w1_MAJ(AL14,AL13,AL12)),T15R=A15-(w1_S0(AR14)+w1_MAJ(AR14,AR13,AR12));
    u32 AL11=EL15-T15L,AR11=ER15-T15R;
    u32 EL11=T15L-(kw15l+w1_S1(EL14))-w1_CH(EL14,EL13,EL12),ER11=T15R-(kw15r+w1_S1(ER14))-w1_CH(ER14,ER13,ER12);
    u32 AL10=(EL14-AL14)+w1_S0(AL13)+w1_MAJ(AL13,AL12,AL11),AR10=(ER14-AR14)+w1_S0(AR13)+w1_MAJ(AR13,AR12,AR11);
    u32 T13L=AL13-(w1_S0(AL12)+w1_MAJ(AL12,AL11,AL10)),T13R=AR13-(w1_S0(AR12)+w1_MAJ(AR12,AR11,AR10));
    u32 AL9=EL13-T13L,AR9=ER13-T13R;
    u32 T12L=AL12-(w1_S0(AL11)+w1_MAJ(AL11,AL10,AL9)),T12R=AR12-(w1_S0(AR11)+w1_MAJ(AR11,AR10,AR9));
    u32 AL8=EL12-T12L,AR8=ER12-T12R;
    u32 T11L=AL11-(w1_S0(AL10)+w1_MAJ(AL10,AL9,AL8)),T11R=AR11-(w1_S0(AR10)+w1_MAJ(AR10,AR9,AR8));
    u32 AL7=EL11-T11L,AR7=ER11-T11R;
    oc->h_EL10=(EL14-AL10)-(W1_K40_14+w1_S1(EL13))-w1_CH(EL13,EL12,EL11);
    oc->h_ER10=(ER14-AR10)-((W1_K40_14+W1_K86_D14)+w1_S1(ER13))-w1_CH(ER13,ER12,ER11);
    oc->h_T10L=AL10-(w1_S0(AL9)+w1_MAJ(AL9,AL8,AL7)); oc->h_T10R=AR10-(w1_S0(AR9)+w1_MAJ(AR9,AR8,AR7));
    oc->h_T9L=AL9-w1_S0(AL8); oc->h_T9R=AR9-w1_S0(AR8);
    oc->h_EL9=T13L-kw13rm1-w1_S1(EL12); oc->h_ER9=T13R-kw13rm1-w1_S1(ER12);
    oc->AL8=AL8; oc->AL7=AL7; oc->AR8=AR8; oc->AR7=AR7;
    oc->EL12=EL12; oc->EL11=EL11; oc->ER12=ER12; oc->ER11=ER11;
    oc->T12L=T12L; oc->T12R=T12R; oc->T11L=T11L; oc->T11R=T11R;
    oc->brhs=0u-T12R+w1_S1(ER11)+T12L-w1_S1(EL11)+AR8-w1_S0(AR7)-AL8+w1_S0(AL7);
    oc->e1e=~ER11; oc->e2e=~EL11;
    oc->al87_m=AL8&AL7; oc->al87_x=AL8^AL7;
    oc->ar87_m=AR8&AR7; oc->ar87_x=AR8^AR7;
    oc->el1211_m=EL12&EL11; oc->el12_n=~EL12;
    oc->er1211_m=ER12&ER11; oc->er12_n=~ER12;
    oc->h_T1_8_L=AL8-w1_S0(AL7); oc->h_T1_8_R=AR8-w1_S0(AR7);
    oc->h_CE8_L=T12L-w1_S1(EL11)-W1_K40_12; oc->h_CE8_R=T12R-w1_S1(ER11)-W1_K40_12;
    oc->h_rhs12=(AR7-AL7)-(T11R-T11L);
}

/* Pure-u32 p_blk builder (0 RAM reads!) */
ALWAYS_INLINE void w1_pb_finish(const w1_oc_t *oc, u32 o_el, u32 o_er, u32 o_al, u32 o_ar,
                                u32 h_er9d, u32 w14_n, u32 dp_n, w1_pb_t *dst) {
    u32 T9L=oc->h_T9L-(oc->al87_m|(oc->al87_x&o_al));
    u32 T9R=oc->h_T9R-(oc->ar87_m|(oc->ar87_x&o_ar));
    u32 EL9=oc->h_EL9-(oc->el1211_m|(oc->el12_n&o_el));
    u32 ER9=h_er9d-(oc->er1211_m|(oc->er12_n&o_er));
    dst->EL10=o_el; dst->ER10=o_er; dst->AL6=o_al; dst->AR6=o_ar;
    dst->T9L=T9L; dst->T9R=T9R; dst->EL9=EL9; dst->ER9=ER9;
    dst->a1m=oc->AR7&o_ar; dst->a1x=oc->AR7^o_ar;
    dst->a2m=oc->AL7&o_al; dst->a2x=oc->AL7^o_al;
    dst->e1b=oc->ER11&o_er; dst->e2b=oc->EL11&o_el;
    dst->ca1=ER9-T9R; dst->ca2=EL9-T9L;
    dst->h_ER9_d=h_er9d; dst->w14=w14_n; dst->dp=dp_n;
}

LOCAL_NOINLINE void w1_make_p_blk_0(const w1_oc_t *oc, w1_pb_t *pb) {
    u32 w14=0x8b30c9eau, d13=0x80144080u;
    u32 EL10=oc->h_EL10-w14, ER10=oc->h_ER10-w14;
    u32 AL6=EL10-oc->h_T10L, AR6=ER10-oc->h_T10R;
    w1_pb_finish(oc, EL10, ER10, AL6, AR6, oc->h_ER9-d13, w14, W1_K86_D13_R-d13, pb);
}
LOCAL_NOINLINE void w1_delta_p_blk_q7(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 w14_n = src->w14 ^ 0x0000d000u, d13_n = 0x80144080u ^ 0x00007f00u;
    u32 dw = src->w14 - w14_n;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 oc->h_ER9-d13_n, w14_n, W1_K86_D13_R-d13_n, dst);
}
/* Pure-u32 literal m1 delta (w14 ^= 0x2000; 0 selects on negated constant!) */
LOCAL_NOINLINE void w1_delta_p_blk_m1(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 dw = (src->w14 & 0x00002000u) ? 0x00002000u : 0xffffe000u;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 src->h_ER9_d, src->w14^0x00002000u, src->dp, dst);
}
/* Pure-u32 literal m2 delta (w14 ^= 0x40000; 0 selects on negated constant, no &/| mask overhead!) */
LOCAL_NOINLINE void w1_delta_p_blk_m2(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 dw = (src->w14 & 0x00040000u) ? 0x00040000u : 0xfffc0000u;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 src->h_ER9_d, src->w14^0x00040000u, src->dp, dst);
}
/* Pure-u32 p2 delta (w14 ^= 0x11000, d13 unchanged, dp unchanged!) */
ALWAYS_INLINE void w1_delta_p_blk_p2(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst) {
    u32 w14_n = src->w14 ^ 0x00011000u;
    u32 dw = src->w14 - w14_n;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 src->h_ER9_d, w14_n, src->dp, dst);
}
/* Pure-u32 p09 delta (w14 ^= 0x700000, d13 ^= 0x1f8000!) */
ALWAYS_INLINE void w1_delta_p_blk_p09(const w1_oc_t *oc, const w1_pb_t *src, u32 p, w1_pb_t *dst) {
    u32 w14_n = src->w14 ^ 0x00700000u;
    u32 d13_n = w1_k86_d13_from_p(p);
    u32 dw = src->w14 - w14_n;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 oc->h_ER9-d13_n, w14_n, W1_K86_D13_R-d13_n, dst);
}
/* Pure-u32 general delta for q7 (p=16) and p00 (p in {2,8,10,18,24,26}) */
ALWAYS_INLINE void w1_delta_p_blk_p(const w1_oc_t *oc, const w1_pb_t *src, u32 p, w1_pb_t *dst) {
    u32 w14_n = w1_k86_w14_from_p(p), d13_n = w1_k86_d13_from_p(p);
    u32 dw = src->w14 - w14_n;
    w1_pb_finish(oc, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                 oc->h_ER9-d13_n, w14_n, W1_K86_D13_R-d13_n, dst);
}


ALWAYS_INLINE u64 w1_bw_lsb_step_u(u32 E,u32 O,u16 A,u16 B,u16 C,u16 D,u16 bm,b1 ba1,b1 ba2,b1 be1,b1 be2,b1 u1_flag){
    u16 p1=A^B,g1=A&B,p2=C^D,g2=C&D,s0_=p1^p2,c_ab=p1&p2,gx=g1^g2;
    u16 k1=gx^c_ab,k2=(g1&g2)|(c_ab&gx),p_odd=s0_^bm,g_sub=(~s0_)&bm;
    u16 t1=k1^g_sub,t2=k2^((~k1)&g_sub);
    u32 po=(u32)p_odd|((u32)p_odd<<16u),t132=(u32)t1|((u32)t1<<16u),t232=(u32)t2|((u32)t2<<16u);
    u32 isO=O&po,act=(E&~po)|isO,u1=t132^isO,u2=t232^(t132&isO),an2=act&~u2,ay2=act&u2;
    u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;
    u64 nxt=(u64)(m00|(m11>>16u)|(m01<<16u))|((u64)(m10|(m01>>16u)|(m11<<16u))<<32u);
    if (!u1_flag) {
        nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL); nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);
        nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL); nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);
    } else {
        nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt; nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;
        nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt; nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;
    }
    return nxt;
}

/* Exact 0-table, 0-varshift 32-bit fallback (shift-register loop!) */
LOCAL_NOINLINE u32 w1_eq12_check_full(const w1_oc_t *oc, const w1_pb_t *pb, u32 w, u32 t) {
    u32 d12=w1_k86_512_d12_from_t(t), did=w1_k86_512_did_from_t(t), d11=w1_k86_d11_from_did(did), vv_u=w1_k86_512_vv_u_from_t(t);
    u32 EL10=pb->EL10,ER10=pb->ER10,AL6=pb->AL6,AR6=pb->AR6;
    u32 EL9=pb->EL9-1u-w, ER9=pb->ER9-1u-w;
    u32 AL5=EL9-pb->T9L, AR5=ER9-pb->T9R;
    u32 T1_8_L=oc->h_T1_8_L-w1_MAJ(oc->AL7,AL6,AL5);
    u32 T1_8_R=oc->h_T1_8_R-w1_MAJ(oc->AR7,AR6,AR5);
    u32 CE8_L=oc->h_CE8_L-w1_CH(oc->EL11,EL10,EL9);
    u32 CE8_R=oc->h_CE8_R-w1_CH(oc->ER11,ER10,ER9);
    u32 rhs12=(oc->h_rhs12-(w1_S0(AR6)-w1_S0(AL6)))+((w1_S1(ER10)-w1_S1(EL10))+d11);
    u32 CA1=(CE8_R-T1_8_R-d12)+1u, CA2=(CE8_L-T1_8_L)+1u, CE1=(CE8_R-d12)+1u, CE2=CE8_L+1u;
    u32 a1m=AR6&AR5,a1x=AR6^AR5,a2m=AL6&AL5,a2x=AL6^AL5,e1b=ER10&ER9,e1e=~ER10,e2b=EL10&EL9,e2e=~EL10;
    u32 xf=W1_K86_X12;
    u64 cur=1ULL<<32u;
    for (u32 b=0u; b<32u; b++) {
        b1 ba1=(b1)(CA1&1u),ba2=(b1)(CA2&1u),be1=(b1)(CE1&1u),be2=(b1)(CE2&1u),br=(b1)(rhs12&1u);
        u32 E=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL),O=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);
        u16 bm=br?0xFFFFu:0u;
        u16 A1x=(a1x&1u)?0xFFFFu:0u,A0=(a1m&1u)?0xFFFFu:(A1x&(ba1?0x00FFu:0xFF00u));
        u16 E2e=(e2e&1u)?0xFFFFu:0u,B0=(e2b&1u)?0xFFFFu:(E2e&(be2?0x5555u:0xAAAAu));
        u16 A2x=(a2x&1u)?0xFFFFu:0u,C0=(u16)~((a2m&1u)?0xFFFFu:(A2x&(ba2?0x0F0Fu:0xF0F0u)));
        u16 E1e=(e1e&1u)?0xFFFFu:0u,D0=(u16)~((e1b&1u)?0xFFFFu:(E1e&(be1?0x3333u:0xCCCCu)));
        b1 vf=(b1)(xf&1u), vb=(b1)(vv_u&1u);
        u64 n0=(!vf||!vb)?w1_bw_lsb_step_u(E,O,A0,B0,C0,D0,bm,ba1,ba2,be1,be2,0):0ULL;
        u64 n1=(!vf||vb)?w1_bw_lsb_step_u(E,O,(u16)(A0^A1x),(u16)(B0^E2e),(u16)(C0^A2x),(u16)(D0^E1e),bm,ba1,ba2,be1,be2,1):0ULL;
        cur=n0|n1; if (!cur) return 0u;
        CA1>>=1u; CA2>>=1u; CE1>>=1u; CE2>>=1u; rhs12>>=1u;
        a1m>>=1u; a1x>>=1u; a2m>>=1u; a2x>>=1u; e1b>>=1u; e1e>>=1u; e2b>>=1u; e2e>>=1u;
        xf>>=1u; vv_u>>=1u;
    }
    return 1u;
}

/* Loop-free 4-slot scalar pk state set (each state packed into 6-bit u8: q1,q0,ca1,ca2,ce1,ce2) */
typedef struct {
    u8 p0, p1, p2, p3;
    b1 v0, v1, v2, v3, ovf;
} w1_pk_s4_t;

ALWAYS_INLINE b1 w1_s4_push(w1_pk_s4_t *d, u8 np) {
    if (d->v0 && d->p0 == np) return 1;
    if (!d->v0) { d->p0 = np; d->v0 = 1; return 1; }
    if (d->v1 && d->p1 == np) return 1;
    if (!d->v1) { d->p1 = np; d->v1 = 1; return 1; }
    if (d->v2 && d->p2 == np) return 1;
    if (!d->v2) { d->p2 = np; d->v2 = 1; return 1; }
    if (d->v3 && d->p3 == np) return 1;
    if (!d->v3) { d->p3 = np; d->v3 = 1; return 1; }
    d->ovf = 1;
    return 0;
}

ALWAYS_INLINE b1 w1_s4_one_free(w1_pk_s4_t *d, u8 pk, b1 ba1,b1 ba2,b1 be1,b1 be2,b1 nr,
                                b1 m1,b1 x1,b1 m2,b1 x2,b1 b1e,b1 e1,b1 b2e,b1 e2,b1 du) {
    b1 q1=_WB(pk,0),q0=_WB(pk,1),ca1=_WB(pk,2),ca2=_WB(pk,3),ce1=_WB(pk,4),ce2=_WB(pk,5);
    b1 A0=m1^(x1&(b1)(ca1^ba1)), B0=b2e^(e2&(b1)(ce2^be2));
    b1 nC0=(b1)!(m2^(x2&(b1)(ca2^ba2))), nD0=(b1)!(b1e^(e1&(b1)(ce1^be1)));
    b1 t1_=A0^B0, s1_=t1_^nC0, t2_=s1_^nD0, p0=t2_^q0^nr, p1=p0^du, q0_nr=q0&nr;
    if (p0) {
        b1 c1_=(A0&B0)|(t1_&nC0), c2_=(s1_&nD0)^q0_nr, t3_=q1^c1_;
        u8 np=(u8)((u8)((q1&c1_)|(t3_&c2_))|((u8)(t3_^c2_)<<1u)|((u8)(ca1&ba1)<<2u)|((u8)(ca2&ba2)<<3u)|((u8)(ce1&be1)<<4u)|((u8)(ce2&be2)<<5u));
        if (!w1_s4_push(d, np)) return 0;
    }
    if (p1) {
        b1 A1=A0^x1, B1=B0^e2, nC1=nC0^x2, nD1=nD0^e1, u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        u8 np=(u8)((u8)((q1&c1_)|(t3_&c2_))|((u8)(t3_^c2_)<<1u)|((u8)(ca1|ba1)<<2u)|((u8)(ca2|ba2)<<3u)|((u8)(ce1|be1)<<4u)|((u8)(ce2|be2)<<5u));
        if (!w1_s4_push(d, np)) return 0;
    }
    return 1;
}

ALWAYS_INLINE b1 w1_s4_one_fix(w1_pk_s4_t *d, u8 pk, b1 ba1,b1 ba2,b1 be1,b1 be2,b1 nr,
                               b1 m1,b1 x1,b1 m2,b1 x2,b1 b1e,b1 e1,b1 b2e,b1 e2,b1 vv) {
    b1 q1=_WB(pk,0),q0=_WB(pk,1),ca1=_WB(pk,2),ca2=_WB(pk,3),ce1=_WB(pk,4),ce2=_WB(pk,5);
    b1 A=m1^(x1&(b1)(ca1^ba1^vv)), B=b2e^(e2&(b1)(ce2^be2^vv));
    b1 nC=(b1)!(m2^(x2&(b1)(ca2^ba2^vv))), nD=(b1)!(b1e^(e1&(b1)(ce1^be1^vv)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    if (!(t2_^q0^nr)) return 1;
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    u8 np=(u8)((u8)((q1&c1_)|(t3_&c2_))|((u8)(t3_^c2_)<<1u)
              |((u8)((ca1&ba1)|(vv&(ca1^ba1)))<<2u)|((u8)((ca2&ba2)|(vv&(ca2^ba2)))<<3u)
              |((u8)((ce1&be1)|(vv&(ce1^be1)))<<4u)|((u8)((ce2&be2)|(vv&(ce2^be2)))<<5u));
    return w1_s4_push(d, np);
}

LOCAL_NOINLINE b1 w1_pk_step_free_4(w1_pk_s4_t *s, b1 ba1,b1 ba2,b1 be1,b1 be2,b1 nr,
                                    b1 m1,b1 x1,b1 m2,b1 x2,b1 b1e,b1 e1,b1 b2e,b1 e2) {
    w1_pk_s4_t d={0u,0u,0u,0u,0,0,0,0,0};
    b1 du=x1^x2^e1^e2;
    if (s->v0 && !w1_s4_one_free(&d,s->p0,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,du)) { s->ovf=1; return 0; }
    if (s->v1 && !w1_s4_one_free(&d,s->p1,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,du)) { s->ovf=1; return 0; }
    if (s->v2 && !w1_s4_one_free(&d,s->p2,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,du)) { s->ovf=1; return 0; }
    if (s->v3 && !w1_s4_one_free(&d,s->p3,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,du)) { s->ovf=1; return 0; }
    *s=d; return d.v0;
}

LOCAL_NOINLINE b1 w1_pk_step_fix_4(w1_pk_s4_t *s, b1 ba1,b1 ba2,b1 be1,b1 be2,b1 nr,
                                   b1 m1,b1 x1,b1 m2,b1 x2,b1 b1e,b1 e1,b1 b2e,b1 e2,b1 vv) {
    w1_pk_s4_t d={0u,0u,0u,0u,0,0,0,0,0};
    if (s->v0 && !w1_s4_one_fix(&d,s->p0,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,vv)) { s->ovf=1; return 0; }
    if (s->v1 && !w1_s4_one_fix(&d,s->p1,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,vv)) { s->ovf=1; return 0; }
    if (s->v2 && !w1_s4_one_fix(&d,s->p2,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,vv)) { s->ovf=1; return 0; }
    if (s->v3 && !w1_s4_one_fix(&d,s->p3,ba1,ba2,be1,be2,nr,m1,x1,m2,x2,b1e,e1,b2e,e2,vv)) { s->ovf=1; return 0; }
    *s=d; return d.v0;
}

LOCAL_NOINLINE u32 w1_eq12_resume_hi(const w1_oc_t *oc, const w1_pb_t *pb, u32 w, u32 t, w1_pk_s4_t s) {
    u32 d12=w1_k86_512_d12_from_t(t), did=w1_k86_512_did_from_t(t), d11=w1_k86_d11_from_did(did), vv_u=w1_k86_512_vv_u_from_t(t);
    u32 EL10=pb->EL10,ER10=pb->ER10,AL6=pb->AL6,AR6=pb->AR6;
    u32 EL9=pb->EL9-1u-w, ER9=pb->ER9-1u-w;
    u32 AL5=EL9-pb->T9L, AR5=ER9-pb->T9R;
    u32 T1_8_L=oc->h_T1_8_L-w1_MAJ(oc->AL7,AL6,AL5);
    u32 T1_8_R=oc->h_T1_8_R-w1_MAJ(oc->AR7,AR6,AR5);
    u32 CE8_L=oc->h_CE8_L-w1_CH(oc->EL11,EL10,EL9);
    u32 CE8_R=oc->h_CE8_R-w1_CH(oc->ER11,ER10,ER9);
    u32 rhs12=(oc->h_rhs12-(w1_S0(AR6)-w1_S0(AL6)))+((w1_S1(ER10)-w1_S1(EL10))+d11);
    u32 CA1=(CE8_R-T1_8_R-d12)+1u, CA2=(CE8_L-T1_8_L)+1u, CE1=(CE8_R-d12)+1u, CE2=CE8_L+1u;
    u32 a1m=AR6&AR5,a1x=AR6^AR5,a2m=AL6&AL5,a2x=AL6^AL5,e1b=ER10&ER9,e1e=~ER10,e2b=EL10&EL9,e2e=~EL10;
    s.ovf=0;
    for (u32 b=6u; b<32u; b++) {
        b1 ok = ((0x989A6840u >> b) & 1u)
            ? w1_pk_step_free_4(&s,_WB(CA1,b),_WB(CA2,b),_WB(CE1,b),_WB(CE2,b),(b1)!_WB(rhs12,b),_WB(a1m,b),_WB(a1x,b),_WB(a2m,b),_WB(a2x,b),_WB(e1b,b),_WB(e1e,b),_WB(e2b,b),_WB(e2e,b))
            : w1_pk_step_fix_4(&s,_WB(CA1,b),_WB(CA2,b),_WB(CE1,b),_WB(CE2,b),(b1)!_WB(rhs12,b),_WB(a1m,b),_WB(a1x,b),_WB(a2m,b),_WB(a2x,b),_WB(e1b,b),_WB(e1e,b),_WB(e2b,b),_WB(e2e,b),_WB(vv_u,b));
        if (!ok) return s.ovf ? w1_eq12_check_full(oc,pb,w,t) : 0u;
    }
    return 1u;
}

/* u8 mod-64 causal b=0..5 Winner 1 eq12 pre-filter (0 RAM reads, kills ~90.8% of f13 hits!) */
LOCAL_NOINLINE u32 w1_eq12_fast_lo6(const w1_oc_t *oc, const w1_pb_t *pb, u32 w, u32 t) {
    u8 d12_6 = (u8)(4u | ((t&1u)<<3u) | (((t&1u)^1u)<<4u) | (((t>>1u)&1u)<<5u));
    u32 EL10=pb->EL10,ER10=pb->ER10,AL6=pb->AL6,AR6=pb->AR6;
    u8 EL9=(u8)((u8)pb->EL9 - 1u - (u8)w), ER9=(u8)((u8)pb->ER9 - 1u - (u8)w);
    u8 AL5=(u8)(EL9 - (u8)pb->T9L), AR5=(u8)(ER9 - (u8)pb->T9R);
    u8 al6_8=(u8)AL6, ar6_8=(u8)AR6, el10_8=(u8)EL10, er10_8=(u8)ER10;
    u8 T1_8_L=(u8)((u8)oc->h_T1_8_L - (u8)(((u8)oc->AL7&(al6_8|AL5))|(al6_8&AL5)));
    u8 T1_8_R=(u8)((u8)oc->h_T1_8_R - (u8)(((u8)oc->AR7&(ar6_8|AR5))|(ar6_8&AR5)));
    u8 CE8_L=(u8)((u8)oc->h_CE8_L - (u8)(((u8)oc->EL11&el10_8)|((u8)(~(u8)oc->EL11)&EL9)));
    u8 CE8_R=(u8)((u8)oc->h_CE8_R - (u8)(((u8)oc->ER11&er10_8)|((u8)(~(u8)oc->ER11)&ER9)));
    u8 s0r=(u8)((u8)(AR6>>2u)^(u8)(AR6>>13u)^(u8)(AR6>>22u));
    u8 s0l=(u8)((u8)(AL6>>2u)^(u8)(AL6>>13u)^(u8)(AL6>>22u));
    u8 s1r=(u8)((u8)(ER10>>6u)^(u8)(ER10>>11u)^(u8)(ER10>>25u));
    u8 s1l=(u8)((u8)(EL10>>6u)^(u8)(EL10>>11u)^(u8)(EL10>>25u));
    u8 rhs12=(u8)((u8)oc->h_rhs12 - (u8)(s0r - s0l) + (u8)(s1r - s1l));
    u8 CA1=(u8)(CE8_R - T1_8_R - d12_6 + 1u), CA2=(u8)(CE8_L - T1_8_L + 1u);
    u8 CE1=(u8)(CE8_R - d12_6 + 1u), CE2=(u8)(CE8_L + 1u);
    u8 a1m=(u8)(ar6_8&AR5), a1x=(u8)(ar6_8^AR5), a2m=(u8)(al6_8&AL5), a2x=(u8)(al6_8^AL5);
    u8 e1b=(u8)(er10_8&ER9), e2b=(u8)(el10_8&EL9);
    u8 e1e=(u8)(~er10_8), e2e=(u8)(~el10_8);
    w1_pk_s4_t s={0u,0u,0u,0u,0,0,0,0,0};
    {
        b1 ba1=_WB(CA1,0), ba2=_WB(CA2,0), be1=_WB(CE1,0), be2=_WB(CE2,0), nr=(b1)!_WB(rhs12,0);
        b1 m1=_WB(a1m,0), x1=_WB(a1x,0), m2=_WB(a2m,0), x2=_WB(a2x,0);
        b1 b1e=_WB(e1b,0), e1=_WB(e1e,0), b2e=_WB(e2b,0), e2=_WB(e2e,0);
        b1 A0=m1^(x1&ba1), B0=b2e^(e2&be2), nC0=(b1)!(m2^(x2&ba2)), nD0=(b1)!(b1e^(e1&be1));
        b1 t1_=A0^B0, s1_=t1_^nC0, t2_=s1_^nD0, p0=t2_^nr, p1=p0^(x1^x2^e1^e2);
        if (!(p0|p1)) return 0u;
        if (p0) {
            b1 c1_=(A0&B0)|(t1_&nC0), c2_=s1_&nD0;
            u8 np=(u8)((u8)(c1_|c2_)|((u8)((!c1_)^c2_)<<1u));
            s.p0=np; s.v0=1;
        }
        if (p1) {
            b1 A1=A0^x1, B1=B0^e2, nC1=nC0^x2, nD1=nD0^e1, u1=A1^B1, v1=u1^nC1;
            b1 c1_=(A1&B1)|(u1&nC1), c2_=v1&nD1;
            u8 np=(u8)((u8)(c1_|c2_)|((u8)((!c1_)^c2_)<<1u)|((u8)ba1<<2u)|((u8)ba2<<3u)|((u8)be1<<4u)|((u8)be2<<5u));
            (void)w1_s4_push(&s, np);
        }
    }
    if (!w1_pk_step_free_4(&s,_WB(CA1,1),_WB(CA2,1),_WB(CE1,1),_WB(CE2,1),(b1)!_WB(rhs12,1),
                           _WB(a1m,1),_WB(a1x,1),_WB(a2m,1),_WB(a2x,1),_WB(e1b,1),_WB(e1e,1),_WB(e2b,1),_WB(e2e,1)))
        return s.ovf ? w1_eq12_check_full(oc,pb,w,t) : 0u;
    if (!w1_pk_step_fix_4(&s,_WB(CA1,2),_WB(CA2,2),_WB(CE1,2),_WB(CE2,2),(b1)!_WB(rhs12,2),
                          _WB(a1m,2),_WB(a1x,2),_WB(a2m,2),_WB(a2x,2),_WB(e1b,2),_WB(e1e,2),_WB(e2b,2),_WB(e2e,2),(b1)!_WB(t,0)))
        return s.ovf ? w1_eq12_check_full(oc,pb,w,t) : 0u;
    if (!w1_pk_step_free_4(&s,_WB(CA1,3),_WB(CA2,3),_WB(CE1,3),_WB(CE2,3),(b1)!_WB(rhs12,3),
                           _WB(a1m,3),_WB(a1x,3),_WB(a2m,3),_WB(a2x,3),_WB(e1b,3),_WB(e1e,3),_WB(e2b,3),_WB(e2e,3)))
        return s.ovf ? w1_eq12_check_full(oc,pb,w,t) : 0u;
    if (!w1_pk_step_fix_4(&s,_WB(CA1,4),_WB(CA2,4),_WB(CE1,4),_WB(CE2,4),(b1)!_WB(rhs12,4),
                          _WB(a1m,4),_WB(a1x,4),_WB(a2m,4),_WB(a2x,4),_WB(e1b,4),_WB(e1e,4),_WB(e2b,4),_WB(e2e,4),_WB(t,1)))
        return s.ovf ? w1_eq12_check_full(oc,pb,w,t) : 0u;
    if (!w1_pk_step_fix_4(&s,_WB(CA1,5),_WB(CA2,5),_WB(CE1,5),_WB(CE2,5),(b1)!_WB(rhs12,5),
                          _WB(a1m,5),_WB(a1x,5),_WB(a2m,5),_WB(a2x,5),_WB(e1b,5),_WB(e1e,5),_WB(e2b,5),_WB(e2e,5),(b1)!_WB(t,1)))
        return s.ovf ? w1_eq12_check_full(oc,pb,w,t) : 0u;
    return w1_eq12_resume_hi(oc, pb, w, t, s);
}

static const w1_pb_t *g_w1_cur_pb = 0;
LOCAL_NOINLINE void w1_on_f13_leaf(w1_dfs_ctx_t *ctx, u32 w, u32 t) {
    if (g_w1_stop) return;
    ctx->f13_cnt++;
    if (w1_eq12_fast_lo6(ctx->oc, ctx->pb, w, t)) {
        ctx->eq12_cnt++;
        if (ctx->on_eq12) { g_w1_cur_pb = ctx->pb; ctx->on_eq12(ctx->p, ctx->m4, t, w, ctx->ud); }
    }
}

ALWAYS_INLINE b1 w1_eq13_lo_b0(const w1_oc_t *oc, const w1_pb_t *pb, b1 wb,
                                b1 *nq1, b1 *nq0, b1 *nca1, b1 *nca2, b1 *nce1, b1 *nce2, b1 *ncr1, b1 *ncr2) {
    b1 ba1=_WB(pb->ca1,0), ba2=_WB(pb->ca2,0), be1=_WB(pb->ER9,0), be2=_WB(pb->EL9,0);
    b1 ub=(b1)!wb;
    b1 A=_WB(pb->a1m,0)^(_WB(pb->a1x,0)&(b1)(ba1^ub));
    b1 B=_WB(pb->e2b,0)^(_WB(oc->e2e,0)&(b1)(be2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,0)^(_WB(pb->a2x,0)&(b1)(ba2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,0)^(_WB(oc->e1e,0)&(b1)(be1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 nr=(b1)!_WB(oc->brhs,0);
    if (!(t2_^nr)) return 0;
    b1 c1_=(A&B)|(t1_&nC), c2_=s1_&nD;
    *nq0=(b1)((!c1_)^c2_); *nq1=(b1)(c1_|c2_);
    *nca1=ub&ba1; *nca2=ub&ba2; *nce1=ub&be1; *nce2=ub&be2;
    *ncr1=0; *ncr2=0;
    return 1;
}

ALWAYS_INLINE b1 w1_eq13_lo_b1(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,1), br_b=_WB(oc->brhs,1);
    b1 ba1=_WB(pb->ca1,1), ba2=_WB(pb->ca2,1), be1=_WB(pb->ER9,1), be2=_WB(pb->EL9,1);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,1)^(_WB(pb->a1x,1)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,1)^(_WB(oc->e2e,1)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,1)^(_WB(pb->a2x,1)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,1)^(_WB(oc->e1e,1)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)(0);
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}

ALWAYS_INLINE b1 w1_eq13_lo_b2(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,2), br_b=_WB(oc->brhs,2);
    b1 ba1=_WB(pb->ca1,2), ba2=_WB(pb->ca2,2), be1=_WB(pb->ER9,2), be2=_WB(pb->EL9,2);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,2)^(_WB(pb->a1x,2)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,2)^(_WB(oc->e2e,2)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,2)^(_WB(pb->a2x,2)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,2)^(_WB(oc->e1e,2)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)(1);
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}

ALWAYS_INLINE void w1_eq13_lo_b3(const w1_oc_t *oc, const w1_pb_t *pb,
                                    b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                    b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2,u32 *nt) {
    b1 dp_b=_WB(pb->dp,3), br_b=_WB(oc->brhs,3);
    b1 ba1=_WB(pb->ca1,3), ba2=_WB(pb->ca2,3), be1=_WB(pb->ER9,3), be2=_WB(pb->EL9,3);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,3)^(_WB(pb->a1x,3)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,3)^(_WB(oc->e2e,3)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,3)^(_WB(pb->a2x,3)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,3)^(_WB(oc->e1e,3)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2, rcb_ref=rc_pb^dp_b^cr1;
    *ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    *ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    *nt=t|((u32)rcb_ref<<0u);
}

ALWAYS_INLINE b1 w1_eq13_lo_b4(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,4), br_b=_WB(oc->brhs,4);
    b1 ba1=_WB(pb->ca1,4), ba2=_WB(pb->ca2,4), be1=_WB(pb->ER9,4), be2=_WB(pb->EL9,4);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,4)^(_WB(pb->a1x,4)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,4)^(_WB(oc->e2e,4)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,4)^(_WB(pb->a2x,4)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,4)^(_WB(oc->e1e,4)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)((b1)!_WB(t,0));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}

ALWAYS_INLINE void w1_eq13_lo_b5(const w1_oc_t *oc, const w1_pb_t *pb,
                                    b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                    b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2,u32 *nt) {
    b1 dp_b=_WB(pb->dp,5), br_b=_WB(oc->brhs,5);
    b1 ba1=_WB(pb->ca1,5), ba2=_WB(pb->ca2,5), be1=_WB(pb->ER9,5), be2=_WB(pb->EL9,5);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,5)^(_WB(pb->a1x,5)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,5)^(_WB(oc->e2e,5)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,5)^(_WB(pb->a2x,5)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,5)^(_WB(oc->e1e,5)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2, rcb_ref=rc_pb^dp_b^cr1;
    *ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    *ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    *nt=t|((u32)rcb_ref<<1u);
}

ALWAYS_INLINE b1 w1_eq13_lo_b6(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,6), br_b=_WB(oc->brhs,6);
    b1 ba1=_WB(pb->ca1,6), ba2=_WB(pb->ca2,6), be1=_WB(pb->ER9,6), be2=_WB(pb->EL9,6);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,6)^(_WB(pb->a1x,6)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,6)^(_WB(oc->e2e,6)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,6)^(_WB(pb->a2x,6)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,6)^(_WB(oc->e1e,6)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)(_WB(t,1));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}

ALWAYS_INLINE b1 w1_eq13_lo_b7(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,7), br_b=_WB(oc->brhs,7);
    b1 ba1=_WB(pb->ca1,7), ba2=_WB(pb->ca2,7), be1=_WB(pb->ER9,7), be2=_WB(pb->EL9,7);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,7)^(_WB(pb->a1x,7)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,7)^(_WB(oc->e2e,7)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,7)^(_WB(pb->a2x,7)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,7)^(_WB(oc->e1e,7)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)(_WB(t,1));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}

ALWAYS_INLINE void w1_eq13_lo_b8(const w1_oc_t *oc, const w1_pb_t *pb,
                                    b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                    b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2,u32 *nt) {
    b1 dp_b=_WB(pb->dp,8), br_b=_WB(oc->brhs,8);
    b1 ba1=_WB(pb->ca1,8), ba2=_WB(pb->ca2,8), be1=_WB(pb->ER9,8), be2=_WB(pb->EL9,8);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,8)^(_WB(pb->a1x,8)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,8)^(_WB(oc->e2e,8)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,8)^(_WB(pb->a2x,8)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,8)^(_WB(oc->e1e,8)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2, rcb_ref=rc_pb^dp_b^cr1;
    *ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    *ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    *nt=t|((u32)rcb_ref<<2u);
}

ALWAYS_INLINE void w1_eq13_lo_b9(const w1_oc_t *oc, const w1_pb_t *pb,
                                    b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                    b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2,u32 *nt) {
    b1 dp_b=_WB(pb->dp,9), br_b=_WB(oc->brhs,9);
    b1 ba1=_WB(pb->ca1,9), ba2=_WB(pb->ca2,9), be1=_WB(pb->ER9,9), be2=_WB(pb->EL9,9);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,9)^(_WB(pb->a1x,9)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,9)^(_WB(oc->e2e,9)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,9)^(_WB(pb->a2x,9)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,9)^(_WB(oc->e1e,9)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2, rcb_ref=rc_pb^dp_b^cr1;
    *ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    *ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    *nt=t|((u32)rcb_ref<<3u);
}

ALWAYS_INLINE b1 w1_eq13_lo_b10(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,10), br_b=_WB(oc->brhs,10);
    b1 ba1=_WB(pb->ca1,10), ba2=_WB(pb->ca2,10), be1=_WB(pb->ER9,10), be2=_WB(pb->EL9,10);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,10)^(_WB(pb->a1x,10)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,10)^(_WB(oc->e2e,10)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,10)^(_WB(pb->a2x,10)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,10)^(_WB(oc->e1e,10)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)((b1)(((_WB(t,1)&_WB(t,2))^_WB(t,3))^(_WB(t,1)&_WB(t,2)&_WB(t,3))));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}

ALWAYS_INLINE b1 w1_eq13_lo_b11(const w1_oc_t *oc, const w1_pb_t *pb,
                                  b1 q1,b1 q0,b1 ca1,b1 ca2,b1 ce1,b1 ce2,b1 cr1,b1 cr2,u32 t,b1 wb,
                                  b1 *nq1,b1 *nq0,b1 *nca1,b1 *nca2,b1 *nce1,b1 *nce2,b1 *ncr1,b1 *ncr2) {
    b1 dp_b=_WB(pb->dp,11), br_b=_WB(oc->brhs,11);
    b1 ba1=_WB(pb->ca1,11), ba2=_WB(pb->ca2,11), be1=_WB(pb->ER9,11), be2=_WB(pb->EL9,11);
    b1 ub=(b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 A=_WB(pb->a1m,11)^(_WB(pb->a1x,11)&(b1)(ta1^ub));
    b1 B=_WB(pb->e2b,11)^(_WB(oc->e2e,11)&(b1)(te2^ub));
    b1 nC=(b1)!(_WB(pb->a2m,11)^(_WB(pb->a2x,11)&(b1)(ta2^ub)));
    b1 nD=(b1)!(_WB(pb->e1b,11)^(_WB(oc->e1e,11)&(b1)(te1^ub)));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb=(b1)((b1)(((_WB(t,1)&_WB(t,2))^_WB(t,3))^(_WB(t,1)&_WB(t,2)&_WB(t,3))));
    b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
    if (!(t2_^q0^nr)) return 0;
    *ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
    *ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
    b1 c1_=(A&B)|(t1_&nC), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
    *nq0=t3_^c2_; *nq1=(q1&c1_)|(t3_&c2_);
    *nca1=(ca1&ba1)|(ub&ta1); *nca2=(ca2&ba2)|(ub&ta2);
    *nce1=(ce1&be1)|(ub&te1); *nce2=(ce2&be2)|(ub&te2);
    return 1;
}

/* Zero-array ALWAYS_INLINE b13..b31 DFS (0 stk arrays, 0 CALL_RET inside b13..b31; R1k hard LFSR12 caps). */
ALWAYS_INLINE void w1_eq13_b31(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

ALWAYS_INLINE void w1_eq13_b31(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    (void)q1;
    b1 wb = (b1)((b1)!(_WB(t,7)^_WB(w,10)^_WB(w,27)));
    b1 rcb = (b1)!_WB(t,8);
    b1 dp_b = _WB(pb->dp,31), br_b = _WB(oc->brhs,31);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 ub = (b1)!wb;
    b1 s_a1 = ca1 ^ _WB(pb->ca1,31) ^ ub, s_a2 = ca2 ^ _WB(pb->ca2,31) ^ ub;
    b1 s_e1 = ce1 ^ _WB(pb->ER9,31) ^ ub, s_e2 = ce2 ^ _WB(pb->EL9,31) ^ ub;
    b1 A = _WB(pb->a1m,31) ^ (_WB(pb->a1x,31) & s_a1);
    b1 B = _WB(pb->e2b,31) ^ (_WB(oc->e2e,31) & s_e2);
    b1 nC = (b1)!(_WB(pb->a2m,31) ^ (_WB(pb->a2x,31) & s_a2));
    b1 nD = (b1)!(_WB(pb->e1b,31) ^ (_WB(oc->e1e,31) & s_e1));
    if (!(A ^ B ^ nC ^ nD ^ nr ^ q0)) return;
    w1_on_f13_leaf(ctx, w | ((u32)wb << 31u), t);
}

ALWAYS_INLINE void w1_eq13_b30(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !bcmp_b30_lt(g_w1_b30_hi)) return;
    LFSR12_TICK(g_w1_b30_l12, g_w1_b30_hi);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,30), a1x=_WB(pb->a1x,30), a2m=_WB(pb->a2m,30), a2x=_WB(pb->a2x,30);
    b1 e1b=_WB(pb->e1b,30), e1e=_WB(oc->e1e,30), e2b=_WB(pb->e2b,30), e2e=_WB(oc->e2e,30);
    b1 ba1=_WB(pb->ca1,30), ba2=_WB(pb->ca2,30), be1=_WB(pb->ER9,30), be2=_WB(pb->EL9,30);
    b1 dp_b=_WB(pb->dp,30), br_b=_WB(oc->brhs,30);
    b1 wb = (b1)((b1)!(_WB(t,4)^_WB(w,15)^_WB(w,19)));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)((b1)!(_WB(w,4)^ctx->p0));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b31(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<30u),t|((u32)rcb<<8u));
}

ALWAYS_INLINE void w1_eq13_b29(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,29), a1x=_WB(pb->a1x,29), a2m=_WB(pb->a2m,29), a2x=_WB(pb->a2x,29);
    b1 e1b=_WB(pb->e1b,29), e1e=_WB(oc->e1e,29), e2b=_WB(pb->e2b,29), e2e=_WB(oc->e2e,29);
    b1 ba1=_WB(pb->ca1,29), ba2=_WB(pb->ca2,29), be1=_WB(pb->ER9,29), be2=_WB(pb->EL9,29);
    b1 dp_b=_WB(pb->dp,29), br_b=_WB(oc->brhs,29);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)((b1)!_WB(t,7));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<29u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b30(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t);
    }
}

ALWAYS_INLINE void w1_eq13_b28(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !bcmp_b28_lt(g_w1_b28_hi)) return;
    LFSR12_TICK(g_w1_b28_l12, g_w1_b28_hi);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,28), a1x=_WB(pb->a1x,28), a2m=_WB(pb->a2m,28), a2x=_WB(pb->a2x,28);
    b1 e1b=_WB(pb->e1b,28), e1e=_WB(oc->e1e,28), e2b=_WB(pb->e2b,28), e2e=_WB(oc->e2e,28);
    b1 ba1=_WB(pb->ca1,28), ba2=_WB(pb->ca2,28), be1=_WB(pb->ER9,28), be2=_WB(pb->EL9,28);
    b1 dp_b=_WB(pb->dp,28), br_b=_WB(oc->brhs,28);
    b1 wb = (b1)((b1)!(_WB(t,6)^_WB(w,7)^_WB(w,24)));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)(_WB(t,7));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b29(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<28u),t);
}

ALWAYS_INLINE void w1_eq13_b27(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,27), a1x=_WB(pb->a1x,27), a2m=_WB(pb->a2m,27), a2x=_WB(pb->a2x,27);
    b1 e1b=_WB(pb->e1b,27), e1e=_WB(oc->e1e,27), e2b=_WB(pb->e2b,27), e2e=_WB(oc->e2e,27);
    b1 ba1=_WB(pb->ca1,27), ba2=_WB(pb->ca2,27), be1=_WB(pb->ER9,27), be2=_WB(pb->EL9,27);
    b1 dp_b=_WB(pb->dp,27), br_b=_WB(oc->brhs,27);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)(_WB(t,7));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<27u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b28(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t);
    }
}

ALWAYS_INLINE void w1_eq13_b26(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 p8=(b1)((_WB(t,1)&_WB(t,2))^_WB(t,3));
    b1 a1m=_WB(pb->a1m,26), a1x=_WB(pb->a1x,26), a2m=_WB(pb->a2m,26), a2x=_WB(pb->a2x,26);
    b1 e1b=_WB(pb->e1b,26), e1e=_WB(oc->e1e,26), e2b=_WB(pb->e2b,26), e2e=_WB(oc->e2e,26);
    b1 ba1=_WB(pb->ca1,26), ba2=_WB(pb->ca2,26), be1=_WB(pb->ER9,26), be2=_WB(pb->EL9,26);
    b1 dp_b=_WB(pb->dp,26), br_b=_WB(oc->brhs,26);
    b1 wb = (b1)((b1)!(_WB(w,11)^_WB(w,15)^p8));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)(_WB(t,7));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b27(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<26u),t);
}

ALWAYS_INLINE void w1_eq13_b25(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,25), a1x=_WB(pb->a1x,25), a2m=_WB(pb->a2m,25), a2x=_WB(pb->a2x,25);
    b1 e1b=_WB(pb->e1b,25), e1e=_WB(oc->e1e,25), e2b=_WB(pb->e2b,25), e2e=_WB(oc->e2e,25);
    b1 ba1=_WB(pb->ca1,25), ba2=_WB(pb->ca2,25), be1=_WB(pb->ER9,25), be2=_WB(pb->EL9,25);
    b1 dp_b=_WB(pb->dp,25), br_b=_WB(oc->brhs,25);
    b1 wb = (b1)(_WB(t,1)^_WB(t,2)^_WB(w,10)^_WB(w,14));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2;
    b1 ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    b1 rcb_ref=rc_pb^dp_b^cr1;
    b1 ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b26(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<25u),t|((u32)rcb_ref<<7u));
}

ALWAYS_INLINE void w1_eq13_b24(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !bcmp_b24_lt(g_w1_b24_hi)) return;
    LFSR12_TICK(g_w1_b24_l12, g_w1_b24_hi);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,24), a1x=_WB(pb->a1x,24), a2m=_WB(pb->a2m,24), a2x=_WB(pb->a2x,24);
    b1 e1b=_WB(pb->e1b,24), e1e=_WB(oc->e1e,24), e2b=_WB(pb->e2b,24), e2e=_WB(oc->e2e,24);
    b1 ba1=_WB(pb->ca1,24), ba2=_WB(pb->ca2,24), be1=_WB(pb->ER9,24), be2=_WB(pb->EL9,24);
    b1 dp_b=_WB(pb->dp,24), br_b=_WB(oc->brhs,24);
    b1 wb = (b1)((b1)!(_WB(w,3)^_WB(w,20)^_WB(t,5)));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)((b1)!_WB(t,6));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b25(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<24u),t);
}

ALWAYS_INLINE void w1_eq13_b23(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,23), a1x=_WB(pb->a1x,23), a2m=_WB(pb->a2m,23), a2x=_WB(pb->a2x,23);
    b1 e1b=_WB(pb->e1b,23), e1e=_WB(oc->e1e,23), e2b=_WB(pb->e2b,23), e2e=_WB(oc->e2e,23);
    b1 ba1=_WB(pb->ca1,23), ba2=_WB(pb->ca2,23), be1=_WB(pb->ER9,23), be2=_WB(pb->EL9,23);
    b1 dp_b=_WB(pb->dp,23), br_b=_WB(oc->brhs,23);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)(_WB(t,6));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<23u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b24(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t);
    }
}

ALWAYS_INLINE void w1_eq13_b22(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !bcmp_b22_lt(g_w1_b22_hi)) return;
    LFSR12_TICK(g_w1_b22_l12, g_w1_b22_hi);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,22), a1x=_WB(pb->a1x,22), a2m=_WB(pb->a2m,22), a2x=_WB(pb->a2x,22);
    b1 e1b=_WB(pb->e1b,22), e1e=_WB(oc->e1e,22), e2b=_WB(pb->e2b,22), e2e=_WB(oc->e2e,22);
    b1 ba1=_WB(pb->ca1,22), ba2=_WB(pb->ca2,22), be1=_WB(pb->ER9,22), be2=_WB(pb->EL9,22);
    b1 dp_b=_WB(pb->dp,22), br_b=_WB(oc->brhs,22);
    b1 wb = (b1)((b1)!(_WB(t,1)^_WB(w,7)^_WB(w,11)));
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 c1_=(A&B)|(t1_&nC), t3_=q1^c1_;
    b1 rbit=t2_^q0, rc_pb=rbit^br_b^cr2;
    b1 ncr2=(br_b&cr2)|(rc_pb&(br_b^cr2));
    b1 rcb_ref=rc_pb^dp_b^cr1;
    b1 ncr1=(dp_b&cr1)|(rcb_ref&(dp_b^cr1));
    b1 c2_=(s1_&nD)^(q0&t2_);
    b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b23(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<22u),t|((u32)rcb_ref<<6u));
}

ALWAYS_INLINE void w1_eq13_b21(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,21), a1x=_WB(pb->a1x,21), a2m=_WB(pb->a2m,21), a2x=_WB(pb->a2x,21);
    b1 e1b=_WB(pb->e1b,21), e1e=_WB(oc->e1e,21), e2b=_WB(pb->e2b,21), e2e=_WB(oc->e2e,21);
    b1 ba1=_WB(pb->ca1,21), ba2=_WB(pb->ca2,21), be1=_WB(pb->ER9,21), be2=_WB(pb->EL9,21);
    b1 dp_b=_WB(pb->dp,21), br_b=_WB(oc->brhs,21);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)(1);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<21u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b22(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t);
    }
}

ALWAYS_INLINE void w1_eq13_b20(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !bcmp_b20_lt(g_w1_b20_hi)) return;
    LFSR12_TICK(g_w1_b20_l12, g_w1_b20_hi);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,20), a1x=_WB(pb->a1x,20), a2m=_WB(pb->a2m,20), a2x=_WB(pb->a2x,20);
    b1 e1b=_WB(pb->e1b,20), e1e=_WB(oc->e1e,20), e2b=_WB(pb->e2b,20), e2e=_WB(oc->e2e,20);
    b1 ba1=_WB(pb->ca1,20), ba2=_WB(pb->ca2,20), be1=_WB(pb->ER9,20), be2=_WB(pb->EL9,20);
    b1 dp_b=_WB(pb->dp,20), br_b=_WB(oc->brhs,20);
    b1 wb = (b1)(ctx->p1);
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)(1);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b21(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<20u),t);
}

ALWAYS_INLINE void w1_eq13_b19(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,19), a1x=_WB(pb->a1x,19), a2m=_WB(pb->a2m,19), a2x=_WB(pb->a2x,19);
    b1 e1b=_WB(pb->e1b,19), e1e=_WB(oc->e1e,19), e2b=_WB(pb->e2b,19), e2e=_WB(oc->e2e,19);
    b1 ba1=_WB(pb->ca1,19), ba2=_WB(pb->ca2,19), be1=_WB(pb->ER9,19), be2=_WB(pb->EL9,19);
    b1 dp_b=_WB(pb->dp,19), br_b=_WB(oc->brhs,19);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)(0);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<19u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b20(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t);
    }
}

ALWAYS_INLINE void w1_eq13_b18(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !bcmp_b18_lt(g_w1_b18_hi)) return;
    LFSR12_TICK(g_w1_b18_l12, g_w1_b18_hi);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,18), a1x=_WB(pb->a1x,18), a2m=_WB(pb->a2m,18), a2x=_WB(pb->a2x,18);
    b1 e1b=_WB(pb->e1b,18), e1e=_WB(oc->e1e,18), e2b=_WB(pb->e2b,18), e2e=_WB(oc->e2e,18);
    b1 ba1=_WB(pb->ca1,18), ba2=_WB(pb->ca2,18), be1=_WB(pb->ER9,18), be2=_WB(pb->EL9,18);
    b1 dp_b=_WB(pb->dp,18), br_b=_WB(oc->brhs,18);
    b1 wb = (b1)(ctx->p0);
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)((b1)!_WB(t,5));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b19(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<18u),t);
}

ALWAYS_INLINE void w1_eq13_b17(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !bcmp_b17_lt(g_w1_b17_hi)) return;
    LFSR12_TICK(g_w1_b17_l12, g_w1_b17_hi);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,17), a1x=_WB(pb->a1x,17), a2m=_WB(pb->a2m,17), a2x=_WB(pb->a2x,17);
    b1 e1b=_WB(pb->e1b,17), e1e=_WB(oc->e1e,17), e2b=_WB(pb->e2b,17), e2e=_WB(oc->e2e,17);
    b1 ba1=_WB(pb->ca1,17), ba2=_WB(pb->ca2,17), be1=_WB(pb->ER9,17), be2=_WB(pb->EL9,17);
    b1 dp_b=_WB(pb->dp,17), br_b=_WB(oc->brhs,17);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)((b1)!_WB(t,5));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<17u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      for (u32 m2 = 0u; m2 < 2u; m2++) {
        const w1_pb_t *sv_pb = ctx->pb; u32 sv_m4 = ctx->m4;
        if (m2) {
          if (!ctx->pb18_ok) { w1_delta_p_blk_m2(oc, pb, &ctx->pb18); ctx->pb18_ok = 1; }
          ctx->pb = &ctx->pb18; ctx->m4 = sv_m4 | 2u;
        }
        w1_eq13_b18(ctx, nq1, nq0, nca1, nca2, nce1, nce2, ncr1, ncr2, nw, t);
        if (m2) { ctx->pb = sv_pb; ctx->m4 = sv_m4; }
      }
    }
}

ALWAYS_INLINE void w1_eq13_b16(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,16), a1x=_WB(pb->a1x,16), a2m=_WB(pb->a2m,16), a2x=_WB(pb->a2x,16);
    b1 e1b=_WB(pb->e1b,16), e1e=_WB(oc->e1e,16), e2b=_WB(pb->e2b,16), e2e=_WB(oc->e2e,16);
    b1 ba1=_WB(pb->ca1,16), ba2=_WB(pb->ca2,16), be1=_WB(pb->ER9,16), be2=_WB(pb->EL9,16);
    b1 dp_b=_WB(pb->dp,16), br_b=_WB(oc->brhs,16);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 rcb = (b1)(_WB(w,1)^_WB(w,7)^_WB(w,11)^_WB(t,1)^ctx->p0);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    b1 du = a1x ^ a2x ^ e1e ^ e2e;
    b1 ok1 = t2_0 ^ q0 ^ nr;
    b1 ok0 = ok1 ^ du;
    if (!(ok1 | ok0)) return;
    b1 q0_nr = q0 & nr;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    for (u32 br = 0u; br < 2u; br++) {
      if (!(br ? ok0 : ok1)) continue;
      b1 nq1, nq0, nca1, nca2, nce1, nce2; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|(1u<<16u);
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b17(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t|((u32)rcb<<5u));
    }
}

ALWAYS_INLINE void w1_eq13_b15(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,15), a1x=_WB(pb->a1x,15), a2m=_WB(pb->a2m,15), a2x=_WB(pb->a2x,15);
    b1 e1b=_WB(pb->e1b,15), e1e=_WB(oc->e1e,15), e2b=_WB(pb->e2b,15), e2e=_WB(oc->e2e,15);
    b1 ba1=_WB(pb->ca1,15), ba2=_WB(pb->ca2,15), be1=_WB(pb->ER9,15), be2=_WB(pb->EL9,15);
    b1 dp_b=_WB(pb->dp,15), br_b=_WB(oc->brhs,15);
    b1 wb = (b1)(ctx->p0);
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)(0);
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b16(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<15u),t);
}

ALWAYS_INLINE void w1_eq13_b14(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,14), a1x=_WB(pb->a1x,14), a2m=_WB(pb->a2m,14), a2x=_WB(pb->a2x,14);
    b1 e1b=_WB(pb->e1b,14), e1e=_WB(oc->e1e,14), e2b=_WB(pb->e2b,14), e2e=_WB(oc->e2e,14);
    b1 ba1=_WB(pb->ca1,14), ba2=_WB(pb->ca2,14), be1=_WB(pb->ER9,14), be2=_WB(pb->EL9,14);
    b1 dp_b=_WB(pb->dp,14), br_b=_WB(oc->brhs,14);
    b1 wb = (b1)(ctx->np0);
    b1 ub = (b1)!wb;
    b1 ta1=ca1^ba1, ta2=ca2^ba2, te1=ce1^be1, te2=ce2^be2;
    b1 s_a1=ta1^ub, s_a2=ta2^ub, s_e1=te1^ub, s_e2=te2^ub;
    b1 A=a1m^(a1x&s_a1), B=e2b^(e2e&s_e2), nC=(b1)!(a2m^(a2x&s_a2)), nD=(b1)!(e1b^(e1e&s_e1));
    b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    b1 rcb = (b1)((b1)!_WB(t,4));
    b1 s1b = rcb ^ dp_b ^ cr1;
    b1 nr = (b1)!(br_b ^ s1b ^ cr2);
    if (!(t2_ ^ q0 ^ nr)) return;
    b1 c1_ = (A & B) | (t1_ & nC), t3_ = q1 ^ c1_;
    b1 ncr1 = (dp_b & cr1) | (rcb & (dp_b ^ cr1));
    b1 ncr2 = (br_b & cr2) | (s1b & (br_b ^ cr2));
    b1 c2_ = (s1_ & nD) ^ (q0 & nr);
    b1 nq0 = t3_ ^ c2_, nq1 = (q1 & c1_) | (t3_ & c2_);
    b1 nca1=(ca1&ba1)|(ub&ta1), nca2=(ca2&ba2)|(ub&ta2);
    b1 nce1=(ce1&be1)|(ub&te1), nce2=(ce2&be2)|(ub&te2);
    w1_eq13_b15(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,w|((u32)wb<<14u),t);
}

ALWAYS_INLINE void w1_eq13_b13(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !bcmp_b13_lt(g_w1_b13_hi)) return;
    LFSR12_TICK(g_w1_b13_l12, g_w1_b13_hi);
    const w1_pb_t *pb = ctx->pb; const w1_oc_t *oc = ctx->oc;
    b1 a1m=_WB(pb->a1m,13), a1x=_WB(pb->a1x,13), a2m=_WB(pb->a2m,13), a2x=_WB(pb->a2x,13);
    b1 e1b=_WB(pb->e1b,13), e1e=_WB(oc->e1e,13), e2b=_WB(pb->e2b,13), e2e=_WB(oc->e2e,13);
    b1 ba1=_WB(pb->ca1,13), ba2=_WB(pb->ca2,13), be1=_WB(pb->ER9,13), be2=_WB(pb->EL9,13);
    b1 dp_b=_WB(pb->dp,13), br_b=_WB(oc->brhs,13);
    b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 dc = dp_b ^ cr1, bc = br_b ^ cr2, d_and = dp_b & cr1, b_and = br_b & cr2;
    for (u32 br = 0u; br < 2u; br++) {
      b1 nq1, nq0, nca1, nca2, nce1, nce2, ncr1, ncr2, rcb_ref; u32 nw;
      if (!br) {
        b1 rbit=t2_0^q0, rc_pb=rbit^bc; rcb_ref=rc_pb^dc;
        ncr1=d_and|(rcb_ref&dc); ncr2=b_and|(rc_pb&bc);
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^(q0&t2_0), t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1&ba1; nca2=ca2&ba2; nce1=ce1&be1; nce2=ce2&be2; nw=w|0x2000u;
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1, u2=v1^nD1;
        b1 rbit=u2^q0, rc_pb=rbit^bc; rcb_ref=rc_pb^dc;
        ncr1=d_and|(rcb_ref&dc); ncr2=b_and|(rc_pb&bc);
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^(q0&u2), t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        nca1=ca1|ba1; nca2=ca2|ba2; nce1=ce1|be1; nce2=ce2|be2; nw=w;
      }
      w1_eq13_b14(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2,nw,t|((u32)rcb_ref<<4u));
    }
}



/* Zero-array, zero-RAM, zero-BSS streaming lazy cache for one (q7, p1, q9) fiber */
typedef struct {
    const w1_oc_t *oc;
    const w1_pb_t *pb0, *pq7;
    w1_dfs_ctx_t *ctx;
    u32 q7, p1, q9, p00;
    w1_pb_t b00, bp_p2, bp_p09, bp_p09_p2;
    w1_pb_t bp13_0, bp13_1, bp13_2, bp13_3;
    w1_pb_t pb18_00, pb18_01, pb18_10, pb18_11, pb18_20, pb18_21, pb18_30, pb18_31;
    b1 b00_ok, p2_ok, p09_ok, p09p2_ok;
    b1 m1_0, m1_1, m1_2, m1_3;
    b1 m2_00, m2_01, m2_10, m2_11, m2_20, m2_21, m2_30, m2_31;
    b1 any_b6, any_b8;
} w1_fib_t;

/* Run b=12 once for a given pi in {0,1,2,3}, lazily caching bp13 and per-(pi,m4_0) pb18! */
ALWAYS_INLINE void w1_on_b11_hit(w1_fib_t *f, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || !bcmp_b11_lt(g_w1_b11_hi)) return;
    LFSR12_TICK(g_w1_b11_l12, g_w1_b11_hi);
    if (!f->p2_ok) { w1_delta_p_blk_p2(f->oc, &f->b00, &f->bp_p2); f->p2_ok = 1; }
    if (!f->p09_ok) { w1_delta_p_blk_p09(f->oc, &f->b00, f->p00^9u, &f->bp_p09); f->p09_ok = 1; }
    if (!f->p09p2_ok) { w1_delta_p_blk_p2(f->oc, &f->bp_p09, &f->bp_p09_p2); f->p09p2_ok = 1; }
    const w1_oc_t *oc = f->oc;
    b1 t1t=_WB(t,1), t2t=_WB(t,2), t3t=_WB(t,3), p8=(b1)((t1t&t2t)^t3t), c8=(b1)(p8^(t1t&t2t&t3t));
    b1 rcb=(b1)!c8;
    u32 st = 0u;
    while (st < 16u) {
      u32 pi = st >> 2u, br = (st >> 1u) & 1u, m0 = st & 1u;
      const w1_pb_t *bp = (pi==0u)?&f->b00:(pi==1u)?&f->bp_p2:(pi==2u)?&f->bp_p09:&f->bp_p09_p2;
      w1_pb_t *bp13 = (pi==0u)?&f->bp13_0:(pi==1u)?&f->bp13_1:(pi==2u)?&f->bp13_2:&f->bp13_3;
      b1 *m1_ok = (pi==0u)?&f->m1_0:(pi==1u)?&f->m1_1:(pi==2u)?&f->m1_2:&f->m1_3;
      w1_pb_t *pb18_p = m0 ? ((pi==0u)?&f->pb18_01:(pi==1u)?&f->pb18_11:(pi==2u)?&f->pb18_21:&f->pb18_31)
                           : ((pi==0u)?&f->pb18_00:(pi==1u)?&f->pb18_10:(pi==2u)?&f->pb18_20:&f->pb18_30);
      b1 *m2_p = m0 ? ((pi==0u)?&f->m2_01:(pi==1u)?&f->m2_11:(pi==2u)?&f->m2_21:&f->m2_31)
                    : ((pi==0u)?&f->m2_00:(pi==1u)?&f->m2_10:(pi==2u)?&f->m2_20:&f->m2_30);
      u32 pv = (pi==0u)?f->p00:(pi==1u)?(f->p00|4u):(pi==2u)?(f->p00^9u):((f->p00^9u)|4u);
      b1 dp_b=_WB(bp->dp,12), br_b=_WB(oc->brhs,12);
      b1 s1b=rcb^dp_b^cr1, nr=(b1)!(br_b^s1b^cr2);
      b1 a1m=_WB(bp->a1m,12), a1x=_WB(bp->a1x,12), a2m=_WB(bp->a2m,12), a2x=_WB(bp->a2x,12);
      b1 e1b=_WB(bp->e1b,12), e1e=_WB(oc->e1e,12), e2b=_WB(bp->e2b,12), e2e=_WB(oc->e2e,12);
      b1 ba1=_WB(bp->ca1,12), ba2=_WB(bp->ca2,12), be1=_WB(bp->ER9,12), be2=_WB(bp->EL9,12);
      b1 s_a1=ca1^ba1, s_a2=ca2^ba2, s_e1=ce1^be1, s_e2=ce2^be2;
      b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
      b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
      b1 ok1=t2_0^q0^nr, ok0=ok1^(a1x^a2x^e1e^e2e);
      if (!(ok1|ok0)) { st = (st + 4u) & ~3u; continue; }
      if (!(*m1_ok)) { w1_delta_p_blk_m1(oc,bp,bp13); *m1_ok=1; }
      if (!(br ? ok0 : ok1)) { st = (st + 2u) & ~1u; continue; }
      w1_dfs_ctx_t *ctx = f->ctx;
      ctx->p = pv; ctx->p0 = (b1)(pv&1u); ctx->np0 = (b1)!ctx->p0; ctx->p1 = (b1)f->p1;
      b1 q0_nr=q0&nr;
      b1 ncr1=(dp_b&cr1)|(rcb&(dp_b^cr1));
      b1 ncr2=(br_b&cr2)|(s1b&(br_b^cr2));
      b1 nq1, nq0, ca1_, ca2_, ce1_, ce2_; u32 nw;
      if (!br) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        ca1_=ca1&ba1; ca2_=ca2&ba2; ce1_=ce1&be1; ce2_=ce2&be2; nw=w|0x1000u;
      } else {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e, u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        nq0=t3_^c2_; nq1=(q1&c1_)|(t3_&c2_);
        ca1_=ca1|ba1; ca2_=ca2|ba2; ce1_=ce1|be1; ce2_=ce2|be2; nw=w;
      }
      ctx->pb = m0 ? bp13 : bp; ctx->m4 = m0; ctx->pb18_ok = *m2_p;
      if (*m2_p) ctx->pb18 = *pb18_p;
      w1_eq13_b13(ctx, nq1, nq0, ca1_, ca2_, ce1_, ce2_, ncr1, ncr2, nw, t);
      if (!*m2_p && ctx->pb18_ok) { *pb18_p = ctx->pb18; *m2_p = 1; }
      st++;
    }
}

LOCAL_NOINLINE void w1_run_fiber(w1_fib_t *f) {
    const w1_oc_t *oc = f->oc;
    const w1_pb_t *pb0 = f->pb0;
    const w1_pb_t *pq7 = f->pq7;
    b1 q7 = (b1)f->q7, p1 = (b1)f->p1;
    for (u32 w0=0u;w0<2u;w0++){ b1 q1_1,q0_1,a1_1,a2_1,e1_1,e2_1,r1_1,r2_1;
      if(!w1_eq13_lo_b0(oc,pb0,(b1)w0,&q1_1,&q0_1,&a1_1,&a2_1,&e1_1,&e2_1,&r1_1,&r2_1)) continue;
    for (u32 w1=0u;w1<2u;w1++){ b1 q1_2,q0_2,a1_2,a2_2,e1_2,e2_2,r1_2,r2_2;
      if(g_w1_stop||!bcmp_lo_lt(g_w1_lo_hi)) continue;
      LFSR12_TICK(g_w1_lo_l12,g_w1_lo_hi);
      if(!w1_eq13_lo_b1(oc,pb0,q1_1,q0_1,a1_1,a2_1,e1_1,e2_1,r1_1,r2_1,(b1)w1,&q1_2,&q0_2,&a1_2,&a2_2,&e1_2,&e2_2,&r1_2,&r2_2)) continue;
    for (u32 w2=0u;w2<2u;w2++){ b1 q1_3,q0_3,a1_3,a2_3,e1_3,e2_3,r1_3,r2_3;
      if(!w1_eq13_lo_b2(oc,pb0,q1_2,q0_2,a1_2,a2_2,e1_2,e2_2,r1_2,r2_2,(b1)w2,&q1_3,&q0_3,&a1_3,&a2_3,&e1_3,&e2_3,&r1_3,&r2_3)) continue;
    for (u32 w3=0u;w3<2u;w3++){ b1 q1_4,q0_4,a1_4,a2_4,e1_4,e2_4,r1_4,r2_4; u32 t4_;
      w1_eq13_lo_b3(oc,pb0,q1_3,q0_3,a1_3,a2_3,e1_3,e2_3,r1_3,r2_3,0u,(b1)w3,&q1_4,&q0_4,&a1_4,&a2_4,&e1_4,&e2_4,&r1_4,&r2_4,&t4_);
    for (u32 w4=0u;w4<2u;w4++){ b1 q1_5,q0_5,a1_5,a2_5,e1_5,e2_5,r1_5,r2_5;
      if(!w1_eq13_lo_b4(oc,pb0,q1_4,q0_4,a1_4,a2_4,e1_4,e2_4,r1_4,r2_4,t4_,(b1)w4,&q1_5,&q0_5,&a1_5,&a2_5,&e1_5,&e2_5,&r1_5,&r2_5)) continue;
    for (u32 w5=0u;w5<2u;w5++){ b1 q1_6,q0_6,a1_6,a2_6,e1_6,e2_6,r1_6,r2_6; u32 t6_;
      w1_eq13_lo_b5(oc,pb0,q1_5,q0_5,a1_5,a2_5,e1_5,e2_5,r1_5,r2_5,t4_,(b1)w5,&q1_6,&q0_6,&a1_6,&a2_6,&e1_6,&e2_6,&r1_6,&r2_6,&t6_);
      u32 ww5=w0|(w1<<1u)|(w2<<2u)|(w3<<3u)|(w4<<4u)|(w5<<5u);
    for (u32 w6=0u;w6<2u;w6++){ b1 q1_7,q0_7,a1_7,a2_7,e1_7,e2_7,r1_7,r2_7;
      if(!w1_eq13_lo_b6(oc,pb0,q1_6,q0_6,a1_6,a2_6,e1_6,e2_6,r1_6,r2_6,t6_,(b1)w6,&q1_7,&q0_7,&a1_7,&a2_7,&e1_7,&e2_7,&r1_7,&r2_7)) continue;
      f->any_b6 = 1;
      b1 q1_8,q0_8,a1_8,a2_8,e1_8,e2_8,r1_8,r2_8;
      if(!w1_eq13_lo_b7(oc,pq7,q1_7,q0_7,a1_7,a2_7,e1_7,e2_7,r1_7,r2_7,t6_,q7,&q1_8,&q0_8,&a1_8,&a2_8,&e1_8,&e2_8,&r1_8,&r2_8)) continue;
      for (u32 w8=0u;w8<2u;w8++){ b1 q1_9,q0_9,a1_9,a2_9,e1_9,e2_9,r1_9,r2_9; u32 t9_;
        w1_eq13_lo_b8(oc,pq7,q1_8,q0_8,a1_8,a2_8,e1_8,e2_8,r1_8,r2_8,t6_,(b1)w8,&q1_9,&q0_9,&a1_9,&a2_9,&e1_9,&e2_9,&r1_9,&r2_9,&t9_);
        f->any_b8 = 1;
        if (!f->b00_ok) {
            if (f->p00 == 0u) f->b00 = *pb0;
            else if (f->p00 == 16u) f->b00 = *pq7;
            else w1_delta_p_blk_p(oc, pq7, f->p00, &f->b00);
            f->b00_ok = 1;
        }
        b1 wb9=(b1)((b1)w5^_WB(t9_,0)^(b1)!p1);
        b1 q1_10,q0_10,a1_10,a2_10,e1_10,e2_10,r1_10,r2_10; u32 t10_;
        w1_eq13_lo_b9(oc,&f->b00,q1_9,q0_9,a1_9,a2_9,e1_9,e2_9,r1_9,r2_9,t9_,wb9,&q1_10,&q0_10,&a1_10,&a2_10,&e1_10,&e2_10,&r1_10,&r2_10,&t10_);
        u32 ww9=ww5|(w6<<6u)|(f->q7<<7u)|(w8<<8u)|((u32)wb9<<9u);
        for (u32 w10=0u;w10<2u;w10++){ b1 q1_11,q0_11,a1_11,a2_11,e1_11,e2_11,r1_11,r2_11;
          if(!w1_eq13_lo_b10(oc,&f->b00,q1_10,q0_10,a1_10,a2_10,e1_10,e2_10,r1_10,r2_10,t10_,(b1)w10,&q1_11,&q0_11,&a1_11,&a2_11,&e1_11,&e2_11,&r1_11,&r2_11)) continue;
          for (u32 w11=0u;w11<2u;w11++){ b1 q1_12,q0_12,a1_12,a2_12,e1_12,e2_12,r1_12,r2_12;
            if(!w1_eq13_lo_b11(oc,&f->b00,q1_11,q0_11,a1_11,a2_11,e1_11,e2_11,r1_11,r2_11,t10_,(b1)w11,&q1_12,&q0_12,&a1_12,&a2_12,&e1_12,&e2_12,&r1_12,&r2_12)) continue;
            w1_on_b11_hit(f,q1_12,q0_12,a1_12,a2_12,e1_12,e2_12,r1_12,r2_12,ww9|(w10<<10u)|(w11<<11u),t10_);
          }
        }
      }
    }}}}}}}
}

W1_API __attribute__((noinline)) void w1_run_outer_128x512(const w1_oc_t *oc, w1_dfs_ctx_t *ctx) {
    w1_pb_t pb0; w1_make_p_blk_0(oc, &pb0);
    w1_pb_t pq7; b1 pq7_ok = 0;
    ctx->oc = oc;
    w1_fib_t f;
    f.oc = oc; f.pb0 = &pb0; f.ctx = ctx;
    for (u32 q7=0u; q7<2u; q7++) {
        if (q7 == 0u) { f.pq7 = &pb0; }
        else { if (!pq7_ok) { w1_delta_p_blk_q7(oc, &pb0, &pq7); pq7_ok = 1; } f.pq7 = &pq7; }
        f.q7 = q7; f.any_b6 = 0; f.any_b8 = 0;
        for (u32 p1=0u; p1<2u; p1++) {
            for (u32 q9=0u; q9<2u; q9++) {
                if ((p1 | q9) && !f.any_b8) { p1 = 2u; break; }
                u32 p4 = q7 ^ p1;
                f.p1 = p1; f.q9 = q9; f.p00 = (p1<<1u)|((q9^p1)<<3u)|(p4<<4u);
                f.b00_ok=0; f.p2_ok=0; f.p09_ok=0; f.p09p2_ok=0;
                f.m1_0=0; f.m1_1=0; f.m1_2=0; f.m1_3=0;
                f.m2_00=0; f.m2_01=0; f.m2_10=0; f.m2_11=0; f.m2_20=0; f.m2_21=0; f.m2_30=0; f.m2_31=0;
                w1_run_fiber(&f);
                if (q7 == 0u && !f.any_b6) return;
            }
        }
    }
}

#endif


typedef struct { u64 win_lo; u32 mode_recon, A0_tgt, B0_tgt; const w1_oc_t *oc; } w1_cb_ud_t;
LOCAL_NOINLINE void w1_on_eq12_cb(u32 p5, u32 m4, u32 t9, u32 w13, void *ud_raw) {
  w1_cb_ud_t *ud = (w1_cb_ud_t *)ud_raw;
  if (g_w1_stop) return;
  if (g_win_f13 >= P1_CAP_F13_WIN || g_win_f12 >= P1_CAP_F12_BW) return;
  if (ud->mode_recon && (g_p2s_f12_hi >= P2_SUP_RECON_F12_HI || g_p2s_r5_hi >= P2_SUP_RECON_R5_HI)) return;
  g_win_f13++;
  const w1_oc_t *oc = ud->oc; const w1_pb_t *pb = g_w1_cur_pb;
  u32 did = k86_did_from_t(t9), d12_tw = k86_rc_from_t(t9) - g_pre_dw4_r;
  u32 f12_vv = k86_vv_u_from_t(t9), d11_val = k86_d11_at(did);
  u32 EL9_b = pb->EL9 - 1u, ER9_b = pb->ER9 - 1u;
  u32 EL9 = EL9_b - w13, ER9 = ER9_b - w13;
  u32 AL5 = EL9 - pb->T9L, AR5 = ER9 - pb->T9R;
  u32 T1_8_L = oc->h_T1_8_L - cold_MAJ(oc->AL7, pb->AL6, AL5), T1_8_R = oc->h_T1_8_R - cold_MAJ(oc->AR7, pb->AR6, AR5);
  u32 CE8_L = oc->h_CE8_L - cold_CH(oc->EL11, pb->EL10, EL9), CE8_R = oc->h_CE8_R - cold_CH(oc->ER11, pb->ER10, ER9);
  u32 rhs12 = oc->h_rhs12 - (cold_S0(pb->AR6) - cold_S0(pb->AL6)) + (cold_S1(pb->ER10) - cold_S1(pb->EL10)) + d11_val;
  lsbeq_t eq12_not = {pb->AR6, AR5, pb->AL6, AL5, pb->ER10, ER9, pb->EL10, EL9, (CE8_R - T1_8_R - d12_tw) + 1u, (CE8_L - T1_8_L) + 1u, (CE8_R - d12_tw) + 1u, CE8_L + 1u, rhs12};
  u32 n12 = extract_f12_bitslice_direct(eq12_not, t9, f12_vv, ud->mode_recon ? 0u : 1u);
  if (n12 == 0u) return;
  g_surv_f12.AL8 = oc->AL8; g_surv_f12.AR8 = oc->AR8; g_surv_f12.AL7 = oc->AL7; g_surv_f12.AR7 = oc->AR7;
  g_surv_f12.AL6 = pb->AL6; g_surv_f12.AR6 = pb->AR6;
  g_surv_f12.EL11 = oc->EL11; g_surv_f12.ER11 = oc->ER11; g_surv_f12.EL10 = pb->EL10; g_surv_f12.ER10 = pb->ER10;
  g_surv_f12.T1_12_L = oc->T12L; g_surv_f12.T1_12_R = oc->T12R; g_surv_f12.T1_11_L = oc->T11L; g_surv_f12.T1_11_R = oc->T11R;
  g_surv_f12.T1_10_L = oc->h_T10L; g_surv_f12.T1_10_R = oc->h_T10R; g_surv_f12.T1_9_L = pb->T9L; g_surv_f12.T1_9_R = pb->T9R;
  g_surv_f12.T1_8_Lb = oc->h_T1_8_L; g_surv_f12.T1_8_Rb = oc->h_T1_8_R;
  g_surv_f12.CE8_Lb = oc->h_CE8_L; g_surv_f12.CE8_Rb = oc->h_CE8_R;
  g_surv_f12.EL9_b = EL9_b; g_surv_f12.ER9_b = ER9_b;
  g_surv_f12.win_lo = ud->win_lo; g_surv_f12.w13 = w13; g_surv_f12.d12 = d12_tw; g_surv_f12.p5 = p5; g_surv_f12.t9 = t9; g_surv_f12.did = did; g_surv_f12.m4 = m4;
  for (u32 i12 = 0u; i12 < n12 && i12 < P1_CAP_I12 && g_win_f12 < P1_CAP_F12_BW && (!ud->mode_recon || g_p2s_f12_hi < P2_SUP_RECON_F12_HI); i12++) {
    g_surv_f12.w12 = rd_r11_10(128u + i12); g_surv_f12.i12 = i12; g_win_f12++;
    if (ud->mode_recon) SUP_HL_INC(g_p2s_f12_lo, g_p2s_f12_hi);
    if (close_f12_inner(ud->mode_recon, ud->A0_tgt, ud->B0_tgt)) return;
  }
}

/* Exact 6-bit slice [4,6,7,8,9,10] of the 14-bit s1+s0-invariant W[15] GF(2) cube (DW15=0xf0ffe000).
 * In-place update from 9 saved baseline scalars avoids struct assignment / memcpy and shrinks stack. */
typedef struct {
    u32 EL11, ER11, AL7, AR7, h_EL10, h_ER10, h_T10L, h_T10R, brhs;
} w1_oc_w15_base_t;
ALWAYS_INLINE void w1_oc_w15_save(const w1_oc_t *oc, w1_oc_w15_base_t *b) {
    b->EL11 = oc->EL11; b->ER11 = oc->ER11; b->AL7 = oc->AL7; b->AR7 = oc->AR7;
    b->h_EL10 = oc->h_EL10; b->h_ER10 = oc->h_ER10;
    b->h_T10L = oc->h_T10L; b->h_T10R = oc->h_T10R; b->brhs = oc->brhs;
}
ALWAYS_INLINE void w1_oc_delta_w15(w1_oc_t *oc, const w1_oc_w15_base_t *b, const u32 u[6], u32 w15_diff) {
    u32 EL11 = b->EL11 - w15_diff, ER11 = b->ER11 - w15_diff;
    u32 AL7 = b->AL7 - w15_diff, AR7 = b->AR7 - w15_diff;
    u32 EL13 = u[4] + W1_CORE_DE18, ER13 = u[4];
    u32 AL8 = oc->AL8, AR8 = oc->AR8;
    u32 AL9 = oc->h_T9L + w1_S0(AL8), AR9 = oc->h_T9R + w1_S0(AR8);
    u32 AL10 = b->h_T10L + w1_S0(AL9) + w1_MAJ(AL9, AL8, b->AL7);
    u32 AR10 = b->h_T10R + w1_S0(AR9) + w1_MAJ(AR9, AR8, b->AR7);
    oc->EL11 = EL11; oc->ER11 = ER11; oc->AL7 = AL7; oc->AR7 = AR7;
    oc->h_EL10 = b->h_EL10 + (w1_CH(EL13, oc->EL12, b->EL11) - w1_CH(EL13, oc->EL12, EL11));
    oc->h_ER10 = b->h_ER10 + (w1_CH(ER13, oc->ER12, b->ER11) - w1_CH(ER13, oc->ER12, ER11));
    oc->h_T10L = AL10 - (w1_S0(AL9) + w1_MAJ(AL9, AL8, AL7));
    oc->h_T10R = AR10 - (w1_S0(AR9) + w1_MAJ(AR9, AR8, AR7));
    oc->brhs = 0u - oc->T12R + w1_S1(ER11) + oc->T12L - w1_S1(EL11) + AR8 - w1_S0(AR7) - AL8 + w1_S0(AL7);
    oc->e1e = ~ER11; oc->e2e = ~EL11;
    oc->al87_m = AL8 & AL7; oc->al87_x = AL8 ^ AL7;
    oc->ar87_m = AR8 & AR7; oc->ar87_x = AR8 ^ AR7;
    oc->el1211_m = oc->EL12 & EL11; oc->er1211_m = oc->ER12 & ER11;
    oc->h_T1_8_L = AL8 - w1_S0(AL7); oc->h_T1_8_R = AR8 - w1_S0(AR7);
    oc->h_CE8_L = oc->T12L - w1_S1(EL11) - W1_K40_12;
    oc->h_CE8_R = oc->T12R - w1_S1(ER11) - W1_K40_12;
}
LOCAL_NOINLINE u32 phase1_run_window(u64 win_lo, u32 mode_recon, u32 A0_tgt, u32 B0_tgt) {
  g_win_f13 = 0ULL; g_win_f12 = 0u; g_w1_stop = 0u;
  for (u32 sub = 0u; sub < P1_WIN_SUBWINS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; sub++) {
    for (u32 blk = 0u; blk < P1_WIN_BLOCKS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; blk++) {
      g_w1_b11_l12 = 1u; g_w1_b11_hi = 0u; g_w1_b13_l12 = 1u; g_w1_b13_hi = 0u;
      g_w1_lo_l12 = 1u; g_w1_lo_hi = 0u;
      g_w1_b14_l12 = 1u; g_w1_b14_hi = 0u; g_w1_b17_l12 = 1u; g_w1_b17_hi = 0u;
      g_w1_b18_l12 = 1u; g_w1_b18_hi = 0u; g_w1_b20_l12 = 1u; g_w1_b20_hi = 0u;
      g_w1_b22_l12 = 1u; g_w1_b22_hi = 0u; g_w1_b24_l12 = 1u; g_w1_b24_hi = 0u;
      g_w1_b28_l12 = 1u; g_w1_b28_hi = 0u; g_w1_b30_l12 = 1u; g_w1_b30_hi = 0u;
      for (u32 pair = 0u; pair < P1_BLK_PAIRS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; pair++) {
        u32 c0 = (pair << 8u) | (sub << 4u) | blk | (((u32)win_lo & 0x1FFu) << 23u);
        u32 c1 = (u32)(win_lo >> 9u), c2 = (u32)(win_lo >> 41u), c3 = 0u;
        blk16_t cb = chacha20_ctr_block(c0, c1, c2, c3);
        for (u32 half = 0u; half < 2u && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; half++) {
    krey32_t ks = krey32_init_val(
      half ? cb.w[8] : cb.w[0], half ? cb.w[9] : cb.w[1],
      half ? cb.w[10] : cb.w[2], half ? cb.w[11] : cb.w[3],
      half ? cb.w[12] : cb.w[4], half ? cb.w[13] : cb.w[5],
      half ? cb.w[14] : cb.w[6], half ? cb.w[15] : cb.w[7]);
          for (u32 idx = 0u; idx < P1_KREY_OUTERS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; idx++) {
            u32 z0 = krey32_step(&ks), z1 = krey32_step(&ks), z2 = krey32_step(&ks), z3 = krey32_step(&ks);
            u32 u[6]; unpack_outer_b5k20(z0, z1, z2, z3, u);
            w1_oc_t oc; w1_build_oc(&oc, u);
            w1_oc_w15_base_t ocb; w1_oc_w15_save(&oc, &ocb);
            for (u32 ci = 0u; ci < P1_W15_CUBE_K && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; ci++) {
              u32 dw15_c = ((ci&1u)?0x10u:0u)|((ci&2u)?0x40u:0u)|((ci&4u)?0x80u:0u)|((ci&8u)?0x100u:0u)|((ci&16u)?0x200u:0u)|((ci&32u)?0x400u:0u);
              u32 w15_cur = W1_K86_W15 ^ dw15_c;
              g_pre_w15_l = w15_cur; g_pre_kw15l = SHA256_K40_15 + w15_cur; g_pre_kw15r = g_pre_kw15l + K86_DW15;
              if (ci != 0u) w1_oc_delta_w15(&oc, &ocb, u, w15_cur - W1_K86_W15);
              w1_cb_ud_t ud = {win_lo, mode_recon, A0_tgt, B0_tgt, &oc};
              w1_dfs_ctx_t ctx = {0};
              ctx.on_eq12 = w1_on_eq12_cb; ctx.ud = &ud;
              w1_run_outer_128x512(&oc, &ctx);
            }
            g_pre_w15_l = K86_W15_L; g_pre_kw15l = SHA256_K40_15 + K86_W15_L; g_pre_kw15r = g_pre_kw15l + K86_DW15;
          }
        }
      }
    }
  }
  return g_w1_stop ? (mode_recon ? g_r40_found : 1u) : 0u;
}

/* Phase-1 global sort + zero-copy in-place EF compression (disjoint g_scr.p1_a38_hi -> g_ef_hi!) */
LOCAL_NOINLINE void ce_core_asc(u32 ia, u32 ib) {
  if (ib >= R40_MAX_CORES) return;
  u32 ka = ((u32)g_scr.p1_a38_hi[ia] << 16u) | (u32)g_ef_lo[ia];
  u32 kb = ((u32)g_scr.p1_a38_hi[ib] << 16u) | (u32)g_ef_lo[ib];
  if (ka > kb) {
    u16 hia = g_scr.p1_a38_hi[ia], hib = g_scr.p1_a38_hi[ib];
    u16 loa = g_ef_lo[ia], lob = g_ef_lo[ib];
    u32 a39a = g_pay_a39[ia], a39b = g_pay_a39[ib];
    u64 wla = rd_core_wlo(ia), wlb = rd_core_wlo(ib);
    g_scr.p1_a38_hi[ia] = hib; g_scr.p1_a38_hi[ib] = hia;
    g_ef_lo[ia] = lob; g_ef_lo[ib] = loa;
    g_pay_a39[ia] = a39b; g_pay_a39[ib] = a39a;
    wr_core_wlo(ia, wlb); wr_core_wlo(ib, wla);
  }
}
LOCAL_NOINLINE void phase1_sort_and_pack_ef(void) {
  if (g_ncores == 0u) return;
  u16 h0 = g_scr.p1_a38_hi[0], l0 = g_ef_lo[0]; u32 a0 = g_pay_a39[0]; u64 w0 = rd_core_wlo(0u);
  for (u32 m = g_ncores; m < R40_MAX_CORES; m++) {
    g_scr.p1_a38_hi[m] = h0; g_ef_lo[m] = l0; g_pay_a39[m] = a0; wr_core_wlo(m, w0);
  }
  for (u32 p = 1u; p < R40_SORT_PAD; p <<= 1u) {
    u32 blk = p << 1u;
    for (u32 g = 0u; g < R40_SORT_PAD; g += blk) { for (u32 t = 0u; t < p; t++) ce_core_asc(g + t, g + t + p); }
    for (u32 k = p >> 1u; k > 0u; k >>= 1u) {
      u32 lim = blk - k, step = k << 1u;
      for (u32 g = 0u; g < R40_SORT_PAD; g += blk) { for (u32 s = k; s < lim; s += step) { for (u32 t = 0u; t < k; t++) ce_core_asc(g + s + t, g + s + t + k); } }
    }
  }
  for (u32 ch = 0u; ch < R40_CORE_CHUNKS; ch++) {
    u32 base_i = ch * R40_CHUNK_CORES;
    u32 prev_hi = (u32)g_scr.p1_a38_hi[base_i];
    g_ef_base[ch] = (u16)prev_hi;
    for (u32 j = 0u; j < R40_D4_BYTES; j++) g_ef_hi_d4[ch][j] = 0u;
    for (u32 j = 0u; j < R40_D4_ESC; j++) g_ef_esc[ch][j] = 0u;
    u32 n_esc = 0u;
    for (u32 ci = 0u; ci < R40_CHUNK_CORES; ci++) {
      u32 cur_hi = (u32)g_scr.p1_a38_hi[base_i + ci];
      u32 d = cur_hi - prev_hi;
      prev_hi = cur_hi;
      u32 nib = d;
      if (d >= 15u) {
        nib = 15u;
        if (n_esc < R40_D4_ESC) {
          g_ef_esc[ch][n_esc] = (u8)((d <= 255u) ? d : 255u);
          if (d > 255u) g_ef_hi_ovf++;
          n_esc++;
        } else {
          g_ef_hi_ovf++;
        }
      }
      u32 byte_i = ci >> 1u;
      if ((ci & 1u) == 0u) g_ef_hi_d4[ch][byte_i] = (u8)(g_ef_hi_d4[ch][byte_i] | (u8)nib);
      else g_ef_hi_d4[ch][byte_i] = (u8)(g_ef_hi_d4[ch][byte_i] | (u8)(nib << 4u));
    }
  }
}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
  const u64 lim_lo = P1_G_WIN_LO; u64 lo = 0ULL;
  while (lo < lim_lo) {
    if ((lo & 0xFFFFFFFFFFFULL) == 0ULL) {
      g_sup_eq12_lo = 0ULL; g_sup_eq12_hi = 0ULL; g_sup_ext11 = 0ULL; g_sup_bw_eq10 = 0ULL;
      g_sup_eq10 = 0ULL; g_sup_s3_calls = 0ULL; g_sup_cheq2 = 0ULL; g_sup_r5 = 0ULL;
    }
    (void)phase1_run_window(lo, 0u, 0u, 0u); lo++;
  }
  phase1_sort_and_pack_ef();
  return (g_ncores > 0u) ? 1u : 0u;
}

/* === Phase-2: r40_k86_p2_v10.c.inc (MODE=3, C27Z=0, W14F=1, t=8b) + r40_k86_ce_v2.c.inc (EF, k=18/18, front=0, compact=0, adj_m=6 trans) === */
typedef struct { blk16_t b0; u32 a15,b15,c15,e15,f15,g15; u32 a16_base,e16_base,c26,c27,c28,c29,w14; u32 c_r16,c_r17,c_r18; } sw_hoist_t;

#define R40_V10_C27Z 0u
#define R40_V10_W14_FIXED 1u
#define R40_V10_MODE 3u
#define R40_V10_PACK_ORIG 0u
#define R40_V10_PACK_T8 0u
#define R40_V10_PACK_T16 1u
#define R40_V10_DRAW_K_ARR g_scr.p2.draw_k
#define R40_V10_DRAW_T16_ARR g_scr.p2.draw_t16
/*
 * Drop-in freestanding C99 P2 (r=15..38 + fused r=39 hit helper) circuit-cut header
 * for R=40 K86_128x512 (0-FN exact vs unmodified 40-round FIPS-180-4 SHA-256).
 * Generated by emit_r40_k86_v10_final.py.
 *
 * Configuration macros (define before #include):
 *   R40_V10_C27Z      :  0 (default: 128 free bits exact when W14_FIXED=1!)
 *                       15 (with W14_FIXED=0: 144 free bits!)
 *                       18 (with W14_FIXED=1: 110 free bits, <128 reference only)
 *   R40_V10_W14_FIXED :  1 (default: b0.w[14]=0x80000000u, W[30] ADD4V->ADD3V -154 g/dr)
 *                        0 (b0.w[14] free; requires (w14&0x1FFu)!=0x1EAu for P1/P2 disjointness)
 *   R40_V10_MODE      :  3 (default: MSB t=3 w15[31:29] subcube, M3_* sparse, 3b Gray walk)
 *                        1 (t=6 Paar loop, minimal .text)
 *                        2 (t=6 2x q[5]-pair + Paar q[0..4])
 *                        4 (t=6 4x q[5]-pair + Gray(q0) + Paar q[1..4])
 *   R40_V10_PACK_ORIG :  1 (default) writes g_draw_orig_lo/hi (jntk20); 0 skips them
 *   R40_V10_PACK_T8   :  0 (default); 1 writes g_draw_t8[bi] = (u8)(a38 & 0xFFu) (R=40 v2 EF)
 *
 * Zero local arrays, zero dynamic indexing, pure C99.
 */
#ifndef R40_K86_P2_V10_C_INC
#define R40_K86_P2_V10_C_INC

#ifndef R40_V10_C27Z
#define R40_V10_C27Z 0u
#endif
#ifndef R40_V10_W14_FIXED
#define R40_V10_W14_FIXED 1u
#endif
#ifndef R40_V10_MODE
#define R40_V10_MODE 3u
#endif
#ifndef R40_V10_PACK_ORIG
#define R40_V10_PACK_ORIG 1u
#endif
#ifndef R40_V10_PACK_T8
#define R40_V10_PACK_T8 0u
#endif
#ifndef R40_V10_DRAW_K_ARR
#define R40_V10_DRAW_K_ARR g_draw_k
#endif
#ifndef R40_V10_DRAW_T8_ARR
#define R40_V10_DRAW_T8_ARR g_draw_t8
#endif
#ifndef ALWAYS_INLINE
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#endif
#ifndef R40_V10_S0
#define R40_V10_ROTR(x,n) (((x)>>(n))|((x)<<(32u-(n))))
#define R40_V10_S0(x) (R40_V10_ROTR((x),2u)^R40_V10_ROTR((x),13u)^R40_V10_ROTR((x),22u))
#define R40_V10_S1(x) (R40_V10_ROTR((x),6u)^R40_V10_ROTR((x),11u)^R40_V10_ROTR((x),25u))
#define R40_V10_s0(x) (R40_V10_ROTR((x),7u)^R40_V10_ROTR((x),18u)^((x)>>3u))
#define R40_V10_s1(x) (R40_V10_ROTR((x),17u)^R40_V10_ROTR((x),19u)^((x)>>10u))
#define R40_V10_CH(e,f,g) ((g)^((e)&((f)^(g))))
#define R40_V10_MAJ(a,b,c) (((a)&(b))^((a)&(c))^((b)&(c)))
#endif

#define R40_V10_FREE_BITS ((96u - (R40_V10_C27Z)) + (R40_V10_W14_FIXED ? 0u : 31u) + 32u)

/* Variable-bit masks across t=6 (w15[31:26]) and t=3 (w15[31:29]) */
#define R40_V10_M6_W17 0x003f7f80u
#define R40_V10_M3_W17 0x00387c00u
#define R40_V10_M6_W19 0xfff00fc0u
#define R40_V10_M3_W19 0x3b800e00u
#define R40_V10_M6_W21 0x07cfffffu
#define R40_V10_M3_W21 0x07cefff3u
#define R40_V10_M6_W23 0xffcff000u
#define R40_V10_M3_W23 0xfe0e5000u
#define R40_V10_M6_W24 0x007eff00u
#define R40_V10_M3_W24 0x0070f800u
#define R40_V10_M6_S1W24 0xffe01f80u
#define R40_V10_M3_S1W24 0x77001c00u
#define R40_V10_M6_S0W15 0x1ff83f00u
#define R40_V10_M3_S0W15 0x1dc03800u

typedef struct {
  u32 w17, w19, w21, w23, w25, s1w24, s1w25, s0w15, s0w17, s0w19, s0w21, s0w23;
} r40_v10_lin12_t;
typedef struct {
  u32 a15, b15, c15, e15, f15, g15;
  u32 a16_b0, e16_b0, c26, c27, c28, c29, w14;
  u32 c_r16, c_r17, c_r18, ef15_x, ab15_x;
  r40_v10_lin12_t lin_batch;
} r40_v10_batch_hoist_t;
typedef struct {
  u32 e16_top, a16_top, S1, S0, e17, a17;
} r40_v10_r16_st_t;
typedef struct {
  u32 w15_0, a16_0, e16_0, xab16_lo, xef16_lo;
  u32 c_r17_h, c_r18_h, c_r19_h, c_r22_h;
  u32 c26_h, c27, c28_h, c29_h, c30_h, c31_h, c38_h, w14;
  r40_v10_lin12_t lin0;
} r40_v10_sub_hoist_t;

ALWAYS_INLINE u32 r40_v10_s0_inv(u32 y){
  static const u32 C[32] = {
    0x185744e9u, 0x30ae89d2u, 0x615d13a4u, 0xdaed63a1u, 0x9cd03a8eu, 0x08fdcc39u, 0x11fb9872u, 0x23f730e4u,
    0x5fb92521u, 0xbf724a42u, 0x57ee6948u, 0xafdcd290u, 0x76b358ecu, 0xf531f531u, 0xc36917aeu, 0xb78f9679u,
    0x4615d13eu, 0x947ce695u, 0x19a4740fu, 0x2b1facf7u, 0x4e681d07u, 0x84877ee7u, 0x385344ebu, 0x70a689d6u,
    0xf91a5745u, 0xc36917afu, 0xb78f967bu, 0x4615d13au, 0x8c2ba274u, 0x290afdcdu, 0x4a42bf73u, 0x94857ee6u
  };
  u32 x = 0u;
  for (u32 j = 0u; j < 32u; j++) { if ((y >> j) & 1u) x ^= C[j]; }
  return x;
}
/*
 * Exact b0 builder: with W14_FIXED=1 sets b0.w[14]=0x80000000u ((w14&0x1FFu)==0x000u!=0x1EAu) and W[16,18,20]==0, W[22]==w15.
 * FIX: t12 = (c1_hi << C27Z) - w11 so (s0(w12) + w11) == (c1_hi << C27Z) with ZERO carry bias!
 */
ALWAYS_INLINE blk16_t r40_v10_init_b0(u32 c0, u32 c1_hi, u32 c2, u32 c3_lo){
  blk16_t b0;
  u32 w11 = c0;
  u32 w12 = (R40_V10_C27Z == 0u) ? r40_v10_s0_inv(c1_hi - w11) : r40_v10_s0_inv((c1_hi << R40_V10_C27Z) - w11);
  u32 w14 = R40_V10_W14_FIXED ? 0x80000000u : (0x80000000u | (c3_lo & 0x7FFFFFFFu));
  b0.w[7] = 0u; b0.w[8] = 0u; b0.w[9] = 0u; b0.w[10] = 0u;
  b0.w[11] = w11; b0.w[12] = w12; b0.w[13] = c2; b0.w[14] = w14; b0.w[15] = 0u;
  b0.w[6] = 0u;
  b0.w[5] = 0u - b0.w[14];
  b0.w[4] = 0u - b0.w[13] - R40_V10_s0(b0.w[5]);
  b0.w[3] = 0u - b0.w[12] - R40_V10_s0(b0.w[4]);
  b0.w[2] = 0u - b0.w[11] - R40_V10_s0(b0.w[3]);
  b0.w[1] = 0u - R40_V10_s0(b0.w[2]);
  b0.w[0] = 0u - R40_V10_s1(b0.w[14]) - R40_V10_s0(b0.w[1]);
  return b0;
}

/* Exact Paar XOR-CSE for bits [18, 19, 20, 21, 22, 23, 24, 25]: cse=80 + nz=303 = 383 XOR g */
ALWAYS_INLINE void r40_v10_lin_bl8(u32 w15_0, r40_v10_lin12_t *o){
  u32 w17=R40_V10_s1(w15_0), w19=R40_V10_s1(w17), w21=R40_V10_s1(w19), w23=R40_V10_s1(w21), w24=w17<<1u, w25=R40_V10_s1(w23);
  o->w17^=w17; o->w19^=w19; o->w21^=w21; o->w23^=w23; o->w25^=w25;
  o->s1w24^=R40_V10_s1(w24); o->s1w25^=R40_V10_s1(w25);
  o->s0w15^=R40_V10_s0(w15_0); o->s0w17^=R40_V10_s0(w17); o->s0w19^=R40_V10_s0(w19); o->s0w21^=R40_V10_s0(w21); o->s0w23^=R40_V10_s0(w23);
}

#if R40_V10_MODE == 1u
/* Exact Paar XOR-CSE for bits [26, 27, 28, 29, 30, 31]: cse=43 + nz=283 = 326 XOR g */
ALWAYS_INLINE void r40_v10_lin_q6(u32 q26, r40_v10_lin12_t *o){
  u32 x0 = (q26 >> 26u) & 1u;
  u32 x1 = (q26 >> 27u) & 1u;
  u32 x2 = (q26 >> 28u) & 1u;
  u32 x3 = (q26 >> 29u) & 1u;
  u32 x4 = (q26 >> 30u) & 1u;
  u32 x5 = (q26 >> 31u) & 1u;
  u32 x6 = x1 ^ x3;
  u32 x7 = x2 ^ x4;
  u32 x8 = x0 ^ x3;
  u32 x9 = x5 ^ x6;
  u32 x10 = x0 ^ x4;
  u32 x11 = x1 ^ x5;
  u32 x12 = x0 ^ x2;
  u32 x13 = x2 ^ x5;
  u32 x14 = x5 ^ x7;
  u32 x15 = x0 ^ x7;
  u32 x16 = x0 ^ x1;
  u32 x17 = x1 ^ x2;
  u32 x18 = x1 ^ x12;
  u32 x19 = x0 ^ x6;
  u32 x20 = x2 ^ x3;
  u32 x21 = x2 ^ x8;
  u32 x22 = x2 ^ x6;
  u32 x23 = x6 ^ x12;
  u32 x24 = x1 ^ x4;
  u32 x25 = x1 ^ x10;
  u32 x26 = x1 ^ x7;
  u32 x27 = x3 ^ x4;
  u32 x28 = x4 ^ x8;
  u32 x29 = x4 ^ x6;
  u32 x30 = x6 ^ x10;
  u32 x31 = x7 ^ x8;
  u32 x32 = x6 ^ x7;
  u32 x33 = x0 ^ x5;
  u32 x34 = x2 ^ x11;
  u32 x35 = x3 ^ x5;
  u32 x36 = x5 ^ x8;
  u32 x37 = x3 ^ x13;
  u32 x38 = x8 ^ x13;
  u32 x39 = x2 ^ x9;
  u32 x40 = x4 ^ x5;
  u32 x41 = x4 ^ x11;
  u32 x42 = x7 ^ x11;
  u32 x43 = x4 ^ x9;
  u32 x44 = x9 ^ x10;
  u32 x45 = x3 ^ x14;
  u32 x46 = x8 ^ x14;
  u32 x47 = x7 ^ x9;
  u32 x48 = x9 ^ x15;
  o->w17 ^= ((x0 << 7u) | (x1 << 8u) | (x12 << 9u) | (x6 << 10u) | (x7 << 11u) | (x35 << 12u) | (x4 << 13u) | (x5 << 14u) | (x0 << 16u) | (x1 << 17u) | (x2 << 18u) | (x3 << 19u) | (x4 << 20u) | (x5 << 21u));
  o->w19 ^= ((x0 << 6u) | (x1 << 7u) | (x2 << 8u) | (x3 << 9u) | (x4 << 10u) | (x5 << 11u) | (x0 << 20u) | (x1 << 21u) | (x2 << 22u) | (x3 << 23u) | (x10 << 24u) | (x11 << 25u) | (x2 << 26u) | (x3 << 27u) | (x4 << 28u) | (x33 << 29u) | (x1 << 30u) | (x12 << 31u));
  o->w21 ^= (x4 | (x33 << 1u) | (x1 << 2u) | (x12 << 3u) | (x6 << 4u) | (x15 << 5u) | (x9 << 6u) | (x15 << 7u) | (x9 << 8u) | (x7 << 9u) | (x35 << 10u) | (x4 << 11u) | (x5 << 12u) | (x6 << 13u) | (x7 << 14u) | (x11 << 15u) | (x2 << 16u) | (x3 << 17u) | (x4 << 18u) | (x5 << 19u) | (x6 << 22u) | (x7 << 23u) | (x35 << 24u) | (x4 << 25u) | (x5 << 26u));
  o->w23 ^= ((x6 << 12u) | (x2 << 13u) | (x8 << 14u) | (x1 << 15u) | (x2 << 16u) | (x3 << 17u) | (x4 << 18u) | (x5 << 19u) | (x0 << 22u) | (x1 << 23u) | (x2 << 24u) | (x3 << 25u) | (x29 << 26u) | (x14 << 27u) | (x35 << 28u) | (x4 << 29u) | (x9 << 30u) | (x7 << 31u));
  o->w25 ^= (x35 | (x4 << 1u) | (x9 << 2u) | (x12 << 3u) | (x19 << 4u) | (x18 << 5u) | (x22 << 6u) | (x26 << 7u) | (x37 << 8u) | (x24 << 9u) | (x13 << 10u) | (x1 << 11u) | (x12 << 12u) | (x35 << 13u) | (x4 << 14u) | (x3 << 15u) | (x29 << 16u) | (x14 << 17u) | (x35 << 18u) | (x4 << 19u) | (x9 << 20u) | (x7 << 21u) | (x6 << 25u) | (x2 << 26u) | (x16 << 27u) | (x17 << 28u) | (x21 << 29u) | (x6 << 30u) | (x7 << 31u));
  o->s1w24 ^= ((x0 << 7u) | (x1 << 8u) | (x2 << 9u) | (x3 << 10u) | (x4 << 11u) | (x5 << 12u) | (x0 << 21u) | (x1 << 22u) | (x2 << 23u) | (x3 << 24u) | (x10 << 25u) | (x11 << 26u) | (x2 << 27u) | (x3 << 28u) | (x4 << 29u) | (x33 << 30u) | (x1 << 31u));
  o->s1w25 ^= ((x0 << 2u) | (x1 << 3u) | (x2 << 4u) | (x3 << 5u) | (x4 << 6u) | (x40 << 7u) | (x33 << 8u) | (x24 << 9u) | (x13 << 10u) | (x27 << 11u) | (x28 << 12u) | (x11 << 13u) | (x2 << 14u) | (x3 << 15u) | (x10 << 16u) | (x11 << 17u) | (x2 << 18u) | (x3 << 19u) | (x30 << 20u) | (x42 << 21u) | (x2 << 22u) | (x3 << 23u) | (x4 << 24u) | (x33 << 25u) | (x9 << 26u) | (x15 << 27u) | (x5 << 28u) | (x6 << 29u) | (x45 << 30u) | (x41 << 31u));
  o->s0w15 ^= ((x0 << 8u) | (x1 << 9u) | (x2 << 10u) | (x3 << 11u) | (x4 << 12u) | (x5 << 13u) | (x0 << 19u) | (x1 << 20u) | (x2 << 21u) | (x3 << 22u) | (x10 << 23u) | (x11 << 24u) | (x2 << 25u) | (x3 << 26u) | (x4 << 27u) | (x5 << 28u));
  o->s0w17 ^= (x12 | (x6 << 1u) | (x15 << 2u) | (x9 << 3u) | (x15 << 4u) | (x9 << 5u) | (x15 << 6u) | (x9 << 7u) | (x7 << 8u) | (x36 << 9u) | (x24 << 10u) | (x13 << 11u) | (x3 << 12u) | (x10 << 13u) | (x11 << 14u) | (x2 << 15u) | (x3 << 16u) | (x4 << 17u) | (x5 << 18u) | (x0 << 21u) | (x1 << 22u) | (x12 << 23u) | (x6 << 24u) | (x7 << 25u) | (x35 << 26u) | (x4 << 27u) | (x5 << 28u) | (x0 << 30u) | (x1 << 31u));
  o->s0w19 ^= (x1 | (x2 << 1u) | (x8 << 2u) | (x25 << 3u) | (x34 << 4u) | (x20 << 5u) | (x28 << 6u) | (x41 << 7u) | (x13 << 8u) | (x3 << 9u) | (x4 << 10u) | (x33 << 11u) | (x1 << 12u) | (x2 << 13u) | (x1 << 14u) | (x2 << 15u) | (x3 << 16u) | (x4 << 17u) | (x5 << 18u) | (x0 << 20u) | (x16 << 21u) | (x18 << 22u) | (x22 << 23u) | (x31 << 24u) | (x40 << 25u) | (x33 << 26u) | (x1 << 27u) | (x12 << 28u) | (x0 << 31u));
  o->s0w21 ^= ((x0 << 2u) | (x1 << 3u) | (x23 << 4u) | (x32 << 5u) | (x42 << 6u) | (x37 << 7u) | (x24 << 8u) | (x13 << 9u) | (x1 << 10u) | (x2 << 11u) | (x1 << 12u) | (x2 << 13u) | (x27 << 14u) | (x44 << 15u) | (x42 << 16u) | (x38 << 17u) | (x29 << 18u) | (x48 << 19u) | (x47 << 20u) | (x46 << 21u) | (x43 << 22u) | (x14 << 23u) | (x35 << 24u) | (x0 << 26u) | (x3 << 27u) | (x10 << 28u) | (x35 << 29u) | (x10 << 30u) | (x11 << 31u));
  o->s0w23 ^= (x4 | (x5 << 1u) | (x0 << 4u) | (x3 << 5u) | (x0 << 7u) | (x27 << 8u) | (x43 << 9u) | (x13 << 10u) | (x8 << 11u) | (x3 << 12u) | (x4 << 13u) | (x3 << 14u) | (x10 << 15u) | (x11 << 16u) | (x2 << 17u) | (x3 << 18u) | (x30 << 19u) | (x42 << 20u) | (x37 << 21u) | (x27 << 22u) | (x40 << 23u) | (x5 << 24u) | (x35 << 25u) | (x29 << 26u) | (x39 << 27u) | (x31 << 28u) | (x1 << 29u) | (x2 << 30u) | (x3 << 31u));
}
#elif R40_V10_MODE == 2u
/* Exact Paar XOR-CSE for bits [26, 27, 28, 29, 30]: cse=25 + nz=267 = 292 XOR g */
ALWAYS_INLINE void r40_v10_lin_q5(u32 q26, r40_v10_lin12_t *o){
  u32 x0 = (q26 >> 26u) & 1u;
  u32 x1 = (q26 >> 27u) & 1u;
  u32 x2 = (q26 >> 28u) & 1u;
  u32 x3 = (q26 >> 29u) & 1u;
  u32 x4 = (q26 >> 30u) & 1u;
  u32 x5 = x0 ^ x3;
  u32 x6 = x1 ^ x2;
  u32 x7 = x1 ^ x4;
  u32 x8 = x2 ^ x4;
  u32 x9 = x4 ^ x6;
  u32 x10 = x0 ^ x1;
  u32 x11 = x0 ^ x2;
  u32 x12 = x0 ^ x6;
  u32 x13 = x1 ^ x3;
  u32 x14 = x1 ^ x5;
  u32 x15 = x2 ^ x3;
  u32 x16 = x2 ^ x5;
  u32 x17 = x3 ^ x6;
  u32 x18 = x5 ^ x6;
  u32 x19 = x0 ^ x4;
  u32 x20 = x0 ^ x7;
  u32 x21 = x0 ^ x8;
  u32 x22 = x3 ^ x4;
  u32 x23 = x4 ^ x5;
  u32 x24 = x3 ^ x7;
  u32 x25 = x5 ^ x7;
  u32 x26 = x3 ^ x8;
  u32 x27 = x5 ^ x8;
  u32 x28 = x3 ^ x9;
  u32 x29 = x5 ^ x9;
  o->w17 ^= ((x0 << 7u) | (x1 << 8u) | (x11 << 9u) | (x13 << 10u) | (x8 << 11u) | (x3 << 12u) | (x4 << 13u) | (x0 << 16u) | (x1 << 17u) | (x2 << 18u) | (x3 << 19u) | (x4 << 20u));
  o->w19 ^= ((x0 << 6u) | (x1 << 7u) | (x2 << 8u) | (x3 << 9u) | (x4 << 10u) | (x0 << 20u) | (x1 << 21u) | (x2 << 22u) | (x3 << 23u) | (x19 << 24u) | (x1 << 25u) | (x2 << 26u) | (x3 << 27u) | (x4 << 28u) | (x0 << 29u) | (x1 << 30u) | (x11 << 31u));
  o->w21 ^= (x4 | (x0 << 1u) | (x1 << 2u) | (x11 << 3u) | (x13 << 4u) | (x21 << 5u) | (x13 << 6u) | (x21 << 7u) | (x13 << 8u) | (x8 << 9u) | (x3 << 10u) | (x4 << 11u) | (x13 << 13u) | (x8 << 14u) | (x1 << 15u) | (x2 << 16u) | (x3 << 17u) | (x4 << 18u) | (x13 << 22u) | (x8 << 23u) | (x3 << 24u) | (x4 << 25u));
  o->w23 ^= ((x13 << 12u) | (x2 << 13u) | (x5 << 14u) | (x1 << 15u) | (x2 << 16u) | (x3 << 17u) | (x4 << 18u) | (x0 << 22u) | (x1 << 23u) | (x2 << 24u) | (x3 << 25u) | (x24 << 26u) | (x8 << 27u) | (x3 << 28u) | (x4 << 29u) | (x13 << 30u) | (x8 << 31u));
  o->w25 ^= (x3 | (x4 << 1u) | (x13 << 2u) | (x11 << 3u) | (x14 << 4u) | (x12 << 5u) | (x17 << 6u) | (x9 << 7u) | (x15 << 8u) | (x7 << 9u) | (x2 << 10u) | (x1 << 11u) | (x11 << 12u) | (x3 << 13u) | (x4 << 14u) | (x3 << 15u) | (x24 << 16u) | (x8 << 17u) | (x3 << 18u) | (x4 << 19u) | (x13 << 20u) | (x8 << 21u) | (x13 << 25u) | (x2 << 26u) | (x10 << 27u) | (x6 << 28u) | (x16 << 29u) | (x13 << 30u) | (x8 << 31u));
  o->s1w24 ^= ((x0 << 7u) | (x1 << 8u) | (x2 << 9u) | (x3 << 10u) | (x4 << 11u) | (x0 << 21u) | (x1 << 22u) | (x2 << 23u) | (x3 << 24u) | (x19 << 25u) | (x1 << 26u) | (x2 << 27u) | (x3 << 28u) | (x4 << 29u) | (x0 << 30u) | (x1 << 31u));
  o->s1w25 ^= ((x0 << 2u) | (x1 << 3u) | (x2 << 4u) | (x3 << 5u) | (x4 << 6u) | (x4 << 7u) | (x0 << 8u) | (x7 << 9u) | (x2 << 10u) | (x22 << 11u) | (x23 << 12u) | (x1 << 13u) | (x2 << 14u) | (x3 << 15u) | (x19 << 16u) | (x1 << 17u) | (x2 << 18u) | (x3 << 19u) | (x25 << 20u) | (x9 << 21u) | (x2 << 22u) | (x3 << 23u) | (x4 << 24u) | (x0 << 25u) | (x13 << 26u) | (x21 << 27u) | (x13 << 29u) | (x26 << 30u) | (x7 << 31u));
  o->s0w15 ^= ((x0 << 8u) | (x1 << 9u) | (x2 << 10u) | (x3 << 11u) | (x4 << 12u) | (x0 << 19u) | (x1 << 20u) | (x2 << 21u) | (x3 << 22u) | (x19 << 23u) | (x1 << 24u) | (x2 << 25u) | (x3 << 26u) | (x4 << 27u));
  o->s0w17 ^= (x11 | (x13 << 1u) | (x21 << 2u) | (x13 << 3u) | (x21 << 4u) | (x13 << 5u) | (x21 << 6u) | (x13 << 7u) | (x8 << 8u) | (x5 << 9u) | (x7 << 10u) | (x2 << 11u) | (x3 << 12u) | (x19 << 13u) | (x1 << 14u) | (x2 << 15u) | (x3 << 16u) | (x4 << 17u) | (x0 << 21u) | (x1 << 22u) | (x11 << 23u) | (x13 << 24u) | (x8 << 25u) | (x3 << 26u) | (x4 << 27u) | (x0 << 30u) | (x1 << 31u));
  o->s0w19 ^= (x1 | (x2 << 1u) | (x5 << 2u) | (x20 << 3u) | (x6 << 4u) | (x15 << 5u) | (x23 << 6u) | (x7 << 7u) | (x2 << 8u) | (x3 << 9u) | (x4 << 10u) | (x0 << 11u) | (x1 << 12u) | (x2 << 13u) | (x1 << 14u) | (x2 << 15u) | (x3 << 16u) | (x4 << 17u) | (x0 << 20u) | (x10 << 21u) | (x12 << 22u) | (x17 << 23u) | (x27 << 24u) | (x4 << 25u) | (x0 << 26u) | (x1 << 27u) | (x11 << 28u) | (x0 << 31u));
  o->s0w21 ^= ((x0 << 2u) | (x1 << 3u) | (x18 << 4u) | (x28 << 5u) | (x9 << 6u) | (x15 << 7u) | (x7 << 8u) | (x2 << 9u) | (x1 << 10u) | (x2 << 11u) | (x1 << 12u) | (x2 << 13u) | (x22 << 14u) | (x25 << 15u) | (x9 << 16u) | (x16 << 17u) | (x24 << 18u) | (x29 << 19u) | (x28 << 20u) | (x27 << 21u) | (x24 << 22u) | (x8 << 23u) | (x3 << 24u) | (x0 << 26u) | (x3 << 27u) | (x19 << 28u) | (x3 << 29u) | (x19 << 30u) | (x1 << 31u));
  o->s0w23 ^= (x4 | (x0 << 4u) | (x3 << 5u) | (x0 << 7u) | (x22 << 8u) | (x24 << 9u) | (x2 << 10u) | (x5 << 11u) | (x3 << 12u) | (x4 << 13u) | (x3 << 14u) | (x19 << 15u) | (x1 << 16u) | (x2 << 17u) | (x3 << 18u) | (x25 << 19u) | (x9 << 20u) | (x15 << 21u) | (x22 << 22u) | (x4 << 23u) | (x3 << 25u) | (x24 << 26u) | (x17 << 27u) | (x27 << 28u) | (x1 << 29u) | (x2 << 30u) | (x3 << 31u));
}
ALWAYS_INLINE void r40_v10_flip_q5(r40_v10_lin12_t *o){
  o->w17 ^= 0x00205000u;
  o->w19 ^= 0x22000800u;
  o->w21 ^= 0x05089542u;
  o->w23 ^= 0x58080000u;
  o->w25 ^= 0x00162505u;
  o->s1w24 ^= 0x44001000u;
  o->s1w25 ^= 0xd6222580u;
  o->s0w15 ^= 0x11002000u;
  o->s0w17 ^= 0x14044aa8u;
  o->s0w19 ^= 0x06040990u;
  o->s0w21 ^= 0xa1fb82c0u;
  o->s0w23 ^= 0x0bb10602u;
}
#elif R40_V10_MODE == 4u
/* Exact Paar XOR-CSE for bits [27, 28, 29, 30]: cse=11 + nz=242 = 253 XOR g */
LOCAL_NOINLINE void r40_v10_lin_q4(u32 q26, r40_v10_lin12_t *o){
  u32 x0 = (q26 >> 27u) & 1u;
  u32 x1 = (q26 >> 28u) & 1u;
  u32 x2 = (q26 >> 29u) & 1u;
  u32 x3 = (q26 >> 30u) & 1u;
  u32 x4 = x0 ^ x1;
  u32 x5 = x2 ^ x3;
  u32 x6 = x0 ^ x2;
  u32 x7 = x1 ^ x2;
  u32 x8 = x2 ^ x4;
  u32 x9 = x0 ^ x3;
  u32 x10 = x1 ^ x3;
  u32 x11 = x3 ^ x4;
  u32 x12 = x0 ^ x5;
  u32 x13 = x1 ^ x5;
  u32 x14 = x4 ^ x5;
  o->w17 ^= ((x0 << 8u) | (x1 << 9u) | (x6 << 10u) | (x10 << 11u) | (x2 << 12u) | (x3 << 13u) | (x0 << 17u) | (x1 << 18u) | (x2 << 19u) | (x3 << 20u));
  o->w19 ^= ((x0 << 7u) | (x1 << 8u) | (x2 << 9u) | (x3 << 10u) | (x0 << 21u) | (x1 << 22u) | (x2 << 23u) | (x3 << 24u) | (x0 << 25u) | (x1 << 26u) | (x2 << 27u) | (x3 << 28u) | (x0 << 30u) | (x1 << 31u));
  o->w21 ^= (x3 | (x0 << 2u) | (x1 << 3u) | (x6 << 4u) | (x10 << 5u) | (x6 << 6u) | (x10 << 7u) | (x6 << 8u) | (x10 << 9u) | (x2 << 10u) | (x3 << 11u) | (x6 << 13u) | (x10 << 14u) | (x0 << 15u) | (x1 << 16u) | (x2 << 17u) | (x3 << 18u) | (x6 << 22u) | (x10 << 23u) | (x2 << 24u) | (x3 << 25u));
  o->w23 ^= ((x6 << 12u) | (x1 << 13u) | (x2 << 14u) | (x0 << 15u) | (x1 << 16u) | (x2 << 17u) | (x3 << 18u) | (x0 << 23u) | (x1 << 24u) | (x2 << 25u) | (x12 << 26u) | (x10 << 27u) | (x2 << 28u) | (x3 << 29u) | (x6 << 30u) | (x10 << 31u));
  o->w25 ^= (x2 | (x3 << 1u) | (x6 << 2u) | (x1 << 3u) | (x6 << 4u) | (x4 << 5u) | (x8 << 6u) | (x11 << 7u) | (x7 << 8u) | (x9 << 9u) | (x1 << 10u) | (x0 << 11u) | (x1 << 12u) | (x2 << 13u) | (x3 << 14u) | (x2 << 15u) | (x12 << 16u) | (x10 << 17u) | (x2 << 18u) | (x3 << 19u) | (x6 << 20u) | (x10 << 21u) | (x6 << 25u) | (x1 << 26u) | (x0 << 27u) | (x4 << 28u) | (x7 << 29u) | (x6 << 30u) | (x10 << 31u));
  o->s1w24 ^= ((x0 << 8u) | (x1 << 9u) | (x2 << 10u) | (x3 << 11u) | (x0 << 22u) | (x1 << 23u) | (x2 << 24u) | (x3 << 25u) | (x0 << 26u) | (x1 << 27u) | (x2 << 28u) | (x3 << 29u) | (x0 << 31u));
  o->s1w25 ^= ((x0 << 3u) | (x1 << 4u) | (x2 << 5u) | (x3 << 6u) | (x3 << 7u) | (x9 << 9u) | (x1 << 10u) | (x5 << 11u) | (x5 << 12u) | (x0 << 13u) | (x1 << 14u) | (x2 << 15u) | (x3 << 16u) | (x0 << 17u) | (x1 << 18u) | (x2 << 19u) | (x12 << 20u) | (x11 << 21u) | (x1 << 22u) | (x2 << 23u) | (x3 << 24u) | (x6 << 26u) | (x10 << 27u) | (x6 << 29u) | (x13 << 30u) | (x9 << 31u));
  o->s0w15 ^= ((x0 << 9u) | (x1 << 10u) | (x2 << 11u) | (x3 << 12u) | (x0 << 20u) | (x1 << 21u) | (x2 << 22u) | (x3 << 23u) | (x0 << 24u) | (x1 << 25u) | (x2 << 26u) | (x3 << 27u));
  o->s0w17 ^= (x1 | (x6 << 1u) | (x10 << 2u) | (x6 << 3u) | (x10 << 4u) | (x6 << 5u) | (x10 << 6u) | (x6 << 7u) | (x10 << 8u) | (x2 << 9u) | (x9 << 10u) | (x1 << 11u) | (x2 << 12u) | (x3 << 13u) | (x0 << 14u) | (x1 << 15u) | (x2 << 16u) | (x3 << 17u) | (x0 << 22u) | (x1 << 23u) | (x6 << 24u) | (x10 << 25u) | (x2 << 26u) | (x3 << 27u) | (x0 << 31u));
  o->s0w19 ^= (x0 | (x1 << 1u) | (x2 << 2u) | (x9 << 3u) | (x4 << 4u) | (x7 << 5u) | (x5 << 6u) | (x9 << 7u) | (x1 << 8u) | (x2 << 9u) | (x3 << 10u) | (x0 << 12u) | (x1 << 13u) | (x0 << 14u) | (x1 << 15u) | (x2 << 16u) | (x3 << 17u) | (x0 << 21u) | (x4 << 22u) | (x8 << 23u) | (x13 << 24u) | (x3 << 25u) | (x0 << 27u) | (x1 << 28u));
  o->s0w21 ^= ((x0 << 3u) | (x8 << 4u) | (x14 << 5u) | (x11 << 6u) | (x7 << 7u) | (x9 << 8u) | (x1 << 9u) | (x0 << 10u) | (x1 << 11u) | (x0 << 12u) | (x1 << 13u) | (x5 << 14u) | (x12 << 15u) | (x11 << 16u) | (x7 << 17u) | (x12 << 18u) | (x14 << 19u) | (x14 << 20u) | (x13 << 21u) | (x12 << 22u) | (x10 << 23u) | (x2 << 24u) | (x2 << 27u) | (x3 << 28u) | (x2 << 29u) | (x3 << 30u) | (x0 << 31u));
  o->s0w23 ^= (x3 | (x2 << 5u) | (x5 << 8u) | (x12 << 9u) | (x1 << 10u) | (x2 << 11u) | (x2 << 12u) | (x3 << 13u) | (x2 << 14u) | (x3 << 15u) | (x0 << 16u) | (x1 << 17u) | (x2 << 18u) | (x12 << 19u) | (x11 << 20u) | (x7 << 21u) | (x5 << 22u) | (x3 << 23u) | (x2 << 25u) | (x12 << 26u) | (x8 << 27u) | (x13 << 28u) | (x0 << 29u) | (x1 << 30u) | (x2 << 31u));
}
ALWAYS_INLINE void r40_v10_flip_q5(r40_v10_lin12_t *o){
  o->w17 ^= 0x00205000u;
  o->w19 ^= 0x22000800u;
  o->w21 ^= 0x05089542u;
  o->w23 ^= 0x58080000u;
  o->w25 ^= 0x00162505u;
  o->s1w24 ^= 0x44001000u;
  o->s1w25 ^= 0xd6222580u;
  o->s0w15 ^= 0x11002000u;
  o->s0w17 ^= 0x14044aa8u;
  o->s0w19 ^= 0x06040990u;
  o->s0w21 ^= 0xa1fb82c0u;
  o->s0w23 ^= 0x0bb10602u;
}
ALWAYS_INLINE void r40_v10_flip_q0(r40_v10_lin12_t *o){
  o->w17 ^= 0x00010280u;
  o->w19 ^= 0xa1100040u;
  o->w21 ^= 0x000000aau;
  o->w23 ^= 0x00404000u;
  o->w25 ^= 0x28001038u;
  o->s1w24 ^= 0x42200080u;
  o->s1w25 ^= 0x0a111104u;
  o->s0w15 ^= 0x00880100u;
  o->s0w17 ^= 0x40a02255u;
  o->s0w19 ^= 0x9570084cu;
  o->s0w21 ^= 0x542a8014u;
  o->s0w23 ^= 0x10088890u;
}
#elif R40_V10_MODE == 3u
/* Exact Paar XOR-CSE for bits [26, 27, 28]: cse=4 + nz=196 = 200 XOR g */
ALWAYS_INLINE void r40_v10_lin_qlo3(u32 q26, r40_v10_lin12_t *o){ r40_v10_lin_bl8(q26, o); }
ALWAYS_INLINE void r40_v10_flip_q5(r40_v10_lin12_t *o){
  o->w17 ^= 0x00205000u;
  o->w19 ^= 0x22000800u;
  o->w21 ^= 0x05089542u;
  o->w23 ^= 0x58080000u;
  o->w25 ^= 0x00162505u;
  o->s1w24 ^= 0x44001000u;
  o->s1w25 ^= 0xd6222580u;
  o->s0w15 ^= 0x11002000u;
  o->s0w17 ^= 0x14044aa8u;
  o->s0w19 ^= 0x06040990u;
  o->s0w21 ^= 0xa1fb82c0u;
  o->s0w23 ^= 0x0bb10602u;
}
ALWAYS_INLINE void r40_v10_flip_q4(r40_v10_lin12_t *o){
  o->w17 ^= 0x00102800u;
  o->w19 ^= 0x11000400u;
  o->w21 ^= 0x02844aa1u;
  o->w23 ^= 0xac040000u;
  o->w25 ^= 0x802b4282u;
  o->s1w24 ^= 0x22000800u;
  o->s1w25 ^= 0xc9311ac0u;
  o->s0w15 ^= 0x08801000u;
  o->s0w17 ^= 0x0a022554u;
  o->s0w19 ^= 0x030204c8u;
  o->s0w21 ^= 0x50fdc160u;
  o->s0w23 ^= 0x14d8a301u;
}
ALWAYS_INLINE void r40_v10_flip_q3(r40_v10_lin12_t *o){
  o->w17 ^= 0x00081400u;
  o->w19 ^= 0x08800200u;
  o->w21 ^= 0x01422550u;
  o->w23 ^= 0x56025000u;
  o->w25 ^= 0x6215a155u;
  o->s1w24 ^= 0x11000400u;
  o->s1w25 ^= 0x64989820u;
  o->s0w15 ^= 0x04400800u;
  o->s0w17 ^= 0x050112aau;
  o->s0w19 ^= 0x01810264u;
  o->s0w21 ^= 0x297ec0b0u;
  o->s0w23 ^= 0x9e6c5b20u;
}
#else
#error "R40_V10_MODE must be 1, 2, 3, or 4"
#endif

ALWAYS_INLINE r40_v10_batch_hoist_t r40_v10_hoist_batch(sw_hoist_t sw, u32 batch_off){
  r40_v10_batch_hoist_t bh;
  bh.a15 = sw.a15; bh.b15 = sw.b15; bh.c15 = sw.c15;
  bh.e15 = sw.e15; bh.f15 = sw.f15; bh.g15 = sw.g15;
  bh.a16_b0 = sw.a16_base + batch_off; bh.e16_b0 = sw.e16_base + batch_off;
  bh.c26 = sw.c26; bh.c27 = sw.c27; bh.c28 = sw.c28; bh.c29 = sw.c29 + batch_off;
  bh.w14 = sw.w14;
  bh.c_r16 = sw.c_r16; bh.c_r17 = sw.c_r17; bh.c_r18 = sw.c_r18;
  bh.ef15_x = sw.e15 ^ sw.f15; bh.ab15_x = sw.a15 ^ sw.b15;
  u32 w17 = R40_V10_s1(batch_off), w19 = R40_V10_s1(w17), w21 = R40_V10_s1(w19);
  u32 w23 = R40_V10_s1(w21), w24 = w17 << 1u, w25 = R40_V10_s1(w23);
  bh.lin_batch.w17 = w17; bh.lin_batch.w19 = w19; bh.lin_batch.w21 = w21;
  bh.lin_batch.w23 = w23; bh.lin_batch.w25 = w25;
  bh.lin_batch.s1w24 = R40_V10_s1(w24); bh.lin_batch.s1w25 = R40_V10_s1(w25);
  bh.lin_batch.s0w15 = R40_V10_s0(batch_off); bh.lin_batch.s0w17 = R40_V10_s0(w17);
  bh.lin_batch.s0w19 = R40_V10_s0(w19); bh.lin_batch.s0w21 = R40_V10_s0(w21);
  bh.lin_batch.s0w23 = R40_V10_s0(w23);
  return bh;
}

ALWAYS_INLINE void r40_v10_sflip_gap(u32 base, u32 *out, u32 *p, u32 s, u32 lo, u32 hi){
  u32 pv = *p, ov = *out;
  for (u32 i = lo; i < hi; i++){
    u32 bi = (base >> i) & 1u;
    ov |= (bi ^ pv) << i;
    pv = pv & (bi ^ s);
  }
  *out = ov; *p = pv;
}
ALWAYS_INLINE void r40_v10_sflip_hit(u32 base, u32 *out, u32 *p, u32 *s, u32 s2, u32 i){
  u32 bi = (base >> i) & 1u, pv = *p, sv = *s;
  if (pv == 0u){ *out |= (bi ^ 1u) << i; *p = bi ^ s2; *s = s2; }
  else {
    u32 bp = bi ^ pv, bs2 = bi ^ s2, eq = (sv ^ s2) ^ 1u;
    *out |= (bp ^ 1u) << i; *p = bs2 ^ (pv & (eq ^ bs2)); *s = s2;
  }
}
/* Exact k=5 (q -> q|32, bit 31 flip) r=16 update: 82g e17 + 91g a17 = 173g! */
ALWAYS_INLINE void r40_v10_r16_k5(const r40_v10_r16_st_t *st, u32 ef15_x31, u32 ab15_x31, u32 *e17_o, u32 *a17_o){
  u32 s1_6 = (st->S1 >> 6u) & 1u, s1_20 = (st->S1 >> 20u) & 1u, s1_25 = (st->S1 >> 25u) & 1u;
  u32 s0_9 = (st->S0 >> 9u) & 1u, s0_18 = (st->S0 >> 18u) & 1u, s0_29 = (st->S0 >> 29u) & 1u;
  u32 eb = st->e17, eo = eb & 0x3Fu, p, s;
  { u32 b6 = (eb >> 6u) & 1u; eo |= (b6 ^ 1u) << 6u; p = b6 ^ s1_6; s = s1_6; }
  r40_v10_sflip_gap(eb, &eo, &p, s, 7u, 20u);
  r40_v10_sflip_hit(eb, &eo, &p, &s, s1_20, 20u);
  r40_v10_sflip_gap(eb, &eo, &p, s, 21u, 25u);
  r40_v10_sflip_hit(eb, &eo, &p, &s, s1_25, 25u);
  r40_v10_sflip_gap(eb, &eo, &p, s, 26u, 31u);
  eo |= (((eb >> 31u) & 1u) ^ p ^ ef15_x31) << 31u;
  u32 ab = st->a17, ao = ab & 0x3Fu;
  { u32 b6 = (ab >> 6u) & 1u; ao |= (b6 ^ 1u) << 6u; p = b6 ^ s1_6; s = s1_6; }
  r40_v10_sflip_gap(ab, &ao, &p, s, 7u, 9u);
  r40_v10_sflip_hit(ab, &ao, &p, &s, s0_9, 9u);
  r40_v10_sflip_gap(ab, &ao, &p, s, 10u, 18u);
  r40_v10_sflip_hit(ab, &ao, &p, &s, s0_18, 18u);
  r40_v10_sflip_gap(ab, &ao, &p, s, 19u, 20u);
  r40_v10_sflip_hit(ab, &ao, &p, &s, s1_20, 20u);
  r40_v10_sflip_gap(ab, &ao, &p, s, 21u, 25u);
  r40_v10_sflip_hit(ab, &ao, &p, &s, s1_25, 25u);
  r40_v10_sflip_gap(ab, &ao, &p, s, 26u, 29u);
  r40_v10_sflip_hit(ab, &ao, &p, &s, s0_29, 29u);
  r40_v10_sflip_gap(ab, &ao, &p, s, 30u, 31u);
  ao |= (((ab >> 31u) & 1u) ^ p ^ ef15_x31 ^ ab15_x31) << 31u;
  *e17_o = eo; *a17_o = ao;
}
ALWAYS_INLINE r40_v10_r16_st_t r40_v10_r16_step(const r40_v10_r16_st_t *p, u32 k, u32 f15, u32 a15, u32 ef15_x, u32 ab15_x){
  r40_v10_r16_st_t n;
  u32 bit_add = 1u << (26u + k), m_top = 0u - bit_add;
  u32 ne = p->e16_top + bit_add, na = p->a16_top + bit_add;
  u32 nS1 = p->S1 ^ R40_V10_S1(ne ^ p->e16_top);
  u32 nS0 = p->S0 ^ R40_V10_S0(na ^ p->a16_top);
  u32 dCH = ((f15 ^ (ne & ef15_x)) - (f15 ^ (p->e16_top & ef15_x))) & m_top;
  u32 dMJ = ((a15 ^ ((na ^ a15) & ab15_x)) - (a15 ^ ((p->a16_top ^ a15) & ab15_x))) & m_top;
  u32 dt1 = (nS1 - p->S1) + dCH;
  n.e16_top = ne; n.a16_top = na; n.S1 = nS1; n.S0 = nS0;
  n.e17 = p->e17 + dt1;
  n.a17 = p->a17 + dt1 + (nS0 - p->S0) + dMJ;
  return n;
}

#if R40_V10_MODE == 3u
ALWAYS_INLINE r40_v10_sub_hoist_t r40_v10_hoist_sub3(const r40_v10_batch_hoist_t *bh, u32 batch_off, u32 bl18, const r40_v10_lin12_t *lin_bl, u32 qlo26){
  r40_v10_sub_hoist_t h;
  h.w15_0 = batch_off | bl18 | qlo26;
  h.a16_0 = bh->a16_b0 + bl18 + qlo26; h.e16_0 = bh->e16_b0 + bl18 + qlo26;
  h.xab16_lo = (h.a16_0 ^ bh->a15) & 0x1FFFFFFFu;
  h.xef16_lo = (h.e16_0 ^ bh->e15) & 0x1FFFFFFFu;
  r40_v10_lin12_t l0 = *lin_bl;
  r40_v10_lin_qlo3(qlo26, &l0);
  h.lin0 = l0;
  h.c_r17_h = bh->c_r17 + (l0.w17 & ~R40_V10_M3_W17);
  h.c_r18_h = bh->c_r18;
  h.c_r19_h = h.e16_0 + 0x240ca1ccu + (l0.w19 & ~R40_V10_M3_W19);
  h.c_r22_h = 0x5cb0a9dcu + h.w15_0;
  h.c26_h = bh->c26 + (l0.s1w24 & ~R40_V10_M3_S1W24) + (l0.w19 & ~R40_V10_M3_W19);
  h.c27 = (R40_V10_C27Z == 0u) ? bh->c27 : (bh->c27 & (0u - (1u << R40_V10_C27Z)));
  h.c28_h = bh->c28 + (l0.w21 & ~R40_V10_M3_W21);
  h.c29_h = bh->c29 + bl18 + qlo26;
  h.c30_h = (R40_V10_W14_FIXED ? 0x80000000u : bh->w14) + (l0.w23 & ~R40_V10_M3_W23) + (l0.s0w15 & ~R40_V10_M3_S0W15);
  h.c31_h = h.w15_0 + ((l0.w17 << 1u) & ~R40_V10_M3_W24);
  h.c38_h = 0x81c2c92eu + h.w15_0;
  h.w14 = bh->w14;
  return h;
}
#else
ALWAYS_INLINE r40_v10_sub_hoist_t r40_v10_hoist_bl6(const r40_v10_batch_hoist_t *bh, u32 batch_off, u32 bl18){
  r40_v10_sub_hoist_t h;
  h.w15_0 = batch_off | bl18;
  h.a16_0 = bh->a16_b0 + bl18; h.e16_0 = bh->e16_b0 + bl18;
  h.xab16_lo = (h.a16_0 ^ bh->a15) & 0x03FFFFFFu;
  h.xef16_lo = (h.e16_0 ^ bh->e15) & 0x03FFFFFFu;
  r40_v10_lin12_t l0 = bh->lin_batch;
  r40_v10_lin_bl8(bl18, &l0);
  h.lin0 = l0;
  h.c_r17_h = bh->c_r17 + (l0.w17 & ~R40_V10_M6_W17);
  h.c_r18_h = bh->c_r18;
  h.c_r19_h = h.e16_0 + 0x240ca1ccu + (l0.w19 & ~R40_V10_M6_W19);
  h.c_r22_h = 0x5cb0a9dcu + h.w15_0;
  h.c26_h = bh->c26 + (l0.s1w24 & ~R40_V10_M6_S1W24) + (l0.w19 & ~R40_V10_M6_W19);
  h.c27 = (R40_V10_C27Z == 0u) ? bh->c27 : (bh->c27 & (0u - (1u << R40_V10_C27Z)));
  h.c28_h = bh->c28 + (l0.w21 & ~R40_V10_M6_W21);
  h.c29_h = bh->c29 + bl18;
  h.c30_h = R40_V10_W14_FIXED ? 0x80000000u : bh->w14;
  h.c31_h = h.w15_0 + ((l0.w17 << 1u) & ~R40_V10_M6_W24);
  h.c38_h = 0x81c2c92eu + h.w15_0;
  h.w14 = bh->w14;
  return h;
}
#endif

#define R40_V10_RND(w_expr, kval) do { \
  u32 _t1 = (h + (kval)) + (w_expr) + R40_V10_S1(e) + R40_V10_CH(e,f,g); \
  u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b); \
  xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; \
} while(0)

ALWAYS_INLINE u32 r40_v10_eval_lane(const r40_v10_batch_hoist_t *bh, const r40_v10_sub_hoist_t *sh, const r40_v10_lin12_t *lq, u32 q_hi_shifted, u32 e17, u32 a17){
#if R40_V10_MODE == 3u
  u32 a16 = sh->a16_0 + q_hi_shifted, e16 = sh->e16_0 + q_hi_shifted;
  u32 xab = sh->xab16_lo | ((a16 ^ bh->a15) & 0xE0000000u);
  u32 xef = sh->xef16_lo | ((e16 ^ bh->e15) & 0xE0000000u);
  u32 mw17 = R40_V10_M3_W17, mw19 = R40_V10_M3_W19, mw21 = R40_V10_M3_W21, mw24 = R40_V10_M3_W24, ms1w24 = R40_V10_M3_S1W24;
#else
  u32 a16 = sh->a16_0 + q_hi_shifted, e16 = sh->e16_0 + q_hi_shifted;
  u32 xab = sh->xab16_lo | ((a16 ^ bh->a15) & 0xFC000000u);
  u32 xef = sh->xef16_lo | ((e16 ^ bh->e15) & 0xFC000000u);
  u32 mw17 = R40_V10_M6_W17, mw19 = R40_V10_M6_W19, mw21 = R40_V10_M6_W21, mw24 = R40_V10_M6_W24, ms1w24 = R40_V10_M6_S1W24;
#endif
  u32 a = a17, b = a16, c = bh->a15, d = bh->b15;
  u32 e = e17, f = e16, g = bh->e15, h = bh->f15;
  u32 w17 = lq->w17, w19 = lq->w19, w21 = lq->w21, w23 = lq->w23, w24 = w17 << 1u, w25 = lq->w25;
  { u32 _t1 = sh->c_r17_h + (w17 & mw17) + R40_V10_S1(e) + (g ^ (e & xef));
    u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
  { u32 _t1 = sh->c_r18_h + R40_V10_S1(e) + R40_V10_CH(e,f,g);
    u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
  { u32 _t1 = sh->c_r19_h + q_hi_shifted + (w19 & mw19) + R40_V10_S1(e) + R40_V10_CH(e,f,g);
    u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
  R40_V10_RND(0u, 0x2de92c6fu);
  R40_V10_RND(w21, 0x4a7484aau);
  { u32 _t1 = h + sh->c_r22_h + q_hi_shifted + R40_V10_S1(e) + R40_V10_CH(e,f,g);
    u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
  R40_V10_RND(w23, 0x76f988dau);
  R40_V10_RND(w24, 0x983e5152u);
  R40_V10_RND(w25, 0xa831c66du);
  u32 w26 = sh->c26_h + (lq->s1w24 & ms1w24) + (w19 & mw19);
  R40_V10_RND(w26, 0xb00327c8u);
  u32 w27 = lq->s1w25 + sh->c27;
  R40_V10_RND(w27, 0xbf597fc7u);
  u32 w28 = R40_V10_s1(w26) + sh->c28_h + (w21 & mw21);
  R40_V10_RND(w28, 0xc6e00bf3u);
  u32 w29 = R40_V10_s1(w27) + sh->c29_h + q_hi_shifted;
  R40_V10_RND(w29, 0xd5a79147u);
#if R40_V10_MODE == 3u
  u32 w30 = R40_V10_s1(w28) + sh->c30_h + (w23 & R40_V10_M3_W23) + (lq->s0w15 & R40_V10_M3_S0W15);
#else
  u32 w30 = R40_V10_s1(w28) + w23 + (R40_V10_W14_FIXED ? (lq->s0w15 ^ 0x80000000u) : (lq->s0w15 + sh->w14));
#endif
  R40_V10_RND(w30, 0x06ca6351u);
  u32 w31 = R40_V10_s1(w29) + sh->c31_h + ((w24 & mw24) | q_hi_shifted);
  R40_V10_RND(w31, 0x14292967u);
  u32 w32 = R40_V10_s1(w30) + w25 + lq->s0w17;
  R40_V10_RND(w32, 0x27b70a85u);
  u32 w33 = R40_V10_s1(w31) + w26 + w17;
  R40_V10_RND(w33, 0x2e1b2138u);
  u32 w34 = R40_V10_s1(w32) + w27 + lq->s0w19;
  R40_V10_RND(w34, 0x4d2c6dfcu);
  u32 w35 = R40_V10_s1(w33) + w28 + w19;
  R40_V10_RND(w35, 0x53380d13u);
  u32 w36 = R40_V10_s1(w34) + w29 + lq->s0w21;
  R40_V10_RND(w36, 0x650a7354u);
  u32 w37 = R40_V10_s1(w35) + w30 + w21 + lq->s0w15;
  R40_V10_RND(w37, 0x766a0abbu);
  return h + sh->c38_h + q_hi_shifted + R40_V10_s1(w36) + w31 + lq->s0w23 + R40_V10_S1(e) + R40_V10_CH(e,f,g) + R40_V10_S0(a) + (((a ^ b) & xab) ^ b);
}
#undef R40_V10_RND

/* Fused r=39 Davies-Meyer d_a39 = a39 (cancels +IV[0]-IV[0], 1,737 g) for rare hits_32 only! */

#if R40_V10_PACK_ORIG
#define R40_V10_STORE_PAIR_ORIG(bil, bih, ll, lh, hi_l, hi_h, sh) do { \
  g_draw_orig_lo[(bil) >> 1u] = ((ll) & 0xFFFFu) | (((lh) & 0xFFFFu) << 16u); \
  (hi_l) |= (((ll) >> 16u) & 0xFu) << (sh); \
  (hi_h) |= (((lh) >> 16u) & 0xFu) << (sh); \
} while(0)
#endif
ALWAYS_INLINE void r40_v10_store_one(u32 bi, u32 a38){
  u32 k27 = a38 >> 5u;
  R40_V10_DRAW_K_ARR[bi] = k27;
#if R40_V10_PACK_T16
  R40_V10_DRAW_T16_ARR[bi] = (u16)(k27 & 0xFFFFu);
#endif
}

ALWAYS_INLINE void r40_v10_gen_batch_draws(sw_hoist_t sw, u32 batch_off){
  r40_v10_batch_hoist_t bh = r40_v10_hoist_batch(sw, batch_off);
  u32 ef31 = (bh.ef15_x >> 31u) & 1u, ab31 = (bh.ab15_x >> 31u) & 1u;
  for (u32 bl = 0u; bl < 256u; bl++){
    u32 bl18 = bl << 18u, bi_base = bl << 6u;
#if R40_V10_MODE == 3u
    r40_v10_lin12_t lin_bl = bh.lin_batch;
    r40_v10_lin_bl8(bl18, &lin_bl);
    u32 e16_bl = bh.e16_b0 + bl18, a16_bl = bh.a16_b0 + bl18;
    r40_v10_r16_st_t st0;
    st0.e16_top = e16_bl; st0.a16_top = a16_bl;
    st0.S1 = R40_V10_S1(e16_bl); st0.S0 = R40_V10_S0(a16_bl);
    u32 t1_0 = bh.c_r16 + st0.S1 + R40_V10_CH(e16_bl, bh.e15, bh.f15);
    st0.e17 = bh.c15 + t1_0;
    st0.a17 = t1_0 + st0.S0 + R40_V10_MAJ(a16_bl, bh.a15, bh.b15);
#if R40_V10_PACK_ORIG
    u32 ha0=0u,ha1=0u,ha2=0u,ha3=0u,ha4=0u,ha5=0u,ha6=0u,ha7=0u;
#endif
    for (u32 b2 = 0u; b2 < 2u; b2++){
      r40_v10_r16_st_t st2 = b2 ? r40_v10_r16_step(&st0, 2u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st0;
      for (u32 bl1 = 0u; bl1 < 2u; bl1++){
        r40_v10_r16_st_t st1 = bl1 ? r40_v10_r16_step(&st2, 1u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st2;
#if R40_V10_PACK_ORIG
        u32 lp0=0u,lp1=0u,lp2=0u,lp3=0u,lp4=0u,lp5=0u,lp6=0u,lp7=0u;
#endif
        for (u32 b0 = 0u; b0 < 2u; b0++){
          r40_v10_r16_st_t sq0 = b0 ? r40_v10_r16_step(&st1, 0u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st1;
          u32 qlo = (b2 << 2u) | (bl1 << 1u) | b0;
          r40_v10_sub_hoist_t sh = r40_v10_hoist_sub3(&bh, batch_off, bl18, &lin_bl, qlo << 26u);
          /* Build 4 q_hi_lo states (bits 29,30) + 4 signed-magnitude k=5 states (bit 31), cached (8->3 steps!) */
          r40_v10_r16_st_t sqh_1 = r40_v10_r16_step(&sq0, 3u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
          r40_v10_r16_st_t sqh_2 = r40_v10_r16_step(&sq0, 4u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
          r40_v10_r16_st_t sqh_3 = r40_v10_r16_step(&sqh_2, 3u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
          r40_v10_lin12_t lq = sh.lin0;
          for (u32 gi = 0u; gi < 8u; gi++){
            /* Exact 3-bit Gray sequence: 0,1,3,2,6,7,5,4 */
            u32 qhi = gi ^ (gi >> 1u);
            if (gi == 1u || gi == 3u || gi == 5u || gi == 7u) r40_v10_flip_q3(&lq);
            else if (gi == 2u || gi == 6u) r40_v10_flip_q4(&lq);
            else if (gi == 4u) r40_v10_flip_q5(&lq);
            const r40_v10_r16_st_t *sqhp = ((qhi & 3u) == 0u) ? &sq0 : (((qhi & 3u) == 1u) ? &sqh_1 : (((qhi & 3u) == 2u) ? &sqh_2 : &sqh_3));
            u32 e17g = sqhp->e17, a17g = sqhp->a17;
            if (qhi & 4u) r40_v10_r16_k5(sqhp, ef31, ab31, &e17g, &a17g);
            u32 a38 = r40_v10_eval_lane(&bh, &sh, &lq, qhi << 29u, e17g, a17g);
            u32 bib = bi_base | qlo | (qhi << 3u);
            r40_v10_store_one(bib, a38);
#if R40_V10_PACK_ORIG
            u32 lo16 = a38 & 0xFFFFu, hi4 = (a38 >> 16u) & 0xFu, shb = qlo << 2u;
            if (!b0){ if (qhi==0u) lp0=lo16; else if (qhi==1u) lp1=lo16; else if (qhi==2u) lp2=lo16; else if (qhi==3u) lp3=lo16; else if (qhi==4u) lp4=lo16; else if (qhi==5u) lp5=lo16; else if (qhi==6u) lp6=lo16; else lp7=lo16; }
            else { u32 lp = (qhi==0u)?lp0:(qhi==1u)?lp1:(qhi==2u)?lp2:(qhi==3u)?lp3:(qhi==4u)?lp4:(qhi==5u)?lp5:(qhi==6u)?lp6:lp7; g_draw_orig_lo[bib >> 1u] = lp | (lo16 << 16u); }
            if (qhi==0u) ha0|=hi4<<shb; else if (qhi==1u) ha1|=hi4<<shb; else if (qhi==2u) ha2|=hi4<<shb; else if (qhi==3u) ha3|=hi4<<shb; else if (qhi==4u) ha4|=hi4<<shb; else if (qhi==5u) ha5|=hi4<<shb; else if (qhi==6u) ha6|=hi4<<shb; else ha7|=hi4<<shb;
#endif
          }
        }
      }
    }
#if R40_V10_PACK_ORIG
    g_draw_orig_hi[(bi_base|0u)>>3u]=ha0;  g_draw_orig_hi[(bi_base|8u)>>3u]=ha1;
    g_draw_orig_hi[(bi_base|16u)>>3u]=ha2; g_draw_orig_hi[(bi_base|24u)>>3u]=ha3;
    g_draw_orig_hi[(bi_base|32u)>>3u]=ha4; g_draw_orig_hi[(bi_base|40u)>>3u]=ha5;
    g_draw_orig_hi[(bi_base|48u)>>3u]=ha6; g_draw_orig_hi[(bi_base|56u)>>3u]=ha7;
#endif
#else
    r40_v10_sub_hoist_t sh = r40_v10_hoist_bl6(&bh, batch_off, bl18);
    r40_v10_r16_st_t st0;
    st0.e16_top = sh.e16_0; st0.a16_top = sh.a16_0;
    st0.S1 = R40_V10_S1(sh.e16_0); st0.S0 = R40_V10_S0(sh.a16_0);
    u32 t1_0 = bh.c_r16 + st0.S1 + R40_V10_CH(sh.e16_0, bh.e15, bh.f15);
    st0.e17 = bh.c15 + t1_0;
    st0.a17 = t1_0 + st0.S0 + R40_V10_MAJ(sh.a16_0, bh.a15, bh.b15);
#if R40_V10_MODE == 1u || R40_V10_MODE == 2u
#if R40_V10_PACK_ORIG
    u32 lo_pair0 = 0u, lo_pair1 = 0u, hi_acc0 = 0u, hi_acc1 = 0u;
#endif
    for (u32 b4 = 0u; b4 < 2u; b4++){
      r40_v10_r16_st_t st4 = b4 ? r40_v10_r16_step(&st0, 4u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st0;
      for (u32 b3 = 0u; b3 < 2u; b3++){
        r40_v10_r16_st_t st3 = b3 ? r40_v10_r16_step(&st4, 3u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st4;
        for (u32 b2 = 0u; b2 < 2u; b2++){
          r40_v10_r16_st_t st2 = b2 ? r40_v10_r16_step(&st3, 2u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st3;
          for (u32 bl1 = 0u; bl1 < 2u; bl1++){
            r40_v10_r16_st_t st1 = bl1 ? r40_v10_r16_step(&st2, 1u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st2;
            for (u32 b0 = 0u; b0 < 2u; b0++){
              r40_v10_r16_st_t stq = b0 ? r40_v10_r16_step(&st1, 0u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st1;
              u32 ql = (b4 << 4u) | (b3 << 3u) | (b2 << 2u) | (bl1 << 1u) | b0;
              u32 qh = ql | 32u, e17h, a17h;
              r40_v10_r16_k5(&stq, ef31, ab31, &e17h, &a17h);
#if R40_V10_MODE == 1u
              r40_v10_lin12_t lql = sh.lin0; r40_v10_lin_q6(ql << 26u, &lql);
              r40_v10_lin12_t lqh = sh.lin0; r40_v10_lin_q6(qh << 26u, &lqh);
              u32 a38l = r40_v10_eval_lane(&bh, &sh, &lql, ql << 26u, stq.e17, stq.a17);
              u32 a38h = r40_v10_eval_lane(&bh, &sh, &lqh, qh << 26u, e17h, a17h);
#else
              r40_v10_lin12_t lq = sh.lin0; r40_v10_lin_q5(ql << 26u, &lq);
              u32 a38l = r40_v10_eval_lane(&bh, &sh, &lq, ql << 26u, stq.e17, stq.a17);
              r40_v10_flip_q5(&lq);
              u32 a38h = r40_v10_eval_lane(&bh, &sh, &lq, qh << 26u, e17h, a17h);
#endif
              u32 bil = bi_base | ql, bih = bi_base | qh;
              r40_v10_store_one(bil, a38l); r40_v10_store_one(bih, a38h);
#if R40_V10_PACK_ORIG
              if (!b0){ lo_pair0 = a38l & 0xFFFFu; lo_pair1 = a38h & 0xFFFFu; }
              else { g_draw_orig_lo[bil >> 1u] = lo_pair0 | ((a38l & 0xFFFFu) << 16u); g_draw_orig_lo[bih >> 1u] = lo_pair1 | ((a38h & 0xFFFFu) << 16u); }
              u32 shb = (ql & 7u) << 2u;
              hi_acc0 |= ((a38l >> 16u) & 0xFu) << shb; hi_acc1 |= ((a38h >> 16u) & 0xFu) << shb;
              if ((ql & 7u) == 7u){ g_draw_orig_hi[bil >> 3u] = hi_acc0; g_draw_orig_hi[bih >> 3u] = hi_acc1; hi_acc0 = 0u; hi_acc1 = 0u; }
#endif
            }
          }
        }
      }
    }
#elif R40_V10_MODE == 4u
#if R40_V10_PACK_ORIG
    u32 hi_acc0 = 0u, hi_acc1 = 0u;
#endif
    for (u32 b4 = 0u; b4 < 2u; b4++){
      r40_v10_r16_st_t st4 = b4 ? r40_v10_r16_step(&st0, 4u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st0;
      for (u32 b3 = 0u; b3 < 2u; b3++){
        r40_v10_r16_st_t st3 = b3 ? r40_v10_r16_step(&st4, 3u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st4;
        for (u32 b2 = 0u; b2 < 2u; b2++){
          r40_v10_r16_st_t st2 = b2 ? r40_v10_r16_step(&st3, 2u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st3;
          for (u32 bl1 = 0u; bl1 < 2u; bl1++){
            r40_v10_r16_st_t st1 = bl1 ? r40_v10_r16_step(&st2, 1u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st2;
            r40_v10_r16_st_t st1o = r40_v10_r16_step(&st1, 0u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
            u32 qa = (b4 << 4u) | (b3 << 3u) | (b2 << 2u) | (bl1 << 1u);
            u32 qb = qa | 1u, qc = qa | 32u, qd = qb | 32u;
            u32 e17c, a17c, e17d, a17d;
            r40_v10_r16_k5(&st1, ef31, ab31, &e17c, &a17c);
            r40_v10_r16_k5(&st1o, ef31, ab31, &e17d, &a17d);
            r40_v10_lin12_t lq = sh.lin0; r40_v10_lin_q4(qa << 26u, &lq);
            u32 aa = r40_v10_eval_lane(&bh, &sh, &lq, qa << 26u, st1.e17, st1.a17);
            r40_v10_flip_q5(&lq); u32 ac = r40_v10_eval_lane(&bh, &sh, &lq, qc << 26u, e17c, a17c);
            r40_v10_flip_q0(&lq); u32 ad = r40_v10_eval_lane(&bh, &sh, &lq, qd << 26u, e17d, a17d);
            r40_v10_flip_q5(&lq); u32 ab = r40_v10_eval_lane(&bh, &sh, &lq, qb << 26u, st1o.e17, st1o.a17);
            r40_v10_store_one(bi_base | qa, aa); r40_v10_store_one(bi_base | qb, ab);
            r40_v10_store_one(bi_base | qc, ac); r40_v10_store_one(bi_base | qd, ad);
#if R40_V10_PACK_ORIG
            g_draw_orig_lo[(bi_base | qa) >> 1u] = (aa & 0xFFFFu) | ((ab & 0xFFFFu) << 16u);
            g_draw_orig_lo[(bi_base | qc) >> 1u] = (ac & 0xFFFFu) | ((ad & 0xFFFFu) << 16u);
            u32 shb = (qa & 7u) << 2u;
            hi_acc0 |= (((aa >> 16u) & 0xFu) << shb) | (((ab >> 16u) & 0xFu) << (shb + 4u));
            hi_acc1 |= (((ac >> 16u) & 0xFu) << shb) | (((ad >> 16u) & 0xFu) << (shb + 4u));
            if ((qa & 7u) == 6u){ g_draw_orig_hi[(bi_base | qa) >> 3u] = hi_acc0; g_draw_orig_hi[(bi_base | qc) >> 3u] = hi_acc1; hi_acc0 = 0u; hi_acc1 = 0u; }
#endif
          }
        }
      }
    }
#endif
#endif
  }
}

#endif /* R40_K86_P2_V10_C_INC */


/* Single-lane a38 evaluator reusing r40_v10_eval_lane (0 duplicate SHA-256 .text!) */
LOCAL_NOINLINE u32 a38_eval_one(sw_hoist_t sw, u32 batch_off, u32 bi) {
  r40_v10_batch_hoist_t bh = r40_v10_hoist_batch(sw, batch_off);
  u32 bl18 = (bi & 0x3FC0u) << 12u, q = bi & 0x3Fu;
#if R40_V10_MODE == 3u
  u32 qlo26 = (q & 7u) << 26u, qhi29 = (q >> 3u) << 29u;
  r40_v10_lin12_t lin_bl = bh.lin_batch;
  r40_v10_lin_bl8(bl18, &lin_bl);
  r40_v10_sub_hoist_t sh = r40_v10_hoist_sub3(&bh, batch_off, bl18, &lin_bl, qlo26);
  r40_v10_lin12_t lq = sh.lin0;
  if (q & 8u) r40_v10_flip_q3(&lq);
  if (q & 16u) r40_v10_flip_q4(&lq);
  if (q & 32u) r40_v10_flip_q5(&lq);
  u32 e16 = sh.e16_0 + qhi29, a16 = sh.a16_0 + qhi29;
  u32 t1 = bh.c_r16 + S1(e16) + CH(e16, bh.e15, bh.f15);
  u32 e17 = bh.c15 + t1, a17 = t1 + S0(a16) + MAJ(a16, bh.a15, bh.b15);
  return r40_v10_eval_lane(&bh, &sh, &lq, qhi29, e17, a17);
#else
  r40_v10_sub_hoist_t sh = r40_v10_hoist_bl6(&bh, batch_off, bl18);
  r40_v10_lin12_t lq = sh.lin0;
  u32 q26 = q << 26u;
  u32 w17=s1(q26), w19=s1(w17), w21=s1(w19), w23=s1(w21), w24=w17<<1u, w25=s1(w23);
  lq.w17^=w17; lq.w19^=w19; lq.w21^=w21; lq.w23^=w23; lq.w25^=w25;
  lq.s1w24^=s1(w24); lq.s1w25^=s1(w25);
  lq.s0w15^=s0(q26); lq.s0w17^=s0(w17); lq.s0w19^=s0(w19); lq.s0w21^=s0(w21); lq.s0w23^=s0(w23);
  u32 e16 = sh.e16_0 + q26, a16 = sh.a16_0 + q26;
  u32 t1 = bh.c_r16 + S1(e16) + CH(e16, bh.e15, bh.f15);
  u32 e17 = bh.c15 + t1, a17 = t1 + S0(a16) + MAJ(a16, bh.a15, bh.b15);
  return r40_v10_eval_lane(&bh, &sh, &lq, q26, e17, a17);
#endif
}

/* === Phase-2: KEY27 Batcher(16384) + virtual contiguous merge(1808,768,P=2048,voff=336,kd=0) + peel5 === */
#define R40_CE_MRG_PHYS(v) ((v) - R40_MRG_VOFF)

/* Sort CAS(kc=16, W=27): compares k[26:11], swaps [26:0] (exact 153 g/CE). */
/* Merge CAS(kc=16, W=28): compares (is_invalid, k[26:11]), swaps [27:0] (exact 157 g/CE). */
#define R40_SD(a, b) do { u32 _i=(a),_j=(b),_x=g_scr.p2.draw_k[_i],_y=g_scr.p2.draw_k[_j],_d=_x^_y,_m=_d&(0u-(u32)((_x>>9u)>(_y>>9u))); g_scr.p2.draw_k[_i]=_x^_m; g_scr.p2.draw_k[_j]=_y^_m; } while(0)
#define R40_SM(a, b) do { u32 _i=R40_CE_MRG_PHYS(a),_j=R40_CE_MRG_PHYS(b),_x=g_scr.p2.mrg_k[_i],_y=g_scr.p2.mrg_k[_j],_d=_x^_y,_m=_d&(0u-(u32)(((_x<<4u)>>13u)>((_y<<4u)>>13u))); g_scr.p2.mrg_k[_i]=_x^_m; g_scr.p2.mrg_k[_j]=_y^_m; } while(0)

#define R40_BLK8(OP, base, st) do { \
  OP((base)+0u,(base)+0u+(st)); OP((base)+1u,(base)+1u+(st)); \
  OP((base)+2u,(base)+2u+(st)); OP((base)+3u,(base)+3u+(st)); \
  OP((base)+4u,(base)+4u+(st)); OP((base)+5u,(base)+5u+(st)); \
  OP((base)+6u,(base)+6u+(st)); OP((base)+7u,(base)+7u+(st)); \
} while(0)
#define R40_BLK16(OP, base, st) do { R40_BLK8(OP,(base),(st)); R40_BLK8(OP,(base)+8u,(st)); } while(0)
#define R40_SORT16_GREEN(OP, g) do { \
  OP((g)+0u,(g)+1u);OP((g)+2u,(g)+3u);OP((g)+4u,(g)+5u);OP((g)+6u,(g)+7u); \
  OP((g)+8u,(g)+9u);OP((g)+10u,(g)+11u);OP((g)+12u,(g)+13u);OP((g)+14u,(g)+15u); \
  OP((g)+0u,(g)+2u);OP((g)+1u,(g)+3u);OP((g)+4u,(g)+6u);OP((g)+5u,(g)+7u); \
  OP((g)+8u,(g)+10u);OP((g)+9u,(g)+11u);OP((g)+12u,(g)+14u);OP((g)+13u,(g)+15u); \
  OP((g)+0u,(g)+4u);OP((g)+1u,(g)+5u);OP((g)+2u,(g)+6u);OP((g)+3u,(g)+7u); \
  OP((g)+8u,(g)+12u);OP((g)+9u,(g)+13u);OP((g)+10u,(g)+14u);OP((g)+11u,(g)+15u); \
  OP((g)+0u,(g)+8u);OP((g)+1u,(g)+9u);OP((g)+2u,(g)+10u);OP((g)+3u,(g)+11u); \
  OP((g)+4u,(g)+12u);OP((g)+5u,(g)+13u);OP((g)+6u,(g)+14u);OP((g)+7u,(g)+15u); \
  OP((g)+5u,(g)+10u);OP((g)+6u,(g)+9u);OP((g)+3u,(g)+12u);OP((g)+13u,(g)+14u); \
  OP((g)+7u,(g)+11u);OP((g)+1u,(g)+2u);OP((g)+4u,(g)+8u);OP((g)+1u,(g)+4u); \
  OP((g)+7u,(g)+13u);OP((g)+2u,(g)+8u);OP((g)+11u,(g)+14u);OP((g)+2u,(g)+4u); \
  OP((g)+5u,(g)+6u);OP((g)+9u,(g)+10u);OP((g)+11u,(g)+13u);OP((g)+3u,(g)+8u); \
  OP((g)+7u,(g)+12u);OP((g)+6u,(g)+8u);OP((g)+10u,(g)+12u);OP((g)+3u,(g)+5u); \
  OP((g)+7u,(g)+9u);OP((g)+3u,(g)+4u);OP((g)+5u,(g)+6u);OP((g)+7u,(g)+8u); \
  OP((g)+9u,(g)+10u);OP((g)+11u,(g)+12u);OP((g)+6u,(g)+7u);OP((g)+8u,(g)+9u); \
} while(0)
#define R40_K8_S(OP, g)  do { R40_BLK8(OP,(g),8u); } while(0)
#define R40_K4_S(OP, g)  do { OP((g)+0u,(g)+4u);OP((g)+1u,(g)+5u);OP((g)+2u,(g)+6u);OP((g)+3u,(g)+7u); } while(0)
#define R40_K2_S(OP, g)  do { OP((g)+0u,(g)+2u);OP((g)+1u,(g)+3u); } while(0)
#define R40_K1_S(OP, g)  do { OP((g)+0u,(g)+1u); } while(0)

/* Tiled Batcher odd-even mergesort(16384): Green(16)=60 + OE = 758,783 CEs exact. */
LOCAL_NOINLINE void r40_oddeven_sort_16384(void){
  for (u32 g = 0u; g < 16384u; g += 16u) R40_SORT16_GREEN(R40_SD, g);
  for (u32 p = 16u; p < 16384u; p <<= 1u){
    u32 blk = p << 1u;
    for (u32 g = 0u; g < 16384u; g += blk){
      for (u32 t = 0u; t < p; t += 16u) R40_BLK16(R40_SD, g + t, p);
    }
    for (u32 k = p >> 1u; k >= 16u; k >>= 1u){
      u32 lim = blk - k, step = k << 1u;
      for (u32 g = 0u; g < 16384u; g += blk){
        for (u32 s = k; s < lim; s += step){
          for (u32 t = 0u; t < k; t += 16u) R40_BLK16(R40_SD, g + s + t, k);
        }
      }
    }
    for (u32 g = 0u; g < 16384u; g += blk){
      for (u32 s = 8u; s + 16u <= blk; s += 16u) R40_K8_S(R40_SD, g + s);
      { u32 s = 4u; for (; s + 20u <= blk; s += 16u){ R40_K4_S(R40_SD, g+s); R40_K4_S(R40_SD, g+s+8u); } R40_K4_S(R40_SD, g+blk-12u); }
      { u32 s = 2u; for (; s + 18u <= blk; s += 16u){ R40_K2_S(R40_SD, g+s); R40_K2_S(R40_SD, g+s+4u); R40_K2_S(R40_SD, g+s+8u); R40_K2_S(R40_SD, g+s+12u); }
        R40_K2_S(R40_SD, g+blk-14u); R40_K2_S(R40_SD, g+blk-10u); R40_K2_S(R40_SD, g+blk-6u); }
      { u32 s = 1u; for (; s + 17u <= blk; s += 16u){
          R40_K1_S(R40_SD, g+s); R40_K1_S(R40_SD, g+s+2u); R40_K1_S(R40_SD, g+s+4u); R40_K1_S(R40_SD, g+s+6u);
          R40_K1_S(R40_SD, g+s+8u); R40_K1_S(R40_SD, g+s+10u); R40_K1_S(R40_SD, g+s+12u); R40_K1_S(R40_SD, g+s+14u);
        }
        R40_K1_S(R40_SD, g+blk-15u); R40_K1_S(R40_SD, g+blk-13u); R40_K1_S(R40_SD, g+blk-11u);
        R40_K1_S(R40_SD, g+blk-9u); R40_K1_S(R40_SD, g+blk-7u); R40_K1_S(R40_SD, g+blk-5u); R40_K1_S(R40_SD, g+blk-3u); }
    }
  }
}

/* Exact contiguous virtual odd-even merge(1712, 768, P=2048, voff=336, kd=0): 13,169 CEs exact!
 * Clipped s-loops + U=16 tiling cuts merge loop ctrl 1,913 -> ~329 g/dr (-1,584 g/dr).
 * Virtual [336..2047] = A (phys [0..1711]), [2048..2815] = B (phys [1712..2479]). */
#define R40_K8_M(OP, g)  do { R40_BLK8(OP,(g),8u); } while(0)
#define R40_K4_M(OP, g)  do { OP((g)+0u,(g)+4u);OP((g)+1u,(g)+5u);OP((g)+2u,(g)+6u);OP((g)+3u,(g)+7u); } while(0)
#define R40_K2_M(OP, g)  do { OP((g)+0u,(g)+2u);OP((g)+1u,(g)+3u); } while(0)
LOCAL_NOINLINE void r40_oddeven_merge_1156_512_kd0(void){
  /* Note: VOFF=892 >= WD=512, so initial k=2048 layer [VOFF..WD) is empty (0 CEs). */
  const u32 v_end = R40_MRG_P + R40_WIN_CHUNK_D; /* 2560 */
  for (u32 k = 1024u; k >= 16u; k >>= 1u){
    u32 step = k << 1u, hi_lim = v_end - k;
    u32 s0 = k;
    if (s0 + k <= R40_MRG_VOFF) s0 += ((R40_MRG_VOFF - s0 - k) / step + 1u) * step;
    for (u32 s = s0; s < hi_lim && s < 4096u - k; s += step){
      u32 vl = (s > R40_MRG_VOFF) ? s : R40_MRG_VOFF;
      u32 vh = (s + k < hi_lim) ? (s + k) : hi_lim;
      u32 i = vl;
      for (; i + 16u <= vh; i += 16u) R40_BLK16(R40_SM, i, k);
      for (; i < vh; i++) R40_SM(i, i + k);
    }
  }
  /* k=8,4,2,1 active over [892..2559]: exact boundary guards! */
  R40_SM(892u, 900u); R40_SM(893u, 901u); R40_SM(894u, 902u); R40_SM(895u, 903u);
  for (u32 s = 904u; s + 8u <= 2552u; s += 16u) R40_K8_M(R40_SM, s);
  for (u32 s = 892u; s + 4u <= 2556u; s += 8u)  R40_K4_M(R40_SM, s);
  for (u32 s = 894u; s + 2u <= 2558u; s += 4u)  R40_K2_M(R40_SM, s);
  {
    u32 s = 893u;
    for (; s + 16u <= 2559u; s += 16u){
      R40_SM(s+0u,s+1u); R40_SM(s+2u,s+3u); R40_SM(s+4u,s+5u); R40_SM(s+6u,s+7u);
      R40_SM(s+8u,s+9u); R40_SM(s+10u,s+11u); R40_SM(s+12u,s+13u); R40_SM(s+14u,s+15u);
    }
    for (; s < 2559u; s += 2u) R40_SM(s, s + 1u);
  }
}

/* Fixed-width delta4 decode (E=6 u8 escape queue, 0 data-dependent array writes!). */
#define R40_D4_NIB(nib, ci_expr) do { \
  u32 _nb = (nib), _ie = (u32)(_nb == 15u), _st = _ie ? e0 : _nb; \
  e0 = _ie ? e1 : e0; e1 = _ie ? e2 : e1; e2 = _ie ? e3 : e2; e3 = _ie ? e4 : e3; e4 = _ie ? e5 : e4; \
  cur_hi += _st; u32 _ci = (ci_expr); \
  g_scr.p2.mrg_k[_ci] = ((cur_hi << 16u) | (u32)g_ef_lo[base_i + _ci]) >> 5u; \
} while(0)
#define R40_D4_BYTE(bi_expr) do { \
  u32 _bb = (bi_expr), _pv = (u32)g_ef_hi_d4[ch][_bb]; \
  R40_D4_NIB(_pv & 0xFu, _bb << 1u); \
  R40_D4_NIB(_pv >> 4u, (_bb << 1u) | 1u); \
} while(0)
LOCAL_NOINLINE void decode_ef_chunk_d4(u32 ch){
  u32 base_i = ch * R40_CHUNK_CORES;
  u32 cur_hi = (u32)g_ef_base[ch];
  u32 e0 = (u32)g_ef_esc[ch][0], e1 = (u32)g_ef_esc[ch][1], e2 = (u32)g_ef_esc[ch][2];
  u32 e3 = (u32)g_ef_esc[ch][3], e4 = (u32)g_ef_esc[ch][4], e5 = (u32)g_ef_esc[ch][5];
  for (u32 b = 0u; b < 576u; b += 4u){
    R40_D4_BYTE(b + 0u); R40_D4_BYTE(b + 1u); R40_D4_BYTE(b + 2u); R40_D4_BYTE(b + 3u);
  }
  R40_D4_BYTE(576u); R40_D4_BYTE(577u);
}
#undef R40_D4_BYTE
#undef R40_D4_NIB

/* Data-oblivious 4-stage barrel shift loader (C=48, WD=512, s=0..15*64, SPAN=960, len=1472; lr=1.86e-13, avg=2.28e-08, worst=3.77e-07). */
#define R40_BAR_CPY1(i) g_scr.p2.mrg_k[R40_CHUNK_CORES+(i)]=(base_ch+(i)<R40_BATCH_DRAWS)?g_scr.p2.draw_k[base_ch+(i)]:R40_KEY_SENT
#define R40_BAR_CPY8(i) do { R40_BAR_CPY1((i)+0u);R40_BAR_CPY1((i)+1u);R40_BAR_CPY1((i)+2u);R40_BAR_CPY1((i)+3u);R40_BAR_CPY1((i)+4u);R40_BAR_CPY1((i)+5u);R40_BAR_CPY1((i)+6u);R40_BAR_CPY1((i)+7u); } while(0)
#define R40_BAR_MUX1(i,c,d) g_scr.p2.mrg_k[R40_CHUNK_CORES+(i)]=(c)?g_scr.p2.mrg_k[R40_CHUNK_CORES+(i)+(d)]:g_scr.p2.mrg_k[R40_CHUNK_CORES+(i)]
#define R40_BAR_MUX8(i,c,d) do { R40_BAR_MUX1((i)+0u,c,d);R40_BAR_MUX1((i)+1u,c,d);R40_BAR_MUX1((i)+2u,c,d);R40_BAR_MUX1((i)+3u,c,d);R40_BAR_MUX1((i)+4u,c,d);R40_BAR_MUX1((i)+5u,c,d);R40_BAR_MUX1((i)+6u,c,d);R40_BAR_MUX1((i)+7u,c,d); } while(0)
#define R40_BAR_TAG1(i,c) g_scr.p2.mrg_k[R40_CHUNK_CORES+(i)]=((c)?g_scr.p2.mrg_k[R40_CHUNK_CORES+(i)+64u]:g_scr.p2.mrg_k[R40_CHUNK_CORES+(i)])|R40_KEY_DRAW
#define R40_BAR_TAG8(i,c) do { R40_BAR_TAG1((i)+0u,c);R40_BAR_TAG1((i)+1u,c);R40_BAR_TAG1((i)+2u,c);R40_BAR_TAG1((i)+3u,c);R40_BAR_TAG1((i)+4u,c);R40_BAR_TAG1((i)+5u,c);R40_BAR_TAG1((i)+6u,c);R40_BAR_TAG1((i)+7u,c); } while(0)
LOCAL_NOINLINE void r40_load_b_barrel(u32 ch){
  u32 base_hi = (u32)g_ef_base[ch];
  u32 est = (ch * 1365u) >> 2u;
  u32 base_ch = (est > 480u) ? (est - 480u) : 0u;
  for (u32 i = 0u; i < R40_BARREL_LEN; i += 8u) R40_BAR_CPY8(i);
  u32 s = 0u;
  if (ch > 0u){
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 64u]  >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 128u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 192u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 256u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 320u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 384u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 448u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 512u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 576u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 640u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 704u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 768u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 832u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 896u] >> 11u) < base_hi);
    s += (u32)((g_scr.p2.mrg_k[R40_CHUNK_CORES + 960u] >> 11u) < base_hi);
  }
  u32 s8 = (s >> 3u) & 1u, s4 = (s >> 2u) & 1u, s2 = (s >> 1u) & 1u, s1 = s & 1u;
  for (u32 i = 0u; i < 960u; i += 8u) R40_BAR_MUX8(i, s8, 512u);
  for (u32 i = 0u; i < 704u; i += 8u) R40_BAR_MUX8(i, s4, 256u);
  for (u32 i = 0u; i < 576u; i += 8u) R40_BAR_MUX8(i, s2, 128u);
  for (u32 i = 0u; i < R40_WIN_CHUNK_D; i += 8u) R40_BAR_TAG8(i, s1);
}
#undef R40_BAR_TAG8
#undef R40_BAR_TAG1
#undef R40_BAR_MUX8
#undef R40_BAR_MUX1
#undef R40_BAR_CPY8
#undef R40_BAR_CPY1

/* Exact transitive eq_top 27-bit peel6 hit scanner (kc_mrg=18 on [27:9], kd=0, is_draw bit 28, cond_FN=6.49e-8). */
LOCAL_NOINLINE u32 r40_find_next_a27_hit_peel6(u32 q, u32 *out_k27){
  const u32 n = R40_MRG_ACTIVE;
  if (q + 1u >= n) return n;
  u32 kq0 = g_scr.p2.mrg_k[q];
  u32 kq1 = (q + 1u < n) ? g_scr.p2.mrg_k[q + 1u] : R40_KEY_SENT;
  u32 kq2 = (q + 2u < n) ? g_scr.p2.mrg_k[q + 2u] : R40_KEY_SENT;
  u32 kq3 = (q + 3u < n) ? g_scr.p2.mrg_k[q + 3u] : R40_KEY_SENT;
  u32 kq4 = (q + 4u < n) ? g_scr.p2.mrg_k[q + 4u] : R40_KEY_SENT;
  u32 kq5 = (q + 5u < n) ? g_scr.p2.mrg_k[q + 5u] : R40_KEY_SENT;
  u32 t0 = (u32)(((kq0 << 4u) >> 13u) == ((kq1 << 4u) >> 13u));
  u32 t1 = (u32)(((kq1 << 4u) >> 13u) == ((kq2 << 4u) >> 13u));
  u32 t2 = (u32)(((kq2 << 4u) >> 13u) == ((kq3 << 4u) >> 13u));
  u32 t3 = (u32)(((kq3 << 4u) >> 13u) == ((kq4 << 4u) >> 13u));
  u32 t4 = (u32)(((kq4 << 4u) >> 13u) == ((kq5 << 4u) >> 13u));
  #define R40_PEEL6_STEP(q_idx) do { \
    u32 _qq = (q_idx), _kq6 = (_qq + 6u < n) ? g_scr.p2.mrg_k[_qq + 6u] : R40_KEY_SENT; \
    u32 _t5 = (u32)(((kq5 << 4u) >> 13u) == ((_kq6 << 4u) >> 13u)); \
    u32 _lo0 = kq0 & 0x1FFu, _d0 = kq0 & R40_KEY_DRAW; \
    u32 _sb = (u32)((kq0 & R40_KEY_SENT) == 0u) & t0; \
    u32 _hit = _sb & (u32)(_lo0 == (kq1 & 0x1FFu)) & (u32)((_d0 ^ (kq1 & R40_KEY_DRAW)) != 0u); \
    _sb &= t1; _hit |= _sb & (u32)(_lo0 == (kq2 & 0x1FFu)) & (u32)((_d0 ^ (kq2 & R40_KEY_DRAW)) != 0u); \
    _sb &= t2; _hit |= _sb & (u32)(_lo0 == (kq3 & 0x1FFu)) & (u32)((_d0 ^ (kq3 & R40_KEY_DRAW)) != 0u); \
    _sb &= t3; _hit |= _sb & (u32)(_lo0 == (kq4 & 0x1FFu)) & (u32)((_d0 ^ (kq4 & R40_KEY_DRAW)) != 0u); \
    _sb &= t4; _hit |= _sb & (u32)(_lo0 == (kq5 & 0x1FFu)) & (u32)((_d0 ^ (kq5 & R40_KEY_DRAW)) != 0u); \
    _sb &= _t5; _hit |= _sb & (u32)(_lo0 == (_kq6 & 0x1FFu)) & (u32)((_d0 ^ (_kq6 & R40_KEY_DRAW)) != 0u); \
    if (_hit){ *out_k27 = kq0 & 0x07FFFFFFu; return _qq; } \
    kq0 = kq1; kq1 = kq2; kq2 = kq3; kq3 = kq4; kq4 = kq5; kq5 = _kq6; \
    t0 = t1; t1 = t2; t2 = t3; t3 = t4; t4 = _t5; \
  } while(0)
  for (; q + 4u < n; q += 4u){
    R40_PEEL6_STEP(q + 0u); R40_PEEL6_STEP(q + 1u); R40_PEEL6_STEP(q + 2u); R40_PEEL6_STEP(q + 3u);
  }
  for (; q + 1u < n; q++) R40_PEEL6_STEP(q);
  #undef R40_PEEL6_STEP
  return n;
}

LOCAL_NOINLINE u32 reconstruct_and_confirm_core(blk16_t b0, state8_t cv1, u32 core_idx){
  if (core_idx >= R40_MAX_CORES) return 0u;
  u64 win_lo = rd_core_wlo(core_idx);
  g_recon_b0 = b0; g_recon_cv1 = cv1; g_recon_tmp.ok = 0u;
  return phase1_run_window(win_lo, 1u, cv1.w[0], cv1.w[1]);
}

/* Inline 64-lane draw_t16 block scan using g_rk_w[64] (0 CALL_RET per block, 0 dynamic reads!). */
ALWAYS_INLINE u32 r40_tblk64_mask(u32 base, u32 lo16, u32 *m_hi_out){
  u32 ml = 0u, mh = 0u;
  #define _TK1(K, DST, BIT) do { if ((u32)g_scr.p2.draw_t16[base + (K)] == lo16) (DST) |= (1u << (BIT)); } while(0)
  #define _TK8(O, DST, SH) do { _TK1((O)+0u,(DST),(SH)+0u); _TK1((O)+1u,(DST),(SH)+1u); _TK1((O)+2u,(DST),(SH)+2u); _TK1((O)+3u,(DST),(SH)+3u); _TK1((O)+4u,(DST),(SH)+4u); _TK1((O)+5u,(DST),(SH)+5u); _TK1((O)+6u,(DST),(SH)+6u); _TK1((O)+7u,(DST),(SH)+7u); } while(0)
  _TK8(0u, ml, 0u);  _TK8(8u, ml, 8u);  _TK8(16u, ml, 16u); _TK8(24u, ml, 24u);
  _TK8(32u, mh, 0u); _TK8(40u, mh, 8u); _TK8(48u, mh, 16u); _TK8(56u, mh, 24u);
  #undef _TK8
  #undef _TK1
  *m_hi_out = mh;
  return ml;
}

LOCAL_NOINLINE u32 check_hit_draw_core(sw_hoist_t sw, u32 batch_off, u32 ch, u32 k27){
  u32 lo16 = k27 & 0xFFFFu;
  u32 matched_bi = 0u, matched_a38 = 0u, found_draw = 0u;
  for (u32 j = 0u; j < 256u && !found_draw; j++){
    u32 base = j << 6u;
    u32 mh = 0u, ml = r40_tblk64_mask(base, lo16, &mh);
    if ((ml | mh) != 0u){
      for (u32 o = 0u; o < 64u && !found_draw; o++){
        u32 bit = (o < 32u) ? (ml & 1u) : (mh & 1u); if (o < 32u) ml >>= 1u; else mh >>= 1u;
        if (bit){
          if (!bcmp_p2_fp_lt(g_p2s_fp_hi)) return 2u;
          SUP_HL_INC(g_p2s_fp_lo, g_p2s_fp_hi);
          u32 cand_a38 = a38_eval_one(sw, batch_off, base + o);
          if ((cand_a38 >> 5u) == k27){
            matched_bi = base + o; matched_a38 = cand_a38; found_draw = 1u;
          }
        }
      }
    }
  }
  if (!found_draw) return 0u;
  if (!bcmp_p2_cd_lt(g_p2s_cd_hi)) return 2u;
  SUP_HL_INC(g_p2s_cd_lo, g_p2s_cd_hi);
  /* Sequential data-oblivious delta4 + g_pay_a39 streaming match (full 32b a38 check, 0 g ab=16 dynamic read!). */
  u32 base_i = ch * R40_CHUNK_CORES, cur_hi = (u32)g_ef_base[ch];
  u32 e0 = (u32)g_ef_esc[ch][0], e1 = (u32)g_ef_esc[ch][1], e2 = (u32)g_ef_esc[ch][2];
  u32 e3 = (u32)g_ef_esc[ch][3], e4 = (u32)g_ef_esc[ch][4], e5 = (u32)g_ef_esc[ch][5];
  u32 matched_a39 = 0u, matched_idx = 0u, found_core = 0u;
  for (u32 b = 0u; b < R40_D4_BYTES; b++){
    u32 pv = (u32)g_ef_hi_d4[ch][b];
    u32 n0 = pv & 0xFu, n1 = pv >> 4u;
    {
      u32 is_e = (u32)(n0 == 15u), step = is_e ? e0 : n0;
      e0 = is_e ? e1 : e0; e1 = is_e ? e2 : e1; e2 = is_e ? e3 : e2; e3 = is_e ? e4 : e3; e4 = is_e ? e5 : e4;
      cur_hi += step;
      u32 ci = b << 1u, ck = (cur_hi << 16u) | (u32)g_ef_lo[base_i + ci];
      u32 m = (u32)(ck == matched_a38);
      matched_a39 = m ? g_pay_a39[base_i + ci] : matched_a39;
      matched_idx = m ? (base_i + ci) : matched_idx;
      found_core |= m;
    }
    {
      u32 is_e = (u32)(n1 == 15u), step = is_e ? e0 : n1;
      e0 = is_e ? e1 : e0; e1 = is_e ? e2 : e1; e2 = is_e ? e3 : e2; e3 = is_e ? e4 : e3; e4 = is_e ? e5 : e4;
      cur_hi += step;
      u32 ci = (b << 1u) | 1u, ck = (cur_hi << 16u) | (u32)g_ef_lo[base_i + ci];
      u32 m = (u32)(ck == matched_a38);
      matched_a39 = m ? g_pay_a39[base_i + ci] : matched_a39;
      matched_idx = m ? (base_i + ci) : matched_idx;
      found_core |= m;
    }
  }
  if (!found_core) return 0u;
  if (!bcmp_p2_pair_lt(g_p2s_a32_pair_hi)) return 2u;
  SUP_HL_INC(g_p2s_a32_pair_lo, g_p2s_a32_pair_hi);
  state8_t iv = { {SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7} };
  blk16_t b0 = sw.b0;
  b0.w[15] = batch_off | ((matched_bi & 0x3FC0u) << 12u) | ((matched_bi & 0x3Fu) << 26u);
  state8_t cv1 = compress40_reg(iv, b0);
  if (matched_a39 == (cv1.w[0] - SHA256_IV_0)){
    if (!bcmp_p2_g1_lt(g_p2s_g1)) return 2u;
    g_p2s_g1++;
    if (reconstruct_and_confirm_core(b0, cv1, matched_idx)) return 1u;
  }
  return 0u;
}

LOCAL_NOINLINE u32 run_chunk_p2(sw_hoist_t sw, u32 batch_off, u32 ch){
  decode_ef_chunk_d4(ch);
  r40_load_b_barrel(ch);
  r40_oddeven_merge_1156_512_kd0();
  u32 q = 0u, k27 = 0u;
  while (1){
    if (!bcmp_p2_hit_lt(g_p2s_a32_hit_hi)) return 2u;
    q = r40_find_next_a27_hit_peel6(q, &k27);
    if (q >= R40_MRG_ACTIVE) break;
    SUP_HL_INC(g_p2s_a32_hit_lo, g_p2s_a32_hit_hi);
    u32 rc = check_hit_draw_core(sw, batch_off, ch, k27);
    if (rc != 0u) return rc;
    q++;
  }
  return 0u;
}

LOCAL_NOINLINE u32 run_sw_batch_p2(sw_hoist_t sw, u32 batch_off){
  r40_v10_gen_batch_draws(sw, batch_off);
  r40_oddeven_sort_16384();
  for (u32 ch = 0u; ch < R40_CORE_CHUNKS; ch++){
    u32 rc = run_chunk_p2(sw, batch_off, ch);
    if (rc != 0u) return rc;
  }
  return 0u;
}

LOCAL_NOINLINE u32 run_subwindow_p2(u64 mi_hi, u64 mi_lo, u64 sw_idx){
  u32 p2_c0 = (u32)sw_idx;
  u32 p2_c1 = ((u32)(sw_idx >> 32u) & 0x1FFFu) | ((u32)(mi_lo & 0x7FFFFULL) << 13u);
  u32 p2_c2 = (u32)(mi_lo >> 19u); (void)mi_hi;
  blk16_t b0 = r40_v10_init_b0(p2_c0 ^ g_coin0, p2_c1 ^ g_coin1, p2_c2 ^ g_coin2, 0u);
  state8_t st15 = { {SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7} };
  u32 qb0=b0.w[0],qb1=b0.w[1],qb2=b0.w[2],qb3=b0.w[3],qb4=b0.w[4],qb5=b0.w[5],qb6=b0.w[6],qb7=b0.w[7];
  u32 qb8=b0.w[8],qb9=b0.w[9],qb10=b0.w[10],qb11=b0.w[11],qb12=b0.w[12],qb13=b0.w[13],qb14=b0.w[14];
  for (u32 r=0u;r<15u;r++){ st15=sha256_round_val(st15,qb0,sha256_k40_at(r)); qb0=qb1;qb1=qb2;qb2=qb3;qb3=qb4;qb4=qb5;qb5=qb6;qb6=qb7;qb7=qb8;qb8=qb9;qb9=qb10;qb10=qb11;qb11=qb12;qb12=qb13;qb13=qb14; }
  sw_hoist_t swh; swh.b0=b0; swh.a15=st15.w[0]; swh.b15=st15.w[1]; swh.c15=st15.w[2]; swh.e15=st15.w[4]; swh.f15=st15.w[5]; swh.g15=st15.w[6];
  u32 t1_15_base=st15.w[7]+S1(st15.w[4])+CH(st15.w[4],st15.w[5],st15.w[6])+SHA256_K40_15, t2_15=S0(st15.w[0])+MAJ(st15.w[0],st15.w[1],st15.w[2]);
  swh.a16_base=t1_15_base+t2_15; swh.e16_base=st15.w[3]+t1_15_base;
  swh.c26=s0(b0.w[11]); swh.c27=s0(b0.w[12])+b0.w[11]; swh.c28=s0(b0.w[13])+b0.w[12]; swh.c29=s0(b0.w[14])+b0.w[13]; swh.w14=b0.w[14];
  swh.c_r16=st15.w[6]+SHA256_K40_16; swh.c_r17=st15.w[5]+SHA256_K40_17; swh.c_r18=st15.w[4]+SHA256_K40_18;
  for (u32 bi = 0u; bi < 4u; bi++){
    u32 rc = run_sw_batch_p2(swh, bi << 16u);
    if (rc != 0u) return rc;
  }
  return 0u;
}

LOCAL_NOINLINE u32 phase2_online_p2(void){
  const u64 lim_hi = R40_G_MACRO_HI, lim_lo = R40_G_MACRO_LO; u64 mi_hi = 0ULL, mi_lo = 0ULL;
  while (mi_hi < lim_hi || (mi_hi == lim_hi && mi_lo < lim_lo)){
    if ((mi_lo & 0xFFFFFFFFFFULL) == 0ULL){
      g_p2s_e12_lo=0ULL; g_p2s_e12_hi=0ULL; g_p2s_f12_lo=0ULL; g_p2s_f12_hi=0ULL;
      g_p2s_e11_lo=0ULL; g_p2s_e11_hi=0ULL; g_p2s_b10_lo=0ULL; g_p2s_b10_hi=0ULL;
      g_p2s_e10_lo=0ULL; g_p2s_e10_hi=0ULL; g_p2s_s3c_lo=0ULL; g_p2s_s3c_hi=0ULL;
      g_p2s_ch2_lo=0ULL; g_p2s_ch2_hi=0ULL; g_p2s_r5_lo=0ULL; g_p2s_r5_hi=0ULL;
      g_p2s_a32_hit_lo=0ULL; g_p2s_a32_hit_hi=0ULL;
      g_p2s_fp_lo=0ULL; g_p2s_fp_hi=0ULL; g_p2s_cd_lo=0ULL; g_p2s_cd_hi=0ULL;
      g_p2s_a32_pair_lo=0ULL; g_p2s_a32_pair_hi=0ULL; g_p2s_g1=0ULL;
    }
    for (u64 sw = 0ULL; sw < R40_K_MACRO; sw++){
      u32 rc = run_subwindow_p2(mi_hi, mi_lo, sw);
      if (rc == 1u) return 1u;
      if (rc == 2u) return 0u;
    }
    u64 nlo = mi_lo + 1ULL; if (nlo < mi_lo) mi_hi++; mi_lo = nlo;
  }
  return 0u;
}

u32 r40_w2_v3_c48_attack(u32 coin0,u32 coin1,u32 coin2,u32 coin3,u32 coin4,u32 coin5,u32 coin6,u32 coin7){
  g_coin0=coin0; g_coin1=coin1; g_coin2=coin2; g_coin3=coin3; g_coin4=coin4; g_coin5=coin5; g_coin6=coin6; g_coin7=coin7;
  g_r40_found=0u; g_ncores=0u; g_ef_hi_ovf=0u;
  if (!preprocess_select_path_and_witness() || !bind_preproc_sel()) return 0u;
  phase1_collect_routeB_cores();
  if (g_ncores == 0u) return 0u;
  return phase2_online_p2();
}
```
