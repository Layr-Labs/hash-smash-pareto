# SHA-256 `R=40` `K86_128x512` `v3.1` (`B5_K20`, `C=32`, `M=59,904`, `Q=112`, `WD=784`, `K=12/12`, `WIN_P1=2^39`, Per-Chunk EF, `1,152`-Core Panel, `mem=20`)

## Summary & Security Domain
- **Claimed bound (`collision-gates-v3`, `D_40=60998`, `N_40=69058`):** `B_total = 1189851252426434178137676129859457387`, **`time_log2 = 103.943718324296`** (`-0.047438 b` vs `v2` `103.991156`, `-0.854082 b` vs `K86 v1` `104.797801`, `-5.018452 b` vs `f88b8365` `108.962171`), `preprocessing_log2 = 102.085613188480`, `P2_log2 = 103.478102040828`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39`.
- **Two-block ordinary collision:** Distinct 128-byte messages `B_0||M_L` and `B_0||M_R` + FIPS `PAD3` (`len=1024b`), equal 40-round SHA-256 digests from standard IV with Davies-Meyer feed-forward over uniform 256-bit coins (`g_coin0..g_coin7`). Phase-1 uses ChaCha20-CTR + `B=1` `128b` Kreyvium (`c3=0`, all 128 `(p, m4)` cube points satisfy `(w14 & 0x1FFu) == 0x1EAu`); Phase-2 uses counter-distinct `B_0` (`96`-bit counter space, strict `b0.w[14]=0x80000000u` giving `(w14 & 0x1FFu) == 0x000u != 0x1EAu`).
- **Build flag & geometry:** `r40_v3_k86_c32_dc.c` compiled verbatim with `-DR40_V3_PSUCC_MODE=2u` (`R40_G_MACRO_LO=0x00000596C4840565ULL`, `N_P2_SUP=6`, `P1_G_WIN_LO=0x0D39F057D0A49780ULL`, `N_P1_SUP=54176`, `R40_V3_USE_LFSR15=1u`, `R40_V3_USE_P1_11INL=0u`, `R40_V3_PEEL=3u`, `C=32`, `M=59,904`, `MC=1,872`, `B=16,384`, `Q=112`, `WD=784`, `P=2,048`, `K_SORT=K_MRG=12`, `WIN_P1=2^39`, `60b win_lo`, `g_pay_whi[52416]`, per-chunk `l=16` EF `g_ef_u.ch[32][528]` with `S=2,350`). `8/8` `MODE=3` `P2` helpers are `ALWAYS_INLINE`.
- **Freestanding ELF `mem=20` envelope (`nm -u` EMPTY, `0` warnings):** `-Os`: `text=106,015 B, data=8 B, bss=921,960 B, dec=1,027,983 B, stack=6,864 B, PEAK_RAM=1,035,871 B` (`+12,705 B` spare; worst `+b14..31 = 1,037,543 B`, `+11,033 B` spare). `-O2`: `text=115,849 B, data=8 B, bss=921,960 B, dec=1,037,817 B, stack=7,120 B, PEAK_RAM=1,045,961 B` (`+2,615 B` spare; worst `+b14..31 = 1,047,633 B`, `+943 B` spare).
- **LCB Summary (`1,152`-core `B5_K20` `DEN=2^39/core` panel, SHA-256 `6e9ac9a449328450fdd2eb9ad7b8fec05217e7b6a75c2d44e1a1a68423d0923f`, `2,078,768` hits, `f25=0.125106`, `bad0=0`, `fac_s=0.92`, `LOSS_TOT=4.241e-06`):** All 5 `alpha=0.001` population-mean/order-statistic-integral LCBs clear `>= 0.39005` under `R40_V3_PSUCC_MODE=2u` (`M=59904`, `R40_G_MACRO=6145100219749`): `bonf10_beta16_1f(r40)=0.402176`, `bonf10_f25_1f=0.400769`, `DKW(0.001)=0.392794`, `EmpBernstein(0.001)=0.404821`, `Hoeffding(0.001)=0.391583`, `beta16_99_1f=0.403516`, `strat_beta_99_1f=0.392585`, `u2_beta_99_1f=0.394399`, `cs_floor_1f=0.412161`.
- **Loss events explicitly deducted in `LAM_LCB` (never silent yield scaling):** (1) `check_hit_draw_core` first-match-only duplicate `a32` draw match `16383/2^32=3.814e-06`; (2) `a38_eval_one` `128`-eval `H1` tail `1.120e-12` (note: no syntactic `eval_used` counter in C); (3) per-chunk EF span overflow (`S=2350`, 32-ch exact Beta order-statistic union tail `7.503e-09`); (4) `Q=112, WD=784` dynamic-cursor tail `2.295e-07`; (5) `p2s` super-macro Chebyshev tails `union_6=1.893e-07`, `pair=6.787e-21`, `g1=2.915e-11`. Peeled `d=1..3` scanner has `FN_adj = 0.0`.
- **Programmatic accounting & zero-opaque-literal guarantee:** All 15 `direct_gate_components` derive directly from exhibited per-function, per-primitive tables (`Table SC-PRE`, `Table DC-1..DC-15`) computed from `r40_v3_k86_c32_dc.c` and `hashsmash-operation-gate-caps-v7.json` (`add32=154`, `sub32=154`, `and32=32`, `or32=32`, `xor32=32`, `eq32=63`, `ucompare32=125`, `select32=96`). Preprocessing `B_PREPROC=21278828605` is the exact op/mem census of `preprocess_select_path_and_witness` + `bind_preproc_sel` + `r40_v10_s0_inv`.
- **Replication bundle (`12` pure-Python stdlib scripts, `57,280 B <= 65,536 B`):** `certificates/manifest.json` has `0` entries; all 12 scripts emit `message_a_hex=null, message_b_hex=null` deterministically over `256` trials (`PYTHONHASHSEED=0==1`, zero probability inference from 256 public-seed trials).

## Worst-Case vs Expected Cost Reconciliation
Every charged count uses the deterministic worst-case cap or exhibited primitive upper bound. `w1_run_outer_128x512` is billed at `273171` g/outer (`224419.1` avg diagnostic only, `+26874137977757004602394761173663744` gates conservative headroom). `check_hit_draw_core` calls `compress40_reg` strictly outside its loop (syntactic `<= 1` per hit); `confirm_full_collision` and `emit_pair_out` are billed syntactically against `P2_SUP_RECON_R5_HI = 125e18` (zero reliance on `g_recon_conf_used`).

| Cost Item | Expected / Diagnostic | **Charged Bound Used in `B_total`** | Exact Basis |
|---|---:|---:|---|
| `w1_run_outer_128x512` inner core | `224,419.1 g/o` | **`273171 g/o`** | Table DC-2 sum of 6 unit rows |
| `r40_v10_gen_batch_draws` (`16,384` draws) | exact | **`590147513 g/batch`** (`2305264 g/64dr`) | Table DC-4 programmatic `caps-v7` census |
| `P1_W1_CAP_B11_HI` / `B13_HI` (per `2^32`-o blk) | `31.85` / `254.69 /o` | **`35.99` / `287.92 /o`** | LFSR12 period `4095` hard loop guard |
| `P1_CAP_F13_WIN` / `P1_CAP_F12_BW` | `1.08e12` / `0` | **`2.5e12` / `1.0e9`** | Hard `g_win_f13` / `g_win_f12` caps |
| `SRT` / `MRG` CEs (`K_SORT=K_MRG=12`) | exact | **`758783` / `14177` CEs @ `161 g/CE`** | Table DC-5 exact 2-input DAG |
| `r40_p2_find_next_a32_hit_peeled` (`PEEL=3`) | `~2.2` extra `j`/ch | **`146 g/slot` + `29` extra `j`** | Table DC-7 `0`-FN peeled scanner (`10x` margin) |
| `P2S_A32_HIT` / `PAIR` / `G1_CAP` / `R5` | `1.074e+26` / `3.536e+25` / `8.233e+15` | **`107912118000000000000000000` / `35537886000000000000000000` / `8274308784130621` / `125000000000000000000`** | `10^18`-radix hard caps (`N_P2_SUP=6`) |
| `confirm_full_collision` + `emit_pair_out` | `<= P2S_G1_CAP` | **`N_P2_SUP * P2S_R5 = 750000000000000000000`** | Syntactic `P12_OK_CH2()` guard (no `g_recon_conf_used`) |
| `a38_eval_one` inside `check_hit_draw_core` | `64`/hit | **`128`/hit @ `42615 g`** | `H1` `Bin(16384,1/256)` tail `1.12e-12` (no C cap; max `16384`) |

## Embedded Constant Classification & Zero-Advice Accounting
Advice classification and generation cost: `nonuniform_advice_log2_bytes = 0`. Every embedded `#define` constant is either a public FIPS 180-4 / RFC 8439 specification constant or an `O(1)` coin-independent algebraic root / `B5_K20` mask parameter derived at runtime / verified at runtime inside `preprocess_select_path_and_witness()` and `bind_preproc_sel()` (full generation cost / verification op census billed in `Table SC-PRE` / `DC-12`), or a closed-form geometry/cap limit. Zero offline/nonuniform advice table exists, and zero bytes depend on runtime coins (`g_coin0..g_coin7`). Note: `r40_v10_a39_hit_no_iv0` (`KT[40]`) and `krey32_stepN` are dead/unused helpers with zero call sites.

## Verbatim Freestanding Build, `size -A`, `nm -u`, and `.su` Stack Profile
```bash
gcc -DR40_V3_PSUCC_MODE=2u -Os -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-stack-protector -Wall -Wextra -Werror -fstack-usage -c r40_v3_k86_c32_dc.c -o r40_v3_Os.o
gcc -DR40_V3_PSUCC_MODE=2u -O2 -std=c99 -ffreestanding -fno-asynchronous-unwind-tables -fno-unwind-tables -fno-jump-tables -fno-stack-protector -Wall -Wextra -Werror -fstack-usage -c r40_v3_k86_c32_dc.c -o r40_v3_O2.o
nm -u r40_v3_Os.o   # <empty>
nm -u r40_v3_O2.o   # <empty>
```
```text
text	   data	    bss	    dec	    hex	filename
 106015	      8	 921960	1027983	  faf8f	r40_v3_Os.o
r40_v3_Os.o  :
section                 size   addr
.text                 105567      0
.data                      8      0
.bss                  921960      0
.rodata                  128      0
.rodata.cst16            288      0
.comment                  46      0
.note.GNU-stack            0      0
.note.gnu.property        32      0
Total                1028029
---
text	   data	    bss	    dec	    hex	filename
 115849	      8	 921960	1037817	  fd5f9	r40_v3_O2.o
r40_v3_O2.o  :
section                 size   addr
.text                 115601      0
.data                      8      0
.bss                  921960      0
.rodata                  128      0
.rodata.cst16             80      0
.rodata.cst8               8      0
.comment                  46      0
.note.GNU-stack            0      0
.note.gnu.property        32      0
Total                1037863
```
| Function (deepest call-chain reserve) | `-Os` Frame (B) | `-O2` Frame (B) |
|---|---:|---:|
| `r40_k86_v2_w1_attack` | 16 | 16 |
| `phase2_online_p2` | 48 | 48 |
| `run_subwindow_p2` | 448 | 416 |
| `run_sw_batch_p2` | 656 | 704 |
| `run_chunk_p2` | 192 | 208 |
| `r40_v3_load_b_q112` | 16 | 16 |
| `decode_ef_chunk` | 40 | 40 |
| `r40_v3_oe_merge_back_wave32` | 64 | 80 |
| `r40_p2_find_next_a32_hit_peeled` | 56 | 56 |
| `check_hit_draw_core` | 352 | 368 |
| `reconstruct_and_confirm_core` | 8 | 8 |
| `phase1_run_window` | 728 | 744 |
| `w1_run_outer_128x512` | 1520 | 1552 |
| `w1_run_fiber` | 320 | 400 |
| `w1_on_b11_hit` | 208 | 240 |
| `w1_eq13_b13` | 144 | 144 |
| `w1_on_f13_leaf` | 48 | 48 |
| `w1_eq12_check_pk4` | 328 | 328 |
| `w1_eq12_check_full` | 56 | 56 |
| `w1_on_eq12_cb` | 304 | 304 |
| `close_f12_inner` | 720 | 768 |
| `verify_phase1_core` | 560 | 560 |
| `sha256_round_val` | 32 | 16 |
| **Chain sum** | **6,864** | **7,120** |
| `+ w1_eq13_b14..31` conservative add-on | `+1,672` | `+1,672` |
| `+ REG_SPILL` reserve | `+1,024` | `+1,024` |
| **`PEAK_RAM` (`dec + chain + 1024`)** | **`1,035,871`** (`+12,705` B) | **`1,045,961`** (`+2,615` B) |
| **`WORST` (`dec + chain + b14..31 + 1024`)** | **`1,037,543`** (`+11,033` B) | **`1,047,633`** (`+943` B) |

## Panel Provenance, Estimators, and Evidence Scope
- **`1,152`-core `B5_K20` `DEN=2^39/core` panel (`panel_1152_r40_b5_k20_2p39.csv`, SHA-256 `6e9ac9a449328450fdd2eb9ad7b8fec05217e7b6a75c2d44e1a1a68423d0923f`):** `3` cohorts (`U0/U1/U2`, `384` cores each) x `4` `W16_TAB` branches (`288` cores each), `0` spill, `4/4` bit-exact control match on `i=0..3` vs the `288`-core panel, `bad0=0`, `non_apm=0`, `2,078,768` total 40R hits (`mean=1804.49`, `sd=161.31`, `Fano=14.42`, `f25=260,067`, `P(F_25|40R)=0.125106`), cohort `ANOVA F=0.0860`, `TOST90=0.01910 b <= 0.10 b`. Non-holdout panel transfer to `M=59,904` runtime cores is explicitly disclosed as declared heuristic `H6`.
- **All 5 `alpha=0.001` population-mean / order-statistic-integral LCBs at `R40_V3_PSUCC_MODE=2u` (`fac_s=0.92`, `LOSS_TOT=4.241e-06`):** `bonf10_beta16_1f(r40)=0.402176`, `bonf10_f25_1f=0.400769`, `DKW(0.001)=0.392794`, `EmpBernstein(0.001)=0.404821`, `Hoeffding(0.001)=0.391583`, `beta16_99_1f=0.403516`, `strat_beta_99_1f=0.392585`, `u2_beta_99_1f=0.394399`, `cs_floor_1f=0.412161` (all `>= 0.39005`). Minimum single core `i=187`, `hits=1322`, `z=-2.99` is ordinary Gaussian-tail dispersion across `n=1,152`.
- **Single-panel replay disclosure:** `verify_h6_panel_provenance.py` performs **1 deterministic audit replay** of the LZMA+base85 `1,152`-core CSV on `trial=0` (NOT 256 independent panels); `trials=1..255` spot-check individual row invariants paired with a seed-live unmodified 40R `F_25` Arm-R draw, adding zero statistical power.
- **Compact panel encoding:** Raw `95,622 B` CSV is stored losslessly as transposed columnar binary (`seed^((i+1)*0x94D049BB133111EB)`, `R1-14330000`, `R0-4420000`, `R2-R1-R0`, `st3-32768`, `hits-1800`, `f25`, `e0`) + `LZMA (preset=9) + base85` (`13,925 B`; exact byte-for-byte round-trip verified to SHA-256 `6e9ac9a449328450fdd2eb9ad7b8fec05217e7b6a75c2d44e1a1a68423d0923f`).
- **Exact `Q=112` dynamic-cursor & per-chunk EF tails:** `WD_BB_DYN=6.6135e-12`, `CURSOR_BOUNDS_TAIL=2.2952e-07`, `WD_BB_TAIL=2.2953e-07 <= 1e-6`; 32-chunk EF `S=2,350` exact Beta order-statistic union tail `Pr[Beta(MC-1,M+2-MC)>2350/65536] = Pr[Bin(M,2350/65536)<=MC-2]` gives `EF_OVF_TAIL=7.5026e-09 <= 1e-6`.

## Appendix A: Addressed-Memory Region Map, Index-Domain Proof & Packed-Lane Control Circuit
Every `addressed_memory_caps` row maps to a disjoint, statically sized C array bank whose word count fits strictly inside `2^address_bits`. Cost formulas: `read(N,w) = 3*w*(N-1)`, `write(N,w) = 2*(N-1) + 3*w*N`. All runtime `arr[var]` accesses from `r40_v3_k86_c32_dc.c` are accounted below (including union `g_ef_u.{{glob,ch}}`, `g_ef_base_hi`, `g_ef_ci_off`, `g_pay_{a39,wlo,whi}`, `g_ef_lo`, `g_scr.p2.{draw_k,draw_t8,mrg_k}`, `g_r11_r10_union`, `g_s3_union`, `g_ext_{reach,valid,stk_su}`, `g_f6_{vnext,stk_su}`, and `g_r40_out_{m0,m1}`).

### A.1 Disjoint Static Bank Map (`proof.md` C99 Fence Lines)
| Bank | C Array & Fence Line | Elem x Count | Bytes | Bank Words (width) | `2^ab` Bound | Index->Word / Lane Mapping & OOB Proof |
|---|---|---:|---:|---:|---:|---|
| `B0` | `g_s3_union[16]` (L940) | `blk8_u32_t x 16` | 512 | `16 (256b)` | `2^4 = 16` | `(idx>>3)&15u` in `[0,15]`, lane `idx&7u`; `sel8_u32`/`upd8_u32` inline 8-lane mux |
| `B1` | `g_r11_r10_union[32]` (L939) | `blk8_u32_t x 32` | 1,024 | `32 (256b)` | `2^5 = 32` | `(idx>>3)&31u` in `[0,31]`, lane `idx&7u`; `sel8_u32`/`upd8_u32` inline 8-lane mux |
| `B2` | `g_ext_reach[32]`, `g_ext_valid[32]` (L941-L942) | `u64 x 32` ea | 256 ea | `32 (64b)` | `2^5 = 32` | `b in [0,31]`, `sp < 32` guarded; direct 64-bit word (1 lane/word) |
| `B3` | `g_f6_vnext[32]` (L944) | `u32 x 32` | 128 | `32 (32b)` | `2^5 = 32` | `b in [0,31]`, `sp < 32` guarded; direct 32-bit word |
| `B4` | `g_ext_stk_su[32]`, `g_f6_stk_su[32]` (L943-L945) | `u8 x 32` ea | 32 ea | `32 (8b)` | `2^5 = 32` | `sp in [0,31]` guarded; direct 8-bit word |
| `B5` | `g_pay_a39[59904]` (L912) | `u32 x 59,904` | 239,616 | `7,488 (256b)` | `2^13 = 8,192` | `idx in [0,59903] -> word=idx>>3 in [0,7487] < 8192`, `lane=idx&7` (8:1 32b mux = `672 g`) |
| `B6` | `g_pay_wlo[59904]` (L913) | `u32 x 59,904` | 239,616 | `7,488 (256b)` | `2^13 = 8,192` | `idx in [0,59903] -> word=idx>>3 in [0,7487] < 8192`, `lane=idx&7` (8:1 32b mux = `672 g`) |
| `B7` | `g_pay_whi[52416]` (L914) | `u32 x 52,416` | 209,664 | `6,552 (256b)` | `2^13 = 8,192` | `bp=(idx&31)*28`, `wi=(idx>>5)*28+(bp>>5)`, `sh=bp&31`; max `idx=59903 -> wi=52415, sh=4` (`sh>4` false, 0 OOB); `wi>>3 <= 6551 < 8192` |
| `B8` | `g_ef_lo[59904]` (L915) | `u16 x 59,904` | 119,808 | `3,744 (256b)` | `2^12 <= 2^13` | `idx>>4 in [0,3743] < 8192`, `lane=idx&15`; P2 peek accesses only 32 fixed `ch*1872` entries (`DC-15` `p2_bool_ef_peek_mux32`, `32:1` 16b mux = `1,488 g`) |
| `B9` | `g_ef_u.{glob,ch}` (L919) | `u8 x 16,896` | 16,896 | `16,896 (8b)` | `2^15 = 32,768` | P1 `p1_ef_u_{r,w}8_ab15` (`glob[0..15679]`, `ch[32][528]`); P2 1-hot `32:1` `ch` mux (`60 g/ch + 504 g/B`) over `b=0..527` (`DC-8`) |
| `B10` | `g_scr.p2.mrg_k[2656]` (L935) | `u32 x 2,656` | 10,624 | `2,656 (32b)` | `2^12 = 4,096` | `q in [0,2655] < 4096`; direct 32-bit word (`read_gates(4096,32)=393,120 g`, `p2_mem_r32_ab12`) |
| `B11` | `g_ef_base_hi[32]`, `g_ef_ci_off[32]` (L920-L921) | `u16 x 32` ea | 64 ea | `32 (16b)` | `2^5 = 32` | `ch in [0,31]`; P1 `p1_ef_ci_off_{r,w}16_ab5`, `p1_ef_base_hi_w16_ab5`; P2 `p2_ef_base_hi_r16_ab5` (`1,488 g`) |
| `B12` | `g_scr.p2.draw_k[16384]`, `draw_t8[16384]` (L933-L934) | `u32`/`u8 x 16,384` | 65,536 / 16,384 | fixed-sched / seq | `2^14 = 16,384` | Fixed-schedule writes (`Table DC-4`), Batcher register-network (`Table DC-5`), sequential `draw_t8` scan (`Table DC-7`), `Q=112` `sd[CONST]` + `sel32` barrel (`Table DC-14`) |
| `B13` | `g_r40_out_m0[128]`, `g_r40_out_m1[128]` (L961) | `u8 x 128` ea | 128 ea | `128 (8b)` | `2^7 = 128` | `4*wi+0..3` in `[0,127]`; explicit `p1_out_m0m1_w8_ab7` (`write_gates(128,8)=3,326 g`) |

### A.2 Packed-Lane Read/Write Merge, Aliasing & Comment-Accuracy Notes
- **Separate-bank independence:** `B5..B8` are distinct static arrays (`808,704 B`), each fitting independently inside `2^13 = 8,192` 256-bit words (`ab=13`).
- **Read alignment & lane select:** For `B5/B6/B7` (`u32` lanes in 256b words), `word = idx >> 3` drives `read_gates(8192,256) = 6,290,688 g` and `lane = idx & 7` drives an `8:1` 32-bit mux (`7*32*3 = 672 g`). For `B7` (`rd_core_wlo`), dual words `wi, wi+1` are read whenever `sh > 4` plus 28-bit barrel shift/mask (`600 g`), billed in `Table DC-10`.
- **Write masked-merge & control:** Each 256-bit write pays `write_gates(2^ab,256) = 2*(2^ab-1) + 3*256*2^ab`, modeling the full `1:2^ab` decoder and per-word 256b mux; lane-enable merge wires (`<= 768 g`) are covered by `Table DC-9`/`DC-10`/`DC-11`.
- **Pointer alias & comment disclosure:** `r40_v3_load_b_q112` `sd` aliases `draw_k`, `mrg_k` aliases `g_scr.p2.mrg_k`; `cas_top` `arr` aliases `draw_k`/`mrg_k`; `repack` `tmp` aliases dead `draw_k`. `r40_v3_ef_peek_first_k` `'0 RAM reads'` means 0 `g_ef_u` scans; its 2 reads (`g_ef_base_hi[ch]`, `g_ef_lo[ch*1872]`) are billed in `p2_ef_base_hi_r16_ab5` and `DC-15` (`p2_bool_ef_peek_mux32`).
- **Streaming EF check in `check_hit_draw_core`:** `g_ef_u.ch[ch][0..527]` and `g_ef_lo[base_i+ci]` stream sequentially; 1-hot `5->32` dec (`60 g/ch`) + `32:1` 8b `AND-XOR` mux (`504 g/B`) + `4,222` bit-steps x `48 g` + `1,872` `eq32` are billed in `DC-8`.

## Appendix B: Source Census & Exact Per-Category Breakdown
### Table SC-1: Per-Function, Per-Op-Kind Source Census (Embedded C99 Fence)
| C Function | `proof.md` Lines | `add` | `sub` | `and` | `or` | `xor` | `eq` | `cmp` | `sel` | Role / Cap |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `phase1_run_window` | L3265-L3294 | 5 | 0 | 10 | 3 | 0 | 0 | 10 | 10 | P1 win loop |
| `w1_on_eq12_cb` | L3231-L3263 | 10 | 18 | 0 | 0 | 0 | 1 | 8 | 1 | P1 f13 cb (<=2.5e12) |
| `close_f12_inner` | L1647-L1732 | 33 | 146 | 2 | 0 | 0 | 11 | 32 | 3 | f12 close (<=1e9) |
| `extract_f12_bitslice_direct` | L1395-L1429 | 7 | 0 | 24 | 16 | 15 | 0 | 11 | 1 | 912-ch f12 ext |
| `bitwave_lsb_exists_full` | L1431-L1435 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | LSB check |
| `extract_lsbeq_fiber` | L1436-L1469 | 21 | 9 | 38 | 7 | 6 | 7 | 10 | 2 | LSB DFS |
| `scan_ch_s0_all` | L1487-L1510 | 20 | 17 | 37 | 19 | 8 | 3 | 13 | 2 | s3 CH/s0 |
| `cheq2_exists` | L1529-L1533 | 1 | 0 | 2 | 0 | 0 | 0 | 1 | 0 | CH-eq2 chk |
| `solve_cheq2_f6` | L1534-L1550 | 13 | 7 | 31 | 4 | 2 | 4 | 9 | 1 | f6 solver |
| `p1_ef_reset` | L1019-L1023 | 2 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | EF reset |
| `p1_ef_insert_core` | L1024-L1068 | 10 | 8 | 3 | 3 | 0 | 4 | 8 | 0 | EF ins (<=59904) |
| `p1_ef_repack_per_chunk` | L1071-L1091 | 7 | 2 | 1 | 1 | 0 | 1 | 5 | 0 | EF repack |
| `confirm_full_collision` | L1612-L1646 | 51 | 12 | 12 | 0 | 4 | 9 | 6 | 5 | 40R conf (<=P2S_R5) |
| `verify_phase1_core` | L1551-L1599 | 26 | 21 | 25 | 35 | 30 | 5 | 6 | 1 | P1 verify |
| `run_subwindow_p2` | L4622-L4641 | 14 | 0 | 2 | 1 | 3 | 0 | 2 | 0 | P2 sw (2^45) |
| `run_sw_batch_p2` | L4613-L4620 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | P2 4 batch |
| `run_chunk_p2` | L4589-L4611 | 2 | 1 | 3 | 0 | 0 | 1 | 3 | 0 | P2 32 ch |
| `r40_v3_load_b_q112` | L4370-L4436 | 226 | 4 | 4 | 0 | 0 | 31 | 241 | 4 | Q=112 cursor |
| `decode_ef_chunk` | L4509-L4533 | 9 | 0 | 2 | 2 | 0 | 1 | 4 | 0 | EF dec (528B) |
| `r40_v3_oe_sort_16384_wave32` | L4306-L4325 | 13 | 1 | 0 | 0 | 0 | 4 | 6 | 1 | WAVE32 sort |
| `r40_v3_oe_merge_back_wave32` | L4327-L4347 | 9 | 4 | 0 | 0 | 0 | 4 | 9 | 3 | WAVE32 merge |
| `r40_p2_find_next_a32_hit_peeled` | L4443-L4504 | 18 | 0 | 5 | 0 | 0 | 9 | 7 | 3 | peel3 scan |
| `check_hit_draw_core` | L4546-L4587 | 8 | 1 | 4 | 3 | 0 | 4 | 8 | 0 | hit ver (<=1 comp) |
| `reconstruct_and_confirm_core` | L4539-L4544 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | recon (<=P2S_G1) |

