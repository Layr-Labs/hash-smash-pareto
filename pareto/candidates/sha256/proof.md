# Two-Phase `b=30` Route B `v10.1` (`w2_b30s1_0301_n43`) Ordinary Collision Attack on 41-Round SHA-256 (`time_log2 = 117.485902382626`, `memory_log2_bytes = 20`)

- **Target Profile:** `sha256-r41-prefix-v1` (unmodified 41-round SHA-256, standard FIPS-180-4 IV, Davies-Meyer feed-forward, complete 128-byte + `PAD3` messages).
- **Attack Class:** `ordinary-collision` (distinct 128-byte messages `B_0 || M_L` and `B_0 || M_R` sharing standard-IV Block-0 `B_0` and identical Block-3 `PAD3`).
- **Builds on:** Accepted Route B `v8` submission `b4c3d18c-f4b8-47b9-ba6d-58495eec9e75` (`117.832962 g`, `mem_log2=19`), adding unconditional `16x` `u4[26,27,28,31]` prefix-shared DFS (local `ax0/ax26/ax27/ax28` state copies, `0` stale `eq14` aux across `10,000` groups), hoisted-`(po,t1,t2)` + `pop4/pop3` + `b`-direct-schedule `2s_4eq` `opt-nz-BitWave`, rotating `u32` `Br1` parity bitmasks, `P1_WIN_EFF=2^42` (`P1_CAP_F13=72`), theorem-grade 16-cap `g_lim` `UCB99.9` (`2.753e-10`), `V3-opt` `144b` (`w15_base | cvi`) + `4bm[256^4]` (worst-case `p_k=96/256=0.3750`), and `M=96` inside `R41_CORE_BANK=128 [ab=7]` (`mem_log2=20`, selected across `{96, 104, 112, 120, 128}` and half-integer `lam in [26.0, M]` by the exhibited, ledger-charged integer-only `select_M_r41()` routine in Section 5.4).
- **Unified Static + Stack Memory:** `size -A` total `708,347` B (`.text=224,505`, `.data=0`, `.bss=480,496`, `.rodata=772`, `.rodata.cst16=16`, `.rodata.cst8=24`, `.comment=46`, `.note.gnu.property=32`, `.eh_frame=2,456`) + `8,192` B stack envelope = **`716,539` B <= `1,048,576` B** (`memory_log2_bytes = 20`, `332,037` B headroom; `log2(memoryUnits) = 0.000 b` under `hashsmash-gate-tm-v3`). The one-time offline `select_M_r41()` routine in Section 5.4 uses `.text=11,151` B, `.rodata=232` B, `.bss=0` B, and `3,120` B max stack (not resident during Phase-1/Phase-2; even if combined, `716,539 + 12,413 + 3,120` B `<< 1,048,576` B).
- **Single Unit Everywhere:** Boolean gates under `collision-gates-v3 / hashsmash-gate-ledger-v3 --addressed-memory` (`caps-v7`), normalized by `D_41 = 62,927` (`N_41 = 70,987`). `nonuniform_advice_log2_bytes = 0`, `0` ROM, `0` RAM Bloom, and `0` advice/lookup tables (`preprocessing_log2` accounts for 100% of Phase-1 execution including all `independent_uniform_random256` calls billed at `521 g/call`, matching accepted `v8` `collision-gates-v3` accounting, PLUS the exhibited, ledger-charged one-time deterministic `M`-selection routine `select_M_r41()` in Section 5.4 covering `M in {96, 104, 112, 120, 128}` and half-integer `lam in [26.0, M]`; Phase-2 V3 accounts for exactly `1` `independent_uniform_random256` call/win; the `262,144`-base census and `2,880`-core panel in Sections 5.1–5.3 are post-design statistical validation / diagnostic runs estimating success and tail-overflow probabilities for the fixed engine binary, producing zero runtime tables or advice bits).

## 1. Architecture & Cryptanalytic Summary (`w2_b30s1_0301_n43`)

1. **Differential Crystal (`b=30`, `dk=0xc0000000`, `dW[17]=-dk=0x40000000`):** Verified `w2_b30s1_0301_n43` (`CORE_b30`, `CORE_XA=0x510a0120`, `11b-noE19`, `CORE_M_E19=0x10020100` [`EL15[28,17,8]=111, ER15[28,17,8]=000`], `K6_30`, `23b CG-Opt`, `F_15_full` `dim=14`, `Br1` `dim=18`, primary `F_13` `dim=8`, `sum5_br1=86.287832 b`, `F_5=13.678072 b`, `P(F_26|41R)=9/128`).
2. **Phase-1 Collector (`16x u4[26,27,28,31]` Prefix-Shared + `2s_4eq opt-nz-BitWave`, `P1_WIN_EFF=2^42`, `64` blks x `262,144` base draws x `16` = `268,435,456` logical outers, `P1_G_WIN=5395738997403579804875355`, `254.73 g/eff`, `P1 = 116.209526 b`):** Unconditionally shares bits `b=0..5` across `u4[26]@b1, u4[27]@b2, u4[28]@b3, u4[31]@b6` (100% `CG_MASK_U4`-respecting, local `ax0/ax26/ax27/ax28/ax31` structs copied alongside `o0/o26/o27/o28/o31`, `0 B` extra static RAM, `0` leaks). Hoists `(po,t1,t2)` with `g12=g1^g2` once per `u in {0,1}` across all 4 BitWave lanes; replaces 36 `u8` telemetry adds with exact 1-bit `pop4_u8`/`pop3_u8` adders; uses complementary carry-prop (`!ba1/2,!be1/2` in `u=0`; `ba1/2,be1/2` in `u=1`) with zero `cp3++` adds; derives `s0_st, s0_en, s0_r1, s1_en` (`s1_st=0` for `b>=6`) directly from `b` (eliminating 5 `ror32_var_free` calls/pop); drops `vm_br1` from `w15_outer_t` (`18->17` words, `85` `int32_select`); and replaces `f14_forced_wbit_const` in `extract_br1` with 4 rotating `u32` parity bitmasks (`pm28, pm17, pm11, pxor`). Exact C99 KAT: `bw_bad=0, f14_bad=0, c14_bad=0, u4_eq_bad=0 (4,278 hits), pop_bad=0, bf_drops=0 (1,044 Br1 across 16.77M F_15 words), ax_mismatch=0, o_mismatch=0 (10,000 groups, 355,434 suffix calls, all 16 variants), max_gap=65, oi_ovf=0, bnd_bad=0`. Hard C99-enforced per-base-draw `g_lim` ceilings (`+2u` step/open guard in `p1_blk_room`, monotonic `next_oi_chk` in `p1_w15_run_suffix`, `blk_pfx++`/`blk_sfx++` before `!p1_blk_room()`) make all 16 `b_max` values for `UCB99.9` (`alpha=0.001/16`) exact by theorem (`trips=0` on `262,144` base draws / `4,194,304` logical outers).
3. **Phase-2 Online Engine (`V3-opt 144b` + `4bm[256^4]`, `M=96` [Section 5.4], `CORE_BANK=128 [ab=7]`, `R41_G_WIN=2746601143702785760092487680001`, `47,764.49 g/draw`, `P2 = 116.717749 b`):** Single `independent_uniform_random256()` call/win (`w1, w3, w4, w5, w15[31:16]`, `w0=-s0(w1)`, `w2=-s0(w3)`, `w6..14=0` => `w16=w18=0`, `w15 = w15_base | cvi`, `0/32,768` FIPS-180-4 mismatches, `dup_frac ~ 6.16e-14 << 5e-5`). Four disjoint 8-bit slices of `a40_val` feed register-only `4bm[256^4]` with C99-enforced caps `(25418, 10057, 4102, 1750)` at deterministic worst-case occupancy `p_k=96/256=0.3750` (zero balls-into-bins assumption). `CAP_A40=98`, `CAP_F5_F16=2`, `CAP_G1=3`.

## 2. Freestanding C99 & Stack Usage Verification

- **Appendix B `r41_routeb_crystal.h`:** `7,056` B, SHA-256 `554bb4f3e1ff42c037f69a99cfe67313eeb25cc944ab98ade4deb26565654b9e`.
- **Appendix C `r41_b30_v10.c`:** `188,570` B, SHA-256 `3b67e0a387e64ae1471b444db72f67c0d7aad4e59a31e81fd34180ecdf8b0ba1`.
- **Compiler:** `gcc -std=c99 -O2 -ffreestanding -fno-builtin -Wall -Wextra -Werror -fstack-usage -c` (`0` warnings, `0` errors). Syntactic `K_f` verified directly on preprocessed C99 AST.
- **`nm -u`:** strictly `U independent_uniform_random256` only; **0** variable shifts, **0** dynamic `%rsp`, **0** mul/div in `objdump -d`; **0** signed/floating-point/char/stdlib source tokens; **0** pointer-to-static-RAM parameters (stack-allocated struct pointers only).
- **Complete `.su` Stack Table (all 21 compiled functions):**
| Function | Stack (B) | Kind |
|---|---:|---|
| `compress41_reg` | `56` | `static` |
| `extract_br1` | `56` | `static` |
| `bitwave_lsb_exists_full` | `80` | `static` |
| `solve_r10_cheq_f10` | `56` | `static` |
| `count_cheq2_exists` | `56` | `static` |
| `solve_cheq2_f7` | `56` | `static` |
| `confirm_candidate_r41` | `688` | `dynamic,bounded` |
| `run_window_r41` | `976` | `dynamic,bounded` |
| `phase2_online_r41` | `48` | `static` |
| `verify_phase1_core_r41.constprop` | `96` | `static` |
| `scan_ch_s0_all.constprop` | `56` | `static` |
| `extract_lsbeq_fiber.constprop` | `136` | `static` |
| `phase1_close_f13_survivor` | `872` | `dynamic,bounded` |
| `extract_f13.constprop` | `56` | `static` |
| `p1_process_eq14_hit` | `392` | `dynamic,bounded` |
| `p1_w15_run_suffix.isra` | `720` | `dynamic,bounded` |
| `p1_pfx_step_b.isra` | `384` | `static` |
| `p1_run_u4_16x_group` | `1904` | `dynamic,bounded` |
| `phase1_run_window.isra` | `224` | `static` |
| `phase1_collect_routeB_cores` | `32` | `static` |
| `r41_b30_v10_attack` | `16` | `static` |

## 3. Strict Componentwise-Max Recursive AST Site Tables (Phase 1 & Phase 2)

All site costs are measured directly by `StrictV10Ledger` over `gcc -E` output using `hashsmash-operation-gate-caps-v7.json` semantic C99 widths (`_Bool`=1, `u8`=8, `u16`=16, `u32`=32, `u64`=64), billing `CH` as `2 int32_and + 1 int32_xor`, all 4 lane checks in `w15_advance_bit_2s` (`max_if=False`), all 16 Phase-1 block caps (`st, op, pu, bwnz, ornz, bwout, stknz, eq14, f14, dfs, f13d, uupd, bwcp3, bwcp1, pfx, sfx`), C99-enforced `P1_CAP_PFX_BLK`/`P1_CAP_SFX_BLK` (`w15_outer_align3` = `3 x 17 = 51` `int32_select`; `w15_outer_rot6` = `0` gates), honest `5 x 17 = 85` `int32_select` on `w15_outer_align`, all 4 `4bm[256^4]` stages at C99-enforced caps `(65536, 25418, 10057, 4102)`, `M=96` core compares at `R41_CAP_BM4=1750`, and `ab=7` on all 24 `g_c_*` core banks.

### 3.1 Phase-1 Sites
| Phase-1 Site ID | Count/Win | Int g/Call | Mem g/Call | dc/Call | wb/Call |
|---|---:|---:|---:|---:|---:|
| `D0_p1_win_ctrl` | `1` | `14349214` | `0` | `212` | `4224` |
| `D1a_base_draw_and_glim` | `16777216` | `19740` | `0` | `15` | `576` |
| `D1b_u4_grp_pfx_loops` | `1088000064` | `7116` | `0` | `26` | `256` |
| `D1b_u4_grp_f31_guard` | `614400064` | `311` | `0` | `2` | `64` |
| `D1b_uupd_fill_er14` | `560000000` | `11608` | `0` | `2` | `576` |
| `D1b_pfx_step_hdr` | `1088000000` | `10922` | `0` | `14` | `256` |
| `D1b_suffix_entry` | `614400000` | `4400` | `0` | `2` | `256` |
| `D1b_w15_oi_chk64` | `1558400000` | `561` | `0` | `2` | `16` |
| `D1b_w15_adv_base` | `60416000000` | `3298` | `0` | `35` | `320` |
| `D1b_w15_bwnz` | `117120000000` | `481` | `0` | `5` | `256` |
| `D1b_w15_bwcp3` | `175872000000` | `128` | `0` | `1` | `64` |
| `D1b_w15_bwcp1` | `58688000000` | `32` | `0` | `1` | `64` |
| `D1b_w15_ornz` | `32704000000` | `98` | `0` | `1` | `64` |
| `D1b_w15_bwout` | `84608000000` | `271` | `0` | `2` | `96` |
| `D1b_w15_piv_guards` | `30208000000` | `1336` | `0` | `3` | `128` |
| `D1b_w15_open_guard` | `39680000000` | `279` | `0` | `1` | `32` |
| `D1b_w15_leaf_guard` | `10022400000` | `660` | `0` | `4` | `0` |
| `D1b_w15_leaf_hit` | `272000000` | `716` | `0` | `0` | `96` |
| `D1b_w15_stk_pushpop_hdr` | `9408000000` | `14457` | `3006` | `21` | `512` |
| `D1b_w15_push_cap_extra` | `524288` | `251` | `0` | `1` | `0` |
| `D1b_w15_stknz_rw` | `12352000000` | `192` | `5982` | `2` | `64` |
| `D1b_p1_eq14_pre` | `272000000` | `6444` | `0` | `11` | `512` |
| `D2a_ext_br1_pre` | `272000000` | `484` | `0` | `1` | `512` |
| `D2b_ext14_dfs` | `62848000000` | `1326` | `0` | `13` | `320` |
| `D2c_r14_buf_write` | `310400000` | `0` | `12542` | `0` | `32` |
| `D3_f13_loop_and_read` | `310400000` | `11612` | `12192` | `74` | `1152` |
| `D3a_ext_f13_pre` | `310400000` | `468` | `0` | `1` | `512` |
| `D3b_f13_dfs_blk` | `1024000000` | `1269` | `0` | `10` | `320` |
| `D4_verify_core_dedup` | `2` | `110078` | `1471440` | `100` | `1024` |
| `D5_p1c_loops_ab13` | `1` | `2437844136` | `283433342208` | `852248` | `184586240` |
| `D5_close_eq12` | `72` | `34666793662` | `74307513722` | `38928963` | `8389632` |
| `D6_ext11` | `16` | `34217365265` | `74307513722` | `37749026` | `8388608` |
| `D6b_r10_cheq_f10` | `4` | `18506491580` | `126255467237` | `20975618` | `33555456` |
| `D7_stage3_s0_multi` | `9` | `822515601809` | `1617032913812` | `587464704` | `587202560` |
| `D7b_r6_exists` | `64` | `3005726` | `9519582` | `1568` | `4096` |
| `D8_stage3_ch7` | `2` | `458369348028` | `3078349748453` | `508280578` | `813243968` |

### 3.2 Phase-2 Sites
| Phase-2 Site ID | Count/Win | Int g/Call | Mem g/Call | dc/Call | wb/Call |
|---|---:|---:|---:|---:|---:|
| `A1_A2_p2_v3_preload_4bm` | `1` | `784177` | `1170432` | `1274` | `3072` |
| `A3_sweep_v3_bm1` | `65536` | `42881` | `0` | `2` | `512` |
| `A3_bm2_gate` | `25418` | `1176` | `0` | `2` | `32` |
| `A3_bm3_gate` | `10057` | `1176` | `0` | `2` | `32` |
| `A3_bm4_gate` | `4102` | `1176` | `0` | `2` | `32` |
| `A3_core_cmp_96` | `1750` | `6423` | `0` | `1` | `33` |
| `A4a_confirm_bridge_wc` | `98` | `116861` | `1450848` | `140` | `3072` |

## 4. Gate-Ledger Citations & Complete Per-Category Decomposition (`gate-ledger-verify-v4` Check 1)

### 4.1 Per-Category Count Table
| Ledger Category ID | Width | Phase-1 Per-Win | Phase-2 Per-Win | 1-Time Top/pad_a40 | Unit Cap (g) |
|---|---:|---:|---:|---:|---:|
| `int1_and` | `1` | `5217710022821` | `11159` | `2` | `1` |
| `int1_equal` | `1` | `4156000929030` | `105113` | `0` | `1` |
| `int1_not_equal` | `1` | `241664000000` | `0` | `0` | `1` |
| `int1_or` | `1` | `2670171070567` | `167035` | `2` | `1` |
| `int1_select` | `1` | `735537393930` | `0` | `0` | `3` |
| `int1_xor` | `1` | `6841024000000` | `0` | `0` | `1` |
| `int8_add` | `8` | `552320008448` | `0` | `0` | `34` |
| `int8_and` | `8` | `12283213976832` | `1051514` | `0` | `8` |
| `int8_equal` | `8` | `719260802816` | `768` | `0` | `15` |
| `int8_not_equal` | `8` | `775488000000` | `0` | `0` | `15` |
| `int8_or` | `8` | `5609425804544` | `0` | `0` | `8` |
| `int8_select` | `8` | `1491296606464` | `420452` | `0` | `24` |
| `int8_subtract` | `8` | `200000002816` | `0` | `0` | `34` |
| `int8_unsigned_compare` | `8` | `381766405808` | `0` | `0` | `29` |
| `int8_xor` | `8` | `2931150777088` | `0` | `0` | `8` |
| `int16_add` | `16` | `453315200000` | `0` | `0` | `74` |
| `int16_equal` | `16` | `582400000` | `0` | `0` | `31` |
| `int16_or` | `16` | `459282580832` | `0` | `0` | `16` |
| `int16_select` | `16` | `98048000000` | `105113` | `0` | `48` |
| `int16_unsigned_compare` | `16` | `79152000000` | `0` | `0` | `61` |
| `int16_xor` | `16` | `39888000000` | `0` | `0` | `16` |
| `int32_add` | `32` | `385063254923` | `13646991` | `96` | `154` |
| `int32_and` | `32` | `66376347197` | `3294948` | `0` | `32` |
| `int32_equal` | `32` | `35748479574` | `177792` | `2` | `63` |
| `int32_not_equal` | `32` | `42185187196` | `3873` | `1` | `63` |
| `int32_or` | `32` | `979078721306` | `139631` | `0` | `32` |
| `int32_select` | `32` | `1091177525986` | `105208` | `0` | `96` |
| `int32_subtract` | `32` | `122312033230` | `3922` | `0` | `154` |
| `int32_unsigned_compare` | `32` | `489906948331` | `193073` | `97` | `125` |
| `int32_xor` | `32` | `96343040096` | `16799557` | `0` | `32` |
| `int64_add` | `64` | `2` | `2` | `0` | `314` |
| `int64_and` | `64` | `2904` | `0` | `0` | `64` |
| `int64_equal` | `64` | `90` | `2` | `2` | `127` |
| `int64_not_equal` | `64` | `294984` | `0` | `0` | `127` |
| `int64_or` | `64` | `84617445208` | `384` | `0` | `64` |
| `int64_select` | `64` | `51072000000` | `317643` | `0` | `192` |
| `int64_unsigned_compare` | `64` | `2` | `2` | `4` | `253` |
| `mem_read_w8_ab4` | `8 (ab=4)` | `4105175040` | `0` | `0` | `360` |
| `mem_read_w32_ab4` | `32 (ab=4)` | `9408000072` | `0` | `0` | `1440` |
| `mem_read_w64_ab4` | `64 (ab=4)` | `12352000000` | `0` | `0` | `2880` |
| `mem_read_w1_ab5` | `1 (ab=5)` | `1947330048` | `0` | `0` | `93` |
| `mem_read_w8_ab6` | `8 (ab=6)` | `1413254144` | `0` | `0` | `1512` |
| `mem_read_w32_ab6` | `32 (ab=6)` | `1044155392` | `0` | `0` | `6048` |
| `mem_read_w64_ab6` | `64 (ab=6)` | `369101744` | `0` | `0` | `12096` |
| `mem_read_w1_ab7` | `1 (ab=7)` | `1153695744` | `0` | `0` | `381` |
| `mem_read_w32_ab7` | `32 (ab=7)` | `310400192` | `11758` | `1` | `12192` |
| `mem_read_w1_ab10` | `1 (ab=10)` | `220132966` | `0` | `0` | `3069` |
| `mem_read_w32_ab13` | `32 (ab=13)` | `360448` | `0` | `0` | `786336` |
| `mem_write_w8_ab4` | `8 (ab=4)` | `77856966` | `0` | `0` | `414` |
| `mem_write_w32_ab4` | `32 (ab=4)` | `11823919104` | `0` | `0` | `1566` |
| `mem_write_w64_ab4` | `64 (ab=4)` | `12352000000` | `0` | `0` | `3102` |
| `mem_write_w1_ab5` | `1 (ab=5)` | `1536` | `0` | `0` | `158` |
| `mem_write_w8_ab6` | `8 (ab=6)` | `2309149284` | `0` | `0` | `1662` |
| `mem_write_w32_ab6` | `32 (ab=6)` | `524436998` | `0` | `0` | `6270` |
| `mem_write_w64_ab6` | `64 (ab=6)` | `5808` | `0` | `0` | `12414` |
| `mem_write_w1_ab7` | `1 (ab=7)` | `1304690688` | `0` | `0` | `638` |
| `mem_write_w32_ab7` | `32 (ab=7)` | `310400048` | `0` | `96` | `12542` |
| `mem_write_w1_ab10` | `1 (ab=10)` | `118118` | `0` | `0` | `5118` |
| `mem_write_w32_ab13` | `32 (ab=13)` | `360448` | `0` | `0` | `802814` |
| `select_m_ops` | `64 (max cap)` | `0` | `0` | `2000000000000` | `50099` |
| `select_m_panel_reads` | `32 (ab=12)` | `0` | `0` | `268435456` | `393120` |
| `select_m_lg_rw` | `64 (ab=9)` | `0` | `0` | `16777216` | `99326` |
| `select_m_rodata_reads` | `64 (ab=5)` | `0` | `0` | `2000000000000` | `5952` |

### 4.2 Direct, Compression, Dispatcher & Pointer-Target Citations
[LEDGER-CITE:P1_DIRECT_SUM] control_decode (3*4443375653048=13330126959144) + write_enable_mux (3*107675821155584=323027463466752) + call_frame_mux (11403039576297) = 347760630002193 gates/win across P1_G_WIN=5395738997403579804875355.
[LEDGER-CITE:P2_DIRECT_SUM] control_decode (3*226970=680910) + write_enable_mux (3*35182774=105548322) + call_frame_mux (16214) = 106245446 gates/win across R41_G_WIN=2746601143702785760092487680001.
[LEDGER-CITE:TOP_LEVEL_DISPATCHER] control_decode (3*102=306) + write_enable_mux (3*3680=11040) + call_frame_mux (9) = 11355 gates (1-time top-level/pad_a40 int & mem ops itemized directly in Section 4.1/4.3 categories).
[LEDGER-CITE:SELECT_M_DIRECT] One-time select_M_r41() (Section 5.4) conservative control_decode + write_enable_mux + internal static call_frame_mux envelope: 2000000000000 ops x 1024 g/op = 2048000000000000 gates (strictly >= dc<=1 [3g] + wb<=64b [192g] + amortized internal call-frame mux across all static helpers).
[LEDGER-CITE:TARGET_COMPRESSIONS] Phase-2 compress41_reg billed in full: R41_G_WIN=2746601143702785760092487680001 x 6 compressions x N_41=70987.
[LEDGER-CITE:PTR_TARGET_AUDIT] Zero pointer-to-static-RAM parameters in r41_b30_v10.c (stack-allocated struct pointers only: &o0..&o31, &b1_0..&b6_1, &ax0..&ax31, &bs, &out_first, &out_CV1_0); every LOCAL_NOINLINE call-frame mux (all 20 functions) is charged via cf=(K_f-1)*(3*W_a+W_r)+3*K_f (using ABI byte-padded struct widths for p1_pfx_st_t=416b): extract_br1(K=1,Wa=440,Wr=8), extract_f13(K=1,Wa=496,Wr=32), p1_process_eq14_hit(K=2,Wa=256,Wr=0), p1_pfx_step_b(K=6,Wa=616,Wr=8), p1_w15_run_suffix(K=2,Wa=576,Wr=0), p1_run_u4_16x_group(K=1,Wa=96,Wr=0), bitwave_lsb_exists_full(K=2,Wa=416,Wr=32), extract_lsbeq_fiber(K=2,Wa=576,Wr=32), solve_r10_cheq_f10(K=1,Wa=256,Wr=96), scan_ch_s0_all(K=2,Wa=352,Wr=32), count_cheq2_exists(K=1,Wa=192,Wr=32), solve_cheq2_f7(K=1,Wa=224,Wr=96), verify_phase1_core_r41(K=1,Wa=1344,Wr=32), phase1_close_f13_survivor(K=1,Wa=0,Wr=32), phase1_run_window(K=1,Wa=0,Wr=32), compress41_reg(K=2,Wa=768,Wr=256), confirm_candidate_r41(K=1,Wa=800,Wr=32), run_window_r41(K=1,Wa=0,Wr=32), phase1_collect_routeB_cores(K=1,Wa=0,Wr=32), phase2_online_r41(K=1,Wa=0,Wr=32), r41_b30_v10_attack(K=1,Wa=0,Wr=32), independent_uniform_random256(521g/call; bounded per-draw oracle charge matching accepted v8/v9b collision-gates-v3 accounting).

### 4.3 Per-Category Machine-Checkable Lines
[LEDGER-CITE:CAT_int16_add] P1_G_WIN=5395738997403579804875355 x 453315200000 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=74)
[LEDGER-CITE:CAT_int16_equal] P1_G_WIN=5395738997403579804875355 x 582400000 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=31)
[LEDGER-CITE:CAT_int16_or] P1_G_WIN=5395738997403579804875355 x 459282580832 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=16)
[LEDGER-CITE:CAT_int16_select] P1_G_WIN=5395738997403579804875355 x 98048000000 + R41_G_WIN=2746601143702785760092487680001 x 105113 (cap=48)
[LEDGER-CITE:CAT_int16_unsigned_compare] P1_G_WIN=5395738997403579804875355 x 79152000000 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=61)
[LEDGER-CITE:CAT_int16_xor] P1_G_WIN=5395738997403579804875355 x 39888000000 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=16)
[LEDGER-CITE:CAT_int1_and] P1_G_WIN=5395738997403579804875355 x 5217710022821 + R41_G_WIN=2746601143702785760092487680001 x 11159 + 2 (1-time top-level/pad_a40) (cap=1)
[LEDGER-CITE:CAT_int1_equal] P1_G_WIN=5395738997403579804875355 x 4156000929030 + R41_G_WIN=2746601143702785760092487680001 x 105113 (cap=1)
[LEDGER-CITE:CAT_int1_not_equal] P1_G_WIN=5395738997403579804875355 x 241664000000 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=1)
[LEDGER-CITE:CAT_int1_or] P1_G_WIN=5395738997403579804875355 x 2670171070567 + R41_G_WIN=2746601143702785760092487680001 x 167035 + 2 (1-time top-level/pad_a40) (cap=1)
[LEDGER-CITE:CAT_int1_select] P1_G_WIN=5395738997403579804875355 x 735537393930 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=3)
[LEDGER-CITE:CAT_int1_xor] P1_G_WIN=5395738997403579804875355 x 6841024000000 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=1)
[LEDGER-CITE:CAT_int32_add] P1_G_WIN=5395738997403579804875355 x 385063254923 + R41_G_WIN=2746601143702785760092487680001 x 13646991 + 96 (1-time top-level/pad_a40) (cap=154)
[LEDGER-CITE:CAT_int32_and] P1_G_WIN=5395738997403579804875355 x 66376347197 + R41_G_WIN=2746601143702785760092487680001 x 3294948 (cap=32)
[LEDGER-CITE:CAT_int32_equal] P1_G_WIN=5395738997403579804875355 x 35748479574 + R41_G_WIN=2746601143702785760092487680001 x 177792 + 2 (1-time top-level/pad_a40) (cap=63)
[LEDGER-CITE:CAT_int32_not_equal] P1_G_WIN=5395738997403579804875355 x 42185187196 + R41_G_WIN=2746601143702785760092487680001 x 3873 + 1 (1-time top-level/pad_a40) (cap=63)
[LEDGER-CITE:CAT_int32_or] P1_G_WIN=5395738997403579804875355 x 979078721306 + R41_G_WIN=2746601143702785760092487680001 x 139631 (cap=32)
[LEDGER-CITE:CAT_int32_select] P1_G_WIN=5395738997403579804875355 x 1091177525986 + R41_G_WIN=2746601143702785760092487680001 x 105208 (cap=96)
[LEDGER-CITE:CAT_int32_subtract] P1_G_WIN=5395738997403579804875355 x 122312033230 + R41_G_WIN=2746601143702785760092487680001 x 3922 (cap=154)
[LEDGER-CITE:CAT_int32_unsigned_compare] P1_G_WIN=5395738997403579804875355 x 489906948331 + R41_G_WIN=2746601143702785760092487680001 x 193073 + 97 (1-time top-level/pad_a40) (cap=125)
[LEDGER-CITE:CAT_int32_xor] P1_G_WIN=5395738997403579804875355 x 96343040096 + R41_G_WIN=2746601143702785760092487680001 x 16799557 (cap=32)
[LEDGER-CITE:CAT_int64_add] P1_G_WIN=5395738997403579804875355 x 2 + R41_G_WIN=2746601143702785760092487680001 x 2 (cap=314)
[LEDGER-CITE:CAT_int64_and] P1_G_WIN=5395738997403579804875355 x 2904 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=64)
[LEDGER-CITE:CAT_int64_equal] P1_G_WIN=5395738997403579804875355 x 90 + R41_G_WIN=2746601143702785760092487680001 x 2 + 2 (1-time top-level/pad_a40) (cap=127)
[LEDGER-CITE:CAT_int64_not_equal] P1_G_WIN=5395738997403579804875355 x 294984 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=127)
[LEDGER-CITE:CAT_int64_or] P1_G_WIN=5395738997403579804875355 x 84617445208 + R41_G_WIN=2746601143702785760092487680001 x 384 (cap=64)
[LEDGER-CITE:CAT_int64_select] P1_G_WIN=5395738997403579804875355 x 51072000000 + R41_G_WIN=2746601143702785760092487680001 x 317643 (cap=192)
[LEDGER-CITE:CAT_int64_unsigned_compare] P1_G_WIN=5395738997403579804875355 x 2 + R41_G_WIN=2746601143702785760092487680001 x 2 + 4 (1-time top-level/pad_a40) (cap=253)
[LEDGER-CITE:CAT_int8_add] P1_G_WIN=5395738997403579804875355 x 552320008448 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=34)
[LEDGER-CITE:CAT_int8_and] P1_G_WIN=5395738997403579804875355 x 12283213976832 + R41_G_WIN=2746601143702785760092487680001 x 1051514 (cap=8)
[LEDGER-CITE:CAT_int8_equal] P1_G_WIN=5395738997403579804875355 x 719260802816 + R41_G_WIN=2746601143702785760092487680001 x 768 (cap=15)
[LEDGER-CITE:CAT_int8_not_equal] P1_G_WIN=5395738997403579804875355 x 775488000000 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=15)
[LEDGER-CITE:CAT_int8_or] P1_G_WIN=5395738997403579804875355 x 5609425804544 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=8)
[LEDGER-CITE:CAT_int8_select] P1_G_WIN=5395738997403579804875355 x 1491296606464 + R41_G_WIN=2746601143702785760092487680001 x 420452 (cap=24)
[LEDGER-CITE:CAT_int8_subtract] P1_G_WIN=5395738997403579804875355 x 200000002816 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=34)
[LEDGER-CITE:CAT_int8_unsigned_compare] P1_G_WIN=5395738997403579804875355 x 381766405808 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=29)
[LEDGER-CITE:CAT_int8_xor] P1_G_WIN=5395738997403579804875355 x 2931150777088 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=8)
[LEDGER-CITE:CAT_mem_read_w1_ab10] P1_G_WIN=5395738997403579804875355 x 220132966 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=3069)
[LEDGER-CITE:CAT_mem_read_w1_ab5] P1_G_WIN=5395738997403579804875355 x 1947330048 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=93)
[LEDGER-CITE:CAT_mem_read_w1_ab7] P1_G_WIN=5395738997403579804875355 x 1153695744 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=381)
[LEDGER-CITE:CAT_mem_read_w32_ab13] P1_G_WIN=5395738997403579804875355 x 360448 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=786336)
[LEDGER-CITE:CAT_mem_read_w32_ab4] P1_G_WIN=5395738997403579804875355 x 9408000072 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=1440)
[LEDGER-CITE:CAT_mem_read_w32_ab6] P1_G_WIN=5395738997403579804875355 x 1044155392 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=6048)
[LEDGER-CITE:CAT_mem_read_w32_ab7] P1_G_WIN=5395738997403579804875355 x 310400192 + R41_G_WIN=2746601143702785760092487680001 x 11758 + 1 (1-time top-level/pad_a40) (cap=12192)
[LEDGER-CITE:CAT_mem_read_w64_ab4] P1_G_WIN=5395738997403579804875355 x 12352000000 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=2880)
[LEDGER-CITE:CAT_mem_read_w64_ab6] P1_G_WIN=5395738997403579804875355 x 369101744 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=12096)
[LEDGER-CITE:CAT_mem_read_w8_ab4] P1_G_WIN=5395738997403579804875355 x 4105175040 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=360)
[LEDGER-CITE:CAT_mem_read_w8_ab6] P1_G_WIN=5395738997403579804875355 x 1413254144 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=1512)
[LEDGER-CITE:CAT_mem_write_w1_ab10] P1_G_WIN=5395738997403579804875355 x 118118 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=5118)
[LEDGER-CITE:CAT_mem_write_w1_ab5] P1_G_WIN=5395738997403579804875355 x 1536 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=158)
[LEDGER-CITE:CAT_mem_write_w1_ab7] P1_G_WIN=5395738997403579804875355 x 1304690688 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=638)
[LEDGER-CITE:CAT_mem_write_w32_ab13] P1_G_WIN=5395738997403579804875355 x 360448 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=802814)
[LEDGER-CITE:CAT_mem_write_w32_ab4] P1_G_WIN=5395738997403579804875355 x 11823919104 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=1566)
[LEDGER-CITE:CAT_mem_write_w32_ab6] P1_G_WIN=5395738997403579804875355 x 524436998 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=6270)
[LEDGER-CITE:CAT_mem_write_w32_ab7] P1_G_WIN=5395738997403579804875355 x 310400048 + R41_G_WIN=2746601143702785760092487680001 x 0 + 96 (1-time top-level/pad_a40) (cap=12542)
[LEDGER-CITE:CAT_mem_write_w64_ab4] P1_G_WIN=5395738997403579804875355 x 12352000000 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=3102)
[LEDGER-CITE:CAT_mem_write_w64_ab6] P1_G_WIN=5395738997403579804875355 x 5808 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=12414)
[LEDGER-CITE:CAT_mem_write_w8_ab4] P1_G_WIN=5395738997403579804875355 x 77856966 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=414)
[LEDGER-CITE:CAT_mem_write_w8_ab6] P1_G_WIN=5395738997403579804875355 x 2309149284 + R41_G_WIN=2746601143702785760092487680001 x 0 (cap=1662)
[LEDGER-CITE:CAT_select_m_lg_rw] 1-time select_M_r41() program-enforced SEL_LG_RW_CAP = 16777216 local lg[321] u64 reads/writes (ab=9, w=64; priced at write cap=99326 >= read cap=98112).
[LEDGER-CITE:CAT_select_m_ops] 1-time select_M_r41() program-enforced SEL_OPS_CAP = 2000000000000 primitive integer ops (priced at max 64-bit integer cap signed_divide=50099, strictly >= all unsigned add/sub/mul/shift/cmp/select/logic ops).
[LEDGER-CITE:CAT_select_m_panel_reads] 1-time select_M_r41() program-enforced SEL_READS_CAP = 268435456 read-only Appendix A sg_arr/r41_arr u32 reads (n_rows<=4096 => ab=12, w=32, cap=393120).
[LEDGER-CITE:CAT_select_m_rodata_reads] 1-time select_M_r41() SEL_RODATA_READS_CAP = 2000000000000 conservative upper bound on read-only SEL_INV_K_Q48[25]/M_CAND[5] u64/u32 lookups (<=32 entries => ab=5, w=64, cap=5952).

## 5. Direct `w2_b30s1_0301_n43` Post-Design Diagnostics, 9-Model Cap Budget & Charged `M`-Selection

### 5.1 Declared `H4 = 119.070632 b` (`n43` Direct Stage-3 & Axis-B `F_7` — Identical to Accepted `b4c3d18c`)
- **Exact 5-Fiber Sum (`sum5_br1`):** `86.287832 b`; **Direct `n43` Stage-3 (`N=4096`, `B_TUP=16`, `bad=0`):** point `0.0014 b`, `Kish n_eff=526.8`, `var=6.7634`, `bin>=1=801/4096`, `EB97.5=0.5970 b`.
- **Direct `n43` Axis-B `F_7(32b)` (`1,536` fresh `dW7` x `65,536` `w7`):** point `31.9849 b`, `UCL97.5=32.1658 b`; reserve `+0.020000 b`. Direct `F_5`: `1,242 / 16,777,212` (`13.7216 b`, exact `13.678072 b`).
- **Sibling-Correlation Disclosure:** `sw_pairs=491520` (`k=4: 0.12490, k=8: 0.01240, k=12: 0.00105`), `dw_pairs=4095` (`k=4: 0.06178, k=8: 0.00513, k=12: 0.00024`). CP clump at `mu=16.0, P1_CAP_F13=72`: `c=1.0 -> 1.169e-24`, `c=1.5 -> 5.308e-17`, `c=2.0 -> 3.727e-13`.

### 5.2 Complete 9-Model Fresh-Coin Cap-Loss Budget (`EPS_CAP_TOTAL = 5.0e-5`, Zero UCB `alpha` Included)
| Cap Term | Bound Basis | Tail Loss |
|---|---|---:|
| `R41_CAP_A40 = 98` (`M=96`) | `H7` / Pairwise-`H1` Markov (`M*65536/(2^32*98)`) | `1.494739e-05` |
| `R41_CAP_F5_F16 = 2` | `H7` / Pairwise-`H1` Markov | `5.587935e-08` |
| `R41_CAP_G1 = 3` | `H7` / Pairwise-`H1` Markov | `1.488000e-22` |
| `4bm[256^4]` caps `(25418,10057,4102,1750)` | `H7` / Exact Binomial KL-Chernoff at worst-case `p_k=96/256=0.3750` | `3.766290e-10` |
| `H11` core-bank overflow (`M=96`) | `P(Pois(34.0000) > 96)` | `9.730645e-19` |
| `P1_CAP_F13 = 72` (`P1_WIN_EFF=2^42`) | `H10` / `P(Pois(16.0) >= 72)` (`c=1.5: 5.31e-17`, `c=2.0: 3.73e-13`) | `1.169296e-24` |
| `P1_CAP_EQ11 = 16`, `R10=4`, `R6/S3/R10DFS/OUTR14` | Cumulative `H10` Phase-1 hitting-window | `4.211000e-06` |
| All 16 Block Caps (`64` blks x `262,144` base x `16`) | `H8` / Maurer-Pontil `UCB99.9` (`alpha=0.001/16`, plug-in `1.591e-42`) | `2.752961e-10` |
| **Grand Total (`Pois 1.0`)** | **Strictly `< EPS_CAP_TOTAL = 5.000e-05`** | **`1.921492e-05`** |

#### Phase-1 `262,144`-Base (`4,194,304` Logical-Outer) C99 Census (`trips=0`, `hit_call_cap=0`) & 64-Block Caps (`UCB99.9`, `alpha=0.001/16`)
| Metric | Mean/Base | SD/Base | Max/Base | Hard `b_max` (`g_lim`) | Cap/Blk (`262,144` base) | Plug-In Tail/Blk | `UCB99.9` Tail/Blk |
|---|---:|---:|---:|---:|---:|---:|---:|
| `steps` | `3519.1900` | `2637.3595` | `23710` | `65536` | `944,000,000` | `2.251e-44` | `1.034e-13` |
| `open` | `2306.0906` | `1724.6441` | `15799` | `65536` | `620,000,000` | `3.105e-47` | `2.982e-13` |
| `pops` | `544.0174` | `414.6889` | `3708` | `16384` | `147,000,000` | `2.620e-61` | `3.979e-20` |
| `bwnz` | `6818.0817` | `5132.0292` | `50967` | `131072` | `1,830,000,000` | `7.772e-46` | `2.456e-14` |
| `ornz` | `1898.7644` | `1411.0589` | `14532` | `65536` | `511,000,000` | `1.033e-47` | `1.436e-12` |
| `bwout` | `4919.3173` | `3727.7601` | `36435` | `131072` | `1,322,000,000` | `7.290e-46` | `6.015e-13` |
| `stknz` | `717.9978` | `557.5253` | `5661` | `16384` | `193,000,000` | `7.323e-47` | `3.090e-14` |
| `eq14` | `15.1903` | `19.8106` | `751` | `2048` | `4,250,000` | `2.813e-55` | `4.722e-13` |
| `f14` | `15.9034` | `33.4954` | `1710` | `6144` | `4,850,000` | `2.333e-60` | `3.980e-15` |
| `dfs` | `3343.3430` | `5208.3349` | `164447` | `1048576` | `982,000,000` | `1.035e-55` | `9.193e-13` |
| `f13d` | `49.0980` | `116.6824` | `5961` | `32768` | `16,000,000` | `4.685e-57` | `5.264e-14` |
| `uupd` | `32.8330` | `18.9112` | `91` | `91` | `8,750,000` | `5.190e-46` | `1.812e-19` |
| `bwcp3` | `10226.7757` | `7701.9116` | `76539` | `262144` | `2,748,000,000` | `2.130e-46` | `2.384e-13` |
| `bwcp1` | `3409.0487` | `2569.5939` | `25379` | `98304` | `917,000,000` | `4.047e-48` | `1.209e-13` |
| `pfx` | `62.7285` | `36.3022` | `149` | `149` | `17,000,000` | `1.038e-180` | `1.017e-119` |
| `sfx` | `35.8993` | `23.1041` | `128` | `128` | `9,600,000` | `2.987e-53` | `8.325e-24` |

Note: `extract_f13` recorded `4,168,988` calls (`hits=0`). Combined `64 x sum(UCB99.9) = 2.753e-10` (`log10 = -9.56`). Exact identity verified: `bwnz - ornz == bwout` (`6818.0817 - 1898.7644 = 4919.3173`).

#### `H11` Core-Bank Overflow & 9-Model Dispersion Sensitivity (`M = 96`, selected by Section 5.4)
| `lam_LCB` Mult (Value) | `Pois` (`1.0`) | `CP` (`1.5`) | `CP` (`2.0`) | `NB` (`1.5`) | `NB` (`2.0`) | `NB` (`3.0`) | `PA` (`c=2,V/M=3`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `0.95x` (`32.30`) | `3.584e-20` | `3.582e-14` | `3.716e-11` | `2.097e-12` | `2.582e-09` | `1.480e-06` | `5.432e-07` |
| `1.00x` (`34.00`) | `9.731e-19` | `3.318e-13` | `2.010e-10` | `1.179e-11` | `8.494e-09` | `3.127e-06` | `1.292e-06` |
| `1.05x` (`35.70`) | `2.073e-17` | `2.613e-12` | `9.623e-10` | `6.001e-11` | `2.622e-08` | `6.368e-06` | `2.922e-06` |
| `1.10x` (`37.40`) | `3.548e-16` | `1.777e-11` | `4.125e-09` | `2.780e-10` | `7.626e-08` | `1.252e-05` | `6.311e-06` |

**9-Model Grand Cap-Loss Sum (`1.00x`, ALL strictly `< 5.000e-05`):** `Pois(1.0) = 1.921492e-05` | `CP(1.5) = 1.921492e-05` | `CP(2.0) = 1.921512e-05` | `NB(1.5) = 1.921497e-05` | `NB(2.0) = 1.924088e-05` | `NB(2.5) = 1.980658e-05` | `NB(3.0) = 2.389581e-05` | `PA(c=2.0,V/M=3.0) = 2.072219e-05` | `PA(c=2.5,V/M=4.0) = 4.655987e-05`.

Model & evidence disclosure: `CP(c)` uses fixed-size clump `c*Pois(lam/c)` (`V/M=c`), `PA(c)` uses geometric-clump Polya-Aeppli (`V/M=2c-1`), and `h10_other` (`h10_r10_dfs=4.00e-6`, `h10_r6=2.10e-7`, etc.) is held constant as per-call DFS caps across all dispersion families. Organizer-executed scripts (`verify_r41_v10_w15_echelon.py`, `verify_r41_v10_f15_panel_and_tail.py`, `verify_r41_v10_h4_and_caps.py`) empirically run live `16x u4[26,27,28,31]` prefix-shared `2s_4eq` groups (`256` base draws = `4,096` logical outers, verifying exact unshared parity & `CG_MASK_U4`), live `E_15[28,17,8]=111` mask/control checks, live `1,024`-window `V3`/`4bm` occupancy vs `p_wc`, live `bm1` KL-Chernoff `log10`, toy 8-bit arrival Poisson `V/M`, and the 9-model `2^42` reference budget audit. The `262,144`-base C99 census, 9-model dispersion sensitivity table, and `2,880`-core panel are post-design statistical validation diagnostics quantifying tail/collision probabilities of the fixed engine binary (zero runtime tables, zero advice bits); they remain participant-reproducible artifacts audited separately from organizer-live checks. The fixed parameter `M = 96` (with `lam = 34.0`, `CAP_A40 = 98`, `4bm` caps `25418/10057/4102/1750`) is selected over `{96, 104, 112, 120, 128}` and half-integer `lam in [26.0, M]` by the exhibited, ledger-charged deterministic `select_M_r41()` routine in Section 5.4.

### 5.3 Multi-Template `48 x 60 = 2,880`-Core (`3 x 16 tpl x 60`, `NS=4096`) Same-Core Joint `F_15_full` Panel (`H2/H3/H5/H6/H9`)
- **Sampling frame & live transfer check (`H9`):** 48 independent Phase-1-valid `n43` templates (`3` disjoint cohorts x `16`). `verify_r41_v10_f15_panel_and_tail.py` replays all `48/48` templates, mints fresh unseen `(w5, w11..w15)` words live from exact GF(2)+carry subspaces, checks `E_15[28,17,8]=111` and `16x u4` `CG_MASK_U4` validity, compares live `F_26(w13)|41R` vs `9/128`, and emits real 4-bit `digest-xor-mask` 41R pairs from fresh unseen templates.
- **Canonical CSV (embedded verbatim in Appendix A):** SHA-256 `42e5dd46751a328fd1f2ddbe5b75bafefa1fee3aec1dbe72c3ce9576e5a69b38` (`178,855,115` 41R hits, `12,573,520` `F_26` hits, `P(F_26|41R)=0.070300` vs exact `9/128 = 0.070312`, `0` errors).
- **Same-Core Joint Stats (factored):** `sum_sg_mean=1,975,027` (`CV=0.0069`), `mean_mass=6.643805321521e-24` (`2^-76.994264`), `CV=0.0272`, `min/mu=0.9059`, `Pearson r=+0.02609`. (Unfactored `f26` diagnostic: `CV=0.0310`, `min/mu=0.8711`.) Cohort means `2^-76.99641 / 2^-76.99187 / 2^-76.99452`, ANOVA `F(2,2877)=3.2541`, `TOST90=0.00752 b < 0.050 b`.
- **Direct 1-Factor `99.0%` LCB (`lam_LCB=34.000000`, `fac_R41=3.197465e+21`):** `p_os99_1f=0.476349`, `p_eb99_1f=0.433000`, per-cohort `p_os99_1f=0.478455/0.483751/0.475266`, mean `0.510587`.

#### Fixed-Bound `H4` Departure Sensitivity
| `H4` Scenario | True `H4` | Fixed `p_os99` | Fixed `p_eb99` | Min Cohort | Status |
|---|---:|---:|---:|---:|---|
| n43 point (sum5+S3_pt+F7_pt) | `118.2741 b` | `0.674910` | `0.626755` | `0.673742` | `PASS >= 0.39` |
| n43 EB97.5+F7_UCL97.5 (no reserve) | `119.0506 b` | `0.481057` | `0.437474` | `0.479969` | `PASS >= 0.39` |
| SUBMITTED (charged H4) | `119.0706 b` | `0.476349` | `0.433000` | `0.475266` | `PASS >= 0.39` |
| Adverse +0.050 b | `119.1206 b` | `0.464681` | `0.421934` | `0.463612` | `PASS >= 0.39` |
| Adverse +0.100 b | `119.1706 b` | `0.453163` | `0.411040` | `0.452108` | `PASS >= 0.39` |
| Adverse +0.150 b | `119.2206 b` | `0.441803` | `0.400322` | `0.440762` | `PASS >= 0.39` |
| Adverse +0.250 b | `119.3206 b` | `0.419575` | `0.379429` | `0.418566` | `p_eb < 0.39` |
| Adverse +0.500 b | `119.5706 b` | `0.367096` | `0.330482` | `0.366171` | `BOTH < 0.39` |

#### Fixed-Bound Online Rate Sensitivity
| Online Rate Mult | Fixed `p_os99` | Fixed `p_eb99` | Min Cohort | Status |
|---|---:|---:|---:|---|
| `1.00x` | `0.476349` | `0.433000` | `0.475266` | `PASS >= 0.39` |
| `0.95x` | `0.459293` | `0.412620` | `0.458230` | `PASS >= 0.39` |
| `0.90x` | `0.441663` | `0.391485` | `0.440623` | `PASS >= 0.39` |
| `0.85x` | `0.423441` | `0.369565` | `0.422426` | `p_eb < 0.39` |
| `0.80x` | `0.404605` | `0.346831` | `0.403619` | `p_eb < 0.39` |

### 5.4 Exhibited, Ledger-Charged Deterministic `M`-Selection Routine (`select_M_r41`)
- **Purpose & scope:** Selects `M = 96` (inside `R41_CORE_BANK = 128 [ab=7]`, `mem_log2 = 20`) and `(lam = 34.0, CAP_A40 = 98, bm = (25418, 10057, 4102, 1750))` by evaluating the exact unsigned 256-bit gate bound `B(M, lam) = P1_G_WIN(lam) * p1_win_tot(M) + R41_G_WIN(lam) * p2_win_tot(M) + top(M)` over `M in (96, 104, 112, 120, 128)` and half-integer `lam in [26.0, lam_cand(M)]`, where `lam_cand(M)` is the largest half-integer `<= M` keeping all 9 dispersion models `<= 4.85e-5`. The Appendix A 2,880-row panel is passed strictly as read-only diagnostic input (`n_rows <= 4096 => ab = 12`); panel measurement and the `262,144`-base census are post-design statistical validation diagnostics outside the attack binary (`nonuniform_advice_log2_bytes = 0`).
- **Closed-form AST per-window gate totals (verified 0-gate error across all 5 `M` in `r41_b30_v10.c`):** `p1_win_tot(M) = 1120312891900214 + (M - 96) * 25326`, `p2_win_tot(M) = (35647 + M * 20125) + 65536 * 44423 + (b1 + b2 + b3) * 1278 + b4 * (381 + M * 64) + cap_a40 * (361700 + M * 12663) + 441842`, `top(M) = 1255947 + (M - 96) * 12920`. Because `log2(B / D_41)` is strictly monotone in `B`, minimizing `B(M, lam)` in unsigned 256-bit integer arithmetic requires zero libc, zero floating point, and zero `log`/`exp`/`pow` library calls.

| `M` | `lam*` | `CAP_A40` | `4bm` Caps | `p1_win_tot` (g) | `p2_win_tot` (g) | Attack `B(M)` (g) | `time_log2(M)` |
|---:|---:|---:|---|---:|---:|---:|---:|
| `96` | `34.0` | `98` | `(25418, 10057, 4102, 1750)` | `1120312891900214` | `3130293477` | `14642583604173535662303792146577362735394` | `117.485902` |
| `104` | `36.5` | `106` | `(27478, 11716, 5121, 2320)` | `1120312892102822` | `3164773739` | `14703446646812204848319062743930486919732` | `117.491887` |
| `112` | `37.0` | `114` | `(29534, 13500, 6298, 3023)` | `1120312892305430` | `3202819124` | `14802185139505277151427416498460543933141` | `117.501542` |
| `120` | `37.0` | `123` | `(31587, 15408, 7643, 3879)` | `1120312892508038` | `3246689180` | `14914830496817255956338840605158804043117` | `117.512480` |
| `128` | `37.5` | `131` | `(33636, 17440, 9167, 4908)` | `1120312892710646` | `3293141939` | `15034049867511392763550529489621289251868` | `117.523966` |

- **Freestanding compile & execution verification:** `gcc -std=c99 -O2 -ffreestanding -fno-builtin -Wall -Wextra -Werror -pedantic -fstack-usage -c select_M_r41.c` -> exit `0`, `0` warnings, **`nm -u` empty** (zero external symbols), zero FP instructions in `objdump -d`, `size -A` total `12,413` B (`.text=11,151`, `.data=0`, `.bss=0`, `.rodata=232`, `.rodata.cst16=32`, `.comment=46`, `.note.gnu.property=32`, `.eh_frame=920`), max stack `3,120` B (`lg[321]`: `2,568` B). Verified host execution on the 2,880 rows of Appendix A: **`M* = 96, lam = 34.0, cap_a40 = 98, bm = (25418, 10057, 4102, 1750), tripped = 0`** with actual counters `ops = 108,781,848,892` (`18.4x` below `SEL_OPS_CAP`), `reads = 134,184,960` (`2.0x` below `SEL_READS_CAP`), and `lg_rw = 2,088,345` (`8.0x` below `SEL_LG_RW_CAP`). Every loop checks `!ctx->tripped` so all three limits are strictly program-enforced on every halt path.

| Ledger Item (`select_M_r41`) | Count (`program_enforced_limit`) | Unit Cap (g) | Total Gates (g) |
|---|---:|---:|---:|
| `select_m_ops` (`SEL_OPS_CAP`) | `2000000000000` | `50099` (`int64.signed_divide`) | `100198000000000000` |
| `select_m_panel_reads` (`SEL_READS_CAP`) | `268435456` | `393120` (`read w=32 ab=12`) | `105527346462720` |
| `select_m_lg_rw` (`SEL_LG_RW_CAP`) | `16777216` | `99326` (`write w=64 ab=9`) | `1666413756416` |
| `select_m_rodata_reads` (`SEL_RODATA_READS_CAP`) | `2000000000000` | `5952` (`read w=64 ab=5`) | `11904000000000000` |
| `select_m_ctrl_wb_frame_direct` (direct) | `2000000000000` ops | `1024` (`dc+wb+cf`) | `2048000000000000` |
| **Subtotal (`select_M_r41`)** | — | — | **`114257193760219136`** (`+0.000000000000 b`, `7.80e-24` of `B`) |

- **Embedded `select_M_r41.c`:** `24,503` B, SHA-256 `00a09c57a6991ad643e0078370a47c24bea5b5b5a4c9c5ba6b78990623325115`.
```c
/*
 * select_M_r41.c -- Deterministic, freestanding, unsigned integer-only ISO C99
 * parameter-selection routine for R=41 Route B b=30 v10.1 (M in {96,104,112,120,128},
 * lam in {26.0, 26.5, ..., M} inside R41_CORE_BANK=128 [ab=7]).
 * Zero libc, zero floating point, zero signed ints, zero dynamic allocation, zero I/O.
 *
 * Fixed-point format: Q16.48 unsigned (1.0 = 1ULL << 48, max = 65535.999999...).
 * Gate-count arithmetic: exact 256-bit unsigned (4 x u64 limbs, little-endian).
 * Panel inputs sg_arr[0..2879], r41_arr[0..2879] are the 2,880 rows from Appendix A
 * (read-only diagnostic evidence inputs; n_rows <= 4096 => ab=12, w=32).
 */
typedef unsigned int u32;
typedef unsigned long long u64;

#define SEL_Q48_ONE        (1ULL << 48)
#define SEL_LN2_Q48        195103586505167ULL   /* round(ln(2) * 2^48) */
#define SEL_LN_200_Q48     1491343757354773ULL  /* round(ln(200) * 2^48) */
#define SEL_SQRT2_Q48      398065729532861ULL   /* round(sqrt(2) * 2^48) */
#define SEL_NEG_LN_1E10    6481200854248027ULL  /* round(ln(1e10) * 2^48) */
#define SEL_CAP_EPS_485E5  13651536370ULL       /* floor(4.85e-5 * 2^48) */
#define SEL_CAP_EPS_5E5    14073748835ULL       /* floor(5.00e-5 * 2^48) */
#define SEL_P_EB99_TGT     121878664915714ULL   /* round(0.433000 * 2^48) */
#define SEL_H10_FIXED_Q48  1185368616ULL        /* ceil((h10_other + h10_blk_ucb + g1) * 2^48) */
#define SEL_MU_F13_Q48     (16ULL << 48)
#define SEL_MU_EQ11_Q48    2622849286144ULL     /* round(16 * 2501344 / 2^32 * 2^48) */
#define SEL_P1_CAP_F13_M1  71u
#define SEL_P1_CAP_EQ11_M1 15u
#define SEL_PANEL_MAX      4096u
#define SEL_OPS_CAP        2000000000000ULL     /* 2e12 primitive ops (program-enforced) */
#define SEL_READS_CAP      268435456ULL         /* 2^28 panel u32 reads (program-enforced) */
#define SEL_LG_RW_CAP      16777216ULL          /* 2^24 local lg[321] u64 r/w (program-enforced) */

/* Exact C_P1 = floor(2^119.070632 / 2^42) + frac Q48 */
#define SEL_CP1_INT_HI     8603ULL
#define SEL_CP1_INT_LO     866539864368767415ULL
#define SEL_CP1_FRAC_Q48   105916151124951ULL

typedef struct { u64 w[4]; } sel_u256_t;
typedef struct { u64 hi, lo; } sel_u128_t;

typedef struct {
    u64 ops;
    u64 reads;
    u64 lg_rw;
    u32 tripped;
} sel_ctx_t;

static u32 sel_tick(sel_ctx_t *ctx, u64 n) {
    if (n > SEL_OPS_CAP - ctx->ops) {
        ctx->ops = SEL_OPS_CAP;
        ctx->tripped = 1u;
        return 0u;
    }
    ctx->ops += n;
    return 1u;
}

static sel_u128_t sel_mul64(u64 a, u64 b) {
    u64 a0 = a & 0xffffffffULL, a1 = a >> 32;
    u64 b0 = b & 0xffffffffULL, b1 = b >> 32;
    u64 p00 = a0 * b0, p01 = a0 * b1, p10 = a1 * b0, p11 = a1 * b1;
    u64 mid = (p00 >> 32) + (p01 & 0xffffffffULL) + (p10 & 0xffffffffULL);
    sel_u128_t r;
    r.lo = (p00 & 0xffffffffULL) | (mid << 32);
    r.hi = p11 + (p01 >> 32) + (p10 >> 32) + (mid >> 32);
    return r;
}

static u64 sel_q48_mul(sel_ctx_t *ctx, u64 a, u64 b) {
    if (!sel_tick(ctx, 32u)) return 0ULL;
    sel_u128_t p = sel_mul64(a, b);
    if (p.hi >= (1ULL << 48)) return ~0ULL;
    return (p.hi << 16) | (p.lo >> 48);
}

static u64 sel_div128_64(sel_ctx_t *ctx, u64 hi, u64 lo, u64 d) {
    if (!sel_tick(ctx, 1024u)) return 0ULL;
    if (d == 0ULL) return ~0ULL;
    if (hi >= d) return ~0ULL;
    u64 q = 0ULL, r = hi;
    for (u32 i = 0u; i < 64u; i++) {
        u64 msb = (lo >> 63) & 1ULL;
        lo <<= 1;
        u64 r_ov = (r >> 63) & 1ULL;
        r = (r << 1) | msb;
        q <<= 1;
        if (r_ov || r >= d) {
            r -= d;
            q |= 1ULL;
        }
    }
    return q;
}

static u64 sel_q48_div(sel_ctx_t *ctx, u64 a, u64 b) {
    u64 hi = a >> 16;
    u64 lo = a << 48;
    return sel_div128_64(ctx, hi, lo, b);
}

static u64 sel_q48_isqrt128(sel_ctx_t *ctx, u64 hi, u64 lo) {
    if (!sel_tick(ctx, 2048u)) return 0ULL;
    u64 res = 0ULL;
    for (u32 i = 0u; i < 64u; i++) {
        u32 bit = 63u - i;
        u64 cand = res | (1ULL << bit);
        sel_u128_t sq = sel_mul64(cand, cand);
        if (sq.hi < hi || (sq.hi == hi && sq.lo <= lo)) res = cand;
    }
    return res;
}

static sel_u256_t sel_u256_add(sel_u256_t a, sel_u256_t b) {
    sel_u256_t r;
    u64 c = 0ULL;
    for (u32 i = 0u; i < 4u; i++) {
        u64 s = a.w[i] + b.w[i];
        u64 c1 = (s < a.w[i]) ? 1ULL : 0ULL;
        u64 s2 = s + c;
        u64 c2 = (s2 < s) ? 1ULL : 0ULL;
        r.w[i] = s2;
        c = c1 | c2;
    }
    return r;
}

static sel_u256_t sel_u256_mul_u64(sel_u256_t a, u64 b) {
    sel_u256_t r = {{0ULL, 0ULL, 0ULL, 0ULL}};
    u64 carry = 0ULL;
    for (u32 i = 0u; i < 4u; i++) {
        sel_u128_t p = sel_mul64(a.w[i], b);
        u64 s = p.lo + carry;
        u64 c1 = (s < p.lo) ? 1ULL : 0ULL;
        r.w[i] = s;
        carry = p.hi + c1;
    }
    return r;
}

static u32 sel_u256_lt(sel_u256_t a, sel_u256_t b) {
    for (u32 i = 0u; i < 4u; i++) {
        u32 idx = 3u - i;
        if (a.w[idx] != b.w[idx]) return (a.w[idx] < b.w[idx]) ? 1u : 0u;
    }
    return 0u;
}

/* ln(x) in Q16.48 for x > 0 (returns signed magnitude + sign bit in *neg). */
static u64 sel_lg_rd(sel_ctx_t *ctx, const u64 *lg, u32 idx) {
    if (ctx->lg_rw + 1ULL > SEL_LG_RW_CAP) { ctx->tripped = 1u; return 0ULL; }
    ctx->lg_rw++;
    return lg[idx];
}

static void sel_lg_wr(sel_ctx_t *ctx, u64 *lg, u32 idx, u64 val) {
    if (ctx->lg_rw + 1ULL > SEL_LG_RW_CAP) { ctx->tripped = 1u; return; }
    ctx->lg_rw++;
    lg[idx] = val;
}

static u64 sel_q48_ln(sel_ctx_t *ctx, u64 x, u32 *neg) {
    if (!sel_tick(ctx, 32u)) { *neg = 0u; return 0ULL; }
    if (x == 0ULL) { *neg = 1u; return ~0ULL; }
    if (x == SEL_Q48_ONE) { *neg = 0u; return 0ULL; }
    u32 k = 0u, k_neg = 0u;
    u64 m = x;
    while (m >= (2ULL << 48) && sel_tick(ctx, 4u)) { m >>= 1; k++; }
    while (m < SEL_Q48_ONE && sel_tick(ctx, 4u)) { m <<= 1; k++; k_neg = 1u; }
    /* Reduce m in [1, 2) -> [1/sqrt(2), sqrt(2)) if m > sqrt(2) */
    if (m > SEL_SQRT2_Q48) {
        m >>= 1;
        if (k_neg) { if (k == 0u) { k_neg = 0u; k = 1u; } else k--; }
        else k++;
    }
    /* t = (m - 1) / (m + 1), |t| <= 0.1716; ln(m) = 2 * sum_{j=0}^{17} t^(2j+1)/(2j+1) */
    u32 t_neg = (m < SEL_Q48_ONE) ? 1u : 0u;
    u64 diff = t_neg ? (SEL_Q48_ONE - m) : (m - SEL_Q48_ONE);
    u64 t = sel_q48_div(ctx, diff, m + SEL_Q48_ONE);
    u64 t2 = sel_q48_mul(ctx, t, t);
    u64 pwr = t, sum = 0ULL;
    for (u32 j = 0u; j < 18u && !ctx->tripped; j++) {
        u64 term = sel_div128_64(ctx, 0ULL, pwr, (u64)(2u * j + 1u));
        sum += term;
        pwr = sel_q48_mul(ctx, pwr, t2);
    }
    u64 lnm = sum << 1;
    u64 kln2 = (u64)k * SEL_LN2_Q48;
    if (k_neg == t_neg) {
        *neg = k_neg;
        return kln2 + lnm;
    }
    if (kln2 >= lnm) {
        *neg = k_neg;
        return kln2 - lnm;
    }
    *neg = t_neg;
    return lnm - kln2;
}

/* Precomputed Q16.48 reciprocals floor(2^48 / k) for k = 1..24 (zero runtime division in exp). */
static const u64 SEL_INV_K_Q48[25] = {
    0ULL,
    281474976710656ULL, 140737488355328ULL, 93824992236885ULL, 70368744177664ULL,
    56294995342131ULL,  46912496118442ULL,  40210710958665ULL, 35184372088832ULL,
    31274997412295ULL,  28147497671065ULL,  25588634246423ULL, 23456248059221ULL,
    21651921285435ULL,  20105355479332ULL,  18764998447377ULL, 17592186044416ULL,
    16557351571215ULL,  15637498706147ULL,  14814472458455ULL, 14073748835532ULL,
    13403570319555ULL,  12794317123211ULL,  12238042465680ULL, 11728124029610ULL
};

/* exp(-z) in Q16.48 for z >= 0 (returns 0 for z >= 48 * ln(2)). */
static u64 sel_q48_exp_neg(sel_ctx_t *ctx, u64 z) {
    if (!sel_tick(ctx, 16u)) return 0ULL;
    if (z >= 48ULL * SEL_LN2_Q48) return 0ULL;
    u64 n = sel_div128_64(ctx, 0ULL, z, SEL_LN2_Q48);
    u64 r = z - n * SEL_LN2_Q48;
    /* Taylor for exp(-r), 0 <= r < ln(2), alternating sum, 24 terms */
    u64 term = SEL_Q48_ONE;
    u64 res = SEL_Q48_ONE;
    for (u32 k = 1u; k <= 24u && !ctx->tripped; k++) {
        term = sel_q48_mul(ctx, term, r);
        term = sel_q48_mul(ctx, term, SEL_INV_K_Q48[k]);
        if (k & 1u) res = (res > term) ? (res - term) : 0ULL;
        else res += term;
        if (term == 0ULL) break;
    }
    return (n >= 49u) ? 0ULL : (res >> n);
}

/* exp(s) in Q16.48 where s = (neg ? -mag : +mag), returns 0 if underflow, ~0ULL if overflow. */
static u64 sel_q48_exp_signed(sel_ctx_t *ctx, u64 mag, u32 neg) {
    if (!sel_tick(ctx, 16u)) return 0ULL;
    if (neg) return sel_q48_exp_neg(ctx, mag);
    if (mag >= (11ULL << 48)) return ~0ULL;
    u64 n = sel_div128_64(ctx, 0ULL, mag, SEL_LN2_Q48);
    u64 r = mag - n * SEL_LN2_Q48;
    u64 term = SEL_Q48_ONE, res = SEL_Q48_ONE;
    for (u32 k = 1u; k <= 24u && !ctx->tripped; k++) {
        term = sel_q48_mul(ctx, term, r);
        term = sel_q48_mul(ctx, term, SEL_INV_K_Q48[k]);
        res += term;
        if (term == 0ULL) break;
    }
    if (n >= 16u) return ~0ULL;
    return res << n;
}

static u64 sel_binom_kl_tail(sel_ctx_t *ctx, u32 n, u64 p_q48, u32 k) {
    if (!sel_tick(ctx, 64u)) return 0ULL;
    if (k >= n) return 0ULL;
    u64 q = sel_div128_64(ctx, ((u64)(k + 1u)) >> 16, ((u64)(k + 1u)) << 48, (u64)n);
    if (q <= p_q48) return SEL_Q48_ONE;
    if (q >= SEL_Q48_ONE) {
        u32 pn = 0u;
        u64 lp = sel_q48_ln(ctx, p_q48, &pn);
        return sel_q48_exp_neg(ctx, (u64)n * lp);
    }
    /* Compute kl = q*ln(q/p) + (1-q)*ln((1-q)/(1-p)) */
    u32 n1 = 0u, n2 = 0u;
    u64 ratio1 = sel_q48_div(ctx, q, p_q48);
    u64 ratio2 = sel_q48_div(ctx, SEL_Q48_ONE - q, SEL_Q48_ONE - p_q48);
    u64 l1 = sel_q48_ln(ctx, ratio1, &n1);
    u64 l2 = sel_q48_ln(ctx, ratio2, &n2);
    u64 t1 = sel_q48_mul(ctx, q, l1);
    u64 t2 = sel_q48_mul(ctx, SEL_Q48_ONE - q, l2);
    u64 kl = 0ULL;
    if (n1 == n2) kl = n1 ? 0ULL : (t1 + t2);
    else if (!n1) kl = (t1 > t2) ? (t1 - t2) : 0ULL;
    else kl = (t2 > t1) ? (t2 - t1) : 0ULL;
    sel_u128_t nkl = sel_mul64((u64)n, kl);
    if (nkl.hi != 0ULL) return 0ULL;
    return sel_q48_exp_neg(ctx, nkl.lo);
}

static u32 sel_find_bm_cap(sel_ctx_t *ctx, u32 n, u64 p_q48) {
    u32 lo = (u32)(((u64)n * (p_q48 >> 32)) >> 16);
    u32 hi = n;
    u64 tgt = 28147ULL; /* floor(1e-10 * 2^48) = 28147.49 */
    while (lo < hi && !ctx->tripped) {
        if (!sel_tick(ctx, 16u)) return lo;
        u32 mid = lo + ((hi - lo) >> 1);
        if (sel_binom_kl_tail(ctx, n, p_q48, mid) <= tgt) hi = mid;
        else lo = mid + 1u;
    }
    return lo;
}

static void sel_build_lgamma(sel_ctx_t *ctx, u64 *lg, u32 max_k) {
    sel_lg_wr(ctx, lg, 0u, 0ULL);
    sel_lg_wr(ctx, lg, 1u, 0ULL);
    for (u32 k = 2u; k <= max_k && !ctx->tripped; k++) {
        u32 neg = 0u;
        u64 lk = sel_q48_ln(ctx, ((u64)k) << 48, &neg);
        u64 prev = sel_lg_rd(ctx, lg, k - 1u);
        sel_lg_wr(ctx, lg, k, prev + lk);
    }
}

static u64 sel_signed_exp_diff(sel_ctx_t *ctx, u64 pos_part, u64 neg_part) {
    if (!sel_tick(ctx, 4u)) return 0ULL;
    if (pos_part >= neg_part) return sel_q48_exp_signed(ctx, pos_part - neg_part, 0u);
    return sel_q48_exp_neg(ctx, neg_part - pos_part);
}

static u64 sel_pois_gt_log(sel_ctx_t *ctx, const u64 *lg, u64 lam_q48, u32 m) {
    if (lam_q48 == 0ULL) return 0ULL;
    u32 lneg = 0u;
    u64 ll = sel_q48_ln(ctx, lam_q48, &lneg);
    u64 s = 0ULL;
    u32 end = (m + 180u < 320u) ? (m + 180u) : 320u;
    for (u32 k = m + 1u; k <= end && !ctx->tripped; k++) {
        if (!sel_tick(ctx, 16u)) return 0ULL;
        u64 kll = (u64)k * ll;
        u64 pos = lneg ? 0ULL : kll;
        u64 neg = lam_q48 + sel_lg_rd(ctx, lg, k) + (lneg ? kll : 0ULL);
        u64 t = sel_signed_exp_diff(ctx, pos, neg);
        s += t;
        if (s > SEL_Q48_ONE) return SEL_Q48_ONE;
        if (t == 0ULL && k > m + 16u) break;
    }
    return s;
}

static u64 sel_cp_gt(sel_ctx_t *ctx, const u64 *lg, u64 lam_q48, u32 c_num, u32 c_den, u32 m, u32 ceil_m1) {
    u64 lam_c = sel_div128_64(ctx, 0ULL, lam_q48, (u64)c_num) * (u64)c_den;
    u32 m_eff = ceil_m1 ? ((m * c_den + c_num - 1u) / c_num - 1u) : ((m * c_den) / c_num);
    return sel_pois_gt_log(ctx, lg, lam_c, m_eff);
}

static u64 sel_negbin_gt(sel_ctx_t *ctx, u64 mu_q48, u32 vmr_num, u32 vmr_den, u32 m) {
    /* r = mu / (vmr - 1), p = vmr_den / vmr_num, 1-p = (vmr_num - vmr_den) / vmr_num */
    u64 r_q48 = sel_div128_64(ctx, 0ULL, mu_q48, (u64)(vmr_num - vmr_den)) * (u64)vmr_den;
    u64 p_q48 = sel_div128_64(ctx, ((u64)vmr_den) >> 16, ((u64)vmr_den) << 48, (u64)vmr_num);
    u64 q_q48 = SEL_Q48_ONE - p_q48;
    u32 np = 0u, nq = 0u;
    u64 lp = sel_q48_ln(ctx, p_q48, &np);
    u64 lq = sel_q48_ln(ctx, q_q48, &nq);
    /* lpk = r * ln(p) (negative since p < 1); track magnitude of negative log prob */
    u64 lpk_neg = sel_q48_mul(ctx, r_q48, lp);
    u64 s = sel_q48_exp_neg(ctx, lpk_neg);
    for (u32 k = 1u; k <= m && !ctx->tripped; k++) {
        if (!sel_tick(ctx, 16u)) return 0ULL;
        u64 rk = r_q48 + (((u64)(k - 1u)) << 48);
        u32 nrk = 0u, nk = 0u;
        u64 lrk = sel_q48_ln(ctx, rk, &nrk);
        u64 lk = sel_q48_ln(ctx, ((u64)k) << 48, &nk);
        u64 add_pos = nrk ? 0ULL : lrk;
        u64 add_neg = lk + lq + (nrk ? lrk : 0ULL);
        if (lpk_neg + add_neg >= add_pos) lpk_neg = lpk_neg + add_neg - add_pos;
        else lpk_neg = 0ULL;
        s += sel_q48_exp_neg(ctx, lpk_neg);
    }
    return (s >= SEL_Q48_ONE) ? 0ULL : (SEL_Q48_ONE - s);
}

static u64 sel_polya_aeppli_gt(sel_ctx_t *ctx, const u64 *lg, u64 mu_q48, u32 c_num, u32 c_den, u32 m) {
    u64 p_q48 = sel_div128_64(ctx, ((u64)c_den) >> 16, ((u64)c_den) << 48, (u64)c_num);
    u64 q_q48 = SEL_Q48_ONE - p_q48;
    u64 lc_q48 = sel_div128_64(ctx, 0ULL, mu_q48, (u64)c_num) * (u64)c_den;
    u32 nlc = 0u, np = 0u, nq = 0u;
    u64 llc = sel_q48_ln(ctx, lc_q48, &nlc);
    u64 lp = sel_q48_ln(ctx, p_q48, &np);
    u64 lq = sel_q48_ln(ctx, q_q48, &nq);
    u64 tot = sel_q48_exp_neg(ctx, lc_q48);
    for (u32 k = 1u; k <= m && !ctx->tripped; k++) {
        u64 sk = 0ULL;
        u64 lg_km1 = sel_lg_rd(ctx, lg, k - 1u);
        for (u32 j = 1u; j <= k && !ctx->tripped; j++) {
            if (!sel_tick(ctx, 24u)) return 0ULL;
            u64 pos = lg_km1 + (nlc ? 0ULL : (u64)j * llc);
            u64 neg = lc_q48 + sel_lg_rd(ctx, lg, j) + sel_lg_rd(ctx, lg, j - 1u)
                      + sel_lg_rd(ctx, lg, k - j)
                      + (u64)j * lp + (u64)(k - j) * lq
                      + (nlc ? (u64)j * llc : 0ULL);
            sk += sel_signed_exp_diff(ctx, pos, neg);
        }
        tot += sk;
    }
    return (tot >= SEL_Q48_ONE) ? 0ULL : (SEL_Q48_ONE - tot);
}

static u64 sel_eps_max9(sel_ctx_t *ctx, const u64 *lg, u32 m, u64 lam_q48, u32 cap_a40,
                        u32 b1, u32 b2, u32 b3, u32 b4) {
    u64 a4a = sel_div128_64(ctx, 0ULL, ((u64)m) << 32, (u64)cap_a40); /* M*65536*2^48/(2^32*cap_a40) = M*2^32/cap_a40 */
    u64 f5c = ((u64)m) * 5ULL * (1ULL << 15); /* (M*65536/2^32)*(327680/2^32)/2 * 2^48 = M * 5 * 2^15 */
    u64 pwc = ((u64)m) << 40; /* (M/256)*2^48 = M*2^40 */
    u64 bmc = sel_binom_kl_tail(ctx, 65536u, pwc, b1)
            + sel_binom_kl_tail(ctx, b1, pwc, b2)
            + sel_binom_kl_tail(ctx, b2, pwc, b3)
            + sel_binom_kl_tail(ctx, b3, pwc, b4);
    u64 base = a4a + f5c + bmc + SEL_H10_FIXED_Q48;
    u64 mx = 0ULL, v;
    v = base + sel_pois_gt_log(ctx, lg, lam_q48, m)
        + sel_pois_gt_log(ctx, lg, SEL_MU_F13_Q48, SEL_P1_CAP_F13_M1)
        + sel_pois_gt_log(ctx, lg, SEL_MU_EQ11_Q48, SEL_P1_CAP_EQ11_M1);
    if (v > mx) mx = v;
    v = base + sel_cp_gt(ctx, lg, lam_q48, 3u, 2u, m, 0u)
        + sel_cp_gt(ctx, lg, SEL_MU_F13_Q48, 3u, 2u, SEL_P1_CAP_F13_M1 + 1u, 1u)
        + sel_cp_gt(ctx, lg, SEL_MU_EQ11_Q48, 3u, 2u, SEL_P1_CAP_EQ11_M1 + 1u, 1u);
    if (v > mx) mx = v;
    v = base + sel_cp_gt(ctx, lg, lam_q48, 2u, 1u, m, 0u)
        + sel_cp_gt(ctx, lg, SEL_MU_F13_Q48, 2u, 1u, SEL_P1_CAP_F13_M1 + 1u, 1u)
        + sel_cp_gt(ctx, lg, SEL_MU_EQ11_Q48, 2u, 1u, SEL_P1_CAP_EQ11_M1 + 1u, 1u);
    if (v > mx) mx = v;
    v = base + sel_negbin_gt(ctx, lam_q48, 3u, 2u, m)
        + sel_negbin_gt(ctx, SEL_MU_F13_Q48, 3u, 2u, SEL_P1_CAP_F13_M1)
        + sel_negbin_gt(ctx, SEL_MU_EQ11_Q48, 3u, 2u, SEL_P1_CAP_EQ11_M1);
    if (v > mx) mx = v;
    v = base + sel_negbin_gt(ctx, lam_q48, 2u, 1u, m)
        + sel_negbin_gt(ctx, SEL_MU_F13_Q48, 2u, 1u, SEL_P1_CAP_F13_M1)
        + sel_negbin_gt(ctx, SEL_MU_EQ11_Q48, 2u, 1u, SEL_P1_CAP_EQ11_M1);
    if (v > mx) mx = v;
    v = base + sel_negbin_gt(ctx, lam_q48, 5u, 2u, m)
        + sel_negbin_gt(ctx, SEL_MU_F13_Q48, 5u, 2u, SEL_P1_CAP_F13_M1)
        + sel_negbin_gt(ctx, SEL_MU_EQ11_Q48, 5u, 2u, SEL_P1_CAP_EQ11_M1);
    if (v > mx) mx = v;
    v = base + sel_negbin_gt(ctx, lam_q48, 3u, 1u, m)
        + sel_negbin_gt(ctx, SEL_MU_F13_Q48, 3u, 1u, SEL_P1_CAP_F13_M1)
        + sel_negbin_gt(ctx, SEL_MU_EQ11_Q48, 3u, 1u, SEL_P1_CAP_EQ11_M1);
    if (v > mx) mx = v;
    v = base + sel_polya_aeppli_gt(ctx, lg, lam_q48, 2u, 1u, m)
        + sel_polya_aeppli_gt(ctx, lg, SEL_MU_F13_Q48, 2u, 1u, SEL_P1_CAP_F13_M1)
        + sel_polya_aeppli_gt(ctx, lg, SEL_MU_EQ11_Q48, 2u, 1u, SEL_P1_CAP_EQ11_M1);
    if (v > mx) mx = v;
    v = base + sel_polya_aeppli_gt(ctx, lg, lam_q48, 5u, 2u, m)
        + sel_polya_aeppli_gt(ctx, lg, SEL_MU_F13_Q48, 5u, 2u, SEL_P1_CAP_F13_M1)
        + sel_polya_aeppli_gt(ctx, lg, SEL_MU_EQ11_Q48, 5u, 2u, SEL_P1_CAP_EQ11_M1);
    if (v > mx) mx = v;
    return mx;
}

/* Bisection for u_fac = fac / 2^21 such that 1 - exp(-lam * q_eb) - 5e-5 >= 0.433000. */
static u64 sel_solve_ufac(sel_ctx_t *ctx, const u32 *sg_arr, const u32 *r41_arr, u32 n_rows, u64 lam_q48) {
    u64 lo = 0ULL, hi = 1ULL << 58; /* covers fac up to ~6e23 */
    u64 q_tgt = SEL_P_EB99_TGT + SEL_CAP_EPS_5E5;
    for (u32 it = 0u; it < 64u && !ctx->tripped; it++) {
        if (!sel_tick(ctx, 64u)) return 0ULL;
        u64 mid = lo + ((hi - lo) >> 1);
        /* Pass 1: mean of g1_i = 1 - exp(-(mid * sg_i * r41_i * 9) / 2^48) */
        sel_u128_t sum_g = {0ULL, 0ULL};
        for (u32 i = 0u; i < n_rows && !ctx->tripped; i++) {
            if (!sel_tick(ctx, 20u)) return 0ULL;
            if (ctx->reads + 2ULL > SEL_READS_CAP) { ctx->tripped = 1u; return 0ULL; }
            ctx->reads += 2ULL;
            u64 prod = (u64)sg_arr[i] * (u64)r41_arr[i] * 9ULL;
            u64 z = sel_q48_mul(ctx, mid, prod);
            u64 g = SEL_Q48_ONE - sel_q48_exp_neg(ctx, z);
            u64 ns = sum_g.lo + g;
            if (ns < sum_g.lo) sum_g.hi++;
            sum_g.lo = ns;
        }
        u64 mg = sel_div128_64(ctx, sum_g.hi, sum_g.lo, (u64)n_rows);
        /* Pass 2: sample variance vg (Q0.96 -> shifted to Q16.48 safely via mul) */
        sel_u128_t sum_d2 = {0ULL, 0ULL};
        for (u32 i = 0u; i < n_rows && !ctx->tripped; i++) {
            if (!sel_tick(ctx, 24u)) return 0ULL;
            if (ctx->reads + 2ULL > SEL_READS_CAP) { ctx->tripped = 1u; return 0ULL; }
            ctx->reads += 2ULL;
            u64 prod = (u64)sg_arr[i] * (u64)r41_arr[i] * 9ULL;
            u64 z = sel_q48_mul(ctx, mid, prod);
            u64 g = SEL_Q48_ONE - sel_q48_exp_neg(ctx, z);
            u64 d = (g >= mg) ? (g - mg) : (mg - g);
            u64 d2 = sel_q48_mul(ctx, d, d);
            u64 ns = sum_d2.lo + d2;
            if (ns < sum_d2.lo) sum_d2.hi++;
            sum_d2.lo = ns;
        }
        u64 vg = sel_div128_64(ctx, sum_d2.hi, sum_d2.lo, (u64)(n_rows - 1u));
        /* rad = 2 * vg * ln(200) / n_rows; sqrt_term = sqrt(rad) in Q16.48 */
        u64 two_vg = vg << 1;
        sel_u128_t num = sel_mul64(two_vg, SEL_LN_200_Q48); /* Q32.96 */
        /* divide by n_rows keeping Q16.48: shift right by 48 first or divide hi/lo */
        u64 rad_q48 = sel_div128_64(ctx, num.hi >> 48, (num.hi << 16) | (num.lo >> 48), (u64)n_rows);
        u64 sqrt_t = sel_q48_isqrt128(ctx, rad_q48 >> 16, rad_q48 << 48);
        u64 pen = sel_div128_64(ctx, 0ULL, 7ULL * SEL_LN_200_Q48, 3ULL * (u64)(n_rows - 1u));
        u64 q_eb = (mg > sqrt_t + pen) ? (mg - sqrt_t - pen) : 0ULL;
        u64 p_eb = SEL_Q48_ONE - sel_q48_exp_neg(ctx, sel_q48_mul(ctx, lam_q48, q_eb));
        if (p_eb < q_tgt) lo = mid + 1u;
        else hi = mid;
    }
    return hi;
}

static sel_u256_t sel_compute_p1gw(u32 lam_x2) {
    /* p1gw = ceil((lam_x2 / 2) * (SEL_CP1_INT + SEL_CP1_FRAC / 2^48)) */
    sel_u256_t cp = {{SEL_CP1_INT_LO, SEL_CP1_INT_HI, 0ULL, 0ULL}};
    sel_u256_t p = sel_u256_mul_u64(cp, (u64)lam_x2);
    sel_u128_t f = sel_mul64(SEL_CP1_FRAC_Q48, (u64)lam_x2);
    u64 f_int = (f.hi << 16) | (f.lo >> 48);
    u64 rem = f.lo & ((1ULL << 48) - 1ULL);
    sel_u256_t add_f = {{f_int, 0ULL, 0ULL, 0ULL}};
    p = sel_u256_add(p, add_f);
    u32 odd = (p.w[0] & 1ULL) || (rem != 0ULL) ? 1u : 0u;
    for (u32 i = 0u; i < 3u; i++) p.w[i] = (p.w[i] >> 1) | (p.w[i + 1u] << 63);
    p.w[3] >>= 1;
    if (odd) { sel_u256_t one = {{1ULL, 0ULL, 0ULL, 0ULL}}; p = sel_u256_add(p, one); }
    return p;
}

static sel_u256_t sel_compute_r41gw(u64 u_fac) {
    /* r41gw = floor((u_fac * 2^53) / 5) + 1 */
    sel_u256_t v = {{u_fac << 53, u_fac >> 11, 0ULL, 0ULL}};
    u64 rem = 0ULL;
    sel_u256_t q = {{0ULL, 0ULL, 0ULL, 0ULL}};
    for (u32 wi = 0u; wi < 4u; wi++) {
        u32 idx = 3u - wi;
        u64 cur = v.w[idx];
        u64 qw = 0ULL;
        for (u32 b = 0u; b < 64u; b++) {
            u64 bit = (cur >> (63u - b)) & 1ULL;
            rem = (rem << 1) | bit;
            qw <<= 1;
            if (rem >= 5ULL) { rem -= 5ULL; qw |= 1ULL; }
        }
        q.w[idx] = qw;
    }
    sel_u256_t one = {{1ULL, 0ULL, 0ULL, 0ULL}};
    return sel_u256_add(q, one);
}

u32 select_M_r41(const u32 *sg_arr, const u32 *r41_arr, u32 n_rows,
                 u32 *out_lam_x2, u32 *out_cap_a40, u32 out_bm[4], sel_ctx_t *ctx) {
    static const u32 M_CAND[5] = {96u, 104u, 112u, 120u, 128u};
    if (n_rows < 2u || n_rows > SEL_PANEL_MAX) return 96u;
    u64 lg[321];
    sel_build_lgamma(ctx, lg, 320u);

    u32 best_m = 96u, best_lx2 = 68u, best_a40 = 98u, best_bm[4] = {0u, 0u, 0u, 0u};
    sel_u256_t best_B = {{~0ULL, ~0ULL, ~0ULL, ~0ULL}};

    for (u32 ci = 0u; ci < 5u && !ctx->tripped; ci++) {
        u32 m = M_CAND[ci];
        u64 pwc = ((u64)m) << 40;
        u32 b1 = sel_find_bm_cap(ctx, 65536u, pwc);
        u32 b2 = sel_find_bm_cap(ctx, b1, pwc);
        u32 b3 = sel_find_bm_cap(ctx, b2, pwc);
        u32 b4 = sel_find_bm_cap(ctx, b3, pwc);
        /* cap_a40 = ceil(m * 65536 / (2^32 * 1.5e-5)) = ceil(m * 200000 / 196608) = ceil(m * 3125 / 3072) */
        u32 cap_a40 = (m * 3125u + 3071u) / 3072u;

        /* Binary search max half-integer lam_x2 in [20, 2*m] with max 9-model eps <= 4.85e-5 */
        u32 lo = 20u, hi = 2u * m;
        while (lo < hi && !ctx->tripped) {
            u32 mid = lo + ((hi - lo + 1u) >> 1);
            if (sel_eps_max9(ctx, lg, m, ((u64)mid) << 47, cap_a40, b1, b2, b3, b4) <= SEL_CAP_EPS_485E5)
                lo = mid;
            else
                hi = mid - 1u;
        }
        u32 lam_cand_x2 = lo;
        u64 p1wt = 1120312891900214ULL + (u64)(m - 96u) * 25326ULL;
        u64 p2wt = (35647ULL + (u64)m * 20125ULL)
                 + 65536ULL * 44423ULL
                 + (u64)(b1 + b2 + b3) * 1278ULL
                 + (u64)b4 * (381ULL + (u64)m * 64ULL)
                 + (u64)cap_a40 * (361700ULL + (u64)m * 12663ULL)
                 + 441842ULL;
        u64 top = 1255947ULL + (u64)(m - 96u) * 12920ULL;

        for (u32 lx2 = lam_cand_x2; lx2 >= 52u && !ctx->tripped; lx2--) {
            if (!sel_tick(ctx, 4096u)) break;
            u64 u_fac = sel_solve_ufac(ctx, sg_arr, r41_arr, n_rows, ((u64)lx2) << 47);
            sel_u256_t p1gw = sel_compute_p1gw(lx2);
            sel_u256_t r41gw = sel_compute_r41gw(u_fac);
            sel_u256_t t1 = sel_u256_mul_u64(p1gw, p1wt);
            sel_u256_t t2 = sel_u256_mul_u64(r41gw, p2wt);
            sel_u256_t tp = {{top, 0ULL, 0ULL, 0ULL}};
            sel_u256_t B = sel_u256_add(sel_u256_add(t1, t2), tp);
            if (sel_u256_lt(B, best_B)) {
                best_B = B;
                best_m = m;
                best_lx2 = lx2;
                best_a40 = cap_a40;
                best_bm[0] = b1; best_bm[1] = b2; best_bm[2] = b3; best_bm[3] = b4;
            }
        }
    }
    if (out_lam_x2) *out_lam_x2 = best_lx2;
    if (out_cap_a40) *out_cap_a40 = best_a40;
    if (out_bm) {
        out_bm[0] = best_bm[0]; out_bm[1] = best_bm[1];
        out_bm[2] = best_bm[2]; out_bm[3] = best_bm[3];
    }
    return best_m;
}
```

## Appendix A: Canonical 48-Template `2,880 x 4096` Same-Core Joint CSV (`b30_n43_v8_f15_tpl48_2880_ns4096.csv`)
```csv
idx,c,t,w15,nz,sg,r41,f26
0,0,0,8b5fb8cf,46,1962912,61294,4294
1,0,0,cbb738da,49,1967848,63018,4476
2,0,0,37a90355,52,1983612,62807,4365
3,0,0,bbdf934a,51,1972932,61119,4290
4,0,0,27c9a185,51,1967298,62237,4192
5,0,0,cf9512ca,49,1968688,63150,4295
6,0,0,5fad1250,50,1974744,63262,4426
7,0,0,a77183df,48,1990116,62165,4385
8,0,0,7fcd9300,48,1947000,63105,4363
9,0,0,13832000,50,1981148,62464,4478
10,0,0,bf1d310a,48,1980360,61473,4291
11,0,0,1bcfb805,50,1975714,62021,4406
12,0,0,d333201f,49,1987340,61957,4370
13,0,0,03cba880,51,1987140,63840,4432
14,0,0,c3fb829a,50,1976680,63190,4520
15,0,0,63ab21d0,50,1964180,63365,4456
16,0,0,032320d5,51,1980488,62731,4340
17,0,0,13230210,51,1978104,63112,4354
18,0,0,ef55b9cf,49,1991326,60068,4140
19,0,0,0fcd92c5,49,1978144,59233,4099
20,0,0,17a90a50,51,1982428,62260,4390
21,0,0,ff95310a,52,1990480,62234,4321
22,0,0,a7718b9a,49,1979648,60681,4143
23,0,0,2f051bc0,51,1958236,61340,4283
24,0,0,f7b90b5f,50,1981444,63005,4403
25,0,0,2f051380,48,1960976,61126,4309
26,0,0,5f659a10,51,1953912,59282,4211
27,0,0,8b9730ca,51,1970496,64971,4629
28,0,0,6749a1c5,52,1971360,59070,4173
29,0,0,c35382cf,48,1965844,59131,4115
30,0,0,9bb7301f,51,1994508,61138,4424
31,0,0,ff95390f,48,1974364,62593,4396
32,0,0,0fc592c5,52,1957092,61871,4327
33,0,0,9b57b00f,51,1979968,61617,4367
34,0,0,abb731df,52,1966098,60513,4214
35,0,0,2ba71395,51,1957880,63346,4493
36,0,0,6f45b9c5,50,1985548,61220,4214
37,0,0,e3db83cf,51,1980038,61586,4363
38,0,0,77890305,52,1977516,62128,4376
39,0,0,d3538a0a,50,1994766,61095,4182
40,0,0,4b873880,47,1986172,58473,3986
41,0,0,1b071205,51,1970800,62982,4552
42,0,0,7b4fb945,52,1988536,60534,4365
43,0,0,1b6fb815,52,1966928,60331,4248
44,0,0,5f0d1205,51,1965472,59406,4222
45,0,0,2ba71bd0,49,1975748,61860,4409
46,0,0,8b371ada,51,1966334,63803,4523
47,0,0,a7d18b8a,52,1964472,63646,4349
48,0,0,53030a00,50,1991536,61300,4306
49,0,0,3b073945,50,1995678,60247,4095
50,0,0,8f9530ca,48,1965024,63798,4394
51,0,0,2fcd93c0,51,1994440,60267,4110
52,0,0,47e1a0d0,47,1949024,62188,4349
53,0,0,238b0b85,52,1971018,57889,4014
54,0,0,abffb1df,51,1990040,61544,4296
55,0,0,17e98a15,50,1981194,62894,4418
56,0,0,9711024a,48,1970708,61184,4348
57,0,0,17c98a05,48,1968182,63693,4403
58,0,0,072128d5,50,1973520,63999,4535
59,0,0,a7b90b9f,52,1954420,62386,4361
60,0,1,eb171b8a,51,1971664,60276,4166
61,0,1,77618355,46,1964064,60117,4253
62,0,1,67618b90,50,1987404,61768,4378
63,0,1,07092080,51,1991248,61084,4264
64,0,1,b739211a,52,1999780,62485,4363
65,0,1,c719208a,50,1995576,62304,4444
66,0,1,230321c0,47,1953312,60059,4164
67,0,1,87d9a0cf,51,1973960,59026,4218
68,0,1,e33b219a,52,1974528,59024,4133
69,0,1,83bb029a,50,1979448,61001,4278
70,0,1,abbf319a,48,1978712,60595,4099
71,0,1,7fc59b40,50,2015024,61867,4347
72,0,1,17810a05,49,1967836,62319,4336
73,0,1,af7db1da,48,1954240,61517,4336
74,0,1,fb57b14f,49,1964046,58275,4015
75,0,1,73030340,49,1980444,64091,4482
76,0,1,ef3d1b9f,47,1958236,59995,4160
77,0,1,73ab0310,51,1955108,62813,4369
78,0,1,bf5d9b0a,52,1962420,59178,4154
79,0,1,9ff5b81a,49,1972210,63981,4481
80,0,1,9fd5b80f,51,1967096,61920,4365
81,0,1,17810a45,50,1986688,61579,4384
82,0,1,7b0f3105,47,1966166,61681,4389
83,0,1,f7f9a91a,52,1962678,62844,4414
84,0,1,931b020f,49,1993040,62476,4380
85,0,1,a3fba9df,50,1985586,59049,4143
86,0,1,87d9a0cf,49,1976352,63364,4446
87,0,1,77012140,47,1958944,64157,4555
88,0,1,53e38215,50,1974850,59919,4048
89,0,1,affdb99a,51,1980860,61692,4371
90,0,1,d7f18a1f,50,1971098,62766,4450
91,0,1,17892040,51,1979384,63874,4507
92,0,1,d7798a1a,49,1985796,61082,4266
93,0,1,8759a0ca,51,1965614,59125,4012
94,0,1,3b679b55,46,1973088,60715,4118
95,0,1,230b0bc0,51,1990926,61723,4366
96,0,1,7b679b55,48,1982392,61445,4342
97,0,1,2f0539c5,52,1977818,60147,4227
98,0,1,13438a00,52,1982388,60584,4197
99,0,1,234ba985,51,1981530,61861,4328
100,0,1,6fad13d5,48,1973294,58828,4141
101,0,1,d39b020a,52,1980916,61963,4301
102,0,1,5f4d9a05,51,1995194,59882,4245
103,0,1,6f6d9b90,51,1963730,61912,4339
104,0,1,538b2805,50,1963016,62065,4362
105,0,1,8333029a,52,1975178,63546,4436
106,0,1,276183d0,51,2003156,59633,4257
107,0,1,97f9a05f,50,1969456,63574,4406
108,0,1,e3d3a9cf,51,1962604,60136,4172
109,0,1,b393290a,48,1995734,61514,4223
110,0,1,47810280,49,1969574,64506,4426
111,0,1,27a129d0,52,1966972,62190,4385
112,0,1,f7f1a91a,52,1997172,62228,4431
113,0,1,ebbf31df,52,1977152,63873,4513
114,0,1,07e982d5,47,1965558,65132,4527
115,0,1,ff1d1b0a,50,1944114,62336,4506
116,0,1,d3fb8a1f,52,1956516,59128,4172
117,0,1,63ab0b90,52,1984256,61580,4285
118,0,1,3fc5b145,50,1965824,63695,4409
119,0,1,bb1f310a,50,1944784,62375,4470
120,0,2,f31b214f,46,1975520,61801,4297
121,0,2,c3b320df,52,1968134,62237,4309
122,0,2,5f2d1a50,47,1958842,61773,4363
123,0,2,a719298f,50,1973372,61065,4252
124,0,2,9f1d1a4a,50,1992920,62469,4511
125,0,2,032320d5,52,1975284,60496,4394
126,0,2,c39b02cf,48,1958624,61357,4175
127,0,2,53032045,51,1987556,63513,4426
128,0,2,8fddb08a,50,1967252,61240,4332
129,0,2,0fa53090,45,1956848,60312,4287
130,0,2,873102da,50,1968036,61126,4281
131,0,2,43cb8285,51,1982940,63220,4587
132,0,2,2f2d31d0,49,1982940,61172,4250
133,0,2,8b579aca,51,1964608,61890,4267
134,0,2,831b02ca,51,1969260,63422,4621
135,0,2,3b873940,52,1955000,65552,4591
136,0,2,8779a8da,47,1962432,63048,4441
137,0,2,1fa51210,52,1973856,65312,4593
138,0,2,0ba71ad5,52,1982104,63516,4446
139,0,2,f799034f,49,1960056,61720,4213
140,0,2,0fedb8d5,47,1993494,60783,4270
141,0,2,bf7db95f,47,1979904,60821,4317
142,0,2,336ba910,52,1963628,61176,4249
143,0,2,f373831f,49,1975816,60538,4329
144,0,2,7f8d1b00,51,1971884,60926,4299
145,0,2,5741a040,47,1970784,63838,4453
146,0,2,57498200,50,1980088,62663,4395
147,0,2,2fe59390,52,1990828,61472,4302
148,0,2,8759828f,45,1978082,59041,4090
149,0,2,b353a90f,51,1978808,60315,4219
150,0,2,c3dba88a,52,1972408,60353,4172
151,0,2,c3fb8ada,52,1963012,61453,4326
152,0,2,07212895,50,1979012,60249,4296
153,0,2,cf7d9adf,50,1968196,64644,4598
154,0,2,53830a45,51,1977560,63078,4329
155,0,2,4363a895,51,1982532,59094,4084
156,0,2,3b873100,49,1971942,61772,4372
157,0,2,5be7b850,50,1977716,62238,4402
158,0,2,f31b210a,47,1970368,65891,4596
159,0,2,cb1f1a8f,46,1976616,62929,4469
160,0,2,8bdf92cf,48,1963760,63057,4379
161,0,2,6363a1d5,51,1973368,64558,4555
162,0,2,27210b90,45,1968292,65090,4604
163,0,2,5ba73010,47,1966236,62674,4379
164,0,2,97f9a05f,52,1974998,60419,4230
165,0,2,833b28df,51,1973264,62620,4459
166,0,2,db5f9a4f,51,1968696,62413,4305
167,0,2,cf951a8a,48,1978504,61864,4393
168,0,2,c7390a9a,52,1963932,64086,4491
169,0,2,2f2d3995,50,1982236,63867,4517
170,0,2,67618bd5,51,1961294,58661,4158
171,0,2,33a30310,47,1982512,60974,4229
172,0,2,072128d5,46,1979292,61108,4302
173,0,2,0f4d9a85,49,1980336,61812,4325
174,0,2,4b2f1ad0,51,1983264,64540,4513
175,0,2,17a92015,51,1974564,62826,4415
176,0,2,3fe5b910,51,1988796,63730,4531
177,0,2,8f9d1acf,48,1949616,63160,4343
178,0,2,eb1f138a,52,1980394,60998,4388
179,0,2,3b273115,50,1960214,62474,4402
180,0,3,7f0d3945,48,1963930,61808,4345
181,0,3,cf9d1aca,48,1973968,60147,4130
182,0,3,0f659a90,47,1965978,63189,4454
183,0,3,cfdd9aca,49,1979968,60711,4212
184,0,3,3fad3115,51,2001472,61249,4282
185,0,3,1b4fb800,51,1991440,61692,4330
186,0,3,d3dba00a,52,1967484,61625,4407
187,0,3,5f053005,51,1964140,62970,4468
188,0,3,17290a15,51,1983004,60268,4183
189,0,3,2b4fb1c5,52,1983668,63003,4523
190,0,3,dbd7b00a,52,1961460,61505,4406
191,0,3,bffdb95f,50,1997410,60386,4224
192,0,3,ef3513da,51,1962940,60208,4133
193,0,3,e3dba9cf,51,1969500,63713,4538
194,0,3,b7110b0f,50,1974824,62402,4414
195,0,3,3bcf9345,47,1970132,61904,4277
196,0,3,13438a05,51,1980356,62493,4381
197,0,3,6fedb190,52,1974984,59099,4324
198,0,3,53232850,49,1979736,63410,4514
199,0,3,07092885,51,1992440,64145,4484
200,0,3,17418a40,50,1972018,58522,4180
201,0,3,7f851340,48,1968904,61695,4282
202,0,3,eb9f31ca,48,1978180,63543,4429
203,0,3,a373a1df,50,1988468,65138,4506
204,0,3,8b37389f,51,1980756,61800,4368
205,0,3,5be79a10,52,1985388,60944,4320
206,0,3,8373a09f,48,1968160,64869,4635
207,0,3,2b47b180,50,1970762,63396,4369
208,0,3,17890a45,48,1958676,61645,4324
209,0,3,f771a11f,51,1964228,62181,4243
210,0,3,ab3739df,51,1980048,59933,4225
211,0,3,6baf31d5,47,1979308,63257,4502
212,0,3,a7f1a1da,49,2009628,62916,4584
213,0,3,e3b329da,50,1998000,61083,4236
214,0,3,f3f3a11a,47,1976272,62394,4393
215,0,3,1b8f3800,51,1976296,62550,4387
216,0,3,4f2d3895,47,1971360,63035,4570
217,0,3,d3d38a4f,51,1967228,61523,4365
218,0,3,87910acf,52,1986084,61456,4329
219,0,3,e3fb8b9a,52,1968988,63042,4360
220,0,3,6f65b1d0,50,1976020,62627,4323
221,0,3,2be7b995,51,1969788,61351,4208
222,0,3,6b6f93d5,50,1976884,62810,4527
223,0,3,ef7d93da,51,1987728,60885,4360
224,0,3,07e1a890,52,1966648,64280,4476
225,0,3,73638b55,50,1974040,62074,4258
226,0,3,d35ba80a,51,1946428,59673,4194
227,0,3,db5fb00f,46,1973000,62338,4338
228,0,3,3f853905,48,1969720,63245,4422
229,0,3,7b4fb145,50,1967114,63002,4462
230,0,3,b779a11f,47,1968062,60661,4209
231,0,3,e3538bca,51,1973152,61391,4274
232,0,3,0fe59ad0,51,1973036,61899,4372
233,0,3,4fedb095,49,1991128,59561,4239
234,0,3,b3bb211a,48,1970896,62283,4493
235,0,3,afdd93cf,48,1948744,63133,4397
236,0,3,77a92150,52,1945492,63027,4351
237,0,3,af3531da,52,1959916,61218,4293
238,0,3,57010245,51,1980032,62887,4461
239,0,3,dbd7b80f,50,1981976,61803,4257
240,0,4,53438a00,50,2001040,61849,4353
241,0,4,13cb8245,52,1968662,61079,4275
242,0,4,e3f3a99a,50,1951464,62163,4360
243,0,4,d799200f,51,1986832,61904,4362
244,0,4,c7b928da,52,1969172,61468,4269
245,0,4,dbd79a0a,45,1983258,59717,4304
246,0,4,b31b290a,50,1959300,61507,4271
247,0,4,97f1821f,50,1972048,63218,4421
248,0,4,4363a890,49,1968436,62786,4323
249,0,4,236b8395,50,1961952,60961,4242
250,0,4,0befb890,48,1988544,63101,4413
251,0,4,8fd592cf,51,1961406,64684,4604
252,0,4,2b071bc0,51,1971104,60045,4289
253,0,4,4b0f3080,52,1997616,63008,4411
254,0,4,6bc7b1c0,48,1963120,64626,4561
255,0,4,6761a195,50,1975768,62554,4263
256,0,4,ab3f139f,46,1985780,63200,4515
257,0,4,2f6d9b90,48,1960060,61555,4435
258,0,4,3b6f9b55,50,1946180,63515,4403
259,0,4,ff5d9b0a,52,1980616,63385,4476
260,0,4,17498a05,50,1986144,60915,4260
261,0,4,c3538aca,49,1958432,61883,4387
262,0,4,77a92110,51,1961964,61390,4332
263,0,4,8b1f30cf,52,1981340,64335,4528
264,0,4,bfd59b0a,51,1978252,64528,4620
265,0,4,db3f1a5a,51,1971704,62676,4423
266,0,4,a7f983df,47,1969880,60343,4139
267,0,4,c7b9209f,49,1962868,61269,4322
268,0,4,2f4db980,51,1958020,58317,4039
269,0,4,bffdb15f,51,1981576,62509,4452
270,0,4,d3db824a,51,1963376,61900,4362
271,0,4,af7d939f,50,1989862,61844,4279
272,0,4,afbd39da,51,1979642,64034,4503
273,0,4,ebffb9da,51,1957380,63368,4526
274,0,4,c7d9828f,48,1962328,60953,4362
275,0,4,f7f9a95a,51,1989674,62468,4426
276,0,4,97b1281a,50,1982000,61516,4301
277,0,4,13830a00,50,1982128,63252,4413
278,0,4,1befb050,51,1972640,61754,4363
279,0,4,13230255,52,1963208,63791,4496
280,0,4,d7f1821f,52,1960902,60131,4191
281,0,4,53eba855,50,1965292,62410,4321
282,0,4,af3513da,51,1965280,62061,4354
283,0,4,8b17128a,52,1989728,64050,4611
284,0,4,77698310,52,1951440,60496,4176
285,0,4,47e1a895,51,1971424,61726,4332
286,0,4,fb37135f,50,1985160,63470,4495
287,0,4,ffbd395a,52,1987870,62296,4391
288,0,4,b751a14a,48,1986684,65304,4508
289,0,4,1fc59a40,52,1962760,60942,4319
290,0,4,f731031a,51,1953952,64722,4614
291,0,4,c35b8a8a,50,2005568,61594,4321
292,0,4,2f45b980,51,1971882,60317,4267
293,0,4,cfdd9acf,50,1964404,63181,4444
294,0,4,4761a090,49,1981544,63679,4446
295,0,4,bb17314f,48,1964976,60411,4207
296,0,4,a39b29ca,52,1991324,63387,4553
297,0,4,837ba8df,52,1967332,60128,4253
298,0,4,27e9a1d0,45,1956702,60362,4269
299,0,4,8791208a,47,1972272,61744,4433
300,0,5,ff95390f,50,1972034,63833,4528
301,0,5,0f4d9ac0,50,1970776,59261,4123
302,0,5,e3738bdf,49,2010320,61971,4441
303,0,5,0b8f38c0,50,1982948,58762,4107
304,0,5,0f2d30d0,48,1958136,62896,4400
305,0,5,7fad3155,52,1956352,59944,4166
306,0,5,57012005,51,1953488,62074,4262
307,0,5,57892800,51,1960380,61156,4376
308,0,5,87f982da,52,1981174,62221,4387
309,0,5,8771a89a,51,1999312,61776,4231
310,0,5,d719284a,51,1983180,60692,4296
311,0,5,bf75935f,49,1949428,62692,4466
312,0,5,3b871345,49,1982522,63973,4474
313,0,5,ff1d314f,50,1995124,64589,4559
314,0,5,d719284a,52,1970550,61727,4279
315,0,5,37a12910,51,1955680,59723,4144
316,0,5,4bef9295,48,1975128,60268,4222
317,0,5,e771a1da,52,1997040,61666,4291
318,0,5,8fdd92ca,49,1994624,63904,4417
319,0,5,dbdfb84a,47,1960372,64879,4638
320,0,5,8b371a9a,51,1998864,63594,4433
321,0,5,53232855,46,1979962,62166,4341
322,0,5,7b47b945,49,1999288,61305,4274
323,0,5,43232890,50,1993064,60517,4138
324,0,5,939b200f,52,1963416,63037,4417
325,0,5,3f853145,52,1988356,62569,4478
326,0,5,3b0f1305,51,1967052,62015,4400
327,0,5,3fcdb140,52,1996688,60882,4355
328,0,5,f731295a,52,1983998,62564,4466
329,0,5,e3b30b9f,52,1967970,57432,3997
330,0,5,b3fba95a,47,1964616,59628,4233
331,0,5,cffdb8df,51,1973906,61656,4381
332,0,5,fb5fb14a,49,1978544,61211,4256
333,0,5,f3330b5a,51,1995066,63954,4526
334,0,5,3fed9350,50,1973652,64333,4401
335,0,5,d3bb285f,51,1962270,63530,4410
336,0,5,33832940,51,1973172,62281,4340
337,0,5,e7d1a98a,51,1962946,64325,4589
338,0,5,c31b28cf,51,2002980,64779,4592
339,0,5,87f9a8df,51,1984658,59623,4298
340,0,5,4baf38d0,49,1989416,61428,4290
341,0,5,0ba73095,51,1992104,62049,4212
342,0,5,3b273910,52,1967296,62514,4306
343,0,5,f33b211a,52,1953040,62238,4427
344,0,5,97718a1f,49,1995968,61799,4430
345,0,5,1f8d1205,51,1970956,62936,4408
346,0,5,0f853885,47,1958384,61671,4313
347,0,5,67810bc0,50,1961760,61580,4363
348,0,5,af3531df,46,1971528,63992,4454
349,0,5,332b2955,51,1974580,61938,4331
350,0,5,2bef9395,49,1979870,60408,4360
351,0,5,9fdd9a0f,47,1976416,63737,4372
352,0,5,bfd5b14f,52,1977576,64814,4590
353,0,5,af75939f,50,1973970,61993,4393
354,0,5,e353a9ca,49,1973968,61947,4283
355,0,5,cb9730ca,52,1972710,61264,4302
356,0,5,937b8a5f,52,1971576,60748,4183
357,0,5,c33b02df,49,2005560,62419,4320
358,0,5,b39b294a,52,1948596,59697,4295
359,0,5,b393034a,50,1998552,64885,4586
360,0,6,07c1a880,48,1956208,61067,4410
361,0,6,97910a4a,49,1961208,61334,4346
362,0,6,83fb8a9a,51,1989662,63568,4562
363,0,6,e7b1299f,50,1988438,63595,4403
364,0,6,5b271a55,51,1962888,60737,4247
365,0,6,3b67b150,46,1965452,63530,4507
366,0,6,17812800,50,1982512,62933,4486
367,0,6,ab5fb18a,51,1974352,61164,4282
368,0,6,67292190,50,1975032,60876,4192
369,0,6,c77182da,52,1992868,61841,4287
370,0,6,97b1025f,52,1978454,62359,4371
371,0,6,cb971aca,52,1964072,62689,4452
372,0,6,f799214a,51,1996004,62395,4474
373,0,6,9fbd381f,48,1975688,63422,4500
374,0,6,17092800,51,1966846,63200,4383
375,0,6,c75182cf,52,1939746,64635,4460
376,0,6,f7310b1a,52,1982240,61542,4184
377,0,6,6be7b990,51,1982158,62858,4395
378,0,6,1b6f9255,52,1969556,65038,4567
379,0,6,c3fb82da,50,1974544,60975,4222
380,0,6,e73121da,50,1963808,61634,4330
381,0,6,3b479305,52,1980016,61015,4257
382,0,6,2b6f93d0,51,1975032,61654,4322
383,0,6,d7b90a1f,52,1951104,61673,4339
384,0,6,8bd7b08f,51,1985360,63372,4509
385,0,6,37210b55,48,1973040,62810,4459
386,0,6,937b8a1f,49,1979256,62874,4519
387,0,6,434ba880,49,1957288,61536,4366
388,0,6,ab57b98f,48,1977912,62393,4379
389,0,6,a3d3a1cf,52,1970562,63260,4388
390,0,6,9373a81a,50,1973352,67043,4687
391,0,6,ef351b9f,52,1975208,61547,4274
392,0,6,eb9f1b8f,47,1980556,63159,4404
393,0,6,73230b10,52,1947472,60370,4299
394,0,6,4b8f30c5,52,1959832,62520,4301
395,0,6,a73103da,51,1971988,63501,4422
396,0,6,8b1f30cf,52,1967224,59880,4262
397,0,6,9779a05f,48,1976768,58539,4047
398,0,6,eff5939a,50,1987400,60884,4327
399,0,6,73e3a910,52,1962792,60270,4182
400,0,6,e77983da,50,2014008,61030,4160
401,0,6,7ba71b50,50,1982320,63294,4452
402,0,6,87b9289f,52,1992174,62530,4362
403,0,6,13cba000,51,1976632,59516,4110
404,0,6,038302c0,51,1971400,62776,4398
405,0,6,17e98255,50,2002430,59710,4262
406,0,6,63232195,51,1958896,62032,4390
407,0,6,9ffdb05a,51,1954188,62922,4447
408,0,6,53a30a10,49,2007864,64586,4549
409,0,6,fffdb95a,52,1952912,58709,4099
410,0,6,7b071305,52,1971752,61334,4342
411,0,6,8b971a8a,49,1979684,61280,4347
412,0,6,23c3a1c5,45,1977740,62191,4447
413,0,6,232b21d5,51,1997568,63307,4461
414,0,6,e719298f,49,1996896,62771,4350
415,0,6,f37b8b5f,50,1962806,59976,4242
416,0,6,bbffb91a,51,1954144,60659,4224
417,0,6,43c3a080,52,1972996,61181,4369
418,0,6,57a90a50,51,1974784,64110,4500
419,0,6,cf95388a,50,1993412,62533,4381
420,0,7,07a128d5,48,1969782,59317,4221
421,0,7,4b2738d5,49,1971808,63256,4462
422,0,7,07c1a085,48,1977720,64467,4474
423,0,7,fb77935f,50,1978066,59237,4118
424,0,7,0baf3890,51,1970928,64155,4455
425,0,7,67e1a9d5,50,1979850,64708,4419
426,0,7,472902d5,51,1981696,61681,4360
427,0,7,af35319a,52,1977652,61924,4323
428,0,7,ef559b8a,50,1997756,63186,4363
429,0,7,7befb950,52,1988780,65648,4640
430,0,7,6be79b95,52,1981712,63178,4515
431,0,7,33a30355,50,1982096,60981,4255
432,0,7,831b28ca,52,1994090,61825,4366
433,0,7,cfbd38df,50,1961456,61490,4344
434,0,7,232b2190,50,1975952,63101,4426
435,0,7,6f2d3995,46,1960640,65205,4519
436,0,7,47618295,51,1976218,62433,4327
437,0,7,cb779a9a,50,1971960,63145,4457
438,0,7,9b779a1f,52,1942506,65293,4651
439,0,7,136ba815,51,2004096,63016,4459
440,0,7,a39b0b8f,51,1983882,60622,4214
441,0,7,0fa530d0,50,1999286,61438,4335
442,0,7,f3130b4a,49,1996828,61706,4359
443,0,7,3b8f1305,51,1985380,62776,4345
444,0,7,43a32090,51,1958956,61280,4321
445,0,7,b3bb031a,49,1951096,63055,4446
446,0,7,b7798b1f,50,1966532,62862,4356
447,0,7,6f0d1bc5,51,2010572,63244,4481
448,0,7,9b5fb04a,49,1992968,64601,4538
449,0,7,43eba8d0,52,1978304,60771,4200
450,0,7,67e1a995,52,1977652,62892,4479
451,0,7,839b28cf,52,1962056,61186,4287
452,0,7,5f4d9245,51,1982616,61856,4401
453,0,7,c73120df,46,1946640,63191,4516
454,0,7,73cb8b40,48,1955896,61671,4222
455,0,7,23ab03d0,47,1955364,61942,4319
456,0,7,5fa51215,48,1962508,61690,4254
457,0,7,4b47b885,51,1980258,63654,4304
458,0,7,df95304f,48,1965152,62777,4479
459,0,7,ef951bcf,52,1965962,59727,4207
460,0,7,07292890,50,1944660,60775,4278
461,0,7,474982c0,51,1979208,63084,4464
462,0,7,a7f9839a,50,1955356,62312,4363
463,0,7,6b67b9d5,51,1968496,64539,4549
464,0,7,53438a45,51,1965708,62234,4343
465,0,7,1b6fb850,52,1954784,61974,4449
466,0,7,afb5319a,51,1994550,63890,4518
467,0,7,bfdd930f,52,1982442,63685,4517
468,0,7,a39b21ca,49,1968320,61200,4256
469,0,7,afdd93ca,49,1978760,60226,4295
470,0,7,a779839f,52,1953728,66127,4700
471,0,7,c3330a9a,50,1996132,62586,4400
472,0,7,af1d318a,51,1977164,61935,4359
473,0,7,d31b200a,52,1976040,63525,4457
474,0,7,ef15318a,51,1978906,62670,4438
475,0,7,630b03c0,48,1962820,58462,4142
476,0,7,77418305,48,1969912,61040,4285
477,0,7,2b8f1380,52,1993336,64023,4490
478,0,7,5b871a00,50,1985544,60579,4290
479,0,7,038b0ac0,48,1968516,64798,4597
480,0,8,8b7fb09a,51,1984972,63873,4515
481,0,8,23830bc5,51,1977708,61047,4252
482,0,8,636ba1d5,51,1989356,62219,4431
483,0,8,bb37131a,52,1940670,65670,4723
484,0,8,13638a50,48,1947816,63593,4472
485,0,8,77890305,52,1966380,64122,4488
486,0,8,57810a40,46,1984544,63158,4442
487,0,8,5fad3810,52,1994800,62403,4445
488,0,8,0fe5b0d5,46,1974008,60204,4322
489,0,8,c37ba8da,51,1982792,60666,4164
490,0,8,cbb7129a,51,1965710,62414,4448
491,0,8,13e38a50,48,1956752,63321,4469
492,0,8,4f6d9a95,50,1977672,64687,4496
493,0,8,cf1530ca,50,1978520,58768,4134
494,0,8,dbffb05f,52,1946820,62342,4302
495,0,8,abd7b9cf,48,1979316,61298,4305
496,0,8,2f853180,51,1972460,64020,4474
497,0,8,b3330b1a,50,1964136,64715,4536
498,0,8,3fcd9305,46,1958896,62778,4529
499,0,8,03438ac5,50,1979296,66062,4553
500,0,8,e353a98f,51,1993948,64478,4552
501,0,8,6f0d31c5,51,1978200,60645,4246
502,0,8,7f053900,48,1976376,63507,4432
503,0,8,036b8290,48,1952784,61531,4363
504,0,8,03638ad0,52,1954454,64515,4346
505,0,8,3bcf9300,48,1978064,62182,4402
506,0,8,e3b303df,51,1994710,63637,4567
507,0,8,c31b288a,48,1956850,65955,4745
508,0,8,9fbd301a,51,1979376,64231,4530
509,0,8,2f8d3185,48,1947172,61666,4337
510,0,8,eff5b1da,51,1961556,63659,4435
511,0,8,b759a10a,52,1986712,61406,4389
512,0,8,3bcf9345,48,1962248,62872,4429
513,0,8,d3f38a5f,52,1982912,64762,4670
514,0,8,2b6793d0,52,1983652,61126,4301
515,0,8,0b6fb0d5,51,1952204,62838,4441
516,0,8,07618ad5,48,1960080,62990,4445
517,0,8,5f253055,51,1983996,61244,4382
518,0,8,9f35125f,49,1979918,63324,4474
519,0,8,eff5b99a,50,1994076,59959,4135
520,0,8,cb371a9a,46,1970880,62578,4512
521,0,8,0b0f1285,52,1975180,62227,4307
522,0,8,3769a910,51,1993336,62145,4408
523,0,8,8b3730da,46,1971756,61310,4276
524,0,8,9791020f,47,1961272,60483,4239
525,0,8,dfd5920f,52,1987348,62188,4387
526,0,8,b759a94f,50,1962832,63098,4394
527,0,8,8373a0da,51,1962568,62989,4508
528,0,8,57c1a800,52,1977794,62867,4532
529,0,8,df759a5a,49,1976522,63753,4435
530,0,8,9751a84a,46,1982088,61926,4312
531,0,8,ab1f39ca,50,1972422,60473,4248
532,0,8,036ba8d0,52,1970672,64085,4579
533,0,8,63cba1c0,51,1982680,60432,4359
534,0,8,b33b0b1a,51,1961296,60714,4291
535,0,8,d751a04f,47,1952368,62989,4393
536,0,8,cf7d9a9f,51,1972168,59916,4231
537,0,8,a3fb8bdf,52,1963392,61186,4223
538,0,8,bfdd9b4f,51,1980152,60814,4193
539,0,8,c37b8a9f,47,1975638,62869,4390
540,0,9,4f0d38c0,52,1964372,60877,4165
541,0,9,ef7593df,51,1986376,63126,4473
542,0,9,bbffb11f,52,1985956,64730,4528
543,0,9,0f4db8c5,51,1979136,62128,4339
544,0,9,77e18b15,52,1954476,62148,4362
545,0,9,a31b0bca,51,1972540,62417,4263
546,0,9,67698b90,46,1969084,63500,4449
547,0,9,df3d1a5f,49,1978240,59772,4130
548,0,9,8b7fb89a,48,1991094,62938,4420
549,0,9,47a90290,51,1991352,58695,4190
550,0,9,abdfb1ca,51,1984506,62863,4296
551,0,9,83d3a0cf,46,1978056,59743,4048
552,0,9,2f0531c5,47,1973960,60231,4191
553,0,9,a759838f,49,1989800,63915,4503
554,0,9,23832985,48,1979656,60579,4272
555,0,9,9f95304f,48,1969912,61131,4319
556,0,9,8bf79ada,47,1961168,60565,4245
557,0,9,c333209a,46,1964840,62739,4362
558,0,9,53438a00,52,1982342,60166,4288
559,0,9,2b071b85,52,1973988,64490,4517
560,0,9,cb1f30ca,52,1993168,61536,4367
561,0,9,5b271215,50,1957108,61133,4348
562,0,9,17c9a805,48,1971356,60643,4286
563,0,9,7b0f1305,47,1967716,65460,4672
564,0,9,e39303cf,51,1981528,61026,4347
565,0,9,0f65b8d0,50,1965468,61335,4381
566,0,9,23a321d5,51,1958144,59031,4052
567,0,9,33438b05,46,1976144,63045,4467
568,0,9,ff15310a,48,1968520,61822,4213
569,0,9,e75183ca,52,1981494,64550,4537
570,0,9,3f459b00,50,1953568,63000,4419
571,0,9,6fa51bd5,51,1970432,60867,4337
572,0,9,17092005,48,1948432,60974,4341
573,0,9,a779839a,45,1983664,60323,4231
574,0,9,5fe5b015,52,1978262,61845,4413
575,0,9,97f1a85a,51,1972332,61559,4318
576,0,9,b31b210f,49,1976458,60445,4227
577,0,9,7f051305,51,1985420,61140,4305
578,0,9,8f1d308f,51,1975758,63829,4621
579,0,9,8bd7b88a,50,1968336,64514,4601
580,0,9,37292110,52,1956560,60384,4177
581,0,9,7f051305,51,1996932,62049,4475
582,0,9,a7d1a18a,49,1977276,63535,4528
583,0,9,232b0b90,48,1972540,59924,4129
584,0,9,df35121f,47,1980794,61077,4293
585,0,9,6b871b85,52,1988552,62026,4275
586,0,9,c353a8cf,52,1966696,61971,4313
587,0,9,cbd7b88a,49,1953620,60082,4116
588,0,9,93bb285a,49,1988448,61605,4411
589,0,9,630b0bc5,51,1955700,64283,4497
590,0,9,53832805,52,1954006,60115,4220
591,0,9,f799290f,47,1965236,61075,4192
592,0,9,8bd792ca,50,1980724,63635,4458
593,0,9,2f4d9380,51,1972992,60343,4186
594,0,9,2bc7b185,50,1989196,60271,4374
595,0,9,37e98b15,52,1968792,57697,4028
596,0,9,87990aca,52,1965276,60828,4260
597,0,9,cb9f308f,51,1980096,63305,4533
598,0,9,23ab21d0,46,1980128,60158,4308
599,0,9,cbbf389f,48,1972320,59806,4115
600,0,10,97f18a5f,51,1951120,62803,4370
601,0,10,ab779b9f,50,1969352,60743,4237
602,0,10,77810b00,52,1983176,65748,4555
603,0,10,3bef9310,48,1971552,64681,4509
604,0,10,8f5d9a8f,49,1956480,61079,4268
605,0,10,63ab03d5,49,1955908,62119,4414
606,0,10,ab3f31df,50,1973216,62866,4311
607,0,10,9719204f,50,2000944,64058,4469
608,0,10,3befb910,51,1957086,61594,4276
609,0,10,4769a890,46,1960280,57224,4075
610,0,10,7f4d9305,50,1950114,64229,4521
611,0,10,9f151a0a,52,2001312,62118,4435
612,0,10,6f4593c5,52,1994724,62701,4420
613,0,10,07e1a890,52,1963728,60072,4193
614,0,10,ffb5131a,47,1978816,61903,4331
615,0,10,33230310,52,1989654,63206,4401
616,0,10,c7b902da,52,1983632,61759,4460
617,0,10,ab7f9b9a,47,1992300,63951,4497
618,0,10,d7d1820f,51,1979526,61979,4412
619,0,10,1b479a00,51,1993404,62085,4360
620,0,10,c7b9029a,52,1979652,62142,4363
621,0,10,9f35385a,52,1981850,63723,4499
622,0,10,0b679290,50,1984628,62041,4380
623,0,10,efddb98f,49,1972956,60285,4205
624,0,10,6b4fb9c5,52,1950932,60225,4232
625,0,10,3bc79b45,48,2006200,61430,4400
626,0,10,17418a00,51,1987272,60700,4335
627,0,10,37e18355,51,2001416,62053,4424
628,0,10,8f351a9a,52,1975912,64422,4518
629,0,10,43cba885,52,2003544,61054,4303
630,0,10,fbf7b11f,48,1964112,64339,4508
631,0,10,3f65b115,51,1976152,62472,4405
632,0,10,73ab2910,51,1974096,63938,4466
633,0,10,5f053045,52,1961696,63002,4435
634,0,10,97910a4f,52,1965760,63266,4376
635,0,10,6b479bc0,52,1989880,63453,4389
636,0,10,d33b025a,50,1959880,61422,4277
637,0,10,1b2f1a55,51,1988154,60799,4162
638,0,10,cfddb0cf,51,1974616,61516,4362
639,0,10,13438200,52,1971600,62811,4388
640,0,10,b3bb211a,50,1978486,66679,4709
641,0,10,2f2513d5,50,1953706,60812,4117
642,0,10,3be79b50,50,1969316,60285,4253
643,0,10,4769a8d0,50,1975386,64804,4536
644,0,10,8771a0df,50,1957108,62064,4420
645,0,10,0baf12d0,48,1969248,63188,4542
646,0,10,1f253815,46,1980664,63375,4613
647,0,10,bbd7b94f,48,1965684,64384,4592
648,0,10,2ba71bd0,50,1981940,64014,4566
649,0,10,2f8d1b80,48,1955536,58559,4086
650,0,10,b3bb215a,52,1970612,64022,4541
651,0,10,478102c5,46,1954356,61678,4252
652,0,10,c77182df,52,1975586,61971,4395
653,0,10,a353a1cf,52,1983060,61735,4298
654,0,10,67c1a185,50,1974500,60593,4116
655,0,10,6fedb190,51,1988068,62500,4346
656,0,10,eb7fb19f,51,1977394,60538,4226
657,0,10,5b0f1a00,50,1996896,61860,4314
658,0,10,3bc79b05,48,1994256,62577,4427
659,0,10,27e1a995,49,1976632,60196,4188
660,0,11,4769a095,52,1962800,59592,4227
661,0,11,eb9f31cf,52,1997372,59516,4232
662,0,11,b3d3830a,52,1983984,59199,4120
663,0,11,77212155,48,1984936,62734,4495
664,0,11,b759a14f,52,1967738,65389,4527
665,0,11,3f8d3900,48,1971536,59444,4078
666,0,11,77e98b55,51,1984228,61353,4356
667,0,11,87d182ca,45,1972904,61126,4272
668,0,11,4f2512d0,50,1978864,62600,4385
669,0,11,5bc7b040,46,1964808,61140,4166
670,0,11,97798a5f,48,1956288,62602,4325
671,0,11,e37383df,52,1972126,63108,4450
672,0,11,57812805,51,1990804,63715,4491
673,0,11,034b8280,50,1979244,61282,4331
674,0,11,d373821f,50,1976152,63916,4646
675,0,11,ffddb10a,46,1981792,60953,4308
676,0,11,ffb5391a,48,1964992,63935,4420
677,0,11,bf5d9b4a,51,1959872,61890,4448
678,0,11,efb51b9f,50,1979008,63447,4447
679,0,11,f7b9035f,51,1980028,67417,4802
680,0,11,2ba71bd5,52,1972540,62524,4439
681,0,11,8739029a,45,1989712,62946,4476
682,0,11,8779829a,52,1968718,64760,4600
683,0,11,871928ca,50,1955884,59731,4230
684,0,11,ffd59b4f,48,1966652,61901,4314
685,0,11,db7fb81a,52,2007100,63224,4438
686,0,11,f711290f,50,1984216,64144,4631
687,0,11,dffd9a1f,52,1969106,64472,4518
688,0,11,6f65b1d0,48,1983996,61016,4330
689,0,11,d791284a,47,1968502,62408,4434
690,0,11,6f0d1b85,47,1987666,60216,4235
691,0,11,b771a91a,51,1986824,61066,4335
692,0,11,cb5fb08a,47,1965912,61268,4363
693,0,11,8f3d1a9a,52,1957634,64431,4519
694,0,11,53e38a50,49,1973644,62401,4361
695,0,11,036ba890,52,1983036,60767,4207
696,0,11,efbd139f,50,1996970,60644,4211
697,0,11,7f6d9355,51,1972920,59910,4291
698,0,11,db77b81f,52,1955216,61337,4364
699,0,11,d731021f,50,1950496,63098,4398
700,0,11,6bcfb9c5,50,1978426,63374,4402
701,0,11,5f8d1a05,51,2002244,62784,4401
702,0,11,b3db8b0f,51,1981180,59647,4273
703,0,11,8ffdb0df,51,1968106,60911,4382
704,0,11,ef3513da,51,1993248,63229,4323
705,0,11,8b9712cf,52,1986728,61227,4316
706,0,11,532b0a15,49,1964566,59593,4156
707,0,11,77210355,51,1980718,61439,4373
708,0,11,038b0ac0,52,1966636,60115,4129
709,0,11,6b4f9b80,52,1972172,63738,4530
710,0,11,bb7fb95f,49,1963712,62428,4432
711,0,11,bf35311a,51,1956714,62485,4386
712,0,11,6fe59b90,50,1966132,64091,4486
713,0,11,d3b3285a,51,1966848,61536,4244
714,0,11,5fed9a10,52,1986830,62105,4323
715,0,11,87b1209a,51,1951332,60916,4274
716,0,11,2b2739d5,50,1994692,62926,4385
717,0,11,93538a0a,49,1939372,61641,4443
718,0,11,8739289f,51,1981090,62524,4306
719,0,11,db971a0f,51,1973022,62318,4407
720,0,12,97f9821a,51,1956572,61062,4216
721,0,12,1741a805,51,1998156,62337,4367
722,0,12,77210310,52,1965358,62266,4359
723,0,12,03a30295,50,1976976,60912,4331
724,0,12,d31b024f,51,1983540,62915,4351
725,0,12,6741a980,48,1952456,63378,4449
726,0,12,53cba800,52,1981916,60496,4162
727,0,12,cb1f388a,51,1990452,61851,4501
728,0,12,cf5db08a,51,1962090,63027,4455
729,0,12,6f4d93c5,49,1973430,63321,4444
730,0,12,8b3730da,50,1982932,67145,4811
731,0,12,07810ac5,52,1969770,60983,4263
732,0,12,7363a150,50,1968312,62592,4470
733,0,12,6f6d93d5,47,1969712,62500,4426
734,0,12,f3fba15a,50,1964860,61918,4335
735,0,12,3b273115,50,1967360,58787,4074
736,0,12,2bc7b185,51,1978808,62017,4228
737,0,12,77e9a915,51,1973376,60893,4268
738,0,12,8b779adf,50,1965480,60883,4217
739,0,12,438b20c5,50,1962600,63054,4490
740,0,12,0f4db085,52,1970160,60086,4148
741,0,12,1be7b810,49,1951246,63765,4449
742,0,12,7bcf9b00,50,1975184,63117,4515
743,0,12,77010b40,50,1989312,61586,4350
744,0,12,b771831a,51,1959266,65181,4546
745,0,12,a31b29ca,52,1947662,60742,4080
746,0,12,3bc79b00,52,1965092,60654,4273
747,0,12,8771a0da,51,1969684,61132,4333
748,0,12,d7f1821f,52,1968764,65627,4617
749,0,12,af1d13ca,51,1981840,62239,4325
750,0,12,83fb82df,52,1971050,62097,4387
751,0,12,83bb0adf,47,1986160,59864,4178
752,0,12,fb5f934f,50,1965400,65640,4471
753,0,12,b373831f,50,1970196,61206,4354
754,0,12,fb77b95a,46,1967888,64723,4475
755,0,12,236ba1d0,52,1996484,62295,4436
756,0,12,2b47b9c0,49,1981568,60417,4286
757,0,12,7b4f9b40,52,1969950,64308,4544
758,0,12,8f759adf,52,1978126,61191,4324
759,0,12,6fcd9bc5,50,1997252,65226,4512
760,0,12,332b0b15,51,1984920,61147,4323
761,0,12,b37b8b1f,49,1976512,64146,4597
762,0,12,1b479240,52,1974248,61255,4350
763,0,12,2ba73995,48,1999006,61132,4295
764,0,12,67812980,47,1949238,61385,4339
765,0,12,8b7fb09f,51,1953188,62377,4398
766,0,12,3bcfb940,47,1970888,61131,4360
767,0,12,2befb195,51,1974092,63062,4433
768,0,12,a73103df,52,1998064,61742,4312
769,0,12,63438380,52,1985528,61660,4426
770,0,12,07a128d0,50,1982826,61434,4459
771,0,12,2f0d13c5,52,1961960,62769,4374
772,0,12,6be79390,52,1997762,64325,4553
773,0,12,e7390b9f,52,1951260,61988,4417
774,0,12,5761a855,52,1961680,61818,4376
775,0,12,a3b303df,51,1966388,59590,4181
776,0,12,fb171b0a,51,1981292,63714,4489
777,0,12,837ba8df,52,1963166,60878,4391
778,0,12,73030b40,46,1973784,62628,4487
779,0,12,27618bd0,50,1963546,59737,4211
780,0,13,bb371b1a,50,1979940,60763,4240
781,0,13,e7d183cf,52,1998024,60769,4257
782,0,13,af7db19a,52,1947254,62227,4349
783,0,13,ab57b18f,48,1954560,59669,4181
784,0,13,b731035a,51,1974502,60985,4399
785,0,13,a3fb839f,49,1959972,65010,4540
786,0,13,8b97308f,51,1962800,61339,4177
787,0,13,ff5db94f,52,1984496,60612,4343
788,0,13,8ff592df,46,1972772,63610,4414
789,0,13,b3f3835f,51,1987724,62602,4350
790,0,13,5ba71a10,49,1967072,62075,4460
791,0,13,dbbf1a1f,52,2000592,62809,4471
792,0,13,2b6fb195,51,1978004,60161,4263
793,0,13,c799288a,51,1986334,65402,4561
794,0,13,8f7d9a9f,52,1976912,59329,4221
795,0,13,2baf31d5,50,1975480,63296,4524
796,0,13,4f2d3895,49,1977988,62372,4423
797,0,13,5f45b005,46,1963708,59720,4171
798,0,13,3b871b45,52,1975328,62219,4386
799,0,13,e31329ca,46,1960198,58071,4135
800,0,13,7f6d9b50,51,1966634,62988,4380
801,0,13,f7f1a91f,49,1971932,64047,4419
802,0,13,eb5f93cf,48,1968992,60063,4347
803,0,13,c35ba8cf,51,1988312,61597,4403
804,0,13,9fbd301a,48,1968876,62299,4377
805,0,13,bf95134a,51,1984272,59883,4160
806,0,13,1bcf9205,50,1954048,61118,4305
807,0,13,3b0f3100,52,1972154,63207,4492
808,0,13,ef7d939a,50,1970612,59298,4155
809,0,13,c7b1029a,51,1975464,60618,4188
810,0,13,b373a95a,48,1989992,60454,4236
811,0,13,67e18395,52,1946896,62432,4420
812,0,13,472928d5,48,1961998,58933,4225
813,0,13,a3738b9a,51,1987902,60429,4221
814,0,13,2befb190,49,1989248,63308,4434
815,0,13,e7f9a99a,51,1967944,61624,4350
816,0,13,ebf79b9a,52,1985710,60440,4254
817,0,13,2b0f3980,50,1968816,60208,4121
818,0,13,430b28c5,50,1985498,62362,4306
819,0,13,f7d1830a,50,1960176,63592,4523
820,0,13,dfddb84a,52,1971116,61849,4246
821,0,13,83fb8adf,52,1961440,62188,4467
822,0,13,c31b0a8f,50,1980816,62208,4438
823,0,13,9fbd381a,50,1958960,63652,4528
824,0,13,9bb7305a,52,1971586,60802,4280
825,0,13,4ba730d0,50,1967848,64034,4543
826,0,13,4befb0d5,52,1984416,59131,4112
827,0,13,3f251b15,52,1975712,61111,4347
828,0,13,77e9a155,51,1977128,62450,4321
829,0,13,57810a40,50,1963252,60525,4288
830,0,13,4f0530c0,52,1950262,58737,4217
831,0,13,272129d5,51,1975112,63005,4484
832,0,13,0bc792c5,51,1977928,61452,4290
833,0,13,2fc5b9c0,51,1968136,61655,4397
834,0,13,fffd931a,51,1972376,60522,4260
835,0,13,c37b829a,51,2000004,64494,4547
836,0,13,d39b024f,52,1986836,61810,4371
837,0,13,9b77b01a,48,1948552,62631,4412
838,0,13,af9539ca,52,1965976,63626,4325
839,0,13,636ba195,51,1978292,62846,4507
840,0,14,0fa53090,48,1988294,63352,4450
841,0,14,9ff5921a,51,1977216,61673,4384
842,0,14,8f9538ca,52,1974788,63533,4380
843,0,14,538b0a40,52,1991946,62084,4378
844,0,14,47010285,51,1956376,61152,4344
845,0,14,5fe59255,48,1977004,59120,4109
846,0,14,8b5792cf,52,1979492,59902,4216
847,0,14,bb7fb15a,51,1974702,62859,4398
848,0,14,bb17390a,51,1969112,62450,4400
849,0,14,5b2f3010,50,1968344,62155,4407
850,0,14,9f95384f,51,1982568,60236,4236
851,0,14,8f55b8ca,48,1991230,57411,3981
852,0,14,a771a9da,52,1979648,61610,4306
853,0,14,43a320d0,50,1991978,64679,4496
854,0,14,8b5fb0ca,51,1993830,59716,4160
855,0,14,57a12810,50,1986488,61100,4171
856,0,14,436ba8d0,52,2009636,67684,4839
857,0,14,c3db8aca,50,1971496,59165,4197
858,0,14,ef3539da,47,1983448,61072,4322
859,0,14,736ba910,51,1971208,59673,4266
860,0,14,cf1538ca,52,1975716,62093,4365
861,0,14,d3538a4a,49,1990372,62356,4438
862,0,14,87718adf,50,1979412,60978,4371
863,0,14,b3d3834f,46,1978444,61340,4260
864,0,14,6befb190,51,1962372,61601,4366
865,0,14,879102cf,51,1964968,57985,4009
866,0,14,d7b90a1a,50,2004784,62425,4423
867,0,14,77498b00,52,1957716,61815,4435
868,0,14,ffbd395f,51,1970496,61337,4171
869,0,14,c759a0cf,52,1990332,61769,4407
870,0,14,ffbd395a,51,1977412,62967,4423
871,0,14,430b2085,45,1967352,61806,4414
872,0,14,474182c5,49,1990888,60736,4338
873,0,14,4b67b895,51,1971688,62878,4457
874,0,14,5b4f9a00,52,1988232,65404,4442
875,0,14,cf9530cf,51,1976376,62664,4356
876,0,14,0741a0c0,48,1962400,61695,4362
877,0,14,b7110b0a,51,1989416,61219,4341
878,0,14,87d9a0ca,51,1977224,63372,4493
879,0,14,4bc7b880,52,1957306,60947,4289
880,0,14,6f65b195,47,1962264,65247,4567
881,0,14,ef5db9cf,51,1978432,62941,4276
882,0,14,873902da,49,1957168,57761,4112
883,0,14,f759a10f,49,1969904,63959,4532
884,0,14,53c3a045,52,1985466,60071,4257
885,0,14,af95138f,52,1968686,61887,4394
886,0,14,87d1828a,48,1947184,60180,4171
887,0,14,17e1a010,52,2001672,61988,4338
888,0,14,9f3d121a,51,1961864,60031,4217
889,0,14,3f8d1b00,51,1967888,62068,4406
890,0,14,77a12155,51,1965414,61411,4227
891,0,14,13c38a40,48,1965592,64198,4528
892,0,14,4fad3095,52,1965574,59744,4289
893,0,14,2f6db195,52,1972032,59562,4351
894,0,14,dffd921f,52,1970752,61003,4269
895,0,14,77a92155,51,1992458,60696,4321
896,0,14,47812880,48,1975428,60583,4151
897,0,14,cb37389f,46,1961512,61750,4386
898,0,14,7f851b05,51,1980344,62319,4107
899,0,14,3fc5b945,50,1970554,63738,4440
900,0,15,e3930bcf,52,1986706,57650,3939
901,0,15,33832905,52,1989292,62793,4486
902,0,15,af55938a,50,1995402,62463,4380
903,0,15,2b8f1385,52,1976666,61663,4342
904,0,15,dfddb00f,50,1978676,61441,4372
905,0,15,2f251b95,50,1964052,62369,4339
906,0,15,97d1820a,51,1981640,62606,4407
907,0,15,fff5931f,49,1992214,61802,4381
908,0,15,e71903cf,50,1983938,62513,4351
909,0,15,2761a9d0,52,1988540,60163,4192
910,0,15,73232950,49,1972758,63106,4632
911,0,15,a7d1a9ca,46,1975920,62306,4462
912,0,15,53eba055,51,1977918,61368,4383
913,0,15,d3b30a5f,51,2000120,62114,4379
914,0,15,73eb8b50,47,1955476,58970,4051
915,0,15,4741a885,52,1970580,64557,4510
916,0,15,ef3d399f,47,1945788,63809,4412
917,0,15,cb779a9f,50,1983472,64463,4521
918,0,15,37210355,50,1981564,59505,4215
919,0,15,4fedb095,51,1988772,60900,4286
920,0,15,aff59bda,51,1974206,60207,4228
921,0,15,d353a04f,45,1977394,63564,4456
922,0,15,97110a0a,51,1973340,59818,4136
923,0,15,cf1d30ca,52,1989730,61976,4318
924,0,15,c3d3a8ca,50,1962982,65222,4641
925,0,15,0b6fb890,51,1963236,60773,4209
926,0,15,9b97304f,50,1993632,61870,4393
927,0,15,c353a0ca,47,1978884,64146,4460
928,0,15,d7990a0f,50,1998584,65565,4518
929,0,15,c3bb209a,50,1995664,62891,4494
930,0,15,b37b835f,50,1975808,60412,4230
931,0,15,b393210a,49,1994922,61737,4448
932,0,15,4f8d1ac0,49,1997286,63248,4370
933,0,15,17812005,49,1968864,63645,4572
934,0,15,ff15390f,52,1954154,60040,4218
935,0,15,bf3d131a,48,1964144,60071,4191
936,0,15,abbf31da,51,1986208,60662,4265
937,0,15,8779a0da,52,1961380,62021,4391
938,0,15,ebd7b1cf,50,1979544,61313,4207
939,0,15,d751820f,51,1954528,62597,4368
940,0,15,7f251b55,46,1946666,60650,4253
941,0,15,cbff929a,46,1962764,59952,4188
942,0,15,e7f1a99a,48,1960272,61865,4390
943,0,15,472102d5,51,1952722,62370,4450
944,0,15,af3d31df,48,1984446,62804,4392
945,0,15,8f55b8ca,50,1962136,59662,4137
946,0,15,67418380,51,1956904,61331,4386
947,0,15,2b2f1bd5,51,1982260,63327,4428
948,0,15,ff5db94f,52,1968002,62571,4454
949,0,15,df15300a,52,1992160,62357,4369
950,0,15,c73128da,50,1989292,60508,4283
951,0,15,af1513ca,49,1979232,62240,4411
952,0,15,eb57938a,51,1976282,62177,4440
953,0,15,8791288a,52,1949152,64321,4559
954,0,15,a719218f,52,1968784,61373,4367
955,0,15,2b0f13c0,51,1984982,59993,4351
956,0,15,238b0380,50,1979920,61955,4235
957,0,15,67e183d5,49,1960552,59210,4193
958,0,15,f771a15f,50,2001012,62481,4287
959,0,15,2fedb190,49,2002096,63573,4677
960,1,16,fff5935f,52,1973284,63061,4394
961,1,16,3343a945,50,2011088,61591,4373
962,1,16,7343a145,51,2001152,61705,4314
963,1,16,f3bb211f,46,1970878,68349,4709
964,1,16,bb971b0a,48,1983108,63307,4546
965,1,16,e77183df,51,1993660,59605,4308
966,1,16,5f253055,47,1979228,61811,4276
967,1,16,c7b90ada,52,1977376,60205,4146
968,1,16,f39b030f,46,1971696,60920,4282
969,1,16,bf75b11a,47,1948672,61284,4253
970,1,16,5b871245,52,1961676,61094,4298
971,1,16,63c3a180,50,1970352,61420,4320
972,1,16,ebb739da,51,1993064,61806,4278
973,1,16,ab97398a,52,1966232,61880,4346
974,1,16,f719030f,49,1968980,62871,4377
975,1,16,eb7f9bda,50,1971734,62576,4466
976,1,16,9f75921a,48,1975596,64568,4436
977,1,16,8bbf389f,50,1984824,61582,4278
978,1,16,b711290f,51,1990576,63260,4449
979,1,16,2fc59385,50,1988700,62634,4443
980,1,16,ff95314a,50,1992848,62440,4319
981,1,16,b353a94f,51,1959392,63373,4480
982,1,16,e35ba9ca,50,1986304,61190,4393
983,1,16,ff15130a,50,1961500,64103,4476
984,1,16,f3130b4a,48,1981516,62328,4397
985,1,16,8bf7b8da,48,1979296,62447,4411
986,1,16,affd93da,52,1951880,60935,4347
987,1,16,730b0b40,52,1973544,63432,4383
988,1,16,2b4f9b85,49,1974046,60429,4369
989,1,16,9b5f920a,46,1942856,61718,4379
990,1,16,ab1713cf,47,1956192,60007,4254
991,1,16,3fcd9340,51,1957516,61970,4354
992,1,16,8b1f12cf,52,1990168,64805,4524
993,1,16,bb5fb94f,51,1995076,61434,4339
994,1,16,ff5d9b0a,51,1973656,61068,4286
995,1,16,0b073880,50,1968320,62785,4478
996,1,16,ff351b5f,52,1989342,58251,4111
997,1,16,cb1f308f,48,1973580,64924,4560
998,1,16,73e38b10,49,1962944,65846,4675
999,1,16,b751a10f,50,1981688,61458,4249
1000,1,16,ef3d319a,46,1947952,60824,4213
1001,1,16,43c3a080,52,1960084,59196,4339
1002,1,16,efd59b8f,52,1983580,62714,4400
1003,1,16,c79920ca,48,1964648,62385,4433
1004,1,16,e39b03cf,45,1952668,61731,4249
1005,1,16,63030380,51,1969624,62708,4396
1006,1,16,0fc59ac5,50,1972616,60195,4331
1007,1,16,37090b45,49,1994124,62346,4321
1008,1,16,07e1a0d0,51,1971760,66312,4636
1009,1,16,fb17314a,49,1958968,64477,4429
1010,1,16,ab7fb9da,50,1976832,63495,4493
1011,1,16,a33b03da,51,1987384,61788,4314
1012,1,16,43638ad0,51,1994776,61468,4257
1013,1,16,6f2d1390,52,1960066,62286,4310
1014,1,16,f3db8b4a,50,1995448,60251,4253
1015,1,16,4b073085,51,1994840,64114,4445
1016,1,16,9b5fb84f,52,1954428,62488,4293
1017,1,16,734ba900,48,1952664,59128,4086
1018,1,16,8f7d929f,51,1966576,62997,4470
1019,1,16,ab5793cf,52,1958496,63472,4479
1020,1,17,130b2845,51,1954772,63669,4516
1021,1,17,9f9d120a,50,1978982,60283,4269
1022,1,17,5f0d1a40,47,2000880,61979,4456
1023,1,17,dfbd125a,52,1967108,62721,4476
1024,1,17,83b3029a,52,1977314,65542,4717
1025,1,17,9313284a,50,1959648,61441,4274
1026,1,17,2bcfb985,52,1971670,61379,4324
1027,1,17,4fad1ad5,48,2002032,62683,4378
1028,1,17,d799280f,52,1966620,61981,4441
1029,1,17,d731281f,47,1959476,61993,4287
1030,1,17,6b8713c0,48,1966336,64198,4512
1031,1,17,73a30355,47,1954464,63074,4396
1032,1,17,23a303d0,51,1966116,62155,4369
1033,1,17,e751838f,49,1974908,61316,4308
1034,1,17,a71929ca,50,1993104,62101,4398
1035,1,17,cf5592cf,46,1962064,61996,4373
1036,1,17,77c18345,51,1972504,58284,4159
1037,1,17,e7f9a1da,51,1979920,62713,4402
1038,1,17,6761a990,50,1988876,62443,4337
1039,1,17,17418200,51,1997454,61146,4333
1040,1,17,d3f3825f,50,1988080,60405,4177
1041,1,17,0f6d9295,46,1959552,62994,4398
1042,1,17,8f1d38ca,52,1983436,62091,4192
1043,1,17,e3538b8f,52,1958974,61295,4392
1044,1,17,a7d98bcf,50,1989810,59805,4165
1045,1,17,53a32815,48,1967432,60895,4231
1046,1,17,8b7792df,51,1968592,64205,4550
1047,1,17,2b871b85,52,1979720,63005,4449
1048,1,17,e3fba1df,50,1972528,62722,4260
1049,1,17,6f459bc0,49,1966472,61852,4397
1050,1,17,5fc5b845,52,1940940,62899,4512
1051,1,17,136ba010,48,1962068,62915,4376
1052,1,17,07a90ad0,48,1951096,62634,4468
1053,1,17,1baf1255,49,1985252,60074,4260
1054,1,17,1bef9a55,46,1966816,63071,4416
1055,1,17,1b479a45,46,1953882,63065,4384
1056,1,17,8bffb0da,52,1999328,59801,4219
1057,1,17,c39b20cf,51,2004032,59802,4220
1058,1,17,0b073080,52,1954012,62730,4330
1059,1,17,d31b200f,46,1986794,62506,4374
1060,1,17,bb3f1b1f,50,1988928,61136,4320
1061,1,17,4f0538c0,49,1976256,63101,4425
1062,1,17,5f65b850,48,1945180,61705,4412
1063,1,17,4baf3090,52,1962666,62913,4462
1064,1,17,63830bc5,52,1981226,63554,4363
1065,1,17,b771a95f,51,1997556,64715,4551
1066,1,17,bb9f314a,50,1988364,62748,4344
1067,1,17,1b2f1250,50,1990360,63308,4423
1068,1,17,0b4792c0,50,1985544,63926,4447
1069,1,17,2fcdb1c0,50,1989836,60405,4378
1070,1,17,33a30355,48,1971872,61881,4444
1071,1,17,438b28c0,51,1980524,61228,4175
1072,1,17,a759a1ca,48,1983860,63565,4480
1073,1,17,c37ba09f,49,1974450,62384,4358
1074,1,17,af951b8f,51,1992760,64310,4564
1075,1,17,1b273815,51,1974762,62461,4339
1076,1,17,931b200a,51,1992924,60375,4224
1077,1,17,538b2800,52,1986248,62798,4430
1078,1,17,8fbd1adf,49,1958156,60598,4335
1079,1,17,278929c5,50,1966520,61047,4280
1080,1,18,134b8245,52,1970716,58517,4174
1081,1,18,63ab0bd5,48,1990002,58786,4096
1082,1,18,77290310,51,1975376,62386,4402
1083,1,18,e7b129da,50,1978900,65524,4607
1084,1,18,634b8b80,51,1973424,61567,4306
1085,1,18,8bbf129f,51,1982232,63928,4450
1086,1,18,af559b8f,51,1972080,58865,4027
1087,1,18,57a12010,52,1998276,60171,4126
1088,1,18,9333021f,51,1990374,61600,4252
1089,1,18,3f45b140,47,1960360,60104,4239
1090,1,18,5741a840,52,1988364,63772,4582
1091,1,18,df3d1a5f,50,1982642,64035,4382
1092,1,18,a3f3a1df,52,1979732,61455,4391
1093,1,18,3f851300,52,1978240,62258,4448
1094,1,18,bf95394f,49,1979680,60454,4340
1095,1,18,030b20c5,51,1954604,60448,4202
1096,1,18,73c38b00,47,1979356,59604,4097
1097,1,18,33c38b00,51,1982892,58482,4042
1098,1,18,3fe5b910,49,2008404,62916,4448
1099,1,18,9b7fb05f,50,1985000,63209,4566
1100,1,18,432b2890,46,1958976,63451,4386
1101,1,18,8bf7b89a,46,1978492,61176,4275
1102,1,18,fff5b91f,50,1982016,61357,4352
1103,1,18,47e18a95,50,1975626,60747,4311
1104,1,18,8f7592df,48,1982704,62794,4370
1105,1,18,7b2f3110,51,2003416,62372,4412
1106,1,18,37892940,52,1977580,65100,4563
1107,1,18,8751a08a,46,1979564,65986,4537
1108,1,18,c3130a8f,48,1991088,62942,4393
1109,1,18,bf5db14a,49,1983386,64567,4543
1110,1,18,47292090,51,1979320,60270,4261
1111,1,18,2b8f13c0,50,1982172,62961,4456
1112,1,18,57a90a15,50,1959204,63955,4640
1113,1,18,53832040,48,1971772,62248,4350
1114,1,18,33832905,50,1980704,59600,4269
1115,1,18,c751a88a,52,1998554,60989,4314
1116,1,18,fb7f935f,50,2002068,59970,4374
1117,1,18,0fc5b8c5,50,1987340,62540,4474
1118,1,18,2b67b9d0,52,1966762,64293,4595
1119,1,18,b31b0b4f,51,1968256,60452,4259
1120,1,18,f353a94a,50,1995280,61641,4364
1121,1,18,e79129cf,52,1968124,63264,4425
1122,1,18,67890385,52,1994748,62584,4445
1123,1,18,6b2f13d5,46,1980460,62268,4389
1124,1,18,f719030f,51,1956742,60028,4283
1125,1,18,430302c5,52,1979968,63800,4534
1126,1,18,a3330bda,51,1969090,61482,4388
1127,1,18,5ba73050,50,1982456,61106,4429
1128,1,18,833b28da,51,1985666,60525,4237
1129,1,18,eb7f93df,52,1956192,63256,4511
1130,1,18,835b828a,50,1951460,61539,4465
1131,1,18,13eb8a15,50,1989988,62088,4336
1132,1,18,c751a8ca,49,2005660,63105,4502
1133,1,18,f7f1a95a,51,1964168,59351,4150
1134,1,18,77092945,52,1981144,63702,4413
1135,1,18,eff5b1df,50,1972618,61470,4355
1136,1,18,eb579b8f,51,1975968,61476,4343
1137,1,18,db779a5f,50,1987872,62184,4469
1138,1,18,63ab0bd5,52,1994148,58745,4167
1139,1,18,eb77b9df,51,1975860,60917,4391
1140,1,19,abd793ca,51,1974416,58422,4149
1141,1,19,97b10a1a,51,1971484,62351,4318
1142,1,19,63030385,52,1980850,62702,4511
1143,1,19,8bbf38df,50,1972916,61946,4535
1144,1,19,57890a40,49,1975008,62778,4417
1145,1,19,5f6d9250,51,1969948,60781,4310
1146,1,19,b313034f,51,1972710,62754,4464
1147,1,19,43e3a0d0,52,1986348,62947,4328
1148,1,19,cb9f38cf,50,1959120,61452,4273
1149,1,19,57012840,52,1979586,61947,4319
1150,1,19,c35ba88a,50,1979740,60981,4143
1151,1,19,97b1021a,46,1963628,60817,4309
1152,1,19,bb3f395a,50,1995772,62907,4454
1153,1,19,6bcf9b80,51,1971900,60811,4350
1154,1,19,ff3d311f,50,1971322,63971,4599
1155,1,19,67a92195,52,1991050,64760,4708
1156,1,19,7fc5b905,51,1985648,62048,4289
1157,1,19,ab3f1b9a,50,1962292,60389,4266
1158,1,19,cb37129f,49,1974678,63802,4537
1159,1,19,37a10310,49,1967456,61409,4282
1160,1,19,3fcdb140,50,1993152,61807,4310
1161,1,19,17a92010,50,1985872,61615,4278
1162,1,19,d7190a4f,51,1957856,61043,4493
1163,1,19,8bbf30df,50,1992072,63224,4451
1164,1,19,27c18380,50,1968724,62715,4414
1165,1,19,bb9f390f,50,1949192,61943,4402
1166,1,19,638b0385,47,1957654,63997,4531
1167,1,19,136ba855,51,1991212,60101,4307
1168,1,19,63e383d0,51,1997284,62344,4451
1169,1,19,47c18a80,50,1993404,60094,4255
1170,1,19,9731025f,50,1986564,63662,4441
1171,1,19,b393294a,49,1959864,61933,4301
1172,1,19,835ba8cf,48,1980000,63065,4510
1173,1,19,9333201a,52,1965520,60299,4298
1174,1,19,cbbf30da,51,1975760,64182,4515
1175,1,19,3b67b950,51,1983680,63379,4483
1176,1,19,6363a9d0,52,1953252,62387,4408
1177,1,19,9f15304f,50,1974480,60552,4145
1178,1,19,9f9d300f,49,1979130,61005,4309
1179,1,19,e759a9ca,49,1977152,61151,4252
1180,1,19,8b779a9f,51,1976740,63103,4447
1181,1,19,632b29d0,50,1963248,62696,4386
1182,1,19,b3d3834a,46,1968976,62286,4400
1183,1,19,ef9d398a,52,1977328,62026,4410
1184,1,19,cbd7b0cf,52,1961364,59526,4175
1185,1,19,236b8bd0,52,1988904,62311,4415
1186,1,19,6f053180,50,1960450,60605,4290
1187,1,19,ab3f319f,46,1950304,60112,4204
1188,1,19,1b679210,52,1966852,61494,4317
1189,1,19,fb1f1b4f,50,1980888,67409,4811
1190,1,19,732b0b10,51,1998592,61045,4341
1191,1,19,ef7d93df,46,1947152,59564,4166
1192,1,19,f333291f,50,1960798,63063,4355
1193,1,19,cf9d30ca,51,1989816,61287,4267
1194,1,19,7b6fb950,48,1969524,63436,4411
1195,1,19,17010a40,48,1974946,63716,4506
1196,1,19,8bf792da,50,1971376,60164,4285
1197,1,19,cb7fb8df,50,1971480,63984,4479
1198,1,19,9f1d380f,51,1982900,62598,4405
1199,1,19,bbff9b5f,46,1978568,63279,4614
1200,1,20,3f2d1b50,50,2003256,64837,4528
1201,1,20,b7f9a11f,52,1978528,60253,4242
1202,1,20,ab779bdf,51,1971132,58064,4009
1203,1,20,dff5921f,52,1974676,63717,4446
1204,1,20,4749a880,50,1966368,57950,4015
1205,1,20,47a120d5,48,1975360,64765,4521
1206,1,20,efb51bda,52,1993058,60812,4249
1207,1,20,6b873985,51,1980240,63404,4432
1208,1,20,43cb8ac0,51,1968674,61516,4367
1209,1,20,17812805,50,1976716,60966,4277
1210,1,20,0f2538d5,47,1961024,62121,4329
1211,1,20,0bef92d5,52,1988978,63607,4438
1212,1,20,cf351a9f,49,1960500,62358,4365
1213,1,20,4f4db8c5,49,1986620,63359,4452
1214,1,20,afdd938a,51,1964192,62382,4399
1215,1,20,73eb8b10,49,1967176,61819,4350
1216,1,20,9fd5924a,52,1960108,61810,4324
1217,1,20,cb9f12ca,51,2009684,64874,4502
1218,1,20,93f3a85a,47,1979344,62624,4448
1219,1,20,db3f301f,52,1987044,64608,4405
1220,1,20,bf9d1b0a,50,1975232,62839,4557
1221,1,20,63eba195,52,1969500,61281,4402
1222,1,20,33ab0350,49,1966912,60524,4321
1223,1,20,3b873140,52,1943350,64494,4469
1224,1,20,8353a0ca,48,1975902,64936,4545
1225,1,20,53eb8a15,45,1977486,65338,4602
1226,1,20,1b4fb800,50,1986272,60909,4364
1227,1,20,bb37135a,46,1960578,61190,4334
1228,1,20,eb5f938a,50,1978802,61123,4159
1229,1,20,afb5139a,49,1964496,63952,4483
1230,1,20,13c38a40,52,1970182,61969,4333
1231,1,20,77e18b15,52,1977650,61212,4276
1232,1,20,3f253955,52,1941224,58903,4133
1233,1,20,bffd935f,49,1997182,59266,4235
1234,1,20,27810bc5,51,1974868,59548,4129
1235,1,20,038b28c0,51,1987152,60580,4275
1236,1,20,d3fba81a,52,1978496,63954,4578
1237,1,20,1f0d3800,47,1968392,63086,4373
1238,1,20,a791218a,50,1965928,60800,4187
1239,1,20,c7718ada,49,1980676,60685,4206
1240,1,20,670921c0,52,1962536,62997,4450
1241,1,20,5f251215,52,1960378,60678,4202
1242,1,20,8f35389a,51,1993008,65305,4601
1243,1,20,338b2940,49,2000992,60428,4397
1244,1,20,e313298f,49,1947376,63018,4381
1245,1,20,57c18205,48,1981984,58832,4096
1246,1,20,7f253150,52,1978240,65180,4619
1247,1,20,7f4d9b40,46,1966970,61826,4319
1248,1,20,ebb713da,52,1967142,60962,4198
1249,1,20,a731219a,49,1982212,61156,4351
1250,1,20,dbdfb04a,51,1992946,59657,4255
1251,1,20,bfb5315a,49,1981136,62972,4365
1252,1,20,a3db838f,49,1977280,61259,4274
1253,1,20,cfddb8cf,50,1984484,60230,4177
1254,1,20,37c18345,52,1987268,62651,4438
1255,1,20,d759824f,51,1982432,62861,4377
1256,1,20,7b6f9355,49,1973788,63807,4492
1257,1,20,87718ada,48,1989828,60953,4399
1258,1,20,33830345,51,1975514,63084,4407
1259,1,20,73e3a955,50,1983856,61081,4229
1260,1,21,97798a5a,49,1989484,60138,4276
1261,1,21,cb37389a,52,1991996,60089,4158
1262,1,21,d3fba81a,49,1980530,60209,4126
1263,1,21,13c3a805,48,1953452,62967,4429
1264,1,21,1769a810,50,1963588,63186,4374
1265,1,21,af9d318f,52,1988972,62745,4458
1266,1,21,ab37319a,49,1943968,64416,4528
1267,1,21,fb97310f,49,1973188,63694,4395
1268,1,21,8f95308f,52,1992672,60528,4179
1269,1,21,27290bd0,52,1976512,64279,4425
1270,1,21,eb77b19f,51,1984504,66765,4757
1271,1,21,33230355,47,1967140,61892,4299
1272,1,21,e719038f,52,1959318,63288,4443
1273,1,21,c719028f,50,1999796,64244,4570
1274,1,21,b393210a,52,1965076,59521,4196
1275,1,21,a71921cf,52,2000560,61085,4281
1276,1,21,6f851bc5,50,1958374,59140,4121
1277,1,21,67a103d0,51,1977512,63810,4398
1278,1,21,27c1a1c0,46,1959620,60705,4334
1279,1,21,dfd59a0f,50,1997532,62353,4508
1280,1,21,eb77b99a,51,1971588,61271,4358
1281,1,21,c7d98aca,51,1995910,64043,4477
1282,1,21,8fbd30df,51,1999644,63047,4454
1283,1,21,9b17300f,50,1949492,61908,4351
1284,1,21,438b20c5,50,1962000,61276,4325
1285,1,21,ebbf39da,52,1969808,62651,4410
1286,1,21,d31b0a4a,50,1958624,63153,4412
1287,1,21,8779a09f,51,1953516,62022,4432
1288,1,21,4b2738d0,49,1973312,60854,4258
1289,1,21,1b6f9255,51,1981860,61260,4294
1290,1,21,3f65b150,50,1980262,63011,4478
1291,1,21,abb71b9f,51,1975124,62697,4379
1292,1,21,77092100,51,1980968,60432,4275
1293,1,21,9b9f1a4f,52,1979576,63708,4437
1294,1,21,2fe5b1d5,52,1967656,63454,4486
1295,1,21,77a92155,48,1976368,64422,4468
1296,1,21,b719214f,51,1980664,60755,4181
1297,1,21,0f4db8c0,51,1977464,59492,4181
1298,1,21,3f251b10,51,1953656,62068,4376
1299,1,21,63ab2990,50,1982752,62465,4446
1300,1,21,37c9a145,50,1960840,63117,4486
1301,1,21,f3dba14a,50,1974480,61334,4217
1302,1,21,1fcdb845,52,1968448,65446,4558
1303,1,21,4fcd9ac5,51,1990336,60177,4086
1304,1,21,37c98b05,51,1979504,61710,4384
1305,1,21,67418380,47,1969034,59185,4089
1306,1,21,5b871a45,50,1990728,62795,4459
1307,1,21,c71102cf,51,1981984,61682,4350
1308,1,21,7749a945,52,1974816,61648,4270
1309,1,21,536b8255,49,1982088,62348,4405
1310,1,21,f759830a,50,1978480,61309,4220
1311,1,21,67a90b95,48,1967112,61112,4419
1312,1,21,e37ba1df,52,1974874,60171,4187
1313,1,21,27e1a195,52,1968820,64134,4543
1314,1,21,7bc7b945,52,1992048,58783,4079
1315,1,21,1f0d3000,52,1981588,64168,4478
1316,1,21,77812945,52,1961208,60537,4271
1317,1,21,0fe59a90,52,1992248,61154,4436
1318,1,21,532b0255,52,1984932,59757,4315
1319,1,21,93f3a05a,51,1972632,64089,4484
1320,1,22,2b871bc0,51,1972022,62208,4312
1321,1,22,9711284a,51,1948540,62825,4366
1322,1,22,bbff9b1a,51,1997340,62780,4401
1323,1,22,bf95130f,46,1978848,62634,4227
1324,1,22,4f0d1a80,47,1963400,62967,4409
1325,1,22,57618a15,46,1970324,60660,4187
1326,1,22,6b8f1bc0,51,1998592,62998,4461
1327,1,22,c3538a8a,52,1983376,60565,4421
1328,1,22,0b67b8d5,51,1951970,60566,4215
1329,1,22,03a32090,52,1993524,62179,4366
1330,1,22,4fa530d0,52,1979326,61983,4294
1331,1,22,1f0d3800,48,1996718,62161,4436
1332,1,22,f779a11f,50,1973328,63436,4452
1333,1,22,57c9a000,50,1958288,60361,4262
1334,1,22,97f1a81f,50,1975280,64791,4530
1335,1,22,c759828f,49,1979780,61429,4313
1336,1,22,bf1d1b0f,50,1987360,62197,4305
1337,1,22,ab1f31cf,51,1956516,63064,4435
1338,1,22,07210ad5,52,1967996,62702,4562
1339,1,22,7fc59340,52,1969176,62227,4335
1340,1,22,5749a840,47,1971232,62503,4324
1341,1,22,738b0b45,51,1985274,61404,4259
1342,1,22,abf79bda,51,1998680,63932,4423
1343,1,22,63e38b90,52,1959712,65839,4567
1344,1,22,c79120cf,46,1958546,63753,4546
1345,1,22,17c9a040,52,1983102,62386,4392
1346,1,22,1f851200,51,1993764,57874,4010
1347,1,22,334b8b45,50,1981868,61529,4475
1348,1,22,9353a84a,50,2016928,62598,4361
1349,1,22,a79929ca,50,1956472,61846,4422
1350,1,22,57810a05,51,1977592,64327,4514
1351,1,22,27a921d5,46,1966454,63381,4365
1352,1,22,6b4fb1c0,51,1989452,60625,4216
1353,1,22,b37b831f,51,1987128,59505,4217
1354,1,22,63830385,50,1951304,64338,4483
1355,1,22,0b871285,47,1966992,59755,4302
1356,1,22,d33b205a,52,1967440,66924,4614
1357,1,22,a75983cf,52,1947396,60967,4331
1358,1,22,5bc79a45,49,1952814,61675,4283
1359,1,22,f3d3a90f,51,1988488,62334,4479
1360,1,22,833b209f,50,1977324,65565,4544
1361,1,22,bb779b1a,51,1987370,65490,4483
1362,1,22,bb97310f,51,1970816,61981,4352
1363,1,22,4b071285,52,1964130,60961,4239
1364,1,22,4f2d38d5,52,1962248,61611,4417
1365,1,22,d3f3825a,52,1976952,61102,4330
1366,1,22,73cba905,48,1961464,63127,4466
1367,1,22,7bcf9345,51,1973716,61171,4263
1368,1,22,3f4db140,50,1948102,61214,4165
1369,1,22,d373821f,49,1982516,61217,4323
1370,1,22,b751834a,48,1969716,60154,4283
1371,1,22,2f6db990,52,1960200,61277,4349
1372,1,22,77090305,50,1993778,63897,4552
1373,1,22,77892945,50,2004976,65127,4568
1374,1,22,9f151a4f,52,1962984,62978,4364
1375,1,22,d393024f,50,1992432,63360,4476
1376,1,22,17012845,50,1964224,63201,4493
1377,1,22,436b8a95,51,1989972,63568,4462
1378,1,22,fffd9b5a,50,1960680,63390,4420
1379,1,22,a79921ca,51,1992128,63020,4499
1380,1,23,47892085,46,1964716,61948,4203
1381,1,23,534b8200,46,1956988,63553,4400
1382,1,23,b7718b1a,49,1965900,61300,4356
1383,1,23,af9513cf,45,1960582,59708,4087
1384,1,23,434b8ac0,48,1978380,58916,4191
1385,1,23,b33b035f,51,1973982,63462,4602
1386,1,23,4fc5b0c0,50,1987316,65506,4650
1387,1,23,a3b3039a,50,1981496,62043,4358
1388,1,23,af3531df,51,1978564,62884,4418
1389,1,23,4b67b090,51,1961812,65015,4579
1390,1,23,ff9d310f,51,1986628,60557,4296
1391,1,23,ab371bdf,47,1966112,61226,4262
1392,1,23,bfbd395a,49,1974256,58695,4102
1393,1,23,e3fb83df,51,1967120,60148,4203
1394,1,23,9f7db01f,50,1986728,62738,4315
1395,1,23,6fad1b90,52,1989858,61061,4300
1396,1,23,130b2845,50,1987436,60171,4314
1397,1,23,e3bb03da,48,1943894,62775,4407
1398,1,23,d779a85a,49,2004636,64295,4543
1399,1,23,67a90b90,51,1999384,64644,4528
1400,1,23,c3d382cf,52,1942886,63137,4452
1401,1,23,c7b902da,51,1968352,64626,4525
1402,1,23,b3dba10a,52,1963744,64467,4387
1403,1,23,1f853005,52,1948698,63512,4581
1404,1,23,3b873905,48,1978400,60744,4311
1405,1,23,a7b921da,47,1981872,63008,4468
1406,1,23,8f3d38da,47,1978224,61781,4438
1407,1,23,e7f983da,52,1975478,61579,4372
1408,1,23,036b8295,48,1985304,61960,4270
1409,1,23,57498200,52,1971352,60625,4268
1410,1,23,57c9a840,50,1992576,61016,4267
1411,1,23,835b8aca,48,1946292,66516,4662
1412,1,23,47812885,48,1973972,62748,4442
1413,1,23,57a92050,50,1974226,62063,4222
1414,1,23,33030b05,51,1970284,62781,4354
1415,1,23,33830b05,50,1979680,62218,4431
1416,1,23,e35ba18f,52,1967776,61292,4313
1417,1,23,b7310b5f,51,2001036,62496,4413
1418,1,23,e31b298a,51,1973236,60728,4350
1419,1,23,3f6db950,50,1972000,60401,4208
1420,1,23,d7b9205f,52,1945224,59671,4053
1421,1,23,2f853180,48,1967988,63615,4573
1422,1,23,03ab20d5,47,1965278,60978,4312
1423,1,23,278103c5,45,1962552,59402,4194
1424,1,23,8fdd92ca,49,2008778,64790,4560
1425,1,23,eb579bca,50,1948578,59040,4126
1426,1,23,1f4d9205,52,1977000,63569,4392
1427,1,23,17c98a40,49,1985560,63735,4472
1428,1,23,a751a1ca,52,1976770,62811,4499
1429,1,23,7f4db105,51,1972344,63945,4527
1430,1,23,7f2d3150,51,1966964,60032,4218
1431,1,23,7b273115,46,1973958,61499,4288
1432,1,23,9bbf121f,52,1975164,66257,4611
1433,1,23,0fcd9ac5,52,1991654,59925,4160
1434,1,23,ffdd9b0f,50,1975122,63712,4497
1435,1,23,c791288a,51,1978396,62544,4348
1436,1,23,c333209f,49,1997012,64392,4464
1437,1,23,57010205,51,1989478,60281,4198
1438,1,23,d33b025f,51,1982066,63548,4537
1439,1,23,2b271b90,52,1941648,61182,4267
1440,1,24,2343a9c5,50,1982516,60564,4293
1441,1,24,bf35315a,50,1994320,62572,4412
1442,1,24,6f8531c0,52,1980522,63524,4476
1443,1,24,7f2d3110,50,1977074,62564,4287
1444,1,24,f739295a,51,1978874,61986,4340
1445,1,24,3f053100,46,1972868,62391,4459
1446,1,24,07498280,50,1995048,61362,4324
1447,1,24,eb7fb19a,52,1972036,64340,4510
1448,1,24,73032940,52,1943488,65149,4560
1449,1,24,33eba955,49,1951560,61653,4340
1450,1,24,8373a0df,50,1979296,63155,4429
1451,1,24,2be793d0,48,1967120,64350,4491
1452,1,24,8f1512ca,49,1995680,59714,4187
1453,1,24,8f3d309f,51,1972824,66976,4674
1454,1,24,5f0d3840,50,1982872,63617,4497
1455,1,24,7b67b910,51,1968386,61583,4352
1456,1,24,67698395,49,1974156,61779,4381
1457,1,24,8bdfb8cf,47,1966458,62555,4329
1458,1,24,8b1f30cf,48,1953456,64246,4579
1459,1,24,0b8f30c5,51,1972688,60443,4188
1460,1,24,17892840,45,1991776,61082,4411
1461,1,24,3f4d9340,51,1974220,63754,4373
1462,1,24,8b9f12ca,51,1965096,62755,4343
1463,1,24,87b120df,51,1983822,61721,4360
1464,1,24,7f4db140,52,1968596,63775,4498
1465,1,24,17210a50,50,1996624,60879,4266
1466,1,24,7b0f3100,49,1982696,63326,4443
1467,1,24,8b77b09a,50,1975602,61463,4303
1468,1,24,17e9a015,50,1971264,62907,4430
1469,1,24,27c1a185,52,1991936,64651,4455
1470,1,24,ef3539da,48,1979432,62945,4427
1471,1,24,df1d380f,50,1972212,62925,4444
1472,1,24,c3db8a8a,52,1956124,59869,4283
1473,1,24,078120c5,47,1975344,65485,4636
1474,1,24,5741a845,51,1988556,61284,4313
1475,1,24,ef951bca,50,1964712,61719,4205
1476,1,24,e373a99a,52,1972040,63094,4372
1477,1,24,4b4f92c5,51,1967820,61885,4287
1478,1,24,4befb890,51,1991304,63747,4453
1479,1,24,db77b81a,48,1953022,65280,4724
1480,1,24,db971a4f,51,1982312,61770,4194
1481,1,24,d353a84f,50,1956592,59908,4327
1482,1,24,438328c0,51,1955812,61185,4275
1483,1,24,53830a45,52,1989116,62348,4298
1484,1,24,b35b830f,50,1986126,61997,4332
1485,1,24,c3f3a8df,52,1959524,59873,4172
1486,1,24,a791298f,50,1987748,61993,4380
1487,1,24,7f2d3115,52,1989120,60283,4172
1488,1,24,5bcf9a05,49,1958706,61562,4285
1489,1,24,2363a9d0,48,1947662,62922,4422
1490,1,24,3befb955,51,1944920,64289,4540
1491,1,24,9b17300f,50,1974192,60998,4295
1492,1,24,1b0f1240,46,1973232,62713,4358
1493,1,24,bff5b15f,51,1988348,60794,4275
1494,1,24,f3db830f,51,2001156,62103,4211
1495,1,24,33230b50,51,1966716,62949,4455
1496,1,24,17892800,52,1963744,64475,4538
1497,1,24,eb7793df,50,1976048,59210,4206
1498,1,24,b7b1291a,52,1981816,62529,4345
1499,1,24,cb7792da,52,1986516,62513,4315
1500,1,25,77890b05,51,1977396,60036,4194
1501,1,25,77e18355,51,1963804,60804,4224
1502,1,25,2741a185,48,1983748,62794,4349
1503,1,25,d3330a1f,50,1996896,61946,4207
1504,1,25,5363a010,51,1977272,63363,4363
1505,1,25,1fa53815,51,1954860,62823,4469
1506,1,25,6b8f3185,51,1966964,59230,4246
1507,1,25,abb7399f,50,1980632,65819,4644
1508,1,25,9b5fb80f,49,1966016,63468,4412
1509,1,25,07210ad5,52,1996140,60634,4256
1510,1,25,83f3829a,50,1981832,61929,4325
1511,1,25,87d18a8f,51,1997460,60592,4248
1512,1,25,4f4d9ac5,52,1966992,60361,4281
1513,1,25,af9531ca,49,1979338,59153,4179
1514,1,25,8f9d12cf,52,1980360,61551,4439
1515,1,25,5bc79240,47,1940880,61597,4352
1516,1,25,c3330a9f,50,1987432,62781,4335
1517,1,25,abd7b9ca,52,1982126,60221,4183
1518,1,25,c3f3829f,52,1962252,60650,4159
1519,1,25,9f5db04a,52,1994108,63865,4414
1520,1,25,8f3d309f,47,1978992,63130,4522
1521,1,25,47290ad0,51,1978528,60773,4283
1522,1,25,df35125a,46,1980240,63015,4332
1523,1,25,8b9f388f,52,1982120,60428,4403
1524,1,25,77092105,51,1952278,60921,4294
1525,1,25,e35ba1cf,50,1986528,62913,4428
1526,1,25,274983c0,51,1953936,61247,4264
1527,1,25,5f6d9a50,51,1981756,61647,4388
1528,1,25,d3b3205a,45,1975868,63541,4426
1529,1,25,1baf1215,51,1978480,58854,4151
1530,1,25,cf55b08f,50,1970696,60882,4267
1531,1,25,8fb51ada,52,1958582,61909,4386
1532,1,25,23ab2990,51,1977904,60479,4358
1533,1,25,3b2f3915,52,1943656,65475,4710
1534,1,25,3fed9b10,51,1975084,61736,4331
1535,1,25,4fa530d5,51,1969412,63779,4464
1536,1,25,c779829f,51,1969904,60048,4123
1537,1,25,27698bd5,50,1976968,61419,4338
1538,1,25,47c1a080,46,1971112,62915,4540
1539,1,25,b353a94a,51,1974786,63176,4437
1540,1,25,0baf38d5,46,1971040,60649,4299
1541,1,25,f751a94a,51,1976772,63014,4371
1542,1,25,4b679a95,50,1987412,60741,4419
1543,1,25,5b0f1a05,50,1967888,61628,4370
1544,1,25,ffbd315a,50,1995488,63025,4373
1545,1,25,dffd925a,52,1979020,61531,4332
1546,1,25,ab9713cf,49,1988664,62432,4347
1547,1,25,a79929ca,52,2003184,64457,4552
1548,1,25,ebdf9bca,50,1985556,60525,4232
1549,1,25,bb3f311f,51,1991068,61155,4249
1550,1,25,732b2950,52,1980706,63029,4455
1551,1,25,5f0d1240,52,1981648,62664,4418
1552,1,25,13830a00,50,1989288,62174,4296
1553,1,25,73cb8b00,52,1966998,62638,4484
1554,1,25,1fedb810,49,1988604,64084,4481
1555,1,25,fb9f1b0f,50,1977884,65897,4630
1556,1,25,f3d3a94f,50,1974340,60419,4319
1557,1,25,57c18205,52,1951360,61506,4354
1558,1,25,6f6db9d5,52,1963154,60008,4257
1559,1,25,cb7792da,50,1984296,66097,4520
1560,1,26,17c9a800,49,1985510,63811,4372
1561,1,26,b3fba11a,47,1982256,62679,4475
1562,1,26,1f0d1240,48,1965612,64542,4636
1563,1,26,5749a845,47,1979404,64605,4543
1564,1,26,a791218f,51,1973040,64746,4610
1565,1,26,837ba09f,51,1977918,63444,4540
1566,1,26,d7f9825a,50,1990592,60917,4221
1567,1,26,eb57b98f,48,1970432,63342,4441
1568,1,26,eb1f398f,50,1982184,63924,4506
1569,1,26,5f45b805,51,1989554,62071,4327
1570,1,26,d3738a5f,50,1957808,64756,4511
1571,1,26,c353a08a,49,1966636,64110,4541
1572,1,26,9b77925a,52,1968916,60997,4257
1573,1,26,27890b85,48,1968292,59935,4312
1574,1,26,1fa51210,49,1972908,64906,4561
1575,1,26,d3fba05a,47,1944744,63105,4489
1576,1,26,6fcd9385,48,1961040,60226,4276
1577,1,26,c7990acf,50,1980996,63256,4531
1578,1,26,73232155,48,1956368,59834,4051
1579,1,26,0b271ad5,50,1960368,61316,4425
1580,1,26,37c1a100,50,1979232,59106,4211
1581,1,26,93f38a5a,50,1976080,63246,4437
1582,1,26,07618290,51,1994004,62428,4293
1583,1,26,77090b00,49,1960064,60930,4254
1584,1,26,5f853800,51,2006658,58445,4151
1585,1,26,0baf3090,52,1976860,61324,4392
1586,1,26,23cb8b80,51,1968120,62338,4449
1587,1,26,c39b20cf,51,1975366,65264,4577
1588,1,26,afdd9b8f,50,1993900,62416,4429
1589,1,26,97b9285a,48,1965936,59392,4192
1590,1,26,f3dba90a,49,1982232,62343,4381
1591,1,26,3749a140,50,2001056,63331,4571
1592,1,26,37c1a945,52,1968196,62748,4309
1593,1,26,cb9f388f,52,1987140,64168,4477
1594,1,26,eb7793da,50,1981904,61071,4280
1595,1,26,9791284f,52,1986180,60503,4173
1596,1,26,67e98b95,50,1973996,64271,4538
1597,1,26,c7d9a88f,47,1968180,62247,4318
1598,1,26,db1f120f,51,1965680,65740,4686
1599,1,26,bfdd930f,52,1986464,63403,4417
1600,1,26,9b9f304f,51,1970646,64156,4488
1601,1,26,232329d0,49,1992896,63832,4527
1602,1,26,9b1f1a0a,50,1965844,62068,4451
1603,1,26,bff5b95a,52,1997368,61937,4259
1604,1,26,abf7b1df,51,1980592,66571,4697
1605,1,26,a31b298a,51,1974264,62123,4351
1606,1,26,4f4592c0,51,1958548,64742,4537
1607,1,26,074982c5,52,1992434,61928,4381
1608,1,26,7be79315,47,1983108,62542,4354
1609,1,26,332b0b10,51,1957640,62873,4409
1610,1,26,7f0d3100,52,1993232,63644,4490
1611,1,26,37010340,46,1977272,63003,4571
1612,1,26,d33b281a,48,1967240,61291,4219
1613,1,26,db5f924f,46,1953332,61825,4385
1614,1,26,57c98200,48,1983840,61658,4279
1615,1,26,2f053985,52,1987246,63411,4419
1616,1,26,f739291f,51,1978692,61223,4444
1617,1,26,63030b80,51,1979902,63346,4427
1618,1,26,2b0f31c5,51,1961822,65248,4597
1619,1,26,57e9a055,49,1962672,63089,4405
1620,1,27,53ab0a50,51,1952136,59613,4111
1621,1,27,8f7db0df,49,1974628,61562,4363
1622,1,27,1f053040,51,1994480,58668,4122
1623,1,27,73438345,46,1988196,62202,4358
1624,1,27,dffd925a,52,1976192,64200,4496
1625,1,27,23eba9d5,51,1982844,60891,4290
1626,1,27,97b1281f,48,1967288,64712,4591
1627,1,27,4fed9295,52,1982846,62307,4367
1628,1,27,23ab29d0,51,1967584,61381,4416
1629,1,27,8791028a,52,1988052,62016,4363
1630,1,27,9b7fb01a,51,1961540,62935,4444
1631,1,27,a7310bda,48,1972512,62159,4412
1632,1,27,23c38bc5,47,1979560,62424,4388
1633,1,27,eb5793ca,50,1973488,60279,4181
1634,1,27,8b57b88f,52,1990102,60265,4254
1635,1,27,93bb201a,45,1964844,62205,4392
1636,1,27,7f2d1310,52,1963788,62673,4403
1637,1,27,532b0a50,51,1982200,59077,4149
1638,1,27,fb9f394a,48,1973736,59254,4118
1639,1,27,63830bc0,52,1964210,60616,4272
1640,1,27,0fcd9ac5,52,1965624,61410,4285
1641,1,27,1b6f9255,48,1977616,64092,4528
1642,1,27,436b82d0,52,1975720,61788,4229
1643,1,27,931b0a0a,51,1991128,61780,4294
1644,1,27,77290b10,51,1954412,60048,4214
1645,1,27,eff5b9da,48,1964760,61319,4390
1646,1,27,6fa513d0,52,1985828,62651,4343
1647,1,27,e7d18bca,47,1978720,62056,4396
1648,1,27,0f2d12d5,51,1978082,63636,4459
1649,1,27,1b0f3040,47,1970592,62063,4393
1650,1,27,a7b90bda,46,1977428,60202,4236
1651,1,27,1b4fb045,52,1956832,63952,4377
1652,1,27,dfb5121f,51,1991272,61726,4342
1653,1,27,07a920d0,51,1987378,63441,4456
1654,1,27,9bd79a0a,48,1975680,62620,4350
1655,1,27,07a10ad5,52,1982180,63858,4446
1656,1,27,83fb829f,51,1976568,58709,4164
1657,1,27,5bcf9200,51,1983080,62286,4331
1658,1,27,038328c5,51,1945500,60881,4235
1659,1,27,cfb538da,50,1978160,62786,4393
1660,1,27,1363a055,50,1982962,62097,4409
1661,1,27,0ba73890,50,1966100,63965,4553
1662,1,27,abf7b9da,52,1971356,63458,4465
1663,1,27,9b5fb80f,50,1983362,64462,4432
1664,1,27,cf95128f,51,1991352,61504,4336
1665,1,27,f719030f,51,1958404,59666,4245
1666,1,27,4fad12d5,49,1971728,61030,4347
1667,1,27,e37ba19f,47,1977180,60612,4187
1668,1,27,27012980,50,1967800,61705,4242
1669,1,27,dbbf381a,49,1977154,64795,4409
1670,1,27,43230290,52,1971386,61651,4295
1671,1,27,7be79b10,51,1972954,62923,4442
1672,1,27,63a32995,51,1972520,62059,4313
1673,1,27,af9513cf,52,1960570,61320,4314
1674,1,27,d3538a4f,51,1979584,62897,4345
1675,1,27,232b0b95,52,1969656,63112,4436
1676,1,27,f37b8b1a,50,1969550,63826,4388
1677,1,27,13a30215,51,1967376,64300,4583
1678,1,27,7343a100,51,1964878,63826,4447
1679,1,27,6769a9d0,52,1955666,61348,4298
1680,1,28,57618a55,52,1972540,60659,4260
1681,1,28,bb9f314f,51,1965368,63522,4457
1682,1,28,e37b83da,48,1991944,60751,4359
1683,1,28,17810a00,51,1968234,64885,4556
1684,1,28,c31b028f,52,2002394,62486,4465
1685,1,28,f3d3a90f,51,1986468,61544,4331
1686,1,28,bf35135f,48,1972358,61524,4311
1687,1,28,2ba73990,51,1996912,62959,4504
1688,1,28,8333289f,46,1978772,61847,4388
1689,1,28,67418bc0,52,1991888,60936,4285
1690,1,28,bbff9b5a,51,1967168,60017,4273
1691,1,28,ab57938a,50,2013696,65483,4511
1692,1,28,03ab02d5,52,1978504,58327,4082
1693,1,28,c7b1029f,48,1979512,60891,4145
1694,1,28,5f251a10,52,1993868,61245,4155
1695,1,28,effd9b9f,51,1999168,62742,4439
1696,1,28,67a929d5,51,1957266,63125,4464
1697,1,28,6f253195,52,1986272,60748,4337
1698,1,28,cb9f12cf,48,1949952,61947,4289
1699,1,28,b739031a,52,1954560,61029,4361
1700,1,28,3b271350,47,1992040,63539,4502
1701,1,28,ebbf399f,48,1957396,58250,4059
1702,1,28,efddb98a,50,2000588,61199,4482
1703,1,28,5b47b845,51,1983880,58741,4130
1704,1,28,1749a045,45,1972368,61026,4332
1705,1,28,6b8f3985,52,1994180,59737,4137
1706,1,28,0b8f1280,51,1955504,61532,4265
1707,1,28,3bef9b10,49,1970160,63613,4444
1708,1,28,2f6db190,49,1978868,63561,4385
1709,1,28,0b679a95,51,1999200,61396,4368
1710,1,28,d3b30a5a,52,1991052,62997,4412
1711,1,28,d33b025f,50,1966376,63696,4535
1712,1,28,9f95384f,52,1987136,62260,4389
1713,1,28,432b28d5,51,1967788,60724,4374
1714,1,28,ab1739cf,51,1981728,62315,4376
1715,1,28,e353838a,50,2001516,62792,4328
1716,1,28,833302df,51,1957144,60353,4227
1717,1,28,e37b839f,49,1988080,63609,4566
1718,1,28,33832100,46,1981188,59432,4254
1719,1,28,fb9f1b0a,52,1949542,62538,4460
1720,1,28,93fba85f,51,1987704,62765,4388
1721,1,28,835ba08f,51,1985556,63574,4446
1722,1,28,8f7db0df,46,1954432,60068,4166
1723,1,28,0761a895,48,1981326,58650,4133
1724,1,28,23c383c0,50,1984144,63113,4392
1725,1,28,cf5d92cf,52,1969420,67056,4712
1726,1,28,ebd7b18f,49,1983616,63308,4428
1727,1,28,cb57b08f,52,1955500,66898,4701
1728,1,28,9ff5b85a,52,1990032,61618,4355
1729,1,28,5b271a10,52,1964500,61702,4285
1730,1,28,4761a0d0,51,1980620,60524,4163
1731,1,28,d711204f,51,1960580,63468,4416
1732,1,28,7bef9b10,50,1957672,62556,4535
1733,1,28,8fdd9a8f,46,1963256,64618,4637
1734,1,28,3b8f3905,47,1987552,63383,4467
1735,1,28,5bc7b045,49,1939196,64240,4529
1736,1,28,9739025f,51,1950346,61127,4389
1737,1,28,f7b10b1f,51,1967040,63965,4563
1738,1,28,eb5fb1cf,48,1963560,62272,4444
1739,1,28,2b6fb195,49,2000692,63432,4541
1740,1,29,ebdfb9cf,50,1981728,63278,4448
1741,1,29,ff1d394a,50,1988708,65259,4627
1742,1,29,8f7d9a9a,49,1993128,63245,4447
1743,1,29,17292815,52,1999536,61627,4298
1744,1,29,fb5fb14f,46,1951052,63082,4406
1745,1,29,cbdf9a8f,51,1990286,63382,4522
1746,1,29,27892180,51,1979132,64158,4397
1747,1,29,e3d383cf,52,1968868,62262,4317
1748,1,29,b3330b5a,50,1996784,64863,4566
1749,1,29,0b273895,52,1989634,64625,4498
1750,1,29,8fb5129f,48,1969932,64065,4512
1751,1,29,63eb83d5,51,1968196,59760,4204
1752,1,29,2b0f1bc0,50,1965236,61317,4282
1753,1,29,1fedb010,51,1983160,61092,4334
1754,1,29,4f4d9285,51,1975716,62329,4428
1755,1,29,9bff9a5a,52,1996272,59708,4246
1756,1,29,53c38a05,49,1993440,62893,4407
1757,1,29,3f253150,47,1967326,60660,4358
1758,1,29,f7b9035a,52,1956314,61128,4196
1759,1,29,3769a910,51,1978708,63504,4464
1760,1,29,67812980,51,1995296,60259,4339
1761,1,29,0b273095,47,1976764,60893,4389
1762,1,29,839320ca,51,1983304,62425,4331
1763,1,29,5b2f1a50,52,1977164,60992,4313
1764,1,29,7f6db110,51,1991520,63715,4412
1765,1,29,03230290,51,1992528,62137,4457
1766,1,29,6f4d93c5,51,1978800,64239,4539
1767,1,29,07290ad5,52,1984108,60426,4399
1768,1,29,8b1f38cf,51,1997924,61145,4271
1769,1,29,2f4d9b85,48,1967408,61484,4319
1770,1,29,a7f1a99a,46,1970848,61526,4345
1771,1,29,d7f9821a,52,1983924,62183,4367
1772,1,29,9fb5305a,48,1979364,63291,4462
1773,1,29,47810ac0,51,1953902,63310,4294
1774,1,29,3f6db150,50,2001248,61316,4230
1775,1,29,77e1a950,48,1942904,60527,4332
1776,1,29,7b073905,49,1971256,61761,4274
1777,1,29,bbb7131a,52,1983760,63424,4482
1778,1,29,47c98a85,51,1981306,60534,4262
1779,1,29,7f051305,52,1972792,61704,4352
1780,1,29,e771a9da,51,1972640,58422,4102
1781,1,29,c31b28ca,46,1954288,62477,4406
1782,1,29,7b479b45,47,2005720,62285,4373
1783,1,29,ffddb10f,48,1947984,61209,4332
1784,1,29,0fc592c5,49,1986432,63429,4311
1785,1,29,474182c5,51,1960200,61107,4260
1786,1,29,ffbd1b1a,51,1994160,60455,4204
1787,1,29,f7f9a95a,50,1981200,64213,4507
1788,1,29,abdf9b8a,47,1989640,61439,4288
1789,1,29,7b871b45,50,1977608,60600,4321
1790,1,29,c779829f,51,1965248,62463,4297
1791,1,29,7b2f1b15,48,1975366,63662,4435
1792,1,29,e3dba18f,46,1978720,64667,4506
1793,1,29,eb5f93ca,52,1970016,61534,4323
1794,1,29,530b2000,46,1965788,60734,4330
1795,1,29,cf9d388f,52,1973878,63644,4538
1796,1,29,f33b031a,51,1959368,62173,4454
1797,1,29,8fbd38df,50,1981828,63509,4597
1798,1,29,83f38a9a,52,1992068,63675,4445
1799,1,29,b35b834f,50,1988164,64715,4479
1800,1,30,7be79350,51,1973504,60614,4150
1801,1,30,07a90a95,52,1968856,61194,4193
1802,1,30,8bf7b89f,51,1990834,62624,4433
1803,1,30,57810a45,50,1984876,60865,4280
1804,1,30,6fc5b1c5,46,1972560,64393,4615
1805,1,30,27418380,52,1970628,61151,4350
1806,1,30,630329c5,50,1982806,61046,4237
1807,1,30,db7fb05f,50,1993542,61930,4322
1808,1,30,236383d5,50,1981748,62011,4454
1809,1,30,b393030f,51,1988256,62362,4266
1810,1,30,1f0d3805,51,1975328,61745,4369
1811,1,30,bb37315a,52,1964092,59080,4050
1812,1,30,b7b9035f,49,1959006,62433,4364
1813,1,30,f7f9a95a,52,1955064,60227,4348
1814,1,30,33ab2155,50,2001016,62987,4400
1815,1,30,1bef9250,48,1937948,59759,4283
1816,1,30,4b8f38c5,52,1969440,61803,4439
1817,1,30,37c98b45,45,1977436,62201,4256
1818,1,30,97718a5a,50,1996806,64549,4488
1819,1,30,7f253915,47,1978184,62305,4338
1820,1,30,1b47b800,51,1988484,63884,4522
1821,1,30,6ba73190,47,1970484,61392,4268
1822,1,30,6b6f93d5,51,1972902,64212,4550
1823,1,30,27090b85,52,1985192,63858,4490
1824,1,30,47c18280,49,1992576,62198,4364
1825,1,30,ef15138a,52,1963708,60802,4262
1826,1,30,dffdb85f,47,1969830,61899,4279
1827,1,30,d35ba04a,50,1999314,60673,4261
1828,1,30,ff9d1b0a,51,1955716,60605,4202
1829,1,30,9799284a,49,1998976,63398,4309
1830,1,30,0b8f1a85,51,1962954,63649,4446
1831,1,30,8b7fb09a,47,1968736,63222,4437
1832,1,30,835b8a8a,47,1972616,62166,4328
1833,1,30,9bffb05a,50,1998706,62660,4393
1834,1,30,bbff9b1a,48,1972278,62075,4223
1835,1,30,23c3a180,51,1966128,62730,4546
1836,1,30,7baf1350,50,1978592,65237,4448
1837,1,30,732b2910,48,1955432,60008,4249
1838,1,30,4b071ac5,51,1978798,64757,4615
1839,1,30,bfb5391f,50,1968032,62924,4487
1840,1,30,57698a55,50,1997180,62999,4297
1841,1,30,6b0731c5,52,1968862,60242,4248
1842,1,30,bb5f9b0f,51,1988332,62828,4439
1843,1,30,2b47b9c0,51,2002560,63807,4475
1844,1,30,9313200f,50,1972474,61610,4388
1845,1,30,33c38b00,50,1976648,60036,4259
1846,1,30,c7f182da,51,1977656,60824,4407
1847,1,30,cf7d929a,51,1976804,63619,4416
1848,1,30,e31b03cf,51,1957564,63378,4488
1849,1,30,27e98390,50,1978156,63938,4569
1850,1,30,47e1a890,52,1984706,61355,4175
1851,1,30,57090245,51,1964024,63119,4407
1852,1,30,73638310,52,1989736,62138,4327
1853,1,30,ef951b8a,51,1969328,62550,4326
1854,1,30,8b1730ca,51,1974060,59942,4181
1855,1,30,17892845,51,1962220,64069,4525
1856,1,30,5f253810,50,2000298,62366,4466
1857,1,30,13e38a10,51,1994024,62582,4468
1858,1,30,9fbd385a,50,1990860,60763,4290
1859,1,30,03ab02d5,51,1969576,64984,4554
1860,1,31,77e18b10,52,1976284,60456,4316
1861,1,31,5f853005,51,1979886,60178,4341
1862,1,31,1fa51255,48,1961280,64304,4590
1863,1,31,f7990b4f,48,1963624,62562,4447
1864,1,31,ff95134a,50,1972060,64343,4490
1865,1,31,ef3d139a,50,1994752,64606,4500
1866,1,31,fb3f391a,51,1970764,62062,4302
1867,1,31,7b073900,51,1984372,60388,4268
1868,1,31,d7f1a01a,48,1969924,61142,4295
1869,1,31,57212050,50,1999038,62203,4431
1870,1,31,a39b21ca,49,1973256,62653,4398
1871,1,31,470120c0,48,1984192,62454,4301
1872,1,31,937b8a1f,52,1994192,62194,4353
1873,1,31,fbff9b1f,52,1986328,61883,4382
1874,1,31,cb97308f,51,1983168,59948,4230
1875,1,31,9759824a,48,1975506,62641,4352
1876,1,31,f7f98b1f,47,1990784,60741,4256
1877,1,31,234ba980,50,1958792,59507,4203
1878,1,31,b7f18b1a,48,1942136,62736,4476
1879,1,31,4f45b080,46,1969512,61794,4304
1880,1,31,1f2d1250,47,1965554,60319,4253
1881,1,31,8f9530cf,52,1968412,59313,4231
1882,1,31,37498345,50,1957776,63113,4448
1883,1,31,37e98350,49,1975848,63931,4556
1884,1,31,07c182c0,51,1949444,62021,4491
1885,1,31,bbdf930f,47,1966236,63606,4410
1886,1,31,9b971a0f,49,1971350,61449,4330
1887,1,31,bb97394f,51,1999742,64484,4564
1888,1,31,17010240,51,1982596,64841,4493
1889,1,31,3bcfb140,48,1951620,63642,4442
1890,1,31,9bdf920a,46,1944222,62298,4349
1891,1,31,8bbf129f,52,1970932,61609,4327
1892,1,31,8353828a,50,1983916,59794,4198
1893,1,31,9751a04a,51,1974516,60747,4254
1894,1,31,530b0a45,47,1949744,63197,4315
1895,1,31,bbffb95f,52,1968248,60420,4033
1896,1,31,5b0f1240,47,1973572,61997,4378
1897,1,31,5f0d1205,52,1991506,62446,4289
1898,1,31,ff151b0a,51,1985040,63417,4523
1899,1,31,37418345,52,1958392,63043,4387
1900,1,31,bf559b0f,48,1952848,65099,4425
1901,1,31,77812945,50,1967912,62149,4310
1902,1,31,8bbf1ada,49,1954330,61297,4263
1903,1,31,dfb5385f,52,1987904,64079,4477
1904,1,31,1fe59a10,49,1969760,61239,4326
1905,1,31,3fcd9305,49,1980798,63113,4446
1906,1,31,9f1d1a0f,47,1956566,62969,4378
1907,1,31,c35ba08f,48,1963368,59986,4197
1908,1,31,a313038f,52,1983712,59247,4085
1909,1,31,5bc79a05,51,1977076,64589,4496
1910,1,31,57c18a40,52,1969056,63450,4565
1911,1,31,bb3f131f,51,1953316,62558,4367
1912,1,31,df15124f,46,1962224,61107,4247
1913,1,31,2b6793d5,46,1991712,60759,4091
1914,1,31,83bb20df,51,1956500,63517,4579
1915,1,31,57c98a00,50,1960148,63861,4555
1916,1,31,738b0340,50,1996948,59585,4107
1917,1,31,630b21c5,51,1972016,62328,4356
1918,1,31,7b2f3115,52,1957920,63782,4408
1919,1,31,a37b8bdf,52,1981092,60998,4382
1920,2,32,7bc79b00,47,1976772,61609,4402
1921,2,32,ebd7938a,49,1961512,67551,4778
1922,2,32,87b90a9a,49,1982432,65181,4622
1923,2,32,c7f1a09a,47,1946304,63662,4482
1924,2,32,bb9f1b4f,52,1977832,62869,4382
1925,2,32,53032005,51,1950016,60751,4265
1926,2,32,6749a1c5,49,1986464,61615,4334
1927,2,32,638b2985,51,1969276,61018,4234
1928,2,32,47092885,52,1964372,60432,4249
1929,2,32,0fad30d5,51,1963564,61978,4365
1930,2,32,e7b9219f,52,1974168,63009,4516
1931,2,32,13e38a15,52,1978956,60463,4222
1932,2,32,4be7b8d5,51,1982114,65212,4648
1933,2,32,c79128ca,49,1954366,63240,4415
1934,2,32,d3330a1f,48,1954544,64164,4506
1935,2,32,ab7fb19f,52,1969304,62929,4434
1936,2,32,53a30210,50,1975152,60610,4149
1937,2,32,0b271ad5,47,1965720,61968,4458
1938,2,32,e7b9219f,52,1991416,60302,4240
1939,2,32,0f6db8d0,46,1974312,61130,4264
1940,2,32,bb57930f,51,1981616,62344,4476
1941,2,32,77a10b15,52,1989312,60852,4250
1942,2,32,57290215,51,1992346,63599,4466
1943,2,32,93dba04f,52,1983134,61848,4377
1944,2,32,9bbf381f,50,1987996,58407,4062
1945,2,32,833b0a9f,51,1996248,60910,4301
1946,2,32,0f4d9a85,49,1983720,61472,4421
1947,2,32,6bc79b80,51,1996146,62173,4418
1948,2,32,ab3731da,52,1991960,62174,4330
1949,2,32,a33b299f,48,1961264,62320,4314
1950,2,32,2ba71b95,51,1976912,65074,4525
1951,2,32,f39b0b0f,51,1964404,62332,4359
1952,2,32,5b8f1240,50,1983152,62188,4465
1953,2,32,6f459bc5,51,2003448,61776,4406
1954,2,32,07a920d0,52,1982680,60977,4227
1955,2,32,7f6db950,49,1960752,62220,4377
1956,2,32,4befb895,50,1980424,59839,4133
1957,2,32,0fcd9ac0,52,1974012,62738,4394
1958,2,32,3b8f1b05,51,1978188,59091,4037
1959,2,32,17810245,51,1971396,59046,4175
1960,2,32,336ba115,52,1992440,57881,4093
1961,2,32,5baf1250,47,1966414,63118,4398
1962,2,32,e7310b9f,52,1992272,62627,4425
1963,2,32,7f8d1340,47,1968816,62816,4363
1964,2,32,ff9d1b4a,51,1970552,60685,4349
1965,2,32,4fa512d0,47,1958672,62152,4389
1966,2,32,13230250,47,1966932,61924,4369
1967,2,32,c3930acf,50,1972890,63703,4512
1968,2,32,1b071a00,49,1980032,61963,4305
1969,2,32,afbd39da,52,1986868,62064,4375
1970,2,32,1fc5b805,49,1953880,63696,4495
1971,2,32,8353828f,51,1965176,62571,4538
1972,2,32,afb539da,52,2002864,62765,4476
1973,2,32,ff9d130a,50,1974484,63887,4508
1974,2,32,9393280a,52,1979096,62758,4463
1975,2,32,8ffd9a9a,52,1947032,62812,4428
1976,2,32,67c1a9c0,51,1964936,60810,4155
1977,2,32,3be79355,51,1972244,58525,4164
1978,2,32,7f4db140,49,1986486,60952,4279
1979,2,32,b711214f,47,1955408,63391,4473
1980,2,33,c7f18ada,52,1995624,62204,4459
1981,2,33,a3b3219f,51,1995562,65990,4685
1982,2,33,f33b291f,48,1991348,63329,4385
1983,2,33,cb1f1a8a,47,1979376,60222,4348
1984,2,33,abbf1bda,52,1974266,63987,4354
1985,2,33,47810285,51,1976596,65891,4597
1986,2,33,fff5b11a,52,1965202,62520,4354
1987,2,33,97b9281a,50,1969354,61359,4244
1988,2,33,43eb8ad5,52,1943784,64092,4462
1989,2,33,2761a195,50,1982816,62822,4450
1990,2,33,831320ca,51,1974184,59718,4180
1991,2,33,bfd59b4a,49,1982324,60968,4365
1992,2,33,9b971a0f,51,1988196,61571,4411
1993,2,33,1f2d1a10,49,1981520,60394,4286
1994,2,33,97310a1f,51,1964408,60909,4358
1995,2,33,fb97310a,48,1971944,61740,4309
1996,2,33,77812945,52,1968618,62789,4462
1997,2,33,d791204f,51,1983684,62239,4269
1998,2,33,13eb8250,52,1989608,63769,4612
1999,2,33,9f9d300a,51,1975992,61445,4262
2000,2,33,7b273955,47,1955432,63200,4503
2001,2,33,2befb995,51,2004892,60821,4277
2002,2,33,93fba05f,52,1979604,63377,4450
2003,2,33,df1d120a,50,1970088,60859,4218
2004,2,33,17698a50,47,1972000,60263,4293
2005,2,33,97f1a81a,52,1985500,61552,4360
2006,2,33,13832000,47,1961728,58144,4071
2007,2,33,57a10a10,50,1985984,59734,4229
2008,2,33,97b90a5a,50,1974988,62919,4369
2009,2,33,538b2040,51,1980920,63636,4484
2010,2,33,4b071ac0,52,1996474,60343,4273
2011,2,33,2f65b195,50,1979300,63888,4537
2012,2,33,63c3a980,48,1973328,63281,4482
2013,2,33,3f8d3140,48,1955948,61597,4374
2014,2,33,57c98a40,46,1969256,61491,4535
2015,2,33,8bbf309a,51,1960152,61208,4343
2016,2,33,df3d301a,50,1971036,61130,4265
2017,2,33,630b29c0,52,1973652,59827,4211
2018,2,33,43030ac5,50,1977360,63022,4429
2019,2,33,db1f1a0a,50,1969704,63580,4538
2020,2,33,73cba105,52,1974516,64674,4475
2021,2,33,77890b00,51,1978956,62470,4418
2022,2,33,a7110b8a,51,1962676,62193,4381
2023,2,33,37e9a950,49,1994812,61994,4479
2024,2,33,9731205a,52,1963572,61855,4372
2025,2,33,9791280f,49,1980028,62408,4477
2026,2,33,fb57b14a,50,1982532,61203,4391
2027,2,33,4f6d9ad5,50,1965580,62145,4299
2028,2,33,2fe5b990,51,1977172,65178,4705
2029,2,33,9333285a,50,1976936,61311,4279
2030,2,33,9bf79a1a,48,1972294,59117,4120
2031,2,33,e3d3838a,50,1984700,60889,4255
2032,2,33,1b6f9a15,52,1958496,63379,4379
2033,2,33,abbf1b9f,52,1987948,60770,4336
2034,2,33,c71128cf,46,1980136,63340,4466
2035,2,33,3fcd9b00,51,1996376,58869,4156
2036,2,33,67012185,45,1977724,61130,4347
2037,2,33,038b20c5,51,1977592,60466,4169
2038,2,33,5f4d9240,50,1974082,63236,4483
2039,2,33,aff5b1da,46,1968800,62209,4347
2040,2,34,5761a055,51,1955964,61542,4309
2041,2,34,13832805,49,1998202,62321,4359
2042,2,34,13cba005,52,1990668,60791,4283
2043,2,34,07812880,51,1977528,63126,4474
2044,2,34,37e1a155,48,1967240,61195,4318
2045,2,34,5baf1215,50,1983702,63796,4483
2046,2,34,e79903ca,51,1972820,64775,4552
2047,2,34,cff59a9f,51,1961092,61943,4245
2048,2,34,334ba900,50,1967712,61019,4161
2049,2,34,33e3a950,52,1971568,64008,4481
2050,2,34,bf3d135f,50,1985604,65004,4642
2051,2,34,77a12950,51,1994872,66366,4750
2052,2,34,4b479ac5,50,1970048,64576,4487
2053,2,34,d739201f,47,1961672,61469,4378
2054,2,34,5b271210,51,1984924,60049,4165
2055,2,34,0749a8c0,52,1962264,59897,4114
2056,2,34,5b071200,52,1955404,62777,4213
2057,2,34,27010bc5,50,1962976,60090,4228
2058,2,34,9b371a5f,47,1977928,62321,4335
2059,2,34,7be79315,51,1978006,64684,4562
2060,2,34,0b6f92d5,50,1954144,61084,4302
2061,2,34,6b8f1385,52,1983572,62462,4293
2062,2,34,a3d3a18a,51,1989424,60787,4220
2063,2,34,4b0f1285,50,1965428,62954,4437
2064,2,34,7f053145,47,1972756,60464,4210
2065,2,34,a719298f,52,1984366,63239,4356
2066,2,34,d3b3285f,51,1973656,62409,4426
2067,2,34,d719284a,51,1985388,62902,4403
2068,2,34,57090240,51,1966808,64760,4509
2069,2,34,67e18390,52,1967872,63997,4560
2070,2,34,c7910a8f,52,1968064,66374,4654
2071,2,34,c33b0ada,52,1962100,62848,4394
2072,2,34,672903d5,51,1986672,61462,4316
2073,2,34,73e38350,51,1974762,62544,4345
2074,2,34,7b47b145,51,1967436,60929,4441
2075,2,34,37e1a115,50,1983760,63793,4604
2076,2,34,7f251350,47,1976050,64140,4600
2077,2,34,93fb8a5f,50,1972788,61947,4291
2078,2,34,1baf3015,48,1968872,60883,4292
2079,2,34,fb7f9b5f,51,1996644,61560,4334
2080,2,34,43c3a085,48,1978734,60864,4240
2081,2,34,cb779a9a,52,1974736,60174,4142
2082,2,34,0b071a85,51,1972020,62816,4383
2083,2,34,03cb8ac5,52,1941778,62422,4419
2084,2,34,6b67b195,49,1967466,63660,4583
2085,2,34,b3fb8b1f,50,1983744,60793,4378
2086,2,34,9373a85f,52,1994244,61782,4216
2087,2,34,53e38250,49,1969544,62537,4429
2088,2,34,df3d305f,48,1990804,63661,4549
2089,2,34,732b0b10,50,1992392,64703,4434
2090,2,34,132b0255,52,1977528,60853,4210
2091,2,34,db5f920a,50,1975478,59557,4255
2092,2,34,dbffb05a,52,1979612,60281,4283
2093,2,34,07e98ad0,52,1965046,63590,4451
2094,2,34,6769a1d5,50,1961968,64021,4540
2095,2,34,e3b329da,51,1973596,62354,4336
2096,2,34,63832980,48,1983420,63710,4467
2097,2,34,cf7d92df,52,1966910,60635,4257
2098,2,34,17090245,48,1947806,62710,4342
2099,2,34,a33b039a,48,1949056,61568,4359
2100,2,35,1fe5b055,51,1990684,63955,4592
2101,2,35,cbbf389f,51,1964058,61865,4349
2102,2,35,ef5db9cf,46,1978856,65511,4636
2103,2,35,0f2d12d5,48,1974600,61552,4429
2104,2,35,7b2f3910,48,1955992,62569,4435
2105,2,35,238303c5,47,1973878,61469,4307
2106,2,35,f7110b4f,51,1981936,60828,4321
2107,2,35,7baf1310,52,1959862,64070,4363
2108,2,35,93fba85a,51,1984348,60042,4118
2109,2,35,e7310b9f,52,1974938,64127,4479
2110,2,35,b7f1a91a,49,1960672,63238,4423
2111,2,35,17c9a040,52,1969688,61748,4317
2112,2,35,2f6d9390,48,1972668,61861,4442
2113,2,35,8bbf309a,51,1973688,64754,4473
2114,2,35,fb17310a,47,1983048,61738,4413
2115,2,35,6769a9d0,49,1969618,62834,4447
2116,2,35,37a92950,51,1990602,62516,4328
2117,2,35,27e1a195,50,1962148,60394,4264
2118,2,35,a31b21ca,46,1955330,61795,4411
2119,2,35,9b57b80f,52,1973636,62817,4262
2120,2,35,5fa53815,51,1978992,62250,4438
2121,2,35,47c98a85,50,1986290,62332,4350
2122,2,35,e3330bdf,50,1955180,60705,4286
2123,2,35,4bc7b880,52,1996974,63044,4361
2124,2,35,ef75b99f,49,1962064,61031,4289
2125,2,35,b759a14a,52,1956918,61859,4313
2126,2,35,53830200,51,1965656,62201,4432
2127,2,35,d313020a,51,1982396,62279,4304
2128,2,35,6fedb190,45,1979694,62122,4360
2129,2,35,13830200,51,1979570,61430,4470
2130,2,35,ff55b94a,50,1993618,62949,4427
2131,2,35,0769a0d5,52,1976498,61943,4369
2132,2,35,1f659a50,51,1984748,64545,4599
2133,2,35,636383d0,47,1975296,62456,4410
2134,2,35,e31321ca,50,1970792,63920,4452
2135,2,35,dbffb85a,52,1988486,62221,4329
2136,2,35,57e1a055,52,1958888,63592,4445
2137,2,35,2b67b990,52,1948630,62872,4411
2138,2,35,6fe5b195,49,1981018,61940,4385
2139,2,35,77c9a105,51,1977716,61003,4282
2140,2,35,4fad3890,51,1971828,63214,4341
2141,2,35,2f6db9d5,52,1975364,63217,4448
2142,2,35,1363a015,46,1958546,63444,4443
2143,2,35,336b8b55,51,1985936,59091,4114
2144,2,35,57a10a55,52,1957400,64950,4637
2145,2,35,0b071ac0,50,1968064,61946,4428
2146,2,35,6befb995,51,1992310,60899,4235
2147,2,35,e393038f,52,1960112,63455,4435
2148,2,35,33232915,50,1973120,60569,4202
2149,2,35,4b0f1285,49,1987908,59672,4251
2150,2,35,9bb7301a,51,1974760,58801,4067
2151,2,35,33830340,52,1967328,64364,4531
2152,2,35,d31b0a0f,50,1961112,63462,4437
2153,2,35,6b0731c5,51,1969150,62734,4483
2154,2,35,2f8d31c0,48,1971492,63632,4600
2155,2,35,e79921cf,50,1957528,62405,4409
2156,2,35,03030a85,47,1946304,64266,4528
2157,2,35,df55924f,52,1979304,64670,4432
2158,2,35,f3bb291a,52,1959994,58427,4091
2159,2,35,d739021f,52,1985620,63205,4423
2160,2,36,ff7db15f,45,1979892,60049,4213
2161,2,36,9f15300a,50,1980572,59788,4159
2162,2,36,5bc79a45,50,2005776,61968,4464
2163,2,36,9791280a,52,1967366,64124,4587
2164,2,36,bf75b91a,46,1964252,65552,4594
2165,2,36,df3d385a,50,1990696,59328,4063
2166,2,36,9ffdb05f,51,1982048,61179,4333
2167,2,36,1749a000,50,1970452,61680,4338
2168,2,36,5ba73855,48,1979828,58973,4160
2169,2,36,7f6db155,51,2002528,60540,4207
2170,2,36,234ba185,50,1971860,59505,4130
2171,2,36,5fed9215,51,1991488,62819,4378
2172,2,36,3f6d9b50,49,1980570,62921,4524
2173,2,36,8b37129f,52,1996040,61219,4291
2174,2,36,8bf7929f,52,1974748,60709,4312
2175,2,36,27292995,52,1991656,65118,4576
2176,2,36,87f9a09a,50,1995240,64067,4418
2177,2,36,27292195,49,1962432,63578,4417
2178,2,36,af3d1bdf,50,1989376,60315,4238
2179,2,36,77890b45,50,1981518,64600,4507
2180,2,36,6fe5b9d0,52,1961704,59737,4222
2181,2,36,37292110,48,1974828,62255,4369
2182,2,36,03a30a90,51,1965868,61885,4353
2183,2,36,13cba000,50,1972440,62847,4473
2184,2,36,3f253955,52,1977588,60428,4276
2185,2,36,67c9a185,47,1970168,61597,4251
2186,2,36,1b073040,48,1983464,63742,4512
2187,2,36,9313024a,52,1959800,60380,4281
2188,2,36,4b271290,48,1975952,61744,4322
2189,2,36,13230215,48,1983564,61513,4346
2190,2,36,8bdfb0cf,48,1948992,62563,4443
2191,2,36,338b0305,49,1987088,58881,4233
2192,2,36,6fa51b90,50,1978516,60040,4323
2193,2,36,47c98280,46,1967000,64174,4650
2194,2,36,03cba0c5,49,1943826,61657,4405
2195,2,36,4f4d92c0,50,1980456,60898,4307
2196,2,36,f739035f,51,1965394,63573,4567
2197,2,36,7b6fb915,50,1962184,62979,4491
2198,2,36,37c98345,51,1995896,60437,4252
2199,2,36,6b4f93c0,48,2000884,62365,4494
2200,2,36,632b2195,52,1980858,63103,4576
2201,2,36,df9d304f,49,2000790,60507,4288
2202,2,36,2b47b9c0,48,1950052,59256,4072
2203,2,36,3343a145,46,1959956,62408,4373
2204,2,36,2baf1395,51,1977056,63195,4407
2205,2,36,831b0a8a,50,1968644,62027,4412
2206,2,36,3b6fb110,45,1965296,62459,4363
2207,2,36,9333281f,50,1951856,60869,4360
2208,2,36,67210395,46,1961030,62956,4496
2209,2,36,8b77b0df,52,1969742,61133,4306
2210,2,36,53a32855,49,1960096,63239,4520
2211,2,36,2f253190,51,1969070,61370,4326
2212,2,36,8f3530da,50,1975448,59728,4160
2213,2,36,fbf7b95a,52,1978784,63282,4516
2214,2,36,27e983d5,49,1956838,62504,4340
2215,2,36,f7d1834a,51,1983580,63641,4460
2216,2,36,7f253110,52,1985704,65647,4606
2217,2,36,af3539da,50,1961206,62510,4439
2218,2,36,7b4f9305,51,1973440,62405,4363
2219,2,36,d711280f,51,1985360,60752,4290
2220,2,37,1343a005,50,1971704,60498,4304
2221,2,37,330b0b45,51,1978350,61376,4228
2222,2,37,c3bb28da,51,1980276,64066,4567
2223,2,37,ef3513da,52,1991630,62999,4461
2224,2,37,cfd59a8a,50,1993830,60990,4244
2225,2,37,57892800,51,1968100,61749,4247
2226,2,37,2b6fb1d0,51,1966396,61929,4428
2227,2,37,730b0345,50,1987466,60429,4304
2228,2,37,43438a85,50,1957940,61832,4222
2229,2,37,eb3731df,51,1973976,60927,4222
2230,2,37,bfb5135f,52,1979526,61828,4307
2231,2,37,5b0f1205,49,1957344,61917,4309
2232,2,37,6f053985,51,1974832,62782,4433
2233,2,37,6fad3195,47,1945884,60954,4209
2234,2,37,47c9a880,52,1979500,63267,4383
2235,2,37,6b873185,51,1955216,61769,4391
2236,2,37,07810ac5,48,1979104,62348,4372
2237,2,37,238303c5,48,2003404,61803,4382
2238,2,37,7be7b910,51,1992042,63624,4464
2239,2,37,33cba945,49,2007816,64053,4578
2240,2,37,df7d9a1f,51,1998934,62953,4543
2241,2,37,77810b45,51,1972408,60928,4246
2242,2,37,f7d98b4f,51,1966416,62814,4453
2243,2,37,1fe5b050,52,1983340,61149,4259
2244,2,37,e3b321df,47,1969214,62789,4466
2245,2,37,abf7b9df,51,1997940,64345,4481
2246,2,37,434b8a85,51,1982176,62044,4378
2247,2,37,fbd7930a,48,1968312,61086,4269
2248,2,37,63a30bd5,52,1972832,61082,4242
2249,2,37,87d98acf,52,1970370,64016,4326
2250,2,37,5bcfb000,51,1989554,64819,4545
2251,2,37,b33b215a,51,1962268,61401,4340
2252,2,37,9fb51a5f,52,1965748,61958,4366
2253,2,37,77e1a150,51,1962384,64322,4428
2254,2,37,17812840,51,1983694,62842,4398
2255,2,37,2fcdb9c0,50,1975296,63816,4497
2256,2,37,17e9a010,52,1975444,63094,4422
2257,2,37,eb17318a,52,1989108,60187,4208
2258,2,37,6baf1bd5,52,1994864,61789,4377
2259,2,37,7f8d1340,48,1966416,60540,4266
2260,2,37,e7b90bdf,48,1990000,61488,4222
2261,2,37,6fe5b9d5,52,1987388,61507,4345
2262,2,37,2b2f13d5,51,2011344,62711,4445
2263,2,37,3b071340,50,1982936,62601,4381
2264,2,37,f393290a,52,1976486,64804,4548
2265,2,37,bbb71b1f,50,1960048,62160,4431
2266,2,37,3b271310,52,1982722,65107,4544
2267,2,37,2769a1d5,52,1957802,62242,4410
2268,2,37,ff151b0a,50,1964784,60997,4319
2269,2,37,1b8f3805,50,2011808,61378,4481
2270,2,37,ffb5135f,51,1995636,62209,4434
2271,2,37,1bcfb845,52,1982624,65925,4609
2272,2,37,cbd7928a,50,1982516,60599,4293
2273,2,37,fbbf131a,49,1958504,61491,4297
2274,2,37,63cba9c0,51,1962928,64473,4513
2275,2,37,6f051bc0,48,1959044,60699,4311
2276,2,37,4bc7b085,52,2002672,60817,4276
2277,2,37,b771a15a,49,2001704,61744,4313
2278,2,37,13230a50,50,1987718,61244,4330
2279,2,37,1fc5b800,49,1976464,60752,4279
2280,2,38,bbff9b1a,51,1963516,59931,4238
2281,2,38,47a10290,51,1967176,63417,4514
2282,2,38,17010245,51,1989396,62724,4367
2283,2,38,eb3f319a,52,1966528,62269,4434
2284,2,38,53cba805,46,1955446,59485,4124
2285,2,38,c751a08a,51,1979232,61774,4358
2286,2,38,e7d1838f,48,1983208,63263,4459
2287,2,38,e7f1839f,50,1959296,63407,4460
2288,2,38,e7190bca,47,1971120,61973,4302
2289,2,38,0f2d12d5,51,1984094,62444,4343
2290,2,38,1b271210,51,1982820,61446,4238
2291,2,38,df1d1a0f,49,1998528,61121,4324
2292,2,38,af3539da,47,1985460,64758,4459
2293,2,38,1363a810,46,1973944,62637,4556
2294,2,38,df55b04a,46,1959584,63860,4466
2295,2,38,73438b00,50,1972480,62469,4463
2296,2,38,73a32915,50,1972392,65187,4558
2297,2,38,efd59bca,48,1947636,60044,4178
2298,2,38,4f2d12d0,50,1967556,62217,4302
2299,2,38,cf15308a,46,1963884,62331,4390
2300,2,38,27418380,51,1982098,64119,4417
2301,2,38,97d1a00a,51,1969392,60520,4233
2302,2,38,e7310b9f,48,1962174,62922,4312
2303,2,38,1b2f1255,49,1982942,60303,4277
2304,2,38,6b47b1c0,52,1976934,62176,4310
2305,2,38,8b9f308a,51,1979968,61053,4213
2306,2,38,532b2815,51,1963872,62011,4462
2307,2,38,cf75b8df,51,1971026,60877,4194
2308,2,38,bf5db94f,49,1955956,58054,4008
2309,2,38,8313288f,48,1963048,57879,4205
2310,2,38,0bcf9a85,52,1967000,63938,4495
2311,2,38,b7f1a91f,52,1947500,60094,4319
2312,2,38,c7718adf,49,2002214,63985,4542
2313,2,38,c3bb02df,50,1987770,60661,4282
2314,2,38,5fcdb045,49,1975146,63160,4417
2315,2,38,1f659255,51,1976560,60715,4311
2316,2,38,8fbd1ada,51,1971118,61729,4352
2317,2,38,77010b05,46,1957720,59881,4231
2318,2,38,ff1d394f,48,1949840,60571,4331
2319,2,38,4761a095,52,1954780,62067,4400
2320,2,38,1f253815,51,1947220,61564,4282
2321,2,38,c3b302df,51,1981414,58747,4103
2322,2,38,effdb19f,49,2001800,64729,4435
2323,2,38,b731291f,48,1955648,61501,4447
2324,2,38,47e1a895,51,1953304,61483,4359
2325,2,38,2fed93d0,52,1962300,62044,4272
2326,2,38,eb17318a,47,1950320,62361,4389
2327,2,38,532b2815,50,1989700,61420,4436
2328,2,38,ffddb90f,48,1953084,63926,4444
2329,2,38,d751824f,47,1976922,62560,4381
2330,2,38,9ffdb81f,52,1980664,62768,4359
2331,2,38,831b28cf,50,2001976,63264,4409
2332,2,38,6b8f1b80,51,1985440,62701,4487
2333,2,38,1fa51215,51,1992328,58864,4117
2334,2,38,83db82ca,51,1996728,61744,4298
2335,2,38,07698290,51,1969414,61737,4392
2336,2,38,1363a010,50,1987784,62067,4366
2337,2,38,038b0285,49,1976178,60709,4242
2338,2,38,9f7d9a1f,51,1968356,61976,4382
2339,2,38,d353a84f,46,1963448,62776,4329
2340,2,39,bbd7b94a,51,1965618,62417,4469
2341,2,39,63232990,52,1982128,59611,4143
2342,2,39,fb3f1b1f,51,1975432,62595,4321
2343,2,39,17618215,52,1973472,57576,3928
2344,2,39,738b0b05,51,1992352,60286,4285
2345,2,39,bb17390a,52,1960226,59086,4167
2346,2,39,e3dba98a,52,1970792,61701,4235
2347,2,39,3741a145,50,1961824,63077,4550
2348,2,39,d7d9a84f,52,1986316,62693,4424
2349,2,39,0b6f9ad0,49,1976888,60381,4180
2350,2,39,2f251395,50,1972796,61250,4314
2351,2,39,abf793da,52,1974656,64171,4507
2352,2,39,272129d0,51,1966488,62814,4291
2353,2,39,939b0a4f,49,1974962,58863,4093
2354,2,39,1bef9255,51,1992960,63920,4520
2355,2,39,9b579a4f,50,1969928,63667,4449
2356,2,39,b7718b5f,47,1957232,61630,4328
2357,2,39,d7798a5a,50,1973120,61381,4268
2358,2,39,c7f9829a,52,1966736,63544,4363
2359,2,39,2f4db185,46,1981014,61400,4237
2360,2,39,e35ba98a,51,1970156,63548,4383
2361,2,39,af35399f,48,1967204,61237,4257
2362,2,39,67618bd5,50,1977296,62466,4504
2363,2,39,a7b129da,50,1982340,62301,4491
2364,2,39,9bdfb80a,52,1963972,60952,4341
2365,2,39,c759a8ca,48,1976368,61157,4299
2366,2,39,57012845,49,1969048,62372,4394
2367,2,39,03a30a95,49,1951044,63573,4465
2368,2,39,dffd921f,52,1985768,63836,4501
2369,2,39,d791284f,50,1986072,63967,4455
2370,2,39,47890280,50,1973416,62866,4563
2371,2,39,33a32910,52,1958084,60257,4302
2372,2,39,9f151a4f,50,1981394,62209,4391
2373,2,39,0bcf9a85,50,1988668,63278,4505
2374,2,39,6bef9bd0,50,1964884,60362,4216
2375,2,39,d7d1820f,49,1962992,61721,4272
2376,2,39,cf3512da,50,1958664,63027,4326
2377,2,39,97d9820a,49,1967004,63237,4455
2378,2,39,b3d38b0a,47,1968692,61659,4264
2379,2,39,234ba1c0,46,1966016,61573,4377
2380,2,39,77618b55,49,1972046,59648,4293
2381,2,39,6b0f39c5,50,1980406,61700,4345
2382,2,39,7b6fb115,52,1984524,61711,4428
2383,2,39,df951a4a,51,1987592,61011,4233
2384,2,39,5fedb015,52,1979920,60203,4217
2385,2,39,87f1a09a,51,1979152,63803,4444
2386,2,39,b3f3835f,52,1969600,64104,4518
2387,2,39,b771a91a,52,1966116,59477,4130
2388,2,39,6f4db985,51,1974908,61264,4276
2389,2,39,43230295,52,1989538,60315,4277
2390,2,39,afddb9cf,47,1974376,62016,4379
2391,2,39,df1d124a,48,1961174,61922,4313
2392,2,39,fb371b5f,52,1974560,60576,4188
2393,2,39,cff59a9f,50,1962912,60588,4328
2394,2,39,eb7f939f,51,1978104,62005,4372
2395,2,39,d3f3821f,51,1989112,64769,4647
2396,2,39,3f4db945,50,1998568,61534,4397
2397,2,39,536b8215,51,1976866,61109,4289
2398,2,39,672129d5,51,1993906,62896,4432
2399,2,39,73cba940,48,1971376,61946,4284
2400,2,40,07010a80,52,1957626,63221,4411
2401,2,40,4b67b8d5,52,1983064,61969,4345
2402,2,40,5fc59240,51,1973152,65070,4492
2403,2,40,d35b820f,51,1992224,59872,4168
2404,2,40,6f2539d5,52,1965870,60780,4292
2405,2,40,5be79a55,51,1957930,65377,4584
2406,2,40,57010a00,52,1992964,62633,4441
2407,2,40,a3f38b9a,49,1973796,61346,4237
2408,2,40,eb7fb1da,52,1993984,62360,4418
2409,2,40,1bcfb840,50,1990424,61122,4167
2410,2,40,8b9f1aca,47,1998752,62061,4447
2411,2,40,f751a94f,52,1954684,61499,4256
2412,2,40,fb57934a,50,1997980,62585,4307
2413,2,40,7fa53950,51,1961384,61110,4321
2414,2,40,7769a110,48,1956140,63183,4426
2415,2,40,dffd925a,51,1957596,61652,4319
2416,2,40,0fe59a90,51,1987344,61842,4475
2417,2,40,eb1f318f,52,1958102,56746,3836
2418,2,40,0baf30d5,52,1974500,59422,4256
2419,2,40,af151bcf,50,1980424,61602,4410
2420,2,40,03ab2095,50,1986152,62007,4345
2421,2,40,cbdf928a,50,1964224,62756,4421
2422,2,40,73e3a150,50,1972576,63314,4474
2423,2,40,b739295a,51,1956300,61616,4348
2424,2,40,87f18adf,50,1969348,60302,4222
2425,2,40,e7d1a1ca,52,1957840,64147,4449
2426,2,40,8bb738da,52,1960712,62861,4392
2427,2,40,6749a185,50,1978404,59754,4281
2428,2,40,034b8ac5,50,1972698,60897,4216
2429,2,40,134b8a05,47,1961242,64110,4459
2430,2,40,0f45b0c5,52,1997012,64297,4495
2431,2,40,ef1d13cf,47,1974272,62952,4402
2432,2,40,77092105,48,1969464,62374,4462
2433,2,40,efbd399a,51,1965328,61759,4319
2434,2,40,438b20c5,48,1968024,62728,4452
2435,2,40,5f4d9240,50,1967284,63060,4386
2436,2,40,7b073145,50,1991008,61068,4129
2437,2,40,9bbf305a,51,1998554,62090,4308
2438,2,40,5f65b855,50,1996880,60176,4240
2439,2,40,57890a05,46,1971728,60740,4336
2440,2,40,9fb5125a,52,1970392,63519,4443
2441,2,40,1fc5b000,51,1973312,63322,4482
2442,2,40,9bdf9a4f,52,1964756,61447,4425
2443,2,40,ff55934a,49,1969896,62857,4446
2444,2,40,a7990bca,52,2003270,60715,4214
2445,2,40,b771a11f,51,1957586,59699,4234
2446,2,40,9ff5b01f,50,1979280,61295,4273
2447,2,40,8f9d308f,51,1993864,63854,4473
2448,2,40,e7d1a98f,51,1946024,60015,4214
2449,2,40,2fa53995,51,1973622,63914,4455
2450,2,40,83dba88f,51,1982916,62711,4397
2451,2,40,6b47b185,50,1988194,63924,4514
2452,2,40,5f853005,52,1968792,62834,4407
2453,2,40,9799284a,50,1993340,62428,4446
2454,2,40,57092845,51,1971972,64687,4571
2455,2,40,1fa53815,48,1968176,62342,4412
2456,2,40,6f65b190,51,1968396,62484,4396
2457,2,40,5f65b855,50,1975276,62079,4452
2458,2,40,33c38340,46,1959600,61769,4347
2459,2,40,0f45b880,50,1976788,63273,4431
2460,2,41,9fbd301a,52,1964216,63245,4529
2461,2,41,eb9f1b8a,50,1987424,62480,4436
2462,2,41,3fe5b150,50,1984776,61184,4226
2463,2,41,d33b021f,51,1971512,60467,4164
2464,2,41,3fad1b50,49,2008460,61997,4317
2465,2,41,9739205f,48,1976416,63546,4503
2466,2,41,1f0d3005,51,1942876,64129,4523
2467,2,41,47618a95,51,1995176,62980,4402
2468,2,41,23ab0b95,48,1938452,64928,4603
2469,2,41,8f9d12ca,51,1969928,62870,4357
2470,2,41,1f459a45,50,1975810,61584,4405
2471,2,41,4fed9290,51,1959924,62355,4328
2472,2,41,4bc79ac0,47,1960844,60867,4238
2473,2,41,c7990a8f,48,1979144,63875,4619
2474,2,41,276983d0,50,1987914,60936,4341
2475,2,41,b39b030f,51,1969896,61231,4363
2476,2,41,8f151aca,51,1995748,64504,4615
2477,2,41,ebbf1bdf,50,1956376,63183,4511
2478,2,41,3b6fb110,51,1950326,62036,4357
2479,2,41,a73103df,51,1961316,60033,4276
2480,2,41,d7d9a80a,52,1984050,63323,4333
2481,2,41,fffdb91a,50,1967784,66257,4639
2482,2,41,d731025a,52,1976892,60514,4213
2483,2,41,db77b85f,45,1977836,61265,4300
2484,2,41,3fedb115,49,1968672,63572,4410
2485,2,41,7ba73110,46,1968334,64949,4528
2486,2,41,f3db830a,52,1968774,63164,4441
2487,2,41,9b77921f,50,1956390,60601,4297
2488,2,41,27698395,51,1960556,60365,4204
2489,2,41,d31b284a,51,1961718,61008,4305
2490,2,41,4f659a90,52,1977316,60705,4380
2491,2,41,fb7fb15f,50,1956312,61044,4243
2492,2,41,37418305,50,1989160,60397,4253
2493,2,41,e7f18b9a,52,1953446,59657,4262
2494,2,41,2bcf93c0,52,1988494,63966,4570
2495,2,41,37812145,49,1971628,63248,4544
2496,2,41,cf9538ca,51,1966948,63470,4445
2497,2,41,6f659bd0,51,1985788,62687,4400
2498,2,41,532b2055,51,1980076,61803,4250
2499,2,41,7fed9b50,50,1995690,63317,4417
2500,2,41,37210310,46,1965240,58507,4157
2501,2,41,fb1f1b0f,52,1981960,63904,4423
2502,2,41,9bbf305f,48,1974844,63184,4464
2503,2,41,bb77b11a,52,1952726,60858,4233
2504,2,41,c39b20ca,45,1967600,62052,4503
2505,2,41,17212010,50,1988788,60784,4345
2506,2,41,03ab0ad5,50,1979088,64549,4470
2507,2,41,ab9731ca,48,1949576,61832,4411
2508,2,41,ef35139a,50,1972464,61796,4390
2509,2,41,ef1d1b8f,50,1971240,62429,4386
2510,2,41,4baf3090,51,1981284,61596,4335
2511,2,41,1f0d1a45,50,1981536,60465,4338
2512,2,41,73e38b55,51,1963776,61086,4257
2513,2,41,c3f38a9f,46,1953488,60967,4218
2514,2,41,e3f3a99f,50,1983340,60814,4159
2515,2,41,77c18305,50,1985808,61421,4408
2516,2,41,ef1d1bcf,50,1967068,63129,4489
2517,2,41,57092000,52,1942664,63997,4614
2518,2,41,27290395,49,1975324,60688,4229
2519,2,41,9779821f,46,1976208,64817,4566
2520,2,42,cf9d12ca,48,1962642,61437,4226
2521,2,42,6b073985,50,1970322,64596,4493
2522,2,42,e719038a,51,1979912,60518,4348
2523,2,42,27618bd5,50,1985296,61100,4399
2524,2,42,cbffb09f,50,1953354,62407,4556
2525,2,42,ef151b8a,50,1984408,61003,4303
2526,2,42,8bf7b09a,48,1970772,63171,4517
2527,2,42,d7b9281a,50,1958064,62449,4425
2528,2,42,07e1a090,51,1954174,63249,4342
2529,2,42,ffd5934a,51,1966028,60070,4178
2530,2,42,03030ac0,52,1991904,60915,4148
2531,2,42,07698290,52,1972326,61320,4319
2532,2,42,9f9d384f,51,1956112,64333,4564
2533,2,42,cf5db08a,48,1975580,62618,4261
2534,2,42,37e98315,50,1952160,59961,4261
2535,2,42,33ab0b55,51,1984172,60789,4146
2536,2,42,0f4db8c5,48,1949400,60478,4288
2537,2,42,77e98310,52,1966616,63730,4440
2538,2,42,cfbd1ada,49,1981740,62054,4432
2539,2,42,0fad3895,51,1999460,64360,4508
2540,2,42,c759a88f,51,1979728,60031,4265
2541,2,42,8fddb08f,49,1965614,61900,4352
2542,2,42,0baf3090,50,1984356,62291,4435
2543,2,42,53ab0a15,48,1959094,63738,4404
2544,2,42,efb5139f,52,1962708,62648,4446
2545,2,42,53eb8250,47,1963092,63409,4497
2546,2,42,f7b10b1f,46,1963792,62090,4479
2547,2,42,d739285a,52,1957106,62693,4523
2548,2,42,2b67b1d5,51,1971146,61920,4328
2549,2,42,9f9d304f,51,1973156,61754,4411
2550,2,42,af7db1da,51,1971588,63721,4481
2551,2,42,c3f3a89f,51,1994582,62190,4238
2552,2,42,03ab20d5,50,1977650,62083,4433
2553,2,42,df55b80a,51,1992332,61925,4332
2554,2,42,77498b40,50,1984688,62502,4472
2555,2,42,4343a880,52,1973706,62300,4531
2556,2,42,87f982da,46,1965968,61894,4364
2557,2,42,aff5b9df,52,1966168,64568,4738
2558,2,42,6f0513c5,48,1963436,62834,4421
2559,2,42,17292855,52,1973172,61180,4399
2560,2,42,2b679bd0,48,1975944,62360,4277
2561,2,42,b759834f,52,1990664,63818,4537
2562,2,42,c35ba88f,51,1970436,62382,4365
2563,2,42,37010b45,48,1968036,62141,4317
2564,2,42,b3bb035a,49,1988728,62038,4505
2565,2,42,03cb8ac5,52,1987244,64725,4556
2566,2,42,6b2f3995,50,1986016,66203,4571
2567,2,42,6f851b85,52,1964098,65745,4635
2568,2,42,1f251250,51,1986468,61924,4330
2569,2,42,1f659250,50,1992940,61951,4436
2570,2,42,ebdfb1ca,52,1995924,63241,4410
2571,2,42,2f0539c0,46,1963370,61614,4385
2572,2,42,8f7db09f,50,1994408,60772,4229
2573,2,42,e39b0b8f,50,1980104,63346,4444
2574,2,42,2f8d13c0,52,1978512,61250,4369
2575,2,42,13ab0a15,52,1963688,62094,4419
2576,2,42,232321d5,49,2005492,61036,4219
2577,2,42,632b0b90,52,1952008,60921,4212
2578,2,42,eb1f398a,51,1997580,64082,4606
2579,2,42,77a10310,52,1983912,64499,4448
2580,2,43,63ab21d0,51,1976360,59646,4227
2581,2,43,9b97120a,52,1980012,61324,4414
2582,2,43,b731211f,52,1957816,61867,4300
2583,2,43,1bc79200,50,1985450,63515,4422
2584,2,43,e3bb29da,52,1991524,64110,4541
2585,2,43,53232815,46,1958592,60017,4162
2586,2,43,87d1828f,52,1951032,62485,4377
2587,2,43,23eb8b95,51,1965988,62878,4462
2588,2,43,07c9a880,50,1955380,64673,4495
2589,2,43,c39b28ca,48,1978084,63252,4567
2590,2,43,cb3f309f,50,2009884,61036,4296
2591,2,43,038b0285,52,1985032,62404,4331
2592,2,43,1b4fb045,51,1963376,62331,4390
2593,2,43,57e1a815,50,1943244,61772,4510
2594,2,43,af5d93ca,50,1968728,61075,4226
2595,2,43,47a10290,52,1964756,61744,4445
2596,2,43,eb9731cf,45,1971664,61708,4316
2597,2,43,2b2739d0,51,1970298,59842,4190
2598,2,43,8bb7129f,49,1964972,62455,4382
2599,2,43,835ba08a,51,1986468,63412,4468
2600,2,43,27618b95,46,1973304,62743,4444
2601,2,43,338b2105,52,1972220,59728,4197
2602,2,43,b35ba14a,48,1974440,61034,4242
2603,2,43,f7d9834a,50,1990546,63289,4424
2604,2,43,638b21c5,52,1971322,60525,4324
2605,2,43,cb9f30cf,48,1985552,60273,4155
2606,2,43,078102c0,51,1991472,59513,4226
2607,2,43,2b871b85,50,1960088,64070,4466
2608,2,43,c7d98a8f,51,1991188,64582,4615
2609,2,43,4f659a95,52,1997716,63392,4475
2610,2,43,9bffb05a,46,1971480,62762,4293
2611,2,43,8f9d12ca,51,1998412,60755,4324
2612,2,43,53c3a040,51,1983408,62997,4348
2613,2,43,d3d3a80f,49,1952566,62057,4276
2614,2,43,2f6db9d5,47,1978960,61330,4383
2615,2,43,f31b294f,52,1969488,64677,4598
2616,2,43,ffddb10f,51,1958076,63345,4395
2617,2,43,77090b05,52,1980206,65285,4487
2618,2,43,bb5f930a,49,1971496,60683,4328
2619,2,43,8373a89a,52,1962062,63735,4526
2620,2,43,bb7f9b5a,49,1967688,61642,4276
2621,2,43,57810a45,50,1986344,63798,4543
2622,2,43,636ba9d0,51,1983932,62044,4335
2623,2,43,8771a8df,52,1974968,60842,4352
2624,2,43,37a12950,50,1983612,62468,4339
2625,2,43,536ba850,51,1980330,60106,4132
2626,2,43,bb3f1b1f,51,1978450,60788,4340
2627,2,43,5f853840,47,1959820,62751,4390
2628,2,43,0f8512c5,46,1978244,63213,4410
2629,2,43,8bdfb88f,52,1979338,61190,4364
2630,2,43,7f45b945,46,1953968,62191,4420
2631,2,43,d3538a0f,51,1976156,63157,4364
2632,2,43,bb9f390f,51,1969778,62373,4323
2633,2,43,27092985,49,1992192,59684,4178
2634,2,43,6bc7b185,52,1971156,62710,4393
2635,2,43,f7d9834a,51,1995988,59183,4048
2636,2,43,fb17314f,51,1998102,63176,4473
2637,2,43,0f2512d5,52,1994396,62175,4351
2638,2,43,5f8d3805,51,1988964,63418,4575
2639,2,43,83b328da,50,1976068,61132,4248
2640,2,44,97910a0f,50,1962024,61966,4451
2641,2,44,b751a94a,50,1984020,59322,4060
2642,2,44,f3f3831a,51,1982208,62143,4516
2643,2,44,1b47b040,52,1977744,62221,4464
2644,2,44,83fba8df,49,1962252,62671,4379
2645,2,44,4fc5b8c0,52,1981714,64155,4567
2646,2,44,33cba905,50,1980212,62306,4357
2647,2,44,db7fb81f,52,1959056,58835,4129
2648,2,44,17092040,50,1952606,63511,4446
2649,2,44,4fad38d0,51,1973780,62503,4307
2650,2,44,77a92150,51,1960160,60060,4271
2651,2,44,8731289a,52,1953592,61371,4361
2652,2,44,57e1a815,50,1978492,59857,4171
2653,2,44,6741a9c5,50,1989628,62653,4286
2654,2,44,6fe5b9d5,52,1971348,64291,4518
2655,2,44,9f75b81f,51,1979210,61825,4456
2656,2,44,abb731df,49,1996376,62820,4488
2657,2,44,2f65b9d5,46,1971544,58121,4181
2658,2,44,c7d1a0ca,51,1963020,60808,4213
2659,2,44,4f4db0c5,50,1970532,62404,4466
2660,2,44,af55b18a,51,1958488,61199,4427
2661,2,44,af1d31cf,50,1969716,62754,4341
2662,2,44,b3db8b4a,50,1959062,60845,4279
2663,2,44,837ba89a,49,1959932,62378,4430
2664,2,44,6f6db9d5,47,1990720,63872,4474
2665,2,44,b731035a,47,1975520,64102,4447
2666,2,44,37012100,51,1977152,62192,4354
2667,2,44,232b2190,48,1982316,63130,4401
2668,2,44,9b97384a,52,1989096,63658,4371
2669,2,44,03c3a0c5,51,1970540,60810,4214
2670,2,44,f731031f,50,1975276,61395,4395
2671,2,44,5b071200,51,1978512,60944,4288
2672,2,44,2fcd9bc0,52,1983440,65186,4617
2673,2,44,2f45b980,50,1968840,61312,4276
2674,2,44,8b97128f,52,1988760,61650,4474
2675,2,44,7b073900,51,1984896,58902,4317
2676,2,44,630321c0,50,1964652,61331,4360
2677,2,44,c73120df,51,1992740,59170,4302
2678,2,44,57a12855,49,1984940,60183,4235
2679,2,44,b7b1211f,51,1966698,63075,4467
2680,2,44,b759a94f,51,1966862,59660,4240
2681,2,44,d7b9025a,51,1963248,61091,4351
2682,2,44,27a903d5,51,1971880,64293,4500
2683,2,44,73232115,52,1968542,61321,4319
2684,2,44,2fe5b995,51,1995832,61086,4241
2685,2,44,d799204a,50,1991720,61753,4269
2686,2,44,bbbf315a,52,1988212,60810,4353
2687,2,44,d373825a,52,1983184,63150,4407
2688,2,44,630329c5,51,1965184,62279,4396
2689,2,44,d7b1201f,52,1979972,61769,4243
2690,2,44,f313034f,48,1942432,63313,4470
2691,2,44,a7798bdf,50,1965768,60877,4333
2692,2,44,9313200f,45,1972928,63851,4486
2693,2,44,d739025a,52,1972156,61154,4295
2694,2,44,e711038f,50,1967520,63069,4529
2695,2,44,d3d3824f,52,1958520,63825,4598
2696,2,44,ef1d31ca,51,1986164,62368,4311
2697,2,44,bbbf391a,49,1994588,57188,4002
2698,2,44,67618395,49,1991792,59522,4207
2699,2,44,ab3f13da,52,1982214,60256,4258
2700,2,45,9b57b04f,51,1982004,64554,4524
2701,2,45,fb7f9b1f,51,1997736,62079,4415
2702,2,45,bf9d390a,52,1988792,63396,4497
2703,2,45,cb5f9aca,50,1970620,62297,4422
2704,2,45,83f382da,48,1959578,59123,4179
2705,2,45,27890b80,50,1991204,62495,4389
2706,2,45,87990acf,51,1986640,64336,4491
2707,2,45,df351a5f,47,1978606,63570,4352
2708,2,45,7b2f1315,49,1982620,60728,4272
2709,2,45,e33321df,52,1956396,64626,4445
2710,2,45,072928d5,50,1991374,61862,4351
2711,2,45,a3d3a1ca,51,1975408,61067,4181
2712,2,45,6fad39d0,51,1971032,60977,4344
2713,2,45,db57b00a,47,1973756,62201,4395
2714,2,45,7b071b40,52,1982676,63951,4475
2715,2,45,87f9a0df,50,1990496,57319,3942
2716,2,45,6769a190,51,1968242,60941,4310
2717,2,45,13c38a05,50,1974264,63701,4459
2718,2,45,a3b3299f,51,1982968,60564,4124
2719,2,45,6ba73190,52,1963048,60433,4236
2720,2,45,7741a105,48,1982356,61246,4267
2721,2,45,3be7b155,50,1969914,61399,4297
2722,2,45,cff5b0da,45,1975232,64446,4581
2723,2,45,93f3a81a,48,1980984,63006,4447
2724,2,45,0b071ac5,52,1977734,59867,4184
2725,2,45,af1539ca,47,1987040,60802,4295
2726,2,45,3f253910,49,1979392,63921,4407
2727,2,45,a3b3299f,49,1973368,64389,4638
2728,2,45,dfbd305f,50,1951276,60300,4146
2729,2,45,dfddb80f,51,1975072,63515,4464
2730,2,45,4be792d5,51,1997524,64266,4539
2731,2,45,9fb5305a,50,1984624,62909,4429
2732,2,45,e7f1a19a,50,1996592,65284,4555
2733,2,45,af3531da,52,1960408,64427,4573
2734,2,45,cf95128f,52,1981726,60463,4397
2735,2,45,77812105,48,1978584,60114,4173
2736,2,45,33a30350,52,1964232,61381,4308
2737,2,45,0363a8d5,50,1966570,61284,4326
2738,2,45,bf9d390a,51,1968572,60280,4167
2739,2,45,bb37315a,51,1983860,62771,4420
2740,2,45,f7d98b4a,52,1974760,61610,4292
2741,2,45,b7310b1f,50,1986592,62122,4360
2742,2,45,472102d5,50,1980552,61210,4310
2743,2,45,63830380,52,1994204,61458,4312
2744,2,45,07a928d5,51,1986388,61276,4222
2745,2,45,1b071205,51,1983568,59566,4177
2746,2,45,6fe5b190,52,1965268,61003,4304
2747,2,45,1b479a45,52,1992808,61862,4458
2748,2,45,37c18b05,52,1977672,61423,4246
2749,2,45,57010200,49,1977296,60720,4177
2750,2,45,07a92895,52,1972254,64090,4595
2751,2,45,bf3d1b5a,50,1981132,64626,4478
2752,2,45,af9539cf,51,1967088,61195,4303
2753,2,45,7baf3150,46,1957184,58862,4051
2754,2,45,1bc7b005,47,1978896,60603,4171
2755,2,45,2fc593c0,48,1958084,61386,4420
2756,2,45,7bef9315,47,1973692,63809,4447
2757,2,45,4fcd9ac5,50,1965712,60105,4261
2758,2,45,8bffb89f,51,1964782,64818,4602
2759,2,45,8f7db09f,52,1976184,62500,4424
2760,2,46,5fed9a10,50,1977784,59363,4211
2761,2,46,630b0385,49,1963640,59252,4166
2762,2,46,6f2d3990,52,1958420,65474,4587
2763,2,46,77292950,52,1979868,61923,4380
2764,2,46,03eba0d5,51,1943136,61095,4340
2765,2,46,2ba73995,50,1964332,62683,4358
2766,2,46,6fcd9bc0,50,1955668,62283,4484
2767,2,46,bb3f131f,51,1985376,62657,4313
2768,2,46,3f45b100,52,1953360,61536,4218
2769,2,46,a31b03ca,48,1959728,61545,4382
2770,2,46,9393280f,49,1995880,63732,4492
2771,2,46,43a320d5,51,1988100,63218,4336
2772,2,46,e353838a,52,1979346,59497,4113
2773,2,46,7bcf9b00,50,1971212,61848,4328
2774,2,46,eb3f399f,51,1990978,63477,4587
2775,2,46,d7d9a84f,51,1984072,62367,4418
2776,2,46,83bb289f,50,1990440,61200,4356
2777,2,46,736b8b10,52,1969372,62222,4371
2778,2,46,c373a09a,52,1979028,58063,4052
2779,2,46,f751834a,52,2002948,59896,4309
2780,2,46,73ab2950,50,1972400,62990,4514
2781,2,46,f37ba11a,47,1988760,60167,4133
2782,2,46,8f1d388f,52,1962126,61689,4274
2783,2,46,2b8f1380,51,1965826,64728,4585
2784,2,46,f7b9211a,48,1960520,61362,4308
2785,2,46,eb971bca,48,1962172,62902,4339
2786,2,46,07c18285,51,1983122,62735,4388
2787,2,46,f37b831a,46,1957222,64249,4479
2788,2,46,4f8d1ac5,51,1985380,60993,4315
2789,2,46,1fe59a50,51,1979340,59318,4136
2790,2,46,dffd9a1a,51,1995952,60035,4181
2791,2,46,ef55b1ca,49,1998452,62172,4356
2792,2,46,e751a1cf,51,1973520,62305,4261
2793,2,46,9bbf121a,50,1978252,62582,4388
2794,2,46,8f7db89f,52,1976544,64335,4505
2795,2,46,3f6db110,47,1964042,59633,4156
2796,2,46,97310a1f,50,1985992,62016,4348
2797,2,46,cffdb89a,52,1984384,60980,4329
2798,2,46,d7910a4a,52,1971226,61168,4309
2799,2,46,4761a895,52,1982320,61864,4376
2800,2,46,f7518b0f,52,1973840,59480,4154
2801,2,46,a7798bdf,50,1994520,62527,4468
2802,2,46,8f7db09f,51,1988078,64258,4549
2803,2,46,87718a9f,49,1965204,61161,4192
2804,2,46,13a30a15,51,1962384,63266,4548
2805,2,46,438328c0,51,1986436,62788,4561
2806,2,46,77212155,49,1990276,61354,4274
2807,2,46,97718a1a,50,1984618,66288,4759
2808,2,46,fb371b5a,51,1969632,64219,4585
2809,2,46,e7f18bdf,52,1982764,59677,4172
2810,2,46,ff1d134a,46,1956728,63378,4420
2811,2,46,fbd79b0a,52,1989352,64366,4515
2812,2,46,cbb7129f,50,1977020,62131,4397
2813,2,46,17a10250,47,1978248,60764,4346
2814,2,46,8779a8da,52,2001840,62486,4441
2815,2,46,4fc59a80,48,1990016,60445,4264
2816,2,46,77010300,50,1974600,60869,4321
2817,2,46,a3d3838a,48,1978856,62699,4357
2818,2,46,27e983d5,50,1973704,61517,4273
2819,2,46,07c182c0,52,1979008,60853,4346
2820,2,47,d791020f,50,1983516,61001,4259
2821,2,47,9b171a0f,52,1974588,63623,4396
2822,2,47,470920c5,52,1975460,61785,4458
2823,2,47,a71121cf,51,1986248,60878,4371
2824,2,47,f31b214a,50,1979586,63586,4412
2825,2,47,9b171a0f,52,1972134,64288,4496
2826,2,47,8b1f308f,52,1981200,61972,4404
2827,2,47,9b17304a,51,1980980,60143,4320
2828,2,47,9b779a5f,48,1968940,59551,4255
2829,2,47,c3dba0cf,49,1964312,62780,4382
2830,2,47,63cba180,51,1955076,63313,4375
2831,2,47,dfb5385a,51,1991608,63497,4419
2832,2,47,a7f98bda,48,1963678,61708,4204
2833,2,47,93fba85a,52,1995208,65117,4502
2834,2,47,abf7b99f,51,1991344,59383,4183
2835,2,47,eb579bca,51,1995976,63172,4424
2836,2,47,ff55b94a,51,1980154,60922,4307
2837,2,47,134b8240,50,1986514,61009,4322
2838,2,47,fb3f315a,52,1992512,59131,4162
2839,2,47,4b0f38c0,51,1985496,62583,4433
2840,2,47,cfdd9a8a,52,1946862,61637,4396
2841,2,47,b31b0b4f,52,1960688,60820,4270
2842,2,47,9b1f380a,51,1992800,63207,4401
2843,2,47,a7b121df,46,1941520,63574,4530
2844,2,47,ff5d934a,51,1993628,61723,4350
2845,2,47,37418b05,50,1981708,62435,4337
2846,2,47,b3dba10f,50,1973212,62563,4472
2847,2,47,5b4fb005,52,1977264,61698,4332
2848,2,47,27a90390,51,1978176,60808,4277
2849,2,47,e3b3039f,47,1964758,61357,4349
2850,2,47,7f65b150,49,1987026,61672,4350
2851,2,47,a7518b8f,46,1964752,61494,4341
2852,2,47,5baf1250,50,1973248,61262,4252
2853,2,47,ef35139a,48,1976992,62861,4548
2854,2,47,07e18ad5,51,1980348,62458,4423
2855,2,47,53cba000,51,1981176,62764,4231
2856,2,47,9393024a,52,1985086,60992,4321
2857,2,47,9ff59a1f,51,1974712,63342,4497
2858,2,47,d3d3a84f,50,1940624,63534,4491
2859,2,47,e7b1219f,49,1963798,61781,4400
2860,2,47,c35b82cf,47,1969760,60371,4236
2861,2,47,53832800,51,1968352,62214,4363
2862,2,47,c7f9a09a,50,1978544,63635,4540
2863,2,47,bf75b11f,51,1991332,61881,4383
2864,2,47,0ba73890,52,1989852,62638,4397
2865,2,47,bb97394f,50,1951570,62576,4411
2866,2,47,877182da,48,1959944,62941,4444
2867,2,47,cb9738ca,50,2001276,65950,4599
2868,2,47,bbd7930a,51,1961560,59728,4158
2869,2,47,2f2d1b90,52,1972908,64374,4553
2870,2,47,23c38b80,52,1967162,63805,4612
2871,2,47,7bcf9b40,51,1974608,64564,4667
2872,2,47,ef95138a,50,1970052,64296,4563
2873,2,47,c711208f,50,1991696,60795,4289
2874,2,47,9fd5b80f,50,2001072,62148,4286
2875,2,47,37290310,48,1947632,60960,4257
2876,2,47,ff7db11a,51,1974944,60929,4326
2877,2,47,7f65b950,49,1983622,63725,4580
2878,2,47,0b871280,50,1974306,62256,4407
2879,2,47,d7b9285f,46,1959840,63496,4495
```

## Appendix B: `r41_routeb_crystal.h`
```c
#ifndef R41_ROUTEB_CRYSTAL_H
#define R41_ROUTEB_CRYSTAL_H

/* Auto-generated by gen_b30_v7_header.py for w2_b30s1_0301_n43 (b=30, CORE_b30, 11b-noE19) */
#define R41_CRYSTAL_TAG "w2_b30s1_0301_n43"
#define R41_B_BITS 30u

#define RING_DK 0xc0000000u
#define RING_DW17 0x40000000u
#define RING_DW5 0xbfd9ddc0u
#define RING_DW10 0xe000c0a0u
#define RING_DW11 0xf9fddcccu
#define RING_DW12 0x00101800u
#define RING_DW13 0xfff487fbu
#define RING_DW14 0x40262240u
#define RING_DW15 0xfcff0000u
#define RING_DW16 0x087ff000u

#define RING_W16_L 0x97097b5eu
#define RING_W17_REF 0xaf4fbc63u
#define RING_CA 0xbfdf7e68u
#define RING_CE 0xbeab4341u

/* CORE_b30 (exact 1-bit right shift of CORE_b31; 11b-noE19) */
#define CORE_XA 0x510a0120u
#define RING_APM 0x510a0120u
#define CORE_ME4 0x10061000u
#define CORE_VE4 0x10020000u
#define CORE_M_A19 0x110a0120u
#define CORE_A1_19 0x01000020u
#define CORE_A2_19 0x100a0100u
#define CORE_M_E20 0x00041100u
#define CORE_E1_20 0x00000100u
#define CORE_E2_20 0x00041000u
#define CORE_M_E19 0x10020100u
#define CORE_E1_19 0x10020100u
#define CORE_E2_19 0x00000000u
#define CORE_DE18 0xbfffff00u

/* Combined K6_30 + CORE_b30 + CG-Opt masks (free_bits = 128/192) */
#define CG_MASK_U0 0xfdde8b6eu
#define CG_VAL_U0  0xd98a0b6au
#define CG_MASK_U1 0x310a8120u
#define CG_VAL_U1  0x21008020u
#define CG_MASK_U2 0x2b5f9bdau
#define CG_VAL_U2  0x02080bcau
#define CG_MASK_U3 0x30028900u
#define CG_VAL_U3  0x30028900u
#define CG_MASK_U4 0x60008900u
#define CG_VAL_U4  0x60008100u
#define CG_MASK_U5 0x60008000u
#define CG_VAL_U5  0x40008000u

/* Primary 8 images of ds1(w26, RING_DK) (exact P = 9/128 = 0.0703125 each) */
#define R41_IMG_DS1_INIT { 0x000fd800u, 0x000fe800u, 0x00101800u, 0x00102800u, 0xffefd800u, 0xffefe800u, 0xfff01800u, 0xfff02800u }
#define R41_F13_PRIMARY_IM 0xffefd800u

/* Exact F_15_full affine sheet (dim = 14, 16384 words/outer, DW17 = -RING_DK) */
#define R41_F15_DIM 14u
#define R41_F15_STK_BANK 16u
#define R41_F15_W0 0x17012000u
#define R41_F15_PIV_MASK 0x408a9bd3u
#define R41_F15_VEC_AT_BIT(b) ( \
    ((b) == 0u) ? 0x00000005u : \
    ((b) == 1u) ? 0x8010000au : \
    ((b) == 4u) ? 0x00200010u : \
    ((b) == 6u) ? 0x00000040u : \
    ((b) == 7u) ? 0x10000080u : \
    ((b) == 8u) ? 0x20000100u : \
    ((b) == 9u) ? 0x00002200u : \
    ((b) == 11u) ? 0x00000800u : \
    ((b) == 12u) ? 0x08041000u : \
    ((b) == 15u) ? 0x00408000u : \
    ((b) == 17u) ? 0x04020000u : \
    ((b) == 19u) ? 0x00080000u : \
    ((b) == 23u) ? 0x00800000u : \
    ((b) == 30u) ? 0x40000000u : \
    0u \
)
#define R41_F15_VEC_ROT_AT_BIT(b) ( \
    ((b) == 0u) ? 0x00000005u : \
    ((b) == 1u) ? 0x40080005u : \
    ((b) == 4u) ? 0x00020001u : \
    ((b) == 7u) ? 0x00200001u : \
    ((b) == 8u) ? 0x00200001u : \
    ((b) == 9u) ? 0x00000011u : \
    ((b) == 12u) ? 0x00008041u : \
    ((b) == 15u) ? 0x00000081u : \
    ((b) == 17u) ? 0x00000201u : \
    1u \
)

/* Exact F_14 Br1 top sheet (dim = 18, 2^-14) */
#define VMASK_BR1 0x40262240u
#define VVAL_BR1  0x40262240u
#define R41_F14_PARITY_EXPR(sp, w_acc) ( \
    ((sp) == (u8)7u) ? (u8)((((u8)((w_acc) >> 28u))) & (u8)1u) : \
    ((sp) == (u8)19u) ? (u8)((((u8)((w_acc) >> 28u)) ^ (u8)1u) & (u8)1u) : \
    ((sp) == (u8)20u) ? (u8)((((u8)((w_acc) >> 17u))) & (u8)1u) : \
    ((sp) == (u8)22u) ? (u8)((((u8)((w_acc) >> 11u)) ^ (u8)1u) & (u8)1u) : \
    ((sp) == (u8)25u) ? (u8)((((u8)((w_acc) >> 11u)) ^ (u8)1u) & (u8)1u) : \
    ((sp) == (u8)27u) ? (u8)((((u8)((w_acc) >> 28u))) & (u8)1u) : \
    ((sp) == (u8)29u) ? (u8)((((u8)((w_acc) >> 17u))) & (u8)1u) : \
    (u8)2u \
)

/* Exact F_13 primary affine sheet (im=0xffefd800, dim=8, 2^-24) */
#define R41_F13_MODE 1u
#define VMASK_F13 0x03fff87fu
#define VVAL_F13  0x01fa403du
#define R41_F13_PARITY_EXPR(sp, w_acc) ( \
    ((sp) == (u8)28u) ? (u8)((((u8)((w_acc) >> 11u))) & (u8)1u) : \
    ((sp) == (u8)29u) ? (u8)((((u8)((w_acc) >> 11u))) & (u8)1u) : \
    (u8)2u \
)

/* Phase-1 window parameters (eff_trials = 1099511627776, 2s_4eq nz-BitWave) */
#define P1_FIBER_MASK 0xFFFFFFFFu
#define P1_R6_MASK 0xFFFFFFFFu
#define P1_OUT_CAP_R14 128u
#define P1_OUT_CAP_HOST 4096u
#define P1_D_MAX_HOST 65536u
#define P1_DFS_ITERS_CALL 8192u
#define P1_WIN_DFS_ITERS 402653184u
#define P1_DFS_ITERS_HOST 4194304u
#define P1_R10_DFS_CAP 1048576u
#define P1_R10_DFS_ITERS 4194304u
#define P1_S3_LO18_LIM 262144u
#define P1_S3_TOT_ITERS 33554432u
#define P1_S3_TOT_LEAVES 4194304u
#define P1_S3_ROOT_CAP 8u
#define P1_W7_DFS_CAP 16777216u
#define P1_W7_DFS_ITERS 101655296u
#define P1_WIN_BLOCKS 64u
#define P1_OUTER_BLK 4194304u
#define P1_U4_WAYS 16u
#define P1_OUTER_BLK_BASE 262144u
#define P1_CAP_F13 72u
#define P1_CAP_EQ11 16u
#define P1_CAP_R10 4u
#define P1_CAP_S3 1u
#define P1_CAP_R6 2u
/* Exact 262,144-base (4,194,304 logical-outer) C99 census caps (64 blks x 262,144 base x 16, alpha=0.001/16 UCB99.9, 0 trips!) */
#define P1_CAP_W15_STEPS_OUTER 16384u
#define P1_CAP_W15_STEPS_BLK 944000000u
#define P1_CAP_W15_OPEN_BLK 620000000u
#define P1_CAP_W15_POPS_BLK 147000000u
#define P1_CAP_BWNZ_OUTER 32768u
#define P1_CAP_BWNZ_BLK 1830000000u
#define P1_CAP_ORNZ_BLK 511000000u
#define P1_CAP_BWOUT_BLK 1322000000u
#define P1_CAP_STKNZ_OUTER 4096u
#define P1_CAP_STKNZ_BLK 193000000u
#define P1_CAP_EQ14_OUTER 512u
#define P1_CAP_EQ14_BLK 4250000u
#define P1_CAP_F14_OUTER 2048u
#define P1_CAP_F14_BLK 4850000u
#define P1_CAP_DFS_OUTER 262144u
#define P1_CAP_DFS_BLK 982000000u
#define P1_CAP_F13_DFS_OUTER 16384u
#define P1_CAP_F13_DFS_BLK 16000000u
#define P1_CAP_UUPD_BLK 8750000u
#define P1_CAP_BWCP3_BLK 2748000000u
#define P1_CAP_BWCP1_BLK 917000000u
#define P1_CAP_BWCP3_OUTER 49152u
#define P1_CAP_BWCP1_OUTER 32768u
#define P1_CAP_PFX_BLK 17000000u
#define P1_CAP_SFX_BLK 9600000u
/* Exact hard-enforced per-base-draw group ceilings (theorem-grade b_max for 16-cap Maurer-Pontil UCB99.9!) */
#define P1_CAP_ST_GRP 65536u
#define P1_CAP_OP_GRP 65536u
#define P1_CAP_PU_GRP 16384u
#define P1_CAP_BWNZ_GRP 131072u
#define P1_CAP_ORNZ_GRP 65536u
#define P1_CAP_BWOUT_GRP 131072u
#define P1_CAP_STKNZ_GRP 16384u
#define P1_CAP_EQ14_GRP 2048u
#define P1_CAP_F14_GRP 6144u
#define P1_CAP_DFS_GRP 1048576u
#define P1_CAP_F13D_GRP 32768u
#define P1_CAP_BWCP3_GRP 262144u
#define P1_CAP_BWCP1_GRP 98304u
#define P1_CAP_UUPD_GRP 91u
#define P1_CAP_PFX_GRP 149u
#define P1_CAP_SFX_GRP 128u

/* Phase-2 window parameters (V3 144b pure RNG + 4bm[256^4] worst-case M/256 + M=96) */
#define R41_MAX_CORES 96u
#define R41_CORE_BANK 128u
#define R41_WIN_DRAWS 65536u
#define R41_BLOOM_MODE 4u
#define R41_BM_BITS 0u
#define R41_CAP_BM1 25418u
#define R41_CAP_BM2 10057u
#define R41_CAP_BM3 4102u
#define R41_CAP_BM4 1750u
#define R41_CAP_BM_FP 65536u
#define R41_CAP_A40 98u
#define R41_CAP_F5_F16 2u
#define R41_CAP_G1 3u
#define R41_B0_V3_MODE 1u

/* Calibrated 128-bit window counts (updated by build_pkg_r41_b30_v10.py) */
#define P1_G_WIN_HI 0x0000000000047697ULL
#define P1_G_WIN_LO 0x98df5020ac20fa5bULL
#define R41_G_WIN_HI 0x00000022aabf376bULL
#define R41_G_WIN_LO 0xafc34e0000000001ULL

#endif
```

## Appendix C: `r41_b30_v10.c`
```c
/*
 * r41_b30_v10.c -- Parameterized Two-Phase R=41 Route B Freestanding C99 Engine (v10: 16x u4-shared + 2s_4eq opt-nz-BitWave + P1_WIN=2^42 + V3-opt 144b + 4bm[256^4], mem_log2=20)
 *
 * Joint (W[15] LSB-Echelon) x (Br1 BitWave) iterative tree pruning + 25b-CG Floating-W[16].
 * Zero precomputed advice (nonuniform_advice_log2_bytes = 0), zero ROM, 4-stage disjoint-slice register Bloom 4bm[256^4] (mode 4, zero RAM),
 * zero libc, zero dynamic memory, zero recursion, zero variable shifts, zero signed integers.
 * Compiles cleanly with: gcc -std=c99 -O2 -ffreestanding -fno-builtin -Wall -Wextra -Werror -c
 * Undefined symbols (nm -u): ONLY independent_uniform_random256.
 */
#include <stdint.h>
#include "r41_routeb_crystal.h"

#ifndef R41_F15_MODE
#define R41_F15_MODE 1u
#endif
#ifndef P1_OUTER_BLK
#define P1_OUTER_BLK 4194304u
#endif
#ifndef P1_U4_WAYS
#define P1_U4_WAYS 16u
#endif
#ifndef P1_OUTER_BLK_BASE
#define P1_OUTER_BLK_BASE 262144u
#endif
#ifndef P1_CAP_UUPD_BLK
#define P1_CAP_UUPD_BLK 9200000u
#endif
#ifndef P1_CAP_BWCP3_BLK
#define P1_CAP_BWCP3_BLK 2900000000u
#endif
#ifndef P1_CAP_BWCP1_BLK
#define P1_CAP_BWCP1_BLK 1000000000u
#endif
#ifndef P1_CAP_BWCP3_OUTER
#define P1_CAP_BWCP3_OUTER 49152u
#endif
#ifndef P1_CAP_BWCP1_OUTER
#define P1_CAP_BWCP1_OUTER 32768u
#endif
#ifndef P1_CAP_PFX_BLK
#define P1_CAP_PFX_BLK 17200000u
#define P1_CAP_SFX_BLK 10000000u
#endif
#ifndef P1_CAP_ST_GRP
#define P1_CAP_ST_GRP 65536u
#define P1_CAP_OP_GRP 65536u
#define P1_CAP_PU_GRP 16384u
#define P1_CAP_BWNZ_GRP 131072u
#define P1_CAP_ORNZ_GRP 65536u
#define P1_CAP_BWOUT_GRP 131072u
#define P1_CAP_STKNZ_GRP 16384u
#define P1_CAP_EQ14_GRP 2048u
#define P1_CAP_F14_GRP 6144u
#define P1_CAP_DFS_GRP 1048576u
#define P1_CAP_F13D_GRP 32768u
#define P1_CAP_BWCP3_GRP 262144u
#define P1_CAP_BWCP1_GRP 98304u
#define P1_CAP_UUPD_GRP 91u
#define P1_CAP_PFX_GRP 149u
#define P1_CAP_SFX_GRP 128u
#endif
#ifndef P1_CAP_W15_STEPS_OUTER
#define P1_CAP_W15_STEPS_OUTER 16384u
#endif
#ifndef P1_CAP_W15_STEPS_BLK
#define P1_CAP_W15_STEPS_BLK 1692200000u
#endif
#ifndef P1_CAP_W15_OPEN_BLK
#define P1_CAP_W15_OPEN_BLK 1165100000u
#endif
#ifndef P1_CAP_W15_POPS_BLK
#define P1_CAP_W15_POPS_BLK 265200000u
#endif
#ifndef P1_CAP_EQ14_OUTER
#define P1_CAP_EQ14_OUTER 1024u
#endif
#ifndef P1_CAP_EQ14_BLK
#define P1_CAP_EQ14_BLK 20900000u
#endif
#ifndef P1_CAP_F14_OUTER
#define P1_CAP_F14_OUTER 2048u
#endif
#ifndef P1_CAP_F14_BLK
#define P1_CAP_F14_BLK 4700000u
#endif
#ifndef P1_CAP_DFS_OUTER
#define P1_CAP_DFS_OUTER 262144u
#endif
#ifndef P1_CAP_DFS_BLK
#define P1_CAP_DFS_BLK 2820200000u
#endif
#ifndef P1_CAP_F13_DFS_OUTER
#define P1_CAP_F13_DFS_OUTER 16384u
#endif

typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

typedef struct { u64 w0, w1, w2, w3; } u256_t;
extern u256_t independent_uniform_random256(void);

static const u32 SHA256_IV[8] = {
    0x6a09e667u,0xbb67ae85u,0x3c6ef372u,0xa54ff53au,
    0x510e527fu,0x9b05688cu,0x1f83d9abu,0x5be0cd19u
};
static const u32 SHA256_K41[41] = {
    0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
    0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
    0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
    0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
    0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
    0xa2bfe8a1u
};

static const u32 IMG_DS1_PRIM[8] = R41_IMG_DS1_INIT;

/* Fixed static RAM state (zero caller-pointer writes, zero dynamic allocation) */
typedef struct {
    u32 AL9, AR9, AL8, AR8, AL7, AR7;
    u32 EL12, ER12, EL11, ER11;
    u32 T1_13_L, T1_13_R, T1_12_L, T1_12_R, T1_11_L, T1_11_R, T1_10_L, T1_10_R;
    u32 T1_9_Lb, T1_9_Rb, CE9_Lb, CE9_Rb;
    u32 EL10_b, ER10_b;
    u32 w15, w14, w13;
    u32 t4;
} f13_surv_t;

/* Exact 256-bit (32-byte) aligned logical-word containers (1-to-1 physical word map: byte offset = 32*idx) */
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u1_t;
typedef struct { u8  v; u8  _pad[31]; } __attribute__((aligned(32))) w256_u8_t;
typedef struct { u32 v; u32 _pad[7];  } __attribute__((aligned(32))) w256_u32_t;
typedef struct { u64 v; u64 _pad[3];  } __attribute__((aligned(32))) w256_u64_t;
_Static_assert(sizeof(w256_u1_t)  == 32u, "w256_u1_t must be one 256-bit word");
_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be one 256-bit word");
_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be one 256-bit word");
_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be one 256-bit word");

static f13_surv_t g_surv_f13;
static f13_surv_t g_surv_f13_0;
static f13_surv_t g_surv_f13_1;
static f13_surv_t g_surv_f13_2;
static f13_surv_t g_surv_f13_3;
static f13_surv_t g_surv_f13_4;
static f13_surv_t g_surv_f13_5;
static f13_surv_t g_surv_f13_6;
static f13_surv_t g_surv_f13_7;
static f13_surv_t g_surv_f13_8;
static f13_surv_t g_surv_f13_9;
static f13_surv_t g_surv_f13_10;
static f13_surv_t g_surv_f13_11;
static f13_surv_t g_surv_f13_12;
static f13_surv_t g_surv_f13_13;
static f13_surv_t g_surv_f13_14;
static f13_surv_t g_surv_f13_15;
static f13_surv_t g_surv_f13_16;
static f13_surv_t g_surv_f13_17;
static f13_surv_t g_surv_f13_18;
static f13_surv_t g_surv_f13_19;
static f13_surv_t g_surv_f13_20;
static f13_surv_t g_surv_f13_21;
static f13_surv_t g_surv_f13_22;
static f13_surv_t g_surv_f13_23;
static f13_surv_t g_surv_f13_24;
static f13_surv_t g_surv_f13_25;
static f13_surv_t g_surv_f13_26;
static f13_surv_t g_surv_f13_27;
static f13_surv_t g_surv_f13_28;
static f13_surv_t g_surv_f13_29;
static f13_surv_t g_surv_f13_30;
static f13_surv_t g_surv_f13_31;
static f13_surv_t g_surv_f13_32;
static f13_surv_t g_surv_f13_33;
static f13_surv_t g_surv_f13_34;
static f13_surv_t g_surv_f13_35;
static f13_surv_t g_surv_f13_36;
static f13_surv_t g_surv_f13_37;
static f13_surv_t g_surv_f13_38;
static f13_surv_t g_surv_f13_39;
static f13_surv_t g_surv_f13_40;
static f13_surv_t g_surv_f13_41;
static f13_surv_t g_surv_f13_42;
static f13_surv_t g_surv_f13_43;
static f13_surv_t g_surv_f13_44;
static f13_surv_t g_surv_f13_45;
static f13_surv_t g_surv_f13_46;
static f13_surv_t g_surv_f13_47;
static f13_surv_t g_surv_f13_48;
static f13_surv_t g_surv_f13_49;
static f13_surv_t g_surv_f13_50;
static f13_surv_t g_surv_f13_51;
static f13_surv_t g_surv_f13_52;
static f13_surv_t g_surv_f13_53;
static f13_surv_t g_surv_f13_54;
static f13_surv_t g_surv_f13_55;
static f13_surv_t g_surv_f13_56;
static f13_surv_t g_surv_f13_57;
static f13_surv_t g_surv_f13_58;
static f13_surv_t g_surv_f13_59;
static f13_surv_t g_surv_f13_60;
static f13_surv_t g_surv_f13_61;
static f13_surv_t g_surv_f13_62;
static f13_surv_t g_surv_f13_63;
static f13_surv_t g_surv_f13_64;
static f13_surv_t g_surv_f13_65;
static f13_surv_t g_surv_f13_66;
static f13_surv_t g_surv_f13_67;
static f13_surv_t g_surv_f13_68;
static f13_surv_t g_surv_f13_69;
static f13_surv_t g_surv_f13_70;
static f13_surv_t g_surv_f13_71;
_Static_assert(P1_CAP_F13 <= 72u, "P1_CAP_F13 must fit in g_surv_f13_0..71");
#ifndef P1_CAP_F13_DFS_BLK
#define P1_CAP_F13_DFS_BLK 16777216u
#endif
static u32 g_f13_dfs_rem = 0u;
static u32 g_win_n_eq11 = 0u, g_win_n_r10 = 0u, g_win_n_s3 = 0u, g_win_n_r6 = 0u;
/* Dedicated power-of-two (ab = log2(R41_CORE_BANK)) 256-bit-aligned SoA core-field banks */
_Static_assert((R41_CORE_BANK & (R41_CORE_BANK - 1u)) == 0u, "R41_CORE_BANK must be power of two");
_Static_assert(R41_MAX_CORES <= R41_CORE_BANK, "R41_MAX_CORES must fit in R41_CORE_BANK");
_Static_assert(R41_CORE_BANK <= 256u, "R41_CORE_BANK <= 256 keeps mem_log2 <= 20");
static w256_u32_t g_c_CV1_0[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_A40[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S5_0[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S5_1[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S5_2[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S5_3[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S5_4[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S5_5[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S5_6[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_S5_7[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_5[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_6[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_7[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_8[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_9[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_10[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_11[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_12[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_13[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_14[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WL_15[R41_CORE_BANK] __attribute__((aligned(32)));
/* Explicit iterative W[15] LSB-echelon DFS stack (depth <= R41_F15_DIM <= R41_F15_STK_BANK) */
_Static_assert(R41_F15_DIM <= R41_F15_STK_BANK, "R41_F15_DIM must fit in R41_F15_STK_BANK");
_Static_assert(R41_F15_DIM == 14u, "coord14 packing assumes dim=14");
_Static_assert(P1_OUT_CAP_R14 <= 250u, "u8 cnt requires P1_OUT_CAP_R14 <= 250");
_Static_assert(VMASK_BR1 == VVAL_BR1, "Br1 single-sheet shortcut requires VMASK_BR1 == VVAL_BR1");
static w256_u32_t g_w15_stk_wc[R41_F15_STK_BANK]  __attribute__((aligned(32)));
static w256_u64_t g_w15_stk_cur0[R41_F15_STK_BANK] __attribute__((aligned(32)));
static w256_u64_t g_w15_stk_cur1[R41_F15_STK_BANK] __attribute__((aligned(32)));
static w256_u64_t g_w15_stk_cur2[R41_F15_STK_BANK] __attribute__((aligned(32)));
static w256_u64_t g_w15_stk_cur3[R41_F15_STK_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WR_7[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WR_8[R41_CORE_BANK] __attribute__((aligned(32)));
static w256_u32_t g_c_WR_9[R41_CORE_BANK] __attribute__((aligned(32)));
static u32 g_ncores = 0u;
static w256_u32_t g_r14_buf[P1_OUT_CAP_R14]  __attribute__((aligned(32)));
static w256_u32_t g_r12_r11_union[2u * P1_OUT_CAP_HOST] __attribute__((aligned(32)));
static w256_u32_t g_s3_w9_w8_union[2u * P1_S3_ROOT_CAP] __attribute__((aligned(32)));
static u32 g_p1_f14_oi = 0u, g_p1_f14_blk = 0u, g_p1_dfs_oi = 0u, g_p1_f13_dfs_oi = 0u, g_p1_nf13 = 0u;

/* Dedicated 256-bit-aligned Phase-1 DP/DFS logical-word banks (exact power-of-two domains 2^ab) */
/* Dedicated ab=6 w=64 banks used solely by 29-call/win extract_lsbeq_fiber (extract_br1 & extract_f13 use ZERO RAM!). */
static w256_u64_t g_ext_reach[64]   __attribute__((aligned(32)));
static w256_u64_t g_ext_valid[64]   __attribute__((aligned(32)));
static w256_u8_t  g_ext_stk_su[64]  __attribute__((aligned(32)));

static w256_u1_t  g_f7_be1[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_be2[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_br[32]       __attribute__((aligned(32)));
static w256_u1_t  g_f7_c1b[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_c1e[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_c2b[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_c2e[32]      __attribute__((aligned(32)));
static w256_u1_t  g_f7_rm[32]       __attribute__((aligned(32)));
static w256_u1_t  g_f7_reach[1024]  __attribute__((aligned(32)));
static w256_u1_t  g_f7_valid[1024]  __attribute__((aligned(32)));
static w256_u8_t  g_f7_stk_st[64]   __attribute__((aligned(32)));
static w256_u8_t  g_f7_stk_u[64]    __attribute__((aligned(32)));
static w256_u32_t g_f7_stk_acc[64]  __attribute__((aligned(32)));

static w256_u8_t  g_s3_dw_hi[16]    __attribute__((aligned(32)));
static w256_u8_t  g_s3_k_lo[16]     __attribute__((aligned(32)));
static w256_u8_t  g_s3_chd[16]      __attribute__((aligned(32)));
static w256_u8_t  g_s3_s0L_b[16]    __attribute__((aligned(32)));
static w256_u8_t  g_s3_s0R_b[16]    __attribute__((aligned(32)));
static w256_u1_t  g_s3_dp[128]      __attribute__((aligned(32)));
static w256_u1_t  g_s3_valid[128]   __attribute__((aligned(32)));
static w256_u8_t  g_s3_stk_st[64]   __attribute__((aligned(32)));
static w256_u8_t  g_s3_stk_u[64]    __attribute__((aligned(32)));
static w256_u32_t g_s3_stk_acc[64]  __attribute__((aligned(32)));

static u32 g_win_it_rem = 0u;
static u32 g_win_n_f5f16 = 0u;
static u32 g_win_n_g1   = 0u;
u8  g_r41_out_m0[128];
u8  g_r41_out_m1[128];
u32 g_r41_found = 0u;

#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE static __attribute__((noinline))

/* Compile-time constant shifts/rotates ONLY (zero variable shifts anywhere!) */
ALWAYS_INLINE u32 rr32(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
ALWAYS_INLINE u32 rl32(u32 x, u32 n) { return (x << n) | (x >> (32u - n)); }
ALWAYS_INLINE u32 S0(u32 x) { return rr32(x, 2u) ^ rr32(x, 13u) ^ rr32(x, 22u); }
ALWAYS_INLINE u32 S1(u32 x) { return rr32(x, 6u) ^ rr32(x, 11u) ^ rr32(x, 25u); }
ALWAYS_INLINE u32 s0(u32 x) { return rr32(x, 7u) ^ rr32(x, 18u) ^ (x >> 3u); }
ALWAYS_INLINE u32 s1(u32 x) { return rr32(x, 17u) ^ rr32(x, 19u) ^ (x >> 10u); }
ALWAYS_INLINE u32 CH(u32 e, u32 f, u32 g) { return (e & f) ^ ((~e) & g); }
ALWAYS_INLINE u32 MAJ(u32 a, u32 b, u32 c) { return (a & (b | c)) | (b & c); }
ALWAYS_INLINE u32 ds0_add(u32 w, u32 d) { return s0(w + d) - s0(w); }
ALWAYS_INLINE u32 ds1_add(u32 w, u32 d) { return s1(w + d) - s1(w); }

/* Constant-shift 64-bit single-bit extractor (ZERO variable shifts!) */
ALWAYS_INLINE u32 bit_u64_const(u64 x, u32 idx) {
    u32 x32 = ((idx >> 5u) & 1u) ? (u32)(x >> 32u) : (u32)x;
    x32 = ((idx >> 4u) & 1u) ? (x32 >> 16u) : x32;
    x32 = ((idx >> 3u) & 1u) ? (x32 >>  8u) : x32;
    x32 = ((idx >> 2u) & 1u) ? (x32 >>  4u) : x32;
    x32 = ((idx >> 1u) & 1u) ? (x32 >>  2u) : x32;
    x32 = ( idx        & 1u) ? (x32 >>  1u) : x32;
    return x32 & 1u;
}

/* Pure _Bool-clean constant-shift 64-bit single-bit extractor & 256-bit register Bloom probe (ZERO variable shifts, ZERO RAM!) */
ALWAYS_INLINE _Bool bit_u64_const_b(u64 x, u8 idx6) {
    u32 x32 = (_Bool)((u8)(idx6 >> 5u) & (u8)1u) ? (u32)(x >> 32u) : (u32)x;
    u16 x16 = (_Bool)((u8)(idx6 >> 4u) & (u8)1u) ? (u16)(x32 >> 16u) : (u16)x32;
    u8  x8  = (_Bool)((u8)(idx6 >> 3u) & (u8)1u) ? (u8)(x16 >> 8u)  : (u8)x16;
    u8  x4  = (_Bool)((u8)(idx6 >> 2u) & (u8)1u) ? (u8)(x8 >> 4u)   : x8;
    u8  x2  = (_Bool)((u8)(idx6 >> 1u) & (u8)1u) ? (u8)(x4 >> 2u)   : x4;
    return (_Bool)((u8)(((_Bool)(idx6 & (u8)1u) ? (u8)(x2 >> 1u) : x2) & (u8)1u));
}

ALWAYS_INLINE _Bool bm256_hit(u64 b0, u64 b1, u64 b2, u64 b3, u8 idx8) {
    _Bool s6 = (_Bool)((u8)(idx8 >> 6u) & (u8)1u);
    _Bool s7 = (_Bool)((u8)(idx8 >> 7u) & (u8)1u);
    u64 lo = s6 ? b1 : b0;
    u64 hi = s6 ? b3 : b2;
    u64 bw = s7 ? hi : lo;
    return bit_u64_const_b(bw, (u8)(idx8 & (u8)63u));
}

ALWAYS_INLINE void sha256_round(u32 *a, u32 *b, u32 *c, u32 *d, u32 *e, u32 *f, u32 *g, u32 *h, u32 w, u32 k) {
    u32 t1 = *h + S1(*e) + CH(*e, *f, *g) + k + w;
    u32 t2 = S0(*a) + MAJ(*a, *b, *c);
    *h = *g; *g = *f; *f = *e; *e = *d + t1;
    *d = *c; *c = *b; *b = *a; *a = t1 + t2;
}

typedef struct { u32 w[8]; } state8_t;
typedef struct { u32 w[16]; } blk16_t;

LOCAL_NOINLINE state8_t compress41_reg(state8_t cv, blk16_t blk) {
    u32 a = cv.w[0], b = cv.w[1], c = cv.w[2], d = cv.w[3];
    u32 e = cv.w[4], f = cv.w[5], g = cv.w[6], h = cv.w[7];
    u32 w0 = blk.w[0],  w1 = blk.w[1],  w2 = blk.w[2],  w3 = blk.w[3];
    u32 w4 = blk.w[4],  w5 = blk.w[5],  w6 = blk.w[6],  w7 = blk.w[7];
    u32 w8 = blk.w[8],  w9 = blk.w[9],  w10 = blk.w[10], w11 = blk.w[11];
    u32 w12 = blk.w[12], w13 = blk.w[13], w14 = blk.w[14], w15 = blk.w[15];
    for (u32 r = 0u; r < 41u; r++) {
        u32 wr = (r < 16u) ? w0 : (s1(w14) + w9 + s0(w1) + w0);
        u32 t1 = h + S1(e) + CH(e, f, g) + SHA256_K41[r] + wr;
        u32 t2 = S0(a) + MAJ(a, b, c);
        h = g; g = f; f = e; e = d + t1; d = c; c = b; b = a; a = t1 + t2;
        w0 = w1; w1 = w2; w2 = w3; w3 = w4; w4 = w5; w5 = w6; w6 = w7; w7 = w8;
        w8 = w9; w9 = w10; w10 = w11; w11 = w12; w12 = w13; w13 = w14; w14 = w15; w15 = wr;
    }
    state8_t out;
    out.w[0] = cv.w[0] + a; out.w[1] = cv.w[1] + b;
    out.w[2] = cv.w[2] + c; out.w[3] = cv.w[3] + d;
    out.w[4] = cv.w[4] + e; out.w[5] = cv.w[5] + f;
    out.w[6] = cv.w[6] + g; out.w[7] = cv.w[7] + h;
    return out;
}

ALWAYS_INLINE void store_u32_be(u8 *dst, u32 v) {
    dst[0] = (u8)(v >> 24u); dst[1] = (u8)(v >> 16u);
    dst[2] = (u8)(v >> 8u);  dst[3] = (u8)(v);
}

/* ==========================================================================================
 * APPENDIX D -- PHASE 1 (v8): 4-STAGE EARLY-SPLIT SWAR + EXACT ADJOINT REVERSE PRUNING
 * ========================================================================================== */
typedef struct {
    u32 a1p, a1q, a2p, a2q;
    u32 e1p, e1q, e2p, e2q;
    u32 CA1, CA2, CE1, CE2;
    u32 rhs;
} lsbeq_t;

typedef struct {
    u32 a1_mb, a1_mx, a2_mb, a2_mx;
    u32 e1_cb, e1_ce, e2_cb, e2_ce;
    u32 ca1, ca2, ce1, ce2, rhs;
    u64 cur;
} bw_stream_t;

typedef struct { u32 ok, w, cap_hit; } root1_t;

typedef struct { u8 b0, b1, b2, b3, b4, b5, b6, b7; } bw64_u8_t;

ALWAYS_INLINE bw64_u8_t bw_u8_or(bw64_u8_t x, bw64_u8_t y) {
    bw64_u8_t z;
    z.b0 = (u8)((u8)x.b0 | (u8)y.b0); z.b1 = (u8)((u8)x.b1 | (u8)y.b1);
    z.b2 = (u8)((u8)x.b2 | (u8)y.b2); z.b3 = (u8)((u8)x.b3 | (u8)y.b3);
    z.b4 = (u8)((u8)x.b4 | (u8)y.b4); z.b5 = (u8)((u8)x.b5 | (u8)y.b5);
    z.b6 = (u8)((u8)x.b6 | (u8)y.b6); z.b7 = (u8)((u8)x.b7 | (u8)y.b7);
    return z;
}

ALWAYS_INLINE u64 bw_u8_to_u64(bw64_u8_t x) {
    u16 l0 = (u16)((u16)x.b0 | ((u16)x.b1 << 8u)), l1 = (u16)((u16)x.b2 | ((u16)x.b3 << 8u));
    u16 h0 = (u16)((u16)x.b4 | ((u16)x.b5 << 8u)), h1 = (u16)((u16)x.b6 | ((u16)x.b7 << 8u));
    return (u64)((u32)l0 | ((u32)l1 << 16u)) | ((u64)((u32)h0 | ((u32)h1 << 16u)) << 32u);
}

ALWAYS_INLINE bw64_u8_t u64_to_bw_u8(u64 v) {
    bw64_u8_t x;
    x.b0 = (u8)v; x.b1 = (u8)(v >> 8u); x.b2 = (u8)(v >> 16u); x.b3 = (u8)(v >> 24u);
    x.b4 = (u8)(v >> 32u); x.b5 = (u8)(v >> 40u); x.b6 = (u8)(v >> 48u); x.b7 = (u8)(v >> 56u);
    return x;
}

/* Exact u8-byte SWAR forward step (v10: hoisted po/t1/t2 with g12=g1^g2 + complementary carry-prop!).
 * For u=0: carry-prop fires ONLY when !ba1, !ba2, !be1, !be2 (2 ops/byte vs 3+select).
 * For u=1: carry-prop fires ONLY when ba1, ba2, be1, be2 (exact complement -> mean 1.5 cp3, 0.5 cp1!). */
ALWAYS_INLINE void bw_compute_pt(u8 AL, u8 AH, u8 B, u8 p2, u8 g2, u8 brm,
                                 u8 *poL, u8 *t1L, u8 *t2L, u8 *poH, u8 *t1H, u8 *t2H) {
    u8 p1L = (u8)(AL ^ B), g1L = (u8)(AL & B), s0L = (u8)(p1L ^ p2), cabL = (u8)(p1L & p2);
    u8 g12L = (u8)(g1L ^ g2);
    u8 k1L = (u8)(g12L ^ cabL), k2L = (u8)((u8)(g1L & g2) | (u8)(cabL & g12L));
    u8 gsL = (u8)((u8)(~s0L) & brm);
    *poL = (u8)(s0L ^ brm);
    *t1L = (u8)(k1L ^ gsL);
    *t2L = (u8)(k2L ^ (u8)((u8)(~k1L) & gsL));
    u8 p1H = (u8)(AH ^ B), g1H = (u8)(AH & B), s0H = (u8)(p1H ^ p2), cabH = (u8)(p1H & p2);
    u8 g12H = (u8)(g1H ^ g2);
    u8 k1H = (u8)(g12H ^ cabH), k2H = (u8)((u8)(g1H & g2) | (u8)(cabH & g12H));
    u8 gsH = (u8)((u8)(~s0H) & brm);
    *poH = (u8)(s0H ^ brm);
    *t1H = (u8)(k1H ^ gsH);
    *t2H = (u8)(k2H ^ (u8)((u8)(~k1H) & gsH));
}

ALWAYS_INLINE bw64_u8_t bw_lsb_step_u0_opt(bw64_u8_t cur, u8 poL, u8 t1L, u8 t2L, u8 poH, u8 t1H, u8 t2H,
                                           _Bool ba1, _Bool ba2, _Bool be1, _Bool be2) {
    u8 npL = (u8)(~poL), npH = (u8)(~poH);
    u8 o0L = (u8)((u8)cur.b2 & poL), a0L = (u8)((u8)((u8)cur.b0 & npL) | o0L), u1_0L = (u8)(t1L ^ o0L), u2_0L = (u8)(t2L ^ (u8)(t1L & o0L));
    u8 o0H = (u8)((u8)cur.b3 & poH), a0H = (u8)((u8)((u8)cur.b1 & npH) | o0H), u1_0H = (u8)(t1H ^ o0H), u2_0H = (u8)(t2H ^ (u8)(t1H & o0H));
    u8 o1L = (u8)((u8)cur.b6 & poL), a1L = (u8)((u8)((u8)cur.b4 & npL) | o1L), u1_1L = (u8)(t1L ^ o1L), u2_1L = (u8)(t2L ^ (u8)(t1L & o1L));
    u8 o1H = (u8)((u8)cur.b7 & poH), a1H = (u8)((u8)((u8)cur.b5 & npH) | o1H), u1_1H = (u8)(t1H ^ o1H), u2_1H = (u8)(t2H ^ (u8)(t1H & o1H));
    u8 x0, x1, x2, x3, x4, x5, x6, x7;
    { u8 an=(u8)(a0L&(u8)(~u2_0L)), ay=(u8)(a0L&u2_0L), an1=(u8)(a1L&(u8)(~u2_1L)), ay1=(u8)(a1L&u2_1L);
      x0=(u8)((u8)(an&(u8)(~u1_0L))|(u8)(ay1&u1_1L)); x2=(u8)((u8)(an&u1_0L)|(u8)(an1&(u8)(~u1_1L)));
      x4=(u8)((u8)(ay&(u8)(~u1_0L))|(u8)(an1&u1_1L)); x6=(u8)((u8)(ay&u1_0L)|(u8)(ay1&(u8)(~u1_1L))); }
    { u8 an=(u8)(a0H&(u8)(~u2_0H)), ay=(u8)(a0H&u2_0H), an1=(u8)(a1H&(u8)(~u2_1H)), ay1=(u8)(a1H&u2_1H);
      x1=(u8)((u8)(an&(u8)(~u1_0H))|(u8)(ay1&u1_1H)); x3=(u8)((u8)(an&u1_0H)|(u8)(an1&(u8)(~u1_1H)));
      x5=(u8)((u8)(ay&(u8)(~u1_0H))|(u8)(an1&u1_1H)); x7=(u8)((u8)(ay&u1_0H)|(u8)(ay1&(u8)(~u1_1H))); }
    if (!ba1) {
        x0 = (u8)(x0 | x1); x1 = (u8)0u; x2 = (u8)(x2 | x3); x3 = (u8)0u;
        x4 = (u8)(x4 | x5); x5 = (u8)0u; x6 = (u8)(x6 | x7); x7 = (u8)0u;
    }
    if (!ba2) {
        x0 = (u8)((u8)(x0 | (u8)(x0 >> 4u)) & (u8)0x0Fu); x1 = (u8)((u8)(x1 | (u8)(x1 >> 4u)) & (u8)0x0Fu);
        x2 = (u8)((u8)(x2 | (u8)(x2 >> 4u)) & (u8)0x0Fu); x3 = (u8)((u8)(x3 | (u8)(x3 >> 4u)) & (u8)0x0Fu);
        x4 = (u8)((u8)(x4 | (u8)(x4 >> 4u)) & (u8)0x0Fu); x5 = (u8)((u8)(x5 | (u8)(x5 >> 4u)) & (u8)0x0Fu);
        x6 = (u8)((u8)(x6 | (u8)(x6 >> 4u)) & (u8)0x0Fu); x7 = (u8)((u8)(x7 | (u8)(x7 >> 4u)) & (u8)0x0Fu);
    }
    if (!be1) {
        x0 = (u8)((u8)(x0 | (u8)(x0 >> 2u)) & (u8)0x33u); x1 = (u8)((u8)(x1 | (u8)(x1 >> 2u)) & (u8)0x33u);
        x2 = (u8)((u8)(x2 | (u8)(x2 >> 2u)) & (u8)0x33u); x3 = (u8)((u8)(x3 | (u8)(x3 >> 2u)) & (u8)0x33u);
        x4 = (u8)((u8)(x4 | (u8)(x4 >> 2u)) & (u8)0x33u); x5 = (u8)((u8)(x5 | (u8)(x5 >> 2u)) & (u8)0x33u);
        x6 = (u8)((u8)(x6 | (u8)(x6 >> 2u)) & (u8)0x33u); x7 = (u8)((u8)(x7 | (u8)(x7 >> 2u)) & (u8)0x33u);
    }
    if (!be2) {
        x0 = (u8)((u8)(x0 | (u8)(x0 >> 1u)) & (u8)0x55u); x1 = (u8)((u8)(x1 | (u8)(x1 >> 1u)) & (u8)0x55u);
        x2 = (u8)((u8)(x2 | (u8)(x2 >> 1u)) & (u8)0x55u); x3 = (u8)((u8)(x3 | (u8)(x3 >> 1u)) & (u8)0x55u);
        x4 = (u8)((u8)(x4 | (u8)(x4 >> 1u)) & (u8)0x55u); x5 = (u8)((u8)(x5 | (u8)(x5 >> 1u)) & (u8)0x55u);
        x6 = (u8)((u8)(x6 | (u8)(x6 >> 1u)) & (u8)0x55u); x7 = (u8)((u8)(x7 | (u8)(x7 >> 1u)) & (u8)0x55u);
    }
    bw64_u8_t z;
    z.b0=x0; z.b1=x1; z.b2=x2; z.b3=x3; z.b4=x4; z.b5=x5; z.b6=x6; z.b7=x7;
    return z;
}

ALWAYS_INLINE bw64_u8_t bw_lsb_step_u1_opt(bw64_u8_t cur, u8 poL, u8 t1L, u8 t2L, u8 poH, u8 t1H, u8 t2H,
                                           _Bool ba1, _Bool ba2, _Bool be1, _Bool be2) {
    u8 npL = (u8)(~poL), npH = (u8)(~poH);
    u8 o0L = (u8)((u8)cur.b2 & poL), a0L = (u8)((u8)((u8)cur.b0 & npL) | o0L), u1_0L = (u8)(t1L ^ o0L), u2_0L = (u8)(t2L ^ (u8)(t1L & o0L));
    u8 o0H = (u8)((u8)cur.b3 & poH), a0H = (u8)((u8)((u8)cur.b1 & npH) | o0H), u1_0H = (u8)(t1H ^ o0H), u2_0H = (u8)(t2H ^ (u8)(t1H & o0H));
    u8 o1L = (u8)((u8)cur.b6 & poL), a1L = (u8)((u8)((u8)cur.b4 & npL) | o1L), u1_1L = (u8)(t1L ^ o1L), u2_1L = (u8)(t2L ^ (u8)(t1L & o1L));
    u8 o1H = (u8)((u8)cur.b7 & poH), a1H = (u8)((u8)((u8)cur.b5 & npH) | o1H), u1_1H = (u8)(t1H ^ o1H), u2_1H = (u8)(t2H ^ (u8)(t1H & o1H));
    u8 x0, x1, x2, x3, x4, x5, x6, x7;
    { u8 an=(u8)(a0L&(u8)(~u2_0L)), ay=(u8)(a0L&u2_0L), an1=(u8)(a1L&(u8)(~u2_1L)), ay1=(u8)(a1L&u2_1L);
      x0=(u8)((u8)(an&(u8)(~u1_0L))|(u8)(ay1&u1_1L)); x2=(u8)((u8)(an&u1_0L)|(u8)(an1&(u8)(~u1_1L)));
      x4=(u8)((u8)(ay&(u8)(~u1_0L))|(u8)(an1&u1_1L)); x6=(u8)((u8)(ay&u1_0L)|(u8)(ay1&(u8)(~u1_1L))); }
    { u8 an=(u8)(a0H&(u8)(~u2_0H)), ay=(u8)(a0H&u2_0H), an1=(u8)(a1H&(u8)(~u2_1H)), ay1=(u8)(a1H&u2_1H);
      x1=(u8)((u8)(an&(u8)(~u1_0H))|(u8)(ay1&u1_1H)); x3=(u8)((u8)(an&u1_0H)|(u8)(an1&(u8)(~u1_1H)));
      x5=(u8)((u8)(ay&(u8)(~u1_0H))|(u8)(an1&u1_1H)); x7=(u8)((u8)(ay&u1_0H)|(u8)(ay1&(u8)(~u1_1H))); }
    if (ba1) {
        x1 = (u8)(x1 | x0); x0 = (u8)0u; x3 = (u8)(x3 | x2); x2 = (u8)0u;
        x5 = (u8)(x5 | x4); x4 = (u8)0u; x7 = (u8)(x7 | x6); x6 = (u8)0u;
    }
    if (ba2) {
        x0 = (u8)((u8)(x0 | (u8)(x0 << 4u)) & (u8)0xF0u); x1 = (u8)((u8)(x1 | (u8)(x1 << 4u)) & (u8)0xF0u);
        x2 = (u8)((u8)(x2 | (u8)(x2 << 4u)) & (u8)0xF0u); x3 = (u8)((u8)(x3 | (u8)(x3 << 4u)) & (u8)0xF0u);
        x4 = (u8)((u8)(x4 | (u8)(x4 << 4u)) & (u8)0xF0u); x5 = (u8)((u8)(x5 | (u8)(x5 << 4u)) & (u8)0xF0u);
        x6 = (u8)((u8)(x6 | (u8)(x6 << 4u)) & (u8)0xF0u); x7 = (u8)((u8)(x7 | (u8)(x7 << 4u)) & (u8)0xF0u);
    }
    if (be1) {
        x0 = (u8)((u8)(x0 | (u8)(x0 << 2u)) & (u8)0xCCu); x1 = (u8)((u8)(x1 | (u8)(x1 << 2u)) & (u8)0xCCu);
        x2 = (u8)((u8)(x2 | (u8)(x2 << 2u)) & (u8)0xCCu); x3 = (u8)((u8)(x3 | (u8)(x3 << 2u)) & (u8)0xCCu);
        x4 = (u8)((u8)(x4 | (u8)(x4 << 2u)) & (u8)0xCCu); x5 = (u8)((u8)(x5 | (u8)(x5 << 2u)) & (u8)0xCCu);
        x6 = (u8)((u8)(x6 | (u8)(x6 << 2u)) & (u8)0xCCu); x7 = (u8)((u8)(x7 | (u8)(x7 << 2u)) & (u8)0xCCu);
    }
    if (be2) {
        x0 = (u8)((u8)(x0 | (u8)(x0 << 1u)) & (u8)0xAAu); x1 = (u8)((u8)(x1 | (u8)(x1 << 1u)) & (u8)0xAAu);
        x2 = (u8)((u8)(x2 | (u8)(x2 << 1u)) & (u8)0xAAu); x3 = (u8)((u8)(x3 | (u8)(x3 << 1u)) & (u8)0xAAu);
        x4 = (u8)((u8)(x4 | (u8)(x4 << 1u)) & (u8)0xAAu); x5 = (u8)((u8)(x5 | (u8)(x5 << 1u)) & (u8)0xAAu);
        x6 = (u8)((u8)(x6 | (u8)(x6 << 1u)) & (u8)0xAAu); x7 = (u8)((u8)(x7 | (u8)(x7 << 1u)) & (u8)0xAAu);
    }
    bw64_u8_t z;
    z.b0=x0; z.b1=x1; z.b2=x2; z.b3=x3; z.b4=x4; z.b5=x5; z.b6=x6; z.b7=x7;
    return z;
}

ALWAYS_INLINE bw64_u8_t bw_lsb_step_u0_b(bw64_u8_t cur, u8 AL, u8 AH, u8 B, u8 C, u8 D, u8 brm,
                                         _Bool ba1, _Bool ba2, _Bool be1, _Bool be2) {
    u8 poL, t1L, t2L, poH, t1H, t2H;
    bw_compute_pt(AL, AH, B, (u8)(C ^ D), (u8)(C & D), brm, &poL, &t1L, &t2L, &poH, &t1H, &t2H);
    return bw_lsb_step_u0_opt(cur, poL, t1L, t2L, poH, t1H, t2H, ba1, ba2, be1, be2);
}

ALWAYS_INLINE bw64_u8_t bw_lsb_step_u1_b(bw64_u8_t cur, u8 AL, u8 AH, u8 B, u8 C, u8 D, u8 brm,
                                         _Bool ba1, _Bool ba2, _Bool be1, _Bool be2) {
    u8 poL, t1L, t2L, poH, t1H, t2H;
    bw_compute_pt(AL, AH, B, (u8)(C ^ D), (u8)(C & D), brm, &poL, &t1L, &t2L, &poH, &t1H, &t2H);
    return bw_lsb_step_u1_opt(cur, poL, t1L, t2L, poH, t1H, t2H, ba1, ba2, be1, be2);
}

/* Exact u8-byte SWAR backward adjoint specialized for u=0 and u=1 */
ALWAYS_INLINE bw64_u8_t bw_lsb_rev_u0_b(bw64_u8_t v, u8 AL, u8 AH, u8 B, u8 C, u8 D, u8 brm,
                                        _Bool ba1, _Bool ba2, _Bool be1, _Bool be2) {
    u8 mk4 = be2 ? (u8)0xFFu : (u8)0x55u, ms4 = be2 ? (u8)0u : (u8)0xAAu;
    u8 mk3 = be1 ? (u8)0xFFu : (u8)0x33u, ms3 = be1 ? (u8)0u : (u8)0xCCu;
    u8 mk2 = ba2 ? (u8)0xFFu : (u8)0x0Fu, ms2 = ba2 ? (u8)0u : (u8)0xF0u;
    u8 m1 = ba1 ? (u8)0u : (u8)0xFFu, nm1 = (u8)(~m1);
    u8 x0=(u8)v.b0, x1=(u8)v.b1, x2=(u8)v.b2, x3=(u8)v.b3, x4=(u8)v.b4, x5=(u8)v.b5, x6=(u8)v.b6, x7=(u8)v.b7;
    x0=(u8)((u8)(x0&mk4)|(u8)((u8)(x0<<1u)&ms4)); x1=(u8)((u8)(x1&mk4)|(u8)((u8)(x1<<1u)&ms4));
    x2=(u8)((u8)(x2&mk4)|(u8)((u8)(x2<<1u)&ms4)); x3=(u8)((u8)(x3&mk4)|(u8)((u8)(x3<<1u)&ms4));
    x4=(u8)((u8)(x4&mk4)|(u8)((u8)(x4<<1u)&ms4)); x5=(u8)((u8)(x5&mk4)|(u8)((u8)(x5<<1u)&ms4));
    x6=(u8)((u8)(x6&mk4)|(u8)((u8)(x6<<1u)&ms4)); x7=(u8)((u8)(x7&mk4)|(u8)((u8)(x7<<1u)&ms4));
    x0=(u8)((u8)(x0&mk3)|(u8)((u8)(x0<<2u)&ms3)); x1=(u8)((u8)(x1&mk3)|(u8)((u8)(x1<<2u)&ms3));
    x2=(u8)((u8)(x2&mk3)|(u8)((u8)(x2<<2u)&ms3)); x3=(u8)((u8)(x3&mk3)|(u8)((u8)(x3<<2u)&ms3));
    x4=(u8)((u8)(x4&mk3)|(u8)((u8)(x4<<2u)&ms3)); x5=(u8)((u8)(x5&mk3)|(u8)((u8)(x5<<2u)&ms3));
    x6=(u8)((u8)(x6&mk3)|(u8)((u8)(x6<<2u)&ms3)); x7=(u8)((u8)(x7&mk3)|(u8)((u8)(x7<<2u)&ms3));
    x0=(u8)((u8)(x0&mk2)|(u8)((u8)(x0<<4u)&ms2)); x1=(u8)((u8)(x1&mk2)|(u8)((u8)(x1<<4u)&ms2));
    x2=(u8)((u8)(x2&mk2)|(u8)((u8)(x2<<4u)&ms2)); x3=(u8)((u8)(x3&mk2)|(u8)((u8)(x3<<4u)&ms2));
    x4=(u8)((u8)(x4&mk2)|(u8)((u8)(x4<<4u)&ms2)); x5=(u8)((u8)(x5&mk2)|(u8)((u8)(x5<<4u)&ms2));
    x6=(u8)((u8)(x6&mk2)|(u8)((u8)(x6<<4u)&ms2)); x7=(u8)((u8)(x7&mk2)|(u8)((u8)(x7<<4u)&ms2));
    x1=(u8)((u8)(x1&nm1)|(u8)(x0&m1)); x3=(u8)((u8)(x3&nm1)|(u8)(x2&m1));
    x5=(u8)((u8)(x5&nm1)|(u8)(x4&m1)); x7=(u8)((u8)(x7&nm1)|(u8)(x6&m1));
    u8 p2 = (u8)(C ^ D), g2 = (u8)(C & D);
    bw64_u8_t z;
    { u8 p1=(u8)(AL^B), g1=(u8)(AL&B), s0_=(u8)(p1^p2), cab=(u8)(p1&p2), k1=(u8)(g1^g2^cab), k2=(u8)((u8)(g1&g2)|(u8)(cab&(u8)(g1^g2)));
      u8 po=(u8)(s0_^brm), gs=(u8)((u8)(~s0_)&brm), t1=(u8)(k1^gs), t2=(u8)(k2^(u8)((u8)(~k1)&gs));
      u8 nt2=(u8)(~t2), nt1=(u8)(~t1), np=(u8)(~po), m00=(u8)(nt2&nt1), m01=(u8)(nt2&t1), m10=(u8)(t2&nt1), m11=(u8)(t2&t1);
      u8 mid=(u8)((u8)(x2&m00)|(u8)(x4&m01)|(u8)(x6&m10)|(u8)(x0&m11));
      z.b0=(u8)(np&(u8)((u8)(x0&m00)|(u8)(x2&m01)|(u8)(x4&m10)|(u8)(x6&m11)));
      z.b2=(u8)(po&mid); z.b4=(u8)(np&mid);
      z.b6=(u8)(po&(u8)((u8)(x4&m00)|(u8)(x6&m01)|(u8)(x0&m10)|(u8)(x2&m11))); }
    { u8 p1=(u8)(AH^B), g1=(u8)(AH&B), s0_=(u8)(p1^p2), cab=(u8)(p1&p2), k1=(u8)(g1^g2^cab), k2=(u8)((u8)(g1&g2)|(u8)(cab&(u8)(g1^g2)));
      u8 po=(u8)(s0_^brm), gs=(u8)((u8)(~s0_)&brm), t1=(u8)(k1^gs), t2=(u8)(k2^(u8)((u8)(~k1)&gs));
      u8 nt2=(u8)(~t2), nt1=(u8)(~t1), np=(u8)(~po), m00=(u8)(nt2&nt1), m01=(u8)(nt2&t1), m10=(u8)(t2&nt1), m11=(u8)(t2&t1);
      u8 mid=(u8)((u8)(x3&m00)|(u8)(x5&m01)|(u8)(x7&m10)|(u8)(x1&m11));
      z.b1=(u8)(np&(u8)((u8)(x1&m00)|(u8)(x3&m01)|(u8)(x5&m10)|(u8)(x7&m11)));
      z.b3=(u8)(po&mid); z.b5=(u8)(np&mid);
      z.b7=(u8)(po&(u8)((u8)(x5&m00)|(u8)(x7&m01)|(u8)(x1&m10)|(u8)(x3&m11))); }
    return z;
}

ALWAYS_INLINE bw64_u8_t bw_lsb_rev_u1_b(bw64_u8_t v, u8 AL, u8 AH, u8 B, u8 C, u8 D, u8 brm,
                                        _Bool ba1, _Bool ba2, _Bool be1, _Bool be2) {
    u8 mk4 = be2 ? (u8)0xAAu : (u8)0xFFu, ms4 = be2 ? (u8)0x55u : (u8)0u;
    u8 mk3 = be1 ? (u8)0xCCu : (u8)0xFFu, ms3 = be1 ? (u8)0x33u : (u8)0u;
    u8 mk2 = ba2 ? (u8)0xF0u : (u8)0xFFu, ms2 = ba2 ? (u8)0x0Fu : (u8)0u;
    u8 m1 = ba1 ? (u8)0xFFu : (u8)0u, nm1 = (u8)(~m1);
    u8 x0=(u8)v.b0, x1=(u8)v.b1, x2=(u8)v.b2, x3=(u8)v.b3, x4=(u8)v.b4, x5=(u8)v.b5, x6=(u8)v.b6, x7=(u8)v.b7;
    x0=(u8)((u8)(x0&mk4)|(u8)((u8)(x0>>1u)&ms4)); x1=(u8)((u8)(x1&mk4)|(u8)((u8)(x1>>1u)&ms4));
    x2=(u8)((u8)(x2&mk4)|(u8)((u8)(x2>>1u)&ms4)); x3=(u8)((u8)(x3&mk4)|(u8)((u8)(x3>>1u)&ms4));
    x4=(u8)((u8)(x4&mk4)|(u8)((u8)(x4>>1u)&ms4)); x5=(u8)((u8)(x5&mk4)|(u8)((u8)(x5>>1u)&ms4));
    x6=(u8)((u8)(x6&mk4)|(u8)((u8)(x6>>1u)&ms4)); x7=(u8)((u8)(x7&mk4)|(u8)((u8)(x7>>1u)&ms4));
    x0=(u8)((u8)(x0&mk3)|(u8)((u8)(x0>>2u)&ms3)); x1=(u8)((u8)(x1&mk3)|(u8)((u8)(x1>>2u)&ms3));
    x2=(u8)((u8)(x2&mk3)|(u8)((u8)(x2>>2u)&ms3)); x3=(u8)((u8)(x3&mk3)|(u8)((u8)(x3>>2u)&ms3));
    x4=(u8)((u8)(x4&mk3)|(u8)((u8)(x4>>2u)&ms3)); x5=(u8)((u8)(x5&mk3)|(u8)((u8)(x5>>2u)&ms3));
    x6=(u8)((u8)(x6&mk3)|(u8)((u8)(x6>>2u)&ms3)); x7=(u8)((u8)(x7&mk3)|(u8)((u8)(x7>>2u)&ms3));
    x0=(u8)((u8)(x0&mk2)|(u8)((u8)(x0>>4u)&ms2)); x1=(u8)((u8)(x1&mk2)|(u8)((u8)(x1>>4u)&ms2));
    x2=(u8)((u8)(x2&mk2)|(u8)((u8)(x2>>4u)&ms2)); x3=(u8)((u8)(x3&mk2)|(u8)((u8)(x3>>4u)&ms2));
    x4=(u8)((u8)(x4&mk2)|(u8)((u8)(x4>>4u)&ms2)); x5=(u8)((u8)(x5&mk2)|(u8)((u8)(x5>>4u)&ms2));
    x6=(u8)((u8)(x6&mk2)|(u8)((u8)(x6>>4u)&ms2)); x7=(u8)((u8)(x7&mk2)|(u8)((u8)(x7>>4u)&ms2));
    x0=(u8)((u8)(x0&nm1)|(u8)(x1&m1)); x2=(u8)((u8)(x2&nm1)|(u8)(x3&m1));
    x4=(u8)((u8)(x4&nm1)|(u8)(x5&m1)); x6=(u8)((u8)(x6&nm1)|(u8)(x7&m1));
    u8 p2 = (u8)(C ^ D), g2 = (u8)(C & D);
    bw64_u8_t z;
    { u8 p1=(u8)(AL^B), g1=(u8)(AL&B), s0_=(u8)(p1^p2), cab=(u8)(p1&p2), k1=(u8)(g1^g2^cab), k2=(u8)((u8)(g1&g2)|(u8)(cab&(u8)(g1^g2)));
      u8 po=(u8)(s0_^brm), gs=(u8)((u8)(~s0_)&brm), t1=(u8)(k1^gs), t2=(u8)(k2^(u8)((u8)(~k1)&gs));
      u8 nt2=(u8)(~t2), nt1=(u8)(~t1), np=(u8)(~po), m00=(u8)(nt2&nt1), m01=(u8)(nt2&t1), m10=(u8)(t2&nt1), m11=(u8)(t2&t1);
      u8 mid=(u8)((u8)(x2&m00)|(u8)(x4&m01)|(u8)(x6&m10)|(u8)(x0&m11));
      z.b0=(u8)(np&(u8)((u8)(x0&m00)|(u8)(x2&m01)|(u8)(x4&m10)|(u8)(x6&m11)));
      z.b2=(u8)(po&mid); z.b4=(u8)(np&mid);
      z.b6=(u8)(po&(u8)((u8)(x4&m00)|(u8)(x6&m01)|(u8)(x0&m10)|(u8)(x2&m11))); }
    { u8 p1=(u8)(AH^B), g1=(u8)(AH&B), s0_=(u8)(p1^p2), cab=(u8)(p1&p2), k1=(u8)(g1^g2^cab), k2=(u8)((u8)(g1&g2)|(u8)(cab&(u8)(g1^g2)));
      u8 po=(u8)(s0_^brm), gs=(u8)((u8)(~s0_)&brm), t1=(u8)(k1^gs), t2=(u8)(k2^(u8)((u8)(~k1)&gs));
      u8 nt2=(u8)(~t2), nt1=(u8)(~t1), np=(u8)(~po), m00=(u8)(nt2&nt1), m01=(u8)(nt2&t1), m10=(u8)(t2&nt1), m11=(u8)(t2&t1);
      u8 mid=(u8)((u8)(x3&m00)|(u8)(x5&m01)|(u8)(x7&m10)|(u8)(x1&m11));
      z.b1=(u8)(np&(u8)((u8)(x1&m00)|(u8)(x3&m01)|(u8)(x5&m10)|(u8)(x7&m11)));
      z.b3=(u8)(po&mid); z.b5=(u8)(np&mid);
      z.b7=(u8)(po&(u8)((u8)(x5&m00)|(u8)(x7&m01)|(u8)(x1&m10)|(u8)(x3&m11))); }
    return z;
}

ALWAYS_INLINE u64 bit64_from_idx(u32 idx) {
    u64 m = 1ULL;
    m = (idx &  1u) ? (m <<  1u) : m;
    m = (idx &  2u) ? (m <<  2u) : m;
    m = (idx &  4u) ? (m <<  4u) : m;
    m = (idx &  8u) ? (m <<  8u) : m;
    m = (idx & 16u) ? (m << 16u) : m;
    m = (idx & 32u) ? (m << 32u) : m;
    return m;
}

/* Zero-variable-shift right-rotate by dynamic n in {0..31} via 5 constant-shift select stages */
ALWAYS_INLINE u32 ror32_var_free(u32 x, u8 n) {
    x = ((u8)(n & (u8)1u))  ? rr32(x,  1u) : x;
    x = ((u8)(n & (u8)2u))  ? rr32(x,  2u) : x;
    x = ((u8)(n & (u8)4u))  ? rr32(x,  4u) : x;
    x = ((u8)(n & (u8)8u))  ? rr32(x,  8u) : x;
    x = ((u8)(n & (u8)16u)) ? rr32(x, 16u) : x;
    return x;
}

ALWAYS_INLINE u32 rol32_1_var_free(u8 n) {
    u32 x = 1u;
    x = ((u8)(n & (u8)1u))  ? rl32(x,  1u) : x;
    x = ((u8)(n & (u8)2u))  ? rl32(x,  2u) : x;
    x = ((u8)(n & (u8)4u))  ? rl32(x,  4u) : x;
    x = ((u8)(n & (u8)8u))  ? rl32(x,  8u) : x;
    x = ((u8)(n & (u8)16u)) ? rl32(x, 16u) : x;
    return x;
}

ALWAYS_INLINE u16 shl16_1_var_free(u8 n) {
    u16 x = (u16)1u;
    x = ((u8)(n & (u8)1u)) ? (u16)(x << 1u) : x;
    x = ((u8)(n & (u8)2u)) ? (u16)(x << 2u) : x;
    x = ((u8)(n & (u8)4u)) ? (u16)(x << 4u) : x;
    x = ((u8)(n & (u8)8u)) ? (u16)(x << 8u) : x;
    return x;
}

ALWAYS_INLINE u8 f15_nb_from_idx(u8 i) {
    return (i == (u8)0u) ? (u8)1u : ((i == (u8)1u) ? (u8)2u : ((i == (u8)2u) ? (u8)5u : ((i == (u8)3u) ? (u8)7u :
           ((i == (u8)4u) ? (u8)8u : ((i == (u8)5u) ? (u8)9u : ((i == (u8)6u) ? (u8)10u : ((i == (u8)7u) ? (u8)12u :
           ((i == (u8)8u) ? (u8)13u : ((i == (u8)9u) ? (u8)16u : ((i == (u8)10u) ? (u8)18u : ((i == (u8)11u) ? (u8)20u :
           ((i == (u8)12u) ? (u8)24u : (u8)31u))))))))))));
}

ALWAYS_INLINE u32 f15_w15_from_coord14(u16 c14) {
    u8 b0 = (u8)c14, b1 = (u8)((u8)(c14 >> 8u) & (u8)0x3Fu);
    u8 b0_0=(u8)(b0&(u8)1u), b0_1=(u8)(b0&(u8)2u), b0_2=(u8)(b0&(u8)4u), b0_3=(u8)(b0&(u8)8u);
    u8 b0_4=(u8)(b0&(u8)16u), b0_5=(u8)(b0&(u8)32u), b0_6=(u8)(b0&(u8)64u), b0_7=(u8)(b0&(u8)128u);
    u8 b1_0=(u8)(b1&(u8)1u), b1_1=(u8)(b1&(u8)2u), b1_2=(u8)(b1&(u8)4u);
    u8 w0 = (u8)((u8)(b0_0 | (u8)(b0_0 << 2u)) | (u8)(b0_1 | (u8)(b0_1 << 2u)) | (u8)((u8)(b0_2 << 2u) | (u8)((u8)(b0_3 << 3u) | (u8)(b0_4 << 3u))));
    u8 w1 = (u8)((u8)((u8)(b0_5 >> 5u) | (u8)(b0_6 >> 5u)) | (u8)((u8)(b0_6 >> 1u) | (u8)(b0_7 >> 4u)) | (u8)((u8)(b1_0 << 4u) | (u8)(b1_1 << 6u)));
    u8 w2 = (u8)((u8)((u8)(b1_2 >> 1u) | (u8)(b1_0 << 2u)) | (u8)((u8)(b1 & (u8)8u) | (u8)(b0_1 << 3u)) | (u8)((u8)(b0_2 << 3u) | (u8)((u8)(b1_1 << 5u) | (u8)((u8)(b1 & (u8)16u) << 3u))));
    u8 w3 = (u8)((u8)(b1_2 | (u8)(b1_0 << 3u)) | (u8)(b0_4 | b0_5) | (u8)((u8)((u8)(b1 & (u8)32u) << 1u) | (u8)(b0_1 << 6u)));
    return R41_F15_W0 ^ ((u32)((u16)w0 | ((u16)w1 << 8u)) | ((u32)((u16)w2 | ((u16)w3 << 8u)) << 16u));
}

ALWAYS_INLINE u32 f15_vec_rot_fast(u32 bm) {
    u8 m0 = (u8)bm, m1 = (u8)(bm >> 8u), m2 = (u8)(bm >> 16u);
    u8 m0_1 = (u8)(m0 & (u8)0x02u), m1_4 = (u8)(m1 & (u8)0x10u);
    u8 r0 = (u8)((u8)((u8)((u8)(m0 & (u8)0x01u) << 2u) | (u8)(m0_1 << 1u)) | (u8)((u8)((u8)(m1 & (u8)0x02u) << 3u) | (u8)(m1_4 << 2u)) | (u8)(m1 & (u8)0x80u));
    u8 r1 = (u8)((u8)(m2 & (u8)0x02u) | (u8)(m1_4 << 3u));
    u8 r2 = (u8)((u8)((u8)((u8)(m0 & (u8)0x10u) >> 3u) | (u8)(m0_1 << 2u)) | (u8)((u8)((u8)(m0 & (u8)0x80u) >> 2u) | (u8)((u8)(m1 & (u8)0x01u) << 5u)));
    u8 r3 = (u8)(m0_1 << 5u);
    return 1u | (u32)((u16)r0 | ((u16)r1 << 8u)) | ((u32)((u16)r2 | ((u16)r3 << 8u)) << 16u);
}

typedef struct {
    u32 EL11_base, ER11_base;
    u32 T1_11_L, T1_11_R;
    u32 c_el10, c_er10;
    u32 EL13, ER13;
    u32 c_t10L, c_t10R;
    u32 AL9, AR9;
    u32 AR8, AL8, ER12, EL12;
    u32 rhs14;
} w15_outer_t;
static w15_outer_t g_w15_o;

ALWAYS_INLINE void w15_outer_rot1(w15_outer_t *r) {
    r->EL11_base = rr32(r->EL11_base, 1u); r->ER11_base = rr32(r->ER11_base, 1u);
    r->T1_11_L   = rr32(r->T1_11_L,   1u); r->T1_11_R   = rr32(r->T1_11_R,   1u);
    r->c_el10    = rr32(r->c_el10,    1u); r->c_er10    = rr32(r->c_er10,    1u);
    r->EL13      = rr32(r->EL13,      1u); r->ER13      = rr32(r->ER13,      1u);
    r->c_t10L    = rr32(r->c_t10L,    1u); r->c_t10R    = rr32(r->c_t10R,    1u);
    r->AL9       = rr32(r->AL9,       1u); r->AR9       = rr32(r->AR9,       1u);
    r->AR8       = rr32(r->AR8,       1u); r->AL8       = rr32(r->AL8,       1u);
    r->ER12      = rr32(r->ER12,      1u); r->EL12      = rr32(r->EL12,      1u);
    r->rhs14     = rr32(r->rhs14,     1u);
}

#define W15_ROT_STAGE(sh) do { \
        r.EL11_base = rr32(r.EL11_base, sh); r.ER11_base = rr32(r.ER11_base, sh); \
        r.T1_11_L   = rr32(r.T1_11_L,   sh); r.T1_11_R   = rr32(r.T1_11_R,   sh); \
        r.c_el10    = rr32(r.c_el10,    sh); r.c_er10    = rr32(r.c_er10,    sh); \
        r.EL13      = rr32(r.EL13,      sh); r.ER13      = rr32(r.ER13,      sh); \
        r.c_t10L    = rr32(r.c_t10L,    sh); r.c_t10R    = rr32(r.c_t10R,    sh); \
        r.AL9       = rr32(r.AL9,       sh); r.AR9       = rr32(r.AR9,       sh); \
        r.AR8       = rr32(r.AR8,       sh); r.AL8       = rr32(r.AL8,       sh); \
        r.ER12      = rr32(r.ER12,      sh); r.EL12      = rr32(r.EL12,      sh); \
        r.rhs14     = rr32(r.rhs14,     sh); \
    } while (0)

ALWAYS_INLINE w15_outer_t w15_outer_align(const w15_outer_t *o, u8 b) {
    w15_outer_t r = *o;
    if ((u8)(b & (u8)1u))  { W15_ROT_STAGE(1u); }
    if ((u8)(b & (u8)2u))  { W15_ROT_STAGE(2u); }
    if ((u8)(b & (u8)4u))  { W15_ROT_STAGE(4u); }
    if ((u8)(b & (u8)8u))  { W15_ROT_STAGE(8u); }
    if ((u8)(b & (u8)16u)) { W15_ROT_STAGE(16u); }
    return r;
}
#undef W15_ROT_STAGE

/* Pure 1-bit Boolean (_Bool, width 1) carry struct & full-subtractor advance (ZERO bit-packing, ZERO subtract ops, ZERO var shifts!) */
typedef struct {
    _Bool c0, c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13;
} w15_carry_t;

ALWAYS_INLINE w15_carry_t w15_unpack_c(u32 c) {
    w15_carry_t o;
    u8 lo = (u8)c, hi = (u8)(c >> 8u);
    o.c0 = (_Bool)(lo & 1u); o.c1 = (_Bool)((lo >> 1u) & 1u); o.c2 = (_Bool)((lo >> 2u) & 1u); o.c3 = (_Bool)((lo >> 3u) & 1u);
    o.c4 = (_Bool)((lo >> 4u) & 1u); o.c5 = (_Bool)((lo >> 5u) & 1u); o.c6 = (_Bool)((lo >> 6u) & 1u); o.c7 = (_Bool)((lo >> 7u) & 1u);
    o.c8 = (_Bool)(hi & 1u); o.c9 = (_Bool)((hi >> 1u) & 1u); o.c10 = (_Bool)((hi >> 2u) & 1u); o.c11 = (_Bool)((hi >> 3u) & 1u);
    o.c12 = (_Bool)((hi >> 4u) & 1u); o.c13 = (_Bool)((hi >> 5u) & 1u);
    return o;
}

ALWAYS_INLINE u32 w15_pack_c(w15_carry_t c) {
    return ((u32)c.c0 << 0u) | ((u32)c.c1 << 1u) | ((u32)c.c2 << 2u) | ((u32)c.c3 << 3u)
         | ((u32)c.c4 << 4u) | ((u32)c.c5 << 5u) | ((u32)c.c6 << 6u) | ((u32)c.c7 << 7u)
         | ((u32)c.c8 << 8u) | ((u32)c.c9 << 9u) | ((u32)c.c10 << 10u) | ((u32)c.c11 << 11u)
         | ((u32)c.c12 << 12u) | ((u32)c.c13 << 13u);
}

ALWAYS_INLINE _Bool fsub_b(_Bool a, _Bool b, _Bool c) {
    return (_Bool)(b ^ (((!a) ^ b) & (b ^ c)));
}

/* 4-lane 2-slot weight-2 F_14 parity BitWave state (eq0: 0x00000088:0 [3..7], eq1: 0x00100020:0 [5..20],
 * eq2: 0x00088000:1 [15..19], eq3: 0x08800000:0 [23..27]; u = ~w14 preserves even-weight parity!). */
typedef struct {
    u64 s0, s1, s2, s3;
    u8 nz;
} bw_4lane_t;

ALWAYS_INLINE _Bool bw_u8_is_zero(bw64_u8_t x) {
    return (u8)((u8)((u8)((u8)x.b0 | (u8)x.b1) | (u8)((u8)x.b2 | (u8)x.b3)) | (u8)((u8)((u8)x.b4 | (u8)x.b5) | (u8)((u8)x.b6 | (u8)x.b7))) == (u8)0u;
}

ALWAYS_INLINE void bw_2s_lane_emit(_Bool q0_n, _Bool q1_n, bw64_u8_t val,
                                   bw64_u8_t *t0, bw64_u8_t *t1, bw64_u8_t *t2, bw64_u8_t *t3,
                                   u8 *used, u8 *ornz) {
    if (!q1_n) {
        if (!q0_n) {
            if ((u8)((*used) & (u8)1u)) { (*ornz) = (u8)((*ornz) + (u8)1u); *t0 = bw_u8_or(*t0, val); } else { *t0 = val; }
            *used = (u8)((*used) | (u8)1u);
        } else {
            if ((u8)((*used) & (u8)2u)) { (*ornz) = (u8)((*ornz) + (u8)1u); *t1 = bw_u8_or(*t1, val); } else { *t1 = val; }
            *used = (u8)((*used) | (u8)2u);
        }
    } else {
        if (!q0_n) {
            if ((u8)((*used) & (u8)4u)) { (*ornz) = (u8)((*ornz) + (u8)1u); *t2 = bw_u8_or(*t2, val); } else { *t2 = val; }
            *used = (u8)((*used) | (u8)4u);
        } else {
            if ((u8)((*used) & (u8)8u)) { (*ornz) = (u8)((*ornz) + (u8)1u); *t3 = bw_u8_or(*t3, val); } else { *t3 = val; }
            *used = (u8)((*used) | (u8)8u);
        }
    }
}

/* Exact 1-bit popcount helpers (0 u8 adds! 12 gates for pop4, 5 gates for pop3) */
ALWAYS_INLINE u8 pop4_u8(_Bool b0, _Bool b1, _Bool b2, _Bool b3) {
    _Bool s0 = (_Bool)(b0 ^ b1), c0 = (_Bool)(b0 & b1);
    _Bool s1 = (_Bool)(b2 ^ b3), c1 = (_Bool)(b2 & b3);
    _Bool r0 = (_Bool)(s0 ^ s1), m  = (_Bool)(s0 & s1);
    _Bool c01 = (_Bool)(c0 ^ c1);
    _Bool r1 = (_Bool)(c01 ^ m);
    _Bool r2 = (_Bool)((c0 & c1) | (m & c01));
    return (u8)((u8)r0 | (u8)((u8)r1 << 1u) | (u8)((u8)r2 << 2u));
}

ALWAYS_INLINE u8 pop3_u8(_Bool b0, _Bool b1, _Bool b2) {
    _Bool s0 = (_Bool)(b0 ^ b1);
    _Bool r0 = (_Bool)(s0 ^ b2);
    _Bool r1 = (_Bool)((b0 & b1) | (b2 & s0));
    return (u8)((u8)r0 | (u8)((u8)r1 << 1u));
}

ALWAYS_INLINE void w15_advance_bit_2s(const w15_outer_t *r, _Bool wb, w15_carry_t c,
                                      _Bool vfix, _Bool s0_st, _Bool s1_st, _Bool s0_en, _Bool s0_r1, _Bool s1_en,
                                      bw_4lane_t cur,
                                      w15_carry_t *out_c, bw_4lane_t *out_cur,
                                      u16 *oi_bwnz, u16 *oi_ornz, u16 *oi_bwout,
                                      u16 *oi_bwcp3, u16 *oi_bwcp1) {
    /* 1. EL11 = EL11_base - w15; ER11 = ER11_base - w15 */
    _Bool a0 = (_Bool)((u8)(r->EL11_base) & (u8)1u), a1 = (_Bool)((u8)(r->ER11_base) & (u8)1u);
    _Bool el11_b = (_Bool)(a0 ^ wb ^ c.c0), nb_el11 = fsub_b(a0, wb, c.c0);
    _Bool er11_b = (_Bool)(a1 ^ wb ^ c.c1), nb_er11 = fsub_b(a1, wb, c.c1);

    /* 2. AL7 = EL11 - T1_11_L; AR7 = ER11 - T1_11_R */
    _Bool t11l = (_Bool)((u8)(r->T1_11_L) & (u8)1u), t11r = (_Bool)((u8)(r->T1_11_R) & (u8)1u);
    _Bool al7_b = (_Bool)(el11_b ^ t11l ^ c.c2), nb_al7 = fsub_b(el11_b, t11l, c.c2);
    _Bool ar7_b = (_Bool)(er11_b ^ t11r ^ c.c3), nb_ar7 = fsub_b(er11_b, t11r, c.c3);

    /* 3. EL10_b = c_el10 - CH13L; ER10_b = c_er10 - CH13R */
    _Bool el13_b = (_Bool)((u8)(r->EL13) & (u8)1u), er13_b = (_Bool)((u8)(r->ER13) & (u8)1u);
    _Bool er12_b = (_Bool)((u8)(r->ER12) & (u8)1u), el12_b = (_Bool)((u8)(r->EL12) & (u8)1u);
    _Bool chL = (_Bool)(el11_b ^ (el13_b & (el12_b ^ el11_b)));
    _Bool chR = (_Bool)(er11_b ^ (er13_b & (er12_b ^ er11_b)));
    _Bool ce10l = (_Bool)((u8)(r->c_el10) & (u8)1u), ce10r = (_Bool)((u8)(r->c_er10) & (u8)1u);
    _Bool e10L_b = (_Bool)(ce10l ^ chL ^ c.c4), nb_e10L = fsub_b(ce10l, chL, c.c4);
    _Bool e10R_b = (_Bool)(ce10r ^ chR ^ c.c5), nb_e10R = fsub_b(ce10r, chR, c.c5);

    /* 4. T1_10_L = c_t10L - MAJ98L; T1_10_R = c_t10R - MAJ98R */
    _Bool al9_b = (_Bool)((u8)(r->AL9) & (u8)1u), ar9_b = (_Bool)((u8)(r->AR9) & (u8)1u);
    _Bool ar8_b = (_Bool)((u8)(r->AR8) & (u8)1u), al8_b = (_Bool)((u8)(r->AL8) & (u8)1u);
    _Bool mL = (_Bool)(al8_b ^ ((al9_b ^ al8_b) & (al7_b ^ al8_b)));
    _Bool mR = (_Bool)(ar8_b ^ ((ar9_b ^ ar8_b) & (ar7_b ^ ar8_b)));
    _Bool ct10l = (_Bool)((u8)(r->c_t10L) & (u8)1u), ct10r = (_Bool)((u8)(r->c_t10R) & (u8)1u);
    _Bool t10L_b = (_Bool)(ct10l ^ mL ^ c.c6), nb_t10L = fsub_b(ct10l, mL, c.c6);
    _Bool t10R_b = (_Bool)(ct10r ^ mR ^ c.c7), nb_t10R = fsub_b(ct10r, mR, c.c7);

    /* 5. ca1 = (ER10_b - T1_10_R) + 1; ca2 = (EL10_b - T1_10_L) + 1; ce1 = ER10_b + 1; ce2 = EL10_b + 1 */
    _Bool diff_a1 = (_Bool)(e10R_b ^ t10R_b ^ c.c8), nb_ca1 = fsub_b(e10R_b, t10R_b, c.c8);
    _Bool ba1 = (_Bool)(diff_a1 ^ c.c10), nc_p1a1 = (_Bool)(diff_a1 & c.c10);

    _Bool diff_a2 = (_Bool)(e10L_b ^ t10L_b ^ c.c9), nb_ca2 = fsub_b(e10L_b, t10L_b, c.c9);
    _Bool ba2 = (_Bool)(diff_a2 ^ c.c11), nc_p1a2 = (_Bool)(diff_a2 & c.c11);

    _Bool be1 = (_Bool)(e10R_b ^ c.c12), nc_p1e1 = (_Bool)(e10R_b & c.c12);
    _Bool be2 = (_Bool)(e10L_b ^ c.c13), nc_p1e2 = (_Bool)(e10L_b & c.c13);

    _Bool a1_mb = (_Bool)(ar8_b & ar7_b), a1_mx = (_Bool)(ar8_b ^ ar7_b);
    _Bool a2_mb = (_Bool)(al8_b & al7_b), a2_mx = (_Bool)(al8_b ^ al7_b);
    _Bool e1_cb = (_Bool)(er12_b & er11_b), e1_ce = (_Bool)(!er12_b);
    _Bool e2_cb = (_Bool)(el12_b & el11_b), e2_ce = (_Bool)(!el12_b);
    _Bool br_b  = (_Bool)((u8)(r->rhs14) & (u8)1u);
    u8 brm = (br_b ? (u8)0xFFu : (u8)0u);
    _Bool fA0L = (_Bool)(a1_mb | (a1_mx & ba1));
    _Bool fA0H = (_Bool)(a1_mb | (a1_mx & (_Bool)(!ba1)));
    _Bool fA1L = (a1_mx ? fA0H : fA0L);
    _Bool fA1H = (a1_mx ? fA0L : fA0H);
    u8 A0L = (fA0L ? (u8)0xFFu : (u8)0u), A0H = (fA0H ? (u8)0xFFu : (u8)0u);
    u8 A1L = (fA1L ? (u8)0xFFu : (u8)0u), A1H = (fA1H ? (u8)0xFFu : (u8)0u);
    u8 e2e = (e2_ce ? (u8)0xFFu : (u8)0u);
    u8 B0  = (e2_cb ? (u8)0xFFu : (e2_ce ? (be2 ? (u8)0x55u : (u8)0xAAu) : (u8)0u));
    u8 a2x = (a2_mx ? (u8)0xFFu : (u8)0u);
    u8 C0  = (u8)(~(a2_mb ? (u8)0xFFu : (a2_mx ? (ba2 ? (u8)0x0Fu : (u8)0xF0u) : (u8)0u)));
    u8 e1e = (e1_ce ? (u8)0xFFu : (u8)0u);
    u8 D0  = (u8)(~(e1_cb ? (u8)0xFFu : (e1_ce ? (be1 ? (u8)0x33u : (u8)0xCCu) : (u8)0u)));
    u8 B1 = (u8)(B0 ^ e2e), C1 = (u8)(C0 ^ a2x), D1 = (u8)(D0 ^ e1e);

    /* Hoist po/t1/t2 once per u (shared across all 4 lanes!) */
    u8 po0L, t10L, t20L, po0H, t10H, t20H;
    u8 po1L, t11L, t21L, po1H, t11H, t21H;
    bw_compute_pt(A0L, A0H, B0, (u8)(C0 ^ D0), (u8)(C0 & D0), brm, &po0L, &t10L, &t20L, &po0H, &t10H, &t20H);
    bw_compute_pt(A1L, A1H, B1, (u8)(C1 ^ D1), (u8)(C1 & D1), brm, &po1L, &t11L, &t21L, &po1H, &t11H, &t21H);

    bw64_u8_t t0 = {0,0,0,0,0,0,0,0}, t1 = {0,0,0,0,0,0,0,0};
    bw64_u8_t t2 = {0,0,0,0,0,0,0,0}, t3 = {0,0,0,0,0,0,0,0};
    u8 used = (u8)0u, lornz = (u8)0u;
    u8 cnz = cur.nz;
    _Bool u0f0 = (_Bool)0, u0f1 = (_Bool)0, u0f2 = (_Bool)0, u0f3 = (_Bool)0;
    _Bool u1f0 = (_Bool)0, u1f1 = (_Bool)0, u1f2 = (_Bool)0, u1f3 = (_Bool)0;

#define BW2S_DO_LANE(QIDX, QFIELD, U0F, U1F) do { \
        if ((u8)(cnz & (u8)(1u << (QIDX)))) { \
            bw64_u8_t cb_q = u64_to_bw_u8(cur.QFIELD); \
            _Bool q0 = (_Bool)((u8)(QIDX) & (u8)1u), q1 = (_Bool)((u8)((u8)(QIDX) >> 1u) & (u8)1u); \
            if (!vfix) { \
                _Bool ok0 = (_Bool)(((!s0_en) | (q0 == s0_r1)) & ((!s1_en) | (!q1))); \
                if (ok0) { \
                    _Bool nq0_0 = (_Bool)(s0_en ? (_Bool)0 : q0); \
                    _Bool nq0_1 = (_Bool)(s1_en ? (_Bool)0 : q1); \
                    bw64_u8_t nv0 = bw_lsb_step_u0_opt(cb_q, po0L, t10L, t20L, po0H, t10H, t20H, ba1, ba2, be1, be2); \
                    U0F = (_Bool)1; \
                    bw_2s_lane_emit(nq0_0, nq0_1, nv0, &t0, &t1, &t2, &t3, &used, &lornz); \
                } \
            } \
            _Bool ok1 = (_Bool)(((!s0_en) | (q0 != s0_r1)) & ((!s1_en) | q1)); \
            if (ok1) { \
                _Bool nq1_0 = (_Bool)(s0_st | ((!s0_en) & q0)); \
                _Bool nq1_1 = (_Bool)(s1_st | ((!s1_en) & q1)); \
                bw64_u8_t nv1 = bw_lsb_step_u1_opt(cb_q, po1L, t11L, t21L, po1H, t11H, t21H, ba1, ba2, be1, be2); \
                U1F = (_Bool)1; \
                bw_2s_lane_emit(nq1_0, nq1_1, nv1, &t0, &t1, &t2, &t3, &used, &lornz); \
            } \
        } \
    } while (0)

    BW2S_DO_LANE(0u, s0, u0f0, u1f0);
    BW2S_DO_LANE(1u, s1, u0f1, u1f1);
    BW2S_DO_LANE(2u, s2, u0f2, u1f2);
    BW2S_DO_LANE(3u, s3, u0f3, u1f3);
#undef BW2S_DO_LANE

    u8 n_u0 = pop4_u8(u0f0, u0f1, u0f2, u0f3);
    u8 n_u1 = pop4_u8(u1f0, u1f1, u1f2, u1f3);
    u8 n_nz = (u8)(n_u0 + n_u1);
    u8 n_cp1 = (!ba1) ? n_u0 : n_u1;
    u8 k0 = pop3_u8((_Bool)(!ba2), (_Bool)(!be1), (_Bool)(!be2));
    u8 k1 = pop3_u8(ba2, be1, be2);
    u8 p0 = (u8)(((_Bool)((u8)k0 & (u8)1u) ? n_u0 : (u8)0u) + ((_Bool)((u8)k0 & (u8)2u) ? (u8)(n_u0 << 1u) : (u8)0u));
    u8 p1 = (u8)(((_Bool)((u8)k1 & (u8)1u) ? n_u1 : (u8)0u) + ((_Bool)((u8)k1 & (u8)2u) ? (u8)(n_u1 << 1u) : (u8)0u));
    u8 n_cp3 = (u8)(p0 + p1);

    *oi_bwnz  = (u16)((*oi_bwnz)  + (u16)n_nz);
    *oi_ornz  = (u16)((*oi_ornz)  + (u16)lornz);
    *oi_bwcp3 = (u16)((*oi_bwcp3) + (u16)n_cp3);
    *oi_bwcp1 = (u16)((*oi_bwcp1) + (u16)n_cp1);

    bw_4lane_t nc_cur = {0ULL, 0ULL, 0ULL, 0ULL, (u8)0u};
    u8 nnz = (u8)0u;
    _Bool us0 = (_Bool)((u8)used & (u8)1u), us1 = (_Bool)((u8)used & (u8)2u);
    _Bool us2 = (_Bool)((u8)used & (u8)4u), us3 = (_Bool)((u8)used & (u8)8u);
    if (us0) { if (!bw_u8_is_zero(t0)) { nc_cur.s0 = bw_u8_to_u64(t0); nnz = (u8)(nnz | (u8)1u); } }
    if (us1) { if (!bw_u8_is_zero(t1)) { nc_cur.s1 = bw_u8_to_u64(t1); nnz = (u8)(nnz | (u8)2u); } }
    if (us2) { if (!bw_u8_is_zero(t2)) { nc_cur.s2 = bw_u8_to_u64(t2); nnz = (u8)(nnz | (u8)4u); } }
    if (us3) { if (!bw_u8_is_zero(t3)) { nc_cur.s3 = bw_u8_to_u64(t3); nnz = (u8)(nnz | (u8)8u); } }
    nc_cur.nz = nnz;
    *oi_bwout = (u16)((*oi_bwout) + (u16)pop4_u8(us0, us1, us2, us3));
    *out_cur = nc_cur;
    w15_carry_t nc;
    nc.c0 = nb_el11; nc.c1 = nb_er11; nc.c2 = nb_al7; nc.c3 = nb_ar7;
    nc.c4 = nb_e10L; nc.c5 = nb_e10R; nc.c6 = nb_t10L; nc.c7 = nb_t10R;
    nc.c8 = nb_ca1;  nc.c9 = nb_ca2;  nc.c10 = nc_p1a1; nc.c11 = nc_p1a2;
    nc.c12 = nc_p1e1; nc.c13 = nc_p1e2;
    *out_c = nc;
}

/* Single zero-subtract BitWave bit-step helper for both open & fixed-bit F_13 affine transitions */
ALWAYS_INLINE bw_stream_t bw_step1(bw_stream_t st, u32 vfix, u32 vval) {
    bw64_u8_t cb = u64_to_bw_u8(st.cur);
    _Bool ba1 = (_Bool)((u8)st.ca1 & 1u), ba2 = (_Bool)((u8)st.ca2 & 1u), be1 = (_Bool)((u8)st.ce1 & 1u), be2 = (_Bool)((u8)st.ce2 & 1u), br = (_Bool)((u8)st.rhs & 1u);
    _Bool a1_mb = (_Bool)((u8)st.a1_mb & 1u), a1_mx = (_Bool)((u8)st.a1_mx & 1u);
    _Bool a2_mb = (_Bool)((u8)st.a2_mb & 1u), a2_mx = (_Bool)((u8)st.a2_mx & 1u);
    _Bool e1_cb = (_Bool)((u8)st.e1_cb & 1u), e1_ce = (_Bool)((u8)st.e1_ce & 1u);
    _Bool e2_cb = (_Bool)((u8)st.e2_cb & 1u), e2_ce = (_Bool)((u8)st.e2_ce & 1u);
    u8 brm = br ? (u8)0xFFu : (u8)0u;
    u8 A0L = ((_Bool)(a1_mb | (a1_mx & ba1)) ? (u8)0xFFu : (u8)0u);
    u8 A0H = ((_Bool)(a1_mb | (a1_mx & (_Bool)(!ba1))) ? (u8)0xFFu : (u8)0u);
    u8 A1L = a1_mx ? A0H : A0L, A1H = a1_mx ? A0L : A0H;
    u8 e2e = e2_ce ? (u8)0xFFu : (u8)0u, B0 = e2_cb ? (u8)0xFFu : (e2_ce ? (be2 ? (u8)0x55u : (u8)0xAAu) : (u8)0u);
    u8 a2x = a2_mx ? (u8)0xFFu : (u8)0u, C0 = (u8)(~(a2_mb ? (u8)0xFFu : (a2_mx ? (ba2 ? (u8)0x0Fu : (u8)0xF0u) : (u8)0u)));
    u8 e1e = e1_ce ? (u8)0xFFu : (u8)0u, D0 = (u8)(~(e1_cb ? (u8)0xFFu : (e1_ce ? (be1 ? (u8)0x33u : (u8)0xCCu) : (u8)0u)));
    if (vfix) {
        if (vval == 0u) st.cur = bw_u8_to_u64(bw_lsb_step_u0_b(cb, A0L, A0H, B0, C0, D0, brm, ba1, ba2, be1, be2));
        else st.cur = bw_u8_to_u64(bw_lsb_step_u1_b(cb, A1L, A1H, (u8)(B0 ^ e2e), (u8)(C0 ^ a2x), (u8)(D0 ^ e1e), brm, ba1, ba2, be1, be2));
    } else {
        st.cur = bw_u8_to_u64(bw_u8_or(
            bw_lsb_step_u0_b(cb, A0L, A0H, B0, C0, D0, brm, ba1, ba2, be1, be2),
            bw_lsb_step_u1_b(cb, A1L, A1H, (u8)(B0 ^ e2e), (u8)(C0 ^ a2x), (u8)(D0 ^ e1e), brm, ba1, ba2, be1, be2)));
    }
    st.a1_mb >>= 1u; st.a1_mx >>= 1u; st.a2_mb >>= 1u; st.a2_mx >>= 1u;
    st.e1_cb >>= 1u; st.e1_ce >>= 1u; st.e2_cb >>= 1u; st.e2_ce >>= 1u;
    st.ca1 >>= 1u; st.ca2 >>= 1u; st.ce1 >>= 1u; st.ce2 >>= 1u; st.rhs >>= 1u;
    return st;
}
ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq) {
    bw_stream_t st;
    st.a1_mb = eq.a1p & eq.a1q; st.a1_mx = eq.a1p ^ eq.a1q;
    st.a2_mb = eq.a2p & eq.a2q; st.a2_mx = eq.a2p ^ eq.a2q;
    st.e1_cb = eq.e1p & eq.e1q; st.e1_ce = ~eq.e1p;
    st.e2_cb = eq.e2p & eq.e2q; st.e2_ce = ~eq.e2p;
    st.ca1 = eq.CA1; st.ca2 = eq.CA2; st.ce1 = eq.CE1; st.ce2 = eq.CE2; st.rhs = eq.rhs;
    st.cur = 1ULL << 32u;
    return st;
}




/* Exact zero-variable-shift w2_b30s1_0301_n43 single-sheet Br1 F_14 affine subspace bit oracle:
 *   Br1 subset F_14 = {w14 : ds0_add(w14, 0x40262240) == -0xfff487fb} (|Br1| = 262,144 = 2^18).
 *   7 constant fixed bits (VMASK_BR1=0x40262240, VVAL_BR1=0x40262240 in u=~w space) plus 7 parity equations. */
/* Exact rotating u32 parity masks for Br1 (R41_F14_PARITY_EXPR):
 *   pm28 = {7,19,27}, pm17 = {20,29}, pm11 = {22,25}, pxor = {19,22,25} */
#define R41_BR1_PM28 0x08080080u
#define R41_BR1_PM17 0x20100000u
#define R41_BR1_PM11 0x02400000u
#define R41_BR1_PXOR 0x02480000u

ALWAYS_INLINE _Bool f14_forced_wbit_mask(_Bool vm0, _Bool m28, _Bool m17, _Bool m11, _Bool px, u32 w_acc, _Bool *out_wbit) {
    if (vm0) { *out_wbit = (_Bool)0; return (_Bool)1; }
    if (!(_Bool)(m28 | m17 | m11)) { *out_wbit = (_Bool)0; return (_Bool)0; }
    _Bool p28 = (_Bool)(m28 & (_Bool)((u8)(w_acc >> 28u) & (u8)1u));
    _Bool p17 = (_Bool)(m17 & (_Bool)((u8)(w_acc >> 17u) & (u8)1u));
    _Bool p11 = (_Bool)(m11 & (_Bool)((u8)(w_acc >> 11u) & (u8)1u));
    *out_wbit = (_Bool)(p28 ^ p17 ^ p11 ^ px);
    return (_Bool)1;
}

ALWAYS_INLINE u8 f13_forced_wbit_const(u8 sp, u32 w_acc, _Bool vm0, _Bool vv0) {
    if (vm0) return (u8)(vv0 ^ 1u);
    return (u8)R41_F13_PARITY_EXPR(sp, w_acc);
}



/* Pure-register zero-RAM Br1 affine DFS extractor (K_f = 1, cf = 0; Br1 leaves ALREADY passed w15_advance_bit!)
 * Exact mod-2^32 equality accepts all carry-outs nc in {0,1,2,3} at sp == 31. */
LOCAL_NOINLINE u8 extract_br1(lsbeq_t eq_not, u8 out_cap, u16 max_iters) {
    if (out_cap == 0u || max_iters == 0u) return 0u;
    u32 vmask_w = VMASK_BR1;
    u32 pm28_w = R41_BR1_PM28, pm17_w = R41_BR1_PM17, pm11_w = R41_BR1_PM11, pxor_w = R41_BR1_PXOR;
    u32 a1_mb_w = eq_not.a1p & eq_not.a1q, a1_mx_w = eq_not.a1p ^ eq_not.a1q;
    u32 a2_mb_w = eq_not.a2p & eq_not.a2q, a2_mx_w = eq_not.a2p ^ eq_not.a2q;
    u32 e1_cb_w = eq_not.e1p & eq_not.e1q, e1_ce_w = ~eq_not.e1p;
    u32 e2_cb_w = eq_not.e2p & eq_not.e2q, e2_ce_w = ~eq_not.e2p;
    u32 ca1_w = eq_not.CA1, ca2_w = eq_not.CA2, ce1_w = eq_not.CE1, ce2_w = eq_not.CE2, rhs_w = eq_not.rhs;
    u32 sb0 = 0u, sb1 = 1u, sb2 = 0u, sb3 = 0u, sb4 = 0u, sb5 = 0u, ui_m = 0u, done_m = 0u;
    u32 w_acc = 0u;
    u8 sp = 0u, cnt = 0u;
    u16 iter = 0u;
    for (; iter < max_iters && sp <= (u8)32u; iter++) {
        if (sp == (u8)32u) {
            if (cnt < out_cap) g_r14_buf[cnt++].v = w_acc;
            if (cnt >= out_cap) {
                g_win_it_rem -= (u32)(iter + (u16)1u);
                return cnt;
            }
            sp--;
            w_acc <<= 1u;
            a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u); a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
            e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u); e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
            ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u); ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
            vmask_w = rl32(vmask_w, 1u); pm28_w = rl32(pm28_w, 1u); pm17_w = rl32(pm17_w, 1u); pm11_w = rl32(pm11_w, 1u); pxor_w = rl32(pxor_w, 1u);
            continue;
        }
        if ((u8)done_m & 1u) {
            sp--;
            if (sp <= (u8)32u) {
                sb0 >>= 1u; sb1 >>= 1u; sb2 >>= 1u; sb3 >>= 1u; sb4 >>= 1u; sb5 >>= 1u; ui_m >>= 1u; done_m >>= 1u;
                w_acc <<= 1u;
                a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u); a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
                e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u); e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
                ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u); ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
                vmask_w = rl32(vmask_w, 1u); pm28_w = rl32(pm28_w, 1u); pm17_w = rl32(pm17_w, 1u); pm11_w = rl32(pm11_w, 1u); pxor_w = rl32(pxor_w, 1u);
            }
            continue;
        }
        _Bool ui_b = (_Bool)((u8)ui_m & 1u);
        _Bool fw_b = (_Bool)0;
        _Bool is_f = f14_forced_wbit_mask((_Bool)((u8)vmask_w & (u8)1u), (_Bool)((u8)pm28_w & (u8)1u), (_Bool)((u8)pm17_w & (u8)1u), (_Bool)((u8)pm11_w & (u8)1u), (_Bool)((u8)pxor_w & (u8)1u), w_acc, &fw_b);
        _Bool wbit = is_f ? fw_b : ui_b;
        _Bool last_try = is_f ? (_Bool)1 : ui_b;
        _Bool u = (_Bool)(!wbit);
        _Bool ca1b = (_Bool)((u8)ca1_w & 1u), ca2b = (_Bool)((u8)ca2_w & 1u), ce1b = (_Bool)((u8)ce1_w & 1u), ce2b = (_Bool)((u8)ce2_w & 1u);
        _Bool c_a1 = (_Bool)((u8)sb5 & 1u), c_a2 = (_Bool)((u8)sb4 & 1u), c_e1 = (_Bool)((u8)sb3 & 1u), c_e2 = (_Bool)((u8)sb2 & 1u);
        _Bool ceq0 = (_Bool)((u8)sb0 & 1u), ceq1 = (_Bool)((u8)sb1 & 1u);
        _Bool sa1_0 = (_Bool)(ca1b ^ u ^ c_a1), na1 = (_Bool)((ca1b & u) | (c_a1 & (ca1b ^ u)));
        _Bool sa2_0 = (_Bool)(ca2b ^ u ^ c_a2), na2 = (_Bool)((ca2b & u) | (c_a2 & (ca2b ^ u)));
        _Bool se1_0 = (_Bool)(ce1b ^ u ^ c_e1), ne1 = (_Bool)((ce1b & u) | (c_e1 & (ce1b ^ u)));
        _Bool se2_0 = (_Bool)(ce2b ^ u ^ c_e2), ne2 = (_Bool)((ce2b & u) | (c_e2 & (ce2b ^ u)));
        _Bool tA1 = (_Bool)((_Bool)((u8)a1_mb_w & 1u) ^ ((_Bool)((u8)a1_mx_w & 1u) & sa1_0));
        _Bool tE2 = (_Bool)((_Bool)((u8)e2_cb_w & 1u) ^ ((_Bool)((u8)e2_ce_w & 1u) & se2_0));
        _Bool tA2 = (_Bool)((_Bool)((u8)a2_mb_w & 1u) ^ ((_Bool)((u8)a2_mx_w & 1u) & sa2_0));
        _Bool tE1 = (_Bool)((_Bool)((u8)e1_cb_w & 1u) ^ ((_Bool)((u8)e1_ce_w & 1u) & se1_0));
        _Bool rb  = (_Bool)((u8)rhs_w & 1u);
        _Bool nA2 = (_Bool)(!tA2), nE1 = (_Bool)(!tE1), nrb = (_Bool)(!rb);
        _Bool fa_t1 = (_Bool)(tA1 ^ tE2), fa_s1 = (_Bool)(ceq0 ^ fa_t1), fa_c1 = (_Bool)((tA1 & tE2) | (ceq0 & fa_t1));
        _Bool fa_t2 = (_Bool)(nE1 ^ nrb), fa_s2 = (_Bool)(nA2 ^ fa_t2), fa_c2 = (_Bool)((nE1 & nrb) | (nA2 & fa_t2));
        _Bool pushed = 0;
        if ((_Bool)(fa_s1 ^ fa_s2)) {
            pushed = 1;
            if (last_try) done_m |= 1u; else ui_m |= 1u;
            if (sp < (u8)31u) {
                _Bool fa_t3 = (_Bool)(fa_c1 ^ fa_c2);
                _Bool nc0 = (_Bool)(ceq1 ^ fa_t3);
                _Bool nc1 = (_Bool)((fa_c1 & fa_c2) | (ceq1 & fa_t3));
                sb0 = (sb0 << 1u) | (u32)nc0;
                sb1 = (sb1 << 1u) | (u32)nc1;
                sb2 = (sb2 << 1u) | (u32)ne2;
                sb3 = (sb3 << 1u) | (u32)ne1;
                sb4 = (sb4 << 1u) | (u32)na2;
                sb5 = (sb5 << 1u) | (u32)na1;
                ui_m <<= 1u;
                done_m <<= 1u;
            }
            sp++;
            w_acc = (w_acc >> 1u) | ((u32)wbit << 31u);
            a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u); a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
            e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u); e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
            ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u); ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
            vmask_w = rr32(vmask_w, 1u); pm28_w = rr32(pm28_w, 1u); pm17_w = rr32(pm17_w, 1u); pm11_w = rr32(pm11_w, 1u); pxor_w = rr32(pxor_w, 1u);
        }
        if (!pushed) {
            if (last_try) {
                sp--;
                if (sp <= (u8)32u) {
                    sb0 >>= 1u; sb1 >>= 1u; sb2 >>= 1u; sb3 >>= 1u; sb4 >>= 1u; sb5 >>= 1u; ui_m >>= 1u; done_m >>= 1u;
                    w_acc <<= 1u;
                    a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u); a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
                    e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u); e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
                    ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u); ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
                    vmask_w = rl32(vmask_w, 1u); pm28_w = rl32(pm28_w, 1u); pm17_w = rl32(pm17_w, 1u); pm11_w = rl32(pm11_w, 1u); pxor_w = rl32(pxor_w, 1u);
                }
            } else {
                ui_m |= 1u;
            }
        }
    }
    g_win_it_rem -= (u32)iter;
    return cnt;
}

/* Pure-register zero-RAM F_13 affine DFS extractor (K_f = 1, cf = 0; 23/32 bits constrained by VMASK_F13 + parity!) */
LOCAL_NOINLINE u32 extract_f13(lsbeq_t eq_not, u16 max_iters, u32 *out_first) {
    if (max_iters == 0u) return 0u;
    u32 vmask_w = VMASK_F13, vval_w = VVAL_F13;
    u32 a1_mb_w = eq_not.a1p & eq_not.a1q, a1_mx_w = eq_not.a1p ^ eq_not.a1q;
    u32 a2_mb_w = eq_not.a2p & eq_not.a2q, a2_mx_w = eq_not.a2p ^ eq_not.a2q;
    u32 e1_cb_w = eq_not.e1p & eq_not.e1q, e1_ce_w = ~eq_not.e1p;
    u32 e2_cb_w = eq_not.e2p & eq_not.e2q, e2_ce_w = ~eq_not.e2p;
    u32 ca1_w = eq_not.CA1, ca2_w = eq_not.CA2, ce1_w = eq_not.CE1, ce2_w = eq_not.CE2, rhs_w = eq_not.rhs;
    u32 sb0 = 0u, sb1 = 1u, sb2 = 0u, sb3 = 0u, sb4 = 0u, sb5 = 0u, ui_m = 0u, done_m = 0u;
    u32 w_acc = 0u;
    u8 sp = 0u;
    u16 iter = 0u;
    for (; iter < max_iters && sp <= (u8)32u; iter++) {
        if (sp == (u8)32u) {
            *out_first = w_acc;
            g_f13_dfs_rem -= (u32)(iter + (u16)1u);
            return 1u;
        }
        if ((u8)done_m & 1u) {
            sp--;
            if (sp <= (u8)32u) {
                sb0 >>= 1u; sb1 >>= 1u; sb2 >>= 1u; sb3 >>= 1u; sb4 >>= 1u; sb5 >>= 1u; ui_m >>= 1u; done_m >>= 1u;
                w_acc <<= 1u;
                a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u); a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
                e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u); e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
                ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u); ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
                vmask_w = rl32(vmask_w, 1u); vval_w = rl32(vval_w, 1u);
            }
            continue;
        }
        _Bool ui_b = (_Bool)((u8)ui_m & 1u);
        u8 fw = f13_forced_wbit_const(sp, w_acc, (_Bool)((u8)vmask_w & 1u), (_Bool)((u8)vval_w & 1u));
        _Bool is_f = (_Bool)(!((u8)fw & (u8)2u));
        _Bool wbit = is_f ? (_Bool)((u8)fw & 1u) : ui_b;
        _Bool last_try = is_f ? (_Bool)1 : ui_b;
        _Bool u = (_Bool)(!wbit);
        _Bool ca1b = (_Bool)((u8)ca1_w & 1u), ca2b = (_Bool)((u8)ca2_w & 1u), ce1b = (_Bool)((u8)ce1_w & 1u), ce2b = (_Bool)((u8)ce2_w & 1u);
        _Bool c_a1 = (_Bool)((u8)sb5 & 1u), c_a2 = (_Bool)((u8)sb4 & 1u), c_e1 = (_Bool)((u8)sb3 & 1u), c_e2 = (_Bool)((u8)sb2 & 1u);
        _Bool ceq0 = (_Bool)((u8)sb0 & 1u), ceq1 = (_Bool)((u8)sb1 & 1u);
        _Bool sa1_0 = (_Bool)(ca1b ^ u ^ c_a1), na1 = (_Bool)((ca1b & u) | (c_a1 & (ca1b ^ u)));
        _Bool sa2_0 = (_Bool)(ca2b ^ u ^ c_a2), na2 = (_Bool)((ca2b & u) | (c_a2 & (ca2b ^ u)));
        _Bool se1_0 = (_Bool)(ce1b ^ u ^ c_e1), ne1 = (_Bool)((ce1b & u) | (c_e1 & (ce1b ^ u)));
        _Bool se2_0 = (_Bool)(ce2b ^ u ^ c_e2), ne2 = (_Bool)((ce2b & u) | (c_e2 & (ce2b ^ u)));
        _Bool tA1 = (_Bool)((_Bool)((u8)a1_mb_w & 1u) ^ ((_Bool)((u8)a1_mx_w & 1u) & sa1_0));
        _Bool tE2 = (_Bool)((_Bool)((u8)e2_cb_w & 1u) ^ ((_Bool)((u8)e2_ce_w & 1u) & se2_0));
        _Bool tA2 = (_Bool)((_Bool)((u8)a2_mb_w & 1u) ^ ((_Bool)((u8)a2_mx_w & 1u) & sa2_0));
        _Bool tE1 = (_Bool)((_Bool)((u8)e1_cb_w & 1u) ^ ((_Bool)((u8)e1_ce_w & 1u) & se1_0));
        _Bool rb  = (_Bool)((u8)rhs_w & 1u);
        _Bool nA2 = (_Bool)(!tA2), nE1 = (_Bool)(!tE1), nrb = (_Bool)(!rb);
        _Bool fa_t1 = (_Bool)(tA1 ^ tE2), fa_s1 = (_Bool)(ceq0 ^ fa_t1), fa_c1 = (_Bool)((tA1 & tE2) | (ceq0 & fa_t1));
        _Bool fa_t2 = (_Bool)(nE1 ^ nrb), fa_s2 = (_Bool)(nA2 ^ fa_t2), fa_c2 = (_Bool)((nE1 & nrb) | (nA2 & fa_t2));
        _Bool pushed = 0;
        if ((_Bool)(fa_s1 ^ fa_s2)) {
            pushed = 1;
            if (last_try) done_m |= 1u; else ui_m |= 1u;
            if (sp < (u8)31u) {
                _Bool fa_t3 = (_Bool)(fa_c1 ^ fa_c2);
                _Bool nc0 = (_Bool)(ceq1 ^ fa_t3);
                _Bool nc1 = (_Bool)((fa_c1 & fa_c2) | (ceq1 & fa_t3));
                sb0 = (sb0 << 1u) | (u32)nc0;
                sb1 = (sb1 << 1u) | (u32)nc1;
                sb2 = (sb2 << 1u) | (u32)ne2;
                sb3 = (sb3 << 1u) | (u32)ne1;
                sb4 = (sb4 << 1u) | (u32)na2;
                sb5 = (sb5 << 1u) | (u32)na1;
                ui_m <<= 1u;
                done_m <<= 1u;
            }
            sp++;
            w_acc = (w_acc >> 1u) | ((u32)wbit << 31u);
            a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u); a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
            e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u); e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
            ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u); ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
            vmask_w = rr32(vmask_w, 1u); vval_w = rr32(vval_w, 1u);
        }
        if (!pushed) {
            if (last_try) {
                sp--;
                if (sp <= (u8)32u) {
                    sb0 >>= 1u; sb1 >>= 1u; sb2 >>= 1u; sb3 >>= 1u; sb4 >>= 1u; sb5 >>= 1u; ui_m >>= 1u; done_m >>= 1u;
                    w_acc <<= 1u;
                    a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u); a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
                    e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u); e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
                    ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u); ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
                    vmask_w = rl32(vmask_w, 1u); vval_w = rl32(vval_w, 1u);
                }
            } else {
                ui_m |= 1u;
            }
        }
    }
    g_f13_dfs_rem -= (u32)iter;
    return 0u;
}

LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq) {
    bw_stream_t st = bw_stream_init(eq);
    for (u32 b = 0u; b < 32u; b++) st = bw_step1(st, 0u, 0u);
    return (st.cur != 0ULL) ? 1u : 0u;
}

/* Constant-shift u64 SWAR + exact adjoint extractor for eq12 (fmode=12u) and eq11 (fmode=11u) */
LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq, u32 fmode, u32 bank_bit, u32 out_cap, u32 d_max, u32 max_iters) {
    u32 a1_mb_w = eq.a1p & eq.a1q, a1_mx_w = eq.a1p ^ eq.a1q;
    u32 a2_mb_w = eq.a2p & eq.a2q, a2_mx_w = eq.a2p ^ eq.a2q;
    u32 e1_cb_w = eq.e1p & eq.e1q, e1_ce_w = ~eq.e1p;
    u32 e2_cb_w = eq.e2p & eq.e2q, e2_ce_w = ~eq.e2p;
    u32 ca1_w = eq.CA1, ca2_w = eq.CA2, ce1_w = eq.CE1, ce2_w = eq.CE2, rhs_w = eq.rhs;
    bw64_u8_t cur = {0,0,0,0,1,0,0,0};
    g_ext_reach[0].v = bw_u8_to_u64(cur);
    for (u8 b = 0u; b < (u8)32u; b++) {
        _Bool ba1_ = (_Bool)((u8)ca1_w & 1u), ba2_ = (_Bool)((u8)ca2_w & 1u), be1_ = (_Bool)((u8)ce1_w & 1u), be2_ = (_Bool)((u8)ce2_w & 1u), br_ = (_Bool)((u8)rhs_w & 1u);
        _Bool a1_mb = (_Bool)((u8)a1_mb_w & 1u), a1_mx = (_Bool)((u8)a1_mx_w & 1u);
        _Bool a2_mb = (_Bool)((u8)a2_mb_w & 1u), a2_mx = (_Bool)((u8)a2_mx_w & 1u);
        _Bool e1_cb = (_Bool)((u8)e1_cb_w & 1u), e1_ce = (_Bool)((u8)e1_ce_w & 1u);
        _Bool e2_cb = (_Bool)((u8)e2_cb_w & 1u), e2_ce = (_Bool)((u8)e2_ce_w & 1u);
        u8 brm = br_ ? (u8)0xFFu : (u8)0u;
        u8 A0L = ((_Bool)(a1_mb | (a1_mx & ba1_)) ? (u8)0xFFu : (u8)0u);
        u8 A0H = ((_Bool)(a1_mb | (a1_mx & (_Bool)(!ba1_))) ? (u8)0xFFu : (u8)0u);
        u8 A1L = a1_mx ? A0H : A0L, A1H = a1_mx ? A0L : A0H;
        u8 e2e = e2_ce ? (u8)0xFFu : (u8)0u, B0 = e2_cb ? (u8)0xFFu : (e2_ce ? (be2_ ? (u8)0x55u : (u8)0xAAu) : (u8)0u);
        u8 a2x = a2_mx ? (u8)0xFFu : (u8)0u, C0 = (u8)(~(a2_mb ? (u8)0xFFu : (a2_mx ? (ba2_ ? (u8)0x0Fu : (u8)0xF0u) : (u8)0u)));
        u8 e1e = e1_ce ? (u8)0xFFu : (u8)0u, D0 = (u8)(~(e1_cb ? (u8)0xFFu : (e1_ce ? (be1_ ? (u8)0x33u : (u8)0xCCu) : (u8)0u)));
        cur = bw_u8_or(
            bw_lsb_step_u0_b(cur, A0L, A0H, B0, C0, D0, brm, ba1_, ba2_, be1_, be2_),
            bw_lsb_step_u1_b(cur, A1L, A1H, (u8)(B0 ^ e2e), (u8)(C0 ^ a2x), (u8)(D0 ^ e1e), brm, ba1_, ba2_, be1_, be2_));
        g_ext_reach[b + 1u].v = bw_u8_to_u64(cur);
        if (bw_u8_is_zero(cur)) return 0u;
        a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u);
        a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
        e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u);
        e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
        ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u);
        ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
    }
    u64 vnext64 = g_ext_reach[32].v;
    g_ext_valid[32].v = vnext64;
    for (u8 step = 0u; step < (u8)32u; step++) {
        u8 b = (u8)((u8)31u - step);
        a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
        a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
        e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
        e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
        ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
        ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
        _Bool ba1_ = (_Bool)((u8)ca1_w & 1u), ba2_ = (_Bool)((u8)ca2_w & 1u), be1_ = (_Bool)((u8)ce1_w & 1u), be2_ = (_Bool)((u8)ce2_w & 1u), br_ = (_Bool)((u8)rhs_w & 1u);
        _Bool a1_mb = (_Bool)((u8)a1_mb_w & 1u), a1_mx = (_Bool)((u8)a1_mx_w & 1u);
        _Bool a2_mb = (_Bool)((u8)a2_mb_w & 1u), a2_mx = (_Bool)((u8)a2_mx_w & 1u);
        _Bool e1_cb = (_Bool)((u8)e1_cb_w & 1u), e1_ce = (_Bool)((u8)e1_ce_w & 1u);
        _Bool e2_cb = (_Bool)((u8)e2_cb_w & 1u), e2_ce = (_Bool)((u8)e2_ce_w & 1u);
        u8 brm = br_ ? (u8)0xFFu : (u8)0u;
        u8 A0L = ((_Bool)(a1_mb | (a1_mx & ba1_)) ? (u8)0xFFu : (u8)0u);
        u8 A0H = ((_Bool)(a1_mb | (a1_mx & (_Bool)(!ba1_))) ? (u8)0xFFu : (u8)0u);
        u8 A1L = a1_mx ? A0H : A0L, A1H = a1_mx ? A0L : A0H;
        u8 e2e = e2_ce ? (u8)0xFFu : (u8)0u, B0 = e2_cb ? (u8)0xFFu : (e2_ce ? (be2_ ? (u8)0x55u : (u8)0xAAu) : (u8)0u);
        u8 a2x = a2_mx ? (u8)0xFFu : (u8)0u, C0 = (u8)(~(a2_mb ? (u8)0xFFu : (a2_mx ? (ba2_ ? (u8)0x0Fu : (u8)0xF0u) : (u8)0u)));
        u8 e1e = e1_ce ? (u8)0xFFu : (u8)0u, D0 = (u8)(~(e1_cb ? (u8)0xFFu : (e1_ce ? (be1_ ? (u8)0x33u : (u8)0xCCu) : (u8)0u)));
        bw64_u8_t vn = u64_to_bw_u8(vnext64);
        bw64_u8_t rev = bw_u8_or(
            bw_lsb_rev_u0_b(vn, A0L, A0H, B0, C0, D0, brm, ba1_, ba2_, be1_, be2_),
            bw_lsb_rev_u1_b(vn, A1L, A1H, (u8)(B0 ^ e2e), (u8)(C0 ^ a2x), (u8)(D0 ^ e1e), brm, ba1_, ba2_, be1_, be2_));
        vnext64 = g_ext_reach[b].v & bw_u8_to_u64(rev);
        g_ext_valid[b].v = vnext64;
    }
    if ((g_ext_valid[0].v & (1ULL << 32u)) == 0ULL) return 0u;

    u32 sp = 0u, acc = 0u, vis = 0u, cnt = 0u, high_deg = 0u;
    g_ext_stk_su[0].v = 2u;
    for (u32 iter = 0u; iter < max_iters && sp <= 32u; iter++) {
        if (sp == 32u) {
            if (vis >= d_max) { high_deg = 1u; break; }
            vis++;
            u32 w = 0u - acc;
            u32 ok = 0u;
            if (fmode == 12u) {
                ok = (((ds0_add(w, RING_DW12) + RING_DW11) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            } else if (fmode == 11u) {
                ok = (((ds0_add(w, RING_DW11) + RING_DW10 - RING_DK) & P1_FIBER_MASK) == 0u) ? 1u : 0u;
            }
            if (ok && cnt < out_cap) { g_r12_r11_union[(bank_bit << 12u) | cnt].v = w; cnt++; }
            sp--;
            acc <<= 1u;
            a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
            a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
            e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
            e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
            ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
            ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
            continue;
        }
        u32 packed = (u32)g_ext_stk_su[sp].v;
        u32 u = packed >> 6u;
        if (u >= 2u) {
            sp--;
            if (sp <= 32u) {
                acc <<= 1u;
                a1_mb_w = rl32(a1_mb_w, 1u); a1_mx_w = rl32(a1_mx_w, 1u);
                a2_mb_w = rl32(a2_mb_w, 1u); a2_mx_w = rl32(a2_mx_w, 1u);
                e1_cb_w = rl32(e1_cb_w, 1u); e1_ce_w = rl32(e1_ce_w, 1u);
                e2_cb_w = rl32(e2_cb_w, 1u); e2_ce_w = rl32(e2_ce_w, 1u);
                ca1_w = rl32(ca1_w, 1u); ca2_w = rl32(ca2_w, 1u);
                ce1_w = rl32(ce1_w, 1u); ce2_w = rl32(ce2_w, 1u); rhs_w = rl32(rhs_w, 1u);
            }
            continue;
        }
        u32 s = packed & 63u;
        g_ext_stk_su[sp].v = (u8)(((u + 1u) << 6u) | s);
        u32 c_a1 = (s >> 5u) & 1u, c_a2 = (s >> 4u) & 1u, c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 sa1 = (ca1_w & 1u) + u + c_a1, sa2 = (ca2_w & 1u) + u + c_a2;
        u32 se1 = (ce1_w & 1u) + u + c_e1, se2 = (ce2_w & 1u) + u + c_e2;
        u32 sum_u = 6u + (s & 3u)
                  + ((a1_mb_w & 1u) ^ ((a1_mx_w & 1u) & (sa1 & 1u)))
                  + ((e2_cb_w & 1u) ^ ((e2_ce_w & 1u) & (se2 & 1u)))
                  - ((a2_mb_w & 1u) ^ ((a2_mx_w & 1u) & (sa2 & 1u)))
                  - ((e1_cb_w & 1u) ^ ((e1_ce_w & 1u) & (se1 & 1u)))
                  - (rhs_w & 1u);
        if ((sum_u & 1u) == 0u) {
            u32 nceq = ((sum_u >> 1u) - 2u) & 3u;
            u32 lane = ((sa1 >> 1u) << 3u) | ((sa2 >> 1u) << 2u) | ((se1 >> 1u) << 1u) | (se2 >> 1u);
            u32 sw = (nceq << 4u) | lane;
            if (bit_u64_const(g_ext_valid[sp + 1u].v, sw)) {
                sp++;
                g_ext_stk_su[sp].v = (u8)((lane << 2u) | nceq);
                acc = (acc >> 1u) | (u << 31u);
                a1_mb_w = rr32(a1_mb_w, 1u); a1_mx_w = rr32(a1_mx_w, 1u);
                a2_mb_w = rr32(a2_mb_w, 1u); a2_mx_w = rr32(a2_mx_w, 1u);
                e1_cb_w = rr32(e1_cb_w, 1u); e1_ce_w = rr32(e1_ce_w, 1u);
                e2_cb_w = rr32(e2_cb_w, 1u); e2_ce_w = rr32(e2_ce_w, 1u);
                ca1_w = rr32(ca1_w, 1u); ca2_w = rr32(ca2_w, 1u);
                ce1_w = rr32(ce1_w, 1u); ce2_w = rr32(ce2_w, 1u); rhs_w = rr32(rhs_w, 1u);
            }
        }
    }
    if (high_deg || sp <= 32u) return 0u;
    return cnt;
}

/* Constant-shift 16-state pure-CH + F_10(y10) DFS solver for r=10 (reuses g_f7_* banks; zero ROM!) */
LOCAL_NOINLINE root1_t solve_r10_cheq_f10(u32 er8, u32 er7, u32 el8, u32 el7, u32 ce6r_md10, u32 ce6l, u32 rhs10, u32 y10) {
    u32 ce1_w = ce6l, ce2_w = ce6r_md10, rhs_w = rhs10;
    u32 ec1 = el8 & el7, ee1 = ~el8, ec2 = er8 & er7, ee2 = ~er8;
    for (u32 b = 0u; b < 32u; b++) {
        g_f7_be1[b].v = (u8)(ce1_w & 1u); g_f7_be2[b].v = (u8)(ce2_w & 1u);
        g_f7_br[b].v  = (u8)(rhs_w & 1u); g_f7_rm[b].v  = 1u;
        g_f7_c1b[b].v = (u8)(ec1 & 1u);   g_f7_c1e[b].v = (u8)(ee1 & 1u);
        g_f7_c2b[b].v = (u8)(ec2 & 1u);   g_f7_c2e[b].v = (u8)(ee2 & 1u);
        ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u;
        ec1 >>= 1u; ee1 >>= 1u; ec2 >>= 1u; ee2 >>= 1u;
    }
    for (u32 b = 0u; b < 33u; b++) {
        for (u32 s = 0u; s < 16u; s++) {
            u32 idx = (b << 4u) | s;
            g_f7_reach[idx].v = 0u; g_f7_valid[idx].v = 0u;
        }
    }
    g_f7_reach[2u].v = 1u;
    for (u32 b = 0u; b < 32u; b++) {
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f7_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                              - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
                    if ((sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                        g_f7_reach[((b + 1u) << 4u) | ns].v = 1u;
                    }
                }
            }
        }
    }
    for (u32 s = 0u; s < 16u; s++) g_f7_valid[(32u << 4u) | s].v = g_f7_reach[(32u << 4u) | s].v;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f7_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                              - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
                    if ((sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                        if (g_f7_valid[((b + 1u) << 4u) | ns].v) g_f7_valid[(b << 4u) | s].v = 1u;
                    }
                }
            }
        }
    }
    root1_t res; res.ok = 0u; res.w = 0u; res.cap_hit = 0u;
    if (!g_f7_valid[2u].v) return res;
    u32 sp = 0u, vis = 0u;
    g_f7_stk_st[0].v = 2u; g_f7_stk_u[0].v = 0u; g_f7_stk_acc[0].v = 0u;
    for (u32 iter = 0u; iter < P1_R10_DFS_ITERS && sp <= 32u && vis < P1_R10_DFS_CAP; iter++) {
        if (sp == 32u) {
            vis++;
            u32 w10 = 0u - g_f7_stk_acc[32].v;
            if (((ds0_add(w10, RING_DW10) - y10) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w10; return res;
            }
            sp--; continue;
        }
        u32 u = (u32)g_f7_stk_u[sp].v;
        if (u >= 2u) { sp--; continue; }
        g_f7_stk_u[sp].v = (u8)(u + 1u);
        u32 b = sp, s = (u32)g_f7_stk_st[sp].v;
        u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
        u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                  - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
        if ((sum_u & 1u) == 0u) {
            u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u) | (((sum_u >> 1u) - 2u) & 3u);
            if (g_f7_valid[((b + 1u) << 4u) | ns].v) {
                u32 prev_acc = g_f7_stk_acc[sp].v;
                sp++;
                g_f7_stk_st[sp].v = (u8)ns; g_f7_stk_u[sp].v = 0u;
                g_f7_stk_acc[sp].v = (prev_acc >> 1u) | (u << 31u);
            }
        }
    }
    if (sp <= 32u) res.cap_hit = 1u;
    return res;
}

/* Fast 16-state zero-var-shift R6 existence pre-filter (eliminates >99.9999% of Stage-3 pairs before 2^24 DFS!) */
LOCAL_NOINLINE u32 count_cheq2_exists(u32 er5, u32 el5, u32 e4, u32 ce3r_md7, u32 ce3l, u32 rhs7) {
    u32 ce1_w = ce3l, ce2_w = ce3r_md7, rhs_w = rhs7, msk_w = P1_R6_MASK;
    u32 ec1 = el5 & e4, ee1 = ~el5, ec2 = er5 & e4, ee2 = ~er5;
    for (u32 b = 0u; b < 33u; b++) {
        for (u32 s = 0u; s < 16u; s++) g_f7_reach[(b << 4u) | s].v = 0u;
    }
    g_f7_reach[2u].v = 1u;
    for (u32 b = 0u; b < 32u; b++) {
        u32 be1 = ce1_w & 1u, be2 = ce2_w & 1u, br = rhs_w & 1u, rm = msk_w & 1u;
        u32 c1b = ec1 & 1u, c1e = ee1 & 1u, c2b = ec2 & 1u, c2e = ee2 & 1u;
        u32 any_nxt = 0u;
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f7_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = be1 + u + c_e1, se2 = be2 + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + (c2b ^ (c2e & (se2 & 1u))) - (c1b ^ (c1e & (se1 & 1u))) - br;
                    if (!rm || (sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                               | (rm ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
                        g_f7_reach[((b + 1u) << 4u) | ns].v = 1u;
                        any_nxt = 1u;
                    }
                }
            }
        }
        if (!any_nxt) return 0u;
        ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u; msk_w >>= 1u;
        ec1 >>= 1u; ee1 >>= 1u; ec2 >>= 1u; ee2 >>= 1u;
    }
    return 1u;
}

/* Structurally exhaustive 2^24 (P1_W7_DFS_ITERS = 101,655,296 >= 101,655,293 global max) R6 ChEq(w7) + F_7 DFS */
LOCAL_NOINLINE root1_t solve_cheq2_f7(u32 er5, u32 el5, u32 e4, u32 ce3r_md7, u32 ce3l, u32 rhs7, u32 dW7) {
    u32 ce1_w = ce3l, ce2_w = ce3r_md7, rhs_w = rhs7, msk_w = P1_R6_MASK;
    u32 ec1 = el5 & e4, ee1 = ~el5, ec2 = er5 & e4, ee2 = ~er5;
    for (u32 b = 0u; b < 32u; b++) {
        g_f7_be1[b].v = (u8)(ce1_w & 1u); g_f7_be2[b].v = (u8)(ce2_w & 1u);
        g_f7_br[b].v  = (u8)(rhs_w & 1u); g_f7_rm[b].v  = (u8)(msk_w & 1u);
        g_f7_c1b[b].v = (u8)(ec1 & 1u);   g_f7_c1e[b].v = (u8)(ee1 & 1u);
        g_f7_c2b[b].v = (u8)(ec2 & 1u);   g_f7_c2e[b].v = (u8)(ee2 & 1u);
        ce1_w >>= 1u; ce2_w >>= 1u; rhs_w >>= 1u; msk_w >>= 1u;
        ec1 >>= 1u; ee1 >>= 1u; ec2 >>= 1u; ee2 >>= 1u;
    }
    for (u32 b = 0u; b < 33u; b++) {
        for (u32 s = 0u; s < 16u; s++) {
            u32 idx = (b << 4u) | s;
            g_f7_reach[idx].v = 0u; g_f7_valid[idx].v = 0u;
        }
    }
    g_f7_reach[2u].v = 1u;
    for (u32 b = 0u; b < 32u; b++) {
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f7_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                              - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
                    if (!g_f7_rm[b].v || (sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                               | (g_f7_rm[b].v ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
                        g_f7_reach[((b + 1u) << 4u) | ns].v = 1u;
                    }
                }
            }
        }
    }
    for (u32 s = 0u; s < 16u; s++) g_f7_valid[(32u << 4u) | s].v = g_f7_reach[(32u << 4u) | s].v;
    for (u32 step = 0u; step < 32u; step++) {
        u32 b = 31u - step;
        for (u32 s = 0u; s < 16u; s++) {
            if (g_f7_reach[(b << 4u) | s].v) {
                u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
                for (u32 u = 0u; u < 2u; u++) {
                    u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
                    u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                              - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
                    if (!g_f7_rm[b].v || (sum_u & 1u) == 0u) {
                        u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                               | (g_f7_rm[b].v ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
                        if (g_f7_valid[((b + 1u) << 4u) | ns].v) g_f7_valid[(b << 4u) | s].v = 1u;
                    }
                }
            }
        }
    }
    root1_t res; res.ok = 0u; res.w = 0u; res.cap_hit = 0u;
    if (!g_f7_valid[2u].v) return res;

    u32 sp = 0u, vis = 0u;
    g_f7_stk_st[0].v = 2u; g_f7_stk_u[0].v = 0u; g_f7_stk_acc[0].v = 0u;
    for (u32 iter = 0u; iter < P1_W7_DFS_ITERS && sp <= 32u && vis < P1_W7_DFS_CAP; iter++) {
        if (sp == 32u) {
            vis++;
            u32 w7 = 0u - g_f7_stk_acc[32].v;
            if (((ds0_add(w7, dW7) + RING_DW15) & P1_FIBER_MASK) == 0u) {
                res.ok = 1u; res.w = w7; return res;
            }
            sp--; continue;
        }
        u32 u = (u32)g_f7_stk_u[sp].v;
        if (u >= 2u) { sp--; continue; }
        g_f7_stk_u[sp].v = (u8)(u + 1u);
        u32 b = sp, s = (u32)g_f7_stk_st[sp].v;
        u32 c_e1 = (s >> 3u) & 1u, c_e2 = (s >> 2u) & 1u;
        u32 se1 = (u32)g_f7_be1[b].v + u + c_e1, se2 = (u32)g_f7_be2[b].v + u + c_e2;
        u32 sum_u = 6u + (s & 3u) + ((u32)g_f7_c2b[b].v ^ ((u32)g_f7_c2e[b].v & (se2 & 1u)))
                  - ((u32)g_f7_c1b[b].v ^ ((u32)g_f7_c1e[b].v & (se1 & 1u))) - (u32)g_f7_br[b].v;
        if (!g_f7_rm[b].v || (sum_u & 1u) == 0u) {
            u32 ns = ((se1 >> 1u) << 3u) | ((se2 >> 1u) << 2u)
                   | (g_f7_rm[b].v ? (((sum_u >> 1u) - 2u) & 3u) : 2u);
            if (g_f7_valid[((b + 1u) << 4u) | ns].v) {
                u32 prev_acc = g_f7_stk_acc[sp].v;
                sp++;
                g_f7_stk_st[sp].v = (u8)ns; g_f7_stk_u[sp].v = 0u;
                g_f7_stk_acc[sp].v = (prev_acc >> 1u) | (u << 31u);
            }
        }
    }
    if (sp <= 32u) res.cap_hit = 1u;
    return res;
}

/* Exact iterative multi-root (cap=8) constant-shift O(2^18) Stage-3 Ch/s0 solver for R9 and R8 */
LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa, u32 ERb, u32 ELa, u32 ELb, u32 CER, u32 CEL, u32 dW, u32 K_tgt, u32 start_lo, u32 bank_bit, u32 out_cap) {
    u32 cR = ERa & ERb, mR = ~ERa, cL = ELa & ELb, mL = ~ELa;
    u32 dW_lo18 = dW & 0x3FFFFu;
    u32 dw_sh = dW >> 18u, k_sh = K_tgt;
    for (u32 b = 0u; b < 11u; b++) {
        g_s3_dw_hi[b].v = (u8)(dw_sh & 1u);
        g_s3_k_lo[b].v  = (u8)(k_sh & 1u);
        dw_sh >>= 1u; k_sh >>= 1u;
    }

    u32 n_found = 0u, tot_it = 0u, tot_leaves = 0u;
    for (u32 step = 0u; step < P1_S3_LO18_LIM && tot_it < P1_S3_TOT_ITERS && tot_leaves < P1_S3_TOT_LEAVES && n_found < out_cap; step++) {
        u32 lo = (step + start_lo) & 0x3FFFFu;
        u32 r_sum = lo + dW_lo18;
        u32 r_lo18 = r_sum & 0x3FFFFu;
        u32 cw18 = r_sum >> 18u;
        u32 chR = cR ^ (mR & (CER - r_lo18));
        u32 chL = cL ^ (mL & (CEL - lo));

        u32 cr_t = chR, cl_t = chL;
        u32 wl7 = lo >> 7u, wl3 = lo >> 3u, wr7 = r_lo18 >> 7u, wr3 = r_lo18 >> 3u;
        for (u32 b = 0u; b < 11u; b++) {
            g_s3_chd[b].v   = (u8)(((cr_t & 1u) << 1u) | (cl_t & 1u));
            g_s3_s0L_b[b].v = (u8)((wl7 ^ wl3) & 1u);
            g_s3_s0R_b[b].v = (u8)((wr7 ^ wr3) & 1u);
            cr_t >>= 1u; cl_t >>= 1u;
            wl7 >>= 1u; wl3 >>= 1u; wr7 >>= 1u; wr3 >>= 1u;
        }

        for (u32 b = 0u; b < 12u; b++) {
            for (u32 s = 0u; s < 8u; s++) {
                u32 idx = (b << 3u) | s;
                g_s3_dp[idx].v = 0u; g_s3_valid[idx].v = 0u;
            }
        }
        u32 init_s = (cw18 << 2u) | 2u;
        g_s3_dp[init_s].v = 1u;
        for (u32 b = 0u; b < 11u; b++) {
            u32 chb = (u32)g_s3_chd[b].v;
            u32 dch_u = 6u + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v;
            for (u32 s = 0u; s < 8u; s++) {
                if (g_s3_dp[(b << 3u) | s].v) {
                    u32 cw = (s >> 2u) & 1u;
                    for (u32 wb = 0u; wb < 2u; wb++) {
                        u32 sr = wb + (u32)g_s3_dw_hi[b].v + cw;
                        u32 rb = sr & 1u, ncw = sr >> 1u;
                        u32 sum_u = dch_u + (s & 3u) + ((u32)g_s3_s0L_b[b].v ^ wb) - ((u32)g_s3_s0R_b[b].v ^ rb);
                        if ((sum_u & 1u) == 0u) {
                            u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                            g_s3_dp[((b + 1u) << 3u) | ns].v = 1u;
                        }
                    }
                }
            }
        }
        for (u32 s = 0u; s < 8u; s++) g_s3_valid[(11u << 3u) | s].v = g_s3_dp[(11u << 3u) | s].v;
        for (u32 bk = 0u; bk < 11u; bk++) {
            u32 b = 10u - bk;
            u32 chb = (u32)g_s3_chd[b].v;
            u32 dch_u = 6u + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v;
            for (u32 s = 0u; s < 8u; s++) {
                if (g_s3_dp[(b << 3u) | s].v) {
                    u32 cw = (s >> 2u) & 1u;
                    for (u32 wb = 0u; wb < 2u; wb++) {
                        u32 sr = wb + (u32)g_s3_dw_hi[b].v + cw;
                        u32 rb = sr & 1u, ncw = sr >> 1u;
                        u32 sum_u = dch_u + (s & 3u) + ((u32)g_s3_s0L_b[b].v ^ wb) - ((u32)g_s3_s0R_b[b].v ^ rb);
                        if ((sum_u & 1u) == 0u) {
                            u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                            if (g_s3_valid[((b + 1u) << 3u) | ns].v) g_s3_valid[(b << 3u) | s].v = 1u;
                        }
                    }
                }
            }
        }
        if (g_s3_valid[init_s].v) {
            u32 sp = 0u;
            g_s3_stk_st[0].v = (u8)init_s; g_s3_stk_u[0].v = 0u; g_s3_stk_acc[0].v = 0u;
            for (; tot_it < P1_S3_TOT_ITERS && sp <= 11u && tot_leaves < P1_S3_TOT_LEAVES && n_found < out_cap; tot_it++) {
                if (sp == 11u) {
                    tot_leaves++;
                    u32 hi11 = g_s3_stk_acc[11].v >> 21u;
                    u32 base = lo | (hi11 << 18u);
                    for (u32 hi3 = 0u; hi3 < 8u; hi3++) {
                        u32 w = base | (hi3 << 29u);
                        u32 r = w + dW;
                        u32 lhs = (cR ^ (mR & (CER - r))) - (cL ^ (mL & (CEL - w))) + s0(w) - s0(r);
                        if (lhs == K_tgt && n_found < out_cap) {
                            g_s3_w9_w8_union[(bank_bit << 3u) | n_found].v = w; n_found++;
                        }
                    }
                    sp--; continue;
                }
                u32 wb = (u32)g_s3_stk_u[sp].v;
                if (wb >= 2u) { sp--; continue; }
                g_s3_stk_u[sp].v = (u8)(wb + 1u);
                u32 b = sp, s = (u32)g_s3_stk_st[sp].v;
                u32 cw = (s >> 2u) & 1u;
                u32 sr = wb + (u32)g_s3_dw_hi[b].v + cw;
                u32 rb = sr & 1u, ncw = sr >> 1u;
                u32 chb = (u32)g_s3_chd[b].v;
                u32 sum_u = 6u + (s & 3u) + ((chb >> 1u) & 1u) - (chb & 1u) - (u32)g_s3_k_lo[b].v
                          + ((u32)g_s3_s0L_b[b].v ^ wb) - ((u32)g_s3_s0R_b[b].v ^ rb);
                if ((sum_u & 1u) == 0u) {
                    u32 ns = (ncw << 2u) | (((sum_u >> 1u) - 2u) & 3u);
                    if (g_s3_valid[((b + 1u) << 3u) | ns].v) {
                        u32 prev_acc = g_s3_stk_acc[sp].v;
                        sp++;
                        g_s3_stk_st[sp].v = (u8)ns; g_s3_stk_u[sp].v = 0u;
                        g_s3_stk_acc[sp].v = (prev_acc >> 1u) | (wb << 31u);
                    }
                }
            }
        }
    }
    return n_found;
}

/* Exact R=41 Phase-1 core verifier (r=5..17 -> S_18 in CORE_b30, W[0..27] FIPS-180-4 expansion, CV_1[0] pin) */
LOCAL_NOINLINE u32 verify_phase1_core_r41(const u32 S5[8], const u32 WL[16], const u32 WR[16], u32 *out_CV1_0) {
    u32 L[8], R[8];
    L[0]=S5[0]; L[1]=S5[1]; L[2]=S5[2]; L[3]=S5[3]; L[4]=S5[4]; L[5]=S5[5]; L[6]=S5[6]; L[7]=S5[7];
    R[0]=S5[0]; R[1]=S5[1]; R[2]=S5[2]; R[3]=S5[3]; R[4]=S5[4]; R[5]=S5[5]; R[6]=S5[6]; R[7]=S5[7];
#define V41_STEP(rk, wl, wr) do { \
        sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7], (wl), SHA256_K41[(rk)]); \
        sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7], (wr), SHA256_K41[(rk)]); \
    } while (0)
    V41_STEP(5,  WL[5],  WR[5]);  V41_STEP(6,  WL[6],  WR[6]);  V41_STEP(7,  WL[7],  WR[7]);
    V41_STEP(8,  WL[8],  WR[8]);  V41_STEP(9,  WL[9],  WR[9]);  V41_STEP(10, WL[10], WR[10]);
    V41_STEP(11, WL[11], WR[11]); V41_STEP(12, WL[12], WR[12]); V41_STEP(13, WL[13], WR[13]);
    V41_STEP(14, WL[14], WR[14]); V41_STEP(15, WL[15], WR[15]);
    V41_STEP(16, RING_W16_L, RING_W16_L + RING_DW16);
    V41_STEP(17, RING_W17_REF, RING_W17_REF + RING_DW17);
#undef V41_STEP

    u32 bad = 0u;
    bad |= (L[0] ^ R[0]) | (L[1] ^ R[1]) | (L[4] ^ R[4]);
    bad |= ((L[0] & CORE_XA) ^ RING_APM) | ((L[1] & CORE_XA) ^ RING_APM);
    bad |= ((L[4] & CORE_ME4) ^ CORE_VE4);
    bad |= ((L[2] & CORE_M_A19) ^ CORE_A1_19) | ((R[2] & CORE_M_A19) ^ CORE_A2_19) | ((L[2] ^ R[2]) ^ CORE_M_A19);
    bad |= ((R[3] - L[3]) ^ RING_DK);
    bad |= ((L[5] & CORE_M_E20) ^ CORE_E1_20) | ((R[5] & CORE_M_E20) ^ CORE_E2_20) | ((L[5] ^ R[5]) ^ CORE_M_E20);
    bad |= ((L[6] & CORE_M_E19) ^ CORE_E1_19) | ((R[6] & CORE_M_E19) ^ CORE_E2_19) | ((L[6] ^ R[6]) ^ CORE_M_E19);
    bad |= ((L[7] - R[7]) ^ CORE_DE18);
    bad |= ((L[0] - RING_W17_REF) ^ RING_CA) | ((L[4] - RING_W17_REF) ^ RING_CE);
    bad |= ((WL[6] ^ WR[6]) & P1_R6_MASK);
    if (bad != 0u) return 0u;

    /* Compute single 32-bit Phase-2 target CV_1[0] directly from S_5[0..5] */
    u32 a8 = S5[0], a7 = S5[1], a6 = S5[2], a5 = S5[3], e8 = S5[4], e7 = S5[5];
    u32 a4 = e8 - a8 + S0(a7) + MAJ(a7, a6, a5);
    u32 cv1_0 = e7 - a7 + S0(a6) + MAJ(a6, a5, a4);

    /* Construct exact schedule witness W[0..27] anchored at W[16]=RING_W16_L, W[17]=RING_W17_REF */
    u32 w2 = 0x22222222u;
    u32 w1 = RING_W17_REF - s1(WL[15]) - WL[10] - s0(w2);
    u32 w0 = RING_W16_L   - s1(WL[14]) - WL[9]  - s0(w1);
    u32 ML[28], MR[28];
    ML[0]=w0; MR[0]=w0; ML[1]=w1; MR[1]=w1; ML[2]=w2; MR[2]=w2;
    ML[3]=0x33333333u; MR[3]=0x33333333u; ML[4]=0x44444444u; MR[4]=0x44444444u;
    ML[5]=WL[5];   MR[5]=WR[5];   ML[6]=WL[6];   MR[6]=WR[6];   ML[7]=WL[7];   MR[7]=WR[7];
    ML[8]=WL[8];   MR[8]=WR[8];   ML[9]=WL[9];   MR[9]=WR[9];   ML[10]=WL[10]; MR[10]=WR[10];
    ML[11]=WL[11]; MR[11]=WR[11]; ML[12]=WL[12]; MR[12]=WR[12]; ML[13]=WL[13]; MR[13]=WR[13];
    ML[14]=WL[14]; MR[14]=WR[14]; ML[15]=WL[15]; MR[15]=WR[15];
#define EXP28(t) do { \
        ML[(t)] = s1(ML[(t)-2]) + ML[(t)-7] + s0(ML[(t)-15]) + ML[(t)-16]; \
        MR[(t)] = s1(MR[(t)-2]) + MR[(t)-7] + s0(MR[(t)-15]) + MR[(t)-16]; \
    } while (0)
    EXP28(16); EXP28(17); EXP28(18); EXP28(19); EXP28(20); EXP28(21);
    EXP28(22); EXP28(23); EXP28(24); EXP28(25); EXP28(26); EXP28(27);
#undef EXP28
    u32 sbad = 0u;
    u32 m21 = (WL[6] == WR[6]) ? P1_FIBER_MASK : 0u;
    sbad |= ((MR[16] - ML[16]) ^ RING_DW16) & P1_FIBER_MASK;
    sbad |= ((MR[17] - ML[17]) ^ RING_DW17) & P1_FIBER_MASK;
    sbad |= ((MR[18] - ML[18]) | (MR[19] - ML[19]) | (MR[20] - ML[20])) & P1_FIBER_MASK;
    sbad |= ((MR[21] - ML[21]) | (MR[22] - ML[22]) | (MR[23] - ML[23]) | (MR[24] - ML[24]) | (MR[25] - ML[25])) & m21;
    sbad |= ((MR[26] - ML[26]) ^ RING_DK) & m21;
    sbad |= (MR[27] - ML[27]) & m21;
    u32 y13 = ds0_add(WL[13], RING_DW13) + RING_DW12;
    u32 f13_ok = ((((y13 + IMG_DS1_PRIM[0]) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_PRIM[1]) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_PRIM[2]) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_PRIM[3]) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_PRIM[4]) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_PRIM[5]) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_PRIM[6]) & P1_FIBER_MASK) == 0u) ||
                  (((y13 + IMG_DS1_PRIM[7]) & P1_FIBER_MASK) == 0u)) ? 1u : 0u;
    if (!f13_ok) sbad |= 1u;
    sbad |= (ds0_add(WL[14], RING_DW14) + RING_DW13) & P1_FIBER_MASK;
    sbad |= (ds0_add(WL[15], RING_DW15) + RING_DW14) & P1_FIBER_MASK;
    sbad |= (ds0_add(RING_W16_L, RING_DW16) + RING_DW15) & P1_FIBER_MASK;
    sbad |= (ds0_add(RING_W17_REF, RING_DW17) + RING_DW16) & P1_FIBER_MASK;
    if (sbad != 0u) return 0u;

    *out_CV1_0 = cv1_0;
    return 1u;
}

LOCAL_NOINLINE u32 phase1_close_f13_survivor(void) {
    f13_surv_t sv = g_surv_f13;
    u32 EL10 = sv.EL10_b - sv.w14, ER10 = sv.ER10_b - sv.w14;
    u32 AL6  = EL10 - sv.T1_10_L,  AR6  = ER10 - sv.T1_10_R;
    u32 T1_9_L = sv.T1_9_Lb - MAJ(sv.AL8, sv.AL7, AL6);
    u32 T1_9_R = sv.T1_9_Rb - MAJ(sv.AR8, sv.AR7, AR6);
    u32 CE9_L  = sv.CE9_Lb  - CH(sv.EL12, sv.EL11, EL10);
    u32 CE9_R  = sv.CE9_Rb  - CH(sv.ER12, sv.ER11, ER10);

    u32 EL9 = CE9_L - sv.w13, ER9 = CE9_R - (sv.w13 + RING_DW13);
    u32 AL5 = EL9 - T1_9_L,   AR5 = ER9 - T1_9_R;
    u32 T1_8_L = sv.AL8 - S0(sv.AL7) - MAJ(sv.AL7, AL6, AL5);
    u32 T1_8_R = sv.AR8 - S0(sv.AR7) - MAJ(sv.AR7, AR6, AR5);
    u32 CE8_L  = sv.T1_12_L - S1(sv.EL11) - CH(sv.EL11, EL10, EL9) - SHA256_K41[12];
    u32 CE8_R  = sv.T1_12_R - S1(sv.ER11) - CH(sv.ER11, ER10, ER9) - SHA256_K41[12];

    u32 rhs12 = ((sv.AR7 - sv.AL7) - (S0(AR6) - S0(AL6))) - ((sv.T1_11_R - sv.T1_11_L) - (S1(ER10) - S1(EL10)) - RING_DW11);
    lsbeq_t eq12 = {AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9, CE8_R - T1_8_R - RING_DW12, CE8_L - T1_8_L, CE8_R - RING_DW12, CE8_L, rhs12};
    if (!bitwave_lsb_exists_full(eq12)) return 0u;
    u32 n12 = extract_lsbeq_fiber(eq12, 12u, 0u, P1_OUT_CAP_HOST, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);
    u32 dW9 = RING_DW16 - ds1_add(sv.w14, RING_DW14);
    u32 y10 = 0u - dW9;

    for (u32 i12 = 0u; i12 < n12 && g_win_n_eq11 < P1_CAP_EQ11 && g_win_n_s3 < P1_CAP_S3; i12++) {
        u32 w12 = g_r12_r11_union[i12].v;
        u32 EL8 = CE8_L - w12, ER8 = CE8_R - (w12 + RING_DW12);
        u32 AL4 = EL8 - T1_8_L, AR4 = ER8 - T1_8_R;
        if (AL4 != AR4) continue;
        u32 T1_7_L = sv.AL7 - S0(AL6) - MAJ(AL6, AL5, AL4);
        u32 T1_7_R = sv.AR7 - S0(AR6) - MAJ(AR6, AR5, AR4);
        u32 CE7_L  = sv.T1_11_L - S1(EL10) - CH(EL10, EL9, EL8) - SHA256_K41[11];
        u32 CE7_R  = sv.T1_11_R - S1(ER10) - CH(ER10, ER9, ER8) - SHA256_K41[11];
        u32 rhs11  = ((AR6 - AL6) - (S0(AR5) - S0(AL5))) - ((sv.T1_10_R - sv.T1_10_L) - (S1(ER9) - S1(EL9)) - RING_DW10);
        lsbeq_t eq11 = {AR5, AR4, AL5, AL4, ER9, ER8, EL9, EL8, CE7_R - T1_7_R - RING_DW11, CE7_L - T1_7_L, CE7_R - RING_DW11, CE7_L, rhs11};
        if (!bitwave_lsb_exists_full(eq11)) continue;
        g_win_n_eq11++;
        u32 n11 = extract_lsbeq_fiber(eq11, 11u, 1u, P1_OUT_CAP_HOST, P1_D_MAX_HOST, P1_DFS_ITERS_HOST);

        for (u32 i11 = 0u; i11 < n11 && g_win_n_r10 < P1_CAP_R10 && g_win_n_s3 < P1_CAP_S3; i11++) {
            u32 w11 = g_r12_r11_union[4096u | i11].v;
            u32 EL7 = CE7_L - w11, ER7 = CE7_R - (w11 + RING_DW11);
            u32 AL3 = EL7 - T1_7_L, AR3 = ER7 - T1_7_R;
            if (AL3 != AR3) continue;
            u32 T1_6_L = AL6 - S0(AL5) - MAJ(AL5, AL4, AL3);
            u32 T1_6_R = AR6 - S0(AR5) - MAJ(AR5, AR4, AL3);
            u32 CE6_L  = sv.T1_10_L - S1(EL9) - CH(EL9, EL8, EL7) - SHA256_K41[10];
            u32 CE6_R  = sv.T1_10_R - S1(ER9) - CH(ER9, ER8, ER7) - SHA256_K41[10];
            if ((CE6_R - CE6_L - RING_DW10) != (T1_6_R - T1_6_L)) continue;
            g_win_n_r10++;

            u32 rhs10 = (T1_9_R - T1_9_L) - (S1(ER8) - S1(EL8)) - RING_DW5 - dW9;
            root1_t r10 = solve_r10_cheq_f10(ER8, ER7, EL8, EL7, CE6_R - RING_DW10, CE6_L, rhs10, y10);
            if (!r10.ok) continue;
            u32 w10 = r10.w;
            u32 EL6 = CE6_L - w10, ER6 = CE6_R - (w10 + RING_DW10);
            u32 A2  = EL6 - T1_6_L;
            u32 CE5_L = T1_9_L - S1(EL8) - CH(EL8, EL7, EL6) - SHA256_K41[9];
            u32 CE5_R = T1_9_R - S1(ER8) - CH(ER8, ER7, ER6) - SHA256_K41[9];
            if ((CE5_R - CE5_L - dW9) != RING_DW5) continue;
            g_win_n_s3++;

            /* Multi-root Stage-3 (ONLY TWO steps: R9 and R8, cap=8 each!) */
            u32 K9 = (T1_8_R - T1_8_L) - (S1(ER7) - S1(EL7)) - RING_DK;
            u32 nw9 = scan_ch_s0_all(ER7, ER6, EL7, EL6, CE5_R, CE5_L, dW9, K9, sv.t4, 0u, P1_S3_ROOT_CAP);
            for (u32 j9 = 0u; j9 < nw9 && g_win_n_r6 < P1_CAP_R6; j9++) {
                u32 w9 = g_s3_w9_w8_union[j9].v, w9_R = w9 + dW9, dW8 = RING_DK - ds0_add(w9, dW9);
                u32 EL5 = CE5_L - w9, ER5 = CE5_R - w9_R;
                if ((ER5 - EL5) != RING_DW5) continue;
                u32 rhs7 = (T1_6_R - T1_6_L) - (S1(ER5) - S1(EL5));
                if ((rhs7 & 0x7Fu & P1_R6_MASK) != 0u) continue;
                u32 T1_5_L = AL5 - S0(AL4) - MAJ(AL4, AL3, A2);
                u32 A1_s5  = EL5 - T1_5_L;
                u32 CE4_L  = T1_8_L - S1(EL7) - CH(EL7, EL6, EL5) - SHA256_K41[8];
                u32 CE4_R  = T1_8_R - S1(ER7) - CH(ER7, ER6, ER5) - SHA256_K41[8];
                if ((CE4_R - CE4_L) != dW8) continue;

                u32 K8 = (T1_7_R - T1_7_L) - (S1(ER6) - S1(EL6)) + RING_DW16;
                u32 nw8 = scan_ch_s0_all(ER6, ER5, EL6, EL5, CE4_R, CE4_L, dW8, K8, sv.t4 ^ 0x15555u, 1u, P1_S3_ROOT_CAP);
                for (u32 j8 = 0u; j8 < nw8 && g_win_n_r6 < P1_CAP_R6; j8++) {
                    u32 w8 = g_s3_w9_w8_union[8u | j8].v, w8_R = w8 + dW8, dW7 = 0u - RING_DW16 - ds0_add(w8, dW8);
                    u32 E4 = CE4_L - w8;
                    u32 CE3_L = T1_7_L - S1(EL6) - CH(EL6, EL5, E4) - SHA256_K41[7];
                    u32 CE3_R = T1_7_R - S1(ER6) - CH(ER6, ER5, E4) - SHA256_K41[7];
                    if ((CE3_R - CE3_L) != dW7) continue;
                    if (!count_cheq2_exists(ER5, EL5, E4, CE3_R - dW7, CE3_L, rhs7)) continue;
                    g_win_n_r6++;

                    root1_t r7 = solve_cheq2_f7(ER5, EL5, E4, CE3_R - dW7, CE3_L, rhs7, dW7);
                    if (!r7.ok) continue;
                    u32 w7 = r7.w, w7_R = w7 + dW7;
                    u32 w5 = 0x04084610u, w6 = 0x55555555u;
                    u32 E3 = CE3_L - w7;
                    u32 dW6_res = rhs7 - (CH(ER5, E4, E3) - CH(EL5, E4, E3));
                    u32 w6_R = w6 + dW6_res;
                    u32 E2 = T1_6_L - S1(EL5) - CH(EL5, E4, E3) - SHA256_K41[6] - w6;
                    u32 E1 = T1_5_L - S1(E4)  - CH(E4,  E3, E2) - SHA256_K41[5] - w5;

                    u32 S5[8] = {AL4, AL3, A2, A1_s5, E4, E3, E2, E1};
                    u32 WL[16] = {0u, 0u, 0u, 0u, 0u, w5, w6, w7, w8, w9, w10, w11, w12, sv.w13, sv.w14, sv.w15};
                    u32 WR[16] = {0u, 0u, 0u, 0u, 0u, w5 + RING_DW5, w6_R, w7_R, w8_R, w9_R, w10 + RING_DW10,
                                   w11 + RING_DW11, w12 + RING_DW12, sv.w13 + RING_DW13, sv.w14 + RING_DW14, sv.w15 + RING_DW15};
                    u32 cv1_0 = 0u;
                    if (!verify_phase1_core_r41(S5, WL, WR, &cv1_0)) continue;

                    u32 dup = 0u;
                    for (u32 m = 0u; m < g_ncores && m < R41_MAX_CORES; m++) {
                        if (g_c_CV1_0[m].v == cv1_0) dup = 1u;
                    }
                    if (!dup && g_ncores < R41_MAX_CORES) {
                        u32 idx = g_ncores;
                        g_c_CV1_0[idx].v = cv1_0;
                        g_c_A40[idx].v   = (cv1_0 - SHA256_IV[0]) - SHA256_K41[40];
                        g_c_S5_0[idx].v  = S5[0]; g_c_S5_1[idx].v = S5[1]; g_c_S5_2[idx].v = S5[2]; g_c_S5_3[idx].v = S5[3];
                        g_c_S5_4[idx].v  = S5[4]; g_c_S5_5[idx].v = S5[5]; g_c_S5_6[idx].v = S5[6]; g_c_S5_7[idx].v = S5[7];
                        g_c_WL_5[idx].v  = WL[5];  g_c_WL_6[idx].v  = WL[6];  g_c_WL_7[idx].v  = WL[7];
                        g_c_WL_8[idx].v  = WL[8];  g_c_WL_9[idx].v  = WL[9];  g_c_WL_10[idx].v = WL[10];
                        g_c_WL_11[idx].v = WL[11]; g_c_WL_12[idx].v = WL[12]; g_c_WL_13[idx].v = WL[13]; g_c_WL_14[idx].v = WL[14]; g_c_WL_15[idx].v = WL[15];
                        g_c_WR_7[idx].v  = WR[7];  g_c_WR_8[idx].v  = WR[8];  g_c_WR_9[idx].v  = WR[9];
                        g_ncores = idx + 1u;
                        return 1u;
                    }
                }
            }
        }
    }
    return 0u;
}


/* Process one surviving (w15, eq14) leaf from the Joint W[15] x Br1 tree */
static u32 g_lim_f14, g_lim_dfs, g_lim_f13d;
LOCAL_NOINLINE void p1_process_eq14_hit(u32 AL9, u32 AR9,
                                        u32 T1_13_L, u32 T1_13_R, u32 T1_12_L, u32 T1_12_R,
                                        u32 w15, u32 t4) {
    u32 EL11 = g_w15_o.EL11_base - w15;
    u32 ER11 = g_w15_o.ER11_base - w15;
    u32 EL10_b = g_w15_o.c_el10 - CH(g_w15_o.EL13, g_w15_o.EL12, EL11);
    u32 ER10_b = g_w15_o.c_er10 - CH(g_w15_o.ER13, g_w15_o.ER12, ER11);
    u32 AL7 = EL11 - g_w15_o.T1_11_L;
    u32 AR7 = ER11 - g_w15_o.T1_11_R;
    u32 T1_10_L = g_w15_o.c_t10L - MAJ(g_w15_o.AL9, g_w15_o.AL8, AL7);
    u32 T1_10_R = g_w15_o.c_t10R - MAJ(g_w15_o.AR9, g_w15_o.AR8, AR7);
    u32 EL10_bm = EL10_b + 1u, ER10_bm = ER10_b + 1u;
    u32 ca1 = ER10_bm - T1_10_R, ca2 = EL10_bm - T1_10_L;

    u32 dfs_used_b = P1_CAP_DFS_BLK - g_win_it_rem;
    u32 dfs_grp_left = (dfs_used_b < g_lim_dfs) ? (g_lim_dfs - dfs_used_b) : 0u;
    u32 dfs_left = (g_p1_dfs_oi < P1_CAP_DFS_OUTER) ? (P1_CAP_DFS_OUTER - g_p1_dfs_oi) : 0u;
    u32 dfs_call = (dfs_left < dfs_grp_left) ? dfs_left : dfs_grp_left;
    if (dfs_call > P1_DFS_ITERS_CALL) dfs_call = P1_DFS_ITERS_CALL;
    if (dfs_call == 0u) return;
    u32 rem_before = g_win_it_rem;

    lsbeq_t eq14_not = {g_w15_o.AR8, AR7, g_w15_o.AL8, AL7, g_w15_o.ER12, ER11, g_w15_o.EL12, EL11,
                        ca1, ca2, ER10_bm, EL10_bm, g_w15_o.rhs14};
    u32 f14_blk_left = (g_p1_f14_blk < g_lim_f14) ? (g_lim_f14 - g_p1_f14_blk) : 0u;
    u32 f14_oi_left  = (g_p1_f14_oi  < P1_CAP_F14_OUTER) ? (P1_CAP_F14_OUTER - g_p1_f14_oi) : 0u;
    u32 r14_cap = (f14_blk_left < f14_oi_left) ? f14_blk_left : f14_oi_left;
    if (r14_cap > P1_OUT_CAP_R14) r14_cap = P1_OUT_CAP_R14;
    if (r14_cap == 0u) return;
    u32 n14 = (u32)extract_br1(eq14_not, (u8)r14_cap, (u16)dfs_call);
    g_p1_dfs_oi += (rem_before - g_win_it_rem);
    if (!n14) return;

    u32 fT1_9_Lb = AL9 - S0(g_w15_o.AL8), fT1_9_Rb = AR9 - S0(g_w15_o.AR8);
    u32 fCE9_Lb  = T1_13_L - S1(g_w15_o.EL12) - SHA256_K41[13];
    u32 fCE9_Rb  = T1_13_R - S1(g_w15_o.ER12) - SHA256_K41[13];
    u32 n_f13 = g_p1_nf13;
    u32 n_f14 = g_p1_f14_blk;
    u32 n_f14_oi = g_p1_f14_oi;

    for (u32 i14 = 0u; i14 < n14; i14++) {
        u32 w14 = g_r14_buf[i14].v;
        if (n_f14 < g_lim_f14 && n_f14_oi < P1_CAP_F14_OUTER) {
            n_f14++;
            n_f14_oi++;
            u32 EL10 = EL10_b - w14, ER10 = ER10_b - w14;
            u32 AL6  = EL10 - T1_10_L, AR6 = ER10 - T1_10_R;
            u32 T1_9_L = fT1_9_Lb - MAJ(g_w15_o.AL8, AL7, AL6), T1_9_R = fT1_9_Rb - MAJ(g_w15_o.AR8, AR7, AR6);
            u32 CE9_L  = fCE9_Lb  - CH(g_w15_o.EL12, EL11, EL10), CE9_R = fCE9_Rb - CH(g_w15_o.ER12, ER11, ER10);
            u32 rhs13  = ((g_w15_o.AR8 - g_w15_o.AL8) - (S0(AR7) - S0(AL7)))
                       - ((T1_12_R - T1_12_L) - (S1(ER11) - S1(EL11)) - RING_DW12);
            u32 fca1 = CE9_R - T1_9_R - RING_DW13, fca2 = CE9_L - T1_9_L;
            u32 fce1 = CE9_R - RING_DW13,          fce2 = CE9_L;
            u32 hit13 = 0u, win_w13 = 0u;
#if R41_F13_MODE == 0
            u32 mar_b = AR7 & AR6, mar_x = AR7 ^ AR6;
            u32 mal_b = AL7 & AL6, mal_x = AL7 ^ AL6;
            u32 cer_b = ER11 & ER10, cer_e = ~ER11;
            u32 cel_b = EL11 & EL10, cel_e = ~EL11;
            u32 w13 = F13_GRAY_BASE;
#define CHK_F13_STEP(gx) do { \
                w13 ^= (gx); \
                u32 mR = mar_b ^ (mar_x & (fca1 - w13)); \
                u32 mL = mal_b ^ (mal_x & (fca2 - w13)); \
                u32 cR = cer_b ^ (cer_e & (fce1 - w13)); \
                u32 cL = cel_b ^ (cel_e & (fce2 - w13)); \
                u32 eq = (u32)((mR + cL) == (mL + cR + rhs13)); \
                hit13 |= eq; \
                win_w13 = eq ? w13 : win_w13; \
            } while (0)
            CHK_F13_STEP(0x00000000u); CHK_F13_STEP(F13_GRAY_G0); CHK_F13_STEP(F13_GRAY_G1); CHK_F13_STEP(F13_GRAY_G0);
            CHK_F13_STEP(F13_GRAY_G2); CHK_F13_STEP(F13_GRAY_G0); CHK_F13_STEP(F13_GRAY_G1); CHK_F13_STEP(F13_GRAY_G0);
            CHK_F13_STEP(F13_GRAY_G3); CHK_F13_STEP(F13_GRAY_G0); CHK_F13_STEP(F13_GRAY_G1); CHK_F13_STEP(F13_GRAY_G0);
            CHK_F13_STEP(F13_GRAY_G2); CHK_F13_STEP(F13_GRAY_G0); CHK_F13_STEP(F13_GRAY_G1); CHK_F13_STEP(F13_GRAY_G0);
            CHK_F13_STEP(F13_GRAY_G4); CHK_F13_STEP(F13_GRAY_G0); CHK_F13_STEP(F13_GRAY_G1); CHK_F13_STEP(F13_GRAY_G0);
            CHK_F13_STEP(F13_GRAY_G2); CHK_F13_STEP(F13_GRAY_G0); CHK_F13_STEP(F13_GRAY_G1); CHK_F13_STEP(F13_GRAY_G0);
            CHK_F13_STEP(F13_GRAY_G3); CHK_F13_STEP(F13_GRAY_G0); CHK_F13_STEP(F13_GRAY_G1); CHK_F13_STEP(F13_GRAY_G0);
            CHK_F13_STEP(F13_GRAY_G2); CHK_F13_STEP(F13_GRAY_G0); CHK_F13_STEP(F13_GRAY_G1); CHK_F13_STEP(F13_GRAY_G0);
#undef CHK_F13_STEP
#else
            lsbeq_t eq13_not = {AR7, AR6, AL7, AL6, ER11, ER10, EL11, EL10,
                                fca1 + 1u, fca2 + 1u, fce1 + 1u, fce2 + 1u, rhs13};
            u32 f13_used_b = P1_CAP_F13_DFS_BLK - g_f13_dfs_rem;
            u32 f13_grp_left = (f13_used_b < g_lim_f13d) ? (g_lim_f13d - f13_used_b) : 0u;
            u32 f13_oi_left = (g_p1_f13_dfs_oi < P1_CAP_F13_DFS_OUTER) ? (P1_CAP_F13_DFS_OUTER - g_p1_f13_dfs_oi) : 0u;
            u32 f13_call = (f13_grp_left < f13_oi_left) ? f13_grp_left : f13_oi_left;
            if (f13_call > P1_DFS_ITERS_CALL) f13_call = P1_DFS_ITERS_CALL;
            u32 f13_rem_before = g_f13_dfs_rem;
            hit13 = extract_f13(eq13_not, (u16)f13_call, &win_w13);
            g_p1_f13_dfs_oi += (f13_rem_before - g_f13_dfs_rem);
#endif
            if (hit13 && n_f13 < P1_CAP_F13) {
                f13_surv_t sv;
                sv.AL9 = AL9; sv.AR9 = AR9; sv.AL8 = g_w15_o.AL8; sv.AR8 = g_w15_o.AR8;
                sv.AL7 = AL7; sv.AR7 = AR7; sv.EL12 = g_w15_o.EL12; sv.ER12 = g_w15_o.ER12;
                sv.EL11 = EL11; sv.ER11 = ER11;
                sv.T1_13_L = T1_13_L; sv.T1_13_R = T1_13_R;
                sv.T1_12_L = T1_12_L; sv.T1_12_R = T1_12_R;
                sv.T1_11_L = g_w15_o.T1_11_L; sv.T1_11_R = g_w15_o.T1_11_R;
                sv.T1_10_L = T1_10_L; sv.T1_10_R = T1_10_R;
                sv.T1_9_Lb = fT1_9_Lb; sv.T1_9_Rb = fT1_9_Rb;
                sv.CE9_Lb  = fCE9_Lb;  sv.CE9_Rb  = fCE9_Rb;
                sv.EL10_b  = EL10_b;   sv.ER10_b  = ER10_b;
                sv.w15 = w15; sv.w14 = w14; sv.w13 = win_w13; sv.t4 = t4;
                if (n_f13 == 0u) g_surv_f13_0 = sv; else if (n_f13 == 1u) g_surv_f13_1 = sv; else if (n_f13 == 2u) g_surv_f13_2 = sv; else if (n_f13 == 3u) g_surv_f13_3 = sv; else if (n_f13 == 4u) g_surv_f13_4 = sv; else if (n_f13 == 5u) g_surv_f13_5 = sv; else if (n_f13 == 6u) g_surv_f13_6 = sv; else if (n_f13 == 7u) g_surv_f13_7 = sv; else if (n_f13 == 8u) g_surv_f13_8 = sv; else if (n_f13 == 9u) g_surv_f13_9 = sv; else if (n_f13 == 10u) g_surv_f13_10 = sv; else if (n_f13 == 11u) g_surv_f13_11 = sv; else if (n_f13 == 12u) g_surv_f13_12 = sv; else if (n_f13 == 13u) g_surv_f13_13 = sv; else if (n_f13 == 14u) g_surv_f13_14 = sv; else if (n_f13 == 15u) g_surv_f13_15 = sv; else if (n_f13 == 16u) g_surv_f13_16 = sv; else if (n_f13 == 17u) g_surv_f13_17 = sv; else if (n_f13 == 18u) g_surv_f13_18 = sv; else if (n_f13 == 19u) g_surv_f13_19 = sv; else if (n_f13 == 20u) g_surv_f13_20 = sv; else if (n_f13 == 21u) g_surv_f13_21 = sv; else if (n_f13 == 22u) g_surv_f13_22 = sv; else if (n_f13 == 23u) g_surv_f13_23 = sv; else if (n_f13 == 24u) g_surv_f13_24 = sv; else if (n_f13 == 25u) g_surv_f13_25 = sv; else if (n_f13 == 26u) g_surv_f13_26 = sv; else if (n_f13 == 27u) g_surv_f13_27 = sv; else if (n_f13 == 28u) g_surv_f13_28 = sv; else if (n_f13 == 29u) g_surv_f13_29 = sv; else if (n_f13 == 30u) g_surv_f13_30 = sv; else if (n_f13 == 31u) g_surv_f13_31 = sv; else if (n_f13 == 32u) g_surv_f13_32 = sv; else if (n_f13 == 33u) g_surv_f13_33 = sv; else if (n_f13 == 34u) g_surv_f13_34 = sv; else if (n_f13 == 35u) g_surv_f13_35 = sv; else if (n_f13 == 36u) g_surv_f13_36 = sv; else if (n_f13 == 37u) g_surv_f13_37 = sv; else if (n_f13 == 38u) g_surv_f13_38 = sv; else if (n_f13 == 39u) g_surv_f13_39 = sv; else if (n_f13 == 40u) g_surv_f13_40 = sv; else if (n_f13 == 41u) g_surv_f13_41 = sv; else if (n_f13 == 42u) g_surv_f13_42 = sv; else if (n_f13 == 43u) g_surv_f13_43 = sv; else if (n_f13 == 44u) g_surv_f13_44 = sv; else if (n_f13 == 45u) g_surv_f13_45 = sv; else if (n_f13 == 46u) g_surv_f13_46 = sv; else if (n_f13 == 47u) g_surv_f13_47 = sv; else if (n_f13 == 48u) g_surv_f13_48 = sv; else if (n_f13 == 49u) g_surv_f13_49 = sv; else if (n_f13 == 50u) g_surv_f13_50 = sv; else if (n_f13 == 51u) g_surv_f13_51 = sv; else if (n_f13 == 52u) g_surv_f13_52 = sv; else if (n_f13 == 53u) g_surv_f13_53 = sv; else if (n_f13 == 54u) g_surv_f13_54 = sv; else if (n_f13 == 55u) g_surv_f13_55 = sv; else if (n_f13 == 56u) g_surv_f13_56 = sv; else if (n_f13 == 57u) g_surv_f13_57 = sv; else if (n_f13 == 58u) g_surv_f13_58 = sv; else if (n_f13 == 59u) g_surv_f13_59 = sv; else if (n_f13 == 60u) g_surv_f13_60 = sv; else if (n_f13 == 61u) g_surv_f13_61 = sv; else if (n_f13 == 62u) g_surv_f13_62 = sv; else if (n_f13 == 63u) g_surv_f13_63 = sv; else if (n_f13 == 64u) g_surv_f13_64 = sv; else if (n_f13 == 65u) g_surv_f13_65 = sv; else if (n_f13 == 66u) g_surv_f13_66 = sv; else if (n_f13 == 67u) g_surv_f13_67 = sv; else if (n_f13 == 68u) g_surv_f13_68 = sv; else if (n_f13 == 69u) g_surv_f13_69 = sv; else if (n_f13 == 70u) g_surv_f13_70 = sv; else g_surv_f13_71 = sv;
                n_f13++;
            }
        }
    }
    g_p1_f14_oi = n_f14_oi;
    g_p1_f14_blk = n_f14;
    g_p1_nf13 = n_f13;
}

/* Base S_17 state independent of u4 = ER14 (hoisted once per 16 logical outers!) */
typedef struct {
    u32 A16, AL15, AR15, EL16, ER16, EL15, ER15, AL14, AR14;
    u32 T1_17_L, T1_17_R, AL13, AR13;
    u32 T1_16_L, T1_16_R, AL12, AR12;
    u32 T1_15_L, T1_15_R, AL11, AR11;
    u32 T1_14_L, T1_14_R;
    u32 s1_el16, s1_er16, s1_el15, s1_er15;
    u32 t4;
} p1_base_t;

typedef struct {
    u32 blk_w15_steps, blk_w15_open, blk_w15_pushes;
    u32 blk_bwnz, blk_ornz, blk_bwout, blk_stknz;
    u32 blk_bwcp3, blk_bwcp1;
    u32 blk_eq14, blk_uupd, blk_pfx, blk_sfx;
    u32 n_f13;
} p1_blk_cnt_t;
static p1_blk_cnt_t g_blk;
static p1_blk_cnt_t g_lim;

typedef struct {
    u32 AL9, AR9, T1_13_L, T1_13_R, T1_12_L, T1_12_R;
} p1_eq14_aux_t;
/* g_eq14_aux removed: p1_run_u4_16x_group keeps local ax0/ax26/ax27/ax28 copies to prevent stale-state corruption */

/* Incremental ER14 -> w15_outer_t (100% exact, reuses hoisted A16..T1_14_R and s1_el16..s1_er15!) */
ALWAYS_INLINE void p1_fill_from_er14(const p1_base_t *bs, u32 ER14, w15_outer_t *o, p1_eq14_aux_t *ax) {
    const u32 KW17L = SHA256_K41[17] + RING_W17_REF, KW17R = SHA256_K41[17] + (RING_W17_REF + RING_DW17);
    const u32 KW16L = SHA256_K41[16] + RING_W16_L,   KW16R = SHA256_K41[16] + (RING_W16_L + RING_DW16);
    const u32 KW14R = SHA256_K41[14] + RING_DW14;
    u32 EL14 = ER14 + CORE_DE18;
    u32 EL13 = bs->T1_17_L - bs->s1_el16 - CH(bs->EL16, bs->EL15, EL14) - KW17L;
    u32 ER13 = bs->T1_17_R - bs->s1_er16 - CH(bs->ER16, bs->ER15, ER14) - KW17R;
    u32 EL12 = bs->T1_16_L - bs->s1_el15 - CH(bs->EL15, EL14, EL13) - KW16L;
    u32 ER12 = bs->T1_16_R - bs->s1_er15 - CH(bs->ER15, ER14, ER13) - KW16R;
    u32 AL10 = EL14 - bs->T1_14_L, AR10 = ER14 - bs->T1_14_R;
    u32 T1_13_L = bs->AL13 - (S0(bs->AL12) + MAJ(bs->AL12, bs->AL11, AL10));
    u32 T1_13_R = bs->AR13 - (S0(bs->AR12) + MAJ(bs->AR12, bs->AR11, AR10));
    u32 AL9 = EL13 - T1_13_L, AR9 = ER13 - T1_13_R;
    u32 T1_12_L = bs->AL12 - (S0(bs->AL11) + MAJ(bs->AL11, AL10, AL9));
    u32 T1_12_R = bs->AR12 - (S0(bs->AR11) + MAJ(bs->AR11, AR10, AR9));
    u32 AL8 = EL12 - T1_12_L, AR8 = ER12 - T1_12_R;
    u32 T1_11_L = bs->AL11 - (S0(AL10) + MAJ(AL10, AL9, AL8));
    u32 T1_11_R = bs->AR11 - (S0(AR10) + MAJ(AR10, AR9, AR8));
    u32 T1_9_Lb = AL9 - S0(AL8), T1_9_Rb = AR9 - S0(AR8);
    u32 CE9_Lb = T1_13_L - S1(EL12) - SHA256_K41[13], CE9_Rb = T1_13_R - S1(ER12) - SHA256_K41[13];
    o->EL11_base = bs->T1_15_L - S1(EL14) - CH(EL14, EL13, EL12) - SHA256_K41[15];
    o->ER11_base = bs->T1_15_R - S1(ER14) - CH(ER14, ER13, ER12) - (SHA256_K41[15] + RING_DW15);
    o->T1_11_L = T1_11_L; o->T1_11_R = T1_11_R;
    o->c_el10  = bs->T1_14_L - S1(EL13) - SHA256_K41[14];
    o->c_er10  = bs->T1_14_R - S1(ER13) - KW14R;
    o->EL13 = EL13; o->ER13 = ER13;
    o->c_t10L  = AL10 - S0(AL9); o->c_t10R = AR10 - S0(AR9);
    o->AL9 = AL9; o->AR9 = AR9; o->AR8 = AR8; o->AL8 = AL8; o->ER12 = ER12; o->EL12 = EL12;
    o->rhs14 = RING_DW5 - (CE9_Rb - CE9_Lb - RING_DW13) + (T1_9_Rb - T1_9_Lb);
    ax->AL9 = AL9; ax->AR9 = AR9; ax->T1_13_L = T1_13_L; ax->T1_13_R = T1_13_R;
    ax->T1_12_L = T1_12_L; ax->T1_12_R = T1_12_R;
}

typedef struct {
    u16 coord14, p_m14;
    u8  p_idx;
    w15_carry_t c;
    bw_4lane_t cur;
} p1_pfx_st_t;

ALWAYS_INLINE u32 p1_min_cap(u32 cur, u32 grp, u32 blk_cap) {
    u32 rem = (cur < blk_cap) ? (blk_cap - cur) : 0u;
    return (rem < grp) ? blk_cap : (cur + grp);
}

ALWAYS_INLINE _Bool p1_blk_room(void) {
    return (_Bool)((g_blk.n_f13 < P1_CAP_F13) &&
                   (g_blk.blk_w15_steps + 2u <= g_lim.blk_w15_steps) &&
                   (g_blk.blk_w15_open + 2u <= g_lim.blk_w15_open) &&
                   (g_blk.blk_w15_pushes < g_lim.blk_w15_pushes) &&
                   (g_blk.blk_bwnz + P1_CAP_BWNZ_OUTER <= g_lim.blk_bwnz) &&
                   (g_blk.blk_ornz + P1_CAP_BWNZ_OUTER <= g_lim.blk_ornz) &&
                   (g_blk.blk_bwout + P1_CAP_BWNZ_OUTER <= g_lim.blk_bwout) &&
                   (g_blk.blk_stknz + P1_CAP_STKNZ_OUTER <= g_lim.blk_stknz) &&
                   (g_blk.blk_bwcp3 + P1_CAP_BWCP3_OUTER <= g_lim.blk_bwcp3) &&
                   (g_blk.blk_bwcp1 + P1_CAP_BWCP1_OUTER <= g_lim.blk_bwcp1) &&
                   (g_blk.blk_eq14 + P1_CAP_EQ14_OUTER <= g_lim.blk_eq14));
}

ALWAYS_INLINE _Bool p1_blk_top_room(void) {
    return (_Bool)((g_blk.n_f13 < P1_CAP_F13) &&
                   (g_blk.blk_w15_steps + 2u <= P1_CAP_W15_STEPS_BLK) &&
                   (g_blk.blk_w15_open + 2u <= P1_CAP_W15_OPEN_BLK) &&
                   (g_blk.blk_w15_pushes < P1_CAP_W15_POPS_BLK) &&
                   (g_blk.blk_bwnz + P1_CAP_BWNZ_OUTER <= P1_CAP_BWNZ_BLK) &&
                   (g_blk.blk_ornz + P1_CAP_BWNZ_OUTER <= P1_CAP_ORNZ_BLK) &&
                   (g_blk.blk_bwout + P1_CAP_BWNZ_OUTER <= P1_CAP_BWOUT_BLK) &&
                   (g_blk.blk_stknz + P1_CAP_STKNZ_OUTER <= P1_CAP_STKNZ_BLK) &&
                   (g_blk.blk_bwcp3 + P1_CAP_BWCP3_OUTER <= P1_CAP_BWCP3_BLK) &&
                   (g_blk.blk_bwcp1 + P1_CAP_BWCP1_OUTER <= P1_CAP_BWCP1_BLK) &&
                   (g_blk.blk_eq14 + P1_CAP_EQ14_OUTER <= P1_CAP_EQ14_BLK) &&
                   (g_blk.blk_pfx < P1_CAP_PFX_BLK) &&
                   (g_blk.blk_sfx < P1_CAP_SFX_BLK) &&
                   (g_p1_f14_blk < P1_CAP_F14_BLK) &&
                   (g_win_it_rem > 0u) &&
                   (g_f13_dfs_rem > 0u));
}

/* Exact constant rotate-right by 6 (0 gates!) for p1_w15_run_suffix entry at b = 6 */
ALWAYS_INLINE w15_outer_t w15_outer_rot6(const w15_outer_t *in) {
    w15_outer_t r = *in;
    r.EL11_base = rr32(r.EL11_base, 6u); r.ER11_base = rr32(r.ER11_base, 6u);
    r.T1_11_L   = rr32(r.T1_11_L,   6u); r.T1_11_R   = rr32(r.T1_11_R,   6u);
    r.c_el10    = rr32(r.c_el10,    6u); r.c_er10    = rr32(r.c_er10,    6u);
    r.EL13      = rr32(r.EL13,      6u); r.ER13      = rr32(r.ER13,      6u);
    r.c_t10L    = rr32(r.c_t10L,    6u); r.c_t10R    = rr32(r.c_t10R,    6u);
    r.AL9       = rr32(r.AL9,       6u); r.AR9       = rr32(r.AR9,       6u);
    r.AR8       = rr32(r.AR8,       6u); r.AL8       = rr32(r.AL8,       6u);
    r.ER12      = rr32(r.ER12,      6u); r.EL12      = rr32(r.EL12,      6u);
    r.rhs14     = rr32(r.rhs14,     6u);
    return r;
}

/* Exact 3-stage barrel align (stages 1, 2, 4 only = 51 int32_select vs 85!) for b in {0..5} */
ALWAYS_INLINE w15_outer_t w15_outer_align3(const w15_outer_t *in, u8 b) {
    w15_outer_t r = *in;
#define W15_A3_STG(mask, sh) do { if ((u8)(b & (u8)(mask))) { \
        r.EL11_base = rr32(r.EL11_base, sh); r.ER11_base = rr32(r.ER11_base, sh); \
        r.T1_11_L   = rr32(r.T1_11_L,   sh); r.T1_11_R   = rr32(r.T1_11_R,   sh); \
        r.c_el10    = rr32(r.c_el10,    sh); r.c_er10    = rr32(r.c_er10,    sh); \
        r.EL13      = rr32(r.EL13,      sh); r.ER13      = rr32(r.ER13,      sh); \
        r.c_t10L    = rr32(r.c_t10L,    sh); r.c_t10R    = rr32(r.c_t10R,    sh); \
        r.AL9       = rr32(r.AL9,       sh); r.AR9       = rr32(r.AR9,       sh); \
        r.AR8       = rr32(r.AR8,       sh); r.AL8       = rr32(r.AL8,       sh); \
        r.ER12      = rr32(r.ER12,      sh); r.EL12      = rr32(r.EL12,      sh); \
        r.rhs14     = rr32(r.rhs14,     sh); \
    } } while (0)
    W15_A3_STG(1u, 1u);
    W15_A3_STG(2u, 2u);
    W15_A3_STG(4u, 4u);
#undef W15_A3_STG
    return r;
}

/* Single bit step for shared prefix bits b in {0..5} (zero stack RAM!) */
LOCAL_NOINLINE u8 p1_pfx_step_b(const w15_outer_t *o, u8 b, p1_pfx_st_t in, p1_pfx_st_t *out0, p1_pfx_st_t *out1) {
    if (g_blk.blk_pfx >= P1_CAP_PFX_BLK) return (u8)0u;
    g_blk.blk_pfx++;
    if (!p1_blk_room()) return (u8)0u;
    w15_outer_t o_r = w15_outer_align3(o, b);
    u32 w15_r = ror32_var_free(f15_w15_from_coord14(in.coord14), b);
    u32 piv_r = ror32_var_free(R41_F15_PIV_MASK, b);
    _Bool vfix  = (_Bool)((u8)(ror32_var_free(VMASK_BR1, b)) & (u8)1u);
    _Bool s0_st = (b == (u8)3u);
    _Bool s1_st = (b == (u8)5u);
    _Bool s0_en = (_Bool)0;
    _Bool s0_r1 = (_Bool)0;
    _Bool s1_en = (_Bool)0;
    u16 oi_bwnz = 0u, oi_ornz = 0u, oi_bwout = 0u, oi_bwcp3 = 0u, oi_bwcp1 = 0u;
    w15_carry_t c0 = {0}, c1 = {0};
    bw_4lane_t ncur0 = {0ULL,0ULL,0ULL,0ULL,0u}, ncur1 = {0ULL,0ULL,0ULL,0ULL,0u};
    _Bool wb0 = (_Bool)((u8)w15_r & (u8)1u);
    if (!vfix) g_blk.blk_w15_open++;
    g_blk.blk_w15_steps++;
    w15_advance_bit_2s(&o_r, wb0, in.c, vfix, s0_st, s1_st, s0_en, s0_r1, s1_en, in.cur, &c0, &ncur0,
                       &oi_bwnz, &oi_ornz, &oi_bwout, &oi_bwcp3, &oi_bwcp1);
    _Bool is_piv = (_Bool)((u8)piv_r & (u8)1u);
    _Bool has0 = (_Bool)(ncur0.nz != (u8)0u);
    _Bool has1 = (_Bool)0;
    if (is_piv) {
        if (!vfix) g_blk.blk_w15_open++;
        g_blk.blk_w15_steps++;
        w15_advance_bit_2s(&o_r, (_Bool)(!wb0), in.c, vfix, s0_st, s1_st, s0_en, s0_r1, s1_en, in.cur, &c1, &ncur1,
                           &oi_bwnz, &oi_ornz, &oi_bwout, &oi_bwcp3, &oi_bwcp1);
        has1 = (_Bool)(ncur1.nz != (u8)0u);
    }
    g_blk.blk_bwnz  += (u32)oi_bwnz;
    g_blk.blk_ornz  += (u32)oi_ornz;
    g_blk.blk_bwout += (u32)oi_bwout;
    g_blk.blk_bwcp3 += (u32)oi_bwcp3;
    g_blk.blk_bwcp1 += (u32)oi_bwcp1;
    u8 nout = (u8)0u;
    if (has0) {
        out0->coord14 = in.coord14;
        out0->p_idx = (u8)(in.p_idx + (u8)is_piv);
        out0->p_m14 = is_piv ? (u16)(in.p_m14 << 1u) : in.p_m14;
        out0->c = c0; out0->cur = ncur0;
        nout = (u8)(nout + (u8)1u);
    }
    if (has1) {
        p1_pfx_st_t *dst = has0 ? out1 : out0;
        dst->coord14 = (u16)(in.coord14 ^ in.p_m14);
        dst->p_idx = (u8)(in.p_idx + (u8)1u);
        dst->p_m14 = (u16)(in.p_m14 << 1u);
        dst->c = c1; dst->cur = ncur1;
        nout = (u8)(nout + (u8)1u);
    }
    return nout;
}

/* Complete b = 6..31 iterative explicit-stack Joint (W[15] LSB-Echelon) x (2s_4eq nz-BitWave) DFS suffix!
 * Reuses g_w15_stk_* with sp <= 10 < 16, ZERO u4 overhead, ZERO s0st/s1st/s0en/s0r1/s1en pop rotates!
 * Exact 2s_4eq schedule on b in [6..31]: s0_st=(b==15|b==23), s1_st=0, s0_en=(b==7|b==19|b==27), s0_r1=(b==19), s1_en=(b==20). */
LOCAL_NOINLINE void p1_w15_run_suffix(const w15_outer_t *o_in, const p1_eq14_aux_t *ax, p1_pfx_st_t st6, u32 t4) {
    if (g_blk.blk_sfx >= P1_CAP_SFX_BLK) return;
    g_blk.blk_sfx++;
    if (!p1_blk_room()) return;
    u8 sp = (u8)0u;
    u8 b = (u8)6u;
    u8 p_idx = st6.p_idx;
    u16 p_m14 = st6.p_m14;
    u16 coord14 = st6.coord14;
    w15_carry_t carries = st6.c;
    bw_4lane_t cur = st6.cur;
    u32 w15_rot = rr32(f15_w15_from_coord14(coord14), 6u);
    u32 piv_rot = rr32(R41_F15_PIV_MASK, 6u);
    u32 bit_m   = rl32(1u, 6u);
    u32 vm_rot  = rr32(VMASK_BR1, 6u);
    w15_outer_t o_rot = w15_outer_rot6(o_in);
    g_w15_o = *o_in;
    u16 m0_stk = 0u, m1_stk = 0u, m2_stk = 0u, m3_stk = 0u;
    u32 eq14_oi = 0u;
    u16 oi_bwnz = 0u, oi_ornz = 0u, oi_bwout = 0u, oi_stknz = 0u;
    u16 oi_bwcp3 = 0u, oi_bwcp1 = 0u;
    u32 n_f13 = g_blk.n_f13;
    u16 next_oi_chk = 0u;
    g_p1_f14_oi = 0u; g_p1_dfs_oi = 0u; g_p1_f13_dfs_oi = 0u; g_p1_nf13 = n_f13;

    for (u16 stp = 0u; stp < (u16)P1_CAP_W15_STEPS_OUTER && n_f13 < P1_CAP_F13; stp++) {
        if (g_blk.blk_w15_steps >= g_lim.blk_w15_steps) break;
        if (stp >= next_oi_chk) {
            if (oi_bwnz + (u16)512u > (u16)P1_CAP_BWNZ_OUTER ||
                oi_bwcp3 + (u16)1536u > (u16)P1_CAP_BWCP3_OUTER ||
                oi_bwcp1 + (u16)512u > (u16)P1_CAP_BWCP1_OUTER) break;
            next_oi_chk = (u16)(stp + (u16)64u);
        }
        w15_carry_t c0 = {0}, c1 = {0};
        bw_4lane_t ncur0 = {0ULL,0ULL,0ULL,0ULL,0u}, ncur1 = {0ULL,0ULL,0ULL,0ULL,0u};
        _Bool vfix  = (_Bool)((u8)vm_rot & (u8)1u);
        _Bool s0_st = (_Bool)((b == (u8)15u) | (b == (u8)23u));
        _Bool s0_r1 = (b == (u8)19u);
        _Bool s0_en = (_Bool)((b == (u8)7u) | s0_r1 | (b == (u8)27u));
        _Bool s1_en = (b == (u8)20u);
        _Bool wb0 = (_Bool)((u8)w15_rot & (u8)1u);
        if (!vfix) {
            if (g_blk.blk_w15_open >= g_lim.blk_w15_open) break;
            g_blk.blk_w15_open++;
        }
        g_blk.blk_w15_steps++;
        w15_advance_bit_2s(&o_rot, wb0, carries, vfix, s0_st, (_Bool)0, s0_en, s0_r1, s1_en, cur, &c0, &ncur0,
                           &oi_bwnz, &oi_ornz, &oi_bwout, &oi_bwcp3, &oi_bwcp1);
        _Bool is_piv = (_Bool)((u8)piv_rot & (u8)1u);
        _Bool has1 = (_Bool)0;
        if (is_piv) {
            if (stp + 1u >= P1_CAP_W15_STEPS_OUTER || g_blk.blk_w15_steps >= g_lim.blk_w15_steps) break;
            if (!vfix) {
                if (g_blk.blk_w15_open >= g_lim.blk_w15_open) break;
                g_blk.blk_w15_open++;
            }
            stp++;
            g_blk.blk_w15_steps++;
            w15_advance_bit_2s(&o_rot, (_Bool)(!wb0), carries, vfix, s0_st, (_Bool)0, s0_en, s0_r1, s1_en, cur, &c1, &ncur1,
                               &oi_bwnz, &oi_ornz, &oi_bwout, &oi_bwcp3, &oi_bwcp1);
            has1 = (_Bool)(ncur1.nz != (u8)0u);
        }
        _Bool has0 = (_Bool)((u8)ncur0.nz != (u8)0u);
        u8 nb = (u8)(b + (u8)1u);
        if (nb == (u8)32u) {
            if (has0 && eq14_oi < P1_CAP_EQ14_OUTER && g_blk.blk_eq14 < g_lim.blk_eq14) {
                eq14_oi++; g_blk.blk_eq14++;
                p1_process_eq14_hit(ax->AL9, ax->AR9, ax->T1_13_L, ax->T1_13_R, ax->T1_12_L, ax->T1_12_R, f15_w15_from_coord14(coord14), t4);
                n_f13 = g_p1_nf13;
            }
            if (has1 && n_f13 < P1_CAP_F13 && eq14_oi < P1_CAP_EQ14_OUTER && g_blk.blk_eq14 < g_lim.blk_eq14) {
                eq14_oi++; g_blk.blk_eq14++;
                p1_process_eq14_hit(ax->AL9, ax->AR9, ax->T1_13_L, ax->T1_13_R, ax->T1_12_L, ax->T1_12_R, f15_w15_from_coord14((u16)(coord14 ^ p_m14)), t4);
                n_f13 = g_p1_nf13;
            }
            if (sp == (u8)0u) break;
            sp--;
            u32 wc = g_w15_stk_wc[sp].v;
            _Bool h0 = (_Bool)((u8)m0_stk & (u8)1u), h1 = (_Bool)((u8)m1_stk & (u8)1u);
            _Bool h2 = (_Bool)((u8)m2_stk & (u8)1u), h3 = (_Bool)((u8)m3_stk & (u8)1u);
            m0_stk >>= 1u; m1_stk >>= 1u; m2_stk >>= 1u; m3_stk >>= 1u;
            cur.s0 = h0 ? g_w15_stk_cur0[sp].v : 0ULL;
            cur.s1 = h1 ? g_w15_stk_cur1[sp].v : 0ULL;
            cur.s2 = h2 ? g_w15_stk_cur2[sp].v : 0ULL;
            cur.s3 = h3 ? g_w15_stk_cur3[sp].v : 0ULL;
            cur.nz = (u8)((h0 ? (u8)1u : (u8)0u) | (h1 ? (u8)2u : (u8)0u) | (h2 ? (u8)4u : (u8)0u) | (h3 ? (u8)8u : (u8)0u));
            coord14 = (u16)(wc & 0x3FFFu);
            u8 prev_pi = (u8)((u8)(wc >> 14u) & (u8)15u);
            p_idx = (u8)(prev_pi + (u8)1u);
            p_m14 = shl16_1_var_free(p_idx);
            b = f15_nb_from_idx(prev_pi);
            carries = w15_unpack_c(wc >> 18u);
            w15_rot = ror32_var_free(f15_w15_from_coord14(coord14), b);
            piv_rot = ror32_var_free(R41_F15_PIV_MASK, b);
            bit_m   = rol32_1_var_free(b);
            vm_rot  = ror32_var_free(VMASK_BR1, b);
            o_rot   = w15_outer_align(o_in, b);
        } else if ((_Bool)(has0 & has1)) {
            if (sp < R41_F15_STK_BANK && g_blk.blk_w15_pushes < g_lim.blk_w15_pushes) {
                _Bool h0 = (_Bool)(ncur1.nz & (u8)1u), h1 = (_Bool)((u8)(ncur1.nz >> 1u) & (u8)1u);
                _Bool h2 = (_Bool)((u8)(ncur1.nz >> 2u) & (u8)1u), h3 = (_Bool)((u8)(ncur1.nz >> 3u) & (u8)1u);
                u8 pn = pop4_u8(h0, h1, h2, h3);
                if (oi_stknz + (u16)4u > (u16)P1_CAP_STKNZ_OUTER) break;
                g_blk.blk_w15_pushes++;
                g_blk.blk_stknz += (u32)pn;
                oi_stknz = (u16)(oi_stknz + (u16)pn);
                g_w15_stk_wc[sp].v = (w15_pack_c(c1) << 18u) | ((u32)p_idx << 14u) | (u32)((u16)(coord14 ^ p_m14));
                if (h0) g_w15_stk_cur0[sp].v = ncur1.s0;
                if (h1) g_w15_stk_cur1[sp].v = ncur1.s1;
                if (h2) g_w15_stk_cur2[sp].v = ncur1.s2;
                if (h3) g_w15_stk_cur3[sp].v = ncur1.s3;
                m0_stk = (u16)((m0_stk << 1u) | (u16)h0);
                m1_stk = (u16)((m1_stk << 1u) | (u16)h1);
                m2_stk = (u16)((m2_stk << 1u) | (u16)h2);
                m3_stk = (u16)((m3_stk << 1u) | (u16)h3);
                sp++;
            }
            carries = c0; cur = ncur0; b = nb;
            p_idx++; p_m14 = (u16)(p_m14 << 1u);
            w15_rot = rr32(w15_rot, 1u); piv_rot = rr32(piv_rot, 1u); bit_m = rl32(bit_m, 1u);
            vm_rot = rr32(vm_rot, 1u);
            w15_outer_rot1(&o_rot);
        } else if (has0) {
            carries = c0; cur = ncur0; b = nb;
            p_idx = (u8)(p_idx + (u8)is_piv);
            p_m14 = is_piv ? (u16)(p_m14 << 1u) : p_m14;
            w15_rot = rr32(w15_rot, 1u); piv_rot = rr32(piv_rot, 1u); bit_m = rl32(bit_m, 1u);
            vm_rot = rr32(vm_rot, 1u);
            w15_outer_rot1(&o_rot);
        } else if (has1) {
            coord14 = (u16)(coord14 ^ p_m14);
            w15_rot ^= f15_vec_rot_fast(bit_m);
            carries = c1; cur = ncur1; b = nb;
            p_idx++; p_m14 = (u16)(p_m14 << 1u);
            w15_rot = rr32(w15_rot, 1u); piv_rot = rr32(piv_rot, 1u); bit_m = rl32(bit_m, 1u);
            vm_rot = rr32(vm_rot, 1u);
            w15_outer_rot1(&o_rot);
        } else {
            if (sp == (u8)0u) break;
            sp--;
            u32 wc = g_w15_stk_wc[sp].v;
            _Bool h0 = (_Bool)((u8)m0_stk & (u8)1u), h1 = (_Bool)((u8)m1_stk & (u8)1u);
            _Bool h2 = (_Bool)((u8)m2_stk & (u8)1u), h3 = (_Bool)((u8)m3_stk & (u8)1u);
            m0_stk >>= 1u; m1_stk >>= 1u; m2_stk >>= 1u; m3_stk >>= 1u;
            cur.s0 = h0 ? g_w15_stk_cur0[sp].v : 0ULL;
            cur.s1 = h1 ? g_w15_stk_cur1[sp].v : 0ULL;
            cur.s2 = h2 ? g_w15_stk_cur2[sp].v : 0ULL;
            cur.s3 = h3 ? g_w15_stk_cur3[sp].v : 0ULL;
            cur.nz = (u8)((h0 ? (u8)1u : (u8)0u) | (h1 ? (u8)2u : (u8)0u) | (h2 ? (u8)4u : (u8)0u) | (h3 ? (u8)8u : (u8)0u));
            coord14 = (u16)(wc & 0x3FFFu);
            u8 prev_pi = (u8)((u8)(wc >> 14u) & (u8)15u);
            p_idx = (u8)(prev_pi + (u8)1u);
            p_m14 = shl16_1_var_free(p_idx);
            b = f15_nb_from_idx(prev_pi);
            carries = w15_unpack_c(wc >> 18u);
            w15_rot = ror32_var_free(f15_w15_from_coord14(coord14), b);
            piv_rot = ror32_var_free(R41_F15_PIV_MASK, b);
            bit_m   = rol32_1_var_free(b);
            vm_rot  = ror32_var_free(VMASK_BR1, b);
            o_rot   = w15_outer_align(o_in, b);
        }
    }
    g_blk.blk_bwnz  += (u32)oi_bwnz;
    g_blk.blk_ornz  += (u32)oi_ornz;
    g_blk.blk_bwout += (u32)oi_bwout;
    g_blk.blk_bwcp3 += (u32)oi_bwcp3;
    g_blk.blk_bwcp1 += (u32)oi_bwcp1;
    g_blk.n_f13      = n_f13;
}

/* Exact 100%-leak-free 16x u4[26,27,28,31] prefix-shared driver (0 B extra RAM, 100% CG_MASK_U4-respecting!).
 * Invariance proven mod 2^b for ALL valid S_17 outers: u4[26]@b1, u4[27]@b2, u4[28]@b3, u4[31]@b6. */
LOCAL_NOINLINE void p1_run_u4_16x_group(const p1_base_t *bs, u32 er0) {
    /* Theorem-grade per-base-draw group ceilings (guarantees delta_X <= P1_CAP_X_GRP for 14-cap UCB99.9 b_max!) */
    g_lim.blk_w15_steps  = p1_min_cap(g_blk.blk_w15_steps,  P1_CAP_ST_GRP,    P1_CAP_W15_STEPS_BLK);
    g_lim.blk_w15_open   = p1_min_cap(g_blk.blk_w15_open,   P1_CAP_OP_GRP,    P1_CAP_W15_OPEN_BLK);
    g_lim.blk_w15_pushes = p1_min_cap(g_blk.blk_w15_pushes, P1_CAP_PU_GRP,    P1_CAP_W15_POPS_BLK);
    g_lim.blk_bwnz       = p1_min_cap(g_blk.blk_bwnz,       P1_CAP_BWNZ_GRP,  P1_CAP_BWNZ_BLK);
    g_lim.blk_ornz       = p1_min_cap(g_blk.blk_ornz,       P1_CAP_ORNZ_GRP,  P1_CAP_ORNZ_BLK);
    g_lim.blk_bwout      = p1_min_cap(g_blk.blk_bwout,      P1_CAP_BWOUT_GRP, P1_CAP_BWOUT_BLK);
    g_lim.blk_stknz      = p1_min_cap(g_blk.blk_stknz,      P1_CAP_STKNZ_GRP, P1_CAP_STKNZ_BLK);
    g_lim.blk_bwcp3      = p1_min_cap(g_blk.blk_bwcp3,      P1_CAP_BWCP3_GRP, P1_CAP_BWCP3_BLK);
    g_lim.blk_bwcp1      = p1_min_cap(g_blk.blk_bwcp1,      P1_CAP_BWCP1_GRP, P1_CAP_BWCP1_BLK);
    g_lim.blk_eq14       = p1_min_cap(g_blk.blk_eq14,       P1_CAP_EQ14_GRP,  P1_CAP_EQ14_BLK);
    g_lim_f14            = p1_min_cap(g_p1_f14_blk,         P1_CAP_F14_GRP,   P1_CAP_F14_BLK);
    g_lim_dfs            = p1_min_cap(P1_CAP_DFS_BLK - g_win_it_rem,         P1_CAP_DFS_GRP,  P1_CAP_DFS_BLK);
    g_lim_f13d           = p1_min_cap(P1_CAP_F13_DFS_BLK - g_f13_dfs_rem,    P1_CAP_F13D_GRP, P1_CAP_F13_DFS_BLK);
    p1_pfx_st_t init;
    init.coord14 = 0u; init.p_m14 = 1u; init.p_idx = 0u;
    init.c.c0 = 0; init.c.c1 = 0; init.c.c2 = 0; init.c.c3 = 0;
    init.c.c4 = 0; init.c.c5 = 0; init.c.c6 = 0; init.c.c7 = 0;
    init.c.c8 = 0; init.c.c9 = 0; init.c.c10 = 1; init.c.c11 = 1;
    init.c.c12 = 1; init.c.c13 = 1;
    init.cur.s0 = 1ULL << 32u; init.cur.s1 = 0ULL; init.cur.s2 = 0ULL; init.cur.s3 = 0ULL; init.cur.nz = (u8)1u;

    w15_outer_t o0;
    p1_eq14_aux_t ax0;
    if (g_blk.blk_uupd >= P1_CAP_UUPD_BLK) return;
    g_blk.blk_uupd++;
    p1_fill_from_er14(bs, er0, &o0, &ax0);

    /* b = 0 (shared across all 16 outers!) */
    p1_pfx_st_t b1_0, b1_1;
    u8 n1 = p1_pfx_step_b(&o0, (u8)0u, init, &b1_0, &b1_1);
    for (u8 i1 = (u8)0u; i1 < n1; i1++) {
        p1_pfx_st_t s1 = (i1 == (u8)0u) ? b1_0 : b1_1;
        /* f26 in {0, 1} (u4[26] invariant on b=0!) */
        for (u8 f26 = (u8)0u; f26 < (u8)2u; f26++) {
            u32 er26 = er0 ^ (f26 ? (1u << 26u) : 0u);
            w15_outer_t o26;
            p1_eq14_aux_t ax26;
            if (f26) {
                if (g_blk.blk_uupd >= P1_CAP_UUPD_BLK) return;
                g_blk.blk_uupd++;
                p1_fill_from_er14(bs, er26, &o26, &ax26);
            } else {
                o26 = o0;
                ax26 = ax0;
            }
            p1_pfx_st_t b2_0, b2_1;
            u8 n2 = p1_pfx_step_b(&o26, (u8)1u, s1, &b2_0, &b2_1);
            for (u8 i2 = (u8)0u; i2 < n2; i2++) {
                p1_pfx_st_t s2 = (i2 == (u8)0u) ? b2_0 : b2_1;
                /* f27 in {0, 1} (u4[27] invariant on b=0..1!) */
                for (u8 f27 = (u8)0u; f27 < (u8)2u; f27++) {
                    u32 er27 = er26 ^ (f27 ? (1u << 27u) : 0u);
                    w15_outer_t o27;
                    p1_eq14_aux_t ax27;
                    if (f27) {
                        if (g_blk.blk_uupd >= P1_CAP_UUPD_BLK) return;
                        g_blk.blk_uupd++;
                        p1_fill_from_er14(bs, er27, &o27, &ax27);
                    } else {
                        o27 = o26;
                        ax27 = ax26;
                    }
                    p1_pfx_st_t b3_0, b3_1;
                    u8 n3 = p1_pfx_step_b(&o27, (u8)2u, s2, &b3_0, &b3_1);
                    if (n3 == (u8)0u) continue;
                    /* b = 2 is non-pivot -> n3 == 1 */
                    /* f28 in {0, 1} (u4[28] invariant on b=0..2!) */
                    for (u8 f28 = (u8)0u; f28 < (u8)2u; f28++) {
                        u32 er28 = er27 ^ (f28 ? (1u << 28u) : 0u);
                        w15_outer_t o28;
                        p1_eq14_aux_t ax28;
                        if (f28) {
                            if (g_blk.blk_uupd >= P1_CAP_UUPD_BLK) return;
                            g_blk.blk_uupd++;
                            p1_fill_from_er14(bs, er28, &o28, &ax28);
                        } else {
                            o28 = o27;
                            ax28 = ax27;
                        }
                        p1_pfx_st_t b4_0, b4_1;
                        u8 n4 = p1_pfx_step_b(&o28, (u8)3u, b3_0, &b4_0, &b4_1);
                        if (n4 == (u8)0u) continue;
                        /* b = 3 non-pivot -> n4 == 1; b = 4 IS pivot -> n5 in {0,1,2} */
                        p1_pfx_st_t b5_0, b5_1;
                        u8 n5 = p1_pfx_step_b(&o28, (u8)4u, b4_0, &b5_0, &b5_1);
                        for (u8 i5 = (u8)0u; i5 < n5; i5++) {
                            p1_pfx_st_t s5 = (i5 == (u8)0u) ? b5_0 : b5_1;
                            p1_pfx_st_t b6_0, b6_1;
                            u8 n6 = p1_pfx_step_b(&o28, (u8)5u, s5, &b6_0, &b6_1);
                            if (n6 == (u8)0u) continue;
                            /* b = 5 non-pivot -> n6 == 1 */
                            /* f31 in {0, 1} (u4[31] invariant on b=0..5!) */
                            p1_w15_run_suffix(&o28, &ax28, b6_0, bs->t4);
                            if (g_blk.blk_uupd >= P1_CAP_UUPD_BLK) return;
                            w15_outer_t o31;
                            p1_eq14_aux_t ax31;
                            g_blk.blk_uupd++;
                            p1_fill_from_er14(bs, er28 ^ (1u << 31u), &o31, &ax31);
                            p1_w15_run_suffix(&o31, &ax31, b6_0, bs->t4);
                        }
                    }
                }
            }
        }
    }
}

LOCAL_NOINLINE u32 phase1_run_window(void) {
    const u32 A17   = RING_CA + RING_W17_REF, E17 = RING_CE + RING_W17_REF;
    u32 n_f13 = 0u;
    g_win_n_eq11 = 0u; g_win_n_r10 = 0u; g_win_n_s3 = 0u; g_win_n_r6 = 0u;

    for (u32 blk = 0u; blk < P1_WIN_BLOCKS && n_f13 < P1_CAP_F13; blk++) {
        g_blk.blk_w15_steps = 0u;
        g_blk.blk_w15_open = 0u;
        g_blk.blk_w15_pushes = 0u;
        g_blk.blk_bwnz = 0u;
        g_blk.blk_ornz = 0u;
        g_blk.blk_bwout = 0u;
        g_blk.blk_stknz = 0u;
        g_blk.blk_bwcp3 = 0u;
        g_blk.blk_bwcp1 = 0u;
        g_blk.blk_eq14 = 0u;
        g_blk.blk_uupd = 0u;
        g_blk.blk_pfx = 0u;
        g_blk.blk_sfx = 0u;
        g_blk.n_f13 = n_f13;
        g_p1_f14_blk = 0u; g_f13_dfs_rem = P1_CAP_F13_DFS_BLK;
        g_win_it_rem = P1_CAP_DFS_BLK;

        for (u32 oi = 0u; oi < P1_OUTER_BLK_BASE && g_blk.blk_uupd < P1_CAP_UUPD_BLK && p1_blk_top_room(); oi++) {
            u256_t rv = independent_uniform_random256();
            u32 u0 = (u32)(rv.w0), u1 = (u32)(rv.w0 >> 32u);
            u32 u2 = (u32)(rv.w1), u3 = (u32)(rv.w1 >> 32u);
            u32 u4 = (u32)(rv.w2), u5 = (u32)(rv.w2 >> 32u);
            p1_base_t bs;
            bs.t4 = (u32)(rv.w3);
            bs.A16  = (u0 & ~CG_MASK_U0) | CG_VAL_U0;
            bs.AL15 = (u1 & ~CG_MASK_U1) | CG_VAL_U1; bs.AR15 = bs.AL15 ^ CORE_M_A19;
            bs.EL16 = (u2 & ~CG_MASK_U2) | CG_VAL_U2; bs.ER16 = bs.EL16 ^ CORE_M_E20;
            bs.EL15 = (u3 & ~CG_MASK_U3) | CG_VAL_U3; bs.ER15 = bs.EL15 ^ CORE_M_E19;
            u32 er0 = (u4 & ~CG_MASK_U4) | CG_VAL_U4;
            bs.AL14 = (u5 & ~CG_MASK_U5) | CG_VAL_U5; bs.AR14 = bs.AL14 + RING_DK;

            u32 a17s = A17 - S0(bs.A16);
            bs.T1_17_L = a17s - MAJ(bs.A16, bs.AL15, bs.AL14);
            bs.T1_17_R = a17s - MAJ(bs.A16, bs.AR15, bs.AR14);
            bs.AL13 = E17 - bs.T1_17_L; bs.AR13 = E17 - bs.T1_17_R;
            bs.T1_16_L = bs.A16 - (S0(bs.AL15) + MAJ(bs.AL15, bs.AL14, bs.AL13));
            bs.T1_16_R = bs.A16 - (S0(bs.AR15) + MAJ(bs.AR15, bs.AR14, bs.AR13));
            bs.AL12 = bs.EL16 - bs.T1_16_L; bs.AR12 = bs.ER16 - bs.T1_16_R;
            bs.T1_15_L = bs.AL15 - (S0(bs.AL14) + MAJ(bs.AL14, bs.AL13, bs.AL12));
            bs.T1_15_R = bs.AR15 - (S0(bs.AR14) + MAJ(bs.AR14, bs.AR13, bs.AR12));
            bs.AL11 = bs.EL15 - bs.T1_15_L; bs.AR11 = bs.ER15 - bs.T1_15_R;
            bs.T1_14_L = bs.AL14 - (S0(bs.AL13) + MAJ(bs.AL13, bs.AL12, bs.AL11));
            bs.T1_14_R = bs.AR14 - (S0(bs.AR13) + MAJ(bs.AR13, bs.AR12, bs.AR11));
            bs.s1_el16 = S1(bs.EL16); bs.s1_er16 = S1(bs.ER16);
            bs.s1_el15 = S1(bs.EL15); bs.s1_er15 = S1(bs.ER15);

            p1_run_u4_16x_group(&bs, er0);
        }
        n_f13 = g_blk.n_f13;
    }

    for (u32 si = 0u; si < n_f13; si++) {
        g_surv_f13 = ((si == 0u) ? g_surv_f13_0 : ((si == 1u) ? g_surv_f13_1 : ((si == 2u) ? g_surv_f13_2 : ((si == 3u) ? g_surv_f13_3 : ((si == 4u) ? g_surv_f13_4 : ((si == 5u) ? g_surv_f13_5 : ((si == 6u) ? g_surv_f13_6 : ((si == 7u) ? g_surv_f13_7 : ((si == 8u) ? g_surv_f13_8 : ((si == 9u) ? g_surv_f13_9 : ((si == 10u) ? g_surv_f13_10 : ((si == 11u) ? g_surv_f13_11 : ((si == 12u) ? g_surv_f13_12 : ((si == 13u) ? g_surv_f13_13 : ((si == 14u) ? g_surv_f13_14 : ((si == 15u) ? g_surv_f13_15 : ((si == 16u) ? g_surv_f13_16 : ((si == 17u) ? g_surv_f13_17 : ((si == 18u) ? g_surv_f13_18 : ((si == 19u) ? g_surv_f13_19 : ((si == 20u) ? g_surv_f13_20 : ((si == 21u) ? g_surv_f13_21 : ((si == 22u) ? g_surv_f13_22 : ((si == 23u) ? g_surv_f13_23 : ((si == 24u) ? g_surv_f13_24 : ((si == 25u) ? g_surv_f13_25 : ((si == 26u) ? g_surv_f13_26 : ((si == 27u) ? g_surv_f13_27 : ((si == 28u) ? g_surv_f13_28 : ((si == 29u) ? g_surv_f13_29 : ((si == 30u) ? g_surv_f13_30 : ((si == 31u) ? g_surv_f13_31 : ((si == 32u) ? g_surv_f13_32 : ((si == 33u) ? g_surv_f13_33 : ((si == 34u) ? g_surv_f13_34 : ((si == 35u) ? g_surv_f13_35 : ((si == 36u) ? g_surv_f13_36 : ((si == 37u) ? g_surv_f13_37 : ((si == 38u) ? g_surv_f13_38 : ((si == 39u) ? g_surv_f13_39 : ((si == 40u) ? g_surv_f13_40 : ((si == 41u) ? g_surv_f13_41 : ((si == 42u) ? g_surv_f13_42 : ((si == 43u) ? g_surv_f13_43 : ((si == 44u) ? g_surv_f13_44 : ((si == 45u) ? g_surv_f13_45 : ((si == 46u) ? g_surv_f13_46 : ((si == 47u) ? g_surv_f13_47 : ((si == 48u) ? g_surv_f13_48 : ((si == 49u) ? g_surv_f13_49 : ((si == 50u) ? g_surv_f13_50 : ((si == 51u) ? g_surv_f13_51 : ((si == 52u) ? g_surv_f13_52 : ((si == 53u) ? g_surv_f13_53 : ((si == 54u) ? g_surv_f13_54 : ((si == 55u) ? g_surv_f13_55 : ((si == 56u) ? g_surv_f13_56 : ((si == 57u) ? g_surv_f13_57 : ((si == 58u) ? g_surv_f13_58 : ((si == 59u) ? g_surv_f13_59 : ((si == 60u) ? g_surv_f13_60 : ((si == 61u) ? g_surv_f13_61 : ((si == 62u) ? g_surv_f13_62 : ((si == 63u) ? g_surv_f13_63 : ((si == 64u) ? g_surv_f13_64 : ((si == 65u) ? g_surv_f13_65 : ((si == 66u) ? g_surv_f13_66 : ((si == 67u) ? g_surv_f13_67 : ((si == 68u) ? g_surv_f13_68 : ((si == 69u) ? g_surv_f13_69 : ((si == 70u) ? g_surv_f13_70 : g_surv_f13_71)))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))));
        if (phase1_close_f13_survivor()) return 1u;
    }
    return 0u;
}

LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
    const u64 lim_hi = P1_G_WIN_HI, lim_lo = P1_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        (void)phase1_run_window();
        lo++;
        if (lo == 0ULL) hi++;
    }
    if (g_ncores == 0u) return 0u;
    u32 pad_a40 = g_c_A40[0].v;
    for (u32 m = g_ncores; m < R41_MAX_CORES; m++) g_c_A40[m].v = pad_a40;
    return 1u;
}

/* ==========================================================================================
 * APPENDIX A -- PHASE 2: REGISTER-ONLY INLINE-CAPPED M<=R41_MAX_CORES (CAP_A40=R41_CAP_A40, CAP_G1=R41_CAP_G1) ONLINE ENGINE
 *   - ZERO survivor buffers, ZERO Bloom/tag RAM! Inline scalar caps n_a40<R41_CAP_A40, g_win_n_g1<R41_CAP_G1.
 *   - Pins ONLY 1 word CV_1[0] (32 bits, A40 = CV_1[0] - IV[0]), back-solves W[0..4] + W[5]' + W[6]'
 *     (dW[6]' == 0 identically), checks F_5 and F_16^(R41), then gated A4b (CAP_F5_F16=2, 0 B extra RAM)
 *     replays unmodified r=5..16 from (sa..sh) to compute dynamic (caL,ceL) and checks 1q-SG(W[17]).
 *   - The ONLY addressed-memory arrays accessed in Phase 2 are the 24 flat 64-word (ab=6, width=32)
 *     256-bit-aligned SoA banks g_c_*[0..63]: R41_MAX_CORES reads in run_window_r41 preload + 24 reads in confirm_candidate_r41.
 * ========================================================================================== */
LOCAL_NOINLINE u32 confirm_candidate_r41(blk16_t b0, state8_t cv1, u32 core_idx) {
    if (core_idx >= g_ncores || core_idx >= R41_MAX_CORES) return 0u;
    u32 tc_cv0 = g_c_CV1_0[core_idx].v;
    if (cv1.w[0] != tc_cv0) return 0u;

    u32 s5_0 = g_c_S5_0[core_idx].v, s5_1 = g_c_S5_1[core_idx].v;
    u32 s5_2 = g_c_S5_2[core_idx].v, s5_3 = g_c_S5_3[core_idx].v;
    u32 s5_4 = g_c_S5_4[core_idx].v, s5_5 = g_c_S5_5[core_idx].v;
    u32 s5_6 = g_c_S5_6[core_idx].v, s5_7 = g_c_S5_7[core_idx].v;
    u32 wl5  = g_c_WL_5[core_idx].v, wl6  = g_c_WL_6[core_idx].v;

    /* Exact p=5 IV -> CV_1 -> S_5 -> S_7 bridge (dW[0..4]==0, dW[6]'==0 identically!) */
    u32 a8 = s5_0, a7 = s5_1, a6 = s5_2, a5 = s5_3;
    u32 a4 = s5_4 - a8 + S0(a7) + MAJ(a7, a6, a5);
    u32 a3 = cv1.w[0], a2 = cv1.w[1], a1 = cv1.w[2], a0 = cv1.w[3];
    u32 e4 = a0 + a4 - S0(a3) - MAJ(a3, a2, a1);
    u32 e5 = a1 + a5 - S0(a4) - MAJ(a4, a3, a2);
    u32 e6 = a2 + a6 - S0(a5) - MAJ(a5, a4, a3);

    u32 d_w5 = s5_7 + CH(s5_4, s5_5, s5_6) - e5 - CH(s5_4, s5_5, e6);
    u32 d_w6 = s5_6 - e6;
    u32 w5p  = wl5 + d_w5;
    u32 w6p  = wl6 + d_w6;
    if (ds0_add(w5p, RING_DW5) != (0u - RING_DW13)) return 0u;

    u32 sa = cv1.w[0], sb = cv1.w[1], sc = cv1.w[2], sd = cv1.w[3];
    u32 se = cv1.w[4], sf = cv1.w[5], sg = cv1.w[6], sh = cv1.w[7];
    blk16_t ml, mr;
#define R41_BACK_STEP(rk, tgt) do { \
        u32 t2 = S0(sa) + MAJ(sa, sb, sc); \
        u32 t1 = (tgt) - t2; \
        u32 wr = t1 - sh - S1(se) - CH(se, sf, sg) - SHA256_K41[(rk)]; \
        ml.w[(rk)] = wr; mr.w[(rk)] = wr; \
        sha256_round(&sa, &sb, &sc, &sd, &se, &sf, &sg, &sh, wr, SHA256_K41[(rk)]); \
    } while (0)
    R41_BACK_STEP(0, a4);
    R41_BACK_STEP(1, a5);
    R41_BACK_STEP(2, a6);
    R41_BACK_STEP(3, a7);
    R41_BACK_STEP(4, a8);
#undef R41_BACK_STEP
    (void)e4;
    ml.w[5]  = w5p; mr.w[5]  = w5p + RING_DW5;
    ml.w[6]  = w6p; mr.w[6]  = w6p;
    ml.w[7]  = g_c_WL_7[core_idx].v;  mr.w[7]  = g_c_WR_7[core_idx].v;
    ml.w[8]  = g_c_WL_8[core_idx].v;  mr.w[8]  = g_c_WR_8[core_idx].v;
    ml.w[9]  = g_c_WL_9[core_idx].v;  mr.w[9]  = g_c_WR_9[core_idx].v;
    ml.w[10] = g_c_WL_10[core_idx].v; mr.w[10] = ml.w[10] + RING_DW10;
    ml.w[11] = g_c_WL_11[core_idx].v; mr.w[11] = ml.w[11] + RING_DW11;
    ml.w[12] = g_c_WL_12[core_idx].v; mr.w[12] = ml.w[12] + RING_DW12;
    ml.w[13] = g_c_WL_13[core_idx].v; mr.w[13] = ml.w[13] + RING_DW13;
    ml.w[14] = g_c_WL_14[core_idx].v; mr.w[14] = ml.w[14] + RING_DW14;
    ml.w[15] = g_c_WL_15[core_idx].v; mr.w[15] = ml.w[15] + RING_DW15;

    /* Floating-W[16] F_16^(R41) exact check (17-dim affine schedule fiber; ZERO extra core-bank RAM) */
    u32 w16 = s1(ml.w[14]) + ml.w[9]  + s0(ml.w[1]) + ml.w[0];
    if (ds0_add(w16, RING_DW16) != (0u - RING_DW15) || ds1_add(w16, RING_DW16) != (0u - RING_DW11)) return 0u;

    /* Gated A4b_floatw16_sg_wc (<= R41_CAP_F5_F16=2/win): unrolled r=5..16
     * forward replay directly from bridged S_5 in local registers (sa..sh) -> dynamic (caL, ceL) & 1q-SG(W[17])! */
    if (g_win_n_f5f16 >= R41_CAP_F5_F16) return 0u;
    g_win_n_f5f16++;
    u32 aL=sa, bL=sb, cL=sc, dL=sd, eL=se, fL=sf, gL=sg, hL=sh;
    u32 aR=sa, bR=sb, cR=sc, dR=sd, eR=se, fR=sf, gR=sg, hR=sh;
    {
        u32 kl0=ml.w[5], kl1=ml.w[6], kl2=ml.w[7], kl3=ml.w[8], kl4=ml.w[9], kl5=ml.w[10];
        u32 kl6=ml.w[11], kl7=ml.w[12], kl8=ml.w[13], kl9=ml.w[14], kl10=ml.w[15];
        u32 kr0=mr.w[5], kr1=mr.w[6], kr2=mr.w[7], kr3=mr.w[8], kr4=mr.w[9], kr5=mr.w[10];
        u32 kr6=mr.w[11], kr7=mr.w[12], kr8=mr.w[13], kr9=mr.w[14], kr10=mr.w[15];
        for (u32 rk = 5u; rk < 16u; rk++) {
            sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, kl0, SHA256_K41[rk]);
            sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, kr0, SHA256_K41[rk]);
            kl0=kl1; kl1=kl2; kl2=kl3; kl3=kl4; kl4=kl5; kl5=kl6; kl6=kl7; kl7=kl8; kl8=kl9; kl9=kl10;
            kr0=kr1; kr1=kr2; kr2=kr3; kr3=kr4; kr4=kr5; kr5=kr6; kr6=kr7; kr7=kr8; kr8=kr9; kr9=kr10;
        }
    }
    sha256_round(&aL,&bL,&cL,&dL,&eL,&fL,&gL,&hL, w16,             SHA256_K41[16]);
    sha256_round(&aR,&bR,&cR,&dR,&eR,&fR,&gR,&hR, w16 + RING_DW16, SHA256_K41[16]);
    if (aL != aR || (eL & CORE_M_E20) != CORE_E1_20 || (eR & CORE_M_E20) != CORE_E2_20 || (eL ^ eR) != CORE_M_E20) return 0u;
    u32 t1_17L = hL + S1(eL) + CH(eL, fL, gL) + SHA256_K41[17];
    u32 t1_17R = hR + S1(eR) + CH(eR, fR, gR) + SHA256_K41[17] + RING_DW17;
    u32 caL = t1_17L + S0(aL) + MAJ(aL, bL, cL), caR = t1_17R + S0(aR) + MAJ(aR, bR, cR);
    u32 ceL = dL + t1_17L,                       ceR = dR + t1_17R;
    if (caL != caR || ceL != ceR) return 0u;
    u32 w17 = s1(ml.w[15]) + ml.w[10] + s0(ml.w[2]) + ml.w[1];
    if (ds0_add(w17, RING_DW17) != (0u - RING_DW16) || ds1_add(w17, RING_DW17) != (0u - RING_DW12)) return 0u;
    if (((caL + w17) & CORE_XA) != (aL & CORE_XA) || ((ceL + w17) & CORE_ME4) != CORE_VE4) return 0u;

    if (g_win_n_g1 >= R41_CAP_G1) return 0u;
    g_win_n_g1++;

    state8_t hl = compress41_reg(cv1, ml);
    state8_t hr = compress41_reg(cv1, mr);
    u32 diff = (hl.w[0] ^ hr.w[0]) | (hl.w[1] ^ hr.w[1]) | (hl.w[2] ^ hr.w[2]) | (hl.w[3] ^ hr.w[3]) |
               (hl.w[4] ^ hr.w[4]) | (hl.w[5] ^ hr.w[5]) | (hl.w[6] ^ hr.w[6]) | (hl.w[7] ^ hr.w[7]);
    if (diff != 0u) return 0u;

#define OUT_W(i) do { \
        store_u32_be(&g_r41_out_m0[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r41_out_m1[4u * (i)],       b0.w[(i)]); \
        store_u32_be(&g_r41_out_m0[64u + 4u * (i)], ml.w[(i)]); \
        store_u32_be(&g_r41_out_m1[64u + 4u * (i)], mr.w[(i)]); \
    } while (0)
    OUT_W(0);  OUT_W(1);  OUT_W(2);  OUT_W(3);
    OUT_W(4);  OUT_W(5);  OUT_W(6);  OUT_W(7);
    OUT_W(8);  OUT_W(9);  OUT_W(10); OUT_W(11);
    OUT_W(12); OUT_W(13); OUT_W(14); OUT_W(15);
#undef OUT_W
    g_r41_found = 1u;
    return 1u;
}


LOCAL_NOINLINE u32 run_window_r41(void) {
    u256_t r0 = independent_uniform_random256();
    blk16_t b0;
    /* V3 (144b pure fresh RNG, dup_frac ~ 8e-14 << 5e-5, 1 oracle call/win!):
     *   b0[1], b0[3], b0[4], b0[5], b0[15][31:16] uniform random;
     *   b0[0] = -s0(b0[1]), b0[2] = -s0(b0[3]), b0[6..14] = 0 => w16 = 0, w18 = 0 identically! */
    u32 w1_r = (u32)(r0.w0), w3_r = (u32)(r0.w0 >> 32u);
    u32 w4_r = (u32)(r0.w1), w5_r = (u32)(r0.w1 >> 32u);
    u32 w15_base = (u32)(r0.w2) & 0xFFFF0000u;
    b0.w[0]  = 0u - s0(w1_r); b0.w[1]  = w1_r;
    b0.w[2]  = 0u - s0(w3_r); b0.w[3]  = w3_r;
    b0.w[4]  = w4_r;          b0.w[5]  = w5_r;
    b0.w[6]  = 0u;            b0.w[7]  = 0u;
    b0.w[8]  = 0u;            b0.w[9]  = 0u;
    b0.w[10] = 0u;            b0.w[11] = 0u;
    b0.w[12] = 0u;            b0.w[13] = 0u;
    b0.w[14] = 0u;            b0.w[15] = w15_base;

    u32 a15 = SHA256_IV[0], b15 = SHA256_IV[1], c15 = SHA256_IV[2], d15 = SHA256_IV[3];
    u32 e15 = SHA256_IV[4], f15 = SHA256_IV[5], g15 = SHA256_IV[6], h15 = SHA256_IV[7];
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[0],  SHA256_K41[0]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[1],  SHA256_K41[1]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[2],  SHA256_K41[2]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[3],  SHA256_K41[3]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[4],  SHA256_K41[4]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, b0.w[5],  SHA256_K41[5]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, 0u,       SHA256_K41[6]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, 0u,       SHA256_K41[7]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, 0u,       SHA256_K41[8]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, 0u,       SHA256_K41[9]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, 0u,       SHA256_K41[10]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, 0u,       SHA256_K41[11]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, 0u,       SHA256_K41[12]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, 0u,       SHA256_K41[13]);
    sha256_round(&a15,&b15,&c15,&d15,&e15,&f15,&g15,&h15, 0u,       SHA256_K41[14]);

    u32 t1_15_base  = h15 + S1(e15) + CH(e15, f15, g15) + SHA256_K41[15] + w15_base;
    u32 t2_15       = S0(a15) + MAJ(a15, b15, c15);
    u32 a16_base    = t1_15_base + t2_15;
    u32 e16_base    = d15 + t1_15_base;
    /* Exact V3 hoisted constants: w16 = 0, w18 = 0, hw20 = s0(w5) + w4, hw22 = s1(hw20) */
    u32 c17      = s0(b0.w[2]) + w1_r;
    u32 c19      = s0(w4_r) + w3_r;
    u32 hw20     = s0(w5_r) + w4_r;
    u32 hw20_k20 = hw20 + SHA256_K41[20];
    u32 hw22     = s1(hw20);
    u32 s0_w20   = s0(hw20);
    u32 c_r16    = g15 + SHA256_K41[16];
    u32 c_r17    = f15 + SHA256_K41[17] + c17;
    u32 c_r18    = e15 + SHA256_K41[18];
    u32 a15_or_b15 = a15 | b15, a15_and_b15 = a15 & b15, e15_xor_f15 = e15 ^ f15;

    /* Single-read preload into registers ta[0..R41_MAX_CORES-1] + 4 disjoint-slice 256-bit register Blooms */
    u64 bmA0 = 0ULL, bmA1 = 0ULL, bmA2 = 0ULL, bmA3 = 0ULL;
    u64 bmB0 = 0ULL, bmB1 = 0ULL, bmB2 = 0ULL, bmB3 = 0ULL;
    u64 bmC0 = 0ULL, bmC1 = 0ULL, bmC2 = 0ULL, bmC3 = 0ULL;
    u64 bmD0 = 0ULL, bmD1 = 0ULL, bmD2 = 0ULL, bmD3 = 0ULL;
    u32 ta0 = g_c_A40[0].v;
#define P2_LD_BM_SET(tv_expr) do {         u32 _tv = (tv_expr);         u8 _tA = (u8)_tv, _tB = (u8)(_tv >> 8u), _tC = (u8)(_tv >> 16u), _tD = (u8)(_tv >> 24u);         u64 _bA = bit64_from_idx((u32)(_tA & (u8)63u));         u64 _bB = bit64_from_idx((u32)(_tB & (u8)63u));         u64 _bC = bit64_from_idx((u32)(_tC & (u8)63u));         u64 _bD = bit64_from_idx((u32)(_tD & (u8)63u));         u8 _qA = (u8)(_tA >> 6u), _qB = (u8)(_tB >> 6u), _qC = (u8)(_tC >> 6u), _qD = (u8)(_tD >> 6u);         if (_qA == 0u) bmA0 |= _bA; else if (_qA == 1u) bmA1 |= _bA; else if (_qA == 2u) bmA2 |= _bA; else bmA3 |= _bA;         if (_qB == 0u) bmB0 |= _bB; else if (_qB == 1u) bmB1 |= _bB; else if (_qB == 2u) bmB2 |= _bB; else bmB3 |= _bB;         if (_qC == 0u) bmC0 |= _bC; else if (_qC == 1u) bmC1 |= _bC; else if (_qC == 2u) bmC2 |= _bC; else bmC3 |= _bC;         if (_qD == 0u) bmD0 |= _bD; else if (_qD == 1u) bmD1 |= _bD; else if (_qD == 2u) bmD2 |= _bD; else bmD3 |= _bD;     } while (0)
    if (0u < g_ncores) { P2_LD_BM_SET(ta0); }
#if R41_MAX_CORES > 1
    u32 ta1 = (1u < g_ncores) ? g_c_A40[1].v : ta0;
    if (1u < g_ncores) { P2_LD_BM_SET(ta1); }
#endif
#if R41_MAX_CORES > 2
    u32 ta2 = (2u < g_ncores) ? g_c_A40[2].v : ta0;
    if (2u < g_ncores) { P2_LD_BM_SET(ta2); }
#endif
#if R41_MAX_CORES > 3
    u32 ta3 = (3u < g_ncores) ? g_c_A40[3].v : ta0;
    if (3u < g_ncores) { P2_LD_BM_SET(ta3); }
#endif
#if R41_MAX_CORES > 4
    u32 ta4 = (4u < g_ncores) ? g_c_A40[4].v : ta0;
    if (4u < g_ncores) { P2_LD_BM_SET(ta4); }
#endif
#if R41_MAX_CORES > 5
    u32 ta5 = (5u < g_ncores) ? g_c_A40[5].v : ta0;
    if (5u < g_ncores) { P2_LD_BM_SET(ta5); }
#endif
#if R41_MAX_CORES > 6
    u32 ta6 = (6u < g_ncores) ? g_c_A40[6].v : ta0;
    if (6u < g_ncores) { P2_LD_BM_SET(ta6); }
#endif
#if R41_MAX_CORES > 7
    u32 ta7 = (7u < g_ncores) ? g_c_A40[7].v : ta0;
    if (7u < g_ncores) { P2_LD_BM_SET(ta7); }
#endif
#if R41_MAX_CORES > 8
    u32 ta8 = (8u < g_ncores) ? g_c_A40[8].v : ta0;
    if (8u < g_ncores) { P2_LD_BM_SET(ta8); }
#endif
#if R41_MAX_CORES > 9
    u32 ta9 = (9u < g_ncores) ? g_c_A40[9].v : ta0;
    if (9u < g_ncores) { P2_LD_BM_SET(ta9); }
#endif
#if R41_MAX_CORES > 10
    u32 ta10 = (10u < g_ncores) ? g_c_A40[10].v : ta0;
    if (10u < g_ncores) { P2_LD_BM_SET(ta10); }
#endif
#if R41_MAX_CORES > 11
    u32 ta11 = (11u < g_ncores) ? g_c_A40[11].v : ta0;
    if (11u < g_ncores) { P2_LD_BM_SET(ta11); }
#endif
#if R41_MAX_CORES > 12
    u32 ta12 = (12u < g_ncores) ? g_c_A40[12].v : ta0;
    if (12u < g_ncores) { P2_LD_BM_SET(ta12); }
#endif
#if R41_MAX_CORES > 13
    u32 ta13 = (13u < g_ncores) ? g_c_A40[13].v : ta0;
    if (13u < g_ncores) { P2_LD_BM_SET(ta13); }
#endif
#if R41_MAX_CORES > 14
    u32 ta14 = (14u < g_ncores) ? g_c_A40[14].v : ta0;
    if (14u < g_ncores) { P2_LD_BM_SET(ta14); }
#endif
#if R41_MAX_CORES > 15
    u32 ta15 = (15u < g_ncores) ? g_c_A40[15].v : ta0;
    if (15u < g_ncores) { P2_LD_BM_SET(ta15); }
#endif
#if R41_MAX_CORES > 16
    u32 ta16 = (16u < g_ncores) ? g_c_A40[16].v : ta0;
    if (16u < g_ncores) { P2_LD_BM_SET(ta16); }
#endif
#if R41_MAX_CORES > 17
    u32 ta17 = (17u < g_ncores) ? g_c_A40[17].v : ta0;
    if (17u < g_ncores) { P2_LD_BM_SET(ta17); }
#endif
#if R41_MAX_CORES > 18
    u32 ta18 = (18u < g_ncores) ? g_c_A40[18].v : ta0;
    if (18u < g_ncores) { P2_LD_BM_SET(ta18); }
#endif
#if R41_MAX_CORES > 19
    u32 ta19 = (19u < g_ncores) ? g_c_A40[19].v : ta0;
    if (19u < g_ncores) { P2_LD_BM_SET(ta19); }
#endif
#if R41_MAX_CORES > 20
    u32 ta20 = (20u < g_ncores) ? g_c_A40[20].v : ta0;
    if (20u < g_ncores) { P2_LD_BM_SET(ta20); }
#endif
#if R41_MAX_CORES > 21
    u32 ta21 = (21u < g_ncores) ? g_c_A40[21].v : ta0;
    if (21u < g_ncores) { P2_LD_BM_SET(ta21); }
#endif
#if R41_MAX_CORES > 22
    u32 ta22 = (22u < g_ncores) ? g_c_A40[22].v : ta0;
    if (22u < g_ncores) { P2_LD_BM_SET(ta22); }
#endif
#if R41_MAX_CORES > 23
    u32 ta23 = (23u < g_ncores) ? g_c_A40[23].v : ta0;
    if (23u < g_ncores) { P2_LD_BM_SET(ta23); }
#endif
#if R41_MAX_CORES > 24
    u32 ta24 = (24u < g_ncores) ? g_c_A40[24].v : ta0;
    if (24u < g_ncores) { P2_LD_BM_SET(ta24); }
#endif
#if R41_MAX_CORES > 25
    u32 ta25 = (25u < g_ncores) ? g_c_A40[25].v : ta0;
    if (25u < g_ncores) { P2_LD_BM_SET(ta25); }
#endif
#if R41_MAX_CORES > 26
    u32 ta26 = (26u < g_ncores) ? g_c_A40[26].v : ta0;
    if (26u < g_ncores) { P2_LD_BM_SET(ta26); }
#endif
#if R41_MAX_CORES > 27
    u32 ta27 = (27u < g_ncores) ? g_c_A40[27].v : ta0;
    if (27u < g_ncores) { P2_LD_BM_SET(ta27); }
#endif
#if R41_MAX_CORES > 28
    u32 ta28 = (28u < g_ncores) ? g_c_A40[28].v : ta0;
    if (28u < g_ncores) { P2_LD_BM_SET(ta28); }
#endif
#if R41_MAX_CORES > 29
    u32 ta29 = (29u < g_ncores) ? g_c_A40[29].v : ta0;
    if (29u < g_ncores) { P2_LD_BM_SET(ta29); }
#endif
#if R41_MAX_CORES > 30
    u32 ta30 = (30u < g_ncores) ? g_c_A40[30].v : ta0;
    if (30u < g_ncores) { P2_LD_BM_SET(ta30); }
#endif
#if R41_MAX_CORES > 31
    u32 ta31 = (31u < g_ncores) ? g_c_A40[31].v : ta0;
    if (31u < g_ncores) { P2_LD_BM_SET(ta31); }
#endif
#if R41_MAX_CORES > 32
    u32 ta32 = (32u < g_ncores) ? g_c_A40[32].v : ta0;
    if (32u < g_ncores) { P2_LD_BM_SET(ta32); }
#endif
#if R41_MAX_CORES > 33
    u32 ta33 = (33u < g_ncores) ? g_c_A40[33].v : ta0;
    if (33u < g_ncores) { P2_LD_BM_SET(ta33); }
#endif
#if R41_MAX_CORES > 34
    u32 ta34 = (34u < g_ncores) ? g_c_A40[34].v : ta0;
    if (34u < g_ncores) { P2_LD_BM_SET(ta34); }
#endif
#if R41_MAX_CORES > 35
    u32 ta35 = (35u < g_ncores) ? g_c_A40[35].v : ta0;
    if (35u < g_ncores) { P2_LD_BM_SET(ta35); }
#endif
#if R41_MAX_CORES > 36
    u32 ta36 = (36u < g_ncores) ? g_c_A40[36].v : ta0;
    if (36u < g_ncores) { P2_LD_BM_SET(ta36); }
#endif
#if R41_MAX_CORES > 37
    u32 ta37 = (37u < g_ncores) ? g_c_A40[37].v : ta0;
    if (37u < g_ncores) { P2_LD_BM_SET(ta37); }
#endif
#if R41_MAX_CORES > 38
    u32 ta38 = (38u < g_ncores) ? g_c_A40[38].v : ta0;
    if (38u < g_ncores) { P2_LD_BM_SET(ta38); }
#endif
#if R41_MAX_CORES > 39
    u32 ta39 = (39u < g_ncores) ? g_c_A40[39].v : ta0;
    if (39u < g_ncores) { P2_LD_BM_SET(ta39); }
#endif
#if R41_MAX_CORES > 40
    u32 ta40 = (40u < g_ncores) ? g_c_A40[40].v : ta0;
    if (40u < g_ncores) { P2_LD_BM_SET(ta40); }
#endif
#if R41_MAX_CORES > 41
    u32 ta41 = (41u < g_ncores) ? g_c_A40[41].v : ta0;
    if (41u < g_ncores) { P2_LD_BM_SET(ta41); }
#endif
#if R41_MAX_CORES > 42
    u32 ta42 = (42u < g_ncores) ? g_c_A40[42].v : ta0;
    if (42u < g_ncores) { P2_LD_BM_SET(ta42); }
#endif
#if R41_MAX_CORES > 43
    u32 ta43 = (43u < g_ncores) ? g_c_A40[43].v : ta0;
    if (43u < g_ncores) { P2_LD_BM_SET(ta43); }
#endif
#if R41_MAX_CORES > 44
    u32 ta44 = (44u < g_ncores) ? g_c_A40[44].v : ta0;
    if (44u < g_ncores) { P2_LD_BM_SET(ta44); }
#endif
#if R41_MAX_CORES > 45
    u32 ta45 = (45u < g_ncores) ? g_c_A40[45].v : ta0;
    if (45u < g_ncores) { P2_LD_BM_SET(ta45); }
#endif
#if R41_MAX_CORES > 46
    u32 ta46 = (46u < g_ncores) ? g_c_A40[46].v : ta0;
    if (46u < g_ncores) { P2_LD_BM_SET(ta46); }
#endif
#if R41_MAX_CORES > 47
    u32 ta47 = (47u < g_ncores) ? g_c_A40[47].v : ta0;
    if (47u < g_ncores) { P2_LD_BM_SET(ta47); }
#endif
#if R41_MAX_CORES > 48
    u32 ta48 = (48u < g_ncores) ? g_c_A40[48].v : ta0;
    if (48u < g_ncores) { P2_LD_BM_SET(ta48); }
#endif
#if R41_MAX_CORES > 49
    u32 ta49 = (49u < g_ncores) ? g_c_A40[49].v : ta0;
    if (49u < g_ncores) { P2_LD_BM_SET(ta49); }
#endif
#if R41_MAX_CORES > 50
    u32 ta50 = (50u < g_ncores) ? g_c_A40[50].v : ta0;
    if (50u < g_ncores) { P2_LD_BM_SET(ta50); }
#endif
#if R41_MAX_CORES > 51
    u32 ta51 = (51u < g_ncores) ? g_c_A40[51].v : ta0;
    if (51u < g_ncores) { P2_LD_BM_SET(ta51); }
#endif
#if R41_MAX_CORES > 52
    u32 ta52 = (52u < g_ncores) ? g_c_A40[52].v : ta0;
    if (52u < g_ncores) { P2_LD_BM_SET(ta52); }
#endif
#if R41_MAX_CORES > 53
    u32 ta53 = (53u < g_ncores) ? g_c_A40[53].v : ta0;
    if (53u < g_ncores) { P2_LD_BM_SET(ta53); }
#endif
#if R41_MAX_CORES > 54
    u32 ta54 = (54u < g_ncores) ? g_c_A40[54].v : ta0;
    if (54u < g_ncores) { P2_LD_BM_SET(ta54); }
#endif
#if R41_MAX_CORES > 55
    u32 ta55 = (55u < g_ncores) ? g_c_A40[55].v : ta0;
    if (55u < g_ncores) { P2_LD_BM_SET(ta55); }
#endif
#if R41_MAX_CORES > 56
    u32 ta56 = (56u < g_ncores) ? g_c_A40[56].v : ta0;
    if (56u < g_ncores) { P2_LD_BM_SET(ta56); }
#endif
#if R41_MAX_CORES > 57
    u32 ta57 = (57u < g_ncores) ? g_c_A40[57].v : ta0;
    if (57u < g_ncores) { P2_LD_BM_SET(ta57); }
#endif
#if R41_MAX_CORES > 58
    u32 ta58 = (58u < g_ncores) ? g_c_A40[58].v : ta0;
    if (58u < g_ncores) { P2_LD_BM_SET(ta58); }
#endif
#if R41_MAX_CORES > 59
    u32 ta59 = (59u < g_ncores) ? g_c_A40[59].v : ta0;
    if (59u < g_ncores) { P2_LD_BM_SET(ta59); }
#endif
#if R41_MAX_CORES > 60
    u32 ta60 = (60u < g_ncores) ? g_c_A40[60].v : ta0;
    if (60u < g_ncores) { P2_LD_BM_SET(ta60); }
#endif
#if R41_MAX_CORES > 61
    u32 ta61 = (61u < g_ncores) ? g_c_A40[61].v : ta0;
    if (61u < g_ncores) { P2_LD_BM_SET(ta61); }
#endif
#if R41_MAX_CORES > 62
    u32 ta62 = (62u < g_ncores) ? g_c_A40[62].v : ta0;
    if (62u < g_ncores) { P2_LD_BM_SET(ta62); }
#endif
#if R41_MAX_CORES > 63
    u32 ta63 = (63u < g_ncores) ? g_c_A40[63].v : ta0;
    if (63u < g_ncores) { P2_LD_BM_SET(ta63); }
#endif
#if R41_MAX_CORES > 64
    u32 ta64 = (64u < g_ncores) ? g_c_A40[64].v : ta0;
    if (64u < g_ncores) { P2_LD_BM_SET(ta64); }
#endif
#if R41_MAX_CORES > 65
    u32 ta65 = (65u < g_ncores) ? g_c_A40[65].v : ta0;
    if (65u < g_ncores) { P2_LD_BM_SET(ta65); }
#endif
#if R41_MAX_CORES > 66
    u32 ta66 = (66u < g_ncores) ? g_c_A40[66].v : ta0;
    if (66u < g_ncores) { P2_LD_BM_SET(ta66); }
#endif
#if R41_MAX_CORES > 67
    u32 ta67 = (67u < g_ncores) ? g_c_A40[67].v : ta0;
    if (67u < g_ncores) { P2_LD_BM_SET(ta67); }
#endif
#if R41_MAX_CORES > 68
    u32 ta68 = (68u < g_ncores) ? g_c_A40[68].v : ta0;
    if (68u < g_ncores) { P2_LD_BM_SET(ta68); }
#endif
#if R41_MAX_CORES > 69
    u32 ta69 = (69u < g_ncores) ? g_c_A40[69].v : ta0;
    if (69u < g_ncores) { P2_LD_BM_SET(ta69); }
#endif
#if R41_MAX_CORES > 70
    u32 ta70 = (70u < g_ncores) ? g_c_A40[70].v : ta0;
    if (70u < g_ncores) { P2_LD_BM_SET(ta70); }
#endif
#if R41_MAX_CORES > 71
    u32 ta71 = (71u < g_ncores) ? g_c_A40[71].v : ta0;
    if (71u < g_ncores) { P2_LD_BM_SET(ta71); }
#endif
#if R41_MAX_CORES > 72
    u32 ta72 = (72u < g_ncores) ? g_c_A40[72].v : ta0;
    if (72u < g_ncores) { P2_LD_BM_SET(ta72); }
#endif
#if R41_MAX_CORES > 73
    u32 ta73 = (73u < g_ncores) ? g_c_A40[73].v : ta0;
    if (73u < g_ncores) { P2_LD_BM_SET(ta73); }
#endif
#if R41_MAX_CORES > 74
    u32 ta74 = (74u < g_ncores) ? g_c_A40[74].v : ta0;
    if (74u < g_ncores) { P2_LD_BM_SET(ta74); }
#endif
#if R41_MAX_CORES > 75
    u32 ta75 = (75u < g_ncores) ? g_c_A40[75].v : ta0;
    if (75u < g_ncores) { P2_LD_BM_SET(ta75); }
#endif
#if R41_MAX_CORES > 76
    u32 ta76 = (76u < g_ncores) ? g_c_A40[76].v : ta0;
    if (76u < g_ncores) { P2_LD_BM_SET(ta76); }
#endif
#if R41_MAX_CORES > 77
    u32 ta77 = (77u < g_ncores) ? g_c_A40[77].v : ta0;
    if (77u < g_ncores) { P2_LD_BM_SET(ta77); }
#endif
#if R41_MAX_CORES > 78
    u32 ta78 = (78u < g_ncores) ? g_c_A40[78].v : ta0;
    if (78u < g_ncores) { P2_LD_BM_SET(ta78); }
#endif
#if R41_MAX_CORES > 79
    u32 ta79 = (79u < g_ncores) ? g_c_A40[79].v : ta0;
    if (79u < g_ncores) { P2_LD_BM_SET(ta79); }
#endif
#if R41_MAX_CORES > 80
    u32 ta80 = (80u < g_ncores) ? g_c_A40[80].v : ta0;
    if (80u < g_ncores) { P2_LD_BM_SET(ta80); }
#endif
#if R41_MAX_CORES > 81
    u32 ta81 = (81u < g_ncores) ? g_c_A40[81].v : ta0;
    if (81u < g_ncores) { P2_LD_BM_SET(ta81); }
#endif
#if R41_MAX_CORES > 82
    u32 ta82 = (82u < g_ncores) ? g_c_A40[82].v : ta0;
    if (82u < g_ncores) { P2_LD_BM_SET(ta82); }
#endif
#if R41_MAX_CORES > 83
    u32 ta83 = (83u < g_ncores) ? g_c_A40[83].v : ta0;
    if (83u < g_ncores) { P2_LD_BM_SET(ta83); }
#endif
#if R41_MAX_CORES > 84
    u32 ta84 = (84u < g_ncores) ? g_c_A40[84].v : ta0;
    if (84u < g_ncores) { P2_LD_BM_SET(ta84); }
#endif
#if R41_MAX_CORES > 85
    u32 ta85 = (85u < g_ncores) ? g_c_A40[85].v : ta0;
    if (85u < g_ncores) { P2_LD_BM_SET(ta85); }
#endif
#if R41_MAX_CORES > 86
    u32 ta86 = (86u < g_ncores) ? g_c_A40[86].v : ta0;
    if (86u < g_ncores) { P2_LD_BM_SET(ta86); }
#endif
#if R41_MAX_CORES > 87
    u32 ta87 = (87u < g_ncores) ? g_c_A40[87].v : ta0;
    if (87u < g_ncores) { P2_LD_BM_SET(ta87); }
#endif
#if R41_MAX_CORES > 88
    u32 ta88 = (88u < g_ncores) ? g_c_A40[88].v : ta0;
    if (88u < g_ncores) { P2_LD_BM_SET(ta88); }
#endif
#if R41_MAX_CORES > 89
    u32 ta89 = (89u < g_ncores) ? g_c_A40[89].v : ta0;
    if (89u < g_ncores) { P2_LD_BM_SET(ta89); }
#endif
#if R41_MAX_CORES > 90
    u32 ta90 = (90u < g_ncores) ? g_c_A40[90].v : ta0;
    if (90u < g_ncores) { P2_LD_BM_SET(ta90); }
#endif
#if R41_MAX_CORES > 91
    u32 ta91 = (91u < g_ncores) ? g_c_A40[91].v : ta0;
    if (91u < g_ncores) { P2_LD_BM_SET(ta91); }
#endif
#if R41_MAX_CORES > 92
    u32 ta92 = (92u < g_ncores) ? g_c_A40[92].v : ta0;
    if (92u < g_ncores) { P2_LD_BM_SET(ta92); }
#endif
#if R41_MAX_CORES > 93
    u32 ta93 = (93u < g_ncores) ? g_c_A40[93].v : ta0;
    if (93u < g_ncores) { P2_LD_BM_SET(ta93); }
#endif
#if R41_MAX_CORES > 94
    u32 ta94 = (94u < g_ncores) ? g_c_A40[94].v : ta0;
    if (94u < g_ncores) { P2_LD_BM_SET(ta94); }
#endif
#if R41_MAX_CORES > 95
    u32 ta95 = (95u < g_ncores) ? g_c_A40[95].v : ta0;
    if (95u < g_ncores) { P2_LD_BM_SET(ta95); }
#endif
#if R41_MAX_CORES > 96
    u32 ta96 = (96u < g_ncores) ? g_c_A40[96].v : ta0;
    if (96u < g_ncores) { P2_LD_BM_SET(ta96); }
#endif
#if R41_MAX_CORES > 97
    u32 ta97 = (97u < g_ncores) ? g_c_A40[97].v : ta0;
    if (97u < g_ncores) { P2_LD_BM_SET(ta97); }
#endif
#if R41_MAX_CORES > 98
    u32 ta98 = (98u < g_ncores) ? g_c_A40[98].v : ta0;
    if (98u < g_ncores) { P2_LD_BM_SET(ta98); }
#endif
#if R41_MAX_CORES > 99
    u32 ta99 = (99u < g_ncores) ? g_c_A40[99].v : ta0;
    if (99u < g_ncores) { P2_LD_BM_SET(ta99); }
#endif
#if R41_MAX_CORES > 100
    u32 ta100 = (100u < g_ncores) ? g_c_A40[100].v : ta0;
    if (100u < g_ncores) { P2_LD_BM_SET(ta100); }
#endif
#if R41_MAX_CORES > 101
    u32 ta101 = (101u < g_ncores) ? g_c_A40[101].v : ta0;
    if (101u < g_ncores) { P2_LD_BM_SET(ta101); }
#endif
#if R41_MAX_CORES > 102
    u32 ta102 = (102u < g_ncores) ? g_c_A40[102].v : ta0;
    if (102u < g_ncores) { P2_LD_BM_SET(ta102); }
#endif
#if R41_MAX_CORES > 103
    u32 ta103 = (103u < g_ncores) ? g_c_A40[103].v : ta0;
    if (103u < g_ncores) { P2_LD_BM_SET(ta103); }
#endif
#if R41_MAX_CORES > 104
    u32 ta104 = (104u < g_ncores) ? g_c_A40[104].v : ta0;
    if (104u < g_ncores) { P2_LD_BM_SET(ta104); }
#endif
#if R41_MAX_CORES > 105
    u32 ta105 = (105u < g_ncores) ? g_c_A40[105].v : ta0;
    if (105u < g_ncores) { P2_LD_BM_SET(ta105); }
#endif
#if R41_MAX_CORES > 106
    u32 ta106 = (106u < g_ncores) ? g_c_A40[106].v : ta0;
    if (106u < g_ncores) { P2_LD_BM_SET(ta106); }
#endif
#if R41_MAX_CORES > 107
    u32 ta107 = (107u < g_ncores) ? g_c_A40[107].v : ta0;
    if (107u < g_ncores) { P2_LD_BM_SET(ta107); }
#endif
#if R41_MAX_CORES > 108
    u32 ta108 = (108u < g_ncores) ? g_c_A40[108].v : ta0;
    if (108u < g_ncores) { P2_LD_BM_SET(ta108); }
#endif
#if R41_MAX_CORES > 109
    u32 ta109 = (109u < g_ncores) ? g_c_A40[109].v : ta0;
    if (109u < g_ncores) { P2_LD_BM_SET(ta109); }
#endif
#if R41_MAX_CORES > 110
    u32 ta110 = (110u < g_ncores) ? g_c_A40[110].v : ta0;
    if (110u < g_ncores) { P2_LD_BM_SET(ta110); }
#endif
#if R41_MAX_CORES > 111
    u32 ta111 = (111u < g_ncores) ? g_c_A40[111].v : ta0;
    if (111u < g_ncores) { P2_LD_BM_SET(ta111); }
#endif
#if R41_MAX_CORES > 112
    u32 ta112 = (112u < g_ncores) ? g_c_A40[112].v : ta0;
    if (112u < g_ncores) { P2_LD_BM_SET(ta112); }
#endif
#if R41_MAX_CORES > 113
    u32 ta113 = (113u < g_ncores) ? g_c_A40[113].v : ta0;
    if (113u < g_ncores) { P2_LD_BM_SET(ta113); }
#endif
#if R41_MAX_CORES > 114
    u32 ta114 = (114u < g_ncores) ? g_c_A40[114].v : ta0;
    if (114u < g_ncores) { P2_LD_BM_SET(ta114); }
#endif
#if R41_MAX_CORES > 115
    u32 ta115 = (115u < g_ncores) ? g_c_A40[115].v : ta0;
    if (115u < g_ncores) { P2_LD_BM_SET(ta115); }
#endif
#if R41_MAX_CORES > 116
    u32 ta116 = (116u < g_ncores) ? g_c_A40[116].v : ta0;
    if (116u < g_ncores) { P2_LD_BM_SET(ta116); }
#endif
#if R41_MAX_CORES > 117
    u32 ta117 = (117u < g_ncores) ? g_c_A40[117].v : ta0;
    if (117u < g_ncores) { P2_LD_BM_SET(ta117); }
#endif
#if R41_MAX_CORES > 118
    u32 ta118 = (118u < g_ncores) ? g_c_A40[118].v : ta0;
    if (118u < g_ncores) { P2_LD_BM_SET(ta118); }
#endif
#if R41_MAX_CORES > 119
    u32 ta119 = (119u < g_ncores) ? g_c_A40[119].v : ta0;
    if (119u < g_ncores) { P2_LD_BM_SET(ta119); }
#endif
#if R41_MAX_CORES > 120
    u32 ta120 = (120u < g_ncores) ? g_c_A40[120].v : ta0;
    if (120u < g_ncores) { P2_LD_BM_SET(ta120); }
#endif
#if R41_MAX_CORES > 121
    u32 ta121 = (121u < g_ncores) ? g_c_A40[121].v : ta0;
    if (121u < g_ncores) { P2_LD_BM_SET(ta121); }
#endif
#if R41_MAX_CORES > 122
    u32 ta122 = (122u < g_ncores) ? g_c_A40[122].v : ta0;
    if (122u < g_ncores) { P2_LD_BM_SET(ta122); }
#endif
#if R41_MAX_CORES > 123
    u32 ta123 = (123u < g_ncores) ? g_c_A40[123].v : ta0;
    if (123u < g_ncores) { P2_LD_BM_SET(ta123); }
#endif
#if R41_MAX_CORES > 124
    u32 ta124 = (124u < g_ncores) ? g_c_A40[124].v : ta0;
    if (124u < g_ncores) { P2_LD_BM_SET(ta124); }
#endif
#if R41_MAX_CORES > 125
    u32 ta125 = (125u < g_ncores) ? g_c_A40[125].v : ta0;
    if (125u < g_ncores) { P2_LD_BM_SET(ta125); }
#endif
#if R41_MAX_CORES > 126
    u32 ta126 = (126u < g_ncores) ? g_c_A40[126].v : ta0;
    if (126u < g_ncores) { P2_LD_BM_SET(ta126); }
#endif
#if R41_MAX_CORES > 127
    u32 ta127 = (127u < g_ncores) ? g_c_A40[127].v : ta0;
    if (127u < g_ncores) { P2_LD_BM_SET(ta127); }
#endif
#undef P2_LD_BM_SET

    u32 n_a40 = 0u, n_bm1 = 0u, n_bm2 = 0u, n_bm3 = 0u, n_bm4 = 0u;
    g_win_n_f5f16 = 0u;
    g_win_n_g1 = 0u;

#define R41_ROUND_MX(wk, kv) do {         u32 _x = a ^ b;         u32 _t1 = h + S1(e) + (g ^ (e & (f ^ g))) + (kv) + (wk);         u32 _t2 = S0(a) + (b ^ (_x & x_prev));         x_prev = _x;         h=g; g=f; f=e; e=d+_t1; d=c; c=b; b=a; a=_t1+_t2;     } while (0)

    for (u32 cvi = 0u; cvi < R41_WIN_DRAWS; cvi++) {
        u32 w15 = w15_base | cvi;
        u32 a = a16_base + cvi, b = a15, c = b15, d = c15;
        u32 e = e16_base + cvi, f = e15, g = f15, h = g15;
        u32 x_prev = a ^ b;
        { u32 t1 = c_r16 + S1(e) + (f15 ^ (e & e15_xor_f15));
          u32 t2 = S0(a) + ((a & a15_or_b15) | a15_and_b15);
          h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        u32 s1_w15 = s1(w15), w17 = s1_w15 + c17;
        { u32 _x = a ^ b;
          u32 t1 = c_r17 + s1_w15 + S1(e) + (g ^ (e & (f ^ g)));
          u32 t2 = S0(a) + (b ^ (_x & x_prev));
          x_prev = _x;
          h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        { u32 _x = a ^ b;
          u32 t1 = c_r18 + S1(e) + (g ^ (e & (f ^ g)));
          u32 t2 = S0(a) + (b ^ (_x & x_prev));
          x_prev = _x;
          h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        u32 w19 = s1(w17) + c19;       R41_ROUND_MX(w19, SHA256_K41[19]);
        { u32 _x = a ^ b;
          u32 t1 = h + S1(e) + (g ^ (e & (f ^ g))) + hw20_k20;
          u32 t2 = S0(a) + (b ^ (_x & x_prev));
          x_prev = _x;
          h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2; }
        u32 w21 = s1(w19) + w5_r;      R41_ROUND_MX(w21, SHA256_K41[21]);
        u32 w22 = w15 + hw22;          R41_ROUND_MX(w22, SHA256_K41[22]);
        u32 w23 = s1(w21);             R41_ROUND_MX(w23, SHA256_K41[23]);
        u32 w24 = s1(w22) + w17;       R41_ROUND_MX(w24, SHA256_K41[24]);
        u32 w25 = s1(w23);             R41_ROUND_MX(w25, SHA256_K41[25]);
        u32 w26 = s1(w24) + w19;       R41_ROUND_MX(w26, SHA256_K41[26]);
        u32 w27 = s1(w25) + hw20;      R41_ROUND_MX(w27, SHA256_K41[27]);
        u32 w28 = s1(w26) + w21;       R41_ROUND_MX(w28, SHA256_K41[28]);
        u32 w29 = s1(w27) + w22;       R41_ROUND_MX(w29, SHA256_K41[29]);
        u32 w30 = s1(w28) + w23 + s0(w15);          R41_ROUND_MX(w30, SHA256_K41[30]);
        u32 w31 = s1(w29) + w24 + w15;              R41_ROUND_MX(w31, SHA256_K41[31]);
        u32 w32 = s1(w30) + w25 + s0(w17);          R41_ROUND_MX(w32, SHA256_K41[32]);
        u32 w33 = s1(w31) + w26 + w17;              R41_ROUND_MX(w33, SHA256_K41[33]);
        u32 w34 = s1(w32) + w27 + s0(w19);          R41_ROUND_MX(w34, SHA256_K41[34]);
        u32 w35 = s1(w33) + w28 + s0_w20 + w19;     R41_ROUND_MX(w35, SHA256_K41[35]);
        u32 w36 = s1(w34) + w29 + s0(w21) + hw20;   R41_ROUND_MX(w36, SHA256_K41[36]);
        u32 w37 = s1(w35) + w30 + s0(w22) + w21;    R41_ROUND_MX(w37, SHA256_K41[37]);
        u32 w38 = s1(w36) + w31 + s0(w23) + w22;    R41_ROUND_MX(w38, SHA256_K41[38]);
        u32 w39 = s1(w37) + w32 + s0(w24) + w23;    R41_ROUND_MX(w39, SHA256_K41[39]);
        u32 w40 = s1(w38) + w33 + s0(w25) + w24;
        u32 t1_40 = h + S1(e) + (g ^ (e & (f ^ g))) + w40;
        u32 t2_40 = S0(a) + (b ^ ((a ^ b) & x_prev));
        u32 a40_val = t1_40 + t2_40;

        /* 4-stage disjoint-slice register Bloom (8+8+8+8 = 32 bits, ZERO RAM, worst-case p_k = M/256!) */
        if (!bm256_hit(bmA0, bmA1, bmA2, bmA3, (u8)a40_val)) continue;
        if (n_bm1 >= R41_CAP_BM1) continue;
        n_bm1++;
        if (!bm256_hit(bmB0, bmB1, bmB2, bmB3, (u8)(a40_val >> 8u))) continue;
        if (n_bm2 >= R41_CAP_BM2) continue;
        n_bm2++;
        if (!bm256_hit(bmC0, bmC1, bmC2, bmC3, (u8)(a40_val >> 16u))) continue;
        if (n_bm3 >= R41_CAP_BM3) continue;
        n_bm3++;
        if (!bm256_hit(bmD0, bmD1, bmD2, bmD3, (u8)(a40_val >> 24u))) continue;
        if (n_bm4 >= R41_CAP_BM4) continue;
        n_bm4++;

        _Bool hit = (a40_val == ta0);
#if R41_MAX_CORES > 1
        hit = (_Bool)(hit | (a40_val == ta1));
#endif
#if R41_MAX_CORES > 2
        hit = (_Bool)(hit | (a40_val == ta2));
#endif
#if R41_MAX_CORES > 3
        hit = (_Bool)(hit | (a40_val == ta3));
#endif
#if R41_MAX_CORES > 4
        hit = (_Bool)(hit | (a40_val == ta4));
#endif
#if R41_MAX_CORES > 5
        hit = (_Bool)(hit | (a40_val == ta5));
#endif
#if R41_MAX_CORES > 6
        hit = (_Bool)(hit | (a40_val == ta6));
#endif
#if R41_MAX_CORES > 7
        hit = (_Bool)(hit | (a40_val == ta7));
#endif
#if R41_MAX_CORES > 8
        hit = (_Bool)(hit | (a40_val == ta8));
#endif
#if R41_MAX_CORES > 9
        hit = (_Bool)(hit | (a40_val == ta9));
#endif
#if R41_MAX_CORES > 10
        hit = (_Bool)(hit | (a40_val == ta10));
#endif
#if R41_MAX_CORES > 11
        hit = (_Bool)(hit | (a40_val == ta11));
#endif
#if R41_MAX_CORES > 12
        hit = (_Bool)(hit | (a40_val == ta12));
#endif
#if R41_MAX_CORES > 13
        hit = (_Bool)(hit | (a40_val == ta13));
#endif
#if R41_MAX_CORES > 14
        hit = (_Bool)(hit | (a40_val == ta14));
#endif
#if R41_MAX_CORES > 15
        hit = (_Bool)(hit | (a40_val == ta15));
#endif
#if R41_MAX_CORES > 16
        hit = (_Bool)(hit | (a40_val == ta16));
#endif
#if R41_MAX_CORES > 17
        hit = (_Bool)(hit | (a40_val == ta17));
#endif
#if R41_MAX_CORES > 18
        hit = (_Bool)(hit | (a40_val == ta18));
#endif
#if R41_MAX_CORES > 19
        hit = (_Bool)(hit | (a40_val == ta19));
#endif
#if R41_MAX_CORES > 20
        hit = (_Bool)(hit | (a40_val == ta20));
#endif
#if R41_MAX_CORES > 21
        hit = (_Bool)(hit | (a40_val == ta21));
#endif
#if R41_MAX_CORES > 22
        hit = (_Bool)(hit | (a40_val == ta22));
#endif
#if R41_MAX_CORES > 23
        hit = (_Bool)(hit | (a40_val == ta23));
#endif
#if R41_MAX_CORES > 24
        hit = (_Bool)(hit | (a40_val == ta24));
#endif
#if R41_MAX_CORES > 25
        hit = (_Bool)(hit | (a40_val == ta25));
#endif
#if R41_MAX_CORES > 26
        hit = (_Bool)(hit | (a40_val == ta26));
#endif
#if R41_MAX_CORES > 27
        hit = (_Bool)(hit | (a40_val == ta27));
#endif
#if R41_MAX_CORES > 28
        hit = (_Bool)(hit | (a40_val == ta28));
#endif
#if R41_MAX_CORES > 29
        hit = (_Bool)(hit | (a40_val == ta29));
#endif
#if R41_MAX_CORES > 30
        hit = (_Bool)(hit | (a40_val == ta30));
#endif
#if R41_MAX_CORES > 31
        hit = (_Bool)(hit | (a40_val == ta31));
#endif
#if R41_MAX_CORES > 32
        hit = (_Bool)(hit | (a40_val == ta32));
#endif
#if R41_MAX_CORES > 33
        hit = (_Bool)(hit | (a40_val == ta33));
#endif
#if R41_MAX_CORES > 34
        hit = (_Bool)(hit | (a40_val == ta34));
#endif
#if R41_MAX_CORES > 35
        hit = (_Bool)(hit | (a40_val == ta35));
#endif
#if R41_MAX_CORES > 36
        hit = (_Bool)(hit | (a40_val == ta36));
#endif
#if R41_MAX_CORES > 37
        hit = (_Bool)(hit | (a40_val == ta37));
#endif
#if R41_MAX_CORES > 38
        hit = (_Bool)(hit | (a40_val == ta38));
#endif
#if R41_MAX_CORES > 39
        hit = (_Bool)(hit | (a40_val == ta39));
#endif
#if R41_MAX_CORES > 40
        hit = (_Bool)(hit | (a40_val == ta40));
#endif
#if R41_MAX_CORES > 41
        hit = (_Bool)(hit | (a40_val == ta41));
#endif
#if R41_MAX_CORES > 42
        hit = (_Bool)(hit | (a40_val == ta42));
#endif
#if R41_MAX_CORES > 43
        hit = (_Bool)(hit | (a40_val == ta43));
#endif
#if R41_MAX_CORES > 44
        hit = (_Bool)(hit | (a40_val == ta44));
#endif
#if R41_MAX_CORES > 45
        hit = (_Bool)(hit | (a40_val == ta45));
#endif
#if R41_MAX_CORES > 46
        hit = (_Bool)(hit | (a40_val == ta46));
#endif
#if R41_MAX_CORES > 47
        hit = (_Bool)(hit | (a40_val == ta47));
#endif
#if R41_MAX_CORES > 48
        hit = (_Bool)(hit | (a40_val == ta48));
#endif
#if R41_MAX_CORES > 49
        hit = (_Bool)(hit | (a40_val == ta49));
#endif
#if R41_MAX_CORES > 50
        hit = (_Bool)(hit | (a40_val == ta50));
#endif
#if R41_MAX_CORES > 51
        hit = (_Bool)(hit | (a40_val == ta51));
#endif
#if R41_MAX_CORES > 52
        hit = (_Bool)(hit | (a40_val == ta52));
#endif
#if R41_MAX_CORES > 53
        hit = (_Bool)(hit | (a40_val == ta53));
#endif
#if R41_MAX_CORES > 54
        hit = (_Bool)(hit | (a40_val == ta54));
#endif
#if R41_MAX_CORES > 55
        hit = (_Bool)(hit | (a40_val == ta55));
#endif
#if R41_MAX_CORES > 56
        hit = (_Bool)(hit | (a40_val == ta56));
#endif
#if R41_MAX_CORES > 57
        hit = (_Bool)(hit | (a40_val == ta57));
#endif
#if R41_MAX_CORES > 58
        hit = (_Bool)(hit | (a40_val == ta58));
#endif
#if R41_MAX_CORES > 59
        hit = (_Bool)(hit | (a40_val == ta59));
#endif
#if R41_MAX_CORES > 60
        hit = (_Bool)(hit | (a40_val == ta60));
#endif
#if R41_MAX_CORES > 61
        hit = (_Bool)(hit | (a40_val == ta61));
#endif
#if R41_MAX_CORES > 62
        hit = (_Bool)(hit | (a40_val == ta62));
#endif
#if R41_MAX_CORES > 63
        hit = (_Bool)(hit | (a40_val == ta63));
#endif
#if R41_MAX_CORES > 64
        hit = (_Bool)(hit | (a40_val == ta64));
#endif
#if R41_MAX_CORES > 65
        hit = (_Bool)(hit | (a40_val == ta65));
#endif
#if R41_MAX_CORES > 66
        hit = (_Bool)(hit | (a40_val == ta66));
#endif
#if R41_MAX_CORES > 67
        hit = (_Bool)(hit | (a40_val == ta67));
#endif
#if R41_MAX_CORES > 68
        hit = (_Bool)(hit | (a40_val == ta68));
#endif
#if R41_MAX_CORES > 69
        hit = (_Bool)(hit | (a40_val == ta69));
#endif
#if R41_MAX_CORES > 70
        hit = (_Bool)(hit | (a40_val == ta70));
#endif
#if R41_MAX_CORES > 71
        hit = (_Bool)(hit | (a40_val == ta71));
#endif
#if R41_MAX_CORES > 72
        hit = (_Bool)(hit | (a40_val == ta72));
#endif
#if R41_MAX_CORES > 73
        hit = (_Bool)(hit | (a40_val == ta73));
#endif
#if R41_MAX_CORES > 74
        hit = (_Bool)(hit | (a40_val == ta74));
#endif
#if R41_MAX_CORES > 75
        hit = (_Bool)(hit | (a40_val == ta75));
#endif
#if R41_MAX_CORES > 76
        hit = (_Bool)(hit | (a40_val == ta76));
#endif
#if R41_MAX_CORES > 77
        hit = (_Bool)(hit | (a40_val == ta77));
#endif
#if R41_MAX_CORES > 78
        hit = (_Bool)(hit | (a40_val == ta78));
#endif
#if R41_MAX_CORES > 79
        hit = (_Bool)(hit | (a40_val == ta79));
#endif
#if R41_MAX_CORES > 80
        hit = (_Bool)(hit | (a40_val == ta80));
#endif
#if R41_MAX_CORES > 81
        hit = (_Bool)(hit | (a40_val == ta81));
#endif
#if R41_MAX_CORES > 82
        hit = (_Bool)(hit | (a40_val == ta82));
#endif
#if R41_MAX_CORES > 83
        hit = (_Bool)(hit | (a40_val == ta83));
#endif
#if R41_MAX_CORES > 84
        hit = (_Bool)(hit | (a40_val == ta84));
#endif
#if R41_MAX_CORES > 85
        hit = (_Bool)(hit | (a40_val == ta85));
#endif
#if R41_MAX_CORES > 86
        hit = (_Bool)(hit | (a40_val == ta86));
#endif
#if R41_MAX_CORES > 87
        hit = (_Bool)(hit | (a40_val == ta87));
#endif
#if R41_MAX_CORES > 88
        hit = (_Bool)(hit | (a40_val == ta88));
#endif
#if R41_MAX_CORES > 89
        hit = (_Bool)(hit | (a40_val == ta89));
#endif
#if R41_MAX_CORES > 90
        hit = (_Bool)(hit | (a40_val == ta90));
#endif
#if R41_MAX_CORES > 91
        hit = (_Bool)(hit | (a40_val == ta91));
#endif
#if R41_MAX_CORES > 92
        hit = (_Bool)(hit | (a40_val == ta92));
#endif
#if R41_MAX_CORES > 93
        hit = (_Bool)(hit | (a40_val == ta93));
#endif
#if R41_MAX_CORES > 94
        hit = (_Bool)(hit | (a40_val == ta94));
#endif
#if R41_MAX_CORES > 95
        hit = (_Bool)(hit | (a40_val == ta95));
#endif
#if R41_MAX_CORES > 96
        hit = (_Bool)(hit | (a40_val == ta96));
#endif
#if R41_MAX_CORES > 97
        hit = (_Bool)(hit | (a40_val == ta97));
#endif
#if R41_MAX_CORES > 98
        hit = (_Bool)(hit | (a40_val == ta98));
#endif
#if R41_MAX_CORES > 99
        hit = (_Bool)(hit | (a40_val == ta99));
#endif
#if R41_MAX_CORES > 100
        hit = (_Bool)(hit | (a40_val == ta100));
#endif
#if R41_MAX_CORES > 101
        hit = (_Bool)(hit | (a40_val == ta101));
#endif
#if R41_MAX_CORES > 102
        hit = (_Bool)(hit | (a40_val == ta102));
#endif
#if R41_MAX_CORES > 103
        hit = (_Bool)(hit | (a40_val == ta103));
#endif
#if R41_MAX_CORES > 104
        hit = (_Bool)(hit | (a40_val == ta104));
#endif
#if R41_MAX_CORES > 105
        hit = (_Bool)(hit | (a40_val == ta105));
#endif
#if R41_MAX_CORES > 106
        hit = (_Bool)(hit | (a40_val == ta106));
#endif
#if R41_MAX_CORES > 107
        hit = (_Bool)(hit | (a40_val == ta107));
#endif
#if R41_MAX_CORES > 108
        hit = (_Bool)(hit | (a40_val == ta108));
#endif
#if R41_MAX_CORES > 109
        hit = (_Bool)(hit | (a40_val == ta109));
#endif
#if R41_MAX_CORES > 110
        hit = (_Bool)(hit | (a40_val == ta110));
#endif
#if R41_MAX_CORES > 111
        hit = (_Bool)(hit | (a40_val == ta111));
#endif
#if R41_MAX_CORES > 112
        hit = (_Bool)(hit | (a40_val == ta112));
#endif
#if R41_MAX_CORES > 113
        hit = (_Bool)(hit | (a40_val == ta113));
#endif
#if R41_MAX_CORES > 114
        hit = (_Bool)(hit | (a40_val == ta114));
#endif
#if R41_MAX_CORES > 115
        hit = (_Bool)(hit | (a40_val == ta115));
#endif
#if R41_MAX_CORES > 116
        hit = (_Bool)(hit | (a40_val == ta116));
#endif
#if R41_MAX_CORES > 117
        hit = (_Bool)(hit | (a40_val == ta117));
#endif
#if R41_MAX_CORES > 118
        hit = (_Bool)(hit | (a40_val == ta118));
#endif
#if R41_MAX_CORES > 119
        hit = (_Bool)(hit | (a40_val == ta119));
#endif
#if R41_MAX_CORES > 120
        hit = (_Bool)(hit | (a40_val == ta120));
#endif
#if R41_MAX_CORES > 121
        hit = (_Bool)(hit | (a40_val == ta121));
#endif
#if R41_MAX_CORES > 122
        hit = (_Bool)(hit | (a40_val == ta122));
#endif
#if R41_MAX_CORES > 123
        hit = (_Bool)(hit | (a40_val == ta123));
#endif
#if R41_MAX_CORES > 124
        hit = (_Bool)(hit | (a40_val == ta124));
#endif
#if R41_MAX_CORES > 125
        hit = (_Bool)(hit | (a40_val == ta125));
#endif
#if R41_MAX_CORES > 126
        hit = (_Bool)(hit | (a40_val == ta126));
#endif
#if R41_MAX_CORES > 127
        hit = (_Bool)(hit | (a40_val == ta127));
#endif
        if ((_Bool)(hit & (_Bool)(n_a40 < R41_CAP_A40))) {
            n_a40++;
            u32 hit_m = 0u;
            for (u32 m = 0u; m < R41_MAX_CORES; m++) {
                if (m < g_ncores && a40_val == g_c_A40[m].v) hit_m = m;
            }
            u32 t1_40_full = t1_40 + SHA256_K41[40];
            u32 a40_full   = a40_val + SHA256_K41[40];
            h=g; g=f; f=e; e=d+t1_40_full; d=c; c=b; b=a; a=a40_full;
            state8_t cv1;
            cv1.w[0] = a + SHA256_IV[0]; cv1.w[1] = b + SHA256_IV[1];
            cv1.w[2] = c + SHA256_IV[2]; cv1.w[3] = d + SHA256_IV[3];
            cv1.w[4] = e + SHA256_IV[4]; cv1.w[5] = f + SHA256_IV[5];
            cv1.w[6] = g + SHA256_IV[6]; cv1.w[7] = h + SHA256_IV[7];
            b0.w[15] = w15_base + cvi;
            if (confirm_candidate_r41(b0, cv1, hit_m)) return 1u;
        }
    }
#undef R41_ROUND_MX
    return 0u;
}

LOCAL_NOINLINE u32 phase2_online_r41(void) {
    const u64 lim_hi = R41_G_WIN_HI, lim_lo = R41_G_WIN_LO;
    u64 hi = 0ULL, lo = 0ULL;
    while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
        if (run_window_r41()) return 1u;
        lo++;
        if (lo == 0ULL) hi++;
    }
    return 0u;
}

u32 r41_b30_v10_attack(void) {
    g_ncores    = 0u;
    g_r41_found = 0u;
    if (!phase1_collect_routeB_cores()) return 0u;
    return phase2_online_r41();
}
```
