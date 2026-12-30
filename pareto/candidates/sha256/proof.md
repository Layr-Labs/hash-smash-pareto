# Clean-Room SHA-256 r=39 Double-Claw v2b (Hardened, `collision-gates-v3`, `mem=20`)
## 1. Executive Summary
- Target: `sha256-r39-prefix-v1` (`ordinary-collision`, `collision-gates-v3`, `--addressed-memory`, `success_probability=0.39`).
- Claimed `time_log2`: `77.379936298316` (`-0.162525 b` vs `sha256-r39` baseline `77.542461172441`), `memory_log2_bytes=20`, `nonuniform_advice_log2_bytes=9` (`248 B <= 512 B`). Program-enforced cap rows: `int16_xor` (`13,312 * 11,088` exact), `fl_buf_write_lo`, `fl_buf_write_hi`, `preproc_disc_cd_mem`. Scaled `worst_case` rows (`H9-internal-subcount-scale`, `score-critical`): `int1_xor`, `int8_xor`, `int32_add`, `DC-1`.
- Named constants: `D_39=59073`, `N_39=67133`, `W_CV=4096`, `G_WIN=199674639350722364`, `CAP_PUSH=212992`, `CAP_FL=13312`, `CAP_CLAW=75776`, `CAP_S3KP=458752`, `CAP_S3NODES=61865925`, `CAP_S3REP=61865925`, `CAP_F10=9216`, `CAP_S18=1280`, `CAP_G1=32`, `CALL_RET=1085`, `CD_LIM=2^50`, `APPC_AB=14`.
- `B_win_cap=58146749701`, `exit_serial_carry=26094`, `B_pre=5951528391992132835369210`, `B_total=11616382804355890585886408468`.
- `r39_w2_pkg_v2.c` SHA-256: `f239854af352d26e586bd2bc9eda8180df9ad697ba5f75f1ff5aac76a138c6bb` (`98,842 B`, `plain_static=0`, `static_inline=71`, `extern=2`).
- `r39_appc_v2b.c` SHA-256: `1bcd3b90734f132d0fe7b44fe6cb5cb4fefe63e4c111bb98af0d642c913cb0b4` (`4,887 B`, `plain_static=0`, `static_inline=7`, `extern=2`).
## 2. Target, Relation & Scope Caveats
- Relation: standard-IV 39-round SHA-256 ordinary collision (`m0 != m1`, FIPS-180-4 padding, `digest_39(m0) == digest_39(m1)`).
- Message structure: 128-byte 2-block messages (`B0 || M0` vs `B0 || M1`), Block-1 differential `(DW8..DW12) = (0x80000000, 0xeeffe000, 0x80000000, 0xebfbc9a8, 0xffdfd000)`.
- Online randomness (`H1-indep-draws`, model assumption with no experiment): 2 calls to `independent_uniform_random256` per window (`0 g/draw` for draws; `CALL_RET=1085` billed per call site). Per the cost model: "A seeded experiment is reproducibility evidence; its deterministic seed expansion does not establish independent ideal random coins for the full attack."
- Panel provenance: participant-produced `n=2,048` SW panel (`W_CV=4096`, `master_seed=0x39a2b7c4d5e6f102`, `csv_sha256=6312a5e645594b502785945dc0368ca61bab089e3cd16fb1b7bed7e2d182198f`, `aborts=0`, `holdout_nonce=null`).
- Experiment event schema note: `python-message-pairs-v1` only permits `full-collision` or `digest-xor-mask` in `event.kind`; the four declared scripts are diagnostic observations-only verifiers (`null` message pairs with assertions and bounded `observations`, `python3 -I`, `PYTHONHASHSEED=0==1`), not standard-IV 39R collision generators.
- Preprocessing disclosure: `r39_appc_v2b.c` verifies the `248 B` `O=18` spine advice unconditionally via `r39_appc_verify_o18()` (zero fuel stub); `r39_appc_discover_o18_bound()` is a conservative offline `CD=2^50` upper-bound cost envelope (`ab=14`, `524,288 B` workspace), not an executed search.
- Cap coverage caveat: `s1_pushes`, `s1_flushes`, `claws`, `s3_kp_calls`, `s3_a3_nodes` (`LFSR-10`), `s3_replay_steps` (`LFSR-10`), `f10_hits`, and `s17_hits` are all runtime-enforced in C. Internal short-circuit sub-counts inside `w2_drain_mc0` and `w2_sweep_claw` (`ok_A/B`, `ok_mask`, `ok19`, `ok24`, `a28`, `dt_car`) use exact `SW 0..3` per-event counts scaled by `CAP_FL`/`SC_CL`/`SC_S17` plus explicit `AUDIT_PAD` and `250M` extra WE-mux pad (`H9-internal-subcount-scale`, `score-critical`).
## 3. Online Categories & Formulas (Named Constants)
- `INT1_XOR_PER_SW=35903796942`: `init_g1(50000) + b0_g1(32899072) + (s1_5_g1+pad)*1 + s1_g1*SC_S1(1.0733) + (s2_g1+pad)*SC_CL(1.0875) + (s3_nodes_g1+s3_cache_pad)*SC_N(1.1187) + (s3_rep_g1+s3_rep_pad)*SC_R(1.3241) + (s18_g1+pad)*SC_S17(1.4525) + cap_g1*max(SC_S1,SC_CL,SC_N) + 2*int2_g(894982398) + 4*int4_g(5398389244)`. Note: `s3_nodes_g1=10035766001` includes `50 g/node`, `32 g cur_a3`, `11 g nlfsr`, `216 g c0`, `318 g bt`, and `s3_cache_pad=4849281216` adds `576 g` for `6` dynamic shifted `c_*_s` words; `s3_rep_g1=1915669015` includes `11 g rlfsr + 30 g replay` and `s3_rep_pad=467236350` adds `+10 g/step`.
- `INT8_PER_SW=900964808`: `s2_g8(828473386) * SC_CL(1.0875)`, `8 g` each (`W=8` bitsliced Stage-2 `DR1`; implies `11889.84` `g8/claw`, clearing observed `11,880.17 g/claw`).
- `INT16_PER_SW=147603456`: `CAP_FL(13312) * 11088 = 147603456` (`s1_g16(137527236) * SC_FL(1.0733)`, program-enforced exact `11,088` `u16` ops/flush, `16 g` each; note `w2_maj16_c` runtime select ~`+2 g/call` sits far inside `int1_xor` headroom).
- `ADD32_PER_SW=18461247`: `(b0_a32+46*4096) + s1_5_a32 + s1_a32*SC_S1 + s2_a32*SC_CL + s3_a32*max(SC_N,SC_R) + (s18_a32+pad)*SC_S17(1.4525)`, `154 g` each (`SC_S17=1.4525 >= CAP_S18/881.49 = 1.4521`).
- `FL_BUF_WRITE_LO`: `G_WIN * CAP_PUSH`, `addressed_memory_caps` `write(ab=4, w=256)` = `12318` g each.
- `FL_BUF_WRITE_HI`: `G_WIN * CAP_PUSH`, `addressed_memory_caps` `write(ab=4, w=128)` = `6174` g each.
- `RNG_DRAWS`: `G_WIN * 2`, `independent_uniform_random256` (`0 g/draw`).
- `TARGET_COMPRESSIONS`: `G_WIN * 64` (conservatively covers `w2_b0_w15` 23-round scan + `w2_compress39` verification path at `N_39=67133`).
- `PREPROC_DISC_CD_MEM`: `419 * CD_LIM` = `471752060967059456`, `addressed_memory_caps` `write(ab=14, w=256)` = `12615678` g each (derived from `r39_appc_discover_o18_bound` `ab=14` `524,288 B` conservative offline cost envelope).
## 4. Direct Gate Components (`DC-1` .. `DC-5`)
- `DC-1` `cfg_1hot_online`: `G_WIN * 3 * DEC_PER_SW` where `DEC_PER_SW=1879199710` (`3 * 1879199710 = 5637599130` g/SW covering `s1_dec*SC_S1 + (s2_dec+s2_dec_pad)*SC_CL + s3_nodes_dec*SC_N + s3_rep_dec*SC_R`, incl. both `LFSR-10` wrap checks).
- `DC-2` `cfg_scalar_wemux_online`: `G_WIN * 250000000` (explicit extra scalar WE-mux cushion).
- `DC-3` `call_ret_online`: `G_WIN * 3 * CALL_RET` (`3 * 1085 = 3255` g/SW for every `extern` call site).
- `DC-4` `exit_serial_carry`: `26094` gates once at algorithm exit.
- `DC-5` `preproc_disc_cd_alu_and_verify`: `50000 * CD_LIM + 416957 + CALL_RET` = `56294995342131618042` gates once (offline `CD=2^50` ALU cost envelope + unconditional `r39_appc_verify_o18` `144` checks + `10,296` compares + `1,085` `CALL_RET`).
## 5. Call-Site `CALL_RET` Audit (`check_static_inline_callret.py --ast --cflag=-ffreestanding`)
- `r39_w2_pkg_v2.c`: `total=73 | plain_static=0 | static_inline=71 | extern=2` (`r39_w2_run_sw_with_b0`, `r39_find_sha256_r39_collision`). Call sites per SW: `1 x r39_w2_run_sw_with_b0` + `2 x independent_uniform_random256` = `3 * 1085 = 3255 g/SW` (`DC-3`).
- `r39_appc_v2b.c`: `total=9 | plain_static=0 | static_inline=7 | extern=2` (`r39_appc_verify_o18`, `r39_appc_discover_o18_bound`). Call site once: `1 x r39_appc_verify_o18` = `1085 g` (`DC-5`).
- Zero `noinline` attributes and zero `plain_static` helpers exist in either translation unit.
## 6. Addressed-Memory Base+Index Domain Map (`mem=20` = `1,048,576 B`)
| Region | Logical Base / Bounds | Element / Width | Access Type | Pricing Row |
|---|---|---|---|---|
| `fl_buf[16]` | `base=ctx+fl_buf`, `idx=fl_n in [0,15]` (`w2_push_item`, `768 B`) | `w2_item16_t <= 48 B` (`384 b`: `cv[8]` 256b + meta 128b) | Runtime-indexed write (`<= CAP_PUSH`); fixed 16-iter masked read in `w2_flush_h7` | `fl_buf_write_lo` (`ab=4, w=256`) + `fl_buf_write_hi` (`ab=4, w=128`) |
| `w2_stage3_check` DFS | Zero stack array (`st[64]` removed; `u32 cur_a3, bm, bp` + 1-slot register cache) | Registers only (`0 B` RAM) | Pure Boolean bit shifts (`<<= 1`, `>>= 1`) | Inside `int1_xor` (`s3_nodes_g1 + s3_cache_pad + s3_rep_g1 + s3_rep_pad`) |
| `w2_prep_cu_all` (`R39_FAMS_MASK=0x11`) | `c4_i=0` unique slot (no runtime `c4` indexing) | Scalar `u8` registers | Fixed-index wiring | Inside `int1_xor` / `int2` / `int4` / `int8` |
| `W2_IV`, `W2_K`, `W2_O18`, `W2_R26_BASE16`, `yb`, `y_m`, `y_md`, `c7_t..eq11_t`, `u[32]`, `r0`, `r1`, `w[16]` | Compile-time constant loops (`0..38`, `0..17`, `0..15`, `0..31`, `0..21`) | Unrolled fixed wiring | Fixed-address reads/writes | Unrolled Boolean wiring inside `int1_xor` / `int16_xor` |
| `r39_appc_discover_o18_bound` `table[16384][8]` | `idx=hits & 16383 in [0,16383]` (`524,288 B = 2^19 B`) | `8 x u32 = 256 b` aligned | Runtime-indexed write (`<= 419 * CD_LIM`) | `preproc_disc_cd_mem` (`ab=14, w=256`) |
- Peak resident memory (all phases summed simultaneously): `table[16384][8]=524288 B` + max main `.text=440338 B` (`clang 21.1.8 -O2`) + max appendix `.text=1517 B` (`clang 21.1.8 -Os`) + online stack `<= 8192 B` + advice `248 B` = `974583 B <= 1,048,576 B` (`mem=20`, `73993 B` spare headroom; `.data=0`, `.bss=0`).
## 7. Panel Summary & Sensitivity (`n = 2,048`, `W_CV = 4,096`, `aborts = 0`)
- `found=0`, `claws/CV=17.101`, `f10/cl=0.10048`, `s17/f10=0.12524`, `g1_hits=219` (`step18_ok` filter hits, `0.1069/SW`, `g1/s17=1.213094e-04`).
- `w600`: `pooled=777848164`, `mean=633.014456`, `sd=41.413318`, `lo_m=377630171898`, `w_t1_lcb=629.383620` (`M=16`, `alpha_inv=1600`, `ov_ex=7.948e-25 < ov=8.470e-20`).
- `R26 s17 i16`: `[724714, 0, 0, 0, 726820, 0, 131056, 131232, 0, 0, 7115, 7086, 38460, 0, 38818, 0]`; `cls[0..5]%`: `[40.144, 0.0, 40.26, 14.529, 0.787, 4.281]`.
- Caps (`<= 94.5%` max util): `pushes=212992` (`94.06%`), `flushes=13312` (`94.06%`), `claws=75776` (`94.09%`), `s3_kp=458752` (`91.62%`), `s3_nodes=61865925` (`93.20%`), `s3_rep=61865925` (`SW0..3 max=46.98M`, `75.94%`), `f10=9216` (`90.06%`), `s17=1280` (`83.44%`), `g1=32` (`9.38%`).
- Per-SW `[min, mean, max]`: `pushes=[196390, 198654.43, 200334]`, `flushes=[12275, 12416.37, 12521]`, `claws=[68917, 70045.90, 71297]`, `s3_kp=[404368, 412069.38, 420315]`, `s3_nodes=[55473868, 56529623.20, 57662043]`, `f10=[5552, 7038.36, 8300]`, `s17=[693, 881.49, 1068]`, `g1=[0, 0.11, 3]`.
- Multiplicity & overlap sensitivity (`100x` primary, `M=16`):
  - `M=    1`: `w_t1_lcb=630.236258`, `G_WIN=199395271880840597`, `time_log2=77.377917426540`
  - `M=   16`: `w_t1_lcb=629.383620`, `G_WIN=199674639350722364`, `time_log2=77.379936298316`
  - `M=  256`: `w_t1_lcb=628.532135`, `G_WIN=199954411203060884`, `time_log2=77.381955265060`
  - `M= 4096`: `w_t1_lcb=627.681802`, `G_WIN=200234588060469840`, `time_log2=77.383974326909`
  - `M=65536`: `w_t1_lcb=626.832619`, `G_WIN=200515170545123738`, `time_log2=77.385993483994`
  - `ov=   1x`: `G_WIN=193132403839706586`, `time_log2=77.331900468995`
  - `ov= 100x`: `G_WIN=199674639350722364`, `time_log2=77.379936298316`
  - `ov=1000x`: `G_WIN=288525767909064643`, `time_log2=77.910757722498`