### B.2 Phase-1 Per-Window Categories (`p1_*`, 12 rows)
Sources: Table SC-1 (`phase1_run_window` (L3265-L3294), `w1_on_eq12_cb` (L3231-L3263), `close_f12_inner` (L1647-L1732)). `P1_MULT = P1_G_WIN + N_P2_SUP * P2S_G1_CAP = 1002702908823622894`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p1_int32_add`|`(1*12583052+4194304*349+2500000000000*72+1000000000*84)=180085476395148*(953057056118839168+6*8274308784130621)`=`180572231018302777926324483318312`|i32.add=154|`27808123576818627800653970431020048`|
|`p1_int32_and`|`(4194304*6+2500000000000*64+1000000000*1657)=161657025165824*(953057056118839168+6*8274308784130621)`=`162093969365545333918698792774656`|i32.and=32|`5187007019697450685398361368788992`|
|`p1_int32_equal`|`(1*136+4194304*4+1000000000*34)=34016777352*(953057056118839168+6*8274308784130621)`=`34108721599655936223207896688`|i32.equal=63|`2148849460778323982062097491344`|
|`p1_int32_or`|`(4194304*324+2500000000000*32+1000000000*640)=80641358954496*(953057056118839168+6*8274308784130621)`=`80859325195163048312562809831424`|i32.or=32|`2587498406245217546002009914605568`|
|`p1_int32_select`|`(4194304*12+2500000000000*32+1000000000*423)=80423050331648*(953057056118839168+6*8274308784130621)`=`80640426504012079490843585549312`|i32.select=96|`7741480944385159631120984212733952`|
|`p1_int32_subtract`|`(2500000000000*24+1000000000*42)=60042000000000*(953057056118839168+6*8274308784130621)`=`60204288051587965801548000000000`|i32.subtract=154|`9271460359944546733438392000000000`|
|`p1_int32_ucompare`|`(1*25166112+4194304*15+2500000000000*24+1000000000*74)=60074088080672*(953057056118839168+6*8274308784130621)`=`60236462863416347273589978104768`|i32.unsigned_compare=125|`7529557857927043409198747263096000`|
|`p1_int32_xor`|`(4194304*320+2500000000000*64+1000000000*798)=160799342177280*(953057056118839168+6*8274308784130621)`=`161233968138083727087587614648320`|i32.xor=32|`5159486980418679266802803668746240`|
|`p1_int64_add`|`(1*2)=2*(953057056118839168+6*8274308784130621)`=`2005405817647245788`|i64.add=314|`629697426741235177432`|
|`p1_int64_and`|`(1*2)=2*(953057056118839168+6*8274308784130621)`=`2005405817647245788`|i64.and=64|`128345972329423730432`|
|`p1_int64_equal`|`(1*2)=2*(953057056118839168+6*8274308784130621)`=`2005405817647245788`|i64.equal=127|`254686538841200215076`|
|`p1_int64_ucompare`|`(1*3)=3*(953057056118839168+6*8274308784130621)`=`3008108726470868682`|i64.unsigned_compare=253|`761051507797129776546`|

### B.3 Phase-1 Super-Window Categories (`p1s_*`, 26 rows)
Sources: Table SC-1 (`extract_f12_bitslice_direct` (L1395-L1429), `extract_lsbeq_fiber` (L1436-L1469), `scan_ch_s0_all` (L1487-L1510), `solve_cheq2_f6` (L1534-L1550)); Banks `B0..B8`. `N_P1_SUP = 54176`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p1s_int32_add`|`(165e18*7496+400e15*75497536+120e15*80+8e15*75498304+300e15*715980808+20e15*1324+20e15*2211231072)=291058740752000000000000000*54176`=`15768398338980352000000000000000`|i32.add=154|`2428333344202974208000000000000000`|
|`p1s_int32_and`|`(165e18*7296+400e15*171970240+120e15*1655+8e15*171971584+300e15*1289912388+20e15*2451+20e15*4636576384)=551073200372000000000000000*54176`=`29854941703353472000000000000000`|i32.and=32|`955358134507311104000000000000000`|
|`p1s_int32_equal`|`(165e18*7296+400e15*58720768+120e15*34+8e15*58721024+300e15*219496704+20e15*292+20e15*656891735)=104148771212000000000000000*54176`=`5642363829181312000000000000000`|i32.equal=63|`355468921238422656000000000000000`|
|`p1s_int32_or`|`(165e18*7296+400e15*50332928+120e15*640+8e15*50332928+300e15*398098432+20e15*516+20e15*1246201964)=166093330624000000000000000*54176`=`8998272279885824000000000000000`|i32.or=32|`287944712956346368000000000000000`|
|`p1s_int32_select`|`(165e18*7296+400e15*25167168+120e15*423+8e15*25167616+300e15*455606528+20e15*1543+20e15*1039610067)=168946289488000000000000000*54176`=`9152834179301888000000000000000`|i32.select=96|`878672081212981248000000000000000`|
|`p1s_int32_subtract`|`(400e15*50331648+120e15*30+8e15*50333440+300e15*550830080+20e15*786+20e15*1313266244)=212049694920000000000000000*54176`=`11488004271985920000000000000000`|i32.subtract=154|`1769152657885831680000000000000000`|
|`p1s_int32_ucompare`|`(165e18*11000+400e15*25165894+120e15*74+8e15*25166154+300e15*396787724+20e15*40+20e15*830858120)=147736176112000000000000000*54176`=`8003755077043712000000000000000`|i32.unsigned_compare=125|`1000469384630464000000000000000000`|
|`p1s_int32_xor`|`(165e18*7296+400e15*41944448+120e15*792+8e15*41945856+300e15*522158080+20e15*526+20e15*964991128)=194264538168000000000000000*54176`=`10524475619789568000000000000000`|i32.xor=32|`336783219833266176000000000000000`|
|`p1s_int64_add`|`(165e18*1+400e15*1+120e15*1+8e15*1+300e15*41943041+20e15*1+20e15*1+165e18*1)=12583242868000000000000000*54176`=`681709765616768000000000000000`|i64.add=314|`214056866403665152000000000000000`|
|`p1s_int64_and`|`(400e15*800+120e15*256+8e15*800+300e15*41943040+20e15*2)=12583269160000000000000000*54176`=`681711190012160000000000000000`|i64.and=64|`43629516160778240000000000000000`|
|`p1s_int64_equal`|`(400e15*4194369+120e15*32+8e15*4194369)=1711306392000000000000000*54176`=`92711735092992000000000000000`|i64.equal=127|`11774390356809984000000000000000`|
|`p1s_int64_or`|`(400e15*896+120e15*352+8e15*896+300e15*43778048)=13133822208000000000000000*54176`=`711537951940608000000000000000`|i64.or=64|`45538428924198912000000000000000`|
|`p1s_int64_select`|`(400e15*512+120e15*256+8e15*512+165e18*1)=404616000000000000000*54176`=`21920476416000000000000000`|i64.select=192|`4208731471872000000000000000`|
|`p1s_int64_ucompare`|`(165e18*1+400e15*2+120e15*6+8e15*4+300e15*4+20e15*3+20e15*2+165e18*1)=332852000000000000000*54176`=`18032589952000000000000000`|i64.unsigned_compare=253|`4562245257856000000000000000`|
|`p1s_mem_r256_ab13`|`(20e15*3748)=74960000000000000000*54176`=`4061032960000000000000000`|m256/13r=6290688|`25546691309076480000000000000000`|
|`p1s_mem_r256_ab4`|`(300e15*32+20e15*1)=9620000000000000000*54176`=`521173120000000000000000`|m256/4r=11520|`6003914342400000000000000000`|
|`p1s_mem_r256_ab5`|`(165e18*32+400e15*64+120e15*1+8e15*128)=5306744000000000000000*54176`=`287498162944000000000000000`|m256/5r=23808|`6844756263370752000000000000000`|
|`p1s_mem_r32_ab5`|`(20e15*207692544)=4153850880000000000000000*54176`=`225039025274880000000000000000`|m32/5r=2976|`669716139218042880000000000000000`|
|`p1s_mem_r64_ab5`|`(400e15*4194368+8e15*4194368+20e15*32)=1711302784000000000000000*54176`=`92711539625984000000000000000`|m64/5r=5952|`551819083853856768000000000000000`|
|`p1s_mem_r8_ab5`|`(400e15*4194304+8e15*4194304+20e15*207692544)=5865126912000000000000000*54176`=`317749115584512000000000000000`|m8/5r=744|`236405341994876928000000000000000`|
|`p1s_mem_w256_ab13`|`(20e15*6)=120000000000000000*54176`=`6501120000000000000000`|m256/13w=6307838|`41008011778560000000000000000`|
|`p1s_mem_w256_ab4`|`(300e15*32)=9600000000000000000*54176`=`520089600000000000000000`|m256/4w=12318|`6406463692800000000000000000`|
|`p1s_mem_w256_ab5`|`(165e18*32+400e15*64+8e15*64)=5306112000000000000000*54176`=`287463923712000000000000000`|m256/5w=24638|`7082536152416256000000000000000`|
|`p1s_mem_w32_ab5`|`(20e15*32)=640000000000000000*54176`=`34672640000000000000000`|m32/5w=3134|`108664053760000000000000000`|
|`p1s_mem_w64_ab5`|`(400e15*64+8e15*64+20e15*32)=26752000000000000000*54176`=`1449316352000000000000000`|m64/5w=6206|`8994457280512000000000000000`|
|`p1s_mem_w8_ab5`|`(400e15*8388608+8e15*8388608+20e15*415385089)=11730253844000000000000000*54176`=`635498232252544000000000000000`|m8/5w=830|`527463532769611520000000000000000`|

### B.4 Phase-2 Super-Macro Categories (`p2s_*`, 26 rows)
Sources: Table SC-1 recon branches; Banks `B0..B8`. `N_P2_SUP = 6`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2s_int32_add`|`(80000e18*7496+80000e18*84+800e18*75497536+400e18*80+80e18*75498304+2000e18*715980808+125e18*1324+125e18*2211231072)=1775409990620000000000000000000*6`=`10652459943720000000000000000000`|i32.add=154|`1640478831332880000000000000000000`|
|`p2s_int32_and`|`(80000e18*7296+80000e18*1657+800e18*171970240+400e18*1655+80e18*171971584+2000e18*1289912388+125e18*2451+125e18*4636576384)=3311447951095000000000000000000*6`=`19868687706570000000000000000000`|i32.and=32|`635798006610240000000000000000000`|
|`p2s_int32_equal`|`(80000e18*7296+80000e18*34+800e18*58720768+400e18*34+80e18*58721024+2000e18*219496704+125e18*292+125e18*656891735)=573365621295000000000000000000*6`=`3440193727770000000000000000000`|i32.equal=63|`216732204849510000000000000000000`|
|`p2s_int32_or`|`(80000e18*7296+80000e18*640+800e18*50332928+400e18*640+80e18*50332928+2000e18*398098432+125e18*516+125e18*1246201964)=996900286640000000000000000000*6`=`5981401719840000000000000000000`|i32.or=32|`191404855034880000000000000000000`|
|`p2s_int32_select`|`(80000e18*7296+80000e18*423+800e18*25167168+400e18*423+80e18*25167616+2000e18*455606528+125e18*1543+125e18*1039610067)=1063929340130000000000000000000*6`=`6383576040780000000000000000000`|i32.select=96|`612823299914880000000000000000000`|
|`p2s_int32_subtract`|`(80000e18*42+800e18*50331648+400e18*30+80e18*50333440+2000e18*550830080+125e18*786+125e18*1313266244)=1310113904350000000000000000000*6`=`7860683426100000000000000000000`|i32.subtract=154|`1210545247619400000000000000000000`|
|`p2s_int32_ucompare`|`(80000e18*11000+80000e18*74+800e18*25165894+400e18*74+80e18*25166154+2000e18*396787724+125e18*40+125e18*830858120)=920464675120000000000000000000*6`=`5522788050720000000000000000000`|i32.unsigned_compare=125|`690348506340000000000000000000000`|
|`p2s_int32_xor`|`(80000e18*7296+80000e18*798+800e18*41944448+400e18*792+80e18*41945856+2000e18*522158080+125e18*526+125e18*964991128)=1202499180430000000000000000000*6`=`7214995082580000000000000000000`|i32.xor=32|`230879842642560000000000000000000`|
|`p2s_int64_add`|`(80000e18*1+80000e18*1+800e18*1+400e18*1+80e18*1+2000e18*41943041+125e18*1+125e18*1+83530e18*1)=83886327060000000000000000000*6`=`503317962360000000000000000000`|i64.add=314|`158041840181040000000000000000000`|
|`p2s_int64_and`|`(800e18*800+400e18*256+80e18*800+2000e18*41943040+125e18*2)=83886886650000000000000000000*6`=`503321319900000000000000000000`|i64.and=64|`32212564473600000000000000000000`|
|`p2s_int64_equal`|`(800e18*4194369+400e18*32+80e18*4194369)=3691057520000000000000000000*6`=`22146345120000000000000000000`|i64.equal=127|`2812585830240000000000000000000`|
|`p2s_int64_or`|`(800e18*896+400e18*352+80e18*896+2000e18*43778048)=87557025280000000000000000000*6`=`525342151680000000000000000000`|i64.or=64|`33621897707520000000000000000000`|
|`p2s_int64_select`|`(800e18*512+400e18*256+80e18*512+83530e18*1)=636490000000000000000000*6`=`3818940000000000000000000`|i64.select=192|`733236480000000000000000000`|
|`p2s_int64_ucompare`|`(80000e18*1+80000e18*2+800e18*2+400e18*6+80e18*4+2000e18*4+125e18*3+125e18*2+83530e18*1)=336475000000000000000000*6`=`2018850000000000000000000`|i64.unsigned_compare=253|`510769050000000000000000000`|
|`p2s_mem_r256_ab13`|`(125e18*3748)=468500000000000000000000*6`=`2811000000000000000000000`|m256/13r=6290688|`17683123968000000000000000000000`|
|`p2s_mem_r256_ab4`|`(2000e18*32+125e18*1)=64125000000000000000000*6`=`384750000000000000000000`|m256/4r=11520|`4432320000000000000000000000`|
|`p2s_mem_r256_ab5`|`(80000e18*32+80000e18*1+800e18*64+400e18*1+80e18*128)=2701840000000000000000000*6`=`16211040000000000000000000`|m256/5r=23808|`385952440320000000000000000000`|
|`p2s_mem_r32_ab5`|`(125e18*207692544)=25961568000000000000000000000*6`=`155769408000000000000000000000`|m32/5r=2976|`463569758208000000000000000000000`|
|`p2s_mem_r64_ab5`|`(800e18*4194368+80e18*4194368+125e18*32)=3691047840000000000000000000*6`=`22146287040000000000000000000`|m64/5r=5952|`131814700462080000000000000000000`|
|`p2s_mem_r8_ab5`|`(800e18*4194304+80e18*4194304+125e18*207692544)=29652555520000000000000000000*6`=`177915333120000000000000000000`|m8/5r=744|`132369007841280000000000000000000`|
|`p2s_mem_w256_ab13`|`(125e18*6)=750000000000000000000*6`=`4500000000000000000000`|m256/13w=6307838|`28385271000000000000000000000`|
|`p2s_mem_w256_ab4`|`(2000e18*32)=64000000000000000000000*6`=`384000000000000000000000`|m256/4w=12318|`4730112000000000000000000000`|
|`p2s_mem_w256_ab5`|`(80000e18*32+800e18*64+80e18*64)=2616320000000000000000000*6`=`15697920000000000000000000`|m256/5w=24638|`386765352960000000000000000000`|
|`p2s_mem_w32_ab5`|`(125e18*32)=4000000000000000000000*6`=`24000000000000000000000`|m32/5w=3134|`75216000000000000000000000`|
|`p2s_mem_w64_ab5`|`(800e18*64+80e18*64+125e18*32)=60320000000000000000000*6`=`361920000000000000000000`|m64/5w=6206|`2246075520000000000000000000`|
|`p2s_mem_w8_ab5`|`(800e18*8388608+80e18*8388608+125e18*415385089)=59305111165000000000000000000*6`=`355830666990000000000000000000`|m8/5w=830|`295339453601700000000000000000000`|

### B.5 One-Time P1 Online EF & Output Store Categories (8 rows)
Sources: Table SC-1 (`p1_ef_reset` (L1019-L1023), `p1_ef_insert_core` (L1024-L1068), `p1_ef_repack_per_chunk` (L1071-L1091), `emit_pair_out` (L1601-L1604)); Banks `B5..B9`, `B11`, `B13`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p1_ef_mem_r256_ab13`|`(4*1794214656+2*59904)`=`7176978432`|m256/13r=6290688|`45148132098441216`|
|`p1_ef_mem_w256_ab13`|`(5*1794214656+5*59904)`=`8971372800`|m256/13w=6307838|`56589966260006400`|
|`p1_ef_u_r8_ab15`|`(939294720+125440+15680+59904)`=`939495744`|m8/15r=786408|`738826969047552`|
|`p1_ef_u_w8_ab15`|`(2*16896+939294720+59904)`=`939388416`|m8/15w=851966|`800326991225856`|
|`p1_ef_ci_off_r16_ab5`|`(59904*32)`=`1916928`|m16/5r=1488|`2852388864`|
|`p1_ef_ci_off_w16_ab5`|`(32+59904*32)`=`1916960`|m16/5w=1598|`3063302080`|
|`p1_ef_base_hi_w16_ab5`|`(2*32)`=`64`|m16/5w=1598|`102272`|
|`p1_out_m0m1_w8_ab7`|`(256*6*125000000000000000000)`=`192000000000000000000000`|m8/7w=3326|`638592000000000000000000000`|

### B.6 Phase-2 Per-Macro Categories (`p2_*`, 12 rows)
Sources: Table SC-1 (`run_subwindow_p2` (L4622-L4641), `run_sw_batch_p2` (L4613-L4620), `run_chunk_p2` (L4589-L4611), `r40_v3_load_b_q112` (L4370-L4436)). `R40_G_MACRO = 6145100219749`, `K_MACRO = 35184372088832`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2_int32_add`|`(35184372088832*1344)=47287796087390208*6145100219749`=`290588246128067469588710817792`|i32.add=154|`44750589903722390316661465939968`|
|`p2_int32_and`|`(35184372088832*131162)=4614852611915382784*6145100219749`=`28358731799590465361751851401216`|i32.and=32|`907479417586894891576059244838912`|
|`p2_int32_equal`|`(35184372088832*65584)=2307531859073957888*6145100219749`=`14180014534273197117191971930112`|i32.equal=63|`893340915659211418383094231597056`|
|`p2_int32_or`|`(35184372088832*340178)=11968949328434692096*6145100219749`=`73550393148328672373324753403904`|i32.or=32|`2353612580746517515946392108924928`|
|`p2_int32_select`|`(35184372088832*669668)=23561848087983947776*6145100219749`=`144789917863162712964682139828224`|i32.select=96|`13899832114863620444609485423509504`|
|`p2_int32_subtract`|`(35184372088832*916)=32228884833370112*6145100219749`=`198049727271807888499448741888`|i32.subtract=154|`30499657999858414828915106250752`|
|`p2_int32_ucompare`|`(35184372088832*70392)=2476698320077062144*6145100219749`=`15219559390957533719708729081856`|i32.unsigned_compare=125|`1902444923869691714963591135232000`|
|`p2_int32_xor`|`(35184372088832*240)=8444249301319680*6145100219749`=`51890758237154905283698360320`|i32.xor=32|`1660504263588956969078347530240`|
|`p2_int64_add`|`(35184372088832*1+1*2)=35184372088834*6145100219749`=`216211492654824395549182666`|i64.add=314|`67890408693614860202443357124`|
|`p2_int64_and`|`(35184372088832*3+1*2)=105553116266498*6145100219749`=`648634477964448606246669002`|i64.and=64|`41512606589724710799786816128`|
|`p2_int64_equal`|`(1*3)=3*6145100219749`=`18435300659247`|i64.equal=127|`2341283183724369`|
|`p2_int64_ucompare`|`(35184372088832*72+1*4)=2533274790395908*6145100219749`=`15567227471146496165510387092`|i64.unsigned_compare=253|`3938508550200063529874127934276`|

### B.7 Phase-2 Confirm Categories (`p2s_g1_*`, 10 rows, syntactic `P2S_R5` cap)
Sources: Table SC-1 (`confirm_full_collision` (L1612-L1646), `confirm_emit_if_match` (L1605-L1611)). Multiplier: `N_P2_SUP * P2S_R5 = 750000000000000000000`. (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2s_g1_int32_add`|`(310970*6*125000000000000000000)`=`233227500000000000000000000`|i32.add=154|`35917035000000000000000000000`|
|`p2s_g1_int32_and`|`(1857504*6*125000000000000000000)`=`1393128000000000000000000000`|i32.and=32|`44580096000000000000000000000`|
|`p2s_g1_int32_equal`|`(1500*6*125000000000000000000)`=`1125000000000000000000000`|i32.equal=63|`70875000000000000000000000`|
|`p2s_g1_int32_or`|`(797792*6*125000000000000000000)`=`598344000000000000000000000`|i32.or=32|`19147008000000000000000000000`|
|`p2s_g1_int32_select`|`(828*6*125000000000000000000)`=`621000000000000000000000`|i32.select=96|`59616000000000000000000000`|
|`p2s_g1_int32_subtract`|`(400*6*125000000000000000000)`=`300000000000000000000000`|i32.subtract=154|`46200000000000000000000000`|
|`p2s_g1_int32_ucompare`|`(65908*6*125000000000000000000)`=`49431000000000000000000000`|i32.unsigned_compare=125|`6178875000000000000000000000`|
|`p2s_g1_int32_xor`|`(13147008*6*125000000000000000000)`=`9860256000000000000000000000`|i32.xor=32|`315528192000000000000000000000`|
|`p2s_g1_int64_and`|`(2*6*125000000000000000000)`=`1500000000000000000000`|i64.and=64|`96000000000000000000000`|
|`p2s_g1_int64_or`|`(1*6*125000000000000000000)`=`750000000000000000000`|i64.or=64|`48000000000000000000000`|

### B.8 Phase-2 Addressed-Memory Read Categories (3 rows)
Sources: Table SC-1 (`decode_ef_chunk` (L4509-L4533), `check_hit_draw_core` (L4546-L4587), `reconstruct_and_confirm_core` (L4539-L4544)); Banks `B5..B7`, `B10`, `B11` (`g_ef_lo[ch*1872]` peek is `DC-15`). (`e18=10^18,e15=10^15,e12=10^12`).
|ID|Formula & Count|Cap|Gates|
|---|---|---:|---:|
|`p2_mem_r256_ab13`|`6*35537886000000000000000000+4*6*8274308784130621`=`213227316198583410819134904`|m256/13r=6290688|`1341346519282634279439002110973952`|
|`p2_mem_r32_ab12`|`1*6*107912118000000000000000000`=`647472708000000000000000000`|m32/12r=393120|`254534470968960000000000000000000`|
|`p2_ef_base_hi_r16_ab5`|`(2*32*4*35184372088832*6145100219749+6*107912118000000000000000000)`=`55997614827631898969278251008`|m16/5r=1488|`83324450863516265666286037499904`|

## Appendix C: Complete Per-Function, Per-Primitive Decomposition Tables (`DC-1..DC-15` & `TC`)
Every `direct_gate_components` entry cites its own `### DC-k:` heading directly followed by a multi-row primitive/function decomposition table whose integer products sum exactly to the ledger literal.

### DC-1: `p1_bool_kreyvium`
Exact 32-bit state op count of `krey32_step` inside `krey32_init_val` (L1122-L1126) and `phase1_run_window` (L3265-L3294) (`P1_MULT = 1002702908823622894`).
|Sub-step / Primitive|and|xor|g/unit|Units/win|Subtotal (g/win)|
|---|---:|---:|---:|---:|---:|
|`krey32_init_val` (36 rounds, `z` unused: `t1+t2+t3+n1+n2+n3`)|96|352|448|8388608*36|135291469824|
|`krey32_step` output (4 calls/outer incl. `z=t1^t2^t3`)|96|416|512|549755813888*4|1125899906842624|
|**Exact Total (`P1_MULT * B_KREY_WIN`)**|-|-|1126035198312448|1002702908823622894|1129078768785676670978746337984512|

### DC-2: `p1_bool_eq13_bs`
Complete unit decomposition of `w1_run_outer_128x512` (1-bit scalar ops, 0 varshift, 0 RAM reads) + `w1_on_eq12_cb` (L3231-L3263) + `extract_f12_bitslice_direct` (L1395-L1429) (cross-check: `eq13_lo` sum=8369.6, `eq13_hi` sum=142395.9).
|Function / Unit|Ops Basis|g/outer or g/call|Multiplier|Subtotal (g)|
|---|---:|---:|---:|---:|
|`w1_build_oc` (1-bit scalar setup)|exact 1b circuit|17858|549755813888*1002702908823622894|9844075238078121680947769220530176|
|`w1_make_p_blk_0` + `w1_delta_p_blk_{q7,m1,m2,p2,p09,p}`|pb0=2296 q7=2514 m1=m2=2148 p2=2174 p09=2930 p00=3666|61341|549755813888*1002702908823622894|33813720415441262293146887207780352|
|`w1_eq13_lo_b0..b11` (12 scalar bit stages)|max per bit 29..87 g x calls/o|24865|549755813888*1002702908823622894|13706626206451590077095211203297280|
|`w1_step_b12_pi` (4 pi branches, lazy cache)|max 1b branch circuit|14485|549755813888*1002702908823622894|7984736802752917042699542902865920|
|`w1_eq13_b13..b31` (19 scalar bit stages)|max per bit 30..140 g x calls/o|142396|549755813888*1002702908823622894|78494620763880177784759690106765312|
|`w1_eq12_check_pk4` (4-slot u8 mod-64 + resume)|4-slot max 1b circuit|12226|549755813888*1002702908823622894|6739481681080922593306497171587072|
|`w1_on_eq12_cb` pre-extract setup|C op census=5471 g|5471|2500000000000*1002702908823622894|13714469035435102132685000000000000|
|`extract_f12_bitslice_direct` (`P1` super-wins)|32*4032+7296*47=471936|471936|54176*165000000000000000000|4218654781440000000000000000000|
|`extract_f12_bitslice_direct` (`P2` super-macros)|32*4032+7296*47=471936|471936|6*80000000000000000000000|226529280000000000000000000000|
|**Exact Total (`p1_bool_eq13_bs`)**|sum of all 9 rows|273171 g/o|1002702908823622894|164302175327181533604640597812826112|

### DC-3: `p1_bool_p1_caps_inc`
Phase-1 loop counters and LFSR12 `B_det` guards (`LFSR12_TICK` = 3 xor1 + 11 or1 + 1 not1 = 15 g).
|Counter / Guard|Primitive g|Count/win|Win Mult|Subtotal (g)|
|---|---:|---:|---:|---:|
|outer `idx` + `pair` increments|30|549755813888|1002702908823622894|16537252611845875821952798556160|
|Kreyvium init counter increments|30|8388608|1002702908823622894|252338449277433407927746560|
|`b11` LFSR12 tick + `hi++` guard|2 + (15+49)/4095|19786377461760|1002702908823622894|39989789958449958701483906039808|
|`b13` LFSR12 tick + `hi++` guard|2 + (15+55)/4095|158291019694080|1002702908823622894|320150874782453752240617459548160|
|`g_win_f13++` / `g_win_f12++`|64 / 32|2500000000000 / 1000000000|1002702908823622894|160464551904862018972608000000000|
|**Exact Total (`p1_bool_p1_caps_inc`)**|-|535694787428352|1002702908823622894|537142721596060883170070091890688|

### DC-4: `p2_bool_a3a_q6_32b`
Programmatic `caps-v7` census of `MODE=3` `r40_v10_*` (`ALWAYS_INLINE` 8/8; `draw_k`/`draw_t8` word-enable fixed-schedule select circuit; `add_z(z)=5*(32-z)-6`, `z=0->154`). Active-bit `r16_step` (`lo w<=6:1070g`, `hi w<=3:971g`), `hoist_sub3` (compile-time `C27Z=0,W14F=1`), and `eval_lane` (`-1384g`: 6x `q_hi` `z=29`, `M3_W17/S1W24` `z=10`, 2x `M3_W19` `z=9`, `M3_W23` `z=12`, `M3_S0W15/W24` `z=11`, disjoint `|/^` `122g`). `r16_k5` 1b bound `265g`.
|Fn|add|sub|and|or|xor|x1/1b|g/call|Calls|Sub|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|`r40_v10_hoist_batch`|3|0|0|0|2|683|1209|1|1209|
|`r40_v10_lin_bl8`|0|0|0|0|12|683|1067|256|273152|
|`bl_st0_r16_init`|7|0|3|0|3|128|1398|256|357888|
|`r40_v10_r16_step_lo`|8|5|6|0|10|128|1070|1792|1917440|
|`r40_v10_hoist_sub3`|17|0|1|2|2|0|2778|2048|5689344|
|`r40_v10_lin_qlo3`|0|0|0|0|12|683|1067|2048|2185216|
|`r40_v10_flip_q3`|0|0|0|0|12|0|384|8192|3145728|
|`r40_v10_flip_q4`|0|0|0|0|12|0|384|4096|1572864|
|`r40_v10_flip_q5`|0|0|0|0|12|0|384|2048|786432|
|`r40_v10_r16_step_hi`|8|5|6|0|10|128|971|16384|15908864|
|`r40_v10_r16_k5_1b`|0|0|0|0|0|265|265|8192|2170880|
|`r40_v10_eval_lane`|179|0|44|3|89|3410|33944|16384|556138496|
|**Tot**|-|-|-|-|-|-|590147513|864845970619248421394972672|510386698689020525815419113083764736|

