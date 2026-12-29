# SHA-256 R = 42 `dw7z_32br_c5_m101` Resub (`dW[7]==0` `32br` `C5` + Flattened `dfs_dw7z_32br_flat` + Full Literal `P1`/`P2` Addressed-Memory & Deterministic `D5..D8` Worst-Case Closure) — `117.251106759090` @ `mem=20`

## 1. Headline Summary & Exact Single-Source Parameters
- **Target & Attack:** `sha256-r42-prefix-v1`, `ordinary-collision`, `collision-gates-v3` / `hashsmash-gate-ledger-v3` (`D_42 = 64853`, `N_42 = 72913`).
- **Exact Worst-Case Ledger Totals (headline basis):** `absolute_gate_work_bound = 12824198450329645721616064554845771117673` gates (`B_PRE + B_ONL + 4655 + 256`), **`time_log2 = 117.251106759090`**, `preprocessing_log2 = 116.214773116422`, `online_log2 = 116.286547788927`, `memory_log2_bytes = 20`, `nonuniform_advice_log2_bytes = 0`, `success_probability = 0.39` (`-2.469789 b` vs `119.720896`, `-2.885 b` vs `120.136`, `-10.273104 b` vs generic `127.524211`).
- **Hardened Accounting Resubmission Fixes (resolving all 5 findings from prior submission `1202005`):**
  1. **`eq17_leaf_v13` (`p1_d3_eq17_f13_full`):** Replaced dynamic `_dm[_wi], g_pp_d13[_di], g_pp_w14_t[_wi]` reads with `switch(_wi)` over compile-time constant indices `g_pp_d13[0..3]` and `g_pp_w14_t[0..5]`, keeping `dfs_f13_b2` at `K_f_asm=1` and billing `+5,000 g/eq17` (`22,458 -> 27,458 g/eq17`, covering `6 * (3*32*3 + 5*32*3 + 3*2*3 + 30) = 4,896 g/eq17` exact 6-way constant `MUX2`).
  2. **All `P1` close/recovery arrays (`21` explicit `p1_mem_*` rows):** Every data-dependent read/write in `extract_lsbeq_fiber`, `find_rch_exact`, `scan_ch_s0_all`, `verify_phase1_core_r42`, and `phase1_close_f14_survivor` (`g_ext_reach/valid/stk_su`, `g_r13_buf`, `g_r12_buf`, `dp/val/stk_s/stk_w/stk_a`, `g_s3_*`, `g_pp_{d13,w18,d13_imj0,d13_imj1,wf_wit}`, `g_c_KEY`, `g_c_*` `36 u32` + `2 u8`) now has its own same-phase `addressed_memory_caps` row in Table 3.2.
  3. **Zero empirical scaling in `D5..D8` (`p1_d58_alu_dc_wb_fr` + Table D58-1):** Removed the previous empirical factor completely and derived every loop iteration at its literal C-enforced maximum (`P1_CAP_F14..P1_CAP_F7`, `P1_CAP_RCH_HI=28`, `P1_OUT_CAP_HOST=4096`, `P1_OUT_CAP_R12=32`, `P1_D_MAX_HOST=65536`, `P1_DFS_ITERS_HOST=4194304`, `P1_S3_LO18_LIM=262144`, `P1_S3_TOT_ITERS=33554432`, `P1_S3_TOT_LEAVES=4194304`, `P1_S3_ROOT_CAP=8`, `R42_MAX_CORES=101`).
  4. **All `P2` packing arrays (`dw7z_pack_bkt_b128`):** Added explicit `p2_mem_w8_ab7`, `p2_mem_r8_ab7`, `p2_mem_r32_ab7`, `p2_mem_r64_ab4`, `p2_mem_w64_ab4` rows covering `cnt[128]`, `g_c_*[ci]` (`6*101` `r32` + `101` `r8`), and `g_bkt_{live,fam,u0,u1,u2}[kw]`, alongside `p2_mem_w32_ab10`, `p2_mem_w8_ab10`, and `p2_mem_r8_ab10`.
  5. **All `P2` filtering/recovery selections (`check_w7_hit_r42_dw7z`, `confirm_candidate_r42`, `confirm_full_r42`):** Split every `g_c_*[ci]` (`5*CAP_W7P + 9*CAP_F67 + 29*CAP_W16` `r32` + `1*CAP_W7P + 2*CAP_W16` `r8`) and `g_pp_d13[d13_id]` (`1*CAP_W16` `r32 ab=2`) read out of `p2_a4_w7_f67_c42_alu_only` into explicit `p2_mem_r32_ab7`, `p2_mem_r8_ab7`, and `p2_mem_r32_ab2` rows.
- **Core Cryptographic Design:** `dW[7]==0` (`t7=0, d6=-d15, F_7=2^32, 0` illegal `w19/w23` flips), `32br` (`16x lo19=0x03c180 + 16x lo19=0x043e80`, `b8f==1 & b15f==1`, `0 g gm12`, `f19=0`), `C5` (`F21+B13+N1617`, `eq17=5.995/o`), flattened `dfs_dw7z_32br_flat` (inlined, `K_f_asm=1` at `-Os`, `0` recursion, `0` stack arrays, `0` `el/rh` arrays, 4-class period-15 `bool_lfsr4` + 14-bit loc caps), `ALWAYS_INLINE s3_to_s4c_dw7z/eq17_leaf_v13/dfs_f13_b0`, `B5_K20 F=128` (`10` outers/`TS128`), `4x d13/w18`, `W14_ZERO=0, C27Z=0` (`b0_free=128b`), `r42_p2_v10_t3` 3-way lazy `r=41+IV[0]` (`1,777 g/dr` WC, `nb42=~a41`), `r42_p2_dw7z` exact `0`-FN/`0`-FP `32br F_6` (`B=128 C=5 O=20 = 660` slots, `k=0..4` unrolled, `M_max=101, ab=7, lam=97.67`).
- **Exact Window Counts & Gate Budgets:** `P1_G_WIN = 517876415` (`N_SUB = 17179869184` x `SUB_BLKS = 63331869759897` x `10` -> `WIN_OUT = 10880332376531559493140480` outers/win, `B_WIN_P1 = 12073594482970435612974892004208` g/win, `P1_GO_WC = 1,109,671.5` g/out; `B_P0_ALU = 495122093898854`, `B_P0_MEM = 150603175590552644`, `B_PRE = 6252629827004507746235915654449088405818`); `R42_G_MACRO = 5317408581078969164496896` (`K_MACRO = 4` x `2^32`, `B_MAC = 1235859257968039` g/mac, `B_MAC/dr = 71,936.48` g/dr, `B_ONL = 6571568623325137975380148900396682706944`, `target_compressions = 6 * 5317408581078969164496896` @ `N_42 = 72913`); `top_level_dispatcher = 4655`; `top_turboshake_init = 256`. Total RFC 9861 `TurboSHAKE128` calls = `563466757834067997545650051874816` (`2^108.80 << 2^256`).
- **Live `gcc -Os` / `-O2` `-fstack-usage` Memory Envelope (`size -A`, `nm -u` EMPTY, `.data = 0`):** `r42_dw7z_32br_c5_m101.c` (`236778` B, `3944` lines, SHA-256 `138babdf7aee6351a77df81a5a6a0958f1596636c7b0f355e2858c012d3641ac`). `-Os`: `.text=261503`, `.data=0`, `.bss=360096` (align `32`), `.rodata=360` (`elf_alloc=624455 B`), `deepest_stack=7520 B` (`p0=744, p1=7520, p2=2680`), `regs=512 B` -> **`PEAK_RAM(-Os) = 632487 B <= 1,048,576 B` (`416089 B` spare)**. `-O2`: `elf_alloc=658099 B`, `deepest_stack=8416 B` -> **`PEAK_RAM(-O2) = 667027 B <= 1,048,576 B` (`381549 B` spare)**.
- **Probability Space & Campbell Composition (`M_max=101`, `lam=97.67`, `P(N>=101)=3.8140e-01`, `E[min(N,101)]=95.15`):** Over uniform 256-bit seed `coins0..coins7` under declared PRF heuristic `H1` (`H11`), 1 panel replay of fresh `B5_K20` 288-core `DEN=2^39` raw16 (SHA-256 `9d2a7883cc77db57a69304b6aac67d176a8366659e40b64fec1d64e5af966dc0`, CSV SHA `f23851278d149e74649e117b489450525f9417bece6b96fb639b2eabc9e4090c`) at `F6_AVG=17,536, F7=2^32`, `-8e-5` cap deduction: `p_os99_288=0.403709`, `p_os99_strat=0.391240`, `p_eb99_bg1=0.452052`, `coh_min_p_os99=0.391000`, `bonf10_os_1f=0.400494` (all `>= 0.391000 >= 0.39`).

## 2. Expected vs Worst-Case Reconciliation, `objdump -d` `K_f` Audit & Advice Classification
### Table 2.1: Explicit Worst-Case (`B_TOTAL` Headline) vs Expected Cost Reconciliation
|Component|Strict Worst-Case Bound (billed in `gate-ledger.json`)|Expected Runtime (unclaimed)|Basis|
|---|---:|---:|---|
|`P2` `r=41+IV[0]` 3-way lazy slices|`1,777.0 g/dr` (`839+354+237+347`)|`1,152.0 g/dr`|Zero cross-core independence assumption|
|`P2` `F_6` 7-stage `S0..S4c` + `n1..n3_loc wb=8`|`16,239.3 g/dr` (`M_S0..M_S4C`)|`15,992.9 g/dr`|Enforced stage caps, NOT means|
|`P2` `r=15..41` + `CTRL` + `NAR` + `A4_ALU` + `p2_mem_*`|`54,545.2`+`1,152.0` g/dr|`55,072.2` g/dr|Explicit `p2_mem_*` (`9` rows = `393.3` g/dr)|
|**`B_MAC` Total**|**`71,936.48 g/dr` (`1235859257968039` g/mac)**|**`71,065.04 g/dr`**|**Headline strictly uses worst-case `12824198450329645721616064554845771117673` g**|
|`P1` `B_WIN_P1 / WIN_OUT`|`1,109,671.5 g/out`|`~880,000 g/out`|Incl. `switch(_wi)` `+5,000 g/eq17` & literal `D5..D8` loop caps (`128,033.9` g/out)|

### Table 2.2: Complete `NOINLINE` Call-Site (`K_f_asm` & `v4` `uframe`) Audit (`r42_dw7z_32br_c5_m101_Os.o`)
All hot recursive/DAG `LOCAL_NOINLINE` call sites are eliminated (`s3_to_s4c_dw7z=0`, `eq17_leaf_v13=0`, `dfs_f13_b0=0`, `dfs_dw7z_32br_flat=0` inlined into `phase1_eval_outer`, `phase1_eval_outer=1` via `for(_oi=0..9)`, `dfs_f13_b2=1` via 6-iter `switch(_wi)` loop).
|Function|`K_f` (C / asm `-Os`)|`W_a` / `W_r` (b)|`g/call`|Phase & Ledger Billing Row|
|---|---:|---:|---:|---|
|`dfs_dw7z_32br_flat`|`1` / `1`|`32` / `0`|`3`|P1 — inlined into `phase1_eval_outer` (`p1_dfsl_wb_fr`)|
|`phase1_eval_outer`|`1` / `1`|`0` / `0`|`3`|P1 — `for(_oi=0..9)` single call + `switch(10)` `360 g/o` (`p1_dfsl_wb_fr`)|
|`dfs_f13_b2` / `b7` / `b17` / `b18`|`1` / `1`,`1`,`1`,`1`|`64` / `0`|`3`|P1 — 6-iter `switch(_wi)` loop (`p1_d3_eq17_f13_full`)|
|`f13_leaf_v13`|`1` / `1`|`0` / `0`|`3`|P1 — `CAP_F14` calls (`p1_d58_alu_dc_wb_fr`)|
|`s3_to_s4c_dw7z` / `eq17_leaf_v13` / `dfs_f13_b0`|`ALWAYS_INLINE` / `0`|`—`|`0`|Inlined completely (`0` call edges)|
|`phase1_run_subwindow` / `window` / `collect_routeB_cores`|`1` / `1`,`0`,`1`|`0` / `0,32,32`|`3`/`99`/`99`|P1 outer control (`p1_d01_outer_ts128`)|
|`phase1_close_f14_survivor`|`1` / `1`|`0` / `32`|`99`|P1 (`p1_d58_alu_dc_wb_fr`, `Table D58-1`)|
|`bitwave_lsb_exists_full`|`2` / `2`|`416` / `32`|`1,446`|P1 (`p1_d58_alu_dc_wb_fr`, `Table D58-1`)|
|`extract_lsbeq_fiber`|`2` / `2`|`576` / `32`|`1,926`|P1 (`p1_d58_alu_dc_wb_fr`, `Table D58-1`)|
|`find_rch_exact`|`2` / `2`|`288` / `96`|`1,446`|P1 (`p1_d58_alu_dc_wb_fr`, `Table D58-1`)|
|`scan_ch_s0_all`|`2` / `2`|`352` / `32`|`1,254`|P1 (`p1_d58_alu_dc_wb_fr`, `Table D58-1`)|
|`verify_phase1_core_r42`|`1` / `0`|`192` / `288`|`867`|P1 (`p1_d58_alu_dc_wb_fr`, `Table D58-1`)|
|`count_f7_v16`|`1` / `1`|`32` / `160`|`483`|P1 (`p1_d58_alu_dc_wb_fr`, `Table D58-1`)|
|`compress42_reg`|`3` / `3`|`768` / `256`|`6,921`|P2+P0 (`p2_ctrl_bkt_pack_kf3`; `67,200g` on `F67`)|
|`turboshake128_block_1344`|`3` / `3`|`0` / `0`|`9`|P1+P2 (`p1_d01_outer_ts128`, `p1_d58_alu_dc_wb_fr`, `p2_ctrl_bkt_pack_kf3`)|
|`turboshake128_init_coins`|`1` / `1`|`256` / `0`|`3`|Top-level init (`top_level_dispatcher`)|
|`check_w7_hit_r42_dw7z` / `confirm_candidate` / `confirm_full`|`1` / `1`,`1`,`1`|`608..1344` / `32`|`99`|P2 (`p2_ctrl_bkt_pack_kf3`)|
|`dw7z_pack_bkt_b128` / `run_window_r42` / `phase2_online_r42`|`1` / `1`,`1`,`1`|`0` / `0,32,32`|`3`/`99`/`99`|P2 (`p2_ctrl_bkt_pack_kf3`)|
|`pp_enum_dg` / `pp_find_w14_wit` / `pp_signed_from_mask` / `pp_x3_get` / `pp_y3_get` / `pp_*`|`1..6`|`32..160` / `32`|`99..2,994`|Cold Phase-0 only (`offline_preprocessing_path_const_gen`)|

### Table 2.3: Nonuniform Advice Classification (`nonuniform_advice_log2_bytes = 0`)
|Object / Constant|Source|Category|Advice Bytes|
|---|---|---|---:|
|SHA-256 `IV`, `K[0..41]`, Keccak-`p[1600,12]` `RC`|FIPS 180-4 / RFC 9861|Public spec|`0`|
|`d15=0x7eabc180`, `d14=0x1f380f62`, `d13[0..3]`, `w18[0..3]`, `w14_t[0..5]`, `wf_wit[0..31]`|`preprocess_derive_attack_params()` at runtime|Uniform algorithm (`B_P0_ALU` + `B_P0_MEM`)|`0`|
|`B5_K20` masks (`F=128`), `32br C5` / `r42_p2_dw7z` / `v10_t3` DAGs|Fixed algorithm description (`<< 2^40` bits)|Program code|`0`|
|**Total `nonuniform_advice_log2_bytes`**|—|**Uniform (`0` oracle advice)**|**`0`**|

### Table 2.4: `readelf -sW` 32B Alignment Proof (`union g_arena` at `0x000063c0`, align `32`)
|Symbol|`.bss` Offset|Size (B)|`addr % 32`|
|---|---:|---:|---:|
|`g_arena`|`0x000063c0`|`327680`|`0`|
|`g_pp_x3_k`|`0x000576a0`|`2048`|`0`|
|`g_pp_x3_v`|`0x000572a0`|`1024`|`0`|
|`g_pp_y3_k`|`0x00056ea0`|`1024`|`0`|
|`g_pp_y3_v`|`0x00056ca0`|`512`|`0`|
|`g_pp_x3`|`0x000568a0`|`1024`|`0`|
|`g_pp_y3`|`0x000566a0`|`512`|`0`|
|`g_pp_img`|`0x00056680`|`32`|`0`|
|`g_pp_d13`|`0x00056520`|`16`|`0`|
|`g_pp_w18`|`0x00056500`|`16`|`0`|
|`g_pp_d13_imj0`|`0x000564e0`|`16`|`0`|
|`g_pp_d13_imj1`|`0x000564c0`|`16`|`0`|
|`g_pp_w14_t`|`0x000564a0`|`32`|`0`|
|`g_pp_wf_wit`|`0x000565e0`|`128`|`0`|
|`g_r12_buf`|`0x00005fa0`|`1024`|`0`|
|`g_ext_reach`|`0x000055a0`|`2048`|`0`|
|`g_ext_valid`|`0x00004da0`|`2048`|`0`|
|`g_ext_stk_su`|`0x000045a0`|`2048`|`0`|
|`g_s3_dp`|`0x00002ba0`|`4096`|`0`|
|`g_s3_valid`|`0x00001ba0`|`4096`|`0`|
|`g_s3_stk_st`|`0x000013a0`|`2048`|`0`|
|`g_s3_stk_u`|`0x00000ba0`|`2048`|`0`|
|`g_s3_stk_acc`|`0x000003a0`|`2048`|`0`|

## 3. Exact Ledger Component Breakdown (0-Gate Discrepancy, 59 `addressed_memory_caps` Rows)
### Table 3.1: Direct Gate Components & Memory Category Sums (`B_TOT = 12824198450329645721616064554845771117673`)
|Component / Group|Formula|Exact Gates|
|---|---|---:|
|`offline_preprocessing_path_const_gen`|`P0` ALU/ctrl/frame (`s7f_v3` + `28` extra `wf_wit`)|`495122093898854`|
|`p0_mem_*` (`29` `addressed_memory_caps` rows)|Exact `P0` table + local array ops|`150603175590552644`|
|`p1_d01_outer_ts128`|`P1_G_WIN * 339020276520346862246764216320` (`31,159 g/o`)|`175570605416665907576853097698086092800`|
|`p1_dfsl_flat_alu`|`P1_G_WIN * 5508665861286604490663815435086`|`2852808127675994021147877707744002896690`|
|`p1_dfsl_lfsr4_14b_cap`|`P1_G_WIN * 1341882636088577312295707738112`|`694929368928302040942036543301201428480`|
|`p1_dfsl_wb_fr`|`P1_G_WIN * 1607159908260124220989888266240`|`832310211621482019020911086570936729600`|
|`p1_d3_eq17_f13_full`|`P1_G_WIN * 1883814955933327456815173074944` (`27,458 g/eq17` incl. `switch(_wi)`)|`975583335902134602356509149656525045760`|
|`p1_mem_*` (`21` `addressed_memory_caps` rows)|Exact `P1` close/recovery/core-store memory ops (`Table 3.2`)|`302842886313654820368432246588870993830`|
|`p1_d58_alu_dc_wb_fr`|`P1_G_WIN * 808272551176663132695750828104` (`Table D58-1`, literal C caps)|`418585291146274334823144724591780767160`|
|`p2_r15_41_v10_wc`|`R42_G_MACRO * 696506256457728`|`3703608344863512048103295554308211212288`|
|`p2_ctrl_bkt_pack_kf3`|`R42_G_MACRO * 236182230375408`|`1255877418496564463977807381463530733568`|
|`p2_f6_dw7z_32br_wc`|`R42_G_MACRO * 278989082771972`|`1483498942759034713861989990744469798912`|
|`p2_narrow_caps_u42_u31`|`R42_G_MACRO * 14560467569162`|`77423955196784057737742873413814321152`|
|`p2_a4_w7_f67_c42_alu_only`|`R42_G_MACRO * 2863599780649` (`g_c_*`/`g_pp_d13`/`g_bkt_orig` in `p2_mem_*`)|`15226930046398846431200346184041365504`|
|`p2_mem_*` (`9` `addressed_memory_caps` rows)|Exact `P2` pack/bucket/filter/recovery memory ops (`Table 3.2`)|`35933029636594574034847482136842207232`|
|`target_compressions`|`6 * R42_G_MACRO * 72913`|`2326249271233265272145773068288`|
|`top_level_dispatcher`|Fixed top-level dispatch|`4655`|
|`top_turboshake_init_int64_or`|`64 * 4` init|`256`|
|**TOTAL `absolute_gate_work_bound`**|**Exact integer sum**|**`12824198450329645721616064554845771117673`**|


### Table 3.2: Per-Category `addressed_memory_caps` Region Mapping, Alignment & Source-Line Census (59 Rows: 29 P0 + 21 P1 + 9 P2)
*(Every dynamically indexed array access in P0, P1, and P2 is mapped to its own same-phase `addressed_memory_caps` row with whole-element width `w in {1,8,16,32,64}` inside a bounded aligned region of size `<= 2^ab` elements; `w256_u1_t` stores strictly 1 Boolean bit `{0,1}` in `.v`, and `w256_u{8,32,64}_t` touch only their low `8/32/64` bits. Index/offset arithmetic, mask/shift/word-enable, and merge control are billed separately in the owning phase's ALU/ctrl component. Fixed compile-time loop schedules — `bk=0..127, j=0..4, s=0..659, hw=0..10` on `g_bkt_*`/`hit` in `run_window_r42` and `r=0..14` on `R42_V10_K`/`b0` in `r42_v10_hoist_r15` — are input-independent fixed wiring `ab=0` with `1`-bit OR/MUX2 select circuits billed in `p2_ctrl_bkt_pack_kf3` / `p2_r15_41_v10_wc`.)*
|Category `id`|C Array -> Region|`(op, w, ab)`|Index Bound `<= 2^ab`|Unit Cost (g)|Enforced Count Formula & Source Anchor|Exact Gates|
|---|---|---|---:|---:|---|---:|
|`p0_mem_r32_ab2`|`g_pp_{d13,w18,imj0,imj1}[4]` -> `32B-aligned globals`|`(read,32,2)`|`4=2^2 whole u32`|`288`|`32` (preprocess_derive_attack_params 4x d13/w18 read, `L626`)|`9216`|
|`p0_mem_r32_ab4`|`t_vals,t_n0,t_n1,t_d5[16]` -> `stack local`|`(read,32,4)`|`16=2^4 whole u32`|`1440`|`3147456` (preprocess_derive_attack_params t-table read, `L626`)|`4532336640`|
|`p0_mem_r32_ab5`|`piv[32]` -> `stack local (GF(2))`|`(read,32,5)`|`32=2^5 whole u32`|`2976`|`133156962304` (pp_f14_exact_sat + pp_find_w14_wit pivot read, `L626`)|`396275119816704`|
|`p0_mem_r8_ab5`|`rhs[32]` -> `stack local (GF(2))`|`(read,8,5)`|`32=2^5 whole u8`|`744`|`66584969216` (pp_f14_exact_sat + pp_find_w14_wit rhs read, `L626`)|`49539217096704`|
|`p0_mem_r_ht_ab`|`g_pp_ht_ab[32768]` -> `g_arena.p0 + 0x30000`|`(read,32,15)`|`32,768<=2^15 whole u32`|`3145632`|`36574934432` (preprocess_derive_attack_params hash-table val read, `L626`)|`115051284147201024`|
|`p0_mem_r_ht_c`|`g_pp_ht_c[32768]` -> `g_arena.p0 + 0x20000`|`(read,16,15)`|`32,768<=2^15 whole u16`|`1572816`|`1812431744` (preprocess_derive_attack_params hash-table count read, `L626`)|`2850621645871104`|
|`p0_mem_r_ht_k`|`g_pp_ht_k[32768]` -> `g_arena.p0 + 0x00000`|`(read,32,15)`|`32,768<=2^15 whole u32`|`3145632`|`9420472320` (preprocess_derive_attack_params hash-table key lookup, `L626`)|`29633339184906240`|
|`p0_mem_r_img`|`g_pp_img[8]` -> `g_pp_img (32B align)`|`(read,32,3)`|`8=2^3 whole u32`|`672`|`1081609` (preprocess_derive_attack_params image read, `L626`)|`726841248`|
|`p0_mem_r_x3`|`g_pp_x3[256]` -> `g_pp_x3 (32B align)`|`(read,32,8)`|`256=2^8 whole u32`|`24480`|`512` (preprocess_derive_attack_params x3 sweep, `L626`)|`12533760`|
|`p0_mem_r_x3_k`|`g_pp_x3_k[512]` -> `g_pp_x3_k (32B align)`|`(read,32,9)`|`512=2^9 whole u32`|`49056`|`1610621696` (pp_x3_get key probe (K_f=2), `L626`)|`79010657918976`|
|`p0_mem_r_x3_v`|`g_pp_x3_v[512]` -> `g_pp_x3_v (32B align)`|`(read,16,9)`|`512=2^9 whole u16`|`24528`|`3221234432` (pp_x3_get val read (K_f=2), `L626`)|`79010438148096`|
|`p0_mem_r_y3`|`g_pp_y3[128]` -> `g_pp_y3 (32B align)`|`(read,32,7)`|`128=2^7 whole u32`|`12192`|`640` (preprocess_derive_attack_params y3 sweep, `L626`)|`7802880`|
|`p0_mem_r_y3_k`|`g_pp_y3_k[256]` -> `g_pp_y3_k (32B align)`|`(read,32,8)`|`256=2^8 whole u32`|`24480`|`1610617216` (pp_y3_get key probe (K_f=2), `L626`)|`39427909447680`|
|`p0_mem_r_y3_v`|`g_pp_y3_v[256]` -> `g_pp_y3_v (32B align)`|`(read,16,8)`|`256=2^8 whole u16`|`12240`|`3221229952` (pp_y3_get val read (K_f=2), `L626`)|`39427854612480`|
|`p0_mem_w32_ab2`|`g_pp_{d13,w18,imj0,imj1}[4]` -> `32B-aligned globals`|`(write,32,2)`|`4=2^2 whole u32`|`390`|`16` (preprocess_derive_attack_params 4x d13/w18 write, `L626`)|`6240`|
|`p0_mem_w32_ab3`|`g_pp_w14_t[8]` -> `32B-aligned global`|`(write,32,3)`|`8=2^3 whole u32`|`782`|`6` (preprocess_derive_attack_params 6x w14_t write, `L626`)|`4692`|
|`p0_mem_w32_ab4`|`t_vals,t_n0,t_n1,t_d5[16]` -> `stack local`|`(write,32,4)`|`16=2^4 whole u32`|`1566`|`640` (preprocess_derive_attack_params t-table write, `L626`)|`1002240`|
|`p0_mem_w32_ab5`|`piv[32]` -> `stack local (GF(2))`|`(write,32,5)`|`32=2^5 whole u32`|`3134`|`6309019648` (pp_f14_exact_sat + pp_find_w14_wit pivot write, `L626`)|`19772467576832`|
|`p0_mem_w8_ab5`|`rhs[32]` -> `stack local (GF(2))`|`(write,8,5)`|`32=2^5 whole u8`|`830`|`6309019648` (pp_f14_exact_sat + pp_find_w14_wit rhs write, `L626`)|`5236486307840`|
|`p0_mem_w_ht_ab`|`g_pp_ht_ab[32768]` -> `g_arena.p0 + 0x30000`|`(write,32,15)`|`32,768<=2^15 whole u32`|`3211262`|`406943168` (preprocess_derive_attack_params hash-table val write, `L626`)|`1306801131558016`|
|`p0_mem_w_ht_c`|`g_pp_ht_c[32768]` -> `g_arena.p0 + 0x20000`|`(write,16,15)`|`32,768<=2^15 whole u16`|`1638398`|`67436672` (preprocess_derive_attack_params hash-table count write, `L626`)|`110488108531456`|
|`p0_mem_w_ht_k`|`g_pp_ht_k[32768]` -> `g_arena.p0 + 0x00000`|`(write,32,15)`|`32,768<=2^15 whole u32`|`3211262`|`293634048` (preprocess_derive_attack_params hash-table key insert, `L626`)|`942935860248576`|
|`p0_mem_w_img`|`g_pp_img[8]` -> `g_pp_img (32B align)`|`(write,32,3)`|`8=2^3 whole u32`|`782`|`8` (preprocess_derive_attack_params image write, `L626`)|`6256`|
|`p0_mem_w_x3`|`g_pp_x3[256]` -> `g_pp_x3 (32B align)`|`(write,32,8)`|`256=2^8 whole u32`|`25086`|`256` (preprocess_derive_attack_params x3 fill, `L626`)|`6422016`|
|`p0_mem_w_x3_k`|`g_pp_x3_k[512]` -> `g_pp_x3_k (32B align)`|`(write,32,9)`|`512=2^9 whole u32`|`50174`|`768` (preprocess_derive_attack_params x3 hash insert, `L626`)|`38533632`|
|`p0_mem_w_x3_v`|`g_pp_x3_v[512]` -> `g_pp_x3_v (32B align)`|`(write,16,9)`|`512=2^9 whole u16`|`25598`|`768` (preprocess_derive_attack_params x3 val insert, `L626`)|`19659264`|
|`p0_mem_w_y3`|`g_pp_y3[128]` -> `g_pp_y3 (32B align)`|`(write,32,7)`|`128=2^7 whole u32`|`12542`|`128` (preprocess_derive_attack_params y3 fill, `L626`)|`1605376`|
|`p0_mem_w_y3_k`|`g_pp_y3_k[256]` -> `g_pp_y3_k (32B align)`|`(write,32,8)`|`256=2^8 whole u32`|`25086`|`384` (preprocess_derive_attack_params y3 hash insert, `L626`)|`9633024`|
|`p0_mem_w_y3_v`|`g_pp_y3_v[256]` -> `g_pp_y3_v (32B align)`|`(write,16,8)`|`256=2^8 whole u16`|`12798`|`384` (preprocess_derive_attack_params y3 val insert, `L626`)|`4914432`|
|`p1_mem_r1_ab7`|`g_s3_{dp,valid}[128]` -> `256b-aligned w256_u1_t (1b Boolean {0,1} used)`|`(read,1,7)`|`128=2^7 1b entries`|`381`|`P1_G_WIN * 96691088294339805683122176` (S3_CALLS*(LO18*361+ITERS*1) (`scan_ch_s0_all` L485))|`19078207018130363239768308573787914240`|
|`p1_mem_r32_ab12`|`g_r13_buf[4096]` -> `aligned 4096-entry bank g_arena.p12.r13_buf (index-to-word mapping: 1 element per 256b word, low 32b lane)`|`(read,32,12)`|`4096=2^12 whole u32`|`393120`|`P1_G_WIN * 2190850618344206761984` (CAP_F14*4096 (`phase1_close_f14_survivor` L551))|`446029967346935432052677461357363200`|
|`p1_mem_r32_ab2`|`g_pp_{d13,w18,d13_imj0,d13_imj1}[4]` -> `32B-aligned globals (whole u32)`|`(read,32,2)`|`4=2^2 whole u32`|`288`|`P1_G_WIN * 40152495625585713300864` (CAP_F14*1+EXT*65536+CAP_F7*4 (`L414,L532,L551`))|`5988680780509875306087148240097280`|
|`p1_mem_r32_ab3`|`g_s3_{w9,w8}[8]` -> `256b-aligned w256_u32_t (low 32b)`|`(read,32,3)`|`8=2^3 whole u32`|`672`|`P1_G_WIN * 6034310513320629888` ((CAP_S3+CAP_R8)*8 (`phase1_close_f14_survivor` L551))|`2100018208266919954903203901440`|
|`p1_mem_r32_ab5`|`g_r12_buf[32], g_pp_wf_wit[32]` -> `256b-aligned w256_u32_t / 32B-aligned global`|`(read,32,5)`|`32=2^5 whole u32`|`2976`|`P1_G_WIN * 3013828534834804608` (CAP_F14*1+CAP_EQ12*32 (`phase1_close_f14_survivor` L551))|`4644913173925774853386764472320`|
|`p1_mem_r32_ab6`|`stk_a[33], g_s3_stk_acc[64]` -> `local u32 stack / 256b-aligned w256_u32_t`|`(read,32,6)`|`<=64=2^6 whole u32`|`6048`|`P1_G_WIN * 28473965990124417973051552` (RCH_IT*1+S3*(ITERS+LEAVES) (`L445,L485`))|`89183780347319636734297610368953891840`|
|`p1_mem_r64_ab6`|`g_ext_{reach,valid}[64]` -> `256b-aligned w256_u64_t (low 64b)`|`(read,64,6)`|`64=2^6 whole u64`|`12096`|`P1_G_WIN * 2568373166774506484992288` (EXT*(34+4194304) (`extract_lsbeq_fiber` L414))|`16088888245143714721161526456610641920`|
|`p1_mem_r64_ab7`|`g_c_KEY[128]` -> `g_arena.p12.c.KEY (32B align, whole u64)`|`(read,64,7)`|`128=2^7 whole u64`|`24384`|`P1_G_WIN * 10201` (M_MAX*M_MAX = 101*101 (`phase1_close_f14_survivor` L551))|`128817192632775360`|
|`p1_mem_r8_ab4`|`g_s3_{dw_hi,k_lo,chd,s0L_b,s0R_b}[16]` -> `256b-aligned w256_u8_t (low 8b)`|`(read,8,4)`|`16=2^4 whole u8`|`360`|`P1_G_WIN * 148299215175367800127488000` (S3_CALLS*(LO18*110+ITERS*5) (`scan_ch_s0_all` L485))|`27648239724839906149125610222387200000`|
|`p1_mem_r8_ab6`|`g_ext_stk_su[64],dp/val/stk_s/stk_w[33],g_s3_stk_{st,u}[64]` -> `256b-aligned w256_u8_t / local u8 stack`|`(read,8,6)`|`<=64=2^6 whole u8`|`1512`|`P1_G_WIN * 53189384249736439257308960` (EXT*4194304+RCH*98+RCH_IT*3+S3*ITERS*2 (`L414,L445,L485`))|`41648837778542189448449925249293740800`|
|`p1_mem_w1_ab7`|`g_s3_{dp,valid}[128]` -> `256b-aligned w256_u1_t (1b Boolean {0,1} used)`|`(write,1,7)`|`128=2^7 1b entries`|`638`|`P1_G_WIN * 109345954655971191294001152` (S3_CALLS*LO18*553 (`scan_ch_s0_all` L485))|`36128466852887654252213344611115991040`|
|`p1_mem_w32_ab12`|`g_r13_buf[4096]` -> `aligned 4096-entry bank g_arena.p12.r13_buf (index-to-word mapping: 1 element per 256b word, low 32b lane)`|`(write,32,12)`|`4096=2^12 whole u32`|`401406`|`P1_G_WIN * 2190850618344206761984` (CAP_F14*4096 (`extract_lsbeq_fiber` L414))|`455431178960276668799697418227548160`|
|`p1_mem_w32_ab3`|`g_s3_{w9,w8}[8]` -> `256b-aligned w256_u32_t (low 32b)`|`(write,32,3)`|`8=2^3 whole u32`|`782`|`P1_G_WIN * 6034310513320629888` (S3_CALLS*8 (`scan_ch_s0_all` L485))|`2443771188786802685616525968640`|
|`p1_mem_w32_ab5`|`g_r12_buf[32]` -> `256b-aligned w256_u32_t (low 32b)`|`(write,32,5)`|`32=2^5 whole u32`|`3134`|`P1_G_WIN * 2478952895590613504` (CAP_EQ12*32 (`extract_lsbeq_fiber` L414))|`4023401741529001742006006973440`|
|`p1_mem_w32_ab6`|`stk_a[33], g_s3_stk_acc[64]` -> `local u32 stack / 256b-aligned w256_u32_t`|`(write,32,6)`|`<=64=2^6 whole u32`|`6270`|`P1_G_WIN * 198249130974027229872448` (RCH*1+RCH_IT*1+S3*LO18 (`L445,L485`))|`643731803645105643090401220012278400`|
|`p1_mem_w32_ab7`|`g_c_*{36 u32 arrays}[128]` -> `g_arena.p12.c (32B align, whole u32)`|`(write,32,7)`|`128=2^7 whole u32`|`12542`|`P1_G_WIN * 3636` (M_MAX*36 = 101*36 (`phase1_close_f14_survivor` L551))|`23616569004837480`|
|`p1_mem_w64_ab6`|`g_ext_{reach,valid}[64]` -> `256b-aligned w256_u64_t (low 64b)`|`(write,64,6)`|`64=2^6 whole u64`|`12414`|`P1_G_WIN * 40414632537272253216` (EXT*66 (`extract_lsbeq_fiber` L414))|`259822351138284092560723968144960`|
|`p1_mem_w64_ab7`|`g_c_KEY[128]` -> `g_arena.p12.c.KEY (32B align, whole u64)`|`(write,64,7)`|`128=2^7 whole u64`|`24830`|`P1_G_WIN * 101` (M_MAX*1 = 101 (`phase1_close_f14_survivor` L551))|`1298746009829450`|
|`p1_mem_w8_ab4`|`g_s3_{dw_hi,k_lo,chd,s0L_b,s0R_b}[16]` -> `256b-aligned w256_u8_t (low 8b)`|`(write,8,4)`|`16=2^4 whole u8`|`414`|`P1_G_WIN * 6525182062070094837341664` (S3_CALLS*(22+LO18*33) (`scan_ch_s0_all` L485))|`1399004487920247631932018760136187840`|
|`p1_mem_w8_ab6`|`g_ext_stk_su[64],dp/val/stk_s/stk_w[33],g_s3_stk_{st,u}[64]` -> `256b-aligned w256_u8_t / local u8 stack`|`(write,8,6)`|`<=64=2^6 whole u8`|`1662`|`P1_G_WIN * 81462929645286071175542928` (EXT*(1+2*4194304)+RCH*69+RCH_IT*3+S3*(LO18*2+ITERS*3) (`L414,L445,L485`))|`70116007193682829779489162018326065440`|
|`p1_mem_w8_ab7`|`g_c_{B01,D13_ID}[128]` -> `g_arena.p12.c (32B align, low 8b)`|`(write,8,7)`|`128=2^7 whole u8`|`3326`|`P1_G_WIN * 202` (M_MAX*2 = 101*2 (`phase1_close_f14_survivor` L551))|`347936305170580`|
|`p2_mem_r32_ab2`|`g_pp_d13[4]` -> `32B-aligned global (whole u32)`|`(read,32,2)`|`4=2^2 whole u32`|`288`|`256` per macro (R42_G_MACRO*CAP_W16 (`confirm_full_r42` L3665))|`392041899865790238560027148288`|
|`p2_mem_r32_ab7`|`g_c_*{CGIV,C6B,M54X,CH54B,CH54X,S6_0..7,WL_6..15,WR_8..10,W16,L17_0..7}[128]` -> `g_arena.p12.c (32B align, whole u32)`|`(read,32,7)`|`128=2^7 whole u32`|`12192`|`467727563` per macro (R42_G_MACRO*(6*101+5*CAP_W7P+9*CAP_F67+29*CAP_W16) (`L3802,L3776,L3713,L3665`))|`30322705608204093892656909068865110016`|
|`p2_mem_r64_ab4`|`g_bkt_{live,fam,u0,u1,u2}[11]` -> `g_arena.p12.c (32B align, whole u64, kw=sl>>6)`|`(read,64,4)`|`11<=16=2^4 whole u64`|`2880`|`505` per macro (R42_G_MACRO*(5*101) (`dw7z_pack_bkt_b128` L3802))|`7733639040321252752844285542400`|
|`p2_mem_r8_ab10`|`g_bkt_orig[660]` -> `aligned 1024-entry bank g_arena.p12.c.BKT_ORIG (index-to-word mapping: 1 u8 per slot)`|`(read,8,10)`|`660<=1024=2^10 whole u8`|`24552`|`38225611` per macro (R42_G_MACRO*(CAP_W7+100) (`run_window_r42` L3825))|`4990468784716788676344086026059251712`|
|`p2_mem_r8_ab7`|`cnt[128], g_c_{B01,D13_ID}[128]` -> `stack u8[128] / g_arena.p12.c (32B align, whole u8)`|`(read,8,7)`|`128=2^7 whole u8`|`3048`|`38226225` per macro (R42_G_MACRO*(2*101+CAP_W7P+2*CAP_W16) (`L3802,L3776,L3665`))|`619550064439954514216766852091084800`|
|`p2_mem_w32_ab10`|`g_bkt_{C6B,CGIV,M54X,CH54B,CH54X}[660]` -> `aligned 1024-entry bank g_arena.p12.c (index-to-word mapping: 1 u32 per slot)`|`(write,32,10)`|`660<=1024=2^10 whole u32`|`100350`|`505` per macro (R42_G_MACRO*(5*101) (`dw7z_pack_bkt_b128` L3802))|`269468985311193650606918074368000`|
|`p2_mem_w64_ab4`|`g_bkt_{live,fam,u0,u1,u2}[11]` -> `g_arena.p12.c (32B align, whole u64, kw=sl>>6)`|`(write,64,4)`|`11<=16=2^4 whole u64`|`3102`|`560` per macro (R42_G_MACRO*(55+5*101) (`dw7z_pack_bkt_b128` L3802))|`9236976794363898915030847979520`|
|`p2_mem_w8_ab10`|`g_bkt_orig[660]` -> `aligned 1024-entry bank g_arena.p12.c.BKT_ORIG (index-to-word mapping: 1 u8 per slot)`|`(write,8,10)`|`660<=1024=2^10 whole u8`|`26622`|`101` per macro (R42_G_MACRO*101 (`dw7z_pack_bkt_b128` L3802))|`14297565175793916026820872896512`|
|`p2_mem_w8_ab7`|`cnt[128]` -> `stack local u8[128] (whole u8)`|`(write,8,7)`|`128=2^7 whole u8`|`3326`|`229` per macro (R42_G_MACRO*(128+101) (`dw7z_pack_bkt_b128` L3802))|`4050025515413121180015718825984`|

### Table 3.3: Per-Component Circuit-to-Total & Execution-Multiplicity Derivations (14 Direct + `target_compressions` + `TS128` Init)
*(Preprocessing completeness: ALL runtime uniform parameter derivation, `d15/d14/d13/w18/w14_t/wf_wit[0..31]` search, `g_pp_*` table setup, and witness verification are included in `B_PRE` via `offline_preprocessing_path_const_gen` + 29 `p0_mem_*` rows + `B_P1`. Constant-size offline design synthesis of `B5_K20` masks and `32br C5`/`v10_t3` Boolean DAGs is fixed algorithm code `<< 2^40` bits [`nonuniform_advice_log2_bytes = 0`].)*
|Ledger `id`|Circuit-to-Total Derivation (`per-event x enforced multiplicity`)|Source Anchor|Exact Total Gates|
|---|---|---|---:|
|`offline_preprocessing_path_const_gen`|`s7f_v3 B_P0_ALU + 7 * P0_EXTRA_WF` (28 extra 32br `wf_wit` searches; ALL P0 ALU/ctrl/frame/hash/GF(2)/verify)|`L626`|`495122093898854`|
|`p1_d01_outer_ts128`|`P1_G_WIN(517876415) * WIN_OUT(10880332376531559493140480) * 31159` (`B5_K20` 10-outer/TS128 unpack + outer ctrl + 2-fam header + P1 outer frames)|`L347`, `L1136`|`175570605416665907576853097698086092800`|
|`p1_dfsl_flat_alu`|`P1_G_WIN(517876415) * (Q_EV*66 + P15_EV*52 + P16_EV*60 + EX1_EV*47 + ADV_G + ELRH_B4_EV*126 + ELRH_B19_EV*52 + ELRH_B20_EV*44 + ELRH_B23_EV*36 + ELRH_B24_EV*28)`|`L1136`|`2852808127675994021147877707744002896690`|
|`p1_dfsl_lfsr4_14b_cap`|`P1_G_WIN(517876415) * (NTOT_EV*22 + N_HI_TOT*87 + WIN_OUT*1256)` (`bool_lfsr4` + `!_stop` + `h<16383u` + 4x u64 commit/outer)|`L1136`|`694929368928302040942036543301201428480`|
|`p1_dfsl_wb_fr`|`P1_G_WIN(517876415) * (3*(17*Q_EV+10*P15_EV+13*P16_EV+6*EX1_EV) + WIN_OUT*366)` (`flat_mid_wb` + `K_f=1` + `switch(10)` mux)|`L1136`|`832310211621482019020911086570936729600`|
|`p1_d3_eq17_f13_full`|`P1_G_WIN(517876415) * EQ17_EV(68607143853642925807239168) * 27458` (`22458` base + `5000` for 6-iter `switch(_wi)` constant `MUX2` over `g_pp_d13[0..3]`/`g_pp_w14_t[0..5]`; 0 dynamic reads!)|`L738`, `L737`|`975583335902134602356509149656525045760`|
|`p1_d58_alu_dc_wb_fr`|`P1_G_WIN(517876415) * 808272551176663132695750828104` — exact literal C-enforced worst-case sum across all 12 rows of Table D58-1 (`0` scaling factors; memory in 21 `p1_mem_*` rows)|`L412`, `L414`, `L445`, `L485`, `L532`, `L551`|`418585291146274334823144724591780767160`|
|`p2_r15_41_v10_wc`|`R42_G_MACRO(5317408581078969164496896) * (s7f P2_G_R15_41 + a3_g + 452 * MACRO_DRAWS)` (strict WC `1777 g/dr` 3-way lazy `r=41+IV0`; `R42_V10_K` and `b0` use fixed `for r=0..14` compile-time wiring `MUX2`)|`L1460`, `L3825`|`3703608344863512048103295554308211212288`|
|`p2_ctrl_bkt_pack_kf3`|`R42_G_MACRO(5317408581078969164496896) * 236182230375408` (exact `M=101` `P2_CTRL_NEW=105409063142685`, `BKT_LOOP=7612`, `K_f=3`, `TS128`, `A1/A2`, pack ctrl; fixed schedule `bk=0..127,j=0..4,s=0..659,hw=0..10` wires `BKT_C6B, BKT_CGIV, BKT_M54X, BKT_CH54B, BKT_CH54X, BKT_LV, BKT_FAM, BKT_U0, BKT_U1, BKT_U2, hit` via `MUX2`/1-bit OR select circuit; dynamic pack/reads billed in `p2_mem_*`)|`L3802`, `L3825`, `L3922`|`1255877418496564463977807381463530733568`|
|`p2_f6_dw7z_32br_wc`|`R42_G_MACRO(5317408581078969164496896) * (M_S0*66 + M_S1*99 + M_S2*141 + M_S3*109 + CAP_S4A*149 + CAP_S4B*105 + CAP_S4C*174)` (`n1..n3_loc wb=8`, `S4c` incl. `3 ^fam`)|`L3419`, `L3643`, `L3746`|`1483498942759034713861989990744469798912`|
|`p2_narrow_caps_u42_u31`|`R42_G_MACRO(5317408581078969164496896) * (MACRO_DRAWS*(184+180+172+45) + CAP_S4A*138 + CAP_S4B*126 + CAP_S4C*114)`|`L3825`|`77423955196784057737742873413814321152`|
|`p2_a4_w7_f67_c42_alu_only`|`R42_G_MACRO(5317408581078969164496896) * 2863599780649` (`ctz + a4a + a4b + a4c1 + a4c2` pure ALU + `compress42_reg=67200g` on `F67`; ALL `g_c_*[ci]`/`g_pp_d13`/`g_bkt_orig` reads split to `p2_mem_r32_ab7`, `p2_mem_r8_ab7`, `p2_mem_r32_ab2`, `p2_mem_r8_ab10`)|`L3776`, `L3713`, `L3665`, `L3795`|`15226930046398846431200346184041365504`|
|`top_level_dispatcher`|`Fixed top-level call/dispatch/branch frame for r42_dw7z_32br_c5_attack()`|`L3938`|`4655`|
|`target_compressions`|`6 * R42_G_MACRO(5317408581078969164496896) * N_42(72913)` — deterministically C-enforced by `if(g_macro_n_g1>=R42_CAP_G1_MACRO)` (`R42_CAP_G1_MACRO=3` x `2` `compress42_reg` calls `hl,hr` in `confirm_full_r42` `L3706` = `6`/macro max; `F67` calls billed inside `p2_a4_w7_f67_c42_alu_only`)|`L3665`, `L3706`|`2326249271233265272145773068288`|
|`top_turboshake_init_int64_or`|`64 * 4 = 256` (`turboshake128_init_coins` state init)|`L3938`|`256`|

### Table D58-1: Deterministic C-Enforced Worst-Case Breakdown for `p1_d58_alu_dc_wb_fr` (Per Window, `P1_G_WIN = 517876415`, Sum = `808272551176663132695750828104` g/win)
*(Enforced C `#define` bounds: `P1_CAP_F14=534875639244191104`, `P1_CAP_EQ12=77467277987206672`, `P1_CAP_R11=83809868240564304`, `P1_CAP_R10=83809868240564304`, `P1_CAP_S3=83809868240564304`, `P1_CAP_R8=670478945924514432`, `P1_CAP_F7=5363831567396115456`, `P1_CAP_RCH_HI=28`, `P1_OUT_CAP_HOST=4096`, `P1_OUT_CAP_R12=32`, `P1_D_MAX_HOST=65536`, `P1_DFS_ITERS_HOST=4194304`, `P1_S3_LO18_LIM=262144`, `P1_S3_TOT_ITERS=33554432`, `P1_S3_TOT_LEAVES=4194304`, `P1_S3_ROOT_CAP=8`, `R42_MAX_CORES=101`. Memory ops are separately priced in the 21 `p1_mem_*` rows of Table 3.2.)*
|Sub-component|Enforced Multiplicity `mult`|ALU g/ev|`dc/wb/fr` g/ev|`mult*(ALU+dcwbfr)` g/win|
|---|---:|---:|---:|---:|
|`D58_f13_leaf_ts_fr`|`534875639244191104`|`77918`|`0`|`41676440058628882441472`|
|`D58_close_entry`|`534875639244191104`|`15000`|`99`|`8076087276948041479296`|
|`D58_bw_eq13_eq12`|`2191385493983450953088`|`288287`|`130854`|`918499507333717615928257408`|
|`D58_ext_eq13_eq12`|`612342917231397776`|`38131960192`|`1812622470`|`24459782274839792645234959712`|
|`D58_i13_loop_body`|`2190850618344206761984`|`4000`|`0`|`8763402473376827047936000`|
|`D58_i12_loop_body`|`2478952895590613504`|`4000`|`0`|`9915811582362454016000`|
|`D58_find_rch_dp`|`167619736481128608`|`1783808`|`32166`|`304393083336581042784192`|
|`D58_find_rch_dfs_iters`|`516676453800348573856`|`4804`|`420`|`2699117794653020949823744`|
|`D58_scan_ch_s0_all`|`754288814165078736`|`1023947051312`|`13960742118`|`782882238719008198643973504480`|
|`D58_j9_j8_loop_bodies`|`6034310513320629888`|`4000`|`0`|`24137242053282519552000`|
|`D58_verify_core_f7`|`5363831567396115456`|`32200`|`1350`|`179956549086139673548800`|
|`D58_core_store_m101`|`101`|`25000`|`0`|`2525000`|

## 4. `100,000`-Outer Live `TS128` `P1` Census, Cap Budgets & Exact `Multinomial(101, 128, 5, 20)`
### Table 4.1: Level-1 Sub-Window (`SUB_OUT = 10 * SUB_BLKS`) Live `100,000`-Outer `C5` Census (`tot_loc_cap = 0`, `tot_f14 = 0`)
|Counter|Stride|Scaled Mean (100k)|Reserve `MEAN_*`|`sd_blk_out`|`max_o`|`max_b`|`P1_SUB_CAP`|Block Cheb|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|`q_hi`|`15`|`600.1206`|`612.1230`|`205.6874`|`1001`|`1586`|`25855509167273672`|`1.000e-08`|
|`p15_hi`|`15`|`616.6290`|`628.9616`|`338.2584`|`2714`|`3043`|`26573487945510280`|`1.000e-08`|
|`p16_hi`|`15`|`1891.8939`|`1929.7318`|`735.4360`|`4823`|`6397`|`81514699070584768`|`1.000e-08`|
|`ex1_hi`|`15`|`1194.1257`|`1218.0082`|`601.6572`|`4312`|`5557`|`51457745502182024`|`1.000e-08`|
|`eq17`|`1`|`5.9950`|`6.2948`|`8.6266`|`2450`|`2510`|`3993461365649227`|`1.000e-08`|
|`f13_p`|`1`|`55.2396`|`58.0015`|`80.2630`|`22692`|`23232`|`36797339496134760`|`1.000e-08`|
|`f13_ex`|`1`|`72.2974`|`75.9123`|`109.4990`|`29463`|`29949`|`48163800704379296`|`1.000e-08`|
*(Sum Block First-Hit Chebyshev = `7.000e-08 << 8.000e-05`! All 4 DFS node-class counters stay strictly `< 16,383` on `100,000/100,000` outers.)*

### Table 4.2: Phase-2 Stage Caps (`Var(N_Si) <= M * mu_Si`, `M=101`) & Exact Bucket Overflow
- `S1`: `CAP=884,673,929,455` (`Cheb=3.000e-07`); `S2`: `CAP=444,673,489,449` (`Cheb=3.700e-07`); `S3`: `CAP=85,389,319,603` (`Cheb=5.000e-07`).
- `S4a`: `CAP=30,084,060,858` (`Cheb=3.100e-07`); `S4b`: `CAP=2,930,264,269` (`Cheb=3.800e-07`); `S4c`: `CAP=510,086,640` (`Cheb=4.300e-07`).
- `W7`: `CAP=38,225,511` (`Cheb=1.084e-06`); `W7P`: `CAP=38,225,511` (`Cheb=1.084e-06`); `F67`: `CAP=30,732,442` (`Cheb=1.348e-06`); `W16`: `CAP=256` (`Cheb=2.600e-08`).
- **Phase-2 Chebyshev Sum:** `5.831e-06 << 8.000e-05`. **Exact `Multinomial(M=101, B=128, C=5, O=20)` Overflow Bound:** `P_Pois(ovf > 20) = 8.541e-24`, **`P_Mult(ovf > 20) <= 2.153e-22`**.

## 5. `B5_K20` 288-Core Panel (`F=128`), Exact `Y_MULT_C5` Verification & Sensitivity Analysis
- **Panel:** 1 panel replay of fresh `B5_K20` 288-core `DEN=2^39` raw16 (SHA-256 `9d2a7883cc77db57a69304b6aac67d176a8366659e40b64fec1d64e5af966dc0`, CSV SHA `f23851278d149e74649e117b489450525f9417bece6b96fb639b2eabc9e4090c`), `M=101`, `lam=97.67`, `F6_AVG=17,536`, `F7=2^32`, `-8e-5` cap deduction: `pos=0.403709`, `ps=0.391240`, `peb=0.452052`, `cn=0.391000`, `bonf10=0.400494` (all `>= 0.391000 >= 0.39`).
- **Exact Zero-MC `Y_MULT_C5` (used strictly in `P1_G_WIN` sizing, NEVER in any direct gate count!):** Real `s7f_v3 4br` (`d15=0x80cc4280-db, d6=0x7eabbe80+db`): `JNT = 8.723205e+18`. `dw7z C5` (`fam0=fam1, strict_m3=1, n15=1536, n16=524288`): `JNT = 3.019829e+19` (`0.5*32br_C5/s7f_4br = 3.4618x`). Empirical `N=2,097,152` `P1` `r=8` census = `0.48158 +/- 0.035` vs `0.500` theorem.
- **Sensitivity summary (unclaimed):** empirical `r=8=0.4816x` -> `+0.014 b`; `B5_K20` `1.1488x` `P1` yield -> `-0.063 b`; `M*=95` -> `-0.002 b`.

## 6. Organizer Public-Seed Trial-0 Verbatim Outputs (12 Deterministic Pure-Python Stdlib Scripts)
- `verify_r42_dw7z_binding_path.py` trial 0: `{"messages":16,"back_solve_s6_ok":16,"complete":1}`
- `verify_r42_dw7z_fips_s27_witness.py` trial 0: `{"r31_cal_wit_ok":1,"s28_r27_cancel_eq":1,"dw29_img_eq_d13":1,"neg42_ok":1,"tail42_eq":1,"complete":1}`
- `verify_r42_dw7z_h11_real.py` trial 0: `{"bank_k":10,"shared_draws":64,"h11_wins":32,"h11_arr_sum":10,"h11_disp":0.9161,"h11_key_col":0,"h11_bank_uniq8":10,"h11_p2_hits":3,"h11_p2_ovl":0,"h11_ovl_rate":0.0,"h11_p_union_th":0.921929,"complete":1}`
- `verify_r42_dw7z_h1_h2_live.py` trial 0: `{"n_draws":64,"ts128_live_ok":1,"ts128_kat_ok":1,"ts128_avalanche_ok":1,"h1_par_err":0,"marg0_lo2":16,"marg1_lo2":13,"joint_lo2":4,"complete":1}`
- `verify_r42_dw7z_h4_bound.py` trial 0: `{"n_checked":64,"b8f1_b15f1_ok":64,"f19_m3_ok":64,"r8_target_ok":1,"h4_chain_check_ok":1,"complete":1}`
- `verify_r42_dw7z_h6_panel.py` trial 0: `{"prov_ok":288,"panel_digest_ok":1,"p_os99_288":0.403709,"p_os99_strat":0.39124,"p_eb99_bg1":0.452052,"coh_min_p_os99":0.391,"bonf10_os_1f":0.400494,"f27_pair_given_42r":0.249622,"r_g8":0,"fail_cnt":0,"single_csv_replay_not_256_iid":1,"independent_panel_count":1,"adds_statistical_power_per_trial":0,"complete":1}`
- `verify_r42_dw7z_h6_regen.py` trial 0: `{"regen_cores":256,"total_r19_fails":0,"f27_hits":0,"archival_replay":0,"holdout_nonce_present":0,"h6_live_regen_ok":1,"complete":1}`
- `verify_r42_dw7z_h7_overflow.py` trial 0: `{"p_s1":0.5,"p_s2":0.25,"p_s3":0.046875,"rtb":0,"s04_mis":0,"cheb_sum":8.431e-06,"mult_ovf20_ub":2.1534090370981537e-22,"h7_overflow_ok":1}`
- `verify_r42_dw7z_h8_h10_regen.py` trial 0: `{"n_outers":10,"trips_h10":0,"bdet_viol":0,"lfsr4_per_ok":1,"cap_guard_ok":1,"complete":1}`
- `verify_r42_dw7z_kat.py` trial 0: `{"g_ts128":74624,"g_s0":66,"g_s1":75,"g_s2":117,"g_s3":85,"g_s4a":149,"g_s4b":105,"g_s4c":174,"ts_kat_ok":1,"pk_ok":1,"nb42_ok":1,"s1_id_bad":0,"ctz_bad":0,"kat_bad":0,"complete":1}`
- `verify_r42_dw7z_liveslot_macro.py` trial 0: `{"k_retained":90,"slots_packed":90,"ovf_used":0,"dummy_slot_hits":0,"live_guard_ok":1,"complete":1}`
- `verify_r42_dw7z_p8.py` trial 0: `{"b5_free_bits":128,"br32_ok":32,"dw7_zero_ok":32,"f19_ok":32,"d13_4x_ok":1,"cube13_dim_ok":1,"cube13_64_ok":64,"r8_dw7z_ok":1,"all_kat_ok":1,"complete":1}`

## 7. Honest Heuristic Scope & Limitations (`H1..H12`)
- All 12 pure-Python stdlib scripts are deterministic (`PYTHONHASHSEED=0 == 1`), perform zero external file reads and zero compiler calls, emit `<= 16` scalar keys/trial, and total `49303 B <= 65,536 B`. Zero organizer scripts claim a full 42-round collision.
- `H6`: `verify_r42_dw7z_h6_panel.py` performs 1 panel replay of fresh `B5_K20` 288-core `DEN=2^39` raw16 (`9d2a7883cc77db57a69304b6aac67d176a8366659e40b64fec1d64e5af966dc0`) and runs live Arm R 42R FIPS-180-4 forward compression across all 256 trials; population transfer from the non-holdout panel remains a declared premise.
- `H7`: `verify_r42_dw7z_h7_overflow.py` exhaustively enumerates `2^15` `w[0..14]` tuples for `dw7z` `S0..S3` (`p=1/2, 1/4, 3/64`), checks `nb42=~b42` and `c6e=(c6s-mb)&M` roundtrip + live seeded `S0..S4c` cube parity, `M=101` `Var<=M*mu` Chebyshev sum (`5.831e-06 << 8e-5`), and exact `Multinomial(101,128,5,20) <= 2.153e-22`.
- `H8` & `H10`: `verify_r42_dw7z_h8_h10_regen.py` runs live `B5_K20` 10-outer checks (`trips_h10=0, bdet_viol=0`, computed dynamically). Full-window moment transfer from the `100,000`-outer compiled C census (`tot_loc_cap=0`, Cheb sum `7.000e-08 << 8e-5`) remains a declared premise.
- `H11`: `verify_r42_dw7z_h11_real.py` executes live backward bank generation and unmodified 42R shared-draw `p=6` checks across all 256 trials. Campbell Compound-Poisson composition (`N~Poisson(97.67)`, `M_max=101, P(N>=101)=3.8140e-01`) is a declared heuristic consequence of `H1/H2/H4/H6`.

## Exact exhibited C99 source
File: `r42_dw7z_32br_c5_m101.c` (`236778` B, SHA-256 `138babdf7aee6351a77df81a5a6a0958f1596636c7b0f355e2858c012d3641ac`).
```c
/*r42_dw7z_32br_c5_m101.c:Freestanding SHA-256 R=42 dW[7]==0 32br C5 [16x 0x03c180+16x 0x043e80] b8f=1&b15f=1 [0g gm12]+f19=0+F21+B13+N1617+flattened dfs_dw7z_32br_flat [K_f=1,0 recursion,0 arrays,4-class LFSR4+14b cap]+ALWAYS_INLINE s3_to_s4c/eq17/f13_b0 [uframe=0]+B5_K20 F=128 10-outer/TS128+4x d13/w18+W14_ZERO=0,C27Z=0 [b0_free=128b]+v10 3-way lazy r=41+IV0+nb42=~a41+0-FN/0-FP 32br dw7z F6 B=128 C=5 O=20 [660 slots]+F7=2^32+M_max=101 ab=7 mem=20+union g_arena+RFC 9861 TS128*/
#include <stdint.h>
typedef uint8_t u8;typedef uint32_t u32;typedef uint64_t u64;typedef uint16_t u16;/* g_pp_ht_* aliased in 32B-aligned g_arena.p0 below (disjoint lifetime from g_c_*!) */static u32 g_pp_x3_k[512] __attribute__((aligned(32)));static u16 g_pp_x3_v[512] __attribute__((aligned(32)));static u32 g_pp_y3_k[256] __attribute__((aligned(32)));static u16 g_pp_y3_v[256] __attribute__((aligned(32)));static u32 g_pp_x3[256] __attribute__((aligned(32)));static u32 g_pp_y3[128] __attribute__((aligned(32)));static u32 g_pp_img[8] __attribute__((aligned(32)));static u32 g_pp_dk,g_pp_dw_m1,g_pp_dw_m2,g_pp_dw_m3,g_pp_dw_m4,g_pp_dw_m5,g_pp_dw_m6,g_pp_dw_m7,g_pp_dw_front;
static u32 g_pp_t_wt1,g_pp_wf_wit[32] __attribute__((aligned(32))); static u32 g_p1_b01,g_pp_dw_next,g_pp_w_ref,g_pp_w_m1,g_pp_w_m2_wit;static u32 g_pp_ring_ca,g_pp_ring_ce,g_pp_ring_apm,g_pp_core_xa;static u32 g_pp_core_me4,g_pp_core_ve4,g_pp_core_m_a19,g_pp_core_a1_19,g_pp_core_a2_19;static u32 g_pp_core_m_e20,g_pp_core_e1_20,g_pp_core_e2_20,g_pp_core_m_e19,g_pp_core_e1_19,g_pp_core_e2_19,g_pp_core_de18;static u32 g_pp_k6_sup,g_pp_cg25_mask_u0,g_pp_cg25_val_u0,g_pp_cg25_mask_u2,g_pp_cg25_val_u2,g_pp_cg25_mask_u4;
static u32 g_pp_A_top,g_pp_E_top,g_pp_KW_topL,g_pp_KW_topR,g_pp_KW_m1L,g_pp_KW_m1R,g_pp_K_m2R,g_pp_KW_m3R,g_pp_DW_FP;static u32 g_pp_S0_MA19,g_pp_S0_DK,g_pp_S1_ME20,g_pp_S1_ME19;static u32 g_pp_core_me4_2q,g_pp_core_ve4_2q;
#define B31_DK g_pp_dk
#define R42_DW17 g_pp_dw_m1
#define R42_DW16 g_pp_dw_m2
#define R42_DW15 g_pp_dw_m3
#define R42_DW14 g_pp_dw_m4
#define R42_DW13 g_pp_dw_m5
#define R42_DW12 g_pp_dw_m6
#define R42_DW11 g_pp_dw_m7
#define R42_DW6 g_pp_dw_front
#define R42_T7_WT1 g_pp_t_wt1
#define R42_W6_WIT g_pp_wf_wit[0]
#define R42_DW7Z_FV_BASE_0 0x40004090u
#define R42_W18_REF g_pp_w_ref
#define R42_W17_L g_pp_w_m1
#define RING_CA g_pp_ring_ca
#define RING_CE g_pp_ring_ce
#define RING_APM g_pp_ring_apm
#define CORE_XA g_pp_core_xa
#define CORE_ME4_1Q g_pp_core_me4
#define CORE_VE4_1Q g_pp_core_ve4
#define CORE_ME4_2Q g_pp_core_me4_2q
#define CORE_VE4_2Q g_pp_core_ve4_2q
#define CORE_M_A19 g_pp_core_m_a19
#define CORE_A1_19 g_pp_core_a1_19
#define CORE_A2_19 g_pp_core_a2_19
#define CORE_M_E20 g_pp_core_m_e20
#define CORE_E1_20 g_pp_core_e1_20
#define CORE_E2_20 g_pp_core_e2_20
#define CORE_M_E19 g_pp_core_m_e19
#define CORE_E1_19 g_pp_core_e1_19
#define CORE_E2_19 g_pp_core_e2_19
#define CORE_DE18 g_pp_core_de18
#define CG25_C0M g_pp_cg25_mask_u0
#define CG25_C0V g_pp_cg25_val_u0
#define CG25_C2M g_pp_cg25_mask_u2
#define CG25_C2V g_pp_cg25_val_u2
#define CG25_C4V g_pp_cg25_mask_u4
static u32 g_pp_dw7_p0,g_pp_dw7_p1,g_pp_dw7_p2,g_pp_dw7_p3;static u32 g_pp_w7_p0,g_pp_w7_p1,g_pp_w7_p2,g_pp_w7_p3;static u32 g_pp_d13[4] __attribute__((aligned(32)));static u32 g_pp_w18[4] __attribute__((aligned(32)));static u32 g_pp_d13_imj0[4] __attribute__((aligned(32)));static u32 g_pp_d13_imj1[4] __attribute__((aligned(32)));static u32 g_pp_w14_t[8] __attribute__((aligned(32)));static u32 g_p1_d13_id=0u;
#define R42_K6_SUP g_pp_k6_sup
/* R42-B1: zero g_p1_el / rh arrays — algebraic masked sub inside dfs_dw7z_32br_flat! */
#define R42_NEG_DW14 (0u - g_pp_dw_m4)
typedef struct{u64 w0,w1,w2,w3;}u256_t;
#ifndef P1_WIN_BLOCKS
#endif
#ifndef P1_WIN_TRIALS
#endif
#ifndef P1_OUT_CAP_PFX15
#endif
#ifndef P1_WIN_CAP_PFX15
#endif
#ifndef P1_CAP_F14
#define P1_CS_INIT_V3 0x00002000u
#ifndef P1_SUB_BLKS
#define P1_SUB_BLKS 63331869759897ULL
#endif
#ifndef P1_N_SUB
#define P1_N_SUB 17179869184ULL
#endif
#define P1_SUB_CAP_Q_HI 25855509167273672ULL
#define P1_SUB_CAP_P17_HI 26573487945510280ULL
#define P1_SUB_CAP_P18_HI 81514699070584768ULL
#define P1_SUB_CAP_EX1_HI 51457745502182024ULL
#define P1_SUB_CAP_EQ17 3993461365649227ULL
#define P1_SUB_CAP_F13_P 36797339496134760ULL
#define P1_SUB_CAP_F13_EX 48163800704379296ULL
#define P1_CAP_F14 534875639244191104ULL
#endif
#ifndef P1_CAP_EQ12
#define P1_CAP_EQ12 77467277987206672ULL
#endif
#ifndef P1_CAP_R11
#define P1_CAP_R11 83809868240564304ULL
#endif
#ifndef P1_OUT_CAP_R12
#define P1_OUT_CAP_R12 32u
#endif
#ifndef P1_CAP_R10
#define P1_CAP_R10 83809868240564304ULL
#endif
#ifndef P1_CAP_S3
#define P1_CAP_S3 83809868240564304ULL
#endif
#ifndef P1_CAP_R8
#define P1_CAP_R8 670478945924514432ULL
#endif
#ifndef P1_CAP_F7
#define P1_CAP_F7 5363831567396115456ULL
#endif
#ifndef P1_D_MAX_HOST
#define P1_D_MAX_HOST 65536u
#endif
#ifndef P1_OUT_CAP_HOST
#define P1_OUT_CAP_HOST 4096u
#endif
#ifndef P1_DFS_ITERS_HOST
#define P1_DFS_ITERS_HOST 4194304u
#endif
#ifndef P1_FIBER_MASK
#define P1_FIBER_MASK 0xFFFFFFFFu
#endif
#ifndef P1_S3_LO18_LIM
#define P1_S3_LO18_LIM 262144u
#define P1_S3_TOT_ITERS 33554432u
#define P1_S3_TOT_LEAVES 4194304u
#define P1_S3_ROOT_CAP 8u
#endif
#define R42_WIN_DRAWS 4294967296ULL
#define R42_K_MACRO 4u
#define R42_MAX_CORES 101u
#define R42_CORE_BANK 128u
#define R42_CAP_W7_MACRO 38225511u
#define R42_CAP_W7P_MACRO 38225511u
#define R42_CAP_W16_MACRO 256u
#define R42_CAP_S1_MACRO 884673929455ULL
#define R42_CAP_S2_MACRO 444673489449ULL
#define R42_CAP_S3_MACRO 85389319603ULL
#define R42_CAP_S4A_MACRO 30084060858ULL
#define R42_CAP_S4B_MACRO 2930264269ULL
#define R42_CAP_S4C_MACRO 510086640ULL
#define R42_CAP_F67_MACRO 30732442u
#define R42_CAP_G1_MACRO 3u
#define R42_F7_MIN_CARD 0u
#define P1_G_WIN_HI 0ULL
#define P1_G_WIN_LO 517876415ULL
#define R42_G_MACRO_HI 288257ULL
#define R42_G_MACRO_LO 5474623674944323584ULL
#define SHA256_IV_0 0x6a09e667u
#define SHA256_IV_1 0xbb67ae85u
#define SHA256_IV_2 0x3c6ef372u
#define SHA256_IV_3 0xa54ff53au
#define SHA256_IV_4 0x510e527fu
#define SHA256_IV_5 0x9b05688cu
#define SHA256_IV_6 0x1f83d9abu
#define SHA256_IV_7 0x5be0cd19u
#define SHA256_K_0 0x428a2f98u
#define SHA256_K_1 0x71374491u
#define SHA256_K_2 0xb5c0fbcfu
#define SHA256_K_3 0xe9b5dba5u
#define SHA256_K_4 0x3956c25bu
#define SHA256_K_5 0x59f111f1u
#define SHA256_K_6 0x923f82a4u
#define SHA256_K_7 0xab1c5ed5u
#define SHA256_K_8 0xd807aa98u
#define SHA256_K_9 0x12835b01u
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
#define IMG_DS1_4 0xffe05000u
#define IMG_DS1_5 0xffdfd000u
typedef struct{u32 AL10,AR10,AL9,AR9,AL8,AR8;u32 EL13,ER13,EL12,ER12;u32 T1_14_L,T1_14_R,T1_13_L,T1_13_R,T1_12_L,T1_12_R,T1_11_L,T1_11_R;u32 T1_10_Lb,T1_10_Rb,CE10_Lb,CE10_Rb;u32 EL11_b,ER11_b;u32 w15,w16,w14;u32 t4,b01,d13_id;}f14_surv_t;typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u1_t;typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u8_t;typedef struct{u32 v;u32 _pad[7];}__attribute__((aligned(32)))w256_u32_t;
typedef struct{u64 v;u64 _pad[3];}__attribute__((aligned(32)))w256_u64_t;_Static_assert(sizeof(w256_u1_t)  == 32u, "w256_u1_t must be one 256-bit word");_Static_assert(sizeof(w256_u8_t)  == 32u, "w256_u8_t must be one 256-bit word");_Static_assert(sizeof(w256_u32_t) == 32u, "w256_u32_t must be one 256-bit word");_Static_assert(sizeof(w256_u64_t) == 32u, "w256_u64_t must be one 256-bit word");static f14_surv_t g_surv_f14;
#define P1_CAP_RCH_HI 28ULL
static u64 g_win_rch_hi=0ULL,g_win_rch_lo=0ULL;static u64 g_win_n_eq12=0ULL,g_win_n_r11=0ULL,g_win_n_r10=0ULL,g_win_n_s3=0ULL,g_win_n_r8=0ULL,g_win_n_f7=0ULL;static u32 g_p1_win_done=0u;static u32 g_p1_dw11=0u;
static union {
  struct {
    u32 ht_k[32768] __attribute__((aligned(32)));
    u16 ht_c[32768] __attribute__((aligned(32)));
    u32 ht_ab[32768] __attribute__((aligned(32)));
  } p0;
  struct {
    struct {
      u64 KEY[128] __attribute__((aligned(32)));
      u32 C7B[128] __attribute__((aligned(32)));
      u32 C6B[128] __attribute__((aligned(32)));
      u32 CGIV[128] __attribute__((aligned(32)));
      u32 M54X[128] __attribute__((aligned(32)));
      u32 CH54B[128] __attribute__((aligned(32)));
      u32 CH54X[128] __attribute__((aligned(32)));
      u32 S6_0[128] __attribute__((aligned(32)));
      u32 S6_1[128] __attribute__((aligned(32)));
      u32 S6_2[128] __attribute__((aligned(32)));
      u32 S6_3[128] __attribute__((aligned(32)));
      u32 S6_4[128] __attribute__((aligned(32)));
      u32 S6_5[128] __attribute__((aligned(32)));
      u32 S6_6[128] __attribute__((aligned(32)));
      u32 S6_7[128] __attribute__((aligned(32)));
      u32 WL_6[128] __attribute__((aligned(32)));
      u32 WL_7[128] __attribute__((aligned(32)));
      u32 WL_8[128] __attribute__((aligned(32)));
      u32 WL_9[128] __attribute__((aligned(32)));
      u32 WL_10[128] __attribute__((aligned(32)));
      u32 WL_11[128] __attribute__((aligned(32)));
      u32 WL_12[128] __attribute__((aligned(32)));
      u32 WL_13[128] __attribute__((aligned(32)));
      u32 WL_14[128] __attribute__((aligned(32)));
      u32 WL_15[128] __attribute__((aligned(32)));
      u32 W16[128] __attribute__((aligned(32)));
      u32 WR_8[128] __attribute__((aligned(32)));
      u32 WR_9[128] __attribute__((aligned(32)));
      u32 WR_10[128] __attribute__((aligned(32)));
      u32 L17_0[128] __attribute__((aligned(32)));
      u32 L17_1[128] __attribute__((aligned(32)));
      u32 L17_2[128] __attribute__((aligned(32)));
      u32 L17_3[128] __attribute__((aligned(32)));
      u32 L17_4[128] __attribute__((aligned(32)));
      u32 L17_5[128] __attribute__((aligned(32)));
      u32 L17_6[128] __attribute__((aligned(32)));
      u32 L17_7[128] __attribute__((aligned(32)));
      u8 B01[128] __attribute__((aligned(32)));
      u8 D13_ID[128] __attribute__((aligned(32)));
      u32 BKT_C6B[660] __attribute__((aligned(32)));
      u32 BKT_CGIV[660] __attribute__((aligned(32)));
      u32 BKT_M54X[660] __attribute__((aligned(32)));
      u32 BKT_CH54B[660] __attribute__((aligned(32)));
      u32 BKT_CH54X[660] __attribute__((aligned(32)));
      u8 BKT_ORIG[660] __attribute__((aligned(32)));
      u64 BKT_LV[11] __attribute__((aligned(32)));
      u64 BKT_U0[11] __attribute__((aligned(32)));
      u64 BKT_U1[11] __attribute__((aligned(32)));
      u64 BKT_U2[11] __attribute__((aligned(32)));
      u64 BKT_FAM[11] __attribute__((aligned(32)));
    } c;
    w256_u32_t r13_buf[P1_OUT_CAP_HOST] __attribute__((aligned(32)));
  } p12;
} g_arena __attribute__((aligned(32)));
_Static_assert(sizeof(g_arena.p12) <= sizeof(g_arena.p0), "g_c_*+g_r13_buf fit inside dead g_pp_ht_*");
_Static_assert((sizeof(g_arena.p0.ht_k) % 32u) == 0u && (sizeof(g_arena.p0.ht_c) % 32u) == 0u, "g_pp_ht_* 32B aligned");
#define g_pp_ht_k g_arena.p0.ht_k
#define g_pp_ht_c g_arena.p0.ht_c
#define g_pp_ht_ab g_arena.p0.ht_ab
#define g_c_KEY g_arena.p12.c.KEY
#define g_c_C7B g_arena.p12.c.C7B
#define g_c_C6B g_arena.p12.c.C6B
#define g_c_CGIV g_arena.p12.c.CGIV
#define g_c_M54X g_arena.p12.c.M54X
#define g_c_CH54B g_arena.p12.c.CH54B
#define g_c_CH54X g_arena.p12.c.CH54X
#define g_c_S6_0 g_arena.p12.c.S6_0
#define g_c_S6_1 g_arena.p12.c.S6_1
#define g_c_S6_2 g_arena.p12.c.S6_2
#define g_c_S6_3 g_arena.p12.c.S6_3
#define g_c_S6_4 g_arena.p12.c.S6_4
#define g_c_S6_5 g_arena.p12.c.S6_5
#define g_c_S6_6 g_arena.p12.c.S6_6
#define g_c_S6_7 g_arena.p12.c.S6_7
#define g_c_WL_6 g_arena.p12.c.WL_6
#define g_c_WL_7 g_arena.p12.c.WL_7
#define g_c_WL_8 g_arena.p12.c.WL_8
#define g_c_WL_9 g_arena.p12.c.WL_9
#define g_c_WL_10 g_arena.p12.c.WL_10
#define g_c_WL_11 g_arena.p12.c.WL_11
#define g_c_WL_12 g_arena.p12.c.WL_12
#define g_c_WL_13 g_arena.p12.c.WL_13
#define g_c_WL_14 g_arena.p12.c.WL_14
#define g_c_WL_15 g_arena.p12.c.WL_15
#define g_c_W16 g_arena.p12.c.W16
#define g_c_WR_8 g_arena.p12.c.WR_8
#define g_c_WR_9 g_arena.p12.c.WR_9
#define g_c_WR_10 g_arena.p12.c.WR_10
#define g_c_L17_0 g_arena.p12.c.L17_0
#define g_c_L17_1 g_arena.p12.c.L17_1
#define g_c_L17_2 g_arena.p12.c.L17_2
#define g_c_L17_3 g_arena.p12.c.L17_3
#define g_c_L17_4 g_arena.p12.c.L17_4
#define g_c_L17_5 g_arena.p12.c.L17_5
#define g_c_L17_6 g_arena.p12.c.L17_6
#define g_c_L17_7 g_arena.p12.c.L17_7
#define g_c_B01 g_arena.p12.c.B01
#define g_c_D13_ID g_arena.p12.c.D13_ID
#define g_bkt_C6B g_arena.p12.c.BKT_C6B
#define g_bkt_CGIV g_arena.p12.c.BKT_CGIV
#define g_bkt_M54X g_arena.p12.c.BKT_M54X
#define g_bkt_CH54B g_arena.p12.c.BKT_CH54B
#define g_bkt_CH54X g_arena.p12.c.BKT_CH54X
#define g_bkt_orig g_arena.p12.c.BKT_ORIG
#define g_bkt_live g_arena.p12.c.BKT_LV
#define g_bkt_u0 g_arena.p12.c.BKT_U0
#define g_bkt_u1 g_arena.p12.c.BKT_U1
#define g_bkt_u2 g_arena.p12.c.BKT_U2
#define g_bkt_fam g_arena.p12.c.BKT_FAM
#define g_r13_buf g_arena.p12.r13_buf
static u32 g_ncores=0u;static w256_u32_t g_r12_buf[P1_OUT_CAP_R12] __attribute__((aligned(32)));static w256_u32_t g_s3_union[16] __attribute__((aligned(32)));
#define g_s3_w9 (&g_s3_union[0])
#define g_s3_w8 (&g_s3_union[8])
static w256_u64_t g_ext_reach[64] __attribute__((aligned(32)));static w256_u64_t g_ext_valid[64] __attribute__((aligned(32)));static w256_u8_t g_ext_stk_su[64] __attribute__((aligned(32)));static w256_u8_t g_s3_dw_hi[16] __attribute__((aligned(32)));static w256_u8_t g_s3_k_lo[16] __attribute__((aligned(32)));static w256_u8_t g_s3_chd[16] __attribute__((aligned(32)));static w256_u8_t g_s3_s0L_b[16] __attribute__((aligned(32)));
static w256_u8_t g_s3_s0R_b[16] __attribute__((aligned(32)));static w256_u1_t g_s3_dp[128] __attribute__((aligned(32)));static w256_u1_t g_s3_valid[128] __attribute__((aligned(32)));static w256_u8_t g_s3_stk_st[64] __attribute__((aligned(32)));static w256_u8_t g_s3_stk_u[64] __attribute__((aligned(32)));static w256_u32_t g_s3_stk_acc[64] __attribute__((aligned(32)));static u32 g_macro_n_w7=0u,g_macro_n_w7p=0u,g_macro_n_f67=0u,g_macro_n_w16=0u,g_macro_n_g1=0u;static u32 g_macro_w7_open=0u;
static u64 g_macro_n_s1=0ULL,g_macro_n_s2=0ULL,g_macro_n_s3=0ULL,g_macro_n_s4a=0ULL,g_macro_n_s4b=0ULL,g_macro_n_s4c=0ULL;

static u32 g_p2_b0_c0=0u,g_p2_b0_c1=0u,g_p2_b0_c2=0u;
u8 g_r42_out_m0[128];u8 g_r42_out_m1[128];u32 g_r42_found=0u;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define LOCAL_NOINLINE __attribute__((noinline)) static
ALWAYS_INLINE u32 rr32_1(u32 x){return(x>>1u)|(x<<31u);}ALWAYS_INLINE u32 rl32_1(u32 x){return(x<<1u)|(x>>31u);}ALWAYS_INLINE u32 S0(u32 x){return((x>>2u)|(x<<30u))^((x>>13u)|(x<<19u))^((x>>22u)|(x<<10u));}ALWAYS_INLINE u32 S1(u32 x){return((x>>6u)|(x<<26u))^((x>>11u)|(x<<21u))^((x>>25u)|(x<<7u));}ALWAYS_INLINE u32 s0(u32 x){return((x>>7u)|(x<<25u))^((x>>18u)|(x<<14u))^(x>>3u);}ALWAYS_INLINE u32 s1(u32 x){return((x>>17u)|(x<<15u))^((x>>19u)|(x<<13u))^(x>>10u);}
ALWAYS_INLINE u32 CH(u32 e,u32 f,u32 g){return g^(e&(f^g));}ALWAYS_INLINE u32 MAJ(u32 a,u32 b,u32 c){return(a&(b|c))|(b&c);}ALWAYS_INLINE u32 ds0_add(u32 w,u32 d){return s0(w+d)-s0(w);}ALWAYS_INLINE u32 ds1_add(u32 w,u32 d){return s1(w+d)-s1(w);}ALWAYS_INLINE u32 bit_u64_const(u64 x,u32 idx){u32 x32=((idx>>5u)&1u)?(u32)(x>>32u):(u32)x;x32=((idx>>4u)&1u)?(x32>>16u):x32;x32=((idx>>3u)&1u)?(x32>>8u):x32;x32=((idx>>2u)&1u)?(x32>>4u):x32;x32=((idx>>1u)&1u)?(x32>>2u):x32;
x32=(idx&1u)?(x32>>1u):x32;return x32&1u;}ALWAYS_INLINE void sha256_round(u32*a,u32*b,u32*c,u32*d,u32*e,u32*f,u32*g,u32*h,u32 w,u32 k){u32 t1=*h+S1(*e)+CH(*e,*f,*g)+k+w;u32 t2=S0(*a)+MAJ(*a,*b,*c);*h=*g;*g=*f;*f=*e;*e=*d+t1;*d=*c;*c=*b;*b=*a;*a=t1+t2;}typedef struct{u32 w[8];}state8_t;typedef struct{u32 w[16];}blk16_t;static u64 g_rng_ctr_0,g_rng_ctr_1,g_rng_ctr_2,g_rng_ctr_3;static u64 g_rng_root_0,g_rng_root_1,g_rng_root_2,g_rng_root_3;
static u64 g_ts_0,g_ts_1,g_ts_2,g_ts_3,g_ts_4,g_ts_5,g_ts_6;static u64 g_ts_7,g_ts_8,g_ts_9,g_ts_10,g_ts_11,g_ts_12,g_ts_13;static u64 g_ts_14,g_ts_15,g_ts_16,g_ts_17,g_ts_18,g_ts_19,g_ts_20;
#define TS_RL1(x) (((x) << 1u) | ((x) >> 63u))
#define TS_RHO_PI_CHI(rc) do { \
_b0=_k0;_b10=(((_k1)<<1u)|((_k1)>>63u));_b20=(((_k2)<<62u)|((_k2)>>2u));_b5=(((_k3)<<28u)|((_k3)>>36u));_b15=(((_k4)<<27u)|((_k4)>>37u));\
_b16=(((_k5)<<36u)|((_k5)>>28u));_b1=(((_k6)<<44u)|((_k6)>>20u));_b11=(((_k7)<<6u)|((_k7)>>58u));_b21=(((_k8)<<55u)|((_k8)>>9u));_b6=(((_k9)<<20u)|((_k9)>>44u));\
_b7=(((_k10)<<3u)|((_k10)>>61u));_b17=(((_k11)<<10u)|((_k11)>>54u));_b2=(((_k12)<<43u)|((_k12)>>21u));_b12=(((_k13)<<25u)|((_k13)>>39u));_b22=(((_k14)<<39u)|((_k14)>>25u));\
_b23=(((_k15)<<41u)|((_k15)>>23u));_b8=(((_k16)<<45u)|((_k16)>>19u));_b18=(((_k17)<<15u)|((_k17)>>49u));_b3=(((_k18)<<21u)|((_k18)>>43u));_b13=(((_k19)<<8u)|((_k19)>>56u));\
_b14=(((_k20)<<18u)|((_k20)>>46u));_b24=(((_k21)<<2u)|((_k21)>>62u));_b9=(((_k22)<<61u)|((_k22)>>3u));_b19=(((_k23)<<56u)|((_k23)>>8u));_b4=(((_k24)<<14u)|((_k24)>>50u));\
_k0=_b0^((~_b1)&_b2);_k1=_b1^((~_b2)&_b3);_k2=_b2^((~_b3)&_b4);_k3=_b3^((~_b4)&_b0);_k4=_b4^((~_b0)&_b1);\
_k5=_b5^((~_b6)&_b7);_k6=_b6^((~_b7)&_b8);_k7=_b7^((~_b8)&_b9);_k8=_b8^((~_b9)&_b5);_k9=_b9^((~_b5)&_b6);\
_k10=_b10^((~_b11)&_b12);_k11=_b11^((~_b12)&_b13);_k12=_b12^((~_b13)&_b14);_k13=_b13^((~_b14)&_b10);_k14=_b14^((~_b10)&_b11);\
_k15=_b15^((~_b16)&_b17);_k16=_b16^((~_b17)&_b18);_k17=_b17^((~_b18)&_b19);_k18=_b18^((~_b19)&_b15);_k19=_b19^((~_b15)&_b16);\
_k20=_b20^((~_b21)&_b22);_k21=_b21^((~_b22)&_b23);_k22=_b22^((~_b23)&_b24);_k23=_b23^((~_b24)&_b20);_k24=_b24^((~_b20)&_b21);\
_k0^=(rc);\
}while(0)
#define TS_RND(rc) do { \
_tc0=_k0^_k5^_k10^_k15^_k20;_tc1=_k1^_k6^_k11^_k16^_k21;_tc2=_k2^_k7^_k12^_k17^_k22;_tc3=_k3^_k8^_k13^_k18^_k23;_tc4=_k4^_k9^_k14^_k19^_k24;\
_td0=_tc4^TS_RL1(_tc1);_td1=_tc0^TS_RL1(_tc2);_td2=_tc1^TS_RL1(_tc3);_td3=_tc2^TS_RL1(_tc4);_td4=_tc3^TS_RL1(_tc0);\
_k0^=_td0;_k1^=_td1;_k2^=_td2;_k3^=_td3;_k4^=_td4;_k5^=_td0;_k6^=_td1;_k7^=_td2;_k8^=_td3;_k9^=_td4;\
_k10^=_td0;_k11^=_td1;_k12^=_td2;_k13^=_td3;_k14^=_td4;_k15^=_td0;_k16^=_td1;_k17^=_td2;_k18^=_td3;_k19^=_td4;\
_k20^=_td0;_k21^=_td1;_k22^=_td2;_k23^=_td3;_k24^=_td4;\
TS_RHO_PI_CHI(rc);\
}while(0)
ALWAYS_INLINE void bool_turboshake128_1344(u64 _r0,u64 _r1,u64 _r2,u64 _r3,u64 _c0,u64 _c1,u64 _c2,u64 _c3){u64 _k0=_r0,_k1=_r1,_k2=_r2,_k3=_r3,_k4=_c0,_k5=_c1,_k6=_c2,_k7=_c3;u64 _k8,_k9,_k10,_k11,_k12,_k13,_k14,_k15,_k16,_k17,_k18,_k19,_k20,_k21,_k22,_k23,_k24;u64 _tc0,_tc1,_tc2,_tc3,_tc4,_td0,_td1,_td2,_td3,_td4;u64 _b0,_b1,_b2,_b3,_b4,_b5,_b6,_b7,_b8,_b9,_b10,_b11,_b12;u64 _b13,_b14,_b15,_b16,_b17,_b18,_b19,_b20,_b21,_b22,_b23,_b24;
_tc0=(_k0^_k5)^0x8000000000000000ULL;_tc1=_k1^_k6;_tc2=_k2^_k7;_tc3=_k3^0x1FULL;_tc4=_k4;_td0=_tc4^TS_RL1(_tc1);_td1=_tc0^TS_RL1(_tc2);_td2=_tc1^TS_RL1(_tc3);_td3=_tc2^TS_RL1(_tc4);_td4=_tc3^TS_RL1(_tc0);_k0^=_td0;_k1^=_td1;_k2^=_td2;_k3^=_td3;_k4^=_td4;_k5^=_td0;_k6^=_td1;_k7^=_td2;_k8=_td3^0x1FULL;_k9=_td4;_k10=_td0;_k11=_td1;_k12=_td2;_k13=_td3;_k14=_td4;_k15=_td0;_k16=_td1;_k17=_td2;_k18=_td3;_k19=_td4;
_k20=_td0^0x8000000000000000ULL;_k21=_td1;_k22=_td2;_k23=_td3;_k24=_td4;TS_RHO_PI_CHI(0x000000008000808BULL);TS_RND(0x800000000000008BULL);TS_RND(0x8000000000008089ULL);TS_RND(0x8000000000008003ULL);TS_RND(0x8000000000008002ULL);TS_RND(0x8000000000000080ULL);TS_RND(0x000000000000800AULL);TS_RND(0x800000008000000AULL);TS_RND(0x8000000080008081ULL);TS_RND(0x8000000000008080ULL);TS_RND(0x0000000080000001ULL);TS_RND(0x8000000080008008ULL);
g_ts_0=_k0;g_ts_1=_k1;g_ts_2=_k2;g_ts_3=_k3;g_ts_4=_k4;g_ts_5=_k5;g_ts_6=_k6;g_ts_7=_k7;g_ts_8=_k8;g_ts_9=_k9;g_ts_10=_k10;g_ts_11=_k11;g_ts_12=_k12;g_ts_13=_k13;g_ts_14=_k14;g_ts_15=_k15;g_ts_16=_k16;g_ts_17=_k17;g_ts_18=_k18;g_ts_19=_k19;g_ts_20=_k20;}LOCAL_NOINLINE void turboshake128_init_coins(u32 c0,u32 c1,u32 c2,u32 c3,u32 c4,u32 c5,u32 c6,u32 c7){g_rng_ctr_0=0ULL;g_rng_ctr_1=0ULL;g_rng_ctr_2=0ULL;g_rng_ctr_3=0ULL;g_rng_root_0=(u64)c0|((u64)c1<<32u);
g_rng_root_1=(u64)c2|((u64)c3<<32u);g_rng_root_2=(u64)c4|((u64)c5<<32u);g_rng_root_3=(u64)c6|((u64)c7<<32u);}LOCAL_NOINLINE void turboshake128_block_1344(void){u64 c0=g_rng_ctr_0,c1=g_rng_ctr_1,c2=g_rng_ctr_2,c3=g_rng_ctr_3;u64 n0=c0+1ULL;u64 z0=(u64)(n0==0ULL);u64 n1=c1+z0;u64 z1=z0&(u64)(n1==0ULL);u64 n2=c2+z1;u64 z2=z1&(u64)(n2==0ULL);u64 n3=c3+z2;g_rng_ctr_0=n0;g_rng_ctr_1=n1;g_rng_ctr_2=n2;g_rng_ctr_3=n3;
bool_turboshake128_1344(g_rng_root_0,g_rng_root_1,g_rng_root_2,g_rng_root_3,c0,c1,c2,c3);}
#undef TS_RND
#undef TS_RHO_PI_CHI
#undef TS_RL1
#undef SHA256_CTR_COMP64_BODY
LOCAL_NOINLINE state8_t compress42_reg(state8_t cv,blk16_t blk){u32 w0=blk.w[0],w1=blk.w[1],w2=blk.w[2],w3=blk.w[3];u32 w4=blk.w[4],w5=blk.w[5],w6=blk.w[6],w7=blk.w[7];u32 w8=blk.w[8],w9=blk.w[9],w10=blk.w[10],w11=blk.w[11];u32 w12=blk.w[12],w13=blk.w[13],w14=blk.w[14],w15=blk.w[15];u32 a=cv.w[0],b=cv.w[1],c=cv.w[2],d=cv.w[3];u32 e=cv.w[4],f=cv.w[5],g=cv.w[6],h=cv.w[7];sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w0,SHA256_K_0);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w1,SHA256_K_1);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w2,SHA256_K_2);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w3,SHA256_K_3);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w4,SHA256_K_4);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w5,SHA256_K_5);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w6,SHA256_K_6);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w7,SHA256_K_7);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w8,SHA256_K_8);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w9,SHA256_K_9);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w10,SHA256_K_10);
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w11,SHA256_K_11);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w12,SHA256_K_12);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w13,SHA256_K_13);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w14,SHA256_K_14);sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,w15,SHA256_K_15);
#define R42_CSTEP(kval, wt, wm2, wm7, wm15, wm16) do { \
(wt)=s1(wm2)+(wm7)+s0(wm15)+(wm16);\
sha256_round(&a,&b,&c,&d,&e,&f,&g,&h,(wt),(kval));\
}while(0)
u32 w16,w17,w18,w19,w20,w21,w22,w23,w24,w25,w26,w27,w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39,w40,w41;R42_CSTEP(SHA256_K_16,w16,w14,w9,w1,w0);R42_CSTEP(SHA256_K_17,w17,w15,w10,w2,w1);R42_CSTEP(SHA256_K_18,w18,w16,w11,w3,w2);R42_CSTEP(SHA256_K_19,w19,w17,w12,w4,w3);R42_CSTEP(SHA256_K_20,w20,w18,w13,w5,w4);R42_CSTEP(SHA256_K_21,w21,w19,w14,w6,w5);R42_CSTEP(SHA256_K_22,w22,w20,w15,w7,w6);R42_CSTEP(SHA256_K_23,w23,w21,w16,w8,w7);
R42_CSTEP(SHA256_K_24,w24,w22,w17,w9,w8);R42_CSTEP(SHA256_K_25,w25,w23,w18,w10,w9);R42_CSTEP(SHA256_K_26,w26,w24,w19,w11,w10);R42_CSTEP(SHA256_K_27,w27,w25,w20,w12,w11);R42_CSTEP(SHA256_K_28,w28,w26,w21,w13,w12);R42_CSTEP(SHA256_K_29,w29,w27,w22,w14,w13);R42_CSTEP(SHA256_K_30,w30,w28,w23,w15,w14);R42_CSTEP(SHA256_K_31,w31,w29,w24,w16,w15);R42_CSTEP(SHA256_K_32,w32,w30,w25,w17,w16);R42_CSTEP(SHA256_K_33,w33,w31,w26,w18,w17);
R42_CSTEP(SHA256_K_34,w34,w32,w27,w19,w18);R42_CSTEP(SHA256_K_35,w35,w33,w28,w20,w19);R42_CSTEP(SHA256_K_36,w36,w34,w29,w21,w20);R42_CSTEP(SHA256_K_37,w37,w35,w30,w22,w21);R42_CSTEP(SHA256_K_38,w38,w36,w31,w23,w22);R42_CSTEP(SHA256_K_39,w39,w37,w32,w24,w23);R42_CSTEP(SHA256_K_40,w40,w38,w33,w25,w24);R42_CSTEP(SHA256_K_41,w41,w39,w34,w26,w25);
#undef R42_CSTEP
state8_t out;out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;return out;}ALWAYS_INLINE void store_u32_be(u8*dst,u32 v){dst[0]=(u8)(v>>24u);dst[1]=(u8)(v>>16u);dst[2]=(u8)(v>>8u);dst[3]=(u8)(v);}typedef struct{u32 cEL12,cER12,cAL8,cAR8,EL11_cL,EL11_cR,ne14L,ne14R;u32 bA7L,bA7R,a109xL,a109xR;u32 AL9,AR9,EL13,ER13,rhs15;}r42v5g_outer_t;typedef struct{u32 a1p,a1q,a2p,a2q;
u32 e1p,e1q,e2p,e2q;u32 CA1,CA2,CE1,CE2;u32 rhs;}lsbeq_t;typedef struct{u32 a1_mb,a1_mx,a2_mb,a2_mx;u32 e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;u64 cur;}bw_stream_t;typedef struct{u32 ok,w,cap_hit;}root1_t;typedef struct{u32 ok,card,wit,m_fix,v_fix;}f7_res_t;typedef struct{u32 ok;u32 L17[8];}v5_core_chk_t;typedef struct{u64 hm_lo,hm_hi;u32 any;}chk128_res_t;
#define SUB1_32(CK, U, BI, D, BO) do { u32 _ck=(CK), _u=(U), _b=(BI), _x=_ck^_b; (D)=_x^_u; (BO)=_b^(((_x^1u)&1u)&(_u^_b)); } while (0)
#define FA_32(A, B, C, S, CO) do { u32 _a=(A), _b=(B), _c=(C), _t=_a^_b; (S)=_t^_c; (CO)=(_a&_b)|(_t&_c); } while (0)
ALWAYS_INLINE u32 bool_bit_flip1(u32 b){return b^1u;}ALWAYS_INLINE u32 bool_inc15(u32 x){return(x+1u)&0x7FFFu;}ALWAYS_INLINE u32 bool_inc16(u32 x){return(x+1u)&0xFFFFu;}ALWAYS_INLINE u32 bool_lfsr4(u32 x){return((x<<1u)&0xEu)|(((x>>3u)^(x>>2u))&1u);}ALWAYS_INLINE u32 bool_eq4_1(u32 x){return(x&1u)&~((x>>1u)|(x>>2u)|(x>>3u));}ALWAYS_INLINE u32 bool_inc14(u32 x){return(x+1u)&0x3FFFu;}ALWAYS_INLINE u32 bool_S0_64(u32 x){return S0(x);}
ALWAYS_INLINE u32 bool_S1_64(u32 x){return S1(x);}
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
static u32 g_f14_ca1,g_f14_ca2,g_f14_ce1,g_f14_ce2;static u32 g_f14_mar_b,g_f14_mar_x,g_f14_mal_b,g_f14_mal_x;static u32 g_f14_cer_b,g_f14_cer_e,g_f14_cel_b,g_f14_cel_e,g_f14_rhs14;static u32 g_f14_AL8,g_f14_AR8,g_f14_EL12,g_f14_ER12;static u32 g_f14_T1_11_L,g_f14_T1_11_R,g_f14_EL11_b,g_f14_ER11_b,g_f14_cw15,g_f14_cw16,g_f14_win_w14;
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
ALWAYS_INLINE u32 bool_el15_from_er15(u32 er15){return er15^0x80000200u;}ALWAYS_INLINE u32 bool_s1_el15_from_er15(u32 s1_er15){return s1_er15^0x42110048u;}ALWAYS_INLINE u32 bool_pack_mid(u32 cs,u32 p,u32 q){return(cs&0x7FFFu)|((p&0x3Fu)<<15u)|((q&0xFFu)<<21u);}ALWAYS_INLINE u32 bool_pack_cx(u32 p,u32 q){return((p>>24u)&0x3Fu)|(((q>>24u)&0x3Fu)<<6u);}ALWAYS_INLINE u32 bool_shr12_keep_x(u32 pd){return((pd>>12u)&0xFFFu)|(pd&0x3F000000u);}
ALWAYS_INLINE u32 bool_adv_q(u32 q){return((q>>8u)&0xFFu)|(((q>>17u)&1u)<<16u)|((q&0x3F000000u)^0x2B000000u);}ALWAYS_INLINE u32 bool_inc19(u32 x){return(x+1u)&0x7FFFFu;}ALWAYS_INLINE u32 bool_inc28(u32 x){return(x+1u)&0xFFFFFFFu;}ALWAYS_INLINE u32 bool_inc29(u32 x){return(x+1u)&0x1FFFFFFFu;}ALWAYS_INLINE u64 bool_inc36(u64 x){return(x+1ULL)&0xFFFFFFFFFULL;}
ALWAYS_INLINE u32 bool_f13_step_k(u32 st,u32 u,u32 b){u32 b0=(st>>0u)&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u;u32 c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u;
u32 x0=((g_f14_ca1>>b)&1u)^b0,x1=((g_f14_ca2>>b)&1u)^b1,x2=((g_f14_ce1>>b)&1u)^b2,x3=((g_f14_ce2>>b)&1u)^b3;u32 d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u;u32 nb0=BOR3(b0,x0,u),nb1=BOR3(b1,x1,u),nb2=BOR3(b2,x2,u),nb3=BOR3(b3,x3,u);u32 mR=((g_f14_mar_b>>b)&1u)^(((g_f14_mar_x>>b)&1u)&d0),mL=((g_f14_mal_b>>b)&1u)^(((g_f14_mal_x>>b)&1u)&d1);u32 cR=((g_f14_cer_b>>b)&1u)^(((g_f14_cer_e>>b)&1u)&d2),cL=((g_f14_cel_b>>b)&1u)^(((g_f14_cel_e>>b)&1u)&d3);
u32 rh=((g_f14_rhs14>>b)&1u)^1u,nmL=mL^1u,ncR=cR^1u;u32 fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL);u32 fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);u32 ok=(s0_^s1_)^1u,k2=s0_&s1_;u32 fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2);u32 nc0=s2_^c1,u2=s2_&c1;u32 fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2);return(ok<<7u)|(nb0<<0u)|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u);}ALWAYS_INLINE u32 bool_f13_step_0(u32 st,u32 u){return bool_f13_step_k(st,u,0u);}
ALWAYS_INLINE u32 bool_f13_step_w_0(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>0u)&1u,0u);}ALWAYS_INLINE u32 bool_f13_step_1(u32 st,u32 u){return bool_f13_step_k(st,u,1u);}ALWAYS_INLINE u32 bool_f13_step_w_1(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>1u)&1u,1u);}ALWAYS_INLINE u32 bool_f13_step_2(u32 st,u32 u){return bool_f13_step_k(st,u,2u);}ALWAYS_INLINE u32 bool_f13_step_w_2(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>2u)&1u,2u);}
ALWAYS_INLINE u32 bool_f13_step_3(u32 st,u32 u){return bool_f13_step_k(st,u,3u);}ALWAYS_INLINE u32 bool_f13_step_w_3(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>3u)&1u,3u);}ALWAYS_INLINE u32 bool_f13_step_4(u32 st,u32 u){return bool_f13_step_k(st,u,4u);}ALWAYS_INLINE u32 bool_f13_step_w_4(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>4u)&1u,4u);}ALWAYS_INLINE u32 bool_f13_step_5(u32 st,u32 u){return bool_f13_step_k(st,u,5u);}
ALWAYS_INLINE u32 bool_f13_step_w_5(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>5u)&1u,5u);}ALWAYS_INLINE u32 bool_f13_step_6(u32 st,u32 u){return bool_f13_step_k(st,u,6u);}ALWAYS_INLINE u32 bool_f13_step_w_6(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>6u)&1u,6u);}ALWAYS_INLINE u32 bool_f13_step_7(u32 st,u32 u){return bool_f13_step_k(st,u,7u);}ALWAYS_INLINE u32 bool_f13_step_w_7(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>7u)&1u,7u);}
ALWAYS_INLINE u32 bool_f13_step_8(u32 st,u32 u){return bool_f13_step_k(st,u,8u);}ALWAYS_INLINE u32 bool_f13_step_w_8(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>8u)&1u,8u);}ALWAYS_INLINE u32 bool_f13_step_9(u32 st,u32 u){return bool_f13_step_k(st,u,9u);}ALWAYS_INLINE u32 bool_f13_step_w_9(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>9u)&1u,9u);}ALWAYS_INLINE u32 bool_f13_step_10(u32 st,u32 u){return bool_f13_step_k(st,u,10u);}
ALWAYS_INLINE u32 bool_f13_step_w_10(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>10u)&1u,10u);}ALWAYS_INLINE u32 bool_f13_step_11(u32 st,u32 u){return bool_f13_step_k(st,u,11u);}ALWAYS_INLINE u32 bool_f13_step_w_11(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>11u)&1u,11u);}ALWAYS_INLINE u32 bool_f13_step_12(u32 st,u32 u){return bool_f13_step_k(st,u,12u);}ALWAYS_INLINE u32 bool_f13_step_w_12(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>12u)&1u,12u);}
ALWAYS_INLINE u32 bool_f13_step_13(u32 st,u32 u){return bool_f13_step_k(st,u,13u);}ALWAYS_INLINE u32 bool_f13_step_w_13(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>13u)&1u,13u);}ALWAYS_INLINE u32 bool_f13_step_14(u32 st,u32 u){return bool_f13_step_k(st,u,14u);}ALWAYS_INLINE u32 bool_f13_step_w_14(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>14u)&1u,14u);}ALWAYS_INLINE u32 bool_f13_step_15(u32 st,u32 u){return bool_f13_step_k(st,u,15u);}
ALWAYS_INLINE u32 bool_f13_step_w_15(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>15u)&1u,15u);}ALWAYS_INLINE u32 bool_f13_step_16(u32 st,u32 u){return bool_f13_step_k(st,u,16u);}ALWAYS_INLINE u32 bool_f13_step_w_16(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>16u)&1u,16u);}ALWAYS_INLINE u32 bool_f13_step_17(u32 st,u32 u){return bool_f13_step_k(st,u,17u);}ALWAYS_INLINE u32 bool_f13_step_w_17(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>17u)&1u,17u);}
ALWAYS_INLINE u32 bool_f13_step_18(u32 st,u32 u){return bool_f13_step_k(st,u,18u);}ALWAYS_INLINE u32 bool_f13_step_w_18(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>18u)&1u,18u);}ALWAYS_INLINE u32 bool_f13_step_19(u32 st,u32 u){return bool_f13_step_k(st,u,19u);}ALWAYS_INLINE u32 bool_f13_step_w_19(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>19u)&1u,19u);}ALWAYS_INLINE u32 bool_f13_step_20(u32 st,u32 u){return bool_f13_step_k(st,u,20u);}
ALWAYS_INLINE u32 bool_f13_step_w_20(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>20u)&1u,20u);}ALWAYS_INLINE u32 bool_f13_step_21(u32 st,u32 u){return bool_f13_step_k(st,u,21u);}ALWAYS_INLINE u32 bool_f13_step_w_21(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>21u)&1u,21u);}ALWAYS_INLINE u32 bool_f13_step_22(u32 st,u32 u){return bool_f13_step_k(st,u,22u);}ALWAYS_INLINE u32 bool_f13_step_w_22(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>22u)&1u,22u);}
ALWAYS_INLINE u32 bool_f13_step_23(u32 st,u32 u){return bool_f13_step_k(st,u,23u);}ALWAYS_INLINE u32 bool_f13_step_w_23(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>23u)&1u,23u);}ALWAYS_INLINE u32 bool_f13_step_24(u32 st,u32 u){return bool_f13_step_k(st,u,24u);}ALWAYS_INLINE u32 bool_f13_step_w_24(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>24u)&1u,24u);}ALWAYS_INLINE u32 bool_f13_step_25(u32 st,u32 u){return bool_f13_step_k(st,u,25u);}
ALWAYS_INLINE u32 bool_f13_step_w_25(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>25u)&1u,25u);}ALWAYS_INLINE u32 bool_f13_step_26(u32 st,u32 u){return bool_f13_step_k(st,u,26u);}ALWAYS_INLINE u32 bool_f13_step_w_26(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>26u)&1u,26u);}ALWAYS_INLINE u32 bool_f13_step_27(u32 st,u32 u){return bool_f13_step_k(st,u,27u);}ALWAYS_INLINE u32 bool_f13_step_w_27(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>27u)&1u,27u);}
ALWAYS_INLINE u32 bool_f13_step_28(u32 st,u32 u){return bool_f13_step_k(st,u,28u);}ALWAYS_INLINE u32 bool_f13_step_w_28(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>28u)&1u,28u);}ALWAYS_INLINE u32 bool_f13_step_29(u32 st,u32 u){return bool_f13_step_k(st,u,29u);}ALWAYS_INLINE u32 bool_f13_step_w_29(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>29u)&1u,29u);}ALWAYS_INLINE u32 bool_f13_step_30(u32 st,u32 u){return bool_f13_step_k(st,u,30u);}
ALWAYS_INLINE u32 bool_f13_step_w_30(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>30u)&1u,30u);}ALWAYS_INLINE u32 bool_f13_step_31(u32 st,u32 u){return bool_f13_step_k(st,u,31u);}ALWAYS_INLINE u32 bool_f13_step_w_31(u32 st,u32 cw){return bool_f13_step_k(st,(cw>>31u)&1u,31u);}
#undef BOR3
#undef BOR3_K
#undef ADD3
#undef ADD3_K
ALWAYS_INLINE u64 bw_lsb_step_u32(u32 E_lanes,u32 O_lanes,u32 A,u32 B,u32 C,u32 D,u32 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D;u32 s0_=p1^p2,c_ab=p1&p2;u32 gx=g1^g2;u32 k1=gx^c_ab,k2=(g1&g2)|(c_ab&gx);u32 p_odd=(s0_^br_m)&0xFFFFu;u32 g_sub=((~s0_)&br_m)&0xFFFFu;u32 t1=(k1^g_sub)&0xFFFFu;u32 t2=(k2^((~k1)&g_sub))&0xFFFFu;u32 p_odd32=p_odd|(p_odd<<16u);u32 t1_32=t1|(t1<<16u),t2_32=t2|(t2<<16u);u32 is_O=O_lanes&p_odd32;
u32 act=(E_lanes&~p_odd32)|is_O;u32 u1=t1_32^is_O,u2=t2_32^(t1_32&is_O);u32 an2=act&~u2,ay2=act&u2;u32 m00=an2&~u1,m01=an2&u1,m10=ay2&~u1,m11=ay2&u1;u32 nxt_lo=(m00&0xFFFFu)|(m11>>16u)|((m01<<16u)|(m00&0xFFFF0000u));u32 nxt_hi=(m10&0xFFFFu)|(m01>>16u)|((m11<<16u)|(m10&0xFFFF0000u));u64 nxt=(u64)nxt_lo|((u64)nxt_hi<<32u);
if(u==0u){
nxt=ba1?nxt:((nxt|(nxt>>8u))&0x00FF00FF00FF00FFULL);nxt=ba2?nxt:((nxt|(nxt>>4u))&0x0F0F0F0F0F0F0F0FULL);nxt=be1?nxt:((nxt|(nxt>>2u))&0x3333333333333333ULL);nxt=be2?nxt:((nxt|(nxt>>1u))&0x5555555555555555ULL);}else{nxt=ba1?((nxt|(nxt<<8u))&0xFF00FF00FF00FF00ULL):nxt;nxt=ba2?((nxt|(nxt<<4u))&0xF0F0F0F0F0F0F0F0ULL):nxt;nxt=be1?((nxt|(nxt<<2u))&0xCCCCCCCCCCCCCCCCULL):nxt;nxt=be2?((nxt|(nxt<<1u))&0xAAAAAAAAAAAAAAAAULL):nxt;}return nxt;}
ALWAYS_INLINE u64 bw_lsb_rev_step_u32(u64 v_nxt,u32 A,u32 B,u32 C,u32 D,u32 br_m,u32 ba1,u32 ba2,u32 be1,u32 be2,u32 u){u64 v=v_nxt;
if(u==0u){
{u64 t=v&0x5555555555555555ULL;v=be2?v:(t|(t<<1u));}{u64 t=v&0x3333333333333333ULL;v=be1?v:(t|(t<<2u));}{u64 t=v&0x0F0F0F0F0F0F0F0FULL;v=ba2?v:(t|(t<<4u));}{u64 t=v&0x00FF00FF00FF00FFULL;v=ba1?v:(t|(t<<8u));}}else{{u64 t=v&0xAAAAAAAAAAAAAAAAULL;v=be2?(t|(t>>1u)):v;}{u64 t=v&0xCCCCCCCCCCCCCCCCULL;v=be1?(t|(t>>2u)):v;}{u64 t=v&0xF0F0F0F0F0F0F0F0ULL;v=ba2?(t|(t>>4u)):v;}{u64 t=v&0xFF00FF00FF00FF00ULL;v=ba1?(t|(t>>8u)):v;}}u32 p1=A^B,g1=A&B,p2=C^D,g2=C&D;
u32 s0_=p1^p2,c_ab=p1&p2,gx=g1^g2;u32 k1=gx^c_ab,k2=(g1&g2)|(c_ab&gx);u32 p_odd=(s0_^br_m)&0xFFFFu,g_sub=((~s0_)&br_m)&0xFFFFu;u32 t1=(k1^g_sub)&0xFFFFu,t2=(k2^((~k1)&g_sub))&0xFFFFu;u32 v0=(u32)(v&0xFFFFULL),v1=(u32)((v>>16u)&0xFFFFULL);u32 v2=(u32)((v>>32u)&0xFFFFULL),v3=(u32)((v>>48u)&0xFFFFULL);u32 m00=((~t2)&(~t1))&0xFFFFu,m01=((~t2)&t1)&0xFFFFu;u32 m10=(t2&(~t1))&0xFFFFu,m11=(t2&t1)&0xFFFFu;u32 c0=((~p_odd)&0xFFFFu)&((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11));
u32 mid=(v1&m00)|(v2&m01)|(v3&m10)|(v0&m11);u32 c2=((~p_odd)&0xFFFFu)&mid;u32 c1=p_odd&mid;u32 c3=p_odd&((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11));return(u64)c0|((u64)c1<<16u)|((u64)c2<<32u)|((u64)c3<<48u);}ALWAYS_INLINE bw_stream_t bw_step1_free_u32(bw_stream_t st){u32 E_lanes=(u32)(st.cur&0xFFFFULL)|(u32)((st.cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((st.cur>>16u)&0xFFFFULL)|(u32)((st.cur>>32u)&0xFFFF0000ULL);
u32 ba1=st.ca1&1u,ba2=st.ca2&1u,be1=st.ce1&1u,be2=st.ce2&1u,br=st.rhs&1u;u32 br_m=br?0xFFFFu:0u;u32 a1_mx=(st.a1_mx&1u)?0xFFFFu:0u;u32 A0=(st.a1_mb&1u)?0xFFFFu:(a1_mx&(ba1?0x00FFu:0xFF00u));u32 e2_ce=(st.e2_ce&1u)?0xFFFFu:0u;u32 B0=(st.e2_cb&1u)?0xFFFFu:(e2_ce&(be2?0x5555u:0xAAAAu));u32 a2_mx=(st.a2_mx&1u)?0xFFFFu:0u;u32 C0=(~((st.a2_mb&1u)?0xFFFFu:(a2_mx&(ba2?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(st.e1_ce&1u)?0xFFFFu:0u;
u32 D0=(~((st.e1_cb&1u)?0xFFFFu:(e1_ce&(be1?0x3333u:0xCCCCu))))&0xFFFFu;st.cur=bw_lsb_step_u32(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1,ba2,be1,be2,0u)|bw_lsb_step_u32(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1,ba2,be1,be2,1u);st.a1_mb>>=1u;st.a1_mx>>=1u;st.a2_mb>>=1u;st.a2_mx>>=1u;st.e1_cb>>=1u;st.e1_ce>>=1u;st.e2_cb>>=1u;st.e2_ce>>=1u;st.ca1>>=1u;st.ca2>>=1u;st.ce1>>=1u;st.ce2>>=1u;st.rhs>>=1u;return st;}ALWAYS_INLINE bw_stream_t bw_stream_init(lsbeq_t eq){
bw_stream_t st;st.a1_mb=eq.a1p&eq.a1q;st.a1_mx=eq.a1p^eq.a1q;st.a2_mb=eq.a2p&eq.a2q;st.a2_mx=eq.a2p^eq.a2q;st.e1_cb=eq.e1p&eq.e1q;st.e1_ce=~eq.e1p;st.e2_cb=eq.e2p&eq.e2q;st.e2_ce=~eq.e2p;st.ca1=eq.CA1;st.ca2=eq.CA2;st.ce1=eq.CE1;st.ce2=eq.CE2;st.rhs=eq.rhs;st.cur=1ULL<<32u;return st;}LOCAL_NOINLINE u32 bitwave_lsb_exists_full(lsbeq_t eq){bw_stream_t st=bw_stream_init(eq);
for(u32 b=0u;b<32u;b++)st=bw_step1_free_u32(st);
return(st.cur!=0ULL)?1u:0u;}LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,w256_u32_t*out_w,u32 out_cap,u32 d_max,u32 max_iters){u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32u;g_ext_reach[0].v=cur;
for(u32 b=0u;b<32u;b++){
u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);u32 br_m=br_?0xFFFFu:0u;u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u;u32 A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u;u32 B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u;
u32 C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u;u32 D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;cur=bw_lsb_step_u32(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)|bw_lsb_step_u32(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);g_ext_reach[b+1u].v=cur;
if(!cur)return 0u;
a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);}u64 vnext=g_ext_reach[32].v;g_ext_valid[32].v=vnext;
for(u32 step=0u;step<32u;step++){
u32 b=31u-step;a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;u32 br_m=br_?0xFFFFu:0u;u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u;
u32 A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u;u32 B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u;u32 C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u;u32 D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;u64 rev=bw_lsb_rev_step_u32(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)
|bw_lsb_rev_step_u32(vnext,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);vnext=g_ext_reach[b].v&rev;g_ext_valid[b].v=vnext;}
if((g_ext_valid[0].v&(1ULL<<32u))==0ULL)return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;g_ext_stk_su[0].v=2u;
for(u32 iter=0u;iter<max_iters&&sp<=32u;iter++){
if(sp==32u){
if(vis>=d_max){high_deg=1u;break;}
vis++;u32 w=0u-acc;u32 ok=0u;
if(fmode==13u){
ok=(((ds0_add(w,g_pp_d13[g_p1_d13_id])+R42_DW12)&P1_FIBER_MASK)==0u)?1u:0u;}else if(fmode==12u){ok=(((ds0_add(w,R42_DW12)+g_p1_dw11-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;}
if(ok&&cnt<out_cap)out_w[cnt++].v=w;
sp--;acc<<=1u;a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);continue;}u32 packed=(u32)g_ext_stk_su[sp].v;u32 u=packed>>6u;
if(u>=2u){
sp--;
if(sp<=32u){
acc<<=1u;a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);}continue;}u32 s=packed&63u;g_ext_stk_su[sp].v=(u8)(((u+1u)<<6u)|s);u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
u32 sa1=(ca1_w&1u)+u+c_a1,sa2=(ca2_w&1u)+u+c_a2;u32 se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)+((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))+((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))-((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))-((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))-(rhs_w&1u);
if((sum_u&1u)==0u){
u32 nceq=((sum_u>>1u)-2u)&3u;u32 lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u);u32 sw=(nceq<<4u)|lane;
if(bit_u64_const(g_ext_valid[sp+1u].v,sw)){
sp++;g_ext_stk_su[sp].v=(u8)((lane<<2u)|nceq);acc=(acc>>1u)|(u<<31u);a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);}}}
if(high_deg||sp<=32u)return 0u;
return cnt;}
LOCAL_NOINLINE root1_t find_rch_exact(u32 er_a,u32 er_b,u32 el_a,u32 el_b,u32 cer_md,u32 cel,u32 rhs,u32 dW,u32 ytgt){
root1_t res;res.ok=0u;res.w=0u;res.cap_hit=0u;u32 ec1=el_a&el_b,ee1=~el_a,ec2=er_a&er_b,ee2=~er_a;u8 dp[33],val[33],stk_s[33],stk_w[33];u32 stk_a[33];dp[0]=1u;
for(u32 i=0u;i<32u;i++){
u32 cur=(u32)dp[i],nxt=0u;u32 cr=(cer_md>>i)&1u,cl=(cel>>i)&1u;u32 c2=(ec2>>i)&1u,e2=(ee2>>i)&1u;u32 c1=(ec1>>i)&1u,e1=(ee1>>i)&1u;u32 rh=(rhs>>i)&1u;
for(u32 s=0u;s<8u;s++){
if(((cur>>s)&1u)==0u)continue;
u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 tR=cr-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=cl-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=c2^(e2&uR),chL=c1^(e1&uL),tS=chR-chL-br;
if((tS&1u)==rh){
u32 nbr=(tS>>31u)&1u;nxt|=1u<<((nbR<<2u)|(nbL<<1u)|nbr);}}}dp[i+1u]=(u8)nxt;
if(nxt==0u)return res;
}val[32]=dp[32];
for(u32 bk=0u;bk<32u;bk++){
u32 i=31u-bk,cur=(u32)dp[i],vn=(u32)val[i+1u],v=0u;u32 cr=(cer_md>>i)&1u,cl=(cel>>i)&1u;u32 c2=(ec2>>i)&1u,e2=(ee2>>i)&1u;u32 c1=(ec1>>i)&1u,e1=(ee1>>i)&1u;u32 rh=(rhs>>i)&1u;
for(u32 s=0u;s<8u;s++){
if(((cur>>s)&1u)==0u)continue;
u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 tR=cr-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=cl-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=c2^(e2&uR),chL=c1^(e1&uL),tS=chR-chL-br;
if((tS&1u)==rh){
u32 nbr=(tS>>31u)&1u;u32 ns=(nbR<<2u)|(nbL<<1u)|nbr;
if(((vn>>ns)&1u)!=0u){v|=1u<<s;break;}
}}}val[i]=(u8)v;}
if(val[0]==0u)return res;
u32 sp=0u;stk_s[0]=0u;stk_w[0]=0u;stk_a[0]=0u;
for(;;){
if(g_win_rch_hi>=P1_CAP_RCH_HI){res.cap_hit=1u;return res;}
g_win_rch_lo++;
if(g_win_rch_lo==0ULL)g_win_rch_hi++;
if(sp==32u){
u32 w=stk_a[32];
if(((ds0_add(w,dW)-ytgt)&P1_FIBER_MASK)==0u){res.ok=1u;res.w=w;return res;}
if(sp==0u)return res;
sp--;continue;}u32 wb=(u32)stk_w[sp];
if(wb>=2u){if(sp==0u)return res;sp--;continue;}
stk_w[sp]=(u8)(wb+1u);u32 s=(u32)stk_s[sp];u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;u32 tR=((cer_md>>sp)&1u)-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=((cel>>sp)&1u)-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=((ec2>>sp)&1u)^(((ee2>>sp)&1u)&uR);u32 chL=((ec1>>sp)&1u)^(((ee1>>sp)&1u)&uL);u32 tS=chR-chL-br;
if((tS&1u)==((rhs>>sp)&1u)){
u32 nbr=(tS>>31u)&1u;u32 ns=(nbR<<2u)|(nbL<<1u)|nbr;
if((((u32)val[sp+1u]>>ns)&1u)!=0u){
stk_s[sp+1u]=(u8)ns;stk_w[sp+1u]=0u;stk_a[sp+1u]=stk_a[sp]|(wb<<sp);sp++;}}}}LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,u32 start_lo,w256_u32_t*out_w,u32 out_cap){u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa;u32 dW_lo18=dW&0x3FFFFu;u32 dw_sh=dW>>18u,k_sh=K_tgt;
for(u32 b=0u;b<11u;b++){
g_s3_dw_hi[b].v=(u8)(dw_sh&1u);g_s3_k_lo[b].v=(u8)(k_sh&1u);dw_sh>>=1u;k_sh>>=1u;}u32 n_found=0u,tot_it=0u,tot_leaves=0u;
for(u32 step=0u;step<P1_S3_LO18_LIM&&tot_it<P1_S3_TOT_ITERS&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<out_cap;step++){
u32 lo=(step+start_lo)&0x3FFFFu;u32 r_sum=lo+dW_lo18;u32 r_lo18=r_sum&0x3FFFFu;u32 cw18=r_sum>>18u;u32 chR=cR^(mR&(CER-r_lo18));u32 chL=cL^(mL&(CEL-lo));u32 cr_t=chR,cl_t=chL;u32 wl7=lo>>7u,wl3=lo>>3u,wr7=r_lo18>>7u,wr3=r_lo18>>3u;
for(u32 b=0u;b<11u;b++){
g_s3_chd[b].v=(u8)(((cr_t&1u)<<1u)|(cl_t&1u));g_s3_s0L_b[b].v=(u8)((wl7^wl3)&1u);g_s3_s0R_b[b].v=(u8)((wr7^wr3)&1u);cr_t>>=1u;cl_t>>=1u;wl7>>=1u;wl3>>=1u;wr7>>=1u;wr3>>=1u;}
for(u32 b=0u;b<12u;b++){
for(u32 s=0u;s<8u;s++){
u32 idx=(b<<3u)|s;g_s3_dp[idx].v=0u;g_s3_valid[idx].v=0u;}}u32 init_s=(cw18<<2u)|2u;g_s3_dp[init_s].v=1u;
for(u32 b=0u;b<11u;b++){
u32 chb=(u32)g_s3_chd[b].v;u32 dwh=(u32)g_s3_dw_hi[b].v,s0lb=(u32)g_s3_s0L_b[b].v,s0rb=(u32)g_s3_s0R_b[b].v;u32 dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v;
for(u32 s=0u;s<8u;s++){
if(g_s3_dp[(b<<3u)|s].v){
u32 cw=(s>>2u)&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 sr=wb+dwh+cw;u32 rb=sr&1u,ncw=sr>>1u;u32 sum_u=dch_u+(s&3u)+(s0lb^wb)-(s0rb^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);g_s3_dp[((b+1u)<<3u)|ns].v=1u;}}}}}
for(u32 s=0u;s<8u;s++)g_s3_valid[(11u<<3u)|s].v=g_s3_dp[(11u<<3u)|s].v;
for(u32 bk=0u;bk<11u;bk++){
u32 b=10u-bk;u32 chb=(u32)g_s3_chd[b].v;u32 dwh=(u32)g_s3_dw_hi[b].v,s0lb=(u32)g_s3_s0L_b[b].v,s0rb=(u32)g_s3_s0R_b[b].v;u32 dch_u=6u+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v;
for(u32 s=0u;s<8u;s++){
if(g_s3_dp[(b<<3u)|s].v){
u32 cw=(s>>2u)&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 sr=wb+dwh+cw;u32 rb=sr&1u,ncw=sr>>1u;u32 sum_u=dch_u+(s&3u)+(s0lb^wb)-(s0rb^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);
if(g_s3_valid[((b+1u)<<3u)|ns].v)g_s3_valid[(b<<3u)|s].v=1u;
}}}}}
if(g_s3_valid[init_s].v){
u32 sp=0u;g_s3_stk_st[0].v=(u8)init_s;g_s3_stk_u[0].v=0u;g_s3_stk_acc[0].v=0u;
for(;tot_it<P1_S3_TOT_ITERS&&sp<=11u&&tot_leaves<P1_S3_TOT_LEAVES&&n_found<out_cap;tot_it++){
if(sp==11u){
tot_leaves++;u32 hi11=g_s3_stk_acc[11].v>>21u;u32 base=lo|(hi11<<18u);
for(u32 hi3=0u;hi3<8u;hi3++){
u32 w=base|(hi3<<29u);u32 r=w+dW;u32 lhs=(cR^(mR&(CER-r)))-(cL^(mL&(CEL-w)))+s0(w)-s0(r);
if(lhs==K_tgt&&n_found<out_cap){
out_w[n_found++].v=w;}}sp--;continue;}u32 wb=(u32)g_s3_stk_u[sp].v;
if(wb>=2u){sp--;continue;}
g_s3_stk_u[sp].v=(u8)(wb+1u);u32 b=sp,s=(u32)g_s3_stk_st[sp].v;u32 cw=(s>>2u)&1u;u32 sr=wb+(u32)g_s3_dw_hi[b].v+cw;u32 rb=sr&1u,ncw=sr>>1u;u32 chb=(u32)g_s3_chd[b].v;u32 sum_u=6u+(s&3u)+((chb>>1u)&1u)-(chb&1u)-(u32)g_s3_k_lo[b].v+((u32)g_s3_s0L_b[b].v^wb)-((u32)g_s3_s0R_b[b].v^rb);
if((sum_u&1u)==0u){
u32 ns=(ncw<<2u)|(((sum_u>>1u)-2u)&3u);
if(g_s3_valid[((b+1u)<<3u)|ns].v){
u32 prev_acc=g_s3_stk_acc[sp].v;sp++;g_s3_stk_st[sp].v=(u8)ns;g_s3_stk_u[sp].v=0u;g_s3_stk_acc[sp].v=(prev_acc>>1u)|(wb<<31u);}}}}}return n_found;}LOCAL_NOINLINE f7_res_t count_f7_v16(u32 d7){f7_res_t res={0u,0u,0u,0u,0u};
if(d7!=0u)return res;
res.ok=1u;res.wit=0u;res.card=0u;res.m_fix=0u;res.v_fix=0u;return res;}LOCAL_NOINLINE v5_core_chk_t verify_phase1_core_r42(const u32 S6[8],const u32 WL[16],const u32 WR[16],u32 w16_core,u32 b01,u32 d13_id){u32 d13_v=g_pp_d13[d13_id],w18_v=g_pp_w18[d13_id],im0_v=g_pp_d13_imj0[d13_id],im1_v=g_pp_d13_imj1[d13_id];u32 _fam=(b01>>4u)&1u,_u0=(b01>>3u)&1u,_u1=(b01>>2u)&1u,_u2=(b01>>1u)&1u,_u3=b01&1u;u32 d15_b=(_fam?0x7eac3e80u:0x7eabc180u)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u),d6_b=0u-d15_b;v5_core_chk_t out_chk={0u,{0u,0u,0u,0u,0u,0u,0u,0u}};u32 L[8],R[8];L[0]=S6[0];L[1]=S6[1];L[2]=S6[2];L[3]=S6[3];L[4]=S6[4];L[5]=S6[5];L[6]=S6[6];L[7]=S6[7];R[0]=S6[0];R[1]=S6[1];R[2]=S6[2];R[3]=S6[3];R[4]=S6[4];R[5]=S6[5];R[6]=S6[6];R[7]=S6[7];
#define V42_STEP(kval, wl, wr) do { \
sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7],(wl),(kval));\
sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7],(wr),(kval));\
}while(0)
V42_STEP(SHA256_K_6,WL[6],WR[6]);V42_STEP(SHA256_K_7,WL[7],WR[7]);V42_STEP(SHA256_K_8,WL[8],WR[8]);V42_STEP(SHA256_K_9,WL[9],WR[9]);V42_STEP(SHA256_K_10,WL[10],WR[10]);V42_STEP(SHA256_K_11,WL[11],WR[11]);V42_STEP(SHA256_K_12,WL[12],WR[12]);V42_STEP(SHA256_K_13,WL[13],WR[13]);V42_STEP(SHA256_K_14,WL[14],WR[14]);V42_STEP(SHA256_K_15,WL[15],WR[15]);V42_STEP(SHA256_K_16,w16_core,w16_core+R42_DW16);V42_STEP(SHA256_K_17,R42_W17_L,R42_W17_L+R42_DW17);
out_chk.L17[0]=L[0];out_chk.L17[1]=L[1];out_chk.L17[2]=L[2];out_chk.L17[3]=L[3];out_chk.L17[4]=L[4];out_chk.L17[5]=L[5];out_chk.L17[6]=L[6];out_chk.L17[7]=L[7];u32 cg_bad=((L[0]&CG25_C0M)^CG25_C0V)|((L[4]&CG25_C2M)^CG25_C2V)|(((L[6]-CORE_DE18)&CG25_C4V)^CG25_C4V);V42_STEP(SHA256_K_18,w18_v,w18_v+B31_DK);
#undef V42_STEP
u32 bad=0u;bad|=(L[0]^R[0])|(L[1]^R[1])|(L[4]^R[4]);bad|=((L[1]&CORE_XA)^RING_APM);bad|=((L[2]&CORE_M_A19)^CORE_A1_19)|((R[2]&CORE_M_A19)^CORE_A2_19)|((L[2]^R[2])^CORE_M_A19);bad|=((L[3]^R[3])^B31_DK);bad|=((L[5]&CORE_M_E20)^CORE_E1_20)|((R[5]&CORE_M_E20)^CORE_E2_20)|((L[5]^R[5])^CORE_M_E20);bad|=((L[6]&CORE_M_E19)^CORE_E1_19)|((R[6]&CORE_M_E19)^CORE_E2_19)|((L[6]^R[6])^CORE_M_E19);bad|=((L[7]-R[7])^CORE_DE18);
bad|=((L[0]-w18_v)^RING_CA)|((L[4]-w18_v)^RING_CE);bad|=cg_bad;
if(bad!=0u)return out_chk;
u32 w3=0x33333333u;u32 w2=w18_v-s1(w16_core)-WL[11]-s0(w3);u32 w1=R42_W17_L-s1(WL[15])-WL[10]-s0(w2);u32 w0=w16_core-s1(WL[14])-WL[9]-s0(w1);u32 ML[29],MR[29];ML[0]=w0;MR[0]=w0;ML[1]=w1;MR[1]=w1;ML[2]=w2;MR[2]=w2;ML[3]=w3;MR[3]=w3;ML[4]=0x44444444u;MR[4]=0x44444444u;ML[5]=0x55555555u;MR[5]=0x55555555u;ML[6]=WL[6];MR[6]=WR[6];ML[7]=WL[7];MR[7]=WR[7];ML[8]=WL[8];MR[8]=WR[8];ML[9]=WL[9];MR[9]=WR[9];ML[10]=WL[10];MR[10]=WR[10];ML[11]=WL[11];MR[11]=WR[11];
ML[12]=WL[12];MR[12]=WR[12];ML[13]=WL[13];MR[13]=WR[13];ML[14]=WL[14];MR[14]=WR[14];ML[15]=WL[15];MR[15]=WR[15];ML[16]=s1(ML[14])+ML[9]+s0(ML[1])+ML[0];MR[16]=s1(MR[14])+MR[9]+s0(MR[1])+MR[0];ML[17]=s1(ML[15])+ML[10]+s0(ML[2])+ML[1];MR[17]=s1(MR[15])+MR[10]+s0(MR[2])+MR[1];ML[18]=s1(ML[16])+ML[11]+s0(ML[3])+ML[2];MR[18]=s1(MR[16])+MR[11]+s0(MR[3])+MR[2];ML[19]=s1(ML[17])+ML[12]+s0(ML[4])+ML[3];MR[19]=s1(MR[17])+MR[12]+s0(MR[4])+MR[3];ML[20]=s1(ML[18])+ML[13]+s0(ML[5])+ML[4];
MR[20]=s1(MR[18])+MR[13]+s0(MR[5])+MR[4];ML[21]=s1(ML[19])+ML[14]+s0(ML[6])+ML[5];MR[21]=s1(MR[19])+MR[14]+s0(MR[6])+MR[5];ML[22]=s1(ML[20])+ML[15]+s0(ML[7])+ML[6];MR[22]=s1(MR[20])+MR[15]+s0(MR[7])+MR[6];ML[23]=s1(ML[21])+ML[16]+s0(ML[8])+ML[7];MR[23]=s1(MR[21])+MR[16]+s0(MR[8])+MR[7];ML[24]=s1(ML[22])+ML[17]+s0(ML[9])+ML[8];MR[24]=s1(MR[22])+MR[17]+s0(MR[9])+MR[8];ML[25]=s1(ML[23])+ML[18]+s0(ML[10])+ML[9];MR[25]=s1(MR[23])+MR[18]+s0(MR[10])+MR[9];
ML[26]=s1(ML[24])+ML[19]+s0(ML[11])+ML[10];MR[26]=s1(MR[24])+MR[19]+s0(MR[11])+MR[10];ML[27]=s1(ML[25])+ML[20]+s0(ML[12])+ML[11];MR[27]=s1(MR[25])+MR[20]+s0(MR[12])+MR[11];ML[28]=s1(ML[26])+ML[21]+s0(ML[13])+ML[12];MR[28]=s1(MR[26])+MR[21]+s0(MR[13])+MR[12];u32 sbad=0u;sbad|=((MR[16]-ML[16])^R42_DW16)&P1_FIBER_MASK;sbad|=((MR[17]-ML[17])^R42_DW17)&P1_FIBER_MASK;sbad|=((MR[18]-ML[18])^B31_DK)&P1_FIBER_MASK;sbad|=((MR[19]-ML[19])|(MR[20]-ML[20])|(MR[21]-ML[21]))&P1_FIBER_MASK;
sbad|=((MR[22]-ML[22])|(MR[23]-ML[23])|(MR[24]-ML[24])|(MR[25]-ML[25])|(MR[26]-ML[26]))&P1_FIBER_MASK;sbad|=((MR[27]-ML[27])^B31_DK)&P1_FIBER_MASK;sbad|=(MR[28]-ML[28])&P1_FIBER_MASK;u32 y14=ds0_add(WL[14],R42_DW14)+d13_v;u32 f14_ok=((((y14+im0_v)&P1_FIBER_MASK)==0u)||(((y14+im1_v)&P1_FIBER_MASK)==0u))?1u:0u;
if(!f14_ok)sbad|=1u;
sbad|=(ds0_add(WL[6],d6_b)-R42_NEG_DW14)&P1_FIBER_MASK;sbad|=(WR[7]-WL[7])&P1_FIBER_MASK;sbad|=(ds0_add(WL[15],d15_b)+R42_DW14)&P1_FIBER_MASK;sbad|=(ds0_add(w16_core,R42_DW16)+d15_b)&P1_FIBER_MASK;u32 dW11_v=B31_DK-ds1_add(w16_core,R42_DW16);sbad|=(ds1_add(w16_core,R42_DW16)+dW11_v-B31_DK)&P1_FIBER_MASK;sbad|=(ds0_add(R42_W17_L,R42_DW17)+R42_DW16)&P1_FIBER_MASK;sbad|=(ds0_add(w18_v,B31_DK)+R42_DW17)&P1_FIBER_MASK;
if(sbad!=0u)return out_chk;
out_chk.ok=1u;return out_chk;}LOCAL_NOINLINE u32 phase1_close_f14_survivor(void){f14_surv_t sv=g_surv_f14;u32 d13_id=sv.d13_id,d13_v=g_pp_d13[d13_id];g_p1_d13_id=d13_id;u32 EL11=sv.EL11_b-sv.w15,ER11=sv.ER11_b-sv.w15;u32 AL7=EL11-sv.T1_11_L,AR7=ER11-sv.T1_11_R;u32 T1_10_L=sv.T1_10_Lb-MAJ(sv.AL9,sv.AL8,AL7);u32 T1_10_R=sv.T1_10_Rb-MAJ(sv.AR9,sv.AR8,AR7);u32 CE10_L=sv.CE10_Lb-CH(sv.EL13,sv.EL12,EL11);u32 CE10_R=sv.CE10_Rb-CH(sv.ER13,sv.ER12,ER11);u32 EL10=CE10_L-sv.w14,ER10=CE10_R-(sv.w14+R42_DW14);u32 AL6=EL10-T1_10_L,AR6=ER10-T1_10_R;
u32 T1_9_L=sv.AL9-S0(sv.AL8)-MAJ(sv.AL8,AL7,AL6);u32 T1_9_R=sv.AR9-S0(sv.AR8)-MAJ(sv.AR8,AR7,AR6);u32 CE9_L=sv.T1_13_L-S1(sv.EL12)-CH(sv.EL12,EL11,EL10)-SHA256_K_13;u32 CE9_R=sv.T1_13_R-S1(sv.ER12)-CH(sv.ER12,ER11,ER10)-SHA256_K_13;u32 rhs13=((sv.AR8-sv.AL8)-(S0(AR7)-S0(AL7)))-((sv.T1_12_R-sv.T1_12_L)-(S1(ER11)-S1(EL11))-R42_DW12);lsbeq_t eq13={AR7,AR6,AL7,AL6,ER11,ER10,EL11,EL10,CE9_R-T1_9_R-d13_v,CE9_L-T1_9_L,CE9_R-d13_v,CE9_L,rhs13};
if(!bitwave_lsb_exists_full(eq13))return 0u;
u32 _fam=(sv.b01>>4u)&1u,_u0=(sv.b01>>3u)&1u,_u1=(sv.b01>>2u)&1u,_u2=(sv.b01>>1u)&1u,_u3=sv.b01&1u;u32 d15_b=(_fam?0x7eac3e80u:0x7eabc180u)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u),d6_b=0u-d15_b;u32 w6_b=g_pp_wf_wit[sv.b01];u32 n13=extract_lsbeq_fiber(eq13,13u,g_r13_buf,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);u32 dW10=R42_DW17-ds1_add(sv.w15,d15_b);u32 dW9=R42_DW16-ds1_add(sv.w14,R42_DW14);u32 y11=0u-dW10;u32 y10=B31_DK-dW9;
for(u32 i13=0u;i13<n13&&g_win_n_eq12<P1_CAP_EQ12&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i13++){
u32 w13=g_r13_buf[i13].v;u32 EL9=CE9_L-w13,ER9=CE9_R-(w13+d13_v);u32 AL5=EL9-T1_9_L,AR5=ER9-T1_9_R;
if(AL5!=AR5)continue;
u32 T1_8_L=sv.AL8-S0(AL7)-MAJ(AL7,AL6,AL5);u32 T1_8_R=sv.AR8-S0(AR7)-MAJ(AR7,AR6,AR5);u32 CE8_L=sv.T1_12_L-S1(EL11)-CH(EL11,EL10,EL9)-SHA256_K_12;u32 CE8_R=sv.T1_12_R-S1(ER11)-CH(ER11,ER10,ER9)-SHA256_K_12;u32 dW11=B31_DK-ds1_add(sv.w16,R42_DW16);g_p1_dw11=dW11;u32 rhs12=((AR7-AL7)-(S0(AR6)-S0(AL6)))-((sv.T1_11_R-sv.T1_11_L)-(S1(ER10)-S1(EL10))-dW11);lsbeq_t eq12={AR6,AR5,AL6,AL5,ER10,ER9,EL10,EL9,CE8_R-T1_8_R-R42_DW12,CE8_L-T1_8_L,CE8_R-R42_DW12,CE8_L,rhs12};
if(!bitwave_lsb_exists_full(eq12))continue;
g_win_n_eq12++;u32 n12=extract_lsbeq_fiber(eq12,12u,g_r12_buf,P1_OUT_CAP_R12,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
for(u32 i12=0u;i12<n12&&g_win_n_r11<P1_CAP_R11&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i12++){
u32 w12=g_r12_buf[i12].v;u32 EL8=CE8_L-w12,ER8=CE8_R-(w12+R42_DW12);u32 AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;
if(AL4!=AR4)continue;
u32 T1_7_L=AL7-S0(AL6)-MAJ(AL6,AL5,AL4);u32 T1_7_R=AR7-S0(AR6)-MAJ(AR6,AR5,AL4);u32 CE7_L=sv.T1_11_L-S1(EL10)-CH(EL10,EL9,EL8)-SHA256_K_11;u32 CE7_R=sv.T1_11_R-S1(ER10)-CH(ER10,ER9,ER8)-SHA256_K_11;
if((CE7_R-CE7_L-dW11)!=(T1_7_R-T1_7_L))continue;
g_win_n_r11++;u32 rhs11=(T1_10_R-T1_10_L)-(S1(ER9)-S1(EL9))-d6_b-dW10;root1_t r11=find_rch_exact(ER9,ER8,EL9,EL8,CE7_R-dW11,CE7_L,rhs11,dW11,y11);
if(!r11.ok)continue;
u32 w11=r11.w;u32 EL7=CE7_L-w11,ER7=CE7_R-(w11+dW11);u32 A3=EL7-T1_7_L;u32 T1_6_L=AL6-S0(AL5)-MAJ(AL5,AL4,A3);u32 CE6_L=T1_10_L-S1(EL9)-CH(EL9,EL8,EL7)-SHA256_K_10;u32 CE6_R=T1_10_R-S1(ER9)-CH(ER9,ER8,ER7)-SHA256_K_10;
if((CE6_R-CE6_L-dW10)!=d6_b)continue;
if(g_win_n_r10>=P1_CAP_R10)continue;
g_win_n_r10++;u32 rhs10=(T1_9_R-T1_9_L)-(S1(ER8)-S1(EL8))-dW9;root1_t r10=find_rch_exact(ER8,ER7,EL8,EL7,CE6_R-dW10,CE6_L,rhs10,dW10,y10);
if(!r10.ok)continue;
u32 w10=r10.w;u32 EL6=CE6_L-w10,ER6=CE6_R-(w10+dW10);
if((ER6-EL6)!=d6_b)continue;
u32 rhs8=(T1_7_R-T1_7_L)-(S1(ER6)-S1(EL6));u32 A2=EL6-T1_6_L;u32 CE5_L=T1_9_L-S1(EL8)-CH(EL8,EL7,EL6)-SHA256_K_9;u32 CE5_R=T1_9_R-S1(ER8)-CH(ER8,ER7,ER6)-SHA256_K_9;
if((CE5_R-CE5_L)!=dW9)continue;
g_win_n_s3++;u32 K9=(T1_8_R-T1_8_L)-(S1(ER7)-S1(EL7))+R42_DW17;u32 nw9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,dW9,K9,sv.t4,g_s3_w9,P1_S3_ROOT_CAP);
for(u32 j9=0u;j9<nw9&&g_win_n_r8<P1_CAP_R8&&!g_p1_win_done;j9++){
u32 w9=g_s3_w9[j9].v,w9_R=w9+dW9,dW8=0u-R42_DW17-ds0_add(w9,dW9);u32 E5=CE5_L-w9;u32 CE4_L=T1_8_L-S1(EL7)-CH(EL7,EL6,E5)-SHA256_K_8;u32 CE4_R=T1_8_R-S1(ER7)-CH(ER7,ER6,E5)-SHA256_K_8;
if((CE4_R-CE4_L)!=dW8)continue;
g_win_n_r8++;u32 K8=rhs8+R42_DW16;u32 nw8=scan_ch_s0_all(ER6,E5,EL6,E5,CE4_R,CE4_L,dW8,K8,sv.t4^0x9e3779b9u,g_s3_w8,P1_S3_ROOT_CAP);
for(u32 j8=0u;j8<nw8&&g_win_n_f7<P1_CAP_F7&&!g_p1_win_done;j8++){
g_win_n_f7++;u32 w8=g_s3_w8[j8].v,w8_R=w8+dW8;u32 E4=CE4_L-w8;u32 dW7=0u-R42_DW16-ds0_add(w8,dW8);f7_res_t f7=count_f7_v16(dW7);
if(!f7.ok)continue;
u32 w6=w6_b,w7=f7.wit,w7_R=w7+dW7;u32 E3=T1_7_L-S1(EL6)-CH(EL6,E5,E4)-SHA256_K_7-w7;u32 E2=T1_6_L-S1(E5)-CH(E5,E4,E3)-SHA256_K_6-w6;u32 S6[8]={AL5,AL4,A3,A2,E5,E4,E3,E2};u32 WL[16]={0u,0u,0u,0u,0u,0u,w6,w7,w8,w9,w10,w11,w12,w13,sv.w14,sv.w15};u32 WR[16]={0u,0u,0u,0u,0u,0u,w6+d6_b,w7_R,w8_R,w9_R,w10+dW10,w11+dW11,w12+R42_DW12,w13+d13_v,sv.w14+R42_DW14,sv.w15+d15_b};v5_core_chk_t vc=verify_phase1_core_r42(S6,WL,WR,sv.w16,sv.b01,d13_id);
if(!vc.ok)continue;
if(g_ncores<R42_MAX_CORES){
u32 a9=S6[0],a8=S6[1],a7=S6[2],a6=S6[3],e9=S6[4],e8=S6[5];u32 a5=e9-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);u32 cg_iv=a7-(S0(a6)+MAJ(a6,a5,a4));u32 c7_base=w7+S6[6]-cg_iv;u32 c6_base=w6+S6[7]+CH(S6[4],S6[5],S6[6])-(SHA256_IV_1+a6-S0(a5));u64 key=(((u64)c7_base)<<32u)|(u64)sv.w16;u32 dup=0u;for(u32 di=0u;di<g_ncores;di++){if(g_c_KEY[di]==key)dup=1u;}if(!dup){u32 ci=g_ncores++;u32 _fv_k=(_fam?0u:R42_DW7Z_FV_BASE_0)^(_u0<<24u)^(_u1<<22u)^(_u2<<20u)^(_u3<<18u);g_c_KEY[ci]=key;g_c_C7B[ci]=c7_base;g_c_C6B[ci]=(c6_base+2u)-_fv_k+(a5&a4);g_c_CGIV[ci]=cg_iv;g_c_M54X[ci]=a5^a4;g_c_CH54B[ci]=~(S6[4]&S6[5]);g_c_CH54X[ci]=~S6[4];g_c_S6_0[ci]=S6[0];g_c_S6_1[ci]=S6[1];g_c_S6_2[ci]=S6[2];g_c_S6_3[ci]=S6[3];g_c_S6_4[ci]=S6[4];g_c_S6_5[ci]=S6[5];g_c_S6_6[ci]=S6[6];g_c_S6_7[ci]=S6[7];g_c_WL_6[ci]=WL[6];g_c_WL_7[ci]=WL[7];g_c_WL_8[ci]=WL[8];g_c_WL_9[ci]=WL[9];g_c_WL_10[ci]=WL[10];g_c_WL_11[ci]=WL[11];g_c_WL_12[ci]=WL[12];g_c_WL_13[ci]=WL[13];g_c_WL_14[ci]=WL[14];g_c_WL_15[ci]=WL[15];g_c_W16[ci]=sv.w16;g_c_WR_8[ci]=WR[8];g_c_WR_9[ci]=WR[9];g_c_WR_10[ci]=WR[10];g_c_L17_0[ci]=vc.L17[0];g_c_L17_1[ci]=vc.L17[1];g_c_L17_2[ci]=vc.L17[2];g_c_L17_3[ci]=vc.L17[3];g_c_L17_4[ci]=vc.L17[4];g_c_L17_5[ci]=vc.L17[5];g_c_L17_6[ci]=vc.L17[6];g_c_L17_7[ci]=vc.L17[7];g_c_B01[ci]=(u8)sv.b01;g_c_D13_ID[ci]=(u8)d13_id;g_p1_win_done=1u;return(g_ncores>=R42_MAX_CORES)?1u:0u;}}}}}}return 0u;}static r42v5g_outer_t g_p1_o;static u32 g_out_AL10,g_out_AR10,g_out_T1_14_L,g_out_T1_14_R,g_out_T1_13_L,g_out_T1_13_R;static u32 g_out_T1_10_Lb,g_out_T1_10_Rb,g_out_CE10_Lb,g_out_CE10_Rb;static u64 g_p1_n_f14;
static u64 g_win_q_hi,g_win_p15_hi,g_win_p16_hi,g_win_ex1_hi,g_win_eq17,g_win_f13_p,g_win_f13_ex;static u32 g_leaf_w15,g_leaf_w16;static u32 g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15;ALWAYS_INLINE u32 pp_xs32(u32 s){s^=s<<13u;s^=s>>17u;s^=s<<5u;return s;}ALWAYS_INLINE u32 pp_popcnt32(u32 x){x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x+=(x>>8u);x+=(x>>16u);return x&63u;}
LOCAL_NOINLINE u32 pp_naf_wt32(u32 x){u32 a=x,b=0u-x,ca=0u,cb=0u;
for(u32 i=0u;i<32u;i++){
if(a&1u){ca++;if(a&2u)a++;else a--;}a>>=1u;
if(b&1u){cb++;if(b&2u)b++;else b--;}b>>=1u;
}return(ca<cb)?ca:cb;}LOCAL_NOINLINE u32 pp_signed_from_mask(u32 mask,u32 m){u32 v=0u,bit=1u,sh=m;
for(u32 i=0u;i<32u;i++){
if(mask&bit){if(sh&1u)v+=bit;else v-=bit;sh>>=1u;}
bit<<=1u;}return v;}LOCAL_NOINLINE u32 pp_s0inv_ch(u32 y){u32 cur=y,acc=0u,pm=0x00105415u>>1u;
for(u32 k=0u;k<31u;k++){if(pm&1u)acc^=cur;pm>>=1u;cur=s0(cur);}
return acc^cur;}ALWAYS_INLINE u32 pp_hash(u32 x){x^=x>>16u;x+=x<<7u;x^=x>>11u;x+=x<<3u;x^=x>>15u;return x;}LOCAL_NOINLINE u32 pp_x3_get(u32 key){u32 idx=pp_hash(key)&511u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&511u;if(!g_pp_x3_v[sl])return 0u;if(g_pp_x3_k[sl]==key)return(u32)g_pp_x3_v[sl];}
return 0u;}LOCAL_NOINLINE u32 pp_y3_get(u32 key){u32 idx=pp_hash(key)&255u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&255u;if(!g_pp_y3_v[sl])return 0u;if(g_pp_y3_k[sl]==key)return(u32)g_pp_y3_v[sl];}
return 0u;}
LOCAL_NOINLINE u32 pp_enum_dg(u32 T,u32 b,u32 c,u32 g,u32 ndx){
if(ndx>=2048u)return ndx;
if(b==32u){g_pp_ht_ab[ndx]=g;g_pp_ht_ab[2048u+ndx]=pp_s0inv_ch(g);return ndx+1u;}
u32 ti=(T>>b)&1u,ng=g|((ti^c)<<b);
if(ti==0u&&c==0u)return pp_enum_dg(T,b+1u,0u,ng,ndx);
if(ti==1u&&c==1u)return pp_enum_dg(T,b+1u,1u,ng,ndx);
ndx=pp_enum_dg(T,b+1u,0u,ng,ndx);return pp_enum_dg(T,b+1u,1u,ng,ndx);}
LOCAL_NOINLINE u32 pp_f14_exact_sat(u32 d,u32 T,u32 n0,u32 n1){
for(u32 i=n0;i<n1;i++){
u32 g=g_pp_ht_ab[i],dx=g_pp_ht_ab[2048u+i],c=dx^d;
if(c&1u)continue;
if((((~d&~c&(c>>1u))|(d&c&~(c>>1u)))&0x7fffffffu)!=0u)continue;
u32 cs=g^T;
if((cs&1u)||((((~T&~cs&(cs>>1u))|(T&cs&~(cs>>1u)))&0x7fffffffu)!=0u))continue;
u32 piv[32]={0u};u8 rhs[32]={0u};u32 ok=1u;
for(u32 b=0u;b<31u;b++){u32 db=(d>>b)&1u,cb=(c>>b)&1u,cn=(c>>(b+1u))&1u;if(db!=cb){piv[b]=1u<<b;rhs[b]=(u8)cn;}}
for(u32 b=0u;b<31u&&ok;b++){u32 tb=(T>>b)&1u,cb=(cs>>b)&1u,cn=(cs>>(b+1u))&1u;if(tb!=cb){
u32 row=g_pp_ht_ab[4096u+b];u8 v=(u8)cn;
while(row){u32 pb=31u;while(!((row>>pb)&1u))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;break;}}
if(!row&&v)ok=0u;}}
if(ok)return 1u;}return 0u;}
LOCAL_NOINLINE u32 pp_find_w14_wit(u32 d,u32 T){u32 ndx=pp_enum_dg(T,0u,0u,0u,0u);for(u32 i=0u;i<ndx;i++){u32 g=g_pp_ht_ab[i],dx=g_pp_ht_ab[2048u+i],c=dx^d;if(c&1u)continue;if((((~d&~c&(c>>1u))|(d&c&~(c>>1u)))&0x7fffffffu)!=0u)continue;u32 cs=g^T;if((cs&1u)||((((~T&~cs&(cs>>1u))|(T&cs&~(cs>>1u)))&0x7fffffffu)!=0u))continue;u32 piv[32]={0u};u8 rhs[32]={0u};u32 ok=1u;for(u32 b=0u;b<31u;b++){u32 db=(d>>b)&1u,cb=(c>>b)&1u,cn=(c>>(b+1u))&1u;if(db!=cb){piv[b]=1u<<b;rhs[b]=(u8)cn;}}for(u32 b=0u;b<31u&&ok;b++){u32 tb=(T>>b)&1u,cb=(cs>>b)&1u,cn=(cs>>(b+1u))&1u;if(tb!=cb){u32 row=g_pp_ht_ab[4096u+b];u8 v=(u8)cn;while(row){u32 pb=31u;while(!((row>>pb)&1u))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;break;}}if(!row&&v)ok=0u;}}if(ok){u32 w=0u;for(u32 b=0u;b<32u;b++)if(piv[b]){u32 pr=piv[b]&~(1u<<b);if(((pp_popcnt32(pr&w)&1u)^(u32)rhs[b])!=0u)w|=1u<<b;}if(ds0_add(w,d)==T)return w;}}return 0u;}
LOCAL_NOINLINE void preprocess_derive_attack_params(void){
u32 dk=1u<<31u;u32 x1=s0(dk),y1=s1(dk),x2=s0(x1),x3=s0(x2),y3=s1(x2);u32 s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk),r11_dk=((dk>>11u)|(dk<<21u)),r2_dk=((dk>>2u)|(dk<<30u));
g_pp_dk=dk;g_pp_dw_m1=x1;g_pp_core_m_e19=s0_dk;g_pp_core_e1_19=s0_dk;g_pp_core_e2_19=0u;g_pp_core_m_e20=s1s1_dk;g_pp_core_e1_20=s1s1_dk&s0_dk;g_pp_core_e2_20=s1s1_dk&~s0_dk;g_pp_core_de18=dk-g_pp_core_e1_20;g_pp_core_m_a19=s0_dk|s1_dk;g_pp_ring_apm=dk|g_pp_core_m_a19;g_pp_core_xa=g_pp_ring_apm;
g_pp_core_a2_19=s0_dk|r11_dk;g_pp_core_a1_19=s1_dk&~r11_dk;g_pp_core_ve4=g_pp_core_m_e19&~g_pp_core_e1_20;g_pp_core_me4=(g_pp_core_ve4|g_pp_core_e2_20)|r11_dk;g_pp_core_ve4_2q=g_pp_core_ve4&~r11_dk;g_pp_core_me4_2q=g_pp_core_me4&~r11_dk;g_pp_cg25_mask_u4=(dk>>1u)|g_pp_core_e1_20;
for(u32 m=0u;m<8u;m++)g_pp_img[m]=pp_signed_from_mask(y1,m);
for(u32 i=0u;i<512u;i++){g_pp_x3_k[i]=0u;g_pp_x3_v[i]=0u;}
for(u32 i=0u;i<256u;i++){g_pp_y3_k[i]=0u;g_pp_y3_v[i]=0u;}
for(u32 j=0u;j<256u;j++){u32 d=pp_signed_from_mask(x3,j);g_pp_x3[j]=d;u32 idx=pp_hash(d)&511u;for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&511u;if(!g_pp_x3_v[sl]){g_pp_x3_k[sl]=d;g_pp_x3_v[sl]=(u16)(j+1u);break;}}}
for(u32 k=0u;k<128u;k++){u32 d=pp_signed_from_mask(y3,k)-dk;g_pp_y3[k]=d;u32 idx=pp_hash(d)&255u;for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&255u;if(!g_pp_y3_v[sl]){g_pp_y3_k[sl]=d;g_pp_y3_v[sl]=(u16)(k+1u);break;}}}
u32 best_d2=~0u,best_n2=33u,best_gm2=0u;
for(u32 m=0u;m<8u;m++){
u32 d2=pp_signed_from_mask(x2,m),t_0=0u-d2,sm=0xbb67ae85u,ok=0u;
for(u32 it=0u;it<4096u;it++){sm=pp_xs32(sm);if(ds0_add(sm&~x1,g_pp_dw_m1)==t_0){ok=1u;break;}}
if(!ok)continue;
u32 nw=pp_naf_wt32(d2);if(nw>best_n2)continue;
for(u32 ii=0u;ii<32768u;ii++)g_pp_ht_c[ii]=0u;
u32 sp=0x510e527fu,gm=0u;
for(u32 it=0u;it<4194304u;it++){sp=pp_xs32(sp);u32 t3=0u-ds0_add(sp,d2);if((t3&0x7Fu)==0u){u32 j1=pp_x3_get(t3);if(j1){u32 t7=(0u-ds1_add(sp,d2))-dk;u32 k1=pp_y3_get(t7);if(k1){u32 sl=((j1-1u)<<7u)|(k1-1u);if(g_pp_ht_c[sl]<65535u){g_pp_ht_c[sl]++;if((u32)g_pp_ht_c[sl]>gm)gm=(u32)g_pp_ht_c[sl];}}}}}
if(nw<best_n2||gm>best_gm2){best_n2=nw;best_gm2=gm;best_d2=d2;}}
g_pp_dw_m2=best_d2;
for(u32 i=0u;i<32768u;i++)g_pp_ht_c[i]=0u;
u32 s15=0x510e527fu;
for(u32 it=0u;it<16777216u;it++){s15=pp_xs32(s15);u32 t3=0u-ds0_add(s15,best_d2);if((t3&0x7Fu)==0u){u32 j1=pp_x3_get(t3);if(j1){u32 t7=(0u-ds1_add(s15,best_d2))-dk;u32 k1=pp_y3_get(t7);if(k1){u32 sl=((j1-1u)<<7u)|(k1-1u);if(g_pp_ht_c[sl]<65535u)g_pp_ht_c[sl]++;}}}}
u32 gmax=0u;for(u32 i=0u;i<32768u;i++)if((u32)g_pp_ht_c[i]>gmax)gmax=(u32)g_pp_ht_c[i];
u32 thr=gmax-(gmax>>2u),best_d3=0u,b_j=0u,b_pc=33u,b_mc=0u;
for(u32 j=0u;j<256u;j++){
u32 bj=0u;for(u32 k=0u;k<128u;k++){u32 c=(u32)g_pp_ht_c[(j<<7u)|k];if(c>bj)bj=c;}
if(bj<thr)continue;
u32 cd3=g_pp_x3[j],pc=pp_popcnt32(cd3);if(pc>b_pc)continue;
for(u32 z=0u;z<32768u;z++){g_pp_ht_k[z]=0u;g_pp_ht_ab[z]=0u;}
u32 sq=0x1f83d9abu,mc=0u;
for(u32 it=0u;it<1048576u;it++){sq=pp_xs32(sq);u32 sa=s0(sq+cd3),sb=s0(sq);if(pp_popcnt32(sa^sb)<=10u&&(ds1_add(sq,cd3)&0xFu)==0u){u32 d4q=sb-sa;if(!d4q)continue;u32 ix=pp_hash(d4q)&32767u;for(u32 pr=0u;pr<32u;pr++){u32 sl=(ix+pr)&32767u;if(!g_pp_ht_ab[sl]){g_pp_ht_k[sl]=d4q;g_pp_ht_ab[sl]=1u;if(1u>mc)mc=1u;break;}if(g_pp_ht_k[sl]==d4q){g_pp_ht_ab[sl]++;if(g_pp_ht_ab[sl]>mc)mc=g_pp_ht_ab[sl];break;}}}}
if(mc>=100u&&(pc<b_pc||(pc==b_pc&&mc>b_mc))){b_pc=pc;b_mc=mc;best_d3=cd3;b_j=j;}}
u32 y3_pk0=0u,y3_pk1=0u,y3_pk2=0u,y3_pk3=0u,kb=1u;
for(u32 k=0u;k<32u;k++){
if((u32)g_pp_ht_c[(b_j<<7u)|k]>=thr)y3_pk0|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+32u)]>=thr)y3_pk1|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+64u)]>=thr)y3_pk2|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+96u)]>=thr)y3_pk3|=kb;
kb<<=1u;}
{u32 _z3=~0u;for(u32 jj=0u;jj<256u;jj++){u32 cd3=g_pp_x3[jj];if(((cd3&0x7ffffu)==0x03c180u)&&cd3<_z3)_z3=cd3;}best_d3=_z3;}
g_pp_dw_m3=best_d3;
for(u32 i=0u;i<32768u;i++){g_pp_ht_k[i]=0u;g_pp_ht_c[i]=0u;g_pp_ht_ab[i]=0u;}
{u32 s14=0x1f83d9abu;
for(u32 it=0u;it<16777216u;it++){s14=pp_xs32(s14);u32 sa=s0(s14+best_d3),sb=s0(s14);if(pp_popcnt32(sa^sb)<=10u&&(ds1_add(s14,best_d3)&0xFu)==0u){u32 d4=sb-sa;if(!d4)continue;u32 idx=pp_hash(d4)&32767u;for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&32767u;if(!g_pp_ht_c[sl]){g_pp_ht_k[sl]=d4;g_pp_ht_c[sl]=1u;break;}if(g_pp_ht_k[sl]==d4){if(g_pp_ht_c[sl]<65535u)g_pp_ht_c[sl]++;break;}}}}
for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]=0u;
for(u32 j=0u;j<32u;j++){u32 col=s0(1u<<j);for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]|=((col>>r)&1u)<<j;}
u32 t_vals[16],t_n0[16],t_n1[16],t_d5[16],nt=0u,ndg=0u;
for(u32 a=0u;a<8u;a++)if(g_pp_img[a]&dk){for(u32 b=a;b<8u;b++)if(g_pp_img[b]&dk){
u32 T=0u-(g_pp_img[a]+g_pp_img[b]),dup=0u;
for(u32 z=0u;z<nt;z++)if(t_vals[z]==T){dup=1u;if(a==b){u32 ad=g_pp_img[a]+0x00200000u,od=g_pp_img[t_d5[z]]+0x00200000u;if(ad&dk)ad=0u-ad;if(od&dk)od=0u-od;if(ad<od||(ad==od&&g_pp_img[a]<g_pp_img[t_d5[z]]))t_d5[z]=a;}break;}
if(!dup&&nt<16u){u32 nx=pp_enum_dg(T,0u,0u,0u,ndg);if(nx<2048u){t_vals[nt]=T;t_n0[nt]=ndg;t_n1[nt]=nx;t_d5[nt]=a;ndg=nx;nt++;}}}}
u32 nd4=0u;
for(u32 sl=0u;sl<32768u&&nd4<128u;sl++){
if(g_pp_ht_c[sl]<16u)continue;
u32 d4=g_pp_ht_k[sl],sat=0u,d5i=1u,best_d5d=~0u;
for(u32 z=0u;z<nt;z++)if(pp_f14_exact_sat(d4,t_vals[z],t_n0[z],t_n1[z])){sat=1u;u32 ad=g_pp_img[t_d5[z]]+0x00200000u;if(ad&dk)ad=0u-ad;if(ad<best_d5d||(ad==best_d5d&&g_pp_img[t_d5[z]]<g_pp_img[d5i])){best_d5d=ad;d5i=t_d5[z];}}
if(sat){g_pp_ht_ab[4128u+nd4]=d4;g_pp_ht_ab[4256u+nd4]=(u32)g_pp_ht_c[sl];g_pp_ht_ab[4384u+nd4]=d5i;nd4++;}}
u32 best_d4=0u,best_t=0u,best_dwf=0u-best_d3,best_sc=0u,best_dist=~0u,best_d5=g_pp_img[1],bp0=0u,bp1=0u;
for(u32 q=0u;q<nd4;q++){
  u32 d4c=g_pp_ht_ab[4128u+q],neg4c=0u-d4c,sc=g_pp_ht_ab[4256u+q];
  u32 dist=(d4c>(dk>>2u))?(d4c-(dk>>2u)):((dk>>2u)-d4c);
  if(best_d4!=0u&&dist>=best_dist)continue;
  u32 aa=~0u,oa=0u,nf6=0u,sk=0x9e3779b9u^d4c^best_d3;
  for(u32 it=0u;it<8388608u&&nf6<64u;it++){sk=pp_xs32(sk);if(ds0_add(sk,best_dwf)==neg4c){aa&=sk;oa|=sk;nf6++;}}
  if(nf6>=16u&&pp_popcnt32(~(oa^aa))==9u){best_dist=dist;best_sc=sc;best_d4=d4c;best_d5=g_pp_img[g_pp_ht_ab[4384u+q]];}
}
(void)best_sc;
g_pp_dw_m4=best_d4;g_pp_dw_m5=best_d5;g_pp_t_wt1=best_t;g_pp_dw_front=best_dwf;g_pp_dw_next=bp0;g_pp_dw7_p0=bp0;g_pp_dw7_p1=bp1;g_pp_dw7_p2=0u;g_pp_dw7_p3=0u;
{g_pp_w7_p0=0u;g_pp_w7_p1=0u;g_pp_w7_p2=0u;g_pp_w7_p3=0u;}}
{u32 sr=0x6a09e667u,wr=0u,t1_0=0u-g_pp_dw_m1,t5=0u-g_pp_dw_m5;for(u32 i=0u;i<4096u;i++){sr=pp_xs32(sr);if(wr==0u&&ds0_add(sr,dk)==t1_0&&ds1_add(sr,dk)==t5)wr=sr;}
g_pp_w_ref=wr;g_pp_A_top=0x4796c1bfu;g_pp_E_top=0xeb60a7d6u;g_pp_ring_ca=g_pp_A_top-wr;g_pp_ring_ce=g_pp_E_top-wr;}
{u32 sm=0xbb67ae85u,wm=0u,t0_m1=0u-g_pp_dw_m2,best_w17=0u,best_abs12=~0u;g_pp_dw_m6=0u;
for(u32 i=0u;i<65536u;i++){sm=pp_xs32(sm);u32 w=sm&~x1;if(ds0_add(w,g_pp_dw_m1)==t0_m1){u32 p0=((w>>4u)^(w>>23u))&1u,p1=((w>>2u)^(w>>21u))&1u,p2b=((w>>2u)^(w>>30u))&1u;if(p0==1u&&p1==0u&&p2b==0u){u32 cd=0u-ds1_add(w,g_pp_dw_m1),ab=(cd&0x80000000u)?(0u-cd):cd;if(ab>best_abs12||(ab==best_abs12&&cd>=g_pp_dw_m6))continue;u32 c13=0u,s13=0x1f83d9abu;for(u32 it=0u;it<262144u;it++){s13=pp_xs32(s13);if(ds0_add(s13,g_pp_dw_m5)==(0u-cd))c13++;}if(c13>=140u){best_abs12=ab;best_w17=w;g_pp_dw_m6=cd;}}}}
wm=best_w17;u32 t1_m1=0u-g_pp_dw_m6;u32 forbid=g_pp_core_xa|g_pp_core_m_e20|g_pp_core_me4,s1_me20=S1(g_pp_core_m_e20),ks=0u,bit=1u;
for(u32 b=0u;b<32u;b++){if((bit&forbid)==0u&&(S1(bit)&s1_me20)==0u&&ds0_add(wm^bit,g_pp_dw_m1)==t0_m1&&ds1_add(wm^bit,g_pp_dw_m1)==t1_m1)ks|=bit;bit<<=1u;}
u32 v4=(1u<<4u)|(1u<<23u),v2=(1u<<2u)|(1u<<21u)|(1u<<30u);
if((v4&forbid)==0u&&(S1(v4)&s1_me20)==0u&&ds0_add(wm^v4,g_pp_dw_m1)==t0_m1&&ds1_add(wm^v4,g_pp_dw_m1)==t1_m1)ks|=v4;
if((v2&forbid)==0u&&(S1(v2)&s1_me20)==0u&&ds0_add(wm^v2,g_pp_dw_m1)==t0_m1&&ds1_add(wm^v2,g_pp_dw_m1)==t1_m1)ks|=v2;
if(((wm>>7u)&1u)==0u)wm^=1u<<7u;
if(((wm>>10u)&1u)!=0u)wm^=1u<<10u;
if(((wm>>12u)&1u)!=0u)wm^=1u<<12u;
if(((wm>>16u)&1u)!=0u)wm^=1u<<16u;
if(((wm>>4u)&1u)!=0u)wm^=v4;
if(((wm>>2u)&1u)!=0u)wm^=v2;
g_pp_w_m1=wm;g_pp_k6_sup=ks;g_pp_cg25_mask_u2=ks|(r2_dk>>1u);g_pp_cg25_val_u2=wm&ks;g_pp_cg25_mask_u0=g_pp_cg25_mask_u2|(r11_dk>>1u)|(r2_dk>>2u)|(S1(1u<<6u)&S1(1u<<25u));g_pp_cg25_val_u0=g_pp_cg25_val_u2|(r11_dk>>1u)|(r2_dk>>1u);}
{u32 best_d7=~0u,max_c11=0u,kbit=1u;
for(u32 k=0u;k<128u;k++){u32 is_pk=(k<32u)?(y3_pk0&kbit):(k<64u)?(y3_pk1&kbit):(k<96u)?(y3_pk2&kbit):(y3_pk3&kbit);kbit=(kbit<<1u)|(kbit>>31u);u32 c11=0u;if(is_pk){u32 d7=g_pp_y3[k],t11=0u-d7,s11=0x510e527fu^k^(k<<13u);for(u32 it=0u;it<262144u;it++){s11=pp_xs32(s11);if(ds0_add(s11,g_pp_dw_m6)==t11)c11++;}}g_pp_ht_c[k]=(u16)c11;if(c11>max_c11)max_c11=c11;}
u32 thr11=max_c11>>1u;for(u32 k=0u;k<128u;k++)if((u32)g_pp_ht_c[k]>=thr11&&(g_pp_y3[k]&dk)!=0u&&g_pp_y3[k]<best_d7)best_d7=g_pp_y3[k];
g_pp_dw_m7=best_d7;u32 s2=0x510e527fu,w2=0u,t0_2=0u-g_pp_dw_m3,t1_2=0u-(g_pp_dw_m7+dk);for(u32 i=0u;i<524288u;i++){s2=pp_xs32(s2);if(w2==0u&&((s2>>25u)&1u)&&ds0_add(s2,g_pp_dw_m2)==t0_2&&ds1_add(s2,g_pp_dw_m2)==t1_2)w2=s2;}g_pp_w_m2_wit=w2;}
{u32 neg4=0u-g_pp_dw_m4;for(u32 bi=0u;bi<32u;bi++){u32 _fam=(bi>>4u)&1u,_u0=(bi>>3u)&1u,_u1=(bi>>2u)&1u,_u2=(bi>>1u)&1u,_u3=bi&1u;u32 d15=(_fam?0x7eac3e80u:g_pp_dw_m3)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u),d6=0u-d15,sf=0xa54ff53au^(bi*0x9e3779b9u),wff=0u;for(u32 i=0u;i<4194304u;i++){sf=pp_xs32(sf);if(wff==0u&&ds0_add(sf,d6)==neg4)wff=sf;}g_pp_wf_wit[bi]=wff;}}
g_pp_KW_topL=SHA256_K_18+g_pp_w_ref;g_pp_KW_topR=SHA256_K_18+(g_pp_w_ref+dk);g_pp_KW_m1L=SHA256_K_17+g_pp_w_m1;g_pp_KW_m1R=SHA256_K_17+(g_pp_w_m1+g_pp_dw_m1);g_pp_K_m2R=SHA256_K_16+g_pp_dw_m2;g_pp_KW_m3R=SHA256_K_15+g_pp_dw_m3;g_pp_d13[0]=g_pp_img[3];g_pp_d13[1]=g_pp_img[2];g_pp_d13[2]=g_pp_img[1];g_pp_d13[3]=g_pp_img[0];g_pp_d13_imj0[0]=g_pp_img[3];g_pp_d13_imj1[0]=g_pp_img[1];g_pp_d13_imj0[1]=g_pp_img[2];g_pp_d13_imj1[1]=g_pp_img[0];g_pp_d13_imj0[2]=g_pp_img[3];g_pp_d13_imj1[2]=g_pp_img[1];g_pp_d13_imj0[3]=g_pp_img[2];g_pp_d13_imj1[3]=g_pp_img[0];for(u32 di=0u;di<4u;di++){u32 t0=0u-g_pp_dw_m1,t5=0u-g_pp_d13[di],sr=0x6a09e667u^(di*0x9e3779b9u),wr=0u;for(u32 i=0u;i<65536u;i++){sr=pp_xs32(sr);if(wr==0u&&ds0_add(sr,dk)==t0&&ds1_add(sr,dk)==t5)wr=sr;}g_pp_w18[di]=wr;}for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]=0u;for(u32 j=0u;j<32u;j++){u32 col=s0(1u<<j);for(u32 r=0u;r<32u;r++)g_pp_ht_ab[4096u+r]|=((col>>r)&1u)<<j;}g_pp_w14_t[0]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[0]-g_pp_d13_imj0[0]);g_pp_w14_t[1]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[0]-g_pp_d13_imj1[0]);g_pp_w14_t[2]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[1]-g_pp_d13_imj0[1]);g_pp_w14_t[3]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[2]-g_pp_d13_imj0[2]);g_pp_w14_t[4]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[3]-g_pp_d13_imj0[3]);g_pp_w14_t[5]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[3]-g_pp_d13_imj1[3]);g_pp_DW_FP=g_pp_dw_front+g_pp_dw_m4;g_pp_S0_MA19=S0(g_pp_core_m_a19);g_pp_S0_DK=S0(dk);g_pp_S1_ME20=S1(g_pp_core_m_e20);g_pp_S1_ME19=S1(g_pp_core_m_e19);}
ALWAYS_INLINE void bool_unpack_r42_outer_0(void){g_in_A17=0x00000800u|(((u32)((g_ts_0)&0x1ULL))<<1u)|(((u32)(((g_ts_0>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_0>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_0>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_0>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_0>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_0>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_0>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_0>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_0>>11u))&0x3fULL))|(((u32)(((g_ts_0>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_0>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_0>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_0>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_0>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_0>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_0>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_0>>35u))&0x3ULL))|(((u32)(((g_ts_0>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_0>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_0>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_0>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_0>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_0>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_0>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_0>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_0>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_0>>46u))&0x1ffULL))|(((u32)(((g_ts_0>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_0>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_0>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_0>>60u))&0xfULL))<<19u)|(((u32)((g_ts_1)&0x3fULL))<<23u)|(((u32)(((g_ts_1>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_1>>7u))&0x1ffULL))|(((u32)(((g_ts_1>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_1>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_1>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_1>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_1>>34u))&0xffffULL))|(((u32)(((g_ts_1>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_1>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_1(void){g_in_A17=0x00000800u|(((u32)((g_ts_2)&0x1ULL))<<1u)|(((u32)(((g_ts_2>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_2>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_2>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_2>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_2>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_2>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_2>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_2>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_2>>11u))&0x3fULL))|(((u32)(((g_ts_2>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_2>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_2>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_2>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_2>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_2>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_2>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_2>>35u))&0x3ULL))|(((u32)(((g_ts_2>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_2>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_2>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_2>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_2>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_2>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_2>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_2>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_2>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_2>>46u))&0x1ffULL))|(((u32)(((g_ts_2>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_2>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_2>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_2>>60u))&0xfULL))<<19u)|(((u32)((g_ts_3)&0x3fULL))<<23u)|(((u32)(((g_ts_3>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_3>>7u))&0x1ffULL))|(((u32)(((g_ts_3>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_3>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_3>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_3>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_3>>34u))&0xffffULL))|(((u32)(((g_ts_3>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_3>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_2(void){g_in_A17=0x00000800u|(((u32)((g_ts_4)&0x1ULL))<<1u)|(((u32)(((g_ts_4>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_4>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_4>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_4>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_4>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_4>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_4>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_4>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_4>>11u))&0x3fULL))|(((u32)(((g_ts_4>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_4>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_4>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_4>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_4>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_4>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_4>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_4>>35u))&0x3ULL))|(((u32)(((g_ts_4>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_4>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_4>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_4>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_4>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_4>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_4>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_4>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_4>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_4>>46u))&0x1ffULL))|(((u32)(((g_ts_4>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_4>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_4>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_4>>60u))&0xfULL))<<19u)|(((u32)((g_ts_5)&0x3fULL))<<23u)|(((u32)(((g_ts_5>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_5>>7u))&0x1ffULL))|(((u32)(((g_ts_5>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_5>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_5>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_5>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_5>>34u))&0xffffULL))|(((u32)(((g_ts_5>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_5>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_3(void){g_in_A17=0x00000800u|(((u32)((g_ts_6)&0x1ULL))<<1u)|(((u32)(((g_ts_6>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_6>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_6>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_6>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_6>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_6>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_6>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_6>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_6>>11u))&0x3fULL))|(((u32)(((g_ts_6>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_6>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_6>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_6>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_6>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_6>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_6>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_6>>35u))&0x3ULL))|(((u32)(((g_ts_6>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_6>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_6>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_6>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_6>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_6>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_6>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_6>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_6>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_6>>46u))&0x1ffULL))|(((u32)(((g_ts_6>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_6>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_6>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_6>>60u))&0xfULL))<<19u)|(((u32)((g_ts_7)&0x3fULL))<<23u)|(((u32)(((g_ts_7>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_7>>7u))&0x1ffULL))|(((u32)(((g_ts_7>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_7>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_7>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_7>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_7>>34u))&0xffffULL))|(((u32)(((g_ts_7>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_7>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_4(void){g_in_A17=0x00000800u|(((u32)((g_ts_8)&0x1ULL))<<1u)|(((u32)(((g_ts_8>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_8>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_8>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_8>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_8>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_8>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_8>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_8>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_8>>11u))&0x3fULL))|(((u32)(((g_ts_8>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_8>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_8>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_8>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_8>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_8>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_8>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_8>>35u))&0x3ULL))|(((u32)(((g_ts_8>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_8>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_8>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_8>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_8>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_8>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_8>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_8>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_8>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_8>>46u))&0x1ffULL))|(((u32)(((g_ts_8>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_8>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_8>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_8>>60u))&0xfULL))<<19u)|(((u32)((g_ts_9)&0x3fULL))<<23u)|(((u32)(((g_ts_9>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_9>>7u))&0x1ffULL))|(((u32)(((g_ts_9>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_9>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_9>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_9>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_9>>34u))&0xffffULL))|(((u32)(((g_ts_9>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_9>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_5(void){g_in_A17=0x00000800u|(((u32)((g_ts_10)&0x1ULL))<<1u)|(((u32)(((g_ts_10>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_10>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_10>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_10>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_10>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_10>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_10>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_10>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_10>>11u))&0x3fULL))|(((u32)(((g_ts_10>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_10>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_10>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_10>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_10>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_10>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_10>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_10>>35u))&0x3ULL))|(((u32)(((g_ts_10>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_10>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_10>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_10>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_10>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_10>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_10>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_10>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_10>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_10>>46u))&0x1ffULL))|(((u32)(((g_ts_10>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_10>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_10>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_10>>60u))&0xfULL))<<19u)|(((u32)((g_ts_11)&0x3fULL))<<23u)|(((u32)(((g_ts_11>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_11>>7u))&0x1ffULL))|(((u32)(((g_ts_11>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_11>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_11>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_11>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_11>>34u))&0xffffULL))|(((u32)(((g_ts_11>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_11>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_6(void){g_in_A17=0x00000800u|(((u32)((g_ts_12)&0x1ULL))<<1u)|(((u32)(((g_ts_12>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_12>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_12>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_12>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_12>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_12>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_12>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_12>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_12>>11u))&0x3fULL))|(((u32)(((g_ts_12>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_12>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_12>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_12>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_12>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_12>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_12>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_12>>35u))&0x3ULL))|(((u32)(((g_ts_12>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_12>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_12>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_12>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_12>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_12>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_12>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_12>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_12>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_12>>46u))&0x1ffULL))|(((u32)(((g_ts_12>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_12>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_12>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_12>>60u))&0xfULL))<<19u)|(((u32)((g_ts_13)&0x3fULL))<<23u)|(((u32)(((g_ts_13>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_13>>7u))&0x1ffULL))|(((u32)(((g_ts_13>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_13>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_13>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_13>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_13>>34u))&0xffffULL))|(((u32)(((g_ts_13>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_13>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_7(void){g_in_A17=0x00000800u|(((u32)((g_ts_14)&0x1ULL))<<1u)|(((u32)(((g_ts_14>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_14>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_14>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_14>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_14>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_14>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_14>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_14>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_14>>11u))&0x3fULL))|(((u32)(((g_ts_14>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_14>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_14>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_14>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_14>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_14>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_14>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_14>>35u))&0x3ULL))|(((u32)(((g_ts_14>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_14>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_14>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_14>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_14>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_14>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_14>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_14>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_14>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_14>>46u))&0x1ffULL))|(((u32)(((g_ts_14>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_14>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_14>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_14>>60u))&0xfULL))<<19u)|(((u32)((g_ts_15)&0x3fULL))<<23u)|(((u32)(((g_ts_15>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_15>>7u))&0x1ffULL))|(((u32)(((g_ts_15>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_15>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_15>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_15>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_15>>34u))&0xffffULL))|(((u32)(((g_ts_15>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_15>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_8(void){g_in_A17=0x00000800u|(((u32)((g_ts_16)&0x1ULL))<<1u)|(((u32)(((g_ts_16>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_16>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_16>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_16>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_16>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_16>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_16>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_16>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_16>>11u))&0x3fULL))|(((u32)(((g_ts_16>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_16>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_16>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_16>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_16>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_16>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_16>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_16>>35u))&0x3ULL))|(((u32)(((g_ts_16>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_16>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_16>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_16>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_16>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_16>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_16>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_16>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_16>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_16>>46u))&0x1ffULL))|(((u32)(((g_ts_16>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_16>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_16>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_16>>60u))&0xfULL))<<19u)|(((u32)((g_ts_17)&0x3fULL))<<23u)|(((u32)(((g_ts_17>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_17>>7u))&0x1ffULL))|(((u32)(((g_ts_17>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_17>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_17>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_17>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_17>>34u))&0xffffULL))|(((u32)(((g_ts_17>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_17>>63u))&0x1ULL))<<31u);}
ALWAYS_INLINE void bool_unpack_r42_outer_9(void){g_in_A17=0x00000800u|(((u32)((g_ts_18)&0x1ULL))<<1u)|(((u32)(((g_ts_18>>1u))&0x1ULL))<<3u)|(((u32)(((g_ts_18>>2u))&0x1ULL))<<5u)|(((u32)(((g_ts_18>>3u))&0x1ULL))<<8u)|(((u32)(((g_ts_18>>4u))&0x7ULL))<<13u)|(((u32)(((g_ts_18>>7u))&0x1ULL))<<17u)|(((u32)(((g_ts_18>>8u))&0x1ULL))<<22u)|(((u32)(((g_ts_18>>9u))&0x1ULL))<<24u)|(((u32)(((g_ts_18>>10u))&0x1ULL))<<26u);g_in_db=0x40010000u|((u32)(((g_ts_18>>11u))&0x3fULL))|(((u32)(((g_ts_18>>17u))&0x3ULL))<<7u)|(((u32)(((g_ts_18>>19u))&0x3fULL))<<10u)|(((u32)(((g_ts_18>>25u))&0x1ULL))<<17u)|(((u32)(((g_ts_18>>26u))&0x1ULL))<<19u)|(((u32)(((g_ts_18>>27u))&0xfULL))<<21u)|(((u32)(((g_ts_18>>31u))&0x7ULL))<<26u)|(((u32)(((g_ts_18>>34u))&0x1ULL))<<31u);g_in_gb=0x00140028u|((u32)(((g_ts_18>>35u))&0x3ULL))|(((u32)(((g_ts_18>>37u))&0x1ULL))<<6u)|(((u32)(((g_ts_18>>38u))&0x1ULL))<<11u)|(((u32)(((g_ts_18>>39u))&0x1ULL))<<14u)|(((u32)(((g_ts_18>>40u))&0x1ULL))<<17u)|(((u32)(((g_ts_18>>41u))&0x1ULL))<<22u)|(((u32)(((g_ts_18>>42u))&0x1ULL))<<24u)|(((u32)(((g_ts_18>>43u))&0x1ULL))<<27u)|(((u32)(((g_ts_18>>44u))&0x1ULL))<<29u)|(((u32)(((g_ts_18>>45u))&0x1ULL))<<31u);g_in_hb=0x00001400u|((u32)(((g_ts_18>>46u))&0x1ffULL))|(((u32)(((g_ts_18>>55u))&0x1ULL))<<11u)|(((u32)(((g_ts_18>>56u))&0x7ULL))<<13u)|(((u32)(((g_ts_18>>59u))&0x1ULL))<<17u)|(((u32)(((g_ts_18>>60u))&0xfULL))<<19u)|(((u32)((g_ts_19)&0x3fULL))<<23u)|(((u32)(((g_ts_19>>6u))&0x1ULL))<<31u);g_in_ER15=((u32)(((g_ts_19>>7u))&0x1ffULL))|(((u32)(((g_ts_19>>16u))&0x1ULL))<<11u)|(((u32)(((g_ts_19>>17u))&0x7ULL))<<13u)|(((u32)(((g_ts_19>>20u))&0x1fffULL))<<17u)|(((u32)(((g_ts_19>>33u))&0x1ULL))<<31u);g_in_AL15=((u32)(((g_ts_19>>34u))&0xffffULL))|(((u32)(((g_ts_19>>50u))&0x1fffULL))<<17u)|(((u32)(((g_ts_19>>63u))&0x1ULL))<<31u);}
LOCAL_NOINLINE void f13_leaf_v13(void){
if(g_p1_n_f14<P1_CAP_F14&&!g_p1_win_done){
g_p1_n_f14++;turboshake128_block_1344();g_surv_f14.AL10=g_out_AL10;g_surv_f14.AR10=g_out_AR10;g_surv_f14.AL9=g_p1_o.AL9;g_surv_f14.AR9=g_p1_o.AR9;g_surv_f14.AL8=g_f14_AL8;g_surv_f14.AR8=g_f14_AR8;g_surv_f14.EL13=g_p1_o.EL13;g_surv_f14.ER13=g_p1_o.ER13;g_surv_f14.EL12=g_f14_EL12;g_surv_f14.ER12=g_f14_ER12;g_surv_f14.T1_14_L=g_out_T1_14_L;g_surv_f14.T1_14_R=g_out_T1_14_R;g_surv_f14.T1_13_L=g_out_T1_13_L;g_surv_f14.T1_13_R=g_out_T1_13_R;
g_surv_f14.T1_12_L=g_p1_o.cEL12-g_p1_o.cAL8;g_surv_f14.T1_12_R=g_p1_o.cER12-g_p1_o.cAR8;g_surv_f14.T1_11_L=g_f14_T1_11_L;g_surv_f14.T1_11_R=g_f14_T1_11_R;g_surv_f14.T1_10_Lb=g_out_T1_10_Lb;g_surv_f14.T1_10_Rb=g_out_T1_10_Rb;g_surv_f14.CE10_Lb=g_out_CE10_Lb;g_surv_f14.CE10_Rb=g_out_CE10_Rb;g_surv_f14.EL11_b=g_f14_EL11_b;g_surv_f14.ER11_b=g_f14_ER11_b;g_surv_f14.w15=g_f14_cw15;g_surv_f14.w16=g_f14_cw16;g_surv_f14.w14=g_f14_win_w14;g_surv_f14.t4=(u32)(g_ts_0);g_surv_f14.b01=g_p1_b01;g_surv_f14.d13_id=g_p1_d13_id;
if(phase1_close_f14_survivor())g_p1_win_done=1u;
}}LOCAL_NOINLINE void dfs_f13_b18(u32 st,u32 w14){g_win_f13_p++;u32 cw=(w14>>18u&1u)?(w14^0x00440000u):w14;u32 br=0u;do{u32 r=bool_f13_step_18(st,br);if(r>>7u){g_win_f13_ex++;u32 rx0=bool_f13_step_w_19(r,cw);if(rx0>>7u){g_win_f13_ex++;u32 rx1=bool_f13_step_w_20(rx0,cw);if(rx1>>7u){g_win_f13_ex++;u32 rx2=bool_f13_step_w_21(rx1,cw);if(rx2>>7u){g_win_f13_ex++;u32 rx3=bool_f13_step_w_22(rx2,cw);if(rx3>>7u){g_win_f13_ex++;u32 rx4=bool_f13_step_w_23(rx3,cw);if(rx4>>7u){g_win_f13_ex++;u32 rx5=bool_f13_step_w_24(rx4,cw);if(rx5>>7u){g_win_f13_ex++;u32 rx6=bool_f13_step_w_25(rx5,cw);if(rx6>>7u){g_win_f13_ex++;u32 rx7=bool_f13_step_w_26(rx6,cw);if(rx7>>7u){g_win_f13_ex++;u32 rx8=bool_f13_step_w_27(rx7,cw);if(rx8>>7u){g_win_f13_ex++;u32 rx9=bool_f13_step_w_28(rx8,cw);if(rx9>>7u){g_win_f13_ex++;u32 rx10=bool_f13_step_w_29(rx9,cw);if(rx10>>7u){g_win_f13_ex++;u32 rx11=bool_f13_step_w_30(rx10,cw);if(rx11>>7u){g_win_f13_ex++;u32 rx12=bool_f13_step_w_31(rx11,cw);if(rx12>>7u){g_f14_win_w14=cw;f13_leaf_v13();}}}}}}}}}}}}}}cw^=0x00440000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_f13_b17(u32 st,u32 w14){g_win_f13_p++;u32 cw=(w14>>17u&1u)?(w14^0x00860000u):w14;u32 br=0u;do{u32 r=bool_f13_step_17(st,br);if(r>>7u){dfs_f13_b18(r,cw);}cw^=0x00860000u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_f13_b7(u32 st,u32 w14){g_win_f13_p++;u32 cw=(w14>>7u&1u)?(w14^0x00000080u):w14;u32 br=0u;do{u32 r=bool_f13_step_7(st,br);if(r>>7u){g_win_f13_ex++;u32 rx0=bool_f13_step_w_8(r,cw);if(rx0>>7u){g_win_f13_ex++;u32 rx1=bool_f13_step_w_9(rx0,cw);if(rx1>>7u){g_win_f13_ex++;u32 rx2=bool_f13_step_w_10(rx1,cw);if(rx2>>7u){g_win_f13_ex++;u32 rx3=bool_f13_step_w_11(rx2,cw);if(rx3>>7u){g_win_f13_ex++;u32 rx4=bool_f13_step_w_12(rx3,cw);if(rx4>>7u){g_win_f13_ex++;u32 rx5=bool_f13_step_w_13(rx4,cw);if(rx5>>7u){g_win_f13_ex++;u32 rx6=bool_f13_step_w_14(rx5,cw);if(rx6>>7u){g_win_f13_ex++;u32 rx7=bool_f13_step_w_15(rx6,cw);if(rx7>>7u){g_win_f13_ex++;u32 rx8=bool_f13_step_w_16(rx7,cw);if(rx8>>7u){dfs_f13_b17(rx8,cw);}}}}}}}}}}cw^=0x00000080u;br=bool_bit_flip1(br);}while(br);}
LOCAL_NOINLINE void dfs_f13_b2(u32 st,u32 w14){g_win_f13_p++;u32 cw=(w14>>2u&1u)?(w14^0x40060204u):w14;u32 br=0u;do{u32 r=bool_f13_step_2(st,br);if(r>>7u){g_win_f13_ex++;u32 rx0=bool_f13_step_w_3(r,cw);if(rx0>>7u){g_win_f13_ex++;u32 rx1=bool_f13_step_w_4(rx0,cw);if(rx1>>7u){g_win_f13_ex++;u32 rx2=bool_f13_step_w_5(rx1,cw);if(rx2>>7u){g_win_f13_ex++;u32 rx3=bool_f13_step_w_6(rx2,cw);if(rx3>>7u){dfs_f13_b7(rx3,cw);}}}}}cw^=0x40060204u;br=bool_bit_flip1(br);}while(br);}
ALWAYS_INLINE void dfs_f13_b0(u32 st,u32 w14){g_win_f13_p++;u32 cw=(w14&1u)?(w14^0x00020801u):w14;u32 br=0u;do{u32 r=bool_f13_step_0(st,br);if(r>>7u){g_win_f13_ex++;u32 rx0=bool_f13_step_w_1(r,cw);if(rx0>>7u){dfs_f13_b2(rx0,cw);}}cw^=0x00020801u;br=bool_bit_flip1(br);}while(br);}
ALWAYS_INLINE void eq17_leaf_v13(void){u32 cw15=g_leaf_w15,cw16=g_leaf_w16;g_win_eq17++;u32 EL12=g_p1_o.cEL12-cw16,ER12=g_p1_o.cER12-cw16;u32 AL8=g_p1_o.cAL8-cw16,AR8=g_p1_o.cAR8-cw16;u32 _f_l=(g_p1_b01>>4u)&1u;u32 _db_l=(_f_l?0x7d00u:0u)+(((g_p1_b01>>3u)&1u)<<25u)+(((g_p1_b01>>2u)&1u)<<23u)+(((g_p1_b01>>1u)&1u)<<21u)+(g_p1_b01&1u)*(1u<<19u);u32 EL11_b=g_p1_o.EL11_cL-(g_p1_o.ne14L&EL12),ER11_b=(g_p1_o.EL11_cR-_db_l)-(g_p1_o.ne14R&ER12);u32 T1_11_cL=0u-g_p1_o.bA7L,T1_11_cR=0u-g_p1_o.bA7R;
u32 T1_11_L=T1_11_cL-(g_p1_o.a109xL&AL8),T1_11_R=T1_11_cR-(g_p1_o.a109xR&AR8);u32 EL11=EL11_b-cw15,ER11=ER11_b-cw15;u32 AL7=EL11-T1_11_L,AR7=ER11-T1_11_R;u32 T1_10_L=g_out_T1_10_Lb-MAJ(g_p1_o.AL9,AL8,AL7),T1_10_R=g_out_T1_10_Rb-MAJ(g_p1_o.AR9,AR8,AR7);u32 CE10_L=g_out_CE10_Lb-CH(g_p1_o.EL13,EL12,EL11),CE10_R=g_out_CE10_Rb-CH(g_p1_o.ER13,ER12,ER11);u32 _rhs14_base=((g_p1_o.AR9-g_p1_o.AL9)-(bool_S0_64(AR8)-bool_S0_64(AL8)))-((g_out_T1_13_R-g_out_T1_13_L)-(bool_S1_64(ER12)-bool_S1_64(EL12)));g_f14_ca1=CE10_R-T1_10_R-R42_DW14;g_f14_ca2=CE10_L-T1_10_L;g_f14_ce1=CE10_R-R42_DW14;g_f14_ce2=CE10_L;g_f14_mar_b=AR8&AR7;g_f14_mar_x=AR8^AR7;g_f14_mal_b=AL8&AL7;g_f14_mal_x=AL8^AL7;g_f14_cer_b=ER12&ER11;g_f14_cer_e=~ER12;g_f14_cel_b=EL12&EL11;g_f14_cel_e=~EL12;g_f14_AL8=AL8;g_f14_AR8=AR8;g_f14_EL12=EL12;g_f14_ER12=ER12;g_f14_T1_11_L=T1_11_L;g_f14_T1_11_R=T1_11_R;
g_f14_EL11_b=EL11_b;g_f14_ER11_b=ER11_b;g_f14_cw15=cw15;g_f14_cw16=cw16;for(u32 _wi=0u;_wi<6u;_wi++){u32 _di,_d13v,_w14v;switch(_wi){case 0u:_di=0u;_d13v=g_pp_d13[0];_w14v=g_pp_w14_t[0];break;case 1u:_di=0u;_d13v=g_pp_d13[0];_w14v=g_pp_w14_t[1];break;case 2u:_di=1u;_d13v=g_pp_d13[1];_w14v=g_pp_w14_t[2];break;case 3u:_di=2u;_d13v=g_pp_d13[2];_w14v=g_pp_w14_t[3];break;case 4u:_di=3u;_d13v=g_pp_d13[3];_w14v=g_pp_w14_t[4];break;default:_di=3u;_d13v=g_pp_d13[3];_w14v=g_pp_w14_t[5];break;}g_p1_d13_id=_di;g_f14_rhs14=_rhs14_base-_d13v;dfs_f13_b0(0x30u,_w14v);}}
ALWAYS_INLINE u32 bool_add_b21(u32 x,u32 b){u32 c=b&1u,r=x&0x1FFFFFu;u32 x0=(x>>21u)&1u,x1=(x>>22u)&1u,x2=(x>>23u)&1u,x3=(x>>24u)&1u,x4=(x>>25u)&1u,x5=(x>>26u)&1u,x6=(x>>27u)&1u,x7=(x>>28u)&1u,x8=(x>>29u)&1u,x9=(x>>30u)&1u,x10=(x>>31u)&1u;r|=(x0^c)<<21u;c&=x0;r|=(x1^c)<<22u;c&=x1;r|=(x2^c)<<23u;c&=x2;r|=(x3^c)<<24u;c&=x3;r|=(x4^c)<<25u;c&=x4;r|=(x5^c)<<26u;c&=x5;r|=(x6^c)<<27u;c&=x6;r|=(x7^c)<<28u;c&=x7;r|=(x8^c)<<29u;c&=x8;r|=(x9^c)<<30u;c&=x9;r|=(x10^c)<<31u;return r;}
ALWAYS_INLINE u32 bool_add_b25(u32 x,u32 b){u32 c=b&1u,r=x&0x1FFFFFFu;u32 x0=(x>>25u)&1u,x1=(x>>26u)&1u,x2=(x>>27u)&1u,x3=(x>>28u)&1u,x4=(x>>29u)&1u,x5=(x>>30u)&1u,x6=(x>>31u)&1u;r|=(x0^c)<<25u;c&=x0;r|=(x1^c)<<26u;c&=x1;r|=(x2^c)<<27u;c&=x2;r|=(x3^c)<<28u;c&=x3;r|=(x4^c)<<29u;c&=x4;r|=(x5^c)<<30u;c&=x5;r|=(x6^c)<<31u;return r;}
/* Exact Winner-1 algebraic dfs_L helpers (AST-counted, 0 RAM, 0 local stack arrays, 200k-vec verified). */
ALWAYS_INLINE u32 bool_w1_adv_00_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0&(cEL^1u),nb1=b1&(cER^1u),nb2=b2&(cAL^1u),nb3=b3&(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=b6&(ebL^1u),nb7=b7&(ebR^1u);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 bool_w1_adv_10_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 mxR,u32 mxL,u32 er13,u32 el13,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 el1=el11^1u,er1=er11^1u,tL1=tL^1u,x91=x9^1u,tR1=tR^1u,x111=x11^1u;
u32 mR1=majR^mxR,mL1=majL^mxL,cR1=chR^(er13^1u),cL1=chL^(el13^1u);
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0&(cEL^1u),nb1=b1&(cER^1u),nb2=b2&(cAL^1u),nb3=b3&(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=b6|(ebL^1u),nb7=b7|(ebR^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 bool_w1_adv_01_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 neL,u32 neR,u32 axL,u32 axR,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 aL,u32 aR,u32 eL,u32 eR,u32 a7L,u32 a7R,u32 ar9,u32 al9,u32 er13,u32 el13,u32 mxR,u32 mxL,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 aeL1=aeL^neL,aeR1=aeR^neR,ebL1=ebL^neL,ebR1=ebR^neR,xaL1=xaL^axL,xaR1=xaR^axR;
u32 el1=el11^neL,er1=er11^neR,tL1=tL^neL,tR1=tR^neR,dAL=neL^axL,dAR=neR^axR,x91=x9^dAL,x111=x11^dAR;
u32 aL1=aL^1u,aR1=aR^1u,eL1=eL^1u,eR1=eR^1u,a7L1=a7L^dAL,a7R1=a7R^dAR;
u32 mR1=(ar9&aR1)^((mxR^1u)&a7R1),mL1=(al9&aL1)^((mxL^1u)&a7L1);
u32 cR1=(er13&eR1)^((er13^1u)&er1),cL1=(el13&eL1)^((el13^1u)&el1);
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0|(cEL^1u),nb1=b1|(cER^1u),nb2=b2|(cAL^1u),nb3=b3|(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL1^b4)),nb5=b5^((x5^1u)&(aeR1^b5));
u32 nb6=b6&(ebL1^1u),nb7=b7&(ebR1^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL1)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR1)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 bool_w1_adv_11_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 neL,u32 neR,u32 axL,u32 axR,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 aL,u32 aR,u32 eL,u32 eR,u32 a7L,u32 a7R,u32 ar9,u32 al9,u32 er13,u32 el13,u32 mxR,u32 mxL,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 aeL1=aeL^neL,aeR1=aeR^neR,ebL1=ebL^neL,ebR1=ebR^neR,xaL1=xaL^axL,xaR1=xaR^axR;
u32 el1=el11^neL^1u,er1=er11^neR^1u,tL1=tL^neL^1u,tR1=tR^neR^1u,dAL=neL^axL^1u,dAR=neR^axR^1u,x91=x9^dAL,x111=x11^dAR;
u32 aL1=aL^1u,aR1=aR^1u,eL1=eL^1u,eR1=eR^1u,a7L1=a7L^dAL,a7R1=a7R^dAR;
u32 mR1=(ar9&aR1)^((mxR^1u)&a7R1),mL1=(al9&aL1)^((mxL^1u)&a7L1);
u32 cR1=(er13&eR1)^((er13^1u)&er1),cL1=(el13&eL1)^((el13^1u)&el1);
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0|(cEL^1u),nb1=b1|(cER^1u),nb2=b2|(cAL^1u),nb3=b3|(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL1^b4)),nb5=b5^((x5^1u)&(aeR1^b5));
u32 nb6=b6|(ebL1^1u),nb7=b7|(ebR1^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL1)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR1)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 bool_w1_gm12(u32 cw15,u32 b01){
u32 b0=b01&1u,b1=(b01>>1u)&1u,g0=(cw15>>13u)&1u,g1=(cw15>>16u)&1u,g2=(cw15>>17u)&1u,g3=((cw15>>27u)^(cw15>>10u))&1u;
u32 sel=b0^g3,v5c=g1^(g2&(g1^(g0^1u))),f=b0&(b1^1u),valt=((g0^g2)^1u)|(g2&((g1&(f^1u))^1u));
return v5c^(sel&(v5c^valt));}
ALWAYS_INLINE u32 bool_w1_adv_ex1(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k6,u32 k7,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh,u32 u15,u32 u16){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u,s1_=s0_^ncr;
u32 m=(s0_&ncr)|((rh^1u)&s1_),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0^((cEL^b0^1u)&(u16^b0)),nb1=b1^((cER^b1^1u)&(u16^b1)),nb2=b2^((cAL^b2^1u)&(u16^b2)),nb3=b3^((cAR^b3^1u)&(u16^b3));
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=(u15&b6)|((ebL^1u)&k6),nb7=(u15&b7)|((ebR^1u)&k7);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}

#define _W1_EX_BASE(b,elr_w,rh_w,u15_e,u16_e) \
  u32 _cEL=(g_p1_o.cEL12>>(b))&1u,_cER=(g_p1_o.cER12>>(b))&1u,_cAL=(g_p1_o.cAL8>>(b))&1u,_cAR=(g_p1_o.cAR8>>(b))&1u; \
  u32 _e11L=(g_p1_o.EL11_cL>>(b))&1u,_e11R=((elr_w)>>(b))&1u,_neL=(g_p1_o.ne14L>>(b))&1u,_neR=(g_p1_o.ne14R>>(b))&1u; \
  u32 _axL=(g_p1_o.a109xL>>(b))&1u,_axR=(g_p1_o.a109xR>>(b))&1u,_bA7L=(g_p1_o.bA7L>>(b))&1u,_bA7R=(g_p1_o.bA7R>>(b))&1u; \
  u32 _ar9=(g_p1_o.AR9>>(b))&1u,_al9=(g_p1_o.AL9>>(b))&1u,_er13=(g_p1_o.ER13>>(b))&1u,_el13=(g_p1_o.EL13>>(b))&1u,_rh=((rh_w)>>(b))&1u; \
  u32 _x0=_cEL^(cs&1u),_x1=_cER^((cs>>1u)&1u),_x2=_cAL^((cs>>2u)&1u),_x3=_cAR^((cs>>3u)&1u),_x4=_e11L^((cs>>4u)&1u),_x5=_e11R^((cs>>5u)&1u); \
  u32 _eL=_x0^(u16_e),_eR=_x1^(u16_e),_aL=_x2^(u16_e),_aR=_x3^(u16_e); \
  u32 _aeL=_neL&_eL,_aeR=_neR&_eR,_ebL=_x4^_aeL,_ebR=_x5^_aeR,_xaL=_axL&_aL,_xaR=_axR&_aR; \
  u32 _k6=((cs>>6u)&1u)^(u15_e),_k7=((cs>>7u)&1u)^(u15_e),_el11=_ebL^_k6,_er11=_ebR^_k7; \
  u32 _k8L=_bA7L^((cs>>8u)&1u),_tL=_el11^_k8L,_x9=_tL^_xaL,_a7L=_x9^((cs>>9u)&1u); \
  u32 _k8R=_bA7R^((cs>>10u)&1u),_tR=_er11^_k8R,_x11=_tR^_xaR,_a7R=_x11^((cs>>11u)&1u); \
  u32 _mxR=_ar9^_aR,_majR=(_ar9&_aR)^(_mxR&_a7R),_mxL=_al9^_aL,_majL=(_al9&_aL)^(_mxL&_a7L); \
  u32 _chR=(_er13&_eR)^((_er13^1u)&_er11),_chL=(_el13&_eL)^((_el13^1u)&_el11); \
  u32 _bok00=(((cs>>12u)&1u)^1u^_rh)^(_majR^_chL^(_majL^1u)^(_chR^1u))
#define _W1_ADV00() bool_w1_adv_00_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh)
#define _W1_ADV10() bool_w1_adv_10_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_mxR,_mxL,_er13,_el13,_rh)
#define _W1_ADV01() bool_w1_adv_01_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_neL,_neR,_axL,_axR,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_aL,_aR,_eL,_eR,_a7L,_a7R,_ar9,_al9,_er13,_el13,_mxR,_mxL,_rh)
#define _W1_ADV11() bool_w1_adv_11_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_neL,_neR,_axL,_axR,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_aL,_aR,_eL,_eR,_a7L,_a7R,_ar9,_al9,_er13,_el13,_mxR,_mxL,_rh)
#define _W1_ADVEX(u15_e,u16_e) bool_w1_adv_ex1(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k6,_k7,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,(u15_e),(u16_e))
#define _W1_CNT(pfx) do{g_p1_##pfx##_lo=bool_lfsr4(g_p1_##pfx##_lo);if(bool_eq4_1(g_p1_##pfx##_lo))g_p1_##pfx##_hi=bool_inc36(g_p1_##pfx##_hi);}while(0)
#define _W1_CNTQ() do{g_p1_q_lo=bool_lfsr4(g_p1_q_lo);if(bool_eq4_1(g_p1_q_lo))g_p1_q_hi=bool_inc28(g_p1_q_hi);}while(0)
/* Freestanding C99 flattened Winner-1 algebraic dfs_L for R=42 dW[7]==0 (32br: fam=0 0x03c180 + fam=1 0x043e80).
 *   - b8f==1 & b15f==1 (8,192 words/branch, 0 g gm12, exact fam=0 <-> fam=1 symmetry!)
 *   - Flat 4 + f26=0 + f19=0 on w16: w16[25]=0, w16[27]=1, w16[28]=w16[13]^fam,
 *     w16[26]=w16[16]^w16[23]^w16[24], w16[19]=w16[10] (f19=0 is 100.00% lossless!).
 *   - Optional R42_DFSL_ENABLE_C5 (default 1):
 *       F21:   w15[21] == w15[12] ^ u0 ^ u1 ^ fam ^ 1  (99.81% JNT; turns b=24 q -> p16!)
 *       B13:   w15[13] == fam ^ 1                       (78.19% JNT; turns b=13 q -> p16!)
 *       N1617: !(((w15>>16)^fam)&1 && ((w15>>17)^fam)&1) (drops 0.66% JNT cell (1,1,1)!)
 *     Combined C5 keeps 77.39% of b8f1+b15+m3f19 F12*F11*E[F10] (2.763x s7f_v3!), eq17=6.61, nodes=4,473.
 *   - ZERO recursive LOCAL_NOINLINE calls (single function, nested scalar loops -> tiny .text!).
 *   - ZERO stack arrays (0 RAM accesses inside dfs_L!).
 *   - ZERO per-node LFSR writes (optional single b=16 lfsr4 hook via R42_DFSL_CNT_B16 for Chebyshev bound!).
 *   - Eliminates ALL redundant 2nd _W1_EX_BASE recomputations using opt_adv_00/10/01/11_r
 *     + specialized opt_adv_ex1_r(u15_fix, u16_fix) and _W1_EX_BASE(u15_fix, u16_fix)!
 *
 * Host contract (must be defined before #include):
 *   typedef uint32_t u32; typedef uint64_t u64;
 *   #define ALWAYS_INLINE ...
 *   #define LOCAL_NOINLINE ...
 *   struct g_p1_o { u32 cEL12,cER12,cAL8,cAR8,EL11_cL,EL11_cR,ne14L,ne14R,bA7L,bA7R,a109xL,a109xR,AL9,AR9,EL13,ER13,rhs15; };
 *   g_p1_el3[2][2], g_p1_rh3[2][2], g_p1_el32[2][4], g_p1_rh32[2][4],
 *   g_p1_el321[2][8], g_p1_rh321[2][8], g_p1_el[2][16], g_p1_rh[2][16];
 *   g_p1_b01, g_leaf_w15, g_leaf_w16; eq17_leaf_v13();
 *   Optional: R42_DFSL_CNT_B16 -> calls R42_DFSL_B16_HOOK() once per b=16 visit (e.g. single lfsr4!).
 *   Optional: R42_DFSL_STATS -> increments g_df_q/p15/p16/ex1/eq17/b16/adv_* for exact gate audit.
 */
#ifndef R42_DW7Z_DFSL_FLAT_C_INC
#define R42_DW7Z_DFSL_FLAT_C_INC

#ifndef R42_DFSL_ENABLE_C5
#define R42_DFSL_ENABLE_C5 1
#endif

#ifndef R42_DFSL_CNT_B16
#define R42_DFSL_CNT_B16 0
#endif

static u32 g_p1_lq,g_p1_lp15,g_p1_lp16,g_p1_lex1;
#define P1_DFSL_LOC_CAP 16383u
#define _DF_TICK(l,h) do { (l)=bool_lfsr4(l); if((l)==1u){ if((h)<P1_DFSL_LOC_CAP){(h)++;}else{_stop=1u;} } } while (0)
#define _DF_SQ(x) _DF_SQ_##x
#define _DF_SQ_g_df_q   _DF_TICK(_lq,_qh)
#define _DF_SQ_g_df_p15 _DF_TICK(_lp15,_p15h)
#define _DF_SQ_g_df_p16 _DF_TICK(_lp16,_p16h)
#define _DF_SQ_g_df_ex1 _DF_TICK(_lex1,_ex1h)
#define _DF_SQ_g_df_bvis(b) do{}while(0)
#define _DF_SQ_g_df_b16 do{}while(0)
#define _DF_SQ_g_df_eq17 do{}while(0)
#define _DF_SQ_g_df_a00 do{}while(0)
#define _DF_SQ_g_df_a10 do{}while(0)
#define _DF_SQ_g_df_a01 do{}while(0)
#define _DF_SQ_g_df_a11 do{}while(0)
#define _DF_SQ_g_df_aex_u16 do{}while(0)
#define _DF_SQ_g_df_aex_gen do{}while(0)
/* Note: _DF_SQ(g_df_bvis[b]) uses bracketed token -> strip cleanly in emit. */

/* Include verified opt_adv_00/10/01/11_r helpers (s1_ = c0p ^ rh, parent _dm/_dc reuse). */
/* Verified 0-FN optimized Winner-1 dfs_L advance helpers (Step 3 P1 gate-cut deliverable).
 * Exploits two exact identities on _bok00 == 1 calls:
 *   1) s1_ == c0p ^ rh  => m = (s0_ & ncr) | ((rh ^ 1u) & c0p)  [kills 1 XOR in all 4 helpers]
 *   2) Reuses parent's _dmR, _dmL, _dcR, _dcL (already computed for _b10 in dfs_L_b18..b30!)
 *      and MAJ(ar9, aR^1, a7R^(dAR^1)) = (majR ^ dmR) ^ (mxR ^ 1u) in adv_11_r.
 * Exact 2-input DAG gate counts (AND/OR/XOR=1, NOT/shift/const-mask=0; verified bad=0 on ~800k calls):
 *   opt_adv_00_r : 37 g (xor= 8 and=22 or= 7 not_free=12)  [vs 38 g prev, 54 g charged in s7f_v3]
 *   opt_adv_10_r : 41 g (xor=12 and=20 or= 9 not_free=20)  [vs 42 g prev, 54 g charged in s7f_v3]
 *   opt_adv_01_r : 55 g (xor=26 and=18 or=11 not_free=12)  [vs 66 g prev (-11 g!)]
 *   opt_adv_11_r : 59 g (xor=28 and=16 or=15 not_free=22)  [vs 66 g prev (-7 g!)]
 * Calling opt_adv_01_r / opt_adv_10_r directly on the 2nd child of pair18/pair17 eliminates
 * the redundant 47-gate _W1_EX_BASE recomputation (-19.0%..-20.2% total P1 across dW[7]==0 configs).
 */
#ifndef R42_W1_OPT_ADV_C_INC
#define R42_W1_OPT_ADV_C_INC
ALWAYS_INLINE u32 opt_adv_00_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0&(cEL^1u),nb1=b1&(cER^1u),nb2=b2&(cAL^1u),nb3=b3&(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=b6&(ebL^1u),nb7=b7&(ebR^1u);
u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 opt_adv_10_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 mxR,u32 mxL,u32 er13,u32 el13,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 el1=el11^1u,er1=er11^1u,tL1=tL^1u,x91=x9^1u,tR1=tR^1u,x111=x11^1u;
u32 mR1=majR^mxR,mL1=majL^mxL,cR1=chR^(er13^1u),cL1=chL^(el13^1u);
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0&(cEL^1u),nb1=b1&(cER^1u),nb2=b2&(cAL^1u),nb3=b3&(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
u32 nb6=b6|(ebL^1u),nb7=b7|(ebR^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 opt_adv_01_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 neL,u32 neR,u32 axL,u32 axR,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 dmR,u32 dmL,u32 dcR,u32 dcL,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 aeL1=aeL^neL,aeR1=aeR^neR,ebL1=ebL^neL,ebR1=ebR^neR,xaL1=xaL^axL,xaR1=xaR^axR;
u32 el1=el11^neL,er1=er11^neR,tL1=tL^neL,tR1=tR^neR,dAL=neL^axL,dAR=neR^axR,x91=x9^dAL,x111=x11^dAR;
u32 mR1=majR^dmR,mL1=majL^dmL,cR1=chR^dcR,cL1=chL^dcL;
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0|(cEL^1u),nb1=b1|(cER^1u),nb2=b2|(cAL^1u),nb3=b3|(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL1^b4)),nb5=b5^((x5^1u)&(aeR1^b5));
u32 nb6=b6&(ebL1^1u),nb7=b7&(ebR1^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL1)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR1)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
ALWAYS_INLINE u32 opt_adv_11_r(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 neL,u32 neR,u32 axL,u32 axR,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 dmR,u32 dmL,u32 mxR,u32 mxL,u32 er13,u32 el13,u32 rh){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
u32 aeL1=aeL^neL,aeR1=aeR^neR,ebL1=ebL^neL,ebR1=ebR^neR,xaL1=xaL^axL,xaR1=xaR^axR;
u32 el1=el11^neL^1u,er1=er11^neR^1u,tL1=tL^neL^1u,tR1=tR^neR^1u,dAL=neL^axL^1u,dAR=neR^axR^1u,x91=x9^dAL,x111=x11^dAR;
u32 mR1=(majR^dmR)^(mxR^1u),mL1=(majL^dmL)^(mxL^1u),cR1=chR^(er13|(neR^1u)),cL1=chL^(el13|(neL^1u));
u32 xx0=mR1^cL1,s0_=xx0^(mL1^1u),k0=(mR1&cL1)|(xx0&(mL1^1u)),ncr=cR1^1u;
u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
u32 nb0=b0|(cEL^1u),nb1=b1|(cER^1u),nb2=b2|(cAL^1u),nb3=b3|(cAR^1u);
u32 nb4=b4^((x4^1u)&(aeL1^b4)),nb5=b5^((x5^1u)&(aeR1^b5));
u32 nb6=b6|(ebL1^1u),nb7=b7|(ebR1^1u);
u32 nb8=(bA7L&b8)|(el1&k8L),nb9=(tL1&xaL1)|(x91&b9),nb10=(bA7R&b10)|(er1&k8R),nb11=(tR1&xaR1)|(x111&b11);
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);}
#endif /* R42_W1_OPT_ADV_C_INC */


/* Verified 0-FN opt_adv_ex1_r using s1_ = c0p ^ rh (53 g general, 41 g u16-fixed, 49/51 g u15-fixed, 37/39 g both-fixed). */
ALWAYS_INLINE u32 opt_adv_ex1_gen(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k6,u32 k7,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh,u32 u15,u32 u16){
    u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
    u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
    u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
    u32 nb0=b0^((cEL^b0^1u)&(u16^b0)),nb1=b1^((cER^b1^1u)&(u16^b1)),nb2=b2^((cAL^b2^1u)&(u16^b2)),nb3=b3^((cAR^b3^1u)&(u16^b3));
    u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
    u32 nb6=(u15&b6)|((ebL^1u)&k6),nb7=(u15&b7)|((ebR^1u)&k7);
    u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
    return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);
}
ALWAYS_INLINE u32 opt_adv_ex1_u16_0(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k6,u32 k7,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh,u32 u15){
    u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
    u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
    u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
    u32 nb0=b0&(cEL^1u),nb1=b1&(cER^1u),nb2=b2&(cAL^1u),nb3=b3&(cAR^1u);
    u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
    u32 nb6=(u15&b6)|((ebL^1u)&k6),nb7=(u15&b7)|((ebR^1u)&k7);
    u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
    return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);
}
ALWAYS_INLINE u32 opt_adv_ex1_u16_1(u32 cs,u32 cEL,u32 cER,u32 cAL,u32 cAR,u32 bA7L,u32 bA7R,u32 x4,u32 x5,u32 aeL,u32 aeR,u32 ebL,u32 ebR,u32 xaL,u32 xaR,u32 el11,u32 er11,u32 k6,u32 k7,u32 k8L,u32 k8R,u32 tL,u32 tR,u32 x9,u32 x11,u32 majR,u32 majL,u32 chR,u32 chL,u32 rh,u32 u15){
    u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u,b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u,c0p=(cs>>12u)&1u,c1p=(cs>>13u)&1u;
    u32 xx0=majR^chL,s0_=xx0^(majL^1u),k0=(majR&chL)|(xx0&(majL^1u)),ncr=chR^1u;
    u32 m=(s0_&ncr)|((rh^1u)&c0p),tx=k0^c1p,nc0p=tx^m,nc1p=(k0&c1p)|(tx&m);
    u32 nb0=b0|(cEL^1u),nb1=b1|(cER^1u),nb2=b2|(cAL^1u),nb3=b3|(cAR^1u);
    u32 nb4=b4^((x4^1u)&(aeL^b4)),nb5=b5^((x5^1u)&(aeR^b5));
    u32 nb6=(u15&b6)|((ebL^1u)&k6),nb7=(u15&b7)|((ebR^1u)&k7);
    u32 nb8=(bA7L&b8)|(el11&k8L),nb9=(tL&xaL)|(x9&b9),nb10=(bA7R&b10)|(er11&k8R),nb11=(tR&xaR)|(x11&b11);
    return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|(nc0p<<12u)|(nc1p<<13u);
}

/* Shared single-_W1_EX_BASE per node + zero-recompute child packing into u64/u32 register! */
#define _DF_BASE(b, elr_w, rh_w, u15_e, u16_e) \
    u32 _cEL=(g_p1_o.cEL12>>(b))&1u,_cER=(g_p1_o.cER12>>(b))&1u,_cAL=(g_p1_o.cAL8>>(b))&1u,_cAR=(g_p1_o.cAR8>>(b))&1u; \
    u32 _e11L=(g_p1_o.EL11_cL>>(b))&1u,_e11R=((elr_w)>>(b))&1u,_neL=(g_p1_o.ne14L>>(b))&1u,_neR=(g_p1_o.ne14R>>(b))&1u; \
    u32 _axL=(g_p1_o.a109xL>>(b))&1u,_axR=(g_p1_o.a109xR>>(b))&1u,_bA7L=(g_p1_o.bA7L>>(b))&1u,_bA7R=(g_p1_o.bA7R>>(b))&1u; \
    u32 _ar9=(g_p1_o.AR9>>(b))&1u,_al9=(g_p1_o.AL9>>(b))&1u,_er13=(g_p1_o.ER13>>(b))&1u,_el13=(g_p1_o.EL13>>(b))&1u,_rh=((rh_w)>>(b))&1u; \
    u32 _x0=_cEL^(cs&1u),_x1=_cER^((cs>>1u)&1u),_x2=_cAL^((cs>>2u)&1u),_x3=_cAR^((cs>>3u)&1u),_x4=_e11L^((cs>>4u)&1u),_x5=_e11R^((cs>>5u)&1u); \
    u32 _eL=_x0^(u16_e),_eR=_x1^(u16_e),_aL=_x2^(u16_e),_aR=_x3^(u16_e); \
    u32 _aeL=_neL&_eL,_aeR=_neR&_eR,_ebL=_x4^_aeL,_ebR=_x5^_aeR,_xaL=_axL&_aL,_xaR=_axR&_aR; \
    u32 _k6=((cs>>6u)&1u)^(u15_e),_k7=((cs>>7u)&1u)^(u15_e),_el11=_ebL^_k6,_er11=_ebR^_k7; \
    u32 _k8L=_bA7L^((cs>>8u)&1u),_tL=_el11^_k8L,_x9=_tL^_xaL,_a7L=_x9^((cs>>9u)&1u); \
    u32 _k8R=_bA7R^((cs>>10u)&1u),_tR=_er11^_k8R,_x11=_tR^_xaR,_a7R=_x11^((cs>>11u)&1u); \
    u32 _mxR=_ar9^_aR,_majR=(_ar9&_aR)^(_mxR&_a7R),_mxL=_al9^_aL,_majL=(_al9&_aL)^(_mxL&_a7L); \
    u32 _chR=(_er13&_eR)^((_er13^1u)&_er11),_chL=(_el13&_eL)^((_el13^1u)&_el11); \
    u32 _bok00=(((cs>>12u)&1u)^1u^_rh)^(_majR^_chL^(_majL^1u)^(_chR^1u))

#define _DF_ADV00() opt_adv_00_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh)
#define _DF_ADV10() opt_adv_10_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_mxR,_mxL,_er13,_el13,_rh)
#define _DF_ADV01(dmR,dmL,dcR,dcL) opt_adv_01_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_neL,_neR,_axL,_axR,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,(dmR),(dmL),(dcR),(dcL),_rh)
#define _DF_ADV11(dmR,dmL) opt_adv_11_r(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_neL,_neR,_axL,_axR,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,(dmR),(dmL),_mxR,_mxL,_er13,_el13,_rh)
#define _DF_ADVEX(u15_e, u16_e) opt_adv_ex1_gen(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k6,_k7,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,(u15_e),(u16_e))
#define _DF_ADVEX_U16_0(u15_e)  opt_adv_ex1_u16_0(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k6,_k7,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,(u15_e))
#define _DF_ADVEX_U16_1(u15_e)  opt_adv_ex1_u16_1(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11,_er11,_k6,_k7,_k8L,_k8R,_tL,_tR,_x9,_x11,_majR,_majL,_chR,_chL,_rh,(u15_e))

#define _DF_SET(w, b, v) (((w) & ~(1u << (b))) | (((u32)(v)) << (b)))

/* q-node: compute _DF_BASE once, pack up to 4x14b child states into u64, loop over active bits (0 recursion, 0 arrays!). */
#define _DF_Q_OPEN(tag, b, elr_w, rh_w, w15_in, w16_in) \
  { u32 _m##tag = 0u; u64 _pk##tag = 0ULL; \
    u32 _w15z##tag = (w15_in) & ~(1u << (b)), _w16z##tag = (w16_in) & ~(1u << (b)); \
    { u32 cs = _cs_in; (void)cs; \
      _DF_SQ(g_df_q);  \
      _DF_BASE((b), (elr_w), (rh_w), 0u, 0u); \
      u32 _db15 = (_mxR ^ _mxL) ^ (_er13 ^ _el13), _b01 = _bok00 ^ _db15; \
      u32 _dAL = _neL ^ _axL, _dAR = _neR ^ _axR; \
      u32 _dmR = (_dAR ^ (_ar9 ^ (_dAR & _mxR))) ^ _a7R, _dmL = (_dAL ^ (_al9 ^ (_dAL & _mxL))) ^ _a7L; \
      u32 _dcR = _er13 | _neR, _dcL = _el13 | _neL; \
      u32 _db16 = ((_dmR ^ _dmL) ^ _dcR) ^ _dcL, _b10 = _bok00 ^ _db16, _b11 = _b01 ^ _db16; \
      if (_bok00) { _DF_SQ(g_df_a00); _m##tag |= 1u; _pk##tag |= (u64)_DF_ADV00(); } \
      if (_b01)   { _DF_SQ(g_df_a10); _m##tag |= 2u; _pk##tag |= ((u64)_DF_ADV10()) << 14u; } \
      if (_b10)   { _DF_SQ(g_df_a01); _m##tag |= 4u; _pk##tag |= ((u64)_DF_ADV01(_dmR, _dmL, _dcR, _dcL)) << 28u; } \
      if (_b11)   { _DF_SQ(g_df_a11); _m##tag |= 8u; _pk##tag |= ((u64)_DF_ADV11(_dmR, _dmL)) << 42u; } \
    } \
    for (u32 _k##tag = 0u; !_stop && _k##tag < 4u; _k##tag++) { \
      if ((_m##tag >> _k##tag) & 1u) { \
        u32 _cs_in = (u32)((_pk##tag >> (_k##tag * 14u)) & 0x3FFFu); \
        u32 _v15##tag = _k##tag & 1u, _v16##tag = (_k##tag >> 1u) & 1u; \
        u32 _nw15##tag = _w15z##tag | (_v15##tag << (b)), _nw16##tag = _w16z##tag | (_v16##tag << (b));

#define _DF_Q_CLOSE() } } }

/* p16-node with fixed u15: single _DF_BASE, packs up to 2x14b child states into u32 (bit 0 = v16=0, bit 1 = v16=1). */
#define _DF_P16_OPEN(tag, b, elr_w, rh_w, v15_e, w15_in, w16_in) \
  { u32 _m##tag = 0u, _pk##tag = 0u; \
    u32 _v15f##tag = (v15_e); \
    u32 _nw15##tag = _DF_SET((w15_in), (b), _v15f##tag), _w16z##tag = (w16_in) & ~(1u << (b)); \
    { u32 cs = _cs_in; (void)cs; \
      _DF_SQ(g_df_p16);  \
      _DF_BASE((b), (elr_w), (rh_w), _v15f##tag, 0u); \
      u32 _dAL = _neL ^ _axL, _dAR = _neR ^ _axR; \
      u32 _dmR = (_dAR ^ (_ar9 ^ (_dAR & _mxR))) ^ _a7R, _dmL = (_dAL ^ (_al9 ^ (_dAL & _mxL))) ^ _a7L; \
      u32 _dcR = _er13 | _neR, _dcL = _el13 | _neL; \
      u32 _b10 = _bok00 ^ (((_dmR ^ _dmL) ^ _dcR) ^ _dcL); \
      if (_bok00) { _DF_SQ(g_df_aex_u16); _m##tag |= 1u; _pk##tag |= _DF_ADVEX_U16_0(_v15f##tag); } \
      if (_b10) { \
        _DF_SQ(g_df_a01); \
        u32 _aeL1=_aeL^_neL,_aeR1=_aeR^_neR,_ebL1=_ebL^_neL,_ebR1=_ebR^_neR,_xaL1=_xaL^_axL,_xaR1=_xaR^_axR; \
        u32 _el1=_el11^_neL,_er1=_er11^_neR,_tL1=_tL^_neL,_tR1=_tR^_neR; \
        u32 _dAL1=_neL^_axL,_dAR1=_neR^_axR,_x91=_x9^_dAL1,_x111=_x11^_dAR1; \
        u32 _mR1=_majR^_dmR,_mL1=_majL^_dmL,_cR1=_chR^_dcR,_cL1=_chL^_dcL; \
        _m##tag |= 2u; \
        _pk##tag |= opt_adv_ex1_u16_1(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL1,_aeR1,_ebL1,_ebR1,_xaL1,_xaR1,_el1,_er1,_k6,_k7,_k8L,_k8R,_tL1,_tR1,_x91,_x111,_mR1,_mL1,_cR1,_cL1,_rh,_v15f##tag) << 14u; \
      } \
    } \
    for (u32 _k##tag = 0u; !_stop && _k##tag < 2u; _k##tag++) { \
      if ((_m##tag >> _k##tag) & 1u) { \
        u32 _cs_in = (_pk##tag >> (_k##tag * 14u)) & 0x3FFFu; \
        u32 _v16##tag = _k##tag; \
        u32 _nw16##tag = _w16z##tag | (_v16##tag << (b));

#define _DF_P16_CLOSE() } } }

/* p15-node with fixed u16 (and optional mask_allow = 1 for v15=0 only, 2 for v15=1 only, 3 for both): single _DF_BASE! */
#define _DF_P15_OPEN(tag, b, elr_w, rh_w, v16_e, allow_m, w15_in, w16_in) \
  { u32 _m##tag = 0u, _pk##tag = 0u; \
    u32 _v16f##tag = (v16_e), _alm##tag = (allow_m); \
    u32 _w15z##tag = (w15_in) & ~(1u << (b)), _nw16##tag = _DF_SET((w16_in), (b), _v16f##tag); \
    { u32 cs = _cs_in; (void)cs; \
      if (_alm##tag == 3u) { _DF_SQ(g_df_p15); } else { _DF_SQ(g_df_ex1); } \
       \
      _DF_BASE((b), (elr_w), (rh_w), 0u, _v16f##tag); \
      u32 _b01 = _bok00 ^ ((_mxR ^ _mxL) ^ (_er13 ^ _el13)); \
      if ((_alm##tag & 1u) && _bok00) { _DF_SQ(g_df_aex_gen); _m##tag |= 1u; _pk##tag |= _DF_ADVEX(0u, _v16f##tag); } \
      if ((_alm##tag & 2u) && _b01) { \
        _DF_SQ(g_df_aex_gen); \
        u32 _mR1=_majR^_mxR,_mL1=_majL^_mxL,_cR1=_chR^(_er13^1u),_cL1=_chL^(_el13^1u); \
        _m##tag |= 2u; \
        _pk##tag |= opt_adv_ex1_gen(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11^1u,_er11^1u,_k6^1u,_k7^1u,_k8L,_k8R,_tL^1u,_tR^1u,_x9^1u,_x11^1u,_mR1,_mL1,_cR1,_cL1,_rh,1u,_v16f##tag) << 14u; \
      } \
    } \
    for (u32 _k##tag = 0u; !_stop && _k##tag < 2u; _k##tag++) { \
      if ((_m##tag >> _k##tag) & 1u) { \
        u32 _cs_in = (_pk##tag >> (_k##tag * 14u)) & 0x3FFFu; \
        u32 _v15##tag = _k##tag; \
        u32 _nw15##tag = _w15z##tag | (_v15##tag << (b));

#define _DF_P15_CLOSE() } } }

/* ex1-node with fixed (u15, u16) -> open block if _bok00==1. */
#define _DF_EX1_OPEN(tag, b, elr_w, rh_w, v15_e, v16_e, w15_in, w16_in) \
  { u32 _ok##tag = 0u, _ncs##tag = 0u; \
    u32 _v15f##tag = (v15_e), _v16f##tag = (v16_e); \
    u32 _nw15##tag = _DF_SET((w15_in), (b), _v15f##tag), _nw16##tag = _DF_SET((w16_in), (b), _v16f##tag); \
    { u32 cs = _cs_in; (void)cs; \
      _DF_SQ(g_df_ex1);  \
      _DF_BASE((b), (elr_w), (rh_w), _v15f##tag, _v16f##tag); \
      if (_bok00) { _DF_SQ(g_df_aex_gen); _ok##tag = 1u; _ncs##tag = _DF_ADVEX(_v15f##tag, _v16f##tag); } \
    } \
    if (!_stop && _ok##tag) { u32 _cs_in = _ncs##tag;

#define _DF_EX1_CLOSE() } }

/* Specialized ex1 with u16=0 constant (b=25 in Flat 4: adv=41 g, base=43 g!) */
#define _DF_EX1_U16_0_OPEN(tag, b, elr_w, rh_w, v15_e, w15_in, w16_in) \
  { u32 _ok##tag = 0u, _ncs##tag = 0u; \
    u32 _v15f##tag = (v15_e); \
    u32 _nw15##tag = _DF_SET((w15_in), (b), _v15f##tag), _nw16##tag = (w16_in) & ~(1u << (b)); \
    { u32 cs = _cs_in; (void)cs; \
      _DF_SQ(g_df_ex1);  \
      _DF_BASE((b), (elr_w), (rh_w), _v15f##tag, 0u); \
      if (_bok00) { _DF_SQ(g_df_aex_u16); _ok##tag = 1u; _ncs##tag = _DF_ADVEX_U16_0(_v15f##tag); } \
    } \
    if (!_stop && _ok##tag) { u32 _cs_in = _ncs##tag;

/* Specialized p15 with u16=1 constant (b=17, b=27 in Flat 4: adv_0=37g/adv_1=39g, base=43g!) */
#define _DF_P15_U16_1_OPEN(tag, b, elr_w, rh_w, allow_m, w15_in, w16_in) \
  { u32 _m##tag = 0u, _pk##tag = 0u; \
    u32 _allow##tag = (allow_m); \
    u32 _w15z##tag = (w15_in) & ~(1u << (b)), _nw16##tag = (w16_in) | (1u << (b)); \
    { u32 cs = _cs_in; (void)cs; \
      if (_allow##tag == 3u) { _DF_SQ(g_df_p15); } else { _DF_SQ(g_df_ex1); } \
       \
      _DF_BASE((b), (elr_w), (rh_w), 0u, 1u); \
      u32 _b01 = _bok00 ^ ((_mxR ^ _mxL) ^ (_er13 ^ _el13)); \
      if ((_allow##tag & 1u) && _bok00) { _DF_SQ(g_df_aex_u16); _m##tag |= 1u; _pk##tag |= _DF_ADVEX_U16_1(0u); } \
      if ((_allow##tag & 2u) && _b01) { \
        _DF_SQ(g_df_aex_u16); \
        u32 _mR1=_majR^_mxR,_mL1=_majL^_mxL,_cR1=_chR^(_er13^1u),_cL1=_chL^(_el13^1u); \
        _m##tag |= 2u; \
        _pk##tag |= opt_adv_ex1_u16_1(cs,_cEL,_cER,_cAL,_cAR,_bA7L,_bA7R,_x4,_x5,_aeL,_aeR,_ebL,_ebR,_xaL,_xaR,_el11^1u,_er11^1u,_k6^1u,_k7^1u,_k8L,_k8R,_tL^1u,_tR^1u,_x9^1u,_x11^1u,_mR1,_mL1,_cR1,_cL1,_rh,1u) << 14u; \
      } \
    } \
    for (u32 _k##tag = 0u; !_stop && _k##tag < 2u; _k##tag++) { \
      if ((_m##tag >> _k##tag) & 1u) { \
        u32 _cs_in = (_pk##tag >> (_k##tag * 14u)) & 0x3FFFu; \
        u32 _v15##tag = _k##tag; \
        u32 _nw15##tag = _w15z##tag | (_v15##tag << (b));

LOCAL_NOINLINE void dfs_dw7z_32br_flat(u32 cs0) {
  u32 _cs_in = cs0;
  u32 _lq=g_p1_lq, _lp15=g_p1_lp15, _lp16=g_p1_lp16, _lex1=g_p1_lex1;
  u32 _qh=0u, _p15h=0u, _p16h=0u, _ex1h=0u, _stop=0u;
  u32 _el0 = g_p1_o.EL11_cR, _rh0 = g_p1_o.rhs15;

  _DF_Q_OPEN(0, 0u, _el0, _rh0, 0u, 0u)
  _DF_Q_OPEN(1, 1u, _el0, _rh0, _nw150, _nw160)
  _DF_Q_OPEN(2, 2u, _el0, _rh0, _nw151, _nw161)
  _DF_Q_OPEN(3, 3u, _el0, _rh0, _nw152, _nw162)
  /* b=4: picks fam = v15, u3 = w16[0] ^ v16 ^ fam ^ 1 (bits 0..7 of fam=1-fam=0 delta 0x7d00 are 0!). */
  _DF_Q_OPEN(4, 4u, _el0, _rh0, _nw153, _nw163)
    u32 _fam = _v154;
    u32 _u3  = ((_nw164 & 1u) ^ _v164 ^ _fam ^ 1u);
    u32 _dl = _fam ? 0x7d00u : 0u;
    u32 _elf = _el0 - _dl, _rhf = _rh0 - _dl;
  /* b=5: sets u1 = v15 (since b8f==1 forces b11==fam, u1==w15[5]^w15[11]^fam == w15[5]!). */
  _DF_Q_OPEN(5, 5u, _elf, _rhf, _nw154, _nw164)
    u32 _u1 = _v155;
  _DF_Q_OPEN(6, 6u, _elf, _rhf, _nw155, _nw165)
  _DF_P16_OPEN(7, 7u, _elf, _rhf, _fam, _nw156, _nw166)
  _DF_P16_OPEN(8, 8u, _elf, _rhf, _fam ^ 1u, _nw157, _nw167)
  _DF_P16_OPEN(9, 9u, _elf, _rhf, _fam, _nw158, _nw168)
  _DF_Q_OPEN(10, 10u, _elf, _rhf, _nw159, _nw169)
  _DF_P16_OPEN(11, 11u, _elf, _rhf, _fam, _nw1510, _nw1610)
  _DF_Q_OPEN(12, 12u, _elf, _rhf, _nw1511, _nw1611)

#if R42_DFSL_ENABLE_C5
  /* C5 B13: w15[13] == fam ^ 1 (78.19% JNT, turns b=13 q -> p16!). */
  _DF_P16_OPEN(13, 13u, _elf, _rhf, _fam ^ 1u, _nw1512, _nw1612)
#else
  _DF_Q_OPEN(13, 13u, _elf, _rhf, _nw1512, _nw1612)
#endif
  /* b=14: ex1 (u15=fam, u16=w16[10]^fam) */
  _DF_EX1_OPEN(14, 14u, _elf, _rhf, _fam, (((_nw1613 >> 10u) & 1u) ^ _fam), _nw1513, _nw1613)
  /* b=15: p16 (u15=fam^1, b15f=1 -> 0 g gm12!) */
  _DF_P16_OPEN(15, 15u, _elf, _rhf, _fam ^ 1u, _nw1514, _nw1614)
#if R42_DFSL_CNT_B16
    R42_DFSL_B16_HOOK();
#endif
    _DF_SQ(g_df_b16);
  /* b=16: p15 (u16=w16[12]^fam^1) */
  _DF_P15_OPEN(16, 16u, _elf, _rhf, (((_nw1615 >> 12u) & 1u) ^ 1u ^ _fam), 3u, _nw1515, _nw1615)
  /* b=17: p15 (u16=1 constant); C5 N1617 drops (b16f=1, b17f=1) (0.66% JNT!). */
#if R42_DFSL_ENABLE_C5
    u32 _c5_alm17 = (((_v1516 ^ _fam) & 1u) ? (1u << _fam) : 3u);
#else
    u32 _c5_alm17 = 3u;
#endif
  _DF_P15_U16_1_OPEN(17, 17u, _elf, _rhf, _c5_alm17, _nw1516, _nw1616)
  /* b=18: p16 (u15=u3^1) */
  _DF_P16_OPEN(18, 18u, _elf, _rhf, (_u3 ^ 1u), _nw1517, _nw1617)
  /* b=19: ex1 (u15=0, u16=w16[10]; f19=0 is 100.00% lossless!) */
    u32 _el3_ = _elf - (_u3 ? (1u << 19u) : 0u), _rh3_ = _rhf - (_u3 ? (1u << 19u) : 0u);
  _DF_EX1_OPEN(19, 19u, _el3_, _rh3_, 0u, ((_nw1618 >> 10u) & 1u), _nw1518, _nw1618)
  /* b=20: q setting u2 = v15 ^ 1 */
  _DF_Q_OPEN(20, 20u, _el3_, _rh3_, _nw1519, _nw1619)
    u32 _u2 = _v1520 ^ 1u;
    u32 _ui2 = _u3 | (_u2 << 1u);
    u32 _el32_ = _el3_ - (_u2 ? (1u << 21u) : 0u), _rh32_ = _rh3_ - (_u2 ? (1u << 21u) : 0u);
  /* b=21: p15 (u16=w16[0]^fam^1); under C5 F21 sets u0 = w15[12]^v15^u1^fam^1! */
  _DF_P15_OPEN(21, 21u, _el32_, _rh32_, (((_nw1620 & 1u) ^ 1u ^ _fam)), 3u, _nw1520, _nw1620)
#if R42_DFSL_ENABLE_C5
    u32 _u0_21 = (((_nw1521 >> 12u) & 1u) ^ _v1521 ^ _u1 ^ _fam ^ 1u);
#endif
  /* b=22: p16 (u15=u1^1) */
  _DF_P16_OPEN(22, 22u, _el32_, _rh32_, (_u1 ^ 1u), _nw1521, _nw1621)
  /* b=23: ex1 (u15=w15[12]^fam^1, u16=w16[6]^u2^1) */
    u32 _ui3 = _ui2 | (_u1 << 2u);
    u32 _el321_ = _el32_ - (_u1 ? (1u << 23u) : 0u), _rh321_ = _rh32_ - (_u1 ? (1u << 23u) : 0u);
  _DF_EX1_OPEN(23, 23u, _el321_, _rh321_, (((_nw1522 >> 12u) & 1u) ^ 1u ^ _fam), (((_nw1622 >> 6u) & 1u) ^ _u2 ^ 1u), _nw1522, _nw1622)
#if R42_DFSL_ENABLE_C5
  /* b=24: p16 (u15 = u0_21 ^ 1 fixed by C5 F21!) */
  _DF_P16_OPEN(24, 24u, _el321_, _rh321_, (_u0_21 ^ 1u), _nw1523, _nw1623)
    u32 _u0 = _u0_21;
#else
  /* b=24: q setting u0 = v15 ^ 1 */
  _DF_Q_OPEN(24, 24u, _el321_, _rh321_, _nw1523, _nw1623)
    u32 _u0 = _v1524 ^ 1u;
#endif
    u32 _ui = _ui3 | (_u0 << 3u);
    u32 _elfu = _el321_ - (_u0 ? (1u << 25u) : 0u), _rhfu = _rh321_ - (_u0 ? (1u << 25u) : 0u);
  /* b=25: ex1 (u15=w15[10]^fam^1, u16=0 constant from Flat 4!) */
  _DF_EX1_U16_0_OPEN(25, 25u, _elfu, _rhfu, (((_nw1524 >> 10u) & 1u) ^ 1u ^ _fam), _nw1524, _nw1624)
  /* b=26: ex1 (u15=1 constant from b8f==1, u16=f26) */
  _DF_EX1_OPEN(26, 26u, _elfu, _rhfu, 1u, (((_nw1625 >> 16u) ^ (_nw1625 >> 23u) ^ (_nw1625 >> 24u)) & 1u), _nw1525, _nw1625)
  /* b=27: p15 (u16=1 constant from Flat 4!) */
  _DF_P15_U16_1_OPEN(27, 27u, _elfu, _rhfu, 3u, _nw1526, _nw1626)
  /* b=28: p15 (u16=w16[13]^fam from Flat 4!) */
  _DF_P15_OPEN(28, 28u, _elfu, _rhfu, (((_nw1627 >> 13u) & 1u) ^ _fam), 3u, _nw1527, _nw1627)
  /* b=29: ex1 (u15=w15[10], u16=w16[8]^u1) */
  _DF_EX1_OPEN(29, 29u, _elfu, _rhfu, ((_nw1528 >> 10u) & 1u), (((_nw1628 >> 8u) & 1u) ^ _u1), _nw1528, _nw1628)
  /* b=30: p16 (u15=fam) */
  _DF_P16_OPEN(30, 30u, _elfu, _rhfu, _fam, _nw1529, _nw1629)
  /* b=31: ex1 (u15=w15[27]^w15[10], u16=w16[10]^u0^1) */
  _DF_EX1_OPEN(31, 31u, _elfu, _rhfu, (((_nw1530 >> 27u) ^ (_nw1530 >> 10u)) & 1u), (((_nw1630 >> 10u) & 1u) ^ _u0 ^ 1u), _nw1530, _nw1630)
    (void)_cs_in;
    _DF_SQ(g_df_eq17);
    g_p1_b01 = (_fam << 4u) | _ui;
    g_leaf_w15 = _nw1531;
    g_leaf_w16 = _nw1631;
    if (!_stop) { eq17_leaf_v13(); }
  _DF_EX1_CLOSE()   /* 31 */
  _DF_P16_CLOSE()   /* 30 */
  _DF_EX1_CLOSE()   /* 29 */
  _DF_P15_CLOSE()   /* 28 */
  _DF_P15_CLOSE()   /* 27 */
  _DF_EX1_CLOSE()   /* 26 */
  _DF_EX1_CLOSE()   /* 25 */
#if R42_DFSL_ENABLE_C5
  _DF_P16_CLOSE()   /* 24 */
#else
  _DF_Q_CLOSE()     /* 24 */
#endif
  _DF_EX1_CLOSE()   /* 23 */
  _DF_P16_CLOSE()   /* 22 */
  _DF_P15_CLOSE()   /* 21 */
  _DF_Q_CLOSE()     /* 20 */
  _DF_EX1_CLOSE()   /* 19 */
  _DF_P16_CLOSE()   /* 18 */
  _DF_P15_CLOSE()   /* 17 */
  _DF_P15_CLOSE()   /* 16 */
  _DF_P16_CLOSE()   /* 15 */
  _DF_EX1_CLOSE()   /* 14 */
#if R42_DFSL_ENABLE_C5
  _DF_P16_CLOSE()   /* 13 */
#else
  _DF_Q_CLOSE()     /* 13 */
#endif
  _DF_Q_CLOSE()     /* 12 */
  _DF_P16_CLOSE()   /* 11 */
  _DF_Q_CLOSE()     /* 10 */
  _DF_P16_CLOSE()   /*  9 */
  _DF_P16_CLOSE()   /*  8 */
  _DF_P16_CLOSE()   /*  7 */
  _DF_Q_CLOSE()     /*  6 */
  _DF_Q_CLOSE()     /*  5 */
  _DF_Q_CLOSE()     /*  4 */
  _DF_Q_CLOSE()     /*  3 */
  _DF_Q_CLOSE()     /*  2 */
  _DF_Q_CLOSE()     /*  1 */
  _DF_Q_CLOSE()     /*  0 */
  g_p1_lq=_lq; g_p1_lp15=_lp15; g_p1_lp16=_lp16; g_p1_lex1=_lex1;
  g_win_q_hi+=(u64)_qh; g_win_p15_hi+=(u64)_p15h; g_win_p16_hi+=(u64)_p16h; g_win_ex1_hi+=(u64)_ex1h;
}

#undef _DF_P15_U16_1_OPEN
#undef _DF_EX1_U16_0_OPEN
#undef _DF_EX1_CLOSE
#undef _DF_EX1_OPEN
#undef _DF_P15_CLOSE
#undef _DF_P15_OPEN
#undef _DF_P16_CLOSE
#undef _DF_P16_OPEN
#undef _DF_Q_CLOSE
#undef _DF_Q_OPEN
#undef _DF_SET
#undef _DF_ADVEX_U16_1
#undef _DF_ADVEX_U16_0
#undef _DF_ADVEX
#undef _DF_ADV11
#undef _DF_ADV01
#undef _DF_ADV10
#undef _DF_ADV00
#undef _DF_BASE
#undef _DF_SQ
#undef _DF_TICK
#undef _DF_SQ_g_df_q
#undef _DF_SQ_g_df_p15
#undef _DF_SQ_g_df_p16
#undef _DF_SQ_g_df_ex1
#undef _DF_SQ_g_df_bvis
#undef _DF_SQ_g_df_b16
#undef _DF_SQ_g_df_eq17
#undef _DF_SQ_g_df_a00
#undef _DF_SQ_g_df_a10
#undef _DF_SQ_g_df_a01
#undef _DF_SQ_g_df_a11
#undef _DF_SQ_g_df_aex_u16
#undef _DF_SQ_g_df_aex_gen
#endif /* R42_DW7Z_DFSL_FLAT_C_INC */

ALWAYS_INLINE void bool_eval_outer_r42(void){u32 A18=g_pp_A_top,E18=g_pp_E_top;u32 KW18L=g_pp_KW_topL,KW18R=g_pp_KW_topR,KW17L=g_pp_KW_m1L,KW17R=g_pp_KW_m1R;u32 K16R=g_pp_K_m2R,K15R=g_pp_KW_m3R,DW6P14=g_pp_DW_FP;
u32 S0_MA19=g_pp_S0_MA19,S0_DK=g_pp_S0_DK,S1_ME20=g_pp_S1_ME20,S1_ME19=g_pp_S1_ME19;u32 A17=g_in_A17|RING_APM|CG25_C0V;u32 AL16=g_in_db|CORE_A1_19,AR16=g_in_db|CORE_A2_19;u32 EL17=g_in_gb|(CORE_E1_20|CG25_C2V),ER17=g_in_gb|(CORE_E2_20|CG25_C2V);u32 EL16=g_in_hb|CORE_E1_19,ER16=g_in_hb;u32 ER15=g_in_ER15|CG25_C4V,EL15=bool_el15_from_er15(ER15);u32 AL15=g_in_AL15,AR15=AL15^B31_DK;u32 a18s=A18-bool_S0_64(A17);u32 xL16_15=AL16^AL15,xR16_15=xL16_15^(CORE_M_A19^B31_DK);
u32 x17_16L=A17^AL16,x17_16R=x17_16L^CORE_M_A19;u32 T1_18_L=a18s-((x17_16L&xL16_15)^AL16);u32 T1_18_R=a18s-((x17_16R&xR16_15)^AR16);u32 AL14=E18-T1_18_L,AR14=E18-T1_18_R;u32 s1e17L=bool_S1_64(EL17),s1e17R=s1e17L^S1_ME20;u32 e16_15L=EL16^EL15,e16_15R=e16_15L^(CORE_M_E19^0x80000200u);u32 EL14=T1_18_L-s1e17L-(EL15^(EL17&e16_15L))-KW18L;u32 ER14=T1_18_R-s1e17R-(ER15^(ER17&e16_15R))-KW18R;u32 xL15_14=AL15^AL14,xR15_14=AR15^AR14;u32 s0a16L=bool_S0_64(AL16),s0a16R=s0a16L^S0_MA19;
u32 T1_17_L=A17-(s0a16L+((xL16_15&xL15_14)^AL15));u32 T1_17_R=A17-(s0a16R+((xR16_15&xR15_14)^AR15));u32 AL13=EL17-T1_17_L,AR13=ER17-T1_17_R;u32 s1e16L=bool_S1_64(EL16),s1e16R=s1e16L^S1_ME19;u32 EL13=T1_17_L-s1e16L-CH(EL16,EL15,EL14)-KW17L;u32 ER13=T1_17_R-s1e16R-CH(ER16,ER15,ER14)-KW17R;u32 xL14_13=AL14^AL13,xR14_13=AR14^AR13;u32 s0a15L=bool_S0_64(AL15),s0a15R=s0a15L^S0_DK;u32 T1_16_L=AL16-(s0a15L+((xL15_14&xL14_13)^AL14));u32 T1_16_R=AR16-(s0a15R+((xR15_14&xR14_13)^AR14));
u32 AL12=EL16-T1_16_L,AR12=ER16-T1_16_R;u32 xL13_12=AL13^AL12,xR13_12=AR13^AR12;u32 T1_15_L=AL15-(bool_S0_64(AL14)+((xL14_13&xL13_12)^AL13));u32 T1_15_R=AR15-(bool_S0_64(AR14)+((xR14_13&xR13_12)^AR13));u32 AL11=EL15-T1_15_L,AR11=ER15-T1_15_R;u32 xL12_11=AL12^AL11,xR12_11=AR12^AR11;u32 T1_14_L=AL14-(bool_S0_64(AL13)+((xL13_12&xL12_11)^AL12));u32 T1_14_R=AR14-(bool_S0_64(AR13)+((xR13_12&xR12_11)^AR12));u32 AL10=EL14-T1_14_L,AR10=ER14-T1_14_R;
u32 xL11_10=AL11^AL10,xR11_10=AR11^AR10;u32 T1_13_L=AL13-(bool_S0_64(AL12)+((xL12_11&xL11_10)^AL11));u32 T1_13_R=AR13-(bool_S0_64(AR12)+((xR12_11&xR11_10)^AR11));u32 AL9=EL13-T1_13_L,AR9=ER13-T1_13_R;u32 xL10_9=AL10^AL9,xR10_9=AR10^AR9;u32 T1_12_L=AL12-(bool_S0_64(AL11)+((xL11_10&xL10_9)^AL10));u32 T1_12_R=AR12-(bool_S0_64(AR11)+((xR11_10&xR10_9)^AR10));u32 s1_er15=bool_S1_64(ER15);u32 cEL12=T1_16_L-SHA256_K_16-bool_s1_el15_from_er15(s1_er15)-CH(EL15,EL14,EL13);
u32 cER12=T1_16_R-K16R-s1_er15-CH(ER15,ER14,ER13);u32 T1_10_Lb=AL10-bool_S0_64(AL9),T1_10_Rb=AR10-bool_S0_64(AR9);u32 CE10_Lb_nk=T1_14_L-bool_S1_64(EL13);u32 CE10_Rb_nk=T1_14_R-bool_S1_64(ER13);g_out_AL10=AL10;g_out_AR10=AR10;g_out_T1_14_L=T1_14_L;g_out_T1_14_R=T1_14_R;g_out_T1_13_L=T1_13_L;g_out_T1_13_R=T1_13_R;g_out_T1_10_Lb=T1_10_Lb;g_out_T1_10_Rb=T1_10_Rb;g_out_CE10_Lb=CE10_Lb_nk-SHA256_K_14;g_out_CE10_Rb=CE10_Rb_nk-SHA256_K_14;
g_p1_o.cEL12=cEL12;g_p1_o.cER12=cER12;g_p1_o.cAL8=cEL12-T1_12_L;g_p1_o.cAR8=cER12-T1_12_R;g_p1_o.EL11_cL=T1_15_L-SHA256_K_15-bool_S1_64(EL14)-(EL14&EL13);g_p1_o.EL11_cR=T1_15_R-K15R-bool_S1_64(ER14)-(ER14&ER13);g_p1_o.ne14L=~EL14;g_p1_o.ne14R=~ER14;g_p1_o.bA7L=bool_S0_64(AL10)+(AL10&AL9)-AL11;g_p1_o.bA7R=bool_S0_64(AR10)+(AR10&AR9)-AR11;g_p1_o.a109xL=xL10_9;g_p1_o.a109xR=xR10_9;g_p1_o.AL9=AL9;g_p1_o.AR9=AR9;g_p1_o.EL13=EL13;g_p1_o.ER13=ER13;
u32 _rh0=DW6P14-(CE10_Rb_nk-CE10_Lb_nk)+(T1_10_Rb-T1_10_Lb);g_p1_o.rhs15=_rh0;}LOCAL_NOINLINE void phase1_eval_outer(void){g_p1_b01=0u;bool_eval_outer_r42();dfs_dw7z_32br_flat(P1_CS_INIT_V3);}
#define P1_SUB_STOP() (g_win_q_hi >= P1_SUB_CAP_Q_HI || g_win_p15_hi >= P1_SUB_CAP_P17_HI || \
g_win_p16_hi>=P1_SUB_CAP_P18_HI||g_win_ex1_hi>=P1_SUB_CAP_EX1_HI||\
g_win_eq17>=P1_SUB_CAP_EQ17||g_win_f13_p>=P1_SUB_CAP_F13_P||\
g_win_f13_ex>=P1_SUB_CAP_F13_EX||g_p1_n_f14>=P1_CAP_F14||g_p1_win_done)
LOCAL_NOINLINE void phase1_run_subwindow(void){g_win_q_hi=0ULL;g_win_p15_hi=0ULL;g_win_p16_hi=0ULL;g_win_ex1_hi=0ULL;g_p1_lq=1u;g_p1_lp15=1u;g_p1_lp16=1u;g_p1_lex1=1u;g_win_eq17=0ULL;g_win_f13_p=0ULL;g_win_f13_ex=0ULL;
for(u64 blk=0ULL;blk<P1_SUB_BLKS;blk++){
if(P1_SUB_STOP())break;
turboshake128_block_1344();for(u32 _oi=0u;_oi<10u;_oi++){switch(_oi){case 0u:bool_unpack_r42_outer_0();break;case 1u:bool_unpack_r42_outer_1();break;case 2u:bool_unpack_r42_outer_2();break;case 3u:bool_unpack_r42_outer_3();break;case 4u:bool_unpack_r42_outer_4();break;case 5u:bool_unpack_r42_outer_5();break;case 6u:bool_unpack_r42_outer_6();break;case 7u:bool_unpack_r42_outer_7();break;case 8u:bool_unpack_r42_outer_8();break;default:bool_unpack_r42_outer_9();break;}phase1_eval_outer();}}}
#undef P1_SUB_STOP
LOCAL_NOINLINE u32 phase1_run_window(void){g_p1_n_f14=0ULL;g_p1_win_done=0u;g_win_rch_hi=0ULL;g_win_rch_lo=0ULL;g_win_n_eq12=0ULL;g_win_n_r11=0ULL;g_win_n_r10=0ULL;g_win_n_s3=0ULL;g_win_n_r8=0ULL;g_win_n_f7=0ULL;
for(u64 sub=0ULL;sub<P1_N_SUB;sub++){
if(g_p1_n_f14>=P1_CAP_F14||g_p1_win_done)break;
phase1_run_subwindow();}return g_p1_win_done;}LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){const u64 lim_hi=P1_G_WIN_HI,lim_lo=P1_G_WIN_LO;u64 hi=0ULL,lo=0ULL;
while(hi<lim_hi||(hi==lim_hi&&lo<lim_lo)){
(void)phase1_run_window();lo++;
if(lo==0ULL)hi++;
}return(g_ncores>0u)?1u:0u;}LOCAL_NOINLINE u32 pp_s0inv_ch(u32 y);
ALWAYS_INLINE u32 bool_add_const32_k(u32 x,u32 K){return x+K;}ALWAYS_INLINE u32 bool_s1_54(u32 x){return s1(x);}ALWAYS_INLINE u32 bool_s0_61(u32 x){return s0(x);}
ALWAYS_INLINE u32 bool_ctz64(u64 x){
  u64 lb=x&(0ULL-x);u32 r=0u;
  if((lb&0xFFFFFFFF00000000ULL)!=0ULL)r|=32u;
  if((lb&0xFFFF0000FFFF0000ULL)!=0ULL)r|=16u;
  if((lb&0xFF00FF00FF00FF00ULL)!=0ULL)r|=8u;
  if((lb&0xF0F0F0F0F0F0F0F0ULL)!=0ULL)r|=4u;
  if((lb&0xCCCCCCCCCCCCCCCCULL)!=0ULL)r|=2u;
  if((lb&0xAAAAAAAAAAAAAAAAULL)!=0ULL)r|=1u;
  return r;}
#define R42_V10_W14_ZERO 0u
#define R42_V10_C27Z 0u
#define R42_V10_UNROLL 0u
/*
 * Drop-in freestanding C99 P2 (r=15..41) v10 kernel for SHA-256 R=42 dW[7]==0
 * (pairs seamlessly with r42_p2_dw7z.c.inc).
 * Generated by emit_r42_p2_v10_t3.py.
 *
 * Key upgrades over r42_a3_alu_v10.c.inc:
 *   1. ACTUAL lowered pure-Boolean 2-input DAGs for 3-way lazy r=41+IV[0] split (15, 21, 25):
 *        r42_v10_r41_lo15   = 839 g (outputs a3[0..14] + 4b carry c15)
 *        r42_v10_r41_s15_21 = 342 g (outputs a3[15..20] + 4b carry c21; P=0.746 @ M*=87)
 *        r42_v10_r41_s21_25 = 225 g (outputs a3[21..24] + 4b carry c25; P=0.096 @ M*=87)
 *        r42_v10_r41_s25_32 = 335 g (outputs a3[25..31]; P=0.012 @ M*=87)
 *      Expected r=41+IV[0] @ M*=87: 1,130.0 g/dr (vs 1,741 eager = -611.0 g/dr,
 *      -78.0 g/dr vs (21,25) split, -195.2 g/dr vs s7f_v3 M=255 1,325.2 g/dr!).
 *   2. Exact FIPS-180-4 SHA-256 schedule W[16..41] (fixes v3 dropped s0 on W[30..41] and
 *      w15_cur increment, plus nb42 = ~a41 at 0 g).
 *   3. Exact MSB t=3 (L=8) w15 cube (w15_q = w15_lo | (q<<29)) in both loop and unroll modes.
 *   4. Toggleable b0 space:
 *        R42_V10_W14_ZERO=1, R42_V10_C27Z=9  (default): b0_free=87b (9.2x R42_G_MACRO~2^83.8)
 *        R42_V10_W14_ZERO=1, R42_V10_C27Z=11          : b0_free=85b (2.3x R42_G_MACRO~2^83.8)
 *        R42_V10_W14_ZERO=0, R42_V10_C27Z=0           : b0_free=128b (full 2^128 b0 bijection)
 *      Note: P1 FREE_BITS_E0 = 148 >= 128 on all configs (0 illegal w19/w23 flips!).
 *   5. Contract with r42_p2_dw7z.c.inc:
 *        g_c_C6B[ci] = (c6_base + 2u) - fv6 + (a5 & a4)   (NO +IV[0]!)
 *        g_c_CGIV[ci] -= SHA256_IV_0; g_c_C7B[ci] += SHA256_IV_0;
 *        nb42 = ~a41 (0 g).
 */
#ifndef R42_P2_V10_T3_C_INC
#define R42_P2_V10_T3_C_INC

#ifndef R42_V10_W14_ZERO
#define R42_V10_W14_ZERO 1u
#endif
#ifndef R42_V10_C27Z
#if R42_V10_W14_ZERO
#define R42_V10_C27Z 9u
#else
#define R42_V10_C27Z 0u
#endif
#endif
#ifndef R42_V10_UNROLL
#define R42_V10_UNROLL 0u
#endif

#if R42_V10_W14_ZERO
#define R42_V10_B0_FREE_BITS (96u - (R42_V10_C27Z))
#else
#define R42_V10_B0_FREE_BITS (128u - (R42_V10_C27Z))
#endif

#ifndef ALWAYS_INLINE
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#endif

#define R42_V10_IV0 0x6a09e667u
#define R42_V10_IV1 0xbb67ae85u
#define R42_V10_IV2 0x3c6ef372u
#define R42_V10_IV3 0xa54ff53au
#define R42_V10_IV4 0x510e527fu
#define R42_V10_IV5 0x9b05688cu
#define R42_V10_IV6 0x1f83d9abu
#define R42_V10_IV7 0x5be0cd19u
#define R42_V10_K41_IV0 0x12244cb6u

#define R42_V10_RR(x,n) (((x)>>(n))|((x)<<(32u-(n))))
#define R42_V10_S0(x) (R42_V10_RR((x),2u)^R42_V10_RR((x),13u)^R42_V10_RR((x),22u))
#define R42_V10_S1(x) (R42_V10_RR((x),6u)^R42_V10_RR((x),11u)^R42_V10_RR((x),25u))
#define R42_V10_s0(x) (R42_V10_RR((x),7u)^R42_V10_RR((x),18u)^((x)>>3u))
#define R42_V10_s1(x) (R42_V10_RR((x),17u)^R42_V10_RR((x),19u)^((x)>>10u))
#define R42_V10_CH(e,f,g) ((g)^((e)&((f)^(g))))
#define R42_V10_MJ(a,b,c) (((a)&(b))|((c)&((a)^(b))))

static const u32 R42_V10_K[42] = {
  0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
  0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,
  0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
  0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,
  0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u,
  0xa2bfe8a1u,0xa81a664bu
};

/* Exact GF(2) inverse of s0(x) via precomputed 32-entry table (32-word loop, zero heap). */
ALWAYS_INLINE u32 r42_v10_parity32(u32 x) {
  x ^= x >> 16u; x ^= x >> 8u; x ^= x >> 4u; x ^= x >> 2u; x ^= x >> 1u;
  return x & 1u;
}
ALWAYS_INLINE u32 r42_v10_s0_inv(u32 y) {
  static const u32 rows[32] = {
    0x677ea129u,0xcefd4252u,0xb3bf5094u,0x2e45d431u,
    0x5c8ba862u,0xde69f1edu,0xf5e896c3u,0xa2ea589fu,
    0x6b91650eu,0xd722ca1cu,0xe77ee121u,0xe0b81672u,
    0xef35f8d4u,0xf02e2598u,0xa9673e29u,0x7c8ba862u,
    0x9e69f1edu,0x75e896c3u,0x8caf8cafu,0x371acd6eu,
    0x094b3bf5u,0x129677eau,0x42524efdu,0x84a49dfau,
    0x270cefc4u,0x4e19df88u,0x9c33bf10u,0x715c0b39u,
    0x85c6b75bu,0x25c8ba86u,0x4b91750cu,0x9722ea18u
  };
  u32 x = 0u;
  for (u32 b = 0u; b < 32u; b++) x |= r42_v10_parity32(y & rows[b]) << b;
  return x;
}

/* Exact lowered pure-Boolean 2-input DAG slices for r=41+IV[0] 3-way lazy split (15, 21, 25) */
/* Exact lowered 2-input DAG [0..14]: 839 gates exact */
ALWAYS_INLINE u32 r42_v10_r41_lo15(u32 a,u32 b,u32 c,u32 e,u32 f,u32 g,u32 h,u32 w39,u32 w34,u32 w26,u32 w25,u32 *cout) {
  u32 g353=((e>>6u)&1u)^((e>>11u)&1u);
  u32 g354=((e>>25u)&1u)^g353;
  u32 g355=((f>>0u)&1u)^((g>>0u)&1u);
  u32 g356=((e>>0u)&1u)&g355;
  u32 g357=((g>>0u)&1u)^g356;
  u32 g358=((a>>2u)&1u)^((a>>13u)&1u);
  u32 g359=((a>>22u)&1u)^g358;
  u32 g360=((b>>0u)&1u)^((c>>0u)&1u);
  u32 g361=((a>>0u)&1u)^((b>>0u)&1u);
  u32 g362=g360&g361;
  u32 g363=((b>>0u)&1u)^g362;
  u32 g364=((w39>>17u)&1u)^((w39>>19u)&1u);
  u32 g365=((w39>>10u)&1u)^g364;
  u32 g366=((w26>>7u)&1u)^((w26>>18u)&1u);
  u32 g367=((w26>>3u)&1u)^g366;
  u32 g368=((e>>7u)&1u)^((e>>12u)&1u);
  u32 g369=((e>>26u)&1u)^g368;
  u32 g370=((f>>1u)&1u)^((g>>1u)&1u);
  u32 g371=((e>>1u)&1u)&g370;
  u32 g372=((g>>1u)&1u)^g371;
  u32 g373=((a>>3u)&1u)^((a>>14u)&1u);
  u32 g374=((a>>23u)&1u)^g373;
  u32 g375=((b>>1u)&1u)^((c>>1u)&1u);
  u32 g376=((a>>1u)&1u)^((b>>1u)&1u);
  u32 g377=g375&g376;
  u32 g378=((b>>1u)&1u)^g377;
  u32 g379=((w39>>18u)&1u)^((w39>>20u)&1u);
  u32 g380=((w39>>11u)&1u)^g379;
  u32 g381=((w26>>8u)&1u)^((w26>>19u)&1u);
  u32 g382=((w26>>4u)&1u)^g381;
  u32 g383=((e>>8u)&1u)^((e>>13u)&1u);
  u32 g384=((e>>27u)&1u)^g383;
  u32 g385=((f>>2u)&1u)^((g>>2u)&1u);
  u32 g386=((e>>2u)&1u)&g385;
  u32 g387=((g>>2u)&1u)^g386;
  u32 g388=((a>>4u)&1u)^((a>>15u)&1u);
  u32 g389=((a>>24u)&1u)^g388;
  u32 g390=((b>>2u)&1u)^((c>>2u)&1u);
  u32 g391=((a>>2u)&1u)^((b>>2u)&1u);
  u32 g392=g390&g391;
  u32 g393=((b>>2u)&1u)^g392;
  u32 g394=((w39>>19u)&1u)^((w39>>21u)&1u);
  u32 g395=((w39>>12u)&1u)^g394;
  u32 g396=((w26>>9u)&1u)^((w26>>20u)&1u);
  u32 g397=((w26>>5u)&1u)^g396;
  u32 g398=((e>>9u)&1u)^((e>>14u)&1u);
  u32 g399=((e>>28u)&1u)^g398;
  u32 g400=((f>>3u)&1u)^((g>>3u)&1u);
  u32 g401=((e>>3u)&1u)&g400;
  u32 g402=((g>>3u)&1u)^g401;
  u32 g403=((a>>5u)&1u)^((a>>16u)&1u);
  u32 g404=((a>>25u)&1u)^g403;
  u32 g405=((b>>3u)&1u)^((c>>3u)&1u);
  u32 g406=((a>>3u)&1u)^((b>>3u)&1u);
  u32 g407=g405&g406;
  u32 g408=((b>>3u)&1u)^g407;
  u32 g409=((w39>>20u)&1u)^((w39>>22u)&1u);
  u32 g410=((w39>>13u)&1u)^g409;
  u32 g411=((w26>>10u)&1u)^((w26>>21u)&1u);
  u32 g412=((w26>>6u)&1u)^g411;
  u32 g413=((e>>10u)&1u)^((e>>15u)&1u);
  u32 g414=((e>>29u)&1u)^g413;
  u32 g415=((f>>4u)&1u)^((g>>4u)&1u);
  u32 g416=((e>>4u)&1u)&g415;
  u32 g417=((g>>4u)&1u)^g416;
  u32 g418=((a>>6u)&1u)^((a>>17u)&1u);
  u32 g419=((a>>26u)&1u)^g418;
  u32 g420=((b>>4u)&1u)^((c>>4u)&1u);
  u32 g421=((a>>4u)&1u)^((b>>4u)&1u);
  u32 g422=g420&g421;
  u32 g423=((b>>4u)&1u)^g422;
  u32 g424=((w39>>21u)&1u)^((w39>>23u)&1u);
  u32 g425=((w39>>14u)&1u)^g424;
  u32 g426=((w26>>11u)&1u)^((w26>>22u)&1u);
  u32 g427=((w26>>7u)&1u)^g426;
  u32 g428=((e>>11u)&1u)^((e>>16u)&1u);
  u32 g429=((e>>30u)&1u)^g428;
  u32 g430=((f>>5u)&1u)^((g>>5u)&1u);
  u32 g431=((e>>5u)&1u)&g430;
  u32 g432=((g>>5u)&1u)^g431;
  u32 g433=((a>>7u)&1u)^((a>>18u)&1u);
  u32 g434=((a>>27u)&1u)^g433;
  u32 g435=((b>>5u)&1u)^((c>>5u)&1u);
  u32 g436=((a>>5u)&1u)^((b>>5u)&1u);
  u32 g437=g435&g436;
  u32 g438=((b>>5u)&1u)^g437;
  u32 g439=((w39>>22u)&1u)^((w39>>24u)&1u);
  u32 g440=((w39>>15u)&1u)^g439;
  u32 g441=((w26>>12u)&1u)^((w26>>23u)&1u);
  u32 g442=((w26>>8u)&1u)^g441;
  u32 g443=((e>>12u)&1u)^((e>>17u)&1u);
  u32 g444=((e>>31u)&1u)^g443;
  u32 g445=((f>>6u)&1u)^((g>>6u)&1u);
  u32 g446=((e>>6u)&1u)&g445;
  u32 g447=((g>>6u)&1u)^g446;
  u32 g448=((a>>8u)&1u)^((a>>19u)&1u);
  u32 g449=((a>>28u)&1u)^g448;
  u32 g450=((b>>6u)&1u)^((c>>6u)&1u);
  u32 g451=((a>>6u)&1u)^((b>>6u)&1u);
  u32 g452=g450&g451;
  u32 g453=((b>>6u)&1u)^g452;
  u32 g454=((w39>>23u)&1u)^((w39>>25u)&1u);
  u32 g455=((w39>>16u)&1u)^g454;
  u32 g456=((w26>>13u)&1u)^((w26>>24u)&1u);
  u32 g457=((w26>>9u)&1u)^g456;
  u32 g458=((e>>13u)&1u)^((e>>18u)&1u);
  u32 g459=((e>>0u)&1u)^g458;
  u32 g460=((f>>7u)&1u)^((g>>7u)&1u);
  u32 g461=((e>>7u)&1u)&g460;
  u32 g462=((g>>7u)&1u)^g461;
  u32 g463=((a>>9u)&1u)^((a>>20u)&1u);
  u32 g464=((a>>29u)&1u)^g463;
  u32 g465=((b>>7u)&1u)^((c>>7u)&1u);
  u32 g466=((a>>7u)&1u)^((b>>7u)&1u);
  u32 g467=g465&g466;
  u32 g468=((b>>7u)&1u)^g467;
  u32 g469=((w39>>24u)&1u)^((w39>>26u)&1u);
  u32 g470=((w39>>17u)&1u)^g469;
  u32 g471=((w26>>14u)&1u)^((w26>>25u)&1u);
  u32 g472=((w26>>10u)&1u)^g471;
  u32 g473=((e>>14u)&1u)^((e>>19u)&1u);
  u32 g474=((e>>1u)&1u)^g473;
  u32 g475=((f>>8u)&1u)^((g>>8u)&1u);
  u32 g476=((e>>8u)&1u)&g475;
  u32 g477=((g>>8u)&1u)^g476;
  u32 g478=((a>>10u)&1u)^((a>>21u)&1u);
  u32 g479=((a>>30u)&1u)^g478;
  u32 g480=((b>>8u)&1u)^((c>>8u)&1u);
  u32 g481=((a>>8u)&1u)^((b>>8u)&1u);
  u32 g482=g480&g481;
  u32 g483=((b>>8u)&1u)^g482;
  u32 g484=((w39>>25u)&1u)^((w39>>27u)&1u);
  u32 g485=((w39>>18u)&1u)^g484;
  u32 g486=((w26>>15u)&1u)^((w26>>26u)&1u);
  u32 g487=((w26>>11u)&1u)^g486;
  u32 g488=((e>>15u)&1u)^((e>>20u)&1u);
  u32 g489=((e>>2u)&1u)^g488;
  u32 g490=((f>>9u)&1u)^((g>>9u)&1u);
  u32 g491=((e>>9u)&1u)&g490;
  u32 g492=((g>>9u)&1u)^g491;
  u32 g493=((a>>11u)&1u)^((a>>22u)&1u);
  u32 g494=((a>>31u)&1u)^g493;
  u32 g495=((b>>9u)&1u)^((c>>9u)&1u);
  u32 g496=((a>>9u)&1u)^((b>>9u)&1u);
  u32 g497=g495&g496;
  u32 g498=((b>>9u)&1u)^g497;
  u32 g499=((w39>>26u)&1u)^((w39>>28u)&1u);
  u32 g500=((w39>>19u)&1u)^g499;
  u32 g501=((w26>>16u)&1u)^((w26>>27u)&1u);
  u32 g502=((w26>>12u)&1u)^g501;
  u32 g503=((e>>16u)&1u)^((e>>21u)&1u);
  u32 g504=((e>>3u)&1u)^g503;
  u32 g505=((f>>10u)&1u)^((g>>10u)&1u);
  u32 g506=((e>>10u)&1u)&g505;
  u32 g507=((g>>10u)&1u)^g506;
  u32 g508=((a>>12u)&1u)^((a>>23u)&1u);
  u32 g509=((a>>0u)&1u)^g508;
  u32 g510=((b>>10u)&1u)^((c>>10u)&1u);
  u32 g511=((a>>10u)&1u)^((b>>10u)&1u);
  u32 g512=g510&g511;
  u32 g513=((b>>10u)&1u)^g512;
  u32 g514=((w39>>27u)&1u)^((w39>>29u)&1u);
  u32 g515=((w39>>20u)&1u)^g514;
  u32 g516=((w26>>17u)&1u)^((w26>>28u)&1u);
  u32 g517=((w26>>13u)&1u)^g516;
  u32 g518=((e>>17u)&1u)^((e>>22u)&1u);
  u32 g519=((e>>4u)&1u)^g518;
  u32 g520=((f>>11u)&1u)^((g>>11u)&1u);
  u32 g521=((e>>11u)&1u)&g520;
  u32 g522=((g>>11u)&1u)^g521;
  u32 g523=((a>>13u)&1u)^((a>>24u)&1u);
  u32 g524=((a>>1u)&1u)^g523;
  u32 g525=((b>>11u)&1u)^((c>>11u)&1u);
  u32 g526=((a>>11u)&1u)^((b>>11u)&1u);
  u32 g527=g525&g526;
  u32 g528=((b>>11u)&1u)^g527;
  u32 g529=((w39>>28u)&1u)^((w39>>30u)&1u);
  u32 g530=((w39>>21u)&1u)^g529;
  u32 g531=((w26>>18u)&1u)^((w26>>29u)&1u);
  u32 g532=((w26>>14u)&1u)^g531;
  u32 g533=((e>>18u)&1u)^((e>>23u)&1u);
  u32 g534=((e>>5u)&1u)^g533;
  u32 g535=((f>>12u)&1u)^((g>>12u)&1u);
  u32 g536=((e>>12u)&1u)&g535;
  u32 g537=((g>>12u)&1u)^g536;
  u32 g538=((a>>14u)&1u)^((a>>25u)&1u);
  u32 g539=((a>>2u)&1u)^g538;
  u32 g540=((b>>12u)&1u)^((c>>12u)&1u);
  u32 g541=((a>>12u)&1u)^((b>>12u)&1u);
  u32 g542=g540&g541;
  u32 g543=((b>>12u)&1u)^g542;
  u32 g544=((w39>>29u)&1u)^((w39>>31u)&1u);
  u32 g545=((w39>>22u)&1u)^g544;
  u32 g546=((w26>>19u)&1u)^((w26>>30u)&1u);
  u32 g547=((w26>>15u)&1u)^g546;
  u32 g548=((e>>19u)&1u)^((e>>24u)&1u);
  u32 g549=((e>>6u)&1u)^g548;
  u32 g550=((f>>13u)&1u)^((g>>13u)&1u);
  u32 g551=((e>>13u)&1u)&g550;
  u32 g552=((g>>13u)&1u)^g551;
  u32 g553=((a>>15u)&1u)^((a>>26u)&1u);
  u32 g554=((a>>3u)&1u)^g553;
  u32 g555=((b>>13u)&1u)^((c>>13u)&1u);
  u32 g556=((a>>13u)&1u)^((b>>13u)&1u);
  u32 g557=g555&g556;
  u32 g558=((b>>13u)&1u)^g557;
  u32 g559=((w39>>0u)&1u)^((w39>>30u)&1u);
  u32 g560=((w39>>23u)&1u)^g559;
  u32 g561=((w26>>20u)&1u)^((w26>>31u)&1u);
  u32 g562=((w26>>16u)&1u)^g561;
  u32 g563=((e>>20u)&1u)^((e>>25u)&1u);
  u32 g564=((e>>7u)&1u)^g563;
  u32 g565=((f>>14u)&1u)^((g>>14u)&1u);
  u32 g566=((e>>14u)&1u)&g565;
  u32 g567=((g>>14u)&1u)^g566;
  u32 g568=((a>>16u)&1u)^((a>>27u)&1u);
  u32 g569=((a>>4u)&1u)^g568;
  u32 g570=((b>>14u)&1u)^((c>>14u)&1u);
  u32 g571=((a>>14u)&1u)^((b>>14u)&1u);
  u32 g572=g570&g571;
  u32 g573=((b>>14u)&1u)^g572;
  u32 g574=((w39>>1u)&1u)^((w39>>31u)&1u);
  u32 g575=((w39>>24u)&1u)^g574;
  u32 g576=((w26>>0u)&1u)^((w26>>21u)&1u);
  u32 g577=((w26>>17u)&1u)^g576;
  u32 g578=((h>>0u)&1u)^g354;
  u32 g579=g357^g578;
  u32 g580=((h>>0u)&1u)&g354;
  u32 g581=g357&g578;
  u32 g582=g580|g581;
  u32 g583=g359^g363;
  u32 g584=g365^g583;
  u32 g585=g359&g363;
  u32 g586=g365&g583;
  u32 g587=g585|g586;
  u32 g588=((w34>>0u)&1u)^g367;
  u32 g589=((w25>>0u)&1u)^g588;
  u32 g590=((w34>>0u)&1u)&g367;
  u32 g591=((w25>>0u)&1u)&g588;
  u32 g592=g590|g591;
  u32 g593=g579^g584;
  u32 g594=g589^g593;
  u32 g595=g579&g584;
  u32 g596=g589&g593;
  u32 g597=g595|g596;
  u32 g598=((h>>1u)&1u)^g369;
  u32 g599=((h>>1u)&1u)|g369;
  u32 g600=g372^g374;
  u32 g601=g378^g600;
  u32 g602=g372&g374;
  u32 g603=g378&g600;
  u32 g604=g602|g603;
  u32 g605=((w34>>1u)&1u)^g380;
  u32 g606=g382^g605;
  u32 g607=((w34>>1u)&1u)&g380;
  u32 g608=g382&g605;
  u32 g609=g607|g608;
  u32 g610=((w25>>1u)&1u)^g582;
  u32 g611=g587^g610;
  u32 g612=((w25>>1u)&1u)&g582;
  u32 g613=g587&g610;
  u32 g614=g612|g613;
  u32 g615=g592^g597;
  u32 g616=(g598^1u)^g615;
  u32 g617=g592&g597;
  u32 g618=(g598^1u)&g615;
  u32 g619=g617|g618;
  u32 g620=g601^g606;
  u32 g621=g611^g620;
  u32 g622=g601&g606;
  u32 g623=g611&g620;
  u32 g624=g622|g623;
  u32 g625=g616^g621;
  u32 g626=g616&g621;
  u32 g627=((h>>2u)&1u)^g384;
  u32 g628=g387^g627;
  u32 g629=((h>>2u)&1u)&g384;
  u32 g630=g387&g627;
  u32 g631=g629|g630;
  u32 g632=g389^g393;
  u32 g633=g395^g632;
  u32 g634=g389&g393;
  u32 g635=g395&g632;
  u32 g636=g634|g635;
  u32 g637=((w34>>2u)&1u)^g397;
  u32 g638=((w25>>2u)&1u)^g637;
  u32 g639=((w34>>2u)&1u)&g397;
  u32 g640=((w25>>2u)&1u)&g637;
  u32 g641=g639|g640;
  u32 g642=g599^g604;
  u32 g643=g609^g642;
  u32 g644=g599&g604;
  u32 g645=g609&g642;
  u32 g646=g644|g645;
  u32 g647=g614^g619;
  u32 g648=g624^g647;
  u32 g649=g614&g619;
  u32 g650=g624&g647;
  u32 g651=g649|g650;
  u32 g652=g626^g628;
  u32 g653=g633^g652;
  u32 g654=g626&g628;
  u32 g655=g633&g652;
  u32 g656=g654|g655;
  u32 g657=g638^g643;
  u32 g658=g648^g657;
  u32 g659=g638&g643;
  u32 g660=g648&g657;
  u32 g661=g659|g660;
  u32 g662=g653^g658;
  u32 g663=g653&g658;
  u32 g664=((h>>3u)&1u)^g399;
  u32 g665=g402^g664;
  u32 g666=((h>>3u)&1u)&g399;
  u32 g667=g402&g664;
  u32 g668=g666|g667;
  u32 g669=g404^g408;
  u32 g670=g410^g669;
  u32 g671=g404&g408;
  u32 g672=g410&g669;
  u32 g673=g671|g672;
  u32 g674=((w34>>3u)&1u)^g412;
  u32 g675=((w25>>3u)&1u)^g674;
  u32 g676=((w34>>3u)&1u)&g412;
  u32 g677=((w25>>3u)&1u)&g674;
  u32 g678=g676|g677;
  u32 g679=g631^g636;
  u32 g680=g641^g679;
  u32 g681=g631&g636;
  u32 g682=g641&g679;
  u32 g683=g681|g682;
  u32 g684=g646^g651;
  u32 g685=g656^g684;
  u32 g686=g646&g651;
  u32 g687=g656&g684;
  u32 g688=g686|g687;
  u32 g689=g661^g663;
  u32 g690=g665^g689;
  u32 g691=g661&g663;
  u32 g692=g665&g689;
  u32 g693=g691|g692;
  u32 g694=g670^g675;
  u32 g695=g680^g694;
  u32 g696=g670&g675;
  u32 g697=g680&g694;
  u32 g698=g696|g697;
  u32 g699=g685^g690;
  u32 g700=g695^g699;
  u32 g701=g685&g690;
  u32 g702=g695&g699;
  u32 g703=g701|g702;
  u32 g704=((h>>4u)&1u)^g414;
  u32 g705=((h>>4u)&1u)|g414;
  u32 g706=g417^g419;
  u32 g707=g423^g706;
  u32 g708=g417&g419;
  u32 g709=g423&g706;
  u32 g710=g708|g709;
  u32 g711=((w34>>4u)&1u)^g425;
  u32 g712=g427^g711;
  u32 g713=((w34>>4u)&1u)&g425;
  u32 g714=g427&g711;
  u32 g715=g713|g714;
  u32 g716=((w25>>4u)&1u)^g668;
  u32 g717=g673^g716;
  u32 g718=((w25>>4u)&1u)&g668;
  u32 g719=g673&g716;
  u32 g720=g718|g719;
  u32 g721=g678^g683;
  u32 g722=g688^g721;
  u32 g723=g678&g683;
  u32 g724=g688&g721;
  u32 g725=g723|g724;
  u32 g726=g693^g698;
  u32 g727=g703^g726;
  u32 g728=g693&g698;
  u32 g729=g703&g726;
  u32 g730=g728|g729;
  u32 g731=(g704^1u)^g707;
  u32 g732=g712^g731;
  u32 g733=(g704^1u)&g707;
  u32 g734=g712&g731;
  u32 g735=g733|g734;
  u32 g736=g717^g722;
  u32 g737=g727^g736;
  u32 g738=g717&g722;
  u32 g739=g727&g736;
  u32 g740=g738|g739;
  u32 g741=g732^g737;
  u32 g742=g732&g737;
  u32 g743=((h>>5u)&1u)^g429;
  u32 g744=((h>>5u)&1u)|g429;
  u32 g745=g432^g434;
  u32 g746=g438^g745;
  u32 g747=g432&g434;
  u32 g748=g438&g745;
  u32 g749=g747|g748;
  u32 g750=((w34>>5u)&1u)^g440;
  u32 g751=g442^g750;
  u32 g752=((w34>>5u)&1u)&g440;
  u32 g753=g442&g750;
  u32 g754=g752|g753;
  u32 g755=((w25>>5u)&1u)^g705;
  u32 g756=g710^g755;
  u32 g757=((w25>>5u)&1u)&g705;
  u32 g758=g710&g755;
  u32 g759=g757|g758;
  u32 g760=g715^g720;
  u32 g761=g725^g760;
  u32 g762=g715&g720;
  u32 g763=g725&g760;
  u32 g764=g762|g763;
  u32 g765=g730^g735;
  u32 g766=g740^g765;
  u32 g767=g730&g735;
  u32 g768=g740&g765;
  u32 g769=g767|g768;
  u32 g770=g742^(g743^1u);
  u32 g771=g746^g770;
  u32 g772=g742&(g743^1u);
  u32 g773=g746&g770;
  u32 g774=g772|g773;
  u32 g775=g751^g756;
  u32 g776=g761^g775;
  u32 g777=g751&g756;
  u32 g778=g761&g775;
  u32 g779=g777|g778;
  u32 g780=g766^g771;
  u32 g781=g776^g780;
  u32 g782=g766&g771;
  u32 g783=g776&g780;
  u32 g784=g782|g783;
  u32 g785=((h>>6u)&1u)^g444;
  u32 g786=g447^g785;
  u32 g787=((h>>6u)&1u)&g444;
  u32 g788=g447&g785;
  u32 g789=g787|g788;
  u32 g790=g449^g453;
  u32 g791=g455^g790;
  u32 g792=g449&g453;
  u32 g793=g455&g790;
  u32 g794=g792|g793;
  u32 g795=((w34>>6u)&1u)^g457;
  u32 g796=((w25>>6u)&1u)^g795;
  u32 g797=((w34>>6u)&1u)&g457;
  u32 g798=((w25>>6u)&1u)&g795;
  u32 g799=g797|g798;
  u32 g800=g744^g749;
  u32 g801=g754^g800;
  u32 g802=g744&g749;
  u32 g803=g754&g800;
  u32 g804=g802|g803;
  u32 g805=g759^g764;
  u32 g806=g769^g805;
  u32 g807=g759&g764;
  u32 g808=g769&g805;
  u32 g809=g807|g808;
  u32 g810=g774^g779;
  u32 g811=g784^g810;
  u32 g812=g774&g779;
  u32 g813=g784&g810;
  u32 g814=g812|g813;
  u32 g815=g786^g791;
  u32 g816=g796^g815;
  u32 g817=g786&g791;
  u32 g818=g796&g815;
  u32 g819=g817|g818;
  u32 g820=g801^g806;
  u32 g821=g811^g820;
  u32 g822=g801&g806;
  u32 g823=g811&g820;
  u32 g824=g822|g823;
  u32 g825=g816^g821;
  u32 g826=g816&g821;
  u32 g827=((h>>7u)&1u)^g459;
  u32 g828=((h>>7u)&1u)|g459;
  u32 g829=g462^g464;
  u32 g830=g468^g829;
  u32 g831=g462&g464;
  u32 g832=g468&g829;
  u32 g833=g831|g832;
  u32 g834=((w34>>7u)&1u)^g470;
  u32 g835=g472^g834;
  u32 g836=((w34>>7u)&1u)&g470;
  u32 g837=g472&g834;
  u32 g838=g836|g837;
  u32 g839=((w25>>7u)&1u)^g789;
  u32 g840=g794^g839;
  u32 g841=((w25>>7u)&1u)&g789;
  u32 g842=g794&g839;
  u32 g843=g841|g842;
  u32 g844=g799^g804;
  u32 g845=g809^g844;
  u32 g846=g799&g804;
  u32 g847=g809&g844;
  u32 g848=g846|g847;
  u32 g849=g814^g819;
  u32 g850=g824^g849;
  u32 g851=g814&g819;
  u32 g852=g824&g849;
  u32 g853=g851|g852;
  u32 g854=g826^(g827^1u);
  u32 g855=g830^g854;
  u32 g856=g826&(g827^1u);
  u32 g857=g830&g854;
  u32 g858=g856|g857;
  u32 g859=g835^g840;
  u32 g860=g845^g859;
  u32 g861=g835&g840;
  u32 g862=g845&g859;
  u32 g863=g861|g862;
  u32 g864=g850^g855;
  u32 g865=g860^g864;
  u32 g866=g850&g855;
  u32 g867=g860&g864;
  u32 g868=g866|g867;
  u32 g869=((h>>8u)&1u)^g474;
  u32 g870=g477^g869;
  u32 g871=((h>>8u)&1u)&g474;
  u32 g872=g477&g869;
  u32 g873=g871|g872;
  u32 g874=g479^g483;
  u32 g875=g485^g874;
  u32 g876=g479&g483;
  u32 g877=g485&g874;
  u32 g878=g876|g877;
  u32 g879=((w34>>8u)&1u)^g487;
  u32 g880=((w25>>8u)&1u)^g879;
  u32 g881=((w34>>8u)&1u)&g487;
  u32 g882=((w25>>8u)&1u)&g879;
  u32 g883=g881|g882;
  u32 g884=g828^g833;
  u32 g885=g838^g884;
  u32 g886=g828&g833;
  u32 g887=g838&g884;
  u32 g888=g886|g887;
  u32 g889=g843^g848;
  u32 g890=g853^g889;
  u32 g891=g843&g848;
  u32 g892=g853&g889;
  u32 g893=g891|g892;
  u32 g894=g858^g863;
  u32 g895=g868^g894;
  u32 g896=g858&g863;
  u32 g897=g868&g894;
  u32 g898=g896|g897;
  u32 g899=g870^g875;
  u32 g900=g880^g899;
  u32 g901=g870&g875;
  u32 g902=g880&g899;
  u32 g903=g901|g902;
  u32 g904=g885^g890;
  u32 g905=g895^g904;
  u32 g906=g885&g890;
  u32 g907=g895&g904;
  u32 g908=g906|g907;
  u32 g909=g900^g905;
  u32 g910=g900&g905;
  u32 g911=((h>>9u)&1u)^g489;
  u32 g912=g492^g911;
  u32 g913=((h>>9u)&1u)&g489;
  u32 g914=g492&g911;
  u32 g915=g913|g914;
  u32 g916=g494^g498;
  u32 g917=g500^g916;
  u32 g918=g494&g498;
  u32 g919=g500&g916;
  u32 g920=g918|g919;
  u32 g921=((w34>>9u)&1u)^g502;
  u32 g922=((w25>>9u)&1u)^g921;
  u32 g923=((w34>>9u)&1u)&g502;
  u32 g924=((w25>>9u)&1u)&g921;
  u32 g925=g923|g924;
  u32 g926=g873^g878;
  u32 g927=g883^g926;
  u32 g928=g873&g878;
  u32 g929=g883&g926;
  u32 g930=g928|g929;
  u32 g931=g888^g893;
  u32 g932=g898^g931;
  u32 g933=g888&g893;
  u32 g934=g898&g931;
  u32 g935=g933|g934;
  u32 g936=g903^g908;
  u32 g937=g910^g936;
  u32 g938=g903&g908;
  u32 g939=g910&g936;
  u32 g940=g938|g939;
  u32 g941=g912^g917;
  u32 g942=g922^g941;
  u32 g943=g912&g917;
  u32 g944=g922&g941;
  u32 g945=g943|g944;
  u32 g946=g927^g932;
  u32 g947=g937^g946;
  u32 g948=g927&g932;
  u32 g949=g937&g946;
  u32 g950=g948|g949;
  u32 g951=g942^g947;
  u32 g952=g942&g947;
  u32 g953=((h>>10u)&1u)^g504;
  u32 g954=((h>>10u)&1u)|g504;
  u32 g955=g507^g509;
  u32 g956=g513^g955;
  u32 g957=g507&g509;
  u32 g958=g513&g955;
  u32 g959=g957|g958;
  u32 g960=((w34>>10u)&1u)^g515;
  u32 g961=g517^g960;
  u32 g962=((w34>>10u)&1u)&g515;
  u32 g963=g517&g960;
  u32 g964=g962|g963;
  u32 g965=((w25>>10u)&1u)^g915;
  u32 g966=g920^g965;
  u32 g967=((w25>>10u)&1u)&g915;
  u32 g968=g920&g965;
  u32 g969=g967|g968;
  u32 g970=g925^g930;
  u32 g971=g935^g970;
  u32 g972=g925&g930;
  u32 g973=g935&g970;
  u32 g974=g972|g973;
  u32 g975=g940^g945;
  u32 g976=g950^g975;
  u32 g977=g940&g945;
  u32 g978=g950&g975;
  u32 g979=g977|g978;
  u32 g980=g952^(g953^1u);
  u32 g981=g956^g980;
  u32 g982=g952&(g953^1u);
  u32 g983=g956&g980;
  u32 g984=g982|g983;
  u32 g985=g961^g966;
  u32 g986=g971^g985;
  u32 g987=g961&g966;
  u32 g988=g971&g985;
  u32 g989=g987|g988;
  u32 g990=g976^g981;
  u32 g991=g986^g990;
  u32 g992=g976&g981;
  u32 g993=g986&g990;
  u32 g994=g992|g993;
  u32 g995=((h>>11u)&1u)^g519;
  u32 g996=((h>>11u)&1u)|g519;
  u32 g997=g522^g524;
  u32 g998=g528^g997;
  u32 g999=g522&g524;
  u32 g1000=g528&g997;
  u32 g1001=g999|g1000;
  u32 g1002=((w34>>11u)&1u)^g530;
  u32 g1003=g532^g1002;
  u32 g1004=((w34>>11u)&1u)&g530;
  u32 g1005=g532&g1002;
  u32 g1006=g1004|g1005;
  u32 g1007=((w25>>11u)&1u)^g954;
  u32 g1008=g959^g1007;
  u32 g1009=((w25>>11u)&1u)&g954;
  u32 g1010=g959&g1007;
  u32 g1011=g1009|g1010;
  u32 g1012=g964^g969;
  u32 g1013=g974^g1012;
  u32 g1014=g964&g969;
  u32 g1015=g974&g1012;
  u32 g1016=g1014|g1015;
  u32 g1017=g979^g984;
  u32 g1018=g989^g1017;
  u32 g1019=g979&g984;
  u32 g1020=g989&g1017;
  u32 g1021=g1019|g1020;
  u32 g1022=g994^(g995^1u);
  u32 g1023=g998^g1022;
  u32 g1024=g994&(g995^1u);
  u32 g1025=g998&g1022;
  u32 g1026=g1024|g1025;
  u32 g1027=g1003^g1008;
  u32 g1028=g1013^g1027;
  u32 g1029=g1003&g1008;
  u32 g1030=g1013&g1027;
  u32 g1031=g1029|g1030;
  u32 g1032=g1018^g1023;
  u32 g1033=g1028^g1032;
  u32 g1034=g1018&g1023;
  u32 g1035=g1028&g1032;
  u32 g1036=g1034|g1035;
  u32 g1037=((h>>12u)&1u)^g534;
  u32 g1038=g537^g1037;
  u32 g1039=((h>>12u)&1u)&g534;
  u32 g1040=g537&g1037;
  u32 g1041=g1039|g1040;
  u32 g1042=g539^g543;
  u32 g1043=g545^g1042;
  u32 g1044=g539&g543;
  u32 g1045=g545&g1042;
  u32 g1046=g1044|g1045;
  u32 g1047=((w34>>12u)&1u)^g547;
  u32 g1048=((w25>>12u)&1u)^g1047;
  u32 g1049=((w34>>12u)&1u)&g547;
  u32 g1050=((w25>>12u)&1u)&g1047;
  u32 g1051=g1049|g1050;
  u32 g1052=g996^g1001;
  u32 g1053=g1006^g1052;
  u32 g1054=g996&g1001;
  u32 g1055=g1006&g1052;
  u32 g1056=g1054|g1055;
  u32 g1057=g1011^g1016;
  u32 g1058=g1021^g1057;
  u32 g1059=g1011&g1016;
  u32 g1060=g1021&g1057;
  u32 g1061=g1059|g1060;
  u32 g1062=g1026^g1031;
  u32 g1063=g1036^g1062;
  u32 g1064=g1026&g1031;
  u32 g1065=g1036&g1062;
  u32 g1066=g1064|g1065;
  u32 g1067=g1038^g1043;
  u32 g1068=g1048^g1067;
  u32 g1069=g1038&g1043;
  u32 g1070=g1048&g1067;
  u32 g1071=g1069|g1070;
  u32 g1072=g1053^g1058;
  u32 g1073=g1063^g1072;
  u32 g1074=g1053&g1058;
  u32 g1075=g1063&g1072;
  u32 g1076=g1074|g1075;
  u32 g1077=g1068^g1073;
  u32 g1078=g1068&g1073;
  u32 g1079=((h>>13u)&1u)^g549;
  u32 g1080=g552^g1079;
  u32 g1081=((h>>13u)&1u)&g549;
  u32 g1082=g552&g1079;
  u32 g1083=g1081|g1082;
  u32 g1084=g554^g558;
  u32 g1085=g560^g1084;
  u32 g1086=g554&g558;
  u32 g1087=g560&g1084;
  u32 g1088=g1086|g1087;
  u32 g1089=((w34>>13u)&1u)^g562;
  u32 g1090=((w25>>13u)&1u)^g1089;
  u32 g1091=((w34>>13u)&1u)&g562;
  u32 g1092=((w25>>13u)&1u)&g1089;
  u32 g1093=g1091|g1092;
  u32 g1094=g1041^g1046;
  u32 g1095=g1051^g1094;
  u32 g1096=g1041&g1046;
  u32 g1097=g1051&g1094;
  u32 g1098=g1096|g1097;
  u32 g1099=g1056^g1061;
  u32 g1100=g1066^g1099;
  u32 g1101=g1056&g1061;
  u32 g1102=g1066&g1099;
  u32 g1103=g1101|g1102;
  u32 g1104=g1071^g1076;
  u32 g1105=g1078^g1104;
  u32 g1106=g1071&g1076;
  u32 g1107=g1078&g1104;
  u32 g1108=g1106|g1107;
  u32 g1109=g1080^g1085;
  u32 g1110=g1090^g1109;
  u32 g1111=g1080&g1085;
  u32 g1112=g1090&g1109;
  u32 g1113=g1111|g1112;
  u32 g1114=g1095^g1100;
  u32 g1115=g1105^g1114;
  u32 g1116=g1095&g1100;
  u32 g1117=g1105&g1114;
  u32 g1118=g1116|g1117;
  u32 g1119=g1110^g1115;
  u32 g1120=g1110&g1115;
  u32 g1121=((h>>14u)&1u)^g564;
  u32 g1122=((h>>14u)&1u)|g564;
  u32 g1123=g567^g569;
  u32 g1124=g573^g1123;
  u32 g1125=g567&g569;
  u32 g1126=g573&g1123;
  u32 g1127=g1125|g1126;
  u32 g1128=((w34>>14u)&1u)^g575;
  u32 g1129=g577^g1128;
  u32 g1130=((w34>>14u)&1u)&g575;
  u32 g1131=g577&g1128;
  u32 g1132=g1130|g1131;
  u32 g1133=((w25>>14u)&1u)^g1083;
  u32 g1134=g1088^g1133;
  u32 g1135=((w25>>14u)&1u)&g1083;
  u32 g1136=g1088&g1133;
  u32 g1137=g1135|g1136;
  u32 g1138=g1093^g1098;
  u32 g1139=g1103^g1138;
  u32 g1140=g1093&g1098;
  u32 g1141=g1103&g1138;
  u32 g1142=g1140|g1141;
  u32 g1143=g1108^g1113;
  u32 g1144=g1118^g1143;
  u32 g1145=g1108&g1113;
  u32 g1146=g1118&g1143;
  u32 g1147=g1145|g1146;
  u32 g1148=g1120^(g1121^1u);
  u32 g1149=g1124^g1148;
  u32 g1150=g1120&(g1121^1u);
  u32 g1151=g1124&g1148;
  u32 g1152=g1150|g1151;
  u32 g1153=g1129^g1134;
  u32 g1154=g1139^g1153;
  u32 g1155=g1129&g1134;
  u32 g1156=g1139&g1153;
  u32 g1157=g1155|g1156;
  u32 g1158=g1144^g1149;
  u32 g1159=g1154^g1158;
  u32 g1160=g1144&g1149;
  u32 g1161=g1154&g1158;
  u32 g1162=g1160|g1161;
  u32 g1163=g1122^g1127;
  u32 g1164=g1132^g1163;
  u32 g1165=g1122&g1127;
  u32 g1166=g1132&g1163;
  u32 g1167=g1165|g1166;
  u32 g1168=g1137^g1142;
  u32 g1169=g1147^g1168;
  u32 g1170=g1137&g1142;
  u32 g1171=g1147&g1168;
  u32 g1172=g1170|g1171;
  u32 g1173=g1152^g1157;
  u32 g1174=g1162^g1173;
  u32 g1175=g1152&g1157;
  u32 g1176=g1162&g1173;
  u32 g1177=g1175|g1176;
  u32 g1178=g1164^g1169;
  u32 g1179=g1174^g1178;
  u32 g1180=g1164&g1169;
  u32 g1181=g1174&g1178;
  u32 g1182=g1180|g1181;
  u32 g1183=g1167^g1172;
  u32 g1184=g1177^g1183;
  u32 g1185=g1167&g1172;
  u32 g1186=g1177&g1183;
  u32 g1187=g1185|g1186;
  u32 g1188=g1182^g1184;
  u32 g1189=g1182&g1184;
  u32 g1190=g1187^g1189;
  u32 g1191=g1187&g1189;
  u32 s=((g594)<<0u)|((g625)<<1u)|((g662)<<2u)|((g700)<<3u)|((g741)<<4u)|((g781)<<5u)|((g825)<<6u)|((g865)<<7u)|((g909)<<8u)|((g951)<<9u)|((g991)<<10u)|((g1033)<<11u)|((g1077)<<12u)|((g1119)<<13u)|((g1159)<<14u);
  *cout=((g1179)<<0u)|((g1188)<<1u)|((g1190)<<2u)|((g1191)<<3u);
  return s;
}
/* Exact lowered 2-input DAG [15..20]: 342 gates exact */
ALWAYS_INLINE u32 r42_v10_r41_s15_21(u32 a,u32 b,u32 c,u32 e,u32 f,u32 g,u32 h,u32 w39,u32 w34,u32 w26,u32 w25,u32 cin,u32 *cout) {
  u32 g357=((e>>21u)&1u)^((e>>26u)&1u);
  u32 g358=((e>>8u)&1u)^g357;
  u32 g359=((f>>15u)&1u)^((g>>15u)&1u);
  u32 g360=((e>>15u)&1u)&g359;
  u32 g361=((g>>15u)&1u)^g360;
  u32 g362=((a>>17u)&1u)^((a>>28u)&1u);
  u32 g363=((a>>5u)&1u)^g362;
  u32 g364=((b>>15u)&1u)^((c>>15u)&1u);
  u32 g365=((a>>15u)&1u)^((b>>15u)&1u);
  u32 g366=g364&g365;
  u32 g367=((b>>15u)&1u)^g366;
  u32 g368=((w39>>0u)&1u)^((w39>>2u)&1u);
  u32 g369=((w39>>25u)&1u)^g368;
  u32 g370=((w26>>1u)&1u)^((w26>>22u)&1u);
  u32 g371=((w26>>18u)&1u)^g370;
  u32 g372=((e>>22u)&1u)^((e>>27u)&1u);
  u32 g373=((e>>9u)&1u)^g372;
  u32 g374=((f>>16u)&1u)^((g>>16u)&1u);
  u32 g375=((e>>16u)&1u)&g374;
  u32 g376=((g>>16u)&1u)^g375;
  u32 g377=((a>>18u)&1u)^((a>>29u)&1u);
  u32 g378=((a>>6u)&1u)^g377;
  u32 g379=((b>>16u)&1u)^((c>>16u)&1u);
  u32 g380=((a>>16u)&1u)^((b>>16u)&1u);
  u32 g381=g379&g380;
  u32 g382=((b>>16u)&1u)^g381;
  u32 g383=((w39>>1u)&1u)^((w39>>3u)&1u);
  u32 g384=((w39>>26u)&1u)^g383;
  u32 g385=((w26>>2u)&1u)^((w26>>23u)&1u);
  u32 g386=((w26>>19u)&1u)^g385;
  u32 g387=((e>>23u)&1u)^((e>>28u)&1u);
  u32 g388=((e>>10u)&1u)^g387;
  u32 g389=((f>>17u)&1u)^((g>>17u)&1u);
  u32 g390=((e>>17u)&1u)&g389;
  u32 g391=((g>>17u)&1u)^g390;
  u32 g392=((a>>19u)&1u)^((a>>30u)&1u);
  u32 g393=((a>>7u)&1u)^g392;
  u32 g394=((b>>17u)&1u)^((c>>17u)&1u);
  u32 g395=((a>>17u)&1u)^((b>>17u)&1u);
  u32 g396=g394&g395;
  u32 g397=((b>>17u)&1u)^g396;
  u32 g398=((w39>>2u)&1u)^((w39>>4u)&1u);
  u32 g399=((w39>>27u)&1u)^g398;
  u32 g400=((w26>>3u)&1u)^((w26>>24u)&1u);
  u32 g401=((w26>>20u)&1u)^g400;
  u32 g402=((e>>24u)&1u)^((e>>29u)&1u);
  u32 g403=((e>>11u)&1u)^g402;
  u32 g404=((f>>18u)&1u)^((g>>18u)&1u);
  u32 g405=((e>>18u)&1u)&g404;
  u32 g406=((g>>18u)&1u)^g405;
  u32 g407=((a>>20u)&1u)^((a>>31u)&1u);
  u32 g408=((a>>8u)&1u)^g407;
  u32 g409=((b>>18u)&1u)^((c>>18u)&1u);
  u32 g410=((a>>18u)&1u)^((b>>18u)&1u);
  u32 g411=g409&g410;
  u32 g412=((b>>18u)&1u)^g411;
  u32 g413=((w39>>3u)&1u)^((w39>>5u)&1u);
  u32 g414=((w39>>28u)&1u)^g413;
  u32 g415=((w26>>4u)&1u)^((w26>>25u)&1u);
  u32 g416=((w26>>21u)&1u)^g415;
  u32 g417=((e>>25u)&1u)^((e>>30u)&1u);
  u32 g418=((e>>12u)&1u)^g417;
  u32 g419=((f>>19u)&1u)^((g>>19u)&1u);
  u32 g420=((e>>19u)&1u)&g419;
  u32 g421=((g>>19u)&1u)^g420;
  u32 g422=((a>>0u)&1u)^((a>>21u)&1u);
  u32 g423=((a>>9u)&1u)^g422;
  u32 g424=((b>>19u)&1u)^((c>>19u)&1u);
  u32 g425=((a>>19u)&1u)^((b>>19u)&1u);
  u32 g426=g424&g425;
  u32 g427=((b>>19u)&1u)^g426;
  u32 g428=((w39>>4u)&1u)^((w39>>6u)&1u);
  u32 g429=((w39>>29u)&1u)^g428;
  u32 g430=((w26>>5u)&1u)^((w26>>26u)&1u);
  u32 g431=((w26>>22u)&1u)^g430;
  u32 g432=((e>>26u)&1u)^((e>>31u)&1u);
  u32 g433=((e>>13u)&1u)^g432;
  u32 g434=((f>>20u)&1u)^((g>>20u)&1u);
  u32 g435=((e>>20u)&1u)&g434;
  u32 g436=((g>>20u)&1u)^g435;
  u32 g437=((a>>1u)&1u)^((a>>22u)&1u);
  u32 g438=((a>>10u)&1u)^g437;
  u32 g439=((b>>20u)&1u)^((c>>20u)&1u);
  u32 g440=((a>>20u)&1u)^((b>>20u)&1u);
  u32 g441=g439&g440;
  u32 g442=((b>>20u)&1u)^g441;
  u32 g443=((w39>>5u)&1u)^((w39>>7u)&1u);
  u32 g444=((w39>>30u)&1u)^g443;
  u32 g445=((w26>>6u)&1u)^((w26>>27u)&1u);
  u32 g446=((w26>>23u)&1u)^g445;
  u32 g447=((h>>15u)&1u)^g358;
  u32 g448=g361^g447;
  u32 g449=((h>>15u)&1u)&g358;
  u32 g450=g361&g447;
  u32 g451=g449|g450;
  u32 g452=g363^g367;
  u32 g453=g369^g452;
  u32 g454=g363&g367;
  u32 g455=g369&g452;
  u32 g456=g454|g455;
  u32 g457=((w34>>15u)&1u)^g371;
  u32 g458=((w25>>15u)&1u)^g457;
  u32 g459=((w34>>15u)&1u)&g371;
  u32 g460=((w25>>15u)&1u)&g457;
  u32 g461=g459|g460;
  u32 g462=((cin>>0u)&1u)^g448;
  u32 g463=g453^g462;
  u32 g464=((cin>>0u)&1u)&g448;
  u32 g465=g453&g462;
  u32 g466=g464|g465;
  u32 g467=g458^g463;
  u32 g468=g458&g463;
  u32 g469=((h>>16u)&1u)^g373;
  u32 g470=g376^g469;
  u32 g471=((h>>16u)&1u)&g373;
  u32 g472=g376&g469;
  u32 g473=g471|g472;
  u32 g474=g378^g382;
  u32 g475=g384^g474;
  u32 g476=g378&g382;
  u32 g477=g384&g474;
  u32 g478=g476|g477;
  u32 g479=((w34>>16u)&1u)^g386;
  u32 g480=((w25>>16u)&1u)^g479;
  u32 g481=((w34>>16u)&1u)&g386;
  u32 g482=((w25>>16u)&1u)&g479;
  u32 g483=g481|g482;
  u32 g484=((cin>>1u)&1u)^g451;
  u32 g485=g456^g484;
  u32 g486=((cin>>1u)&1u)&g451;
  u32 g487=g456&g484;
  u32 g488=g486|g487;
  u32 g489=g461^g466;
  u32 g490=g468^g489;
  u32 g491=g461&g466;
  u32 g492=g468&g489;
  u32 g493=g491|g492;
  u32 g494=g470^g475;
  u32 g495=g480^g494;
  u32 g496=g470&g475;
  u32 g497=g480&g494;
  u32 g498=g496|g497;
  u32 g499=g485^g490;
  u32 g500=g495^g499;
  u32 g501=g485&g490;
  u32 g502=g495&g499;
  u32 g503=g501|g502;
  u32 g504=((h>>17u)&1u)^g388;
  u32 g505=g391^g504;
  u32 g506=((h>>17u)&1u)&g388;
  u32 g507=g391&g504;
  u32 g508=g506|g507;
  u32 g509=g393^g397;
  u32 g510=g399^g509;
  u32 g511=g393&g397;
  u32 g512=g399&g509;
  u32 g513=g511|g512;
  u32 g514=((w34>>17u)&1u)^g401;
  u32 g515=((w25>>17u)&1u)^g514;
  u32 g516=((w34>>17u)&1u)&g401;
  u32 g517=((w25>>17u)&1u)&g514;
  u32 g518=g516|g517;
  u32 g519=((cin>>2u)&1u)^g473;
  u32 g520=g478^g519;
  u32 g521=((cin>>2u)&1u)&g473;
  u32 g522=g478&g519;
  u32 g523=g521|g522;
  u32 g524=g483^g488;
  u32 g525=g493^g524;
  u32 g526=g483&g488;
  u32 g527=g493&g524;
  u32 g528=g526|g527;
  u32 g529=g498^g503;
  u32 g530=g505^g529;
  u32 g531=g498&g503;
  u32 g532=g505&g529;
  u32 g533=g531|g532;
  u32 g534=g510^g515;
  u32 g535=g520^g534;
  u32 g536=g510&g515;
  u32 g537=g520&g534;
  u32 g538=g536|g537;
  u32 g539=g525^g530;
  u32 g540=g535^g539;
  u32 g541=g525&g530;
  u32 g542=g535&g539;
  u32 g543=g541|g542;
  u32 g544=((h>>18u)&1u)^g403;
  u32 g545=((h>>18u)&1u)|g403;
  u32 g546=g406^g408;
  u32 g547=g412^g546;
  u32 g548=g406&g408;
  u32 g549=g412&g546;
  u32 g550=g548|g549;
  u32 g551=((w34>>18u)&1u)^g414;
  u32 g552=g416^g551;
  u32 g553=((w34>>18u)&1u)&g414;
  u32 g554=g416&g551;
  u32 g555=g553|g554;
  u32 g556=((w25>>18u)&1u)^((cin>>3u)&1u);
  u32 g557=g508^g556;
  u32 g558=((w25>>18u)&1u)&((cin>>3u)&1u);
  u32 g559=g508&g556;
  u32 g560=g558|g559;
  u32 g561=g513^g518;
  u32 g562=g523^g561;
  u32 g563=g513&g518;
  u32 g564=g523&g561;
  u32 g565=g563|g564;
  u32 g566=g528^g533;
  u32 g567=g538^g566;
  u32 g568=g528&g533;
  u32 g569=g538&g566;
  u32 g570=g568|g569;
  u32 g571=g543^(g544^1u);
  u32 g572=g547^g571;
  u32 g573=g543&(g544^1u);
  u32 g574=g547&g571;
  u32 g575=g573|g574;
  u32 g576=g552^g557;
  u32 g577=g562^g576;
  u32 g578=g552&g557;
  u32 g579=g562&g576;
  u32 g580=g578|g579;
  u32 g581=g567^g572;
  u32 g582=g577^g581;
  u32 g583=g567&g572;
  u32 g584=g577&g581;
  u32 g585=g583|g584;
  u32 g586=((h>>19u)&1u)^g418;
  u32 g587=g421^g586;
  u32 g588=((h>>19u)&1u)&g418;
  u32 g589=g421&g586;
  u32 g590=g588|g589;
  u32 g591=g423^g427;
  u32 g592=g429^g591;
  u32 g593=g423&g427;
  u32 g594=g429&g591;
  u32 g595=g593|g594;
  u32 g596=((w34>>19u)&1u)^g431;
  u32 g597=((w25>>19u)&1u)^g596;
  u32 g598=((w34>>19u)&1u)&g431;
  u32 g599=((w25>>19u)&1u)&g596;
  u32 g600=g598|g599;
  u32 g601=g545^g550;
  u32 g602=g555^g601;
  u32 g603=g545&g550;
  u32 g604=g555&g601;
  u32 g605=g603|g604;
  u32 g606=g560^g565;
  u32 g607=g570^g606;
  u32 g608=g560&g565;
  u32 g609=g570&g606;
  u32 g610=g608|g609;
  u32 g611=g575^g580;
  u32 g612=g585^g611;
  u32 g613=g575&g580;
  u32 g614=g585&g611;
  u32 g615=g613|g614;
  u32 g616=g587^g592;
  u32 g617=g597^g616;
  u32 g618=g587&g592;
  u32 g619=g597&g616;
  u32 g620=g618|g619;
  u32 g621=g602^g607;
  u32 g622=g612^g621;
  u32 g623=g602&g607;
  u32 g624=g612&g621;
  u32 g625=g623|g624;
  u32 g626=g617^g622;
  u32 g627=g617&g622;
  u32 g628=((h>>20u)&1u)^g433;
  u32 g629=g436^g628;
  u32 g630=((h>>20u)&1u)&g433;
  u32 g631=g436&g628;
  u32 g632=g630|g631;
  u32 g633=g438^g442;
  u32 g634=g444^g633;
  u32 g635=g438&g442;
  u32 g636=g444&g633;
  u32 g637=g635|g636;
  u32 g638=((w34>>20u)&1u)^g446;
  u32 g639=((w25>>20u)&1u)^g638;
  u32 g640=((w34>>20u)&1u)&g446;
  u32 g641=((w25>>20u)&1u)&g638;
  u32 g642=g640|g641;
  u32 g643=g590^g595;
  u32 g644=g600^g643;
  u32 g645=g590&g595;
  u32 g646=g600&g643;
  u32 g647=g645|g646;
  u32 g648=g605^g610;
  u32 g649=g615^g648;
  u32 g650=g605&g610;
  u32 g651=g615&g648;
  u32 g652=g650|g651;
  u32 g653=g620^g625;
  u32 g654=g627^g653;
  u32 g655=g620&g625;
  u32 g656=g627&g653;
  u32 g657=g655|g656;
  u32 g658=g629^g634;
  u32 g659=g639^g658;
  u32 g660=g629&g634;
  u32 g661=g639&g658;
  u32 g662=g660|g661;
  u32 g663=g644^g649;
  u32 g664=g654^g663;
  u32 g665=g644&g649;
  u32 g666=g654&g663;
  u32 g667=g665|g666;
  u32 g668=g659^g664;
  u32 g669=g659&g664;
  u32 g670=g632^g637;
  u32 g671=g642^g670;
  u32 g672=g632&g637;
  u32 g673=g642&g670;
  u32 g674=g672|g673;
  u32 g675=g647^g652;
  u32 g676=g657^g675;
  u32 g677=g647&g652;
  u32 g678=g657&g675;
  u32 g679=g677|g678;
  u32 g680=g662^g667;
  u32 g681=g669^g680;
  u32 g682=g662&g667;
  u32 g683=g669&g680;
  u32 g684=g682|g683;
  u32 g685=g671^g676;
  u32 g686=g681^g685;
  u32 g687=g671&g676;
  u32 g688=g681&g685;
  u32 g689=g687|g688;
  u32 g690=g674^g679;
  u32 g691=g684^g690;
  u32 g692=g674&g679;
  u32 g693=g684&g690;
  u32 g694=g692|g693;
  u32 g695=g689^g691;
  u32 g696=g689&g691;
  u32 g697=g694^g696;
  u32 g698=g694&g696;
  u32 s=((g467)<<15u)|((g500)<<16u)|((g540)<<17u)|((g582)<<18u)|((g626)<<19u)|((g668)<<20u);
  *cout=((g686)<<0u)|((g695)<<1u)|((g697)<<2u)|((g698)<<3u);
  return s;
}
/* Exact lowered 2-input DAG [21..24]: 225 gates exact */
ALWAYS_INLINE u32 r42_v10_r41_s21_25(u32 a,u32 b,u32 c,u32 e,u32 f,u32 g,u32 h,u32 w39,u32 w34,u32 w26,u32 w25,u32 cin,u32 *cout) {
  u32 g357=((e>>0u)&1u)^((e>>27u)&1u);
  u32 g358=((e>>14u)&1u)^g357;
  u32 g359=((f>>21u)&1u)^((g>>21u)&1u);
  u32 g360=((e>>21u)&1u)&g359;
  u32 g361=((g>>21u)&1u)^g360;
  u32 g362=((a>>2u)&1u)^((a>>23u)&1u);
  u32 g363=((a>>11u)&1u)^g362;
  u32 g364=((b>>21u)&1u)^((c>>21u)&1u);
  u32 g365=((a>>21u)&1u)^((b>>21u)&1u);
  u32 g366=g364&g365;
  u32 g367=((b>>21u)&1u)^g366;
  u32 g368=((w39>>6u)&1u)^((w39>>8u)&1u);
  u32 g369=((w39>>31u)&1u)^g368;
  u32 g370=((w26>>7u)&1u)^((w26>>28u)&1u);
  u32 g371=((w26>>24u)&1u)^g370;
  u32 g372=((e>>1u)&1u)^((e>>28u)&1u);
  u32 g373=((e>>15u)&1u)^g372;
  u32 g374=((f>>22u)&1u)^((g>>22u)&1u);
  u32 g375=((e>>22u)&1u)&g374;
  u32 g376=((g>>22u)&1u)^g375;
  u32 g377=((a>>3u)&1u)^((a>>24u)&1u);
  u32 g378=((a>>12u)&1u)^g377;
  u32 g379=((b>>22u)&1u)^((c>>22u)&1u);
  u32 g380=((a>>22u)&1u)^((b>>22u)&1u);
  u32 g381=g379&g380;
  u32 g382=((b>>22u)&1u)^g381;
  u32 g383=((w39>>7u)&1u)^((w39>>9u)&1u);
  u32 g384=((w26>>8u)&1u)^((w26>>29u)&1u);
  u32 g385=((w26>>25u)&1u)^g384;
  u32 g386=((e>>2u)&1u)^((e>>29u)&1u);
  u32 g387=((e>>16u)&1u)^g386;
  u32 g388=((f>>23u)&1u)^((g>>23u)&1u);
  u32 g389=((e>>23u)&1u)&g388;
  u32 g390=((g>>23u)&1u)^g389;
  u32 g391=((a>>4u)&1u)^((a>>25u)&1u);
  u32 g392=((a>>13u)&1u)^g391;
  u32 g393=((b>>23u)&1u)^((c>>23u)&1u);
  u32 g394=((a>>23u)&1u)^((b>>23u)&1u);
  u32 g395=g393&g394;
  u32 g396=((b>>23u)&1u)^g395;
  u32 g397=((w39>>8u)&1u)^((w39>>10u)&1u);
  u32 g398=((w26>>9u)&1u)^((w26>>30u)&1u);
  u32 g399=((w26>>26u)&1u)^g398;
  u32 g400=((e>>3u)&1u)^((e>>30u)&1u);
  u32 g401=((e>>17u)&1u)^g400;
  u32 g402=((f>>24u)&1u)^((g>>24u)&1u);
  u32 g403=((e>>24u)&1u)&g402;
  u32 g404=((g>>24u)&1u)^g403;
  u32 g405=((a>>5u)&1u)^((a>>26u)&1u);
  u32 g406=((a>>14u)&1u)^g405;
  u32 g407=((b>>24u)&1u)^((c>>24u)&1u);
  u32 g408=((a>>24u)&1u)^((b>>24u)&1u);
  u32 g409=g407&g408;
  u32 g410=((b>>24u)&1u)^g409;
  u32 g411=((w39>>9u)&1u)^((w39>>11u)&1u);
  u32 g412=((w26>>10u)&1u)^((w26>>31u)&1u);
  u32 g413=((w26>>27u)&1u)^g412;
  u32 g414=((h>>21u)&1u)^g358;
  u32 g415=((h>>21u)&1u)|g358;
  u32 g416=g361^g363;
  u32 g417=g367^g416;
  u32 g418=g361&g363;
  u32 g419=g367&g416;
  u32 g420=g418|g419;
  u32 g421=((w34>>21u)&1u)^g369;
  u32 g422=g371^g421;
  u32 g423=((w34>>21u)&1u)&g369;
  u32 g424=g371&g421;
  u32 g425=g423|g424;
  u32 g426=((w25>>21u)&1u)^((cin>>0u)&1u);
  u32 g427=(g414^1u)^g426;
  u32 g428=((w25>>21u)&1u)&((cin>>0u)&1u);
  u32 g429=(g414^1u)&g426;
  u32 g430=g428|g429;
  u32 g431=g417^g422;
  u32 g432=g427^g431;
  u32 g433=g417&g422;
  u32 g434=g427&g431;
  u32 g435=g433|g434;
  u32 g436=((h>>22u)&1u)^g373;
  u32 g437=g376^g436;
  u32 g438=((h>>22u)&1u)&g373;
  u32 g439=g376&g436;
  u32 g440=g438|g439;
  u32 g441=g378^g382;
  u32 g442=g383^g441;
  u32 g443=g378&g382;
  u32 g444=g383&g441;
  u32 g445=g443|g444;
  u32 g446=((w34>>22u)&1u)^g385;
  u32 g447=((w25>>22u)&1u)^g446;
  u32 g448=((w34>>22u)&1u)&g385;
  u32 g449=((w25>>22u)&1u)&g446;
  u32 g450=g448|g449;
  u32 g451=((cin>>1u)&1u)^g415;
  u32 g452=g420^g451;
  u32 g453=((cin>>1u)&1u)&g415;
  u32 g454=g420&g451;
  u32 g455=g453|g454;
  u32 g456=g425^g430;
  u32 g457=g435^g456;
  u32 g458=g425&g430;
  u32 g459=g435&g456;
  u32 g460=g458|g459;
  u32 g461=g437^g442;
  u32 g462=g447^g461;
  u32 g463=g437&g442;
  u32 g464=g447&g461;
  u32 g465=g463|g464;
  u32 g466=g452^g457;
  u32 g467=g462^g466;
  u32 g468=g452&g457;
  u32 g469=g462&g466;
  u32 g470=g468|g469;
  u32 g471=((h>>23u)&1u)^g387;
  u32 g472=g390^g471;
  u32 g473=((h>>23u)&1u)&g387;
  u32 g474=g390&g471;
  u32 g475=g473|g474;
  u32 g476=g392^g396;
  u32 g477=g397^g476;
  u32 g478=g392&g396;
  u32 g479=g397&g476;
  u32 g480=g478|g479;
  u32 g481=((w34>>23u)&1u)^g399;
  u32 g482=((w25>>23u)&1u)^g481;
  u32 g483=((w34>>23u)&1u)&g399;
  u32 g484=((w25>>23u)&1u)&g481;
  u32 g485=g483|g484;
  u32 g486=((cin>>2u)&1u)^g440;
  u32 g487=g445^g486;
  u32 g488=((cin>>2u)&1u)&g440;
  u32 g489=g445&g486;
  u32 g490=g488|g489;
  u32 g491=g450^g455;
  u32 g492=g460^g491;
  u32 g493=g450&g455;
  u32 g494=g460&g491;
  u32 g495=g493|g494;
  u32 g496=g465^g470;
  u32 g497=g472^g496;
  u32 g498=g465&g470;
  u32 g499=g472&g496;
  u32 g500=g498|g499;
  u32 g501=g477^g482;
  u32 g502=g487^g501;
  u32 g503=g477&g482;
  u32 g504=g487&g501;
  u32 g505=g503|g504;
  u32 g506=g492^g497;
  u32 g507=g502^g506;
  u32 g508=g492&g497;
  u32 g509=g502&g506;
  u32 g510=g508|g509;
  u32 g511=((h>>24u)&1u)^g401;
  u32 g512=g404^g511;
  u32 g513=((h>>24u)&1u)&g401;
  u32 g514=g404&g511;
  u32 g515=g513|g514;
  u32 g516=g406^g410;
  u32 g517=g411^g516;
  u32 g518=g406&g410;
  u32 g519=g411&g516;
  u32 g520=g518|g519;
  u32 g521=((w34>>24u)&1u)^g413;
  u32 g522=((w25>>24u)&1u)^g521;
  u32 g523=((w34>>24u)&1u)&g413;
  u32 g524=((w25>>24u)&1u)&g521;
  u32 g525=g523|g524;
  u32 g526=((cin>>3u)&1u)^g475;
  u32 g527=g480^g526;
  u32 g528=((cin>>3u)&1u)&g475;
  u32 g529=g480&g526;
  u32 g530=g528|g529;
  u32 g531=g485^g490;
  u32 g532=g495^g531;
  u32 g533=g485&g490;
  u32 g534=g495&g531;
  u32 g535=g533|g534;
  u32 g536=g500^g505;
  u32 g537=g510^g536;
  u32 g538=g500&g505;
  u32 g539=g510&g536;
  u32 g540=g538|g539;
  u32 g541=g512^g517;
  u32 g542=g522^g541;
  u32 g543=g512&g517;
  u32 g544=g522&g541;
  u32 g545=g543|g544;
  u32 g546=g527^g532;
  u32 g547=g537^g546;
  u32 g548=g527&g532;
  u32 g549=g537&g546;
  u32 g550=g548|g549;
  u32 g551=g542^g547;
  u32 g552=g542&g547;
  u32 g553=g515^g520;
  u32 g554=g525^g553;
  u32 g555=g515&g520;
  u32 g556=g525&g553;
  u32 g557=g555|g556;
  u32 g558=g530^g535;
  u32 g559=g540^g558;
  u32 g560=g530&g535;
  u32 g561=g540&g558;
  u32 g562=g560|g561;
  u32 g563=g545^g550;
  u32 g564=g552^g563;
  u32 g565=g545&g550;
  u32 g566=g552&g563;
  u32 g567=g565|g566;
  u32 g568=g554^g559;
  u32 g569=g564^g568;
  u32 g570=g554&g559;
  u32 g571=g564&g568;
  u32 g572=g570|g571;
  u32 g573=g557^g562;
  u32 g574=g567^g573;
  u32 g575=g557&g562;
  u32 g576=g567&g573;
  u32 g577=g575|g576;
  u32 g578=g572^g574;
  u32 g579=g572&g574;
  u32 g580=g577^g579;
  u32 g581=g577&g579;
  u32 s=((g432)<<21u)|((g467)<<22u)|((g507)<<23u)|((g551)<<24u);
  *cout=((g569)<<0u)|((g578)<<1u)|((g580)<<2u)|((g581)<<3u);
  return s;
}
/* Exact lowered 2-input DAG [25..31]: 335 gates exact */
ALWAYS_INLINE u32 r42_v10_r41_s25_32(u32 a,u32 b,u32 c,u32 e,u32 f,u32 g,u32 h,u32 w39,u32 w34,u32 w26,u32 w25,u32 cin) {
  u32 g357=((e>>4u)&1u)^((e>>31u)&1u);
  u32 g358=((e>>18u)&1u)^g357;
  u32 g359=((f>>25u)&1u)^((g>>25u)&1u);
  u32 g360=((e>>25u)&1u)&g359;
  u32 g361=((g>>25u)&1u)^g360;
  u32 g362=((a>>6u)&1u)^((a>>27u)&1u);
  u32 g363=((a>>15u)&1u)^g362;
  u32 g364=((b>>25u)&1u)^((c>>25u)&1u);
  u32 g365=((a>>25u)&1u)^((b>>25u)&1u);
  u32 g366=g364&g365;
  u32 g367=((b>>25u)&1u)^g366;
  u32 g368=((w39>>10u)&1u)^((w39>>12u)&1u);
  u32 g369=((w26>>0u)&1u)^((w26>>11u)&1u);
  u32 g370=((w26>>28u)&1u)^g369;
  u32 g371=((e>>0u)&1u)^((e>>5u)&1u);
  u32 g372=((e>>19u)&1u)^g371;
  u32 g373=((f>>26u)&1u)^((g>>26u)&1u);
  u32 g374=((e>>26u)&1u)&g373;
  u32 g375=((g>>26u)&1u)^g374;
  u32 g376=((a>>7u)&1u)^((a>>28u)&1u);
  u32 g377=((a>>16u)&1u)^g376;
  u32 g378=((b>>26u)&1u)^((c>>26u)&1u);
  u32 g379=((a>>26u)&1u)^((b>>26u)&1u);
  u32 g380=g378&g379;
  u32 g381=((b>>26u)&1u)^g380;
  u32 g382=((w39>>11u)&1u)^((w39>>13u)&1u);
  u32 g383=((w26>>1u)&1u)^((w26>>12u)&1u);
  u32 g384=((w26>>29u)&1u)^g383;
  u32 g385=((e>>1u)&1u)^((e>>6u)&1u);
  u32 g386=((e>>20u)&1u)^g385;
  u32 g387=((f>>27u)&1u)^((g>>27u)&1u);
  u32 g388=((e>>27u)&1u)&g387;
  u32 g389=((g>>27u)&1u)^g388;
  u32 g390=((a>>8u)&1u)^((a>>29u)&1u);
  u32 g391=((a>>17u)&1u)^g390;
  u32 g392=((b>>27u)&1u)^((c>>27u)&1u);
  u32 g393=((a>>27u)&1u)^((b>>27u)&1u);
  u32 g394=g392&g393;
  u32 g395=((b>>27u)&1u)^g394;
  u32 g396=((w39>>12u)&1u)^((w39>>14u)&1u);
  u32 g397=((w26>>2u)&1u)^((w26>>13u)&1u);
  u32 g398=((w26>>30u)&1u)^g397;
  u32 g399=((e>>2u)&1u)^((e>>7u)&1u);
  u32 g400=((e>>21u)&1u)^g399;
  u32 g401=((f>>28u)&1u)^((g>>28u)&1u);
  u32 g402=((e>>28u)&1u)&g401;
  u32 g403=((g>>28u)&1u)^g402;
  u32 g404=((a>>9u)&1u)^((a>>30u)&1u);
  u32 g405=((a>>18u)&1u)^g404;
  u32 g406=((b>>28u)&1u)^((c>>28u)&1u);
  u32 g407=((a>>28u)&1u)^((b>>28u)&1u);
  u32 g408=g406&g407;
  u32 g409=((b>>28u)&1u)^g408;
  u32 g410=((w39>>13u)&1u)^((w39>>15u)&1u);
  u32 g411=((w26>>3u)&1u)^((w26>>14u)&1u);
  u32 g412=((w26>>31u)&1u)^g411;
  u32 g413=((e>>3u)&1u)^((e>>8u)&1u);
  u32 g414=((e>>22u)&1u)^g413;
  u32 g415=((f>>29u)&1u)^((g>>29u)&1u);
  u32 g416=((e>>29u)&1u)&g415;
  u32 g417=((g>>29u)&1u)^g416;
  u32 g418=((a>>10u)&1u)^((a>>31u)&1u);
  u32 g419=((a>>19u)&1u)^g418;
  u32 g420=((b>>29u)&1u)^((c>>29u)&1u);
  u32 g421=((a>>29u)&1u)^((b>>29u)&1u);
  u32 g422=g420&g421;
  u32 g423=((b>>29u)&1u)^g422;
  u32 g424=((w39>>14u)&1u)^((w39>>16u)&1u);
  u32 g425=((w26>>4u)&1u)^((w26>>15u)&1u);
  u32 g426=((e>>4u)&1u)^((e>>9u)&1u);
  u32 g427=((e>>23u)&1u)^g426;
  u32 g428=((f>>30u)&1u)^((g>>30u)&1u);
  u32 g429=((e>>30u)&1u)&g428;
  u32 g430=((g>>30u)&1u)^g429;
  u32 g431=((a>>0u)&1u)^((a>>11u)&1u);
  u32 g432=((a>>20u)&1u)^g431;
  u32 g433=((b>>30u)&1u)^((c>>30u)&1u);
  u32 g434=((a>>30u)&1u)^((b>>30u)&1u);
  u32 g435=g433&g434;
  u32 g436=((b>>30u)&1u)^g435;
  u32 g437=((w39>>15u)&1u)^((w39>>17u)&1u);
  u32 g438=((w26>>5u)&1u)^((w26>>16u)&1u);
  u32 g439=((e>>5u)&1u)^((e>>10u)&1u);
  u32 g440=((e>>24u)&1u)^g439;
  u32 g441=((f>>31u)&1u)^((g>>31u)&1u);
  u32 g442=((e>>31u)&1u)&g441;
  u32 g443=((g>>31u)&1u)^g442;
  u32 g444=((a>>1u)&1u)^((a>>12u)&1u);
  u32 g445=((a>>21u)&1u)^g444;
  u32 g446=((b>>31u)&1u)^((c>>31u)&1u);
  u32 g447=((a>>31u)&1u)^((b>>31u)&1u);
  u32 g448=g446&g447;
  u32 g449=((b>>31u)&1u)^g448;
  u32 g450=((w39>>16u)&1u)^((w39>>18u)&1u);
  u32 g451=((w26>>6u)&1u)^((w26>>17u)&1u);
  u32 g452=((h>>25u)&1u)^g358;
  u32 g453=((h>>25u)&1u)|g358;
  u32 g454=g361^g363;
  u32 g455=g367^g454;
  u32 g456=g361&g363;
  u32 g457=g367&g454;
  u32 g458=g456|g457;
  u32 g459=((w34>>25u)&1u)^g368;
  u32 g460=g370^g459;
  u32 g461=((w34>>25u)&1u)&g368;
  u32 g462=g370&g459;
  u32 g463=g461|g462;
  u32 g464=((w25>>25u)&1u)^((cin>>0u)&1u);
  u32 g465=(g452^1u)^g464;
  u32 g466=((w25>>25u)&1u)&((cin>>0u)&1u);
  u32 g467=(g452^1u)&g464;
  u32 g468=g466|g467;
  u32 g469=g455^g460;
  u32 g470=g465^g469;
  u32 g471=g455&g460;
  u32 g472=g465&g469;
  u32 g473=g471|g472;
  u32 g474=((h>>26u)&1u)^g372;
  u32 g475=g375^g474;
  u32 g476=((h>>26u)&1u)&g372;
  u32 g477=g375&g474;
  u32 g478=g476|g477;
  u32 g479=g377^g381;
  u32 g480=g382^g479;
  u32 g481=g377&g381;
  u32 g482=g382&g479;
  u32 g483=g481|g482;
  u32 g484=((w34>>26u)&1u)^g384;
  u32 g485=((w25>>26u)&1u)^g484;
  u32 g486=((w34>>26u)&1u)&g384;
  u32 g487=((w25>>26u)&1u)&g484;
  u32 g488=g486|g487;
  u32 g489=((cin>>1u)&1u)^g453;
  u32 g490=g458^g489;
  u32 g491=((cin>>1u)&1u)&g453;
  u32 g492=g458&g489;
  u32 g493=g491|g492;
  u32 g494=g463^g468;
  u32 g495=g473^g494;
  u32 g496=g463&g468;
  u32 g497=g473&g494;
  u32 g498=g496|g497;
  u32 g499=g475^g480;
  u32 g500=g485^g499;
  u32 g501=g475&g480;
  u32 g502=g485&g499;
  u32 g503=g501|g502;
  u32 g504=g490^g495;
  u32 g505=g500^g504;
  u32 g506=g490&g495;
  u32 g507=g500&g504;
  u32 g508=g506|g507;
  u32 g509=((h>>27u)&1u)^g386;
  u32 g510=g389^g509;
  u32 g511=((h>>27u)&1u)&g386;
  u32 g512=g389&g509;
  u32 g513=g511|g512;
  u32 g514=g391^g395;
  u32 g515=g396^g514;
  u32 g516=g391&g395;
  u32 g517=g396&g514;
  u32 g518=g516|g517;
  u32 g519=((w34>>27u)&1u)^g398;
  u32 g520=((w25>>27u)&1u)^g519;
  u32 g521=((w34>>27u)&1u)&g398;
  u32 g522=((w25>>27u)&1u)&g519;
  u32 g523=g521|g522;
  u32 g524=((cin>>2u)&1u)^g478;
  u32 g525=g483^g524;
  u32 g526=((cin>>2u)&1u)&g478;
  u32 g527=g483&g524;
  u32 g528=g526|g527;
  u32 g529=g488^g493;
  u32 g530=g498^g529;
  u32 g531=g488&g493;
  u32 g532=g498&g529;
  u32 g533=g531|g532;
  u32 g534=g503^g508;
  u32 g535=g510^g534;
  u32 g536=g503&g508;
  u32 g537=g510&g534;
  u32 g538=g536|g537;
  u32 g539=g515^g520;
  u32 g540=g525^g539;
  u32 g541=g515&g520;
  u32 g542=g525&g539;
  u32 g543=g541|g542;
  u32 g544=g530^g535;
  u32 g545=g540^g544;
  u32 g546=g530&g535;
  u32 g547=g540&g544;
  u32 g548=g546|g547;
  u32 g549=((h>>28u)&1u)^g400;
  u32 g550=((h>>28u)&1u)|g400;
  u32 g551=g403^g405;
  u32 g552=g409^g551;
  u32 g553=g403&g405;
  u32 g554=g409&g551;
  u32 g555=g553|g554;
  u32 g556=((w34>>28u)&1u)^g410;
  u32 g557=g412^g556;
  u32 g558=((w34>>28u)&1u)&g410;
  u32 g559=g412&g556;
  u32 g560=g558|g559;
  u32 g561=((w25>>28u)&1u)^((cin>>3u)&1u);
  u32 g562=g513^g561;
  u32 g563=((w25>>28u)&1u)&((cin>>3u)&1u);
  u32 g564=g513&g561;
  u32 g565=g563|g564;
  u32 g566=g518^g523;
  u32 g567=g528^g566;
  u32 g568=g518&g523;
  u32 g569=g528&g566;
  u32 g570=g568|g569;
  u32 g571=g533^g538;
  u32 g572=g543^g571;
  u32 g573=g533&g538;
  u32 g574=g543&g571;
  u32 g575=g573|g574;
  u32 g576=g548^(g549^1u);
  u32 g577=g552^g576;
  u32 g578=g548&(g549^1u);
  u32 g579=g552&g576;
  u32 g580=g578|g579;
  u32 g581=g557^g562;
  u32 g582=g567^g581;
  u32 g583=g557&g562;
  u32 g584=g567&g581;
  u32 g585=g583|g584;
  u32 g586=g572^g577;
  u32 g587=g582^g586;
  u32 g588=g572&g577;
  u32 g589=g582&g586;
  u32 g590=g588|g589;
  u32 g591=((h>>29u)&1u)^g414;
  u32 g592=g417^g591;
  u32 g593=((h>>29u)&1u)&g414;
  u32 g594=g417&g591;
  u32 g595=g593|g594;
  u32 g596=g419^g423;
  u32 g597=g424^g596;
  u32 g598=g419&g423;
  u32 g599=g424&g596;
  u32 g600=g598|g599;
  u32 g601=((w34>>29u)&1u)^g425;
  u32 g602=((w25>>29u)&1u)^g601;
  u32 g603=((w34>>29u)&1u)&g425;
  u32 g604=((w25>>29u)&1u)&g601;
  u32 g605=g603|g604;
  u32 g606=g550^g555;
  u32 g607=g560^g606;
  u32 g608=g550&g555;
  u32 g609=g560&g606;
  u32 g610=g608|g609;
  u32 g611=g565^g570;
  u32 g612=g575^g611;
  u32 g613=g565&g570;
  u32 g614=g575&g611;
  u32 g615=g613|g614;
  u32 g616=g580^g585;
  u32 g617=g590^g616;
  u32 g618=g580&g585;
  u32 g619=g590&g616;
  u32 g620=g618|g619;
  u32 g621=g592^g597;
  u32 g622=g602^g621;
  u32 g623=g592&g597;
  u32 g624=g602&g621;
  u32 g625=g623|g624;
  u32 g626=g607^g612;
  u32 g627=g617^g626;
  u32 g628=g607&g612;
  u32 g629=g617&g626;
  u32 g630=g628|g629;
  u32 g631=g622^g627;
  u32 g632=g622&g627;
  u32 g633=((h>>30u)&1u)^g427;
  u32 g634=g430^g633;
  u32 g635=((h>>30u)&1u)&g427;
  u32 g636=g430&g633;
  u32 g637=g635|g636;
  u32 g638=g432^g436;
  u32 g639=g437^g638;
  u32 g640=g432&g436;
  u32 g641=g437&g638;
  u32 g642=g640|g641;
  u32 g643=((w34>>30u)&1u)^g438;
  u32 g644=((w25>>30u)&1u)^g643;
  u32 g645=((w34>>30u)&1u)&g438;
  u32 g646=((w25>>30u)&1u)&g643;
  u32 g647=g645|g646;
  u32 g648=g595^g600;
  u32 g649=g605^g648;
  u32 g650=g595&g600;
  u32 g651=g605&g648;
  u32 g652=g650|g651;
  u32 g653=g610^g615;
  u32 g654=g620^g653;
  u32 g655=g610&g615;
  u32 g656=g620&g653;
  u32 g657=g655|g656;
  u32 g658=g625^g630;
  u32 g659=g632^g658;
  u32 g660=g625&g630;
  u32 g661=g632&g658;
  u32 g662=g660|g661;
  u32 g663=g634^g639;
  u32 g664=g644^g663;
  u32 g665=g634&g639;
  u32 g666=g644&g663;
  u32 g667=g665|g666;
  u32 g668=g649^g654;
  u32 g669=g659^g668;
  u32 g670=g649&g654;
  u32 g671=g659&g668;
  u32 g672=g670|g671;
  u32 g673=g664^g669;
  u32 g674=g664&g669;
  u32 g675=((h>>31u)&1u)^g440;
  u32 g676=g443^g675;
  u32 g677=g445^g449;
  u32 g678=g450^g677;
  u32 g679=((w34>>31u)&1u)^g451;
  u32 g680=((w25>>31u)&1u)^g679;
  u32 g681=g637^g642;
  u32 g682=g647^g681;
  u32 g683=g652^g657;
  u32 g684=g662^g683;
  u32 g685=g667^g672;
  u32 g686=g674^g685;
  u32 g687=g676^g678;
  u32 g688=g680^g687;
  u32 g689=g682^g684;
  u32 g690=g686^g689;
  u32 g691=g688^g690;
  u32 s=((g470)<<25u)|((g505)<<26u)|((g545)<<27u)|((g587)<<28u)|((g631)<<29u)|((g673)<<30u)|((g691)<<31u);
  return s;
}

typedef struct {
  u32 a15, b15, c15, d15, e15, f15, g15;
  u32 c_r16, d_r16, c_r17, c_r18;
  u32 a15_x_b15, e15_x_f15;
  u32 w14_b0, c27, w15_base;
  u32 a16_base, e16_base;
} r42_v10_hoist_t;

/* Exact b0 initializer (supports W14_ZERO in {0,1} and C27Z in 0..24).
 * Uses w14=c0 (or 0 when W14_ZERO=1), w4=c1, w11=c2_hi<<C27Z. */
ALWAYS_INLINE void r42_v10_init_b0(u32 c0, u32 c1, u32 c2_hi, u32 w[16]) {
#if R42_V10_W14_ZERO
  (void)c0;
  w[14] = 0u; w[13] = 0u; w[12] = 0u;
#else
  w[14] = c0; w[13] = 0u - R42_V10_s0(w[14]); w[12] = 0u - R42_V10_s0(w[13]);
#endif
  w[4] = c1;
  w[3] = 0u - (w[12] + R42_V10_s0(w[4]));
  w[11] = (R42_V10_C27Z >= 32u) ? 0u : (c2_hi << R42_V10_C27Z);
  w[2] = 0u - (R42_V10_s0(w[3]) + w[11]);
  w[10] = 0u - R42_V10_s0(w[11]);
  w[1] = 0u - (w[10] + R42_V10_s0(w[2]));
  w[9] = 0u - R42_V10_s0(w[10]);
  w[8] = 0u - R42_V10_s0(w[9]);
  w[0] = 0u - (R42_V10_s1(w[14]) + w[9] + R42_V10_s0(w[1]));
  w[7] = 0u - R42_V10_s0(w[8]);
  w[5] = r42_v10_s0_inv(0u - (w[13] + w[4]));
  w[6] = r42_v10_s0_inv(0u - (w[14] + w[5]));
  w[15] = 0u - (R42_V10_s0(w[7]) + w[6]);
}

ALWAYS_INLINE void r42_v10_hoist_r15(const u32 b0[16], r42_v10_hoist_t *ho) {
  u32 a=R42_V10_IV0,b=R42_V10_IV1,c=R42_V10_IV2,d=R42_V10_IV3;
  u32 e=R42_V10_IV4,f=R42_V10_IV5,g=R42_V10_IV6,h=R42_V10_IV7;
  for (u32 r = 0u; r < 15u; r++) {
    u32 t1 = h + R42_V10_S1(e) + R42_V10_CH(e,f,g) + R42_V10_K[r] + b0[r];
    u32 t2 = R42_V10_S0(a) + R42_V10_MJ(a,b,c);
    h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2;
  }
  u32 t1_15_b = h + R42_V10_S1(e) + R42_V10_CH(e,f,g) + R42_V10_K[15] + b0[15];
  ho->a16_base = t1_15_b + R42_V10_S0(a) + R42_V10_MJ(a,b,c);
  ho->e16_base = d + t1_15_b;
  ho->a15=a; ho->b15=b; ho->c15=c; ho->d15=d; ho->e15=e; ho->f15=f; ho->g15=g;
  u32 ab15 = a & b;
  ho->c_r16 = g + R42_V10_K[16] + ab15;
  ho->d_r16 = c - ab15;
  ho->c_r17 = f + R42_V10_K[17];
  ho->c_r18 = e + R42_V10_K[18];
  ho->a15_x_b15 = a ^ b;
  ho->e15_x_f15 = e ^ f;
  ho->w14_b0 = b0[14];
  ho->c27 = R42_V10_s0(b0[12]) + b0[11];
  ho->w15_base = b0[15];
}

/* Pre-r=41 state emitted per lane of the t=3 MSB cube (w15_q = w15_lo | (q<<29)).
 * Pass straight into r42_v10_r41_lo15 -> S0..S3 -> r42_v10_r41_s15_21 -> S4a -> s21_25 -> S4b -> s25_32 -> S4c! */
typedef struct {
  u32 a, b, c, e, f, g, h;
  u32 w39, w34, w26, w25;
  u32 w15, nb42;
} r42_v10_r41_in_t;

ALWAYS_INLINE void r42_v10_eval_lane_from_hoist(
    const r42_v10_hoist_t *ho, u32 w15, u32 cvi, r42_v10_r41_in_t *out) {
  u32 a = ho->a16_base + cvi, b = ho->a15, c = ho->b15;
  u32 e = ho->e16_base + cvi, f = ho->e15, g = ho->f15, h = ho->g15, d;
  u32 x_prev = a ^ b;
  {
    u32 t1 = ho->c_r16 + R42_V10_S1(e) + (ho->f15 ^ (e & ho->e15_x_f15));
    u32 t2 = R42_V10_S0(a) + (a & ho->a15_x_b15);
    h=g; g=f; f=e; e=ho->d_r16+t1; d=c; c=b; b=a; a=t1+t2;
  }
  u32 w17 = R42_V10_s1(w15);
  {
    u32 t1 = ho->c_r17 + w17 + R42_V10_S1(e) + R42_V10_CH(e,f,g);
    u32 xn = a ^ b, t2 = R42_V10_S0(a) + (b ^ (xn & x_prev)); x_prev = xn;
    h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2;
  }
  {
    u32 t1 = ho->c_r18 + R42_V10_S1(e) + R42_V10_CH(e,f,g);
    u32 xn = a ^ b, t2 = R42_V10_S0(a) + (b ^ (xn & x_prev)); x_prev = xn;
    h=g; g=f; f=e; e=d+t1; d=c; c=b; b=a; a=t1+t2;
  }
#define _R42_STEP(wk, kv) do {     u32 _t1 = h + R42_V10_S1(e) + R42_V10_CH(e,f,g) + (kv) + (wk);     u32 _xn = a ^ b, _t2 = R42_V10_S0(a) + (b ^ (_xn & x_prev)); x_prev = _xn;     h=g; g=f; f=e; e=d+_t1; d=c; c=b; b=a; a=_t1+_t2; } while (0)
  u32 w19 = R42_V10_s1(w17); _R42_STEP(w19, R42_V10_K[19]);
  _R42_STEP(0u, R42_V10_K[20]);
  u32 w21 = R42_V10_s1(w19); _R42_STEP(w21, R42_V10_K[21]);
  u32 w22 = cvi;             _R42_STEP(w22, R42_V10_K[22]);
  u32 w23 = R42_V10_s1(w21); _R42_STEP(w23, R42_V10_K[23]);
  u32 w24 = R42_V10_s1(w22) + w17; _R42_STEP(w24, R42_V10_K[24]);
  u32 w25 = R42_V10_s1(w23); _R42_STEP(w25, R42_V10_K[25]);
  u32 w26 = R42_V10_s1(w24) + w19; _R42_STEP(w26, R42_V10_K[26]);
  u32 w27 = R42_V10_s1(w25) + ho->c27; _R42_STEP(w27, R42_V10_K[27]);
  u32 w28 = R42_V10_s1(w26) + w21; _R42_STEP(w28, R42_V10_K[28]);
  u32 w29 = R42_V10_s1(w27) + w22; _R42_STEP(w29, R42_V10_K[29]);
  u32 s0w15 = R42_V10_s0(w15);
#if R42_V10_W14_ZERO
  u32 w30 = R42_V10_s1(w28) + w23 + s0w15; _R42_STEP(w30, R42_V10_K[30]);
#else
  u32 w30 = R42_V10_s1(w28) + w23 + s0w15 + ho->w14_b0; _R42_STEP(w30, R42_V10_K[30]);
#endif
  u32 w31 = R42_V10_s1(w29) + w24 + w15;   _R42_STEP(w31, R42_V10_K[31]);
  u32 w32 = R42_V10_s1(w30) + w25 + R42_V10_s0(w17); _R42_STEP(w32, R42_V10_K[32]);
  u32 w33 = R42_V10_s1(w31) + w26 + w17;   _R42_STEP(w33, R42_V10_K[33]);
  u32 w34 = R42_V10_s1(w32) + w27 + R42_V10_s0(w19); _R42_STEP(w34, R42_V10_K[34]);
  u32 w35 = R42_V10_s1(w33) + w28 + w19;   _R42_STEP(w35, R42_V10_K[35]);
  u32 w36 = R42_V10_s1(w34) + w29 + R42_V10_s0(w21); _R42_STEP(w36, R42_V10_K[36]);
  u32 w37 = R42_V10_s1(w35) + w30 + R42_V10_s0(w22) + w21; _R42_STEP(w37, R42_V10_K[37]);
  u32 w38 = R42_V10_s1(w36) + w31 + R42_V10_s0(w23) + w22; _R42_STEP(w38, R42_V10_K[38]);
  u32 w39 = R42_V10_s1(w37) + w32 + R42_V10_s0(w24) + w23; _R42_STEP(w39, R42_V10_K[39]);
  u32 w40 = R42_V10_s1(w38) + w33 + R42_V10_s0(w25) + w24; _R42_STEP(w40, R42_V10_K[40]);
#undef _R42_STEP
  out->a = a; out->b = b; out->c = c; out->e = e; out->f = f; out->g = g; out->h = h;
  out->w39 = w39; out->w34 = w34; out->w26 = w26; out->w25 = w25;
  out->w15 = w15; out->nb42 = ~a;
}

/* Exact MSB t=3 (L=8) cube evaluation: cvi_lo runs [0, 2^29-1] with w15_lo = (w15_base + cvi_lo) & 0x1FFFFFFFu;
 * lanes q=0..7 form an exact bijection over all 2^32 values of (w15, cvi)! */
ALWAYS_INLINE void r42_v10_eval_8lanes_t3(
    const r42_v10_hoist_t *ho, u32 w15_lo, r42_v10_r41_in_t out[8]) {
  u32 wlo = w15_lo & 0x1FFFFFFFu;
  u32 cvi0 = wlo - ho->w15_base;
#if R42_V10_UNROLL
  r42_v10_eval_lane_from_hoist(ho, wlo | (0u << 29u), cvi0 + (0u << 29u), &out[0]);
  r42_v10_eval_lane_from_hoist(ho, wlo | (1u << 29u), cvi0 + (1u << 29u), &out[1]);
  r42_v10_eval_lane_from_hoist(ho, wlo | (2u << 29u), cvi0 + (2u << 29u), &out[2]);
  r42_v10_eval_lane_from_hoist(ho, wlo | (3u << 29u), cvi0 + (3u << 29u), &out[3]);
  r42_v10_eval_lane_from_hoist(ho, wlo | (4u << 29u), cvi0 + (4u << 29u), &out[4]);
  r42_v10_eval_lane_from_hoist(ho, wlo | (5u << 29u), cvi0 + (5u << 29u), &out[5]);
  r42_v10_eval_lane_from_hoist(ho, wlo | (6u << 29u), cvi0 + (6u << 29u), &out[6]);
  r42_v10_eval_lane_from_hoist(ho, wlo | (7u << 29u), cvi0 + (7u << 29u), &out[7]);
#else
  for (u32 q = 0u; q < 8u; q++) {
    r42_v10_eval_lane_from_hoist(ho, wlo | (q << 29u), cvi0 + (q << 29u), &out[q]);
  }
#endif
}

/* Convenience wrapper reconstructing full a3[0..31] via the exact 3-way lazy DAG slices. */
ALWAYS_INLINE u32 r42_v10_eval_a3_full_via_slices(const r42_v10_r41_in_t *in) {
  u32 c15 = 0u, c21 = 0u, c25 = 0u;
  u32 a3 = r42_v10_r41_lo15(in->a, in->b, in->c, in->e, in->f, in->g, in->h, in->w39, in->w34, in->w26, in->w25, &c15);
  a3 |= r42_v10_r41_s15_21(in->a, in->b, in->c, in->e, in->f, in->g, in->h, in->w39, in->w34, in->w26, in->w25, c15, &c21);
  a3 |= r42_v10_r41_s21_25(in->a, in->b, in->c, in->e, in->f, in->g, in->h, in->w39, in->w34, in->w26, in->w25, c21, &c25);
  a3 |= r42_v10_r41_s25_32(in->a, in->b, in->c, in->e, in->f, in->g, in->h, in->w39, in->w34, in->w26, in->w25, c25);
  return a3;
}

#endif /* R42_P2_V10_T3_C_INC */

_Static_assert(R42_V10_B0_FREE_BITS == 128u, "R42R3-1: full 128b b0 space required");
#undef R42_DW7Z_FV_BASE_0
/* r42_p2_dw7z.c.inc — Drop-in exact 0-FN, 0-FP (on 9-bit fm6=0x415c4090 cube)
 * Phase-2 7-stage F_6 predicate for R=42 dW[7]==0 (t7=0, d6=-d15, F7=2^32):
 *   - fam=0: ALL 16 branches of lo19=0x03c180 (d15 = 0x7eabc180+(u0<<25)+(u1<<23)+(u2<<21)+(u3<<19),
 *            fv6 = 0x40004090^(u0<<24)^(u1<<22)^(u2<<20)^(u3<<18), b1_eff = u1)
 *            [drops only the 4 extra non-cube words on branch 14 (0x814bc180): 16,964 -> 16,960]
 *   - fam=1: ALL 16 branches of lo19=0x043e80 (d15 = 0x7eac3e80+(u0<<25)+(u1<<23)+(u2<<21)+(u3<<19),
 *            fv6 = 0x00000000^(u0<<24)^(u1<<22)^(u2<<20)^(u3<<18), b1_eff = u1 ^ 1)
 *            [0 non-cube words across all 16 branches!]
 *   - Disjoint symmetry mask M_FLIP = 0x8aa3ab20u (M_FLIP & 0x415c4090 == 0!) maps fam=1 onto fam=0.
 *   - u3 (bit 19 of d15 / bit 18 of fv6) is 100% absorbed into fv6 inside g_c_C6B[ci] (0 P2 gates!).
 *   - CRITICAL C99 CONTRACT:
 *       g_c_C6B[ci] = (c6_base + 2u) - fv6 + (a5 & a4)   where c6_base = w6 + S6[7] + CH(S6[4..6]) - (IV1+a6-S0(a5))
 *       nb42        = ~b42   (NOT 0u - b42! Saves negate AND fixes 6.27% FN bug!)
 *       w = c6e + nb42 + (mx & a3) + (ncb ^ (cx & (a42 + cg))) == w6p - fv6 (exact mod 2^32!)
 *   - Exhaustively verified 32/32 branches x 2^23 = 268,435,456 cube words: fn=0, fp=0!
 *   - Exact 2-input DAG gates (AND/OR/XOR=1, NOT=0):
 *       S0_nobkt=85g (defco1) / 88g (wl) | S0_bkt=66g (defco1) / 73g (wl)
 *       S1_pc_nobkt=85g (defco1) / 83g (wl) | S1_pc_b64=80g (defco1) | S1_pc_b128=75g (defco1) / 71g (wl)
 *       16br (fam=0): S2=113g S3=82g S4a=146g S4b=103g S4c=168g
 *       32br (live ): S2=117g S3=85g S4a=149g S4b=105g S4c=171g
 */
#ifndef R42_P2_DW7Z_C_INC
#define R42_P2_DW7Z_C_INC

#ifndef ALWAYS_INLINE
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#endif

#define R42_DW7Z_FM6        0x415c4090u
#define R42_DW7Z_M_FLIP     0x8aa3ab20u
#define R42_DW7Z_FV_BASE_0  0x40004090u /* lo19 = 0x03c180 (fam=0) */
#define R42_DW7Z_FV_BASE_1  0x00000000u /* lo19 = 0x043e80 (fam=1) */

#define _DW7Z_HA(a,b,s,co)   do{u32 _a=(a),_b=(b);(s)=_a^_b;(co)=_a&_b;}while(0)
#define _DW7Z_FA(a,b,c,s,co) do{u32 _a=(a),_b=(b),_c=(c),_t=_a^_b;(s)=_t^_c;(co)=(_a&_b)|(_t&_c);}while(0)
#define _DW7Z_FAC(a,b,c)     (((a)&((b)|(c)))|((b)&(c)))

/* --- S0 & S1_pc (exact w4==0 and w7==0, identical for ALL 32 branches, 0 fam gates!) --- */

/* defco1 bit-level S0_bkt (precomputed sg_pre[0..4], B>=32): 66g exact DAG */
ALWAYS_INLINE u32 bool_dw7z_s0_bkt(
    u32 a3, u32 nb42, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 sgp,
    u32 *cab_o, u32 *c34_o, u32 *cr_o, u32 *mj4_o, u32 *nc4_o) {
  u32 m0=(mx&a3)&1u, m1=((mx>>1u)&(a3>>1u))&1u, m2=((mx>>2u)&(a3>>2u))&1u, m3=((mx>>3u)&(a3>>3u))&1u, m4=((mx>>4u)&(a3>>4u))&1u;
  u32 n0=(ncb^(cx&sgp))&1u, n1=((ncb>>1u)^((cx>>1u)&(sgp>>1u)))&1u, n2=((ncb>>2u)^((cx>>2u)&(sgp>>2u)))&1u;
  u32 n3=((ncb>>3u)^((cx>>3u)&(sgp>>3u)))&1u, n4=((ncb>>4u)^((cx>>4u)&(sgp>>4u)))&1u;
  u32 ab0,ab1,ab2,ab3,ca0,ca1,ca2,ca3;
  _DW7Z_HA(c6e&1u, nb42&1u, ab0, ca0);
  _DW7Z_FA((c6e>>1u)&1u, (nb42>>1u)&1u, ca0, ab1, ca1);
  _DW7Z_FA((c6e>>2u)&1u, (nb42>>2u)&1u, ca1, ab2, ca2);
  _DW7Z_FA((c6e>>3u)&1u, (nb42>>3u)&1u, ca2, ab3, ca3);
  u32 k1=_DW7Z_FAC(ab0, m0, n0), s31, k2, s32, k3, s33, k4;
  _DW7Z_FA(ab1, m1, n1, s31, k2);
  _DW7Z_FA(ab2, m2, n2, s32, k3);
  _DW7Z_FA(ab3, m3, n3, s33, k4);
  u32 cr = s31 & k1;
  cr = _DW7Z_FAC(s32, k2, cr);
  cr = _DW7Z_FAC(s33, k3, cr);
  u32 o0 = ca3 ^ k4 ^ cr;
  u32 w4 = ((c6e>>4u)&1u) ^ ((nb42>>4u)&1u) ^ m4 ^ n4 ^ o0;
  *cab_o=ca3; *c34_o=k4; *cr_o=cr; *mj4_o=m4; *nc4_o=n4;
  return (w4 ^ 1u) & 1u;
}
/* defco1 bit-level S0_nobkt (unbucketed / overflow): 85g exact DAG */
ALWAYS_INLINE u32 bool_dw7z_s0_nobkt(
    u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
    u32 *sc5_o, u32 *cab_o, u32 *c34_o, u32 *cr_o, u32 *mj4_o, u32 *nc4_o) {
  u32 sg0,sc1,sg1,sc2,sg2,sc3,sg3,sc4,sg4,sc5;
  _DW7Z_HA(a42&1u, cg&1u, sg0, sc1);
  _DW7Z_FA((a42>>1u)&1u, (cg>>1u)&1u, sc1, sg1, sc2);
  _DW7Z_FA((a42>>2u)&1u, (cg>>2u)&1u, sc2, sg2, sc3);
  _DW7Z_FA((a42>>3u)&1u, (cg>>3u)&1u, sc3, sg3, sc4);
  _DW7Z_FA((a42>>4u)&1u, (cg>>4u)&1u, sc4, sg4, sc5);
  u32 sgp = sg0 | (sg1<<1u) | (sg2<<2u) | (sg3<<3u) | (sg4<<4u);
  *sc5_o = sc5;
  return bool_dw7z_s0_bkt(a3, nb42, mx, ncb, cx, c6e, sgp, cab_o, c34_o, cr_o, mj4_o, nc4_o);
}
/* defco1 bit-level S1_pc_nobkt (w4==0 PC, w7==0): 85g exact DAG */
ALWAYS_INLINE u32 bool_dw7z_s1_pc_nobkt(
    u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
    u32 sc_in, u32 sgp, u32 ca3, u32 k4, u32 cr, u32 mj4, u32 nc4,
    u32 *cs_out, u32 *w5_out) {
  (void)sgp;
  u32 t1, g1, t2, g2, sa4, ca4, c5w, cb4;
  _DW7Z_HA((c6e>>4u)&1u, (nb42>>4u)&1u, t1, g1);
  _DW7Z_HA(mj4&1u, nc4&1u, t2, g2);
  u32 p3 = t1 | t2, cin1 = _DW7Z_FAC(ca3&1u, k4&1u, cr&1u);
  _DW7Z_FA(g1, g2, p3, sa4, ca4);
  _DW7Z_HA(sa4, cin1, c5w, cb4);
  u32 c6w = ca4 | cb4;
  u32 sg5, sc6, sg6, sc7, sg7, sc8;
  _DW7Z_FA((a42>>5u)&1u, (cg>>5u)&1u, sc_in, sg5, sc6);
  _DW7Z_FA((a42>>6u)&1u, (cg>>6u)&1u, sc6, sg6, sc7);
  _DW7Z_FA((a42>>7u)&1u, (cg>>7u)&1u, sc7, sg7, sc8);
  u32 m5=((mx>>5u)&(a3>>5u))&1u, m6=((mx>>6u)&(a3>>6u))&1u, m7=((mx>>7u)&(a3>>7u))&1u;
  u32 n5=((ncb>>5u)^((cx>>5u)&sg5))&1u, n6=((ncb>>6u)^((cx>>6u)&sg6))&1u, n7=((ncb>>7u)^((cx>>7u)&sg7))&1u;
  u32 s5a, c6a, w5, c6b, s6a, c7a, s6b, c7b, c7c, s7a, c8a, s7b, c8b, w7, c8c, co0, co1;
  _DW7Z_FA(c5w, (c6e>>5u)&1u, (nb42>>5u)&1u, s5a, c6a);
  _DW7Z_FA(m5, n5, s5a, w5, c6b);
  _DW7Z_FA(c6w, c6a, c6b, s6a, c7a);
  _DW7Z_FA((c6e>>6u)&1u, (nb42>>6u)&1u, m6, s6b, c7b);
  c7c = _DW7Z_FAC(s6a, s6b, n6);
  _DW7Z_FA(c7a, c7b, c7c, s7a, c8a);
  _DW7Z_FA((c6e>>7u)&1u, (nb42>>7u)&1u, m7, s7b, c8b);
  _DW7Z_FA(s7a, s7b, n7, w7, c8c);
  _DW7Z_FA(c8a, c8b, c8c, co0, co1);
  *cs_out = (sc8 & 1u) | (co0 << 1u) | (co1 << 2u);
  *w5_out = w5; return (w7 ^ 1u) & 1u;
}
/* defco1 bit-level S1_pc_b128 (sg[5..6] from bucket sgp, sc_in=sc7): 75g exact DAG */
ALWAYS_INLINE u32 bool_dw7z_s1_pc_b128(
    u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
    u32 sc7, u32 sgp, u32 ca3, u32 k4, u32 cr, u32 mj4, u32 nc4,
    u32 *cs_out, u32 *w5_out) {
  u32 t1, g1, t2, g2, sa4, ca4, c5w, cb4;
  _DW7Z_HA((c6e>>4u)&1u, (nb42>>4u)&1u, t1, g1);
  _DW7Z_HA(mj4&1u, nc4&1u, t2, g2);
  u32 p3 = t1 | t2, cin1 = _DW7Z_FAC(ca3&1u, k4&1u, cr&1u);
  _DW7Z_FA(g1, g2, p3, sa4, ca4);
  _DW7Z_HA(sa4, cin1, c5w, cb4);
  u32 c6w = ca4 | cb4;
  u32 sg5=(sgp>>5u)&1u, sg6=(sgp>>6u)&1u, sg7, sc8;
  _DW7Z_FA((a42>>7u)&1u, (cg>>7u)&1u, sc7, sg7, sc8);
  u32 m5=((mx>>5u)&(a3>>5u))&1u, m6=((mx>>6u)&(a3>>6u))&1u, m7=((mx>>7u)&(a3>>7u))&1u;
  u32 n5=((ncb>>5u)^((cx>>5u)&sg5))&1u, n6=((ncb>>6u)^((cx>>6u)&sg6))&1u, n7=((ncb>>7u)^((cx>>7u)&sg7))&1u;
  u32 s5a, c6a, w5, c6b, s6a, c7a, s6b, c7b, c7c, s7a, c8a, s7b, c8b, w7, c8c, co0, co1;
  _DW7Z_FA(c5w, (c6e>>5u)&1u, (nb42>>5u)&1u, s5a, c6a);
  _DW7Z_FA(m5, n5, s5a, w5, c6b);
  _DW7Z_FA(c6w, c6a, c6b, s6a, c7a);
  _DW7Z_FA((c6e>>6u)&1u, (nb42>>6u)&1u, m6, s6b, c7b);
  c7c = _DW7Z_FAC(s6a, s6b, n6);
  _DW7Z_FA(c7a, c7b, c7c, s7a, c8a);
  _DW7Z_FA((c6e>>7u)&1u, (nb42>>7u)&1u, m7, s7b, c8b);
  _DW7Z_FA(s7a, s7b, n7, w7, c8c);
  _DW7Z_FA(c8a, c8b, c8c, co0, co1);
  *cs_out = (sc8 & 1u) | (co0 << 1u) | (co1 << 2u);
  *w5_out = w5; return (w7 ^ 1u) & 1u;
}
/* Compact word-level S0_bkt (73g) / S0_nobkt (88g) / S1_pc_b128 (71g) / S1_pc_nobkt (83g) */
ALWAYS_INLINE u32 bool_dw7z_s0_bkt_wl(
    u32 a3, u32 nb42, u32 mx, u32 ncb, u32 cx, u32 c6e, u32 sgp,
    u32 *co1_o, u32 *mj4_o, u32 *nc4_o) {
  u32 mj = (mx & a3) & 0x1fu;
  u32 nc = (ncb ^ (cx & sgp)) & 0x1fu;
  u32 wl = (c6e & 0xfu) + (nb42 & 0xfu) + (mj & 0xfu) + (nc & 0xfu);
  u32 m4 = (mj >> 4u) & 1u, n4 = (nc >> 4u) & 1u, c0 = (wl >> 4u) & 1u;
  *co1_o = (wl >> 5u) & 1u; *mj4_o = m4; *nc4_o = n4;
  return (((c6e >> 4u) ^ (nb42 >> 4u) ^ m4 ^ n4 ^ c0) & 1u) ^ 1u;
}
ALWAYS_INLINE u32 bool_dw7z_s0_nobkt_wl(
    u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
    u32 *sc5_o, u32 *co1_o, u32 *mj4_o, u32 *nc4_o) {
  u32 sg = (a42 & 0x1fu) + (cg & 0x1fu);
  *sc5_o = (sg >> 5u) & 1u;
  return bool_dw7z_s0_bkt_wl(a3, nb42, mx, ncb, cx, c6e, sg & 0x1fu, co1_o, mj4_o, nc4_o);
}
ALWAYS_INLINE u32 bool_dw7z_s1_pc_b128_wl(
    u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
    u32 sc7, u32 sgp, u32 co1, u32 mj4, u32 nc4, u32 *cs_out, u32 *w5_out) {
  u32 b4c = (c6e >> 4u) & 1u, b4n = (nb42 >> 4u) & 1u;
  u32 c5_tot = (b4c & b4n) + (mj4 & nc4) + ((b4c ^ b4n) | (mj4 ^ nc4)) + co1;
  u32 sg7_s = ((a42 >> 7u) & 1u) + ((cg >> 7u) & 1u) + sc7;
  u32 sg_hi = ((sgp >> 5u) & 3u) | ((sg7_s & 1u) << 2u);
  u32 mj = ((mx >> 5u) & (a3 >> 5u)) & 7u;
  u32 nc = ((ncb >> 5u) ^ ((cx >> 5u) & sg_hi)) & 7u;
  u32 w = ((c6e >> 5u) & 7u) + ((nb42 >> 5u) & 7u) + mj + nc + c5_tot;
  *cs_out = ((sg7_s >> 1u) & 1u) | ((w >> 3u) << 1u);
  *w5_out = w & 1u;
  return ((w >> 2u) & 1u) ^ 1u;
}
ALWAYS_INLINE u32 bool_dw7z_s1_pc_nobkt_wl(
    u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
    u32 sc5, u32 co1, u32 mj4, u32 nc4, u32 *cs_out, u32 *w5_out) {
  u32 b4c = (c6e >> 4u) & 1u, b4n = (nb42 >> 4u) & 1u;
  u32 c5_tot = (b4c & b4n) + (mj4 & nc4) + ((b4c ^ b4n) | (mj4 ^ nc4)) + co1;
  u32 sg = ((a42 >> 5u) & 7u) + ((cg >> 5u) & 7u) + sc5;
  u32 mj = ((mx >> 5u) & (a3 >> 5u)) & 7u;
  u32 nc = ((ncb >> 5u) ^ ((cx >> 5u) & sg)) & 7u;
  u32 w = ((c6e >> 5u) & 7u) + ((nb42 >> 5u) & 7u) + mj + nc + c5_tot;
  *cs_out = ((sg >> 3u) & 1u) | ((w >> 3u) << 1u);
  *w5_out = w & 1u;
  return ((w >> 2u) & 1u) ^ 1u;
}

/* --- S2..S4c (exact unified 32br: pass fam=0 for lo19=0x03c180 16br, fam=1 for lo19=0x043e80 16br;
 *     b0=u0, b1=u1^fam, b2=u2; w0 is passed from S0/precomputed as ((c6e^nb42^(mx&a3)^(ncb^(cx&(a42^cg))))&1u)!) --- */

/* S2 (bits 8..11): outputs w8, w10, and 4-bit class mask cls=(p13a|(p13b<<1)|(psm0<<2)|(psm1<<3))! */
ALWAYS_INLINE u32 bool_dw7z_s2(
    u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
    u32 cs, u32 w5, u32 fam, u32 b1, u32 b2,
    u32 *cs_out, u32 *cls_out, u32 *w8_out, u32 *w10_out) {
  u32 sg = ((a42 >> 8u) & 0xfu) + ((cg >> 8u) & 0xfu) + (cs & 1u);
  u32 mj = ((mx >> 8u) & (a3 >> 8u)) & 0xfu;
  u32 nc = ((ncb >> 8u) ^ ((cx >> 8u) & sg)) & 0xfu;
  u32 w  = ((c6e >> 8u) & 0xfu) + ((nb42 >> 8u) & 0xfu) + mj + nc + (cs >> 1u);
  u32 f5 = w5 ^ fam;
  u32 f8 = (w & 1u) ^ fam, f9 = ((w >> 1u) & 1u) ^ fam, w10 = (w >> 2u) & 1u, f11 = ((w >> 3u) & 1u) ^ fam;
  u32 p13a = (f8 ^ 1u) & (f5 ^ b1) & f9 & f11;
  u32 p13b = f8 & (f9 ^ f5 ^ b2) & ((f11 ^ f5 ^ b1) ^ 1u);
  u32 psm0 = (b1 ^ 1u) & f5 & (f8 ^ 1u) & f9 & f11;
  u32 psm1 = f5 & f8 & ((f9 ^ b2) ^ 1u) & (f11 ^ b1);
  *cs_out = (sg >> 4u) | ((w >> 4u) << 1u);
  *cls_out = p13a | (p13b << 1u) | (psm0 << 2u) | (psm1 << 3u);
  *w8_out = w & 1u;
  *w10_out = w10;
  return (p13a | p13b | psm0 | psm1) & 1u;
}
/* S3 (bits 12..14): enforces w14==0, narrows big/sm, outputs w12, w13, pb_ok, ps_ok! */
ALWAYS_INLINE u32 bool_dw7z_s3(
    u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
    u32 cs, u32 cls, u32 w5, u32 w8, u32 w10, u32 fam, u32 b0, u32 b2,
    u32 *cs_out, u32 *bs_out, u32 *w12_out, u32 *w13_out) {
  u32 sg = ((a42 >> 12u) & 7u) + ((cg >> 12u) & 7u) + (cs & 1u);
  u32 mj = ((mx >> 12u) & (a3 >> 12u)) & 7u;
  u32 nc = ((ncb >> 12u) ^ ((cx >> 12u) & sg)) & 7u;
  u32 w  = ((c6e >> 12u) & 7u) + ((nb42 >> 12u) & 7u) + mj + nc + (cs >> 1u);
  u32 w12 = w & 1u, f13 = ((w >> 1u) & 1u) ^ fam, w14 = (w >> 2u) & 1u;
  (void)w8;
  u32 f5 = w5 ^ fam, b02 = b0 ^ b2;
  u32 p13a = cls & 1u, p13b = (cls >> 1u) & 1u, psm0 = (cls >> 2u) & 1u, psm1 = (cls >> 3u) & 1u;
  u32 pb = p13a | (p13b & (f13 ^ f5 ^ b02));
  u32 ps = (psm0 | (psm1 & ((f13 ^ b02) ^ 1u))) & (w10 ^ w12 ^ b2);
  *cs_out = (sg >> 3u) | ((w >> 3u) << 1u);
  *bs_out = pb | (ps << 1u);
  *w12_out = w12;
  *w13_out = (w >> 1u) & 1u;
  return ((w14 ^ 1u) & (pb | ps)) & 1u;
}
/* S4a (bits 15..20): enforces w18=w19=w20=0, splits big (f15==0) vs small (f15==1), outputs f16! */
ALWAYS_INLINE u32 bool_dw7z_s4a(
    u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
    u32 cs, u32 bs, u32 fam,
    u32 *cs_out, u32 *bs_out, u32 *f16_out) {
  u32 sg = ((a42 >> 15u) & 0x3fu) + ((cg >> 15u) & 0x3fu) + (cs & 1u);
  u32 mj = ((mx >> 15u) & (a3 >> 15u)) & 0x3fu;
  u32 nc = ((ncb >> 15u) ^ ((cx >> 15u) & sg)) & 0x3fu;
  u32 w  = ((c6e >> 15u) & 0x3fu) + ((nb42 >> 15u) & 0x3fu) + mj + nc + (cs >> 1u);
  u32 f15 = (w & 1u) ^ fam, f16 = ((w >> 1u) & 1u) ^ fam, f17 = ((w >> 2u) & 1u) ^ fam;
  u32 z = (w >> 3u) & 7u; /* w18, w19, w20 all 0 */
  u32 okb = (f15 ^ 1u) & (bs & 1u);
  u32 oks = f15 & ((bs >> 1u) & 1u) & ((f16 & f17) ^ 1u);
  *cs_out = (sg >> 6u) | ((w >> 6u) << 1u);
  *bs_out = okb | (oks << 1u);
  *f16_out = f16;
  return ((z == 0u) ? (okb | oks) : 0u) & 1u;
}
/* S4b (bits 21..24): enforces w22=w24=0, w23 relation, and (f16==1 => f21^w0==1) for small! */
ALWAYS_INLINE u32 bool_dw7z_s4b(
    u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
    u32 cs, u32 bs, u32 w0, u32 w10, u32 w12, u32 f16, u32 fam, u32 b2,
    u32 *cs_out, u32 *bs_out) {
  u32 sg = ((a42 >> 21u) & 0xfu) + ((cg >> 21u) & 0xfu) + (cs & 1u);
  u32 mj = ((mx >> 21u) & (a3 >> 21u)) & 0xfu;
  u32 nc = ((ncb >> 21u) ^ ((cx >> 21u) & sg)) & 0xfu;
  u32 w  = ((c6e >> 21u) & 0xfu) + ((nb42 >> 21u) & 0xfu) + mj + nc + (cs >> 1u);
  u32 f21 = (w & 1u) ^ fam, w22 = (w >> 1u) & 1u, f23 = ((w >> 2u) & 1u) ^ fam, w24 = (w >> 3u) & 1u;
  u32 okb = (bs & 1u) & ((f23 ^ w12) ^ 1u);
  u32 oks = ((bs >> 1u) & 1u) & (w10 ^ f23 ^ b2) & ((f16 & ((f21 ^ w0) ^ 1u)) ^ 1u);
  *cs_out = (sg >> 4u) | ((w >> 4u) << 1u);
  *bs_out = okb | (oks << 1u);
  return (((w22 | w24) ^ 1u) & (okb | oks)) & 1u;
}
/* S4c (bits 25..31): enforces w30=0, f25^w10=0, w29^w10=0, w26/w27/w28/w31 exact! */
ALWAYS_INLINE u32 bool_dw7z_s4c(
    u32 a3, u32 nb42, u32 a42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
    u32 cs, u32 bs, u32 w5, u32 w8, u32 w10, u32 w13, u32 f16, u32 fam, u32 b1, u32 b2) {
  u32 sg = (a42 >> 25u) + (cg >> 25u) + (cs & 1u);
  u32 mj = (mx >> 25u) & (a3 >> 25u);
  u32 nc = (ncb >> 25u) ^ ((cx >> 25u) & sg);
  u32 w  = (c6e >> 25u) + (nb42 >> 25u) + mj + nc + (cs >> 1u);
  u32 f25 = (w & 1u) ^ fam, w26 = (w >> 1u) & 1u, f27 = ((w >> 2u) & 1u) ^ fam;
  u32 w28 = (w >> 3u) & 1u, w29 = (w >> 4u) & 1u, w30 = (w >> 5u) & 1u, f31 = ((w >> 6u) & 1u) ^ fam;
  u32 f5 = w5 ^ fam, f8 = w8 ^ fam, f13 = w13 ^ fam;
  u32 w26_big = f8 ? (f5 ^ b1) : 1u;
  u32 okb = (bs & 1u) & ((w26 ^ w26_big) ^ 1u) & ((f31 ^ f27 ^ w10) ^ 1u);
  u32 oks = ((bs >> 1u) & 1u) & (w26 ^ b1) & (w10 ^ f27 ^ b2) & (f31 ^ b2) & ((f16 & (w28 ^ f13)) ^ 1u);
  u32 z = w30 | (f25 ^ w10) | (w29 ^ w10);
  return ((z ^ 1u) & (okb | oks)) & 1u;
}
#undef _DW7Z_HA
#undef _DW7Z_FA
#undef _DW7Z_FAC

#endif /* R42_P2_DW7Z_C_INC */

LOCAL_NOINLINE u32 confirm_full_r42(blk16_t b0,state8_t cv1,blk16_t ml,u32 w16_core,u32 ci){
  if(g_macro_n_w16>=R42_CAP_W16_MACRO)return 0u;
  g_macro_n_w16++;
  u32 s6_0=g_c_S6_0[ci],s6_1=g_c_S6_1[ci],s6_2=g_c_S6_2[ci],s6_3=g_c_S6_3[ci];
  u32 s6_4=g_c_S6_4[ci],s6_5=g_c_S6_5[ci],s6_6=g_c_S6_6[ci],s6_7=g_c_S6_7[ci];
  u32 a9=s6_0,a8=s6_1,a7=s6_2,a6=s6_3;
  u32 a5=s6_4-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=s6_5-a8+S0(a7)+MAJ(a7,a6,a5);
  u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
#define _RB(rk,kval,tgt) do{u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=(tgt)-t2,wr=t1-sh-S1(se)-CH(se,sf,sg)-(kval);ml.w[(rk)]=wr;sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));}while(0)
  _RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
  blk16_t mr;for(u32 i=0u;i<6u;i++)mr.w[i]=ml.w[i];
  u32 d_w6=s6_7+CH(s6_4,s6_5,s6_6)-sh-CH(s6_4,s6_5,sg),d_w7=s6_6-sg;
  u32 w6p=g_c_WL_6[ci]+d_w6,w7p=g_c_WL_7[ci]+d_w7;
  u32 _bi_c=(u32)g_c_B01[ci],_fm_c=(_bi_c>>4u)&1u;
  u32 d15_c=(_fm_c?0x7eac3e80u:0x7eabc180u)+(((_bi_c>>3u)&1u)<<25u)+(((_bi_c>>2u)&1u)<<23u)+(((_bi_c>>1u)&1u)<<21u)+((_bi_c&1u)<<19u),d6_c=0u-d15_c;
  if(ds0_add(w6p,d6_c)!=R42_NEG_DW14)return 0u;
  ml.w[6]=w6p;mr.w[6]=w6p+d6_c;ml.w[7]=w7p;mr.w[7]=w7p;
  ml.w[8]=g_c_WL_8[ci];mr.w[8]=g_c_WR_8[ci];ml.w[9]=g_c_WL_9[ci];mr.w[9]=g_c_WR_9[ci];
  ml.w[10]=g_c_WL_10[ci];mr.w[10]=g_c_WR_10[ci];
  u32 dw11_k=B31_DK-ds1_add(w16_core,R42_DW16);
  ml.w[11]=g_c_WL_11[ci];mr.w[11]=ml.w[11]+dw11_k;
  ml.w[12]=g_c_WL_12[ci];mr.w[12]=ml.w[12]+R42_DW12;
  u32 d13_id=(u32)g_c_D13_ID[ci],d13_v=g_pp_d13[d13_id];
  ml.w[13]=g_c_WL_13[ci];mr.w[13]=ml.w[13]+d13_v;
  ml.w[14]=g_c_WL_14[ci];mr.w[14]=ml.w[14]+R42_DW14;
  ml.w[15]=g_c_WL_15[ci];mr.w[15]=ml.w[15]+d15_c;
  u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];u32 dw17_k=w17^R42_W17_L;
  if((dw17_k&~R42_K6_SUP)!=0u)return 0u;
  u32 b23=(dw17_k>>23u)&1u,b4=(dw17_k>>4u)&1u,b30=(dw17_k>>30u)&1u,b21=(dw17_k>>21u)&1u,b2=(dw17_k>>2u)&1u;
  if(((b23^b4)|(b30^b21)|(b30^b2))!=0u)return 0u;
  u32 dw17_a=w17-R42_W17_L;
  u32 a17_v=g_c_L17_0[ci]+dw17_a,e17_v=g_c_L17_4[ci]+dw17_a;
  u32 t1_18v=g_c_L17_7[ci]+S1(e17_v)+CH(e17_v,g_c_L17_5[ci],g_c_L17_6[ci])+SHA256_K_18;
  u32 t2_18v=S0(a17_v)+MAJ(a17_v,g_c_L17_1[ci],g_c_L17_2[ci]);
  u32 ca_v=t1_18v+t2_18v,ce_v=g_c_L17_3[ci]+t1_18v;
  u32 w18=s1(w16_core)+ml.w[11]+s0(ml.w[3])+ml.w[2];
  if(ds0_add(w18,B31_DK)!=(0u-R42_DW17)||ds1_add(w18,B31_DK)!=(0u-d13_v))return 0u;
  if(((ca_v+w18)&CORE_XA)!=RING_APM||((ce_v+w18)&CORE_ME4_2Q)!=CORE_VE4_2Q)return 0u;
  if(g_macro_n_g1>=R42_CAP_G1_MACRO)return 0u;
  g_macro_n_g1++;
  state8_t hl=compress42_reg(cv1,ml);state8_t hr=compress42_reg(cv1,mr);
  u32 diff=0u,neq_m=0u;
  for(u32 i=0u;i<8u;i++)diff|=hl.w[i]^hr.w[i];
  for(u32 i=6u;i<16u;i++)neq_m|=ml.w[i]^mr.w[i];
  if(diff!=0u||neq_m==0u)return 0u;
  for(u32 i=0u;i<16u;i++){store_u32_be(&g_r42_out_m0[4u*i],b0.w[i]);store_u32_be(&g_r42_out_m1[4u*i],b0.w[i]);store_u32_be(&g_r42_out_m0[64u+4u*i],ml.w[i]);store_u32_be(&g_r42_out_m1[64u+4u*i],mr.w[i]);}
  g_r42_found=1u;return 1u;}
LOCAL_NOINLINE u32 confirm_candidate_r42(blk16_t b0,state8_t cv1,u32 ci){
  u32 a9=g_c_S6_0[ci],a8=g_c_S6_1[ci],a7=g_c_S6_2[ci],a6=g_c_S6_3[ci];
  u32 a5=g_c_S6_4[ci]-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=g_c_S6_5[ci]-a8+S0(a7)+MAJ(a7,a6,a5);
  u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
  blk16_t ml;
#define _RB(rk,kval,tgt) do{u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=(tgt)-t2,wr=t1-sh-S1(se)-CH(se,sf,sg)-(kval);ml.w[(rk)]=wr;sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));}while(0)
  _RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
  u32 w16=s1(g_c_WL_14[ci])+g_c_WL_9[ci]+s0(ml.w[1])+ml.w[0],w16_core=g_c_W16[ci];
  if(w16!=w16_core)return 0u;
  return confirm_full_r42(b0,cv1,ml,w16_core,ci);}

#define R42_BKT_B      128u
#define R42_BKT_C      5u
#define R42_BKT_O      20u
#define R42_BKT_SLOTS  660u
#define R42_BKT_NW     11u

ALWAYS_INLINE u32 bool_add_u8_cmp_s1(u64 *acc, u32 cnt) { u64 v = *acc + (u64)cnt; if (v >= R42_CAP_S1_MACRO) { *acc = R42_CAP_S1_MACRO; return 0u; } *acc = v; return 1u; }
ALWAYS_INLINE u32 bool_add_u8_cmp_s2(u64 *acc, u32 cnt) { u64 v = *acc + (u64)cnt; if (v >= R42_CAP_S2_MACRO) { *acc = R42_CAP_S2_MACRO; return 0u; } *acc = v; return 1u; }
ALWAYS_INLINE u32 bool_add_u8_cmp_s3(u64 *acc, u32 cnt) { u64 v = *acc + (u64)cnt; if (v >= R42_CAP_S3_MACRO) { *acc = R42_CAP_S3_MACRO; return 0u; } *acc = v; return 1u; }
ALWAYS_INLINE u32 bool_inc_cmp_s4a(u64 *acc) { u64 v = *acc + 1ULL; if (v >= R42_CAP_S4A_MACRO) { *acc = R42_CAP_S4A_MACRO; return 0u; } *acc = v; return 1u; }
ALWAYS_INLINE u32 bool_inc_cmp_s4b(u64 *acc) { u64 v = *acc + 1ULL; if (v >= R42_CAP_S4B_MACRO) { *acc = R42_CAP_S4B_MACRO; return 0u; } *acc = v; return 1u; }
ALWAYS_INLINE u32 bool_inc_cmp_s4c(u64 *acc) { u64 v = *acc + 1ULL; if (v >= R42_CAP_S4C_MACRO) { *acc = R42_CAP_S4C_MACRO; return 0u; } *acc = v; return 1u; }
_Static_assert(R42_MAX_CORES <= 255u, "8-bit n1_loc/n2_loc/n3_loc requires M_max <= 255");
_Static_assert(R42_CAP_S1_MACRO <= 0x3ffffffffffULL, "CAP_S1 exceeds 42b mask");
_Static_assert(R42_CAP_S2_MACRO <= 0x1ffffffffffULL, "CAP_S2 exceeds 41b mask");
_Static_assert(R42_CAP_S3_MACRO <= 0x3fffffffffULL,  "CAP_S3 exceeds 38b mask");
_Static_assert(R42_CAP_S4A_MACRO <= 0x1fffffffffULL, "CAP_S4A exceeds 37b mask");
_Static_assert(R42_CAP_S4B_MACRO <= 0x3ffffffffULL,  "CAP_S4B exceeds 34b mask");
_Static_assert(R42_CAP_S4C_MACRO <= 0x7fffffffULL,   "CAP_S4C exceeds 31b mask");

/* ALWAYS_INLINE eliminates the K_f=2, 26-arg (2,694 g/call -> 0 g/call!) uframe trap! */
ALWAYS_INLINE u32 s3_to_s4c_dw7z(
    const r42_v10_r41_in_t *in, u32 a3_lo15, u32 c15,
    u32 *a3_15_ok, u32 *c21_c, u32 *a3_21_ok, u32 *c25_c, u32 *a3_25_ok, u32 *a3_full,
    u32 nb42, u32 cg, u32 mx, u32 ncb, u32 cx, u32 c6e,
    u32 cs3, u32 bs3, u32 w5, u32 w8, u32 w10, u32 w12, u32 w13,
    u32 fam, u32 b1, u32 u2, u32 sgp0) {
  if (!*a3_15_ok) {
    u32 c21 = 0u;
    *a3_full = a3_lo15 | r42_v10_r41_s15_21(in->a, in->b, in->c, in->e, in->f, in->g, in->h, in->w39, in->w34, in->w26, in->w25, c15, &c21);
    *c21_c = c21; *a3_15_ok = 1u;
  }
  u32 cs4a = 0u, bs4a = 0u, f16 = 0u;
  if (bool_dw7z_s4a(*a3_full, nb42, *a3_full, cg, mx, ncb, cx, c6e, cs3, bs3, fam, &cs4a, &bs4a, &f16) && bool_inc_cmp_s4b(&g_macro_n_s4b)) {
    if (!*a3_21_ok) {
      u32 c25 = 0u;
      *a3_full |= r42_v10_r41_s21_25(in->a, in->b, in->c, in->e, in->f, in->g, in->h, in->w39, in->w34, in->w26, in->w25, *c21_c, &c25);
      *c25_c = c25; *a3_21_ok = 1u;
    }
    u32 w0 = (c6e ^ nb42 ^ (mx & *a3_full) ^ (ncb ^ (cx & sgp0))) & 1u;
    u32 cs4b = 0u, bs4b = 0u;
    if (bool_dw7z_s4b(*a3_full, nb42, *a3_full, cg, mx, ncb, cx, c6e, cs4a, bs4a, w0, w10, w12, f16, fam, u2, &cs4b, &bs4b) && bool_inc_cmp_s4c(&g_macro_n_s4c)) {
      if (!*a3_25_ok) {
        *a3_full |= r42_v10_r41_s25_32(in->a, in->b, in->c, in->e, in->f, in->g, in->h, in->w39, in->w34, in->w26, in->w25, *c25_c);
        *a3_25_ok = 1u;
      }
      return bool_dw7z_s4c(*a3_full, nb42, *a3_full, cg, mx, ncb, cx, c6e, cs4b, bs4b, w5, w8, w10, w13, f16, fam, b1, u2);
    }
  }
  return 0u;
}
LOCAL_NOINLINE u32 check_w7_hit_r42_dw7z(blk16_t b0, const r42_v10_r41_in_t *in, u32 a3, u32 ci) {
  if (ci < g_ncores && g_macro_n_w7 < R42_CAP_W7_MACRO) {
    g_macro_n_w7++; g_macro_w7_open = (u32)(g_macro_n_w7 < R42_CAP_W7_MACRO);
    if (g_macro_n_w7p < R42_CAP_W7P_MACRO) {
      g_macro_n_w7p++;
      u32 sg_f = a3 + g_c_CGIV[ci];
      u32 maj_f = g_c_M54X[ci] & a3;
      u32 ch_f = (~g_c_CH54B[ci]) ^ (g_c_CH54X[ci] & sg_f);
      u32 bi = (u32)g_c_B01[ci];
      u32 fam=(bi>>4u)&1u, u0=(bi>>3u)&1u, u1=(bi>>2u)&1u, u2=(bi>>1u)&1u, u3=bi&1u;
      u32 fv_w = (fam ? 0u : R42_DW7Z_FV_BASE_0) ^ (u0 << 24u) ^ (u1 << 22u) ^ (u2 << 20u) ^ (u3 << 18u);
      u32 b42 = in->a;
      u32 w6p = (g_c_C6B[ci] - 2u + fv_w) - b42 + maj_f - ch_f;
      u32 d15_w = (fam ? 0x7eac3e80u : 0x7eabc180u) + (u0 << 25u) + (u1 << 23u) + (u2 << 21u) + (u3 << 19u);
      u32 d6_w = 0u - d15_w;
      if (ds0_add(w6p, d6_w) == R42_NEG_DW14 && g_macro_n_f67 < R42_CAP_F67_MACRO) {
        g_macro_n_f67++;
        b0.w[15] = in->w15;
        state8_t iv = {{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};
        state8_t cv1 = compress42_reg(iv, b0);
        if (confirm_candidate_r42(b0, cv1, ci)) return 1u;
      }
    }
  }
  return 0u;
}
LOCAL_NOINLINE void dw7z_pack_bkt_b128(void) {
  for (u32 wi = 0u; wi < R42_BKT_NW; wi++) { g_bkt_live[wi]=0ULL; g_bkt_u0[wi]=0ULL; g_bkt_u1[wi]=0ULL; g_bkt_u2[wi]=0ULL; g_bkt_fam[wi]=0ULL; }
  u8 cnt[R42_BKT_B]; for (u32 bk = 0u; bk < R42_BKT_B; bk++) cnt[bk] = 0u;
  u32 ovf = 0u;
  for (u32 ci = 0u; ci < g_ncores; ci++) {
    u32 bk = g_c_CGIV[ci] & (R42_BKT_B - 1u), sl;
    if ((u32)cnt[bk] < R42_BKT_C) { sl = bk * R42_BKT_C + (u32)cnt[bk]; cnt[bk] = (u8)(cnt[bk] + 1u); }
    else if (ovf < R42_BKT_O) { sl = R42_BKT_B * R42_BKT_C + ovf; ovf++; }
    else continue;
    g_bkt_C6B[sl]   = g_c_C6B[ci];
    g_bkt_CGIV[sl]  = g_c_CGIV[ci];
    g_bkt_M54X[sl]  = g_c_M54X[ci];
    g_bkt_CH54B[sl] = g_c_CH54B[ci];
    g_bkt_CH54X[sl] = g_c_CH54X[ci];
    g_bkt_orig[sl]  = (u8)ci;
    u32 kw = sl >> 6u, sh = sl & 63u, bi = (u32)g_c_B01[ci];
    g_bkt_live[kw] |= (1ULL << sh);
    if ((bi >> 4u) & 1u) g_bkt_fam[kw] |= (1ULL << sh);
    if ((bi >> 3u) & 1u) g_bkt_u0[kw] |= (1ULL << sh);
    if ((bi >> 2u) & 1u) g_bkt_u1[kw] |= (1ULL << sh);
    if ((bi >> 1u) & 1u) g_bkt_u2[kw] |= (1ULL << sh);
  }
}
LOCAL_NOINLINE u32 run_window_r42(void) {
  u32 _c0 = g_p2_b0_c0 + 1u, _cy0 = (u32)(_c0 == 0u), _c1 = g_p2_b0_c1 + _cy0, _cy1 = _cy0 & (u32)(_c1 == 0u), _c2 = g_p2_b0_c2 + _cy1;
  g_p2_b0_c0 = _c0; g_p2_b0_c1 = _c1; g_p2_b0_c2 = _c2;
  blk16_t b0;
  r42_v10_init_b0(_c0, _c1, _c2, b0.w);
  r42_v10_hoist_t ho;
  r42_v10_hoist_r15(b0.w, &ho);
  u32 w15_lo = 0u;
  do {
    r42_v10_r41_in_t st8[8];
    r42_v10_eval_8lanes_t3(&ho, w15_lo, st8);
    for (u32 q = 0u; q < 8u; q++) {
      const r42_v10_r41_in_t *in = &st8[q];
      u32 c15 = 0u;
      u32 a3_lo15 = r42_v10_r41_lo15(in->a, in->b, in->c, in->e, in->f, in->g, in->h, in->w39, in->w34, in->w26, in->w25, &c15);
      u32 nb42 = in->nb42;
      u32 a3_15_ok = 0u, c21_c = 0u, a3_21_ok = 0u, c25_c = 0u, a3_25_ok = 0u, a3_full = a3_lo15;
      u32 n1_loc = 0u, n2_loc = 0u, n3_loc = 0u;
      u64 hit[R42_BKT_NW] = {0ULL,0ULL,0ULL,0ULL,0ULL,0ULL,0ULL,0ULL,0ULL,0ULL,0ULL};
#define _DW_BS(s) do { \
  u32 _ca3=0u,_k4=0u,_cr=0u,_m4=0u,_n4=0u,_c6e=g_bkt_C6B[s]; \
  if (((g_bkt_live[(s)>>6u] >> ((s)&63u)) & 1ULL) && \
      bool_dw7z_s0_bkt(a3_lo15, nb42, g_bkt_M54X[s], g_bkt_CH54B[s], g_bkt_CH54X[s], _c6e, sgp, &_ca3, &_k4, &_cr, &_m4, &_n4)) { \
    n1_loc += (u32)(n1_loc < 255u); u32 _cs1=0u,_w5=0u; \
    if (bool_dw7z_s1_pc_b128(a3_lo15, nb42, a3_lo15, g_bkt_CGIV[s], g_bkt_M54X[s], g_bkt_CH54B[s], g_bkt_CH54X[s], _c6e, sc7, sgp, _ca3, _k4, _cr, _m4, _n4, &_cs1, &_w5)) { \
      n2_loc += (u32)(n2_loc < 255u); u32 _cs2=0u,_cls=0u,_w8=0u,_w10=0u; \
      u32 _kw=(s)>>6u,_sh=(s)&63u; \
      u32 _fam=(u32)((g_bkt_fam[_kw]>>_sh)&1ULL), _u1=(u32)((g_bkt_u1[_kw]>>_sh)&1ULL), _u2=(u32)((g_bkt_u2[_kw]>>_sh)&1ULL), _b1=_u1^_fam; \
      if (bool_dw7z_s2(a3_lo15, nb42, a3_lo15, g_bkt_CGIV[s], g_bkt_M54X[s], g_bkt_CH54B[s], g_bkt_CH54X[s], _c6e, _cs1, _w5, _fam, _b1, _u2, &_cs2, &_cls, &_w8, &_w10)) { \
        u32 _u0=(u32)((g_bkt_u0[_kw]>>_sh)&1ULL), _cs3=0u,_bs3=0u,_w12=0u,_w13=0u; \
        if (bool_dw7z_s3(a3_lo15, nb42, a3_lo15, g_bkt_CGIV[s], g_bkt_M54X[s], g_bkt_CH54B[s], g_bkt_CH54X[s], _c6e, _cs2, _cls, _w5, _w8, _w10, _fam, _u0, _u2, &_cs3, &_bs3, &_w12, &_w13)) { \
          n3_loc += (u32)(n3_loc < 255u); \
          if (bool_inc_cmp_s4a(&g_macro_n_s4a)) { \
            if (s3_to_s4c_dw7z(in, a3_lo15, c15, &a3_15_ok, &c21_c, &a3_21_ok, &c25_c, &a3_25_ok, &a3_full, nb42, g_bkt_CGIV[s], g_bkt_M54X[s], g_bkt_CH54B[s], g_bkt_CH54X[s], _c6e, _cs3, _bs3, _w5, _w8, _w10, _w12, _w13, _fam, _b1, _u2, sgp&1u)) \
              hit[_kw] |= (1ULL << _sh); \
          } \
        } \
      } \
    } \
  } \
} while (0)
      for (u32 bk = 0u; bk < R42_BKT_B; bk++) {
        u32 _x = (a3_lo15 & 0x7fu) + bk, sgp = _x & 0x7fu, sc7 = (_x >> 7u) & 1u;
        u32 sb = bk * R42_BKT_C;
        _DW_BS(sb + 0u); _DW_BS(sb + 1u); _DW_BS(sb + 2u); _DW_BS(sb + 3u); _DW_BS(sb + 4u);
      }
#undef _DW_BS
#define _DW_OV(s) do { \
  u32 _sc5=0u,_ca3=0u,_k4=0u,_cr=0u,_m4=0u,_n4=0u,_c6e=g_bkt_C6B[s]; \
  if (((g_bkt_live[(s)>>6u] >> ((s)&63u)) & 1ULL) && \
      bool_dw7z_s0_nobkt(a3_lo15, nb42, a3_lo15, g_bkt_CGIV[s], g_bkt_M54X[s], g_bkt_CH54B[s], g_bkt_CH54X[s], _c6e, &_sc5, &_ca3, &_k4, &_cr, &_m4, &_n4)) { \
    n1_loc += (u32)(n1_loc < 255u); u32 _cs1=0u,_w5=0u; \
    if (bool_dw7z_s1_pc_nobkt(a3_lo15, nb42, a3_lo15, g_bkt_CGIV[s], g_bkt_M54X[s], g_bkt_CH54B[s], g_bkt_CH54X[s], _c6e, _sc5, 0u, _ca3, _k4, _cr, _m4, _n4, &_cs1, &_w5)) { \
      n2_loc += (u32)(n2_loc < 255u); u32 _cs2=0u,_cls=0u,_w8=0u,_w10=0u; \
      u32 _kw=(s)>>6u,_sh=(s)&63u; \
      u32 _fam=(u32)((g_bkt_fam[_kw]>>_sh)&1ULL), _u1=(u32)((g_bkt_u1[_kw]>>_sh)&1ULL), _u2=(u32)((g_bkt_u2[_kw]>>_sh)&1ULL), _b1=_u1^_fam; \
      if (bool_dw7z_s2(a3_lo15, nb42, a3_lo15, g_bkt_CGIV[s], g_bkt_M54X[s], g_bkt_CH54B[s], g_bkt_CH54X[s], _c6e, _cs1, _w5, _fam, _b1, _u2, &_cs2, &_cls, &_w8, &_w10)) { \
        u32 _u0=(u32)((g_bkt_u0[_kw]>>_sh)&1ULL), _cs3=0u,_bs3=0u,_w12=0u,_w13=0u; \
        if (bool_dw7z_s3(a3_lo15, nb42, a3_lo15, g_bkt_CGIV[s], g_bkt_M54X[s], g_bkt_CH54B[s], g_bkt_CH54X[s], _c6e, _cs2, _cls, _w5, _w8, _w10, _fam, _u0, _u2, &_cs3, &_bs3, &_w12, &_w13)) { \
          n3_loc += (u32)(n3_loc < 255u); \
          if (bool_inc_cmp_s4a(&g_macro_n_s4a)) { \
            if (s3_to_s4c_dw7z(in, a3_lo15, c15, &a3_15_ok, &c21_c, &a3_21_ok, &c25_c, &a3_25_ok, &a3_full, nb42, g_bkt_CGIV[s], g_bkt_M54X[s], g_bkt_CH54B[s], g_bkt_CH54X[s], _c6e, _cs3, _bs3, _w5, _w8, _w10, _w12, _w13, _fam, _b1, _u2, (a3_lo15^g_bkt_CGIV[s])&1u)) \
              hit[_kw] |= (1ULL << _sh); \
          } \
        } \
      } \
    } \
  } \
} while (0)
      for (u32 _s = R42_BKT_B * R42_BKT_C; _s < R42_BKT_SLOTS; _s++) { _DW_OV(_s); }
#undef _DW_OV
      u32 _s1_ok = bool_add_u8_cmp_s1(&g_macro_n_s1, n1_loc);
      u32 _s2_ok = bool_add_u8_cmp_s2(&g_macro_n_s2, n2_loc);
      u32 _s3_ok = bool_add_u8_cmp_s3(&g_macro_n_s3, n3_loc);
      if (!(_s1_ok & _s2_ok & _s3_ok)) return 0u;
      u64 any_h = hit[0]|hit[1]|hit[2]|hit[3]|hit[4]|hit[5]|hit[6]|hit[7]|hit[8]|hit[9]|hit[10];
      if (any_h != 0ULL && g_macro_w7_open) {
        if (!a3_25_ok) {
          if (!a3_15_ok) { u32 c21=0u; a3_full=a3_lo15|r42_v10_r41_s15_21(in->a,in->b,in->c,in->e,in->f,in->g,in->h,in->w39,in->w34,in->w26,in->w25,c15,&c21); c21_c=c21; a3_15_ok=1u; }
          if (!a3_21_ok) { u32 c25=0u; a3_full|=r42_v10_r41_s21_25(in->a,in->b,in->c,in->e,in->f,in->g,in->h,in->w39,in->w34,in->w26,in->w25,c21_c,&c25); c25_c=c25; a3_21_ok=1u; }
          a3_full |= r42_v10_r41_s25_32(in->a,in->b,in->c,in->e,in->f,in->g,in->h,in->w39,in->w34,in->w26,in->w25,c25_c);
          a3_25_ok = 1u;
        }
        for (u32 hw = 0u; hw < R42_BKT_NW && g_macro_w7_open; hw++) {
          u64 m = hit[hw];
          while (m && g_macro_w7_open) {
            u32 sh = bool_ctz64(m); m &= m - 1ULL;
            u32 ci = (u32)g_bkt_orig[(hw << 6u) + sh];
            if (check_w7_hit_r42_dw7z(b0, in, a3_full, ci)) return 1u;
          }
        }
      }
    }
    w15_lo++;
  } while (w15_lo < (1u << 29u));
  return 0u;
}
LOCAL_NOINLINE u32 phase2_online_r42(void) {
  turboshake128_block_1344();
  g_p2_b0_c0 = (u32)g_ts_0; g_p2_b0_c1 = (u32)(g_ts_0 >> 32u); g_p2_b0_c2 = (u32)g_ts_1;
  const u64 lim_hi = R42_G_MACRO_HI, lim_lo = R42_G_MACRO_LO;
  u64 hi = 0ULL, lo = 0ULL;
  while (hi < lim_hi || (hi == lim_hi && lo < lim_lo)) {
    dw7z_pack_bkt_b128();
    g_macro_n_w7 = 0u; g_macro_n_w7p = 0u; g_macro_n_f67 = 0u; g_macro_n_w16 = 0u; g_macro_n_g1 = 0u;
    g_macro_w7_open = (u32)(g_macro_n_w7 < R42_CAP_W7_MACRO);
    g_macro_n_s1 = 0ULL; g_macro_n_s2 = 0ULL; g_macro_n_s3 = 0ULL;
    g_macro_n_s4a = 0ULL; g_macro_n_s4b = 0ULL; g_macro_n_s4c = 0ULL;
    for (u32 kw = 0u; kw < R42_K_MACRO; kw++) { if (run_window_r42()) return 1u; }
    lo++; if (lo == 0ULL) hi++;
  }
  return 0u;
}
u32 r42_dw7z_32br_c5_attack(u32 coins0, u32 coins1, u32 coins2, u32 coins3, u32 coins4, u32 coins5, u32 coins6, u32 coins7) {
  preprocess_derive_attack_params();
  turboshake128_init_coins(coins0, coins1, coins2, coins3, coins4, coins5, coins6, coins7);
  g_ncores = 0u; g_r42_found = 0u;
  if (!phase1_collect_routeB_cores()) return 0u;
  return phase2_online_r42();
}
```

## Auto-Generated Source-Level Operation Census (`gcc -E -P`)
- **Source:** `r42_dw7z_32br_c5_m101.c` (SHA-256 `138babdf7aee6351a77df81a5a6a0958f1596636c7b0f355e2858c012d3641ac`), preprocessed `gcc -E -P -std=c99 -ffreestanding` (SHA-256 `d07787107dba1c28e3fe5f77046e96246b8e861f0d903149a2f31d65176b2de2`, `ptr_bits=32`). **Static syntactic upper-bound census per function body** (all macros expanded; `and` includes `&&`, `or` includes `||`, `eq` includes `==`/`!=`, `cmp` includes `<`/`<=`/`>`/`>=`, `sel` counts `?:`, `r`/`w` show `dyn/all` array subscripts where `dyn` excludes compile-time constant indices). `uframe = 3*(K_f-1)*W_a + 3*K_f*W_r + 3*K_f` (`0` for `always_inline` or `K_f=0`). **Exact anchor lines** map straight into `proof.md`.

### Table SC-1: Per-Function, Per-Op-Kind Source Census
| Function | Kind | C Lines | Proof Anchor | `add` | `sub` | `xor` | `and` | `or` | `eq` | `cmp` | `sel` | `r` (dyn/all) | `w` (dyn/all) | `uframe` (`K_f,W_a,W_r`) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `S0` | `always_inline` | `L317-L317` | `proof:576-576` | `0` | `0` | `2` | `0` | `3` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`37,32,32`) |
| `S1` | `always_inline` | `L317-L317` | `proof:576-576` | `0` | `0` | `2` | `0` | `3` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`51,32,32`) |
| `rl32_1` | `always_inline` | `L317-L317` | `proof:576-576` | `0` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`39,32,32`) |
| `rr32_1` | `always_inline` | `L317-L317` | `proof:576-576` | `0` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`26,32,32`) |
| `s0` | `always_inline` | `L317-L317` | `proof:576-576` | `0` | `0` | `2` | `0` | `2` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`73,32,32`) |
| `s1` | `always_inline` | `L317-L317` | `proof:576-576` | `0` | `0` | `2` | `0` | `2` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`63,32,32`) |
| `CH` | `always_inline` | `L318-L318` | `proof:577-577` | `0` | `0` | `2` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`39,96,32`) |
| `MAJ` | `always_inline` | `L318-L318` | `proof:577-577` | `0` | `0` | `0` | `2` | `2` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`32,96,32`) |
| `bit_u64_const` | `always_inline` | `L318-L319` | `proof:577-578` | `0` | `0` | `0` | `7` | `0` | `0` | `0` | `6` | `0/0` | `0/0` | `0` (`1,96,32`) |
| `ds0_add` | `always_inline` | `L318-L318` | `proof:577-577` | `1` | `1` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`29,64,32`) |
| `ds1_add` | `always_inline` | `L318-L318` | `proof:577-577` | `1` | `1` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`18,64,32`) |
| `sha256_round` | `always_inline` | `L319-L319` | `proof:578-578` | `7` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`80,320,0`) |
| `bool_turboshake128_1344` | `always_inline` | `L343-L346` | `proof:602-605` | `0` | `0` | `882` | `300` | `348` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,512,0`) |
| `turboshake128_init_coins` | `noinline` | `L346-L347` | `proof:605-606` | `0` | `0` | `0` | `0` | `4` | `0` | `0` | `0` | `0/0` | `0/0` | `3` (`1,256,0`) |
| `turboshake128_block_1344` | `noinline` | `L347-L348` | `proof:606-607` | `4` | `0` | `0` | `2` | `0` | `3` | `0` | `0` | `0/0` | `0/0` | `9` (`3,0,0`) |
| `compress42_reg` | `noinline` | `L353-L364` | `proof:612-623` | `86` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `6921` (`3,768,256`) |
| `store_u32_be` | `always_inline` | `L364-L364` | `proof:623-623` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/4` | `0` (`4,64,0`) |
| `bool_S0_64` | `always_inline` | `L368-L368` | `proof:627-627` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`17,32,32`) |
| `bool_bit_flip1` | `always_inline` | `L368-L368` | `proof:627-627` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`5,32,32`) |
| `bool_eq4_1` | `always_inline` | `L368-L368` | `proof:627-627` | `0` | `0` | `0` | `2` | `2` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc14` | `always_inline` | `L368-L368` | `proof:627-627` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc15` | `always_inline` | `L368-L368` | `proof:627-627` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc16` | `always_inline` | `L368-L368` | `proof:627-627` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_lfsr4` | `always_inline` | `L368-L368` | `proof:627-627` | `0` | `0` | `1` | `2` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`37,32,32`) |
| `bool_S1_64` | `always_inline` | `L369-L369` | `proof:628-628` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`9,32,32`) |
| `bool_el15_from_er15` | `always_inline` | `L379-L379` | `proof:638-638` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,32,32`) |
| `bool_pack_cx` | `always_inline` | `L379-L379` | `proof:638-638` | `0` | `0` | `0` | `2` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_pack_mid` | `always_inline` | `L379-L379` | `proof:638-638` | `0` | `0` | `0` | `3` | `2` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,96,32`) |
| `bool_s1_el15_from_er15` | `always_inline` | `L379-L379` | `proof:638-638` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,32,32`) |
| `bool_shr12_keep_x` | `always_inline` | `L379-L379` | `proof:638-638` | `0` | `0` | `0` | `2` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_adv_q` | `always_inline` | `L380-L380` | `proof:639-639` | `0` | `0` | `1` | `3` | `2` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc19` | `always_inline` | `L380-L380` | `proof:639-639` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc28` | `always_inline` | `L380-L380` | `proof:639-639` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc29` | `always_inline` | `L380-L380` | `proof:639-639` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_inc36` | `always_inline` | `L380-L380` | `proof:639-639` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,64`) |
| `bool_f13_step_k` | `always_inline` | `L381-L383` | `proof:640-642` | `0` | `0` | `38` | `38` | `11` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`64,96,32`) |
| `bool_f13_step_0` | `always_inline` | `L383-L383` | `proof:642-642` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_1` | `always_inline` | `L384-L384` | `proof:643-643` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_2` | `always_inline` | `L384-L384` | `proof:643-643` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_0` | `always_inline` | `L384-L384` | `proof:643-643` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_1` | `always_inline` | `L384-L384` | `proof:643-643` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_2` | `always_inline` | `L384-L384` | `proof:643-643` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_3` | `always_inline` | `L385-L385` | `proof:644-644` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_4` | `always_inline` | `L385-L385` | `proof:644-644` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_5` | `always_inline` | `L385-L385` | `proof:644-644` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_3` | `always_inline` | `L385-L385` | `proof:644-644` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_4` | `always_inline` | `L385-L385` | `proof:644-644` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_6` | `always_inline` | `L386-L386` | `proof:645-645` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_7` | `always_inline` | `L386-L386` | `proof:645-645` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_5` | `always_inline` | `L386-L386` | `proof:645-645` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_6` | `always_inline` | `L386-L386` | `proof:645-645` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_7` | `always_inline` | `L386-L386` | `proof:645-645` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_10` | `always_inline` | `L387-L387` | `proof:646-646` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_8` | `always_inline` | `L387-L387` | `proof:646-646` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_9` | `always_inline` | `L387-L387` | `proof:646-646` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_8` | `always_inline` | `L387-L387` | `proof:646-646` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_9` | `always_inline` | `L387-L387` | `proof:646-646` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_11` | `always_inline` | `L388-L388` | `proof:647-647` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_12` | `always_inline` | `L388-L388` | `proof:647-647` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_10` | `always_inline` | `L388-L388` | `proof:647-647` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_11` | `always_inline` | `L388-L388` | `proof:647-647` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_12` | `always_inline` | `L388-L388` | `proof:647-647` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_13` | `always_inline` | `L389-L389` | `proof:648-648` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_14` | `always_inline` | `L389-L389` | `proof:648-648` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_15` | `always_inline` | `L389-L389` | `proof:648-648` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_13` | `always_inline` | `L389-L389` | `proof:648-648` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_14` | `always_inline` | `L389-L389` | `proof:648-648` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_16` | `always_inline` | `L390-L390` | `proof:649-649` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_17` | `always_inline` | `L390-L390` | `proof:649-649` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_15` | `always_inline` | `L390-L390` | `proof:649-649` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_16` | `always_inline` | `L390-L390` | `proof:649-649` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_17` | `always_inline` | `L390-L390` | `proof:649-649` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_18` | `always_inline` | `L391-L391` | `proof:650-650` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_19` | `always_inline` | `L391-L391` | `proof:650-650` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_20` | `always_inline` | `L391-L391` | `proof:650-650` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_18` | `always_inline` | `L391-L391` | `proof:650-650` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_19` | `always_inline` | `L391-L391` | `proof:650-650` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_21` | `always_inline` | `L392-L392` | `proof:651-651` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_22` | `always_inline` | `L392-L392` | `proof:651-651` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_20` | `always_inline` | `L392-L392` | `proof:651-651` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_21` | `always_inline` | `L392-L392` | `proof:651-651` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_22` | `always_inline` | `L392-L392` | `proof:651-651` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_23` | `always_inline` | `L393-L393` | `proof:652-652` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_24` | `always_inline` | `L393-L393` | `proof:652-652` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_25` | `always_inline` | `L393-L393` | `proof:652-652` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_23` | `always_inline` | `L393-L393` | `proof:652-652` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_24` | `always_inline` | `L393-L393` | `proof:652-652` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_26` | `always_inline` | `L394-L394` | `proof:653-653` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_27` | `always_inline` | `L394-L394` | `proof:653-653` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_25` | `always_inline` | `L394-L394` | `proof:653-653` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_26` | `always_inline` | `L394-L394` | `proof:653-653` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_27` | `always_inline` | `L394-L394` | `proof:653-653` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_28` | `always_inline` | `L395-L395` | `proof:654-654` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_29` | `always_inline` | `L395-L395` | `proof:654-654` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_30` | `always_inline` | `L395-L395` | `proof:654-654` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_28` | `always_inline` | `L395-L395` | `proof:654-654` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_29` | `always_inline` | `L395-L395` | `proof:654-654` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_31` | `always_inline` | `L396-L396` | `proof:655-655` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_f13_step_w_30` | `always_inline` | `L396-L396` | `proof:655-655` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_f13_step_w_31` | `always_inline` | `L396-L396` | `proof:655-655` | `0` | `0` | `0` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bw_lsb_step_u32` | `always_inline` | `L401-L404` | `proof:660-663` | `0` | `0` | `10` | `32` | `20` | `1` | `0` | `8` | `0/0` | `0/0` | `0` (`4,384,64`) |
| `bw_lsb_rev_step_u32` | `always_inline` | `L405-L409` | `proof:664-668` | `0` | `0` | `8` | `49` | `21` | `1` | `0` | `8` | `0/0` | `0/0` | `0` (`2,384,64`) |
| `bw_step1_free_u32` | `always_inline` | `L409-L411` | `proof:668-670` | `0` | `0` | `4` | `23` | `3` | `0` | `0` | `13` | `0/0` | `0/0` | `0` (`1,480,480`) |
| `bw_stream_init` | `always_inline` | `L411-L412` | `proof:670-671` | `0` | `0` | `2` | `4` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,416,480`) |
| `bitwave_lsb_exists_full` | `noinline` | `L412-L414` | `proof:671-673` | `1` | `0` | `0` | `0` | `0` | `1` | `1` | `1` | `0/0` | `0/0` | `1446` (`2,416,32`) |
| `extract_lsbeq_fiber` | `noinline` | `L414-L444` | `proof:673-703` | `22` | `9` | `14` | `81` | `12` | `7` | `9` | `28` | `4/6` | `5/8` | `1926` (`2,576,32`) |
| `find_rch_exact` | `noinline` | `L445-L485` | `proof:704-744` | `16` | `22` | `6` | `61` | `9` | `14` | `8` | `0` | `7/10` | `6/11` | `1446` (`2,288,96`) |
| `scan_ch_s0_all` | `noinline` | `L485-L530` | `proof:744-789` | `40` | `21` | `12` | `43` | `17` | `5` | `22` | `0` | `24/25` | `16/19` | `1254` (`2,352,32`) |
| `count_f7_v16` | `noinline` | `L530-L532` | `proof:789-791` | `0` | `0` | `0` | `0` | `0` | `1` | `0` | `0` | `0/0` | `0/0` | `483` (`1,32,160`) |
| `verify_phase1_core_r42` | `noinline` | `L532-L551` | `proof:791-810` | `93` | `32` | `28` | `31` | `42` | `4` | `0` | `2` | `4/170` | `0/74` | `867` (`1,96,288`) |
| `phase1_close_f14_survivor` | `noinline` | `L551-L588` | `proof:810-847` | `44` | `152` | `6` | `17` | `1` | `8` | `14` | `3` | `3/37` | `0/0` | `99` (`1,0,32`) |
| `pp_popcnt32` | `always_inline` | `L589-L589` | `proof:848-848` | `4` | `1` | `0` | `5` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`5,32,32`) |
| `pp_xs32` | `always_inline` | `L589-L589` | `proof:848-848` | `0` | `0` | `3` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`13,32,32`) |
| `pp_naf_wt32` | `noinline` | `L590-L594` | `proof:849-853` | `5` | `3` | `0` | `4` | `0` | `0` | `2` | `1` | `0/0` | `0/0` | `99` (`1,32,32`) |
| `pp_signed_from_mask` | `noinline` | `L594-L597` | `proof:853-856` | `2` | `1` | `0` | `2` | `0` | `0` | `1` | `0` | `0/0` | `0/0` | `972` (`4,64,32`) |
| `pp_s0inv_ch` | `noinline` | `L597-L599` | `proof:856-858` | `1` | `0` | `2` | `1` | `0` | `0` | `1` | `0` | `0/0` | `0/0` | `99` (`1,32,32`) |
| `pp_hash` | `always_inline` | `L599-L599` | `proof:858-858` | `2` | `0` | `3` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`6,32,32`) |
| `pp_x3_get` | `noinline` | `L599-L601` | `proof:858-860` | `2` | `0` | `0` | `2` | `0` | `1` | `1` | `0` | `3/3` | `0/0` | `294` (`2,32,32`) |
| `pp_y3_get` | `noinline` | `L601-L603` | `proof:860-862` | `2` | `0` | `0` | `2` | `0` | `1` | `1` | `0` | `3/3` | `0/0` | `294` (`2,32,32`) |
| `pp_enum_dg` | `noinline/rec` | `L604-L610` | `proof:863-869` | `6` | `0` | `1` | `3` | `1` | `5` | `1` | `0` | `0/0` | `0/0` | `2994` (`6,160,32`) |
| `pp_f14_exact_sat` | `noinline` | `L611-L624` | `proof:870-883` | `7` | `1` | `4` | `21` | `3` | `4` | `3` | `0` | `3/3` | `4/4` | `99` (`1,128,32`) |
| `pp_find_w14_wit` | `noinline` | `L625-L625` | `proof:884-884` | `8` | `1` | `5` | `24` | `4` | `6` | `4` | `0` | `6/6` | `4/4` | `1554` (`6,64,32`) |
| `preprocess_derive_attack_params` | `noinline` | `L626-L717` | `proof:885-976` | `97` | `52` | `24` | `92` | `42` | `53` | `93` | `6` | `30/55` | `18/36` | `3` (`1,0,0`) |
| `bool_unpack_r42_outer_0` | `always_inline` | `L718-L718` | `proof:977-977` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_1` | `always_inline` | `L719-L719` | `proof:978-978` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_2` | `always_inline` | `L720-L720` | `proof:979-979` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_3` | `always_inline` | `L721-L721` | `proof:980-980` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_4` | `always_inline` | `L722-L722` | `proof:981-981` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_5` | `always_inline` | `L723-L723` | `proof:982-982` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_6` | `always_inline` | `L724-L724` | `proof:983-983` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_7` | `always_inline` | `L725-L725` | `proof:984-984` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_8` | `always_inline` | `L726-L726` | `proof:985-985` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `bool_unpack_r42_outer_9` | `always_inline` | `L727-L727` | `proof:986-986` | `0` | `0` | `0` | `42` | `40` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `f13_leaf_v13` | `noinline` | `L728-L733` | `proof:987-992` | `1` | `2` | `0` | `1` | `0` | `0` | `1` | `0` | `0/0` | `0/0` | `3` (`1,0,0`) |
| `dfs_f13_b18` | `noinline` | `L733-L733` | `proof:992-992` | `14` | `0` | `2` | `1` | `0` | `0` | `0` | `1` | `0/0` | `0/0` | `3` (`1,64,0`) |
| `dfs_f13_b17` | `noinline` | `L734-L734` | `proof:993-993` | `1` | `0` | `2` | `1` | `0` | `0` | `0` | `1` | `0/0` | `0/0` | `3` (`1,64,0`) |
| `dfs_f13_b7` | `noinline` | `L735-L735` | `proof:994-994` | `10` | `0` | `2` | `1` | `0` | `0` | `0` | `1` | `0/0` | `0/0` | `3` (`1,64,0`) |
| `dfs_f13_b2` | `noinline` | `L736-L736` | `proof:995-995` | `5` | `0` | `2` | `1` | `0` | `0` | `0` | `1` | `0/0` | `0/0` | `3` (`1,64,0`) |
| `dfs_f13_b0` | `always_inline` | `L737-L737` | `proof:996-996` | `2` | `0` | `2` | `1` | `0` | `0` | `0` | `1` | `0/0` | `0/0` | `0` (`1,64,0`) |
| `eq17_leaf_v13` | `always_inline` | `L738-L740` | `proof:997-999` | `6` | `31` | `2` | `13` | `0` | `0` | `1` | `1` | `0/12` | `0/0` | `0` (`1,0,0`) |
| `bool_add_b21` | `always_inline` | `L741-L741` | `proof:1000-1000` | `0` | `0` | `11` | `23` | `11` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_add_b25` | `always_inline` | `L742-L742` | `proof:1001-1001` | `0` | `0` | `7` | `15` | `7` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_w1_adv_00_r` | `always_inline` | `L744-L752` | `proof:1003-1011` | `0` | `0` | `21` | `35` | `20` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,896,32`) |
| `bool_w1_adv_10_r` | `always_inline` | `L753-L763` | `proof:1012-1022` | `0` | `0` | `33` | `33` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,1024,32`) |
| `bool_w1_adv_01_r` | `always_inline` | `L764-L777` | `proof:1023-1036` | `0` | `0` | `49` | `39` | `24` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,1280,32`) |
| `bool_w1_adv_11_r` | `always_inline` | `L778-L791` | `proof:1037-1050` | `0` | `0` | `55` | `37` | `26` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,1280,32`) |
| `bool_w1_gm12` | `always_inline` | `L792-L795` | `proof:1051-1054` | `0` | `0` | `12` | `11` | `1` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_w1_adv_ex1` | `always_inline` | `L796-L804` | `proof:1055-1063` | `0` | `0` | `33` | `37` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,1024,32`) |
| `opt_adv_00_r` | `always_inline` | `L899-L907` | `proof:1158-1166` | `0` | `0` | `20` | `36` | `20` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`10,896,32`) |
| `opt_adv_10_r` | `always_inline` | `L908-L918` | `proof:1167-1177` | `0` | `0` | `32` | `34` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`10,1024,32`) |
| `opt_adv_01_r` | `always_inline` | `L919-L930` | `proof:1178-1189` | `0` | `0` | `38` | `32` | `24` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`10,1152,32`) |
| `opt_adv_11_r` | `always_inline` | `L931-L942` | `proof:1190-1201` | `0` | `0` | `50` | `30` | `28` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`10,1216,32`) |
| `opt_adv_ex1_gen` | `always_inline` | `L947-L956` | `proof:1206-1215` | `0` | `0` | `32` | `38` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`12,1024,32`) |
| `opt_adv_ex1_u16_0` | `always_inline` | `L957-L966` | `proof:1216-1225` | `0` | `0` | `20` | `38` | `22` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`11,992,32`) |
| `opt_adv_ex1_u16_1` | `always_inline` | `L967-L976` | `proof:1226-1235` | `0` | `0` | `20` | `34` | `26` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`14,992,32`) |
| `dfs_dw7z_32br_flat` | `noinline` | `L1136-L1280` | `proof:1395-1539` | `66` | `10` | `1873` | `1584` | `247` | `42` | `62` | `10` | `0/0` | `0/0` | `3` (`1,32,0`) |
| `bool_eval_outer_r42` | `always_inline` | `L1318-L1326` | `proof:1577-1585` | `15` | `64` | `41` | `20` | `10` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,0,0`) |
| `phase1_eval_outer` | `noinline` | `L1326-L1326` | `proof:1585-1585` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `3` (`1,0,0`) |
| `phase1_run_subwindow` | `noinline` | `L1331-L1334` | `proof:1590-1593` | `2` | `0` | `0` | `0` | `8` | `0` | `10` | `0` | `0/0` | `0/0` | `3` (`1,0,0`) |
| `phase1_run_window` | `noinline` | `L1336-L1339` | `proof:1595-1598` | `1` | `0` | `0` | `0` | `1` | `0` | `2` | `0` | `0/0` | `0/0` | `99` (`1,0,32`) |
| `phase1_collect_routeB_cores` | `noinline` | `L1339-L1343` | `proof:1598-1602` | `2` | `0` | `0` | `1` | `1` | `2` | `3` | `1` | `0/0` | `0/0` | `99` (`1,0,32`) |
| `bool_add_const32_k` | `always_inline` | `L1344-L1344` | `proof:1603-1603` | `1` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,64,32`) |
| `bool_s0_61` | `always_inline` | `L1344-L1344` | `proof:1603-1603` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_s1_54` | `always_inline` | `L1344-L1344` | `proof:1603-1603` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_ctz64` | `always_inline` | `L1345-L1353` | `proof:1604-1612` | `0` | `1` | `0` | `7` | `6` | `6` | `0` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `r42_v10_parity32` | `always_inline` | `L1438-L1441` | `proof:1697-1700` | `0` | `0` | `5` | `1` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,32,32`) |
| `r42_v10_s0_inv` | `always_inline` | `L1442-L1456` | `proof:1701-1715` | `1` | `0` | `0` | `1` | `1` | `0` | `1` | `0` | `0/0` | `0/0` | `0` (`2,32,32`) |
| `r42_v10_r41_lo15` | `always_inline` | `L1460-L2303` | `proof:1719-2562` | `0` | `0` | `458` | `677` | `140` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`2,384,32`) |
| `r42_v10_r41_s15_21` | `always_inline` | `L2305-L2651` | `proof:2564-2910` | `0` | `0` | `182` | `283` | `57` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`3,416,32`) |
| `r42_v10_r41_s21_25` | `always_inline` | `L2653-L2882` | `proof:2912-3141` | `0` | `0` | `119` | `188` | `39` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`3,416,32`) |
| `r42_v10_r41_s25_32` | `always_inline` | `L2884-L3222` | `proof:3143-3481` | `0` | `0` | `192` | `286` | `51` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`3,384,32`) |
| `r42_v10_init_b0` | `always_inline` | `L3234-L3254` | `proof:3493-3513` | `8` | `37` | `24` | `0` | `24` | `0` | `1` | `1` | `0/0` | `0/0` | `0` (`1,96,0`) |
| `r42_v10_hoist_r15` | `always_inline` | `L3256-L3278` | `proof:3515-3537` | `20` | `15` | `18` | `7` | `16` | `0` | `1` | `0` | `1/5` | `0/0` | `0` (`1,32,0`) |
| `r42_v10_eval_lane_from_hoist` | `always_inline` | `L3288-L3341` | `proof:3547-3600` | `204` | `208` | `256` | `50` | `208` | `0` | `0` | `0` | `0/22` | `0/0` | `0` (`1,128,0`) |
| `r42_v10_eval_8lanes_t3` | `always_inline` | `L3345-L3363` | `proof:3604-3622` | `2` | `1` | `0` | `1` | `1` | `0` | `1` | `0` | `0/0` | `0/0` | `0` (`1,64,0`) |
| `r42_v10_eval_a3_full_via_slices` | `always_inline` | `L3366-L3373` | `proof:3625-3632` | `0` | `0` | `0` | `0` | `3` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,32,32`) |
| `bool_dw7z_s0_bkt` | `always_inline` | `L3419-L3441` | `proof:3678-3700` | `0` | `0` | `25` | `51` | `12` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`6,384,32`) |
| `bool_dw7z_s0_nobkt` | `always_inline` | `L3443-L3455` | `proof:3702-3714` | `0` | `0` | `9` | `19` | `8` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,448,32`) |
| `bool_dw7z_s1_pc_nobkt` | `always_inline` | `L3457-L3487` | `proof:3716-3746` | `0` | `0` | `31` | `66` | `20` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,544,32`) |
| `bool_dw7z_s1_pc_b128` | `always_inline` | `L3489-L3516` | `proof:3748-3775` | `0` | `0` | `27` | `60` | `18` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`5,544,32`) |
| `bool_dw7z_s0_bkt_wl` | `always_inline` | `L3518-L3527` | `proof:3777-3786` | `3` | `0` | `6` | `13` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,320,32`) |
| `bool_dw7z_s0_nobkt_wl` | `always_inline` | `L3528-L3534` | `proof:3787-3793` | `1` | `0` | `0` | `4` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,384,32`) |
| `bool_dw7z_s1_pc_b128_wl` | `always_inline` | `L3535-L3548` | `proof:3794-3807` | `9` | `0` | `4` | `17` | `3` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,480,32`) |
| `bool_dw7z_s1_pc_nobkt_wl` | `always_inline` | `L3549-L3561` | `proof:3808-3820` | `9` | `0` | `4` | `15` | `2` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,448,32`) |
| `bool_dw7z_s2` | `always_inline` | `L3567-L3586` | `proof:3826-3845` | `6` | `0` | `17` | `27` | `7` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`6,544,32`) |
| `bool_dw7z_s3` | `always_inline` | `L3588-L3607` | `proof:3847-3866` | `6` | `0` | `11` | `22` | `5` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`6,640,32`) |
| `bool_dw7z_s4a` | `always_inline` | `L3609-L3625` | `proof:3868-3884` | `6` | `0` | `6` | `20` | `3` | `1` | `0` | `1` | `0/0` | `0/0` | `0` (`1,448,32`) |
| `bool_dw7z_s4b` | `always_inline` | `L3627-L3641` | `proof:3886-3900` | `6` | `0` | `11` | `21` | `4` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`1,576,32`) |
| `bool_dw7z_s4c` | `always_inline` | `L3643-L3658` | `proof:3902-3917` | `6` | `0` | `22` | `21` | `3` | `0` | `0` | `1` | `0/0` | `0/0` | `0` (`1,576,32`) |
| `confirm_full_r42` | `noinline` | `L3665-L3712` | `proof:3924-3971` | `47` | `41` | `6` | `13` | `7` | `9` | `6` | `1` | `1/1` | `0/0` | `99` (`1,1344,32`) |
| `confirm_candidate_r42` | `noinline` | `L3713-L3723` | `proof:3972-3982` | `13` | `32` | `0` | `0` | `0` | `1` | `0` | `0` | `0/0` | `0/0` | `99` (`1,800,32`) |
| `bool_add_u8_cmp_s1` | `always_inline` | `L3731-L3731` | `proof:3990-3990` | `1` | `0` | `0` | `0` | `0` | `0` | `1` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_add_u8_cmp_s2` | `always_inline` | `L3732-L3732` | `proof:3991-3991` | `1` | `0` | `0` | `0` | `0` | `0` | `1` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_add_u8_cmp_s3` | `always_inline` | `L3733-L3733` | `proof:3992-3992` | `1` | `0` | `0` | `0` | `0` | `0` | `1` | `0` | `0/0` | `0/0` | `0` (`1,64,32`) |
| `bool_inc_cmp_s4a` | `always_inline` | `L3734-L3734` | `proof:3993-3993` | `1` | `0` | `0` | `0` | `0` | `0` | `1` | `0` | `0/0` | `0/0` | `0` (`6,32,32`) |
| `bool_inc_cmp_s4b` | `always_inline` | `L3735-L3735` | `proof:3994-3994` | `1` | `0` | `0` | `0` | `0` | `0` | `1` | `0` | `0/0` | `0/0` | `0` (`1,32,32`) |
| `bool_inc_cmp_s4c` | `always_inline` | `L3736-L3736` | `proof:3995-3995` | `1` | `0` | `0` | `0` | `0` | `0` | `1` | `0` | `0/0` | `0/0` | `0` (`1,32,32`) |
| `s3_to_s4c_dw7z` | `always_inline` | `L3746-L3775` | `proof:4005-4034` | `0` | `0` | `4` | `5` | `3` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`6,832,32`) |
| `check_w7_hit_r42_dw7z` | `noinline` | `L3776-L3801` | `proof:4035-4060` | `10` | `5` | `5` | `9` | `0` | `1` | `5` | `2` | `0/0` | `0/0` | `99` (`1,608,32`) |
| `dw7z_pack_bkt_b128` | `noinline` | `L3802-L3824` | `proof:4061-4083` | `7` | `1` | `0` | `6` | `5` | `0` | `5` | `0` | `3/3` | `2/2` | `3` (`1,0,0`) |
| `run_window_r42` | `noinline` | `L3825-L3921` | `proof:4084-4180` | `148` | `1` | `7` | `64` | `19` | `3` | `23` | `0` | `7/18` | `6/6` | `99` (`1,0,32`) |
| `phase2_online_r42` | `noinline` | `L3922-L3937` | `proof:4181-4196` | `3` | `0` | `0` | `1` | `1` | `2` | `4` | `0` | `0/0` | `0/0` | `99` (`1,0,32`) |
| `r42_dw7z_32br_c5_attack` | `extern` | `L3938-L3944` | `proof:4197-4203` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0` | `0/0` | `0/0` | `0` (`0,256,32`) |
| **TOTAL (203 fns)** | — | — | — | `1105` | `746` | `4875` | `5371` | `2191` | `182` | `293` | `99` | `99/379` | `61/168` | `21582` |

### Table SC-2: 64-Bit Integer Operation Split (Subset of Table SC-1)
| Function | Proof Anchor | `add64` | `sub64` | `xor64` | `and64` | `or64` | `eq64` | `cmp64` | `sel64` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `bool_turboshake128_1344` | `proof:602-605` | `0` | `0` | `882` | `300` | `348` | `0` | `0` | `0` |
| `turboshake128_block_1344` | `proof:606-607` | `4` | `0` | `0` | `2` | `0` | `3` | `0` | `0` |
| `bool_inc36` | `proof:639-639` | `1` | `0` | `0` | `1` | `0` | `0` | `0` | `0` |
| `bw_lsb_step_u32` | `proof:660-663` | `0` | `0` | `0` | `8` | `8` | `0` | `0` | `8` |
| `bw_lsb_rev_step_u32` | `proof:664-668` | `0` | `0` | `0` | `12` | `8` | `0` | `0` | `8` |
| `bw_step1_free_u32` | `proof:668-670` | `0` | `0` | `0` | `4` | `2` | `0` | `0` | `0` |
| `bitwave_lsb_exists_full` | `proof:671-673` | `0` | `0` | `0` | `0` | `0` | `1` | `0` | `1` |
| `extract_lsbeq_fiber` | `proof:673-703` | `0` | `0` | `1` | `6` | `3` | `1` | `0` | `0` |
| `find_rch_exact` | `proof:704-744` | `1` | `0` | `0` | `0` | `0` | `1` | `1` | `0` |
| `phase1_close_f14_survivor` | `proof:810-847` | `0` | `0` | `0` | `0` | `0` | `1` | `7` | `0` |
| `bool_unpack_r42_outer_0` | `proof:977-977` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_1` | `proof:978-978` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_2` | `proof:979-979` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_3` | `proof:980-980` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_4` | `proof:981-981` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_5` | `proof:982-982` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_6` | `proof:983-983` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_7` | `proof:984-984` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_8` | `proof:985-985` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `bool_unpack_r42_outer_9` | `proof:986-986` | `0` | `0` | `0` | `42` | `5` | `0` | `0` | `0` |
| `f13_leaf_v13` | `proof:987-992` | `0` | `0` | `0` | `0` | `0` | `0` | `1` | `0` |
| `dfs_dw7z_32br_flat` | `proof:1395-1539` | `0` | `0` | `0` | `0` | `40` | `0` | `0` | `0` |
| `phase1_run_subwindow` | `proof:1590-1593` | `1` | `0` | `0` | `0` | `0` | `0` | `9` | `0` |
| `phase1_run_window` | `proof:1595-1598` | `1` | `0` | `0` | `0` | `0` | `0` | `2` | `0` |
| `phase1_collect_routeB_cores` | `proof:1598-1602` | `2` | `0` | `0` | `0` | `0` | `2` | `2` | `0` |
| `bool_ctz64` | `proof:1604-1612` | `0` | `1` | `0` | `7` | `6` | `6` | `0` | `0` |
| `bool_add_u8_cmp_s1` | `proof:3990-3990` | `0` | `0` | `0` | `0` | `0` | `0` | `1` | `0` |
| `bool_add_u8_cmp_s2` | `proof:3991-3991` | `0` | `0` | `0` | `0` | `0` | `0` | `1` | `0` |
| `bool_add_u8_cmp_s3` | `proof:3992-3992` | `0` | `0` | `0` | `0` | `0` | `0` | `1` | `0` |
| `bool_inc_cmp_s4a` | `proof:3993-3993` | `1` | `0` | `0` | `0` | `0` | `0` | `1` | `0` |
| `bool_inc_cmp_s4b` | `proof:3994-3994` | `1` | `0` | `0` | `0` | `0` | `0` | `1` | `0` |
| `bool_inc_cmp_s4c` | `proof:3995-3995` | `1` | `0` | `0` | `0` | `0` | `0` | `1` | `0` |
| `dw7z_pack_bkt_b128` | `proof:4061-4083` | `0` | `0` | `0` | `0` | `5` | `0` | `0` | `0` |
| `run_window_r42` | `proof:4084-4180` | `0` | `1` | `0` | `31` | `16` | `1` | `0` | `0` |
| `phase2_online_r42` | `proof:4181-4196` | `2` | `0` | `0` | `0` | `0` | `2` | `2` | `0` |

### Table SC-3: Addressed-Memory Array & Dynamic Subscript Domain Map
> *Fill index-to-256b-word mapping and lane-selection/write-mask circuit justification for every row with `ab >= 10` or packed sub-words before submitting.*
| Array | Scope | Type | Len | `ab` | `r` (dyn/const) | `w` (dyn/const) | Decl Anchor | Accessing Functions | Sample Dynamic Indices |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| `g_pp_x3_k[512]` | `global` | `u32` (32b) | `512` | `9` | `1/0` | `2/0` | `proof:262-262` | `pp_x3_get`, `preprocess_derive_attack_params` | `sl`, `i` |
| `g_pp_x3_v[512]` | `global` | `u16` (16b) | `512` | `9` | `3/0` | `2/0` | `proof:262-262` | `pp_x3_get`, `preprocess_derive_attack_params` | `sl`, `i` |
| `g_pp_x3[256]` | `global` | `u32` (32b) | `256` | `8` | `2/0` | `1/0` | `proof:262-262` | `preprocess_derive_attack_params` | `j`, `jj` |
| `g_pp_y3_k[256]` | `global` | `u32` (32b) | `256` | `8` | `1/0` | `2/0` | `proof:262-262` | `pp_y3_get`, `preprocess_derive_attack_params` | `sl`, `i` |
| `g_pp_y3_v[256]` | `global` | `u16` (16b) | `256` | `8` | `3/0` | `2/0` | `proof:262-262` | `pp_y3_get`, `preprocess_derive_attack_params` | `sl`, `i` |
| `cnt[128]` | `dw7z_pack_bkt_b128` | `u8` (8b) | `128` | `7` | `3/0` | `2/0` | `proof:4061-4061` | `dw7z_pack_bkt_b128` | `bk` |
| `g_pp_y3[128]` | `global` | `u32` (32b) | `128` | `7` | `4/0` | `1/0` | `proof:262-262` | `preprocess_derive_attack_params` | `k` |
| `g_s3_dp[128]` | `global` | `w256_u1_t` (256b) | `128` | `7` | `3/0` | `3/0` | `proof:569-569` | `scan_ch_s0_all` | `idx`, `init_s`, `(b<<3u)|s` |
| `g_s3_valid[128]` | `global` | `w256_u1_t` (256b) | `128` | `7` | `3/0` | `3/0` | `proof:569-569` | `scan_ch_s0_all` | `idx`, `(11u<<3u)|s`, `((b+1u)<<3u)|ns` |
| `dp[33]` | `find_rch_exact` | `u8` (8b) | `33` | `6` | `2/1` | `1/1` | `proof:704-704` | `find_rch_exact` | `i`, `i+1u` |
| `stk_a[33]` | `find_rch_exact` | `u32` (32b) | `33` | `6` | `1/1` | `1/1` | `proof:704-704` | `find_rch_exact` | `sp+1u`, `sp` |
| `stk_s[33]` | `find_rch_exact` | `u8` (8b) | `33` | `6` | `1/0` | `1/1` | `proof:704-704` | `find_rch_exact` | `sp`, `sp+1u` |
| `stk_w[33]` | `find_rch_exact` | `u8` (8b) | `33` | `6` | `1/0` | `2/1` | `proof:704-704` | `find_rch_exact` | `sp`, `sp+1u` |
| `val[33]` | `find_rch_exact` | `u8` (8b) | `33` | `6` | `2/1` | `1/1` | `proof:704-704` | `find_rch_exact` | `i+1u`, `i`, `sp+1u` |
| `R42_V10_K[42]` | `global` | `u32` (32b) | `42` | `6` | `1/26` | `0/0` | `proof:1687-1687` | `r42_v10_eval_lane_from_hoist`, `r42_v10_hoist_r15` | `r` |
| `g_ext_reach[64]` | `global` | `w256_u64_t` (256b) | `64` | `6` | `1/1` | `1/1` | `proof:568-568` | `extract_lsbeq_fiber` | `b+1u`, `b` |
| `g_ext_stk_su[64]` | `global` | `w256_u8_t` (256b) | `64` | `6` | `1/0` | `2/1` | `proof:568-568` | `extract_lsbeq_fiber` | `sp` |
| `g_ext_valid[64]` | `global` | `w256_u64_t` (256b) | `64` | `6` | `1/1` | `1/1` | `proof:568-568` | `extract_lsbeq_fiber` | `b`, `sp+1u` |
| `g_s3_stk_acc[64]` | `global` | `w256_u32_t` (256b) | `64` | `6` | `1/1` | `1/1` | `proof:569-569` | `scan_ch_s0_all` | `sp` |
| `g_s3_stk_st[64]` | `global` | `w256_u8_t` (256b) | `64` | `6` | `1/0` | `1/1` | `proof:569-569` | `scan_ch_s0_all` | `sp` |
| `g_s3_stk_u[64]` | `global` | `w256_u8_t` (256b) | `64` | `6` | `1/0` | `2/1` | `proof:569-569` | `scan_ch_s0_all` | `sp` |
| `g_pp_wf_wit[32]` | `global` | `u32` (32b) | `32` | `5` | `1/0` | `1/0` | `proof:263-263` | `phase1_close_f14_survivor`, `preprocess_derive_attack_params` | `sv.b01`, `bi` |
| `g_r12_buf[32]` | `global` | `w256_u32_t` (256b) | `32` | `5` | `1/0` | `0/0` | `proof:565-565` | `phase1_close_f14_survivor` | `i12` |
| `piv[32]` | `pp_f14_exact_sat` | `u32` (32b) | `32` | `5` | `2/0` | `2/0` | `proof:870-870` | `pp_f14_exact_sat` | `b`, `pb` |
| `rhs[32]` | `pp_f14_exact_sat` | `u8` (8b) | `32` | `5` | `1/0` | `2/0` | `proof:870-870` | `pp_f14_exact_sat` | `b`, `pb` |
| `piv[32]` | `pp_find_w14_wit` | `u32` (32b) | `32` | `5` | `4/0` | `2/0` | `proof:884-884` | `pp_find_w14_wit` | `b`, `pb` |
| `rhs[32]` | `pp_find_w14_wit` | `u8` (8b) | `32` | `5` | `2/0` | `2/0` | `proof:884-884` | `pp_find_w14_wit` | `b`, `pb` |
| `g_s3_chd[16]` | `global` | `w256_u8_t` (256b) | `16` | `4` | `3/0` | `1/0` | `proof:568-568` | `scan_ch_s0_all` | `b` |
| `g_s3_dw_hi[16]` | `global` | `w256_u8_t` (256b) | `16` | `4` | `3/0` | `1/0` | `proof:568-568` | `scan_ch_s0_all` | `b` |
| `g_s3_k_lo[16]` | `global` | `w256_u8_t` (256b) | `16` | `4` | `3/0` | `1/0` | `proof:568-568` | `scan_ch_s0_all` | `b` |
| `g_s3_s0L_b[16]` | `global` | `w256_u8_t` (256b) | `16` | `4` | `3/0` | `1/0` | `proof:568-568` | `scan_ch_s0_all` | `b` |
| `g_s3_s0R_b[16]` | `global` | `w256_u8_t` (256b) | `16` | `4` | `3/0` | `1/0` | `proof:569-569` | `scan_ch_s0_all` | `b` |
| `t_d5[16]` | `preprocess_derive_attack_params` | `u32` (32b) | `16` | `4` | `5/0` | `2/0` | `proof:885-885` | `preprocess_derive_attack_params` | `z`, `nt` |
| `t_n0[16]` | `preprocess_derive_attack_params` | `u32` (32b) | `16` | `4` | `1/0` | `1/0` | `proof:885-885` | `preprocess_derive_attack_params` | `nt`, `z` |
| `t_n1[16]` | `preprocess_derive_attack_params` | `u32` (32b) | `16` | `4` | `1/0` | `1/0` | `proof:885-885` | `preprocess_derive_attack_params` | `nt`, `z` |
| `t_vals[16]` | `preprocess_derive_attack_params` | `u32` (32b) | `16` | `4` | `2/0` | `1/0` | `proof:885-885` | `preprocess_derive_attack_params` | `z`, `nt` |
| `hit[11]` | `run_window_r42` | `u64` (64b) | `11` | `4` | `7/11` | `6/0` | `proof:4084-4084` | `run_window_r42` | `_kw`, `hw` |
| `g_pp_img[8]` | `global` | `u32` (32b) | `8` | `3` | `12/13` | `1/0` | `proof:262-262` | `preprocess_derive_attack_params` | `m`, `a`, `b` |
| `g_pp_d13[4]` | `global` | `u32` (32b) | `4` | `2` | `5/12` | `0/4` | `proof:302-302` | `confirm_full_r42`, `eq17_leaf_v13`, `extract_lsbeq_fiber`, `phase1_close_f14_survivor` (+2) | `g_p1_d13_id`, `d13_id`, `di` |
| `g_pp_d13_imj0[4]` | `global` | `u32` (32b) | `4` | `2` | `1/4` | `0/4` | `proof:302-302` | `preprocess_derive_attack_params`, `verify_phase1_core_r42` | `d13_id` |
| `g_pp_d13_imj1[4]` | `global` | `u32` (32b) | `4` | `2` | `1/2` | `0/4` | `proof:302-302` | `preprocess_derive_attack_params`, `verify_phase1_core_r42` | `d13_id` |
| `g_pp_w18[4]` | `global` | `u32` (32b) | `4` | `2` | `1/0` | `1/0` | `proof:302-302` | `preprocess_derive_attack_params`, `verify_phase1_core_r42` | `d13_id`, `di` |
| `g_r42_out_m0[128]` | `global` | `u8` (8b) | `128` | `7` | `0/0` | `0/0` | `proof:573-573` | — | — |
| `g_r42_out_m1[128]` | `global` | `u8` (8b) | `128` | `7` | `0/0` | `0/0` | `proof:573-573` | — | — |
| `ML[29]` | `verify_phase1_core_r42` | `u32` (32b) | `29` | `5` | `0/65` | `0/29` | `proof:791-791` | `verify_phase1_core_r42` | — |
| `MR[29]` | `verify_phase1_core_r42` | `u32` (32b) | `29` | `5` | `0/65` | `0/29` | `proof:791-791` | `verify_phase1_core_r42` | — |
| `g_s3_union[16]` | `global` | `w256_u32_t` (256b) | `16` | `4` | `0/0` | `0/0` | `proof:565-565` | — | — |
| `WL[16]` | `phase1_close_f14_survivor` | `u32` (32b) | `16` | `4` | `0/10` | `0/0` | `proof:810-810` | `phase1_close_f14_survivor` | — |
| `WR[16]` | `phase1_close_f14_survivor` | `u32` (32b) | `16` | `4` | `0/3` | `0/0` | `proof:810-810` | `phase1_close_f14_survivor` | — |
| `g_pp_w14_t[8]` | `global` | `u32` (32b) | `8` | `3` | `0/6` | `0/6` | `proof:302-302` | `eq17_leaf_v13`, `preprocess_derive_attack_params` | — |
| `S6[8]` | `phase1_close_f14_survivor` | `u32` (32b) | `8` | `3` | `0/21` | `0/0` | `proof:810-810` | `phase1_close_f14_survivor` | — |
| `L[8]` | `verify_phase1_core_r42` | `u32` (32b) | `8` | `3` | `0/25` | `0/8` | `proof:791-791` | `verify_phase1_core_r42` | — |
| `R[8]` | `verify_phase1_core_r42` | `u32` (32b) | `8` | `3` | `0/11` | `0/8` | `proof:791-791` | `verify_phase1_core_r42` | — |

### Table SC-4: Target Compression Call-Site & Multiplicity Guard Audit
| Callee | Caller | In Loop? | Guard Before? | Return After? | Anchor | Snippet |
|---|---|---:|---:|---:|---:|---|
| `compress42_reg` | `confirm_full_r42` | `no` | `True` | `False` | `proof:3965-3965` | `state8_t hl=compress42_reg(cv1,ml);state8_t hr=compress42_reg(cv1,mr);` |
| `compress42_reg` | `confirm_full_r42` | `no` | `True` | `False` | `proof:3965-3965` | `state8_t hl=compress42_reg(cv1,ml);state8_t hr=compress42_reg(cv1,mr);` |
| `compress42_reg` | `check_w7_hit_r42_dw7z` | `no` | `True` | `False` | `proof:4054-4054` | `state8_t cv1 = compress42_reg(iv, b0);` |