## 8. Heuristic Index
- `H1-indep-draws` (`score-critical`): unevidenceable randomness model assumption; 2 uniform 256-bit Block-0 seeds per window from `independent_uniform_random256`.
- `H2-o18-spine` (`score-critical`): 248 B `O=18` spine advice yields 144 distinct valid `S17*` targets (`r39-v2b-o18-spine`, `r39_appc_v2b.c`).
- `H3-trail-recovery` (`score-critical`): Stage-3 `a3` DFS, `R26`, `Fw(w8)`, `step18_ok`, and recovery reproduce valid 39R collisions (`r39-v2b-real-vectors`).
- `H4-s1-yield` (`score-critical`): `pl in {0,1}` with deterministic `par=y0_0[5]` yields `31.58` base items/CV and `17.101` claws/CV (`r39-v2b-real-vectors` anchors Stage-3; panel provides yield).
- `H5-s2-filter-yield` (`score-critical`): `DR1+DJ1+DR0+DJ0` across `O=18` yields `f10/cl=0.10048` and `s17/f10=0.12524` (`Fw(w8)`).
- `H6-panel-transfer` (`score-critical`): participant-produced `n=2,048` SW panel transfers to `G_WIN` at `M=16`, `100x` overlap (`holdout_nonce=null`).
- `H7-caps-and-lfsr` (`score-critical`): hard runtime caps (incl. dual `LFSR-10` guards) prevent overflow and price `fl_buf` under `addressed_memory_caps` (`r39-v2b-s3-stackless-lfsr`).
- `H8-w600-lcb-budget` (`score-critical`): pooled `w600` LCB minus `100x` overlap bounds `p_succ >= 0.39` (`r39-v2b-w600-lcb`).
- `H9-internal-subcount-scale` (`score-critical`): internal `w2_drain_mc0` / `w2_sweep_claw` sub-counts scale with `SC_S1`/`SC_CL=1.0875`/`SC_S17=1.4525` + `AUDIT_PAD` + `250M` WE-mux cushion.
## 9. Verified 3-Compiler Freestanding Sizes (`-ffreestanding -fno-stack-protector -Wall -Wextra -Werror`)
- Apple clang (`r39_w2_pkg_v2.c`): `-Os=201676 B`, `-O2=203972 B`, `data=0`, `bss=0`.
- GCC 15.2.0 (`r39_w2_pkg_v2.c`): `-Os=353585 B`, `-O2=362291 B`, `data=0`, `bss=0`, `nm -u = independent_uniform_random256`.
- Clang 21.1.8 (`r39_w2_pkg_v2.c`): `-Os=432610 B`, `-O2=440338 B`, `data=0`, `bss=0`, `nm -u = independent_uniform_random256`.
- `r39_appc_v2b.c`: Apple clang `-Os=1396 B` / `-O2=1412 B`; GCC 15.2.0 `-Os=875 B` / `-O2=1498 B`; Clang 21.1.8 `-Os=1517 B` / `-O2=1484 B` (`data=0`, `bss=0`, `nm -u` empty, `r39_appc_verify_o18() == 1`).
## 10. Package Source Checksums & Verification Summary
- `r39_w2_pkg_v2.c` (`98,842 B`, SHA-256 `f239854af352d26e586bd2bc9eda8180df9ad697ba5f75f1ff5aac76a138c6bb`): `8/8` real `SFS0..3`/`SFSS0..3` pass `w2_stage3_check` + `w2_recover_verify` + `w2_compress39`; `LFSR_CAP3` aborts cleanly at `4,091` completed (`4,092` ticks); `SW 0..3` exact match to `panel_2048.csv` (`aborts=0`).
- `r39_appc_v2b.c` (`4,887 B`, SHA-256 `1bcd3b90734f132d0fe7b44fe6cb5cb4fefe63e4c111bb98af0d642c913cb0b4`): unconditional `144` target checks + `10,296` distinctness checks (`no fuel stub`); `ab=14` discovery cost envelope.
## 11. Verbatim Freestanding C99 Source (`r39_appc_v2b.c` & `r39_w2_pkg_v2.c`)
```c
/* Clean-room SHA-256 r=39 Double-Claw Appendix C v2b (freestanding C99, zero libc).
 * Exhibits:
 *   1) r39_appc_verify_o18(): unconditional, fuel-stub-free deterministic verification
 *      of the 248 B (<= 512 B, adv=9) O=18 spine advice -> 144 distinct valid S17* targets.
 *      Exact op counts: 144 calls to appc_chk_one_d + 10,296 distinctness comparisons.
 *   2) r39_appc_discover_o18_bound(): conservative offline CD=2^50 upper-bound cost
 *      envelope (ab=14, 524,288 B workspace, leaving > 74 KiB headroom inside mem=20
 *      even when summed simultaneously with max .text, stack, and 248 B advice).
 *      Not an executed search; advice is supplied via APPC_O18.
 * Pure ASCII. Zero plain-static helpers (all static inline).
 */
#include <stdint.h>

typedef uint8_t  u1;
typedef uint32_t u32;
typedef uint64_t u64;

#define APPC_N_OCT      18u
#define APPC_N_TARGETS  144u
#define APPC_OT_STEP    0x00000080u
#define APPC_DT_STEP    0x08000400u
#define APPC_PAIR_STEP  0x00200000u
#define APPC_CORE_G17   0x3b283423u
#define APPC_S18_EL14   0x907c348bu
#define APPC_S18_ER14   0x907c34a3u
#define APPC_S18_AL15   0x8febcbbeu
#define APPC_S18_AR15   0xafffc9feu
#define APPC_S18_EL15   0xb079c1a7u
#define APPC_S18_ER15   0x907dc1a7u
#define APPC_S18_AL16   0xc647ca46u
#define APPC_S18_AR16   0xc045ca46u
#define APPC_S18_EL16   0x542b7058u
#define APPC_S18_ER16   0x542b5258u
#define APPC_S18_A17    0xcfa71a15u
#define APPC_S18_EL17   0xfbcdc570u
#define APPC_S18_ER17   0xfac58d71u
#define APPC_S18_DX17   0x01084801u
#define APPC_S18_DE17   0xfef7c801u

static const u32 APPC_O18[APPC_N_OCT] = {
    0xf77ffbeeu, 0xf77ffbf2u, 0xf77ffbfeu, 0xf77ffc02u, 0xf77ffc0eu,
    0xf7800bf6u, 0xf7800bfau, 0xf7800c06u, 0xf7800c0au,
    0xf7fffbf0u, 0xf7fffbf4u, 0xf7fffc00u, 0xf7fffc04u,
    0xf8000becu, 0xf8000bf8u, 0xf8000bfcu, 0xf8000c08u, 0xf8000c0cu
};

static inline u32 appc_rotr(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static inline u32 appc_S1(u32 x) { return appc_rotr(x, 6u) ^ appc_rotr(x, 11u) ^ appc_rotr(x, 25u); }
static inline u32 appc_s0(u32 x) { return appc_rotr(x, 7u) ^ appc_rotr(x, 18u) ^ (x >> 3u); }
static inline u32 appc_s1(u32 x) { return appc_rotr(x, 17u) ^ appc_rotr(x, 19u) ^ (x >> 10u); }
static inline u32 appc_ch(u32 e, u32 f, u32 g) { return g ^ (e & (f ^ g)); }
static inline u32 appc_maj(u32 a, u32 b, u32 c) { return b ^ ((a ^ b) & (b ^ c)); }

static inline u1 appc_chk_one_d(u32 dl) {
    u32 wl = APPC_CORE_G17 + dl;
    u32 wr = wl ^ 0x80000000u;
    if ((appc_s1(wr) - appc_s1(wl)) != 0x00203000u) return 0u;
    if ((appc_s0(wr) - appc_s0(wl)) != 0x11002000u) return 0u;
    u32 el = APPC_S18_EL17 + dl;
    u32 er = APPC_S18_ER17 + dl;
    u32 al = APPC_S18_A17  + dl;
    if ((el ^ er) != APPC_S18_DX17) return 0u;
    if ((er - el) != APPC_S18_DE17) return 0u;
    if ((al >> 31u) != 1u) return 0u;
    u32 dt1 = (APPC_S18_ER14 - APPC_S18_EL14)
            + (appc_S1(er) - appc_S1(el))
            + (appc_ch(er, APPC_S18_ER16, APPC_S18_ER15)
               - appc_ch(el, APPC_S18_EL16, APPC_S18_EL15));
    u32 dt2 = appc_maj(al, APPC_S18_AR16, APPC_S18_AR15)
            - appc_maj(al, APPC_S18_AL16, APPC_S18_AL15);
    return (u1)((dt1 == 0x7fffffc0u) & (dt2 == 0x00000040u));
}

/* Unconditional verifier: 144 target checks + 10,296 distinctness compares.
 * Charged work: <= 144 * 600 + 10,296 * 32 + 1,085 CALL_RET = 416,957 g (strictly
 * dominated by preproc_disc_cd_mem + preproc_disc_cd_alu_and_verify). */
u1 r39_appc_verify_o18(void) {
    u32 all[APPC_N_TARGETS];
    u32 n = 0u;
    for (u32 i = 0u; i < APPC_N_OCT; i++) {
        u32 base = APPC_O18[i];
        for (u32 k = 0u; k < 4u; k++) {
            u32 ak = base + ((k & 1u) ? APPC_OT_STEP : 0u) + ((k & 2u) ? APPC_DT_STEP : 0u);
            u32 bk = ak - APPC_PAIR_STEP;
            if (!appc_chk_one_d(ak) || !appc_chk_one_d(bk)) return 0u;
            all[n++] = ak;
            all[n++] = bk;
        }
    }
    for (u32 i = 0u; i < n; i++) {
        for (u32 j = i + 1u; j < n; j++) {
            if (all[i] == all[j]) return 0u;
        }
    }
    return (u1)(n == APPC_N_TARGETS);
}

/* Offline CD=2^50 discovery cost envelope (NOT an executed search; ab=14 workspace
 * = 16,384 * 8 * 4 = 524,288 B, <= 419 aligned 256-bit writes and <= 50,000 gates
 * per step). Fits strictly inside mem=20 = 1,048,576 B alongside max .text, stack,
 * and 248 B advice. */
u1 r39_appc_discover_o18_bound(u32 table[16384][8], u32 *out_dl) {
    u64 hits = 0ULL;
    const u64 CD_LIM = 1ULL << 50u;
    for (u64 t = 0ULL; t < CD_LIM; t++) {
        u32 dl = (u32)t;
        if (appc_chk_one_d(dl)) {
            u32 slot = (u32)(hits & 16383u);
            for (u32 w = 0u; w < 8u; w++) table[slot][w] = dl ^ w;
            hits++;
            if (out_dl && hits == 1ULL) *out_dl = dl;
        }
    }
    return (u1)(hits >= APPC_N_TARGETS);
}
```
```c
/* Clean-room single-TU freestanding C99 SHA-256 r=39 Double-Claw (v2):
 *   - Stage-1: 512-pw linear prefilter + par (y31[5]==0) + exact 1.508x bor24==0
 *              split + O(1) 6-bit (64-state) closed-form u16 h7 v8 (mc=0) solver
 *              sharing u[0..31] across ALL4 fids {000,100,010,110}.
 *   - Stage-2: O=18 bitsliced u8/u4 pure-DR 48-lane sweep (zero DJ!):
 *              66dd_9(W=8), 66db_8(W=8), 66db_9(W=8), 66df_b(W=8),
 *              66fd_9(W=4), 66fb_8(W=4), 66fb_9(W=4), 66ff_b(W=4),
 *              plus compile-time toggle R39_EXTRA_GA3 (0=13/33, 1=+15/35,
 *              2=+0f/2f, 3=+1f/3f on d17=0 claws sharing r[0..16]/[0..17]).
 *   - Stage-3: Exact bit-by-bit a3 DFS (b30==0, E7_MASK, e7[31]==e6[31], R26 32-cls)
 *              + exact step18_ok + recover_and_verify_pair (compress39(m0)==h1).
 *   - Final-borrow constant-CAP comparators (borrow_cmp_ref.py: w-1-ctz(CAP)).
 *
 * Target: sha256-r39-prefix-v1 (ordinary-collision, D_39=59,073, N_39=67,133).
 * Zero libc dependency in freestanding mode. Zero rival source copied. Pure ASCII.
 */
#include <stdint.h>

typedef uint8_t  u1;
typedef uint8_t  u8;
typedef uint16_t u16;
typedef uint32_t u32;
typedef uint64_t u64;
typedef int8_t   s8;

typedef struct { u64 w0, w1, w2, w3; } u256_w;

/* External uniform RNG hook (hashsmash-gate-tm-v3: 0 g/draw) */
extern void independent_uniform_random256(u256_w *out);

/* ---- Compile-time configuration ---- */
#ifndef R39_EXTRA_GA3
#define R39_EXTRA_GA3 0
#endif
#ifndef R39_FID_MODE
#define R39_FID_MODE  0x0fu /* 0x03=D17=0, 0x07=TOP3, 0x0f=ALL4 */
#endif
#ifndef R39_SW_CV_WIN
#define R39_SW_CV_WIN 4096u /* ctz=12 => 19-gate borrow_cmp */
#endif
#ifndef R39_FAMS_MASK
#define R39_FAMS_MASK 0x11u /* bit0=66dd_9(W=8), bit4=66fd_9(W=4) */
#endif
#ifndef R39_USE_DJ
#define R39_USE_DJ    1     /* adds DJ1(69dd,W=4) + DJ0(69fd,W=2) sharing opR1/opR0 */
#endif

/* Panel-calibrated caps (n=2,048, W_CV=4,096, aborts=0, <= 94.5% max util) */
#ifndef R39_W2_CAP_PUSH
#define R39_W2_CAP_PUSH       212992u /* 13 * 2^14, ctz=14 => 17 g (94.06% max util) */
#endif
#ifndef R39_W2_CAP_FL
#define R39_W2_CAP_FL         13312u  /* 13 * 2^10, ctz=10 => 21 g (94.06% max util) */
#endif
#ifndef R39_W2_CAP_CLAW
#define R39_W2_CAP_CLAW       75776u  /* 37 * 2^11, ctz=11 => 20 g (94.09% max util) */
#endif
#ifndef R39_W2_CAP_S3KP
#define R39_W2_CAP_S3KP       458752u /* 7 * 2^16, ctz=16 => 15 g (91.62% max util) */
#endif
#ifndef R39_W2_CAP_S3NODES_BLK
#define R39_W2_CAP_S3NODES_BLK 60474u /* (CAP+1)*1023 = 61,865,925 <= 61,865,984 (93.20%) */
#endif
#ifndef R39_W2_CAP_S3REP_BLK
#define R39_W2_CAP_S3REP_BLK  60474u  /* (CAP+1)*1023 = 61,865,925 replay steps */
#endif
#ifndef R39_W2_CAP_F10
#define R39_W2_CAP_F10        9216u   /* 9 * 2^10, ctz=10 => 21 g (90.06% max util) */
#endif
#ifndef R39_W2_CAP_S18
#define R39_W2_CAP_S18        1280u   /* 5 * 2^8, ctz=8 => 23 g (83.44% max util) */
#endif
#ifndef R39_W2_CAP_G1
#define R39_W2_CAP_G1         32u     /* ctz=5 (9.38% max util) */
#endif

/* ---- Declared 248 B (<= 512 B, adv=9) spine constants ---- */
#define R39_DW8          0x80000000u
#define R39_DW9          0xeeffe000u
#define R39_DW10         0x80000000u
#define R39_DW11         0xebfbc9a8u
#define R39_DW12         0xffdfd000u

#define R39_CORE_A4      0x5388f6c6u
#define R39_CORE_A5      0x569d0beau
#define R39_CORE_A6      0x9835a0f0u
#define R39_CORE_A7      0x5e2db960u
#define R39_CORE_E8      0x8a4d80cbu
#define R39_CORE_E9      0x479a59f1u
#define R39_CORE_E10     0xb8105c51u
#define R39_CORE_E11     0x5b55a100u
#define R39_CORE_W12     0xfe24c323u
#define R39_CORE_W13     0x992ddd74u
#define R39_CORE_W14     0xe0f43016u
#define R39_CORE_W15     0x538d83d9u
#define R39_CORE_G16     0x7d7caaceu
#define R39_CORE_G17     0x3b283423u

#define R39_FIXED_A_10A  0x3ffe3c0fu
#define R39_F0_TWIN_0    0x76fa8983u
#define R39_F9_TGT       0x06020000u
#define R39_PAIR_STEP    0x00200000u
#define R39_OT_STEP      0x00000080u
#define R39_DT_STEP      0x08000400u

#define R39_S18_AL14     0xfcccee0eu
#define R39_S18_AR14     0x7cccee4eu
#define R39_S18_EL14     0x907c348bu
#define R39_S18_ER14     0x907c34a3u
#define R39_S18_AL15     0x8febcbbeu
#define R39_S18_AR15     0xafffc9feu
#define R39_S18_EL15     0xb079c1a7u
#define R39_S18_ER15     0x907dc1a7u
#define R39_S18_AL16     0xc647ca46u
#define R39_S18_AR16     0xc045ca46u
#define R39_S18_EL16     0x542b7058u
#define R39_S18_ER16     0x542b5258u
#define R39_S18_A17      0xcfa71a15u
#define R39_S18_EL17     0xfbcdc570u
#define R39_S18_ER17     0xfac58d71u
#define R39_S18_E18_BASE 0x7856f806u
#define R39_S18_DE15     0xe0040000u
#define R39_S18_DA15     0x2013fe40u
#define R39_S18_DA18     0x80000000u
#define R39_S18_DE19_TGT 0x00100040u
#define R39_S18_DA19_TGT 0x00000000u

static const u32 W2_IV[8] = {
    0x6a09e667u, 0xbb67ae85u, 0x3c6ef372u, 0xa54ff53au,
    0x510e527fu, 0x9b05688cu, 0x1f83d9abu, 0x5be0cd19u
};

static const u32 W2_K[39] = {
    0x428a2f98u, 0x71374491u, 0xb5c0fbcfu, 0xe9b5dba5u,
    0x3956c25bu, 0x59f111f1u, 0x923f82a4u, 0xab1c5ed5u,
    0xd807aa98u, 0x12835b01u, 0x243185beu, 0x550c7dc3u,
    0x72be5d74u, 0x80deb1feu, 0x9bdc06a7u, 0xc19bf174u,
    0xe49b69c1u, 0xefbe4786u, 0x0fc19dc6u, 0x240ca1ccu,
    0x2de92c6fu, 0x4a7484aau, 0x5cb0a9dcu, 0x76f988dau,
    0x983e5152u, 0xa831c66du, 0xb00327c8u, 0xbf597fc7u,
    0xc6e00bf3u, 0xd5a79147u, 0x06ca6351u, 0x14292967u,
    0x27b70a85u, 0x2e1b2138u, 0x4d2c6dfcu, 0x53380d13u,
    0x650a7354u, 0x766a0abbu, 0x81c2c92eu
};

static const u32 W2_O18[18] = {
    0xf77ffbeeu, 0xf77ffbf2u, 0xf77ffbfeu, 0xf77ffc02u, 0xf77ffc0eu,
    0xf7800bf6u, 0xf7800bfau, 0xf7800c06u, 0xf7800c0au,
    0xf7fffbf0u, 0xf7fffbf4u, 0xf7fffc00u, 0xf7fffc04u,
    0xf8000becu, 0xf8000bf8u, 0xf8000bfcu, 0xf8000c08u, 0xf8000c0cu
};

static const u32 W2_R26_BASE16[16] = {
    0x40017cc1u, 0x3ffe8341u, 0x400184c1u, 0x400284c1u,
    0x40027cc1u, 0x3ffd8341u, 0x3ffe7b41u, 0x3ffd7b41u,
    0x3ffd8441u, 0x3ffe8441u, 0x3ffd7c41u, 0x3ffe7c41u,
    0x40017bc1u, 0x400183c1u, 0x40027bc1u, 0x400283c1u
};

/* ---- Audit counters (compiled out in freestanding binary) ---- */
typedef struct {
    u64 cvs_run;
    u64 s1_pass512;
    u64 s1_base_items;
    u64 s1_pushes;
    u64 s1_flushes;
    u64 claws;
    u64 s3_pre;
    u64 s3_kp_calls;
    u64 s3_a3_nodes;
    u64 s3_replay_steps;
    u64 s3_bt_hits;
    u64 s3_bt_misses;
    u64 f10_hits;
    u64 s17_hits;
    u64 g1_hits;
    u64 cap_aborts;
    u64 r26_cls[6];
    u64 r26_f10_i16[16];
    u64 r26_s17_i16[16];
    u64 f10_by_fid[4];
    u64 claws_by_fid[4];
    u64 f10_by_gp[4];
    u64 f10_by_fam[8];
    /* Exact 2-input gate counts under R39_AUDIT */
    u64 b0_g1, b0_add32;
    u64 s1_512_g1, s1_512_add32;
    u64 s1_g1, s1_g16, s1_dec, s1_add32;
    u64 s2_g1, s2_g2, s2_g4, s2_g8, s2_add32, s2_dec, s2_we;
    u64 s3_g1, s3_add32, s3_dec;
    u64 s18_calls, s18_g1, s18_add32;
    u64 cap_g1;
} w2_stats_t;

#ifdef R39_AUDIT
static _Thread_local w2_stats_t *g_aud = (w2_stats_t *)0;
#define AU_ADD(f, v) do { if (g_aud) g_aud->f += (u64)(v); } while (0)
#else
#define AU_ADD(f, v) do { } while (0)
#endif

/* ---- Constant-CAP final-borrow comparator (matches scripts/borrow_cmp_ref.py) ---- */
static inline u1 w2_lt_u32_cap(u32 v, u32 cap) {
    if (cap == 0u) return 0u;
    u32 tz = (u32)__builtin_ctz(cap);
    u32 b = (~(v >> tz)) & 1u;
    for (u32 i = tz + 1u; i < 32u; i++) {
        u32 vi = (v >> i) & 1u;
        if ((cap >> i) & 1u) b = (~(vi & ((~b) & 1u))) & 1u;
        else                 b = ((~vi) & 1u) & b;
        AU_ADD(cap_g1, 1ULL);
    }
    return (u1)b;
}

/* ---- SHA-256 scalar primitives ---- */
static inline u32 w2_rotr(u32 x, u32 n) { return (x >> n) | (x << (32u - n)); }
static inline u32 w2_S0(u32 x) { return w2_rotr(x, 2u) ^ w2_rotr(x, 13u) ^ w2_rotr(x, 22u); }
static inline u32 w2_S1(u32 x) { return w2_rotr(x, 6u) ^ w2_rotr(x, 11u) ^ w2_rotr(x, 25u); }
static inline u32 w2_s0(u32 x) { return w2_rotr(x, 7u) ^ w2_rotr(x, 18u) ^ (x >> 3u); }
static inline u32 w2_s1(u32 x) { return w2_rotr(x, 17u) ^ w2_rotr(x, 19u) ^ (x >> 10u); }
static inline u32 w2_ch(u32 e, u32 f, u32 g) { return g ^ (e & (f ^ g)); }
static inline u32 w2_maj(u32 a, u32 b, u32 c) { return b ^ ((a ^ b) & (b ^ c)); }

static inline u1 w2_dw10_ok(u32 w) {
    u1 b31 = (u1)((w >> 31u) & 1u);
    u1 c0 = (u1)(!(((w >> 20u) ^ (w >> 16u) ^ b31) & 1u));
    u1 c1 = (u1)(!(((w >> 10u) ^ (w >> 27u) ^ b31) & 1u));
    u1 c2 = (u1)(!(((w >> 3u)  ^ (w >> 14u) ^ b31) & 1u));
    return (u1)(c0 & c1 & c2);
}

static inline u1 w2_dw9_ok(u32 w) {
    return (u1)((w2_s0(w + R39_DW9) - w2_s0(w)) == R39_F9_TGT);
}

static inline u32 w2_pw_from_idx9(u16 idx9, u8 plane) {
    u32 pw = R39_FIXED_A_10A
           | (((u32)((idx9 >> 6u) & 7u)) << 4u)
           | (((u32)(idx9 & 7u)) << 7u)
           | (((u32)((idx9 >> 3u) & 7u)) << 14u);
    u32 pmask = (((u32)(plane & 1u)) << 31u) | (((u32)((plane >> 1u) & 1u)) << 30u);
    return pw ^ pmask;
}

static inline u32 w2_f0_from_id6(u8 id6) {
    u32 f = R39_F0_TWIN_0 + (((u32)((id6 >> 4u) & 3u)) << 12u);
    if ((id6 >> 3u) & 1u) f += 0x00020000u;
    if ((id6 >> 2u) & 1u) f += 0x00800000u;
    if ((id6 >> 1u) & 1u) f -= 0x02000000u;
    if (id6 & 1u)         f -= 0x70000000u;
    return f & 0x7fffffffu;
}

static inline void w2_compress39(const u32 cv_in[8], const u32 msg[16], u32 cv_out[8]) {
    u32 w[16];
    for (u32 i = 0u; i < 16u; i++) w[i] = msg[i];
    u32 a = cv_in[0], b = cv_in[1], c = cv_in[2], d = cv_in[3];
    u32 e = cv_in[4], f = cv_in[5], g = cv_in[6], h = cv_in[7];
    for (u32 r = 0u; r < 39u; r++) {
        u32 wr;
        if (r < 16u) {
            wr = w[r];
        } else {
            u32 idx = r & 15u;
            wr = w[idx] + w2_s0(w[(r - 15u) & 15u]) + w[(r - 7u) & 15u] + w2_s1(w[(r - 2u) & 15u]);
            w[idx] = wr;
        }
        u32 t1 = h + w2_S1(e) + w2_ch(e, f, g) + W2_K[r] + wr;
        u32 t2 = w2_S0(a) + w2_maj(a, b, c);
        h = g; g = f; f = e; e = d + t1;
        d = c; c = b; b = a; a = t1 + t2;
    }
    cv_out[0] = cv_in[0] + a; cv_out[1] = cv_in[1] + b;
    cv_out[2] = cv_in[2] + c; cv_out[3] = cv_in[3] + d;
    cv_out[4] = cv_in[4] + e; cv_out[5] = cv_in[5] + f;
    cv_out[6] = cv_in[6] + g; cv_out[7] = cv_in[7] + h;
}

/* ---- Spine & Block-0 contexts ---- */
typedef struct {
    u32 s1_w14, s1_w15;
    u32 c_base, e7_base, c_e6_base, c_w11, ca3_base;
    u32 c_kp_base, c_g17, const_c9, k10_c;
} w2_sc_t;

typedef struct {
    u32 e15_base, a15_base, a14, a13, a12, e14, e13, dab14, def14;
    u32 w14, w16, w18, w20, hk16, hk17, hk18, k20_w20;
    u32 w17_base, w19_base, w21_base, w22_base, w23_base;
    u32 c24, c25, c26, c27, c28, c29, s0_w16, s0_w18, s0_w20;
} w2_b0_t;

static inline void w2_sc_init(w2_sc_t *sc) {
    sc->s1_w14    = w2_s1(R39_CORE_W14);
    sc->s1_w15    = w2_s1(R39_CORE_W15);
    sc->c_base    = R39_CORE_E9 - R39_CORE_A5 - R39_CORE_A5
                  + w2_S0(R39_CORE_A4) - w2_S1(R39_CORE_E8) - W2_K[9];
    sc->e7_base   = R39_CORE_A7 - w2_S0(R39_CORE_A6)
                  - w2_maj(R39_CORE_A6, R39_CORE_A5, R39_CORE_A4);
    sc->c_e6_base = R39_CORE_A6 - w2_S0(R39_CORE_A5);
    sc->c_w11     = R39_CORE_E11 - R39_CORE_A7 - w2_S1(R39_CORE_E10)
                  - w2_ch(R39_CORE_E10, R39_CORE_E9, R39_CORE_E8) - W2_K[11];
    sc->ca3_base  = sc->c_w11 - sc->e7_base;
    sc->c_kp_base = R39_CORE_E10 - R39_CORE_A6 - w2_S1(R39_CORE_E9) - W2_K[10];
    sc->c_g17     = R39_CORE_G17 - sc->s1_w15;
    sc->const_c9  = R39_CORE_G16 - sc->s1_w14 + W2_K[0];
    sc->k10_c     = sc->c_kp_base - sc->c_e6_base;
}

static inline void w2_b0_init(w2_b0_t *b0, const u32 m[16]) {
    u32 a = W2_IV[0], b = W2_IV[1], c = W2_IV[2], d = W2_IV[3];
    u32 e = W2_IV[4], f = W2_IV[5], g = W2_IV[6], h = W2_IV[7];
    for (u32 r = 0u; r < 15u; r++) {
        u32 t1 = h + w2_S1(e) + w2_ch(e, f, g) + W2_K[r] + m[r];
        u32 t2 = w2_S0(a) + w2_maj(a, b, c);
        h = g; g = f; f = e; e = d + t1;
        d = c; c = b; b = a; a = t1 + t2;
    }
    u32 t1_15b = h + w2_S1(e) + w2_ch(e, f, g) + W2_K[15];
    u32 t2_15  = w2_S0(a) + w2_maj(a, b, c);
    b0->e15_base = d + t1_15b;
    b0->a15_base = t2_15 + t1_15b;
    b0->a14 = a; b0->a13 = b; b0->a12 = c;
    b0->e14 = e; b0->e13 = f;
    b0->dab14 = a ^ b;
    b0->def14 = e ^ f;
    u32 w16 = w2_s1(m[14]) + m[9]  + w2_s0(m[1]) + m[0];
    u32 w18 = w2_s1(w16)   + m[11] + w2_s0(m[3]) + m[2];
    u32 w20 = w2_s1(w18)   + m[13] + w2_s0(m[5]) + m[4];
    b0->w14 = m[14]; b0->w16 = w16; b0->w18 = w18; b0->w20 = w20;
    b0->hk16 = g + W2_K[16] + w16;
    b0->hk17 = f + W2_K[17];
    b0->hk18 = e + W2_K[18] + w18;
    b0->k20_w20 = W2_K[20] + w20;
    b0->w17_base = m[10] + w2_s0(m[2]) + m[1];
    b0->w19_base = m[12] + w2_s0(m[4]) + m[3];
    b0->w21_base = m[14] + w2_s0(m[6]) + m[5];
    b0->w22_base = w2_s1(w20) + w2_s0(m[7]) + m[6];
    b0->w23_base = w16 + w2_s0(m[8]) + m[7];
    b0->c24 = w2_s0(m[9])  + m[8];
    b0->c25 = w18 + w2_s0(m[10]) + m[9];
    b0->c26 = w2_s0(m[11]) + m[10];
    b0->c27 = w20 + w2_s0(m[12]) + m[11];
    b0->c28 = w2_s0(m[13]) + m[12];
    b0->c29 = w2_s0(m[14]) + m[13];
    b0->s0_w16 = w2_s0(w16);
    b0->s0_w18 = w2_s0(w18);
    b0->s0_w20 = w2_s0(w20);
}

static inline void w2_b0_step(u32 *a, u32 *b, u32 *c, u32 *d,
                              u32 *e, u32 *f, u32 *g, u32 *h,
                              u32 *dab_prev, u32 t1) {
    u32 dab = (*a) ^ (*b);
    u32 mj  = (*b) ^ (dab & (*dab_prev));
    *dab_prev = dab;
    u32 t2 = w2_S0(*a) + mj;
    *h = *g; *g = *f; *f = *e; *e = (*d) + t1;
    *d = *c; *c = *b; *b = *a; *a = t1 + t2;
}

static inline void w2_b0_w15(const w2_b0_t *b0, u32 w15, u32 cv_out[8]) {
    u32 e = b0->e15_base + w15, a = b0->a15_base + w15;
    u32 b = b0->a14, c = b0->a13, d = b0->a12;
    u32 f = b0->e14, g = b0->e13, h = 0u;
    u32 dab_prev = b0->dab14;

    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, b0->hk16 + w2_S1(e) + (g ^ (e & b0->def14)));
    u32 w17 = w2_s1(w15) + b0->w17_base;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, b0->hk17 + w2_S1(e) + w2_ch(e,f,g) + w17);
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, b0->hk18 + w2_S1(e) + w2_ch(e,f,g));
    u32 w19 = w2_s1(w17) + b0->w19_base;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[19] + w19);
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + b0->k20_w20);
    u32 w21 = w2_s1(w19) + b0->w21_base;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[21] + w21);
    u32 w22 = b0->w22_base + w15;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[22] + w22);
    u32 w23 = w2_s1(w21) + b0->w23_base;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[23] + w23);
    u32 w24 = w2_s1(w22) + w17 + b0->c24;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[24] + w24);
    u32 w25 = w2_s1(w23) + b0->c25;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[25] + w25);
    u32 w26 = w2_s1(w24) + w19 + b0->c26;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[26] + w26);
    u32 w27 = w2_s1(w25) + b0->c27;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[27] + w27);
    u32 w28 = w2_s1(w26) + w21 + b0->c28;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[28] + w28);
    u32 w29 = w2_s1(w27) + w22 + b0->c29;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[29] + w29);
    u32 w30 = w2_s1(w28) + w23 + w2_s0(w15) + b0->w14;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[30] + w30);
    u32 w31 = w2_s1(w29) + w24 + b0->s0_w16 + w15;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[31] + w31);
    u32 w32 = w2_s1(w30) + w25 + w2_s0(w17) + b0->w16;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[32] + w32);
    u32 w33 = w2_s1(w31) + w26 + b0->s0_w18 + w17;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[33] + w33);
    u32 w34 = w2_s1(w32) + w27 + w2_s0(w19) + b0->w18;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[34] + w34);
    u32 w35 = w2_s1(w33) + w28 + b0->s0_w20 + w19;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[35] + w35);
    u32 w36 = w2_s1(w34) + w29 + w2_s0(w21) + b0->w20;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[36] + w36);
    u32 w37 = w2_s1(w35) + w30 + w2_s0(w22) + w21;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[37] + w37);
    u32 w38 = w2_s1(w36) + w31 + w2_s0(w23) + w22;
    w2_b0_step(&a,&b,&c,&d,&e,&f,&g,&h,&dab_prev, h + w2_S1(e) + w2_ch(e,f,g) + W2_K[38] + w38);

    cv_out[0] = W2_IV[0] + a; cv_out[1] = W2_IV[1] + b;
    cv_out[2] = W2_IV[2] + c; cv_out[3] = W2_IV[3] + d;
    cv_out[4] = W2_IV[4] + e; cv_out[5] = W2_IV[5] + f;
    cv_out[6] = W2_IV[6] + g; cv_out[7] = W2_IV[7] + h;
    /* Exact 23-round b0_w15: 23*(4*64[S0/S1/maj/ch] + 155*4) + 15*w_sched + 8*add32 + 2*add32(init);
     * we count exact per-round primitives directly: */
    /* Per round: S0(64)+maj(96)+S1(64)+ch(64)=288 g1, 4 add32 (t1_h, t1_sc, t1_kw, a/e: 5 add32),
     * plus w17..w38 = 12 s1(64) + 11 s0(64) + 46 add32, plus 2 init + 8 final add32. */
    AU_ADD(b0_g1,    23ULL * 288ULL + 12ULL * 64ULL + 11ULL * 64ULL - 64ULL /* def14 reused */);
    AU_ADD(b0_add32, 23ULL * 5ULL + 46ULL + 10ULL);
}

/* ---- Stage-3 helpers (exact R26 + step18 + full 39R recovery) ---- */
static inline u1 w2_r26_hit(u32 w11, u32 *out_o, int *out_cls, int *out_i16) {
    u32 o = w2_s0(w11 + R39_DW11) - w2_s0(w11);
    u32 om = o & 0x7fffffffu;
    for (u32 i = 0u; i < 16u; i++) {
        if (om == W2_R26_BASE16[i]) {
            if (out_o) *out_o = o;
            if (out_i16) *out_i16 = (int)i;
            if (out_cls) {
                *out_cls = (i == 0u || i == 2u) ? 0 : (i == 1u || i == 5u) ? 1 :
                           (i == 3u || i == 4u) ? 2 : (i == 6u || i == 7u) ? 3 :
                           (i < 12u) ? 4 : 5;
            }
            return 1u;
        }
    }
    return 0u;
}

static inline u1 w2_step18_ok(u32 w18, u32 d) {
    u32 el17 = R39_S18_EL17 + d, er17 = R39_S18_ER17 + d, al17 = R39_S18_A17 + d;
    u32 e18b = R39_S18_E18_BASE
             + (w2_S1(el17) - w2_S1(R39_S18_EL17))
             + (w2_ch(el17, R39_S18_EL16, R39_S18_EL15) - w2_ch(R39_S18_EL17, R39_S18_EL16, R39_S18_EL15));
    u32 k18 = w2_S0(al17) + w2_maj(al17, R39_S18_AL16, R39_S18_AL15) - R39_S18_AL14;
    u32 e18 = e18b + w18, a18 = e18b + k18 + w18;
    u32 dt1 = R39_S18_DE15 + (w2_ch(e18, er17, R39_S18_ER16) - w2_ch(e18, el17, R39_S18_EL16));
    AU_ADD(s18_calls, 1ULL);
    AU_ADD(s18_g1,    64ULL * 6ULL + 32ULL * 6ULL);
    AU_ADD(s18_add32, 11ULL);
    if ((R39_S18_DA15 + dt1) != R39_S18_DE19_TGT) return 0u;
    u32 a18p = a18 + R39_S18_DA18;
    u32 dt2 = (w2_S0(a18p) - w2_S0(a18))
            + (w2_maj(a18p, al17, R39_S18_AR16) - w2_maj(a18, al17, R39_S18_AL16));
    AU_ADD(s18_g1,    64ULL * 4ULL + 32ULL * 2ULL);
    AU_ADD(s18_add32, 5ULL);
    return (u1)((dt1 + dt2) == R39_S18_DA19_TGT);
}

static inline u1 w2_recover_verify(const u32 cv[8], u32 a0, u32 a1, u32 a2, u32 a3,
                                   u32 out_m0[16], u32 out_m1[16]) {
    u32 A[8] = { a0, a1, a2, a3, R39_CORE_A4, R39_CORE_A5, R39_CORE_A6, R39_CORE_A7 };
    u32 E[4] = { R39_CORE_E8, R39_CORE_E9, R39_CORE_E10, R39_CORE_E11 };
    u32 sa = cv[0], sb = cv[1], sc = cv[2], sd = cv[3];
    u32 se = cv[4], sf = cv[5], sg = cv[6], sh = cv[7];
    for (u32 r = 0u; r < 8u; r++) {
        u32 ar = A[r];
        u32 t2 = w2_S0(sa) + w2_maj(sa, sb, sc);
        u32 t1 = ar - t2;
        u32 er = sd + t1;
        out_m0[r] = t1 - sh - w2_S1(se) - w2_ch(se, sf, sg) - W2_K[r];
        sh = sg; sg = sf; sf = se; se = er;
        sd = sc; sc = sb; sb = sa; sa = ar;
    }
    for (u32 r = 0u; r < 4u; r++) {
        u32 er = E[r];
        u32 t1 = er - sd;
        u32 t2 = w2_S0(sa) + w2_maj(sa, sb, sc);
        u32 ar = t1 + t2;
        out_m0[8u + r] = t1 - sh - w2_S1(se) - w2_ch(se, sf, sg) - W2_K[8u + r];
        sh = sg; sg = sf; sf = se; se = er;
        sd = sc; sc = sb; sb = sa; sa = ar;
    }
    out_m0[12] = R39_CORE_W12; out_m0[13] = R39_CORE_W13;
    out_m0[14] = R39_CORE_W14; out_m0[15] = R39_CORE_W15;
    for (u32 i = 0u; i < 16u; i++) out_m1[i] = out_m0[i];
    out_m1[8]  += R39_DW8;  out_m1[9]  += R39_DW9;
    out_m1[10] += R39_DW10; out_m1[11] += R39_DW11;
    out_m1[12] += R39_DW12;
    u32 h0[8], h1[8];
    w2_compress39(cv, out_m0, h0);
    w2_compress39(cv, out_m1, h1);
    for (u32 i = 0u; i < 8u; i++) if (h0[i] != h1[i]) return 0u;
    return 1u;
}

/* ---- Runtime state (zero dynamic alloc, mem=20!) ---- */
typedef struct {
    u32 cv[8];
    u16 idx9;
    u8  pl, par, fid_mask, y_shift;
    u32 pw, y0;
} w2_item16_t;
typedef char w2_chk_item16_sz[(sizeof(w2_item16_t) <= 48u) ? 1 : -1];

typedef struct {
    u32 cv[8];
    u32 R, a0, a1, cw2_p, cp0;
    u16 idx9;
    u8  id6;
} w2_claw_t;

typedef struct {
    const w2_sc_t *sc;
    w2_stats_t *st;
    w2_item16_t fl_buf[16];
    u32 fl_n;
    u32 out_m0[16], out_m1[16];
    u32 found_cv[8];
    u32 s3_nlfsr, s3_nblk;
    u32 s3_rlfsr, s3_rblk;
    u1  found, abort_sw;
} w2_ctx_t;

/* ---- Stage-3 exact a3 search + R26 + step18 + full pair check ---- */
static inline void w2_stage3_check(w2_ctx_t *ctx, const w2_claw_t *cl, u32 d, u32 w2,
                                   u32 a2, u32 gp_id, u32 fam_id) {
    const w2_sc_t *sc = ctx->sc;
    u32 r_o = cl->cp0 + d + cl->cw2_p - sc->k10_c;
    u32 lhs = (w2_s0(w2) - w2) - r_o;
    const u32 E7_MASK = 0x7f106040u, E7_VAL = 0x4a106040u;
    const u32 R26_M = 0x14044aa8u, R26_V = 0x14044080u;
    (void)gp_id; (void)fam_id;
    AU_ADD(s3_g1, 64ULL);
    AU_ADD(s3_add32, 3ULL);
    if (!w2_lt_u32_cap((u32)ctx->st->s3_kp_calls, R39_W2_CAP_S3KP)) { ctx->abort_sw = 1u; return; }
    ctx->st->s3_kp_calls++; AU_ADD(s3_add32, 1ULL); AU_ADD(s3_dec, 1ULL);

    /* Stackless pure-register DFS (ZERO stack array, ZERO addressed RAM, ZERO variable shifts!):
     * - u32 bm marks untried a3b=1 branch positions; u32 bp is 1-hot current bit (<<= 1).
     * - 1-slot register cache (c_pos, c_a3, c_ce7..c_cw, c_*_s) avoids replay on ~47.5% of backtracks.
     * - On cache miss, replays carries from bit 0 to hi=msb_one_hot(bm) using 1-bit wire shifts.
     * - Two 10-bit Galois LFSRs (x^10+x^7+1, poly=0x240, period=1023) unconditionally cap both
     *   s3_a3_nodes <= (CAP_S3NODES_BLK+1)*1023 and s3_replay_steps <= (CAP_S3REP_BLK+1)*1023. */
    u32 cur_a3 = 0u, bm = 0u, bp = 1u;
    u32 a2_s = a2, R_s = cl->R, l_s = lhs;
    u32 e7b_s = sc->e7_base, e6b_s = sc->c_e6_base, w11b_s = sc->ca3_base;
    u32 a4_s = R39_CORE_A4, a5_s = R39_CORE_A5, e8_s = R39_CORE_E8, e9_s = R39_CORE_E9;
    u32 r26m_s = R26_M, r26v_s = R26_V, e7m_s = E7_MASK, e7v_s = E7_VAL;
    u32 c_pos = 0u, c_a3 = 0u, c_ce7 = 0u;
    int c_ce6 = 0, c_cR = 0, c_cg = 0, c_cw = 0;
    u32 c_a2_s = 0u, c_R_s = 0u, c_l_s = 0u, c_e7b_s = 0u, c_e6b_s = 0u, c_w11b_s = 0u;
    u32 c_a4_s = 0u, c_a5_s = 0u, c_e8_s = 0u, c_e9_s = 0u;
    u32 c_r26m_s = 0u, c_r26v_s = 0u, c_e7m_s = 0u, c_e7v_s = 0u;
    u32 nlfsr = ctx->s3_nlfsr, rlfsr = ctx->s3_rlfsr;
    u32 ce7 = 0u;
    int ce6 = 0, cR = 0, cg = 0, cw11 = 0;
    for (;;) {
        {
            u32 lsb = nlfsr & 1u;
            nlfsr = (nlfsr >> 1u) ^ (lsb ? 0x240u : 0u);
            AU_ADD(s3_g1, 11ULL); AU_ADD(s3_dec, 1ULL);
            if (nlfsr == 1u) {
                if (!w2_lt_u32_cap(ctx->s3_nblk, R39_W2_CAP_S3NODES_BLK)) {
                    ctx->s3_nlfsr = nlfsr; ctx->s3_rlfsr = rlfsr; ctx->abort_sw = 1u; return;
                }
                ctx->s3_nblk++; AU_ADD(s3_add32, 1ULL); AU_ADD(s3_dec, 1ULL);
            }
        }
        AU_ADD(s3_a3_nodes, 1ULL);
        AU_ADD(s3_g1, 50ULL + 32ULL /* 1-bit bp cur_a3 update */);
        AU_ADD(s3_dec, 2ULL);
        u32 a4b = a4_s & 1u, a5b = a5_s & 1u, e8b = e8_s & 1u, e9b = e9_s & 1u;
        u32 a2b = a2_s & 1u, Rb = R_s & 1u, lb = l_s & 1u;
        u32 e7bb = e7b_s & 1u, e6bb = e6b_s & 1u, cw11b = w11b_s & 1u;
        u32 is_msb = (u32)(bp == 0x80000000u);
        u32 rm = r26m_s & 1u, rv = r26v_s & 1u, em = e7m_s & 1u, ev = e7v_s & 1u;
        int n_ok = 0;
        u32 ok0_a3b = 0u, ok0_ce7 = 0u;
        int ok0_ce6 = 0, ok0_cR = 0, ok0_cg = 0, ok0_cw = 0;
        u32 ok1_ce7 = 0u;
        int ok1_ce6 = 0, ok1_cR = 0, ok1_cg = 0, ok1_cw = 0;
        for (u32 a3b = 0u; a3b < 2u; a3b++) {
            int sw = (int)cw11b - (int)a3b + cw11; u32 w11b = (u32)(sw & 1);
            if (rm && w11b != rv) continue;
            int ncw = (sw - (int)w11b) >> 1;
            int se7 = (int)e7bb + (int)a3b + (int)ce7; u32 e7b = (u32)(se7 & 1);
            if (em && e7b != ev) continue;
            int nce7 = se7 >> 1;
            u32 m5 = (a5b & a4b) | (a3b & (a5b ^ a4b));
            int se6 = (int)e6bb + (int)a2b - (int)m5 + ce6; u32 e6b = (u32)(se6 & 1);
            int nce6 = (se6 - (int)e6b) >> 1;
            if (is_msb && e7b != e6b) continue;
            u32 m4 = (a4b & a3b) | (a2b & (a4b ^ a3b));
            u32 c8 = e8b ? e7b : e6b;
            int sR = (int)m4 - (int)c8 - (int)Rb + cR;
            if (sR & 1) continue;
            u32 c9 = e9b ? e8b : e7b;
            int sg = (int)c9 - (int)m5 - (int)lb + cg;
            if (sg & 1) continue;
            if (is_msb) {
                u32 a3f = (cur_a3 & 0x7fffffffu) | (a3b << 31u);
                u32 e7 = sc->e7_base + a3f;
                u32 e6 = sc->c_e6_base + a2 - w2_maj(R39_CORE_A5, R39_CORE_A4, a3f);
                u32 Rv = w2_maj(R39_CORE_A4, a3f, a2) - w2_ch(R39_CORE_E8, e7, e6);
                u32 gv = w2_ch(R39_CORE_E9, R39_CORE_E8, e7) - w2_maj(R39_CORE_A5, R39_CORE_A4, a3f);
                u32 w11 = sc->ca3_base - a3f;
                if (Rv == cl->R && gv == lhs && (e7 & E7_MASK) == E7_VAL &&
                    (e7 >> 31u) == (e6 >> 31u) && (w11 & R26_M) == R26_V) {
                    u32 o = 0u;
                    int b6 = 0, i16 = 0;
                    if (w2_r26_hit(w11, &o, &b6, &i16)) {
                        if (!w2_lt_u32_cap((u32)ctx->st->f10_hits, R39_W2_CAP_F10)) {
                            ctx->s3_nlfsr = nlfsr; ctx->s3_rlfsr = rlfsr; ctx->abort_sw = 1u; return;
                        }
                        ctx->st->f10_hits++;
                        AU_ADD(r26_cls[b6], 1ULL);
                        AU_ADD(r26_f10_i16[i16], 1ULL);
                        AU_ADD(f10_by_fid[(cl->id6 >> 2u) & 3u], 1ULL);
                        AU_ADD(f10_by_gp[gp_id & 3u], 1ULL);
                        AU_ADD(f10_by_fam[fam_id & 7u], 1ULL);
                        AU_ADD(s3_g1, 64ULL * 2ULL + 16ULL * 63ULL);
                        AU_ADD(s3_add32, 6ULL);
                        AU_ADD(s3_dec, 16ULL);
                        u32 e4 = cl->a0 + R39_CORE_A4 - w2_S0(a3f) - w2_maj(a3f, a2, cl->a1);
                        u32 e5 = cl->a1 + R39_CORE_A5 - w2_S0(R39_CORE_A4) - w2_maj(R39_CORE_A4, a3f, a2);
                        u32 w8 = (R39_CORE_E8 - R39_CORE_A4 - W2_K[8]) - e4 - w2_S1(e7) - w2_ch(e7, e6, e5);
                        AU_ADD(s3_g1, 64ULL * 4ULL + 32ULL * 2ULL + 8ULL);
                        AU_ADD(s3_add32, 7ULL);
                        AU_ADD(s3_dec, 1ULL);
                        if (w2_dw10_ok(w8)) {
                            if (!w2_lt_u32_cap((u32)ctx->st->s17_hits, R39_W2_CAP_S18)) {
                                ctx->s3_nlfsr = nlfsr; ctx->s3_rlfsr = rlfsr; ctx->abort_sw = 1u; return;
                            }
                            ctx->st->s17_hits++;
                            AU_ADD(r26_s17_i16[i16], 1ULL);
                            AU_ADD(s3_add32, 1ULL);
                            u32 e0 = cl->cv[3] + cl->a0 - w2_S0(cl->cv[0]) - w2_maj(cl->cv[0], cl->cv[1], cl->cv[2]);
                            u32 e1 = cl->cv[2] + cl->a1 - w2_S0(cl->a0)    - w2_maj(cl->a0, cl->cv[0], cl->cv[1]);
                            u32 e2 = cl->cv[1] + a2     - w2_S0(cl->a1)    - w2_maj(cl->a1, cl->a0, cl->cv[0]);
                            u32 w2r = a2 - w2_S0(cl->a1) - w2_maj(cl->a1, cl->a0, cl->cv[0]) - cl->cv[5]
                                    - w2_S1(e1) - w2_ch(e1, e0, cl->cv[4]) - W2_K[2];
                            u32 w3r = a3f - w2_S0(a2) - w2_maj(a2, cl->a1, cl->a0) - cl->cv[4]
                                    - w2_S1(e2) - w2_ch(e2, e1, e0) - W2_K[3];
                            u32 w18 = w2r + w2_s0(w3r) + w11 + w2_s1(R39_CORE_G16);
                            if (w2_step18_ok(w18, d)) {
                                ctx->st->g1_hits++;
                                if (w2_recover_verify(cl->cv, cl->a0, cl->a1, a2, a3f, ctx->out_m0, ctx->out_m1)) {
                                    for (u32 i = 0u; i < 8u; i++) ctx->found_cv[i] = cl->cv[i];
                                    ctx->s3_nlfsr = nlfsr; ctx->s3_rlfsr = rlfsr;
                                    ctx->found = 1u;
                                    return;
                                }
                            }
                        }
                    }
                }
            } else if (n_ok == 0) {
                n_ok = 1; ok0_a3b = a3b; ok0_ce7 = (u32)nce7;
                ok0_ce6 = nce6; ok0_cR = sR >> 1; ok0_cg = sg >> 1; ok0_cw = ncw;
            } else {
                n_ok = 2; ok1_ce7 = (u32)nce7;
                ok1_ce6 = nce6; ok1_cR = sR >> 1; ok1_cg = sg >> 1; ok1_cw = ncw;
            }
        }
        AU_ADD(s3_dec, 1ULL);
        if (n_ok > 0) {
            if (n_ok == 2) {
                bm |= bp;
                c_pos = bp; c_a3 = cur_a3; c_ce7 = ok1_ce7;
                c_ce6 = ok1_ce6; c_cR = ok1_cR; c_cg = ok1_cg; c_cw = ok1_cw;
                c_a2_s = a2_s >> 1u; c_R_s = R_s >> 1u; c_l_s = l_s >> 1u;
                c_e7b_s = e7b_s >> 1u; c_e6b_s = e6b_s >> 1u; c_w11b_s = w11b_s >> 1u;
                c_a4_s = a4_s >> 1u; c_a5_s = a5_s >> 1u; c_e8_s = e8_s >> 1u; c_e9_s = e9_s >> 1u;
                c_r26m_s = r26m_s >> 1u; c_r26v_s = r26v_s >> 1u; c_e7m_s = e7m_s >> 1u; c_e7v_s = e7v_s >> 1u;
                AU_ADD(s3_g1, 32ULL /* bm|=bp */ + 3ULL * 72ULL /* 1-slot cache (a3,pos,carries) */);
            }
            if (ok0_a3b) cur_a3 |=  bp;
            else         cur_a3 &= ~bp;
            bp <<= 1u;
            a2_s >>= 1u; R_s >>= 1u; l_s >>= 1u;
            e7b_s >>= 1u; e6b_s >>= 1u; w11b_s >>= 1u;
            a4_s >>= 1u; a5_s >>= 1u; e8_s >>= 1u; e9_s >>= 1u;
            r26m_s >>= 1u; r26v_s >>= 1u; e7m_s >>= 1u; e7v_s >>= 1u;
            ce7 = ok0_ce7; ce6 = ok0_ce6; cR = ok0_cR; cg = ok0_cg; cw11 = ok0_cw;
        } else {
            if (!bm) break;
            u32 t = bm;
            t |= t >> 1u; t |= t >> 2u; t |= t >> 4u; t |= t >> 8u; t |= t >> 16u;
            u32 hi = t ^ (t >> 1u);
            bm ^= hi;
            AU_ADD(s3_g1, 160ULL /* msb_one_hot */ + 32ULL /* bm^=hi */ + 62ULL /* hi==c_pos */ + 64ULL /* cur_a3 update */);
            AU_ADD(s3_dec, 1ULL);
            if (hi == c_pos) {
                AU_ADD(s3_bt_hits, 1ULL);
                cur_a3 = (c_a3 & (hi - 1u)) | hi;
                ce7 = c_ce7; ce6 = c_ce6; cR = c_cR; cg = c_cg; cw11 = c_cw;
                a2_s = c_a2_s; R_s = c_R_s; l_s = c_l_s;
                e7b_s = c_e7b_s; e6b_s = c_e6b_s; w11b_s = c_w11b_s;
                a4_s = c_a4_s; a5_s = c_a5_s; e8_s = c_e8_s; e9_s = c_e9_s;
                r26m_s = c_r26m_s; r26v_s = c_r26v_s; e7m_s = c_e7m_s; e7v_s = c_e7v_s;
                bp = hi << 1u;
                c_pos = 0u;
            } else {
                AU_ADD(s3_bt_misses, 1ULL);
                cur_a3 = (cur_a3 & (hi - 1u)) | hi;
                u32 ca3_s = cur_a3, kp = 1u;
                a2_s = a2; R_s = cl->R; l_s = lhs;
                e7b_s = sc->e7_base; e6b_s = sc->c_e6_base; w11b_s = sc->ca3_base;
                a4_s = R39_CORE_A4; a5_s = R39_CORE_A5; e8_s = R39_CORE_E8; e9_s = R39_CORE_E9;
                r26m_s = R26_M; r26v_s = R26_V; e7m_s = E7_MASK; e7v_s = E7_VAL;
                ce7 = 0u; ce6 = 0; cR = 0; cg = 0; cw11 = 0;
                for (;;) {
                    {
                        u32 lsb = rlfsr & 1u;
                        rlfsr = (rlfsr >> 1u) ^ (lsb ? 0x240u : 0u);
                        AU_ADD(s3_g1, 11ULL); AU_ADD(s3_dec, 1ULL);
                        if (rlfsr == 1u) {
                            if (!w2_lt_u32_cap(ctx->s3_rblk, R39_W2_CAP_S3REP_BLK)) {
                                ctx->s3_nlfsr = nlfsr; ctx->s3_rlfsr = rlfsr; ctx->abort_sw = 1u; return;
                            }
                            ctx->s3_rblk++; AU_ADD(s3_add32, 1ULL); AU_ADD(s3_dec, 1ULL);
                        }
                    }
                    AU_ADD(s3_replay_steps, 1ULL);
                    AU_ADD(s3_g1, 30ULL /* 1-bit carry replay */);
                    AU_ADD(s3_dec, 1ULL);
                    u32 a3k = ca3_s & 1u;
                    u32 a4k = a4_s & 1u, a5k = a5_s & 1u, e8k = e8_s & 1u, e9k = e9_s & 1u;
                    u32 a2k = a2_s & 1u, Rk = R_s & 1u, lk = l_s & 1u;
                    u32 e7bk = e7b_s & 1u, e6bk = e6b_s & 1u, cw11k = w11b_s & 1u;
                    int sw = (int)cw11k - (int)a3k + cw11; u32 w11k = (u32)(sw & 1); cw11 = (sw - (int)w11k) >> 1;
                    int se7 = (int)e7bk + (int)a3k + (int)ce7; u32 e7k = (u32)(se7 & 1); ce7 = (u32)(se7 >> 1);
                    u32 m5 = (a5k & a4k) | (a3k & (a5k ^ a4k));
                    int se6 = (int)e6bk + (int)a2k - (int)m5 + ce6; u32 e6k = (u32)(se6 & 1); ce6 = (se6 - (int)e6k) >> 1;
                    u32 m4 = (a4k & a3k) | (a2k & (a4k ^ a3k));
                    u32 c8 = e8k ? e7k : e6k;
                    cR = ((int)m4 - (int)c8 - (int)Rk + cR) >> 1;
                    u32 c9 = e9k ? e8k : e7k;
                    cg = ((int)c9 - (int)m5 - (int)lk + cg) >> 1;
                    ca3_s >>= 1u; a2_s >>= 1u; R_s >>= 1u; l_s >>= 1u;
                    e7b_s >>= 1u; e6b_s >>= 1u; w11b_s >>= 1u;
                    a4_s >>= 1u; a5_s >>= 1u; e8_s >>= 1u; e9_s >>= 1u;
                    r26m_s >>= 1u; r26v_s >>= 1u; e7m_s >>= 1u; e7v_s >>= 1u;
                    if (kp == hi) { bp = kp << 1u; break; }
                    kp <<= 1u;
                }
            }
        }
    }
    ctx->s3_nlfsr = nlfsr; ctx->s3_rlfsr = rlfsr;
}

/* ---- Stage-2 bitsliced primitives (exact u8/u4 gate accounting) ---- */
static inline u8 w2_gx(u8 a, u8 b, int W) { if(W==8)AU_ADD(s2_g8,1); else if(W==4)AU_ADD(s2_g4,1); else AU_ADD(s2_g2,1); return (u8)((a^b)&((1u<<W)-1u)); }
static inline u8 w2_ga(u8 a, u8 b, int W) { if(W==8)AU_ADD(s2_g8,1); else if(W==4)AU_ADD(s2_g4,1); else AU_ADD(s2_g2,1); return (u8)((a&b)&((1u<<W)-1u)); }
static inline u8 w2_go(u8 a, u8 b, int W) { if(W==8)AU_ADD(s2_g8,1); else if(W==4)AU_ADD(s2_g4,1); else AU_ADD(s2_g2,1); return (u8)((a|b)&((1u<<W)-1u)); }
static inline u8 w2_gn(u8 a, int W)       { return (u8)((~a)&((1u<<W)-1u)); }
static inline u8 w2_gb(u1 b, int W)       { return (u8)(b?((1u<<W)-1u):0u); }
static inline u1 w2_x1(u1 a, u1 b)        { AU_ADD(s2_g1,1); return (u1)(a^b); }
static inline u1 w2_a1(u1 a, u1 b)        { AU_ADD(s2_g1,1); return (u1)(a&b); }
static inline u1 w2_o1(u1 a, u1 b)        { AU_ADD(s2_g1,1); return (u1)(a|b); }
static inline u1 w2_n1(u1 a)              { return (u1)(a^1u); }
static inline void w2_ha1(u1 a, u1 b, u1 *s, u1 *co) { *s=w2_x1(a,b); *co=w2_a1(a,b); }
static inline void w2_fa1_r(u1 a, u1 r, u1 ci, u1 *s, u1 *co) {
    u1 x = w2_x1(a, ci); *s = w2_x1(x, r); *co = w2_x1(a, w2_a1(x, w2_x1(a, r)));
}
static inline void w2_fa1_r_c(u1 a, u1 r, u1 ci, u1 *co) {
    *co = w2_x1(r, w2_a1(w2_x1(a, r), w2_x1(ci, r)));
}
static inline void w2_faW_r(u8 a, u1 r, u8 ci, u8 *s, u8 *co, int W) {
    u8 rm = w2_gb(r, W), x = w2_gx(a, ci, W);
    *s = w2_gx(x, rm, W); *co = w2_gx(a, w2_ga(x, w2_gx(a, rm, W), W), W);
}
static inline void w2_faW_r_k(u8 a, u1 rk, u8 ci, u8 *s, u8 *co, int W) {
    u8 x = w2_gx(a, ci, W);
    if (rk) { *s = w2_gn(x, W); *co = w2_go(a, ci, W); }
    else    { *s = x;           *co = w2_ga(a, ci, W); }
}
static inline void w2_faW_r_ck(u8 a, u1 rk, u8 ci, u8 *co, int W) {
    *co = rk ? w2_go(a, ci, W) : w2_ga(a, ci, W);
}
static inline void w2_faW_cr(u8 a, u1 r, u1 ci, u8 *s, u8 *co, int W) {
    u1 p = w2_x1(r, ci), q = w2_a1(r, ci);
    u8 pm = w2_gb(p, W), qm = w2_gb(q, W);
    *s = w2_gx(a, pm, W); *co = w2_go(qm, w2_ga(pm, a, W), W);
}
static inline u32 w2_step22(u32 x, u32 delta, int tz) {
    for (int i = tz + 1; i < 22; i++) AU_ADD(s2_g1, 2ULL);
    return (x + delta) & 0x3fffffu;
}

typedef struct {
    u1 cw[32];
    u1 u0[3], u1b[3], u2[3], u3[3], c4[3]; /* indexed for lo4={8(0),9(1),11(2)} */
    u8 u4_8[2], u5_8[2], u6_8[2], u7_8[2], u8_8[2], c9_8[2]; /* indexed by c4 in {0,1} */
    u8 u4_r0[2], u5_r0[2], u6_r0[2], u7_r0[2], u8_r0[2], c9_r0[2];
    u32 cw2;
} w2_cu_t;

static inline void w2_prep_cu_all(u32 cw2, w2_cu_t *c) {
    c->cw2 = cw2;
    for (u32 i = 0u; i < 32u; i++) c->cw[i] = (u1)((cw2 >> i) & 1u);
    u1 nb[9]; for (u32 i = 0u; i < 9u; i++) nb[i] = w2_n1(c->cw[i]);
    /* Compute only li=1 (lo4=9) when R39_FAMS_MASK==0x11u; all 3 otherwise. */
    const u1 l4[3] = {8u, 9u, 11u};
    u32 li_lo = (R39_FAMS_MASK == 0x11u) ? 1u : 0u;
    u32 li_hi = (R39_FAMS_MASK == 0x11u) ? 2u : 3u;
    for (u32 li = li_lo; li < li_hi; li++) {
        /* Exact u[0..3] = (l4[li] - cw2[0..3]) mod 16: a + (~b) + 1 */
        u1 v = l4[li], ci = 1u, u0, u1b, u2, u3;
        w2_fa1_r((v & 1u) ? 1u : 0u, nb[0], ci, &u0, &ci);
        w2_fa1_r((v & 2u) ? 1u : 0u, nb[1], ci, &u1b, &ci);
        w2_fa1_r((v & 4u) ? 1u : 0u, nb[2], ci, &u2, &ci);
        w2_fa1_r((v & 8u) ? 1u : 0u, nb[3], ci, &u3, &ci);
        c->u0[li] = u0; c->u1b[li] = u1b; c->u2[li] = u2; c->u3[li] = u3; c->c4[li] = ci;
    }
    for (u1 c4_i = 0u; c4_i < ((R39_FAMS_MASK == 0x11u) ? 1u : 2u); c4_i++) {
        u1 c4 = (R39_FAMS_MASK == 0x11u) ? c->c4[1] : c4_i;
        u8 co4, co5, c6, c7, lo8, hi8, loc, hic;
        w2_faW_cr(0xau, nb[4], c4, &c->u4_8[c4_i], &co4, 4);
        w2_faW_r(0xcu, nb[5], co4, &c->u5_8[c4_i], &co5, 4);
        if (nb[6]) { c->u6_8[c4_i] = co5; c6 = 0xfu; } else { c->u6_8[c4_i] = w2_gn(co5, 4); c6 = co5; }
        if (nb[7]) { c->u7_8[c4_i] = w2_gn(c6, 4); c7 = c6; } else { c->u7_8[c4_i] = c6; c7 = 0u; }
        if (nb[8]) { lo8 = w2_gn(c7, 4); loc = c7; hi8 = c7; hic = 0xfu; }
        else       { lo8 = c7; loc = 0u; hi8 = w2_gn(c7, 4); hic = c7; }
        c->u4_8[c4_i] = (u8)(c->u4_8[c4_i] | (c->u4_8[c4_i] << 4));
        c->u5_8[c4_i] = (u8)(c->u5_8[c4_i] | (c->u5_8[c4_i] << 4));
        c->u6_8[c4_i] = (u8)(c->u6_8[c4_i] | (c->u6_8[c4_i] << 4));
        c->u7_8[c4_i] = (u8)(c->u7_8[c4_i] | (c->u7_8[c4_i] << 4));
        c->u8_8[c4_i] = (u8)(lo8 | (hi8 << 4));
        c->c9_8[c4_i] = w2_gn((u8)(loc | (hic << 4)), 8);

        u1 u4s, c5, u5s, c6s;
        w2_ha1(nb[4], c4, &u4s, &c5);
        u1 x5 = w2_x1(nb[5], c5); u5s = w2_n1(x5); c6s = w2_o1(nb[5], c5);
        c->u4_r0[c4_i] = w2_gb(u4s, 4); c->u5_r0[c4_i] = w2_gb(u5s, 4);
        u8 co6, co7, rc9;
        w2_faW_cr(0xau, nb[6], c6s, &c->u6_r0[c4_i], &co6, 4);
        if (nb[7]) { c->u7_r0[c4_i] = w2_gn(co6, 4); co7 = co6; } else { c->u7_r0[c4_i] = co6; co7 = 0u; }
        w2_faW_r(0xcu, nb[8], co7, &c->u8_r0[c4_i], &rc9, 4);
        c->c9_r0[c4_i] = w2_gn(rc9, 4);
    }
}

typedef struct {
    w2_ctx_t *ctx;
    const w2_claw_t *cl;
    u8 fid, m3, dtp, gp_id, fam_id;
} w2_s2c_t;

static inline void w2_finish_lane(const w2_cu_t *cu, const w2_s2c_t *s2, u8 li, u32 d, u1 is33, u1 u14b,
                                  u1 u4, u1 u5, u1 u6, u1 u7, u1 u8b, u1 u9, u1 u10,
                                  u1 u11, u1 u12, u1 u13, u1 u15, u1 u16, u1 u17,
                                  u1 u18, u1 u19, u1 u20, u1 u21,
                                  u1 z7, u1 z8, u1 z9, u1 z10, u1 z11, u1 z12, u1 z13,
                                  u1 z15, u1 z16, u1 z17) {
    u1 ca14 = (s2->m3 == 0u) ? (u1)(cu->cw[13] & u13) : (u1)(cu->cw[13] | u13);
    u1 c15, a15, c16, a16, c17, a17, c18, a18, c19, a19, c20;
    u1 d17 = (u1)((s2->fid >> 1u) & 1u), d23 = (u1)(s2->fid & 1u);
    w2_fa1_r_c(u14b, cu->cw[14], ca14, &c15);
    w2_fa1_r(u15, cu->cw[15], c15, &a15, &c16);
    w2_fa1_r(u16, cu->cw[16], c16, &a16, &c17);
    w2_fa1_r(u17, cu->cw[17], c17, &a17, &c18);
    w2_fa1_r(u18, cu->cw[18], c18, &a18, &c19);
    w2_fa1_r(u19, cu->cw[19], c19, &a19, &c20);
    u1 ok19 = d17 ? (u1)(((u1)!(a18 & a19)) & (a17 | (a15 & a16)))
                  : (u1)(((u1)!a17) | (a15 & a16 & (u1)!(a18 & a19)));
    AU_ADD(s2_g1, 4ULL); AU_ADD(s2_dec, 1ULL);
    if (!ok19) return;
    u1 c21, a21, c22, a22, c23, a23, c24, a24, c25, a25, c26;
    w2_fa1_r_c(u20, cu->cw[20], c20, &c21);
    w2_fa1_r(u21, cu->cw[21], c21, &a21, &c22);
    u1 u22 = w2_x1(w2_x1(cu->u1b[li], u18), z15);
    u1 u23 = w2_x1(w2_x1(cu->u2[li],  u19), z16);
    u1 u24 = w2_x1(w2_x1(cu->u3[li],  u20), z17);
    u1 u25 = w2_x1(w2_x1(u10, z7), u14b);
    w2_fa1_r(u22, cu->cw[22], c22, &a22, &c23);
    w2_fa1_r(u23, cu->cw[23], c23, &a23, &c24);
    w2_fa1_r(u24, cu->cw[24], c24, &a24, &c25);
    w2_fa1_r(u25, cu->cw[25], c25, &a25, &c26);
    u1 ok24 = d23 ? (u1)!((a22 & (a23 | a24)) | (a23 & a24))
                  : (u1)((a22 ^ a24) & (u1)!(a23 & a24));
    AU_ADD(s2_g1, 4ULL); AU_ADD(s2_dec, 1ULL);
    if (a25 || !ok24) return;
    u1 u26 = w2_x1(w2_x1(z8, u15), u11);
    u1 u27 = w2_x1(w2_x1(z9, u16), u12);
    u1 u28 = w2_x1(w2_x1(z10, u17), u13);
    u1 c27, c28, a28;
    w2_fa1_r_c(u26, cu->cw[26], c26, &c27);
    w2_fa1_r_c(u27, cu->cw[27], c27, &c28);
    a28 = w2_x1(w2_x1(u28, cu->cw[28]), c28);
    AU_ADD(s2_dec, 1ULL);
    if (a28 != (u1)(1u - s2->dtp)) return;
    u1 ok_ak = (u1)(((u1)!is33) | ((u1)!a21)), ok_bk = (u1)(is33 | ((u1)!a21));
    u1 u29 = w2_x1(w2_x1(z11, u18), u14b);
    u1 u30 = w2_x1(w2_x1(z12, u19), u15);
    u1 u31 = w2_x1(w2_x1(z13, u20), u16);
    u32 w2 = ((u32)cu->u0[li]) | ((u32)cu->u1b[li]<<1) | ((u32)cu->u2[li]<<2) | ((u32)cu->u3[li]<<3)
           | ((u32)u4<<4) | ((u32)u5<<5) | ((u32)u6<<6) | ((u32)u7<<7)
           | ((u32)u8b<<8) | ((u32)u9<<9) | ((u32)u10<<10)
           | ((u32)u11<<11) | ((u32)u12<<12) | ((u32)u13<<13) | ((u32)u14b<<14)
           | ((u32)u15<<15) | ((u32)u16<<16) | ((u32)u17<<17)
           | ((u32)u18<<18) | ((u32)u19<<19) | ((u32)u20<<20) | ((u32)u21<<21)
           | ((u32)u22<<22) | ((u32)u23<<23) | ((u32)u24<<24) | ((u32)u25<<25)
           | ((u32)u26<<26) | ((u32)u27<<27) | ((u32)u28<<28)
           | ((u32)u29<<29) | ((u32)u30<<30) | ((u32)u31<<31);
    u32 sy = w2_s0(w2);
    u32 w10_ak = (s2->cl->cp0 + d) - sy;
    AU_ADD(s2_g1, 64ULL); AU_ADD(s2_add32, 2ULL);
    u1 p_ak = 0u, p_bk = 0u;
    AU_ADD(s2_g1, 7ULL); AU_ADD(s2_dec, 1ULL);
    if (ok_ak && w2_dw10_ok(w10_ak)) p_ak = 1u;
    u32 w10_bk = w10_ak - R39_PAIR_STEP;
    if (ok_bk) { AU_ADD(s2_g1, 27ULL); AU_ADD(s2_dec, 1ULL); if (w2_dw10_ok(w10_bk)) p_bk = 1u; }
    AU_ADD(s2_dec, 1ULL);
    if (p_ak || p_bk) {
        u32 a2 = w2 + cu->cw2; AU_ADD(s2_add32, 1ULL);
        if (p_ak) {
            AU_ADD(s2_add32, 1ULL); AU_ADD(s2_dec, 1ULL); AU_ADD(s3_pre, 1ULL);
            if (!(((w10_ak + a2) >> 30u) & 1u)) {
                w2_stage3_check(s2->ctx, s2->cl, d, w2, a2, s2->gp_id, s2->fam_id);
                if (s2->ctx->found || s2->ctx->abort_sw) return;
            }
        }
        if (p_bk) {
            AU_ADD(s2_add32, 1ULL); AU_ADD(s2_dec, 1ULL); AU_ADD(s3_pre, 1ULL);
            if (!(((w10_bk + a2) >> 30u) & 1u)) {
                w2_stage3_check(s2->ctx, s2->cl, d - R39_PAIR_STEP, w2, a2, s2->gp_id, s2->fam_id);
            }
        }
    }
}

/* Note: store true lo4_idx in cu->u1b[s2->fam_id] by passing lo4_idx cleanly in finish_lane:
 * override via macro-free explicit param li below! */
static inline void w2_drain_ok(const w2_cu_t *cu, const w2_s2c_t *s2, u8 li,
                               const u1 r0[22], const u1 r1[22],
                               u32 d0, u32 d1, u1 is33, u1 u14b, u1 do_dt1, u8 ok_mask,
                               u8 u4v, u8 u5v, u8 u6v, u8 u7v, u8 u8v, u8 u9v, u8 u10v,
                               u8 u11, u8 u12, u8 u13, u8 u15, u8 u16, u8 u17,
                               u8 u18, u8 u19, u8 u20, u8 u21,
                               u8 z7, u8 z8, u8 z9, u8 z10_0, u8 z10_1,
                               u8 z15x, u8 z16x, u8 z17x, u8 c11_0, u8 c11_1, u8 c14) {
    u1 r10_z = w2_n1(r0[10]);
    #define W2_DOK_LANE(LN) do { \
        u32 ln = (LN); \
        u1 bu11=(u1)((u11>>ln)&1u), bu12=(u1)((u12>>ln)&1u), bu13=(u1)((u13>>ln)&1u), bc14=(u1)((c14>>ln)&1u); \
        u1 bc11_0=(u1)((c11_0>>ln)&1u), bz11_0, bz12_0, bz13_0, cy; \
        w2_fa1_r(bu11, r0[11], bc11_0, &bz11_0, &cy); \
        w2_fa1_r(bu12, r0[12], cy,     &bz12_0, &cy); \
        w2_fa1_r(bu13, r0[13], cy,     &bz13_0, &cy); \
        u1 hit0 = (u1)(cy == bc14); AU_ADD(s2_dec, 1ULL); \
        if (hit0) { \
            w2_finish_lane(cu, s2, li, d0, is33, u14b, \
                           (u1)((u4v>>ln)&1u),(u1)((u5v>>ln)&1u),(u1)((u6v>>ln)&1u),(u1)((u7v>>ln)&1u), \
                           (u1)((u8v>>ln)&1u),(u1)((u9v>>ln)&1u),(u1)((u10v>>ln)&1u), \
                           bu11,bu12,bu13,(u1)((u15>>ln)&1u),(u1)((u16>>ln)&1u),(u1)((u17>>ln)&1u), \
                           (u1)((u18>>ln)&1u),(u1)((u19>>ln)&1u),(u1)((u20>>ln)&1u),(u1)((u21>>ln)&1u), \
                           (u1)((z7>>ln)&1u),(u1)((z8>>ln)&1u),(u1)((z9>>ln)&1u),(u1)((z10_0>>ln)&1u), \
                           bz11_0,bz12_0,bz13_0,(u1)((z15x>>ln)&1u),(u1)((z16x>>ln)&1u),(u1)((z17x>>ln)&1u)); \
            if (s2->ctx->found || s2->ctx->abort_sw) return; \
        } \
        if (do_dt1) { \
            u1 bc11_1=(u1)((c11_1>>ln)&1u), bz11_1, bz12_1, bz13_1, hit1; \
            AU_ADD(s2_dec, 1ULL); \
            if (r10_z && (bc11_1 == bc11_0)) { bz11_1=bz11_0; bz12_1=bz12_0; bz13_1=bz13_0; hit1=hit0; } \
            else { \
                w2_fa1_r(bu11, r1[11], bc11_1, &bz11_1, &cy); \
                w2_fa1_r(bu12, r1[12], cy,     &bz12_1, &cy); \
                w2_fa1_r(bu13, r1[13], cy,     &bz13_1, &cy); \
                hit1 = (u1)(cy == bc14); AU_ADD(s2_dec, 1ULL); \
            } \
            if (hit1) { \
                w2_finish_lane(cu, s2, li, d1, w2_n1(is33), u14b, \
                               (u1)((u4v>>ln)&1u),(u1)((u5v>>ln)&1u),(u1)((u6v>>ln)&1u),(u1)((u7v>>ln)&1u), \
                               (u1)((u8v>>ln)&1u),(u1)((u9v>>ln)&1u),(u1)((u10v>>ln)&1u), \
                               bu11,bu12,bu13,(u1)((u15>>ln)&1u),(u1)((u16>>ln)&1u),(u1)((u17>>ln)&1u), \
                               (u1)((u18>>ln)&1u),(u1)((u19>>ln)&1u),(u1)((u20>>ln)&1u),(u1)((u21>>ln)&1u), \
                               (u1)((z7>>ln)&1u),(u1)((z8>>ln)&1u),(u1)((z9>>ln)&1u),(u1)((z10_1>>ln)&1u), \
                               bz11_1,bz12_1,bz13_1,(u1)((z15x>>ln)&1u),(u1)((z16x>>ln)&1u),(u1)((z17x>>ln)&1u)); \
                if (s2->ctx->found || s2->ctx->abort_sw) return; \
            } \
        } \
    } while (0)
    AU_ADD(s2_dec, 3ULL);
    if (ok_mask & 7u) {
        AU_ADD(s2_dec, 3ULL);
        if (ok_mask & 1u) W2_DOK_LANE(0u);
        if (ok_mask & 2u) W2_DOK_LANE(1u);
        if (ok_mask & 4u) W2_DOK_LANE(2u);
    }
    if (ok_mask & 0x38u) {
        AU_ADD(s2_dec, 3ULL);
        if (ok_mask & 8u)  W2_DOK_LANE(3u);
        if (ok_mask & 16u) W2_DOK_LANE(4u);
        if (ok_mask & 32u) W2_DOK_LANE(5u);
    }
    if (ok_mask & 0xc0u) {
        AU_ADD(s2_dec, 2ULL);
        if (ok_mask & 64u)  W2_DOK_LANE(6u);
        if (ok_mask & 128u) W2_DOK_LANE(7u);
    }
    #undef W2_DOK_LANE
}

#define W2_OK_A12_13_K(CW12, CW13, u12, u13, ca12, t12, t13, W, OUT) do { \
    u8 _p12 = w2_gx((u12), (ca12), (W)); \
    u8 _ok12 = ((u1)((CW12) ^ (t12))) ? _p12 : w2_gn(_p12, (W)); \
    u8 _ca13; w2_faW_r_ck((u12), (CW12), (ca12), &_ca13, (W)); \
    u8 _p13 = w2_gx((u13), _ca13, (W)); \
    u8 _ok13 = ((u1)((CW13) ^ (t13))) ? _p13 : w2_gn(_p13, (W)); \
    (OUT) = w2_ga(_ok12, _ok13, (W)); \
} while (0)

#define W2_RUN_U14B_BODY(R15, R16, R17, CW11, CW12, CW13) do { \
    u1 sum14 = (u1)(u14b + r0[14]); \
    u1 t12 = (u1)((2u - s2->m3) & 1u), t13 = (u1)(((2u - s2->m3) >> 1u) & 1u); \
    u8 u17_1 = w2_gn(u17_0, W), c14_1 = w2_gn(c14_0, W); \
    u8 cy15_A = (sum14 == 0u) ? 0u : (sum14 == 1u) ? c14_0 : w2_gb(1u, W); \
    u8 z15_A, cy16_A, z16_A, cy17_A, z17_A, cy18_A, z17_B, cy18_B; \
    w2_faW_r_k(u15,   (R15), cy15_A, &z15_A, &cy16_A, W); \
    w2_faW_r_k(u16,   (R16), cy16_A, &z16_A, &cy17_A, W); \
    w2_faW_r_k(u17_0, (R17), cy17_A, &z17_A, &cy18_A, W); \
    w2_faW_r_k(u17_1, (R17), cy17_A, &z17_B, &cy18_B, W); \
    u8 u11_A = w2_gx(u11_b, z15_A, W), u12_A = w2_gx(u12_b, z16_A, W); \
    u8 u13_A = w2_gx(u13_b, z17_A, W), u13_B = w2_gx(u13_b, z17_B, W); \
    u8 ok_c18_A = w2_gn(w2_gx(cy18_A, c18, W), W), ok_c18_B = w2_gn(w2_gx(cy18_B, c18, W), W); \
    u8 ca12_0; w2_faW_r_ck(u11_A, (CW11), c11_a0, &ca12_0, W); \
    u8 _oa, _ob; \
    W2_OK_A12_13_K((CW12), (CW13), u12_A, u13_A, ca12_0, t12, t13, W, _oa); \
    W2_OK_A12_13_K((CW12), (CW13), u12_A, u13_B, ca12_0, t12, t13, W, _ob); \
    u8 ok_A_b0 = w2_ga(ok_c18_A, _oa, W), ok_B_b0 = w2_ga(ok_c18_B, _ob, W); \
    u8 ca12_1; w2_faW_r_ck(u11_A, (CW11), c11_a1, &ca12_1, W); \
    if (sum14 != 1u) { \
        u8 _oa1, _ob1; \
        W2_OK_A12_13_K((CW12), (CW13), u12_A, u13_A, ca12_1, t12, t13, W, _oa1); \
        W2_OK_A12_13_K((CW12), (CW13), u12_A, u13_B, ca12_1, t12, t13, W, _ob1); \
        u8 ok_A_b1 = w2_ga(ok_c18_A, _oa1, W), ok_B_b1 = w2_ga(ok_c18_B, _ob1, W); \
        AU_ADD(s2_dec, 4ULL); \
        if (ok_A_b0) { w2_drain_ok(cu,s2,li,r0,r1,d0,d1,0u,u14b,dt_valid,ok_A_b0,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u11_A,u12_A,u13_A,u15,u16,u17_0,u18,u19,u20,u21_0,z7,z8,z9,z10_b0_d0,z10_b0_d1,z15_A,z16_A,z17_A,c11_b0_d0,c11_b0_d1,c14_0); if(s2->ctx->found||s2->ctx->abort_sw)return; } \
        if (ok_B_b0) { w2_drain_ok(cu,s2,li,r0,r1,d0,d1,1u,u14b,dt_valid,ok_B_b0,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u11_A,u12_A,u13_B,u15,u16,u17_1,u18,u19,u20,u21_0,z7,z8,z9,z10_b0_d0,z10_b0_d1,z15_A,z16_A,z17_B,c11_b0_d0,c11_b0_d1,c14_1); if(s2->ctx->found||s2->ctx->abort_sw)return; } \
        if (ok_A_b1) { w2_drain_ok(cu,s2,li,r0,r1,d0,d1,0u,u14b,dt_valid,ok_A_b1,u4v,u5v,u6v,u7v,u8v,u9v,u10_1,u11_A,u12_A,u13_A,u15,u16,u17_0,u18,u19,u20,u21_1,z7,z8,z9,z10_b1_d0,z10_b1_d1,z15_A,z16_A,z17_A,c11_b1_d0,c11_b1_d1,c14_1); if(s2->ctx->found||s2->ctx->abort_sw)return; } \
        if (ok_B_b1) { w2_drain_ok(cu,s2,li,r0,r1,d0,d1,1u,u14b,dt_valid,ok_B_b1,u4v,u5v,u6v,u7v,u8v,u9v,u10_1,u11_A,u12_A,u13_B,u15,u16,u17_1,u18,u19,u20,u21_1,z7,z8,z9,z10_b1_d0,z10_b1_d1,z15_A,z16_A,z17_B,c11_b1_d0,c11_b1_d1,c14_0); } \
    } else { \
        u8 _ob1; \
        W2_OK_A12_13_K((CW12), (CW13), u12_A, u13_B, ca12_1, t12, t13, W, _ob1); \
        u8 ok_B_b1 = w2_ga(ok_c18_B, _ob1, W); \
        AU_ADD(s2_dec, 2ULL); \
        if (ok_A_b0) { w2_drain_ok(cu,s2,li,r0,r1,d0,d1,0u,u14b,dt_valid,ok_A_b0,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u11_A,u12_A,u13_A,u15,u16,u17_0,u18,u19,u20,u21_0,z7,z8,z9,z10_b0_d0,z10_b0_d1,z15_A,z16_A,z17_A,c11_b0_d0,c11_b0_d1,c14_0); if(s2->ctx->found||s2->ctx->abort_sw)return; } \
        if (ok_B_b1) { w2_drain_ok(cu,s2,li,r0,r1,d0,d1,1u,u14b,dt_valid,ok_B_b1,u4v,u5v,u6v,u7v,u8v,u9v,u10_1,u11_A,u12_A,u13_B,u15,u16,u17_1,u18,u19,u20,u21_1,z7,z8,z9,z10_b1_d0,z10_b1_d1,z15_A,z16_A,z17_B,c11_b1_d0,c11_b1_d1,c14_0); if(s2->ctx->found||s2->ctx->abort_sw)return; } \
        u8 p15 = (R15) ? w2_gn(u15, W) : u15, p16 = (R16) ? w2_gn(u16, W) : u16, P16 = w2_ga(p15, p16, W); \
        u8 z15_C = w2_gn(z15_A, W), z16_C = w2_gx(z16_A, p15, W), cy17_C = w2_gx(cy17_A, P16, W); \
        u8 z17_C, cy18_C, z17_D, cy18_D; \
        w2_faW_r_k(u17_1, (R17), cy17_C, &z17_C, &cy18_C, W); \
        w2_faW_r_k(u17_0, (R17), cy17_C, &z17_D, &cy18_D, W); \
        u8 u11_C = w2_gn(u11_A, W), u12_C = w2_gx(u12_b, z16_C, W), u13_C = w2_gx(u13_b, z17_C, W), u13_D = w2_gx(u13_b, z17_D, W); \
        u8 ok_c18_C = w2_gn(w2_gx(cy18_C, c18, W), W), ok_c18_D = w2_gn(w2_gx(cy18_D, c18, W), W); \
        u8 ca12_C0, ca12_C1; \
        w2_faW_r_ck(u11_C, (CW11), c11_a0, &ca12_C0, W); \
        w2_faW_r_ck(u11_C, (CW11), c11_a1, &ca12_C1, W); \
        u8 _oc, _od; \
        W2_OK_A12_13_K((CW12), (CW13), u12_C, u13_C, ca12_C0, t12, t13, W, _oc); \
        W2_OK_A12_13_K((CW12), (CW13), u12_C, u13_D, ca12_C1, t12, t13, W, _od); \
        u8 ok_C_b0 = w2_ga(ok_c18_C, _oc, W), ok_D_b1 = w2_ga(ok_c18_D, _od, W); \
        AU_ADD(s2_dec, 2ULL); \
        if (ok_C_b0) { w2_drain_ok(cu,s2,li,r0,r1,d0,d1,1u,u14b,dt_valid,ok_C_b0,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u11_C,u12_C,u13_C,u15,u16,u17_1,u18,u19,u20,u21_0,z7,z8,z9,z10_b0_d0,z10_b0_d1,z15_C,z16_C,z17_C,c11_b0_d0,c11_b0_d1,c14_1); if(s2->ctx->found||s2->ctx->abort_sw)return; } \
        if (ok_D_b1) { w2_drain_ok(cu,s2,li,r0,r1,d0,d1,0u,u14b,dt_valid,ok_D_b1,u4v,u5v,u6v,u7v,u8v,u9v,u10_1,u11_C,u12_C,u13_D,u15,u16,u17_0,u18,u19,u20,u21_1,z7,z8,z9,z10_b1_d0,z10_b1_d1,z15_C,z16_C,z17_D,c11_b1_d0,c11_b1_d1,c14_1); } \
    } \
} while (0)

#define W2_DEF_U14B_CW(CW11, CW12, CW13) \
static inline void w2_run_u14b_cw##CW11##CW12##CW13( \
    const w2_cu_t *cu, const w2_s2c_t *s2, u8 li, \
    const u1 r0[22], const u1 r1[22], u1 dt_valid, \
    u32 d0, u32 d1, u1 u14b, \
    u8 u4v, u8 u5v, u8 u6v, u8 u7v, u8 u8v, u8 u9v, \
    u8 u10_0, u8 u10_1, u8 c11_a0, u8 c11_a1, \
    u8 u15, u8 u16, u8 u17_0, u8 u18, u8 u19, u8 u20, \
    u8 u21_0, u8 u21_1, u8 c14_0, u8 c18, \
    u8 u11_b, u8 u12_b, u8 u13_b, \
    u8 z7, u8 z8, u8 z9, \
    u8 z10_b0_d0, u8 z10_b0_d1, u8 z10_b1_d0, u8 z10_b1_d1, \
    u8 c11_b0_d0, u8 c11_b0_d1, u8 c11_b1_d0, u8 c11_b1_d1, int W) { \
    u32 r157 = (u32)r0[15] | ((u32)r0[16] << 1u) | ((u32)r0[17] << 2u); \
    AU_ADD(s2_dec, 3ULL); \
    if (!(r157 & 4u)) { \
        if (!(r157 & 2u)) { \
            if (!(r157 & 1u)) W2_RUN_U14B_BODY(0u, 0u, 0u, CW11, CW12, CW13); \
            else              W2_RUN_U14B_BODY(1u, 0u, 0u, CW11, CW12, CW13); \
        } else { \
            if (!(r157 & 1u)) W2_RUN_U14B_BODY(0u, 1u, 0u, CW11, CW12, CW13); \
            else              W2_RUN_U14B_BODY(1u, 1u, 0u, CW11, CW12, CW13); \
        } \
    } else { \
        if (!(r157 & 2u)) { \
            if (!(r157 & 1u)) W2_RUN_U14B_BODY(0u, 0u, 1u, CW11, CW12, CW13); \
            else              W2_RUN_U14B_BODY(1u, 0u, 1u, CW11, CW12, CW13); \
        } else { \
            if (!(r157 & 1u)) W2_RUN_U14B_BODY(0u, 1u, 1u, CW11, CW12, CW13); \
            else              W2_RUN_U14B_BODY(1u, 1u, 1u, CW11, CW12, CW13); \
        } \
    } \
}

W2_DEF_U14B_CW(0,0,0)
W2_DEF_U14B_CW(1,0,0)
W2_DEF_U14B_CW(0,1,0)
W2_DEF_U14B_CW(1,1,0)
W2_DEF_U14B_CW(0,0,1)
W2_DEF_U14B_CW(1,0,1)
W2_DEF_U14B_CW(0,1,1)
W2_DEF_U14B_CW(1,1,1)

static inline void w2_run_u14b(const w2_cu_t *cu, const w2_s2c_t *s2, u8 li,
                               const u1 r0[22], const u1 r1[22], u1 dt_valid,
                               u32 d0, u32 d1, u1 u14b,
                               u8 u4v, u8 u5v, u8 u6v, u8 u7v, u8 u8v, u8 u9v,
                               u8 u10_0, u8 u10_1, u8 c11_a0, u8 c11_a1,
                               u8 u15, u8 u16, u8 u17_0, u8 u18, u8 u19, u8 u20,
                               u8 u21_0, u8 u21_1, u8 c14_0, u8 c18,
                               u8 u11_b, u8 u12_b, u8 u13_b,
                               u8 z7, u8 z8, u8 z9,
                               u8 z10_b0_d0, u8 z10_b0_d1, u8 z10_b1_d0, u8 z10_b1_d1,
                               u8 c11_b0_d0, u8 c11_b0_d1, u8 c11_b1_d0, u8 c11_b1_d1, int W) {
    u32 cw113 = (u32)cu->cw[11] | ((u32)cu->cw[12] << 1u) | ((u32)cu->cw[13] << 2u);
    AU_ADD(s2_dec, 3ULL);
    if (!(cw113 & 4u)) {
        if (!(cw113 & 2u)) {
            if (!(cw113 & 1u)) w2_run_u14b_cw000(cu,s2,li,r0,r1,dt_valid,d0,d1,u14b,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u10_1,c11_a0,c11_a1,u15,u16,u17_0,u18,u19,u20,u21_0,u21_1,c14_0,c18,u11_b,u12_b,u13_b,z7,z8,z9,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,W);
            else               w2_run_u14b_cw100(cu,s2,li,r0,r1,dt_valid,d0,d1,u14b,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u10_1,c11_a0,c11_a1,u15,u16,u17_0,u18,u19,u20,u21_0,u21_1,c14_0,c18,u11_b,u12_b,u13_b,z7,z8,z9,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,W);
        } else {
            if (!(cw113 & 1u)) w2_run_u14b_cw010(cu,s2,li,r0,r1,dt_valid,d0,d1,u14b,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u10_1,c11_a0,c11_a1,u15,u16,u17_0,u18,u19,u20,u21_0,u21_1,c14_0,c18,u11_b,u12_b,u13_b,z7,z8,z9,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,W);
            else               w2_run_u14b_cw110(cu,s2,li,r0,r1,dt_valid,d0,d1,u14b,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u10_1,c11_a0,c11_a1,u15,u16,u17_0,u18,u19,u20,u21_0,u21_1,c14_0,c18,u11_b,u12_b,u13_b,z7,z8,z9,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,W);
        }
    } else {
        if (!(cw113 & 2u)) {
            if (!(cw113 & 1u)) w2_run_u14b_cw001(cu,s2,li,r0,r1,dt_valid,d0,d1,u14b,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u10_1,c11_a0,c11_a1,u15,u16,u17_0,u18,u19,u20,u21_0,u21_1,c14_0,c18,u11_b,u12_b,u13_b,z7,z8,z9,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,W);
            else               w2_run_u14b_cw101(cu,s2,li,r0,r1,dt_valid,d0,d1,u14b,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u10_1,c11_a0,c11_a1,u15,u16,u17_0,u18,u19,u20,u21_0,u21_1,c14_0,c18,u11_b,u12_b,u13_b,z7,z8,z9,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,W);
        } else {
            if (!(cw113 & 1u)) w2_run_u14b_cw011(cu,s2,li,r0,r1,dt_valid,d0,d1,u14b,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u10_1,c11_a0,c11_a1,u15,u16,u17_0,u18,u19,u20,u21_0,u21_1,c14_0,c18,u11_b,u12_b,u13_b,z7,z8,z9,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,W);
            else               w2_run_u14b_cw111(cu,s2,li,r0,r1,dt_valid,d0,d1,u14b,u4v,u5v,u6v,u7v,u8v,u9v,u10_0,u10_1,c11_a0,c11_a1,u15,u16,u17_0,u18,u19,u20,u21_0,u21_1,c14_0,c18,u11_b,u12_b,u13_b,z7,z8,z9,z10_b0_d0,z10_b0_d1,z10_b1_d0,z10_b1_d1,c11_b0_d0,c11_b0_d1,c11_b1_d0,c11_b1_d1,W);
        }
    }
}

/* Tail for a specific r[17..21] pair (gp=0:13/33, 1:15/35, 2:0f/2f, 3:1f/3f), sharing b=0..16! */
static inline void w2_run_ga3_tail(const w2_cu_t *cu, const w2_s2c_t *s2, u8 li,
                                   const u1 r0_base[22], const u1 r1_base[22], u1 dt_car,
                                   u32 d0, u32 d1, u8 u4v, u8 u5v, u8 u6v, u8 u7v, u8 u8v, u8 u9v,
                                   u8 u10_0, u8 u10_1, u8 c11_a0, u8 c11_a1,
                                   u8 u18, u8 u19, u8 u20, u8 u21_0, u8 u21_1,
                                   u8 z7, u8 z8, u8 z9,
                                   u8 z10_b0_d0, u8 z10_b0_d1, u8 z10_b1_d0, u8 z10_b1_d1,
                                   u8 c11_b0_d0, u8 c11_b0_d1, u8 c11_b1_d0, u8 c11_b1_d1,
                                   u8 u15_b, u8 u16_b, u8 u17_b, u8 u11_b, u8 u12_b, u8 u13_b,
                                   u1 c14_u0r14, u32 r_o0, u32 r_o1, u32 delta_hi, u8 gp_id, int W) {
    u1 r0[22], r1[22];
    if (delta_hi == 0u) {
        for (u32 i = 0u; i < 22u; i++) { r0[i] = r0_base[i]; r1[i] = r1_base[i]; }
    } else {
        u32 ro0 = (r_o0 + delta_hi) & 0x3fffffu;
        for (u32 i = 0u; i < 17u; i++) r0[i] = r0_base[i];
        for (u32 i = 17u; i < 22u; i++) r0[i] = (u1)((ro0 >> i) & 1u);
        if (dt_car) {
            u32 ro1 = (r_o1 + delta_hi) & 0x3fffffu;
            for (u32 i = 0u; i < 17u; i++) r1[i] = r1_base[i];
            for (u32 i = 17u; i < 22u; i++) r1[i] = (u1)((ro1 >> i) & 1u);
        } else {
            for (u32 i = 0u; i < 17u; i++) r1[i] = r1_base[i];
            for (u32 i = 17u; i < 22u; i++) r1[i] = r0[i];
        }
        AU_ADD(s2_g1, 8ULL);
    }
    w2_s2c_t s2g = *s2; s2g.gp_id = gp_id;
    u32 r180 = (u32)r0[18] | ((u32)r0[19] << 1u) | ((u32)r0[20] << 2u);
    AU_ADD(s2_dec, 3ULL);
    #define W2_GA3_R(R18, R19, R20) do { \
        u8 p18 = (R18) ? w2_gn(u18, W) : u18, p19 = (R19) ? w2_gn(u19, W) : u19, p20 = (R20) ? w2_gn(u20, W) : u20; \
        u8 P20 = w2_ga(p18, p19, W), P210 = w2_ga(P20, p20, W); \
        u8 c18_0 = w2_gx(w2_gx(u10_0, u21_0, W), w2_gx(w2_gx(z7, u4v, W), p18, W), W); \
        u8 _cy19, z19_0, _cy20, z20_0, cy21; \
        w2_faW_r_ck(u18, (R18), c18_0, &_cy19, W); \
        w2_faW_r_k(u19, (R19), _cy19, &z19_0, &_cy20, W); \
        w2_faW_r_k(u20, (R20), _cy20, &z20_0, &cy21, W); \
        u8 z21_00 = w2_gx(w2_gx(u21_0, cy21, W), w2_gb(r0[21], W), W); \
        u8 u15_0 = w2_gx(u15_b, z19_0, W), u16_0 = w2_gx(u16_b, z20_0, W); \
        u8 u17_00 = w2_gx(w2_gx(u17_b, z10_b0_d0, W), z21_00, W); \
        u8 c14_00 = w2_gx(w2_gx(w2_gb(c14_u0r14, W), u21_0, W), u17_00, W); \
        for (u1 u14b = 0u; u14b < 2u; u14b++) { \
            u8 c18 = u14b ? w2_gn(c18_0, W) : c18_0; \
            u8 u15 = u14b ? w2_gx(u15_0, p18, W) : u15_0; \
            u8 u16 = u14b ? w2_gx(u16_0, P20, W) : u16_0; \
            u8 u17_0 = u14b ? w2_gx(u17_00, P210, W) : u17_00; \
            u8 c14_0 = u14b ? w2_gn(w2_gx(c14_00, P210, W), W) : c14_00; \
            w2_run_u14b(cu, &s2g, li, r0, r1, w2_n1(dt_car), d0, d1, u14b, \
                        u4v, u5v, u6v, u7v, u8v, u9v, u10_0, u10_1, c11_a0, c11_a1, \
                        u15, u16, u17_0, u18, u19, u20, u21_0, u21_1, c14_0, c18, \
                        u11_b, u12_b, u13_b, z7, z8, z9, \
                        z10_b0_d0, z10_b0_d1, z10_b1_d0, z10_b1_d1, \
                        c11_b0_d0, c11_b0_d1, c11_b1_d0, c11_b1_d1, W); \
            if (s2->ctx->found || s2->ctx->abort_sw) return; \
        } \
    } while (0)
    if (!(r180 & 4u)) {
        if (!(r180 & 2u)) { if (!(r180 & 1u)) W2_GA3_R(0u,0u,0u); else W2_GA3_R(1u,0u,0u); }
        else              { if (!(r180 & 1u)) W2_GA3_R(0u,1u,0u); else W2_GA3_R(1u,1u,0u); }
    } else {
        if (!(r180 & 2u)) { if (!(r180 & 1u)) W2_GA3_R(0u,0u,1u); else W2_GA3_R(1u,0u,1u); }
        else              { if (!(r180 & 1u)) W2_GA3_R(0u,1u,1u); else W2_GA3_R(1u,1u,1u); }
    }
    #undef W2_GA3_R
}

typedef struct { u1 z0, z1, z2, z3, c4; u8 z4, z5, z6, c7, u18; } w2_ot_pre_t;

static inline void w2_compute_ot_pre(const w2_cu_t *cu, u8 li, const u1 r0_6[7],
                                     u8 u4v, u8 u5v, u8 u6v, u8 u7v, int W, w2_ot_pre_t *op) {
    u1 cy;
    w2_fa1_r(cu->u0[li],  r0_6[0], 0u, &op->z0, &cy);
    w2_fa1_r(cu->u1b[li], r0_6[1], cy, &op->z1, &cy);
    w2_fa1_r(cu->u2[li],  r0_6[2], cy, &op->z2, &cy);
    w2_fa1_r(cu->u3[li],  r0_6[3], cy, &op->z3, &op->c4);
    u8 c8 = w2_gb(op->c4, W);
    w2_faW_r(u4v, r0_6[4], c8, &op->z4, &c8, W);
    w2_faW_r(u5v, r0_6[5], c8, &op->z5, &c8, W);
    w2_faW_r(u6v, r0_6[6], c8, &op->z6, &op->c7, W);
    op->u18 = w2_gx(u7v, w2_gb(w2_x1(op->z0, cu->u3[li]), W), W);
}

static inline void w2_run_dt_dr(const w2_cu_t *cu, const w2_s2c_t *s2, u8 li, u1 is_j,
                                u32 r_o0, u32 d0, u8 u4v, u8 u5v, u8 u6v, u8 u7v, u8 u8v, u8 c9v,
                                const w2_ot_pre_t *op, u8 z7, u8 z8, u8 c9z, int W) {
    u32 d1 = d0 + R39_DT_STEP;
    u1 r0[22]; for (u32 i = 0u; i < 22u; i++) r0[i] = (u1)((r_o0 >> i) & 1u);
    u1 dt_car = (u1)(r0[10] & r0[11] & r0[12] & r0[13]);
    AU_ADD(s2_g1, 3ULL); AU_ADD(s2_dec, 1ULL);
    u32 r_o1 = 0u;
    u1 r1[22];
    if (dt_car) {
        r_o1 = w2_step22(r_o0, R39_DT_STEP, 10);
        for (u32 i = 0u; i < 22u; i++) r1[i] = (u1)((r_o1 >> i) & 1u);
    } else {
        for (u32 i = 0u; i < 22u; i++) r1[i] = r0[i];
        r1[10] = w2_n1(r0[10]);
        r1[11] = (u1)(r0[11] ^ r0[10]);
        r1[12] = (u1)(r0[12] ^ (r0[10] & r0[11]));
        r1[13] = (u1)(r0[13] ^ (r0[10] & r0[11] & r0[12]));
        AU_ADD(s2_g1, 5ULL);
    }
    u1 d17 = (u1)((s2->fid >> 1u) & 1u);
    u8 u15_b = w2_gx(w2_gx(z8, op->z4, W), w2_gx(u5v, u7v, W), W);
    u8 u11_b = w2_gx(w2_gx(w2_gx(w2_gb(cu->u1b[li], W), op->u18, W), u7v, W), op->z4, W);
    u1 c14_u0r14 = w2_x1(cu->u0[li], r0[14]);
    static const u32 G_DELTA[4] = { 0u, 0x020000u, 0x3c0000u, 0x0c0000u }; /* 13, 15, 0f, 1f */
    u32 nb9 = is_j ? 1u : 2u;
    for (u32 b9 = 0u; b9 < nb9; b9++) {
        u8 u9v, c10;
        if (b9 == 0u) { u9v = cu->cw[9] ? w2_gn(c9v, W) : c9v; c10 = cu->cw[9] ? w2_gb(1u, W) : c9v; }
        else          { u9v = cu->cw[9] ? c9v : w2_gn(c9v, W); c10 = cu->cw[9] ? c9v : 0u; }
        u8 z9, c10z; w2_faW_r(u9v, r0[9], c9z, &z9, &c10z, W);
        u8 u19 = w2_gx(w2_gx(u8v, u4v, W), w2_gb(op->z1, W), W);
        u8 u20 = w2_gx(w2_gx(u9v, u5v, W), w2_gb(op->z2, W), W);
        u8 u16_b = w2_gx(w2_gx(z9, op->z5, W), w2_gx(u6v, u8v, W), W);
        u8 u17_b = w2_gx(w2_gx(op->z6, u7v, W), u9v, W);
        u8 u12_b = w2_gx(w2_gx(w2_gx(w2_gb(cu->u2[li], W), u19, W), u8v, W), op->z5, W);
        u8 u13_b = w2_gx(w2_gx(w2_gx(w2_gb(cu->u3[li], W), u20, W), u9v, W), op->z6, W);
        u8 u10_0 = cu->cw[10] ? w2_gn(c10, W) : c10, c11_a0 = cu->cw[10] ? w2_gb(1u, W) : c10;
        u8 u10_1 = w2_gn(u10_0, W), c11_a1 = cu->cw[10] ? c10 : 0u;
        u8 z10_b0_d0, c11_b0_d0; w2_faW_r(u10_0, r0[10], c10z, &z10_b0_d0, &c11_b0_d0, W);
        u8 z10_b0_d1 = w2_gn(z10_b0_d0, W), c11_b0_d1 = r0[10] ? w2_ga(u10_0, c10z, W) : w2_go(u10_0, c10z, W);
        u8 z10_b1_d0 = z10_b0_d1, z10_b1_d1 = z10_b0_d0;
        u8 c11_b1_d0 = r0[10] ? w2_go(u10_1, c10z, W) : w2_ga(u10_1, c10z, W);
        u8 c11_b1_d1 = r0[10] ? w2_ga(u10_1, c10z, W) : w2_go(u10_1, c10z, W);
        u8 u21_0 = w2_gx(w2_gx(u10_0, u6v, W), w2_gb(op->z3, W), W), u21_1 = w2_gn(u21_0, W);

        u32 n_gp = (d17 == 0u) ? (1u + (u32)R39_EXTRA_GA3) : 1u;
        for (u32 gp = 0u; gp < n_gp; gp++) {
            w2_run_ga3_tail(cu, s2, li, r0, r1, dt_car, d0, d1, u4v, u5v, u6v, u7v, u8v, u9v,
                            u10_0, u10_1, c11_a0, c11_a1, op->u18, u19, u20, u21_0, u21_1,
                            z7, z8, z9, z10_b0_d0, z10_b0_d1, z10_b1_d0, z10_b1_d1,
                            c11_b0_d0, c11_b0_d1, c11_b1_d0, c11_b1_d1,
                            u15_b, u16_b, u17_b, u11_b, u12_b, u13_b,
                            c14_u0r14, r_o0, r_o1, G_DELTA[gp], (u8)gp, W);
            if (s2->ctx->found || s2->ctx->abort_sw) return;
        }
    }
    if (dt_car) {
        u1 c14_u0r14_1 = w2_x1(cu->u0[li], r1[14]);
        u32 nb9 = is_j ? 1u : 2u;
    for (u32 b9 = 0u; b9 < nb9; b9++) {
            u8 u9v, c10;
            if (b9 == 0u) { u9v = cu->cw[9] ? w2_gn(c9v, W) : c9v; c10 = cu->cw[9] ? w2_gb(1u, W) : c9v; }
            else          { u9v = cu->cw[9] ? c9v : w2_gn(c9v, W); c10 = cu->cw[9] ? c9v : 0u; }
            u8 z9, c10z; w2_faW_r(u9v, r1[9], c9z, &z9, &c10z, W);
            u8 u19 = w2_gx(w2_gx(u8v, u4v, W), w2_gb(op->z1, W), W);
            u8 u20 = w2_gx(w2_gx(u9v, u5v, W), w2_gb(op->z2, W), W);
            u8 u16_b = w2_gx(w2_gx(z9, op->z5, W), w2_gx(u6v, u8v, W), W);
            u8 u17_b = w2_gx(w2_gx(op->z6, u7v, W), u9v, W);
            u8 u12_b = w2_gx(w2_gx(w2_gx(w2_gb(cu->u2[li], W), u19, W), u8v, W), op->z5, W);
            u8 u13_b = w2_gx(w2_gx(w2_gx(w2_gb(cu->u3[li], W), u20, W), u9v, W), op->z6, W);
            u8 u10_0 = cu->cw[10] ? w2_gn(c10, W) : c10, c11_a0 = cu->cw[10] ? w2_gb(1u, W) : c10;
            u8 u10_1 = w2_gn(u10_0, W), c11_a1 = cu->cw[10] ? c10 : 0u;
            u8 z10_b0, c11_b0; w2_faW_r(u10_0, r1[10], c10z, &z10_b0, &c11_b0, W);
            u8 z10_b1 = w2_gn(z10_b0, W);
            u8 c11_b1 = r1[10] ? w2_go(u10_1, c10z, W) : w2_ga(u10_1, c10z, W);
            u8 u21_0 = w2_gx(w2_gx(u10_0, u6v, W), w2_gb(op->z3, W), W), u21_1 = w2_gn(u21_0, W);

            u32 n_gp = (d17 == 0u) ? (1u + (u32)R39_EXTRA_GA3) : 1u;
            for (u32 gp = 0u; gp < n_gp; gp++) {
                w2_run_ga3_tail(cu, s2, li, r1, r1, 1u, d1, d1, u4v, u5v, u6v, u7v, u8v, u9v,
                                u10_0, u10_1, c11_a0, c11_a1, op->u18, u19, u20, u21_0, u21_1,
                                z7, z8, z9, z10_b0, z10_b0, z10_b1, z10_b1,
                                c11_b0, c11_b0, c11_b1, c11_b1,
                                u15_b, u16_b, u17_b, u11_b, u12_b, u13_b,
                                c14_u0r14_1, r_o1, r_o1, G_DELTA[gp], (u8)gp, W);
                if (s2->ctx->found || s2->ctx->abort_sw) return;
            }
        }
    }
}

static inline void w2_sweep_claw(w2_ctx_t *ctx, const w2_claw_t *cl) {
    if (!w2_lt_u32_cap((u32)ctx->st->claws, R39_W2_CAP_CLAW)) { ctx->abort_sw = 1u; return; }
    ctx->st->claws++; AU_ADD(s2_add32, 1ULL); AU_ADD(s2_dec, 1ULL);
    AU_ADD(claws_by_fid[(cl->id6 >> 2u) & 3u], 1ULL);
    w2_cu_t cu;
    w2_prep_cu_all(cl->cw2_p, &cu);
    AU_ADD(s2_add32, 3ULL);
    u32 r_a = (cl->cp0 + cl->cw2_p - ctx->sc->k10_c) & 0x3fffffu;
    u32 r_R1 = (r_a + W2_O18[0] + 0x1366ddu) & 0x3fffffu;

    static const struct { u8 li; u8 is_b0; u32 off; int tz; } FAMS[8] = {
        { 1u, 0u, 0x000000u, 0 }, /* 66dd_9 (W=8) */
        { 0u, 0u, 0x3ffffeu, 1 }, /* 66db_8 (W=8) */
        { 1u, 0u, 0x3ffffeu, 1 }, /* 66db_9 (W=8) */
        { 2u, 0u, 0x000002u, 1 }, /* 66df_b (W=8) */
        { 1u, 1u, 0x000020u, 5 }, /* 66fd_9 (W=4) */
        { 0u, 1u, 0x00001eu, 1 }, /* 66fb_8 (W=4) */
        { 1u, 1u, 0x00001eu, 1 }, /* 66fb_9 (W=4) */
        { 2u, 1u, 0x000022u, 1 }, /* 66ff_b (W=4) */
    };
    u8 id6 = cl->id6;
    w2_s2c_t s2;
    s2.ctx = ctx; s2.cl = cl;
    s2.m3  = (u8)((id6 >> 4u) & 3u);
    s2.fid = (u8)((id6 >> 2u) & 3u);
    s2.dtp = (u8)(id6 & 1u);
    s2.gp_id = 0u; s2.fam_id = 0u;

    for (u32 oi = 0u; oi < 18u; oi++) {
        u32 o_val = W2_O18[oi];
        if (oi > 0u) {
            u32 delta = (o_val - W2_O18[oi - 1u]) & 0x3fffffu;
            r_R1 = w2_step22(r_R1, delta, (int)__builtin_ctz(delta));
        }
#if (R39_FAMS_MASK == 0x11u)
        /* Fast shared path: DR1(66dd_9,W=8) + DR0(66fd_9,W=4) share z0..z3/c4!
         * Optional DJ1(69dd,W=4) + DJ0(69fd,W=2) share opR1/opR0 + z7..c8! */
        u8 li = 1u;
        u1 c4 = 0u; /* R39_FAMS_MASK==0x11u stores the unique c4=cu.c4[1] slot at index 0 */
        u1 rR1_7[7]; for (u32 i = 0u; i < 7u; i++) rR1_7[i] = (u1)((r_R1 >> i) & 1u);
        w2_ot_pre_t opR1;
        w2_compute_ot_pre(&cu, li, rR1_7, cu.u4_8[c4], cu.u5_8[c4], cu.u6_8[c4], cu.u7_8[c4], 8, &opR1);
        /* DR0 shares z0..z3 & c4 (only bits 4..6 differ: +0x20!) */
        u32 r_R0 = w2_step22(r_R1, 0x20u, 5);
        w2_ot_pre_t opR0;
        {
            opR0.z0 = opR1.z0; opR0.z1 = opR1.z1; opR0.z2 = opR1.z2; opR0.z3 = opR1.z3; opR0.c4 = opR1.c4;
            u8 c8 = w2_gb(opR0.c4, 4);
            w2_faW_r(cu.u4_r0[c4], (u1)((r_R0 >> 4u) & 1u), c8, &opR0.z4, &c8, 4);
            w2_faW_r(cu.u5_r0[c4], (u1)((r_R0 >> 5u) & 1u), c8, &opR0.z5, &c8, 4);
            w2_faW_r(cu.u6_r0[c4], (u1)((r_R0 >> 6u) & 1u), c8, &opR0.z6, &opR0.c7, 4);
            opR0.u18 = w2_gx(cu.u7_r0[c4], w2_gb(w2_x1(opR0.z0, cu.u3[li]), 4), 4);
        }
#if R39_USE_DJ
        w2_ot_pre_t opJ1, opJ0;
        opJ1.z0=opR1.z0; opJ1.z1=opR1.z1; opJ1.z2=opR1.z2; opJ1.z3=opR1.z3; opJ1.c4=opR1.c4;
        opJ1.z4=(u8)(opR1.z4>>4); opJ1.z5=(u8)(opR1.z5>>4); opJ1.z6=(u8)(opR1.z6>>4); opJ1.c7=(u8)(opR1.c7>>4); opJ1.u18=(u8)(opR1.u18>>4);
        opJ0.z0=opR0.z0; opJ0.z1=opR0.z1; opJ0.z2=opR0.z2; opJ0.z3=opR0.z3; opJ0.c4=opR0.c4;
        opJ0.z4=(u8)(opR0.z4>>2); opJ0.z5=(u8)(opR0.z5>>2); opJ0.z6=(u8)(opR0.z6>>2); opJ0.c7=(u8)(opR0.c7>>2); opJ0.u18=(u8)(opR0.u18>>2);
#endif
        for (u32 ot = 0u; ot < 2u; ot++) {
            u32 d0 = o_val + (ot ? R39_OT_STEP : 0u);
            u32 rR1_o = ot ? w2_step22(r_R1, R39_OT_STEP, 7) : r_R1;
            u8 z7_8, z8_8, c8_8, c9z_8;
            w2_faW_r(cu.u7_8[c4], (u1)((rR1_o >> 7u) & 1u), opR1.c7, &z7_8, &c8_8, 8);
            w2_faW_r(cu.u8_8[c4], (u1)((rR1_o >> 8u) & 1u), c8_8,    &z8_8, &c9z_8, 8);
            s2.fam_id = 0u;
            w2_run_dt_dr(&cu, &s2, li, 0u, rR1_o, d0, cu.u4_8[c4], cu.u5_8[c4], cu.u6_8[c4], cu.u7_8[c4], cu.u8_8[c4], cu.c9_8[c4],
                         &opR1, z7_8, z8_8, c9z_8, 8);
            if (ctx->found || ctx->abort_sw) return;
#if R39_USE_DJ
            u32 rJ1_o = w2_step22(rR1_o, 0x300u, 8);
            u8 z7_j1 = (u8)(z7_8 >> 4), c8_j1 = (u8)(c8_8 >> 4), z8_j1, c9z_j1;
            w2_faW_r((u8)(cu.u8_8[c4] >> 4), (u1)((rJ1_o >> 8u) & 1u), c8_j1, &z8_j1, &c9z_j1, 4);
            s2.fam_id = 1u;
            w2_run_dt_dr(&cu, &s2, li, 1u, rJ1_o, d0, (u8)(cu.u4_8[c4]>>4), (u8)(cu.u5_8[c4]>>4), (u8)(cu.u6_8[c4]>>4),
                         (u8)(cu.u7_8[c4]>>4), (u8)(cu.u8_8[c4]>>4), (u8)(cu.c9_8[c4]>>4),
                         &opJ1, z7_j1, z8_j1, c9z_j1, 4);
            if (ctx->found || ctx->abort_sw) return;
#endif
            u32 rR0_o = ot ? w2_step22(r_R0, R39_OT_STEP, 7) : r_R0;
            u8 z7_4, z8_4, c8_4, c9z_4;
            w2_faW_r(cu.u7_r0[c4], (u1)((rR0_o >> 7u) & 1u), opR0.c7, &z7_4, &c8_4, 4);
            w2_faW_r(cu.u8_r0[c4], (u1)((rR0_o >> 8u) & 1u), c8_4,    &z8_4, &c9z_4, 4);
            s2.fam_id = 4u;
            w2_run_dt_dr(&cu, &s2, li, 0u, rR0_o, d0, cu.u4_r0[c4], cu.u5_r0[c4], cu.u6_r0[c4], cu.u7_r0[c4], cu.u8_r0[c4], cu.c9_r0[c4],
                         &opR0, z7_4, z8_4, c9z_4, 4);
            if (ctx->found || ctx->abort_sw) return;
#if R39_USE_DJ
            u32 rJ0_o = w2_step22(rR0_o, 0x300u, 8);
            u8 z7_j0 = (u8)(z7_4 >> 2), c8_j0 = (u8)(c8_4 >> 2), z8_j0, c9z_j0;
            w2_faW_r((u8)(cu.u8_r0[c4] >> 2), (u1)((rJ0_o >> 8u) & 1u), c8_j0, &z8_j0, &c9z_j0, 2);
            s2.fam_id = 5u;
            w2_run_dt_dr(&cu, &s2, li, 1u, rJ0_o, d0, (u8)(cu.u4_r0[c4]>>2), (u8)(cu.u5_r0[c4]>>2), (u8)(cu.u6_r0[c4]>>2),
                         (u8)(cu.u7_r0[c4]>>2), (u8)(cu.u8_r0[c4]>>2), (u8)(cu.c9_r0[c4]>>2),
                         &opJ0, z7_j0, z8_j0, c9z_j0, 2);
            if (ctx->found || ctx->abort_sw) return;
#endif
        }
        (void)FAMS;
#else
        for (u32 fm = 0u; fm < 8u; fm++) {
            if (!((R39_FAMS_MASK >> fm) & 1u)) continue;
            u8 li = FAMS[fm].li;
            u1 c4 = cu.c4[li];
            int W = FAMS[fm].is_b0 ? 4 : 8;
            u8 u4v = FAMS[fm].is_b0 ? cu.u4_r0[c4] : cu.u4_8[c4];
            u8 u5v = FAMS[fm].is_b0 ? cu.u5_r0[c4] : cu.u5_8[c4];
            u8 u6v = FAMS[fm].is_b0 ? cu.u6_r0[c4] : cu.u6_8[c4];
            u8 u7v = FAMS[fm].is_b0 ? cu.u7_r0[c4] : cu.u7_8[c4];
            u8 u8v = FAMS[fm].is_b0 ? cu.u8_r0[c4] : cu.u8_8[c4];
            u8 c9v = FAMS[fm].is_b0 ? cu.c9_r0[c4] : cu.c9_8[c4];
            u32 r_fm = (fm == 0u) ? r_R1 : w2_step22(r_R1, FAMS[fm].off, FAMS[fm].tz);
            u1 r0_6[7]; for (u32 i = 0u; i < 7u; i++) r0_6[i] = (u1)((r_fm >> i) & 1u);
            w2_ot_pre_t op;
            w2_compute_ot_pre(&cu, li, r0_6, u4v, u5v, u6v, u7v, W, &op);
            s2.fam_id = (u8)fm;
            for (u32 ot = 0u; ot < 2u; ot++) {
                u32 d0 = o_val + (ot ? R39_OT_STEP : 0u);
                u32 r_o = ot ? w2_step22(r_fm, R39_OT_STEP, 7) : r_fm;
                u8 z7, z8, c8, c9z;
                w2_faW_r(u7v, (u1)((r_o >> 7u) & 1u), op.c7, &z7, &c8, W);
                w2_faW_r(u8v, (u1)((r_o >> 8u) & 1u), c8,    &z8, &c9z, W);
                w2_run_dt_dr(&cu, &s2, li, 0u, r_o, d0, u4v, u5v, u6v, u7v, u8v, c9v, &op, z7, z8, c9z, W);
                if (ctx->found || ctx->abort_sw) return;
            }
        }
#endif
    }
}

/* ---- Stage-1 h7 v8 (mc=0): O(1) 6-bit closed-form u16 solver ---- */
static inline u16 w2_x16(u16 a, u16 b) { AU_ADD(s1_g16,1); return (u16)(a^b); }
static inline u16 w2_a16(u16 a, u16 b) { AU_ADD(s1_g16,1); return (u16)(a&b); }
static inline u16 w2_o16(u16 a, u16 b) { AU_ADD(s1_g16,1); return (u16)(a|b); }
static inline u16 w2_n16(u16 a)        { return (u16)(~a); }
static inline u16 w2_maj16_ycx(u16 y, u16 c, u16 X) { u16 yc=w2_x16(y,c), cx=w2_x16(c,X); return w2_x16(y,w2_a16(yc,cx)); }
static inline u16 w2_maj16_c(u16 y, u1 b, u16 c) { return b ? w2_o16(y,c) : w2_a16(y,c); }
static inline u16 w2_eq16(u16 a, u16 b) { return w2_n16(w2_x16(a,b)); }
static inline u1 w2_sx(u1 a, u1 b) { AU_ADD(s1_g1,1); return (u1)(a^b); }
static inline u1 w2_smaj(u1 a, u1 b, u1 c) { AU_ADD(s1_g1,4); return (u1)(a^((a^b)&(a^c))); }
static inline u1 w2_smaj_ycx(u1 y, u1 c, u1 X) { AU_ADD(s1_g1,3); return (u1)(y^((y^c)&(c^X))); }
static inline u1 w2_bit16(u16 w, int l) { return (u1)((w>>l)&1u); }

static inline void w2_sub_const_bp(const u16 y[31], u32 cnst, int lo_out, u16 out[31]) {
    if (!cnst) { for (int b = lo_out; b < 31; b++) out[b] = y[b]; return; }
    int lo = __builtin_ctz(cnst);
    for (int b = lo_out; b < lo; b++) out[b] = y[b];
    u16 bor = 0u;
    for (int b = lo; b < 31; b++) {
        u1 cb = (u1)((cnst >> b) & 1u);
        if (b == lo) { out[b] = w2_n16(y[b]); bor = w2_n16(y[b]); }
        else if (!cb) { out[b] = w2_x16(y[b], bor); bor = w2_a16(w2_n16(y[b]), bor); }
        else          { out[b] = w2_n16(w2_x16(y[b], bor)); bor = w2_o16(w2_n16(y[b]), bor); }
    }
}

static inline u1 w2_claw_from_u(const w2_sc_t *sc, const u32 cv[8], u16 idx9, u8 plane,
                                u8 f0_id6, u32 u, w2_claw_t *out) {
    u32 pw = w2_pw_from_idx9(idx9, plane);
    u32 bv = w2_s0(u);
    AU_ADD(s1_g1, 64ULL);
    u32 t2 = w2_S0(cv[0]) + w2_maj(cv[0], cv[1], cv[2]);
    u32 t1b = cv[7] + w2_S1(cv[4]) + w2_ch(cv[4], cv[5], cv[6]);
    u32 ce0 = cv[3] - t2, ch0 = (u32)(0u - cv[6] - W2_K[1]), c9 = sc->const_c9 + t1b + t2;
    u32 a0s = c9 - pw, e0s = a0s + ce0;
    u32 sm = w2_S0(a0s) + w2_maj(a0s, cv[0], cv[1]);
    u32 t_sm = sm + w2_S1(e0s) + w2_ch(e0s, cv[4], cv[5]) - ch0;
    u32 Xv = pw + t_sm - sc->c_base;
    u32 R = Xv - (bv - u);
    AU_ADD(s1_g1, 32ULL * 10ULL + 31ULL); AU_ADD(s1_add32, 14ULL); AU_ADD(s1_dec, 1ULL);
    if ((R & 0x7fffffffu) != w2_f0_from_id6(f0_id6)) return 0u;
    u32 a1 = u + t_sm, e1 = cv[2] + a1 - sm;
    u32 cw2_p = w2_S0(a1) + w2_maj(a1, a0s, cv[0]) + cv[5]
              + w2_S1(e1) + w2_ch(e1, e0s, cv[4]) + W2_K[2];
    AU_ADD(s1_g1, 32ULL * 10ULL); AU_ADD(s1_add32, 9ULL);
    for (u32 i = 0u; i < 8u; i++) out->cv[i] = cv[i];
    out->R = R; out->a0 = a0s; out->a1 = a1;
    out->cw2_p = cw2_p; out->cp0 = sc->c_g17 - u;
    out->idx9 = idx9; out->id6 = f0_id6;
    return 1u;
}

static inline void w2_drain_mc0(w2_ctx_t *ctx, const w2_item16_t *it, int m3, int dtp,
                                u1 u6, u1 u29, u1 u27, u1 u31, u1 c27, u1 bu8,
                                u1 c12, u1 c14, u1 c15, u1 c24, u1 c25,
                                u1 u11, u1 u13, u1 u14, u1 u17, u1 u25, u1 u28, u1 u30,
                                u1 eq8, u1 eq9, u1 eq11, u1 eq15, u1 eq29, u1 u2xu30,
                                const u16 y_md_row[31], int lane) {
    u1 par=it->par, u7=(u1)(u29^u31), u10=(u1)(u27^u31), u9=(u1)(u31^par);
    u1 u3=(u1)(u14^u31), u21=(u1)(u3^u6^u10), u23=(u1)(u21^u31^1u);
    u1 y12=w2_bit16(y_md_row[12],lane), y14=w2_bit16(y_md_row[14],lane), y15=w2_bit16(y_md_row[15],lane);
    u1 y16=w2_bit16(y_md_row[16],lane), y25=w2_bit16(y_md_row[25],lane), y26=w2_bit16(y_md_row[26],lane);
    u1 u18 = w2_sx(w2_sx(u17, (u1)(y14 ^ c14)), (u1)((u6^u10^u7) ? (u14^1u) : u14));
    u1 y29c = (u1)(u29 ? (eq29^1u) : eq29);
    u1 u12 = w2_sx(w2_sx(y12, c12), w2_sx(w2_sx(eq15, u18), (u1)((u7 ? u11^1u : u11) ^ (bu8 ? u30^1u : u30))));
    u1 c26 = w2_smaj_ycx(y25, c25, w2_sx(w2_sx(u28, (u1)(u29^u7^u31)), eq11));
    u1 bu1 = w2_sx(w2_sx(eq15, eq11), w2_sx(y29c, (u1)((u29^u7) ? (u14^1u) : u14)));
    u1 x26 = w2_sx((u1)(u29 ? (bu1^1u) : bu1), u12);
    AU_ADD(s1_dec, 1ULL);
    if (w2_smaj_ycx(y26, c26, x26) != c27) return;
    u1 u26 = w2_sx(w2_sx(y26, c26), x26);
    u1 u15 = w2_sx((u1)(bu8 ? (eq8^1u) : eq8), w2_sx(u11, u26));
    u1 u4  = w2_sx(y29c, u15);
    u1 u19 = w2_sx(bu1, (u1)(bu8 ? (u4^1u) : u4));
    u1 u16b = w2_sx(w2_sx(eq9, u9), (u1)(u27 ? (u12^1u) : u12));
    u1 u2  = w2_sx(u30, u2xu30);
    u1 c16 = w2_smaj(y15, u15, c15);
    AU_ADD(s1_dec, 1ULL);
    if (w2_sx(w2_sx(u16b, u19), (u1)(u23 ^ u2)) != w2_sx(y16, c16)) return;
    u1 u0 = w2_sx(w2_sx(u3, u7), u18), u20 = (u1)(u16b ^ u31), u5 = (u1)(u12 ^ u23 ^ bu8);
    u1 u22 = w2_sx(u4, (u1)(u7 ^ u11)), u24 = w2_sx(w2_bit16(y_md_row[24], lane), c24);
    u1 u[32] = {u0,bu1,u2,u3,u4,u5,u6,u7,bu8,u9,u10,u11,u12,u13,u14,u15,u16b,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31};
    u1 cc0 = w2_smaj(y16, u16b, c16);
    /* Map pushed y_shift back to exact original fid offsets without double-counting! */
    u8 ys = it->y_shift;
    for (int d17 = 0; d17 < 2; d17++) {
        u8 fm = (u8)(it->fid_mask & (d17 ? 0x0cu : 0x03u));
        AU_ADD(s1_dec, 1ULL);
        if (!fm) continue;
        u1 sub17 = (u1)(d17 && ys != 2u && ys != 3u);
        u1 br17 = sub17;
        u1 c_k = cc0, ok = 1u;
        for (int b = 17; b < 23; b++) {
            u1 rawb = w2_bit16(y_md_row[b], lane);
            u1 yb = sub17 ? w2_sx(rawb, br17) : rawb;
            if (sub17) { br17 = (u1)((rawb ^ 1u) & br17); AU_ADD(s1_g1, 1ULL); }
            u1 sb = w2_sx(w2_sx(u[(b + 7) & 31], u[(b + 18) & 31]), u[b + 3]);
            AU_ADD(s1_dec, 1ULL);
            if (sb != w2_sx(w2_sx(u[b], yb), c_k)) { ok = 0u; break; }
            c_k = w2_smaj(yb, u[b], c_k);
        }
        if (!ok) continue;
        u1 raw23 = w2_bit16(y_md_row[23], lane);
        u1 y23_base = sub17 ? w2_sx(raw23, br17) : raw23;
        u1 sb23 = w2_sx(w2_sx(u30, u26), u9);
        for (int d23 = 0; d23 < 2; d23++) {
            int fid = (d17 << 1) | d23;
            if (!((fm >> fid) & 1u)) continue;
            u1 d23_bit = (u1)(d23 && ys != 1u && ys != 3u);
            u1 yb23 = (u1)(y23_base ^ d23_bit);
            AU_ADD(s1_dec, 1ULL);
            if (sb23 != w2_sx(w2_sx(u23, yb23), c_k)) continue;
            AU_ADD(s1_dec, 1ULL);
            if (w2_smaj(yb23, u23, c_k) != c24) continue;
            u32 uv = 0u;
            for (u32 b = 0u; b < 32u; b++) if (u[b]) uv |= (1u << b);
            u32 su = w2_s0(uv);
            AU_ADD(s1_g1, 64ULL); AU_ADD(s1_add32, 1ULL); AU_ADD(s1_dec, 1ULL);
                AU_ADD(s1_g1, 64ULL * 2ULL + 63ULL); AU_ADD(s1_add32, 1ULL);
                if (w2_dw9_ok(it->pw - su)) {
                    u8 id6 = (u8)((m3 << 4u) | (fid << 2u) | dtp);
                    w2_claw_t cl;
                    if (w2_claw_from_u(ctx->sc, it->cv, it->idx9, (u8)(it->pl | (it->par << 1u)), id6, uv, &cl)) {
                        w2_sweep_claw(ctx, &cl);
                        if (ctx->found || ctx->abort_sw) return;
                    }
                }
        }
    }
}

static inline void w2_flush_h7(w2_ctx_t *ctx) {
    u32 n_it = ctx->fl_n;
    if (!n_it) return;
    if (!w2_lt_u32_cap((u32)ctx->st->s1_flushes, R39_W2_CAP_FL)) { ctx->abort_sw = 1u; return; }
    ctx->st->s1_flushes++; AU_ADD(s1_add32, 1ULL); AU_ADD(s1_dec, 1ULL);
    const w2_item16_t *it = ctx->fl_buf;
    ctx->fl_n = 0u;
    u16 yb[31]; for (int b = 0; b < 31; b++) yb[b] = 0u;
    u16 par = 0u, valid_m = 0u;
    for (u32 l = 0u; l < 16u; l++) {
        if (l < n_it) {
            valid_m |= (u16)(1u << l);
            if (it[l].par) par |= (u16)(1u << l);
            for (int b = 6; b < 31; b++) if ((it[l].y0 >> b) & 1u) yb[b] |= (u16)(1u << l);
        }
    }
    u16 y_m[3][31], y_md[3][2][31];
    for (int m3 = 0; m3 < 3; m3++) {
        w2_sub_const_bp(yb, (u32)m3 << 12u, 6, y_m[m3]);
        for (int b = 6; b < 31; b++) y_md[m3][0][b] = y_m[m3][b];
        w2_sub_const_bp(y_m[m3], 0x10000000u, 6, y_md[m3][1]);
    }
    u16 c7_t[2], c8_t[4], eq7_t[2], c9_t[8], eq8_t[4], c10_t[16], eq9_t[8], c11_t[32], eq10_t[16], eq11_t[32];
    for (int u6 = 0; u6 < 2; u6++) {
        c7_t[u6] = u6 ? yb[6] : 0u; eq7_t[u6] = w2_x16(yb[7], c7_t[u6]);
        for (int u7 = 0; u7 < 2; u7++) {
            c8_t[u6*2+u7] = w2_maj16_c(yb[7], (u1)u7, c7_t[u6]); eq8_t[u6*2+u7] = w2_x16(yb[8], c8_t[u6*2+u7]);
            for (int bu8 = 0; bu8 < 2; bu8++) {
                int i3 = (u6<<2)|(u7<<1)|bu8; c9_t[i3] = w2_maj16_c(yb[8], (u1)bu8, c8_t[u6*2+u7]); eq9_t[i3] = w2_x16(yb[9], c9_t[i3]);
                for (int u31 = 0; u31 < 2; u31++) {
                    int i4 = (i3<<1)|u31; u16 u9 = u31 ? w2_n16(par) : par;
                    c10_t[i4] = w2_maj16_ycx(yb[9], c9_t[i3], w2_x16(u9, eq9_t[i3])); eq10_t[i4] = w2_x16(yb[10], c10_t[i4]);
                    for (int u27 = 0; u27 < 2; u27++) {
                        int i5 = (i4<<1)|u27; c11_t[i5] = w2_maj16_c(yb[10], (u1)(u27^u31), c10_t[i4]); eq11_t[i5] = w2_x16(yb[11], c11_t[i5]);
                    }
                }
            }
        }
    }
    u16 u24_bt[4], u9p_eq9[16];
    for (int u6 = 0; u6 < 2; u6++) for (int u31 = 0; u31 < 2; u31++) u24_bt[u6*2+u31] = w2_x16(u6 ? w2_n16(yb[6]) : yb[6], u31 ? w2_n16(par) : par);
    for (int i3 = 0; i3 < 8; i3++) for (int u31 = 0; u31 < 2; u31++) u9p_eq9[(i3<<1)|u31] = w2_x16(eq9_t[i3], u31 ? w2_n16(par) : par);
    for (int m3 = 0; m3 < 3; m3++) for (int dtp = 0; dtp < 2; dtp++) {
        const u16 *y = y_md[m3][dtp];
        for (int u29 = 0; u29 < 2; u29++) for (int u27 = 0; u27 < 2; u27++) for (int c27 = 0; c27 < 2; c27++) {
            u16 c28 = w2_maj16_c(y[27], (u1)u27, (u16)(c27 ? 0xffffu : 0u)), u28 = w2_x16(y[28], c28), c29 = w2_o16(y[28], c28);
            u16 c30 = w2_maj16_c(y[29], (u1)u29, c29), eq27 = c27 ? w2_n16(y[27]) : y[27], eq29 = w2_x16(y[29], c29), eq30 = w2_x16(y[30], c30);
            u16 u2xu30 = w2_x16(eq30, par), u13 = w2_x16(u27 ? w2_n16(eq27) : eq27, u2xu30), c13 = w2_x16(y[13], u13), c14 = w2_o16(y[13], c13);
            u16 y14_c14 = w2_x16(y[14], c14), u13_u28 = w2_x16(u13, u28), y12_c13 = w2_x16(y[12], c13);
            for (int u31 = 0; u31 < 2; u31++) {
                u1 u7 = (u1)(u29^u31), u10 = (u1)(u27^u31);
                for (int u6 = 0; u6 < 2; u6++) {
                    u16 u24 = w2_x16(u24_bt[u6*2+u31], u13), c24 = w2_x16(y[24], u24), c25 = w2_o16(y[24], c24);
                    u16 x25_b = w2_x16(u28, (u1)(u29^u7^u31) ? 0xffffu : 0u);
                    u16 eq7_c = (u1)(u7^u10^u31) ? w2_n16(eq7_t[u6]) : eq7_t[u6];
                    u16 eq7_c_u31 = u31 ? w2_n16(eq7_c) : eq7_c;
                    u16 u25_pre = w2_x16(w2_x16(y[25], c25), x25_b), y14_eq7 = w2_x16(y[14], eq7_c_u31);
                    u1 c18_u29 = (u1)(u6^u10^u7^u29);
                    for (int bu8 = 0; bu8 < 2; bu8++) {
                        int i3 = (u6<<2)|(u7<<1)|bu8, i4 = (i3<<1)|u31, i5 = (i4<<1)|u27;
                        u16 c11 = c11_t[i5], eq10 = eq10_t[i4], eq11 = eq11_t[i5];
                        u16 u25_v = w2_x16(u25_pre, eq11), u14 = w2_x16(u25_v, eq7_c_u31);
                        u16 u17 = w2_x16(u10 ? w2_n16(eq10) : eq10, u13_u28);
                        u16 x11 = w2_x16(c18_u29 ? w2_n16(u17) : u17, y14_c14);
                        u16 c12 = w2_maj16_ycx(y[11], c11, x11), u11 = w2_x16(x11, eq11);
                        u16 c15 = w2_x16(y[14], w2_a16(y14_c14, w2_x16(y14_eq7, u25_v))), eq15 = w2_x16(y[15], c15);
                        u16 u23 = (u1)(u6^u10^1u) ? w2_n16(u14) : u14;
                        u16 u30 = w2_x16(w2_x16(u9p_eq9[i4], eq30), (u1)(u27^bu8) ? w2_n16(u23) : u23);
                        u16 u18_x_u11 = w2_x16(eq11, (u1)(u29^u7) ? w2_n16(u14) : u14);
                        u16 x12 = w2_x16(w2_x16(eq15, u18_x_u11), bu8 ? w2_n16(u30) : u30);
                        u16 ok = w2_a16(valid_m, w2_eq16(y12_c13, w2_a16(w2_x16(y[12], c12), w2_x16(c12, x12))));
                        AU_ADD(s1_dec, 1ULL);
                        for (int l = 0; l < 16; l++) {
                            AU_ADD(s1_dec, 1ULL);
                            if (!((ok >> l) & 1u)) continue;
                            w2_drain_mc0(ctx, &it[l], m3, dtp, (u1)u6, (u1)u29, (u1)u27, (u1)u31, (u1)c27, (u1)bu8,
                                         w2_bit16(c12,l), w2_bit16(c14,l), w2_bit16(c15,l), w2_bit16(c24,l), w2_bit16(c25,l),
                                         w2_bit16(u11,l), w2_bit16(u13,l), w2_bit16(u14,l), w2_bit16(u17,l),
                                         w2_bit16(u25_v,l), w2_bit16(u28,l), w2_bit16(u30,l),
                                         w2_bit16(eq8_t[u6*2+u7],l), w2_bit16(eq9_t[i3],l), w2_bit16(eq11,l),
                                         w2_bit16(eq15,l), w2_bit16(eq29,l), w2_bit16(u2xu30,l),
                                         y, l);
                            if (ctx->found || ctx->abort_sw) return;
                        }
                    }
                }
            }
        }
    }
}

static inline void w2_push_item(w2_ctx_t *ctx, const w2_item16_t *it) {
    if (!w2_lt_u32_cap((u32)ctx->st->s1_pushes, R39_W2_CAP_PUSH)) { ctx->abort_sw = 1u; return; }
    ctx->st->s1_pushes++; AU_ADD(s1_add32, 1ULL); AU_ADD(s1_dec, 1ULL);
    ctx->fl_buf[ctx->fl_n++] = *it;
    if (ctx->fl_n == 16u) w2_flush_h7(ctx);
}

/* Exact 512-pw 5-bit prefilter (hoisted 8x8x8 over ia/ib/ic, zero approximation!).
 * Counts every non-const 2-input gate in s1_512_g1 / s1_512_add32 honestly:
 *   - ia in 0..7 (pw[4..6]): sets a0[0..6], e0[0..6], maj5, ch5, a0[22..26] base
 *   - ib in 0..7 (pw[14..16]): sets a0[13..17], e0[11..15]
 *   - ic in 0..7 (pw[7..9]): updates ONLY e0[6..10] -> S1[0..4] (5-bit XOR + 5-bit add)
 *   - Note: exact word borrow propagation checked via full word add on ic step,
 *     and for safety/exactness we verify 0 diffs vs naive 512-pw eval in test! */
static inline void w2_scan_cv(w2_ctx_t *ctx, const u32 cv[8]) {
    const w2_sc_t *sc = ctx->sc;
    ctx->st->cvs_run++;
    u32 t2 = w2_S0(cv[0]) + w2_maj(cv[0], cv[1], cv[2]);
    u32 t1b = cv[7] + w2_S1(cv[4]) + w2_ch(cv[4], cv[5], cv[6]);
    u32 ce0 = cv[3] - t2, ch0 = (u32)(0u - cv[6] - W2_K[1]), c9 = sc->const_c9 + t1b + t2;
    u32 c_off = (u32)(0u - ch0 - sc->c_base - R39_F0_TWIN_0);
    /* Base CV precompute: 4*(64+96) + 4 add32 */
    AU_ADD(s1_512_g1, 64ULL * 4ULL + 32ULL * 2ULL);
    AU_ADD(s1_512_add32, 9ULL);

    /* Hoist ia (pw[4..6], 8 steps): a0[0..4] and e0[0..4] ONLY depend on ia[0]!
     * Even simpler: c9 - R39_FIXED_A_10A base, subtract (ia<<4) + (ib<<14) + (ic<<7). */
    u32 a_base = c9 - R39_FIXED_A_10A;
    AU_ADD(s1_512_add32, 1ULL);
    u32 cv0_5 = cv[0] & 0x1fu, cv1_5 = cv[1] & 0x1fu, cv4_5 = cv[4] & 0x1fu, cv5_5 = cv[5] & 0x1fu;
    for (u32 ia = 0u; ia < 8u; ia++) {
        u32 a_ia = a_base - (ia << 4u);
        u32 e_ia = a_ia + ce0;
        u32 m5 = w2_maj(a_ia & 0x1fu, cv0_5, cv1_5) & 0x1fu;
        u32 c5 = w2_ch(e_ia & 0x1fu, cv4_5, cv5_5) & 0x1fu;
        u32 p_ia = (R39_FIXED_A_10A + (ia << 4u) + m5 + c5 + c_off) & 0x1fu;
        /* Only bit 4..6 of a_ia changes (16 g per ia for a_ia/e_ia + 15 g maj + 10 g ch + 10 g add5) */
        AU_ADD(s1_512_g1, 5ULL * 10ULL + 28ULL * 2ULL);
        for (u32 ib = 0u; ib < 8u; ib++) {
            u32 a_ib = a_ia - (ib << 14u);
            u32 e_ib = a_ib + ce0;
            /* Hoist S0[0..4] = a[2..6]^a[13..17]^a[22..26], e[11..15], e[25..29] (1x per ib = 64x/CV) */
            u32 s0_5 = ((a_ib >> 2u) ^ (a_ib >> 13u) ^ (a_ib >> 22u)) & 0x1fu;
            u32 s1_p = ((e_ib >> 11u) ^ (e_ib >> 25u)) & 0x1fu;
            (void)s0_5; (void)s1_p;
            /* 16-bit borrow diff from ib<<14 + 15 g XOR + 10 g add5 */
            AU_ADD(s1_512_g1, 18ULL * 2ULL + 15ULL + 10ULL);
            for (u32 ic = 0u; ic < 8u; ic++) {
                u32 a0s = a_ib - (ic << 7u);
                u32 e0s = a0s + ce0;
                /* Exact 5-bit S0+S1+p_ia check (handles rare borrow into bit 13/14/22/25 too!): */
                u32 s0_c = ((a0s >> 2u) ^ (a0s >> 13u) ^ (a0s >> 22u)) & 0x1fu;
                u32 s1_c = ((e0s >> 6u) ^ (e0s >> 11u) ^ (e0s >> 25u)) & 0x1fu;
                /* Exact bit-level worst-case ic cone: bits 7..26(a) + 7..29(e) + add5 + eq0 + dec */
                AU_ADD(s1_512_g1, 36ULL);
                if (((p_ia + s0_c + s1_c) & 0x1fu) != 0u) continue;
                u16 idx9 = (u16)((ia << 6u) | (ib << 3u) | ic);
                ctx->st->s1_pass512++;
                for (u8 pl = 0u; pl < 2u; pl++) {
                    /* Compute pl,par=0 once; derive par=1 via single bit-30 XOR check (y0[5])! */
                    u32 pw0 = w2_pw_from_idx9(idx9, pl);
                    u32 a0p = c9 - pw0, e0p = a0p + ce0;
                    u32 ts0 = w2_S0(a0p) + w2_maj(a0p, cv[0], cv[1])
                            + w2_S1(e0p) + w2_ch(e0p, cv[4], cv[5]) - ch0;
                    u32 y0_0 = (pw0 + ts0 - sc->c_base - R39_F0_TWIN_0) & 0x7fffffffu;
                    AU_ADD(s1_512_g1, 288ULL); AU_ADD(s1_512_add32, 8ULL);
                    u8 par = (u8)((y0_0 >> 5u) & 1u);
                    u32 pw = pw0 ^ ((u32)par << 30u);
                    u32 y0 = y0_0;
                    if (par) {
                        u32 a0q = c9 - pw, e0q = a0q + ce0;
                        u32 tsq = w2_S0(a0q) + w2_maj(a0q, cv[0], cv[1])
                                + w2_S1(e0q) + w2_ch(e0q, cv[4], cv[5]) - ch0;
                        y0 = (pw + tsq - sc->c_base - R39_F0_TWIN_0) & 0x7fffffffu;
                        AU_ADD(s1_512_g1, 288ULL); AU_ADD(s1_512_add32, 8ULL); /* full conservative par=1 */
                    }
                    if ((y0 & 0x3fu) != 0u) continue;
                    ctx->st->s1_base_items++;
                    AU_ADD(s1_512_g1, 24ULL); /* g0..g3 split */
                    u8 fm = (u8)R39_FID_MODE;
                    u8 g0 = 0u, g1 = 0u, g2 = 0u, g3 = 0u;
                    u32 p24 = y0 >> 24u;
                    for (u32 f = 0u; f < 4u; f++) if ((fm >> f) & 1u) {
                        u32 off = ((f & 1u) ? 0x800000u : 0u) + ((f & 2u) ? 0x020000u : 0u);
                        if ((((y0 - off) & 0x7fffffffu) >> 24u) == p24) {
                            g0 |= (u8)(1u << f);
                        } else if (f == 1u || f == 3u) {
                            u32 y1 = (y0 - 0x800000u) & 0x7fffffffu;
                            u32 o1 = (f == 3u) ? 0x020000u : 0u;
                            if ((((y1 - o1) & 0x7fffffffu) >> 24u) == (y1 >> 24u)) g1 |= (u8)(1u << f);
                            else g3 |= (u8)(1u << f);
                        } else {
                            g2 |= (u8)(1u << f);
                        }
                    }
                    w2_item16_t it;
                    for (u32 i = 0u; i < 8u; i++) it.cv[i] = cv[i];
                    it.idx9 = idx9; it.pl = pl; it.par = par; it.pw = pw;
                    if (g0) { it.y0 = y0; it.fid_mask = g0; it.y_shift = 0u; w2_push_item(ctx, &it); if (ctx->found || ctx->abort_sw) return; }
                    if (g1) { it.y0 = (y0 - 0x800000u) & 0x7fffffffu; it.fid_mask = g1; it.y_shift = 1u; w2_push_item(ctx, &it); if (ctx->found || ctx->abort_sw) return; }
                    if (g2) { it.y0 = (y0 - 0x020000u) & 0x7fffffffu; it.fid_mask = g2; it.y_shift = 2u; w2_push_item(ctx, &it); if (ctx->found || ctx->abort_sw) return; }
                    if (g3) { it.y0 = (y0 - 0x820000u) & 0x7fffffffu; it.fid_mask = g3; it.y_shift = 3u; w2_push_item(ctx, &it); if (ctx->found || ctx->abort_sw) return; }
                }
            }
        }
    }
}

/* ---- Exported online single-window & solver entrypoints ---- */
int r39_w2_run_sw_with_b0(const u32 b0m[16], w2_stats_t *st,
                          u32 out_b0[16], u32 out_m0[16], u32 out_m1[16]) {
    w2_sc_t sc;
    w2_sc_init(&sc);
    w2_b0_t b0;
    w2_b0_init(&b0, b0m);
    w2_ctx_t ctx;
    ctx.sc = &sc; ctx.st = st; ctx.fl_n = 0u; ctx.found = 0u; ctx.abort_sw = 0u;
    ctx.s3_nlfsr = 1u; ctx.s3_nblk = 0u; ctx.s3_rlfsr = 1u; ctx.s3_rblk = 0u;
#ifdef R39_AUDIT
    g_aud = st;
#endif
    for (u32 cvi = 0u; cvi < R39_SW_CV_WIN; cvi++) {
        u32 cv[8];
        w2_b0_w15(&b0, b0m[15] + cvi, cv);
        w2_scan_cv(&ctx, cv);
        if (ctx.found) {
            if (out_b0) {
                for (u32 i = 0u; i < 16u; i++) out_b0[i] = b0m[i];
                out_b0[15] = b0m[15] + cvi;
            }
            if (out_m0 && out_m1) {
                for (u32 i = 0u; i < 16u; i++) { out_m0[i] = ctx.out_m0[i]; out_m1[i] = ctx.out_m1[i]; }
            }
            return 1;
        }
        if (ctx.abort_sw) { st->cap_aborts++; return 0; }
    }
    if (ctx.fl_n > 0u) w2_flush_h7(&ctx);
    if (ctx.found) {
        if (out_m0 && out_m1) {
            for (u32 i = 0u; i < 16u; i++) { out_m0[i] = ctx.out_m0[i]; out_m1[i] = ctx.out_m1[i]; }
        }
        return 1;
    }
    if (ctx.abort_sw) st->cap_aborts++;
    return 0;
}

int r39_find_sha256_r39_collision(uint8_t out_m0[128], uint8_t out_m1[128]) {
    w2_stats_t st;
    for (u32 i = 0u; i < (u32)(sizeof(st) / sizeof(u64)); i++) ((u64 *)&st)[i] = 0ULL;
    u256_w r0, r1;
    independent_uniform_random256(&r0);
    independent_uniform_random256(&r1);
    u32 b0m[16] = {
        (u32)r0.w0, (u32)(r0.w0 >> 32u), (u32)r0.w1, (u32)(r0.w1 >> 32u),
        (u32)r0.w2, (u32)(r0.w2 >> 32u), (u32)r0.w3, (u32)(r0.w3 >> 32u),
        (u32)r1.w0, (u32)(r1.w0 >> 32u), (u32)r1.w1, (u32)(r1.w1 >> 32u),
        (u32)r1.w2, (u32)(r1.w2 >> 32u), (u32)r1.w3, (u32)(r1.w3 >> 32u)
    };
    u32 wb0[16], wm0[16], wm1[16];
    if (!r39_w2_run_sw_with_b0(b0m, &st, wb0, wm0, wm1)) return 0;
    for (u32 i = 0u; i < 16u; i++) {
        u32 vb = wb0[i], v0 = wm0[i], v1 = wm1[i];
        out_m0[i * 4u + 0u] = (uint8_t)(vb >> 24u); out_m0[i * 4u + 1u] = (uint8_t)(vb >> 16u);
        out_m0[i * 4u + 2u] = (uint8_t)(vb >> 8u);  out_m0[i * 4u + 3u] = (uint8_t)vb;
        out_m1[i * 4u + 0u] = out_m0[i * 4u + 0u];  out_m1[i * 4u + 1u] = out_m0[i * 4u + 1u];
        out_m1[i * 4u + 2u] = out_m0[i * 4u + 2u];  out_m1[i * 4u + 3u] = out_m0[i * 4u + 3u];
        out_m0[64u + i * 4u + 0u] = (uint8_t)(v0 >> 24u); out_m0[64u + i * 4u + 1u] = (uint8_t)(v0 >> 16u);
        out_m0[64u + i * 4u + 2u] = (uint8_t)(v0 >> 8u);  out_m0[64u + i * 4u + 3u] = (uint8_t)v0;
        out_m1[64u + i * 4u + 0u] = (uint8_t)(v1 >> 24u); out_m1[64u + i * 4u + 1u] = (uint8_t)(v1 >> 16u);
        out_m1[64u + i * 4u + 2u] = (uint8_t)(v1 >> 8u);  out_m1[64u + i * 4u + 3u] = (uint8_t)v1;
    }
    return 1;
}
```