### DC-5: `p2_bool_ce_w_4b`
Exact 2-input DAG `CAS(k=12, w=32)` verified in `verify_ledger_circuits_and_caps.py`: `32 xor + (3*12-2) gt + 3*31 lo/hi + 2 last = 161 g/CE` (`arr` aliases `draw_k`/`mrg_k` oblivious Batcher register network).
|Stage|CEs/batch|g/CE|Batches tot|Subtotal (g)|
|---|---:|---:|---:|---:|
|`r40_v3_oe_sort_16384_wave32` (`Green16` + OE)|758783|161|864845970619248421394972672|105653097640026013163945989385486336|
|`32x r40_v3_oe_merge_back_wave32(1872,784,2048)`|453664|161|864845970619248421394972672|63168266668816725250840350045503488|
|**Exact Total (`p2_bool_ce_w_4b`)**|1212447|161|864845970619248421394972672|168821364308842738414786339430989824|

### DC-6: `p2_bool_oe_ctrl15`
`LFSR15` (`30g/it`); exact `w`-bit `ADD_w+UCMP_w=8*w+7` (`w=15:127`, `w=14:119`, `w=12:103`, `w=4:39`).
|Loop|Iters|g/it|Units|Sub|
|---|---:|---:|---:|---:|
|LFSR15 `bl`+32x`ef`|17152|30|864845970619248421394972672|445015142641840467712997138104320|
|sort 15b (`green,g,s`)|159759|127|864845970619248421394972672|17547199782360384586312208766468096|
|sort 14b (`p,k,b32,b16`)|20474|119|864845970619248421394972672|2107115911892560569377239787896832|
|sort 4b scalar (`t<k<=8`)|312335|39|864845970619248421394972672|10534744983101155272159552790855680|
|32x merge+copy/scan 12b|366368|103|864845970619248421394972672|32635744522074778981912234833215488|
|`check_hit_draw_core` 15b|18784|127|647472708000000000000000000|1544590173078144000000000000000000|
|**Tot**|-|-|-|64814410515148863877474233316540416|

### DC-7: `p2_bool_adj_a32`
Exact `0`-FN peeled `d=1..3` scanner (`verify_ledger_circuits_and_caps.py`: `eq_top(12b)=23 g`, `eq_lo(20b)=39 g`, shift-reg `6 g` -> `146 g/slot`, `mrg_k` word-enable select circuit), plus `10x` conservative `H1` `d>=4` extra `j`-iters (`E=2.842`), plus sequential `draw_t8` select circuit scan (`15 g/byte`) and `128` `H1`-tail-billed `a38_eval_one` (`42615 g`; no syntactic `eval_used` cap in C, theoretical max `16,384`).
|Sub-component|Count/unit|g/unit|Units tot|Subtotal (g)|
|---|---:|---:|---:|---:|
|`peel3` outer slots `0..2654` (`d=1..3`)|2655|146|27675071059815949484639125504|10727687794916456498730664219115520|
|`peel3` init (`t0,t1,t2` `eq_top`)|1|69|27675071059815949484639125504|1909579903127300514440099659776|
|`peel3` `H1` `d>=4` extra `j`-iters (`10x` margin)|29|165|27675071059815949484639125504|132425215021219318283998215536640|
|`draw_t8` sequential scan (`bi=0..16383`)|16384|15|647472708000000000000000000|159122892718080000000000000000000|
|`a38_eval_one` (`128` `H1`-tail billed/hit)|128|42615|647472708000000000000000000|3531782329781760000000000000000000|
|`check_hit_draw_core` match/d_a39 setup|1|184|647472708000000000000000000|119134978272000000000000000000|
|**Exact Total (`p2_bool_adj_a32`)**|-|-|-|14553046947318915117529102534311936|

### DC-8: `p2_bool_ef_decode`
Per-chunk EF unary decode over `g_ef_u.ch[ch]` (`B9`): 1-hot 5->32 decoder (`60g`/ch, `ch` fixed) + 528B x `504g`/B (`32:1` 8b `AND-XOR` mux; tot `266172g`/ch) + `4222` bit-steps x `48g`.
|Sub (`g_ef_u.ch`/`ch`)|Steps|g/step|Units|Sub|
|---|---:|---:|---:|---:|
|`decode_ef_chunk`: unary bits|4222|48|27675071059815949484639125504|5608519200698061058759026618138624|
|`decode_ef_chunk`: 1-hot `ch` mux tree|1|266172|27675071059815949484639125504|7366329014133330906225365313650688|
|`check_hit_draw_core`: bits+`eq32`|4222*48+1872*63|1|647472708000000000000000000|207574570403136000000000000000000|
|`check_hit_draw_core`: 1-hot `ch` mux tree|1|266172|647472708000000000000000000|172339105633776000000000000000000|
|**Tot**|-|-|-|13354761890868303964984391931789312|

### DC-15: `p2_bool_ef_peek_mux32`
Fixed-stride `g_ef_lo[ch*1872]` (`ch in 0..31`, only 32 compile-time offsets) inside `r40_v3_ef_peek_first_k` (L4366-L4368): `32:1` 16b mux tree word-enable select circuit (`read_gates(32,16)=1488g/call >= 1-hot 1,068g`).
|Sub (`g_ef_lo`)|g/call|Calls/batch|Batches|Sub|
|---|---:|---:|---:|---:|
|`ch*1872` 5->32 1-hot dec+16b mux|1488|32|864845970619248421394972672|41180505737006132833143018749952|
|*(1-hot AND-XOR equiv: `60+16*63=1068g`)*|1068|32|864845970619248421394972672|0|
|**Tot**|1488|32|864845970619248421394972672|41180505737006132833143018749952|

### DC-9: `p1_ctrl_wb_frame_direct`
P1 Class-77 `dc/wb/frame` (`3g`/bit; `uframe(K_f,Wa,Wr)=3(K_f-1)Wa+3K_fWr+3K_f`; `wd/ww/wf`=win, `sd/sw/sf`=sup; `w1_eq12_check_pk4` unifies `pk4`/`full` to `K_f=1`).
|Row|Cnt|g/i|Mult|Sub|
|---|---:|---:|---:|---:|
|wd:phase1_run_window: 2^39 loop/stop|549755813888|70|3008108726470868682|115760768282921130753669589893120|
|wd:w1_on_b11_hit: LFSR12/cache/4-pi|19786377461760|4|3008108726470868682|238078298831867091178933746401280|
|wd:w1_eq13_b13: LFSR12/2-way|158291019694080|19|3008108726470868682|9046975355610949464799482363248640|
|wd:krey32_init_val+half dispatch|8388608|3|3008108726470868682|75701534783230022378323968|
|wd:phase1_run_window: 128 sub/blk|128|12|3008108726470868682|4620455003859254295552|
|wd:phase1_run_window: ChaCha20 pairs|4194304|10|3008108726470868682|126169224638716703963873280|
|wd:krey32_init_val: 36-rnd ctrl|8388608|20|3008108726470868682|504676898554866815855493120|
|wd:w1_on_eq12_cb: f13 guards|2500000000000|8|3008108726470868682|60162174529417373640000000000000|
|wd:close_f12_inner: f12 guards|1000000000|12|3008108726470868682|36097304717650424184000000000|
|ww:phase1_run_window: state+coins|549755813888|152|3008108726470868682|251366239700057312493682538053632|
|ww:w1_on_b11_hit: LFSR12+flags|19786377461760|8|3008108726470868682|476156597663734182357867492802560|
|ww:w1_eq13_b13: LFSR12+ctx|158291019694080|38|3008108726470868682|18093950711221898929598964726497280|
|ww:krey32_init_val: half state|8388608|18|3008108726470868682|454209208699380134269943808|
|ww:phase1_run_window: ChaCha20 wb|4194304|32|3008108726470868682|403741518843893452684394496|
|ww:krey32_init_val: 18w state|8388608|64|3008108726470868682|1614966075375573810737577984|
|ww:w1_on_eq12_cb: g_surv_f12|2500000000000|48|3008108726470868682|360973047176504241840000000000000|
|ww:close_f12_inner: g_surv/f12|1000000000|64|3008108726470868682|192518958494135595648000000000|
|wf:krey32_init_val (1,256,576)|8388608|1731|1002702908823622894|14559928523307907637430976512|
|wf:chacha20_ctr_block (1,128,512)|4194304|1539|1002702908823622894|6472481223966166913346699264|
|wf:w1_run_outer_128x512 (1,128,64)|549755813888|195|1002702908823622894|107492141976998192842693190615040|
|wf:w1_on_b11_hit (1,64,32)|19786377461760|99|1002702908823622894|1964145965362903502226203407810560|
|wf:w1_eq13_b13 (1,104,0)|158291019694080|3|1002702908823622894|476156597663734182357867492802560|
|wf:w1_build_oc+make0+q7+m1+m2|1|717257390948352|1002702908823622894|719196072279155036283387078770688|
|wf:w1_on_f13_leaf+on_eq12_cb (1)|2500000000000|198|1002702908823622894|496337939867693332530000000000000|
|wf:close_f12_inner (1,96,32)|1000000000|99|1002702908823622894|99267587973538666506000000000|
|wf:phase1_run_window (2,192,32)|1|774|1002702908823622894|776092051429484119956|
|wf:w1_eq12_check_pk4 (1,160,32)|2500000000000|99|1002702908823622894|248168969933846666265000000000000|
|wf:w1_pk_step_free_4 (13x)|32500000000000|6|1002702908823622894|195527067220606464330000000000000|
|wf:w1_pk_step_fix_4 (18x)|45000000000000|6|1002702908823622894|270729785382378181380000000000000|
|wf:w1_eq12_check_full (1,160,32)|2500000000000|99|1002702908823622894|248168969933846666265000000000000|
|wf:sel8_u32 (2,288,32) f12|1000000000|1062|1002702908823622894|1064870489170687513428000000000|
|wf:w1_eq13_b14..b31 residual|2500000000000|702|1002702908823622894|1759743604985458178970000000000000|
|wf:b11/b13/b16..b29 loop-mux|1|66513387084692720|1002702908823622894|66693166705532980990866601147131680|
|sd:eq12|165000000000000000000|7348|162528|197052197760000000000000000000|
|sd:ext11|400000000000000000|120000000|162528|7801344000000000000000000000000|
|sd:bwe10|120000000000000000|64|162528|1248215040000000000000000|
|sd:eq10|8000000000000000|120000000|162528|156026880000000000000000000000|
|sd:s3c|300000000000000000|400000000|162528|19503360000000000000000000000000|
|sd:ch2|20000000000000000|200|162528|650112000000000000000000|
|sd:r5|20000000000000000|1600000000|162528|5200896000000000000000000000000|
|sd:SUP_HL_INC|165000000000000000000|4|162528|107268480000000000000000000|
|sw:eq12|165000000000000000000|14696|162528|394104395520000000000000000000|
|sw:ext11|400000000000000000|240000000|162528|15602688000000000000000000000000|
|sw:bwe10|120000000000000000|128|162528|2496430080000000000000000|
|sw:eq10|8000000000000000|240000000|162528|312053760000000000000000000000|
|sw:s3c|300000000000000000|14081327104|162528|686582979467673600000000000000000|
|sw:ch2|20000000000000000|400|162528|1300224000000000000000000|
|sw:r5|20000000000000000|4000000000|162528|13002240000000000000000000000000|
|sw:SUP_HL_INC|165000000000000000000|128|162528|3432591360000000000000000000|
|sf:eq12_run_chunk (4,96,32)|165000000000000000000|1429923|54176|12782138893920000000000000000000|
|sf:extract_lsbeq_fiber ext11|400000000000000000|6870676230|54176|148890302174592000000000000000000|
|sf:bw_step1 bwe10 (1,496,480)|120000000000000000|227913|54176|1481689762560000000000000000|
|sf:extract_lsbeq_fiber eq10|8000000000000000|6870676230|54176|2977806043491840000000000000000|
|sf:s3_step_fwd/bwd+scan_ch_s0_all|300000000000000000|16357821801|54176|265860406167292800000000000000000|
|sf:cheq2_exists+f6_step_fwd|20000000000000000|12579|54176|13629598080000000000000000|
|sf:solve_cheq2_f6+verify+sha256|20000000000000000|81000601158|54176|87765771366716160000000000000000|
|**Tot**|-|-|-|103090708189598060009969898179724980|

### DC-10: `p2_ctrl_wb_frame_direct`
P2 Class-77/78/94 `dc/wb/frame` + `8:1` 32b lane muxes (`672g`) + `28b` barrel (`600g`). 8/8 `MODE=3` helpers `ALWAYS_INLINE`.
|Row|Cnt|g/i|Mult|Sub|
|---|---:|---:|---:|---:|
|md:run_subwindow_p2: 15-rnd+setup|35184372088832|17|18435300659247|11026786125395417372785901568|
|md:v10_gen_batch: LFSR15+qlo/gi|140737488355328|16640|18435300659247|43173110853312881196037035786240|
|md:WAVE32/EF/cursor loop ctrl|140737488355328|876088|18435300659247|2273043530123628333009236454801408|
|md:run_sw_batch_p2: 32-ch loop|140737488355328|32|18435300659247|83025213179447848453917376512|
|md:run_chunk_p2: EF byte loop|140737488355328|16896|18435300659247|43837312558748463983668374798336|
|md:run_chunk_p2: cursor stages|140737488355328|83395|18435300659247|216371489159376666306701237944320|
|mw:run_subwindow_p2: b0/st15/swh|35184372088832|4928|18435300659247|3196470707408742165475818995712|
|mw:v10_store_one: draw_k/t8|140737488355328|655360|18435300659247|1700356365915091936336227870965760|
|mw:decode_ef+cursor: mrg_k|140737488355328|2854912|18435300659247|7407177419017619247664692662894592|
|mw:LFSR15+sort 15b/14b wb|140737488355328|2940301|18435300659247|7628722416773240258028178627362816|
|mw:sort 4b+mrg 12b+cur 11b wb|140737488355328|6560538|18435300659247|17021564563183388400005193670852608|
|mf:run_subwindow_p2 (1,192,32)|35184372088832|259|6145100219749|55998776597596335285324480512|
|mf:sha256_round_val+k40_at+s0_inv|35184372088832|238419|6145100219749|51548927867267647345141997371392|
|mf:run_sw_batch_p2 (1,1056,32)|140737488355328|99|6145100219749|85619751091305593718102294528|
|mf:sort16_green_one (1,64,0)|144115188075855872|3|6145100219749|2656806821742331150525356048384|
|mf:oe_sort_16384_wave32 (1,32,0)|140737488355328|3|6145100219749|2594537911857745264184918016|
|mf:run_chunk_p2 (1,1088,32)|4503599627370496|99|6145100219749|2739832034921778998979273424896|
|mf:r40_v3_load_b_q112 (1,192,32)|4503599627370496|99|6145100219749|2739832034921778998979273424896|
|mf:decode_ef_chunk (1,32,0)|4503599627370496|3|6145100219749|83025213179447848453917376512|
|mf:oe_merge_back_wave32 (1,32,0)|4503599627370496|3|6145100219749|83025213179447848453917376512|
|mf:find_next_a32_hit_peeled (1)|4503599627370496|99|6145100219749|2739832034921778998979273424896|
|sd:eq12|80000000000000000000000|7348|18|10581120000000000000000000000|
|sd:ext11|800000000000000000000|120000000|18|1728000000000000000000000000000|
|sd:bwe10|400000000000000000000|64|18|460800000000000000000000|
|sd:eq10|80000000000000000000|120000000|18|172800000000000000000000000000|
|sd:s3c|2000000000000000000000|400000000|18|14400000000000000000000000000000|
|sd:ch2|125000000000000000000|200|18|450000000000000000000000|
|sd:r5|125000000000000000000|1600000000|18|3600000000000000000000000000000|
|sd:SUP_HL_INC|83530000000000000000000|4|18|6014160000000000000000000|
|sw:eq12|80000000000000000000000|14696|18|21162240000000000000000000000|
|sw:ext11|800000000000000000000|240000000|18|3456000000000000000000000000000|
|sw:bwe10|400000000000000000000|128|18|921600000000000000000000|
|sw:eq10|80000000000000000000|240000000|18|345600000000000000000000000000|
|sw:s3c|2000000000000000000000|14081327104|18|506927775744000000000000000000000|
|sw:ch2|125000000000000000000|400|18|900000000000000000000000|
|sw:r5|125000000000000000000|4000000000|18|9000000000000000000000000000000|
|sw:SUP_HL_INC|83530000000000000000000|128|18|192453120000000000000000000|
|sf:eq12_run_chunk (4,96,32)|80000000000000000000000|1429923|6|686363040000000000000000000000|
|sf:extract_lsbeq_fiber ext11|800000000000000000000|6870676230|6|32979245904000000000000000000000|
|sf:bw_step1 bwe10 (1,496,480)|400000000000000000000|227913|6|546991200000000000000000000|
|sf:extract_lsbeq_fiber eq10|80000000000000000000|6870676230|6|3297924590400000000000000000000|
|sf:s3_step_fwd/bwd+scan_ch_s0_all|2000000000000000000000|16357821801|6|196293861612000000000000000000000|
|sf:cheq2_exists+f6_step_fwd|125000000000000000000|12579|6|9434250000000000000000000|
|sf:solve_cheq2_f6+verify+sha256|125000000000000000000|81000601158|6|60750450868500000000000000000000|
|sx:dc: check_hit_draw_core x3|107912118000000000000000000|56388|6|36509691058704000000000000000000|
|sx:dc: recon+confirm x3|125000000000000000000|1515|6|1136250000000000000000000|
|sx:wb: check_hit_draw_core x3|107912118000000000000000000|852576|6|552019691495808000000000000000000|
|sx:wb: confirm_full_collision x3|125000000000000000000|50688|6|38016000000000000000000000|
|sx:dc+wb: SUP_HL_INC hit+pair|143450004000000000000000000|396|6|340837209504000000000000000000|
|sx:fr: check_hit+eval+compress40|107912118000000000000000000|70452|6|45615747224016000000000000000000|
|sx:fr: recon+confirm+emit+c40|125000000000000000000|7819308|6|5864481000000000000000000000|
|sx:mux: p2_mem_r256_ab13 8:1|35537886000000000000000000|672|6|143288756352000000000000000000|
|sx:mux: rd_core_wlo 3x+28b|8274308784130621|2616|6|129873550675714227216|
|**Tot**|-|-|-|37868577906698648616375694792047632|

### Non-Inlined Helper `uframe(K_f,W_a,W_r)` Coverage (ptr=32b)
- **Hot `K_f>=2, W_a+W_r>=128`:** `sha256_round_val`(9,320,256=14619), `compress40_reg`(3,768,256=6921), `bw_lsb_step_u`(4,304,64=3516), `scan_ch_s0_all`(3,320,32=2217), `extract_lsbeq_fiber`(2,608,32=2022), `bitwave_lsb_exists_full`(2,416,32=1446), `bw_lsb_rev_step_u`(2,304,64=1302), `phase1_run_window`(2,160,32=1158), `sel8_u32`(2,288,32=1062), `bw_ext_fwd1`(2,96,64=678), `p1_ef_insert_core`(2,160,32=678).
- **Hot `K_f>=1, W_a+W_r>=64`:** `chacha20_ctr_block`(1,128,512=1539), `bw_step1`(1,496,480=1443), `sha256_k40_at`(7,32,32=1269), `eq12_run_chunk`(4,96,32=1260), `f6_step_fwd`(2,64,32=390), `emit_u32_be`(2,96,0=294), `s3_step_fwd`/`s3_step_bwd`(2,64,32), `solve_cheq2_f6`(1,224,96=291), `verify_phase1_core`(1,128,96=291), `bw_ext_rev1`(1,96,64=195), `check_hit_draw_core`(1,1120,32=99), `run_chunk_p2`(1,1088,32=99), `a38_eval_one`(1,1088,32=99), `run_sw_batch_p2`(1,1056,32=99), `reconstruct_and_confirm_core`(1,800,32=99), `extract_f12_bitslice_direct`(1,512,32=99), `run_subwindow_p2`(1,192,32=99), `r40_v3_load_b_q112`(1,192,32=99), `cheq2_exists`(1,192,32=99), `confirm_full_collision`(1,160,32=99), `w1_eq12_check_full`/`w1_eq12_check_pk4`(1,128,32=99), `close_f12_inner`(1,96,32=99), `r40_p2_find_next_a32_hit_peeled`(1,64,32=99), `confirm_emit_if_match`(1,32,32=99), `w1_build_oc`/`w1_make_p_blk_0`/`w1_run_outer_128x512`/`r40_v3_sort16_green_one`(1,64,0=3), `w1_delta_p_blk_q7`/`w1_delta_p_blk_m1`/`w1_delta_p_blk_m2`/`w1_on_f13_leaf`(1,96,0=3), `w1_on_b11_hit`/`w1_eq13_b13`(1,104,0=3), `w1_on_eq12_cb`(1,160,0=3), `r40_k86_v2_w1_attack`(1,256,32=99).
- **Cold/preproc (`DC-12`/`DC-9`):** `krey32_init_val`(1,256,576=1731), `pp_build_sheet`(4,96,32=1260), `pp_gf_add`(2,64,32=390), `pp_gf_get`(2,32,32=294), `pp_gf_set`(1,64,0=3), `pp_gf_solve`(3,32,32=489), `pp_carry_compat`(2,64,32=390), `r40_v10_s0_inv`(1,32,32=99). (`cold_CH`/`cold_MAJ`/`cold_S1`/`cold_S0`/`cold_ds0`/`w1_bw_lsb_step_u` are `ALWAYS_INLINE`, `0` uframe.)

### DC-11: `top_level_dispatcher`
One-time attack entry, 256-bit coin latch, `p1_ef_reset`, worst-case online global-EF `p1_ef_insert_core` shifts (`M*(M-1)/2` slots, `M*15680` bytes), `p1_ef_repack_per_chunk`, and P1/P2 dispatch.
|Top-Level Sub-item|Count|g/item|Subtotal (g)|
|---|---:|---:|---:|
|r40_k86_v2_w1_attack: entry|1|1458|1458|
|p1_ef_reset: glob+ci+base_hi|1|1170240|1170240|
|p1_ef_insert_core: slot shifts|1794214656|933|1674002274048|
|p1_ef_insert_core: byte shifts|939294720|85|79840051200|
|p1_ef_insert_core: uframe(2)|59904|678|40614912|
|p1_ef_repack_per_chunk: 125440b|1|16323264|16323264|
|collect+online_p2 dispatch|1|3233|3233|
|**Exact Total (`top_level_dispatcher`)**|-|-|1753900438355|

### DC-12: `preprocessing_path_witness_generation`
Exact runtime op/mem census (`Table SC-PRE`) derived programmatically from `preprocess_select_path_and_witness` (`preprocess_select_path_and_witness` (L1241-L1283)), `bind_preproc_sel` (`bind_preproc_sel` (L1284-L1317)), and `r40_v10_s0_inv` (`r40_v10_s0_inv` (L3432-L3442)) using `caps-v7` primitive caps (`pp_gf_get=5187`, `pp_gf_set=1953`, `pp_gf_add=265440`, `pp_gf_solve=191232`, `pp_gf_fixed_u=6323680`, `pp_build_sheet=16482375`). Fixed `O(1)` coin-independent differential trail and `B5_K20` mask constants are fully verified at runtime by these routines.
|Table SC-PRE Routine / Loop|Calls|g/call (exact op census)|Subtotal (g)|
|---|---:|---:|---:|
|preprocess_select_path_and_witness: sheet+solve|1|16673607|16673607|
|preprocess: 4x256 ring APM/k6 verify|1024|9406|9631744|
|bind_preproc_sel: 2x unpack+sheet|1|16488007|16488007|
|bind_preproc_sel: 512x dW12 checks|512|39294080|20118568960|
|bind_preproc_sel: 32x p cube checks|32|32971720|1055095040|
|r40_v10_s0_inv: 32x32 GF2 lookup|1|106208|106208|
|cold_preproc uframes (7 helpers)|1|62265039|62265039|
|**Exact Total (`preprocessing_path_witness_generation`)**|-|21278828605|21278828605|

### DC-13: `p2_out_w_stores_direct`
Conditional `g_r40_found = 1u` flag store & mux inside `confirm_emit_if_match` (billed syntactically at `N_P2_SUP * P2S_R5`; `256` `u8` stores to `g_r40_out_m0/m1` are billed separately in `p1_out_m0m1_w8_ab7`).
|Store Item|g/call|Syntactic Bound|Subtotal (g)|
|---|---:|---:|---:|
|`g_r40_found = 1u` mux + store|96|6*125000000000000000000|72000000000000000000000|
|*(Note: `g_r40_out_m0/m1` 256 u8 writes in `p1_out_m0m1_w8_ab7`)*|256*3326|6*125000000000000000000|0|
|**Exact Total (`p2_out_w_stores_direct`)**|96|750000000000000000000|72000000000000000000000|

### DC-14: `p2_bool_dyncursor_barrel`
Specialized `switch(ch)` `Q=112, WD=784, K=12` barrel-shift cursor (`r40_v3_load_b_q112` (L4370-L4436), `1` `do_st0` + `4` `do_st2` + `27` `do_st3`; `sd` aliasing `draw_k` word-enable select circuit, `mrg_k[0..1120]` scratch before `decode_ef_chunk`; `82409` `r40_v3_sel32` ops billed in `p2_int32_select`; `tail_bb=2.2953e-07 <= 1e-6`).
|Cursor Sub-item (per batch)|Count/batch|g/item|Batches tot|Subtotal (g)|
|---|---:|---:|---:|---:|
|load_b_q112: 12b < probes|201|36|864845970619248421394972672|6258025443400881577214022254592|
|load_b_q112: 12b >= guards|31|36|864845970619248421394972672|965168103211081238276789501952|
|load_b_q112: jstar += inc|201|36|864845970619248421394972672|6258025443400881577214022254592|
|load_b_q112: 0u - mask|31|32|864845970619248421394972672|857927202854294434023812890624|
|load_b_q112: ADD11+UCMP11|83162|95|864845970619248421394972672|6832620457820604035904628148142080|
|run_chunk_p2: ovf/rg check|32|251|864845970619248421394972672|6946442836013803320644420501504|
|**Exact Total (`p2_bool_dyncursor_barrel`)**|-|7925002|864845970619248421394972672|6853906046849484978052001215545344|

### TC: `target_compressions` Deterministic Multiplicity Bound Proof
- **All static call sites of `compress40_reg` in `r40_v3_k86_c32_dc.c` (exhaustive):** (1) L4563 inside `check_hit_draw_core` (L4546-L4587); (2) L1607 (`2` calls) inside `confirm_emit_if_match` (L1605-L1611).
- **Site (1) bound (`<= 1` call per A32 hit):** Multiplicity bound: at most 1 target compression per hit. Inside `check_hit_draw_core` (L4546-L4587), `hit_bi` is found with `break;` inside the loop (L4552), L4559 returns `0u` when no draw matches, and `compress40_reg(iv, b0)` (L4563) sits strictly outside the loop -> syntactically **at most 1 call per invocation**, gated by `while (g_p2s_a32_hit_hi < P2_SUP_A32_HIT_HI)` (`<= N_P2_SUP * P2S_A32_HIT = 647472708000000000000000000`).
- **Site (2) bound (`<= 128` calls per `P2S_R5`):** Inside `confirm_full_collision` (L1612-L1646) (L1641), `confirm_emit_if_match` (2 calls) is gated by `n_comp < R40_CAP_W15_COMP` (`64`), giving **at most 128 calls per invocation**. Inside `close_f12_inner` (L1647-L1732) (L1722), `confirm_full_collision` is gated strictly by `P12_OK_CH2()` (L1667, `g_p2s_r5_hi < P2_SUP_RECON_R5_HI`), giving a 100% syntactic bound `<= N_P2_SUP * P2S_R5 * 128 = 96000000000000000000000`.
- **Exact `target_compressions` Count:** `6*107912118000000000000000000*1 + 6*125000000000000000000*128 = 647568708000000000000000000` (`x 69058 = 44719799837064000000000000000000` g).

## Appendix D: Preprocessing Summary & Exact Ledger Totals
- **Preprocessing coverage:** `Table SC-PRE` (`DC-12`) covers 100% of runtime verification (`preprocess_select_path_and_witness` + `bind_preproc_sel` + `r40_v10_s0_inv`) totaling **`21278828605` g** (`preprocessing_log2 = 102.085613188480`).
- **External evaluation CSV exclusion:** `panel_1152_r40_b5_k20_2p39.csv` is strictly an external `H3/H6` statistical evaluation artifact and is never compiled into or read by `r40_v3_k86_c32_dc.c`.
- **Ledger summation:** `categories (97 rows) = 104053480808879296051461022934024983` + `direct_gate_components (15 rows) = 1085753051817717818086215106925432404` + `target_compressions (647568708000000000000000000 x 69058) = 44719799837064000000000000000000` = **`1189851252426434178137676129859457387`**, **`time_log2 = 103.943718324296`**.

