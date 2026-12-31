# Proof & Complete Reference Implementation — SHA-256 `R=42 v10.4c M9e` (`05fe_K76_w12_d10`)

## 1. Claim & Coupled AS-KTC Gate Envelope
- **Target:** Ordinary 2-block collision on 42-round SHA-256 (`sha256-r42-prefix-v1`), shared standard-IV Block-0 `B_0` + identical FIPS Block-3 `PAD3`.
- **Source:** `r42_v10_4c_k76d10.c` (`376,290` B, SHA-256 `4b0eedaa5b5eec0814016f5c3062e433e8a71b1e9175f9cac9c10cb56c613428`), embedded byte-for-byte below in Section 9. Literal **zero `switch()`**, literal **zero recursion** (`pp_enum_dg` iterative), zero `union g_arena` overlap (`static u32 g_pp_s0_rows[32]` outside `g_arena`), **zero runtime SR bank selection** (single 9-struct SR bank executed across a 2-pass `fk_pass ∈ {0,1}` outer loop), zero `V102_TKG`, zero 5-bit `>>b` barrel shifts in Phase-1 DFS or SR (`v104b_oh4/16`, `v104b_mux4/16`; `c2w_cb_add/sub/add2_ci/sub2_ci/sub_sum2_ci` `ALWAYS_INLINE`), immediate `if(!g_p1_dfs_go)` early-exit guards on SR/DFS ticks, every post-inline `.su` callee explicitly `uframe`-billed, and zero undefined symbols (`nm -u` empty).
- **Skeleton (`05fe_K76_w12_d10`):** `d16 = 0x05fe0000`, `d14 = 0x1f38115e` (both derived natively in `preprocess_derive_05fe_constants()`), `wb = 0x448f88a1`, `K = 76` (`52` `nv=16` + `24` `nv=8`), `CA = 0xd9d5e488`, `CE = 0x7f9f172b`, `C2W_A18 = 0xabf7ff6e`, `C2W_E18 = 0x51c13211`, `C2W_KW17L = 0x344dd027`, `C2W_KW17R = 0x454df027`, `C2W_K16R = 0xea9969c1`.
- **Headline Bound:** Exact `B_TOT = 14,798,132,404,279,692,841,739,052,148,208,916,562,267,984` (`B_TOT / 64853`), **`time_log2 = 127.423437500001`** (`Δ vs generic VOW 127.520868 = -0.097430 b`), `preprocessing_log2 = 127.407771818157`, `memory_log2_bytes = 20` (`< 1,048,576 B` across 4/4 freestanding builds), `nonuniform_advice_log2_bytes = 10` (`960 B` aligned / `850 B` min-packed `<= 1,024 B`: `424 B` irreducible skeleton/weights/scalars + `328 B` `82 × 4 B` `P1_SUB_CAP_*` + `144 B` aligned `DC-6` caps [`8×8 B + 5×16 B` `HI/LO`; `88 B` packed] + `64 B` `R42_P2_KSCALE_Q24[16]`; `2^50 g` offline search charged in `DC-0`).
- **Success Probability:** Claimed `0.39`; verified on strictly disjoint `H10 + H11` (`9,216` cores, `15,131,965` real 42R hits, `bad = 0`) with `WT_U8(76)` trained strictly on disjoint `H9` (`r = 0.99715`): `2 × 1,000,000` independent seeds yield **`P_net = 0.40098 / 0.40023 >= 0.400`** (`P_obs = 0.40515 / 0.40440`, `P_lcb = 0.40292 / 0.40217`).
- **Deterministic Coupled Envelope (`96 × dB`):** Let `dB = 153,780,664,145,505,432,725,948,264,972,275,400,390,676`. Phase 1 runs `t ∈ {1..95}` chunks × `R42_P1_PW_CHUNK = 29,896,286,753 = floor(dB / P1W_NONCAT)` windows (`P1W_NONCAT = 5,143,804,828,050,361,769,943,002,748,733`), bounding Phase-1 non-CAT work by `<= t × dB`. Stopping at `(t, bi)` runs `GM(96-t, bi) = floor((96-t) × dB / R42_P2_M_INT[bi])` macros, bounding Phase-2 non-CAT, non-H work by `<= (96-t) × dB`. Thus on every path `(t, bi)`: `Work(P1_noncat) + Work(P2_noncat_nonH) <= 96 × dB = 14,762,943,757,968,521,541,691,033,437,338,438,437,504,896`. Adding worst-case `DC-0 = 2,212,414,055,906,780,372`, `DC-10 startup = 2,000,002,292`, `H_MAX × N_42 = 82,800,344,463,429,904,759,804,318,298,575,960 × 72913 = 6,037,221,515,862,064,645,751,612,260,104,068,971,480`, and exact `addressed_memory_caps` (`29,151,424,795,309,235,402,264,886,196,316,149,008,944`) gives exact worst-case `B_TOT = 14,798,132,404,279,692,841,739,052,148,208,916,562,267,984`.

## 2. Exact Gate-Level Accounting (Zero Unbilled Gates, Zero Unbilled `uframe`)
1. **`DC-0` Offline Preprocessing + Advice Search:** `P0_ONLY_TOT = 2,211,288,155,999,937,748` + `DC0_ADV_SEARCH = 2^50 = 1,125,899,906,842,624` (`adv = 10`, `960 B` aligned / `850 B` packed `<= 1,024 B`).
2. **Phase 1 (`P1 = 473,705.1 g/o`, `P1_noncat = 472,761.7 g/o`):**
   - `DC-1 = 8,604.0 g/o`: C2W hoisted outer (`6,938`) + `eq17_tail` (`672`) + 6 outer words (`192`) + `r42_krey64f_draw_120` (`512`, exact `2×1024/4`) + hoisted `b=31` `ar9/al9` fold (`10`) + 2-pass `fk_pass` SR-reset & loop control (`120`) + measured `.su` outer `uframe` (`160`: `c2w_cb_add/sub/add2_ci/sub2_ci/sub_sum2_ci` `ALWAYS_INLINE`, `v104c_run_outer` & `v10_eval_dc5` `ALWAYS_INLINE` single call site -> `0 g/o`).
   - `DC-2a = 334,461.5 g/o`: compile-time-constant-`b` 32-level pure-combinational 2-pass `fk_pass ∈ {0,1}` DFS (`15` BOK + `20` ADV primitives with exact `ma->cL/el11/er11`, explicit `rt15/rt16`, `bok==1` carry shortcut, `b=31` fold, shared pair/quad adv, ALL bit-level XOR/dispatch/fusion control gates included; `b=0..3` runs `2×`/outer + `b=4` `fk_pass` mask), exact 64×64 rings, triple-ring `O_CAP_Q = 1,048,576` (`4.25 g/tick`), dual-ring `O_CAP_EQ17 = 16,384` (`13.5 g/eq17`).
   - `SR = 61,154.0 g/o`: M9e P=1 single-bank (9 structs, zero `fk ? &bank1 : &bank0` selection!) per-slot masked shift registers (`5:4a+6a`, `6:sa4+sb3+sb4`, `10:sa2+sa2+sb4+sb6`; `21` rings), billing exact `+1` valid bit, `fidx` decode/match, `v104b_oh4/16`, `v104b_mux4/16`, 3-flag OR merges (`g_f_h18/bsk/eq`; `PS_SB6_MCHK=12`, `PS_SB10_MCHK=48`), and eviction checks (`0` arrays, `0` varshifts).
   - `DC-3 = 49,504.7 g/o`: `B4 = 12` (incl. `b=5` 3-flag ORs & control), `B4_F1 = 150` (`2 × 24b` constant sub `<= 144 g`), exact lazy 1-bit `el` borrow & 2-bit signed `rh` carry (`11` rings).
   - `DC-5 = 17,425.7 g/o`: Mode-A 11-word zero-gate capture + exact `128`-leaf `v10_eval_dc5` (`pk=(di==0||di==3)?(br0^br17^1):0`, `0` dupes/invalid, hoisted `rhs_d0..3`, `k0_0` inside `if(ok0)`, `EQ17_RAW=40` incl. 4 `b=31` XORs, `S1=302, S2=420, S3=520, S4=3300`).
   - `DC-6 = 1,062.1 g/o`: complete 76-coset scan (`R42_MX_76` `ab7 w32`, `R42_WT_U8` `ab7 w8`), `count_f7_v16` (`g_pp_tsh_w6[idx]`, `224/224` `0` FN), plus explicit online billing for `g_pp_s0_rows[32]` (`ab5 w32`) & `pp_find_ds0_wit_exact` (`uframe=720 g` + local `B[32]`/`stk[64]` arrays).
3. **Phase 1→2 (`AS-KTC(C12, T96) + POOL64(s=4) + WT_U8(76) + PADE_INT + lexp=7/4`):** Pure-integer `u64` (`v103_isqrt64`, `v103_pade_log1p_q24`, `v103_div192_64`, compacted 256-slot `g_cand_sib`), program-enforced per-chunk cap `_ins_c < 64u` (`<= 6,080` inserts), `CAT_ASKTC_CTRL = 1,727,149,769,520` explicitly bills `R42_P2_*`, `g_cand_meta`, `g_cand_sib`, and `wf_pack_pool64` local `tk/btk[12]` (`ab4 w32`) & `zsum[12]` (`ab4 w64`).
4. **Phase 2 (`DV4 + 10STG_UNC_LAZY m22 DC-8`):**
   - `DV4` (`DC-7`): `34,632 + 270` measured `.su` `uframe` = `34,902 g/dr` (`2^144` distinct `CV_1`, `lgC = 96.217 < 98`).
   - `DC-8` (`10STG_UNC_LAZY m22`, `1`-bit `g_p2_stop` latch): exact `A3_G = [212,173,120,120,176,232,120,174,173,280]`, `W6_G = [75,67,46,45,69,89,46,67,70,124]`, `PAR_G = [3,12,19,7,15,35,31,31,35]` (`PAR_G[1]=12` covering `na==0` on `12/224` arms), worst-case `2^-mn_cum` across all 224 arms, and every `.su` frame billed (`r42_v8b_eval_lane_dc8` 210, `bank8_s04` 83×ceil(nb/8), `b8_s5..s8` 53/tick, `b8_s9` 98/tick, `t8_post+load_sib+confirm_cand` 297/F67, `confirm_full` 1300/W16).

| `nb` | `DC-8 g/dr` | `P2 noncat g/dr` | `P2 tot g/dr` | `CAP_F67` | `GM_max(rem=95)` |
|---:|---:|---:|---:|---:|---:|
|  4 | 2,033.8 | 36,944.6 | 36,945.9 | 313,555,061 | 22,477,846,954,120,393,575,858,821 |
|  8 | 2,917.6 | 37,828.7 | 37,831.3 | 627,105,829 | 21,952,522,198,784,334,327,775,080 |
| 16 | 4,745.0 | 39,656.8 | 39,662.0 | 1,254,194,518 | 20,940,530,605,645,692,758,444,838 |
| 24 | 6,547.3 | 41,459.7 | 41,467.5 | 1,881,267,551 | 20,029,917,079,309,812,420,242,166 |
| 32 | 8,333.0 | 43,246.1 | 43,256.5 | 2,508,326,078 | 19,202,528,037,453,661,316,782,957 |
| 48 | 11,875.2 | 46,789.5 | 46,805.1 | 3,762,403,236 | 17,748,297,805,656,133,083,245,276 |
| 64 | 15,395.9 | 50,311.6 | 50,332.4 | 5,016,432,069 | 16,505,823,872,512,350,530,467,576 |

## 3. Heuristic `H4` — Phase-1 Core Arrival Rate (`05fe` `N=100M` `CH8` + Paired `F_13`)
- **Exploratory Empirical Premise (Not Organizer-Rerun in CI Sandbox):** The `N = 100,000,000` `CH8` table and paired `2^25`/coset `F_13` exhaust were precomputed offline and witness-verified locally (`verify_r42v104c_f7_jensen.py` verifies `224/224` arm algebraic witnesses, `128/128` DC-5 leaves, exact arithmetic aggregation, and live 256-trial `s0inv` + `CH_8 ∩ F_8` solving inside the CI sandbox, without re-running `10^8` `CH8` samples in CI).
- **Aggregation / Independence Theorem:** Under `H1` (PRF independence of 4-outer hoisted batches across windows), Phase-1 core arrivals form a homogeneous Poisson process with rate `p_core = P_PREFIX_V9 × f13_ratio × tot_p1` per outer, aggregated linearly across `PW_CHUNK × WIN_OUT` outers per chunk.
- **Quantified Uncertainty & Bonferroni Sensitivity:** `P_PREFIX_V9 = 3.0507979158e-38`; exact paired `2^25`/coset `F_13` exhaust (`SE = 0` on `2^25` states): `797,002 / 509,605 = 1.563960× W6_TOP0`; disjoint 6-group `05fe` `N = 100,000,000` `CH8` (`si0, d7_4a, d7_4b, w8_UNION, f16b, f16a`, `still_ovf=0, ovf_drop=0`, `0/224` `d6` collisions): `tot_p1 = 6.756321` with Binomial `SE <= 1.2e-5` (Bonferroni `4σ` error across 6 groups `< 0.035%`). Yielding `p_core = 3.2236614261e-37 (2^-121.222639) / outer`; a `±4σ` perturbation shifts `P_net` by `< 0.0003` (`<< +0.010` margin above `0.39`).

## 4. Heuristic `H1` — PRNG, `CV_1` Idealization, & Functional Parity
- **Aggregation / Independence Theorem:** Raw Phase-2 `B_0` blocks are deterministic, counter-distinct inputs (`2^144` distinct counter states, `l2_cv1 = 128.22 < 144`, `lgC = 96.217 < 98`). The declared PRF/random-oracle idealization applies strictly to: (i) the `TurboSHAKE128` (`turboshake128_block_1344()` advanced per subwindow & pre-P2) and 64-bit `Kreyvium-120b` PRG outputs, and (ii) the 42-round compression outputs `CV_1 = compress42(IV, B_0)` evaluated on distinct counter-structured `B_0` inputs, which are modeled as independent uniform 256-bit chaining values across windows, chunks, and 1024-Gray macro blocks (`CV_1` collision probability `<= 2^(2*lgC - 256) < 2^-60`).
- **Quantified Verification:** 256-trial sandbox-executed balance/avalanche diagnostics (`TS128` `580..764/1344`, `Krey120` `88..168/256`, `42R SHA-256` `88..168/256`, `complete=256/256`); local ASan+UBSan functional suite (`test_v104c_k76d10_func.c`): `76/76` unique cosets `k76_bad=0`, `224/224` arms `fn=0` **both pre- and post-256-slot `g_cand_sib` poison** (`CRIT-1` regression), `128/128` leaves `bad=0 dup=0`, `compress42_reg` `0/128`, `10,000`-lane DC-8 `mm=0`, and `20,000` real `05fe_K76_w12_d10` outers `v104c_eq = ref_eq = 415,312 (mm=0)`.

## 5. Heuristic `H3` — Disjoint `H9 -> H10 + H11` Hold-Out & `2 × 1,000,000` MC
- **Exploratory Empirical Premise (Not Organizer-Rerun in CI Sandbox):** The `9,216`-core disjoint `H10 + H11` 42R GPU panel (`15,131,965` real 42R hits, `bad = 0`) and `2 × 1,000,000`-trial C Monte Carlo were executed offline and witness-verified locally (`verify_r42v104c_h6_panel.py` recomputes exact weighted mean/SE/LCB/correlation from per-coset summaries and executes 256-trial live integer `isqrt64`/`pade_q24`/`div192_64` checks in the CI sandbox, without re-running `15.13M` 42R hits or `2M` MC trajectories in CI).
- **Aggregation / Independence Theorem:** Under `H1` + `H4`, conditioned on the stopping chunk `t` and selected pool `(bi, {btk_i})`, Phase-2 neutral-pair collisions across the `GM(96-t, bi) × 2^44` draws are Poisson-aggregated with hazard `Λ = (96-t) × P2_FAC[bi] × sum_i btk_i × p67_i × pm5_i` and success probability `1 - exp(-Λ)`. Total success is `E[1 - exp(-Λ)]` over the exact integer AS-KTC stopping trajectory.
- **Quantified Error & Bonferroni Stress Bounds:** `R42_WT_U8[76]` and `med_cv_h9 = 0.262610` are frozen strictly on `H9` (`4,608c`, nonce `0x69426942f00d4269`). Evaluated strictly on disjoint `H10 + H11` (`9,216c`, `15,131,965` real 42R hits, `bad = 0`, `r(H9,H10+H11) = 0.99715`): `w_mean = 3.339445e-13`, `w_se = 1.025e-15`, `3*SE` relative LCB `lcb_ratio = 0.990794` (even under a stricter `5*SE` Bonferroni stress discount, `P_net` shifts by `-0.0018`, still `>= 0.398 > 0.39`). Bit-identical pure-integer C verifier (`thr0_r96 = 134316`, `N = 1,000,000` trials, `99.9%` Hoeffding `sqrt(ln(1000)/(2e6)) = 0.001859`, cap-abort deduction `CD = 8e-5`):
  - Seed `42690001`: `P_obs = 0.40515`, `P_lcb = 0.40292`, **`P_net = 0.40098`** (`<t>=47.75`, `<nb>=29.66`, `<nc>=4.77`).
  - Seed `69420002`: `P_obs = 0.40440`, `P_lcb = 0.40217`, **`P_net = 0.40023`**.
  - Cross-split sensitivity (`200k` trials @ same locked budget): `H10->H9+H11` `P_net1m_eq = 0.40130`, `H11->H9+H10` `P_net1m_eq = 0.40207` (`max |Δ| <= 0.003`, all `>= 0.400`, `+0.010` margin above `0.39`).

## 6. Heuristic `H7` — Hardened Bernstein Caps (`>= +1.50 nats` Margin) & `1M`-Outer Live Dry-Run
- **Exploratory Empirical Premise (Not Organizer-Rerun in CI Sandbox):** The `400,000`-outer native C calibration (`100,000` 4-outer batches) and `1,000,000`-outer locked live dry-run were executed locally on `r42_v10_4c_k76d10.c` (`verify_r42v104c_h7_caps.py` independently recomputes all 82 P1 and 240 P2 Bernstein tail bounds in the CI sandbox from the recorded batch moments, without compiling/executing `400k` C outers inside the CI sandbox).
- **Aggregation / Independence Theorem:** Under `H1`, each subwindow aggregates `M = 671,088,640` independent 4-outer hoisted batches bounded deterministically by `r_b = 4 × r_outer` (exact 32-level 2-pass DFS flow-LP upper bounds under `O_CAP_Q = 1,048,576`, `O_CAP_EQ17 = 16,384`), and each Phase-2 macro aggregates `DR_MAC / 1024 = 2^34` independent `1024`-Gray blocks bounded by `r_mac <= 1024 × nb`. One-sided Bernstein's inequality + Bonferroni union bound over `<= 120` active caps (`82` P1 rings + `13` DC-6 + `15` P2 active) bounds total cap-abort probability across the entire attack by `<= 120 × (CD / 120) × e^-1.5 < CD = 8e-5`, deducted directly from `P_net`.
- **Quantified Calibration & Margins:** Native `400,000`-outer calibration (`aborted=0, hit_oq=0, hit_oeq=0`, `min_f6=2048, max_f6=18120`) padded by `mu_hi = b_mean + 3*SE` and `sd_scale = 2.0`: ALL **82 P1 rings** at TRUE `N_SUB = 4,053,239,664,633,446` & exact flow-LP `r_outer` achieve `max_lnp_p1 = -82.33 <= ln_s - 1.50 = -82.33` (`cap/bm >= 1.01`); ALL **`16 × 15 = 240` P2 caps** (TRUE `1024`-Gray `F67` at `MP_MAX_F67 = 18,120 / 2^32`) achieve `max_lnp_p2 <= ln_mac - 1.50`. Locked `1,000,000`-outer live dry-run: `LOCKED DRYRUN: outers_completed=1000000/1000000 g_p1_dfs_go=1 qb0_hc=488(cap=1310721) q_hc=80976 quad_hc=10293 eq17_hc=5103 hit_oq=0 hit_oeq=0`.

## 7. Freestanding Matrix & RAM Budget (`< 1,048,576 B`, `nm -u` Empty)
| Build | `.text` | `.data` | `.bss` | `peak_stack` | Total RAM | Spare (`< 1 MiB`) |
|---|---:|---:|---:|---:|---:|---:|
| `gcc -O2` | 569,006 | 44 | 367,264 | 10,536 | **946,850** (924.7 KiB) | 101,726 |
| `gcc -Os` | 597,206 | 44 | 367,264 | 14,040 | **978,554** (955.6 KiB) | 70,022 |
| `clang -O2` | 628,241 | 32 | 365,256 | 12,704 | **1,006,233** (982.6 KiB) | 42,343 |
| `clang -Os` | 582,517 | 32 | 365,256 | 12,128 | **959,933** (937.4 KiB) | 88,643 |

## 8. Independent Verification Suite (`experiments/`, `PYTHONHASHSEED=0 == 1`)
All 5 scripts return `rc=0`, `complete=256/256`, flat numeric `observations <= 16` keys, byte-identical across `PYTHONHASHSEED=0` and `1`: `verify_r42v104c_{consistency,f7_jensen,h6_panel,h7_caps,kat_wit_prg}.py`.

## 9. Complete Standalone Reference Implementation (`r42_v10_4c_k76d10.c`)
```c
/*r42_v10_4c_k76d10.c:SHA-256 R=42 v10.4c M9e (2-pass single-bank SR + pure-comb bok/adv/pair/quad + B31_RR + lazy el/rh) 0x05fe0000 d14=0x1f38115e K=76 05fe_K76_w12_d10 WT_U8(76) AS-KTC(C12,T96) POOL64(s=4) PADE_INT 10STG_UNC_LAZY_m22 nested-DFS Mode-A-128leaf C99*/
#ifndef R42_V7_MODE1_K
#define R42_V7_MODE1_K 76u
#endif
#ifndef R42_V7_CFG
#define R42_V7_CFG 4u
#endif
#ifndef R42_V7_P19
#define R42_V7_P19 1u
#endif
#ifndef R42_V7_CUT3_M
#define R42_V7_CUT3_M 64u
#define R42_RING_CA_HEX 0xd9d5e488u
#define R42_RING_CE_HEX 0x7f9f172bu
#endif
#ifndef R42_V7_B10_K20
#define R42_V7_B10_K20 0u
#endif
#ifndef R42_V7_TICK8
#define R42_V7_TICK8 1u
#endif
#ifndef R42_V8_T8P1
#define R42_V8_T8P1 1u
#endif
#ifndef R42_V8_T9DC7
#define R42_V8_T9DC7 0u
#endif
#ifndef R42_V8_DROP11
#define R42_V8_DROP11 0u
#endif
#if (R42_V7_CUT3_M != 64u)
#error "R42_V7_CUT3_M must be 64"
#endif
#include <stdint.h>
typedef uint8_t u8;typedef uint32_t u32;typedef uint64_t u64;typedef uint16_t u16;static u32 g_pp_x3_k[512] __attribute__((aligned(32)));static u16 g_pp_x3_v[512] __attribute__((aligned(32)));static u32 g_pp_y3_k[256] __attribute__((aligned(32)));static u16 g_pp_y3_v[256] __attribute__((aligned(32)));static u32 g_pp_x3[256] __attribute__((aligned(32)));static u32 g_pp_y3[128] __attribute__((aligned(32)));static u32 g_pp_img[8] __attribute__((aligned(32)));static u32 g_pp_dk,g_pp_dw_m1,g_pp_dw_m2,g_pp_dw_m3,g_pp_dw_m4,g_pp_dw_m5,g_pp_dw_m6,g_pp_dw_m7,g_pp_dw_front;
static u32 g_pp_t_wt1,g_pp_wf_wit[32] __attribute__((aligned(32)));static u32 g_p1_b01,g_pp_dw_next,g_pp_w_ref,g_pp_w_m1,g_pp_w_m2_wit;static u32 g_pp_ring_ca,g_pp_ring_ce,g_pp_ring_apm,g_pp_core_xa;static u32 g_pp_core_me4,g_pp_core_ve4,g_pp_core_m_a19,g_pp_core_a1_19,g_pp_core_a2_19;static u32 g_pp_core_m_e20,g_pp_core_e1_20,g_pp_core_e2_20,g_pp_core_m_e19,g_pp_core_e1_19,g_pp_core_e2_19,g_pp_core_de18;static u32 g_pp_k6_sup,g_pp_cg25_mask_u0,g_pp_cg25_val_u0,g_pp_cg25_mask_u2,g_pp_cg25_val_u2,g_pp_cg25_mask_u4;
static u32 g_pp_A_top,g_pp_E_top,g_pp_KW_topL,g_pp_KW_topR,g_pp_KW_m1L,g_pp_KW_m1R,g_pp_K_m2R,g_pp_KW_m3R,g_pp_DW_FP;static u32 g_pp_S0_MA19,g_pp_S0_DK,g_pp_S1_ME20,g_pp_S1_ME19;static u32 g_pp_core_me4_2q,g_pp_core_ve4_2q;
#define B31_DK g_pp_dk
#define R42_DW17 g_pp_dw_m1
#define R42_DW16 g_pp_dw_m2
#define R42_DW14 g_pp_dw_m4
#define R42_DW12 g_pp_dw_m6
static u32 g_pp_s0inv_rows[32] __attribute__((aligned(32)));
static u32 g_pp_s0_rows[32] __attribute__((aligned(32)));
static u32 g_pp_fv_base_0,g_pp_fv_base_1,g_pp_fm6_mask,g_pp_d15_b0,g_pp_d15_b1,g_pp_d15_diff,g_pp_de15_xor,g_pp_s1_de15_xor;
#define R42_W17_L g_pp_w_m1
#define RING_CA g_pp_ring_ca
#define RING_CE g_pp_ring_ce
#define RING_APM g_pp_ring_apm
#define CORE_XA g_pp_core_xa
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
static u32 g_pp_d13[4] __attribute__((aligned(32)));static u32 g_pp_d13_0,g_pp_d13_1,g_pp_d13_2,g_pp_d13_3;static u32 g_pp_w18[4] __attribute__((aligned(32)));static u32 g_pp_d13_imj0[4] __attribute__((aligned(32)));static u32 g_pp_d13_imj1[4] __attribute__((aligned(32)));static u32 g_pp_w14_t[8] __attribute__((aligned(32)));static u32 g_p1_d13_id=0u;
#define R42_NSH 7u
#define R42_TSH_LEN 224u
static u32 g_pp_tsh_sh[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_d7_0[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_d7_1[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_w7_0[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_w7_1[R42_TSH_LEN] __attribute__((aligned(32)));static u32 g_pp_tsh_w6[R42_TSH_LEN] __attribute__((aligned(32)));
#define R42_K6_SUP g_pp_k6_sup
#define R42_NEG_DW14 (0u - g_pp_dw_m4)
typedef struct{u64 w0,w1,w2,w3;}u256_t;
#define P1_CS_INIT_V3 0x00002000u
#define P1_SUB_BLKS 268435456ULL
#define P1_N_SUB 4053239664633446ULL
#define P1_SUB_CAP_Q_B0 1310721u
#define P1_SUB_CAP_Q 220432457u
#define P1_SUB_CAP_P15_C 19465116u
#define P1_SUB_CAP_P15_R 176863492u
#define P1_SUB_CAP_P16_C 70428788u
#define P1_SUB_CAP_P16_R 634298526u
#define P1_SUB_CAP_EX1_R15 141281034u
#define P1_SUB_CAP_EX1_R16 66839658u
#define P1_SUB_CAP_EX1_RR 153484428u
#define P1_SUB_CAP_B31_RR 23960782u
#define P1_SUB_CAP_FUSE_B15_BOK 62252828u
#define P1_SUB_CAP_FUSE_B16_BOK 124474434u
#define P1_SUB_CAP_FUSE_B23_BOK 161493098u
#define P1_SUB_CAP_FUSE_B25_BOK 106206253u
#define P1_SUB_CAP_FUSE_B28_BOK 5923106u
#define P1_SUB_CAP_ADV0_B 667535u
#define P1_SUB_CAP_ADV0_15 659081u
#define P1_SUB_CAP_ADV0_16 662765u
#define P1_SUB_CAP_ADV0_1516 661205u
#define P1_SUB_CAP_ADVC_B 78580783u
#define P1_SUB_CAP_ADVC_15 60810875u
#define P1_SUB_CAP_ADVC_16 73735918u
#define P1_SUB_CAP_ADVC_1516 55830294u
#define P1_SUB_CAP_ADVR15_B 334455451u
#define P1_SUB_CAP_ADVR15_16 191502472u
#define P1_SUB_CAP_ADVR16_B 83612455u
#define P1_SUB_CAP_ADVR16_15 47568266u
#define P1_SUB_CAP_ADVRR_B 310887485u
#define P1_SUB_CAP_PAIR_Q01 25267001u
#define P1_SUB_CAP_PAIR_Q23 25289964u
#define P1_SUB_CAP_PAIR_P15_C 5588975u
#define P1_SUB_CAP_PAIR_P15_R16 50019393u
#define P1_SUB_CAP_PAIR_P16_C 19361415u
#define P1_SUB_CAP_PAIR_P16_R15 201754676u
#define P1_SUB_CAP_QUAD_Q 28203757u
#define P1_SUB_CAP_PS_SH5_CMP 146503813u
#define P1_SUB_CAP_PS_SH5_MCHK 11034896u
#define P1_SUB_CAP_PS_SH5_UPDA 327680u
#define P1_SUB_CAP_PS_SH5_UPDB 1159156u
#define P1_SUB_CAP_PS_SH5_INS 7933495u
#define P1_SUB_CAP_PS_SH5C_INS 3892335u
#define P1_SUB_CAP_PS_SA6_CMP 94250921u
#define P1_SUB_CAP_PS_SA6_INS 7510537u
#define P1_SUB_CAP_PS_SB6_CMP 135060515u
#define P1_SUB_CAP_PS_SB6_MCHK 4975303u
#define P1_SUB_CAP_PS_SB6_UPDB 1986772u
#define P1_SUB_CAP_PS_SB6_INS 6745111u
#define P1_SUB_CAP_PS_SB6C_INS 4196404u
#define P1_SUB_CAP_PS_SA10_CMP 156559485u
#define P1_SUB_CAP_PS_SA10_INS 3580803u
#define P1_SUB_CAP_PS_SA10C_INS 2160177u
#define P1_SUB_CAP_PS_SB10_CMP 168839553u
#define P1_SUB_CAP_PS_SB10_MCHK 23943952u
#define P1_SUB_CAP_PS_SB10_UPDB 9084628u
#define P1_SUB_CAP_PS_SB10_INS 4059970u
#define P1_SUB_CAP_PS_SB10C_INS 1173858u
#define P1_SUB_CAP_B4 21271627u
#define P1_SUB_CAP_B4_F1 10635814u
#define P1_SUB_CAP_LB_EL_B19 70428788u
#define P1_SUB_CAP_LB_EL_SUB 152430302u
#define P1_SUB_CAP_LB_EL_PROP 668201933u
#define P1_SUB_CAP_LB_EL_TAIL 11028101u
#define P1_SUB_CAP_LRH1_D0 171748586u
#define P1_SUB_CAP_LRH1_SUB 39047339u
#define P1_SUB_CAP_LRH1_TAIL 1798535u
#define P1_SUB_CAP_LRH2_D0 595423054u
#define P1_SUB_CAP_LRH2_DPM 331380638u
#define P1_SUB_CAP_LRH2_SUB 113588435u
#define P1_SUB_CAP_LRH2_TAIL 5546189u
#define P1_SUB_CAP_EQ17_RAW 14079054u
#define P1_SUB_CAP_EQ17 14038299u
#define P1_SUB_CAP_D3_B0_PAIR 14038299u
#define P1_SUB_CAP_D3_B0_M0 7022073u
#define P1_SUB_CAP_D3_B0_M1 7006365u
#define P1_SUB_CAP_D3_B2_PAIR 7973961u
#define P1_SUB_CAP_D3_B2_M0 4028879u
#define P1_SUB_CAP_D3_B2_M1 4033839u
#define P1_SUB_CAP_D3_CU 28455285u
#define P1_SUB_CAP_D3_FU 15252794u
#define P1_SUB_CAP_S2 5916643u
#define P1_SUB_CAP_S3 1251478u
#define P1_SUB_CAP_S4 87280u
#define P1_CAP_F14 6959232574705991680ULL
#define P1_CAP_EQ13_HI 2ULL
#define P1_CAP_EQ13_LO 9581782858909515776ULL
#define P1_CAP_EQ13_TRY_HI 567ULL
#define P1_CAP_EQ13_TRY_LO 13996618675105300480ULL
#define P1_CAP_F13_IT_HI 8387ULL
#define P1_CAP_F13_IT_LO 7476824217095241728ULL
#define P1_CAP_F13_VIS_HI 599ULL
#define P1_CAP_F13_VIS_LO 1648950275211264000ULL
#define P1_CAP_F12_IT_HI 3ULL
#define P1_CAP_F12_IT_LO 11375502513564794880ULL
#define P1_CAP_F12_VIS 4765322204925624320ULL
#define P1_CAP_EQ12 4516109722129359872ULL
#define P1_CAP_R11 141783821181843ULL
#define P1_OUT_CAP_R12 256u
#define P1_OUT_CAP_R11 64u
#define P1_OUT_CAP_R10 16u
#define P1_CAP_R10 1733074162ULL
#define P1_CAP_S3 256ULL
#define P1_CAP_R8 2048ULL
#define P1_CAP_F7 16384ULL
#define P1_D_MAX_HOST 65536u
#define P1_OUT_CAP_HOST 4096u
#define P1_DFS_ITERS_HOST 4194304u
#define P1_FIBER_MASK 0xFFFFFFFFu
#define P1_S3_LO18_LIM 262144u
#define P1_S3_TOT_ITERS 33554432u
#define P1_S3_TOT_LEAVES 4194304u
#define P1_S3_ROOT_CAP 128u
#define R42_K_MACRO 4096u
#define R42_W14_ITERS 65536u
#define R42_DC7_LOOP_ITERS 1024u
#define R42_CAP_W16_MACRO 256u
#define R42_CAP_G1_MACRO 8u
#define R42_MAX_CORES 12u
#define R42_AS_CHUNKS 96u
#define R42_POOL_MAX 64u
#define R42_CAND_SIB_CAP 256u
#define R42_P1_PW_CHUNK 29896286753ULL
#define R42_AS_THR0_R96 134316ULL
static const u32 R42_MX_76[76]={0xc03e003cu,0xc01e003cu,0xc03d003cu,0xc01d003cu,0xc03c803cu,0xc01c803cu,0xc03e803cu,0xc01e803cu,0xc87c953cu,0xc85c953cu,0xc87e953cu,0xc85e953cu,0xc87d153cu,0xc85d153cu,0xc87f153cu,0xc85f153cu,0xc0be008cu,0xc09e008cu,0xc0bd008cu,0xc09d008cu,0xc0bc808cu,0xc09c808cu,0xc0be808cu,0xc09e808cu,0xc8fc958cu,0xc8dc958cu,0xc8fe958cu,0xc8de958cu,0xc8fd158cu,0xc8dd158cu,0xc8ff158cu,0xc8df158cu,0xc0000034u,0xc0200034u,0xc8601534u,0xc8401534u,0xc0800084u,0xc0a00084u,0xc8e01584u,0xc8c01584u,0x003e0038u,0x001e0038u,0x003d0038u,0x001d0038u,0x003c8038u,0x001c8038u,0x003e8038u,0x001e8038u,0x087c9538u,0x085c9538u,0x087e9538u,0x085e9538u,0x087d1538u,0x085d1538u,0x087f1538u,0x085f1538u,0x00be0088u,0x009e0088u,0x00bd0088u,0x009d0088u,0x00bc8088u,0x009c8088u,0x00be8088u,0x009e8088u,0x08fc9588u,0x08dc9588u,0x08fe9588u,0x08de9588u,0x08fd1588u,0x08dd1588u,0x08ff1588u,0x08df1588u,0x00800090u,0x00a00090u,0x08e01590u,0x08c01590u};
static const u8 R42_WT_U8[76]={210u,243u,89u,90u,162u,177u,187u,255u,146u,151u,60u,89u,71u,76u,86u,113u,205u,232u,73u,91u,157u,180u,203u,246u,161u,157u,73u,108u,80u,85u,88u,129u,119u,105u,25u,35u,119u,99u,27u,39u,205u,195u,64u,72u,150u,141u,226u,219u,97u,147u,74u,91u,49u,82u,81u,102u,207u,198u,67u,55u,127u,147u,233u,232u,104u,158u,61u,76u,56u,86u,73u,96u,216u,243u,45u,54u};
static const u64 R42_P2_KSCALE_Q24[16]={165753ULL,161879ULL,157867ULL,154417ULL,150814ULL,147702ULL,144433ULL,141601ULL,138612ULL,136017ULL,133269ULL,130877ULL,128339ULL,126125ULL,123771ULL,121715ULL};
static const u64 R42_P2_M_INT[16]={649936051421732088ULL,665489047751972131ULL,682402925253867284ULL,697650091535135124ULL,714318139490046775ULL,729367127980462725ULL,745874883188497080ULL,760793738476960174ULL,777195407633067428ULL,792027386129692289ULL,808357556624364666ULL,823130378687204648ULL,839411327104455679ULL,854142949738062221ULL,870389201533629714ULL,885091420256343509ULL};
static const u64 R42_P2_CAP_F67[16]={313555061ULL,627105829ULL,940651908ULL,1254194518ULL,1567732427ULL,1881267551ULL,2194797912ULL,2508326078ULL,2821849395ULL,3135371039ULL,3448887740ULL,3762403236ULL,4075913692ULL,4389423371ULL,4702927913ULL,5016432069ULL};
static const u64 R42_P2_CAP_A4[16]={987003800ULL,1749440740ULL,2338405128ULL,2793366098ULL,3144812617ULL,3416296688ULL,3626011670ULL,3788011502ULL,3913152516ULL,4009820970ULL,4084495050ULL,4142178999ULL,4186738477ULL,4221159613ULL,4247749121ULL,4268288883ULL};
static const u64 R42_P2_CAP_A5[16]={517360339ULL,973019382ULL,1374335735ULL,1727790400ULL,2039091446ULL,2313266187ULL,2554742371ULL,2767419685ULL,2954732732ULL,3119706499ULL,3265005207ULL,3392975338ULL,3505683528ULL,3604949944ULL,3692377673ULL,3769378620ULL};
static const u64 R42_P2_CAP_A6[16]={264837929ULL,513507407ULL,746995525ULL,966229111ULL,1172078408ULL,1365360533ULL,1546842715ULL,1717245346ULL,1877244835ULL,2027476299ULL,2168536078ULL,2300984108ULL,2425346138ULL,2542115823ULL,2651756676ULL,2754703917ULL};
static const u64 R42_P2_CAP_A7[16]={67385506ULL,133724267ULL,199032541ULL,263326338ULL,326621415ULL,388933287ULL,450277225ULL,510668266ULL,570121211ULL,628650633ULL,686270878ULL,742996067ULL,798840106ULL,853816681ULL,907939266ULL,961221129ULL};
static const u64 R42_P2_CAP_A8[16]={16920602ULL,33775204ULL,50564064ULL,67287439ULL,83945583ULL,100538752ULL,117067199ULL,133531176ULL,149930935ULL,166266726ULL,182538799ULL,198747402ULL,214892782ULL,230975188ULL,246994863ULL,262952053ULL};
static const u64 R42_P2_CAP_W0[16]={8676048687ULL,17352097373ULL,26028146059ULL,34704194746ULL,43380243432ULL,52056292118ULL,60732340804ULL,69408389491ULL,78084438177ULL,86760486863ULL,95436535550ULL,104112584236ULL,112788632922ULL,121464681608ULL,130140730295ULL,138816778981ULL};
static const u64 R42_P2_CAP_W1[16]={8676048687ULL,17352097373ULL,26028146059ULL,34704194746ULL,43380243432ULL,52056292118ULL,60732340804ULL,69408389491ULL,78084438177ULL,86760486863ULL,95436535550ULL,104112584236ULL,112788632922ULL,121464681608ULL,130140730295ULL,138816778981ULL};
static const u64 R42_P2_CAP_W2[16]={4338024344ULL,8676048687ULL,13014073030ULL,17352097373ULL,21690121716ULL,26028146059ULL,30366170402ULL,34704194746ULL,39042219089ULL,43380243432ULL,47718267775ULL,52056292118ULL,56394316461ULL,60732340804ULL,65070365148ULL,69408389491ULL};
static const u64 R42_P2_CAP_W3[16]={2169012172ULL,4338024344ULL,6507036515ULL,8676048687ULL,10845060858ULL,13014073030ULL,15183085201ULL,17352097373ULL,19521109545ULL,21690121716ULL,23859133888ULL,26028146059ULL,28197158231ULL,30366170402ULL,32535182574ULL,34704194746ULL};
static const u64 R42_P2_CAP_W4[16]={1084506086ULL,2169012172ULL,3253518258ULL,4338024344ULL,5422530429ULL,6507036515ULL,7591542601ULL,8676048687ULL,9760554773ULL,10845060858ULL,11929566944ULL,13014073030ULL,14098579116ULL,15183085201ULL,16267591287ULL,17352097373ULL};
static const u64 R42_P2_CAP_W5[16]={542253043ULL,1084506086ULL,1626759129ULL,2169012172ULL,2711265215ULL,3253518258ULL,3795771301ULL,4338024344ULL,4880277387ULL,5422530429ULL,5964783472ULL,6507036515ULL,7049289558ULL,7591542601ULL,8133795644ULL,8676048687ULL};
static const u64 R42_P2_CAP_W6[16]={271126522ULL,542253043ULL,813379565ULL,1084506086ULL,1355632608ULL,1626759129ULL,1897885651ULL,2169012172ULL,2440138694ULL,2711265215ULL,2982391736ULL,3253518258ULL,3524644779ULL,3795771301ULL,4066897822ULL,4338024344ULL};
static const u64 R42_P2_CAP_W7[16]={67781631ULL,135563261ULL,203344892ULL,271126522ULL,338908152ULL,406689783ULL,474471413ULL,542253043ULL,610034674ULL,677816304ULL,745597934ULL,813379565ULL,881161195ULL,948942826ULL,1016724456ULL,1084506086ULL};
static const u64 R42_P2_CAP_W8[16]={16945408ULL,33890816ULL,50836223ULL,67781631ULL,84727038ULL,101672446ULL,118617854ULL,135563261ULL,152508669ULL,169454076ULL,186399484ULL,203344892ULL,220290299ULL,237235707ULL,254181114ULL,271126522ULL};
#define R42_DB_W2 451ULL
#define R42_DB_W1 16984930398027646510ULL
#define R42_DB_W0 6267345524089763860ULL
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
typedef struct{u32 AL10,AR10,AL9,AR9,AL8,AR8;u32 EL13,ER13,EL12,ER12;u32 T1_14_L,T1_14_R,T1_13_L,T1_13_R,T1_12_L,T1_12_R,T1_11_L,T1_11_R;u32 T1_10_Lb,T1_10_Rb,CE10_Lb,CE10_Rb;u32 EL11_b,ER11_b;u32 w15,w16,w14;u32 t4,b01,d13_id,sh,shi;}f14_surv_t;typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u1_t;typedef struct{u8 v;u8 _pad[31];}__attribute__((aligned(32)))w256_u8_t;typedef struct{u32 v;u32 _pad[7];}__attribute__((aligned(32)))w256_u32_t;
typedef struct{u64 v;u64 _pad[3];}__attribute__((aligned(32)))w256_u64_t;typedef char _c99_sa_1[(sizeof(w256_u1_t)==32u)?1:-1];typedef char _c99_sa_2[(sizeof(w256_u8_t)==32u)?1:-1];typedef char _c99_sa_3[(sizeof(w256_u32_t)==32u)?1:-1];typedef char _c99_sa_4[(sizeof(w256_u64_t)==32u)?1:-1];static f14_surv_t g_surv_f14;
#define P1_CAP_RCH_HI 1ULL
static u64 g_win_rch_hi=0ULL,g_win_rch_lo=0ULL;static u64 g_win_n_eq13_try_hi=0ULL,g_win_n_eq13_try_lo=0ULL,g_win_n_eq13_hi=0ULL,g_win_n_eq13_lo=0ULL,g_win_f13_it_hi=0ULL,g_win_f13_it_lo=0ULL,g_win_f13_vis_hi=0ULL,g_win_f13_vis_lo=0ULL,g_win_f12_it_hi=0ULL,g_win_f12_it_lo=0ULL,g_win_f12_vis=0ULL,g_win_n_eq12=0ULL,g_win_n_r11=0ULL,g_win_n_r10=0ULL,g_win_n_s3=0ULL,g_win_n_r8=0ULL,g_win_n_f7=0ULL;static u32 g_p1_win_done=0u;static u32 g_p1_dw11=0u;
#define ALWAYS_INLINE static inline __attribute__((always_inline,unused))
#define LOCAL_NOINLINE __attribute__((noinline)) static
#if defined(__clang__)
#define LOCAL_COLD __attribute__((noinline,minsize)) static
#else
#define LOCAL_COLD __attribute__((noinline,cold)) static
#endif
#define R42_V7_NSIB_MAX R42_V7_CUT3_M
typedef struct{
u32 C7B,C6B,CGIV,M54X,CH54B,CH54X; u32 S6_0,S6_1,S6_2,S6_3,S6_4,S6_5,S6_6,S6_7; u32 WL_6,WL_7,WL_8,WL_9,WL_10,WL_11,WL_12,WL_13,WL_14,WL_15,W16; u32 WR_8,WR_9,WR_10; u32 L17_0,L17_1,L17_2,L17_3,L17_4,L17_5,L17_6,L17_7; u32 B01,D13_ID,D7,D6,SH,D12,W17_REF,CI; u32 F6_AM[18]; u64 Z_SIB; u8 F6_NA[9],F6_AR[9],SI,F6_PAD[5]; }r42_v7_sib_t; typedef struct{u32 off,nsib;u64 top_z;}v103_cmeta_t; typedef struct{r42_v7_sib_t s0,s1,s2,s3,s4,s5,s6,s7;}r42_sib8_t;
typedef struct{r42_sib8_t lo,hi;}r42_sib16_t; typedef struct{
u32 g,m,x,k,klo,d,e,f,sh; u32 a0,a2,a3,a4,a5,a6,a8,a9,a10,a11,a12,a13,a14,a15,a16,a17; u8 n0,n1,n2,n3,n4,n5,n6,n7,n8,r0,r1,r2,r3,r4,r5,r6,r7,r8,b0_k,pad; }r42_v8b_hs_t; typedef struct{r42_v8b_hs_t h0,h1,h2,h3,h4,h5,h6,h7;}r42_hs8_t; typedef struct{r42_hs8_t lo,hi;}r42_hs16_t; typedef struct{u32 w6,p,da,db,dc;}v103_w6_st_t; typedef struct{v103_w6_st_t s0,s1,s2,s3,s4,s5,s6,s7;}v103_w6_st8_t; typedef struct{v103_w6_st8_t lo,hi;}v103_w6_st16_t;
static u32 g_v7_nsib=0u,g_v7_has_d7_0=0u;
static u8 g_pp_f6_na[2016] __attribute__((aligned(32)));
static u8 g_pp_f6_ar[2016] __attribute__((aligned(32)));
static u32 g_pp_f6_am[4032] __attribute__((aligned(32)));
static u32 g_pp_f6_cnt[224] __attribute__((aligned(32)));
static u64 g_p2_rlo_a4,g_p2_rlo_a5,g_p2_rlo_a6,g_p2_rlo_a7,g_p2_rlo_a8; static u64 g_p2_rhi_a4,g_p2_rhi_a5,g_p2_rhi_a6,g_p2_rhi_a7,g_p2_rhi_a8; static u64 g_p2_hc_a4,g_p2_hc_a5,g_p2_hc_a6,g_p2_hc_a7,g_p2_hc_a8; static u64 g_p2_rlo_w0,g_p2_rlo_w1,g_p2_rlo_w2,g_p2_rlo_w3,g_p2_rlo_w4,g_p2_rlo_w5,g_p2_rlo_w6,g_p2_rlo_w7,g_p2_rlo_w8; static u64 g_p2_rhi_w0,g_p2_rhi_w1,g_p2_rhi_w2,g_p2_rhi_w3,g_p2_rhi_w4,g_p2_rhi_w5,g_p2_rhi_w6,g_p2_rhi_w7,g_p2_rhi_w8;
static u64 g_p2_hc_w0,g_p2_hc_w1,g_p2_hc_w2,g_p2_hc_w3,g_p2_hc_w4,g_p2_hc_w5,g_p2_hc_w6,g_p2_hc_w7,g_p2_hc_w8; static u64 g_p2_cap_a4,g_p2_cap_a5,g_p2_cap_a6,g_p2_cap_a7,g_p2_cap_a8; static u64 g_p2_cap_w0,g_p2_cap_w1,g_p2_cap_w2,g_p2_cap_w3,g_p2_cap_w4,g_p2_cap_w5,g_p2_cap_w6,g_p2_cap_w7,g_p2_cap_w8; static u64 g_p2_cap_f67,g_p2_gm_hi,g_p2_gm_lo; static u32 g_p2_stop=0u,g_pool_nb=0u,g_pool_bi=0u,g_as_ncand=0u,g_as_t_stop=0u;
static v103_cmeta_t g_cand_meta[12];
static u32 g_v9_win_ci=0xFFFFFFFFu;
ALWAYS_INLINE void v103_p2_ring_tick(u64*lo,u64*hi,u64*hc,u64 cap){
u64 l=(*lo>>1u)|(*lo<<63u);*lo=l;
if(l&1ULL){u64 h=(*hi>>1u)|(*hi<<63u);*hi=h;if(h&1ULL){u64 v=*hc+1ULL;*hc=v;if(v>=cap){*hc=cap;g_p2_stop=1u;}}}
}
static union{
struct{
u32 ht_k[32768] __attribute__((aligned(32))); u16 ht_c[32768] __attribute__((aligned(32))); u32 ht_ab[32768] __attribute__((aligned(32))); }p0; struct{
w256_u32_t r13_buf[P1_OUT_CAP_HOST] __attribute__((aligned(32))); w256_u32_t r11_buf[P1_OUT_CAP_R11] __attribute__((aligned(32))); w256_u32_t r10_buf[P1_OUT_CAP_R10] __attribute__((aligned(32))); w256_u32_t r12_buf[P1_OUT_CAP_R12] __attribute__((aligned(32))); w256_u32_t s3_union[2u*P1_S3_ROOT_CAP] __attribute__((aligned(32))); w256_u1_t s3_dp[128] __attribute__((aligned(32))); w256_u1_t s3_valid[128] __attribute__((aligned(32)));
w256_u8_t s3_stk_st[64] __attribute__((aligned(32))); w256_u8_t s3_stk_u[64] __attribute__((aligned(32))); w256_u32_t s3_stk_acc[64] __attribute__((aligned(32))); r42_v7_sib_t v7_sib[R42_V7_NSIB_MAX] __attribute__((aligned(32))); r42_v7_sib_t cand_sib[R42_CAND_SIB_CAP] __attribute__((aligned(32))); r42_sib16_t pool0,pool1,pool2,pool3 __attribute__((aligned(32))); r42_hs16_t hs0,hs1,hs2,hs3 __attribute__((aligned(32)));
v103_w6_st16_t dc8_0,dc8_1,dc8_2,dc8_3 __attribute__((aligned(32))); }p12; }g_arena __attribute__((aligned(32)));
#define g_v7_sib g_arena.p12.v7_sib
#define g_r12_buf g_arena.p12.r12_buf
#define g_s3_union g_arena.p12.s3_union
#define g_s3_dp g_arena.p12.s3_dp
#define g_s3_valid g_arena.p12.s3_valid
#define g_s3_stk_st g_arena.p12.s3_stk_st
#define g_s3_stk_u g_arena.p12.s3_stk_u
#define g_s3_stk_acc g_arena.p12.s3_stk_acc
#define g_cand_sib g_arena.p12.cand_sib
#define g_pool_s0 g_arena.p12.pool0
#define g_pool_s1 g_arena.p12.pool1
#define g_pool_s2 g_arena.p12.pool2
#define g_pool_s3 g_arena.p12.pool3
#define g_hs0 g_arena.p12.hs0
#define g_hs1 g_arena.p12.hs1
#define g_hs2 g_arena.p12.hs2
#define g_hs3 g_arena.p12.hs3
#define g_dc8_0 g_arena.p12.dc8_0
#define g_dc8_1 g_arena.p12.dc8_1
#define g_dc8_2 g_arena.p12.dc8_2
#define g_dc8_3 g_arena.p12.dc8_3

typedef char _c99_sa_5[(sizeof(g_arena.p12)<=sizeof(g_arena.p0))?1:-1]; typedef char _c99_sa_6[((sizeof(g_arena.p0.ht_k)% 32u)==0u&&(sizeof(g_arena.p0.ht_c)% 32u)==0u)?1:-1];
#define g_pp_ht_k g_arena.p0.ht_k
#define g_pp_ht_c g_arena.p0.ht_c
#define g_pp_ht_ab g_arena.p0.ht_ab
static u32 g_c_C7B=0u,g_c_C6B=0u,g_c_CGIV=0u,g_c_M54X=0u,g_c_CH54B=0u,g_c_CH54X=0u; static u32 g_c_S6_0=0u,g_c_S6_1=0u,g_c_S6_2=0u,g_c_S6_3=0u,g_c_S6_4=0u,g_c_S6_5=0u,g_c_S6_6=0u,g_c_S6_7=0u; static u32 g_c_WL_6=0u,g_c_WL_7=0u,g_c_WL_8=0u,g_c_WL_9=0u,g_c_WL_10=0u,g_c_WL_11=0u,g_c_WL_12=0u,g_c_WL_13=0u,g_c_WL_14=0u,g_c_WL_15=0u,g_c_W16=0u; static u32 g_c_WR_8=0u,g_c_WR_9=0u,g_c_WR_10=0u;
static u32 g_c_L17_0=0u,g_c_L17_1=0u,g_c_L17_2=0u,g_c_L17_3=0u,g_c_L17_4=0u,g_c_L17_5=0u,g_c_L17_6=0u,g_c_L17_7=0u; static u32 g_c_B01=0u,g_c_D13_ID=0u,g_c_D7=0u,g_c_D6=0u,g_c_SH=0u; static u32 g_p1_dw12=0u,g_p1_w17_ref=0u,g_p1_ci=0u; static u32 g_c_D12=0u,g_c_W17_REF=0u,g_c_CI=0u;

#define g_r13_buf g_arena.p12.r13_buf
#define g_r11_buf g_arena.p12.r11_buf
#define g_r10_buf g_arena.p12.r10_buf
static u32 g_ncores=0u;
#define g_s3_w9 (&g_s3_union[0])
#define g_s3_w8 (&g_s3_union[P1_S3_ROOT_CAP])
static w256_u64_t g_ext_reach[32] __attribute__((aligned(32)));static w256_u64_t g_ext_valid[32] __attribute__((aligned(32)));static w256_u8_t g_ext_stk_su[32] __attribute__((aligned(32)));static w256_u8_t g_s3_dw_hi[16] __attribute__((aligned(32)));static w256_u8_t g_s3_k_lo[16] __attribute__((aligned(32)));static w256_u8_t g_s3_chd[16] __attribute__((aligned(32)));static w256_u8_t g_s3_s0L_b[16] __attribute__((aligned(32)));
static w256_u8_t g_s3_s0R_b[16] __attribute__((aligned(32)));static u64 g_macro_n_f67=0ULL,g_macro_n_w16=0ULL,g_macro_n_g1=0ULL; static u32 g_p2_b0_c0=0u,g_p2_b0_c1=0u,g_p2_b0_c2=0u,g_p2_b0_c3=0u; u8 g_r42_out_m0[128] __attribute__((aligned(32)));u8 g_r42_out_m1[128] __attribute__((aligned(32)));u32 g_r42_found=0u; static u32 g_p1_dfs_go;
ALWAYS_INLINE void r42_v5c_ring64x64_tick(u64*lo,u64*hi,u32*cnt,u32 cap4096){u64 l=*lo;l=(l>>1u)|(l<<63u);*lo=l;if(l&1ULL){u64 h=*hi;h=(h>>1u)|(h<<63u);*hi=h;if(h&1ULL){u32 c=*cnt+1u;*cnt=c;if(c>=cap4096){*cnt=cap4096;g_p1_dfs_go=0u;}}}}
#undef USE_DM16
#ifndef R42_V10_P1_SLASH_CLEAN_H
#define R42_V10_P1_SLASH_CLEAN_H
#include <stdint.h>
#if defined(__GNUC__) || defined(__clang__)
#define R42S_INLINE static inline __attribute__((always_inline,unused))
#else
#define R42S_INLINE static inline __attribute__((unused))
#endif
R42S_INLINE uint32_t r42s_bor3(uint32_t bi,uint32_t x,uint32_t u){
return bi^((x^1u)&(u^bi)); }
R42S_INLINE uint32_t r42s_f13_step_k2s0_bits(
uint32_t st,uint32_t u,
uint32_t ca1,uint32_t ca2,uint32_t ce1,uint32_t ce2,
uint32_t mar_b,uint32_t mar_x,uint32_t mal_b,uint32_t mal_x,
uint32_t cer_b,uint32_t cer_e,uint32_t cel_b,uint32_t cel_e,uint32_t rh_raw){
uint32_t b0=st&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u; uint32_t c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u; uint32_t x0=ca1^b0,x1=ca2^b1,x2=ce1^b2,x3=ce2^b3; uint32_t d0=x0^u,d1=x1^u,d2=x2^u,d3=x3^u; uint32_t nb0=r42s_bor3(b0,x0,u),nb1=r42s_bor3(b1,x1,u); uint32_t nb2=r42s_bor3(b2,x2,u),nb3=r42s_bor3(b3,x3,u); uint32_t mR=mar_b^(mar_x&d0),mL=mal_b^(mal_x&d1); uint32_t cR=cer_b^(cer_e&d2),cL=cel_b^(cel_e&d3); uint32_t rh=rh_raw^1u,nmL=mL^1u,ncR=cR^1u;
uint32_t fa0=mR^cL,s0_=fa0^nmL,k0=(mR&cL)|(fa0&nmL); uint32_t fa1=ncR^rh,s1_=fa1^c0,k1=(ncR&rh)|(fa1&c0);
if(s0_^s1_)return 0u;
uint32_t k2=s0_; uint32_t fa2=k0^k1,s2_=fa2^k2,u1=(k0&k1)|(fa2&k2); uint32_t nc0=s2_^c1,u2=s2_&c1; uint32_t fa3=u1^u2,nc1=fa3^c2,nc2=(u1&u2)|(fa3&c2); return 0x80u|nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|
(nc0<<4u)|(nc1<<5u)|(nc2<<6u); }
R42S_INLINE uint32_t r42s_f13_b0_joint_30(
uint32_t ca1,uint32_t ca2,uint32_t ce1,uint32_t ce2,
uint32_t mar_b,uint32_t mar_x,uint32_t mal_b,uint32_t mal_x,
uint32_t cer_b,uint32_t cer_e,uint32_t cel_b,uint32_t cel_e,uint32_t rh_raw,
uint32_t*r0_out,uint32_t*r1_out){
uint32_t mR0=mar_b^(mar_x&ca1),mL0=mal_b^(mal_x&ca2); uint32_t cR0=cer_b^(cer_e&ce1),cL0=cel_b^(cel_e&ce2); uint32_t nrh=rh_raw^1u; uint32_t fa0_0=mR0^cL0,s0_0=fa0_0^(mL0^1u); uint32_t ncR0=cR0^1u,fa1_0=ncR0^nrh,s1_0=fa1_0^1u; uint32_t ok0=(s0_0^s1_0)^1u; uint32_t ok1=ok0^mar_x^mal_x^cer_e^cel_e;
if(ok0){
uint32_t k0_0=(mR0&cL0)|(fa0_0&(mL0^1u)),k1_0=ncR0|nrh; uint32_t fa2_0=k0_0^k1_0,s2_0=fa2_0^s0_0,u1_0=(k0_0&k1_0)|(fa2_0&s0_0); uint32_t nc0=s2_0^1u,nc1=u1_0^s2_0,nc2=u1_0&s2_0; *r0_out=0x80u|(nc0<<4u)|(nc1<<5u)|(nc2<<6u); }else{
*r0_out=0u; }
if(ok1){
uint32_t mR1=mR0^mar_x,mL1=mL0^mal_x,cR1=cR0^cer_e,cL1=cL0^cel_e; uint32_t fa0_1=mR1^cL1,s0_1=fa0_1^(mL1^1u),k0_1=(mR1&cL1)|(fa0_1&(mL1^1u)); uint32_t ncR1=cR1^1u,k1_1=ncR1|nrh; uint32_t fa2_1=k0_1^k1_1,s2_1=fa2_1^s0_1,u1_1=(k0_1&k1_1)|(fa2_1&s0_1); uint32_t nc0=s2_1^1u,nc1=u1_1^s2_1,nc2=u1_1&s2_1; *r1_out=0x80u|(ca1^1u)|((ca2^1u)<<1u)|((ce1^1u)<<2u)|((ce2^1u)<<3u)|
(nc0<<4u)|(nc1<<5u)|(nc2<<6u); }else{
*r1_out=0u; }
return ok0|(ok1<<1u); }
R42S_INLINE uint32_t r42s_f13_b2_joint(
uint32_t st,
uint32_t ca1,uint32_t ca2,uint32_t ce1,uint32_t ce2,
uint32_t mar_b,uint32_t mar_x,uint32_t mal_b,uint32_t mal_x,
uint32_t cer_b,uint32_t cer_e,uint32_t cel_b,uint32_t cel_e,uint32_t rh_raw,
uint32_t*r0_out,uint32_t*r1_out){
uint32_t b0=st&1u,b1=(st>>1u)&1u,b2=(st>>2u)&1u,b3=(st>>3u)&1u; uint32_t c0=(st>>4u)&1u,c1=(st>>5u)&1u,c2=(st>>6u)&1u; uint32_t x0=ca1^b0,x1=ca2^b1,x2=ce1^b2,x3=ce2^b3; uint32_t mR0=mar_b^(mar_x&x0),mL0=mal_b^(mal_x&x1); uint32_t cR0=cer_b^(cer_e&x2),cL0=cel_b^(cel_e&x3); uint32_t nrh=rh_raw^1u; uint32_t fa0_0=mR0^cL0,s0_0=fa0_0^(mL0^1u); uint32_t ncR0=cR0^1u,fa1_0=ncR0^nrh,s1_0=fa1_0^c0; uint32_t ok0=(s0_0^s1_0)^1u; uint32_t ok1=ok0^mar_x^mal_x^cer_e^cel_e;
if(ok0){
uint32_t k0_0=(mR0&cL0)|(fa0_0&(mL0^1u)),k1_0=(ncR0&nrh)|(fa1_0&c0); uint32_t fa2_0=k0_0^k1_0,s2_0=fa2_0^s0_0,u1_0=(k0_0&k1_0)|(fa2_0&s0_0); uint32_t nc0=s2_0^c1,u2=s2_0&c1,fa3=u1_0^u2,nc1=fa3^c2,nc2=(u1_0&u2)|(fa3&c2); *r0_out=0x80u|(x0&b0)|((x1&b1)<<1u)|((x2&b2)<<2u)|((x3&b3)<<3u)|
(nc0<<4u)|(nc1<<5u)|(nc2<<6u); }else{
*r0_out=0u; }
if(ok1){
uint32_t mR1=mR0^mar_x,mL1=mL0^mal_x,cR1=cR0^cer_e,cL1=cL0^cel_e; uint32_t fa0_1=mR1^cL1,s0_1=fa0_1^(mL1^1u),k0_1=(mR1&cL1)|(fa0_1&(mL1^1u)); uint32_t ncR1=cR1^1u,fa1_1=ncR1^nrh,k1_1=(ncR1&nrh)|(fa1_1&c0); uint32_t fa2_1=k0_1^k1_1,s2_1=fa2_1^s0_1,u1_1=(k0_1&k1_1)|(fa2_1&s0_1); uint32_t nc0=s2_1^c1,u2=s2_1&c1,fa3=u1_1^u2,nc1=fa3^c2,nc2=(u1_1&u2)|(fa3&c2); *r1_out=0x80u|((x0^1u)|b0)|(((x1^1u)|b1)<<1u)|(((x2^1u)|b2)<<2u)|
(((x3^1u)|b3)<<3u)|(nc0<<4u)|(nc1<<5u)|(nc2<<6u); }else{
*r1_out=0u; }
return ok0|(ok1<<1u); }
typedef struct{
uint32_t mask; uint16_t tag; uint8_t valid; uint8_t mrg; }r42s_s32_slot_t; R42S_INLINE uint32_t r42s_s32_slot_touch(r42s_s32_slot_t*s,uint16_t tag,uint32_t mask,uint8_t mrg){
if(!s->valid){
s->tag=tag; s->mask=mask; s->mrg=mrg; s->valid=1u; return 1u; }
if(s->tag==tag){
s->mask|=mask; s->mrg=1u; return 2u; }
return 0u; }
#endif
#ifndef R42_DC1_KREY120_H
#define R42_DC1_KREY120_H
#include <stdint.h>
#ifndef R42_DC1_U32_TYPEDEF
#define R42_DC1_U32_TYPEDEF
typedef uint32_t r42_u32; typedef uint64_t r42_u64;
#endif
typedef struct{
r42_u64 a0,a1; r42_u64 b0,b1; r42_u64 c0,c1; r42_u64 k0,k1; r42_u64 v0,v1; }r42_krey64_fast_t;
static inline r42_u32 r42_dc1_bitrev32(r42_u32 x){
x=((x&0x55555555u)<<1u)|((x>>1u)&0x55555555u); x=((x&0x33333333u)<<2u)|((x>>2u)&0x33333333u); x=((x&0x0F0F0F0Fu)<<4u)|((x>>4u)&0x0F0F0F0Fu); x=((x&0x00FF00FFu)<<8u)|((x>>8u)&0x00FF00FFu); return(x<<16u)|(x>>16u); }
static inline void r42_krey64f_init(r42_krey64_fast_t*s,
r42_u32 kw0,r42_u32 kw1,r42_u32 kw2,r42_u32 kw3,
r42_u32 vw0,r42_u32 vw1,r42_u32 vw2,r42_u32 vw3){
r42_u32 rk0=r42_dc1_bitrev32(kw0),rk1=r42_dc1_bitrev32(kw1),rk2=r42_dc1_bitrev32(kw2); r42_u32 rv0=r42_dc1_bitrev32(vw0),rv1=r42_dc1_bitrev32(vw1),rv2=r42_dc1_bitrev32(vw2),rv3=r42_dc1_bitrev32(vw3); s->a0=(r42_u64)rk1|((r42_u64)rk0<<32u); s->a1=(r42_u64)(rk2&0xFFFFFFF8u); s->b0=(r42_u64)rv1|((r42_u64)rv0<<32u); s->b1=(r42_u64)(rv2&0xFFFFF000u); s->c0=((r42_u64)((rv3<<20u)|0x000FFFFFu))|((r42_u64)((rv2<<20u)|(rv3>>12u))<<32u); s->c1=0xFFFC0000ULL|(0xFFFFFFFFULL<<32u);
s->k0=(r42_u64)kw0|((r42_u64)kw1<<32u); s->k1=(r42_u64)kw2|((r42_u64)kw3<<32u); s->v0=(r42_u64)vw0|((r42_u64)vw1<<32u); s->v1=(r42_u64)vw2|((r42_u64)vw3<<32u);
for(r42_u32 r=0u;r<18u;r++){
r42_u64 a0=s->a0,a1=s->a1,b0=s->b0,b1=s->b1,c0=s->c0,c1=s->c1; r42_u64 a_lo=a1|((a0&0xFFFFFFFFULL)<<32u),a_hi=a0>>32u; r42_u64 b_lo=b1|((b0&0xFFFFFFFFULL)<<32u),b_hi=b0>>32u; r42_u64 a65=(a_lo>>30u)|(a_hi<<34u); r42_u64 a92=(a_lo>>3u)|(a_hi<<61u); r42_u64 a90=(a_lo>>5u)|(a_hi<<59u); r42_u64 a91=(a_lo>>4u)|(a_hi<<60u); r42_u64 a68=(a_lo>>27u)|(a_hi<<37u); r42_u64 b68=(b_lo>>27u)|(b_hi<<37u); r42_u64 b83=(b_lo>>12u)|(b_hi<<52u); r42_u64 b81=(b_lo>>14u)|(b_hi<<50u);
r42_u64 b82=(b_lo>>13u)|(b_hi<<51u); r42_u64 b77=(b_lo>>18u)|(b_hi<<46u); r42_u64 c65=(c1>>62u)|(c0<<2u); r42_u64 c110=(c1>>17u)|(c0<<47u); r42_u64 c108=(c1>>19u)|(c0<<45u); r42_u64 c109=(c1>>18u)|(c0<<46u); r42_u64 c86=(c1>>41u)|(c0<<23u); r42_u64 t1=a65^a92; r42_u64 t2=b68^b83; r42_u64 t3=c65^c110^s->k0; r42_u64 n1=t1^(a90&a91)^b77^s->v0; r42_u64 n2=t2^(b81&b82)^c86; r42_u64 n3=t3^(c108&c109)^a68; s->a1=a_hi;s->a0=n3; s->b1=b_hi;s->b0=n1; s->c1=c0;s->c0=n2;
r42_u64 tk=s->k0;s->k0=s->k1;s->k1=tk; r42_u64 tv=s->v0;s->v0=s->v1;s->v1=tv; }
}
static inline r42_u64 r42_krey64f_step(r42_krey64_fast_t*s){
r42_u64 a0=s->a0,a1=s->a1,b0=s->b0,b1=s->b1,c0=s->c0,c1=s->c1; r42_u64 a_lo=a1|((a0&0xFFFFFFFFULL)<<32u),a_hi=a0>>32u; r42_u64 b_lo=b1|((b0&0xFFFFFFFFULL)<<32u),b_hi=b0>>32u; r42_u64 a65=(a_lo>>30u)|(a_hi<<34u); r42_u64 a92=(a_lo>>3u)|(a_hi<<61u); r42_u64 a90=(a_lo>>5u)|(a_hi<<59u); r42_u64 a91=(a_lo>>4u)|(a_hi<<60u); r42_u64 a68=(a_lo>>27u)|(a_hi<<37u); r42_u64 b68=(b_lo>>27u)|(b_hi<<37u); r42_u64 b83=(b_lo>>12u)|(b_hi<<52u); r42_u64 b81=(b_lo>>14u)|(b_hi<<50u);
r42_u64 b82=(b_lo>>13u)|(b_hi<<51u); r42_u64 b77=(b_lo>>18u)|(b_hi<<46u); r42_u64 c65=(c1>>62u)|(c0<<2u); r42_u64 c110=(c1>>17u)|(c0<<47u); r42_u64 c108=(c1>>19u)|(c0<<45u); r42_u64 c109=(c1>>18u)|(c0<<46u); r42_u64 c86=(c1>>41u)|(c0<<23u); r42_u64 t1=a65^a92; r42_u64 t2=b68^b83; r42_u64 t3=c65^c110^s->k0; r42_u64 z=t1^t2^t3; r42_u64 n1=t1^(a90&a91)^b77^s->v0; r42_u64 n2=t2^(b81&b82)^c86; r42_u64 n3=t3^(c108&c109)^a68; s->a1=a_hi;s->a0=n3; s->b1=b_hi;s->b0=n1;
s->c1=c0;s->c0=n2; r42_u64 tk=s->k0;s->k0=s->k1;s->k1=tk; r42_u64 tv=s->v0;s->v0=s->v1;s->v1=tv; return z; }
static inline void r42_krey64f_draw_120(r42_krey64_fast_t*s,r42_u64*r0,r42_u64*r1){
*r0=r42_krey64f_step(s); *r1=r42_krey64f_step(s)&0x00FFFFFFFFFFFFFFULL; }
static inline void r42_unpack_120_cfg4_p0(
r42_u64 r0,r42_u64 r1,
r42_u32*o_A17,r42_u32*o_db,r42_u32*o_gb,r42_u32*o_hb,r42_u32*o_ER15,r42_u32*o_AL15){
*o_A17=0xb29c0ae4u|(((r42_u32)(r0&0x1ULL))<<1u)|(((r42_u32)((r0>>1u)&0x1ULL))<<3u)|(((r42_u32)((r0>>2u)&0x3ULL))<<13u)|(((r42_u32)((r0>>4u)&0x1ULL))<<24u)|(((r42_u32)((r0>>5u)&0x1ULL))<<26u);
*o_db=0x40010000u|((r42_u32)((r0>>6u)&0x3fULL))|(((r42_u32)((r0>>12u)&0x3ULL))<<7u)|(((r42_u32)((r0>>14u)&0x3fULL))<<10u)|(((r42_u32)((r0>>20u)&0x1ULL))<<17u)|(((r42_u32)((r0>>21u)&0x1ULL))<<19u)|(((r42_u32)((r0>>22u)&0xfULL))<<21u)|(((r42_u32)((r0>>26u)&0x7ULL))<<26u)|(((r42_u32)((r0>>29u)&0x1ULL))<<31u);
*o_gb=0x00140028u|((r42_u32)((r0>>30u)&0x3ULL))|(((r42_u32)((r0>>32u)&0x1ULL))<<6u)|(((r42_u32)((r0>>33u)&0x1ULL))<<11u)|(((r42_u32)((r0>>34u)&0x1ULL))<<14u)|(((r42_u32)((r0>>35u)&0x1ULL))<<24u)|(((r42_u32)((r0>>36u)&0x1ULL))<<29u)|(((r42_u32)((r0>>37u)&0x1ULL))<<31u);
*o_hb=0x00001400u|((r42_u32)((r0>>38u)&0x1ffULL))|(((r42_u32)((r0>>47u)&0x1ULL))<<11u)|(((r42_u32)((r0>>48u)&0x7ULL))<<13u)|(((r42_u32)((r0>>51u)&0x1ULL))<<17u)|(((r42_u32)((r0>>52u)&0x3ffULL))<<19u)|(((r42_u32)((r0>>62u)&0x1ULL))<<31u); *o_ER15=0x40000200u|(((r42_u32)(r0>>63u))|(((r42_u32)(r1&0xffULL))<<1u))|(((r42_u32)((r1>>8u)&0x1ULL))<<11u)|(((r42_u32)((r1>>9u)&0x7ULL))<<13u)|(((r42_u32)((r1>>12u)&0x1fffULL))<<17u)|(((r42_u32)((r1>>25u)&0x1ULL))<<31u);
*o_AL15=((r42_u32)((r1>>26u)&0xffffULL))|(((r42_u32)((r1>>42u)&0x1fffULL))<<17u)|(((r42_u32)((r1>>55u)&0x1ULL))<<31u); }
#endif
#ifndef R42_DC1_C2_WORD_H
#define R42_DC1_C2_WORD_H
#include <stdint.h>
#ifndef R42_DC1_U32_TYPEDEF
#define R42_DC1_U32_TYPEDEF
typedef uint32_t r42_u32; typedef uint64_t r42_u64;
#endif
#ifndef R42_DC1_O_T_DEF
#define R42_DC1_O_T_DEF
typedef struct{
r42_u32 cEL12,cER12,cAL8,cAR8,EL11_cL,EL11_cR,ne14L,ne14R; r42_u32 bA7L,bA7R,a109xL,a109xR,AL9,AR9,EL13,ER13,rhs15,rinv,dAR,dAL,dcR,dcL,e13x,dcx; }r42_dc1_o_t; typedef struct{
r42_u32 T1_10_Lb,T1_10_Rb,CE10_Lb_nk,CE10_Rb_nk; r42_u32 CE10_Lb,CE10_Rb; r42_u32 AL10,AR10,T1_14_L,T1_14_R,T1_13_L,T1_13_R; r42_u32 eq17_ready; }r42_dc1_stash_t;
#endif
#ifdef C2W_COUNT_GATES
static uint64_t g_c2w_and=0ULL; static uint64_t g_c2w_xor=0ULL;
#define C2W_GA(n) (g_c2w_and += (uint64_t)(n))
#define C2W_GX(n) (g_c2w_xor += (uint64_t)(n))
#else
#define C2W_GA(n) ((void)0)
#define C2W_GX(n) ((void)0)
#endif
#define C2W_K16         0xe49b69c1u
#define C2W_K15         0xc19bf174u
#define C2W_K14         0x9bdc06a7u
#define C2W_A18         0xabf7ff6eu
#define C2W_E18         0x51c13211u
#define C2W_KW18L       0xe1e3b8acu
#define C2W_KW18R       0x61e3b8acu
#define C2W_KW17L       0x344dd027u
#define C2W_KW17R       0x454df027u
#define C2W_K16R        0xea9969c1u
#define C2W_K15R        0x4047b2f4u
#define C2W_DW6P14      0xa08c4fdeu
#define C2W_CA1_19      0x02000040u
#define C2W_CA2_19      0x20140200u
#define C2W_CE1_19      0x20040200u
#define C2W_CE2_19      0x00000000u
#define C2W_CE1_20      0x00000200u
#define C2W_CE2_20      0x00082000u
#define C2W_C0V         0x10880084u
#define C2W_C2V         0x00800084u
#define C2W_C4V         0x40000200u
#define C2W_APM         0xa2140240u
#define C2W_M_A19       0x22140240u
#define C2W_M_E19       0x20040200u
#define C2W_S0_DK       0x20040200u
#define C2W_S0_MA19     0x4a8d10b8u
#define C2W_S1_ME19     0x42851098u
#define C2W_S1_ME20     0x4411218cu
#define C2W_DE15        0x80000200u
#define C2W_S1_DE15     0x42110048u
static inline r42_u32 c2w_rr(r42_u32 x,r42_u32 n){return(x>>n)|(x<<(32u - n));}
static inline r42_u32 c2w_S0(r42_u32 x){C2W_GX(64u);return c2w_rr(x,2u)^c2w_rr(x,13u)^c2w_rr(x,22u);}
static inline r42_u32 c2w_S1(r42_u32 x){C2W_GX(64u);return c2w_rr(x,6u)^c2w_rr(x,11u)^c2w_rr(x,25u);}
static inline r42_u32 c2w_S0_d3(r42_u32 d3){
C2W_GX(9u); return(d3>>2u)|(d3>>13u)|(d3>>22u); }
static inline r42_u32 c2w_S1_d3(r42_u32 d3){
C2W_GX(9u); return(d3>>6u)|(d3>>11u)|(d3>>25u); }
static inline r42_u32 c2w_ch(r42_u32 e,r42_u32 f,r42_u32 g){C2W_GA(32u);C2W_GX(64u);return g^(e&(f^g));}
static inline r42_u32 c2w_chx(r42_u32 e,r42_u32 g,r42_u32 xfg){C2W_GA(32u);C2W_GX(32u);return g^(e&xfg);}
static inline r42_u32 c2w_mjx(r42_u32 a,r42_u32 xab,r42_u32 xac){C2W_GA(32u);C2W_GX(32u);return a^(xab&xac);}
static inline void c2w_csa32(r42_u32 a,r42_u32 b,r42_u32 c,r42_u32*s,r42_u32*co){
r42_u32 t=a^b; C2W_GA(31u);C2W_GX(126u); *s=t^c; *co=(a^(t&(a^c)))<<1u; }
static inline __attribute__((unused))void c2w_csa32_z(r42_u32 a,r42_u32 b,r42_u32 c,r42_u32*s,r42_u32*co){
r42_u32 t=a^b; C2W_GA(31u);C2W_GX(123u); *s=t^c; *co=(a^(t&(a^c)))<<1u; }
static inline r42_u32 c2w_add2(r42_u32 a,r42_u32 b){C2W_GA(31u);C2W_GX(123u);return a + b;}
static inline r42_u32 c2w_add2_z(r42_u32 a,r42_u32 b){C2W_GA(30u);C2W_GX(119u);return a + b;}
static inline r42_u32 c2w_sub2(r42_u32 a,r42_u32 b){C2W_GA(31u);C2W_GX(126u);return a - b;}
static inline r42_u32 c2w_add3(r42_u32 a,r42_u32 b,r42_u32 c){
r42_u32 s,co;c2w_csa32(a,b,c,&s,&co);return c2w_add2_z(s,co); }
static inline r42_u32 c2w_sub_k(r42_u32 a,r42_u32 k){C2W_GA(31u);C2W_GX(32u);return a - k;}
ALWAYS_INLINE r42_u32 c2w_cb_add(r42_u32 a,r42_u32 b,r42_u32 lo){
r42_u32 c=0u,i;
for(i=0u;i<lo;i++){
r42_u32 ai=(a>>i)&1u,bi=(b>>i)&1u;
if(i==0u){C2W_GA(1u);c=ai&bi;}
else{r42_u32 t=ai^bi;C2W_GA(1u);C2W_GX(3u);c=ai^(t&(ai^c));}
}
return c; }
ALWAYS_INLINE r42_u32 c2w_cb_sub(r42_u32 a,r42_u32 b,r42_u32 lo){
r42_u32 c=1u,i;
for(i=0u;i<lo;i++){
r42_u32 ai=(a>>i)&1u,nbi=((b>>i)&1u)^1u;
if(i==0u){C2W_GA(1u);C2W_GX(1u);c=ai|nbi;}
else{r42_u32 t=ai^nbi;C2W_GA(1u);C2W_GX(3u);c=ai^(t&(ai^c));}
}
return c^1u; }
static inline r42_u32 c2w_add_hi3(r42_u32 base_lo,r42_u32 a_hi,r42_u32 b_hi){
C2W_GA(2u);C2W_GX(7u); return(base_lo&0x1fffffffu)|((a_hi + b_hi)&0xe0000000u); }
static inline r42_u32 c2w_sub_hi3(r42_u32 base_lo,r42_u32 a_hi,r42_u32 b_hi){
C2W_GA(2u);C2W_GX(10u); return(base_lo&0x1fffffffu)|((a_hi - b_hi)&0xe0000000u); }
ALWAYS_INLINE r42_u32 c2w_add2_ci(r42_u32 base_lo,r42_u32 a,r42_u32 b,r42_u32 lo,r42_u32 ci){
r42_u32 mask_lo=(1u<<lo)- 1u,out=base_lo&mask_lo,c=ci&1u,i;
for(i=lo;i<32u;i++){
r42_u32 ai=(a>>i)&1u,bi=(b>>i)&1u,t=ai^bi;
if(i==31u){C2W_GX(2u);out|=(t^c)<<31u;}
else{C2W_GA(1u);C2W_GX(4u);out|=(t^c)<<i;c=ai^(t&(ai^c));}
}
return out; }
ALWAYS_INLINE r42_u32 c2w_sub2_ci(r42_u32 base_lo,r42_u32 a,r42_u32 b,r42_u32 lo,r42_u32 bi){
r42_u32 mask_lo=(1u<<lo)- 1u,out=base_lo&mask_lo,c=(bi^1u)&1u,i;
for(i=lo;i<32u;i++){
r42_u32 ai=(a>>i)&1u,nbi=((b>>i)&1u)^1u,t=ai^nbi;
if(i==31u){C2W_GX(2u);out|=(t^c)<<31u;}
else{C2W_GA(1u);C2W_GX(4u);out|=(t^c)<<i;c=ai^(t&(ai^c));}
}
return out; }
ALWAYS_INLINE r42_u32 c2w_sub_sum2_ci(r42_u32 base_lo,r42_u32 bc_lo,r42_u32 u,r42_u32 b,r42_u32 c,
r42_u32 lo,r42_u32 ci_bc,r42_u32 bi_sub){
r42_u32 bc=c2w_add2_ci(bc_lo,b,c,lo,ci_bc); return c2w_sub2_ci(base_lo,u,bc,lo,bi_sub); }
typedef struct{
r42_dc1_o_t o; r42_dc1_stash_t s; r42_u32 EL17,ER17,EL16,ER16,EL15_0,ER15_0; r42_u32 AL13,AR13,AL12,AR12,T1_15_L,T1_15_R; r42_u32 EL14_0,ER14_0,EL13_0,ER13_0,AL11_0,AR11_0; r42_u32 T1_14_L0,T1_14_R0,AL10_0,AR10_0,T1_13_L0,T1_13_R0,AL9_0,AR9_0,T1_12_L0,T1_12_R0; r42_u32 u_cEL12,u_cER12,u_EL11L,u_EL11R; r42_u32 u_t10L,u_t10R,u_ce10L,u_ce10R; r42_u32 c_el14_h3,c_er14_h3,c_el13_h3,c_er13_h3; r42_u32 c_t14_L_h3,c_t14_R_h3,c_t13_L_h3,c_t13_R_h3;
r42_u32 s1_er15_0,s1_el15_0,s1_e14_L0,s1_e14_R0,s0_a10_L0,s0_a10_R0; r42_u32 s0_a11_L0,s0_a11_R0,tk16_L,tk16_R; r42_u32 ch16_L0,ch16_R0,m12_L0,m12_R0,e1413_L0,e1413_R0,a109_L0,a109_R0; r42_u32 a12_ms0a11_L0,a12_ms0a11_R0,s0a10_pa109_L0,s0a10_pa109_R0; r42_u32 e1413_ps1_L0,e1413_ps1_R0,ce_diff0,t10_diff0,dw_p_ced0; r42_u32 cb0; }r42_dc1_c2w_hoist_t; static inline void bool_eval_outer_r42_c2w_hoist(
r42_u32 in_A17,r42_u32 in_db,r42_u32 in_gb,r42_u32 in_hb,r42_u32 in_ER15,r42_u32 in_AL15,
r42_dc1_c2w_hoist_t*h){
r42_u32 A17=(in_A17&~0x00428120u)|0x00000020u|C2W_APM|C2W_C0V; r42_u32 AL16=in_db|C2W_CA1_19,AR16=in_db|C2W_CA2_19; r42_u32 gb=in_gb&~0x08420000u; r42_u32 EL17=gb|C2W_CE1_20|C2W_C2V,ER17=gb|C2W_CE2_20|C2W_C2V; r42_u32 EL16=in_hb|C2W_CE1_19,ER16=in_hb|C2W_CE2_19; r42_u32 ER15=(in_ER15&~0xa0000000u)|C2W_C4V; C2W_GX(32u);r42_u32 EL15=ER15^C2W_DE15; r42_u32 AL15=in_AL15; C2W_GX(1u);r42_u32 AR15=AL15^0x80000000u; C2W_GX(32u);r42_u32 xL16_15=AL16^AL15;
C2W_GX(32u);r42_u32 xR16_15=xL16_15^(C2W_M_A19^0x80000000u); C2W_GX(32u);r42_u32 x17_16L=A17^AL16; C2W_GX(32u);r42_u32 x17_16R=x17_16L^C2W_M_A19; r42_u32 maj18L=c2w_mjx(AL16,x17_16L,xL16_15); r42_u32 maj18R=c2w_mjx(AR16,x17_16R,xR16_15); r42_u32 s0a17=c2w_S0(A17); r42_u32 a18s=c2w_sub2(C2W_A18,s0a17); r42_u32 T1_18_L=c2w_sub2(a18s,maj18L); r42_u32 T1_18_R=c2w_sub2(a18s,maj18R); r42_u32 AL14=c2w_add3(C2W_E18 - C2W_A18,s0a17,maj18L);
r42_u32 AR14=c2w_add3(C2W_E18 - C2W_A18,s0a17,maj18R); r42_u32 s1e17L=c2w_S1(EL17); C2W_GX(32u);r42_u32 s1e17R=s1e17L^C2W_S1_ME20; C2W_GX(32u);r42_u32 e16_15L=EL16^EL15; C2W_GX(32u);r42_u32 e16_15R=e16_15L^(C2W_M_E19^C2W_DE15); r42_u32 ch18L=c2w_chx(EL17,EL15,e16_15L); r42_u32 ch18R=c2w_chx(ER17,ER15,e16_15R); r42_u32 EL14=c2w_sub2(c2w_sub2(c2w_sub2(T1_18_L,s1e17L),C2W_KW18L),ch18L); r42_u32 ER14=c2w_sub2(c2w_sub2(c2w_sub2(T1_18_R,s1e17R),C2W_KW18R),ch18R);
h->c_el14_h3=c2w_add_hi3(EL14,EL14,ch18L&0xe0000000u); h->c_er14_h3=c2w_add_hi3(ER14,ER14,ch18R&0xe0000000u); C2W_GX(32u);r42_u32 xL15_14=AL15^AL14; C2W_GX(32u);r42_u32 xR15_14=AR15^AR14; r42_u32 s0a16L=c2w_S0(AL16); C2W_GX(32u);r42_u32 s0a16R=s0a16L^C2W_S0_MA19; r42_u32 T1_17_L=c2w_sub2(c2w_sub2(A17,s0a16L),c2w_mjx(AL15,xL16_15,xL15_14)); r42_u32 T1_17_R=c2w_sub2(c2w_sub2(A17,s0a16R),c2w_mjx(AR15,xR16_15,xR15_14)); r42_u32 AL13=c2w_sub2(EL17,T1_17_L);
r42_u32 AR13=c2w_sub2(ER17,T1_17_R); r42_u32 s1e16L=c2w_S1(EL16); C2W_GX(32u);r42_u32 s1e16R=s1e16L^C2W_S1_ME19; r42_u32 ch17L=c2w_ch(EL16,EL15,EL14); r42_u32 ch17R=c2w_ch(ER16,ER15,ER14); r42_u32 EL13=c2w_sub2(c2w_sub2(c2w_sub2(T1_17_L,s1e16L),C2W_KW17L),ch17L); r42_u32 ER13=c2w_sub2(c2w_sub2(c2w_sub2(T1_17_R,s1e16R),C2W_KW17R),ch17R); h->c_el13_h3=c2w_add_hi3(EL13,EL13,ch17L&0xe0000000u); h->c_er13_h3=c2w_add_hi3(ER13,ER13,ch17R&0xe0000000u);
C2W_GX(32u);r42_u32 xL14_13=AL14^AL13; C2W_GX(32u);r42_u32 xR14_13=AR14^AR13; r42_u32 s0a15L=c2w_S0(AL15); C2W_GX(32u);r42_u32 s0a15R=s0a15L^C2W_S0_DK; r42_u32 T1_16_L=c2w_sub2(c2w_sub2(AL16,s0a15L),c2w_mjx(AL14,xL15_14,xL14_13)); r42_u32 T1_16_R=c2w_sub2(c2w_sub2(AR16,s0a15R),c2w_mjx(AR14,xR15_14,xR14_13)); r42_u32 AL12=c2w_sub2(EL16,T1_16_L); r42_u32 AR12=c2w_sub2(ER16,T1_16_R); C2W_GX(32u);r42_u32 xL13_12=AL13^AL12; C2W_GX(32u);r42_u32 xR13_12=AR13^AR12;
r42_u32 T1_15_L=c2w_sub2(c2w_sub2(AL15,c2w_S0(AL14)),c2w_mjx(AL13,xL14_13,xL13_12)); r42_u32 T1_15_R=c2w_sub2(c2w_sub2(AR15,c2w_S0(AR14)),c2w_mjx(AR13,xR14_13,xR13_12)); r42_u32 AL11=c2w_sub2(EL15,T1_15_L); r42_u32 AR11=c2w_sub2(ER15,T1_15_R); C2W_GX(32u);r42_u32 xL12_11=AL12^AL11; C2W_GX(32u);r42_u32 xR12_11=AR12^AR11; r42_u32 m14L0=c2w_mjx(AL12,xL13_12,xL12_11); r42_u32 m14R0=c2w_mjx(AR12,xR13_12,xR12_11); r42_u32 T1_14_L=c2w_sub2(c2w_sub2(AL14,c2w_S0(AL13)),m14L0);
r42_u32 T1_14_R=c2w_sub2(c2w_sub2(AR14,c2w_S0(AR13)),m14R0); h->c_t14_L_h3=c2w_add_hi3(T1_14_L,T1_14_L,m14L0&0xe0000000u); h->c_t14_R_h3=c2w_add_hi3(T1_14_R,T1_14_R,m14R0&0xe0000000u); r42_u32 AL10=c2w_sub2(EL14,T1_14_L); r42_u32 AR10=c2w_sub2(ER14,T1_14_R); C2W_GX(32u);r42_u32 xL11_10=AL11^AL10; C2W_GX(32u);r42_u32 xR11_10=AR11^AR10; r42_u32 m13L0=c2w_mjx(AL11,xL12_11,xL11_10); r42_u32 m13R0=c2w_mjx(AR11,xR12_11,xR11_10);
r42_u32 T1_13_L=c2w_sub2(c2w_sub2(AL13,c2w_S0(AL12)),m13L0); r42_u32 T1_13_R=c2w_sub2(c2w_sub2(AR13,c2w_S0(AR12)),m13R0); h->c_t13_L_h3=c2w_add_hi3(T1_13_L,T1_13_L,m13L0&0xe0000000u); h->c_t13_R_h3=c2w_add_hi3(T1_13_R,T1_13_R,m13R0&0xe0000000u); r42_u32 AL9=c2w_sub2(EL13,T1_13_L); r42_u32 AR9=c2w_sub2(ER13,T1_13_R); C2W_GX(32u);r42_u32 xL10_9=AL10^AL9; C2W_GX(32u);r42_u32 xR10_9=AR10^AR9; r42_u32 s0a11L=c2w_S0(AL11),s0a11R=c2w_S0(AR11);
r42_u32 a12_ms0a11_L=c2w_sub2(AL12,s0a11L); r42_u32 a12_ms0a11_R=c2w_sub2(AR12,s0a11R); r42_u32 m12L0=c2w_mjx(AL10,xL11_10,xL10_9); r42_u32 m12R0=c2w_mjx(AR10,xR11_10,xR10_9); r42_u32 T1_12_L=c2w_sub2(a12_ms0a11_L,m12L0); r42_u32 T1_12_R=c2w_sub2(a12_ms0a11_R,m12R0); r42_u32 s1_er15=c2w_S1(ER15); C2W_GX(32u);r42_u32 s1_el15=s1_er15^C2W_S1_DE15; r42_u32 tk16_L=c2w_sub_k(T1_16_L,C2W_K16); r42_u32 tk16_R=c2w_sub_k(T1_16_R,C2W_K16R); r42_u32 u_cEL12=c2w_sub2(tk16_L,s1_el15);
r42_u32 u_cER12=c2w_sub2(tk16_R,s1_er15); r42_u32 ch16L=c2w_ch(EL15,EL14,EL13); r42_u32 ch16R=c2w_ch(ER15,ER14,ER13); r42_u32 u_EL11L=c2w_sub_k(T1_15_L,C2W_K15); r42_u32 u_EL11R=c2w_sub_k(T1_15_R,C2W_K15R); r42_u32 s0a10L=c2w_S0(AL10),s0a10R=c2w_S0(AR10); r42_u32 s0a9L=c2w_S0(AL9),s0a9R=c2w_S0(AR9); r42_u32 s1e13L=c2w_S1(EL13),s1e13R=c2w_S1(ER13); r42_u32 s1e14L=c2w_S1(EL14),s1e14R=c2w_S1(ER14); h->o.cEL12=c2w_sub2(u_cEL12,ch16L); h->o.cER12=c2w_sub2(u_cER12,ch16R);
h->o.cAL8=c2w_sub2(h->o.cEL12,T1_12_L); h->o.cAR8=c2w_sub2(h->o.cER12,T1_12_R); C2W_GA(32u);r42_u32 e1413L=EL14&EL13; C2W_GA(32u);r42_u32 e1413R=ER14&ER13; r42_u32 e1413_ps1_L=c2w_add2(s1e14L,e1413L); r42_u32 e1413_ps1_R=c2w_add2(s1e14R,e1413R); h->o.EL11_cL=c2w_sub2(u_EL11L,e1413_ps1_L); h->o.EL11_cR=c2w_sub2(u_EL11R,e1413_ps1_R); h->o.ne14L=~EL14;h->o.ne14R=~ER14; C2W_GA(32u);r42_u32 a109L=AL10&AL9; C2W_GA(32u);r42_u32 a109R=AR10&AR9;
r42_u32 s0a10_pa109_L=c2w_add2(s0a10L,a109L); r42_u32 s0a10_pa109_R=c2w_add2(s0a10R,a109R); h->o.bA7L=c2w_sub2(s0a10_pa109_L,AL11); h->o.bA7R=c2w_sub2(s0a10_pa109_R,AR11); h->o.a109xL=xL10_9;h->o.a109xR=xR10_9; h->o.AL9=AL9;h->o.AR9=AR9;h->o.EL13=EL13;h->o.ER13=ER13; h->s.T1_10_Lb=c2w_sub2(AL10,s0a9L); h->s.T1_10_Rb=c2w_sub2(AR10,s0a9R); h->s.CE10_Lb_nk=c2w_sub2(T1_14_L,s1e13L); h->s.CE10_Rb_nk=c2w_sub2(T1_14_R,s1e13R); h->s.CE10_Lb=0u;h->s.CE10_Rb=0u;
h->s.AL10=AL10;h->s.AR10=AR10; h->s.T1_14_L=T1_14_L;h->s.T1_14_R=T1_14_R; h->s.T1_13_L=T1_13_L;h->s.T1_13_R=T1_13_R; h->s.eq17_ready=0u; r42_u32 ce_diff0=c2w_sub2(h->s.CE10_Lb_nk,h->s.CE10_Rb_nk); r42_u32 t10_diff0=c2w_sub2(h->s.T1_10_Rb,h->s.T1_10_Lb); r42_u32 dw_p_ced0=c2w_add2(C2W_DW6P14,ce_diff0); h->o.rhs15=c2w_add2(dw_p_ced0,t10_diff0);
h->o.rinv=0u;h->o.dAR=h->o.ne14R^h->o.a109xR;h->o.dAL=h->o.ne14L^h->o.a109xL;h->o.dcR=h->o.ER13|h->o.ne14R;h->o.dcL=h->o.EL13|h->o.ne14L;h->o.e13x=h->o.ER13^h->o.EL13;h->o.dcx=h->o.dcR^h->o.dcL; h->EL17=EL17;h->ER17=ER17;h->EL16=EL16;h->ER16=ER16; h->EL15_0=EL15;h->ER15_0=ER15; h->AL13=AL13;h->AR13=AR13;h->AL12=AL12;h->AR12=AR12; h->T1_15_L=T1_15_L;h->T1_15_R=T1_15_R; h->EL14_0=EL14;h->ER14_0=ER14;h->EL13_0=EL13;h->ER13_0=ER13; h->AL11_0=AL11;h->AR11_0=AR11;
h->T1_14_L0=T1_14_L;h->T1_14_R0=T1_14_R; h->AL10_0=AL10;h->AR10_0=AR10; h->T1_13_L0=T1_13_L;h->T1_13_R0=T1_13_R; h->AL9_0=AL9;h->AR9_0=AR9; h->T1_12_L0=T1_12_L;h->T1_12_R0=T1_12_R; h->u_cEL12=u_cEL12;h->u_cER12=u_cER12; h->u_EL11L=u_EL11L;h->u_EL11R=u_EL11R; h->u_t10L=s0a9L;h->u_t10R=s0a9R; h->u_ce10L=s1e13L;h->u_ce10R=s1e13R; h->s1_er15_0=s1_er15;h->s1_el15_0=s1_el15; h->s1_e14_L0=s1e14L;h->s1_e14_R0=s1e14R; h->s0_a10_L0=s0a10L;h->s0_a10_R0=s0a10R;
h->s0_a11_L0=s0a11L;h->s0_a11_R0=s0a11R; h->tk16_L=tk16_L;h->tk16_R=tk16_R; h->ch16_L0=ch16L&0x1fffffffu;h->ch16_R0=ch16R&0x1fffffffu; h->m12_L0=m12L0&0x1fffffffu;h->m12_R0=m12R0&0x1fffffffu; h->e1413_L0=e1413L&0x1fffffffu;h->e1413_R0=e1413R&0x1fffffffu; h->a109_L0=a109L&0x1fffffffu;h->a109_R0=a109R&0x1fffffffu; h->a12_ms0a11_L0=a12_ms0a11_L&0x7fu;h->a12_ms0a11_R0=a12_ms0a11_R&0x7fu; h->s0a10_pa109_L0=s0a10_pa109_L&0x7fu;h->s0a10_pa109_R0=s0a10_pa109_R&0x7fu;
h->e1413_ps1_L0=e1413_ps1_L&0xfu;h->e1413_ps1_R0=e1413_ps1_R&0xfu; h->ce_diff0=ce_diff0&0xfu;h->t10_diff0=t10_diff0&0x7fu;h->dw_p_ced0=dw_p_ced0&0xfu; h->cb0=0u; h->cb0|=c2w_cb_sub(AL12,s0a11L,7u)<<0u; h->cb0|=c2w_cb_sub(AR12,s0a11R,7u)<<1u; h->cb0|=c2w_cb_sub(a12_ms0a11_L,m12L0,7u)<<2u; h->cb0|=c2w_cb_sub(a12_ms0a11_R,m12R0,7u)<<3u; h->cb0|=c2w_cb_sub(tk16_L,s1_el15,4u)<<4u; h->cb0|=c2w_cb_sub(tk16_R,s1_er15,4u)<<5u; h->cb0|=c2w_cb_sub(u_cEL12,ch16L,4u)<<6u;
h->cb0|=c2w_cb_sub(u_cER12,ch16R,4u)<<7u; h->cb0|=c2w_cb_sub(h->o.cEL12,T1_12_L,4u)<<8u; h->cb0|=c2w_cb_sub(h->o.cER12,T1_12_R,4u)<<9u; h->cb0|=c2w_cb_add(s1e14L,e1413L,4u)<<10u; h->cb0|=c2w_cb_add(s1e14R,e1413R,4u)<<11u; h->cb0|=c2w_cb_sub(u_EL11L,e1413_ps1_L,4u)<<12u; h->cb0|=c2w_cb_sub(u_EL11R,e1413_ps1_R,4u)<<13u; h->cb0|=c2w_cb_add(s0a10L,a109L,7u)<<14u; h->cb0|=c2w_cb_add(s0a10R,a109R,7u)<<15u; h->cb0|=c2w_cb_sub(s0a10_pa109_L,AL11,7u)<<16u;
h->cb0|=c2w_cb_sub(s0a10_pa109_R,AR11,7u)<<17u; h->cb0|=c2w_cb_sub(AL10,s0a9L,7u)<<18u; h->cb0|=c2w_cb_sub(AR10,s0a9R,7u)<<19u; h->cb0|=c2w_cb_sub(T1_14_L,s1e13L,4u)<<20u; h->cb0|=c2w_cb_sub(T1_14_R,s1e13R,4u)<<21u; h->cb0|=c2w_cb_sub(h->s.CE10_Lb_nk,h->s.CE10_Rb_nk,4u)<<22u; h->cb0|=c2w_cb_sub(h->s.T1_10_Rb,h->s.T1_10_Lb,7u)<<23u; h->cb0|=c2w_cb_add(C2W_DW6P14,ce_diff0,4u)<<24u; h->cb0|=c2w_cb_add(dw_p_ced0,t10_diff0,4u)<<25u; }
static inline void bool_eval_outer_r42_c2w_step(
const r42_dc1_c2w_hoist_t*h,r42_u32 er29,r42_u32 er31,
r42_dc1_o_t*o,r42_dc1_stash_t*st){
r42_u32 dm=((er29&1u)<<29u)|((er31&1u)<<31u); r42_u32 EL15=h->EL15_0^dm,ER15=h->ER15_0^dm; C2W_GX(2u); C2W_GA(6u);C2W_GX(12u); r42_u32 ch18L_hi=(EL15^(h->EL17&(h->EL16^EL15)))&0xe0000000u; r42_u32 ch18R_hi=(ER15^(h->ER17&(h->ER16^ER15)))&0xe0000000u; r42_u32 EL14=c2w_sub_hi3(h->EL14_0,h->c_el14_h3,ch18L_hi); r42_u32 ER14=c2w_sub_hi3(h->ER14_0,h->c_er14_h3,ch18R_hi); C2W_GA(6u);C2W_GX(12u); r42_u32 ch17L_hi=(EL14^(h->EL16&(EL15^EL14)))&0xe0000000u;
r42_u32 ch17R_hi=(ER14^(h->ER16&(ER15^ER14)))&0xe0000000u; r42_u32 EL13=c2w_sub_hi3(h->EL13_0,h->c_el13_h3,ch17L_hi); r42_u32 ER13=c2w_sub_hi3(h->ER13_0,h->c_er13_h3,ch17R_hi); r42_u32 AL11=c2w_sub_hi3(h->AL11_0,EL15,h->T1_15_L); r42_u32 AR11=c2w_sub_hi3(h->AR11_0,ER15,h->T1_15_R); C2W_GA(6u);C2W_GX(12u); r42_u32 m14L_hi=(h->AL12^((h->AL13^h->AL12)&(h->AL12^AL11)))&0xe0000000u; r42_u32 m14R_hi=(h->AR12^((h->AR13^h->AR12)&(h->AR12^AR11)))&0xe0000000u;
r42_u32 T1_14_L=c2w_sub_hi3(h->T1_14_L0,h->c_t14_L_h3,m14L_hi); r42_u32 T1_14_R=c2w_sub_hi3(h->T1_14_R0,h->c_t14_R_h3,m14R_hi); r42_u32 AL10=c2w_sub_hi3(h->AL10_0,EL14,T1_14_L); r42_u32 AR10=c2w_sub_hi3(h->AR10_0,ER14,T1_14_R); C2W_GA(6u);C2W_GX(12u); r42_u32 m13L_hi=(AL11^((h->AL12^AL11)&(AL11^AL10)))&0xe0000000u; r42_u32 m13R_hi=(AR11^((h->AR12^AR11)&(AR11^AR10)))&0xe0000000u; r42_u32 T1_13_L=c2w_sub_hi3(h->T1_13_L0,h->c_t13_L_h3,m13L_hi);
r42_u32 T1_13_R=c2w_sub_hi3(h->T1_13_R0,h->c_t13_R_h3,m13R_hi); r42_u32 AL9=c2w_sub_hi3(h->AL9_0,EL13,T1_13_L); r42_u32 AR9=c2w_sub_hi3(h->AR9_0,ER13,T1_13_R); r42_u32 s0a11L=h->s0_a11_L0^c2w_S0_d3((AL11^h->AL11_0)&0xe0000000u); r42_u32 s0a11R=h->s0_a11_R0^c2w_S0_d3((AR11^h->AR11_0)&0xe0000000u); C2W_GX(6u); C2W_GA(6u);C2W_GX(12u); r42_u32 m12L=h->m12_L0|((AL10^((AL11^AL10)&(AL10^AL9)))&0xe0000000u); r42_u32 m12R=h->m12_R0|((AR10^((AR11^AR10)&(AR10^AR9)))&0xe0000000u);
r42_u32 t12_tmpL=c2w_sub2_ci(h->a12_ms0a11_L0,h->AL12,s0a11L,7u,(h->cb0>>0u)&1u); r42_u32 t12_tmpR=c2w_sub2_ci(h->a12_ms0a11_R0,h->AR12,s0a11R,7u,(h->cb0>>1u)&1u); r42_u32 T1_12_L=c2w_sub2_ci(h->T1_12_L0,t12_tmpL,m12L,7u,(h->cb0>>2u)&1u); r42_u32 T1_12_R=c2w_sub2_ci(h->T1_12_R0,t12_tmpR,m12R,7u,(h->cb0>>3u)&1u); r42_u32 ds1_15=c2w_S1_d3(dm); C2W_GX(6u); r42_u32 u_cEL12=c2w_sub2_ci(h->u_cEL12,h->tk16_L,h->s1_el15_0^ds1_15,4u,(h->cb0>>4u)&1u);
r42_u32 u_cER12=c2w_sub2_ci(h->u_cER12,h->tk16_R,h->s1_er15_0^ds1_15,4u,(h->cb0>>5u)&1u); C2W_GA(6u);C2W_GX(12u); r42_u32 ch16L=h->ch16_L0|((EL13^(EL15&(EL14^EL13)))&0xe0000000u); r42_u32 ch16R=h->ch16_R0|((ER13^(ER15&(ER14^ER13)))&0xe0000000u); o->cEL12=c2w_sub2_ci(h->o.cEL12,u_cEL12,ch16L,4u,(h->cb0>>6u)&1u); o->cER12=c2w_sub2_ci(h->o.cER12,u_cER12,ch16R,4u,(h->cb0>>7u)&1u); o->cAL8=c2w_sub2_ci(h->o.cAL8,o->cEL12,T1_12_L,4u,(h->cb0>>8u)&1u);
o->cAR8=c2w_sub2_ci(h->o.cAR8,o->cER12,T1_12_R,4u,(h->cb0>>9u)&1u); r42_u32 s1e14L=h->s1_e14_L0^c2w_S1_d3((EL14^h->EL14_0)&0xe0000000u); r42_u32 s1e14R=h->s1_e14_R0^c2w_S1_d3((ER14^h->ER14_0)&0xe0000000u); C2W_GX(6u); C2W_GA(6u); r42_u32 e1413L=h->e1413_L0|((EL14&EL13)&0xe0000000u); r42_u32 e1413R=h->e1413_R0|((ER14&ER13)&0xe0000000u); o->EL11_cL=c2w_sub_sum2_ci(h->o.EL11_cL,h->e1413_ps1_L0,h->u_EL11L,s1e14L,e1413L,4u,(h->cb0>>10u)&1u,(h->cb0>>12u)&1u);
o->EL11_cR=c2w_sub_sum2_ci(h->o.EL11_cR,h->e1413_ps1_R0,h->u_EL11R,s1e14R,e1413R,4u,(h->cb0>>11u)&1u,(h->cb0>>13u)&1u); o->ne14L=~EL14;o->ne14R=~ER14; r42_u32 s0a10L=h->s0_a10_L0^c2w_S0_d3((AL10^h->AL10_0)&0xe0000000u); r42_u32 s0a10R=h->s0_a10_R0^c2w_S0_d3((AR10^h->AR10_0)&0xe0000000u); C2W_GX(6u); C2W_GA(6u); r42_u32 a109L=h->a109_L0|((AL10&AL9)&0xe0000000u); r42_u32 a109R=h->a109_R0|((AR10&AR9)&0xe0000000u);
r42_u32 pa_L=c2w_add2_ci(h->s0a10_pa109_L0,s0a10L,a109L,7u,(h->cb0>>14u)&1u); r42_u32 pa_R=c2w_add2_ci(h->s0a10_pa109_R0,s0a10R,a109R,7u,(h->cb0>>15u)&1u); o->bA7L=c2w_sub2_ci(h->o.bA7L,pa_L,AL11,7u,(h->cb0>>16u)&1u); o->bA7R=c2w_sub2_ci(h->o.bA7R,pa_R,AR11,7u,(h->cb0>>17u)&1u); C2W_GX(6u); o->a109xL=(h->o.a109xL&0x1fffffffu)|((AL10^AL9)&0xe0000000u); o->a109xR=(h->o.a109xR&0x1fffffffu)|((AR10^AR9)&0xe0000000u); o->AL9=AL9;o->AR9=AR9;o->EL13=EL13;o->ER13=ER13;
r42_u32 s0a9L=h->u_t10L^c2w_S0_d3((AL9^h->AL9_0)&0xe0000000u); r42_u32 s0a9R=h->u_t10R^c2w_S0_d3((AR9^h->AR9_0)&0xe0000000u); r42_u32 s1e13L=h->u_ce10L^c2w_S1_d3((EL13^h->EL13_0)&0xe0000000u); r42_u32 s1e13R=h->u_ce10R^c2w_S1_d3((ER13^h->ER13_0)&0xe0000000u); C2W_GX(12u); st->T1_10_Lb=c2w_sub2_ci(h->s.T1_10_Lb,AL10,s0a9L,7u,(h->cb0>>18u)&1u); st->T1_10_Rb=c2w_sub2_ci(h->s.T1_10_Rb,AR10,s0a9R,7u,(h->cb0>>19u)&1u);
st->CE10_Lb_nk=c2w_sub2_ci(h->s.CE10_Lb_nk,T1_14_L,s1e13L,4u,(h->cb0>>20u)&1u); st->CE10_Rb_nk=c2w_sub2_ci(h->s.CE10_Rb_nk,T1_14_R,s1e13R,4u,(h->cb0>>21u)&1u); st->CE10_Lb=0u;st->CE10_Rb=0u; st->AL10=AL10;st->AR10=AR10; st->T1_14_L=T1_14_L;st->T1_14_R=T1_14_R; st->T1_13_L=T1_13_L;st->T1_13_R=T1_13_R; st->eq17_ready=0u; {
r42_u32 ce_d=c2w_sub2_ci(h->ce_diff0,st->CE10_Lb_nk,st->CE10_Rb_nk,4u,(h->cb0>>22u)&1u); r42_u32 t10_d=c2w_sub2_ci(h->t10_diff0,st->T1_10_Rb,st->T1_10_Lb,7u,(h->cb0>>23u)&1u); r42_u32 dw_c=c2w_add2_ci(h->dw_p_ced0,C2W_DW6P14,ce_d,4u,(h->cb0>>24u)&1u); o->rhs15=c2w_add2_ci(h->o.rhs15,dw_c,t10_d,4u,(h->cb0>>25u)&1u); }
o->rinv=0u;o->dAR=o->ne14R^o->a109xR;o->dAL=o->ne14L^o->a109xL;o->dcR=o->ER13|o->ne14R;o->dcL=o->EL13|o->ne14L;o->e13x=o->ER13^o->EL13;o->dcx=o->dcR^o->dcL; }
static inline void bool_eval_eq17_tail_r42_c2w(r42_dc1_o_t*o,r42_dc1_stash_t*st){
st->CE10_Lb=c2w_sub_k(st->CE10_Lb_nk,C2W_K14); st->CE10_Rb=c2w_sub_k(st->CE10_Rb_nk,C2W_K14); o->rinv=c2w_sub2(c2w_sub2(o->AR9,o->AL9),c2w_sub2(st->T1_13_R,st->T1_13_L)); st->eq17_ready=1u; }
#endif
#ifndef PP_DERIVE_F6_AFF_TABLE_REV_H
#define PP_DERIVE_F6_AFF_TABLE_REV_H
#include <stdint.h>
static uint32_t pprev_rr32(uint32_t x,uint32_t n){return(x>>n)|(x<<(32u - n));}
static uint32_t pprev_s0(uint32_t x){return pprev_rr32(x,7u)^pprev_rr32(x,18u)^(x>>3u);}
static uint32_t pprev_s0T(uint32_t m){return((m<<7u)|(m>>25u))^((m<<18u)|(m>>14u))^(m<<3u);}
static uint32_t pprev_ds0_add(uint32_t w,uint32_t d){return pprev_s0(w + d)- pprev_s0(w);}
static uint32_t pprev_pop32(uint32_t x){
x -=(x>>1u)&0x55555555u; x=(x&0x33333333u)+((x>>2u)&0x33333333u); x=(x +(x>>4u))&0x0f0f0f0fu; return(x*0x01010101u)>>24u; }
typedef struct{
uint32_t R[32]; uint32_t pv; uint32_t rhs; }pprev_eqsys_t;
static void pprev_init_s0lin(uint32_t s0inv_out[32],uint32_t s0T_out[32]){
uint32_t A[32],I[32],r,j,c;
for(r=0u;r<32u;r++){A[r]=0u;I[r]=1u<<r;}
for(j=0u;j<32u;j++){
uint32_t y=pprev_s0(1u<<j); s0T_out[j]=pprev_s0T(1u<<j);
for(r=0u;r<32u;r++)if((y>>r)&1u)A[r]|=1u<<j;
}
for(c=0u;c<32u;c++){
uint32_t p=c,t;
while(p<32u&&!((A[p]>>c)&1u))p++;
if(p !=c&&p<32u){
t=A[c];A[c]=A[p];A[p]=t; t=I[c];I[c]=I[p];I[p]=t; }
for(r=0u;r<32u;r++){
if(r !=c&&((A[r]>>c)&1u)){A[r]^=A[c];I[r]^=I[c];}
}
}
for(r=0u;r<32u;r++)s0inv_out[r]=I[r];
}
static uint32_t pprev_s0inv(uint32_t y,const uint32_t s0inv_rows[32]){
uint32_t x=0u,r;
for(r=0u;r<32u;r++)x|=(pprev_pop32(y&s0inv_rows[r])&1u)<<r;
return x; }
static uint32_t pprev_add_eq(pprev_eqsys_t*E,uint32_t mv,uint32_t vv){
uint32_t v=vv&1u,i=32u;
while(i-->0u){
uint32_t bm=1u<<i;
if(mv&bm){
if(E->pv&bm){
mv^=E->R[i]; v^=(E->rhs>>i)&1u; }else{
E->R[i]=mv; E->pv|=bm;
if(v)E->rhs|=bm;
return 1u; }
}
}
return(v==0u)?1u:0u; }
static void pprev_rref_cleanup(pprev_eqsys_t*E){
uint32_t i=32u;
while(i-->0u){
uint32_t bm=1u<<i;
if(E->pv&bm){
uint32_t r;
for(r=i + 1u;r<32u;r++){
if((E->pv&(1u<<r))&&(E->R[r]&bm)){
E->R[r]^=E->R[i];
if((E->rhs>>i)&1u)E->rhs^=(1u<<r);
}
}
}
}
}
static int pp_derive_f6_aff_table_rev(
uint32_t d6,
uint32_t T,
const uint32_t*ks,
uint32_t nstg,
const uint32_t*mps,
uint32_t max_mp,
const uint32_t s0inv_rows[32],
const uint32_t s0T_rows[32],
uint32_t*am_out,
uint8_t*na_out,
uint8_t*ar_out,
uint32_t*nsol_out,
uint32_t*bad_w_out)
{
uint32_t st_b[33],st_c[33],st_g[33],sp=0u; uint32_t basis[10][32]; uint32_t w0=0u,has_w0=0u,nsol=0u,bad_w=0u; uint32_t acc[32]; uint8_t acc_r[32]; uint32_t s,q;
if(nstg>10u||max_mp>8u)return 1;
for(s=0u;s<nstg;s++){
if(ks[s]>32u||mps[s]>max_mp)return 2;
for(q=0u;q<32u;q++)basis[s][q]=0u;
na_out[s]=0u; ar_out[s]=0u;
for(q=0u;q<max_mp;q++)am_out[s*max_mp + q]=0u;
}
for(q=0u;q<32u;q++){acc[q]=0u;acc_r[q]=0u;}
st_b[sp]=0u;st_c[sp]=0u;st_g[sp]=0u;sp++;
while(sp>0u){
uint32_t b,c,g,tb,xb,ng; sp--; b=st_b[sp];c=st_c[sp];g=st_g[sp];
if(b==32u){
uint32_t x=pprev_s0inv(g,s0inv_rows); uint32_t cd=d6^x,cs=T^g; uint32_t cx,cy,i,ok=1u,fb[32],nf=0u,m; pprev_eqsys_t E;
if((cd&1u)||(cs&1u))continue;
if((((~d6&~cd&(cd>>1u))|(d6&cd&~(cd>>1u)))&0x7fffffffu)!=0u)continue;
if((((~T&~cs&(cs>>1u))|(T&cs&~(cs>>1u)))&0x7fffffffu)!=0u)continue;
for(i=0u;i<32u;i++)E.R[i]=0u;
E.pv=0u;E.rhs=0u; cx=cd>>1u;cy=cs>>1u;
for(i=0u;i<31u&&ok;i++){
uint32_t bm=1u<<i;
if((x&bm)&&!pprev_add_eq(&E,bm,(cx>>i)&1u))ok=0u;
if(ok&&(g&bm)&&!pprev_add_eq(&E,s0T_rows[i],(cy>>i)&1u))ok=0u;
}
if(!ok)continue;
pprev_rref_cleanup(&E);
for(i=0u;i<32u;i++)if(!((E.pv>>i)&1u))fb[nf++]=i;
if(nf>24u)return 3;
for(m=0u;m<(1u<<nf);m++){
uint32_t w=0u,j,k=32u;
for(j=0u;j<nf;j++)if((m>>j)&1u)w|=1u<<fb[j];
while(k-->0u){
uint32_t bm=1u<<k;
if(E.pv&bm){
uint32_t pr=E.R[k]&~bm;
if(((pprev_pop32(pr&w)&1u)^((E.rhs>>k)&1u))!=0u)w|=bm;
}
}
if(pprev_ds0_add(w,d6)==T){
nsol++;
if(!has_w0){
w0=w;has_w0=1u; }else{
uint32_t df=w^w0;
for(s=0u;s<nstg;s++){
uint32_t nb=ks[s]; uint32_t mask=(nb==32u)?0xffffffffu:((1u<<nb)- 1u); uint32_t v=df&mask; q=nb;
while(q-->0u){
if((v>>q)&1u){
if(basis[s][q])v^=basis[s][q];
else{basis[s][q]=v;break;}
}
}
}
}
}else{
bad_w++; }
}
continue; }
tb=(T>>b)&1u; xb=tb^c; ng=g|(xb<<b);
if(b==31u){
st_b[sp]=32u;st_c[sp]=0u;st_g[sp]=ng;sp++; }else if(xb==0u){
st_b[sp]=b + 1u;st_c[sp]=tb;st_g[sp]=ng;sp++; }else{
st_b[sp]=b + 1u;st_c[sp]=0u;st_g[sp]=ng;sp++; st_b[sp]=b + 1u;st_c[sp]=1u;st_g[sp]=ng;sp++; }
}
if(has_w0){
for(s=0u;s<nstg;s++){
uint32_t nb=ks[s],M[32],pivc[32],isp[32],nr=0u,cr=0u,cc,r,f,cnt=0u,ar=0u;
for(q=0u;q<32u;q++)isp[q]=0u;
q=nb;
while(q-->0u)if(basis[s][q])M[nr++]=basis[s][q];
cc=nb;
while(cc-->0u&&cr<nr){
uint32_t p=nr;
for(r=cr;r<nr;r++)if((M[r]>>cc)&1u){p=r;break;}
if(p==nr)continue;
if(p !=cr){uint32_t t=M[cr];M[cr]=M[p];M[p]=t;}
for(r=0u;r<nr;r++)if(r !=cr&&((M[r]>>cc)&1u))M[r]^=M[cr];
pivc[cr]=cc;isp[cc]=1u;cr++; }
for(f=0u;f<nb&&cnt<mps[s];f++){
if(!isp[f]){
uint32_t mk=1u<<f,rv,tm,tr,ind=0u;
for(r=0u;r<cr;r++)if((M[r]>>f)&1u)mk|=1u<<pivc[r];
rv=pprev_pop32(mk&w0)&1u; tm=mk;tr=rv; q=nb;
while(q-->0u){
if((tm>>q)&1u){
if(acc[q]){tm^=acc[q];tr^=(uint32_t)acc_r[q];}
else{acc[q]=tm;acc_r[q]=(uint8_t)tr;ind=1u;break;}
}
}
if(ind){
am_out[s*max_mp + cnt]=mk; ar|=rv<<cnt; cnt++; }
}
}
na_out[s]=(uint8_t)cnt; ar_out[s]=(uint8_t)ar; }
}
if(nsol_out)*nsol_out=nsol;
if(bad_w_out)*bad_w_out=bad_w;
return 0; }
#endif
#ifndef DV4_H
#define DV4_H
#include <stdint.h>
typedef uint8_t d4_u8; typedef uint32_t d4_u32;
#ifndef D4_AI
#if defined(__GNUC__) || defined(__clang__)
#define D4_AI static __inline__ __attribute__((always_inline))
#else
#define D4_AI static __inline__
#endif
#endif
#define D4_GA(n) ((void)0)
#define D4_GX(n) ((void)0)
#define DV4_W15_LO_FREE 0x020100ffu
#define DV4_W14_MASK    0xffffffffu
#define D4_M_W17   0x003f7f80u
#define D4_M_W19   0xfff00fc0u
#define D4_M_W21   0x07cfffffu
#define D4_A_W17   0xa07fffc0u
#define D4_A_W19   0xfff85fffu
#define D4_A_W21   0x2fdfffffu
#define D4_A_W23   0xfffff01fu
#define D4_A_W24   0x40ffff80u
#define D4_A_W25   0xfe3fffffu
#define D4_A_W27   0xffffffffu
#define D4_A_W15   0xfe0100ffu
#define D4_A_S015  0xffffff9fu
#define D4_A_S017  0xffffffffu
#define D4_A_S019  0xffffffffu
#define D4_A_S023  0xffffffffu
#define D4_A_S024  0xffffffffu
#define D4_A_S124  0xfff03fffu
#define D4_A_S127  0xffffffffu
#define D4_K40     0xa2bfe8a1u
#define D4_K19     0x240ca1ccu
D4_AI d4_u32 d4_rr(d4_u32 x,d4_u32 n){return(x>>n)|(x<<(32u-n));}
D4_AI d4_u32 d4_S0(d4_u32 x){D4_GX(64u);return d4_rr(x,2u)^d4_rr(x,13u)^d4_rr(x,22u);}
D4_AI d4_u32 d4_S1(d4_u32 x){D4_GX(64u);return d4_rr(x,6u)^d4_rr(x,11u)^d4_rr(x,25u);}
D4_AI d4_u32 d4_s0(d4_u32 x){D4_GX(61u);return d4_rr(x,7u)^d4_rr(x,18u)^(x>>3u);}
D4_AI d4_u32 d4_s1(d4_u32 x){D4_GX(54u);return d4_rr(x,17u)^d4_rr(x,19u)^(x>>10u);}
D4_AI d4_u32 d4_ch(d4_u32 e,d4_u32 f,d4_u32 g){D4_GA(32u);D4_GX(64u);return g^(e&(f^g));}
D4_AI d4_u32 d4_chx(d4_u32 e,d4_u32 g,d4_u32 xef){D4_GA(32u);D4_GX(32u);return g^(e&xef);}
D4_AI d4_u32 d4_maj_x(d4_u32 a,d4_u32 b,d4_u32 xbc,d4_u32*xn){D4_GA(32u);D4_GX(64u);d4_u32 t=a^b;*xn=t;return b^(t&xbc);}
D4_AI void d4_fa1(d4_u32 a,d4_u32 b,d4_u32 c,d4_u32*s,d4_u32*co){D4_GA(1u);D4_GX(4u);d4_u32 t=a^b;*s=t^c;*co=a^(t&(a^c));}
D4_AI void d4_ha1(d4_u32 a,d4_u32 b,d4_u32*s,d4_u32*co){D4_GA(1u);D4_GX(1u);*s=a^b;*co=a&b;}
D4_AI void d4_csa32(d4_u32 a,d4_u32 b,d4_u32 c,d4_u32*s,d4_u32*co){D4_GA(31u);D4_GX(126u);d4_u32 t=a^b;*s=t^c;*co=(a^(t&(a^c)))<<1u;}
D4_AI void d4_csa32_c0z(d4_u32 a,d4_u32 b,d4_u32 c,d4_u32*s,d4_u32*co){D4_GA(31u);D4_GX(123u);d4_u32 t=a^b;*s=t^c;*co=(a^(t&(a^c)))<<1u;}
D4_AI d4_u32 d4_add32(d4_u32 a,d4_u32 b){D4_GA(31u);D4_GX(123u);return a+b;}
D4_AI d4_u32 d4_add32_lsb0(d4_u32 a,d4_u32 b){D4_GA(30u);D4_GX(119u);return a+b;}
D4_AI d4_u32 d4_add32_lsb1(d4_u32 a,d4_u32 b){D4_GA(29u);D4_GX(115u);return a+b;}
D4_AI d4_u32 d4_add3v(d4_u32 a,d4_u32 b,d4_u32 c){d4_u32 s,co;d4_csa32(a,b,c,&s,&co);return d4_add32_lsb0(s,co);}
D4_AI d4_u32 d4_add3_k_c(d4_u32 a,d4_u32 b,d4_u32 c,d4_u32 kv){d4_u32 s0,c0,s1,c1,t=a^b;D4_GA(31u);D4_GX(32u);s0=t^kv;c0=((a&b)|(kv&t))<<1u;d4_csa32_c0z(s0,c,c0,&s1,&c1);return d4_add32_lsb0(s1,c1);}
D4_AI d4_u32 d4_add6v(d4_u32 a,d4_u32 b,d4_u32 c,d4_u32 d,d4_u32 e,d4_u32 f){
d4_u32 s0,c0,s1,c1,s2,c2,s3,c3; d4_csa32(a,b,c,&s0,&c0); d4_csa32(d,e,f,&s1,&c1); d4_csa32_c0z(s0,s1,c0,&s2,&c2); {d4_u32 t=s2^c1;s3=t^c2;c3=(s2^(t&(s2^c2)))<<1u;D4_GA(30u);D4_GX(122u);}
return d4_add32_lsb1(s3,c3); }
D4_AI d4_u32 d4_add3v_r17p(d4_u32 s17,d4_u32 S1v,d4_u32 chv,d4_u32 sc05,d4_u32 s6,d4_u32 cm7){
d4_u32 out=0u,ct=0u,cm=cm7,i,sm; d4_ha1(sc05&1u,S1v&1u,&sm,&ct);out|=sm;
for(i=1u;i<6u;i++){
d4_fa1((sc05>>i)&1u,(S1v>>i)&1u,ct,&sm,&ct);out|=sm<<i; }
{d4_u32 t6;d4_fa1(s6,(S1v>>6u)&1u,ct,&t6,&ct);out|=t6<<6u;}
for(i=7u;i<31u;i++){
d4_u32 s_i,cm_n,t_i; d4_fa1((s17>>i)&1u,(chv>>i)&1u,(S1v>>i)&1u,&s_i,&cm_n); d4_fa1(s_i,cm,ct,&t_i,&ct); out|=t_i<<i;cm=cm_n; }
D4_GX(4u); out|=(((s17>>31u)^(chv>>31u)^(S1v>>31u)^cm^ct)&1u)<<31u; return out; }
D4_AI d4_u32 d4_add4_k_sp(d4_u32 a,d4_u32 b,d4_u32 c,d4_u32 wk,d4_u32 kv,d4_u32 wm){
d4_u32 out=0u,c0=0u,c1=0u,c2=0u,c3=0u,nc=0u,i;
for(i=0u;i<32u;i++){
d4_u32 v0=(a>>i)&1u,v1=(b>>i)&1u,v2=(c>>i)&1u,v3=0u,v4=0u,v5=0u,v6=0u,v7=0u,nv=3u,hk=(kv>>i)&1u; d4_u32 oc0=0u,oc1=0u,oc2=0u,oc3=0u,onc=0u,sm,co;
if((wm>>i)&1u){v3=(wk>>i)&1u;nv=4u;}
if(nc>=1u){if(nv==3u)v3=c0;else v4=c0;nv++;}
if(nc>=2u){if(nv==4u)v4=c1;else v5=c1;nv++;}
if(nc>=3u){if(nv==5u)v5=c2;else v6=c2;nv++;}
if(nc>=4u){if(nv==6u)v6=c3;else v7=c3;nv++;}
#define _W4P(x) do{if(onc==0u)oc0=(x);else if(onc==1u)oc1=(x);else if(onc==2u)oc2=(x);else oc3=(x);onc++;}while(0)
while(nv+(hk?1u:0u)>=3u){
if(hk){
d4_u32 x,y;
if(nv==8u){x=v7;y=v6;}else if(nv==7u){x=v6;y=v5;}else if(nv==6u){x=v5;y=v4;}
else if(nv==5u){x=v4;y=v3;}else if(nv==4u){x=v3;y=v2;}else if(nv==3u){x=v2;y=v1;}else{x=v1;y=v0;}
if(i==31u){D4_GX(1u);sm=x^y^1u;}else{D4_GA(1u);D4_GX(1u);sm=x^y^1u;co=x|y;_W4P(co);}
nv-=2u;hk=0u;
if(nv==0u)v0=sm;else if(nv==1u)v1=sm;else if(nv==2u)v2=sm;else if(nv==3u)v3=sm;else if(nv==4u)v4=sm;else if(nv==5u)v5=sm;else v6=sm;
nv++; }else{
d4_u32 x,y,z;
if(nv==8u){x=v7;y=v6;z=v5;}else if(nv==7u){x=v6;y=v5;z=v4;}else if(nv==6u){x=v5;y=v4;z=v3;}
else if(nv==5u){x=v4;y=v3;z=v2;}else if(nv==4u){x=v3;y=v2;z=v1;}else{x=v2;y=v1;z=v0;}
if(i==31u){D4_GX(2u);sm=x^y^z;}else{d4_fa1(x,y,z,&sm,&co);_W4P(co);}
nv-=3u;
if(nv==0u)v0=sm;else if(nv==1u)v1=sm;else if(nv==2u)v2=sm;else if(nv==3u)v3=sm;else if(nv==4u)v4=sm;else v5=sm;
nv++; }
}
if(nv+hk==2u){
if(hk){sm=v0^1u;if(i<31u)_W4P(v0);}
else if(i==31u){D4_GX(1u);sm=v0^v1;}
else{d4_ha1(v0,v1,&sm,&co);_W4P(co);}
out|=sm<<i; }else out|=(hk?1u:v0)<<i;
#undef _W4P
c0=oc0;c1=oc1;c2=oc2;c3=oc3;nc=onc; }
return out; }
D4_AI d4_u32 d4_add3_sp(d4_u32 a,d4_u32 b,d4_u32 wk,d4_u32 wm){
d4_u32 out=0u,c0=0u,c1=0u,c2=0u,nc=0u,i;
for(i=0u;i<32u;i++){
d4_u32 v0=(a>>i)&1u,v1=(b>>i)&1u,v2=0u,v3=0u,v4=0u,v5=0u,nv=2u; d4_u32 oc0=0u,oc1=0u,oc2=0u,onc=0u,sm,co;
if((wm>>i)&1u){v2=(wk>>i)&1u;nv=3u;}
if(nc>=1u){if(nv==2u)v2=c0;else v3=c0;nv++;}
if(nc>=2u){if(nv==3u)v3=c1;else v4=c1;nv++;}
if(nc>=3u){if(nv==4u)v4=c2;else v5=c2;nv++;}
#define _W4P(x) do{if(onc==0u)oc0=(x);else if(onc==1u)oc1=(x);else oc2=(x);onc++;}while(0)
while(nv>=3u){
d4_u32 x,y,z;
if(nv==6u){x=v5;y=v4;z=v3;}else if(nv==5u){x=v4;y=v3;z=v2;}else if(nv==4u){x=v3;y=v2;z=v1;}else{x=v2;y=v1;z=v0;}
if(i==31u){D4_GX(2u);sm=x^y^z;}else{d4_fa1(x,y,z,&sm,&co);_W4P(co);}
nv-=3u;if(nv==0u)v0=sm;else if(nv==1u)v1=sm;else if(nv==2u)v2=sm;else v3=sm;nv++; }
if(nv==2u){
if(i==31u){D4_GX(1u);sm=v0^v1;}else{d4_ha1(v0,v1,&sm,&co);_W4P(co);}
out|=sm<<i; }else out|=v0<<i;
#undef _W4P
c0=oc0;c1=oc1;c2=oc2;nc=onc; }
return out; }
D4_AI d4_u32 d4_add_const_full(d4_u32 x,d4_u32 kv){
d4_u32 out=0u,c=0u,st=0u,i;
for(i=0u;i<32u;i++){
d4_u32 xi=(x>>i)&1u,ki=(kv>>i)&1u;
if(!st){if(!ki)out|=xi<<i;else{out|=(xi^1u)<<i;c=xi;st=1u;}}
else if(i==31u){D4_GX(1u);out|=(xi^ki^c)<<31u;}
else if(!ki){d4_u32 si,co;d4_ha1(xi,c,&si,&co);out|=si<<i;c=co;}
else{D4_GA(1u);D4_GX(1u);out|=(xi^c^1u)<<i;c=xi|c;}
}
return out; }
D4_AI d4_u32 d4_add_top_c(d4_u32 x,d4_u32 q){
d4_u32 qs,out,c=0u,st=0u,i;
if(q==0u)return x;
qs=q<<26u;out=x&0x03ffffffu;
for(i=26u;i<32u;i++){
d4_u32 xi=(x>>i)&1u,qi=(qs>>i)&1u;
if(!st){if(!qi)out|=xi<<i;else{out|=(xi^1u)<<i;c=xi;st=1u;}}
else if(i==31u){D4_GX(1u);out|=(xi^qi^c)<<31u;}
else if(!qi){d4_u32 si,co;d4_ha1(xi,c,&si,&co);out|=si<<i;c=co;}
else{D4_GA(1u);D4_GX(1u);out|=(xi^c^1u)<<i;c=xi|c;}
}
return out; }
typedef struct{d4_u32 a,b,s,c,p;}d4_prop_t; typedef struct{d4_u32 a,b,ak,bk,p,s0,c0,p0,s,c1;}d4_prop3k_t; typedef struct{d4_u32 w17,w19,w21,w23,w25,w27,s1w24,s1w25,s1w27,s0w15,s0w17,s0w19,s0w21,s0w23,s0w24,s0w25;}d4_lin_t; typedef struct{d4_u32 a15,b15,c15,e15,f15,g15,a16_b0,e16_b0,c26,c28,c29,c_r16,c_r17,c_r18,ef15_x,ab15_x,cr16p,dr16p,w14;}d4_bh_t; typedef struct{d4_u32 w15_0,w14,a16_0,e16_0,xab16_lo,xef16_lo,c_r17_h,c_r18_h,c_r19_h,c26_h,c28_h,c29_h;d4_lin_t lin0;}d4_sh_t;
typedef struct{d4_u32 e16_top,a16_top,S1v,S0v,e17,a17;}d4_r16_st_t; typedef struct{d4_u32 ch05,mj05,sc05,xab05,xef05,c_sc;}d4_rt; typedef struct{d4_u32 a,b,c,e,f,g,h,w39,w34,w26,w25,w15,nb42,xp;}d4_out_t; typedef struct{
d4_prop_t p17h,p19h,p28h,p17,p19,p28,p29,p31,p32,p34,p37,p38,p39; d4_prop3k_t p26,p30,p40; d4_r16_st_t st0; d4_u32 e16_k19; }d4_gray_t; typedef struct{d4_u32 s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14,s15;}d4_t16_t; typedef struct{d4_t16_t q0,q1,q2,q3;}d4_t64_t; typedef struct{
d4_t64_t p17,p19,p26,p28,p29,p30,p31,p32,p34,p37,p38,p39,p40; }d4_trees_t;
D4_AI void d4_prop_init0(d4_prop_t*nd,d4_u32 a,d4_u32 b){
d4_u32 p=a^b,c=0u,s=0u,i; nd->a=a;nd->b=b;nd->p=p;
for(i=0u;i<32u;i++){
d4_u32 pi=(p>>i)&1u,ai=(a>>i)&1u,ci=(c>>i)&1u;s|=(pi^ci)<<i;
if(i<31u){d4_u32 cn=(i==0u)?(ai&(b&1u)):(ai^(pi&(ai^ci)));c|=cn<<(i+1u);}
}
D4_GA(31u);D4_GX(123u);nd->s=s;nd->c=c; }
D4_AI void d4_prop_init0_bm(d4_prop_t*nd,d4_u32 a,d4_u32 b,d4_u32 bm){
d4_u32 c=0u,s=0u,cnz=0u,i; nd->a=a;nd->b=b;nd->p=a^b;
for(i=0u;i<32u;i++){
d4_u32 ai=(a>>i)&1u,hb=(bm>>i)&1u,bi=hb?((b>>i)&1u):0u,ci=(c>>i)&1u;
if(!hb&&!cnz)s|=ai<<i;
else if(!hb){if(i==31u){D4_GX(1u);s|=(ai^ci)<<31u;}else{d4_u32 sm,co;d4_ha1(ai,ci,&sm,&co);s|=sm<<i;c|=co<<(i+1u);}}
else if(!cnz){if(i==31u){D4_GX(1u);s|=(ai^bi)<<31u;}else{d4_u32 sm,co;d4_ha1(ai,bi,&sm,&co);s|=sm<<i;c|=co<<(i+1u);cnz=1u;}}
else{if(i==31u){D4_GX(2u);s|=(ai^bi^ci)<<31u;}else{d4_u32 sm,co;d4_fa1(ai,bi,ci,&sm,&co);s|=sm<<i;c|=co<<(i+1u);}}
}
nd->s=s;nd->c=c; }
D4_AI void d4_prop_init0_3k(d4_prop3k_t*nd,d4_u32 a,d4_u32 b,d4_u32 kv){
d4_u32 s0=a^b^kv,c0=((a&b)|(a&kv)|(b&kv))<<1u,s=0u,c1=0u,i; nd->a=a;nd->b=b;nd->ak=a^kv;nd->bk=b^kv;nd->p=a^b; nd->s0=s0;nd->c0=c0;nd->p0=s0^c0;
for(i=0u;i<32u;i++){
d4_u32 x=(s0>>i)&1u,y=(c0>>i)&1u,ci=(c1>>i)&1u; s|=(x^y^ci)<<i;
if(i<31u)c1|=((x&y)|(x&ci)|(y&ci))<<(i+1u);
}
D4_GA(61u);D4_GX(341u); nd->s=s;nd->c1=c1; }
D4_AI void d4_prop_sp_step(const d4_prop_t*par,d4_prop_t*dst,
d4_u32 ma,d4_u32 mb,d4_u32 act_a,d4_u32 act_b){
d4_u32 na=par->a^ma,nb=par->b^mb,p=par->p^(ma^mb),s=par->s,c=par->c; d4_u32 c_act=0u,cp=0u,dc=0u,dcnz=0u,i;
for(i=0u;i<31u;i++){
d4_u32 ha=(act_a>>i)&1u,hb=(act_b>>i)&1u,cn=(ha+hb+cp>=2u)?1u:0u;
if(cn)c_act|=1u<<(i+1u);
cp=cn; }
for(i=0u;i<32u;i++){
d4_u32 fa=(ma>>i)&1u,fb=(mb>>i)&1u,ha=(act_a>>i)&1u,hb=(act_b>>i)&1u,hc=(c_act>>i)&1u;
if(!fa&&!fb){
if(!dcnz)continue;
D4_GX(1u);c^=dc<<i;s^=dc<<i;
if(i<31u){
if(!ha&&!hb){dc=0u;dcnz=0u;}
else if(ha&&hb){D4_GA(1u);dc&=(par->p>>i)&1u;}
else if(ha){D4_GA(1u);dc&=(par->a>>i)&1u;}
else{D4_GA(1u);dc&=(par->b>>i)&1u;}
}
}else if(fa&&!fb){
if(!dcnz){
s^=1u<<i;
if(i<31u){
if(!hb&&!hc){dc=0u;dcnz=0u;}
else if(hb&&hc){D4_GX(1u);dc=((par->b>>i)^(par->c>>i))&1u;dcnz=1u;}
else if(hb){dc=(par->b>>i)&1u;dcnz=1u;}
else{dc=(par->c>>i)&1u;dcnz=1u;}
}
}else{
D4_GX(1u);c^=dc<<i;s^=(1u^dc)<<i;
if(i<31u){
d4_u32 ai=(par->a>>i)&1u,bi=(par->b>>i)&1u,ci=(par->c>>i)&1u,pi=(par->p>>i)&1u;
if(!hb&&!hc){D4_GA(1u);dc&=(ai^1u);}
else if(hb&&hc){D4_GA(1u);D4_GX(2u);dc=(bi^ci)^(dc&(pi^1u));}
else if(hb){D4_GA(1u);D4_GX(1u);dc=bi^(dc&(ai^1u));}
else{D4_GA(1u);D4_GX(1u);dc=ci^(dc&(ai^1u));}
}
}
}else if(!fa&&fb){
if(!dcnz){
s^=1u<<i;
if(i<31u){
if(!ha&&!hc){dc=0u;dcnz=0u;}
else if(ha&&hc){D4_GX(1u);dc=((par->a>>i)^(par->c>>i))&1u;dcnz=1u;}
else if(ha){dc=(par->a>>i)&1u;dcnz=1u;}
else{dc=(par->c>>i)&1u;dcnz=1u;}
}
}else{
D4_GX(1u);c^=dc<<i;s^=(1u^dc)<<i;
if(i<31u){
d4_u32 ai=(par->a>>i)&1u,bi=(par->b>>i)&1u,ci=(par->c>>i)&1u,pi=(par->p>>i)&1u;
if(!ha&&!hc){D4_GA(1u);dc&=(bi^1u);}
else if(ha&&hc){D4_GA(1u);D4_GX(2u);dc=(ai^ci)^(dc&(pi^1u));}
else if(ha){D4_GA(1u);D4_GX(1u);dc=ai^(dc&(bi^1u));}
else{D4_GA(1u);D4_GX(1u);dc=ci^(dc&(bi^1u));}
}
}
}else{
if(!dcnz){
if(i<31u){dc=(ha||hb)?(((par->p>>i)&1u)^1u):1u;dcnz=1u;}
}else{
D4_GX(1u);c^=dc<<i;s^=dc<<i;
if(i<31u){
if(ha&&hb){D4_GA(1u);dc|=((par->p>>i)&1u)^1u;}
else if(!ha&&!hb){dc=1u;}
else if(ha){D4_GA(1u);dc|=((par->a>>i)&1u)^1u;}
else{D4_GA(1u);dc|=((par->b>>i)&1u)^1u;}
}
}
}
}
dst->a=na;dst->b=nb;dst->s=s;dst->c=c;dst->p=p; }
D4_AI void d4_prop3k_step(const d4_prop3k_t*par,d4_prop3k_t*dst,d4_u32 ma,d4_u32 mb){
d4_u32 fs_w=ma^mb,s0=par->s0^fs_w,c0=par->c0,p0=par->p0^fs_w,s=par->s^fs_w,c1=par->c1; d4_u32 dc=0u,fc=0u,nfc=0u,fc_live=0u,dc_live=0u,i;
for(i=0u;i<32u;i++){
d4_u32 fa=(ma>>i)&1u,fb=(mb>>i)&1u,fs=fa^fb;
if(i<31u){
if(fa&&!fb)nfc=(par->bk>>i)&1u;
else if(!fa&&fb)nfc=(par->ak>>i)&1u;
else if(fa&&fb)nfc=((par->p>>i)&1u)^1u;
else nfc=0u;
}else nfc=0u;
if(!fs&&!fc_live&&!dc_live){
}else if(!fc_live&&!dc_live){
if(i<31u){D4_GX(1u);dc=((par->c0>>i)^(par->c1>>i))&1u;dc_live=1u;}
}else if(fc_live&&!dc_live){
D4_GX(1u);c0^=fc<<i;p0^=fc<<i;s^=fc<<i;
if(i<31u){
if(!fs){D4_GA(1u);D4_GX(1u);dc=fc&(((par->s0>>i)^(par->c1>>i))&1u);}
else{D4_GA(1u);D4_GX(3u);dc=(((par->c0>>i)^(par->c1>>i))&1u)^(fc&((((par->s0>>i)^(par->c1>>i))&1u)^1u));}
dc_live=1u; }
}else if(!fc_live&&dc_live){
D4_GX(1u);c1^=dc<<i;s^=dc<<i;
if(i<31u){
if(!fs){D4_GA(1u);dc&=(par->p0>>i)&1u;}
else{D4_GA(1u);D4_GX(2u);dc=(((par->c0>>i)^(par->c1>>i))&1u)^(dc&(((par->p0>>i)&1u)^1u));}
}
}else{
D4_GX(2u);c0^=fc<<i;p0^=fc<<i;c1^=dc<<i;s^=(fc^dc)<<i;
if(i<31u){
d4_u32 _a=((par->s0>>i)&1u)^fs,_b=((par->c0>>i)&1u)^fc,_c=((par->c1>>i)&1u)^dc,_t=_a^_b,_co=_a^(_t&(_a^_c)); D4_GA(1u);D4_GX(4u); dc=_co^((par->c1>>(i+1u))&1u); }
}
if(i<31u){fc_live=(fa||fb)?1u:0u;fc=fc_live?nfc:0u;}
}
dst->a=par->a^ma;dst->b=par->b^mb;dst->ak=par->ak^ma;dst->bk=par->bk^mb; dst->p=par->p^fs_w;dst->s0=s0;dst->c0=c0;dst->p0=p0;dst->s=s;dst->c1=c1; }
D4_AI void d4_prop3k_k40_step(const d4_prop3k_t*par,d4_prop3k_t*dst,d4_u32 ma,d4_u32 mb){
d4_u32 fs_w=ma^mb,s0=par->s0^fs_w,c0=par->c0,p0=par->p0^fs_w,s=par->s^fs_w,c1=par->c1; d4_u32 dc=0u,fc=0u,fc_st=0u,dc_live=0u,i;
for(i=0u;i<32u;i++){
d4_u32 fa=(ma>>i)&1u,fb=(mb>>i)&1u,fs=fa^fb,hb=(D4_A_W24>>i)&1u,ki=(D4_K40>>i)&1u; d4_u32 nfc=0u,nfc_st=0u;
if(i<31u){
if(fa&&!fb){if(!hb){nfc_st=ki;nfc=ki;}else{nfc_st=2u;nfc=(par->bk>>i)&1u;}}
else if(!fa&&fb){nfc_st=2u;nfc=(par->ak>>i)&1u;}
else if(fa&&fb){nfc_st=2u;nfc=((par->p>>i)&1u)^1u;}
}
if(fc_st<2u){
d4_u32 f_c=fc_st;
if(f_c){c0^=1u<<i;p0^=1u<<i;s^=1u<<i;}
if(!fs&&!f_c&&!dc_live){
}else if(!dc_live){
if(i<31u){
if(fs&&f_c)dc=((par->p0>>i)&1u)^1u;
else if(f_c){D4_GX(1u);dc=((par->s0>>i)^(par->c1>>i))&1u;}
else{D4_GX(1u);dc=((par->c0>>i)^(par->c1>>i))&1u;}
dc_live=1u; }
}else{
D4_GX(1u);c1^=dc<<i;s^=dc<<i;
if(i<31u){
if(fs&&f_c){D4_GA(1u);dc|=((par->p0>>i)&1u)^1u;}
else if(!fs&&!f_c){D4_GA(1u);dc&=(par->p0>>i)&1u;}
else if(f_c){D4_GA(1u);D4_GX(2u);dc=(((par->s0>>i)^(par->c1>>i))&1u)^(dc&(((par->p0>>i)&1u)^1u));}
else{D4_GA(1u);D4_GX(2u);dc=(((par->c0>>i)^(par->c1>>i))&1u)^(dc&(((par->p0>>i)&1u)^1u));}
}
}
}else{
if(!dc_live){
D4_GX(1u);c0^=fc<<i;p0^=fc<<i;s^=fc<<i;
if(i<31u){
if(!fs){D4_GA(1u);D4_GX(1u);dc=fc&(((par->s0>>i)^(par->c1>>i))&1u);}
else{D4_GA(1u);D4_GX(3u);dc=(((par->c0>>i)^(par->c1>>i))&1u)^(fc&((((par->s0>>i)^(par->c1>>i))&1u)^1u));}
dc_live=1u; }
}else{
D4_GX(2u);c0^=fc<<i;p0^=fc<<i;c1^=dc<<i;s^=(fc^dc)<<i;
if(i<31u){
d4_u32 _a=((par->s0>>i)&1u)^fs,_b=((par->c0>>i)&1u)^fc,_c=((par->c1>>i)&1u)^dc,_t=_a^_b,_co=_a^(_t&(_a^_c)); D4_GA(1u);D4_GX(4u); dc=_co^((par->c1>>(i+1u))&1u); }
}
}
if(i<31u){fc_st=nfc_st;fc=nfc;}
}
dst->a=par->a^ma;dst->b=par->b^mb;dst->ak=par->ak^ma;dst->bk=par->bk^mb; dst->p=par->p^fs_w;dst->s0=s0;dst->c0=c0;dst->p0=p0;dst->s=s;dst->c1=c1; }
D4_AI void dv4_init_b0(d4_u32 c26,d4_u32 c28,d4_u32 c29,d4_u32 f,
d4_u32*w0,d4_u32*w1,d4_u32*w2,d4_u32*w3,d4_u32*w4,d4_u32*w5,d4_u32*w6,d4_u32*w7,
d4_u32*w8,d4_u32*w9,d4_u32*w10,d4_u32*w11,d4_u32*w12,d4_u32*w13,d4_u32*w14,d4_u32*w15){
*w15=0u;*w14=f;*w13=c29-d4_s0(f); *w12=c28-d4_s0(*w13);*w11=0u-d4_s0(*w12);*w10=c26-d4_s0(*w11);*w9=0u-d4_s0(*w10); *w8=0u-d4_s0(*w9);*w7=0u-d4_s0(*w8);*w6=0u-d4_s0(*w7);*w5=0u-(f+d4_s0(*w6)); *w4=0u-(*w13+d4_s0(*w5));*w3=0u-(*w12+d4_s0(*w4));*w2=0u-(*w11+d4_s0(*w3)); *w1=0u-(*w10+d4_s0(*w2));*w0=0u-(d4_s1(f)+*w9+d4_s0(*w1)); }
D4_AI void dv4_lin_from_w15lo(d4_u32 x,d4_lin_t*o){
d4_u32 w17,w19,w21,w23,w24,w25,w27,s0w15; D4_GX(8u); w17=d4_rr(x,17u)^d4_rr(x,19u)^(x>>10u); w19=d4_s1(w17);w21=d4_s1(w19);w23=d4_s1(w21);w24=w17<<1u;w25=d4_s1(w23);w27=d4_s1(w25); o->w17=w17;o->w19=w19;o->w21=w21;o->w23=w23;o->w25=w25;o->w27=w27; o->s1w24=d4_s1(w24);o->s1w25=d4_s1(w25);o->s1w27=d4_s1(w27); D4_GX(3u); s0w15=d4_rr(x,7u)^d4_rr(x,18u)^(x>>3u); o->s0w15=s0w15;o->s0w17=d4_s0(w17);o->s0w19=d4_s0(w19);
o->s0w21=d4_s0(w21);o->s0w23=d4_s0(w23);o->s0w24=d4_s0(w24);o->s0w25=d4_s0(w25); }
D4_AI void d4_add_flip1(d4_u32*s_io,d4_u32*a_io,d4_u32 bit,d4_u32 dir){
d4_u32 a=*a_io,s=*s_io,c=1u,i;
for(i=bit;i<32u;i++){
d4_u32 si=(s>>i)&1u;
if(i==bit){D4_GX(1u);s^=1u<<i;if(i<31u)c=dir?si:(si^1u);}
else{D4_GX(1u);s^=c<<i;if(i<31u){D4_GA(1u);c&=dir?si:(si^1u);}}
}
*a_io=a^(1u<<bit);*s_io=s; }
D4_AI void d4_sflip_gap(d4_u32 base,d4_u32*out,d4_u32*p,d4_u32 s,d4_u32 lo,d4_u32 hi){
d4_u32 pv=*p,ov=*out,i;
for(i=lo;i<hi;i++){D4_GA(1u);D4_GX(2u);d4_u32 bi=(base>>i)&1u;ov|=(bi^pv)<<i;pv&=(bi^s);}
*out=ov;*p=pv; }
D4_AI void d4_sflip_hit(d4_u32 base,d4_u32*out,d4_u32*p,d4_u32*s,d4_u32 s2,d4_u32 i){
d4_u32 bi=(base>>i)&1u,pv=*p,sv=*s; D4_GA(1u);D4_GX(4u); *out|=((bi^pv)^1u)<<i; *p=(bi^s2)^(pv&((bi^sv)^1u)); *s=s2; }
LOCAL_NOINLINE void d4_r16_b31(const d4_r16_st_t*st,d4_u32 ef31,d4_u32 ab31,d4_u32*e17_o,d4_u32*a17_o){
d4_u32 s1_6=(st->S1v>>6u)&1u,s1_20=(st->S1v>>20u)&1u,s1_25=(st->S1v>>25u)&1u; d4_u32 s0_9=(st->S0v>>9u)&1u,s0_18=(st->S0v>>18u)&1u,s0_29=(st->S0v>>29u)&1u; d4_u32 eb=st->e17,eo=eb&0x3fu,ab=st->a17,ao=ab&0x3fu,p,s,b6; b6=(eb>>6u)&1u;D4_GX(1u);eo|=(b6^1u)<<6u;p=b6^s1_6;s=s1_6; d4_sflip_gap(eb,&eo,&p,s,7u,20u);d4_sflip_hit(eb,&eo,&p,&s,s1_20,20u); d4_sflip_gap(eb,&eo,&p,s,21u,25u);d4_sflip_hit(eb,&eo,&p,&s,s1_25,25u);
d4_sflip_gap(eb,&eo,&p,s,26u,31u);D4_GX(2u);eo|=(((eb>>31u)&1u)^p^ef31)<<31u; b6=(ab>>6u)&1u;D4_GX(1u);ao|=(b6^1u)<<6u;p=b6^s1_6;s=s1_6; d4_sflip_gap(ab,&ao,&p,s,7u,9u);d4_sflip_hit(ab,&ao,&p,&s,s0_9,9u); d4_sflip_gap(ab,&ao,&p,s,10u,18u);d4_sflip_hit(ab,&ao,&p,&s,s0_18,18u); d4_sflip_gap(ab,&ao,&p,s,19u,20u);d4_sflip_hit(ab,&ao,&p,&s,s1_20,20u); d4_sflip_gap(ab,&ao,&p,s,21u,25u);d4_sflip_hit(ab,&ao,&p,&s,s1_25,25u);
d4_sflip_gap(ab,&ao,&p,s,26u,29u);d4_sflip_hit(ab,&ao,&p,&s,s0_29,29u); d4_sflip_gap(ab,&ao,&p,s,30u,31u);D4_GX(3u);ao|=(((ab>>31u)&1u)^p^ef31^ab31)<<31u; *e17_o=eo;*a17_o=ao; }
D4_AI void d4_sf_apply(d4_u32*w_io,d4_u32*p_io,d4_u32*s_io,d4_u32*pz_io,
d4_u32 i,d4_u32 kind,d4_u32 dv,d4_u32 sv){
d4_u32 bi=(*w_io>>i)&1u,pv=*p_io,sp=*s_io,pz=*pz_io,ob;
if(kind==0u){
if(!pz)return;
D4_GX(1u);ob=bi^pv;
if(i<31u){D4_GA(1u);D4_GX(1u);pv&=(bi^sp);}
}else if(kind==1u){
if(!pz){
ob=bi^1u;
if(i<31u){D4_GX(1u);pv=bi^sv;sp=sv;pz=1u;}
}else{
D4_GX(1u);ob=(bi^pv)^1u;
if(i<31u){D4_GA(1u);D4_GX(3u);pv=(bi^sv)^(pv&((bi^sp)^1u));sp=sv;}
}
}else{
if(!pz){
D4_GX(1u);ob=bi^dv;
if(i<31u){D4_GA(1u);D4_GX(1u);pv=dv&(bi^sv);sp=sv;pz=1u;}
}else{
D4_GX(2u);ob=bi^pv^dv;
if(i<31u){
d4_u32 ts=bi^sp,td=bi^sv,t1=pv&ts,t2=dv&(pv^td),t3=dv&(ts^td); D4_GA(3u);D4_GX(5u); pv=t1^t2;sp^=t3; }
}
}
*w_io=(*w_io&~(1u<<i))|(ob<<i);*p_io=pv;*s_io=sp;*pz_io=pz; }
LOCAL_NOINLINE void d4_r16_sflip(const d4_r16_st_t*st,d4_u32 f15,d4_u32 ef15_x,d4_u32 ab15_x,
d4_u32 bit_idx,d4_r16_st_t*out,d4_u32*e17_o,d4_u32*a17_o){
d4_u32 bm=~((1u<<bit_idx)-1u),de=1u<<bit_idx,da=1u<<bit_idx; d4_u32 e16_1=st->e16_top^(1u<<bit_idx),a16_1=st->a16_top^(1u<<bit_idx); d4_u32 ce=(st->e16_top>>bit_idx)&1u,ca=(st->a16_top>>bit_idx)&1u; d4_u32 dS1,dS0,s1m=0u,s0m=0u,ovm,eo,ao,pe=0u,se=0u,pze=0u,pa=0u,sa=0u,pza=0u,i;
for(i=bit_idx+1u;i<32u;i++){
de|=ce<<i;da|=ca<<i;D4_GX(2u);e16_1^=ce<<i;a16_1^=ca<<i;
if(i<31u){D4_GA(2u);ce&=(st->e16_top>>i)&1u;ca&=(st->a16_top>>i)&1u;}
}
dS1=d4_rr(de,6u)^d4_rr(de,11u)^d4_rr(de,25u); dS0=d4_rr(da,2u)^d4_rr(da,13u)^d4_rr(da,22u);
for(i=0u;i<32u;i++){
d4_u32 t1=((bm>>((i+6u)&31u))&1u)+((bm>>((i+11u)&31u))&1u)+((bm>>((i+25u)&31u))&1u); d4_u32 c1=(((i+6u)&31u)==bit_idx?1u:0u)+(((i+11u)&31u)==bit_idx?1u:0u)+(((i+25u)&31u)==bit_idx?1u:0u); d4_u32 t0=((bm>>((i+2u)&31u))&1u)+((bm>>((i+13u)&31u))&1u)+((bm>>((i+22u)&31u))&1u); d4_u32 c0=(((i+2u)&31u)==bit_idx?1u:0u)+(((i+13u)&31u)==bit_idx?1u:0u)+(((i+22u)&31u)==bit_idx?1u:0u); (void)c1;(void)c0;
if(t1){s1m|=1u<<i;D4_GX(((t1-c1)>1u?(t1-c1-1u):0u)+1u);}
if(t0){s0m|=1u<<i;D4_GX(((t0-c0)>1u?(t0-c0-1u):0u)+1u);}
}
ovm=s1m&s0m; out->e16_top=e16_1;out->a16_top=a16_1;out->S1v=st->S1v^dS1;out->S0v=st->S0v^dS0; eo=st->e17;ao=st->a17;
if(bit_idx==30u){
for(i=0u;i<30u;i++){
d4_u32 knd=0u,dv=0u,sv=0u;
if((s1m>>i)&1u){
d4_u32 t1=((bm>>((i+6u)&31u))&1u)+((bm>>((i+11u)&31u))&1u)+((bm>>((i+25u)&31u))&1u); d4_u32 isc=(((i+6u)&31u)==30u||((i+11u)&31u)==30u||((i+25u)&31u)==30u)?1u:0u; knd=(t1==1u&&isc)?1u:2u;dv=(dS1>>i)&1u;sv=(st->S1v>>i)&1u; }
d4_sf_apply(&eo,&pe,&se,&pze,i,knd,dv,sv); }
for(i=0u;i<30u;i++){
d4_u32 knd=0u,dv=0u,sv=0u;
if((s1m>>i)&1u){
d4_u32 t1=((bm>>((i+6u)&31u))&1u)+((bm>>((i+11u)&31u))&1u)+((bm>>((i+25u)&31u))&1u); d4_u32 isc=(((i+6u)&31u)==30u||((i+11u)&31u)==30u||((i+25u)&31u)==30u)?1u:0u; knd=(t1==1u&&isc)?1u:2u;dv=(dS1>>i)&1u;sv=(st->S1v>>i)&1u; }else if((s0m>>i)&1u){
d4_u32 t0=((bm>>((i+2u)&31u))&1u)+((bm>>((i+13u)&31u))&1u)+((bm>>((i+22u)&31u))&1u); d4_u32 isc=(((i+2u)&31u)==30u||((i+13u)&31u)==30u||((i+22u)&31u)==30u)?1u:0u; knd=(t0==1u&&isc)?1u:2u;dv=(dS0>>i)&1u;sv=(st->S0v>>i)&1u; }
d4_sf_apply(&ao,&pa,&sa,&pza,i,knd,dv,sv); }
{
d4_u32 ef30=(ef15_x>>30u)&1u,ef31=(ef15_x>>31u)&1u,ab30=(ab15_x>>30u)&1u,ab31=(ab15_x>>31u)&1u; d4_u32 fe30=((f15>>30u)^(st->e16_top>>30u))&1u; d4_u32 dch31=((de>>31u)&1u)&ef31,dmj31=((da>>31u)&1u)&ab31; d4_u32 mj30=((st->a16_top>>30u)&1u)&ab30; d4_u32 e30=(eo>>30u)&1u,e31=(eo>>31u)&1u,te=pe^e30,eo30=te^ef30; d4_u32 ce_o=(pe&(e30^se))^(ef30&(fe30^te)),eo31=e31^dch31^ce_o; d4_u32 a30=(ao>>30u)&1u,a31=(ao>>31u)&1u,ta=pa^a30,ao30=ta^ef30^ab30;
d4_u32 ca_o=(pa&(a30^sa))^(ab30&(mj30^ta))^(ef30&(fe30^ab30^ta)),ao31=a31^dch31^dmj31^ca_o; D4_GA(8u);D4_GX(20u); eo=(eo&0x3fffffffu)|(eo30<<30u)|(eo31<<31u); ao=(ao&0x3fffffffu)|(ao30<<30u)|(ao31<<31u); }
}else{
for(i=0u;i<32u;i++){
d4_u32 knd=0u,dv=0u,sv=0u;
if(i>=bit_idx){
d4_u32 ef_i=(ef15_x>>i)&1u;
if(i==bit_idx)dv=ef_i;else{D4_GA(1u);dv=((de>>i)&1u)&ef_i;}
if(i<31u){D4_GA(1u);D4_GX(1u);sv=((f15>>i)&1u)^(((st->e16_top>>i)&1u)&ef_i);}
knd=2u; }else if((s1m>>i)&1u){
d4_u32 t1=((bm>>((i+6u)&31u))&1u)+((bm>>((i+11u)&31u))&1u)+((bm>>((i+25u)&31u))&1u); d4_u32 isc=(((i+6u)&31u)==bit_idx||((i+11u)&31u)==bit_idx||((i+25u)&31u)==bit_idx)?1u:0u; knd=(t1==1u&&isc)?1u:2u;dv=(dS1>>i)&1u;sv=(st->S1v>>i)&1u; }
d4_sf_apply(&eo,&pe,&se,&pze,i,knd,dv,sv); }
for(i=0u;i<32u;i++){
d4_u32 knd=0u,dv=0u,sv=0u;
if(i>=bit_idx){
d4_u32 ef_i=(ef15_x>>i)&1u; dv=(i==bit_idx)?ef_i:(((de>>i)&1u)&ef_i);
if(i<31u)sv=((f15>>i)&1u)^(((st->e16_top>>i)&1u)&ef_i);
knd=2u; }else if((s1m>>i)&1u){
d4_u32 t1=((bm>>((i+6u)&31u))&1u)+((bm>>((i+11u)&31u))&1u)+((bm>>((i+25u)&31u))&1u); d4_u32 isc=(((i+6u)&31u)==bit_idx||((i+11u)&31u)==bit_idx||((i+25u)&31u)==bit_idx)?1u:0u; knd=(t1==1u&&isc)?1u:2u;dv=(dS1>>i)&1u;sv=(st->S1v>>i)&1u; }else if(((s0m&~ovm)>>i)&1u){
d4_u32 t0=((bm>>((i+2u)&31u))&1u)+((bm>>((i+13u)&31u))&1u)+((bm>>((i+22u)&31u))&1u); d4_u32 isc=(((i+2u)&31u)==bit_idx||((i+13u)&31u)==bit_idx||((i+22u)&31u)==bit_idx)?1u:0u; knd=(t0==1u&&isc)?1u:2u;dv=(dS0>>i)&1u;sv=(st->S0v>>i)&1u; }
d4_sf_apply(&ao,&pa,&sa,&pza,i,knd,dv,sv); }
if(ovm||(s0m&bm)){
pa=0u;sa=0u;pza=0u;
for(i=0u;i<32u;i++){
d4_u32 knd=0u,dv=0u,sv=0u;
if(((i>=bit_idx?s0m:ovm)>>i)&1u){
d4_u32 t0=((bm>>((i+2u)&31u))&1u)+((bm>>((i+13u)&31u))&1u)+((bm>>((i+22u)&31u))&1u); d4_u32 isc=(((i+2u)&31u)==bit_idx||((i+13u)&31u)==bit_idx||((i+22u)&31u)==bit_idx)?1u:0u; knd=(t0==1u&&isc)?1u:2u;dv=(dS0>>i)&1u;sv=(st->S0v>>i)&1u; }
d4_sf_apply(&ao,&pa,&sa,&pza,i,knd,dv,sv); }
}
pa=0u;sa=0u;pza=0u;
for(i=bit_idx;i<31u;i++){
d4_u32 ab_i=(ab15_x>>i)&1u,dv,sv;
if(i==bit_idx)dv=ab_i;else{D4_GA(1u);dv=((da>>i)&1u)&ab_i;}
D4_GA(1u);sv=((st->a16_top>>i)&1u)&ab_i; d4_sf_apply(&ao,&pa,&sa,&pza,i,2u,dv,sv); }
{
d4_u32 dmj31=((da>>31u)&1u)&((ab15_x>>31u)&1u); D4_GA(1u);D4_GX(2u); ao^=(dmj31^pa)<<31u; }
}
out->e17=eo;out->a17=ao;*e17_o=eo;*a17_o=ao; }
D4_AI void d4_rbit(const d4_rt*in,d4_u32 i,d4_u32 e17,d4_u32 a17,
const d4_bh_t*bh,const d4_sh_t*sh,d4_rt*out){
d4_u32 ei=(e17>>i)&1u,ai=(a17>>i)&1u,xe=(sh->xef16_lo>>i)&1u,xa=(sh->xab16_lo>>i)&1u; d4_u32 g_i=(bh->e15>>i)&1u,b_i=(sh->a16_0>>i)&1u,f_i=(sh->e16_0>>i)&1u; d4_u32 ch_i,xab_i,mj_i,xef_i,sc_i,cn; D4_GA(2u);D4_GX(4u); ch_i=g_i^(ei&xe);xab_i=ai^b_i;mj_i=b_i^(xab_i&xa);xef_i=ei^f_i;
if(i==0u)d4_ha1((sh->c_r17_h>>i)&1u,ch_i,&sc_i,&cn);
else d4_fa1((sh->c_r17_h>>i)&1u,ch_i,in->c_sc,&sc_i,&cn);
out->ch05=in->ch05|(ch_i<<i);out->mj05=in->mj05|(mj_i<<i); out->sc05=in->sc05|(sc_i<<i);out->xab05=in->xab05|(xab_i<<i); out->xef05=in->xef05|(xef_i<<i);out->c_sc=cn; }
LOCAL_NOINLINE void dv4_gray1024_update(const d4_bh_t*bh,d4_u32 idx,d4_sh_t*sh,d4_gray_t*gs);
LOCAL_NOINLINE void d4_outer_step(const d4_bh_t*bh,d4_sh_t*sh,d4_gray_t*gs,d4_u32 w15_new,d4_u32 b){
d4_u32 dir=(w15_new>>b)&1u,fw=1u<<b,dw; d4_u32 dw17=d4_rr(fw,17u)^d4_rr(fw,19u)^(fw>>10u); d4_u32 dw19=d4_rr(dw17,17u)^d4_rr(dw17,19u)^(dw17>>10u); d4_u32 dw21=d4_rr(dw19,17u)^d4_rr(dw19,19u)^(dw19>>10u); d4_u32 dw23=d4_rr(dw21,17u)^d4_rr(dw21,19u)^(dw21>>10u); d4_u32 dw24=dw17<<1u; d4_u32 dw25=d4_rr(dw23,17u)^d4_rr(dw23,19u)^(dw23>>10u); d4_u32 dw27=d4_rr(dw25,17u)^d4_rr(dw25,19u)^(dw25>>10u); d4_u32 ds1w24=d4_rr(dw24,17u)^d4_rr(dw24,19u)^(dw24>>10u);
d4_u32 ds1w25=d4_rr(dw25,17u)^d4_rr(dw25,19u)^(dw25>>10u); d4_u32 ds1w27=d4_rr(dw27,17u)^d4_rr(dw27,19u)^(dw27>>10u); d4_u32 ds0w15=d4_rr(fw,7u)^d4_rr(fw,18u)^(fw>>3u); d4_u32 ds0w17=d4_rr(dw17,7u)^d4_rr(dw17,18u)^(dw17>>3u); d4_u32 ds0w19=d4_rr(dw19,7u)^d4_rr(dw19,18u)^(dw19>>3u); d4_u32 ds0w21=d4_rr(dw21,7u)^d4_rr(dw21,18u)^(dw21>>3u); d4_u32 ds0w23=d4_rr(dw23,7u)^d4_rr(dw23,18u)^(dw23>>3u); d4_u32 ds0w24=d4_rr(dw24,7u)^d4_rr(dw24,18u)^(dw24>>3u);
d4_u32 ds0w25=d4_rr(dw25,7u)^d4_rr(dw25,18u)^(dw25>>3u); sh->lin0.w17^=dw17;sh->lin0.w19^=dw19;sh->lin0.w21^=dw21;sh->lin0.w23^=dw23;sh->lin0.w25^=dw25;sh->lin0.w27^=dw27; sh->lin0.s1w24^=ds1w24;sh->lin0.s1w25^=ds1w25;sh->lin0.s1w27^=ds1w27; sh->lin0.s0w15^=ds0w15;sh->lin0.s0w17^=ds0w17;sh->lin0.s0w19^=ds0w19; sh->lin0.s0w21^=ds0w21;sh->lin0.s0w23^=ds0w23;sh->lin0.s0w24^=ds0w24;sh->lin0.s0w25^=ds0w25; dw=sh->w15_0;d4_add_flip1(&sh->a16_0,&dw,b,dir);
dw=sh->w15_0;d4_add_flip1(&sh->e16_0,&dw,b,dir); dw=sh->w15_0;d4_add_flip1(&sh->c29_h,&dw,b,dir); dw=sh->w15_0;d4_add_flip1(&gs->e16_k19,&dw,b,dir); {d4_u32 _s1=d4_S1(sh->e16_0),_s0=d4_S0(sh->a16_0),_t1;D4_GA(64u);D4_GX(32u); _t1=d4_add3v(bh->cr16p,_s1,bh->f15^(sh->e16_0&bh->ef15_x)); gs->st0.e16_top=sh->e16_0;gs->st0.a16_top=sh->a16_0;gs->st0.S1v=_s1;gs->st0.S0v=_s0; gs->st0.e17=d4_add32(bh->dr16p,_t1);gs->st0.a17=d4_add3v(_t1,_s0,sh->a16_0&bh->ab15_x);}
D4_GX(2u*(26u-b)); sh->xab16_lo=(sh->a16_0^bh->a15)&0x03ffffffu; sh->xef16_lo=(sh->e16_0^bh->e15)&0x03ffffffu; sh->w15_0=w15_new; d4_prop_sp_step(&gs->p17h,&gs->p17h,0u,dw17&~D4_M_W17,0xffffffffu,D4_A_W17&~D4_M_W17);sh->c_r17_h=gs->p17h.s; d4_prop_sp_step(&gs->p28h,&gs->p28h,0u,dw21&~D4_M_W21,0xffffffffu,D4_A_W21&~D4_M_W21);sh->c28_h=gs->p28h.s; d4_prop_init0_bm(&gs->p19h,gs->e16_k19,sh->lin0.w19&~D4_M_W19,~D4_M_W19);sh->c_r19_h=gs->p19h.s;
d4_prop_init0_bm(&gs->p17,sh->c_r17_h,sh->lin0.w17&D4_M_W17,D4_M_W17); d4_prop_init0_bm(&gs->p19,sh->c_r19_h,sh->lin0.w19&D4_M_W19,D4_M_W19); d4_prop_init0_bm(&gs->p28,sh->c28_h,sh->lin0.w21&D4_M_W21,D4_M_W21); d4_prop_init0(&gs->p29,sh->c29_h,sh->lin0.s1w27); d4_prop_sp_step(&gs->p31,&gs->p31,dw24,fw,D4_A_W24,D4_A_W15); d4_prop_sp_step(&gs->p32,&gs->p32,dw25,ds0w17,D4_A_W25,D4_A_S017); d4_prop_sp_step(&gs->p34,&gs->p34,dw27,ds0w19,D4_A_W27,D4_A_S019);
d4_prop_sp_step(&gs->p37,&gs->p37,ds0w15,dw21,D4_A_S015,D4_A_W21); d4_prop_sp_step(&gs->p38,&gs->p38,ds0w23,fw,D4_A_S023,D4_A_W15); d4_prop_sp_step(&gs->p39,&gs->p39,ds0w24,dw23,D4_A_S024,D4_A_W23); d4_prop3k_step(&gs->p26,&gs->p26,ds1w24,dw19); d4_prop3k_step(&gs->p30,&gs->p30,dw23,ds0w15); d4_prop3k_k40_step(&gs->p40,&gs->p40,ds0w25,dw24); }
LOCAL_NOINLINE void dv4_gray1024_update(const d4_bh_t*bh,d4_u32 idx,d4_sh_t*sh,d4_gray_t*gs){
d4_u32 g0=idx^(idx>>1u); d4_u32 w15_lo=(((g0>>0u)&1u)<<16u)|(((g0>>1u)&1u)<<0u)|(((g0>>2u)&1u)<<1u)|(((g0>>3u)&1u)<<3u)|(((g0>>4u)&1u)<<2u)|(((g0>>5u)&1u)<<4u)|(((g0>>6u)&1u)<<25u)|(((g0>>7u)&1u)<<6u)|(((g0>>8u)&1u)<<7u)|(((g0>>9u)&1u)<<5u);
if(idx==0u){
d4_lin_t l0; dv4_lin_from_w15lo(w15_lo,&l0); sh->w15_0=w15_lo;sh->w14=bh->w14; sh->a16_0=bh->a16_b0;sh->e16_0=bh->e16_b0; D4_GX(52u); sh->xab16_lo=(sh->a16_0^bh->a15)&0x03ffffffu; sh->xef16_lo=(sh->e16_0^bh->e15)&0x03ffffffu; sh->c_r17_h=bh->c_r17;sh->c_r18_h=bh->c_r18; gs->e16_k19=d4_add_const_full(sh->e16_0,D4_K19); sh->c_r19_h=gs->e16_k19; sh->c26_h=bh->c26;sh->c28_h=bh->c28;sh->c29_h=bh->c29; sh->lin0=l0; d4_prop_init0_bm(&gs->p17h,bh->c_r17,0u,~D4_M_W17);
d4_prop_init0_bm(&gs->p19h,gs->e16_k19,0u,~D4_M_W19); d4_prop_init0_bm(&gs->p28h,bh->c28,0u,~D4_M_W21); d4_prop_init0_bm(&gs->p17,sh->c_r17_h,0u,D4_M_W17); d4_prop_init0_bm(&gs->p19,sh->c_r19_h,0u,D4_M_W19); d4_prop_init0_bm(&gs->p28,sh->c28_h,0u,D4_M_W21); d4_prop_init0(&gs->p29,sh->c29_h,0u); d4_prop_init0(&gs->p31,0u,0u); d4_prop_init0(&gs->p32,0u,0u); d4_prop_init0(&gs->p34,0u,0u); d4_prop_init0(&gs->p37,0u,0u); d4_prop_init0(&gs->p38,0u,0u);
d4_prop_init0(&gs->p39,0u,0u); d4_prop_init0_3k(&gs->p26,0u,0u,sh->c26_h); d4_prop_init0_3k(&gs->p30,0u,0u,sh->w14); d4_prop_init0_3k(&gs->p40,0u,0u,D4_K40); {d4_u32 _s1=d4_S1(sh->e16_0),_s0=d4_S0(sh->a16_0),_t1;D4_GA(64u);D4_GX(32u); _t1=d4_add3v(bh->cr16p,_s1,bh->f15^(sh->e16_0&bh->ef15_x)); gs->st0.e16_top=sh->e16_0;gs->st0.a16_top=sh->a16_0;gs->st0.S1v=_s1;gs->st0.S0v=_s0; gs->st0.e17=d4_add32(bh->dr16p,_t1);gs->st0.a17=d4_add3v(_t1,_s0,sh->a16_0&bh->ab15_x);}
}
else if((idx&1u)==1u)d4_outer_step(bh,sh,gs,w15_lo,16u);
else if((idx&3u)==2u)d4_outer_step(bh,sh,gs,w15_lo,0u);
else if((idx&7u)==4u)d4_outer_step(bh,sh,gs,w15_lo,1u);
else if((idx&15u)==8u)d4_outer_step(bh,sh,gs,w15_lo,3u);
else if((idx&31u)==16u)d4_outer_step(bh,sh,gs,w15_lo,2u);
else if((idx&63u)==32u)d4_outer_step(bh,sh,gs,w15_lo,4u);
else if((idx&127u)==64u)d4_outer_step(bh,sh,gs,w15_lo,25u);
else if((idx&255u)==128u)d4_outer_step(bh,sh,gs,w15_lo,6u);
else if((idx&511u)==256u)d4_outer_step(bh,sh,gs,w15_lo,7u);
else d4_outer_step(bh,sh,gs,w15_lo,5u);
}
D4_AI void d4_flip_b(d4_lin_t*o,d4_u32 b){
d4_u32 fw=1u<<b; d4_u32 dw17=d4_rr(fw,17u)^d4_rr(fw,19u)^(fw>>10u); d4_u32 dw19=d4_rr(dw17,17u)^d4_rr(dw17,19u)^(dw17>>10u); d4_u32 dw21=d4_rr(dw19,17u)^d4_rr(dw19,19u)^(dw19>>10u); d4_u32 dw23=d4_rr(dw21,17u)^d4_rr(dw21,19u)^(dw21>>10u); d4_u32 dw24=dw17<<1u; d4_u32 dw25=d4_rr(dw23,17u)^d4_rr(dw23,19u)^(dw23>>10u); d4_u32 dw27=d4_rr(dw25,17u)^d4_rr(dw25,19u)^(dw25>>10u); o->w17^=dw17;o->w19^=dw19;o->w21^=dw21;o->w23^=dw23;o->w25^=dw25;o->w27^=dw27;
o->s1w24^=d4_rr(dw24,17u)^d4_rr(dw24,19u)^(dw24>>10u); o->s1w25^=d4_rr(dw25,17u)^d4_rr(dw25,19u)^(dw25>>10u); o->s1w27^=d4_rr(dw27,17u)^d4_rr(dw27,19u)^(dw27>>10u); o->s0w15^=d4_rr(fw,7u)^d4_rr(fw,18u)^(fw>>3u); o->s0w17^=d4_rr(dw17,7u)^d4_rr(dw17,18u)^(dw17>>3u); o->s0w19^=d4_rr(dw19,7u)^d4_rr(dw19,18u)^(dw19>>3u); o->s0w21^=d4_rr(dw21,7u)^d4_rr(dw21,18u)^(dw21>>3u); o->s0w23^=d4_rr(dw23,7u)^d4_rr(dw23,18u)^(dw23>>3u); o->s0w24^=d4_rr(dw24,7u)^d4_rr(dw24,18u)^(dw24>>3u);
o->s0w25^=d4_rr(dw25,7u)^d4_rr(dw25,18u)^(dw25>>3u); }
#define _W4_RND_HK(kv) do{d4_u32 _t1=d4_add3_k_c(h,d4_S1(e),d4_ch(e,f,g),(kv)),_xn,_mj=d4_maj_x(a,b,xab,&_xn),_na;xab=_xn;_na=d4_add3v(_t1,d4_S0(a),_mj);h=g;g=f;f=e;e=d4_add32(d,_t1);d=c;c=b;b=a;a=_na;}while(0)
#define _W4_RND_K(wk,kv) do{d4_u32 _t1=d4_add4_k_sp(h,d4_S1(e),d4_ch(e,f,g),(wk),(kv),0xffffffffu),_xn,_mj=d4_maj_x(a,b,xab,&_xn),_na;xab=_xn;_na=d4_add3v(_t1,d4_S0(a),_mj);h=g;g=f;f=e;e=d4_add32(d,_t1);d=c;c=b;b=a;a=_na;}while(0)
#define _W4_RND_KS(wk,kv,wm) do{d4_u32 _t1=d4_add4_k_sp(h,d4_S1(e),d4_ch(e,f,g),(wk),(kv),(wm)),_xn,_mj=d4_maj_x(a,b,xab,&_xn),_na;xab=_xn;_na=d4_add3v(_t1,d4_S0(a),_mj);h=g;g=f;f=e;e=d4_add32(d,_t1);d=c;c=b;b=a;a=_na;}while(0)
#define _W4_RND_NK(wx) do{d4_u32 _t1=d4_add3v((wx),d4_S1(e),d4_ch(e,f,g)),_xn,_mj=d4_maj_x(a,b,xab,&_xn),_na;xab=_xn;_na=d4_add3v(_t1,d4_S0(a),_mj);h=g;g=f;f=e;e=d4_add32(d,_t1);d=c;c=b;b=a;a=_na;}while(0)
LOCAL_NOINLINE void dv4_eval_lane_from_r16(
const d4_bh_t*bh,const d4_sh_t*sh,const d4_lin_t*lq,const d4_rt*rp,
d4_u32 q_const,d4_u32 a16,d4_u32 e16,d4_u32 a17,d4_u32 e17,
d4_u32 ch6,d4_u32 mj6,d4_u32 xab6,d4_u32 xef6,d4_u32 s6,d4_u32 cm7,
d4_u32 s17,d4_u32 s19,d4_u32 w26,d4_u32 s28,d4_u32 s29,d4_u32 s30,
d4_u32 s31,d4_u32 s32,d4_u32 s34,d4_u32 s37,d4_u32 s38,d4_u32 s39,d4_u32 p40,
d4_out_t*out){
d4_u32 q_sh=q_const<<26u,xab,xef16,a=a17,b=a16,c=bh->a15,d=bh->b15,e=e17,f=e16,g=bh->e15,h=bh->f15; d4_u32 w17=lq->w17,w19=lq->w19,w21=lq->w21,w23=lq->w23,w24=w17<<1u,w25=lq->w25,w27=lq->w27; d4_u32 w28,w29,w30,w31,w32,w33,w34,w35,w36,w37,w38,w39; D4_GX(12u); xab=sh->xab16_lo|((a16^bh->a15)&0xfc000000u); xef16=sh->xef16_lo|((e16^bh->e15)&0xfc000000u); {
d4_u32 ch_hi=((g^(e&xef16))&0xffffff80u),mj_hi,xn_hi,ch17,mj17,xn,_t1,_na; D4_GA(25u);D4_GX(25u); ch17=rp->ch05|(ch6<<6u)|ch_hi; xn_hi=(a^b)&0xffffff80u;mj_hi=(b^(xn_hi&xab))&0xffffff80u; D4_GA(25u);D4_GX(50u); xn=rp->xab05|(xab6<<6u)|xn_hi; mj17=rp->mj05|(mj6<<6u)|mj_hi; _t1=d4_add3v_r17p(s17,d4_S1(e),ch17,rp->sc05,s6,cm7); xab=xn;_na=d4_add3v(_t1,d4_S0(a),mj17); h=g;g=f;f=e;e=d4_add32(d,_t1);d=c;c=b;b=a;a=_na; }
{
d4_u32 xfg_hi=(f^g)&0xffffff80u,xfg,ch18,_t1,_xn,_mj,_na; D4_GX(25u); xfg=rp->xef05|(xef6<<6u)|xfg_hi; ch18=d4_chx(e,g,xfg); _t1=d4_add3v(sh->c_r18_h,d4_S1(e),ch18); _mj=d4_maj_x(a,b,xab,&_xn);xab=_xn;_na=d4_add3v(_t1,d4_S0(a),_mj); h=g;g=f;f=e;e=d4_add32(d,_t1);d=c;c=b;b=a;a=_na; }
_W4_RND_NK(d4_add_top_c(s19,q_const)); _W4_RND_HK(0x2de92c6fu); _W4_RND_KS(w21,0x4a7484aau,0x2fdfffffu); _W4_RND_KS(sh->w15_0|q_sh,0x5cb0a9dcu,0xfe0100ffu); _W4_RND_KS(w23,0x76f988dau,0xfffff01fu); _W4_RND_KS(w24,0x983e5152u,0x40ffff80u); _W4_RND_KS(w25,0xa831c66du,0xfe3fffffu); _W4_RND_K(w26,0xb00327c8u); _W4_RND_KS(w27,0xbf597fc7u,0xffffffffu); w28=d4_add32(d4_s1(w26),s28);_W4_RND_K(w28,0xc6e00bf3u); w29=d4_add_top_c(s29,q_const);_W4_RND_K(w29,0xd5a79147u);
w30=d4_add32(d4_s1(w28),s30);_W4_RND_K(w30,0x06ca6351u); w31=d4_add32(d4_s1(w29),s31);_W4_RND_K(w31,0x14292967u); w32=d4_add32(d4_s1(w30),s32);_W4_RND_K(w32,0x27b70a85u); w33=d4_add3_sp(d4_s1(w31),w26,w17,0xa07fffc0u);_W4_RND_K(w33,0x2e1b2138u); w34=d4_add32(d4_s1(w32),s34);_W4_RND_K(w34,0x4d2c6dfcu); w35=d4_add3_sp(d4_s1(w33),w28,w19,0xfff85fffu);_W4_RND_K(w35,0x53380d13u); w36=d4_add3_sp(d4_s1(w34),w29,lq->s0w21,0xffffffffu);_W4_RND_K(w36,0x650a7354u);
w37=d4_add3v(d4_s1(w35),w30,s37);_W4_RND_K(w37,0x766a0abbu); w38=d4_add3v(d4_s1(w36),w31,s38);_W4_RND_K(w38,0x81c2c92eu); w39=d4_add3v(d4_s1(w37),w32,s39);_W4_RND_K(w39,0x92722c85u); {d4_u32 _t1=d4_add6v(h,d4_s1(w38),w33,d4_S1(e),d4_ch(e,f,g),p40),_xn,_mj=d4_maj_x(a,b,xab,&_xn),_na;xab=_xn;_na=d4_add3v(_t1,d4_S0(a),_mj);h=g;g=f;f=e;e=d4_add32(d,_t1);d=c;c=b;b=a;a=_na;}
out->a=a;out->b=b;out->c=c;out->e=e;out->f=f;out->g=g;out->h=h; out->w39=w39;out->w34=w34;out->w26=w26;out->w25=w25; out->w15=sh->w15_0|q_sh;out->nb42=~a;out->xp=xab; }
#undef _W4_RND_HK
#undef _W4_RND_K
#undef _W4_RND_KS
#undef _W4_RND_NK

LOCAL_NOINLINE void d4_bt16_sp(const d4_prop_t*r2,d4_u32 aa,d4_u32 ab,d4_u32 ma2,d4_u32 mb2,d4_u32 ma3,d4_u32 mb3,d4_u32 ma4,d4_u32 mb4,d4_u32 ma5,d4_u32 mb5,d4_t16_t*ot){
d4_prop_t d2=*r2,d3,d4,d5,d6; d3=d2;d4=d3;d5=d4;d6=d5;ot->s0=d6.s;d4_prop_sp_step(&d5,&d6,ma5,mb5,aa,ab);ot->s1=d6.s; d4_prop_sp_step(&d4,&d5,ma4,mb4,aa,ab);d6=d5;ot->s2=d6.s;d4_prop_sp_step(&d5,&d6,ma5,mb5,aa,ab);ot->s3=d6.s; d4_prop_sp_step(&d3,&d4,ma3,mb3,aa,ab);d5=d4;d6=d5;ot->s4=d6.s;d4_prop_sp_step(&d5,&d6,ma5,mb5,aa,ab);ot->s5=d6.s; d4_prop_sp_step(&d4,&d5,ma4,mb4,aa,ab);d6=d5;ot->s6=d6.s;d4_prop_sp_step(&d5,&d6,ma5,mb5,aa,ab);ot->s7=d6.s;
d4_prop_sp_step(&d2,&d3,ma2,mb2,aa,ab);d4=d3;d5=d4;d6=d5;ot->s8=d6.s;d4_prop_sp_step(&d5,&d6,ma5,mb5,aa,ab);ot->s9=d6.s; d4_prop_sp_step(&d4,&d5,ma4,mb4,aa,ab);d6=d5;ot->s10=d6.s;d4_prop_sp_step(&d5,&d6,ma5,mb5,aa,ab);ot->s11=d6.s; d4_prop_sp_step(&d3,&d4,ma3,mb3,aa,ab);d5=d4;d6=d5;ot->s12=d6.s;d4_prop_sp_step(&d5,&d6,ma5,mb5,aa,ab);ot->s13=d6.s; d4_prop_sp_step(&d4,&d5,ma4,mb4,aa,ab);d6=d5;ot->s14=d6.s;d4_prop_sp_step(&d5,&d6,ma5,mb5,aa,ab);ot->s15=d6.s; }
D4_AI void d4_bt64_sp(const d4_prop_t*root,d4_u32 aa,d4_u32 ab,d4_u32 ma0,d4_u32 mb0,d4_u32 ma1,d4_u32 mb1,d4_u32 ma2,d4_u32 mb2,d4_u32 ma3,d4_u32 mb3,d4_u32 ma4,d4_u32 mb4,d4_u32 ma5,d4_u32 mb5,d4_t64_t*ot){
d4_prop_t d0=*root,d1,d2; d1=d0;d2=d1;d4_bt16_sp(&d2,aa,ab,ma2,mb2,ma3,mb3,ma4,mb4,ma5,mb5,&ot->q0); d4_prop_sp_step(&d1,&d2,ma1,mb1,aa,ab);d4_bt16_sp(&d2,aa,ab,ma2,mb2,ma3,mb3,ma4,mb4,ma5,mb5,&ot->q1); d4_prop_sp_step(&d0,&d1,ma0,mb0,aa,ab);d2=d1;d4_bt16_sp(&d2,aa,ab,ma2,mb2,ma3,mb3,ma4,mb4,ma5,mb5,&ot->q2); d4_prop_sp_step(&d1,&d2,ma1,mb1,aa,ab);d4_bt16_sp(&d2,aa,ab,ma2,mb2,ma3,mb3,ma4,mb4,ma5,mb5,&ot->q3); }
LOCAL_NOINLINE void d4_bt16_p3k(const d4_prop3k_t*r2,d4_u32 ma2,d4_u32 mb2,d4_u32 ma3,d4_u32 mb3,d4_u32 ma4,d4_u32 mb4,d4_u32 ma5,d4_u32 mb5,d4_t16_t*ot){
d4_prop3k_t d2=*r2,d3,d4,d5,d6; d3=d2;d4=d3;d5=d4;d6=d5;ot->s0=d6.s;d4_prop3k_step(&d5,&d6,ma5,mb5);ot->s1=d6.s; d4_prop3k_step(&d4,&d5,ma4,mb4);d6=d5;ot->s2=d6.s;d4_prop3k_step(&d5,&d6,ma5,mb5);ot->s3=d6.s; d4_prop3k_step(&d3,&d4,ma3,mb3);d5=d4;d6=d5;ot->s4=d6.s;d4_prop3k_step(&d5,&d6,ma5,mb5);ot->s5=d6.s; d4_prop3k_step(&d4,&d5,ma4,mb4);d6=d5;ot->s6=d6.s;d4_prop3k_step(&d5,&d6,ma5,mb5);ot->s7=d6.s;
d4_prop3k_step(&d2,&d3,ma2,mb2);d4=d3;d5=d4;d6=d5;ot->s8=d6.s;d4_prop3k_step(&d5,&d6,ma5,mb5);ot->s9=d6.s; d4_prop3k_step(&d4,&d5,ma4,mb4);d6=d5;ot->s10=d6.s;d4_prop3k_step(&d5,&d6,ma5,mb5);ot->s11=d6.s; d4_prop3k_step(&d3,&d4,ma3,mb3);d5=d4;d6=d5;ot->s12=d6.s;d4_prop3k_step(&d5,&d6,ma5,mb5);ot->s13=d6.s; d4_prop3k_step(&d4,&d5,ma4,mb4);d6=d5;ot->s14=d6.s;d4_prop3k_step(&d5,&d6,ma5,mb5);ot->s15=d6.s; }
D4_AI void d4_bt64_p3k(const d4_prop3k_t*root,d4_u32 ma0,d4_u32 mb0,d4_u32 ma1,d4_u32 mb1,d4_u32 ma2,d4_u32 mb2,d4_u32 ma3,d4_u32 mb3,d4_u32 ma4,d4_u32 mb4,d4_u32 ma5,d4_u32 mb5,d4_t64_t*ot){
d4_prop3k_t d0=*root,d1,d2; d1=d0;d2=d1;d4_bt16_p3k(&d2,ma2,mb2,ma3,mb3,ma4,mb4,ma5,mb5,&ot->q0); d4_prop3k_step(&d1,&d2,ma1,mb1);d4_bt16_p3k(&d2,ma2,mb2,ma3,mb3,ma4,mb4,ma5,mb5,&ot->q1); d4_prop3k_step(&d0,&d1,ma0,mb0);d2=d1;d4_bt16_p3k(&d2,ma2,mb2,ma3,mb3,ma4,mb4,ma5,mb5,&ot->q2); d4_prop3k_step(&d1,&d2,ma1,mb1);d4_bt16_p3k(&d2,ma2,mb2,ma3,mb3,ma4,mb4,ma5,mb5,&ot->q3); }
LOCAL_NOINLINE void d4_bt16_p3k40(const d4_prop3k_t*r2,d4_u32 ma2,d4_u32 mb2,d4_u32 ma3,d4_u32 mb3,d4_u32 ma4,d4_u32 mb4,d4_u32 ma5,d4_u32 mb5,d4_t16_t*ot){
d4_prop3k_t d2=*r2,d3,d4,d5,d6; d3=d2;d4=d3;d5=d4;d6=d5;ot->s0=d6.s;d4_prop3k_k40_step(&d5,&d6,ma5,mb5);ot->s1=d6.s; d4_prop3k_k40_step(&d4,&d5,ma4,mb4);d6=d5;ot->s2=d6.s;d4_prop3k_k40_step(&d5,&d6,ma5,mb5);ot->s3=d6.s; d4_prop3k_k40_step(&d3,&d4,ma3,mb3);d5=d4;d6=d5;ot->s4=d6.s;d4_prop3k_k40_step(&d5,&d6,ma5,mb5);ot->s5=d6.s; d4_prop3k_k40_step(&d4,&d5,ma4,mb4);d6=d5;ot->s6=d6.s;d4_prop3k_k40_step(&d5,&d6,ma5,mb5);ot->s7=d6.s;
d4_prop3k_k40_step(&d2,&d3,ma2,mb2);d4=d3;d5=d4;d6=d5;ot->s8=d6.s;d4_prop3k_k40_step(&d5,&d6,ma5,mb5);ot->s9=d6.s; d4_prop3k_k40_step(&d4,&d5,ma4,mb4);d6=d5;ot->s10=d6.s;d4_prop3k_k40_step(&d5,&d6,ma5,mb5);ot->s11=d6.s; d4_prop3k_k40_step(&d3,&d4,ma3,mb3);d5=d4;d6=d5;ot->s12=d6.s;d4_prop3k_k40_step(&d5,&d6,ma5,mb5);ot->s13=d6.s; d4_prop3k_k40_step(&d4,&d5,ma4,mb4);d6=d5;ot->s14=d6.s;d4_prop3k_k40_step(&d5,&d6,ma5,mb5);ot->s15=d6.s; }
D4_AI void d4_bt64_p3k40(const d4_prop3k_t*root,d4_u32 ma0,d4_u32 mb0,d4_u32 ma1,d4_u32 mb1,d4_u32 ma2,d4_u32 mb2,d4_u32 ma3,d4_u32 mb3,d4_u32 ma4,d4_u32 mb4,d4_u32 ma5,d4_u32 mb5,d4_t64_t*ot){
d4_prop3k_t d0=*root,d1,d2; d1=d0;d2=d1;d4_bt16_p3k40(&d2,ma2,mb2,ma3,mb3,ma4,mb4,ma5,mb5,&ot->q0); d4_prop3k_k40_step(&d1,&d2,ma1,mb1);d4_bt16_p3k40(&d2,ma2,mb2,ma3,mb3,ma4,mb4,ma5,mb5,&ot->q1); d4_prop3k_k40_step(&d0,&d1,ma0,mb0);d2=d1;d4_bt16_p3k40(&d2,ma2,mb2,ma3,mb3,ma4,mb4,ma5,mb5,&ot->q2); d4_prop3k_k40_step(&d1,&d2,ma1,mb1);d4_bt16_p3k40(&d2,ma2,mb2,ma3,mb3,ma4,mb4,ma5,mb5,&ot->q3); }
LOCAL_NOINLINE void dv4_build_trees(const d4_gray_t*gs,d4_trees_t*ot){
d4_bt64_sp(&gs->p17,0xffffffffu,0x003f7f80u,0x00000000u,0x00010280u,0x00000000u,0x00020500u,0x00000000u,0x00040a00u,0x00000000u,0x00081400u,0x00000000u,0x00102800u,0x00000000u,0x00205000u,&ot->p17); d4_bt64_sp(&gs->p19,0xffffffffu,0xfff00fc0u,0x00000000u,0xa1100040u,0x00000000u,0x42200080u,0x00000000u,0x84400100u,0x00000000u,0x08800200u,0x00000000u,0x11000400u,0x00000000u,0x22000800u,&ot->p19);
d4_bt64_p3k(&gs->p26,0x42200080u,0xa1100040u,0x84400100u,0x42200080u,0x08800200u,0x84400100u,0x11000400u,0x08800200u,0x22000800u,0x11000400u,0x44001000u,0x22000800u,&ot->p26); d4_bt64_sp(&gs->p28,0xffffffffu,0x07cfffffu,0x00000000u,0x02844aa1u,0x00000000u,0x05089542u,0x00000000u,0x0040a154u,0x00000000u,0x01422550u,0x00000000u,0x008142a8u,0x00000000u,0x000000aau,&ot->p28);
d4_bt64_sp(&gs->p29,0xffffffffu,0xffffffffu,0x00000000u,0x5f0d18f9u,0x00000000u,0x5645f95cu,0x00000000u,0x556c4a17u,0x00000000u,0xaa98342fu,0x00000000u,0xae0a31f8u,0x00000000u,0xaaa0000eu,&ot->p29); d4_bt64_p3k(&gs->p30,0x56025000u,0x04400800u,0x44809000u,0x01100200u,0x89012000u,0x02200400u,0x00404000u,0x00880100u,0xac040000u,0x08801000u,0x58080000u,0x11002000u,&ot->p30);
d4_bt64_sp(&gs->p31,0x40ffff80u,0xfe0100ffu,0x00020500u,0x04000000u,0x00040a00u,0x08000000u,0x00081400u,0x10000000u,0x00102800u,0x20000000u,0x00205000u,0x40000000u,0x0040a000u,0x80000000u,&ot->p31); d4_bt64_sp(&gs->p32,0xfe3fffffu,0xffffffffu,0x6215a155u,0x050112aau,0xb42215e8u,0x02808955u,0x5a110af4u,0x814044aau,0x00162505u,0x14044aa8u,0x802b4282u,0x0a022554u,0x28001038u,0x40a02255u,&ot->p32);
d4_bt64_sp(&gs->p34,0xffffffffu,0xffffffffu,0xa4322208u,0x08e05099u,0x48644410u,0x11c0a132u,0x0a111104u,0x9570084cu,0x64989820u,0x01810264u,0xc9311ac0u,0x030204c8u,0xd6222580u,0x06040990u,&ot->p34); d4_bt64_sp(&gs->p37,0xffffff9fu,0x2fdfffffu,0x08801000u,0x02844aa1u,0x11002000u,0x05089542u,0x01100200u,0x0040a154u,0x02200400u,0x008142a8u,0x00880100u,0x000000aau,0x04400800u,0x01422550u,&ot->p37);
d4_bt64_sp(&gs->p38,0xffffffffu,0xfe0100ffu,0x14d8a301u,0x40000000u,0x0bb10602u,0x80000000u,0x9e6c5b20u,0x20000000u,0x10088890u,0x04000000u,0x2c190200u,0x08000000u,0x58320400u,0x10000000u,&ot->p38); d4_bt64_sp(&gs->p39,0xffffffffu,0xfffff01fu,0x0a022554u,0x56025000u,0x02808955u,0x44809000u,0x050112aau,0x89012000u,0x14044aa8u,0xac040000u,0x28089550u,0x58080000u,0x814044aau,0x00404000u,&ot->p39);
d4_bt64_p3k40(&gs->p40,0xced3c7edu,0x00102800u,0xc5a59edfu,0x00205000u,0x42962b9eu,0x00081400u,0xa14b15cfu,0x00040a00u,0x715e0827u,0x00020500u,0x8343a8efu,0x0040a000u,&ot->p40); }
LOCAL_NOINLINE void d4_eval_pair(
const d4_bh_t*bh,const d4_sh_t*sh,const d4_lin_t*lq0,const d4_lin_t*lq1,const d4_rt*rp,
d4_u32 q0,d4_u32 a16_0,d4_u32 e16_0,d4_u32 a17_0,d4_u32 e17_0,
d4_u32 a16_1,d4_u32 e16_1,d4_u32 a17_1,d4_u32 e17_1,
d4_u32 p17_0,d4_u32 p19_0,d4_u32 p26_0,d4_u32 p28_0,d4_u32 p29_0,d4_u32 p30_0,
d4_u32 p31_0,d4_u32 p32_0,d4_u32 p34_0,d4_u32 p37_0,d4_u32 p38_0,d4_u32 p39_0,d4_u32 p40_0,
d4_u32 p17_1,d4_u32 p19_1,d4_u32 p26_1,d4_u32 p28_1,d4_u32 p29_1,d4_u32 p30_1,
d4_u32 p31_1,d4_u32 p32_1,d4_u32 p34_1,d4_u32 p37_1,d4_u32 p38_1,d4_u32 p39_1,d4_u32 p40_1,
d4_out_t*ov0,d4_out_t*ov1){
d4_u32 xe6=(sh->xef16_lo>>6u)&1u,xa6=(sh->xab16_lo>>6u)&1u; d4_u32 ch6_0=((bh->e15>>6u)&1u)^(((e17_0>>6u)&1u)&xe6); d4_u32 xa_6=((a17_0>>6u)^(sh->a16_0>>6u))&1u; d4_u32 mj6_0=((sh->a16_0>>6u)&1u)^(xa_6&xa6); d4_u32 xf_6=((e17_0>>6u)^(sh->e16_0>>6u))&1u; d4_u32 s17_6=(p17_0>>6u)&1u,t6=s17_6^rp->c_sc,s6_0=t6^ch6_0,cm7_0=s17_6^(t6&(s17_6^ch6_0)); d4_u32 s6_1=s6_0^xe6,cm7_1=cm7_0^(xe6&t6); D4_GA(4u);D4_GX(12u);
dv4_eval_lane_from_r16(bh,sh,lq0,rp,q0,a16_0,e16_0,a17_0,e17_0,ch6_0,mj6_0,xa_6,xf_6,s6_0,cm7_0,p17_0,p19_0,p26_0,p28_0,p29_0,p30_0,p31_0,p32_0,p34_0,p37_0,p38_0,p39_0,p40_0,ov0); dv4_eval_lane_from_r16(bh,sh,lq1,rp,q0|32u,a16_1,e16_1,a17_1,e17_1,ch6_0^xe6,mj6_0^xa6,xa_6^1u,xf_6^1u,s6_1,cm7_1,p17_1,p19_1,p26_1,p28_1,p29_1,p30_1,p31_1,p32_1,p34_1,p37_1,p38_1,p39_1,p40_1,ov1); }
#define _D4_EVP(q0,q1,rp0,p17_0,p19_0,p26_0,p28_0,p29_0,p30_0,p31_0,p32_0,p34_0,p37_0,p38_0,p39_0,p40_0,p17_1,p19_1,p26_1,p28_1,p29_1,p30_1,p31_1,p32_1,p34_1,p37_1,p38_1,p39_1,p40_1,ov_out,cb_in) do{    d4_eval_pair(_bh,_sh,&_lq,&_lq1,&(rp0),q0##u,_a16_##q0,_e16_##q0,_a17_##q0,_e17_##q0,_a16_##q1,_e16_##q1,_a17_##q1,_e17_##q1,p17_0,p19_0,p26_0,p28_0,p29_0,p30_0,p31_0,p32_0,p34_0,p37_0,p38_0,p39_0,p40_0,p17_1,p19_1,p26_1,p28_1,p29_1,p30_1,p31_1,p32_1,p34_1,p37_1,p38_1,p39_1,p40_1,&_ov,&_ov1);    {const d4_u32 _qq=q0##u;(void)_qq;(ov_out)=_ov;cb_in;}    {const d4_u32 _qq=q1##u;(void)_qq;(ov_out)=_ov1;cb_in;}}while(0)
#define DV4_EVAL_64LANES(bh_ptr,sh_ptr,gs_ptr,out_var,cb_stmt) do{    const d4_bh_t *_bh=(bh_ptr);const d4_sh_t *_sh=(sh_ptr);const d4_gray_t *_gs=(gs_ptr);d4_out_t _ov,_ov1;    d4_u32 _ef31=(_bh->ef15_x>>31u)&1u,_ab31=(_bh->ab15_x>>31u)&1u;    d4_r16_st_t _st_0,_st_1,_st_2,_st_3,_st_4,_st_5,_st_6,_st_7,_st_8,_st_9,_st_10,_st_11,_st_12,_st_13,_st_14,_st_15,_st_16,_st_17,_st_18,_st_19,_st_20,_st_21,_st_22,_st_23,_st_24,_st_25,_st_26,_st_27,_st_28,_st_29,_st_30,_st_31;    d4_rt _r0,_r1,_r2,_r3,_r4,_r5,_r6,_r7,_r8,_r9,_r10,_r11,_r12,_r13,_r14,_r15,_r16,_r17,_r18,_r19,_r20,_r21,_r22,_r23,_r24,_r25,_r26,_r27,_r28,_r29,_r30,_r31;    d4_u32 _e17_0,_e17_1,_e17_2,_e17_3,_e17_4,_e17_5,_e17_6,_e17_7,_e17_8,_e17_9,_e17_10,_e17_11,_e17_12,_e17_13,_e17_14,_e17_15,_e17_16,_e17_17,_e17_18,_e17_19,_e17_20,_e17_21,_e17_22,_e17_23,_e17_24,_e17_25,_e17_26,_e17_27,_e17_28,_e17_29,_e17_30,_e17_31,_e17_32,_e17_33,_e17_34,_e17_35,_e17_36,_e17_37,_e17_38,_e17_39,_e17_40,_e17_41,_e17_42,_e17_43,_e17_44,_e17_45,_e17_46,_e17_47,_e17_48,_e17_49,_e17_50,_e17_51,_e17_52,_e17_53,_e17_54,_e17_55,_e17_56,_e17_57,_e17_58,_e17_59,_e17_60,_e17_61,_e17_62,_e17_63;    d4_u32 _a17_0,_a17_1,_a17_2,_a17_3,_a17_4,_a17_5,_a17_6,_a17_7,_a17_8,_a17_9,_a17_10,_a17_11,_a17_12,_a17_13,_a17_14,_a17_15,_a17_16,_a17_17,_a17_18,_a17_19,_a17_20,_a17_21,_a17_22,_a17_23,_a17_24,_a17_25,_a17_26,_a17_27,_a17_28,_a17_29,_a17_30,_a17_31,_a17_32,_a17_33,_a17_34,_a17_35,_a17_36,_a17_37,_a17_38,_a17_39,_a17_40,_a17_41,_a17_42,_a17_43,_a17_44,_a17_45,_a17_46,_a17_47,_a17_48,_a17_49,_a17_50,_a17_51,_a17_52,_a17_53,_a17_54,_a17_55,_a17_56,_a17_57,_a17_58,_a17_59,_a17_60,_a17_61,_a17_62,_a17_63;    d4_u32 _a16_0,_a16_1,_a16_2,_a16_3,_a16_4,_a16_5,_a16_6,_a16_7,_a16_8,_a16_9,_a16_10,_a16_11,_a16_12,_a16_13,_a16_14,_a16_15,_a16_16,_a16_17,_a16_18,_a16_19,_a16_20,_a16_21,_a16_22,_a16_23,_a16_24,_a16_25,_a16_26,_a16_27,_a16_28,_a16_29,_a16_30,_a16_31,_a16_32,_a16_33,_a16_34,_a16_35,_a16_36,_a16_37,_a16_38,_a16_39,_a16_40,_a16_41,_a16_42,_a16_43,_a16_44,_a16_45,_a16_46,_a16_47,_a16_48,_a16_49,_a16_50,_a16_51,_a16_52,_a16_53,_a16_54,_a16_55,_a16_56,_a16_57,_a16_58,_a16_59,_a16_60,_a16_61,_a16_62,_a16_63;    d4_u32 _e16_0,_e16_1,_e16_2,_e16_3,_e16_4,_e16_5,_e16_6,_e16_7,_e16_8,_e16_9,_e16_10,_e16_11,_e16_12,_e16_13,_e16_14,_e16_15,_e16_16,_e16_17,_e16_18,_e16_19,_e16_20,_e16_21,_e16_22,_e16_23,_e16_24,_e16_25,_e16_26,_e16_27,_e16_28,_e16_29,_e16_30,_e16_31,_e16_32,_e16_33,_e16_34,_e16_35,_e16_36,_e16_37,_e16_38,_e16_39,_e16_40,_e16_41,_e16_42,_e16_43,_e16_44,_e16_45,_e16_46,_e16_47,_e16_48,_e16_49,_e16_50,_e16_51,_e16_52,_e16_53,_e16_54,_e16_55,_e16_56,_e16_57,_e16_58,_e16_59,_e16_60,_e16_61,_e16_62,_e16_63;    d4_trees_t _tr;d4_lin_t _lq,_lq1;    _st_0=_gs->st0;_a16_0=_st_0.a16_top;_e16_0=_st_0.e16_top;_e17_0=_st_0.e17;_a17_0=_st_0.a17;    d4_r16_sflip(&_st_0,_bh->f15,_bh->ef15_x,_bh->ab15_x,26u,&_st_1,&_e17_1,&_a17_1);_e16_1=_st_1.e16_top;_a16_1=_st_1.a16_top;\
d4_r16_sflip(&_st_0,_bh->f15,_bh->ef15_x,_bh->ab15_x,27u,&_st_2,&_e17_2,&_a17_2);_e16_2=_st_2.e16_top;_a16_2=_st_2.a16_top;\
d4_r16_sflip(&_st_1,_bh->f15,_bh->ef15_x,_bh->ab15_x,27u,&_st_3,&_e17_3,&_a17_3);_e16_3=_st_3.e16_top;_a16_3=_st_3.a16_top;\
d4_r16_sflip(&_st_0,_bh->f15,_bh->ef15_x,_bh->ab15_x,28u,&_st_4,&_e17_4,&_a17_4);_e16_4=_st_4.e16_top;_a16_4=_st_4.a16_top;\
d4_r16_sflip(&_st_1,_bh->f15,_bh->ef15_x,_bh->ab15_x,28u,&_st_5,&_e17_5,&_a17_5);_e16_5=_st_5.e16_top;_a16_5=_st_5.a16_top;\
d4_r16_sflip(&_st_2,_bh->f15,_bh->ef15_x,_bh->ab15_x,28u,&_st_6,&_e17_6,&_a17_6);_e16_6=_st_6.e16_top;_a16_6=_st_6.a16_top;\
d4_r16_sflip(&_st_3,_bh->f15,_bh->ef15_x,_bh->ab15_x,28u,&_st_7,&_e17_7,&_a17_7);_e16_7=_st_7.e16_top;_a16_7=_st_7.a16_top;\
d4_r16_sflip(&_st_0,_bh->f15,_bh->ef15_x,_bh->ab15_x,29u,&_st_8,&_e17_8,&_a17_8);_e16_8=_st_8.e16_top;_a16_8=_st_8.a16_top;\
d4_r16_sflip(&_st_1,_bh->f15,_bh->ef15_x,_bh->ab15_x,29u,&_st_9,&_e17_9,&_a17_9);_e16_9=_st_9.e16_top;_a16_9=_st_9.a16_top;\
d4_r16_sflip(&_st_2,_bh->f15,_bh->ef15_x,_bh->ab15_x,29u,&_st_10,&_e17_10,&_a17_10);_e16_10=_st_10.e16_top;_a16_10=_st_10.a16_top;\
d4_r16_sflip(&_st_3,_bh->f15,_bh->ef15_x,_bh->ab15_x,29u,&_st_11,&_e17_11,&_a17_11);_e16_11=_st_11.e16_top;_a16_11=_st_11.a16_top;\
d4_r16_sflip(&_st_4,_bh->f15,_bh->ef15_x,_bh->ab15_x,29u,&_st_12,&_e17_12,&_a17_12);_e16_12=_st_12.e16_top;_a16_12=_st_12.a16_top;\
d4_r16_sflip(&_st_5,_bh->f15,_bh->ef15_x,_bh->ab15_x,29u,&_st_13,&_e17_13,&_a17_13);_e16_13=_st_13.e16_top;_a16_13=_st_13.a16_top;\
d4_r16_sflip(&_st_6,_bh->f15,_bh->ef15_x,_bh->ab15_x,29u,&_st_14,&_e17_14,&_a17_14);_e16_14=_st_14.e16_top;_a16_14=_st_14.a16_top;\
d4_r16_sflip(&_st_7,_bh->f15,_bh->ef15_x,_bh->ab15_x,29u,&_st_15,&_e17_15,&_a17_15);_e16_15=_st_15.e16_top;_a16_15=_st_15.a16_top;\
d4_r16_sflip(&_st_0,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_16,&_e17_16,&_a17_16);_e16_16=_st_16.e16_top;_a16_16=_st_16.a16_top;\
d4_r16_sflip(&_st_1,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_17,&_e17_17,&_a17_17);_e16_17=_st_17.e16_top;_a16_17=_st_17.a16_top;\
d4_r16_sflip(&_st_2,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_18,&_e17_18,&_a17_18);_e16_18=_st_18.e16_top;_a16_18=_st_18.a16_top;\
d4_r16_sflip(&_st_3,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_19,&_e17_19,&_a17_19);_e16_19=_st_19.e16_top;_a16_19=_st_19.a16_top;\
d4_r16_sflip(&_st_4,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_20,&_e17_20,&_a17_20);_e16_20=_st_20.e16_top;_a16_20=_st_20.a16_top;\
d4_r16_sflip(&_st_5,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_21,&_e17_21,&_a17_21);_e16_21=_st_21.e16_top;_a16_21=_st_21.a16_top;\
d4_r16_sflip(&_st_6,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_22,&_e17_22,&_a17_22);_e16_22=_st_22.e16_top;_a16_22=_st_22.a16_top;\
d4_r16_sflip(&_st_7,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_23,&_e17_23,&_a17_23);_e16_23=_st_23.e16_top;_a16_23=_st_23.a16_top;\
d4_r16_sflip(&_st_8,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_24,&_e17_24,&_a17_24);_e16_24=_st_24.e16_top;_a16_24=_st_24.a16_top;\
d4_r16_sflip(&_st_9,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_25,&_e17_25,&_a17_25);_e16_25=_st_25.e16_top;_a16_25=_st_25.a16_top;\
d4_r16_sflip(&_st_10,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_26,&_e17_26,&_a17_26);_e16_26=_st_26.e16_top;_a16_26=_st_26.a16_top;\
d4_r16_sflip(&_st_11,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_27,&_e17_27,&_a17_27);_e16_27=_st_27.e16_top;_a16_27=_st_27.a16_top;\
d4_r16_sflip(&_st_12,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_28,&_e17_28,&_a17_28);_e16_28=_st_28.e16_top;_a16_28=_st_28.a16_top;\
d4_r16_sflip(&_st_13,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_29,&_e17_29,&_a17_29);_e16_29=_st_29.e16_top;_a16_29=_st_29.a16_top;\
d4_r16_sflip(&_st_14,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_30,&_e17_30,&_a17_30);_e16_30=_st_30.e16_top;_a16_30=_st_30.a16_top;\
d4_r16_sflip(&_st_15,_bh->f15,_bh->ef15_x,_bh->ab15_x,30u,&_st_31,&_e17_31,&_a17_31);_e16_31=_st_31.e16_top;_a16_31=_st_31.a16_top;\
d4_r16_b31(&_st_0,_ef31,_ab31,&_e17_32,&_a17_32);_e16_32=_st_0.e16_top^0x80000000u;_a16_32=_st_0.a16_top^0x80000000u;\
d4_r16_b31(&_st_1,_ef31,_ab31,&_e17_33,&_a17_33);_e16_33=_st_1.e16_top^0x80000000u;_a16_33=_st_1.a16_top^0x80000000u;\
d4_r16_b31(&_st_2,_ef31,_ab31,&_e17_34,&_a17_34);_e16_34=_st_2.e16_top^0x80000000u;_a16_34=_st_2.a16_top^0x80000000u;\
d4_r16_b31(&_st_3,_ef31,_ab31,&_e17_35,&_a17_35);_e16_35=_st_3.e16_top^0x80000000u;_a16_35=_st_3.a16_top^0x80000000u;\
d4_r16_b31(&_st_4,_ef31,_ab31,&_e17_36,&_a17_36);_e16_36=_st_4.e16_top^0x80000000u;_a16_36=_st_4.a16_top^0x80000000u;\
d4_r16_b31(&_st_5,_ef31,_ab31,&_e17_37,&_a17_37);_e16_37=_st_5.e16_top^0x80000000u;_a16_37=_st_5.a16_top^0x80000000u;\
d4_r16_b31(&_st_6,_ef31,_ab31,&_e17_38,&_a17_38);_e16_38=_st_6.e16_top^0x80000000u;_a16_38=_st_6.a16_top^0x80000000u;\
d4_r16_b31(&_st_7,_ef31,_ab31,&_e17_39,&_a17_39);_e16_39=_st_7.e16_top^0x80000000u;_a16_39=_st_7.a16_top^0x80000000u;\
d4_r16_b31(&_st_8,_ef31,_ab31,&_e17_40,&_a17_40);_e16_40=_st_8.e16_top^0x80000000u;_a16_40=_st_8.a16_top^0x80000000u;\
d4_r16_b31(&_st_9,_ef31,_ab31,&_e17_41,&_a17_41);_e16_41=_st_9.e16_top^0x80000000u;_a16_41=_st_9.a16_top^0x80000000u;\
d4_r16_b31(&_st_10,_ef31,_ab31,&_e17_42,&_a17_42);_e16_42=_st_10.e16_top^0x80000000u;_a16_42=_st_10.a16_top^0x80000000u;\
d4_r16_b31(&_st_11,_ef31,_ab31,&_e17_43,&_a17_43);_e16_43=_st_11.e16_top^0x80000000u;_a16_43=_st_11.a16_top^0x80000000u;\
d4_r16_b31(&_st_12,_ef31,_ab31,&_e17_44,&_a17_44);_e16_44=_st_12.e16_top^0x80000000u;_a16_44=_st_12.a16_top^0x80000000u;\
d4_r16_b31(&_st_13,_ef31,_ab31,&_e17_45,&_a17_45);_e16_45=_st_13.e16_top^0x80000000u;_a16_45=_st_13.a16_top^0x80000000u;\
d4_r16_b31(&_st_14,_ef31,_ab31,&_e17_46,&_a17_46);_e16_46=_st_14.e16_top^0x80000000u;_a16_46=_st_14.a16_top^0x80000000u;\
d4_r16_b31(&_st_15,_ef31,_ab31,&_e17_47,&_a17_47);_e16_47=_st_15.e16_top^0x80000000u;_a16_47=_st_15.a16_top^0x80000000u;\
d4_r16_b31(&_st_16,_ef31,_ab31,&_e17_48,&_a17_48);_e16_48=_st_16.e16_top^0x80000000u;_a16_48=_st_16.a16_top^0x80000000u;\
d4_r16_b31(&_st_17,_ef31,_ab31,&_e17_49,&_a17_49);_e16_49=_st_17.e16_top^0x80000000u;_a16_49=_st_17.a16_top^0x80000000u;\
d4_r16_b31(&_st_18,_ef31,_ab31,&_e17_50,&_a17_50);_e16_50=_st_18.e16_top^0x80000000u;_a16_50=_st_18.a16_top^0x80000000u;\
d4_r16_b31(&_st_19,_ef31,_ab31,&_e17_51,&_a17_51);_e16_51=_st_19.e16_top^0x80000000u;_a16_51=_st_19.a16_top^0x80000000u;\
d4_r16_b31(&_st_20,_ef31,_ab31,&_e17_52,&_a17_52);_e16_52=_st_20.e16_top^0x80000000u;_a16_52=_st_20.a16_top^0x80000000u;\
d4_r16_b31(&_st_21,_ef31,_ab31,&_e17_53,&_a17_53);_e16_53=_st_21.e16_top^0x80000000u;_a16_53=_st_21.a16_top^0x80000000u;\
d4_r16_b31(&_st_22,_ef31,_ab31,&_e17_54,&_a17_54);_e16_54=_st_22.e16_top^0x80000000u;_a16_54=_st_22.a16_top^0x80000000u;\
d4_r16_b31(&_st_23,_ef31,_ab31,&_e17_55,&_a17_55);_e16_55=_st_23.e16_top^0x80000000u;_a16_55=_st_23.a16_top^0x80000000u;\
d4_r16_b31(&_st_24,_ef31,_ab31,&_e17_56,&_a17_56);_e16_56=_st_24.e16_top^0x80000000u;_a16_56=_st_24.a16_top^0x80000000u;\
d4_r16_b31(&_st_25,_ef31,_ab31,&_e17_57,&_a17_57);_e16_57=_st_25.e16_top^0x80000000u;_a16_57=_st_25.a16_top^0x80000000u;\
d4_r16_b31(&_st_26,_ef31,_ab31,&_e17_58,&_a17_58);_e16_58=_st_26.e16_top^0x80000000u;_a16_58=_st_26.a16_top^0x80000000u;\
d4_r16_b31(&_st_27,_ef31,_ab31,&_e17_59,&_a17_59);_e16_59=_st_27.e16_top^0x80000000u;_a16_59=_st_27.a16_top^0x80000000u;\
d4_r16_b31(&_st_28,_ef31,_ab31,&_e17_60,&_a17_60);_e16_60=_st_28.e16_top^0x80000000u;_a16_60=_st_28.a16_top^0x80000000u;\
d4_r16_b31(&_st_29,_ef31,_ab31,&_e17_61,&_a17_61);_e16_61=_st_29.e16_top^0x80000000u;_a16_61=_st_29.a16_top^0x80000000u;\
d4_r16_b31(&_st_30,_ef31,_ab31,&_e17_62,&_a17_62);_e16_62=_st_30.e16_top^0x80000000u;_a16_62=_st_30.a16_top^0x80000000u;\
d4_r16_b31(&_st_31,_ef31,_ab31,&_e17_63,&_a17_63);_e16_63=_st_31.e16_top^0x80000000u;_a16_63=_st_31.a16_top^0x80000000u;\
dv4_build_trees(_gs,&_tr);_lq=_sh->lin0;_r0.ch05=0u;_r0.mj05=0u;_r0.sc05=0u;_r0.xab05=0u;_r0.xef05=0u;_r0.c_sc=0u;\
d4_rbit(&_r0,0u,_e17_0,_a17_0,_bh,_sh,&_r0);\
_r1=_r0;\
d4_rbit(&_r0,1u,_e17_0,_a17_0,_bh,_sh,&_r0);\
d4_rbit(&_r1,1u,_e17_1,_a17_1,_bh,_sh,&_r1);\
_r2=_r0;\
_r3=_r1;\
d4_rbit(&_r0,2u,_e17_0,_a17_0,_bh,_sh,&_r0);\
d4_rbit(&_r1,2u,_e17_1,_a17_1,_bh,_sh,&_r1);\
d4_rbit(&_r2,2u,_e17_2,_a17_2,_bh,_sh,&_r2);\
d4_rbit(&_r3,2u,_e17_3,_a17_3,_bh,_sh,&_r3);\
_r4=_r0;\
_r5=_r1;\
_r6=_r2;\
_r7=_r3;\
d4_rbit(&_r0,3u,_e17_0,_a17_0,_bh,_sh,&_r0);\
d4_rbit(&_r1,3u,_e17_1,_a17_1,_bh,_sh,&_r1);\
d4_rbit(&_r2,3u,_e17_2,_a17_2,_bh,_sh,&_r2);\
d4_rbit(&_r3,3u,_e17_3,_a17_3,_bh,_sh,&_r3);\
d4_rbit(&_r4,3u,_e17_4,_a17_4,_bh,_sh,&_r4);\
d4_rbit(&_r5,3u,_e17_5,_a17_5,_bh,_sh,&_r5);\
d4_rbit(&_r6,3u,_e17_6,_a17_6,_bh,_sh,&_r6);\
d4_rbit(&_r7,3u,_e17_7,_a17_7,_bh,_sh,&_r7);\
_r8=_r0;\
_r9=_r1;\
_r10=_r2;\
_r11=_r3;\
_r12=_r4;\
_r13=_r5;\
_r14=_r6;\
_r15=_r7;\
d4_rbit(&_r0,4u,_e17_0,_a17_0,_bh,_sh,&_r0);\
d4_rbit(&_r1,4u,_e17_1,_a17_1,_bh,_sh,&_r1);\
d4_rbit(&_r2,4u,_e17_2,_a17_2,_bh,_sh,&_r2);\
d4_rbit(&_r3,4u,_e17_3,_a17_3,_bh,_sh,&_r3);\
d4_rbit(&_r4,4u,_e17_4,_a17_4,_bh,_sh,&_r4);\
d4_rbit(&_r5,4u,_e17_5,_a17_5,_bh,_sh,&_r5);\
d4_rbit(&_r6,4u,_e17_6,_a17_6,_bh,_sh,&_r6);\
d4_rbit(&_r7,4u,_e17_7,_a17_7,_bh,_sh,&_r7);\
d4_rbit(&_r8,4u,_e17_8,_a17_8,_bh,_sh,&_r8);\
d4_rbit(&_r9,4u,_e17_9,_a17_9,_bh,_sh,&_r9);\
d4_rbit(&_r10,4u,_e17_10,_a17_10,_bh,_sh,&_r10);\
d4_rbit(&_r11,4u,_e17_11,_a17_11,_bh,_sh,&_r11);\
d4_rbit(&_r12,4u,_e17_12,_a17_12,_bh,_sh,&_r12);\
d4_rbit(&_r13,4u,_e17_13,_a17_13,_bh,_sh,&_r13);\
d4_rbit(&_r14,4u,_e17_14,_a17_14,_bh,_sh,&_r14);\
d4_rbit(&_r15,4u,_e17_15,_a17_15,_bh,_sh,&_r15);\
_r16=_r0;\
_r17=_r1;\
_r18=_r2;\
_r19=_r3;\
_r20=_r4;\
_r21=_r5;\
_r22=_r6;\
_r23=_r7;\
_r24=_r8;\
_r25=_r9;\
_r26=_r10;\
_r27=_r11;\
_r28=_r12;\
_r29=_r13;\
_r30=_r14;\
_r31=_r15;\
d4_rbit(&_r0,5u,_e17_0,_a17_0,_bh,_sh,&_r0);\
d4_rbit(&_r1,5u,_e17_1,_a17_1,_bh,_sh,&_r1);\
d4_rbit(&_r2,5u,_e17_2,_a17_2,_bh,_sh,&_r2);\
d4_rbit(&_r3,5u,_e17_3,_a17_3,_bh,_sh,&_r3);\
d4_rbit(&_r4,5u,_e17_4,_a17_4,_bh,_sh,&_r4);\
d4_rbit(&_r5,5u,_e17_5,_a17_5,_bh,_sh,&_r5);\
d4_rbit(&_r6,5u,_e17_6,_a17_6,_bh,_sh,&_r6);\
d4_rbit(&_r7,5u,_e17_7,_a17_7,_bh,_sh,&_r7);\
d4_rbit(&_r8,5u,_e17_8,_a17_8,_bh,_sh,&_r8);\
d4_rbit(&_r9,5u,_e17_9,_a17_9,_bh,_sh,&_r9);\
d4_rbit(&_r10,5u,_e17_10,_a17_10,_bh,_sh,&_r10);\
d4_rbit(&_r11,5u,_e17_11,_a17_11,_bh,_sh,&_r11);\
d4_rbit(&_r12,5u,_e17_12,_a17_12,_bh,_sh,&_r12);\
d4_rbit(&_r13,5u,_e17_13,_a17_13,_bh,_sh,&_r13);\
d4_rbit(&_r14,5u,_e17_14,_a17_14,_bh,_sh,&_r14);\
d4_rbit(&_r15,5u,_e17_15,_a17_15,_bh,_sh,&_r15);\
d4_rbit(&_r16,5u,_e17_16,_a17_16,_bh,_sh,&_r16);\
d4_rbit(&_r17,5u,_e17_17,_a17_17,_bh,_sh,&_r17);\
d4_rbit(&_r18,5u,_e17_18,_a17_18,_bh,_sh,&_r18);\
d4_rbit(&_r19,5u,_e17_19,_a17_19,_bh,_sh,&_r19);\
d4_rbit(&_r20,5u,_e17_20,_a17_20,_bh,_sh,&_r20);\
d4_rbit(&_r21,5u,_e17_21,_a17_21,_bh,_sh,&_r21);\
d4_rbit(&_r22,5u,_e17_22,_a17_22,_bh,_sh,&_r22);\
d4_rbit(&_r23,5u,_e17_23,_a17_23,_bh,_sh,&_r23);\
d4_rbit(&_r24,5u,_e17_24,_a17_24,_bh,_sh,&_r24);\
d4_rbit(&_r25,5u,_e17_25,_a17_25,_bh,_sh,&_r25);\
d4_rbit(&_r26,5u,_e17_26,_a17_26,_bh,_sh,&_r26);\
d4_rbit(&_r27,5u,_e17_27,_a17_27,_bh,_sh,&_r27);\
d4_rbit(&_r28,5u,_e17_28,_a17_28,_bh,_sh,&_r28);\
d4_rbit(&_r29,5u,_e17_29,_a17_29,_bh,_sh,&_r29);\
d4_rbit(&_r30,5u,_e17_30,_a17_30,_bh,_sh,&_r30);\
d4_rbit(&_r31,5u,_e17_31,_a17_31,_bh,_sh,&_r31);\
_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(0,32,_r0,_tr.p17.q0.s0,_tr.p19.q0.s0,_tr.p26.q0.s0,_tr.p28.q0.s0,_tr.p29.q0.s0,_tr.p30.q0.s0,_tr.p31.q0.s0,_tr.p32.q0.s0,_tr.p34.q0.s0,_tr.p37.q0.s0,_tr.p38.q0.s0,_tr.p39.q0.s0,_tr.p40.q0.s0,_tr.p17.q0.s1,_tr.p19.q0.s1,_tr.p26.q0.s1,_tr.p28.q1.s0,_tr.p29.q1.s0,_tr.p30.q0.s1,_tr.p31.q0.s1,_tr.p32.q0.s4,_tr.p34.q0.s1,_tr.p37.q1.s0,_tr.p38.q1.s0,_tr.p39.q0.s2,_tr.p40.q0.s1,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(1,33,_r1,_tr.p17.q2.s0,_tr.p19.q2.s0,_tr.p26.q2.s0,_tr.p28.q0.s1,_tr.p29.q0.s1,_tr.p30.q0.s4,_tr.p31.q2.s0,_tr.p32.q0.s1,_tr.p34.q0.s8,_tr.p37.q0.s2,_tr.p38.q0.s4,_tr.p39.q0.s1,_tr.p40.q0.s2,_tr.p17.q2.s1,_tr.p19.q2.s1,_tr.p26.q2.s1,_tr.p28.q1.s1,_tr.p29.q1.s1,_tr.p30.q0.s5,_tr.p31.q2.s1,_tr.p32.q0.s5,_tr.p34.q0.s9,_tr.p37.q1.s2,_tr.p38.q1.s4,_tr.p39.q0.s3,_tr.p40.q0.s3,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);d4_flip_b(&_lq,27u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(2,34,_r2,_tr.p17.q1.s0,_tr.p19.q1.s0,_tr.p26.q1.s0,_tr.p28.q0.s8,_tr.p29.q0.s8,_tr.p30.q1.s0,_tr.p31.q1.s0,_tr.p32.q0.s8,_tr.p34.q2.s0,_tr.p37.q0.s8,_tr.p38.q0.s2,_tr.p39.q1.s0,_tr.p40.q0.s4,_tr.p17.q1.s1,_tr.p19.q1.s1,_tr.p26.q1.s1,_tr.p28.q1.s8,_tr.p29.q1.s8,_tr.p30.q1.s1,_tr.p31.q1.s1,_tr.p32.q0.s12,_tr.p34.q2.s1,_tr.p37.q1.s8,_tr.p38.q1.s2,_tr.p39.q1.s2,_tr.p40.q0.s5,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(3,35,_r3,_tr.p17.q3.s0,_tr.p19.q3.s0,_tr.p26.q3.s0,_tr.p28.q0.s9,_tr.p29.q0.s9,_tr.p30.q1.s4,_tr.p31.q3.s0,_tr.p32.q0.s9,_tr.p34.q2.s8,_tr.p37.q0.s10,_tr.p38.q0.s6,_tr.p39.q1.s1,_tr.p40.q0.s6,_tr.p17.q3.s1,_tr.p19.q3.s1,_tr.p26.q3.s1,_tr.p28.q1.s9,_tr.p29.q1.s9,_tr.p30.q1.s5,_tr.p31.q3.s1,_tr.p32.q0.s13,_tr.p34.q2.s9,_tr.p37.q1.s10,_tr.p38.q1.s6,_tr.p39.q1.s3,_tr.p40.q0.s7,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);d4_flip_b(&_lq,27u);d4_flip_b(&_lq,28u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(4,36,_r4,_tr.p17.q0.s8,_tr.p19.q0.s8,_tr.p26.q0.s8,_tr.p28.q0.s2,_tr.p29.q0.s4,_tr.p30.q0.s8,_tr.p31.q0.s8,_tr.p32.q1.s0,_tr.p34.q1.s0,_tr.p37.q0.s4,_tr.p38.q0.s1,_tr.p39.q0.s8,_tr.p40.q0.s8,_tr.p17.q0.s9,_tr.p19.q0.s9,_tr.p26.q0.s9,_tr.p28.q1.s2,_tr.p29.q1.s4,_tr.p30.q0.s9,_tr.p31.q0.s9,_tr.p32.q1.s4,_tr.p34.q1.s1,_tr.p37.q1.s4,_tr.p38.q1.s1,_tr.p39.q0.s10,_tr.p40.q0.s9,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(5,37,_r5,_tr.p17.q2.s8,_tr.p19.q2.s8,_tr.p26.q2.s8,_tr.p28.q0.s3,_tr.p29.q0.s5,_tr.p30.q0.s12,_tr.p31.q2.s8,_tr.p32.q1.s1,_tr.p34.q1.s8,_tr.p37.q0.s6,_tr.p38.q0.s5,_tr.p39.q0.s9,_tr.p40.q0.s10,_tr.p17.q2.s9,_tr.p19.q2.s9,_tr.p26.q2.s9,_tr.p28.q1.s3,_tr.p29.q1.s5,_tr.p30.q0.s13,_tr.p31.q2.s9,_tr.p32.q1.s5,_tr.p34.q1.s9,_tr.p37.q1.s6,_tr.p38.q1.s5,_tr.p39.q0.s11,_tr.p40.q0.s11,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);d4_flip_b(&_lq,27u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(6,38,_r6,_tr.p17.q1.s8,_tr.p19.q1.s8,_tr.p26.q1.s8,_tr.p28.q0.s10,_tr.p29.q0.s12,_tr.p30.q1.s8,_tr.p31.q1.s8,_tr.p32.q1.s8,_tr.p34.q3.s0,_tr.p37.q0.s12,_tr.p38.q0.s3,_tr.p39.q1.s8,_tr.p40.q0.s12,_tr.p17.q1.s9,_tr.p19.q1.s9,_tr.p26.q1.s9,_tr.p28.q1.s10,_tr.p29.q1.s12,_tr.p30.q1.s9,_tr.p31.q1.s9,_tr.p32.q1.s12,_tr.p34.q3.s1,_tr.p37.q1.s12,_tr.p38.q1.s3,_tr.p39.q1.s10,_tr.p40.q0.s13,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(7,39,_r7,_tr.p17.q3.s8,_tr.p19.q3.s8,_tr.p26.q3.s8,_tr.p28.q0.s11,_tr.p29.q0.s13,_tr.p30.q1.s12,_tr.p31.q3.s8,_tr.p32.q1.s9,_tr.p34.q3.s8,_tr.p37.q0.s14,_tr.p38.q0.s7,_tr.p39.q1.s9,_tr.p40.q0.s14,_tr.p17.q3.s9,_tr.p19.q3.s9,_tr.p26.q3.s9,_tr.p28.q1.s11,_tr.p29.q1.s13,_tr.p30.q1.s13,_tr.p31.q3.s9,_tr.p32.q1.s13,_tr.p34.q3.s9,_tr.p37.q1.s14,_tr.p38.q1.s7,_tr.p39.q1.s11,_tr.p40.q0.s15,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);d4_flip_b(&_lq,27u);d4_flip_b(&_lq,28u);d4_flip_b(&_lq,29u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(8,40,_r8,_tr.p17.q0.s4,_tr.p19.q0.s4,_tr.p26.q0.s4,_tr.p28.q0.s4,_tr.p29.q2.s0,_tr.p30.q2.s0,_tr.p31.q0.s4,_tr.p32.q2.s0,_tr.p34.q0.s4,_tr.p37.q0.s1,_tr.p38.q0.s8,_tr.p39.q2.s0,_tr.p40.q2.s0,_tr.p17.q0.s5,_tr.p19.q0.s5,_tr.p26.q0.s5,_tr.p28.q1.s4,_tr.p29.q3.s0,_tr.p30.q2.s1,_tr.p31.q0.s5,_tr.p32.q2.s4,_tr.p34.q0.s5,_tr.p37.q1.s1,_tr.p38.q1.s8,_tr.p39.q2.s2,_tr.p40.q2.s1,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(9,41,_r9,_tr.p17.q2.s4,_tr.p19.q2.s4,_tr.p26.q2.s4,_tr.p28.q0.s5,_tr.p29.q2.s1,_tr.p30.q2.s4,_tr.p31.q2.s4,_tr.p32.q2.s1,_tr.p34.q0.s12,_tr.p37.q0.s3,_tr.p38.q0.s12,_tr.p39.q2.s1,_tr.p40.q2.s2,_tr.p17.q2.s5,_tr.p19.q2.s5,_tr.p26.q2.s5,_tr.p28.q1.s5,_tr.p29.q3.s1,_tr.p30.q2.s5,_tr.p31.q2.s5,_tr.p32.q2.s5,_tr.p34.q0.s13,_tr.p37.q1.s3,_tr.p38.q1.s12,_tr.p39.q2.s3,_tr.p40.q2.s3,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);d4_flip_b(&_lq,27u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(10,42,_r10,_tr.p17.q1.s4,_tr.p19.q1.s4,_tr.p26.q1.s4,_tr.p28.q0.s12,_tr.p29.q2.s8,_tr.p30.q3.s0,_tr.p31.q1.s4,_tr.p32.q2.s8,_tr.p34.q2.s4,_tr.p37.q0.s9,_tr.p38.q0.s10,_tr.p39.q3.s0,_tr.p40.q2.s4,_tr.p17.q1.s5,_tr.p19.q1.s5,_tr.p26.q1.s5,_tr.p28.q1.s12,_tr.p29.q3.s8,_tr.p30.q3.s1,_tr.p31.q1.s5,_tr.p32.q2.s12,_tr.p34.q2.s5,_tr.p37.q1.s9,_tr.p38.q1.s10,_tr.p39.q3.s2,_tr.p40.q2.s5,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(11,43,_r11,_tr.p17.q3.s4,_tr.p19.q3.s4,_tr.p26.q3.s4,_tr.p28.q0.s13,_tr.p29.q2.s9,_tr.p30.q3.s4,_tr.p31.q3.s4,_tr.p32.q2.s9,_tr.p34.q2.s12,_tr.p37.q0.s11,_tr.p38.q0.s14,_tr.p39.q3.s1,_tr.p40.q2.s6,_tr.p17.q3.s5,_tr.p19.q3.s5,_tr.p26.q3.s5,_tr.p28.q1.s13,_tr.p29.q3.s9,_tr.p30.q3.s5,_tr.p31.q3.s5,_tr.p32.q2.s13,_tr.p34.q2.s13,_tr.p37.q1.s11,_tr.p38.q1.s14,_tr.p39.q3.s3,_tr.p40.q2.s7,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);d4_flip_b(&_lq,27u);d4_flip_b(&_lq,28u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(12,44,_r12,_tr.p17.q0.s12,_tr.p19.q0.s12,_tr.p26.q0.s12,_tr.p28.q0.s6,_tr.p29.q2.s4,_tr.p30.q2.s8,_tr.p31.q0.s12,_tr.p32.q3.s0,_tr.p34.q1.s4,_tr.p37.q0.s5,_tr.p38.q0.s9,_tr.p39.q2.s8,_tr.p40.q2.s8,_tr.p17.q0.s13,_tr.p19.q0.s13,_tr.p26.q0.s13,_tr.p28.q1.s6,_tr.p29.q3.s4,_tr.p30.q2.s9,_tr.p31.q0.s13,_tr.p32.q3.s4,_tr.p34.q1.s5,_tr.p37.q1.s5,_tr.p38.q1.s9,_tr.p39.q2.s10,_tr.p40.q2.s9,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(13,45,_r13,_tr.p17.q2.s12,_tr.p19.q2.s12,_tr.p26.q2.s12,_tr.p28.q0.s7,_tr.p29.q2.s5,_tr.p30.q2.s12,_tr.p31.q2.s12,_tr.p32.q3.s1,_tr.p34.q1.s12,_tr.p37.q0.s7,_tr.p38.q0.s13,_tr.p39.q2.s9,_tr.p40.q2.s10,_tr.p17.q2.s13,_tr.p19.q2.s13,_tr.p26.q2.s13,_tr.p28.q1.s7,_tr.p29.q3.s5,_tr.p30.q2.s13,_tr.p31.q2.s13,_tr.p32.q3.s5,_tr.p34.q1.s13,_tr.p37.q1.s7,_tr.p38.q1.s13,_tr.p39.q2.s11,_tr.p40.q2.s11,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);d4_flip_b(&_lq,27u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(14,46,_r14,_tr.p17.q1.s12,_tr.p19.q1.s12,_tr.p26.q1.s12,_tr.p28.q0.s14,_tr.p29.q2.s12,_tr.p30.q3.s8,_tr.p31.q1.s12,_tr.p32.q3.s8,_tr.p34.q3.s4,_tr.p37.q0.s13,_tr.p38.q0.s11,_tr.p39.q3.s8,_tr.p40.q2.s12,_tr.p17.q1.s13,_tr.p19.q1.s13,_tr.p26.q1.s13,_tr.p28.q1.s14,_tr.p29.q3.s12,_tr.p30.q3.s9,_tr.p31.q1.s13,_tr.p32.q3.s12,_tr.p34.q3.s5,_tr.p37.q1.s13,_tr.p38.q1.s11,_tr.p39.q3.s10,_tr.p40.q2.s13,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(15,47,_r15,_tr.p17.q3.s12,_tr.p19.q3.s12,_tr.p26.q3.s12,_tr.p28.q0.s15,_tr.p29.q2.s13,_tr.p30.q3.s12,_tr.p31.q3.s12,_tr.p32.q3.s9,_tr.p34.q3.s12,_tr.p37.q0.s15,_tr.p38.q0.s15,_tr.p39.q3.s9,_tr.p40.q2.s14,_tr.p17.q3.s13,_tr.p19.q3.s13,_tr.p26.q3.s13,_tr.p28.q1.s15,_tr.p29.q3.s13,_tr.p30.q3.s13,_tr.p31.q3.s13,_tr.p32.q3.s13,_tr.p34.q3.s13,_tr.p37.q1.s15,_tr.p38.q1.s15,_tr.p39.q3.s11,_tr.p40.q2.s15,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);d4_flip_b(&_lq,27u);d4_flip_b(&_lq,28u);d4_flip_b(&_lq,29u);d4_flip_b(&_lq,30u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(16,48,_r16,_tr.p17.q0.s2,_tr.p19.q0.s2,_tr.p26.q0.s2,_tr.p28.q2.s0,_tr.p29.q0.s2,_tr.p30.q0.s2,_tr.p31.q0.s2,_tr.p32.q0.s2,_tr.p34.q0.s2,_tr.p37.q2.s0,_tr.p38.q2.s0,_tr.p39.q0.s4,_tr.p40.q1.s0,_tr.p17.q0.s3,_tr.p19.q0.s3,_tr.p26.q0.s3,_tr.p28.q3.s0,_tr.p29.q1.s2,_tr.p30.q0.s3,_tr.p31.q0.s3,_tr.p32.q0.s6,_tr.p34.q0.s3,_tr.p37.q3.s0,_tr.p38.q3.s0,_tr.p39.q0.s6,_tr.p40.q1.s1,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(17,49,_r17,_tr.p17.q2.s2,_tr.p19.q2.s2,_tr.p26.q2.s2,_tr.p28.q2.s1,_tr.p29.q0.s3,_tr.p30.q0.s6,_tr.p31.q2.s2,_tr.p32.q0.s3,_tr.p34.q0.s10,_tr.p37.q2.s2,_tr.p38.q2.s4,_tr.p39.q0.s5,_tr.p40.q1.s2,_tr.p17.q2.s3,_tr.p19.q2.s3,_tr.p26.q2.s3,_tr.p28.q3.s1,_tr.p29.q1.s3,_tr.p30.q0.s7,_tr.p31.q2.s3,_tr.p32.q0.s7,_tr.p34.q0.s11,_tr.p37.q3.s2,_tr.p38.q3.s4,_tr.p39.q0.s7,_tr.p40.q1.s3,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);d4_flip_b(&_lq,27u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(18,50,_r18,_tr.p17.q1.s2,_tr.p19.q1.s2,_tr.p26.q1.s2,_tr.p28.q2.s8,_tr.p29.q0.s10,_tr.p30.q1.s2,_tr.p31.q1.s2,_tr.p32.q0.s10,_tr.p34.q2.s2,_tr.p37.q2.s8,_tr.p38.q2.s2,_tr.p39.q1.s4,_tr.p40.q1.s4,_tr.p17.q1.s3,_tr.p19.q1.s3,_tr.p26.q1.s3,_tr.p28.q3.s8,_tr.p29.q1.s10,_tr.p30.q1.s3,_tr.p31.q1.s3,_tr.p32.q0.s14,_tr.p34.q2.s3,_tr.p37.q3.s8,_tr.p38.q3.s2,_tr.p39.q1.s6,_tr.p40.q1.s5,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(19,51,_r19,_tr.p17.q3.s2,_tr.p19.q3.s2,_tr.p26.q3.s2,_tr.p28.q2.s9,_tr.p29.q0.s11,_tr.p30.q1.s6,_tr.p31.q3.s2,_tr.p32.q0.s11,_tr.p34.q2.s10,_tr.p37.q2.s10,_tr.p38.q2.s6,_tr.p39.q1.s5,_tr.p40.q1.s6,_tr.p17.q3.s3,_tr.p19.q3.s3,_tr.p26.q3.s3,_tr.p28.q3.s9,_tr.p29.q1.s11,_tr.p30.q1.s7,_tr.p31.q3.s3,_tr.p32.q0.s15,_tr.p34.q2.s11,_tr.p37.q3.s10,_tr.p38.q3.s6,_tr.p39.q1.s7,_tr.p40.q1.s7,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);d4_flip_b(&_lq,27u);d4_flip_b(&_lq,28u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(20,52,_r20,_tr.p17.q0.s10,_tr.p19.q0.s10,_tr.p26.q0.s10,_tr.p28.q2.s2,_tr.p29.q0.s6,_tr.p30.q0.s10,_tr.p31.q0.s10,_tr.p32.q1.s2,_tr.p34.q1.s2,_tr.p37.q2.s4,_tr.p38.q2.s1,_tr.p39.q0.s12,_tr.p40.q1.s8,_tr.p17.q0.s11,_tr.p19.q0.s11,_tr.p26.q0.s11,_tr.p28.q3.s2,_tr.p29.q1.s6,_tr.p30.q0.s11,_tr.p31.q0.s11,_tr.p32.q1.s6,_tr.p34.q1.s3,_tr.p37.q3.s4,_tr.p38.q3.s1,_tr.p39.q0.s14,_tr.p40.q1.s9,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(21,53,_r21,_tr.p17.q2.s10,_tr.p19.q2.s10,_tr.p26.q2.s10,_tr.p28.q2.s3,_tr.p29.q0.s7,_tr.p30.q0.s14,_tr.p31.q2.s10,_tr.p32.q1.s3,_tr.p34.q1.s10,_tr.p37.q2.s6,_tr.p38.q2.s5,_tr.p39.q0.s13,_tr.p40.q1.s10,_tr.p17.q2.s11,_tr.p19.q2.s11,_tr.p26.q2.s11,_tr.p28.q3.s3,_tr.p29.q1.s7,_tr.p30.q0.s15,_tr.p31.q2.s11,_tr.p32.q1.s7,_tr.p34.q1.s11,_tr.p37.q3.s6,_tr.p38.q3.s5,_tr.p39.q0.s15,_tr.p40.q1.s11,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);d4_flip_b(&_lq,27u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(22,54,_r22,_tr.p17.q1.s10,_tr.p19.q1.s10,_tr.p26.q1.s10,_tr.p28.q2.s10,_tr.p29.q0.s14,_tr.p30.q1.s10,_tr.p31.q1.s10,_tr.p32.q1.s10,_tr.p34.q3.s2,_tr.p37.q2.s12,_tr.p38.q2.s3,_tr.p39.q1.s12,_tr.p40.q1.s12,_tr.p17.q1.s11,_tr.p19.q1.s11,_tr.p26.q1.s11,_tr.p28.q3.s10,_tr.p29.q1.s14,_tr.p30.q1.s11,_tr.p31.q1.s11,_tr.p32.q1.s14,_tr.p34.q3.s3,_tr.p37.q3.s12,_tr.p38.q3.s3,_tr.p39.q1.s14,_tr.p40.q1.s13,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(23,55,_r23,_tr.p17.q3.s10,_tr.p19.q3.s10,_tr.p26.q3.s10,_tr.p28.q2.s11,_tr.p29.q0.s15,_tr.p30.q1.s14,_tr.p31.q3.s10,_tr.p32.q1.s11,_tr.p34.q3.s10,_tr.p37.q2.s14,_tr.p38.q2.s7,_tr.p39.q1.s13,_tr.p40.q1.s14,_tr.p17.q3.s11,_tr.p19.q3.s11,_tr.p26.q3.s11,_tr.p28.q3.s11,_tr.p29.q1.s15,_tr.p30.q1.s15,_tr.p31.q3.s11,_tr.p32.q1.s15,_tr.p34.q3.s11,_tr.p37.q3.s14,_tr.p38.q3.s7,_tr.p39.q1.s15,_tr.p40.q1.s15,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);d4_flip_b(&_lq,27u);d4_flip_b(&_lq,28u);d4_flip_b(&_lq,29u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(24,56,_r24,_tr.p17.q0.s6,_tr.p19.q0.s6,_tr.p26.q0.s6,_tr.p28.q2.s4,_tr.p29.q2.s2,_tr.p30.q2.s2,_tr.p31.q0.s6,_tr.p32.q2.s2,_tr.p34.q0.s6,_tr.p37.q2.s1,_tr.p38.q2.s8,_tr.p39.q2.s4,_tr.p40.q3.s0,_tr.p17.q0.s7,_tr.p19.q0.s7,_tr.p26.q0.s7,_tr.p28.q3.s4,_tr.p29.q3.s2,_tr.p30.q2.s3,_tr.p31.q0.s7,_tr.p32.q2.s6,_tr.p34.q0.s7,_tr.p37.q3.s1,_tr.p38.q3.s8,_tr.p39.q2.s6,_tr.p40.q3.s1,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(25,57,_r25,_tr.p17.q2.s6,_tr.p19.q2.s6,_tr.p26.q2.s6,_tr.p28.q2.s5,_tr.p29.q2.s3,_tr.p30.q2.s6,_tr.p31.q2.s6,_tr.p32.q2.s3,_tr.p34.q0.s14,_tr.p37.q2.s3,_tr.p38.q2.s12,_tr.p39.q2.s5,_tr.p40.q3.s2,_tr.p17.q2.s7,_tr.p19.q2.s7,_tr.p26.q2.s7,_tr.p28.q3.s5,_tr.p29.q3.s3,_tr.p30.q2.s7,_tr.p31.q2.s7,_tr.p32.q2.s7,_tr.p34.q0.s15,_tr.p37.q3.s3,_tr.p38.q3.s12,_tr.p39.q2.s7,_tr.p40.q3.s3,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);d4_flip_b(&_lq,27u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(26,58,_r26,_tr.p17.q1.s6,_tr.p19.q1.s6,_tr.p26.q1.s6,_tr.p28.q2.s12,_tr.p29.q2.s10,_tr.p30.q3.s2,_tr.p31.q1.s6,_tr.p32.q2.s10,_tr.p34.q2.s6,_tr.p37.q2.s9,_tr.p38.q2.s10,_tr.p39.q3.s4,_tr.p40.q3.s4,_tr.p17.q1.s7,_tr.p19.q1.s7,_tr.p26.q1.s7,_tr.p28.q3.s12,_tr.p29.q3.s10,_tr.p30.q3.s3,_tr.p31.q1.s7,_tr.p32.q2.s14,_tr.p34.q2.s7,_tr.p37.q3.s9,_tr.p38.q3.s10,_tr.p39.q3.s6,_tr.p40.q3.s5,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(27,59,_r27,_tr.p17.q3.s6,_tr.p19.q3.s6,_tr.p26.q3.s6,_tr.p28.q2.s13,_tr.p29.q2.s11,_tr.p30.q3.s6,_tr.p31.q3.s6,_tr.p32.q2.s11,_tr.p34.q2.s14,_tr.p37.q2.s11,_tr.p38.q2.s14,_tr.p39.q3.s5,_tr.p40.q3.s6,_tr.p17.q3.s7,_tr.p19.q3.s7,_tr.p26.q3.s7,_tr.p28.q3.s13,_tr.p29.q3.s11,_tr.p30.q3.s7,_tr.p31.q3.s7,_tr.p32.q2.s15,_tr.p34.q2.s15,_tr.p37.q3.s11,_tr.p38.q3.s14,_tr.p39.q3.s7,_tr.p40.q3.s7,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);d4_flip_b(&_lq,27u);d4_flip_b(&_lq,28u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(28,60,_r28,_tr.p17.q0.s14,_tr.p19.q0.s14,_tr.p26.q0.s14,_tr.p28.q2.s6,_tr.p29.q2.s6,_tr.p30.q2.s10,_tr.p31.q0.s14,_tr.p32.q3.s2,_tr.p34.q1.s6,_tr.p37.q2.s5,_tr.p38.q2.s9,_tr.p39.q2.s12,_tr.p40.q3.s8,_tr.p17.q0.s15,_tr.p19.q0.s15,_tr.p26.q0.s15,_tr.p28.q3.s6,_tr.p29.q3.s6,_tr.p30.q2.s11,_tr.p31.q0.s15,_tr.p32.q3.s6,_tr.p34.q1.s7,_tr.p37.q3.s5,_tr.p38.q3.s9,_tr.p39.q2.s14,_tr.p40.q3.s9,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(29,61,_r29,_tr.p17.q2.s14,_tr.p19.q2.s14,_tr.p26.q2.s14,_tr.p28.q2.s7,_tr.p29.q2.s7,_tr.p30.q2.s14,_tr.p31.q2.s14,_tr.p32.q3.s3,_tr.p34.q1.s14,_tr.p37.q2.s7,_tr.p38.q2.s13,_tr.p39.q2.s13,_tr.p40.q3.s10,_tr.p17.q2.s15,_tr.p19.q2.s15,_tr.p26.q2.s15,_tr.p28.q3.s7,_tr.p29.q3.s7,_tr.p30.q2.s15,_tr.p31.q2.s15,_tr.p32.q3.s7,_tr.p34.q1.s15,_tr.p37.q3.s7,_tr.p38.q3.s13,_tr.p39.q2.s15,_tr.p40.q3.s11,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);d4_flip_b(&_lq,27u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(30,62,_r30,_tr.p17.q1.s14,_tr.p19.q1.s14,_tr.p26.q1.s14,_tr.p28.q2.s14,_tr.p29.q2.s14,_tr.p30.q3.s10,_tr.p31.q1.s14,_tr.p32.q3.s10,_tr.p34.q3.s6,_tr.p37.q2.s13,_tr.p38.q2.s11,_tr.p39.q3.s12,_tr.p40.q3.s12,_tr.p17.q1.s15,_tr.p19.q1.s15,_tr.p26.q1.s15,_tr.p28.q3.s14,_tr.p29.q3.s14,_tr.p30.q3.s11,_tr.p31.q1.s15,_tr.p32.q3.s14,_tr.p34.q3.s7,_tr.p37.q3.s13,_tr.p38.q3.s11,_tr.p39.q3.s14,_tr.p40.q3.s13,out_var,cb_stmt);\
d4_flip_b(&_lq,26u);_lq1=_lq;d4_flip_b(&_lq1,31u);\
_D4_EVP(31,63,_r31,_tr.p17.q3.s14,_tr.p19.q3.s14,_tr.p26.q3.s14,_tr.p28.q2.s15,_tr.p29.q2.s15,_tr.p30.q3.s14,_tr.p31.q3.s14,_tr.p32.q3.s11,_tr.p34.q3.s14,_tr.p37.q2.s15,_tr.p38.q2.s15,_tr.p39.q3.s13,_tr.p40.q3.s14,_tr.p17.q3.s15,_tr.p19.q3.s15,_tr.p26.q3.s15,_tr.p28.q3.s15,_tr.p29.q3.s15,_tr.p30.q3.s15,_tr.p31.q3.s15,_tr.p32.q3.s15,_tr.p34.q3.s15,_tr.p37.q3.s15,_tr.p38.q3.s15,_tr.p39.q3.s15,_tr.p40.q3.s15,out_var,cb_stmt);\
}while(0)
#endif
static void dv4_make_bh(const u32 w[16],d4_bh_t*bh){u32 a=SHA256_IV_0,b=SHA256_IV_1,c=SHA256_IV_2,d=SHA256_IV_3,e=SHA256_IV_4,f=SHA256_IV_5,g=SHA256_IV_6,h=SHA256_IV_7;
#define _MB(wv,kv) do{u32 _t1=h+d4_S1(e)+d4_ch(e,f,g)+(kv)+(wv);u32 _t2=d4_S0(a)+((a&(b|c))|(b&c));h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_t1+_t2;}while(0)
_MB(w[0],SHA256_K_0);_MB(w[1],SHA256_K_1);_MB(w[2],SHA256_K_2);_MB(w[3],SHA256_K_3);_MB(w[4],SHA256_K_4);_MB(w[5],SHA256_K_5);_MB(w[6],SHA256_K_6);_MB(w[7],SHA256_K_7);_MB(w[8],SHA256_K_8);_MB(w[9],SHA256_K_9);_MB(w[10],SHA256_K_10);_MB(w[11],SHA256_K_11);_MB(w[12],SHA256_K_12);_MB(w[13],SHA256_K_13);_MB(w[14],SHA256_K_14);
#undef _MB
u32 t1=h+d4_S1(e)+d4_ch(e,f,g)+SHA256_K_15,ab15=a&b;bh->a15=a;bh->b15=b;bh->c15=c;bh->e15=e;bh->f15=f;bh->g15=g;bh->a16_b0=t1+d4_S0(a)+((a&(b|c))|(b&c));bh->e16_b0=d+t1;bh->c26=d4_s0(w[11])+w[10];bh->c28=d4_s0(w[13])+w[12];bh->c29=d4_s0(w[14])+w[13];bh->c_r16=g+SHA256_K_16;bh->c_r17=f+SHA256_K_17;bh->c_r18=e+SHA256_K_18;bh->ef15_x=e^f;bh->ab15_x=a^b;bh->cr16p=bh->c_r16+ab15;bh->dr16p=c-ab15;bh->w14=w[14];}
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
g_ts_0=_k0;g_ts_1=_k1;g_ts_2=_k2;g_ts_3=_k3;g_ts_4=_k4;g_ts_5=_k5;g_ts_6=_k6;g_ts_7=_k7;g_ts_8=_k8;g_ts_9=_k9;g_ts_10=_k10;g_ts_11=_k11;g_ts_12=_k12;g_ts_13=_k13;g_ts_14=_k14;g_ts_15=_k15;g_ts_16=_k16;g_ts_17=_k17;g_ts_18=_k18;g_ts_19=_k19;g_ts_20=_k20;}LOCAL_COLD void turboshake128_init_coins(u32 c0,u32 c1,u32 c2,u32 c3,u32 c4,u32 c5,u32 c6,u32 c7){g_rng_ctr_0=0ULL;g_rng_ctr_1=0ULL;g_rng_ctr_2=0ULL;g_rng_ctr_3=0ULL;g_rng_root_0=(u64)c0|((u64)c1<<32u);
g_rng_root_1=(u64)c2|((u64)c3<<32u);g_rng_root_2=(u64)c4|((u64)c5<<32u);g_rng_root_3=(u64)c6|((u64)c7<<32u);}LOCAL_COLD void turboshake128_block_1344(void){u64 c0=g_rng_ctr_0,c1=g_rng_ctr_1,c2=g_rng_ctr_2,c3=g_rng_ctr_3;u64 n0=c0+1ULL;u64 z0=(u64)(n0==0ULL);u64 n1=c1+z0;u64 z1=z0&(u64)(n1==0ULL);u64 n2=c2+z1;u64 z2=z1&(u64)(n2==0ULL);u64 n3=c3+z2;g_rng_ctr_0=n0;g_rng_ctr_1=n1;g_rng_ctr_2=n2;g_rng_ctr_3=n3;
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
state8_t out;out.w[0]=cv.w[0]+a;out.w[1]=cv.w[1]+b;out.w[2]=cv.w[2]+c;out.w[3]=cv.w[3]+d;out.w[4]=cv.w[4]+e;out.w[5]=cv.w[5]+f;out.w[6]=cv.w[6]+g;out.w[7]=cv.w[7]+h;return out;}ALWAYS_INLINE void store_u32_be(u8*dst,u32 v){dst[0]=(u8)(v>>24u);dst[1]=(u8)(v>>16u);dst[2]=(u8)(v>>8u);dst[3]=(u8)(v);}typedef struct{u32 cEL12,cER12,cAL8,cAR8,EL11_cL,EL11_cR,ne14L,ne14R;u32 bA7L,bA7R,a109xL,a109xR;u32 AL9,AR9,EL13,ER13,rhs15,rinv;}r42v5g_outer_t;typedef struct{u32 a1p,a1q,a2p,a2q;
u32 e1p,e1q,e2p,e2q;u32 CA1,CA2,CE1,CE2;u32 rhs;}lsbeq_t;typedef struct{u32 a1_mb,a1_mx,a2_mb,a2_mx;u32 e1_cb,e1_ce,e2_cb,e2_ce;u32 ca1,ca2,ce1,ce2,rhs;u64 cur;}bw_stream_t;typedef struct{u32 ok,w,cap_hit;}root1_t;typedef struct{u32 ok,card,wit,m_fix,v_fix;}f7_res_t;typedef struct{u32 ok;u32 L17[8];}v5_core_chk_t;typedef struct{u64 hm_lo,hm_hi;u32 any;}chk128_res_t;
ALWAYS_INLINE u32 bool_bit_flip1(u32 b){return b^1u;}ALWAYS_INLINE u32 bool_inc15(u32 x){return(x+1u)&0x7FFFu;}ALWAYS_INLINE u32 bool_inc16(u32 x){return(x+1u)&0xFFFFu;}ALWAYS_INLINE u32 bool_lfsr4(u32 x){return((x<<1u)&0xEu)|(((x>>3u)^(x>>2u))&1u);}ALWAYS_INLINE u32 bool_eq4_1(u32 x){return(x&1u)&~((x>>1u)|(x>>2u)|(x>>3u));}ALWAYS_INLINE u32 bool_inc14(u32 x){return(x+1u)&0x3FFFu;}ALWAYS_INLINE u32 bool_S0_64(u32 x){return S0(x);}
ALWAYS_INLINE u32 bool_S1_64(u32 x){return S1(x);}
static u32 g_f14_ca1,g_f14_ca2,g_f14_ce1,g_f14_ce2;static u32 g_f14_mar_b,g_f14_mar_x,g_f14_mal_b,g_f14_mal_x;static u32 g_f14_cer_b,g_f14_cer_e,g_f14_cel_b,g_f14_cel_e,g_f14_rhs14;static u32 g_f14_AL8,g_f14_AR8,g_f14_EL12,g_f14_ER12;static u32 g_f14_T1_11_L,g_f14_T1_11_R,g_f14_EL11_b,g_f14_ER11_b,g_f14_cw15,g_f14_cw16,g_f14_win_w14;
#define BOR3(bi,x,u) ((bi) ^ (((x) ^ 1u) & ((u) ^ (bi))))
#define BOR3_K(u,cs,eb,k) (((u) & (cs)) | (((eb) ^ 1u) & (k)))
#define ADD3(a,b,x,c) (((a) & (b)) | ((x) & (c)))
#define ADD3_K(a,cs,e,k) (((a) & (cs)) | ((e) & (k)))
ALWAYS_INLINE u32 bool_el15_from_er15(u32 er15){return er15^g_pp_de15_xor;}ALWAYS_INLINE u32 bool_s1_el15_from_er15(u32 s1_er15){return s1_er15^g_pp_s1_de15_xor;}ALWAYS_INLINE u32 bool_inc19(u32 x){return(x+1u)&0x7FFFFu;}ALWAYS_INLINE u32 bool_inc28(u32 x){return(x+1u)&0xFFFFFFFu;}ALWAYS_INLINE u32 bool_inc29(u32 x){return(x+1u)&0x1FFFFFFFu;}ALWAYS_INLINE u64 bool_inc36(u64 x){return(x+1ULL)&0xFFFFFFFFFULL;}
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
return(st.cur!=0ULL)?1u:0u;}LOCAL_NOINLINE u32 extract_lsbeq_fiber(lsbeq_t eq,u32 fmode,w256_u32_t*out_w,u32 out_cap,u32 d_max,u32 max_iters){u32 a1_mb_w=eq.a1p&eq.a1q,a1_mx_w=eq.a1p^eq.a1q;u32 a2_mb_w=eq.a2p&eq.a2q,a2_mx_w=eq.a2p^eq.a2q;u32 e1_cb_w=eq.e1p&eq.e1q,e1_ce_w=~eq.e1p;u32 e2_cb_w=eq.e2p&eq.e2q,e2_ce_w=~eq.e2p;u32 ca1_w=eq.CA1,ca2_w=eq.CA2,ce1_w=eq.CE1,ce2_w=eq.CE2,rhs_w=eq.rhs;u64 cur=1ULL<<32u,ext_reach_32=0ULL,ext_valid_32=0ULL;g_ext_reach[0].v=cur;
for(u32 b=0u;b<32u;b++){
u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;u32 E_lanes=(u32)(cur&0xFFFFULL)|(u32)((cur>>16u)&0xFFFF0000ULL);u32 O_lanes=(u32)((cur>>16u)&0xFFFFULL)|(u32)((cur>>32u)&0xFFFF0000ULL);u32 br_m=br_?0xFFFFu:0u;u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u;u32 A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u;u32 B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u;
u32 C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u;u32 D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;cur=bw_lsb_step_u32(E_lanes,O_lanes,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)|bw_lsb_step_u32(E_lanes,O_lanes,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);if(b<31u){g_ext_reach[b+1u].v=cur;}else{ext_reach_32=cur;}
if(!cur)return 0u;
a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);}u64 vnext=ext_reach_32;ext_valid_32=vnext;
for(u32 step=0u;step<32u;step++){
u32 b=31u-step;a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);u32 ba1_=ca1_w&1u,ba2_=ca2_w&1u,be1_=ce1_w&1u,be2_=ce2_w&1u,br_=rhs_w&1u;u32 br_m=br_?0xFFFFu:0u;u32 a1_mx=(a1_mx_w&1u)?0xFFFFu:0u;
u32 A0=(a1_mb_w&1u)?0xFFFFu:(a1_mx&(ba1_?0x00FFu:0xFF00u));u32 e2_ce=(e2_ce_w&1u)?0xFFFFu:0u;u32 B0=(e2_cb_w&1u)?0xFFFFu:(e2_ce&(be2_?0x5555u:0xAAAAu));u32 a2_mx=(a2_mx_w&1u)?0xFFFFu:0u;u32 C0=(~((a2_mb_w&1u)?0xFFFFu:(a2_mx&(ba2_?0x0F0Fu:0xF0F0u))))&0xFFFFu;u32 e1_ce=(e1_ce_w&1u)?0xFFFFu:0u;u32 D0=(~((e1_cb_w&1u)?0xFFFFu:(e1_ce&(be1_?0x3333u:0xCCCCu))))&0xFFFFu;u64 rev=bw_lsb_rev_step_u32(vnext,A0,B0,C0,D0,br_m,ba1_,ba2_,be1_,be2_,0u)
|bw_lsb_rev_step_u32(vnext,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce,br_m,ba1_,ba2_,be1_,be2_,1u);vnext=g_ext_reach[b].v&rev;g_ext_valid[b].v=vnext;}
if((g_ext_valid[0].v&(1ULL<<32u))==0ULL)return 0u;
u32 sp=0u,acc=0u,vis=0u,cnt=0u,high_deg=0u;g_ext_stk_su[0].v=2u;
for(u32 iter=0u;iter<max_iters&&sp<=32u;iter++){
if(fmode==13u){if(g_win_f13_it_hi>P1_CAP_F13_IT_HI||(g_win_f13_it_hi==P1_CAP_F13_IT_HI&&g_win_f13_it_lo>=P1_CAP_F13_IT_LO)){high_deg=1u;break;}g_win_f13_it_lo++;if(!g_win_f13_it_lo)g_win_f13_it_hi++;}
else{if(g_win_f12_it_hi>P1_CAP_F12_IT_HI||(g_win_f12_it_hi==P1_CAP_F12_IT_HI&&g_win_f12_it_lo>=P1_CAP_F12_IT_LO)){high_deg=1u;break;}g_win_f12_it_lo++;if(!g_win_f12_it_lo)g_win_f12_it_hi++;}
if(sp==32u){
if(vis>=d_max){high_deg=1u;break;}
if(fmode==13u){if(g_win_f13_vis_hi>P1_CAP_F13_VIS_HI||(g_win_f13_vis_hi==P1_CAP_F13_VIS_HI&&g_win_f13_vis_lo>=P1_CAP_F13_VIS_LO)){high_deg=1u;break;}g_win_f13_vis_lo++;if(!g_win_f13_vis_lo)g_win_f13_vis_hi++;}
else{if(g_win_f12_vis>=P1_CAP_F12_VIS){high_deg=1u;break;}g_win_f12_vis++;}
vis++;u32 w=0u-acc;u32 ok=0u;
if(fmode==13u){
ok=(((ds0_add(w,g_pp_d13[g_p1_d13_id])+g_p1_dw12)&P1_FIBER_MASK)==0u)?1u:0u;}else if(fmode==12u){ok=(((ds0_add(w,g_p1_dw12)+g_p1_dw11-B31_DK)&P1_FIBER_MASK)==0u)?1u:0u;}
if(ok&&cnt<out_cap)out_w[cnt++].v=w;
sp--;acc<<=1u;a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);continue;}u32 packed=(u32)g_ext_stk_su[sp].v;u32 u=packed>>6u;
if(u>=2u){
sp--;
if(sp<=32u){
acc<<=1u;a1_mb_w=rl32_1(a1_mb_w);a1_mx_w=rl32_1(a1_mx_w);a2_mb_w=rl32_1(a2_mb_w);a2_mx_w=rl32_1(a2_mx_w);e1_cb_w=rl32_1(e1_cb_w);e1_ce_w=rl32_1(e1_ce_w);e2_cb_w=rl32_1(e2_cb_w);e2_ce_w=rl32_1(e2_ce_w);ca1_w=rl32_1(ca1_w);ca2_w=rl32_1(ca2_w);ce1_w=rl32_1(ce1_w);ce2_w=rl32_1(ce2_w);rhs_w=rl32_1(rhs_w);}continue;}u32 s=packed&63u;g_ext_stk_su[sp].v=(u8)(((u+1u)<<6u)|s);u32 c_a1=(s>>5u)&1u,c_a2=(s>>4u)&1u,c_e1=(s>>3u)&1u,c_e2=(s>>2u)&1u;
u32 sa1=(ca1_w&1u)+u+c_a1,sa2=(ca2_w&1u)+u+c_a2;u32 se1=(ce1_w&1u)+u+c_e1,se2=(ce2_w&1u)+u+c_e2;u32 sum_u=6u+(s&3u)+((a1_mb_w&1u)^((a1_mx_w&1u)&(sa1&1u)))+((e2_cb_w&1u)^((e2_ce_w&1u)&(se2&1u)))-((a2_mb_w&1u)^((a2_mx_w&1u)&(sa2&1u)))-((e1_cb_w&1u)^((e1_ce_w&1u)&(se1&1u)))-(rhs_w&1u);
if((sum_u&1u)==0u){
u32 nceq=((sum_u>>1u)-2u)&3u;u32 lane=((sa1>>1u)<<3u)|((sa2>>1u)<<2u)|((se1>>1u)<<1u)|(se2>>1u);u32 sw=(nceq<<4u)|lane; u64 _ev_nxt=(sp<31u)?g_ext_valid[sp+1u].v:ext_valid_32;
if(bit_u64_const(_ev_nxt,sw)){
sp++;if(sp<32u){g_ext_stk_su[sp].v=(u8)((lane<<2u)|nceq);}acc=(acc>>1u)|(u<<31u);a1_mb_w=rr32_1(a1_mb_w);a1_mx_w=rr32_1(a1_mx_w);a2_mb_w=rr32_1(a2_mb_w);a2_mx_w=rr32_1(a2_mx_w);e1_cb_w=rr32_1(e1_cb_w);e1_ce_w=rr32_1(e1_ce_w);e2_cb_w=rr32_1(e2_cb_w);e2_ce_w=rr32_1(e2_ce_w);ca1_w=rr32_1(ca1_w);ca2_w=rr32_1(ca2_w);ce1_w=rr32_1(ce1_w);ce2_w=rr32_1(ce2_w);rhs_w=rr32_1(rhs_w);}}}
if(high_deg||sp<=32u)return 0u;
return cnt;}
LOCAL_NOINLINE u32 find_rch_all(u32 er_a,u32 er_b,u32 el_a,u32 el_b,u32 cer_md,u32 cel,u32 rhs,u32 dW,u32 ytgt,w256_u32_t*out_w,u32 out_cap){
u32 ec1=el_a&el_b,ee1=~el_a,ec2=er_a&er_b,ee2=~er_a; u8 dp[33] __attribute__((aligned(32))),val[33] __attribute__((aligned(32))),stk_s[33] __attribute__((aligned(32))),stk_w[33] __attribute__((aligned(32))); u32 stk_a[33] __attribute__((aligned(32))); u32 cnt=0u; dp[0]=1u;
for(u32 i=0u;i<32u;i++){
u32 cur=(u32)dp[i],nxt=0u;u32 cr=(cer_md>>i)&1u,cl=(cel>>i)&1u;u32 c2=(ec2>>i)&1u,e2=(ee2>>i)&1u;u32 c1=(ec1>>i)&1u,e1=(ee1>>i)&1u;u32 rh=(rhs>>i)&1u;
for(u32 s=0u;s<8u;s++){
if(((cur>>s)&1u)==0u)continue;
u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 tR=cr-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=cl-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=c2^(e2&uR),chL=c1^(e1&uL),tS=chR-chL-br;
if((tS&1u)==rh){u32 nbr=(tS>>31u)&1u;nxt|=1u<<((nbR<<2u)|(nbL<<1u)|nbr);}}}
dp[i+1u]=(u8)nxt;if(nxt==0u)return 0u;}
val[32]=dp[32];
for(u32 bk=0u;bk<32u;bk++){
u32 i=31u-bk,cur=(u32)dp[i],vn=(u32)val[i+1u],v=0u;u32 cr=(cer_md>>i)&1u,cl=(cel>>i)&1u;u32 c2=(ec2>>i)&1u,e2=(ee2>>i)&1u;u32 c1=(ec1>>i)&1u,e1=(ee1>>i)&1u;u32 rh=(rhs>>i)&1u;
for(u32 s=0u;s<8u;s++){
if(((cur>>s)&1u)==0u)continue;
u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u;
for(u32 wb=0u;wb<2u;wb++){
u32 tR=cr-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u;u32 tL=cl-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u;u32 chR=c2^(e2&uR),chL=c1^(e1&uL),tS=chR-chL-br;
if((tS&1u)==rh){u32 nbr=(tS>>31u)&1u;u32 ns=(nbR<<2u)|(nbL<<1u)|nbr;if(((vn>>ns)&1u)!=0u){v|=1u<<s;break;}}}}
val[i]=(u8)v;}
if(val[0]==0u)return 0u;
u32 sp=0u;stk_s[0]=0u;stk_w[0]=0u;stk_a[0]=0u;
for(;;){
if(g_win_rch_hi>=P1_CAP_RCH_HI||cnt>=out_cap)return cnt;
g_win_rch_lo++;if(g_win_rch_lo==0ULL)g_win_rch_hi++;
if(sp==32u){
u32 w=stk_a[32];
if(((ds0_add(w,dW)-ytgt)&P1_FIBER_MASK)==0u){out_w[cnt++].v=w;if(cnt>=out_cap)return cnt;}
if(sp==0u)return cnt;
sp--;continue;}
u32 wb=(u32)stk_w[sp];
if(wb>=2u){if(sp==0u)return cnt;sp--;continue;}
stk_w[sp]=(u8)(wb+1u);u32 s=(u32)stk_s[sp];u32 bR=(s>>2u)&1u,bL=(s>>1u)&1u,br=s&1u; u32 tR=((cer_md>>sp)&1u)-wb-bR,uR=tR&1u,nbR=(tR>>31u)&1u; u32 tL=((cel>>sp)&1u)-wb-bL,uL=tL&1u,nbL=(tL>>31u)&1u; u32 chR=((ec2>>sp)&1u)^(((ee2>>sp)&1u)&uR);u32 chL=((ec1>>sp)&1u)^(((ee1>>sp)&1u)&uL);u32 tS=chR-chL-br;
if((tS&1u)==((rhs>>sp)&1u)){
u32 nbr=(tS>>31u)&1u;u32 ns=(nbR<<2u)|(nbL<<1u)|nbr;
if((((u32)val[sp+1u]>>ns)&1u)!=0u){stk_s[sp+1u]=(u8)ns;stk_w[sp+1u]=0u;stk_a[sp+1u]=stk_a[sp]|(wb<<sp);sp++;}}}}LOCAL_NOINLINE u32 scan_ch_s0_all(u32 ERa,u32 ERb,u32 ELa,u32 ELb,u32 CER,u32 CEL,u32 dW,u32 K_tgt,u32 start_lo,w256_u32_t*out_w,u32 out_cap){u32 cR=ERa&ERb,mR=~ERa,cL=ELa&ELb,mL=~ELa;u32 dW_lo18=dW&0x3FFFFu;u32 dw_sh=dW>>18u,k_sh=K_tgt;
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
u32 prev_acc=g_s3_stk_acc[sp].v;sp++;g_s3_stk_st[sp].v=(u8)ns;g_s3_stk_u[sp].v=0u;g_s3_stk_acc[sp].v=(prev_acc>>1u)|(wb<<31u);}}}}}return n_found;}LOCAL_NOINLINE u32 pp_find_ds0_wit_exact(u32 d,u32 T);
ALWAYS_INLINE u64 v103_c7_s11(u32 si){
return (si==0u)?2097152ULL:((si<=2u)?262144ULL:((si<=4u)?33312ULL:((si==5u)?16384ULL:16388ULL))); }
LOCAL_NOINLINE f7_res_t count_f7_v16(u32 d7,u32 b01,u32 si){
f7_res_t res={0u,0u,0u,0u,0u};
if(si>=R42_NSH)return res;
u32 idx=b01*R42_NSH+si,sh=g_pp_tsh_sh[idx];
if(si==0u){if(d7!=0u)return res;res.ok=1u;res.wit=0u;res.card=g_pp_tsh_w6[idx];res.m_fix=0u;return res;}
if(si==1u||si==2u){
if(d7!=4u&&d7!=0xFFFFFFFCu)return res;
u32 b2=(d7>>31u)&1u; u32 w7=(b2<<2u)|((((sh>>17u)&1u)^b2)<<19u)|((((sh>>31u)&1u)^b2)<<13u);
if(ds0_add(w7,d7)!=sh)return res;
res.ok=1u;res.wit=w7;res.card=g_pp_tsh_w6[idx];res.m_fix=0u;return res; }
u32 okm=0u;
if(si==3u||si==4u){
for(u32 p=0u;p<8u;p++){u32 m=((p&3u)<<1u)|(p>>2u);u32 dm=((m&1u)?(0u-(1u<<26u)):(1u<<26u))+((m&2u)?(0u-(1u<<22u)):(1u<<22u))+((m&4u)?(0u-(1u<<11u)):(1u<<11u));if(d7==dm){okm=1u;break;}}
}else if(si==5u){
for(u32 p=0u;p<16u;p++){u32 m=((p&7u)<<1u)|(p>>3u);u32 dm=((m&1u)?(0u-(1u<<26u)):(1u<<26u))+((m&2u)?(0u-(1u<<22u)):(1u<<22u))+((m&4u)?(0u-(1u<<11u)):(1u<<11u))+((m&8u)?(0u-2u):2u);if(d7==dm){okm=1u;break;}}
}else{
for(u32 p=0u;p<16u;p++){u32 m=((p&7u)<<1u)|(p>>3u);u32 dm=((m&1u)?(0u-(1u<<28u)):(1u<<28u))+((m&2u)?(0u-(1u<<24u)):(1u<<24u))+((m&4u)?(0u-(1u<<13u)):(1u<<13u))+((m&8u)?(0u-4u):4u);if(d7==dm){okm=1u;break;}}
}
if(!okm)return res;
u32 w7=pp_find_ds0_wit_exact(d7,sh);
if(ds0_add(w7,d7)!=sh)return res;
res.ok=1u;res.wit=w7;res.card=g_pp_tsh_w6[idx];res.m_fix=0u;return res; }
LOCAL_NOINLINE v5_core_chk_t verify_phase1_core_r42(const u32 S6[8],const u32 WL[16],const u32 WR[16],u32 w16_core,u32 b01,u32 d13_id,u32 d7_v,u32 sh_v,u32 w17_ref,u32 dw12_c,u32 ci_c){(void)ci_c;u32 d13_v=g_pp_d13[d13_id],w18_v=g_pp_w18[d13_id],im0_v=g_pp_d13_imj0[d13_id],im1_v=g_pp_d13_imj1[d13_id];u32 _fam=(b01>>4u)&1u,_u0=(b01>>3u)&1u,_u1=(b01>>2u)&1u,_u2=(b01>>1u)&1u,_u3=b01&1u;u32 d15_b=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u),d6_b=(0u-d15_b)-sh_v;v5_core_chk_t out_chk={0u,{0u,0u,0u,0u,0u,0u,0u,0u}};u32 L[8] __attribute__((aligned(32))),R[8] __attribute__((aligned(32)));L[0]=S6[0];L[1]=S6[1];L[2]=S6[2];L[3]=S6[3];L[4]=S6[4];L[5]=S6[5];L[6]=S6[6];L[7]=S6[7];R[0]=S6[0];R[1]=S6[1];R[2]=S6[2];R[3]=S6[3];R[4]=S6[4];R[5]=S6[5];R[6]=S6[6];R[7]=S6[7];
#define V42_STEP(kval, wl, wr) do { \
sha256_round(&L[0],&L[1],&L[2],&L[3],&L[4],&L[5],&L[6],&L[7],(wl),(kval));\
sha256_round(&R[0],&R[1],&R[2],&R[3],&R[4],&R[5],&R[6],&R[7],(wr),(kval));\
}while(0)
V42_STEP(SHA256_K_6,WL[6],WR[6]);V42_STEP(SHA256_K_7,WL[7],WR[7]);V42_STEP(SHA256_K_8,WL[8],WR[8]);V42_STEP(SHA256_K_9,WL[9],WR[9]);V42_STEP(SHA256_K_10,WL[10],WR[10]);V42_STEP(SHA256_K_11,WL[11],WR[11]);V42_STEP(SHA256_K_12,WL[12],WR[12]);V42_STEP(SHA256_K_13,WL[13],WR[13]);V42_STEP(SHA256_K_14,WL[14],WR[14]);V42_STEP(SHA256_K_15,WL[15],WR[15]);V42_STEP(SHA256_K_16,w16_core,w16_core+R42_DW16);V42_STEP(SHA256_K_17,0x448f88a1u,0x448f88a1u+R42_DW17);
u32 _dw17_sh=w17_ref-0x448f88a1u;out_chk.L17[0]=L[0]+_dw17_sh;out_chk.L17[1]=L[1];out_chk.L17[2]=L[2];out_chk.L17[3]=L[3];out_chk.L17[4]=L[4]+_dw17_sh;out_chk.L17[5]=L[5];out_chk.L17[6]=L[6];out_chk.L17[7]=L[7];u32 cg_bad=((L[0]&CG25_C0M)^CG25_C0V)|((L[4]&CG25_C2M)^CG25_C2V)|(((L[6]-CORE_DE18)&CG25_C4V)^CG25_C4V);V42_STEP(SHA256_K_18,w18_v,w18_v+B31_DK);
#undef V42_STEP
u32 bad=0u;bad|=(L[0]^R[0])|(L[1]^R[1])|(L[4]^R[4]);bad|=((L[1]&CORE_XA)^RING_APM);bad|=((L[2]&CORE_M_A19)^CORE_A1_19)|((R[2]&CORE_M_A19)^CORE_A2_19)|((L[2]^R[2])^CORE_M_A19);bad|=((L[3]^R[3])^B31_DK);bad|=((L[5]&CORE_M_E20)^CORE_E1_20)|((R[5]&CORE_M_E20)^CORE_E2_20)|((L[5]^R[5])^CORE_M_E20);bad|=((L[6]&CORE_M_E19)^CORE_E1_19)|((R[6]&CORE_M_E19)^CORE_E2_19)|((L[6]^R[6])^CORE_M_E19);bad|=((L[7]-R[7])^CORE_DE18); bad|=((L[0]-w18_v)^RING_CA)|((L[4]-w18_v)^RING_CE);bad|=cg_bad;
if(bad!=0u)return out_chk;
u32 w3=0x33333333u;u32 w2=w18_v-s1(w16_core)-WL[11]-s0(w3);u32 w1=w17_ref-s1(WL[15])-WL[10]-s0(w2);u32 w0=w16_core-s1(WL[14])-WL[9]-s0(w1);u32 ML[29] __attribute__((aligned(32))),MR[29] __attribute__((aligned(32)));ML[0]=w0;MR[0]=w0;ML[1]=w1;MR[1]=w1;ML[2]=w2;MR[2]=w2;ML[3]=w3;MR[3]=w3;ML[4]=0x44444444u;MR[4]=0x44444444u;ML[5]=0x55555555u;MR[5]=0x55555555u;ML[6]=WL[6];MR[6]=WR[6];ML[7]=WL[7];MR[7]=WR[7];ML[8]=WL[8];MR[8]=WR[8];ML[9]=WL[9];MR[9]=WR[9];ML[10]=WL[10];MR[10]=WR[10];ML[11]=WL[11];MR[11]=WR[11];
ML[12]=WL[12];MR[12]=WR[12];ML[13]=WL[13];MR[13]=WR[13];ML[14]=WL[14];MR[14]=WR[14];ML[15]=WL[15];MR[15]=WR[15];ML[16]=s1(ML[14])+ML[9]+s0(ML[1])+ML[0];MR[16]=s1(MR[14])+MR[9]+s0(MR[1])+MR[0];ML[17]=s1(ML[15])+ML[10]+s0(ML[2])+ML[1];MR[17]=s1(MR[15])+MR[10]+s0(MR[2])+MR[1];ML[18]=s1(ML[16])+ML[11]+s0(ML[3])+ML[2];MR[18]=s1(MR[16])+MR[11]+s0(MR[3])+MR[2];ML[19]=s1(ML[17])+ML[12]+s0(ML[4])+ML[3];MR[19]=s1(MR[17])+MR[12]+s0(MR[4])+MR[3];ML[20]=s1(ML[18])+ML[13]+s0(ML[5])+ML[4];
MR[20]=s1(MR[18])+MR[13]+s0(MR[5])+MR[4];ML[21]=s1(ML[19])+ML[14]+s0(ML[6])+ML[5];MR[21]=s1(MR[19])+MR[14]+s0(MR[6])+MR[5];ML[22]=s1(ML[20])+ML[15]+s0(ML[7])+ML[6];MR[22]=s1(MR[20])+MR[15]+s0(MR[7])+MR[6];ML[23]=s1(ML[21])+ML[16]+s0(ML[8])+ML[7];MR[23]=s1(MR[21])+MR[16]+s0(MR[8])+MR[7];ML[24]=s1(ML[22])+ML[17]+s0(ML[9])+ML[8];MR[24]=s1(MR[22])+MR[17]+s0(MR[9])+MR[8];ML[25]=s1(ML[23])+ML[18]+s0(ML[10])+ML[9];MR[25]=s1(MR[23])+MR[18]+s0(MR[10])+MR[9];
ML[26]=s1(ML[24])+ML[19]+s0(ML[11])+ML[10];MR[26]=s1(MR[24])+MR[19]+s0(MR[11])+MR[10];ML[27]=s1(ML[25])+ML[20]+s0(ML[12])+ML[11];MR[27]=s1(MR[25])+MR[20]+s0(MR[12])+MR[11];ML[28]=s1(ML[26])+ML[21]+s0(ML[13])+ML[12];MR[28]=s1(MR[26])+MR[21]+s0(MR[13])+MR[12];u32 sbad=0u;sbad|=((MR[16]-ML[16])^R42_DW16)&P1_FIBER_MASK;sbad|=((MR[17]-ML[17])^R42_DW17)&P1_FIBER_MASK;sbad|=((MR[18]-ML[18])^B31_DK)&P1_FIBER_MASK;sbad|=((MR[19]-ML[19])|(MR[20]-ML[20])|(MR[21]-ML[21]))&P1_FIBER_MASK;
sbad|=((MR[22]-ML[22])|(MR[23]-ML[23])|(MR[24]-ML[24])|(MR[25]-ML[25])|(MR[26]-ML[26]))&P1_FIBER_MASK;sbad|=((MR[27]-ML[27])^B31_DK)&P1_FIBER_MASK;sbad|=(MR[28]-ML[28])&P1_FIBER_MASK;u32 y14=ds0_add(WL[14],R42_DW14)+d13_v;u32 f14_ok=((((y14+im0_v)&P1_FIBER_MASK)==0u)||(((y14+im1_v)&P1_FIBER_MASK)==0u))?1u:0u;
if(!f14_ok)sbad|=1u;
sbad|=(ds0_add(WL[6],d6_b)-R42_NEG_DW14)&P1_FIBER_MASK;sbad|=((WR[6]-WL[6])^d6_b)&P1_FIBER_MASK;sbad|=(ds0_add(WL[7],d7_v)-sh_v)&P1_FIBER_MASK;sbad|=((WR[7]-WL[7])^d7_v)&P1_FIBER_MASK;if((d7_v==4u&&(WL[7]&4u)!=0u)||(d7_v==0xFFFFFFFCu&&(WL[7]&4u)!=4u))sbad|=1u;sbad|=(ds0_add(WL[15],d15_b)+R42_DW14)&P1_FIBER_MASK;sbad|=(ds0_add(w16_core,R42_DW16)+d15_b)&P1_FIBER_MASK;u32 dW11_v=B31_DK-ds1_add(w16_core,R42_DW16);sbad|=(ds1_add(w16_core,R42_DW16)+dW11_v-B31_DK)&P1_FIBER_MASK;sbad|=(ds0_add(w17_ref,R42_DW17)+R42_DW16)&P1_FIBER_MASK;sbad|=(ds1_add(w17_ref,R42_DW17)+dw12_c)&P1_FIBER_MASK;sbad|=(ds0_add(w18_v,B31_DK)+R42_DW17)&P1_FIBER_MASK;
if(sbad!=0u)return out_chk;
out_chk.ok=1u;return out_chk;}
LOCAL_NOINLINE u32 phase1_close_f14_survivor(void){
f14_surv_t sv=g_surv_f14;u32 d13_id=sv.d13_id,d13_v=g_pp_d13[d13_id];g_p1_d13_id=d13_id; u32 EL11=sv.EL11_b-sv.w15,ER11=sv.ER11_b-sv.w15;u32 AL7=EL11-sv.T1_11_L,AR7=ER11-sv.T1_11_R; u32 T1_10_L=sv.T1_10_Lb-MAJ(sv.AL9,sv.AL8,AL7);u32 T1_10_R=sv.T1_10_Rb-MAJ(sv.AR9,sv.AR8,AR7); u32 CE10_L=sv.CE10_Lb-CH(sv.EL13,sv.EL12,EL11);u32 CE10_R=sv.CE10_Rb-CH(sv.ER13,sv.ER12,ER11); u32 EL10=CE10_L-sv.w14,ER10=CE10_R-(sv.w14+R42_DW14);u32 AL6=EL10-T1_10_L,AR6=ER10-T1_10_R;
const u32 _m1_n=R42_V7_MODE1_K;
for(u32 m1i=0u;m1i<_m1_n&&!g_p1_win_done;m1i++){
u32 ci_c=m1i,_mx=R42_MX_76[m1i];
if(g_v7_nsib>0u&&ci_c!=g_v9_win_ci)continue;
u32 w17_ref=0x448f88a1u^_mx; u32 d12_c=0u-ds1_add(w17_ref,R42_DW17); g_p1_dw12=d12_c;g_p1_w17_ref=w17_ref;g_p1_ci=ci_c;
u32 T1_9_L=sv.AL9-S0(sv.AL8)-MAJ(sv.AL8,AL7,AL6);u32 T1_9_R=sv.AR9-S0(sv.AR8)-MAJ(sv.AR8,AR7,AR6);u32 CE9_L=sv.T1_13_L-S1(sv.EL12)-CH(sv.EL12,EL11,EL10)-SHA256_K_13;u32 CE9_R=sv.T1_13_R-S1(sv.ER12)-CH(sv.ER12,ER11,ER10)-SHA256_K_13;u32 rhs13=((sv.AR8-sv.AL8)-(S0(AR7)-S0(AL7)))-((sv.T1_12_R-sv.T1_12_L)-(S1(ER11)-S1(EL11))-d12_c);lsbeq_t eq13={AR7,AR6,AL7,AL6,ER11,ER10,EL11,EL10,CE9_R-T1_9_R-d13_v,CE9_L-T1_9_L,CE9_R-d13_v,CE9_L,rhs13};
if(g_win_n_eq13_try_hi>P1_CAP_EQ13_TRY_HI||(g_win_n_eq13_try_hi==P1_CAP_EQ13_TRY_HI&&g_win_n_eq13_try_lo>=P1_CAP_EQ13_TRY_LO))continue;
g_win_n_eq13_try_lo++;if(!g_win_n_eq13_try_lo)g_win_n_eq13_try_hi++;
if(!bitwave_lsb_exists_full(eq13))continue;
if(g_win_n_eq13_hi>P1_CAP_EQ13_HI||(g_win_n_eq13_hi==P1_CAP_EQ13_HI&&g_win_n_eq13_lo>=P1_CAP_EQ13_LO))continue;
g_win_n_eq13_lo++;if(!g_win_n_eq13_lo)g_win_n_eq13_hi++;
u32 _fam=(sv.b01>>4u)&1u,_u0=(sv.b01>>3u)&1u,_u1=(sv.b01>>2u)&1u,_u2=(sv.b01>>1u)&1u,_u3=sv.b01&1u;u32 d15_b=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u);u32 n13=extract_lsbeq_fiber(eq13,13u,g_r13_buf,P1_OUT_CAP_HOST,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);u32 dW10=R42_DW17-ds1_add(sv.w15,d15_b);u32 dW9=R42_DW16-ds1_add(sv.w14,R42_DW14);u32 y11=0u-dW10;u32 y10=B31_DK-dW9;
for(u32 i13=0u;i13<n13&&g_win_n_eq12<P1_CAP_EQ12&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i13++){
u32 w13=g_r13_buf[i13].v;u32 EL9=CE9_L-w13,ER9=CE9_R-(w13+d13_v);u32 AL5=EL9-T1_9_L,AR5=ER9-T1_9_R;
if(AL5!=AR5)continue;
u32 T1_8_L=sv.AL8-S0(AL7)-MAJ(AL7,AL6,AL5);u32 T1_8_R=sv.AR8-S0(AR7)-MAJ(AR7,AR6,AR5);u32 CE8_L=sv.T1_12_L-S1(EL11)-CH(EL11,EL10,EL9)-SHA256_K_12;u32 CE8_R=sv.T1_12_R-S1(ER11)-CH(ER11,ER10,ER9)-SHA256_K_12;u32 dW11=B31_DK-ds1_add(sv.w16,R42_DW16);g_p1_dw11=dW11;u32 rhs12=((AR7-AL7)-(S0(AR6)-S0(AL6)))-((sv.T1_11_R-sv.T1_11_L)-(S1(ER10)-S1(EL10))-dW11);lsbeq_t eq12={AR6,AR5,AL6,AL5,ER10,ER9,EL10,EL9,CE8_R-T1_8_R-d12_c,CE8_L-T1_8_L,CE8_R-d12_c,CE8_L,rhs12};
if(!bitwave_lsb_exists_full(eq12))continue;
g_win_n_eq12++;u32 n12=extract_lsbeq_fiber(eq12,12u,g_r12_buf,P1_OUT_CAP_R12,P1_D_MAX_HOST,P1_DFS_ITERS_HOST);
for(u32 i12=0u;i12<n12&&g_win_n_r11<P1_CAP_R11&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i12++){
u32 w12=g_r12_buf[i12].v;u32 EL8=CE8_L-w12,ER8=CE8_R-(w12+d12_c);u32 AL4=EL8-T1_8_L,AR4=ER8-T1_8_R;
if(AL4!=AR4)continue;
u32 T1_7_L=AL7-S0(AL6)-MAJ(AL6,AL5,AL4);u32 T1_7_R=AR7-S0(AR6)-MAJ(AR6,AR5,AL4);u32 CE7_L=sv.T1_11_L-S1(EL10)-CH(EL10,EL9,EL8)-SHA256_K_11;u32 CE7_R=sv.T1_11_R-S1(ER10)-CH(ER10,ER9,ER8)-SHA256_K_11;
if((CE7_R-CE7_L-dW11)!=(T1_7_R-T1_7_L))continue;
{u32 si=sv.shi;if(si>=R42_NSH)continue; u32 sh_b=sv.sh;if(g_pp_tsh_sh[sv.b01*R42_NSH+si]!=sh_b)continue; u32 d6_b=(0u-d15_b)-sh_b;if((AR6-AL6)!=d6_b)continue; g_win_n_r11++;u32 rhs11=(T1_10_R-T1_10_L)-(S1(ER9)-S1(EL9))-d6_b-dW10;
u32 n11=find_rch_all(ER9,ER8,EL9,EL8,CE7_R-dW11,CE7_L,rhs11,dW11,y11,g_r11_buf,P1_OUT_CAP_R11);
for(u32 i11=0u;i11<n11&&g_win_n_r10<P1_CAP_R10&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i11++){
u32 w11=g_r11_buf[i11].v;u32 EL7=CE7_L-w11,ER7=CE7_R-(w11+dW11);u32 A3=EL7-T1_7_L;u32 T1_6_L=AL6-S0(AL5)-MAJ(AL5,AL4,A3);u32 CE6_L=T1_10_L-S1(EL9)-CH(EL9,EL8,EL7)-SHA256_K_10;u32 CE6_R=T1_10_R-S1(ER9)-CH(ER9,ER8,ER7)-SHA256_K_10;
if((CE6_R-CE6_L-dW10)!=d6_b)continue;
g_win_n_r10++;u32 rhs10=(T1_9_R-T1_9_L)-(S1(ER8)-S1(EL8))-dW9;
u32 n10=find_rch_all(ER8,ER7,EL8,EL7,CE6_R-dW10,CE6_L,rhs10,dW10,y10,g_r10_buf,P1_OUT_CAP_R10);
for(u32 i10=0u;i10<n10&&g_win_n_s3<P1_CAP_S3&&!g_p1_win_done;i10++){
u32 w10=g_r10_buf[i10].v;u32 EL6=CE6_L-w10,ER6=CE6_R-(w10+dW10);
if((ER6-EL6)!=d6_b)continue;
u32 rhs8=(T1_7_R-T1_7_L)-(S1(ER6)-S1(EL6));u32 A2=EL6-T1_6_L;u32 CE5_L=T1_9_L-S1(EL8)-CH(EL8,EL7,EL6)-SHA256_K_9;u32 CE5_R=T1_9_R-S1(ER8)-CH(ER8,ER7,ER6)-SHA256_K_9;
if((CE5_R-CE5_L)!=dW9)continue;
g_win_n_s3++;u32 K9=(T1_8_R-T1_8_L)-(S1(ER7)-S1(EL7))+R42_DW17;u32 nw9=scan_ch_s0_all(ER7,ER6,EL7,EL6,CE5_R,CE5_L,dW9,K9,sv.t4,g_s3_w9,P1_S3_ROOT_CAP);
for(u32 j9=0u;j9<nw9&&g_win_n_r8<P1_CAP_R8&&!g_p1_win_done;j9++){
u32 w9=g_s3_w9[j9].v,w9_R=w9+dW9,dW8=0u-R42_DW17-ds0_add(w9,dW9);u32 E5=CE5_L-w9;u32 CE4_L=T1_8_L-S1(EL7)-CH(EL7,EL6,E5)-SHA256_K_8;u32 CE4_R=T1_8_R-S1(ER7)-CH(ER7,ER6,E5)-SHA256_K_8;
if((CE4_R-CE4_L)!=dW8)continue;
g_win_n_r8++;u32 K8=rhs8+R42_DW16;u32 nw8=scan_ch_s0_all(ER6,E5,EL6,E5,CE4_R,CE4_L,dW8,K8,sv.t4^0x9e3779b9u,g_s3_w8,P1_S3_ROOT_CAP);
for(u32 j8=0u;j8<nw8&&g_win_n_f7<P1_CAP_F7&&!g_p1_win_done;j8++){
g_win_n_f7++;u32 w8=g_s3_w8[j8].v,w8_R=w8+dW8;u32 E4=CE4_L-w8;u32 dW7=0u-R42_DW16-ds0_add(w8,dW8);f7_res_t f7=count_f7_v16(dW7,sv.b01,si);
if(!f7.ok)continue;
u32 w6=f7.card,w7=f7.wit,w7_R=w7+dW7;u32 E3=T1_7_L-S1(EL6)-CH(EL6,E5,E4)-SHA256_K_7-w7;u32 E2=T1_6_L-S1(E5)-CH(E5,E4,E3)-SHA256_K_6-w6;u32 S6[8] __attribute__((aligned(32)))={AL5,AL4,A3,A2,E5,E4,E3,E2};u32 WL[16] __attribute__((aligned(32)))={0u,0u,0u,0u,0u,0u,w6,w7,w8,w9,w10,w11,w12,w13,sv.w14,sv.w15};u32 WR[16] __attribute__((aligned(32)))={0u,0u,0u,0u,0u,0u,w6+d6_b,w7_R,w8_R,w9_R,w10+dW10,w11+dW11,w12+d12_c,w13+d13_v,sv.w14+R42_DW14,sv.w15+d15_b};v5_core_chk_t vc=verify_phase1_core_r42(S6,WL,WR,sv.w16,sv.b01,d13_id,dW7,sh_b,w17_ref,d12_c,ci_c);
if(!vc.ok)continue;
u32 a9=S6[0],a8=S6[1],a7=S6[2],a6=S6[3],e9=S6[4],e8=S6[5];u32 a5=e9-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=e8-a8+S0(a7)+MAJ(a7,a6,a5);u32 cg_iv=a7-(S0(a6)+MAJ(a6,a5,a4));u32 c7_base=w7+S6[6]-cg_iv;u32 c6_base=w6+S6[7]+CH(S6[4],S6[5],S6[6])-(SHA256_IV_1+a6-S0(a5)); g_c_C7B=c7_base;g_c_C6B=c6_base+(a5&a4);g_c_CGIV=cg_iv;g_c_M54X=a5^a4;g_c_CH54B=~(S6[4]&S6[5]);g_c_CH54X=~S6[4];
g_c_S6_0=S6[0];g_c_S6_1=S6[1];g_c_S6_2=S6[2];g_c_S6_3=S6[3];g_c_S6_4=S6[4];g_c_S6_5=S6[5];g_c_S6_6=S6[6];g_c_S6_7=S6[7]; g_c_WL_6=WL[6];g_c_WL_7=WL[7];g_c_WL_8=WL[8];g_c_WL_9=WL[9];g_c_WL_10=WL[10];g_c_WL_11=WL[11];g_c_WL_12=WL[12];g_c_WL_13=WL[13];g_c_WL_14=WL[14];g_c_WL_15=WL[15];g_c_W16=sv.w16; g_c_WR_8=WR[8];g_c_WR_9=WR[9];g_c_WR_10=WR[10];
g_c_L17_0=vc.L17[0];g_c_L17_1=vc.L17[1];g_c_L17_2=vc.L17[2];g_c_L17_3=vc.L17[3];g_c_L17_4=vc.L17[4];g_c_L17_5=vc.L17[5];g_c_L17_6=vc.L17[6];g_c_L17_7=vc.L17[7]; g_c_B01=sv.b01;g_c_D13_ID=d13_id;g_c_D7=dW7;g_c_D6=d6_b;g_c_SH=sh_b;g_c_D12=d12_c;g_c_W17_REF=w17_ref;g_c_CI=ci_c;
u32 _tbi=sv.b01*R42_NSH+si;u64 _znew=(u64)g_pp_f6_cnt[_tbi]*v103_c7_s11(si)*(u64)R42_WT_U8[ci_c];
u32 _slot=g_v7_nsib,_do=0u;
if(_slot<R42_V7_CUT3_M){_do=1u;}else{
u64 _minz=~0ULL;u32 _mink=R42_V7_CUT3_M-1u;
for(u32 _k=0u;_k<R42_V7_CUT3_M;_k++){if(g_v7_sib[_k].Z_SIB<_minz){_minz=g_v7_sib[_k].Z_SIB;_mink=_k;}}
if(_znew>_minz){_slot=_mink;_do=1u;}}
if(_do){r42_v7_sib_t*sb=&g_v7_sib[_slot];
sb->C7B=g_c_C7B;sb->C6B=g_c_C6B;sb->CGIV=g_c_CGIV;sb->M54X=g_c_M54X;sb->CH54B=g_c_CH54B;sb->CH54X=g_c_CH54X; sb->S6_0=S6[0];sb->S6_1=S6[1];sb->S6_2=S6[2];sb->S6_3=S6[3];sb->S6_4=S6[4];sb->S6_5=S6[5];sb->S6_6=S6[6];sb->S6_7=S6[7]; sb->WL_6=WL[6];sb->WL_7=WL[7];sb->WL_8=WL[8];sb->WL_9=WL[9];sb->WL_10=WL[10];sb->WL_11=WL[11];sb->WL_12=WL[12];sb->WL_13=WL[13];sb->WL_14=WL[14];sb->WL_15=WL[15];sb->W16=sv.w16; sb->WR_8=WR[8];sb->WR_9=WR[9];sb->WR_10=WR[10];
sb->L17_0=vc.L17[0];sb->L17_1=vc.L17[1];sb->L17_2=vc.L17[2];sb->L17_3=vc.L17[3];sb->L17_4=vc.L17[4];sb->L17_5=vc.L17[5];sb->L17_6=vc.L17[6];sb->L17_7=vc.L17[7]; sb->B01=sv.b01;sb->D13_ID=d13_id;sb->D7=dW7;sb->D6=d6_b;sb->SH=sh_b;sb->D12=d12_c;sb->W17_REF=w17_ref;sb->CI=ci_c; sb->Z_SIB=_znew;sb->SI=(u8)si;
for(u32 _s=0u;_s<9u;_s++){sb->F6_NA[_s]=g_pp_f6_na[_tbi*9u+_s];sb->F6_AR[_s]=g_pp_f6_ar[_tbi*9u+_s];}
for(u32 _m=0u;_m<18u;_m++){sb->F6_AM[_m]=g_pp_f6_am[_tbi*18u+_m];}
if(_slot==g_v7_nsib&&g_v7_nsib<R42_V7_CUT3_M)g_v7_nsib++;
if(dW7==0u)g_v7_has_d7_0=1u;}
if(g_ncores==0u){g_v9_win_ci=ci_c;}
g_ncores=1u;if(g_v7_nsib>=R42_V7_CUT3_M&&g_v7_has_d7_0){g_p1_win_done=1u;return 1u;}}}}}}}}}
return 0u;}static r42_dc1_o_t g_p1_o;static u32 g_out_AL10,g_out_AR10,g_out_T1_14_L,g_out_T1_14_R,g_out_T1_13_L,g_out_T1_13_R;static u32 g_out_T1_10_Lb,g_out_T1_10_Rb,g_out_CE10_Lb,g_out_CE10_Rb;static u64 g_p1_n_f14;static u32 g_p1_cur_sh=0u,g_p1_cur_shi=0u,g_p1_eq17_hit=0u;static u32 g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15;ALWAYS_INLINE u32 pp_xs32(u32 s){s^=s<<13u;s^=s>>17u;s^=s<<5u;return s;}ALWAYS_INLINE u32 pp_popcnt32(u32 x){x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x+=(x>>8u);x+=(x>>16u);return x&63u;}
LOCAL_NOINLINE u32 pp_naf_wt32(u32 x){u32 a=x,b=0u-x,ca=0u,cb=0u;
for(u32 i=0u;i<32u;i++){
if(a&1u){ca++;if(a&2u)a++;else a--;}a>>=1u;
if(b&1u){cb++;if(b&2u)b++;else b--;}b>>=1u;
}return(ca<cb)?ca:cb;}LOCAL_NOINLINE u32 pp_signed_from_mask(u32 mask,u32 m){u32 v=0u,bit=1u,sh=m;
for(u32 i=0u;i<32u;i++){
if(mask&bit){if(sh&1u)v+=bit;else v-=bit;sh>>=1u;}
bit<<=1u;}return v;}LOCAL_NOINLINE u32 pp_s0inv_ch(u32 y){u32 x=0u;for(u32 b=0u;b<32u;b++)x|=(pp_popcnt32(y&g_pp_s0inv_rows[b])&1u)<<b;return x;}ALWAYS_INLINE u32 pp_hash(u32 x){x^=x>>16u;x+=x<<7u;x^=x>>11u;x+=x<<3u;x^=x>>15u;return x;}LOCAL_NOINLINE u32 pp_x3_get(u32 key){u32 idx=pp_hash(key)&511u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&511u;if(!g_pp_x3_v[sl])return 0u;if(g_pp_x3_k[sl]==key)return(u32)g_pp_x3_v[sl];}
return 0u;}LOCAL_NOINLINE u32 pp_y3_get(u32 key){u32 idx=pp_hash(key)&255u;
for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&255u;if(!g_pp_y3_v[sl])return 0u;if(g_pp_y3_k[sl]==key)return(u32)g_pp_y3_v[sl];}
return 0u;}
LOCAL_COLD u32 pp_enum_dg(u32 T,u32 b0,u32 c0,u32 g0,u32 ndx){
u32 sb[64],sc[64],sg[64],sp=1u;sb[0]=b0;sc[0]=c0;sg[0]=g0;
while(sp>0u&&ndx<2048u){
sp--;u32 b=sb[sp],c=sc[sp],g=sg[sp];
if(b==32u){g_pp_ht_ab[ndx]=g;g_pp_ht_ab[2048u+ndx]=pp_s0inv_ch(g);ndx++;continue;}
u32 ti=(T>>b)&1u,ng=g|((ti^c)<<b);
if(ti==0u&&c==0u){sb[sp]=b+1u;sc[sp]=0u;sg[sp]=ng;sp++;}
else if(ti==1u&&c==1u){sb[sp]=b+1u;sc[sp]=1u;sg[sp]=ng;sp++;}
else{sb[sp]=b+1u;sc[sp]=1u;sg[sp]=ng;sp++;sb[sp]=b+1u;sc[sp]=0u;sg[sp]=ng;sp++;}}
return ndx;}
LOCAL_COLD u32 pp_f14_exact_sat(u32 d,u32 T,u32 n0,u32 n1){
for(u32 i=n0;i<n1;i++){
u32 g=g_pp_ht_ab[i],dx=g_pp_ht_ab[2048u+i],c=dx^d;
if(c&1u)continue;
if((((~d&~c&(c>>1u))|(d&c&~(c>>1u)))&0x7fffffffu)!=0u)continue;
u32 cs=g^T;
if((cs&1u)||((((~T&~cs&(cs>>1u))|(T&cs&~(cs>>1u)))&0x7fffffffu)!=0u))continue;
u32 piv[32] __attribute__((aligned(32)))={0u};u8 rhs[32] __attribute__((aligned(32)))={0u};u32 ok=1u;
for(u32 b=0u;b<31u;b++){u32 db=(d>>b)&1u,cb=(c>>b)&1u,cn=(c>>(b+1u))&1u;if(db!=cb){piv[b]=1u<<b;rhs[b]=(u8)cn;}}
for(u32 b=0u;b<31u&&ok;b++){u32 tb=(T>>b)&1u,cb=(cs>>b)&1u,cn=(cs>>(b+1u))&1u;if(tb!=cb){
u32 row=g_pp_s0_rows[b];u8 v=(u8)cn;
while(row){u32 pb=31u;while(!((row>>pb)&1u))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;break;}}
if(!row&&v)ok=0u;}}
if(ok)return 1u;}return 0u;}
LOCAL_COLD u32 pp_find_w14_wit(u32 d,u32 T){u32 ndx=pp_enum_dg(T,0u,0u,0u,0u);for(u32 i=0u;i<ndx;i++){u32 g=g_pp_ht_ab[i],dx=g_pp_ht_ab[2048u+i],c=dx^d;if(c&1u)continue;if((((~d&~c&(c>>1u))|(d&c&~(c>>1u)))&0x7fffffffu)!=0u)continue;u32 cs=g^T;if((cs&1u)||((((~T&~cs&(cs>>1u))|(T&cs&~(cs>>1u)))&0x7fffffffu)!=0u))continue;u32 piv[32] __attribute__((aligned(32)))={0u};u8 rhs[32] __attribute__((aligned(32)))={0u};u32 ok=1u;for(u32 b=0u;b<31u;b++){u32 db=(d>>b)&1u,cb=(c>>b)&1u,cn=(c>>(b+1u))&1u;if(db!=cb){piv[b]=1u<<b;rhs[b]=(u8)cn;}}for(u32 b=0u;b<31u&&ok;b++){u32 tb=(T>>b)&1u,cb=(cs>>b)&1u,cn=(cs>>(b+1u))&1u;if(tb!=cb){u32 row=g_pp_s0_rows[b];u8 v=(u8)cn;while(row){u32 pb=31u;while(!((row>>pb)&1u))pb--;if(piv[pb]){row^=piv[pb];v^=rhs[pb];}else{piv[pb]=row;rhs[pb]=v;break;}}if(!row&&v)ok=0u;}}if(ok){u32 w=0u;for(u32 b=0u;b<32u;b++)if(piv[b]){u32 pr=piv[b]&~(1u<<b);if(((pp_popcnt32(pr&w)&1u)^(u32)rhs[b])!=0u)w|=1u<<b;}if(ds0_add(w,d)==T)return w;}}return 0u;}
#define PP_DS0_MAX_NODES 16384u
#define PP_DS0_MAX_COSETS 512u
#define PP_DS0_CALL_CAP 258u
#define PP_RING_RESTARTS 560u
#define PP_RING_HC_STEPS 256u
#define PP_RING_HC_CORES 1u
#define PP_RING_HC_MSTEP 16u
#define PP_RING_TOP_K 16u
#define PP_RING_POL1_PASSES 3u
#define PP_RING_POL1_CORES 2u
#define PP_RING_POL1_MSTEP 4u
#define PP_RING_FINAL_K 6u
#define PP_RING_POL2_PASSES 4u
#define PP_RING_POL2_CORES 4u
#define PP_RING_POL2_MSTEP 1u
#define PP_RING_VAL_CORES 64u
#define PP_RING_K6_MAX 64u
ALWAYS_INLINE u64 pp_sm64(u64*st){
u64 z=(*st+=0x9e3779b97f4a7c15ULL); z=(z^(z>>30u))*0xbf58476d1ce4e5b9ULL; z=(z^(z>>27u))*0x94d049bb133111ebULL; return z^(z>>31u);}
ALWAYS_INLINE u32 pp_add_c(u32 d,u32 dx,u32*mw,u32*vw){
u32 c=d^dx;if(c&1u)return 0u; *mw=0u;*vw=0u;
for(u32 b=0u;b<31u;b++){
u32 db=(d>>b)&1u,cb=(c>>b)&1u,nc=(c>>(b+1u))&1u;
if(db==cb){if(nc!=db)return 0u;}else{*mw|=1u<<b;if(nc)*vw|=1u<<b;}}
return 1u;}
ALWAYS_INLINE u32 pp_gadd64(u64 B[32],u64 row){
for(u32 s=0u;s<32u;s++){
u32 c=31u-s;
if((row>>c)&1ULL){if(B[c])row^=B[c];else{B[c]=row;return 1u;}}}
return((row>>32u)&1ULL)==0ULL?1u:0u;}
ALWAYS_INLINE u32 pp_prop0(u32 dd,u32 dt,u32*zv_p,u32*zm_p,u32*uv_p,u32*um_p,u32 zq[64],u32 zl,u32 uq[64],u32 ul){
u32 zv=*zv_p,zm=*zm_p,uv=*uv_p,um=*um_p;
while(zl>0u||ul>0u){
while(zl>0u){
u32 i=zq[--zl],vi=(zv>>i)&1u;
if(i<31u&&!vi){u32 j=i+1u,b=1u<<j,rq=(dd>>j)&1u;if(zm&b){if(((zv>>j)&1u)!=rq)return 0u;}else{zm|=b;if(rq)zv|=b;if(zl<64u)zq[zl++]=j;}}
if(i>0u&&vi!=((dd>>i)&1u)){u32 j=i-1u,b=1u<<j;if(zm&b){if(!(zv&b))return 0u;}else{zm|=b;zv|=b;if(zl<64u)zq[zl++]=j;}}
for(u32 ui=0u;ui<32u;ui++){
u32 row=g_pp_s0_rows[ui];if(!((row>>i)&1u))continue;
u32 ub=1u<<ui,a=0u,cnt=0u,uk=0u;
for(u32 zj=0u;zj<32u;zj++){if(!((row>>zj)&1u))continue;u32 zb=1u<<zj;if(zm&zb)a^=(zv>>zj)&1u;else{uk=zj;cnt++;}}
if(um&ub){a^=(uv>>ui)&1u;if(!cnt){if(a)return 0u;}else if(cnt==1u){u32 zb=1u<<uk;zm|=zb;if(a)zv|=zb;if(zl<64u)zq[zl++]=uk;}}
else if(!cnt){um|=ub;if(a)uv|=ub;if(ul<64u)uq[ul++]=ui;}}}
while(ul>0u){
u32 i=uq[--ul],vi=(uv>>i)&1u;
if(i<31u&&!vi){u32 j=i+1u,b=1u<<j,rq=(dt>>j)&1u;if(um&b){if(((uv>>j)&1u)!=rq)return 0u;}else{um|=b;if(rq)uv|=b;if(ul<64u)uq[ul++]=j;}}
if(i>0u&&vi!=((dt>>i)&1u)){u32 j=i-1u,b=1u<<j;if(um&b){if(!(uv&b))return 0u;}else{um|=b;uv|=b;if(ul<64u)uq[ul++]=j;}}
u32 row=g_pp_s0_rows[i],a=vi,cnt=0u,uk=0u;
for(u32 zj=0u;zj<32u;zj++){if(!((row>>zj)&1u))continue;u32 zb=1u<<zj;if(zm&zb)a^=(zv>>zj)&1u;else{uk=zj;cnt++;}}
if(!cnt){if(a)return 0u;}else if(cnt==1u){u32 zb=1u<<uk;zm|=zb;if(a)zv|=zb;if(zl<64u)zq[zl++]=uk;}}}
*zv_p=zv;*zm_p=zm;*uv_p=uv;*um_p=um;return 1u;}
LOCAL_COLD u32 pp_solve_fv6_cube(u32 d,u32 T,u32*out_fm,u32*out_fv1,u32*out_tot){
u32 stk_zv[64] __attribute__((aligned(32)));u32 stk_zm[64] __attribute__((aligned(32))); u32 stk_uv[64] __attribute__((aligned(32)));u32 stk_um[64] __attribute__((aligned(32))); u32 zq[64] __attribute__((aligned(32))),uq[64] __attribute__((aligned(32))); u32 dd=d^(d<<1u),dt=T^(T<<1u); u32 iz=d&1u,im=1u,iu=T&1u,inm=1u; zq[0]=0u;uq[0]=0u;
if(!pp_prop0(dd,dt,&iz,&im,&iu,&inm,zq,1u,uq,1u)){*out_fm=0u;*out_fv1=0u;*out_tot=0u;return 0u;}
stk_zv[0]=iz;stk_zm[0]=im;stk_uv[0]=iu;stk_um[0]=inm; u32 sp=1u,nc=0u,tot=0u,s1_all=0xffffffffu,s0_all=0u;
for(u32 node=0u;node<PP_DS0_MAX_NODES&&sp>0u&&nc<PP_DS0_MAX_COSETS;node++){
sp--;u32 cz=stk_zv[sp],cm=stk_zm[sp],cu=stk_uv[sp],cum=stk_um[sp];
if(cm==0xffffffffu){
if(cum!=0xffffffffu)continue;
u32 mw=0u,vw=0u,mg=0u,vg=0u;
if(!pp_add_c(d,cz,&mw,&vw)||!pp_add_c(T,s0(cz),&mg,&vg))continue;
u64 B[32] __attribute__((aligned(32)));for(u32 i=0u;i<32u;i++)B[i]=0ULL; u32 ok=1u;
for(u32 i=0u;i<32u&&ok;i++)if((mw>>i)&1u)ok=pp_gadd64(B,(1ULL<<i)|((u64)((vw>>i)&1u)<<32u));
for(u32 i=0u;i<32u&&ok;i++)if((mg>>i)&1u)ok=pp_gadd64(B,(u64)g_pp_s0_rows[i]|((u64)((vg>>i)&1u)<<32u));
if(!ok)continue;
for(u32 x=0u;x<32u;x++)if(B[x])for(u32 r=x+1u;r<32u;r++)if((B[r]>>x)&1ULL)B[r]^=B[x];
u32 base=0u,free_m=0u,dim=0u;
for(u32 x=0u;x<32u;x++){
if(B[x]){if((B[x]>>32u)&1ULL)base|=1u<<x;}
else{u32 v=1u<<x;for(u32 p=0u;p<32u;p++)if(B[p]&&((B[p]>>x)&1ULL))v|=1u<<p;free_m|=v;dim++;}}
u32 fm_i=~free_m; tot+=(dim<32u)?(1u<<dim):0xffffffffu;nc++; s1_all&=(base&fm_i);s0_all|=(base|(~fm_i)); continue;}
u32 pk=0u,rem=~cm;while((rem&1u)==0u){rem>>=1u;pk++;}
u32 bt=1u<<pk;
for(u32 br=0u;br<2u;br++){
u32 nz=br?(cz|bt):cz,nm=cm|bt,nu=cu,num=cum; zq[0]=pk;
if(pp_prop0(dd,dt,&nz,&nm,&nu,&num,zq,1u,uq,0u)&&sp<64u){
stk_zv[sp]=nz;stk_zm[sp]=nm;stk_uv[sp]=nu;stk_um[sp]=num;sp++;}}}
*out_fm=nc?(s1_all|(~s0_all)):0u; *out_fv1=nc?s1_all:0u; *out_tot=tot; return nc?1u:0u;}
ALWAYS_INLINE u64 pp_build_dp(u32 caL,u32 ceL,u32 me,u32 ve){
u32 d0[32] __attribute__((aligned(32)));u32 d1[32] __attribute__((aligned(32))); u64 tot=0ULL;
for(u32 w31=0u;w31<2u;w31++){
for(u32 st=0u;st<32u;st++)d0[st]=1u;
for(u32 step=0u;step<32u;step++){
u32 b=31u-step; u32*rp=(step&1u)?d1:d0;u32*wp=(step&1u)?d0:d1; u32 cab=(caL>>b)&1u,ceb=(ceL>>b)&1u,cx=(g_pp_core_xa>>b)&1u,cm=(me>>b)&1u,rm=(ve>>b)&1u;
for(u32 st=0u;st<32u;st++){
u32 ca_c=st&1u,ce_c=(st>>1u)&1u,s0v=(st>>2u)&1u,s1v=(st>>3u)&1u,s2v=(st>>4u)&1u; u32 f=2u;
if(b==31u)f=w31;else if(b==24u)f=s0v^w31;else if(b==14u||b==20u||b==29u)f=s1v^w31^1u;else if(b==8u)f=s2v^w31;else if(b==27u)f=s2v^w31^1u;
u32 acc=0u,lo=(f<2u)?f:0u,hi=(f<2u)?f:1u;
for(u32 wb=lo;wb<=hi;wb++){
u32 sa=cab+wb+ca_c;if(cx&&((sa&1u)!=1u))continue; u32 se=ceb+wb+ce_c;if(cm&&((se&1u)!=rm))continue; u32 ns0=s0v,ns1=s1v,ns2=s2v;
if(b==1u)ns0=wb;
if(b==24u)ns0=0u;
if(b==3u||b==16u||b==22u)ns1=wb;
if(b==14u||b==20u||b==29u)ns1=0u;
if(b==6u||b==10u)ns2=wb;
if(b==8u||b==27u)ns2=0u;
acc+=rp[(sa>>1u)|((se>>1u)<<1u)|(ns0<<2u)|(ns1<<3u)|(ns2<<4u)];}
wp[st]=acc;}}
tot+=(u64)d0[0];}
return tot;}
LOCAL_NOINLINE u32 pp_find_ds0_wit_exact(u32 d,u32 T){
u32 stk_zv[64] __attribute__((aligned(32)));u32 stk_zm[64] __attribute__((aligned(32))); u32 stk_uv[64] __attribute__((aligned(32)));u32 stk_um[64] __attribute__((aligned(32))); u32 zq[64] __attribute__((aligned(32))),uq[64] __attribute__((aligned(32))); u32 dd=d^(d<<1u),dt=T^(T<<1u); u32 iz=d&1u,im=1u,iu=T&1u,inm=1u; zq[0]=0u;uq[0]=0u;
if(!pp_prop0(dd,dt,&iz,&im,&iu,&inm,zq,1u,uq,1u))return 0u;
stk_zv[0]=iz;stk_zm[0]=im;stk_uv[0]=iu;stk_um[0]=inm; u32 sp=1u;
for(u32 node=0u;node<PP_DS0_MAX_NODES&&sp>0u;node++){
sp--;u32 cz=stk_zv[sp],cm=stk_zm[sp],cu=stk_uv[sp],cum=stk_um[sp];
if(cm==0xffffffffu){
if(cum!=0xffffffffu)continue;
u32 mw=0u,vw=0u,mg=0u,vg=0u;
if(!pp_add_c(d,cz,&mw,&vw)||!pp_add_c(T,s0(cz),&mg,&vg))continue;
u64 B[32] __attribute__((aligned(32)));for(u32 i=0u;i<32u;i++)B[i]=0ULL; u32 ok=1u;
for(u32 i=0u;i<32u&&ok;i++)if((mw>>i)&1u)ok=pp_gadd64(B,(1ULL<<i)|((u64)((vw>>i)&1u)<<32u));
for(u32 i=0u;i<32u&&ok;i++)if((mg>>i)&1u)ok=pp_gadd64(B,(u64)g_pp_s0_rows[i]|((u64)((vg>>i)&1u)<<32u));
if(!ok)continue;
for(u32 x=0u;x<32u;x++)if(B[x])for(u32 r=x+1u;r<32u;r++)if((B[r]>>x)&1ULL)B[r]^=B[x];
u32 base=0u;
for(u32 x=0u;x<32u;x++)if(B[x]&&((B[x]>>32u)&1ULL))base|=1u<<x;
if(ds0_add(base,d)==T)return base;
continue;}
u32 pk=0u,rem=~cm;while((rem&1u)==0u){rem>>=1u;pk++;}
u32 bt=1u<<pk;
for(u32 br=0u;br<2u;br++){
u32 nz=br?(cz|bt):cz,nm=cm|bt,nu=cu,num=cum; zq[0]=pk;
if(pp_prop0(dd,dt,&nz,&nm,&nu,&num,zq,1u,uq,0u)&&sp<64u){
stk_zv[sp]=nz;stk_zm[sp]=nm;stk_uv[sp]=nu;stk_um[sp]=num;sp++;}}}
return 0u;}
LOCAL_COLD void pp_derive_tsh_table(void){
u32 neg4=0u-g_pp_dw_m4;
for(u32 b01=0u;b01<32u;b01++){
u32 fam=(b01>>4u)&1u,u0=(b01>>3u)&1u,u1=(b01>>2u)&1u,w20z=(b01>>1u)&1u,u3=b01&1u; u32 d15=(fam?g_pp_d15_b1:g_pp_d15_b0)+(u0<<25u)+(u1<<23u)+(w20z<<21u)+(u3<<19u); u32 b8=(u0?(0u-(1u<<25u)):(1u<<25u))+(u1?(0u-(1u<<23u)):(1u<<23u)); u32 sh0=0u,sh1=fam?0x07ff0000u:0x08010000u,sh2=fam?0xf7ff0000u:0xf8010000u; u32 sh3=b8-(1u<<15u),sh4=b8+(1u<<15u),sh5=b8; u32 sh6=(u0?(0u-(1u<<25u)):(1u<<25u))+(fam?(0u-(1u<<16u)):(1u<<16u)); u32 i0=b01*R42_NSH;
g_pp_tsh_sh[i0+0u]=sh0;g_pp_tsh_sh[i0+1u]=sh1;g_pp_tsh_sh[i0+2u]=sh2; g_pp_tsh_sh[i0+3u]=sh3;g_pp_tsh_sh[i0+4u]=sh4;g_pp_tsh_sh[i0+5u]=sh5;g_pp_tsh_sh[i0+6u]=sh6;
for(u32 si=0u;si<R42_NSH;si++){g_pp_tsh_w6[i0+si]=pp_find_ds0_wit_exact((0u-d15)-g_pp_tsh_sh[i0+si],neg4);}
g_pp_tsh_d7_0[i0+0u]=0u;g_pp_tsh_d7_1[i0+0u]=0u;g_pp_tsh_w7_0[i0+0u]=0u;g_pp_tsh_w7_1[i0+0u]=0u; g_pp_tsh_d7_0[i0+1u]=4u;g_pp_tsh_d7_1[i0+1u]=0xFFFFFFFCu; g_pp_tsh_w7_0[i0+1u]=((((sh1>>17u)&1u))<<19u)|((((sh1>>31u)&1u))<<13u); g_pp_tsh_w7_1[i0+1u]=4u|((((sh1>>17u)&1u)^1u)<<19u)|((((sh1>>31u)&1u)^1u)<<13u); g_pp_tsh_d7_0[i0+2u]=4u;g_pp_tsh_d7_1[i0+2u]=0xFFFFFFFCu; g_pp_tsh_w7_0[i0+2u]=((((sh2>>17u)&1u))<<19u)|((((sh2>>31u)&1u))<<13u);
g_pp_tsh_w7_1[i0+2u]=4u|((((sh2>>17u)&1u)^1u)<<19u)|((((sh2>>31u)&1u)^1u)<<13u); g_pp_tsh_d7_0[i0+3u]=(1u<<26u)+(1u<<22u)+(1u<<11u);g_pp_tsh_d7_1[i0+3u]=(0u-(1u<<26u))+(1u<<22u)+(1u<<11u);
g_pp_tsh_w7_0[i0+3u]=pp_find_ds0_wit_exact(g_pp_tsh_d7_0[i0+3u],sh3);g_pp_tsh_w7_1[i0+3u]=pp_find_ds0_wit_exact(g_pp_tsh_d7_1[i0+3u],sh3);
g_pp_tsh_d7_0[i0+4u]=(1u<<26u)+(1u<<22u)+(1u<<11u);g_pp_tsh_d7_1[i0+4u]=(0u-(1u<<26u))+(1u<<22u)+(1u<<11u);
g_pp_tsh_w7_0[i0+4u]=pp_find_ds0_wit_exact(g_pp_tsh_d7_0[i0+4u],sh4);g_pp_tsh_w7_1[i0+4u]=pp_find_ds0_wit_exact(g_pp_tsh_d7_1[i0+4u],sh4);
g_pp_tsh_d7_0[i0+5u]=(1u<<26u)+(1u<<22u)+(1u<<11u)+2u;g_pp_tsh_d7_1[i0+5u]=(0u-(1u<<26u))+(1u<<22u)+(1u<<11u)-2u;
g_pp_tsh_w7_0[i0+5u]=pp_find_ds0_wit_exact(g_pp_tsh_d7_0[i0+5u],sh5);g_pp_tsh_w7_1[i0+5u]=pp_find_ds0_wit_exact(g_pp_tsh_d7_1[i0+5u],sh5);
g_pp_tsh_d7_0[i0+6u]=(1u<<28u)+(1u<<24u)+(1u<<13u)+4u;g_pp_tsh_d7_1[i0+6u]=(0u-(1u<<28u))+(1u<<24u)+(1u<<13u)-4u;
g_pp_tsh_w7_0[i0+6u]=pp_find_ds0_wit_exact(g_pp_tsh_d7_0[i0+6u],sh6);g_pp_tsh_w7_1[i0+6u]=pp_find_ds0_wit_exact(g_pp_tsh_d7_1[i0+6u],sh6);
}}
LOCAL_COLD void pp_derive_f6_aff_table(void){
static const u32 ks[9]={5u,8u,10u,12u,15u,19u,21u,24u,27u},mps[9]={1u,2u,2u,1u,2u,2u,2u,2u,2u}; u32 s0inv_r[32],s0T_r[32],T=0u-g_pp_dw_m4;pprev_init_s0lin(s0inv_r,s0T_r);
for(u32 b01=0u;b01<32u;b01++){
u32 fam=(b01>>4u)&1u; u32 d15=(fam?g_pp_d15_b1:g_pp_d15_b0)+(((b01>>3u)&1u)<<25u)+(((b01>>2u)&1u)<<23u)+(((b01>>1u)&1u)<<21u)+((b01&1u)<<19u);
for(u32 si=0u;si<R42_NSH;si++){
u32 bi=b01*R42_NSH+si,d6=(0u-d15)-g_pp_tsh_sh[bi],ns=0u,bw=0u;
(void)pp_derive_f6_aff_table_rev(d6,T,ks,9u,mps,2u,s0inv_r,s0T_r,&g_pp_f6_am[bi*18u],&g_pp_f6_na[bi*9u],&g_pp_f6_ar[bi*9u],&ns,&bw);
g_pp_f6_cnt[bi]=ns;
}}}
LOCAL_COLD void preprocess_derive_05fe_constants(void){
u32 dk=1u<<31u;u32 x1=s0(dk),y1=s1(dk),x2=s0(x1),x3=s0(x2),y3=s1(x2); u32 s0_dk=S0(dk),s1_dk=S1(dk),s1s1_dk=S1(s1_dk),r11_dk=((dk>>11u)|(dk<<21u)),r2_dk=((dk>>2u)|(dk<<30u)); g_pp_dk=dk;g_pp_dw_m1=x1;g_pp_core_m_e19=s0_dk;g_pp_core_e1_19=s0_dk;g_pp_core_e2_19=0u; g_pp_core_m_e20=s1s1_dk;g_pp_core_e1_20=s1s1_dk&s0_dk;g_pp_core_e2_20=s1s1_dk&~s0_dk; g_pp_core_de18=dk-g_pp_core_e1_20;g_pp_core_m_a19=s0_dk|s1_dk;g_pp_ring_apm=dk|g_pp_core_m_a19;g_pp_core_xa=g_pp_ring_apm;
g_pp_core_a2_19=s0_dk|r11_dk;g_pp_core_a1_19=s1_dk&~r11_dk; g_pp_core_ve4=g_pp_core_m_e19&~g_pp_core_e1_20;g_pp_core_me4=(g_pp_core_ve4|g_pp_core_e2_20)|r11_dk; g_pp_core_ve4_2q=g_pp_core_ve4&~r11_dk;g_pp_core_me4_2q=g_pp_core_me4&~r11_dk; g_pp_cg25_mask_u4=(dk>>1u)|g_pp_core_e1_20; g_pp_de15_xor=dk^g_pp_core_e1_20;g_pp_s1_de15_xor=S1(g_pp_de15_xor); {u32 aug_l[32] __attribute__((aligned(32)));u32 aug_r[32] __attribute__((aligned(32)));
for(u32 r=0u;r<32u;r++){aug_l[r]=0u;aug_r[r]=1u<<r;}
for(u32 j=0u;j<32u;j++){u32 col=s0(1u<<j);for(u32 r=0u;r<32u;r++)aug_l[r]|=((col>>r)&1u)<<j;}
for(u32 c=0u;c<32u;c++){
u32 pv=c;while(pv<32u&&!((aug_l[pv]>>c)&1u))pv++;
if(pv!=c&&pv<32u){u32 tl=aug_l[c];aug_l[c]=aug_l[pv];aug_l[pv]=tl;u32 tr=aug_r[c];aug_r[c]=aug_r[pv];aug_r[pv]=tr;}
for(u32 r=0u;r<32u;r++)if(r!=c&&((aug_l[r]>>c)&1u)){aug_l[r]^=aug_l[c];aug_r[r]^=aug_r[c];}}
for(u32 r=0u;r<32u;r++)g_pp_s0inv_rows[r]=aug_r[r];}
for(u32 m=0u;m<8u;m++)g_pp_img[m]=pp_signed_from_mask(y1,m);
for(u32 i=0u;i<512u;i++){g_pp_x3_k[i]=0u;g_pp_x3_v[i]=0u;}
for(u32 i=0u;i<256u;i++){g_pp_y3_k[i]=0u;g_pp_y3_v[i]=0u;}
for(u32 j=0u;j<256u;j++){u32 d=pp_signed_from_mask(x3,j);g_pp_x3[j]=d;u32 idx=pp_hash(d)&511u;for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&511u;if(!g_pp_x3_v[sl]){g_pp_x3_k[sl]=d;g_pp_x3_v[sl]=(u16)(j+1u);break;}}}
for(u32 k=0u;k<128u;k++){u32 d=pp_signed_from_mask(y3,k)-dk;g_pp_y3[k]=d;u32 idx=pp_hash(d)&255u;for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&255u;if(!g_pp_y3_v[sl]){g_pp_y3_k[sl]=d;g_pp_y3_v[sl]=(u16)(k+1u);break;}}}
u32 best_d2=0u,best_ad2=~0u,best_neg2=1u,best_gm2=0u;
for(u32 m=0u;m<8u;m++){
u32 d2=pp_signed_from_mask(x2,m),t_0=0u-d2,sm=SHA256_IV_1,ok=0u;
for(u32 it=0u;it<4096u;it++){sm=pp_xs32(sm);if(ds0_add(sm&~x1,g_pp_dw_m1)==t_0){ok=1u;break;}}
if(!ok)continue;
u32 neg=(d2&dk)?1u:0u,ad=neg?(0u-d2):d2;
if(ad>best_ad2||(ad==best_ad2&&neg>best_neg2))continue;
for(u32 ii=0u;ii<32768u;ii++)g_pp_ht_c[ii]=0u;
u32 sp=SHA256_IV_4,gm=0u;
for(u32 it=0u;it<4194304u;it++){sp=pp_xs32(sp);u32 t3=0u-ds0_add(sp,d2);if((t3&0x7Fu)==0u){u32 j1=pp_x3_get(t3);if(j1){u32 t7=(0u-ds1_add(sp,d2))-dk;u32 k1=pp_y3_get(t7);if(k1){u32 sl=((j1-1u)<<7u)|(k1-1u);if(g_pp_ht_c[sl]<65535u){g_pp_ht_c[sl]++;if((u32)g_pp_ht_c[sl]>gm)gm=(u32)g_pp_ht_c[sl];}}}}}
if(ad<best_ad2||neg<best_neg2||gm>best_gm2){best_ad2=ad;best_neg2=neg;best_gm2=gm;best_d2=d2;}}
g_pp_dw_m2=best_d2; u32 b_s01=99u,b_naf=99u,b_pop=99u,lo19_opt=0u;
for(u32 j=0u;j<256u;j++){
u32 d=g_pp_x3[j];if(d&dk)continue; u32 sp01=pp_popcnt32(s0(d))+pp_popcnt32(s1(d)),nw=pp_naf_wt32(d),pc=pp_popcnt32(d);
if(sp01<b_s01||(sp01==b_s01&&(nw<b_naf||(nw==b_naf&&pc<b_pop)))){b_s01=sp01;b_naf=nw;b_pop=pc;lo19_opt=d&0x7ffffu;}}
u32 lo19_mir=(0u-lo19_opt)&0x7ffffu; u32 d_opt=~0u,d_mir=~0u;
for(u32 j=0u;j<256u;j++){
u32 d=g_pp_x3[j];if(d&dk)continue;
if((d&0x7ffffu)==lo19_opt&&d<d_opt)d_opt=d;
if((d&0x7ffffu)==lo19_mir&&d<d_mir)d_mir=d;}
u32 best_d3=(d_mir<=d_opt)?d_mir:d_opt,alt_d3=(d_mir<=d_opt)?d_opt:d_mir; g_pp_d15_b0=best_d3;g_pp_d15_b1=alt_d3;g_pp_d15_diff=alt_d3-best_d3;g_pp_dw_m3=best_d3;
for(u32 i=0u;i<32768u;i++)g_pp_ht_c[i]=0u;
u32 s15=SHA256_IV_4;
for(u32 it=0u;it<16777216u;it++){s15=pp_xs32(s15);u32 t3=0u-ds0_add(s15,best_d2);if((t3&0x7Fu)==0u){u32 j1=pp_x3_get(t3);if(j1){u32 t7=(0u-ds1_add(s15,best_d2))-dk;u32 k1=pp_y3_get(t7);if(k1){u32 sl=((j1-1u)<<7u)|(k1-1u);if(g_pp_ht_c[sl]<65535u)g_pp_ht_c[sl]++;}}}}
u32 gmax=0u;for(u32 i=0u;i<32768u;i++)if((u32)g_pp_ht_c[i]>gmax)gmax=(u32)g_pp_ht_c[i]; u32 thr=gmax-(gmax>>2u),b_j=0u,b_pc=33u,b_mc=0u;
for(u32 j=0u;j<256u;j++){
u32 bj=0u;for(u32 k=0u;k<128u;k++){u32 c=(u32)g_pp_ht_c[(j<<7u)|k];if(c>bj)bj=c;}
if(bj<thr)continue;
u32 cd3=g_pp_x3[j],pc=pp_popcnt32(cd3);if(pc>b_pc)continue;
for(u32 z=0u;z<32768u;z++){g_pp_ht_k[z]=0u;g_pp_ht_ab[z]=0u;}
u32 sq=SHA256_IV_6,mc=0u;
for(u32 it=0u;it<1048576u;it++){sq=pp_xs32(sq);u32 sa=s0(sq+cd3),sb=s0(sq);if(pp_popcnt32(sa^sb)<=10u&&(ds1_add(sq,cd3)&0xFu)==0u){u32 d4q=sb-sa;if(!d4q)continue;u32 ix=pp_hash(d4q)&32767u;for(u32 pr=0u;pr<32u;pr++){u32 sl=(ix+pr)&32767u;if(!g_pp_ht_ab[sl]){g_pp_ht_k[sl]=d4q;g_pp_ht_ab[sl]=1u;if(1u>mc)mc=1u;break;}if(g_pp_ht_k[sl]==d4q){g_pp_ht_ab[sl]++;if(g_pp_ht_ab[sl]>mc)mc=g_pp_ht_ab[sl];break;}}}}
if(mc>=100u&&(pc<b_pc||(pc==b_pc&&mc>b_mc))){b_pc=pc;b_mc=mc;b_j=j;}}
u32 y3_pk0=0u,y3_pk1=0u,y3_pk2=0u,y3_pk3=0u,kb=1u;
for(u32 k=0u;k<32u;k++){
if((u32)g_pp_ht_c[(b_j<<7u)|k]>=thr)y3_pk0|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+32u)]>=thr)y3_pk1|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+64u)]>=thr)y3_pk2|=kb;
if((u32)g_pp_ht_c[(b_j<<7u)|(k+96u)]>=thr)y3_pk3|=kb;
kb<<=1u;}
for(u32 i=0u;i<32768u;i++){g_pp_ht_k[i]=0u;g_pp_ht_c[i]=0u;g_pp_ht_ab[i]=0u;}
{u32 s14=SHA256_IV_6;
for(u32 it=0u;it<16777216u;it++){s14=pp_xs32(s14);u32 sa=s0(s14+best_d3),sb=s0(s14);if(pp_popcnt32(sa^sb)<=10u&&(ds1_add(s14,best_d3)&0xFu)==0u){u32 d4=sb-sa;if(!d4)continue;u32 idx=pp_hash(d4)&32767u;for(u32 p=0u;p<32u;p++){u32 sl=(idx+p)&32767u;if(!g_pp_ht_c[sl]){g_pp_ht_k[sl]=d4;g_pp_ht_c[sl]=1u;break;}if(g_pp_ht_k[sl]==d4){if(g_pp_ht_c[sl]<65535u)g_pp_ht_c[sl]++;break;}}}}
for(u32 r=0u;r<32u;r++)g_pp_s0_rows[r]=0u;
for(u32 j=0u;j<32u;j++){u32 col=s0(1u<<j);for(u32 r=0u;r<32u;r++)g_pp_s0_rows[r]|=((col>>r)&1u)<<j;}
u32 t_vals[16] __attribute__((aligned(32))),t_n0[16] __attribute__((aligned(32))),t_n1[16] __attribute__((aligned(32))),nt=0u,ndg=0u;
for(u32 a=0u;a<8u;a++)if((g_pp_img[a]&dk)==0u){for(u32 b=a;b<8u;b++)if((g_pp_img[b]&dk)==0u){
u32 T=0u-(g_pp_img[a]+g_pp_img[b]),dup=0u;
for(u32 z=0u;z<nt;z++)if(t_vals[z]==T){dup=1u;break;}
if(!dup&&nt<16u){u32 nx=pp_enum_dg(T,0u,0u,0u,ndg);if(nx<2048u){t_vals[nt]=T;t_n0[nt]=ndg;t_n1[nt]=nx;ndg=nx;nt++;}}}}
u32 nd4=0u;
for(u32 sl=0u;sl<32768u&&nd4<128u;sl++){
if(g_pp_ht_c[sl]<16u)continue;
u32 d4=g_pp_ht_k[sl],scnt=0u;
for(u32 z=0u;z<nt;z++)if(pp_f14_exact_sat(d4,t_vals[z],t_n0[z],t_n1[z]))scnt++;
if(scnt>0u){g_pp_ht_ab[4128u+nd4]=d4;g_pp_ht_ab[4256u+nd4]=scnt;g_pp_ht_ab[4384u+nd4]=(u32)g_pp_ht_c[sl];nd4++;}}
u32 best_d4=~0u,best_sat=0u,best_dist=~0u,fv6_calls=0u;
for(u32 q=0u;q<nd4&&fv6_calls+2u<=PP_DS0_CALL_CAP;q++){
u32 d4c=g_pp_ht_ab[4128u+q],neg4c=0u-d4c,scnt=g_pp_ht_ab[4256u+q]; u32 dist=(d4c>(dk>>2u))?(d4c-(dk>>2u)):((dk>>2u)-d4c);
if(scnt<best_sat||(scnt==best_sat&&(dist>best_dist||(dist==best_dist&&d4c>=best_d4))))continue;
u32 fm0=0u,fv0=0u,c0=0u,fm1=0u,fv1=0u,c1=0u; u32 ok0=pp_solve_fv6_cube(0u-g_pp_d15_b0,neg4c,&fm0,&fv0,&c0);fv6_calls++; u32 ok1=pp_solve_fv6_cube(0u-g_pp_d15_b1,neg4c,&fm1,&fv1,&c1);fv6_calls++;
if(ok0&&ok1&&fm0==fm1&&pp_popcnt32(fm0)==9u&&c0>=16384u&&c1>=16384u){
best_sat=scnt;best_dist=dist;best_d4=d4c;}}
u32 best_d5=0u-g_pp_img[6]; u32 fm0=0u,fv0=0u,c0=0u,fm1=0u,fv1=0u,c1=0u;
if(fv6_calls+2u<=PP_DS0_CALL_CAP){
(void)pp_solve_fv6_cube(0u-g_pp_d15_b0,0u-best_d4,&fm0,&fv0,&c0); (void)pp_solve_fv6_cube(0u-g_pp_d15_b1,0u-best_d4,&fm1,&fv1,&c1);}
g_pp_fm6_mask=fm0;g_pp_fv_base_0=fv0;g_pp_fv_base_1=fv1; g_pp_dw_m4=best_d4;g_pp_dw_m5=best_d5;g_pp_t_wt1=0u;g_pp_dw_front=0u-best_d3; g_pp_dw_next=0u;}
{u32 sr=SHA256_IV_0,wr=0u,t1_0=0u-g_pp_dw_m1,t5=0u-g_pp_dw_m5;
for(u32 i=0u;i<4096u;i++){sr=pp_xs32(sr);if(wr==0u&&ds0_add(sr,dk)==t1_0&&ds1_add(sr,dk)==t5)wr=sr;}
g_pp_w_ref=wr;}
{u32 wm=0x448f88a1u,t0_m1=0u-g_pp_dw_m2;g_pp_dw_m6=0u-ds1_add(wm,g_pp_dw_m1);u32 t1_m1=0u-g_pp_dw_m6;u32 forbid=g_pp_core_xa|g_pp_core_m_e20|g_pp_core_me4,s1_me20=S1(g_pp_core_m_e20),ks=0u,bit=1u;
for(u32 b=0u;b<32u;b++){if((bit&forbid)==0u&&(S1(bit)&s1_me20)==0u&&ds0_add(wm^bit,g_pp_dw_m1)==t0_m1&&ds1_add(wm^bit,g_pp_dw_m1)==t1_m1)ks|=bit;bit<<=1u;}
u32 v4=(1u<<4u)|(1u<<23u),v2=(1u<<2u)|(1u<<21u)|(1u<<30u);
if((v4&forbid)==0u&&(S1(v4)&s1_me20)==0u&&ds0_add(wm^v4,g_pp_dw_m1)==t0_m1&&ds1_add(wm^v4,g_pp_dw_m1)==t1_m1)ks|=v4;
if((v2&forbid)==0u&&(S1(v2)&s1_me20)==0u&&ds0_add(wm^v2,g_pp_dw_m1)==t0_m1&&ds1_add(wm^v2,g_pp_dw_m1)==t1_m1)ks|=v2;
g_pp_w_m1=wm;g_pp_k6_sup=ks;g_pp_cg25_mask_u2=ks|(r2_dk>>1u);g_pp_cg25_val_u2=(1u<<23u)|(1u<<7u)|(1u<<2u); g_pp_cg25_mask_u0=g_pp_cg25_mask_u2|(r11_dk>>1u)|(r2_dk>>2u)|(S1(1u<<6u)&S1(1u<<25u)); g_pp_cg25_val_u0=g_pp_cg25_val_u2|(r11_dk>>1u)|(r2_dk>>1u);}
g_pp_ring_ca=R42_RING_CA_HEX;g_pp_ring_ce=R42_RING_CE_HEX;g_pp_A_top=g_pp_ring_ca+g_pp_w_ref;g_pp_E_top=g_pp_ring_ce+g_pp_w_ref;{u32 best_d7=~0u,max_c11=0u,kbit=1u;
for(u32 k=0u;k<128u;k++){u32 is_pk=(k<32u)?(y3_pk0&kbit):(k<64u)?(y3_pk1&kbit):(k<96u)?(y3_pk2&kbit):(y3_pk3&kbit);kbit=(kbit<<1u)|(kbit>>31u);u32 c11=0u;if(is_pk){u32 d7=g_pp_y3[k],t11=0u-d7,s11=SHA256_IV_4^k^(k<<13u);for(u32 it=0u;it<262144u;it++){s11=pp_xs32(s11);if(ds0_add(s11,g_pp_dw_m6)==t11)c11++;}}g_pp_ht_c[k]=(u16)c11;if(c11>max_c11)max_c11=c11;}
u32 thr11=max_c11>>1u;for(u32 k=0u;k<128u;k++)if((u32)g_pp_ht_c[k]>=thr11&&(g_pp_y3[k]&dk)!=0u&&g_pp_y3[k]<best_d7)best_d7=g_pp_y3[k]; g_pp_dw_m7=best_d7;u32 s2=SHA256_IV_4,w2=0u,t0_2=0u-g_pp_dw_m3,t1_2=0u-(g_pp_dw_m7+dk);for(u32 i=0u;i<4194304u;i++){s2=pp_xs32(s2);if(w2==0u&&((s2>>25u)&1u)&&ds0_add(s2,g_pp_dw_m2)==t0_2&&ds1_add(s2,g_pp_dw_m2)==t1_2)w2=s2;}g_pp_w_m2_wit=w2;}
{u32 neg4=0u-g_pp_dw_m4;for(u32 bi=0u;bi<32u;bi++){u32 _fam=(bi>>4u)&1u,_u0=(bi>>3u)&1u,_u1=(bi>>2u)&1u,_u2=(bi>>1u)&1u,_u3=bi&1u;u32 d15=(_fam?g_pp_d15_b1:g_pp_d15_b0)+(_u0<<25u)+(_u1<<23u)+(_u2<<21u)+(_u3<<19u),d6=0u-d15,sf=SHA256_IV_3^(bi*0x9e3779b9u),wff=0u;for(u32 i=0u;i<4194304u;i++){sf=pp_xs32(sf);if(wff==0u&&ds0_add(sf,d6)==neg4)wff=sf;}g_pp_wf_wit[bi]=wff;}}
g_pp_KW_topL=SHA256_K_18+g_pp_w_ref;g_pp_KW_topR=SHA256_K_18+(g_pp_w_ref+dk);g_pp_KW_m1L=SHA256_K_17+0x448f88a1u;g_pp_KW_m1R=SHA256_K_17+(0x448f88a1u+g_pp_dw_m1);g_pp_K_m2R=SHA256_K_16+g_pp_dw_m2;g_pp_KW_m3R=SHA256_K_15+g_pp_dw_m3; g_pp_d13[0]=g_pp_d13_0=g_pp_img[7];g_pp_d13[1]=g_pp_d13_1=g_pp_img[6];g_pp_d13[2]=g_pp_d13_2=g_pp_img[5];g_pp_d13[3]=g_pp_d13_3=g_pp_img[4];
g_pp_d13_imj0[0]=g_pp_img[7];g_pp_d13_imj1[0]=g_pp_img[5];g_pp_d13_imj0[1]=g_pp_img[6];g_pp_d13_imj1[1]=g_pp_img[4]; g_pp_d13_imj0[2]=g_pp_img[7];g_pp_d13_imj1[2]=g_pp_img[5];g_pp_d13_imj0[3]=g_pp_img[6];g_pp_d13_imj1[3]=g_pp_img[4];
for(u32 di=0u;di<4u;di++){u32 t0=0u-g_pp_dw_m1,t5=0u-g_pp_d13[di],sr=SHA256_IV_0^(di*0x9e3779b9u),wr=0u;for(u32 i=0u;i<65536u;i++){sr=pp_xs32(sr);if(wr==0u&&ds0_add(sr,dk)==t0&&ds1_add(sr,dk)==t5)wr=sr;}g_pp_w18[di]=wr;}
for(u32 r=0u;r<32u;r++)g_pp_s0_rows[r]=0u;
for(u32 j=0u;j<32u;j++){u32 col=s0(1u<<j);for(u32 r=0u;r<32u;r++)g_pp_s0_rows[r]|=((col>>r)&1u)<<j;}
g_pp_w14_t[0]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[0]-g_pp_d13_imj0[0]); g_pp_w14_t[1]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[0]-g_pp_d13_imj1[0]); g_pp_w14_t[2]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[1]-g_pp_d13_imj0[1]); g_pp_w14_t[3]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[1]-g_pp_d13_imj1[1]); g_pp_w14_t[4]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[2]-g_pp_d13_imj1[2]); g_pp_w14_t[5]=pp_find_w14_wit(g_pp_dw_m4,0u-g_pp_d13[3]-g_pp_d13_imj1[3]);
g_pp_DW_FP=g_pp_dw_front+g_pp_dw_m4;g_pp_S0_MA19=S0(g_pp_core_m_a19);g_pp_S0_DK=S0(dk);g_pp_S1_ME20=S1(g_pp_core_m_e20);g_pp_S1_ME19=S1(g_pp_core_m_e19);pp_derive_tsh_table();pp_derive_f6_aff_table();}

static r42_dc1_stash_t g_v10_st;static r42_krey64_fast_t g_v10_krey;
#define _P1RD(N) static u64 g_p1_rlo_##N,g_p1_rhi_##N;static u32 g_p1_hc_##N;
_P1RD(q_b0)_P1RD(q)_P1RD(p15_c)_P1RD(p15_r)_P1RD(p16_c)_P1RD(p16_r)_P1RD(ex1_r15)_P1RD(ex1_r16)
_P1RD(ex1_rr)_P1RD(b31_rr)_P1RD(fuse_b15_bok)_P1RD(fuse_b16_bok)_P1RD(fuse_b23_bok)_P1RD(fuse_b25_bok)_P1RD(fuse_b28_bok)_P1RD(adv0_b)
_P1RD(adv0_15)_P1RD(adv0_16)_P1RD(adv0_1516)_P1RD(advc_b)_P1RD(advc_15)_P1RD(advc_16)_P1RD(advc_1516)_P1RD(advr15_b)
_P1RD(advr15_16)_P1RD(advr16_b)_P1RD(advr16_15)_P1RD(advrr_b)_P1RD(pair_q01)_P1RD(pair_q23)_P1RD(pair_p15_c)_P1RD(pair_p15_r16)
_P1RD(pair_p16_c)_P1RD(pair_p16_r15)_P1RD(quad_q)_P1RD(ps_sh5_cmp)_P1RD(ps_sh5_mchk)_P1RD(ps_sh5_upda)_P1RD(ps_sh5_updb)_P1RD(ps_sh5_ins)
_P1RD(ps_sh5c_ins)_P1RD(ps_sa6_cmp)_P1RD(ps_sa6_ins)_P1RD(ps_sb6_cmp)_P1RD(ps_sb6_mchk)_P1RD(ps_sb6_updb)_P1RD(ps_sb6_ins)_P1RD(ps_sb6c_ins)
_P1RD(ps_sa10_cmp)_P1RD(ps_sa10_ins)_P1RD(ps_sa10c_ins)_P1RD(ps_sb10_cmp)_P1RD(ps_sb10_mchk)_P1RD(ps_sb10_updb)_P1RD(ps_sb10_ins)_P1RD(ps_sb10c_ins)
_P1RD(b4)_P1RD(b4_f1)_P1RD(lb_el_b19)_P1RD(lb_el_sub)_P1RD(lb_el_prop)_P1RD(lb_el_tail)_P1RD(lrh1_d0)_P1RD(lrh1_sub)
_P1RD(lrh1_tail)_P1RD(lrh2_d0)_P1RD(lrh2_dpm)_P1RD(lrh2_sub)_P1RD(lrh2_tail)_P1RD(eq17_raw)_P1RD(eq17)_P1RD(d3_b0_pair)
_P1RD(d3_b0_m0)_P1RD(d3_b0_m1)_P1RD(d3_b2_pair)_P1RD(d3_b2_m0)_P1RD(d3_b2_m1)_P1RD(d3_cu)_P1RD(d3_fu)_P1RD(s2)
_P1RD(s3)_P1RD(s4)
#undef _P1RD
/* ===== v10.4b M9e P=1 Zero-Partition Per-Slot Masked Shift Registers (ZERO arrays, ZERO switch, ZERO varshift!) ===== */
ALWAYS_INLINE u32 v104b_oh4(u32 b){
u32 b0=b&1u,b1=(b>>1u)&1u,nb0=b0^1u,nb1=b1^1u; return (nb1&nb0)|((nb1&b0)<<1u)|((b1&nb0)<<2u)|((b1&b0)<<3u); }
ALWAYS_INLINE u32 v104b_oh16(u32 b){
u32 b0=b&1u,b1=(b>>1u)&1u,b2=(b>>2u)&1u,b3=(b>>3u)&1u; u32 nb0=b0^1u,nb1=b1^1u,nb2=b2^1u,nb3=b3^1u; u32 g0=nb1&nb0,g1=nb1&b0,g2=b1&nb0,g3=b1&b0; u32 h0=nb3&nb2,h1=nb3&b2,h2=b3&nb2,h3=b3&b2; return (h0&g0)|((h0&g1)<<1u)|((h0&g2)<<2u)|((h0&g3)<<3u)
      |((h1&g0)<<4u)|((h1&g1)<<5u)|((h1&g2)<<6u)|((h1&g3)<<7u)
      |((h2&g0)<<8u)|((h2&g1)<<9u)|((h2&g2)<<10u)|((h2&g3)<<11u)
      |((h3&g0)<<12u)|((h3&g1)<<13u)|((h3&g2)<<14u)|((h3&g3)<<15u); }
/* Exact 2:1 mux trees: 9 g for mux4, 45 g for mux16 (zero varshifts!) */
ALWAYS_INLINE u32 v104b_mux4(u32 m,u32 mb){
u32 m0=m&1u,m1=(m>>1u)&1u,m2=(m>>2u)&1u,m3=(m>>3u)&1u; u32 b0=mb&1u,b1=(mb>>1u)&1u; u32 l0=m0^(b0&(m0^m1)),l1=m2^(b0&(m2^m3)); return l0^(b1&(l0^l1)); }
ALWAYS_INLINE u32 v104b_mux16(u32 m,u32 mb){
u32 b01=mb&3u,b23=(mb>>2u)&3u; u32 r0=v104b_mux4(m&15u,b01),r1=v104b_mux4((m>>4u)&15u,b01); u32 r2=v104b_mux4((m>>8u)&15u,b01),r3=v104b_mux4((m>>12u)&15u,b01); return v104b_mux4(r0|(r1<<1u)|(r2<<2u)|(r3<<3u),b23); }

#define _V104B_TK_R(nm,cp,ret) do{r42_v5c_ring64x64_tick(&g_p1_rlo_##nm,&g_p1_rhi_##nm,&g_p1_hc_##nm,(cp));if(!g_p1_dfs_go)return (ret);}while(0)
#define _V104B_TK_V(nm,cp) do{r42_v5c_ring64x64_tick(&g_p1_rlo_##nm,&g_p1_rhi_##nm,&g_p1_hc_##nm,(cp));if(!g_p1_dfs_go)return;}while(0)

typedef struct{u32 s0,s1;}v104b_sr2_t; ALWAYS_INLINE void v104b_sr2_rst(v104b_sr2_t*r){r->s0=r->s1=0xFFFFFFFFu;}
ALWAYS_INLINE u32 v104b_sr2_chk(const v104b_sr2_t*r,u32 k){
_V104B_TK_R(ps_sa10_cmp,P1_SUB_CAP_PS_SA10_CMP,0u);if(r->s0==k)return 1u; _V104B_TK_R(ps_sa10_cmp,P1_SUB_CAP_PS_SA10_CMP,0u);if(r->s1==k)return 1u; return 0u; }
ALWAYS_INLINE u32 v104b_sr2_ins_ev(v104b_sr2_t*r,u32 k,u32*ek){*ek=r->s1;r->s1=r->s0;r->s0=k;return (u32)(*ek!=0xFFFFFFFFu);}
ALWAYS_INLINE void v104b_sr2_push(v104b_sr2_t*r,u32 k){r->s1=r->s0;r->s0=k;}

typedef struct{u32 s0,s1,s2,s3;}v104b_sr4_t; ALWAYS_INLINE void v104b_sr4_rst(v104b_sr4_t*r){r->s0=r->s1=r->s2=r->s3=0xFFFFFFFFu;}
ALWAYS_INLINE u32 v104b_sr4_chk(const v104b_sr4_t*r,u32 k){
_V104B_TK_R(ps_sa6_cmp,P1_SUB_CAP_PS_SA6_CMP,0u);if(r->s0==k)return 1u; _V104B_TK_R(ps_sa6_cmp,P1_SUB_CAP_PS_SA6_CMP,0u);if(r->s1==k)return 1u; _V104B_TK_R(ps_sa6_cmp,P1_SUB_CAP_PS_SA6_CMP,0u);if(r->s2==k)return 1u; _V104B_TK_R(ps_sa6_cmp,P1_SUB_CAP_PS_SA6_CMP,0u);if(r->s3==k)return 1u; return 0u; }
ALWAYS_INLINE void v104b_sr4_ins(v104b_sr4_t*r,u32 k){r->s3=r->s2;r->s2=r->s1;r->s1=r->s0;r->s0=k;}

/* b=5: single-bank 4a + 6a (tag 14b + 1b valid, mask 4b, a 1b) */
typedef struct{u32 cs0,cs1,cs2,cs3;u8 m0,m1,m2,m3,a0,a1,a2,a3;}v104b_csr4a_t; ALWAYS_INLINE void v104b_csr4a_rst(v104b_csr4a_t*r){r->cs0=r->cs1=r->cs2=r->cs3=0xFFFFFFFFu;r->m0=r->m1=r->m2=r->m3=r->a0=r->a1=r->a2=r->a3=0u;}
ALWAYS_INLINE u32 v104b_csr4a_chk(const v104b_csr4a_t*r,u32 cs,u32 mb,int*fidx){
*fidx=-1;u32 hm=0u,ha=0u;
#define _C4A(I) _V104B_TK_R(ps_sh5_cmp,P1_SUB_CAP_PS_SH5_CMP,0u);if(r->cs##I==cs){*fidx=I;hm=(u32)r->m##I;ha=(u32)r->a##I;goto _hit;}
_C4A(0)_C4A(1)_C4A(2)_C4A(3)
#undef _C4A
return 0u; _hit:_V104B_TK_R(ps_sh5_mchk,P1_SUB_CAP_PS_SH5_MCHK,0u);return ha|v104b_mux4(hm,mb); }
ALWAYS_INLINE u32 v104b_csr4a_ins(v104b_csr4a_t*r,u32 cs,u32 msk,u32 is_a,int fidx,u32*ecs,u8*em,u8*ea){
#define _U4A(I) if(fidx==I){if(is_a){_V104B_TK_R(ps_sh5_upda,P1_SUB_CAP_PS_SH5_UPDA,0u);r->a##I=1u;}else{_V104B_TK_R(ps_sh5_updb,P1_SUB_CAP_PS_SH5_UPDB,0u);r->m##I=(u8)(r->m##I|msk);}return 0u;}
_U4A(0)_U4A(1)_U4A(2)_U4A(3)
#undef _U4A
_V104B_TK_R(ps_sh5_ins,P1_SUB_CAP_PS_SH5_INS,0u); *ecs=r->cs3;*em=r->m3;*ea=r->a3; r->cs3=r->cs2;r->m3=r->m2;r->a3=r->a2;r->cs2=r->cs1;r->m2=r->m1;r->a2=r->a1;r->cs1=r->cs0;r->m1=r->m0;r->a1=r->a0; r->cs0=cs;r->m0=(u8)(is_a?0u:msk);r->a0=(u8)(is_a?1u:0u); return (u32)(*ecs!=0xFFFFFFFFu); }

typedef struct{u32 cs0,cs1,cs2,cs3,cs4,cs5;u8 m0,m1,m2,m3,m4,m5,a0,a1,a2,a3,a4,a5;}v104b_csr6a_t; ALWAYS_INLINE void v104b_csr6a_rst(v104b_csr6a_t*r){r->cs0=r->cs1=r->cs2=r->cs3=r->cs4=r->cs5=0xFFFFFFFFu;r->m0=r->m1=r->m2=r->m3=r->m4=r->m5=r->a0=r->a1=r->a2=r->a3=r->a4=r->a5=0u;}
ALWAYS_INLINE u32 v104b_csr6a_chk(const v104b_csr6a_t*r,u32 cs,u32 mb,int*fidx){
*fidx=-1;u32 hm=0u,ha=0u;
#define _C6A(I) _V104B_TK_R(ps_sh5_cmp,P1_SUB_CAP_PS_SH5_CMP,0u);if(r->cs##I==cs){*fidx=I;hm=(u32)r->m##I;ha=(u32)r->a##I;goto _hit;}
_C6A(0)_C6A(1)_C6A(2)_C6A(3)_C6A(4)_C6A(5)
#undef _C6A
return 0u; _hit:_V104B_TK_R(ps_sh5_mchk,P1_SUB_CAP_PS_SH5_MCHK,0u);return ha|v104b_mux4(hm,mb); }
ALWAYS_INLINE void v104b_csr6a_upd(v104b_csr6a_t*r,u32 msk,u32 is_a,int fidx){
#define _U6A(I) if(fidx==I){if(is_a){_V104B_TK_V(ps_sh5_upda,P1_SUB_CAP_PS_SH5_UPDA);r->a##I=1u;}else{_V104B_TK_V(ps_sh5_updb,P1_SUB_CAP_PS_SH5_UPDB);r->m##I=(u8)(r->m##I|msk);}return;}
_U6A(0)_U6A(1)_U6A(2)_U6A(3)_U6A(4)_U6A(5)
#undef _U6A
}
ALWAYS_INLINE void v104b_csr6a_push(v104b_csr6a_t*r,u32 cs,u8 msk,u8 a){
_V104B_TK_V(ps_sh5c_ins,P1_SUB_CAP_PS_SH5C_INS); r->cs5=r->cs4;r->m5=r->m4;r->a5=r->a4;r->cs4=r->cs3;r->m4=r->m3;r->a4=r->a3; r->cs3=r->cs2;r->m3=r->m2;r->a3=r->a2;r->cs2=r->cs1;r->m2=r->m1;r->a2=r->a1;r->cs1=r->cs0;r->m1=r->m0;r->a1=r->a0; r->cs0=cs;r->m0=msk;r->a0=a; }

/* b=6: single-bank sa4 + sb6(3) + sb6c(4) [M9e] */
typedef struct{u32 cs0,cs1,cs2;u8 m0,m1,m2;}v104b_csr3_t; ALWAYS_INLINE void v104b_csr3_rst(v104b_csr3_t*r){r->cs0=r->cs1=r->cs2=0xFFFFFFFFu;r->m0=r->m1=r->m2=0u;}
ALWAYS_INLINE u32 v104b_csr3_chk(const v104b_csr3_t*r,u32 cs,u32 mb,int*fidx){
*fidx=-1;u32 hm=0u;
#define _C3(I) _V104B_TK_R(ps_sb6_cmp,P1_SUB_CAP_PS_SB6_CMP,0u);if(r->cs##I==cs){*fidx=I;hm=(u32)r->m##I;goto _hit;}
_C3(0)_C3(1)_C3(2)
#undef _C3
return 0u; _hit:_V104B_TK_R(ps_sb6_mchk,P1_SUB_CAP_PS_SB6_MCHK,0u);return v104b_mux4(hm,mb); }
ALWAYS_INLINE u32 v104b_csr3_ins(v104b_csr3_t*r,u32 cs,u32 msk,int fidx,u32*ecs,u8*em){
#define _U3(I) if(fidx==I){_V104B_TK_R(ps_sb6_updb,P1_SUB_CAP_PS_SB6_UPDB,0u);r->m##I=(u8)(r->m##I|msk);return 0u;}
_U3(0)_U3(1)_U3(2)
#undef _U3
_V104B_TK_R(ps_sb6_ins,P1_SUB_CAP_PS_SB6_INS,0u); *ecs=r->cs2;*em=r->m2; r->cs2=r->cs1;r->m2=r->m1;r->cs1=r->cs0;r->m1=r->m0;r->cs0=cs;r->m0=(u8)msk; return (u32)(*ecs!=0xFFFFFFFFu); }

typedef struct{u32 cs0,cs1,cs2,cs3;u8 m0,m1,m2,m3;}v104b_csr4_6_t; ALWAYS_INLINE void v104b_csr4_6_rst(v104b_csr4_6_t*r){r->cs0=r->cs1=r->cs2=r->cs3=0xFFFFFFFFu;r->m0=r->m1=r->m2=r->m3=0u;}
ALWAYS_INLINE u32 v104b_csr4_6_chk(const v104b_csr4_6_t*r,u32 cs,u32 mb,int*fidx){
*fidx=-1;u32 hm=0u;
#define _C46(I) _V104B_TK_R(ps_sb6_cmp,P1_SUB_CAP_PS_SB6_CMP,0u);if(r->cs##I==cs){*fidx=I;hm=(u32)r->m##I;goto _hit;}
_C46(0)_C46(1)_C46(2)_C46(3)
#undef _C46
return 0u; _hit:_V104B_TK_R(ps_sb6_mchk,P1_SUB_CAP_PS_SB6_MCHK,0u);return v104b_mux4(hm,mb); }
ALWAYS_INLINE void v104b_csr4_6_upd(v104b_csr4_6_t*r,u32 msk,int fidx){
#define _U46(I) if(fidx==I){_V104B_TK_V(ps_sb6_updb,P1_SUB_CAP_PS_SB6_UPDB);r->m##I=(u8)(r->m##I|msk);return;}
_U46(0)_U46(1)_U46(2)_U46(3)
#undef _U46
}
ALWAYS_INLINE void v104b_csr4_6_push(v104b_csr4_6_t*r,u32 cs,u8 msk){
_V104B_TK_V(ps_sb6c_ins,P1_SUB_CAP_PS_SB6C_INS); r->cs3=r->cs2;r->m3=r->m2;r->cs2=r->cs1;r->m2=r->m1;r->cs1=r->cs0;r->m1=r->m0;r->cs0=cs;r->m0=msk; }

/* b=10: single-bank sa2+sa2 + sb10(4) + sb10c(6) (tag 15b + 1b valid, mask 16b) */
typedef struct{u32 cs0,cs1,cs2,cs3;u16 m0,m1,m2,m3;}v104b_csr4_10_t; ALWAYS_INLINE void v104b_csr4_10_rst(v104b_csr4_10_t*r){r->cs0=r->cs1=r->cs2=r->cs3=0xFFFFFFFFu;r->m0=r->m1=r->m2=r->m3=0u;}
ALWAYS_INLINE u32 v104b_csr4_10_chk(const v104b_csr4_10_t*r,u32 cs,u32 mb,int*fidx){
*fidx=-1;u32 hm=0u;
#define _C410(I) _V104B_TK_R(ps_sb10_cmp,P1_SUB_CAP_PS_SB10_CMP,0u);if(r->cs##I==cs){*fidx=I;hm=(u32)r->m##I;goto _hit;}
_C410(0)_C410(1)_C410(2)_C410(3)
#undef _C410
return 0u; _hit:_V104B_TK_R(ps_sb10_mchk,P1_SUB_CAP_PS_SB10_MCHK,0u);return v104b_mux16(hm,mb); }
ALWAYS_INLINE u32 v104b_csr4_10_ins(v104b_csr4_10_t*r,u32 cs,u32 msk,int fidx,u32*ecs,u16*em){
#define _U410(I) if(fidx==I){_V104B_TK_R(ps_sb10_updb,P1_SUB_CAP_PS_SB10_UPDB,0u);r->m##I=(u16)(r->m##I|msk);return 0u;}
_U410(0)_U410(1)_U410(2)_U410(3)
#undef _U410
_V104B_TK_R(ps_sb10_ins,P1_SUB_CAP_PS_SB10_INS,0u); *ecs=r->cs3;*em=r->m3; r->cs3=r->cs2;r->m3=r->m2;r->cs2=r->cs1;r->m2=r->m1;r->cs1=r->cs0;r->m1=r->m0;r->cs0=cs;r->m0=(u16)msk; return (u32)(*ecs!=0xFFFFFFFFu); }

typedef struct{u32 cs0,cs1,cs2,cs3,cs4,cs5;u16 m0,m1,m2,m3,m4,m5;}v104b_csr6_10_t; ALWAYS_INLINE void v104b_csr6_10_rst(v104b_csr6_10_t*r){r->cs0=r->cs1=r->cs2=r->cs3=r->cs4=r->cs5=0xFFFFFFFFu;r->m0=r->m1=r->m2=r->m3=r->m4=r->m5=0u;}
ALWAYS_INLINE u32 v104b_csr6_10_chk(const v104b_csr6_10_t*r,u32 cs,u32 mb,int*fidx){
*fidx=-1;u32 hm=0u;
#define _C610(I) _V104B_TK_R(ps_sb10_cmp,P1_SUB_CAP_PS_SB10_CMP,0u);if(r->cs##I==cs){*fidx=I;hm=(u32)r->m##I;goto _hit;}
_C610(0)_C610(1)_C610(2)_C610(3)_C610(4)_C610(5)
#undef _C610
return 0u; _hit:_V104B_TK_R(ps_sb10_mchk,P1_SUB_CAP_PS_SB10_MCHK,0u);return v104b_mux16(hm,mb); }
ALWAYS_INLINE void v104b_csr6_10_upd(v104b_csr6_10_t*r,u32 msk,int fidx){
#define _U610(I) if(fidx==I){_V104B_TK_V(ps_sb10_updb,P1_SUB_CAP_PS_SB10_UPDB);r->m##I=(u16)(r->m##I|msk);return;}
_U610(0)_U610(1)_U610(2)_U610(3)_U610(4)_U610(5)
#undef _U610
}
ALWAYS_INLINE void v104b_csr6_10_push(v104b_csr6_10_t*r,u32 cs,u16 msk){
_V104B_TK_V(ps_sb10c_ins,P1_SUB_CAP_PS_SB10C_INS); r->cs5=r->cs4;r->m5=r->m4;r->cs4=r->cs3;r->m4=r->m3;r->cs3=r->cs2;r->m3=r->m2;r->cs2=r->cs1;r->m2=r->m1;r->cs1=r->cs0;r->m1=r->m0; r->cs0=cs;r->m0=msk; }

/* Single SR bank (9 structs only — ZERO 2-bank runtime muxing! 2-pass fk_pass in {0,1} resets per pass!) */
static v104b_csr4a_t g_sh5; static v104b_csr6a_t g_sh5c; static v104b_sr4_t g_sa6; static v104b_csr3_t g_sb6; static v104b_csr4_6_t g_sb6c; static v104b_sr2_t g_sa10,g_sa10c; static v104b_csr4_10_t g_sb10; static v104b_csr6_10_t g_sb10c; static u32 g_f_h18=0u,g_f_bsk=0u,g_f_eq=0u;
#define V102_O_CAP_Q 1048576u
#define V102_O_CAP_EQ17 16384u
static u64 g_oq_r0=1ULL,g_oq_r1=1ULL,g_oq_r2_0=1ULL,g_oq_r2_1=0ULL,g_oq_r2_2=0ULL,g_oq_r2_3=0ULL;static u32 g_oq_stop=0u; static u64 g_oeq_r0=1ULL,g_oeq_r1_0=1ULL,g_oeq_r1_1=0ULL,g_oeq_r1_2=0ULL,g_oeq_r1_3=0ULL;static u32 g_oeq_stop=0u;
ALWAYS_INLINE void v102_oq_tick(void){u64 l=(g_oq_r0>>1u)|(g_oq_r0<<63u);g_oq_r0=l;if(l&1ULL){u64 h=(g_oq_r1>>1u)|(g_oq_r1<<63u);g_oq_r1=h;if(h&1ULL){u64 t=g_oq_r2_0;g_oq_r2_0=(g_oq_r2_0>>1u)|(g_oq_r2_1<<63u);g_oq_r2_1=(g_oq_r2_1>>1u)|(g_oq_r2_2<<63u);g_oq_r2_2=(g_oq_r2_2>>1u)|(g_oq_r2_3<<63u);g_oq_r2_3=(g_oq_r2_3>>1u)|(t<<63u);if(g_oq_r2_0&1ULL){g_oq_stop=1u;}}}}
ALWAYS_INLINE void v102_oeq_tick(void){u64 l=(g_oeq_r0>>1u)|(g_oeq_r0<<63u);g_oeq_r0=l;if(l&1ULL){u64 t=g_oeq_r1_0;g_oeq_r1_0=(g_oeq_r1_0>>1u)|(g_oeq_r1_1<<63u);g_oeq_r1_1=(g_oeq_r1_1>>1u)|(g_oeq_r1_2<<63u);g_oeq_r1_2=(g_oeq_r1_2>>1u)|(g_oeq_r1_3<<63u);g_oeq_r1_3=(g_oeq_r1_3>>1u)|(t<<63u);if(g_oeq_r1_0&1ULL){g_oeq_stop=1u;}}}
typedef char _c99_chk_ocap[(V102_O_CAP_Q==1048576u&&V102_O_CAP_EQ17==16384u)?1:-1];

/* Exact lazy 1-bit el borrow & 2-bit signed rh carry (val = c0 - 2*c1 in {-2,-1,0,+1}, encoded as val+2 in {0,1,2,3}) */
ALWAYS_INLINE u32 v104b_fsub1(u32 orig,u32 sub,u32 br_in,u32*br_out){
u32 eff=orig^sub^br_in; *br_out=((orig^1u)&(sub|br_in))|(sub&br_in); return eff; }
ALWAYS_INLINE u32 v104b_lrh1_d0(u32 rh,u32 br,u32*nbr){u32 eff=rh^br;*nbr=(rh^1u)&br;return eff;}
ALWAYS_INLINE u32 v104b_lrh1_dm1(u32 rh,u32 br,u32*nbr){u32 eff=(rh^br)^1u;*nbr=(rh&(br^1u))^1u;return eff;}
ALWAYS_INLINE u32 v104b_lrh2_d0(u32 rh,u32 c0,u32 c1,u32*nc0,u32*nc1){
u32 eff=rh^c0,a=c0&rh; *nc1=c1&(a^1u);*nc0=(*nc1)|(a&(c1^1u)); return eff; }
ALWAYS_INLINE u32 v104b_lrh2_dp1(u32 rh,u32 c0,u32 c1,u32*nc0,u32*nc1){
u32 eff=(rh^c0)^1u,r1=rh|c0; *nc0=c1^r1;*nc1=c1&(r1^1u); return eff; }
ALWAYS_INLINE u32 v104b_lrh2_dm1(u32 rh,u32 c0,u32 c1,u32*nc0,u32*nc1){
u32 eff=(rh^c0)^1u,t=(rh|c0)^1u; *nc0=c1^t;*nc1=c1|t; return eff; }
ALWAYS_INLINE u32 v104b_lrh2_dm2(u32 rh,u32 c0,u32 c1,u32*nc0,u32*nc1){
u32 eff=rh^c0,a=rh&c0; *nc0=(c1^a)^1u;*nc1=c1|(a^1u); return eff; }
ALWAYS_INLINE u32 v104b_lrh2_dsub(u32 rh,u32 sub,u32 c0,u32 c1,u32*nc0,u32*nc1){
u32 t=rh^c0,eff=t^sub,m=rh^(t&(rh^(sub^1u))),t2=eff^c1; *nc0=m^t2;*nc1=eff^(t2&(eff^(m^1u))); return eff; }
ALWAYS_INLINE u32 v104b_lrh_enc(u32 c0,u32 c1){int v=(int)c0-2*(int)c1;return (u32)(v+2);}
ALWAYS_INLINE void v104b_lrh_dec(u32 crh,u32*c0,u32*c1){int v=(int)crh-2;*c0=(u32)(v&1);*c1=(u32)(v<0?1:0);}
ALWAYS_INLINE u32 v104b_lrh_step(u32 rh,int d,u32 is_s0,u32 crh,u32*crh_out){
if(is_s0){
u32 br=2u-crh,nbr=0u,eff=0u;
if(d==0){_V104B_TK_R(lrh1_d0,P1_SUB_CAP_LRH1_D0,0u);eff=v104b_lrh1_d0(rh,br,&nbr);}
else{_V104B_TK_R(lrh1_d0,P1_SUB_CAP_LRH1_D0,0u);eff=v104b_lrh1_dm1(rh,br,&nbr);}
*crh_out=2u-nbr;return eff; }
u32 c0=0u,c1=0u,nc0=0u,nc1=0u,eff=0u;v104b_lrh_dec(crh,&c0,&c1);
if(d==0){_V104B_TK_R(lrh2_d0,P1_SUB_CAP_LRH2_D0,0u);eff=v104b_lrh2_d0(rh,c0,c1,&nc0,&nc1);}
else if(d==1){_V104B_TK_R(lrh2_dpm,P1_SUB_CAP_LRH2_DPM,0u);eff=v104b_lrh2_dp1(rh,c0,c1,&nc0,&nc1);}
else if(d==-1){_V104B_TK_R(lrh2_dpm,P1_SUB_CAP_LRH2_DPM,0u);eff=v104b_lrh2_dm1(rh,c0,c1,&nc0,&nc1);}
else{_V104B_TK_R(lrh2_dpm,P1_SUB_CAP_LRH2_DPM,0u);eff=v104b_lrh2_dm2(rh,c0,c1,&nc0,&nc1);}
*crh_out=v104b_lrh_enc(nc0,nc1);return eff; }

/* Pure-combinational v10.4b bok & adv primitives (explicit rt15/rt16 XOR/MAJ, exact ma->cL/el11/er11,
   bok==1 carry shortcut, ar9/al9 fold at b=31, shared pair/quad adv — ZERO compile-time if(b15v) hacks!) */
typedef struct{
u32 cs; u8 cEL,cER,cAL,cAR,neL,neR,axL,axR,er13,el13; u8 x4,x5,k8L,k8R,eq_cr,eL0,eR0,aL0,aR0; u8 aeL0,aeR0,xaL0,xaR0,ebL0,ebR0,el11_0,er11_0,x9_0,x11_0; u8 mxR0,mxL0,majR0,majL0,chR0,chL0; u8 dmR,dmL,dcR,dcL,dAL,dAR; u8 xx0,dcR_er13; }v104b_sc_t; typedef struct{
u32 cEL,cER,cAL,cAR,e11L,e11R,neL,neR,axL,axR,bA7L,bA7R,ar9,al9,er13,el13,rhb; u32 dAR,dAL,dcR,dcL,e13x,dcx,dcR_er13; }v104b_bin_t; typedef struct{u32 ebL,ebR,el11,er11,mL,mR,cL;}v104b_ma_t;

ALWAYS_INLINE void v104b_load_bin_c(const r42_dc1_o_t*o,u32 el,u32 rh,u32 b,v104b_bin_t*q){
q->cEL=(o->cEL12>>b)&1u;q->cER=(o->cER12>>b)&1u;q->cAL=(o->cAL8>>b)&1u;q->cAR=(o->cAR8>>b)&1u; q->e11L=(o->EL11_cL>>b)&1u;q->e11R=(el>>b)&1u;q->neL=(o->ne14L>>b)&1u;q->neR=(o->ne14R>>b)&1u; q->axL=(o->a109xL>>b)&1u;q->axR=(o->a109xR>>b)&1u;q->bA7L=(o->bA7L>>b)&1u;q->bA7R=(o->bA7R>>b)&1u; q->ar9=(o->AR9>>b)&1u;q->al9=(o->AL9>>b)&1u;q->er13=(o->ER13>>b)&1u;q->el13=(o->EL13>>b)&1u;q->rhb=(rh>>b)&1u;
q->dAR=(o->dAR>>b)&1u;q->dAL=(o->dAL>>b)&1u;q->dcR=(o->dcR>>b)&1u;q->dcL=(o->dcL>>b)&1u; q->e13x=(o->e13x>>b)&1u;q->dcx=(o->dcx>>b)&1u;q->dcR_er13=q->dcR^q->er13; }
ALWAYS_INLINE u32 v104b_bok_b0_all4(const v104b_bin_t*q,v104b_sc_t*sc){
u32 aeL0=q->neL&q->cEL,aeR0=q->neR&q->cER,xaL0=q->axL&q->cAL,xaR0=q->axR&q->cAR; u32 ebL0=q->e11L^aeL0,ebR0=q->e11R^aeR0,x9_0=(ebL0^q->bA7L)^xaL0,x11_0=(ebR0^q->bA7R)^xaR0; u32 mxR0=q->ar9^q->cAR,sR0=q->ar9^x11_0,majR0=q->ar9^(mxR0&sR0); u32 mxL0=q->al9^q->cAL,sL0=q->al9^x9_0,majL0=q->al9^(mxL0&sL0); u32 chR=ebR0^(q->er13&(ebR0^q->cER)),chL=ebL0^(q->el13&(ebL0^q->cEL)); u32 xx0=majR0^chL,xc=majL0^chR,bok0=(q->rhb^(xx0^xc))^1u; u32 db15=mxR0^mxL0^q->e13x;
u32 dmR=sR0^(q->dAR&(mxR0^1u)),dmL=sL0^(q->dAL&(mxL0^1u)),db16=dmR^dmL^q->dcx; sc->cs=0x2000u; sc->cEL=(u8)q->cEL;sc->cER=(u8)q->cER;sc->cAL=(u8)q->cAL;sc->cAR=(u8)q->cAR;sc->neL=(u8)q->neL;sc->neR=(u8)q->neR;sc->axL=(u8)q->axL;sc->axR=(u8)q->axR;sc->er13=(u8)q->er13;sc->el13=(u8)q->el13; sc->x4=(u8)q->e11L;sc->x5=(u8)q->e11R;sc->k8L=(u8)q->bA7L;sc->k8R=(u8)q->bA7R;sc->eq_cr=(u8)q->rhb; sc->eL0=(u8)q->cEL;sc->eR0=(u8)q->cER;sc->aL0=(u8)q->cAL;sc->aR0=(u8)q->cAR;
sc->aeL0=(u8)aeL0;sc->aeR0=(u8)aeR0;sc->xaL0=(u8)xaL0;sc->xaR0=(u8)xaR0;sc->ebL0=(u8)ebL0;sc->ebR0=(u8)ebR0; sc->el11_0=(u8)ebL0;sc->er11_0=(u8)ebR0;sc->x9_0=(u8)x9_0;sc->x11_0=(u8)x11_0; sc->mxR0=(u8)mxR0;sc->mxL0=(u8)mxL0;sc->majR0=(u8)majR0;sc->majL0=(u8)majL0;sc->chR0=(u8)chR;sc->chL0=(u8)chL; sc->dmR=(u8)dmR;sc->dmL=(u8)dmL;sc->dcR=(u8)q->dcR;sc->dcL=(u8)q->dcL;sc->dAL=(u8)q->dAL;sc->dAR=(u8)q->dAR; sc->xx0=(u8)xx0;sc->dcR_er13=(u8)q->dcR_er13;
u32 bk1=bok0^db15,bk2=bok0^db16,bk3=bk1^db16; return bok0|(bk1<<1u)|(bk2<<2u)|(bk3<<3u); }
ALWAYS_INLINE u32 v104b_bok_core(u32 cs,const v104b_bin_t*q,u32 b15,u32 b16,u32 rt15,u32 rt16,u32 nd15,u32 nd16,u32*db15_o,u32*db16_o,v104b_sc_t*sc){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u; u32 b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u; u32 c0p=(cs>>12u)&1u; u32 x0=q->cEL^b0,x1=q->cER^b1,x2=q->cAL^b2,x3=q->cAR^b3,x4=q->e11L^b4,x5=q->e11R^b5; u32 k8L=q->bA7L^b8,k8R=q->bA7R^b10,eq_cr=c0p^q->rhb; u32 eL0=rt16?(x0^b16):(b16?(x0^1u):x0),eR0=rt16?(x1^b16):(b16?(x1^1u):x1);
u32 aL0=rt16?(x2^b16):(b16?(x2^1u):x2),aR0=rt16?(x3^b16):(b16?(x3^1u):x3); u32 aeL0=q->neL&eL0,aeR0=q->neR&eR0,xaL0=q->axL&aL0,xaR0=q->axR&aR0; u32 ebL0=x4^aeL0,ebR0=x5^aeR0; u32 k6=rt15?(b6^b15):(b15?(b6^1u):b6),k7=rt15?(b7^b15):(b15?(b7^1u):b7); u32 el11_0=ebL0^k6,er11_0=ebR0^k7; u32 x9_0=(el11_0^k8L)^xaL0,a7L_0=x9_0^b9,x11_0=(er11_0^k8R)^xaR0,a7R_0=x11_0^b11; u32 mxR0=q->ar9^aR0,sR0=q->ar9^a7R_0,majR0=q->ar9^(mxR0&sR0);
u32 mxL0=q->al9^aL0,sL0=q->al9^a7L_0,majL0=q->al9^(mxL0&sL0); u32 chR=er11_0^(q->er13&(er11_0^eR0)),chL=el11_0^(q->el13&(el11_0^eL0)); u32 xx0=majR0^chL,xc=majL0^chR,bok0=(eq_cr^(xx0^xc))^1u; u32 dmR=0u,dmL=0u;*db15_o=0u;*db16_o=0u;
if(nd15){*db15_o=mxR0^mxL0^q->e13x;}
if(nd16){dmR=sR0^(q->dAR&(mxR0^1u));dmL=sL0^(q->dAL&(mxL0^1u));*db16_o=dmR^dmL^q->dcx;}
sc->cs=cs; sc->cEL=(u8)q->cEL;sc->cER=(u8)q->cER;sc->cAL=(u8)q->cAL;sc->cAR=(u8)q->cAR;sc->neL=(u8)q->neL;sc->neR=(u8)q->neR;sc->axL=(u8)q->axL;sc->axR=(u8)q->axR;sc->er13=(u8)q->er13;sc->el13=(u8)q->el13; sc->x4=(u8)x4;sc->x5=(u8)x5;sc->k8L=(u8)k8L;sc->k8R=(u8)k8R;sc->eq_cr=(u8)eq_cr;sc->eL0=(u8)eL0;sc->eR0=(u8)eR0;sc->aL0=(u8)aL0;sc->aR0=(u8)aR0; sc->aeL0=(u8)aeL0;sc->aeR0=(u8)aeR0;sc->xaL0=(u8)xaL0;sc->xaR0=(u8)xaR0;sc->ebL0=(u8)ebL0;sc->ebR0=(u8)ebR0;
sc->el11_0=(u8)el11_0;sc->er11_0=(u8)er11_0;sc->x9_0=(u8)x9_0;sc->x11_0=(u8)x11_0; sc->mxR0=(u8)mxR0;sc->mxL0=(u8)mxL0;sc->majR0=(u8)majR0;sc->majL0=(u8)majL0;sc->chR0=(u8)chR;sc->chL0=(u8)chL; sc->dmR=(u8)dmR;sc->dmL=(u8)dmL;sc->dcR=(u8)q->dcR;sc->dcL=(u8)q->dcL;sc->dAL=(u8)q->dAL;sc->dAR=(u8)q->dAR; sc->xx0=(u8)xx0;sc->dcR_er13=(u8)q->dcR_er13; return bok0; }
ALWAYS_INLINE u32 v104b_bok_all4(u32 cs,const v104b_bin_t*q,v104b_sc_t*sc){u32 d15,d16,bk0=v104b_bok_core(cs,q,0u,0u,0u,0u,1u,1u,&d15,&d16,sc),bk1=bk0^d15,bk2=bk0^d16,bk3=bk1^d16;return bk0|(bk1<<1u)|(bk2<<2u)|(bk3<<3u);}
ALWAYS_INLINE u32 v104b_bok_p15_c(u32 cs,const v104b_bin_t*q,u32 b16_c,v104b_sc_t*sc){u32 d15,d16,bk0=v104b_bok_core(cs,q,0u,b16_c,0u,0u,1u,0u,&d15,&d16,sc);return bk0|((bk0^d15)<<1u);}
ALWAYS_INLINE u32 v104b_bok_p15_r(u32 cs,const v104b_bin_t*q,u32 b16_r,v104b_sc_t*sc){u32 d15,d16,bk0=v104b_bok_core(cs,q,0u,b16_r,0u,1u,1u,0u,&d15,&d16,sc);return bk0|((bk0^d15)<<1u);}
ALWAYS_INLINE u32 v104b_bok_p16_c(u32 cs,const v104b_bin_t*q,u32 b15_c,v104b_sc_t*sc){u32 d15,d16,bk0=v104b_bok_core(cs,q,b15_c,0u,0u,0u,0u,1u,&d15,&d16,sc);return bk0|((bk0^d16)<<1u);}
ALWAYS_INLINE u32 v104b_bok_p16_r(u32 cs,const v104b_bin_t*q,u32 b15_r,v104b_sc_t*sc){u32 d15,d16,bk0=v104b_bok_core(cs,q,b15_r,0u,1u,0u,0u,1u,&d15,&d16,sc);return bk0|((bk0^d16)<<1u);}
ALWAYS_INLINE u32 v104b_bok_one_r15(u32 cs,const v104b_bin_t*q,u32 b15_r,u32 b16_c,v104b_sc_t*sc){u32 d15,d16;return v104b_bok_core(cs,q,b15_r,b16_c,1u,0u,0u,0u,&d15,&d16,sc);}
ALWAYS_INLINE u32 v104b_bok_one_r16(u32 cs,const v104b_bin_t*q,u32 b15_c,u32 b16_r,v104b_sc_t*sc){u32 d15,d16;return v104b_bok_core(cs,q,b15_c,b16_r,0u,1u,0u,0u,&d15,&d16,sc);}
ALWAYS_INLINE u32 v104b_bok_one_rr(u32 cs,const v104b_bin_t*q,u32 b15_r,u32 b16_r,v104b_sc_t*sc){u32 d15,d16;return v104b_bok_core(cs,q,b15_r,b16_r,1u,1u,0u,0u,&d15,&d16,sc);}
/* b=31 bok-only pure combinational (41 g exact + 1 g rhbf + 4 XORs on ok==1!): outer-invariant ar9/al9 fold hoisted once/outer */
ALWAYS_INLINE u32 v104b_bok_b31_rr(u32 cs,const v104b_bin_t*q,u32 cALf,u32 cARf,u32 bA7Lf,u32 bA7Rf,u32 ar9xal9,u32 b15,u32 b16,u32*o_aL,u32*o_aR,u32*o_eL,u32*o_eR,v104b_ma_t*ma){
u32 b0=cs&1u,b1=(cs>>1u)&1u,b2=(cs>>2u)&1u,b3=(cs>>3u)&1u,b4=(cs>>4u)&1u,b5=(cs>>5u)&1u; u32 b6=(cs>>6u)&1u,b7=(cs>>7u)&1u,b8=(cs>>8u)&1u,b9=(cs>>9u)&1u,b10=(cs>>10u)&1u,b11=(cs>>11u)&1u; u32 c0p=(cs>>12u)&1u; u32 x0=q->cEL^b0,x1=q->cER^b1,x2f=cALf^b2,x3f=cARf^b3,x4=q->e11L^b4,x5=q->e11R^b5; u32 k8Lf=bA7Lf^b8,k8Rf=bA7Rf^b10,eq_crf=c0p^(q->rhb^ar9xal9); u32 eL0=x0^b16,eR0=x1^b16,mxL0=x2f^b16,mxR0=x3f^b16; u32 aeL0=q->neL&eL0,aeR0=q->neR&eR0,xaLf=q->axL&mxL0,xaRf=q->axR&mxR0;
u32 ebL0=x4^aeL0,ebR0=x5^aeR0; u32 k6=b6^b15,k7=b7^b15; u32 el11_0=ebL0^k6,er11_0=ebR0^k7; u32 sL0=(((el11_0^k8Lf)^xaLf)^b9),sR0=(((er11_0^k8Rf)^xaRf)^b11); u32 pR0=mxR0&sR0,pL0=mxL0&sL0; u32 chR=er11_0^(q->er13&(er11_0^eR0)),chL=el11_0^(q->el13&(el11_0^eL0)); u32 ok=(eq_crf^((pR0^pL0)^(chL^chR)))^1u;
if(ok){*o_aL=mxL0^q->al9;*o_aR=mxR0^q->ar9;*o_eL=eL0;*o_eR=eR0;ma->ebL=ebL0;ma->ebR=ebR0;ma->el11=el11_0;ma->er11=er11_0;ma->mL=pL0^q->al9;ma->mR=pR0^q->ar9;ma->cL=chL;}
return ok; }

ALWAYS_INLINE u32 v104b_carry_bok1(const v104b_sc_t*sc,u32 mR,u32 mL,u32 c0p,u32 c1p,u32 f15,u32 f16){
u32 k0,m;
if(!f15&&!f16){
k0=mR^((u32)sc->xx0&(mR^(mL^1u))); m=((u32)sc->chR0^1u)^((u32)sc->eq_cr&(((u32)sc->chR0^1u)^c0p)); }else{
u32 ncR;
if(f15&&!f16)ncR=(u32)sc->chR0^(u32)sc->er13;
else if(!f15&&f16)ncR=((u32)sc->chR0^(u32)sc->dcR)^1u;
else ncR=(u32)sc->chR0^(u32)sc->dcR_er13;
u32 z=((u32)sc->eq_cr^ncR)^1u; k0=mR^((mR^z)&(mR^(mL^1u))); m=ncR^((u32)sc->eq_cr&(ncR^c0p)); }
u32 tx=k0^c1p; return ((tx^m)<<12u)|((k0^(tx&(k0^m)))<<13u); }
ALWAYS_INLINE u32 v104b_adv_const(const v104b_sc_t*sc,u32 is_b0,u32 f15,u32 f16,u32 u15,u32 u16,u32 rt15,u32 rt16,v104b_ma_t*ma){
u32 mR=f16?((u32)sc->majR0^(u32)sc->dmR):(u32)sc->majR0; u32 mL=f16?((u32)sc->majL0^(u32)sc->dmL):(u32)sc->majL0; u32 cL=f16?((u32)sc->chL0^(u32)sc->dcL):(u32)sc->chL0;
if(f15){mR^=f16?((u32)sc->mxR0^1u):(u32)sc->mxR0;mL^=f16?((u32)sc->mxL0^1u):(u32)sc->mxL0;cL^=((u32)sc->el13^1u);}
u32 aeL=f16?((u32)sc->aeL0^(u32)sc->neL):(u32)sc->aeL0,aeR=f16?((u32)sc->aeR0^(u32)sc->neR):(u32)sc->aeR0; u32 xaL=f16?((u32)sc->xaL0^(u32)sc->axL):(u32)sc->xaL0,xaR=f16?((u32)sc->xaR0^(u32)sc->axR):(u32)sc->xaR0; u32 ebL=f16?((u32)sc->ebL0^(u32)sc->neL):(u32)sc->ebL0,ebR=f16?((u32)sc->ebR0^(u32)sc->neR):(u32)sc->ebR0; u32 el11=(f16?((u32)sc->el11_0^(u32)sc->neL):(u32)sc->el11_0)^f15,er11=(f16?((u32)sc->er11_0^(u32)sc->neR):(u32)sc->er11_0)^f15;
u32 x9=(f16?((u32)sc->x9_0^(u32)sc->dAL):(u32)sc->x9_0)^f15,x11=(f16?((u32)sc->x11_0^(u32)sc->dAR):(u32)sc->x11_0)^f15; ma->ebL=ebL;ma->ebR=ebR;ma->el11=el11;ma->er11=er11;ma->mL=mL;ma->mR=mR;ma->cL=cL; u32 nb0,nb1,nb2,nb3,nb4,nb5,nb6,nb7,nb8,nb9,nb10,nb11,c1213;
if(is_b0){
u32 xx0=mR^cL,s0_=(xx0^mL)^1u,k0=mR^(xx0&(mR^(mL^1u))); u32 m=s0_&((u32)sc->eq_cr^1u);c1213=(((k0^m)^1u)<<12u)|((k0|m)<<13u); nb0=u16?((u32)sc->cEL^1u):0u;nb1=u16?((u32)sc->cER^1u):0u;nb2=u16?((u32)sc->cAL^1u):0u;nb3=u16?((u32)sc->cAR^1u):0u; nb4=aeL&((u32)sc->x4^1u);nb5=aeR&((u32)sc->x5^1u);nb6=u15?(ebL^1u):0u;nb7=u15?(ebR^1u):0u; nb8=(u32)sc->k8L&el11;nb9=xaL&(x9^1u);nb10=(u32)sc->k8R&er11;nb11=xaR&(x11^1u); }else{
u32 _cs=sc->cs,b0=_cs&1u,b1=(_cs>>1u)&1u,b2=(_cs>>2u)&1u,b3=(_cs>>3u)&1u,b4=(_cs>>4u)&1u,b5=(_cs>>5u)&1u; u32 b6=(_cs>>6u)&1u,b7=(_cs>>7u)&1u,b8=(_cs>>8u)&1u,b9=(_cs>>9u)&1u,b10=(_cs>>10u)&1u,b11=(_cs>>11u)&1u,c0p=(_cs>>12u)&1u,c1p=(_cs>>13u)&1u; c1213=v104b_carry_bok1(sc,mR,mL,c0p,c1p,f15,f16); nb0=rt16?(b0^((b0^((u32)sc->cEL^1u))&(b0^u16))):(u16?(b0|((u32)sc->cEL^1u)):(b0&((u32)sc->cEL^1u)));
nb1=rt16?(b1^((b1^((u32)sc->cER^1u))&(b1^u16))):(u16?(b1|((u32)sc->cER^1u)):(b1&((u32)sc->cER^1u))); nb2=rt16?(b2^((b2^((u32)sc->cAL^1u))&(b2^u16))):(u16?(b2|((u32)sc->cAL^1u)):(b2&((u32)sc->cAL^1u))); nb3=rt16?(b3^((b3^((u32)sc->cAR^1u))&(b3^u16))):(u16?(b3|((u32)sc->cAR^1u)):(b3&((u32)sc->cAR^1u))); nb4=aeL^((u32)sc->x4&(aeL^b4));nb5=aeR^((u32)sc->x5&(aeR^b5)); nb6=rt15?(b6^((b6^(ebL^1u))&(b6^u15))):(u15?(b6|(ebL^1u)):(b6&(ebL^1u)));
nb7=rt15?(b7^((b7^(ebR^1u))&(b7^u15))):(u15?(b7|(ebR^1u)):(b7&(ebR^1u))); nb8=b8^((u32)sc->k8L&(b8^el11));nb9=xaL^(x9&(xaL^b9));nb10=b10^((u32)sc->k8R&(b10^er11));nb11=xaR^(x11&(xaR^b11)); }
return nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u)|(nb6<<6u)|(nb7<<7u)|(nb8<<8u)|(nb9<<9u)|(nb10<<10u)|(nb11<<11u)|c1213; }
ALWAYS_INLINE void v104b_adv_pair_f15(const v104b_sc_t*sc,u32 F16,u32 u16,u32 rt16,u32*cs0_o,u32*cs1_o,v104b_ma_t*ma0,v104b_ma_t*ma1){
u32 _cs=sc->cs,b0=_cs&1u,b1=(_cs>>1u)&1u,b2=(_cs>>2u)&1u,b3=(_cs>>3u)&1u,b4=(_cs>>4u)&1u,b5=(_cs>>5u)&1u; u32 b6=(_cs>>6u)&1u,b7=(_cs>>7u)&1u,b8=(_cs>>8u)&1u,b9=(_cs>>9u)&1u,b10=(_cs>>10u)&1u,b11=(_cs>>11u)&1u,c0p=(_cs>>12u)&1u,c1p=(_cs>>13u)&1u; u32 aeL=F16?((u32)sc->aeL0^(u32)sc->neL):(u32)sc->aeL0,aeR=F16?((u32)sc->aeR0^(u32)sc->neR):(u32)sc->aeR0; u32 ebL=F16?((u32)sc->ebL0^(u32)sc->neL):(u32)sc->ebL0,ebR=F16?((u32)sc->ebR0^(u32)sc->neR):(u32)sc->ebR0;
u32 el11=F16?((u32)sc->el11_0^(u32)sc->neL):(u32)sc->el11_0,er11=F16?((u32)sc->er11_0^(u32)sc->neR):(u32)sc->er11_0; u32 xaL=F16?((u32)sc->xaL0^(u32)sc->axL):(u32)sc->xaL0,xaR=F16?((u32)sc->xaR0^(u32)sc->axR):(u32)sc->xaR0; u32 x9=F16?((u32)sc->x9_0^(u32)sc->dAL):(u32)sc->x9_0,x11=F16?((u32)sc->x11_0^(u32)sc->dAR):(u32)sc->x11_0; u32 nb0=rt16?(b0^((b0^((u32)sc->cEL^1u))&(b0^u16))):(u16?(b0|((u32)sc->cEL^1u)):(b0&((u32)sc->cEL^1u)));
u32 nb1=rt16?(b1^((b1^((u32)sc->cER^1u))&(b1^u16))):(u16?(b1|((u32)sc->cER^1u)):(b1&((u32)sc->cER^1u))); u32 nb2=rt16?(b2^((b2^((u32)sc->cAL^1u))&(b2^u16))):(u16?(b2|((u32)sc->cAL^1u)):(b2&((u32)sc->cAL^1u))); u32 nb3=rt16?(b3^((b3^((u32)sc->cAR^1u))&(b3^u16))):(u16?(b3|((u32)sc->cAR^1u)):(b3&((u32)sc->cAR^1u))); u32 nb4=aeL^((u32)sc->x4&(aeL^b4)),nb5=aeR^((u32)sc->x5&(aeR^b5)); u32 clo=nb0|(nb1<<1u)|(nb2<<2u)|(nb3<<3u)|(nb4<<4u)|(nb5<<5u);
u32 nb6_0=b6&(ebL^1u),nb7_0=b7&(ebR^1u),nb8_0=b8^((u32)sc->k8L&(b8^el11)),nb10_0=b10^((u32)sc->k8R&(b10^er11)); u32 nb9_0=xaL^(x9&(xaL^b9)),nb11_0=xaR^(x11&(xaR^b11)); u32 mR0=F16?((u32)sc->majR0^(u32)sc->dmR):(u32)sc->majR0,mL0=F16?((u32)sc->majL0^(u32)sc->dmL):(u32)sc->majL0; u32 cL0=F16?((u32)sc->chL0^(u32)sc->dcL):(u32)sc->chL0; *cs0_o=clo|(nb6_0<<6u)|(nb7_0<<7u)|(nb8_0<<8u)|(nb9_0<<9u)|(nb10_0<<10u)|(nb11_0<<11u)|v104b_carry_bok1(sc,mR0,mL0,c0p,c1p,0u,F16);
ma0->ebL=ebL;ma0->ebR=ebR;ma0->el11=el11;ma0->er11=er11;ma0->mL=mL0;ma0->mR=mR0;ma0->cL=cL0; u32 nb6_1=b6|(ebL^1u),nb7_1=b7|(ebR^1u),nb8_1=nb8_0^(u32)sc->k8L,nb10_1=nb10_0^(u32)sc->k8R; u32 nb9_1=nb9_0^(xaL^b9),nb11_1=nb11_0^(xaR^b11); u32 mR1=mR0^(F16?((u32)sc->mxR0^1u):(u32)sc->mxR0),mL1=mL0^(F16?((u32)sc->mxL0^1u):(u32)sc->mxL0); *cs1_o=clo|(nb6_1<<6u)|(nb7_1<<7u)|(nb8_1<<8u)|(nb9_1<<9u)|(nb10_1<<10u)|(nb11_1<<11u)|v104b_carry_bok1(sc,mR1,mL1,c0p,c1p,1u,F16);
ma1->ebL=ebL;ma1->ebR=ebR;ma1->el11=el11^1u;ma1->er11=er11^1u;ma1->mL=mL1;ma1->mR=mR1;ma1->cL=cL0^((u32)sc->el13^1u); }
ALWAYS_INLINE void v104b_adv_pair_p16(const v104b_sc_t*sc,u32 u15,u32 rt15,u32*cs0_o,u32*cs1_o,v104b_ma_t*ma0,v104b_ma_t*ma1){
u32 _cs=sc->cs,b0=_cs&1u,b1=(_cs>>1u)&1u,b2=(_cs>>2u)&1u,b3=(_cs>>3u)&1u,b4=(_cs>>4u)&1u,b5=(_cs>>5u)&1u; u32 b6=(_cs>>6u)&1u,b7=(_cs>>7u)&1u,b8=(_cs>>8u)&1u,b9=(_cs>>9u)&1u,b10=(_cs>>10u)&1u,b11=(_cs>>11u)&1u,c0p=(_cs>>12u)&1u,c1p=(_cs>>13u)&1u; u32 nb0_0=b0&((u32)sc->cEL^1u),nb1_0=b1&((u32)sc->cER^1u),nb2_0=b2&((u32)sc->cAL^1u),nb3_0=b3&((u32)sc->cAR^1u); u32 nb4_0=(u32)sc->aeL0^((u32)sc->x4&((u32)sc->aeL0^b4)),nb5_0=(u32)sc->aeR0^((u32)sc->x5&((u32)sc->aeR0^b5));
u32 u15_x6=rt15?(b6^u15):0u,u15_x7=rt15?(b7^u15):0u; u32 nb6_0=rt15?(b6^((b6^((u32)sc->ebL0^1u))&u15_x6)):(u15?(b6|((u32)sc->ebL0^1u)):(b6&((u32)sc->ebL0^1u))); u32 nb7_0=rt15?(b7^((b7^((u32)sc->ebR0^1u))&u15_x7)):(u15?(b7|((u32)sc->ebR0^1u)):(b7&((u32)sc->ebR0^1u))); u32 nb8_0=b8^((u32)sc->k8L&(b8^(u32)sc->el11_0)),nb10_0=b10^((u32)sc->k8R&(b10^(u32)sc->er11_0));
u32 nb9_0=(u32)sc->xaL0^((u32)sc->x9_0&((u32)sc->xaL0^b9)),nb11_0=(u32)sc->xaR0^((u32)sc->x11_0&((u32)sc->xaR0^b11)); *cs0_o=nb0_0|(nb1_0<<1u)|(nb2_0<<2u)|(nb3_0<<3u)|(nb4_0<<4u)|(nb5_0<<5u)|(nb6_0<<6u)|(nb7_0<<7u)|(nb8_0<<8u)|(nb9_0<<9u)|(nb10_0<<10u)|(nb11_0<<11u)|v104b_carry_bok1(sc,(u32)sc->majR0,(u32)sc->majL0,c0p,c1p,0u,0u); ma0->ebL=sc->ebL0;ma0->ebR=sc->ebR0;ma0->el11=sc->el11_0;ma0->er11=sc->er11_0;ma0->mL=sc->majL0;ma0->mR=sc->majR0;ma0->cL=sc->chL0;
u32 nb0_1=b0|((u32)sc->cEL^1u),nb1_1=b1|((u32)sc->cER^1u),nb2_1=b2|((u32)sc->cAL^1u),nb3_1=b3|((u32)sc->cAR^1u); u32 nb4_1=nb4_0^((u32)sc->neL&((u32)sc->x4^1u)),nb5_1=nb5_0^((u32)sc->neR&((u32)sc->x5^1u)); u32 ebL1=(u32)sc->ebL0^(u32)sc->neL,ebR1=(u32)sc->ebR0^(u32)sc->neR; u32 nb6_1=rt15?(b6^((b6^(ebL1^1u))&u15_x6)):(u15?(b6|(ebL1^1u)):(b6&(ebL1^1u))); u32 nb7_1=rt15?(b7^((b7^(ebR1^1u))&u15_x7)):(u15?(b7|(ebR1^1u)):(b7&(ebR1^1u)));
u32 nb8_1=nb8_0^((u32)sc->neL&(u32)sc->k8L),nb10_1=nb10_0^((u32)sc->neR&(u32)sc->k8R); u32 xaL1=(u32)sc->xaL0^(u32)sc->axL,xaR1=(u32)sc->xaR0^(u32)sc->axR,x9_1=(u32)sc->x9_0^(u32)sc->dAL,x11_1=(u32)sc->x11_0^(u32)sc->dAR; u32 nb9_1=xaL1^(x9_1&(xaL1^b9)),nb11_1=xaR1^(x11_1&(xaR1^b11)); u32 mR1=(u32)sc->majR0^(u32)sc->dmR,mL1=(u32)sc->majL0^(u32)sc->dmL;
*cs1_o=nb0_1|(nb1_1<<1u)|(nb2_1<<2u)|(nb3_1<<3u)|(nb4_1<<4u)|(nb5_1<<5u)|(nb6_1<<6u)|(nb7_1<<7u)|(nb8_1<<8u)|(nb9_1<<9u)|(nb10_1<<10u)|(nb11_1<<11u)|v104b_carry_bok1(sc,mR1,mL1,c0p,c1p,0u,1u); ma1->ebL=ebL1;ma1->ebR=ebR1;ma1->el11=(u32)sc->el11_0^(u32)sc->neL;ma1->er11=(u32)sc->er11_0^(u32)sc->neR;ma1->mL=mL1;ma1->mR=mR1;ma1->cL=(u32)sc->chL0^(u32)sc->dcL; }
ALWAYS_INLINE void v104b_adv_quad(const v104b_sc_t*sc,u32*c0,u32*c1,u32*c2,u32*c3,v104b_ma_t*ma0,v104b_ma_t*ma1,v104b_ma_t*ma2,v104b_ma_t*ma3){
u32 _cs=sc->cs,b0=_cs&1u,b1=(_cs>>1u)&1u,b2=(_cs>>2u)&1u,b3=(_cs>>3u)&1u,b4=(_cs>>4u)&1u,b5=(_cs>>5u)&1u; u32 b6=(_cs>>6u)&1u,b7=(_cs>>7u)&1u,b8=(_cs>>8u)&1u,b9=(_cs>>9u)&1u,b10=(_cs>>10u)&1u,b11=(_cs>>11u)&1u,c0p=(_cs>>12u)&1u,c1p=(_cs>>13u)&1u; u32 nb0_0=b0&((u32)sc->cEL^1u),nb1_0=b1&((u32)sc->cER^1u),nb2_0=b2&((u32)sc->cAL^1u),nb3_0=b3&((u32)sc->cAR^1u); u32 nb4_0=(u32)sc->aeL0^((u32)sc->x4&((u32)sc->aeL0^b4)),nb5_0=(u32)sc->aeR0^((u32)sc->x5&((u32)sc->aeR0^b5));
u32 clo0=nb0_0|(nb1_0<<1u)|(nb2_0<<2u)|(nb3_0<<3u)|(nb4_0<<4u)|(nb5_0<<5u); u32 nb6_0=b6&((u32)sc->ebL0^1u),nb7_0=b7&((u32)sc->ebR0^1u),nb8_0=b8^((u32)sc->k8L&(b8^(u32)sc->el11_0)),nb10_0=b10^((u32)sc->k8R&(b10^(u32)sc->er11_0)); u32 nb9_0=(u32)sc->xaL0^((u32)sc->x9_0&((u32)sc->xaL0^b9)),nb11_0=(u32)sc->xaR0^((u32)sc->x11_0&((u32)sc->xaR0^b11));
*c0=clo0|(nb6_0<<6u)|(nb7_0<<7u)|(nb8_0<<8u)|(nb9_0<<9u)|(nb10_0<<10u)|(nb11_0<<11u)|v104b_carry_bok1(sc,(u32)sc->majR0,(u32)sc->majL0,c0p,c1p,0u,0u); ma0->ebL=sc->ebL0;ma0->ebR=sc->ebR0;ma0->el11=sc->el11_0;ma0->er11=sc->er11_0;ma0->mL=sc->majL0;ma0->mR=sc->majR0;ma0->cL=sc->chL0; u32 nb6_1=b6|((u32)sc->ebL0^1u),nb7_1=b7|((u32)sc->ebR0^1u),nb8_1=nb8_0^(u32)sc->k8L,nb10_1=nb10_0^(u32)sc->k8R; u32 nb9_1=nb9_0^((u32)sc->xaL0^b9),nb11_1=nb11_0^((u32)sc->xaR0^b11);
u32 mR1=(u32)sc->majR0^(u32)sc->mxR0,mL1=(u32)sc->majL0^(u32)sc->mxL0; *c1=clo0|(nb6_1<<6u)|(nb7_1<<7u)|(nb8_1<<8u)|(nb9_1<<9u)|(nb10_1<<10u)|(nb11_1<<11u)|v104b_carry_bok1(sc,mR1,mL1,c0p,c1p,1u,0u); ma1->ebL=sc->ebL0;ma1->ebR=sc->ebR0;ma1->el11=(u32)sc->el11_0^1u;ma1->er11=(u32)sc->er11_0^1u;ma1->mL=mL1;ma1->mR=mR1;ma1->cL=(u32)sc->chL0^((u32)sc->el13^1u); u32 nb0_2=b0|((u32)sc->cEL^1u),nb1_2=b1|((u32)sc->cER^1u),nb2_2=b2|((u32)sc->cAL^1u),nb3_2=b3|((u32)sc->cAR^1u);
u32 nb4_2=nb4_0^((u32)sc->neL&((u32)sc->x4^1u)),nb5_2=nb5_0^((u32)sc->neR&((u32)sc->x5^1u)); u32 clo1=nb0_2|(nb1_2<<1u)|(nb2_2<<2u)|(nb3_2<<3u)|(nb4_2<<4u)|(nb5_2<<5u); u32 ebL1=(u32)sc->ebL0^(u32)sc->neL,ebR1=(u32)sc->ebR0^(u32)sc->neR; u32 nb6_2=b6&(ebL1^1u),nb7_2=b7&(ebR1^1u),nb8_2=nb8_0^((u32)sc->neL&(u32)sc->k8L),nb10_2=nb10_0^((u32)sc->neR&(u32)sc->k8R);
u32 xaL1=(u32)sc->xaL0^(u32)sc->axL,xaR1=(u32)sc->xaR0^(u32)sc->axR,x9_1=(u32)sc->x9_0^(u32)sc->dAL,x11_1=(u32)sc->x11_0^(u32)sc->dAR; u32 nb9_2=xaL1^(x9_1&(xaL1^b9)),nb11_2=xaR1^(x11_1&(xaR1^b11)); u32 mR2=(u32)sc->majR0^(u32)sc->dmR,mL2=(u32)sc->majL0^(u32)sc->dmL,cL2=(u32)sc->chL0^(u32)sc->dcL; *c2=clo1|(nb6_2<<6u)|(nb7_2<<7u)|(nb8_2<<8u)|(nb9_2<<9u)|(nb10_2<<10u)|(nb11_2<<11u)|v104b_carry_bok1(sc,mR2,mL2,c0p,c1p,0u,1u);
ma2->ebL=ebL1;ma2->ebR=ebR1;ma2->el11=(u32)sc->el11_0^(u32)sc->neL;ma2->er11=(u32)sc->er11_0^(u32)sc->neR;ma2->mL=mL2;ma2->mR=mR2;ma2->cL=cL2; u32 nb6_3=b6|(ebL1^1u),nb7_3=b7|(ebR1^1u),nb8_3=nb8_2^(u32)sc->k8L,nb10_3=nb10_2^(u32)sc->k8R; u32 nb9_3=nb9_2^(xaL1^b9),nb11_3=nb11_2^(xaR1^b11); u32 mR3=mR2^((u32)sc->mxR0^1u),mL3=mL2^((u32)sc->mxL0^1u); *c3=clo1|(nb6_3<<6u)|(nb7_3<<7u)|(nb8_3<<8u)|(nb9_3<<9u)|(nb10_3<<10u)|(nb11_3<<11u)|v104b_carry_bok1(sc,mR3,mL3,c0p,c1p,1u,1u);
ma3->ebL=ebL1;ma3->ebR=ebR1;ma3->el11=ma2->el11^1u;ma3->er11=ma2->er11^1u;ma3->mL=mL3;ma3->mR=mR3;ma3->cL=cL2^((u32)sc->el13^1u); }

ALWAYS_INLINE u32 v10_exact_sh(u32 shi,u32 fk,u32 u0,u32 u1){
u32 b8=(u0?(0u-(1u<<25u)):(1u<<25u))+(u1?(0u-(1u<<23u)):(1u<<23u));
if(shi==1u)return fk?0x07ff0000u:0x08010000u;
if(shi==2u)return fk?0xf7ff0000u:0xf8010000u;
if(shi==3u)return b8-(1u<<15u);
if(shi==4u)return b8+(1u<<15u);
if(shi==5u)return b8;
if(shi==6u)return (u0?(0u-(1u<<25u)):(1u<<25u))+(fk?(0u-(1u<<16u)):(1u<<16u));
return 0u; }
ALWAYS_INLINE u32 v10_is_const_u(u32 b){if(b==0u||b==2u||b==3u||b==7u||b==9u||b==10u||b==11u||b==17u||b==18u||b==22u||b==23u||b==30u||b==31u)return 0u;return 1u;}
LOCAL_NOINLINE void f13_leaf_v13(void){if(!g_p1_dfs_go||g_p1_n_f14>=P1_CAP_F14||g_p1_win_done){g_p1_dfs_go=0u;return;}g_p1_n_f14++;g_surv_f14.AL10=g_out_AL10;g_surv_f14.AR10=g_out_AR10;g_surv_f14.AL9=g_p1_o.AL9;g_surv_f14.AR9=g_p1_o.AR9;g_surv_f14.AL8=g_f14_AL8;g_surv_f14.AR8=g_f14_AR8;g_surv_f14.EL13=g_p1_o.EL13;g_surv_f14.ER13=g_p1_o.ER13;g_surv_f14.EL12=g_f14_EL12;g_surv_f14.ER12=g_f14_ER12;g_surv_f14.T1_14_L=g_out_T1_14_L;g_surv_f14.T1_14_R=g_out_T1_14_R;g_surv_f14.T1_13_L=g_out_T1_13_L;g_surv_f14.T1_13_R=g_out_T1_13_R;g_surv_f14.T1_12_L=g_p1_o.cEL12-g_p1_o.cAL8;g_surv_f14.T1_12_R=g_p1_o.cER12-g_p1_o.cAR8;g_surv_f14.T1_11_L=g_f14_T1_11_L;g_surv_f14.T1_11_R=g_f14_T1_11_R;g_surv_f14.T1_10_Lb=g_out_T1_10_Lb;g_surv_f14.T1_10_Rb=g_out_T1_10_Rb;g_surv_f14.CE10_Lb=g_out_CE10_Lb;g_surv_f14.CE10_Rb=g_out_CE10_Rb;g_surv_f14.EL11_b=g_f14_EL11_b;g_surv_f14.ER11_b=g_f14_ER11_b;g_surv_f14.w15=g_f14_cw15;g_surv_f14.w16=g_f14_cw16;g_surv_f14.w14=g_f14_win_w14;g_surv_f14.t4=g_in_AL15^(u32)(g_p1_n_f14*0x9e3779b9u);g_surv_f14.b01=g_p1_b01;g_surv_f14.d13_id=g_p1_d13_id;g_surv_f14.sh=g_p1_cur_sh;g_surv_f14.shi=g_p1_cur_shi;if(phase1_close_f14_survivor()){g_p1_win_done=1u;g_p1_dfs_go=0u;}}
ALWAYS_INLINE u32 v10_f13_step(u32 st,u32 u,u32 b){return r42s_f13_step_k2s0_bits(st,u,(g_f14_ca1>>b)&1u,(g_f14_ca2>>b)&1u,(g_f14_ce1>>b)&1u,(g_f14_ce2>>b)&1u,(g_f14_mar_b>>b)&1u,(g_f14_mar_x>>b)&1u,(g_f14_mal_b>>b)&1u,(g_f14_mal_x>>b)&1u,(g_f14_cer_b>>b)&1u,(g_f14_cer_e>>b)&1u,(g_f14_cel_b>>b)&1u,(g_f14_cel_e>>b)&1u,(g_f14_rhs14>>b)&1u);}
ALWAYS_INLINE u32 v10_f13_b0(u32*r0,u32*r1){return r42s_f13_b0_joint_30(g_f14_ca1&1u,g_f14_ca2&1u,g_f14_ce1&1u,g_f14_ce2&1u,g_f14_mar_b&1u,g_f14_mar_x&1u,g_f14_mal_b&1u,g_f14_mal_x&1u,g_f14_cer_b&1u,g_f14_cer_e&1u,g_f14_cel_b&1u,g_f14_cel_e&1u,g_f14_rhs14&1u,r0,r1);}
ALWAYS_INLINE u32 v10_f13_b2(u32 st,u32 b,u32*r0,u32*r1){return r42s_f13_b2_joint(st,(g_f14_ca1>>b)&1u,(g_f14_ca2>>b)&1u,(g_f14_ce1>>b)&1u,(g_f14_ce2>>b)&1u,(g_f14_mar_b>>b)&1u,(g_f14_mar_x>>b)&1u,(g_f14_mal_b>>b)&1u,(g_f14_mal_x>>b)&1u,(g_f14_cer_b>>b)&1u,(g_f14_cer_e>>b)&1u,(g_f14_cel_b>>b)&1u,(g_f14_cel_e>>b)&1u,(g_f14_rhs14>>b)&1u,r0,r1);}
ALWAYS_INLINE void v10_tick_d3u(u32 b){if(v10_is_const_u(b))r42_v5c_ring64x64_tick(&g_p1_rlo_d3_cu,&g_p1_rhi_d3_cu,&g_p1_hc_d3_cu,P1_SUB_CAP_D3_CU);else r42_v5c_ring64x64_tick(&g_p1_rlo_d3_fu,&g_p1_rhi_d3_fu,&g_p1_hc_d3_fu,P1_SUB_CAP_D3_FU);}
ALWAYS_INLINE void l5_sub(u32 a,u32 b,u32 lo,u32 hi,u32*cy,u32*out){u32 c=*cy,o=*out;for(u32 i=lo;i<hi;i++){u32 s=((a>>i)&1u)+(((b>>i)&1u)^1u)+c;o|=(s&1u)<<i;c=s>>1u;}*cy=c;*out=o;}
ALWAYS_INLINE void l5_add3(u32 a,u32 b,u32 d,u32 lo,u32 hi,u32*cy,u32*out){u32 c=*cy,o=*out;for(u32 i=lo;i<hi;i++){u32 s=((a>>i)&1u)+((b>>i)&1u)+((d>>i)&1u)+c;o|=(s&1u)<<i;c=s>>1u;}*cy=c;*out=o;}
ALWAYS_INLINE void l5_add5(u32 a,u32 b,u32 d,u32 e,u32 f,u32 lo,u32 hi,u32*cy,u32*out){u32 c=*cy,o=*out;for(u32 i=lo;i<hi;i++){u32 s=((a>>i)&1u)+((b>>i)&1u)+((d>>i)&1u)+((e>>i)&1u)+((f>>i)&1u)+c;o|=(s&1u)<<i;c=s>>1u;}*cy=c;*out=o;}
ALWAYS_INLINE u32 l5_S0b(u32 x,u32 i){return((x>>((i+2u)&31u))^(x>>((i+13u)&31u))^(x>>((i+22u)&31u)))&1u;}
ALWAYS_INLINE u32 l5_S1b(u32 x,u32 i){return((x>>((i+6u)&31u))^(x>>((i+11u)&31u))^(x>>((i+25u)&31u)))&1u;}
#define _L5_TD(bb) do{v10_tick_d3u(bb);if(!g_p1_dfs_go)return;}while(0)
#define _L5_TP(b0m,uc) do{r42_v5c_ring64x64_tick(&g_p1_rlo_d3_##b0m,&g_p1_rhi_d3_##b0m,&g_p1_hc_d3_##b0m,P1_SUB_CAP_D3_##uc);if(!g_p1_dfs_go)return;}while(0)

/* Mode-A exact 128-leaf v10_eval_dc5 (single call site -> ALWAYS_INLINE, 0 uframe, 0 B bloat, 0 switch!) */
ALWAYS_INLINE void v10_eval_dc5(u32 cw15,u32 cw16,u32 fk,u32 u0v,u32 u1v,u32 u3v,u32 shi,
u32 AL8,u32 AR8,u32 EL12,u32 ER12,u32 EL11b,u32 ER11b,u32 EL11,u32 ER11,u32 mjL,u32 mjR,u32 chL){
g_p1_eq17_hit++;if(!g_p1_dfs_go)return; r42_v5c_ring64x64_tick(&g_p1_rlo_eq17,&g_p1_rhi_eq17,&g_p1_hc_eq17,P1_SUB_CAP_EQ17);if(!g_p1_dfs_go)return;
if(!g_v10_st.eq17_ready){bool_eval_eq17_tail_r42_c2w(&g_p1_o,&g_v10_st);g_out_AL10=g_v10_st.AL10;g_out_AR10=g_v10_st.AR10;g_out_T1_14_L=g_v10_st.T1_14_L;g_out_T1_14_R=g_v10_st.T1_14_R;g_out_T1_13_L=g_v10_st.T1_13_L;g_out_T1_13_R=g_v10_st.T1_13_R;g_out_T1_10_Lb=g_v10_st.T1_10_Lb;g_out_T1_10_Rb=g_v10_st.T1_10_Rb;g_out_CE10_Lb=g_v10_st.CE10_Lb;g_out_CE10_Rb=g_v10_st.CE10_Rb;}
u32 w20z=((cw15>>20u)&1u)^1u,b01=(fk<<4u)|(u0v<<3u)|(u1v<<2u)|(w20z<<1u)|u3v,sh=v10_exact_sh(shi,fk,u0v,u1v); u32 AL7=0u,AR7=0u,tL=0u,tR=0u,ce2=0u,ceR=0u,ce1=0u,ca1=0u,ca2=0u,rhs_b=0u; u32 cy_a7l=0u,cy_a7r=0u,cy_tl=1u,cy_tr=1u,cy_ce2=1u,cy_cer=1u,cy_ce1=1u,cy_ca1=1u,cy_ca2=1u,cy_rh=2u; u32 mR_b=0u,mR_x=0u,mL_b=0u,mL_x=0u,cR_b=0u,cR_e=0u,cL_b=0u,cL_e=0u;
const u32 w00=0x50c27a0au,w01=0x50c07a0au,w10=0xd0c07e02u,w11=0xd0027e02u,w20=0x50c07a0au,w21=0x50027a0au,w30=0xd0027e02u,w31=0xd0007e02u; g_p1_b01=b01;g_p1_cur_sh=sh;g_p1_cur_shi=shi;
#define _MA_STAGE(LO,HI,MK) do{ \
  l5_add3(EL11,g_p1_o.bA7L,g_p1_o.a109xL&AL8,(LO),(HI),&cy_a7l,&AL7); \
  l5_add3(ER11,g_p1_o.bA7R,g_p1_o.a109xR&AR8,(LO),(HI),&cy_a7r,&AR7); \
  u32 chR=ER11^(g_p1_o.ER13&(ER12^ER11)); \
  l5_sub(g_out_T1_10_Lb,mjL,(LO),(HI),&cy_tl,&tL);l5_sub(g_out_T1_10_Rb,mjR,(LO),(HI),&cy_tr,&tR); \
  l5_sub(g_out_CE10_Lb,chL,(LO),(HI),&cy_ce2,&ce2);l5_sub(g_out_CE10_Rb,chR,(LO),(HI),&cy_cer,&ceR); \
  l5_sub(ceR,R42_DW14,(LO),(HI),&cy_ce1,&ce1);l5_sub(ce1,tR,(LO),(HI),&cy_ca1,&ca1);l5_sub(ce2,tL,(LO),(HI),&cy_ca2,&ca2); \
  u32 s0al=0u,s0ar=0u,s1el=0u,s1er=0u; \
  for(u32 _i=(LO);_i<(HI);_i++){s0al|=l5_S0b(AL8,_i)<<_i;s0ar|=l5_S0b(AR8,_i)<<_i;s1el|=l5_S1b(EL12,_i)<<_i;s1er|=l5_S1b(ER12,_i)<<_i;} \
  l5_add5(g_p1_o.rinv,s0al,~s0ar,s1er,~s1el,(LO),(HI),&cy_rh,&rhs_b); \
  mR_b|=(AR8&AR7)&(MK);mR_x|=(AR8^AR7)&(MK);mL_b|=(AL8&AL7)&(MK);mL_x|=(AL8^AL7)&(MK); \
  cR_b|=(ER12&ER11)&(MK);cR_e|=(~ER12)&(MK);cL_b|=(EL12&EL11)&(MK);cL_e|=(~EL12)&(MK); \
  g_f14_ca1=ca1;g_f14_ca2=ca2;g_f14_ce1=ce1;g_f14_ce2=ce2;g_f14_rhs14=rhs_b; \
  g_f14_mar_b=mR_b;g_f14_mar_x=mR_x;g_f14_mal_b=mL_b;g_f14_mal_x=mL_x;g_f14_cer_b=cR_b;g_f14_cer_e=cR_e;g_f14_cel_b=cL_b;g_f14_cel_e=cL_e; \
}while(0)
_MA_STAGE(0u,2u,3u); u32 s2_done=0u,s3_done=0u,s4_done=0u,rhs_d0=0u,rhs_d1=0u,rhs_d2=0u,rhs_d3=0u,cw0=(w00&1u)?(w00^0x00020801u):w00,b0r0=0u,b0r1=0u; _L5_TP(b0_pair,B0_PAIR);u32 ok0=v10_f13_b0(&b0r0,&b0r1);
for(u32 br0=0u;br0<2u;br0++){
u32 c0c=cw0;cw0^=0x00020801u;if(!((ok0>>br0)&1u))continue;
if(br0==0u){_L5_TP(b0_m0,B0_M0);}else{_L5_TP(b0_m1,B0_M1);}
u32 r0=(br0==0u)?b0r0:b0r1;_L5_TD(1u);u32 r1=v10_f13_step(r0,(c0c>>1u)&1u,1u);if(!(r1>>7u))continue;
if(!s2_done){s2_done=1u;r42_v5c_ring64x64_tick(&g_p1_rlo_s2,&g_p1_rhi_s2,&g_p1_hc_s2,P1_SUB_CAP_S2);if(!g_p1_dfs_go)return;_MA_STAGE(2u,6u,0x3Cu);}
u32 cw2=((c0c>>2u)&1u)?(c0c^0x40060204u):c0c,b2r0=0u,b2r1=0u; _L5_TP(b2_pair,B2_PAIR);u32 ok2=v10_f13_b2(r1,2u,&b2r0,&b2r1);
for(u32 br2=0u;br2<2u;br2++){
u32 c2c=cw2;cw2^=0x40060204u;if(!((ok2>>br2)&1u))continue;
if(br2==0u){_L5_TP(b2_m0,B2_M0);}else{_L5_TP(b2_m1,B2_M1);}
u32 r2=(br2==0u)?b2r0:b2r1,fd=c2c^w00;
for(u32 grp=0u;grp<2u;grp++){
u32 cg=grp?(w10^fd):c2c,rs=r2; _L5_TD(3u);rs=v10_f13_step(rs,(cg>>3u)&1u,3u);if(!(rs>>7u))continue; _L5_TD(4u);rs=v10_f13_step(rs,(cg>>4u)&1u,4u);if(!(rs>>7u))continue; _L5_TD(5u);rs=v10_f13_step(rs,(cg>>5u)&1u,5u);if(!(rs>>7u))continue;
if(!s3_done){s3_done=1u;r42_v5c_ring64x64_tick(&g_p1_rlo_s3,&g_p1_rhi_s3,&g_p1_hc_s3,P1_SUB_CAP_S3);if(!g_p1_dfs_go)return;_MA_STAGE(6u,11u,0x7C0u);}
_L5_TD(6u);u32 r6=v10_f13_step(rs,(cg>>6u)&1u,6u);if(!(r6>>7u))continue; u32 cw7=((cg>>7u)&1u)?(cg^0x80u):cg,b7r0=0u,b7r1=0u; _L5_TP(b2_pair,B2_PAIR);u32 ok7=v10_f13_b2(r6,7u,&b7r0,&b7r1);
for(u32 br7=0u;br7<2u;br7++){
u32 c7c=cw7;cw7^=0x80u;if(!((ok7>>br7)&1u))continue;
if(br7==0u){_L5_TP(b2_m0,B2_M0);}else{_L5_TP(b2_m1,B2_M1);}
u32 r7=(br7==0u)?b7r0:b7r1; _L5_TD(8u);r7=v10_f13_step(r7,(c7c>>8u)&1u,8u);if(!(r7>>7u))continue; _L5_TD(9u);r7=v10_f13_step(r7,(c7c>>9u)&1u,9u);if(!(r7>>7u))continue; _L5_TD(10u);r7=v10_f13_step(r7,(c7c>>10u)&1u,10u);if(!(r7>>7u))continue;
if(!s4_done){s4_done=1u;r42_v5c_ring64x64_tick(&g_p1_rlo_s4,&g_p1_rhi_s4,&g_p1_hc_s4,P1_SUB_CAP_S4);if(!g_p1_dfs_go)return;_MA_STAGE(11u,32u,0xFFFFF800u);rhs_b+=sh;rhs_d0=rhs_b-g_pp_d13_0;rhs_d1=rhs_b-g_pp_d13_1;rhs_d2=rhs_b-g_pp_d13_2;rhs_d3=rhs_b-g_pp_d13_3;g_f14_AL8=AL8;g_f14_AR8=AR8;g_f14_EL12=EL12;g_f14_ER12=ER12;g_f14_T1_11_L=(0u-g_p1_o.bA7L)-(g_p1_o.a109xL&AL8);g_f14_T1_11_R=(0u-g_p1_o.bA7R)-(g_p1_o.a109xR&AR8);g_f14_EL11_b=EL11b;g_f14_ER11_b=ER11b;g_f14_cw15=cw15;g_f14_cw16=cw16;}
g_f14_rhs14=rhs_d0; _L5_TD(11u);r7=v10_f13_step(r7,(c7c>>11u)&1u,11u);if(!(r7>>7u))continue; _L5_TD(12u);r7=v10_f13_step(r7,(c7c>>12u)&1u,12u);if(!(r7>>7u))continue; u32 da=grp?1u:0u,db_=grp?3u:2u,wa0=grp?w10:w00,wa1=grp?w11:w01,wb0=grp?w30:w20,wb1=grp?w31:w21,f07=c7c^wa0;
for(u32 dk=0u;dk<2u;dk++){
u32 di=dk?db_:da,wp0=dk?wb0:wa0,wp1=dk?wb1:wa1,cp=dk?(wb0^f07):c7c,rp=r7; g_f14_rhs14=(di==0u)?rhs_d0:((di==1u)?rhs_d1:((di==2u)?rhs_d2:rhs_d3)); _L5_TD(13u);rp=v10_f13_step(rp,(cp>>13u)&1u,13u);if(!(rp>>7u))continue; _L5_TD(14u);rp=v10_f13_step(rp,(cp>>14u)&1u,14u);if(!(rp>>7u))continue; _L5_TD(15u);rp=v10_f13_step(rp,(cp>>15u)&1u,15u);if(!(rp>>7u))continue; _L5_TD(16u);rp=v10_f13_step(rp,(cp>>16u)&1u,16u);if(!(rp>>7u))continue; u32 fdd=cp^wp0,r17a=0u,r17b=0u;
_L5_TP(b2_pair,B2_PAIR);u32 ok17=v10_f13_b2(rp,17u,&r17a,&r17b);
for(u32 br17=0u;br17<2u;br17++){
if(!((ok17>>br17)&1u))continue;
if(br17==0u){_L5_TP(b2_m0,B2_M0);}else{_L5_TP(b2_m1,B2_M1);}
u32 pk=((di==0u)||(di==3u))?(br0^br17^1u):0u; u32 cb=pk?(wp1^fdd):cp; u32 c17c=(((cb>>17u)&1u)!=br17)?(cb^0x00860000u):cb; u32 r17=(br17==0u)?r17a:r17b; u32 cw18=((c17c>>18u)&1u)?(c17c^0x00440000u):c17c,r18a=0u,r18b=0u; _L5_TP(b2_pair,B2_PAIR);u32 ok18=v10_f13_b2(r17,18u,&r18a,&r18b);
for(u32 br18=0u;br18<2u;br18++){
u32 c18c=cw18;cw18^=0x00440000u;if(!((ok18>>br18)&1u))continue;
if(br18==0u){_L5_TP(b2_m0,B2_M0);}else{_L5_TP(b2_m1,B2_M1);}
u32 rt=(br18==0u)?r18a:r18b,ok2=1u;
for(u32 b=19u;b<32u;b++){_L5_TD(b);rt=v10_f13_step(rt,(c18c>>b)&1u,b);if(!(rt>>7u)){ok2=0u;break;}}
if(ok2){g_p1_d13_id=di;g_f14_win_w14=c18c;f13_leaf_v13();if(!g_p1_dfs_go)return;}
}}}}}}}
#undef _MA_STAGE
}
#undef _L5_TP
#undef _L5_TD


/* 32-level compile-time-constant-b nested-loop Phase-1 DFS (v10.4c M9e, 2-pass fk_pass in {0,1} SINGLE-BANK SR!):
   - Single bank of 9 per-slot masked SRs (5:4+6, 6:a4+c4(3+4), 10:a22+c16(4+6)) — ZERO 2-bank runtime muxing!
   - Pure-combinational v10.4b bok/adv/pair/quad + B31_RR ar9/al9 fold, exact lazy 1b el & 2b rh, all 5 rh-flip fusions
   - Immediate post-cap exit guards, ZERO recursion, ZERO 5-bit >>b barrel shifts, ZERO switch, ZERO runtime arrays! */
ALWAYS_INLINE void v104c_run_outer(u32 cs0){
g_p1_eq17_hit=0u; g_oq_r0=1ULL;g_oq_r1=1ULL;g_oq_r2_0=1ULL;g_oq_r2_1=0ULL;g_oq_r2_2=0ULL;g_oq_r2_3=0ULL;g_oq_stop=0u; g_oeq_r0=1ULL;g_oeq_r1_0=1ULL;g_oeq_r1_1=0ULL;g_oeq_r1_2=0ULL;g_oeq_r1_3=0ULL;g_oeq_stop=0u;
if(!g_p1_dfs_go)return;
u32 el_0=g_p1_o.EL11_cR,rh_0=g_p1_o.rhs15,w15=0u,w16=0u; u32 al9_31=(g_p1_o.AL9>>31u)&1u,ar9_31=(g_p1_o.AR9>>31u)&1u; u32 cALf31=((g_p1_o.cAL8>>31u)&1u)^al9_31,cARf31=((g_p1_o.cAR8>>31u)&1u)^ar9_31; u32 bA7Lf31=((g_p1_o.bA7L>>31u)&1u)^al9_31^(((g_p1_o.a109xL>>31u)&1u)&al9_31); u32 bA7Rf31=((g_p1_o.bA7R>>31u)&1u)^ar9_31^(((g_p1_o.a109xR>>31u)&1u)&ar9_31); u32 ar9xal9_31=ar9_31^al9_31;
u32 ma_AL8=0u,ma_AR8=0u,ma_EL12=0u,ma_ER12=0u,ma_EL11b=0u,ma_ER11b=0u,ma_EL11=0u,ma_ER11=0u,ma_mjL=0u,ma_mjR=0u,ma_chL=0u; v104b_bin_t _bin; (void)cs0;

#define _TK(nm,cp) do{r42_v5c_ring64x64_tick(&g_p1_rlo_##nm,&g_p1_rhi_##nm,&g_p1_hc_##nm,(cp));if(!g_p1_dfs_go)goto v104c_exit;}while(0)
#define _OQ() do{v102_oq_tick();if(g_oq_stop)goto v104c_exit;}while(0)
#define _SB(X,B,V) X=((X)&~(1u<<(B)))|(((u32)(V)&1u)<<(B))
#define _MA_SET(b,sc_,f16_,ma_) do{ \
  _SB(ma_AL8,b##u,(u32)sc_.aL0^(f16_)); _SB(ma_AR8,b##u,(u32)sc_.aR0^(f16_)); \
  _SB(ma_EL12,b##u,(u32)sc_.eL0^(f16_)); _SB(ma_ER12,b##u,(u32)sc_.eR0^(f16_)); \
  _SB(ma_EL11b,b##u,ma_.ebL); _SB(ma_ER11b,b##u,ma_.ebR); \
  _SB(ma_EL11,b##u,ma_.el11); _SB(ma_ER11,b##u,ma_.er11); \
  _SB(ma_mjL,b##u,ma_.mL); _SB(ma_mjR,b##u,ma_.mR); _SB(ma_chL,b##u,ma_.cL); }while(0)
#define _AS_C(sc_,f15_,f16_,u15_,u16_,cso_,mao_) do{ \
  if(!(f15_)&&!(f16_)) _TK(advc_b,P1_SUB_CAP_ADVC_B); \
  else if((f15_)&&!(f16_)) _TK(advc_15,P1_SUB_CAP_ADVC_15); \
  else if(!(f15_)&&(f16_)) _TK(advc_16,P1_SUB_CAP_ADVC_16); \
  else _TK(advc_1516,P1_SUB_CAP_ADVC_1516); \
  (cso_)=v104b_adv_const(&(sc_),0u,(f15_),(f16_),(u15_),(u16_),0u,0u,&(mao_)); }while(0)
#define _AS_R15(sc_,f16_,u15_,u16_,cso_,mao_) do{ \
  if(!(f16_)) _TK(advr15_b,P1_SUB_CAP_ADVR15_B); else _TK(advr15_16,P1_SUB_CAP_ADVR15_16); \
  (cso_)=v104b_adv_const(&(sc_),0u,0u,(f16_),(u15_),(u16_),1u,0u,&(mao_)); }while(0)
#define _AS_R16(sc_,f15_,u15_,u16_,cso_,mao_) do{ \
  if(!(f15_)) _TK(advr16_b,P1_SUB_CAP_ADVR16_B); else _TK(advr16_15,P1_SUB_CAP_ADVR16_15); \
  (cso_)=v104b_adv_const(&(sc_),0u,(f15_),0u,(u15_),(u16_),0u,1u,&(mao_)); }while(0)
#define _AS_RR(sc_,u15_,u16_,cso_,mao_) do{ \
  _TK(advrr_b,P1_SUB_CAP_ADVRR_B); \
  (cso_)=v104b_adv_const(&(sc_),0u,0u,0u,(u15_),(u16_),1u,1u,&(mao_)); }while(0)
#define _Q_PREP(b,nb) \
  u32 _qc0_##b=0u,_qc1_##b=0u,_qc2_##b=0u,_qc3_##b=0u; v104b_ma_t _qm0_##b={0},_qm1_##b={0},_qm2_##b={0},_qm3_##b={0}; \
  if(bm_##b==15u){_TK(quad_q,P1_SUB_CAP_QUAD_Q);v104b_adv_quad(&sc_##b,&_qc0_##b,&_qc1_##b,&_qc2_##b,&_qc3_##b,&_qm0_##b,&_qm1_##b,&_qm2_##b,&_qm3_##b);} \
  else{ \
    if((bm_##b&3u)==3u){_TK(pair_q01,P1_SUB_CAP_PAIR_Q01);v104b_adv_pair_f15(&sc_##b,0u,0u,0u,&_qc0_##b,&_qc1_##b,&_qm0_##b,&_qm1_##b);} \
    else{if(bm_##b&1u){_AS_C(sc_##b,0u,0u,0u,0u,_qc0_##b,_qm0_##b);} if(bm_##b&2u){_AS_C(sc_##b,1u,0u,1u,0u,_qc1_##b,_qm1_##b);}} \
    if((bm_##b&12u)==12u){_TK(pair_q23,P1_SUB_CAP_PAIR_Q23);v104b_adv_pair_f15(&sc_##b,1u,1u,0u,&_qc2_##b,&_qc3_##b,&_qm2_##b,&_qm3_##b);} \
    else{if(bm_##b&4u){_AS_C(sc_##b,0u,1u,0u,1u,_qc2_##b,_qm2_##b);} if(bm_##b&8u){_AS_C(sc_##b,1u,1u,1u,1u,_qc3_##b,_qm3_##b);}} \
  }
#define _Q_PICK(b,nb,k) \
  u32 cs_##nb=((k)==0u)?_qc0_##b:(((k)==1u)?_qc1_##b:(((k)==2u)?_qc2_##b:_qc3_##b)); \
  v104b_ma_t ma_##b=((k)==0u)?_qm0_##b:(((k)==1u)?_qm1_##b:(((k)==2u)?_qm2_##b:_qm3_##b));
#define _P16_PREP_R15(b,b15v) \
  u32 _pc0_##b=0u,_pc1_##b=0u; v104b_ma_t _pm0_##b={0},_pm1_##b={0}; \
  if(bm_##b==3u){_TK(pair_p16_r15,P1_SUB_CAP_PAIR_P16_R15);v104b_adv_pair_p16(&sc_##b,(b15v),1u,&_pc0_##b,&_pc1_##b,&_pm0_##b,&_pm1_##b);} \
  else{if(bm_##b&1u){_AS_R15(sc_##b,0u,(b15v),0u,_pc0_##b,_pm0_##b);} if(bm_##b&2u){_AS_R15(sc_##b,1u,(b15v),1u,_pc1_##b,_pm1_##b);}}
#define _P16_PREP_C(b,b15c) \
  u32 _pc0_##b=0u,_pc1_##b=0u; v104b_ma_t _pm0_##b={0},_pm1_##b={0}; \
  if(bm_##b==3u){_TK(pair_p16_c,P1_SUB_CAP_PAIR_P16_C);v104b_adv_pair_p16(&sc_##b,(b15c),0u,&_pc0_##b,&_pc1_##b,&_pm0_##b,&_pm1_##b);} \
  else{if(bm_##b&1u){_AS_C(sc_##b,0u,0u,(b15c),0u,_pc0_##b,_pm0_##b);} if(bm_##b&2u){_AS_C(sc_##b,0u,1u,(b15c),1u,_pc1_##b,_pm1_##b);}}
#define _P15_PREP_R16(b,b16v) \
  u32 _p15c0_##b=0u,_p15c1_##b=0u; v104b_ma_t _p15m0_##b={0},_p15m1_##b={0}; \
  if(bm_##b==3u){_TK(pair_p15_r16,P1_SUB_CAP_PAIR_P15_R16);v104b_adv_pair_f15(&sc_##b,0u,(b16v),1u,&_p15c0_##b,&_p15c1_##b,&_p15m0_##b,&_p15m1_##b);} \
  else{if(bm_##b&1u){_AS_R16(sc_##b,0u,0u,(b16v),_p15c0_##b,_p15m0_##b);} if(bm_##b&2u){_AS_R16(sc_##b,1u,1u,(b16v),_p15c1_##b,_p15m1_##b);}}

for(u32 fk_pass=0u;fk_pass<2u;fk_pass++){
g_f_h18=0u;g_f_bsk=0u;g_f_eq=0u; v104b_csr4a_rst(&g_sh5);v104b_csr6a_rst(&g_sh5c);v104b_sr4_rst(&g_sa6); v104b_csr3_rst(&g_sb6);v104b_csr4_6_rst(&g_sb6c);v104b_sr2_rst(&g_sa10);v104b_sr2_rst(&g_sa10c); v104b_csr4_10_rst(&g_sb10);v104b_csr6_10_rst(&g_sb10c); _OQ(); v104b_load_bin_c(&g_p1_o,el_0,rh_0,0u,&_bin);v104b_sc_t sc_0; _TK(q_b0,P1_SUB_CAP_Q_B0);
u32 bm_0=v104b_bok_b0_all4(&_bin,&sc_0);
for(u32 _k0=0u;_k0<4u;_k0++){if(!((bm_0>>_k0)&1u))continue;
v104b_ma_t ma_0;u32 cs_1=0u,v15_0=_k0&1u,v16_0=(_k0>>1u)&1u;
if(_k0==0u){_TK(adv0_b,P1_SUB_CAP_ADV0_B);cs_1=v104b_adv_const(&sc_0,1u,0u,0u,0u,0u,0u,0u,&ma_0);}
else if(_k0==1u){_TK(adv0_15,P1_SUB_CAP_ADV0_15);cs_1=v104b_adv_const(&sc_0,1u,1u,0u,1u,0u,0u,0u,&ma_0);}
else if(_k0==2u){_TK(adv0_16,P1_SUB_CAP_ADV0_16);cs_1=v104b_adv_const(&sc_0,1u,0u,1u,0u,1u,0u,0u,&ma_0);}
else{_TK(adv0_1516,P1_SUB_CAP_ADV0_1516);cs_1=v104b_adv_const(&sc_0,1u,1u,1u,1u,1u,0u,0u,&ma_0);}
_MA_SET(0,sc_0,v16_0,ma_0);_SB(w15,0u,v15_0);_SB(w16,0u,v16_0); u32 el_1=el_0,rh_1=rh_0,w0_1=v16_0; _OQ(); v104b_load_bin_c(&g_p1_o,el_1,rh_1,1u,&_bin);v104b_sc_t sc_1; _TK(q,P1_SUB_CAP_Q);u32 bm_1=v104b_bok_all4(cs_1,&_bin,&sc_1);_Q_PREP(1,2);
for(u32 _k1=0u;_k1<4u;_k1++){if(!((bm_1>>_k1)&1u))continue;
_Q_PICK(1,2,_k1);u32 v15_1=_k1&1u,v16_1=(_k1>>1u)&1u; _MA_SET(1,sc_1,v16_1,ma_1);_SB(w15,1u,v15_1);_SB(w16,1u,v16_1); u32 el_2=el_1,rh_2=rh_1,w0_2=w0_1; _OQ(); v104b_load_bin_c(&g_p1_o,el_2,rh_2,2u,&_bin);v104b_sc_t sc_2; _TK(q,P1_SUB_CAP_Q);u32 bm_2=v104b_bok_all4(cs_2,&_bin,&sc_2);_Q_PREP(2,3);
for(u32 _k2=0u;_k2<4u;_k2++){if(!((bm_2>>_k2)&1u))continue;
_Q_PICK(2,3,_k2);u32 v15_2=_k2&1u,v16_2=(_k2>>1u)&1u; _MA_SET(2,sc_2,v16_2,ma_2);_SB(w15,2u,v15_2);_SB(w16,2u,v16_2); u32 el_3=el_2,rh_3=rh_2,w0_3=w0_2; _OQ(); v104b_load_bin_c(&g_p1_o,el_3,rh_3,3u,&_bin);v104b_sc_t sc_3; _TK(q,P1_SUB_CAP_Q);u32 bm_3=v104b_bok_all4(cs_3,&_bin,&sc_3);_Q_PREP(3,4);
for(u32 _k3=0u;_k3<4u;_k3++){if(!((bm_3>>_k3)&1u))continue;
_Q_PICK(3,4,_k3);u32 v15_3=_k3&1u,v16_3=(_k3>>1u)&1u; _MA_SET(3,sc_3,v16_3,ma_3);_SB(w15,3u,v15_3);_SB(w16,3u,v16_3); u32 el_4=el_3,rh_4=rh_3,w0_4=w0_3; _OQ(); v104b_load_bin_c(&g_p1_o,el_4,rh_4,4u,&_bin);v104b_sc_t sc_4; _TK(q,P1_SUB_CAP_Q);u32 bm_4=v104b_bok_all4(cs_4,&_bin,&sc_4)&(fk_pass?0xAu:0x5u);_Q_PREP(4,5);
for(u32 _k4=0u;_k4<4u;_k4++){if(!((bm_4>>_k4)&1u))continue;
_Q_PICK(4,5,_k4);u32 v15_4=_k4&1u,v16_4=(_k4>>1u)&1u; _MA_SET(4,sc_4,v16_4,ma_4);_SB(w15,4u,v15_4);_SB(w16,4u,v16_4); u32 fk_5=fk_pass,el_5=el_4,rh_5=rh_4;
if(fk_pass){u32 dlf_4=g_pp_d15_diff>>8u;el_5=(el_4&0xFFu)|(((el_4>>8u)-dlf_4)<<8u);rh_5=(rh_4&0xFFu)|(((rh_4>>8u)-dlf_4)<<8u);}
u32 w0_5=w0_4,u3_5=w0_4^v16_4^fk_5; _TK(b4,P1_SUB_CAP_B4);if(fk_pass){_TK(b4_f1,P1_SUB_CAP_B4_F1);}
u32 p5_h18=g_f_h18,p5_bsk=g_f_bsk,p5_eq=g_f_eq;g_f_h18=0u;g_f_bsk=0u;g_f_eq=0u; u32 mb5=w0_5|(u3_5<<1u);int f5=-1,f5c=-1;
if(v104b_csr4a_chk(&g_sh5,cs_5,mb5,&f5)){if(!g_p1_dfs_go)goto v104c_exit;g_f_bsk=1u|p5_bsk;g_f_h18|=p5_h18;g_f_eq|=p5_eq;continue;}
if(!g_p1_dfs_go)goto v104c_exit;
if(f5<0&&v104b_csr6a_chk(&g_sh5c,cs_5,mb5,&f5c)){if(!g_p1_dfs_go)goto v104c_exit;g_f_bsk=1u|p5_bsk;g_f_h18|=p5_h18;g_f_eq|=p5_eq;continue;}
if(!g_p1_dfs_go)goto v104c_exit;
_OQ(); v104b_load_bin_c(&g_p1_o,el_5,rh_5,5u,&_bin);v104b_sc_t sc_5; _TK(q,P1_SUB_CAP_Q);u32 bm_5=v104b_bok_all4(cs_5,&_bin,&sc_5);_Q_PREP(5,6);
for(u32 _k5=0u;_k5<4u;_k5++){if(!((bm_5>>_k5)&1u))continue;
_Q_PICK(5,6,_k5);u32 v15_5=_k5&1u,v16_5=(_k5>>1u)&1u; _MA_SET(5,sc_5,v16_5,ma_5);_SB(w15,5u,v15_5);_SB(w16,5u,v16_5); u32 fk_6=fk_5,el_6=el_5,rh_6=rh_5,w0_6=w0_5,u3_6=u3_5,u1_6=v15_5^1u,u1fk1_6=u1_6^fk_5^1u; u32 p6_h18=g_f_h18,p6_bsk=g_f_bsk,p6_eq=g_f_eq;g_f_h18=0u;g_f_bsk=0u;g_f_eq=0u;
if(v104b_sr4_chk(&g_sa6,cs_6)){if(!g_p1_dfs_go)goto v104c_exit;g_f_h18|=p6_h18;g_f_bsk|=p6_bsk;g_f_eq|=p6_eq;continue;}
if(!g_p1_dfs_go)goto v104c_exit;
u32 tag6=cs_6|(u1_6<<14u);int f6=-1,f6c=-1;
if(v104b_csr3_chk(&g_sb6,tag6,mb5,&f6)){if(!g_p1_dfs_go)goto v104c_exit;g_f_bsk=1u|p6_bsk;g_f_h18|=p6_h18;g_f_eq|=p6_eq;continue;}
if(!g_p1_dfs_go)goto v104c_exit;
if(f6<0&&v104b_csr4_6_chk(&g_sb6c,tag6,mb5,&f6c)){if(!g_p1_dfs_go)goto v104c_exit;g_f_bsk=1u|p6_bsk;g_f_h18|=p6_h18;g_f_eq|=p6_eq;continue;}
if(!g_p1_dfs_go)goto v104c_exit;
_OQ(); v104b_load_bin_c(&g_p1_o,el_6,rh_6,6u,&_bin);v104b_sc_t sc_6; _TK(q,P1_SUB_CAP_Q);u32 bm_6=v104b_bok_all4(cs_6,&_bin,&sc_6);_Q_PREP(6,7);
for(u32 _k6=0u;_k6<4u;_k6++){if(!((bm_6>>_k6)&1u))continue;
_Q_PICK(6,7,_k6);u32 v15_6=_k6&1u,v16_6=(_k6>>1u)&1u; _MA_SET(6,sc_6,v16_6,ma_6);_SB(w15,6u,v15_6);_SB(w16,6u,v16_6); u32 fk_7=fk_6,el_7=el_6,rh_7=rh_6,w0_7=w0_6,u3_7=u3_6,u1_7=u1_6,u1fk1_7=u1fk1_6,w6_7=v16_6; _OQ(); v104b_load_bin_c(&g_p1_o,el_7,rh_7,7u,&_bin);v104b_sc_t sc_7;u32 b15_7=fk_7; _TK(p16_r,P1_SUB_CAP_P16_R);u32 bm_7=v104b_bok_p16_r(cs_7,&_bin,b15_7,&sc_7);_P16_PREP_R15(7,b15_7);
for(u32 v16_7=0u;v16_7<2u;v16_7++){if(!((bm_7>>v16_7)&1u))continue;
u32 cs_8=v16_7?_pc1_7:_pc0_7;v104b_ma_t ma_7=v16_7?_pm1_7:_pm0_7;u32 v15_7=b15_7; _MA_SET(7,sc_7,v16_7,ma_7);_SB(w15,7u,v15_7);_SB(w16,7u,v16_7); u32 fk_8=fk_7,el_8=el_7,rh_8=rh_7,w0_8=w0_7,u3_8=u3_7,u1_8=u1_7,u1fk1_8=u1fk1_7,w6_8=w6_7; _OQ(); v104b_load_bin_c(&g_p1_o,el_8,rh_8,8u,&_bin);v104b_sc_t sc_8;u32 b15_8=fk_8^1u; _TK(p16_r,P1_SUB_CAP_P16_R);u32 bm_8=v104b_bok_p16_r(cs_8,&_bin,b15_8,&sc_8);_P16_PREP_R15(8,b15_8);
for(u32 v16_8=0u;v16_8<2u;v16_8++){if(!((bm_8>>v16_8)&1u))continue;
u32 cs_9=v16_8?_pc1_8:_pc0_8;v104b_ma_t ma_8=v16_8?_pm1_8:_pm0_8;u32 v15_8=b15_8; _MA_SET(8,sc_8,v16_8,ma_8);_SB(w15,8u,v15_8);_SB(w16,8u,v16_8); u32 fk_9=fk_8,el_9=el_8,rh_9=rh_8,w0_9=w0_8,u3_9=u3_8,u1_9=u1_8,u1fk1_9=u1fk1_8,w6_9=w6_8,w8_9=v16_8; _OQ(); v104b_load_bin_c(&g_p1_o,el_9,rh_9,9u,&_bin);v104b_sc_t sc_9;u32 b15_9=fk_9; _TK(p16_r,P1_SUB_CAP_P16_R);u32 bm_9=v104b_bok_p16_r(cs_9,&_bin,b15_9,&sc_9);_P16_PREP_R15(9,b15_9);
for(u32 v16_9=0u;v16_9<2u;v16_9++){if(!((bm_9>>v16_9)&1u))continue;
u32 cs_10=v16_9?_pc1_9:_pc0_9;v104b_ma_t ma_9=v16_9?_pm1_9:_pm0_9;u32 v15_9=b15_9; _MA_SET(9,sc_9,v16_9,ma_9);_SB(w15,9u,v15_9);_SB(w16,9u,v16_9); u32 fk_10=fk_9,el_10=el_9,rh_10=rh_9,w0_10=w0_9,u3_10=u3_9,u1_10=u1_9,u1fk1_10=u1fk1_9,w6_10=w6_9,w8_10=w8_9; u32 p10_h18=g_f_h18,p10_bsk=g_f_bsk,p10_eq=g_f_eq;g_f_h18=0u;g_f_bsk=0u;g_f_eq=0u;
if(v104b_sr2_chk(&g_sa10,cs_10)){if(!g_p1_dfs_go)goto v104c_exit;g_f_h18|=p10_h18;g_f_bsk|=p10_bsk;g_f_eq|=p10_eq;continue;}
if(!g_p1_dfs_go)goto v104c_exit;
if(v104b_sr2_chk(&g_sa10c,cs_10)){if(!g_p1_dfs_go)goto v104c_exit;g_f_h18|=p10_h18;g_f_bsk|=p10_bsk;g_f_eq|=p10_eq;continue;}
if(!g_p1_dfs_go)goto v104c_exit;
u32 tag10=cs_10|(w8_10<<14u),mb10=w0_10|(u3_10<<1u)|(u1_10<<2u)|(w6_10<<3u);int f10=-1,f10c=-1;
if(v104b_csr4_10_chk(&g_sb10,tag10,mb10,&f10)){if(!g_p1_dfs_go)goto v104c_exit;g_f_bsk=1u|p10_bsk;g_f_h18|=p10_h18;g_f_eq|=p10_eq;continue;}
if(!g_p1_dfs_go)goto v104c_exit;
if(f10<0&&v104b_csr6_10_chk(&g_sb10c,tag10,mb10,&f10c)){if(!g_p1_dfs_go)goto v104c_exit;g_f_bsk=1u|p10_bsk;g_f_h18|=p10_h18;g_f_eq|=p10_eq;continue;}
if(!g_p1_dfs_go)goto v104c_exit;
_OQ(); v104b_load_bin_c(&g_p1_o,el_10,rh_10,10u,&_bin);v104b_sc_t sc_10; _TK(q,P1_SUB_CAP_Q);u32 bm_10=v104b_bok_all4(cs_10,&_bin,&sc_10);_Q_PREP(10,11);
for(u32 _k10=0u;_k10<4u;_k10++){if(!((bm_10>>_k10)&1u))continue;
_Q_PICK(10,11,_k10);u32 v15_10=_k10&1u,v16_10=(_k10>>1u)&1u; _MA_SET(10,sc_10,v16_10,ma_10);_SB(w15,10u,v15_10);_SB(w16,10u,v16_10); u32 fk_11=fk_10,el_11=el_10,rh_11=rh_10,w0_11=w0_10,u3_11=u3_10,u1_11=u1_10,u1fk1_11=u1fk1_10,w6_11=w6_10,w8_11=w8_10,w10_11=v16_10,w15_10_11=v15_10; _OQ(); v104b_load_bin_c(&g_p1_o,el_11,rh_11,11u,&_bin);v104b_sc_t sc_11;u32 b15_11=fk_11; _TK(p16_r,P1_SUB_CAP_P16_R);u32 bm_11=v104b_bok_p16_r(cs_11,&_bin,b15_11,&sc_11);_P16_PREP_R15(11,b15_11);
for(u32 v16_11=0u;v16_11<2u;v16_11++){if(!((bm_11>>v16_11)&1u))continue;
u32 cs_12=v16_11?_pc1_11:_pc0_11;v104b_ma_t ma_11=v16_11?_pm1_11:_pm0_11;u32 v15_11=b15_11; _MA_SET(11,sc_11,v16_11,ma_11);_SB(w15,11u,v15_11);_SB(w16,11u,v16_11); u32 fk_12=fk_11,el_12=el_11,rh_12=rh_11,w0_12=w0_11,u3_12=u3_11,u1_12=u1_11,u1fk1_12=u1fk1_11,w6_12=w6_11,w8_12=w8_11,w10_12=w10_11,w15_10_12=w15_10_11; _OQ(); v104b_load_bin_c(&g_p1_o,el_12,rh_12,12u,&_bin);v104b_sc_t sc_12; _TK(q,P1_SUB_CAP_Q);u32 bm_12=v104b_bok_all4(cs_12,&_bin,&sc_12);_Q_PREP(12,13);
for(u32 _k12=0u;_k12<4u;_k12++){if(!((bm_12>>_k12)&1u))continue;
_Q_PICK(12,13,_k12);u32 v15_12=_k12&1u,v16_12=(_k12>>1u)&1u; _MA_SET(12,sc_12,v16_12,ma_12);_SB(w15,12u,v15_12);_SB(w16,12u,v16_12); u32 fk_13=fk_12,el_13=el_12,rh_13=rh_12,w0_13=w0_12,u3_13=u3_12,u1_13=u1_12,u1fk1_13=u1fk1_12,w6_13=w6_12,w8_13=w8_12,w10_13=w10_12,w15_10_13=w15_10_12; u32 w15_12_13=v15_12,w16_12_13=v16_12,b13_13=v15_12^fk_12; _OQ(); v104b_load_bin_c(&g_p1_o,el_13,rh_13,13u,&_bin);v104b_sc_t sc_13;u32 b15_13=w15_12_13;
_TK(p16_r,P1_SUB_CAP_P16_R);u32 bm_13=v104b_bok_p16_r(cs_13,&_bin,b15_13,&sc_13);_P16_PREP_R15(13,b15_13);
for(u32 v16_13=0u;v16_13<2u;v16_13++){if(!((bm_13>>v16_13)&1u))continue;
u32 cs_14=v16_13?_pc1_13:_pc0_13;v104b_ma_t ma_13=v16_13?_pm1_13:_pm0_13;u32 v15_13=b15_13; _MA_SET(13,sc_13,v16_13,ma_13);_SB(w15,13u,v15_13);_SB(w16,13u,v16_13); u32 fk_14=fk_13,el_14=el_13,rh_14=rh_13,w0_14=w0_13,u3_14=u3_13,u1_14=u1_13,u1fk1_14=u1fk1_13,w6_14=w6_13,w8_14=w8_13,w10_14=w10_13,w15_10_14=w15_10_13; u32 w15_12_14=w15_12_13,w16_12_14=w16_12_13,b13_14=b13_13,w16_13_14=v16_13; _OQ(); v104b_load_bin_c(&g_p1_o,el_14,rh_14,14u,&_bin);v104b_sc_t sc_14;
_TK(ex1_rr,P1_SUB_CAP_EX1_RR); u32 v15_14=fk_14,v16_14=w10_14^fk_14^1u;
if(!v104b_bok_one_rr(cs_14,&_bin,v15_14,v16_14,&sc_14))continue;
v104b_ma_t ma_14;u32 cs_15=0u;_AS_RR(sc_14,v15_14,v16_14,cs_15,ma_14); _MA_SET(14,sc_14,0u,ma_14);_SB(w15,14u,v15_14);_SB(w16,14u,v16_14);
/* Fusion 14->15 (lazy rh: d_15=-1 => br16=~rh15, eq_cr^=1u!) */
_TK(fuse_b15_bok,P1_SUB_CAP_FUSE_B15_BOK); v104b_load_bin_c(&g_p1_o,el_14,rh_14,15u,&_bin);v104b_sc_t sc_15_base; u32 b15_15=fk_14^1u,bm15_0=v104b_bok_p16_r(cs_15,&_bin,b15_15,&sc_15_base),bm15_6=bm15_0^3u;
for(u32 _f14=0u;_f14<2u;_f14++){
u32 bm_15=(_f14==0u)?bm15_0:bm15_6;if(!bm_15)continue; u32 fk_15=fk_14,el_15=el_14,rh_15=rh_14,shi_15=0u,crh_15=2u;v104b_sc_t sc_15=sc_15_base;
if(_f14==1u){crh_15=((rh_14>>15u)&1u)?2u:1u;shi_15=3u;sc_15.eq_cr^=1u;}
u32 w0_15=w0_14,u3_15=u3_14,u1_15=u1_14,u1fk1_15=u1fk1_14,w6_15=w6_14,w8_15=w8_14,w10_15=w10_14,w15_10_15=w15_10_14; u32 w15_12_15=w15_12_14,w16_12_15=w16_12_14,b13_15=b13_14,w16_13_15=w16_13_14; _P16_PREP_R15(15,b15_15);
for(u32 v16_15=0u;v16_15<2u;v16_15++){if(!((bm_15>>v16_15)&1u))continue;
u32 cs_16=v16_15?_pc1_15:_pc0_15;v104b_ma_t ma_15=v16_15?_pm1_15:_pm0_15;u32 v15_15=b15_15; _MA_SET(15,sc_15,v16_15,ma_15);_SB(w15,15u,v15_15);_SB(w16,15u,v16_15);
/* Fusion 15->16 (lazy rh W8 & D4A!) */
u32 fk_16=fk_15,el_16=el_15,rh_16=rh_15,shi_16=shi_15,crh_16=2u; u32 v15_16=fk_16,v16_16=w16_12_15^fk_16,ok_16=0u; _TK(fuse_b16_bok,P1_SUB_CAP_FUSE_B16_BOK); v104b_sc_t sc_16;
if(shi_15==3u){
u32 r16_7=v104b_lrh_step((rh_15>>16u)&1u,0,0u,crh_15,&crh_16); u32 rh16_arg=(rh_15&~(1u<<16u))|(r16_7<<16u); v104b_load_bin_c(&g_p1_o,el_16,rh16_arg,16u,&_bin); ok_16=v104b_bok_one_rr(cs_16,&_bin,v15_16,v16_16,&sc_16);
if(ok_16){shi_16=4u;}
else{(void)v104b_lrh_step((rh_15>>16u)&1u,1,0u,crh_15,&crh_16);shi_16=3u;sc_16.eq_cr^=1u;}
}else{
v104b_load_bin_c(&g_p1_o,el_16,rh_15,16u,&_bin); ok_16=v104b_bok_one_rr(cs_16,&_bin,v15_16,v16_16,&sc_16);
if(ok_16){shi_16=0u;crh_16=2u;}
else{(void)v104b_lrh_step((rh_15>>16u)&1u,fk_15?1:-1,0u,2u,&crh_16);shi_16=1u;sc_16.eq_cr^=1u;}
}
v104b_ma_t ma_16;u32 cs_17=0u;_AS_RR(sc_16,v15_16,v16_16,cs_17,ma_16); _MA_SET(16,sc_16,0u,ma_16);_SB(w15,16u,v15_16);_SB(w16,16u,v16_16); u32 fk_17=fk_16,shi_17=shi_16,el_17=el_16,rh_17=rh_16,crh_17=crh_16,w0_17=w0_15,u3_17=u3_15,u1_17=u1_15,u1fk1_17=u1fk1_15,w6_17=w6_15,w8_17=w8_15,w10_17=w10_15,w15_10_17=w15_10_15; u32 w15_12_17=w15_12_15,b13_17=b13_15,w16_13_17=w16_13_15,w16_16_17=v16_16; _OQ(); u32 rh17_eff=rh_17,crh_17e=crh_17;
if(shi_17!=0u){u32 r17=v104b_lrh_step((rh_17>>17u)&1u,0,0u,crh_17,&crh_17e);rh17_eff=(rh_17&~(1u<<17u))|(r17<<17u);}
v104b_load_bin_c(&g_p1_o,el_17,rh17_eff,17u,&_bin);v104b_sc_t sc_17; _TK(ex1_r15,P1_SUB_CAP_EX1_R15);u32 v15_17=fk_17^1u;
if(!v104b_bok_one_r15(cs_17,&_bin,v15_17,1u,&sc_17))continue;
v104b_ma_t ma_17;u32 cs_18=0u;_AS_R15(sc_17,0u,v15_17,1u,cs_18,ma_17); _MA_SET(17,sc_17,0u,ma_17);_SB(w15,17u,v15_17);_SB(w16,17u,1u); g_f_h18=1u; u32 fk_18=fk_17,shi_18=shi_17,el_18=el_17,rh_18=rh_17,crh_18=crh_17e,w0_18=w0_17,u3_18=u3_17,u1_18=u1_17,u1fk1_18=u1fk1_17,w6_18=w6_17,w8_18=w8_17,w10_18=w10_17,w15_10_18=w15_10_17; u32 w15_12_18=w15_12_17,b13_18=b13_17,w16_13_18=w16_13_17,w16_16_18=w16_16_17; _OQ(); u32 rh18_eff=rh_18,crh_18e=crh_18;
if(shi_18!=0u){u32 r18=v104b_lrh_step((rh_18>>18u)&1u,0,0u,crh_18,&crh_18e);rh18_eff=(rh_18&~(1u<<18u))|(r18<<18u);}
v104b_load_bin_c(&g_p1_o,el_18,rh18_eff,18u,&_bin);v104b_sc_t sc_18;u32 b15_18=u3_18^1u; _TK(p16_r,P1_SUB_CAP_P16_R);u32 bm_18=v104b_bok_p16_r(cs_18,&_bin,b15_18,&sc_18);_P16_PREP_R15(18,b15_18);
for(u32 v16_18=0u;v16_18<2u;v16_18++){if(!((bm_18>>v16_18)&1u))continue;
u32 cs_19=v16_18?_pc1_18:_pc0_18;v104b_ma_t ma_18=v16_18?_pm1_18:_pm0_18;u32 v15_18=b15_18; _MA_SET(18,sc_18,v16_18,ma_18);_SB(w15,18u,v15_18);_SB(w16,18u,v16_18); u32 fk_19=fk_18,shi_19=shi_18,el_19=el_18,rh_19=rh_18,crh_19=crh_18e,w0_19=w0_18,u3_19=u3_18,u1_19=u1_18,u1fk1_19=u1fk1_18,w6_19=w6_18,w8_19=w8_18,w10_19=w10_18,w15_10_19=w15_10_18; u32 w15_12_19=w15_12_18,b13_19=b13_18,w16_13_19=w16_13_18,w16_16_19=w16_16_18; _OQ(); _TK(lb_el_b19,P1_SUB_CAP_LB_EL_B19);
u32 br_el_19e=0u,e19=v104b_fsub1((el_19>>19u)&1u,u3_19,0u,&br_el_19e); u32 el19_eff=(el_19&~(1u<<19u))|(e19<<19u),crh_19e=2u; u32 r19=v104b_lrh_step((rh_19>>19u)&1u,-(int)u3_19,(u32)(shi_19==0u),crh_19,&crh_19e); u32 rh19_eff=(rh_19&~(1u<<19u))|(r19<<19u); v104b_load_bin_c(&g_p1_o,el19_eff,rh19_eff,19u,&_bin);v104b_sc_t sc_19; _TK(p16_c,P1_SUB_CAP_P16_C);u32 bm_19=v104b_bok_p16_c(cs_19,&_bin,1u,&sc_19);_P16_PREP_C(19,1u);
for(u32 v16_19=0u;v16_19<2u;v16_19++){if(!((bm_19>>v16_19)&1u))continue;
u32 cs_20=v16_19?_pc1_19:_pc0_19;v104b_ma_t ma_19=v16_19?_pm1_19:_pm0_19; _MA_SET(19,sc_19,v16_19,ma_19);_SB(w15,19u,1u);_SB(w16,19u,v16_19); u32 fk_20=fk_19,shi_20=shi_19,el_20=el_19,rh_20=rh_19,br_el_20=br_el_19e,crh_20=crh_19e,w0_20=w0_19,u3_20=u3_19,u1_20=u1_19,u1fk1_20=u1fk1_19,w6_20=w6_19,w8_20=w8_19,w10_20=w10_19,w15_10_20=w15_10_19; u32 w15_12_20=w15_12_19,b13_20=b13_19,w16_13_20=w16_13_19,w16_16_20=w16_16_19; _OQ(); _TK(lb_el_prop,P1_SUB_CAP_LB_EL_PROP);
u32 br_el_20e=0u,e20=v104b_fsub1((el_20>>20u)&1u,0u,br_el_20,&br_el_20e); u32 el20_eff=(el_20&~(1u<<20u))|(e20<<20u),crh_20e=2u; u32 r20=v104b_lrh_step((rh_20>>20u)&1u,0,(u32)(shi_20==0u),crh_20,&crh_20e); u32 rh20_eff=(rh_20&~(1u<<20u))|(r20<<20u); v104b_load_bin_c(&g_p1_o,el20_eff,rh20_eff,20u,&_bin);v104b_sc_t sc_20; _TK(q,P1_SUB_CAP_Q);u32 bm_20=v104b_bok_all4(cs_20,&_bin,&sc_20);_Q_PREP(20,21);
for(u32 _k20=0u;_k20<4u;_k20++){if(!((bm_20>>_k20)&1u))continue;
_Q_PICK(20,21,_k20);u32 v15_20=_k20&1u,v16_20=(_k20>>1u)&1u; _MA_SET(20,sc_20,v16_20,ma_20);_SB(w15,20u,v15_20);_SB(w16,20u,v16_20); u32 fk_21=fk_20,shi_21=shi_20,el_21=el_20,rh_21=rh_20,br_el_21=br_el_20e,crh_21=crh_20e,w0_21=w0_20,u3_21=u3_20,u1_21=u1_20,u1fk1_21=u1fk1_20,w6_21=w6_20,w8_21=w8_20,w10_21=w10_20,w15_10_21=w15_10_20; u32 w15_12_21=w15_12_20,b13_21=b13_20,w16_13_21=w16_13_20,w16_16_21=w16_16_20,w20_21=v15_20; _OQ(); u32 sub21=w20_21^1u,br_el_21e=0u,crh_21e=2u;
_TK(lb_el_sub,P1_SUB_CAP_LB_EL_SUB); u32 e21=v104b_fsub1((el_21>>21u)&1u,sub21,br_el_21,&br_el_21e); u32 el21_eff=(el_21&~(1u<<21u))|(e21<<21u),r21=0u;
if(shi_21==0u){_TK(lrh1_sub,P1_SUB_CAP_LRH1_SUB);u32 nb=0u;r21=v104b_fsub1((rh_21>>21u)&1u,sub21,2u-crh_21,&nb);crh_21e=2u-nb;}
else{_TK(lrh2_sub,P1_SUB_CAP_LRH2_SUB);u32 c0=0u,c1=0u,nc0=0u,nc1=0u;v104b_lrh_dec(crh_21,&c0,&c1);r21=v104b_lrh2_dsub((rh_21>>21u)&1u,sub21,c0,c1,&nc0,&nc1);crh_21e=v104b_lrh_enc(nc0,nc1);}
u32 rh21_eff=(rh_21&~(1u<<21u))|(r21<<21u); v104b_load_bin_c(&g_p1_o,el21_eff,rh21_eff,21u,&_bin);v104b_sc_t sc_21;u32 b16_21=w0_21^1u^fk_21; _TK(p15_r,P1_SUB_CAP_P15_R);u32 bm_21=v104b_bok_p15_r(cs_21,&_bin,b16_21,&sc_21);_P15_PREP_R16(21,b16_21);
for(u32 v15_21=0u;v15_21<2u;v15_21++){if(!((bm_21>>v15_21)&1u))continue;
u32 cs_22=v15_21?_p15c1_21:_p15c0_21;v104b_ma_t ma_21=v15_21?_p15m1_21:_p15m0_21;u32 v16_21=b16_21; _MA_SET(21,sc_21,0u,ma_21);_SB(w15,21u,v15_21);_SB(w16,21u,v16_21); u32 fk_22=fk_21,shi_22=shi_21,el_22=el_21,rh_22=rh_21,br_el_22=br_el_21e,crh_22=crh_21e,u3_22=u3_21,u1_22=u1_21,w6_22=w6_21,w8_22=w8_21,w10_22=w10_21,w15_10_22=w15_10_21; u32 w15_12_22=w15_12_21,b13_22=b13_21,w16_13_22=w16_13_21,w16_16_22=w16_16_21,w20_22=w20_21; u32 u0_22=w15_12_21^v15_21^u1fk1_21; _OQ();
_TK(lb_el_prop,P1_SUB_CAP_LB_EL_PROP); u32 br_el_22e=0u,e22=v104b_fsub1((el_22>>22u)&1u,0u,br_el_22,&br_el_22e); u32 el22_eff=(el_22&~(1u<<22u))|(e22<<22u),crh_22e=2u; u32 r22=v104b_lrh_step((rh_22>>22u)&1u,0,(u32)(shi_22==0u),crh_22,&crh_22e); u32 rh22_eff=(rh_22&~(1u<<22u))|(r22<<22u); v104b_load_bin_c(&g_p1_o,el22_eff,rh22_eff,22u,&_bin);v104b_sc_t sc_22;u32 b15_22=u1_22^1u;
_TK(p16_r,P1_SUB_CAP_P16_R);u32 bm_22=v104b_bok_p16_r(cs_22,&_bin,b15_22,&sc_22);_P16_PREP_R15(22,b15_22);
for(u32 v16_22=0u;v16_22<2u;v16_22++){if(!((bm_22>>v16_22)&1u))continue;
u32 cs_23=v16_22?_pc1_22:_pc0_22;v104b_ma_t ma_22=v16_22?_pm1_22:_pm0_22;u32 v15_22=b15_22; _MA_SET(22,sc_22,v16_22,ma_22);_SB(w15,22u,v15_22);_SB(w16,22u,v16_22);
/* Fusion 22->23 (lazy el + lazy rh 16B!) */
u32 fk_23=fk_22,shi_23=shi_22,el_23=el_22,rh_23=rh_22,br_el_23=0u,crh_23=2u; _TK(lb_el_prop,P1_SUB_CAP_LB_EL_PROP); u32 e23=v104b_fsub1((el_22>>23u)&1u,u1_22,br_el_22e,&br_el_23); u32 el23_arg=(el_22&~(1u<<23u))|(e23<<23u); int d23=-(int)u1_22+((shi_22==3u||shi_22==4u)?-1:0); u32 r23=v104b_lrh_step((rh_22>>23u)&1u,d23,(u32)(shi_22==0u),crh_22e,&crh_23); u32 rh23_arg=(rh_22&~(1u<<23u))|(r23<<23u); u32 v15_23=w15_12_22^1u^fk_22,v16_23=w6_22^w20_22^1u;
_TK(fuse_b23_bok,P1_SUB_CAP_FUSE_B23_BOK); v104b_load_bin_c(&g_p1_o,el23_arg,rh23_arg,23u,&_bin);v104b_sc_t sc_23; u32 ok_23=v104b_bok_one_rr(cs_23,&_bin,v15_23,v16_23,&sc_23);
if(shi_22==0u){
if(ok_23){shi_23=0u;}
else{(void)v104b_lrh_step((rh_22>>23u)&1u,u1_22?0:-1,0u,crh_22e,&crh_23);shi_23=5u;sc_23.eq_cr^=1u;}
}else{if(!ok_23)continue;}
v104b_ma_t ma_23;u32 cs_24=0u;_AS_RR(sc_23,v15_23,v16_23,cs_24,ma_23); _MA_SET(23,sc_23,0u,ma_23);_SB(w15,23u,v15_23);_SB(w16,23u,v16_23); u32 fk_24=fk_23,shi_24=shi_23,el_24=el_23,rh_24=rh_23,br_el_24=br_el_23,crh_24=crh_23,u3_24=u3_22,u1_24=u1_22,w8_24=w8_22,w10_24=w10_22,w15_10_24=w15_10_22; u32 b13_24=b13_22,w16_13_24=w16_13_22,w16_16_24=w16_16_22,u0_24=u0_22,p234_24=v16_23; _OQ(); _TK(lb_el_prop,P1_SUB_CAP_LB_EL_PROP);
u32 br_el_24e=0u,e24=v104b_fsub1((el_24>>24u)&1u,0u,br_el_24,&br_el_24e); u32 el24_eff=(el_24&~(1u<<24u))|(e24<<24u),crh_24e=2u; int d24=((shi_24==3u||shi_24==4u)&&u1_24)?1:0; u32 r24=v104b_lrh_step((rh_24>>24u)&1u,d24,(u32)(shi_24==0u),crh_24,&crh_24e); u32 rh24_eff=(rh_24&~(1u<<24u))|(r24<<24u); v104b_load_bin_c(&g_p1_o,el24_eff,rh24_eff,24u,&_bin);v104b_sc_t sc_24;u32 b15_24=u0_24^1u;
_TK(p16_r,P1_SUB_CAP_P16_R);u32 bm_24=v104b_bok_p16_r(cs_24,&_bin,b15_24,&sc_24);_P16_PREP_R15(24,b15_24);
for(u32 v16_24=0u;v16_24<2u;v16_24++){if(!((bm_24>>v16_24)&1u))continue;
u32 cs_25=v16_24?_pc1_24:_pc0_24;v104b_ma_t ma_24=v16_24?_pm1_24:_pm0_24;u32 v15_24=b15_24; _MA_SET(24,sc_24,v16_24,ma_24);_SB(w15,24u,v15_24);_SB(w16,24u,v16_24);
/* Fusion 24->25 (lazy el + lazy rh 16A!) */
u32 p234_25=p234_24^v16_24,fk_25=fk_24,shi_25=shi_24,el_25=el_24,rh_25=rh_24,br_el_25=0u,crh_25=2u; _TK(lb_el_prop,P1_SUB_CAP_LB_EL_PROP); u32 e25=v104b_fsub1((el_24>>25u)&1u,u0_24,br_el_24e,&br_el_25); u32 el25_arg=(el_24&~(1u<<25u))|(e25<<25u); int d25=-(int)u0_24+((shi_24==3u||shi_24==4u||shi_24==5u)?-1:((shi_24==6u)?1:0)); u32 r25=v104b_lrh_step((rh_24>>25u)&1u,d25,(u32)(shi_24==0u),crh_24e,&crh_25); u32 rh25_arg=(rh_24&~(1u<<25u))|(r25<<25u);
u32 v15_25=w15_10_24^1u^fk_24; _TK(fuse_b25_bok,P1_SUB_CAP_FUSE_B25_BOK); v104b_load_bin_c(&g_p1_o,el25_arg,rh25_arg,25u,&_bin);v104b_sc_t sc_25; u32 ok_25=v104b_bok_one_r15(cs_25,&_bin,v15_25,1u,&sc_25);
if(shi_24==1u){
if(ok_25){shi_25=1u;}
else{(void)v104b_lrh_step((rh_24>>25u)&1u,u0_24?0:1,0u,crh_24e,&crh_25);shi_25=6u;sc_25.eq_cr^=1u;}
}else{if(!ok_25)continue;}
v104b_ma_t ma_25;u32 cs_26=0u;_AS_R15(sc_25,0u,v15_25,1u,cs_26,ma_25); _MA_SET(25,sc_25,0u,ma_25);_SB(w15,25u,v15_25);_SB(w16,25u,1u); u32 fk_26=fk_25,shi_26=shi_25,el_26=el_25,rh_26=rh_25,br_el_26=br_el_25,crh_26=crh_25,u3_26=u3_24,u1_26=u1_24,w8_26=w8_24,w10_26=w10_24,w15_10_26=w15_10_24; u32 b13_26=b13_24,w16_13_26=w16_13_24,w16_16_26=w16_16_24,u0_26=u0_24,p234_26=p234_25; _OQ(); _TK(lb_el_prop,P1_SUB_CAP_LB_EL_PROP);
u32 br_el_26e=0u,e26=v104b_fsub1((el_26>>26u)&1u,0u,br_el_26,&br_el_26e); u32 el26_eff=(el_26&~(1u<<26u))|(e26<<26u),crh_26e=2u; int d26=(((shi_26==3u||shi_26==4u||shi_26==5u)&&u0_26)||(shi_26==6u&&!u0_26))?1:0; u32 r26=v104b_lrh_step((rh_26>>26u)&1u,d26,(u32)(shi_26==0u),crh_26,&crh_26e); u32 rh26_eff=(rh_26&~(1u<<26u))|(r26<<26u); v104b_load_bin_c(&g_p1_o,el26_eff,rh26_eff,26u,&_bin);v104b_sc_t sc_26; _TK(ex1_r16,P1_SUB_CAP_EX1_R16);u32 v16_26=w16_16_26^p234_26^1u;
if(!v104b_bok_one_r16(cs_26,&_bin,0u,v16_26,&sc_26))continue;
v104b_ma_t ma_26;u32 cs_27=0u;_AS_R16(sc_26,0u,0u,v16_26,cs_27,ma_26); _MA_SET(26,sc_26,0u,ma_26);_SB(w15,26u,0u);_SB(w16,26u,v16_26); u32 fk_27=fk_26,shi_27=shi_26,el_27=el_26,rh_27=rh_26,br_el_27=br_el_26e,crh_27=crh_26e,u3_27=u3_26,u1_27=u1_26,w8_27=w8_26,w10_27=w10_26,w15_10_27=w15_10_26; u32 b13_27=b13_26,w16_13_27=w16_13_26,u0_27=u0_26; _OQ(); u32 el27_eff=el_27,br_el_27e=0u,rh27_eff=rh_27,crh_27e=crh_27;
if(br_el_27){_TK(lb_el_tail,P1_SUB_CAP_LB_EL_TAIL);u32 e27=v104b_fsub1((el_27>>27u)&1u,0u,1u,&br_el_27e);el27_eff=(el_27&~(1u<<27u))|(e27<<27u);}
if(shi_27==0u){if(crh_27!=2u){_TK(lrh1_tail,P1_SUB_CAP_LRH1_TAIL);u32 nb=0u,r27=v104b_lrh1_d0((rh_27>>27u)&1u,2u-crh_27,&nb);rh27_eff=(rh_27&~(1u<<27u))|(r27<<27u);crh_27e=2u-nb;}}
else{int d27=(shi_27==1u)?-1:((shi_27==6u&&!u0_27)?-1:0);u32 r27=v104b_lrh_step((rh_27>>27u)&1u,d27,0u,crh_27,&crh_27e);rh27_eff=(rh_27&~(1u<<27u))|(r27<<27u);}
v104b_load_bin_c(&g_p1_o,el27_eff,rh27_eff,27u,&_bin);v104b_sc_t sc_27; u32 bm_27=0u,b15_27=0u;
if(b13_27){_TK(p15_c,P1_SUB_CAP_P15_C);bm_27=v104b_bok_p15_c(cs_27,&_bin,0u,&sc_27);}
else{_TK(ex1_r15,P1_SUB_CAP_EX1_R15);b15_27=w15_10_27^u0_27^u3_27^1u;bm_27=v104b_bok_one_r15(cs_27,&_bin,b15_27,0u,&sc_27);}
u32 _p27c0=0u,_p27c1=0u;v104b_ma_t _p27m0={0},_p27m1={0};
if(b13_27){if(bm_27==3u){_TK(pair_p15_c,P1_SUB_CAP_PAIR_P15_C);v104b_adv_pair_f15(&sc_27,0u,0u,0u,&_p27c0,&_p27c1,&_p27m0,&_p27m1);}else{if(bm_27&1u){_AS_C(sc_27,0u,0u,0u,0u,_p27c0,_p27m0);}if(bm_27&2u){_AS_C(sc_27,1u,0u,1u,0u,_p27c1,_p27m1);}}}
else{if(bm_27){_AS_R15(sc_27,0u,b15_27,0u,_p27c0,_p27m0);}}
for(u32 _ci27=0u;_ci27<(b13_27?2u:1u);_ci27++){if(!((bm_27>>_ci27)&1u))continue;
u32 cs_28=_ci27?_p27c1:_p27c0;v104b_ma_t ma_27=_ci27?_p27m1:_p27m0;u32 v15_27=b13_27?_ci27:b15_27; _MA_SET(27,sc_27,0u,ma_27);_SB(w15,27u,v15_27);_SB(w16,27u,0u);
/* Fusion 27->28 (lazy el + lazy rh D4B!) */
u32 b16_28=w16_13_27^fk_27,bm28_1=0u,bm28_2=0u,el28_eff=el_27,br_el_28e=0u,c29_1=2u,c29_2=2u;v104b_sc_t sc_28_base;
if(shi_27==1u){
if(br_el_27e){_TK(lb_el_tail,P1_SUB_CAP_LB_EL_TAIL);u32 e28=v104b_fsub1((el_27>>28u)&1u,0u,1u,&br_el_28e);el28_eff=(el_27&~(1u<<28u))|(e28<<28u);}
u32 r28=v104b_lrh_step((rh_27>>28u)&1u,0,0u,crh_27e,&c29_1); u32 rh28_arg=(rh_27&~(1u<<28u))|(r28<<28u); _TK(fuse_b28_bok,P1_SUB_CAP_FUSE_B28_BOK); v104b_load_bin_c(&g_p1_o,el28_eff,rh28_arg,28u,&_bin); bm28_1=v104b_bok_p15_r(cs_28,&_bin,b16_28,&sc_28_base); bm28_2=bm28_1^3u; }
for(u32 _f27=0u;_f27<(shi_27==1u?2u:1u);_f27++){
u32 fk_28=fk_27,el_28=el_27,shi_28=shi_27,rh_28=rh_27,bm_28=0u,br_el_28=br_el_28e,crh_28=c29_1;v104b_sc_t sc_28;
if(shi_27==1u){
bm_28=(_f27==0u)?bm28_1:bm28_2;if(!bm_28)continue; sc_28=sc_28_base;
if(_f27==1u){(void)v104b_lrh_step((rh_27>>28u)&1u,1,0u,crh_27e,&c29_2);crh_28=c29_2;shi_28=2u;sc_28.eq_cr^=1u;}
}else{
_OQ(); u32 el28_e=el_28,rh28_e=rh_28;br_el_28=0u;crh_28=crh_27e;
if(br_el_27e){_TK(lb_el_tail,P1_SUB_CAP_LB_EL_TAIL);u32 e28=v104b_fsub1((el_28>>28u)&1u,0u,1u,&br_el_28);el28_e=(el_28&~(1u<<28u))|(e28<<28u);}
if(shi_28==0u){if(crh_27e!=2u){_TK(lrh1_tail,P1_SUB_CAP_LRH1_TAIL);u32 nb=0u,r28=v104b_lrh1_d0((rh_28>>28u)&1u,2u-crh_27e,&nb);rh28_e=(rh_28&~(1u<<28u))|(r28<<28u);crh_28=2u-nb;}}
else{int d28=(shi_28==2u)?1:0;u32 r28=v104b_lrh_step((rh_28>>28u)&1u,d28,0u,crh_27e,&crh_28);rh28_e=(rh_28&~(1u<<28u))|(r28<<28u);}
v104b_load_bin_c(&g_p1_o,el28_e,rh28_e,28u,&_bin); _TK(p15_r,P1_SUB_CAP_P15_R);bm_28=v104b_bok_p15_r(cs_28,&_bin,b16_28,&sc_28); }
_P15_PREP_R16(28,b16_28);
for(u32 v15_28=0u;v15_28<2u;v15_28++){if(!((bm_28>>v15_28)&1u))continue;
u32 cs_29=v15_28?_p15c1_28:_p15c0_28;v104b_ma_t ma_28=v15_28?_p15m1_28:_p15m0_28;u32 v16_28=b16_28; _MA_SET(28,sc_28,0u,ma_28);_SB(w15,28u,v15_28);_SB(w16,28u,v16_28); u32 fk_29=fk_28,shi_29=shi_28,el_29=el_28,rh_29=rh_28,br_el_29=br_el_28,crh_29=crh_28,u3_29=u3_27,u1_29=u1_27,w8_29=w8_27,w10_29=w10_27,w15_10_29=w15_10_27,u0_29=u0_27,w27_29=v15_27; _OQ(); u32 el29_e=el_29,br_el_29e=0u,rh29_e=rh_29,crh_29e=crh_29;
if(br_el_29){_TK(lb_el_tail,P1_SUB_CAP_LB_EL_TAIL);u32 e29=v104b_fsub1((el_29>>29u)&1u,0u,1u,&br_el_29e);el29_e=(el_29&~(1u<<29u))|(e29<<29u);}
if(crh_29!=2u){if(shi_29==0u){_TK(lrh1_tail,P1_SUB_CAP_LRH1_TAIL);u32 nb=0u,r29=v104b_lrh1_d0((rh_29>>29u)&1u,2u-crh_29,&nb);rh29_e=(rh_29&~(1u<<29u))|(r29<<29u);crh_29e=2u-nb;}else{_TK(lrh2_tail,P1_SUB_CAP_LRH2_TAIL);u32 c0=0u,c1=0u,nc0=0u,nc1=0u;v104b_lrh_dec(crh_29,&c0,&c1);u32 r29=v104b_lrh2_d0((rh_29>>29u)&1u,c0,c1,&nc0,&nc1);rh29_e=(rh_29&~(1u<<29u))|(r29<<29u);crh_29e=v104b_lrh_enc(nc0,nc1);}}
v104b_load_bin_c(&g_p1_o,el29_e,rh29_e,29u,&_bin);v104b_sc_t sc_29; _TK(ex1_rr,P1_SUB_CAP_EX1_RR);u32 v15_29=w15_10_29,v16_29=w8_29^u1_29^1u;
if(!v104b_bok_one_rr(cs_29,&_bin,v15_29,v16_29,&sc_29))continue;
v104b_ma_t ma_29;u32 cs_30=0u;_AS_RR(sc_29,v15_29,v16_29,cs_30,ma_29); _MA_SET(29,sc_29,0u,ma_29);_SB(w15,29u,v15_29);_SB(w16,29u,v16_29); u32 fk_30=fk_29,shi_30=shi_29,el_30=el_29,rh_30=rh_29,br_el_30=br_el_29e,crh_30=crh_29e,u3_30=u3_29,w10_30=w10_29,w15_10_30=w15_10_29,u0_30=u0_29,w27_30=w27_29; _OQ(); u32 el30_e=el_30,br_el_30e=0u,rh30_e=rh_30,crh_30e=crh_30;
if(br_el_30){_TK(lb_el_tail,P1_SUB_CAP_LB_EL_TAIL);u32 e30=v104b_fsub1((el_30>>30u)&1u,0u,1u,&br_el_30e);el30_e=(el_30&~(1u<<30u))|(e30<<30u);}
if(crh_30!=2u){if(shi_30==0u){_TK(lrh1_tail,P1_SUB_CAP_LRH1_TAIL);u32 nb=0u,r30=v104b_lrh1_d0((rh_30>>30u)&1u,2u-crh_30,&nb);rh30_e=(rh_30&~(1u<<30u))|(r30<<30u);crh_30e=2u-nb;}else{_TK(lrh2_tail,P1_SUB_CAP_LRH2_TAIL);u32 c0=0u,c1=0u,nc0=0u,nc1=0u;v104b_lrh_dec(crh_30,&c0,&c1);u32 r30=v104b_lrh2_d0((rh_30>>30u)&1u,c0,c1,&nc0,&nc1);rh30_e=(rh_30&~(1u<<30u))|(r30<<30u);crh_30e=v104b_lrh_enc(nc0,nc1);}}
v104b_load_bin_c(&g_p1_o,el30_e,rh30_e,30u,&_bin);v104b_sc_t sc_30;u32 b15_30=fk_30^1u; _TK(p16_r,P1_SUB_CAP_P16_R);u32 bm_30=v104b_bok_p16_r(cs_30,&_bin,b15_30,&sc_30);_P16_PREP_R15(30,b15_30);
for(u32 v16_30=0u;v16_30<2u;v16_30++){if(!((bm_30>>v16_30)&1u))continue;
u32 cs_31=v16_30?_pc1_30:_pc0_30;v104b_ma_t ma_30=v16_30?_pm1_30:_pm0_30;u32 v15_30=b15_30; _MA_SET(30,sc_30,v16_30,ma_30);_SB(w15,30u,v15_30);_SB(w16,30u,v16_30); u32 fk_31=fk_30,shi_31=shi_30,el_31=el_30,rh_31=rh_30,br_el_31=br_el_30e,crh_31=crh_30e,u3_31=u3_30,w10_31=w10_30,w15_10_31=w15_10_30,u0_31=u0_30,w27_31=w27_30; _OQ(); u32 el31_e=el_31,br_el_31e=0u,rh31_e=rh_31,crh_31e=crh_31;
if(br_el_31){_TK(lb_el_tail,P1_SUB_CAP_LB_EL_TAIL);u32 e31=v104b_fsub1((el_31>>31u)&1u,0u,1u,&br_el_31e);el31_e=(el_31&~(1u<<31u))|(e31<<31u);}
if(crh_31!=2u){if(shi_31==0u){_TK(lrh1_tail,P1_SUB_CAP_LRH1_TAIL);u32 nb=0u,r31=v104b_lrh1_d0((rh_31>>31u)&1u,2u-crh_31,&nb);rh31_e=(rh_31&~(1u<<31u))|(r31<<31u);crh_31e=2u-nb;}else{_TK(lrh2_tail,P1_SUB_CAP_LRH2_TAIL);u32 c0=0u,c1=0u,nc0=0u,nc1=0u;v104b_lrh_dec(crh_31,&c0,&c1);u32 r31=v104b_lrh2_d0((rh_31>>31u)&1u,c0,c1,&nc0,&nc1);rh31_e=(rh_31&~(1u<<31u))|(r31<<31u);crh_31e=v104b_lrh_enc(nc0,nc1);}}
(void)br_el_31e;(void)crh_31e; v104b_load_bin_c(&g_p1_o,el31_e,rh31_e,31u,&_bin); _TK(b31_rr,P1_SUB_CAP_B31_RR);u32 v15_31=w15_10_31^w27_31,v16_31=w10_31^u0_31; u32 aL_31=0u,aR_31=0u,eL_31=0u,eR_31=0u;v104b_ma_t ma_31={0};
if(!v104b_bok_b31_rr(cs_31,&_bin,cALf31,cARf31,bA7Lf31,bA7Rf31,ar9xal9_31,v15_31,v16_31,&aL_31,&aR_31,&eL_31,&eR_31,&ma_31))continue;
if(g_oeq_stop)continue;
_TK(eq17_raw,P1_SUB_CAP_EQ17_RAW); u32 nw15=(w15&0x7FFFFFFFu)|(v15_31<<31u),nw16=(w16&0x7FFFFFFFu)|(v16_31<<31u); u32 w15_10=((nw15>>25u)&1u)^1u^fk_31;
if((((nw15>>27u)&1u)^w15_10)!=((nw15>>31u)&1u))continue;
u32 u0v=((nw15>>24u)&1u)^1u,u1v=((nw15>>22u)&1u)^1u,w15_12=((nw15>>23u)&1u)^1u^fk_31;
if((w15_12^((nw15>>21u)&1u)^u1v^fk_31^1u)!=u0v)continue;
if((w15_12^fk_31)==0u){u32 gb=(((nw15>>17u)&1u)^w15_10)^u0v^u3_31^fk_31;if(((nw15>>27u)&1u)!=gb)continue;}
if(((nw15>>4u)&1u)!=fk_31)continue;
if(((((nw16>>0u)^(nw16>>4u))&1u)^fk_31)!=u3_31)continue;
g_f_eq=1u;v102_oeq_tick(); u32 _AL8=(ma_AL8&0x7FFFFFFFu)|(aL_31<<31u),_AR8=(ma_AR8&0x7FFFFFFFu)|(aR_31<<31u); u32 _EL12=(ma_EL12&0x7FFFFFFFu)|(eL_31<<31u),_ER12=(ma_ER12&0x7FFFFFFFu)|(eR_31<<31u); u32 _EL11b=(ma_EL11b&0x7FFFFFFFu)|(ma_31.ebL<<31u),_ER11b=(ma_ER11b&0x7FFFFFFFu)|(ma_31.ebR<<31u); u32 _EL11=(ma_EL11&0x7FFFFFFFu)|(ma_31.el11<<31u),_ER11=(ma_ER11&0x7FFFFFFFu)|(ma_31.er11<<31u);
u32 _mjL=(ma_mjL&0x7FFFFFFFu)|(ma_31.mL<<31u),_mjR=(ma_mjR&0x7FFFFFFFu)|(ma_31.mR<<31u),_chL=(ma_chL&0x7FFFFFFFu)|(ma_31.cL<<31u);
v10_eval_dc5(nw15,nw16,fk_31,u0v,u1v,u3_31,shi_31,_AL8,_AR8,_EL12,_ER12,_EL11b,_ER11b,_EL11,_ER11,_mjL,_mjR,_chL);
if(!g_p1_dfs_go)goto v104c_exit;
}}}}}}}}}}}}}}}}
if(g_p1_dfs_go&&!g_oq_stop&&!g_oeq_stop){if(g_f_h18==0u&&g_f_bsk==0u){u32 ek=0u;_TK(ps_sa10_ins,P1_SUB_CAP_PS_SA10_INS);if(v104b_sr2_ins_ev(&g_sa10,cs_10,&ek)){_TK(ps_sa10c_ins,P1_SUB_CAP_PS_SA10C_INS);v104b_sr2_push(&g_sa10c,ek);}}
else if(g_f_eq==0u){u32 msk10=v104b_oh16(mb10),ecs=0u;u16 em=0u;if(f10>=0){(void)v104b_csr4_10_ins(&g_sb10,tag10,msk10,f10,&ecs,&em);}else if(f10c>=0){v104b_csr6_10_upd(&g_sb10c,msk10,f10c);}else if(v104b_csr4_10_ins(&g_sb10,tag10,msk10,-1,&ecs,&em)){v104b_csr6_10_push(&g_sb10c,ecs,em);}}}
if(!g_p1_dfs_go)goto v104c_exit;
g_f_h18|=p10_h18;g_f_bsk|=p10_bsk;g_f_eq|=p10_eq; }}}}
if(g_p1_dfs_go&&!g_oq_stop&&!g_oeq_stop){if(g_f_h18==0u&&g_f_bsk==0u){_TK(ps_sa6_ins,P1_SUB_CAP_PS_SA6_INS);v104b_sr4_ins(&g_sa6,cs_6);}
else if(g_f_eq==0u){u32 msk6=v104b_oh4(mb5),ecs=0u;u8 em=0u;if(f6>=0){(void)v104b_csr3_ins(&g_sb6,tag6,msk6,f6,&ecs,&em);}else if(f6c>=0){v104b_csr4_6_upd(&g_sb6c,msk6,f6c);}else if(v104b_csr3_ins(&g_sb6,tag6,msk6,-1,&ecs,&em)){v104b_csr4_6_push(&g_sb6c,ecs,em);}}}
if(!g_p1_dfs_go)goto v104c_exit;
g_f_h18|=p6_h18;g_f_bsk|=p6_bsk;g_f_eq|=p6_eq; }
if(g_p1_dfs_go&&!g_oq_stop&&!g_oeq_stop){u32 is_a5=(u32)(g_f_h18==0u&&g_f_bsk==0u),is_b5=(u32)(!is_a5&&g_f_eq==0u);
if(is_a5||is_b5){u32 msk5=v104b_oh4(mb5),ecs=0u;u8 em=0u,ea=0u;if(f5>=0){(void)v104b_csr4a_ins(&g_sh5,cs_5,msk5,is_a5,f5,&ecs,&em,&ea);}else if(f5c>=0){v104b_csr6a_upd(&g_sh5c,msk5,is_a5,f5c);}else if(v104b_csr4a_ins(&g_sh5,cs_5,msk5,is_a5,-1,&ecs,&em,&ea)){v104b_csr6a_push(&g_sh5c,ecs,em,ea);}}}
if(!g_p1_dfs_go)goto v104c_exit;
g_f_h18|=p5_h18;g_f_bsk|=p5_bsk;g_f_eq|=p5_eq; }}}}}}
#undef _P15_PREP_R16
#undef _P16_PREP_C
#undef _P16_PREP_R15
#undef _Q_PICK
#undef _Q_PREP
#undef _AS_RR
#undef _AS_R16
#undef _AS_R15
#undef _AS_C
#undef _MA_SET
#undef _SB
#undef _OQ
#undef _TK
v104c_exit:
return; }

#define P1_SUB_STOP() (!g_p1_dfs_go||g_p1_win_done)
LOCAL_NOINLINE void phase1_run_subwindow(void){
g_p1_dfs_go=1u;
#define _P1RR(N) g_p1_rlo_##N=1ULL;g_p1_rhi_##N=1ULL;g_p1_hc_##N=0u;
_P1RR(q_b0)_P1RR(q)_P1RR(p15_c)_P1RR(p15_r)_P1RR(p16_c)_P1RR(p16_r)_P1RR(ex1_r15)_P1RR(ex1_r16)
_P1RR(ex1_rr)_P1RR(b31_rr)_P1RR(fuse_b15_bok)_P1RR(fuse_b16_bok)_P1RR(fuse_b23_bok)_P1RR(fuse_b25_bok)_P1RR(fuse_b28_bok)_P1RR(adv0_b)
_P1RR(adv0_15)_P1RR(adv0_16)_P1RR(adv0_1516)_P1RR(advc_b)_P1RR(advc_15)_P1RR(advc_16)_P1RR(advc_1516)_P1RR(advr15_b)
_P1RR(advr15_16)_P1RR(advr16_b)_P1RR(advr16_15)_P1RR(advrr_b)_P1RR(pair_q01)_P1RR(pair_q23)_P1RR(pair_p15_c)_P1RR(pair_p15_r16)
_P1RR(pair_p16_c)_P1RR(pair_p16_r15)_P1RR(quad_q)_P1RR(ps_sh5_cmp)_P1RR(ps_sh5_mchk)_P1RR(ps_sh5_upda)_P1RR(ps_sh5_updb)_P1RR(ps_sh5_ins)
_P1RR(ps_sh5c_ins)_P1RR(ps_sa6_cmp)_P1RR(ps_sa6_ins)_P1RR(ps_sb6_cmp)_P1RR(ps_sb6_mchk)_P1RR(ps_sb6_updb)_P1RR(ps_sb6_ins)_P1RR(ps_sb6c_ins)
_P1RR(ps_sa10_cmp)_P1RR(ps_sa10_ins)_P1RR(ps_sa10c_ins)_P1RR(ps_sb10_cmp)_P1RR(ps_sb10_mchk)_P1RR(ps_sb10_updb)_P1RR(ps_sb10_ins)_P1RR(ps_sb10c_ins)
_P1RR(b4)_P1RR(b4_f1)_P1RR(lb_el_b19)_P1RR(lb_el_sub)_P1RR(lb_el_prop)_P1RR(lb_el_tail)_P1RR(lrh1_d0)_P1RR(lrh1_sub)
_P1RR(lrh1_tail)_P1RR(lrh2_d0)_P1RR(lrh2_dpm)_P1RR(lrh2_sub)_P1RR(lrh2_tail)_P1RR(eq17_raw)_P1RR(eq17)_P1RR(d3_b0_pair)
_P1RR(d3_b0_m0)_P1RR(d3_b0_m1)_P1RR(d3_b2_pair)_P1RR(d3_b2_m0)_P1RR(d3_b2_m1)_P1RR(d3_cu)_P1RR(d3_fu)_P1RR(s2)
_P1RR(s3)_P1RR(s4)
#undef _P1RR
turboshake128_block_1344(); r42_krey64f_init(&g_v10_krey,(u32)g_ts_0,(u32)(g_ts_0>>32u),(u32)g_ts_1,(u32)(g_ts_1>>32u),(u32)g_ts_2,(u32)(g_ts_2>>32u),(u32)g_ts_3,(u32)(g_ts_3>>32u));
for(u64 _oi=0ULL;_oi<(P1_SUB_BLKS*10ULL)/4ULL;_oi++){
if(P1_SUB_STOP())break;
r42_u64 _r0,_r1;r42_krey64f_draw_120(&g_v10_krey,&_r0,&_r1); r42_unpack_120_cfg4_p0(_r0,_r1,&g_in_A17,&g_in_db,&g_in_gb,&g_in_hb,&g_in_ER15,&g_in_AL15); r42_dc1_c2w_hoist_t _h;bool_eval_outer_r42_c2w_hoist(g_in_A17,g_in_db,g_in_gb,g_in_hb,g_in_ER15,g_in_AL15,&_h);
for(u32 _k4=0u;_k4<4u;_k4++){
if(_k4==0u){g_p1_o=_h.o;g_v10_st=_h.s;}
else{bool_eval_outer_r42_c2w_step(&_h,_k4&1u,(_k4>>1u)&1u,&g_p1_o,&g_v10_st);}
g_p1_b01=0u;v104c_run_outer(P1_CS_INIT_V3);if(P1_SUB_STOP())break;
}
}
}
LOCAL_NOINLINE u32 phase1_run_window(void){g_p1_n_f14=0ULL;g_p1_win_done=0u;g_ncores=0u;g_v7_nsib=0u;g_v7_has_d7_0=0u;g_v9_win_ci=0xFFFFFFFFu;g_win_rch_hi=g_win_rch_lo=g_win_n_eq13_try_hi=g_win_n_eq13_try_lo=g_win_n_eq13_hi=g_win_n_eq13_lo=g_win_f13_it_hi=g_win_f13_it_lo=g_win_f13_vis_hi=g_win_f13_vis_lo=g_win_f12_it_hi=g_win_f12_it_lo=g_win_f12_vis=g_win_n_eq12=g_win_n_r11=g_win_n_r10=g_win_n_s3=g_win_n_r8=g_win_n_f7=0ULL;for(u64 sub=0ULL;sub<P1_N_SUB;sub++){if(g_p1_n_f14>=P1_CAP_F14||g_p1_win_done)break;phase1_run_subwindow();}return g_p1_win_done;}

/* Pure-integer u64 AS-KTC (C_max=12, T=96) + POOL64(s=4) + WT_U8(76) + PADE_INT + dyadic lexp=7/4! */
LOCAL_NOINLINE void v103_copy_sib(r42_v7_sib_t*d,const r42_v7_sib_t*s){
volatile u32 _z=0u; d->C7B=s->C7B^_z;d->C6B=s->C6B;d->CGIV=s->CGIV;d->M54X=s->M54X;d->CH54B=s->CH54B;d->CH54X=s->CH54X; d->S6_0=s->S6_0;d->S6_1=s->S6_1;d->S6_2=s->S6_2;d->S6_3=s->S6_3;d->S6_4=s->S6_4;d->S6_5=s->S6_5;d->S6_6=s->S6_6;d->S6_7=s->S6_7; d->WL_6=s->WL_6;d->WL_7=s->WL_7;d->WL_8=s->WL_8;d->WL_9=s->WL_9;d->WL_10=s->WL_10;d->WL_11=s->WL_11;d->WL_12=s->WL_12;d->WL_13=s->WL_13;d->WL_14=s->WL_14;d->WL_15=s->WL_15;d->W16=s->W16;
d->WR_8=s->WR_8;d->WR_9=s->WR_9;d->WR_10=s->WR_10; d->L17_0=s->L17_0;d->L17_1=s->L17_1;d->L17_2=s->L17_2;d->L17_3=s->L17_3;d->L17_4=s->L17_4;d->L17_5=s->L17_5;d->L17_6=s->L17_6;d->L17_7=s->L17_7; d->B01=s->B01;d->D13_ID=s->D13_ID;d->D7=s->D7;d->D6=s->D6;d->SH=s->SH;d->D12=s->D12;d->W17_REF=s->W17_REF;d->CI=s->CI;
for(u32 i=0u;i<18u;i++)d->F6_AM[i]=s->F6_AM[i]^_z;
d->Z_SIB=s->Z_SIB;
for(u32 i=0u;i<9u;i++){d->F6_NA[i]=(u8)(s->F6_NA[i]^_z);d->F6_AR[i]=(u8)(s->F6_AR[i]^_z);}
d->SI=s->SI; }
LOCAL_NOINLINE void v103_set_pool_slot(u32 idx,const r42_v7_sib_t*sb){
#define _PS0L(I) if(idx==(0u+I##u)){v103_copy_sib(&g_pool_s0.lo.s##I,sb);return;}
#define _PS0H(I) if(idx==(8u+I##u)){v103_copy_sib(&g_pool_s0.hi.s##I,sb);return;}
#define _PS1L(I) if(idx==(16u+I##u)){v103_copy_sib(&g_pool_s1.lo.s##I,sb);return;}
#define _PS1H(I) if(idx==(24u+I##u)){v103_copy_sib(&g_pool_s1.hi.s##I,sb);return;}
#define _PS2L(I) if(idx==(32u+I##u)){v103_copy_sib(&g_pool_s2.lo.s##I,sb);return;}
#define _PS2H(I) if(idx==(40u+I##u)){v103_copy_sib(&g_pool_s2.hi.s##I,sb);return;}
#define _PS3L(I) if(idx==(48u+I##u)){v103_copy_sib(&g_pool_s3.lo.s##I,sb);return;}
#define _PS3H(I) if(idx==(56u+I##u)){v103_copy_sib(&g_pool_s3.hi.s##I,sb);return;}
#define _P8(M) M(0)M(1)M(2)M(3)M(4)M(5)M(6)M(7)
_P8(_PS0L)_P8(_PS0H)_P8(_PS1L)_P8(_PS1H)_P8(_PS2L)_P8(_PS2H)_P8(_PS3L)_P8(_PS3H)
#undef _PS0L
#undef _PS0H
#undef _PS1L
#undef _PS1H
#undef _PS2L
#undef _PS2H
#undef _PS3L
#undef _PS3H
#undef _P8
}
ALWAYS_INLINE u64 v103_isqrt64(u64 n){
u64 x=0ULL,bit=1ULL<<62u;
while(bit>n)bit>>=2u;
while(bit!=0ULL){if(n>=x+bit){n-=x+bit;x=(x>>1u)+bit;}else{x>>=1u;}bit>>=2u;}
return x; }
ALWAYS_INLINE u64 v103_pade_log1p_q24(u64 y){
const u64 S6=6ULL<<24u;
if(y>(12ULL<<24u))y=12ULL<<24u;
return (y*(S6+y))/(S6+(y<<2u)); }
LOCAL_NOINLINE void v103_div192_64(u64 w2,u64 w1,u64 w0,u64 d,u64*qhi_o,u64*qlo_o){
u64 rem=w2%d,qhi=0ULL,qlo=0ULL;
for(u32 i=0u;i<64u;i++){
u64 carry=rem>>63u;rem=(rem<<1u)|(w1>>63u);w1<<=1u;qhi<<=1u;
if(carry||rem>=d){rem-=d;qhi|=1ULL;}
}
for(u32 i=0u;i<64u;i++){
u64 carry=rem>>63u;rem=(rem<<1u)|(w0>>63u);w0<<=1u;qlo<<=1u;
if(carry||rem>=d){rem-=d;qlo|=1ULL;}
}
*qhi_o=qhi;*qlo_o=qlo; }
LOCAL_NOINLINE void v103_cand_insert_v7(void){
if(g_v7_nsib==0u)return;
for(u32 i=1u;i<g_v7_nsib;i++){
r42_v7_sib_t tmp;v103_copy_sib(&tmp,&g_v7_sib[i]);u32 j=i;
while(j>0u&&g_v7_sib[j-1u].Z_SIB<tmp.Z_SIB){v103_copy_sib(&g_v7_sib[j],&g_v7_sib[j-1u]);j--;}
v103_copy_sib(&g_v7_sib[j],&tmp);
}
u64 tz=g_v7_sib[0].Z_SIB;
u32 nc=g_as_ncand,pos=0u;
while(pos<nc&&(g_cand_meta[pos].top_z>tz||(g_cand_meta[pos].top_z==tz&&g_cand_meta[pos].nsib>=g_v7_nsib)))pos++;
if(pos>=R42_MAX_CORES)return;
u32 ins_off=(pos<nc)?g_cand_meta[pos].off:((nc>0u)?(g_cand_meta[nc-1u].off+g_cand_meta[nc-1u].nsib):0u);
if(ins_off>=R42_CAND_SIB_CAP)return;
u32 add_n=g_v7_nsib;
if(ins_off+add_n>R42_CAND_SIB_CAP)add_n=R42_CAND_SIB_CAP-ins_off;
u32 old_tot=(nc>0u)?(g_cand_meta[nc-1u].off+g_cand_meta[nc-1u].nsib):0u;
u32 tail_n=(old_tot>ins_off)?(old_tot-ins_off):0u; u32 keep_tail=(ins_off+add_n<R42_CAND_SIB_CAP)?(R42_CAND_SIB_CAP-ins_off-add_n):0u;
if(tail_n>keep_tail)tail_n=keep_tail;
for(u32 k=tail_n;k>0u;k--)v103_copy_sib(&g_cand_sib[ins_off+add_n+k-1u],&g_cand_sib[ins_off+k-1u]);
for(u32 k=0u;k<add_n;k++)v103_copy_sib(&g_cand_sib[ins_off+k],&g_v7_sib[k]);
u32 new_nc=(nc<R42_MAX_CORES)?(nc+1u):R42_MAX_CORES;
for(u32 i=new_nc-1u;i>pos;i--){
g_cand_meta[i]=g_cand_meta[i-1u];
g_cand_meta[i].off+=add_n;
}
g_cand_meta[pos].off=ins_off;g_cand_meta[pos].nsib=add_n;g_cand_meta[pos].top_z=tz;
u32 final_nc=0u;
for(u32 i=0u;i<new_nc;i++){
if(g_cand_meta[i].off>=R42_CAND_SIB_CAP)break;
if(g_cand_meta[i].off+g_cand_meta[i].nsib>R42_CAND_SIB_CAP)g_cand_meta[i].nsib=R42_CAND_SIB_CAP-g_cand_meta[i].off;
if(g_cand_meta[i].nsib==0u)break;
final_nc=i+1u; }
g_as_ncand=final_nc; }
LOCAL_NOINLINE u64 v103_wf_pack_pool64(u32 rem_chunks,u32 do_commit,u32*best_nb_o,u32*best_bi_o){
u32 nc=g_as_ncand;if(nc==0u){*best_nb_o=0u;*best_bi_o=0u;return 0ULL;}
u32 tot_mm=0u;for(u32 i=0u;i<nc;i++)tot_mm+=g_cand_meta[i].nsib;
u32 max_cap=(tot_mm<R42_POOL_MAX)?tot_mm:R42_POOL_MAX; u32 ref_nb=(max_cap<32u)?max_cap:32u;if(ref_nb<4u)ref_nb=4u; u32 ref_bi=(ref_nb-1u)>>2u;if(ref_bi>15u)ref_bi=15u;
u64 ks_ref=R42_P2_KSCALE_Q24[ref_bi];
u32 tk[12],btk[12];u64 zsum[12];
for(u32 i=0u;i<12u;i++){tk[i]=0u;btk[i]=0u;zsum[i]=0ULL;}
u64 best_obj=0ULL;u32 best_nb=4u,best_bi=0u,bi=0u;
for(u32 s=1u;s<=max_cap;s++){
u32 bj=0u,found=0u;u64 best_mg=0ULL;
for(u32 i=0u;i<nc;i++){
if(tk[i]<g_cand_meta[i].nsib){
u64 dz=g_cand_sib[g_cand_meta[i].off+tk[i]].Z_SIB;
u64 zmid=(zsum[i]+(dz>>1u))>>24u; u64 ymid=(((u64)rem_chunks*zmid)*ks_ref)>>20u; u64 den=(1ULL<<24u)+ymid; u64 mg=((dz>>18u)<<24u)/den;
if(!found||mg>best_mg){best_mg=mg;bj=i;found=1u;}
}
}
if(!found)break;
zsum[bj]+=g_cand_sib[g_cand_meta[bj].off+tk[bj]].Z_SIB;tk[bj]++;
while(bi<16u){
u32 nb=(bi+1u)*4u;
if(s<nb&&s<max_cap)break;
u64 ks=R42_P2_KSCALE_Q24[bi],obj=0ULL;
for(u32 i=0u;i<nc;i++){
if(tk[i]>0u){
u64 zs=zsum[i]>>24u; u64 y=(((u64)rem_chunks*zs)*ks)>>20u; obj+=v103_pade_log1p_q24(y); }
}
if(obj>=best_obj){best_obj=obj;best_nb=nb;best_bi=bi;for(u32 i=0u;i<nc;i++)btk[i]=tk[i];}
bi++;
if(nb>=tot_mm)break;
}
}
if(do_commit){
u32 out_i=0u;
for(u32 i=0u;i<nc;i++){
for(u32 j=0u;j<btk[i]&&out_i<R42_POOL_MAX;j++){
v103_set_pool_slot(out_i,&g_cand_sib[g_cand_meta[i].off+j]);out_i++;
}
}
g_pool_nb=out_i;g_pool_bi=best_bi; }
*best_nb_o=best_nb;*best_bi_o=best_bi; return best_obj; }
LOCAL_NOINLINE u32 phase1_collect_routeB_cores(void){
g_as_ncand=0u;g_pool_nb=0u;g_pool_bi=0u;g_as_t_stop=R42_AS_CHUNKS;
for(u32 t=1u;t<R42_AS_CHUNKS;t++){
u32 _ins_c=0u;
for(u64 w=0ULL;w<R42_P1_PW_CHUNK;w++){
(void)phase1_run_window();
if(g_ncores>0u&&g_v7_nsib>0u&&_ins_c<64u){_ins_c++;v103_cand_insert_v7();}
}
if(g_as_ncand==0u)continue;
u32 rem=R42_AS_CHUNKS-t,nb=0u,bi=0u;
u64 cur_q24=v103_wf_pack_pool64(rem,0u,&nb,&bi);
u64 thr_q24=0ULL;
if(t<R42_AS_CHUNKS-1u){
u64 a=(u64)rem*(u64)rem*(u64)rem; u64 s1=v103_isqrt64(a<<40u); u64 s2=v103_isqrt64(s1<<28u); u64 r74=(u64)rem*s2; thr_q24=(R42_AS_THR0_R96*(r74>>8u))>>24u; }
if(cur_q24>=thr_q24){
(void)v103_wf_pack_pool64(rem,1u,&nb,&bi);
g_as_t_stop=t; return 1u; }
}
return 0u; }

/* Phase 2 confirm (exact ds0/ds1 for all 76 nv=16 & nv=8 cosets!) & straight-line 10STG_UNC_LAZY m22 DC-8! */
ALWAYS_INLINE u32 bool_ctz64(u64 x){u64 lb=x&(0ULL-x);u32 r=0u;if((lb&0xFFFFFFFF00000000ULL)!=0ULL)r|=32u;if((lb&0xFFFF0000FFFF0000ULL)!=0ULL)r|=16u;if((lb&0xFF00FF00FF00FF00ULL)!=0ULL)r|=8u;if((lb&0xF0F0F0F0F0F0F0F0ULL)!=0ULL)r|=4u;if((lb&0xCCCCCCCCCCCCCCCCULL)!=0ULL)r|=2u;if((lb&0xAAAAAAAAAAAAAAAAULL)!=0ULL)r|=1u;return r;}
LOCAL_NOINLINE u32 confirm_full_r42(blk16_t b0,state8_t cv1,blk16_t ml,u32 w16_core){
if(g_macro_n_w16>=R42_CAP_W16_MACRO)return 0u;
g_macro_n_w16++; u32 s6_0=g_c_S6_0,s6_1=g_c_S6_1,s6_2=g_c_S6_2,s6_3=g_c_S6_3; u32 s6_4=g_c_S6_4,s6_5=g_c_S6_5,s6_6=g_c_S6_6,s6_7=g_c_S6_7; u32 a9=s6_0,a8=s6_1,a7=s6_2,a6=s6_3; u32 a5=s6_4-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=s6_5-a8+S0(a7)+MAJ(a7,a6,a5); u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7];
#define _RB(rk,kval,tgt) do{u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=(tgt)-t2,wr=t1-sh-S1(se)-CH(se,sf,sg)-(kval);ml.w[(rk)]=wr;sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));}while(0)
_RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
blk16_t mr;mr.w[0]=ml.w[0];mr.w[1]=ml.w[1];mr.w[2]=ml.w[2];mr.w[3]=ml.w[3];mr.w[4]=ml.w[4];mr.w[5]=ml.w[5]; u32 d_w6=s6_7+CH(s6_4,s6_5,s6_6)-sh-CH(s6_4,s6_5,sg),d_w7=s6_6-sg; u32 w6p=g_c_WL_6+d_w6,w7p=g_c_WL_7+d_w7; u32 _bi_c=g_c_B01,_fm_c=(_bi_c>>4u)&1u; u32 d15_c=(_fm_c?g_pp_d15_b1:g_pp_d15_b0)+(((_bi_c>>3u)&1u)<<25u)+(((_bi_c>>2u)&1u)<<23u)+(((_bi_c>>1u)&1u)<<21u)+((_bi_c&1u)<<19u); u32 d7_c=g_c_D7,sh_c=g_c_SH,d6_c=g_c_D6;
if((d7_c==4u&&(w7p&4u)!=0u)||(d7_c==0xFFFFFFFCu&&(w7p&4u)!=4u))return 0u;
if(ds0_add(w7p,d7_c)!=sh_c)return 0u;
if(ds0_add(w6p,d6_c)!=R42_NEG_DW14)return 0u;
ml.w[6]=w6p;mr.w[6]=w6p+d6_c;ml.w[7]=w7p;mr.w[7]=w7p+d7_c; ml.w[8]=g_c_WL_8;mr.w[8]=g_c_WR_8;ml.w[9]=g_c_WL_9;mr.w[9]=g_c_WR_9;ml.w[10]=g_c_WL_10;mr.w[10]=g_c_WR_10; u32 dw11_k=B31_DK-ds1_add(w16_core,R42_DW16); ml.w[11]=g_c_WL_11;mr.w[11]=ml.w[11]+dw11_k;ml.w[12]=g_c_WL_12;mr.w[12]=ml.w[12]+g_c_D12; u32 d13_id=g_c_D13_ID,d13_v=(d13_id==0u)?g_pp_d13_0:((d13_id==1u)?g_pp_d13_1:((d13_id==2u)?g_pp_d13_2:g_pp_d13_3));
ml.w[13]=g_c_WL_13;mr.w[13]=ml.w[13]+d13_v;ml.w[14]=g_c_WL_14;mr.w[14]=ml.w[14]+R42_DW14;ml.w[15]=g_c_WL_15;mr.w[15]=ml.w[15]+d15_c; u32 w17=s1(ml.w[15])+ml.w[10]+s0(ml.w[2])+ml.w[1];
if(ds0_add(w17,R42_DW17)!=(0u-R42_DW16)||ds1_add(w17,R42_DW17)!=(0u-g_c_D12))return 0u;
u32 dw17_a=w17-g_c_W17_REF,a17_v=g_c_L17_0+dw17_a,e17_v=g_c_L17_4+dw17_a; u32 t1_18v=g_c_L17_7+S1(e17_v)+CH(e17_v,g_c_L17_5,g_c_L17_6)+SHA256_K_18,t2_18v=S0(a17_v)+MAJ(a17_v,g_c_L17_1,g_c_L17_2); u32 ca_v=t1_18v+t2_18v,ce_v=g_c_L17_3+t1_18v;
if((a17_v&CORE_XA)!=RING_APM||(e17_v&CORE_M_E20)!=CORE_E1_20)return 0u;
u32 w18=s1(w16_core)+ml.w[11]+s0(ml.w[3])+ml.w[2];
if(ds0_add(w18,B31_DK)!=(0u-R42_DW17)||ds1_add(w18,B31_DK)!=(0u-d13_v))return 0u;
if(((ca_v+w18)&CORE_XA)!=RING_APM||((ce_v+w18)&CORE_ME4_2Q)!=CORE_VE4_2Q)return 0u;
if(g_macro_n_g1>=R42_CAP_G1_MACRO)return 0u;
g_macro_n_g1++; state8_t hl=compress42_reg(cv1,ml);state8_t hr=compress42_reg(cv1,mr); u32 diff=(hl.w[0]^hr.w[0])|(hl.w[1]^hr.w[1])|(hl.w[2]^hr.w[2])|(hl.w[3]^hr.w[3])|(hl.w[4]^hr.w[4])|(hl.w[5]^hr.w[5])|(hl.w[6]^hr.w[6])|(hl.w[7]^hr.w[7]); u32 neq_m=(ml.w[6]^mr.w[6])|(ml.w[7]^mr.w[7])|(ml.w[8]^mr.w[8])|(ml.w[9]^mr.w[9])|(ml.w[10]^mr.w[10])|(ml.w[11]^mr.w[11])|(ml.w[12]^mr.w[12])|(ml.w[13]^mr.w[13])|(ml.w[14]^mr.w[14])|(ml.w[15]^mr.w[15]);
if(diff!=0u||neq_m==0u)return 0u;
for(u32 j=0u;j<16u;j++){store_u32_be(&g_r42_out_m0[j*4u],b0.w[j]);store_u32_be(&g_r42_out_m1[j*4u],b0.w[j]);store_u32_be(&g_r42_out_m0[64u+j*4u],ml.w[j]);store_u32_be(&g_r42_out_m1[64u+j*4u],mr.w[j]);}
g_r42_found=1u;return 1u; }
LOCAL_NOINLINE u32 confirm_candidate_r42(blk16_t b0,state8_t cv1){
u32 a9=g_c_S6_0,a8=g_c_S6_1,a7=g_c_S6_2,a6=g_c_S6_3; u32 a5=g_c_S6_4-a9+S0(a8)+MAJ(a8,a7,a6);u32 a4=g_c_S6_5-a8+S0(a7)+MAJ(a7,a6,a5); u32 sa=cv1.w[0],sb=cv1.w[1],sc=cv1.w[2],sd=cv1.w[3],se=cv1.w[4],sf=cv1.w[5],sg=cv1.w[6],sh=cv1.w[7]; blk16_t ml;
#define _RB(rk,kval,tgt) do{u32 t2=S0(sa)+MAJ(sa,sb,sc),t1=(tgt)-t2,wr=t1-sh-S1(se)-CH(se,sf,sg)-(kval);ml.w[(rk)]=wr;sha256_round(&sa,&sb,&sc,&sd,&se,&sf,&sg,&sh,wr,(kval));}while(0)
_RB(0,SHA256_K_0,a4);_RB(1,SHA256_K_1,a5);_RB(2,SHA256_K_2,a6);_RB(3,SHA256_K_3,a7);_RB(4,SHA256_K_4,a8);_RB(5,SHA256_K_5,a9);
#undef _RB
u32 w16=s1(g_c_WL_14)+g_c_WL_9+s0(ml.w[1])+ml.w[0],w16_core=g_c_W16;
if(w16!=w16_core)return 0u;
return confirm_full_r42(b0,cv1,ml,w16_core);
}
LOCAL_NOINLINE void r42_v7_load_sib_from(const r42_v7_sib_t*sb){g_c_C7B=sb->C7B;g_c_C6B=sb->C6B;g_c_CGIV=sb->CGIV;g_c_M54X=sb->M54X;g_c_CH54B=sb->CH54B;g_c_CH54X=sb->CH54X;g_c_S6_0=sb->S6_0;g_c_S6_1=sb->S6_1;g_c_S6_2=sb->S6_2;g_c_S6_3=sb->S6_3;g_c_S6_4=sb->S6_4;g_c_S6_5=sb->S6_5;g_c_S6_6=sb->S6_6;g_c_S6_7=sb->S6_7;g_c_WL_6=sb->WL_6;g_c_WL_7=sb->WL_7;g_c_WL_8=sb->WL_8;g_c_WL_9=sb->WL_9;g_c_WL_10=sb->WL_10;g_c_WL_11=sb->WL_11;g_c_WL_12=sb->WL_12;g_c_WL_13=sb->WL_13;g_c_WL_14=sb->WL_14;g_c_WL_15=sb->WL_15;g_c_W16=sb->W16;g_c_WR_8=sb->WR_8;g_c_WR_9=sb->WR_9;g_c_WR_10=sb->WR_10;g_c_L17_0=sb->L17_0;g_c_L17_1=sb->L17_1;g_c_L17_2=sb->L17_2;g_c_L17_3=sb->L17_3;g_c_L17_4=sb->L17_4;g_c_L17_5=sb->L17_5;g_c_L17_6=sb->L17_6;g_c_L17_7=sb->L17_7;g_c_B01=sb->B01;g_c_D13_ID=sb->D13_ID;g_c_D7=sb->D7;g_c_D6=sb->D6;g_c_SH=sb->SH;g_c_D12=sb->D12;g_c_W17_REF=sb->W17_REF;g_c_CI=sb->CI;}
LOCAL_NOINLINE u32 r42_v7_t8_post_f6_c(const blk16_t*b0p,u32 w15,u32 a3,u32 h7_i,u32 hd7_i,u32 hsh_i,const r42_v7_sib_t*sb){if(g_macro_n_f67>=g_p2_cap_f67)return 0u;g_macro_n_f67++;if(hd7_i!=0u){u32 w7=h7_i-a3;if((hd7_i==4u&&(w7&4u)!=0u)||(hd7_i==0xFFFFFFFCu&&(w7&4u)!=4u))return 0u;if(ds0_add(w7,hd7_i)!=hsh_i)return 0u;}r42_v7_load_sib_from(sb);blk16_t b0;for(u32 _j=0u;_j<15u;_j++)b0.w[_j]=b0p->w[_j];b0.w[15]=w15;state8_t iv={{SHA256_IV_0,SHA256_IV_1,SHA256_IV_2,SHA256_IV_3,SHA256_IV_4,SHA256_IV_5,SHA256_IV_6,SHA256_IV_7}};state8_t cv1=compress42_reg(iv,b0);return confirm_candidate_r42(b0,cv1);}

#define B(x,k) (((x)>>(k))&1u)
typedef struct{u32 a3,c,da,db,dc;}v103_a3_st_t;
ALWAYS_INLINE void v103_a3_s0(const d4_out_t*in,v103_a3_st_t*st){
u32 a=in->a,b=in->b,e=in->e,f=in->f,g=in->g,h=in->h,w9=in->w39,w4=in->w34,w6=in->w26,w5=in->w25,xp=in->xp,_a3=0u; u32 t1=B(w9,17)^B(w9,19),t2=t1^B(w9,10),t3=B(w6,7)^B(w6,18),t4=t3^B(w6,3),t5=B(e,6)^B(e,11),t6=t5^B(e,25),t7=B(a,2)^B(a,13),t8=t7^B(a,22),t9=B(f,0)^B(g,0),t10=B(e,0)&t9; u32 t11=B(g,0)^t10,t12=B(a,0)^B(b,0),t13=t12&B(xp,0),t14=B(b,0)^t13,t15=t2^B(w4,0),t16=t15^t4,t17=t2^t4,t18=t15&t17,t19=t2^t18,t20=B(w5,0)^B(h,0),t21=t20^t6,t22=B(w5,0)^t6;
u32 t23=t20&t22,t24=B(w5,0)^t23,t25=t11^t8,t26=t25^t14,t27=t11^t14,t28=t25&t27,t29=t11^t28,t30=t16^t21,t31=t30^t26,t32=t16^t26,t33=t30&t32,t34=t16^t33,t35=B(w9,18)^B(w9,20); u32 t36=t35^B(w9,11),t37=B(w6,8)^B(w6,19),t38=t37^B(w6,4),t39=B(e,7)^B(e,12),t40=t39^B(e,26),t41=B(a,3)^B(a,14),t42=t41^B(a,23),t43=B(f,1)^B(g,1),t44=B(e,1)&t43,t45=B(g,1)^t44;
u32 t46=B(a,1)^B(b,1),t47=t46&B(xp,1),t48=B(b,1)^t47,t49=t19^t24,t50=t19|t24,t51=t29^t34,t52=t51^t36,t53=t29^t36,t54=t51&t53,t55=t29^t54,t56=B(w4,1)^t38,t57=t56^B(w5,1); u32 t58=B(w4,1)^B(w5,1),t59=t56&t58,t60=B(w4,1)^t59,t61=B(h,1)^t40,t62=t61^t45,t63=B(h,1)^t45,t64=t61&t63,t65=B(h,1)^t64,t66=t42^t48,t67=t66^(t49^1u),t68=t42^(t49^1u),t69=t66&t68;
u32 t70=t42^t69,t71=t52^t57,t72=t71^t62,t73=t52^t62,t74=t71&t73,t75=t52^t74,t76=t67^t72,t77=t67&t72,t78=B(w9,19)^B(w9,21),t79=t78^B(w9,12),t80=B(w6,9)^B(w6,20),t81=t80^B(w6,5); u32 t82=B(e,8)^B(e,13),t83=t82^B(e,27),t84=B(a,4)^B(a,15),t85=t84^B(a,24),t86=B(f,2)^B(g,2),t87=B(e,2)&t86,t88=B(g,2)^t87,t89=B(a,2)^B(b,2),t90=t89&B(xp,2),t91=B(b,2)^t90;
u32 t92=t50^t55,t93=t92^t60,t94=t50^t60,t95=t92&t94,t96=t50^t95,t97=t65^t70,t98=t97^t75,t99=t65^t75,t100=t97&t99,t101=t65^t100,t102=t77^t79,t103=t102^B(w4,2),t104=t77^B(w4,2); u32 t105=t102&t104,t106=t77^t105,t107=t81^B(w5,2),t108=t107^B(h,2),t109=t81^B(h,2),t110=t107&t109,t111=t81^t110,t112=t83^t88,t113=t112^t85,t114=t83^t85,t115=t112&t114;
u32 t116=t83^t115,t117=t91^t93,t118=t117^t98,t119=t91^t98,t120=t117&t119,t121=t91^t120,t122=t103^t108,t123=t122^t113,t124=t103^t113,t125=t122&t124,t126=t103^t125,t127=t118^t123; u32 t128=t118&t123,t129=B(w9,20)^B(w9,22),t130=t129^B(w9,13),t131=B(w6,10)^B(w6,21),t132=t131^B(w6,6),t133=B(e,9)^B(e,14),t134=t133^B(e,28),t135=B(a,5)^B(a,16),t136=t135^B(a,25);
u32 t137=B(f,3)^B(g,3),t138=B(e,3)&t137,t139=B(g,3)^t138,t140=B(a,3)^B(b,3),t141=t140&B(xp,3),t142=B(b,3)^t141,t143=t96^t101,t144=t143^t106,t145=t96^t106,t146=t143&t145; u32 t147=t96^t146,t148=t111^t116,t149=t148^t121,t150=t111^t121,t151=t148&t150,t152=t111^t151,t153=t126^t128,t154=t153^t130,t155=t126^t130,t156=t153&t155,t157=t126^t156;
u32 t158=B(w4,3)^t132,t159=t158^B(w5,3),t160=B(w4,3)^B(w5,3),t161=t158&t160,t162=B(w4,3)^t161,t163=B(h,3)^t134,t164=t163^t139,t165=B(h,3)^t139,t166=t163&t165,t167=B(h,3)^t166; u32 t168=t136^t142,t169=t168^t144,t170=t136^t144,t171=t168&t170,t172=t136^t171,t173=t149^t154,t174=t173^t159,t175=t149^t159,t176=t173&t175,t177=t149^t176,t178=t164^t169;
u32 t179=t178^t174,t180=t164^t174,t181=t178&t180,t182=t164^t181,t183=B(w9,21)^B(w9,23),t184=t183^B(w9,14),t185=B(w6,11)^B(w6,22),t186=t185^B(w6,7),t187=B(e,10)^B(e,15); u32 t188=t187^B(e,29),t189=B(a,6)^B(a,17),t190=t189^B(a,26),t191=B(f,4)^B(g,4),t192=B(e,4)&t191,t193=B(g,4)^t192,t194=B(a,4)^B(b,4),t195=t194&B(xp,4),t196=B(b,4)^t195;
u32 t197=t147^t152,t198=t157^t162,t199=t198^t167,t200=t172^t177,t201=t200^t182,t202=t184^B(w4,4),t203=t202^t186,t204=B(w5,4)^B(h,4),t205=t204^t188,t206=t193^t190,t207=t206^t196; u32 t208=(t197^1u)^t199,t209=t208^t201,t210=t203^t205,t211=t210^t207,t212=t209^t211; st->a3=_a3|(t31<<0u)|(t76<<1u)|(t127<<2u)|(t179<<3u)|(t212<<4u);st->c=0u; st->da=(t147<<0u)|(t157<<1u)|(t172<<2u)|(t184<<3u)|(B(w5,4)<<4u)|(t193<<5u)|((t197^1u)<<6u)|(t203<<7u)|(t209<<8u);
st->db=(t152<<0u)|(t162<<1u)|(t177<<2u)|(B(w4,4)<<3u)|(B(h,4)<<4u)|(t190<<5u)|(t199<<6u)|(t205<<7u)|(t211<<8u); st->dc=(0u<<0u)|(t167<<1u)|(t182<<2u)|(t186<<3u)|(t188<<4u)|(t196<<5u)|(t201<<6u)|(t207<<7u)|(0u<<8u); }
ALWAYS_INLINE void v103_a3_s1(const d4_out_t*in,v103_a3_st_t*st){
u32 a=in->a,b=in->b,e=in->e,f=in->f,g=in->g,h=in->h,w9=in->w39,w4=in->w34,w6=in->w26,w5=in->w25,xp=in->xp,_a3=st->a3;u32 _c=st->c,_da=st->da,_db=st->db,_dc=st->dc;(void)_c;(void)_da;(void)_db;(void)_dc; u32 t1=B(_da,0)|B(_db,0),t2=B(_da,1)^B(_db,1),t3=B(_da,1)^B(_dc,1),t4=t2&t3,t5=B(_da,1)^t4,t6=B(_da,2)^B(_db,2),t7=B(_da,2)^B(_dc,2),t8=t6&t7,t9=B(_da,2)^t8,t10=B(_da,3)^B(_db,3);
u32 t11=B(_da,3)^B(_dc,3),t12=t10&t11,t13=B(_da,3)^t12,t14=B(_da,4)^B(_db,4),t15=B(_da,4)^B(_dc,4),t16=t14&t15,t17=B(_da,4)^t16,t18=B(_da,5)^B(_db,5),t19=B(_da,5)^B(_dc,5); u32 t20=t18&t19,t21=B(_da,5)^t20,t22=B(_da,6)^B(_db,6),t23=B(_da,6)^B(_dc,6),t24=t22&t23,t25=B(_da,6)^t24,t26=B(_da,7)^B(_db,7),t27=B(_da,7)^B(_dc,7),t28=t26&t27,t29=B(_da,7)^t28;
u32 t30=B(_da,8)&B(_db,8),t31=B(w9,22)^B(w9,24),t32=t31^B(w9,15),t33=B(w6,12)^B(w6,23),t34=t33^B(w6,8),t35=B(e,11)^B(e,16),t36=t35^B(e,30),t37=B(a,7)^B(a,18),t38=t37^B(a,27); u32 t39=B(f,5)^B(g,5),t40=B(e,5)&t39,t41=B(g,5)^t40,t42=B(a,5)^B(b,5),t43=t42&B(xp,5),t44=B(b,5)^t43,t45=t1^t5,t46=t1|t5,t47=t9^t13,t48=t47^t17,t49=t9^t17,t50=t47&t49,t51=t9^t50;
u32 t52=t21^t25,t53=t52^t29,t54=t21^t29,t55=t52&t54,t56=t21^t55,t57=t30^t32,t58=t57^B(w4,5),t59=t30^B(w4,5),t60=t57&t59,t61=t30^t60,t62=t34^B(w5,5),t63=t62^B(h,5),t64=t34^B(h,5); u32 t65=t62&t64,t66=t34^t65,t67=t36^t41,t68=t67^t38,t69=t36^t38,t70=t67&t69,t71=t36^t70,t72=t44^(t45^1u),t73=t72^t48,t74=t44^t48,t75=t72&t74,t76=t44^t75,t77=t53^t58,t78=t77^t63;
u32 t79=t53^t63,t80=t77&t79,t81=t53^t80,t82=t68^t73,t83=t82^t78,t84=t68^t78,t85=t82&t84,t86=t68^t85,t87=B(w9,23)^B(w9,25),t88=t87^B(w9,16),t89=B(w6,13)^B(w6,24),t90=t89^B(w6,9); u32 t91=B(e,12)^B(e,17),t92=t91^B(e,31),t93=B(a,8)^B(a,19),t94=t93^B(a,28),t95=B(f,6)^B(g,6),t96=B(e,6)&t95,t97=B(g,6)^t96,t98=B(a,6)^B(b,6),t99=t98&B(xp,6),t100=B(b,6)^t99;
u32 t101=t46^t51,t102=t101^t56,t103=t46^t56,t104=t101&t103,t105=t46^t104,t106=t61^t66,t107=t106^t71,t108=t61^t71,t109=t106&t108,t110=t61^t109,t111=t76^t81,t112=t111^t86; u32 t113=t76^t86,t114=t111&t113,t115=t76^t114,t116=t88^B(w4,6),t117=t116^t90,t118=t88^t90,t119=t116&t118,t120=t88^t119,t121=B(w5,6)^B(h,6),t122=t121^t92,t123=B(w5,6)^t92;
u32 t124=t121&t123,t125=B(w5,6)^t124,t126=t97^t94,t127=t126^t100,t128=t97^t100,t129=t126&t128,t130=t97^t129,t131=t102^t107,t132=t131^t112,t133=t102^t112,t134=t131&t133; u32 t135=t102^t134,t136=t117^t122,t137=t136^t127,t138=t117^t127,t139=t136&t138,t140=t117^t139,t141=t132^t137,t142=t132&t137,t143=B(w9,24)^B(w9,26),t144=t143^B(w9,17);
u32 t145=B(w6,14)^B(w6,25),t146=t145^B(w6,10),t147=B(e,13)^B(e,18),t148=t147^B(e,0),t149=B(a,9)^B(a,20),t150=t149^B(a,29),t151=B(f,7)^B(g,7),t152=B(e,7)&t151,t153=B(g,7)^t152; u32 t154=B(a,7)^B(b,7),t155=t154&B(xp,7),t156=B(b,7)^t155,t157=t105^t110,t158=t115^t120,t159=t158^t125,t160=t130^t135,t161=t160^t140,t162=t142^t144,t163=t162^B(w4,7);
u32 t164=t146^B(w5,7),t165=t164^B(h,7),t166=t148^t153,t167=t166^t150,t168=t156^(t157^1u),t169=t168^t159,t170=t161^t163,t171=t170^t165,t172=t167^t169,t173=t172^t171; st->a3=_a3|(t83<<5u)|(t141<<6u)|(t173<<7u);st->c=0u;st->da=(t105<<0u)|(t115<<1u)|(t130<<2u)|(t142<<3u)|(t146<<4u)|(t148<<5u)|(t156<<6u)|(t161<<7u)|(t167<<8u); st->db=(t110<<0u)|(t120<<1u)|(t135<<2u)|(t144<<3u)|(B(w5,7)<<4u)|(t153<<5u)|((t157^1u)<<6u)|(t163<<7u)|(t169<<8u);
st->dc=(0u<<0u)|(t125<<1u)|(t140<<2u)|(B(w4,7)<<3u)|(B(h,7)<<4u)|(t150<<5u)|(t159<<6u)|(t165<<7u)|(t171<<8u); }
ALWAYS_INLINE void v103_a3_s2(const d4_out_t*in,v103_a3_st_t*st){
u32 a=in->a,b=in->b,e=in->e,f=in->f,g=in->g,h=in->h,w9=in->w39,w4=in->w34,w6=in->w26,w5=in->w25,xp=in->xp,_a3=st->a3;u32 _c=st->c,_da=st->da,_db=st->db,_dc=st->dc;(void)_c;(void)_da;(void)_db;(void)_dc; u32 t1=B(_da,0)|B(_db,0),t2=B(_da,1)^B(_db,1),t3=B(_da,1)^B(_dc,1),t4=t2&t3,t5=B(_da,1)^t4,t6=B(_da,2)^B(_db,2),t7=B(_da,2)^B(_dc,2),t8=t6&t7,t9=B(_da,2)^t8,t10=B(_da,3)^B(_db,3);
u32 t11=B(_da,3)^B(_dc,3),t12=t10&t11,t13=B(_da,3)^t12,t14=B(_da,4)^B(_db,4),t15=B(_da,4)^B(_dc,4),t16=t14&t15,t17=B(_da,4)^t16,t18=B(_da,5)^B(_db,5),t19=B(_da,5)^B(_dc,5); u32 t20=t18&t19,t21=B(_da,5)^t20,t22=B(_da,6)^B(_db,6),t23=B(_da,6)^B(_dc,6),t24=t22&t23,t25=B(_da,6)^t24,t26=B(_da,7)^B(_db,7),t27=B(_da,7)^B(_dc,7),t28=t26&t27,t29=B(_da,7)^t28;
u32 t30=B(_da,8)^B(_db,8),t31=B(_da,8)^B(_dc,8),t32=t30&t31,t33=B(_da,8)^t32,t34=B(w9,25)^B(w9,27),t35=t34^B(w9,18),t36=B(w6,15)^B(w6,26),t37=t36^B(w6,11),t38=B(e,14)^B(e,19); u32 t39=t38^B(e,1),t40=B(a,10)^B(a,21),t41=t40^B(a,30),t42=B(f,8)^B(g,8),t43=B(e,8)&t42,t44=B(g,8)^t43,t45=B(a,8)^B(b,8),t46=t45&B(xp,8),t47=B(b,8)^t46,t48=t1^t5,t49=t48^t9;
u32 t50=t1^t9,t51=t48&t50,t52=t1^t51,t53=t13^t17,t54=t53^t21,t55=t13^t21,t56=t53&t55,t57=t13^t56,t58=t25^t29,t59=t58^t33,t60=t25^t33,t61=t58&t60,t62=t25^t61,t63=t35^B(w4,8); u32 t64=t63^t37,t65=t35^t37,t66=t63&t65,t67=t35^t66,t68=B(w5,8)^B(h,8),t69=t68^t39,t70=B(w5,8)^t39,t71=t68&t70,t72=B(w5,8)^t71,t73=t44^t41,t74=t73^t47,t75=t44^t47,t76=t73&t75;
u32 t77=t44^t76,t78=t49^t54,t79=t78^t59,t80=t49^t59,t81=t78&t80,t82=t49^t81,t83=t64^t69,t84=t83^t74,t85=t64^t74,t86=t83&t85,t87=t64^t86,t88=t79^t84,t89=t79&t84; u32 t90=B(w9,26)^B(w9,28),t91=t90^B(w9,19),t92=B(w6,16)^B(w6,27),t93=t92^B(w6,12),t94=B(e,15)^B(e,20),t95=t94^B(e,2),t96=B(a,11)^B(a,22),t97=t96^B(a,31),t98=B(f,9)^B(g,9);
u32 t99=B(e,9)&t98,t100=B(g,9)^t99,t101=B(a,9)^B(b,9),t102=t101&B(xp,9),t103=B(b,9)^t102,t104=t52^t57,t105=t104^t62,t106=t67^t72,t107=t106^t77,t108=t82^t87,t109=t108^t89; u32 t110=t91^B(w4,9),t111=t110^t93,t112=B(w5,9)^B(h,9),t113=t112^t95,t114=t100^t97,t115=t114^t103,t116=t105^t107,t117=t116^t109,t118=t111^t113,t119=t118^t115,t120=t117^t119;
st->a3=_a3|(t88<<8u)|(t120<<9u);st->c=0u;st->da=(t52<<0u)|(t67<<1u)|(t82<<2u)|(t91<<3u)|(B(w5,9)<<4u)|(t100<<5u)|(t105<<6u)|(t111<<7u)|(t117<<8u); st->db=(t57<<0u)|(t72<<1u)|(t87<<2u)|(B(w4,9)<<3u)|(B(h,9)<<4u)|(t97<<5u)|(t107<<6u)|(t113<<7u)|(t119<<8u); st->dc=(t62<<0u)|(t77<<1u)|(t89<<2u)|(t93<<3u)|(t95<<4u)|(t103<<5u)|(t109<<6u)|(t115<<7u)|(0u<<8u); }
ALWAYS_INLINE void v103_a3_s3(const d4_out_t*in,v103_a3_st_t*st){
u32 a=in->a,b=in->b,e=in->e,f=in->f,g=in->g,h=in->h,w9=in->w39,w4=in->w34,w6=in->w26,w5=in->w25,xp=in->xp,_a3=st->a3;u32 _c=st->c,_da=st->da,_db=st->db,_dc=st->dc;(void)_c;(void)_da;(void)_db;(void)_dc; u32 t1=B(_da,0)^B(_db,0),t2=B(_da,0)^B(_dc,0),t3=t1&t2,t4=B(_da,0)^t3,t5=B(_da,1)^B(_db,1),t6=B(_da,1)^B(_dc,1),t7=t5&t6,t8=B(_da,1)^t7,t9=B(_da,2)^B(_db,2),t10=B(_da,2)^B(_dc,2);
u32 t11=t9&t10,t12=B(_da,2)^t11,t13=B(_da,3)^B(_db,3),t14=B(_da,3)^B(_dc,3),t15=t13&t14,t16=B(_da,3)^t15,t17=B(_da,4)^B(_db,4),t18=B(_da,4)^B(_dc,4),t19=t17&t18,t20=B(_da,4)^t19; u32 t21=B(_da,5)^B(_db,5),t22=B(_da,5)^B(_dc,5),t23=t21&t22,t24=B(_da,5)^t23,t25=B(_da,6)^B(_db,6),t26=B(_da,6)^B(_dc,6),t27=t25&t26,t28=B(_da,6)^t27,t29=B(_da,7)^B(_db,7);
u32 t30=B(_da,7)^B(_dc,7),t31=t29&t30,t32=B(_da,7)^t31,t33=B(_da,8)&B(_db,8),t34=B(w9,27)^B(w9,29),t35=t34^B(w9,20),t36=B(w6,17)^B(w6,28),t37=t36^B(w6,13),t38=B(e,16)^B(e,21); u32 t39=t38^B(e,3),t40=B(a,12)^B(a,23),t41=t40^B(a,0),t42=B(f,10)^B(g,10),t43=B(e,10)&t42,t44=B(g,10)^t43,t45=B(a,10)^B(b,10),t46=t45&B(xp,10),t47=B(b,10)^t46,t48=t4^t8,t49=t4|t8;
u32 t50=t12^t16,t51=t50^t20,t52=t12^t20,t53=t50&t52,t54=t12^t53,t55=t24^t28,t56=t55^t32,t57=t24^t32,t58=t55&t57,t59=t24^t58,t60=t33^t35,t61=t60^B(w4,10),t62=t33^B(w4,10); u32 t63=t60&t62,t64=t33^t63,t65=t37^B(w5,10),t66=t65^B(h,10),t67=t37^B(h,10),t68=t65&t67,t69=t37^t68,t70=t39^t44,t71=t70^t41,t72=t39^t41,t73=t70&t72,t74=t39^t73,t75=t47^(t48^1u);
u32 t76=t75^t51,t77=t47^t51,t78=t75&t77,t79=t47^t78,t80=t56^t61,t81=t80^t66,t82=t56^t66,t83=t80&t82,t84=t56^t83,t85=t71^t76,t86=t85^t81,t87=t71^t81,t88=t85&t87,t89=t71^t88; u32 t90=B(w9,28)^B(w9,30),t91=t90^B(w9,21),t92=B(w6,18)^B(w6,29),t93=t92^B(w6,14),t94=B(e,17)^B(e,22),t95=t94^B(e,4),t96=B(a,13)^B(a,24),t97=t96^B(a,1),t98=B(f,11)^B(g,11);
u32 t99=B(e,11)&t98,t100=B(g,11)^t99,t101=B(a,11)^B(b,11),t102=t101&B(xp,11),t103=B(b,11)^t102,t104=t49^t54,t105=t59^t64,t106=t105^t69,t107=t74^t79,t108=t107^t84,t109=t89^t91; u32 t110=t109^B(w4,11),t111=t93^B(w5,11),t112=t111^B(h,11),t113=t95^t100,t114=t113^t97,t115=t103^(t104^1u),t116=t115^t106,t117=t108^t110,t118=t117^t112,t119=t114^t116; u32 t120=t119^t118;
st->a3=_a3|(t86<<10u)|(t120<<11u);st->c=0u;st->da=(t49<<0u)|(t59<<1u)|(t74<<2u)|(t89<<3u)|(t93<<4u)|(t95<<5u)|(t103<<6u)|(t108<<7u)|(t114<<8u); st->db=(t54<<0u)|(t64<<1u)|(t79<<2u)|(t91<<3u)|(B(w5,11)<<4u)|(t100<<5u)|((t104^1u)<<6u)|(t110<<7u)|(t116<<8u); st->dc=(0u<<0u)|(t69<<1u)|(t84<<2u)|(B(w4,11)<<3u)|(B(h,11)<<4u)|(t97<<5u)|(t106<<6u)|(t112<<7u)|(t118<<8u); }
ALWAYS_INLINE void v103_a3_s4(const d4_out_t*in,v103_a3_st_t*st){
u32 a=in->a,b=in->b,e=in->e,f=in->f,g=in->g,h=in->h,w9=in->w39,w4=in->w34,w6=in->w26,w5=in->w25,xp=in->xp,_a3=st->a3;u32 _c=st->c,_da=st->da,_db=st->db,_dc=st->dc;(void)_c;(void)_da;(void)_db;(void)_dc; u32 t1=B(_da,0)|B(_db,0),t2=B(_da,1)^B(_db,1),t3=B(_da,1)^B(_dc,1),t4=t2&t3,t5=B(_da,1)^t4,t6=B(_da,2)^B(_db,2),t7=B(_da,2)^B(_dc,2),t8=t6&t7,t9=B(_da,2)^t8,t10=B(_da,3)^B(_db,3);
u32 t11=B(_da,3)^B(_dc,3),t12=t10&t11,t13=B(_da,3)^t12,t14=B(_da,4)^B(_db,4),t15=B(_da,4)^B(_dc,4),t16=t14&t15,t17=B(_da,4)^t16,t18=B(_da,5)^B(_db,5),t19=B(_da,5)^B(_dc,5); u32 t20=t18&t19,t21=B(_da,5)^t20,t22=B(_da,6)^B(_db,6),t23=B(_da,6)^B(_dc,6),t24=t22&t23,t25=B(_da,6)^t24,t26=B(_da,7)^B(_db,7),t27=B(_da,7)^B(_dc,7),t28=t26&t27,t29=B(_da,7)^t28;
u32 t30=B(_da,8)^B(_db,8),t31=B(_da,8)^B(_dc,8),t32=t30&t31,t33=B(_da,8)^t32,t34=B(w9,29)^B(w9,31),t35=t34^B(w9,22),t36=B(w6,19)^B(w6,30),t37=t36^B(w6,15),t38=B(e,18)^B(e,23); u32 t39=t38^B(e,5),t40=B(a,14)^B(a,25),t41=t40^B(a,2),t42=B(f,12)^B(g,12),t43=B(e,12)&t42,t44=B(g,12)^t43,t45=B(a,12)^B(b,12),t46=t45&B(xp,12),t47=B(b,12)^t46,t48=t1^t5,t49=t48^t9;
u32 t50=t1^t9,t51=t48&t50,t52=t1^t51,t53=t13^t17,t54=t53^t21,t55=t13^t21,t56=t53&t55,t57=t13^t56,t58=t25^t29,t59=t58^t33,t60=t25^t33,t61=t58&t60,t62=t25^t61,t63=t35^B(w4,12); u32 t64=t63^t37,t65=t35^t37,t66=t63&t65,t67=t35^t66,t68=B(w5,12)^B(h,12),t69=t68^t39,t70=B(w5,12)^t39,t71=t68&t70,t72=B(w5,12)^t71,t73=t44^t41,t74=t73^t47,t75=t44^t47,t76=t73&t75;
u32 t77=t44^t76,t78=t49^t54,t79=t78^t59,t80=t49^t59,t81=t78&t80,t82=t49^t81,t83=t64^t69,t84=t83^t74,t85=t64^t74,t86=t83&t85,t87=t64^t86,t88=t79^t84,t89=t79&t84; u32 t90=B(w9,30)^B(w9,0),t91=t90^B(w9,23),t92=B(w6,20)^B(w6,31),t93=t92^B(w6,16),t94=B(e,19)^B(e,24),t95=t94^B(e,6),t96=B(a,15)^B(a,26),t97=t96^B(a,3),t98=B(f,13)^B(g,13);
u32 t99=B(e,13)&t98,t100=B(g,13)^t99,t101=B(a,13)^B(b,13),t102=t101&B(xp,13),t103=B(b,13)^t102,t104=t52^t57,t105=t104^t62,t106=t52^t62,t107=t104&t106,t108=t52^t107,t109=t67^t72; u32 t110=t109^t77,t111=t67^t77,t112=t109&t111,t113=t67^t112,t114=t82^t87,t115=t114^t89,t116=t82^t89,t117=t114&t116,t118=t82^t117,t119=t91^B(w4,13),t120=t119^t93,t121=t91^t93;
u32 t122=t119&t121,t123=t91^t122,t124=B(w5,13)^B(h,13),t125=t124^t95,t126=B(w5,13)^t95,t127=t124&t126,t128=B(w5,13)^t127,t129=t100^t97,t130=t129^t103,t131=t100^t103,t132=t129&t131; u32 t133=t100^t132,t134=t105^t110,t135=t134^t115,t136=t105^t115,t137=t134&t136,t138=t105^t137,t139=t120^t125,t140=t139^t130,t141=t120^t130,t142=t139&t141,t143=t120^t142;
u32 t144=t135^t140,t145=t135&t140,t146=B(w9,31)^B(w9,1),t147=t146^B(w9,24),t148=B(w6,21)^B(w6,0),t149=t148^B(w6,17),t150=B(e,20)^B(e,25),t151=t150^B(e,7),t152=B(a,16)^B(a,27); u32 t153=t152^B(a,4),t154=B(f,14)^B(g,14),t155=B(e,14)&t154,t156=B(g,14)^t155,t157=B(a,14)^B(b,14),t158=t157&B(xp,14),t159=B(b,14)^t158,t160=t108^t113,t161=t118^t123;
u32 t162=t161^t128,t163=t133^t138,t164=t163^t143,t165=t145^t147,t166=t165^B(w4,14),t167=t149^B(w5,14),t168=t167^B(h,14),t169=t151^t156,t170=t169^t153,t171=t159^(t160^1u); u32 t172=t171^t162,t173=t164^t166,t174=t173^t168,t175=t170^t172,t176=t175^t174; st->a3=_a3|(t88<<12u)|(t144<<13u)|(t176<<14u);st->c=0u;st->da=(t108<<0u)|(t118<<1u)|(t133<<2u)|(t145<<3u)|(t149<<4u)|(t151<<5u)|(t159<<6u)|(t164<<7u)|(t170<<8u);
st->db=(t113<<0u)|(t123<<1u)|(t138<<2u)|(t147<<3u)|(B(w5,14)<<4u)|(t156<<5u)|((t160^1u)<<6u)|(t166<<7u)|(t172<<8u); st->dc=(0u<<0u)|(t128<<1u)|(t143<<2u)|(B(w4,14)<<3u)|(B(h,14)<<4u)|(t153<<5u)|(t162<<6u)|(t168<<7u)|(t174<<8u); }
ALWAYS_INLINE void v103_a3_s5(const d4_out_t*in,v103_a3_st_t*st){
u32 a=in->a,b=in->b,e=in->e,f=in->f,g=in->g,h=in->h,w9=in->w39,w4=in->w34,w6=in->w26,w5=in->w25,xp=in->xp,_a3=st->a3;u32 _c=st->c,_da=st->da,_db=st->db,_dc=st->dc;(void)_c;(void)_da;(void)_db;(void)_dc; u32 t1=B(_da,0)|B(_db,0),t2=B(_da,1)^B(_db,1),t3=B(_da,1)^B(_dc,1),t4=t2&t3,t5=B(_da,1)^t4,t6=B(_da,2)^B(_db,2),t7=B(_da,2)^B(_dc,2),t8=t6&t7,t9=B(_da,2)^t8,t10=B(_da,3)^B(_db,3);
u32 t11=B(_da,3)^B(_dc,3),t12=t10&t11,t13=B(_da,3)^t12,t14=B(_da,4)^B(_db,4),t15=B(_da,4)^B(_dc,4),t16=t14&t15,t17=B(_da,4)^t16,t18=B(_da,5)^B(_db,5),t19=B(_da,5)^B(_dc,5); u32 t20=t18&t19,t21=B(_da,5)^t20,t22=B(_da,6)^B(_db,6),t23=B(_da,6)^B(_dc,6),t24=t22&t23,t25=B(_da,6)^t24,t26=B(_da,7)^B(_db,7),t27=B(_da,7)^B(_dc,7),t28=t26&t27,t29=B(_da,7)^t28;
u32 t30=B(_da,8)^B(_db,8),t31=B(_da,8)^B(_dc,8),t32=t30&t31,t33=B(_da,8)^t32,t34=B(w9,0)^B(w9,2),t35=t34^B(w9,25),t36=B(w6,22)^B(w6,1),t37=t36^B(w6,18),t38=B(e,21)^B(e,26); u32 t39=t38^B(e,8),t40=B(a,17)^B(a,28),t41=t40^B(a,5),t42=B(f,15)^B(g,15),t43=B(e,15)&t42,t44=B(g,15)^t43,t45=B(a,15)^B(b,15),t46=t45&B(xp,15),t47=B(b,15)^t46,t48=t1^t5,t49=t48^t9;
u32 t50=t1^t9,t51=t48&t50,t52=t1^t51,t53=t13^t17,t54=t53^t21,t55=t13^t21,t56=t53&t55,t57=t13^t56,t58=t25^t29,t59=t58^t33,t60=t25^t33,t61=t58&t60,t62=t25^t61,t63=t35^B(w4,15); u32 t64=t63^t37,t65=t35^t37,t66=t63&t65,t67=t35^t66,t68=B(w5,15)^B(h,15),t69=t68^t39,t70=B(w5,15)^t39,t71=t68&t70,t72=B(w5,15)^t71,t73=t44^t41,t74=t73^t47,t75=t44^t47,t76=t73&t75;
u32 t77=t44^t76,t78=t49^t54,t79=t78^t59,t80=t49^t59,t81=t78&t80,t82=t49^t81,t83=t64^t69,t84=t83^t74,t85=t64^t74,t86=t83&t85,t87=t64^t86,t88=t79^t84,t89=t79&t84,t90=B(w9,1)^B(w9,3); u32 t91=t90^B(w9,26),t92=B(w6,23)^B(w6,2),t93=t92^B(w6,19),t94=B(e,22)^B(e,27),t95=t94^B(e,9),t96=B(a,18)^B(a,29),t97=t96^B(a,6),t98=B(f,16)^B(g,16),t99=B(e,16)&t98;
u32 t100=B(g,16)^t99,t101=B(a,16)^B(b,16),t102=t101&B(xp,16),t103=B(b,16)^t102,t104=t52^t57,t105=t104^t62,t106=t52^t62,t107=t104&t106,t108=t52^t107,t109=t67^t72,t110=t109^t77; u32 t111=t67^t77,t112=t109&t111,t113=t67^t112,t114=t82^t87,t115=t114^t89,t116=t82^t89,t117=t114&t116,t118=t82^t117,t119=t91^B(w4,16),t120=t119^t93,t121=t91^t93,t122=t119&t121;
u32 t123=t91^t122,t124=B(w5,16)^B(h,16),t125=t124^t95,t126=B(w5,16)^t95,t127=t124&t126,t128=B(w5,16)^t127,t129=t100^t97,t130=t129^t103,t131=t100^t103,t132=t129&t131,t133=t100^t132; u32 t134=t105^t110,t135=t134^t115,t136=t105^t115,t137=t134&t136,t138=t105^t137,t139=t120^t125,t140=t139^t130,t141=t120^t130,t142=t139&t141,t143=t120^t142,t144=t135^t140;
u32 t145=t135&t140,t146=B(w9,2)^B(w9,4),t147=t146^B(w9,27),t148=B(w6,24)^B(w6,3),t149=t148^B(w6,20),t150=B(e,23)^B(e,28),t151=t150^B(e,10),t152=B(a,19)^B(a,30),t153=t152^B(a,7); u32 t154=B(f,17)^B(g,17),t155=B(e,17)&t154,t156=B(g,17)^t155,t157=B(a,17)^B(b,17),t158=t157&B(xp,17),t159=B(b,17)^t158,t160=t108^t113,t161=t160^t118,t162=t108^t118,t163=t160&t162;
u32 t164=t108^t163,t165=t123^t128,t166=t165^t133,t167=t123^t133,t168=t165&t167,t169=t123^t168,t170=t138^t143,t171=t170^t145,t172=t138^t145,t173=t170&t172,t174=t138^t173; u32 t175=t147^B(w4,17),t176=t175^t149,t177=t147^t149,t178=t175&t177,t179=t147^t178,t180=B(w5,17)^B(h,17),t181=t180^t151,t182=B(w5,17)^t151,t183=t180&t182,t184=B(w5,17)^t183;
u32 t185=t156^t153,t186=t185^t159,t187=t156^t159,t188=t185&t187,t189=t156^t188,t190=t161^t166,t191=t190^t171,t192=t161^t171,t193=t190&t192,t194=t161^t193,t195=t176^t181; u32 t196=t195^t186,t197=t176^t186,t198=t195&t197,t199=t176^t198,t200=t191^t196,t201=t191&t196,t202=B(w9,3)^B(w9,5),t203=t202^B(w9,28),t204=B(w6,25)^B(w6,4),t205=t204^B(w6,21);
u32 t206=B(e,24)^B(e,29),t207=t206^B(e,11),t208=B(a,20)^B(a,31),t209=t208^B(a,8),t210=B(f,18)^B(g,18),t211=B(e,18)&t210,t212=B(g,18)^t211,t213=B(a,18)^B(b,18),t214=t213&B(xp,18); u32 t215=B(b,18)^t214,t216=t164^t169,t217=t174^t179,t218=t217^t184,t219=t189^t194,t220=t219^t199,t221=t201^t203,t222=t221^B(w4,18),t223=t205^B(w5,18),t224=t223^B(h,18); u32 t225=t207^t212,t226=t225^t209,t227=t215^(t216^1u),t228=t227^t218,t229=t220^t222,t230=t229^t224,t231=t226^t228,t232=t231^t230;
st->a3=_a3|(t88<<15u)|(t144<<16u)|(t200<<17u)|(t232<<18u);st->c=0u;st->da=(t164<<0u)|(t174<<1u)|(t189<<2u)|(t201<<3u)|(t205<<4u)|(t207<<5u)|(t215<<6u)|(t220<<7u)|(t226<<8u); st->db=(t169<<0u)|(t179<<1u)|(t194<<2u)|(t203<<3u)|(B(w5,18)<<4u)|(t212<<5u)|((t216^1u)<<6u)|(t222<<7u)|(t228<<8u); st->dc=(0u<<0u)|(t184<<1u)|(t199<<2u)|(B(w4,18)<<3u)|(B(h,18)<<4u)|(t209<<5u)|(t218<<6u)|(t224<<7u)|(t230<<8u); }
ALWAYS_INLINE void v103_a3_s6(const d4_out_t*in,v103_a3_st_t*st){
u32 a=in->a,b=in->b,e=in->e,f=in->f,g=in->g,h=in->h,w9=in->w39,w4=in->w34,w6=in->w26,w5=in->w25,xp=in->xp,_a3=st->a3;u32 _c=st->c,_da=st->da,_db=st->db,_dc=st->dc;(void)_c;(void)_da;(void)_db;(void)_dc; u32 t1=B(_da,0)|B(_db,0),t2=B(_da,1)^B(_db,1),t3=B(_da,1)^B(_dc,1),t4=t2&t3,t5=B(_da,1)^t4,t6=B(_da,2)^B(_db,2),t7=B(_da,2)^B(_dc,2),t8=t6&t7,t9=B(_da,2)^t8,t10=B(_da,3)^B(_db,3);
u32 t11=B(_da,3)^B(_dc,3),t12=t10&t11,t13=B(_da,3)^t12,t14=B(_da,4)^B(_db,4),t15=B(_da,4)^B(_dc,4),t16=t14&t15,t17=B(_da,4)^t16,t18=B(_da,5)^B(_db,5),t19=B(_da,5)^B(_dc,5); u32 t20=t18&t19,t21=B(_da,5)^t20,t22=B(_da,6)^B(_db,6),t23=B(_da,6)^B(_dc,6),t24=t22&t23,t25=B(_da,6)^t24,t26=B(_da,7)^B(_db,7),t27=B(_da,7)^B(_dc,7),t28=t26&t27,t29=B(_da,7)^t28;
u32 t30=B(_da,8)^B(_db,8),t31=B(_da,8)^B(_dc,8),t32=t30&t31,t33=B(_da,8)^t32,t34=B(w9,4)^B(w9,6),t35=t34^B(w9,29),t36=B(w6,26)^B(w6,5),t37=t36^B(w6,22),t38=B(e,25)^B(e,30); u32 t39=t38^B(e,12),t40=B(a,21)^B(a,0),t41=t40^B(a,9),t42=B(f,19)^B(g,19),t43=B(e,19)&t42,t44=B(g,19)^t43,t45=B(a,19)^B(b,19),t46=t45&B(xp,19),t47=B(b,19)^t46,t48=t1^t5,t49=t48^t9;
u32 t50=t1^t9,t51=t48&t50,t52=t1^t51,t53=t13^t17,t54=t53^t21,t55=t13^t21,t56=t53&t55,t57=t13^t56,t58=t25^t29,t59=t58^t33,t60=t25^t33,t61=t58&t60,t62=t25^t61,t63=t35^B(w4,19); u32 t64=t63^t37,t65=t35^t37,t66=t63&t65,t67=t35^t66,t68=B(w5,19)^B(h,19),t69=t68^t39,t70=B(w5,19)^t39,t71=t68&t70,t72=B(w5,19)^t71,t73=t44^t41,t74=t73^t47,t75=t44^t47,t76=t73&t75;
u32 t77=t44^t76,t78=t49^t54,t79=t78^t59,t80=t49^t59,t81=t78&t80,t82=t49^t81,t83=t64^t69,t84=t83^t74,t85=t64^t74,t86=t83&t85,t87=t64^t86,t88=t79^t84,t89=t79&t84,t90=B(w9,5)^B(w9,7); u32 t91=t90^B(w9,30),t92=B(w6,27)^B(w6,6),t93=t92^B(w6,23),t94=B(e,26)^B(e,31),t95=t94^B(e,13),t96=B(a,22)^B(a,1),t97=t96^B(a,10),t98=B(f,20)^B(g,20),t99=B(e,20)&t98;
u32 t100=B(g,20)^t99,t101=B(a,20)^B(b,20),t102=t101&B(xp,20),t103=B(b,20)^t102,t104=t52^t57,t105=t104^t62,t106=t67^t72,t107=t106^t77,t108=t82^t87,t109=t108^t89,t110=t91^B(w4,20); u32 t111=t110^t93,t112=B(w5,20)^B(h,20),t113=t112^t95,t114=t100^t97,t115=t114^t103,t116=t105^t107,t117=t116^t109,t118=t111^t113,t119=t118^t115,t120=t117^t119;
st->a3=_a3|(t88<<19u)|(t120<<20u);st->c=0u;st->da=(t52<<0u)|(t67<<1u)|(t82<<2u)|(t91<<3u)|(B(w5,20)<<4u)|(t100<<5u)|(t105<<6u)|(t111<<7u)|(t117<<8u); st->db=(t57<<0u)|(t72<<1u)|(t87<<2u)|(B(w4,20)<<3u)|(B(h,20)<<4u)|(t97<<5u)|(t107<<6u)|(t113<<7u)|(t119<<8u); st->dc=(t62<<0u)|(t77<<1u)|(t89<<2u)|(t93<<3u)|(t95<<4u)|(t103<<5u)|(t109<<6u)|(t115<<7u)|(0u<<8u); }
ALWAYS_INLINE void v103_a3_s7(const d4_out_t*in,v103_a3_st_t*st){
u32 a=in->a,b=in->b,e=in->e,f=in->f,g=in->g,h=in->h,w9=in->w39,w4=in->w34,w6=in->w26,w5=in->w25,xp=in->xp,_a3=st->a3;u32 _c=st->c,_da=st->da,_db=st->db,_dc=st->dc;(void)_c;(void)_da;(void)_db;(void)_dc; u32 t1=B(_da,0)^B(_db,0),t2=B(_da,0)^B(_dc,0),t3=t1&t2,t4=B(_da,0)^t3,t5=B(_da,1)^B(_db,1),t6=B(_da,1)^B(_dc,1),t7=t5&t6,t8=B(_da,1)^t7,t9=B(_da,2)^B(_db,2),t10=B(_da,2)^B(_dc,2);
u32 t11=t9&t10,t12=B(_da,2)^t11,t13=B(_da,3)^B(_db,3),t14=B(_da,3)^B(_dc,3),t15=t13&t14,t16=B(_da,3)^t15,t17=B(_da,4)^B(_db,4),t18=B(_da,4)^B(_dc,4),t19=t17&t18,t20=B(_da,4)^t19; u32 t21=B(_da,5)^B(_db,5),t22=B(_da,5)^B(_dc,5),t23=t21&t22,t24=B(_da,5)^t23,t25=B(_da,6)^B(_db,6),t26=B(_da,6)^B(_dc,6),t27=t25&t26,t28=B(_da,6)^t27,t29=B(_da,7)^B(_db,7);
u32 t30=B(_da,7)^B(_dc,7),t31=t29&t30,t32=B(_da,7)^t31,t33=B(_da,8)&B(_db,8),t34=B(w9,6)^B(w9,8),t35=t34^B(w9,31),t36=B(w6,28)^B(w6,7),t37=t36^B(w6,24),t38=B(e,27)^B(e,0); u32 t39=t38^B(e,14),t40=B(a,23)^B(a,2),t41=t40^B(a,11),t42=B(f,21)^B(g,21),t43=B(e,21)&t42,t44=B(g,21)^t43,t45=B(a,21)^B(b,21),t46=t45&B(xp,21),t47=B(b,21)^t46,t48=t4^t8,t49=t4|t8;
u32 t50=t12^t16,t51=t50^t20,t52=t12^t20,t53=t50&t52,t54=t12^t53,t55=t24^t28,t56=t55^t32,t57=t24^t32,t58=t55&t57,t59=t24^t58,t60=t33^t35,t61=t60^B(w4,21),t62=t33^B(w4,21); u32 t63=t60&t62,t64=t33^t63,t65=t37^B(w5,21),t66=t65^B(h,21),t67=t37^B(h,21),t68=t65&t67,t69=t37^t68,t70=t39^t44,t71=t70^t41,t72=t39^t41,t73=t70&t72,t74=t39^t73,t75=t47^(t48^1u);
u32 t76=t75^t51,t77=t47^t51,t78=t75&t77,t79=t47^t78,t80=t56^t61,t81=t80^t66,t82=t56^t66,t83=t80&t82,t84=t56^t83,t85=t71^t76,t86=t85^t81,t87=t71^t81,t88=t85&t87,t89=t71^t88; u32 t90=B(w9,7)^B(w9,9),t91=B(w6,29)^B(w6,8),t92=t91^B(w6,25),t93=B(e,28)^B(e,1),t94=t93^B(e,15),t95=B(a,24)^B(a,3),t96=t95^B(a,12),t97=B(f,22)^B(g,22),t98=B(e,22)&t97;
u32 t99=B(g,22)^t98,t100=B(a,22)^B(b,22),t101=t100&B(xp,22),t102=B(b,22)^t101,t103=t49^t54,t104=t103^t59,t105=t49^t59,t106=t103&t105,t107=t49^t106,t108=t64^t69,t109=t108^t74; u32 t110=t64^t74,t111=t108&t110,t112=t64^t111,t113=t79^t84,t114=t113^t89,t115=t79^t89,t116=t113&t115,t117=t79^t116,t118=t90^B(w4,22),t119=t118^t92,t120=t90^t92,t121=t118&t120;
u32 t122=t90^t121,t123=B(w5,22)^B(h,22),t124=t123^t94,t125=B(w5,22)^t94,t126=t123&t125,t127=B(w5,22)^t126,t128=t99^t96,t129=t128^t102,t130=t99^t102,t131=t128&t130,t132=t99^t131; u32 t133=t104^t109,t134=t133^t114,t135=t104^t114,t136=t133&t135,t137=t104^t136,t138=t119^t124,t139=t138^t129,t140=t119^t129,t141=t138&t140,t142=t119^t141,t143=t134^t139;
u32 t144=t134&t139,t145=B(w9,8)^B(w9,10),t146=B(w6,30)^B(w6,9),t147=t146^B(w6,26),t148=B(e,29)^B(e,2),t149=t148^B(e,16),t150=B(a,25)^B(a,4),t151=t150^B(a,13),t152=B(f,23)^B(g,23); u32 t153=B(e,23)&t152,t154=B(g,23)^t153,t155=B(a,23)^B(b,23),t156=t155&B(xp,23),t157=B(b,23)^t156,t158=t107^t112,t159=t158^t117,t160=t122^t127,t161=t160^t132,t162=t137^t142;
u32 t163=t162^t144,t164=t145^B(w4,23),t165=t164^t147,t166=B(w5,23)^B(h,23),t167=t166^t149,t168=t154^t151,t169=t168^t157,t170=t159^t161,t171=t170^t163,t172=t165^t167,t173=t172^t169; u32 t174=t171^t173; st->a3=_a3|(t86<<21u)|(t143<<22u)|(t174<<23u);st->c=0u;st->da=(t107<<0u)|(t122<<1u)|(t137<<2u)|(t145<<3u)|(B(w5,23)<<4u)|(t154<<5u)|(t159<<6u)|(t165<<7u)|(t171<<8u); st->db=(t112<<0u)|(t127<<1u)|(t142<<2u)|(B(w4,23)<<3u)|(B(h,23)<<4u)|(t151<<5u)|(t161<<6u)|(t167<<7u)|(t173<<8u);
st->dc=(t117<<0u)|(t132<<1u)|(t144<<2u)|(t147<<3u)|(t149<<4u)|(t157<<5u)|(t163<<6u)|(t169<<7u)|(0u<<8u); }
ALWAYS_INLINE void v103_a3_s8(const d4_out_t*in,v103_a3_st_t*st){
u32 a=in->a,b=in->b,e=in->e,f=in->f,g=in->g,h=in->h,w9=in->w39,w4=in->w34,w6=in->w26,w5=in->w25,xp=in->xp,_a3=st->a3;u32 _c=st->c,_da=st->da,_db=st->db,_dc=st->dc;(void)_c;(void)_da;(void)_db;(void)_dc; u32 t1=B(_da,0)^B(_db,0),t2=B(_da,0)^B(_dc,0),t3=t1&t2,t4=B(_da,0)^t3,t5=B(_da,1)^B(_db,1),t6=B(_da,1)^B(_dc,1),t7=t5&t6,t8=B(_da,1)^t7,t9=B(_da,2)^B(_db,2),t10=B(_da,2)^B(_dc,2);
u32 t11=t9&t10,t12=B(_da,2)^t11,t13=B(_da,3)^B(_db,3),t14=B(_da,3)^B(_dc,3),t15=t13&t14,t16=B(_da,3)^t15,t17=B(_da,4)^B(_db,4),t18=B(_da,4)^B(_dc,4),t19=t17&t18,t20=B(_da,4)^t19; u32 t21=B(_da,5)^B(_db,5),t22=B(_da,5)^B(_dc,5),t23=t21&t22,t24=B(_da,5)^t23,t25=B(_da,6)^B(_db,6),t26=B(_da,6)^B(_dc,6),t27=t25&t26,t28=B(_da,6)^t27,t29=B(_da,7)^B(_db,7);
u32 t30=B(_da,7)^B(_dc,7),t31=t29&t30,t32=B(_da,7)^t31,t33=B(_da,8)&B(_db,8),t34=B(w9,9)^B(w9,11),t35=B(w6,31)^B(w6,10),t36=t35^B(w6,27),t37=B(e,30)^B(e,3),t38=t37^B(e,17); u32 t39=B(a,26)^B(a,5),t40=t39^B(a,14),t41=B(f,24)^B(g,24),t42=B(e,24)&t41,t43=B(g,24)^t42,t44=B(a,24)^B(b,24),t45=t44&B(xp,24),t46=B(b,24)^t45,t47=t4^t8,t48=t47^t12,t49=t4^t12;
u32 t50=t47&t49,t51=t4^t50,t52=t16^t20,t53=t52^t24,t54=t16^t24,t55=t52&t54,t56=t16^t55,t57=t28^t32,t58=t57^t33,t59=t28^t33,t60=t57&t59,t61=t28^t60,t62=t34^B(w4,24),t63=t62^t36; u32 t64=t34^t36,t65=t62&t64,t66=t34^t65,t67=B(w5,24)^B(h,24),t68=t67^t38,t69=B(w5,24)^t38,t70=t67&t69,t71=B(w5,24)^t70,t72=t43^t40,t73=t72^t46,t74=t43^t46,t75=t72&t74,t76=t43^t75;
u32 t77=t48^t53,t78=t77^t58,t79=t48^t58,t80=t77&t79,t81=t48^t80,t82=t63^t68,t83=t82^t73,t84=t63^t73,t85=t82&t84,t86=t63^t85,t87=t78^t83,t88=t78&t83,t89=B(w9,10)^B(w9,12); u32 t90=B(w6,0)^B(w6,11),t91=t90^B(w6,28),t92=B(e,31)^B(e,4),t93=t92^B(e,18),t94=B(a,27)^B(a,6),t95=t94^B(a,15),t96=B(f,25)^B(g,25),t97=B(e,25)&t96,t98=B(g,25)^t97;
u32 t99=B(a,25)^B(b,25),t100=t99&B(xp,25),t101=B(b,25)^t100,t102=t51^t56,t103=t51|t56,t104=t61^t66,t105=t104^t71,t106=t61^t71,t107=t104&t106,t108=t61^t107,t109=t76^t81; u32 t110=t109^t86,t111=t76^t86,t112=t109&t111,t113=t76^t112,t114=t88^t89,t115=t114^B(w4,25),t116=t88^B(w4,25),t117=t114&t116,t118=t88^t117,t119=t91^B(w5,25),t120=t119^B(h,25);
u32 t121=t91^B(h,25),t122=t119&t121,t123=t91^t122,t124=t93^t98,t125=t124^t95,t126=t93^t95,t127=t124&t126,t128=t93^t127,t129=t101^(t102^1u),t130=t129^t105,t131=t101^t105; u32 t132=t129&t131,t133=t101^t132,t134=t110^t115,t135=t134^t120,t136=t110^t120,t137=t134&t136,t138=t110^t137,t139=t125^t130,t140=t139^t135,t141=t125^t135,t142=t139&t141;
u32 t143=t125^t142,t144=B(w9,11)^B(w9,13),t145=B(w6,1)^B(w6,12),t146=t145^B(w6,29),t147=B(e,0)^B(e,5),t148=t147^B(e,19),t149=B(a,28)^B(a,7),t150=t149^B(a,16),t151=B(f,26)^B(g,26); u32 t152=B(e,26)&t151,t153=B(g,26)^t152,t154=B(a,26)^B(b,26),t155=t154&B(xp,26),t156=B(b,26)^t155,t157=t103^t108,t158=t157^t113,t159=t118^t123,t160=t159^t128,t161=t133^t138;
u32 t162=t161^t143,t163=t144^B(w4,26),t164=t163^t146,t165=B(w5,26)^B(h,26),t166=t165^t148,t167=t153^t150,t168=t167^t156,t169=t158^t160,t170=t169^t162,t171=t164^t166,t172=t171^t168; u32 t173=t170^t172; st->a3=_a3|(t87<<24u)|(t140<<25u)|(t173<<26u);st->c=0u;st->da=(t103<<0u)|(t118<<1u)|(t133<<2u)|(t144<<3u)|(B(w5,26)<<4u)|(t153<<5u)|(t158<<6u)|(t164<<7u)|(t170<<8u); st->db=(t108<<0u)|(t123<<1u)|(t138<<2u)|(B(w4,26)<<3u)|(B(h,26)<<4u)|(t150<<5u)|(t160<<6u)|(t166<<7u)|(t172<<8u);
st->dc=(t113<<0u)|(t128<<1u)|(t143<<2u)|(t146<<3u)|(t148<<4u)|(t156<<5u)|(t162<<6u)|(t168<<7u)|(0u<<8u); }
ALWAYS_INLINE void v103_a3_s9(const d4_out_t*in,v103_a3_st_t*st){
u32 a=in->a,b=in->b,e=in->e,f=in->f,g=in->g,h=in->h,w9=in->w39,w4=in->w34,w6=in->w26,w5=in->w25,xp=in->xp,_a3=st->a3;u32 _c=st->c,_da=st->da,_db=st->db,_dc=st->dc;(void)_c;(void)_da;(void)_db;(void)_dc; u32 t1=B(_da,0)^B(_db,0),t2=B(_da,0)^B(_dc,0),t3=t1&t2,t4=B(_da,0)^t3,t5=B(_da,1)^B(_db,1),t6=B(_da,1)^B(_dc,1),t7=t5&t6,t8=B(_da,1)^t7,t9=B(_da,2)^B(_db,2),t10=B(_da,2)^B(_dc,2);
u32 t11=t9&t10,t12=B(_da,2)^t11,t13=B(_da,3)^B(_db,3),t14=B(_da,3)^B(_dc,3),t15=t13&t14,t16=B(_da,3)^t15,t17=B(_da,4)^B(_db,4),t18=B(_da,4)^B(_dc,4),t19=t17&t18,t20=B(_da,4)^t19; u32 t21=B(_da,5)^B(_db,5),t22=B(_da,5)^B(_dc,5),t23=t21&t22,t24=B(_da,5)^t23,t25=B(_da,6)^B(_db,6),t26=B(_da,6)^B(_dc,6),t27=t25&t26,t28=B(_da,6)^t27,t29=B(_da,7)^B(_db,7);
u32 t30=B(_da,7)^B(_dc,7),t31=t29&t30,t32=B(_da,7)^t31,t33=B(_da,8)&B(_db,8),t34=B(w9,12)^B(w9,14),t35=B(w6,2)^B(w6,13),t36=t35^B(w6,30),t37=B(e,1)^B(e,6),t38=t37^B(e,20); u32 t39=B(a,29)^B(a,8),t40=t39^B(a,17),t41=B(f,27)^B(g,27),t42=B(e,27)&t41,t43=B(g,27)^t42,t44=B(a,27)^B(b,27),t45=t44&B(xp,27),t46=B(b,27)^t45,t47=t4^t8,t48=t47^t12,t49=t4^t12;
u32 t50=t47&t49,t51=t4^t50,t52=t16^t20,t53=t52^t24,t54=t16^t24,t55=t52&t54,t56=t16^t55,t57=t28^t32,t58=t57^t33,t59=t28^t33,t60=t57&t59,t61=t28^t60,t62=t34^B(w4,27),t63=t62^t36; u32 t64=t34^t36,t65=t62&t64,t66=t34^t65,t67=B(w5,27)^B(h,27),t68=t67^t38,t69=B(w5,27)^t38,t70=t67&t69,t71=B(w5,27)^t70,t72=t43^t40,t73=t72^t46,t74=t43^t46,t75=t72&t74,t76=t43^t75;
u32 t77=t48^t53,t78=t77^t58,t79=t48^t58,t80=t77&t79,t81=t48^t80,t82=t63^t68,t83=t82^t73,t84=t63^t73,t85=t82&t84,t86=t63^t85,t87=t78^t83,t88=t78&t83,t89=B(w9,13)^B(w9,15); u32 t90=B(w6,3)^B(w6,14),t91=t90^B(w6,31),t92=B(e,2)^B(e,7),t93=t92^B(e,21),t94=B(a,30)^B(a,9),t95=t94^B(a,18),t96=B(f,28)^B(g,28),t97=B(e,28)&t96,t98=B(g,28)^t97;
u32 t99=B(a,28)^B(b,28),t100=t99&B(xp,28),t101=B(b,28)^t100,t102=t51^t56,t103=t51|t56,t104=t61^t66,t105=t104^t71,t106=t61^t71,t107=t104&t106,t108=t61^t107,t109=t76^t81; u32 t110=t109^t86,t111=t76^t86,t112=t109&t111,t113=t76^t112,t114=t88^t89,t115=t114^B(w4,28),t116=t88^B(w4,28),t117=t114&t116,t118=t88^t117,t119=t91^B(w5,28),t120=t119^B(h,28);
u32 t121=t91^B(h,28),t122=t119&t121,t123=t91^t122,t124=t93^t98,t125=t124^t95,t126=t93^t95,t127=t124&t126,t128=t93^t127,t129=t101^(t102^1u),t130=t129^t105,t131=t101^t105; u32 t132=t129&t131,t133=t101^t132,t134=t110^t115,t135=t134^t120,t136=t110^t120,t137=t134&t136,t138=t110^t137,t139=t125^t130,t140=t139^t135,t141=t125^t135,t142=t139&t141;
u32 t143=t125^t142,t144=B(w9,14)^B(w9,16),t145=B(w6,4)^B(w6,15),t146=B(e,3)^B(e,8),t147=t146^B(e,22),t148=B(a,31)^B(a,10),t149=t148^B(a,19),t150=B(f,29)^B(g,29),t151=B(e,29)&t150; u32 t152=B(g,29)^t151,t153=B(a,29)^B(b,29),t154=t153&B(xp,29),t155=B(b,29)^t154,t156=t103^t108,t157=t156^t113,t158=t103^t113,t159=t156&t158,t160=t103^t159,t161=t118^t123;
u32 t162=t161^t128,t163=t118^t128,t164=t161&t163,t165=t118^t164,t166=t133^t138,t167=t166^t143,t168=t133^t143,t169=t166&t168,t170=t133^t169,t171=t144^B(w4,29),t172=t171^t145; u32 t173=t144^t145,t174=t171&t173,t175=t144^t174,t176=B(w5,29)^B(h,29),t177=t176^t147,t178=B(w5,29)^t147,t179=t176&t178,t180=B(w5,29)^t179,t181=t152^t149,t182=t181^t155;
u32 t183=t152^t155,t184=t181&t183,t185=t152^t184,t186=t157^t162,t187=t186^t167,t188=t157^t167,t189=t186&t188,t190=t157^t189,t191=t172^t177,t192=t191^t182,t193=t172^t182; u32 t194=t191&t193,t195=t172^t194,t196=t187^t192,t197=t187&t192,t198=B(w9,15)^B(w9,17),t199=B(w6,5)^B(w6,16),t200=B(e,4)^B(e,9),t201=t200^B(e,23),t202=B(a,0)^B(a,11);
u32 t203=t202^B(a,20),t204=B(f,30)^B(g,30),t205=B(e,30)&t204,t206=B(g,30)^t205,t207=B(a,30)^B(b,30),t208=t207&B(xp,30),t209=B(b,30)^t208,t210=t160^t165,t211=t210^t170; u32 t212=t160^t170,t213=t210&t212,t214=t160^t213,t215=t175^t180,t216=t215^t185,t217=t175^t185,t218=t215&t217,t219=t175^t218,t220=t190^t195,t221=t220^t197,t222=t190^t197;
u32 t223=t220&t222,t224=t190^t223,t225=t198^B(w4,30),t226=t225^t199,t227=t198^t199,t228=t225&t227,t229=t198^t228,t230=B(w5,30)^B(h,30),t231=t230^t201,t232=B(w5,30)^t201; u32 t233=t230&t232,t234=B(w5,30)^t233,t235=t206^t203,t236=t235^t209,t237=t206^t209,t238=t235&t237,t239=t206^t238,t240=t211^t216,t241=t240^t221,t242=t211^t221,t243=t240&t242;
u32 t244=t211^t243,t245=t226^t231,t246=t245^t236,t247=t226^t236,t248=t245&t247,t249=t226^t248,t250=t241^t246,t251=t241&t246,t252=B(w9,16)^B(w9,18),t253=B(w6,6)^B(w6,17); u32 t254=B(e,5)^B(e,10),t255=t254^B(e,24),t256=B(a,1)^B(a,12),t257=t256^B(a,21),t258=B(f,31)^B(g,31),t259=B(e,31)&t258,t260=B(g,31)^t259,t261=B(a,31)^B(b,31),t262=t261&B(xp,31);
u32 t263=B(b,31)^t262,t264=t214^t219,t265=t264^t224,t266=t229^t234,t267=t266^t239,t268=t244^t249,t269=t268^t251,t270=t252^B(w4,31),t271=t270^t253,t272=B(w5,31)^B(h,31); u32 t273=t272^t255,t274=t260^t257,t275=t274^t263,t276=t265^t267,t277=t276^t269,t278=t271^t273,t279=t278^t275,t280=t277^t279; st->a3=_a3|(t87<<27u)|(t140<<28u)|(t196<<29u)|(t250<<30u)|(t280<<31u); }
ALWAYS_INLINE void v103_w6_s0(u32 a3,u32 a_w,const r42_v8b_hs_t*hs,v103_w6_st_t*st){
u32 G=hs->g,M=hs->m,X=hs->x,K=hs->k,L=hs->klo,_w6=0u;u32 B0=(u32)hs->b0_k;(void)M;(void)X;(void)K;(void)L; u32 w1=(G&1u)&B(a3,0),w2=B(B0,1)&B(a3,0),w3=(B0&1u)^w2,w4=B(B0,3)&B(a3,0),w5=B(B0,2)^w4,w6=w3&((a_w&1u)^1u),w7=B(a3,1)^w1,w8=B(M,1)&B(a3,1),w9=B(X,1)&w7,w10=w8^w9,w11=B(L,1)^w10; u32 w12=B(a3,1)&w1,w13=B(G,1)&w7,w14=w12^w13,w15=w8^B(K,1),w16=w9^B(L,1),w17=w15&w16,w18=B(K,1)^w17,w19=w5^w6,w20=w19^w11,w21=w5^w11,w22=w19&w21,w23=w5^w22,w24=(B(a_w,1)^1u)&w20;
u32 w25=B(a3,2)^w14,w26=B(M,2)&B(a3,2),w27=B(X,2)&w25,w28=w26^w27,w29=B(L,2)^w28,w30=B(a3,2)&w14,w31=B(G,2)&w25,w32=w30^w31,w33=w26^B(K,2),w34=w27^B(L,2),w35=w33&w34; u32 w36=B(K,2)^w35,w37=w18^w23,w38=w37^w24,w39=w18^w24,w40=w37&w39,w41=w18^w40,w42=w29^(B(a_w,2)^1u),w43=w29^w38,w44=w42&w43,w45=w29^w44,w46=B(a3,3)^w32,w47=B(M,3)&B(a3,3);
u32 w48=B(X,3)&w46,w49=w47^w48,w50=B(L,3)^w49,w51=B(a3,3)&w32,w52=B(G,3)&w46,w53=w51^w52,w54=w47^B(K,3),w55=w48^B(L,3),w56=w54&w55,w57=B(K,3)^w56,w58=w36^w41,w59=w58^w45; u32 w60=w36^w45,w61=w58&w60,w62=w36^w61,w63=w50^(B(a_w,3)^1u),w64=w50^w59,w65=w63&w64,w66=w50^w65,w67=B(a3,4)^w53,w68=B(M,4)&B(a3,4),w69=B(X,4)&w67,w70=w68^w69,w71=B(L,4)^w70; u32 w72=w57^w62,w73=w72^w66,w74=w71^(B(a_w,4)^1u),w75=w74^w73;
st->w6=_w6|(w75<<4u);st->da=(w3<<0u)|((B(a_w,1)^1u)<<1u)|(w29<<2u)|(w50<<3u);st->db=(((a_w&1u)^1u)<<0u)|(w20<<1u)|((B(a_w,2)^1u)<<2u)|((B(a_w,3)^1u)<<3u); st->dc=(w38<<2u)|(w59<<3u); st->p=(w57<<0u)|(w62<<1u)|(w66<<2u)|(w71<<3u)|((B(a_w,4)^1u)<<4u)|(w73<<5u)|(B(K,4)<<6u)|(w68<<7u)|(w69<<8u)|(B(L,4)<<9u)|(B(a3,4)<<10u)|(w53<<11u)|(B(G,4)<<12u)|(w67<<13u); }
ALWAYS_INLINE void v103_w6_s1(u32 a3,u32 a_w,const r42_v8b_hs_t*hs,v103_w6_st_t*st){
u32 G=hs->g,M=hs->m,X=hs->x,K=hs->k,L=hs->klo,_w6=st->w6;u32 _p=st->p,_da=st->da,_db=st->db,_dc=st->dc;(void)_da;(void)_db;(void)_dc; u32 w1=B(_p,0)^B(_p,1),w2=B(_p,0)^B(_p,2),w3=w1&w2,w4=B(_p,0)^w3,w5=B(_p,3)^B(_p,4),w6=B(_p,3)^B(_p,5),w7=w5&w6,w8=B(_p,3)^w7,w9=B(_p,7)^B(_p,6),w10=B(_p,8)^B(_p,9),w11=w9&w10; u32 w12=B(_p,6)^w11,w13=B(_p,10)&B(_p,11),w14=B(_p,12)&B(_p,13),w15=w13^w14,w16=B(a3,5)^w15,w17=B(M,5)&B(a3,5),w18=B(X,5)&w16,w19=w17^w18,w20=B(L,5)^w19,w21=B(a3,5)&w15;
u32 w22=B(G,5)&w16,w23=w21^w22,w24=w17^B(K,5),w25=w18^B(L,5),w26=w24&w25,w27=B(K,5)^w26,w28=w4^w8,w29=w28^w12,w30=w4^w12,w31=w28&w30,w32=w4^w31,w33=w20^(B(a_w,5)^1u),w34=w33^w29; u32 w35=w20^w29,w36=w33&w35,w37=w20^w36,w38=B(a3,6)^w23,w39=B(M,6)&B(a3,6),w40=B(X,6)&w38,w41=w39^w40,w42=B(L,6)^w41,w43=B(a3,6)&w23,w44=B(G,6)&w38,w45=w43^w44,w46=w39^B(K,6);
u32 w47=w40^B(L,6),w48=w46&w47,w49=B(K,6)^w48,w50=w27^w32,w51=w50^w37,w52=w27^w37,w53=w50&w52,w54=w27^w53,w55=w42^(B(a_w,6)^1u),w56=w42^w51,w57=w55&w56,w58=w42^w57,w59=B(a3,7)^w45; u32 w60=B(M,7)&B(a3,7),w61=B(X,7)&w59,w62=w60^w61,w63=B(L,7)^w62,w64=w49^w54,w65=w64^w58,w66=w63^(B(a_w,7)^1u),w67=w66^w65; st->w6=_w6|(w34<<5u)|(w67<<7u);st->da|=(w42<<6u);st->db|=((B(a_w,6)^1u)<<6u);st->dc|=(w51<<6u);
st->p=(w49<<0u)|(w54<<1u)|(w58<<2u)|(w63<<3u)|((B(a_w,7)^1u)<<4u)|(w65<<5u)|(B(K,7)<<6u)|(w60<<7u)|(w61<<8u)|(B(L,7)<<9u)|(B(a3,7)<<10u)|(w45<<11u)|(B(G,7)<<12u)|(w59<<13u); }
ALWAYS_INLINE void v103_w6_s2(u32 a3,u32 a_w,const r42_v8b_hs_t*hs,v103_w6_st_t*st){
u32 G=hs->g,M=hs->m,X=hs->x,K=hs->k,L=hs->klo,_w6=st->w6;u32 _p=st->p,_da=st->da,_db=st->db,_dc=st->dc;(void)_da;(void)_db;(void)_dc; u32 w1=B(_p,0)^B(_p,1),w2=B(_p,0)^B(_p,2),w3=w1&w2,w4=B(_p,0)^w3,w5=B(_p,3)^B(_p,4),w6=B(_p,3)^B(_p,5),w7=w5&w6,w8=B(_p,3)^w7,w9=B(_p,7)^B(_p,6),w10=B(_p,8)^B(_p,9),w11=w9&w10; u32 w12=B(_p,6)^w11,w13=B(_p,10)&B(_p,11),w14=B(_p,12)&B(_p,13),w15=w13^w14,w16=B(a3,8)^w15,w17=B(M,8)&B(a3,8),w18=B(X,8)&w16,w19=w17^w18,w20=B(L,8)^w19,w21=B(a3,8)&w15;
u32 w22=B(G,8)&w16,w23=w21^w22,w24=w17^B(K,8),w25=w18^B(L,8),w26=w24&w25,w27=B(K,8)^w26,w28=w4^w8,w29=w28^w12,w30=w4^w12,w31=w28&w30,w32=w4^w31,w33=w20^(B(a_w,8)^1u),w34=w33^w29; u32 w35=w20^w29,w36=w33&w35,w37=w20^w36,w38=B(a3,9)^w23,w39=B(M,9)&B(a3,9),w40=B(X,9)&w38,w41=w39^w40,w42=B(L,9)^w41,w43=w27^w32,w44=w43^w37,w45=w42^(B(a_w,9)^1u),w46=w45^w44; st->w6=_w6|(w34<<8u)|(w46<<9u);
st->p=(w27<<0u)|(w32<<1u)|(w37<<2u)|(w42<<3u)|((B(a_w,9)^1u)<<4u)|(w44<<5u)|(B(K,9)<<6u)|(w39<<7u)|(w40<<8u)|(B(L,9)<<9u)|(B(a3,9)<<10u)|(w23<<11u)|(B(G,9)<<12u)|(w38<<13u); }
ALWAYS_INLINE void v103_w6_s3(u32 a3,u32 a_w,const r42_v8b_hs_t*hs,v103_w6_st_t*st){
u32 G=hs->g,M=hs->m,X=hs->x,K=hs->k,L=hs->klo,_w6=st->w6;u32 _p=st->p,_da=st->da,_db=st->db,_dc=st->dc;(void)_da;(void)_db;(void)_dc; u32 w1=B(_p,0)^B(_p,1),w2=B(_p,0)^B(_p,2),w3=w1&w2,w4=B(_p,0)^w3,w5=B(_p,3)^B(_p,4),w6=B(_p,3)^B(_p,5),w7=w5&w6,w8=B(_p,3)^w7,w9=B(_p,7)^B(_p,6),w10=B(_p,8)^B(_p,9),w11=w9&w10;
u32 w12=B(_p,6)^w11,w13=B(_p,10)&B(_p,11),w14=B(_p,12)&B(_p,13),w15=w13^w14,w16=B(a3,10)^w15,w17=B(M,10)&B(a3,10),w18=B(X,10)&w16,w19=w17^w18,w20=B(L,10)^w19,w21=B(a3,10)&w15; u32 w22=B(G,10)&w16,w23=w21^w22,w24=w17^B(K,10),w25=w18^B(L,10),w26=w24&w25,w27=B(K,10)^w26,w28=w4^w8,w29=w28^w12,w30=w4^w12,w31=w28&w30,w32=w4^w31,w33=w20^(B(a_w,10)^1u);
u32 w34=w20^w29,w35=w33&w34,w36=w20^w35,w37=B(a3,11)^w23,w38=B(M,11)&B(a3,11),w39=B(X,11)&w37,w40=w38^w39,w41=B(L,11)^w40,w42=w27^w32,w43=w42^w36,w44=w41^(B(a_w,11)^1u); u32 w45=w44^w43; st->w6=_w6|(w45<<11u);st->da|=(w20<<10u);st->db|=((B(a_w,10)^1u)<<10u);st->dc|=(w29<<10u); st->p=(w27<<0u)|(w32<<1u)|(w36<<2u)|(w41<<3u)|((B(a_w,11)^1u)<<4u)|(w43<<5u)|(B(K,11)<<6u)|(w38<<7u)|(w39<<8u)|(B(L,11)<<9u)|(B(a3,11)<<10u)|(w23<<11u)|(B(G,11)<<12u)|(w37<<13u); }
ALWAYS_INLINE void v103_w6_s4(u32 a3,u32 a_w,const r42_v8b_hs_t*hs,v103_w6_st_t*st){
u32 G=hs->g,M=hs->m,X=hs->x,K=hs->k,L=hs->klo,_w6=st->w6;u32 _p=st->p,_da=st->da,_db=st->db,_dc=st->dc;(void)_da;(void)_db;(void)_dc; u32 w1=B(_p,0)^B(_p,1),w2=B(_p,0)^B(_p,2),w3=w1&w2,w4=B(_p,0)^w3,w5=B(_p,3)^B(_p,4),w6=B(_p,3)^B(_p,5),w7=w5&w6,w8=B(_p,3)^w7,w9=B(_p,7)^B(_p,6),w10=B(_p,8)^B(_p,9),w11=w9&w10; u32 w12=B(_p,6)^w11,w13=B(_p,10)&B(_p,11),w14=B(_p,12)&B(_p,13),w15=w13^w14,w16=B(_da,6)^B(_db,6),w17=w16^B(_dc,6),w18=B(a3,12)^w15,w19=B(M,12)&B(a3,12),w20=B(X,12)&w18;
u32 w21=w19^w20,w22=B(L,12)^w21,w23=B(a3,12)&w15,w24=B(G,12)&w18,w25=w23^w24,w26=w19^B(K,12),w27=w20^B(L,12),w28=w26&w27,w29=B(K,12)^w28,w30=w4^w8,w31=w30^w12,w32=w4^w12; u32 w33=w30&w32,w34=w4^w33,w35=w22^(B(a_w,12)^1u),w36=w35^w31,w37=w22^w31,w38=w35&w37,w39=w22^w38,w40=B(a3,13)^w25,w41=B(M,13)&B(a3,13),w42=B(X,13)&w40,w43=w41^w42,w44=B(L,13)^w43;
u32 w45=B(a3,13)&w25,w46=B(G,13)&w40,w47=w45^w46,w48=w41^B(K,13),w49=w42^B(L,13),w50=w48&w49,w51=B(K,13)^w50,w52=w29^w34,w53=w52^w39,w54=w29^w39,w55=w52&w54,w56=w29^w55; u32 w57=w44^(B(a_w,13)^1u),w58=w44^w53,w59=w57&w58,w60=w44^w59,w61=B(a3,14)^w47,w62=B(M,14)&B(a3,14),w63=B(X,14)&w61,w64=w62^w63,w65=B(L,14)^w64,w66=w51^w56,w67=w66^w60; u32 w68=w65^(B(a_w,14)^1u),w69=w68^w67;
st->w6=_w6|(w17<<6u)|(w36<<12u)|(w69<<14u);st->da|=(w44<<13u);st->db|=((B(a_w,13)^1u)<<13u);st->dc|=(w53<<13u); st->p=(w51<<0u)|(w56<<1u)|(w60<<2u)|(w65<<3u)|((B(a_w,14)^1u)<<4u)|(w67<<5u)|(B(K,14)<<6u)|(w62<<7u)|(w63<<8u)|(B(L,14)<<9u)|(B(a3,14)<<10u)|(w47<<11u)|(B(G,14)<<12u)|(w61<<13u); }
ALWAYS_INLINE void v103_w6_s5(u32 a3,u32 a_w,const r42_v8b_hs_t*hs,v103_w6_st_t*st){
u32 G=hs->g,M=hs->m,X=hs->x,K=hs->k,L=hs->klo,_w6=st->w6;u32 _p=st->p,_da=st->da,_db=st->db,_dc=st->dc;(void)_da;(void)_db;(void)_dc; u32 w1=B(_p,0)^B(_p,1),w2=B(_p,0)^B(_p,2),w3=w1&w2,w4=B(_p,0)^w3,w5=B(_p,3)^B(_p,4),w6=B(_p,3)^B(_p,5),w7=w5&w6,w8=B(_p,3)^w7,w9=B(_p,7)^B(_p,6),w10=B(_p,8)^B(_p,9),w11=w9&w10;
u32 w12=B(_p,6)^w11,w13=B(_p,10)&B(_p,11),w14=B(_p,12)&B(_p,13),w15=w13^w14,w16=B(a3,15)^w15,w17=B(M,15)&B(a3,15),w18=B(X,15)&w16,w19=w17^w18,w20=B(L,15)^w19,w21=B(a3,15)&w15; u32 w22=B(G,15)&w16,w23=w21^w22,w24=w17^B(K,15),w25=w18^B(L,15),w26=w24&w25,w27=B(K,15)^w26,w28=w4^w8,w29=w28^w12,w30=w4^w12,w31=w28&w30,w32=w4^w31,w33=w20^(B(a_w,15)^1u);
u32 w34=w33^w29,w35=w20^w29,w36=w33&w35,w37=w20^w36,w38=B(a3,16)^w23,w39=B(M,16)&B(a3,16),w40=B(X,16)&w38,w41=w39^w40,w42=B(L,16)^w41,w43=B(a3,16)&w23,w44=B(G,16)&w38,w45=w43^w44; u32 w46=w39^B(K,16),w47=w40^B(L,16),w48=w46&w47,w49=B(K,16)^w48,w50=w27^w32,w51=w50^w37,w52=w27^w37,w53=w50&w52,w54=w27^w53,w55=w42^(B(a_w,16)^1u),w56=w55^w51,w57=w42^w51;
u32 w58=w55&w57,w59=w42^w58,w60=B(a3,17)^w45,w61=B(M,17)&B(a3,17),w62=B(X,17)&w60,w63=w61^w62,w64=B(L,17)^w63,w65=B(a3,17)&w45,w66=B(G,17)&w60,w67=w65^w66,w68=w61^B(K,17); u32 w69=w62^B(L,17),w70=w68&w69,w71=B(K,17)^w70,w72=w49^w54,w73=w72^w59,w74=w49^w59,w75=w72&w74,w76=w49^w75,w77=w64^(B(a_w,17)^1u),w78=w64^w73,w79=w77&w78,w80=w64^w79;
u32 w81=B(a3,18)^w67,w82=B(M,18)&B(a3,18),w83=B(X,18)&w81,w84=w82^w83,w85=B(L,18)^w84,w86=w71^w76,w87=w86^w80,w88=w85^(B(a_w,18)^1u),w89=w88^w87; st->w6=_w6|(w34<<15u)|(w56<<16u)|(w89<<18u);st->da|=(w64<<17u);st->db|=((B(a_w,17)^1u)<<17u);st->dc|=(w73<<17u); st->p=(w71<<0u)|(w76<<1u)|(w80<<2u)|(w85<<3u)|((B(a_w,18)^1u)<<4u)|(w87<<5u)|(B(K,18)<<6u)|(w82<<7u)|(w83<<8u)|(B(L,18)<<9u)|(B(a3,18)<<10u)|(w67<<11u)|(B(G,18)<<12u)|(w81<<13u); }
ALWAYS_INLINE void v103_w6_s6(u32 a3,u32 a_w,const r42_v8b_hs_t*hs,v103_w6_st_t*st){
u32 G=hs->g,M=hs->m,X=hs->x,K=hs->k,L=hs->klo,_w6=st->w6;u32 _p=st->p,_da=st->da,_db=st->db,_dc=st->dc;(void)_da;(void)_db;(void)_dc; u32 w1=B(_p,0)^B(_p,1),w2=B(_p,0)^B(_p,2),w3=w1&w2,w4=B(_p,0)^w3,w5=B(_p,3)^B(_p,4),w6=B(_p,3)^B(_p,5),w7=w5&w6,w8=B(_p,3)^w7,w9=B(_p,7)^B(_p,6),w10=B(_p,8)^B(_p,9),w11=w9&w10;
u32 w12=B(_p,6)^w11,w13=B(_p,10)&B(_p,11),w14=B(_p,12)&B(_p,13),w15=w13^w14,w16=B(a3,19)^w15,w17=B(M,19)&B(a3,19),w18=B(X,19)&w16,w19=w17^w18,w20=B(L,19)^w19,w21=B(a3,19)&w15; u32 w22=B(G,19)&w16,w23=w21^w22,w24=w17^B(K,19),w25=w18^B(L,19),w26=w24&w25,w27=B(K,19)^w26,w28=w4^w8,w29=w28^w12,w30=w4^w12,w31=w28&w30,w32=w4^w31,w33=w20^(B(a_w,19)^1u);
u32 w34=w33^w29,w35=w20^w29,w36=w33&w35,w37=w20^w36,w38=B(a3,20)^w23,w39=B(M,20)&B(a3,20),w40=B(X,20)&w38,w41=w39^w40,w42=B(L,20)^w41,w43=w27^w32,w44=w43^w37; u32 w45=w42^(B(a_w,20)^1u),w46=w45^w44; st->w6=_w6|(w34<<19u)|(w46<<20u); st->p=(w27<<0u)|(w32<<1u)|(w37<<2u)|(w42<<3u)|((B(a_w,20)^1u)<<4u)|(w44<<5u)|(B(K,20)<<6u)|(w39<<7u)|(w40<<8u)|(B(L,20)<<9u)|(B(a3,20)<<10u)|(w23<<11u)|(B(G,20)<<12u)|(w38<<13u); }
ALWAYS_INLINE void v103_w6_s7(u32 a3,u32 a_w,const r42_v8b_hs_t*hs,v103_w6_st_t*st){
u32 G=hs->g,M=hs->m,X=hs->x,K=hs->k,L=hs->klo,_w6=st->w6;u32 _p=st->p,_da=st->da,_db=st->db,_dc=st->dc;(void)_da;(void)_db;(void)_dc; u32 w1=B(_p,0)^B(_p,1),w2=B(_p,0)^B(_p,2),w3=w1&w2,w4=B(_p,0)^w3,w5=B(_p,3)^B(_p,4),w6=B(_p,3)^B(_p,5),w7=w5&w6,w8=B(_p,3)^w7,w9=B(_p,7)^B(_p,6),w10=B(_p,8)^B(_p,9),w11=w9&w10;
u32 w12=B(_p,6)^w11,w13=B(_p,10)&B(_p,11),w14=B(_p,12)&B(_p,13),w15=w13^w14,w16=B(a3,21)^w15,w17=B(M,21)&B(a3,21),w18=B(X,21)&w16,w19=w17^w18,w20=B(L,21)^w19,w21=B(a3,21)&w15; u32 w22=B(G,21)&w16,w23=w21^w22,w24=w17^B(K,21),w25=w18^B(L,21),w26=w24&w25,w27=B(K,21)^w26,w28=w4^w8,w29=w28^w12,w30=w4^w12,w31=w28&w30,w32=w4^w31,w33=w20^(B(a_w,21)^1u);
u32 w34=w20^w29,w35=w33&w34,w36=w20^w35,w37=B(a3,22)^w23,w38=B(M,22)&B(a3,22),w39=B(X,22)&w37,w40=w38^w39,w41=B(L,22)^w40,w42=B(a3,22)&w23,w43=B(G,22)&w37,w44=w42^w43; u32 w45=w38^B(K,22),w46=w39^B(L,22),w47=w45&w46,w48=B(K,22)^w47,w49=w27^w32,w50=w49^w36,w51=w27^w36,w52=w49&w51,w53=w27^w52,w54=w41^(B(a_w,22)^1u),w55=w54^w50,w56=w41^w50;
u32 w57=w54&w56,w58=w41^w57,w59=B(a3,23)^w44,w60=B(M,23)&B(a3,23),w61=B(X,23)&w59,w62=w60^w61,w63=B(L,23)^w62,w64=w48^w53,w65=w64^w58,w66=w63^(B(a_w,23)^1u),w67=w66^w65; st->w6=_w6|(w55<<22u)|(w67<<23u);st->da|=(w20<<21u);st->db|=((B(a_w,21)^1u)<<21u);st->dc|=(w29<<21u); st->p=(w48<<0u)|(w53<<1u)|(w58<<2u)|(w63<<3u)|((B(a_w,23)^1u)<<4u)|(w65<<5u)|(B(K,23)<<6u)|(w60<<7u)|(w61<<8u)|(B(L,23)<<9u)|(B(a3,23)<<10u)|(w44<<11u)|(B(G,23)<<12u)|(w59<<13u); }
ALWAYS_INLINE void v103_w6_s8(u32 a3,u32 a_w,const r42_v8b_hs_t*hs,v103_w6_st_t*st){
u32 G=hs->g,M=hs->m,X=hs->x,K=hs->k,L=hs->klo,_w6=st->w6;u32 _p=st->p,_da=st->da,_db=st->db,_dc=st->dc;(void)_da;(void)_db;(void)_dc; u32 w1=B(_p,0)^B(_p,1),w2=B(_p,0)^B(_p,2),w3=w1&w2,w4=B(_p,0)^w3,w5=B(_p,3)^B(_p,4),w6=B(_p,3)^B(_p,5),w7=w5&w6,w8=B(_p,3)^w7,w9=B(_p,7)^B(_p,6),w10=B(_p,8)^B(_p,9),w11=w9&w10;
u32 w12=B(_p,6)^w11,w13=B(_p,10)&B(_p,11),w14=B(_p,12)&B(_p,13),w15=w13^w14,w16=B(_da,10)^B(_db,10),w17=w16^B(_dc,10),w18=B(a3,24)^w15,w19=B(M,24)&B(a3,24),w20=B(X,24)&w18; u32 w21=w19^w20,w22=B(L,24)^w21,w23=B(a3,24)&w15,w24=B(G,24)&w18,w25=w23^w24,w26=w19^B(K,24),w27=w20^B(L,24),w28=w26&w27,w29=B(K,24)^w28,w30=w4^w8,w31=w30^w12,w32=w4^w12;
u32 w33=w30&w32,w34=w4^w33,w35=w22^(B(a_w,24)^1u),w36=w35^w31,w37=w22^w31,w38=w35&w37,w39=w22^w38,w40=B(a3,25)^w25,w41=B(M,25)&B(a3,25),w42=B(X,25)&w40,w43=w41^w42,w44=B(L,25)^w43; u32 w45=B(a3,25)&w25,w46=B(G,25)&w40,w47=w45^w46,w48=w41^B(K,25),w49=w42^B(L,25),w50=w48&w49,w51=B(K,25)^w50,w52=w29^w34,w53=w52^w39,w54=w29^w39,w55=w52&w54,w56=w29^w55;
u32 w57=w44^(B(a_w,25)^1u),w58=w57^w53,w59=w44^w53,w60=w57&w59,w61=w44^w60,w62=B(a3,26)^w47,w63=B(M,26)&B(a3,26),w64=B(X,26)&w62,w65=w63^w64,w66=B(L,26)^w65,w67=w51^w56; u32 w68=w67^w61,w69=w66^(B(a_w,26)^1u),w70=w69^w68; st->w6=_w6|(w17<<10u)|(w36<<24u)|(w58<<25u)|(w70<<26u); st->p=(w51<<0u)|(w56<<1u)|(w61<<2u)|(w66<<3u)|((B(a_w,26)^1u)<<4u)|(w68<<5u)|(B(K,26)<<6u)|(w63<<7u)|(w64<<8u)|(B(L,26)<<9u)|(B(a3,26)<<10u)|(w47<<11u)|(B(G,26)<<12u)|(w62<<13u); }
ALWAYS_INLINE void v103_w6_s9(u32 a3,u32 a_w,const r42_v8b_hs_t*hs,v103_w6_st_t*st){
u32 G=hs->g,M=hs->m,X=hs->x,K=hs->k,L=hs->klo,_w6=st->w6;u32 _p=st->p,_da=st->da,_db=st->db,_dc=st->dc;(void)_da;(void)_db;(void)_dc; u32 w1=B(_p,0)^B(_p,1),w2=B(_p,0)^B(_p,2),w3=w1&w2,w4=B(_p,0)^w3,w5=B(_p,3)^B(_p,4),w6=B(_p,3)^B(_p,5),w7=w5&w6,w8=B(_p,3)^w7,w9=B(_p,7)^B(_p,6),w10=B(_p,8)^B(_p,9),w11=w9&w10; u32 w12=B(_p,6)^w11,w13=B(_p,10)&B(_p,11),w14=B(_p,12)&B(_p,13),w15=w13^w14,w16=B(_da,0)^B(_db,0),w17=B(_da,1)^B(_db,1),w18=B(_da,2)^B(_db,2),w19=w18^B(_dc,2);
u32 w20=B(_da,3)^B(_db,3),w21=w20^B(_dc,3),w22=B(_da,13)^B(_db,13),w23=w22^B(_dc,13),w24=B(_da,17)^B(_db,17),w25=w24^B(_dc,17),w26=B(_da,21)^B(_db,21),w27=w26^B(_dc,21); u32 w28=B(a3,27)^w15,w29=B(M,27)&B(a3,27),w30=B(X,27)&w28,w31=w29^w30,w32=B(L,27)^w31,w33=B(a3,27)&w15,w34=B(G,27)&w28,w35=w33^w34,w36=w29^B(K,27),w37=w30^B(L,27),w38=w36&w37;
u32 w39=B(K,27)^w38,w40=w4^w8,w41=w40^w12,w42=w4^w12,w43=w40&w42,w44=w4^w43,w45=w32^(B(a_w,27)^1u),w46=w45^w41,w47=w32^w41,w48=w45&w47,w49=w32^w48,w50=B(a3,28)^w35; u32 w51=B(M,28)&B(a3,28),w52=B(X,28)&w50,w53=w51^w52,w54=B(L,28)^w53,w55=B(a3,28)&w35,w56=B(G,28)&w50,w57=w55^w56,w58=w51^B(K,28),w59=w52^B(L,28),w60=w58&w59,w61=B(K,28)^w60;
u32 w62=w39^w44,w63=w62^w49,w64=w39^w49,w65=w62&w64,w66=w39^w65,w67=w54^(B(a_w,28)^1u),w68=w67^w63,w69=w54^w63,w70=w67&w69,w71=w54^w70,w72=B(a3,29)^w57,w73=B(M,29)&B(a3,29); u32 w74=B(X,29)&w72,w75=w73^w74,w76=B(L,29)^w75,w77=B(a3,29)&w57,w78=B(G,29)&w72,w79=w77^w78,w80=w73^B(K,29),w81=w74^B(L,29),w82=w80&w81,w83=B(K,29)^w82,w84=w61^w66,w85=w84^w71;
u32 w86=w61^w71,w87=w84&w86,w88=w61^w87,w89=w76^(B(a_w,29)^1u),w90=w89^w85,w91=w76^w85,w92=w89&w91,w93=w76^w92,w94=B(a3,30)^w79,w95=B(M,30)&B(a3,30),w96=B(X,30)&w94,w97=w95^w96; u32 w98=B(L,30)^w97,w99=B(a3,30)&w79,w100=B(G,30)&w94,w101=w99^w100,w102=w95^B(K,30),w103=w96^B(L,30),w104=w102&w103,w105=B(K,30)^w104,w106=w83^w88,w107=w106^w93,w108=w83^w93;
u32 w109=w106&w108,w110=w83^w109,w111=w98^(B(a_w,30)^1u),w112=w111^w107,w113=w98^w107,w114=w111&w113,w115=w98^w114,w116=B(a3,31)^w101,w117=B(M,31)&B(a3,31),w118=B(X,31)&w116; u32 w119=w117^w118,w120=B(L,31)^w119,w121=w105^w110,w122=w121^w115,w123=w120^(B(a_w,31)^1u),w124=w123^w122; st->w6=_w6|(w16<<0u)|(w17<<1u)|(w19<<2u)|(w21<<3u)|(w23<<13u)|(w25<<17u)|(w27<<21u)|(w46<<27u)|(w68<<28u)|(w90<<29u)|(w112<<30u)|(w124<<31u); }
ALWAYS_INLINE u32 v103_par_s0(u32 x){return B(x,4);}
ALWAYS_INLINE u32 v103_chk_s0(u8 na,u8 ar,u32 am0,u32 w){return (u32)((na==0u)||(B(w&am0,4)==((u32)ar&1u)));}
ALWAYS_INLINE u32 v103_par_s1(u32 x){return B(x,5)^B(x,7);}
ALWAYS_INLINE u32 v103_chk_s1(u8 na,u8 ar,u32 am0,u32 am1,u32 w){u32 ok0=(u32)((na<1u)||(v103_par_s1(w&am0)==((u32)ar&1u)));u32 ok1=(u32)((na<2u)||(v103_par_s1(w&am1)==(((u32)ar>>1u)&1u)));return ok0&ok1;}
ALWAYS_INLINE u32 v103_par_s2(u32 x){return B(x,5)^B(x,7)^B(x,8)^B(x,9);}
ALWAYS_INLINE u32 v103_chk_s2(u8 na,u8 ar,u32 am0,u32 am1,u32 w){u32 ok0=(u32)((na<1u)||(v103_par_s2(w&am0)==((u32)ar&1u)));u32 ok1=(u32)((na<2u)||(v103_par_s2(w&am1)==(((u32)ar>>1u)&1u)));return ok0&ok1;}
ALWAYS_INLINE u32 v103_par_s3(u32 x){return B(x,5)^B(x,7)^B(x,11);}
ALWAYS_INLINE u32 v103_chk_s3(u8 na,u8 ar,u32 am0,u32 w){return (u32)((na==0u)||(v103_par_s3(w&am0)==((u32)ar&1u)));}
ALWAYS_INLINE u32 v103_par_s4(u32 x){return B(x,6)^B(x,12)^B(x,14);}
ALWAYS_INLINE u32 v103_chk_s4(u8 na,u8 ar,u32 am0,u32 am1,u32 w){u32 ok0=(u32)((na<1u)||(v103_par_s4(w&am0)==((u32)ar&1u)));u32 ok1=(u32)((na<2u)||(v103_par_s4(w&am1)==(((u32)ar>>1u)&1u)));return ok0&ok1;}
ALWAYS_INLINE u32 v103_par_s5(u32 x){return B(x,5)^B(x,6)^B(x,7)^B(x,11)^B(x,12)^B(x,15)^B(x,16)^B(x,18);}
ALWAYS_INLINE u32 v103_chk_s5(u8 na,u8 ar,u32 am0,u32 am1,u32 w){u32 ok0=(u32)((na<1u)||(v103_par_s5(w&am0)==((u32)ar&1u)));u32 ok1=(u32)((na<2u)||(v103_par_s5(w&am1)==(((u32)ar>>1u)&1u)));return ok0&ok1;}
ALWAYS_INLINE u32 v103_par_s6(u32 x){return B(x,5)^B(x,7)^B(x,11)^B(x,15)^B(x,18)^B(x,19)^B(x,20);}
ALWAYS_INLINE u32 v103_chk_s6(u8 na,u8 ar,u32 am0,u32 am1,u32 w){u32 ok0=(u32)((na<1u)||(v103_par_s6(w&am0)==((u32)ar&1u)));u32 ok1=(u32)((na<2u)||(v103_par_s6(w&am1)==(((u32)ar>>1u)&1u)));return ok0&ok1;}
ALWAYS_INLINE u32 v103_par_s7(u32 x){return B(x,5)^B(x,6)^B(x,7)^B(x,12)^B(x,20)^B(x,22)^B(x,23);}
ALWAYS_INLINE u32 v103_chk_s7(u8 na,u8 ar,u32 am0,u32 am1,u32 w){u32 ok0=(u32)((na<1u)||(v103_par_s7(w&am0)==((u32)ar&1u)));u32 ok1=(u32)((na<2u)||(v103_par_s7(w&am1)==(((u32)ar>>1u)&1u)));return ok0&ok1;}
ALWAYS_INLINE u32 v103_par_s8(u32 x){return B(x,5)^B(x,7)^B(x,9)^B(x,10)^B(x,22)^B(x,24)^B(x,25)^B(x,26);}
ALWAYS_INLINE u32 v103_chk_s8(u8 na,u8 ar,u32 am0,u32 am1,u32 w){u32 ok0=(u32)((na<1u)||(v103_par_s8(w&am0)==((u32)ar&1u)));u32 ok1=(u32)((na<2u)||(v103_par_s8(w&am1)==(((u32)ar>>1u)&1u)));return ok0&ok1;}
#undef B


LOCAL_NOINLINE void v103_load_hs_one(r42_v8b_hs_t*q,const r42_v7_sib_t*p){
u32 cg=p->CGIV,m=p->M54X,nb=~p->CH54B,x=p->CH54X,c6=p->C6B+2u; q->g=cg;q->m=m;q->x=x;q->k=c6;q->klo=c6^((~nb)^(x&cg)); q->d=p->D6;q->e=p->C7B;q->f=p->D7;q->sh=p->SH; u32 gi0=cg&1u,nb0=(nb&1u)^1u,x0=x&1u,c60=c6&1u,m0=m&1u; u32 t0_0=c60+(nb0^(x0&gi0)),t0_1=c60+m0+(nb0^(x0&(1u^gi0))); q->b0_k=(u8)((t0_0&1u)|(((t0_0^t0_1)&1u)<<1u)|(((t0_0>>1u)&1u)<<2u)|((((t0_0>>1u)^(t0_1>>1u))&1u)<<3u)); q->a0=p->F6_AM[0];q->a2=p->F6_AM[2];q->a3=p->F6_AM[3];q->a4=p->F6_AM[4];q->a5=p->F6_AM[5];
q->a6=p->F6_AM[6];q->a8=p->F6_AM[8];q->a9=p->F6_AM[9];q->a10=p->F6_AM[10];q->a11=p->F6_AM[11]; q->a12=p->F6_AM[12];q->a13=p->F6_AM[13];q->a14=p->F6_AM[14];q->a15=p->F6_AM[15];q->a16=p->F6_AM[16];q->a17=p->F6_AM[17]; q->n0=p->F6_NA[0];q->n1=p->F6_NA[1];q->n2=p->F6_NA[2];q->n3=p->F6_NA[3];q->n4=p->F6_NA[4];q->n5=p->F6_NA[5];q->n6=p->F6_NA[6];q->n7=p->F6_NA[7];q->n8=p->F6_NA[8];
q->r0=p->F6_AR[0];q->r1=p->F6_AR[1];q->r2=p->F6_AR[2];q->r3=p->F6_AR[3];q->r4=p->F6_AR[4];q->r5=p->F6_AR[5];q->r6=p->F6_AR[6];q->r7=p->F6_AR[7];q->r8=p->F6_AR[8]; q->pad=0u; }
LOCAL_NOINLINE void v10_1_load_hs_all(void){
#define _R8(M) M(0)M(1)M(2)M(3)M(4)M(5)M(6)M(7)
#define _LHS0L(I) v103_load_hs_one(&g_hs0.lo.h##I,&g_pool_s0.lo.s##I);
#define _LHS0H(I) v103_load_hs_one(&g_hs0.hi.h##I,&g_pool_s0.hi.s##I);
#define _LHS1L(I) v103_load_hs_one(&g_hs1.lo.h##I,&g_pool_s1.lo.s##I);
#define _LHS1H(I) v103_load_hs_one(&g_hs1.hi.h##I,&g_pool_s1.hi.s##I);
#define _LHS2L(I) v103_load_hs_one(&g_hs2.lo.h##I,&g_pool_s2.lo.s##I);
#define _LHS2H(I) v103_load_hs_one(&g_hs2.hi.h##I,&g_pool_s2.hi.s##I);
#define _LHS3L(I) v103_load_hs_one(&g_hs3.lo.h##I,&g_pool_s3.lo.s##I);
#define _LHS3H(I) v103_load_hs_one(&g_hs3.hi.h##I,&g_pool_s3.hi.s##I);
_R8(_LHS0L)_R8(_LHS0H)_R8(_LHS1L)_R8(_LHS1H)_R8(_LHS2L)_R8(_LHS2H)_R8(_LHS3L)_R8(_LHS3H)
#undef _R8
#undef _LHS0L
#undef _LHS0H
#undef _LHS1L
#undef _LHS1H
#undef _LHS2L
#undef _LHS2H
#undef _LHS3L
#undef _LHS3H
}
ALWAYS_INLINE u32 v103_w6_s34_step(u32 a3,u32 a_w,const r42_v8b_hs_t*h,v103_w6_st_t*w){
v103_p2_ring_tick(&g_p2_rlo_w2,&g_p2_rhi_w2,&g_p2_hc_w2,g_p2_cap_w2);if(g_p2_stop)return 0u;
v103_w6_s3(a3,a_w,h,w);if(!v103_chk_s3(h->n3,h->r3,h->a6,w->w6))return 0u;
v103_p2_ring_tick(&g_p2_rlo_w3,&g_p2_rhi_w3,&g_p2_hc_w3,g_p2_cap_w3);if(g_p2_stop)return 0u;
v103_w6_s4(a3,a_w,h,w);return v103_chk_s4(h->n4,h->r4,h->a8,h->a9,w->w6); }
LOCAL_NOINLINE u32 v103_dc8_bank8_s04(u32 a3,u32 a_w,const r42_hs8_t*hs,v103_w6_st8_t*st,u32 lim){
u32 act=0u;
#define _D8_B(I) if(I##u<lim&&!g_p2_stop){const r42_v8b_hs_t*h=&hs->h##I;v103_w6_st_t w={0u,0u,0u,0u,0u};v103_w6_s0(a3,a_w,h,&w);if(v103_chk_s0(h->n0,h->r0,h->a0,w.w6)){v103_p2_ring_tick(&g_p2_rlo_w0,&g_p2_rhi_w0,&g_p2_hc_w0,g_p2_cap_w0);if(!g_p2_stop){v103_w6_s1(a3,a_w,h,&w);if(v103_chk_s1(h->n1,h->r1,h->a2,h->a3,w.w6)){v103_p2_ring_tick(&g_p2_rlo_w1,&g_p2_rhi_w1,&g_p2_hc_w1,g_p2_cap_w1);if(!g_p2_stop){v103_w6_s2(a3,a_w,h,&w);if(v103_chk_s2(h->n2,h->r2,h->a4,h->a5,w.w6)){if(v103_w6_s34_step(a3,a_w,h,&w)){st->s##I=w;act|=(1u<<I##u);}}}}}}}
_D8_B(0)_D8_B(1)_D8_B(2)_D8_B(3)_D8_B(4)_D8_B(5)_D8_B(6)_D8_B(7)
#undef _D8_B
return act; }
#define _B8_STEP(STG,WIDX,A0,A1) LOCAL_NOINLINE u32 v103_dc8_b8_s##STG(u32 act,u32 a3,u32 a_w,const r42_hs8_t*hs,v103_w6_st8_t*st){ \
  u32 out=0u; \
  if((act&1u)&&!g_p2_stop){v103_p2_ring_tick(&g_p2_rlo_w##WIDX,&g_p2_rhi_w##WIDX,&g_p2_hc_w##WIDX,g_p2_cap_w##WIDX);if(!g_p2_stop){v103_w6_s##STG(a3,a_w,&hs->h0,&st->s0);if(v103_chk_s##STG(hs->h0.n##STG,hs->h0.r##STG,hs->h0.A0,hs->h0.A1,st->s0.w6))out|=1u;}} \
  if((act&2u)&&!g_p2_stop){v103_p2_ring_tick(&g_p2_rlo_w##WIDX,&g_p2_rhi_w##WIDX,&g_p2_hc_w##WIDX,g_p2_cap_w##WIDX);if(!g_p2_stop){v103_w6_s##STG(a3,a_w,&hs->h1,&st->s1);if(v103_chk_s##STG(hs->h1.n##STG,hs->h1.r##STG,hs->h1.A0,hs->h1.A1,st->s1.w6))out|=2u;}} \
  if((act&4u)&&!g_p2_stop){v103_p2_ring_tick(&g_p2_rlo_w##WIDX,&g_p2_rhi_w##WIDX,&g_p2_hc_w##WIDX,g_p2_cap_w##WIDX);if(!g_p2_stop){v103_w6_s##STG(a3,a_w,&hs->h2,&st->s2);if(v103_chk_s##STG(hs->h2.n##STG,hs->h2.r##STG,hs->h2.A0,hs->h2.A1,st->s2.w6))out|=4u;}} \
  if((act&8u)&&!g_p2_stop){v103_p2_ring_tick(&g_p2_rlo_w##WIDX,&g_p2_rhi_w##WIDX,&g_p2_hc_w##WIDX,g_p2_cap_w##WIDX);if(!g_p2_stop){v103_w6_s##STG(a3,a_w,&hs->h3,&st->s3);if(v103_chk_s##STG(hs->h3.n##STG,hs->h3.r##STG,hs->h3.A0,hs->h3.A1,st->s3.w6))out|=8u;}} \
  if((act&16u)&&!g_p2_stop){v103_p2_ring_tick(&g_p2_rlo_w##WIDX,&g_p2_rhi_w##WIDX,&g_p2_hc_w##WIDX,g_p2_cap_w##WIDX);if(!g_p2_stop){v103_w6_s##STG(a3,a_w,&hs->h4,&st->s4);if(v103_chk_s##STG(hs->h4.n##STG,hs->h4.r##STG,hs->h4.A0,hs->h4.A1,st->s4.w6))out|=16u;}} \
  if((act&32u)&&!g_p2_stop){v103_p2_ring_tick(&g_p2_rlo_w##WIDX,&g_p2_rhi_w##WIDX,&g_p2_hc_w##WIDX,g_p2_cap_w##WIDX);if(!g_p2_stop){v103_w6_s##STG(a3,a_w,&hs->h5,&st->s5);if(v103_chk_s##STG(hs->h5.n##STG,hs->h5.r##STG,hs->h5.A0,hs->h5.A1,st->s5.w6))out|=32u;}} \
  if((act&64u)&&!g_p2_stop){v103_p2_ring_tick(&g_p2_rlo_w##WIDX,&g_p2_rhi_w##WIDX,&g_p2_hc_w##WIDX,g_p2_cap_w##WIDX);if(!g_p2_stop){v103_w6_s##STG(a3,a_w,&hs->h6,&st->s6);if(v103_chk_s##STG(hs->h6.n##STG,hs->h6.r##STG,hs->h6.A0,hs->h6.A1,st->s6.w6))out|=64u;}} \
  if((act&128u)&&!g_p2_stop){v103_p2_ring_tick(&g_p2_rlo_w##WIDX,&g_p2_rhi_w##WIDX,&g_p2_hc_w##WIDX,g_p2_cap_w##WIDX);if(!g_p2_stop){v103_w6_s##STG(a3,a_w,&hs->h7,&st->s7);if(v103_chk_s##STG(hs->h7.n##STG,hs->h7.r##STG,hs->h7.A0,hs->h7.A1,st->s7.w6))out|=128u;}} \
  return out;}
_B8_STEP(5,4,a10,a11)
_B8_STEP(6,5,a12,a13)
_B8_STEP(7,6,a14,a15)
_B8_STEP(8,7,a16,a17)
#undef _B8_STEP
LOCAL_NOINLINE u32 v103_dc8_b8_s9(u32 act,const blk16_t*b0,u32 w15,u32 a3,u32 a_w,const r42_hs8_t*hs,v103_w6_st8_t*st,const r42_sib8_t*sb){
#define _B8_F(I) if((act&(1u<<I##u))&&!g_p2_stop){v103_p2_ring_tick(&g_p2_rlo_w8,&g_p2_rhi_w8,&g_p2_hc_w8,g_p2_cap_w8);if(!g_p2_stop){v103_w6_s9(a3,a_w,&hs->h##I,&st->s##I);if(s0(st->s##I.w6+hs->h##I.d)==(s0(st->s##I.w6)+R42_NEG_DW14)){if(r42_v7_t8_post_f6_c(b0,w15,a3,hs->h##I.e,hs->h##I.f,hs->h##I.sh,&sb->s##I))return 1u;}}}
_B8_F(0)_B8_F(1)_B8_F(2)_B8_F(3)_B8_F(4)_B8_F(5)_B8_F(6)_B8_F(7)
#undef _B8_F
return 0u; }
LOCAL_NOINLINE u32 r42_v8b_eval_lane_dc8(const blk16_t*b0,const d4_out_t*in){
if(g_p2_stop)return 0u;
u32 nb=g_pool_nb,a_w=in->a; v103_a3_st_t ast={0u,0u,0u,0u,0u}; v103_a3_s0(in,&ast);v103_a3_s1(in,&ast);v103_a3_s2(in,&ast);v103_a3_s3(in,&ast);v103_a3_s4(in,&ast); u32 lim0=(nb<16u)?nb:16u,lim1=(nb>16u)?((nb<32u)?(nb-16u):16u):0u; u32 lim2=(nb>32u)?((nb<48u)?(nb-32u):16u):0u,lim3=(nb>48u)?(nb-48u):0u;
u32 act0=v103_dc8_bank8_s04(ast.a3,a_w,&g_hs0.lo,&g_dc8_0.lo,(lim0<8u)?lim0:8u);
if(lim0>8u&&!g_p2_stop)act0|=v103_dc8_bank8_s04(ast.a3,a_w,&g_hs0.hi,&g_dc8_0.hi,lim0-8u)<<8u;
u32 act1=(lim1>0u&&!g_p2_stop)?v103_dc8_bank8_s04(ast.a3,a_w,&g_hs1.lo,&g_dc8_1.lo,(lim1<8u)?lim1:8u):0u;
if(lim1>8u&&!g_p2_stop)act1|=v103_dc8_bank8_s04(ast.a3,a_w,&g_hs1.hi,&g_dc8_1.hi,lim1-8u)<<8u;
u32 act2=(lim2>0u&&!g_p2_stop)?v103_dc8_bank8_s04(ast.a3,a_w,&g_hs2.lo,&g_dc8_2.lo,(lim2<8u)?lim2:8u):0u;
if(lim2>8u&&!g_p2_stop)act2|=v103_dc8_bank8_s04(ast.a3,a_w,&g_hs2.hi,&g_dc8_2.hi,lim2-8u)<<8u;
u32 act3=(lim3>0u&&!g_p2_stop)?v103_dc8_bank8_s04(ast.a3,a_w,&g_hs3.lo,&g_dc8_3.lo,(lim3<8u)?lim3:8u):0u;
if(lim3>8u&&!g_p2_stop)act3|=v103_dc8_bank8_s04(ast.a3,a_w,&g_hs3.hi,&g_dc8_3.hi,lim3-8u)<<8u;
if(g_p2_stop||((act0|act1|act2|act3)==0u))return 0u;
v103_p2_ring_tick(&g_p2_rlo_a4,&g_p2_rhi_a4,&g_p2_hc_a4,g_p2_cap_a4);if(g_p2_stop)return 0u;
v103_a3_s5(in,&ast);u32 a3=ast.a3;
if(act0){if(act0&0xFFu){u32 r_=v103_dc8_b8_s5(act0&0xFFu,a3,a_w,&g_hs0.lo,&g_dc8_0.lo);act0=(act0&~0xFFu)|r_;if(g_p2_stop)return 0u;}if(act0>>8u){u32 r_=v103_dc8_b8_s5(act0>>8u,a3,a_w,&g_hs0.hi,&g_dc8_0.hi);act0=(act0&0xFFu)|(r_<<8u);if(g_p2_stop)return 0u;}}
if(act1){if(act1&0xFFu){u32 r_=v103_dc8_b8_s5(act1&0xFFu,a3,a_w,&g_hs1.lo,&g_dc8_1.lo);act1=(act1&~0xFFu)|r_;if(g_p2_stop)return 0u;}if(act1>>8u){u32 r_=v103_dc8_b8_s5(act1>>8u,a3,a_w,&g_hs1.hi,&g_dc8_1.hi);act1=(act1&0xFFu)|(r_<<8u);if(g_p2_stop)return 0u;}}
if(act2){if(act2&0xFFu){u32 r_=v103_dc8_b8_s5(act2&0xFFu,a3,a_w,&g_hs2.lo,&g_dc8_2.lo);act2=(act2&~0xFFu)|r_;if(g_p2_stop)return 0u;}if(act2>>8u){u32 r_=v103_dc8_b8_s5(act2>>8u,a3,a_w,&g_hs2.hi,&g_dc8_2.hi);act2=(act2&0xFFu)|(r_<<8u);if(g_p2_stop)return 0u;}}
if(act3){if(act3&0xFFu){u32 r_=v103_dc8_b8_s5(act3&0xFFu,a3,a_w,&g_hs3.lo,&g_dc8_3.lo);act3=(act3&~0xFFu)|r_;if(g_p2_stop)return 0u;}if(act3>>8u){u32 r_=v103_dc8_b8_s5(act3>>8u,a3,a_w,&g_hs3.hi,&g_dc8_3.hi);act3=(act3&0xFFu)|(r_<<8u);if(g_p2_stop)return 0u;}}
if((act0|act1|act2|act3)==0u)return 0u;
v103_p2_ring_tick(&g_p2_rlo_a5,&g_p2_rhi_a5,&g_p2_hc_a5,g_p2_cap_a5);if(g_p2_stop)return 0u;
v103_a3_s6(in,&ast);a3=ast.a3;
if(act0){if(act0&0xFFu){u32 r_=v103_dc8_b8_s6(act0&0xFFu,a3,a_w,&g_hs0.lo,&g_dc8_0.lo);act0=(act0&~0xFFu)|r_;if(g_p2_stop)return 0u;}if(act0>>8u){u32 r_=v103_dc8_b8_s6(act0>>8u,a3,a_w,&g_hs0.hi,&g_dc8_0.hi);act0=(act0&0xFFu)|(r_<<8u);if(g_p2_stop)return 0u;}}
if(act1){if(act1&0xFFu){u32 r_=v103_dc8_b8_s6(act1&0xFFu,a3,a_w,&g_hs1.lo,&g_dc8_1.lo);act1=(act1&~0xFFu)|r_;if(g_p2_stop)return 0u;}if(act1>>8u){u32 r_=v103_dc8_b8_s6(act1>>8u,a3,a_w,&g_hs1.hi,&g_dc8_1.hi);act1=(act1&0xFFu)|(r_<<8u);if(g_p2_stop)return 0u;}}
if(act2){if(act2&0xFFu){u32 r_=v103_dc8_b8_s6(act2&0xFFu,a3,a_w,&g_hs2.lo,&g_dc8_2.lo);act2=(act2&~0xFFu)|r_;if(g_p2_stop)return 0u;}if(act2>>8u){u32 r_=v103_dc8_b8_s6(act2>>8u,a3,a_w,&g_hs2.hi,&g_dc8_2.hi);act2=(act2&0xFFu)|(r_<<8u);if(g_p2_stop)return 0u;}}
if(act3){if(act3&0xFFu){u32 r_=v103_dc8_b8_s6(act3&0xFFu,a3,a_w,&g_hs3.lo,&g_dc8_3.lo);act3=(act3&~0xFFu)|r_;if(g_p2_stop)return 0u;}if(act3>>8u){u32 r_=v103_dc8_b8_s6(act3>>8u,a3,a_w,&g_hs3.hi,&g_dc8_3.hi);act3=(act3&0xFFu)|(r_<<8u);if(g_p2_stop)return 0u;}}
if((act0|act1|act2|act3)==0u)return 0u;
v103_p2_ring_tick(&g_p2_rlo_a6,&g_p2_rhi_a6,&g_p2_hc_a6,g_p2_cap_a6);if(g_p2_stop)return 0u;
v103_a3_s7(in,&ast);a3=ast.a3;
if(act0){if(act0&0xFFu){u32 r_=v103_dc8_b8_s7(act0&0xFFu,a3,a_w,&g_hs0.lo,&g_dc8_0.lo);act0=(act0&~0xFFu)|r_;if(g_p2_stop)return 0u;}if(act0>>8u){u32 r_=v103_dc8_b8_s7(act0>>8u,a3,a_w,&g_hs0.hi,&g_dc8_0.hi);act0=(act0&0xFFu)|(r_<<8u);if(g_p2_stop)return 0u;}}
if(act1){if(act1&0xFFu){u32 r_=v103_dc8_b8_s7(act1&0xFFu,a3,a_w,&g_hs1.lo,&g_dc8_1.lo);act1=(act1&~0xFFu)|r_;if(g_p2_stop)return 0u;}if(act1>>8u){u32 r_=v103_dc8_b8_s7(act1>>8u,a3,a_w,&g_hs1.hi,&g_dc8_1.hi);act1=(act1&0xFFu)|(r_<<8u);if(g_p2_stop)return 0u;}}
if(act2){if(act2&0xFFu){u32 r_=v103_dc8_b8_s7(act2&0xFFu,a3,a_w,&g_hs2.lo,&g_dc8_2.lo);act2=(act2&~0xFFu)|r_;if(g_p2_stop)return 0u;}if(act2>>8u){u32 r_=v103_dc8_b8_s7(act2>>8u,a3,a_w,&g_hs2.hi,&g_dc8_2.hi);act2=(act2&0xFFu)|(r_<<8u);if(g_p2_stop)return 0u;}}
if(act3){if(act3&0xFFu){u32 r_=v103_dc8_b8_s7(act3&0xFFu,a3,a_w,&g_hs3.lo,&g_dc8_3.lo);act3=(act3&~0xFFu)|r_;if(g_p2_stop)return 0u;}if(act3>>8u){u32 r_=v103_dc8_b8_s7(act3>>8u,a3,a_w,&g_hs3.hi,&g_dc8_3.hi);act3=(act3&0xFFu)|(r_<<8u);if(g_p2_stop)return 0u;}}
if((act0|act1|act2|act3)==0u)return 0u;
v103_p2_ring_tick(&g_p2_rlo_a7,&g_p2_rhi_a7,&g_p2_hc_a7,g_p2_cap_a7);if(g_p2_stop)return 0u;
v103_a3_s8(in,&ast);a3=ast.a3;
if(act0){if(act0&0xFFu){u32 r_=v103_dc8_b8_s8(act0&0xFFu,a3,a_w,&g_hs0.lo,&g_dc8_0.lo);act0=(act0&~0xFFu)|r_;if(g_p2_stop)return 0u;}if(act0>>8u){u32 r_=v103_dc8_b8_s8(act0>>8u,a3,a_w,&g_hs0.hi,&g_dc8_0.hi);act0=(act0&0xFFu)|(r_<<8u);if(g_p2_stop)return 0u;}}
if(act1){if(act1&0xFFu){u32 r_=v103_dc8_b8_s8(act1&0xFFu,a3,a_w,&g_hs1.lo,&g_dc8_1.lo);act1=(act1&~0xFFu)|r_;if(g_p2_stop)return 0u;}if(act1>>8u){u32 r_=v103_dc8_b8_s8(act1>>8u,a3,a_w,&g_hs1.hi,&g_dc8_1.hi);act1=(act1&0xFFu)|(r_<<8u);if(g_p2_stop)return 0u;}}
if(act2){if(act2&0xFFu){u32 r_=v103_dc8_b8_s8(act2&0xFFu,a3,a_w,&g_hs2.lo,&g_dc8_2.lo);act2=(act2&~0xFFu)|r_;if(g_p2_stop)return 0u;}if(act2>>8u){u32 r_=v103_dc8_b8_s8(act2>>8u,a3,a_w,&g_hs2.hi,&g_dc8_2.hi);act2=(act2&0xFFu)|(r_<<8u);if(g_p2_stop)return 0u;}}
if(act3){if(act3&0xFFu){u32 r_=v103_dc8_b8_s8(act3&0xFFu,a3,a_w,&g_hs3.lo,&g_dc8_3.lo);act3=(act3&~0xFFu)|r_;if(g_p2_stop)return 0u;}if(act3>>8u){u32 r_=v103_dc8_b8_s8(act3>>8u,a3,a_w,&g_hs3.hi,&g_dc8_3.hi);act3=(act3&0xFFu)|(r_<<8u);if(g_p2_stop)return 0u;}}
if((act0|act1|act2|act3)==0u)return 0u;
v103_p2_ring_tick(&g_p2_rlo_a8,&g_p2_rhi_a8,&g_p2_hc_a8,g_p2_cap_a8);if(g_p2_stop)return 0u;
v103_a3_s9(in,&ast);a3=ast.a3;
if(act0){if(act0&0xFFu){if(v103_dc8_b8_s9(act0&0xFFu,b0,in->w15,a3,a_w,&g_hs0.lo,&g_dc8_0.lo,&g_pool_s0.lo))return 1u;if(g_p2_stop)return 0u;}if(act0>>8u){if(v103_dc8_b8_s9(act0>>8u,b0,in->w15,a3,a_w,&g_hs0.hi,&g_dc8_0.hi,&g_pool_s0.hi))return 1u;if(g_p2_stop)return 0u;}}
if(act1){if(act1&0xFFu){if(v103_dc8_b8_s9(act1&0xFFu,b0,in->w15,a3,a_w,&g_hs1.lo,&g_dc8_1.lo,&g_pool_s1.lo))return 1u;if(g_p2_stop)return 0u;}if(act1>>8u){if(v103_dc8_b8_s9(act1>>8u,b0,in->w15,a3,a_w,&g_hs1.hi,&g_dc8_1.hi,&g_pool_s1.hi))return 1u;if(g_p2_stop)return 0u;}}
if(act2){if(act2&0xFFu){if(v103_dc8_b8_s9(act2&0xFFu,b0,in->w15,a3,a_w,&g_hs2.lo,&g_dc8_2.lo,&g_pool_s2.lo))return 1u;if(g_p2_stop)return 0u;}if(act2>>8u){if(v103_dc8_b8_s9(act2>>8u,b0,in->w15,a3,a_w,&g_hs2.hi,&g_dc8_2.hi,&g_pool_s2.hi))return 1u;if(g_p2_stop)return 0u;}}
if(act3){if(act3&0xFFu){if(v103_dc8_b8_s9(act3&0xFFu,b0,in->w15,a3,a_w,&g_hs3.lo,&g_dc8_3.lo,&g_pool_s3.lo))return 1u;if(g_p2_stop)return 0u;}if(act3>>8u){if(v103_dc8_b8_s9(act3>>8u,b0,in->w15,a3,a_w,&g_hs3.hi,&g_dc8_3.hi,&g_pool_s3.hi))return 1u;if(g_p2_stop)return 0u;}}
return 0u; }

LOCAL_NOINLINE u32 run_window_r42(void){
u32 _c0=g_p2_b0_c0+1u,_cy0=(u32)(_c0==0u),_c1=g_p2_b0_c1+_cy0,_cy1=_cy0&(u32)(_c1==0u),_c2=g_p2_b0_c2+_cy1; g_p2_b0_c0=_c0;g_p2_b0_c1=_c1;g_p2_b0_c2=_c2;
for(u32 wi=0u;wi<R42_W14_ITERS&&g_macro_n_f67<g_p2_cap_f67&&!g_p2_stop;wi++){
u32 f14=g_p2_b0_c3+wi;if(f14==0u)f14=0x42696942u; u32 bw[16];dv4_init_b0(_c0,_c1,_c2,f14,&bw[0],&bw[1],&bw[2],&bw[3],&bw[4],&bw[5],&bw[6],&bw[7],&bw[8],&bw[9],&bw[10],&bw[11],&bw[12],&bw[13],&bw[14],&bw[15]); blk16_t b0;for(u32 j=0u;j<15u;j++)b0.w[j]=bw[j];b0.w[15]=0u; d4_bh_t bh;dv4_make_bh(bw,&bh);d4_sh_t sh;d4_gray_t gs;d4_out_t _out;
for(u32 gi=0u;gi<R42_DC7_LOOP_ITERS&&!g_p2_stop;gi++){
dv4_gray1024_update(&bh,gi,&sh,&gs);
DV4_EVAL_64LANES(&bh,&sh,&gs,_out,{if(r42_v8b_eval_lane_dc8(&b0,&_out))return 1u;});
}
}
return 0u; }
LOCAL_NOINLINE u32 phase2_online_r42(void){
if(g_pool_nb==0u||g_as_t_stop>=R42_AS_CHUNKS)return 0u;
u32 bi=g_pool_bi,rem=R42_AS_CHUNKS-g_as_t_stop;
g_p2_cap_f67=R42_P2_CAP_F67[bi]; g_p2_cap_a4=R42_P2_CAP_A4[bi];g_p2_cap_a5=R42_P2_CAP_A5[bi];g_p2_cap_a6=R42_P2_CAP_A6[bi];g_p2_cap_a7=R42_P2_CAP_A7[bi];g_p2_cap_a8=R42_P2_CAP_A8[bi]; g_p2_cap_w0=R42_P2_CAP_W0[bi];g_p2_cap_w1=R42_P2_CAP_W1[bi];g_p2_cap_w2=R42_P2_CAP_W2[bi];g_p2_cap_w3=R42_P2_CAP_W3[bi]; g_p2_cap_w4=R42_P2_CAP_W4[bi];g_p2_cap_w5=R42_P2_CAP_W5[bi];g_p2_cap_w6=R42_P2_CAP_W6[bi];g_p2_cap_w7=R42_P2_CAP_W7[bi];g_p2_cap_w8=R42_P2_CAP_W8[bi];
u64 rem_w2=0ULL,rem_w1=0ULL,rem_w0=0ULL;
for(u32 r=0u;r<rem;r++){u64 n0=rem_w0+R42_DB_W0,cy0=(u64)(n0<rem_w0),t1=rem_w1+R42_DB_W1,cy1a=(u64)(t1<rem_w1),n1=t1+cy0,cy1b=(u64)(n1<t1);rem_w0=n0;rem_w1=n1;rem_w2+=R42_DB_W2+cy1a+cy1b;}
v103_div192_64(rem_w2,rem_w1,rem_w0,R42_P2_M_INT[bi],&g_p2_gm_hi,&g_p2_gm_lo);
v10_1_load_hs_all();
turboshake128_block_1344(); g_p2_b0_c0=(u32)g_ts_0;g_p2_b0_c1=(u32)(g_ts_0>>32u);g_p2_b0_c2=(u32)g_ts_1;g_p2_b0_c3=(u32)(g_ts_1>>32u); g_r42_found=0u; u64 mhi=0ULL,mlo=0ULL;
while(mhi<g_p2_gm_hi||(mhi==g_p2_gm_hi&&mlo<g_p2_gm_lo)){
g_macro_n_f67=g_macro_n_w16=g_macro_n_g1=0ULL;g_p2_stop=0u; g_p2_rlo_a4=g_p2_rlo_a5=g_p2_rlo_a6=g_p2_rlo_a7=g_p2_rlo_a8=1ULL; g_p2_rhi_a4=g_p2_rhi_a5=g_p2_rhi_a6=g_p2_rhi_a7=g_p2_rhi_a8=1ULL; g_p2_hc_a4=g_p2_hc_a5=g_p2_hc_a6=g_p2_hc_a7=g_p2_hc_a8=0ULL; g_p2_rlo_w0=g_p2_rlo_w1=g_p2_rlo_w2=g_p2_rlo_w3=g_p2_rlo_w4=g_p2_rlo_w5=g_p2_rlo_w6=g_p2_rlo_w7=g_p2_rlo_w8=1ULL; g_p2_rhi_w0=g_p2_rhi_w1=g_p2_rhi_w2=g_p2_rhi_w3=g_p2_rhi_w4=g_p2_rhi_w5=g_p2_rhi_w6=g_p2_rhi_w7=g_p2_rhi_w8=1ULL;
g_p2_hc_w0=g_p2_hc_w1=g_p2_hc_w2=g_p2_hc_w3=g_p2_hc_w4=g_p2_hc_w5=g_p2_hc_w6=g_p2_hc_w7=g_p2_hc_w8=0ULL;
for(u32 k=0u;k<R42_K_MACRO&&g_macro_n_f67<g_p2_cap_f67&&!g_p2_stop;k++){if(run_window_r42())return 1u;}
mlo++;if(!mlo)mhi++; }
return 0u; }
u32 r42_dw7z_32br_attack(u32 coins0,u32 coins1,u32 coins2,u32 coins3,u32 coins4,u32 coins5,u32 coins6,u32 coins7){
preprocess_derive_05fe_constants();
turboshake128_init_coins(coins0,coins1,coins2,coins3,coins4,coins5,coins6,coins7);
g_ncores=0u;g_r42_found=0u;g_v7_nsib=0u;g_v7_has_d7_0=0u;g_p1_dw12=R42_DW12;g_p1_w17_ref=0x448f88a1u;g_p1_ci=0u;
if(!phase1_collect_routeB_cores())return 0u;
return phase2_online_r42();
}
typedef char _c99_chk_cfg[(R42_MAX_CORES==12u&&R42_NSH==7u&&R42_TSH_LEN==224u&&R42_V7_CUT3_M==64u&&R42_POOL_MAX==64u&&R42_CAND_SIB_CAP==256u&&R42_V7_CFG==4u&&R42_V7_MODE1_K==76u)?1:-1]; typedef char _c99_chk_p12[(sizeof(g_arena.p12)<=sizeof(g_arena.p0))?1:-1];
```
