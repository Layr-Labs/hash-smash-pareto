# SHA-256 `R=40` `K86_128x512` v9 (`M=65,088`, `W=27`, `ring128+32` + `DC-5` 0g fixed-perm + flat `Bank B17` `fc` + `g_w1_cur_leaf` + `skip7` `0.00077` + pre-reg 4-beta `mkv4`; `r40_v9.c`, `mem=20`, `adv=9`)

## Summary & Security Domain
- **Claimed bound (`collision-gates-v3`, `D_40=60998`, `N_40=69058`):** `B_total = 557853455864166995495194384646569475`, **`time_log2 = 102.850895187182`** (`-0.014972 b` vs `v8c` `102.865867480488`, `-0.026504 b` vs `v7g` `102.877398918655`, `-0.032634 b` vs `0690e632` `102.883529557413`, `-0.047163 b` vs `91a0d86e` `102.898058527349`, `-0.074317 b` vs `1613ff7b` `102.925211867612`), `pre = 99.823448228040`, `P2 = 102.662128822108`, `mem = 20`, `adv = 9`, `p = 0.39`.
- **Two-block ordinary collision:** Distinct 128-byte messages `B_0||M_L` and `B_0||M_R` + FIPS `PAD3` (`len=1024b`), equal 40-round SHA-256 digests from standard IV with Davies-Meyer feed-forward over uniform 256-bit coins (`g_coin0..g_coin7`). Phase-1 uses ChaCha20-CTR + `B=1` `128b` Kreyvium (`c3=0`, `(w14 & 0x1FFu) == 0x1EAu`); Phase-2 uses counter-distinct `B_0` (`96`-bit counter, `b0.w[14]=0x80000000u` giving `(w14 & 0x1FFu) == 0x000u != 0x1EAu`).
- **Build flag & geometry:** `r40_v9.c` (`-DR40_V3_PSUCC_MODE=2u`, `R40_G_MACRO=0xd7a7ec84000`, `P1_G_WIN=0x76288c454a10000`, `k=8`, `C=256`, `m_grp=64`, `nw=2`, `M=65088`, `B_slots=8192`, `B_fill=5888` (`92x64`, `LFSR15_END=0x2A80`), `s_leaf=32`, `w_leaf=1`, `TW=9`, `g_bkt_d[3][2304]`, `g_bkt_lo_bp[16][2304]`, `g_bkt_ci_off[257]`, `draw_k_bp[27][256]`, `draw_t_bp[13][184]`, `ST1_CAP=6720`, `ST2_CAP=1100`, `A38_CAP=11`, `WIN_P1=2^39`, `59b win_lo`, `whi[54918]`, `P1_W6_EMIT_CAP=256u`). `W=27` top-5b `r=38` truncation (`k27=a38[26:0]`, pure modular-add `r=20..38`, `is_one=1` full 32b `a38`). **New in v9:** (1) `DC-5` `v51_transpose_32x32` priced at `0 g/call` under `collision-gates-v3` free fixed-wiring/permutation clause (brackets: `2304 -> 102.853577058916`, `2608 -> 102.853930544988`, `2816 -> 102.854172353986`); (2) **`ring128+32` 33-cap P1** (`2x u64 r0a/r0b + u32 r1 + u32 hi`, `792 B`, exact period `128*32=4096`, `16,513 g/4096` vs `ring64x64` `25,825 g/4096`); (3) **eliminates `ctx->pb`, `g_w1_cur_pb`, `pb25`, and nested `m1/p09/m2` arrays** (`Bank B17` integer-indexed 18-slot `g_scr.p1.fc.pb[18]` + `g_w1_fcm` + scalar `w1_pb_leaf_t g_w1_cur_leaf`, `8*sel32=768 g` copy billed in `DC-2`); (4) cold `.text` trims (`g_pp_gf.r[32]`, `static const K40[40]`, `cc_qr`, `w1_oc_side`, `p12_do_s3`, `ALWAYS_INLINE` `w1_fl_pi`/`w1_delta_p_blk_p`/`w1_delta_p_blk_m_hi`; `COLD_NOINLINE` `K=1` `w1_dfs_b15`/`w1_dfs_b18`) lifting `M: 64576 -> 65088` (`+512` cores; `k=6` 64-lane `M6_*` skipped cleanly to preserve `< 1 MiB` RAM margin).
- **Freestanding ELF `mem=20` envelope (`gcc 15.2.0` & `clang 21.1.8`, `-std=c99`, `nm -u` EMPTY on all 4, `data=0`, `0` warnings, full indirect-callback worst static chain + `1,024 B` reserve):** `gcc -Os`: `text=82452 B, data=0 B, bss=959112 B, dec=1041564 B, chain=5680 B, PEAK_RAM=1048268 B` (`+308 B` spare `<= 1,048,576 B`). `gcc -O2`: `text=81599 B, data=0 B, bss=959112 B, dec=1040711 B, chain=5768 B, PEAK_RAM=1047503 B` (`+1,073 B` spare). `clang -Os`: `text=82253 B, data=0 B, bss=959104 B, dec=1041357 B, chain=5456 B, PEAK_RAM=1047837 B` (`+739 B` spare). `clang -O2`: `text=82259 B, data=0 B, bss=959104 B, dec=1041363 B, chain=5456 B, PEAK_RAM=1047843 B` (`+733 B` spare).
- **LCB Summary (`18,432`-core `B5_K20` `DEN=2^39/core` panel, SHA-256 `f1346c9c572641b0c9b05d119658131d6e213213aca4cf48d3af3854e2411d2b`, `33,311,400` hits, `f25=0.125000`, `bad0=0`, `fac_s=0.92`, `EFF_DRAW=0.984703`, `LAM_LCB=63450.5878`, `LOSS_TOT=3.100e-06`):** Primary zero-peeking pre-registered 4-beta **`mkv4`** (`beta in {0.10, 0.25, 0.50, 1.00}`, Markov inequality `E[prod_i (1-beta+(beta/m)*X_i)] <= 1` for `X_i >= 0, E[X_i] <= m`, `alpha=0.0005/4=0.000125` each -> simultaneous `alpha=0.001` union bound across `4x2=8` fixed tests on `GS & GF`) clears contest `p >= 0.39` under `R40_V3_PSUCC_MODE=2u` (`M=65088`, `R40_G_MACRO=0xd7a7ec84000=14819764224000`, `WIN_P2=23552`): unrounded `mkv4_gs=0.390199090298` (`+0.000199`), `mkv4_gf=0.390050000176` (`+0.000050` vs `0.39`) (zero beta peeking; honest margin release from `0.390588 -> 0.39005`).
- **Loss events explicitly deducted (`EFF_DRAW` + `LAM_LCB`):** `DP_OVF=0.014313` (exact analytical `k=8` butterfly DP for `B_slots=8192, B_fill=5888, s_leaf=32`; verified against 20-batch C KAT `0.01394`) + `BKT_OVF_CONS=0.00077` (`TW=9, M=65088` exact `skip7`-inclusive DP `E[max(0,slots-288)]/lam = 0.00045951`, pure Poisson `0.00044636`, `1.676x` margin) + inherited `0.000214` margin -> `EFF_DRAW=0.984703`; inside `LOSS_TOT=3.100e-06`: (1) `a32` dup `3.096e-06` (`3.072e-06 * 65088/64576`); (2) `n_cm` tie `0`; (3) `B1` shortfall `0`; (4) `a38_eval_one` cap `>=11` `3.43e-10`; (5) `ST1/ST2` cap tails `1.11e-39` / `1.81e-40`; (6) `p2s` Chebyshev `hit<=2.580e-09`, `pair<=4.274e-24`, `g1<=9.191e-17`.
- **Programmatic accounting:** All 16 `direct_gate_components` derive from `Table SC-PRE`/`SC-UD`/`DC-1..16` and `caps-v7`; `DC-6`, `DC-7`, and `DC-10` separate `R40_G_MACRO`-fixed (`P2S_*`) terms from `MAC`-variable terms exactly (zero naive `q*MAC` scaling!). `one_time_pre=3252355033988831558284074052` g (`75.497068995653 b`); `pre_log2=99.823448228040` (`B_P1_EXACT=68417591686903115846523552165518210`).
- **Replication bundle (`12` pure-Python stdlib scripts, `65,222 B <= 65,536 B`):** `certificates/manifest.json` has `0` entries; all 12 scripts emit `message_a_hex=null, message_b_hex=null` deterministically over `256` trials (`PYTHONHASHSEED=0==1`; `verify_h6_panel_provenance.py` updated for `M=65088, MAC=0xd7a7ec84000, EFF_DRAW=0.984703, LAM_LCB=63450.5877544396`, `clears_039 >= 0.39`; `verify_k86_h8_live_window.py` updated for `ring128+32` exact 4,096-state period & bijection).

## Worst-Case vs Expected Cost Reconciliation
Charged counts use strictly program-enforced deterministic caps. `w1_run_outer_128x512`: `<=152537` g/o enforced by 33 per-block (`2^32`-o) `ring128+32` caps `P1_W1_CAP_*_HI` + syntactic chk/upd split + `g_w1_cur_leaf` 8w copy + `NORET`/post-stop overshoot (`### DC-9b`, `<=128` blks/win, `min_z=88.0 sigma` at `Fano<=256`). `run_sw_batch_p2`: `ST1_CAP=6720`, `ST2_CAP=1100`, `A38_CAP=11`. All `<=64960000000000000` failed `g1` restorations billed explicitly in `DC-4/5/6/10` and `p2_int32_*`.

| Cost Item | Expected / Diagnostic | **Charged Bound Used in `B_total`** | Exact Basis |
|---|---:|---:|---|
| `w1_run_outer_128x512` inner core (excl. `pk4`/`eq12`) | capped at `1.015x..1.03x` (`z>=88.0`) | **`<=152537 g/o`** | Table DC-2: 33 `P1_W1_CAP_*_HI` + `g_w1_cur_leaf` + `NORET` (`DC-9b`) |
| `r40_v10_gen_batch_draws` (`5,888` draws) | exact | **`185839185 g/batch`** (`2019991 g/64dr`) | Table DC-4 programmatic `caps-v7` census |
| 33x `P1_W1_CAP_*_HI` (per `2^32`-o blk) | `1.015x..1.03x` slack | **`B11<=32.53/o`, `B13<=129.8/o`, all 33 hard-capped** | `w1_cap_step` `ring128+32` `4096` (`HI_4096*4096==HI_4095*4095`) + `DC-9b` |
| `P1_CAP_F13_WIN` / `PK6` / `PK12` / `EQ12` / `PK4_OVF` / `F12` | `1.08e12`/`9.6e10`/`4.3e9`/`8.9e5`/`<=6.3e6`/`<=8.9e5` | **`1.125e12`/`1.02e11`/`4.8e9`/`1.2e6`/`2e7`/`5e6`** | Hard `g_win_*` caps (Chernoff `<=exp(-69.6)`) |
| `P2S_A32_HIT` / `PAIR` / `G1_CAP` / `R5` | `5.944e+27` / `1.857e+26` / `4.325e+16` | **`5973000000000000000000000000` / `192400000000000000000000000` / `64960000000000000` / `687000000000000000000`** | `10^18`-radix hard caps (`N_P2_SUP=1`) |
| `a38_eval_one` (`r40_v10_gen_or_eval`) | `1.72`/hit (`t=13`) | **`<=11`/hit @ `49948 g`** | C `if (n_a38 >= R40_V50_A38_CAP) break;` (L3947); tail `3.43e-10` |

## Embedded Constant Classification & Zero-Advice Accounting
`F-COST-001`+`F-ADVICE-GENERATOR` (`v5.1`): `nonuniform_advice_log2_bytes = 9` (`512 B >= 484 B` raw / `284 B` uniq / `124 B` irred `d1`). `K40[40]` (`static const u32 K40[40]` in `sha256_k40_at`) holds ONLY public FIPS-180-4 round constants; all 5 call sites (`cold_sha_4_14` `4..14`, `cold_inv4_and_fwd4` `0..3`, `compress40_reg` `0..39`, `verify_phase1_core` `3-r`, `run_subwindow_p2` `0..14`) use pure compile-time loop indices (`0 g` fixed-address wiring under `collision-gates-v3`; ternary counterfactual `+300 B` `.text` also fits `< 1 MiB` on all 4 Linux compilers). Both `DC-16` (`3252355033988831522797533054` g) and `adv=9` are charged.
**Toolchain and independent re-measurement:** exact source below (`177,962` B, `3442` lines, SHA-256 `e8808526cb666fca94d53135c43353af7e45b84a6aabfff0a2e0df24206ad80a`) compiled with `gcc (Ubuntu 15.2.0-16ubuntu1) 15.2.0` and `Ubuntu clang version 21.1.8 (6ubuntu1)`, `-DR40_V3_PSUCC_MODE=2u -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-stack-protector -Wall -Wextra -Werror`, `nm -u` EMPTY on all 4, `data=0`, `0` warnings. Full indirect-callback worst static chain (`r40_k86_v2_w1_attack -> ... -> w1_dfs_b18 -> [ctx->on_eq12] w1_on_eq12_cb -> close_f12_inner -> p12_do_s3 -> solve_cheq2_f6 -> verify/confirm`) + `1,024 B` `REG_SPILL` reserve:
```text
gcc -Os   : text=82452 data=0 bss=959112 dec=1041564 chain=5680 +1024 -> PEAK=1048268 (+308 B spare)
gcc -O2   : text=81599 data=0 bss=959112 dec=1040711 chain=5768 +1024 -> PEAK=1047503 (+1073 B spare)
clang -Os : text=82253 data=0 bss=959104 dec=1041357 chain=5456 +1024 -> PEAK=1047837 (+739 B spare)
clang -O2 : text=82259 data=0 bss=959104 dec=1041363 chain=5456 +1024 -> PEAK=1047843 (+733 B spare)
nm -u     : <empty> on all 4 ELF64 objects (meta/stack_frames_v9.txt)
```
`w1_fl_pi`, `w1_delta_p_blk_p`, and `w1_delta_p_blk_m_hi` are `ALWAYS_INLINE` (`0` extra `uframe`, zero `w1_pb_m_hi_wrap`, zero unified `K=8` delta helper); `w1_dfs_b15` and `w1_dfs_b18` are strict `K=1` `COLD_NOINLINE` (`uf(1,128,0)=3 g` each, billed in `DC-9`); `w1_delta_p_blk_{q7,p2,m1_lo,p09_lo,p09_hi,m2_lo}` are strict `K=1` (`uf=3 g`). macOS `Apple clang 21.0.0 x86_64 -Os/-O2` builds cleanly (`__TEXT=80317, __DATA=958820, dec=1039137, nm -u EMPTY`; arm64 Mach-O lowers the 84-B `pv` struct copy to `_memcpy`). ASan+UBSan differential check (`r40_v9.c` vs `r40_v8.c`) passed bit-identically on `PRE`, `CH_UN`, `SHA`, `GF`, `W1` (`200` live outers, `f13=307 pk6=37 pk12=0 ovf=0`), `BW_P2`, `EF`, `F6_RS`, `CB`, `EXT`, `F12`, `BFLY`, and `ring128+32` exact `4096`-tick period & stop clamp.

## Phase-1 Yield Derivation & Live-Seed Calibration (H4)
Bug-2-fixed `v5.1` retains `P1_W6_EMIT_CAP=256u` (max cluster `256/65088=0.39%`, `Fano<=256`, `z_max>=+3.26`, `P_gauss<=5.6e-4`). `P1_G_WIN=532138082797944832` scales linearly with `M=65088/64576` (`mod 4096 == 0`).

- **H7 assumption-free union bound:** `EFF_DRAW = 0.984703` (`DP_OVF=0.014313`, `BKT_OVF_CONS=0.00077`, inherited `0.000214` margin). `L = LOSS_TOT = 3.100e-06` sums dup `a32` (`3.096e-06` scaled to `M=65088`), `a38<=11`, `ST0/ST1/ST2` cap tails, and `p2s` Chebyshev union. By concavity of `1-e^{-tx}`, deducting `L` inside `LAM_LCB = LAM_NEW * (1 - L)` implies `p_succ >= p_uncapped - LOSS_TOT` (plus `-5e-5` margin outside `expm1`).

## Panel Provenance, Estimators, and Evidence Scope
- **`18,432`-core `B5_K20` `DEN=2^39/core` panel (`panel_18432_r40_b5_k20_2p39.csv`, SHA-256 `f1346c9c572641b0c9b05d119658131d6e213213aca4cf48d3af3854e2411d2b`):** `3` cohorts x `4` `W16_TAB` branches, `0` spill, `bad0=0`, `33,311,400` 40R hits (`mean=1807.26`, `sd=162.86`, `Fano=14.68`, `f25=4,163,928`, `P(F_25|40R)=0.125000`), `ANOVA F=0.3397`, `TOST90=0.00582 b <= 0.10 b`. Declared non-holdout representativeness premise (`holdout_nonce=null`) transferring to `M=65088` runtime cores (`H6`).
- **Zero-peeking pre-registered 4-beta `mkv4` (`beta in {0.10, 0.25, 0.50, 1.00}`, `alpha=0.0005/4=0.000125` each, sim `GS & GF` -> total `<=0.001`) at `R40_V3_PSUCC_MODE=2u` (`R40_G_MACRO=14819764224000`, `fac_s=0.92`, `LOSS_TOT=3.100e-06`):** `mkv4_gs=0.390199090298` (`+0.000199`), `mkv4_gf=0.390050000176` (`+0.000050` vs `0.39`); per-beta `GS/GF`: `b=0.10: 0.389503/0.389444`, `b=0.25: 0.390199/0.390050`, `b=0.50: 0.390186/0.389888`, `b=1.00: 0.389717/0.389117`. `EXP_CSV_SHA=13efbcf5a51665e8def3f5b6ddc959577ba31e037115a4f79692c2485b669eec` (`1` replay on `trial=0`; `trials=1..255` add `0` power). `BKT_OVF_CONS=0.00077` (`TW=9, M=65088` exact `skip7`-inclusive `E[max(0,slots-288)]/lam=0.00045951`, pure Poisson `0.00044636`).

## Appendix A: Addressed-Memory Region Map, Index-Domain Proof & Packed-Lane Control Circuit
Every `addressed_memory_caps` row maps to a disjoint, statically sized C array bank whose word count fits strictly inside `2^address_bits`. Cost formulas: `read(N,w) = 3*w*(N-1)`, `write(N,w) = 2*(N-1) + 3*w*N`. All runtime `arr[var]` accesses from `r40_v9.c` are accounted below, plus local 2x16-word register file `g_recon_tmp.{wl,wr}.w[16]` (L982; lowered as `24 * 1,440 = 34,560 g/call` reads at L2207 in `DC-9`/`DC-10` and compile-time ternary muxes in `cold_sha_4_14` at L1258).

### A.1 Disjoint Static Bank Map (`proof.md` C99 Fence Lines)
| Bank | C Array & Fence Line | Elem x Count | Bytes | Bank Words (width) | `2^ab` Bound | Index->Word / Lane Mapping & OOB Proof |
|---|---|---:|---:|---:|---:|---|
| `B0` | `g_s3_union[16]` (L1030) | `blk8_u32_t x 16` | 512 | `16 (256b)` | `2^4=16` | `(idx>>3)&15u` in `[0,15]`, lane `idx&7u` |
| `B1` | `g_r11_r10_union[32]` (L1029) | `blk8_u32_t x 32` | 1,024 | `32 (256b)` | `2^5=32` | `(idx>>3)&31u` in `[0,31]`, lane `idx&7u` |
| `B2` | `g_ext_reach[32]`, `g_ext_valid[32]` (L1031-L1032) | `u64 x 32` ea | 256 ea | `32 (64b)` | `2^5=32` | `b in [0,31]`, `sp<32` guarded |
| `B3` | `g_f6_vnext[32]` (L1034) | `u32 x 32` | 128 | `32 (32b)` | `2^5=32` | `b in [0,31]`, `sp<32` guarded |
| `B4` | `g_ext_stk_su[32]`, `g_f6_stk_su[32]` (L1033/L1035) | `u8 x 32` ea | 32 ea | `32 (8b)` | `2^5=32` | `sp in [0,31]` guarded |
| `B5` | `g_pay_a39[65088]` (L987) | `u32 x 65,088` | 260,352 | `8,136 (256b)` | `2^13=8,192` | `word=idx>>3 in [0,8135] < 8192`, `lane=idx&7` |
| `B6` | `g_pay_wlo[65088]` (L988) | `u32 x 65,088` | 260,352 | `8,136 (256b)` | `2^13=8,192` | `word=idx>>3 in [0,8135] < 8192`, `lane=idx&7` |
| `B7` | `g_pay_whi[54918]` (L989) | `u32 x 54,918` | 219,672 | `6,865 (256b)` | `2^13=8,192` | `max idx=65087 -> wi=54917, sh=5`; `wi>>3<=6864<8192` |
| `B8` | `g_bkt_lo_bp[16][2304]` (L994) | `u32 x 36,864` | 147,456 | `2,304 (32b) x 16` | `2^12=4,096` | P1 `p1_ef_u_*_ab12`; P2 fixed `wi=p*9+tw` |
| `B9` | `g_bkt_d[3][2304]` (L993) | `u32 x 6,912` | 27,648 | `2,304 (32b) x 3` | `2^12=4,096` | P1 `p1_ef_u_*_ab12`; P2 fixed `wi=p*9+tw` |
| `B10` | `g_scr.p2.v_bp[256]` (L1020) | `u32 x 256` | 2,048 | `256 (32b)` | `2^8=256` | Oblivious fixed-schedule `OrOffCompact` scratch |
| `B11` | `g_bkt_ci_off[257]` (L995) | `u16 x 257` | 514 | `257 (16b)` | `2^8=256` | `p in [0,256]`; P1 `ab9`, P2 fixed `p=0..255` |
| `B12` | `draw_k_bp[27][256]`, `draw_t_bp[13][184]` (L1018-L804) | `u32` planes | 27,648 / 9,568 | `6,912 / 2,392` | `2^13 / 2^12` | Oblivious fixed schedule (`DC-4/5/7`) |
| `B13` | `g_r40_out_m0[128]`, `g_r40_out_m1[128]` (L1064) | `u8 x 128` ea | 128 ea | `128 (8b)` | `2^7=128` | `p1_out_m0m1_w8_ab7` (`3,326 g`) |
| `B14` | `g_s0_inv_C[32]` | `u32 x 32` | 128 | `32 (32b)` | `2^5=32` | `p2_mem_r32_ab5` (`2,976 g`) |
| `B15` | `*(eliminated)* scalar `b0_0..7, b1_0..7` | 16 `u32` regs | 0 B | - | - | 8-word shift-reg + 8-arg `w1_flush_b8_v49` |
| `B16` | `g_scr.p1.tmp_ph[512]`, `tmp_lo[512]` (L1023-L1024) | `u32 x 256` ea | 2,048 ea (union) | `256 (32b)` | `2^8=256` | `p1_ef_tmp_*_ab9` |
| `B17` | `g_scr.p1.fc.pb[18]` (L1012) + `g_w1_fcm` (L1014) + `g_w1_cur_leaf` (L2809) | `84 B x 18` + `26 B` + `32 B` | 1,512 + 26 + 32 | `18 (<=2^5)` fixed compile-time | `2^5` loop-unrolled | **0 `w1_slot_p_t`, 0 `ctx->pb`, 0 `g_w1_cur_pb`, 0 `pb25`!** Integer slot `pb_idx in [0,17]` + `c[18]` + `ok_mask/hi_mask` determined strictly by 5-bit loop `(u7,pi,m4_0,br14,mc17)` (0 hash-data dep., 0 mux); `g_w1_cur_leaf` 8w copy (`8*sel32=768 g`) billed in `DC-2`! |
| `STK` | `m0/m1[9], kb0/1[19], lb[16]` + `g_recon_tmp.{wl,wr}.w[16]` (L982) | `300 B` + `128 B` | 0 | `2x16 (32b)` | fixed / `RF` | Unrolled + `DC-9/10` RF & L1258 ternary muxes |

**Bank `B17` Compile-Time Loop-Bit Bijection (`g_scr.p1.fc.pb[18]` + `g_w1_fcm`, 0 hash-data dependence; `collision-gates-v3` fixed-wiring clause):** Integer slot map `pb_idx in [0,17]`: `0=pb0` (`u7=0`), `1=pq7` (`u7=1`), `2=b00` (`fi in 0..3`), `3=p2` (`pi=1`), `4+pi=m1`, `6+(pi<<1)+m4_0=p09`, `10+(pi<<2)+(m4_0<<1)+is9_14=m2` (`is9_14=1-br14`; `pb13_i=m4_0?m1_i:bp_i`, `pb15_i=is9_14?p09_i:pb13_i`, `pb18_i=mc17?m2_i:pb15_i`; `B25` `hi` updates mutate bits `25..31` in place and `w1_dfs_b18` reloads `pv = g_scr.p1.fc.pb[pb18]` whenever any of the 3 `hi` flags triggers). Every index into `pb[18]`, `g_w1_fcm.c[18]`, and bit mask `(1u << idx)` in `ok_mask/hi_mask` depends strictly on the 5 fixed-bound 2-trip loop counters `(u7, pi, m4_0, br14, mc17)` (zero hash-data dependence, zero runtime pointer selection). Unrolling those 5 binary loops (`2^5=32` paths) compiles every access to a hardwired fixed address (`0` mux / `0` decode gates under `collision-gates-v3`). **Counterfactual sensitivities (forbidding unroll):** (a) `13*sel1(3 g)=39 g` on `mc17` across `B18..B30`: `+0.026083 b -> 102.876978069476`; (b) billing `g_w1_fcm.c[18]` as `ab=5` RAM R/W (`read=744, write=830`): `+0.030005 b -> 102.880900660433`. `g_w1c` (L{pl(c_g_w1c)}) holds `{{u64 r0a[33], r0b[33]; u32 r1[33], hi[33];}}` (`792 B`, `ring128+32`): every `W1_CAP_STEP_NORET` uses a compile-time enum index `W1C_<nm>` (`0` mux, `0` pointer), and `w1_caps_reset_blk` (`for i<33`) is conservatively billed at `1,233,144 g` (`33 * (2*write_cap(6,64) + 2*write_cap(6,32))`).

### A.2 Packed-Lane Read/Write Merge & Table B-MEM
- `B5..B7` (`740,376 B`, `ab=13`); `B8/B9` (`ab=12`); `B17` (`1,512 B` flat scalars, 0 arrays); `rd_core_wlo` dual-word straddle + 27b barrel (`600 g`). `M*(M-1)/2 = 2118191328` (`M=65088`). Zero `check_hit_v50` EF scan.

| Per-Call Integer | Exact Factorization | C Site |
|---:|---|---|
| `472` | `2 * MC + 4 = 2 * 234 + 4` | `r5` (`g_pay_whi`/core scan) |
| `207692544` | `64 * 3245196` | `r5` (`ab=5` `r32/r8` cap) |
| `4194368` / `4194304` / `8388608` | `2^22+64` / `2^22` / `2^23` | `ext11/eq10` (`ab=5`) |
| `2118191328` | `M*(M-1)/2 = 65088*65087/2` | `p1_ef_insert_core` worst shifts |
| `0` | `M * EF_GLOBAL_BYTES = 0` | `p1_ef_insert_core` byte shifts |

## Appendix B: Source Census & Exact Per-Category Breakdown
### Table SC-1: Per-Function, Per-Op-Kind Source Census (Embedded C99 Fence)
| C Function | `proof.md` Lines | `add` | `sub` | `and` | `or` | `xor` | `eq` | `cmp` | `sel` | Role / Cap |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `phase1_run_window` | L3178-L3207 | 5|0|10|3|0|0|10|10|P1 win loop |
| `w1_on_eq12_cb` | L3153-L3176 | 10|18|0|0|0|1|8|1|P1 f13 cb (<=1.2e6) |
| `close_f12_inner` | L2382-L2420 | 23|47|17|0|0|7|12|0|f12 close (<=1e9) |
| `extract_f12_bitslice_direct` | L2026-L2055 | 7|0|24|16|15|0|11|1|912-ch f12 ext |
| `bitwave_lsb_exists_full` | L2066-L2068 | 1|0|0|0|0|1|1|1|LSB check |
| `extract_lsbeq_fiber` | L2078-L2107 | 21|9|38|7|6|7|10|2|LSB DFS |
| `scan_ch_s0_all` | L2133-L2159 | 20|17|37|19|8|3|13|2|s3 CH/s0 |
| `cheq2_exists` | L2182-L2186 | 1|0|2|0|0|0|1|0|CH-eq2 chk |
| `solve_cheq2_f6` | L2274-L2311 | 17|21|31|4|2|6|11|1|f6 solver |
| `p1_ef_reset` | L1129-L1136 | 3|0|0|0|0|0|3|0|EF reset |
| `p1_ef_insert_core` | L1138-L1181 | 30|10|4|0|0|6|18|0|EF ins (<=65088) |
| `confirm_full_collision` | L2237-L2266 | 49|7|13|0|4|9|5|5|40R conf (<=P2S_R5) |
| `verify_phase1_core` | L2187-L2222 | 27|16|26|35|30|6|6|1|P1 verify |
| `run_subwindow_p2` | L4043-L4062 | 14|0|2|1|3|0|2|0|P2 sw (2^45) |
| `run_sw_batch_p2` | L3976-L4041 | 30|4|16|9|7|7|16|4|P2 4 batch |
| `r40_v51_bfly_partition_k8` | L3875-L3899 | 10|7|1|7|1|0|14|4|k=8 OrOffCompact |
| `v51_bfly_oc_split_nw2` | L3845-L3874 | 12|10|22|7|0|0|9|5|OC L0..L7 split |
| `check_hit_v50` | L3925-L3972 | 6|1|16|3|0|2|11|13|hit ver (<=1 comp) |
| `reconstruct_and_confirm_core` | L3901-L3906 | 0|0|0|0|0|0|1|0|recon (<=P2S_G1) |

### B.2 Phase-1 Per-Window Categories (`p1_*`, 12 rows)
Sources: Table SC-1 (`phase1_run_window` (L3178-L3207), `w1_on_eq12_cb` (L3153-L3176), `close_f12_inner` (L2382-L2420)). `P1_MULT = P1_G_WIN + N_P2_SUP * P2S_G1_CAP = 597098082797944832`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p1_int32_add`|`1982795148*(532138082797944832+1*64960000000000000)`=`1183923181451867277261275136`|i32.add=154|`182324169943587560698236370944`|
|`p1_int32_and`|`8386965824*(532138082797944832+1*64960000000000000)`=`5007841214002285603421421568`|i32.and=32|`160250918848073139309485490176`|
|`p1_int32_equal`|`186777352*(532138082797944832+1*64960000000000000)`=`111524398789276886763044864`|i32.equal=63|`7026037123724443866071826432`|
|`p1_int32_or`|`4597354496*(532138082797944832+1*64960000000000000)`=`2745071555504111932955164672`|i32.or=32|`87842289776131581854565269504`|
|`p1_int32_select`|`2203731648*(532138082797944832+1*64960000000000000)`=`1315843942021955415636443136`|i32.select=96|`126321018434107719901098541056`|
|`p1_int32_subtract`|`238800000*(532138082797944832+1*64960000000000000)`=`142587022172149225881600000`|i32.subtract=154|`21958401414510980785766400000`|
|`p1_int32_ucompare`|`486880672*(532138082797944832+1*64960000000000000)`=`290715515802575020023087104`|i32.unsigned_compare=125|`36339439475321877502885888000`|
|`p1_int32_xor`|`5408977280*(532138082797944832+1*64960000000000000)`=`3229689963785642426981416960`|i32.xor=32|`103350078841140557663405342720`|
|`p1_int64_add`|`2*(532138082797944832+1*64960000000000000)`=`1194196165595889664`|i64.add=314|`374977595997109354496`|
|`p1_int64_and`|`2*(532138082797944832+1*64960000000000000)`=`1194196165595889664`|i64.and=64|`76428554598136938496`|
|`p1_int64_equal`|`2*(532138082797944832+1*64960000000000000)`=`1194196165595889664`|i64.equal=127|`151662913030677987328`|
|`p1_int64_ucompare`|`3*(532138082797944832+1*64960000000000000)`=`1791294248393834496`|i64.unsigned_compare=253|`453197444843640127488`|
|`p1_b8buf_r32_ab3`|`0 (scalar 8-arg shift-reg flush in w1_flush_b8_v49)`=`0`|m32/3r=672|`0`|
|`p1_b8buf_w32_ab3`|`(4525790330880*597098082797944832)`=`2702340729713924377401266012160`|m32/3w=782|`2113230450636288863127790021509120`|

### B.3 Phase-1 Super-Window Categories (`p1s_*`, 26 rows)
Sources: Table SC-1 (`extract_f12_bitslice_direct` (L2026-L2055), `extract_lsbeq_fiber` (L2078-L2107), `scan_ch_s0_all` (L2133-L2159), `solve_cheq2_f6` (L2274-L2311)); Banks `B0..B8`. `N_P1_SUP = 30011`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p1s_int32_add`|`291061800752000000000000000*30011`=`8735055702368272000000000000000`|i32.add=154|`1345198578164713888000000000000000`|
|`p1s_int32_and`|`551075240372000000000000000*30011`=`16538319038804092000000000000000`|i32.and=32|`529226209241730944000000000000000`|
|`p1s_int32_equal`|`104149097612000000000000000*30011`=`3125618568433732000000000000000`|i32.equal=63|`196913969811325116000000000000000`|
|`p1s_int32_or`|`166094860624000000000000000*30011`=`4984672862186864000000000000000`|i32.or=32|`159509531589979648000000000000000`|
|`p1s_int32_select`|`168946615888000000000000000*30011`=`5070256889414768000000000000000`|i32.select=96|`486744661383817728000000000000000`|
|`p1s_int32_subtract`|`212050714920000000000000000*30011`=`6363854005464120000000000000000`|i32.subtract=154|`980033516841474480000000000000000`|
|`p1s_int32_ucompare`|`147736502512000000000000000*30011`=`4433720176887632000000000000000`|i32.unsigned_compare=125|`554215022110954000000000000000000`|
|`p1s_int32_xor`|`194266578168000000000000000*30011`=`5830134277399848000000000000000`|i32.xor=32|`186564296876795136000000000000000`|
|`p1s_int64_add`|`12583242868000000000000000*30011`=`377635701711548000000000000000`|i64.add=314|`118577610337426072000000000000000`|
|`p1s_int64_and`|`12583269160000000000000000*30011`=`377636490760760000000000000000`|i64.and=64|`24168735408688640000000000000000`|
|`p1s_int64_equal`|`1711306392000000000000000*30011`=`51358016130312000000000000000`|i64.equal=127|`6522468048549624000000000000000`|
|`p1s_int64_or`|`13133822208000000000000000*30011`=`394159138284288000000000000000`|i64.or=64|`25226184850194432000000000000000`|
|`p1s_int64_select`|`404616000000000000000*30011`=`12142930776000000000000000`|i64.select=192|`2331442708992000000000000000`|
|`p1s_int64_ucompare`|`332852000000000000000*30011`=`9989221372000000000000000`|i64.unsigned_compare=253|`2527273007116000000000000000`|
|`p1s_mem_r256_ab13`|`9440000000000000000*30011`=`283303840000000000000000`|m256/13r=6290688|`1782176066641920000000000000000`|
|`p1s_mem_r256_ab4`|`19220000000000000000*30011`=`576811420000000000000000`|m256/4r=11520|`6644867558400000000000000000`|
|`p1s_mem_r256_ab5`|`10612344000000000000000*30011`=`318487055784000000000000000`|m256/5r=23808|`7582539824105472000000000000000`|
|`p1s_mem_r32_ab5`|`4153850880000000000000000*30011`=`124661218759680000000000000000`|m32/5r=2976|`370991787028807680000000000000000`|
|`p1s_mem_r64_ab5`|`1711302784000000000000000*30011`=`51357907850624000000000000000`|m64/5r=5952|`305682267526914048000000000000000`|
|`p1s_mem_r8_ab5`|`5865126912000000000000000*30011`=`176018323756032000000000000000`|m8/5r=744|`130957632874487808000000000000000`|
|`p1s_mem_w256_ab13`|`120000000000000000*30011`=`3601320000000000000000`|m256/13w=6307838|`22716543146160000000000000000`|
|`p1s_mem_w256_ab4`|`9600000000000000000*30011`=`288105600000000000000000`|m256/4w=12318|`3548884780800000000000000000`|
|`p1s_mem_w256_ab5`|`5306112000000000000000*30011`=`159241727232000000000000000`|m256/5w=24638|`3923397675542016000000000000000`|
|`p1s_mem_w32_ab5`|`640000000000000000*30011`=`19207040000000000000000`|m32/5w=3134|`60194863360000000000000000`|
|`p1s_mem_w64_ab5`|`26752000000000000000*30011`=`802854272000000000000000`|m64/5w=6206|`4982513612032000000000000000`|
|`p1s_mem_w8_ab5`|`11730253844000000000000000*30011`=`352036648112284000000000000000`|m8/5w=830|`292190417933195720000000000000000`|

### B.4 Phase-2 Super-Macro Categories (`p2s_*`, 26 rows)
Sources: Table SC-1 recon branches; Banks `B0..B8`. `N_P2_SUP = 1`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2s_int32_add`|`(436188e18*7496+436188e18*84+4364e18*75497536+2183e18*80+438e18*75498304+10906e18*715980808+684e18*1324+687e18*2211384072)`=`9693554439064000000000000000000`|i32.add=154|`1492807383615856000000000000000000`|
|`p2s_int32_and`|`(436188e18*7296+436188e18*1657+4364e18*171970240+2183e18*1655+438e18*171971584+10906e18*1289912388+684e18*2451+687e18*4636678384)`=`18082894715001000000000000000000`|i32.and=32|`578652630880032000000000000000000`|
|`p2s_int32_equal`|`(436188e18*7296+436188e18*34+4364e18*58720768+2183e18*34+438e18*58721024+10906e18*219496704+684e18*292+687e18*656908055)`=`3130301659663000000000000000000`|i32.equal=63|`197209004558769000000000000000000`|
|`p2s_int32_or`|`(436188e18*7296+436188e18*640+4364e18*50332928+2183e18*640+438e18*50332928+10906e18*398098432+684e18*516+687e18*1246278464)`=`5443016862448000000000000000000`|i32.or=32|`174176539598336000000000000000000`|
|`p2s_int32_select`|`(436188e18*7296+436188e18*423+4364e18*25167168+2183e18*423+438e18*25167616+10906e18*455606528+684e18*1543+687e18*1039626387)`=`5807289973190000000000000000000`|i32.select=96|`557499837426240000000000000000000`|
|`p2s_int32_subtract`|`(436188e18*42+4364e18*50331648+2183e18*30+438e18*50333440+10906e18*550830080+684e18*786+687e18*1313317244)`=`7151314080710000000000000000000`|i32.subtract=154|`1101302368429340000000000000000000`|
|`p2s_int32_ucompare`|`(436188e18*11000+436188e18*74+4364e18*25165894+2183e18*74+438e18*25166154+10906e18*396787724+684e18*40+687e18*830874440)`=`5023854929906000000000000000000`|i32.unsigned_compare=125|`627981866238250000000000000000000`|
|`p2s_int32_xor`|`(436188e18*7296+436188e18*798+4364e18*41944448+2183e18*792+438e18*41945856+10906e18*522158080+684e18*526+687e18*965093128)`=`6562625449808000000000000000000`|i32.xor=32|`210004014393856000000000000000000`|
|`p2s_int64_add`|`(436188e18*1+436188e18*1+4364e18*1+2183e18*1+438e18*1+10906e18*41943041+684e18*1+687e18*1+455333e18*1)`=`457432141211000000000000000000`|i64.add=314|`143633692340254000000000000000000`|
|`p2s_int64_and`|`(4364e18*800+2183e18*256+438e18*800+10906e18*41943040+687e18*2)`=`457435196062000000000000000000`|i64.and=64|`29275852547968000000000000000000`|
|`p2s_int64_equal`|`(4364e18*4194369+2183e18*32+438e18*4194369)`=`20141429794000000000000000000`|i64.equal=127|`2557961583838000000000000000000`|
|`p2s_int64_or`|`(4364e18*896+2183e18*352+438e18*896+10906e18*43778048)`=`477448462496000000000000000000`|i64.or=64|`30556701599744000000000000000000`|
|`p2s_int64_select`|`(4364e18*512+2183e18*256+438e18*512+455333e18*1)`=`3472805000000000000000000`|i64.select=192|`666778560000000000000000000`|
|`p2s_int64_ucompare`|`(436188e18*1+436188e18*2+4364e18*2+2183e18*6+438e18*4+10906e18*4+684e18*3+687e18*2+455333e18*1)`=`1834525000000000000000000`|i64.unsigned_compare=253|`464134825000000000000000000`|
|`p2s_mem_r256_ab13`|`(687e18*472)`=`324264000000000000000000`|m256/13r=6290688|`2039843653632000000000000000000`|
|`p2s_mem_r256_ab4`|`(10906e18*64+684e18*1)`=`698668000000000000000000`|m256/4r=11520|`8048655360000000000000000000`|
|`p2s_mem_r256_ab5`|`(436188e18*64+436188e18*1+4364e18*128+2183e18*1+438e18*128)`=`28969059000000000000000000`|m256/5r=23808|`689695356672000000000000000000`|
|`p2s_mem_r32_ab5`|`(687e18*207692544)`=`142684777728000000000000000000`|m32/5r=2976|`424629898518528000000000000000000`|
|`p2s_mem_r64_ab5`|`(4364e18*4194368+438e18*4194368+687e18*32)`=`20141377120000000000000000000`|m64/5r=5952|`119881476618240000000000000000000`|
|`p2s_mem_r8_ab5`|`(4364e18*4194304+438e18*4194304+687e18*207692544)`=`162825825536000000000000000000`|m8/5r=744|`121142414198784000000000000000000`|
|`p2s_mem_w256_ab13`|`(687e18*6)`=`4122000000000000000000`|m256/13w=6307838|`26000908236000000000000000000`|
|`p2s_mem_w256_ab4`|`(10906e18*32)`=`348992000000000000000000`|m256/4w=12318|`4298883456000000000000000000`|
|`p2s_mem_w256_ab5`|`(436188e18*32+4364e18*64+438e18*64)`=`14265344000000000000000000`|m256/5w=24638|`351469545472000000000000000000`|
|`p2s_mem_w32_ab5`|`(687e18*32)`=`21984000000000000000000`|m32/5w=3134|`68897856000000000000000000`|
|`p2s_mem_w64_ab5`|`(4364e18*64+438e18*64+687e18*32)`=`329312000000000000000000`|m64/5w=6206|`2043710272000000000000000000`|
|`p2s_mem_w8_ab5`|`(4364e18*8388608+438e18*8388608+687e18*415385089)`=`325651651759000000000000000000`|m8/5w=830|`270290870959970000000000000000000`|

### B.5 One-Time P1 Tape, `b8_buf[8]` & Output Store Categories (11 rows)
Sources: Table SC-1 (`p1_ef_reset` (L1129-L1136), `p1_ef_insert_core` (L1138-L1181), `w1_run_outer_128x512` (L3069-L3148), `w1_flush_b8_v49` (L3023-L3066), `emit_pair_out` (L2224-L2227)); Banks `B5..B9`, `B11`, `B13`, `B15`, `B16`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p1_ef_mem_r256_ab13`|`(10*2118191328+3*131072+3)`=`21182306499`|m256/13r=6290688|`133251281305581312`|
|`p1_ef_mem_w256_ab13`|`(5*2118191328+5*65088)`=`10591282080`|m256/13w=6307838|`66808091572943040`|
|`p1_b8buf_r32_ab3`|`0 (scalar 8-arg shift-reg flush in w1_flush_b8_v49)`=`0`|m32/3r=672|`0`|
|`p1_b8buf_w32_ab3`|`(4525790330880*597098082797944832)`=`2702340729713924377401266012160`|m32/3w=782|`2113230450636288863127790021509120`|
|`p1_ef_u_r32_ab12`|`(2*19*131072*288)`=`1434451968`|m32/12r=393120|`563911757660160`|
|`p1_ef_u_w32_ab12`|`(2304*19+19*131072*297)`=`739683072`|m32/12w=401406|`296913223199232`|
|`p1_ef_tmp_r32_ab9`|`(6*131072*288)`=`226492416`|m32/9r=49056|`11110811959296`|
|`p1_ef_tmp_w32_ab9`|`(4*131072*288)`=`150994944`|m32/9w=50174|`7576020320256`|
|`p1_ef_ci_off_r16_ab9`|`(131072*257)`=`33685504`|m16/9r=24528|`826238042112`|
|`p1_ef_ci_off_w16_ab9`|`(257+65088*257)`=`16727873`|m16/9w=25598|`428200093054`|
|`p1_out_m0m1_w8_ab7`|`(256*256*1*687000000000000000000)`=`45023232000000000000000000`|m8/7w=3326|`149747269632000000000000000000`|

### B.6 Phase-2 Per-Macro Categories (`p2_*`, 12 rows)
Sources: Table SC-1 (`run_subwindow_p2` (L4043-L4062), `run_sw_batch_p2` (L3976-L4041), `r40_v51_bfly_partition_k8` (L3875-L3899)). Hot `C=256` and `OrOffCompact` loop ops are priced directly in `DC-5`/`DC-6`/`DC-7`/`DC-8`/`DC-10`, leaving only subwindow/batch shell ops in `B.6`. `R40_G_MACRO = 14819764224000`, `K_MACRO = 35184372088832`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2_int32_add`|`47241246046686424*14819764224000+3445650096128`=`700104128059864903587345072128`|i32.add=154|`107816035721219195152451141107712`|
|`p2_int32_and`|`3166593487994880*14819764224000+0`=`46928168885337896119173120000`|i32.and=32|`1501701404330812675813539840000`|
|`p2_int32_equal`|`1688849860263936*14819764224000+0`=`25028356738846877930225664000`|i32.equal=63|`1576786474547353309604216832000`|
|`p2_int32_or`|`7388718138654720*14819764224000+0`=`109499060732455090944737280000`|i32.or=32|`3503969943438562910231592960000`|
|`p2_int32_select`|`2251799813685248*14819764224000+0`=`33371142318462503906967552000`|i32.select=96|`3203629662572400375068884992000`|
|`p2_int32_subtract`|`32228884833370112*14819764224000+0`=`477624474432994587168473088000`|i32.subtract=154|`73554169062681166423944855552000`|
|`p2_int32_ucompare`|`4222124650659840*14819764224000+0`=`62570891847117194825564160000`|i32.unsigned_compare=125|`7821361480889649353195520000000`|
|`p2_int32_xor`|`8444249301319680*14819764224000+0`=`125141783694234389651128320000`|i32.xor=32|`4004537078215500468836106240000`|
|`p2_int64_add`|`1701018527910208*14819764224000+1133146554368`=`25208693524284847135945146368`|i64.add=314|`7915529766625442000686775959552`|
|`p2_int64_and`|`105553116266498*14819764224000+0`=`1564272296177959510167552000`|i64.and=64|`100113426955389408650723328000`|
|`p2_int64_equal`|`3*14819764224000+0`=`44459292672000`|i64.equal=127|`5646330169344000`|
|`p2_int64_ucompare`|`6200184817856837*14819764224000+5424059006976`=`91885277145862714750458494976`|i64.unsigned_compare=253|`23246975117903266831865999228928`|

### B.7 Phase-2 Confirm Categories (`p2s_g1_*`, 10 rows, syntactic `P2S_R5` cap)
Sources: Table SC-1 (`confirm_full_collision` (L2237-L2266), `confirm_emit_if_match` (L2228-L2234)). Multiplier: `N_P2_SUP * P2S_R5 = 687000000000000000000`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2s_g1_int32_add`|`(310970*256*1*687000000000000000000)`=`54690915840000000000000000000`|i32.add=154|`8422401039360000000000000000000`|
|`p2s_g1_int32_and`|`(1857504*256*1*687000000000000000000)`=`326682943488000000000000000000`|i32.and=32|`10453854191616000000000000000000`|
|`p2s_g1_int32_equal`|`(1500*256*1*687000000000000000000)`=`263808000000000000000000000`|i32.equal=63|`16619904000000000000000000000`|
|`p2s_g1_int32_or`|`(797792*256*1*687000000000000000000)`=`140309274624000000000000000000`|i32.or=32|`4489896787968000000000000000000`|
|`p2s_g1_int32_select`|`(828*256*1*687000000000000000000)`=`145622016000000000000000000`|i32.select=96|`13979713536000000000000000000`|
|`p2s_g1_int32_subtract`|`(400*256*1*687000000000000000000)`=`70348800000000000000000000`|i32.subtract=154|`10833715200000000000000000000`|
|`p2s_g1_int32_ucompare`|`(65908*256*1*687000000000000000000)`=`11591371776000000000000000000`|i32.unsigned_compare=125|`1448921472000000000000000000000`|
|`p2s_g1_int32_xor`|`(13147008*256*1*687000000000000000000)`=`2312190590976000000000000000000`|i32.xor=32|`73990098911232000000000000000000`|
|`p2s_g1_int64_and`|`(2*256*1*687000000000000000000)`=`351744000000000000000000`|i64.and=64|`22511616000000000000000000`|
|`p2s_g1_int64_or`|`(1*256*1*687000000000000000000)`=`175872000000000000000000`|i64.or=64|`11255808000000000000000000`|

### B.8 Phase-2 Addressed-Memory Read Categories (2 rows)
Sources: Table SC-1 (`check_hit_v50` (L3925-L3972), `reconstruct_and_confirm_core` (L3901-L3906)); Banks `B5..B7` (`g_bkt_d`, `g_bkt_lo_bp`, `g_bkt_ci_off` are compile-time fixed-address `wi=p*9+tw` in `DC-8`). (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2_mem_r256_ab13`|`1*192400000000000000000000000+4*1*64960000000000000`=`192400000259840000000000000`|m256/13r=6290688|`1210328372834572369920000000000000`|
|`p2_mem_r32_ab5`|`1125899906842624*14819764224000+0`=`16685571159231251953483776000`|m32/5r=2976|`49656259769872205813567717376000`|


## Appendix C: Complete Per-Function, Per-Primitive Decomposition Tables (`DC-1..DC-16` & `TC`)
Every `direct_gate_components` entry cites its own `### DC-k:` heading directly followed by a multi-row decomposition table whose integer products sum exactly to the ledger literal.

### DC-1: `p1_bool_kreyvium`
Exact 32-bit state op count of `bitrev32_c` (x7), init masks/ORs inside `krey32_init_val`, and `krey32_step` (`P1_MULT = 597098082797944832`).
|Sub-step / Primitive|and/or|xor|g/unit|Units/win|Subtotal (g/win)|
|---|---:|---:|---:|---:|---:|
|`bitrev32_c` x7 (`8 AND32 + 5 OR32` ea; full `caps-v7`)|56a+35o|0|416|8388608*7|24427626496|
|`krey32_init_val` masks/ORs (`rk2&,rv2&,c0|,c1|`)|2a+2o|0|128|8388608*1|1073741824|
|`krey32_init_val` (36 rounds, `z` unused)|96a|352|448|8388608*36|135291469824|
|`krey32_step` output (4 calls/o)|96*and1+0|416*xor1+0|512|549755813888*4|1125899906842624|
|**Exact Total (`p1_bool_kreyvium`)**|-|-|1126060699680768|597098082797944832|672368684893498900915548875390976|

### DC-2: `p1_bool_eq13_bs`
Every unit of `w1_run_outer_128x512` is bounded by 33 per-block (`2^32`-o) `ring128+32` caps `P1_W1_CAP_*_HI` (`HI_4096*4096==HI_4095*4095`) + syntactic chk/upd split + `g_w1_cur_leaf` 8-word scalar copy (`8*sel32(96)=768 g * CAP_EQ12_WIN=1,200,000`) + `NORET`/post-stop overshoot (`### DC-9b`, `<=128` blks/win). `Bank B17` (`g_scr.p1.fc`) 18 flat named slots map 1-to-1 to `(q7,pi,m4_0,br14,mc17)` (0 hash-data dependence, 0 `ctx->pb`/`g_w1_cur_pb`/`pb25`; `mc17` `sel1` counterfactual: `102.876978069476`).
|Function / Unit|Cap / Syntactic Basis|g/win|Win Mult|Subtotal (g)|
|---|---:|---:|---:|---:|
|`w1_build_oc`|exact 1/o strashed 1b=14069|7734514545590272|597098082797944832|4618263806544768878740889931874304|
|`w1_make_p_blk_0`+9 `delta` caps|pb0=1/o + 9x P1_W1_CAP_PB_*_HI*128*4096 (==HI_4095*128*4095)|23137197796884480|597098082797944832|13815176445836555992553116517007360|
|`b=0..11` (chk/upd split)|8x P1_W1_CAP_LO_B*_HI + b4/6/9 syntactic|4052407530029056|597098082797944832|2419684766896304387615162045038592|
|`b=12` (chk/upd split)|4*B11 chk + B13/2 upd|2350469637734400|597098082797944832|1403460914365990165623876668620800|
|`b=13..31` (chk/upd split)|15x P1_W1_CAP_B*_HI + syntactic fanout|46581937198663680|597098082797944832|27813985394336352343284000762101760|
|`eq12_bw6_u8` `b=0..5`|branchless 8-lane=1906 * CAP_F13_WIN|2144250000000000|597098082797944832|1280327564039493206016000000000000|
|`pk4` `b=6..11` (`+663 pack8->s4`)|14163 * CAP_PK6_WIN|1444626000000000|597098082797944832|862583414960063850872832000000000|
|`pk4` `b=12..31` (`CAP_PK12`)|22223 * CAP_PK12_WIN|106670400000000|597098082797944832|63692691331289894407372800000000|
|`w1_eq12_check_full` (`s.ovf` cap)|229200 * CAP_PK4_OVF_WIN|4584000000000|597098082797944832|2737097611545779109888000000000|
|`w1_on_eq12_cb` setup (`CAP_EQ12`)|6175 * CAP_EQ12_WIN|7410000000|597098082797944832|4424496793532771205120000000|
|`extract_f12_bitslice_direct` `P1`|32*bw(4032)+7296*add1(47)|471936|30011*165000000000000000000|2336939763840000000000000000000|
|`extract_f12_bitslice_direct` `P2`|32*bw(4032)+7296*add1(47)|471936|1*436188000000000000000000|205852819968000000000000000000|
|`NORET`/post-stop overshoot (`DC-9b`, `<=128` blks/win)|`163243 g/blk` x `128`|20895104|597098082797944832|12476426538263668250902528|
|`g_w1_cur_leaf` 8w scalar copy (`8*sel32=768`)|CAP_EQ12_WIN=1200000|921600000|597098082797944832|550285593106585957171200000|
|**Exact Total (`p1_bool_eq13_bs`)**|14 program-capped rows (incl. `g_w1_cur_leaf` + `DC-9b`)|<=152537 g/o + pk4/eq12 + leaf + `NORET`|597098082797944832|52282459875764985675843969266745344|

### DC-3: `p1_bool_p1_caps_inc`
Phase-1 loop counters and 33 **`ring128+32`** `B_det` guards (`static struct { u64 r0a[33], r0b[33]; u32 r1[33], hi[33]; } g_w1c`, `792 B`, compile-time enum indices `W1C_<nm>` = `0` mux / `0` pointer at every `W1_CAP_STEP_NORET`; `P1_MULT = 597098082797944832`). Exact `128*32 = 4096` tick cycle (`HI_4096*4096==HI_4095*4095`). Cost per `4096`-tick cycle: `r0` (`128b` `fixed_rotate=0` + `3 g` ctrl/tick = `12,288 g`) + `r1` (`32 x (3 + sel32=96) = 3,168 g`) + `w1_cap_slow_val` (`1,057 g`, `uframe(3,64,32)=681` matching `v8c` convention) = **`16,513 g/4096 = 4.0315 g/ev`**. Sensitivities on final `v9`: `ring64x64 (25,825 g/4096) -> 102.853992709270`; `r0a+r0b=6g/tick (+12,288) -> 102.854981238316`; `uf(34,64,32) (+9,021) -> 102.853896012304`; per-tick `sel32 (406,657 g/4096) -> 102.975290714477`. `w1_caps_reset_blk` (`for i<33`) bumped to `1,233,144 g` (`33 * (2*write_cap(6,64) + 2*write_cap(6,32))`, covering even non-unrolled `ab=6` writes).
|Counter / Guard|Primitive g|Calls/win|Gates/win|Win Mult|Subtotal (g)|
|---|---:|---:|---:|---:|---:|
|outer `idx`+`pair` `add`|30|549755813888|16492674416640|597098082797944832|9847744274386457201096502804480|
|Kreyvium init `add`|2*add15=30|8388608|251658240|597098082797944832|150264652624305072038215680|
|33x `ring128+32` `r0a/r0b` (`4096*3 g`) + `r1` (`32*(3+sel32=96) g`)|15456 g/4096|215644141440|3332995850096640|597098082797944832|1990125432066210072306540588564480|
|33x `w1_cap_slow_val(hi,cap)` (`r1&1`, add+ucmp+1b_OR+sel32+uframe(3,64,32)=681)|1057 g/4096|215644141440|227935857502080|597098082797944832|136100063515397518531833165250560|
|`w1_caps_reset_blk` (`for i<33` init of `g_w1c.{r0a,r0b,r1,hi}[33]`, conservative `ab=6` write cap `33*37368`)|1233144|1|1233144|597098082797944832|736307918213788881911808|
|`g_win_f13/f12` caps|567/279|(cap row)|637876395000000|597098082797944832|380874772516564562845040640000000|
|`g_win_pk6/pk12/eq12` caps|567|(cap row)|60556280400000|597098082797944832|36158038928214763790322892800000|
|`g_win_pk4_ovf` cap|567|(cap row)|11340000000|597098082797944832|6771092258928694394880000000|
|`NORET`/post-stop `W1_CAP_*` steps (`DC-9b`, `7*128*10626`)|10626|896|9520896|597098082797944832|5684908748118621759209472|
|**Exact Total (`p1_bool_p1_caps_inc`)**|-|-|**4275868659827640**|597098082797944832|2553112979078901594006711348756480|

### DC-4: `p2_bool_a3a_q6_32b`
**Table DC-4a** exact 2-input DAG + `caps-v7` op count of `MODE=3` `r40_v10_*` (`W=27` pure modular-add selective-preadd Wallace, `247,819 g/sub3`, Appendix E; verified bit-exact `256x8=2,048` evals). Sensitivities on final `v9`: `8l_opt_wall (+192) -> 102.851657213276`; `plain Wallace (+2,527) -> 102.860892492244`; `1-lane unshared (+3,813) -> 102.865953683952`. Total batch mult = `R40_G_MACRO*K_MACRO*4 + P2S_G1_CAP = 2085696394968866494185472000`.
|Fn|g/call|Calls/batch|Subtotal/batch (g)|
|---|---:|---:|---:|
|`r40_v10_hoist_batch`|1209|1|1209|
|`r40_v10_lin_bl8`|1067|92|98164|
|`bl_st0_r16_init`|1398|92|128616|
|`r40_v10_r16_k0`|801|92|73692|
|`r40_v10_r16_k1`|686|184|126224|
|`r40_v10_r16_k2`|549|368|202032|
|`r40_v10_hoist_sub3` (exact DAG)|1271|736|935456|
|`r40_v10_lin_qlo3_wp`|200|736|147200|
|`r40_v10_sflip_w26`|548|736|403328|
|`r40_v10_r16_k3_k5st`|408|1472|600576|
|`r40_v10_r16_k4`|301|736|221536|
|`r40_v10_r16_k5_1b`|172|2944|506368|
|`r40_v10_eval_8lane` (exact 2-input DAG, W=27)|247819|736|182394784|
|**Exact Total (`p2_bool_a3a_q6_32b`)**|185839185 g/b|2085696394968866494185472000|387604118198452249653235355320320000|

### DC-5: `p2_bool_ce_w_4b`
Exact 2-input Boolean DAG (`Butterfly-OrOffCompact k=8 nw=2`, 23 active/9 zero rows, `R40_V51_N_GROUPS=23`). **`v51_transpose_32x32` is a data-independent fixed-bit-position 32x32 permutation (`b[r][c]=a[c][r]`, zero data-dependent control), priced at `0 g/call` under the authoritative `collision-gates-v3` free fixed-wiring/permutation clause.** Bracketed sensitivities on final `v9` `B_total`: algebraic `x^x=0` `2,304 g/call -> 102.853577058916` (`+0.002682 b`); per-XOR non-zero-operand `2,608 g/call -> 102.853930544988` (`+0.003035 b`); conservative no-cancel/no-swap `2,816 g/call -> 102.854172353986` (`+0.003277 b`). Total batch mult = `2085696394968866494185472000`.
|Level (`128 pairs x 64b`, 128x incl.)|prep g/b|key_sw g/b|Batches tot|Subtotal (g)|
|---|---:|---:|---:|---:|
|`BFLY` S0 (128x64, kb=27)|446976|2654208|2085696394968866494185472000|6468128288935129269904078798848000|
|`BFLY` S1 (128x64, kb=26)|446976|2555904|2085696394968866494185472000|6263095990524109818059670159360000|
|`BFLY` S2 (128x64, kb=25)|446976|2457600|2085696394968866494185472000|6058063692113090366215261519872000|
|`BFLY` S3 (128x64, kb=24)|446976|2359296|2085696394968866494185472000|5853031393702070914370852880384000|
|`BFLY` S4 (128x64, kb=23)|446976|2260992|2085696394968866494185472000|5647999095291051462526444240896000|
|`BFLY` S5 (128x64, kb=22)|446976|2162688|2085696394968866494185472000|5442966796880032010682035601408000|
|`BFLY` S6 (128x64, kb=21)|446976|2064384|2085696394968866494185472000|5237934498469012558837626961920000|
|`BFLY` S7 (128x64, kb=20)|446976|1966080|2085696394968866494185472000|5032902200057993106993218322432000|
|`v51_transpose_32x32` (216x0, `v3` free fixed permutation)|0|0|2085696394968866494185472000|0|
|`v51_bfly_oc_split_nw2+cswap` uframe|1536|0|2085696394968866494185472000|3203629662672178935068884992000|
|**Exact Total (`p2_bool_ce_w_4b`)**|3577344|18481152|2085696394968866494185472000|46007325585635161686524257370112000|

### DC-6: `p2_bool_oe_ctrl15`
Exact `R40_G_MACRO`-fixed (`check_hit_v50` `P2S_A32_HIT`) vs `MAC`-variable (`TOT_BATCH_V9`, `MAC_V9*K_MAC*4`) decomposition (zero naive `q*MAC` scaling!).
|Loop|Iters/unit|g/it|Units|Sub|
|---|---:|---:|---:|---:|
|LFSR15 `bl` (92, incl. g1 restore)|92|30|2085696394968866494185472000|5756522050114071523951902720000|
|`OrOffCompact` nw=2 s4/s5/s6 (incl. g1 restore)|L0..L7|1222656|2085696394968866494185472000|2550089211487054432314832453632000|
|`p=0..255` loop|256|71|2085696394903906494185472000|37909617673773404438315139072000|
|`check_hit_v50` 15b|100|127|5973000000000000000000000000|75857100000000000000000000000000|
|**Tot**|-|-|-|2669612451210941908277099495424000|

### DC-7: `p2_bool_adj_a32`
Exact `R40_G_MACRO`-fixed (`draw_t_bp13`, `a38_eval_one`, `n_a38` via `P2S_A32_HIT`) vs `MAC`-variable (`m0`, `ST1`, `ST2` via `MAC_V9*K_MAC*4`) decomposition (zero naive `q*MAC` scaling!).
|Sub-component|Count/unit|g/unit|Units tot|Subtotal (g)|
|---|---:|---:|---:|---:|
|`m0[1..8]` init at `h=0`|2048|64|2085696394903906494185472000|273376397872844832005878185984000|
|`ST1` (`3b`, `ST1_CAP`)|6720|275|2085696394903906494185472000|3854366937782419201254752256000000|
|`ST2` (`8b`, `ST2_CAP`)|1100|595|2085696394903906494185472000|1365088290464606800444391424000000|
|`draw_t_bp13[184]`+cap*800|1|161704|5973000000000000000000000000|965857992000000000000000000000000|
|`a38_eval_one` (exact standalone DAG `32123 g`)|11|49948|5973000000000000000000000000|3281733444000000000000000000000000|
|`n_a38` ctrl + hit glue (+96g W27 k32)|1|2360|5973000000000000000000000000|14096280000000000000000000000000|
|**Exact Total (`p2_bool_adj_a32`)**|-|-|-|9754519342119870833705021865984000|

### DC-8: `p2_bool_ef_decode`
100% compile-time fixed-address 19-plane `u32` delta-3 tape (`w_leaf=1`, `tick_base=53 g`, disjoint-wire `lo16=0 g`, literal `int32_or` sens `102.863565271340`, 1-hot prefix-OR `sw_lv=21 g`, `cur_nz=31 g`). `Batches = MAC_V9*K_MAC*4 = 2085696394903906494185472000`.
|Sub (fixed `p=0..255, tw=0..8, bi=0..31`)|Steps/b|g/step|Batches|Sub|
|---|---:|---:|---:|---:|
|fixed `u32` load (19 planes x 2304w)|43776|32|2085696394903906494185472000|2921710252266029142062823112704000|
|tick base (exact DAG incl. 8b `h` mux)|73728|53|2085696394903906494185472000|8150033861584186554175243419648000|
|`lo16[b]=lb[b][0]` disjoint 1-bit wire bundle (`0 g/tick`, `v3` free wiring)|73728|0|2085696394903906494185472000|0|
|`d!=0` `lv==sw_lv` (`<=255/bkt` x `32 g`, `w_leaf=1`)|256|8160|2085696394903906494185472000|4356936341098464510093683589120000|
|`d!=0` `lv>sw_lv` (`<=247/bkt` x `64 g`, `w_leaf=1`)|256|15808|2085696394903906494185472000|8440496284324084188181488992256000|
|`d!=0` `cur_nz` (31 g) + 1-hot prefix-OR `sw_lv` (21 g)|256|13260|2085696394903906494185472000|7080021554285004828902235832320000|
|fixed `g_bkt_ci_off[p]` `u16`|256|48|2085696394903906494185472000|25629037300579203000551079936000|
|`p` offset advance|256|103|2085696394903906494185472000|54995642540826206438682525696000|
|**Tot**|-|-|-|31029822973399174632854708551680000|

### DC-15: `p2_bool_ef_peek_mux32`
DELETED (`DC-15 = 0 g`).
|Sub|g/call|Calls/batch|Batches|Sub|
|---|---:|---:|---:|---:|
|`deleted`|0|0|2085696394968866494185472000|0|
|**Tot**|0|0|2085696394968866494185472000|0|
### DC-9: `p1_ctrl_wb_frame_direct`
P1 Class-77 `dc/wb/frame` (`P1_MULT=597098082797944832`, `N_P1_SUP=30011`), including ALL new `v9` `COLD_NOINLINE` `uframe` rows (`w1_dfs_b15` `K=1` `uf(1,128,0)=3 g`, `w1_dfs_b18` `K=1` `uf(1,128,0)=3 g`; `w1_fl_pi`, `w1_delta_p_blk_p`, and `w1_delta_p_blk_m_hi` are `ALWAYS_INLINE` = `0` `uframe`; `w1_oc_side`, `cc_qr`, `eq12_sh`, `ext13_*`, `s3w6_rot_p`, `f6w8_*`, `cf_r15_b`/`cf_r16`, `p12_wrec`/`p12_do_s3`, `bw_t12`, `sel8`/`upd8`/`rd/wr_r11_10`/`rd/wr_s3`, `bw_ext_do`). `g_w1_cur_pb` and `ctx->pb` eliminated (`w1_pb_leaf_t g_w1_cur_leaf` billed in `DC-2`). `w1_pb_fill_v49` follows the `K=1` (`uf(1,512,0)=3 g`) convention matching live `dd2bc4f3`. Rejected-alternative counterfactuals (128x per-win): `w1_delta_p_blk_p` `K=2` -> 102.852605310279 (`+0.001710 b`), `w1_pb_m_hi_wrap` `K=2` -> 102.852915898148 (`+0.002021 b`), unified `K=8` `Wa=448` delta helper (rejected) -> 103.221591815452 (`+0.370697 b`). Plus `NORET`/post-stop overshoot (`### DC-9b`, `77310 g/blk`).
|Row|Cnt|g/i|Mult|Sub|
|---|---:|---:|---:|---:|
|wd:phase1_run_window: 2^39 loop/stop (dc)|549755813888|70|1791294248393834496|68934209920705200407675519631360|
|wd:w1_on_b11_hit: LFSR12/4-pi (dc)|17819762688000|4|1791294248393834496|127681753643029823524272340992000|
|wd:krey32_init_val+half dispatch (dc)|8388608|3|1791294248393834496|45079395787291521611464704|
|wd:phase1_run_window: 128 sub/blk (dc)|128|12|1791294248393834496|2751427965532929785856|
|wd:phase1_run_window: ChaCha20 pairs (dc)|4194304|10|1791294248393834496|75132326312152536019107840|
|wd:krey32_init_val: 36-rnd ctrl (dc)|8388608|20|1791294248393834496|300529305248610144076431360|
|wd:w1_on_eq12_cb: eq12 guards (dc)|1200000|8|1791294248393834496|17196424784580811161600000|
|wd:close_f12_inner: f12 guards (dc)|5000000|12|1791294248393834496|107477654903630069760000000|
|ww:phase1_run_window: state+coins|549755813888|152|1791294248393834496|149685712970674149456666842628096|
|ww:w1_on_b11_hit: LFSR12+flags|17819762688000|8|1791294248393834496|255363507286059647048544681984000|
|ww:krey32_init_val: half state|8388608|18|1791294248393834496|270476374723749129668788224|
|ww:phase1_run_window: ChaCha20 wb|4194304|32|1791294248393834496|240423444198888115261145088|
|ww:krey32_init_val: 18w state|8388608|64|1791294248393834496|961693776795552461044580352|
|ww:w1_on_eq12_cb: g_surv_f12|1200000|48|1791294248393834496|103178548707484866969600000|
|ww:close_f12_inner: g_surv/f12|5000000|64|1791294248393834496|573214159486027038720000000|
|wf:krey32_init_val (1,256,576)|8388608|1731|597098082797944832|8670270456422402656605044736|
|wf:chacha20_ctr_block (1,128,512)|4194304|1539|597098082797944832|3854288339813425097780232192|
|wf:w1_run_outer_128x512 (1,64,0)|549755813888|3|597098082797944832|984774427438645720109650280448|
|wf:w1_flush_b8_v49 (1,448,0, <=2+LO_B8/4, 8 scalar args)|1665235419136|3|597098082797944832|2982926628520013081744775315456|
|wf:w1_dfs_hi_v49 (stackless stackless b=13..31, 0 stk[16]!)|71182437580800|3|597098082797944832|127508691025140174667085827276800|
|wf:w1_build_oc+pb_fill_v49 (1,512,0)|1|90359883890688|597098082797944832|53953713432974704831110542524416|
|wf:w1_on_f13_leaf (1,96,0)|1125000000000|3|597098082797944832|2015206029443063808000000000000|
|wf:w1_on_eq12_cb (1,160,0, CAP_EQ12)|1200000|3|597098082797944832|2149553098072601395200000|
|wf:cold_CH/MAJ/S1/S0/ds0 (f12)|5000000|177843|597098082797944832|530948571695174513786880000000|
|wf:close_f12_inner (1,96,32)|5000000|99|597098082797944832|295563550984982691840000000|
|wf:phase1_run_window (2,160,32)|1|678|597098082797944832|404832500137006596096|
|wf:w1_eq12_check_pk4 (1,160,32)|1125000000000|99|597098082797944832|66501798971621105664000000000000|
|wf:eq12_bw6_u8 b=0..5 (ALWAYS_INLINE, 0 uf)|1|0|597098082797944832|0|
|wf:w1_pk_step_free_4 b6..11 (2x)|204000000000|27|597098082797944832|3288816240051080134656000000000|
|wf:w1_pk_step_fix_4 b6..11 (4x)|408000000000|27|597098082797944832|6577632480102160269312000000000|
|wf:w1_pk_step_free_4 b12..31 (9x)|43200000000|27|597098082797944832|696455203775522852044800000000|
|wf:w1_pk_step_fix_4 b12..31 (11x)|52800000000|27|597098082797944832|851223026836750152499200000000|
|wf:w1_eq12_check_full (1,160,32, P1_CAP_PK4_OVF)|20000000|99|597098082797944832|1182254203939930767360000000|
|wf:w1_eq13_b14..b31 (all 18 P1_SINGLE_INL=0 uframe)|1|0|597098082797944832|0|
|wf:b11 pi=0..3 kf1 loop-mux (u0)|17819762688000|256|597098082797944832|2723877411051302901851143274496000|
|sd:eq12|165000000000000000000|7348|90033|109157809860000000000000000000|
|sd:ext11|400000000000000000|120000000|90033|4321584000000000000000000000000|
|sd:bwe10|120000000000000000|64|90033|691453440000000000000000|
|sd:eq10|8000000000000000|120000000|90033|86431680000000000000000000000|
|sd:s3c|300000000000000000|400000000|90033|10803960000000000000000000000000|
|sd:ch2|20000000000000000|200|90033|360132000000000000000000|
|sd:r5|20000000000000000|1600016320|90033|2881085386771200000000000000000|
|sd:SUP_HL_INC|165000000000000000000|4|90033|59421780000000000000000000|
|sw:eq12|165000000000000000000|14696|90033|218315619720000000000000000000|
|sw:ext11|400000000000000000|240000000|90033|8643168000000000000000000000000|
|sw:bwe10|120000000000000000|128|90033|1382906880000000000000000|
|sw:eq10|8000000000000000|240000000|90033|172863360000000000000000000000|
|sw:s3c|300000000000000000|14081327104|90033|380335236946329600000000000000000|
|sw:ch2|20000000000000000|400|90033|720264000000000000000000|
|sw:r5|20000000000000000|4000051000|90033|7202731833660000000000000000000|
|sw:SUP_HL_INC|165000000000000000000|128|90033|1901496960000000000000000000|
|sf:eq12_run_chunk (4,96,32)|165000000000000000000|1395939|30011|6912431679285000000000000000000|
|sf:extract_lsbeq_fiber ext11|400000000000000000|6870608262|30011|82477529820352800000000000000000|
|sf:bw_step1 bwe10 (1,528,512)|120000000000000000|228009|30011|821133371880000000000000000|
|sf:extract_lsbeq_fiber eq10|8000000000000000|6870608262|30011|1649550596407056000000000000000|
|sf:s3_step_fwd/bwd+scan_ch_s0_all|300000000000000000|16357787817|30011|147274071052796100000000000000000|
|sf:cheq2_exists+f6_step_fwd|20000000000000000|12579|30011|7550167380000000000000000|
|sf:solve_cheq2_f6+verify+sha256 (g/i = 81138120093 + ml/mr[16] 1203264 + cold_sha_4_14/w15/inv4 101302 + g_recon_tmp_rd 34560)|20000000000000000|81139459219|30011|48701526212428180000000000000000|
|uf:krey32_step (COLD_NOINLINE, 1,64,32; L3194+L1204; `*s` in-place ptr-out conv. matching `w1_pb_fill_v49`)|2199325245440|99|597098082797944832|130008075862633002497031977041920|
|uf:bitrev32_c (COLD_NOINLINE, 1,32,32; L1200)|58720256|99|597098082797944832|3471113475621447164082782208|
|uf:k86_w14_from_pm (COLD_NOINLINE, 1,64,32; PB_P00+f12)|2280075840320|99|597098082797944832|134781462376009514959548721397760|
|uf:ds0/ds1/cold_s0/cold_s1 s0/s1 (COLD_NOINLINE, 1,32,32)|500000000|99|597098082797944832|29556355098498269184000000000|
|uf:s0 scan_ch_s0_all (COLD_NOINLINE, 1,32,32; L2148)|4800000000000000000|99|30011|14261227200000000000000000|
|wf/wd/ww:`NORET`/post-stop overshoot (`DC-9b`, `<=128` blks/win)|128|77310|597098082797944832|5908691555981966715125760|
|wf:w1_dfs_b15 (1,128,0, K=1, B15=128*1114204819456)|142618216890368|3|597098082797944832|255471191631900618572700768534528|
|wf:w1_dfs_b18 (1,128,0, K=1, B18=128*1114909290496)|142708389183488|3|597098082797944832|255632716741930957506074848002048|
|wf:w1_oc_side (2,256,320, K=2)|16777216|2694|597098082797944832|26987531611325190938063536128|
|wf:cc_qr (2,256,0, K=2, 80 calls/blk)|335544320|774|597098082797944832|155073121508282834343438581760|
|wf:eq12_sh (3,64,32, K=3, 12 calls/chunk)|1980000000000000000000|681|30011|40466232180000000000000000000|
|wf:ext13_rot (5,96,0, K=5) + ext13_flags (2,64,32, K=2)|408000000000000000|211680|30011|2591913219840000000000000000|
|wf:s3w6_rot_p (5,96,32, K=5)|300000000000000000|36234|30011|326225572200000000000000000|
|wf:f6w8_rot (5,96,0, K=5) + f6w8_fl (2,64,32, K=2)|20000000000000000|99648|30011|59810722560000000000000000|
|wf:cf_r15_b+cf_r16 (2,256,0, K=2) + p12_wrec/do_s3 (1,352,32, K=1)|20000000000000000|3294|30011|1977124680000000000000000|
|wf:bw_t12 (2,352,0, K=2, 16x/eq12)|2640000000000000000000|1062|30011|84141240480000000000000000000|
|wf:sel8/upd8/rd_r11_10/wr_r11_10/rd_s3/wr_s3 (ab=4/5)|165000000000000000000|1374|30011|6803793810000000000000000000|
|wf:bw_ext_do (2,128,64, K=2, 64/ext)|408000000000000000|49536|30011|606542957568000000000000000|
|**Tot**|-|-|-|5069487469234840526487784159707136|

### DC-9b: Complete 33-Site `W1_CAP_*` & `NORET` Post-Stop Overshoot Audit
`r40_v9.c` SHA-256 `e8808526cb666fca94d53135c43353af7e45b84a6aabfff0a2e0df24206ad80a` (`ring128+32`, 33 cap macros, 34 textual call sites because `PB_P00` appears in both `q7=1` and `q7=0` branches). `g_w1_blk_stop` flips `0 -> 1` ONLY in `w1_cap_slow_val` (`c:L395-L397` / `proof.md` L1041-L1043), called via `W1_CAP_STEP_NORET` (`c:L404`). `w1_dfs_b18` returns immediately at `c:L2324`, `w1_dfs_hi_v49` returns immediately at `c:L2332`, `w1_flush_b8_v49` returns via `c:L2486/2489/2500/2501`, and `phase1_run_window` exits `idx/half/pair` at `c:L2547/2541/2537` (`c:L2554`). Conservative per-block worst case (`<=128` blks/win x `P1_MULT`): `DC-2 = 163243 g/blk`, `DC-3 = 7*10626 = 74382 g/blk` (conservative vs `ring128+32` `<=10626`), `DC-9 = 77310 g/blk` (`76982 + 322` extra `dfs_ret` + `6` extra `uf` for `w1_dfs_b15` & `w1_dfs_b18`).
|Cap Macro|`c:L` / `proof:L`|Function / Kind|Max Post-Trigger Work|
|---|---|---|---|
|`B11`|`2409`/`3055`|`w1_flush_b8_v49` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`B13`|`2335`/`2981`|`w1_dfs_hi_v49` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`B15`|`2346`/`2992`|`w1_dfs_hi_v49` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`B16`|`2303`/`2949`|`w1_dfs_b15` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`B17`|`2309`/`2955`|`w1_dfs_b15` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`B18`|`2315`/`2961`|`w1_dfs_b15` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`B19`|`2222`/`2868`|`w1_dfs_b18` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`B20`|`2227`/`2873`|`w1_dfs_b18` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`B21`|`2232`/`2878`|`w1_dfs_b18` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`B22`|`2237`/`2883`|`w1_dfs_b18` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`B24`|`2246`/`2892`|`w1_dfs_b18` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`B25`|`2251`/`2897`|`w1_dfs_b18` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`B27`|`2264`/`2910`|`w1_dfs_b18` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`B28`|`2269`/`2915`|`w1_dfs_b18` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`B29`|`2274`/`2920`|`w1_dfs_b18` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`B30`|`2279`/`2925`|`w1_dfs_b18` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`LO_B1`|`2434`/`3080`|`w1_run_outer_128x512` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`LO_B10`|`2400`/`3046`|`w1_flush_b8_v49` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`LO_B11`|`2404`/`3050`|`w1_flush_b8_v49` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`LO_B2`|`2440`/`3086`|`w1_run_outer_128x512` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`LO_B3`|`2446`/`3092`|`w1_run_outer_128x512` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`LO_B5`|`2458`/`3104`|`w1_run_outer_128x512` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`LO_B7`|`2470`/`3116`|`w1_run_outer_128x512` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`LO_B8`|`2477`/`3123`|`w1_run_outer_128x512` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`PB_M1_H`|`2252`/`2898`|`w1_dfs_b18` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`PB_M1_L`|`2371`/`3017`|`?` `STEP_NORET`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`PB_M2_H`|`2254`/`2900`|`w1_dfs_b18` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`PB_M2_L`|`2318`/`2964`|`w1_dfs_b15` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`PB_P00`|`2384`/`3030`|`w1_flush_b8_v49` `STEP_NORET`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`PB_P00`|`2387`/`3033`|`w1_flush_b8_v49` `STEP_NORET`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`PB_P09_H`|`2253`/`2899`|`w1_dfs_b18` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`PB_P09_L`|`2353`/`2999`|`w1_dfs_hi_v49` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`PB_P2`|`2410`/`3056`|`w1_flush_b8_v49` `STEP_NORET`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|
|`PB_Q7`|`2476`/`3122`|`w1_run_outer_128x512` `VOID`|dom. by `PB_P2` (`<=1 delta_p+1 delta_p2+2 delta_m1l+7 eq+10 dfs_ret+1 reset`)|

### DC-10: `p2_ctrl_wb_frame_direct`
**Table DC-10a** P2 Class-77/78/94 `dc/wb/frame` separating `R40_G_MACRO`-fixed (`P2S_*`, `mult=1` or `3`) from `MAC`-variable (`MAC_V9=14819764224000`) terms; `sx:s0_inv` conservatively scaled to `K_MAC * MAC_V9 = 521424098725976623546368000` (up from `v8c`'s single-`K_MAC` row). `g_recon_tmp` reads at L2207 (`24*1440=34560 g`), `ml/mr[16]` (`1203264 g`), and `cold_sha_4_14`/`cold_inv4_and_fwd4` (L1258, `101302 g`) included.
|Row|Cnt|g/i|Mult|Sub|
|---|---:|---:|---:|---:|
|md:run_subwindow_p2: 15-rnd+setup|35184372088832|17|44459292672000|26592629035024807800864768000|
|md:v10_gen_batch: LFSR15+qlo/gi|140737488355328|13000|44459292672000|81342159401252353273233408000000|
|md:run_sw_batch_p2: p=0..255+caps|140737488355328|1280|44459292672000|8009074156431000937672212480000|
|mw:run_subwindow_p2: b0/st15/swh|35184372088832|4928|44459292672000|7708733875564838402509504512000|
|mw:v10_store_one: draw_k27+t13|140737488355328|78507|44459292672000|491225300624162961417056550912000|
|mw:Bfly-OrOffCompact v_bp/c4/zw/key wb + tape19|140737488355328|351872|44459292672000|2201694485602882157766091210752000|
|mw:LFSR15 15b wb + p=0..255 8b wb|140737488355328|5048|44459292672000|31585786204424759947944787968000|
|mf:run_subwindow_p2 (1,192,32)|35184372088832|259|14819764224000|135048841570027945498509312000|
|mf:sha256_round_val+k40_at+s0_inv|35184372088832|244269|14819764224000|127367743171695583857047764992000|
|mf:run_sw_batch_p2 (1,1056,32)|140737488355328|99|14819764224000|206483943095486742924361728000|
|mf:r40_v51_bfly_partition_k8 (2,32,0)|140737488355328|102|14819764224000|212741032280198462406918144000|
|mf:r40_v10_gen_or_eval (3,1088,32, K_f=3)|140737488355328|6825|14819764224000|14234877895219161822815846400000|
|mf:OrOffCompact v_bp init (256w)|140737488355328|256|14819764224000|533938277095400062511480832000|
|sd:eq12|436188000000000000000000|7348|3|9615328272000000000000000000|
|sd:ext11|4364000000000000000000|120000000|3|1571040000000000000000000000000|
|sd:bwe10|2183000000000000000000|64|3|419136000000000000000000|
|sd:eq10|438000000000000000000|120000000|3|157680000000000000000000000000|
|sd:s3c|10906000000000000000000|400000000|3|13087200000000000000000000000000|
|sd:ch2|684000000000000000000|200|3|410400000000000000000000|
|sd:r5|687000000000000000000|1600016320|3|3297633635520000000000000000000|
|sd:SUP_HL_INC|6166291638064960000000000000|4|3|73995499656779520000000000000|
|sw:eq12|436188000000000000000000|14696|3|19230656544000000000000000000|
|sw:ext11|4364000000000000000000|240000000|3|3142080000000000000000000000000|
|sw:bwe10|2183000000000000000000|128|3|838272000000000000000000|
|sw:eq10|438000000000000000000|240000000|3|315360000000000000000000000000|
|sw:s3c|10906000000000000000000|14081327104|3|460712860188672000000000000000000|
|sw:ch2|684000000000000000000|400|3|820800000000000000000000|
|sw:r5|687000000000000000000|4000051000|3|8244105111000000000000000000000|
|sw:SUP_HL_INC|6166291638064960000000000000|128|3|2367855989016944640000000000000|
|sf:eq12_run_chunk (4,96,32)|436188000000000000000000|1395939|1|608891840532000000000000000000|
|sf:extract_lsbeq_fiber ext11|4364000000000000000000|6870608262|1|29983334455368000000000000000000|
|sf:bw_step1 bwe10 (1,528,512)|2183000000000000000000|228009|1|497743647000000000000000000|
|sf:extract_lsbeq_fiber eq10|438000000000000000000|6870608262|1|3009326418756000000000000000000|
|sf:s3_step_fwd/bwd+scan_ch_s0_all|10906000000000000000000|16357787817|1|178398033932202000000000000000000|
|sf:cheq2_exists+f6_step_fwd|684000000000000000000|12579|1|8604036000000000000000000|
|sf:solve_cheq2_f6+verify+sha256 (g/i = 81138120093 + ml/mr[16] 1203264 + cold_sha_4_14/w15/inv4 101302 + g_recon_tmp_rd 34560)|687000000000000000000|81139459219|1|55742808483453000000000000000000|
|sx:dc: check_hit_v50 x3 (0 ef_scan!)|5973000000000000000000000000|381|1|2275713000000000000000000000000|
|sx:dc: recon+confirm x3|687000000000000000000|192000|1|131904000000000000000000000|
|sx:wb: check_hit_v50 x3 (0 ef_scan!)|5973000000000000000000000000|12132|1|72464436000000000000000000000000|
|sx:wb: confirm_full_collision x3|687000000000000000000|12976128|1|8914599936000000000000000000|
|sx:dc+wb: SUP_HL_INC hit+pair+g1|6165400000064960000000000000|1469|1|9056972600095426240000000000000|
|sx:fr: check_hit+compress40 (eval uf in DC-7)|5973000000000000000000000000|73380|1|438298740000000000000000000000000|
|sx:fr: recon+confirm+emit+c40 (incl. cold_sha_4_14/inv4 101302)|687000000000000000000|2515398175|1|1728078546225000000000000000000|
|sx:mux: p2_mem_r256_ab13 8:1|192400000000000000000000000|672|1|129292800000000000000000000000|
|sx:mux: rd_core_wlo 3x+28b|64960000000000000|2616|1|169935360000000000000|
|sx:varsh: rd_core_wlo 2*varshift32|64960000000000000|978|1|63530880000000000000|
|sx:mul32: rd_core_wlo 2*28u|64960000000000000|11596|1|753276160000000000000|
|sx:s0_inv: P2 body (y>>=1, K_f=1)|521424098725976623546368000|1123|1|585559262869271748242571264000|
|sx:dc: g1_restore gen_batch+bfly|64960000000000000|42072|1|2732997120000000000000|
|sx:wb: g1_restore draw_k/t+bfly+lfsr15|64960000000000000|2588454|1|168145971840000000000000|
|sx:fr: g1_restore gen_or_eval+bfly+v_bp|64960000000000000|7439|1|483237440000000000000|
|uf:s0 run_subwindow_p2 (COLD_NOINLINE, 1,32,32; L4043)|2085696394903906494185472000|99|1|206483943095486742924361728000|
|uf:s0 compress40_reg (COLD_NOINLINE, 1,32,32; L1942)|143892278784000000000000000000|99|1|14245335599616000000000000000000|
|uf:s1 compress40_reg (COLD_NOINLINE, 1,32,32; L1942)|143892278784000000000000000000|99|1|14245335599616000000000000000000|
|uf:k86_w14+ds0/1 verify/confirm (COLD_NOINLINE, 1,64,32)|68700000000000000000000|99|1|6801300000000000000000000|
|**Tot**|-|-|-|4278269526859094813136680353792000|

### DC-11: `top_level_dispatcher`
One-time attack entry, `p1_ef_reset`, worst-case `p1_ef_insert_core` (`M=65088`, `M*(M-1)/2=2118191328`, `WHI=54918`, 2-pass skip7 read), and dispatch.
|Top-Level Sub-item (`dc/wb/add/cmp/uframe`)|Count|g/item|Subtotal (g)|
|---|---:|---:|---:|
|r40_k86_v2_w1_attack: entry|1|dc+wb+uframe=1458|1458|
|p1_ef_reset: g_bkt_d[3]+lo_bp[16]+ci_off[257]|1|dc+wb+uframe=5812356|5812356|
|p1_ef_insert_core: pay slot shifts|2118191328|dc+wb+uframe=933|1976272509024|
|p1_ef_insert_core: bkt 19p rebuild+tmp_ph/lo|37748736|dc+wb+uframe=1044|39409680384|
|p1_ef_insert_core: uframe(2, R40_EF_INS_CAP)|131072|dc+wb+uframe=678|88866816|
|collect+online_p2 dispatch (1x)|1|dc+wb+uframe=3233|3233|
|phase1_collect_routeB_cores: lo loop|532138082797944832|dc+wb+uframe=1934|1029155052131225305088|
|phase1_collect_routeB_cores: 8xu64 reset|30011|dc+wb+uframe=1536|46096896|
|phase2_online_p2: mi 128b loop|14819764224000|dc+wb+uframe=1897|28113092732928000|
|phase2_online_p2: 21xu64 reset|1|dc+wb+uframe=4032|4032|
|phase2_online_p2: sw loop+call|521424098725976623546368000|dc+wb+uframe=684|356654083528568010505715712000|
|rd_core_wlo: 2*varshift32|2118191329|add+xor+cmp=978|2071591119762|
|p1_ef_insert: bkt_set/get_slot varshift32|150994944|add+xor+cmp=489|73836527616|
|wr_core_wlo: 4*varshift32|2118256416|add+xor+cmp=1956|4143309549696|
|rd/wr_core_wlo: 28u mul32|2118256417|add+xor+cmp=23192|49126602823064|
|lane_mux: g_bkt_d/lo_bp 8:1/direct u32 (ab=12, P1)|717225984|mux+and+xor=672|481975861248|
|lane_mux: g_pay_a39 8:1 u32 read (scan+shift)|2118321504|mux+and+xor=672|1423512050688|
|lane_merge: g_pay_a39 8-lane u32 write (shift+final)|2118256416|eq+sel+mux=808|1711551184128|
|lane_mux: g_pay_wlo 8:1 u32 read (shift+pad)|2118191329|mux+and+xor=672|1423424573088|
|lane_merge: g_pay_wlo 8-lane u32 write (shift+final)|2118256416|eq+sel+mux=808|1711551184128|
|lane_mux: g_pay_whi 8:1 u32 read (2x straddle, rd+wr)|8472895490|mux+and+xor=672|5693785769280|
|lane_merge: g_pay_whi 8-lane u32 write (2x straddle)|4236512832|eq+sel+mux=808|3423102368256|
|lane_mux: p1s_mem_r256_ab13 16:1/8:1 read (close_f12_inner)|262809600000000000000000|mux+and+xor=720|189222912000000000000000000|
|lane_merge: p1s_mem_w256_ab13 16/8-lane write (close_f12_inner)|3340800000000000000000|eq+sel+mux=880|2939904000000000000000000|
|phase1_collect_routeB_cores: g_ef_ins_attempts guard (ucmp32+and)|532138082797944832|dc+wb+uframe=126|67049398432541048832|
|**Exact Total (`top_level_dispatcher`)**|-|-|356846247440800647462280979073|

### DC-12: `preprocessing_path_witness_generation`
Exact `caps-v7` primitive census for `preprocess_select_path_and_witness` (L1881-L1906), `bind_preproc_sel` (L1907-L1939), and `r40_v10_s0_inv` (L3308-L3312). `g_pp_gf.r[32]` replaces `r0..r31` with `ALWAYS_INLINE` get/set (`0` `uframe`; array R/W kept billed). `K40[40]` uses pure compile-time loop indices (`0 g` fixed wiring).
|Routine|Calls|g/call|Sub|
|---|---:|---:|---:|
|`preprocess`: sp init+4x did|1|17955|17955|
|`preprocess`: 4x256 ring|1024|10723|10980352|
|`bind`: 2x unpack+rc+sheet|1|29439866|29439866|
|`bind`: 512x dW12 checks|512|65535755|33554306560|
|`bind`: 32x p cube checks|32|59036728|1889175296|
|`r40_v10_s0_inv` (32x)|1|106333|106333|
|top-level/cold uframes|1|534636|534636|
|`uf:k86_w14/s0/s1/bitrev` (COLD_NOINLINE preproc, 1,64,32)|20000|99|1980000|
|**Tot (`preprocessing_path_witness_generation`)**|-|-|**35486540998**|

### DC-13: `p2_out_w_stores_direct`
|Store Item|g/call|Syntactic Bound|Subtotal (g)|
|---|---:|---:|---:|
|`g_r40_found = 1u` mux + store|96|1*687000000000000000000*256|16883712000000000000000000|
|**Exact Total (`p2_out_w_stores_direct`)**|96|175872000000000000000000|16883712000000000000000000|

### DC-14: `p2_bool_dyncursor_barrel`
DELETED (replaced by `OrOffCompact k=8` inside `DC-5`, `r40_v51_bfly_partition_k8` (L3875-L3899); `0 g`).
|Cursor Sub-item|Count/batch|g/item|Batches tot|Subtotal (g)|
|---|---:|---:|---:|---:|
|deleted|0|0|2085696394968866494185472000|0|
|**Exact Total (`p2_bool_dyncursor_barrel`)**|-|0|2085696394968866494185472000|0|

### DC-16: `preprocessing_uniform_derivation_search`
Exact `caps-v7` census for `ud_run_uniform_derive` (L1700-L1753) + `ud_offline_search_ref` (L1769-L1877), plus `ud_sign3`/`ud_gf_load`/`ud_gf_rank` `uframe` (`+110982074940` g, conservatively added on top of `g_pp_gf.r[32]` array R/W billed in `DC-16-MEM`).
|Item|Iters|g/iter|Sub|
|---|---:|---:|---:|
|runtime `ud_run_derive`|1|159251711|159251711|
|(1) `w16_ref` (`2^26`)|67108864|32667823|2192300490883072|
|(2a) `w15_basis`|1|80765667|80765667|
|(2b0) `fv_w`+`gf_solve`|131072|216684|28401205248|
|(2b) `ns_basis[id[0..5]]`|2114602000711680|19071|40327574755572449280|
|(3) `(w14,x13,s)` (`4*2^64`)|73786976294838206464|29398550|2169230111952615754642227200|
|(4) `dw13_r` (`2^32`)|4294967296|29397723|126262258861867008|
|(5) `x12,s` (`512*2^32`)|2199023255552|29397943|64646760322392129536|
|(6) `(a16,e16)` (`2^64`)|18446744073709551616|9825761|181253298496436437595979776|
|(7) `cg_m/v` (`45*2048*192`)|17694720|9826325|173874069504000|
|(8) `pm/pv`+`run_derive`|1|159255299|159255299|
|`Table DC-16-MEM` (22 array rows incl. `g_pp_gf.r[32]`)|1|901864212688547848358690930|901864212688547848358690930|
|pre-(1)+`w&511`+45 eval+st7ctrl|1|408504423725|408504423725|
|`uf:s0/s1` (COLD_NOINLINE, `1,32,32`)|73795437044671988138|99|7305748267422526825662|
|`uf:ud_sign3/ud_gf_load/ud_gf_rank` (COLD_NOINLINE)|1|110982074940|110982074940|
|**Tot (`preprocessing_uniform_derivation_search`)**|-|-|**3252355033988831522797533054**|

### TC: `target_compressions` Deterministic Multiplicity Bound Proof
- **All static call sites of `compress40_reg` in `r40_v9.c` (exhaustive):** (1) L3960 inside `check_hit_v50` (starts L3925); (2) L2230 (`2` calls) inside `confirm_emit_if_match` (starts L2228).
- **Site (1) bound (`<= 1` call per A32 hit):** `break;` at L3947, `return 0u;` at L3956, call at L3960 outside loop -> `<= 5973000000000000000000000000`.
- **Site (2) bound (`<= 256*128` calls per `P2S_R5`):** `confirm_full_collision` (starts L2237, call L2261) inside `solve_cheq2_f6` (starts L2274, call L2293) gated by `P1_W6_EMIT_CAP=256` and `p12_ok_gate` (L2312) -> `<= 22511616000000000000000000`.
- **Exact `target_compressions` Count:** `5995511616000000000000000000` (`x 69058 = 414038041177728000000000000000000` g).

**Heuristic Index (`H1..H11`):** `H1` PRG/domain; `H2` fiber indep; `H3` pre-reg 4-beta `mkv4` (`alpha=0.0005/4` each sim `GS & GF`); `H4` P1 yield; `H5` schedule-tail; `H6` non-holdout panel; `H7` concavity union bound; `H8` `ring128+32`/LFSR15; `H9` `k6` Gray walk; `H10` Campbell Laplace; `H11` 12-script replication.
## Appendix D: Preprocessing Summary & Exact Ledger Totals
- **`one_time_preprocess` (`DC-12` + `DC-16`):** `35486540998` + `3252355033988831522797533054` = **`3252355033988831558284074052` g** (`75.497068995653` b).
- **Phase-1 `preprocessing_log2` (`claim.json`):** **`99.823448228040`** (`B_P1_EXACT=68417591686903115846523552165518210`); `P2_log2=102.662128822108` (`B_P2_EXACT=489435864177263879648670832481051265`).
- **Ledger summation:** `categories (99 rows) = 15517960620854360480728227473604414` + `direct_gate_components (16 rows) = 541921457202134907014466157172965061` + `target_compressions (5995511616000000000000000000 x 69058) = 414038041177728000000000000000000` = **`557853455864166995495194384646569475`**, **`time_log2 = 102.850895187182`**.

## Standalone Freestanding C99 Source (`r40_v9.c`)
SHA-256: `e8808526cb666fca94d53135c43353af7e45b84a6aabfff0a2e0df24206ad80a` (177,962 bytes, 3442 lines)
```c
/*  */
#include <stdint.h>
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

#define P1_BLK_PAIRS 32768u
#define P1_KREY_OUTERS 65536u
/* ============================================================================ */
#ifndef R40_V3_PSUCC_MODE
#define R40_V3_PSUCC_MODE 2u
#endif
#ifndef R40_V3_USE_P1_11INL
#define R40_V3_USE_P1_11INL 1u
#endif
#ifndef R40_V3_USE_LFSR15
#define R40_V3_USE_LFSR15 1u
#endif
#ifndef R40_V3_WAVE32_FAST
#define R40_V3_WAVE32_FAST 0u
#endif
#ifndef R40_V3_UNROLL_B11
#define R40_V3_UNROLL_B11 0u
#endif
#ifndef R40_V3_PEEL
#define R40_V3_PEEL 7u
#endif
#define R40_V3_M 65088u
#define R40_V3_C 256u
#define R40_V3_K_LVL 8u
#define R40_V3_B 8192u
#define R40_V3_B_FILL 5888u
#define R40_V3_S_LEAF 32u
#define R40_V3_W_LEAF 1u
#define R40_V3_D_DROP 5u
#define R40_V3_KB_DRAW (32u - R40_V3_D_DROP)
#define R40_V3_KB_LEAF (R40_V3_KB_DRAW - R40_V3_K_LVL)
#define R40_V3_T_BITS 13u
#define R40_V3_T_WORDS (R40_V3_B_FILL / 32u)
#define R40_V50_A38_CAP 11u
#define R40_V51_TW_BKT 9u
#define R40_V51_SLOTS_BKT 288u
#define R40_V51_TAPE_WORDS 2304u
#define R40_V51_N_GROUPS (5888u >> 8u)
#define R40_V50_ST1_CAP 6720u
#define R40_V50_ST2_CAP 1100u
#define R40_LFSR15_STEP(s_) ((u16)(((s_) >> 1u) | ((((s_) ^ ((s_) >> 1u)) & 1u) << 14u)))
#define R40_LFSR15_END 0x2A80u
#define R40_WIN_LO_BITS 59u
#define R40_WIN_HI_BITS (R40_WIN_LO_BITS - 32u)
#define R40_WIN_HI_MASK ((1u << R40_WIN_HI_BITS) - 1u)
#define R40_WIN_HI_SHIFT_LIM (32u - R40_WIN_HI_BITS)
#define R40_WIN_HI_WORDS 54918u
#define P1_WIN_SUBWINS 8u
#define P1_WIN_BLOCKS 16u
/* Per-block (2^32 outers, ring64x64 period 4096; exact HI_4096=HI_4095*4095/4096) Winner-1 caps (>= 1.13x on B5_K20) */
#define P1_W1_CAP_PB_Q7_HI 0x0005CFA3u
#define P1_W1_CAP_PB_P00_HI 0x00425BDAu
#define P1_W1_CAP_PB_P2_HI 0x0049EB61u
#define P1_W1_CAP_PB_M1_L_HI 0x0080B7F4u
#define P1_W1_CAP_PB_M1_H_HI 0x001C6E39u
#define P1_W1_CAP_PB_P09_L_HI 0x00E7018Fu
#define P1_W1_CAP_PB_P09_H_HI 0x001F4E0Bu
#define P1_W1_CAP_PB_M2_L_HI 0x00F200DFu
#define P1_W1_CAP_PB_M2_H_HI 0x00250DAFu
#define P1_W1_CAP_LO_B1_HI 0x00107EF8u
#define P1_W1_CAP_LO_B2_HI 0x00107EF8u
#define P1_W1_CAP_LO_B3_HI 0x00107EF8u
#define P1_W1_CAP_LO_B5_HI 0x0020DDF2u
#define P1_W1_CAP_LO_B7_HI 0x0041CBE3u
#define P1_W1_CAP_LO_B8_HI 0x0041DBE2u
#define P1_W1_CAP_LO_B10_HI 0x0206EF8Fu
#define P1_W1_CAP_LO_B11_HI 0x0206EF8Fu
#define P1_W1_CAP_B11_HI 0x02069F94u
#define P1_W1_CAP_B13_HI 0x0817AE7Du
#define P1_W1_CAP_B15_HI 0x1036BC84u
#define P1_W1_CAP_B16_HI 0x081ADE4Au
#define P1_W1_CAP_B17_HI 0x081ACE4Bu
#define P1_W1_CAP_B18_HI 0x10395C5Au
#define P1_W1_CAP_B19_HI 0x081D6E21u
#define P1_W1_CAP_B20_HI 0x081A8E4Fu
#define P1_W1_CAP_B21_HI 0x040D2F29u
#define P1_W1_CAP_B22_HI 0x040E5F16u
#define P1_W1_CAP_B24_HI 0x040FAF01u
#define P1_W1_CAP_B25_HI 0x0205CFA1u
#define P1_W1_CAP_B27_HI 0x0103DFC1u
#define P1_W1_CAP_B28_HI 0x0102AFD4u
#define P1_W1_CAP_B29_HI 0x008357CAu
#define P1_W1_CAP_B30_HI 0x008347CBu
#define P1_CAP_F13_WIN 1125000000000ULL
#define P1_CAP_PK6_WIN 102000000000ULL
#define P1_CAP_PK12_WIN 4800000000ULL
#define P1_CAP_EQ12_WIN 1200000ULL
#define P1_CAP_PK4_OVF 20000000ULL
#define P1_CAP_F12_BW 5000000u
#define P1_SUP_EQ12_HI 165ULL
#define P1_SUP_EXT11 400000000000000000ULL
#define P1_SUP_BW_EQ10 120000000000000000ULL
#define P1_SUP_EQ10 8000000000000000ULL
#define P1_SUP_S3_CALLS 300000000000000000ULL
#define P1_SUP_CHEQ2 20000000000000000ULL
#define P1_SUP_R5 20000000000000000ULL
#define P2_SUP_RADIX 1000000000000000000ULL
#define P2_SUP_RECON_E12_HI 436188ULL
#define P2_SUP_RECON_F12_HI 436188ULL
#define P2_SUP_RECON_E11_HI 4364ULL
#define P2_SUP_RECON_B10_HI 2183ULL
#define P2_SUP_RECON_E10_HI 438ULL
#define P2_SUP_RECON_S3C_HI 10906ULL
#define P2_SUP_RECON_CH2_HI 684ULL
#define P2_SUP_RECON_R5_HI 687ULL
#define P2_SUP_A32_HIT_HI 5973000000ULL
#define P2_SUP_A32_PAIR_HI 192400000ULL
#define P2_SUP_G1_CAP 64960000000000000ULL
#define SUP_HL_INC(lo, hi) do { (lo)++; if((lo)>=P2_SUP_RADIX){ (lo)=0ULL; (hi)++; } } while(0)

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
#ifndef P1_W6_EMIT_CAP
#define P1_W6_EMIT_CAP 256u
#endif

/* Phase-2 retake v1: Butterfly-OrOffCompact k=8 (B_slots=8192, C=256, m_grp=64, nw=2, s_leaf=32, w_leaf=1, Bf=5888), 19-plane d3 tape (TW=9) + 1-hot prefix-OR, Mode A draw_t_bp[13][184] */
#define R40_BATCH_DRAWS 8192u
#define R40_B_FILL 5888u
#define R40_CORE_CHUNKS 256u
#define R40_MAX_CORES 65088u
#define R40_EF_INS_CAP 131072u
#define R40_K_MACRO 35184372088832ULL
#define R40_CAP_W15_COMP 64u
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI 0x0000000000000000ULL
#define P1_G_WIN_LO 0x076288C454A10000ULL
#endif
#ifndef R40_G_MACRO_HI
#define R40_G_MACRO_HI 0x0000000000000000ULL
#if R40_V3_PSUCC_MODE == 0u
#define R40_G_MACRO_LO 0x00000DA47461C000ULL
#elif R40_V3_PSUCC_MODE == 1u
#define R40_G_MACRO_LO 0x00000DA47461C000ULL
#elif R40_V3_PSUCC_MODE == 2u
#define R40_G_MACRO_LO 0x00000D7A7EC84000ULL
#else
#error "R40_V3_PSUCC_MODE must be 0 (no trim), 1 (DKW-safe), or 2 (mkv4 4-beta union)"
#endif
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
#define K86_A16_M 0x9e3abeccu
#define K86_E16_M 0xe1796865u
#define K86_W16_0 0x23c28417u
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
#define K86_CORE_A1_19 0x02000040u
#define K86_CORE_A2_19 0x20140200u
#define K86_CORE_E1_20 0x00000200u
#define K86_CORE_E2_20 0x00082000u
#define K86_CORE_M_E19 0x20040200u
#define K86_CORE_E1_19 0x20040200u
#define K86_CORE_DE18 0x7ffffe00u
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
#define COLD_NOINLINE static __attribute__((cold, noinline))
#if R40_V3_USE_P1_11INL
#define P1_SINGLE_INL ALWAYS_INLINE
#else
#define P1_SINGLE_INL LOCAL_NOINLINE
#endif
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
typedef struct { u32 r[32]; u32 pv, rhs; } pp_gf32_t;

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

/* Real Online Per-Chunk l=16 EF core store (0 B p1_a38_hi, R40V3-D1 eliminated!). */
static u32 g_pay_a39[R40_MAX_CORES] __attribute__((aligned(32)));
static u32 g_pay_wlo[R40_MAX_CORES] __attribute__((aligned(32)));
static u32 g_pay_whi[R40_WIN_HI_WORDS] __attribute__((aligned(32)));
/* v5.1 23:33Z-clean 100% compile-time fixed-address u32 delta-3 per-bucket tape!
 *   g_bkt_d[0..2][256*TW]: d=0..6 emits core at h+=d; d=7 skips h+=7 (padding stops at h>=256).
 *   g_bkt_lo_bp[0..15][256*TW]: 16 bit-planes of lo16 (0 16:1 u16 mux, 0 u8* aliasing!). */
static u32 g_bkt_d[3][R40_V51_TAPE_WORDS] __attribute__((aligned(32)));
static u32 g_bkt_lo_bp[16][R40_V51_TAPE_WORDS] __attribute__((aligned(32))); /* full lo16 -> 0 ab13 reads on ST2 hits! */
static u16 g_bkt_ci_off[R40_CORE_CHUNKS + 1u] __attribute__((aligned(32)));
static u32 g_ncores=0u, g_ef_ins_attempts=0u, g_bkt_ovf=0u;

_Static_assert(((R40_MAX_CORES * R40_WIN_HI_BITS + 31u) / 32u) == R40_WIN_HI_WORDS, "g_pay_whi exact size");
_Static_assert(R40_MAX_CORES == 65088u && R40_CORE_CHUNKS == 256u && R40_V51_TW_BKT == 9u && R40_B_FILL == 5888u, "r40 retake v9 geometry");

/* Forward P1 struct types so g_scr.p1.fc shares BSS with g_scr.p2 (0 extra BSS, -1.8 KiB stack!). */
typedef _Bool v51_b1;
typedef struct {
    u32 EL10,ER10,AL6,AR6,T9L,T9R,EL9,ER9;
    u32 a1_0,a1x,a2_0,a2x,e1_0,e2_0,ca1,ca2;
    u32 k0,du,h_ER9_d,w14,dp;
} w1_pb_t;
typedef struct { u32 EL10,ER10,AL6,AR6,EL9,ER9,T9L,T9R; } w1_pb_leaf_t;
/* Bank B17: 18-slot flat w1_pb_t cache indexed strictly by integer pb_idx in [0,17] (zero pointers into fc!).
 * Slot map: 0=pb0, 1=pq7, 2=b00, 3=p2, 4+pi=m1, 6+2*pi+m4=p09, 10+4*pi+2*m4+is9=m2. */
typedef struct {
    w1_pb_t pb[18];
} w1_fib_v49_t;
static struct { u32 ok_mask, hi_mask; u8 c[18]; } g_w1_fcm;

static union {
  struct {
    u32 draw_k_bp[R40_V3_KB_DRAW][256];
    u32 draw_t_bp[R40_V3_T_BITS][R40_V3_T_WORDS];
    u32 v_bp[256];
  } p2;
  struct {
    u32 tmp_ph[512];
    u32 tmp_lo[512];
    w1_fib_v49_t fc;
  } p1;
} g_scr __attribute__((aligned(32)));

static blk8_u32_t g_r11_r10_union[32] __attribute__((aligned(32)));
static blk8_u32_t g_s3_union[16] __attribute__((aligned(32)));
static u64 g_ext_reach[32] __attribute__((aligned(32)));
static u64 g_ext_valid[32] __attribute__((aligned(32)));
static u8 g_ext_stk_su[32] __attribute__((aligned(32)));
static u32 g_f6_vnext[32] __attribute__((aligned(32)));
static u8 g_f6_stk_su[32] __attribute__((aligned(32)));
static u64 g_win_f13=0ULL, g_win_pk6=0ULL, g_win_pk12=0ULL, g_win_eq12=0ULL, g_win_pk4_ovf=0ULL;
static u32 g_win_f12=0u;
static u32 g_w1_blk_stop=0u;
enum { W1C_PB_Q7=0u, W1C_PB_P00=1u, W1C_PB_P2=2u, W1C_PB_M1_L=3u, W1C_PB_M1_H=4u, W1C_PB_P09_L=5u, W1C_PB_P09_H=6u, W1C_PB_M2_L=7u, W1C_PB_M2_H=8u, W1C_LO_B1=9u, W1C_LO_B2=10u, W1C_LO_B3=11u, W1C_LO_B5=12u, W1C_LO_B7=13u, W1C_LO_B8=14u, W1C_LO_B10=15u, W1C_LO_B11=16u, W1C_B11=17u, W1C_B13=18u, W1C_B15=19u, W1C_B16=20u, W1C_B17=21u, W1C_B18=22u, W1C_B19=23u, W1C_B20=24u, W1C_B21=25u, W1C_B22=26u, W1C_B24=27u, W1C_B25=28u, W1C_B27=29u, W1C_B28=30u, W1C_B29=31u, W1C_B30=32u };
static struct { u64 r0a[33], r0b[33]; u32 r1[33], hi[33]; } g_w1c;
COLD_NOINLINE u32 w1_cap_slow_val(u32 hi, u32 cap) {
  u32 h = hi + 1u; if (h >= cap) g_w1_blk_stop = 1u; return h;
}
COLD_NOINLINE void w1_caps_reset_blk(void) {
  g_w1_blk_stop = 0u;
  for (u32 i = 0u; i < 33u; i++) {
    g_w1c.r0a[i] = 1ULL; g_w1c.r0b[i] = 0ULL; g_w1c.r1[i] = 1u; g_w1c.hi[i] = 0u;
  }
}
#define W1_CAP_STEP_NORET(nm) do { u64 _a_=g_w1c.r0a[W1C_##nm], _b_=g_w1c.r0b[W1C_##nm]; u64 _na_=(_a_>>1u)|(_b_<<63u), _nb_=(_b_>>1u)|((_a_&1ULL)<<63u); g_w1c.r0a[W1C_##nm]=_na_; g_w1c.r0b[W1C_##nm]=_nb_; if(_na_&1ULL){ u32 _y_=g_w1c.r1[W1C_##nm]; _y_=(_y_>>1u)|(_y_<<31u); g_w1c.r1[W1C_##nm]=_y_; if(_y_&1u) g_w1c.hi[W1C_##nm]=w1_cap_slow_val(g_w1c.hi[W1C_##nm], P1_W1_CAP_##nm##_HI); } } while(0)
#define W1_CAP_VOID(nm) do { W1_CAP_STEP_NORET(nm); if(g_w1_blk_stop) return; } while(0)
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
u8 g_r40_out_m0[128] __attribute__((aligned(32)));u8 g_r40_out_m1[128] __attribute__((aligned(32)));u32 g_r40_found=0u;

ALWAYS_INLINE u32 ror1(u32 x){ return (x>>1u)|(x<<31u);}
ALWAYS_INLINE u32 rol1(u32 x){ return (x<<1u)|(x>>31u);}
ALWAYS_INLINE u32 S0(u32 x){ return ((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}
ALWAYS_INLINE u32 S1(u32 x){ return ((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}
COLD_NOINLINE u32 s0(u32 x){ return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}
COLD_NOINLINE u32 s1(u32 x){ return ((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g){ return (e&f)^((~e)&g);}
ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c){ return (a&(b|c))|(b&c);}
COLD_NOINLINE u32 ds0_add(u32 w,u32 d){ return s0(w+d)-s0(w);}
COLD_NOINLINE u32 ds1_add(u32 w,u32 d){ return s1(w+d)-s1(w);}
ALWAYS_INLINE u32 k86_d11_at(u32 did){ return (did&2u)?((did&1u)?g_pre_d11_3:g_pre_d11_2):((did&1u)?g_pre_d11_1:g_pre_d11_0);}
ALWAYS_INLINE u32 k86_w16_at(u32 did){ return (did&2u)?((did&1u)?g_pre_w16_3:g_pre_w16_2):((did&1u)?g_pre_w16_1:g_pre_w16_0);}
COLD_NOINLINE u32 bit_u64_const(u64 x,u32 idx){
u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;x32=((idx>>4u)&1u)?(x32>>16u):x32;x32=((idx>>3u)&1u)?(x32>>8u):x32;x32=((idx>>2u)&1u)?(x32>>4u):x32;x32=((idx>>1u)&1u)?(x32>>2u):x32;x32=(idx&1u)?(x32>>1u):x32;
return x32&1u;
}
COLD_NOINLINE u32 bit_u16_const(u32 x,u32 idx){
x=((idx>>3u)&1u)?(x>>8u):x;x=((idx>>2u)&1u)?(x>>4u):x;x=((idx>>1u)&1u)?(x>>2u):x;x=(idx&1u)?(x>>1u):x;
return x&1u;
}
COLD_NOINLINE u32 sel8_u32(blk8_u32_t w,u32 lane){
u32 l0=(lane&1u)?w.v[1]:w.v[0],l1=(lane&1u)?w.v[3]:w.v[2];u32 l2=(lane&1u)?w.v[5]:w.v[4],l3=(lane&1u)?w.v[7]:w.v[6];u32 m0=(lane&2u)?l1:l0,m1=(lane&2u)?l3:l2;
return (lane&4u)?m1:m0;
}
COLD_NOINLINE blk8_u32_t upd8_u32(blk8_u32_t w,u32 lane,u32 val){
for(u32 i=0u;i<8u;i++) if(lane==i) w.v[i]=val;
return w;
}
COLD_NOINLINE u32 rd_r11_10(u32 idx){ return sel8_u32(g_r11_r10_union[(idx>>3u)&31u],idx&7u);}
COLD_NOINLINE void wr_r11_10(u32 idx,u32 val){ u32 w=(idx>>3u)&31u;g_r11_r10_union[w]=upd8_u32(g_r11_r10_union[w],idx&7u,val);}
COLD_NOINLINE u32 rd_s3(u32 idx){ return sel8_u32(g_s3_union[(idx>>3u)&15u],idx&7u);}
COLD_NOINLINE void wr_s3(u32 idx,u32 val){ u32 w=(idx>>3u)&15u;g_s3_union[w]=upd8_u32(g_s3_union[w],idx&7u,val);}

/* 59-bit win_lo packed accessors (32b g_pay_wlo + 27b packed g_pay_whi, 0 wasted bits!). */
COLD_NOINLINE u64 rd_core_wlo(u32 idx) {
  u32 lo = g_pay_wlo[idx];
  u32 bp = (idx & 31u) * R40_WIN_HI_BITS, wi = (idx >> 5u) * R40_WIN_HI_BITS + (bp >> 5u), sh = bp & 31u;
  u32 hi = (g_pay_whi[wi] >> sh) & R40_WIN_HI_MASK;
  if (sh > R40_WIN_HI_SHIFT_LIM) hi |= (g_pay_whi[wi + 1u] << (32u - sh)) & R40_WIN_HI_MASK;
  return (u64)lo | ((u64)hi << 32u);
}
COLD_NOINLINE void wr_core_wlo(u32 idx, u64 wlo) {
  g_pay_wlo[idx] = (u32)wlo;
  u32 hi = (u32)(wlo >> 32u) & R40_WIN_HI_MASK;
  u32 bp = (idx & 31u) * R40_WIN_HI_BITS, wi = (idx >> 5u) * R40_WIN_HI_BITS + (bp >> 5u), sh = bp & 31u;
  g_pay_whi[wi] = (g_pay_whi[wi] & ~(R40_WIN_HI_MASK << sh)) | (hi << sh);
  if (sh > R40_WIN_HI_SHIFT_LIM) { u32 r = 32u - sh; g_pay_whi[wi + 1u] = (g_pay_whi[wi + 1u] & ~(R40_WIN_HI_MASK >> r)) | (hi >> r); }
}
COLD_NOINLINE u32 bkt_get_d(u32 wi, u32 sh) {
  return ((g_bkt_d[0][wi] >> sh) & 1u) | (((g_bkt_d[1][wi] >> sh) & 1u) << 1u) | (((g_bkt_d[2][wi] >> sh) & 1u) << 2u);
}
COLD_NOINLINE void bkt_set_slot(u32 wi, u32 sh, u32 d, u32 lo16) {
  u32 m = ~(1u << sh);
  g_bkt_d[0][wi] = (g_bkt_d[0][wi] & m) | ((d & 1u) << sh);
  g_bkt_d[1][wi] = (g_bkt_d[1][wi] & m) | (((d >> 1u) & 1u) << sh);
  g_bkt_d[2][wi] = (g_bkt_d[2][wi] & m) | (((d >> 2u) & 1u) << sh);
  for (u32 b = 0u; b < 16u; b++) g_bkt_lo_bp[b][wi] = (g_bkt_lo_bp[b][wi] & m) | (((lo16 >> b) & 1u) << sh);
}
COLD_NOINLINE u32 bkt_get_lo(u32 wi, u32 sh) {
  u32 lo = 0u;
  for (u32 b = 0u; b < 16u; b++) lo |= ((g_bkt_lo_bp[b][wi] >> sh) & 1u) << b;
  return lo;
}
COLD_NOINLINE void p1_ef_reset(void) {
  for (u32 i = 0u; i < R40_V51_TAPE_WORDS; i++) {
    g_bkt_d[0][i] = 0xFFFFFFFFu; g_bkt_d[1][i] = 0xFFFFFFFFu; g_bkt_d[2][i] = 0xFFFFFFFFu;
    for (u32 b = 0u; b < 16u; b++) g_bkt_lo_bp[b][i] = 0u;
  }
  for (u32 c = 0u; c <= R40_CORE_CHUNKS; c++) g_bkt_ci_off[c] = 0u;
  g_ncores = 0u; g_ef_ins_attempts = 0u; g_bkt_ovf = 0u;
}
/* Direct sorted insert into bucket p's 19-plane delta-3 u32 tape (full lo16 -> 0 ab13 reads on ST2 hits!). */
COLD_NOINLINE u32 p1_ef_insert_core(u64 win_lo, u32 a39, u32 a38, u32 allow_dup) {
  if (g_ncores >= R40_MAX_CORES || g_ef_ins_attempts >= R40_EF_INS_CAP) return 0u;
  g_ef_ins_attempts++;
  u32 p = (a38 >> 19u) & 255u, th = (a38 >> 11u) & 255u, lo16 = (a38 & 0x7FFu) | ((a38 >> 16u) & 0xF800u);
  u32 wbase = p * R40_V51_TW_BKT;
  u32 ci0 = (u32)g_bkt_ci_off[p], ci_end = (u32)g_bkt_ci_off[p + 1u], n_old = ci_end - ci0;
  u32 *ph_arr = g_scr.p1.tmp_ph, *lo_arr = g_scr.p1.tmp_lo;
  u32 h = 0u, k = 0u, ins_k = n_old;
  for (u32 sl = 0u; sl < R40_V51_SLOTS_BKT && k < n_old; sl++) {
    u32 wi = wbase + (sl >> 5u), sh = sl & 31u, d = bkt_get_d(wi, sh);
    h += d;
    if (h >= 256u) break;
    if (d == 7u) continue;
    u32 old_lo = bkt_get_lo(wi, sh);
    if (!allow_dup && h == th && old_lo == lo16 && g_pay_a39[ci0 + k] == a39) return 0u;
    if (ins_k == n_old && (h > th || (h == th && old_lo > lo16))) ins_k = k;
    ph_arr[k] = h; lo_arr[k] = old_lo; k++;
  }
  if (n_old >= R40_V51_SLOTS_BKT) { g_bkt_ovf++; return 0u; }
  for (u32 j = n_old; j > ins_k; j--) { ph_arr[j] = ph_arr[j - 1u]; lo_arr[j] = lo_arr[j - 1u]; }
  ph_arr[ins_k] = th; lo_arr[ins_k] = lo16;
  u32 n_new = n_old + 1u, sl = 0u, ch = 0u;
  for (u32 pass = 0u; pass < 2u; pass++) {
    sl = 0u; ch = 0u;
    for (u32 j = 0u; j < n_new; j++) {
      while (ph_arr[j] - ch >= 7u) { sl++; ch += 7u; }
      if (pass) bkt_set_slot(wbase + (sl >> 5u), sl & 31u, ph_arr[j] - ch, lo_arr[j]);
      ch = ph_arr[j]; sl++;
    }
    if (!pass) {
      if (sl > R40_V51_SLOTS_BKT) { g_bkt_ovf++; return 0u; }
      for (u32 tw = 0u; tw < R40_V51_TW_BKT; tw++) {
        g_bkt_d[0][wbase + tw] = 0xFFFFFFFFu; g_bkt_d[1][wbase + tw] = 0xFFFFFFFFu; g_bkt_d[2][wbase + tw] = 0xFFFFFFFFu;
        for (u32 b = 0u; b < 16u; b++) g_bkt_lo_bp[b][wbase + tw] = 0u;
      }
    }
  }
  u32 ci = ci0 + ins_k;
  for (u32 i = g_ncores; i > ci; i--) { g_pay_a39[i] = g_pay_a39[i - 1u]; wr_core_wlo(i, rd_core_wlo(i - 1u)); }
  g_pay_a39[ci] = a39; wr_core_wlo(ci, win_lo);
  for (u32 c = p + 1u; c <= R40_CORE_CHUNKS; c++) g_bkt_ci_off[c]++;
  g_ncores++;
  return 1u;
}
/* p1_ef_repack_per_chunk() and Gray5 permutation DELETED; v5.1 uses fixed-address 19-plane d3 u32 tape. */

COLD_NOINLINE void cc_qr(u32 *a,u32 *b,u32 *c,u32 *d){
u32 A=*a,B=*b,C=*c,D=*d;
A+=B;D^=A;D=(D<<16u)|(D>>16u);C+=D;B^=C;B=(B<<12u)|(B>>20u);
A+=B;D^=A;D=(D<<8u)|(D>>24u);C+=D;B^=C;B=(B<<7u)|(B>>25u);
*a=A;*b=B;*c=C;*d=D;
}
COLD_NOINLINE blk16_t chacha20_ctr_block(u32 c0,u32 c1,u32 c2,u32 c3){
u32 st[16]={0x61707865u,0x3320646eu,0x79622d32u,0x6b206574u,g_coin0,g_coin1,g_coin2,g_coin3,g_coin4,g_coin5,g_coin6,g_coin7,c0,c1,c2,c3};
u32 x[16]; for(u32 i=0u;i<16u;i++) x[i]=st[i];
for(u32 r=0u;r<10u;r++){
for(u32 i=0u;i<4u;i++) cc_qr(&x[i],&x[i+4u],&x[i+8u],&x[i+12u]);
for(u32 i=0u;i<4u;i++) cc_qr(&x[i],&x[((i+1u)&3u)+4u],&x[((i+2u)&3u)+8u],&x[((i+3u)&3u)+12u]);
}
blk16_t out; for(u32 i=0u;i<16u;i++) out.w[i]=x[i]+st[i];
return out;
}
COLD_NOINLINE u32 bitrev32_c(u32 x){
x=((x&0x55555555u)<<1u)|((x>>1u)&0x55555555u);x=((x&0x33333333u)<<2u)|((x>>2u)&0x33333333u);x=((x&0x0F0F0F0Fu)<<4u)|((x>>4u)&0x0F0F0F0Fu);x=((x&0x00FF00FFu)<<8u)|((x>>8u)&0x00FF00FFu);
return (x<<16u)|(x>>16u);
}
COLD_NOINLINE u32 krey32_step(krey32_t *s){
u32 a65=(s->a2>>30u)|(s->a1<<2u),a92=(s->a2>>3u)|(s->a1<<29u);u32 a90=(s->a2>>5u)|(s->a1<<27u),a91=(s->a2>>4u)|(s->a1<<28u),a68=(s->a2>>27u)|(s->a1<<5u);u32 b68=(s->b2>>27u)|(s->b1<<5u),b83=(s->b2>>12u)|(s->b1<<20u);u32 b81=(s->b2>>14u)|(s->b1<<18u),b82=(s->b2>>13u)|(s->b1<<19u),b77=(s->b2>>18u)|(s->b1<<14u);u32 c65=(s->c2>>30u)|(s->c1<<2u),c110=(s->c3>>17u)|(s->c2<<15u);u32 c108=(s->c3>>19u)|(s->c2<<13u),c109=(s->c3>>18u)|(s->c2<<14u),c86=(s->c2>>9u)|(s->c1<<23u);u32 kw=s->k0,vw=s->v0;u32 t1=a65^a92,t2=b68^b83,t3=c65^c110^kw;u32 z=t1^t2^t3;u32 n1=t1^(a90&a91)^b77^vw;u32 n2=t2^(b81&b82)^c86;u32 n3=t3^(c108&c109)^a68;s->a2=s->a1;s->a1=s->a0;s->a0=n3;s->b2=s->b1;s->b1=s->b0;s->b0=n1;s->c3=s->c2;s->c2=s->c1;s->c1=s->c0;s->c0=n2;
u32 tk=s->k0;s->k0=s->k1;s->k1=s->k2;s->k2=s->k3;s->k3=tk;u32 tv=s->v0;s->v0=s->v1;s->v1=s->v2;s->v2=s->v3;s->v3=tv;
return z;
}
COLD_NOINLINE krey32_t krey32_init_val(u32 kw0,u32 kw1,u32 kw2,u32 kw3,u32 vw0,u32 vw1,u32 vw2,u32 vw3){
krey32_t s;u32 rk0=bitrev32_c(kw0),rk1=bitrev32_c(kw1),rk2=bitrev32_c(kw2);u32 rv0=bitrev32_c(vw0),rv1=bitrev32_c(vw1),rv2=bitrev32_c(vw2),rv3=bitrev32_c(vw3);s.a0=rk0;s.a1=rk1;s.a2=rk2&0xFFFFFFF8u;s.b0=rv0;s.b1=rv1;s.b2=rv2&0xFFFFF000u;s.c0=(rv2<<20u)|(rv3>>12u);s.c1=(rv3<<20u)|0x000FFFFFu;s.c2=0xFFFFFFFFu;s.c3=0xFFFC0000u;s.k0=kw0;s.k1=kw1;s.k2=kw2;s.k3=kw3;s.v0=vw0;s.v1=vw1;s.v2=vw2;s.v3=vw3;
for (u32 r=0u;r<36u;r++) (void)krey32_step(&s);
return s;
}
typedef struct { u32 A15,AL14,AR14,EL15,ER15,EL14,ER14,ER13,EL13,AL13,AR13;} p1_outer_t;
COLD_NOINLINE void unpack_outer_b5k20(u32 z0,u32 z1,u32 z2,u32 z3,u32 u[6]){
static const u32 bases[6]={0xb21d5e41u,0x02010040u,0x14111f08u,0x60041200u,0x40000200u,0u};
/* packed u32: [23:20]=u_idx [19:18]=z_idx [17:13]=sbit [12:8]=dbit [7:0]=len_m1 */
static const u32 ent[44]={
 (0u<<20)|(0u<<18)|(0u<<13)|(1u<<8)|0u, (0u<<20)|(0u<<18)|(1u<<13)|(3u<<8)|0u, (0u<<20)|(0u<<18)|(2u<<13)|(5u<<8)|0u,
 (0u<<20)|(0u<<18)|(3u<<13)|(8u<<8)|0u, (0u<<20)|(0u<<18)|(4u<<13)|(13u<<8)|0u,(0u<<20)|(0u<<18)|(5u<<13)|(15u<<8)|0u,
 (0u<<20)|(0u<<18)|(6u<<13)|(17u<<8)|0u,(0u<<20)|(0u<<18)|(7u<<13)|(22u<<8)|0u,(0u<<20)|(0u<<18)|(8u<<13)|(24u<<8)|0u,
 (0u<<20)|(0u<<18)|(9u<<13)|(26u<<8)|0u,
 (1u<<20)|(0u<<18)|(10u<<13)|(0u<<8)|5u,(1u<<20)|(0u<<18)|(16u<<13)|(7u<<8)|1u,(1u<<20)|(0u<<18)|(18u<<13)|(10u<<8)|5u,
 (1u<<20)|(0u<<18)|(24u<<13)|(17u<<8)|0u,(1u<<20)|(0u<<18)|(25u<<13)|(19u<<8)|0u,(1u<<20)|(0u<<18)|(26u<<13)|(21u<<8)|3u,
 (1u<<20)|(0u<<18)|(30u<<13)|(26u<<8)|1u,(1u<<20)|(1u<<18)|(0u<<13)|(28u<<8)|0u,(1u<<20)|(1u<<18)|(1u<<13)|(31u<<8)|0u,
 (2u<<20)|(1u<<18)|(2u<<13)|(0u<<8)|1u, (2u<<20)|(1u<<18)|(4u<<13)|(6u<<8)|0u, (2u<<20)|(1u<<18)|(5u<<13)|(14u<<8)|0u,
 (2u<<20)|(1u<<18)|(6u<<13)|(17u<<8)|0u,(2u<<20)|(1u<<18)|(7u<<13)|(22u<<8)|0u,(2u<<20)|(1u<<18)|(8u<<13)|(24u<<8)|0u,
 (2u<<20)|(1u<<18)|(9u<<13)|(27u<<8)|0u,(2u<<20)|(1u<<18)|(10u<<13)|(29u<<8)|0u,(2u<<20)|(1u<<18)|(11u<<13)|(31u<<8)|0u,
 (3u<<20)|(1u<<18)|(12u<<13)|(0u<<8)|8u,(3u<<20)|(1u<<18)|(21u<<13)|(10u<<8)|1u,(3u<<20)|(1u<<18)|(23u<<13)|(13u<<8)|2u,
 (3u<<20)|(1u<<18)|(26u<<13)|(17u<<8)|0u,(3u<<20)|(1u<<18)|(27u<<13)|(19u<<8)|4u,(3u<<20)|(2u<<18)|(0u<<13)|(24u<<8)|4u,
 (3u<<20)|(2u<<18)|(5u<<13)|(31u<<8)|0u,
 (4u<<20)|(2u<<18)|(6u<<13)|(0u<<8)|8u, (4u<<20)|(2u<<18)|(15u<<13)|(10u<<8)|1u,(4u<<20)|(2u<<18)|(17u<<13)|(13u<<8)|2u,
 (4u<<20)|(2u<<18)|(20u<<13)|(17u<<8)|11u,(4u<<20)|(3u<<18)|(0u<<13)|(29u<<8)|0u,(4u<<20)|(3u<<18)|(1u<<13)|(31u<<8)|0u,
 (5u<<20)|(3u<<18)|(2u<<13)|(0u<<8)|15u,(5u<<20)|(3u<<18)|(18u<<13)|(17u<<8)|12u,(5u<<20)|(3u<<18)|(31u<<13)|(31u<<8)|0u
};
const u32 zv[4]={z0,z1,z2,z3};
for(u32 i=0u;i<6u;i++) u[i]=bases[i];
for(u32 i=0u;i<44u;i++){
u32 e=ent[i], ui=e>>20u, zi=(e>>18u)&3u, sb=(e>>13u)&31u, db=(e>>8u)&31u, ln=(e&255u)+1u;
u32 mk=(ln>=32u)?0xFFFFFFFFu:((1u<<ln)-1u);
u[ui]|=((zv[zi]>>sb)&mk)<<db;
}
}
COLD_NOINLINE u32 cold_S0(u32 x){ return S0(x);}
COLD_NOINLINE u32 cold_S1(u32 x){ return S1(x);}
COLD_NOINLINE u32 cold_MAJ(u32 a,u32 b,u32 c){ return MAJ(a,b,c);}
COLD_NOINLINE u32 cold_CH(u32 e,u32 f,u32 g){ return CH(e,f,g);}
COLD_NOINLINE u32 cold_s0(u32 x){ return s0(x);}
COLD_NOINLINE u32 cold_s1(u32 x){ return s1(x);}
COLD_NOINLINE u32 cold_ds0(u32 w,u32 d){ return ds0_add(w,d);}
COLD_NOINLINE state8_t sha256_round_val(state8_t st,u32 w,u32 k){
u32 t1=st.w[7]+cold_S1(st.w[4])+cold_CH(st.w[4],st.w[5],st.w[6])+k+w;
u32 t2=cold_S0(st.w[0])+cold_MAJ(st.w[0],st.w[1],st.w[2]);
state8_t o={{t1+t2,st.w[0],st.w[1],st.w[2],st.w[3]+t1,st.w[4],st.w[5],st.w[6]}}; return o;
}
COLD_NOINLINE u32 sha256_k40_at(u32 r);
typedef struct { u32 w0,w1,w2,w3; state8_t sst; } inv4_res_t;
COLD_NOINLINE state8_t cold_sha_4_14(state8_t st, u32 is_right) {
const u32 *wp = is_right ? g_recon_tmp.wr.w : g_recon_tmp.wl.w;
for (u32 r = 4u; r < 15u; r++) {
u32 w = (r<8u)?((r<6u)?((r==4u)?wp[4]:wp[5]):((r==6u)?wp[6]:wp[7])):((r<12u)?((r<10u)?((r==8u)?wp[8]:wp[9]):((r==10u)?wp[10]:wp[11])):((r<14u)?((r==12u)?wp[12]:wp[13]):wp[14]));
st = sha256_round_val(st, w, sha256_k40_at(r));
}
return st; }
COLD_NOINLINE inv4_res_t cold_inv4_and_fwd4(state8_t cv1, u32 s4_0, u32 s4_1, u32 s4_2, u32 s4_3) {
inv4_res_t rv = {0u,0u,0u,0u,cv1};
for (u32 rr=0u;rr<4u;rr++){
u32 kr=sha256_k40_at(rr),rt=(rr<2u)?((rr==0u)?s4_3:s4_2):((rr==2u)?s4_1:s4_0);
u32 _t2=cold_S0(rv.sst.w[0])+cold_MAJ(rv.sst.w[0],rv.sst.w[1],rv.sst.w[2]),_t1=rt-_t2,_wr=_t1-rv.sst.w[7]-cold_S1(rv.sst.w[4])-cold_CH(rv.sst.w[4],rv.sst.w[5],rv.sst.w[6])-kr;
rv.sst=sha256_round_val(rv.sst,_wr,kr);
if(rr==0u) rv.w0=_wr; else if(rr==1u) rv.w1=_wr; else if(rr==2u) rv.w2=_wr; else rv.w3=_wr;
}
return rv; }
ALWAYS_INLINE u32 pp_s0_T(u32 m){ return ((m<<7u)|(m>>25u))^((m<<18u)|(m>>14u))^(m<<3u);}
COLD_NOINLINE u32 pp_carry_compat(u32 d,u32 x){ u32 c=d^x; return (u32)((c&1u)==0u)&(u32)((((c>>1u)^d)&((~x)&0x7FFFFFFFu))==0u);}
ALWAYS_INLINE u32 pp_parity32(u32 x){ x^=x>>16u;x^=x>>8u;x^=x>>4u;x^=x>>2u;x^=x>>1u;return x&1u;}
ALWAYS_INLINE u32 pp_gf_get(u32 i){ return g_pp_gf.r[i & 31u]; }
ALWAYS_INLINE void pp_gf_set(u32 i, u32 val){ g_pp_gf.r[i & 31u] = val; }
COLD_NOINLINE void pp_gf_init(void){ for (u32 i=0u;i<32u;i++) g_pp_gf.r[i]=0u; g_pp_gf.pv=0u; g_pp_gf.rhs=0u; }
COLD_NOINLINE u32 pp_gf_add(u32 m,u32 v){
u32 vm=0u-(v&1u),bm=0x80000000u;
for (u32 k=0u;k<32u;k++){
u32 idx=31u-k;
if(m&bm){ if(g_pp_gf.pv&bm){ m^=pp_gf_get(idx);vm^=(0u-(u32)((g_pp_gf.rhs&bm)!=0u));} else { pp_gf_set(idx,m);g_pp_gf.pv|=bm;g_pp_gf.rhs|=vm&bm;return 1u;} }
bm >>= 1u;
}
return (u32)(vm==0u);
}
COLD_NOINLINE u32 pp_gf_solve(u32 free_bits){
u32 x=free_bits&(~g_pp_gf.pv),bm=1u;
for (u32 idx=0u;idx<32u;idx++){
if(g_pp_gf.pv&bm){ u32 row=pp_gf_get(idx);if(((u32)((g_pp_gf.rhs&bm)!=0u)^pp_parity32(row&x))!=0u) x|=bm;}
bm <<= 1u;
}
return x;
}
COLD_NOINLINE void pp_gf_fixed_u(void){
u32 w0=pp_gf_solve(0u),fm=~g_pp_gf.pv,vary=0u,bit=1u;
for (u32 b=0u;b<32u;b++){ if(fm&bit) vary|=(pp_gf_solve(bit)^w0);bit <<= 1u;}
u32 vm=~vary;g_pp_vm=vm;g_pp_vv=(~w0)&vm;
}
COLD_NOINLINE u32 pp_build_sheet(u32 d,u32 x,u32 tgt){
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
COLD_NOINLINE u32 k86_d9_from_p(u32 p){
return 0xbffd843fu^(((p>>2u)&1u)*0x00000780u)^(((p>>3u)&1u)*0x0000f800u)^(((p>>4u)&1u)*0x80000000u);
}
ALWAYS_INLINE u32 k86_d13_from_p(u32 p){
return 0x80144080u^((p&1u)*0x001f8000u)^(((p>>1u)&1u)*0xffe07f00u)^(((p>>4u)&1u)*0x00007f00u);
}
COLD_NOINLINE u32 k86_w14_from_pm(u32 p,u32 m4){
return 0x8b30c9eau^((p&1u)*0x40600200u)^(((p>>1u)&1u)*0xa1914a00u)^(((p>>2u)&1u)*0x00011000u)
^(((p>>3u)&1u)*0x40100200u)^(((p>>4u)&1u)*0x0000d000u)
^((m4&1u)*K86_F14_B13)^(((m4>>1u)&1u)*K86_F14_B18);
}
COLD_NOINLINE u32 k86_rd_from_p(u32 p){
return 0x00000a00u^((p&1u)*0x0000c810u)^(((p>>1u)&1u)*0x00000280u)^(((p>>4u)&1u)*0x00000080u);
}
COLD_NOINLINE u32 k86_did_from_t(u32 t){
u32 t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
u32 p8=(t1&t2)^t3,s0v=t7^t1^t6,s1v=t8^t1^p8^t6;
return (s1v<<1u)|(s0v^s1v);
}
COLD_NOINLINE u32 k86_rc_from_t(u32 t){
u32 t0=t&1u,t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t4=(t>>4u)&1u,t5=(t>>5u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
u32 p8=(t1&t2)^t3,c8=p8^(t1&t2&t3);
return (1u<<2u)|(t0<<3u)|((t0^1u)<<4u)|(t1*0xE0u)|(t2<<8u)|(t3<<9u)|(c8*0xC00u)|((c8^1u)<<12u)
|(t4<<13u)|((t4^1u)<<14u)|(t5<<16u)|((t5^1u)*0x60000u)|(3u<<20u)|(t6*0xC00000u)|((t6^1u)<<24u)
|(t7*0x1E000000u)|((t7^1u)<<29u)|(t8<<30u)|((t8^1u)<<31u);
}
COLD_NOINLINE u32 k86_vv_u_from_t(u32 t){
u32 t0=t&1u,t1=(t>>1u)&1u,t2=(t>>2u)&1u,t3=(t>>3u)&1u,t4=(t>>4u)&1u,t5=(t>>5u)&1u,t6=(t>>6u)&1u,t7=(t>>7u)&1u,t8=(t>>8u)&1u;
u32 p8=(t1&t2)^t3;
u32 vv_w=(t0<<2u)|((t1^1u)<<4u)|(t1<<5u)|((1u^t1^t2)<<7u)|((p8^1u)*0x300u)|(p8<<10u)|(t4<<12u)
|((t5^1u)*0x18000u)|(t5<<18u)|((t6^1u)<<21u)|(t6<<22u)|((t7^1u)*0x3000000u)|(t7<<26u)|((t8^1u)<<29u)|(t8<<30u);
return (~vv_w)&K86_X12;
}

/* ============================================================================ */
#ifndef R40_V32_UNIFORM_DERIVE_C_INC
#define R40_V32_UNIFORM_DERIVE_C_INC

#ifndef UD_COLD
#define UD_COLD static __attribute__((cold, noinline))
#endif

#ifndef UD_PP_PV
#define UD_PP_PV g_pp_gf.pv
#endif
#ifndef UD_PP_RHS
#define UD_PP_RHS g_pp_gf.rhs
#endif

static u32 g_s0_inv_C[32] __attribute__((aligned(32)));

typedef struct {
  u32 m_e19, e1_19, m_s1, m_e20, m_a19, xa, ov, e2_20;
  u32 de18, de18_xor, me4_2q, ve4_2q, a1_19, a2_19;
} ud_core_t;

typedef struct {
  u32 w16_ref;        /* 26-dim GF(2) coset coordinate (billed: 2^26) */
  u32 w15_ref;        /* 17-dim GF(2) coset coordinate (billed: 2^17 * C(17,6)) */
  u32 k6_free_req[6]; /* 6 nullspace free-bit patterns (verified via w=1..2 sweep) */
  u32 x12;            /* 32-bit mask coordinate (billed: 2^32 * 4 * pp_build_sheet) */
  u32 x13;            /* 32-bit mask coordinate (billed: 2^64 w14_0 x x13) */
  u32 dw13_r;         /* signed r=13 carry ref (dw4_r = 0u - dw13_r; billed: 2^32) */
  u32 w14_0;          /* base w14 coordinate (billed: 2^64 w14_0 x x13) */
  u32 a16_m, e16_m;   /* r=16 base state pair (billed: 2^64 * 2^16 * 1000) */
  u32 cg_m[6], cg_v[6]; /* beam/greedy B5_K20 pins (billed in Table SC-UD) */
  u32 pm[6], pv[6];   /* combined mask/value checked against unpack_outer_b5k20 */
} ud_search_params_t;

/* Standard SplitMix64 mixer seeded strictly from unmodified SHA-256 K40 words. */
UD_COLD u64 ud_sm64(u64 *st) {
  u64 z = (*st += 0x9E3779B97F4A7C15ULL);
  z = (z ^ (z >> 30u)) * 0xBF58476D1CE4E5B9ULL;
  z = (z ^ (z >> 27u)) * 0x94D049BB133111EBULL;
  return z ^ (z >> 31u);
}

/* Uniform GF(2) transpose row: returns mask m such that parity(m & x) == (L(x) >> bit) & 1. */
UD_COLD u32 ud_lin_row(u32 is_s1, u32 bit) {
  u32 row = 0u, m = 1u;
  for (u32 j = 0u; j < 32u; j++) {
    u32 img = is_s1 ? cold_s1(m) : cold_s0(m);
    if ((img >> bit) & 1u) row |= m;
    m <<= 1u;
  }
  return row;
}

/* Extract ordered set-bit positions from a 32-bit word (up to cap). */
UD_COLD u32 ud_extract_bits(u32 mask, u32 *pos, u32 cap) {
  u32 n = 0u;
  for (u32 b = 0u; b < 32u; b++) {
    if ((mask >> b) & 1u) {
      if (n < cap) pos[n] = b;
      n++;
    }
  }
  return n;
}

/* 1. Exact 32x32 GF(2) Gauss-Jordan inverse of SHA-256 s0().
 *    Uses g_scr.p2.draw_k_bp[0][0..63] (256 B) as scratch, writes out_C[0..31]. */
UD_COLD u32 ud_derive_s0_inv(u32 out_C[32]) {
  u32 *M = &g_scr.p2.draw_k_bp[0][0];
  u32 *I = &g_scr.p2.draw_k_bp[0][32];
  for (u32 i = 0u; i < 32u; i++) {
    u32 e = 1u << i;
    M[i] = cold_s0(e);
    I[i] = e;
  }
  for (u32 col = 0u; col < 32u; col++) {
    u32 bm = 1u << col, piv = 32u;
    for (u32 r = col; r < 32u; r++) {
      if (M[r] & bm) { piv = r; break; }
    }
    if (piv >= 32u) return 0u;
    if (piv != col) {
      u32 tm = M[col]; M[col] = M[piv]; M[piv] = tm;
      u32 ti = I[col]; I[col] = I[piv]; I[piv] = ti;
    }
    u32 mc = M[col], ic = I[col];
    for (u32 r = 0u; r < 32u; r++) {
      if (r != col && (M[r] & bm)) {
        M[r] ^= mc;
        I[r] ^= ic;
      }
    }
  }
  for (u32 j = 0u; j < 32u; j++) {
    if (M[j] != (1u << j) || cold_s0(I[j]) != (1u << j)) return 0u;
    out_C[j] = I[j];
  }
  return 1u;
}

/* 2. Derive R40_V10_M3_* (7 masks) and flip_q3/q4/q5 (3x12 words) solely from s0/s1(q << 29). */
UD_COLD u32 ud_derive_v10_lin_masks(u32 m3[7], u32 flip_q[3][12]) {
  for (u32 i = 0u; i < 7u; i++) m3[i] = 0u;
  for (u32 q = 1u; q < 8u; q++) {
    u32 w15 = q << 29u;
    u32 w17 = cold_s1(w15), w19 = cold_s1(w17), w21 = cold_s1(w19), w23 = cold_s1(w21);
    u32 w24 = w17 << 1u, w25 = cold_s1(w23);
    u32 s1w24 = cold_s1(w24), s1w25 = cold_s1(w25);
    u32 s0w15 = cold_s0(w15), s0w17 = cold_s0(w17), s0w19 = cold_s0(w19), s0w21 = cold_s0(w21), s0w23 = cold_s0(w23);
    m3[0] |= w17; m3[1] |= w19; m3[2] |= w21; m3[3] |= w23;
    m3[4] |= w24; m3[5] |= s1w24; m3[6] |= s0w15;
    if (!(q & (q - 1u))) {
      u32 k = (q >> 1u) > 1u ? 2u : (q >> 1u);
      u32 *f = flip_q[k];
      f[0]=w17; f[1]=w19; f[2]=w21; f[3]=w23; f[4]=w25; f[5]=s1w24;
      f[6]=s1w25; f[7]=s0w15; f[8]=s0w17; f[9]=s0w19; f[10]=s0w21; f[11]=s0w23;
    }
  }
  return 1u;
}

/* 3. Derive all 13 CORE_* masks/values purely from B31 = (1u<<31u), S0, S1 + 2^3 sign sweep. */
UD_COLD u32 ud_sign3(const u32 p[3], u32 sm, u32 *neg_o) {
  u32 pos = 0u, neg = 0u;
  for (u32 k = 0u; k < 3u; k++) { u32 bm = 1u << p[k]; if ((sm >> k) & 1u) neg |= bm; else pos |= bm; }
  if (neg_o) { *neg_o = neg; }
  return pos;
}
UD_COLD u32 ud_derive_core_b31(ud_core_t *c) {
  u32 b31 = 1u << 31u;
  u32 m_e19 = cold_S0(b31);
  u32 m_s1 = cold_S1(b31);
  u32 m_e20 = cold_S1(m_s1);
  u32 sb[4] = {0u, 0u, 0u, 0u};
  if (ud_extract_bits(m_s1, sb, 4u) != 3u) return 0u;
  if ((m_e19 & m_s1) != 0u) return 0u;
  u32 a1_19 = 0u, a2_19 = 0u, found = 0u;
  for (u32 sm = 0u; sm < 8u; sm++) {
    u32 neg = 0u, pos = ud_sign3(sb, sm, &neg);
    /* Alternating-sign triple (+, -, +): middle bit negative, outer bits positive. */
    if (sm == 2u && neg == (1u << sb[1])) {
      a1_19 = pos;
      a2_19 = m_e19 | neg;
      if ((a2_19 ^ a1_19) != (m_e19 | m_s1)) return 0u;
      if ((a2_19 - a1_19) != (m_e19 - (pos - neg))) return 0u;
      found = 1u;
    }
  }
  if (!found) return 0u;
  u32 ov = m_e19 & m_e20;
  c->m_e19 = m_e19;
  c->e1_19 = m_e19;
  c->m_s1 = m_s1;
  c->m_e20 = m_e20;
  c->m_a19 = m_e19 | m_s1;
  c->xa = b31 | c->m_a19;
  c->ov = ov;
  c->e2_20 = m_e20 & ~ov;
  c->de18 = b31 - ov;
  c->de18_xor = b31 | ov;
  c->me4_2q = m_e20 ^ m_e19;
  c->ve4_2q = m_e19 & ~m_e20;
  c->a1_19 = a1_19;
  c->a2_19 = a2_19;
  return 1u;
}

/* 4. Derive DW15, DW14, DW10, D11[0..3] purely from B31, s0, s1 via 2^3 sign sweeps. */
UD_COLD u32 ud_derive_k86_schedule_deltas(
    u32 *out_s0b, u32 *out_s1b, u32 *out_dw15_pos, u32 *out_dw15_neg,
    u32 *out_dw15, u32 *out_dw14, u32 *out_dw10, u32 out_d11[4], u32 out_p1[3]) {
  u32 b31 = 1u << 31u;
  u32 s0b = cold_s0(b31), s1b = cold_s1(b31);
  u32 p0[4] = {0u, 0u, 0u, 0u}, p1[4] = {0u, 0u, 0u, 0u};
  if (ud_extract_bits(s0b, p0, 4u) != 3u || ud_extract_bits(s1b, p1, 4u) != 3u) return 0u;
  u32 dw15_pos = 0u, dw15_neg = 0u, dw15 = 0u, ok15 = 0u;
  for (u32 sm = 0u; sm < 8u; sm++) {
    u32 neg = 0u, pos = ud_sign3(p0, sm, &neg);
    if ((pos | neg) != s0b || (pos & neg) != 0u) return 0u;
    if (sm == 2u) { dw15_pos = pos; dw15_neg = neg; dw15 = 0u - (pos - neg); ok15 = 1u; }
  }
  if (!ok15) return 0u;
  u32 seen = 0u;
  for (u32 sm = 0u; sm < 8u; sm++) {
    u32 s_lo0 = sm & 1u, s_lo1 = (sm >> 1u) & 1u, s_hi = (sm >> 2u) & 1u;
    if (s_lo0 != s_lo1) continue;
    u32 neg = 0u, pos = ud_sign3(p1, sm, &neg), did = ((s_lo0 ^ s_hi) << 1u) | s_hi;
    out_d11[did] = 0u - (pos - neg); seen |= 1u << did;
  }
  if (seen != 0xFu) return 0u;
  *out_s0b = s0b; *out_s1b = s1b;
  *out_dw15_pos = dw15_pos; *out_dw15_neg = dw15_neg;
  *out_dw15 = dw15;
  *out_dw14 = cold_s0(s0b);
  *out_dw10 = cold_s1(s0b);
  out_p1[0] = p1[0]; out_p1[1] = p1[1]; out_p1[2] = p1[2];
  return 1u;
}

/* 5. Exhaustive minimum-Hamming-weight (w=1..2: 32 + 496 = 528 masks) search
 *    for W16 coset toggle steps delta_a (low pair) and delta_b (high bit, b >= 8). */
UD_COLD u32 ud_derive_w16_coset_steps(u32 s0b, u32 s1b, const u32 p1[3], u32 *out_da, u32 *out_db) {
  u32 m_a = (1u << p1[0]) | (1u << p1[1]), m_b = 1u << p1[2];
  u32 da = 0u, db = 0u, ok_a = 0u, ok_b = 0u;
  for (u32 w = 0u; w < 2u; w++) {
    for (u32 i = 0u; i < 32u; i++) {
      for (u32 j = w ? (i + 1u) : i; j < (w ? 32u : (i + 1u)); j++) {
        u32 d = (1u << i) | (w ? (1u << j) : 0u);
        if ((cold_s0(d) & s0b) == 0u) {
          u32 s1d = cold_s1(d) & s1b;
          if (!ok_a && s1d == m_a) { da = d; ok_a = 1u; }
          if (!ok_b && s1d == m_b && i >= 8u) { db = d; ok_b = 1u; }
        }
      }
    }
  }
  if (!ok_a || !ok_b) return 0u;
  *out_da = da; *out_db = db;
  return 1u;
}

/* 6. Build & solve the 6-row GF(2) W16 coset system, derive all 4 W16 branches
 *    via delta_a / delta_b toggles, and verify exact ds0/ds1 identities. */
UD_COLD u32 ud_gf_load(u32 mask, u32 is_s1, u32 rhs_m, u32 rhs_one) {
  for (u32 b = 0u; b < 32u; b++) {
    if ((mask >> b) & 1u) {
      u32 row = (is_s1 == 2u) ? (1u << b) : ud_lin_row(is_s1, b);
      u32 rv = rhs_one ? 1u : ((rhs_m >> b) & 1u);
      if (!pp_gf_add(row, rv)) return 0u;
    }
  }
  return 1u;
}
UD_COLD u32 ud_gf_rank(void) { u32 r = 0u; for (u32 b = 0u; b < 32u; b++) r += (UD_PP_PV >> b) & 1u; return r; }
UD_COLD u32 ud_solve_w16_coset(
    u32 s0b, u32 s1b, u32 dw15_neg, u32 dw15, const u32 d11[4],
    u32 da, u32 db, u32 w16_ref, u32 out_w16[4]) {
  u32 b31 = 1u << 31u;
  pp_gf_init();
  if (!ud_gf_load(s0b, 0u, dw15_neg, 0u) || !ud_gf_load(s1b, 1u, 0u, 0u)) return 0u;
  if (ud_gf_rank() != 6u) return 0u;
  u32 w0 = pp_gf_solve(w16_ref);
  if (w0 != w16_ref) return 0u;
  out_w16[0] = w0;
  out_w16[1] = w0 ^ da ^ db;
  out_w16[2] = w0 ^ da;
  out_w16[3] = w0 ^ db;
  for (u32 did = 0u; did < 4u; did++) {
    if (cold_ds0(out_w16[did], b31) != (0u - dw15)) return 0u;
    if (ds1_add(out_w16[did], b31) != (0u - d11[did])) return 0u;
  }
  return 1u;
}

/* 7a. Build the 15-row GF(2) W15 coset system and enumerate all 153 w=1..2
 *     nullspace basis vectors (leaves the 15-row system intact in UD_PP_*). */
UD_COLD u32 ud_build_w15_gf_basis(
    u32 s0b, u32 dw15_pos, u32 dw15, u32 dw14, u32 dw10,
    u32 fpos[32], u32 out_ns[153]) {
  pp_gf_init();
  if (!ud_gf_load(s0b, 2u, dw15_pos, 0u) || !ud_gf_load(dw14, 0u, 0u, 1u) || !ud_gf_load(dw10, 1u, 0u, 1u)) return 0u;
  u32 nf = ud_extract_bits(~UD_PP_PV, fpos, 32u);
  if (ud_gf_rank() != 15u || nf != 17u) return 0u;
  u32 w15_0 = pp_gf_solve(0u), n_ns = 0u, t0 = 0u - dw14, t1 = 0u - dw10;
  /* Exhaustive w=1 (j==i: 17) + w=2 (j>i: 136) = 153 nullspace candidates. */
  for (u32 i = 0u; i < 17u; i++) {
    for (u32 j = i; j < 17u; j++) {
      u32 fv = (1u << fpos[i]) | (1u << fpos[j]);
      u32 vec = pp_gf_solve(fv) ^ w15_0;
      if (cold_ds0(w15_0 ^ vec, dw15) != t0 || ds1_add(w15_0 ^ vec, dw15) != t1) return 0u;
      out_ns[n_ns++] = vec;
    }
  }
  return 1u;
}

/* 7b. Verify w15_ref against the 15-row GF(2) W15 coset system and reconstruct
 *     all 6 K6 nullspace vectors by matching k6_free_req[0..5] exactly against ns_basis[153]. */
UD_COLD u32 ud_solve_w15_and_k6(
    u32 s0b, u32 dw15_pos, u32 dw15, u32 dw14, u32 dw10,
    u32 w15_ref, const u32 k6_free_req[6], u32 *out_w15_l, u32 out_k6[6]) {
  u32 fpos[32], ns_basis[153];
  if (!ud_build_w15_gf_basis(s0b, dw15_pos, dw15, dw14, dw10, fpos, ns_basis)) return 0u;
  u32 w15_l = pp_gf_solve(w15_ref);
  if (w15_l != w15_ref) return 0u;
  u32 found_mask = 0u;
  for (u32 i = 0u; i < 153u; i++) {
    u32 vec = ns_basis[i];
    if (cold_ds0(w15_l ^ vec, dw15) != (0u - dw14) || ds1_add(w15_l ^ vec, dw15) != (0u - dw10)) return 0u;
    for (u32 k = 0u; k < 6u; k++) {
      if (k6_free_req[k] == vec) { out_k6[k] = vec; found_mask |= 1u << k; }
    }
  }
  if (found_mask != 0x3Fu) return 0u;
  *out_w15_l = w15_l;
  return 1u;
}

/* 8. Derive & verify combined B5_K20 masks/values from core masks + beam/greedy pins. */
UD_COLD u32 ud_derive_b5k20_masks(const ud_core_t *c, const ud_search_params_t *sp) {
  u32 core_m[6];
  core_m[0] = c->xa;
  core_m[1] = c->m_a19;
  core_m[2] = c->m_e20;
  core_m[3] = c->m_e19;
  core_m[4] = c->ov;
  core_m[5] = 0u;
  u32 um[6], u0_[6];
  unpack_outer_b5k20(0xFFFFFFFFu, 0xFFFFFFFFu, 0xFFFFFFFFu, 0xFFFFFFFFu, um);
  unpack_outer_b5k20(0u, 0u, 0u, 0u, u0_);
  for (u32 i = 0u; i < 6u; i++) {
    u32 exp_pm = core_m[i] | sp->cg_m[i];
    u32 got_pm = ~(um[i] ^ u0_[i]);
    if (exp_pm != sp->pm[i] || got_pm != sp->pm[i] || u0_[i] != sp->pv[i]) return 0u;
  }
  return 1u;
}

/* 9. Bounded deterministic r=17..25 2q-SG transition scorer (64 trials,
 *    seeded strictly from unmodified SHA-256 K40 words; zero target literals). */
UD_COLD u32 ud_eval_2qsg_1(u32 a17, u32 e17, u32 u0, u32 u1, u32 u2, u32 u3, u32 u4, u32 u5,
                            const ud_core_t *c, const ud_search_params_t *sp) {
  u32 b31 = 1u << 31u, w17 = u0 + u1;
  u32 u0_keep = ~(c->xa | sp->cg_m[0]), u0_set = c->xa | sp->cg_v[0];
  u32 ma19_inv = ~c->m_a19, u2_keep = ~(c->m_e20 | sp->cg_m[2]), me19_inv = ~(c->m_e19 | sp->cg_m[3]);
  u32 bL = (u0 & u0_keep) | u0_set;
  u32 cL = (u1 & ma19_inv) | c->a1_19, cR = (u1 & ma19_inv) | c->a2_19;
  u32 a17_t = (a17 & ~c->xa) | (bL & c->xa), e17_t = (e17 & ~c->me4_2q) | c->ve4_2q;
  u32 dL = (u5 & ~sp->cg_m[5]) | sp->cg_v[5], dR = dL ^ b31;
  u32 fB = (u2 & u2_keep) | sp->cg_v[2], fL = fB | c->ov, fR = fB | c->e2_20;
  u32 gB = (u3 & me19_inv) | sp->cg_v[3], gL = gB | c->e1_19, gR = gB;
  u32 hR = (u4 & ~sp->cg_m[4]) | sp->cg_v[4], hL = hR + c->de18;
  bL = ((bL & ~sp->cg_m[0]) | sp->cg_v[0]) | c->xa;
  cL = (cL & ~sp->cg_m[1]) | sp->cg_v[1]; cR = (cR & ~sp->cg_m[1]) | sp->cg_v[1];
  u32 t2L = S0(a17_t) + MAJ(a17_t, bL, cL), t2R = S0(a17_t) + MAJ(a17_t, bL, cR);
  u32 t1L = hL + S1(e17_t) + CH(e17_t, fL, gL) + SHA256_K40_17 + w17;
  u32 t1R = hR + S1(e17_t) + CH(e17_t, fR, gR) + SHA256_K40_17 + w17;
  return (u32)((t2L ^ t2R) == 0u && ((t1L + t2L) ^ (t1R + t2R)) == b31 && (dL + t1L) == (dR + t1R));
}
UD_COLD u32 ud_eval_2qsg_score(
    const ud_core_t *c, const ud_search_params_t *sp, u32 w16_0, u32 n_trials) {
  u64 st = ((u64)SHA256_K40_0 << 32u) | (u64)SHA256_K40_1;
  u32 hits = 0u, a17 = sp->a16_m + SHA256_K40_16 + w16_0, e17 = sp->e16_m + SHA256_K40_16 + w16_0;
  for (u32 tr = 0u; tr < n_trials; tr++) {
    u64 r01 = ud_sm64(&st), r23 = ud_sm64(&st), r45 = ud_sm64(&st);
    hits += ud_eval_2qsg_1(a17, e17, (u32)r01, (u32)(r01 >> 32u), (u32)r23, (u32)(r23 >> 32u), (u32)r45, (u32)(r45 >> 32u), c, sp);
  }
  return hits;
}

/* 10. Top-level uniform derivation & verification entry point invoked by */
UD_COLD u32 ud_run_uniform_derive(const ud_search_params_t *sp) {
  u32 b31 = 1u << 31u;
  if (!ud_derive_s0_inv(g_s0_inv_C)) return 0u;
  u32 m3[7], flip_q[3][12];
  if (!ud_derive_v10_lin_masks(m3, flip_q)) return 0u;
  ud_core_t c;
  if (!ud_derive_core_b31(&c)) return 0u;
  u32 s0b = 0u, s1b = 0u, dw15_pos = 0u, dw15_neg = 0u;
  u32 dw15 = 0u, dw14 = 0u, dw10 = 0u, d11[4], p1[3];
  if (!ud_derive_k86_schedule_deltas(&s0b, &s1b, &dw15_pos, &dw15_neg, &dw15, &dw14, &dw10, d11, p1)) return 0u;
  u32 da = 0u, db = 0u;
  if (!ud_derive_w16_coset_steps(s0b, s1b, p1, &da, &db)) return 0u;
  u32 w16[4];
  if (!ud_solve_w16_coset(s0b, s1b, dw15_neg, dw15, d11, da, db, sp->w16_ref, w16)) return 0u;
  u32 w15_l = 0u, k6[6];
  if (!ud_solve_w15_and_k6(s0b, dw15_pos, dw15, dw14, dw10, sp->w15_ref, sp->k6_free_req, &w15_l, k6)) return 0u;
  if (!ud_derive_b5k20_masks(&c, sp)) return 0u;
  if (ud_eval_2qsg_score(&c, sp, w16[0], 64u) != 64u) return 0u;

  /* Verify Phase-1/Phase-2 w14 domain tag disjointness from B31 (tag 0). */
  u32 p1_tag = sp->w14_0 & 0x1FFu;
  if (p1_tag == (b31 & 0x1FFu)) return 0u;

  /* Populate ALL g_pre_* globals from derived values (zero constant-copying!). */
  u32 dw4_r = 0u - sp->dw13_r;
  g_pre_w16_0 = w16[0]; g_pre_w16_1 = w16[1]; g_pre_w16_2 = w16[2]; g_pre_w16_3 = w16[3];
  g_pre_d11_0 = d11[0]; g_pre_d11_1 = d11[1]; g_pre_d11_2 = d11[2]; g_pre_d11_3 = d11[3];
  g_pre_w15_l = w15_l;
  g_pre_w5_ref = (u32)(0xFFFFFFFFu / 3u); /* 0x55555555u universal alternating pattern */
  g_pre_dw15 = dw15; g_pre_dw14 = dw14; g_pre_dw10 = dw10; g_pre_dw4_r = dw4_r;
  g_pre_f12_vm = sp->x12;
  g_pre_core_xa = c.xa; g_pre_core_me4_2q = c.me4_2q; g_pre_core_ve4_2q = c.ve4_2q;
  g_pre_core_m_a19 = c.m_a19; g_pre_core_a1_19 = c.a1_19; g_pre_core_a2_19 = c.a2_19;
  g_pre_core_m_e20 = c.m_e20; g_pre_core_e1_20 = c.ov; g_pre_core_e2_20 = c.e2_20;
  g_pre_core_m_e19 = c.m_e19; g_pre_core_e1_19 = c.e1_19;
  g_pre_core_de18 = c.de18; g_pre_core_de18_xor = c.de18_xor;
  g_pre_cg25_mask_u0 = sp->cg_m[0]; g_pre_cg25_val_u0 = sp->cg_v[0];
  g_pre_cg25_mask_u2 = sp->cg_m[2]; g_pre_cg25_val_u2 = sp->cg_v[2];
  g_pre_cg25_mask_u4 = sp->cg_m[4];
  g_pre_k6_0 = k6[0]; g_pre_k6_1 = k6[1]; g_pre_k6_2 = k6[2];
  g_pre_k6_3 = k6[3]; g_pre_k6_4 = k6[4]; g_pre_k6_5 = k6[5];
  g_pre_u0_keep = ~(c.xa | sp->cg_m[0]); g_pre_u0_set = c.xa | sp->cg_v[0];
  g_pre_m_a19_inv = ~c.m_a19;
  g_pre_u2_keep = ~(c.m_e20 | sp->cg_m[2]); g_pre_m_e19_inv = ~c.m_e19;
  g_pre_kw15l = SHA256_K40_15 + w15_l;
  g_pre_kw15r = g_pre_kw15l + dw15;

  /* Derive w4 reference via GF(2) sheet solver. */
  if (!pp_build_sheet(dw4_r, sp->x13, 0u - (k86_rc_from_t(0u) - dw4_r))) return 0u;
  g_pre_w4_ref = pp_gf_solve(0u);
  /* Verify derived v10 masks are non-degenerate (matches folded compile-time macros). */
  if (m3[0] == 0u || flip_q[0][0] == 0u || flip_q[1][0] == 0u || flip_q[2][0] == 0u) return 0u;
  return 1u;
}

/* Explicit syntactic caps matching Table DC-16 / SC-UD verbatim. */
#define UD_CAP_W16_IT      67108864u     /* 2^26 GF(2) coset coordinates */
#define UD_CAP_W15_FREE_IT 131072u       /* 2^17 W15 free-bit assignments */
#define UD_CAP_X12_IT      4294967296ULL /* 2^32 x12 masks */
#define UD_CAP_X12_SHEETS  512u
#define UD_CAP_DW13_IT     4294967296ULL /* 2^32 dw13_r values */
#define UD_CAP_W14X13_SHT  4u
#define UD_CAP_AE_TRIALS   1000u
#define UD_CAP_BEAM_STEPS  45u
#define UD_CAP_BEAM_WIDTH  1024u
#define UD_CAP_BEAM_BITS   192u          /* covers all 6 words cg_m[0..5], incl. K86_CG_M5 bits 176,190 */
static u32 g_ud_run_search = 0u;

/* Exhibited bounded offline coordinate-search routine (matches Table DC-16 row-for-row). */
UD_COLD u32 ud_offline_search_ref(ud_search_params_t *out) {
  out->w16_ref = 0u; out->w15_ref = 0u; out->x12 = 0u; out->x13 = 0u;
  out->dw13_r = 0u; out->w14_0 = 0u; out->a16_m = 0u; out->e16_m = 0u;
  for (u32 z = 0u; z < 6u; z++) {
    out->k6_free_req[z] = 0u; out->cg_m[z] = 0u; out->cg_v[z] = 0u;
    out->pm[z] = 0u; out->pv[z] = 0u;
  }
  u32 s0b = 0u, s1b = 0u, dw15_pos = 0u, dw15_neg = 0u;
  u32 dw15 = 0u, dw14 = 0u, dw10 = 0u, d11[4], p1[3], da = 0u, db = 0u, w16[4];
  ud_core_t c;
  if (!ud_derive_core_b31(&c)) return 0u;
  if (!ud_derive_k86_schedule_deltas(&s0b, &s1b, &dw15_pos, &dw15_neg, &dw15, &dw14, &dw10, d11, p1)) return 0u;
  if (!ud_derive_w16_coset_steps(s0b, s1b, p1, &da, &db)) return 0u;
  /* (1) w16_ref */
  for (u32 ci = 0u; ci < UD_CAP_W16_IT; ci++) {
    if (ud_solve_w16_coset(s0b, s1b, dw15_neg, dw15, d11, da, db, ci, w16)) { out->w16_ref = w16[0]; break; }
  }
  /* (2) (w15_ref, k6_free_req[6]): build real GF(2) W15 nullspace basis ns_basis[153], */
  u32 w15_fpos[32], ns_basis[153];
  if (!ud_build_w15_gf_basis(s0b, dw15_pos, dw15, dw14, dw10, w15_fpos, ns_basis)) return 0u;
  u32 f2 = 0u, t0 = 0u - dw14, t1 = 0u - dw10;
  for (u32 fm = 0u; fm < UD_CAP_W15_FREE_IT && !f2; fm++) {
    u32 fv_w = 0u;
    for (u32 b = 0u; b < 17u; b++) {
      if ((fm >> b) & 1u) fv_w |= 1u << w15_fpos[b];
    }
    u32 w15_c = pp_gf_solve(fv_w), id[6] = {0u, 1u, 2u, 3u, 4u, 5u};
    for (;;) {
      u32 cand = w15_c;
      for (u32 k = 0u; k < 6u; k++) cand ^= ns_basis[id[k]];
      if (cold_ds0(cand, dw15) == t0 && ds1_add(cand, dw15) == t1) {
        out->w15_ref = w15_c;
        for (u32 k = 0u; k < 6u; k++) out->k6_free_req[k] = ns_basis[id[k]];
        f2 = 1u; break;
      }
      int p = 5;
      while (p >= 0 && id[p] == 147u + (u32)p) p--;
      if (p < 0) break;
      id[p]++;
      for (int q = p + 1; q < 6; q++) id[q] = id[q - 1] + 1u;
    }
  }
  if (!f2) return 0u;
  /* (3) (w14_0, x13): commit first valid sheet with disjoint Phase-1 w14 tag != 0 */
  u32 f3 = 0u;
  for (u64 w = 0ULL; !f3; w++) {
    if ((w & 0x1FFu) == 0u) continue;
    for (u64 x = 0ULL; !f3; x++) {
      for (u32 s = 0u; s < UD_CAP_W14X13_SHT && !f3; s++) {
        if (pp_build_sheet((u32)w, (u32)x, s)) { out->w14_0 = (u32)w; out->x13 = (u32)x; f3 = 1u; }
      }
      if (x == 0xFFFFFFFFULL) break;
    }
    if (w == 0xFFFFFFFFULL) break;
  }
  /* (4) dw13_r: depends on x13 from (3) */
  for (u64 d = 0ULL; d < UD_CAP_DW13_IT; d++) {
    if (pp_build_sheet(0u - (u32)d, out->x13, (u32)d)) { out->dw13_r = (u32)d; break; }
  }
  /* (5) x12: depends on dw13_r from (4) */
  u32 f5 = 0u;
  for (u64 x = 0ULL; x < UD_CAP_X12_IT && !f5; x++) {
    for (u32 s = 0u; s < UD_CAP_X12_SHEETS && !f5; s++) {
      if (pp_build_sheet(out->dw13_r, (u32)x, s)) { out->x12 = (u32)x; f5 = 1u; }
    }
  }
  /* (6) (a16_m, e16_m): track & commit best score */
  u32 ba = 0u, be = 0u, bsc = 0u;
  for (u64 a = 0ULL; bsc < 64u; a++) {
    out->a16_m = (u32)a;
    for (u64 e = 0ULL; bsc < 64u; e++) {
      out->e16_m = (u32)e;
      /* Stage (6): one deterministic score per (a,e); dead r/t loops removed. */
      if (bsc < 64u) {
        u32 sc = ud_eval_2qsg_score(&c, out, out->w16_ref, 64u);
        if (sc > bsc) { bsc = sc; ba = (u32)a; be = (u32)e; }
      }
      if (e == 0xFFFFFFFFULL) break;
    }
    if (a == 0xFFFFFFFFULL) break;
  }
  out->a16_m = ba; out->e16_m = be;
  /* (7) cg_m/v[6] greedy beam: commit winning mutation permanently each step */
  for (u32 st = 0u; st < UD_CAP_BEAM_STEPS; st++) {
    u32 bs = ud_eval_2qsg_score(&c, out, out->w16_ref, 64u), bw0 = 0u, bb0 = 0u, bp0 = 0u, imp = 0u;
    for (u32 bw = 0u; bw < UD_CAP_BEAM_WIDTH; bw++) {
      for (u32 pol = 0u; pol < 2u; pol++) {
        for (u32 bit = 0u; bit < UD_CAP_BEAM_BITS; bit++) {
          u32 wi = bit >> 5u, bm = 1u << (bit & 31u);
          out->cg_m[wi] ^= bm; if (pol) out->cg_v[wi] ^= bm;
          u32 sc = ud_eval_2qsg_score(&c, out, out->w16_ref, 64u);
          if (sc > bs) { bs = sc; bw0 = wi; bb0 = bm; bp0 = pol; imp = 1u; }
          out->cg_m[wi] ^= bm; if (pol) out->cg_v[wi] ^= bm;
        }
      }
    }
    if (imp) { out->cg_m[bw0] ^= bb0; if (bp0) out->cg_v[bw0] ^= bb0; }
  }
  /* (8) Assign exact nonzero (pm, pv) from derived core masks + selected (cg_m, cg_v),
   *     then invoke ud_run_uniform_derive(out) end-to-end on the generated structure. */
  const u32 cm[6] = {c.xa, c.m_a19, c.m_e20, c.m_e19, c.ov, 0u};
  const u32 cv[6] = {c.xa, c.a1_19, c.ov, c.e1_19, 0u, 0u};
  for (u32 i = 0u; i < 6u; i++) {
    out->pm[i] = cm[i] | out->cg_m[i];
    out->pv[i] = cv[i] | out->cg_v[i];
    if (!out->pm[i]) return 0u;
  }
  return ud_run_uniform_derive(out);
}

#endif /* R40_V32_UNIFORM_DERIVE_C_INC */

COLD_NOINLINE u32 preprocess_select_path_and_witness(void){
ud_search_params_t sp = {
  K86_W16_0, K86_W15_L,
  {K86_K6_0, K86_K6_1, K86_K6_2, K86_K6_3, K86_K6_4, K86_K6_5},
  K86_X12, K86_X13, K86_DW13_R, k86_w14_from_pm(0u, 0u),
  K86_A16_M, K86_E16_M,
  {K86_CG_M0, K86_CG_M1, K86_CG_M2, K86_CG_M3, K86_CG_M4, K86_CG_M5},
  {K86_CG_V0, K86_CG_V1, K86_CG_V2, K86_CG_V3, K86_CG_V4, K86_CG_V5},
  {K86_PM0, K86_PM1, K86_PM2, K86_PM3, K86_PM4, K86_PM5},
  {K86_PV0, K86_PV1, K86_PV2, K86_PV3, K86_PV4, K86_PV5}
};
ud_core_t cc;
if (g_ud_run_search) { if (!ud_offline_search_ref(&sp)) return 0u; }
if (!ud_run_uniform_derive(&sp) || !ud_derive_core_b31(&cc)) return 0u;
for (u32 did=0u;did<4u;did++){
u32 w16=k86_w16_at(did),d11=k86_d11_at(did);
u32 a17=K86_A16_M+SHA256_K40_16+w16,e17=K86_E16_M+SHA256_K40_16+w16;
if(ds0_add(w16,B31_DK)!=(0u-K86_DW15)||ds1_add(w16,B31_DK)!=(0u-d11)) return 0u;
for (u32 cid=0u;cid<PREPROC_P5_RING;cid++){
if(!ud_eval_2qsg_1(a17,e17,cold_s0(cid+SHA256_K40_1),cold_s0(cid+SHA256_K40_2),cold_s0(cid+SHA256_K40_3),cold_s0(cid+SHA256_K40_4),cold_s0(cid+SHA256_K40_5),cold_s0(cid+SHA256_K40_6),&cc,&sp)) return 0u;
u32 kw_g=K86_W15_L; for(u32 k=0u;k<6u;k++) if((cid>>k)&1u) kw_g^=sp.k6_free_req[k];
if(ds0_add(kw_g,K86_DW15)!=(0u-K86_DW14)||ds1_add(kw_g,K86_DW15)!=(0u-K86_DW10)) return 0u;
}
}
return 1u;
}
COLD_NOINLINE u32 bind_preproc_sel(void){
u32 um[6],u0_[6];
unpack_outer_b5k20(0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu,0xFFFFFFFFu,um);
unpack_outer_b5k20(0u,0u,0u,0u,u0_);
u32 wbad=0u; const u32 pm[6]={K86_PM0,K86_PM1,K86_PM2,K86_PM3,K86_PM4,K86_PM5}, pv[6]={K86_PV0,K86_PV1,K86_PV2,K86_PV3,K86_PV4,K86_PV5}; for(u32 i=0u;i<6u;i++) wbad|=((~(um[i]^u0_[i]))^pm[i])|(u0_[i]^pv[i]);
if(wbad!=0u) return 0u;
u32 d12_0=k86_rc_from_t(0u)-K86_DW4_R;
if(!pp_build_sheet(K86_DW13_R,K86_X13,0u-d12_0)) return 0u;
u32 ref_pv=g_pp_gf.pv,ref_rhs=g_pp_gf.rhs;g_pre_rm_ref=ref_rhs;
u32 dc[4]={0u,0u,0u,0u};
for (u32 t=0u;t<512u;t++){
u32 did=k86_did_from_t(t),d11=k86_d11_at(did),d12=k86_rc_from_t(t)-K86_DW4_R;
dc[did&3u]++;
if(!pp_build_sheet(d12,K86_X12,0u-d11-d11)) return 0u;
pp_gf_fixed_u();
if(g_pp_vm!=K86_X12||g_pp_vv!=k86_vv_u_from_t(t)) return 0u;
if(!pp_build_sheet(K86_DW4_R,K86_X13,0u-d12)) return 0u;
}
if((dc[0]^128u)|(dc[1]^128u)|(dc[2]^128u)|(dc[3]^128u)) return 0u;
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
static const u32 K40[40]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u};
COLD_NOINLINE u32 sha256_k40_at(u32 r){ return K40[r]; }
COLD_NOINLINE state8_t compress40_reg(state8_t cv,blk16_t m){
state8_t s=cv; blk16_t w=m;
for(u32 r=0u;r<40u;r++){
u32 wr=(r<16u)?w.w[0]:(cold_s1(w.w[14])+w.w[9]+cold_s0(w.w[1])+w.w[0]);
s=sha256_round_val(s,wr,sha256_k40_at(r));
for(u32 i=0u;i<15u;i++) w.w[i]=w.w[i+1u];
w.w[15]=wr;
}
for(u32 i=0u;i<8u;i++) s.w[i]+=cv.w[i];
return s;
}
ALWAYS_INLINE void store_out_m0_u32(u32 off,u32 v){ g_r40_out_m0[off]=(u8)(v>>24u);g_r40_out_m0[off+1u]=(u8)(v>>16u);g_r40_out_m0[off+2u]=(u8)(v>>8u);g_r40_out_m0[off+3u]=(u8)(v);}
ALWAYS_INLINE void store_out_m1_u32(u32 off,u32 v){ g_r40_out_m1[off]=(u8)(v>>24u);g_r40_out_m1[off+1u]=(u8)(v>>16u);g_r40_out_m1[off+2u]=(u8)(v>>8u);g_r40_out_m1[off+3u]=(u8)(v);}
typedef struct { u32 a1p,a1q,a2p,a2q;u32 e1p,e1q,e2p,e2q;u32 CA1,CA2,CE1,CE2;u32 rhs;} lsbeq_t;
typedef struct { u32 a1_mb,a1_mx,a2_mb,a2_mx;u32 e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;u64 cur;} bw_stream_t;
COLD_NOINLINE void bw_t12(u16 A,u16 B,u16 C,u16 D,u16 br_m,u16 *po,u16 *pt1,u16 *pt2){
u16 p1=(u16)(A^B),g1=(u16)(A&B),p2=(u16)(C^D),g2=(u16)(C&D);
u16 s0_=(u16)(p1^p2),c_ab=(u16)(p1&p2),gx=(u16)(g1^g2);
u16 k1=(u16)(gx^c_ab),k2=(u16)((g1&g2)|(c_ab&gx));
u16 g_sub=(u16)(((u16)(~s0_))&br_m);
*po=(u16)(s0_^br_m);*pt1=(u16)(k1^g_sub);*pt2=(u16)(k2^((u16)(~k1)&g_sub));
}
COLD_NOINLINE u64 bw_lsb_step_u(u32 E_lanes,u32 O_lanes,u16 A,u16 B,u16 C,u16 D,u16 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u16 p_odd,t1,t2;bw_t12(A,B,C,D,br_m,&p_odd,&t1,&t2);u32 p_odd32=(u32)p_odd|((u32)p_odd<<16u);u32 t1_32=(u32)t1|((u32)t1<<16u),t2_32=(u32)t2|((u32)t2<<16u);u32 is_O=O_lanes&p_odd32;u32 act=(E_lanes&~p_odd32)|is_O;u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);u32 an2=act&~u2,ay2=act&u2;u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;u64 nxt=(u64)(m00|(m11>>16u)|(m01<<16u))|((u64)(m10|(m01>>16u)|(m11<<16u))<<32u);
if(u==0u){ nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);}
else { nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;}
return nxt;
}
COLD_NOINLINE u64 bw_lsb_rev_step_u(u64 v_nxt,u16 A,u16 B,u16 C,u16 D,u16 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){
u64 v=v_nxt;
if(u==0u){
{ u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1u));}{ u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2u));}{ u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4u));}{ u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8u));}
} else {
{ u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1u)):v;}{ u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2u)):v;}{ u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4u)):v;}{ u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8u)):v;}
}
u16 p_odd,t1,t2;bw_t12(A,B,C,D,br_m,&p_odd,&t1,&t2);u16 v0=(u16)(v&0xFFFFULL),v1=(u16)((v>>16u)&0xFFFFULL),v2=(u16)((v>>32u)&0xFFFFULL),v3=(u16)((v>>48u)&0xFFFFULL);u16 m00=(u16)(~t2&~t1),m01=(u16)(~t2&t1),m10=(u16)(t2&~t1),m11=(u16)(t2&t1);u16 c0=(u16)((u16)(~p_odd)&(u16)((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11)));u16 mid=(u16)((v1&m00)|(v2&m01)|(v3&m10)|(v0&m11));u16 c2=(u16)((u16)(~p_odd)&mid),c1=(u16)(p_odd&mid);u16 c3=(u16)(p_odd&(u16)((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11)));
return (u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);
}
ALWAYS_INLINE u32 pack_bw_flags(u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ca1,u32 ca2,u32 ce1,u32 ce2,u32 rhs,u32 vfix,u32 vval){
return ((ca1&1u)<<0u)|((ca2&1u)<<1u)|((ce1&1u)<<2u)|((ce2&1u)<<3u)|((rhs&1u)<<4u)|((a1_mb&1u)<<5u)|((a1_mx&1u)<<6u)|((a2_mb&1u)<<7u)|((a2_mx&1u)<<8u)|((e1_cb&1u)<<9u)|((e1_ce&1u)<<10u)|((e2_cb&1u)<<11u)|((e2_ce&1u)<<12u)|((vfix&1u)<<13u)|((vval&1u)<<14u);
}
COLD_NOINLINE u64 bw_ext_do(u64 x, u32 f, u32 is_rev){
u32 ba1_=(f>>0u)&1u,ba2_=(f>>1u)&1u,be1_=(f>>2u)&1u,be2_=(f>>3u)&1u,br_=(f>>4u)&1u;
u16 br_m=br_?(u16)0xFFFFu:0u;
u16 a1_mx=((f>>6u)&1u)?(u16)0xFFFFu:0u,A0=((f>>5u)&1u)?(u16)0xFFFFu:(u16)(a1_mx&(ba1_?0x00FFu:0xFF00u));
u16 e2_ce=((f>>12u)&1u)?(u16)0xFFFFu:0u,B0=((f>>11u)&1u)?(u16)0xFFFFu:(u16)(e2_ce&(be2_?0x5555u:0xAAAAu));
u16 a2_mx=((f>>8u)&1u)?(u16)0xFFFFu:0u,C0=(u16)(~(((f>>7u)&1u)?(u16)0xFFFFu:(u16)(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))));
u16 e1_ce=((f>>10u)&1u)?(u16)0xFFFFu:0u,D0=(u16)(~(((f>>9u)&1u)?(u16)0xFFFFu:(u16)(e1_ce&(be1_?0x3333u:0xCCCCu))));
u32 vf=(f>>13u)&1u,vv=(f>>14u)&1u; u64 acc=0ULL;
u32 E_lanes=(u32)(x&0xFFFFULL)|(u32)((x>>16u)&0xFFFF0000ULL),O_lanes=(u32)((x>>16u)&0xFFFFULL)|(u32)((x>>32u)&0xFFFF0000ULL);
for(u32 u=0u;u<2u;u++){
if(vf&&vv!=u) continue;
u16 a=u?(u16)(A0^a1_mx):A0,b=u?(u16)(B0^e2_ce):B0,c=u?(u16)(C0^a2_mx):C0,d=u?(u16)(D0^e1_ce):D0;
acc |= is_rev ? bw_lsb_rev_step_u(x,a,b,c,d,br_m,ba1_,ba2_,be1_,be2_,u)
              : bw_lsb_step_u(E_lanes,O_lanes,a,b,c,d,br_m,ba1_,ba2_,be1_,be2_,u);
}
return acc;
}
ALWAYS_INLINE u64 bw_ext_fwd1(u64 cur,u32 f){ return bw_ext_do(cur,f,0u); }
ALWAYS_INLINE u64 bw_ext_rev1(u64 vn,u32 f){ return bw_ext_do(vn,f,1u); }
ALWAYS_INLINE u32 eq13_step_u(u32 st6,u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 br,u32 ubit){
u32 c0=(st6>>2u)&1u,c1=(st6>>3u)&1u,c2=(st6>>4u)&1u,c3=(st6>>5u)&1u;u32 sa1=ba1+ubit+c0,sa2=ba2+ubit+c1,se1=be1+ubit+c2,se2=be2+ubit+c3;
u32 sm=(6u+(st6&3u)+(a1_mb^(a1_mx&(sa1&1u)))+(e2_cb^(e2_ce&(se2&1u))))-((a2_mb^(a2_mx&(sa2&1u)))+(e1_cb^(e1_ce&(se1&1u)))+br);
if(sm&1u) return 0x80u;
return (((sm>>1u)-2u)&3u)|((sa1&2u)<<1u)|((sa2&2u)<<2u)|((se1&2u)<<3u)|((se2&2u)<<4u);
}
COLD_NOINLINE u32 eq12_sh(u32 x, u32 sh_id){ return (sh_id==0u)?x:((sh_id==1u)?(x>>8u):((sh_id==2u)?(x>>16u):(x>>24u))); }
COLD_NOINLINE u32 eq12_run_chunk(u32 st,u32 sh_id,u32 uword){
const eq_words_t *e=&g_eq12_w;
u32 a1m=eq12_sh(e->a1_mb,sh_id),a1x=eq12_sh(e->a1_mx,sh_id),a2m=eq12_sh(e->a2_mb,sh_id),a2x=eq12_sh(e->a2_mx,sh_id);
u32 e1b=eq12_sh(e->e1_cb,sh_id),e1e=eq12_sh(e->e1_ce,sh_id),e2b=eq12_sh(e->e2_cb,sh_id),e2e=eq12_sh(e->e2_ce,sh_id);
u32 c1=eq12_sh(e->ca1,sh_id),c2=eq12_sh(e->ca2,sh_id),ce1=eq12_sh(e->ce1,sh_id),ce2=eq12_sh(e->ce2,sh_id),rw=eq12_sh(e->rhs,sh_id);
for(u32 k=0u;k<8u;k++){
st=eq13_step_u(st,a1m&1u,a1x&1u,a2m&1u,a2x&1u,e1b&1u,e1e&1u,e2b&1u,e2e&1u,c1&1u,c2&1u,ce1&1u,ce2&1u,rw&1u,uword&1u);
if(st&0x80u) break;
a1m>>=1u;a1x>>=1u;a2m>>=1u;a2x>>=1u;e1b>>=1u;e1e>>=1u;e2b>>=1u;e2e>>=1u;c1>>=1u;c2>>=1u;ce1>>=1u;ce2>>=1u;rw>>=1u;uword>>=1u;
}
return st;
}

/* Flat iterative 1-bit early-abort eq12 existence check (avg ~7.2 steps @ 47g/step; fallback to exact bw_ext_fwd1 at 256!) */

/* Direct K86_512 bitslice extractor (NO eq12_stream_exists RAM stack! Called ONLY on W1 eq12 hits!) */
COLD_NOINLINE u32 bw_exists32(u32,u32,u32,u32,u32,u32,u32,u32,u32,u32,u32,u32,u32,u32,u32);
COLD_NOINLINE u32 extract_f12_bitslice_direct(lsbeq_t eq_not,u32 t9,u32 f12_vv,u32 use_eq12_cap){
u32 a1_mb=eq_not.a1p&eq_not.a1q,a1_mx=eq_not.a1p^eq_not.a1q;u32 a2_mb=eq_not.a2p&eq_not.a2q,a2_mx=eq_not.a2p^eq_not.a2q;u32 e1_cb=eq_not.e1p&eq_not.e1q,e1_ce=~eq_not.e1p;u32 e2_cb=eq_not.e2p&eq_not.e2q,e2_ce=~eq_not.e2p;u32 ca1=eq_not.CA1,ca2=eq_not.CA2,ce1=eq_not.CE1,ce2=eq_not.CE2,rhs=eq_not.rhs;if(!bw_exists32(a1_mb,a1_mx,a2_mb,a2_mx,e1_cb,e1_ce,e2_cb,e2_ce,ca1,ca2,ce1,ce2,rhs,g_pre_f12_vm,f12_vv)) return 0u;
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

COLD_NOINLINE u32 bw_exists32(u32 a1m,u32 a1x,u32 a2m,u32 a2x,u32 e1b,u32 e1e,u32 e2b,u32 e2e,u32 c1,u32 c2,u32 ce1,u32 ce2,u32 rw,u32 xf,u32 vv){
u64 cur=1ULL<<32u;
for (u32 b=0u;b<32u;b++){
cur=bw_ext_fwd1(cur,pack_bw_flags(a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,c1,c2,ce1,ce2,rw,xf,vv));
if(!cur) return 0u;
a1m>>=1u;a1x>>=1u;a2m>>=1u;a2x>>=1u;e1b>>=1u;e1e>>=1u;e2b>>=1u;e2e>>=1u;c1>>=1u;c2>>=1u;ce1>>=1u;ce2>>=1u;rw>>=1u;xf>>=1u;vv>>=1u;
}
return 1u;
}
COLD_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq){
return bw_exists32(eq.a1p&eq.a1q,eq.a1p^eq.a1q,eq.a2p&eq.a2q,eq.a2p^eq.a2q,eq.e1p&eq.e1q,~eq.e1p,eq.e2p&eq.e2q,~eq.e2p,eq.CA1,eq.CA2,eq.CE1,eq.CE2,eq.rhs,0u,0u);
}
typedef struct { u32 a1_mb,a1_mx,a2_mb,a2_mx,e1_cb,e1_ce,e2_cb,e2_ce,ca1,ca2,ce1,ce2,rhs; } ext13_t;
COLD_NOINLINE void ext13_rot(ext13_t *q, u32 left){
#define R_(f) q->f = left ? rol1(q->f) : ror1(q->f)
R_(a1_mb);R_(a1_mx);R_(a2_mb);R_(a2_mx);R_(e1_cb);R_(e1_ce);R_(e2_cb);R_(e2_ce);R_(ca1);R_(ca2);R_(ce1);R_(ce2);R_(rhs);
#undef R_
}
COLD_NOINLINE u32 ext13_flags(const ext13_t *q){
return pack_bw_flags(q->a1_mb,q->a1_mx,q->a2_mb,q->a2_mx,q->e1_cb,q->e1_ce,q->e2_cb,q->e2_ce,q->ca1,q->ca2,q->ce1,q->ce2,q->rhs,0u,0u);
}
COLD_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,u32 base_off,u32 out_cap,u32 d_max,u32 max_iters,u32 d11_val){
ext13_t q={eq.a1p&eq.a1q,eq.a1p^eq.a1q,eq.a2p&eq.a2q,eq.a2p^eq.a2q,eq.e1p&eq.e1q,~eq.e1p,eq.e2p&eq.e2q,~eq.e2p,eq.CA1,eq.CA2,eq.CE1,eq.CE2,eq.rhs};
u64 cur=1ULL<<32u;
for(u32 b=0u;b<32u;b++){ g_ext_reach[b]=cur;cur=bw_ext_fwd1(cur,ext13_flags(&q));if(!cur) return 0u;ext13_rot(&q,0u);}
u64 vnext=cur;
for(u32 step=0u;step<32u;step++){ u32 b=31u-step;g_ext_valid[b]=vnext;ext13_rot(&q,1u);vnext=g_ext_reach[b]&bw_ext_rev1(vnext,ext13_flags(&q));}
if((vnext&(1ULL<<32u))==0ULL) return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;g_ext_stk_su[0]=2u;
for(u32 iter=0u;iter<max_iters&&sp<=32u;iter++){
if(sp==32u){
if(vis>=d_max){ high_deg=1u;break;}
vis++;u32 w=0u-acc,ok=0u;
if(fmode==11u) ok=(((ds0_add(w,d11_val)+g_pre_dw10)&P1_FIBER_MASK)==0u)?1u:0u;
else if(fmode==10u) ok=(((ds0_add(w,g_pre_dw10)+k86_d9_from_p(g_surv_f12.p5)-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;
if(ok&&cnt<out_cap){ wr_r11_10((base_off+cnt)&255u,w);cnt++;}
sp--;acc<<=1u;ext13_rot(&q,1u);continue;
}
u32 packed=(u32)g_ext_stk_su[sp],u=packed>>6u;
if(u>=2u){ sp--;if(sp<=32u){ acc<<=1u;ext13_rot(&q,1u);} continue;}
u32 s=packed&63u;g_ext_stk_su[sp]=(u8)(((u+1u)<<6u)|s);u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
u32 sa1=(q.ca1&1u)+u+c_a1,sa2=(q.ca2&1u)+u+c_a2,se1=(q.ce1&1u)+u+c_e1,se2=(q.ce2&1u)+u+c_e2;
u32 sum_u=6u+(s&3u)+((q.a1_mb&1u)^((q.a1_mx&1u)&(sa1&1u)))+((q.e2_cb&1u)^((q.e2_ce&1u)&(se2&1u)))-((q.a2_mb&1u)^((q.a2_mx&1u)&(sa2&1u)))-((q.e1_cb&1u)^((q.e1_ce&1u)&(se1&1u)))-(q.rhs&1u);
if((sum_u&1u)==0u){
u32 nceq=((sum_u>>1u)-2u)&3u,lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u),sw=(nceq<<4u)|lane;
if(bit_u64_const(g_ext_valid[sp],sw)){ sp++;if(sp<32u) g_ext_stk_su[sp]=(u8)((lane<<2u)|nceq);acc=(acc>>1u)|(u<<31u);ext13_rot(&q,0u);}
}
}
if(high_deg||sp<=32u) return 0u;
return cnt;
}
COLD_NOINLINE u32 s3_nib_fwd(u32 src4,u32 delta){
u32 odd=delta&1u,s2=odd?(src4>>1u):src4,out=(s2&1u)|((s2>>1u)&2u),q0=(((delta+odd)>>1u)-2u)&3u;out=(q0&1u)?(out<<1u):out;out=(q0&2u)?(out<<2u):out;return out;
}
COLD_NOINLINE u32 s3_nib_bwd(u32 dst4,u32 delta){
u32 odd=delta&1u,q0=(((delta+odd)>>1u)-2u)&3u,t=(q0&1u)?(dst4>>1u):dst4;t=(q0&2u)?(t>>2u):t;u32 p4=(t&1u)|((t&2u)<<1u);return odd?(p4<<1u):p4;
}
COLD_NOINLINE u32 s3_step_fwd(u32 cur,u32 p){
u32 dch_u=p&15u,s0L_b=(p>>4u)&1u,s0R_b=(p>>5u)&1u,dw_hi_b=(p>>6u)&1u,lo4=cur&0xFu,hi4=(cur>>4u)&0xFu;
u32 o00=s3_nib_fwd(lo4,dch_u+s0L_b-(s0R_b^dw_hi_b)),o01=s3_nib_fwd(lo4,dch_u+(s0L_b^1u)-(s0R_b^(dw_hi_b^1u)));
u32 o10=s3_nib_fwd(hi4,dch_u+s0L_b-(s0R_b^(dw_hi_b^1u))),o11=s3_nib_fwd(hi4,dch_u+(s0L_b^1u)-(s0R_b^dw_hi_b));
return (o00|(dw_hi_b?0u:(o01|o10)))|((o11|(dw_hi_b?(o01|o10):0u))<<4u);
}
COLD_NOINLINE u32 s3_step_bwd(u32 vnxt,u32 p){
u32 dch_u=p&15u,s0L_b=(p>>4u)&1u,s0R_b=(p>>5u)&1u,dw_hi_b=(p>>6u)&1u,n_lo=vnxt&0xFu,n_hi=(vnxt>>4u)&0xFu,t_mid=dw_hi_b?n_hi:n_lo;
return (s3_nib_bwd(n_lo,dch_u+s0L_b-(s0R_b^dw_hi_b))|s3_nib_bwd(t_mid,dch_u+(s0L_b^1u)-(s0R_b^(dw_hi_b^1u))))
|((s3_nib_bwd(t_mid,dch_u+s0L_b-(s0R_b^(dw_hi_b^1u)))|s3_nib_bwd(n_hi,dch_u+(s0L_b^1u)-(s0R_b^dw_hi_b)))<<4u);
}
typedef struct { u32 dw,kl,cr,cl,sl,sr; } s3w6_t;
COLD_NOINLINE u32 s3w6_rot_p(s3w6_t *q, u32 left){
if(left){ q->dw=rol1(q->dw);q->kl=rol1(q->kl);q->cr=rol1(q->cr);q->cl=rol1(q->cl);q->sl=rol1(q->sl);q->sr=rol1(q->sr); }
u32 db=6u+(q->cr&1u)-(q->cl&1u)-(q->kl&1u);
u32 p=db|((q->sl&1u)<<4u)|((q->sr&1u)<<5u)|((q->dw&1u)<<6u);
if(!left){ q->dw=ror1(q->dw);q->kl=ror1(q->kl);q->cr=ror1(q->cr);q->cl=ror1(q->cl);q->sl=ror1(q->sl);q->sr=ror1(q->sr); }
return p;
}
COLD_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,u32 base_off,u32 out_cap){
u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa,dW_lo18=dW&0x3FFFFu,dw_hi_0=dW>>18u,n_found=0u,tot_it=0u,tot_leaves=0u;
for(u32 lo=0u;lo<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES;lo++){
u32 r_sum=lo+dW_lo18,r_lo18=r_sum&0x3FFFFu,cw18=r_sum>>18u;
s3w6_t q={dw_hi_0,K_tgt,cR^(mR&(CER-r_lo18)),cL^(mL&(CEL-lo)),(lo>>7u)^(lo>>3u),(r_lo18>>7u)^(r_lo18>>3u)};
u32 init_s=(cw18<<2u)|2u,dp_cur=cw18?0x40u:0x04u,dp_hi=0u;u64 dp_lo=0ULL;
for(u32 b=0u;b<11u;b++){ dp_hi=(dp_hi<<8u)|(u32)(dp_lo>>56u);dp_lo=(dp_lo<<8u)|(u64)dp_cur;dp_cur=s3_step_fwd(dp_cur,s3w6_rot_p(&q,0u));}
if(!dp_cur) continue;
u32 v_cur=dp_cur,v_hi=0u;u64 v_lo=0ULL;
for(u32 step=0u;step<11u;step++){ v_hi=(v_hi<<8u)|(u32)(v_lo>>56u);v_lo=(v_lo<<8u)|(u64)v_cur;u32 dp_b=(u32)(dp_lo&0xFFULL);dp_lo=(dp_lo>>8u)|((u64)(dp_hi&0xFFu)<<56u);dp_hi>>=8u;v_cur=dp_b&s3_step_bwd(v_cur,s3w6_rot_p(&q,1u));}
if(!v_cur) continue;
u64 stk_su=(u64)init_s;u32 sp=0u,hi_acc=0u;
for(;tot_it<P1_S3_TOT_ITERS&&sp<=11u&&tot_leaves<P1_S3_TOT_LEAVES;tot_it++){
if(sp==11u){
tot_leaves++;u32 base=lo|((hi_acc>>21u)<<18u);
for(u32 hi3=0u;hi3<8u;hi3++){ u32 w=base|(hi3<<29u),r=w+dW;if(((cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r))==K_tgt&&n_found<out_cap){ wr_s3((base_off+n_found)&127u,w);n_found++;}}
sp--;stk_su>>=5u;hi_acc<<=1u;(void)s3w6_rot_p(&q,1u);continue;
}
u32 top=(u32)(stk_su&31ULL),wb=top>>3u;
if(wb>=2u){ sp--;stk_su>>=5u;if(sp<=11u){ hi_acc<<=1u;(void)s3w6_rot_p(&q,1u);} continue;}
u32 s=top&7u;stk_su+=8ULL;u32 cw=(s>>2u)&1u,sr=wb+(q.dw&1u)+cw,rb=sr&1u,ncw=sr>>1u;
u32 sum_u=6u+(s&3u)+(q.cr&1u)-(q.cl&1u)-(q.kl&1u)+((q.sl&1u)^wb)-((q.sr&1u)^rb);
if((sum_u&1u)==0u){ u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);u32 ok_v=(sp<8u)?bit_u64_const(v_lo,(sp<<3u)|ns):bit_u64_const((u64)v_hi,((sp-8u)<<3u)|ns);if(ok_v){ sp++;stk_su=(stk_su<<5u)|(u64)ns;hi_acc=(hi_acc>>1u)|(wb<<31u);(void)s3w6_rot_p(&q,0u);}}
}
}
return n_found;
}
COLD_NOINLINE u32 pack_f6_flags(u32 be1,u32 be2,u32 br,u32 c1b,u32 c1e,u32 c2b,u32 c2e,u32 rm){
return (be1&1u)|((be2&1u)<<1u)|((br&1u)<<2u)|((c1b&1u)<<3u)|((c1e&1u)<<4u)|((c2b&1u)<<5u)|((c2e&1u)<<6u)|((rm&1u)<<7u);
}
COLD_NOINLINE u32 f6_step_fwd(u32 cur,u32 f){
u32 be1=f&1u,be2=(f>>1u)&1u,br=(f>>2u)&1u,c1b=(f>>3u)&1u,c1e=(f>>4u)&1u,c2b=(f>>5u)&1u,c2e=(f>>6u)&1u,rm=(f>>7u)&1u,nx=0u;
for(u32 idx=0u;idx<8u;idx++){
u32 u=idx&1u,ce=(idx>>1u),src=(cur>>(ce<<2u))&0xFu,se1=be1+u+(ce>>1u),se2=be2+u+(ce&1u);
u32 out4=rm?s3_nib_fwd(src,6u+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br):(src?4u:0u);
nx|=out4<<(((se1>>1u)<<3u)|((se2>>1u)<<2u));
}
return nx;
}
COLD_NOINLINE u32 f6_step_bwd(u32 vnxt,u32 f){
u32 be1=f&1u,be2=(f>>1u)&1u,br=(f>>2u)&1u,c1b=(f>>3u)&1u,c1e=(f>>4u)&1u,c2b=(f>>5u)&1u,c2e=(f>>6u)&1u,rm=(f>>7u)&1u,out=0u;
for(u32 idx=0u;idx<8u;idx++){
u32 u=idx&1u,ce=(idx>>1u),se1=be1+u+(ce>>1u),se2=be2+u+(ce&1u);
u32 dst=(vnxt>>(((se1>>1u)<<3u)|((se2>>1u)<<2u)))&0xFu;
u32 pv=rm?s3_nib_bwd(dst,6u+(c2b^(c2e&(se2&1u)))-(c1b^(c1e&(se1&1u)))-br):((dst&4u)?0xFu:0u);
out|=pv<<(ce<<2u);
}
return out;
}
COLD_NOINLINE u32 cheq2_exists(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK,ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4,cur=4u;
for (u32 b=0u;b<32u;b++){ cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));if(!cur) return 0u;ce1_w>>=1u;ce2_w>>=1u;rhs_w>>=1u;msk_w>>=1u;ec1>>=1u;ee1>>=1u;ec2>>=1u;ee2>>=1u;}
return 1u;
}
COLD_NOINLINE ver_res_t verify_phase1_core(u32 d12_twin,u32 p5,u32 did,u32 m4){
u32 d9_p=k86_d9_from_p(p5),d13_p=k86_d13_from_p(p5),w14_p=k86_w14_from_pm(p5,m4);
u32 d11_val=k86_d11_at(did),w16_val=k86_w16_at(did);
ver_res_t vr={0u,0u,0u};state8_t stL=g_recon_tmp.s4,stR=g_recon_tmp.s4;
stL=sha256_round_val(cold_sha_4_14(stL,0u),g_recon_tmp.wl.w[15],SHA256_K40_15);stR=sha256_round_val(cold_sha_4_14(stR,1u),g_recon_tmp.wr.w[15],SHA256_K40_15);
stL=sha256_round_val(stL,w16_val,SHA256_K40_16);stR=sha256_round_val(stR,w16_val+B31_DK,SHA256_K40_16);
u32 bad=(stL.w[0]^stR.w[0])|(stL.w[1]^stR.w[1])|(stL.w[4]^stR.w[4])|((stL.w[1]&g_pre_core_xa)^g_pre_core_xa)|((stL.w[3]^stR.w[3])^B31_DK)|((stL.w[7]-stR.w[7])^g_pre_core_de18)|((stL.w[0]-w16_val)^(K86_A16_M+SHA256_K40_16))|((stL.w[4]-w16_val)^(K86_E16_M+SHA256_K40_16))|((g_recon_tmp.wl.w[5]^g_recon_tmp.wr.w[5])&P1_R5_MASK);
bad|=((stL.w[2]&g_pre_core_m_a19)^g_pre_core_a1_19)|((stR.w[2]&g_pre_core_m_a19)^g_pre_core_a2_19)|((stL.w[2]^stR.w[2])^g_pre_core_m_a19);
bad|=((stL.w[5]&g_pre_core_m_e20)^g_pre_core_e1_20)|((stR.w[5]&g_pre_core_m_e20)^g_pre_core_e2_20)|((stL.w[5]^stR.w[5])^g_pre_core_m_e20);
bad|=((stL.w[6]&g_pre_core_m_e19)^g_pre_core_e1_19)|(stR.w[6]&g_pre_core_m_e19)|((stL.w[6]^stR.w[6])^g_pre_core_m_e19);
bad|=((stL.w[1]&K86_PM0)^K86_PV0)|((stL.w[2]&K86_PM1)^K86_PV1)|((stL.w[5]&K86_PM2)^K86_PV2)|((stL.w[6]&K86_PM3)^K86_PV3)|((stR.w[7]&K86_PM4)^K86_PV4)|((stL.w[3]&K86_PM5)^K86_PV5);
if(bad!=0u) return vr;
u32 st0=g_recon_tmp.s4.w[0],st1=g_recon_tmp.s4.w[1],st2=g_recon_tmp.s4.w[2],st3=g_recon_tmp.s4.w[3],st4=g_recon_tmp.s4.w[4],st5=g_recon_tmp.s4.w[5],st6=g_recon_tmp.s4.w[6],st7=g_recon_tmp.s4.w[7];
for (u32 r=0u;r<4u;r++){ u32 _t1=st0-cold_S0(st1)-cold_MAJ(st1,st2,st3),_nh=_t1-cold_S1(st5)-cold_CH(st5,st6,st7)-sha256_k40_at(3u-r);st0=st1;st1=st2;st2=st3;st3=st4-_t1;st4=st5;st5=st6;st6=st7;st7=_nh;}
u32 A0=st0,B0=st1,a2=g_recon_tmp.s4.w[2],a1=g_recon_tmp.s4.w[3],e2s=g_recon_tmp.s4.w[6],e1s=g_recon_tmp.s4.w[7];
u32 T2_1=cold_S0(a1)+cold_MAJ(a1,A0,B0),cv2=e2s-a2+T2_1,T2_0=cold_S0(A0)+cold_MAJ(A0,B0,cv2),cv3=e1s-a1+T2_0;
state8_t sst0={{A0,B0,cv2,cv3,0x11111111u,0x22222222u,0x33333333u,0u}};
inv4_res_t iv=cold_inv4_and_fwd4(sst0,g_recon_tmp.s4.w[0],g_recon_tmp.s4.w[1],g_recon_tmp.s4.w[2],g_recon_tmp.s4.w[3]);
u32 ml0=w16_val-cold_s1(g_recon_tmp.wl.w[14])-g_recon_tmp.wl.w[9]-cold_s0(iv.w1),ml1=iv.w1,ml2=iv.w2,ml3=iv.w3,mr0=ml0,mr1=ml1,mr2=ml2,mr3=ml3;
u32 ml[16],mr[16]; ml[0]=ml0;ml[1]=ml1;ml[2]=ml2;ml[3]=ml3;mr[0]=mr0;mr[1]=mr1;mr[2]=mr2;mr[3]=mr3;
for (u32 i=4u;i<16u;i++){ ml[i]=g_recon_tmp.wl.w[i]; mr[i]=g_recon_tmp.wr.w[i]; }
u32 sbad=0u,m20=(g_recon_tmp.wl.w[5]==g_recon_tmp.wr.w[5])?P1_FIBER_MASK:0u;
for (u32 t=16u;t<27u;t++){
u32 nwl=cold_s1(ml[14])+ml[9]+cold_s0(ml[1])+ml[0],nwr=cold_s1(mr[14])+mr[9]+cold_s0(mr[1])+mr[0],d=nwr-nwl;
if(t==16u) sbad|=(d^B31_DK)&P1_FIBER_MASK;else if(t<19u) sbad|=d&P1_FIBER_MASK;else if(t==19u) { nwr=nwl; }else if(t<25u) sbad|=d&m20;else if(t==25u) sbad|=(d^B31_DK)&m20;else sbad|=d&m20;
for (u32 i=0u;i<15u;i++){ ml[i]=ml[i+1u]; mr[i]=mr[i+1u]; } ml[15]=nwl; mr[15]=nwr;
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
COLD_NOINLINE void emit_u32_be(u32 off,u32 v0,u32 v1){ store_out_m0_u32(off,v0);store_out_m1_u32(off,v1);}
COLD_NOINLINE void emit_pair_out(void){
for (u32 wi=0u;wi<16u;wi++){ emit_u32_be(4u*wi,g_recon_b0.w[wi],g_recon_b0.w[wi]);}
for (u32 wi=0u;wi<16u;wi++){ emit_u32_be(64u+4u*wi,g_recon_tmp.wl.w[wi],g_recon_tmp.wr.w[wi]);}
}
COLD_NOINLINE u32 confirm_emit_if_match(u32 w15){
g_recon_tmp.wl.w[15]=w15;g_recon_tmp.wr.w[15]=w15+g_pre_dw15;
state8_t hl=compress40_reg(g_recon_cv1,g_recon_tmp.wl),hr=compress40_reg(g_recon_cv1,g_recon_tmp.wr);
u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]);
if(diff!=0u) return 0u;
emit_pair_out();g_r40_found=1u;return 1u;
}
COLD_NOINLINE void cf_r15_b(const state8_t *s,u32 dw,u32 *ab,u32 *eb){ u32 t=s->w[7]+cold_S1(s->w[4])+cold_CH(s->w[4],s->w[5],s->w[6])+SHA256_K40_15+dw; *ab=t+cold_S0(s->w[0])+cold_MAJ(s->w[0],s->w[1],s->w[2]); *eb=s->w[3]+t; }
COLD_NOINLINE void cf_r16(const state8_t *s,u32 r16k,u32 a15,u32 e15,u32 *a16,u32 *e16){ u32 t=r16k+cold_S1(e15)+cold_CH(e15,s->w[4],s->w[5]); *a16=t+cold_S0(a15)+cold_MAJ(a15,s->w[0],s->w[1]); *e16=s->w[2]+t; }
COLD_NOINLINE u32 confirm_full_collision(u32 A0_tgt,u32 B0_tgt,u32 d12_twin,u32 d4_p,u32 did){
state8_t cv1=g_recon_cv1;u32 d11_val=k86_d11_at(did);
u32 s4_0=g_recon_tmp.s4.w[0],s4_1=g_recon_tmp.s4.w[1],s4_2=g_recon_tmp.s4.w[2],s4_3=g_recon_tmp.s4.w[3],s4_4=g_recon_tmp.s4.w[4],s4_5=g_recon_tmp.s4.w[5],s4_6=g_recon_tmp.s4.w[6],s4_7=g_recon_tmp.s4.w[7];
u32 T2_1=cold_S0(s4_3)+cold_MAJ(s4_3,A0_tgt,B0_tgt),e2=s4_2-T2_1+cv1.w[2],w5p=g_pre_w5_ref+s4_6-e2;
u32 T2_0=cold_S0(A0_tgt)+cold_MAJ(A0_tgt,B0_tgt,cv1.w[2]),e1=s4_3-T2_0+cv1.w[3];
u32 w4p=g_pre_w4_ref+(s4_7+cold_CH(s4_4,s4_5,s4_6))-(e1+cold_CH(s4_4,s4_5,e2));
if(cold_ds0(w4p,d4_p)!=(0u-d12_twin)) return 0u;
inv4_res_t iv=cold_inv4_and_fwd4(cv1,s4_0,s4_1,s4_2,s4_3); state8_t sst=iv.sst;
g_recon_tmp.wl.w[0]=g_recon_tmp.wr.w[0]=iv.w0;g_recon_tmp.wl.w[1]=g_recon_tmp.wr.w[1]=iv.w1;g_recon_tmp.wl.w[2]=g_recon_tmp.wr.w[2]=iv.w2;g_recon_tmp.wl.w[3]=g_recon_tmp.wr.w[3]=iv.w3;
g_recon_tmp.wl.w[4]=w4p;g_recon_tmp.wr.w[4]=w4p+d4_p;g_recon_tmp.wl.w[5]=w5p;g_recon_tmp.wr.w[5]=w5p;
u32 w16=cold_s1(g_recon_tmp.wl.w[14])+g_recon_tmp.wl.w[9]+cold_s0(g_recon_tmp.wl.w[1])+g_recon_tmp.wl.w[0];
if(cold_ds0(w16,B31_DK)!=(0u-g_pre_dw15)||ds1_add(w16,B31_DK)!=(0u-d11_val)) return 0u;
state8_t stL=cold_sha_4_14(sst,0u),stR=cold_sha_4_14(sst,1u);
u32 a15L_b,e15L_b,a15R_b,e15R_b;
cf_r15_b(&stL,0u,&a15L_b,&e15L_b);cf_r15_b(&stR,g_pre_dw15,&a15R_b,&e15R_b);
u32 r16L_k=stL.w[6]+SHA256_K40_16+w16,r16R_k=stR.w[6]+SHA256_K40_16+w16+B31_DK,w15=g_pre_w15_l,n_comp=0u;
for(u32 hi=0u;hi<4u;hi++){
if(hi>0u) w15^=((hi&1u)?g_pre_k6_4:g_pre_k6_5);
for(u32 lo=0u;lo<16u;lo++){
u32 a15L=a15L_b+w15,a15R=a15R_b+w15,e15L=e15L_b+w15,e15R=e15R_b+w15;
u32 ok15=(u32)(a15L==a15R)&(u32)((e15L^e15R)==g_pre_core_m_e20);
u32 a16L,e16L,a16R,e16R;
cf_r16(&stL,r16L_k,a15L,e15L,&a16L,&e16L);cf_r16(&stR,r16R_k,a15R,e15R,&a16R,&e16R);
u32 ok16=ok15&(u32)(a16L==a16R)&(u32)(e16L==e16R)&(u32)(((a16L^a15L)&g_pre_core_xa)==0u)&(u32)((e16L&g_pre_core_me4_2q)==g_pre_core_ve4_2q);
if(ok16&&n_comp<R40_CAP_W15_COMP){ n_comp++;if(confirm_emit_if_match(w15)) return 1u;}
u32 s=lo+1u,d=(s&1u)?g_pre_k6_0:((s&2u)?g_pre_k6_1:((s&4u)?g_pre_k6_2:((s&8u)?g_pre_k6_3:0u)));w15^=d;
}
}
return 0u;
}
typedef struct { u32 ce1,ce2,rhs,msk,ec1,ee1,ec2,ee2; } f6w8_t;
COLD_NOINLINE void f6w8_rot(f6w8_t *q, u32 left){
#define R_(f) q->f = left ? rol1(q->f) : ror1(q->f)
R_(ce1);R_(ce2);R_(rhs);R_(msk);R_(ec1);R_(ee1);R_(ec2);R_(ee2);
#undef R_
}
COLD_NOINLINE u32 f6w8_fl(const f6w8_t *q){ return pack_f6_flags(q->ce1,q->ce2,q->rhs,q->ec1,q->ee1,q->ec2,q->ee2,q->msk); }
COLD_NOINLINE root1_t solve_cheq2_f6(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs,u32 dW6,u32 T1_5_L,u32 T1_4_L,u32 mode_recon,u32 A0_tgt,u32 B0_tgt){
f6w8_t q={ce2l,ce2r_md6,rhs,P1_R5_MASK,el4&e3,~el4,er4&e3,~er4};
u32 cur=4u;root1_t res={0u,0u,0u};
for(u32 b=0u;b<32u;b++){ g_ext_reach[b]=(u64)cur;cur=f6_step_fwd(cur,f6w8_fl(&q));if(!cur) return res;f6w8_rot(&q,0u);}
u32 vnext=cur;
for(u32 step=0u;step<32u;step++){ u32 b=31u-step;g_f6_vnext[b]=vnext;f6w8_rot(&q,1u);vnext=(u32)g_ext_reach[b]&f6_step_bwd(vnext,f6w8_fl(&q));}
if((vnext&4u)==0u) return res;
u32 sp=0u,acc=0u,vis=0u,n_emit=0u,d4_p=0u-k86_d13_from_p(g_surv_f12.p5);g_f6_stk_su[0]=2u;
for(u32 iter=0u;iter<P1_W6_DFS_ITERS&&sp<=32u&&vis<P1_W6_DFS_CAP&&n_emit<P1_W6_EMIT_CAP;iter++){
if(sp==32u){ vis++;u32 w6=0u-acc;
if(((ds0_add(w6,dW6)+g_pre_dw14)&P1_FIBER_MASK)==0u){
u32 E2=ce2l-w6,dW5_res=rhs-(cold_CH(er4,e3,E2)-cold_CH(el4,e3,E2));
u32 E1=(T1_5_L-cold_S1(el4)-cold_CH(el4,e3,E2)-SHA256_K40_5)-g_pre_w5_ref;
u32 E0=(T1_4_L-cold_S1(e3)-cold_CH(e3,E2,E1)-SHA256_K40_4)-g_pre_w4_ref;
g_recon_tmp.s4.w[5]=E2;g_recon_tmp.s4.w[6]=E1;g_recon_tmp.s4.w[7]=E0;
g_recon_tmp.wl.w[6]=w6;g_recon_tmp.wr.w[6]=w6+dW6;g_recon_tmp.wr.w[5]=g_pre_w5_ref+dW5_res;
ver_res_t vr=verify_phase1_core(g_surv_f12.d12,g_surv_f12.p5,g_surv_f12.did,g_surv_f12.m4);
if(vr.ok){
if(mode_recon){
if(vr.A0==A0_tgt&&vr.B0==B0_tgt){ if(confirm_full_collision(A0_tgt,B0_tgt,g_surv_f12.d12,d4_p,g_surv_f12.did)){ g_w1_stop=1u;res.ok=1u;res.w=w6;return res;} g_recon_tmp.wl.w[4]=g_pre_w4_ref;g_recon_tmp.wr.w[4]=g_pre_w4_ref+d4_p;g_recon_tmp.wl.w[5]=g_pre_w5_ref; }
} else {
(void)p1_ef_insert_core(g_surv_f12.win_lo,vr.A0-SHA256_IV_0,vr.B0-SHA256_IV_1,0u);res.ok=1u;res.w=w6;
}
}
n_emit++;
if(n_emit>=P1_W6_EMIT_CAP){ if(!mode_recon&&res.ok) g_w1_stop=1u; return res;}
}
sp--;acc<<=1u;f6w8_rot(&q,1u);continue;}
u32 packed=(u32)g_f6_stk_su[sp],u=packed>>4u;
if(u>=2u){ sp--;if(sp<=32u){ acc<<=1u;f6w8_rot(&q,1u);} continue;}
u32 s=packed&15u;g_f6_stk_su[sp]=(u8)(((u+1u)<<4u)|s);u32 c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u,se1=(q.ce1&1u)+u+c_e1,se2=(q.ce2&1u)+u+c_e2;
u32 sum_u=6u+(s&3u)+((q.ec2&1u)^((q.ee2&1u)&(se2&1u)))-((q.ec1&1u)^((q.ee1&1u)&(se1&1u)))-(q.rhs&1u),rm=q.msk&1u;
if(!rm||(sum_u&1u)==0u){ u32 ns=((se1>>1u)<<3u)|((se2>>1u)<<2u)|(rm?(((sum_u>>1u)-2u)&3u):2u);if(bit_u16_const(g_f6_vnext[sp],ns)){ sp++;if(sp<32u) g_f6_stk_su[sp]=(u8)ns;acc=(acc>>1u)|(u<<31u);f6w8_rot(&q,0u);} }
}
if(sp<=32u) res.cap_hit=1u;
if(!mode_recon&&res.ok) g_w1_stop=1u;
return res;
}
COLD_NOINLINE u32 p12_ok_gate(u32 mode_recon, u32 lvl) {
  if (lvl == 0u) return mode_recon ? (g_p2s_b10_hi<P2_SUP_RECON_B10_HI && g_p2s_e10_hi<P2_SUP_RECON_E10_HI && g_p2s_s3c_hi<P2_SUP_RECON_S3C_HI && g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI && g_p2s_r5_hi<P2_SUP_RECON_R5_HI) : (g_sup_bw_eq10<P1_SUP_BW_EQ10 && g_sup_eq10<P1_SUP_EQ10 && g_sup_s3_calls<P1_SUP_S3_CALLS && g_sup_cheq2<P1_SUP_CHEQ2 && g_sup_r5<P1_SUP_R5);
  if (lvl == 1u) return mode_recon ? (g_p2s_s3c_hi<P2_SUP_RECON_S3C_HI && g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI && g_p2s_r5_hi<P2_SUP_RECON_R5_HI) : (g_sup_s3_calls<P1_SUP_S3_CALLS && g_sup_cheq2<P1_SUP_CHEQ2 && g_sup_r5<P1_SUP_R5);
  return mode_recon ? (g_p2s_ch2_hi<P2_SUP_RECON_CH2_HI && g_p2s_r5_hi<P2_SUP_RECON_R5_HI) : (g_sup_cheq2<P1_SUP_CHEQ2 && g_sup_r5<P1_SUP_R5);
}
COLD_NOINLINE void p12_inc_hl(u32 mode_recon, u64 *pl, u64 *ph, u64 *ps) {
  if (mode_recon) { (*pl)++; if (*pl >= P2_SUP_RADIX) { *pl = 0ULL; (*ph)++; } } else (*ps)++;
}
COLD_NOINLINE u32 p12_t1_sub(u32 base, u32 a, u32 b, u32 c) { return base - cold_S0(a) - cold_MAJ(a, b, c); }
COLD_NOINLINE u32 p12_ce_sub(u32 base, u32 e, u32 f, u32 g, u32 k) { return base - cold_S1(e) - cold_CH(e, f, g) - k; }
COLD_NOINLINE u32 p12_rhs_sub(u32 aR, u32 aL, u32 mR, u32 mL, u32 tR, u32 tL, u32 eR, u32 eL, u32 dw) {
  return ((aR - aL) - (cold_S0(mR) - cold_S0(mL))) - ((tR - tL) - (cold_S1(eR) - cold_S1(eL)) - dw);
}
COLD_NOINLINE u32 p12_scan_pair(u32 er, u32 er2, u32 el, u32 el2, u32 cer, u32 cel, u32 dw, u32 t1r, u32 t1l, u32 off, u32 mode, u32 k_sub) {
  p12_inc_hl(mode, &g_p2s_s3c_lo, &g_p2s_s3c_hi, &g_sup_s3_calls);
  return scan_ch_s0_all(er, er2, el, el2, cer, cel, dw, (t1r - t1l) - (cold_S1(er2) - cold_S1(el2)) - k_sub, off, P1_S3_CAP);
}
COLD_NOINLINE void p12_init_eq(lsbeq_t *o, u32 a5r, u32 a4r, u32 a5l, u32 a4l, u32 e9r, u32 e8r, u32 e9l, u32 e8l, u32 c7r, u32 t7r, u32 c7l, u32 t7l, u32 d, u32 rhs) {
  o->a1p=a5r; o->a1q=a4r; o->a2p=a5l; o->a2q=a4l;
  o->e1p=e9r; o->e1q=e8r; o->e2p=e9l; o->e2q=e8l;
  o->CA1=c7r-t7r-d; o->CA2=c7l-t7l; o->CE1=c7r-d; o->CE2=c7l; o->rhs=rhs;
}
typedef struct {
  u32 d12t,d11v,d9p,d13p,d4p,w14p,mode,A0t,B0t;
  u32 AL5,AR5,AL4,AR4,AL3,AR3,AL2,AR2,EL9,ER9,EL8,ER8,EL7,ER7,EL6,ER6;
  u32 T1_8_L,T1_8_R,T1_7_L,T1_7_R,T1_6_L,T1_6_R,T1_5_L,T1_5_R,CE5_L,CE5_R;
} p12_w_t;
static p12_w_t g_p12;
COLD_NOINLINE void p12_wrec(u32 a1,u32 a0,u32 e3,u32 w7,u32 w7r,u32 w8,u32 w8r,u32 w9,u32 w9r,u32 w10,u32 w11){
g_recon_tmp.s4.w[0]=g_p12.AL3;g_recon_tmp.s4.w[1]=g_p12.AL2;g_recon_tmp.s4.w[2]=a1;g_recon_tmp.s4.w[3]=a0;g_recon_tmp.s4.w[4]=e3;
g_recon_tmp.wl.w[4]=g_pre_w4_ref;g_recon_tmp.wr.w[4]=g_pre_w4_ref+g_p12.d4p;
g_recon_tmp.wl.w[5]=g_pre_w5_ref;g_recon_tmp.wr.w[5]=0u;g_recon_tmp.wl.w[6]=0u;g_recon_tmp.wr.w[6]=0u;
g_recon_tmp.wl.w[7]=w7;g_recon_tmp.wr.w[7]=w7r;g_recon_tmp.wl.w[8]=w8;g_recon_tmp.wr.w[8]=w8r;
g_recon_tmp.wl.w[9]=w9;g_recon_tmp.wr.w[9]=w9r;g_recon_tmp.wl.w[10]=w10;g_recon_tmp.wr.w[10]=w10+g_pre_dw10;
g_recon_tmp.wl.w[11]=w11;g_recon_tmp.wr.w[11]=w11+g_p12.d11v;g_recon_tmp.wl.w[12]=g_surv_f12.w12;g_recon_tmp.wr.w[12]=g_surv_f12.w12+g_p12.d12t;
g_recon_tmp.wl.w[13]=g_surv_f12.w13;g_recon_tmp.wr.w[13]=g_surv_f12.w13+g_p12.d13p;
g_recon_tmp.wl.w[14]=g_p12.w14p;g_recon_tmp.wr.w[14]=g_p12.w14p+g_pre_dw14;
g_recon_tmp.wl.w[15]=g_pre_w15_l;g_recon_tmp.wr.w[15]=g_pre_w15_l+g_pre_dw15;
}
COLD_NOINLINE u32 p12_do_s3(u32 w10, u32 w11) {
p12_w_t *p=&g_p12; u32 mode_recon=p->mode, s3_tup=0u;
u32 n9=p12_scan_pair(p->ER7,p->ER6,p->EL7,p->EL6,p->CE5_R,p->CE5_L,p->d9p,p->T1_8_R,p->T1_8_L,0u,mode_recon,p->d4p);
for(u32 i9=0u;i9<n9&&s3_tup<P1_S3_BTUP&&p12_ok_gate(mode_recon,1u);i9++){
u32 w9=rd_s3(i9),w9_R=w9+p->d9p,dW8=0u-cold_ds0(w9,p->d9p),EL5=p->CE5_L-w9,ER5=p->CE5_R-w9_R,A1=EL5-p->T1_5_L;
u32 T1_4_L=p12_t1_sub(p->AL4,p->AL3,p->AL2,A1),T1_4_R=p12_t1_sub(p->AR4,p->AR3,p->AR2,A1);
u32 CE4_L=p12_ce_sub(p->T1_8_L,p->EL7,p->EL6,EL5,SHA256_K40_8),CE4_R=p12_ce_sub(p->T1_8_R,p->ER7,p->ER6,ER5,SHA256_K40_8);
if((CE4_R-CE4_L-dW8)!=(T1_4_R-T1_4_L)) continue;
u32 n8=p12_scan_pair(p->ER6,ER5,p->EL6,EL5,CE4_R,CE4_L,dW8,p->T1_7_R,p->T1_7_L,32u,mode_recon,B31_DK);
for(u32 i8=0u;i8<n8&&s3_tup<P1_S3_BTUP&&p12_ok_gate(mode_recon,1u);i8++){
u32 w8=rd_s3(32u+i8),w8_R=w8+dW8,dW7=B31_DK-cold_ds0(w8,dW8),EL4=CE4_L-w8,ER4=CE4_R-w8_R;
if((ER4-EL4)!=p->d4p) continue;
u32 rhs6=(p->T1_5_R-p->T1_5_L)-(cold_S1(ER4)-cold_S1(EL4));if(rhs6&0x7Fu&P1_R5_MASK) continue;
u32 A0_s4=EL4-T1_4_L;
u32 CE3_L=p12_ce_sub(p->T1_7_L,p->EL6,EL5,EL4,SHA256_K40_7),CE3_R=p12_ce_sub(p->T1_7_R,p->ER6,ER5,ER4,SHA256_K40_7);
if((CE3_R-CE3_L)!=dW7) continue;
u32 n7=p12_scan_pair(ER5,ER4,EL5,EL4,CE3_R,CE3_L,dW7,p->T1_6_R,p->T1_6_L,64u,mode_recon,0u-g_pre_dw15);
for(u32 i7=0u;i7<n7&&s3_tup<P1_S3_BTUP&&p12_ok_gate(mode_recon,2u);i7++){
u32 w7=rd_s3(64u+i7),w7_R=w7+dW7,dW6=0u-g_pre_dw15-cold_ds0(w7,dW7),E3=CE3_L-w7;
u32 CE2_L=p12_ce_sub(p->T1_6_L,EL5,EL4,E3,SHA256_K40_6),CE2_R=p12_ce_sub(p->T1_6_R,ER5,ER4,E3,SHA256_K40_6);
if((CE2_R-CE2_L)!=dW6) continue;
s3_tup++;p12_inc_hl(mode_recon,&g_p2s_ch2_lo,&g_p2s_ch2_hi,&g_sup_cheq2);
if(!cheq2_exists(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6)) continue;
p12_inc_hl(mode_recon,&g_p2s_r5_lo,&g_p2s_r5_hi,&g_sup_r5);
p12_wrec(A1,A0_s4,E3,w7,w7_R,w8,w8_R,w9,w9_R,w10,w11);
if(solve_cheq2_f6(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6,dW6,p->T1_5_L,T1_4_L,mode_recon,p->A0t,p->B0t).ok) return 1u;
}
}
}
return 0u;
}
COLD_NOINLINE u32 close_f12_inner(u32 mode_recon, u32 A0_tgt, u32 B0_tgt) {
const f12_surv_t *sv=&g_surv_f12; p12_w_t *p=&g_p12;
p->d12t=sv->d12;p->d11v=k86_d11_at(sv->did);p->d9p=k86_d9_from_p(sv->p5);p->d13p=k86_d13_from_p(sv->p5);
p->d4p=0u-p->d13p;p->w14p=k86_w14_from_pm(sv->p5,sv->m4);p->mode=mode_recon;p->A0t=A0_tgt;p->B0t=B0_tgt;
p->EL9=sv->EL9_b-sv->w13;p->ER9=sv->ER9_b-sv->w13;p->AL5=p->EL9-sv->T1_9_L;p->AR5=p->ER9-sv->T1_9_R;
p->T1_8_L=sv->T1_8_Lb-cold_MAJ(sv->AL7,sv->AL6,p->AL5);p->T1_8_R=sv->T1_8_Rb-cold_MAJ(sv->AR7,sv->AR6,p->AR5);
u32 CE8_L=sv->CE8_Lb-cold_CH(sv->EL11,sv->EL10,p->EL9),CE8_R=sv->CE8_Rb-cold_CH(sv->ER11,sv->ER10,p->ER9);
p->EL8=CE8_L-sv->w12;p->ER8=CE8_R-(sv->w12+p->d12t);p->AL4=p->EL8-p->T1_8_L;p->AR4=p->ER8-p->T1_8_R;
p->T1_7_L=p12_t1_sub(sv->AL7,sv->AL6,p->AL5,p->AL4);p->T1_7_R=p12_t1_sub(sv->AR7,sv->AR6,p->AR5,p->AR4);
u32 CE7_L=p12_ce_sub(sv->T1_11_L,sv->EL10,p->EL9,p->EL8,SHA256_K40_11),CE7_R=p12_ce_sub(sv->T1_11_R,sv->ER10,p->ER9,p->ER8,SHA256_K40_11);
lsbeq_t eq;
p12_init_eq(&eq,p->AR5,p->AR4,p->AL5,p->AL4,p->ER9,p->ER8,p->EL9,p->EL8,CE7_R,p->T1_7_R,CE7_L,p->T1_7_L,p->d11v,
            p12_rhs_sub(sv->AR6,sv->AL6,p->AR5,p->AL5,sv->T1_10_R,sv->T1_10_L,p->ER9,p->EL9,g_pre_dw10));
if(!bitwave_lsb_exists_full(eq)) return 0u;
if(mode_recon){ if(g_p2s_e11_hi>=P2_SUP_RECON_E11_HI) return 0u; SUP_HL_INC(g_p2s_e11_lo,g_p2s_e11_hi); }
else { if(g_sup_ext11>=P1_SUP_EXT11) return 0u; g_sup_ext11++; }
u32 n11=extract_lsbeq_fiber(eq,11u,0u,P1_CAP_I11,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,p->d11v);
for(u32 i11=0u;i11<n11&&i11<P1_CAP_I11&&p12_ok_gate(mode_recon,0u);i11++){
u32 w11=rd_r11_10(i11);p->EL7=CE7_L-w11;p->ER7=CE7_R-(w11+p->d11v);p->AL3=p->EL7-p->T1_7_L;p->AR3=p->ER7-p->T1_7_R;
if(p->AL3!=p->AR3) continue;
p->T1_6_L=p12_t1_sub(sv->AL6,p->AL5,p->AL4,p->AL3);p->T1_6_R=p12_t1_sub(sv->AR6,p->AR5,p->AR4,p->AR3);
u32 CE6_L=p12_ce_sub(sv->T1_10_L,p->EL9,p->EL8,p->EL7,SHA256_K40_10),CE6_R=p12_ce_sub(sv->T1_10_R,p->ER9,p->ER8,p->ER7,SHA256_K40_10);
p12_init_eq(&eq,p->AR4,p->AR3,p->AL4,p->AL3,p->ER8,p->ER7,p->EL8,p->EL7,CE6_R,p->T1_6_R,CE6_L,p->T1_6_L,g_pre_dw10,
            p12_rhs_sub(p->AR5,p->AL5,p->AR4,p->AL4,sv->T1_9_R,sv->T1_9_L,p->ER8,p->EL8,p->d9p));
p12_inc_hl(mode_recon,&g_p2s_b10_lo,&g_p2s_b10_hi,&g_sup_bw_eq10);
if(!bitwave_lsb_exists_full(eq)) continue;
p12_inc_hl(mode_recon,&g_p2s_e10_lo,&g_p2s_e10_hi,&g_sup_eq10);
u32 n10=extract_lsbeq_fiber(eq,10u,64u,P1_CAP_I10,P1_D_MAX_HOST,P1_DFS_ITERS_HOST,p->d11v);
for(u32 i10=0u;i10<n10&&i10<P1_CAP_I10&&p12_ok_gate(mode_recon,1u);i10++){
u32 w10=rd_r11_10(64u+i10);p->EL6=CE6_L-w10;p->ER6=CE6_R-(w10+g_pre_dw10);p->AL2=p->EL6-p->T1_6_L;p->AR2=p->ER6-p->T1_6_R;
if(p->AL2!=p->AR2) continue;
p->T1_5_L=p12_t1_sub(p->AL5,p->AL4,p->AL3,p->AL2);p->T1_5_R=p12_t1_sub(p->AR5,p->AR4,p->AR3,p->AL2);
p->CE5_L=p12_ce_sub(sv->T1_9_L,p->EL8,p->EL7,p->EL6,SHA256_K40_9);p->CE5_R=p12_ce_sub(sv->T1_9_R,p->ER8,p->ER7,p->ER6,SHA256_K40_9);
if((p->CE5_R-p->CE5_L-p->d9p)!=(p->T1_5_R-p->T1_5_L)) continue;
if(p12_do_s3(w10, w11)) return 1u;
}
}
return 0u;
}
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
#define W1_K86_A16_M 0x9e3abeccu
#endif
#ifndef W1_K86_E16_M
#define W1_K86_E16_M 0xe1796865u
#endif
#define W1_CORE_M_A19   0x22140240u
#define W1_CORE_A2_19   0x20140200u
#define W1_CORE_M_E20   0x00082200u
#define W1_CORE_E2_20   0x00082000u
#define W1_CORE_M_E19   0x20040200u
#define W1_CORE_DE18    0x7ffffe00u

/* Explicit constant-shift SHA-256 primitives (0 varshifts!) */
#define w1_S0 cold_S0
#define w1_S1 cold_S1
#define w1_CH cold_CH
#define w1_MAJ cold_MAJ
#define _WB(X,B) ((b1)(((X)>>(B))&1u))

/* Pure-Boolean cube/twin formulas (0 RAM reads, 0 BSS!) */
#define w1_k86_d13_from_p k86_d13_from_p
#define w1_k86_w14_from_p(p) k86_w14_from_pm((p), 0u)
#define w1_k86_d11_from_did k86_d11_at
#define w1_k86_512_did_from_t k86_did_from_t
#define w1_k86_512_d12_from_t(t) (k86_rc_from_t(t) - W1_K86_D4_R)
#define w1_k86_512_vv_u_from_t k86_vv_u_from_t

typedef struct {
    u32 h_EL10,h_ER10,h_T10L,h_T10R,AL8,AL7,AR8,AR7,EL12,EL11,ER12,ER11;
    u32 h_T9L,h_T9R,h_EL9,h_ER9,brhs,T12L,T12R,T11L,T11R;
    u32 e1e,e2e,e12_x,al87_m,al87_x,ar87_m,ar87_x,el1211_m,el12_n,er1211_m,er12_n;
    u32 h_T1_8_L,h_T1_8_R,h_CE8_L,h_CE8_R,h_rhs12;
} w1_oc_t;

/* 84 B differential pb_v49_t: keeps T9L, T9R, h_ER9_d + k0, du, a1_0..e2_0.
 * Enables exact 2-XOR-gate borrow_i = A_i ^ B_i ^ D_i (zero [0..lo_d) comparators!)
 * and provides T9L, T9R directly to w1_on_eq12_cb without recomputation. */
/* w1_pb_t above g_scr */
_Static_assert(sizeof(w1_pb_t) == 84u, "pb_v49_t must be 84 B");

typedef struct {
    const w1_oc_t *oc;
    u32 p, m4;
    void (*on_eq12)(u32 p, u32 m4, u32 t, u32 w13, void *ud);
    void *ud;
} w1_dfs_ctx_t;

/* Wallace-fused outer context builder (14,069 g, called ONCE per outer) */
typedef struct { u32 h_E10,h_T10,h_T9,h_E9,A8,A7,E12,E11,T12,T11; } w1_ocs_t;
COLD_NOINLINE w1_ocs_t w1_oc_side(u32 A15,u32 A14,u32 A13,u32 E15,u32 E14,u32 E13,u32 a16s,u32 is_r){
    u32 kw15=W1_K40_15+W1_K86_W15+(is_r?W1_K86_D15:0u), kw14=W1_K40_14+(is_r?W1_K86_D14:0u);
    u32 T16p=a16s-w1_MAJ(A15,A14,A13), T16=T16p^(is_r?W1_DK:0u), A12=W1_K86_E16_M-T16p;
    u32 E12=(T16-w1_CH(E15,E14,E13))-w1_S1(E15), T15=A15-(w1_S0(A14)+w1_MAJ(A14,A13,A12)), A11=E15-T15;
    u32 E11=T15-(kw15+w1_S1(E14))-w1_CH(E14,E13,E12), A10=(E14-A14)+w1_S0(A13)+w1_MAJ(A13,A12,A11);
    u32 T13=A13-(w1_S0(A12)+w1_MAJ(A12,A11,A10)), A9=E13-T13;
    u32 T12=A12-(w1_S0(A11)+w1_MAJ(A11,A10,A9)), A8=E12-T12;
    u32 T11=A11-(w1_S0(A10)+w1_MAJ(A10,A9,A8)), A7=E11-T11;
    w1_ocs_t o;
    o.h_E10=(E14-A10)-(kw14+w1_S1(E13))-w1_CH(E13,E12,E11);
    o.h_T10=A10-(w1_S0(A9)+w1_MAJ(A9,A8,A7)); o.h_T9=A9-w1_S0(A8);
    o.h_E9=T13-(W1_K40_13-1u)-w1_S1(E12);
    o.A8=A8; o.A7=A7; o.E12=E12; o.E11=E11; o.T12=T12; o.T11=T11; return o;
}
COLD_NOINLINE void w1_build_oc(w1_oc_t *oc, const u32 u[6]) {
    u32 A15=u[0],AL14=u[1],AR14=(AL14&~W1_CORE_M_A19)|W1_CORE_A2_19;
    u32 EL15=u[2],ER15=(EL15&~W1_CORE_M_E20)|W1_CORE_E2_20;
    u32 EL14=u[3],ER14=EL14&~W1_CORE_M_E19,ER13=u[4],EL13=ER13+W1_CORE_DE18,AL13=u[5],AR13=AL13^W1_DK;
    u32 a16s=W1_K86_A16_M-w1_S0(A15);
    w1_ocs_t L=w1_oc_side(A15,AL14,AL13,EL15,EL14,EL13,a16s,0u);
    w1_ocs_t R=w1_oc_side(A15,AR14,AR13,ER15,ER14,ER13,a16s,1u);
    u32 AL8=L.A8,AL7=L.A7,AR8=R.A8,AR7=R.A7,EL12=L.E12,EL11=L.E11,ER12=R.E12,ER11=R.E11,T12L=L.T12,T12R=R.T12,T11L=L.T11,T11R=R.T11;
    oc->h_EL10=L.h_E10; oc->h_ER10=R.h_E10; oc->h_T10L=L.h_T10; oc->h_T10R=R.h_T10;
    oc->h_T9L=L.h_T9; oc->h_T9R=R.h_T9; oc->h_EL9=L.h_E9; oc->h_ER9=R.h_E9;
    oc->AL8=AL8; oc->AL7=AL7; oc->AR8=AR8; oc->AR7=AR7;
    oc->EL12=EL12; oc->EL11=EL11; oc->ER12=ER12; oc->ER11=ER11;
    oc->T12L=T12L; oc->T12R=T12R; oc->T11L=T11L; oc->T11R=T11R;
    oc->brhs=(T12L-T12R)+(w1_S1(ER11)-w1_S1(EL11))+(AR8-AL8)+(w1_S0(AL7)-w1_S0(AR7));
    oc->e1e=~ER11; oc->e2e=~EL11; oc->e12_x=oc->e1e^oc->e2e;
    oc->al87_m=AL8&AL7; oc->al87_x=AL8^AL7;
    oc->ar87_m=AR8&AR7; oc->ar87_x=AR8^AR7;
    oc->el1211_m=EL12&EL11; oc->el12_n=~EL12;
    oc->er1211_m=ER12&ER11; oc->er12_n=~ER12;
    oc->h_T1_8_L=AL8-w1_S0(AL7); oc->h_T1_8_R=AR8-w1_S0(AR7);
    oc->h_CE8_L=T12L-w1_S1(EL11)-W1_K40_12; oc->h_CE8_R=T12R-w1_S1(ER11)-W1_K40_12;
    oc->h_rhs12=(AR7-AL7)-(T11R-T11L);
}

/* Zero-shift word-parallel split-range pb_v49_t builder (1 shared copy, 0 loops, 0 varshift!) */
COLD_NOINLINE void w1_pb_fill_v49(const w1_oc_t *oc, const w1_pb_t *src, w1_pb_t *dst,
                                   u32 o_el, u32 o_er, u32 o_al, u32 o_ar,
                                   u32 h_er9d, u32 w14n, u32 dn, u32 mode, u32 *c_io) {
    static const u8 mt[8][3] = {{0,0,32},{8,12,32},{8,9,32},{12,12,32},{13,13,25},{18,18,25},{15,20,25},{25,25,32}};
    u32 sd=mt[mode][0], sw=mt[mode][1], sh=mt[mode][2], is_cont=(mode==7u);
    u32 bd=(sd&&!is_cont)?(1u<<sd):0u, lo_md=sd?((1u<<sd)-1u):0u;
    u32 bw=(sw&&!is_cont)?(1u<<sw):0u, lo_mw=sw?((1u<<sw)-1u):0u;
    u32 bh=(sh<32u)?(1u<<sh):0u, hi_m=(sh<32u)?((1u<<sh)-1u):0xFFFFFFFFu;
    u32 b_t9l=0u, b_t9r=0u, b_el9=0u, b_er9=0u, b_ca1=0u, b_ca2=0u;
    if (is_cont) {
        u32 ci = *c_io;
        b_t9l=ci&1u; b_t9r=(ci>>1u)&1u; b_el9=(ci>>2u)&1u;
        b_er9=(ci>>3u)&1u; b_ca1=(ci>>4u)&1u; b_ca2=(ci>>5u)&1u;
    } else {
        if (bd) {
            u32 m_t9r_s = oc->ar87_m | (oc->ar87_x & src->AR6);
            u32 m_er9_s = oc->er1211_m | (oc->er12_n & src->ER10);
            b_t9r = ((oc->h_T9R ^ m_t9r_s ^ src->T9R) & bd) != 0u;
            b_er9 = ((src->h_ER9_d ^ m_er9_s ^ src->ER9) & bd) != 0u;
            b_ca1 = ((src->ER9 ^ src->T9R ^ src->ca1) & bd) != 0u;
        }
        if (bw) {
            u32 m_t9l_s = oc->al87_m | (oc->al87_x & src->AL6);
            u32 m_el9_s = oc->el1211_m | (oc->el12_n & src->EL10);
            b_t9l = ((oc->h_T9L ^ m_t9l_s ^ src->T9L) & bw) != 0u;
            b_el9 = ((oc->h_EL9 ^ m_el9_s ^ src->EL9) & bw) != 0u;
            b_ca2 = ((src->EL9 ^ src->T9L ^ src->ca2) & bw) != 0u;
        }
    }
    u32 mask_w = hi_m & ~lo_mw, mask_d = hi_m & ~lo_md;
    u32 er_s = (dst->ER10 & ~mask_w) | (o_er & mask_w);
    u32 ar_s = (dst->AR6  & ~mask_w) | (o_ar & mask_w);
    u32 el_s = (dst->EL10 & ~mask_w) | (o_el & mask_w);
    u32 al_s = (dst->AL6  & ~mask_w) | (o_al & mask_w);
    u32 m_t9r = oc->ar87_m | (oc->ar87_x & ar_s);
    u32 m_er9 = oc->er1211_m | (oc->er12_n & er_s);
    u32 t9r_f = (oc->h_T9R & ~lo_md) - ((m_t9r & ~lo_md) | (b_t9r ? lo_md : 0u));
    u32 er9_f = (h_er9d    & ~lo_md) - ((m_er9 & ~lo_md) | (b_er9 ? lo_md : 0u));
    u32 ca1_f = (er9_f     & ~lo_md) - ((t9r_f & ~lo_md) | (b_ca1 ? lo_md : 0u));
    u32 a1x_f = oc->AR7 ^ ar_s, a10_f = ar_s ^ (a1x_f & (ar_s ^ ca1_f));
    u32 e10_f = er9_f ^ (oc->ER11 & (er_s ^ er9_f));
    u32 m_t9l = oc->al87_m | (oc->al87_x & al_s);
    u32 m_el9 = oc->el1211_m | (oc->el12_n & el_s);
    u32 t9l_f = (oc->h_T9L & ~lo_mw) - ((m_t9l & ~lo_mw) | (b_t9l ? lo_mw : 0u));
    u32 el9_f = (oc->h_EL9 & ~lo_mw) - ((m_el9 & ~lo_mw) | (b_el9 ? lo_mw : 0u));
    u32 ca2_f = (el9_f     & ~lo_mw) - ((t9l_f & ~lo_mw) | (b_ca2 ? lo_mw : 0u));
    u32 a2x_f = oc->AL7 ^ al_s, a20_f = al_s ^ (a2x_f & (al_s ^ ca2_f));
    u32 e20_f = el9_f ^ (oc->EL11 & (el_s ^ el9_f));
    u32 k0_w = ~0u ^ a10_f ^ a20_f ^ e10_f ^ e20_f ^ dn ^ oc->brhs;
    u32 du_w = a1x_f ^ a2x_f ^ oc->e12_x;
    u32 mask_mid = mask_d & ~mask_w;
    u32 k0_m = src->k0 ^ src->a1_0 ^ src->e1_0 ^ src->dp ^ a10_f ^ e10_f ^ dn;
    u32 du_m = src->du ^ src->a1x ^ a1x_f;
    dst->EL10 = el_s; dst->ER10 = er_s; dst->AL6 = al_s; dst->AR6 = ar_s;
    dst->h_ER9_d = (dst->h_ER9_d & ~mask_d) | (h_er9d & mask_d);
    dst->dp = (dst->dp & ~mask_d) | (dn & mask_d);
    dst->w14 = w14n;
    dst->T9R = (dst->T9R & ~mask_d) | (t9r_f & mask_d);
    dst->ER9 = (dst->ER9 & ~mask_d) | (er9_f & mask_d);
    dst->ca1 = (dst->ca1 & ~mask_d) | (ca1_f & mask_d);
    dst->a1_0 = (dst->a1_0 & ~mask_d) | (a10_f & mask_d);
    dst->a1x = (dst->a1x & ~mask_d) | (a1x_f & mask_d);
    dst->e1_0 = (dst->e1_0 & ~mask_d) | (e10_f & mask_d);
    dst->T9L = (dst->T9L & ~mask_w) | (t9l_f & mask_w);
    dst->EL9 = (dst->EL9 & ~mask_w) | (el9_f & mask_w);
    dst->ca2 = (dst->ca2 & ~mask_w) | (ca2_f & mask_w);
    dst->a2_0 = (dst->a2_0 & ~mask_w) | (a20_f & mask_w);
    dst->a2x = (dst->a2x & ~mask_w) | (a2x_f & mask_w);
    dst->e2_0 = (dst->e2_0 & ~mask_w) | (e20_f & mask_w);
    dst->k0 = (dst->k0 & ~mask_d) | (k0_m & mask_mid) | (k0_w & mask_w);
    dst->du = (dst->du & ~mask_d) | (du_m & mask_mid) | (du_w & mask_w);
    if (bh && c_io) {
        u32 bo_t9l = ((oc->h_T9L ^ m_t9l ^ t9l_f) & bh) != 0u;
        u32 bo_t9r = ((oc->h_T9R ^ m_t9r ^ t9r_f) & bh) != 0u;
        u32 bo_el9 = ((oc->h_EL9 ^ m_el9 ^ el9_f) & bh) != 0u;
        u32 bo_er9 = ((h_er9d    ^ m_er9 ^ er9_f) & bh) != 0u;
        u32 bo_ca1 = ((er9_f ^ t9r_f ^ ca1_f) & bh) != 0u;
        u32 bo_ca2 = ((el9_f ^ t9l_f ^ ca2_f) & bh) != 0u;
        *c_io = bo_t9l | (bo_t9r<<1u) | (bo_el9<<2u) | (bo_er9<<3u) | (bo_ca1<<4u) | (bo_ca2<<5u);
    }
}

ALWAYS_INLINE void w1_make_p_blk_0(const w1_oc_t *oc, u32 di) {
    u32 w14 = 0x8b30c9eau, d13 = 0x80144080u;
    u32 EL10=oc->h_EL10-w14, ER10=oc->h_ER10-w14;
    w1_pb_t *pb = &g_scr.p1.fc.pb[di];
    w1_pb_fill_v49(oc, pb, pb, EL10, ER10, EL10-oc->h_T10L, ER10-oc->h_T10R,
                   oc->h_ER9-d13, w14, W1_K86_D13_R-d13, 0u, 0);
}
COLD_NOINLINE void w1_delta_p_blk_q7(const w1_oc_t *oc, u32 si, u32 di) {
    const w1_pb_t *src = &g_scr.p1.fc.pb[si]; w1_pb_t *dst = &g_scr.p1.fc.pb[di];
    u32 w14n = src->w14 ^ 0x0000d000u, d13n = 0x80144080u ^ 0x00007f00u, dw = src->w14 - w14n;
    *dst = *src;
    w1_pb_fill_v49(oc, src, dst, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                   oc->h_ER9-d13n, w14n, W1_K86_D13_R-d13n, 1u, 0);
}
ALWAYS_INLINE void w1_delta_p_blk_p(const w1_oc_t *oc, u32 si, u32 p, u32 di) {
    const w1_pb_t *src = &g_scr.p1.fc.pb[si]; w1_pb_t *dst = &g_scr.p1.fc.pb[di];
    u32 w14n = w1_k86_w14_from_p(p), d13n = w1_k86_d13_from_p(p), dw = src->w14 - w14n;
    *dst = *src;
    w1_pb_fill_v49(oc, src, dst, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                   oc->h_ER9-d13n, w14n, W1_K86_D13_R-d13n, 2u, 0);
}
COLD_NOINLINE void w1_delta_p_blk_p2(const w1_oc_t *oc, u32 si, u32 di) {
    const w1_pb_t *src = &g_scr.p1.fc.pb[si]; w1_pb_t *dst = &g_scr.p1.fc.pb[di];
    u32 w14n = src->w14 ^ 0x00011000u, dw = src->w14 - w14n;
    *dst = *src;
    w1_pb_fill_v49(oc, src, dst, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                   src->h_ER9_d, w14n, src->dp, 3u, 0);
}
ALWAYS_INLINE void w1_delta_p_blk_m_hi(const w1_oc_t *oc, u32 si, u32 di, u32 ci_tag) {
    const w1_pb_t *src = &g_scr.p1.fc.pb[si]; w1_pb_t *dst = &g_scr.p1.fc.pb[di];
    u32 bit = (ci_tag & 64u) ? 0x00040000u : 0x00002000u;
    u32 dw = (src->w14 & bit) ? bit : (0u - bit);
    u32 ci = ci_tag & 63u;
    w1_pb_fill_v49(oc, src, dst, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                   src->h_ER9_d, dst->w14, src->dp, 7u, &ci);
}
COLD_NOINLINE void w1_delta_p_blk_m1_lo(const w1_oc_t *oc, u32 si, u32 di) {
    const w1_pb_t *src = &g_scr.p1.fc.pb[si]; w1_pb_t *dst = &g_scr.p1.fc.pb[di];
    u32 dw = (src->w14 & 0x00002000u) ? 0x00002000u : 0xffffe000u, co = 0u;
    *dst = *src;
    w1_pb_fill_v49(oc, src, dst, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                   src->h_ER9_d, src->w14^0x00002000u, src->dp, 4u, &co);
    g_w1_fcm.c[di] = (u8)co;
}
COLD_NOINLINE void w1_delta_p_blk_p09_lo(const w1_oc_t *oc, u32 si, u32 p, u32 di) {
    const w1_pb_t *src = &g_scr.p1.fc.pb[si]; w1_pb_t *dst = &g_scr.p1.fc.pb[di];
    u32 w14n = src->w14 ^ 0x00700000u, d13n = w1_k86_d13_from_p(p), dw = src->w14 - w14n, co = 0u;
    *dst = *src;
    w1_pb_fill_v49(oc, src, dst, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                   oc->h_ER9-d13n, w14n, W1_K86_D13_R-d13n, 6u, &co);
    g_w1_fcm.c[di] = (u8)co;
}
COLD_NOINLINE void w1_delta_p_blk_p09_hi(const w1_oc_t *oc, u32 si, u32 p, u32 di) {
    const w1_pb_t *src = &g_scr.p1.fc.pb[si]; w1_pb_t *dst = &g_scr.p1.fc.pb[di];
    u32 w14n = dst->w14, d13n = w1_k86_d13_from_p(p), dw = src->w14 - w14n, ci = (u32)g_w1_fcm.c[di];
    w1_pb_fill_v49(oc, src, dst, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                   oc->h_ER9-d13n, w14n, W1_K86_D13_R-d13n, 7u, &ci);
}
COLD_NOINLINE void w1_delta_p_blk_m2_lo(const w1_oc_t *oc, u32 si, u32 di) {
    const w1_pb_t *src = &g_scr.p1.fc.pb[si]; w1_pb_t *dst = &g_scr.p1.fc.pb[di];
    u32 dw = (src->w14 & 0x00040000u) ? 0x00040000u : 0xfffc0000u, co = 0u;
    *dst = *src;
    w1_pb_fill_v49(oc, src, dst, src->EL10+dw, src->ER10+dw, src->AL6+dw, src->AR6+dw,
                   src->h_ER9_d, src->w14^0x00040000u, src->dp, 5u, &co);
    g_w1_fcm.c[di] = (u8)co;
}

#define w1_bw_lsb_step_u bw_lsb_step_u

/* Exact 0-table, 0-varshift 32-bit fallback (shift-register loop!) */
typedef struct { u32 CA1,CA2,CE1,CE2,rhs12,a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,vv_u; } w1_eq12_p_t;
COLD_NOINLINE void w1_eq12_calc_eq(const w1_oc_t *oc, const w1_pb_leaf_t *pb, u32 w, u32 t, u32 *out_d12, u32 *out_did, u32 *out_vv, lsbeq_t *eq);
COLD_NOINLINE void w1_eq12_prep32(const w1_oc_t *oc, u32 pb_idx, u32 w, u32 t, w1_eq12_p_t *o);
COLD_NOINLINE u32 bw_exists32(u32,u32,u32,u32,u32,u32,u32,u32,u32,u32,u32,u32,u32,u32,u32);
COLD_NOINLINE u32 w1_eq12_check_full(const w1_oc_t *oc, u32 pb_idx, u32 w, u32 t) {
    w1_eq12_p_t q; w1_eq12_prep32(oc, pb_idx, w, t, &q);
    return bw_exists32(q.a1m,q.a1x,q.a2m,q.a2x,q.e1b,q.e1e,q.e2b,q.e2e,q.CA1,q.CA2,q.CE1,q.CE2,q.rhs12,W1_K86_X12,q.vv_u);
}

typedef struct { u8 p0,p1,p2,p3; b1 v0,v1,v2,v3,ovf; } w1_pk_s4_t;
COLD_NOINLINE b1 w1_s4_push(w1_pk_s4_t *d, u8 np) {
    if (d->v0 && d->p0 == np) return 1;
    if (!d->v0) { d->p0 = np; d->v0 = 1; return 1; }
    if (d->v1 && d->p1 == np) return 1;
    if (!d->v1) { d->p1 = np; d->v1 = 1; return 1; }
    if (d->v2 && d->p2 == np) return 1;
    if (!d->v2) { d->p2 = np; d->v2 = 1; return 1; }
    if (d->v3 && d->p3 == np) return 1;
    if (!d->v3) { d->p3 = np; d->v3 = 1; return 1; }
    d->ovf = 1; return 0;
}
COLD_NOINLINE b1 w1_pk_step_4(w1_pk_s4_t *s, u32 is_free, u32 cv, b1 vv) {
    w1_pk_s4_t d={0u,0u,0u,0u,0,0,0,0,0};
    b1 ba1=cv&1u,ba2=(cv>>1u)&1u,be1=(cv>>2u)&1u,be2=(cv>>3u)&1u,nr=(cv>>4u)&1u;
    b1 m1=(cv>>5u)&1u,x1=(cv>>6u)&1u,m2=(cv>>7u)&1u,x2=(cv>>8u)&1u;
    b1 b1e=(cv>>9u)&1u,e1=(cv>>10u)&1u,b2e=(cv>>11u)&1u,e2=(cv>>12u)&1u;
    u8 ps[4]={s->p0,s->p1,s->p2,s->p3}, vs[4]={s->v0,s->v1,s->v2,s->v3};
    for (u32 i=0u; i<4u; i++) {
        if (!vs[i]) continue;
        u8 pk=ps[i];
        b1 q1=_WB(pk,0),q0=_WB(pk,1),ca1=_WB(pk,2),ca2=_WB(pk,3),ce1=_WB(pk,4),ce2=_WB(pk,5);
        for (u32 u=0u; u<(is_free?2u:1u); u++) {
            b1 uv=is_free?(b1)u:vv;
            b1 A=m1^(x1&(b1)(ca1^ba1^uv)), B=b2e^(e2&(b1)(ce2^be2^uv));
            b1 nC=(b1)!(m2^(x2&(b1)(ca2^ba2^uv))), nD=(b1)!(b1e^(e1&(b1)(ce1^be1^uv)));
            b1 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
            if (!(t2_^q0^nr)) continue;
            b1 c1_=B^(t1_&(B^nC)), c2_=(s1_&nD)^(q0&nr), t3_=q1^c1_;
            u8 np=(u8)((u8)((q1&c1_)|(t3_&c2_))|((u8)(t3_^c2_)<<1u)
                      |((u8)((ca1&ba1)|(uv&(ca1^ba1)))<<2u)|((u8)((ca2&ba2)|(uv&(ca2^ba2)))<<3u)
                      |((u8)((ce1&be1)|(uv&(ce1^be1)))<<4u)|((u8)((ce2&be2)|(uv&(ce2^be2)))<<5u));
            if (!w1_s4_push(&d, np)) { s->ovf=1; return 0; }
        }
    }
    *s=d; return d.v0;
}

/* Branchless 8-lane bit-sliced eq12 b=0..5 (0 loops, 0 ctzll, 0 overflow, 1,906 g/leaf!)
 * Lanes 0..7 correspond to (u0, u1, u3) in {0,1}^3 (b=2,4,5 fixed). */
COLD_NOINLINE u8 w1_eq12_bw6_u8_step(const w1_eq12_p_t *q, u32 b, u8 mask, u8 um, u8 st[6], u8 al) {
    #define MB(F) (((q->F>>b)&1u)?mask:0u)
    u8 ba1=MB(CA1),ba2=MB(CA2),be1=MB(CE1),be2=MB(CE2),nr=(u8)(mask^MB(rhs12));
    u8 m1=MB(a1m),x1=MB(a1x),m2=MB(a2m),x2=MB(a2x),b1e=MB(e1b),e1=MB(e1e),b2e=MB(e2b),e2=MB(e2e);
    #undef MB
    u8 A=m1^(x1&(st[2]^ba1^um)), B=b2e^(e2&(st[5]^be2^um));
    u8 nC=(u8)~(m2^(x2&(st[3]^ba2^um)))&mask, nD=(u8)~(b1e^(e1&(st[4]^be1^um)))&mask;
    u8 t1_=A^B, s1_=t1_^nC, t2_=s1_^nD;
    al &= (u8)(t2_^st[1]^nr);
    if (!al) return 0u;
    u8 cc1=B^(t1_&(B^nC)), cc2=(s1_&nD)^(st[1]&nr), t3_=st[0]^cc1;
    st[0]=(st[0]&cc1)|(t3_&cc2); st[1]=t3_^cc2;
    st[2]=(st[2]&ba1)|(um&(st[2]^ba1)); st[3]=(st[3]&ba2)|(um&(st[3]^ba2));
    st[4]=(st[4]&be1)|(um&(st[4]^be1)); st[5]=(st[5]&be2)|(um&(st[5]^be2));
    return al;
}

COLD_NOINLINE void w1_eq12_calc_eq(const w1_oc_t *oc, const w1_pb_leaf_t *pb, u32 w, u32 t, u32 *out_d12, u32 *out_did, u32 *out_vv, lsbeq_t *eq) {
    u32 d12=w1_k86_512_d12_from_t(t), did=w1_k86_512_did_from_t(t), d11=w1_k86_d11_from_did(did);
    u32 EL10=pb->EL10,ER10=pb->ER10,AL6=pb->AL6,AR6=pb->AR6;
    u32 EL9=pb->EL9-1u-w, ER9=pb->ER9-1u-w, AL5=EL9-pb->T9L, AR5=ER9-pb->T9R;
    u32 T1_8_L=oc->h_T1_8_L-w1_MAJ(oc->AL7,AL6,AL5), T1_8_R=oc->h_T1_8_R-w1_MAJ(oc->AR7,AR6,AR5);
    u32 CE8_L=oc->h_CE8_L-w1_CH(oc->EL11,EL10,EL9), CE8_R=oc->h_CE8_R-w1_CH(oc->ER11,ER10,ER9);
    eq->a1p=AR6; eq->a1q=AR5; eq->a2p=AL6; eq->a2q=AL5;
    eq->e1p=ER10; eq->e1q=ER9; eq->e2p=EL10; eq->e2q=EL9;
    eq->CA1=(CE8_R-T1_8_R-d12)+1u; eq->CA2=(CE8_L-T1_8_L)+1u;
    eq->CE1=(CE8_R-d12)+1u; eq->CE2=CE8_L+1u;
    eq->rhs=(oc->h_rhs12-(w1_S0(AR6)-w1_S0(AL6)))+((w1_S1(ER10)-w1_S1(EL10))+d11);
    *out_d12=d12; *out_did=did; *out_vv=w1_k86_512_vv_u_from_t(t);
}
COLD_NOINLINE void w1_eq12_prep32(const w1_oc_t *oc, u32 pb_idx, u32 w, u32 t, w1_eq12_p_t *o) {
    const w1_pb_t *pb = &g_scr.p1.fc.pb[pb_idx];
    u32 d12, did, vv; lsbeq_t eq;
    w1_pb_leaf_t lf = {pb->EL10,pb->ER10,pb->AL6,pb->AR6,pb->EL9,pb->ER9,pb->T9L,pb->T9R};
    w1_eq12_calc_eq(oc, &lf, w, t, &d12, &did, &vv, &eq);
    o->CA1=eq.CA1; o->CA2=eq.CA2; o->CE1=eq.CE1; o->CE2=eq.CE2; o->rhs12=eq.rhs;
    o->a1m=eq.a1p&eq.a1q; o->a1x=eq.a1p^eq.a1q; o->a2m=eq.a2p&eq.a2q; o->a2x=eq.a2p^eq.a2q;
    o->e1b=eq.e1p&eq.e1q; o->e1e=~eq.e1p; o->e2b=eq.e2p&eq.e2q; o->e2e=~eq.e2p; o->vv_u=vv;
}
COLD_NOINLINE u32 w1_eq12_check_pk4(const w1_oc_t *oc, u32 pb_idx, u32 w, u32 t) {
    w1_eq12_p_t q; w1_eq12_prep32(oc, pb_idx, w, t, &q);
    u8 st[6]={3u,0u,0u,0u,0u,0u}, al=3u;
    for (u32 b = 0u; b < 6u; b++) {
        if (b == 1u || b == 3u) { u32 sh = (b == 1u) ? 2u : 4u; for (u32 j=0u;j<6u;j++) st[j]|=(u8)(st[j]<<sh); al|=(u8)(al<<sh); }
        u8 mask = (b == 0u) ? 0x03u : (b < 3u) ? 0x0Fu : 0xFFu;
        u8 um = (b == 0u) ? 0x02u : (b == 1u) ? 0x0Cu : (b == 3u) ? 0xF0u : (((q.vv_u >> b) & 1u) ? mask : 0u);
        al = w1_eq12_bw6_u8_step(&q,b,mask,um,st,al);
        if (!al) return 0u;
    }
    if (g_win_pk6 >= P1_CAP_PK6_WIN) return 0u;
    g_win_pk6++;
    w1_pk_s4_t s={0u,0u,0u,0u,0,0,0,0,0};
    for (u32 k = 0u; k < 8u; k++) {
        if (!((al >> k) & 1u)) continue;
        u8 np = 0u; for (u32 j=0u;j<6u;j++) np |= (u8)(((st[j]>>k)&1u)<<j);
        if (!w1_s4_push(&s, np)) { if (g_win_pk4_ovf < P1_CAP_PK4_OVF) { g_win_pk4_ovf++; return w1_eq12_check_full(oc,pb_idx,w,t); } return 0u; }
    }
    u32 fm = 0x989A684Au >> 6u;
    for (u32 b = 6u; b < 32u; b++) {
        if (b == 12u) { if (g_win_pk12 >= P1_CAP_PK12_WIN) return 0u; g_win_pk12++; }
        u32 cv = ((q.CA1>>b)&1u)|(((q.CA2>>b)&1u)<<1u)|(((q.CE1>>b)&1u)<<2u)|(((q.CE2>>b)&1u)<<3u)|((((q.rhs12>>b)&1u)^1u)<<4u)
               |(((q.a1m>>b)&1u)<<5u)|(((q.a1x>>b)&1u)<<6u)|(((q.a2m>>b)&1u)<<7u)|(((q.a2x>>b)&1u)<<8u)
               |(((q.e1b>>b)&1u)<<9u)|(((q.e1e>>b)&1u)<<10u)|(((q.e2b>>b)&1u)<<11u)|(((q.e2e>>b)&1u)<<12u);
        if (!w1_pk_step_4(&s, fm & 1u, cv, (b1)((q.vv_u >> b) & 1u))) {
            if (s.ovf && g_win_pk4_ovf < P1_CAP_PK4_OVF) { g_win_pk4_ovf++; return w1_eq12_check_full(oc,pb_idx,w,t); }
            return 0u;
        }
        fm >>= 1u;
    }
    return 1u;
}

static w1_pb_leaf_t g_w1_cur_leaf;
P1_SINGLE_INL void w1_on_f13_leaf(w1_dfs_ctx_t *ctx, u32 pb_idx, u32 w, u32 t) {
    if (g_w1_stop || g_win_f13 >= P1_CAP_F13_WIN) return;
    g_win_f13++;
    if (w1_eq12_check_pk4(ctx->oc, pb_idx, w, t)) {
        if (ctx->on_eq12) {
            const w1_pb_t *pb = &g_scr.p1.fc.pb[pb_idx];
            g_w1_cur_leaf.EL10=pb->EL10; g_w1_cur_leaf.ER10=pb->ER10;
            g_w1_cur_leaf.AL6=pb->AL6; g_w1_cur_leaf.AR6=pb->AR6;
            g_w1_cur_leaf.EL9=pb->EL9; g_w1_cur_leaf.ER9=pb->ER9;
            g_w1_cur_leaf.T9L=pb->T9L; g_w1_cur_leaf.T9R=pb->T9R;
            ctx->on_eq12(ctx->p, ctx->m4, t, w, ctx->ud);
        }
    }
}

/* Exact k0/du/a1_0..e2_0/MAJ(c2_) GF(2) identity + chk/upd split (if (ub) + const-rcb!) */
ALWAYS_INLINE u32 w1_eq_step_v49(const w1_oc_t * restrict oc, const w1_pb_t * restrict pb, u32 cfg, u32 st) {
    u32 b = cfg & 31u;
    u32 wb = (cfg >> 5u) & 1u, rcb = (cfg >> 6u) & 1u;
    u32 x4 = ((pb->a1x >> b) & 1u) | (((pb->a2x >> b) & 1u) << 1u)
           | (((oc->e1e >> b) & 1u) << 2u) | (((oc->e2e >> b) & 1u) << 3u);
    u32 cs = (st >> 2u) & 15u;
    u32 p4 = x4 & cs; p4 ^= p4 >> 2u; p4 ^= p4 >> 1u;
    u32 q1 = st & 1u, q0 = (st >> 1u) & 1u, cr1 = (st >> 6u) & 1u, cr2 = (st >> 7u) & 1u;
    u32 d = (((wb ? pb->k0 : (pb->k0 ^ pb->du)) >> b) ^ p4 ^ q0 ^ rcb ^ cr1 ^ cr2) & 1u;
    u32 orc = 0u;
    if (cfg & 128u) { if (!d) return 0u; } else orc = d ^ 1u;
    if (b == 31u) return 256u | (orc << 9u);
    u32 ca = ((pb->ca1 >> b) & 1u) | (((pb->ca2 >> b) & 1u) << 1u)
           | (((pb->ER9 >> b) & 1u) << 2u) | (((pb->EL9 >> b) & 1u) << 3u);
    u32 i4 = ((pb->a1_0 >> b) & 1u) | (((pb->a2_0 >> b) & 1u) << 1u)
           | (((pb->e1_0 >> b) & 1u) << 2u) | (((pb->e2_0 >> b) & 1u) << 3u);
    u32 nc, ab = i4 ^ (x4 & cs) ^ 6u;
    if (wb) { nc = cs & ca; } else { nc = cs | ca; ab ^= x4; }
    u32 sr1 = cr1 + ((pb->dp >> b) & 1u) + (rcb ^ orc);
    u32 sr2 = cr2 + ((oc->brhs >> b) & 1u) + (sr1 & 1u);
    u32 c1 = ((ab & 1u) + ((ab >> 1u) & 1u) + ((ab >> 3u) & 1u)) >> 1u;
    u32 c2 = (q0 + ((ab >> 2u) & 1u) + ((sr2 & 1u) ^ 1u)) >> 1u;
    u32 qn = q1 + c1 + c2;
    return ((qn >> 1u) | ((qn & 1u) << 1u)) | (nc << 2u) | ((sr1 >> 1u) << 6u) | ((sr2 >> 1u) << 7u) | 256u | (orc << 9u);
}

/* w1_fib_v49_t declared above g_scr */

/* Zero-pointer stackless b=13..31: ALL Bank B17 slots addressed strictly by integer index in [0,17] (zero pointers into fc!). */
typedef struct {
  u32 st, w, t, p, p0, p1, pi, m4_0, m4_17, is9_14;
  u32 bp_i, m1_i, pb13_i, p09_i, m2_i, pb15_i, pb18_i;
} w1_ds_t;

COLD_NOINLINE void w1_dfs_b18(w1_dfs_ctx_t *ctx, const w1_ds_t *ds) {
  const w1_oc_t *oc = ctx->oc;
  u32 p014 = ds->p0, p1_0 = ds->p1, p14 = ds->p, pb18 = ds->pb18_i;
  w1_pb_t pv = g_scr.p1.fc.pb[pb18];
  u32 wbit18 = p014 & 1u;
  u32 res18 = w1_eq_step_v49(oc, &pv, 18u | (wbit18 << 5u) | ((!_WB(ds->t,5)) << 6u) | (1u << 7u), ds->st);
  if (!(res18 & 256u)) return;
  u32 w18 = ds->w | (wbit18 << 18u), st18 = res18 & 255u, t18 = ds->t;
  W1_CAP_VOID(B19);
  for (u32 br19 = 0u; br19 < 2u; br19++) {
    u32 res19 = w1_eq_step_v49(oc, &pv, 19u | (br19 << 5u) | (1u << 7u), st18);
    if (!(res19 & 256u)) continue;
    u32 w19 = w18 | (br19 << 19u), st19 = res19 & 255u, t19 = t18;
    W1_CAP_VOID(B20);
    u32 wbit20 = p1_0 & 1u;
    u32 res20 = w1_eq_step_v49(oc, &pv, 20u | (wbit20 << 5u) | (1u << 6u) | (1u << 7u), st19);
    if (!(res20 & 256u)) continue;
    u32 w20 = w19 | (wbit20 << 20u), st20 = res20 & 255u, t20 = t19;
    W1_CAP_VOID(B21);
    for (u32 br21 = 0u; br21 < 2u; br21++) {
      u32 res21 = w1_eq_step_v49(oc, &pv, 21u | (br21 << 5u) | (1u << 6u) | (1u << 7u), st20);
      if (!(res21 & 256u)) continue;
      u32 w21 = w20 | (br21 << 21u), st21 = res21 & 255u, t21 = t20;
      W1_CAP_VOID(B22);
      u32 wbit22 = (!(_WB(t21,1)^_WB(w21,7)^_WB(w21,11))) & 1u;
      u32 res22 = w1_eq_step_v49(oc, &pv, 22u | (wbit22 << 5u), st21);
      if (!(res22 & 256u)) continue;
      u32 w22 = w21 | (wbit22 << 22u), st22 = res22 & 255u, t22 = t21 | (((res22 >> 9u) & 1u) << 6u);
      for (u32 br23 = 0u; br23 < 2u; br23++) {
        u32 res23 = w1_eq_step_v49(oc, &pv, 23u | (br23 << 5u) | ((_WB(t22,6)) << 6u) | (1u << 7u), st22);
        if (!(res23 & 256u)) continue;
        u32 w23 = w22 | (br23 << 23u), st23 = res23 & 255u, t23 = t22;
        W1_CAP_VOID(B24);
        u32 wbit24 = (!(_WB(w23,3)^_WB(w23,20)^_WB(t23,5))) & 1u;
        u32 res24 = w1_eq_step_v49(oc, &pv, 24u | (wbit24 << 5u) | ((!_WB(t23,6)) << 6u) | (1u << 7u), st23);
        if (!(res24 & 256u)) continue;
        u32 w24 = w23 | (wbit24 << 24u), st24 = res24 & 255u, t24 = t23;
        W1_CAP_VOID(B25);
        if (ds->m4_0 && !(g_w1_fcm.hi_mask & (1u << ds->m1_i))) { W1_CAP_VOID(PB_M1_H); w1_delta_p_blk_m_hi(oc, ds->bp_i, ds->m1_i, (u32)g_w1_fcm.c[ds->m1_i]); g_w1_fcm.hi_mask |= (1u << ds->m1_i); }
        if (ds->is9_14 && !(g_w1_fcm.hi_mask & (1u << ds->p09_i))) { W1_CAP_VOID(PB_P09_H); w1_delta_p_blk_p09_hi(oc, ds->pb13_i, p14, ds->p09_i); g_w1_fcm.hi_mask |= (1u << ds->p09_i); }
        if ((ds->m4_17 & 2u) && !(g_w1_fcm.hi_mask & (1u << ds->m2_i))) { W1_CAP_VOID(PB_M2_H); w1_delta_p_blk_m_hi(oc, ds->pb15_i, ds->m2_i, (u32)g_w1_fcm.c[ds->m2_i] | 64u); g_w1_fcm.hi_mask |= (1u << ds->m2_i); }
        if (ds->m4_0 || ds->is9_14 || (ds->m4_17 & 2u)) pv = g_scr.p1.fc.pb[pb18];
        u32 wbit25 = (_WB(t24,1)^_WB(t24,2)^_WB(w24,10)^_WB(w24,14)) & 1u;
        u32 res25 = w1_eq_step_v49(oc, &pv, 25u | (wbit25 << 5u), st24);
        if (!(res25 & 256u)) continue;
        u32 w25 = w24 | (wbit25 << 25u), st25 = res25 & 255u, t25 = t24 | (((res25 >> 9u) & 1u) << 7u);
        u32 wbit26 = (!(_WB(w25,11)^_WB(w25,15)^((_WB(t25,1)&_WB(t25,2))^_WB(t25,3)))) & 1u;
        u32 res26 = w1_eq_step_v49(oc, &pv, 26u | (wbit26 << 5u) | ((_WB(t25,7)) << 6u) | (1u << 7u), st25);
        if (!(res26 & 256u)) continue;
        u32 w26 = w25 | (wbit26 << 26u), st26 = res26 & 255u, t26 = t25;
        W1_CAP_VOID(B27);
        for (u32 br27 = 0u; br27 < 2u; br27++) {
          u32 res27 = w1_eq_step_v49(oc, &pv, 27u | (br27 << 5u) | ((_WB(t26,7)) << 6u) | (1u << 7u), st26);
          if (!(res27 & 256u)) continue;
          u32 w27 = w26 | (br27 << 27u), st27 = res27 & 255u, t27 = t26;
          W1_CAP_VOID(B28);
          u32 wbit28 = (!(_WB(t27,6)^_WB(w27,7)^_WB(w27,24))) & 1u;
          u32 res28 = w1_eq_step_v49(oc, &pv, 28u | (wbit28 << 5u) | ((_WB(t27,7)) << 6u) | (1u << 7u), st27);
          if (!(res28 & 256u)) continue;
          u32 w28 = w27 | (wbit28 << 28u), st28 = res28 & 255u, t28 = t27;
          W1_CAP_VOID(B29);
          for (u32 br29 = 0u; br29 < 2u; br29++) {
            u32 res29 = w1_eq_step_v49(oc, &pv, 29u | (br29 << 5u) | ((!_WB(t28,7)) << 6u) | (1u << 7u), st28);
            if (!(res29 & 256u)) continue;
            u32 w29 = w28 | (br29 << 29u), st29 = res29 & 255u, t29 = t28;
            W1_CAP_VOID(B30);
            u32 wbit30 = (!(_WB(t29,4)^_WB(w29,15)^_WB(w29,19))) & 1u;
            u32 res30 = w1_eq_step_v49(oc, &pv, 30u | (wbit30 << 5u) | ((!(_WB(w29,4)^p014)) << 6u) | (1u << 7u), st29);
            if (!(res30 & 256u)) continue;
            u32 w30 = w29 | (wbit30 << 30u), st30 = res30 & 255u, t30 = t29 | ((!(_WB(w29,4)^p014)) << 8u);
            u32 wbit31 = (!(_WB(t30,7)^_WB(w30,10)^_WB(w30,27))) & 1u;
            u32 res31 = w1_eq_step_v49(oc, &pv, 31u | (wbit31 << 5u) | ((!_WB(t30,8)) << 6u) | (1u << 7u), st30);
            if (!(res31 & 256u)) continue;
            u32 w31 = w30 | (wbit31 << 31u);
            ctx->p = p14; ctx->m4 = ds->m4_17; w1_on_f13_leaf(ctx, pb18, w31, t30);
          }
        }
      }
    }
  }
}

COLD_NOINLINE void w1_dfs_b15(w1_dfs_ctx_t *ctx, w1_ds_t *ds) {
  const w1_oc_t *oc = ctx->oc;
  u32 pb15 = ds->pb15_i;
  u32 wbit15 = ds->p0 & 1u;
  u32 res15 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[pb15], 15u | (wbit15 << 5u) | (1u << 7u), ds->st);
  if (!(res15 & 256u)) return;
  u32 w15 = ds->w | (wbit15 << 15u), st15 = res15 & 255u, t15 = ds->t;
  W1_CAP_VOID(B16);
  for (u32 br16 = 0u; br16 < 2u; br16++) {
    u32 rcb16 = _WB(w15,1)^_WB(w15,7)^_WB(w15,11)^_WB(t15,1)^ds->p0;
    u32 res16 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[pb15], 16u | (br16 << 5u) | (rcb16 << 6u) | (1u << 7u), st15);
    if (!(res16 & 256u)) continue;
    u32 w16 = w15 | (br16 << 16u), st16 = res16 & 255u, t16 = t15 | (rcb16 << 5u);
    W1_CAP_VOID(B17);
    for (u32 br17 = 0u; br17 < 2u; br17++) {
      u32 res17 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[pb15], 17u | (br17 << 5u) | ((!_WB(t16,5)) << 6u) | (1u << 7u), st16);
      if (!(res17 & 256u)) continue;
      u32 w17 = w16 | (br17 << 17u), st17 = res17 & 255u;
      for (u32 mc17 = 0u; mc17 < 2u; mc17++) {
        W1_CAP_VOID(B18);
        ds->st = st17; ds->w = w17; ds->t = t16;
        if (mc17) {
          if (!(g_w1_fcm.ok_mask & (1u << ds->m2_i))) { W1_CAP_VOID(PB_M2_L); w1_delta_p_blk_m2_lo(oc, pb15, ds->m2_i); g_w1_fcm.ok_mask |= (1u << ds->m2_i); }
          ds->m4_17 = ds->m4_0 | 2u; ds->pb18_i = ds->m2_i;
        } else {
          ds->m4_17 = ds->m4_0; ds->pb18_i = pb15;
        }
        w1_dfs_b18(ctx, ds);
        if (g_w1_blk_stop) return;
      }
    }
  }
}

COLD_NOINLINE void w1_dfs_hi_v49(w1_dfs_ctx_t *ctx, u32 pi, u32 m4_0, u32 st_0, u32 w_0, u32 t_0, u32 p_0, u32 p0_0, u32 p1_0) {
  const w1_oc_t *oc = ctx->oc;
  if (g_w1_stop || g_w1_blk_stop) return;
  u32 bp_i = 2u + pi, m1_i = 4u + pi, pb13_i = m4_0 ? m1_i : bp_i;
  u32 p09_i = 6u + (pi << 1u) + m4_0, m2_base = 10u + (pi << 2u) + (m4_0 << 1u);
  W1_CAP_VOID(B13);
  for (u32 br13 = 0u; br13 < 2u; br13++) {
    u32 res13 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[pb13_i], 13u | (br13 << 5u), st_0);
    if (!(res13 & 256u)) continue;
    u32 w13 = w_0 | (br13 << 13u), st13 = res13 & 255u, t13 = t_0 | (((res13 >> 9u) & 1u) << 4u);
    for (u32 br14 = 0u; br14 < 2u; br14++) {
      u32 is9_14 = 1u - br14, wbit14 = is9_14 ? p0_0 : (p0_0 ^ 1u);
      u32 p14 = is9_14 ? (p_0 ^ 9u) : p_0, p014 = is9_14 ? (p0_0 ^ 1u) : p0_0;
      u32 res14 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[pb13_i], 14u | (wbit14 << 5u) | ((!_WB(t13,4)) << 6u) | (1u << 7u), st13);
      if (!(res14 & 256u)) continue;
      u32 w14 = w13 | (wbit14 << 14u), st14 = res14 & 255u;
      W1_CAP_VOID(B15);
      w1_ds_t ds;
      ds.st=st14; ds.w=w14; ds.t=t13; ds.p=p14; ds.p0=p014; ds.p1=p1_0;
      ds.pi=pi; ds.m4_0=m4_0; ds.is9_14=is9_14; ds.m4_17=m4_0;
      ds.bp_i=bp_i; ds.m1_i=m1_i; ds.pb13_i=pb13_i; ds.p09_i=p09_i;
      ds.m2_i=m2_base + is9_14; ds.pb15_i=pb13_i; ds.pb18_i=pb13_i;
      if (is9_14) {
        if (!(g_w1_fcm.ok_mask & (1u << p09_i))) { W1_CAP_VOID(PB_P09_L); w1_delta_p_blk_p09_lo(oc, pb13_i, p14, p09_i); g_w1_fcm.ok_mask |= (1u << p09_i); }
        ds.pb15_i = p09_i;
      }
      w1_dfs_b15(ctx, &ds);
      if (g_w1_blk_stop) return;
    }
  }
}

ALWAYS_INLINE void w1_fl_pi(w1_dfs_ctx_t *ctx, u32 bp_i, u32 pi,
                            u32 r11, u32 rcb10, u32 ww11, u32 t10, u32 pv, u32 p1) {
  const w1_oc_t *oc = ctx->oc;
  u32 m1_i = 4u + pi;
  for (u32 br = 0u; br < 2u; br++) {
    u32 w12 = 1u - br;
    u32 r12 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[bp_i], 12u | (w12 << 5u) | ((rcb10 ^ 1u) << 6u) | 128u, r11 & 255u);
    if (!(r12 & 256u)) continue;
    for (u32 m4 = 0u; m4 < 2u; m4++) {
      if (!m4 && !(g_w1_fcm.ok_mask & (1u << m1_i))) { W1_CAP_STEP_NORET(PB_M1_L); w1_delta_p_blk_m1_lo(oc, bp_i, m1_i); g_w1_fcm.ok_mask |= (1u << m1_i); }
      w1_dfs_hi_v49(ctx, pi, m4, r12 & 255u, ww11 | (w12 << 12u), t10, pv, pv & 1u, p1);
    }
  }
}

COLD_NOINLINE void w1_flush_b8_v49(w1_dfs_ctx_t *ctx, u32 q7, u32 b0, u32 b1_, u32 b2, u32 b3, u32 b4, u32 b5, u32 b6, u32 b7, u32 nbuf) {
    const w1_oc_t *oc = ctx->oc;
    for (u32 p1 = 0u; p1 < 2u; p1++) {
      for (u32 q9 = 0u; q9 < 2u; q9++) {
        u32 p4 = q7 ^ p1, p00 = (p1<<1u)|((q9^p1)<<3u)|(p4<<4u), fi = (p1<<1u)|q9;
        if (q7) {
          if (fi == 0u) g_scr.p1.fc.pb[2] = g_scr.p1.fc.pb[1];
          else { W1_CAP_STEP_NORET(PB_P00); w1_delta_p_blk_p(oc, 1u, p00, 2u); }
        } else {
          if (fi == 0u) g_scr.p1.fc.pb[2] = g_scr.p1.fc.pb[0];
          else { W1_CAP_STEP_NORET(PB_P00); w1_delta_p_blk_p(oc, 0u, p00, 2u); }
        }
        g_w1_fcm.ok_mask &= 2u; /* preserve pq7_ok (bit 1), clear bits 3..17 */
        g_w1_fcm.hi_mask = 0u;
        u32 s0=b0, s1=b1_, s2=b2, s3=b3, s4=b4, s5=b5, s6=b6, s7=b7;
        for (u32 bi = 0u; bi < nbuf; bi++) {
          u32 pk = s0; s0=s1; s1=s2; s2=s3; s3=s4; s4=s5; s5=s6; s6=s7;
          u32 ww8 = pk & 0x1FFu;
          u32 wb9 = (((ww8 >> 5u) & 1u) ^ ((pk >> 9u) & 1u) ^ (p1 ^ 1u));
          u32 r9 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[2], 9u | (wb9 << 5u), (pk >> 12u) & 255u);
          u32 ww9 = ww8 | (wb9 << 9u), t3 = (r9 >> 9u) & 1u;
          u32 t1 = (pk >> 10u) & 1u, t2 = (pk >> 11u) & 1u;
          u32 t10 = ((pk >> 9u) & 7u) | (t3 << 3u), rcb10 = ((t1 & t2) | t3);
          W1_CAP_VOID(LO_B10);
          for (u32 w10 = 0u; w10 < 2u; w10++) {
            u32 r10 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[2], 10u | (w10 << 5u) | (rcb10 << 6u) | 128u, r9 & 255u);
            if (!(r10 & 256u)) continue;
            W1_CAP_VOID(LO_B11);
            for (u32 w11 = 0u; w11 < 2u; w11++) {
              u32 r11 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[2], 11u | (w11 << 5u) | (rcb10 << 6u) | 128u, r10 & 255u);
              if (!(r11 & 256u)) continue;
              if (g_w1_stop) return;
              W1_CAP_VOID(B11);
              if (!(g_w1_fcm.ok_mask & (1u << 3u))) { W1_CAP_STEP_NORET(PB_P2); w1_delta_p_blk_p2(oc, 2u, 3u); g_w1_fcm.ok_mask |= (1u << 3u); }
              u32 ww11 = ww9 | (w10 << 10u) | (w11 << 11u);
              for (u32 pi = 0u; pi < 2u; pi++) {
                w1_fl_pi(ctx, 2u + pi, pi, r11, rcb10, ww11, t10, p00 | (pi << 2u), p1);
              }
            }
          }
        }
      }
    }
}

/* Unrolled b=0..8 (0 stk_w/t/st/u[10], 0 b8_buf array!); scalar 8-word shift registers (0 addressed-mem reads!). */
W1_API __attribute__((cold, noinline)) void w1_run_outer_128x512(const w1_oc_t *oc, w1_dfs_ctx_t *ctx) {
  if (g_w1_blk_stop) return;
  g_w1_fcm.ok_mask = 0u; g_w1_fcm.hi_mask = 0u;
  w1_make_p_blk_0(oc, 0u); ctx->oc = oc;
  u32 b0_0=0u,b0_1=0u,b0_2=0u,b0_3=0u,b0_4=0u,b0_5=0u,b0_6=0u,b0_7=0u, nb8_0=0u;
  u32 b1_0=0u,b1_1=0u,b1_2=0u,b1_3=0u,b1_4=0u,b1_5=0u,b1_6=0u,b1_7=0u, nb8_1=0u;
  for (u32 u0 = 0u; u0 < 2u; u0++) {
    u32 res0 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[0], 0u | (u0 << 5u) | ((0u) << 6u) | (1u << 7u), 1u);
    if (!(res0 & 256u)) continue;
    u32 w0 = 0u | (u0 << 0u);
    u32 st0 = res0 & 255u;
    W1_CAP_VOID(LO_B1);
    for (u32 u1 = 0u; u1 < 2u; u1++) {
      u32 res1 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[0], 1u | (u1 << 5u) | ((0u) << 6u) | (1u << 7u), st0);
      if (!(res1 & 256u)) continue;
      u32 w1 = w0 | (u1 << 1u);
      u32 st1 = res1 & 255u;
      W1_CAP_VOID(LO_B2);
      for (u32 u2 = 0u; u2 < 2u; u2++) {
        u32 res2 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[0], 2u | (u2 << 5u) | ((1u) << 6u) | (1u << 7u), st1);
        if (!(res2 & 256u)) continue;
        u32 w2 = w1 | (u2 << 2u);
        u32 st2 = res2 & 255u;
        W1_CAP_VOID(LO_B3);
        for (u32 u3 = 0u; u3 < 2u; u3++) {
          u32 res3 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[0], 3u | (u3 << 5u) | ((0u) << 6u) | (0u << 7u), st2);
          if (!(res3 & 256u)) continue;
          u32 w3 = w2 | (u3 << 3u);
          u32 t3 = ((res3 >> 9u) & 1u);
          u32 st3 = res3 & 255u;
          for (u32 u4 = 0u; u4 < 2u; u4++) {
            u32 res4 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[0], 4u | (u4 << 5u) | ((((t3 & 1u) ^ 1u)) << 6u) | (1u << 7u), st3);
            if (!(res4 & 256u)) continue;
            u32 w4 = w3 | (u4 << 4u);
            u32 st4 = res4 & 255u;
            W1_CAP_VOID(LO_B5);
            for (u32 u5 = 0u; u5 < 2u; u5++) {
              u32 res5 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[0], 5u | (u5 << 5u) | ((0u) << 6u) | (0u << 7u), st4);
              if (!(res5 & 256u)) continue;
              u32 w5 = w4 | (u5 << 5u);
              u32 t5 = t3 | (((res5 >> 9u) & 1u) << 1u);
              u32 st5 = res5 & 255u;
              for (u32 u6 = 0u; u6 < 2u; u6++) {
                u32 res6 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[0], 6u | (u6 << 5u) | ((((t5 >> 1u) & 1u)) << 6u) | (1u << 7u), st5);
                if (!(res6 & 256u)) continue;
                u32 w6 = w5 | (u6 << 6u);
                u32 st6 = res6 & 255u;
                W1_CAP_VOID(LO_B7);
                for (u32 u7 = 0u; u7 < 2u; u7++) {
                  u32 res7 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[0], 7u | (u7 << 5u) | ((((t5 >> 1u) & 1u)) << 6u) | (1u << 7u), st6);
                  if (!(res7 & 256u)) continue;
                  u32 w7 = w6 | (u7 << 7u);
                  u32 st7 = res7 & 255u;
                  if (u7 && !(g_w1_fcm.ok_mask & 2u)) { W1_CAP_VOID(PB_Q7); w1_delta_p_blk_q7(oc, 0u, 1u); g_w1_fcm.ok_mask |= 2u; }
                  W1_CAP_VOID(LO_B8);
                  for (u32 u8 = 0u; u8 < 2u; u8++) {
                    u32 res8 = w1_eq_step_v49(oc, &g_scr.p1.fc.pb[u7], 8u | (u8 << 5u), st7);
                    if (!(res8 & 256u)) continue;
                    u32 w8 = w7 | (u8 << 8u);
                    u32 t8 = t5 | (((res8 >> 9u) & 1u) << 2u);
                    u32 pk = w8 | (t8 << 9u) | ((res8 & 255u) << 12u);
                    if (!((w8 >> 7u) & 1u)) {
                      b0_7=b0_6; b0_6=b0_5; b0_5=b0_4; b0_4=b0_3; b0_3=b0_2; b0_2=b0_1; b0_1=b0_0; b0_0=pk; nb8_0++;
                      if (nb8_0 == 8u) { w1_flush_b8_v49(ctx, 0u, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7, 8u); nb8_0 = 0u; if (g_w1_stop || g_w1_blk_stop) return; }
                    } else {
                      b1_7=b1_6; b1_6=b1_5; b1_5=b1_4; b1_4=b1_3; b1_3=b1_2; b1_2=b1_1; b1_1=b1_0; b1_0=pk; nb8_1++;
                      if (nb8_1 == 8u) { w1_flush_b8_v49(ctx, 1u, b1_0,b1_1,b1_2,b1_3,b1_4,b1_5,b1_6,b1_7, 8u); nb8_1 = 0u; if (g_w1_stop || g_w1_blk_stop) return; }
                    }
                  }
                }
              }
            }
          }
        }
      }
    }
  }
  if (nb8_0 && !g_w1_stop && !g_w1_blk_stop) w1_flush_b8_v49(ctx, 0u, b0_0,b0_1,b0_2,b0_3,b0_4,b0_5,b0_6,b0_7, nb8_0);
  if (nb8_1 && !g_w1_stop && !g_w1_blk_stop) w1_flush_b8_v49(ctx, 1u, b1_0,b1_1,b1_2,b1_3,b1_4,b1_5,b1_6,b1_7, nb8_1);
}

#endif

typedef struct { u64 win_lo; u32 mode_recon, A0_tgt, B0_tgt; const w1_oc_t *oc; } w1_cb_ud_t;
COLD_NOINLINE void w1_on_eq12_cb(u32 p5, u32 m4, u32 t9, u32 w13, void *ud_raw) {
  w1_cb_ud_t *ud = (w1_cb_ud_t *)ud_raw;
  if (g_w1_stop || g_win_eq12 >= P1_CAP_EQ12_WIN || g_win_f12 >= P1_CAP_F12_BW) return;
  g_win_eq12++;
  if (ud->mode_recon && (g_p2s_f12_hi >= P2_SUP_RECON_F12_HI || g_p2s_r5_hi >= P2_SUP_RECON_R5_HI)) return;
  const w1_oc_t *oc = ud->oc;
  const w1_pb_leaf_t *lf = &g_w1_cur_leaf;
  u32 d12_tw, did, f12_vv; lsbeq_t eq12_not;
  w1_eq12_calc_eq(oc, lf, w13, t9, &d12_tw, &did, &f12_vv, &eq12_not);
  u32 n12 = extract_f12_bitslice_direct(eq12_not, t9, f12_vv, ud->mode_recon ? 0u : 1u);
  if (n12 == 0u) return;
  g_surv_f12.AL8=oc->AL8; g_surv_f12.AR8=oc->AR8; g_surv_f12.AL7=oc->AL7; g_surv_f12.AR7=oc->AR7;
  g_surv_f12.AL6=lf->AL6; g_surv_f12.AR6=lf->AR6; g_surv_f12.EL11=oc->EL11; g_surv_f12.ER11=oc->ER11;
  g_surv_f12.EL10=lf->EL10; g_surv_f12.ER10=lf->ER10; g_surv_f12.T1_12_L=oc->T12L; g_surv_f12.T1_12_R=oc->T12R;
  g_surv_f12.T1_11_L=oc->T11L; g_surv_f12.T1_11_R=oc->T11R; g_surv_f12.T1_10_L=oc->h_T10L; g_surv_f12.T1_10_R=oc->h_T10R;
  g_surv_f12.T1_9_L=lf->T9L; g_surv_f12.T1_9_R=lf->T9R; g_surv_f12.T1_8_Lb=oc->h_T1_8_L; g_surv_f12.T1_8_Rb=oc->h_T1_8_R;
  g_surv_f12.CE8_Lb=oc->h_CE8_L; g_surv_f12.CE8_Rb=oc->h_CE8_R; g_surv_f12.EL9_b=lf->EL9-1u; g_surv_f12.ER9_b=lf->ER9-1u;
  g_surv_f12.win_lo=ud->win_lo; g_surv_f12.w13=w13; g_surv_f12.d12=d12_tw; g_surv_f12.p5=p5; g_surv_f12.t9=t9; g_surv_f12.did=did; g_surv_f12.m4=m4;
  for (u32 i12 = 0u; i12 < n12 && i12 < P1_CAP_I12 && g_win_f12 < P1_CAP_F12_BW && (!ud->mode_recon || g_p2s_f12_hi < P2_SUP_RECON_F12_HI); i12++) {
    g_surv_f12.w12 = rd_r11_10(128u + i12); g_surv_f12.i12 = i12; g_win_f12++;
    if (ud->mode_recon) SUP_HL_INC(g_p2s_f12_lo, g_p2s_f12_hi);
    if (close_f12_inner(ud->mode_recon, ud->A0_tgt, ud->B0_tgt)) return;
  }
}

COLD_NOINLINE u32 phase1_run_window(u64 win_lo, u32 mode_recon, u32 A0_tgt, u32 B0_tgt) {
  g_win_f13 = 0ULL; g_win_pk6 = 0ULL; g_win_pk12 = 0ULL; g_win_eq12 = 0ULL; g_win_pk4_ovf = 0ULL; g_win_f12 = 0u; g_w1_stop = 0u;
  for (u32 sub = 0u; sub < P1_WIN_SUBWINS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; sub++) {
    for (u32 blk = 0u; blk < P1_WIN_BLOCKS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; blk++) {
      w1_caps_reset_blk();
      for (u32 pair = 0u; pair < P1_BLK_PAIRS && !g_w1_stop && !g_w1_blk_stop && g_win_f12 < P1_CAP_F12_BW; pair++) {
        u32 c0 = (pair << 8u) | (sub << 4u) | blk | (((u32)win_lo & 0x1FFu) << 23u);
        u32 c1 = (u32)(win_lo >> 9u), c2 = (u32)(win_lo >> 41u), c3 = 0u;
        blk16_t cb = chacha20_ctr_block(c0, c1, c2, c3);
        for (u32 half = 0u; half < 2u && !g_w1_stop && !g_w1_blk_stop && g_win_f12 < P1_CAP_F12_BW; half++) {
    krey32_t ks = krey32_init_val(
      half ? cb.w[8] : cb.w[0], half ? cb.w[9] : cb.w[1],
      half ? cb.w[10] : cb.w[2], half ? cb.w[11] : cb.w[3],
      half ? cb.w[12] : cb.w[4], half ? cb.w[13] : cb.w[5],
      half ? cb.w[14] : cb.w[6], half ? cb.w[15] : cb.w[7]);
          for (u32 idx = 0u; idx < P1_KREY_OUTERS && !g_w1_stop && !g_w1_blk_stop && g_win_f12 < P1_CAP_F12_BW; idx++) {
            u32 z0 = krey32_step(&ks), z1 = krey32_step(&ks), z2 = krey32_step(&ks), z3 = krey32_step(&ks);
            u32 u[6]; unpack_outer_b5k20(z0, z1, z2, z3, u);
            w1_oc_t oc; w1_build_oc(&oc, u);
            w1_cb_ud_t ud = {win_lo, mode_recon, A0_tgt, B0_tgt, &oc};
            w1_dfs_ctx_t ctx;
            ctx.oc = 0; ctx.p = 0u; ctx.m4 = 0u; ctx.on_eq12 = w1_on_eq12_cb; ctx.ud = &ud;
            w1_run_outer_128x512(&oc, &ctx);
          }
        }
      }
    }
  }
  return g_w1_stop ? (mode_recon ? g_r40_found : 1u) : 0u;
}

/* v5.1: fixed-address 19-plane d3 u32 tape requires NO per-chunk sentinel pad and NO repack! */
ALWAYS_INLINE void phase1_sort_and_pack_ef(void) { }
COLD_NOINLINE u32 phase1_collect_routeB_cores(void) {
  p1_ef_reset();
  const u64 lim_lo = P1_G_WIN_LO; u64 lo = 0ULL;
  while (lo < lim_lo && g_ncores < R40_MAX_CORES && g_ef_ins_attempts < R40_EF_INS_CAP) {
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
#define R40_V10_PACK_T8 1u
#define R40_V10_DRAW_K_BP g_scr.p2.draw_k_bp
#define R40_V10_DRAW_T_BP g_scr.p2.draw_t_bp
/*  */
#ifdef R40_V3_CUSTOM_P2_INC
#include R40_V3_CUSTOM_P2_INC
#else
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
#define R40_V10_M3_W17 0x00387c00u
#define R40_V10_M3_W19 0x3b800e00u
#define R40_V10_M3_W21 0x07cefff3u
#define R40_V10_M3_W23 0xfe0e5000u
#define R40_V10_M3_W24 0x0070f800u
#define R40_V10_M3_S1W24 0x77001c00u
#define R40_V10_M3_S0W15 0x1dc03800u
#define R40_V10_M3_S1W25 0xffbbbfe0u
#define R40_V10_M3_S0W23 0x9ffdff23u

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
  u32 c27, w26_0, c28_h, c29_h, c30_h, c37_h, c38_h, w14;
  r40_v10_lin12_t lin0;
} r40_v10_sub_hoist_t;

COLD_NOINLINE u32 r40_v10_s0_inv(u32 y){
  u32 x = 0u;
  for (u32 j = 0u; j < 32u; j++) { if (y & 1u) x ^= g_s0_inv_C[j]; y >>= 1u; }
  return x;
}
/*  */
ALWAYS_INLINE blk16_t r40_v10_init_b0(u32 c0, u32 c1_hi, u32 c2, u32 c3_lo){
  blk16_t b0;
  u32 w11 = c0;
#if R40_V10_C27Z == 0u
  u32 w12 = r40_v10_s0_inv(c1_hi - w11);
#else
  u32 w12 = r40_v10_s0_inv((c1_hi << R40_V10_C27Z) - w11);
#endif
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

/* Compact exact lin_bl8 (1,067 g billed honestly; saves ~7.3 KB -Os / ~4.8 KB -O2 .text vs unrolled Paar). */
COLD_NOINLINE void r40_v10_lin_bl8(u32 w15_0, r40_v10_lin12_t *o){
  u32 w17=R40_V10_s1(w15_0), w19=R40_V10_s1(w17), w21=R40_V10_s1(w19), w23=R40_V10_s1(w21), w24=w17<<1u, w25=R40_V10_s1(w23);
  o->w17^=w17; o->w19^=w19; o->w21^=w21; o->w23^=w23; o->w25^=w25;
  o->s1w24^=R40_V10_s1(w24); o->s1w25^=R40_V10_s1(w25);
  o->s0w15^=R40_V10_s0(w15_0); o->s0w17^=R40_V10_s0(w17); o->s0w19^=R40_V10_s0(w19); o->s0w21^=R40_V10_s0(w21); o->s0w23^=R40_V10_s0(w23);
}
/* Exact 200-XOR word-parallel lin_qlo3: 4 shared parities (t01,t02,t12,t012) + 196 output XORs = 200 g. */
COLD_NOINLINE void r40_v10_lin_qlo3_wp(u32 q, r40_v10_lin12_t *o){
  u32 m1 = 0u - (q & 1u), m2 = 0u - ((q >> 1u) & 1u), m4 = 0u - ((q >> 2u) & 1u);
  u32 t3 = m1 ^ m2, t5 = m1 ^ m4, t6 = m2 ^ m4, t7 = t3 ^ m4;
  o->w17 ^= (m1 & 0x00010080u) ^ (m2 & 0x00020500u) ^ (m4 & 0x00040800u) ^ (t5 & 0x00000200u);
  o->w19 ^= (m1 & 0x21100040u) ^ (m2 & 0x42200080u) ^ (m4 & 0x04400100u) ^ (t5 & 0x80000000u);
  o->w21 ^= (m1 & 0x00000002u) ^ (m2 & 0x0040a154u) ^ (m4 & 0x00814200u) ^ (t5 & 0x000000a8u);
  o->w23 ^= (m1 & 0x00404000u) ^ (m2 & 0x44809000u) ^ (m4 & 0x89012000u);
  o->w25 ^= (m2 & 0x42110a04u) ^ (m4 & 0x84220500u) ^ (t3 & 0x08000010u) ^ (t5 & 0x20001008u) ^ (t6 & 0x100000c0u) ^ (t7 & 0x00000020u);
  o->s1w24 ^= (m1 & 0x42200080u) ^ (m2 & 0x84400100u) ^ (m4 & 0x08800200u);
  o->s1w25 ^= (m1 & 0x02011104u) ^ (m2 & 0xa4022208u) ^ (m4 & 0x40444410u) ^ (t3 & 0x00100000u) ^ (t5 & 0x08000000u) ^ (t6 & 0x00200000u);
  o->s0w15 ^= (m1 & 0x00880100u) ^ (m2 & 0x01100200u) ^ (m4 & 0x02200400u);
  o->s0w17 ^= (m1 & 0x40202200u) ^ (m2 & 0x814044aau) ^ (m4 & 0x02008900u) ^ (t5 & 0x00800055u);
  o->s0w19 ^= (m1 & 0x84100844u) ^ (m2 & 0x08005081u) ^ (m4 & 0x0000a122u) ^ (t3 & 0x00200008u) ^ (t5 & 0x11000000u) ^ (t6 & 0x00800010u) ^ (t7 & 0x00400000u);
  o->s0w21 ^= (m1 & 0x54000004u) ^ (m2 & 0x80441508u) ^ (m4 & 0x00802a80u) ^ (t3 & 0x00008000u) ^ (t5 & 0x00220000u) ^ (t6 & 0x00110060u) ^ (t7 & 0x00080010u);
  o->s0w23 ^= (m1 & 0x00008890u) ^ (m2 & 0x24010200u) ^ (m4 & 0x40220400u) ^ (t3 & 0x00080000u) ^ (t5 & 0x10000000u) ^ (t6 & 0x08100000u);
}
#if R40_V10_MODE != 3u
#error "v4.5 supports R40_V10_MODE == 3u only"
#endif
ALWAYS_INLINE void r40_v10_lin_qlo3(u32 q26, r40_v10_lin12_t *o){ r40_v10_lin_qlo3_wp(q26 >> 26u, o); }
/* Exact 1-bit signed flip update: returns y + ((x ^ mask) - x); unrolls on compile-time mask. */
COLD_NOINLINE u32 r40_v10_sflip_mask(u32 y, u32 x, u32 mask){
  u32 out = y, p = 0u, s = 0u, act = 0u;
  for (u32 i = 0u; i < 32u; i++){
    u32 yi = (y >> i) & 1u;
    if ((mask >> i) & 1u){
      u32 xi = (x >> i) & 1u;
      if (!act){
        out ^= (1u << i);
        p = yi ^ xi; s = xi; act = 1u;
      } else {
        out ^= ((p ^ 1u) << i);
        if (i < 31u){
          u32 bs = yi ^ xi, eq = (s ^ xi) ^ 1u;
          p = bs ^ (p & (eq ^ bs)); s = xi;
        }
      }
    } else if (act){
      out ^= (p << i);
      if (i < 31u) p = p & (yi ^ s);
    }
  }
  return out;
}
#define R40_V10_Q3_W26 0x19800600u
#define R40_V10_Q4_W26 0x33000c00u
#define R40_V10_Q5_W26 0x66001800u
#define R40_V10_Q3_S1W24 0x11000400u
#define R40_V10_Q4_S1W24 0x22000800u
#define R40_V10_Q5_S1W24 0x44001000u
#define R40_V10_Q3_W19 0x08800200u
#define R40_V10_Q4_W19 0x11000400u
#define R40_V10_Q5_W19 0x22000800u
COLD_NOINLINE void r40_v10_flip_q5(r40_v10_lin12_t *o){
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
COLD_NOINLINE void r40_v10_flip_q4(r40_v10_lin12_t *o){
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
COLD_NOINLINE void r40_v10_flip_q3(r40_v10_lin12_t *o){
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

COLD_NOINLINE r40_v10_batch_hoist_t r40_v10_hoist_batch(sw_hoist_t sw, u32 batch_off){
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

COLD_NOINLINE void r40_v10_sflip_gap(u32 base, u32 *out, u32 *p, u32 s, u32 lo, u32 hi){
  u32 pv = *p, ov = *out;
  for (u32 i = lo; i < hi; i++){
    u32 bi = (base >> i) & 1u;
    ov |= (bi ^ pv) << i;
    pv = pv & (bi ^ s);
  }
  *out = ov; *p = pv;
}
COLD_NOINLINE void r40_v10_sflip_hit(u32 base, u32 *out, u32 *p, u32 *s, u32 s2, u32 i){
  u32 bi = (base >> i) & 1u, pv = *p, sv = *s;
  if (pv == 0u){ *out |= (bi ^ 1u) << i; *p = bi ^ s2; *s = s2; }
  else {
    u32 bp = bi ^ pv, bs2 = bi ^ s2, eq = (sv ^ s2) ^ 1u;
    *out |= (bp ^ 1u) << i; *p = bs2 ^ (pv & (eq ^ bs2)); *s = s2;
  }
}
/* Exact k=5 (q -> q|32, bit 31 flip) r=16 update: 82g e17 + 91g a17 = 173g! */
COLD_NOINLINE void r40_v10_r16_k5(const r40_v10_r16_st_t *st, u32 ef15_x31, u32 ab15_x31, u32 *e17_o, u32 *a17_o){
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
/* Exact sparse signed-delta r=16 update for bit (26+k), k in {0..4}:
 * dx1/dx0 rotate only the (6-k)-bit carry run fe/fa (zero overlap except k=0 bit 20 where f0=1 -> ~f5);
 * dCH_p = df_p - 2*(df_p & (f15_p ^ e16_p)), dMJ_p = dm_p - 2*(dm_p & a16_p).
 * Exact 2-input DAG: k=0 796g, k=1 681g, k=2 544g, k=3 401g (k5-only state), k=4 300g. */
COLD_NOINLINE r40_v10_r16_st_t r40_v10_r16_step(const r40_v10_r16_st_t *p, u32 k, u32 f15, u32 a15, u32 ef15_x, u32 ab15_x){
  (void)a15;
  r40_v10_r16_st_t n;
  u32 b0 = 26u + k, w = 6u - k;
  u32 fe = 1u << b0, fa = 1u << b0;
  u32 ce = 1u, ca = 1u;
  for (u32 j = 1u; j < w; j++){
    u32 bp = b0 + j;
    ce &= (p->e16_top >> (bp - 1u)) & 1u;
    ca &= (p->a16_top >> (bp - 1u)) & 1u;
    fe |= ce << bp;
    fa |= ca << bp;
  }
  u32 dx1 = R40_V10_S1(fe), dx0 = R40_V10_S0(fa);
  u32 top_run = 0u - (1u << b0);
  u32 s1m = ((top_run >> 6u) | (top_run << 26u)) | ((top_run >> 11u) | (top_run << 21u)) | ((top_run >> 25u) | (top_run << 7u));
  u32 s0m = ((top_run >> 2u) | (top_run << 30u)) | ((top_run >> 13u) | (top_run << 19u)) | ((top_run >> 22u) | (top_run << 10u));
  u32 de = 0u, da = 0u;
  de += (dx1 & s1m) - (((dx1 & p->S1) & 0x7FFFFFFFu) << 1u);
  da += (dx0 & s0m) - (((dx0 & p->S0) & 0x7FFFFFFFu) << 1u);
  u32 df = fe & ef15_x, dm = fa & ab15_x;
  de += df - (((df & (f15 ^ p->e16_top)) & 0x7FFFFFFFu) << 1u);
  da += dm - (((dm & p->a16_top) & 0x7FFFFFFFu) << 1u);
  n.e16_top = p->e16_top ^ fe;
  n.a16_top = p->a16_top ^ fa;
  n.S1 = p->S1 ^ dx1;
  n.S0 = p->S0 ^ dx0;
  n.e17 = p->e17 + de;
  n.a17 = p->a17 + de + da;
  return n;
}

COLD_NOINLINE r40_v10_sub_hoist_t r40_v10_hoist_sub3(const r40_v10_batch_hoist_t *bh, u32 batch_off, u32 bl18, const r40_v10_lin12_t *lin_bl, u32 qlo26){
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
  h.w26_0 = bh->c26 + l0.s1w24 + l0.w19;
  h.c27 = bh->c27 + (l0.s1w25 & ~R40_V10_M3_S1W25);
  h.c28_h = bh->c28 + (l0.w21 & ~R40_V10_M3_W21);
  h.c29_h = bh->c29 + bl18 + qlo26;
  h.c30_h = (R40_V10_W14_FIXED ? 0x80000000u : bh->w14) + (l0.w23 & ~R40_V10_M3_W23) + (l0.s0w15 & ~R40_V10_M3_S0W15);
  h.c37_h = 0x766a0abbu + (l0.w21 & ~R40_V10_M3_W21) + (l0.s0w15 & ~R40_V10_M3_S0W15);
  h.c38_h = 0x81c2c92eu + h.w15_0 + (l0.s0w23 & ~R40_V10_M3_S0W23);
  h.w14 = bh->w14;
  return h;
}

#define R40_V10_RND(w_expr, kval) do { \
  u32 _t1 = h + ((w_expr) + (kval)) + R40_V10_S1(e) + R40_V10_CH(e,f,g); \
  u32 _xn = a ^ b; u32 _mj = ((_xn & xab) ^ b); \
  xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + R40_V10_S0(a) + _mj; \
} while(0)

ALWAYS_INLINE u32 r40_v10_eval_lane(const r40_v10_batch_hoist_t *bh, const r40_v10_sub_hoist_t *sh, const r40_v10_lin12_t *lq, u32 q_hi_shifted, u32 e17, u32 a17, u32 w26_in, u32 full32){
  u32 a16 = sh->a16_0 + q_hi_shifted, e16 = sh->e16_0 + q_hi_shifted;
  u32 xab = sh->xab16_lo | ((a16 ^ bh->a15) & 0xE0000000u);
  u32 xef = sh->xef16_lo | ((e16 ^ bh->e15) & 0xE0000000u);
  u32 mw17 = R40_V10_M3_W17, mw19 = R40_V10_M3_W19, mw21 = R40_V10_M3_W21;
  u32 a = a17, b = a16, c = bh->a15, d = bh->b15;
  u32 e = e17, f = e16, g = bh->e15, h = bh->f15;
  u32 w17 = lq->w17, w19 = lq->w19, w21 = lq->w21, w23 = lq->w23, w24 = w17 << 1u, w25 = lq->w25;
  { u32 _t1 = sh->c_r17_h + (w17 & mw17) + R40_V10_S1(e) + (g ^ (e & xef));
    u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
  { u32 _t1 = sh->c_r18_h + R40_V10_S1(e) + R40_V10_CH(e,f,g);
    u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
  { u32 _t1 = (sh->c_r19_h + q_hi_shifted + (w19 & mw19)) + R40_V10_S1(e) + R40_V10_CH(e,f,g);
    u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
  R40_V10_RND(0u, 0x2de92c6fu);
  R40_V10_RND(w21, 0x4a7484aau);
  { u32 _t1 = h + (sh->c_r22_h + q_hi_shifted) + R40_V10_S1(e) + R40_V10_CH(e,f,g);
    u32 _xn = a ^ b; u32 _t2 = R40_V10_S0(a) + ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + _t2; }
  R40_V10_RND(w23, 0x76f988dau);
  R40_V10_RND(w24, 0x983e5152u);
  R40_V10_RND(w25, 0xa831c66du);
  u32 w26 = w26_in;
  R40_V10_RND(w26, 0xb00327c8u);
  u32 w27 = (lq->s1w25 & R40_V10_M3_S1W25) + sh->c27;
  R40_V10_RND(w27, 0xbf597fc7u);
  u32 w28 = R40_V10_s1(w26) + (sh->c28_h + (w21 & mw21));
  R40_V10_RND(w28, 0xc6e00bf3u);
  u32 w29 = R40_V10_s1(w27) + (sh->c29_h + q_hi_shifted);
  R40_V10_RND(w29, 0xd5a79147u);
  u32 w30 = R40_V10_s1(w28) + (sh->c30_h + (w23 & R40_V10_M3_W23) + (lq->s0w15 & R40_V10_M3_S0W15));
  R40_V10_RND(w30, 0x06ca6351u);
  u32 w31 = R40_V10_s1(w29) + (w24 + (sh->w15_0 | q_hi_shifted));
  R40_V10_RND(w31, 0x14292967u);
  u32 w32 = R40_V10_s1(w30) + (w25 + lq->s0w17);
  R40_V10_RND(w32, 0x27b70a85u);
  u32 w33 = R40_V10_s1(w31) + w26 + w17;
  R40_V10_RND(w33, 0x2e1b2138u);
  u32 w34 = R40_V10_s1(w32) + (w27 + lq->s0w19);
  R40_V10_RND(w34, 0x4d2c6dfcu);
  u32 w35 = R40_V10_s1(w33) + w28 + w19;
  R40_V10_RND(w35, 0x53380d13u);
  u32 w36 = R40_V10_s1(w34) + (w29 + lq->s0w21);
  R40_V10_RND(w36, 0x650a7354u);
  { u32 _t1 = h + R40_V10_S1(e) + R40_V10_CH(e,f,g) + R40_V10_s1(w35) + w30 + (sh->c37_h + (w21 & mw21) + (lq->s0w15 & R40_V10_M3_S0W15));
    u32 _xn = a ^ b; u32 _mj = ((_xn & xab) ^ b);
    xab = _xn; h = g; g = f; f = e; e = d + _t1; d = c; c = b; b = a; a = _t1 + R40_V10_S0(a) + _mj; }
  { u32 _a38 = h + (sh->c38_h + (lq->s0w23 & R40_V10_M3_S0W23)) + R40_V10_s1(w36) + w31 + R40_V10_S1(e) + R40_V10_CH(e,f,g) + R40_V10_S0(a) + (((a ^ b) & xab) ^ b);
    return full32 ? (_a38 + q_hi_shifted) : (_a38 & 0x07FFFFFFu); }
}
#undef R40_V10_RND

COLD_NOINLINE void r40_v10_acc_one(u32 w_dst, u32 bi_l, u32 a38){
  u32 k27 = a38 & 0x07FFFFFFu;
  for (u32 p = 0u; p < 27u; p++) R40_V10_DRAW_K_BP[p][w_dst] |= ((k27 >> p) & 1u) << bi_l;
  for (u32 p = 0u; p < 13u; p++) R40_V10_DRAW_T_BP[p][w_dst] |= ((a38 >> p) & 1u) << bi_l;
}

COLD_NOINLINE u32 r40_v10_gen_or_eval(sw_hoist_t sw, u32 batch_off, u32 single_bi){
  u32 is_one = (u32)(single_bi < R40_B_FILL);
  u32 gi_lim = is_one ? 1u : 8u;
  u32 t_bl = single_bi >> 6u, t_qlo = single_bi & 7u, t_qhi = (single_bi >> 3u) & 7u;
  r40_v10_batch_hoist_t bh = r40_v10_hoist_batch(sw, batch_off);
  u32 ef31 = (bh.ef15_x >> 31u) & 1u, ab31 = (bh.ab15_x >> 31u) & 1u;
  u16 _ls_bl = 1u;
  for (u32 bl = is_one ? t_bl : 0u; is_one ? (bl == t_bl) : (_ls_bl != R40_LFSR15_END); bl++, _ls_bl = R40_LFSR15_STEP(_ls_bl)){
    u32 bl18 = bl << 18u;
    r40_v10_lin12_t lin_bl = bh.lin_batch;
    r40_v10_lin_bl8(bl18, &lin_bl);
    u32 e16_bl = bh.e16_b0 + bl18, a16_bl = bh.a16_b0 + bl18;
    u32 w0_bl = bl << 1u;
    if (!is_one) {
      for (u32 p = 0u; p < 27u; p++) { R40_V10_DRAW_K_BP[p][w0_bl] = 0u; R40_V10_DRAW_K_BP[p][w0_bl + 1u] = 0u; }
      for (u32 p = 0u; p < 13u; p++) { R40_V10_DRAW_T_BP[p][w0_bl] = 0u; R40_V10_DRAW_T_BP[p][w0_bl + 1u] = 0u; }
    }
    r40_v10_r16_st_t st0;
    st0.e16_top = e16_bl; st0.a16_top = a16_bl;
    st0.S1 = R40_V10_S1(e16_bl); st0.S0 = R40_V10_S0(a16_bl);
    u32 t1_0 = bh.c_r16 + st0.S1 + R40_V10_CH(e16_bl, bh.e15, bh.f15);
    st0.e17 = bh.c15 + t1_0;
    st0.a17 = t1_0 + st0.S0 + R40_V10_MAJ(a16_bl, bh.a15, bh.b15);
    for (u32 b2 = is_one ? ((t_qlo >> 2u) & 1u) : 0u; b2 < 2u; b2++){
      r40_v10_r16_st_t st2 = b2 ? r40_v10_r16_step(&st0, 2u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st0;
      for (u32 b1 = is_one ? ((t_qlo >> 1u) & 1u) : 0u; b1 < 2u; b1++){
        r40_v10_r16_st_t st1 = b1 ? r40_v10_r16_step(&st2, 1u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st2;
        for (u32 b0 = is_one ? (t_qlo & 1u) : 0u; b0 < 2u; b0++){
          r40_v10_r16_st_t sq0 = b0 ? r40_v10_r16_step(&st1, 0u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st1;
          u32 qlo = (b2 << 2u) | (b1 << 1u) | b0;
          r40_v10_sub_hoist_t sh = r40_v10_hoist_sub3(&bh, batch_off, bl18, &lin_bl, qlo << 26u);
          r40_v10_r16_st_t sq1 = r40_v10_r16_step(&sq0, 3u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
          r40_v10_r16_st_t sq2 = r40_v10_r16_step(&sq0, 4u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
          r40_v10_r16_st_t sq3 = r40_v10_r16_step(&sq2, 3u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
          r40_v10_lin12_t lq = sh.lin0;
          u32 w26_g = sh.w26_0;
          for (u32 gi = 0u; gi < gi_lim; gi++){
            u32 qhi = 0u;
            if (is_one){
              qhi = t_qhi;
              if (t_qhi & 1u) r40_v10_flip_q3(&lq);
              if (t_qhi & 2u) r40_v10_flip_q4(&lq);
              if (t_qhi & 4u) r40_v10_flip_q5(&lq);
              w26_g = bh.c26 + lq.s1w24 + lq.w19;
            } else {
              /* Gray-order qhi = {0,1,3,2,6,7,5,4}: constant XOR masks (0 g free NOT)
               * + single sflip_mask site + single r16_k5 & single eval_lane site! */
              qhi = gi ^ (gi >> 1u);
              if (gi > 0u){
                u32 sm_x, sm_m;
                if (gi & 1u){
                  sm_x = (lq.s1w24 & R40_V10_Q3_S1W24) | (lq.w19 & R40_V10_Q3_W19); sm_m = R40_V10_Q3_W26;
                } else if (gi == 2u || gi == 6u){
                  sm_x = (lq.s1w24 & R40_V10_Q4_S1W24) | (lq.w19 & R40_V10_Q4_W19); sm_m = R40_V10_Q4_W26;
                } else {
                  sm_x = (lq.s1w24 & R40_V10_Q5_S1W24) | (lq.w19 & R40_V10_Q5_W19); sm_m = R40_V10_Q5_W26;
                }
                w26_g = r40_v10_sflip_mask(w26_g, sm_x, sm_m);
                if (gi & 1u) r40_v10_flip_q3(&lq);
                else if (gi == 2u || gi == 6u) r40_v10_flip_q4(&lq);
                else r40_v10_flip_q5(&lq);
              }
            }
            u32 qlo2 = qhi & 3u;
            r40_v10_r16_st_t sqh = (qlo2 == 0u) ? sq0 : (qlo2 == 1u) ? sq1 : (qlo2 == 2u) ? sq2 : sq3;
            u32 e17g = sqh.e17, a17g = sqh.a17;
            if (qhi & 4u) r40_v10_r16_k5(&sqh, ef31, ab31, &e17g, &a17g);
            u32 a38 = r40_v10_eval_lane(&bh, &sh, &lq, qhi << 29u, e17g, a17g, w26_g, is_one);
            if (is_one) return a38;
            r40_v10_acc_one(w0_bl + (qhi >> 2u), ((qhi & 3u) << 3u) | qlo, a38);
          }
        }
      }
    }
  }
  return 0u;
}
ALWAYS_INLINE void r40_v10_gen_batch_draws(sw_hoist_t sw, u32 batch_off){
  (void)r40_v10_gen_or_eval(sw, batch_off, R40_B_FILL);
}

#endif /* R40_K86_P2_V10_C_INC */
#endif /* R40_V3_CUSTOM_P2_INC */

/* Single-lane a38 evaluator sharing r40_v10_gen_or_eval() (0 extra .text, 0 sha256_k40_at calls!). */
ALWAYS_INLINE u32 a38_eval_one(sw_hoist_t sw, u32 batch_off, u32 bi) {
  return r40_v10_gen_or_eval(sw, batch_off, bi);
}

/* === R40 v5.0: 1-line OrOffCompact k=8 (C=256, s_leaf=64, 0 tag_bp, 0 mark_bp) + natural unary EF + pruned prefix tree + Mode A draw_t_bp[13] === */
_Static_assert(R40_V3_B == 8192u && R40_V3_C == 256u && R40_V3_S_LEAF == 32u && R40_V3_W_LEAF == 1u, "k=8 nw=2 OrOffCompact geometry");
_Static_assert((R40_V3_B_FILL % 64u) == 0u && R40_V3_T_WORDS * 32u == R40_V3_B_FILL, "B_fill=N*64, draw_t_bp exact");
_Static_assert(R40_V3_KB_DRAW == 27u && R40_V3_KB_LEAF == 19u && (R40_V3_T_WORDS % 4u) == 0u, "d=5 k=8 leaf & 4x unroll exact");

ALWAYS_INLINE u32 r40_v50_popcnt32(u32 x) {
  x = x - ((x >> 1u) & 0x55555555u);
  x = (x & 0x33333333u) + ((x >> 2u) & 0x33333333u);
  x = (x + (x >> 4u)) & 0x0F0F0F0Fu;
  x = x + (x >> 8u);
  x = x + (x >> 16u);
  return x & 0x3Fu;
}
COLD_NOINLINE u32 r40_v50_take_k_ones(u32 x, u32 k, u32 *out_pop) {
  u32 s1 = (x & 0x55555555u) + ((x >> 1u) & 0x55555555u);
  u32 s2 = (s1 & 0x33333333u) + ((s1 >> 2u) & 0x33333333u);
  u32 s4 = (s2 & 0x0F0F0F0Fu) + ((s2 >> 4u) & 0x0F0F0F0Fu);
  u32 s8 = (s4 & 0x00FF00FFu) + ((s4 >> 8u) & 0x00FF00FFu);
  u32 pop = (s8 & 0x1Fu) + ((s8 >> 16u) & 0x1Fu);
  *out_pop = pop;
  u32 rem = k, pos = 0u, v4 = s4, v2 = s2, v1 = s1, vx = x;
  u32 c16 = s8 & 0x1Fu, g16 = (u32)(rem >= c16), m16 = 0u - g16;
  rem -= c16 & m16; pos += 16u & m16;
  v4 = g16 ? (v4 >> 16u) : v4; v2 = g16 ? (v2 >> 16u) : v2; v1 = g16 ? (v1 >> 16u) : v1; vx = g16 ? (vx >> 16u) : vx;
  u32 c8 = v4 & 0x0Fu, g8 = (u32)(rem >= c8), m8 = 0u - g8;
  rem -= c8 & m8; pos += 8u & m8;
  v2 = g8 ? (v2 >> 8u) : v2; v1 = g8 ? (v1 >> 8u) : v1; vx = g8 ? (vx >> 8u) : vx;
  u32 c4 = v2 & 0x07u, g4 = (u32)(rem >= c4), m4 = 0u - g4;
  rem -= c4 & m4; pos += 4u & m4;
  v1 = g4 ? (v1 >> 4u) : v1; vx = g4 ? (vx >> 4u) : vx;
  u32 c2 = v1 & 0x03u, g2 = (u32)(rem >= c2), m2 = 0u - g2;
  rem -= c2 & m2; pos += 2u & m2;
  vx = g2 ? (vx >> 2u) : vx;
  pos += (u32)(rem >= (vx & 1u));
  u32 b = 1u;
  b = (pos & 1u) ? (b << 1u) : b;
  b = (pos & 2u) ? (b << 2u) : b;
  b = (pos & 4u) ? (b << 4u) : b;
  b = (pos & 8u) ? (b << 8u) : b;
  b = (pos & 16u) ? (b << 16u) : b;
  u32 all_m = 0u - (u32)(k >= pop);
  return ((b - 1u) | all_m) & x;
}
ALWAYS_INLINE u32 r40_v50_mask_ge_zr_w(u32 zR_rel, u32 sw_all_mask) {
  u32 gt0 = 0u - (u32)(zR_rel > 0u);
  u32 lt32 = 0u - (u32)(zR_rel < 32u);
  u32 b = 1u;
  b = (zR_rel & 1u) ? (b << 1u) : b;
  b = (zR_rel & 2u) ? (b << 2u) : b;
  b = (zR_rel & 4u) ? (b << 4u) : b;
  b = (zR_rel & 8u) ? (b << 8u) : b;
  b = (zR_rel & 16u) ? (b << 16u) : b;
  u32 lt_m = ((b - 1u) & gt0 & lt32) | (~lt32);
  return (~lt_m) ^ sw_all_mask;
}
ALWAYS_INLINE u32 r40_v50_mask_ge_small(u32 zR, u32 swa, u32 w_bits) {
  u32 b = 1u;
  if (w_bits >= 1u) b = (zR & 1u) ? (b << 1u) : b;
  if (w_bits >= 2u) b = (zR & 2u) ? (b << 2u) : b;
  if (w_bits >= 3u) b = (zR & 4u) ? (b << 4u) : b;
  if (w_bits >= 4u) b = (zR & 8u) ? (b << 8u) : b;
  return (~(b - 1u)) ^ swa;
}
COLD_NOINLINE void r40_v50_word_sw_masks(u32 mark_w, u32 z32, u32 sw_out[5]) {
  u32 s1 = (mark_w & 0x55555555u) + ((mark_w >> 1u) & 0x55555555u);
  u32 s2 = (s1 & 0x33333333u) + ((s1 >> 2u) & 0x33333333u);
  u32 s4 = (s2 & 0x0F0F0F0Fu) + ((s2 >> 4u) & 0x0F0F0F0Fu);
  u32 s8 = (s4 & 0x00FF00FFu) + ((s4 >> 8u) & 0x00FF00FFu);
  u32 mL16 = s8 & 0x1Fu, zL16 = z32 & 15u, zR16 = (zL16 + mL16) & 15u;
  sw_out[4] = r40_v50_mask_ge_small(zR16, 0u - (((z32 + mL16) >> 4u) & 1u), 4u) & 0x0000FFFFu;
  u32 mL8_0 = s4 & 0x0Fu, mL8_1 = (s4 >> 16u) & 0x0Fu;
  u32 zL8_0 = zL16 & 7u, zL8_1 = zR16 & 7u;
  u32 zR8_0 = (zL8_0 + mL8_0) & 7u, zR8_1 = (zL8_1 + mL8_1) & 7u;
  u32 m8_0 = r40_v50_mask_ge_small(zR8_0, 0u - (((zL16 + mL8_0) >> 3u) & 1u), 3u);
  u32 m8_1 = r40_v50_mask_ge_small(zR8_1, 0u - (((zR16 + mL8_1) >> 3u) & 1u), 3u);
  sw_out[3] = (m8_0 & 0x00FFu) | ((m8_1 & 0x00FFu) << 16u);
  u32 z8[4] = { zL8_0, zR8_0, zL8_1, zR8_1 }, z4[8], sw2 = 0u;
  for (u32 n = 0u; n < 4u; n++) {
    u32 mL = (s2 >> (n * 8u)) & 7u, z = z8[n], zL = z & 3u, zR = (zL + mL) & 3u;
    sw2 |= (r40_v50_mask_ge_small(zR, 0u - (((z + mL) >> 2u) & 1u), 2u) & 0xFu) << (n * 8u);
    z4[2u * n] = zL; z4[2u * n + 1u] = zR;
  }
  sw_out[2] = sw2;
  u32 z2[16], sw1 = 0u;
  for (u32 n = 0u; n < 8u; n++) {
    u32 mL = (s1 >> (n * 4u)) & 3u, z = z4[n], zL = z & 1u, zR = (zL + mL) & 1u;
    sw1 |= (((3u ^ zR) ^ (0u - (((z + mL) >> 1u) & 1u))) & 3u) << (n * 4u);
    z2[2u * n] = zL; z2[2u * n + 1u] = zR;
  }
  sw_out[1] = sw1;
  u32 z0_mask = 0u;
  for (u32 n = 0u; n < 16u; n++) z0_mask |= z2[n] << (n * 2u);
  u32 m0 = mark_w & 0x55555555u, m1 = (mark_w >> 1u) & 0x55555555u;
  sw_out[0] = (m0 ^ m1) & (m1 ^ z0_mask);
}
COLD_NOINLINE u32 r40_v50_apply_sw5(u32 x, const u32 sw[5]) {
  u32 df;
  df = (x ^ (x >> 1u)) & sw[0];  x ^= df ^ (df << 1u);
  df = (x ^ (x >> 2u)) & sw[1];  x ^= df ^ (df << 2u);
  df = (x ^ (x >> 4u)) & sw[2];  x ^= df ^ (df << 4u);
  df = (x ^ (x >> 8u)) & sw[3];  x ^= df ^ (df << 8u);
  df = (x ^ (x >> 16u)) & sw[4]; x ^= df ^ (df << 16u);
  return x;
}
/* Hypercube Butterfly-OrOffCompact (m_grp=128, nw=4, 56 stages) + 32x32 round-robin transpose! */
COLD_NOINLINE void v51_transpose_32x32(u32 a[32]) {
  static const u32 masks[5] = { 0x55555555u, 0x33333333u, 0x0F0F0F0Fu, 0x00FF00FFu, 0x0000FFFFu };
  for (u32 st = 0u; st < 5u; st++) {
    u32 sh = 1u << st, m = masks[st];
    for (u32 base = 0u; base < 32u; base += (sh << 1u)) {
      for (u32 o = 0u; o < sh; o++) {
        u32 i = base + o, j = i + sh, t = ((a[i] >> sh) ^ a[j]) & m;
        a[i] ^= (t << sh); a[j] ^= t;
      }
    }
  }
}
COLD_NOINLINE void v51_cswap_pair(u32 wa, u32 wb, u32 sw, u32 bit_pos) {
  u32 dm = (g_scr.p2.v_bp[wa] ^ g_scr.p2.v_bp[wb]) & sw;
  g_scr.p2.v_bp[wa] ^= dm; g_scr.p2.v_bp[wb] ^= dm;
  for (u32 p = 0u; p < bit_pos; p++) {
    dm = (g_scr.p2.draw_k_bp[p][wa] ^ g_scr.p2.draw_k_bp[p][wb]) & sw;
    g_scr.p2.draw_k_bp[p][wa] ^= dm; g_scr.p2.draw_k_bp[p][wb] ^= dm;
  }
}
COLD_NOINLINE void v51_bfly_oc_split_nw2(u32 wa, u32 wb, u32 bit_pos) {
  u32 *v_bp = g_scr.p2.v_bp;
  u32 wi[2]; wi[0] = wa; wi[1] = wb;
  u32 n1 = 0u, n0 = 0u;
  for (u32 i = 0u; i < 2u; i++) {
    u32 w = wi[i], vw = v_bp[w], bw = g_scr.p2.draw_k_bp[bit_pos][w], m1 = vw & bw;
    g_scr.p2.draw_k_bp[bit_pos][w] = m1;
    n1 += r40_v50_popcnt32(m1); n0 += r40_v50_popcnt32(vw & ~bw);
  }
  u32 c1 = (u32)(n1 > 32u), c0 = (u32)(n0 > 32u), mc1 = 0u - c1, mc0 = 0u - c0, mca = ~(mc1 | mc0);
  u32 rem = c1 ? (n1 - 32u) : (c0 ? (n0 - 32u) : (32u - n1));
  u8 c2[2];
  for (u32 i = 0u; i < 2u; i++) {
    u32 w = wi[i], vw = v_bp[w], m1 = g_scr.p2.draw_k_bp[bit_pos][w], m0 = vw & ~m1;
    u32 src = (m1 & mc1) | (m0 & mc0) | ((~vw) & mca), pop = 0u;
    u32 sel = r40_v50_take_k_ones(src, rem, &pop);
    rem = (rem > pop) ? (rem - pop) : 0u;
    u32 mk = (m1 & ~(sel & mc1)) | ((~vw) & mc0) | (sel & (mca | mc0));
    g_scr.p2.draw_k_bp[bit_pos][w] = mk; v_bp[w] = vw & ~(sel & (mc1 | mc0));
    c2[i] = (u8)r40_v50_popcnt32(mk);
  }
  u32 zw0 = 0u, zw1 = (u32)c2[0] & 31u;
  for (u32 i = 0u; i < 2u; i++) {
    u32 w = wi[i], sw5[5];
    r40_v50_word_sw_masks(g_scr.p2.draw_k_bp[bit_pos][w], i ? zw1 : zw0, sw5);
    v_bp[w] = r40_v50_apply_sw5(v_bp[w], sw5);
    for (u32 p = 0u; p < bit_pos; p++) g_scr.p2.draw_k_bp[p][w] = r40_v50_apply_sw5(g_scr.p2.draw_k_bp[p][w], sw5);
  }
  v51_cswap_pair(wa, wb, r40_v50_mask_ge_zr_w(zw1, 0u - (((u32)c2[0] >> 5u) & 1u)), bit_pos);
}
COLD_NOINLINE void r40_v51_bfly_partition_k8(void) {
  u32 tile[32];
  for (u32 p = 0u; p < R40_V3_KB_DRAW; p++) {
    for (u32 sub = 0u; sub < 4u; sub++) {
      for (u32 q_hi = 0u; q_hi < 2u; q_hi++) {
        for (u32 gl = 0u; gl < 32u; gl++) {
          u32 bl = (gl << 2u) | sub;
          tile[gl] = (gl < R40_V51_N_GROUPS) ? g_scr.p2.draw_k_bp[p][(bl << 1u) | q_hi] : 0u;
        }
        v51_transpose_32x32(tile);
        for (u32 ql = 0u; ql < 32u; ql++) g_scr.p2.v_bp[(sub << 6u) | (q_hi << 5u) | ql] = tile[ql];
      }
    }
    for (u32 w = 0u; w < 256u; w++) g_scr.p2.draw_k_bp[p][w] = g_scr.p2.v_bp[w];
  }
  u32 lo_m = (1u << R40_V51_N_GROUPS) - 1u;
  for (u32 c = 0u; c < 256u; c++) g_scr.p2.v_bp[c] = lo_m;
  for (u32 t = 0u; t < R40_V3_K_LVL; t++) {
    u32 stride = 1u << (R40_V3_K_LVL - 1u - t), bit_pos = (R40_V3_KB_DRAW - 1u) - t;
    for (u32 h = 0u; h < 256u; h++) {
      if (h & stride) continue;
      v51_bfly_oc_split_nw2(h ^ stride, h, bit_pos);
    }
  }
}

COLD_NOINLINE u32 reconstruct_and_confirm_core(blk16_t b0, state8_t cv1, u32 core_idx) {
  if (core_idx >= R40_MAX_CORES) return 0u;
  u64 win_lo = rd_core_wlo(core_idx);
  g_recon_b0 = b0; g_recon_cv1 = cv1; g_recon_tmp.ok = 0u;
  return phase1_run_window(win_lo, 1u, cv1.w[0], cv1.w[1]);
}

#define R40_T13_AND_W(m_, w_) do { \
  (m_) = (g_scr.p2.draw_t_bp[0][(w_)] ^ mt0); \
  (m_) &= (g_scr.p2.draw_t_bp[1][(w_)] ^ mt1); \
  (m_) &= (g_scr.p2.draw_t_bp[2][(w_)] ^ mt2); \
  (m_) &= (g_scr.p2.draw_t_bp[3][(w_)] ^ mt3); \
  (m_) &= (g_scr.p2.draw_t_bp[4][(w_)] ^ mt4); \
  (m_) &= (g_scr.p2.draw_t_bp[5][(w_)] ^ mt5); \
  (m_) &= (g_scr.p2.draw_t_bp[6][(w_)] ^ mt6); \
  (m_) &= (g_scr.p2.draw_t_bp[7][(w_)] ^ mt7); \
  (m_) &= (g_scr.p2.draw_t_bp[8][(w_)] ^ mt8); \
  (m_) &= (g_scr.p2.draw_t_bp[9][(w_)] ^ mt9); \
  (m_) &= (g_scr.p2.draw_t_bp[10][(w_)] ^ mt10); \
  (m_) &= (g_scr.p2.draw_t_bp[11][(w_)] ^ mt11); \
  (m_) &= (g_scr.p2.draw_t_bp[12][(w_)] ^ mt12); \
} while (0)

/* Mode A hit verifier: gidx and FULL 32-bit k32 are ALREADY in registers (ZERO ef_scan, ZERO n_cm tie loss!). */
COLD_NOINLINE u32 check_hit_v50(sw_hoist_t sw, u32 batch_off, u32 gidx, u32 k32) {
  u32 mt0  = ((k32 >> 0u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt1  = ((k32 >> 1u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt2  = ((k32 >> 2u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt3  = ((k32 >> 3u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt4  = ((k32 >> 4u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt5  = ((k32 >> 5u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt6  = ((k32 >> 6u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt7  = ((k32 >> 7u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt8  = ((k32 >> 8u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt9  = ((k32 >> 9u)  & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt10 = ((k32 >> 10u) & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt11 = ((k32 >> 11u) & 1u) ? 0u : 0xFFFFFFFFu;
  u32 mt12 = ((k32 >> 12u) & 1u) ? 0u : 0xFFFFFFFFu;
  u32 hit_bi = R40_B_FILL, n_a38 = 0u;
  for (u32 wb = 0u; wb < R40_V3_T_WORDS; wb += 4u) {
    for (u32 q = 0u; q < 4u; q++) {
      u32 w = wb + q, mq;
      R40_T13_AND_W(mq, w);
      if (!mq) continue;
      for (u32 bi = 0u; bi < 32u; bi++) {
        if (!((mq >> bi) & 1u)) continue;
        if (n_a38 >= R40_V50_A38_CAP) break;
        n_a38++;
        u32 idx_d = (w << 5u) | bi;
        if (a38_eval_one(sw, batch_off, idx_d) == k32) { hit_bi = idx_d; break; }
      }
      if (n_a38 >= R40_V50_A38_CAP || hit_bi < R40_B_FILL) break;
    }
    if (n_a38 >= R40_V50_A38_CAP || hit_bi < R40_B_FILL) break;
  }
  if (hit_bi >= R40_B_FILL) return 0u;
  state8_t iv = { {SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7} };
  blk16_t b0 = sw.b0;
  b0.w[15] = batch_off | ((hit_bi & 0x3FC0u) << 12u) | ((hit_bi & 0x3Fu) << 26u);
  state8_t cv1 = compress40_reg(iv, b0);
  u32 d_a39 = cv1.w[0] - SHA256_IV_0;
  if (g_p2s_a32_pair_hi >= P2_SUP_A32_PAIR_HI) return 0u;
  SUP_HL_INC(g_p2s_a32_pair_lo, g_p2s_a32_pair_hi);
  if (g_pay_a39[gidx] == d_a39 && g_p2s_g1 < P2_SUP_G1_CAP) {
    g_p2s_g1++;
    if (reconstruct_and_confirm_core(b0, cv1, gidx)) return 1u;
    /* Rare g1 false alarm overwrote g_scr.p1.fc (aliased w/ g_scr.p2): restore exact batch state! */
    r40_v10_gen_batch_draws(sw, batch_off);
    r40_v51_bfly_partition_k8();
  }
  return 0u;
}
#undef R40_T13_AND_W

/* Compile-time fixed-address delta-3 u32 bit-plane tape scan (w_leaf=1 + 1-hot prefix-OR sw_lv!). */
COLD_NOINLINE u32 run_sw_batch_p2(sw_hoist_t sw, u32 batch_off) {
  r40_v10_gen_batch_draws(sw, batch_off);
  r40_v51_bfly_partition_k8();
  u32 st1_cnt = 0u, st2_cnt = 0u;
  for (u32 p = 0u; p < R40_CORE_CHUNKS; p++) {
    u32 ci = (u32)g_bkt_ci_off[p];
    u32 m0[9], kb0[19];
    m0[0] = g_scr.p2.v_bp[p];
    for (u32 bp = 0u; bp < 19u; bp++) kb0[bp] = g_scr.p2.draw_k_bp[bp][p];
    for (u32 lv = 0u; lv < 8u; lv++) m0[lv + 1u] = m0[lv] & ~kb0[18u - lv];
    u32 cur_nz = (m0[8] != 0u);
    u32 h = 0u, active = 1u, wbase = p * R40_V51_TW_BKT;
    for (u32 tw = 0u; tw < R40_V51_TW_BKT; tw++) {
      u32 wi = wbase + tw;
      u32 dd0 = g_bkt_d[0][wi], dd1 = g_bkt_d[1][wi], dd2 = g_bkt_d[2][wi];
      u32 lb[16];
      for (u32 b = 0u; b < 16u; b++) lb[b] = g_bkt_lo_bp[b][wi];
      for (u32 bi = 0u; bi < 32u; bi++) {
        u32 d = (dd0 & 1u) | ((dd1 & 1u) << 1u) | ((dd2 & 1u) << 2u);
        dd0 >>= 1u; dd1 >>= 1u; dd2 >>= 1u;
        u32 lo16 = 0u;
        for (u32 b = 0u; b < 16u; b++) { lo16 |= (lb[b] & 1u) << b; lb[b] >>= 1u; }
        if (!active) continue;
        if (d != 0u) {
          u32 nh = h + d;
          if (nh >= 256u) { active = 0u; cur_nz = 0u; continue; }
          u32 diff = h ^ nh;
          u32 hi = diff | (diff >> 1u); hi |= hi >> 2u; hi |= hi >> 4u;
          u32 msb = hi & ~(hi >> 1u), gt = hi >> 1u;
          h = nh;
          for (u32 lv = 0u; lv < 8u; lv++) {
            u32 bit = 7u - lv;
            if ((msb >> bit) & 1u) m0[lv + 1u] = m0[lv] ^ m0[lv + 1u];
            else if ((gt >> bit) & 1u) {
              u32 bp = 18u - lv, dir = (nh >> bit) & 1u;
              m0[lv + 1u] = m0[lv] & (dir ? kb0[bp] : ~kb0[bp]);
            }
          }
          cur_nz = (m0[8] != 0u);
        }
        if (d == 7u) continue;
        u32 cur_ci = ci++;
        if (!cur_nz || st1_cnt >= R40_V50_ST1_CAP) continue;
        st1_cnt++;
        u32 s1_0 = m0[8];
        for (u32 b = 0u; b < 3u; b++) {
          u32 mm = ((lo16 >> (8u + b)) & 1u) ? 0u : 0xFFFFFFFFu;
          s1_0 &= (kb0[8u + b] ^ mm);
        }
        if (s1_0 == 0u || st2_cnt >= R40_V50_ST2_CAP) continue;
        st2_cnt++;
        u32 s2_0 = s1_0;
        for (u32 b = 0u; b < 8u; b++) {
          u32 mm = ((lo16 >> b) & 1u) ? 0u : 0xFFFFFFFFu;
          s2_0 &= (kb0[b] ^ mm);
        }
        if (s2_0 != 0u && g_p2s_a32_hit_hi < P2_SUP_A32_HIT_HI) {
          SUP_HL_INC(g_p2s_a32_hit_lo, g_p2s_a32_hit_hi);
          u32 k32 = ((lo16 & 0xF800u) << 16u) | (p << 19u) | (h << 11u) | (lo16 & 0x7FFu);
          if (check_hit_v50(sw, batch_off, cur_ci, k32)) return 1u;
        }
      }
    }
  }
  return 0u;
}

COLD_NOINLINE u32 run_subwindow_p2(u64 mi_hi, u64 mi_lo, u64 sw_idx) {
  /* 96-bit distinct counter domain (C27Z=0, W14_FIXED=1 -> b0.w[14]=0x80000000u, (w14&0x1FFu)==0x000u!=0x1EAu) */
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
  for (u32 bi = 0u; bi < 4u; bi++) {
    if (run_sw_batch_p2(swh, bi << 16u)) return 1u;
  }
  return 0u;
}

COLD_NOINLINE u32 phase2_online_p2(void) {
  const u64 lim_hi = R40_G_MACRO_HI, lim_lo = R40_G_MACRO_LO; u64 mi_hi = 0ULL, mi_lo = 0ULL;
  while (mi_hi < lim_hi || (mi_hi == lim_hi && mi_lo < lim_lo)) {
    if (mi_hi == 0ULL && mi_lo == 0ULL) {
      g_p2s_e12_lo=0ULL; g_p2s_e12_hi=0ULL; g_p2s_f12_lo=0ULL; g_p2s_f12_hi=0ULL;
      g_p2s_e11_lo=0ULL; g_p2s_e11_hi=0ULL; g_p2s_b10_lo=0ULL; g_p2s_b10_hi=0ULL;
      g_p2s_e10_lo=0ULL; g_p2s_e10_hi=0ULL; g_p2s_s3c_lo=0ULL; g_p2s_s3c_hi=0ULL;
      g_p2s_ch2_lo=0ULL; g_p2s_ch2_hi=0ULL; g_p2s_r5_lo=0ULL; g_p2s_r5_hi=0ULL;
      g_p2s_a32_hit_lo=0ULL; g_p2s_a32_hit_hi=0ULL;
      g_p2s_a32_pair_lo=0ULL; g_p2s_a32_pair_hi=0ULL; g_p2s_g1=0ULL;
    }
    for (u64 sw = 0ULL; sw < R40_K_MACRO; sw++) if (run_subwindow_p2(mi_hi, mi_lo, sw)) return 1u;
    u64 nlo = mi_lo + 1ULL; if (nlo < mi_lo) mi_hi++; mi_lo = nlo;
  }
  return 0u;
}

u32 r40_k86_v2_w1_attack(u32 coin0,u32 coin1,u32 coin2,u32 coin3,u32 coin4,u32 coin5,u32 coin6,u32 coin7) {
  g_coin0=coin0; g_coin1=coin1; g_coin2=coin2; g_coin3=coin3; g_coin4=coin4; g_coin5=coin5; g_coin6=coin6; g_coin7=coin7;
  g_r40_found=0u; g_ncores=0u;
  if (!preprocess_select_path_and_witness() || !bind_preproc_sel()) return 0u;
  phase1_collect_routeB_cores();
  if (g_ncores == 0u) return 0u;
  return phase2_online_p2();
}

```
## Appendix E: Complete Reproducible 2-Input DAG Lowering & Gate Count for `r40_v10_eval_8lane` (`247,819 g/sub3`)

This appendix exhibits the complete, self-contained, reproducible 2-input Boolean DAG lowering of `r40_v10_eval_8lane` billed in `DC-4` (`p2_bool_a3a_q6_32b`, `247,819 g/sub3`). Note that `## Appendix D: Preprocessing Summary & Exact Ledger Totals` appears at `proof.md:639`, so this section is numbered Appendix E (`proof.md:4090+`).

### Exact Lowering Semantics, `dep==0` Pre-Addition & Cross-Lane Sharing
- **Why scalar C lowers to a shared 8-lane DAG:** In `r40_v9.c`, `r40_v10_gen_or_eval` calls `r40_v10_eval_lane` 8 times per `(batch_off, bl, qlo)` triple across Gray-order `qhi = gi ^ (gi >> 1)` (`qhi in {0,1,3,2,6,7,5,4}`), passing the same `sub3` constants (`sh`) and lane-specific `(e17, a17, w26)` (whose generators `r40_v10_r16_*` and `r40_v10_sflip_w26` are billed separately in Table DC-4a). The 12 linear schedule words `lq` differ across lanes exclusively by compile-time constant XOR masks (`r40_v10_flip_q3/q4/q5`), which are free `NOT` polarity flips in the Boolean DAG. Because XOR commutes and `a17, e17, w26` are independent 32-bit lane inputs, emitting lanes `li = 0..7` produces the exact same Boolean function as Gray order.
- **Pure modular-add lowering & `dep==0` pre-addition:** `r40_v9.c` removes `r40_v10_csa3` completely and writes `R40_V10_RND` (`r=20..36`) and `r=38` as pure modular 32-bit additions with `sub3`-shared (`dep==0`) sub-sums parenthesized explicitly (matching `w_expr + kval`, `c_r19_h + qhi + w19`, `c_r22_h + qhi`, `c28_h + w21`, `c29_h + qhi`, `c30_h + w23 + s0w15`, `w24 + (w15_0|qhi)`, `w25 + s0w17`, `w27 + s0w19`, `w29 + s0w21`, `c37_h + w21 + s0w15`, and `c38_h + s0w23`). Every 2-input `AND`, `OR`, and `XOR` gate costs `1 g`; `NOT`, constants `0/1`, fixed bit-shifts/rotations, masks, and fanout cost `0 g`. In multi-operand modular sums, `DAG.wallace_add` performs exact 0-gate column folds (`1+1->2`, `x+(~x)->1`, `x+x->2x`), pre-adds pure `dep==0` operands before combining with lane-specific operands (`a17, e17, w26`), and orders column reductions `(dep!=0, abs(gid))` so shared `sub3` triples deduplicate across all 8 lanes in `DAG.memo`. The remaining 16 round constants `KS[20, 21, 23..36]` are verified directly against FIPS 180-4 integer cube roots of primes `p_20..p_36`, and `--c-source` verifies all `16` `SHA256_K40_*` defines, `7` `R40_V10_M3_*` masks, `36` `r40_v10_flip_q{3,4,5}` XOR constants, and the absence of `r40_v10_csa3` against `r40_v9.c` byte-for-byte. At `r=38` (`full32=0`), `qhi` occupies only bits `29..31` and is dropped; the sum truncates to `W=27` bits (`0..26`, matching `k27 = a38[26:0]`).
- **Hash-consed DAG (`1,751` primary inputs, `216 = 8 x 27` outputs, `0` dead gates):** `DAG.check_invariants(outs)` verifies strict topological ordering, unique sequential gate IDs, normalized XOR polarity, no self/constant gate inputs, canonical uniqueness (`len(gates) == len(memo)`), and full reachability from the `216` output bits across all `247,819` gates.
- **Per-lane counts (`li = 0..7`):** `[31402, 31021, 30974, 30905, 30920, 30869, 30874, 30854]` (sum `247,819`).
- **Sensitivities & conservative checks:**
  - `8l_plain_wall_W27` (no `dep==0` pre-add or dep sorting): `A=85,196`, `O=37,526`, `X=127,624`, total **`250,346 g/sub3`** (`+2,527 g/sub3` -> `time_log2 = 102.860892492244`).
  - `1l_sel_wall_W27` (single unshared lane with symbolic 3-bit `qhi_0` variable, `1,082` inputs, `27` outputs): `A=10,718`, `O=4,696`, `X=16,040`, total **`31,454 g/lane`** (`x8 = 251,632 g/sub3`, **`+3,813 g/sub3`** -> `time_log2 = 102.865953683952`).

### Per-Stage Gate-Count Breakdown (`8l_sel_wall_W27`)
|Stage|AND|OR|XOR|Total|
|---|---:|---:|---:|---:|
|`prologue_a16_e16_x`|2|2|22|26|
|`r17`|3108|1252|4462|8822|
|`r18`|2936|1200|4552|8688|
|`r19`|3118|1264|4731|9113|
|`r20`|3032|1336|4800|9168|
|`r21`|3536|1536|5280|10352|
|`r22`|3425|1441|5060|9926|
|`r23`|3457|1529|5179|10165|
|`r24`|3488|1503|5192|10183|
|`r25`|3536|1544|5288|10368|
|`r26`|3552|1520|5280|10352|
|`w27_sched`|242|172|222|636|
|`r27`|3476|1590|5259|10325|
|`w28_sched`|760|404|1188|2352|
|`r28`|3512|1552|5272|10336|
|`w29_sched`|484|242|908|1634|
|`r29`|3520|1560|5288|10368|
|`w30_sched`|740|368|1155|2263|
|`r30`|3528|1536|5272|10336|
|`w31_sched`|748|464|1204|2416|
|`r31`|3544|1536|5288|10368|
|`w32_sched`|808|480|1208|2496|
|`r32`|3528|1552|5288|10368|
|`w33_sched`|968|480|1432|2880|
|`r33`|3536|1536|5280|10352|
|`w34_sched`|917|463|1364|2744|
|`r34`|3504|1576|5288|10368|
|`w35_sched`|968|480|1432|2880|
|`r35`|3528|1536|5272|10336|
|`w36_sched`|968|480|1432|2880|
|`r36`|3536|1544|5288|10368|
|`r37`|4768|2124|6805|13697|
|`r38_wall_W27`|3456|1552|5245|10253|
|**Total**|84229|37354|126236|247819|

### Verbatim Reproducible Python 3 DAG Builder & Verifier (`verify_dc4_w27_dag.py`)
Run directly after extracting the fenced block below with `python3 -I -B -O` (optionally `--c-source proof.md --print-table` to also cross-check `KS`, `M3_*`, `FLIPS`, and zero `csa3` against the embedded C source and regenerate the stage table above):
```python
#!/usr/bin/env python3
"""Reproducible 2-input DAG builder & verifier for r40_v10_eval_8lane (247,819 g/sub3).
Pure Python 3 stdlib; safe under `python3 -I -B -O` (no bare assert statements).
Usage: python3 -I -B -O verify_dc4_w27_dag.py [--c-source PATH] [--print-table]
"""
import random, re, sys

M32, M27 = 0xFFFFFFFF, 0x07FFFFFF
M3_W17, M3_W19, M3_W21 = 0x00387C00, 0x3B800E00, 0x07CEFFF3
M3_W23, M3_S1W25, M3_S0W15, M3_S0W23 = 0xFE0E5000, 0xFFBBBFE0, 0x1DC03800, 0x9FFDFF23
M3_MAP = {'M3_W17': M3_W17, 'M3_W19': M3_W19, 'M3_W21': M3_W21, 'M3_W23': M3_W23,
          'M3_S1W25': M3_S1W25, 'M3_S0W15': M3_S0W15, 'M3_S0W23': M3_S0W23}
KS = {20: 0x2DE92C6F, 21: 0x4A7484AA, 23: 0x76F988DA, 24: 0x983E5152,
      25: 0xA831C66D, 26: 0xB00327C8, 27: 0xBF597FC7, 28: 0xC6E00BF3,
      29: 0xD5A79147, 30: 0x06CA6351, 31: 0x14292967, 32: 0x27B70A85,
      33: 0x2E1B2138, 34: 0x4D2C6DFC, 35: 0x53380D13, 36: 0x650A7354}
FLIPS = {
    'w17':   (0x00081400, 0x00102800, 0x00205000),
    'w19':   (0x08800200, 0x11000400, 0x22000800),
    'w21':   (0x01422550, 0x02844AA1, 0x05089542),
    'w23':   (0x56025000, 0xAC040000, 0x58080000),
    'w25':   (0x6215A155, 0x802B4282, 0x00162505),
    's1w24': (0x11000400, 0x22000800, 0x44001000),
    's1w25': (0x64989820, 0xC9311AC0, 0xD6222580),
    's0w15': (0x04400800, 0x08801000, 0x11002000),
    's0w17': (0x050112AA, 0x0A022554, 0x14044AA8),
    's0w19': (0x01810264, 0x030204C8, 0x06040990),
    's0w21': (0x297EC0B0, 0x50FDC160, 0xA1FB82C0),
    's0w23': (0x9E6C5B20, 0x14D8A301, 0x0BB10602),
}
PRIMES_37 = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67,
    71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157,
)

SEL_CFG = {
    'r21_t1': (False, False), 'r25_t1': (False, False), 'r29_t1': (False, False),
    'r31_t1': (False, False), 'w32': (False, True), 'w33': (False, False),
    'w36': (False, False), 'r38': (False, True),
}

def check(cond, msg):
    if not cond:
        raise AssertionError(msg)

def verify_fips_k():
    for r, want in KS.items():
        x = PRIMES_37[r] << 96
        lo, hi = 0, x
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if mid * mid * mid <= x: lo = mid
            else: hi = mid - 1
        got = lo & M32
        check(got == want, f'FIPS K[{r}] mismatch: got={got:#010x} want={want:#010x}')

def verify_c_source(path):
    with open(path, 'r', encoding='ascii') as fh:
        src = fh.read()
    # Extract C fence if reading proof.md
    f3 = chr(96) * 3
    m_c = re.search(f3 + r'c\s*\n(.*?)' + f3, src, re.S)
    csrc = m_c.group(1) if m_c else src
    for r, want in KS.items():
        m = re.search(rf'#define\s+SHA256_K40_{r}\s+0x([0-9a-fA-F]+)u\b', csrc)
        check(m is not None and int(m.group(1), 16) == want, f'C K[{r}] mismatch in {path}')
    for name, want in M3_MAP.items():
        m = re.search(rf'#define\s+R40_V10_{name}\s+0x([0-9a-fA-F]+)u\b', csrc)
        check(m is not None and int(m.group(1), 16) == want, f'C {name} mismatch in {path}')
    flips_c = {}
    for qi, fn in ((0, 'r40_v10_flip_q3'), (1, 'r40_v10_flip_q4'), (2, 'r40_v10_flip_q5')):
        m = re.search(rf'void\s+{fn}\s*\([^)]*\)\s*\{{(.*?)\}}', csrc, re.S)
        check(m is not None, f'Missing {fn} in {path}')
        pairs = re.findall(r'o->(\w+)\s*\^=\s*0x([0-9a-fA-F]+)u\s*;', m.group(1))
        check(len(pairs) == 12, f'{fn} expected 12 XORs, got {len(pairs)}')
        for field, hx in pairs:
            flips_c.setdefault(field, [0, 0, 0])[qi] = int(hx, 16)
    check({k: tuple(v) for k, v in flips_c.items()} == FLIPS, f'C FLIPS mismatch in {path}')
    check('r40_v10_csa3' not in csrc, f'Unexpected r40_v10_csa3 call/def in {path}')
    check(re.search(r'#define\s+R40_V10_RND\(w_expr,\s*kval\)[^\n]*\\\n[^\n]*\(\(w_expr\)\s*\+\s*\(kval\)\)', csrc) is not None,
          f'Missing pure modular-add R40_V10_RND in {path}')
    check('(_a38 & 0x07FFFFFFu)' in csrc and '(_a38 + q_hi_shifted)' in csrc, f'Missing W=27 r38 modular add in {path}')
    check('#define R40_V3_M 65088u' in csrc and '#define R40_WIN_HI_WORDS 54918u' in csrc and '#define R40_MAX_CORES 65088u' in csrc, 'M/WHI mismatch')
    print(f'C-SOURCE VERIFIED: {len(KS)} KS, {len(M3_MAP)} M3_*, 36 FLIPS, 0 csa3 match {path} byte-for-byte')

class DAG:
    """Hash-consed 2-input DAG: AND/OR/XOR=1 g; NOT/const/shift/fanout=0 g."""
    def __init__(self):
        self.nid, self.memo, self.gates, self.var_names = 1, {}, [], {}
        self.dep = {0: 0, 1: 0}
    def var(self, name):
        self.nid += 1; self.var_names[self.nid] = name
        self.dep[self.nid] = (1 << int(name.split('_')[1].split('[')[0])) if name.startswith(('a17_', 'e17_', 'w26_')) else 0
        return self.nid
    def var32(self, name, mask=M32):
        return [self.var(f'{name}[{i}]') if ((mask >> i) & 1) else 0 for i in range(32)]
    def neg(self, a):
        return 1 if a == 0 else (0 if a == 1 else -a)
    def b_and(self, a, b):
        if a == 0 or b == 0: return 0
        if a == 1: return b
        if b == 1: return a
        if a == b: return a
        if a == -b: return 0
        k = ('A', min(a, b), max(a, b))
        if k in self.memo: return self.memo[k]
        self.nid += 1; self.memo[k] = self.nid; self.gates.append((self.nid, 'A', a, b))
        self.dep[self.nid] = self.dep[abs(a)] | self.dep[abs(b)]
        return self.nid
    def b_or(self, a, b):
        if a == 1 or b == 1: return 1
        if a == 0: return b
        if b == 0: return a
        if a == b: return a
        if a == -b: return 1
        k = ('O', min(a, b), max(a, b))
        if k in self.memo: return self.memo[k]
        self.nid += 1; self.memo[k] = self.nid; self.gates.append((self.nid, 'O', a, b))
        self.dep[self.nid] = self.dep[abs(a)] | self.dep[abs(b)]
        return self.nid
    def b_xor(self, a, b):
        if a == 0: return b
        if b == 0: return a
        if a == 1: return self.neg(b)
        if b == 1: return self.neg(a)
        if a == b: return 0
        if a == -b: return 1
        f = 0
        if a < 0: a, f = -a, f ^ 1
        if b < 0: b, f = -b, f ^ 1
        k = ('X', min(a, b), max(a, b))
        if k in self.memo: r = self.memo[k]
        else:
            self.nid += 1; self.memo[k] = self.nid; self.gates.append((self.nid, 'X', a, b))
            self.dep[self.nid] = self.dep[abs(a)] | self.dep[abs(b)]
            r = self.nid
        return -r if f else r
    def ha(self, a, b, nc=True):
        return self.b_xor(a, b), (self.b_and(a, b) if nc else 0)
    def fa(self, a, b, c, nc=True):
        if c == 0: return self.ha(a, b, nc)
        if c == 1: return self.neg(self.b_xor(a, b)), (self.b_or(a, b) if nc else 0)
        if a == 0: return self.ha(b, c, nc)
        if a == 1: return self.neg(self.b_xor(b, c)), (self.b_or(b, c) if nc else 0)
        if b == 0: return self.ha(a, c, nc)
        if b == 1: return self.neg(self.b_xor(a, c)), (self.b_or(a, c) if nc else 0)
        ab = self.b_xor(a, b)
        return self.b_xor(ab, c), (self.b_or(self.b_and(a, b), self.b_and(c, ab)) if nc else 0)
    def rotr(self, x, n): return x[n:] + x[:n]
    def shr(self, x, n): return x[n:] + [0] * n
    def shl(self, x, n): return [0] * n + x[:32 - n]
    def xor32(self, a, b, W=32): return [self.b_xor(a[i], b[i]) for i in range(W)]
    def xor32c(self, a, c): return [self.neg(a[i]) if ((c >> i) & 1) else a[i] for i in range(32)]
    def or32(self, a, b, W=32): return [self.b_or(a[i], b[i]) for i in range(W)]
    def S0(self, x, W=32): return self.xor32(self.xor32(self.rotr(x, 2), self.rotr(x, 13), W), self.rotr(x, 22), W)
    def S1(self, x, W=32): return self.xor32(self.xor32(self.rotr(x, 6), self.rotr(x, 11), W), self.rotr(x, 25), W)
    def s1(self, x, W=32): return self.xor32(self.xor32(self.rotr(x, 17), self.rotr(x, 19), W), self.shr(x, 10), W)
    def ch(self, e, f, g, W=32): return [self.b_xor(g[i], self.b_and(e[i], self.b_xor(f[i], g[i]))) for i in range(W)]
    def add2(self, x, y, W=32):
        c, o = 0, [0] * W
        for i in range(W): o[i], c = self.fa(x[i], y[i], c, nc=(i < W - 1))
        return o
    def _fold_col(self, col, i, W, cols):
        changed, cnt = False, {}
        for b in col: cnt[b] = cnt.get(b, 0) + 1
        for b in list(cnt.keys()):
            if cnt[b] == 0: continue
            if b == 1:
                p = cnt[1] // 2
                if p and i + 1 < W: cols[i + 1].extend([1] * p)
                cnt[1] %= 2
                if p: changed = True
            elif -b in cnt and cnt[-b] > 0:
                m = min(cnt[b], cnt[-b]); cnt[b] -= m; cnt[-b] -= m
                cnt[1] = cnt.get(1, 0) + m; changed = True
            if cnt[b] >= 2:
                p = cnt[b] // 2
                if i + 1 < W: cols[i + 1].extend([b] * p)
                cnt[b] %= 2; changed = True
        if cnt.get(1, 0) >= 2:
            p = cnt[1] // 2
            if i + 1 < W: cols[i + 1].extend([1] * p)
            cnt[1] %= 2; changed = True
        return [b for b, c in cnt.items() for _ in range(c)], changed
    def _wall_core(self, ops, W, preadd_d0, dep_sort):
        if preadd_d0:
            d0 = [op for op in ops if all(self.dep[abs(b)] == 0 for b in op[:W])]
            dl = [op for op in ops if not all(self.dep[abs(b)] == 0 for b in op[:W])]
            if len(d0) >= 2:
                ops = [self._wall_core(d0, W, False, dep_sort)] + dl
        cols = [[op[i] for op in ops if op[i] != 0] for i in range(W)]
        while True:
            changed = False
            for i in range(W):
                col, ch = self._fold_col(cols[i], i, W, cols)
                changed = changed or ch
                ones = [b for b in col if b == 1]; rest = [b for b in col if b != 1]
                if dep_sort: rest.sort(key=lambda b: (self.dep[abs(b)] != 0, abs(b)))
                cols[i] = ones + rest
                while len(cols[i]) >= 3:
                    a, b, c = cols[i].pop(0), cols[i].pop(0), cols[i].pop(0)
                    s, co = self.fa(a, b, c, nc=(i < W - 1))
                    if s != 0: cols[i].append(s)
                    if co != 0 and i + 1 < W: cols[i + 1].append(co)
                    changed = True
            if not changed: break
        out, c = [0] * W, 0
        for i in range(W):
            bits = cols[i] + ([c] if c != 0 else [])
            if dep_sort: bits.sort(key=lambda b: (b != 1, self.dep[abs(b)] != 0, abs(b)))
            if len(bits) == 2 and bits[0] == bits[1]: out[i], c = 0, (bits[0] if i < W - 1 else 0)
            elif len(bits) == 2 and bits[0] == -bits[1]: out[i], c = 1, 0
            elif not bits: out[i], c = 0, 0
            elif len(bits) == 1: out[i], c = bits[0], 0
            elif len(bits) == 2: out[i], c = self.ha(bits[0], bits[1], nc=(i < W - 1))
            else: out[i], c = self.fa(bits[0], bits[1], bits[2], nc=(i < W - 1))
        return out
    def wallace_add(self, ops, W=32, preadd_d0=True, dep_sort=True):
        return self._wall_core(ops, W, preadd_d0, dep_sort)
    def check_invariants(self, outs=None):
        seen_ids, seen_keys = set(self.var_names.keys()), set()
        gmap = {}
        for gid, op, a, b in self.gates:
            check(op in ('A', 'O', 'X'), f'Invalid op {op!r} at gid={gid}')
            check(gid not in seen_ids, f'Duplicate gid={gid}')
            check(1 < abs(a) < gid and 1 < abs(b) < gid, f'Non-topo/const input at gid={gid}')
            check(abs(a) != abs(b), f'Self input at gid={gid}')
            if op == 'X': check(a > 1 and b > 1, f'Unnormalized XOR polarity at gid={gid}')
            k = (op, min(a, b), max(a, b))
            check(k not in seen_keys, f'Duplicate canonical gate {k}')
            seen_keys.add(k); seen_ids.add(gid); gmap[gid] = (a, b)
        check(len(self.gates) == len(self.memo), 'gates/memo length mismatch')
        if outs is not None:
            reach, stk = set(), [abs(x) for o in outs for x in o if abs(x) > 1]
            while stk:
                g = stk.pop()
                if g in reach or g not in gmap: continue
                reach.add(g); a, b = gmap[g]
                if abs(a) > 1: stk.append(abs(a))
                if abs(b) > 1: stk.append(abs(b))
            check(len(reach) == len(self.gates), f'Dead gates present: {len(self.gates) - len(reach)}')
    def eval_netlist(self, env):
        mask = env.get('_mask', 1)
        vals = {0: 0, 1: mask}
        for vid, v in env.items():
            if vid != '_mask': vals[vid] = v
        for gid, op, a, b in self.gates:
            va = (~vals[-a]) & mask if a < 0 else vals[a]
            vb = (~vals[-b]) & mask if b < 0 else vals[b]
            vals[gid] = (va & vb) if op == 'A' else ((va | vb) if op == 'O' else (va ^ vb))
        return vals

def const32(v): return [1 if ((v >> i) & 1) else 0 for i in range(32)]
def mask32(x, m): return [x[i] if ((m >> i) & 1) else 0 for i in range(32)]
def counts(gs):
    return (sum(1 for _, o, _, _ in gs if o == 'A'),
            sum(1 for _, o, _, _ in gs if o == 'O'),
            sum(1 for _, o, _, _ in gs if o == 'X'))

def build_eval(lanes=8, W38=27, preadd_d0=True, dep_sort=True, round_cfg=None):
    d = DAG(); stage_order, stages = [], {}
    def mark(name, prev):
        if name not in stages: stage_order.append(name); stages[name] = [0, 0, 0]
        a, o, x = counts(d.gates[prev:])
        stages[name][0] += a; stages[name][1] += o; stages[name][2] += x
        return len(d.gates)
    def addn(tag, ops, W=32):
        p, s = round_cfg.get(tag, (preadd_d0, dep_sort)) if round_cfg else (preadd_d0, dep_sort)
        return d.wallace_add(ops, W, preadd_d0=p, dep_sort=s)
    a16_0 = d.var32('a16_0'); e16_0 = d.var32('e16_0'); a15 = d.var32('a15')
    b15 = d.var32('b15'); e15 = d.var32('e15'); f15 = d.var32('f15')
    base_l = {k: d.var32(f'l_{k}') for k in FLIPS}
    w15_0 = d.var32('w15_0', 0x1FFFFFFF)
    c_r17_h = d.var32('cr17'); c_r18_h = d.var32('cr18'); c_r19_h = d.var32('cr19')
    c_r22_h = d.var32('cr22'); c27 = d.var32('c27'); c28_h = d.var32('c28')
    c29_h = d.var32('c29'); c30_h = d.var32('c30'); c37_h = d.var32('c37'); c38_h = d.var32('c38')
    xab_lo = d.var32('xab_lo', 0x1FFFFFFF); xef_lo = d.var32('xef_lo', 0x1FFFFFFF)
    lane_in, qhi_vars, outs, per_lane = [], [], [], []
    for li in range(lanes):
        lstart = p = len(d.gates)
        a17 = d.var32(f'a17_{li}'); e17 = d.var32(f'e17_{li}'); w26 = d.var32(f'w26_{li}')
        lane_in.append((a17, e17, w26))
        qhi = const32(li << 29) if lanes == 8 else d.var32(f'qhi_{li}', 0xE0000000)
        qhi_vars.append(qhi)
        lq = {k: d.xor32c(base_l[k], ((f3 if (li & 1) else 0) ^ (f4 if (li & 2) else 0) ^ (f5 if (li & 4) else 0)) if lanes == 8 else 0)
              for k, (f3, f4, f5) in FLIPS.items()}
        a16 = d.add2(a16_0, qhi); e16 = d.add2(e16_0, qhi)
        xab = xab_lo[:29] + [d.b_xor(a16[i], a15[i]) for i in range(29, 32)]
        xef = xef_lo[:29] + [d.b_xor(e16[i], e15[i]) for i in range(29, 32)]
        p = mark('prologue_a16_e16_x', p)
        a, b, c, dd = a17, a16, a15, b15; e, f, g, h = e17, e16, e15, f15
        w17, w19, w21, w23, w25 = lq['w17'], lq['w19'], lq['w21'], lq['w23'], lq['w25']
        w24 = d.shl(w17, 1)
        def rnd_w(tag, ops):
            nonlocal a, b, c, dd, e, f, g, h, xab
            t1 = addn(tag + '_t1', ops)
            xn = d.xor32(a, b); mj = [d.b_xor(d.b_and(xn[i], xab[i]), b[i]) for i in range(32)]
            na = addn(tag + '_na', [t1, d.S0(a), mj]); ne = d.add2(dd, t1)
            xab = xn; h, g, f, e, dd, c, b, a = g, f, e, ne, c, b, a, na
        def rnd_k(tag, w_expr, kval):
            rnd_w(tag, [h, w_expr, const32(kval), d.S1(e), d.ch(e, f, g)])
        rnd_w('r17', [c_r17_h, mask32(w17, M3_W17), d.S1(e), [d.b_xor(g[i], d.b_and(e[i], xef[i])) for i in range(32)]]); p = mark('r17', p)
        rnd_w('r18', [c_r18_h, d.S1(e), d.ch(e, f, g)]); p = mark('r18', p)
        rnd_w('r19', [c_r19_h, qhi, mask32(w19, M3_W19), d.S1(e), d.ch(e, f, g)]); p = mark('r19', p)
        rnd_k('r20', [0] * 32, KS[20]); p = mark('r20', p)
        rnd_k('r21', w21, KS[21]); p = mark('r21', p)
        rnd_w('r22', [h, c_r22_h, qhi, d.S1(e), d.ch(e, f, g)]); p = mark('r22', p)
        rnd_k('r23', w23, KS[23]); p = mark('r23', p)
        rnd_k('r24', w24, KS[24]); p = mark('r24', p)
        rnd_k('r25', w25, KS[25]); p = mark('r25', p)
        rnd_k('r26', w26, KS[26]); p = mark('r26', p)
        w27 = d.add2(mask32(lq['s1w25'], M3_S1W25), c27); p = mark('w27_sched', p); rnd_k('r27', w27, KS[27]); p = mark('r27', p)
        w28 = addn('w28', [d.s1(w26), c28_h, mask32(w21, M3_W21)]); p = mark('w28_sched', p); rnd_k('r28', w28, KS[28]); p = mark('r28', p)
        w29 = addn('w29', [d.s1(w27), c29_h, qhi]); p = mark('w29_sched', p); rnd_k('r29', w29, KS[29]); p = mark('r29', p)
        w30 = addn('w30', [d.s1(w28), c30_h, mask32(w23, M3_W23), mask32(lq['s0w15'], M3_S0W15)]); p = mark('w30_sched', p); rnd_k('r30', w30, KS[30]); p = mark('r30', p)
        w31 = addn('w31', [d.s1(w29), w24, d.or32(w15_0, qhi)]); p = mark('w31_sched', p); rnd_k('r31', w31, KS[31]); p = mark('r31', p)
        w32 = addn('w32', [d.s1(w30), w25, lq['s0w17']]); p = mark('w32_sched', p); rnd_k('r32', w32, KS[32]); p = mark('r32', p)
        w33 = addn('w33', [d.s1(w31), w26, w17]); p = mark('w33_sched', p); rnd_k('r33', w33, KS[33]); p = mark('r33', p)
        w34 = addn('w34', [d.s1(w32), w27, lq['s0w19']]); p = mark('w34_sched', p); rnd_k('r34', w34, KS[34]); p = mark('r34', p)
        w35 = addn('w35', [d.s1(w33), w28, w19]); p = mark('w35_sched', p); rnd_k('r35', w35, KS[35]); p = mark('r35', p)
        w36 = addn('w36', [d.s1(w34), w29, lq['s0w21']]); p = mark('w36_sched', p); rnd_k('r36', w36, KS[36]); p = mark('r36', p)
        rnd_w('r37', [h, d.S1(e), d.ch(e, f, g), d.s1(w35), w30, mask32(w21, M3_W21), mask32(lq['s0w15'], M3_S0W15), c37_h]); p = mark('r37', p)
        ops38 = [h[:W38], c38_h[:W38], d.s1(w36, W38)[:W38], w31[:W38],
                 mask32(lq['s0w23'], M3_S0W23)[:W38], d.S1(e, W38)[:W38],
                 d.ch(e, f, g, W38)[:W38], d.S0(a, W38)[:W38],
                 [d.b_xor(d.b_and(d.b_xor(a[i], b[i]), xab[i]), b[i]) for i in range(W38)]]
        out = addn('r38', ops38, W38)
        mark('r38_wall_W27', p); outs.append(out); per_lane.append(len(d.gates) - lstart)
    inputs = dict(a16_0=a16_0, e16_0=e16_0, a15=a15, b15=b15, e15=e15, f15=f15, base_l=base_l, w15_0=w15_0,
                  cr17=c_r17_h, cr18=c_r18_h, cr19=c_r19_h, cr22=c_r22_h, c27=c27, c28=c28_h, c29=c29_h,
                  c30=c30_h, c37=c37_h, c38=c38_h, xab_lo=xab_lo, xef_lo=xef_lo, lane_in=lane_in, qhi_vars=qhi_vars)
    return d, inputs, outs, [(k, tuple(stages[k])) for k in stage_order], per_lane

def rr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def S0(x): return rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)
def S1(x): return rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)
def s1(x): return rr(x, 17) ^ rr(x, 19) ^ (x >> 10)
def ch(e, f, g): return g ^ (e & (f ^ g))

def ref_eval(iv, li, apply_flips=True, qhi_override=None):
    qhi = ((li << 29) & M32) if qhi_override is None else (qhi_override & M32)
    a16 = (iv['a16_0'] + qhi) & M32; e16 = (iv['e16_0'] + qhi) & M32
    a15, b15, e15, f15 = iv['a15'], iv['b15'], iv['e15'], iv['f15']
    xab = iv['xab_lo'] | ((a16 ^ a15) & 0xE0000000)
    xef = iv['xef_lo'] | ((e16 ^ e15) & 0xE0000000)
    a17, e17, w26 = iv['lane_in'][li]
    a, b, c, dd = a17, a16, a15, b15; e, f, g, h = e17, e16, e15, f15
    lq = ({k: iv['base_l'][k] ^ (f3 if (li & 1) else 0) ^ (f4 if (li & 2) else 0) ^ (f5 if (li & 4) else 0)
           for k, (f3, f4, f5) in FLIPS.items()} if apply_flips else dict(iv['base_l']))
    w17, w19, w21, w23, w25 = lq['w17'], lq['w19'], lq['w21'], lq['w23'], lq['w25']
    w24 = (w17 << 1) & M32
    def step(t1):
        nonlocal a, b, c, dd, e, f, g, h, xab
        t1 &= M32; xn = a ^ b; mj = (xn & xab) ^ b
        na = (t1 + S0(a) + mj) & M32; ne = (dd + t1) & M32
        xab = xn; h, g, f, e, dd, c, b, a = g, f, e, ne, c, b, a, na
    step(iv['cr17'] + (w17 & M3_W17) + S1(e) + (g ^ (e & xef)))
    step(iv['cr18'] + S1(e) + ch(e, f, g))
    step(iv['cr19'] + qhi + (w19 & M3_W19) + S1(e) + ch(e, f, g))
    step(h + KS[20] + S1(e) + ch(e, f, g))
    step(h + w21 + KS[21] + S1(e) + ch(e, f, g))
    step(h + iv['cr22'] + qhi + S1(e) + ch(e, f, g))
    step(h + w23 + KS[23] + S1(e) + ch(e, f, g))
    step(h + w24 + KS[24] + S1(e) + ch(e, f, g))
    step(h + w25 + KS[25] + S1(e) + ch(e, f, g))
    step(h + w26 + KS[26] + S1(e) + ch(e, f, g))
    w27 = ((lq['s1w25'] & M3_S1W25) + iv['c27']) & M32; step(h + w27 + KS[27] + S1(e) + ch(e, f, g))
    w28 = (s1(w26) + iv['c28'] + (w21 & M3_W21)) & M32; step(h + w28 + KS[28] + S1(e) + ch(e, f, g))
    w29 = (s1(w27) + iv['c29'] + qhi) & M32; step(h + w29 + KS[29] + S1(e) + ch(e, f, g))
    w30 = (s1(w28) + iv['c30'] + (w23 & M3_W23) + (lq['s0w15'] & M3_S0W15)) & M32; step(h + w30 + KS[30] + S1(e) + ch(e, f, g))
    w31 = (s1(w29) + w24 + (iv['w15_0'] | qhi)) & M32; step(h + w31 + KS[31] + S1(e) + ch(e, f, g))
    w32 = (s1(w30) + w25 + lq['s0w17']) & M32; step(h + w32 + KS[32] + S1(e) + ch(e, f, g))
    w33 = (s1(w31) + w26 + w17) & M32; step(h + w33 + KS[33] + S1(e) + ch(e, f, g))
    w34 = (s1(w32) + w27 + lq['s0w19']) & M32; step(h + w34 + KS[34] + S1(e) + ch(e, f, g))
    w35 = (s1(w33) + w28 + w19) & M32; step(h + w35 + KS[35] + S1(e) + ch(e, f, g))
    w36 = (s1(w34) + w29 + lq['s0w21']) & M32; step(h + w36 + KS[36] + S1(e) + ch(e, f, g))
    step(h + S1(e) + ch(e, f, g) + s1(w35) + w30 + (w21 & M3_W21) + (lq['s0w15'] & M3_S0W15) + iv['c37'])
    return (h + iv['c38'] + qhi + s1(w36) + w31 + (lq['s0w23'] & M3_S0W23) + S1(e) + ch(e, f, g) + S0(a) + (((a ^ b) & xab) ^ b)) & M27

def verify_netlist(name, d, inp, outs, lanes, nv=256):
    rng = random.Random(20270102)
    skeys = ('a16_0', 'e16_0', 'a15', 'b15', 'e15', 'f15', 'w15_0', 'cr17', 'cr18', 'cr19',
             'cr22', 'c27', 'c28', 'c29', 'c30', 'c37', 'c38', 'xab_lo', 'xef_lo')
    vecs = []
    for _ in range(nv):
        iv = {k: rng.getrandbits(32) for k in skeys}
        iv['w15_0'] &= 0x1FFFFFFF; iv['xab_lo'] &= 0x1FFFFFFF; iv['xef_lo'] &= 0x1FFFFFFF
        iv['base_l'] = {k: rng.getrandbits(32) for k in FLIPS}
        iv['lane_in'] = [(rng.getrandbits(32), rng.getrandbits(32), rng.getrandbits(32)) for _ in range(8)]
        vecs.append(iv)
    env = {'_mask': (1 << nv) - 1}
    def pack32(bits, vals32):
        for i, bid in enumerate(bits):
            if bid > 1: env[bid] = sum(((v >> i) & 1) << j for j, v in enumerate(vals32))
    for k in skeys: pack32(inp[k], [v[k] for v in vecs])
    for k in FLIPS: pack32(inp['base_l'][k], [v['base_l'][k] for v in vecs])
    for li in range(lanes):
        for t in range(3): pack32(inp['lane_in'][li][t], [v['lane_in'][li][t] for v in vecs])
    if lanes == 1: pack32(inp['qhi_vars'][0], [((j & 7) << 29) for j in range(nv)])
    vals = d.eval_netlist(env)
    for li in range(lanes):
        for j, v in enumerate(vecs):
            got = 0
            for i in range(27):
                oid = outs[li][i]
                got |= ((((~vals[-oid]) if oid < 0 else vals[oid]) >> j) & 1) << i
            exp = ref_eval(v, li, apply_flips=(lanes == 8), qhi_override=(((j & 7) << 29) if lanes == 1 else None))
            check(got == exp, f'FAIL {name} lane={li} vec={j}: got={got:#x} exp={exp:#x}')
    print(f'  -> NETLIST BIT-EXACT VERIFIED: {nv}x{lanes} = {nv * lanes} lane evals, 0 mismatches')

def main(argv):
    c_src, show_table, i = None, False, 0
    while i < len(argv):
        if argv[i] == '--c-source':
            check(i + 1 < len(argv), '--c-source requires a path'); c_src = argv[i + 1]; i += 2
        elif argv[i] == '--print-table':
            show_table = True; i += 1
        else:
            raise SystemExit(f'Unknown arg: {argv[i]}')
    verify_fips_k()
    print(f'FIPS 180-4 K[20..36] VERIFIED: {len(KS)} constants match prime cube roots')
    if c_src is not None: verify_c_source(c_src)
    configs = (
        ('8l_sel_wall_W27',   dict(lanes=8, W38=27, preadd_d0=True,  dep_sort=True,  round_cfg=SEL_CFG), (84229, 37354, 126236)),
        ('8l_opt_wall_W27',   dict(lanes=8, W38=27, preadd_d0=True,  dep_sort=True,  round_cfg=None),    (84363, 37340, 126308)),
        ('8l_plain_wall_W27', dict(lanes=8, W38=27, preadd_d0=False, dep_sort=False, round_cfg=None),    (85196, 37526, 127624)),
        ('1l_sel_wall_W27',   dict(lanes=1, W38=27, preadd_d0=True,  dep_sort=True,  round_cfg=SEL_CFG), (10718, 4696, 16040)),
    )
    totals = {}
    for name, kw, want in configs:
        d, inp, outs, stages, per_lane = build_eval(**kw)
        d.check_invariants(outs)
        got = counts(d.gates); tot = sum(got)
        check(got == want and len(d.gates) == tot, f'{name} mismatch: got={got} want={want}')
        sa, so, sx = (sum(v[t] for _, v in stages) for t in range(3))
        check((sa, so, sx) == got and sum(per_lane) == tot, f'{name} stage/lane sum mismatch')
        totals[name] = tot
        print(f'{name:20s}: total={tot:6d} (A={got[0]}, O={got[1]}, X={got[2]}) inputs={len(d.var_names)} outputs={len(outs) * 27} x8={tot * 8 // kw["lanes"]}')
        if name == '8l_sel_wall_W27' and show_table:
            print('|Stage|AND|OR|XOR|Total|\n|---|---:|---:|---:|---:|')
            for st, (a, o, x) in stages: print(f'|`{st}`|{a}|{o}|{x}|{a + o + x}|')
            print(f'|**Total**|{sa}|{so}|{sx}|{tot}|')
            print('per_lane:', per_lane, 'sum:', sum(per_lane))
        verify_netlist(name, d, inp, outs, kw['lanes'])
    d_1l = totals['1l_sel_wall_W27'] * 8 - totals['8l_sel_wall_W27']
    d_pl = totals['8l_plain_wall_W27'] - totals['8l_sel_wall_W27']
    d_op = totals['8l_opt_wall_W27'] - totals['8l_sel_wall_W27']
    check(d_1l == 3813 and d_pl == 2527 and d_op == 192, f'delta mismatch: {d_1l},{d_pl},{d_op}')
    print(f'PASS: 8l_sel_wall={totals["8l_sel_wall_W27"]}, 8l_opt_wall={totals["8l_opt_wall_W27"]} (+{d_op}), 8l_plain_wall={totals["8l_plain_wall_W27"]} (+{d_pl}), 1l_sel_x8={totals["1l_sel_wall_W27"]*8} (+{d_1l})')

if __name__ == '__main__':
    main(sys.argv[1:])
```