## Standalone Freestanding C99 Source (`r40_v3_k86_c32_dc.c`)
SHA-256: `3b4e3246cb83e028352e562636cc1868fa444c93064e363c75394b03f904a45f` (244,366 bytes, 4,105 lines)
```c
/*
 * Standalone freestanding C99 engine: R=40 K86_128x512 v2 = 65,536 pairs (mem=20)
 * Winner-1 pure-scalar 0-table 0-BSS P1 + B5_K20 (128 free bits [10,24,10,26,28,30])
 * M=58368 (8x7296, drop (did,m4), 59b win_lo + 32b a39 + EF a38 = 13.652 B/core)
 * r40_k86_p2_v10.c.inc (MODE=3, C27Z=0, W14_FIXED=1, strict b0.w[14]=0x80000000u, 96b counter space)
 * r40_k86_ce_v2.c.inc (B=16384, WD=2944, hp=448, k_sort=18, k_mrg=18, front=0, compact=0, adj_m=6 trans, t=8b)
 * A16_M=0x9e3abeccu, E16_M=0xe1796865u, ca0=0x82d6288du, ce0=0xc614d226u, fac_s=0.92
 */
#include <stdint.h>
typedef uint8_t u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;

#define P1_SUPER_WINS 17592186044416ULL
#define P1_BLK_PAIRS 32768u
#define P1_KREY_OUTERS 65536u
/* ============================================================================
 * R=40 K86_128x512 v3.1 INTEGRATED ENGINE (derived from v4-hardened c0fc249f)
 *   - C=32, M=59904 (MC=1872), B=16384, Q=112, WD_OUT=784, P=2048, K=12/12
 *   - WIN_P1=2^39 (60b win_lo, 28b packed g_pay_whi[52416])
 *   - R40V3-D1 FIXED: Per-chunk l=16 EF (S=2350, 528 B/ch, tail=8.504e-09)
 *     + g_ef_base_hi[32] (64 B) -> ef_peek is 0 RAM reads, 0 ef_hi scan!
 *   - R40V3-D2/D3 FIXED: specialized switch(ch) Q=112 barrel-shift cursor
 *     (compile-time OFF_MIN/STAGES/probes/left-guard, clamped ch=31 right-guard,
 *      0 caller draw_k[_off_b-1/+WD] reads, BB+2^-12 tail=6.5522e-07 <= 1e-6)
 *   - Peeled d=1..3 exact 0-FN hit scanner (FN_adj == 0.0, arbitrary run lengths)
 *   - target_compressions CAP FIXED: <= 1 compress40_reg call per A32 hit
 *   - P1_PK_UFRAME_WIN KILLED: single w1_eq12_check_pk4 (K_f=1 free_4/fix_4/full)
 *   - P1_BR_LOOPS_WIN TIGHTENED: unrolled br=0,1 (+m2) via ctx->w/ctx->t
 *   - Config macros:
 *       R40_V3_PSUCC_MODE   : 0=no_trim (0.4182), 1=DKW-safe 0.3905 (def), 2=Beta16 0.3905
 *       R40_V3_USE_P1_11INL : 0=noinline (def), 1=ALWAYS_INLINE 9 K_f==1 P1 funcs
 *       R40_V3_USE_LFSR15   : 1=LFSR15+eq15 loop counters (def), 0=ADD15+UCMP15
 *       R40_V3_WAVE32_FAST  : 0=compacted BLK16/BLK8 (def), 1=restore BLK32/BLK16
 *       R40_V3_UNROLL_B11   : 0=pi loop in b11_hit (def), 1=unroll pi=0..3
 *       R40_V3_PEEL         : 3=d=1..3 peeled scanner (def), 2=d=1..2
 *       R40_V3_CUSTOM_P2_INC / R40_V3_CUSTOM_ADJ_INC : drop-in override hooks
 * ============================================================================ */
#ifndef R40_V3_PSUCC_MODE
#define R40_V3_PSUCC_MODE 1u
#endif
#ifndef R40_V3_USE_P1_11INL
#define R40_V3_USE_P1_11INL 0u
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
#define R40_V3_PEEL 3u
#endif
#define R40_V3_M 59904u
#define R40_V3_C 32u
#define R40_V3_B 16384u
#define R40_V3_WD 784u
#define R40_V3_P 2048u
#define R40_V3_K_SORT 12u
#define R40_V3_K_MRG 12u
#define R40_V3_CUR_Q 112u
#define R40_V3_LO_MASK ((1u << (32u - R40_V3_K_MRG)) - 1u)
#define R40_LFSR15_STEP(s_) ((u16)(((s_) >> 1u) | ((((s_) ^ ((s_) >> 1u)) & 1u) << 14u)))
#define R40_LFSR15_256 0x4800u
#define R40_LFSR15_528 0x1860u
#define R40_LFSR15_16384 0x4080u
#define R40_WIN_LO_BITS 60u
#define R40_WIN_HI_BITS (R40_WIN_LO_BITS - 32u)
#define R40_WIN_HI_MASK ((1u << R40_WIN_HI_BITS) - 1u)
#define R40_WIN_HI_SHIFT_LIM (32u - R40_WIN_HI_BITS)
#define R40_WIN_HI_WORDS 52416u
#define P1_WIN_SUBWINS 8u
#define P1_WIN_BLOCKS 16u
/* Per-block (2^32 outers, LFSR12 period 4095) deterministic Winner-1 caps (>= 1.13x on B5_K20: b11=31.85/o, b13=254.69/o!) */
#define P1_W1_CAP_B11_HI 0x02400000u
#define P1_W1_CAP_B13_HI 0x12000000u
#define P1_CAP_F13_WIN 2500000000000ULL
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
#define P2_SUP_A32_HIT_HI 107912118ULL
#define P2_SUP_A32_PAIR_HI 35537886ULL
#define P2_SUP_G1_CAP 8274308784130621ULL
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

/* Phase-2 geometry: kp=0, 4 batches x 16384 draws/sw, 32 chunks x 1872 = 59904 cores, Q=112 K=12 */
#define R40_BATCH_DRAWS 16384u
#define R40_CORE_CHUNKS 32u
#define R40_CHUNK_CORES 1872u
#define R40_WIN_CHUNK_D 784u
#define R40_MRG_ACTIVE 2656u
#define R40_MRG_VOFF 176u
#define R40_MRG_VTOT 2832u
#define R40_MAX_CORES 59904u
#define R40_SORT_PAD 65536u
#define R40_EF_BKTS 65536u
#define R40_EF_BKT_SPAN 2048u
#define R40_EF_GLOBAL_BYTES 15680u
#define R40_EF_N_BITS (R40_MAX_CORES + R40_EF_BKTS)
#define R40_EF_CH_MAX_SPAN 2350u
#define R40_EF_CH_BYTES 528u
#define R40_EF_TOT_BYTES (R40_CORE_CHUNKS * R40_EF_CH_BYTES)
#define R40_K_MACRO 35184372088832ULL
#define R40_CAP_W15_COMP 64u
#ifndef P1_G_WIN_HI
#define P1_G_WIN_HI 0x0000000000000000ULL
#define P1_G_WIN_LO 0x0D39F057D0A49780ULL
#endif
#ifndef R40_G_MACRO_HI
#define R40_G_MACRO_HI 0x0000000000000000ULL
#if R40_V3_PSUCC_MODE == 0u
#define R40_G_MACRO_LO 0x0000061D259FA277ULL
#elif R40_V3_PSUCC_MODE == 1u
#define R40_G_MACRO_LO 0x000005FED42FD2C0ULL
#elif R40_V3_PSUCC_MODE == 2u
#define R40_G_MACRO_LO 0x00000596C4840565ULL
#else
#error "R40_V3_PSUCC_MODE must be 0 (no trim), 1 (DKW-safe), or 2 (Beta16)"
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
#define K86_X14   0x1e020000u
#define K86_A16_M 0x9e3abeccu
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

/* Real Online Per-Chunk l=16 EF core store (0 B p1_a38_hi, R40V3-D1 eliminated!).
 * Phase 1 inserts online into flat g_ef_u.glob[15680] (0 transient span overflow).
 * End of Phase 1 converts ONCE via free scratch g_scr.p2.draw_k into g_ef_u.ch[32][528]
 * + g_ef_base_hi[32] (exact 32-ch Beta-Binomial union tail = 8.504e-09 <= 1e-6). */
static u32 g_pay_a39[R40_MAX_CORES] __attribute__((aligned(32)));
static u32 g_pay_wlo[R40_MAX_CORES] __attribute__((aligned(32)));
static u32 g_pay_whi[R40_WIN_HI_WORDS] __attribute__((aligned(32)));
static u16 g_ef_lo[R40_MAX_CORES] __attribute__((aligned(32)));
static union {
  u8 glob[R40_EF_TOT_BYTES];
  u8 ch[R40_CORE_CHUNKS][R40_EF_CH_BYTES];
} g_ef_u __attribute__((aligned(32)));
static u16 g_ef_base_hi[R40_CORE_CHUNKS] __attribute__((aligned(16)));
static u16 g_ef_ci_off[R40_CORE_CHUNKS] __attribute__((aligned(16)));
static u32 g_ncores=0u;
static u32 g_ef_hi_ovf=0u;

_Static_assert(R40_EF_GLOBAL_BYTES * 8u == R40_EF_N_BITS, "Global EF bitvector exact size");
_Static_assert(R40_EF_TOT_BYTES >= R40_EF_GLOBAL_BYTES, "Per-chunk EF union holds global Phase-1 EF");
_Static_assert(R40_EF_CH_BYTES * 8u >= R40_CHUNK_CORES + R40_EF_CH_MAX_SPAN + 1u, "Per-chunk EF bits");
_Static_assert(((R40_MAX_CORES * R40_WIN_HI_BITS + 31u) / 32u) == R40_WIN_HI_WORDS, "g_pay_whi exact size");

/* Phase-2 scratch (p1_a38_hi completely eliminated!) */
static struct {
  struct {
    u32 draw_k[R40_BATCH_DRAWS];
    u8  draw_t8[R40_BATCH_DRAWS];
    u32 mrg_k[R40_MRG_ACTIVE];
  } p2;
} g_scr __attribute__((aligned(32)));

static blk8_u32_t g_r11_r10_union[32] __attribute__((aligned(32)));
static blk8_u32_t g_s3_union[16] __attribute__((aligned(32)));
static u64 g_ext_reach[32] __attribute__((aligned(32)));
static u64 g_ext_valid[32] __attribute__((aligned(32)));
static u8 g_ext_stk_su[32] __attribute__((aligned(32)));
static u32 g_f6_vnext[32] __attribute__((aligned(32)));
static u8 g_f6_stk_su[32] __attribute__((aligned(32)));
static u64 g_win_f13=0ULL;
static u32 g_win_f12=0u;
static u32 g_w1_b11_l12=1u,g_w1_b11_hi=0u,g_w1_b13_l12=1u,g_w1_b13_hi=0u;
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

/* 60-bit win_lo packed accessors (32b g_pay_wlo + 28b packed g_pay_whi, 0 wasted bits!) */
ALWAYS_INLINE u64 rd_core_wlo(u32 idx){
  u32 lo = g_pay_wlo[idx];
  u32 bp = (idx & 31u) * R40_WIN_HI_BITS, wi = (idx >> 5u) * R40_WIN_HI_BITS + (bp >> 5u), sh = bp & 31u;
  u32 hi = (g_pay_whi[wi] >> sh) & R40_WIN_HI_MASK;
  if (sh > R40_WIN_HI_SHIFT_LIM) hi |= (g_pay_whi[wi + 1u] << (32u - sh)) & R40_WIN_HI_MASK;
  return (u64)lo | ((u64)hi << 32u);
}
ALWAYS_INLINE void wr_core_wlo(u32 idx, u64 wlo){
  g_pay_wlo[idx] = (u32)wlo;
  u32 hi = (u32)(wlo >> 32u) & R40_WIN_HI_MASK;
  u32 bp = (idx & 31u) * R40_WIN_HI_BITS, wi = (idx >> 5u) * R40_WIN_HI_BITS + (bp >> 5u), sh = bp & 31u;
  g_pay_whi[wi] = (g_pay_whi[wi] & ~(R40_WIN_HI_MASK << sh)) | (hi << sh);
  if (sh > R40_WIN_HI_SHIFT_LIM) { u32 r = 32u - sh; g_pay_whi[wi + 1u] = (g_pay_whi[wi + 1u] & ~(R40_WIN_HI_MASK >> r)) | (hi >> r); }
}
ALWAYS_INLINE u32 ef_get_bit_buf(const u8 *buf, u32 upos){
  u32 v = (u32)buf[upos >> 3u];
  u32 sb = upos & 7u;
  if (sb & 1u) v >>= 1u;
  if (sb & 2u) v >>= 2u;
  if (sb & 4u) v >>= 4u;
  return v & 1u;
}
LOCAL_NOINLINE void p1_ef_reset(void){
  for (u32 i = 0u; i < R40_EF_TOT_BYTES; i++) g_ef_u.glob[i] = 0u;
  for (u32 c = 0u; c < R40_CORE_CHUNKS; c++) { g_ef_ci_off[c] = 0u; g_ef_base_hi[c] = 0u; }
  g_ncores = 0u; g_ef_hi_ovf = 0u;
}
LOCAL_NOINLINE u32 p1_ef_insert_core(u64 win_lo, u32 a39, u32 a38, u32 allow_dup){
  if (g_ncores >= R40_MAX_CORES) return 0u;
  u32 hi = a38 >> 16u;
  u16 lo = (u16)a38;
  u32 ch = hi >> 11u;
  u32 cur_bkt = ch * R40_EF_BKT_SPAN;
  u32 ci = (u32)g_ef_ci_off[ch];
  u32 upos = ci + cur_bkt;
  u32 active_bits = g_ncores + R40_EF_BKTS;
  while (cur_bkt <= hi && upos < active_bits) {
    if (ef_get_bit_buf(g_ef_u.glob, upos)) {
      if (cur_bkt == hi) {
        if (!allow_dup && g_ef_lo[ci] == lo && g_pay_a39[ci] == a39) return 0u;
        if (g_ef_lo[ci] > lo) break;
      }
      ci++;
    } else {
      if (cur_bkt == hi) break;
      cur_bkt++;
    }
    upos++;
  }
  u32 ins_b = upos >> 3u, ins_bit = upos & 7u;
  u32 last_b = (g_ncores + R40_EF_BKTS) >> 3u;
  if (last_b >= R40_EF_GLOBAL_BYTES) last_b = R40_EF_GLOBAL_BYTES - 1u;
  for (u32 b = last_b; b > ins_b; b--) {
    g_ef_u.glob[b] = (u8)((g_ef_u.glob[b] << 1u) | (g_ef_u.glob[b - 1u] >> 7u));
  }
  {
    u8 lo_mask = (u8)((1u << ins_bit) - 1u);
    u8 old = g_ef_u.glob[ins_b];
    g_ef_u.glob[ins_b] = (u8)((old & lo_mask) | (1u << ins_bit) | ((old & (u8)~lo_mask) << 1u));
  }
  for (u32 i = g_ncores; i > ci; i--) {
    g_ef_lo[i] = g_ef_lo[i - 1u];
    g_pay_a39[i] = g_pay_a39[i - 1u];
    wr_core_wlo(i, rd_core_wlo(i - 1u));
  }
  g_ef_lo[ci] = lo;
  g_pay_a39[ci] = a39;
  wr_core_wlo(ci, win_lo);
  for (u32 c = ch + 1u; c < R40_CORE_CHUNKS; c++) g_ef_ci_off[c]++;
  g_ncores++;
  return 1u;
}
/* Convert flat global l=16 EF -> per-chunk l=16 EF (g_ef_u.ch[32][528] + g_ef_base_hi[32]).
 * Uses free scratch g_scr.p2.draw_k (65,536 B >= 15,680 B) -> zero overlap, zero extra BSS! */
LOCAL_NOINLINE void p1_ef_repack_per_chunk(void){
  u8 *tmp = (u8 *)g_scr.p2.draw_k;
  for (u32 i = 0u; i < R40_EF_GLOBAL_BYTES; i++) tmp[i] = g_ef_u.glob[i];
  for (u32 i = 0u; i < R40_EF_TOT_BYTES; i++) g_ef_u.glob[i] = 0u;
  u32 upos = 0u, cur_bkt = 0u, ci = 0u;
  while (ci < R40_MAX_CORES && upos < R40_EF_N_BITS) {
    if (ef_get_bit_buf(tmp, upos)) {
      u32 ch = ci / R40_CHUNK_CORES;
      u32 local_i = ci - ch * R40_CHUNK_CORES;
      if (local_i == 0u) g_ef_base_hi[ch] = (u16)cur_bkt;
      u32 delta = cur_bkt - (u32)g_ef_base_hi[ch];
      if (delta > R40_EF_CH_MAX_SPAN) { delta = R40_EF_CH_MAX_SPAN; g_ef_hi_ovf++; }
      u32 pos = local_i + delta;
      g_ef_u.ch[ch][pos >> 3u] |= (u8)(1u << (pos & 7u));
      ci++;
    } else {
      cur_bkt++;
    }
    upos++;
  }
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
ALWAYS_INLINE u32 krey32_stepN(krey32_t *s,u32 nb){
u32 m=(nb==32u)?0xFFFFFFFFu:((1u<<nb)-1u),sh=32u-nb;
u32 a65=(s->a2>>30u)|(s->a1<<2u),a92=(s->a2>>3u)|(s->a1<<29u);u32 a90=(s->a2>>5u)|(s->a1<<27u),a91=(s->a2>>4u)|(s->a1<<28u),a68=(s->a2>>27u)|(s->a1<<5u);u32 b68=(s->b2>>27u)|(s->b1<<5u),b83=(s->b2>>12u)|(s->b1<<20u);u32 b81=(s->b2>>14u)|(s->b1<<18u),b82=(s->b2>>13u)|(s->b1<<19u),b77=(s->b2>>18u)|(s->b1<<14u);u32 c65=(s->c2>>30u)|(s->c1<<2u),c110=(s->c3>>17u)|(s->c2<<15u);u32 c108=(s->c3>>19u)|(s->c2<<13u),c109=(s->c3>>18u)|(s->c2<<14u),c86=(s->c2>>9u)|(s->c1<<23u);u32 kw=s->k0,vw=s->v0;u32 t1=a65^a92,t2=b68^b83,t3=c65^c110^kw;u32 z=(t1^t2^t3)&m;u32 n1=(t1^(a90&a91)^b77^vw)&m;u32 n2=(t2^(b81&b82)^c86)&m;u32 n3=(t3^(c108&c109)^a68)&m;
s->a2=(s->a2>>nb)|(s->a1<<sh);s->a1=(s->a1>>nb)|(s->a0<<sh);s->a0=(s->a0>>nb)|(n3<<sh);
s->b2=(s->b2>>nb)|(s->b1<<sh);s->b1=(s->b1>>nb)|(s->b0<<sh);s->b0=(s->b0>>nb)|(n1<<sh);
s->c3=(s->c3>>nb)|(s->c2<<sh);s->c2=(s->c2>>nb)|(s->c1<<sh);s->c1=(s->c1>>nb)|(s->c0<<sh);s->c0=(s->c0>>nb)|(n2<<sh);
u32 rk0=(s->k0>>nb)|(s->k1<<sh),rk1=(s->k1>>nb)|(s->k2<<sh),rk2=(s->k2>>nb)|(s->k3<<sh),rk3=(s->k3>>nb)|(s->k0<<sh);s->k0=rk0;s->k1=rk1;s->k2=rk2;s->k3=rk3;
u32 rv0=(s->v0>>nb)|(s->v1<<sh),rv1=(s->v1>>nb)|(s->v2<<sh),rv2=(s->v2>>nb)|(s->v3<<sh),rv3=(s->v3>>nb)|(s->v0<<sh);s->v0=rv0;s->v1=rv1;s->v2=rv2;s->v3=rv3;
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
ALWAYS_INLINE u32 cold_S0(u32 x){ return S0(x);}
ALWAYS_INLINE u32 cold_S1(u32 x){ return S1(x);}
ALWAYS_INLINE u32 cold_MAJ(u32 a,u32 b,u32 c){ return MAJ(a,b,c);}
ALWAYS_INLINE u32 cold_CH(u32 e,u32 f,u32 g){ return CH(e,f,g);}
ALWAYS_INLINE u32 cold_ds0(u32 w,u32 d){ return ds0_add(w,d);}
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
u32 a17_t=(a17&~K86_CORE_XA)|(bL&K86_CORE_XA),e17_t=(e17&~K86_CORE_ME4_2Q)|K86_CORE_VE4_2Q;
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
ALWAYS_INLINE u32 eq13_step_force_rcb(u32 st6,u32 a1_mb,u32 a1_mx,u32 a2_mb,u32 a2_mx,u32 e1_cb,u32 e1_ce,u32 e2_cb,u32 e2_ce,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 brhs_b,u32 c_rhs,u32 ubit,u32 *out_rcb,u32 *out_ncr){
u32 c0=(st6>>2u)&1u,c1=(st6>>3u)&1u,c2=(st6>>4u)&1u,c3=(st6>>5u)&1u;u32 sa1=ba1+ubit+c0,sa2=ba2+ubit+c1,se1=be1+ubit+c2,se2=be2+ubit+c3;
u32 lhs=6u+(st6&3u)+(a1_mb^(a1_mx&(sa1&1u)))+(e2_cb^(e2_ce&(se2&1u)))-((a2_mb^(a2_mx&(sa2&1u)))+(e1_cb^(e1_ce&(se1&1u))));
u32 rbit=lhs&1u,rcb=rbit^brhs_b^c_rhs;*out_rcb=rcb;*out_ncr=(brhs_b+rcb+c_rhs)>>1u;
return ((((lhs-rbit)>>1u)-2u)&3u)|((sa1&2u)<<1u)|((sa2&2u)<<2u)|((se1&2u)<<3u)|((se2&2u)<<4u);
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
for (u32 hi3=0u;hi3<8u;hi3++){ u32 w=base|(hi3<<29u),r=w+dW;if(((cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r))==K_tgt&&n_found<out_cap){ wr_s3((base_off+n_found)&127u,w);n_found++;} }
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
LOCAL_NOINLINE root1_t solve_cheq2_f6(u32 er4,u32 el4,u32 e3,u32 ce2r_md6,u32 ce2l,u32 rhs,u32 dW6){
u32 ce1_w=ce2l,ce2_w=ce2r_md6,rhs_w=rhs,msk_w=P1_R5_MASK,ec1=el4&e3,ee1=~el4,ec2=er4&e3,ee2=~er4,cur=4u;root1_t res={0u,0u,0u};
for (u32 b=0u;b<32u;b++){ g_ext_reach[b]=(u64)cur;cur=f6_step_fwd(cur,pack_f6_flags(ce1_w,ce2_w,rhs_w,ec1,ee1,ec2,ee2,msk_w));if(!cur) return res;ce1_w=ror1(ce1_w);ce2_w=ror1(ce2_w);rhs_w=ror1(rhs_w);msk_w=ror1(msk_w);ec1=ror1(ec1);ee1=ror1(ee1);ec2=ror1(ec2);ee2=ror1(ee2);}
u32 vnext=cur;
for (u32 step=0u;step<32u;step++){ u32 b=31u-step;g_f6_vnext[b]=vnext;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);vnext=(u32)g_ext_reach[b]&f6_step_bwd(vnext,ce1_w&1u,ce2_w&1u,rhs_w&1u,ec1&1u,ee1&1u,ec2&1u,ee2&1u,msk_w&1u);}
if((vnext&4u)==0u) return res;
u32 sp=0u,acc=0u,vis=0u;g_f6_stk_su[0]=2u;
for (u32 iter=0u;iter<P1_W6_DFS_ITERS&&sp<=32u&&vis<P1_W6_DFS_CAP;iter++){
if(sp==32u){ vis++;u32 w6=0u-acc;if(((ds0_add(w6,dW6)+g_pre_dw14)&P1_FIBER_MASK)==0u){ res.ok=1u;res.w=w6;return res;} sp--;acc<<=1u;ce1_w=rol1(ce1_w);ce2_w=rol1(ce2_w);rhs_w=rol1(rhs_w);msk_w=rol1(msk_w);ec1=rol1(ec1);ee1=rol1(ee1);ec2=rol1(ec2);ee2=rol1(ee2);continue;}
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
u32 n9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,d9_p,K9,0u,P1_S3_CAP);
for (u32 i9=0u;i9<n9&&s3_tup<P1_S3_BTUP&&P12_OK_E10();i9++){
u32 w9=rd_s3(i9),w9_R=w9+d9_p,dW8=0u-cold_ds0(w9,d9_p),EL5=CE5_L-w9,ER5=CE5_R-w9_R,A1=EL5-T1_5_L;
u32 T1_4_L=AL4-cold_S0(AL3)-cold_MAJ(AL3,AL2,A1),T1_4_R=AR4-cold_S0(AR3)-cold_MAJ(AR3,AR2,A1);
u32 CE4_L=T1_8_L-cold_S1(EL7)-cold_CH(EL7,EL6,EL5)-SHA256_K40_8,CE4_R=T1_8_R-cold_S1(ER7)-cold_CH(ER7,ER6,ER5)-SHA256_K40_8;
if((CE4_R-CE4_L-dW8)!=(T1_4_R-T1_4_L)) continue;
u32 K8=(T1_7_R-T1_7_L)-(cold_S1(ER6)-cold_S1(EL6))-B31_DK;
if(mode_recon) SUP_HL_INC(g_p2s_s3c_lo,g_p2s_s3c_hi);else g_sup_s3_calls++;
u32 n8=scan_ch_s0_all(ER6,ER5,EL6,EL5,CE4_R,CE4_L,dW8,K8,32u,P1_S3_CAP);
for (u32 i8=0u;i8<n8&&s3_tup<P1_S3_BTUP&&P12_OK_E10();i8++){
u32 w8=rd_s3(32u+i8),w8_R=w8+dW8,dW7=B31_DK-cold_ds0(w8,dW8),EL4=CE4_L-w8,ER4=CE4_R-w8_R;
if((ER4-EL4)!=d4_p) continue;
u32 rhs6=(T1_5_R-T1_5_L)-(cold_S1(ER4)-cold_S1(EL4));if((rhs6&0x7Fu&P1_R5_MASK)!=0u) continue;
u32 A0_s4=EL4-T1_4_L,CE3_L=T1_7_L-cold_S1(EL6)-cold_CH(EL6,EL5,EL4)-SHA256_K40_7,CE3_R=T1_7_R-cold_S1(ER6)-cold_CH(ER6,ER5,ER4)-SHA256_K40_7;
if((CE3_R-CE3_L)!=dW7) continue;
u32 K7=(T1_6_R-T1_6_L)-(cold_S1(ER5)-cold_S1(EL5))+g_pre_dw15;
if(mode_recon) SUP_HL_INC(g_p2s_s3c_lo,g_p2s_s3c_hi);else g_sup_s3_calls++;
u32 n7=scan_ch_s0_all(ER5,ER4,EL5,EL4,CE3_R,CE3_L,dW7,K7,64u,P1_S3_CAP);
for (u32 i7=0u;i7<n7&&s3_tup<P1_S3_BTUP&&P12_OK_CH2();i7++){
u32 w7=rd_s3(64u+i7),w7_R=w7+dW7,dW6=0u-g_pre_dw15-cold_ds0(w7,dW7),E3=CE3_L-w7;
u32 CE2_L=T1_6_L-cold_S1(EL5)-cold_CH(EL5,EL4,E3)-SHA256_K40_6,CE2_R=T1_6_R-cold_S1(ER5)-cold_CH(ER5,ER4,E3)-SHA256_K40_6;
if((CE2_R-CE2_L)!=dW6) continue;
s3_tup++;
if(mode_recon) SUP_HL_INC(g_p2s_ch2_lo,g_p2s_ch2_hi);else g_sup_cheq2++;
if(!cheq2_exists(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6)) continue;
if(mode_recon) SUP_HL_INC(g_p2s_r5_lo,g_p2s_r5_hi);else g_sup_r5++;
root1_t r6=solve_cheq2_f6(ER4,EL4,E3,CE2_R-dW6,CE2_L,rhs6,dW6);if(!r6.ok) continue;
u32 w6=r6.w,w6_R=w6+dW6,E2=CE2_L-w6,dW5_res=rhs6-(cold_CH(ER4,E3,E2)-cold_CH(EL4,E3,E2));
u32 E1=(T1_5_L-cold_S1(EL4)-cold_CH(EL4,E3,E2)-SHA256_K40_5)-g_pre_w5_ref;
u32 E0=(T1_4_L-cold_S1(E3)-cold_CH(E3,E2,E1)-SHA256_K40_4)-g_pre_w4_ref;
g_recon_tmp.s4.w[0]=AL3;g_recon_tmp.s4.w[1]=AL2;g_recon_tmp.s4.w[2]=A1;g_recon_tmp.s4.w[3]=A0_s4;
g_recon_tmp.s4.w[4]=E3;g_recon_tmp.s4.w[5]=E2;g_recon_tmp.s4.w[6]=E1;g_recon_tmp.s4.w[7]=E0;
g_recon_tmp.wl.w[4]=g_pre_w4_ref;g_recon_tmp.wl.w[5]=g_pre_w5_ref;g_recon_tmp.wl.w[6]=w6;g_recon_tmp.wl.w[7]=w7;g_recon_tmp.wl.w[8]=w8;g_recon_tmp.wl.w[9]=w9;g_recon_tmp.wl.w[10]=w10;g_recon_tmp.wl.w[11]=w11;g_recon_tmp.wl.w[12]=g_surv_f12.w12;g_recon_tmp.wl.w[13]=g_surv_f12.w13;g_recon_tmp.wl.w[14]=w14_p;g_recon_tmp.wl.w[15]=g_pre_w15_l;
g_recon_tmp.wr.w[4]=g_pre_w4_ref+d4_p;g_recon_tmp.wr.w[5]=g_pre_w5_ref+dW5_res;g_recon_tmp.wr.w[6]=w6_R;g_recon_tmp.wr.w[7]=w7_R;g_recon_tmp.wr.w[8]=w8_R;g_recon_tmp.wr.w[9]=w9_R;g_recon_tmp.wr.w[10]=w10+g_pre_dw10;g_recon_tmp.wr.w[11]=w11+d11_val;g_recon_tmp.wr.w[12]=g_surv_f12.w12+d12_tw;g_recon_tmp.wr.w[13]=g_surv_f12.w13+d13_p;g_recon_tmp.wr.w[14]=w14_p+g_pre_dw14;g_recon_tmp.wr.w[15]=g_pre_w15_l+g_pre_dw15;
ver_res_t vr=verify_phase1_core(d12_tw,p5,did,m4);if(!vr.ok) continue;
if(mode_recon){ if(vr.A0==A0_tgt&&vr.B0==B0_tgt){ if(confirm_full_collision(A0_tgt,B0_tgt,d12_tw,d4_p,did)){ g_w1_stop=1u; return 1u; }} continue;}
u32 A39_cv=vr.A0-SHA256_IV_0,A38_cv=vr.B0-SHA256_IV_1;
(void)p1_ef_insert_core(g_surv_f12.win_lo,A39_cv,A38_cv,0u);
g_w1_stop=1u; return 1u;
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
/* Auto-generated by gen_k86_w1.py — R=40 K86_128x512 Winner 1 P1 Kernel (v2: 0-table, 0-varshift) */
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
ALWAYS_INLINE u32 w1_s0(u32 x) { return ((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u); }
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
    u32 w, t;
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
    oc->h_T9L=AL9-w1_S0(AL8); oc->h_T9R=AR9-w1_S0(AL8);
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

/* Unified K_f==1 Winner-1 eq12 checker: keeps exact b=0..5 u8 mod-64 fast-kill (~90.8% reject),
 * lazy-computes 32b upper words only when b==6u, and calls w1_pk_step_free_4 (K_f=1),
 * w1_pk_step_fix_4 (K_f=1), and w1_eq12_check_full (K_f=1) at EXACTLY 1 static site each! */
LOCAL_NOINLINE u32 w1_eq12_check_pk4(const w1_oc_t *oc, const w1_pb_t *pb, u32 w, u32 t) {
    u8 d12_6 = (u8)(4u | ((t&1u)<<3u) | (((t&1u)^1u)<<4u) | (((t>>1u)&1u)<<5u));
    u32 EL10=pb->EL10,ER10=pb->ER10,AL6=pb->AL6,AR6=pb->AR6;
    u8 EL9_8=(u8)((u8)pb->EL9 - 1u - (u8)w), ER9_8=(u8)((u8)pb->ER9 - 1u - (u8)w);
    u8 AL5_8=(u8)(EL9_8 - (u8)pb->T9L), AR5_8=(u8)(ER9_8 - (u8)pb->T9R);
    u8 al6_8=(u8)AL6, ar6_8=(u8)AR6, el10_8=(u8)EL10, er10_8=(u8)ER10;
    u8 T1_8_L8=(u8)((u8)oc->h_T1_8_L - (u8)(((u8)oc->AL7&(al6_8|AL5_8))|(al6_8&AL5_8)));
    u8 T1_8_R8=(u8)((u8)oc->h_T1_8_R - (u8)(((u8)oc->AR7&(ar6_8|AR5_8))|(ar6_8&AR5_8)));
    u8 CE8_L8=(u8)((u8)oc->h_CE8_L - (u8)(((u8)oc->EL11&el10_8)|((u8)(~(u8)oc->EL11)&EL9_8)));
    u8 CE8_R8=(u8)((u8)oc->h_CE8_R - (u8)(((u8)oc->ER11&er10_8)|((u8)(~(u8)oc->ER11)&ER9_8)));
    u8 s0r=(u8)((u8)(AR6>>2u)^(u8)(AR6>>13u)^(u8)(AR6>>22u));
    u8 s0l=(u8)((u8)(AL6>>2u)^(u8)(AL6>>13u)^(u8)(AL6>>22u));
    u8 s1r=(u8)((u8)(ER10>>6u)^(u8)(ER10>>11u)^(u8)(ER10>>25u));
    u8 s1l=(u8)((u8)(EL10>>6u)^(u8)(EL10>>11u)^(u8)(EL10>>25u));
    u8 rhs8=(u8)((u8)oc->h_rhs12 - (u8)(s0r - s0l) + (u8)(s1r - s1l));
    u32 CA1=(u32)(u8)(CE8_R8 - T1_8_R8 - d12_6 + 1u), CA2=(u32)(u8)(CE8_L8 - T1_8_L8 + 1u);
    u32 CE1=(u32)(u8)(CE8_R8 - d12_6 + 1u), CE2=(u32)(u8)(CE8_L8 + 1u), rhs12=(u32)rhs8;
    u32 a1m=(u32)(u8)(ar6_8&AR5_8), a1x=(u32)(u8)(ar6_8^AR5_8), a2m=(u32)(u8)(al6_8&AL5_8), a2x=(u32)(u8)(al6_8^AL5_8);
    u32 e1b=(u32)(u8)(er10_8&ER9_8), e2b=(u32)(u8)(el10_8&EL9_8);
    u32 e1e=(u32)(u8)(~er10_8), e2e=(u32)(u8)(~el10_8);
    u32 vv_u = (((u32)(t & 1u) ^ 1u) << 2u) | ((u32)((t >> 1u) & 1u) << 4u) | ((u32)((t >> 1u) & 1u) << 5u);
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
    u32 b = 1u;
    for (; b < 32u; b++) {
        if (b == 6u) {
            u32 d12=w1_k86_512_d12_from_t(t), did=w1_k86_512_did_from_t(t), d11=w1_k86_d11_from_did(did);
            vv_u=w1_k86_512_vv_u_from_t(t);
            u32 EL9=pb->EL9-1u-w, ER9=pb->ER9-1u-w;
            u32 AL5=EL9-pb->T9L, AR5=ER9-pb->T9R;
            u32 T1_8_L=oc->h_T1_8_L-w1_MAJ(oc->AL7,AL6,AL5);
            u32 T1_8_R=oc->h_T1_8_R-w1_MAJ(oc->AR7,AR6,AR5);
            u32 CE8_L=oc->h_CE8_L-w1_CH(oc->EL11,EL10,EL9);
            u32 CE8_R=oc->h_CE8_R-w1_CH(oc->ER11,ER10,ER9);
            rhs12=(oc->h_rhs12-(w1_S0(AR6)-w1_S0(AL6)))+((w1_S1(ER10)-w1_S1(EL10))+d11);
            CA1=(CE8_R-T1_8_R-d12)+1u; CA2=(CE8_L-T1_8_L)+1u; CE1=(CE8_R-d12)+1u; CE2=CE8_L+1u;
            a1m=AR6&AR5; a1x=AR6^AR5; a2m=AL6&AL5; a2x=AL6^AL5;
            e1b=ER10&ER9; e1e=~ER10; e2b=EL10&EL9; e2e=~EL10;
        }
        b1 ok = ((0x989A684Au >> b) & 1u)
            ? w1_pk_step_free_4(&s,_WB(CA1,b),_WB(CA2,b),_WB(CE1,b),_WB(CE2,b),(b1)!_WB(rhs12,b),_WB(a1m,b),_WB(a1x,b),_WB(a2m,b),_WB(a2x,b),_WB(e1b,b),_WB(e1e,b),_WB(e2b,b),_WB(e2e,b))
            : w1_pk_step_fix_4(&s,_WB(CA1,b),_WB(CA2,b),_WB(CE1,b),_WB(CE2,b),(b1)!_WB(rhs12,b),_WB(a1m,b),_WB(a1x,b),_WB(a2m,b),_WB(a2x,b),_WB(e1b,b),_WB(e1e,b),_WB(e2b,b),_WB(e2e,b),_WB(vv_u,b));
        if (!ok) return s.ovf ? w1_eq12_check_full(oc,pb,w,t) : 0u;
    }
    return 1u;
}

static const w1_pb_t *g_w1_cur_pb = 0;
P1_SINGLE_INL void w1_on_f13_leaf(w1_dfs_ctx_t *ctx, u32 w, u32 t) {
    if (g_w1_stop) return;
    ctx->f13_cnt++;
    if (w1_eq12_check_pk4(ctx->oc, ctx->pb, w, t)) {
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

LOCAL_NOINLINE void w1_eq13_b13(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t);

LOCAL_NOINLINE void w1_eq13_b14(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b15(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b16(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b17(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b18(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b19(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b20(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b21(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b22(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b23(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b24(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b25(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b26(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

P1_SINGLE_INL void w1_eq13_b27(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b28(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b29(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b30(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b31(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2);

LOCAL_NOINLINE void w1_eq13_b31(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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

LOCAL_NOINLINE void w1_eq13_b30(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->w = w|((u32)wb<<30u); ctx->t = t|((u32)rcb<<8u); w1_eq13_b31(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

LOCAL_NOINLINE void w1_eq13_b29(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->t = t;
    if (ok1) {
      b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w | (1u << 29u);
      w1_eq13_b30(ctx,nq1,nq0,ca1&ba1,ca2&ba2,ce1&be1,ce2&be2,ncr1,ncr2);
    }
    if (ok0) {
      b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
      b1 u1=A1^B1, v1=u1^nC1;
      b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w;
      w1_eq13_b30(ctx,nq1,nq0,ca1|ba1,ca2|ba2,ce1|be1,ce2|be2,ncr1,ncr2);
    }
}

LOCAL_NOINLINE void w1_eq13_b28(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->w = w|((u32)wb<<28u); ctx->t = t; w1_eq13_b29(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b27(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->t = t;
    if (ok1) {
      b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w | (1u << 27u);
      w1_eq13_b28(ctx,nq1,nq0,ca1&ba1,ca2&ba2,ce1&be1,ce2&be2,ncr1,ncr2);
    }
    if (ok0) {
      b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
      b1 u1=A1^B1, v1=u1^nC1;
      b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w;
      w1_eq13_b28(ctx,nq1,nq0,ca1|ba1,ca2|ba2,ce1|be1,ce2|be2,ncr1,ncr2);
    }
}

P1_SINGLE_INL void w1_eq13_b26(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->w = w|((u32)wb<<26u); ctx->t = t; w1_eq13_b27(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b25(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->w = w|((u32)wb<<25u); ctx->t = t|((u32)rcb_ref<<7u); w1_eq13_b26(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

LOCAL_NOINLINE void w1_eq13_b24(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->w = w|((u32)wb<<24u); ctx->t = t; w1_eq13_b25(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b23(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->t = t;
    if (ok1) {
      b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w | (1u << 23u);
      w1_eq13_b24(ctx,nq1,nq0,ca1&ba1,ca2&ba2,ce1&be1,ce2&be2,ncr1,ncr2);
    }
    if (ok0) {
      b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
      b1 u1=A1^B1, v1=u1^nC1;
      b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w;
      w1_eq13_b24(ctx,nq1,nq0,ca1|ba1,ca2|ba2,ce1|be1,ce2|be2,ncr1,ncr2);
    }
}

LOCAL_NOINLINE void w1_eq13_b22(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->w = w|((u32)wb<<22u); ctx->t = t|((u32)rcb_ref<<6u); w1_eq13_b23(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b21(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->t = t;
    if (ok1) {
      b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w | (1u << 21u);
      w1_eq13_b22(ctx,nq1,nq0,ca1&ba1,ca2&ba2,ce1&be1,ce2&be2,ncr1,ncr2);
    }
    if (ok0) {
      b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
      b1 u1=A1^B1, v1=u1^nC1;
      b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w;
      w1_eq13_b22(ctx,nq1,nq0,ca1|ba1,ca2|ba2,ce1|be1,ce2|be2,ncr1,ncr2);
    }
}

LOCAL_NOINLINE void w1_eq13_b20(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->w = w|((u32)wb<<20u); ctx->t = t; w1_eq13_b21(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

P1_SINGLE_INL void w1_eq13_b19(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->t = t;
    if (ok1) {
      b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w | (1u << 19u);
      w1_eq13_b20(ctx,nq1,nq0,ca1&ba1,ca2&ba2,ce1&be1,ce2&be2,ncr1,ncr2);
    }
    if (ok0) {
      b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
      b1 u1=A1^B1, v1=u1^nC1;
      b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w;
      w1_eq13_b20(ctx,nq1,nq0,ca1|ba1,ca2|ba2,ce1|be1,ce2|be2,ncr1,ncr2);
    }
}

LOCAL_NOINLINE void w1_eq13_b18(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->w = w|((u32)wb<<18u); ctx->t = t; w1_eq13_b19(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

LOCAL_NOINLINE void w1_eq13_b17(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    if (!ctx->pb18_ok) { w1_delta_p_blk_m2(oc, pb, &ctx->pb18); ctx->pb18_ok = 1; }
    { const w1_pb_t *sv_pb = ctx->pb; u32 sv_m4 = ctx->m4;
      if (ok1) {
        b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
        b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
        ctx->w = w | (1u << 17u); ctx->t = t;
        ctx->pb = sv_pb; ctx->m4 = sv_m4;
        w1_eq13_b18(ctx,nq1,nq0,ca1&ba1,ca2&ba2,ce1&be1,ce2&be2,ncr1,ncr2);
        ctx->w = w | (1u << 17u); ctx->t = t;
        ctx->pb = &ctx->pb18; ctx->m4 = sv_m4 | 2u;
        w1_eq13_b18(ctx,nq1,nq0,ca1&ba1,ca2&ba2,ce1&be1,ce2&be2,ncr1,ncr2);
      }
      if (ok0) {
        b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
        b1 u1=A1^B1, v1=u1^nC1;
        b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
        b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
        ctx->w = w; ctx->t = t;
        ctx->pb = sv_pb; ctx->m4 = sv_m4;
        w1_eq13_b18(ctx,nq1,nq0,ca1|ba1,ca2|ba2,ce1|be1,ce2|be2,ncr1,ncr2);
        ctx->w = w; ctx->t = t;
        ctx->pb = &ctx->pb18; ctx->m4 = sv_m4 | 2u;
        w1_eq13_b18(ctx,nq1,nq0,ca1|ba1,ca2|ba2,ce1|be1,ce2|be2,ncr1,ncr2);
      }
      ctx->pb = sv_pb; ctx->m4 = sv_m4;
    }
}

P1_SINGLE_INL void w1_eq13_b16(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->t = t | ((u32)rcb << 5u);
    if (ok1) {
      b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w | (1u << 16u);
      w1_eq13_b17(ctx,nq1,nq0,ca1&ba1,ca2&ba2,ce1&be1,ce2&be2,ncr1,ncr2);
    }
    if (ok0) {
      b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
      b1 u1=A1^B1, v1=u1^nC1;
      b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w;
      w1_eq13_b17(ctx,nq1,nq0,ca1|ba1,ca2|ba2,ce1|be1,ce2|be2,ncr1,ncr2);
    }
}

P1_SINGLE_INL void w1_eq13_b15(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->w = w|((u32)wb<<15u); ctx->t = t; w1_eq13_b16(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

LOCAL_NOINLINE void w1_eq13_b14(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2) {
    u32 w = ctx->w, t = ctx->t;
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
    ctx->w = w|((u32)wb<<14u); ctx->t = t; w1_eq13_b15(ctx,nq1,nq0,nca1,nca2,nce1,nce2,ncr1,ncr2);
}

LOCAL_NOINLINE void w1_eq13_b13(w1_dfs_ctx_t *ctx, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || g_w1_b13_hi >= P1_W1_CAP_B13_HI) return;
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
    { b1 rbit=t2_0^q0, rc_pb=rbit^bc, rcb_ref=rc_pb^dc;
      b1 ncr1=d_and|(rcb_ref&dc), ncr2=b_and|(rc_pb&bc);
      b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^(q0&t2_0), t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w | 0x2000u; ctx->t = t | ((u32)rcb_ref << 4u);
      w1_eq13_b14(ctx,nq1,nq0,ca1&ba1,ca2&ba2,ce1&be1,ce2&be2,ncr1,ncr2); }
    { b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e;
      b1 u1=A1^B1, v1=u1^nC1, u2=v1^nD1;
      b1 rbit=u2^q0, rc_pb=rbit^bc, rcb_ref=rc_pb^dc;
      b1 ncr1=d_and|(rcb_ref&dc), ncr2=b_and|(rc_pb&bc);
      b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^(q0&u2), t3_=q1^c1_;
      b1 nq0=t3_^c2_, nq1=(q1&c1_)|(t3_&c2_);
      ctx->w = w; ctx->t = t | ((u32)rcb_ref << 4u);
      w1_eq13_b14(ctx,nq1,nq0,ca1|ba1,ca2|ba2,ce1|be1,ce2|be2,ncr1,ncr2); }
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
ALWAYS_INLINE void w1_step_b12_pi(w1_fib_t *f, const w1_pb_t *bp, w1_pb_t *bp13, b1 *m1_ok,
                                  w1_pb_t *pb18_0, b1 *m2_0, w1_pb_t *pb18_1, b1 *m2_1,
                                  u32 pv, b1 pq1, b1 pq0, b1 pca1, b1 pca2, b1 pce1, b1 pce2, b1 pcr1, b1 pcr2,
                                  u32 w, u32 t) {
    const w1_oc_t *oc = f->oc;
    b1 t1t=_WB(t,1), t2t=_WB(t,2), t3t=_WB(t,3), p8=(b1)((t1t&t2t)^t3t), c8=(b1)(p8^(t1t&t2t&t3t));
    b1 rcb=(b1)!c8, dp_b=_WB(bp->dp,12), br_b=_WB(oc->brhs,12);
    b1 s1b=rcb^dp_b^pcr1, nr=(b1)!(br_b^s1b^pcr2);
    b1 a1m=_WB(bp->a1m,12), a1x=_WB(bp->a1x,12), a2m=_WB(bp->a2m,12), a2x=_WB(bp->a2x,12);
    b1 e1b=_WB(bp->e1b,12), e1e=_WB(oc->e1e,12), e2b=_WB(bp->e2b,12), e2e=_WB(oc->e2e,12);
    b1 ba1=_WB(bp->ca1,12), ba2=_WB(bp->ca2,12), be1=_WB(bp->ER9,12), be2=_WB(bp->EL9,12);
    b1 s_a1=pca1^ba1, s_a2=pca2^ba2, s_e1=pce1^be1, s_e2=pce2^be2;
    b1 A0=a1m^(a1x&s_a1), B0=e2b^(e2e&s_e2), nC0=(b1)!(a2m^(a2x&s_a2)), nD0=(b1)!(e1b^(e1e&s_e1));
    b1 t1_0=A0^B0, s1_0=t1_0^nC0, t2_0=s1_0^nD0;
    b1 ok1=t2_0^pq0^nr, ok0=ok1^(a1x^a2x^e1e^e2e);
    if (!(ok1|ok0)) return;
    if (!(*m1_ok)) { w1_delta_p_blk_m1(oc,bp,bp13); *m1_ok=1; }
    w1_dfs_ctx_t *ctx = f->ctx;
    ctx->p = pv; ctx->p0 = (b1)(pv&1u); ctx->np0 = (b1)!ctx->p0; ctx->p1 = (b1)f->p1;
    b1 q0_nr=pq0&nr;
    b1 ncr1=(dp_b&pcr1)|(rcb&(dp_b^pcr1));
    b1 ncr2=(br_b&pcr2)|(s1b&(br_b^pcr2));
    for (u32 br = 0u; br < 2u; br++) {
        if (!(br ? ok0 : ok1)) continue;
        b1 nq1, nq0, ca1_, ca2_, ce1_, ce2_; u32 nw;
        if (!br) {
            b1 c1_=(A0&B0)|(t1_0&nC0), c2_=(s1_0&nD0)^q0_nr, t3_=pq1^c1_;
            nq0=t3_^c2_; nq1=(pq1&c1_)|(t3_&c2_);
            ca1_=pca1&ba1; ca2_=pca2&ba2; ce1_=pce1&be1; ce2_=pce2&be2; nw=w|0x1000u;
        } else {
            b1 A1=A0^a1x, B1=B0^e2e, nC1=nC0^a2x, nD1=nD0^e1e, u1=A1^B1, v1=u1^nC1;
            b1 c1_=(A1&B1)|(u1&nC1), c2_=(v1&nD1)^q0_nr, t3_=pq1^c1_;
            nq0=t3_^c2_; nq1=(pq1&c1_)|(t3_&c2_);
            ca1_=pca1|ba1; ca2_=pca2|ba2; ce1_=pce1|be1; ce2_=pce2|be2; nw=w;
        }
        for (u32 m0 = 0u; m0 < 2u; m0++) {
            w1_pb_t *pb18_p = m0 ? pb18_1 : pb18_0;
            b1 *m2_p = m0 ? m2_1 : m2_0;
            ctx->pb = m0 ? bp13 : bp; ctx->m4 = m0; ctx->pb18_ok = *m2_p;
            if (*m2_p) ctx->pb18 = *pb18_p;
            w1_eq13_b13(ctx, nq1, nq0, ca1_, ca2_, ce1_, ce2_, ncr1, ncr2, nw, t);
            if (!*m2_p && ctx->pb18_ok) { *pb18_p = ctx->pb18; *m2_p = 1; }
        }
    }
}

LOCAL_NOINLINE void w1_on_b11_hit(w1_fib_t *f, b1 q1, b1 q0, b1 ca1, b1 ca2, b1 ce1, b1 ce2, b1 cr1, b1 cr2, u32 w, u32 t) {
    if (g_w1_stop || g_w1_b11_hi >= P1_W1_CAP_B11_HI) return;
    LFSR12_TICK(g_w1_b11_l12, g_w1_b11_hi);
    if (!f->p2_ok) { w1_delta_p_blk_p2(f->oc, &f->b00, &f->bp_p2); f->p2_ok = 1; }
    if (!f->p09_ok) { w1_delta_p_blk_p09(f->oc, &f->b00, f->p00^9u, &f->bp_p09); f->p09_ok = 1; }
    if (!f->p09p2_ok) { w1_delta_p_blk_p2(f->oc, &f->bp_p09, &f->bp_p09_p2); f->p09p2_ok = 1; }
#if R40_V3_UNROLL_B11
    #define _W1_B12_PI(pi_) do { \
      const w1_pb_t *bp_ = ((pi_)==0u)?&f->b00:((pi_)==1u)?&f->bp_p2:((pi_)==2u)?&f->bp_p09:&f->bp_p09_p2; \
      w1_pb_t *bp13_ = ((pi_)==0u)?&f->bp13_0:((pi_)==1u)?&f->bp13_1:((pi_)==2u)?&f->bp13_2:&f->bp13_3; \
      b1 *m1_ = ((pi_)==0u)?&f->m1_0:((pi_)==1u)?&f->m1_1:((pi_)==2u)?&f->m1_2:&f->m1_3; \
      w1_pb_t *p180_ = ((pi_)==0u)?&f->pb18_00:((pi_)==1u)?&f->pb18_10:((pi_)==2u)?&f->pb18_20:&f->pb18_30; \
      b1 *m20_ = ((pi_)==0u)?&f->m2_00:((pi_)==1u)?&f->m2_10:((pi_)==2u)?&f->m2_20:&f->m2_30; \
      w1_pb_t *p181_ = ((pi_)==0u)?&f->pb18_01:((pi_)==1u)?&f->pb18_11:((pi_)==2u)?&f->pb18_21:&f->pb18_31; \
      b1 *m21_ = ((pi_)==0u)?&f->m2_01:((pi_)==1u)?&f->m2_11:((pi_)==2u)?&f->m2_21:&f->m2_31; \
      u32 pv_ = ((pi_)==0u)?f->p00:((pi_)==1u)?(f->p00|4u):((pi_)==2u)?(f->p00^9u):((f->p00^9u)|4u); \
      w1_step_b12_pi(f,bp_,bp13_,m1_,p180_,m20_,p181_,m21_,pv_,q1,q0,ca1,ca2,ce1,ce2,cr1,cr2,w,t); \
    } while (0)
    _W1_B12_PI(0u); _W1_B12_PI(1u); _W1_B12_PI(2u); _W1_B12_PI(3u);
    #undef _W1_B12_PI
#else
    for (u32 pi = 0u; pi < 4u; pi++) {
      const w1_pb_t *bp_ = (pi==0u)?&f->b00:(pi==1u)?&f->bp_p2:(pi==2u)?&f->bp_p09:&f->bp_p09_p2;
      w1_pb_t *bp13_ = (pi==0u)?&f->bp13_0:(pi==1u)?&f->bp13_1:(pi==2u)?&f->bp13_2:&f->bp13_3;
      b1 *m1_ = (pi==0u)?&f->m1_0:(pi==1u)?&f->m1_1:(pi==2u)?&f->m1_2:&f->m1_3;
      w1_pb_t *p180_ = (pi==0u)?&f->pb18_00:(pi==1u)?&f->pb18_10:(pi==2u)?&f->pb18_20:&f->pb18_30;
      b1 *m20_ = (pi==0u)?&f->m2_00:(pi==1u)?&f->m2_10:(pi==2u)?&f->m2_20:&f->m2_30;
      w1_pb_t *p181_ = (pi==0u)?&f->pb18_01:(pi==1u)?&f->pb18_11:(pi==2u)?&f->pb18_21:&f->pb18_31;
      b1 *m21_ = (pi==0u)?&f->m2_01:(pi==1u)?&f->m2_11:(pi==2u)?&f->m2_21:&f->m2_31;
      u32 pv_ = (pi==0u)?f->p00:(pi==1u)?(f->p00|4u):(pi==2u)?(f->p00^9u):((f->p00^9u)|4u);
      w1_step_b12_pi(f,bp_,bp13_,m1_,p180_,m20_,p181_,m21_,pv_,q1,q0,ca1,ca2,ce1,ce2,cr1,cr2,w,t);
    }
#endif
}

LOCAL_NOINLINE void w1_run_fiber(w1_fib_t *f) {
    const w1_oc_t *oc = f->oc;
    const w1_pb_t *pb0 = f->pb0;
    const w1_pb_t *pq7 = f->pq7;
    b1 q7 = (b1)f->q7, p1 = (b1)f->p1;
    for (u32 w0=0u;w0<2u;w0++){ b1 q1_1,q0_1,a1_1,a2_1,e1_1,e2_1,r1_1,r2_1;
      if(!w1_eq13_lo_b0(oc,pb0,(b1)w0,&q1_1,&q0_1,&a1_1,&a2_1,&e1_1,&e2_1,&r1_1,&r2_1)) continue;
    for (u32 w1=0u;w1<2u;w1++){ b1 q1_2,q0_2,a1_2,a2_2,e1_2,e2_2,r1_2,r2_2;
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

LOCAL_NOINLINE u32 phase1_run_window(u64 win_lo, u32 mode_recon, u32 A0_tgt, u32 B0_tgt) {
  g_win_f13 = 0ULL; g_win_f12 = 0u; g_w1_stop = 0u;
  for (u32 sub = 0u; sub < P1_WIN_SUBWINS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; sub++) {
    for (u32 blk = 0u; blk < P1_WIN_BLOCKS && !g_w1_stop && g_win_f12 < P1_CAP_F12_BW; blk++) {
      g_w1_b11_l12 = 1u; g_w1_b11_hi = 0u; g_w1_b13_l12 = 1u; g_w1_b13_hi = 0u;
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
            w1_cb_ud_t ud = {win_lo, mode_recon, A0_tgt, B0_tgt, &oc};
            w1_dfs_ctx_t ctx = {0};
            ctx.on_eq12 = w1_on_eq12_cb; ctx.ud = &ud;
            w1_run_outer_128x512(&oc, &ctx);
          }
        }
      }
    }
  }
  return g_w1_stop ? (mode_recon ? g_r40_found : 1u) : 0u;
}

/* Pad partial Phase-1 fill (if < M) and repack global l=16 EF -> per-chunk l=16 EF! */
LOCAL_NOINLINE void phase1_sort_and_pack_ef(void) {
  if (g_ncores == 0u) return;
  if (g_ncores < R40_MAX_CORES) {
    u32 upos = 0u, bkt0 = 0u;
    while (upos < g_ncores + R40_EF_BKTS && !ef_get_bit_buf(g_ef_u.glob, upos)) { bkt0++; upos++; }
    u32 a38_0 = (bkt0 << 16u) | (u32)g_ef_lo[0];
    u32 a39_0 = g_pay_a39[0];
    u64 wlo_0 = rd_core_wlo(0u);
    while (g_ncores < R40_MAX_CORES) {
      (void)p1_ef_insert_core(wlo_0, a39_0, a38_0, 1u);
    }
  }
  p1_ef_repack_per_chunk();
}
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void) {
  p1_ef_reset();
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
#define R40_V10_PACK_T8 1u
#define R40_V10_DRAW_K_ARR g_scr.p2.draw_k
#define R40_V10_DRAW_T8_ARR g_scr.p2.draw_t8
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

static u32 r40_v10_s0_inv(u32 y){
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
ALWAYS_INLINE u32 r40_v10_a39_hit_no_iv0(blk16_t b0, u32 w15){
  u32 a = 0x6a09e667u, b = 0xbb67ae85u, c = 0x3c6ef372u, d = 0xa54ff53au;
  u32 e = 0x510e527fu, f = 0x9b05688cu, g = 0x1f83d9abu, h = 0x5be0cd19u;
  u32 w0=b0.w[0],w1=b0.w[1],w2=b0.w[2],w3=b0.w[3],w4=b0.w[4],w5=b0.w[5],w6=b0.w[6],w7=b0.w[7];
  u32 w8=b0.w[8],w9=b0.w[9],w10=b0.w[10],w11=b0.w[11],w12=b0.w[12],w13=b0.w[13],w14=b0.w[14],w15c=w15;
  static const u32 KT[40] = {
    0x428a2f98u, 0x71374491u, 0xb5c0fbcfu, 0xe9b5dba5u, 0x3956c25bu, 0x59f111f1u, 0x923f82a4u, 0xab1c5ed5u,
    0xd807aa98u, 0x12835b01u, 0x243185beu, 0x550c7dc3u, 0x72be5d74u, 0x80deb1feu, 0x9bdc06a7u, 0xc19bf174u,
    0xe49b69c1u, 0xefbe4786u, 0x0fc19dc6u, 0x240ca1ccu, 0x2de92c6fu, 0x4a7484aau, 0x5cb0a9dcu, 0x76f988dau,
    0x983e5152u, 0xa831c66du, 0xb00327c8u, 0xbf597fc7u, 0xc6e00bf3u, 0xd5a79147u, 0x06ca6351u, 0x14292967u,
    0x27b70a85u, 0x2e1b2138u, 0x4d2c6dfcu, 0x53380d13u, 0x650a7354u, 0x766a0abbu, 0x81c2c92eu, 0x92722c85u
  };
  for (u32 r = 0u; r < 39u; r++){
    u32 wr = w0;
    u32 t1 = h + R40_V10_S1(e) + R40_V10_CH(e,f,g) + KT[r] + wr;
    u32 t2 = R40_V10_S0(a) + R40_V10_MAJ(a,b,c);
    h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2;
    u32 wn = R40_V10_s1(w14) + w9 + R40_V10_s0(w1) + w0;
    w0=w1;w1=w2;w2=w3;w3=w4;w4=w5;w5=w6;w6=w7;w7=w8;w8=w9;w9=w10;w10=w11;w11=w12;w12=w13;w13=w14;w14=w15c;w15c=wn;
  }
  /* Fused W[39] + K[39] directly into a39 (no IV[0] added since DM subtracts IV[0]!) */
  return h + R40_V10_S1(e) + R40_V10_CH(e,f,g) + KT[39] + w0 + R40_V10_S0(a) + R40_V10_MAJ(a,b,c);
}

#if R40_V10_PACK_ORIG
#define R40_V10_STORE_PAIR_ORIG(bil, bih, ll, lh, hi_l, hi_h, sh) do { \
  g_draw_orig_lo[(bil) >> 1u] = ((ll) & 0xFFFFu) | (((lh) & 0xFFFFu) << 16u); \
  (hi_l) |= (((ll) >> 16u) & 0xFu) << (sh); \
  (hi_h) |= (((lh) >> 16u) & 0xFu) << (sh); \
} while(0)
#endif
ALWAYS_INLINE void r40_v10_store_one(u32 bi, u32 a38){
  R40_V10_DRAW_K_ARR[bi] = a38;
#if R40_V10_PACK_T8
  R40_V10_DRAW_T8_ARR[bi] = (u8)(a38 & 0xFFu);
#endif
}

ALWAYS_INLINE void r40_v10_gen_batch_draws(sw_hoist_t sw, u32 batch_off){
  r40_v10_batch_hoist_t bh = r40_v10_hoist_batch(sw, batch_off);
  u32 ef31 = (bh.ef15_x >> 31u) & 1u, ab31 = (bh.ab15_x >> 31u) & 1u;
#if R40_V3_USE_LFSR15
  u16 _ls_bl = 1u;
  for (u32 bl = 0u; _ls_bl != R40_LFSR15_256; bl++, _ls_bl = R40_LFSR15_STEP(_ls_bl)){
#else
  for (u32 bl = 0u; bl < 256u; bl++){
#endif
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
      for (u32 b1 = 0u; b1 < 2u; b1++){
        r40_v10_r16_st_t st1 = b1 ? r40_v10_r16_step(&st2, 1u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st2;
#if R40_V10_PACK_ORIG
        u32 lp0=0u,lp1=0u,lp2=0u,lp3=0u,lp4=0u,lp5=0u,lp6=0u,lp7=0u;
#endif
        for (u32 b0 = 0u; b0 < 2u; b0++){
          r40_v10_r16_st_t sq0 = b0 ? r40_v10_r16_step(&st1, 0u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st1;
          u32 qlo = (b2 << 2u) | (b1 << 1u) | b0;
          r40_v10_sub_hoist_t sh = r40_v10_hoist_sub3(&bh, batch_off, bl18, &lin_bl, qlo << 26u);
          /* Build 4 q_hi_lo states (bits 29,30) + 4 signed-magnitude k=5 states (bit 31) */
          r40_v10_lin12_t lq = sh.lin0;
          for (u32 gi = 0u; gi < 8u; gi++){
            /* Exact 3-bit Gray sequence: 0,1,3,2,6,7,5,4 */
            u32 qhi = gi ^ (gi >> 1u);
            if (gi == 1u || gi == 3u || gi == 5u || gi == 7u) r40_v10_flip_q3(&lq);
            else if (gi == 2u || gi == 6u) r40_v10_flip_q4(&lq);
            else if (gi == 4u) r40_v10_flip_q5(&lq);
            r40_v10_r16_st_t sqh = sq0;
            if (qhi & 2u) sqh = r40_v10_r16_step(&sqh, 4u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
            if (qhi & 1u) sqh = r40_v10_r16_step(&sqh, 3u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
            u32 e17g = sqh.e17, a17g = sqh.a17;
            if (qhi & 4u) r40_v10_r16_k5(&sqh, ef31, ab31, &e17g, &a17g);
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
          for (u32 b1 = 0u; b1 < 2u; b1++){
            r40_v10_r16_st_t st1 = b1 ? r40_v10_r16_step(&st2, 1u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st2;
            for (u32 b0 = 0u; b0 < 2u; b0++){
              r40_v10_r16_st_t stq = b0 ? r40_v10_r16_step(&st1, 0u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st1;
              u32 ql = (b4 << 4u) | (b3 << 3u) | (b2 << 2u) | (b1 << 1u) | b0;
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
          for (u32 b1 = 0u; b1 < 2u; b1++){
            r40_v10_r16_st_t st1 = b1 ? r40_v10_r16_step(&st2, 1u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x) : st2;
            r40_v10_r16_st_t st1o = r40_v10_r16_step(&st1, 0u, bh.f15, bh.a15, bh.ef15_x, bh.ab15_x);
            u32 qa = (b4 << 4u) | (b3 << 3u) | (b2 << 2u) | (b1 << 1u);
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
#endif /* R40_V3_CUSTOM_P2_INC */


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

#define R40_CE_MC 7296u
#define R40_CE_WD 2944u
#define R40_CE_K_SORT 18u
#define R40_CE_K_MRG 18u
#define R40_CE_MRG_FRONT 0u
#define R40_CE_SORT_COMPACT 0u
#define R40_CE_BATCH_DRAWS 16384u
#define R40_CE_MRG_P 8192u
#define R40_CE_DRAW_K_ARR g_scr.p2.draw_k
#define R40_CE_MRG_K_ARR g_scr.p2.mrg_k
/*
 * Drop-in freestanding C99 Batcher / XOR-masked CAS / transitive adj_m header
 * for R=40 K86_128x512 v2 (EF 13.64 B/c, M=58,368, C=8, mc=7,296, B=16,384, t=8b).
 * Generated by emit_r40_ce_v2.py.
 *
 * Exact 2-input Boolean DAG costs (BFS-proven optimal MSB & payload slices):
 *   CAS(k_cmp, 32) = 3*k_cmp + 4*32 - 3 = 3*k_cmp + 125 g/CE
 *     k=18: 179 g/CE | k=15: 170 g/CE | k=16: 173 g/CE | k=19: 182 g/CE | k=32: 221 g/CE
 *   Green(16)=60 + Batcher oddeven_sort(16384) = 758,783 CEs
 *   oe_front(7296,2496) = 60,673 CEs (vs oe_back 61,185, -512 CEs/ch!)
 *   oe_front(7296,2560) = 61,121 CEs (vs oe_back 61,633, -512 CEs/ch!)
 *   oe_front(7296,2944) = 63,745 CEs (vs oe_back 64,641, -896 CEs/ch!)
 *   find_next_a32_hit_adj6_trans = 213 g/slot @ k=18 (vs 383 g/slot naive, -44.4%, 0-FN exact!)
 *
 * Zero local arrays, zero dynamic indexing, pure C99.
 */
/* === INTEGRATED R=40 v3.1: K=12 WAVE32 + Q=112 Specialized Cursor + Peeled d=1..3 === */
#ifndef R40_V3_OE_NOINLINE
#define R40_V3_OE_NOINLINE LOCAL_NOINLINE
#endif
#ifndef R40_CE_K_MRG
#define R40_CE_K_MRG R40_V3_K_MRG
#endif
#ifndef R40_CE_EQ_TOP_SH
#define R40_CE_EQ_TOP_SH (32u - R40_V3_K_MRG)
#endif
#ifndef R40_CE_MRG_ACTIVE
#define R40_CE_MRG_ACTIVE R40_MRG_ACTIVE
#endif
#ifndef R40_CE_MRG_K_ARR
#define R40_CE_MRG_K_ARR g_scr.p2.mrg_k
#endif
/*
 * Compact -O2-safe R=40 v3 C=32 Wavefront-Fused Batcher OE Sort(16384) + Merge(1856, 960, 2048)
 * + 4x EF zeroing/load + exact adj_m=6.
 *
 * Uses K_f=1 void static-noinline helpers (3 g/call frame mux!) so -O2 .text stays SMALL
 * (<= ~4.5 KiB, fitting comfortably inside the 1,048,576 B mem=20 PEAK_RAM ceiling!)
 * while cutting OE_SRT_ITERS from 185,858 -> ~18,400 (-90.1%!) and C=32 OE_MRG_ITERS
 * from 130,752 -> ~18,900 (-85.5%!).
 */
#ifndef R40_V3_OE4X_WAVE32_C32_C_INC
#define R40_V3_OE4X_WAVE32_C32_C_INC

#include <stdint.h>

#ifndef R40_V3_M
#define R40_V3_M 59392u
#endif
#ifndef R40_V3_C
#define R40_V3_C 32u
#endif
#ifndef R40_V3_B
#define R40_V3_B 16384u
#endif
#ifndef R40_V3_WD
#define R40_V3_WD 960u
#endif
#ifndef R40_V3_P
#define R40_V3_P 2048u
#endif
#ifndef R40_V3_K_SORT
#define R40_V3_K_SORT 12u
#endif
#ifndef R40_V3_K_MRG
#define R40_V3_K_MRG 12u
#endif
#ifndef R40_V3_ADJ_M
#define R40_V3_ADJ_M 6u
#endif

#define R40_V3_MC (R40_V3_M / R40_V3_C)
#define R40_V3_MRG_ACTIVE (R40_V3_MC + R40_V3_WD)
#define R40_V3_VOFF (R40_V3_P - R40_V3_MC)
#define R40_V3_VTOT (R40_V3_P + R40_V3_WD)
#define R40_V3_EF_BKTS 65536u
#define R40_V3_BKT_SPAN (R40_V3_EF_BKTS / R40_V3_C)
#define R40_V3_EF_HI_BYTES ((R40_V3_M + R40_V3_EF_BKTS + 7u) / 8u)
#define R40_V3_SORT_SH (32u - R40_V3_K_SORT)
#define R40_V3_MRG_SH  (32u - R40_V3_K_MRG)

_Static_assert((R40_V3_B % 64u) == 0u, "B must be mult of 64");
_Static_assert((R40_V3_MRG_ACTIVE % 32u) == 0u, "MRG_ACTIVE must be mult of 32 for wave32");
_Static_assert((R40_V3_VOFF % 16u) == 0u && ((R40_V3_VTOT) % 16u) == 0u, "voff/vtot mod 16");

#ifndef R40_V3_OE_NOINLINE
#define R40_V3_OE_NOINLINE static __attribute__((noinline))
#endif

#define R40_V3_BLK8(OP, b, st) do { \
  OP((b)+0u,(b)+0u+(st)); OP((b)+1u,(b)+1u+(st)); OP((b)+2u,(b)+2u+(st)); OP((b)+3u,(b)+3u+(st)); \
  OP((b)+4u,(b)+4u+(st)); OP((b)+5u,(b)+5u+(st)); OP((b)+6u,(b)+6u+(st)); OP((b)+7u,(b)+7u+(st)); \
} while (0)
#define R40_V3_BLK16(OP, b, st) do { R40_V3_BLK8(OP,(b),(st)); R40_V3_BLK8(OP,(b)+8u,(st)); } while (0)
#define R40_V3_BLK32(OP, b, st) do { R40_V3_BLK16(OP,(b),(st)); R40_V3_BLK16(OP,(b)+16u,(st)); } while (0)
#define R40_V3_K4(OP, b) do { OP((b)+0u,(b)+4u); OP((b)+1u,(b)+5u); OP((b)+2u,(b)+6u); OP((b)+3u,(b)+7u); } while (0)
#define R40_V3_K2(OP, b) do { OP((b)+0u,(b)+2u); OP((b)+1u,(b)+3u); } while (0)

#define R40_V3_SORT16_GREEN(OP, g) do { \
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
} while (0)

#define R40_V3_WAVE32_STEP(OP, b) do { \
  R40_V3_BLK8(OP, (b)+8u, 8u); R40_V3_BLK8(OP, (b)+24u, 8u); \
  R40_V3_K4(OP, (b)+4u); R40_V3_K4(OP, (b)+12u); R40_V3_K4(OP, (b)+20u); R40_V3_K4(OP, (b)+28u); \
  R40_V3_K2(OP, (b)+2u); R40_V3_K2(OP, (b)+6u); R40_V3_K2(OP, (b)+10u); R40_V3_K2(OP, (b)+14u); \
  R40_V3_K2(OP, (b)+18u); R40_V3_K2(OP, (b)+22u); R40_V3_K2(OP, (b)+26u); R40_V3_K2(OP, (b)+30u); \
  OP((b)+1u,(b)+2u); OP((b)+3u,(b)+4u); OP((b)+5u,(b)+6u); OP((b)+7u,(b)+8u); \
  OP((b)+9u,(b)+10u); OP((b)+11u,(b)+12u); OP((b)+13u,(b)+14u); OP((b)+15u,(b)+16u); \
  OP((b)+17u,(b)+18u); OP((b)+19u,(b)+20u); OP((b)+21u,(b)+22u); OP((b)+23u,(b)+24u); \
  OP((b)+25u,(b)+26u); OP((b)+27u,(b)+28u); OP((b)+29u,(b)+30u); OP((b)+31u,(b)+32u); \
} while (0)

#define R40_V3_WAVE32_EPILOGUE(OP, b) do { \
  R40_V3_BLK8(OP, (b)+8u, 8u); \
  R40_V3_K4(OP, (b)+4u); R40_V3_K4(OP, (b)+12u); R40_V3_K4(OP, (b)+20u); \
  R40_V3_K2(OP, (b)+2u); R40_V3_K2(OP, (b)+6u); R40_V3_K2(OP, (b)+10u); R40_V3_K2(OP, (b)+14u); \
  R40_V3_K2(OP, (b)+18u); R40_V3_K2(OP, (b)+22u); R40_V3_K2(OP, (b)+26u); \
  OP((b)+1u,(b)+2u); OP((b)+3u,(b)+4u); OP((b)+5u,(b)+6u); OP((b)+7u,(b)+8u); \
  OP((b)+9u,(b)+10u); OP((b)+11u,(b)+12u); OP((b)+13u,(b)+14u); OP((b)+15u,(b)+16u); \
  OP((b)+17u,(b)+18u); OP((b)+19u,(b)+20u); OP((b)+21u,(b)+22u); OP((b)+23u,(b)+24u); \
  OP((b)+25u,(b)+26u); OP((b)+27u,(b)+28u); OP((b)+29u,(b)+30u); \
} while (0)

/* Branchless exact CAS on top k_cmp bits (swaps full 32-bit key). */
ALWAYS_INLINE void r40_v3_cas_top(uint32_t *arr, uint32_t i, uint32_t j, uint32_t sh) {
    uint32_t a = arr[i], b = arr[j];
    uint32_t sw = (uint32_t)((b >> sh) < (a >> sh));
    uint32_t m = (a ^ b) & (0u - sw);
    arr[i] = a ^ m;
    arr[j] = b ^ m;
}

#define R40_V3_CAS_D(i, j) r40_v3_cas_top(arr, (i), (j), R40_V3_SORT_SH)
#define R40_V3_CAS_M(i, j) r40_v3_cas_top(arr, (i), (j), R40_V3_MRG_SH)

/* Single shared WAVE32 helper for both sort & merge (when K_SORT==K_MRG, 1 copy in .text!
 * K_f=2, W_a=32, W_r=0 -> uframe = 102 g/call vs ~18,000 g/call body = 0.57%!). */

/* Single shared BLK32 helper (1 copy in .text!). */
R40_V3_OE_NOINLINE void r40_v3_sort16_green_one(uint32_t *arr, uint32_t g) {
    R40_V3_SORT16_GREEN(R40_V3_CAS_D, g);
}

R40_V3_OE_NOINLINE void r40_v3_oe_sort_16384_wave32(uint32_t *arr) {
    for (uint32_t g = 0u; g != R40_V3_B; g += 16u) r40_v3_sort16_green_one(arr, g);
    for (uint32_t p = 16u; p <= (R40_V3_B >> 1u); p <<= 1u) {
        uint32_t blk = p << 1u;
        for (uint32_t g = 0u; g != R40_V3_B; g += blk) {
            for (uint32_t k = p; k >= 1u; k >>= 1u) {
                uint32_t lim = blk - k, step = k << 1u;
                for (uint32_t s = (k == p) ? 0u : k; s < lim; s += step) {
                    uint32_t base = g + s, t = 0u;
                    if (k >= 16u) {
                        for (; t + 32u <= k; t += 32u) R40_V3_BLK32(R40_V3_CAS_D, base + t, k);
                        for (; t != k; t += 16u) R40_V3_BLK16(R40_V3_CAS_D, base + t, k);
                    } else {
                        for (; t < k; t++) R40_V3_CAS_D(base + t, base + t + k);
                    }
                }
            }
        }
    }
}

R40_V3_OE_NOINLINE void r40_v3_oe_merge_back_wave32(uint32_t *arr) {
    const uint32_t voff = R40_V3_VOFF, vtot = R40_V3_VTOT;
    for (uint32_t k = R40_V3_P; k >= 1u; k >>= 1u) {
        uint32_t lim = (R40_V3_P << 1u) - k, step = k << 1u;
        for (uint32_t s = (k == R40_V3_P) ? 0u : k; s < lim; s += step) {
            uint32_t v_lo = (s < voff) ? voff : s;
            uint32_t v_hi = s + k;
            if (v_hi + k > vtot) v_hi = (vtot > k) ? (vtot - k) : 0u;
            if (v_hi > v_lo) {
                uint32_t p0 = v_lo - voff, p1 = v_hi - voff;
                if (k >= 16u) {
                    for (; p0 + 16u <= p1; p0 += 16u) R40_V3_BLK16(R40_V3_CAS_M, p0, k);
                }
                for (; p0 + 8u <= p1; p0 += 8u)   R40_V3_BLK8(R40_V3_CAS_M, p0, k);
                for (; p0 != p1; p0++)            R40_V3_CAS_M(p0, p0 + k);
            }
        }
    }
    _Static_assert(R40_V3_SORT_SH == R40_V3_MRG_SH, "shared tail assumes K_SORT == K_MRG");
    /* wave32 k=8..1 folded inline above */
}


#endif /* R40_V3_OE4X_WAVE32_C32_C_INC */

/* === R40V3-D1/D2/D3-FIXED Q=112, K=12, WD=784 Specialized Dynamic Cursor ===
 * - Exact Beta-Binomial + 2^-12 quantization union tail = 6.5522e-07 <= 1e-6!
 * - Zero runtime OFF_MIN[ch]/STAGES[ch] reads, zero runtime probe indices!
 * - Zero caller draw_k[_off_b-1/+WD] reads!
 * - ch=31 right-guard clamped cleanly (idx < B ? sd[idx]>>sh : 0x10000u) -> 0 OOB!
 * - Right-guard shifts as 1 extra word inside the exact same 2/3 barrel stages!
 * - Uses mrg_k[0..MC-1] as scratch BEFORE decode_ef_chunk(ch) (max_ol = 1,121 <= 1,872). */
static u32 g_r40_v3_cur_ovf = 0u;

ALWAYS_INLINE u32 r40_v3_sel32(u32 a, u32 b, u32 mask) {
  return a ^ ((a ^ b) & mask);
}

/* R40V3-D1 FIXED: 0 RAM reads, 0 ef_hi scan! Per-chunk g_ef_base_hi[ch] + g_ef_lo[ch * MC]. */
ALWAYS_INLINE u32 r40_v3_ef_peek_first_k(u32 ch) {
  return (((u32)g_ef_base_hi[ch] << 16u) | (u32)g_ef_lo[ch * R40_V3_MC]) >> R40_V3_MRG_SH;
}

LOCAL_NOINLINE u32 r40_v3_load_b_q112(
    u32 *mrg_k, const u32 *sd, u32 ch, u32 k_lo, u32 *out_ovf_lo, u32 *out_rg_key)
{
  u32 om = 0u, jstar = 0u, k_lo_sh = k_lo << R40_V3_MRG_SH;
  switch (ch) {
  case 0u: om = 0u; *out_ovf_lo = 0u; goto do_st0;
  case 1u: om = 373u;     jstar += (u32)(sd[484u] < k_lo_sh);     jstar += (u32)(sd[596u] < k_lo_sh);     jstar += (u32)(sd[708u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[372u] >= k_lo_sh);     goto do_st2;
  case 2u: om = 829u;     jstar += (u32)(sd[940u] < k_lo_sh);     jstar += (u32)(sd[1052u] < k_lo_sh);     jstar += (u32)(sd[1164u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[828u] >= k_lo_sh);     goto do_st2;
  case 3u: om = 1300u;     jstar += (u32)(sd[1411u] < k_lo_sh);     jstar += (u32)(sd[1523u] < k_lo_sh);     jstar += (u32)(sd[1635u] < k_lo_sh);     jstar += (u32)(sd[1747u] < k_lo_sh);     jstar += (u32)(sd[1859u] < k_lo_sh);     jstar += (u32)(sd[1971u] < k_lo_sh);     jstar += (u32)(sd[2083u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[1299u] >= k_lo_sh);     goto do_st3;
  case 4u: om = 1780u;     jstar += (u32)(sd[1891u] < k_lo_sh);     jstar += (u32)(sd[2003u] < k_lo_sh);     jstar += (u32)(sd[2115u] < k_lo_sh);     jstar += (u32)(sd[2227u] < k_lo_sh);     jstar += (u32)(sd[2339u] < k_lo_sh);     jstar += (u32)(sd[2451u] < k_lo_sh);     jstar += (u32)(sd[2563u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[1779u] >= k_lo_sh);     goto do_st3;
  case 5u: om = 2265u;     jstar += (u32)(sd[2376u] < k_lo_sh);     jstar += (u32)(sd[2488u] < k_lo_sh);     jstar += (u32)(sd[2600u] < k_lo_sh);     jstar += (u32)(sd[2712u] < k_lo_sh);     jstar += (u32)(sd[2824u] < k_lo_sh);     jstar += (u32)(sd[2936u] < k_lo_sh);     jstar += (u32)(sd[3048u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[2264u] >= k_lo_sh);     goto do_st3;
  case 6u: om = 2754u;     jstar += (u32)(sd[2865u] < k_lo_sh);     jstar += (u32)(sd[2977u] < k_lo_sh);     jstar += (u32)(sd[3089u] < k_lo_sh);     jstar += (u32)(sd[3201u] < k_lo_sh);     jstar += (u32)(sd[3313u] < k_lo_sh);     jstar += (u32)(sd[3425u] < k_lo_sh);     jstar += (u32)(sd[3537u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[2753u] >= k_lo_sh);     goto do_st3;
  case 7u: om = 3247u;     jstar += (u32)(sd[3358u] < k_lo_sh);     jstar += (u32)(sd[3470u] < k_lo_sh);     jstar += (u32)(sd[3582u] < k_lo_sh);     jstar += (u32)(sd[3694u] < k_lo_sh);     jstar += (u32)(sd[3806u] < k_lo_sh);     jstar += (u32)(sd[3918u] < k_lo_sh);     jstar += (u32)(sd[4030u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[3246u] >= k_lo_sh);     goto do_st3;
  case 8u: om = 3742u;     jstar += (u32)(sd[3853u] < k_lo_sh);     jstar += (u32)(sd[3965u] < k_lo_sh);     jstar += (u32)(sd[4077u] < k_lo_sh);     jstar += (u32)(sd[4189u] < k_lo_sh);     jstar += (u32)(sd[4301u] < k_lo_sh);     jstar += (u32)(sd[4413u] < k_lo_sh);     jstar += (u32)(sd[4525u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[3741u] >= k_lo_sh);     goto do_st3;
  case 9u: om = 4240u;     jstar += (u32)(sd[4351u] < k_lo_sh);     jstar += (u32)(sd[4463u] < k_lo_sh);     jstar += (u32)(sd[4575u] < k_lo_sh);     jstar += (u32)(sd[4687u] < k_lo_sh);     jstar += (u32)(sd[4799u] < k_lo_sh);     jstar += (u32)(sd[4911u] < k_lo_sh);     jstar += (u32)(sd[5023u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[4239u] >= k_lo_sh);     goto do_st3;
  case 10u: om = 4741u;     jstar += (u32)(sd[4852u] < k_lo_sh);     jstar += (u32)(sd[4964u] < k_lo_sh);     jstar += (u32)(sd[5076u] < k_lo_sh);     jstar += (u32)(sd[5188u] < k_lo_sh);     jstar += (u32)(sd[5300u] < k_lo_sh);     jstar += (u32)(sd[5412u] < k_lo_sh);     jstar += (u32)(sd[5524u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[4740u] >= k_lo_sh);     goto do_st3;
  case 11u: om = 5243u;     jstar += (u32)(sd[5354u] < k_lo_sh);     jstar += (u32)(sd[5466u] < k_lo_sh);     jstar += (u32)(sd[5578u] < k_lo_sh);     jstar += (u32)(sd[5690u] < k_lo_sh);     jstar += (u32)(sd[5802u] < k_lo_sh);     jstar += (u32)(sd[5914u] < k_lo_sh);     jstar += (u32)(sd[6026u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[5242u] >= k_lo_sh);     goto do_st3;
  case 12u: om = 5747u;     jstar += (u32)(sd[5858u] < k_lo_sh);     jstar += (u32)(sd[5970u] < k_lo_sh);     jstar += (u32)(sd[6082u] < k_lo_sh);     jstar += (u32)(sd[6194u] < k_lo_sh);     jstar += (u32)(sd[6306u] < k_lo_sh);     jstar += (u32)(sd[6418u] < k_lo_sh);     jstar += (u32)(sd[6530u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[5746u] >= k_lo_sh);     goto do_st3;
  case 13u: om = 6253u;     jstar += (u32)(sd[6364u] < k_lo_sh);     jstar += (u32)(sd[6476u] < k_lo_sh);     jstar += (u32)(sd[6588u] < k_lo_sh);     jstar += (u32)(sd[6700u] < k_lo_sh);     jstar += (u32)(sd[6812u] < k_lo_sh);     jstar += (u32)(sd[6924u] < k_lo_sh);     jstar += (u32)(sd[7036u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[6252u] >= k_lo_sh);     goto do_st3;
  case 14u: om = 6760u;     jstar += (u32)(sd[6871u] < k_lo_sh);     jstar += (u32)(sd[6983u] < k_lo_sh);     jstar += (u32)(sd[7095u] < k_lo_sh);     jstar += (u32)(sd[7207u] < k_lo_sh);     jstar += (u32)(sd[7319u] < k_lo_sh);     jstar += (u32)(sd[7431u] < k_lo_sh);     jstar += (u32)(sd[7543u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[6759u] >= k_lo_sh);     goto do_st3;
  case 15u: om = 7269u;     jstar += (u32)(sd[7380u] < k_lo_sh);     jstar += (u32)(sd[7492u] < k_lo_sh);     jstar += (u32)(sd[7604u] < k_lo_sh);     jstar += (u32)(sd[7716u] < k_lo_sh);     jstar += (u32)(sd[7828u] < k_lo_sh);     jstar += (u32)(sd[7940u] < k_lo_sh);     jstar += (u32)(sd[8052u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[7268u] >= k_lo_sh);     goto do_st3;
  case 16u: om = 7780u;     jstar += (u32)(sd[7891u] < k_lo_sh);     jstar += (u32)(sd[8003u] < k_lo_sh);     jstar += (u32)(sd[8115u] < k_lo_sh);     jstar += (u32)(sd[8227u] < k_lo_sh);     jstar += (u32)(sd[8339u] < k_lo_sh);     jstar += (u32)(sd[8451u] < k_lo_sh);     jstar += (u32)(sd[8563u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[7779u] >= k_lo_sh);     goto do_st3;
  case 17u: om = 8292u;     jstar += (u32)(sd[8403u] < k_lo_sh);     jstar += (u32)(sd[8515u] < k_lo_sh);     jstar += (u32)(sd[8627u] < k_lo_sh);     jstar += (u32)(sd[8739u] < k_lo_sh);     jstar += (u32)(sd[8851u] < k_lo_sh);     jstar += (u32)(sd[8963u] < k_lo_sh);     jstar += (u32)(sd[9075u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[8291u] >= k_lo_sh);     goto do_st3;
  case 18u: om = 8806u;     jstar += (u32)(sd[8917u] < k_lo_sh);     jstar += (u32)(sd[9029u] < k_lo_sh);     jstar += (u32)(sd[9141u] < k_lo_sh);     jstar += (u32)(sd[9253u] < k_lo_sh);     jstar += (u32)(sd[9365u] < k_lo_sh);     jstar += (u32)(sd[9477u] < k_lo_sh);     jstar += (u32)(sd[9589u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[8805u] >= k_lo_sh);     goto do_st3;
  case 19u: om = 9322u;     jstar += (u32)(sd[9433u] < k_lo_sh);     jstar += (u32)(sd[9545u] < k_lo_sh);     jstar += (u32)(sd[9657u] < k_lo_sh);     jstar += (u32)(sd[9769u] < k_lo_sh);     jstar += (u32)(sd[9881u] < k_lo_sh);     jstar += (u32)(sd[9993u] < k_lo_sh);     jstar += (u32)(sd[10105u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[9321u] >= k_lo_sh);     goto do_st3;
  case 20u: om = 9839u;     jstar += (u32)(sd[9950u] < k_lo_sh);     jstar += (u32)(sd[10062u] < k_lo_sh);     jstar += (u32)(sd[10174u] < k_lo_sh);     jstar += (u32)(sd[10286u] < k_lo_sh);     jstar += (u32)(sd[10398u] < k_lo_sh);     jstar += (u32)(sd[10510u] < k_lo_sh);     jstar += (u32)(sd[10622u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[9838u] >= k_lo_sh);     goto do_st3;
  case 21u: om = 10358u;     jstar += (u32)(sd[10469u] < k_lo_sh);     jstar += (u32)(sd[10581u] < k_lo_sh);     jstar += (u32)(sd[10693u] < k_lo_sh);     jstar += (u32)(sd[10805u] < k_lo_sh);     jstar += (u32)(sd[10917u] < k_lo_sh);     jstar += (u32)(sd[11029u] < k_lo_sh);     jstar += (u32)(sd[11141u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[10357u] >= k_lo_sh);     goto do_st3;
  case 22u: om = 10879u;     jstar += (u32)(sd[10990u] < k_lo_sh);     jstar += (u32)(sd[11102u] < k_lo_sh);     jstar += (u32)(sd[11214u] < k_lo_sh);     jstar += (u32)(sd[11326u] < k_lo_sh);     jstar += (u32)(sd[11438u] < k_lo_sh);     jstar += (u32)(sd[11550u] < k_lo_sh);     jstar += (u32)(sd[11662u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[10878u] >= k_lo_sh);     goto do_st3;
  case 23u: om = 11401u;     jstar += (u32)(sd[11512u] < k_lo_sh);     jstar += (u32)(sd[11624u] < k_lo_sh);     jstar += (u32)(sd[11736u] < k_lo_sh);     jstar += (u32)(sd[11848u] < k_lo_sh);     jstar += (u32)(sd[11960u] < k_lo_sh);     jstar += (u32)(sd[12072u] < k_lo_sh);     jstar += (u32)(sd[12184u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[11400u] >= k_lo_sh);     goto do_st3;
  case 24u: om = 11926u;     jstar += (u32)(sd[12037u] < k_lo_sh);     jstar += (u32)(sd[12149u] < k_lo_sh);     jstar += (u32)(sd[12261u] < k_lo_sh);     jstar += (u32)(sd[12373u] < k_lo_sh);     jstar += (u32)(sd[12485u] < k_lo_sh);     jstar += (u32)(sd[12597u] < k_lo_sh);     jstar += (u32)(sd[12709u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[11925u] >= k_lo_sh);     goto do_st3;
  case 25u: om = 12454u;     jstar += (u32)(sd[12565u] < k_lo_sh);     jstar += (u32)(sd[12677u] < k_lo_sh);     jstar += (u32)(sd[12789u] < k_lo_sh);     jstar += (u32)(sd[12901u] < k_lo_sh);     jstar += (u32)(sd[13013u] < k_lo_sh);     jstar += (u32)(sd[13125u] < k_lo_sh);     jstar += (u32)(sd[13237u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[12453u] >= k_lo_sh);     goto do_st3;
  case 26u: om = 12984u;     jstar += (u32)(sd[13095u] < k_lo_sh);     jstar += (u32)(sd[13207u] < k_lo_sh);     jstar += (u32)(sd[13319u] < k_lo_sh);     jstar += (u32)(sd[13431u] < k_lo_sh);     jstar += (u32)(sd[13543u] < k_lo_sh);     jstar += (u32)(sd[13655u] < k_lo_sh);     jstar += (u32)(sd[13767u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[12983u] >= k_lo_sh);     goto do_st3;
  case 27u: om = 13518u;     jstar += (u32)(sd[13629u] < k_lo_sh);     jstar += (u32)(sd[13741u] < k_lo_sh);     jstar += (u32)(sd[13853u] < k_lo_sh);     jstar += (u32)(sd[13965u] < k_lo_sh);     jstar += (u32)(sd[14077u] < k_lo_sh);     jstar += (u32)(sd[14189u] < k_lo_sh);     jstar += (u32)(sd[14301u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[13517u] >= k_lo_sh);     goto do_st3;
  case 28u: om = 14056u;     jstar += (u32)(sd[14167u] < k_lo_sh);     jstar += (u32)(sd[14279u] < k_lo_sh);     jstar += (u32)(sd[14391u] < k_lo_sh);     jstar += (u32)(sd[14503u] < k_lo_sh);     jstar += (u32)(sd[14615u] < k_lo_sh);     jstar += (u32)(sd[14727u] < k_lo_sh);     jstar += (u32)(sd[14839u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[14055u] >= k_lo_sh);     goto do_st3;
  case 29u: om = 14599u;     jstar += (u32)(sd[14710u] < k_lo_sh);     jstar += (u32)(sd[14822u] < k_lo_sh);     jstar += (u32)(sd[14934u] < k_lo_sh);     jstar += (u32)(sd[15046u] < k_lo_sh);     jstar += (u32)(sd[15158u] < k_lo_sh);     jstar += (u32)(sd[15270u] < k_lo_sh);     jstar += (u32)(sd[15382u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[14598u] >= k_lo_sh);     goto do_st3;
  case 30u: om = 15151u;     jstar += (u32)(sd[15262u] < k_lo_sh);     jstar += (u32)(sd[15374u] < k_lo_sh);     jstar += (u32)(sd[15486u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[15150u] >= k_lo_sh);     goto do_st2;
  case 31u: om = 15264u;     jstar += (u32)(sd[15375u] < k_lo_sh);     jstar += (u32)(sd[15487u] < k_lo_sh);     jstar += (u32)(sd[15599u] < k_lo_sh);     *out_ovf_lo = (u32)(jstar == 0u && sd[15263u] >= k_lo_sh);     goto do_st2;
  default:
    *out_ovf_lo = 0u; *out_rg_key = 0x10000u;
    return 0u;
  }
do_st0:
  for (u32 i = 0u; i < R40_V3_WD; i++) mrg_k[R40_V3_MC + i] = sd[om + i];
  *out_rg_key = (om + R40_V3_WD < R40_V3_B) ? (sd[om + R40_V3_WD] >> R40_V3_MRG_SH) : 0x10000u;
  return om;
do_st3:
  { u32 m2 = 0u - ((jstar >> 2u) & 1u);
    for (u32 i = 0u; i < 1121u; i++) {
      u32 v1 = (om + 448u + i < R40_V3_B) ? sd[om + 448u + i] : 0xFFFFF000u;
      mrg_k[i] = r40_v3_sel32(sd[om + i], v1, m2);
    }
    u32 m1 = 0u - ((jstar >> 1u) & 1u);
    for (u32 i = 0u; i < 897u; i++) mrg_k[i] = r40_v3_sel32(mrg_k[i], mrg_k[i + 224u], m1); }
  goto do_st1;
do_st2:
  { u32 m1 = 0u - ((jstar >> 1u) & 1u);
    for (u32 i = 0u; i < 897u; i++) {
      u32 v1 = (om + 224u + i < R40_V3_B) ? sd[om + 224u + i] : 0xFFFFF000u;
      mrg_k[i] = r40_v3_sel32(sd[om + i], v1, m1);
    } }
do_st1:
  { u32 m0 = 0u - (jstar & 1u);
    for (u32 i = 0u; i < 784u; i++) mrg_k[R40_V3_MC + i] = r40_v3_sel32(mrg_k[i], mrg_k[i + 112u], m0);
    u32 rgw = r40_v3_sel32(mrg_k[784u], mrg_k[896u], m0);
    *out_rg_key = (om + jstar * 112u + 784u < R40_V3_B) ? (rgw >> R40_V3_MRG_SH) : 0x10000u; }
  return om + jstar * 112u;
}

#ifdef R40_V3_CUSTOM_ADJ_INC
#include R40_V3_CUSTOM_ADJ_INC
#else
/* Exact 0-FN Peeled Nested `if (top_k[q] == top_k[q+1])` Scanner (K_MRG=12, FN_adj == 0.0!).
 * Handles arbitrary run lengths (2, 3, 4, ..., N) with 2-bit/3-bit eq_top shift register. */
LOCAL_NOINLINE u32 r40_p2_find_next_a32_hit_peeled(u32 q, u32 *out_k32) {
  const u32 *mrg_k = g_scr.p2.mrg_k;
  const u32 n = R40_MRG_ACTIVE;
  const u32 sh = R40_V3_MRG_SH;
  const u32 lo_mask = R40_V3_LO_MASK;
  if (q + 1u >= n) return n;
  u32 k0 = mrg_k[q], top0 = k0 >> sh;
  u32 k1 = mrg_k[q + 1u], top1 = k1 >> sh;
  u32 t0 = (u32)(top0 == top1);
  u32 t1 = (q + 2u < n) ? (u32)(top1 == (mrg_k[q + 2u] >> sh)) : 0u;
#if R40_V3_PEEL == 3u
  u32 t2 = (q + 3u < n) ? (u32)((mrg_k[q + 2u] >> sh) == (mrg_k[q + 3u] >> sh)) : 0u;
#endif
  for (; q + 1u < n; q++) {
    u32 lo0 = k0 & lo_mask;
#if R40_V3_PEEL == 3u
    u32 t_new = (q + 4u < n) ? (u32)((mrg_k[q + 3u] >> sh) == (mrg_k[q + 4u] >> sh)) : 0u;
    u32 hit = 0u;
    if (t0) {
      hit = (u32)(lo0 == (k1 & lo_mask));
      if (!hit && t1) {
        hit = (u32)(lo0 == (mrg_k[q + 2u] & lo_mask));
        if (!hit && t2) {
          hit = (u32)(lo0 == (mrg_k[q + 3u] & lo_mask));
          if (!hit && t_new) {
            u32 j = q + 4u;
            do {
              if (lo0 == (mrg_k[j] & lo_mask)) { hit = 1u; break; }
              j++;
            } while (j < n && top0 == (mrg_k[j] >> sh));
          }
        }
      }
    }
    if (hit) { *out_k32 = k0; return q; }
    k0 = k1; top0 = top1;
    if (q + 2u < n) { k1 = mrg_k[q + 2u]; top1 = k1 >> sh; }
    t0 = t1; t1 = t2; t2 = t_new;
#else
    u32 t_new = (q + 3u < n) ? (u32)((mrg_k[q + 2u] >> sh) == (mrg_k[q + 3u] >> sh)) : 0u;
    u32 hit = 0u;
    if (t0) {
      hit = (u32)(lo0 == (k1 & lo_mask));
      if (!hit && t1) {
        hit = (u32)(lo0 == (mrg_k[q + 2u] & lo_mask));
        if (!hit && t_new) {
          u32 j = q + 3u;
          do {
            if (lo0 == (mrg_k[j] & lo_mask)) { hit = 1u; break; }
            j++;
          } while (j < n && top0 == (mrg_k[j] >> sh));
        }
      }
    }
    if (hit) { *out_k32 = k0; return q; }
    k0 = k1; top0 = top1;
    if (q + 2u < n) { k1 = mrg_k[q + 2u]; top1 = k1 >> sh; }
    t0 = t1; t1 = t_new;
#endif
  }
  return n;
}
#endif /* R40_V3_CUSTOM_ADJ_INC */


/* Byte-unrolled per-chunk l=16 EF decoder (528 byte-iters, 0 lo_ch search, K_f == 1). */
LOCAL_NOINLINE void decode_ef_chunk(u32 ch) {
  u32 cur_hi = (u32)g_ef_base_hi[ch], out = 0u, base_i = ch * R40_CHUNK_CORES;
  const u8 *ef_b = g_ef_u.ch[ch];
  u32 b = 0u;
#if R40_V3_USE_LFSR15
  u16 _ls = 1u;
  for (; _ls != R40_LFSR15_528 && out < R40_CHUNK_CORES; b++, _ls = R40_LFSR15_STEP(_ls)) {
#else
  for (; b < R40_EF_CH_BYTES && out < R40_CHUNK_CORES; b++) {
#endif
    u32 v = (u32)ef_b[b];
    if (out + 8u <= R40_CHUNK_CORES) {
      #define _EF_B1(v_) do { if ((v_) & 1u) { g_scr.p2.mrg_k[out] = (cur_hi << 16u) | (u32)g_ef_lo[base_i + out]; out++; } else cur_hi++; (v_) >>= 1u; } while (0)
      _EF_B1(v); _EF_B1(v); _EF_B1(v); _EF_B1(v);
      _EF_B1(v); _EF_B1(v); _EF_B1(v); _EF_B1(v);
      #undef _EF_B1
    } else {
      for (u32 j = 0u; j < 8u && out < R40_CHUNK_CORES; j++) {
        if (v & 1u) { g_scr.p2.mrg_k[out] = (cur_hi << 16u) | (u32)g_ef_lo[base_i + out]; out++; }
        else cur_hi++;
        v >>= 1u;
      }
    }
  }
}

ALWAYS_INLINE u32 ctz64_c(u64 x){
u32 n=0u;if((x&0xFFFFFFFFULL)==0ULL){ n+=32u;x>>=32u;}if((x&0xFFFFULL)==0ULL){ n+=16u;x>>=16u;}if((x&0xFFULL)==0ULL){ n+=8u;x>>=8u;}if((x&0xFULL)==0ULL){ n+=4u;x>>=4u;}if((x&0x3ULL)==0ULL){ n+=2u;x>>=2u;}return n+(u32)((x&1ULL)^1ULL);
}

LOCAL_NOINLINE u32 reconstruct_and_confirm_core(blk16_t b0, state8_t cv1, u32 core_idx) {
  if (core_idx >= R40_MAX_CORES) return 0u;
  u64 win_lo = rd_core_wlo(core_idx);
  g_recon_b0 = b0; g_recon_cv1 = cv1; g_recon_tmp.ok = 0u;
  return phase1_run_window(win_lo, 1u, cv1.w[0], cv1.w[1]);
}

LOCAL_NOINLINE u32 check_hit_draw_core(sw_hoist_t sw, u32 batch_off, u32 ch, u32 k32) {
  /* DETERMINISTIC target_compressions CAP (fixes dossier_e7cd0b9 & Table SC-4!):
   * Find FIRST matching bi inside the loop, then call compress40_reg() OUTSIDE the loop ->
   * syntactically guaranteed <= 1 compress40_reg() call per reported A32 hit!
   * (Duplicate same-batch a32 draw match loss = 16,383 / 2^32 = 3.81e-6.) */
  u8 lo8 = (u8)(k32 & 0xFFu);
  u32 hit_bi = R40_BATCH_DRAWS;
  for (u32 bi = 0u; bi < R40_BATCH_DRAWS; bi++) {
    if (g_scr.p2.draw_t8[bi] == lo8 && a38_eval_one(sw, batch_off, bi) == k32) {
      hit_bi = bi;
      break;
    }
  }
  if (hit_bi >= R40_BATCH_DRAWS) return 0u;
  state8_t iv = { {SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7} };
  blk16_t b0 = sw.b0;
  b0.w[15] = batch_off | ((hit_bi & 0x3FC0u) << 12u) | ((hit_bi & 0x3Fu) << 26u);
  state8_t cv1 = compress40_reg(iv, b0);
  u32 d_a39 = cv1.w[0] - SHA256_IV_0;
  u32 cur_hi = (u32)g_ef_base_hi[ch], ci = 0u, base_i = ch * R40_CHUNK_CORES;
  const u8 *ef_b = g_ef_u.ch[ch];
  for (u32 b = 0u; b < R40_EF_CH_BYTES && ci < R40_CHUNK_CORES; b++) {
    u32 v = (u32)ef_b[b];
    for (u32 j = 0u; j < 8u && ci < R40_CHUNK_CORES; j++) {
      if (v & 1u) {
        u32 ck = (cur_hi << 16u) | (u32)g_ef_lo[base_i + ci];
        if (ck == k32) {
          if (g_p2s_a32_pair_hi >= P2_SUP_A32_PAIR_HI) return 0u;
          SUP_HL_INC(g_p2s_a32_pair_lo, g_p2s_a32_pair_hi);
          u32 gidx = base_i + ci;
          if (g_pay_a39[gidx] == d_a39 && g_p2s_g1 < P2_SUP_G1_CAP) {
            g_p2s_g1++;
            if (reconstruct_and_confirm_core(b0, cv1, gidx)) return 1u;
          }
        }
        ci++;
      } else cur_hi++;
      v >>= 1u;
    }
  }
  return 0u;
}

LOCAL_NOINLINE u32 run_chunk_p2(sw_hoist_t sw, u32 batch_off, u32 ch) {
  /* R40V3-D1/D2/D3-fixed: 0-RAM peek, specialized switch(ch) Q=112 barrel shift
   * (uses mrg_k[0..MC-1] scratch BEFORE decode_ef_chunk!), clamped ch=31 right-guard,
   * 0 caller draw_k[_off_b-1/+WD] reads! */
  u32 k_lo = r40_v3_ef_peek_first_k(ch);
  u32 ovf_lo = 0u, rg_key = 0x10000u;
  (void)r40_v3_load_b_q112(g_scr.p2.mrg_k, g_scr.p2.draw_k, ch, k_lo, &ovf_lo, &rg_key);
  decode_ef_chunk(ch);
  {
    u32 k_hi = g_scr.p2.mrg_k[R40_CHUNK_CORES - 1u] >> R40_V3_MRG_SH;
    if (ovf_lo || (rg_key != 0x10000u && rg_key <= k_hi)) g_r40_v3_cur_ovf++;
  }
  r40_v3_oe_merge_back_wave32(g_scr.p2.mrg_k);
  u32 q = 0u, k32 = 0u;
  while (g_p2s_a32_hit_hi < P2_SUP_A32_HIT_HI) {
    q = r40_p2_find_next_a32_hit_peeled(q, &k32);
    if (q >= R40_MRG_ACTIVE) break;
    SUP_HL_INC(g_p2s_a32_hit_lo, g_p2s_a32_hit_hi);
    if (check_hit_draw_core(sw, batch_off, ch, k32)) return 1u;
    q++;
  }
  return 0u;
}

LOCAL_NOINLINE u32 run_sw_batch_p2(sw_hoist_t sw, u32 batch_off) {
  r40_v10_gen_batch_draws(sw, batch_off);
  r40_v3_oe_sort_16384_wave32(g_scr.p2.draw_k);
  for (u32 ch = 0u; ch < R40_CORE_CHUNKS; ch++) {
    if (run_chunk_p2(sw, batch_off, ch)) return 1u;
  }
  return 0u;
}

LOCAL_NOINLINE u32 run_subwindow_p2(u64 mi_hi, u64 mi_lo, u64 sw_idx) {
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

LOCAL_NOINLINE u32 phase2_online_p2(void) {
  const u64 lim_hi = R40_G_MACRO_HI, lim_lo = R40_G_MACRO_LO; u64 mi_hi = 0ULL, mi_lo = 0ULL;
  while (mi_hi < lim_hi || (mi_hi == lim_hi && mi_lo < lim_lo)) {
    if ((mi_lo & 0xFFFFFFFFFFULL) == 0ULL) {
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
  g_r40_found=0u; g_ncores=0u; g_ef_hi_ovf=0u;
  if (!preprocess_select_path_and_witness() || !bind_preproc_sel()) return 0u;
  phase1_collect_routeB_cores();
  if (g_ncores == 0u) return 0u;
  return phase2_online_p2();
}
```

## Packed `1,152`-Core `B5_K20` `DEN=2^39/core` Panel CSV (Columnar Binary + LZMA+base85)
SHA-256 (uncompressed, 1,153 lines, 95,622 B): `6e9ac9a449328450fdd2eb9ad7b8fec05217e7b6a75c2d44e1a1a68423d0923f`
Columnar binary (`<I n`, byte-transposed `seed^((i+1)*0x94D049BB133111EB)` u64, `R1-14330000` i32, `R0-4420000` i32, `R2-R1-R0` i8, `st3-32768` i16, `hits-1800` i16, `f25` u16, `e0` u16, `has_nl=1`) + LZMA (preset=9) + base85 (13,925 B; exact decoder in `verify_h6_panel_provenance.py`):
```text
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;BbR0L|p(t0Q?t1=m5sWk#nN3ccFd&yr*1^JP9IKt16ftCu%OzbTVTRX9-97)+8op4S>dw
5=3PYU_0E!df4G^_!Rk83n8!2t*p~CM8|f%>Wx$-RhXxzjDJQ!VvHV}GIiZMc++NfEO*Eb0m+M$5)0mDq~FOMs?O?05JpcQ=YP(J
+Gx=eRpYi?<~3gzyU)o1-fci@rNq&ab4EId+Noryz>TW702d(+CQ(AHW<<rHUt0!o1A-F?nk=$JU&zEzYurcs#Y<^lboa_k$LCpB
kfA6_lu~^x5b>Jr=XX!z=K_5OIy7md+7JlmzePnZB29he1W0Nx&>YX^P4-yqL#}$N-0c~>)4%2Uu6~I2|M6mNHdgz_&s}G8oWl_>
W|Img9pI%IpFc#sU_9S8;}iuj{n{A+6xh3hlWv739}S~mfNOD{%U{WzE;mIDl^fN)mkW3QSxbq)n~TYebh_;$TZ+I8Tukw#Z2VHI
QQE*&R{^MuyQ)upj)t5d*51tdU3K%dJve%BtTq}a+#cF!y}CFg_&7OvY2D_S3N*Q%cfy@Uv*4!d;^$u?sSxM`&52ssvB*}yJ2>>A
Xr|E<Ry&cT9yUo8M%JN4D_2zhVS;FUM<Ys0NIlt_RwAJHhNJhe{8W;UemQNM;x}L3kCt$$(?!L!YRIC*$Wrw9b6Fr#qg?cv!)>`5
D&Tj#4qCl^AgY@z1v<Nw{BwlncO<-TYL)|8^Z2@}$@_l%q)ZmB9NWS<vy4>Lp)kD%xDDoI;c&LH#n{p7Vdgn!@95Zvx!0vVsb6Ig
my(vf6s-S;qmgRoP8yK@vXeJj;=f}ctyPSL#jGW!=Z3RGkUfpbM=%O8<&81C^1Y;wv+zr#j_>O@<6FW_Bz}W)tW$(qXhWcDB6Kjd
FbKe0oOZ^HUheJV#<{*qxrPvyc+p&PAu$a%{eo=0**|wU#XbfxwP9>kTQy`Y0>OG9_N;x`%>4jmf1$Xv#z;$tEfEfV0l;JcX<zDK
*<Iiy|6^M}O$??pz=GqLPbc@S64L$H7_{4#ko}Xm_I3v$lO5?caCcEGs9?ZiXe2mlS4>OASPnBcSl}qPdka2J-jkTkXCcX*OhO49
ai$iCa?r3xG&iMY!58vYnp}9YunB|331edon!5HZ|7h-Vte+PKYUrVF{au%<fN?+W;=yfP;vtN&SSkYGK`9ZbkZv%D5bW2ckG&&@
?$9{Bu3;`JKH+Fhwp-DEvE;KRyK_x7W=m2MesH>~IK#@&{qchg3PQU$7rOg<EE>3PedD9|Q&gm)=sXlnxbEX<nqDlS0Uo(BNodLy
F9nwMhT)!+l8(jQNo_I#JljymNh!D~y)mO|Q+T_V2F;Q2J!sN7D(T7g?vQUa#*|p8YeEtkUdmMIKiT+HvV6Q1y{(RaY8r+M9{QFO
$;#Ev*`pibH<9a^R}HKj54n(=jPKvvYMrk<@cg>z9Z#5P@s6F3zJzCyNG9)(+AmbkFn)ebFmSm+kEQV4!}|}X<F?AC2k^zb^d2kt
iyi=89WXbPn7V{0*V7RmR(;_!FpzG=B!i9|oD--KWkl@LQre$P-MABz%?P!8ztS&}K2LS%_AhLC-W9TRbSm|9%-b;i;<bNkhh5#D
40CF58;Y-I(l%<!?0ELLM5Ax0+Q(eHXQ2vBt2Q;=A+xsn*eig{BK~|9^3>zCDQK?ZD^O_9)gp#w@Gn<r_M&c>)^iagvC_`5K$?^I
qOuUG6;DNx+$`!mbOx?uopAheVL1=$9E20ggE}HZ6kNb^acPfJz_0`1M-`!#U*Mdd=JzgaoO6169NmysCPf)|P**@-PBc8aY+m=W
Y`O^9ppB_SvRqG2nA>fv{P)?Ee3{Rv{&uLz6|a*HV`;Q*K&BtT#%EM`xNj4`7o~a@SxPYN-p?D{JX%ll;%iXAPqtqQ27$U&WLFG4
hgP3nI2%xT<h{;9!TFM4rCP*iq?(LHhBUKM2&&v+gd&ne0nE2RM~GAJZ?OT0=Z@|6Um3H?=L-nl7+j<yoY0IosV%wNx6bTj0C#@>
tU<Z04;XXSrkxbM_t{IP{ET{I{yqXvc;PXdEDkeJfSjwj?=d9%1Hca)rJ8vn@;xz~Smc!l<uvj+Uu*yPKs>696bbVrdrq{)EpiKS
!Bl(IBU$A}t?C=C`N00~Y4QdgdR?{bwd>Pbq1okC#Hr!Kx^!xLt#S)Nu&v4;e-hyj-1jXg4#P|n{B3W+JtVN7e{g~+9jGl)%UILq
zV12ABP!}jH?3DrR;~!pCzKc7Gp+P&H<M|<W>@=klJUanSVyj=DX^+39wKYg2rRAu0W`sxBz8d0ZLeV0-Z14#c;QiD0L7LfO2a<5
u`JG-c#DFBI@l4z9)cuW^!@kAQub@EnjBx@6U($yvo2S<;Dd0dO~5;o@nYAymD+Ubpw+bD`X_q*HllHKbi7OY5M~i>f72tb@Zbsc
11>6w>a8CeNVMBwxN+o~_QauiZ7l#J!S^*cL{c0}0LDaA<I(LP*1W;iy5}ZL!<|v0eA#4TB=`<4CtLHA_N^61#NjhV7L@0+jF}mg
*TLNKC9ab66qOL)NAA)0xt9c39BzNtdhGf7ghK0EbZs%^B4;<xMztK;3X@TC8|x`&02(_%0Y-MrLt$SG3|62f#(!6A`aKT*rU7GC
k5C-%*o_pv>U*!&7OB6y{y6WTKJ@O&X2P>7>KWwu2eg`FT$|D%1uGQirG}HNDK`MiYb4=OT{?~}kIq(36b2ATqhHGZ8my9KA3Dwi
R4daNXogfyU-<#pBR&ckg&|^P&-ctLPnRRZ3j=4D)$&x8<a}D6SeVMG-U7<TAmF^rNb~Tki%D1zxZ2Ina>NhoH<f(q*3=XFzYT%1
VCv|~aLx|Lr3sq=Eq&;=bojku+U%~QT>TE48!{GW?c5gq025z`s2=1JiU+&bIqCW9-vZWz7`r&X5Jep$4IVPz;B+Z)xawhdH<1LR
RKD!#)Qg)`?fvrfx){oI%`iorKPm)NrZpnTU7Aa?Gevw|1{)4Cf3Gl}5dR?OytZ>~TwdX2n!!R|I1Jxt9>7A@>9kI4A+r7n&%t7!
Y6ch0xw*}UDUSO5X2%+KZwU=YP=uQ~SSUFCM;ycsIDvPnx_cS}B(0gH239ftI?0{cdg^r~WbIiortQ_*&~>Y;R=%45REjVQ<fGB;
-TB`o(kIV2woWXkghLpbs8T52WZjN->%4n-hb~AbU)PV{^q|-i!Ky)_4B6jES%L~=1+B!rd-EN}%r_aIAO;ld<U3pt$&;M-m^tZ7
xo%1ANNW}*S{h0?9f>9pLD-ul6sExc-+c;Upjif+Y&w}Jd`oHdj63nSZ3Y%&ngQ@MmR8y9Or81bmYs~~gK_MC+X?Ne*oO#0Y`33J
=170eN;VgQe4RkjV-wIqSF+^;{hjoh&qg5qi7%4<2wK>g68*fO+##sqA+PmP@t3`%#T$2q=e^SG&wtja(Yd!OJsGFls(q8GXTQW!
2eYRyyn2lvIW#eeY>n&Jk#`FKGPLJ981ZK7>C5~s9k1ZBwotg3dGSC({?7^ICbcaFUQrJ3AnHw0BBD40<0k(*Co+eM-a^xz{W<Cv
KJ2_pCM9r-r5S)u?1^!sF}REQ-WmMG1$clKG!aIK=SJ9yD|J(Ra3+hx<J;540irtNyR*hEO^24qb0utZJV>D)q4<VFzKv#ET6~t5
sD$kzVEMddutLV-uH;IPKp9rUeOVzOE?G)ObWkG&m6y0x*(LC8ie)<ftvy`S`Bu}hw}QQXcrNQ5_kWT~so2?Lq6fdr%8jqdL{3>y
TdNcf7y;PQ_nTx5Ms~Qbc%Uj(Ug_FK$Bbn>-sT7;?;1j7B|k<R_=v=va8g%MFPUeon6)v__^l9hbtRT%L9Yy3-F?Oy`nzmtECt`#
D^Y^{r6=KAN77_|cafToBjnMiYcz@xCu^ZFKKWFuHpxU!1N9<(<8XmdMv=oRg)nFoJ`2i&H)ILnPm#NE>A02m4Ck6DEu;|zR2<=j
bLC7m<t{f#Y(`g|&!T7eTbhn@$4A#si=>x@u1KJ8ZY{u1>*njSxLT}u_Ab@86DpK?E`FxH+AAx-@<4J9m@fd&wPa2klGzo4gzt=S
;~nTyD2zehJ;fidr<u2IU=TQ0%Gg~@jEL5&y`L8MV?&Uy?m_o~<^wH2T<f>kNeqs<PRn!tx!Kpd7fQKa#cd{qU&E*n{qMTgO)vFR
$~0>C((NsjnU2n8_$jOU@I+Qx11Z>OM!GrRe0vWBhe9TLRb;8O{n|&l>&7Y5xSJRIEB*-2-hAM#>#q1TFm_=_AmHw2nkR|$JK8sL
_AX4)(qx0ZoahEPt&D2C2RVo?gTJfh9T}OfMiZ~rPacx?^%tF2zc92{0v)3nGZZN3mTE9CQgGm7`SR?3hPs2T>6YX}BmJkl`7tzK
JD$1o+A4oul5RkiynRCX$#t*c_>^!-t)#8@0=UpH9i-d9R8FI;Vs7A%|M?p)RR=MKt_QclcymIremxgosxH8yZ|t9m`L&|uE$S!n
c^|CAp9M<Z<wFkr8oAnnQn7Qc32J&YOw?ZM)g9ijQL96Ug_X<w+T%%~uc2daN#T0Hv;A)3f_z`+sy8FOf%JMsStg+6OQ@4XKUK2h
E3eg%h3sg9-B-(3QmtPwpzxngS}G$tuC-SaV7YAv_dBa=crTNCa>hE?$sD|vu}NOG9Zt&Yl1$02v#clqw6_n)F&P}EL4&2nl>4m`
Em}_hn--^)ZnrMfk2uQN<@hA<fQI6qWbz9zk&fo|#-;GEgdMpAWt>-9Y8}mdh5jR|DAw$5cSwCat*G*0br1jzXbj41G%U{do?7Ex
YVj}h8EQDEI;$>-y?#tW;A^szJd=oYOywNe_NwkDbV5Zd{y75uol36e;LNG1ySt_3p~pr1UAjge`@P0L*$D;X7xy$FZkBw8xX^q9
Om2+Sbu+1^4`kZ;As}adsN)>DBmi8T_wg)yp<`xG&-DY^1>B?pb8;GeiQs)nQG2DN(@}iHe1x*8_LQXyz4V^(K1GQL;#EEas_*WP
!sr*D<#NgOd28L$_1tPyMQjyV=Bkk8OXkftjWkb#J<BDz34KwN(P*MAL`Z2iVmnZR+%}R2%0Fs2I{H;!hrJNoL&R=A?2fyf@!XmA
AO(uN6{JZafnLIe^cZ4Y=TE*aXZd;b%HJFqtCF^ri(HaatLwYt7y&c<pS)>&0DDl8oyfda0=?%HrJKg+1$lQl>Q0tHaMq0WpmJL^
P9AZTXkyovip^$w!<zA&JiC;exB9mbkJK`U!aR!0K5p`ax%VBe5fFj+A>faYPNBAr!zacrbb~)}vtJlda5U&H0tAf&d)c}b(q%e0
Jk4w7=cAI!fa7h51R%J`J~9wp3(tj=^5`2}g?S3UJWE%-%YGDf{QO8KtPL;PJ3_5F%^Mfu-}ygL`WV?UGXmL)`+XA~NFk9OAs2)_
{GMNi?3r53b;%olriijUe@F8PJm<V}-qZ3O<sJ;lpA<4ee@|hs8C?|aH^RCEk&`Ced_7o&33jmVX(S{vXJ~igebh3Az`E#3HpeV5
fI$(iLekLNDpsZcg;U=U<pO9KE>A}e-d$^NS$GsE?(8B}c@facNz*z2j~s$);mnwT$~}HguT%P-yr4G3#l)+|sHC|Hmrla@6{5Jo
lj5kv)`^FLm-u<>PJz&dWqQs{OU1SN8&E(iv7JOf&T7Yc%X%fIPcK<g#V6cSk95<e-SI&lebDt8i<&wSyEaSu?&nx4Q>&faGGZq-
U3;AoO9h!I6_Ex{-PpbM%Z+;0To<+O{0>Y)@$O+%e#8*7hpO475rD^!0K#wLC=^GKd21jhdpPAhL!q2f(_x-Ft(sPDK9K*?16qi$
a~nw)e=0o-S$nA0zfG+8T5~ww_#k`A&+#kX^fGY=@MLeXHmOs=@2Mk`qB{v`LX&#>;@P1Cl&fsm9Nt^5izKqE56!j&%g`KwWx(*l
V$+&CGzPsL_7Hj@#DpLiB08t7`|g22C@&ypey6tL#}_Ek2Mf#7d?)&6|GP~P8OJiy1>l>#^AmAjyT)x{OB%Z1xjVN!PgagtR$~;~
l3MRjax^3jYZt5CWL7=sqiQ$PdMMk|Z>|O&*`Hun4lt`thBYT0HzjTF?f!-P1pE#=g%zsHE^6qRQFNd{763ba{g5&kIE9_|p{F5s
=jHpQ(4S@1Z{of%g4C4bYcEr+es9YI@<#%n?DwNSCcYn0cp|2)QyXSsHynG*M?ZL{B5xv6bJc615eNBBTTP+~uoxBliH{IuYBMEs
wZ=x#t#?-`jOzZf>R+QwvP>&=Zoxx7dXQ76FBT%HV_&AJ%9j$C$b+D(tK%nf$^I=JU~E@{`E_9WV2Y^BH1?lQsGf0}k2kAe+S*y+
%E12p?`^(D0yy^aW!E|r7Edd9J7@D*JHBgH{BP^r&%KJ`=oBS2-#1T*a)2KKjN0XEiTUVRy7F4k{b;{N*y(H-_|8>x&^YynL)0?9
%K_5F`XP?q*vGX=?e~U7uxL~hObGVox&XA*bS2AW^{PKR<+t0$0k&x_$u$YJMWjU~Ebm#bLhs57Kw{aG7u~t4Y($)Mv`=*%G7l)a
uUzlqC;EeLi=doqmh%e?p=;^|<lU6$NP*c)<|%!KO5W8w{o*V05ubN&S~DltnnfIZx?`Hsi9%p6wWV;y!5=@z2%rEYt3TvGbJ^fB
oGacQOBUrGYzGk1?By`k7d0MIbe(4zOu-ma;K=meA>DxW1HCqzEfJCGK*p8iIfTs-KV)T~x`2!?9wyrHB)8M(Eb!^X5mZ8i%zD&K
A#Sd?rpfN2Wps7zh>yfQqOt5Yv~)7cH4%N_H1`SA3veA9T@<EoGK$S5hl&-t@xN<hi-Z|A<p2FpFJ<R@PK3xfl{Ogorjz8$#Xz{c
v)k&KL^L^2oCHrwpyl=j2F-QDDi+ZKKM3G!9tW14j+IBo@@0I(q<qR4PN>vLB%+0yGQMwRAAw~N+jIJd;#`+UW=+<vCET+<tU2aq
F;(C%=kxP%6yFoApkgp#Ra9|NpRSGdrBHg$RM{0aREoSb?hEr*!zO4yQ9BAS_~NHRqZE>T)Nm#wO<34Q6>MGPh9vX-XjU0^$jhm7
QHOJ+LL)~M<fySj|Abv{UKLs}QtMUcTS&g-*O0>ZHb<uoO$`wuf5F&S#tP#V@IBO}_<6AT)#1#;Y{Wg;mob&jLA2uy761fUEPN1(
>WEZlGdQI^%^$LMkpqY(8u1wJqdBr7o!#EP4!X<DU^l0sn%4q#KT{`H6yI($<MOlP)Gw`@F;@Rllvyd2^V69f!nW{BWpFk97mP==
g>D9}_IHpQq~LjBtk$;rmqGSy>u@0eWVHI^h!lXVGAQb)u)pJTWRQiGQ647BomlM)raW_Ev*5>7=?Z7*SO5IU=F1Yv1&f43Gz^Px
+seYnScUo53blb%`<PkuhTjJX^RnM^MInYsZ4z8|AaR2>UF#(YZQZ?Gsw^HLAy*FxIJBf6bIa*Q>SN)JVcQr8D(*I?6gwPX8UL-1
NL6|$_ig<#;SP2&a7~h>n@6fJ9&>u|F04nfjy1KLE@_w`58f6b!a4}Fnc$uq$R0p3MtLqxP7I@1d!Ym}FuuW(GZ-1g&^S$Am{YVM
rC#7oEHZ3wEm~3NDZOZv`Yh5n-Aqm(cOCR1<KXa(`jtb^QL)yk{ozm$p-u=$Hq0hX&suGm!A^zjDsL`jNMT~aPggrSwqndg>Y7`Y
a+^l804}q$(>@Q#O!(xziJ@fi+c}fi1{SCpQ<Czd6Xr&YoIDWgr=P#TQ@OjxeTg7T+@~^5d|MRbf`q=5FGf?D><x(<^H3kVzEFgL
W<4%|)lfB4!^48pS5RkG3lRNhk?6UqVOj4EOHF2N4{LmU82vwT*fcV%xo`def$jKS;KURu`nr8bPh{Zr5Mq7Op7KDZ0xza>*1#(i
RfG(gLf_qhDPL?{k1kyu@V5w;1|Dod^>dY{Bd=!YxJ0dkxgY#!%9(}5`{WHA)zN1>TE}5KH{JJtZ|s*YcMr|F>-D<Y)54euvhWy#
(qA<YbK0PNt%R7>%-jNV<P-l?lj{%iISmhxNOl)I%3uVldH98(n;uUDUR?3=#14)^IO@54k>mNS&)e)|AtG71xS$4W4$P-9vhC28
J{tQMF#vb{UfTjH{o;fz6vkUXiX?mxeH=-ps!XoivZp_N^TidNay%d!b@Kd;F#z%npq!95c?B#*rx~iN1KBm0HaII+*2QlI-xWW=
K0${3qPu}K-_s)}P9_re8tON`UAo0ReAx5HeV%BPi%0u#pDfsKnMgX8H7eFb5atouz$tHx(8KIK5y@HQ*|rpBlx#6F7I6S-C&dq(
zPcm-_;%MsYSc2E>6<usS=>>U4XaIS8d69D6l%no8>dLP0T4!Vk<O8cdHWnJijS3e$U>IhP8jl%QLW$Xo^8Q2VG8<I!s0xddGmH5
<`H_uvHXk!PQ*N`VQwLCfT>VSac>Uv)RT|pezAk#Rfs_z4ny@-rl$#@%y}4o@6Pp?o(~RL9&VkJqun+a5$QQSX)?(}od4PAUP+HO
53>GJ$Xc43bwk3d__>+LcCovAY!rV#qydZtJa!m#pCro?mt&EwEmgg%xXP3Z9oOfaQu5Mat}VmL8%2TW0KuyNq<V3sA^+?9J<?(t
^qswlLMMK|C#BU11J#Ehkn7babT?mCI;3ybojfV~t4JA=XG5wHo3#>tJe<%I->E=N{XBHYbW7p~)oX_~Tli8|B91^5Cixq;z?7AQ
30`3EGDIFYj8e{Kq&J2p6;$L_%qCI1Zl`Su4pr!?PD}+Pyea3tF7_a#P~nqD1))mtmm^Zi(v>C0#P8?ZDPZEYDZ3+{E%6qqdQ>Q}
!-!HK6H?D-ONRaNC7OWa&e$Q<MfO=$8(G{|I@3#-QA`xGdlI6Wu3vxsZ3`fd6z~8~$O-T<CTFu#FuoWaG-Y(j=^gx8(fY~E@v@NU
oV4-%TbPrb4G3mBtat7^{B~PMb+^T7`eNmrcF7h-#rAB0#oOIlgkv2si3A4P*b_G%4`$Qas!!@gB3pcFHXQi271%V~NQM}D!{?yM
oaY7p0ayISdp(Mo&{q$haqK?dNpffjiqvPf$~b>O+lITB1e~a9YLUR|uMIS-HkK{aYU<|TUQ+zU4T$j{M`)M%c>YF@Abs9{e*`d@
`jla+W+%x;WoVj$$))46+=<XnXgLt2AYpfm3?yj#>SfL62VPuCU5sHzssYKluLcPkJlg5lP$&)o8M42RkBKqypiri!9Gr)zYQag+
;`6>2-|n!)U^D&c)t!nb%$rVvPRp>N*GxH5SP0QZc#3t#PF~o!9U{+oS~jhc(If9ui$D33?(QoW4SO7x?2$C2{P5nPL_4#%mHjc>
Ao75Ph<AV-NTJPF;*r-E;z&ZE>NE)4@hp+4ERcM+eA9R)Rk*Yq*MilCk&Z%Tsw%Yj_J|%hodrC`_xfu@P)DdAHf9Y8Cr9cNP&?{<
Lp%7dw$h29baIVrO)#mcObN>u<wGi2LG$Ven~>I>9@p~+K^n6JtBchYrX!mlO4T~eguLmPTFyZ(0gE>tK)@q|KDB=jL<qKOntRa^
CfNU^V3iWkhUs>uQ(f4`%t^Q-ED9@t;i`bA35K_wwNX$1LZ$E(#2n(-loP6vrvF?eantmpO^-kY4%vKxuU0dWFvzD|CQBZ05pKRE
vJea?<AIu#w1ZBut3NuXoYZe5)=bI*zbzpASD-)M804xY!t*P4*-d>sBzWO=E~R!?hn^0nvUh+!be~_$6O42CD@3$o|66|MjLF8@
n-eXAwOU4xHN>j};hVr`;>OY<Y{H%82Bt@yiOr&&I0(YVBa!deA9pjC&A^I76_p+{Jm`pE43mfl>M{{^^*(Da1_R9l^G0$eQo?Bl
#4G7xe5$<6gv3V3-;J?{zDY?|i;(?0Ron8kStXT?L;XEt*+MbGm^T})Ng1>C<%;5^aE>Qe!%9o1LXgSiQxnbgHZT+Av>w|vv-OK7
E5-==@xWR*D!G7ZCn^n@D2mtk+WiofO3_({fP@mgbc163z&U@DkQdwC#E=V4yhAkvofW)0V{e+-n~ez{M@ymSl*)nMN?N}&T7z}&
yBWU94_5Q@{cXH~XBk}1v!(&lC*~xeJQZgL-wz)x1*jTZZTm25E20=r50G6F_LyLzeLtr|4=^aM$2ZVL=Q@&C%0tb1sA$WHN~z6p
PRxMjFP^O~*GZ1GF#t@R%tZq+LjRXp31<ThGB-L080LMw^(hZ75LY|$*-<(f`xxrAs@#a8ETFp%S=FqOWx(H{^;-8nC+HyQDV$2o
xQlahn{0v-xZrs)Q6$(MGz7{(H<AiZD^|GWCTA>K(bcX5R%o4uA`fus*6}t`-C_nFa0Zknk>0***YQ}HGf2))7Q2rM+ndRgtuFia
m^F(@GM%KgUAe2V50;L}3-&E4?Xr8p8JI7qV0(stp~Q3|)Hg2;*YCsFmDmm}Ukk>)8d&I(%9AvWWLivEKw^Tbk<N|0BYHc@&Bx;q
HwKJ0QNAnxY}Zv;cdipVU&=Op8OW8{jLp5iG>pSo<erSWN>2pi%6>Hws;7LOk5|A*>LX*06gs^WG!JUolB5Uc2vCc4^9{I?Q}y0P
Gt%ie+4hbW_G<X_)waGZ`P?FHvbJ9l#o5*)c$Z7~&|6j#)xajl_ocx&>!nR}X|RUpdbZXanD%kc%|1+P676{nahus&oFK-&a?!9k
P2sYgvsJ(Z8G!Hai<DT9%0Vp&-_vC`X<xv*ch>B6->BM(1TPrH>s8|){eTx(X57UJjhhJ&y3^ac{UuV*iif%*+;P2+SH)gpoNnPJ
^}^cz$!AR>L@y<3SkH5Q{pLl&tkB=rNCt;{<2XDB2-Zo?h`{(=yGQeNTh-^IQ*%-WTS+Fj@`YYnb^Cf@00cPQn_4@r--0N_jW*?j
)@bEDO3jbLEJ|iw?mg_E$d2WOr&VVDTFu)71BqiYu~`Pza%aLLV{XjoTu)VPmZAkBqnX25IcU$CmOWWDg4@)0w5+JvR^%CF7<~ig
-~B8zX6_nRZ0a*tRkD17V&v_QO6MDkYnN!9`JH^DyB4-b>4K2Q7q#A4ARknubdhcO+O$M2P~j>D=2q?Nx=BG<=e%l?XXl;{e!@+b
vuU*YFUi-N>L858)z_cXfrMbuT<(h0pVrwbC15SR6yJMp2Luy6O@MV@HomPM<%GkGB1cS=!KCaM71&Wu&=OgGS9h%MXJE&AiM7LV
gX=aa<CMJoM6#e|@djEN1+A7ol)as!ExY;~vXA7J9LOd<iCyeSYm&g}LR3(#p&B{Ov^NOfkOHIAW6nRr29viIS{?ZhZndHb8V-Iq
`8P~yB~D3p?ak@)K1Q2ZbonX2YMqHkW{A|h(S{^N<TELFCUi8xzv{9im^bOo#+8jfn!cDtRe7#@D0_1bTsYZTK4=Zm+2jEjw^ue{
yt0hcZ93gon=d9nDsh*pi_co+tvmJ9?Lu){ot~?ZR1JI`+_$9CIcQVi)5jNHPIFC4sM}+|S-7z1GlZS96Yd?ypf(%)$CcZ5YZt&B
|3u2(IM0o7H&wdXX`Pf@sM?(5pf9PAGcVZOFrB|NUPEo@g0mXrcBAXwpinj&VEvdy&KY*;C{)<>85x#^qbYy_aet!ZSmkl9jXRm^
>cM9={w!xxHhGd<neHY`T41>jpT#E=xXt2;e=k83x6}@^l3as-W!0QWrCYlIgIS>4T|o5?>py$o<V~J>`&uTL4GbIHff3d>5D52v
&WW##s12F%^&Vp%&5LuZ&`L?i2r!gOW2&%isqn(LA!Pd&O(lZI$}mZ!0$3wbtTxDxfywPKdf5!lzf7u&aE!i9b6oNabZb_7O>blT
?^y*sROp$7mBkLr^$!j|^x1F-$)q9tgJIn7y_4bk#z%MIyRnqluksYS2()3EDdD*bP-dXhf#W;C?u18^5Y3a5At4gidD-i(+gV`g
O5wGNvmC@U?vUa=kL^J8Ix29-EMeoX?*yO0ZCX3yA^D4Sjr_EoLV1@`g`k)9DXc&EJyIO~O9NyQL*RWIEWW2J*PTNCzaDFrF|K=4
hKoXWgb=<$kbTx>v8c!@umM}kVx#K(T6dBBQcPC73e}%Y%$v1S^zNZ4ur!|BbC0bwKaHrEGd(CxsR%l<SIfk=TrtC8#Mk)h9n;^O
;9(bOG%7xjaWv=FXh9eJ+UHh<COV%R1QayrUjeumRE|Gx$R&1XF&q}WlKB+%VM_Q3MlIOVOA=Ynq7n4{&`mL^BNO^ZF^h^_es+-)
1<;mQ<6IlSU-4CS6{CnfkepVsv7_=VIe6le)-@L^me@OljQ-ryguIRkyw)j@a7S`eE~Yw#E2qyCPM{t08*Naes1K#a{Oac$M{k^~
H}!?|n)a`>)3jtF&OeS6HcgOmt2YnCALjX=v0!P6b0X^w={Ig&f7c!0o*vlA6t~6G#1y^uKR#L&^!(r-MDUH@rO2J$=b0!lQlKU%
wE(M8_DJibU$Z1d>MM^ZVO)aX8*_t?rNq%;F$A08q=FF5`%Rqf!w3c8;(ax^nPl_(ZnaqEAd#aiPDIU#(UiYj<bWfrQls7HE3kDM
F1yLyC6@$dJm}^ee*qMx*k}nor*0TvB$EDIM?Z%PiCOn7yz(DczF%bvPuP=jtl_jTob6(^&!KwJB7cTyG7htmR<&`PYpM;Ag^1Ha
evr!B4{-{BSr`0eFJ_f;2m8?=q@<ISy77JY>cp&m%+r8!DBtmubRH#N4B2bYsFmQbiKUoO-&yjHhU!$^QMK}XQV3O&IK{SDE{CW+
9x(P%35Ne&B|^nEH->hFYJWdKVL~bU_aElu<D(qNBf!uP-!XA~8$yM%#Wk0zh2IKzI3~4LNVigD*Dfq6;<oZ&e6!+r>MF6XD?&Cs
JHJ+i9?xsn(UJjy+(zt#pNCTR$sNH@|H<ur>KYA?bcZr23Hbc-m)X3ZMiUuA8hRn#CXBK$$KhEs=d=!HCA^lE5Am-8GqW)Hi(q0e
N-)uNN@0#Ei%9@{n;HOX;5LKsaLF800g07PM5io~_X9lFD>8`LL79tQ6CO(>X>(GRnq&h|6yqj0`}F12BobThci9Ga&KNY62Quc`
;tgnDQ^~y+8F`2P3TZz0eZ-rP3--rO^ez8G)$YpTbe~C776(ZTdkf)k)T04XIO>7hKZ+NLxLT*3M*M#n5TMYoIA$cBr@oi;(Qti^
`c_eaDHGmimeUZ>K!78j4tYGlyn9T3o#aRwWN6Ch<W|@lzl0ckOQ9qNg7f}>HLq2<_sr$Vg22SW7JuJS6QgjQUOc=IzA$PdRuEQu
jfb#54@h+f()R<X&#siL7-Kb*Vh~?jWC|kS`a!q;qrw=yZ0t;n?-ELvj=sLJj+Uo&2p9+!=tK#ol<r5GoNGJ?Scu0f8(o}5h9j!u
z58OuP5r^o90o=32$>o+ygBoXk58%{|LvLKA-EZ7MJF=|Mf^&31EhGA1*mp#6Bq@H`>2~1#GZ)_?1&V;;XOS-b{T`5I@+IcZ{ypC
?}X|E8anAe)5{8!7q)nr#x^r3?eV<>>z`cQ#6_9O9lo^y6Y@hP37X7AuFo<ttf4Pp+1$FPM9xrIASK~H9H5E;rGecANEi)JXC8eS
Yn+zQfu9v}#c1S83C?@*eK92})2G5AG&=9T9#tLjpfdT!L=n@GF(QKu!RGO+!KkdY0C)%SLh|#Fn_O@QX8r{+3?hyUY{$Gswnu}+
rZ3$JZGtOBGV+AT3l=kLWI+(*$tB#7jeg>A?Pm}y260f*aK9EQ51wHY4iPbX576J4)*Kg6-Fw&XW5iCEbeL0Oiw&q|idC4i%s|gJ
2(zPBIgO_Vj>JNIF#O%Eorzr=O@Cuje|#KZRAc_?(uNtku_&*VL@n|YULO8`&XFz(xpUp7BRoW(q~j|eM!-{ALcXV^H((|zGQb?l
==wHc5Sy0sG^Bd5XA%QLY<&?u{UR3CaTqBukk+Emn)rH?ZfPzXIE0V1(<%?iTe_x<)O?~q5ph}Gq2Wapd|c~(mR(65`Kyl}3v%m6
y1f8{H5}U^1Azi$U_@S=C!EKp4^sVLJfz~)rW%%L1cwt36ZTthM#k5uZ$@_6j{~4E)y0Ra7PVp-R|#ac#7rx4jrEI2vXz*opF>M5
#J8?=kMqH5Mk8M1D>TEkxb5h%LJ)rNIeFKpP%63RH@W(4^9G^2-J<+PXV_IkQwRH3{h*X(p#^Tft`|6~BnLNh&MgntJZ@12YxtrG
+@9OFWqL`89n|XuOsD0+<WV(CZSj4;8OU}_c4dx##c5HHK_khgwSZMhA=fu`rN^`lP=T0u9b>I$6-j9xvuKzAdvD12jOVbU00H1u
gy8`Ij$cBtvBYQl0ssI200dcD
```
