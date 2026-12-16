# 39-Step SHA-256 Ordinary Collision via Zero-RAM Double-Claw v5.1 (time_log2 = 86.151754262318, memory_log2_bytes = 20)
## 1. Executive Summary & Claimed Resource Bounds
Ordinary collision on **39-step SHA-256** (`sha256-r39-prefix-v1`) under **collision-gates-v3**: partitioned `C=4` no-borrow joint 3-coset `s15` + hoisted 4-blk S2 `u32` `C14->C15` exit (`B_win_43=72,046,571,996`), 1-Y `W11` (`CAP_F10_HIT=4,034`)+`CE18`, 32b PC (`96/96/192g`), `DETM`+`G.ADV`+`G.PRB` (`ab=18` `G.PRB.3`), & `G.STK.3/4`: **time_log2 = 86.151754262318** (`<=1 MiB`).
**Zero Online RAM + 5 Combinational Levers (`-0.3465b` vs v5.0):** Under `collision-gates-v3`, P4 uses registers only (`0` ptrs/indexing/var-shifts):
- **`k=8` Stage-1.5 (`s15_filter_256`, `2,434g/256`):** `msk=0x57d` (`1,692 xor256 + 487 and256 + 255 or256`), `-50.0%` `(Y,u4)` (`2.35M->1.18M`, `0 FN`).
- **Partitioned `C=4` 3-Coset `s15`, Dual-Queue Batching, `.bss` Compaction & `G.STK.3` Stack Circuit (`B_win_43=72.380B`, Own `2,048`-Win `Z_w` Panel):** Routes `_yc=(Y^{(0)}&15)>=3` (`81.25%`) to `k=7` `5,511`-op `s15_filter_3coset_fast_256` & `_yc<3` to 64-lane `u64` `s15_filter_64`, w/ dual queues (`FQ/SQ_AGE<=8`, `CV_RING3`), `.bss=381,788 B`, Sec 4.2 updates, `G.STK.3` `stk_frame_circuit_d40.c` (`2,572,068,345` g/win), & own-panel `10000..12047` `Z_w` (`sum_zt=24,015,801,455`, mean `357.863329`, LCB `352.108806`, claimed `350.1992259069`, App A.1, `G.PRB`).
- **Hoisted 4-Blk Stage-2 + `u32` `C14->C15` Early-Exit (`eval_stage2_*_4blk`, `finish_s2_*_1blk`):** Defers `C15..C17` to non-zero `u32` limbs (`E2_CAR`, `-1.079B` g/win).
- **Unrolled `push_s1_all8` + `select64` `CV_SLOT/CV_B0` + `pick16_b` (`45g`) + Alg. Stage-3 + `store_u256_be`:** Hoisted `pat`, priced `CV_SLOT/CV_B0` muxes, `ctz16` (`137g`)/`pick16_b`, scalar `a3`.
### 1.1 Claimed Resource Summary (collision-gates-v3)
- **time_log2:** **86.151754262318** (`B_total = 5077515278920483474936163361956`, D=59,073, N=67,133, `G_WIN = 66,672,750,631,249,480,280`, `B_win_eff = 74,846,021,320`)
- **memory_log2_bytes:** **20** (`940,602 B <= 1,048,576 B`, `107,974 B` headroom: SysV `.o` `937,538 B` [`935,281 B` alloc] + stk `2,808 B` + out `256 B`; `G.PRB` `947,753 B <= 1 MiB`)
- **preprocessing_log2:** **80.289985417873** (`B_preproc = 87,313,819,996,353,752,413,806,332,575`, `65` `DETM` starts + `32,768` `G.PRB` wins @ `ab=18`; `found_output_serial_stores = 453,937,478,165,844,653,017,856g`; other `found_output_*` = `10,889,777,109,497,401,904,437,840g`)
- **Offline Deterministic (`DETM`, G.DET.M, `65` startups = `1` attack + `64` probe):** `65*2^{36}` non-mem (`50,099g`) & `65*2^{33}` limb stores (`806,381,707g, ab=18`).
  - **Register-Only P0b (`phase_P0b_certify`):** `0` ptrs/arrays; `<=9*2^{78}` draws + `<=9*2^{74}` passes (`7.9305e28g` ops + `7.0780e27g` mux, `p_{P0b,fail}<=7.30e-4<<0.001`).
- **Executed Discovery (`p0_discover_advice_bounded.c`, G.ADV):** `nm=1.385e12<2^{43}`, `mm=6.884e11<2^{42}`, `ct=5.301e11<2^{42}` (`1,008,814 B<=1 MiB`).
- **success_probability:** **>= 0.39** (`CE18`-disjoint Thm 4 under H1/H2/H4/H6 (`Z_w>=350.1992259069`): `C(49152,2)*(0.05*2^-60)^2<2^-94`, `Pr_coins>=0.390753`, `>=0.390038` w/ `eps=0.001`).
- **nonuniform_advice_log2_bytes:** **9** (`176 B` in `192 B` `.data` `ADV_MEM[6] <= 512 B`, SHA-256 `90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f`).
### 1.2 Per-Lever Attribution Waterfall (128 Nominal Ref -> 86.151754)

|Tier / Stacked Lever (collision-gates-v3)|time_log2|Delta|vs 128 Ref|
|-|-:|-:|-:|
|Nominal Ref sha256-r39-nominal-v2|128.000000|—|0.000000|
|Table v4.1 Double-Claw (v3, 16.1M read256/win)|101.66|-26.34|-26.34|
|+ Zero-Table S1.5 (k=7 Paar + Local Oracle, 0 RAM)|88.95|-12.71|-39.05|
|+ Fixed-Global 3-Coset x 4-Blk S2 + Alg S3 + 16c (v5.0)|87.100846|-1.85|-40.899154|
|**+ Partitioned `C=4` 3-coset `s15`, hoisted S2 `u32` `C14->C15` exit, 1-Y `W11`+`CE18`, `select64`, 32b PC, `G.PRB` (`ab=18`)**|**86.151754**|**-0.168221 vs `cb7dbbec`**|-41.848246|
## 2. Target Definition, Fresh-Coin Probability Space & Full Padding Collision Proof
Target `SHA256_39(M)`: Merkle-Damgard w/ FIPS 180-4 IV & pad over 39-step `compress39(CV,B)` (`r=0..38`, 16 BE `u32`/blk).
### 2.1 Algorithmic Probability Space, Fresh Coins, Big-Endian Byte Serialization & Exact Padding Proof
Distinct 128-B `out_m0` (`B_0||M_1`) & `out_m1` (`B_0||M_1'`) share fresh 512b `B_0` (`2x rand256`) w/ `M_1'[j]=M_1[j]+DELTA16[j] mod 2^32` (`DELTA16[8]=0x40000000!=0`):
1. **BE Output:** `pk2(a,b)` packs `(W[2k],W[2k+1])`; `store_u256_be->store_u32_be` writes `256` BE bytes to `out_m0/out_m1` (`found_output_serial_stores`, `256 x store[8,ab=59]`, `G.PRB.3`).
2. **Block 1 (`B_0`):** `out_m0[0..63] == out_m1[0..63]` gives identical `CV = compress39(IV, B_0)`.
3. **Block 2 (M_1 vs M_1'):** Whenever compress39_ver_reg(CV, M_1) == compress39_ver_reg(CV, M_1'), both reach identical CV_2.
4. **Block 3 (FIPS 180-4 Pad):** Appends `0x80||0x00^55||0x0000000000000400`, giving `SHA256_39(out_m0) == SHA256_39(out_m1)` with `out_m0 != out_m1`.
5. **Fresh-Coin Windows & 1-Y `W11` (`CE18`):** Each window `0..G_WIN-1` draws `49,152` i.i.d. `B_0` & zeroes 23 counters; `stage3_check_y` scans first `f10_ok` `Y`'s `8/16` `W11` (`set_cv_done`), w/ `T_i^{CE18}` disjointness (`0 H7`).
## 3. Algebraic Core & Self-Contained Combinational Zero-Memory Proofs
### 3.1 Steps 4..15 Core (id=351), Two-Tier ALL8 Event & 36 Disjoint Carriers (630/630, Exact Rational Tail)
At startup, `phase_P0a_find_core` (`P0A_OPS=104,339,392<2^{30}`) builds 14-word `CORE_351` from `176 B` `ADV_MEM[6]`, fixing:
A4 = 0xd491068f, A5 = 0x5e52d03d, A6 = 0x738fa869, A7 = 0xcaefbac9,
E8 = 0x899478a0, E9 = 0xb227eff1, E10 = 0x9e2b27ed, E11 = 0xff01b8e4,
W12 = 0xe81e9d82, W13 = 0xaa6e62c3, W14 = 0x43768778, W15 = 0x4890b65c,
G16 = 0xbca1c321, G17 = 0x71e9ba98,
plus valid transfer words W9_11 = {0xcfc06585, 0xd5336958, 0x16a83640} passing full forward Steps 0..18 self-verification (p0a_verify_19), with DELTA16 = [0,0,0,0,0,0,0,0, 0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800, 0,0,0].
**Good-Pair Predicates:** `(CV,M_1,M_1'+DELTA16)` is Tier `tr in {1,2}` iff: (1) `W12..15` match core, `W16=G16,W17=G17`; (2) `dW16=0xf7801000,dW17=0xc0000000,dW18..23=0`; (3) `A4..7,E8..11` match core; (4) `dA17=0,dE18=0,dA18=0xc0000000`; (5) `F_8`: `ds0(W_8)=0x087ff000`; (6) `F_9`: `ds0(W_9)=0x03010000`; (7) `F_10`: `ds0(W_10)=0x087ff000`; (8) `F_11`: `ds0(W_11)` in `OLD3` (`{0x2000be60,0xe000be60}`, T1) or `NEW6` (`{0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0}`, T2).
**36 Formally Pairwise Bit-Disjoint Signed Carriers (`C00..C35`, `630 / 630` Disjoint, Exact Rational Tail):**
`CORE_351` Steps 14..17 (`A14..17=bd4f5653,269f8f4f,cc8fd4cb,ce7b54b4`; `E15..17=d2c3ec33,9776869e,771adf7e`); 36 carriers = 3x4x3 `{A0..2} x {(E18_0,E20_0/1),(E18_1,E20_2/12)} x {(E22_0/1,E23_0),(E22_2,E23_EQ)}` (`y_r=0x818edc63`, Row 19=`4/32,768`):
- `A18`: `A0="=u=============================="` (`rel18=1`), `A1="un=============================="`, `A2="nn=============================="`
- `E18`: `E18_0="0=======0=====100==000=0=======0"`, `E18_1="0=======0=====110==000=0=======0"` (disjoint at bit 16)
- `E20`: `E20_0="======uu=======u================"`, `E20_1="=====unu=======u================"`, `E20_2="======uu======un================"`, `E20_12="=====unu======un================"`
- `E22` / `E23`: `(E22_0="=u==============================", E23_0="=0==============================")`, `(E22_1="nn==============================", E23_0)`, `(E22_2="un==============================", E23_EQ="================================")`

|Group `(A18, E18, E20)` x 3 `E22`|Row 18..20 Integer Count (`/ 2^96`)|`p_{21..25}(E22_0)`|`p_{21..25}(E22_1)`|`p_{21..25}(E22_2)`|
|-|-:|-:|-:|-:|
|`(A0, E18_0, E20_0)` (incl. `C00..C03`)|`369,435,907,307,504`|`1 / 32,768`|`1 / 2,097,152`|`1 / 2,097,152`|
|`(A1, E18_0, E20_0)`|`8,240,833,649,788`|`1 / 32,768`|`1 / 2,097,152`|`1 / 2,097,152`|
|`(A2, E18_0, E20_0)`|`1,546,188,435,700`|`1 / 32,768`|`1 / 2,097,152`|`1 / 2,097,152`|
|`(A0, E18_0, E20_1)`|`13,194,138,992,458`|`1 / 65,536`|`3 / 16,777,216`|`3 / 16,777,216`|
|`(A1, E18_0, E20_1)`|`334,785,083,303`|`1 / 65,536`|`3 / 16,777,216`|`3 / 16,777,216`|
|`(A2, E18_0, E20_1)`|`48,318,128,794`|`1 / 65,536`|`3 / 16,777,216`|`3 / 16,777,216`|
|`(A0, E18_1, E20_2)`|`13,194,140,712,220`|`1 / 131,072`|`1 / 8,388,608`|`1 / 8,388,608`|
|`(A1, E18_1, E20_2)`|`343,731,770,079`|`1 / 131,072`|`1 / 8,388,608`|`1 / 8,388,608`|
|`(A2, E18_1, E20_2)`|`48,318,071,192`|`1 / 131,072`|`1 / 8,388,608`|`1 / 8,388,608`|
|`(A0, E18_1, E20_12)`|`515,396,015,600`|`1 / 262,144`|`1 / 33,554,432`|`1 / 16,777,216`|
|`(A1, E18_1, E20_12)`|`13,963,874,002`|`1 / 262,144`|`1 / 33,554,432`|`1 / 16,777,216`|
|`(A2, E18_1, E20_12)`|`1,761,202,705`|`1 / 262,144`|`1 / 33,554,432`|`1 / 16,777,216`|
- **Row 26 Exact `W_24` Density (`2^{32}` scan):** `OLD3` (`{0x2000be60,0xe000be60}`) = **`1/256`**; `NEW6a` (`{0x2000bde0,0xe000bde0,0x20013de0,0xe0013de0}`) = **`34,817/2^{24}`**; `NEW6b` (`{0x20013e60,0xe0013e60}`) = **`1/512`**.
- **Row 28 Borrow Factor (`8`b `GF(2)` full rank):** `p_{28} = 9/128` (exact across all 256 patterns matching `d_s1 = 0x00101800`).
- **Closed-Form 36-Carrier Tail (Rows 18–38, `0` Student-t):** `p_tail_T1 = 3,701,071,975,710,601,917/2^{136} = 2^{-74.317351}`; `p_tail_T2a = 128,860,222,978,316,026,944,189/2^{152} = 2^{-75.229847}`; `p_tail_T2b = p_tail_T1/2 = 2^{-75.317351}`.
*Disjointness (`630/630`):* Pairwise disjoint on `(A18,E18,E20,E22)`; verified in `verify_36carrier_exact_tail.py`.
### 3.2 Theorem 1 (F_9 Zero-Borrow Surface, s1_v5_8blk & Optimal k = 8 Combinational Stage-1.5 Filter)
1. **100% `F_9` Zero-Borrow Surface (`D_{B8,b5}`):** `projA_21a_8b(a)` (`11` bits `{3..8,13..17}`, fixed `0x7ffc0e07`) & `projB_21a_8b(b)` (`24` bits `0xf77be9f9`, `b1=b29,b2=~b19,b10=~b31`) satisfy `F_9(W_9)` identically (`|D_{B8,b5}|=524,288` valid `u=s0^{-1}(B_8)` w/ `(s0(u)-u)&0x1f==0`).
2. **Inlined `k=8` Paar (`0x57d`) + `ru4_scalar_11chk_v51`:** 8 parity checks cut `(Y,u4)` `-50%` (`0 FN`); Phase-1 `299g` checks 11b (`+143g` hits).
3. **Unrolled `push_s1_all8` + `select64` `CV_SLOT/CV_B0`:** Unrolls 8 loops & bills `CV_SLOT/CV_B0` selects (`S4c=40,S11=96+24,S3a/d=40,S0b=81+96+8`).
4. **Fixed-Shift `u256_shl1_in` (`0g` wiring):** `push_s1_all8` shifts 40 fixed `256b` regs `(v.w3<<1)|(v.w2>>63)..(v.w0<<1)|bit` (`caps-v7 fixed_shift=0g`, pure bit-wire re-indexing).
### 3.3 Theorem 2 (4-Block Lockstep Stage-2, u16 pick16_b (45g) & Zero-Table Algebraic Stage-3)
1. **Partitioned `C=4` 3-Coset `s15` + Dual Queues & `.bss` Compaction x Hoisted 4-Blk S2 `u32` `C14->C15` Exit:** `_yc>=3` -> `s15_filter_3coset_fast_256` (`5,511` ops), `_yc<3` -> `s15_filter_64` (`FQ/SQ_AGE<=8`), `.bss=381,788 B`, own-panel `Z_w` (App A.1, `G.PRB`).
2. **u16 `pick16_b` (`45g`, `0` Var Shifts):** `process_s2_stream_v51` splits hit limbs into `u16` `hq`, uses `ctz16` (`(u16)__builtin_ctz((u32)x)`, `int32_ctz=137g`), and extracts 22 bits via `pick16_b` (`1x sel8 + 7x sel1 = 45g`, `0` var shifts/branches).
3. **Zero-Table Algebraic Stage-3 (`kp -> 8/16 a3`):** Generates the exact `8` (`b1=0`) or `16` (`b1=1`) `ALL8` `a_3` values in scalar registers (`0` tables; verified `2,048/2,048` in `r39-v51-gate-ledger-and-ram`).
## 4. Complete Freestanding Architecture, <= 1 MiB Memory Audit & Verbatim C Engine (P0..P4)
### 4.1 Static Object & Stack Memory Envelope (940,602 B <= 1,048,576 B = 2^{20} B, 107,974 B Headroom)
Sec 4.2 C (`214,543 B`, `L95-816`, `5c814f51..`) compiles (`gcc-13 -ffreestanding -Os -mavx2 -fno-builtin -fno-jump-tables -fstack-usage -Wall -Wextra -Werror -c`) to `.o` `1,946,456 B` (`609a91d1..`, `nm -u`: `independent_uniform_random256`, `0` indirect jmps; `#ifdef PRB_RAISED_CAPS` wires `G.PRB`; `0` `[,],->,*` in `P0b/P4`).

|Memory Region / ELF Section|Size (Bytes)|Size (KiB)|Purpose / Audit Note|
|-|-:|-:|-|
|`OFF_SCRATCH` (`union { p0a; p12; }`)|628,976|614.23|`.bss` offline scratch (`<=2^{15}*32 B`); unused in `P0b`/`P4`|
|Fixed-global online/`P0b` `.bss` excl. `OFF_SCRATCH`|13,012|12.71|`K4_*,CUR_*,BP_*,SB_*,S15_*,C2_*,S2*,EV2_RO/RE,CV_*` (`.bss=381,820 B = 47,728w`)|
|`.data` (`ADV_MEM[6]`)|192|0.19|`176 B` Table-10 + `L2` seed (`+16 B` align, `<=512 B`, `advice_log2=9`)|
|`.text + .rodata + .rodata.cst32`|553,269|540.30|`.text=552,953 B` (`0` indirect jmps), `.rodata+.cst32=284+32=316 B`|
|`.comment + .note.gnu.property + .eh_frame`|2,257|2.20|`41+32+2,184 B` -> **SysV `.o` sum = `937,538 B`** (`935,281 B` alloc)|
|Online/Offline Stack (`.su`)|2,808|2.74|`find(416)+P0a(1256)+enum(392)+rref(392)+base(216)+off_S(24)+dt_m(16)=2,712 B` + `96 B` (`online=624 B`)|
|Caller Outputs (`out_m0[128], out_m1[128]`)|256|0.25|`2 x 128 B = 256 B` caller BE output buffers|
|**CONDITIONAL OBJECT+STACK+OUT ENVELOPE**|940,602|918.56|**`107,974 B` below `2^{20} B` (`memory_log2=20`; `G.PRB` `947,753 B <= 1 MiB`; flat `ab=18` map `G.PRB.3`)**|
### 4.2 Complete Verbatim Freestanding C Source (r39_d40_v51_freestanding.c, 722 Lines, 3-Coset s15 + 4S mod-8 Stage-2 + u32 Exit)
```c
/* r39_d40_v51_freestanding.c; gcc-13 -ffreestanding -Os -mavx2 -fno-builtin -fno-jump-tables -fstack-usage -Wall -Wextra -Werror -c */
#include <stdint.h>
typedef uint8_t u1;typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;typedef uint64_t u256_v __attribute__((vector_size(32)));typedef union{u256_v v;struct{u64 w0,w1,w2,w3;};struct{u32 d0,d1,d2,d3,d4,d5,d6,d7;};}u256_t;typedef struct{u64 w;u32 pk;u32 pad;}pkw_t;
#define ALWAYS_INLINE static inline __attribute__((always_inline))
#define NOINLINE static __attribute__((noinline))
#define FOUND 1
#define NOT_FOUND 0
#define CAP_ABORT 3
ALWAYS_INLINE u1 not1(u1 a){return(u1)(a^1u);}ALWAYS_INLINE u1 x1(u1 a,u1 b){return(u1)((a^b)&1u);}ALWAYS_INLINE u1 a1(u1 a,u1 b){return(u1)((a&b)&1u);}ALWAYS_INLINE u1 o1(u1 a,u1 b){return(u1)((a|b)&1u);}ALWAYS_INLINE u1 eq1(u1 a,u1 b){return(u1)(((a^b)&1u)^1u);}ALWAYS_INLINE u1 select1(u1 s,u1 a,u1 b){return s?a:b;}ALWAYS_INLINE u8 add8(u8 a,u8 b){return(u8)(a+b);}ALWAYS_INLINE u8 sub8(u8 a,u8 b){return(u8)(a-b);}ALWAYS_INLINE u8 and8(u8 a,u8 b){return(u8)(a&b);}
ALWAYS_INLINE u8 xor8(u8 a,u8 b){return(u8)(a^b);}ALWAYS_INLINE u8 or8(u8 a,u8 b){return(u8)(a|b);}ALWAYS_INLINE u16 add16(u16 a,u16 b){return(u16)(a+b);}ALWAYS_INLINE u16 sub16(u16 a,u16 b){return(u16)(a-b);}ALWAYS_INLINE u16 and16(u16 a,u16 b){return(u16)(a&b);}ALWAYS_INLINE u16 or16(u16 a,u16 b){return(u16)(a|b);}ALWAYS_INLINE u8 select8(u1 s,u8 a,u8 b){return s?a:b;}ALWAYS_INLINE u16 select16(u1 s,u16 a,u16 b){return s?a:b;}ALWAYS_INLINE u32 select32(u1 s,u32 a,u32 b){return s?a:b;}
ALWAYS_INLINE u64 select64(u1 s,u64 a,u64 b){return s?a:b;}ALWAYS_INLINE u1 pick16_b(u16 w,u1 b0,u1 b1,u1 b2,u1 b3){u8 x8=select8(b3,(u8)(w>>8u),(u8)w);u1 q0=select1(b2,(u1)((x8>>4u)&1u),(u1)((x8>>0u)&1u));u1 q1=select1(b2,(u1)((x8>>5u)&1u),(u1)((x8>>1u)&1u));u1 q2=select1(b2,(u1)((x8>>6u)&1u),(u1)((x8>>2u)&1u));u1 q3=select1(b2,(u1)((x8>>7u)&1u),(u1)((x8>>3u)&1u));return select1(b1,select1(b0,q3,q2),select1(b0,q1,q0));}ALWAYS_INLINE u16 ctz16(u16 x){return(u16)__builtin_ctz((u32)x);}
ALWAYS_INLINE u32 ctz32(u32 x){return(u32)__builtin_ctz(x);}ALWAYS_INLINE u64 or64(u64 a,u64 b){return a|b;}ALWAYS_INLINE u64 pk2(u32 lo,u32 hi){return(u64)lo|((u64)hi<<32);}ALWAYS_INLINE u256_t u256_mk4(u64 a,u64 b,u64 c,u64 d){u256_t r;r.v=(u256_v){a,b,c,d};return r;}ALWAYS_INLINE u256_t u256_zero(void){return u256_mk4(0ULL,0ULL,0ULL,0ULL);}ALWAYS_INLINE u256_t u256_ones(void){return u256_mk4(~0ULL,~0ULL,~0ULL,~0ULL);}ALWAYS_INLINE u256_t u256_not(u256_t a){u256_t r;r.v=~a.v;return r;}
ALWAYS_INLINE u256_t u256_xor(u256_t a,u256_t b){u256_t r;r.v=a.v^b.v;return r;}ALWAYS_INLINE u256_t u256_xnor(u256_t a,u256_t b){u256_t r;r.v=~(a.v^b.v);return r;}ALWAYS_INLINE u256_t u256_and(u256_t a,u256_t b){u256_t r;r.v=a.v&b.v;return r;}ALWAYS_INLINE u256_t u256_or(u256_t a,u256_t b){u256_t r;r.v=a.v|b.v;return r;}ALWAYS_INLINE u256_t u256_dm_or(u256_t a,u256_t b){u256_t r;r.v=~((~a.v)&(~b.v));return r;}ALWAYS_INLINE u1 u256_nz(u256_t v){return(u1)(or64(or64(v.w0,v.w1),or64(v.w2,v.w3))!=0ULL);}
ALWAYS_INLINE u256_t u256_shl1_in(u256_t v,u1 bit){u256_t r;r.w3=(v.w3<<1)|(v.w2>>63);r.w2=(v.w2<<1)|(v.w1>>63);r.w1=(v.w1<<1)|(v.w0>>63);r.w0=(v.w0<<1)|(u64)bit;return r;}ALWAYS_INLINE u256_t u256_shr32(u256_t v){return u256_mk4((v.w0>>32)|(v.w1<<32),(v.w1>>32)|(v.w2<<32),(v.w2>>32)|(v.w3<<32),v.w3>>32);}ALWAYS_INLINE u256_t add256(u256_t a,u64 imm){u64 s0=a.w0+imm,c0=(s0<a.w0)?1ULL:0ULL;u64 s1=a.w1+c0,c1=(s1<a.w1)?1ULL:0ULL;u64 s2=a.w2+c1,c2=(s2<a.w2)?1ULL:0ULL;u64 s3=a.w3+c2;return u256_mk4(s0,s1,s2,s3);}
ALWAYS_INLINE u1 uorder256_lt(u256_t a,u256_t b){if(a.w3!=b.w3){return(a.w3<b.w3)?1u:0u;}if(a.w2!=b.w2){return(a.w2<b.w2)?1u:0u;}if(a.w1!=b.w1){return(a.w1<b.w1)?1u:0u;}return(a.w0<b.w0)?1u:0u;}ALWAYS_INLINE u1 uorder256_gt(u256_t a,u256_t b){return uorder256_lt(b,a);}ALWAYS_INLINE u32 rotr32(u32 x,u32 n){return(x>>n)|(x<<(32u-n));}ALWAYS_INLINE u32 S0(u32 x){return rotr32(x,2)^rotr32(x,13)^rotr32(x,22);}ALWAYS_INLINE u32 S1(u32 x){return rotr32(x,6)^rotr32(x,11)^rotr32(x,25);}
ALWAYS_INLINE u32 s0(u32 x){return rotr32(x,7)^rotr32(x,18)^(x>>3);}ALWAYS_INLINE u32 s1(u32 x){return rotr32(x,17)^rotr32(x,19)^(x>>10);}ALWAYS_INLINE u32 ch32(u32 x,u32 y,u32 z){return(x&y)^((~x)&z);}ALWAYS_INLINE u32 maj32(u32 x,u32 y,u32 z){return(x&y)^(x&z)^(y&z);}ALWAYS_INLINE u1 f8_ok(u32 w){return(u1)((s0(w+0x40000000u)-s0(w))==0x087ff000u);}ALWAYS_INLINE u1 f8_ok_p4(u32 w){u32 y=s0(w);u8 b=or8(or8(and8((u8)(y>>12u),3u),and8((u8)(y>>21u),0x0cu)),and8((u8)(y>>23u),0x30u));u1 b30=(u1)((w>>30u)&1u);
return(u1)(and8(b,select8(b30,0x3fu,0x15u))==select8(b30,0x16u,0x01u));}ALWAYS_INLINE u1 f10_ok(u32 w){u32 y=s0(w);u8 b=or8(or8(and8((u8)(y>>12u),3u),and8((u8)(y>>21u),0x0cu)),and8((u8)(y>>23u),0x30u));u1 b30=(u1)((w>>30u)&1u);return(u1)(and8(b,select8(b30,0x15u,0x3fu))==select8(b30,0x01u,0x16u));}ALWAYS_INLINE int f11_tier(u32 w){u32 d=s0(w+0x0601dcd4u)-s0(w);if(d==0x2000be60u||d==0xe000be60u){return 1;}if(d==0x2000bde0u||d==0xe000bde0u||d==0x20013e60u||d==0xe0013e60u||d==0x20013de0u||d==0xe0013de0u){return 2;}
return 0;}extern void independent_uniform_random256(u256_t*out);u256_t ADV_MEM[6]={{.v={0x04c00000087a0ee0ULL,0x3ffc0020d6b97c05ULL,0xfcff00000ff9ff20ULL,0x2949840b088a1120ULL}},{.v={0x1006012040040020ULL,0xf8780fe005010000ULL,0xb8080100a0dfb11aULL,0xd9c368f83c3e0000ULL}},{.v={0x18b81020807d6401ULL,0x48080100a121feeaULL,0x2a3c9b0844c20000ULL,0x5f263fe680829c01ULL}},{.v={0x3bfb001900f021edULL,0x0b027fd800fd7f18ULL,0xc857a13a054017e4ULL,0x1ad6a0e05b1eaa6cULL}},
{.v={0xa95fcee6dfe78f9eULL,0x03010060c083f6e1ULL,0xb227eff1899478a0ULL,0xef0198e09e2a27e9ULL}},{.v={0xa87db919bc4a3990ULL,0xca0accd224b92002ULL,0x0000000000000000ULL,0x0000000000000000ULL}}};static const u256_t IV_256={.v={0xbb67ae856a09e667ULL,0xa54ff53a3c6ef372ULL,0x9b05688c510e527fULL,0x5be0cd191f83d9abULL}};static const u256_t P0B_KQ0={.v={0x923f82a4ab1c5ed5ULL,0x3956c25b59f111f1ULL,0xb5c0fbcfe9b5dba5ULL,0x428a2f9871374491ULL}};static const u256_t P0B_LIM_T={.v={0ULL,9ULL<<14,0ULL,0ULL}};
static const u256_t P0B_LIM_H={.v={0ULL,9ULL<<11,0ULL,0ULL}};static const u256_t G_WIN_256={.v={0x9d453173a5d38a58ULL,3ULL,0ULL,0ULL}};static volatile u32 CORE_A4,CORE_A5,CORE_A6,CORE_A7,CORE_E8,CORE_E9,CORE_E10,CORE_E11;static volatile u32 CORE_W12,CORE_W13,CORE_W14,CORE_W15,CORE_G16,CORE_G17;static volatile u32 S1_W14,S1_W15,C_BASE,E7_BASE,C_E6_BASE,C_W11,CA3_BASE;static volatile u32 R2_MASK_R,R2_VAL_R,HI19_0_R,HI19_1_R,F9_TGT;static u32 F0_0_R,F0_1_R,F0_2_R;
static u64 P0A_OPS;typedef struct{u64 nm,mm,ct,trips;}det_t;static det_t DETM;static const u64 CAP_DET_NM=1ULL<<36,CAP_DET_MM=1ULL<<33,CAP_DET_CT=1ULL<<35;static inline int dt_dead(void){return DETM.nm>=CAP_DET_NM||DETM.mm>=CAP_DET_MM||DETM.ct>=CAP_DET_CT;}static inline int dt_m(u64 a,u64 b,u64 c){DETM.trips++;if(a>CAP_DET_NM-DETM.nm||b>CAP_DET_MM-DETM.mm||c>CAP_DET_CT-DETM.ct){DETM.nm=CAP_DET_NM;DETM.mm=CAP_DET_MM;DETM.ct=CAP_DET_CT;return 1;}DETM.nm+=a;DETM.mm+=b;DETM.ct+=c;return 0;}
static u256_t NLANE_BIT_0,NLANE_BIT_1,NLANE_BIT_2,NLANE_BIT_3;static u256_t NLANE_BIT_4,NLANE_BIT_5,NLANE_BIT_6,NLANE_BIT_7;static u256_t S1_OUT_0,S1_OUT_1,S1_OUT_2,S1_OUT_3,S1_OUT_4,S1_OUT_5,S1_OUT_6,S1_OUT_7;
#define DK4B(P) P##_A0,P##_A1,P##_A2,P##_A3,P##_A4,P##_A5,P##_A6,P##_A7,P##_A8,P##_A9,P##_A10,P##_D1,P##_D2,P##_D3,P##_D4,P##_D5,P##_D6,P##_D7,P##_D8,P##_D9,P##_D10,P##_D11
#define DK4C(P) DK4B(P##_B0),DK4B(P##_B1),DK4B(P##_B2),DK4B(P##_B3)
static volatile u256_t DK4C(K4_C0),DK4C(K4_C1),DK4C(K4_C2);static u256_t K4_C2_B3_VMASK,DK4C(CUR),CUR_B3_VMASK;
#undef DK4C
#undef DK4B
static volatile u256_t BP_XV_0,BP_XV_1,BP_XV_2,BP_XV_3,BP_XV_4,BP_XV_5,BP_XV_6,BP_XV_7,BP_XV_8,BP_XV_9,BP_XV_10,BP_XV_11,BP_XV_12;static volatile u256_t BP_XV_13,BP_XV_14,BP_XV_15,BP_XV_16,BP_XV_17,BP_XV_18,BP_XV_19,BP_XV_20,BP_XV_21,BP_XV_22,BP_XV_23,BP_XV_24;static volatile u256_t BP_A0_0,BP_A0_1,BP_A0_2,BP_A0_3,BP_A0_4,BP_A0_5,BP_A0_6,BP_A0_7,BP_A0_8,BP_A0_9,BP_A0_10;static volatile u256_t BP_CV_0,BP_CV_1,BP_CV_2,BP_VAL;
static volatile u256_t S15_Y0,S15_Y1,S15_Y2,S15_Y3,S15_Y4,S15_Y5,S15_Y6,S15_Y7,S15_Y8,S15_Y9,S15_Y10,S15_Y11,S15_Y12;static volatile u256_t S15_Y13,S15_Y14,S15_Y15,S15_Y16,S15_Y17,S15_Y18,S15_Y19,S15_Y20,S15_Y21,S15_Y22,S15_Y23,S15_Y24;static volatile u256_t S15_ANY,S15_M0,S15_M1,S15_M2,S15_M3,S15_M4,S15_M5,S15_M6,S15_M7;static volatile u256_t S15_M8,S15_M9,S15_M10,S15_M11,S15_M12,S15_M13,S15_M14,S15_M15;
static volatile u256_t C2_Y3,C2_M0,C2_M1,C2_M2,C2_M3,C2_M4,C2_M5,C2_M6,C2_M7,C2_M8,C2_M9,C2_M10,C2_M11,C2_M12,C2_M13,C2_M14,C2_M15;
static volatile u256_v y0,y1,y2,y3,y4,y5,y6,y7,y8,y9,ya,yb,yc,yd,ye,yf,yg,yh,yi,yj,yk,yl,ym,yn,yo,g0,g1,g2,g3,g4,g5,g6,g7,g8,g9,ga,gb,gc,gd,ge,gf,gg,gh,gi,gj,gk,gl,gm,gn,go,gp,gq,gr,gs,gt,gu,gv,gx,gy,gz,gA,gB,gC,gD,gE,gF,gG,gH,gI,gJ,gK,gL,gM,gN,gO,gP,gQ,gR,gS,gT,gU,gV,gW,gX,gY,gZ,g_,h3,h4,h5,h6,h7,h8,h9,ha,hb,hd,he,hf,hg,hj,hk,hm,hn,ho,hp,hq,hr,ht,hu,hv,hw,hx,hy,hz,hA,hB,hC,hD,hE,hF,hG,hH,hI,hJ,hK,hL,hM,hN,hO,hP,hQ,hR,hS,hT,hU,hV,hW,hX,hY,hZ,h_,i0,i1,i2,i3,i4,i5,i6,i7,i8,i9,ia,ib,ic,id,ig,ih,ii,ij,ik,il,im,io,ip,iq,ir,it,iu,iv,iw,ix,iy,iz,iA,iB,iC,iD,iE,iF,iG,iH,iI,iJ,iK,iL,iM,iN,iO,iP,iQ,iR,iS,iT,iU,iV,iW,iX,iY,iZ,i_,j0,j1,j2,j3,j4,j5,j6,j7,j8,j9,ja,jb,jc,jd,je,jf,jg,jh,ji,jj,jk,jl,jm,jn,jo,jp,jq,jr,js,jt,ju,jv,jw,jx,jy,jz,jA,jB,jC,jD,jE,jF,jG,jH,jI,jJ,jK,jL,jM,jN,jO,jP,jQ,jR,jS,jT,jU,jV,jW,jX,jY,jZ,j_,k0,k1,k2,k3,k4,k5,k6,k7,k8,k9,ka,kb,kc,kd,ke,kf,kg,kh,kj,kk,kl,km,kn,ko,kp,ks,kt,ku,kv,kx,ky,kz,kA,kB,kC,kD,kE,kF,kG,kH,kI,kJ,kK,kL,kM,kN,kO,kP,kQ,kR,kS,kT,kU,kV,kW,kX,kY,kZ,k_,l0,l1,l2,l3,l4,l5,l6,l7,l8,l9,la,lb,lc,ld,le,lf,lg,lh,li,lj,lk,ll,lm,lp,lq,lr,ls,lt,lu,lv,lw,lx,ly,lz,lA,lB,lC,lD,lE,lF,lG,lH,lI,lJ,lK,lL,lM,lN,lO,lP,lQ,lR,lS,lT,lU,lV,lW,lX,lY,lZ,l_,m8,m9,ma,mb,mc,md,me,mg,mh,mi,mj,mk,ml,mn,mo,mp,mr,ms,mt,mu,mv,mx,my,mz,mA,mB,mC,mD,mE,mF,mG,mH,mI,mJ,mK,mL,mM,mN,mO,mP,mQ,mR,mS,mT,mU,mV,mW,mX,mY,mZ,m_,n0,n1,n2,n3,n4,n5,n6,n7,n8,n9,nc,nd,ng,nh,ni,nj,nl,no,nq,nr,ns,nt,nu,nv,nx,ny,nz,nA,nB,nC,nD,nE,nF,nG,nH,nI,nJ,nK,nL,nM,nN,nO,nP,nQ,nR,nS,nT,nU,nV,nW,nX,nY,nZ,n_,o0,o2,o3,o4,o5,o6,o7,o8,o9,oa,ob,oc,od,oe,of,og,oh,oi,oj,ol,om,on,oo,op,oq,os,ot,ou,ov,ow,ox,oy,oz,oA,oB,oC,oD,oE,oF,oG,oH,oI,oJ,oK,oL,oM,oN,oO,oP,oQ,oR,oS,oT,oU,oV,oW,oX,oY,oZ,o_,p0,p1,p2,p3,p4,p5,p6,p7,p8,p9,pa,pb,pc,pd,pe,pf,pg,pi,pj,pl,pn,po,pp,pq,ps,pt,pu,pv,pw,px,py,pz,pA,pB,pC,pD,pE,pF,pG,pH,pI,pJ,pK,pL,pM,pN,pO,pP,pQ,pR,pS,pT,pU,pV,pW,pX,pY,pZ,p_,r3,r4,r5,r6,r7,r8,r9,ra,rb,rd,re,rf,rg,rh,ri,rj,rk,rl,rn,ro,rp,rq,rr,rs,rt,ru,rv,rw,rx;
static volatile u64 a0,aa,ac,ad,ae,af,ag,ah,aj,ak,al,am,an,ao,aq,at,au,aw,ax,ay,az,aA,aB,aC,aD,aE,aF,aG,aH,aI,aJ,aK,aL,aM,aN,aO,aP,aQ,aR,aS,aT,aU,aV,aW,aX,aY,aZ,a_,b4,b5,b6,b7,b8,b9,bb,bc,bd,bg,bh,bj,bk,bl,bm,bn,bo,bp,bq,bs,bt,bu,bv,bw,bx,by,bz,bA,bB,bC,bD,bE,bF,bG,bH,bI,bJ,bK,bL,bM,bN,bO,bP,bQ,bR,bS,bT,bU,bV,bW,bX,bY,bZ,b_,cb,cc,cd,cg,ch,cj,ck,cl,cm,cn,co,cp,cq,cr,cs,cu,cw,cx,cz,cA,cB,cC,cD,cE,cF,cG,cH,cI,cJ,cK,cL,cM,cN,cO,cP,cQ,cR,cS,cT,cU,cV;
static volatile u64 SB_XV_0,SB_XV_1,SB_XV_2,SB_XV_3,SB_XV_4,SB_XV_5,SB_XV_6,SB_XV_7,SB_XV_8,SB_XV_9,SB_XV_10,SB_XV_11,SB_XV_12;static volatile u64 SB_XV_13,SB_XV_14,SB_XV_15,SB_XV_16,SB_XV_17,SB_XV_18,SB_XV_19,SB_XV_20,SB_XV_21,SB_XV_22,SB_XV_23,SB_XV_24;static volatile u64 SB_A0_0,SB_A0_1,SB_A0_2,SB_A0_3,SB_A0_4,SB_A0_5,SB_A0_6,SB_A0_7,SB_A0_8,SB_A0_9,SB_A0_10,SB_CV_0,SB_CV_1,SB_CV_2,SB_VAL;
static volatile u64 SY_0,SY_1,SY_2,SY_3,SY_4,SY_5,SY_6,SY_7,SY_8,SY_9,SY_10,SY_11,SY_12,SY_13,SY_14,SY_15,SY_16,SY_17,SY_18,SY_19,SY_20,SY_21,SY_22,SY_23,SY_24;
#define DS4(P) P##_0,P##_1,P##_2,P##_3
static volatile u256_v DS4(S2P_u0),DS4(S2P_u1),DS4(S2P_u2),DS4(S2P_u3),DS4(S2P_u4),DS4(S2P_u5),DS4(S2P_u6),DS4(S2P_u7),DS4(S2P_u8),DS4(S2P_u9),DS4(S2P_u10),DS4(S2P_z0),DS4(S2P_z1),DS4(S2P_z2),DS4(S2P_z3),DS4(S2P_z4),DS4(S2P_z5),DS4(S2P_z6),DS4(S2P_z7),DS4(S2P_z8),DS4(S2P_z9),DS4(S2P_z10),DS4(S2P_p),DS4(S2P_q),DS4(S2P_pq),DS4(S2P_t74z8),DS4(S2P_t85z9),DS4(S2P_t85u19),DS4(S2P_t96u20),DS4(S2P_e23),DS4(S2P_e24),DS4(S2P_pe27),DS4(S2P_pe28),DS4(S2P_Bz11),DS4(S2P_pb22),DS4(S2P_pe25),DS4(S2P_u1t85),DS4(S2P_t74z8u4),DS4(S2P_u18),DS4(S2P_u19),DS4(S2P_u20),DS4(S2P_u21),DS4(S2P_t74),DS4(S2P_t85),DS4(S2P_t96),DS4(S2P_pu25),DS4(S2P_pu15),DS4(S2P_pu16),DS4(S2P_pu17),DS4(S2P_pu22),DS4(S2P_pu23),DS4(S2P_pu24),DS4(S2P_pc18),DS4(S2P_pz14),DS4(S2P_ps022),DS4(S2M_c18_0),DS4(S2M_z19_0),DS4(S2M_z20_0),DS4(S2M_z21_0),DS4(S2M_c22_0),DS4(S2M_u15_0),DS4(S2M_u16_0),DS4(S2M_u17_0),DS4(S2M_z14_0),DS4(S2M_p18),DS4(S2M_P20),DS4(S2M_P21),DS4(S2M_P22);
#undef DS4
static u256_t S2_H0_0,S2_H0_1,S2_H0_2,S2_H0_3;static u256_t S2_H1_0,S2_H1_1,S2_H1_2,S2_H1_3;static u256_t S2_H2_0,S2_H2_1,S2_H2_2,S2_H2_3;static u256_t S2_H3_0,S2_H3_1,S2_H3_2,S2_H3_3;static u256_t S2D_a0,S2D_a1,S2D_a2,S2D_a3,S2D_a4,S2D_a5,S2D_a6,S2D_a7,S2D_a8,S2D_a9,S2D_a10;static u256_t S2D_d1,S2D_d2,S2D_d3,S2D_d4,S2D_d5,S2D_d6,S2D_d7,S2D_d8,S2D_d9,S2D_d10,S2D_d11;static u256_t P0B_H_OUT,P0B_CV_OUT,P0B_AE_IN,P0B_KQ_IN,P0B_MQ_IN,P0B_M07_IN,P0B_MX8_IN;
typedef struct{u32 cv0,cv1,cv2,cv4,cv5,ce0,ch0,c9,cx0;u1 done;}cv_slot_t;typedef struct{u256_t b0_lo,b0_hi;u32 cv3,cv6,cv7;}cv_b0_t;static cv_slot_t CV_SLOT_0,CV_SLOT_1,CV_SLOT_2,CV_SLOT_3,CV_SLOT_4,CV_SLOT_5,CV_SLOT_6,CV_SLOT_7,CV_CUR;static cv_b0_t CV_B0_0,CV_B0_1,CV_B0_2,CV_B0_3,CV_B0_4,CV_B0_5,CV_B0_6,CV_B0_7,CV_B0_CUR;static u256_t OUTBUF_0,OUTBUF_1,OUTBUF_2,OUTBUF_3,OUTBUF_4,OUTBUF_5,OUTBUF_6,OUTBUF_7;static u8 CV_RING3,FQ_AGE,SQ_AGE,S0_NF0_4;
static u32 CNT_S1_SLW,CNT_FLUSH_F,CNT_FLUSH_S,CNT_S15_U4,CNT_S15_D19,CNT_CLAW;static u32 CNT_S2_C02,CNT_S2_C13,CNT_S2_M8,CNT_S2_MID,CNT_S2_SLOW,CNT_S2_STR,CNT_S2_LIMB,CNT_S2Y;static u32 CNT_F10_8,CNT_F10_16,CNT_F10_HIT,CNT_G1,CNT_G2,CNT_S2_4C14,CNT_S2_4C15,CNT_S2_2C14,CNT_S2_2C15;
#ifdef PRB_RAISED_CAPS
PRB_CAP_DEFS
#else
#define PRB_S11_PAIR() ((void)0)
#define PRB_ALLOW_FOUND 1
#define W_CV_WIN 49152u
#define CAP_S1_SLW 9887u
#define CAP_FLUSH_F 9998u
#define CAP_FLUSH_S 9270u
#define CAP_S15_U4 2138451u
#define CAP_S15_D19 149384u
#define CAP_CLAW 74924u
#define CAP_S2_C02 35408u
#define CAP_S2_C13 26669u
#define CAP_S2_M8 8490u
#define CAP_S2_MID 4342u
#define CAP_S2_SLOW 1320u
#define CAP_S2_STR 260227u
#define CAP_S2_LIMB 284211u
#define CAP_S2Y 292615u
#define CAP_F10_8 17502u
#define CAP_F10_16 3665u
#define CAP_F10_HIT 4034u
#define CAP_G1 192u
#define CAP_G2 224u
#define CAP_S2_4C14 1956775u
#define CAP_S2_4C15 1031975u
#define CAP_S2_2C14 122004u
#define CAP_S2_2C15 64400u
#endif
#define C39_STEP(k, wv) do{\
u32 _t1=h+S1(e)+ch32(e,f,g)+(k)+(wv);\
u32 _t2=S0(a)+maj32(a,b,c);\
h=g;g=f;f=e;e=d+_t1;d=c;c=b;b=a;a=_t1+_t2;\
}while(0)
#define C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15) \
(w0=s1(w14)+w9+s0(w1)+w0)
ALWAYS_INLINE u256_t compress39_body(u256_t cvw,u256_t m07,u256_t m815){u32 a=(u32)cvw.w0,b=(u32)(cvw.w0>>32),c=(u32)cvw.w1,d=(u32)(cvw.w1>>32);u32 e=(u32)cvw.w2,f=(u32)(cvw.w2>>32),g=(u32)cvw.w3,h=(u32)(cvw.w3>>32);u32 w0=(u32)m07.w0,w1=(u32)(m07.w0>>32),w2=(u32)m07.w1,w3=(u32)(m07.w1>>32);u32 w4=(u32)m07.w2,w5=(u32)(m07.w2>>32),w6=(u32)m07.w3,w7=(u32)(m07.w3>>32);u32 w8=(u32)m815.w0,w9=(u32)(m815.w0>>32),w10=(u32)m815.w1,w11=(u32)(m815.w1>>32);
u32 w12=(u32)m815.w2,w13=(u32)(m815.w2>>32),w14=(u32)m815.w3,w15=(u32)(m815.w3>>32);C39_STEP(0x428a2f98u,w0);C39_STEP(0x71374491u,w1);C39_STEP(0xb5c0fbcfu,w2);C39_STEP(0xe9b5dba5u,w3);C39_STEP(0x3956c25bu,w4);C39_STEP(0x59f111f1u,w5);C39_STEP(0x923f82a4u,w6);C39_STEP(0xab1c5ed5u,w7);C39_STEP(0xd807aa98u,w8);C39_STEP(0x12835b01u,w9);C39_STEP(0x243185beu,w10);C39_STEP(0x550c7dc3u,w11);C39_STEP(0x72be5d74u,w12);C39_STEP(0x80deb1feu,w13);C39_STEP(0x9bdc06a7u,w14);C39_STEP(0xc19bf174u,w15);
C39_STEP(0xe49b69c1u,C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));C39_STEP(0xefbe4786u,C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));C39_STEP(0x0fc19dc6u,C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));C39_STEP(0x240ca1ccu,C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));C39_STEP(0x2de92c6fu,C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));C39_STEP(0x4a7484aau,C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));
C39_STEP(0x5cb0a9dcu,C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));C39_STEP(0x76f988dau,C39_ADV(w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6));C39_STEP(0x983e5152u,C39_ADV(w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7));C39_STEP(0xa831c66du,C39_ADV(w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8));C39_STEP(0xb00327c8u,C39_ADV(w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9));C39_STEP(0xbf597fc7u,C39_ADV(w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10));
C39_STEP(0xc6e00bf3u,C39_ADV(w12,w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11));C39_STEP(0xd5a79147u,C39_ADV(w13,w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12));C39_STEP(0x06ca6351u,C39_ADV(w14,w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13));C39_STEP(0x14292967u,C39_ADV(w15,w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14));C39_STEP(0x27b70a85u,C39_ADV(w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15));C39_STEP(0x2e1b2138u,C39_ADV(w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0));
C39_STEP(0x4d2c6dfcu,C39_ADV(w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1));C39_STEP(0x53380d13u,C39_ADV(w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2));C39_STEP(0x650a7354u,C39_ADV(w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3));C39_STEP(0x766a0abbu,C39_ADV(w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4));C39_STEP(0x81c2c92eu,C39_ADV(w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w0,w1,w2,w3,w4,w5));return u256_mk4(pk2((u32)cvw.w0+a,(u32)(cvw.w0>>32)+b),pk2((u32)cvw.w1+c,(u32)(cvw.w1>>32)+d),
pk2((u32)cvw.w2+e,(u32)(cvw.w2>>32)+f),pk2((u32)cvw.w3+g,(u32)(cvw.w3>>32)+h));}NOINLINE void compress39_reg(void){P0B_H_OUT=compress39_body(P0B_CV_OUT,P0B_M07_IN,P0B_MX8_IN);}ALWAYS_INLINE void compress39_cv_reg(void);NOINLINE void compress39_ver_reg(void);NOINLINE void p0b_bwd8_reg(void){u256_t ae_init=P0B_AE_IN,kq=P0B_KQ_IN,mq=P0B_MQ_IN;u32 a4=(u32)ae_init.w0,a3=(u32)(ae_init.w0>>32),a2=(u32)ae_init.w1,a1=(u32)(ae_init.w1>>32);
u32 e4=(u32)ae_init.w2,e3=(u32)(ae_init.w2>>32),e2=(u32)ae_init.w3,e1=(u32)(ae_init.w3>>32);for(int step=0;step<8;step++){u32 t2=S0(a3)+maj32(a3,a2,a1),t1=a4-t2;u32 na=e4-t1,ne=t1-S1(e3)-ch32(e3,e2,e1)-(u32)kq.w0-(u32)mq.w0;a4=a3;a3=a2;a2=a1;a1=na;e4=e3;e3=e2;e2=e1;e1=ne;kq=u256_shr32(kq);mq=u256_shr32(mq);}P0B_CV_OUT=u256_mk4(pk2(a4,a3),pk2(a2,a1),pk2(e4,e3),pk2(e2,e1));}static const u32 K39_OFF[39]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,
0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,0x650a7354u,0x766a0abbu,0x81c2c92eu};static const u32 DELTA16_OFF[16]={0u,0u,0u,0u,0u,0u,0u,0u,0x40000000u,0xf7801000u,0xc0000000u,0x0601dcd4u,0xffefe800u,0u,0u,0u};
typedef struct{u32 wl;u8 b,ca,ce,cch,cmj,pad[3];}p0a_fr_t;typedef struct{u32 adv[44],w9_11[3],cert_cv[8],cert_mx[16];u32 dA[19],xA[19],dE[19],xE[19],dS0[19],dS1[19],dCh[19],dMaj[19];u32 A[18],E[18],e13_vals[8],hi_v[64],hi_c[64];u32 a_pm[3][32],e_pm[3][32];u8 a_pr[3][32],e_pr[3][32],a_ph[3][32],e_ph[3][32];u32 eq12_m[64];u8 eq12_r[64];u32 A13_list[64],E17_list[256],valid_E[64][4];u32 ws[3][64],as[3][64],es[3][64];p0a_fr_t stk[4096];}p0a_scratch_t;typedef struct{
union{u32 pkw[24u*2048u];struct{u32 fib_key[8192],fib_wt[8192];};};pkw_t pkl[4096u];u8 fwd[2048u][4u],nfwd[2048u][4u];u64 tmp[256u][16u];u32 sc[256],span_kap[256],k11_vals[24],hi_v[64],hi_c[64];u8 span_tier[256],k11_rank[256];u64 dp[33][4],w135[135];u32 f135[135],ord[135];}p12_scratch_t;typedef union{p0a_scratch_t p0a;p12_scratch_t p12;}off_scratch_u;static off_scratch_u OFF_SCRATCH;_Static_assert(sizeof(off_scratch_u)<=32768u*32u,"OFF_SCRATCH<=2^15 u256 words(address_bits=15)");
ALWAYS_INLINE u32 off_u256_get32(u256_t w,u32 lane){if(lane==0u){return(u32)w.w0;}if(lane==1u){return(u32)(w.w0>>32);}if(lane==2u){return(u32)w.w1;}if(lane==3u){return(u32)(w.w1>>32);}if(lane==4u){return(u32)w.w2;}if(lane==5u){return(u32)(w.w2>>32);}if(lane==6u){return(u32)w.w3;}return(u32)(w.w3>>32);}ALWAYS_INLINE void off_u256_setbit(u256_t*v,u32 bit){u64 m=1ULL<<(bit&63u);u32 q=bit>>6;if(q==0u){v->w0|=m;}else if(q==1u){v->w1|=m;}else if(q==2u){v->w2|=m;}else{v->w3|=m;}}
ALWAYS_INLINE u32 parity32(u32 x){x^=x>>16;x^=x>>8;x^=x>>4;return(0x6996u>>(x&15u))&1u;}ALWAYS_INLINE u32 msb32(u32 x){return 31u-(u32)__builtin_clz(x);}NOINLINE u32 off_S(u32 x,int is_s1){if(dt_m(12,0,4)){return 0;}return is_s1?S1(x):S0(x);}NOINLINE u32 off_s(u32 x,int is_s1){if(dt_m(10,0,4)){return 0;}return is_s1?s1(x):s0(x);}NOINLINE int off_chk_diff(u32 x,u32 d,u32 xv,u32 ds,int is_s1){if(dt_m(6,0,4)){return 0;}u32 xp=x+d;return(x^xp)==xv&&(off_S(xp,is_s1)-off_S(x,is_s1))==ds;}
NOINLINE u32 off_dch(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz){if(dt_m(13,0,4)){return 0;}return ch32(x+dx,y+dy,z+dz)-ch32(x,y,z);}NOINLINE u32 off_dmaj(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz){if(dt_m(15,0,4)){return 0;}return maj32(x+dx,y+dy,z+dz)-maj32(x,y,z);}NOINLINE u32 off_prev_a(u32 ev,u32 ap,u32 a1,u32 a2,u32 a3){if(dt_m(20,0,4)){return 0;}return ev-(ap-S0(a1)-maj32(a1,a2,a3));}NOINLINE int off_f11(u32 w){if(dt_m(30,0,12)){return 0;}return f11_tier(w);}
ALWAYS_INLINE u1 f9_ok_off(u32 w){if(dt_m(22,1,4)){return 0;}return(u1)((s0(w+0xf7801000u)-s0(w))==F9_TGT);}ALWAYS_INLINE u32 kap_to_t2_idx_off(u32 k){if(dt_m(32,0,4)){return 0;}u32 b1=(k>>1)&1u;return(((k>>30)&3u)<<6)|(((k>>14)&1u)<<5)|(b1<<4)|(((k>>9)&1u)<<3)|(((k>>7)&1u)<<2)|(((k>>3)&1u)<<1)|a1((u1)((k>>2)&1u),(u1)(b1^1u));}static u32 p0a_signed_mask(u32 x,u32 sm){u32 val=0u,k=0u;if(dt_m(2,0,4)){return 0;}for(u32 b=0u;b<32u;b++){if(dt_m(9,0,4)){return 0;}
if((x>>b)&1u){val=((sm>>k)&1u)?(val-(1u<<b)):(val+(1u<<b));k++;}}return val;}static void startup_init_advice_and_lanes(void){p0a_scratch_t*s=&OFF_SCRATCH.p0a;if(dt_m(4,68,4)){return;}for(u32 i=0u;i<44u;i++){if(dt_m(12,5,12)){return;}s->adv[i]=off_u256_get32(ADV_MEM[i>>3],i&7u);}F9_TGT=s->adv[35]&0xffff0000u;u256_t nb[8];for(u32 k=0u;k<8u;k++){if(dt_m(6,4,4)){return;}nb[k]=u256_zero();for(u32 ln=0u;ln<256u;ln++){if(dt_m(11,2,8)){return;}if(!((ln>>k)&1u)){off_u256_setbit(&nb[k],ln);}}}
NLANE_BIT_0=nb[0];NLANE_BIT_1=nb[1];NLANE_BIT_2=nb[2];NLANE_BIT_3=nb[3];NLANE_BIT_4=nb[4];NLANE_BIT_5=nb[5];NLANE_BIT_6=nb[6];NLANE_BIT_7=nb[7];}static u32 p0a_derive_r2(const u32*tab10,u32 e8_v,u32 e9_v){u32 xE9=tab10[17],e9p=e9_v+tab10[11],dCh10=tab10[12]-DELTA16_OFF[10]-tab10[29];if(dt_m(4,5,4)){return 0;}u32 r2v=0u,br=0u;for(u32 b=0u;b<32u;b++){if(dt_m(12,0,4)){return 0;}if((xE9>>b)&1u){u32 c0_0=(e9_v>>b)&1u,c1_0=(e9p>>b)&1u,e8b=(e8_v>>b)&1u,tb=(dCh10>>b)&1u;
for(u32 e7b=0u;e7b<2u;e7b++){if(dt_m(12,0,8)){return 0;}int diff=(int)(c1_0?e8b:e7b)-(int)(c0_0?e8b:e7b)-(int)br;if((u32)(diff&1)==tb){if(e7b){r2v|=(1u<<b);}br=(diff<0)?1u:0u;break;}}}else{br=(-(int)br<0)?1u:0u;}}return r2v;}static u32 p0a_base_eqs(u32 dx,u32 xx,int is_s1,u32 dlin,u32 eq_m[64],u8 eq_r[64]){u32 n=0u,c=xx^dx;if(dt_m(40,32,72)){return 0;}for(u32 b=0u;b<31u;b++){if(dt_m(12,2,4)){return 0;}if(((dx>>b)&1u)!=((c>>b)&1u)){eq_m[n]=(1u<<b);eq_r[n++]=(u8)((c>>(b+1u))&1u);}}
u32 xy=off_S(xx,is_s1),cy=xy^dlin,rows[32];if(dt_dead())return 0u;for(u32 b=0u;b<32u;b++){rows[b]=0u;}for(u32 j=0u;j<32u;j++){if(dt_m(4,0,4)){return 0;}u32 v=off_S(1u<<j,is_s1);if(dt_dead())return 0u;for(u32 b=0u;b<32u;b++){if(dt_m(5,2,4)){return 0;}if((v>>b)&1u){rows[b]|=(1u<<j);}}}for(u32 b=0u;b<31u;b++){if(dt_m(11,3,4)){return 0;}if(((dlin>>b)&1u)!=((cy>>b)&1u)){eq_m[n]=rows[b];eq_r[n++]=(u8)((cy>>(b+1u))&1u);}}return n;}
NOINLINE int p0a_rref(u32 n,const u32 eq_m[],const u8 eq_r[],u32 pm[32],u8 pr[32],u8 ph[32]){if(dt_m(34,96,68)){return 0;}for(u32 b=0u;b<32u;b++){pm[b]=0u;pr[b]=0u;ph[b]=0u;}for(u32 i=0u;i<n;i++){if(dt_m(5,2,6)){return 0;}u32 m=eq_m[i];u8 r=eq_r[i];while(m!=0u){if(dt_m(6,4,4)){return 0;}u32 hi=msb32(m);if(ph[hi]){m^=pm[hi];r^=pr[hi];}else{pm[hi]=m;pr[hi]=r;ph[hi]=1u;break;}}if(m==0u&&r!=0u){return 0;}}return 1;}
NOINLINE u32 p0a_rref_basis(u32 pm[32],u8 pr[32],const u8 ph[32],u32*base_out,u32 vecs[20]){if(dt_m(4,1,6)){return 0;}for(u32 hi=0u;hi<32u;hi++){if(dt_m(3,1,4)){return 0;}if(!ph[hi]){continue;}for(u32 h2=0u;h2<32u;h2++){if(dt_m(7,8,5)){return 0;}if(h2!=hi&&ph[h2]&&((pm[h2]>>hi)&1u)){pm[h2]^=pm[hi];pr[h2]^=pr[hi];}}}u32 base=0u,nf=0u;for(u32 hi=0u;hi<32u;hi++){if(dt_m(4,2,4)){return 0;}if(ph[hi]&&pr[hi]){base|=(1u<<hi);}}for(u32 fb=0u;fb<32u;fb++){if(dt_m(5,2,5)){return 0;}if(ph[fb]){continue;}u32 v=(1u<<fb);
for(u32 hi=0u;hi<32u;hi++){if(dt_m(5,2,4)){return 0;}if(ph[hi]&&((pm[hi]>>fb)&1u)){v|=(1u<<hi);}}if(nf<20u){vecs[nf++]=v;}}*base_out=base;return nf;}static u32 p0a_enum_rref(u32 pm[32],u8 pr[32],const u8 ph[32],u32 out[],u32 max_out){if(dt_m(2,1,5)){return 0;}u32 base=0u,vecs[20],nf=p0a_rref_basis(pm,pr,ph,&base,vecs),n=1u;if(dt_dead())return 0u;out[0]=base;for(u32 k=0u;k<nf;k++){if(dt_m(5,0,5)){return 0;}if(n*2u>max_out){return 0u;}for(u32 i=0u;i<n;i++){if(dt_m(3,3,4)){return 0;}out[n+i]=out[i]^vecs[k];}n<<=1;}
return n;}NOINLINE int p0a_build_rref(u32 dx,u32 xx,int is_s1,u32 dlin,u32 pm[32],u8 pr[32],u8 ph[32]){if(dt_m(1,0,4)){return 0;}u32 eq_m[64];u8 eq_r[64];return p0a_rref(p0a_base_eqs(dx,xx,is_s1,dlin,eq_m,eq_r),eq_m,eq_r,pm,pr,ph);}NOINLINE u32 p0a_enum_valid(u32 dx,u32 xx,int is_s1,u32 dlin,u32 out[],u32 max_out){if(dt_m(2,0,6)){return 0;}u32 pm[32];u8 pr[32],ph[32];if(!p0a_build_rref(dx,xx,is_s1,dlin,pm,pr,ph)){return 0u;}u32 raw=p0a_enum_rref(pm,pr,ph,out,max_out),n=0u;if(dt_dead())return 0u;
for(u32 i=0u;i<raw;i++){if(dt_m(3,3,4)){return 0;}if(off_chk_diff(out[i],dx,xx,dlin,is_s1)){out[n++]=out[i];}}return n;}
#define CAP_P0A_OPS (1ULL<<30)
NOINLINE u32 p0a_solve_step_w(p0a_scratch_t*s,u32 r){if(dt_m(100,40,16)){return 0;}u32 A1=s->A[r-1u],A2=s->A[r-2u],A3=s->A[r-3u],E1=s->E[r-1u],E2=s->E[r-2u],E3=s->E[r-3u];u32 t1_0=s->E[r-4u]+off_S(E1,1)+ch32(E1,E2,E3)+K39_OFF[r];u32 ba=t1_0+off_S(A1,0)+maj32(A1,A2,A3),be=s->A[r-4u]+t1_0;if(off_dch(E1,s->dE[r-1u],E2,s->dE[r-2u],E3,s->dE[r-3u])!=s->dCh[r]){return 0u;}if(off_dmaj(A1,s->dA[r-1u],A2,s->dA[r-2u],A3,s->dA[r-3u])!=s->dMaj[r]){return 0u;}
u32 Ap1=A1+s->dA[r-1u],Ap2=A2+s->dA[r-2u],Ep1=E1+s->dE[r-1u],Ep2=E2+s->dE[r-2u];u32 idx=r-14u,sp=0u,nsol=0u,xAr=s->xA[r],xEr=s->xE[r],dC1=s->dCh[r+1u],dM1=s->dMaj[r+1u];s->stk[sp++]=(p0a_fr_t){0u,0u,0u,0u,0u,0u,{0u,0u,0u}};while(sp>0u){if(dt_m(8,14,6)){return 0;}if(P0A_OPS+64ULL>CAP_P0A_OPS){return 0u;}P0A_OPS+=64ULL;p0a_fr_t fr=s->stk[--sp];if(fr.b==32u){if(dt_m(104,8,34)){return 0;}u32 wl=fr.wl,ar=ba+wl,er=be+wl;if(!off_chk_diff(ar,s->dA[r],xAr,s->dS0[r],0)||!off_chk_diff(er,s->dE[r],xEr,s->dS1[r],1)){continue;}
if(r==16u&&(off_s(wl+0xf7801000u,1)-off_s(wl,1))!=(0u-0x0601dcd4u)){continue;}if(nsol<64u){s->ws[idx][nsol]=wl;s->as[idx][nsol]=ar;s->es[idx][nsol]=er;nsol++;}continue;}if(dt_m(6,0,6)){return 0;}u32 b=fr.b;for(int wbi=1;wbi>=0;wbi--){if(dt_m(96,16,16)){return 0;}u32 wb=(u32)wbi,sa=((ba>>b)&1u)+wb+fr.ca,se=((be>>b)&1u)+wb+fr.ce;u32 nwl=fr.wl|(wb<<b);if(s->a_ph[idx][b]&&parity32((ba+nwl)&s->a_pm[idx][b])!=s->a_pr[idx][b]){continue;}if(s->e_ph[idx][b]&&parity32((be+nwl)&s->e_pm[idx][b])!=s->e_pr[idx][b]){continue;}
u32 eb=se&1u,ab=sa&1u,ebp=eb^((xEr>>b)&1u),abp=ab^((xAr>>b)&1u);int dfc=(int)(((ebp?Ep1:Ep2)>>b)&1u)-(int)(((eb?E1:E2)>>b)&1u)-(int)fr.cch;if((u32)(dfc&1)!=((dC1>>b)&1u)){continue;}int dfm=(int)(((abp?(Ap1|Ap2):(Ap1&Ap2))>>b)&1u)-(int)(((ab?(A1|A2):(A1&A2))>>b)&1u)-(int)fr.cmj;if((u32)(dfm&1)!=((dM1>>b)&1u)){continue;}if(sp<4096u){s->stk[sp++]=(p0a_fr_t){nwl,(u8)(b+1u),(u8)(sa>>1),(u8)(se>>1),(u8)(dfc<0),(u8)(dfm<0),{0u,0u,0u}};}}}return nsol;}
static u32 p0a_score_hi19(p0a_scratch_t*s,u32 a4,u32 a5,u32 a6,u32 a7,u32 e8,u32 e9,u32 e10,u32 e11,u32 r2m,u32 r2v,u32*tot_out){if(dt_m(72,4,16)){return 0;}u32 e7b=a7-off_S(a6,0)-maj32(a6,a5,a4),c6b=a6-off_S(a5,0),s1e9=off_S(e9,1);u32 cw11=e11-a7-off_S(e10,1)-ch32(e10,e9,e8)-K39_OFF[11],nhi=0u,tot=0u,fm=0xe044c2abu,sub=0u;do{if(dt_m(48,4,18)){return 0;}if(P0A_OPS+32ULL>CAP_P0A_OPS){*tot_out=0u;return 0u;}P0A_OPS+=32ULL;u32 w11=0x16a83440u|sub,e7=cw11-w11;if((e7&r2m)==r2v&&off_f11(w11)>0){
if(dt_m(28,6,6)){return 0;}u32 a3=e7-e7b,c6=c6b-maj32(a5,a4,a3);u32 hi19=((e10-a6-c6-s1e9-ch32(e9,e8,e7)-K39_OFF[10])>>11)&0x7ffffu;u32 k=0u;while(k<nhi&&s->hi_v[k]!=hi19){if(dt_m(4,1,4)){return 0;}k++;}if(k==nhi&&nhi<64u){s->hi_v[nhi]=hi19;s->hi_c[nhi]=0u;nhi++;}if(k<nhi){s->hi_c[k]++;}tot++;}sub=(sub-fm)&fm;}while(sub!=0u);u32 pairs=0u;for(u32 i=0u;i<nhi;i++){if(dt_m(9,2,5)){return 0;}if(((s->hi_v[i]>>3)&1u)&&s->hi_c[i]==1024u){
for(u32 j=0u;j<nhi;j++){if(dt_m(8,3,4)){return 0;}if(s->hi_v[j]==(s->hi_v[i]^8u)&&s->hi_c[j]==1024u){pairs++;break;}}}}*tot_out=tot;return pairs;}static int p0a_verify_19(const p0a_scratch_t*s,const u32 core[14],const u32 w9_11[3]){u32 cv[8],w[2][24],st[2][8],w8_test=0u;if(dt_m(800,108,132)){return 0;}while(w8_test<65536u&&!f8_ok(w8_test)){if(dt_m(26,0,4)){return 0;}w8_test++;}if(!f8_ok(w8_test)){return 0;}for(u32 i=2u;i<8u;i++){w[0][i]=0u;}w[0][8]=w8_test;for(u32 i=0u;i<3u;i++){w[0][9u+i]=w9_11[i];}
for(u32 i=0u;i<4u;i++){w[0][12u+i]=core[8u+i];}w[0][1]=core[13]-off_s(core[11],1)-w9_11[1];w[0][0]=core[12]-off_s(core[10],1)-w9_11[0]-off_s(w[0][1],0);u32 e7=core[7]-core[3]-off_S(core[6],1)-ch32(core[6],core[5],core[4])-K39_OFF[11]-w9_11[2];u32 e6=core[6]-core[2]-off_S(core[5],1)-ch32(core[5],core[4],e7)-K39_OFF[10]-w9_11[1];u32 e5=core[5]-core[1]-off_S(core[4],1)-ch32(core[4],e7,e6)-K39_OFF[9]-w9_11[0];u32 e4=core[4]-core[0]-off_S(e7,1)-ch32(e7,e6,e5)-K39_OFF[8]-w8_test;
P0B_AE_IN=u256_mk4(pk2(core[3],core[2]),pk2(core[1],core[0]),pk2(e7,e6),pk2(e5,e4));P0B_KQ_IN=P0B_KQ0;P0B_MQ_IN=u256_mk4(0ULL,0ULL,0ULL,pk2(w[0][1],w[0][0]));p0b_bwd8_reg();u256_t cvw=P0B_CV_OUT;for(u32 i=0u;i<8u;i++){cv[i]=off_u256_get32(cvw,i);}if(dt_m(600,184,230)){return 0;}for(u32 i=0u;i<16u;i++){w[1][i]=w[0][i]+DELTA16_OFF[i];}for(u32 p=0u;p<2u;p++){for(u32 i=0u;i<8u;i++){st[p][i]=cv[i];}for(u32 i=16u;i<24u;i++){w[p][i]=off_s(w[p][i-2u],1)+w[p][i-7u]+off_s(w[p][i-15u],0)+w[p][i-16u];}}
if(w[0][16]!=core[12]||w[0][17]!=core[13]){return 0;}if((w[1][16]-w[0][16])!=0xf7801000u||(w[1][17]-w[0][17])!=0xc0000000u){return 0;}for(u32 i=18u;i<24u;i++){if(w[0][i]!=w[1][i]){return 0;}}for(u32 r=0u;r<19u;r++){if(dt_m(16,8,16)){return 0;}for(u32 p=0u;p<2u;p++){if(dt_m(48,28,8)){return 0;}u32*sp2=st[p],t1=sp2[7]+off_S(sp2[4],1)+ch32(sp2[4],sp2[5],sp2[6])+K39_OFF[r]+w[p][r],t2=off_S(sp2[0],0)+maj32(sp2[0],sp2[1],sp2[2]);
sp2[7]=sp2[6];sp2[6]=sp2[5];sp2[5]=sp2[4];sp2[4]=sp2[3]+t1;sp2[3]=sp2[2];sp2[2]=sp2[1];sp2[1]=sp2[0];sp2[0]=t1+t2;}if(r<8u&&(st[0][0]!=st[1][0]||st[0][4]!=st[1][4])){return 0;}if(r>=4u&&r<=7u&&st[0][0]!=core[r-4u]){return 0;}if(r>=8u&&r<=11u&&st[0][4]!=core[r-4u]){return 0;}if(r>=8u){if(dt_m(72,14,26)){return 0;}if((st[1][0]-st[0][0])!=s->dA[r]||(st[1][4]-st[0][4])!=s->dE[r]){return 0;}
if(r<18u&&(!off_chk_diff(st[0][0],s->dA[r],s->xA[r],s->dS0[r],0)||!off_chk_diff(st[0][4],s->dE[r],s->xE[r],s->dS1[r],1))){return 0;}}}return 1;}NOINLINE int phase_P0a_find_core(void){static const u8 EF_W[9]={0u,0u,1u,1u,1u,1u,2u,2u,3u},EF_B[9]={2u,16u,2u,4u,13u,28u,0u,2u,10u};static const u8 AF_W[4]={0u,0u,1u,1u},AF_B[4]={3u,15u,2u,13u};if(dt_m(153400,44000,66800)){return 0;}P0A_OPS=64ULL;p0a_scratch_t*s=&OFF_SCRATCH.p0a;u32*TAB10=s->adv,E8_L2=s->adv[36],E9_L2=s->adv[37];
for(u32 i=0u;i<19u;i++){s->dA[i]=s->xA[i]=s->dE[i]=s->xE[i]=s->dS0[i]=s->dS1[i]=s->dCh[i]=s->dMaj[i]=0u;}s->dA[8]=s->xA[8]=s->dE[8]=s->xE[8]=0x40000000u;s->dA[9]=TAB10[0];s->xA[9]=TAB10[6];s->dA[12]=s->xA[12]=TAB10[1];s->dA[18]=0xc0000000u;for(u32 k=0u;k<4u;k++){s->dA[13u+k]=TAB10[2u+k];s->xA[13u+k]=TAB10[7u+k];}s->dE[15]=0xf0000000u;s->xE[15]=0x10000000u;s->dE[16]=s->xE[16]=0x100u;for(u32 k=0u;k<5u;k++){s->dE[9u+k]=TAB10[11u+k];s->xE[9u+k]=TAB10[17u+k];}s->dE[17]=TAB10[16];s->xE[17]=TAB10[22];
s->dS0[8]=s->dA[9]-s->dE[9];s->dS0[9]=TAB10[23];for(u32 k=0u;k<5u;k++){s->dS0[12u+k]=TAB10[24u+k];}s->dS1[8]=s->dE[9]-DELTA16_OFF[9];for(u32 k=0u;k<5u;k++){s->dS1[9u+k]=TAB10[29u+k];}s->dS1[15]=p0a_signed_mask(off_S(0x10000000u,1),(TAB10[35]>>4)&7u);s->dS1[16]=p0a_signed_mask(off_S(0x100u,1),TAB10[35]&7u);s->dS1[17]=TAB10[34];for(u32 r=9u;r<19u;r++){u32 dWr=(r<16u)?DELTA16_OFF[r]:((r==16u)?0xf7801000u:((r==17u)?0xc0000000u:0u));u32 dT1=s->dE[r]-s->dA[r-4u];s->dMaj[r]=s->dA[r]-dT1-s->dS0[r-1u];
if(r>=11u){s->dCh[r]=dT1-s->dE[r-4u]-s->dS1[r-1u]-dWr;}}u32 n13=p0a_enum_valid(s->dA[13],s->xA[13],0,s->dS0[13],s->A13_list,64u);u32 n17=p0a_enum_valid(s->dE[17],s->xE[17],1,s->dS1[17],s->E17_list,256u);if(!n13||!n17){return 0;}u32 n_eq12=p0a_base_eqs(s->dA[12],s->xA[12],0,s->dS0[12],s->eq12_m,s->eq12_r);for(u32 idx=0u;idx<3u;idx++){if(dt_m(95700,17500,35800)){return 0;}u32 r=14u+idx;if(!p0a_build_rref(s->dA[r],s->xA[r],0,s->dS0[r],s->a_pm[idx],s->a_pr[idx],s->a_ph[idx])){return 0;}
if(!p0a_build_rref(s->dE[r],s->xE[r],1,s->dS1[r],s->e_pm[idx],s->e_pr[idx],s->e_ph[idx])){return 0;}}u32 n_ve=0u,n_e13=0u;for(u32 ei=0u;ei<512u;ei++){if(dt_m(370,115,170)){return 0;}if(P0A_OPS+64ULL>CAP_P0A_OPS){return 0;}P0A_OPS+=64ULL;u32 ev[6]={E8_L2,E9_L2,s->adv[38],s->adv[39],s->adv[40],s->adv[41]};for(u32 k=0u;k<9u;k++){if((ei>>k)&1u){ev[2u+EF_W[k]]|=(1u<<EF_B[k]);}}int ok=1;for(u32 r=10u;ok&&r<14u;r++){if(!off_chk_diff(ev[r-8u],s->dE[r],s->xE[r],s->dS1[r],1)){ok=0;}}
for(u32 r=11u;ok&&r<15u;r++){if(off_dch(ev[r-9u],s->dE[r-1u],ev[r-10u],s->dE[r-2u],ev[r-11u],s->dE[r-3u])!=s->dCh[r]){ok=0;}}if(ok&&n_ve<64u){for(u32 j=0u;j<4u;j++){s->valid_E[n_ve][j]=ev[2u+j];}n_ve++;u32 e13=ev[5],fd=0u;for(u32 j=0u;j<n_e13;j++){if(s->e13_vals[j]==e13){fd=1u;break;}}if(!fd&&n_e13<8u){s->e13_vals[n_e13++]=e13;}}}if(dt_m(1140,30,600)){return 0;}u32 r2m=TAB10[17],r2v=p0a_derive_r2(TAB10,E8_L2,E9_L2),pm[32],eq_m[64];u8 pr[32],ph[32],eq_r[64];
u32 best_pairs=0u,best_tot=0u;int has_best=0;u32 best_c[14];for(u32 z=0u;z<14u;z++){best_c[z]=0u;}for(u32 ai=0u;ai<16u;ai++){if(dt_m(45,26,22)){return 0;}u32 av[2]={s->adv[42],s->adv[43]};for(u32 k=0u;k<4u;k++){if((ai>>k)&1u){av[AF_W[k]]|=(1u<<AF_B[k]);}}u32 a10=av[0],a11=av[1];if(off_dmaj(0u,s->xA[12],a11,0u,a10,0u)!=s->dMaj[13]){continue;}for(u32 i13=0u;i13<n13;i13++){if(dt_m(62200,10200,22200)){return 0;}u32 a13=s->A13_list[i13],a13p=a13+s->dA[13],ne=n_eq12;
for(u32 j=0u;j<ne;j++){eq_m[j]=s->eq12_m[j];eq_r[j]=s->eq12_r[j];}int br=0,ok=1;for(u32 b=0u;b<32u;b++){u32 b13=(a13>>b)&1u,b13p=(a13p>>b)&1u,b11=(a11>>b)&1u,dm=(s->dMaj[14]>>b)&1u;if((s->xA[12]>>b)&1u){int d=(int)((b13p|b11)-(b13&b11))-br;if((u32)(d&1)!=dm){ok=0;break;}br=(d<0);}else if(b13!=b13p){int deq=-br,dne=(int)b13p-(int)b13-br;eq_m[ne]=(1u<<b);if((u32)(deq&1)==dm){eq_r[ne++]=(u8)b11;br=(deq<0);}else{eq_r[ne++]=(u8)(b11^1u);br=(dne<0);}}else{int d=-br;if((u32)(d&1)!=dm){ok=0;break;}br=(d<0);}}
if(!ok||!p0a_rref(ne,eq_m,eq_r,pm,pr,ph)){continue;}if(dt_m(13700,10500,9600)){return 0;}u32 base12=0u,vec12[20],nf12=p0a_rref_basis(pm,pr,ph,&base12,vec12);u32 na12=(nf12<=18u)?(1u<<nf12):0u,a12=base12;if(P0A_OPS+64ULL*(u64)na12>CAP_P0A_OPS){return 0;}P0A_OPS+=64ULL*(u64)na12;for(u32 i12=0u;i12<na12;i12++){if(dt_m(45,2,12)){return 0;}if(i12!=0u){a12^=vec12[ctz32(i12)];}u32 t_a9=a13-off_S(a12,0)-maj32(a12,a11,a10);for(u32 j13=0u;j13<n_e13;j13++){if(dt_m(58,6,20)){return 0;}u32 e13=s->e13_vals[j13],a9=e13-t_a9;
if(!off_chk_diff(a9,s->dA[9],s->xA[9],s->dS0[9],0)||off_dmaj(a11,0u,a10,0u,a9,s->dA[9])!=s->dMaj[12]){continue;}for(u32 ie=0u;ie<n_ve;ie++){if(dt_m(6,1,4)){return 0;}if(s->valid_E[ie][3]!=e13){continue;}if(dt_m(80,10,20)){return 0;}u32 e10=s->valid_E[ie][0],e11=s->valid_E[ie][1],e12=s->valid_E[ie][2];u32 a8=off_prev_a(e12,a12,a11,a10,a9);if(!off_chk_diff(a8,s->dA[8],s->xA[8],s->dS0[8],0)||off_dmaj(a10,0u,a9,s->dA[9],a8,s->dA[8])!=s->dMaj[11]){continue;}if(dt_m(40,4,6)){return 0;}
u32 a7=off_prev_a(e11,a11,a10,a9,a8);if(off_dmaj(a9,s->dA[9],a8,s->dA[8],a7,0u)!=s->dMaj[10]){continue;}if(dt_m(28,0,4)){return 0;}u32 a6=off_prev_a(e10,a10,a9,a8,a7);if(((a7^a6)>>30)&1u){continue;}if(dt_m(2176100,602500,1754100)){return 0;}u32 a5=off_prev_a(E9_L2,a9,a8,a7,a6),a4=off_prev_a(E8_L2,a8,a7,a6,a5);u32 tot_f11=0u,pairs=p0a_score_hi19(s,a4,a5,a6,a7,E8_L2,E9_L2,e10,e11,r2m,r2v,&tot_f11);if(pairs==0u){continue;}if(dt_m(165,50,24)){return 0;}u32 w12=e12-a8-E8_L2-off_S(e11,1)-ch32(e11,e10,E9_L2)-K39_OFF[12];
u32 w13=e13-a9-E9_L2-off_S(e12,1)-ch32(e12,e11,e10)-K39_OFF[13];s->A[8]=a8;s->A[9]=a9;s->A[10]=a10;s->A[11]=a11;s->A[12]=a12;s->A[13]=a13;s->E[8]=E8_L2;s->E[9]=E9_L2;s->E[10]=e10;s->E[11]=e11;s->E[12]=e12;s->E[13]=e13;u32 n14=p0a_solve_step_w(s,14u);for(u32 i14=0u;i14<n14;i14++){if(dt_m(115,40,20)){return 0;}s->A[14]=s->as[0][i14];s->E[14]=s->es[0][i14];u32 n15=p0a_solve_step_w(s,15u);for(u32 i15=0u;i15<n15;i15++){if(dt_m(115,40,20)){return 0;}s->A[15]=s->as[1][i15];s->E[15]=s->es[1][i15];
u32 n16=p0a_solve_step_w(s,16u);for(u32 i16=0u;i16<n16;i16++){if(dt_m(50,16,10)){return 0;}s->A[16]=s->as[2][i16];s->E[16]=s->es[2][i16];u32 t1_17=s->E[13]+off_S(s->E[16],1)+ch32(s->E[16],s->E[15],s->E[14])+K39_OFF[17];u32 ba17=t1_17+off_S(s->A[16],0)+maj32(s->A[16],s->A[15],s->A[14]),be17=s->A[13]+t1_17;for(u32 i17=0u;i17<n17;i17++){if(dt_m(34,4,10)){return 0;}if(P0A_OPS+64ULL>CAP_P0A_OPS){return 0;}P0A_OPS+=64ULL;u32 e17=s->E17_list[i17],w17=e17-be17;
if((off_s(w17+0xc0000000u,1)-off_s(w17,1))!=(0u-0xffefe800u)){continue;}if(dt_m(14,6,4)){return 0;}u32 a17=ba17+w17;if(off_dch(e17,s->dE[17],s->E[16],s->dE[16],s->E[15],s->dE[15])!=s->dCh[18]){continue;}if(dt_m(15,5,4)){return 0;}if(off_dmaj(a17,0u,s->A[16],s->dA[16],s->A[15],s->dA[15])!=s->dMaj[18]){continue;}if(dt_m(72,102,82)){return 0;}u32 cand[14]={a4,a5,a6,a7,E8_L2,E9_L2,e10,e11,w12,w13,s->ws[0][i14],s->ws[1][i15],s->ws[2][i16],w17};
int better=!has_best||(pairs>best_pairs)||(pairs==best_pairs&&tot_f11>best_tot);if(!better&&pairs==best_pairs&&tot_f11==best_tot){for(u32 z=0u;z<14u;z++){if(cand[z]!=best_c[z]){better=(cand[z]<best_c[z]);break;}}}if(better){has_best=1;best_pairs=pairs;best_tot=tot_f11;for(u32 z=0u;z<14u;z++){best_c[z]=cand[z];}}}}}}}}}}}if(dt_m(32,12,11)){return 0;}if(!has_best){return 0;}u32 w9=0u,w10=0u,w11=0u;int ok9=0,ok10=0,ok11=0;
for(u32 t=0u;t<65536u;t++){if(dt_m(28,1,4)){return 0;}u32 tw9=t*0x9e3779b9u;if(f9_ok_off(tw9)){w9=tw9;ok9=1;break;}}if(!ok9){return 0;}u32 cw11=best_c[7]-best_c[3]-off_S(best_c[6],1)-ch32(best_c[6],best_c[5],best_c[4])-K39_OFF[11];u32 fm=0xe044c2abu,sub=0u;do{if(dt_m(42,0,14)){return 0;}u32 tw11=0x16a83440u|sub,e7=cw11-tw11;if((e7&r2m)==r2v&&off_f11(tw11)==1){w11=tw11;ok11=1;break;}sub=(sub-fm)&fm;}while(sub!=0u);if(!ok11){return 0;}u32 e7=cw11-w11;for(u32 t=0u;t<65536u;t++){if(dt_m(56,6,12)){return 0;}
u32 tw10=t*0x9e3779b9u;if(f10_ok(tw10)){u32 e6=best_c[6]-best_c[2]-off_S(best_c[5],1)-ch32(best_c[5],best_c[4],e7)-K39_OFF[10]-tw10;if((((e6^e7)>>30)&1u)==0u){w10=tw10;ok10=1;break;}}}if(!ok10){return 0;}u32 w9_11[3]={w9,w10,w11};if(dt_m(1775000,1800,264000)){return 0;}if(!p0a_verify_19(s,best_c,w9_11)){return 0;}if(dt_m(130,70,24)){return 0;}CORE_A4=best_c[0];CORE_A5=best_c[1];CORE_A6=best_c[2];CORE_A7=best_c[3];CORE_E8=best_c[4];CORE_E9=best_c[5];CORE_E10=best_c[6];CORE_E11=best_c[7];
CORE_W12=best_c[8];CORE_W13=best_c[9];CORE_W14=best_c[10];CORE_W15=best_c[11];CORE_G16=best_c[12];CORE_G17=best_c[13];s->w9_11[0]=w9;s->w9_11[1]=w10;s->w9_11[2]=w11;S1_W14=off_s(CORE_W14,1);S1_W15=off_s(CORE_W15,1);C_BASE=CORE_E9-CORE_A5-CORE_A5+off_S(CORE_A4,0)-off_S(CORE_E8,1)-K39_OFF[9];E7_BASE=CORE_A7-off_S(CORE_A6,0)-maj32(CORE_A6,CORE_A5,CORE_A4);C_E6_BASE=CORE_A6-off_S(CORE_A5,0);C_W11=CORE_E11-CORE_A7-off_S(CORE_E10,1)-ch32(CORE_E10,CORE_E9,CORE_E8)-K39_OFF[11];CA3_BASE=C_W11-E7_BASE;
R2_MASK_R=r2m;R2_VAL_R=r2v;return 1;}NOINLINE int phase_P0b_certify(u32 w9,u32 w10,u32 w11){if(dt_m(128,26,8)){return 0;}u32 c0=CORE_A4,c1=CORE_A5,c2=CORE_A6,c3=CORE_A7,c4=CORE_E8,c5=CORE_E9,c6=CORE_E10,c7=CORE_E11;u32 c8=CORE_W12,c9=CORE_W13,c10=CORE_W14,c11=CORE_W15,c12=CORE_G16,c13=CORE_G17;u32 e11=c7-c3-S1(c6)-ch32(c6,c5,c4)-0x550c7dc3u-w11;u32 e10=c6-c2-S1(c5)-ch32(c5,c4,e11)-0x243185beu-w10;u32 e9=c5-c1-S1(c4)-ch32(c4,e11,e10)-0x12835b01u-w9;u32 e8_base=c4-c0-S1(e11)-ch32(e11,e10,e9)-0xd807aa98u;
u32 m1_base=c13-s1(c11)-w10,m0_base=c12-s1(c10)-w9,w9y=w9+0xf7801000u;u64 ae0_0=pk2(c3,c2),ae0_1=pk2(c1,c0),ae0_2=pk2(e11,e10);u64 m8_1=pk2(w10,w11),m8_2=pk2(c8,c9),m8_3=pk2(c10,c11);u64 my_1=pk2(w10+0xc0000000u,w11+0x0601dcd4u),my_2=pk2(c8+0xffefe800u,c9);u256_t kq0=P0B_KQ0;u64 tl=0ULL,th=0ULL,hl=0ULL,hh=0ULL;while(th<P0B_LIM_T.w1){u256_t r;independent_uniform_random256(&r);tl+=1ULL;th+=(u64)(tl==0ULL);u32 w8=(u32)r.w0;if(!f8_ok(w8)){continue;}
u64 hs=hl+2ULL,hc=(u64)(hs<hl);if((hh+hc)>P0B_LIM_H.w1||((hh+hc)==P0B_LIM_H.w1&&hs!=0ULL)){break;}u32 m2=(u32)(r.w3>>32),m3=(u32)r.w1,m4=(u32)(r.w1>>32),m5=(u32)r.w2,m6=(u32)(r.w2>>32),m7=(u32)r.w3;u32 m1=m1_base-s0(m2),m0=m0_base-s0(m1),e8=e8_base-w8;P0B_AE_IN=u256_mk4(ae0_0,ae0_1,ae0_2,pk2(e9,e8));P0B_KQ_IN=kq0;P0B_MQ_IN=u256_mk4(pk2(m7,m6),pk2(m5,m4),pk2(m3,m2),pk2(m1,m0));p0b_bwd8_reg();u256_t cvw=P0B_CV_OUT;u256_t m07=u256_mk4(pk2(m0,m1),pk2(m2,m3),pk2(m4,m5),pk2(m6,m7));
u256_t mx8=u256_mk4(pk2(w8,w9),m8_1,m8_2,m8_3);u256_t my8=u256_mk4(pk2(w8+0x40000000u,w9y),my_1,my_2,m8_3);P0B_M07_IN=m07;P0B_MX8_IN=mx8;compress39_reg();u256_t dx=P0B_H_OUT;P0B_MX8_IN=my8;compress39_reg();u256_t dy=P0B_H_OUT;hl=hs;hh+=hc;if(!u256_nz(u256_xor(dx,dy))){if(dt_m(0,12,4)){return 0;}OUTBUF_0=cvw;OUTBUF_1=m07;OUTBUF_2=mx8;return 1;}}return 0;}NOINLINE int p1_eval_e7(u32 e7,u32 s1e9,u32*a3o,u32*c6o,u32*kapo){if(dt_m(32,1,12)){return 0;}int tr=off_f11(C_W11-e7);if(tr>0){
if(dt_m(20,12,4)){return 0;}u32 a3=e7-E7_BASE,c6=C_E6_BASE-maj32(CORE_A5,CORE_A4,a3);*a3o=a3;*c6o=c6;*kapo=CORE_E10-CORE_A6-c6-s1e9-ch32(CORE_E9,CORE_E8,e7)-K39_OFF[10];}return tr;}NOINLINE u64 p2_dp33(u32 a4,u32 a3,u32 c6,u32 e8,u32 e7,u32 fib,u64 dp[33][4]){if(dt_m(3,5,4)){return 0;}u32 e7b30=(e7>>30)&1u;dp[32][0]=dp[32][1]=dp[32][2]=dp[32][3]=1ULL;for(int b=31;b>=0;b--){if(dt_m(16,0,4)){return 0;}int ba4=(a4>>b)&1,ba3=(a3>>b)&1,bc6=(c6>>b)&1,be8=(e8>>b)&1,be7=(e7>>b)&1,bf=(fib>>b)&1,m0=ba4&ba3,m1=ba4|ba3;
for(int ce=0;ce<2;ce++){if(dt_m(2,0,4)){return 0;}for(int br=0;br<2;br++){if(dt_m(6,1,4)){return 0;}u64 t=0ULL;for(int v=0;v<2;v++){if(dt_m(24,2,8)){return 0;}int s6=v+bc6+ce;if(b==30&&(s6&1)!=(int)e7b30){continue;}int d=(v?m1:m0)-(be8?be7:(s6&1))-br;if((d&1)==bf){t+=dp[b+1][((s6>>1)<<1)|(d<0)];}}dp[b][(ce<<1)|br]=t;}}}return dp[0][0];}NOINLINE void p12_fib_probe(p12_scratch_t*scr,u32 a4,u32 a3,u32 e8,u32 e7,u32 c6,u32 wm,u32 n_t,u32*best_w,u32*best_f){if(dt_m(3,0,4)){return;}u32 e7b30=(e7>>30)&1u;
for(u32 t=0u;t<n_t;t++){if(dt_m(9,0,4)){return;}u32 a2=t*0x9e3779b9u,e6=a2+c6;if(((e6>>30)&1u)!=e7b30){continue;}if(dt_m(19,0,4)){return;}u32 f0=(maj32(a4,a3,a2)-ch32(e8,e7,e6))&0x3fffffffu;if((f0&0x1fu)!=0x14u){continue;}u32 hs=(f0*2654435761u)>>19;for(u32 p=0u;p<8192u;p++){if(dt_m(5,2,4)){return;}u32 sl=(hs+p)&8191u;if(scr->fib_key[sl]==0xffffffffu){if(dt_m(1,5,4)){return;}scr->fib_key[sl]=f0;scr->fib_wt[sl]=wm;if(wm>*best_w){*best_w=wm;*best_f=f0;}break;}
if(scr->fib_key[sl]==f0){if(dt_m(2,7,4)){return;}scr->fib_wt[sl]+=wm;if(scr->fib_wt[sl]>*best_w){*best_w=scr->fib_wt[sl];*best_f=f0;}break;}}}}
#define CK4(I,C,B) case I:K4_C##C##_B##B##_A0=a2b[0];K4_C##C##_B##B##_A1=a2b[1];K4_C##C##_B##B##_A2=a2b[2];K4_C##C##_B##B##_A3=a2b[3];K4_C##C##_B##B##_A4=a2b[4];K4_C##C##_B##B##_A5=a2b[5];K4_C##C##_B##B##_A6=a2b[6];K4_C##C##_B##B##_A7=a2b[7];K4_C##C##_B##B##_A8=a2b[8];K4_C##C##_B##B##_A9=a2b[9];K4_C##C##_B##B##_A10=a2b[10];K4_C##C##_B##B##_D1=Db[1];K4_C##C##_B##B##_D2=Db[2];K4_C##C##_B##B##_D3=Db[3];K4_C##C##_B##B##_D4=Db[4];K4_C##C##_B##B##_D5=Db[5];K4_C##C##_B##B##_D6=Db[6];K4_C##C##_B##B##_D7=Db[7];K4_C##C##_B##B##_D8=Db[8];K4_C##C##_B##B##_D9=Db[9];K4_C##C##_B##B##_D10=Db[10];K4_C##C##_B##B##_D11=Db[11];break;
static void p2_commit_k4_blk(u32 idx,const u256_t a2b[11],const u256_t Db[12]){if(dt_m(13,176,14)){return;}switch(idx){CK4(0,0,0)CK4(1,0,1)CK4(2,0,2)CK4(3,0,3)CK4(4,1,0)CK4(5,1,1)CK4(6,1,2)CK4(7,1,3)CK4(8,2,0)CK4(9,2,1)CK4(10,2,2)CK4(11,2,3)default:break;}}
#undef CK4
NOINLINE void phase_P1_P2_build_k4(void){if(dt_m(49426,50204,98828)){return;}p12_scratch_t*scr=&OFF_SCRATCH.p12;u32 a4=CORE_A4,a5=CORE_A5,e8=CORE_E8,e7b=E7_BASE,c6b=C_E6_BASE,s1e9=off_S(CORE_E9,1);for(u32 i=0u;i<256u;i++){scr->sc[i]=0u;scr->span_kap[i]=0u;scr->span_tier[i]=0u;scr->k11_rank[i]=0u;}u32 fm=~R2_MASK_R,sub=0u,nhi=0u,nk11=0u,a3,c6,kap;do{if(dt_m(53,15,21)){return;}if(p1_eval_e7(R2_VAL_R|sub,s1e9,&a3,&c6,&kap)>0){if(dt_m(9,5,5)){return;}u32 hi19=(kap>>11)&0x7ffffu,k=0u;
while(k<nhi&&scr->hi_v[k]!=hi19){if(dt_m(3,1,4)){return;}k++;}if(k==nhi&&nhi<64u){scr->hi_v[nhi]=hi19;scr->hi_c[nhi]=0u;nhi++;}if(k<nhi){scr->hi_c[k]++;}}sub=(sub-fm)&fm;}while(sub!=0u);u32 best_pair_w=0u;HI19_0_R=0u;HI19_1_R=0u;for(u32 i=0u;i<nhi;i++){if(dt_m(8,2,6)){return;}u32 h0=scr->hi_v[i];if(!((h0>>3)&1u)||scr->hi_c[i]!=1024u){continue;}u32 h1=h0^8u,has1=0u;for(u32 j=0u;j<nhi;j++){if(dt_m(4,2,4)){return;}if(scr->hi_v[j]==h1&&scr->hi_c[j]==1024u){has1=1u;break;}}
if(!has1){continue;}if(dt_m(8194,16386,16386)){return;}for(u32 k=0u;k<8192u;k++){scr->fib_key[k]=0xffffffffu;scr->fib_wt[k]=0u;}u32 mw=0u,mf=0u,nseen=0u;sub=0u;do{if(dt_m(60,15,24)){return;}u32 e7=R2_VAL_R|sub;int tr=p1_eval_e7(e7,s1e9,&a3,&c6,&kap);if(tr>0){u32 hi19=(kap>>11)&0x7ffffu;if((hi19==h0||hi19==h1)&&((nseen++&7u)==0u)){if(dt_m(8975,2563,3084)){return;}p12_fib_probe(scr,a4,a3,e8,e7,c6,(tr==1)?2u:1u,256u,&mw,&mf);if(dt_dead()){return;}}}sub=(sub-fm)&fm;}while(sub!=0u);
if(mw>best_pair_w){best_pair_w=mw;HI19_0_R=h0;HI19_1_R=h1;}}sub=0u;do{if(dt_m(57,17,23)){return;}u32 e7=R2_VAL_R|sub;int tier=p1_eval_e7(e7,s1e9,&a3,&c6,&kap);if(tier>0){u32 hi19=(kap>>11)&0x7ffffu;if(hi19==HI19_0_R||hi19==HI19_1_R){if(dt_m(42,9,7)){return;}u32 si=kap_to_t2_idx_off(kap),k11=kap&0x7ffu,kr=0u;while(kr<nk11&&scr->k11_vals[kr]!=k11){if(dt_m(3,1,4)){return;}kr++;}if(kr==nk11&&nk11<24u){scr->k11_vals[nk11++]=k11;}scr->span_kap[si]=kap;scr->span_tier[si]=(u8)tier;scr->k11_rank[si]=(u8)kr;
if(scr->sc[si]<16u){scr->tmp[si][scr->sc[si]++]=((u64)e7<<32)|(u64)a3;}}}sub=(sub-fm)&fm;}while(sub!=0u);if(dt_m(8193,16384,16385)){return;}for(u32 i=0u;i<8192u;i++){scr->fib_key[i]=0xffffffffu;scr->fib_wt[i]=0u;}u32 best_mode=0u,best_mw=0u;if(dt_m(1025,512,1025)){return;}for(u32 si=0u;si<256u;si++){u32 c=scr->sc[si],wm=(scr->span_tier[si]==1u)?2u:1u;for(u32 q=0u;q<c;q++){if(dt_m(2263,644,778)){return;}a3=(u32)scr->tmp[si][q];u32 e7=a3+e7b;c6=c6b-maj32(a5,a4,a3);
p12_fib_probe(scr,a4,a3,e8,e7,c6,wm,64u,&best_mw,&best_mode);if(dt_dead()){return;}}}for(u32 k=0u;k<135u;k++){if(dt_m(1289,515,1283)){return;}u32 fib0=(best_mode+(k-67u)*32u)&0x3fffffffu;u64 wtot=0ULL;for(u32 si=0u;si<256u;si++){u32 c=scr->sc[si];if(c==0u){continue;}u64 wm=(scr->span_tier[si]==1u)?2ULL:1ULL;for(u32 q=0u;q<c;q++){if(dt_m(13617,785,4963)){return;}a3=(u32)scr->tmp[si][q];u32 e7=a3+e7b;c6=c6b-maj32(a5,a4,a3);
wtot+=(p2_dp33(a4,a3,c6,e8,e7,fib0,scr->dp)+p2_dp33(a4,a3,c6,e8,e7,fib0|0xc0000000u,scr->dp))*wm;}}scr->f135[k]=fib0;scr->w135[k]=wtot;scr->ord[k]=k;}for(u32 i=1u;i<135u;i++){if(dt_m(8,10,6)){return;}u32 ki=scr->ord[i],j=i;u64 kw=scr->w135[ki];while(j>0u&&(scr->w135[scr->ord[j-1u]]<kw||(scr->w135[scr->ord[j-1u]]==kw&&scr->f135[scr->ord[j-1u]]>scr->f135[ki]))){if(dt_m(9,9,5)){return;}scr->ord[j]=scr->ord[j-1u];j--;}scr->ord[j]=ki;}u32 top3[3]={scr->f135[scr->ord[0]],scr->f135[scr->ord[1]],scr->f135[scr->ord[2]]};
F0_0_R=top3[0];F0_1_R=top3[1];F0_2_R=top3[2];for(u32 i=0u;i<24u*2048u;i++){scr->pkw[i]=0u;}K4_C2_B3_VMASK=u256_zero();for(u32 ci=0u;ci<3u;ci++){if(dt_m(1541,1025,1286)){return;}u32 fib0=top3[ci],np=0u;for(u32 si=0u;si<256u;si++){u32 c=scr->sc[si];if(c==0u){continue;}u32 k11=scr->span_kap[si]&0x7ffu,kr=scr->k11_rank[si];u64 wm=(scr->span_tier[si]==1u)?2ULL:1ULL;for(u32 q=0u;q<c;q++){if(dt_m(11,1,4)){return;}a3=(u32)scr->tmp[si][q];u32 e7=a3+e7b;c6=c6b-maj32(a5,a4,a3);
for(u32 fi=0u;fi<2u;fi++){if(dt_m(6804,392,2484)){return;}u32 fib=fib0|(fi?0xc0000000u:0u);if(p2_dp33(a4,a3,c6,e8,e7,fib,scr->dp)==0ULL){continue;}if(dt_m(172043,43013,45067)){return;}u8(*cf)[4]=scr->fwd,(*nf)[4]=scr->nfwd;for(int i=0;i<4;i++){cf[0][i]=0u;}cf[0][0]=1u;for(int b=0;b<11;b++){if(dt_m(19,0,4)){return;}int lim=1<<b;for(int a2=0;a2<lim*2;a2++){if(dt_m(15,4,11)){return;}for(int st=0;st<4;st++){nf[a2][st]=0u;}}
int ba4=(a4>>b)&1,ba3=(a3>>b)&1,bc6=(c6>>b)&1,be8=(e8>>b)&1,be7=(e7>>b)&1,bf=(fib>>b)&1,m0=ba4&ba3,m1=ba4|ba3;for(int a2=0;a2<lim;a2++){if(dt_m(2,0,4)){return;}for(int st=0;st<4;st++){if(dt_m(4,1,4)){return;}u32 cvv=cf[a2][st];if(cvv==0u){continue;}if(dt_m(43,4,11)){return;}for(int v=0;v<2;v++){int s6=v+bc6+(st>>1),d=(v?m1:m0)-(be8?be7:(s6&1))-(st&1);if((d&1)==bf){nf[a2|(v<<b)][((s6>>1)<<1)|(d<0)]+=cvv;}}}}u8(*swp)[4]=cf;cf=nf;nf=swp;}for(u32 a2=0u;a2<2048u;a2++){
u64 addv=0ULL;for(int st=0;st<4;st++){if(cf[a2][st]&&scr->dp[11][st]){addv+=(u64)cf[a2][st]*scr->dp[11][st]*wm;}}if(addv!=0ULL){u32 idx=(kr<<11)|a2,pk=(k11<<11)|a2;if(scr->pkw[idx]==0u&&np<4096u){scr->pkl[np].pk=pk;scr->pkl[np].pad=idx;np++;}scr->pkw[idx]+=(u32)addv;}}}}}for(u32 i=0u;i<np;i++){if(dt_m(3,5,4)){return;}scr->pkl[i].w=(u64)scr->pkw[scr->pkl[i].pad];scr->pkw[scr->pkl[i].pad]=0u;}
for(u32 i=1u;i<np;i++){if(dt_m(8,9,6)){return;}pkw_t key=scr->pkl[i];u32 j=i;while(j>0u&&(scr->pkl[j-1u].w<key.w||(scr->pkl[j-1u].w==key.w&&scr->pkl[j-1u].pk>key.pk))){if(dt_m(11,9,5)){return;}scr->pkl[j]=scr->pkl[j-1u];j--;}scr->pkl[j]=key;}for(u32 bi=0u;bi<4u;bi++){if(dt_m(68918,12303,42613)){return;}u32 st=bi*256u,en=(st+256u<np)?(st+256u):np;u256_t a2b[11],Db[12];for(u32 b=0u;b<11u;b++){a2b[b]=u256_zero();}for(u32 b=0u;b<12u;b++){Db[b]=u256_zero();}for(u32 ln=0u;ln<256u;ln++){u32 src=(st+ln<en)?(st+ln):st;
u32 pk=scr->pkl[src].pk,a2=pk&0x7ffu,k11=pk>>11,nk=(~k11)&0x7ffu,D=a2+nk+1u;for(u32 b=0u;b<11u;b++){if((a2>>b)&1u){off_u256_setbit(&a2b[b],ln);}}for(u32 b=1u;b<12u;b++){if((D>>b)&1u){off_u256_setbit(&Db[b],ln);}}if(ci==2u&&bi==3u&&st+ln<en){off_u256_setbit(&K4_C2_B3_VMASK,ln);}}p2_commit_k4_blk(ci*4u+bi,a2b,Db);if(dt_dead()){return;}}}}static const u256_t VZ_C={.v={0ULL,0ULL,0ULL,0ULL}},VO_C={.v={~0ULL,~0ULL,~0ULL,~0ULL}};
#define VZ VZ_C.v
#define VO VO_C.v
ALWAYS_INLINE u256_v vn(u256_v a){return ~a;}ALWAYS_INLINE u256_v vx(u256_v a,u256_v b){return a^b;}ALWAYS_INLINE u256_v vxn(u256_v a,u256_v b){return ~(a^b);}ALWAYS_INLINE u256_v va(u256_v a,u256_v b){return a&b;}ALWAYS_INLINE u256_v vo(u256_v a,u256_v b){return a|b;}ALWAYS_INLINE u256_v vd(u256_v a,u256_v b){return ~((~a)&(~b));}
static volatile u256_v V_FA_A,V_FA_P,V_CT0,V_CT1,V0,V1,V2,V3,V4,V5,V6,V7,V8,V9,V10,qU2,qU3,qV0,qV1,qV2,qV3,qW0,qW1,qW2,qW3,qX0,qX1,qX2,qX3,qY0,qY1,qY2,qY3,qZ0,qZ1,qZ2,qZ3,qa0,qa1,qa2,qa3,qb0,qb1,qb2,qb3,qc0,qc1,qc2,qc3,qd0,qd1,qd2,qd3,qe0,qe1,qe2,qe3,qf0,qf1,qf2,qf3,qg0,qg1,qg2,qg3,qh0,qh1,qh2,qh3,qi0,qi1,qi2,qi3,qj0,qj1,qj2,qj3,qk0,qk1,qk2,qk3,ql0,ql1,ql2,ql3,qm0,qm1,qm2,qm3,qn0,qn1,qn2,qn3,qo0,qo1,qo2,qo3,qp0,qp1,qp2,qp3,qt0,qt1,qt2,qt3,qu0,qu1,qu2,qu3,qx0,qx1,qx2,qx3,r00,r01,r02,r03,r10,r11,r12,r13,r20,r21,r22,r23;
static volatile u256_v V11,V12,V13,V14,V15,V16,V17,V18,V19,V20,V21,V22,V23,V24,V25,V26,V27,V28,V29,V30,V31,V32,V33,V34,V35,V36,V37,V38,V39,V40,V41,V42,V43,V44,V45,V46,V47,V48,V49,V50,V51,V52,V53,V54,V55,V56,V57,V58,V59,V60,V61,V62,V63,V64,V65,V66,V67,V68,V69,V70,V71,V72,V73,V74,V75,V76,V77,V78,V79,V80,V81,V82,V83,V84,V85,V86,V87,V88,V89,V90,V91,V92,V93,V94,V95,V96,V97,V98,V99,V100,V101,V102,V103,V104,V105,V106,V107,V108,V109,V110,V111,V112,V113,V114,V115,V116,V117,V118,V119,V120,V121,V122,V123,V124,V125,V126,V127,V128;
static u32 E2_C,E2_H,E2_M0,E2_M1,E2_T0,E2_T1,E2_M15,E2_M16,E2_M17;
static volatile u1 B0,B1,B2,B3,B4,B5,B6,B7,B8,B9,B10,B11,B12,B13,B14,B15,B16,B17,B18,B19,B20,B21,B22,B23,B24,B25,B26,B27,B28,B29,B30,B31,B32,B33,B34,B35,B36,B37,B38,B39,B40,B41,B42,B43,B44,B45,B46,B47,B48,B49,B50,B51,B52,B53,B54,B55,B56,B57,B58,B59,B60,B61,B62,B63,B64,B65,B66,B67,B68,B69,B70,B71,B72,B73,B74,B75,B76,B77,B78,B79,B80,SRY_B0,SRY_B1,SRY_B2,SRY_B3,SRY_B4,SRY_B5,SRY_B6,SRY_B7,SRY_B8,SRY_B9,SRY_B10,SRY_B11,SRY_B12,SRY_B13,SRY_B14,SRY_B15,SRY_B16,SRY_B17,SRY_B18,SRY_B19,SRY_B20,SRY_B21,SRY_B22,SRY_B23,SRY_B24,SRY_B25,SRY_B26,SRY_B27,SRY_B28,SRY_B29,SRY_B30,SRY_B31,SRY_B32,SRY_B33,SRY_B34,Y0,Y1,Y2,Y3,Y4,Y5,Y6,Y7,Y8,Y9,Y10,Y11,Y12,Y13,Y14,Y15,Y16,Y17,Y18,Y19,Y20,Y21,Y22,Y23,Y24;
static u256_t C39_CV_IN0,C39_CV_IN1,C39_CV_OUT,C39_VER_CVW,C39_VER_M07,C39_VER_M815,C39_VER_OUT,S2S_HMASK,TV_CVW,TV_M07,TV_MX8,TV_MY8,TV_DX,TV_DY,HTC_M0,HTC_M1,HTC_M2,HTC_M3;static volatile u32 C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15;static volatile u64 S1_BM0,S1_BM1,S1_BM2,S1_BM3;static volatile u32 S1_C9A,S1_NC01,S1_CX0CA1,S1_C45_ARG,S1_W,S0_REM,S0_CW0,S0_C01,S0_CA1,S0_C45,DL_F0,S0_G16_W14,S0_G17_W15;
static volatile u32 TV_A0,TV_A1,TV_A2,TV_A3,TV_CV0,TV_CV1,TV_CV2,TV_CV3,TV_CV4,TV_CV5,TV_CV6,TV_CV7;static volatile u32 TV_E0,TV_E1,TV_E2,TV_E3,TV_E4,TV_E5,TV_E6,TV_E7,TV_M0,TV_M1,TV_M2,TV_M3,TV_M4,TV_M5,TV_M6,TV_M7,TV_M8,TV_M9,TV_M10,TV_M11;static volatile u8 PK_Y0,PK_Y1,PK_Y2,PK_Y3;static volatile u16 PK_H0,PK_H1;
#define PACK8_SEQ(DST,B0,B1,B2,B3,B4,B5,B6,B7) do{\
DST=(u8)(B0);DST=or8(DST,(u8)((u8)(B1)<<1u));DST=or8(DST,(u8)((u8)(B2)<<2u));DST=or8(DST,(u8)((u8)(B3)<<3u));\
DST=or8(DST,(u8)((u8)(B4)<<4u));DST=or8(DST,(u8)((u8)(B5)<<5u));DST=or8(DST,(u8)((u8)(B6)<<6u));DST=or8(DST,(u8)((u8)(B7)<<7u));\
}while(0)
static volatile u32 S3_Y,S3_CN2CW2,S3_S0Y,S3_A2E6,S3_CW2,S3_CN2,S3_FIB,S3_A0S,S3_A1,S3_A2,S3_KP,S3_B1,S3_B2,S3_B5,S3_B7,S3_B9,S3_B14,S3_W7B,S3_W9B,S3_WBASE,S3_TV,S3_W11,S3_A3,S3_E7,S3_E6,S3_E4,S3_E5,S3_W8,S3_W1M,S3_WTM,S3_W18;static volatile u32 S2S_HI19,S2S_CW2,S2S_CN2,S2S_FIB,S2S_A0S,S2S_A1,HTC_F0,HTC_U,HTC_A0S,HTC_E0S,HTC_S0A,HTC_MJA,HTC_S1E,HTC_CHE,HTC_XV,HTC_X32,HTC_DF32,HTC_A1,HTC_E1,HTC_FIB,HTC_CW2,HTC_CN2,HTC_C2H,HTC_R0_0,HTC_R0_1,HTC_DL_0,HTC_DL_1;
static volatile u32 S2P_CW2,S2P_CN2,EV2_R7,EV2_R0_0,EV2_R0_1,EV2_DL_0,S15_F0,RU4_C0,RU4_C1;static volatile u32 S1P_CV5,S1P_C0X1,S1P_C0A1,S1P_C4X5,S1P_CE0,S1P_C9,S1P_CX0,EV2S_o,EV2S_r12iv,EV2S_r13iv,EV2S_SC,SRY_K11,SRY_R,SRY_OUT;static volatile int S0_RC,S1_RC,FL_RC,DL_RC,S2S_RC,HTC_RC,S3_TR,S3_RC;static volatile u64 DL_ANY,DL_Y0,DL_Y1,DL_Y2,DL_Y3,DL_Y4,DL_Y5,DL_Y6,DL_Y7,DL_Y8,DL_Y9,DL_Y10,DL_Y11,DL_Y12,DL_Y13,DL_Y14,DL_Y15,DL_Y16,DL_Y17,DL_Y18,DL_Y19,DL_Y20,DL_Y21,DL_Y22,DL_Y23,DL_Y24;
static volatile u64 DL_M0,DL_M1,DL_M2,DL_M3,DL_M4,DL_M5,DL_M6,DL_M7,DL_M8,DL_M9,DL_M10,DL_M11,DL_M12,DL_M13,DL_M14,DL_M15;static volatile u64 DL_A0,DL_A1,DL_A2,DL_A3,DL_A4,DL_A5,DL_A6,DL_A7,DL_A8,DL_A9,DL_A10,DL_C0,DL_C1,DL_C2,S2S_HM;
static volatile u16 S2S_NQ,DL_U4M,DL_A0IDX,S2S_HQ,S2S_L4,S2S_A2LO,S2S_DLO,S0_SH,SRY_NK,SRY_ULO,SRY_ZF,SRY_ZLO,S2S_QA0,S2S_QA1,S2S_QA2,S2S_QA3,S2S_QA4,S2S_QA5,S2S_QA6,S2S_QA7,S2S_QA8,S2S_QA9,S2S_QA10,S2S_QD1,S2S_QD2,S2S_QD3,S2S_QD4,S2S_QD5,S2S_QD6,S2S_QD7,S2S_QD8,S2S_QD9,S2S_QD10,S2S_QD11;
static volatile u8 S2S_L8M,S2S_BA0,S2S_BA1,S2S_BA2,S2S_BA3,S2S_BA4,S2S_BA5,S2S_BA6,S2S_BA7,S2S_BA8,S2S_BA9,S2S_BA10,S2S_BD1,S2S_BD2,S2S_BD3,S2S_BD4,S2S_BD5,S2S_BD6,S2S_BD7,S2S_BD8,S2S_BD9,S2S_BD10,S2S_BD11,S1P_S9S,S1P_LO7,S1P_HI5,S1_C9LO6,S1_CE0LO6,S1_EF,S1_A0L0,S1_A0L1,S1_A0L2,S1_A0L3,S1_A0L4,S1_A0L5,S1_A0L6,S1_A0L7;static volatile u8 S1_E0L0,S1_E0L1,S1_E0L2,S1_E0L3,S1_E0L4,S1_E0L5,S1_E0L6,S1_E0L7,S1_X5,S1_A5,S1_45,S1_V5,S1_K20,S1_SL2,S1_BI,S0_A9B,S1_TSC0,S1_TSC1,S1_TSC2,S1_TSC3;
static volatile u8 S3_W1_LO,S3_W1_HI,S3_W1_END,S3_W1I,S3_TI,S3_I18,S3_T0B,S3_T1B,S3_I22,DL_I,DL_U4,HTC_CVTAG,HTC_CAT4,HTC_C2_1,S2S_CVTAG,S3_CVTAG,TV_TR,TV_CVTAG,EV2_CAT,EV2S_u14;
static volatile u1 BP_SL0,BP_SL1,BP_SL2,S1P_SLW,S1P_P9,S1P_A9E,S1P_P18,S1P_PG,S1_C9B6,S1_CE0B6,S1_TC0,S1_TE0,S1_TC1,S1_TE1,S1_TC2,S1_TE2,S1_TC3,S1_TE3,S1_TC4,S1_TE4,S1_TC5,S1_TE5,S1_TC6,S1_TE6,S1_TC7,S1_TE7,S1_HI,RU4_T0,RU4_T1,S1_LASTCV,S1_BI0,S1_BI1,S1_BI2,RU4_OK0,RU4_OK1,HTC_WHICH,TV_HIT,EV2_ISHI,S2S_U14,SRY_C11,S2S_L4B0,S2S_L4B1,S2S_L4B2,S2S_L4B3;ALWAYS_INLINE u256_t compress39_online_body(u256_t cvw,u256_t m07,u256_t m815){u32 a=(u32)cvw.w0,b=(u32)(cvw.w0>>32),c=(u32)cvw.w1,d=(u32)(cvw.w1>>32);
u32 e=(u32)cvw.w2,f=(u32)(cvw.w2>>32),g=(u32)cvw.w3,h=(u32)(cvw.w3>>32);C39_W0=(u32)m07.w0;C39_W1=(u32)(m07.w0>>32);C39_W2=(u32)m07.w1;C39_W3=(u32)(m07.w1>>32);C39_W4=(u32)m07.w2;C39_W5=(u32)(m07.w2>>32);C39_W6=(u32)m07.w3;C39_W7=(u32)(m07.w3>>32);C39_W8=(u32)m815.w0;C39_W9=(u32)(m815.w0>>32);C39_W10=(u32)m815.w1;C39_W11=(u32)(m815.w1>>32);C39_W12=(u32)m815.w2;C39_W13=(u32)(m815.w2>>32);C39_W14=(u32)m815.w3;C39_W15=(u32)(m815.w3>>32);
C39_STEP(0x428a2f98u,C39_W0);C39_STEP(0x71374491u,C39_W1);C39_STEP(0xb5c0fbcfu,C39_W2);C39_STEP(0xe9b5dba5u,C39_W3);C39_STEP(0x3956c25bu,C39_W4);C39_STEP(0x59f111f1u,C39_W5);C39_STEP(0x923f82a4u,C39_W6);C39_STEP(0xab1c5ed5u,C39_W7);C39_STEP(0xd807aa98u,C39_W8);C39_STEP(0x12835b01u,C39_W9);C39_STEP(0x243185beu,C39_W10);C39_STEP(0x550c7dc3u,C39_W11);C39_STEP(0x72be5d74u,C39_W12);C39_STEP(0x80deb1feu,C39_W13);C39_STEP(0x9bdc06a7u,C39_W14);C39_STEP(0xc19bf174u,C39_W15);
C39_STEP(0xe49b69c1u,C39_ADV(C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15));C39_STEP(0xefbe4786u,C39_ADV(C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0));C39_STEP(0x0fc19dc6u,C39_ADV(C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1));
C39_STEP(0x240ca1ccu,C39_ADV(C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2));C39_STEP(0x2de92c6fu,C39_ADV(C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3));C39_STEP(0x4a7484aau,C39_ADV(C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4));
C39_STEP(0x5cb0a9dcu,C39_ADV(C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5));C39_STEP(0x76f988dau,C39_ADV(C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6));C39_STEP(0x983e5152u,C39_ADV(C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7));
C39_STEP(0xa831c66du,C39_ADV(C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8));C39_STEP(0xb00327c8u,C39_ADV(C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9));C39_STEP(0xbf597fc7u,C39_ADV(C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10));
C39_STEP(0xc6e00bf3u,C39_ADV(C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11));C39_STEP(0xd5a79147u,C39_ADV(C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12));C39_STEP(0x06ca6351u,C39_ADV(C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13));
C39_STEP(0x14292967u,C39_ADV(C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14));C39_STEP(0x27b70a85u,C39_ADV(C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15));C39_STEP(0x2e1b2138u,C39_ADV(C39_W1,C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0));
C39_STEP(0x4d2c6dfcu,C39_ADV(C39_W2,C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1));C39_STEP(0x53380d13u,C39_ADV(C39_W3,C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2));C39_STEP(0x650a7354u,C39_ADV(C39_W4,C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3));
C39_STEP(0x766a0abbu,C39_ADV(C39_W5,C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4));C39_STEP(0x81c2c92eu,C39_ADV(C39_W6,C39_W7,C39_W8,C39_W9,C39_W10,C39_W11,C39_W12,C39_W13,C39_W14,C39_W15,C39_W0,C39_W1,C39_W2,C39_W3,C39_W4,C39_W5));return u256_mk4(pk2((u32)cvw.w0+a,(u32)(cvw.w0>>32)+b),pk2((u32)cvw.w1+c,(u32)(cvw.w1>>32)+d),pk2((u32)cvw.w2+e,(u32)(cvw.w2>>32)+f),pk2((u32)cvw.w3+g,(u32)(cvw.w3>>32)+h));}
ALWAYS_INLINE void compress39_cv_reg(void){C39_CV_OUT=compress39_online_body(IV_256,C39_CV_IN0,C39_CV_IN1);}NOINLINE void compress39_ver_reg(void){C39_VER_OUT=compress39_online_body(C39_VER_CVW,C39_VER_M07,C39_VER_M815);}ALWAYS_INLINE u256_v s1_epil_1blk(u8 a0_lo,u8 T_sc,u256_v ab3,u256_v s1e3,u256_v x4,u256_v q01,u256_v e2,u256_v e3_0,u256_v e3_1){u256_v q,e3,c4,eq4;if((a0_lo>>4)&1u){q=va(q01,vn(e2));e3=e3_1;}else{q=va(q01,e2);e3=e3_0;}
if((a0_lo>>5)&1u){if((T_sc>>3)&1u){q=va(q,vn(e3));c4=va(vn(ab3),s1e3);}else{q=va(q,e3);c4=vd(vn(ab3),s1e3);}}else{if((T_sc>>3)&1u){q=va(q,e3);c4=va(ab3,s1e3);}else{q=va(q,vn(e3));c4=vd(ab3,s1e3);}}if((T_sc>>4)&1u){eq4=vx(x4,c4);}else{eq4=vxn(x4,c4);}return va(q,eq4);}NOINLINE void s1_v5_8blk(void){u256_v R4,R5,R6;S1_C9LO6=(u8)(S1P_C9&0x3fu);S1_CE0LO6=(u8)(S1P_CE0&0x3fu);S1_C9B6=(u1)((S1P_C9>>6)&1u);S1_CE0B6=(u1)((S1P_CE0>>6)&1u);V128=S1_CE0B6?VO:VZ;if(S1_C9B6){V112=vn(NLANE_BIT_0.v);V114=NLANE_BIT_0.v;
if((u1)((S1P_C9>>7)&1u)){V116=vxn(NLANE_BIT_1.v,NLANE_BIT_0.v);V113=vd(NLANE_BIT_1.v,NLANE_BIT_0.v);V117=NLANE_BIT_1.v;V115=VO;}else{V116=vx(NLANE_BIT_1.v,NLANE_BIT_0.v);V113=va(NLANE_BIT_1.v,NLANE_BIT_0.v);V117=vn(NLANE_BIT_1.v);V115=NLANE_BIT_1.v;}}else{V112=NLANE_BIT_0.v;V114=vn(NLANE_BIT_0.v);if((u1)((S1P_C9>>7)&1u)){V116=vn(NLANE_BIT_1.v);V113=NLANE_BIT_1.v;V117=vxn(NLANE_BIT_1.v,NLANE_BIT_0.v);V115=vd(NLANE_BIT_1.v,NLANE_BIT_0.v);}else{V116=NLANE_BIT_1.v;V113=VZ;V117=vx(NLANE_BIT_1.v,NLANE_BIT_0.v);V115=va(NLANE_BIT_1.v,NLANE_BIT_0.v);}
}if((u1)((S1P_C9>>8)&1u)){V118=vxn(NLANE_BIT_2.v,V113);V113=vd(NLANE_BIT_2.v,V113);V119=vxn(NLANE_BIT_2.v,V115);V115=vd(NLANE_BIT_2.v,V115);}else{V118=vx(NLANE_BIT_2.v,V113);V113=va(NLANE_BIT_2.v,V113);V119=vx(NLANE_BIT_2.v,V115);V115=va(NLANE_BIT_2.v,V115);}S1_HI=(u1)(add8(S1_C9LO6,S1_CE0LO6)>>6);S1_A0L0=add8(S1_C9LO6,0x39u);S1_TC0=(u1)(S1_A0L0>>6);S1_E0L0=add8(S1_A0L0,S1_CE0LO6);S1_TE0=(u1)((S1_E0L0>>6)&1u);
S1_A0L1=add8(S1_C9LO6,0x31u);S1_TC1=(u1)(S1_A0L1>>6);S1_E0L1=add8(S1_A0L1,S1_CE0LO6);S1_TE1=(u1)((S1_E0L1>>6)&1u);S1_A0L2=add8(S1_C9LO6,0x29u);S1_TC2=(u1)(S1_A0L2>>6);S1_E0L2=add8(S1_A0L2,S1_CE0LO6);S1_TE2=(u1)((S1_E0L2>>6)&1u);S1_A0L3=add8(S1_C9LO6,0x21u);S1_TC3=(u1)(S1_A0L3>>6);S1_E0L3=add8(S1_A0L3,S1_CE0LO6);S1_TE3=(u1)((S1_E0L3>>6)&1u);S1_A0L4=add8(S1_C9LO6,0x19u);S1_TC4=(u1)(S1_A0L4>>6);S1_EF=add8(S1_A0L4,S1_CE0LO6);S1_TE4=(u1)((S1_EF>>6)&1u);
S1_A0L5=add8(S1_C9LO6,0x11u);S1_TC5=(u1)(S1_A0L5>>6);S1_EF=add8(S1_A0L5,S1_CE0LO6);S1_TE5=(u1)((S1_EF>>6)&1u);S1_A0L6=add8(S1_C9LO6,0x09u);S1_TC6=(u1)(S1_A0L6>>6);S1_EF=add8(S1_A0L6,S1_CE0LO6);S1_TE6=(u1)((S1_EF>>6)&1u);S1_A0L7=add8(S1_C9LO6,0x01u);S1_TC7=(u1)(S1_A0L7>>6);S1_EF=add8(S1_A0L7,S1_CE0LO6);S1_TE7=(u1)((S1_EF>>6)&1u);V1=V113;V5=V115;if(S1_HI){V20=V114;V127=V114;V29=V115;V23=V117;V24=V119;}else{V20=V112;V127=V112;V29=V113;V23=V116;V24=V118;}if(x1(S1_CE0B6,S1_HI)){V20=vn(V20);V21=V127;}else{V21=V128;}
V50=V113;V44=V116;V45=V118;if(not1(S1_CE0B6)){V41=V114;V42=V112;}else{V41=V112;V42=V128;}V71=V115;V65=V117;V66=V119;if(S1_CE0B6){V62=V112;V63=V114;}else{V62=V114;V63=V128;}if((u1)((S1P_CE0>>7)&1u)){V25=vxn(V23,V21);V21=vd(V23,V21);V46=vxn(V44,V42);V42=vd(V44,V42);V67=vxn(V65,V63);V63=vd(V65,V63);}else{V25=vx(V23,V21);V21=va(V23,V21);V46=vx(V44,V42);V42=va(V44,V42);V67=vx(V65,V63);V63=va(V65,V63);}if((u1)((S1P_CE0>>8)&1u)){
V26=vxn(V24,V21);V21=vd(V24,V21);V47=vxn(V45,V42);V42=vd(V45,V42);V68=vxn(V66,V63);V63=vd(V66,V63);}else{V26=vx(V24,V21);V21=va(V24,V21);V47=vx(V45,V42);V42=va(V45,V42);V68=vx(V66,V63);V63=va(V66,V63);}if(!S1P_SLW||!S1P_A9E){S1_SL2=and8(S1P_S9S,3u);if(S1_SL2&2u){if(S1_SL2&1u){R4=vd(V29,V21);R5=vx(V29,V21);V27=vn(R5);V28=vn(R4);V22=R4;R4=vd(V50,V42);R5=vx(V50,V42);V48=vn(R5);V49=vn(R4);V43=R4;R4=vd(V71,V63);R5=vx(V71,V63);V69=vn(R5);V70=vn(R4);V64=R4;}else{
R6=va(V29,V21);R5=vx(V29,V21);V27=R5;V28=vn(R6);V22=R6;R6=va(V50,V42);R5=vx(V50,V42);V48=R5;V49=vn(R6);V43=R6;R6=va(V71,V63);R5=vx(V71,V63);V69=R5;V70=vn(R6);V64=R6;}}else{if(S1_SL2&1u){R4=vd(V29,V21);R5=vx(V29,V21);V27=vn(R5);V28=R4;V22=VZ;R4=vd(V50,V42);R5=vx(V50,V42);V48=vn(R5);V49=R4;V43=VZ;R4=vd(V71,V63);R5=vx(V71,V63);V69=vn(R5);V70=R4;V64=VZ;}else{R6=va(V29,V21);R5=vx(V29,V21);V27=R5;V28=R6;V22=VZ;R6=va(V50,V42);R5=vx(V50,V42);V48=R5;V49=R6;V43=VZ;R6=va(V71,V63);R5=vx(V71,V63);V69=R5;V70=R6;V64=VZ;}}
if((S1P_S9S>>2)&1u){V20=vxn(V20,V22);V41=vxn(V41,V43);V62=vxn(V62,V64);}else{V20=vx(V20,V22);V22=VZ;V41=vx(V41,V43);V43=VZ;V62=vx(V62,V64);V64=VZ;}if((S1P_S9S>>3)&1u){V25=vxn(V25,V22);V46=vxn(V46,V43);V67=vxn(V67,V64);}else{V25=vx(V25,V22);V22=VZ;V46=vx(V46,V43);V43=VZ;V67=vx(V67,V64);V64=VZ;}if((S1P_S9S>>4)&1u){V21=VO;V42=VO;V63=VO;}else{V21=V22;V42=V43;V63=V64;}}else{V4=vn(V1);V11=vn(V5);if(S1_HI){V23=V11;}else{V23=V4;}V44=V4;V65=V11;
if((u1)((S1P_CE0>>9)&1u)){V27=vxn(V23,V21);V21=vd(V23,V21);V48=vxn(V44,V42);V42=vd(V44,V42);V69=vxn(V65,V63);V63=vd(V65,V63);}else{V27=vx(V23,V21);V21=va(V23,V21);V48=vx(V44,V42);V42=va(V44,V42);V69=vx(V65,V63);V63=va(V65,V63);}if((u1)((S1P_CE0>>10)&1u)){V28=vxn(V23,V21);V21=vd(V23,V21);V49=vxn(V44,V42);V42=vd(V44,V42);V70=vxn(V65,V63);V63=vd(V65,V63);}else{V28=vx(V23,V21);V21=va(V23,V21);V49=vx(V44,V42);V42=va(V44,V42);V70=vx(V65,V63);V63=va(V65,V63);}
if((u1)((S1P_CE0>>11)&1u)){V22=vxn(V23,V21);V21=vd(V23,V21);V43=vxn(V44,V42);V42=vd(V44,V42);V64=vxn(V65,V63);V63=vd(V65,V63);}else{V22=vx(V23,V21);V21=va(V23,V21);V43=vx(V44,V42);V42=va(V44,V42);V64=vx(V65,V63);V63=va(V65,V63);}V20=vx(V20,V22);V41=vx(V41,V43);V62=vx(V62,V64);if((u1)((S1P_CE0>>12)&1u)){V22=vxn(V23,V21);V21=vd(V23,V21);V43=vxn(V44,V42);V42=vd(V44,V42);V64=vxn(V65,V63);V63=vd(V65,V63);}else{V22=vx(V23,V21);V21=va(V23,V21);V43=vx(V44,V42);V42=va(V44,V42);V64=vx(V65,V63);V63=va(V65,V63);}
V25=vx(V25,V22);V46=vx(V46,V43);V67=vx(V67,V64);}if(!S1P_SLW||!S1P_P9||((S1P_C9>>12)&1u)){if((S1P_C9>>12)&1u){if((u1)((S1P_C9>>13)&1u)){R4=NLANE_BIT_3.v;R5=VO;}else{R4=vn(NLANE_BIT_3.v);R5=NLANE_BIT_3.v;}}else{if((u1)((S1P_C9>>13)&1u)){R4=vn(NLANE_BIT_3.v);R5=NLANE_BIT_3.v;}else{R4=NLANE_BIT_3.v;R5=VZ;}}V6=R4;V12=R4;if((u1)((S1P_C9>>14)&1u)){R4=vxn(NLANE_BIT_4.v,R5);R5=vd(NLANE_BIT_4.v,R5);}else{R4=vx(NLANE_BIT_4.v,R5);R5=va(NLANE_BIT_4.v,R5);}V7=R4;V13=R4;
if((u1)((S1P_C9>>15)&1u)){R4=vxn(NLANE_BIT_5.v,R5);R5=vd(NLANE_BIT_5.v,R5);}else{R4=vx(NLANE_BIT_5.v,R5);R5=va(NLANE_BIT_5.v,R5);}V8=R4;V14=R4;if((u1)((S1P_C9>>16)&1u)){R4=vxn(NLANE_BIT_6.v,R5);R5=vd(NLANE_BIT_6.v,R5);}else{R4=vx(NLANE_BIT_6.v,R5);R5=va(NLANE_BIT_6.v,R5);}V9=R4;V15=R4;if((u1)((S1P_C9>>17)&1u)){R4=vxn(NLANE_BIT_7.v,R5);if(S1P_SLW){R5=vd(NLANE_BIT_7.v,R5);}}else{R4=vx(NLANE_BIT_7.v,R5);if(S1P_SLW){R5=va(NLANE_BIT_7.v,R5);}}V10=R4;V16=R4;if(S1P_SLW){V1=R5;V5=R5;}}else{if((u1)((S1P_C9>>13)&1u)){
V6=vxn((NLANE_BIT_3.v),V1);V1=vd((NLANE_BIT_3.v),V1);V12=vxn((NLANE_BIT_3.v),V5);V5=vd((NLANE_BIT_3.v),V5);}else{V6=vx((NLANE_BIT_3.v),V1);V1=va((NLANE_BIT_3.v),V1);V12=vx((NLANE_BIT_3.v),V5);V5=va((NLANE_BIT_3.v),V5);}if((u1)((S1P_C9>>14)&1u)){V7=vxn((NLANE_BIT_4.v),V1);V1=vd((NLANE_BIT_4.v),V1);V13=vxn((NLANE_BIT_4.v),V5);V5=vd((NLANE_BIT_4.v),V5);}else{V7=vx((NLANE_BIT_4.v),V1);V1=va((NLANE_BIT_4.v),V1);V13=vx((NLANE_BIT_4.v),V5);V5=va((NLANE_BIT_4.v),V5);}if((u1)((S1P_C9>>15)&1u)){
V8=vxn((NLANE_BIT_5.v),V1);V1=vd((NLANE_BIT_5.v),V1);V14=vxn((NLANE_BIT_5.v),V5);V5=vd((NLANE_BIT_5.v),V5);}else{V8=vx((NLANE_BIT_5.v),V1);V1=va((NLANE_BIT_5.v),V1);V14=vx((NLANE_BIT_5.v),V5);V5=va((NLANE_BIT_5.v),V5);}if((u1)((S1P_C9>>16)&1u)){V9=vxn((NLANE_BIT_6.v),V1);V1=vd((NLANE_BIT_6.v),V1);V15=vxn((NLANE_BIT_6.v),V5);V5=vd((NLANE_BIT_6.v),V5);}else{V9=vx((NLANE_BIT_6.v),V1);V1=va((NLANE_BIT_6.v),V1);V15=vx((NLANE_BIT_6.v),V5);V5=va((NLANE_BIT_6.v),V5);}if((u1)((S1P_C9>>17)&1u)){
V10=vxn((NLANE_BIT_7.v),V1);V1=vd((NLANE_BIT_7.v),V1);V16=vxn((NLANE_BIT_7.v),V5);V5=vd((NLANE_BIT_7.v),V5);}else{V10=vx((NLANE_BIT_7.v),V1);V1=va((NLANE_BIT_7.v),V1);V16=vx((NLANE_BIT_7.v),V5);V5=va((NLANE_BIT_7.v),V5);}}if(S1_HI){V36=V12;V37=V13;V38=V14;V39=V15;V40=V16;V29=V5;}else{V36=V6;V37=V7;V38=V8;V39=V9;V40=V10;V29=V1;}V57=V6;V58=V7;V59=V8;V60=V9;V61=V10;V50=V1;V78=V12;V79=V13;V80=V14;V81=V15;V82=V16;V71=V5;if((u1)((S1P_CE0>>13)&1u)){
V22=vxn(V36,V21);V21=vd(V36,V21);V43=vxn(V57,V42);V42=vd(V57,V42);V64=vxn(V78,V63);V63=vd(V78,V63);}else{V22=vx(V36,V21);V21=va(V36,V21);V43=vx(V57,V42);V42=va(V57,V42);V64=vx(V78,V63);V63=va(V78,V63);}V26=vx(V26,V22);V47=vx(V47,V43);V68=vx(V68,V64);if((u1)((S1P_CE0>>14)&1u)){V22=vxn(V37,V21);V21=vd(V37,V21);V43=vxn(V58,V42);V42=vd(V58,V42);V64=vxn(V79,V63);V63=vd(V79,V63);}else{V22=vx(V37,V21);V21=va(V37,V21);V43=vx(V58,V42);V42=va(V58,V42);V64=vx(V79,V63);V63=va(V79,V63);}
V27=vx(V27,V22);V48=vx(V48,V43);V69=vx(V69,V64);if((u1)((S1P_CE0>>15)&1u)){V22=vxn(V38,V21);V21=vd(V38,V21);V43=vxn(V59,V42);V42=vd(V59,V42);V64=vxn(V80,V63);V63=vd(V80,V63);}else{V22=vx(V38,V21);V21=va(V38,V21);V43=vx(V59,V42);V42=va(V59,V42);V64=vx(V80,V63);V63=va(V80,V63);}V28=vx(V28,V22);V49=vx(V49,V43);V70=vx(V70,V64);if(S1P_SLW&&S1P_PG){if((u1)((S1P_CE0>>16)&1u)){V21=vd(V39,V21);V42=vd(V60,V42);V63=vd(V81,V63);}else{V21=va(V39,V21);V42=va(V60,V42);V63=va(V81,V63);}
if((u1)((S1P_CE0>>17)&1u)){V21=vd(V40,V21);V42=vd(V61,V42);V63=vd(V82,V63);}else{V21=va(V40,V21);V42=va(V61,V42);V63=va(V82,V63);}}if(!S1P_SLW||!S1P_P9||((S1P_C9>>12)&1u)){V10=vx(V112,V10);V16=vn(V10);}else{V10=vx(V112,V10);V16=vx(V114,V16);}if(S1P_SLW&&S1P_P18){if((S1P_C9>>22)&1u){V6=vxn(V6,V1);V12=vxn(V12,V5);}else{V6=vx(V6,V1);V1=VZ;V12=vx(V12,V5);V5=VZ;}if((S1P_C9>>23)&1u){V7=vxn(V7,V1);V13=vxn(V13,V5);}else{V7=vx(V7,V1);V1=VZ;V13=vx(V13,V5);V5=VZ;}if((S1P_C9>>24)&1u){V8=vxn(V8,V1);V14=vxn(V14,V5);}else{V8=vx(V8,V1);V1=VZ;V14=vx(V14,V5);V5=VZ;}
if((S1P_C9>>25)&1u){V9=vxn(V9,V1);V15=vxn(V15,V5);}else{V9=vx(V9,V1);V1=VZ;V15=vx(V15,V5);V5=VZ;}if((S1P_C9>>26)&1u){V10=vxn(V10,V1);V16=vxn(V16,V5);}else{V10=vx(V10,V1);V16=vx(V16,V5);}}else{if((S1P_C9>>22)&1u){V6=vn(V6);V12=vn(V12);}if((S1P_C9>>23)&1u){V7=vn(V7);V13=vn(V13);}if((S1P_C9>>24)&1u){V8=vn(V8);V14=vn(V14);}if((S1P_C9>>25)&1u){V9=vn(V9);V15=vn(V15);}if((S1P_C9>>26)&1u){V10=vn(V10);V16=vn(V16);}}if(S1P_SLW&&S1P_PG){
if((u1)(S1P_LO7&1u)){V22=vd(V29,V21);V43=vd(V50,V42);V64=vd(V71,V63);}else{V22=va(V29,V21);V43=va(V50,V42);V64=va(V71,V63);}if((S1P_HI5>>0)&1u){V20=vxn(V20,V22);V41=vxn(V41,V43);V62=vxn(V62,V64);}else{V20=vx(V20,V22);V22=VZ;V41=vx(V41,V43);V43=VZ;V62=vx(V62,V64);V64=VZ;}if((S1P_HI5>>1)&1u){V25=vxn(V25,V22);V46=vxn(V46,V43);V67=vxn(V67,V64);}else{V25=vx(V25,V22);V22=VZ;V46=vx(V46,V43);V43=VZ;V67=vx(V67,V64);V64=VZ;}if((S1P_HI5>>2)&1u){V26=vxn(V26,V22);V47=vxn(V47,V43);V68=vxn(V68,V64);}else{V26=vx(V26,V22);V22=VZ;V47=vx(V47,V43);V43=VZ;V68=vx(V68,V64);V64=VZ;}
if((S1P_HI5>>3)&1u){V27=vxn(V27,V22);V48=vxn(V48,V43);V69=vxn(V69,V64);}else{V27=vx(V27,V22);V22=VZ;V48=vx(V48,V43);V43=VZ;V69=vx(V69,V64);V64=VZ;}if((S1P_HI5>>4)&1u){V28=vxn(V28,V22);V49=vxn(V49,V43);V70=vxn(V70,V64);}else{V28=vx(V28,V22);V49=vx(V49,V43);V70=vx(V70,V64);}}else{if((S1P_HI5>>0)&1u){V20=vn(V20);V41=vn(V41);V62=vn(V62);}if((S1P_HI5>>1)&1u){V25=vn(V25);V46=vn(V46);V67=vn(V67);}if((S1P_HI5>>2)&1u){V26=vn(V26);V47=vn(V47);V68=vn(V68);}if((S1P_HI5>>3)&1u){V27=vn(V27);V48=vn(V48);V69=vn(V69);}
if((S1P_HI5>>4)&1u){V28=vn(V28);V49=vn(V49);V70=vn(V70);}}if((S1_A0L0>>2)&1u){V6=vn(V6);V12=vn(V12);}if(S1_HI){V36=V12;V37=V13;V38=V14;V39=V15;V40=V16;}else{V36=V6;V37=V7;V38=V8;V39=V9;V40=V10;}V57=V6;V58=V7;V59=V8;V60=V9;V61=V10;V78=V12;V79=V13;V80=V14;V81=V15;V82=V16;S1_X5=(u8)S1P_C0X1;S1_A5=(u8)S1P_C0A1;S1_45=(u8)S1P_C4X5;S1_V5=(u8)S1P_CV5;S1_K20=sub8(20u,(u8)S1P_CX0);S1_TSC0=sub8(add8(S1_K20,S1_A0L0),add8(xor8(S1_A5,and8(S1_A0L0,S1_X5)),xor8(S1_V5,and8(S1_E0L0,S1_45))));
S1_TSC1=sub8(add8(S1_K20,S1_A0L1),add8(xor8(S1_A5,and8(S1_A0L1,S1_X5)),xor8(S1_V5,and8(S1_E0L1,S1_45))));S1_TSC2=sub8(add8(S1_K20,S1_A0L2),add8(xor8(S1_A5,and8(S1_A0L2,S1_X5)),xor8(S1_V5,and8(S1_E0L2,S1_45))));S1_TSC3=sub8(add8(S1_K20,S1_A0L3),add8(xor8(S1_A5,and8(S1_A0L3,S1_X5)),xor8(S1_V5,and8(S1_E0L3,S1_45))));V30=vx(V36,V20);V32=vx(V37,V25);V51=vx(V57,V41);V53=vx(V58,V46);V72=vx(V78,V62);V74=vx(V79,V67);if(S1_TSC0&1u){if((S1_TSC0>>1)&1u){}else{V32=vn(V32);V53=vn(V53);V74=vn(V74);}}else{
V30=vn(V30);V51=vn(V51);V72=vn(V72);if((S1_TSC0>>1)&1u){V32=vx(V32,V36);V53=vx(V53,V57);V74=vx(V74,V78);}else{V32=vxn(V32,V36);V53=vxn(V53,V57);V74=vxn(V74,V78);}}V33=vx(V38,V26);V34=vx(V39,V27);V35=vx(V40,V28);V54=vx(V59,V47);V55=vx(V60,V48);V56=vx(V61,V49);V75=vx(V80,V68);V76=vx(V81,V69);V77=vx(V82,V70);V83=va(V30,V32);V84=va(V30,vn(V32));V91=va(V51,V53);V92=va(V51,vn(V53));V99=va(V72,V74);V100=va(V72,vn(V74));
if((S1_TSC0>>1)&1u){V0=va(V37,V25);V2=va(vn(V37),V25);V19=va(V58,V46);V20=va(vn(V58),V46);V107=va(V79,V67);V108=va(vn(V79),V67);}else{V0=vd(V37,V25);V2=vd(vn(V37),V25);V19=vd(V58,V46);V20=vd(vn(V58),V46);V107=vd(V79,V67);V108=vd(vn(V79),V67);}
if((S1_TSC0>>2)&1u){V85=vx(V33,V0);V86=vx(V33,V2);V3=va(V38,V26);V4=va(vn(V38),V26);V93=vx(V54,V19);V94=vx(V54,V20);V21=va(V59,V47);V22=va(vn(V59),V47);V101=vx(V75,V107);V102=vx(V75,V108);V109=va(V80,V68);V110=va(vn(V80),V68);}else{V85=vxn(V33,V0);V86=vxn(V33,V2);V3=vd(V38,V26);V4=vd(vn(V38),V26);V93=vxn(V54,V19);V94=vxn(V54,V20);V21=vd(V59,V47);V22=vd(vn(V59),V47);V101=vxn(V75,V107);V102=vxn(V75,V108);V109=vd(V80,V68);V110=vd(vn(V80),V68);}
V87=vx(V34,V3);V88=vx(V34,V4);V95=vx(V55,V21);V96=vx(V55,V22);V103=vx(V76,V109);V104=vx(V76,V110);if((S1_A0L0>>3)&1u){V113=V83;V83=V84;V84=V113;V113=V85;V85=V86;V86=V113;V113=V91;V91=V92;V92=V113;V113=V93;V93=V94;V94=V113;V113=V99;V99=V100;V100=V113;V113=V101;V101=V102;V102=V113;}if(!S1_TE0){V89=V39;V90=V27;V111=V35;V0=V83;V2=V85;V3=V87;V4=V88;}else{if(S1_TC0){V89=V81;V90=V69;V111=V77;V0=V99;V2=V101;V3=V103;V4=V104;}else{V89=V60;V90=V48;V111=V56;V0=V91;V2=V93;V3=V95;V4=V96;}}
S1_OUT_0.v=s1_epil_1blk(S1_A0L0,S1_TSC0,V89,V90,V111,V0,V2,V3,V4);if(!S1_TE1){V89=V39;V90=V27;V111=V35;V0=V84;V2=V86;V3=V87;V4=V88;}else{if(S1_TC1){V89=V81;V90=V69;V111=V77;V0=V100;V2=V102;V3=V103;V4=V104;}else{V89=V60;V90=V48;V111=V56;V0=V92;V2=V94;V3=V95;V4=V96;}}S1_OUT_1.v=s1_epil_1blk(S1_A0L1,S1_TSC1,V89,V90,V111,V0,V2,V3,V4);
if(!S1_TE2){V89=V39;V90=V27;V111=V35;V0=V83;V2=V85;V3=V87;V4=V88;}else{if(S1_TC2){V89=V81;V90=V69;V111=V77;V0=V99;V2=V101;V3=V103;V4=V104;}else{V89=V60;V90=V48;V111=V56;V0=V91;V2=V93;V3=V95;V4=V96;}}S1_OUT_2.v=s1_epil_1blk(S1_A0L2,S1_TSC2,V89,V90,V111,V0,V2,V3,V4);if(!S1_TE3){V89=V39;V90=V27;V111=V35;V0=V84;V2=V86;V3=V87;V4=V88;}else{if(S1_TC3){V89=V81;V90=V69;V111=V77;V0=V100;V2=V102;V3=V103;V4=V104;}else{V89=V60;V90=V48;V111=V56;V0=V92;V2=V94;V3=V95;V4=V96;}}
S1_OUT_3.v=s1_epil_1blk(S1_A0L3,S1_TSC3,V89,V90,V111,V0,V2,V3,V4);if(!S1_TE4){V89=V39;V90=V27;V111=V35;V0=V83;V2=V85;V3=V87;V4=V88;}else{if(S1_TC4){V89=V81;V90=V69;V111=V77;V0=V99;V2=V101;V3=V103;V4=V104;}else{V89=V60;V90=V48;V111=V56;V0=V91;V2=V93;V3=V95;V4=V96;}}S1_OUT_4.v=s1_epil_1blk(S1_A0L4,S1_TSC0,V89,V90,V111,V0,V2,V3,V4);
if(!S1_TE5){V89=V39;V90=V27;V111=V35;V0=V84;V2=V86;V3=V87;V4=V88;}else{if(S1_TC5){V89=V81;V90=V69;V111=V77;V0=V100;V2=V102;V3=V103;V4=V104;}else{V89=V60;V90=V48;V111=V56;V0=V92;V2=V94;V3=V95;V4=V96;}}S1_OUT_5.v=s1_epil_1blk(S1_A0L5,S1_TSC1,V89,V90,V111,V0,V2,V3,V4);if(!S1_TE6){V89=V39;V90=V27;V111=V35;V0=V83;V2=V85;V3=V87;V4=V88;}else{if(S1_TC6){V89=V81;V90=V69;V111=V77;V0=V99;V2=V101;V3=V103;V4=V104;}else{V89=V60;V90=V48;V111=V56;V0=V91;V2=V93;V3=V95;V4=V96;}}
S1_OUT_6.v=s1_epil_1blk(S1_A0L6,S1_TSC2,V89,V90,V111,V0,V2,V3,V4);if(!S1_TE7){V89=V39;V90=V27;V111=V35;V0=V84;V2=V86;V3=V87;V4=V88;}else{if(S1_TC7){V89=V81;V90=V69;V111=V77;V0=V100;V2=V102;V3=V103;V4=V104;}else{V89=V60;V90=V48;V111=V56;V0=V92;V2=V94;V3=V95;V4=V96;}}S1_OUT_7.v=s1_epil_1blk(S1_A0L7,S1_TSC3,V89,V90,V111,V0,V2,V3,V4);}
#define M23_1(F) F(1)F(2)F(3)F(4)F(5)F(6)F(7)F(8)F(9)F(10)F(11)F(12)F(13)F(14)F(15)F(16)F(17)F(18)F(19)F(20)F(21)F(22)F(23)
#define SF256(B) V##B=BP_XV_##B.v;if((S15_F0>>(5u+B##u))&1u){V##B=vxn(V##B,V25);V25=vn(va(BP_XV_##B.v,vn(V25)));}else{V##B=vx(V##B,V25);V25=va(vn(BP_XV_##B.v),V25);}S15_Y##B.v=V##B;
ALWAYS_INLINE void s15_sub_f0_256(void){V0=BP_XV_0.v;if((S15_F0>>5u)&1u){V0=vn(V0);V25=V0;}else{V25=VZ;}S15_Y0.v=V0;M23_1(SF256)if((S15_F0>>29u)&1u){V24=vxn(BP_XV_24.v,V25);}else{V24=vx(BP_XV_24.v,V25);}S15_Y24.v=V24;}
#undef SF256
#undef M23_1
NOINLINE void s15_filter_3coset_fast_256(void){y0=S15_Y0.v;y1=S15_Y1.v;y2=S15_Y2.v;y3=S15_Y3.v;y4=S15_Y4.v;y5=S15_Y5.v;y6=S15_Y6.v;y7=S15_Y7.v;y8=S15_Y8.v;y9=S15_Y9.v;ya=S15_Y10.v;yb=S15_Y11.v;yc=S15_Y12.v;yd=S15_Y13.v;ye=S15_Y14.v;yf=S15_Y15.v;yg=S15_Y16.v;yh=S15_Y17.v;yi=S15_Y18.v;yj=S15_Y19.v;yk=S15_Y20.v;yl=S15_Y21.v;ym=S15_Y22.v;yn=S15_Y23.v;yo=S15_Y24.v;BP_XV_1.v=~y0;BP_XV_22.v=y0;BP_XV_23.v=~y1;g2=ym&yn;g3=y1^ye;g4=y2^y3;g5=y1^y3;g6=y0^g3;g7=ym^g6;g8=yl^yo;g9=y7^g8;ga=yn^g2;gb=y5^y6;gc=y6^yo;gd=y8^y9;
ge=y9^ya;gf=y3^y4;gg=y1^gf;gh=yb^ym;gi=g8^gh;gj=g2^gi;gk=gc^g4;gl=yf^g8;gm=g7^gl;gn=g2^gm;go=y6^ye;gp=y8^yk;gq=ya^yb;gr=g7^gq;gs=y1^y4;gt=~y4&gs;gu=y5^gt;gv=gc^g3;gx=gt^gv;gy=yj^g8;gz=yb^yc;gA=gz^y9^yj;gB=ya^gA;gC=yo^gB;gD=gA^gk;gE=ye^gD;gF=gE^ga;gG=yl^gB;gH=gB^gk;gB=y8^gG;gI=gB^go;gJ=g3^gC;gK=ga^gJ;gL=y5^gA;gM=yn^gL;gN=yn^gH;gO=g2^gN;gP=y1^gO;gQ=gc^y7^yl;gR=g2^gQ;gS=gy^y5^y8;gT=g8^y1^yi;g8=y0^gT;gU=g2^g8;gV=~yi&gU;gW=yj&~gV;gX=gt^gV;gY=gp^y2^gz;gz=go^gY;go=yl^gz;gZ=yn^go;g_=gp^yd^gy;gp=y1^g_;gy=~y7&~(g2^g9);
h3=y8^gy;h4=gy^gI;h5=gy^gZ;h6=g2^gy;h7=gS^h6;h8=gV^h7;h9=~gu&h8;ha=h9^gb;hb=gp^h6;hd=gV^hb;he=y5^yo^gB;hf=he^h6;hg=~yd&(gW^hd);hj=h9^hg;hk=gj&~(hg^g7);hm=hk^gX;hn=g2^hj^gx;ho=hn&(hm^gM);hp=ho^hm;hm=hp^hj;hq=hm^h4;hr=hk^h5^gt^hj;hj=~(gW^hr)&hq;hk=hj^hm;hr=gO^hp^h9^hj;ht=(ho^ge)&~(gF^hk);ho=(~h3&~(y8^hr))^gd;hu=~(ye^hg)&(gP^hk);hk=(yk^gW)&~(hp^gW^hf);gW=(~g5&(hj^g4))^gg;hj=(ha&(hm^gK))^gR;hm=hq^y2^(y1&hr);hp=~y4&~gs;gs=y5^hp;hq=hp^gv;gv=~yi&~gU;gU=gv&~yj;hr=hp^gv;hv=g2^hq;hw=gv^h7;hx=~gs&~hw;hy=hx^gb;hz=gv^hb;
hb=~yd&~(gU^hz);hA=hx^hb;hB=hb^hx^hv;hC=(hb^g7)&gj;hD=hC^hr;hE=(hD^gM)&~hB;hF=hE^hD;hD=hF^hA;hG=hD^h4;hH=h5^hp^gU^hC^hA;hA=hG&~hH;hC=hA^hD;hH=(hE^ge)&~(gF^hC);hE=~(ye^hb)&~(gP^hC);hC=hx^hF^hA^gO;hI=~(yk^gU)&(hf^gU^hF);gU=(g5&(hA^g4))^gg;hA=(hy&~(hD^gK))^gR;hD=(~(y8^hC)&~h3)^gd^hB;hB=(y1&hC)^y2^hG;g0=hm;g0=g0|~gW;g0=g0|hj;g0=g0|(hn^ho);g0=g0|~(hg^ht^gr);g0=g0|(hu^gn);g0=g0|(yk^hk);g1=hB;g1=g1|gU;g1=g1|hA;g1=g1|~hD;g1=g1|(gr^hb^hH);g1=g1|~(hE^gn);g1=g1|(yk^hI);S15_M0.v=~g0|~g1;gU=y0^y1;BP_XV_2.v=gU;gW=y0&y1;hb=ym^g3;
hg=y3^gU;hj=gU^gf;hk=y2^gW;BP_XV_3.v=~hk;hm=hb^gq;gq=hb^gl;hn=~y2&~gW;BP_XV_4.v=y3^hn;ho=hn^hg;ht=hn^hj;hu=gW^hn;hA=g4^hu;hB=g2^gq;hC=gU^g_;g_=hu^gE;hD=ga^g_;hE=g6^gC;hF=ga^hE;hG=y4^gU;hH=~y4&hG;hI=y5^hH;hJ=gc^g6;gc=hH^hJ;hK=g2^gT;hL=~yi&~hK;hM=~hL&yj;hN=hH^hL;hO=yk^hM;hP=g2^gc;hQ=hL^h7;hR=~hI&hQ;hS=hR^gb;hT=h6^hC;h6=hu^gO;hU=hL^hT;hV=~yd&(hM^hU);hW=ye^hV;hX=hV^hm;hY=hV^hP;hZ=hR^hY;h_=(hV^hb)&gj;i0=h_^hN;i1=hV^i0;i2=i0^gM;i3=i2&hZ;i4=hR^i3;i5=i1^i4;i6=i5^h4;i7=hf^hM^i0;i8=hV^hM^hH^h_;hM=i8^h5;h_=i6&(hM^gW^hR);
i8=i0^h_^i4;i4=i8^h6;i9=(i3^ge)&(i8^hV^hD);i8=~hW&~(hV^gU^i4);ia=yk^(hO&~(i3^i7));i3=(hS&(i5^hF))^gR;i5=(~ho&~(h_^hA))^ht;h_=((y8^i4)&~h3)^gd^hZ;hZ=hk^(gU&~i4)^i6;i4=~y4&~hG;hG=y5^i4;i6=i4^hJ;hJ=~yi&hK;hK=hJ&~yj;ib=i4^hJ;ic=yk^hK;id=hJ^h7;h7=~hG&~id;ig=h7^gb;ih=hJ^hT;hT=~yd&~(hK^ih);ii=ye^hT;ij=hT^hm;ik=i6^g2^hT;il=h7^ik;im=~(hT^hb)&gj;io=im^ib;ip=hT^io;iq=io^gM;ir=iq&~il;it=h7^ir;iu=ip^it;iv=iu^h4;iw=hT^i4^hK^im;im=iw^h5;iw=iv&(im^gW^h7);ix=(ir^ge)&(iu^iw^hD);iy=hK^io^hf;hK=it^io^iw^h6;h6=((y8^hK)&~h3)^gd;
it=~ii&(hT^gU^hK);iz=yk^(~ic&(ir^iy));ir=(ig&~(iu^hF))^gR;iu=(ho&~(iw^hA))^ht;iw=iv^(gU&~hK)^hk;g0=~hZ;g0=g0|~i5;g0=g0|i3;g0=g0|h_;g0=g0|(i9^hX);g0=g0|~(i8^hB);g0=g0|ia;g1=~iw;g1=g1|iu;g1=g1|ir;g1=g1|~(il^h6);g1=g1|~(ix^ij);g1=g1|(it^hB);g1=g1|iz;BP_XV_5.v=~g0|~g1;h6=y1^y2;BP_XV_24.v=~h6;hK=~y1&~y2;C2_Y3.v=y3^hK;hZ=y1^hK;h_=g4^hZ;i3=y3^hZ;i5=hZ^gf;gf=~gv&yj;gv=~gs&hw;hw=yk^gf;i8=hK^g3;i9=gD^i8;ia=ga^i9;ga=gY^y6^g3;gY=yl^ga;il=yn^gY;ir=gy^il;gy=~yd&~(gf^hz);hz=ye^gy;it=gy^gr;iu=gy^hv;hv=gv^iu;iv=(gy^g7)&gj;iw=iv^hr;
hr=gy^iw;ix=iv^gf^hp^gy;iv=iw^gM;iz=iv&~hv;iA=gv^iz;iB=hr^iA;iC=gO^iw;iD=iB^h4;iE=hf^gf^iw;gf=(gv^gb)&~(iB^gK);iw=iD&(ix^gv^ir);gv=(iz^ge)&(iw^iB^ia);iB=hK^iw^iA^iC;iA=y1^iB;iF=((y8^iA)&~h3)^gd;iG=yk^(hw&~(iz^iE));iz=(i3&~(iw^h_))^i5;iw=(~hz&(gy^iB))^gn;gy=iD^(~y1&~iA)^h6;iA=~yj&gV;gV=~gu&~h8;h8=yk^iA;iB=~yd&(iA^hd);hd=ye^iB;iD=iB^gr;iH=gx^g2^iB;iI=gV^iH;iJ=~(iB^g7)&gj;iK=iJ^gX;gX=iB^iK;iL=iJ^iA^gt^iB;iJ=iK^gM;iM=iI&iJ;iN=gV^iM;iO=gX^iN;iP=gO^iK;iQ=iO^h4;iR=(gV^gb)&(iO^gK);iS=(gV^iL^ir)&iQ;gV=iP^iS^iN;iN=hZ^gV;
iT=(iM^ge)&(iO^iS^ia);iO=iA^iK^hf;iA=(~h3&(y8^iN))^gd;iK=~hd&~(iB^hK^gV);gV=yk^(~h8&(iM^iO));iB=(~i3&~(iS^h_))^i5;iM=iQ^(~y1&~iN)^h6;g0=~gy;g0=g0|iz;g0=g0|(gf^gR);g0=g0|~(hv^iF);g0=g0|(gv^it);g0=g0|~iw;g0=g0|iG;g1=~iM;g1=g1|~iB;g1=g1|(iR^gR);g1=g1|(iI^iA);g1=g1|~(iT^iD);g1=g1|(iK^gn);g1=g1|gV;C2_M0.v=~g0|~g1;gf=ym^yn;gv=yl^g7;gy=yl^gr;gV=~yl&~ym;hv=yn&~gV;iw=hv^gQ;iz=gV^gf;iA=hv^gx;iB=yo^hv;iF=iB^gh;iG=gk^iz;gk=hv^gT;iI=yl^gA;gA=yf^g7;iK=iB^gA;iM=gd^gx;iN=hv^iM;iQ=iG^iI;iR=y0^gk;iS=~yi&~iR;iT=yj&~iS;iU=yk^iT;
iV=iz^gz;gz=gG^iG;iW=hv^gz;iX=gG^iz;gG=ye^iQ;iY=hv^gG;iZ=iB^iX;i_=g3^iZ;j0=~y7&(hv^g9);j1=y8^j0;j2=j0^gI;j3=hv^j0;j4=he^j3;j5=j3^gS;j6=iS^j5;j7=~gu&~j6;j8=j0^iV;j9=gt^j8;ja=j7^gb;jb=j3^gp;jc=iS^jb;jd=iT^j4;je=iz^y5^iI;iI=~yd&~(iT^jc);jf=j7^iI;jg=ye^iI;jh=iI^gy;ji=~iF&~(iI^gv);jj=iS^ji;jk=iT^ji;iT=gt^jj;ji=(jf^iA)&~(iT^je);jl=ji^iT;iT=jf^jl;jm=iT^j2;jn=~(jk^jf^j9)&~jm;jo=(ji^ge)&(iY^jn^iT);ji=j7^jn^jl^iW;jp=(~j1&(y8^ji))^jf;jf=~jg&~(ji^y1^iI);jq=yk^(iU&(jl^jd));jl=(~g5&(jn^g4))^gg;jn=(ja&~(iT^i_))^iw;
iT=y2^(y1&~ji)^jm;ji=~yi&iR;iR=ji^hp;jm=y1^iW;jr=hv^hq;js=ji&~yj;jt=ji^j5;ju=~gs&jt;jv=yk^js;jw=hp^j8;jx=ju^gb;jy=ju^iR;jz=ji^jb;jb=ju^jw;jA=~yd&(js^jz);jB=ye^jA;jC=jA^gy;jD=ju^jA^jr;jE=(jA^gv)&~iF;jF=jA^jE;jG=js^jF;jH=jE^je;jI=~(iR^jH)&~jD;jJ=jI^jy;jK=jF^jJ;jL=jK^j2;jM=~jL&~(jG^jb);jN=jM^jK;jO=(jI^ge)&(jN^iY);jP=jJ^jM^jE^iW;jJ=js^jE^j4;js=((y8^jP)&~j1)^gd;jQ=~jv&~(jJ^jI^iR);jI=(g5&(jM^g4))^gg;jM=(jx&(jK^i_))^iw;jK=(~jB&(jN^jm))^iK;jN=(y1&~jP)^y2^jL;g0=~iT;g0=g0|~jl;g0=g0|~jn;g0=g0|(iN^jp);g0=g0|~(jo^jh);
g0=g0|~(jf^iK);g0=g0|~jq;g1=~jN;g1=g1|jI;g1=g1|~jM;g1=g1|~(jD^js);g1=g1|(jO^jC);g1=g1|jK;g1=g1|~(yk^jQ);S15_M1.v=~g0|~g1;iT=g6^iZ;iZ=yl^hb;jf=yl^hm;jl=hu^iY;jn=~yi&gk;jo=hH^je;jp=hv^gc;jq=~jn&yj;js=gd^gc;jD=jn^j5;jI=~hI&~jD;jK=hu^iW;jL=yk^jq;jM=hv^js;jN=jI^gb;jO=yf^hb;jP=iB^jO;iB=j3^hC;j3=hH^j8;jQ=jn^iB;jR=jq^j4;jS=~yd&~(jq^jQ);jT=jS^jI;jU=ye^jS;jV=jS^jf;jW=(jS^iZ)&~iF;jX=jn^jW;jY=hH^jX;jZ=jq^jW;jq=jS^jY;jW=jX^jo;j_=jZ^j3;k0=jY^jR;k1=~jW&(jT^jp);k2=jI^k1;k3=jq^k2;k4=k3^j2;k5=~k4&(j_^gW^jT);k6=k2^k5^jY^jK;
k2=(k1^ge)&~(jl^k5^k3);k7=(~(y8^k6)&~j1)^jT;jT=~jU&(gU^jS^k6);k8=yk^(jL&(k1^k0));k1=(jN&~(k3^iT))^iw;k3=(~ho&~(k5^hA))^ht;k5=k4^(gU&k6)^hk;k4=~yi&~gk;gk=k4^i4;k6=hu^gU;k9=iW^k6;ka=hv^i6;kb=k4&~yj;kc=k4^j5;j5=~hG&kc;kd=yk^kb;ke=j5^gb;kf=j5^gk;kg=je^gk;kh=j5^ka;kj=i4^j8;j8=k4^iB;iB=~yd&(kb^j8);kk=ye^iB;kl=iB^jf;km=iB^kh;kn=~(iB^iZ)&~iF;ko=iB^kn;kp=kb^ko;ks=kn^kg;kt=~ks&~km;ku=kt^kf;kv=ko^ku;kx=kp^kj;ky=kv^j2;kz=kb^kn^j4;kb=gk^kz;kA=~ky&(gW^j5^kx);kB=kA^kv;kC=kn^jK^kA^ku;ku=(kt^ge)&~(kB^jl);kD=yk^(~kd&~(kt^kb));
kt=(ke&(kv^iT))^iw;kv=(ho&~(kA^hA))^ht;kA=(~kk&~(k9^kB))^jP;kB=(~(y8^kC)&~j1)^gd^km;km=hk^(gU&kC)^ky;g0=k5;g0=g0|~k3;g0=g0|~k1;g0=g0|(jM^k7);g0=g0|(k2^jV);g0=g0|(jT^jP);g0=g0|~k8;g1=km;g1=g1|kv;g1=g1|~kt;g1=g1|~kB;g1=g1|~(ku^kl);g1=g1|~kA;g1=g1|~kD;BP_XV_6.v=~g0|~g1;jT=hK^iW;k1=~gs&~jt;k2=gd^hq;k3=~ji&yj;k5=hZ^iW;k7=yk^k3;k8=hv^k2;km=iz^ga;ga=j0^km;iz=iQ^i8;i8=hv^iz;iQ=~yd&(k3^jz);j0=ye^iQ;jz=iQ^gy;kt=iQ^jr;ku=iQ^k8;kv=(iQ^gv)&~iF;ky=iQ^kv;kA=k3^ky;kB=kv^je;kC=iR^kB;kD=j4^k3^kv;k3=iR^kD;kE=~kC&~(k1^kt);kF=k1^kE^iR;
iR=ky^kF;kG=iR^j2;kH=ga^kA^hp^k1;kI=~kG&kH;kH=kI^iR;kJ=(kE^ge)&~(kH^i8);kK=kv^kF^kI^k5;kF=(k1^gb)&(iR^i_);iR=k1^(~(y8^kK)&~j1);k1=yk^(k7&(kE^k3));kE=(i3&~(kI^h_))^i5;kI=(~j0&~(kH^jT))^iK;kH=h6^(~y1&kK)^kG;kG=~yj&iS;kK=~gu&j6;kL=yk^kG;kM=kG^j4;kN=~yd&~(kG^jc);jc=ye^kN;kO=kN^gy;kP=kN^kK;kQ=kP^iA;kR=~(kN^gv)&~iF;kS=iS^kR;iS=gt^kS;kT=kG^kR;kG=kN^iS;kR=iS^je;kU=kQ&~kR;kV=kK^kU;kW=kG^kV;kX=kT^j9;kY=kW^j2;kZ=iS^kM;k_=(kK^gb)&~(kW^i_);kK=(kP^y1^kX)&~kY;kP=kK^kW;kW=(kU^ge)&~(kP^i8);l0=kV^iS^kK^k5;kV=yk^(~kL&~(kU^kZ));
kU=(~i3&~(kK^h_))^i5;kK=(~jc&(kP^jT))^iK;kP=(~j1&~(y8^l0))^gd^kQ;kQ=(~y1&l0)^h6^kY;g0=kH;g0=g0|kE;g0=g0|~(kF^iw);g0=g0|~(ku^iR);g0=g0|(kJ^jz);g0=g0|kI;g0=g0|~k1;g1=kQ;g1=g1|~kU;g1=g1|~(k_^iw);g1=g1|kP;g1=g1|~(kW^kO);g1=g1|~kK;g1=g1|~kV;C2_M1.v=~g0|~g1;iR=gt^ji;ji=~gu&jt;k1=ji^gb;kE=ji^iR;kF=ji^iA;kH=ji^iN;kI=ji^j9;j9=(iR^kB)&(iQ^kF);ji=j9^kE;kB=ky^ji;kJ=kB^j2;kK=~kJ&~(kA^kI);kP=kK^kB;kQ=kv^iW^kK^ji;ji=(j9^ge)&~(kP^iY);kU=k7&(j9^iR^kD);j9=(g5&(kK^g4))^gg;kD=(k1&(kB^i_))^iw;kB=(~j0&~(kP^jm))^iK;
kK=(~(y8^kQ)&~j1)^iQ^kH;iQ=y2^(y1&kQ)^kJ;kJ=~gs&~j6;kP=kJ^kN;kQ=kJ^gb;kV=hp^kS;kS=~(kP^jr)&(kV^je);kW=kS^kV;kV=kP^kW;kY=kV^j2;k_=~(jw^kP^kT)&~kY;kT=kW^kJ^k_^iW;l0=(kS^ge)&~(kV^k_^iY);kS=~jc&(kN^y1^kT);l1=yk^(~kL&~(kW^kM));kM=(~g5&(k_^g4))^gg;kW=(kQ&~(kV^i_))^iw;kV=(~j1&~(y8^kT))^kP^k8;kP=(y1&kT)^y2^kY;g0=~iQ;g0=g0|~j9;g0=g0|~kD;g0=g0|kK;g0=g0|(ji^jz);g0=g0|~kB;g0=g0|(yk^kU);g1=~kP;g1=g1|kM;g1=g1|~kW;g1=g1|~kV;g1=g1|~(l0^kO);g1=g1|(kS^iK);g1=g1|l1;S15_M2.v=~g0|~g1;iQ=~hI&kc;j9=hH^k4;ji=~k4&yj;k4=yk^ji;kB=iQ^gb;
kD=iQ^j9;kK=gB^iG;gB=hv^kK;hv=hu^gB;iG=je^j9;kM=~yd&(ji^j8);j8=ye^kM;kP=kM^jf;kS=kM^jp;kT=kM^jM;kU=~(kM^iZ)&~iF;kV=kM^kU;kW=ji^kV;kY=kU^iG;k_=kW^j3;j3=kY&(iQ^kS);l0=j3^kD;l1=kV^l0;l2=l1^j2;l3=~l2&(k_^gW^iQ);l4=kU^l3^l0;l0=jK^l4;l5=(j3^ge)&(jl^l3^l1);l6=kU^ji^j4;ji=j9^l6;l7=~j8&(kM^gU^l0);l8=yk^(k4&(j3^ji));j3=(kB&(l1^iT))^iw;l1=(ho&~(l3^hA))^ht;l3=((hv^l4)&~j1)^iQ^kT;l4=hk^(gU&~l0)^l2;l0=i4^je;l2=~hG&~jD;l9=jn&~yj;la=yk^l9;lb=l2^gb;lc=l9^j4;j4=~yd&~(l9^jQ);jQ=ye^j4;ld=j4^jf;le=j4^l2;lf=le^ka;lg=(j4^iZ)&~iF;
iF=jn^lg;jn=i4^iF;lh=l9^lg;l9=j4^jn;lg=iF^l0;li=lg&~lf;lj=l2^li;lk=l9^lj;ll=lh^kj;kj=lk^j2;lm=jn^lc;lp=~kj&(gW^le^ll);le=lp^lk;lq=jK^lj^lp^jn;jK=(li^ge)&(le^jl);lj=yk^(~la&~(li^lm));li=(lb&~(lk^iT))^iw;lk=(~ho&~(lp^hA))^ht;lp=(~jQ&~(k9^le))^jP;le=((y8^lq)&~j1)^gd^lf;lf=(gU&~lq)^hk^kj;g0=l4;g0=g0|~l1;g0=g0|~j3;g0=g0|l3;g0=g0|~(l5^kP);g0=g0|(l7^jP);g0=g0|l8;g1=lf;g1=g1|lk;g1=g1|~li;g1=g1|~le;g1=g1|(jK^ld);g1=g1|~lp;g1=g1|lj;BP_XV_7.v=~g0|~g1;j3=hp^jj;jj=~gs&j6;j6=iI^jj;jK=iI^j3;kj=j6^jr;l1=j3^je;l3=~kj&l1;l4=jj^l3;
l5=jK^l4;l7=jk^jw;jk=l5^j2;jw=j3^jd;jd=(jj^gb)&~(l5^i_);jj=~jk&(l7^y1^j6);j6=jj^l5;l5=(l3^ge)&(j6^i8);l8=l4^jj^j3^k5;l4=yk^(iU&(l3^jw));l3=(~i3&~(jj^h_))^i5;jj=(~jg&~(j6^jT))^iK;j6=(~j1&(y8^l8))^gd^kj;kj=jk^(~y1&~l8)^h6;jk=~gu&~jt;jt=iR^jH;jH=iR^jJ;jJ=jA^jk^iA;l8=jt&jJ;le=jk^l8^iR;iR=jF^le;lf=iR^j2;li=(jk^gb)&(iR^i_);lj=jk^jG^gt^ga;jk=~lf&lj;lj=jk^iR;iR=(l8^ge)&(lj^i8);lk=jk^le^jE^k5;k5=yk^(~jv&~(l8^jH));l8=(i3&~(jk^h_))^i5;jk=(~jB&(lj^jT))^iK;le=((y8^lk)&~j1)^gd^jJ;jJ=h6^(~y1&~lk)^lf;g0=kj;g0=g0|l3;g0=g0|~(jd^iw);
g0=g0|~j6;g0=g0|~(l5^jh);g0=g0|jj;g0=g0|l4;g1=jJ;g1=g1|~l8;g1=g1|~(li^iw);g1=g1|le;g1=g1|(iR^jC);g1=g1|~jk;g1=g1|k5;C2_M2.v=~g0|~g1;iR=gf^gL;gL=yn^gQ;j6=ym^gH;jd=yn^gi;jj=hb^gC;jk=ym^gE;jJ=yn^gT;k5=gf^gl;gl=g6^k5;kj=yn^gx;l3=y0^jJ;l4=~yi&~l3;l5=~l4&yj;l8=gt^l4;le=gf^go;go=~y7&~(yn^g9);lf=y8^go;li=go^gI;lj=go^le;lk=yn^go;lp=he^lk;lq=lk^gS;lr=l4^lq;ls=~lr&~gu;lt=ls^gb;lu=lk^gp;lv=l4^lu;lw=~yd&~(l5^lv);lx=ls^lw;ly=lx^kj;lz=~(lw^g7)&~jd;lA=lz^l8;lB=~(lA^iR)&ly;lC=lB^lA;lA=lx^lC;lD=lA^li;lE=lx^l5^lz^gt^lj;lx=lD&~lE;
lz=lC^j6^ls^lx;lE=(lB^ge)&(jk^lx^lA);lB=(~lf&(y8^lz))^gd;lF=~(ye^lw)&(lz^y1^lw);lG=(yk^l5)&~(lp^l5^lC);l5=(g5&(lx^g4))^gg;lx=(lt&~(lA^jj))^gL;lA=(y1&~lz)^y2^lD;lz=~yi&l3;l3=lz&~yj;lC=hp^lz;lD=lz^lq;lH=~gs&lD;lI=lH^gb;lJ=lz^lu;lu=hp^lj;lK=~yd&(l3^lJ);lL=lH^lK;lM=lL^yn^hq;lN=(lK^g7)&~jd;lO=lN^lC;lP=~(lO^iR)&~lM;lQ=lP^lO;lO=lQ^lL;lR=lO^li;lS=lN^lu^l3^lL;lL=lR&~lS;lN=lQ^lH^lL;lS=j6^lN;lT=(~lf&(y8^lS))^lM;lM=(lP^ge)&(lN^lK^jk);lN=~(ye^lK)&~(y1^lK^lS);lP=~(yk^l3)&(l3^lQ^lp);l3=(~g5&(lL^g4))^gg;lL=(lI&(lO^jj))^gL;
lO=y2^(y1&~lS)^lR;g0=lA;g0=g0|~l5;g0=g0|lx;g0=g0|(ly^lB);g0=g0|~(lw^lE^gr);g0=g0|~(lF^gl);g0=g0|~(yk^lG);g1=lO;g1=g1|l3;g1=g1|lL;g1=g1|~(gd^lT);g1=g1|(lK^lM^gr);g1=g1|(lN^gl);g1=g1|~(yk^lP);S15_M3.v=~g0|~g1;l3=g3^k5;k5=g7^gC;gC=~yi&jJ;l5=j6^k6;lw=~gC&yj;lx=hu^j6;ly=ym^g_;lA=hH^gC;lB=yk^lw;lE=gC^lq;lF=~hI&~lE;lG=lF^gb;lK=lk^hC;lk=gC^lK;lL=~yd&~(lw^lk);lM=ye^lL;lN=lL^hm;lO=gc^yn^lL;lP=lF^lO;lQ=(lL^hb)&~jd;lR=lQ^lA;lS=lL^lR;lT=lR^iR;lU=~lT&lP;lV=lF^lU;lW=lS^lV;lX=lW^li;lY=lw^lL^hH^lQ;lQ=lY^lj;lY=lp^lw^lR;
lw=lX&(lF^gW^lQ);lZ=lw^lW;l_=lR^lx^lw^lV;lV=(lU^ge)&~(lZ^ly);m8=(~lf&~(y8^l_))^lP;lP=yk^(lB&~(lU^lY));lU=(lG&~(lW^k5))^gL;lW=(ho&~(lw^hA))^ht;lw=(~lM&~(lZ^l5))^l3;lZ=(gU&l_)^hk^lX;lX=~yi&~jJ;jJ=lX&~yj;l_=i4^lX;m9=yk^jJ;ma=lX^lq;lq=~hG&ma;mb=lq^gb;mc=lX^lK;lK=~yd&(jJ^mc);md=ye^lK;me=lK^hm;mg=i6^yn^lK;mh=lq^mg;mi=~(lK^hb)&~jd;mj=mi^l_;mk=mj^iR;ml=~mk&~mh;mn=lq^ml;mo=jJ^mi^i4^lK;mi=lj^mo;mo=lp^jJ^mj;jJ=lK^mj^mn;mp=jJ^li;mr=mp&(mi^gW^lq);ms=mr^jJ;mt=mr^mj^mn^lx;mn=(ml^ge)&~(ms^ly);mu=(~lf&~(y8^mt))^gd;
mv=yk^(~m9&(ml^mo));ml=(mb&(jJ^k5))^gL;jJ=(~ho&~(mr^hA))^ht;mr=(~md&(ms^l5))^l3;ms=(gU&mt)^hk^mp;g0=~lZ;g0=g0|~lW;g0=g0|lU;g0=g0|(gd^m8);g0=g0|(lV^lN);g0=g0|lw;g0=g0|~lP;g1=~ms;g1=g1|jJ;g1=g1|ml;g1=g1|~(mh^mu);g1=g1|~(mn^me);g1=g1|~mr;g1=g1|~mv;BP_XV_8.v=~g0|~g1;jJ=~lz&yj;lw=~gs&~lD;lz=hK^j6;lD=yk^jJ;lP=hZ^j6;lU=hb^hK^gD;gD=~yd&(jJ^lJ);lJ=ye^gD;lV=gD^gr;lW=(gD^g7)&~jd;lZ=lW^lC;lC=gD^lZ;m8=lZ^iR;mh=gD^jJ^lW^lu;lu=yn^gD^hq;gD=lw^lu;lW=~m8&~gD;ml=lw^lW;mn=lC^ml;mp=mn^li;mr=(lw^gb)&(mn^jj);ms=lZ^jJ^lp;jJ=mp&(mh^y1^lw);
lw=jJ^mn;mn=(lW^ge)&~(lU^lw);mt=ml^lZ^jJ^lP;ml=(~lf&~(y8^mt))^gD;gD=yk^(lD&~(lW^ms));lW=(~i3&~(jJ^h_))^i5;jJ=(~lJ&(lw^lz))^gl;lw=(~y1&mt)^h6^mp;mp=l4&~yj;l4=lr&~gu;lr=yk^mp;mt=~yd&~(mp^lv);lv=ye^mt;mu=mt^gr;mv=mt^kj;kj=l4^mv;mx=~(mt^g7)&~jd;my=mx^l8;l8=mt^my;mz=my^iR;mA=~mz&kj;mB=l4^mA;mC=l8^mB;mD=mC^li;mE=lp^mp^my;mF=gt^mp^mt^mx;mp=lj^mF;lj=(l4^gb)&~(mC^jj);mx=mD&(mp^y1^l4);l4=my^mx^mB;mB=mt^l4;mt=l4^lP;l4=(mA^ge)&~(lU^mB);lP=yk^(~lr&(mA^mE));mA=(i3&~(mx^h_))^i5;mx=(~lv&~(mB^lz))^gl;mB=(~lf&~(y8^mt))^gd^kj;
kj=mD^(~y1&mt)^h6;g0=~lw;g0=g0|lW;g0=g0|(mr^gL);g0=g0|~(gd^ml);g0=g0|(mn^lV);g0=g0|jJ;g0=g0|~gD;g1=~kj;g1=g1|~mA;g1=g1|(lj^gL);g1=g1|mB;g1=g1|~(l4^mu);g1=g1|~mx;g1=g1|~lP;C2_M3.v=~g0|~g1;gD=~ym&~yn;jJ=gD^gQ;kj=gD^gi;l4=gD^gN;gN=gD^gm;lj=yn^gD;lw=lj^gJ;lP=gE^lj;lW=gD^gT;ml=y1^l4;mn=gD^hq;mr=y0^lW;mt=~yi&mr;mx=~mt&yj;mA=hp^mt;mB=~y7&(gD^g9);mC=y8^mB;mD=mB^gI;mF=mB^gZ;gZ=gD^mB;mG=he^gZ;mH=gS^gZ;mI=mt^mH;mJ=~gs&~mI;mK=mJ^gb;mL=gp^gZ;mM=mt^mL;mN=~yd&(mx^mM);mO=mJ^mN;mP=mO^mn;mQ=(mN^g7)&~kj;mR=mQ^mA;mS=(mR^gM)&mP;
mT=mS^mR;mR=mO^mT;mU=mR^mD;mV=mx^mQ^hp^mO^mF;mO=mU&~mV;mQ=mO^mR;mV=(mS^ge)&(lP^mQ);mS=~(ye^mN)&(ml^mQ);mQ=mJ^mO^mT^l4;mW=(yk^mx)&(mT^mx^mG);mx=(g5&(mO^g4))^gg;mO=(mK&(mR^lw))^jJ;mR=(~mC&(y8^mQ))^gd^mP;mP=mU^y2^(y1&mQ);mQ=~yi&~mr;mr=mQ&~yj;mT=gt^mQ;mU=gD^gx;mX=mQ^mH;mY=mX&~gu;mZ=mY^gb;m_=mQ^mL;mL=~yd&~(mr^m_);n0=mY^mL;n1=n0^mU;n2=~(mL^g7)&~kj;n3=n2^mT;n4=(n3^gM)&~n1;n5=n4^n3;n3=n0^n5;n6=n3^mD;n7=gt^mF^mr^n2;n2=~(yk^mr)&~(mG^mr^n5);mr=n6&~(n0^n7);n0=(n4^ge)&(lP^mr^n3);n4=n5^mr^mY^l4;n5=~(ye^mL)&~(mL^y1^n4);
n7=(~g5&(mr^g4))^gg;mr=(mZ&~(n3^lw))^jJ;n3=(~mC&(y8^n4))^gd^n1;n1=y2^(y1&n4)^n6;g0=mP;g0=g0|mx;g0=g0|~mO;g0=g0|mR;g0=g0|(gr^mN^mV);g0=g0|~(mS^gN);g0=g0|(yk^mW);g1=n1;g1=g1|~n7;g1=g1|~mr;g1=g1|~n3;g1=g1|~(gr^mL^n0);g1=g1|(n5^gN);g1=g1|(yk^n2);S15_M4.v=~g0|~g1;mr=gD^gq;mx=lj^hE;mL=~yi&~lW;mN=~mL&yj;mO=lj^g_;mP=hu^l4;mR=i4^mL;mS=yk^mN;mV=gD^i6;mW=mL^mH;n0=~hG&~mW;n1=n0^gb;n2=hC^gZ;gZ=mL^n2;n3=~yd&(mN^gZ);n4=ye^n3;n5=n3^hm;n6=n3^mV;n7=n0^n6;n8=~(n3^hb)&~kj;n9=n8^mR;nc=n3^n9;nd=n9^gM;ng=nd&n7;nh=n0^ng;ni=nc^nh;nj=ni^mD;
nl=i4^n3^mN^n8;n8=mF^nl;nl=mN^n9^mG;mN=nj&(gW^n0^n8);no=nh^mP^mN^n9;nh=(ng^ge)&~(mN^ni^mO);nq=(~mC&~(y8^no))^gd;nr=~n4&~(no^n3^gU);ns=yk^(mS&(ng^nl));ng=(n1&(ni^mx))^jJ;ni=(ho&~(mN^hA))^ht;mN=(gU&~no)^hk^nj;nj=~yi&lW;lW=nj&~yj;no=hH^nj;nt=yk^lW;nu=gD^gc;gD=nj^mH;mH=~hI&gD;nv=mH^gb;nx=nj^n2;n2=~yd&~(lW^nx);ny=ye^n2;nz=n2^hm;nA=n2^nu;nB=mH^nA;nC=(n2^hb)&~kj;nD=nC^no;nE=n2^nD;nF=nD^gM;nG=nF&~nB;nH=mH^nG;nI=nE^nH;nJ=nI^mD;nK=hH^nC^lW^n2;nC=mF^nK;nK=nJ&(nC^gW^mH);nL=nD^nK^nH;nH=nL^mP;nM=(nG^ge)&~(nL^n2^mO);nL=lW^nD^mG;
lW=(~mC&~(y8^nH))^nB;nB=~ny&(gU^n2^nH);nN=yk^(~nt&~(nG^nL));nG=(nv&~(nI^mx))^jJ;nI=(~ho&~(nK^hA))^ht;nK=nJ^(gU&~nH)^hk;g0=~mN;g0=g0|ni;g0=g0|~ng;g0=g0|(n7^nq);g0=g0|~(nh^n5);g0=g0|(nr^mr);g0=g0|ns;g1=~nK;g1=g1|~nI;g1=g1|~nG;g1=g1|~(gd^lW);g1=g1|(nM^nz);g1=g1|~(nB^mr);g1=g1|nN;BP_XV_9.v=~g0|~g1;lW=hK^l4;mN=~mQ&yj;mQ=~mX&~gu;mX=lj^i9;lj=mB^il;il=yk^mN;mB=y1^lW;n7=~yd&~(mN^m_);m_=ye^n7;ng=n7^gr;nh=n7^mU;mU=mQ^nh;ni=~(n7^g7)&~kj;nq=ni^mT;mT=n7^nq;nr=nq^gM;ns=nr&~mU;nB=mQ^ns;nG=mT^nB;nH=nG^mD;nI=mN^ni^gt^n7;
n7=(mQ^gb)&~(nG^lw);ni=nH&(mQ^nI^lj);mQ=ni^nG;nG=(ns^ge)&~(mX^mQ);nJ=nq^mN^mG;mN=ni^nB^nq^mB;nB=(~mC&~(y8^mN))^gd;nK=yk^(il&(ns^nJ));ns=(~i3&~(ni^h_))^i5;ni=(~m_&(mQ^lW))^gN;mQ=nH^(~y1&~mN)^h6;mN=mt&~yj;mt=~gs&mI;mI=yk^mN;nH=~yd&(mN^mM);mM=ye^nH;nM=nH^gr;nN=nH^mn;mn=mt^nN;nO=(nH^g7)&~kj;nP=nO^mA;mA=nH^nP;nQ=nP^gM;nR=nQ&mn;nS=mt^nR;nT=mA^nS;nU=nT^mD;nV=hp^nH^mN^nO;nH=(mt^gb)&(nT^lw);nO=nU&(nV^mt^lj);mt=nO^nT;nT=mB^nO^nS^nP;mB=(nR^ge)&~(mX^mt);nS=mN^nP^mG;mN=yk^(~mI&~(nR^nS));nR=(i3&~(nO^h_))^i5;nO=(~mM&~(mt^lW))^gN;
mt=(~mC&~(y8^nT))^gd^mn;mn=(~y1&~nT)^h6^nU;g0=~mQ;g0=g0|~ns;g0=g0|~(n7^jJ);g0=g0|~(mU^nB);g0=g0|~(nG^ng);g0=g0|ni;g0=g0|nK;g1=~mn;g1=g1|nR;g1=g1|~(nH^jJ);g1=g1|mt;g1=g1|(mB^nM);g1=g1|~nO;g1=g1|mN;C2_M4.v=~g0|~g1;mn=~yn&gV;gV=mn^gQ;mt=mn^gz;gz=mn^gG;gG=y1^mt;mB=mn^hq;mN=yo^mn;mQ=mN^gA;gA=mN^gh;gh=mn^g8;mU=~yi&~gh;n7=hp^mU;ni=~mU&yj;ns=yk^ni;nB=mN^iX;iX=g3^nB;g3=~y7&~(mn^g9);nG=y8^g3;nH=g3^gI;nK=g3^iV;iV=mn^g3;nO=he^iV;nR=iV^gS;nT=mU^nR;nU=~gs&nT;nW=hp^nK;nX=nU^gb;nY=nU^n7;nZ=iV^gp;n_=mU^nZ;o0=nU^nW;o2=~yd&~(ni^n_);
o3=ye^o2;o4=o2^gy;o5=o2^nU^mB;o6=(o2^gv)&gA;o7=o2^o6;o8=ni^o7;o9=o6^je;oa=nO^ni^o6;ni=o5&~(n7^o9);ob=ni^nY;oc=o7^ob;od=oc^nH;oe=~od&~(o8^o0);of=oe^oc;og=oe^ob^o6^mt;ob=(ni^ge)&~(of^gz);oh=(~nG&~(y8^og))^gd;oi=ns&~(oa^ni^n7);ni=(g5&(oe^g4))^gg;oe=(nX&~(oc^iX))^gV;oc=(~o3&~(gG^of))^mQ;of=od^y2^(y1&~og);od=~yi&gh;gh=mn^gx;og=od&~yj;oj=od^nR;ol=~oj&~gu;om=yk^og;on=gt^nK;oo=ol^gb;op=od^nZ;nZ=og^nO;oq=~yd&(og^op);os=ol^oq;ot=ye^oq;ou=oq^gy;ov=os^gh;ow=~(oq^gv)&gA;ox=od^ow;oy=og^ow;og=gt^ox;ow=~ov&~(og^je);oz=ow^og;
og=oz^os;oA=og^nH;oB=~oA&~(oy^os^on);os=oB^og;oC=(ow^ge)&~(os^gz);ow=ol^oB^oz^mt;oD=yk^(~om&(oz^nZ));oz=(~g5&(oB^g4))^gg;oB=(oo&(og^iX))^gV;og=(~ot&(os^gG))^mQ;os=(~nG&~(y8^ow))^gd^ov;ov=oA^y2^(y1&~ow);g0=~of;g0=g0|ni;g0=g0|oe;g0=g0|(o5^oh);g0=g0|(ob^o4);g0=g0|oc;g0=g0|~(yk^oi);g1=~ov;g1=g1|~oz;g1=g1|oB;g1=g1|~os;g1=g1|~(oC^ou);g1=g1|~og;g1=g1|~oD;S15_M5.v=~g0|~g1;ni=mN^jO;jO=g6^nB;g6=hu^gz;mN=mn^i6;nB=hu^mt;o5=mn^gT;ob=~yi&o5;oc=~ob&yj;oe=ob^nR;of=~hG&oe;og=yk^oc;oh=of^gb;oi=iV^hC;iV=ob^oi;os=oc^nO;
ov=~yd&~(oc^iV);ow=ye^ov;oz=ov^jf;oA=ov^mN;oB=of^oA;oC=~(ov^iZ)&gA;oD=ob^oC;oE=i4^oD;oF=oC^oc^ov;oc=ov^oE;oC=oD^l0;oG=oB&~oC;oH=of^oG;oI=oc^oH;oJ=oI^nH;oK=oE^os;oL=nK^i4^oF;oM=~oJ&(oL^gW^of);oN=oE^oH^oM^nB;oH=(oG^ge)&(oI^oM^g6);oO=~ow&(ov^gU^oN);oP=yk^(og&~(oG^oK));oG=(oh&~(oI^jO))^gV;oI=(ho&~(oM^hA))^ht;oM=oJ^(gU&oN)^hk;oJ=(~nG&(y8^oN))^gd^oB;oB=mt^k6;oN=~yi&~o5;o5=oN&~yj;oQ=oN^nR;nR=~hI&~oQ;oR=yk^o5;oS=nR^gb;oT=hH^nK;oU=oN^oi;oi=o5^nO;oV=~yd&(o5^oU);oW=ye^oV;oX=oV^jf;oY=gc^mn^oV;oZ=nR^oY;o_=(oV^iZ)&gA;p0=oN^o_;
p1=hH^p0;p2=oV^p1;p3=p0^jo;p4=~oZ&~p3;p5=nR^p4;p6=p2^p5;p7=p6^nH;p8=p1^oi;p9=oV^o5^o_;o5=p9^oT;o_=~p7&(o5^gW^nR);pa=o_^p6;pb=p5^nB^o_^p1;p5=(p4^ge)&(pa^g6);pc=(~nG&(y8^pb))^oZ;oZ=yk^(~oR&(p4^p8));p4=(oS&(p6^jO))^gV;p6=(~ho&~(o_^hA))^ht;o_=(~oW&~(pa^oB))^ni;pa=(gU&pb)^hk^p7;g0=oM;g0=g0|oI;g0=g0|oG;g0=g0|oJ;g0=g0|~(oH^oz);g0=g0|~(oO^ni);g0=g0|~oP;g1=pa;g1=g1|~p6;g1=g1|p4;g1=g1|~(gd^pc);g1=g1|(p5^oX);g1=g1|o_;g1=g1|~oZ;BP_XV_10.v=~g0|~g1;oG=mn^iz;iz=hK^mt;oH=~od&yj;oI=hZ^mt;oJ=oj&~gu;oM=yk^oH;oO=oH^nO;oP=~yd&(oH^op);
op=ye^oP;oZ=oP^gy;o_=oP^oJ;p4=o_^gh;p5=~(oP^gv)&gA;p6=od^p5;od=gt^p6;p7=oH^p5;oH=oP^od;p5=od^je;pa=~p4&~p5;pb=oJ^pa;pc=oH^pb;pd=p7^on;pe=pc^nH;pf=od^oO;pg=(oJ^gb)&(pc^iX);oJ=~pe&(o_^y1^pd);o_=oJ^pc;pc=oI^od^oJ^pb;pb=(pa^ge)&(o_^oG);pi=(~nG&(y8^pc))^p4;p4=yk^(oM&~(pa^pf));pa=(~i3&~(oJ^h_))^i5;oJ=(~op&~(o_^iz))^mQ;o_=h6^(~y1&pc)^pe;pc=~gs&~nT;pe=mU&~yj;pj=g3^km;g3=yk^pe;km=mn^k2;pl=~yd&~(pe^n_);n_=ye^pl;pn=pl^gy;gy=pl^mB;po=pl^km;pp=(pl^gv)&gA;gv=pl^pp;pq=pe^gv;ps=pp^je;pt=n7^ps;pu=(pc^gy)&~pt;pv=pc^pu^n7;pw=gv^pv;
px=pw^nH;py=(pc^gb)&~(pw^iX);pz=hp^pq^pc^pj;pA=~px&pz;pz=pA^pw;pw=pp^pA^pv^oI;pv=(pu^ge)&(pz^oG);pB=pp^pe^nO;pe=n7^pB;n7=pc^(~nG&(y8^pw));pc=yk^(~g3&(pu^pe));pu=(i3&~(pA^h_))^i5;pA=(~n_&(pz^iz))^mQ;pz=(~y1&pw)^h6^px;g0=o_;g0=g0|~pa;g0=g0|(pg^gV);g0=g0|~(gd^pi);g0=g0|~(pb^oZ);g0=g0|~oJ;g0=g0|~p4;g1=pz;g1=g1|pu;g1=g1|(py^gV);g1=g1|(po^n7);g1=g1|(pv^pn);g1=g1|pA;g1=g1|~pc;C2_M5.v=~g0|~g1;n7=~gs&~oj;oJ=n7^oP;o_=n7^gb;p4=hp^p6;p6=(oJ^mB)&(p4^je);pa=p6^p4;p4=pa^oJ;pb=p4^nH;pc=~pb&~(oJ^p7^nW);p7=pc^p4;pg=pc^pa^n7^mt;
pi=(p6^ge)&(p7^gz);p6=(~nG&(y8^pg))^oJ;oJ=yk^(oM&~(pa^oO));oO=(~g5&(pc^g4))^gg;pa=(o_&(p4^iX))^gV;p4=(~op&~(p7^gG))^mQ;p7=pb^y2^(y1&pg);pb=nT&~gu;pc=gt^mU;mU=pb^gb;pg=pb^pc;pu=pb^on;on=pl^pb^gh;pl=~on&(pc^ps);ps=pl^pg;pv=gv^ps;pw=pv^nH;px=~pw&~(pq^pu);py=px^pv;pz=px^pp^ps^mt;ps=(pl^ge)&(py^gz);pA=(~nG&(y8^pz))^gd;pC=~g3&(pB^pl^pc);pl=(g5&(px^g4))^gg;px=(mU&~(pv^iX))^gV;pv=(~n_&(py^gG))^mQ;py=(y1&pz)^y2^pw;g0=~p7;g0=g0|oO;g0=g0|pa;g0=g0|(km^p6);g0=g0|~(pi^oZ);g0=g0|p4;g0=g0|oJ;g1=~py;g1=g1|~pl;g1=g1|px;
g1=g1|~(on^pA);g1=g1|(ps^pn);g1=g1|~pv;g1=g1|(yk^pC);S15_M6.v=~g0|~g1;on=~hG&~oQ;oJ=~oN&yj;oO=yk^oJ;p4=i4^on;p6=on^gb;p7=on^mN;pa=oJ^nO;pi=~yd&(oJ^oU);oU=ye^pi;pl=pi^jf;ps=pi^p7;pv=(pi^iZ)&gA;pw=oN^pv;oN=i4^pw;px=pi^oN;py=pw^l0;pz=ps&py;pA=on^pz;pB=px^pA;pC=pB^nH;pD=oN^pa;pE=nK^pi^oJ^pv;nK=~pC&(pE^gW^p4);oJ=nK^pB;pv=nB^nK^pA^oN;pA=(pz^ge)&~(oJ^g6);pF=yk^(oO&~(pz^pD));pz=(p6&(pB^jO))^gV;pB=(~ho&~(nK^hA))^ht;nK=(~oU&(oB^oJ))^ni;oJ=(~nG&~(y8^pv))^gd^ps;ps=(gU&~pv)^hk^pC;pv=~hI&oe;pC=ob&~yj;pG=yk^pC;pH=pv^gb;pI=pC^nO;
nO=~yd&~(pC^iV);iV=ye^nO;pJ=nO^jf;jf=mn^nO^gc;pK=pv^jf;pL=~(nO^iZ)&gA;gA=ob^pL;iZ=hH^gA;ob=nO^iZ;pM=gA^jo;pN=~pK&pM;pO=pv^pN;pP=ob^pO;pQ=pP^nH;pR=iZ^pI;pS=nO^pC^pL;pC=oT^pS;oT=~pQ&(pv^gW^pC);pL=oT^pP;pT=oT^iZ^pO^nB;nB=(pN^ge)&~(pL^g6);pO=(~nG&~(y8^pT))^gd;pU=yk^(~pG&(pN^pR));pN=(pH&~(pP^jO))^gV;pP=(ho&~(oT^hA))^ht;oT=(~iV&~(pL^oB))^ni;pL=(gU&~pT)^hk^pQ;g0=ps;g0=g0|pB;g0=g0|pz;g0=g0|oJ;g0=g0|(pA^pl);g0=g0|~nK;g0=g0|pF;g1=pL;g1=g1|~pP;g1=g1|pN;g1=g1|~(pK^pO);g1=g1|~(nB^pJ);g1=g1|oT;g1=g1|pU;BP_XV_11.v=~g0|~g1;
nB=~nT&~gu;nK=o2^gh;nT=pc^o9;o9=pc^oa;oa=o2^mn^iM;iM=~(nB^nK)&nT;o2=nB^iM^pc;oJ=o7^o2;oT=oJ^nH;pc=(nB^gb)&~(oJ^iX);ps=o8^gt^nB^pj;pz=~oT&ps;ps=pz^oJ;oJ=(iM^ge)&~(ps^oG);pA=pz^oI^o6^o2;o2=(~nG&~(y8^pA))^oa;pB=yk^(ns&~(iM^o9));iM=(i3&~(pz^h_))^i5;pz=(~o3&~(ps^iz))^mQ;ps=(~y1&~pA)^h6^oT;oT=hp^ox;ox=~gs&oj;oj=oq^ox;pA=oq^oT;pF=oT^je;je=oy^nW;nW=oT^nZ;nZ=(oj^mB)&pF;oy=ox^nZ;pK=pA^oy;pL=pK^nH;pN=(ox^gb)&(pK^iX);ox=~pL&(je^y1^oj);pO=ox^pK;pK=oI^oy^ox^oT;oy=(nZ^ge)&~(oG^pO);oI=(~nG&~(y8^pK))^km;km=yk^(~om&(nZ^nW));
nZ=(~i3&~(ox^h_))^i5;ox=(~ot&(iz^pO))^mQ;pO=(~y1&~pK)^h6^pL;g0=ps;g0=g0|~iM;g0=g0|(pc^gV);g0=g0|~(nB^o2);g0=g0|(oJ^o4);g0=g0|~pz;g0=g0|pB;g1=pO;g1=g1|nZ;g1=g1|(pN^gV);g1=g1|(oj^oI);g1=g1|~(oy^ou);g1=g1|ox;g1=g1|km;C2_M6.v=~g0|~g1;iM=~y7&g9;g9=y8^iM;km=iM^gI;gI=iM^he;he=gf^gH;gH=gf^gJ;gJ=~yi&~g8;nB=iM^le;le=~gJ&yj;nZ=iM^gS;gS=gf^gE;gE=y1^he;o2=hp^gJ;oj=gJ^nZ;ox=~gs&oj;oy=ox^gb;oI=iM^gp;gp=gJ^oI;oJ=~yd&~(le^gp);pc=ox^oJ;ps=(oJ^g7)&gi;pz=ps^o2;pB=~(pz^iR)&(pc^hq);pK=pB^pz;pz=pK^pc;pL=pz^km;pN=ps^hp^nB^le^pc;ps=pL&~pN;
pN=ps^pz;pO=ox^he^ps^pK;pP=(pB^ge)&~(gS^pN);pB=~(ye^oJ)&(gE^pN);pN=(~g9&~(y8^pO))^pc;pc=(yk^le)&(le^pK^gI);le=(oy&~(pz^gH))^gQ;pz=(~g5&(ps^g4))^gg;ps=y2^(y1&~pO)^pL;pK=~yi&g8;g8=pK&~yj;pL=gt^pK;pO=pK^nZ;pQ=~pO&~gu;pT=pQ^gb;pU=pK^oI;oI=~yd&(g8^pU);pV=pQ^oI;pW=pV^gx;pX=~(oI^g7)&gi;pY=pX^pL;pZ=~(pY^iR)&~pW;p_=pZ^pY;pY=p_^pV;r3=pY^km;r4=pX^nB^g8^pV;pV=r3&~(gt^r4);pX=(pZ^ge)&~(gS^pV^pY);pZ=p_^pQ^pV^he;r4=~(ye^oI)&~(pZ^y1^oI);r5=~(yk^g8)&~(p_^g8^gI);g8=(pT&(pY^gH))^gQ;pY=(g5&(pV^g4))^gg;pV=(~g9&~(y8^pZ))^gd^pW;
pW=y2^(y1&~pZ)^r3;g0=ps;g0=g0|pz;g0=g0|~le;g0=g0|(k2^pN);g0=g0|(oJ^pP^gr);g0=g0|(pB^gm);g0=g0|~(yk^pc);g1=pW;g1=g1|~pY;g1=g1|~g8;g1=g1|~pV;g1=g1|~(oI^pX^gr);g1=g1|~(r4^gm);g1=g1|~(yk^r5);S15_M7.v=~g0|~g1;g8=gf^hE;hE=~yi&gT;le=~hE&yj;oI=gf^g_;g_=gW^nB;oJ=i4^hE;pc=yk^le;ps=hE^nZ;pz=~hG&ps;pB=pz^gb;pN=iM^hC;hC=yn^lx;pP=hE^pN;pV=~yd&~(le^pP);pW=ye^pV;pX=pV^pz;pY=pV^hm;pZ=pX^i6;p_=~(pV^hb)&gi;r3=p_^oJ;r4=pV^r3;r5=r3^iR;r6=~r5&pZ;r7=pz^r6;r8=r7^r4;r9=r8^km;ra=le^i4^p_;p_=le^r3^gI;le=r9&(ra^pX^g_);pX=le^r8;rb=r7^hC^le^r3;
r7=(r6^ge)&(oI^pX);rd=~pW&~(l5^yn^pX);pX=yk^(pc&(r6^p_));r6=(pB&~(r8^g8))^gQ;r8=(~ho&~(le^hA))^ht;le=(~g9&(y8^rb))^gd^pZ;pZ=hk^(gU&rb)^r9;r9=~yi&~gT;gT=r9&~yj;rb=hH^r9;re=yk^gT;rf=r9^nZ;nZ=~hI&~rf;rg=nZ^gb;rh=r9^pN;pN=~yd&(gT^rh);ri=pN^nZ;rj=ye^pN;rk=pN^hm;rl=(pN^hb)&gi;rn=rl^rb;ro=pN^rn;rp=rn^iR;rq=nB^gT^hH^rl;rl=~rp&~(ri^gc);rr=nZ^rl;rs=rr^ro;rt=km^rs;ru=rn^gT^gI;gT=rt&(ri^gW^rq);rv=rn^gT^rr;rr=rv^hC;hC=(rl^ge)&(oI^pN^rv);rv=~rj&(rr^pN^gU);rw=(~g9&(y8^rr))^js;rx=yk^(~re&~(rl^ru));rl=(rg&(g8^rs))^gQ;
rs=(ho&~(gT^hA))^ht;gT=hk^(gU&rr)^rt;g0=~pZ;g0=g0|r8;g0=g0|~r6;g0=g0|le;g0=g0|~(r7^pY);g0=g0|~(rd^gq);g0=g0|~pX;g1=~gT;g1=g1|~rs;g1=g1|~rl;g1=g1|~(ri^rw);g1=g1|(hC^rk);g1=g1|(rv^gq);g1=g1|~rx;BP_XV_12.v=~g0|~g1;gT=~pK&yj;ho=gf^i9;ht=pO&~gu;gu=hK^he;hC=yk^gT;i9=gf^gY;gf=iM^i9;gY=~yd&(gT^pU);iM=ye^gY;le=gY^ht;pK=le^gx;pO=gY^gr;pU=~(gY^g7)&gi;pX=pU^pL;pL=gY^pX;pZ=pX^iR;r6=~pZ&~pK;r7=ht^r6;r8=pL^r7;rd=he^pX;ri=r8^km;rl=gt^gT^pU;gt=(ht^gb)&(r8^gH);ht=ri&(le^rl^gf);le=ht^r8;pU=ht^r7^hZ^rd;r7=(r6^ge)&(ho^le);r8=pX^gT^gI;
gT=yk^(hC&(r6^r8));pX=(i3&~(ht^h_))^i5;ht=(~iM&(gu^le))^gm;le=(~g9&(y8^pU))^gd^pK;pK=(~y1&pU)^h6^ri;pU=gJ&~yj;gJ=~gs&~oj;gs=yk^pU;oj=~yd&~(pU^gp);gp=oj^gJ;r6=ye^oj;ri=oj^gr;gr=(oj^g7)&gi;g7=gr^o2;o2=gr^hp^pU;gr=oj^g7;hp=g7^iR;rr=he^g7;rs=gI^pU^g7;g7=~hp&(gp^hq);pU=gJ^g7;rt=gr^pU;rv=rt^km;rw=(gJ^gb)&~(rt^gH);gJ=rv&(o2^gp^gf);rx=pU^gJ^rr;pU=hZ^rx;hZ=(g7^ge)&(rt^gJ^ho);rt=~r6&~(hK^oj^rx);rx=(~g9&(y8^pU))^gp;gp=yk^(~gs&~(g7^rs));g7=(~i3&~(gJ^h_))^i5;gJ=rv^(~y1&pU)^h6;g0=~pK;g0=g0|~pX;g0=g0|~(gt^gQ);g0=g0|~le;
g0=g0|~(r7^pO);g0=g0|~ht;g0=g0|~gT;g1=~gJ;g1=g1|g7;g1=g1|~(rw^gQ);g1=g1|(k2^rx);g1=g1|(hZ^ri);g1=g1|(rt^gm);g1=g1|~gp;C2_M7.v=~g0|~g1;g7=~hI&~hQ;gp=y8^gO;gt=g7^hY;gJ=~i2&~gt;gT=g7^gJ;ht=i1^gT;hQ=ht^h4;hY=(g7^gb)&(ht^hF);ht=hQ&~(g7^hM);g7=ht^gT^i0;gT=g7^gP;hM=(gJ^ge)&~(gF^hV^g7);hZ=(~(g7^gp)&~h3)^gt;g7=~hW&(gT^y0^hV);gt=yk^(hO&~(gJ^i7));gJ=(~hg&(ht^g4))^hj;ht=hQ^(gU&gT)^h6;gT=~hG&id;hO=gT^ik;hQ=~iq&hO;hV=gT^hQ;hW=ip^hV;i0=hW^h4;i1=(gT^gb)&~(hW^hF);hW=i0&~(gT^im);gT=io^hW^hV;hV=gT^gP;gP=(hQ^ge)&~(gT^hT^gF);
gF=(~(gT^gp)&~h3)^gd;gp=~ii&~(hT^y0^hV);gT=yk^(~ic&(hQ^iy));hQ=(hg&(hW^g4))^hj;hT=(gU&hV)^h6^i0;g0=ht;g0=g0|~gJ;g0=g0|(hY^gR);g0=g0|~(gd^hZ);g0=g0|(hM^hX);g0=g0|(g7^hB);g0=g0|gt;g1=hT;g1=g1|hQ;g1=g1|(i1^gR);g1=g1|(hO^gF);g1=g1|~(gP^ij);g1=g1|~(gp^hB);g1=g1|gT;S15_M8.v=~g0|~g1;g7=hn^g5;g5=gU^hk;gp=hn^gg;gg=y1^hu;gt=y8^hu;gF=hx^iu;gJ=~iv&gF;gP=hx^gJ;gT=hr^gP;hk=gO^gg;hn=gW^h5;h5=gT^h4;hr=h5&(ix^hx^hn);ht=hr^gT;hx=iC^hr^gP;gP=(gJ^ge)&(ht^hD);hM=(~y1&~(k6^hx))^h5;h5=yk^(hw&~(gJ^iE));gJ=(hy&~(gT^gK))^gR;
gT=(g7&~(hr^hA))^gp;hr=(~hz&(ht^hk))^gn;ht=((gt^hx)&~h3)^gd^gF;gF=h9^iH;hw=~iJ&~gF;hx=h9^hw;hy=gX^hx;gX=hy^h4;hz=(iL^h9^hn)&gX;h9=hz^hy;hn=iP^hz^hx;hx=(hw^ge)&(h9^hD);hD=(~h3&(gt^hn))^gd;hO=yk^(~h8&(hw^iO));h8=(ha&(hy^gK))^gR;gK=(~g7&~(hz^hA))^gp;ha=(~hd&~(h9^hk))^gn;gn=(~y1&~(k6^hn))^g5^gX;g0=~(g5^hM);g0=g0|gT;g0=g0|gJ;g0=g0|ht;g0=g0|(gP^it);g0=g0|hr;g0=g0|h5;g1=~gn;g1=g1|~gK;g1=g1|h8;g1=g1|~(gF^hD);g1=g1|~(hx^iD);g1=g1|~ha;g1=g1|hO;BP_XV_13.v=~g0|~g1;gn=y1^y8;gF=hK^hg;gJ=hK^hj;gK=~hJ&yj;gP=hK^gO;gO=~yd&~(gK^ih);
gT=h7^gO;gX=~(gO^hb)&gj;h5=gX^ib;h8=g2^gT^i6;g2=~(h5^gM)&h8;h9=g2^h5;h5=gT^h9;ha=h5^h4;hd=i4^gX^gT^gK^ir;gT=ha&hd;gX=(g2^ge)&(h5^gT^ia);g2=h9^gP^h7^gT;h7=(yk^gK)&~(h9^gK^hf);gK=((gn^g2)&~h3)^gd;h9=~(ye^gO)&(y0^gO^g2);hd=(ig&~(h5^hF))^gR;h5=(gF&~(gT^h_))^gJ;gT=ha^y2^(~gU&g2);g2=hL&~yj;ha=~yd&(g2^hU);hk=hR^ha;hn=hk^hP;hr=(ha^hb)&gj;gj=hr^hN;ht=~(gj^gM)&~hn;hw=ht^gj;gj=hk^hw;hx=gj^h4;h4=ir^hk^hH^g2;hk=hx&(hr^h4);h4=hk^gP^hR^hw;gP=(ht^ge)&(ia^hk^gj);hr=~(yk^g2)&(hf^g2^hw);g2=~(ye^ha)&~(y0^ha^h4);hf=(hS&(gj^hF))^gR;
gj=(~gF&~(hk^h_))^gJ;gR=((gn^h4)&~h3)^gd^hn;h3=hx^y2^(~gU&h4);g0=gT;g0=g0|h5;g0=g0|hd;g0=g0|(h8^gK);g0=g0|~(gO^gX^hm);g0=g0|~(h9^hB);g0=g0|(yk^h7);g1=h3;g1=g1|~gj;g1=g1|hf;g1=g1|~gR;g1=g1|(ha^gP^hm);g1=g1|(g2^hB);g1=g1|(yk^hr);C2_M8.v=~g0|~g1;g2=~hI&jD;gj=g2^jS;gK=y0^jS;gO=gj^jp;gP=jW&~gO;gR=g2^gP;gT=jq^gR;gX=gT^j2;h3=(g2^gb)&~(gT^iT);g2=~gX&~(gj^j_);gj=jY^g2^gR;gR=gj^jm;gT=((gj^gB)&~j1)^gd;h4=(gP^ge)&(gj^jS^iY);gj=yk^(jL&(gP^k0));gP=(~hg&(g2^g4))^hj;g2=(~jU&~(gK^gR))^jP;h5=h6^(gU&~gR)^gX;gR=~hG&~kc;gX=y0^iB;
h7=ka^gR^iB;h8=ks&h7;h9=gR^h8^gk;ha=ko^h9;hd=ha^j2;hf=(gR^gb)&(ha^iT);hk=~hd&~(gR^kx);gR=hk^kn^h9;h9=gR^jm;hn=((gR^gB)&~j1)^h7;gR=(h8^ge)&(ha^hk^iY);h7=yk^(~kd&~(h8^kb));h8=(hg&(hk^g4))^hj;ha=(~kk&(gX^h9))^jP;hk=h6^(gU&~h9)^hd;g0=~h5;g0=g0|~gP;g0=g0|~(h3^iw);g0=g0|~(gO^gT);g0=g0|(h4^jV);g0=g0|~g2;g0=g0|~gj;g1=~hk;g1=g1|h8;g1=g1|~(hf^iw);g1=g1|(gd^hn);g1=g1|~(gR^kl);g1=g1|ha;g1=g1|~h7;S15_M9.v=~g0|~g1;g2=iW^gg;gj=kC&(ju^kt);gO=gj^jy;gP=ky^gO;gR=gP^j2;gT=~gR&(gW^kA^jb);h3=gT^gP;h4=gO^kv^gT;gO=(gj^ge)&~(h3^jl);
h5=(~y1&(h4^k9))^gR;gR=yk^(k7&(gj^k3));gj=(jx&(gP^i_))^iw;gP=(g7&~(gT^hA))^gp;gT=(~j0&~(h3^g2))^iK;h3=(~(h4^hv)&~j1)^ju^ku;h4=j7^kN;h7=kR&~(h4^iA);h8=j7^h7;h9=h8^kG;ha=h9^j2;hd=(gW^h4^kX)&~ha;hf=iS^hd^h8;h8=kN^hf;hk=(~y1&(hf^k9))^g5;hn=(h7^ge)&~(h8^jl);hr=(~j1&~(hf^hv))^iN;hf=yk^(~kL&~(h7^kZ));h7=(ja&~(h9^i_))^iw;h9=(~g7&~(hd^hA))^gp;hd=(~jc&(h8^g2))^iK;g0=g5^h5;g0=g0|gP;g0=g0|~gj;g0=g0|h3;g0=g0|(gO^jz);g0=g0|~gT;g0=g0|~gR;g1=ha^hk;g1=g1|~h9;g1=g1|~h7;g1=g1|~(h4^hr);g1=g1|~(hn^kO);g1=g1|hd;g1=g1|~hf;
BP_XV_14.v=~g0|~g1;gj=y0^kM;gO=i4^ga;gP=kM^kh;gR=(kU^kg)&gP;gT=gR^kf;h3=kV^gT;h4=h3^j2;h5=~h4&(j5^kW^gO);h7=kU^jT^h5^gT;gT=(gR^ge)&~(h5^h3^i8);h8=(~(gn^h7)&~j1)^gP;gP=k4&(gk^gR^l6);gk=(ke&(h3^iT))^iw;gR=(gF&~(h5^h_))^gJ;h3=(~j8&~(gj^h7))^jP;h5=h4^y2^(~gU&~h7);h4=j4^jI;h7=y0^j4;h9=h4^jp;ha=hH^ga;ga=(iF^jo)&~h9;hd=ga^hH^iF;hf=h4^hd;hk=hf^j2;hn=~hk&(lh^h4^ha);h4=(ga^ge)&~(hn^hf^i8);ga=hn^jI^hd^jT;hr=(~(gn^ga)&~j1)^gd;ht=yk^(~la&~(hd^lc));hd=(jN&~(hf^iT))^iw;hf=(~gF&~(hn^h_))^gJ;hn=(~jQ&(h7^ga))^jP;hw=y2^(~gU&~ga)^hk;
g0=~h5;g0=g0|gR;g0=g0|~gk;g0=g0|(gd^h8);g0=g0|~(gT^kP);g0=g0|h3;g0=g0|~(yk^gP);g1=~hw;g1=g1|~hf;g1=g1|~hd;g1=g1|~(h9^hr);g1=g1|(h4^ld);g1=g1|~hn;g1=g1|~ht;C2_M9.v=~g0|~g1;ga=~hI&~kc;gk=~kY&~(ga^kS);gP=ga^gk^j9;gR=kV^gP;gT=gR^j2;h3=(ga^gb)&(gR^iT);gR=~gT&~(ga^k_);h4=gP^kU^gR;gP=h4^jm;h5=(~(h4^gB)&~j1)^kT;h8=(gk^ge)&~(kM^h4^iY);h4=yk^(k4&(gk^ji));gk=(hg&(gR^g4))^hj;gR=(~j8&~(gj^gP))^jP;gj=h6^(gU&gP)^gT;gP=~hG&jD;gT=gP^j4;h9=gT^ka;hd=~lg&h9;hf=gP^hd;hk=hf^l9;hn=hk^j2;hr=(gP^gb)&~(hk^iT);gP=~hn&~(gT^ll);gT=hf^gP^jn;
hf=gT^jm;ht=(~(gT^gB)&~j1)^h9;gB=(hd^ge)&~(hk^gP^iY);gT=yk^(~la&~(hd^lm));h9=(~hg&(gP^g4))^hj;gP=(~jQ&(h7^hf))^jP;h7=(gU&hf)^h6^hn;g0=~gj;g0=g0|~gk;g0=g0|~(h3^iw);g0=g0|~(ga^h5);g0=g0|~(h8^kP);g0=g0|~gR;g0=g0|h4;g1=~h7;g1=g1|h9;g1=g1|~(hr^iw);g1=g1|(gd^ht);g1=g1|(gB^ld);g1=g1|gP;g1=g1|gT;S15_M10.v=~g0|~g1;ga=iI^kJ;gj=(ga^jr)&~l1;gk=kJ^gj;gB=jK^gk;gP=gB^j2;gR=~gP&(l7^gW^ga);gT=gR^gB;h3=gk^gR^j3;gk=(gj^ge)&(gT^jl);h4=(~j1&(h3^hv))^k8;h5=yk^(iU&(gj^jw));gj=(kQ&~(gB^i_))^iw;gB=(~g7&~(gR^hA))^gp;gR=(~jg&~(gT^g2))^iK;
gT=(~y1&~(h3^k9))^g5^gP;gP=~jt&~(jA^kF);h3=gP^kE;h7=jF^h3;h8=h7^j2;h9=~h8&(jG^gW^kI);hd=h9^h7;hf=h9^jE^h3;h3=(~y1&~(hf^k9))^g5;hk=(gP^ge)&(jl^hd);hn=((hf^hv)&~j1)^kH;hf=yk^(~jv&~(gP^jH));gP=(k1&(h7^i_))^iw;h7=(g7&~(h9^hA))^gp;h9=(~jB&(g2^hd))^iK;g0=gT;g0=g0|gB;g0=g0|~gj;g0=g0|(ga^h4);g0=g0|~(gk^jh);g0=g0|~gR;g0=g0|h5;g1=h8^h3;g1=g1|~h7;g1=g1|~gP;g1=g1|~(jA^hn);g1=g1|(hk^jC);g1=g1|h9;g1=g1|hf;BP_XV_15.v=~g0|~g1;g2=jS^l2;ga=g2^ka;gj=~(jX^l0)&ga;gk=gj^i4^jX;gB=g2^gk;gP=gB^j2;gR=~gP&(jZ^g2^gO);g2=(gj^ge)&(gB^gR^i8);
gj=gk^gR^l2^jT;gO=yk^(jL&(gk^jR));gk=(lb&~(gB^iT))^iw;gB=(~gF&~(gR^h_))^gJ;gR=(~jU&~(gK^gj))^jP;gK=((gn^gj)&~j1)^gd^ga;ga=y2^(~gU&gj)^gP;gj=iB^iQ;gP=~(kn^iG)&~(gj^jp);gT=gP^kD;h3=ko^gT;h4=h3^j2;h5=~h4&(kp^iQ^ha);h7=h5^gT^kn^jT;gT=(gP^ge)&(i8^h5^h3);h8=((gn^h7)&~j1)^gj;gj=~kd&~(gP^j9^kz);gP=(kB&(h3^iT))^iw;h3=(gF&~(h5^h_))^gJ;h5=(~kk&(gX^h7))^jP;gX=(~gU&h7)^y2^h4;g0=~ga;g0=g0|gB;g0=g0|~gk;g0=g0|gK;g0=g0|(g2^jV);g0=g0|gR;g0=g0|gO;g1=~gX;g1=g1|~h3;g1=g1|~gP;g1=g1|~(jM^h8);g1=g1|~(gT^kl);g1=g1|~h5;g1=g1|(yk^gj);
C2_M10.v=~g0|~g1;g2=~hI&lE;ga=y1^j6;gj=y8^j6;gk=g2^lO;gB=lT&~gk;gK=g2^gB;gO=lS^gK;gP=gO^li;gR=(g2^gb)&~(gO^k5);gO=gP&~(g2^lQ);g2=gK^gO^lR;gK=g2^ga;gT=(~lf&(g2^gj))^gk;gk=(gB^ge)&(lL^g2^jk);g2=~lM&(gK^y0^lL);gX=yk^(lB&~(gB^lY));gB=(hg&(gO^g4))^hj;gO=h6^(gU&~gK)^gP;gK=~hG&~ma;gP=gK^mg;h3=mk&gP;h4=mj^gK^h3;h5=lK^h4;h7=h5^li;h8=(gK^gb)&(h5^k5);h9=h7&~(gK^mi);gK=h9^h4;h4=gK^ga;ga=(h3^ge)&(h9^h5^jk);h5=~md&~(h4^y0^lK);ha=yk^(~m9&(h3^mo));h3=(~hg&(h9^g4))^hj;h9=(~lf&(gK^gj))^gd^gP;gj=(gU&~h4)^h6^h7;g0=gO;g0=g0|~gB;
g0=g0|(gR^gL);g0=g0|~(gd^gT);g0=g0|(gk^lN);g0=g0|~(g2^l3);g0=g0|~gX;g1=gj;g1=g1|h3;g1=g1|(h8^gL);g1=g1|h9;g1=g1|~(ga^me);g1=g1|(h5^l3);g1=g1|~ha;S15_M11.v=~g0|~g1;g2=j6^gt;ga=lH^lu;gj=m8&ga;gk=lH^gj;gB=lC^gk;gK=y1^lx;gO=gB^li;gP=gO&(lH^gW^mh);gR=gP^lZ^gk;gk=gP^gB;gT=(~lf&~(gR^g2))^gd;gX=(gj^ge)&~(gk^ly);h3=(~y1&(gR^l5))^gO;gO=yk^(lD&~(gj^ms));gj=(lI&(gB^jj))^gL;gB=(~g7&~(gP^hA))^gp;gP=(~lJ&(gk^gK))^gl;gk=ls^mv;gR=mz&~gk;h4=ls^gR;h5=l8^h4;h7=h5^li;h8=h7&(gW^ls^mp);h9=h8^h5;ha=my^h8^h4;h4=(~y1&(ha^l5))^g5;
hd=(gR^ge)&~(h9^ly);hf=yk^(~lr&(gR^mE));gR=(lt&~(h5^jj))^gL;h5=(g7&~(h8^hA))^gp;h8=(~lv&~(h9^gK))^gl;gl=(~lf&~(ha^g2))^gd^gk;g0=~(g5^h3);g0=g0|gB;g0=g0|gj;g0=g0|(ga^gT);g0=g0|(gX^lV);g0=g0|~gP;g0=g0|~gO;g1=~(h7^h4);g1=g1|~h5;g1=g1|gR;g1=g1|~gl;g1=g1|~(hd^mu);g1=g1|h8;g1=g1|~hf;BP_XV_16.v=~g0|~g1;g2=~lX&yj;ga=go^i9;gj=~yd&(g2^mc);gk=lq^gj;gl=gk^yn^i6;go=~(gj^hb)&~jd;gB=go^l_;gK=(gB^iR)&gl;gO=gK^gB;gB=gk^gO;gP=gB^li;gR=g2^go^i4^ga;go=gP&(gk^gR);gk=(gK^ge)&~(lU^go^gB);gK=gO^lz^lq^go;gR=(yk^g2)&~(g2^gO^lp);
g2=~(ye^gj)&(gj^y0^gK);gO=(mb&(gB^k5))^gL;gB=(~gF&~(go^h_))^gJ;go=(~lf&~(gn^gK))^gd^gl;gl=(~gU&~gK)^y2^gP;gK=gC&~yj;gC=~yd&~(gK^lk);gP=lF^gC;gT=gP^yn^gc;gX=(gC^hb)&~jd;h3=gX^lA;h4=(h3^iR)&~gT;h5=h4^h3;h3=h5^gP;h7=h3^li;h8=hH^gK^ga^gX^gP;ga=h7&h8;gP=(h4^ge)&~(ga^h3^lU);gX=h5^lF^ga^lz;h4=~(yk^gK)&(h5^gK^lp);gK=(~lf&~(gn^gX))^gd;h5=~(ye^gC)&~(gC^y0^gX);h8=(lG&~(h3^k5))^gL;gL=(gF&~(ga^h_))^gJ;ga=y2^(~gU&~gX)^h7;g0=gl;g0=g0|gB;g0=g0|gO;g0=g0|go;g0=g0|~(gk^gj^hm);g0=g0|(g2^l3);g0=g0|~(yk^gR);g1=ga;g1=g1|~gL;g1=g1|h8;
g1=g1|~(gT^gK);g1=g1|(gC^gP^hm);g1=g1|~(h5^l3);g1=g1|~(yk^h4);C2_M11.v=~g0|~g1;g2=~hG&mW;ga=y8^l4;gj=g2^n6;gk=~nd&~gj;gl=g2^gk;go=nc^gl;gB=go^mD;gC=(g2^gb)&(go^mx);go=gB&~(g2^n8);g2=n9^go^gl;gl=g2^ml;gK=(gk^ge)&(g2^n3^lP);gL=~n4&(n3^y0^gl);gO=yk^(mS&(gk^nl));gk=(hg&(go^g4))^hj;go=(~mC&(g2^ga))^gd^gj;g2=h6^(gU&gl)^gB;gj=~hI&~gD;gl=gj^nA;gB=~nF&gl;gD=gj^gB;gP=nE^gD;gR=gP^mD;gT=(gj^gb)&~(gP^mx);gP=gR&~(gj^nC);gj=gP^gD^nD;gD=gj^ml;gX=(gB^ge)&(n2^gj^lP);h3=~ny&~(n2^y0^gD);h4=yk^(~nt&~(gB^nL));gB=(~hg&(gP^g4))^hj;
gP=gR^(gU&gD)^h6;gD=(~mC&(gj^ga))^gd^gl;g0=g2;g0=g0|gk;g0=g0|~(gC^jJ);g0=g0|~go;g0=g0|~(gK^n5);g0=g0|~(gL^mr);g0=g0|gO;g1=gP;g1=g1|~gB;g1=g1|~(gT^jJ);g1=g1|gD;g1=g1|(gX^nz);g1=g1|(h3^mr);g1=g1|h4;S15_M12.v=~g0|~g1;g2=l4^gg;ga=mY^nh;gj=~nr&ga;gk=mY^gj;gl=mT^gk;go=gW^mF;gB=gl^mD;gC=y0^g2;gD=y8^mP;gK=gB&(go^mY^nI);gL=gK^gk^nq;gk=gK^gl;gO=(gj^ge)&~(gk^mO);gP=(~y1&~(gL^gC))^g5;gR=(~mC&~(gL^gD))^ga;ga=yk^(il&(gj^nJ));gj=(mZ&~(gl^lw))^jJ;gl=(~g7&~(gK^hA))^gp;gK=(~m_&(gk^g2))^gN;gk=mJ^nN;gL=~nQ&~gk;gT=mJ^gL;gX=mA^gT;
h3=gX^mD;h4=h3&(mJ^nV^go);go=h4^nP^gT;gT=h4^gX;h5=(gL^ge)&~(gT^mO);h7=(~y1&~(go^gC))^h3;gC=(~mC&~(go^gD))^gk;gk=yk^(~mI&~(gL^nS));go=(mK&(gX^lw))^jJ;gD=(g7&~(h4^hA))^gp;gL=(~mM&~(gT^g2))^gN;g0=~(gB^gP);g0=g0|~gl;g0=g0|~gj;g0=g0|(gd^gR);g0=g0|~(gO^ng);g0=g0|~gK;g0=g0|ga;g1=~(g5^h7);g1=g1|gD;g1=g1|~go;g1=g1|~(gd^gC);g1=g1|(h5^nM);g1=g1|gL;g1=g1|gk;BP_XV_17.v=~g0|~g1;g2=~nj&yj;ga=y0^hK;gj=l4^ga;gk=~yd&~(g2^nx);gl=mH^gk;go=gl^nu;gB=(gk^hb)&~kj;gC=gB^no;gD=~(gC^gM)&go;gK=gD^gC;gC=gK^gl;gL=gC^mD;gN=gl^lj^hH^g2^gB;
gl=gL&gN;gB=gl^gC;gN=(gD^ge)&~(mX^gB);gD=mH^gK^gl^lW;gO=~(ye^gk)&(gB^gj);gB=(yk^g2)&(gK^g2^mG);g2=(~mC&~(gn^gD))^gd;gK=(nv&~(gC^mx))^jJ;gC=(~gF&~(gl^h_))^gJ;gl=y2^(~gU&gD)^gL;gD=mL&~yj;gL=~yd&(gD^gZ);gP=n0^gL;gR=gP^mV;gT=~(gL^hb)&~kj;gX=gT^mR;gZ=~(gX^gM)&~gR;gM=gZ^gX;gX=gM^gP;h3=gX^mD;h4=gP^lj^gD^gT;gP=~(yk^gD)&~(mG^gD^gM);gD=h3&(i4^h4);gT=gD^gX;h4=(gZ^ge)&~(mX^gT);gZ=~(ye^gL)&~(gT^gj);gj=gM^gD^n0^lW;gM=(~mC&~(gn^gj))^gR;gR=(n1&(gX^mx))^jJ;gT=(gF&~(gD^h_))^gJ;gD=(~gU&gj)^y2^h3;g0=gl;g0=g0|~gC;g0=g0|~gK;
g0=g0|(go^g2);g0=g0|(gN^gk^hm);g0=g0|(gO^mr);g0=g0|(yk^gB);g1=gD;g1=g1|gT;g1=g1|~gR;g1=g1|~(gd^gM);g1=g1|~(gL^h4^hm);g1=g1|~(gZ^mr);g1=g1|(yk^gP);C2_M12.v=~g0|~g1;g2=mn^kK;gj=~hG&~oe;gk=gU^mt;gl=gj^oA;go=~gl&oC;gB=gj^go;gC=oc^gB;gD=gC^nH;gK=~gD&~(gj^oL);gL=gK^gB^oE;gB=gK^gC;gM=(go^ge)&~(gB^gz);gN=(gU&~(gL^gG))^h6;gO=(gj^gb)&~(gC^jO);gj=(~nG&~(gL^g2))^gl;gl=yk^(og&~(go^oK));go=(hg&(gK^g4))^hj;gC=(~ow&~(gB^gk))^ni;gB=~hI&oQ;gK=y0^oV;gL=gB^oY;gP=gL&p3;gR=gB^gP;gT=p2^gR;gX=gT^nH;gZ=(gB^gb)&(gT^jO);h3=~gX&~(gB^o5);
gB=gR^h3^p1;gR=gB^gG;h4=(~nG&~(gB^g2))^gd;gB=(gP^ge)&~(h3^gT^gz);gT=yk^(~oR&(gP^p8));gP=(~hg&(h3^g4))^hj;h3=(~oW&(gK^gR))^ni;h5=gX^(gU&~gR)^h6;g0=~(gD^gN);g0=g0|go;g0=g0|(gO^gV);g0=g0|~(gd^gj);g0=g0|~(gM^oz);g0=g0|gC;g0=g0|~gl;g1=~h5;g1=g1|~gP;g1=g1|(gZ^gV);g1=g1|(gL^h4);g1=g1|(gB^oX);g1=g1|~h3;g1=g1|~gT;S15_M13.v=~g0|~g1;gj=mt^gg;gl=hu^g2;go=oP^ol;gB=go^gh;gh=gB&p5;gC=ol^gh;gD=gC^oH;gL=gD^nH;gM=~gL&(gW^go^pd);go=od^gM^gC;gC=oP^go;gN=(~y1&(go^oB))^g5;gO=(gh^ge)&(gC^g6);gP=(~nG&(go^gl))^gd;go=yk^(oM&~(gh^pf));
gh=(oo&(gD^iX))^gV;gD=(~g7&~(gM^hA))^gp;gM=(~op&~(gC^gj))^mQ;gC=~(nU^gy)&pt;gy=gC^nY;gR=gv^gy;gv=gR^nH;gT=~gv&(gW^pq^o0);gX=gT^gR;gZ=gy^pp^gT;gy=(gC^ge)&(gX^g6);h3=nU^(~nG&(gZ^gl));h4=yk^(~g3&(gC^pe));g3=(nX&~(gR^iX))^gV;gC=(g7&~(gT^hA))^gp;gR=(~n_&(gX^gj))^mQ;gT=(~y1&(gZ^oB))^g5^gv;g0=gL^gN;g0=g0|~gD;g0=g0|gh;g0=g0|(gB^gP);g0=g0|~(gO^oZ);g0=g0|gM;g0=g0|~go;g1=gT;g1=g1|gC;g1=g1|g3;g1=g1|~(po^h3);g1=g1|(gy^pn);g1=g1|~gR;g1=g1|~h4;BP_XV_18.v=~g0|~g1;g3=mt^ga;ga=pi^nR;gh=mn^gc;go=ga^gh;gv=go&(pw^jo);gy=gv^hH^pw;
gB=gy^ga;ga=gB^nH;gC=pE^nR^y1^hH;gD=~ga&gC;gC=gD^gB;gL=(gv^ge)&(gC^oG);gv=gy^iz^nR^gD;gM=(~nG&(gn^gv))^gd;gN=yk^(oO&~(gy^pa));gy=(oS&(gB^jO))^gV;gB=(~gF&~(gD^h_))^gJ;gD=(~oU&~(gC^g3))^ni;gC=ga^y2^(~gU&~gv);ga=nO^of;gv=ga^mN;gO=i4^pj;gP=~gv&(gA^l0);gR=gP^i4^gA;gA=ga^gR;ga=gA^nH;gT=~ga&(of^pS^gO);gX=gT^gA;gZ=iz^gR^of^gT;h3=(gP^ge)&(gX^oG);gP=yk^(~pG&(gR^pI));gR=(oh&~(gA^jO))^gV;gA=(gF&~(gT^h_))^gJ;gT=(~iV&(gX^g3))^ni;gX=(~nG&(gn^gZ))^gd^gv;gv=ga^y2^(~gU&~gZ);g0=~gC;g0=g0|~gB;g0=g0|gy;g0=g0|(go^gM);g0=g0|(gL^pl);
g0=g0|~gD;g0=g0|~gN;g1=~gv;g1=g1|gA;g1=g1|gR;g1=g1|~gX;g1=g1|~(h3^pJ);g1=g1|gT;g1=g1|~gP;C2_M13.v=~g0|~g1;ga=~hG&oQ;go=mN^ga^pi;gv=~go&~py;gy=ga^gv;gA=px^gy;gB=gA^nH;gC=~gB&~(pE^i4^ga);gD=gC^gA;gL=gy^gC^oN;gy=(gv^ge)&(gD^gz);gM=(~nG&(gL^g2))^gd;gN=(ga^gb)&(gA^jO);ga=(gU&(gL^gG))^gB;gA=yk^(oO&~(gv^pD));gv=(~hg&(gC^g4))^hj;gB=(~oU&~(gD^gk))^ni;gC=~hI&~oe;gD=gC^jf;gL=gD&~pM;gP=gC^gL;gR=ob^gP;gT=gR^nH;gX=(gC^gb)&~(gR^jO);gZ=~gT&~(gC^pC);gC=gZ^gR;gR=gP^gZ^iZ;gP=(gL^ge)&(gC^gz);gz=(~nG&(gR^g2))^gD;g2=yk^(~pG&(gL^pR));
gD=(hg&(gZ^g4))^hj;gL=(~iV&(gk^gC))^ni;gk=(gU&(gR^gG))^h6^gT;g0=~(h6^ga);g0=g0|gv;g0=g0|(gN^gV);g0=g0|~(go^gM);g0=g0|(gy^pl);g0=g0|gB;g0=g0|gA;g1=~gk;g1=g1|~gD;g1=g1|(gX^gV);g1=g1|(gd^gz);g1=g1|~(gP^pJ);g1=g1|~gL;g1=g1|g2;S15_M14.v=~g0|~g1;g2=(pb^nK)&~nT;ga=g2^pg;gk=o7^ga;go=gk^nH;gv=~go&(o8^gW^pu);gy=gv^gk;gz=gv^o6^ga;ga=(g2^ge)&~(gy^g6);gA=(~y1&~(gz^oB))^go;go=(~nG&~(gz^gl))^oa;gz=yk^(ns&~(g2^o9));g2=(mU&~(gk^iX))^gV;gk=(g7&~(gv^hA))^gp;gv=(~o3&~(gy^gj))^mQ;gy=n7^oq;gB=gy^mB;gC=~gB&~pF;gD=n7^gC;gG=pA^gD;gL=gG^nH;
gM=~gL&(je^gW^gy);gy=gM^oT^gD;gD=gM^gG;gN=(gC^ge)&~(gD^g6);g6=(~y1&~(gy^oB))^gL;gL=yk^(~om&(gC^nW));gC=(o_&(gG^iX))^gV;gG=(~g7&~(gM^hA))^gp;gM=(~ot&(gD^gj))^mQ;gj=(~nG&~(gy^gl))^gd^gB;g0=g5^gA;g0=g0|~gk;g0=g0|g2;g0=g0|(pb^go);g0=g0|(ga^o4);g0=g0|gv;g0=g0|gz;g1=g5^g6;g1=g1|gG;g1=g1|gC;g1=g1|~gj;g1=g1|~(gN^ou);g1=g1|~gM;g1=g1|gL;BP_XV_19.v=~g0|~g1;g2=hH^pv;g6=ov^pv^gh;ga=g6&~(oD^jo);gh=ga^oD;gj=g2^gh;gk=ov^gj;gl=gk^nH;go=~gl&(oF^g2^pj);g2=go^gk;gv=(ga^ge)&~(g2^oG);ga=gj^go^iz;gj=og&~(gh^hH^os);gh=(pH&~(gk^jO))^gV;
gk=(gF&~(go^h_))^gJ;go=(~ow&~(g2^g3))^ni;g2=(~nG&~(gn^ga))^gd^g6;g3=y2^(~gU&ga)^gl;g6=oV^p7;ga=~g6&~(p0^l0);gl=ga^p0;gy=p4^gl;gz=oV^gy;gA=gz^nH;gB=~gA&(p9^on^gO);gC=gB^gy^iz;gy=(ga^ge)&~(oG^gB^gz);ga=(~nG&~(gn^gC))^gd;gD=~oR&(gl^i4^oi);gl=(p6&(gz^jO))^gV;gz=(~gF&~(gB^h_))^gJ;gB=(~oW&(gK^gC))^ni;gG=gA^y2^(~gU&gC);g0=~g3;g0=g0|~gk;g0=g0|gh;g0=g0|g2;g0=g0|~(gv^oz);g0=g0|~go;g0=g0|(yk^gj);g1=~gG;g1=g1|gz;g1=g1|gl;g1=g1|~(g6^ga);g1=g1|(gy^oX);g1=g1|gB;g1=g1|(yk^gD);C2_M14.v=~g0|~g1;g2=~hG&~ps;g3=g2^pV;g6=gd^i6;ga=y8^he;
gh=r5&~(g3^i6);gj=g2^gh;gk=r4^gj;gl=gk^km;go=(g2^gb)&~(gk^g8);g2=gl&~(nB^g3^ra);gk=g2^r3^gj;gj=gk^gE;gv=(gh^ge)&~(gS^pV^gk);gy=(~g9&~(gk^ga))^g6;gk=~pW&(pV^y0^gj);gz=yk^(pc&(gh^p_));gh=(~hg&(g2^g4))^hj;g2=gl^(gU&~gj)^h6;gj=~hI&rf;gl=gj^pN;gA=rp&(gl^gc);gB=gj^gA;gC=ro^gB;gD=gC^km;gG=(gj^gb)&(gC^g8);gb=gD&~(gl^rq);gj=rn^gb^gB;gB=gj^gE;gC=(gA^ge)&~(gS^pN^gj);gE=~rj&~(y0^pN^gB);gK=yk^(~re&~(gA^ru));gA=(hg&(gb^g4))^hj;g4=(~g9&~(gj^ga))^gl^js;ga=(gU&~gB)^h6^gD;g0=g2;g0=g0|gh;g0=g0|~(go^gQ);g0=g0|~(g3^gy);g0=g0|~(gv^pY);
g0=g0|(gk^gq);g0=g0|~gz;g1=ga;g1=g1|~gA;g1=g1|~(gG^gQ);g1=g1|g4;g1=g1|(gC^rk);g1=g1|~(gE^gq);g1=g1|~gK;S15_M15.v=~g0|~g1;g2=pQ^gY;g3=g2^gx;g4=pZ&g3;ga=pQ^g4;gb=pL^ga;gh=gb^km;gj=gh&(g_^rl^g2);g2=rd^gj^ga;ga=gg^g2;gk=(~g9&(gt^g2))^gd;g2=(g4^ge)&(gb^gj^oI);gd=(~y1&(y0^ga))^g5;gl=yk^(hC&(g4^r8));g4=(pT&(gb^gH))^gQ;gb=(g7&~(gj^hA))^gp;gj=(~iM&(gY^ga))^gm;ga=ox^oj;go=hp&~(ga^hq);gv=ox^go;gx=gr^gv;gr=gx^km;gy=gr&(g_^ga^o2);gz=gv^gy^rr;gv=gg^gz;gg=(go^ge)&(oI^gy^gx);gA=yk^(~gs&~(go^rs));go=(oy&~(gx^gH))^gQ;
gs=(~g7&~(gy^hA))^gp;g7=(~r6&~(oj^gv))^gm;gm=(~g9&(gt^gz))^ga^k2;ga=(~y1&(y0^gv))^g5^gr;g0=~(gh^gd);g0=g0|~gb;g0=g0|~g4;g0=g0|(g3^gk);g0=g0|~(g2^pO);g0=g0|gj;g0=g0|~gl;g1=~ga;g1=g1|gs;g1=g1|~go;g1=g1|~gm;g1=g1|(gg^ri);g1=g1|~g7;g1=g1|~gA;BP_XV_20.v=~g0|~g1;g2=~r9&yj;g3=~yd&(g2^rh);g4=nZ^g3;g5=(g3^hb)&gi;g7=g5^rb;ga=(g7^iR)&(g4^gc);gb=ga^g7;g7=g4^gb;gc=g7^km;gd=g5^gf^hH^g2;g5=(yk^g2)&(gI^g2^gb);g2=gc&(g4^gd);gd=(ga^ge)&(g2^g7^ho);ga=nZ^g2^gb^gu;gb=(~g9&(gn^ga))^js;gg=~(ye^g3)&(y0^g3^ga);gh=(rg&(g7^g8))^gQ;
g7=(gF&~(g2^h_))^gJ;g2=y2^(~gU&~ga)^gc;ga=hE&~yj;gc=~yd&~(ga^pP);gj=pz^gc;gk=~(gc^hb)&gi;gi=gk^oJ;gl=gk^gj^i4^ga;gk=(gi^iR)&~(gj^i6);gm=gk^gi;gi=gj^gm;go=gi^km;gp=go&(gf^gl);gf=(gk^ge)&(ho^gp^gi);ge=pz^gp^gm^gu;gk=~(yk^ga)&~(gI^ga^gm);ga=(~g9&(gn^ge))^g6;g6=~(ye^gc)&~(gc^y0^ge);g9=(pB&~(gi^g8))^gQ;g8=(~gF&~(gp^h_))^gJ;gi=go^y2^(~gU&~ge);g0=g2;g0=g0|~g7;g0=g0|~gh;g0=g0|(g4^gb);g0=g0|(g3^gd^hm);g0=g0|~(gg^gq);g0=g0|~(yk^g5);g1=gi;g1=g1|g8;g1=g1|~g9;g1=g1|~(gj^ga);g1=g1|~(gf^gc^hm);g1=g1|(g6^gq);g1=g1|~(yk^gk);
C2_M15.v=~g0|~g1;g0=S15_M0.v|S15_M1.v|S15_M2.v|S15_M3.v;g1=S15_M4.v|S15_M5.v|S15_M6.v|S15_M7.v;g0=g0|g1;g1=S15_M8.v|S15_M9.v|S15_M10.v|S15_M11.v;g0=g0|g1;g1=S15_M12.v|S15_M13.v|S15_M14.v|S15_M15.v;S15_ANY.v=(g0|g1)&BP_VAL.v;g0=BP_XV_5.v|BP_XV_6.v|BP_XV_7.v|BP_XV_8.v;g1=BP_XV_9.v|BP_XV_10.v|BP_XV_11.v|BP_XV_12.v;g0=g0|g1;g1=BP_XV_13.v|BP_XV_14.v|BP_XV_15.v|BP_XV_16.v;g0=g0|g1;g1=BP_XV_17.v|BP_XV_18.v|BP_XV_19.v|BP_XV_20.v;BP_XV_0.v=(g0|g1)&BP_VAL.v;g0=C2_M0.v|C2_M1.v|C2_M2.v|C2_M3.v;
g1=C2_M4.v|C2_M5.v|C2_M6.v|C2_M7.v;g0=g0|g1;g1=C2_M8.v|C2_M9.v|C2_M10.v|C2_M11.v;g0=g0|g1;g1=C2_M12.v|C2_M13.v|C2_M14.v|C2_M15.v;BP_XV_21.v=(g0|g1)&BP_VAL.v;}
#define M23_1(F) F(1)F(2)F(3)F(4)F(5)F(6)F(7)F(8)F(9)F(10)F(11)F(12)F(13)F(14)F(15)F(16)F(17)F(18)F(19)F(20)F(21)F(22)F(23)
#define M22_2(F) F(2)F(3)F(4)F(5)F(6)F(7)F(8)F(9)F(10)F(11)F(12)F(13)F(14)F(15)F(16)F(17)F(18)F(19)F(20)F(21)F(22)F(23)
#define SF6(B) if((S15_F0>>(5u+B##u))&1u){SY_##B=~(SB_XV_##B^c);c=~(SB_XV_##B&~c);}else{SY_##B=SB_XV_##B^c;c=~SB_XV_##B&c;}
#define SM6(B) t=SY_##B^c;c=~SY_##B&c;SY_##B=t;
#define SP6(B) t=SY_##B^c;c=SY_##B&c;SY_##B=t;
ALWAYS_INLINE void s15_sub_f0_64(void){u64 c=0ULL;if((S15_F0>>5u)&1u){SY_0=~SB_XV_0;c=SY_0;}else{SY_0=SB_XV_0;c=0ULL;}M23_1(SF6)if((S15_F0>>29u)&1u){SY_24=~(SB_XV_24^c);}else{SY_24=SB_XV_24^c;}}ALWAYS_INLINE void s15_sub_m3_64(void){u64 c=~SY_0,t=0ULL;SY_0=c;t=~(SY_1^c);c=~(SY_1&~c);SY_1=t;M22_2(SM6)SY_24=SY_24^c;}ALWAYS_INLINE void s15_add_p1_64(void){u64 c=SY_0,t=0ULL;SY_0=~c;M23_1(SP6)SY_24=SY_24^c;}
#undef SP6
#undef SM6
#undef SF6
#undef M22_2
#undef M23_1
NOINLINE void s15_filter_64(void){a0=SY_21^SY_24;aa=SY_1^SY_18^a0;ac=SY_0^aa;ad=~ac&~SY_18;ae=SY_19&~ad;af=SY_7^a0;ag=~SY_7&af;ah=ag^ae;aj=SY_8^SY_20;ak=SY_13^SY_19^a0^aj;al=SY_1^ak;am=al^ad^ah;an=~am&~SY_13;am=SY_1^SY_14;ao=SY_22^am;aq=SY_0^ao;at=SY_22^a0;au=SY_11^at;aw=(an^aq)&au;ax=SY_1^SY_4;ay=~ax&~SY_4;az=ay^aw;aw=ad^az;aA=SY_11^SY_12;aB=SY_9^SY_19^aA;aC=SY_5^aB;aD=SY_22^SY_23;aE=aD^aC;aF=SY_5^a0;aG=aF^SY_8^SY_19;aH=ag^aG;aI=SY_5^ay;aJ=(ad^aH)&~aI;ad=an^aJ;aK=SY_24^am;aL=SY_6^aK;aM=ay^aL;aN=aM^ad;
aO=aN&~(aE^aw);aP=aO^aw;aw=aJ^aP;aQ=an^aw;aR=SY_10^aB;aS=SY_8^aR;aT=SY_14^aS;aU=aT^SY_6^SY_21;aV=ag^aU;aW=aV^aQ;aX=aj^SY_14^aA;aj=SY_2^SY_6;aA=SY_21^aj^aX;aY=aD^aA;aZ=aY^ah^ad;ad=~(az^aZ)&aW;az=ad^aD;aZ=SY_3^aj;a_=aR^aZ;b4=SY_24^a_;b5=aw^b4^az;aw=SY_1^at;at=SY_0^aw;b6=at&(SY_15^b5);b7=ah^aP;ah=b6^an^b7;aP=SY_2^SY_3;b6=SY_16^SY_15^aP;b8=SY_20^aT^aF^b6;aT=ad^b8^ah;ah=(SY_1&~b5)^aW;aW=aT|(SY_2^ah);ah=SY_1^SY_3;aT=~ah&(ad^aP);ad=SY_3^SY_4;b9=SY_1^ad;bb=aW|(aT^b9);aT=SY_24^aR;aW=ao^aT;bc=SY_23^aW;bd=SY_5^SY_6;
bg=~(aQ^bc)&(aJ^bd);aJ=SY_6^af;bh=bb|~(bg^aJ);bb=SY_8^ag;bg=~(SY_8^b5)&~bb;b5=SY_8^SY_9;bj=bg^b5^aN;aN=aQ^az;az=aB^SY_14^aZ;aB=SY_24^az;aQ=SY_9^SY_10;bg=~(aB^aN)&(aO^aQ);aO=SY_10^SY_11;bk=aq^aO;bl=bk^an^bg;bg=bh|bj|bl;bh=SY_1^b4;bj=(bh^aN)&~(SY_14^an);an=SY_15^a0;aN=aq^an;bl=bg|(bj^aN);bg=aS^aF;aF=(bg^b7)&(SY_20^ae);ae=bl|~(SY_20^aF);aF=ac&~SY_18;ac=~SY_19&aF;b7=ag^ac;bj=b7^aF^al;bl=bj&~SY_13;bj=~(bl^aq)&au;bm=ax&~SY_4;ax=bm^bj;bj=aF^ax;bn=SY_5^bm;bo=~(aF^aH)&~bn;aF=bl^bo;bp=bm^aL;bq=bp^aF;bs=~bq&~(aE^bj);bt=bs^bj;
bj=bo^bt;bu=bl^bj;bv=aV^bu;bw=b7^aF^aY^ax;ax=~bw&bv;aF=ax^aD;bw=b4^bj^aF;bj=~at&(SY_15^bw);bx=ax^bl^bj;bj=b7^bt;b7=b8^bj^bx;bt=SY_2^(SY_1&~bw);bx=b7|(bv^bt);b7=ah&(ax^aP);ax=bx|~(b7^b9);b7=(bu^bc)&(bo^bd);bc=ax|~(b7^aJ);ax=~(SY_8^bw)&~bb;b7=ax^b5^bq;ax=bu^aF;aF=~(aB^ax)&(bs^aQ);bo=bk^bl^aF;aF=bc|~b7|~bo;b7=~(bh^ax)&~(SY_14^bl);ax=aF|~(b7^aN);aF=~(bg^bj)&~(SY_20^ac);ac=ax|~(SY_20^aF);DL_M7=~ae|~ac;ac=SY_0^SY_1;ae=ac^ak;ak=aa&~SY_18;ax=SY_19&~ak;aF=ag^ax;b7=aF^ak^ae;bc=~b7&~SY_13;b7=~(bc^ao)&au;bj=SY_4^ac;
bl=~bj&~SY_4;bo=bl^b7;b7=ak^bo;bq=SY_5^bl;bs=~(ak^aH)&~bq;ak=bs^bc;bt=SY_0^aL;aL=bl^bt;bu=aL^ak;bv=~bu&(aE^b7);bw=bv^b7;b7=ak^bw;bx=aV^b7;by=aY^bo^aF^ak;ak=~by&bx;bo=aD^ak^bw;by=bs^bo;bo=SY_15^b4;bz=aw&~(by^bo);bA=aF^bw;aF=bA^ak^b8;bw=aF^bc^bz;aF=ac&~(by^bh);bz=SY_1^SY_2;bB=bx^aF^bz;aF=SY_3^ac;bx=~aF&(ak^aP);ak=ac^ad;ad=~bw|bB|(bx^ak);bw=aq^aT;aT=SY_23^bw;bx=~(b7^aT)&(bs^bd);b7=ad|~(bx^aJ);ad=aZ^aS;aS=SY_24^ad;aZ=~(aS^by)&~bb;bs=b5^aZ^bu;aZ=bc^by;bu=~(aB^aZ)&(bv^aQ);bv=ao^aO;bx=bu^bc^bv;bu=b7|~bs|~bx;b7=ac^b4;
bs=(b7^aZ)&~(SY_14^bc);aZ=ao^an;an=bu|(bs^aZ);bc=(bg^bA)&(SY_20^ax);ax=an|~(SY_20^bc);an=~aa&~SY_18;bc=~SY_19&an;bs=ag^bc;ag=an^ae^bs;bu=ag&~SY_13;ag=(bu^ao)&au;bx=bj&~SY_4;bj=bx^ag;ag=an^bj;by=SY_5^bx;bA=(an^aH)&~by;an=bA^bu;aH=bx^bt;bt=aH^an;bB=bt&(ag^aE);bC=bB^ag;ag=an^bC;bD=aV^ag;aV=aY^an^bj;an=~(bs^aV)&bD;aV=an^aD^bC;bj=bA^aV;aV=~aw&~(bj^bo);bE=bs^bC;bs=b8^an^bE;bC=aV^bu^bs;aV=ac&~(bj^bh);bs=aV^bD^bz;aV=aF&(an^aP);an=~bC|bs|~(aV^ak);aV=(ag^aT)&(bA^bd);ag=an|~(aV^aJ);an=~(aS^bj)&~bb;aT=b5^an^bt;an=bu^bj;
aV=~(aB^an)&(bB^aQ);bb=bu^aV^bv;aV=ag|aT|bb;ag=~(b7^an)&~(SY_14^bu);an=aV|~(ag^aZ);ag=~(bg^bE)&~(SY_20^bc);aT=an|~(SY_20^ag);DL_M15=~ax|~aT;ag=SY_22&SY_23;an=~SY_7&~(ag^af);ax=ag^an;aT=ax^al;aV=ag^aa;bb=SY_0^aV;bc=bb&~SY_18;bj=SY_19&~bc;bs=bc^bj^aT;bt=bs&~SY_13;bs=ag^au;bu=~(bt^aq)&bs;bA=bm^bu;bu=bc^bA;bB=SY_23^aC;bC=aG^ax;bD=(bc^bC)&~bn;bc=bt^bD;bE=ag^bp^bc;bF=bE&(bB^bu);bG=bF^bu;bu=bD^bG;bH=bt^bu;bI=an^aU;bJ=bI^bH;bK=SY_23^aA;aA=an^bK;bL=aA^bA^bj^bc;bc=~bL&bJ;bA=SY_23^ag;bL=bu^bc^bA;bu=b4^bL;bM=ag^at;
bN=bM&~(SY_15^bu);bO=bg^ax;ax=bO^bj^bG;bG=SY_14^bt;bP=bN^bG^ax;bN=SY_20^b6;b6=bc^bN^bP;bP=SY_2^(SY_1&bu);bQ=b6|(bJ^bP);b6=~ah&(bc^aP);bc=bQ|~(b6^b9);b6=aR^aK;aK=bA^b6;bJ=(aK^bH)&(bD^bd);bD=ag^aJ;bH=bc|(bJ^bD);bc=SY_8^an;an=~(SY_8^bu)&~bc;bu=b5^an^bE;an=bt^bL;bE=~(aB^an)&(bF^aQ);bF=bE^bt^bk;bt=bH|bu|~bF;bu=(bh^an)&~bG;an=ag^aN;bE=bt|(bu^an);bt=~ax&(SY_20^bj);ax=bE|(SY_20^bt);bj=~bb&~SY_18;bb=~SY_19&bj;bt=aT^bj^bb;bu=~bt&~SY_13;bt=(bu^aq)&bs;bE=ay^bt;bt=bj^bE;bF=~(bj^bC)&~aI;bj=bu^bF;bG=bj^ag^aM;bH=~bG&(bB^bt);
bJ=bH^bt;bt=bF^bJ;bL=bu^bt;bP=bI^bL;bQ=bj^bb^aA;bj=~(bE^bQ)&bP;bE=bj^bA^bt;bt=b4^bE;bQ=~bM&~(SY_15^bt);bM=bb^bJ^bO;bJ=SY_14^bu;bR=bJ^bM^bj^bN;bS=(SY_1&bt)^SY_2^bP;bP=(bQ^bR)|bS;bQ=ah&(bj^aP);bj=bP|(bQ^b9);bP=~(aK^bL)&(bF^bd);bF=bj|(bP^bD);bj=~(SY_8^bt)&~bc;bt=b5^bj^bG;bj=bu^bE;bE=~(aB^bj)&(bH^aQ);bG=bu^bE^bk;bu=bF|~bt|bG;bt=~(bh^bj)&~bJ;bj=bu|~(bt^an);an=bM&~(SY_20^bb);bb=bj|(SY_20^an);DL_M0=~ax|~bb;an=~SY_7&~(SY_23^af);ax=SY_23^an;bb=al^ax;bj=SY_23^aa;bt=SY_0^bj;bu=~bt&~SY_18;bE=SY_19&~bu;bF=bb^bu^bE;
bG=~bF&~SY_13;bF=SY_23^au;bH=~(bG^aq)&~bF;bJ=bm^bH;bH=bu^bJ;bL=aG^ax;bM=~(bu^bL)&~bn;bu=bG^bM;bP=SY_23^bp^bu;bQ=bP&~(aE^bH);bR=bQ^bH;bH=bR^bu;bS=an^aU;bT=bS^bH;bU=an^aY;aY=bu^bE^bU;bu=~(bJ^aY)&bT;aY=bu^bR;bJ=bM^SY_22^aY;bV=b4^bJ;bW=SY_23^at;bX=~bW&~(SY_15^bV);bY=b8^ax;bZ=bY^bX^aY;aY=bG^bE^bZ;bX=(SY_1&~bV)^SY_2^bT;bT=ah&(bu^aP);bu=aY|bX|~(bT^b9);aY=~(aW^bH)&(bM^bd);bH=SY_23^aJ;bM=bu|(aY^bH);aY=SY_8^an;an=(SY_8^bV)&~aY;bu=bP^an^b5;an=bG^bJ;bJ=(aB^an)&(bQ^aQ);bP=bG^bJ^bk;bJ=bM|bu|~bP;bu=(bh^an)&~(SY_14^bG);
an=SY_23^aN;bG=bJ|~(bu^an);bu=bg^ax;ax=bu^bE^bR;bJ=~ax&(SY_20^bE);ax=bG|~(SY_20^bJ);bE=bt&~SY_18;bt=~SY_19&bE;bG=bE^bt^bb;bJ=bG&~SY_13;bG=(bJ^aq)&~bF;bM=ay^bG;bG=bE^bM;bP=(bE^bL)&~aI;bE=bJ^bP;bQ=aM^SY_23^bE;bR=~bQ&~(aE^bG);bT=bR^bG;bG=bP^bT;bV=bJ^bG;bX=bS^bV;bZ=bU^bt^bE;bE=~(bM^bZ)&bX;bM=SY_22^bE;bZ=bG^b4^bM;bG=bW&~(SY_15^bZ);bW=bt^bT;bT=bW^bJ^bE;b_=bY^bG^bT;bG=(SY_1&~bZ)^bX;bT=b_|(SY_2^bG);bG=~ah&(bE^aP);bE=bT|(bG^b9);bG=(aW^bV)&(bP^bd);aW=bE|(bG^bH);bE=(SY_8^bZ)&~aY;bG=b5^bE^bQ;bE=bV^bM;bM=(aB^bE)&(bR^aQ);
bP=bM^bJ^bk;bM=aW|~bG|bP;aW=~(bh^bE)&~(SY_14^bJ);bE=bM|(aW^an);an=(bu^bW)&~(SY_20^bt);aW=bE|~(SY_20^an);DL_M3=~ax|~aW;an=~SY_21&~SY_22;ax=SY_23&~an;aW=~SY_7&(ax^af);bt=ax^aW;bE=bt^al;bG=ax^aa;bJ=SY_0^bG;bM=bJ&~SY_18;bP=bM^bE;bQ=SY_19&~bM;bR=(bQ^bP)&~SY_13;bT=SY_21^aq;bV=SY_22^SY_24;bW=ax^bV;bX=SY_11^bW;bZ=(bR^bT)&~bX;b_=bm^bZ;bZ=bM^b_;cb=an^aD;aD=aC^SY_21^cb;aC=bt^aG;cc=bM^aC;cd=cc&~bn;cg=bR^cd;ch=ax^bp;cj=cg^ch;ck=cj&(aD^bZ);cl=ck^bZ;bZ=cd^cl;cm=bR^bZ;cn=aW^aU;co=cn^cm;cp=bQ^b_^cg;b_=aX^aj^cb;aj=aW^b_;
aX=~(aj^cp)&~co;cg=a0^cb;a0=ax^cg;cb=a_^a0;cp=cb^aX^bZ;bZ=SY_1^bW;bW=SY_0^bZ;cq=~bW&(SY_15^cp);cr=bQ^cl;cl=cr^bR^aX;cs=b8^bt;cu=cs^cq^cl;cl=SY_2^(SY_1&cp);cq=~cu|~(co^cl);cl=ah&(aX^aP);co=cq|~(cl^b9);cl=aR^am;am=a0^cl;aR=(am^cm)&(cd^bd);cd=ax^aJ;cq=co|~(aR^cd);aR=SY_8^aW;aW=~(SY_8^cp)&~aR;co=b5^aW^cj;aW=aX^cm;aX=a0^az;cj=~(aX^aW)&(ck^aQ);ck=aO^bT;cm=cj^bR^ck;cj=cq|co|cm;cm=SY_1^cb;co=~(cm^aW)&~(SY_14^bR);aW=SY_15^SY_24;bR=aq^aW;cp=ax^bR;cq=cj|~(co^cp);cj=bg^bt;co=(cj^cr)&(SY_20^bQ);bQ=cq|(SY_20^co);co=~bJ&~SY_18;
bJ=co^bE;bE=~SY_19&co;cq=~(bE^bJ)&~SY_13;cr=~(cq^bT)&~bX;cu=ay^cr;cr=co^cu;cw=co^aC;cx=~cw&~aI;cz=cq^cx;cA=ax^aM;cB=cz^cA;cC=~cB&(aD^cr);cD=cC^cr;cr=cx^cD;cE=cq^cr;cF=cn^cE;cG=bE^aj^cu^cz;cu=~cG&~cF;cz=cu^cr;cr=cb^cz;cG=bW&(SY_15^cr);cH=bE^cD;cD=cs^cH^cq^cu;cI=SY_2^(SY_1&cr);cJ=~(cG^cD)|~(cF^cI);cD=~ah&(cu^aP);cu=cJ|(cD^b9);cD=~(am^cE)&(cx^bd);cx=cu|~(cD^cd);cu=~(SY_8^cr)&~aR;cr=b5^cu^cB;cu=cq^cz;cz=~(aX^cu)&(cC^aQ);cB=cq^cz^ck;cz=cx|~cr|~cB;cr=(cu^cm)&~(SY_14^cq);cq=cz|(cr^cp);cr=~(cj^cH)&~(SY_20^bE);
bE=cq|(SY_20^cr);DL_M2=~bQ|~bE;bE=~SY_22&~SY_23;bQ=~SY_7&(bE^af);cq=bE^bQ;cr=cq^al;cu=bE^aa;cx=SY_0^cu;cz=cx&~SY_18;cB=SY_19&~cz;cC=cr^cz^cB;cD=cC&~SY_13;cC=bE^au;au=(cD^aq)&~cC;cE=ay^au;au=cz^cE;cF=aG^cq;cG=~(cz^cF)&~aI;cz=cG^cD;cH=bE^aM^cz;cI=cH&(bB^au);cJ=cI^au;au=cz^cJ;cK=bQ^aU;cL=cK^au;cM=bQ^bK;bK=cB^cM^cE;cE=~(cz^bK)&cL;bK=cE^cJ;cz=SY_23^bE;cN=cG^cz^bK;cO=b4^cN;cP=bE^at;at=~cP&(SY_15^cO);cQ=cB^cD^at;at=b8^cq;cR=bK^at^cQ;bK=(SY_1&cO)^cL;cL=cR|(SY_2^bK);bK=ah&(cE^aP);cE=cL|(bK^b9);bK=cz^b6;b6=(bK^au)&(cG^bd);
au=bE^aJ;cG=cE|~(b6^au);b6=SY_8^bQ;bQ=(aS^cN)&~b6;cE=cH^bQ^b5;bQ=cD^cN;cH=(aB^bQ)&(cI^aQ);cI=bk^cD^cH;cH=cG|cE|cI;cE=(bh^bQ)&~(SY_14^cD);bQ=bE^aN;aN=cH|~(cE^bQ);cD=bg^cq;cq=cB^cJ^cD;cE=cq&(SY_20^cB);cq=aN|(SY_20^cE);aN=~cx&~SY_18;cx=~SY_19&aN;cB=cr^aN^cx;cE=~cB&~SY_13;cB=~(cE^aq)&~cC;aq=bm^cB;cB=aN^aq;cG=(aN^cF)&~bn;aN=cG^cE;cH=bE^bp^aN;cI=~cH&(bB^cB);cJ=cI^cB;cB=aN^cJ;cL=cK^cB;cN=aN^aq^cx^cM;aq=~cN&cL;cN=aq^cJ;cO=cz^cN;cQ=cO^cG^b4;b4=cP&(SY_15^cQ);cP=cx^cE^cN;cN=cP^b4^at;b4=SY_2^(SY_1&cQ);cP=cN|(cL^b4);
b4=~ah&(aq^aP);aq=cP|~(b4^b9);b4=~(bK^cB)&(cG^bd);cB=aq|~(b4^au);aq=(SY_8^cQ)&~b6;b4=aq^b5^cH;aq=aN^cO;aN=(aB^aq)&(cI^aQ);cG=aN^cE^bk;aN=cB|~b4|~cG;b4=~(aq^bh)&~(SY_14^cE);aq=aN|(b4^bQ);aN=cD^cx^cJ;b4=~aN&~(SY_20^cx);aN=aq|(SY_20^b4);DL_M4=~cq|~aN;aq=~SY_23&an;an=~SY_7&~(aq^af);af=aq^an;aN=af^al;al=aq^aa;aa=SY_0^al;b4=~aa&~SY_18;bk=b4^aN;bQ=SY_19&~b4;cq=~(bQ^bk)&~SY_13;cx=aq^bV;bV=SY_11^cx;cB=(cq^bT)&bV;cE=ay^cB;cB=b4^cE;cG=af^aG;aG=b4^cG;cH=aG&~aI;cI=cH^cq;cJ=aq^aM;aM=cI^cJ;cL=aM&~(aD^cB);cN=cL^cB;cB=cN^cI;
cO=an^aU;aU=cO^cB;cP=an^b_;b_=bQ^cI^cP^cE;cE=~b_&~aU;b_=aq^cg;cg=a_^b_;a_=cH^cg^cE^cN;cI=SY_1^cx;cx=SY_0^cI;cQ=cx&~(SY_15^a_);cR=b8^af;b8=cQ^cE^cR;cQ=bQ^cN;cN=cq^cQ^b8;b8=(SY_1&~a_)^aU;aU=~cN|~(SY_2^b8);b8=ah&(cE^aP);cN=aU|(b8^b9);aU=b_^cl;b8=~(aU^cB)&(cH^bd);cl=aq^aJ;aJ=cN|(b8^cl);b8=SY_8^an;an=~(SY_8^a_)&~b8;a_=an^b5^aM;an=cE^cB;aM=b_^az;az=~(aM^an)&(cL^aQ);cB=ck^cq^az;az=aJ|a_|cB;aJ=SY_1^cg;a_=~(aJ^an)&~(SY_14^cq);an=aq^bR;bR=az|(a_^an);az=bg^af;a_=~(az^cQ)&(SY_20^bQ);bg=bR|~(SY_20^a_);a_=aa&~SY_18;aa=a_^aN;
aN=~SY_19&a_;bQ=(aN^aa)&~SY_13;bR=~(bQ^bT)&bV;cq=bm^bR;bR=a_^cq;cB=a_^cG;cE=~cB&~bn;cH=cE^bQ;cL=aq^bp;bp=cH^cL;cN=~bp&~(aD^bR);cQ=cN^bR;bR=cQ^cH;cS=cO^bR;cT=aN^cH^cq;cq=~(cP^cT)&~cS;cH=cq^cQ^cE^cg;cT=~cx&~(SY_15^cH);cU=aN^cQ;cQ=cR^cU^cq^cT;cT=SY_2^(SY_1&~cH);cV=~(bQ^cQ)|~(cS^cT);cQ=~ah&(cq^aP);cS=cV|~(cQ^b9);cQ=(aU^bR)&(cE^bd);cE=cS|(cQ^cl);cQ=~(SY_8^cH)&~b8;cH=bp^cQ^b5;bp=cq^bR;bR=~(aM^bp)&(cN^aQ);cq=bR^bQ^ck;bR=cE|~cH|~cq;cq=(aJ^bp)&~(SY_14^bQ);bp=bR|~(cq^an);bQ=(az^cU)&~(SY_20^aN);aN=bp|~(SY_20^bQ);
DL_M5=~bg|~aN;aN=SY_19&~a_;bg=(aN^aa)&~SY_13;aa=~(bg^bT)&bV;bp=ay^aa;aa=a_^bp;a_=~cB&~aI;bQ=bg^a_;bR=bQ^cJ;cq=bR&(aD^aa);cB=cq^aa;aa=a_^cB;cE=bg^aa;cH=cO^cE;cJ=bp^cP^bQ;bp=~(aN^cJ)&~cH;bQ=cg^bp^aa;aa=cx&~(SY_15^bQ);cJ=bg^aa^cR;aa=aN^cB;cB=aa^bp^cJ;cJ=SY_2^(SY_1&bQ);cN=~cB|~(cH^cJ);cB=~ah&(bp^aP);cH=cN|(cB^b9);cB=(aU^cE)&(a_^bd);a_=cH|(cB^cl);cB=(SY_8^bQ)&~b8;bQ=cB^b5^bR;bR=bp^cE;bp=(aM^bR)&(cq^aQ);cq=ck^bg^bp;bp=a_|bQ|~cq;a_=~(aJ^bR)&~(SY_14^bg);bg=bp|(a_^an);a_=~(az^aa)&(SY_20^aN);aa=bg|(SY_20^a_);aN=~SY_19&b4;
a_=~(aN^bk)&~SY_13;bg=(a_^bT)&bV;bk=bm^bg;bg=b4^bk;b4=aG&~bn;aG=a_^b4;bp=cL^aG;bQ=~bp&(aD^bg);bR=bQ^bg;bg=b4^bR;cq=a_^bg;cB=cO^cq;cE=bk^cP^aG;aG=~(aN^cE)&~cB;bk=aG^cg^bg;bg=~cx&~(SY_15^bk);cx=aN^bR;bR=aG^cx^a_^bg;bg=(SY_1&bk)^cB;cB=~(cR^bR)|~(SY_2^bg);bg=ah&(aG^aP);bR=cB|~(bg^b9);bg=~(aU^cq)&(b4^bd);b4=bR|(bg^cl);bg=(SY_8^bk)&~b8;bk=bp^bg^b5;bg=aG^cq;aG=(aM^bg)&(bQ^aQ);bp=ck^a_^aG;aG=b4|~bk|bp;b4=(aJ^bg)&~(SY_14^a_);a_=aG|~(b4^an);an=(az^cx)&~(SY_20^aN);aG=a_|(SY_20^an);DL_M6=~aa|~aG;aa=~SY_19&bM;an=(aa^bP)&~SY_13;
aG=(an^bT)&~bX;aN=ay^aG;ay=bM^aN;aG=cc&~aI;aI=aG^an;a_=aI^cA;b4=~a_&~(aD^ay);bg=b4^ay;ay=aI^bg;bk=cn^ay;bp=aa^aj^aI^aN;aI=~bp&~bk;aN=bg^aG^aI;bp=SY_15^cb;bM=bW&(bp^aN);bP=aa^bg;bg=bM^aI^bP;bM=cs^an^bg;bg=cb^aN;aN=(SY_1&~bg)^SY_2^bk;bk=ah&(aI^aP);bQ=~bM|~aN|(bk^b9);aN=(am^ay)&(aG^bd);aG=bQ|~(aN^cd);aN=(SY_8^bg)&~aR;bg=b5^aN^a_;aN=aI^ay;ay=(aX^aN)&(b4^aQ);aI=ay^an^ck;ay=aG|~bg|aI;aG=(cm^aN)&~(SY_14^an);an=ay|(aG^cp);ay=~(cj^bP)&~(SY_20^aa);aa=an|~(SY_20^ay);an=SY_19&~co;ay=~(an^bJ)&~SY_13;aG=~(ay^bT)&~bX;aI=bm^aG;
aG=co^aI;aN=~cw&~bn;a_=aN^ay;b4=a_^ch;bg=b4&~(aD^aG);bk=bg^aG;aG=a_^bk;bm=cn^aG;bn=aj^a_^an^aI;aI=~bn&~bm;a_=aI^bk;bn=cb^aN^a_;bJ=~bW&(SY_15^bn);bM=an^ay^cs;bP=bJ^a_^bM;a_=(SY_1&~bn)^SY_2^bm;bm=~ah&(aI^aP);ah=~bP|~a_|~(bm^b9);a_=~(am^aG)&(aN^bd);aN=ah|~(a_^cd);ah=(SY_8^bn)&~aR;a_=b5^ah^b4;ah=aI^aG;aG=(aX^ah)&(bg^aQ);aI=ck^ay^aG;aG=aN|a_|~aI;aI=~(cm^ah)&~(SY_14^ay);ah=aG|~(aI^cp);ay=bk^an^cj;aG=ay&(SY_20^an);an=ah|~(SY_20^aG);DL_M1=~an|~aa;aa=SY_0^aT;ah=~aV&~SY_18;an=SY_19&~ah;ay=an^ah^aa;aG=ay&~SY_13;
ay=~(ah^bC)&~by;aI=aG^ay;aN=ag^aH^aI;aT=(aG^ao)&bs;a_=bx^aT;aT=ah^a_;ah=~aN&~(aT^bB);b4=ah^aT;aT=ay^b4;b9=aG^aT;bg=bI^b9;bk=an^a_^aA^aI;aI=~bk&bg;a_=aI^bA^aT;aT=ag^aw;bk=aT&(a_^bo);bm=b4^an^bO;b4=SY_14^aG;bn=bm^b4^bN;bJ=aI^bk^bn;bk=ac&(a_^bh);bn=bz^bk^bg;bg=~aF&(aI^aP);aI=~bJ|bn|~(bg^ak);bg=SY_0^aK;aK=(b9^bg)&(ay^bd);ay=aI|(aK^bD);aI=~(a_^aS)&~bc;aK=aN^aI^b5;aI=aG^a_;aN=~(aB^aI)&(ah^aQ);ah=aG^aN^bv;aG=ay|~aK|ah;ah=(b7^aI)&~b4;ay=ag^aZ;aI=aG|(ah^ay);ah=~bm&(SY_20^an);an=aI|(SY_20^ah);ah=aV&~SY_18;aG=~SY_19&ah;
aI=aa^ah^aG;aa=~aI&~SY_13;aI=(ah^bC)&~bq;aK=aI^aa;aN=aK^ag^aL;ag=~(aa^ao)&bs;aV=bl^ag;ag=ah^aV;ah=aN&~(bB^ag);a_=ah^ag;ag=aK^a_;b4=bI^ag;b9=aG^aA^aK;aA=~(aV^b9)&b4;aK=aA^bA^a_;aV=aI^aK;aK=~aT&(aV^bo);aT=aA^aK^bN;aK=a_^aG^bO;a_=SY_14^aa;b9=a_^aK^aT;aT=ac&(aV^bh);bk=b4^aT^bz;aT=aF&(aA^aP);aA=~b9|bk|(aT^ak);aT=~(bg^ag)&(aI^bd);ag=aA|(aT^bD);aA=~(aS^aV)&~bc;aI=aN^aA^b5;aA=aa^aV;aN=~(aB^aA)&(ah^aQ);ah=bv^aa^aN;aa=ag|aI|~ah;ag=~(b7^aA)&~a_;ah=aa|~(ag^ay);aa=aK&~(SY_20^aG);ag=ah|(SY_20^aa);DL_M8=~an|~ag;aa=SY_0^bb;
ag=bj&~SY_18;ah=SY_19&~ag;an=ah^ag^aa;ay=~an&~SY_13;an=(ay^ao)&~bF;aA=bx^an;an=ag^aA;aG=(ag^bL)&~by;ag=ay^aG;aI=SY_23^aH^ag;aK=~aI&(aE^an);aN=aK^an;an=aG^aN;aT=ay^an;aV=bS^aT;a_=bU^aA^ag;ag=~(ah^a_)&aV;aA=an^SY_22^ag;an=SY_23^aw;a_=~an&(aA^bo);b4=ag^a_^ay^bY;a_=ah^aN;aN=ac&~(aA^bh);b9=aN^aV^bz;aN=~(a_^b4)|b9;aV=aF&(ag^aP);ag=aN|~(aV^ak);aN=~(bw^aT)&(aG^bd);aG=ag|(aN^bH);ag=(aS^aA)&~aY;aN=ag^aI^b5;ag=ay^aA;aA=(aB^ag)&(aK^aQ);aI=aA^ay^bv;aA=aG|~aN|aI;aG=(b7^ag)&~(SY_14^ay);ag=SY_23^aZ;ay=aA|~(aG^ag);
aA=~(bu^a_)&(SY_20^ah);ah=ay|~(SY_20^aA);ay=~bj&~SY_18;aA=~SY_19&ay;aG=aa^ay^aA;aa=aG&~SY_13;aG=~(aa^ao)&~bF;aI=bl^aG;aG=ay^aI;aK=~(ay^bL)&~bq;ay=aa^aK;aN=ay^SY_23^aL;aT=aN&(aE^aG);aE=aT^aG;aG=aK^aE;aV=aa^aG;a_=bS^aV;b4=bU^aA^ay;ay=~(aI^b4)&a_;aI=aA^aE;aE=aa^aI^ay^bY;b4=SY_22^ay^aG;aG=an&(b4^bo);an=ac&~(b4^bh);b9=bz^an^a_;an=~(aG^aE)|b9;aE=~aF&(ay^aP);ay=an|(aE^ak);an=(bw^aV)&(aK^bd);aE=ay|(an^bH);an=(b4^aS)&~aY;ay=an^aN^b5;an=aa^b4;aG=(aB^an)&(aT^aQ);aK=aa^aG^bv;aG=aE|ay|~aK;ay=~(b7^an)&~(SY_14^aa);aa=aG|(ay^ag);
ag=(bu^aI)&~(SY_20^aA);an=aa|~(SY_20^ag);DL_M11=~ah|~an;aa=SY_0^cr;ag=~cu&~SY_18;ah=SY_19&~ag;an=ag^ah^aa;ay=an&~SY_13;an=(ag^cF)&~bq;aA=an^ay;aE=bE^aL^aA;aG=~(ay^ao)&~cC;aI=bl^aG;aG=ag^aI;ag=~aE&~(bB^aG);aK=ag^aG;aG=aA^aK;aN=cK^aG;aT=aI^cM^aA;aA=~(ah^aT)&aN;aI=aA^cz^aK;aT=an^aI;aI=bE^aw;aw=~aI&~(bo^aT);aV=ah^aK;aK=aA^aw^aV;aw=ay^at^aK;aK=ac&(bh^aT);aY=aN^aK^bz;aK=aF&(aA^aP);aA=~aw|aY|(aK^ak);aw=SY_0^bK;aK=(aG^aw)&(an^bd);an=aA|~(aK^au);aA=(aS^aT)&~b6;aG=aE^aA^b5;aA=ay^aT;aE=(aB^aA)&(ag^aQ);ag=aE^ay^bv;
aE=an|~aG|~ag;ag=(b7^aA)&~(SY_14^ay);an=bE^aZ;ay=aE|~(ag^an);ag=(cD^aV)&(SY_20^ah);ah=ay|(SY_20^ag);ag=cu&~SY_18;ay=~SY_19&ag;aA=ag^ay^aa;aa=~aA&~SY_13;aA=~(ag^cF)&~by;aE=aA^aa;aG=aH^bE^aE;aK=(aa^ao)&~cC;aN=bx^aK;aK=ag^aN;ag=aG&~(bB^aK);aT=ag^aK;aK=aE^aT;aV=cK^aK;aY=ay^aN^aE^cM;aE=~aY&aV;aN=aE^aT;aY=aA^cz^aN;aZ=aI&~(aY^bo);aI=aZ^ay^aN;aN=aI^aa^at;at=ac&(aY^bh);aI=aV^at^bz;at=~aF&(aE^aP);aE=~aN|aI|~(at^ak);at=~(aw^aK)&(aA^bd);aw=aE|~(at^au);at=(aS^aY)&~b6;au=at^aG^b5;at=aa^aY;aA=(aB^at)&(ag^aQ);ag=bv^aa^aA;
aA=aw|au|ag;ag=~(b7^at)&~(SY_14^aa);aa=aA|(ag^an);ag=ay^aT^cD;an=~ag&~(SY_20^ay);ag=aa|(SY_20^an);DL_M12=~ah|~ag;aa=bt^ae;ag=bG&~SY_18;ah=ag^aa;an=SY_19&~ag;at=~(an^ah)&~SY_13;au=SY_21^ao;aw=(at^au)&~bX;ay=bx^aw;aw=ag^ay;aA=ag^aC;aB=aA&~by;aE=at^aB;aG=ax^aH;aI=aE^aG;aK=~aI&(aD^aw);aN=aK^aw;aw=aB^aN;aS=at^aw;aT=cn^aS;aV=an^aj^aE;aE=~(ay^aV)&~aT;ay=aE^aw;aw=~bZ&~(ay^bp);aV=an^aN;aN=at^aw^aV;aw=aE^cs^aN;aN=ac&~(ay^cm);aY=bz^aN^aT;aN=~aF&(aE^aP);aT=aw|~aY|~(aN^ak);aw=SY_0^am;am=~(aS^aw)&(aB^bd);aB=aT|~(am^cd);am=a0^ad;
a0=(ay^am)&~aR;ay=b5^a0^aI;a0=aE^aS;aE=(aX^a0)&(aK^aQ);aI=aO^au;aK=at^aE^aI;aE=aB|~ay|aK;ay=ac^cb;aB=~(ay^a0)&~(SY_14^at);a0=ao^aW;ao=ax^a0;at=aE|~(aB^ao);aB=(cj^aV)&(SY_20^an);an=at|~(SY_20^aB);at=~bG&~SY_18;aB=at^aa;aa=~SY_19&at;aE=(aa^aB)&~SY_13;aK=~(aE^au)&~bX;aN=bl^aK;aK=at^aN;aO=at^aC;aC=~aO&~bq;aS=aC^aE;aT=ax^aL;ax=aS^aT;aV=ax&(aD^aK);aW=aV^aK;aK=aW^aS;aY=cn^aK;aZ=aN^aa^aj;aN=~(aS^aZ)&~aY;aS=aN^aW;aZ=aC^aS;a_=bZ&~(bp^aZ);b4=cs^aa^a_;a_=aE^aS^b4;aS=ac&~(cm^aZ);b4=aS^aY^bz;aS=aF&(aN^aP);aY=a_|~b4|(aS^ak);
aS=(aK^aw)&(aC^bd);aC=aY|~(aS^cd);aS=(am^aZ)&~aR;aY=ax^aS^b5;ax=aN^aK;aK=(aX^ax)&(aV^aQ);aN=aK^aE^aI;aK=aC|aY|~aN;aC=(ay^ax)&~(SY_14^aE);ax=aK|(aC^ao);aC=cj^aa^aW;aE=~aC&~(SY_20^aa);aa=ax|~(SY_20^aE);DL_M9=~an|~aa;aa=SY_19&~at;an=(aa^aB)&~SY_13;ax=~(an^au)&~bX;aB=bx^ax;ax=at^aB;at=~aO&~by;aC=at^an;aE=aC^aG;aG=~aE&~(aD^ax);aK=aG^ax;ax=aC^aK;aN=cn^ax;aO=aC^aB^aa^aj;aB=~aO&~aN;aC=aB^aK;aO=at^aC;aS=~bZ&~(aO^bp);aV=an^aa^cs;aW=aC^aS^aV;aC=ac&(aO^cm);aS=bz^aC^aN;aC=aF&(aB^aP);aB=aW|~aS|~(aC^ak);aC=(aw^ax)&(at^bd);
at=aB|~(aC^cd);ax=~(am^aO)&~aR;aB=b5^ax^aE;ax=an^aO;aC=~(aX^ax)&(aG^aQ);aE=aC^an^aI;aC=at|~aB|~aE;at=~(ay^ax)&~(SY_14^an);an=aC|~(at^ao);at=aa^aK^cj;ax=at&(SY_20^aa);aa=an|(SY_20^ax);an=~SY_19&ag;at=~(an^ah)&~SY_13;ah=(at^au)&~bX;ax=bl^ah;ah=ag^ax;ag=aA&~bq;aA=at^ag;aB=aT^aA;aC=aB&~(aD^ah);aE=aC^ah;ah=ag^aE;aG=at^ah;aK=cn^aG;aN=aj^ax^aA;aj=~(an^aN)&~aK;ax=aj^ah;ah=bZ&~(ax^bp);aA=an^aE;aE=at^aA^ah^cs;ah=ac&(ax^cm);aN=aK^ah^bz;ah=(aj^aE)|~aN;aE=~aF&(aj^aP);aj=ah|(aE^ak);ah=~(aw^aG)&(ag^bd);ag=aj|~(ah^cd);
ah=~(ax^am)&~aR;aj=ah^aB^b5;ah=at^ax;am=~(ah^aX)&(aC^aQ);aw=at^am^aI;am=ag|aj|aw;ag=(ay^ah)&~(SY_14^at);ah=am|(ag^ao);ag=~(cj^aA)&~(SY_20^an);aj=ah|(SY_20^ag);DL_M10=~aa|~aj;aa=af^ae;ae=al&~SY_18;af=ae^aa;ag=SY_19&~ae;ah=~(ag^af)&~SY_13;aj=~(ah^au)&bV;am=bl^aj;aj=ae^am;an=ae^cG;ao=~an&~bq;at=ah^ao;aw=aq^aL;ax=at^aw;ay=~ax&(aD^aj);aA=ay^aj;aj=ao^aA;aB=ah^aj;aC=cO^aB;aE=cP^ag^at;at=~(am^aE)&~aC;am=at^aj;aj=SY_15^cg;aE=cI&(aj^am);aG=ag^aA;aA=cR^aG^ah^aE;aE=ac&~(aJ^am);aK=aC^aE^bz;aC=(at^aA)|~aK;aA=aF&(at^aP);
aE=aC|(aA^ak);aA=SY_0^aU;aC=~(aB^aA)&(ao^bd);ao=aE|(aC^cl);aC=b_^ad;ad=~(aC^am)&~b8;am=ad^ax^b5;ad=at^aB;at=~(aM^ad)&(ay^aQ);ax=at^ah^aI;at=ao|~am|~ax;am=SY_0^aJ;ao=~(am^ad)&~(SY_14^ah);ad=aq^a0;a0=at|(ao^ad);ah=~(az^aG)&(SY_20^ag);ag=a0|~(SY_20^ah);a0=~al&~SY_18;ah=a0^aa;aa=~SY_19&a0;al=(aa^ah)&~SY_13;ao=(al^au)&bV;at=bx^ao;ao=a0^at;ax=a0^cG;ay=ax&~by;aB=al^ay;aE=aq^aH;aq=aE^aB;aG=aq&(aD^ao);aH=aG^ao;ao=ay^aH;aK=al^ao;aL=cO^aK;aN=cP^aB^aa^at;at=~aN&~aL;aB=at^ao;ao=~cI&(aB^aj);aN=cR^at^ao;ao=aa^aH;aH=ao^al^aN;
aN=ac&~(aB^aJ);aO=aN^aL^bz;aL=~aF&(at^aP);aN=aH|~aO|~(aL^ak);aH=(aK^aA)&(ay^bd);ay=aN|(aH^cl);aH=~(aB^aC)&~b8;aB=aH^aq^b5;aq=at^aK;at=~(aM^aq)&(aG^aQ);aG=al^at^aI;at=ay|aB|aG;ay=(am^aq)&~(SY_14^al);al=at|~(ay^ad);aq=(az^ao)&~(SY_20^aa);aa=al|~(SY_20^aq);DL_M13=~ag|~aa;aa=SY_19&~a0;ag=(aa^ah)&~SY_13;ah=(ag^au)&bV;al=bl^ah;ah=a0^al;a0=ax&~bq;ao=a0^ag;aq=ao^aw;at=~aq&~(aD^ah);aw=at^ah;ah=aw^ao;ax=cO^ah;ay=ao^aa^al;al=~(cP^ay)&~ax;ao=al^aw;ay=a0^ao;aB=cI&(aj^ay);aG=ag^aB^aa^cR;aB=ac&(aJ^ay);aH=bz^aB^ax;ax=(ao^aG)|~aH;
ao=~aF&(al^aP);aB=ax|(ao^ak);ao=(ah^aA)&(a0^bd);a0=aB|(ao^cl);ao=(aC^ay)&~b8;ax=aq^ao^b5;ao=al^ah;ah=(aM^ao)&(at^aQ);al=aI^ag^ah;ah=a0|~ax|al;a0=~(am^ao)&~(SY_14^ag);ag=ah|(a0^ad);a0=aw^aa^az;ah=~a0&(SY_20^aa);a0=ag|(SY_20^ah);aa=~SY_19&ae;ag=~(aa^af)&~SY_13;af=~(ag^au)&bV;ah=bx^af;af=ae^ah;ae=~an&~by;al=ae^ag;an=al^aE;ao=an&~(aD^af);aq=ao^af;af=aq^al;at=cO^af;au=aa^cP^al;al=~(ah^au)&~at;ah=al^aq;au=ae^ah;aw=~cI&(au^aj);aj=aw^aa^ah;ah=cR^ag^aj;aj=ac&(au^aJ);ac=at^aj^bz;aj=aF&(al^aP);at=ah|~ac|~(aj^ak);
ac=~(af^aA)&(ae^bd);ae=at|(ac^cl);ac=(aC^au)&~b8;ah=an^ac^b5;ac=al^af;af=(aM^ac)&(ao^aQ);aj=ag^af^aI;af=ae|ah|~aj;ae=(am^ac)&~(SY_14^ag);ac=af|~(ae^ad);ad=az^aa^aq;ae=ad&~(SY_20^aa);aa=ac|(SY_20^ae);DL_M14=~a0|~aa;a0=DL_M8|DL_M9|DL_M10|DL_M11;aa=DL_M12|DL_M13|DL_M14|DL_M15;ac=DL_M0|DL_M1|DL_M2|DL_M3;ad=DL_M4|DL_M5|DL_M6|DL_M7;ae=ac|ad|a0|aa;DL_ANY=ae&SB_VAL;}ALWAYS_INLINE void ru4_scalar_11chk_v51(void){u1 r0=0u,r1=0u;
r0=x1(Y21,((u1)(DL_U4&1u)));B6=x1(Y21,((u1)((DL_U4>>1)&1u)));B0=a1(r0,B6);r0=x1(Y21,B0);B1=a1(not1(r0),not1(Y22));B2=x1(Y22,B0);B5=x1(((u1)((DL_U4>>1)&1u)),B2);B3=x1(B1,B5);B4=x1(Y2,Y3);r0=x1(Y23,((u1)((DL_U4>>2)&1u)));r1=x1(Y23,B1);B7=a1(r0,not1(r1));B9=x1(Y24,B7);B8=x1(Y6,B9);B15=x1(B4,B8);B13=x1(B3,B15);B10=a1(Y0,((u1)((DL_U4>>3)&1u)));B11=x1(Y1,B10);B12=x1(((u1)((DL_U4>>2)&1u)),B11);B17=x1(Y19,Y21);B14=x1(Y23,((u1)(DL_U4&1u)));B23=x1(B9,B14);
B16=x1(Y7,B6);r0=x1(B23,B16);B6=a1(not1(Y7),not1(r0));B19=x1(Y8,B6);B18=x1(B19,B23);B20=x1(B17,B18);r0=x1(Y13,B20);B21=x1(B12,r0);B22=x1(((u1)((DL_U4>>3)&1u)),B12);r0=x1(Y0,B22);r1=x1(Y21,r0);r0=x1(Y18,r1);B24=x1(B23,r0);B25=a1(B24,not1(Y18));B26=a1(Y19,not1(B25));B27=x1(Y20,B26);B28=x1(B25,B27);r0=x1(B21,B28);B29=a1(r0,not1(Y13));B30=x1(Y14,B29);B34=x1(Y4,B12);B31=a1(B34,not1(Y4));
B32=x1(B5,r1);B35=x1(B30,B32);B33=x1(B5,B23);B5=x1(Y11,B33);B23=a1(not1(B35),B5);B37=x1(B31,B23);B39=x1(B37,B27);B36=x1(Y5,((u1)((DL_U4>>3)&1u)));B38=x1(B25,B36);r0=x1(B20,B38);r1=x1(Y5,B31);B40=a1(r0,not1(r1));B44=x1(B40,B30);r1=x1(B39,B44);B39=x1(Y6,B19);B41=x1(Y2,B39);B42=x1(Y11,Y12);B43=x1(B14,B3);r0=x1(B42,B43);B45=x1(B41,r0);B50=x1(r1,B45);B46=x1(((u1)(DL_U4&1u)),((u1)((DL_U4>>1)&1u)));
r1=x1(Y23,B8);B47=x1(B22,r1);r1=x1(B31,B44);B44=x1(B47,r1);B48=x1(Y23,B3);r1=x1(B48,B38);B38=x1(Y9,B17);B17=x1(B38,B42);B49=x1(B17,B37);r0=x1(r1,B49);B51=a1(B44,not1(r0));B52=x1(B25,B51);r1=x1(B40,B52);B56=x1(Y10,B17);B53=x1(B56,B37);B37=x1(B30,B53);B54=x1(r1,B37);B55=x1(B46,B54);r0=x1(B39,B55);B57=a1(B50,r0);B58=x1(B57,r1);B50=x1(B30,B58);
r1=x1(B13,B50);r0=x1(r1,B49);B59=x1(Y9,Y10);B49=x1(B51,B59);r1=a1(r0,B49);r0=x1(r1,B35);B67=x1(Y10,Y11);B35=x1(r0,B67);B60=a1(not1(B24),not1(Y18));B61=a1(not1(Y19),B60);B62=x1(Y20,B61);B63=x1(B60,B62);r0=x1(B21,B63);B64=a1(not1(r0),not1(Y13));B65=x1(Y14,B64);r0=x1(B65,B13);B66=a1(not1(B34),not1(Y4));B34=x1(B65,B32);B32=a1(B34,B5);B5=x1(B66,B32);B68=x1(B17,B5);B17=x1(r0,B68);
B70=x1(B5,B62);B69=x1(B60,B36);r1=x1(B20,B69);r0=x1(Y5,B66);B20=a1(not1(r1),not1(r0));r0=x1(B20,B65);r1=x1(B70,r0);B70=x1(r1,B45);r1=x1(B66,B47);B45=x1(r0,r1);r0=x1(B48,B69);r1=x1(r0,B68);B47=a1(not1(B45),not1(r1));B68=x1(B60,B47);B71=x1(B20,B68);B69=x1(B56,B5);B72=x1(B71,B69);B5=x1(B65,B72);B56=x1(B46,B5);r1=x1(B39,B56);B46=a1(B70,r1);B70=x1(B46,B71);
r1=x1(B17,B70);B17=x1(B47,B59);r0=a1(r1,B17);r1=x1(r0,B34);B34=x1(r1,B67);B59=x1(B53,B58);r0=x1(B29,B59);r1=x1(B1,B2);B2=x1(B15,r1);B15=x1(B12,B2);r1=x1(r0,B15);r0=a1(not1(r1),not1(B30));r1=x1(B11,B33);B30=x1(Y0,r1);r1=x1(Y14,B30);B33=x1(Y15,r1);B67=x1(r0,B33);B73=x1(B46,B72);r1=x1(B64,B73);r0=x1(r1,B15);r1=a1(r0,not1(B65));B15=x1(r1,B33);
B33=x1(B13,B59);B72=x1(Y17,B22);B74=x1(B33,B72);r0=x1(Y16,B38);B22=x1(Y10,r0);r0=x1(B36,B22);B38=x1(B2,r0);B75=x1(B58,B38);r1=x1(Y15,B2);B2=x1(((u1)((DL_U4>>3)&1u)),r1);r1=x1(B59,B2);r0=a1(B30,r1);B76=x1(Y15,Y16);B58=x1(r0,B76);B59=a1(B75,B58);B75=x1(Y16,Y17);r0=x1(B59,B75);r1=a1(B74,r0);B77=x1(Y17,B24);B24=x1(r1,B77);B74=x1(B13,B73);B13=x1(B74,B72);
B72=x1(B38,B70);r1=x1(B73,B2);r0=a1(not1(B30),r1);B2=x1(r0,B76);B30=a1(not1(B72),B2);r1=x1(B30,B75);r0=a1(not1(B13),r1);B13=x1(r0,B77);r0=x1(Y1,((u1)((DL_U4>>2)&1u)));r1=x1(B33,r0);B38=x1(B74,r0);r0=a1(not1(r1),B11);B70=x1(Y1,B41);r1=x1(r0,B70);B41=x1(r1,B55);r1=a1(not1(B38),B11);r0=x1(r1,B70);B11=x1(r0,B56);r0=x1(Y3,B12);B55=x1(((u1)((DL_U4>>1)&1u)),r0);B38=x1(B57,B4);r1=a1(not1(B55),B38);
B56=x1(Y4,r0);B70=x1(r1,B56);B72=x1(B46,B4);r0=a1(B55,B72);B55=x1(r0,B56);r0=x1(Y8,B33);r1=a1(r0,not1(B19));B33=x1(Y8,Y9);r0=x1(r1,B33);B56=x1(r0,B44);r0=x1(Y8,B74);r1=a1(r0,not1(B19));r0=x1(r1,B33);B19=x1(r0,B45);r0=x1(B40,B23);B33=x1(((u1)((DL_U4>>2)&1u)),B36);B36=x1(B33,B38);r1=x1(r0,B36);r0=x1(r1,B49);r1=x1(B39,B43);B38=x1(Y11,r1);r1=x1(r0,B38);
r0=x1(B23,B42);B39=a1(not1(r1),r0);B43=x1(Y12,B21);r1=x1(B39,B43);B21=x1(r1,B28);r1=x1(B20,B32);r0=x1(r1,B33);r1=x1(r0,B72);r0=x1(r1,B38);r1=x1(r0,B17);r0=x1(B32,B42);B17=a1(r1,r0);r0=x1(B17,B43);B17=x1(r0,B63);r0=x1(B12,B3);r1=x1(B9,r0);B9=x1(B54,r1);B3=x1(B5,r1);r1=x1(B59,B4);B5=x1(r1,B50);B4=x1(Y5,Y6);r1=x1(B48,B22);
r0=x1(Y17,r1);r1=x1(B4,r0);B12=x1(B5,r1);r0=x1(B30,B71);B5=x1(B65,B72);B22=x1(r0,B5);B28=x1(B22,r1);r1=x1(B27,B37);r0=x1(r1,B36);r1=x1(r0,B58);B30=x1(((u1)((DL_U4>>1)&1u)),B18);B18=x1(B52,B30);B22=x1(r1,B18);r1=x1(B62,B33);r0=x1(r1,B5);r1=x1(r0,B2);r0=x1(B69,B30);B2=x1(B68,r0);B5=x1(r1,B2);B33=x1(B40,B4);B30=x1(B20,B4);r0=x1(Y5,B26);
r1=x1(r0,B53);B36=x1(r1,B18);r1=x1(Y5,B61);B4=x1(r1,B2);r1=a1(not1(B9),B33);r0=x1(B14,B16);B2=x1(B8,r0);B8=x1(r1,B2);r1=a1(B3,B30);B3=x1(r1,B2);r1=a1(not1(B36),B27);r0=x1(Y20,((u1)(DL_U4&1u)));B2=x1(r1,r0);r1=a1(B4,not1(B62));B4=x1(r1,r0);RU4_T0=o1(o1(B22,not1(B12)),o1(B41,not1(B70)));RU4_T0=o1(RU4_T0,o1(o1(B8,B56),o1(not1(B35),not1(B21))));B8=o1(RU4_T0,o1(o1(B67,not1(B24)),B2));RU4_T1=o1(o1(B5,B28),o1(B11,B55));RU4_T1=o1(RU4_T1,o1(o1(B3,not1(B19)),o1(B34,B17)));B2=o1(RU4_T1,o1(o1(not1(B15),B13),B4));
RU4_OK0=not1(B8);RU4_OK1=not1(B2);}ALWAYS_INLINE u1 get_cv_done(u8 tag){u1 b0=(u1)(tag&1u),b1=(u1)((tag>>1)&1u),b2=(u1)((tag>>2)&1u);return select1(b2,select1(b1,select1(b0,CV_SLOT_7.done,CV_SLOT_6.done),select1(b0,CV_SLOT_5.done,CV_SLOT_4.done)),select1(b1,select1(b0,CV_SLOT_3.done,CV_SLOT_2.done),select1(b0,CV_SLOT_1.done,CV_SLOT_0.done)));}
ALWAYS_INLINE void set_cv_done(u8 tag){CV_SLOT_0.done=o1(CV_SLOT_0.done,(u1)(tag==0u));CV_SLOT_1.done=o1(CV_SLOT_1.done,(u1)(tag==1u));CV_SLOT_2.done=o1(CV_SLOT_2.done,(u1)(tag==2u));CV_SLOT_3.done=o1(CV_SLOT_3.done,(u1)(tag==3u));CV_SLOT_4.done=o1(CV_SLOT_4.done,(u1)(tag==4u));CV_SLOT_5.done=o1(CV_SLOT_5.done,(u1)(tag==5u));CV_SLOT_6.done=o1(CV_SLOT_6.done,(u1)(tag==6u));CV_SLOT_7.done=o1(CV_SLOT_7.done,(u1)(tag==7u));}
#define SEL8_B0_32(f) select32(b2,select32(b1,select32(b0,CV_B0_7.f,CV_B0_6.f),select32(b0,CV_B0_5.f,CV_B0_4.f)),select32(b1,select32(b0,CV_B0_3.f,CV_B0_2.f),select32(b0,CV_B0_1.f,CV_B0_0.f)))
#define SEL8_B0_64(f) select64(b2,select64(b1,select64(b0,CV_B0_7.f,CV_B0_6.f),select64(b0,CV_B0_5.f,CV_B0_4.f)),select64(b1,select64(b0,CV_B0_3.f,CV_B0_2.f),select64(b0,CV_B0_1.f,CV_B0_0.f)))
ALWAYS_INLINE void load_cv_slot(u8 tag){if((u1)((tag>>2u)&1u)){if((u1)((tag>>1u)&1u)){if((u1)(tag&1u)){CV_CUR=CV_SLOT_7;}else{CV_CUR=CV_SLOT_6;}}else{if((u1)(tag&1u)){CV_CUR=CV_SLOT_5;}else{CV_CUR=CV_SLOT_4;}}}else{if((u1)((tag>>1u)&1u)){if((u1)(tag&1u)){CV_CUR=CV_SLOT_3;}else{CV_CUR=CV_SLOT_2;}}else{if((u1)(tag&1u)){CV_CUR=CV_SLOT_1;}else{CV_CUR=CV_SLOT_0;}}}}
ALWAYS_INLINE void load_cv_b0(u8 tag){u1 b0=(u1)(tag&1u),b1=(u1)((tag>>1)&1u),b2=(u1)((tag>>2)&1u);CV_B0_CUR.b0_lo.w0=SEL8_B0_64(b0_lo.w0);CV_B0_CUR.b0_lo.w1=SEL8_B0_64(b0_lo.w1);CV_B0_CUR.b0_lo.w2=SEL8_B0_64(b0_lo.w2);CV_B0_CUR.b0_lo.w3=SEL8_B0_64(b0_lo.w3);CV_B0_CUR.b0_hi.w0=SEL8_B0_64(b0_hi.w0);CV_B0_CUR.b0_hi.w1=SEL8_B0_64(b0_hi.w1);CV_B0_CUR.b0_hi.w2=SEL8_B0_64(b0_hi.w2);CV_B0_CUR.b0_hi.w3=SEL8_B0_64(b0_hi.w3);CV_B0_CUR.cv3=SEL8_B0_32(cv3);CV_B0_CUR.cv6=SEL8_B0_32(cv6);CV_B0_CUR.cv7=SEL8_B0_32(cv7);}
static volatile u256_t FB_H0,FB_H1,FB_H2,FB_H3,FB_C0,FB_C1,FB_C2,FB_C3,FB_Q0,FB_Q1,FB_Q2,FB_Q3,FB_W0,FB_W1,FB_W2,FB_W3,FB_N0,FB_N1,FB_N2,FB_N3,FB_I0,FB_I1,FB_I2,FB_I3,FB_A0,FB_A1,FB_A2,FB_A3,FB_B0,FB_B1,FB_B2,FB_B3,FB_T,FB_U,FB_J,FB_H,FB_F,FB_P20,FB_P21,FB_P18;
static volatile u256_v q00,q01,q02,q03,q10,q11,q12,q13,q20,q21,q22,q23,q30,q31,q32,q33,q40,q41,q42,q43,q50,q51,q52,q53,q60,q61,q62,q63,q70,q71,q72,q73,q80,q81,q82,q83,q90,q91,q92,q93,qA0,qA1,qA2,qA3,qB0,qB1,qB2,qB3,qC0,qC1,qC2,qC3,qD0,qD1,qD2,qD3,qE0,qE1,qE2,qE3,qF0,qF1,qF2,qF3,qG0,qG1,qG2,qG3,qH0,qH1,qH2,qH3,qI0,qI1,qI2,qI3,qJ0,qJ1,qJ2,qJ3,qK0,qK1,qK2,qK3,qL0,qL1,qL2,qL3,qM0,qM1,qM2,qM3,qN0,qN1,qN2,qN3,qO0,qO1,qO2,qO3,qP0,qP1,qP2,qP3,qQ0,qQ1,qQ2,qQ3,qR0,qR1,qR2,qR3,qS0,qS1,qS2,qS3,qT0,qT1,qT2,qT3,qU0,qU1;
#define Z4(M) M(0)M(1)M(2)M(3)
#define ZP(M,...) M(0,__VA_ARGS__)M(1,__VA_ARGS__)M(2,__VA_ARGS__)M(3,__VA_ARGS__)
#define z1(B,P0,P1,P2) P0##B=vxn(CUR_B##B##_##P1.v,P2##B);P2##B=vd(CUR_B##B##_##P1.v,P2##B);
#define z2(B,P0,P1,P2) P0##B=vx(CUR_B##B##_##P1.v,P2##B);P2##B=va(CUR_B##B##_##P1.v,P2##B);
#define z3(B) S2P_pq_##B=vx(S2P_p_##B,S2P_q_##B);S2P_u18_##B=vx(vx(S2P_u3_##B,S2P_u7_##B),S2P_z0_##B);S2P_u19_##B=vx(vx(S2P_u4_##B,S2P_u8_##B),S2P_z1_##B);S2P_u20_##B=vx(vx(S2P_u5_##B,S2P_u9_##B),S2P_z2_##B);S2P_u21_##B=vx(vx(S2P_u10_##B,S2P_u6_##B),S2P_z3_##B);S2P_t74_##B=vx(S2P_u7_##B,S2P_z4_##B);S2P_t85_##B=vx(S2P_u8_##B,S2P_z5_##B);S2P_t96_##B=vx(S2P_u9_##B,S2P_z6_##B);S2P_pu25_##B=vx(S2P_u10_##B,S2P_z7_##B);S2P_t74z8_##B=vx(S2P_t74_##B,S2P_z8_##B);S2P_pu15_##B=vx(S2P_t74z8_##B,S2P_u5_##B);S2P_t85z9_##B=vx(S2P_t85_##B,S2P_z9_##B);S2P_pu16_##B=vx(S2P_t85z9_##B,S2P_u6_##B);S2P_pu17_##B=vx(vx(S2P_t96_##B,S2P_u7_##B),S2P_z10_##B);S2P_pu22_##B=vx(S2P_u1_##B,S2P_u18_##B);S2P_pu23_##B=vx(S2P_u19_##B,S2P_u2_##B);S2P_pu24_##B=vx(S2P_u20_##B,S2P_u3_##B);S2P_pc18_##B=vx(vx(vx(S2P_u18_##B,S2P_u21_##B),S2P_u4_##B),S2P_pu25_##B);S2P_pe25_##B=vx(vx(S2P_pu25_##B,S2P_u0_##B),S2P_z4_##B);S2P_pz14_##B=vx(S2P_u0_##B,S2P_u21_##B);S2P_ps022_##B=vx(S2P_u8_##B,S2P_pu25_##B);S2P_t85u19_##B=vx(S2P_t85_##B,S2P_u19_##B);S2P_t96u20_##B=vx(S2P_t96_##B,S2P_u20_##B);S2P_e23_##B=vx(vx(S2P_t74z8_##B,S2P_t85u19_##B),S2P_u9_##B);S2P_e24_##B=vx(vx(S2P_t85z9_##B,S2P_t96u20_##B),S2P_u10_##B);S2P_pe27_##B=vx(vx(S2P_u2_##B,S2P_t96_##B),S2P_t85u19_##B);S2P_pe28_##B=vx(S2P_u3_##B,S2P_t96u20_##B);S2P_Bz11_##B=vx(vx(S2P_u18_##B,S2P_pq_##B),S2P_t74_##B);S2P_pb22_##B=vx(S2P_Bz11_##B,S2P_ps022_##B);S2P_u1t85_##B=vx(S2P_u1_##B,S2P_t85_##B);S2P_t74z8u4_##B=vx(S2P_t74z8_##B,S2P_u4_##B);
#define z48(B,P0) P0##B=VZ;
#define z68(B) S2P_p_##B=vd(vd(CUR_B##B##_D11.v,q0##B),q1##B);S2P_q_##B=vo(q2##B,va(q3##B,q1##B));
#define z75(B) q1##B=vn(q1##B);q2##B=va(CUR_B##B##_D11.v,q0##B);q3##B=vx(CUR_B##B##_D11.v,q0##B);
#define z85(B) S2P_p_##B=vo(q2##B,va(q3##B,q1##B));S2P_q_##B=va(q2##B,q1##B);
#define z90(B) S2P_u0_##B=vn(CUR_B##B##_A0.v);q1##B=CUR_B##B##_A0.v;
#define z91(B) S2P_z0_##B=CUR_B##B##_A0.v;q0##B=vn(CUR_B##B##_A0.v);
#define ZC(W,K,U,A,Q) if((u1)((W>>K)&1u)){ZP(z1,U,A,Q)}else{ZP(z2,U,A,Q)}
ALWAYS_INLINE void s2_prefix_4blk(void){EV2S_SC=add16((u16)(S2P_CW2&0x7ffu),(u16)(S2P_CN2&0x7ffu));ZP(z48,q1)if(S2P_CW2&1u){Z4(z90)}else{S2P_u0_0=CUR_B0_A0.v;S2P_u0_1=CUR_B1_A0.v;S2P_u0_2=CUR_B2_A0.v;S2P_u0_3=CUR_B3_A0.v;}ZC(S2P_CW2,1,S2P_u1_,A1,q1)ZC(S2P_CW2,2,S2P_u2_,A2,q1)ZC(S2P_CW2,3,S2P_u3_,A3,q1)ZC(S2P_CW2,4,S2P_u4_,A4,q1)ZC(S2P_CW2,5,S2P_u5_,A5,q1)ZC(S2P_CW2,6,S2P_u6_,A6,q1)ZC(S2P_CW2,7,S2P_u7_,A7,q1)ZC(S2P_CW2,8,S2P_u8_,A8,q1)ZC(S2P_CW2,9,S2P_u9_,A9,q1)ZC(S2P_CW2,10,S2P_u10_,A10,q1)ZP(z48,q0)if(EV2S_SC&1u){Z4(z91)}else{S2P_z0_0=vn(CUR_B0_A0.v);S2P_z0_1=vn(CUR_B1_A0.v);S2P_z0_2=vn(CUR_B2_A0.v);S2P_z0_3=vn(CUR_B3_A0.v);}ZC(EV2S_SC,1,S2P_z1_,D1,q0)ZC(EV2S_SC,2,S2P_z2_,D2,q0)ZC(EV2S_SC,3,S2P_z3_,D3,q0)ZC(EV2S_SC,4,S2P_z4_,D4,q0)ZC(EV2S_SC,5,S2P_z5_,D5,q0)ZC(EV2S_SC,6,S2P_z6_,D6,q0)ZC(EV2S_SC,7,S2P_z7_,D7,q0)ZC(EV2S_SC,8,S2P_z8_,D8,q0)ZC(EV2S_SC,9,S2P_z9_,D9,q0)ZC(EV2S_SC,10,S2P_z10_,D10,q0)Z4(z75)if((EV2S_SC>>11)&1u){Z4(z68)}else{Z4(z85)}Z4(z3)}
#define z13(B) R0=vx(q2##B,q3##B);R1=vx(q4##B,q5##B);R2=vx(q6##B,q7##B);R3=va(q0##B,q3##B);R4=va(R3,q5##B);R5=va(R4,q7##B);S2M_c18_0_##B=q1##B;S2M_z19_0_##B=R0;S2M_z20_0_##B=R1;S2M_z21_0_##B=R2;S2M_c22_0_##B=q8##B;S2M_u15_0_##B=vx(S2P_pu15_##B,R0);S2M_u16_0_##B=vx(S2P_pu16_##B,R1);S2M_u17_0_##B=vx(S2P_pu17_##B,R2);S2M_z14_0_##B=vx(S2P_pz14_##B,S2M_u17_0_##B);S2M_p18_##B=q0##B;S2M_P20_##B=R3;S2M_P21_##B=R4;S2M_P22_##B=R5;
#define z47(B,P0,P1,P2,P3) P0##B=vn(P1##B);P2##B=vd(P1##B,P3##B);
#define z52(B,P0,P1,P2,P3) P0##B=P1##B;P2##B=va(P1##B,P3##B);
#define z76(B) q0##B=vn(S2P_u18_##B);q1##B=vn(S2P_pc18_##B);q2##B=vd(S2P_u18_##B,q1##B);
#define z79(B) q0##B=S2P_u18_##B;q1##B=S2P_pc18_##B;q2##B=va(S2P_u18_##B,q1##B);
ALWAYS_INLINE void mid_eda_sc_4blk(void){u256_v R0,R1,R2,R3,R4,R5;if(EV2_R7&1u){Z4(z76)}else{Z4(z79)}if((EV2_R7>>1)&1u){ZP(z47,q3,S2P_u19_,q4,q2)}else{ZP(z52,q3,S2P_u19_,q4,q2)}if((EV2_R7>>2)&1u){ZP(z47,q5,S2P_u20_,q6,q4)}else{ZP(z52,q5,S2P_u20_,q6,q4)}if((EV2_R7>>3)&1u){ZP(z47,q7,S2P_u21_,q8,q6)}else{ZP(z52,q7,S2P_u21_,q8,q6)}Z4(z13)}
#define z0(B) V_FA_A=(q4##B);V_FA_P=vx(V_FA_A,(qZ##B));R0=vx((qd##B),V_FA_P);R1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(qd##B))));V_FA_A=(q5##B);V_FA_P=vx(V_FA_A,(qa##B));R2=vx((R1),V_FA_P);R3=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(R1))));V_FA_A=(q6##B);V_FA_P=vx(V_FA_A,(qb##B));R1=vx((R3),V_FA_P);R4=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(R3))));R3=vx(S2P_pu22_##B,R0);V10=vx(S2P_pu23_##B,R2);V9=vx(S2P_pu24_##B,R1);V8=vx(R3,S2P_t74_##B);V6=vx(V10,S2P_t85_##B);V3=vx(V9,S2P_t96_##B);V7=vx(vx(R3,S2P_u5_##B),qV##B);V4=vx(vx(V10,S2P_u6_##B),qW##B);V5=vx(vx(V9,S2P_u7_##B),qX##B);V_FA_A=(q0##B);V_FA_P=vx(V_FA_A,(V8));R5=vx((S2P_q_##B),V_FA_P);R6=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(S2P_q_##B))));V_FA_A=(q1##B);V_FA_P=vx(V_FA_A,(V6));R1=vx((R6),V_FA_P);R2=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(R6))));V_FA_A=(q2##B);V_FA_P=vx(V_FA_A,(V3));R6=vx((R2),V_FA_P);R0=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(R2))));R2=vx(qf##B,R5);R5=vx(vx(qZ##B,S2P_u19_##B),R1);R1=vx(vx(qa##B,S2P_u20_##B),R6);V0=vo(vx(R4,qU##B),vx(R0,qc##B));V1=qY##B;V_FA_A=(q7##B);V_FA_P=vx(V_FA_A,(R3));V2=vx((V1),V_FA_P);V1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V1))));V0=vo(V0,vx(V2,vx(R2,qg##B)));V_FA_A=(q8##B);V_FA_P=vx(V_FA_A,(V10));V2=vx((V1),V_FA_P);V1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V1))));V0=vo(V0,vx(V2,vx(vx(R5,S2P_u9_##B),V7)));V_FA_A=(q9##B);V_FA_P=vx(V_FA_A,(V9));V2=vx((V1),V_FA_P);V1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V1))));V0=vo(V0,vx(V2,vx(vx(R1,S2P_u10_##B),V4)));V_FA_A=(qA##B);V_FA_P=vx(V_FA_A,(qe##B));V2=vx((V1),V_FA_P);V1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V1))));V0=vo(V0,vx(V2,vx(vx(S2P_u0_##B,V8),V5)));V_FA_A=(qB##B);V_FA_P=vx(V_FA_A,(V7));V2=vx((V1),V_FA_P);V1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V1))));V0=vo(V0,vx(V2,vx(vx(S2P_u1_##B,V6),R2)));V_FA_A=(qC##B);V_FA_P=vx(V_FA_A,(V4));V2=vx((V1),V_FA_P);V1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V1))));V0=vo(V0,vx(V2,vx(vx(S2P_u2_##B,V3),R5)));V_FA_A=(qD##B);V_FA_P=vx(V_FA_A,(V5));V2=vx((V1),V_FA_P);V1=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(V1))));V0=vo(V0,vx(V2,vx(qh##B,R1)));R0=vx(vx(V1,qE##B),R2);qU##B=vn(vo(V0,vx(vx(R0,S2P_u4_##B),qZ##B)));
#define z7(B) R0=va(qG##B,S2P_u18_##B);qF##B=vx(qG##B,S2P_u18_##B);R1=va(qH##B,S2P_u19_##B);R2=vx(qH##B,S2P_u19_##B);R3=va(qI##B,S2P_u20_##B);R4=vx(qI##B,S2P_u20_##B);R5=va(qJ##B,S2P_u21_##B);V3=vx(qJ##B,S2P_u21_##B);qG##B=vx(S2P_pc18_##B,qG##B);R6=vo(R0,va(qG##B,qF##B));qH##B=vx(R6,R2);R0=vo(R1,va(R6,R2));qI##B=vx(R0,R4);R1=vo(R3,va(R0,R4));qJ##B=vx(R1,V3);qK##B=vo(R5,va(R1,V3));qL##B=va(qF##B,R2);qM##B=va(qL##B,R4);qN##B=va(qM##B,V3);qO##B=vx(S2P_pu15_##B,qH##B);qP##B=vx(S2P_pu16_##B,qI##B);qQ##B=vx(S2P_pu17_##B,qJ##B);V0=vx(S2P_pz14_##B,qQ##B);qT##B=vx(q3##B,V0);qR##B=VZ;qS##B=VZ;
#define z8(B,P0,P1) P0##B=P1##B;
#define z22(B) qU##B=vn(qG##B);qV##B=vx(qH##B,qF##B);qW##B=vx(qI##B,qL##B);qX##B=vx(qJ##B,qM##B);qY##B=vx(qK##B,qN##B);qZ##B=vx(qO##B,qF##B);qa##B=vx(qP##B,qL##B);qb##B=vx(qQ##B,qM##B);qc##B=vxn(qT##B,qM##B);qd##B=vo(q3##B,qc##B);qe##B=vn(S2P_pu25_##B);qf##B=vn(S2P_u18_##B);qg##B=vn(S2P_ps022_##B);qh##B=vn(S2P_u3_##B);
#define z42(B) qU##B=qG##B;qV##B=qH##B;qW##B=qI##B;qX##B=qJ##B;qY##B=qK##B;qZ##B=qO##B;qa##B=qP##B;qb##B=qQ##B;qc##B=qT##B;qd##B=va(q3##B,qc##B);qe##B=S2P_pu25_##B;qf##B=S2P_u18_##B;qg##B=S2P_ps022_##B;qh##B=S2P_u3_##B;
#define z51(B,P0) P0##B=VO;
#define z82(B,P0,P1,P2,P3) P0##B.v=P1##B;P2##B.v=P3##B;
#define ZD(K,D) if((EV2_DL_0>>K)&1u){if((EV2_R0_0>>K)&1u){ZP(z8,D,S2P_p_)}else{ZP(z8,D,qE)}}else{if((EV2_R0_0>>K)&1u){ZP(z51,D)}else{ZP(z48,D)}}
#define z5(B) q6##B=vx(S2P_pu22_##B,q6##B);q7##B=vx(S2P_pu22_##B,q7##B);q8##B=vx(S2P_pu23_##B,q8##B);q9##B=vx(S2P_pu23_##B,q9##B);qA##B=vx(S2P_pu24_##B,qA##B);qB##B=vx(S2P_pu24_##B,qC##B);qG##B=vx(q6##B,S2P_t74_##B);qH##B=vx(q7##B,S2P_t74_##B);qI##B=vx(q8##B,S2P_t85_##B);qJ##B=vx(q9##B,S2P_t85_##B);qV##B=vx(qA##B,S2P_t96_##B);qS##B=vx(qB##B,S2P_t96_##B);qR##B=vx(S2P_u5_##B,S2M_z19_0_##B);qP##B=vx(S2P_u6_##B,S2M_z20_0_##B);qN##B=vx(S2P_u7_##B,S2M_z21_0_##B);qC##B=S2P_e23_##B;qD##B=S2P_e24_##B;qE##B=vx(vx(qP##B,S2P_pe27_##B),S2M_u15_0_##B);qF##B=vx(vx(qN##B,S2P_pe28_##B),S2M_u16_0_##B);
#define z12(B) R0=vx(qd##B,S2M_P22_##B);qW##B=vxn(qT##B,S2M_P21_##B);qX##B=vxn(qU##B,S2M_p18_##B);qb##B=S2P_pu25_##B;qc##B=vn(S2P_pu25_##B);qe##B=S2M_c22_0_##B;q1##B=vo(qd##B,vo(vx(q4##B,q1##B),vx(qK##B,q2##B)));q0##B=vo(R0,vo(vx(q5##B,q0##B),vx(qS##B,q3##B)));
#define z18(B,P0,P1,P2,P3) P0##B=vd(P1##B,P0##B);P2##B=vd(P3##B,P2##B);
#define z19(B,P0,P1,P2,P3) P0##B=va(P1##B,P0##B);P2##B=va(P3##B,P2##B);
#define z21(B,P0,P1,P2,P3,P4) P0##B=vxn(P1##B,P2##B);P1##B=vd(P1##B,P2##B);P2##B=vxn(P3##B,P4##B);P3##B=vd(P3##B,P4##B);
#define z23(B) qK##B=vn(S2P_p_##B);q8##B=S2M_u15_0_##B;qB##B=vx(S2M_u15_0_##B,S2M_p18_##B);q9##B=S2M_u16_0_##B;qA##B=vx(S2M_u16_0_##B,S2M_P20_##B);q4##B=S2M_u17_0_##B;q5##B=vx(S2M_u17_0_##B,S2M_P21_##B);q3##B=vx(S2M_z14_0_##B,S2M_P21_##B);q1##B=S2M_c18_0_##B;q0##B=vn(S2M_c18_0_##B);
#define z24(B,P0,P1,P2,P3,P4) P0##B=vx(P1##B,P2##B);P1##B=va(P1##B,P2##B);P2##B=vx(P3##B,P4##B);P3##B=va(P3##B,P4##B);
#define z25(B,P0) P0##B=vn(P0##B);
#define z26(B) V_FA_A=(qM##B);V_FA_P=vx(V_FA_A,(q8##B));q6##B=vx((qC##B),V_FA_P);qC##B=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(qC##B))));V_FA_A=(qM##B);V_FA_P=vx(V_FA_A,(qB##B));q7##B=vx((qD##B),V_FA_P);qB##B=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(qD##B))));
#define z27(B) V_FA_A=(qM##B);V_FA_P=vx(V_FA_A,(q9##B));q8##B=vx((qC##B),V_FA_P);qC##B=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(qC##B))));V_FA_A=(qM##B);V_FA_P=vx(V_FA_A,(qA##B));q9##B=vx((qB##B),V_FA_P);qB##B=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(qB##B))));
#define z28(B) V_FA_A=(qM##B);V_FA_P=vx(V_FA_A,(q4##B));qA##B=vx((qC##B),V_FA_P);q4##B=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(qC##B))));V_FA_A=(qM##B);V_FA_P=vx(V_FA_A,(q5##B));qC##B=vx((qB##B),V_FA_P);q5##B=vx(V_FA_A,va(V_FA_P,vx(V_FA_A,(qB##B))));
#define z29(B,P0,P1,P2,P3,P4,P5,P6,P7) P0##B=vo(P0##B,vx(vx(P1##B,P2##B),P3##B));P4##B=vo(P4##B,vx(vx(P5##B,P6##B),P7##B));
#define z33(B,P0,P1,P2,P3,P4,P5,P6,P7,P8) P0##B=vo(P0##B,vx(vx(P1##B,P2##B),vx(P3##B,P4##B)));P5##B=vo(P5##B,vx(vx(P1##B,P6##B),vx(P7##B,P8##B)));
#define z34(B,P0,P1,P2,P3,P4,P5,P6,P7,P8,P9) P0##B=vo(P0##B,vx(vx(P1##B,P2##B),vx(P3##B,P4##B)));P5##B=vo(P5##B,vx(vx(P6##B,P7##B),vx(P8##B,P9##B)));
#define z36(B) q8##B=vxn(q9##B,qC##B);qC##B=vd(q9##B,qC##B);q9##B=vxn(qA##B,qB##B);qB##B=vd(qA##B,qB##B);
#define z37(B) q8##B=vx(q9##B,qC##B);qC##B=va(q9##B,qC##B);q9##B=vx(qA##B,qB##B);qB##B=va(qA##B,qB##B);
#define z38(B) qM##B=vx(S2M_c22_0_##B,S2M_P22_##B);R0=vx(qT##B,qR##B);qd##B=vx(S2M_c22_0_##B,qU##B);qT##B=vx(S2P_pe25_##B,S2M_z21_0_##B);qU##B=vx(R0,S2P_u1t85_##B);qV##B=vx(R0,S2P_t74z8u4_##B);
#define z44(B) V_CT0=vx(qM##B,qI##B);V_CT1=vx(qM##B,qJ##B);qI##B=vo(va(qM##B,qI##B),va(qG##B,V_CT0));qJ##B=vo(va(qM##B,qJ##B),va(qH##B,V_CT1));qC##B=vx(qC##B,qM##B);qE##B=vx(qE##B,qM##B);
#define z45(B) V_CT0=vx(qM##B,qV##B);V_CT1=vx(qM##B,qS##B);qK##B=vo(va(qM##B,qV##B),va(qI##B,V_CT0));qS##B=vo(va(qM##B,qS##B),va(qJ##B,V_CT1));qD##B=vx(qD##B,qM##B);qF##B=vx(qF##B,qM##B);
#define z58(B) q2##B=vn(S2M_z14_0_##B);qC##B=q2##B;q3##B=q3##B;qD##B=VO;
#define z59(B) q2##B=S2M_z14_0_##B;qC##B=VZ;q3##B=vn(q3##B);qD##B=q3##B;
#define z63(B) qG##B=vo(S2P_q_##B,va(S2P_p_##B,qG##B));qH##B=vo(S2P_q_##B,va(S2P_p_##B,qH##B));qT##B=S2P_Bz11_##B;qU##B=S2P_pb22_##B;
#define z65(B) R0=vn(S2P_pq_##B);qG##B=va(R0,qG##B);qH##B=va(R0,qH##B);qT##B=vn(S2P_Bz11_##B);qU##B=vn(S2P_pb22_##B);
#define z66(B) q2##B=vx(qM##B,S2M_z14_0_##B);qC##B=va(qM##B,q2##B);q3##B=vxn(qM##B,q3##B);qD##B=vo(qM##B,q3##B);
#define z67(B,P0,P1,P2,P3) P0##B.v=vn(P1##B);P2##B.v=vn(P3##B);
#define z69(B) q6##B=vxn(q8##B,qC##B);qC##B=vd(q8##B,qC##B);q7##B=vxn(qB##B,qD##B);qB##B=vd(qB##B,qD##B);
#define z71(B) q6##B=vx(q8##B,qC##B);qC##B=va(q8##B,qC##B);q7##B=vx(qB##B,qD##B);qB##B=va(qB##B,qD##B);
#define z77(B) qI##B=vd(qI##B,qG##B);qJ##B=vd(qJ##B,qH##B);qC##B=vn(qC##B);qE##B=vn(qE##B);
#define z78(B) qK##B=vd(qV##B,qI##B);qS##B=vd(qS##B,qJ##B);qD##B=vn(qD##B);qF##B=vn(qF##B);
#define z80(B) q6##B=vn(q8##B);qC##B=q8##B;q7##B=vxn(qB##B,qD##B);qB##B=vd(qB##B,qD##B);
#define z83(B) q7##B=vn(qB##B);qB##B=qB##B;q6##B=vx(q8##B,qC##B);qC##B=va(q8##B,qC##B);
#define z86(B) q7##B=qB##B;qB##B=VO;q6##B=vxn(q8##B,qC##B);qC##B=vd(q8##B,qC##B);
#define z88(B) q6##B=q8##B;qC##B=VZ;q7##B=vx(qB##B,qD##B);qB##B=va(qB##B,qD##B);
#define ZN(K,Q) if((EV2_R0_0>>K)&1u){ZP(z25,Q)}
#define ZS2(K,A,X,C,Y) if((EV2_R0_0>>K)&1u){ZP(z18,A,X,C,Y)}else{ZP(z19,A,X,C,Y)}
#define z4(B) qI##B=vx(S2P_pu23_##B,qI##B);qJ##B=vx(S2P_pu23_##B,qJ##B);qK##B=vx(S2P_pu23_##B,qK##B);qM##B=vx(S2P_pu23_##B,qM##B);qN##B=vx(S2P_pu24_##B,qN##B);qO##B=vx(S2P_pu24_##B,qO##B);qP##B=vx(S2P_pu24_##B,qP##B);qQ##B=vx(S2P_pu24_##B,qQ##B);qW##B=vx(qA##B,S2P_t74_##B);qX##B=vx(qB##B,S2P_t74_##B);qY##B=vx(qC##B,S2P_t74_##B);qZ##B=vx(qD##B,S2P_t74_##B);qa##B=vx(qI##B,S2P_t85_##B);qb##B=vx(qJ##B,S2P_t85_##B);qc##B=vx(qK##B,S2P_t85_##B);qd##B=vx(qM##B,S2P_t85_##B);qn##B=vx(qN##B,S2P_t96_##B);qm##B=vx(qO##B,S2P_t96_##B);ql##B=vx(qP##B,S2P_t96_##B);qk##B=vx(qQ##B,S2P_t96_##B);qh##B=vx(S2P_u6_##B,S2M_z20_0_##B);qf##B=vx(S2P_u7_##B,S2M_z21_0_##B);qR##B=S2P_e23_##B;qS##B=S2P_e24_##B;qT##B=vx(vx(qh##B,S2P_pe27_##B),S2M_u15_0_##B);qU##B=vx(vx(qf##B,S2P_pe28_##B),S2M_u16_0_##B);
#define z6(B) R0=vx(qx##B,S2M_P22_##B);qo##B=vxn(qL##B,S2M_P21_##B);qp##B=vxn(qi##B,S2M_p18_##B);qt##B=S2P_pu25_##B;qu##B=vn(S2P_pu25_##B);r0##B=S2M_c22_0_##B;r1##B=qV##B;r2##B=S2M_c22_0_##B;q5##B=vo(qx##B,vo(vx(q6##B,q2##B),vx(qn##B,q5##B)));q4##B=vo(R0,vo(vx(q7##B,q0##B),vx(qm##B,q4##B)));q2##B=vo(qx##B,vo(vx(q8##B,q2##B),vx(ql##B,q3##B)));q0##B=vo(R0,vo(vx(q9##B,q0##B),vx(qk##B,q1##B)));
#define z9(B,P0,P1,P2,P3,P4,P5,P6,P7) P0##B=vd(P1##B,P0##B);P2##B=vd(P3##B,P2##B);P4##B=vd(P5##B,P4##B);P6##B=vd(P7##B,P6##B);
#define z10(B,P0,P1,P2,P3,P4,P5,P6,P7) P0##B=va(P1##B,P0##B);P2##B=va(P3##B,P2##B);P4##B=va(P5##B,P4##B);P6##B=va(P7##B,P6##B);
#define z11(B,P0,P1,P2,P3,P4,P5,P6,P7,P8,P9,P10) P0##B=vo(va(P1##B,P0##B),va(P2##B,vx(P1##B,P0##B)));P3##B=vo(va(P1##B,P3##B),va(P4##B,vx(P1##B,P3##B)));P5##B=vo(va(P1##B,P5##B),va(P6##B,vx(P1##B,P5##B)));P7##B=vo(va(P1##B,P7##B),va(P8##B,vx(P1##B,P7##B)));P9##B=vx(P9##B,P1##B);P10##B=vx(P10##B,P1##B);
#define z14(B,P0,P1,P2,P3,P4,P5,P6,P7,P8,P9,P10,P11,P12,P13,P14,P15,P16) P0##B=vo(P0##B,vx(vx(P1##B,P2##B),vx(P3##B,P4##B)));P5##B=vo(P5##B,vx(vx(P1##B,P6##B),vx(P7##B,P8##B)));P9##B=vo(P9##B,vx(vx(P1##B,P10##B),vx(P11##B,P12##B)));P13##B=vo(P13##B,vx(vx(P1##B,P14##B),vx(P15##B,P16##B)));
NOINLINE void eval_stage2_2s_slow_half_4blk(void){u256_v R0,R1,R2,R3,R4,R5,R6;qE0=vn(S2P_p_0);qE1=vn(S2P_p_1);qE2=vn(S2P_p_2);qE3=vn(S2P_p_3);if(EV2_R0_0&1u){ZP(z8,q0,S2P_p_)}else{ZP(z8,q0,qE)}ZD(1,q1)ZD(2,q2)ZD(3,q3)ZD(4,q4)ZD(5,q5)ZD(6,q6)ZD(7,qG)ZD(8,qH)ZD(9,qI)ZD(10,qJ)ZD(11,q7)ZD(12,q8)ZD(13,q9)ZD(14,qA)ZD(15,qB)ZD(16,qC)ZD(17,qD)if((EV2_DL_0>>18)&1u){if((EV2_R0_0>>18)&1u){ZP(z8,qE,S2P_p_)}else{qE0=qE0;qE1=qE1;qE2=qE2;qE3=qE3;}}else{if((EV2_R0_0>>18)&1u){ZP(z51,qE)}else{ZP(z48,qE)}}Z4(z7)EV2S_u14=0u;do{if(EV2S_u14){Z4(z22)}else{Z4(z42)}Z4(z0)if(!EV2S_u14){ZP(z8,qR,qU)}else{ZP(z8,qS,qU)}EV2S_u14=add8(EV2S_u14,1u);}while(!(EV2S_u14==2u));if(!EV2_ISHI){ZP(z82,S2_H0_,qR,S2_H1_,qS)}else{ZP(z82,S2_H2_,qR,S2_H3_,qS)}}
#define z15(B,P0,P1,P2,P3,P4,P5,P6,P7,P8,P9,P10,P11,P12,P13,P14,P15,P16,P17) P0##B=vo(P0##B,vx(vx(P1##B,P2##B),vx(P3##B,P4##B)));P5##B=vo(P5##B,vx(vx(P6##B,P7##B),vx(P8##B,P9##B)));P10##B=vo(P10##B,vx(vx(P1##B,P11##B),vx(P12##B,P13##B)));P14##B=vo(P14##B,vx(vx(P6##B,P15##B),vx(P16##B,P17##B)));
#define z16(B,P0,P1,P2,P3,P4,P5,P6,P7,P8,P9) P0##B=vd(P0##B,P1##B);P2##B=vd(P2##B,P3##B);P4##B=vd(P4##B,P5##B);P6##B=vd(P6##B,P7##B);P8##B=vn(P8##B);P9##B=vn(P9##B);
#define z17(B) qV##B=vn(S2P_p_##B);qD##B=S2M_u15_0_##B;qG##B=vx(S2M_u15_0_##B,S2M_p18_##B);qF##B=S2M_u16_0_##B;qE##B=vx(S2M_u16_0_##B,S2M_P20_##B);q8##B=S2M_u17_0_##B;q9##B=vx(S2M_u17_0_##B,S2M_P21_##B);q6##B=vx(S2M_z14_0_##B,S2M_P21_##B);q2##B=S2M_c18_0_##B;q0##B=vn(S2M_c18_0_##B);qL##B=vx(S2P_u5_##B,S2M_z19_0_##B);qH##B=vx(qL##B,S2M_p18_##B);
#define z20(B,P0,P1,P2,P3,P4,P5,P6,P7,P8,P9,P10,P11,P12,P13) P0##B=vo(P0##B,vx(vx(P1##B,P2##B),P3##B));P4##B=vo(P4##B,vx(vx(P5##B,P6##B),P7##B));P8##B=vo(P8##B,vx(vx(P1##B,P9##B),P10##B));P11##B=vo(P11##B,vx(vx(P5##B,P12##B),P13##B));
#define z30(B,P0,P1,P2,P3,P4,P5,P6,P7) P0##B=va(P0##B,P1##B);P2##B=va(P2##B,P3##B);P4##B=va(P4##B,P5##B);P6##B=va(P6##B,P7##B);
#define z31(B) q5##B=vo(q5##B,vx(vx(qj##B,r0##B),qA##B));q4##B=vo(q4##B,vx(vx(qs##B,r1##B),qB##B));q2##B=vo(q2##B,vx(vx(qj##B,r2##B),qC##B));q0##B=vo(q0##B,vx(vx(qs##B,qV##B),qD##B));S2_H0_##B.v=vn(q5##B);S2_H1_##B.v=vn(q4##B);S2_H2_##B.v=vn(q2##B);S2_H3_##B.v=vn(q0##B);
#define z32(B,P0,P1,P2,P3,P4,P5,P6,P7,P8,P9) P0##B=P1##B;P2##B=VZ;P3##B=vn(P4##B);P5##B=P3##B;P6##B=vn(P1##B);P7##B=P6##B;P8##B=P4##B;P9##B=VO;
#define z35(B) qi##B=S2P_Bz11_##B;qj##B=S2P_pb22_##B;qW##B=vo(S2P_q_##B,va(S2P_p_##B,qW##B));qX##B=vo(S2P_q_##B,va(S2P_p_##B,qX##B));qY##B=vo(S2P_q_##B,va(S2P_p_##B,qY##B));qZ##B=vo(S2P_q_##B,va(S2P_p_##B,qZ##B));
#define z39(B) qV##B=vx(S2M_c22_0_##B,S2M_P22_##B);R0=vx(qi##B,qL##B);qx##B=vx(S2M_c22_0_##B,qj##B);qL##B=vx(S2P_pe25_##B,S2M_z21_0_##B);qi##B=vx(R0,S2P_u1t85_##B);qj##B=vx(R0,S2P_t74z8u4_##B);
#define z40(B) qA##B=vx(S2P_pu22_##B,qA##B);qB##B=vx(S2P_pu22_##B,qB##B);qC##B=vx(S2P_pu22_##B,qC##B);qD##B=vx(S2P_pu22_##B,qD##B);qE##B=vx(qA##B,qL##B);qF##B=vx(qB##B,qH##B);qG##B=vx(qC##B,qL##B);qH##B=vn(qE##B);
#define z41(B) qA##B=vx(S2P_pu22_##B,qA##B);qB##B=vx(S2P_pu22_##B,qB##B);qC##B=vx(S2P_pu22_##B,qC##B);qD##B=vx(S2P_pu22_##B,qD##B);qE##B=vx(qA##B,qL##B);qF##B=vx(qB##B,qH##B);qG##B=qF##B;qH##B=vx(qD##B,qH##B);
#define z43(B,P0,P1,P2,P3,P4,P5) P0##B=vxn(P1##B,P2##B);P2##B=vd(P1##B,P2##B);P3##B=vxn(P4##B,P5##B);P5##B=vd(P4##B,P5##B);
#define z46(B,P0,P1,P2,P3,P4,P5) P0##B=vx(P1##B,P2##B);P2##B=va(P1##B,P2##B);P3##B=vx(P4##B,P5##B);P5##B=va(P4##B,P5##B);
#define z49(B) qN##B=vxn(q8##B,q6##B);q6##B=vd(q8##B,q6##B);qO##B=vxn(q9##B,q7##B);q7##B=vd(q9##B,q7##B);qP##B=vxn(q8##B,qF##B);q8##B=vd(q8##B,qF##B);qQ##B=vxn(q9##B,qE##B);q9##B=vd(q9##B,qE##B);
#define z50(B) qN##B=vx(q8##B,q6##B);q6##B=va(q8##B,q6##B);qO##B=vx(q9##B,q7##B);q7##B=va(q9##B,q7##B);qP##B=vx(q8##B,qF##B);q8##B=va(q8##B,qF##B);qQ##B=vx(q9##B,qE##B);q9##B=va(q9##B,qE##B);
#define z53(B) R0=vn(S2P_pq_##B);qi##B=vn(S2P_Bz11_##B);qj##B=vn(S2P_pb22_##B);qW##B=va(R0,qW##B);qX##B=va(R0,qX##B);qY##B=va(R0,qY##B);qZ##B=va(R0,qZ##B);
#define z54(B) qI##B=vn(qF##B);q6##B=qF##B;qJ##B=vxn(qE##B,q7##B);q7##B=vd(qE##B,q7##B);qK##B=vxn(qF##B,qM##B);qF##B=vd(qF##B,qM##B);qM##B=vxn(qE##B,qG##B);qE##B=vd(qE##B,qG##B);
#define z55(B) qI##B=vx(qF##B,q6##B);q6##B=va(qF##B,q6##B);qJ##B=vx(qE##B,q7##B);q7##B=va(qE##B,q7##B);qK##B=vx(qF##B,qM##B);qF##B=va(qF##B,qM##B);qM##B=vn(qE##B);qE##B=qE##B;
#define z56(B) qI##B=vxn(qF##B,q6##B);q6##B=vd(qF##B,q6##B);qJ##B=vxn(qE##B,q7##B);q7##B=vd(qE##B,q7##B);qK##B=vxn(qF##B,qM##B);qF##B=vd(qF##B,qM##B);qM##B=qE##B;qE##B=VO;
#define z57(B) qI##B=qF##B;q6##B=VZ;qJ##B=vx(qE##B,q7##B);q7##B=va(qE##B,q7##B);qK##B=vx(qF##B,qM##B);qF##B=va(qF##B,qM##B);qM##B=vx(qE##B,qG##B);qE##B=va(qE##B,qG##B);
#define z60(B) qA##B=vx(qD##B,qB##B);q6##B=va(qD##B,qB##B);qB##B=vn(qG##B);q7##B=qG##B;qC##B=vn(qD##B);qM##B=qD##B;qD##B=vxn(qG##B,qI##B);qG##B=vd(qG##B,qI##B);
#define z61(B) qA##B=vn(qD##B);q6##B=qD##B;qB##B=vxn(qG##B,q7##B);q7##B=vd(qG##B,q7##B);qC##B=vxn(qD##B,qJ##B);qM##B=vd(qD##B,qJ##B);qD##B=qG##B;qG##B=VO;
#define z62(B) qA##B=qD##B;q6##B=VZ;qB##B=vx(qG##B,q7##B);q7##B=va(qG##B,q7##B);qC##B=vx(qD##B,qJ##B);qM##B=va(qD##B,qJ##B);qD##B=vn(qG##B);qG##B=qG##B;
#define z64(B) qA##B=vxn(qD##B,qB##B);q6##B=vd(qD##B,qB##B);qB##B=qG##B;q7##B=VO;qC##B=qD##B;qM##B=VZ;qD##B=vx(qG##B,qI##B);qG##B=va(qG##B,qI##B);
#define z70(B) qP##B=vxn(q8##B,qF##B);q8##B=vd(q8##B,qF##B);qQ##B=vxn(q9##B,qE##B);q9##B=vd(q9##B,qE##B);
#define z72(B) qP##B=vx(q8##B,qF##B);q8##B=va(q8##B,qF##B);qQ##B=vx(q9##B,qE##B);q9##B=va(q9##B,qE##B);
#define z73(B) r0##B=vd(qt##B,r0##B);r1##B=vd(qu##B,r1##B);r2##B=vd(qt##B,r2##B);qV##B=vd(qu##B,qV##B);
#define z74(B) r0##B=va(qt##B,r0##B);r1##B=va(qu##B,r1##B);r2##B=va(qt##B,r2##B);qV##B=va(qu##B,qV##B);
#define z81(B) qK##B=vn(qF##B);qF##B=qF##B;qM##B=vxn(qE##B,qG##B);qE##B=vd(qE##B,qG##B);
#define z84(B) qI##B=vx(qF##B,q6##B);q6##B=va(qF##B,q6##B);qJ##B=vn(qE##B);q7##B=qE##B;
#define z87(B) qI##B=vxn(qF##B,q6##B);q6##B=vd(qF##B,q6##B);qJ##B=qE##B;q7##B=VO;
#define z89(B) qK##B=qF##B;qF##B=VZ;qM##B=vx(qE##B,qG##B);qE##B=va(qE##B,qG##B);
#define ZN(K,Q) if((EV2_R0_0>>K)&1u){ZP(z25,Q)}
#define E2_CAR(M,X,Y) E2_C=(((X)^(M))&((Y)^(M)))^(M)
#define F4_EV(L,HDST,CAR0,Q15,W15,N15,I16,N17,A16,A17) do{\
if(HDST.L!=0u){CNT_S2_4C14++;E2_CAR(E2_M15,Q15.L,CAR0.L);\
E2_H=HDST.L&~((FB_T.L^E2_C)^(W15.L^N15.L));HDST.L=E2_H;\
if(E2_H!=0u){CNT_S2_4C15++;E2_T0=I16.L^FB_H.L;E2_CAR(E2_M16,E2_T0,E2_C);\
E2_M0=(FB_U.L^E2_C)^A16.L;E2_T0=N17.L^FB_F.L;E2_CAR(E2_M17,E2_T0,E2_C);\
E2_M1=(FB_J.L^E2_C)^A17.L;HDST.L=E2_H&~(E2_M0|E2_M1);}}}while(0)
#define F4_OD(L,HDST,CAR0,Q15,W15,N15,I16,N17,A16,A17) do{\
if(HDST.L!=0u){CNT_S2_4C14++;E2_CAR(E2_M15,Q15.L,CAR0.L);\
E2_T0=(FB_T.L^FB_P20.L)^FB_P18.L;\
E2_H=HDST.L&~((E2_T0^E2_C)^(W15.L^N15.L));HDST.L=E2_H;\
if(E2_H!=0u){CNT_S2_4C15++;E2_T0=I16.L^(FB_H.L^FB_P20.L);E2_CAR(E2_M16,E2_T0,E2_C);\
E2_T1=~((FB_U.L^FB_P21.L)^FB_P20.L);E2_M0=(E2_T1^E2_C)^A16.L;\
E2_T0=N17.L^(FB_F.L^FB_P21.L);E2_CAR(E2_M17,E2_T0,E2_C);\
E2_T1=~(FB_J.L^FB_P18.L);E2_M1=(E2_T1^E2_C)^A17.L;HDST.L=E2_H&~(E2_M0|E2_M1);}}}while(0)
#define F4_1L(L) \
F4_EV(L,FB_H0,FB_C0,FB_Q0,FB_W0,FB_N0,FB_I0,FB_N0,FB_A0,FB_B0);\
F4_OD(L,FB_H1,FB_C1,FB_Q1,FB_W1,FB_N1,FB_I1,FB_N1,FB_A1,FB_B1);\
F4_EV(L,FB_H2,FB_C2,FB_Q2,FB_W2,FB_N2,FB_I2,FB_N2,FB_A2,FB_B2);\
F4_OD(L,FB_H3,FB_C3,FB_Q3,FB_W3,FB_N3,FB_I3,FB_N3,FB_A3,FB_B3);
NOINLINE void finish_s2_4s_1blk(void){F4_1L(d0)F4_1L(d1)F4_1L(d2)F4_1L(d3)F4_1L(d4)F4_1L(d5)F4_1L(d6)F4_1L(d7)}
#define E4_BLK(B) \
FB_H0.v=vn(q5##B);FB_H1.v=vn(q4##B);FB_H2.v=vn(q2##B);FB_H3.v=vn(q0##B);\
FB_C0.v=r0##B;FB_C1.v=r1##B;FB_C2.v=r2##B;FB_C3.v=qV##B;\
FB_Q0.v=qE##B;FB_Q1.v=qF##B;FB_Q2.v=qG##B;FB_Q3.v=qH##B;\
FB_W0.v=qW##B;FB_W1.v=qX##B;FB_W2.v=qY##B;FB_W3.v=qZ##B;\
FB_N0.v=qN##B;FB_N1.v=qO##B;FB_N2.v=qP##B;FB_N3.v=qQ##B;\
FB_I0.v=qI##B;FB_I1.v=qJ##B;FB_I2.v=qK##B;FB_I3.v=qM##B;\
FB_A0.v=qa##B;FB_A1.v=qb##B;FB_A2.v=qc##B;FB_A3.v=qd##B;\
FB_B0.v=qA##B;FB_B1.v=qB##B;FB_B2.v=qC##B;FB_B3.v=qD##B;\
FB_T.v=qT##B;FB_U.v=qU##B;FB_J.v=qj##B;FB_H.v=qh##B;FB_F.v=qf##B;\
FB_P20.v=S2M_P20_##B;FB_P21.v=S2M_P21_##B;FB_P18.v=S2M_p18_##B;\
finish_s2_4s_1blk();\
S2_H0_##B.v=FB_H0.v;S2_H1_##B.v=FB_H1.v;S2_H2_##B.v=FB_H2.v;S2_H3_##B.v=FB_H3.v;
#define F2_S0(L) do{\
if(FB_H0.L!=0u){CNT_S2_2C14++;E2_T0=FB_B0.L^FB_I0.L;E2_CAR(E2_M15,E2_T0,FB_C0.L);\
E2_H=FB_H0.L&~((FB_T.L^E2_C)^(FB_W0.L^FB_N0.L));FB_H0.L=E2_H;\
if(E2_H!=0u){CNT_S2_2C15++;E2_T0=FB_Q0.L^FB_I1.L;E2_CAR(E2_M16,E2_T0,E2_C);\
E2_M0=(FB_U.L^E2_C)^FB_A0.L;E2_T0=FB_N0.L^FB_I2.L;E2_CAR(E2_M17,E2_T0,E2_C);\
E2_M1=(FB_J.L^E2_C)^FB_B0.L;FB_H0.L=E2_H&~(E2_M0|E2_M1);}}}while(0)
#define F2_S1(L) do{\
if(FB_H1.L!=0u){CNT_S2_2C14++;E2_T0=FB_B1.L^(FB_I0.L^FB_P18.L);E2_CAR(E2_M15,E2_T0,FB_C1.L);\
E2_T1=(FB_T.L^FB_P20.L)^FB_P18.L;\
E2_H=FB_H1.L&~((E2_T1^E2_C)^(FB_W1.L^FB_N1.L));FB_H1.L=E2_H;\
if(E2_H!=0u){CNT_S2_2C15++;E2_T0=FB_Q1.L^(FB_I1.L^FB_P20.L);E2_CAR(E2_M16,E2_T0,E2_C);\
E2_T1=~((FB_U.L^FB_P21.L)^FB_P20.L);E2_M0=(E2_T1^E2_C)^FB_A1.L;\
E2_T0=FB_N1.L^(FB_I2.L^FB_P21.L);E2_CAR(E2_M17,E2_T0,E2_C);\
E2_T1=~(FB_J.L^FB_P18.L);E2_M1=(E2_T1^E2_C)^FB_B1.L;FB_H1.L=E2_H&~(E2_M0|E2_M1);}}}while(0)
#define F2_1L(L) F2_S0(L);F2_S1(L);
NOINLINE void finish_s2_2s_1blk(void){F2_1L(d0)F2_1L(d1)F2_1L(d2)F2_1L(d3)F2_1L(d4)F2_1L(d5)F2_1L(d6)F2_1L(d7)}
#define E2_BLK(B) \
FB_H0.v=vn(q1##B);FB_H1.v=vn(q0##B);FB_C0.v=qe##B;FB_C1.v=qM##B;\
FB_B0.v=q6##B;FB_B1.v=q7##B;FB_Q0.v=q8##B;FB_Q1.v=q9##B;\
FB_N0.v=qA##B;FB_N1.v=qB##B;FB_W0.v=qG##B;FB_W1.v=qH##B;\
FB_A0.v=qI##B;FB_A1.v=qJ##B;FB_I0.v=qR##B;FB_I1.v=qP##B;FB_I2.v=qN##B;\
FB_T.v=qE##B;FB_U.v=qF##B;FB_J.v=qV##B;\
FB_P20.v=S2M_P20_##B;FB_P21.v=S2M_P21_##B;FB_P18.v=S2M_p18_##B;\
finish_s2_2s_1blk();\
q1##B=FB_H0.v;q0##B=FB_H1.v;
#define ZS4(K,A,W,C,X,D,Y,E,Z) if((EV2_R0_0>>K)&1u){ZP(z9,A,W,C,X,D,Y,E,Z)}else{ZP(z10,A,W,C,X,D,Y,E,Z)}
NOINLINE void eval_stage2_2s_fast_half_4blk(void){u256_v R0;EV2_R7=(EV2_R0_0>>7)&0xfu;mid_eda_sc_4blk();EV2S_o=(EV2_CAT==0u)?1u:(EV2_CAT==1u)?0u:(u1)(EV2_R0_0&1u);EV2S_r12iv=(EV2_CAT==0u)?0u:(EV2_CAT==1u)?1u:(u1)((EV2_DL_0>>1)&1u);EV2S_r13iv=(EV2_CAT==0u)?0u:(u1)((EV2_DL_0>>2)&1u);Z4(z23)if(EV2_CAT<=1u){if((EV2_R0_0>>3)&1u){Z4(z58)if((EV2_R0_0>>4)&1u){Z4(z86)}else{Z4(z83)}}else{Z4(z59)if((EV2_R0_0>>4)&1u){Z4(z80)}else{Z4(z88)}}if((EV2_R0_0>>5)&1u){Z4(z36)}else{Z4(z37)}if((EV2_R0_0>>6)&1u){ZP(z21,qA,q4,qC,q5,qB)}else{ZP(z24,qA,q4,qC,q5,qB)}}else{if((EV2_DL_0>>3)&1u){if((EV2_R0_0>>3)&1u){ZP(z8,qM,S2P_p_)}else{ZP(z8,qM,qK)}Z4(z66)}else if((EV2_R0_0>>3)&1u){Z4(z58)}else{Z4(z59)}if((EV2_DL_0>>4)&1u){if((EV2_R0_0>>4)&1u){ZP(z8,qM,S2P_p_)}else{ZP(z8,qM,qK)}Z4(z26)}else if((EV2_R0_0>>4)&1u){Z4(z69)}else{Z4(z71)}if((EV2_DL_0>>5)&1u){if((EV2_R0_0>>5)&1u){ZP(z8,qM,S2P_p_)}else{ZP(z8,qM,qK)}Z4(z27)}else if((EV2_R0_0>>5)&1u){Z4(z36)}else{Z4(z37)}if((EV2_DL_0>>6)&1u){if((EV2_R0_0>>6)&1u){ZP(z8,qM,S2P_p_)}else{ZP(z8,qM,qK)}Z4(z28)}else if((EV2_R0_0>>6)&1u){ZP(z21,qA,q4,qC,q5,qB)}else{ZP(z24,qA,q4,qC,q5,qB)}}Z4(z5)if(EV2S_o){Z4(z63)}else{Z4(z65)}if(EV2S_r12iv){if((EV2_R0_0>>1)&1u){ZP(z8,qM,S2P_p_)}else{ZP(z8,qM,qK)}Z4(z44)}else if((EV2_R0_0>>1)&1u){Z4(z77)}else{qI0=va(qI0,qG0);qJ0=va(qJ0,qH0);qI1=va(qI1,qG1);qJ1=va(qJ1,qH1);qI2=va(qI2,qG2);qJ2=va(qJ2,qH2);qI3=va(qI3,qG3);qJ3=va(qJ3,qH3);}if(EV2S_r13iv){if((EV2_R0_0>>2)&1u){ZP(z8,qM,S2P_p_)}else{ZP(z8,qM,qK)}Z4(z45)}else if((EV2_R0_0>>2)&1u){Z4(z78)}else{qK0=va(qV0,qI0);qS0=va(qS0,qJ0);qK1=va(qV1,qI1);qS1=va(qS1,qJ1);qK2=va(qV2,qI2);qS2=va(qS2,qJ2);qK3=va(qV3,qI3);qS3=va(qS3,qJ3);}Z4(z38)ZN(11,qd)ZN(12,qC)ZN(13,qD)ZN(14,qT)ZN(15,qU)ZN(16,qE)ZN(17,qF)ZN(18,qV)Z4(z12)ZS2(11,qe,q6,qM,q7)ZP(z33,q1,qC,qe,qG,q6,q0,qM,qH,q7)ZS2(12,qe,q8,qM,q9)ZP(z33,q1,qD,qe,qI,q8,q0,qM,qJ,q9)ZS2(13,qe,qA,qM,qB)ZP(z34,q1,qT,qe,q6,qA,q0,qW,qM,q7,qB)ZS2(14,qe,qb,qM,qc)ZP(z29,q1,qU,qe,q8,q0,qX,qM,q9)E2_M15=0u-((EV2_R0_0>>15)&1u);E2_M16=0u-((EV2_R0_0>>16)&1u);E2_M17=0u-((EV2_R0_0>>17)&1u);Z4(E2_BLK)if(!EV2_ISHI){ZP(z82,S2_H0_,q1,S2_H1_,q0)}else{ZP(z82,S2_H2_,q1,S2_H3_,q0)}}
ALWAYS_INLINE void eval_stage2_4s_fast_4blk(void){u256_v R0;EV2_R7=(EV2_R0_0>>7)&0xfu;mid_eda_sc_4blk();Z4(z17)if(!((EV2_R0_0>>3)&1u)){ZP(z32,q5,S2M_z14_0_,qB,q4,q6,q7,q3,qJ,q1,qI)if((EV2_R0_0>>4)&1u){Z4(z61)if((EV2_R0_0>>5)&1u){Z4(z56)}else{Z4(z55)}}else{Z4(z62)if((EV2_R0_0>>5)&1u){Z4(z54)}else{Z4(z57)}}if((EV2_R0_0>>6)&1u){Z4(z49)}else{Z4(z50)}Z4(z40)}else{ZP(z32,q3,S2M_z14_0_,qJ,q1,q6,qI,q5,qB,q4,q7)if((EV2_R0_0>>4)&1u){Z4(z64)if((EV2_R0_0>>5)&1u){Z4(z87)}else{Z4(z84)}if((EV2_R0_1>>5)&1u){Z4(z81)}else{Z4(z89)}}else{Z4(z60)if((EV2_R0_0>>5)&1u){ZP(z43,qI,qF,q6,qJ,qE,q7)}else{ZP(z46,qI,qF,q6,qJ,qE,q7)}if((EV2_R0_1>>5)&1u){ZP(z21,qK,qF,qM,qE,qG)}else{ZP(z24,qK,qF,qM,qE,qG)}}if((EV2_R0_0>>6)&1u){ZP(z43,qN,q8,q6,qO,q9,q7)}else{ZP(z46,qN,q8,q6,qO,q9,q7)}if((EV2_R0_1>>6)&1u){Z4(z70)}else{Z4(z72)}Z4(z41)}Z4(z4)if(EV2_CAT==0u||EV2_CAT==2u){Z4(z35)if((EV2_R0_0>>1)&1u){ZP(z16,qa,qW,qb,qX,qc,qY,qd,qZ,qR,qT)}else{ZP(z30,qa,qW,qb,qX,qc,qY,qd,qZ)}if((EV2_R0_0>>2)&1u){ZP(z16,qn,qa,qm,qb,ql,qc,qk,qd,qS,qU)}else{ZP(z30,qn,qa,qm,qb,ql,qc,qk,qd)}}else{Z4(z53)if((EV2_R0_0>>1)&1u){ZP(z8,qo,S2P_p_)}else{ZP(z8,qo,qV)}ZP(z11,qa,qo,qW,qb,qX,qc,qY,qd,qZ,qR,qT)if((EV2_DL_0>>2)&1u){if((EV2_R0_0>>2)&1u){ZP(z8,qV,S2P_p_)}else{qV0=qV0;qV1=qV1;qV2=qV2;qV3=qV3;}ZP(z11,qn,qV,qa,qm,qb,ql,qc,qk,qd,qS,qU)}else if((EV2_R0_0>>2)&1u){ZP(z16,qn,qa,qm,qb,ql,qc,qk,qd,qS,qU)}else{ZP(z30,qn,qa,qm,qb,ql,qc,qk,qd)}}Z4(z39)ZN(11,qx)ZN(12,qR)ZN(13,qS)ZN(14,qL)ZN(15,qi)ZN(16,qT)ZN(17,qU)ZN(18,qj)Z4(z6)ZS4(11,r0,qA,r1,qB,r2,qC,qV,qD)ZP(z14,q5,qR,r0,qW,qA,q4,r1,qX,qB,q2,r2,qY,qC,q0,qV,qZ,qD)ZS4(12,r0,qI,r1,qJ,r2,qK,qV,qM)ZP(z14,q5,qS,r0,qa,qI,q4,r1,qb,qJ,q2,r2,qc,qK,q0,qV,qd,qM)ZS4(13,r0,qN,r1,qO,r2,qP,qV,qQ)ZP(z15,q5,qL,r0,qA,qN,q4,qo,r1,qB,qO,q2,r2,qC,qP,q0,qV,qD,qQ)if((EV2_R0_0>>14)&1u){Z4(z73)}else{Z4(z74)}ZP(z20,q5,qi,r0,qI,q4,qp,r1,qJ,q2,r2,qK,q0,qV,qM)E2_M15=0u-((EV2_R0_0>>15)&1u);E2_M16=0u-((EV2_R0_0>>16)&1u);E2_M17=0u-((EV2_R0_0>>17)&1u);Z4(E4_BLK)}
#define zm3a(B) R0=vx(S2P_p_##B,S2M_z14_0_##B);qW##B=vxn(S2P_p_##B,q6##B);qa##B=va(S2P_p_##B,R0);qb##B=vo(S2P_p_##B,qW##B);qc##B=va(qV##B,vn(R0));qd##B=vo(qV##B,vn(qW##B));q5##B=R0;q4##B=qW##B;q3##B=vn(R0);q1##B=vn(qW##B);
#define zm3b(B) R0=vx(S2P_p_##B,S2M_z14_0_##B);qW##B=vxn(S2P_p_##B,q6##B);qa##B=va(S2P_p_##B,R0);qb##B=vo(S2P_p_##B,qW##B);qc##B=va(qV##B,vn(R0));qd##B=vo(qV##B,vn(qW##B));q5##B=vn(R0);q4##B=vn(qW##B);q3##B=R0;q1##B=qW##B;
#define zm_ha1(B,S0,C0,U0,S1,C1,U1) S0##B=vxn(U0##B,C0##B);C0##B=vd(U0##B,C0##B);S1##B=vxn(U1##B,C1##B);C1##B=vd(U1##B,C1##B);
#define zm_ha0(B,S0,C0,U0,S1,C1,U1) S0##B=vx(U0##B,C0##B);C0##B=va(U0##B,C0##B);S1##B=vx(U1##B,C1##B);C1##B=va(U1##B,C1##B);
#define zm_stp(B,U0,U1) qY##B=vx(vx(U0##B,qc##B),S2P_p_##B);qc##B=va(U0##B,vo(S2P_p_##B,qc##B));qZ##B=vx(vx(U1##B,qd##B),S2P_p_##B);qd##B=vo(U1##B,va(S2P_p_##B,qd##B));
#define zm_cnt(B,U0,U1) qY##B=vx(vx(U0##B,qc##B),qV##B);qc##B=va(qV##B,vo(U0##B,qc##B));qZ##B=vx(vx(U1##B,qd##B),qV##B);qd##B=vo(qV##B,va(U1##B,qd##B));
#define zm4a(B) qA##B=vx(S2P_pu22_##B,qW##B);qB##B=vx(S2P_pu22_##B,qX##B);qC##B=vx(S2P_pu22_##B,qY##B);qD##B=vx(S2P_pu22_##B,qZ##B);
#define zm4b(B) qA##B=vx(S2P_pu22_##B,qY##B);qB##B=vx(S2P_pu22_##B,qZ##B);qC##B=vx(S2P_pu22_##B,qW##B);qD##B=vx(S2P_pu22_##B,qX##B);
#define zm5a(B) qI##B=qW##B;qJ##B=qX##B;qK##B=qY##B;qM##B=qZ##B;qE##B=vx(qA##B,qL##B);qF##B=vx(qB##B,qH##B);qG##B=vx(qC##B,qL##B);qH##B=vx(qD##B,qH##B);
#define zm5b(B) qI##B=qY##B;qJ##B=qZ##B;qK##B=qW##B;qM##B=qX##B;qE##B=vx(qA##B,qL##B);qF##B=vx(qB##B,qH##B);qG##B=vx(qC##B,qL##B);qH##B=vx(qD##B,qH##B);
#define zm6a(B) qN##B=qW##B;qO##B=qX##B;qP##B=qY##B;qQ##B=qZ##B;q6##B=qa##B;q7##B=qb##B;q8##B=qc##B;q9##B=qd##B;
#define zm6b(B) qN##B=qY##B;qO##B=qZ##B;qP##B=qW##B;qQ##B=qX##B;q6##B=qc##B;q7##B=qd##B;q8##B=qa##B;q9##B=qb##B;
static volatile u32 EV2_RO,EV2_RE;
ALWAYS_INLINE void eval_stage2_4s_mod8_4blk(void){u256_v R0;u1 b3=(u1)((EV2_R0_0>>3u)&1u);EV2_RO=select32(b3,EV2_R0_0,EV2_R0_1);EV2_RE=select32(b3,EV2_R0_1,EV2_R0_0);EV2_R7=(EV2_R0_0>>7u)&0xfu;mid_eda_sc_4blk();Z4(z17)if(b3){Z4(zm3a)}else{Z4(zm3b)}if((EV2_RO>>4u)&1u){ZP(zm_ha1,qW,qa,qD,qX,qb,qG)}else{ZP(zm_ha0,qW,qa,qD,qX,qb,qG)}if((EV2_RE>>4u)&1u){ZP(zm_stp,qD,qG)}else{ZP(zm_cnt,qD,qG)}if(b3){Z4(zm4a)}else{Z4(zm4b)}if((EV2_RO>>5u)&1u){ZP(zm_ha1,qW,qa,qF,qX,qb,qE)}else{ZP(zm_ha0,qW,qa,qF,qX,qb,qE)}if((EV2_RE>>4u)&1u){if((EV2_RE>>5u)&1u){ZP(zm_ha1,qY,qc,qF,qZ,qd,qE)}else{ZP(zm_ha0,qY,qc,qF,qZ,qd,qE)}}else if((EV2_RE>>5u)&1u){ZP(zm_stp,qF,qE)}else{ZP(zm_cnt,qF,qE)}if(b3){Z4(zm5a)}else{Z4(zm5b)}if((EV2_RO>>6u)&1u){ZP(zm_ha1,qW,qa,q8,qX,qb,q9)}else{ZP(zm_ha0,qW,qa,q8,qX,qb,q9)}if(and8((u8)(EV2_RE>>4u),3u)!=0u){if((EV2_RE>>6u)&1u){ZP(zm_ha1,qY,qc,q8,qZ,qd,q9)}else{ZP(zm_ha0,qY,qc,q8,qZ,qd,q9)}}else{ZP(zm_stp,q8,q9)}if(b3){Z4(zm6a)}else{Z4(zm6b)}Z4(z4)Z4(z53)ZP(z11,qa,qV,qW,qb,qX,qc,qY,qd,qZ,qR,qT)ZP(z11,qn,qV,qa,qm,qb,ql,qc,qk,qd,qS,qU)Z4(z39)ZN(11,qx)ZN(12,qR)ZN(13,qS)ZN(14,qL)ZN(15,qi)ZN(16,qT)ZN(17,qU)ZN(18,qj)Z4(z6)ZS4(11,r0,qA,r1,qB,r2,qC,qV,qD)ZP(z14,q5,qR,r0,qW,qA,q4,r1,qX,qB,q2,r2,qY,qC,q0,qV,qZ,qD)ZS4(12,r0,qI,r1,qJ,r2,qK,qV,qM)ZP(z14,q5,qS,r0,qa,qI,q4,r1,qb,qJ,q2,r2,qc,qK,q0,qV,qd,qM)ZS4(13,r0,qN,r1,qO,r2,qP,qV,qQ)ZP(z15,q5,qL,r0,qA,qN,q4,qo,r1,qB,qO,q2,r2,qC,qP,q0,qV,qD,qQ)if((EV2_R0_0>>14)&1u){Z4(z73)}else{Z4(z74)}ZP(z20,q5,qi,r0,qI,q4,qp,r1,qJ,q2,r2,qK,q0,qV,qM)E2_M15=0u-((EV2_R0_0>>15)&1u);E2_M16=0u-((EV2_R0_0>>16)&1u);E2_M17=0u-((EV2_R0_0>>17)&1u);Z4(E4_BLK)}
ALWAYS_INLINE u32 scalar_reconstruct_y_v5(u16 a2_lo,u16 d_lo,u32 hi19,u1 u14,u32 C_w2,u32 const2){SRY_K11=(u32)and16(sub16(a2_lo,d_lo),0x7ffu);SRY_ULO=and16(add16(a2_lo,(u16)(C_w2&0x7ffu)),0x7ffu);SRY_R=(const2-((hi19<<11)|SRY_K11))&0x3fffffffu;SRY_ZF=add16(SRY_ULO,(u16)(SRY_R&0x7ffu));SRY_ZLO=and16(SRY_ZF,0x7ffu);SRY_C11=(u1)((SRY_ZF>>11)&1u);
SRY_B0=(u1)(SRY_ULO&1u);SRY_B1=(u1)((SRY_ULO>>1)&1u);SRY_B2=(u1)((SRY_ULO>>2)&1u);SRY_B3=(u1)((SRY_ULO>>3)&1u);SRY_B4=(u1)((SRY_ULO>>4)&1u);SRY_B5=(u1)((SRY_ULO>>5)&1u);SRY_B6=(u1)((SRY_ULO>>6)&1u);SRY_B7=(u1)((SRY_ULO>>7)&1u);SRY_B8=(u1)((SRY_ULO>>8)&1u);SRY_B9=(u1)((SRY_ULO>>9)&1u);SRY_B10=(u1)((SRY_ULO>>10)&1u);SRY_B11=(u1)(SRY_ZLO&1u);SRY_B12=(u1)((SRY_ZLO>>1)&1u);SRY_B13=(u1)((SRY_ZLO>>2)&1u);SRY_B14=(u1)((SRY_ZLO>>3)&1u);SRY_B15=(u1)((SRY_ZLO>>4)&1u);
SRY_B16=(u1)((SRY_ZLO>>5)&1u);SRY_B17=(u1)((SRY_ZLO>>6)&1u);SRY_B18=(u1)((SRY_ZLO>>7)&1u);SRY_B19=(u1)((SRY_ZLO>>8)&1u);SRY_B20=(u1)((SRY_ZLO>>9)&1u);SRY_B21=(u1)((SRY_ZLO>>10)&1u);SRY_B22=x1(x1(SRY_B3,SRY_B7),SRY_B11);SRY_B11=x1(x1(SRY_B4,SRY_B8),SRY_B12);
SRY_B12=x1(x1(SRY_B5,SRY_B9),SRY_B13);SRY_B13=x1(x1(SRY_B10,SRY_B6),SRY_B14);SRY_B14=x1(x1(SRY_B10,SRY_B18),u14);SRY_B18=(u1)((SRY_R>>18)&1u);SRY_B23=(u1)((SRY_R>>19)&1u);SRY_B24=(u1)((SRY_R>>20)&1u);SRY_B25=(u1)((SRY_R>>21)&1u);SRY_B26=x1(x1(x1(SRY_B22,SRY_B13),x1(SRY_B4,SRY_B14)),SRY_B18);
SRY_B27=x1(SRY_B18,SRY_B22);SRY_B28=o1(a1(SRY_B18,SRY_B22),a1(SRY_B27,SRY_B26));SRY_B18=x1(SRY_B23,SRY_B11);SRY_B26=x1(SRY_B18,SRY_B28);SRY_B27=o1(a1(SRY_B23,SRY_B11),a1(SRY_B18,SRY_B28));SRY_B18=x1(SRY_B24,SRY_B12);SRY_B23=x1(SRY_B18,SRY_B27);SRY_B28=o1(a1(SRY_B24,SRY_B12),a1(SRY_B18,SRY_B27));
SRY_B18=x1(SRY_B25,SRY_B13);SRY_B24=x1(SRY_B18,SRY_B28);SRY_B18=x1(x1(x1(SRY_B7,SRY_B15),x1(SRY_B5,SRY_B19)),SRY_B26);SRY_B19=x1(x1(x1(SRY_B8,SRY_B16),x1(SRY_B6,SRY_B20)),SRY_B23);SRY_B20=x1(x1(x1(SRY_B9,SRY_B17),x1(SRY_B7,SRY_B21)),SRY_B24);SRY_B21=(u1)((SRY_R>>14)&1u);SRY_B25=(u1)((SRY_R>>15)&1u);SRY_B27=(u1)((SRY_R>>16)&1u);
SRY_B28=(u1)((SRY_R>>17)&1u);SRY_B29=x1(x1(x1(SRY_B0,SRY_B13),SRY_B20),x1(SRY_B21,u14));SRY_B30=x1(SRY_B21,u14);SRY_B31=o1(a1(SRY_B21,u14),a1(SRY_B30,SRY_B29));SRY_B21=x1(SRY_B25,SRY_B18);SRY_B29=x1(SRY_B21,SRY_B31);SRY_B30=o1(a1(SRY_B25,SRY_B18),a1(SRY_B21,SRY_B31));SRY_B21=x1(SRY_B27,SRY_B19);
SRY_B25=x1(SRY_B21,SRY_B30);SRY_B31=o1(a1(SRY_B27,SRY_B19),a1(SRY_B21,SRY_B30));SRY_B21=x1(x1(SRY_B28,SRY_B20),SRY_B31);SRY_B27=x1(x1(SRY_B1,SRY_B22),SRY_B29);SRY_B28=x1(x1(SRY_B2,SRY_B11),SRY_B25);SRY_B25=x1(x1(SRY_B3,SRY_B12),SRY_B21);SRY_B21=x1(x1(SRY_B27,SRY_B7),SRY_B15);SRY_B15=x1(x1(SRY_B28,SRY_B8),SRY_B16);
SRY_B16=x1(x1(SRY_B25,SRY_B9),SRY_B17);SRY_B17=(u1)((SRY_R>>11)&1u);SRY_B29=(u1)((SRY_R>>12)&1u);SRY_B30=(u1)((SRY_R>>13)&1u);SRY_B31=x1(SRY_B17,SRY_B21);SRY_B32=x1(SRY_B31,SRY_C11);SRY_B33=o1(a1(SRY_B17,SRY_B21),a1(SRY_B31,SRY_C11));SRY_B17=x1(SRY_B29,SRY_B15);
SRY_B31=x1(SRY_B17,SRY_B33);SRY_B34=o1(a1(SRY_B29,SRY_B15),a1(SRY_B17,SRY_B33));SRY_B17=x1(x1(SRY_B30,SRY_B16),SRY_B34);SRY_B29=x1(x1(SRY_B27,SRY_B5),SRY_B26);SRY_B26=x1(x1(SRY_B28,SRY_B6),SRY_B23);SRY_B23=x1(x1(SRY_B25,SRY_B7),SRY_B24);SRY_B24=x1(x1(SRY_B22,u14),SRY_B32);SRY_B30=x1(x1(SRY_B18,SRY_B11),SRY_B31);SRY_B31=x1(x1(SRY_B19,SRY_B12),SRY_B17);
PK_Y1=(u8)((u8)SRY_B21<<3u);PK_Y1=or8(PK_Y1,(u8)((u8)SRY_B15<<4u));PK_Y1=or8(PK_Y1,(u8)((u8)SRY_B16<<5u));PK_Y1=or8(PK_Y1,(u8)((u8)u14<<6u));PK_Y1=or8(PK_Y1,(u8)((u8)SRY_B18<<7u));PACK8_SEQ(PK_Y2,SRY_B19,SRY_B20,SRY_B22,SRY_B11,SRY_B12,SRY_B13,SRY_B27,SRY_B28);PACK8_SEQ(PK_Y3,SRY_B25,SRY_B14,SRY_B29,SRY_B26,SRY_B23,SRY_B24,SRY_B30,SRY_B31);PK_H0=or16(SRY_ULO,(u16)((u16)PK_Y1<<8u));PK_H1=or16((u16)PK_Y2,(u16)((u16)PK_Y3<<8u));SRY_OUT=(u32)PK_H0|((u32)PK_H1<<16u);return SRY_OUT;}
NOINLINE int test_verified_good_pair(void){if(TV_TR==1u){if(CNT_G1>=CAP_G1){return CAP_ABORT;}CNT_G1++;}else{if(CNT_G2>=CAP_G2){return CAP_ABORT;}CNT_G2++;}load_cv_b0(TV_CVTAG);TV_CV0=CV_CUR.cv0;TV_CV1=CV_CUR.cv1;TV_CV2=CV_CUR.cv2;TV_CV3=CV_B0_CUR.cv3;TV_CV4=CV_CUR.cv4;TV_CV5=CV_CUR.cv5;TV_CV6=CV_B0_CUR.cv6;TV_CV7=CV_B0_CUR.cv7;TV_E0=TV_A0+TV_CV3-S0(TV_CV0)-maj32(TV_CV0,TV_CV1,TV_CV2);TV_E1=TV_A1+TV_CV2-S0(TV_A0)-maj32(TV_A0,TV_CV0,TV_CV1);TV_E2=TV_A2+TV_CV1-S0(TV_A1)-maj32(TV_A1,TV_A0,TV_CV0);
TV_E3=TV_A3+TV_CV0-S0(TV_A2)-maj32(TV_A2,TV_A1,TV_A0);TV_E4=CORE_A4+TV_A0-S0(TV_A3)-maj32(TV_A3,TV_A2,TV_A1);TV_E5=CORE_A5+TV_A1-S0(CORE_A4)-maj32(CORE_A4,TV_A3,TV_A2);TV_E6=CORE_A6+TV_A2-S0(CORE_A5)-maj32(CORE_A5,CORE_A4,TV_A3);TV_E7=CORE_A7+TV_A3-S0(CORE_A6)-maj32(CORE_A6,CORE_A5,CORE_A4);TV_M0=TV_E0-TV_CV3-TV_CV7-S1(TV_CV4)-ch32(TV_CV4,TV_CV5,TV_CV6)-0x428a2f98u;TV_M1=TV_E1-TV_CV2-TV_CV6-S1(TV_E0)-ch32(TV_E0,TV_CV4,TV_CV5)-0x71374491u;TV_M2=TV_E2-TV_CV1-TV_CV5-S1(TV_E1)-ch32(TV_E1,TV_E0,TV_CV4)-0xb5c0fbcfu;
TV_M3=TV_E3-TV_CV0-TV_CV4-S1(TV_E2)-ch32(TV_E2,TV_E1,TV_E0)-0xe9b5dba5u;TV_M4=TV_E4-TV_A0-TV_E0-S1(TV_E3)-ch32(TV_E3,TV_E2,TV_E1)-0x3956c25bu;TV_M5=TV_E5-TV_A1-TV_E1-S1(TV_E4)-ch32(TV_E4,TV_E3,TV_E2)-0x59f111f1u;TV_M6=TV_E6-TV_A2-TV_E2-S1(TV_E5)-ch32(TV_E5,TV_E4,TV_E3)-0x923f82a4u;TV_M7=TV_E7-TV_A3-TV_E3-S1(TV_E6)-ch32(TV_E6,TV_E5,TV_E4)-0xab1c5ed5u;TV_M8=CORE_E8-CORE_A4-TV_E4-S1(TV_E7)-ch32(TV_E7,TV_E6,TV_E5)-0xd807aa98u;TV_M9=CORE_E9-CORE_A5-TV_E5-S1(CORE_E8)-ch32(CORE_E8,TV_E7,TV_E6)-0x12835b01u;
TV_M10=CORE_E10-CORE_A6-TV_E6-S1(CORE_E9)-ch32(CORE_E9,CORE_E8,TV_E7)-0x243185beu;TV_M11=CORE_E11-CORE_A7-TV_E7-S1(CORE_E10)-ch32(CORE_E10,CORE_E9,CORE_E8)-0x550c7dc3u;TV_CVW=u256_mk4(pk2(TV_CV0,TV_CV1),pk2(TV_CV2,TV_CV3),pk2(TV_CV4,TV_CV5),pk2(TV_CV6,TV_CV7));TV_M07=u256_mk4(pk2(TV_M0,TV_M1),pk2(TV_M2,TV_M3),pk2(TV_M4,TV_M5),pk2(TV_M6,TV_M7));TV_MX8=u256_mk4(pk2(TV_M8,TV_M9),pk2(TV_M10,TV_M11),pk2(CORE_W12,CORE_W13),pk2(CORE_W14,CORE_W15));
TV_MY8=u256_mk4(pk2(TV_M8+0x40000000u,TV_M9+0xf7801000u),pk2(TV_M10+0xc0000000u,TV_M11+0x0601dcd4u),pk2(CORE_W12+0xffefe800u,CORE_W13),pk2(CORE_W14,CORE_W15));C39_VER_CVW=TV_CVW;C39_VER_M07=TV_M07;C39_VER_M815=TV_MX8;compress39_ver_reg();TV_DX=C39_VER_OUT;C39_VER_CVW=TV_CVW;C39_VER_M07=TV_M07;C39_VER_M815=TV_MY8;compress39_ver_reg();TV_DY=C39_VER_OUT;PRB_S11_PAIR();set_cv_done(TV_CVTAG);TV_HIT=not1((u1)(or64(or64(TV_DX.w0^TV_DY.w0,TV_DX.w1^TV_DY.w1),or64(TV_DX.w2^TV_DY.w2,TV_DX.w3^TV_DY.w3))!=0ULL));
#define OB4(D,S) OUTBUF_##D.w0=select64(TV_HIT,(S).w0,OUTBUF_##D.w0);OUTBUF_##D.w1=select64(TV_HIT,(S).w1,OUTBUF_##D.w1);OUTBUF_##D.w2=select64(TV_HIT,(S).w2,OUTBUF_##D.w2);OUTBUF_##D.w3=select64(TV_HIT,(S).w3,OUTBUF_##D.w3);
OB4(0,CV_B0_CUR.b0_lo)OB4(1,CV_B0_CUR.b0_hi)OB4(2,TV_M07)OB4(3,TV_MX8)OB4(4,CV_B0_CUR.b0_lo)OB4(5,CV_B0_CUR.b0_hi)OB4(6,TV_M07)OB4(7,TV_MY8)
#undef OB4
if(TV_HIT&&PRB_ALLOW_FOUND){return FOUND;}return 0;}NOINLINE int stage3_check_y(void){S2S_NQ=and16(S2S_HQ,sub16(S2S_HQ,1u));if((u8)S2S_HQ==0u){S2S_L8M=xor8((u8)(S2S_HQ>>8u),(u8)(S2S_NQ>>8u));
#define SB11(P,O,E) P##0=(u8)(O##0 E);P##1=(u8)(O##1 E);P##2=(u8)(O##2 E);P##3=(u8)(O##3 E);P##4=(u8)(O##4 E);P##5=(u8)(O##5 E);P##6=(u8)(O##6 E);P##7=(u8)(O##7 E);P##8=(u8)(O##8 E);P##9=(u8)(O##9 E);P##10=(u8)(O##10 E);
SB11(S2S_BA,S2S_QA,>>8u)S2S_BD1=(u8)(S2S_QD1>>8u);S2S_BD2=(u8)(S2S_QD2>>8u);S2S_BD3=(u8)(S2S_QD3>>8u);S2S_BD4=(u8)(S2S_QD4>>8u);S2S_BD5=(u8)(S2S_QD5>>8u);S2S_BD6=(u8)(S2S_QD6>>8u);S2S_BD7=(u8)(S2S_QD7>>8u);S2S_BD8=(u8)(S2S_QD8>>8u);S2S_BD9=(u8)(S2S_QD9>>8u);S2S_BD10=(u8)(S2S_QD10>>8u);S2S_BD11=(u8)(S2S_QD11>>8u);}else{S2S_L8M=xor8((u8)S2S_HQ,(u8)S2S_NQ);
SB11(S2S_BA,S2S_QA,+0u)S2S_BD1=(u8)S2S_QD1;S2S_BD2=(u8)S2S_QD2;S2S_BD3=(u8)S2S_QD3;S2S_BD4=(u8)S2S_QD4;S2S_BD5=(u8)S2S_QD5;S2S_BD6=(u8)S2S_QD6;S2S_BD7=(u8)S2S_QD7;S2S_BD8=(u8)S2S_QD8;S2S_BD9=(u8)S2S_QD9;S2S_BD10=(u8)S2S_QD10;S2S_BD11=(u8)S2S_QD11;
#undef SB11
}S2S_HQ=S2S_NQ;PACK8_SEQ(PK_Y0,(u1)(and8(S2S_BA0,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BA1,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BA2,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BA3,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BA4,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BA5,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BA6,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BA7,S2S_L8M)==S2S_L8M));PK_Y1=(u8)(u1)(and8(S2S_BA8,S2S_L8M)==S2S_L8M);PK_Y1=or8(PK_Y1,(u8)((u8)(u1)(and8(S2S_BA9,S2S_L8M)==S2S_L8M)<<1u));PK_Y1=or8(PK_Y1,(u8)((u8)(u1)(and8(S2S_BA10,S2S_L8M)==S2S_L8M)<<2u));
S2S_A2LO=or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));PACK8_SEQ(PK_Y0,(u1)((S2S_A2LO&1u)^1u),(u1)(and8(S2S_BD1,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BD2,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BD3,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BD4,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BD5,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BD6,S2S_L8M)==S2S_L8M),(u1)(and8(S2S_BD7,S2S_L8M)==S2S_L8M));
PK_Y1=(u8)(u1)(and8(S2S_BD8,S2S_L8M)==S2S_L8M);PK_Y1=or8(PK_Y1,(u8)((u8)(u1)(and8(S2S_BD9,S2S_L8M)==S2S_L8M)<<1u));PK_Y1=or8(PK_Y1,(u8)((u8)(u1)(and8(S2S_BD10,S2S_L8M)==S2S_L8M)<<2u));PK_Y1=or8(PK_Y1,(u8)((u8)(u1)(and8(S2S_BD11,S2S_L8M)==S2S_L8M)<<3u));S2S_DLO=or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));S3_Y=scalar_reconstruct_y_v5(S2S_A2LO,S2S_DLO,S2S_HI19,S2S_U14,S3_CW2,S3_CN2);if(CNT_S2Y>=CAP_S2Y){return CAP_ABORT;}CNT_S2Y++;S3_S0Y=s0(S3_Y);S3_KP=S3_CN2CW2-S3_S0Y;if(!f10_ok(S3_KP)){return 0;}
S3_A2=S3_Y-S3_CW2;S3_KP=S3_KP+S3_A2;S3_A2E6=S3_A2+C_E6_BASE;S3_B1=(S3_KP>>1)&1u;S3_B2=(S3_KP>>2)&1u;S3_B5=(S3_KP>>5)&1u;S3_B7=(S3_KP>>7)&1u;S3_B9=(S3_KP>>9)&1u;S3_B14=(S3_KP>>14)&1u;if(S3_B1){if(CNT_F10_16>=CAP_F10_16){return CAP_ABORT;}CNT_F10_16++;}else{if(CNT_F10_8>=CAP_F10_8){return CAP_ABORT;}CNT_F10_8++;}S3_W7B=S3_B5^S3_B7;S3_W9B=((S3_B5|S3_B7)^S3_B9^1u);S3_WBASE=0x16a83440u|S3_B1|(S3_B5<<3)|(S3_B5<<5)|(S3_W7B<<7)|(S3_W9B<<9)|(S3_B14<<14)|((S3_B14^1u)<<15);S3_T0B=sub8(0u,and8((u8)(S3_KP>>24u),0xc0u));
S3_T1B=and8(sub8(S3_T0B,0x20u),0xe0u);S3_W1_LO=select8((u1)(S3_B1&1u),0u,xor8((u8)S3_B2,1u));S3_W1_HI=select8((u1)(S3_B1&1u),1u,S3_W1_LO);S3_W1_END=add8(S3_W1_HI,1u);S3_W1I=S3_W1_LO;do{S3_W1M=S3_WBASE|((u32)S3_W1I<<1u);S3_W1I=add8(S3_W1I,1u);S3_TI=0u;do{S3_WTM=S3_W1M|((u32)select8((u1)(S3_TI&1u),S3_T1B,S3_T0B)<<24u);S3_TI=add8(S3_TI,1u);S3_I18=0u;do{S3_W18=S3_WTM|((u32)S3_I18<<18u);S3_I18=add8(S3_I18,1u);S3_I22=0u;do{S3_W11=S3_W18|((u32)S3_I22<<22u);S3_I22=add8(S3_I22,1u);
S3_A3=CA3_BASE-S3_W11;S3_E7=S3_A3+E7_BASE;S3_E6=S3_A2E6-maj32(CORE_A5,CORE_A4,S3_A3);if(((S3_E6^S3_E7)>>30)&1u){continue;}if((maj32(CORE_A4,S3_A3,S3_A2)-ch32(CORE_E8,S3_E7,S3_E6))!=S3_FIB){continue;}if(CNT_F10_HIT>=CAP_F10_HIT){return CAP_ABORT;}CNT_F10_HIT++;S3_E4=S3_A0S+CORE_A4-S0(S3_A3)-maj32(S3_A3,S3_A2,S3_A1);S3_E5=S3_A1+CORE_A5-S0(CORE_A4)-maj32(CORE_A4,S3_A3,S3_A2);S3_W8=CORE_E8-CORE_A4-S3_E4-S1(S3_E7)-ch32(S3_E7,S3_E6,S3_E5)-0xd807aa98u;if(!f8_ok_p4(S3_W8)){continue;}S3_TR=f11_tier(S3_W11);if(S3_TR!=0){
TV_A0=S3_A0S;TV_A1=S3_A1;TV_A2=S3_A2;TV_A3=S3_A3;TV_TR=(u8)S3_TR;TV_CVTAG=S3_CVTAG;S3_RC=test_verified_good_pair();if(S3_RC!=0){return S3_RC;}}}while(!(S3_I22==2u));}while(!(S3_I18==2u));}while(!(S3_TI==2u));}while(!(S3_W1I==S3_W1_END));return 0;}
#define DRAIN_S2_Q16(W, SH) do{\
S2S_HQ=(u16)((S2S_HM>>(SH))&0xffffULL);\
if(S2S_HQ!=0u){do{\
S2S_QA0=(u16)(S2D_a0.W>>(SH));S2S_QA1=(u16)(S2D_a1.W>>(SH));S2S_QA2=(u16)(S2D_a2.W>>(SH));S2S_QA3=(u16)(S2D_a3.W>>(SH));\
S2S_QA4=(u16)(S2D_a4.W>>(SH));S2S_QA5=(u16)(S2D_a5.W>>(SH));S2S_QA6=(u16)(S2D_a6.W>>(SH));S2S_QA7=(u16)(S2D_a7.W>>(SH));\
S2S_QA8=(u16)(S2D_a8.W>>(SH));S2S_QA9=(u16)(S2D_a9.W>>(SH));S2S_QA10=(u16)(S2D_a10.W>>(SH));\
S2S_QD1=(u16)(S2D_d1.W>>(SH));S2S_QD2=(u16)(S2D_d2.W>>(SH));S2S_QD3=(u16)(S2D_d3.W>>(SH));S2S_QD4=(u16)(S2D_d4.W>>(SH));\
S2S_QD5=(u16)(S2D_d5.W>>(SH));S2S_QD6=(u16)(S2D_d6.W>>(SH));S2S_QD7=(u16)(S2D_d7.W>>(SH));S2S_QD8=(u16)(S2D_d8.W>>(SH));\
S2S_QD9=(u16)(S2D_d9.W>>(SH));S2S_QD10=(u16)(S2D_d10.W>>(SH));S2S_QD11=(u16)(S2D_d11.W>>(SH));\
S2S_RC=stage3_check_y();\
if(S2S_RC!=0){return S2S_RC;}\
if(get_cv_done(S3_CVTAG)){return 0;}\
}while(S2S_HQ!=0u);}\
}while(0)
NOINLINE int process_s2_stream_v51(void){if(CNT_S2_STR>=CAP_S2_STR){return CAP_ABORT;}CNT_S2_STR++;if(S2S_HMASK.w0!=0ULL){if(CNT_S2_LIMB>=CAP_S2_LIMB){return CAP_ABORT;}CNT_S2_LIMB++;S2S_HM=S2S_HMASK.w0;DRAIN_S2_Q16(w0,0u);DRAIN_S2_Q16(w0,16u);DRAIN_S2_Q16(w0,32u);DRAIN_S2_Q16(w0,48u);}if(S2S_HMASK.w1!=0ULL){if(CNT_S2_LIMB>=CAP_S2_LIMB){return CAP_ABORT;}CNT_S2_LIMB++;S2S_HM=S2S_HMASK.w1;DRAIN_S2_Q16(w1,0u);DRAIN_S2_Q16(w1,16u);DRAIN_S2_Q16(w1,32u);DRAIN_S2_Q16(w1,48u);}
if(S2S_HMASK.w2!=0ULL){if(CNT_S2_LIMB>=CAP_S2_LIMB){return CAP_ABORT;}CNT_S2_LIMB++;S2S_HM=S2S_HMASK.w2;DRAIN_S2_Q16(w2,0u);DRAIN_S2_Q16(w2,16u);DRAIN_S2_Q16(w2,32u);DRAIN_S2_Q16(w2,48u);}if(S2S_HMASK.w3!=0ULL){if(CNT_S2_LIMB>=CAP_S2_LIMB){return CAP_ABORT;}CNT_S2_LIMB++;S2S_HM=S2S_HMASK.w3;DRAIN_S2_Q16(w3,0u);DRAIN_S2_Q16(w3,16u);DRAIN_S2_Q16(w3,32u);DRAIN_S2_Q16(w3,48u);}return 0;}
#define U256_NZ_G(G) ((u1)(or64(or64((G).w0,(G).w1),or64((G).w2,(G).w3))!=0ULL))
#define LOAD_S2D_BLK(B) do{\
S2D_a0.v=CUR_B##B##_A0.v;S2D_a1.v=CUR_B##B##_A1.v;S2D_a2.v=CUR_B##B##_A2.v;S2D_a3.v=CUR_B##B##_A3.v;S2D_a4.v=CUR_B##B##_A4.v;S2D_a5.v=CUR_B##B##_A5.v;S2D_a6.v=CUR_B##B##_A6.v;S2D_a7.v=CUR_B##B##_A7.v;S2D_a8.v=CUR_B##B##_A8.v;S2D_a9.v=CUR_B##B##_A9.v;S2D_a10.v=CUR_B##B##_A10.v;\
S2D_d1.v=CUR_B##B##_D1.v;S2D_d2.v=CUR_B##B##_D2.v;S2D_d3.v=CUR_B##B##_D3.v;S2D_d4.v=CUR_B##B##_D4.v;S2D_d5.v=CUR_B##B##_D5.v;S2D_d6.v=CUR_B##B##_D6.v;S2D_d7.v=CUR_B##B##_D7.v;S2D_d8.v=CUR_B##B##_D8.v;S2D_d9.v=CUR_B##B##_D9.v;S2D_d10.v=CUR_B##B##_D10.v;S2D_d11.v=CUR_B##B##_D11.v;\
}while(0)
#define CALL_S2P(HM, HI, U14) do{\
S2S_HMASK.v=(HM).v;S2S_HI19=(HI);S2S_U14=(U14);\
HTC_RC=process_s2_stream_v51();if(HTC_RC!=0||get_cv_done(HTC_CVTAG)){return HTC_RC;}\
}while(0)
#define DRAIN_4S_BLK_RAW(B) do{\
if(U256_NZ_G(S2_H0_##B)){LOAD_S2D_BLK(B);CALL_S2P(S2_H0_##B,HI19_0_R,0u);}\
if(U256_NZ_G(S2_H1_##B)){LOAD_S2D_BLK(B);CALL_S2P(S2_H1_##B,HI19_0_R,1u);}\
if(U256_NZ_G(S2_H2_##B)){LOAD_S2D_BLK(B);CALL_S2P(S2_H2_##B,HI19_1_R,0u);}\
if(U256_NZ_G(S2_H3_##B)){LOAD_S2D_BLK(B);CALL_S2P(S2_H3_##B,HI19_1_R,1u);}\
}while(0)
#define DRAIN_4S_BLK_MASK(B, VM) do{\
HTC_M0.v=va(S2_H0_##B.v,(VM).v);HTC_M1.v=va(S2_H1_##B.v,(VM).v);HTC_M2.v=va(S2_H2_##B.v,(VM).v);HTC_M3.v=va(S2_H3_##B.v,(VM).v);\
if(U256_NZ_G(HTC_M0)){LOAD_S2D_BLK(B);CALL_S2P(HTC_M0,HI19_0_R,0u);}\
if(U256_NZ_G(HTC_M1)){LOAD_S2D_BLK(B);CALL_S2P(HTC_M1,HI19_0_R,1u);}\
if(U256_NZ_G(HTC_M2)){LOAD_S2D_BLK(B);CALL_S2P(HTC_M2,HI19_1_R,0u);}\
if(U256_NZ_G(HTC_M3)){LOAD_S2D_BLK(B);CALL_S2P(HTC_M3,HI19_1_R,1u);}\
}while(0)
NOINLINE int handle_true_claw(void){if(CNT_S15_D19>=CAP_S15_D19){return CAP_ABORT;}CNT_S15_D19++;HTC_F0=DL_F0;HTC_CVTAG=(u8)((DL_C0&1ULL)|((DL_C1&1ULL)<<1)|((DL_C2&1ULL)<<2));if(get_cv_done(HTC_CVTAG)){return 0;}
B3=x1(Y1,B10);B4=x1(((u1)((DL_U4>>2)&1u)),B3);B5=x1(((u1)((DL_U4>>3)&1u)),B4);B9=x1(Y0,B5);B11=x1(Y23,((u1)(DL_U4&1u)));B12=x1(Y24,B7);B13=x1(B12,B11);B14=x1(Y21,B13);B15=x1(B9,B14);B9=x1(Y14,B29);B16=x1(B40,B57);B17=x1(B25,B51);B18=x1(B17,B16);B19=x1(Y2,Y3);B21=x1(Y22,B0);B22=x1(B1,B21);B24=x1(Y6,B22);B27=x1(B24,B19);B19=x1(Y9,Y10);B28=x1(Y19,Y21);B30=x1(B28,B12);B33=x1(B30,B19);
B34=x1(B33,B27);B35=x1(B34,B18);B18=x1(B31,B23);B36=x1(B18,B35);B37=x1(Y11,Y12);B38=x1(B37,B4);B39=x1(B38,B36);B41=x1(B9,B39);B42=x1(Y14,B64);B43=x1(B20,B46);B44=x1(B34,B43);B34=x1(B60,B47);B45=x1(B34,B44);B44=x1(B66,B32);B48=x1(B44,B45);B49=x1(B38,B48);B38=x1(B42,B49);B50=x1(((u1)((DL_U4>>1)&1u)),B37);B52=x1(B50,B18);B18=x1(B52,B35);B53=x1(B18,B5);B54=x1(B50,B44);
B44=x1(B54,B45);B55=x1(B44,B5);B5=x1(B40,B24);B56=x1(B9,B5);B58=x1(Y8,B6);B59=x1(B11,B58);B11=x1(Y5,B59);B62=x1(B3,B11);B3=x1(B56,B62);B63=x1(B20,B24);B24=x1(B42,B63);B63=x1(B24,B62);B62=x1(B4,B52);B65=x1(B62,B5);B5=x1(B17,B9);B62=x1(B33,B5);B67=x1(B65,B62);B65=x1(B4,B54);B68=x1(B33,B34);B69=x1(B65,B68);B65=x1(B69,B24);B69=x1(Y20,B59);
B70=x1(B26,B69);B71=x1(B4,B70);B72=x1(B25,B30);B73=x1(B71,B72);B71=x1(B61,B69);B69=x1(B4,B71);B74=x1(B60,B30);B30=x1(B69,B74);B69=x1(((u1)((DL_U4>>1)&1u)),B4);B75=x1(B23,B51);B76=x1(((u1)((DL_U4>>3)&1u)),B27);B27=x1(B16,B76);B16=x1(B75,B27);B75=x1(B19,B50);B50=x1(((u1)((DL_U4>>2)&1u)),B11);B11=x1(B50,B75);B75=x1(B16,B11);B16=x1(B32,B47);B77=x1(B43,B76);B43=x1(B16,B77);B16=x1(B43,B11);B11=x1(Y5,((u1)((DL_U4>>3)&1u)));
B43=x1(B35,B11);B35=x1(B45,B11);B11=x1(B52,B70);B45=x1(B11,B27);B27=x1(B54,B71);B76=x1(B27,B77);B77=x1(B9,B18);B9=x1(B42,B44);B78=x1(((u1)((DL_U4>>2)&1u)),B18);B79=x1(((u1)((DL_U4>>2)&1u)),B44);B80=x1(((u1)((DL_U4>>3)&1u)),B37);B37=x1(B36,B80);B36=x1(B48,B80);B48=x1(Y5,B33);B33=x1(B48,B17);B17=x1(B33,B11);B33=x1(Y5,B68);B48=x1(B33,B27);B33=x1(B52,B50);B80=x1(B33,B72);B33=x1(B54,B50);B50=x1(B33,B74);
B33=x1(B25,B52);B52=x1(Y23,B22);B22=x1(((u1)((DL_U4>>3)&1u)),B28);B28=x1(B22,B52);B52=x1(Y5,B28);B28=x1(B33,B52);B33=x1(B60,B54);B54=x1(B33,B52);B33=x1(B11,B56);B11=x1(B24,B27);B24=x1(((u1)((DL_U4>>3)&1u)),B70);B27=x1(B24,B62);B24=x1(((u1)((DL_U4>>3)&1u)),B42);B52=x1(B24,B71);B24=x1(B52,B68);B52=x1(B26,B5);B5=x1(B58,B22);B22=x1(B19,B5);B5=x1(Y20,((u1)(DL_U4&1u)));B19=x1(B5,B22);B5=x1(B52,B19);B22=x1(B61,B34);
B34=x1(B22,B42);B22=x1(B34,B19);B19=x1(((u1)((DL_U4>>3)&1u)),B59);B34=x1(B19,B72);B42=x1(B74,B19);B52=x1(B12,B21);B12=x1(B52,B19);B19=x1(Y21,B21);B52=x1(((u1)((DL_U4>>1)&1u)),B14);B14=x1(((u1)((DL_U4>>1)&1u)),B21);B21=x1(B14,B13);if(HTC_WHICH){PACK8_SEQ(PK_Y0,not1(B63),not1(B24),B49,not1(B50),not1(B76),(u1)((DL_U4>>3)&1u),not1(B79),B11);PACK8_SEQ(PK_Y1,B69,B4,not1(B42),B65,B52,B44,not1(B54),B9);PACK8_SEQ(PK_Y2,B21,B16,B30,B38,B36,not1(B35),not1(B55),B15);
PACK8_SEQ(PK_Y3,1u,B48,(u1)((DL_U4>>1)&1u),B19,(u1)((DL_U4>>2)&1u),not1(B22),B69,not1(B12));}else{PACK8_SEQ(PK_Y0,B3,not1(B27),not1(B39),not1(B80),not1(B45),(u1)((DL_U4>>3)&1u),not1(B78),B33);PACK8_SEQ(PK_Y1,not1(B69),not1(B4),B34,not1(B67),B52,B18,not1(B28),B77);PACK8_SEQ(PK_Y2,B21,not1(B75),not1(B73),not1(B41),B37,B43,B53,not1(B15));PACK8_SEQ(PK_Y3,0u,not1(B17),(u1)((DL_U4>>1)&1u),B19,(u1)((DL_U4>>2)&1u),not1(B5),not1(B69),not1(B12));}
PK_H0=or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));PK_H1=or16((u16)PK_Y2,(u16)((u16)PK_Y3<<8u));HTC_U=(u32)PK_H0|((u32)PK_H1<<16u);PK_Y0=or8(or8(or8(0x07u,(u8)((u8)(DL_A8&1ULL)<<3u)),or8((u8)((u8)(DL_A9&1ULL)<<4u),(u8)((u8)(DL_A10&1ULL)<<5u))),or8((u8)((u8)(DL_A0&1ULL)<<6u),(u8)((u8)(DL_A1&1ULL)<<7u)));PK_Y1=or8(or8(0x0eu,(u8)(DL_A2&1ULL)),or8(or8((u8)((u8)(DL_A3&1ULL)<<5u),(u8)((u8)(DL_A4&1ULL)<<6u)),(u8)((u8)(DL_A5&1ULL)<<7u)));PK_H1=or16(or16(0x7ffcu,(u16)(DL_A6&1ULL)),(u16)((u16)(DL_A7&1ULL)<<1u));
load_cv_slot(HTC_CVTAG);HTC_A0S=CV_CUR.c9-(((u32)or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u)))|((u32)PK_H1<<16u));HTC_E0S=HTC_A0S+CV_CUR.ce0;HTC_MJA=S0(HTC_A0S)+maj32(HTC_A0S,CV_CUR.cv0,CV_CUR.cv1);HTC_CHE=HTC_MJA+S1(HTC_E0S)+ch32(HTC_E0S,CV_CUR.cv4,CV_CUR.cv5);HTC_XV=CV_CUR.cx0+HTC_CHE-HTC_A0S;HTC_X32=HTC_XV-HTC_F0;HTC_DF32=(s0(HTC_U)-HTC_U)-HTC_X32;if((HTC_DF32&0xbfffffffu)!=0u){return 0;}if(CNT_CLAW>=CAP_CLAW){return CAP_ABORT;}CNT_CLAW++;HTC_FIB=HTC_F0|HTC_DF32|(HTC_DF32<<1u);HTC_A1=HTC_U+(HTC_CHE-CV_CUR.ch0);
HTC_E1=(CV_CUR.cv2+HTC_A1)-HTC_MJA;HTC_S0A=0x4a3f0431u-S0(HTC_A1)-maj32(HTC_A1,HTC_A0S,CV_CUR.cv0);HTC_CW2=HTC_S0A-CV_CUR.cv5-S1(HTC_E1)-ch32(HTC_E1,HTC_E0S,CV_CUR.cv4);S3_CN2CW2=S0_G17_W15-HTC_U;HTC_CN2=S3_CN2CW2-HTC_CW2;HTC_C2H=(HTC_CN2>>11)&0x7ffffu;HTC_R0_0=(HTC_C2H-HI19_0_R)&0x7ffffu;HTC_R0_1=(HTC_C2H-HI19_1_R)&0x7ffffu;HTC_DL_0=HTC_R0_0^((HTC_R0_0-1u)&0x7ffffu);if((and8((u8)HTC_R0_0,0x7fu)==0u)||(and8((u8)HTC_R0_1,0x7fu)==0u)){HTC_CAT4=5u;if(CNT_S2_SLOW>=CAP_S2_SLOW){return CAP_ABORT;}CNT_S2_SLOW++;
}else if(and8((u8)HTC_R0_0,0x78u)==0x78u){HTC_CAT4=4u;if(CNT_S2_MID>=CAP_S2_MID){return CAP_ABORT;}CNT_S2_MID++;}else if(and8((u8)HTC_R0_0,7u)==0u){HTC_CAT4=6u;if(CNT_S2_M8>=CAP_S2_M8){return CAP_ABORT;}CNT_S2_M8++;}else if((u1)(HTC_R0_0&1u)){HTC_CAT4=select8((u1)((HTC_R0_0>>3u)&1u),2u,0u);if(CNT_S2_C02>=CAP_S2_C02){return CAP_ABORT;}CNT_S2_C02++;}else{HTC_CAT4=select8((u1)((HTC_R0_0>>3u)&1u),3u,1u);if(CNT_S2_C13>=CAP_S2_C13){return CAP_ABORT;}CNT_S2_C13++;}S2P_CW2=HTC_CW2;S2P_CN2=HTC_CN2;s2_prefix_4blk();if(HTC_CAT4<=3u){
if((CNT_S2_4C14>CAP_S2_4C14-128u)||(CNT_S2_4C15>CAP_S2_4C15-128u)){return CAP_ABORT;}EV2_CAT=HTC_CAT4;EV2_R0_0=HTC_R0_0;EV2_R0_1=HTC_R0_1;EV2_DL_0=HTC_DL_0;eval_stage2_4s_fast_4blk();}else if(HTC_CAT4==6u){if((CNT_S2_4C14>CAP_S2_4C14-128u)||(CNT_S2_4C15>CAP_S2_4C15-128u)){return CAP_ABORT;}EV2_R0_0=HTC_R0_0;EV2_R0_1=HTC_R0_1;eval_stage2_4s_mod8_4blk();}else if(HTC_CAT4==4u){if((CNT_S2_2C14>CAP_S2_2C14-128u)||(CNT_S2_2C15>CAP_S2_2C15-128u)){return CAP_ABORT;}HTC_DL_1=HTC_R0_1^((HTC_R0_1-1u)&0x7ffffu);HTC_C2_1=select8((u1)(and8((u8)HTC_R0_1,7u)==0u),2u,select8((u1)(HTC_R0_1&1u),0u,1u));
EV2_CAT=select8((u1)(and8((u8)HTC_R0_0,7u)==0u),2u,select8((u1)(HTC_R0_0&1u),0u,1u));EV2_R0_0=HTC_R0_0;EV2_DL_0=HTC_DL_0;EV2_ISHI=0u;eval_stage2_2s_fast_half_4blk();EV2_CAT=HTC_C2_1;EV2_R0_0=HTC_R0_1;EV2_DL_0=HTC_DL_1;EV2_ISHI=1u;eval_stage2_2s_fast_half_4blk();}else{HTC_DL_1=HTC_R0_1^((HTC_R0_1-1u)&0x7ffffu);EV2_R0_0=HTC_R0_0;EV2_DL_0=HTC_DL_0;EV2_ISHI=0u;eval_stage2_2s_slow_half_4blk();EV2_R0_0=HTC_R0_1;EV2_DL_0=HTC_DL_1;EV2_ISHI=1u;eval_stage2_2s_slow_half_4blk();}
S3_CW2=HTC_CW2;S3_CN2=HTC_CN2;S3_FIB=HTC_FIB;S3_A0S=HTC_A0S;S3_A1=HTC_A1;S3_CVTAG=HTC_CVTAG;DRAIN_4S_BLK_RAW(0);DRAIN_4S_BLK_RAW(1);DRAIN_4S_BLK_RAW(2);DRAIN_4S_BLK_MASK(3,CUR_B3_VMASK);return 0;}
#define U8(F) F(0)F(1)F(2)F(3)F(4)F(5)F(6)F(7)
#define U11(F) U8(F)F(8)F(9)F(10)
#define U16(F) U11(F)F(11)F(12)F(13)F(14)F(15)
#define U25(F) U16(F)F(16)F(17)F(18)F(19)F(20)F(21)F(22)F(23)F(24)
#define DY_B(K) Y##K=(u1)(DL_Y##K&1ULL);
#define SY_R(K) DL_Y##K>>=1;
#define SM_R(K) DL_M##K>>=1;
#define SA_R(K) DL_A##K>>=1;
#define DRAIN_1BIT do{if((u1)(DL_ANY&1ULL)){U25(DY_B)PACK8_SEQ(PK_Y0,(u1)(DL_M0&1ULL),(u1)(DL_M1&1ULL),(u1)(DL_M2&1ULL),(u1)(DL_M3&1ULL),(u1)(DL_M4&1ULL),(u1)(DL_M5&1ULL),(u1)(DL_M6&1ULL),(u1)(DL_M7&1ULL));PACK8_SEQ(PK_Y1,(u1)(DL_M8&1ULL),(u1)(DL_M9&1ULL),(u1)(DL_M10&1ULL),(u1)(DL_M11&1ULL),(u1)(DL_M12&1ULL),(u1)(DL_M13&1ULL),(u1)(DL_M14&1ULL),(u1)(DL_M15&1ULL));DL_U4M=or16((u16)PK_Y0,(u16)((u16)PK_Y1<<8u));if(DL_U4M!=0u){do{DL_U4=(u8)ctz16(DL_U4M);DL_U4M=and16(DL_U4M,sub16(DL_U4M,1u));if(CNT_S15_U4>=CAP_S15_U4){return CAP_ABORT;}CNT_S15_U4++;ru4_scalar_11chk_v51();if(RU4_OK0){HTC_WHICH=0u;DL_RC=handle_true_claw();if(DL_RC!=0){return DL_RC;}}if(RU4_OK1){HTC_WHICH=1u;DL_RC=handle_true_claw();if(DL_RC!=0){return DL_RC;}}}while(DL_U4M!=0u);}}DL_ANY>>=1;U25(SY_R)U16(SM_R)U11(SA_R)DL_C0>>=1;DL_C1>>=1;DL_C2>>=1;}while(0)
NOINLINE int drain_limb_64(void){DL_I=0u;do{DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DRAIN_1BIT;DL_I=add8(DL_I,1u);}while(!(DL_I==8u));return 0;}
#define LD_Y4_24(W) DL_Y4=S15_Y4.W;DL_Y5=S15_Y5.W;DL_Y6=S15_Y6.W;DL_Y7=S15_Y7.W;DL_Y8=S15_Y8.W;DL_Y9=S15_Y9.W;DL_Y10=S15_Y10.W;DL_Y11=S15_Y11.W;DL_Y12=S15_Y12.W;DL_Y13=S15_Y13.W;DL_Y14=S15_Y14.W;DL_Y15=S15_Y15.W;DL_Y16=S15_Y16.W;DL_Y17=S15_Y17.W;DL_Y18=S15_Y18.W;DL_Y19=S15_Y19.W;DL_Y20=S15_Y20.W;DL_Y21=S15_Y21.W;DL_Y22=S15_Y22.W;DL_Y23=S15_Y23.W;DL_Y24=S15_Y24.W;
#define LD_AC(W) DL_A0=BP_A0_0.W;DL_A1=BP_A0_1.W;DL_A2=BP_A0_2.W;DL_A3=BP_A0_3.W;DL_A4=BP_A0_4.W;DL_A5=BP_A0_5.W;DL_A6=BP_A0_6.W;DL_A7=BP_A0_7.W;DL_A8=BP_A0_8.W;DL_A9=BP_A0_9.W;DL_A10=BP_A0_10.W;DL_C0=BP_CV_0.W;DL_C1=BP_CV_1.W;DL_C2=BP_CV_2.W;
#define LOAD_DL_C0_W(W) do{DL_ANY=S15_ANY.W;DL_Y0=S15_Y0.W;DL_Y1=S15_Y1.W;DL_Y2=S15_Y2.W;DL_Y3=S15_Y3.W;LD_Y4_24(W)DL_M0=S15_M0.W;DL_M1=S15_M1.W;DL_M2=S15_M2.W;DL_M3=S15_M3.W;DL_M4=S15_M4.W;DL_M5=S15_M5.W;DL_M6=S15_M6.W;DL_M7=S15_M7.W;DL_M8=S15_M8.W;DL_M9=S15_M9.W;DL_M10=S15_M10.W;DL_M11=S15_M11.W;DL_M12=S15_M12.W;DL_M13=S15_M13.W;DL_M14=S15_M14.W;DL_M15=S15_M15.W;LD_AC(W)}while(0)
#define LOAD_DL_C1_W(W) do{DL_ANY=BP_XV_0.W;DL_Y0=BP_XV_1.W;DL_Y1=BP_XV_2.W;DL_Y2=BP_XV_3.W;DL_Y3=BP_XV_4.W;LD_Y4_24(W)DL_M0=BP_XV_5.W;DL_M1=BP_XV_6.W;DL_M2=BP_XV_7.W;DL_M3=BP_XV_8.W;DL_M4=BP_XV_9.W;DL_M5=BP_XV_10.W;DL_M6=BP_XV_11.W;DL_M7=BP_XV_12.W;DL_M8=BP_XV_13.W;DL_M9=BP_XV_14.W;DL_M10=BP_XV_15.W;DL_M11=BP_XV_16.W;DL_M12=BP_XV_17.W;DL_M13=BP_XV_18.W;DL_M14=BP_XV_19.W;DL_M15=BP_XV_20.W;LD_AC(W)}while(0)
#define LOAD_DL_C2_W(W) do{DL_ANY=BP_XV_21.W;DL_Y0=BP_XV_22.W;DL_Y1=BP_XV_23.W;DL_Y2=BP_XV_24.W;DL_Y3=C2_Y3.W;LD_Y4_24(W)DL_M0=C2_M0.W;DL_M1=C2_M1.W;DL_M2=C2_M2.W;DL_M3=C2_M3.W;DL_M4=C2_M4.W;DL_M5=C2_M5.W;DL_M6=C2_M6.W;DL_M7=C2_M7.W;DL_M8=C2_M8.W;DL_M9=C2_M9.W;DL_M10=C2_M10.W;DL_M11=C2_M11.W;DL_M12=C2_M12.W;DL_M13=C2_M13.W;DL_M14=C2_M14.W;DL_M15=C2_M15.W;LD_AC(W)}while(0)
#define DRAIN_4L(LDM,F0) do{DL_F0=(F0);LDM(w0);FL_RC=drain_limb_64();if(FL_RC!=0){return FL_RC;}LDM(w1);FL_RC=drain_limb_64();if(FL_RC!=0){return FL_RC;}LDM(w2);FL_RC=drain_limb_64();if(FL_RC!=0){return FL_RC;}LDM(w3);FL_RC=drain_limb_64();if(FL_RC!=0){return FL_RC;}}while(0)
#define LS_Y(K) DL_Y##K=SY_##K;
#define LS_A(K) DL_A##K=SB_A0_##K;
#define LOAD_DL_S64 do{U25(LS_Y)U11(LS_A)DL_C0=SB_CV_0;DL_C1=SB_CV_1;DL_C2=SB_CV_2;}while(0)
#define CC_B(C,B) CUR_B##B##_A0=K4_C##C##_B##B##_A0;CUR_B##B##_A1=K4_C##C##_B##B##_A1;CUR_B##B##_A2=K4_C##C##_B##B##_A2;CUR_B##B##_A3=K4_C##C##_B##B##_A3;CUR_B##B##_A4=K4_C##C##_B##B##_A4;CUR_B##B##_A5=K4_C##C##_B##B##_A5;CUR_B##B##_A6=K4_C##C##_B##B##_A6;CUR_B##B##_A7=K4_C##C##_B##B##_A7;CUR_B##B##_A8=K4_C##C##_B##B##_A8;CUR_B##B##_A9=K4_C##C##_B##B##_A9;CUR_B##B##_A10=K4_C##C##_B##B##_A10;CUR_B##B##_D1=K4_C##C##_B##B##_D1;CUR_B##B##_D2=K4_C##C##_B##B##_D2;CUR_B##B##_D3=K4_C##C##_B##B##_D3;CUR_B##B##_D4=K4_C##C##_B##B##_D4;CUR_B##B##_D5=K4_C##C##_B##B##_D5;CUR_B##B##_D6=K4_C##C##_B##B##_D6;CUR_B##B##_D7=K4_C##C##_B##B##_D7;CUR_B##B##_D8=K4_C##C##_B##B##_D8;CUR_B##B##_D9=K4_C##C##_B##B##_D9;CUR_B##B##_D10=K4_C##C##_B##B##_D10;CUR_B##B##_D11=K4_C##C##_B##B##_D11;
#define COPY_COSET(C,VM) do{CC_B(C,0)CC_B(C,1)CC_B(C,2)CC_B(C,3)CUR_B3_VMASK.v=(VM);}while(0)
#define ZF_X(K) BP_XV_##K.v=VZ;
#define ZF_A(K) BP_A0_##K.v=VZ;
#define ZERO_FAST256 do{U25(ZF_X)U11(ZF_A)BP_CV_0.v=VZ;BP_CV_1.v=VZ;BP_CV_2.v=VZ;BP_VAL.v=VZ;FQ_AGE=0u;}while(0)
#define ZS_X(K) SB_XV_##K=0ULL;
#define ZS_A(K) SB_A0_##K=0ULL;
#define ZERO_SLOW64 do{U25(ZS_X)U11(ZS_A)SB_CV_0=0ULL;SB_CV_1=0ULL;SB_CV_2=0ULL;SB_VAL=0ULL;SQ_AGE=0u;}while(0)
NOINLINE int flush_fast256_v51(void){if(CNT_FLUSH_F>=CAP_FLUSH_F){return CAP_ABORT;}CNT_FLUSH_F++;S15_F0=F0_0_R;s15_sub_f0_256();s15_filter_3coset_fast_256();COPY_COSET(0,VO);DRAIN_4L(LOAD_DL_C0_W,F0_0_R);COPY_COSET(1,VO);DRAIN_4L(LOAD_DL_C1_W,F0_1_R);COPY_COSET(2,K4_C2_B3_VMASK.v);DRAIN_4L(LOAD_DL_C2_W,F0_2_R);ZERO_FAST256;return 0;}NOINLINE int flush_slow64_v51(void){if(CNT_FLUSH_S>=CAP_FLUSH_S){return CAP_ABORT;}CNT_FLUSH_S++;
S15_F0=F0_0_R;s15_sub_f0_64();s15_filter_64();LOAD_DL_S64;COPY_COSET(0,VO);DL_F0=F0_0_R;FL_RC=drain_limb_64();if(FL_RC!=0){return FL_RC;}s15_sub_m3_64();s15_filter_64();LOAD_DL_S64;COPY_COSET(1,VO);DL_F0=F0_1_R;FL_RC=drain_limb_64();if(FL_RC!=0){return FL_RC;}s15_add_p1_64();s15_filter_64();LOAD_DL_S64;COPY_COSET(2,K4_C2_B3_VMASK.v);DL_F0=F0_2_R;FL_RC=drain_limb_64();if(FL_RC!=0){return FL_RC;}ZERO_SLOW64;return 0;}
#define RB(G) (G).w3=(G).w2;(G).w2=(G).w1;(G).w1=(G).w0;(G).w0=0ULL;
#define RB_X(K) RB(BP_XV_##K)
#define RB_A(K) RB(BP_A0_##K)
NOINLINE void roll_bp_limbs(void){U25(RB_X)U11(RB_A)RB(BP_CV_0)RB(BP_CV_1)RB(BP_CV_2)RB(BP_VAL)}
#undef RB_A
#undef RB_X
#undef RB
#define SHL1_IN(G,B) do{(G).w0=((G).w0<<1)|(u64)(B);}while(0)
#define SHL1_U64(G,B) do{(G)=((G)<<1)|(u64)(B);}while(0)
#define PF_X(K) SHL1_IN(BP_XV_##K,(u1)((Xv>>(5u+K##u))&1u));
#define PS_X(K) SHL1_U64(SB_XV_##K,(u1)((Xv>>(5u+K##u))&1u));
#define PUSH_U16(H,W16) do{\
u16 _w=(W16);if(_w!=0u){do{\
u16 _ln=(u16)ctz16(_w);_w=and16(_w,sub16(_w,1u));\
u8 _lo=or8(S1_BI,(u8)(and8((u8)_ln,7u)<<3u)),_hi=or8((u8)((H)<<1u),(u8)((u8)_ln>>3u));\
u16 _d16=or16((u16)_lo,(u16)((u16)_hi<<10u));\
u32 a0s=S1_C9A-((u32)_d16<<3u),e0s=a0s+CV_CUR.ce0;\
u32 Xv=S1_CX0CA1+S0(a0s)-(a0s&S1_NC01)+S1(e0s)+((e0s&S1_C45_ARG)^CV_CUR.cv5);\
u8 _yc=and8(add8((u8)(Xv>>5u),S0_NF0_4),15u);\
if(_yc>=3u){U25(PF_X)\
SHL1_IN(BP_A0_0,(u1)((_ln>>0u)&1u));SHL1_IN(BP_A0_1,(u1)((_ln>>1u)&1u));SHL1_IN(BP_A0_2,(u1)((_ln>>2u)&1u));SHL1_IN(BP_A0_3,(u1)((_ln>>3u)&1u));\
SHL1_IN(BP_A0_4,(u1)(((H)>>0u)&1u));SHL1_IN(BP_A0_5,(u1)(((H)>>1u)&1u));SHL1_IN(BP_A0_6,(u1)(((H)>>2u)&1u));SHL1_IN(BP_A0_7,(u1)(((H)>>3u)&1u));\
SHL1_IN(BP_A0_8,S1_BI0);SHL1_IN(BP_A0_9,S1_BI1);SHL1_IN(BP_A0_10,S1_BI2);\
SHL1_IN(BP_CV_0,BP_SL0);SHL1_IN(BP_CV_1,BP_SL1);SHL1_IN(BP_CV_2,BP_SL2);SHL1_IN(BP_VAL,1u);\
if((BP_VAL.w0>>63u)&1ULL){if((BP_VAL.w3>>63u)&1ULL){S1_RC=flush_fast256_v51();if(S1_RC!=0){return S1_RC;}load_cv_slot(CV_RING3);if(CV_CUR.done){return 0;}}else{roll_bp_limbs();}}\
}else{U25(PS_X)\
SHL1_U64(SB_A0_0,(u1)((_ln>>0u)&1u));SHL1_U64(SB_A0_1,(u1)((_ln>>1u)&1u));SHL1_U64(SB_A0_2,(u1)((_ln>>2u)&1u));SHL1_U64(SB_A0_3,(u1)((_ln>>3u)&1u));\
SHL1_U64(SB_A0_4,(u1)(((H)>>0u)&1u));SHL1_U64(SB_A0_5,(u1)(((H)>>1u)&1u));SHL1_U64(SB_A0_6,(u1)(((H)>>2u)&1u));SHL1_U64(SB_A0_7,(u1)(((H)>>3u)&1u));\
SHL1_U64(SB_A0_8,S1_BI0);SHL1_U64(SB_A0_9,S1_BI1);SHL1_U64(SB_A0_10,S1_BI2);\
SHL1_U64(SB_CV_0,BP_SL0);SHL1_U64(SB_CV_1,BP_SL1);SHL1_U64(SB_CV_2,BP_SL2);SHL1_U64(SB_VAL,1u);\
if((SB_VAL>>63u)&1ULL){S1_RC=flush_slow64_v51();if(S1_RC!=0){return S1_RC;}load_cv_slot(CV_RING3);if(CV_CUR.done){return 0;}}\
}}while(_w!=0u);}}while(0)
#define STORE_CV_BANK(K) do{u1 _m=(u1)(CV_RING3==K##u);\
CV_SLOT_##K.cv0=select32(_m,CV_CUR.cv0,CV_SLOT_##K.cv0);CV_SLOT_##K.cv1=select32(_m,CV_CUR.cv1,CV_SLOT_##K.cv1);CV_SLOT_##K.cv2=select32(_m,CV_CUR.cv2,CV_SLOT_##K.cv2);\
CV_SLOT_##K.cv4=select32(_m,CV_CUR.cv4,CV_SLOT_##K.cv4);CV_SLOT_##K.cv5=select32(_m,CV_CUR.cv5,CV_SLOT_##K.cv5);CV_SLOT_##K.ce0=select32(_m,CV_CUR.ce0,CV_SLOT_##K.ce0);\
CV_SLOT_##K.ch0=select32(_m,CV_CUR.ch0,CV_SLOT_##K.ch0);CV_SLOT_##K.c9=select32(_m,CV_CUR.c9,CV_SLOT_##K.c9);CV_SLOT_##K.cx0=select32(_m,CV_CUR.cx0,CV_SLOT_##K.cx0);\
CV_SLOT_##K.done=select1(_m,0u,CV_SLOT_##K.done);\
CV_B0_##K.b0_lo.w0=select64(_m,CV_B0_CUR.b0_lo.w0,CV_B0_##K.b0_lo.w0);CV_B0_##K.b0_lo.w1=select64(_m,CV_B0_CUR.b0_lo.w1,CV_B0_##K.b0_lo.w1);\
CV_B0_##K.b0_lo.w2=select64(_m,CV_B0_CUR.b0_lo.w2,CV_B0_##K.b0_lo.w2);CV_B0_##K.b0_lo.w3=select64(_m,CV_B0_CUR.b0_lo.w3,CV_B0_##K.b0_lo.w3);\
CV_B0_##K.b0_hi.w0=select64(_m,CV_B0_CUR.b0_hi.w0,CV_B0_##K.b0_hi.w0);CV_B0_##K.b0_hi.w1=select64(_m,CV_B0_CUR.b0_hi.w1,CV_B0_##K.b0_hi.w1);\
CV_B0_##K.b0_hi.w2=select64(_m,CV_B0_CUR.b0_hi.w2,CV_B0_##K.b0_hi.w2);CV_B0_##K.b0_hi.w3=select64(_m,CV_B0_CUR.b0_hi.w3,CV_B0_##K.b0_hi.w3);\
CV_B0_##K.cv3=select32(_m,CV_B0_CUR.cv3,CV_B0_##K.cv3);CV_B0_##K.cv6=select32(_m,CV_B0_CUR.cv6,CV_B0_##K.cv6);CV_B0_##K.cv7=select32(_m,CV_B0_CUR.cv7,CV_B0_##K.cv7);}while(0);
NOINLINE int push_s1_all8(void){U8(STORE_CV_BANK)S1_BI=0u;do{S1_BM0=S1_OUT_0.w0;S1_BM1=S1_OUT_0.w1;S1_BM2=S1_OUT_0.w2;S1_BM3=S1_OUT_0.w3;S1_OUT_0=S1_OUT_1;S1_OUT_1=S1_OUT_2;S1_OUT_2=S1_OUT_3;S1_OUT_3=S1_OUT_4;S1_OUT_4=S1_OUT_5;S1_OUT_5=S1_OUT_6;S1_OUT_6=S1_OUT_7;S1_BI0=(u1)(S1_BI&1u);S1_BI1=(u1)((S1_BI>>1u)&1u);S1_BI2=(u1)((S1_BI>>2u)&1u);PUSH_U16(0u,(u16)S1_BM0);PUSH_U16(1u,(u16)(S1_BM0>>16u));PUSH_U16(2u,(u16)(S1_BM0>>32u));PUSH_U16(3u,(u16)(S1_BM0>>48u));
PUSH_U16(4u,(u16)S1_BM1);PUSH_U16(5u,(u16)(S1_BM1>>16u));PUSH_U16(6u,(u16)(S1_BM1>>32u));PUSH_U16(7u,(u16)(S1_BM1>>48u));PUSH_U16(8u,(u16)S1_BM2);PUSH_U16(9u,(u16)(S1_BM2>>16u));PUSH_U16(10u,(u16)(S1_BM2>>32u));PUSH_U16(11u,(u16)(S1_BM2>>48u));PUSH_U16(12u,(u16)S1_BM3);PUSH_U16(13u,(u16)(S1_BM3>>16u));PUSH_U16(14u,(u16)(S1_BM3>>32u));PUSH_U16(15u,(u16)(S1_BM3>>48u));S1_BI=add8(S1_BI,1u);}while(!(S1_BI==8u));return 0;}NOINLINE int run_r39_v51_online_window(void){
if(((F0_1_R-F0_0_R)!=0x60u)||((F0_1_R-F0_2_R)!=0x20u)||((HI19_0_R^HI19_1_R)!=8u)||!((HI19_0_R>>3u)&1u)){return CAP_ABORT;}CNT_S1_SLW=0u;CNT_FLUSH_F=0u;CNT_FLUSH_S=0u;CNT_S15_U4=0u;CNT_S15_D19=0u;CNT_CLAW=0u;CNT_S2_C02=0u;CNT_S2_C13=0u;CNT_S2_M8=0u;CNT_S2_MID=0u;CNT_S2_SLOW=0u;CNT_S2_STR=0u;CNT_S2_LIMB=0u;CNT_S2Y=0u;CNT_F10_8=0u;CNT_F10_16=0u;CNT_F10_HIT=0u;CNT_G1=0u;CNT_G2=0u;CNT_S2_4C14=0u;CNT_S2_4C15=0u;CNT_S2_2C14=0u;CNT_S2_2C15=0u;ZERO_FAST256;ZERO_SLOW64;CV_RING3=7u;S0_NF0_4=and8(sub8(0u,(u8)(F0_0_R>>5u)),15u);
S0_REM=W_CV_WIN;S0_G16_W14=CORE_G16-S1_W14-0xbd75d068u;S0_G17_W15=CORE_G17-S1_W15;do{S0_REM--;S1_LASTCV=(u1)(S0_REM==0u);if(((BP_VAL.w0|BP_VAL.w1)&1ULL)!=0ULL){FQ_AGE=add8(FQ_AGE,1u);if(FQ_AGE==8u){S0_RC=flush_fast256_v51();if(S0_RC!=0){return S0_RC;}}}if((SB_VAL&1ULL)!=0ULL){SQ_AGE=add8(SQ_AGE,1u);if(SQ_AGE==8u){S0_RC=flush_slow64_v51();if(S0_RC!=0){return S0_RC;}}}CV_RING3=and8(add8(CV_RING3,1u),7u);BP_SL0=(u1)(CV_RING3&1u);BP_SL1=(u1)((CV_RING3>>1u)&1u);BP_SL2=(u1)((CV_RING3>>2u)&1u);
independent_uniform_random256(&C39_CV_IN0);independent_uniform_random256(&C39_CV_IN1);compress39_cv_reg();CV_B0_CUR.b0_lo.w0=C39_CV_IN0.w0;CV_B0_CUR.b0_lo.w1=C39_CV_IN0.w1;CV_B0_CUR.b0_lo.w2=C39_CV_IN0.w2;CV_B0_CUR.b0_lo.w3=C39_CV_IN0.w3;CV_B0_CUR.b0_hi.w0=C39_CV_IN1.w0;CV_B0_CUR.b0_hi.w1=C39_CV_IN1.w1;CV_B0_CUR.b0_hi.w2=C39_CV_IN1.w2;CV_B0_CUR.b0_hi.w3=C39_CV_IN1.w3;CV_CUR.cv0=(u32)C39_CV_OUT.w0;CV_CUR.cv1=(u32)(C39_CV_OUT.w0>>32);CV_CUR.cv2=(u32)C39_CV_OUT.w1;CV_B0_CUR.cv3=(u32)(C39_CV_OUT.w1>>32);
CV_CUR.cv4=(u32)C39_CV_OUT.w2;CV_CUR.cv5=(u32)(C39_CV_OUT.w2>>32);CV_B0_CUR.cv6=(u32)C39_CV_OUT.w3;CV_B0_CUR.cv7=(u32)(C39_CV_OUT.w3>>32);S0_CW0=S0(CV_CUR.cv0)+maj32(CV_CUR.cv0,CV_CUR.cv1,CV_CUR.cv2);CV_CUR.ce0=CV_B0_CUR.cv3-S0_CW0;CV_CUR.ch0=0x8ec8bb6fu-CV_B0_CUR.cv6;CV_CUR.c9=S0_G16_W14+S0_CW0+CV_B0_CUR.cv7+S1(CV_CUR.cv4)+ch32(CV_CUR.cv4,CV_CUR.cv5,CV_B0_CUR.cv6);CV_CUR.cx0=CV_CUR.c9-C_BASE-CV_CUR.ch0;CV_CUR.done=0u;S0_C01=CV_CUR.cv0^CV_CUR.cv1;S0_CA1=CV_CUR.cv0&CV_CUR.cv1;S0_C45=CV_CUR.cv4^CV_CUR.cv5;
S1P_P9=(u1)(((CV_CUR.c9>>9)&(CV_CUR.c9>>10)&(CV_CUR.c9>>11))&1u);S0_A9B=xor8((u8)((CV_CUR.c9>>9)&0xfu),8u);S1P_A9E=(u1)(S0_A9B==15u);S1P_S9S=add8(S0_A9B,(u8)((CV_CUR.ce0>>9)&0xfu));S1P_P18=(u1)(((CV_CUR.c9>>18)&(CV_CUR.c9>>19)&(CV_CUR.c9>>20)&(CV_CUR.c9>>21))&1u);S0_SH=add16((u16)((CV_CUR.c9>>18)&0xfffu),(u16)((CV_CUR.ce0>>18)&0xfffu));S1P_LO7=(u8)(S0_SH&0x7fu);S1P_HI5=(u8)((S0_SH>>7)&0x1fu);S1P_PG=(u1)(S1P_LO7>=126u);S1P_SLW=o1(o1(S1P_P9,S1P_A9E),o1(S1P_P18,S1P_PG));
if(S1P_SLW){if(CNT_S1_SLW>=CAP_S1_SLW){return CAP_ABORT;}CNT_S1_SLW++;}S1P_CV5=CV_CUR.cv5;S1P_C0X1=S0_C01;S1P_C0A1=S0_CA1;S1P_C4X5=S0_C45;S1P_CE0=CV_CUR.ce0;S1P_C9=CV_CUR.c9;S1P_CX0=CV_CUR.cx0;s1_v5_8blk();S1_C9A=CV_CUR.c9-0x7ffc0e07u;S1_NC01=~S0_C01;S1_CX0CA1=CV_CUR.cx0+S0_CA1;S1_C45_ARG=S0_C45;S0_RC=push_s1_all8();if(S0_RC!=0){return S0_RC;}}while(!S1_LASTCV);if(((BP_VAL.w0|BP_VAL.w1)&1ULL)!=0ULL){S0_RC=flush_fast256_v51();if(S0_RC!=0){return S0_RC;}}
if((SB_VAL&1ULL)!=0ULL){S0_RC=flush_slow64_v51();if(S0_RC!=0){return S0_RC;}}return NOT_FOUND;}static void store_u32_be(uint8_t*dst,u32 v){dst[0]=(uint8_t)(v>>24);dst[1]=(uint8_t)(v>>16);dst[2]=(uint8_t)(v>>8);dst[3]=(uint8_t)(v);}static void store_u256_be(uint8_t*dst,u256_t w){store_u32_be(dst+0,(u32)(w.w0));store_u32_be(dst+4,(u32)(w.w0>>32));store_u32_be(dst+8,(u32)(w.w1));store_u32_be(dst+12,(u32)(w.w1>>32));store_u32_be(dst+16,(u32)(w.w2));store_u32_be(dst+20,(u32)(w.w2>>32));
store_u32_be(dst+24,(u32)(w.w3));store_u32_be(dst+28,(u32)(w.w3>>32));}int find_sha256_r39_collision(uint8_t out_m0[128],uint8_t out_m1[128]){startup_init_advice_and_lanes();if(dt_dead()){return NOT_FOUND;}if(!phase_P0a_find_core()){return NOT_FOUND;}if(!phase_P0b_certify(OFF_SCRATCH.p0a.w9_11[0],OFF_SCRATCH.p0a.w9_11[1],OFF_SCRATCH.p0a.w9_11[2])){return NOT_FOUND;}phase_P1_P2_build_k4();if(dt_dead()){return NOT_FOUND;}u256_t win=u256_zero();while(uorder256_lt(win,G_WIN_256)){int rc=run_r39_v51_online_window();
if(rc==FOUND){store_u256_be(out_m0+0,OUTBUF_0);store_u256_be(out_m0+32,OUTBUF_1);store_u256_be(out_m0+64,OUTBUF_2);store_u256_be(out_m0+96,OUTBUF_3);store_u256_be(out_m1+0,OUTBUF_4);store_u256_be(out_m1+32,OUTBUF_5);store_u256_be(out_m1+64,OUTBUF_6);store_u256_be(out_m1+96,OUTBUF_7);return FOUND;}win=add256(win,1u);}return NOT_FOUND;}
```
## 5. Exact Gate-Ledger Operation Matrix (collision-gates-v3, CAP+1 Reject-Attempt Coupling & Exhibited 32-Bit PC/LR Control Circuits (96g/96g/192g))
### 5.1 Per-Site Worst-Case Breakdown (One Super-Window of W_CV = 49,152 Fresh-Coin CVs, Including Rejecting Cap-Abort Attempts)
**Coupled `CAP+1` Bound (`0` `CNT_A0`/`CNT_S15_LANE` Overhead):** All 23 cap checks abort immediately out of `run_r39_v51_online_window()`, so `<=1` rejecting attempt occurs per window:
- S2_a0_push: every 256th `_yc>=3` fast hit triggers `flush_fast256_v51()` and every 64th `_yc<3` slow hit triggers `flush_slow64_v51()`, so `#pushes <= 256*(CAP_FLUSH_F + 1) + 64*(CAP_FLUSH_S + 1) = 3,153,088` strictly!
- S4a_s15_lane: `S15_ANY`/`DL_ANY` masks guarantee every hitting lane has `>=1` set bit in `u4m`, so `#hitting_lanes <= #surviving_(lane, u4) <= CAP_S15_U4 + 1 = 2,138,452` strictly!
Setting every capped site to **`CAP+1`** plus a 1/win 9-frame unwind reserve in `S0a` (`+16` call/neq/eq, `+32` br_if/jr) upper-bounds every path (Window 10000 verified `43/43 OBS<=CHG`).

|Site|Cap/Mult|Gates/Call|Gates/Win|Share|Description|
|-|-:|-:|-:|-:|-|
|S0a_win_prolog|1|14,951|14,951|0.00%|Win prolog/epilog, F0/HI19^8, S0_NF0_4, ZERO_FAST/SLOW, trailing flush guards, 9-frm unwind|
|S0b_cv_outer|49,152|115,599|5,681,922,048|7.89%|49,152 B0 CVs (2x rand256, c39_cv, FQ/SQ_AGE, STORE_CV_BANK 81x sel64+96x sel32+8x sel1, s1+push)|
|S0c_s1_slw_cap|9,888|471|4,657,248|0.01%|CNT_S1_SLW >= 9,887 slow-lane cap check|
|S1_fast_8blk|49,152|57,786|2,840,297,472|3.94%|8-blk F9 bit-slice (79 xor256 + 74 and256 + 0 or256)|
|S1_slow_delta|9,888|20,555|203,247,840|0.28%|Slow-lane excess (41 xor256 + 25 and256)|
|S2_a0_push|3,153,088|2,030|6,400,768,640|8.88%|Partitioned _yc>=3 fast256 / _yc<3 slow64 shift-reg push of 40 words + ctz16 (137g)|
|S3a_flush_fast|9,999|33,898|338,946,102|0.47%|Fast256 flush: s15_sub_f0_256 (24 xor256+23 and256) + 12x drain + <=3x roll + 40x sel64 load_cv_slot|
|S3b_s15_fast256|9,998|1,410,816|14,105,338,368|19.58%|Joint 3-coset C=4 no-borrow k=7 s15_filter_3coset_fast_256 (CAP_FLUSH_F=9,998; 3725 xor256+1117 and256+669 or256)|
|S3d_flush_slow|9,271|26,095|241,926,745|0.34%|Slow64 flush: u64 s15_sub_f0/m3/p1_64 (72 i64_xor+69 i64_and) + 3x drain + 40x sel64 load_cv_slot|
|S3e_s15_slow64|27,810|155,840|4,333,910,400|6.02%|k=8 u64 s15_filter_64 across 3 cosets for _yc<3 borrow lanes (3 x CAP_FLUSH_S=27,810; 2,435 u64 ops)|
|S3c_drain_iter|1,182,408|921|1,088,997,768|1.51%|8-bit drain_limb_64 loop control|
|S4a_s15_lane|2,138,452|296|632,981,792|0.88%|ru4 Phase 1 (299g) prep across surviving lanes|
|S4b_ru4_11chk|2,138,452|1,226|2,621,742,152|3.64%|Inlined ru4_scalar_11chk Phase 1 + ctz16 (137g)|
|S4c_d19_claw_chk|149,385|12,723|1,900,625,355|2.64%|ru4 Phase 2 + load_cv_slot (40x select64 mux+CV_CUR upd) + DF32 claw check|
|S5a_claw_prep|74,925|106,293|7,964,003,025|11.05%|Claw setup + cat4 (incl. cat4==6 mod-8) + CAP_S2_4C14/15/2C14/15 guards + hoisted s2_prefix_4blk|
|S6a_s2_4s_c02|35,409|220,804|7,818,448,836|10.85%|Hoisted 4-blk MID..C14 + 4x finish_s2_4s_1blk u32 C14->C15 exit (468 xor256+180 and256+112 or256)|
|S6b_s2_4s_c13|26,670|245,862|6,557,139,540|9.10%|Hoisted 4-blk MID..C14 + 4x finish_s2_4s_1blk u32 C14->C15 exit (516 xor256+212 and256+128 or256)|
|S6b2_s2_4s_m8|8,491|269,629|2,289,419,839|3.18%|Joint 4-stream mod-8 kernel eval_stage2_4s_mod8_4blk + 4x finish_s2_4s_1blk (560 xor256+228 and256+160 or256)|
|S6c_s2_2s_mid|4,343|318,484|1,383,176,012|1.92%|Residual R0_0&0x78==0x78 2x eval_stage2_2s_fast_half_4blk + 8x finish_s2_2s_1blk (736 xor256+208 and256+152 or256)|
|S6d_s2_2s_slow|1,321|570,920|754,185,320|1.05%|2 calls x hoisted 4-blk SLW (cat4==5: 1672 xor256 + 304 and256 + 184 or256)|
|S6e_s2_4c14|1,956,776|729|1,426,489,704|1.98%|4S active u32 limb @ C14 -> C15 test (CNT_S2_4C14++, E2_CAR m15, E2_H != 0u)|
|S6f_s2_4c15|1,031,976|922|951,481,872|1.32%|4S active u32 limb @ C15 -> C16..C17 finish (CNT_S2_4C15++, E2_CAR m16/m17)|
|S6g_s2_2c14|122,005|793|96,749,965|0.13%|2S active u32 limb @ C14 -> C15 test (CNT_S2_2C14++, E2_CAR m15, E2_H != 0u)|
|S6h_s2_2c15|64,401|922|59,377,722|0.08%|2S active u32 limb @ C15 -> C16..C17 finish (CNT_S2_2C15++, E2_CAR m16/m17)|
|S7a_s2_str|260,228|1,835|477,518,380|0.66%|process_s2_stream_v51 limb dispatch|
|S7b_s2_limb|284,212|883|250,959,196|0.35%|u16 quarter-limb hq dispatch|
|S8_s2y_s3pref|292,616|3,852|1,127,156,832|1.56%|S2S_L8M extract + scalar_reconstruct_y_v5 + f10_ok|
|S9a_f10_8|17,503|16,386|286,804,158|0.40%|Algebraic Stage-3 kp->8 a3 search|
|S9b_f10_16|3,666|31,185|114,324,210|0.16%|Algebraic Stage-3 kp->16 a3 search|
|S10_f10_hit|4,035|5,103|20,590,605|0.03%|2nd-round Maj-Ch=FIB + S3_W8 f8_ok_p4 + f11_tier|
|S11_good_pair|417|175,947|73,369,899|0.10%|test_verified_good_pair + load_cv_b0/OUTBUF (96x sel64+24x sel32) + 2x H39 (ALL8)|
|**TOTAL B_win (H_win=49,986)**|**31 sites**|—|**72,046,571,996**|**100.00%**|**72.047B (+227,377,152 outptr + 2,572,068,345 stk + 3,827 = 74,846,021,320)**|
### 5.1b Exact Per-Site Non-Zero Primitive Counts (Verifiable Row Sums into Section 5.2; 0 Unpriced Ops)

|Site|Mult|Exact Non-Zero Primitive Counts per Execution|
|-|-:|-|
|S0a_win_prolog|1|call_ov=17,i32_sub=5,i32_xor=1,i32_eq=16,i32_neq=22,i32_ucomp=1,i1_and=2,i1_or=3,i1_neq=1,branch_if=44,branch_jr=38,i64_or=1,i64_and=2,i64_neq=2,i8_sub=1,i8_and=1|
|S0b_cv_outer|49,152|call_ov=4,H39=1,rand256=2,i64_sel=81,i32_add=6,i32_sub=6,i32_and=7,i32_xor=14,i32_eq=1,i32_neq=2,i16_add=1,i16_and=2,i16_neq=128,i8_add=12,i8_and=4,i8_xor=1,i8_eq=19,i8_ucomp=1,i1_and=30,i1_or=4,i1_neq=1,branch_if=145,branch_jr=10,i64_or=1,i64_and=2,i64_neq=2,i32_sel=96,i1_sel=8|
|S0c_s1_slw_cap|9,888|i32_ucomp=1,i32_add=1,branch_if=1,branch_jr=1|
|S1_fast_8blk|49,152|xor256=79,and256=74,i8_add=29,i8_sub=1,i8_and=9,i8_xor=8,i1_xor=1,i1_and=83,i1_or=2,branch_if=98,branch_jr=83|
|S1_slow_delta|9,888|xor256=41,and256=25,i1_and=11,branch_if=19,branch_jr=19|
|S2_a0_push|3,153,088|i32_add=4,i32_sub=2,i32_and=2,i32_xor=5,i32_ctz=1,i16_sub=1,i16_and=1,i16_or=1,i16_neq=1,i8_and=2,i8_or=2,i1_and=33,branch_if=3,i8_add=1,i8_ucomp=1,branch_jr=2|
|S3a_flush_fast|9,999|call_ov=17,xor256=24,and256=23,i64_sel=40,i32_add=1,i32_neq=13,i32_ucomp=1,i1_and=32,branch_if=51,branch_jr=51|
|S3b_s15_fast256|9,998|xor256=3725,and256=1117,or256=669|
|S3d_flush_slow|9,271|call_ov=7,i64_xor=72,i64_and=69,i64_sel=40,i32_add=1,i32_neq=4,i32_ucomp=1,i1_and=28,branch_if=38,branch_jr=40|
|S3e_s15_slow64|27,810|i64_xor=1692,i64_and=488,i64_or=255|
|S3c_drain_iter|1,182,408|i8_add=1,i8_eq=1,i1_and=8,branch_if=9|
|S4a_s15_lane|2,138,452|i16_or=1,i8_or=14,i16_neq=1,i1_and=41,branch_if=1|
|S4b_ru4_11chk|2,138,452|i32_add=1,i32_ucomp=1,i32_ctz=1,i16_sub=1,i16_and=1,i16_neq=1,i1_xor=236,i1_and=47,i1_or=22,branch_if=4|
|S4c_d19_claw_chk|149,385|call_ov=1,i64_sel=40,i32_add=6,i32_sub=6,i32_and=6,i32_or=2,i32_xor=9,i32_neq=2,i32_ucomp=1,i16_or=5,i8_or=39,i1_xor=143,i1_and=20,i1_sel=7,branch_if=12,branch_jr=5|
|S5a_claw_prep|74,925|xor256=248,and256=96,or256=4,i64_or=48,i64_neq=16,i32_add=4,i32_sub=12,i32_and=12,i32_or=2,i32_xor=8,i32_eq=1,i32_ucomp=4,i16_add=1,i16_and=2,i8_and=4,i8_eq=6,i8_ucomp=1,i8_sel=1,i1_and=23,i1_or=2,branch_if=53,branch_jr=31|
|S6a_s2_4s_c02|35,409|xor256=468,and256=180,or256=112,i8_eq=2,i1_and=24,branch_if=154,branch_jr=21,call_ov=4,i32_sub=3,i32_and=3,i32_neq=128|
|S6b_s2_4s_c13|26,670|xor256=516,and256=212,or256=128,i8_eq=2,i1_and=26,branch_if=156,branch_jr=24,call_ov=4,i32_sub=3,i32_and=3,i32_neq=128|
|S6b2_s2_4s_m8|8,491|xor256=560,and256=228,or256=160,call_ov=4,i32_sub=3,i32_and=4,i32_neq=128,i32_sel=2,i8_and=1,i8_eq=1,i1_and=24,branch_if=156,branch_jr=24|
|S6c_s2_2s_mid|4,343|call_ov=10,xor256=736,and256=208,or256=152,i32_sub=7,i32_and=9,i32_xor=1,i8_and=2,i8_eq=10,i8_ucomp=2,i8_sel=4,i1_and=64,i1_sel=10,branch_if=202,branch_jr=70,i32_neq=128|
|S6d_s2_2s_slow|1,321|call_ov=2,xor256=1672,and256=304,or256=184,i32_sub=1,i32_and=1,i32_xor=1,i8_add=4,i8_eq=4,i1_and=74,branch_if=90,branch_jr=88|
|S6e_s2_4c14|1,956,776|i32_add=1,i32_and=2,i32_xor=8,i32_neq=1,branch_if=1,branch_jr=1|
|S6f_s2_4c15|1,031,976|i32_add=1,i32_and=3,i32_or=1,i32_xor=17,branch_jr=1|
|S6g_s2_2c14|122,005|i32_add=1,i32_and=2,i32_xor=10,i32_neq=1,branch_if=1,branch_jr=1|
|S6h_s2_2c15|64,401|i32_add=1,i32_and=3,i32_or=1,i32_xor=17,branch_jr=1|
|S7a_s2_str|260,228|call_ov=1,i64_neq=4,i32_ucomp=1,i32_add=1,i32_neq=1,i1_and=3,i1_or=1,i1_sel=7,branch_if=7,branch_jr=1|
|S7b_s2_limb|284,212|i16_neq=4,i32_ucomp=1,i32_add=1,branch_if=5|
|S8_s2y_s3pref|292,616|call_ov=1,i32_add=2,i32_sub=2,i32_and=1,i32_or=2,i32_xor=4,i32_neq=1,i32_ucomp=1,i16_add=2,i16_sub=2,i16_and=6,i16_or=4,i16_neq=1,i8_and=26,i8_or=39,i8_xor=1,i8_eq=24,i8_sel=2,i1_xor=79,i1_and=236,i1_or=9,i1_sel=7,branch_if=7,branch_jr=2|
|S9a_f10_8|17,503|i32_add=11,i32_sub=25,i32_and=70,i32_or=23,i32_xor=52,i32_neq=8,i32_ucomp=1,i8_add=16,i8_sub=2,i8_and=2,i8_xor=1,i8_eq=15,i8_sel=4,i1_and=8,branch_if=32,branch_jr=16|
|S9b_f10_16|3,666|i32_add=19,i32_sub=49,i32_and=134,i32_or=38,i32_xor=100,i32_neq=16,i32_ucomp=1,i8_add=31,i8_sub=2,i8_and=2,i8_xor=1,i8_eq=30,i8_sel=6,i1_and=16,branch_if=63,branch_jr=32|
|S10_f10_hit|4,035|i32_add=4,i32_sub=10,i32_and=8,i32_xor=17,i32_eq=8,i32_neq=1,i32_ucomp=1,i8_and=4,i8_or=2,i8_eq=1,i8_sel=2,branch_if=11,branch_jr=3|
|S11_good_pair|417|call_ov=3,H39=2,xor256=1,i64_or=19,i64_neq=1,i64_sel=96,i32_add=14,i32_sub=76,i32_and=48,i32_xor=68,i32_ucomp=1,i32_neq=1,i32_sel=24,i8_eq=9,i1_and=3,i1_or=8,branch_if=5,branch_jr=4|
### 5.1c Explicit Per-Site Branch, Join & Non-Inlined Call-Overhead Mapping (Exhibited 32-Bit PC/LR Circuits, 96g/96g/192g, in Appendix G.BR)
Online `branch_if` tests 1-bit wires (`32b` PC mux `96g`, G.BR); joins/returns cost `96g`; non-inlined calls (`18` NOINLINE fns, depth `<=10`) cost `192g` + `96g` ret (`288g`), incl. `CAP+1` & 9-frame unwind. Outer 256b & `P0b` use `1,532g`.
|Site|Mult|br_if|br/ret|call|br_if/win|br/ret/win|call/win|Exact Condition / Transfer / Non-Inlined Call Mapping|
|-|-:|-:|-:|-:|-:|-:|-|
|S0a_win_prolog|1|44|38|17|44|38|17|win prolog/epilog call+ret, F0/HI19^8, trailing BP_VAL/SB_VAL guards, 9-frm unwind|
|S0b_cv_outer|49,152|145|10|4|7,127,040|491,520|196,608|s1_v5_8blk + push_s1_all8 + 2x rand256 (4 calls; c39_cv inlined), FQ/SQ_AGE==8, loop/rc|
|S0c_s1_slw_cap|9,888|1|1|0|9,888|9,888|0|CNT_S1_SLW >= 9,887 branch + join|
|S1_fast_8blk|49,152|98|83|0|4,816,896|4,079,616|0|2-trk C6 + 3-trk (c6,e6) + S1_TSC + SLW&&PG + 8x epil (98 br_if / 83 br_jr)|
|S1_slow_delta|9,888|19|19|0|187,872|187,872|0|slow==1 excess branches/joins in s1_v5_8blk (19 br_if / 19 br_jr)|
|S2_a0_push|3,153,088|3|2|0|9,459,264|6,306,176|0|if(_w) do..while(_w), if(_yc>=3) fast/slow split, w0/w3>>63 flush/roll|
|S3a_flush_fast|9,999|51|51|17|509,949|509,949|169,983|flush_fast256_v51 + 1x s15_3coset + 12x drain + <=3x roll_bp (17 calls) + load_cv_slot|
|S3b_s15_fast256|9,998|0|0|0|0|0|0|Branchless s15_filter_3coset_fast_256 (5,511 u256 ops across 3 cosets, 0 branches)|
|S3d_flush_slow|9,271|38|40|7|352,298|370,840|64,897|flush_slow64_v51 + 3x s15_filter_64 + 3x drain_limb_64 (7 calls) + load_cv_slot|
|S3e_s15_slow64|27,810|0|0|0|0|0|0|Branchless u64 s15_filter_64 (1692 i64_xor+488 i64_and+255 i64_or, 0 branches)|
|S3c_drain_iter|1,182,408|9|0|0|10,641,672|0|0|do..while !(DL_I==8u) + 8 (any&1)!=0 checks (0 br_jr)|
|S4a_s15_lane|2,138,452|1|0|0|2,138,452|0|0|while(u4m) exit (inlined in DRAIN_1BIT, 0 call/ret)|
|S4b_ru4_11chk|2,138,452|4|0|0|8,553,808|0|0|if(u4m) do..while(u4m) + CNT_S15_U4 + ru4 o1 + caller o1|
|S4c_d19_claw_chk|149,385|12|5|1|1,792,620|746,925|149,385|handle_true_claw call+ret, ok0/1, CNT_S15_D19, cv_done, load_cv_slot PC (data=40x select64), df32|
|S5a_claw_prep|74,925|53|31|0|3,971,025|2,322,675|0|s2_prefix_4blk, CNT_CLAW, cat4/cat6, CAP_S2_4C14/15 or 2C14/15 guard, 23 S2P ifs, 16x u256_nz|
|S6a_s2_4s_c02|35,409|154|21|4|5,452,986|743,589|141,636|eval_stage2_4s_fast_4blk (inlined) + 4x finish_s2_4s_1blk calls + 128x u32 C14 != 0u|
|S6b_s2_4s_c13|26,670|156|24|4|4,160,520|640,080|106,680|eval_stage2_4s_fast_4blk (inlined) + 4x finish_s2_4s_1blk calls + dl_0 + 128x u32 C14 != 0u|
|S6b2_s2_4s_m8|8,491|156|24|4|1,324,596|203,784|33,964|eval_stage2_4s_mod8_4blk (inlined) + 4x finish_s2_4s_1blk calls + b3 RO/RE + 128x u32 C14 != 0u|
|S6c_s2_2s_mid|4,343|202|70|10|877,286|304,010|43,430|2x eval_stage2_2s_fast_half_4blk + 8x finish_s2_2s_1blk calls + 128x u32 C14 != 0u (CAP=4,342)|
|S6d_s2_2s_slow|1,321|90|88|2|118,890|116,248|2,642|2x eval_stage2_2s_slow_half_4blk calls + EV2S_u14&hoisted ifs|
|S6e_s2_4c14|1,956,776|1|1|0|1,956,776|1,956,776|0|CNT_S2_4C14++ + if(E2_H != 0u) C15 branch&join (CAP=1,956,775)|
|S6f_s2_4c15|1,031,976|0|1|0|0|1,031,976|0|CNT_S2_4C15++ + C16..C17 u32 finish join (CAP=1,031,975)|
|S6g_s2_2c14|122,005|1|1|0|122,005|122,005|0|CNT_S2_2C14++ + if(E2_H != 0u) C15 branch&join (CAP=122,004)|
|S6h_s2_2c15|64,401|0|1|0|0|64,401|0|CNT_S2_2C15++ + C16..C17 u32 finish join (CAP=64,400)|
|S7a_s2_str|260,228|7|1|1|1,821,596|260,228|260,228|process_s2_stream_v51 call+ret, CNT_S2_STR, 4x limb !=0, caller rc/get_cv_done|
|S7b_s2_limb|284,212|5|0|0|1,421,060|0|0|CNT_S2_LIMB + 4x u16 while(hq) exits|
|S8_s2y_s3pref|292,616|7|2|1|2,048,312|585,232|292,616|stage3_check_y call+ret, hq loop, S2S_L8M, CNT_S2Y, f10_ok, b1, rc/done|
|S9a_f10_8|17,503|32|16|0|560,096|280,048|0|CNT_F10_8 + 15 eq8 do..while + 8x (e6^e7)[30]/FIB (16 br_jr)|
|S9b_f10_16|3,666|63|32|0|230,958|117,312|0|CNT_F10_16 + 30 eq8 do..while + 16x (e6^e7)[30]/FIB (32 br_jr)|
|S10_f10_hit|4,035|11|3|0|44,385|12,105|0|CNT_F10_HIT (CAP=4,034) + f8_ok + 8x f11_tier + tr!=0|
|S11_good_pair|417|5|4|3|2,085|1,668|1,251|test_verified_good_pair+2x compress39_ver_reg (3 calls/rets), tr==1, CNT_G1/G2, if(hit), caller rc|
|**Total Online Narrow Control / Window**|31 sites|—|—|—|**69,702,379**|**21,464,961**|**1,463,337**|(69,702,379 + 21,464,961) x 96 + 1,463,337 x 192 = 9,033,025,344 gates/win|
### 5.2 Per-Window Totals W_i(win) & Global Attack Totals (G_WIN = 66,672,750,631,249,480,280)
|Category ID (gate-ledger.json)|Official caps-v7 / v3 Entry|Cap|Per-Win W_i(win)|Global Formula|
|-|---|-:|-:|-|
|owr_xor256|owr.xor256|256|100,846,011|G_WIN x 100,846,011|
|owr_and256|owr.and256|256|37,743,527|G_WIN x 37,743,527|
|owr_or256|owr.or256|256|16,629,690|G_WIN x 16,629,690|
|int64_or|int.or[64]|64|10,745,026|G_WIN x 10,745,026|
|int64_xor|int.xor[64]|64|47,722,032|G_WIN x 47,722,032|
|int64_and|int.and[64]|64|14,309,285|G_WIN x 14,309,285|
|int64_not_equal|int.not_equal[64]|127|2,338,435|G_WIN x 2,338,435|
|int64_select|int.select[64]|192|10,767,544|G_WIN x 10,767,544|
|int32_add|int.add[32]|154|20,859,879|G_WIN x 20,859,879|
|int32_sub|int.subtract[32]|154|9,914,418|G_WIN x 9,914,418|
|int32_and|int.and[32]|32|18,214,318|G_WIN x 18,214,318|
|int32_or|int.or[32]|32|2,672,106|G_WIN x 2,672,106|
|int32_xor|int.xor[32]|32|56,459,936|G_WIN x 56,459,936|
|int32_equal|int.equal[32]|63|156,373|G_WIN x 156,373|
|int32_not_equal|int.not_equal[32]|63|12,987,788|G_WIN x 12,987,788|
|int32_ucomp|int.unsigned_compare[32]|125|3,479,373|G_WIN x 3,479,373|
|int32_scomp|int.signed_compare[32]|127|0|G_WIN x 0|
|int32_ctz|int.ctz[32]|137|5,291,540|G_WIN x 5,291,540|
|int32_select|int.select[32]|96|4,745,582|G_WIN x 4,745,582|
|int16_add|int.add[16]|74|709,309|G_WIN x 709,309|
|int16_sub|int.subtract[16]|74|5,876,772|G_WIN x 5,876,772|
|int16_and|int.and[16]|16|7,295,390|G_WIN x 7,295,390|
|int16_or|int.or[16]|16|7,208,929|G_WIN x 7,208,929|
|int16_not_equal|int.not_equal[16]|31|15,150,912|G_WIN x 15,150,912|
|int16_ctz|int.ctz[16]|58|0|G_WIN x 0|
|int8_add|int.add[8]|34|6,749,706|G_WIN x 6,749,706|
|int8_sub|int.subtract[8]|34|91,491|G_WIN x 91,491|
|int8_and|int.and[8]|8|14,928,524|G_WIN x 14,928,524|
|int8_or|int.or[8]|8|53,490,613|G_WIN x 53,490,613|
|int8_xor|int.xor[8]|8|756,153|G_WIN x 756,153|
|int8_equal|int.equal[8]|15|10,150,306|G_WIN x 10,150,306|
|int8_ucomp|int.unsigned_compare[8]|29|3,285,851|G_WIN x 3,285,851|
|int8_select|int.select[8]|24|777,607|G_WIN x 777,607|
|int1_xor|int.xor[1]|1|549,202,543|G_WIN x 549,202,543|
|int1_and|int.and[1]|1|384,809,138|G_WIN x 384,809,138|
|int1_or|int.or[1]|1|50,387,817|G_WIN x 50,387,817|
|int1_not_equal|int.not_equal[1]|1|49,153|G_WIN x 49,153|
|int1_select|int.select[1]|3|5,352,249|G_WIN x 5,352,249|
|owr_add256|owr.add-mod-2^256|1,274|0|G_WIN = 66,672,750,631,249,480,280|
|owr_uorder256|owr.unsigned-order256|1,021|0|G_WIN + 1 = 66,672,750,631,249,480,281|
|owr_cbranch256|owr.conditional-branch256|1,532|0|G_WIN + 2 = 66,672,750,631,249,480,282|
|owr_rand256|owr.independent-uniform-random256|0|98,304|G_WIN x 98,304 + 9*2^78 (2 draws/CV x 49,152 CVs + 9*2^78 P0b)|
|preproc_det_nonmem_ops|int.signed_divide[64]|50,099|—|65 x 2^36 = 4,466,765,987,840 (`1` attack + `64` G.PRB startups, DETM)|
|preproc_det_mem_ops (+pre_mem_*/dm_*/bss_init_*)|am.store[64, ab=18]|806,381,707|—|558,345,748,480 (`65x2^33`, `G.PRB.3` `w64<=125,727<2^18`); `pre_mem` `167,821,555,353,663` (`load=402,665,658g`, `2x=335,643,110,707,326, 4x=671,286,221,414,652`); `dm` `74,835,510,165,504/56,126,632,624,128/37,417,755,082,752`; `bss` `3,110,064+119,695=3,229,759`|
|preproc_p0b_ctrl_u256|owr.conditional-branch256|1,532|—|6*(9*2^78)+91*(9*2^74) = 1,683*2^74 (register-only P0b)|
|preproc_p0b_u32_ops|int.add[32]|154|—|7*(9*2^78)+185*(9*2^74) = 2,673*2^74 (register-only P0b u32)|
|preproc_advice_disc_nonmem|int.signed_divide[64]|50,099|—|CAP_DISC_NM=2^43=8,796,093,022,208 (exec nm=1,384,534,586,668; G.ADV) d_m own work: dm_* rows (L3026).|
|preproc_advice_disc_mem|am.store[width=64, address_bits=18]|806,381,707|—|4 x CAP_DISC_MM = 17,592,186,044,416 64b limb accesses (`CAP_DISC_MM=2^42=4,398,046,511,104`, exec `mm=688,444,227,894`; `ab=18` map `w64<=125,727<2^18` `G.PRB.3`; lowered in `pre_mem_*`, `d_m` in `dm_mem_*` `N_DM=2^44`).|
|found_output_serial_stores (+found_output_*)|am.store[width=8, address_bits=59]|1,773,193,274,085,330,675,851|—|256 byte stores `p[k]` (`L2583-2608`, `a=((uint64_t)p+k)<2^64 -> w256=a>>5<2^59, w64=a>>3<2^61`, `G.PRB.3`): add64 328, and64 256, var_shift64 512, sel64 1,024, ld/st[64,ab=61] 1,024 ea, and/or/cbr256 256 ea, 144 ctrl (`41,472g`).|
|target_compressions|SHA-256 R=39 numerator N|67,133|49,986|G_WIN x 49,986 + 9*2^75 + 130 + 32,768 x 311,298 (S0b+S11+P0b+64xP0a+G.PRB)|
|wasm_branch_if (direct)|Exhibited 32b PC mux (G.BR, 3 x 32 = 96g)|96|69,702,379|G_WIN x 69,702,379 x 96 (partitioned s15 + hoisted S2 u32 exit)|
|wasm_branch_join_ret (direct)|Exhibited 32b PC/LR mux (G.BR, 3 x 32 = 96g)|96|21,464,961|G_WIN x 21,464,961 x 96 (partitioned s15 + hoisted S2 u32 exit)|
|wasm_call_overhead (direct)|Exhibited 32b PC+LR_f call (G.BR, 96 + 96 = 192g)|192|1,463,337|G_WIN x 1,463,337 x 192 (18 NOINLINE callees)|
|preproc_wasm_ctrl_call_ret (direct)|Exhibited 32b call+ret/PC mux (G.BR, 288g)|288|—|(130 x 2^35 + 2^42 + 22,128,202,612,737 + 27*2^74 + 9*2^78) x 288 = 930,268,418,202,383,138,288,566,560|
|wasm_sret_outptr_mux + am_online_stack_fixed + probe_*|Outptr mux + stack + G.PRB `32,768`-win `cap_tables`|0–198,515|—|G_WIN*227,377,152 + 7,077,996,221,320,620,568,467,510,930 + G_WIN*2,572,068,345 + 744,343,778,361,344 (`probe_win_*` `642,563,834/205,364,492/107,066,276` + `probe_nonmem_int64` `7,461,558,015` + `probe_arith_int128` `4,390,912` in G.PRB)|
- **Evaluated Global Gate Work Bound (collision-gates-v3):** B_total = 5,077,515,278,920,483,474,936,163,361,956 (5.077515e+30 gates), **time_log2 = log2(B_total / 59073) = 86.151754262318** (`memory_log2_bytes = 20`, `preprocessing_log2 = 80.289985417873`, `found_output_serial_stores = 453,937,478,165,844,653,017,856g`).
## 6. Empirical Evidence, 36-Carrier Exact Tail, `Z_w` MP-EB & Unconditional Theorem 4
### 6.1 Sandboxed Deterministic Pure-Python Verification Suite (experiments/manifest.json, <= 5.0 s Each)
All 4 sandbox scripts (`python3 -I`, `<=5.0s`, `<=65,536 B`) declare `{"kind":"full-collision"}` (returning `null` pairs by design; deterministic self-checks in `experiments/manifest.json`):
1. **r39-v51-gate-ledger-and-ram:** Verifies 80-digit `v3` (`B_win=72,046,571,996, stk=2,572,068,345, G_WIN=66,672,750,631,249,480,280, B_preproc=87,313,819,996,353,752,413,806,332,575, B_total=5,077,515,278,920,483,474,936,163,361,956, time_log2=86.151754262318`), `<=1 MiB` (`940,602 / 1,008,814 / 947,753 B`, `ab=18`), `C=4` no-borrow 3-coset + `4S mod-8` + `4x2^19` `C15..C17` truth-table eq (`s2_u32_eq_ok=1`), & 18-fn 320-node CFG (`772,110,144`).
2. **r39-v51-e2e-claw-kernel:** Rebuilds `P1/P2`, checks `ru4`+`k=8`, 256-trial E2E kernel (`CAP_F10_HIT=4,034`, 1-Y `W11` fiber + `64/64 CE18`), and `2,048`-CV drift diagnostic (`z_1s>=-2.326348`).
3. **r39-v51-36carrier-exact-tail:** Replays 8 39-step SFS witnesses + `CORE_351`, `630/630` carrier disjointness, Row 18-38 rational tail + Row 20 `e20`, 7x64 SMC (`<0.004b`), & `s0` bijection.
4. **r39-v51-op-counter-and-live-pairs:** Verifies `16/16` live Std-IV pairs + 240 CVs, Window-10000 `31x43` `obs<=chg` (`72,046,571,996`), & 2,048-win `CE18` `Z_w` MP-EB LCB (`352.108806`, claimed `350.1992259069`, `G1=221,792, G2a=234,607, G2b=40,043`).
### 6.2 Held-Out 2,048-Window Per-CV First-`Y` Full `W_{11}`-Fiber Benchmark (`CE18`-Disjoint, 100,663,296 CVs, 0 / 2,048 Cap Aborts)
- **Exhibited Wired Raised-Cap C Parameter-Search Circuit (`Section 4.2` `#ifdef PRB_RAISED_CAPS` + `Appendix G.PRB`, `32,768` Wins, `64` Starts, `0` Scripts):** No `9000..9063` run existed; all `29` `(P1)..(P4)` panels (`32,309<=32,768` wins: P1 `3,072w`->`192,224`; P2 `12,800w`->`prb_cap_tab62`; P3 `7,221w`->`4,034`; P4 `9,216w` `10000..14095` `0/4,096` aborts -> `PCAP_1=9998,2=2138451,7=4342,17..22=1956775,1031975,122004,64400,9270,8490`, `G_WIN=66,672,750,631,249,480,280`) run via `main()->prb_run_p1_p4_search()` in `probe_cap_and_gwin_bounded_d40.c` (`947,753 B<=1 MiB`).
- **3-Tier 2,048-Win `CE18`-Disjoint Yield & 1-Way MP-EB (`alpha=0.01, ln 200, U_Zw=622.006836, n=2,048`, App A.1 / G.PRB):**
  - **T1 (`OLD3`):** mean=`108.2969` (max=`151<=192`); **T2a (`NEW6a`):** mean=`114.5542` (max=`156`); **T2b (`NEW6b`):** mean=`19.5522` (max=`38`; T2 max=`177<=224`).
  - **`Z_w = 2*G1 + (34817/32768)*G2a + G2b` (`T_i^{CE18} subseteq T_i`):** mean=`357.863329`, sd=`27.775707`, **1-way MP-EB LCB=`352.108806` (claimed `350.1992259069` after `delta=1.909580`, `0` Student-t).**

|Counter (23 Caps)|Win 10000|Mean (2,048w)|Max (4,096w)|Hard Cap|Headroom|
|-|-:|-:|-:|-:|-:|
|CNT_S1_SLW|9,596|9,463.27|9,773|9,887|+1.17% (+5.00s, 0/4k)|
|CNT_FLUSH_F (fast256)|9,982|9,983.08|9,993|9,998|+0.05% (+5.20s, 0/4k)|
|CNT_FLUSH_S (slow64)|9,219|9,215.30|9,254|9,270|+0.17% (+5.04s, 0/4k)|
|CNT_S15_U4|2,129,794|2,131,138.56|2,135,589|2,138,451|+0.13% (+5.00s, 0/4k)|
|CNT_S15_D19|147,232|147,440.49|148,706|149,384|+0.46% (+4.99s, 0/4k)|
|CNT_CLAW|73,453|73,567.74|74,557|74,924|+0.49% (+4.94s, 0/4k)|
|CNT_S2_C02|34,413|34,487.08|35,250|35,408|+0.45% (+4.96s, 0/4k)|
|CNT_S2_C13|25,827|25,867.16|26,550|26,669|+0.45% (+4.97s, 0/4k)|
|CNT_S2_M8 (4S mod-8)|8,084|8,042.56|8,370|8,490|+1.43% (+5.01s, 0/4k)|
|CNT_S2_MID (2S 0x78)|4,017|4,022.22|4,243|4,342|+2.33% (+5.01s, 0/4k)|
|CNT_S2_SLOW|1,112|1,148.72|1,272|1,320|+3.77% (+5.00s, 0/4k)|
|CNT_S2_STR|254,515|255,053.83|258,494|260,227|+0.67% (+4.95s, 0/4k)|
|CNT_S2_LIMB|278,024|278,531.12|282,606|284,211|+0.57% (+4.94s, 0/4k)|
|CNT_S2Y|286,352|286,754.60|291,041|292,615|+0.54% (+4.95s, 0/4k)|
|CNT_F10_8|16,839|16,798.38|17,271|17,502|+1.34% (+4.98s, 0/4k)|
|CNT_F10_16|3,419|3,362.59|3,593|3,665|+2.00% (+5.00s, 0/4k)|
|CNT_F10_HIT|3,535|3,440.22|3,880|4,034|+3.97% (+5.01s, 0/4k)|
|CNT_G1|108|108.30|151|192|+27.15% (+7.05s, 0/4k)|
|CNT_G2|132|134.11|193|224|+16.06% (+7.05s, 0/4k)|
|CNT_S2_4C14 (4S C14)|1,918,357|1,919,080.61|1,947,192|1,956,775|+0.49% (+5.02s, 0/4k)|
|CNT_S2_4C15 (4S C15)|1,010,616|1,011,846.87|1,027,182|1,031,975|+0.47% (+5.03s, 0/4k)|
|CNT_S2_2C14 (2S C14)|112,615|112,801.68|119,000|122,004|+2.52% (+5.07s, 0/4k)|
|CNT_S2_2C15 (2S C15)|59,505|59,433.69|62,667|64,400|+2.77% (+5.13s, 0/4k)|
### 6.3 Exact-Tail Transfer Conditions, Assumptions & Empirical 7-Mode SMC Corroboration (Zero Student-t in Primary)
Double-Claw v5.1 emits live Std-IV 2-blk pairs on the exact `id=351` Steps 4..15 core, `F_8/F_9/F_10/ALL8` predicates, and `D_{B8,b5}` `W_9` law (`100%` `D_{B8,b5}`, `s0` `(W18..22)<->(W3..7)` bijection), matching 190,234 39-step SFS hits within `0.0037b`:
1. **Pointwise Within-CV `CE18` Disjointness (`0` Overlap, `0 H7`):** `phase_P0a_find_core()` fixes `CORE_G16`; `T_i^{CE18}` (`prb_can_both_ce18==0` across emitted `W18`) guarantees at most one candidate per `CV` can satisfy `Step-18..38` tail equations (`0` double-counting, `0 H7`).
2. **Batch/Cap/Order-Independent Cross-CV Domination:** Because `1`-Y `set_cv_done` & `CAP_*` only drop candidates (`T_i^{CE18,stopped} subseteq T_i^{CE18}`), window collision probability satisfies `p_win >= S_LB - C(49152,2)*(0.05*2^{-60})^2 >= S_LB - 2^{-94}`:
|-|-:|-:|-:|-:|-:|-:|-:|
|T1_Mode1_LiveV4 (54 CVs)|33,889|2^{-74.3236}|**2^{-74.3915}**|1.44%|+0.45 / 0.243|2^{-74.3894}|2^{-75.5834}|
|T1_Mode2_V4Engine (64 CVs)|34,166|2^{-74.2751}|**2^{-74.3336}**|1.25%|+0.60 / 0.141|2^{-74.3287}|2^{-75.4511}|
|T1_Mode0_UnifF9 (64 CVs)|34,064|2^{-74.3618}|**2^{-74.4260}**|1.36%|+0.28 / 0.655|2^{-74.4213}|2^{-75.6606}|
|T1_Mode3_P0b351 (64 CVs)|34,167|2^{-74.3252}|**2^{-74.3877}**|1.33%|+0.34 / 0.548|2^{-74.3849}|2^{-75.5720}|
|T2_Mode1_LiveV4 (55 CVs)|18,032|2^{-75.2672}|**2^{-75.3330}**|1.40%|+0.36 / 0.479|2^{-75.3312}|2^{-76.5778}|
|T2_Mode2_V4Engine (64 CVs)|17,941|2^{-75.2807}|**2^{-75.3537}**|1.55%|+0.29 / 0.496|2^{-75.3499}|2^{-76.6308}|
|T2_Mode0_UnifF9 (64 CVs)|17,975|2^{-75.2399}|**2^{-75.3191}**|1.67%|+0.53 / 0.159|2^{-75.3128}|2^{-76.5526}|
### 6.4 Pointwise `CE18`-Automaton Within-CV Disjointness Lemma & Unconditional Theorem 4 (Batch/Cap/Order-Independent Domination)
For one capped Super-Window over $W_{\mathrm{CV}} = 49,152$ fresh i.i.d. (oracle-drawn) uniform 512-bit first blocks $B_0^{(0)}, \dots, B_0^{(49151)}$ (after fixed deterministic preprocessing P0a/P0b/P1/P2):
1. **Pointwise Within-CV `CE18` Disjointness (`0` Overlap, `0 H7`):** Pre-window `phase_P0a_find_core()` fixes `CORE_A4..A7,E8..E11,W12..W15` (`CORE_W16=0xbca1c321`). At `r=18`, pairs `g,g*` on full `CV_i` obey `E18(g*)-E18(g) == W18(g*)-W18(g) =: dW18 (mod 2^32)`. All 36 carriers (§3.1) require `(E18 & 0x80829d01) == 0x00020000` (`CE18`), and 32-step `can_both_ce18(dw)` (`G.PRB`) is `0` iff no `E18` satisfies `CE18` at both `E18` and `E18+dw`. In §4.2, `stage3_check_y` scans its `<=16`-point `W11` loop on the first `f10_ok` `Y` (`set_cv_done` stops `CV_i` on exit; `0/4,096` aborts); greedy `T_i^{CE18} subseteq T_i` on full 256b `CV_i` keeps `g` iff `can_both_ce18(W18(g)-W18(g_prev))==0` for prior `g_prev`, giving `{Y_i=1} supseteq bigsqcup_{g in T_i^{CE18}} Coll_{36}(g)` under H1+H2+H4+H6:
   $$\sum_{i=0}^{49151} \Pr[Y_i = 1] \ge S_{\mathrm{LB}} := 350.1992259069 \cdot \frac{3,701,071,975,710,601,917}{2^{137}} = 7.4393211419e-21.$$
2. **Batch/Cap/Order-Independent Cross-CV Domination (`0` Cross-CV Coupling):** Let `A_i(B_0^{(i)})` be the uncapped set of all good pairs reachable by `CV_i` (ignoring all 23 caps, batching, LIFO order, and `set_cv_done`), and `tilde{E}_i := 1[exists g in A_i(B_0^{(i)}) : compress39(CV_i,M_1)=compress39(CV_i,M_1')]`. Then **`Y_i <= tilde{E}_i` pointwise for all `i`**, and `tilde{E}_0..tilde{E}_{49151}` depend ONLY on i.i.d. `B_0^{(i)}` (`Pr[Y_i=1 & Y_j=1] <= Pr[tilde{E}_i=1 & tilde{E}_j=1] = q^2` for `i<j`). Under H1 (`p_{tail,UB} <= 2^{-60}` conditioned on inclusion/selection) and H4 (`E[|A_0|] <= 0.05`):
   $$q = \Pr[\tilde{E}_0 = 1] \le \mathbb{E}[|A_0|] \cdot p_{\mathrm{tail,UB}} \le 0.05 \cdot 2^{-60} < 2^{-64.3219},$$
   and by degree-2 Bonferroni on `{Y_i=1}` using only `Y_i <= tilde{E}_i` and exact i.i.d. independence of `tilde{E}_i = f(B_0^{(i)})` (zero assumption on the joint law of capped `Y_i`):
   $$p_{\mathrm{win}} = \Pr\!\left[\bigcup_{i=0}^{49151} \{Y_i = 1\}\right] \ge S_{\mathrm{LB}} - \binom{49,152}{2} q^2 \ge S_{\mathrm{LB}} - 2.271873\times 10^{-30} > S_{\mathrm{LB}} - 2^{-94} =: p_{\mathrm{win,LB}} = 7.4393210914e-21$$
   (where $\binom{49,152}{2} q^2 \le 2.271873\times 10^{-30} \ll 2^{-94} = 5.048710\times 10^{-29}$ — $22.2\times$ safety margin!).
3. **Amplification & Fresh-Coin Probability:** Each window resets all 23 counters/queues & draws 49,152 fresh uniform `B_0`, so `G_WIN = 66,672,750,631,249,480,280` (`0x3_9d453173a5d38a58`) windows are i.i.d. `Bernoulli(p_win)` w/ `Lambda = G_WIN*p_{win,LB} >= 0.4960` & `p_{P0b,fail} <= exp(-9*2^{74} p_{T1}) = 7.297236e-4 << 0.001`:
   $$\Pr_{\mathrm{coins}}[\text{success} \mid H_1, H_2, H_4, H_6] \ge (1 - p_{\mathrm{P0b,fail}}) \cdot (1 - e^{-0.4960}) = \mathbf{0.390753 > 0.39}$$
   (and $\ge 1 - e^{-0.4960} - 0.001 = \mathbf{0.390038 > 0.39}$ subtracting $\varepsilon_{\mathrm{prep}} = 0.001$). Single-scalar `alpha=0.01` `Z_w` MP-EB coverage is epistemic support for H4/H6 and is NOT multiplied into coin probability.
## 7. Explicit Heuristics Disclosure, Scope Limitations & Sensitivity Analysis
This submission belongs to the **exploratory** lane. All **five** modeling and statistical premises (`H1, H2, H4, H5, H6`) are explicitly disclosed in `claim.json`:
1. **H1-tail-uniform-transfer (score-critical):** On verified good pairs (`A_i`), 36 disjoint carriers (`630/630` on `CORE_351`) give exact rational tail probs `p_T1=3701071975710601917/2^136`, `p_T2a=128860222978316026944189/2^152`, `p_T2b=T1/2`; every pair in uncapped `A_i(B_0^{(i)})`, conditioned on inclusion/selection, has collision prob `<= 2^{-60}` (*Evidence:* `r39-v51-36carrier-exact-tail`, App A.2/A.3, `devonjonte/bench-hashes#4`).
2. **H2-w9-zero-borrow-transfer (score-critical):** Restricting `W_9 = projA_21a_8b(a) - projB_21a_8b(b)` (`524,288/524,288` `D_{B8,b5}`) adds no negative tail bias (*Evidence:* 7-mode SMC App A.2 + `s0` `(W18..22)<->(W3..7)` bijection in `r39-v51-36carrier-exact-tail` + 240 CVs).
3. **H4-superwindow-yield-stability (score-critical):** Per-CV 1-Y `CE18`-disjoint `Z_w = 2*G1 + (34817/32768)*G2a + G2b` per 49,152-CV window obeys `E[Z_w] >= 350.1992259069` (MP-EB LCB `352.108806` minus `delta=1.909580`, App H.2/G.PRB -> `G_WIN = 66,672,750,631,249,480,280`), and uncapped `E[|A_0|] <= 0.05` (*Evidence:* App A.1, `0/4,096` aborts on `10000..14095`).
4. **H5-advice-construction-cost (supporting):** `ADV_MEM[6]` (`176 B<=512 B`, `90158f...`) + `8 B` W11 hints from `p0_discover_advice_bounded.c` (`G.ADV`: `1,008,814 B<=1 MiB`, `nm<2^{43}, mm/ct<2^{42}`), billed w/ `65` `DETM` startups, `P0b`, ctrl, & wired `G.PRB` `32,768`-win search (`B_preproc=87,313,819,996,353,752,413,806,332,575`, `preprocessing_log2=80.289985417873`).
5. **H6-statistical-lcb-validity (score-critical):** Under faithful App A execution without selection bias and independent-window modeling of `SplitMix64` seeds, 1-way (`alpha=0.01, ln 200`) DF MP-EB LCB (`352.108806`, claimed `350.1992259069` after `delta=1.909580`, App H.2/G.PRB, `n=2,048`, **0 Student-t**) lower-bounds `E[Z_w]`. *Limitations:* `10000..12047` has no organizer nonce (conditional H6 input; `G.PRB` prices `(P1)..(P4)`, `2,048`-CV `SHAKE-256` checks drift only).
### 7.1 Sensitivity Analysis Under collision-gates-v3 (Centered on Primary 86.151754)

|Case|Change vs Primary (86.151754)|time_log2|Delta|vs 128|
|-|---|-:|-:|-:|
|**Double-Claw v5.1 (`d13a7eb8`..`cb7dbbec`)**|Partitioned `C=4` 3-coset `s15`, hoisted S2 `u32` exit, 1-Y+`CE18`, `select64`, 32b PC, `G.PRB` (`ab=18`)|86.151754|+0.000000|-41.848246|
|Advice UB (+2^{80}g)|Add `2^{80}`g (`1.21e24`) to `B_total`|86.151755|+0.000001|-41.848245|
|3-way Bonf MP-EB (`n=2,048`)|3-way Bonf w/ `delta=1.909580` (`345.19`)|86.172185|+0.020431|-41.827815|
|2-tier `T2=T2b` (`G_WIN` exact)|`G2a+G2b` at `p_T2b` (`Z_2` LCB-margin=`343.14`)|86.180633|+0.028879|-41.819367|
|`SHL1_W0` at 64g (`or64`)|40x `SHL1_W0/U64` per `S2_a0_push` at 64g|86.297096|+0.145342|-41.702904|
|Hoeffding `Z_w` (`alpha=0.01`)|Hoeffding LCB - margin (`335.09`)|86.214311|+0.062557|-41.785689|
|16c Student-t LCB on v5.1|16c SMC t-LCBs (`G_WIN=72.347e18`)|86.267636|+0.115882|-41.732364|
|Adversarial -0.25b tail transfer penalty|Shift `p_tail` down `-0.25`b|86.397802|+0.246048|-41.602198|
|Narrow `branch_if` at `1,532g`|`wasm_branch_if = 1,532`|87.362339|+1.210585|-40.637661|
|Adversarial -1.00b tail transfer penalty|Shift `p_tail` down `-1.00`b|87.139295|+0.987541|-40.860705|
|Live `Z_w` mean (`357.8633`)|Held-out `Z_w` mean (`357.863329`)|86.121064|-0.030690|-41.878936|
## 8. Prior Art & Lineage Attribution
1. **Direct Ancestors:** `d13a7eb8` (`86.180410`), `f586c1df` (`86.199204`), `cb7dbbec` (`86.319975`), `91db9b69` (`86.467896`), `04032871` (`86.475593`), and `ef0e26f8` (`86.364074`) on `arXiv:2611.38903v1` Open Problem 1.
2. **Local-Collision Foundation:** Mendel, Nad, Schläffer, *"Improving Local Collisions: New Attacks on Reduced SHA-256"*, ASIACRYPT 2013, LNCS 8270, pp. 262–278 (Table 10).
3. **@mitchuski, @Jbenisek (arXiv:2611.38903), @soispoke, id=351 & Devon Jonte (`devonjonte/bench-hashes#4`, `24019ad72`):** k=4 framework, W[17] decoupling, caps-v7, id=351 core, exact 36c tail, and DF MP-EB.
## Appendix A. Verbatim Empirical Datasets (Lossless lzma-9e + RFC-1924/Python-b85 Archive, Exact 35,656 B)
### A.1 Summary: Held-Out 2,048-Win 1-Y `CE18`-Disjoint Counts (`10000..12047`, `0/2,048` Aborts), 16c SMC & 16 Live Pairs
- **A.1 (`Z_w` LCB=`352.108806`):** `G1=221,792` (`108.2969`, max `151`), `G2a=234,607` (`114.5542`, max `156`), `G2b=40,043` (`19.5522`, max `38`).
- **A.2 (`64`-rep 16c SMC, `190,234` hits):** `Mode0..4` `2^-74.3618..2^-74.2751`, `T2a` `2^-75.1583`, `T2b` `2^-75.3270`; **A.3:** `L00..L15` live pairs.
- **Deterministic Lossless Decoder (`35,656` UTF-8 B, SHA-256 `a9c0987f49e8b384c3c3fcd2c2686e5068286e151896634a91facd493abed746`):**
  `python3 -c 'import base64,hashlib,lzma,pathlib; lines=pathlib.Path("sha256/proof.md").read_text().splitlines()[1083:1185]; raw=lzma.decompress(base64.b85decode("".join(lines))); assert len(raw)==35656 and hashlib.sha256(raw).hexdigest()=="a9c0987f49e8b384c3c3fcd2c2686e5068286e151896634a91facd493abed746"'`
```text
001BW0RR90|NsC0{{Ru;c!omLic4bEaQgUKF*sp+&Hw)*rO@CxaXtgPDgS7z^KtSHwF&J6A=U=lJPizX|NQhq=D^K%_QKE)_D?4x_@g^m5pemuy5a;@;dWT{F7W*>%6i#qh6JVDy
1R*|CCfG3HlREr#q75wr7O|Hu`alk&uPUGEa2u?ZsTS`!O$y<Z8_f+(;!z0rWf6GUQR%TcZ9r<sA^(646|$%SX0|#&M^|`MhY4nPd~@VN2AiO3{u+ev`R2|XOD8aP)*#2dufyN;K
^oYhH;>(rzvWZXnTG3hnt(p5@ghmI{KP5+(qSL+{D}Lsa`+=rn7~95PR8OLTOr~B0g>QE)*iZu5(KW+r1<F`H8-?JoJ>2a?oEeLK*mj*_G4GOkTV-ikq`U(1h%uSAv*Mglc2qout
$%R2GerZqF*uf-r_uF8`LBtbji7bn}%d3<_|(On$hqCI@3_Ptb)R(d*>A<%jMB6TY9(9;o1V`5p}$c^;(XYa>z(C~v!{)miO4j90tol^pFZn)!r5p^wHH#NTPJR*^qhk8_oPqIhk
^fh2BT^y{&Z4!ZmmIeMbQHr-a0?XncyQ-$R(=jpW#ANS8qn#2yE8&uO|EvXq8Tri%LuOe|(X)0a+hIGl0dHP~zUCNaI8_3J3rPQq!l&nVdHKa>X-Z7NvxY}|R>5Pw^;Ar=qBqtOC
BnHT7_wBwaf94CZ(bRh#O1(kOeP8`@_PR)Welri)KDO$Ba+-)#{78oUxXB8MzZ3Hu6ZkLXq~K+++JHf2s-(JF8LNEa((Uu0z%*pR)DTv;06^UF3074~+OH)5g~G>Z)dz@bX8UoYL
5_8Q&ih)`nI1F$nB?dUf3i#QW$Tv96Nk}jMMZ9Bj1Xs3g8qxQVrO{a@S&M<Guk$2+PpW^rOkd_xGBokZZ{)O>D0T)Ca&Ybbag?jG)TP4tF`QQ`YMJmcWn)6#&$&3;LP(*xt?46D;
bl0!sNa33fs-iF7(mn1|Z8WGhqF=WWSfm&fEC9>UX~F1kbi7JDyd3`6(9M%|ZC@vSl4IGjh}LwESX$aASg=cYTo}&TzRc-SHiwX3{Rm$sbI>Cdn*m9+MhH$fISN-?U3ft`*hnjuw
6WZ=Ne|KfnTvV|A=DC_?iJWMU{_eYZulh2h)`fy6jcj+qcPaiACJZaK4fOC3D`j5kVqU;P~ucu<urZ6IE0oi6N%@ogq_W_S*EgsWtu2Gzu;&A1>KHIwz%N#~H?W1aaQtkgFSB0Sa
AQ(NPp{S*+&?@aVBq%he!3DN*H^<%w^berioOm;I~rVX9BJzQ!GmXI5d_Tc<8C-<s7hiAXpOGr=2`Nr%pS@gpkpjK4+GW3K0Nke}NS(c`J3J1x#K^2Mot(s!&QOgD{xu5E*G-sUt
cD5k*a25cP8UW(PMmC3ct(de_ugZ;VxDf3oA{K9hXkW?b;m?OpG_p2kw2=ZY!z=UrDg|80JLFpKhrYWr{u4w#=tU4<9Vb>#&~zbQ^fh!`8x%1z3pL<Y2P5#YBG1aFwE}ei{7q^(H
-g+77Q0%ogi>uc=sQcgULDG_%*dac!m|Y3!%Z)F6z=;|WO3OFA6?T@w>4{<4J#DfUPNC#<C5!TF4)@h)=NU7%*OLLtE#>EP1y%*<smzCInn7%a7}4*s;DQ(u!;-D0D)UjywYB$Y1
E_Lgx*c)%lSwt`yqsk`8aMYoAt^`FVuMI+SuFMghu%oA2@9jo-eKR?^683htEX}&;1QB(DeorWp*p^G0-`S|7dA3sj9qX!ohR5lP~F|vXS3&VeWlbnI{-q<CyEwh9EclH6o$A8TD
^nzVd7)NtWh@6_eNI43qWiyj^)_%<Niu_+C^o=rn_FCs-hrz~J*>cS6s$__@#&c&YGWnvxjjX*BOBtT?-Z+){Al&e<7hx{yt~1#?@Zpvb@CJ^3A*zlK9O0hgNYqlSf3w1;_7o<V#
cu-k*9PEvsJ6iL^eOg)3_X3O^#H0vVb#JMkDEy0(L_CCr`D8i1NWWYo$VPHJ#X0H_kI%tkntNRg+PsC1ocUGghB8V48{<9(02ny=AKKP3snnv~dWhvi>hMrcso(cjq>!?*JKfg8;
YIe*DCpTi<FjxGonYbi7%2C1bf9Rt0#D)naf8U%*VQvjy@qDjqWeLiWE1#)0OjJ+#4-!Rz_%mGIpWkA3mc43+u!%c1Z)RTXn+7ks{w}6J3VRD2M&c`~h#DXxWGqA@kM7@>vsY>DF
|gUK4S`f>Y#dhT0)&!}pKca@CJ{<gK*xm(rQju{+IJj((+$wX&!32a4<-qu0rsqf^P%e6{C%+xN?U|;Ps1kM?^@^%ay&%yiUd*YNqO&UH_DUzt{G_!n-uK(vIQt()NMubW`EddFq
cN7RVDsO`a+miCYD3WLHQYE;Q}(DTi$pY*C;`{VXQ5qZR>p?%+i4kc;DXHtLut{ZSR`sg{sk~B$mAv!KPD8mhUxm?a;)Vv?}f_#9ULTM);%h5$C;=HrJPmmMS?er&yvWg{h*l9^y
{vn=*3>;y!i#>$YusGN=qy%;!=Xngeifeogxq!l8UbScA9g=~1|C(ynju*wUEzrP+Q5=5Y6dBo(pRli__D{v+X7oy!>Kpu9P29NSV#Uy4A?y>cDRJH@vR0&lu?LmQ@Q8qt_I1-<M
i3c97_rM8bIIUd$ub-$Bx0;2)ajqES9VNEzpjs}m^piC7UCwRr<IYMjsliRLmvyI4u!#eb&t07LRZ-C@LE)^1RsYf~cG|^r<BGT2$iT}izy+VGoIB3cdjd@kXsVnH<0)RqZ73~FY
b7uXiqijgD-E^nkmKYBa-VAgsd~IyfA@ToTu!0h0B5aSDLVRxAwtRi+b}bhX2Djz{e_efFz4#!~((N-CTHS|ny0D2!nJJ(=jkMMi`bYBN1269BG#1$4SAS_KpgDUJI#<xzJLg?Xu
!<Np*2tVi#)RDmqjM6190I`q{+WA5+3kbdwKb#6hbX}f%YCERP!)o(1NUc1UAj_<CPCqRWu(%^ED}IiLq>20cOe~)VJ4AkV6v3{oDL(c{y(f_aGN)?BQwepG-Ygcc`nZC>}mDs?&
tvHPU93UjY+OrBp1CJ+QL5DJdbSe5x=~i74<yYXjmrM>eI=(^1f8#PuhQXZ67Z-<hH%5@{Vz3u$&Sg+xkrJFJd`Kz862S4AfO)9e3g@E5Kb#sknq|VP0&FbYX%p1e>p;9LF(&H)|
w@>qV7-Hn6S|72K|XBye4Cy)^g5Q;3^)KZLSG$T<Zl6j2Tw!e7;Qi7&syrny*E#?6<kKC^c^ZVV-%c!`x-?7PK4Qryh|f;WGPL9Ma+z}~m5m#<_-k(Lne4yh9g@W|PG2V_3?_zmR
1MR)6LK3L~m=E?aHul`{$bh!fh5j-Q8DBu0S^hsLiv1h5OW)c{uex`FG#ZG;^E5-}(xZY=^^^k*W#vLQLq7K^CS*pl0X|dvW<>Vz;0tLlKz8C2a<h_VR^yQ(Isj#&w%v%R`J>1S@
urjHl7b9ZgY9sj#zLqeB{Ai!3;2Dq2lL@#~Xiu~w$v_u?)DlJE%tu?pK;ZiqDNvb~+O8JE@xfio2-i)iM<S^l#JC0Gz*%#6fna*jfi>}VdL4RkHtS5*s1C2cLZcyVovqY_CU@Uc@
X1`c^ctkuSvdlndl9VlnC=ZL1qo}gM<T8-<S9o;XrX8BO<47e&*-5t<fRi*Z}|bABNhT7?j%|8$)xd8NS}it+aThcEr9273!@jY3c*8Elt9!L@w=W!F@opdy73&D4_x9a$z9znZ&
OlT!Yl=L<~2;IKkA|50r=2Ei={*J&KWV0Fd5>9sHufegdCflVA@E7$uPdIcv6NSF{e}f&YH+?8g(Ta93j%#!-mUg4&^AXVn}kNIqd2jj~?F8sNI#T(I9ESBJ(ZJUR2r1o1EY+hBu
{+PA<JAJ#=PbDOqxF*BX2H>3~I~S&RS*NH6m^O9^_FsO3n;V{bXO#ok&DhyrGGedY+l<o3%dokENK{{<>{Y8+dEE9k@-R*QIIW{^Ofjfiw0RwvpBqd8VN@*LQL+s3fq3DZ%PM^e(
)rn8a*q)akohELi1AF*5~v4z*TZX?1%Q}Xq298}@-QoRcqvVnVlG0ISqm4yK5!oOC-n9`jD`z*AdnshAEf)F9w3H$+IX7T<vEM%1qzR3#{EsJ+_96`>_QN}zpw35z2h{gF_jA02y
VZTV$-fHegU3_<u3^%y|4zK7r@Y0W3VluohptLi>%#a4=jfz1-c=xs^c*jd3?b8W7a}1u`X8Q-94Ty<)3;Srjd3Pzep%3BR1EiDNBPQX@r?=FF)k5;RG)m%z6f`p<lL7IJ<hVq@E
;J<9jLvcv)cDH2mspn@FSIH68QF8Ye7_z0Q0W0gDGco$6M3siofcE=lia4A9E3TE;I!~CK(<W+FZOMmSCQ{CZMIxe7MA=}Ju)P=B@3@vaI#=y?UIL2o^n`w`R@G__82}%sy)h0Mq
Uk2l&zh(4|R&FM~z-jNKSR2N#!_uZqzCqB~?vqi&p;U?v5S$V17H!l^<ReLuX^BN83_&It>8|OoMsKMAkm?y~8FW-nC5<#<U3;r}bz$fbCk?GVV0ttsKm7SUFwGLwo+R(9JX*>A{
~ON%#4Jy+O(YZ|X5iZ+d}mtxaow`gqV7j?46T8B1pt)q*5;i<+s<;`h$ett~?ewa{6N&5Hu|YcmAY{-*U}=>M5NK<DOonK^rXU7Rva;hlC3PQ@Sd4hBkiV8}=_Dh8~vLe8V4Soz&
mnN>xWI+YG+Rk{ePqD98>jzzb80H6j|{~J%2z%zLkjuh2nufr@U?;w{Lx5%#t*Y@17oI&L~vq?yY-uQ%c2<9hWOkRoFo`C4GwZUi_&&Rp4XgK?IZm(IlTw<x8YOdhmJbpc$Yh&IG
%#Je2$ci2ecMQ-<p}2mMu9_>HtiX@n9}zeCd`nfaZ!givV^Rlbk)in(2FJm{)Z-=#oC*=VzrMCYX%!9EK9o5wi_t)xXUY-c)q2U~fz`f<XjXX*j{E=Fc;j#!Y*IL-d$y6>ufj0xZ
wwo}qAeN^GlwD7mNKEhd$;p!xn_><o1bIQwaON(WUZt^lHY_BpiejKy{?)s`jvQ`-ic*7XZ1llSO8F~M1D~zXUv{LqOZ$hdZ~^NG}aJDIcw1eclRf9!b?AXHX2zUjZyPFsbbu-$$
NzaV~(VzfR>mwn=fk1_>aGM59Sp{DbjCu#6wE6@SctKy~4TseGyAZ3uB}b4;~){`36b|L(5*%5&`?|r$g}heE*bgW`vI<Qb~bD<rK@`2UqgQh+hC(8%e<gC6ez={pjlO5M38W*=B
EBU*D|noNFNrWjY`WWf73WSokc*J&Ur@S;`jEi$fLg*D`t?U1`Udm^1dxJ_#$C>JFYhAC`fDEDH4HXZ2(}{H;Hn@bbZ!quxj_{Z075678ebj|Ho-*!arLU(O1qg{Dr6B>UhU3>-*
)(X#CS2CRI{Y48v|dyx3GO+Ku2QS`Q>5=dS#(Z1MA8nAP8%xe`24z07IaI6NY_!rB$at8lR$uH(t?InW1X&SOxpc(MC@Mp|~=()-nT4t<^4>lYJ!HzlU4w9P<brx<jN9`TQ@+#Xi
Xg8UNn%aW)u2EJa2CX1fRB|WJxq)iSTwl@=za#ssR^z>!xO}l_u};e`#A|BJ`y&f>Q9-WWff<Q#Am^ca5sG;aJ`{Ydm=)A}BLIx9guvh0o`up|y77c`p=7)ZrgUh<_p;mBR~KG>1
~HD(3k^`7?fnyRQ-&zIpKKDEMiW|JSc2s3W@F<PBhUdu`4ylqZSOT(O*?dNvhJ9s*DJ-+6l3<WLuH2>rlDkA7%Ti-X%Za!<7`kx_IAcIZmA;$^79!MSh;L!jdhAD!?5EL%!K3hxO
d?X>J^{2uh(Muvf<e(yOp6vwv@JyP+<(u&_fZzex#39k2`4UN%O8vLHpveM~0U6)+XFQ`VGzmB`(6~J7n;?zu9Hvh}ex+lFBe?@!(c3Ko$6)(dJ?1bNV}38Dt48gQP)-L-+htFtY
rPJLWq6+zqwftH3v%m+0?N@Bm*@a?it=4z>Pdp)W<wZl=rh$@0+HEX}MA5_qdx5(%hC<lowfoC~pmM>VxGqd<^eXE^}$8I>*naH|_pH2DqB$)#3vaDcB7BFn&Rm^am=WizCm4nIO
zsjV<y7X|gY2=0jjih4y_s^zL=sHx{F{XeuMX6DiIv8i;d)Z^#@$If++gW4a>L-f800nW#FqWydB*6|^=R^=l`#9ZdZUU>f}lqvH4YVp|zU4n%9!u{n&0`}|K$MtJw<>Z<^tn*5@
glPl0duYF?y}EE3ZrNyvq1)n7Tm-^>_>QAhIB+PJU-S=WXE+OJ%&M9rJRB6R{Inw!wSyW-f{<h{ptK}53I>7VXNb_!0(XF3MIm3%G0c$oM2=@b)z}HFmols*K#89Cm3V9!SAO3%8
}iv-#)D>lP|NH={QI%qgb;n}G*wze-y0%-fKB9*B%592Tf+!Nb)X0%D6&u$!hN4EO<M&|okwALdqAV2^Zds4I!v;@X=6GoYX55oVdipX^r^cA*w8<lsDUqE(py5qLHd7C{y}DZZS
vSqU|0O0C!${Z<qsV{6NNBgm~&HxC4>K<2IEB&Y`t^0ns4MNLreRCv!$vk{j%_mtHAZ@=l<kTTqYMGs%4yTkACTw{X_P|&u^nCn#pH96@|ZDuka=Dk$QaMlAt5J@gVDZe0XNzYh2
DY0I$8k>4*b06TZ}2cALfRmaEER|9q{Wpv%xOW`NASz~5n)nLr^O^}RT_jHy3UT(I|Sh__atBWfuq(EK#(b3zz{@+lEG?C>{m>)5!YG{S{hl@H;~cNqawbbR}??C4{L1IQ4go(_!
X!`(qHr@WPb1MHSupV&UQU^!~`5wYAaRrJWhf_w|uM#JE@w8$ioe6krXiw`J4h<y^Slq`5*e7Xfp2q*g6E#27s!c;O7$mHO-Olb0PPG7{n(2hyB77Q-3nF(iOa-w~)oEx%q%^1rV
I(xUaeE%rH$QT_^+%z~hoIJt7+pD)SY&GOj=o(u+S=o8jIBjuuS#m?+r}aszSR9R*(Nb^({sQ~tkciQ@jU9zL)c3-PKYM9mLszxt>gkil3nuW5!gG|F@43oYc@yZjoF++RRaJmGY
oPiVDx%LhA=~@;GtI`$)~u{es2^aHBSR{Ez~W^C`^Db7_P!^@J!FE>F|0|z;7DX7`J5|e@Tpep*jH$$ujSQACgo9M<mQD-!voiH()^TJB><xz;)L6?RM~g%J^c8apLap4{e}5b<f
0RXkFET`!cm<&<u~=ziYD$}c4{vT37_zafK%&m$TOoYLnkAm&IQKL4a>wfK`gGaSZrjM{Lu_@e(uj~Evb)wKYdV9?5DtTn*UMweQicca2+2v-g4w*)69ODkc2>c&MDV~IzB#nRCr
cKlVkQ{K*&(`ykDYVcJAhKZ^Irp$Fwxg1WfPwhMC?+bd^){5wp=_(PyMP{JrAg+Jbw$tuW8P!%DVXPRh`~9sO-5k8<R`tpPA&ht6h4i~ecTQwmid6!g<NF#68({}QGD@myh_lnja
!<J91|{$Cw3JZqXck>h%)GnzHEknWQnK-mXqB$0`kKHM=B#k4}rT&HYGHRKMpWB?-{+4e*+I*;PzRJ9fGi!gelcRs8#d`Y^&Y|7Mhww+jnSGSp^znL)6M3pDl4Oxb5ruZNPC_Hr#
$;)s<wk~!Zy@n4lSG?<%F-rcf2#RK-N1cWfupn7%9*4e~Pai<0$wZsKzdkhRjW?UWO$w~+zv|C<XY3PJJ>EW@w&BE9-s+}5*m9k(%9W2o6)#PY`#)akL$%BOPhqt`DFQfs2b^&9y
4>cw5^t^P@00j~1?i$Htt$Uz?=?l2gzQ#%hjmZ;0>a+Qi9Kya{y#)rhonzT`!3wUx8dI&okJzz$xV1JeLSzJS=!p}@u+k1QuRL1=5h6U2lA0k&?VAitt8<<bjYTH$4t<2@e&v5ML
q5jMvS9-EL|XYPjpwY%b|^(rBqMR{M~wrQ|uNXEYXw}|ID~9tuGnK4G;aE2K&FFF(I6~k4+hEA2~36uA6M&%!^KvN+<YDH0x0O*PUTx^`POW5fM^ow0}=*+{NatSL~={w+`Xz4xi
VrQYM%ZNv|TVoRibS*|!O!03chz>I2-yS#Tp8+A084nUQ(A!cAW-eiK!(^{O?J&&-Q4hJGcmWO{5RBV`T;xz@BaNWY^k0l`+#%n$5<!fl7K^y$#$!&Nh+vco>S`j}?6FVc5?cild
{nVbY2hp06c3@ayxvIC0rNMlPnlPmz;VXBbS#F_sRJO&E_y@C$j<|=#r<Zf1IH$aGeU2w<pxat#iMsh(M>z4M9`1ck1$_i{!^a+12uTVp>v%8WC$*X~mGjr`z8aQQo$Jho8qO4tc
P|(q1Aig1+Wf{VFP3#S1DQ-K_-K5|vPwLA&4xRd)BDzd~jq|pwL7f#XD=qm1nmT(Ml!BroZD;1T*Y_6Q7=*ATq@2%1;5$Uyl~oF9`RB*C<Z$#}1&Kp|T>tz0JmQY8TX;d-7*_xA$
w5%88qxU6ZvW=6=&2pkRTF8)Mg%03XVF#x=c3|Q1_u4y+YfG-)YVfc?<KVOQ^x5_eb<mqU3^ppH1u@TwB+`|lEu6Q1LE;!NPiSAxUgu01x~^>i{X<fH~@BAE$C|Sj5kkRQ0Zcum+
C_lL`*P<AY*fx`^mz?ng*xA-fERPwH(ryJ@K}ZibvbzEUi{k?XyvGUG<~S-EE0T{Dg8TXpPCZ{~jKrpDm3{3L-MXLuuAzFss%8Sj`oZ5+7>QWN69YKTwiNnf$xl7;SB9Y+)VD%D(
+EI;Ail`bbWV;T%0W&SDzQa{_pkbArNAW=d(n#X3i;sKRWZ09y~Mz9m6jN#H7>*`o&}RpUW-ec?5r?%$Db9KKB7UT>G&Rn2tGSZ)SXr4jE<ya7P4YZ}EoLQ0C~`nuNVxHMmpa5Or
4kz5YW{u|-4QqK5&BKvE0-KN`;QTkw0COp<k@3q)Yr@yY*B*f>QsjJ;I$n+5z$${2~GLbGjal|N4c_VU}4opIYub4l~`5v$JoO!rIk{`evt$4aQx;9v(k6{7wL^e<!QLe+!@_Yfp
0rVb);t%l{$ASNwvZlBFv636bUjNts?GY(H+26+xT(dHO)tc~IG-*Rl>5=suN))n#-4gM~hZU<#j94)lMQLQ%pBq`@f(fRboxxHR`K0V%!;5NtvXHiYx)I{Cdf6)_MA9#Thh?%_K
6fpe%TAfBQ6H**G*hBes^Cc{<%<~e0Uc&C@=ZP%uI9k<J2|{GirrPjrGaF{<kebUU)%4Q)7S%Wpmo_CcOvDEN?a3C-V-o)&%QUKUY7Dk1nX7ZWvO!r=P61!OT;Bmmb?|CjFE-Wce
F)*`Z}5i+?JpvQIBYgJ-g<}V3RQm@j907nw}igIvT^KD2-#GXQ^n|!mq2&)#n3}xV%X=88baxkK@)~(_SdADVZZIuszxnlSSDA6@Lh)VT_9;RMUmj=#KC5E0WKs+O)lHQpwa~j{R
@F^n~*NB_E4Wmu@e@6E6fkkte#dgwTubo}1y<8z1^@_?s2-@y#146!Ahf5(thOR%n589oT^Y_lYz#_WyG|9l2HCb_b5RMwa=CSSM5~l<yb^+lbVKGN9_<hB1zJvCg>EGUVNAM)AU
&q6m})n?k-VFTw{F>Dvr1U5}%Lh2!$rgPz({5g3=>Pg5e_3u*!HGcCWLmBa&9oO}5N@&vpP8Kj3nCOIJ&yelGcgMQXuReTLgM?KwEp&!p``W?irVJ|MEYp&&MTfZ|50`;Jy1UCC9
_?BSL*Mycm^f`G{yUq+*%n9Yx>7yEqr{KrYC;NtA7-Jn<=h<#`*kl*+E72>4kiUaMilgej`x{s52$;;DE2T1i8MZnu@oQM}+md-8%^0kQbT;02@#O{l{Zp1A7CbLmSV|gC?$>(zd
4ol6*9nKiuDT8_Njk^ghNH0?V^1|ixYVh4Vzmbnzm3B06NBE~%>V^&_c8b#+D5k`l8|$Z77x8lr_+Ob#ipsOK@yF(KM1!x2&o449mVnOXAuryLV49e?z_@=uF=G*K9}Hunvo5@jZ
@VKN3LZefizx72lV4aWZ5w*L+F}JEm2Lxo=H9NVbB{*UiJy$$O{h#lN_c{FQ)aE$)snH^#ac!uC}%{ZGWt_jcDC>eJDv{MJ;0V*__kEJ78B<_o{3LE~fQ{CZ7Ma*!qy<!wEP?k=k
__&>~b>C?p*<VnvX2gHeX3xC{n~x0lvi{c;e{&Q+Q?YIHRS*DX#g1r?w2S6WO^!EkSDmKBHKxYri7i@frStw&(9ODI9NRJ;uV4qEGItZMMF9g1C1PDJzx5Y6fQKPP>-GF#m&4sKH
PY`13MmB6m?wL{m{_)^w;Jzmb1FJ4Z=gN@ug^0y(h-<+r-RhS5zhP!LlRvJU?&p5QK(>O)w+5xvuksLNgU2S1Q{_R*%zqgFM7!?Tii|r3iKThk>Lqmdt53vm76KNUchZ1rIytm6R
7FyS>wLeW)jFse@yKc1XpHxu*66&!{K%FRBE+Qs1cz|9@+C&h$$|YWH@~`pe`yse(<mpQt4JTK0ZC<}wb@MUr1}0j8$pcMi#-j_!kw^ETy%lRTb0J|jKh~rpR-DT~l4YL_>gfTQp
@^Pfe%j6a^rfbgLEX(;`&;r|6{WCj_U@|*^-}_uSl6x}{kd_7DP^=Gnd2rp0-jC{fI>RLc-6~4uz)&WDg?e6wjJ5xT|6rPYym{%#2f}nVCfre=vhs-*;a@C8M&-tmENhGqBUEis;
-ckbgz5oAl)aGJHic`JAA@GVhH%wZ=c@`z~r5`kVQhSb-~QO!RrvEWl#@{(TmjG{eVr!7_l`h-}6%ET)(6EspYch3H2t5mLv)jQjCL{@zz$Ug*Z(N;6dYv*Zi;2BDj((k&}t$WF@
A5(jsT(W>&KQ&$csETPCgY7z8_NUOjGzd|2S@68RaFVpYyEMaDz3ss$zgJ}G9|xy^=@zBk5AJC_SiK)Ef>GOq)mGI)nv9Ut$060h6GA5pzkFMAYP!%N92$q~(i;5>y_b_@y7Y}m&
%Sp+rBmv1JsIFhD4=OHMz&SfA=BEO&EWB45)>NwS`2-b$F;=x?5y#LphmRqO{&Z}NeOFe#H%BxGU7?pYW`vYVbh?oMBd3GPN2eQJ~l0W%P+}Y=hh~?#=Q#Yj7irPXr5;flH$XF)O
XaQ<GxM$ET3+beRM@lfhEsjaS7~om-=^uog7{#;}Its@DoZ*bobjh0!B#5dp49F>d){=se4ZHcS8M0pP(dJNGXZ*K{V22vyj1}o~2?BBH<<79x2#{()N6=(`_UhphZB10fL7`wgD
2Fz3TIXpJa4$(fl_Zj{@$IRyuJ$HK+qw7_!|`={AYMJk1GJg9&My_ryEpUD4WNb_saCYwlN5D?ch8IcfoD*7Ux<ujwWN*n1OjX$XPMqc!L`_d{B|oe(ydqdZm(>3=TA~rA%ICRji
XE)D51lSYiXHDm)x$o%Z>|qiDA1OqupLjBfDXr2)8H~D#Bz-SIF{f<}WFB&BQ5@sUFprzxG|GRyv-#;_4uL%cE%&NHPCuW8^~t2Y#+@zfLueiw=Kp<{T#5DSq?tIa@O0tb*&<)fs
+)Ppo2I7gn64=5YsT7dJ$e857^8qciEWx$V4Y*q%9F#yr1RbXu_chA*C7XCDO3=ex|d&VSv!-9v8qwBerzd<^ph{gJ*+<|=s!sS-FWFn&sgQp{pbb6tcylLu<JT}0G+*~{I03D;o
YNXgaZyQ}@<nLY$Z7GSgs;-|7FI8Y7NBtv%CV;#@82chTSs3-9r$LK)g&D7_U!)5&80$jW#nW_>_B2q`$>Xn4=={HpzE^M<5yJc~#Zeb6)KXvb>3spd^eYPTK>Bz7H^FVp+QP5Wg
i(5qJ2)}0?j31J9Crru6kHy9!XQ1-bts-diy@$YE-l~C5%sn#<Cv$eM_>I_kTRqo*9?)6G|98<SHEW1ns-8+dUF$|6Q=_k3S9nbD(}g7j-b)An8sd{soQnZ&chmkW)#McUc7mepH
Zk65L1l&MgER)1pC*K>$N~-R_yy5PO``q`otFQN3q5eJI)iir7Cm-<W`n*i_%vOj!zlZv^lqELu%C`c9pda%R!y{050g<PNE`|JC#51bxqHPr+Am!@p8?}F1=X_PK#U}06rK~U7p
_e3s<k&4SWbPWP@pPcw1E}!T~;&yVw<W#z(k8h%BTz5g(9R#yi|C^2~dB{A#9a`9SY3V8iW2Mwh2<MEVg1{?x~&Dp4EOqWBqL@kbq53X^^<feI(_%s6oN@1TSZKaLu{N<+QWM{@b
-CyCs6t$tZE{*$xBJI45wjUsr+VA%%TGG%J!DLwhtB03iRX=JmVXpqeKtz0k`+elHkO2+mS-?G(Eem*)fPbBrh3ruV>7A8us!vW;PSD@USv2j;KhF88gCs=4|m{WuZss4pgp{X{3
cvjuj!f!FIDOa~gDMARstQ;X)G^}36tG@-|qRDa=8$0c51+kP-wov2IG8tc!p1__VDCIIwb*K}sF#B8~;(r!%3!c)LZP`yzJ+MfFt#(@K35_ZPC=C9VN2(D)4<Cj;xKhk4s`=($y
UJ!2O)7{Db()cV7<KbrxB?*K)<wZ>T0Iqr&e2=Moj`K*)RufZ1j(mgir(#0)c^J6$C!JvBK6cT-ByC9TV}8RBDuOXz<<lOKl15&@ZT!=(y25<hpafXu&EOdFdU2<v7M4Bt6S?bxn
&CG#b{BR@qPTZ_N>3I|IYZSW7S>^Sz;1#Awo_F@ZxlWy3_X0E-c8P<A{c2ND{;a7(T-lZyExxxwemUBVh_rIoMSUOL^k2i!>wR@_6~S6;s5+z=ZyJok>}%2nXA=7E*PC?Eip6Xq)
HX@!9f)%X~lxIc!eBdnQ$dN!2sTEN@FFc$6Mrbl%%nH#G7&k9tJ4#(*GOXpYr|!E~C`jG1qKz4eI!FOsG|96}YHAf+k|YS|sxbwkn=AoSMp>CRLD!Non;bQ+~iq(=P1p_nd0=E%r
xpG21?}B`~f^qlRRen=j(Io06U%AzZRtZ>A8sJP>z|V*Z)}2shFlCzABLj{of<x?jU4$)AR8Oi7iC(+{(hP*QWks)OuY6YUwxQ{FHywe<Lug|IFc7@~}<Z3PkB^7Y-yV9VqfeDHw
6P`UbYKI^917bfY1P)-!f_WI42^r(Efzx;WWvggPePxgta=D0eHP|~U*!)MNC4Zt5Yd9)26kusY(hDfn3x%MAD#0xl%M&5Noxf;>B^0E%s6_&T)haXk%Rt$+oxH6oPiL0N<!MYCr
wJletxdp&+ifcx1PLGZKuvd~Ls=ZZ$il0NyzuOU-@Zk8p7Z8(gR?Ms7XYx>9@`!I!FmldP`5_qXRD^(=11BTXy%=v7z{@0A%s<MjZ&PIUrD5)W91rpdxYpc|hCec2OI$oF`OLOc8
fm;W7|l6YUl1jQc*sjgOHYW?D^k6lds;ZTZt;M!IM3kxR7f<SKgO~hh@h5Bu+d&w**YQeo7C|*<fzVZ8KGh%i1_#Sbr)jSk`&qs<r0*{(I>M5sm*PJj5!UiO*IOEby&4tUgG#4Cc
Z1UO(TOCC^|nPN#-7<JUs>)*zcrkHBn;cT8J|ikoq(`9iy`X6J-z{;;&pI&=@4qV0Kf30hLY}*Spn7*aV)cE=>h3+f)lbq_JcHo|XQ9efAI+>$8Q9HDo#|-jJEzyLhYn6W6LxA4{
DEb)uQi3U-r^<~*gp&d)(NpQXl`lH`fkI9OihKrO48o4Lx5dEeg?B`1Ub_k8Kg2T+-_TfvRq=GpxY*daZ247K*K1WwPP1`Gp)NsTn{3V5@}N2$w*uMWLKjLs;4iqKVcLL3$W24+i
n*pAzMys_fe^^4Jyx?t2f0c@BcKC6%%_HT9H1IL!1>qYctAXV^pjY-ux><LdFoY%?f{nGAM#k1Zf^^Q+11`8(0)~uVDIn!ydHZ6~w-9nq&G3a~xocu;Pp5gH~|9%8=G!qai%t79E
219=&#(^6D(C+Y(0-Kg$kNYt%iLq<`sKed<=WK|F^!U~s>j7LZgD=2}K^s1zo`bo+PPDaIf7uRSlYV?N!obHLmoKuzoYbC(s4+_Deq7~FXl>9FQwiS~gg3;c+2-j|e(!fJ-6P1pI
znTa!DciQDx&3L;l9ON88ivF2-XoLjrcWvIsbwA({D&O@eMu`y><TK!V~
```
## Appendix G. Defensive Accounting Audit (G.ADV, G.ADV.1, G.BR, G.3, G.DET.M)
### G.ADV Startup Advice Inventory (176 B <= 512 B) & Executed Discovery Program (`p0_discover_advice_bounded.c`, <= 1 MiB)
- `ADV_MEM[6]` (`.data`, `192 B` aligned, `176 B` active: `144 B` MNS13 Table-10 + `32 B` `L2` seed `<=512 B`, SHA-256 `90158f18e3735b443bdcda78f712f28e2745184145071b83da78b0014edcd05f`).
- **Executed 3-Counter Discovery (`p0_discover_advice_bounded.c`, 0 Heap, `nm -u` EMPTY, `ab=18` `G.PRB.3`):** Enforces `CAP_DISC_NM=2^{43}`, `CAP_DISC_MM=2^{42}`, `CAP_DISC_CT=2^{42}`:
  1. **Live Run (`p0_disc_metrics.json`):** `ok=1` (`101.84s`): `nm=1,384,534,586,668<2^{43}, mm=688,370,796,818<2^{42}, ct=530,052,854,992<2^{42}` (`5/5` exits).
  2. **Build (`gcc-13 -ffreestanding -Os -fno-builtin -fno-tree-loop-distribute-patterns -fstack-usage -Wall -Wextra -Werror -c`):** `1,008,814 B<=1 MiB` (`.bss=957,560 B=119,695w`, `adv.elf` `w64<=125,727<2^{18}`).
  3. **Billed Caps (`ab=18`):** `preproc_advice_disc_nonmem=2^{43}*50,099=440,675,464,319,598,592g`; `preproc_advice_disc_mem=4*2^{42}*806,381,707g` (`17,592,186,044,416` stores).
```c
/* ============================================================================
 * p0_discover_advice_bounded.c -- Exhibited Freestanding Advice & Filter Discovery (D4+D3+D1+D2)
 *  - Stage D4: Exhaustive k=4..11 subset x 3 MAJ-pivot + Paar+LNS synthesis of 2,434g s15_filter_256
 *    (piv=0, msk=0x57d, XOR=1692, AND=487, OR=255) and ru4_scalar_11chk_v51 (P1=299g).
 *  - Stages D3+D1+D2: Zero-hint W11 cube, algebraic Table-10 (from 92 B DX + 16 B dS1[10..13]),
 *    and decoupled A/E-side L2 seed derivation writing ALL 44/44 words (176 B) of ADV_MEM[6].
 *  - Program-enforced 3-counter primitive meter dm_t={nm,mm,ct}: EVERY loop iteration in EVERY
 *    sp-taking function executes d_m() in-body (0 hoisted loops, 0 modulo throttling, 0 heap/LIFO).
 *  - Build: gcc -ffreestanding -Os -fno-builtin -fno-tree-loop-distribute-patterns \
 *               -fstack-usage -Wall -Wextra -Werror -c p0_discover_advice_bounded.c
 * ============================================================================ */
#include <stdint.h>
typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;
#ifndef CAP_DISC_NM
#define CAP_DISC_NM 8796093022208ULL
#endif
#ifndef CAP_DISC_MM
#define CAP_DISC_MM 4398046511104ULL
#endif
#ifndef CAP_DISC_CT
#define CAP_DISC_CT 4398046511104ULL
#endif
typedef struct{u64 nm,mm,ct,trips;}dm_t;
static inline int d_m(dm_t *s,u64 a,u64 b,u64 c){s->trips+=1ULL; /* G.ADV.M: the meter own work is charged in the dm_* rows at N_DM = 2^44 calls (every DM/DMU call passes c >= 4, so calls <= 2^40+1 < 2^44): 4 add[64] + 3 subtract[64] + 3 unsigned_compare[64] + 2 or[1] + 3 conditional-branch256 + 4 loads and 4 stores of nm/mm/ct/trips ([64, ab=15], lowered in pre_mem_*) per call */
#ifdef D_EXT_HOOK
D_EXT_HOOK();
#endif
if(a>CAP_DISC_NM-s->nm||b>CAP_DISC_MM-s->mm||c>CAP_DISC_CT-s->ct){s->nm=CAP_DISC_NM;s->mm=CAP_DISC_MM;s->ct=CAP_DISC_CT;return 0;}s->nm+=a;s->mm+=b;s->ct+=c;return 1;}
#define F(i,n) for(u32 i=0u;i<(n);i++)
#define B(x,k) (((x)>>(k))&1u)
#define DM(s,a,b,c) do{if(!d_m((s),(u64)(a),(u64)(b),(u64)(c)))return 0;}while(0)
#define DMU(s,a,b,c) do{if(!d_m((s),(u64)(a),(u64)(b),(u64)(c)))return 0u;}while(0)
#define CKM(s) if((s)->nm>=CAP_DISC_NM||(s)->mm>=CAP_DISC_MM||(s)->ct>=CAP_DISC_CT)return 0
#define FE(f,id,s) F(_w,LF_W){if(!d_m((s),24ULL,10ULL,8ULL))return 0;for(u64 _v=(f).w[_w];_v;_v&=(_v-1ULL)){DM((s),24ULL,10ULL,8ULL);u32 id=(_w<<6u)+d_ctz64(_v);
#define FEE }}
#define LF_W 10u
#define S15_MAXA 600u
#define S15_MAXR 1408u
#define S15_HT 65536u
#define S15_HM (S15_HT-1u)
#define S15_NB 32u
static const u32 D_K39[18]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u};
/* Published MNS13 Table-10 sparse differential (W8..W12), signed state DX[23], dS1[10..13], Steps 10-11 A-anchor */
static const u32 D_DELTA16[16]={0u,0u,0u,0u,0u,0u,0u,0u,0x40000000u,0xf7801000u,0xc0000000u,0x0601dcd4u,0xffefe800u,0u,0u,0u};
static const u32 D_T10_DX[23]={0x087a0ee0u,0x04c00000u,0xd6b97c05u,0x3ffc0020u,0x0ff9ff20u,0xfcff0000u,0x088a1120u,0x2949840bu,0x40040020u,0x10060120u,0x05010000u,0xf8780fe0u,0xa0dfb11au,0xb8080100u,0x3c3e0000u,0xd9c368f8u,0x807d6401u,0x18b81020u,0xa121feeau,0x48080100u,0x44c20000u,0x2a3c9b08u,0x80829c01u};
static const u32 D_T10_DS1[4]={0x5b1eaa6cu,0x1ad6a0e0u,0xdfe78f9eu,0xa95fcee6u};
static const u32 D_L2_A[2]={0x24b92002u,0xca0accd2u};
static inline u32 d_rr(u32 x,u32 n){return (x>>n)|(x<<(32u-n));}
static inline u32 d_S0(u32 x){return d_rr(x,2u)^d_rr(x,13u)^d_rr(x,22u);}
static inline u32 d_S1(u32 x){return d_rr(x,6u)^d_rr(x,11u)^d_rr(x,25u);}
static inline u32 d_s0(u32 x){return d_rr(x,7u)^d_rr(x,18u)^(x>>3u);}
static inline u32 d_s1(u32 x){return d_rr(x,17u)^d_rr(x,19u)^(x>>10u);}
static inline u32 d_S(u32 x,int q){return q?d_S1(x):d_S0(x);}
static inline u32 d_ch(u32 x,u32 y,u32 z){return (x&y)^((~x)&z);}
static inline u32 d_maj(u32 x,u32 y,u32 z){return (x&y)^(x&z)^(y&z);}
static inline u32 d_dch(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz){return d_ch(x+dx,y+dy,z+dz)-d_ch(x,y,z);}
static inline u32 d_dmaj(u32 x,u32 dx,u32 y,u32 dy,u32 z,u32 dz){return d_maj(x+dx,y+dy,z+dz)-d_maj(x,y,z);}
static inline u32 d_pa(u32 ev,u32 ap,u32 a1,u32 a2,u32 a3){return ev-(ap-d_S0(a1)-d_maj(a1,a2,a3));}
static inline u32 d_par(u32 x){x^=x>>16u;x^=x>>8u;x^=x>>4u;return (0x6996u>>(x&15u))&1u;}
static inline u32 d_msb(u32 x){u32 r=0u;if(x>>16u){x>>=16u;r+=16u;}if(x>>8u){x>>=8u;r+=8u;}if(x>>4u){x>>=4u;r+=4u;}if(x>>2u){x>>=2u;r+=2u;}return r+(x>>1u);}
static inline u32 d_ctz(u32 x){return d_msb(x&(0u-x));}
static inline u32 d_pop(u32 x){x-=((x>>1u)&0x55555555u);x=(x&0x33333333u)+((x>>2u)&0x33333333u);x=(x+(x>>4u))&0x0f0f0f0fu;x+=x>>8u;return (x+(x>>16u))&0x3fu;}
static inline u32 d_pop64(u64 x){return d_pop((u32)x)+d_pop((u32)(x>>32u));}
static inline u32 d_ctz64(u64 x){u64 l=x&(0ULL-x);return (l>>32u)?(32u+d_msb((u32)(l>>32u))):d_msb((u32)l);}
static inline u64 d_sm64(u64 *st){u64 z=(*st+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30u))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27u))*0x94d049bb133111ebULL;return z^(z>>31u);}
static inline int d_chk(u32 x,u32 dx,u32 xx,u32 ds,int q){u32 p=x+dx;return (x^p)==xx&&(d_S(p,q)-d_S(x,q))==ds;}
static inline u32 d_sm(u32 x,u32 sm){u32 v=0u,k=0u;F(b,32u)if(B(x,b)){v=B(sm,k)?(v-(1u<<b)):(v+(1u<<b));k++;}return v;}
static inline int d_is_sm(u32 xs,u32 ds){u32 u=xs-ds;return ((u&1u)==0u)&&((((u>>1u)&~xs)&0x7fffffffu)==0u);}
static inline int d_f11(u32 w,u32 dw){u32 d=d_s0(w+dw)-d_s0(w);if(d==0x2000be60u||d==0xe000be60u)return 1;return (d==0x2000bde0u||d==0xe000bde0u||d==0x20013e60u||d==0xe0013e60u||d==0x20013de0u||d==0xe0013de0u)?2:0;}
/* Fixed depth-indexed iterative cursors (ZERO LIFO stack; depth strictly in 0..32) */
typedef struct{u8 pos[16],trit[16],k;int st;}mdiff_cur_t;
typedef struct{u32 val[33];u8 ch[32],br[33];int st;}chz_cur_t;
typedef struct{u64 w[LF_W];u8 c;}lf_t;
typedef struct{u32 bm[32],bk,bu;lf_t br[32],bv[30],ck[12];u8 nc;}sym_t;
enum{LNS_W=8u,LNS_MAXN=2560u,LNS_VHT=8192u,LNS_PHT=1024u,LNS_MAXM=320u};
typedef struct{u16 a[LNS_MAXN],b[LNS_MAXN],ord[LNS_MAXN],lmap[640];u8 al[LNS_MAXN],ist[LNS_MAXN];u64 vc[LNS_MAXN][LNS_W],osig[LNS_MAXN],vsig[LNS_MAXN];u16 topo[LNS_MAXN],stk[LNS_MAXN],c_hd[LNS_MAXN],c_to[LNS_MAXN*2u],c_nx[LNS_MAXN*2u];u16 rep[LNS_MAXM][64],loc_id[960],loc_a[960],loc_b[960],S_arr[LNS_MAXM],bkt_h[513],bkt_s[513],bkt_n[LNS_MAXN],vht[LNS_VHT],pht[LNS_PHT],popc[LNS_MAXN],vhsh[LNS_MAXN],gid[LNS_MAXN];u8 inR[LNS_MAXN],inD[LNS_MAXN],ind[LNS_MAXN],rln[LNS_MAXM],pdone[LNS_MAXM];}s15_lns_t;
typedef struct{lf_t aa[S15_MAXA],ab[S15_MAXA],bc[32][11],ru_u[2][32];sym_t sb,st;u64 evw[640];u16 hc[S15_HT],ho[16384],ties[4096];u32 hk[S15_HT],brow[32],eqm[13];u8 act[S15_MAXA],eqc[13];union{struct{u64 cv[352][S15_NB];u16 rdat[S15_MAXR][32];u8 rlen[S15_MAXR];u16 vhd[3584],vtl[3584],erow[24576],enxt[24576],hcnt[16384];};s15_lns_t lns;};u32 na,bv,mm,out_s15_piv,out_s15_msk,out_s15_xor,out_s15_and,out_s15_or,out_ru4_p1,out_ru4_tot;u16 p_nx[1208];}s15_t;
/* All addressed memory resides in static DISC_MEM (< 1 MiB = 2^15 u256 words, ab=15). */
typedef struct{u32 dA[19],xA[19],dE[19],xE[19],dS0[19],dS1[19],dCh[19],dMaj[19];u32 rpm[32],req_m[64],rows[32],vecs[20],e8_pm[32],a_pm[3][32],e_pm[3][32],eq12_m[64];u8 rpr[32],rph[32],req_r[64],e8_pr[32],e8_ph[32],a_pr[3][32],e_pr[3][32],a_ph[3][32],e_ph[3][32],eq12_r[64];u32 e10_l[16],e9_l[256],e13_l[16],e11_l[64],e12_l[64],a13_l[64],e17_l[256];u32 d19_l[128],d013_l[512],d014_l[64],d015_l[128],d016_l[16],d17_l[128];u32 ea_e9[2048],ea_ds9[2048],ea_e10[2048],ea_e11[2048],ea_e12[2048];u32 hi_v[64],hi_c[64],ws[3][64],as[3][64],es[3][64],A[18],E[18];u32 k4_k[256],k4_c[256];}d12_t;
typedef struct{union{s15_t s15;d12_t d12;}u;u32 out_s15_piv,out_s15_msk,out_s15_xor,out_s15_and,out_s15_or,out_ru4_p1,out_ru4_tot;u32 out_tab10[36],out_l2[8],out_w11_base,out_w11_mask,out_w11_sub;u64 out_adv[6][4];dm_t out_dm;}disc_mem_t;
static disc_mem_t DISC_MEM;
_Static_assert(sizeof(disc_mem_t)<=32768u*32u,"DISC_MEM <= 2^15 u256 words (ab=15)");
static int d_can_s(u32 d,u32 mask,dm_t *sp){
 DM(sp,40,12,16);u8 brs=1u;
 F(b,32u){DM(sp,48,10,20);u32 db=B(d,b),mb=B(mask,b);u8 nb=0u;
  F(br,2u){DM(sp,12,4,6);if(B(brs,br)){if(!mb){if(br==db)nb|=(u8)(1u<<br);}else{for(int v=-1;v<=1;v++){DM(sp,8,2,4);int df=v-(int)br;if((u32)(df&1)==db)nb|=(u8)(1u<<(df<0));}}}}
  brs=nb;if(!brs)return 0;}
 return 1;}
static int d_next_md(u32 mask,mdiff_cur_t *c,u32 *vo,dm_t *sp){
 DM(sp,48,16,16);
 if(!c->st){c->st=1;c->k=0u;F(b,32u){DM(sp,28,12,10);if(B(mask,b)&&c->k<16u){c->pos[c->k]=(u8)b;c->trit[c->k++]=0u;}}}
 else{u32 i=0u;while(i<c->k&&c->trit[i]==2u){DM(sp,24,12,10);c->trit[i]=0u;i++;}if(i==c->k)return 0;c->trit[i]++;}
 u32 v=0u;F(i,c->k){DM(sp,28,12,10);if(c->trit[i]==1u)v+=(1u<<c->pos[i]);else if(c->trit[i]==2u)v-=(1u<<c->pos[i]);}*vo=v;return 1;}
static int d_rref_eq(u32 n,const u32 *rm,const u8 *rr,u32 pm[32],u8 pr[32],u8 ph[32],dm_t *sp){
 DM(sp,32,12,12);F(b,32u){DM(sp,24,12,8);pm[b]=0u;pr[b]=ph[b]=0u;}
 F(i,n){DM(sp,32,14,12);u32 mv=rm[i];u8 rv=rr[i];while(mv){DM(sp,36,14,12);u32 hi=d_msb(mv);if(ph[hi]){mv^=pm[hi];rv^=pr[hi];}else{pm[hi]=mv;pr[hi]=rv;ph[hi]=1u;break;}}if(!mv&&rv)return 0;}
 return 1;}
static u32 d_base_eqs(d12_t *m,u32 dx,u32 xx,int q,u32 dl,u32 om[64],u8 or_[64],dm_t *sp){
 DMU(sp,64,16,24);u32 n=0u,c=xx^dx,cy=d_S(xx,q)^dl;
 F(b,31u){DMU(sp,28,12,10);if(B(dx,b)!=B(c,b)){om[n]=(1u<<b);or_[n++]=(u8)B(c,b+1u);}}
 F(b,32u){DMU(sp,20,10,8);m->rows[b]=0u;}
 F(j,32u){DMU(sp,48,16,12);u32 v=d_S(1u<<j,q);F(b,32u){DMU(sp,24,12,8);if(B(v,b))m->rows[b]|=(1u<<j);}}
 F(b,31u){DMU(sp,28,12,10);if(B(dl,b)!=B(cy,b)){om[n]=m->rows[b];or_[n++]=(u8)B(cy,b+1u);}}
 return n;}
static int d_rref(d12_t *m,u32 dx,u32 xx,int q,u32 dl,u32 pm[32],u8 pr[32],u8 ph[32],dm_t *sp){
 u32 n=d_base_eqs(m,dx,xx,q,dl,m->req_m,m->req_r,sp);return d_rref_eq(n,m->req_m,m->req_r,pm,pr,ph,sp);}
static u32 d_basis(u32 pm[32],u8 pr[32],const u8 ph[32],u32 *bo,u32 vecs[20],dm_t *sp){
 DMU(sp,64,20,24);
 F(hi,32u){DMU(sp,24,10,8);if(ph[hi])F(h2,32u){DMU(sp,32,16,12);if(h2!=hi&&ph[h2]&&B(pm[h2],hi)){pm[h2]^=pm[hi];pr[h2]^=pr[hi];}}}
 u32 base=0u,nf=0u;F(hi,32u){DMU(sp,24,12,10);if(ph[hi]&&pr[hi])base|=(1u<<hi);}
 F(fb,32u){DMU(sp,24,10,10);if(!ph[fb]){u32 v=(1u<<fb);F(hi,32u){DMU(sp,28,12,10);if(ph[hi]&&B(pm[hi],fb))v|=(1u<<hi);}if(nf<20u)vecs[nf++]=v;}}
 *bo=base;return nf;}
static u32 d_enum_pm(u32 pm[32],u8 pr[32],const u8 ph[32],u32 vecs[20],u32 out[],u32 mx,dm_t *sp){
 u32 base=0u,nf=d_basis(pm,pr,ph,&base,vecs,sp),cnt=1u;out[0]=base;
 F(k,nf){DMU(sp,24,12,10);if(cnt*2u>mx)return 0u;F(i,cnt){DMU(sp,28,16,10);out[cnt+i]=out[i]^vecs[k];}cnt<<=1;}
 return cnt;}
static u32 d_enum(d12_t *m,u32 dx,u32 xx,int q,u32 dl,u32 out[],u32 mx,dm_t *sp){
 DMU(sp,32,16,16);if(!d_rref(m,dx,xx,q,dl,m->rpm,m->rpr,m->rph,sp))return 0u;
 u32 cnt=d_enum_pm(m->rpm,m->rpr,m->rph,m->vecs,out,mx,sp),n=0u;
 F(i,cnt){DMU(sp,48,14,16);if(d_chk(out[i],dx,xx,dl,q))out[n++]=out[i];}
 return n;}
static int d_next_sig(d12_t *m,u32 d,u32 x,int q,u32 *io,u32 *do_,dm_t *sp){
 DM(sp,48,14,16);if(!d_is_sm(x,d))return 0;u32 xs=d_S(x,q),k=d_pop(xs);if(k>19u)return 0;u32 lim=1u<<k;
 while(*io<lim){DM(sp,384,18,80);u32 ds=d_sm(xs,(*io)++);if(d_rref(m,d,x,q,ds,m->rpm,m->rpr,m->rph,sp)){*do_=ds;return 1;}}
 return 0;}
static u32 d_ch_x(d12_t *m,u32 dx,u32 xx,u32 dl,u32 y,u32 dy,u32 z,u32 dz,u32 tgt,u32 out[],u32 mx,dm_t *sp){
 DMU(sp,48,16,20);if(!d_rref(m,dx,xx,1,dl,m->rpm,m->rpr,m->rph,sp))return 0u;
 u32 yp=y+dy,zp=z+dz,val[33],n=0u;u8 ch[32],br[33];F(i,32u){DMU(sp,20,10,8);ch[i]=0u;}val[0]=0u;br[0]=0u;int b=0;
 while(b>=0&&n<mx){DMU(sp,96,24,24);if(b==32){if(d_chk(val[32],dx,xx,dl,1)&&d_dch(val[32],dx,y,dy,z,dz)==tgt)out[n++]=val[32];b--;continue;}if(ch[b]>=2u){ch[b]=0u;b--;continue;}u32 u=(u32)b,xb=ch[b]++,nv=val[b]|(xb<<u);if(m->rph[b]&&d_par(nv&m->rpm[b])!=m->rpr[b])continue;int df=(int)B((xb^B(xx,u))?yp:zp,u)-(int)B(xb?y:z,u)-(int)br[b];if((u32)(df&1)!=B(tgt,u))continue;val[b+1]=nv;br[b+1]=(u8)(df<0);if(b+1<32)ch[b+1]=0u;b++;}
 return n;}
static int d_next_ch_z(const d12_t *m,u32 dz,u32 xz,u32 dl,u32 x,u32 dx,u32 y,u32 dy,u32 tgt,chz_cur_t *c,u32 *zo,dm_t *sp){
 DM(sp,48,16,16);u32 xp=x+dx,yp=y+dy;int b;if(!c->st){c->st=1;c->val[0]=0u;c->br[0]=0u;F(i,32u){DM(sp,20,10,8);c->ch[i]=0u;}b=0;}else b=31;
 while(b>=0){DM(sp,96,24,24);if(b==32){if(d_chk(c->val[32],dz,xz,dl,1)&&d_dch(x,dx,y,dy,c->val[32],dz)==tgt){*zo=c->val[32];return 1;}b--;continue;}if(c->ch[b]>=2u){c->ch[b]=0u;b--;continue;}u32 u=(u32)b,zb=c->ch[b]++,nv=c->val[b]|(zb<<u);if(m->e8_ph[b]&&d_par(nv&m->e8_pm[b])!=m->e8_pr[b])continue;int df=(int)(B(xp,u)?B(yp,u):(zb^B(xz,u)))-(int)(B(x,u)?B(y,u):zb)-(int)c->br[b];if((u32)(df&1)!=B(tgt,u))continue;c->val[b+1]=nv;c->br[b+1]=(u8)(df<0);if(b+1<32)c->ch[b+1]=0u;b++;}
 return 0;}
static u32 d_derive_r2(const u32 *t,u32 e8,u32 e9,dm_t *sp){
 DMU(sp,48,14,12);u32 x9=t[17],e9p=e9+t[11],dc=t[12]-D_DELTA16[10]-t[29],rv=0u,br=0u;
 F(b,32u){DMU(sp,40,12,16);if(B(x9,b)){u32 c0=B(e9,b),c1=B(e9p,b),e8b=B(e8,b),tb=B(dc,b);F(q,2u){DMU(sp,20,10,8);int df=(int)(c1?e8b:q)-(int)(c0?e8b:q)-(int)br;if((u32)(df&1)==tb){if(q)rv|=(1u<<b);br=(df<0);break;}}}else br=(-(int)br<0);}
 return rv;}
static u32 d_step_w(d12_t *m,u32 r,dm_t *sp){
 DMU(sp,128,32,28);u32 A1=m->A[r-1u],A2=m->A[r-2u],A3=m->A[r-3u],E1=m->E[r-1u],E2=m->E[r-2u],E3=m->E[r-3u];
 u32 t1=m->E[r-4u]+d_S1(E1)+d_ch(E1,E2,E3)+D_K39[r],ba=t1+d_S0(A1)+d_maj(A1,A2,A3),be=m->A[r-4u]+t1;
 if(d_dch(E1,m->dE[r-1u],E2,m->dE[r-2u],E3,m->dE[r-3u])!=m->dCh[r]||d_dmaj(A1,m->dA[r-1u],A2,m->dA[r-2u],A3,m->dA[r-3u])!=m->dMaj[r])return 0u;
 u32 Ap1=A1+m->dA[r-1u],Ap2=A2+m->dA[r-2u],Ep1=E1+m->dE[r-1u],Ep2=E2+m->dE[r-2u],idx=r-14u,nsol=0u,wl[33];u8 ch[32],ca[33],ce[33],cc[33],cm[33];
 F(i,32u){DMU(sp,20,10,8);ch[i]=0u;}wl[0]=0u;ca[0]=ce[0]=cc[0]=cm[0]=0u;int b=0;
 while(b>=0&&nsol<64u){DMU(sp,144,32,32);if(b==32){u32 wv=wl[32],ar=ba+wv,er=be+wv;if(d_chk(ar,m->dA[r],m->xA[r],m->dS0[r],0)&&d_chk(er,m->dE[r],m->xE[r],m->dS1[r],1)&&(r!=16u||(d_s1(wv+0xf7801000u)-d_s1(wv))==(0u-0x0601dcd4u))){m->ws[idx][nsol]=wv;m->as[idx][nsol]=ar;m->es[idx][nsol]=er;nsol++;}b--;continue;}if(ch[b]>=2u){ch[b]=0u;b--;continue;}u32 u=(u32)b,wb=ch[b]++,sa=B(ba,u)+wb+ca[b],se=B(be,u)+wb+ce[b],nw=wl[b]|(wb<<u);if(m->a_ph[idx][b]&&d_par((ba+nw)&m->a_pm[idx][b])!=m->a_pr[idx][b])continue;if(m->e_ph[idx][b]&&d_par((be+nw)&m->e_pm[idx][b])!=m->e_pr[idx][b])continue;u32 eb=se&1u,ab=sa&1u,ep=eb^B(m->xE[r],u),ap=ab^B(m->xA[r],u);int dfc=(int)B(ep?Ep1:Ep2,u)-(int)B(eb?E1:E2,u)-(int)cc[b];if((u32)(dfc&1)!=B(m->dCh[r+1u],u))continue;int dfm=(int)B(ap?(Ap1|Ap2):(Ap1&Ap2),u)-(int)B(ab?(A1|A2):(A1&A2),u)-(int)cm[b];if((u32)(dfm&1)!=B(m->dMaj[r+1u],u))continue;wl[b+1]=nw;ca[b+1]=(u8)(sa>>1u);ce[b+1]=(u8)(se>>1u);cc[b+1]=(u8)(dfc<0);cm[b+1]=(u8)(dfm<0);if(b+1<32)ch[b+1]=0u;b++;}
 return nsol;}
static u32 d_hi19_k4(d12_t *m,u32 a4,u32 a5,u32 a6,u32 a7,u32 e8,u32 e9,u32 e10,u32 e11,u32 rm,u32 rv,u32 wb,u32 wm,dm_t *sp){
 DMU(sp,64,16,16);u32 e7b=a7-d_S0(a6)-d_maj(a6,a5,a4),c6b=a6-d_S0(a5),s19=d_S1(e9),cw=e11-a7-d_S1(e10)-d_ch(e10,e9,e8)-D_K39[11],nhi=0u,sub=0u;
 do{DMU(sp,128,16,24);u32 w11=wb|sub,e7=cw-w11;if((e7&rm)==rv&&d_f11(w11,D_DELTA16[11])>0){u32 a3=e7-e7b,c6=c6b-d_maj(a5,a4,a3),h=((e10-a6-c6-s19-d_ch(e9,e8,e7)-D_K39[10])>>11u)&0x7ffffu,k=0u;while(k<nhi&&m->hi_v[k]!=h){DMU(sp,24,10,8);k++;}if(k==nhi&&nhi<64u){m->hi_v[nhi]=h;m->hi_c[nhi++]=0u;}if(k<nhi)m->hi_c[k]++;}sub=(sub-wm)&wm;}while(sub);
 u32 h0=0u,p=0u;F(i,nhi){DMU(sp,24,12,10);if(B(m->hi_v[i],3u)&&m->hi_c[i]==1024u)F(j,nhi){DMU(sp,24,12,10);if(m->hi_v[j]==(m->hi_v[i]^8u)&&m->hi_c[j]==1024u){h0=m->hi_v[i];p++;break;}}}
 if(!p)return 0u;
 /* Rank valid 1024/1024 e8 candidates by K4 f0 cluster top-3 throughput (yield maximization, 0 hints). */
 u32 nk=0u;sub=0u;
 do{DMU(sp,128,16,24);u32 w11=wb|sub,tr=(u32)d_f11(w11,D_DELTA16[11]),e7=cw-w11;
  if((e7&rm)==rv&&tr>0u){u32 a3=e7-e7b,c6=c6b-d_maj(a5,a4,a3),hi=((e10-a6-c6-s19-d_ch(e9,e8,e7)-D_K39[10])>>11u)&0x7ffffu;
   if(hi==h0||hi==(h0^8u)){u32 wt=(tr==1u)?2u:1u;F(t,64u){DMU(sp,64,12,14);u32 X=t*0x9e3779b9u,e6=X+c6;if(!B(e6^e7,30u)){u32 f0=(d_maj(a4,a3,X)-d_ch(e8,e7,e6))&0x3fffffffu;if((f0&0x1fu)==0x14u){u32 idx=0u;while(idx<nk&&m->k4_k[idx]!=f0){DMU(sp,20,10,8);idx++;}if(idx==nk&&nk<256u){m->k4_k[nk]=f0;m->k4_c[nk++]=0u;}if(idx<nk)m->k4_c[idx]+=wt;}}}}}
  sub=(sub-wm)&wm;}while(sub);
 u32 m1=0u,m2=0u,m3=0u;F(i,nk){DMU(sp,24,10,8);u32 c=m->k4_c[i];if(c>=m1){m3=m2;m2=m1;m1=c;}else if(c>=m2){m3=m2;m2=c;}else if(c>m3){m3=c;}}
 return (m1+m2+m3>=450u)?p:0u;}
/* Stage D3: Zero-hint Weyl-scan + algebraic W11 cube derivation (exhaustive 8,192/8,192 check). */
int disc_w11_hint_bounded(u32 dw,u32 *bo,u32 *mo,u32 *so,dm_t *sp){
 DM(sp,24,12,12);
 for(u32 i=1u;i<(1u<<23);i++){DM(sp,96,12,24);u32 w0=i*0x9e3779b9u;if(!d_f11(w0,dw))continue;DM(sp,96,12,16);u32 d0=d_s0(w0+dw)-d_s0(w0),dx=(w0+dw)^w0,wf=(dw^(dx^dw))&0x7fffffffu,sx=d_s0(dx),sf=0u,fm=0u;F(b,32u){DM(sp,64,12,16);if(B(sx,b)){u32 a=B(d_s0(w0),b)?(d0+(2u<<b)):(d0-(2u<<b));if(a!=0x2000be60u&&a!=0xe000be60u&&a!=0x2000bde0u&&a!=0xe000bde0u&&a!=0x20013e60u&&a!=0xe0013e60u&&a!=0x20013de0u&&a!=0xe0013de0u)sf|=(1u<<b);}}F(b,32u){DM(sp,40,10,12);if(!B(wf,b)&&!(d_s0(1u<<b)&sf))fm|=(1u<<b);}if(d_pop(fm)>=13u){u32 sfm=fm,base=w0&~fm,sub=0u,ok=1u;while(d_pop(sfm)>13u){DM(sp,40,10,12);sfm&=(sfm-1u);}do{DM(sp,64,12,16);if(!d_f11(base|sub,dw)){ok=0u;break;}sub=(sub-sfm)&sfm;}while(sub);if(ok){*bo=base;*mo=fm;*so=sfm;return 1;}}}
 return 0;}
/* Stage D4 pure fixed-width inline vector primitives (bounded 8/10-word ops accounted in caller DM/DMU) */
static inline lf_t lf_z(u8 c){lf_t r;F(i,LF_W){r.w[i]=0ULL;}r.c=c&1u;return r;}
static inline lf_t lf_v(u32 v){lf_t r=lf_z(0u);r.w[v>>6u]|=(1ULL<<(v&63u));return r;}
static inline lf_t lf_x(lf_t a,lf_t b){F(i,LF_W){a.w[i]^=b.w[i];}a.c^=b.c;return a;}
static inline lf_t lf_fl(lf_t a){a.c^=1u;return a;}
static inline int lf_iz(const lf_t *a){u64 o=0ULL;F(i,LF_W){o|=a->w[i];}return o==0ULL;}
static inline int lf_cmp(const lf_t *a,const lf_t *b){F(i,LF_W){if(a->w[i]!=b->w[i])return (a->w[i]<b->w[i])?-1:1;}return 0;}
static inline void lf_cp(lf_t *d,const lf_t *a){F(i,LF_W){d->w[i]=a->w[i];}d->c=a->c;}
static inline u32 lns_vh(const u64 v[LNS_W]){u64 h=0x9e3779b97f4a7c15ULL;F(w,LNS_W){h^=v[w]+0x9e3779b97f4a7c15ULL+(h<<6)+(h>>2);}return (u32)(h^(h>>32));}
static inline int lns_veq(const u64 a[LNS_W],const u64 b[LNS_W]){F(w,LNS_W){if(a[w]!=b[w])return 0;}return 1;}
static inline void lns_setmeta(s15_lns_t *ln,u32 u){u32 pc=0u;u64 sg=0ULL;F(w,LNS_W){u64 vw=ln->vc[u][w];pc+=d_pop64(vw);sg|=vw;}ln->popc[u]=(u16)pc;ln->vsig[u]=sg;ln->vhsh[u]=(u16)lns_vh(ln->vc[u]);}
static inline void lns_vzero_unit(s15_lns_t *ln,u32 i){F(w,LNS_W)ln->vc[i][w]=0ULL;ln->vc[i][i>>6u]|=(1ULL<<(i&63u));ln->al[i]=1u;ln->ist[i]=0u;lns_setmeta(ln,i);}
static inline void lns_vxor(s15_lns_t *ln,u32 g,u32 a,u32 b){F(w,LNS_W)ln->vc[g][w]=ln->vc[a][w]^ln->vc[b][w];lns_setmeta(ln,g);}
static inline u32 lns_vpop(const u64 a[LNS_W],u64 d[LNS_W]){u32 p=0u;F(w,LNS_W){d[w]=a[w];p+=d_pop64(d[w]);}return p;}
static inline u64 lns_vsig_of(const u64 a[LNS_W]){u64 r=0ULL;F(w,LNS_W)r|=a[w];return r;}
static inline int lns_vsub(const u64 u[LNS_W],const u64 r[LNS_W]){F(w,LNS_W)if(u[w]&~r[w])return 0;return 1;}
static inline void lns_vxor_arr(u64 d[LNS_W],const u64 a[LNS_W]){F(w,LNS_W)d[w]^=a[w];}
static inline void lns_vxor2_arr(u64 d[LNS_W],const u64 a[LNS_W],const u64 b[LNS_W]){F(w,LNS_W)d[w]=a[w]^b[w];}
static int sym_cp(sym_t *d,const sym_t *a,dm_t *sp){
 DM(sp,48,16,12);d->bk=a->bk;d->bu=a->bu;d->nc=a->nc;
 F(i,32u){DM(sp,40,34,12);d->bm[i]=a->bm[i];lf_cp(&d->br[i],&a->br[i]);}
 F(i,30u){DM(sp,36,30,12);lf_cp(&d->bv[i],&a->bv[i]);}
 F(i,12u){DM(sp,36,30,12);lf_cp(&d->ck[i],&a->ck[i]);}
 return 1;}
static lf_t s15_and(s15_t *s,lf_t a,lf_t b,dm_t *sp){
 if(!d_m(sp,64ULL,36ULL,18ULL))return lf_z(0u);
 if(lf_iz(&a)){return a.c?b:lf_z(0u);}if(lf_iz(&b)){return b.c?a:lf_z(0u);}
 int c=lf_cmp(&a,&b);if(c==0){return (a.c==b.c)?a:lf_z(0u);}if(c>0){lf_t t=a;a=b;b=t;}
 F(i,s->na){if(!d_m(sp,56ULL,36ULL,16ULL))return lf_z(0u);if(s->aa[i].c==a.c&&s->ab[i].c==b.c&&lf_cmp(&s->aa[i],&a)==0&&lf_cmp(&s->ab[i],&b)==0)return lf_v(s->bv+i);}
 if(s->na<S15_MAXA){u32 id=s->na++;lf_cp(&s->aa[id],&a);lf_cp(&s->ab[id],&b);return lf_v(s->bv+id);}
 return lf_z(0u);}
static inline lf_t s15_or(s15_t *s,lf_t a,lf_t b,dm_t *sp){return lf_fl(s15_and(s,lf_fl(a),lf_fl(b),sp));}
static lf_t s15_maj(s15_t *s,lf_t u,lf_t c,lf_t y,dm_t *sp){
 if(!d_m(sp,48ULL,28ULL,16ULL))return lf_z(0u);
 if(lf_iz(&u))return u.c?s15_or(s,c,y,sp):s15_and(s,c,y,sp);
 if(lf_iz(&c))return c.c?s15_or(s,u,y,sp):s15_and(s,u,y,sp);
 if(lf_iz(&y))return y.c?s15_or(s,u,c,sp):s15_and(s,u,c,sp);
 if(s->mm==0u)return lf_x(y,s15_and(s,lf_x(y,u),lf_x(y,c),sp));
 return (s->mm==1u)?lf_x(u,s15_and(s,lf_x(u,y),lf_x(u,c),sp)):lf_x(c,s15_and(s,lf_x(c,y),lf_x(c,u),sp));}
static int sym_add(sym_t *st,u32 m,lf_t r,int ec,dm_t *sp){
 DM(sp,48,28,16);while(m){DM(sp,64,34,16);u32 h=d_msb(m);if(st->bm[h]){m^=st->bm[h];r=lf_x(r,st->br[h]);}else{st->bm[h]=m;lf_cp(&st->br[h],&r);return 1;}}
 if(ec&&!(lf_iz(&r)&&!r.c)&&st->nc<12u)lf_cp(&st->ck[st->nc++],&r);
 return 0;}
static int sym_ev(const sym_t *st,u32 m,lf_t *o,dm_t *sp){
 DM(sp,36,24,14);lf_t r=lf_z(0u);while(m){DM(sp,56,28,14);u32 h=d_msb(m);if(st->bm[h]){m^=st->bm[h];r=lf_x(r,st->br[h]);}else return 0;}
 lf_cp(o,&r);return 1;}
static int sym_prop(s15_t *s,sym_t *st,dm_t *sp){
 const u32 FZ=(1u<<9)|(1u<<12)|(1u<<18)|(1u<<23)|(1u<<27);int ch=1;DM(sp,24,10,12);
 for(u32 it=0u;it<96u&&ch;it++){ch=0;DM(sp,24,10,10);
  for(u32 b=5u;b<=29u;b++){DM(sp,48,28,16);if(!B(st->bk,b))continue;if(!B(st->bu,b)){st->bu|=(1u<<b);if(sym_add(st,s->brow[b]^(1u<<b),lf_x(lf_v(b-5u),st->bv[b]),1,sp))ch=1;}if(b<29u&&!B(st->bk,b+1u)){lf_t y=lf_v(b-5u),uv;if(B(FZ,b)){st->bv[b+1u]=s15_or(s,y,st->bv[b],sp);st->bk|=(1u<<(b+1u));ch=1;}else if(sym_ev(st,1u<<b,&uv,sp)){st->bv[b+1u]=s15_maj(s,uv,st->bv[b],y,sp);st->bk|=(1u<<(b+1u));ch=1;}else if(sym_ev(st,s->brow[b],&uv,sp)){st->bv[b+1u]=s15_maj(s,lf_x(lf_x(uv,y),st->bv[b]),st->bv[b],y,sp);st->bk|=(1u<<(b+1u));ch=1;}}}
  for(u32 b=6u;b<=29u;b++){DM(sp,48,24,14);if(!B(st->bk,b)){lf_t l;if(sym_ev(st,s->brow[b]^(1u<<b),&l,sp)){st->bv[b]=lf_x(l,lf_v(b-5u));st->bk|=(1u<<b);st->bu|=(1u<<b);ch=1;}}}
  CKM(sp);}
 return 1;}
static int add_row(s15_t *s,u32 *nr,const lf_t *f,dm_t *sp){
 DM(sp,32,14,12);u16 tmp[32];u32 k=0u;FE(*f,id,sp)if(k<32u){tmp[k++]=(u16)id;}FEE CKM(sp);if(k<2u){return 1;}
 F(i,*nr){DM(sp,24,14,10);if(s->rlen[i]==k){int eq=1;F(j,k){DM(sp,24,14,10);if(s->rdat[i][j]!=tmp[j]){eq=0;break;}}if(eq)return 1;}}
 if(*nr<S15_MAXR){F(j,k){DM(sp,24,12,10);s->rdat[*nr][j]=tmp[j];}s->rlen[*nr]=(u8)k;(*nr)++;}
 return 1;}
static inline u32 pkey(u16 a,u16 b){return (a>b)?(((u32)b<<16u)|(u32)a):(((u32)a<<16u)|(u32)b);}
static int ht_adj(s15_t *s,u32 k,int dv,u32 *no,dm_t *sp){
 DM(sp,56,24,24);u32 h=(k*2654435761u)&S15_HM;
 if(s->hk[h]!=0u&&s->hk[h]!=k){F(p,S15_HT){DM(sp,28,12,12);h=(h+1u)&S15_HM;if(s->hk[h]==0u||s->hk[h]==k)break;}}
 if(s->hk[h]==0u){if(dv<=0)return 1;s->hk[h]=k;s->hc[h]=(u16)dv;if(*no<16384u)s->ho[(*no)++]=(u16)h;}
 else if(s->hk[h]==k){u16 pv=s->hc[h];int nv=(int)pv+dv;s->hc[h]=(nv>0)?(u16)nv:0u;if(pv==0u&&nv>0&&*no<16384u)s->ho[(*no)++]=(u16)h;}
 return 1;}
static int ht_adj2(s15_t *s,u32 k,int dv,u32 *no,int g2,dm_t *sp){
 DM(sp,56,24,24);u32 h=(k*2654435761u)&S15_HM;
 if(s->hk[h]!=0u&&s->hk[h]!=k){F(p,S15_HT){DM(sp,28,12,12);h=(h+1u)&S15_HM;if(s->hk[h]==0u||s->hk[h]==k)break;}}
 if(s->hk[h]==0u){if(dv<=0)return 1;s->hk[h]=k;if(!g2&&*no<16384u){u32 q=(*no)++;s->ho[q]=(u16)h;s->hcnt[q]=(u16)dv;s->hc[h]=(u16)(q+1u);}else s->hc[h]=(u16)(0x8000u|(u16)dv);}
 else if(s->hk[h]==k){u16 tag=s->hc[h];
  if(tag>0u&&tag<=16384u){u32 q=(u32)tag-1u;int nv=(int)s->hcnt[q]+dv;s->hcnt[q]=(nv>0)?(u16)nv:0u;}
  else{u16 pv=(u16)(tag&0x7fffu);int nv=(int)pv+dv;u16 c=(nv>0)?(u16)nv:0u;if((g2?(pv==1u&&c>=2u):(pv==0u&&c>0u))&&*no<16384u){u32 q=(*no)++;s->ho[q]=(u16)h;s->hcnt[q]=c;s->hc[h]=(u16)(q+1u);}else s->hc[h]=c?(u16)(0x8000u|c):0u;}}
 return 1;}
static u32 s15_paar_c(s15_t *s,u32 nr,u64 sd,u32 nx_cap,dm_t *sp){
 int g2=(sd==0ULL),ovf=0;DMU(sp,32,12,12);
 F(i,S15_HT){DMU(sp,20,12,8);s->hk[i]=0u;s->hc[i]=0u;}
 F(v,640u){DMU(sp,20,12,8);s->vhd[v]=s->vtl[v]=0xffffu;}
 u32 no=0u,xors=0u,ec=0u,rem=0u;u16 nc=1024u;u64 rng=sd+1ULL;
 F(r,nr){DMU(sp,24,12,10);u32 rl=s->rlen[r];if(rl>1u)rem+=rl-1u;
  F(i,rl){DMU(sp,28,16,10);u16 v=s->rdat[r][i];if(v<3584u&&ec<24576u){u16 id=(u16)ec++;s->erow[id]=(u16)r;s->enxt[id]=0xffffu;if(s->vhd[v]==0xffffu)s->vhd[v]=id;else s->enxt[s->vtl[v]]=id;s->vtl[v]=id;}else ovf=1;
   for(u32 j=i+1u;j<rl;j++){if(!ht_adj2(s,pkey(v,s->rdat[r][j]),1,&no,g2,sp))return 0u;}}}
 for(u32 it=0u;it<24576u&&nc<3584u;it++){DMU(sp,24,12,10);u16 bc=1u;u32 nt=0u;
  for(u32 i=0u;i<no;){DMU(sp,28,14,12);u16 c=s->hcnt[i];if(g2?(c<2u):(c==0u)){u16 sl=s->ho[i];s->hc[sl]=c?(u16)(0x8000u|c):0u;--no;s->ho[i]=s->ho[no];s->hcnt[i]=s->hcnt[no];if(i<no)s->hc[s->ho[i]]=(u16)(i+1u);continue;}if(c>bc){bc=c;nt=0u;s->ties[nt++]=s->ho[i];}else if(c==bc&&bc>=2u&&nt<4096u){s->ties[nt++]=s->ho[i];}i++;}
  if(bc<2u){break;}if(nx_cap!=0xffffffffu&&xors+(rem+(u32)bc-1u)/(u32)bc>nx_cap)return nx_cap+1u;u32 bp=s->hk[s->ties[sd?(u32)(d_sm64(&rng)%(u64)nt):0u]];u16 pa=(u16)(bp>>16u),pb=(u16)(bp&0xffffu),nv=nc++;xors++;
  if(!ovf){s->vhd[nv]=s->vtl[nv]=0xffffu;
   for(u16 pv=0xffffu,e=s->vhd[pa],nx_e;e!=0xffffu;e=nx_e){nx_e=s->enxt[e];u32 r=s->erow[e],rl=s->rlen[r];DMU(sp,28,14,10);int ha=0,hb=0;
    F(j,rl){DMU(sp,24,12,10);if(s->rdat[r][j]==pa)ha=1;else if(s->rdat[r][j]==pb)hb=1;}if(!ha||!hb){pv=e;continue;}
    if(pv==0xffffu)s->vhd[pa]=nx_e;else s->enxt[pv]=nx_e;rem--;
    F(j,rl){DMU(sp,24,12,10);u16 x=s->rdat[r][j];if(x!=pa&&!ht_adj2(s,pkey(pa,x),-1,&no,g2,sp))return 0u;if(x!=pb&&x!=pa&&!ht_adj2(s,pkey(pb,x),-1,&no,g2,sp))return 0u;}
    u32 nl=0u;F(j,rl){DMU(sp,24,12,10);u16 x=s->rdat[r][j];if(x!=pa&&x!=pb)s->rdat[r][nl++]=x;}
    F(j,nl){DMU(sp,24,12,10);if(!ht_adj2(s,pkey(s->rdat[r][j],nv),1,&no,g2,sp))return 0u;}s->rdat[r][nl++]=nv;s->rlen[r]=(u8)nl;
    s->enxt[e]=0xffffu;if(s->vhd[nv]==0xffffu)s->vhd[nv]=e;else s->enxt[s->vtl[nv]]=e;s->vtl[nv]=e;}}
  else{F(r,nr){DMU(sp,24,12,10);u32 rl=s->rlen[r];int ha=0,hb=0;F(j,rl){DMU(sp,24,12,10);if(s->rdat[r][j]==pa)ha=1;else if(s->rdat[r][j]==pb)hb=1;}if(!ha||!hb)continue;rem--;
   F(j,rl){DMU(sp,24,12,10);u16 x=s->rdat[r][j];if(x!=pa&&!ht_adj2(s,pkey(pa,x),-1,&no,g2,sp))return 0u;if(x!=pb&&x!=pa&&!ht_adj2(s,pkey(pb,x),-1,&no,g2,sp))return 0u;}
   u32 nl=0u;F(j,rl){DMU(sp,24,12,10);u16 x=s->rdat[r][j];if(x!=pa&&x!=pb)s->rdat[r][nl++]=x;}
   F(j,nl){DMU(sp,24,12,10);if(!ht_adj2(s,pkey(s->rdat[r][j],nv),1,&no,g2,sp))return 0u;}s->rdat[r][nl++]=nv;s->rlen[r]=(u8)nl;}}}
 F(r,nr){DMU(sp,24,12,10);if(s->rlen[r]>1u)xors+=(u32)(s->rlen[r]-1u);}
 return xors;}
static inline u32 s15_paar(s15_t *s,u32 nr,u64 sd,dm_t *sp){return s15_paar_c(s,nr,sd,0xffffffffu,sp);}
static int s15_chk(s15_t *s,u32 sl,dm_t *sp){
 const u32 FZ=(1u<<9)|(1u<<12)|(1u<<18)|(1u<<23)|(1u<<27);u32 nc=0u;DM(sp,24,12,12);
 F(i,s->st.nc){DM(sp,36,30,12);if(nc<11u)lf_cp(&s->bc[sl][nc++],&s->st.ck[i]);}
 for(u32 b=5u;b<=28u;b++){DM(sp,48,30,16);lf_t y=lf_v(b-5u),pr,uv;if(B(FZ,b))pr=s15_or(s,y,s->st.bv[b],sp);else{sym_ev(&s->st,1u<<b,&uv,sp);pr=s15_maj(s,uv,s->st.bv[b],y,sp);}lf_t df=lf_x(pr,s->st.bv[b+1u]);if(!(lf_iz(&df)&&!df.c)&&nc<11u)lf_cp(&s->bc[sl][nc++],&df);CKM(sp);}
 return 1;}
static int s15_init_sb(s15_t *s,u32 bv,u32 mm,u32 bk,dm_t *sp){
 DM(sp,40,20,14);s->bv=bv;s->mm=mm;s->na=0u;F(i,32u){DM(sp,20,10,8);s->sb.bm[i]=0u;}s->sb.bk=bk;s->sb.bu=0u;s->sb.nc=0u;s->sb.bv[5]=lf_z(0u);
 F(i,13u){DM(sp,32,20,14);sym_add(&s->sb,s->eqm[i],lf_z(s->eqc[i]),0,sp);CKM(sp);}
 return 1;}
static int s15_build(s15_t *s,u32 mm,dm_t *sp){
 const u8 gsw[5]={2u,0u,0u,0u,0u},gsb[5]={26u,26u,28u,5u,24u};DM(sp,28,12,12);
 if(!s15_init_sb(s,25u,mm,1u<<5,sp)||!sym_prop(s,&s->sb,sp))return 0;
 F(bm,32u){DM(sp,24,12,12);if(!sym_cp(&s->st,&s->sb,sp))return 0;F(d,5u){DM(sp,32,20,14);u8 v=(u8)B(bm,d);if(gsw[d]==2u){s->st.bk|=(1u<<gsb[d]);s->st.bv[gsb[d]]=lf_z(v);}else sym_add(&s->st,1u<<gsb[d],lf_z(v),1,sp);if(!sym_prop(s,&s->st,sp))return 0;}if(!s15_chk(s,bm,sp))return 0;}
 return 1;}
static int s15_rows(s15_t *s,u32 msk,u32 *na_o,u32 *nr_o,dm_t *sp){
 DM(sp,24,12,12);F(i,s->na){DM(sp,20,12,8);s->act[i]=0u;}
 F(ci,11u){DM(sp,20,10,8);if(B(msk,ci))F(bm,32u){DM(sp,24,12,10);FE(s->bc[bm][ci],idx,sp)if(idx>=25u)s->act[idx-25u]=1u;FEE}}
 u32 na=0u;for(int i=(int)s->na-1;i>=0;i--){DM(sp,24,12,10);if(s->act[i]){na++;FE(s->aa[i],idx,sp)if(idx>=25u)s->act[idx-25u]=1u;FEE FE(s->ab[i],idx,sp)if(idx>=25u)s->act[idx-25u]=1u;FEE}}
 CKM(sp);u32 nr=0u;F(i,s->na){DM(sp,24,12,10);if(s->act[i]){if(!add_row(s,&nr,&s->aa[i],sp)||!add_row(s,&nr,&s->ab[i],sp))return 0;}}
 F(ci,11u){DM(sp,20,10,8);if(B(msk,ci))F(bm,32u){DM(sp,24,12,10);if(!add_row(s,&nr,&s->bc[bm][ci],sp))return 0;}}
 *na_o=na;*nr_o=nr;return 1;}
static u32 s15_paar_rec(s15_t *s,u32 nr,u64 sd,u32 L,u32 *nn_o,dm_t *sp){
 s15_lns_t *ln=&s->lns;DMU(sp,32,12,12);
 F(i,S15_HT){DMU(sp,20,12,8);s->hk[i]=0u;s->hc[i]=0u;}u32 no=0u,gx=0u;u16 nc=1024u;u64 rng=sd+1ULL;u16 *gmap=ln->ord;
 F(i,LNS_MAXN){DMU(sp,20,12,8);gmap[i]=0u;}
 F(i,640u){DMU(sp,24,12,8);if(ln->lmap[i]<(u16)L)gmap[i]=ln->lmap[i];}
 F(r,nr){DMU(sp,24,12,10);u32 rl=s->rlen[r];F(i,rl){DMU(sp,20,10,8);for(u32 j=i+1u;j<rl;j++){if(!ht_adj(s,pkey(s->rdat[r][i],s->rdat[r][j]),1,&no,sp))return 0u;}}}
 for(u32 it=0u;it<24576u&&nc<2560u;it++){DMU(sp,24,12,10);u16 bc=1u;u32 nt=0u;
  for(u32 i=0u;i<no;){DMU(sp,28,14,12);u16 sl=s->ho[i],c=s->hc[sl];if(c==0u){s->ho[i]=s->ho[--no];continue;}if(c>bc){bc=c;nt=0u;s->ties[nt++]=sl;}else if(c==bc&&bc>=2u&&nt<4096u){s->ties[nt++]=sl;}i++;}
  if(bc<2u){break;}u32 bp=s->hk[s->ties[sd?(u32)(d_sm64(&rng)%(u64)nt):0u]];u16 pa=(u16)(bp>>16u),pb=(u16)(bp&0xffffu),nv=nc++;u16 ma=gmap[pa],mb=gmap[pb],gid=(u16)(L+gx++);if(gid>=LNS_MAXN)return 0u;
  ln->a[gid]=ma;ln->b[gid]=mb;ln->al[gid]=1u;ln->ist[gid]=0u;gmap[nv]=gid;
  F(r,nr){DMU(sp,24,12,10);u32 rl=s->rlen[r];int ha=0,hb=0;F(j,rl){DMU(sp,24,12,10);if(s->rdat[r][j]==pa)ha=1;else if(s->rdat[r][j]==pb)hb=1;}if(!ha||!hb)continue;
   F(j,rl){DMU(sp,24,12,10);u16 x=s->rdat[r][j];if(x!=pa&&!ht_adj(s,pkey(pa,x),-1,&no,sp))return 0u;if(x!=pb&&x!=pa&&!ht_adj(s,pkey(pb,x),-1,&no,sp))return 0u;}
   u32 nl=0u;F(j,rl){DMU(sp,24,12,10);u16 x=s->rdat[r][j];if(x!=pa&&x!=pb)s->rdat[r][nl++]=x;}
   F(j,nl){DMU(sp,24,12,10);if(!ht_adj(s,pkey(s->rdat[r][j],nv),1,&no,sp))return 0u;}s->rdat[r][nl++]=nv;s->rlen[r]=(u8)nl;}}
 F(r,nr){DMU(sp,24,12,10);u32 rl=s->rlen[r];u16 cur_id=gmap[s->rdat[r][0]];for(u32 j=1u;j<rl;j++){DMU(sp,24,14,10);u16 rb=gmap[s->rdat[r][j]],gid=(u16)(L+gx++);if(gid>=LNS_MAXN)return 0u;ln->a[gid]=cur_id;ln->b[gid]=rb;ln->al[gid]=1u;ln->ist[gid]=0u;cur_id=gid;}ln->ist[cur_id]=1u;}
 F(i,L){DMU(sp,48,32,16);lns_vzero_unit(ln,i);}
 for(u32 g=L;g<L+gx;g++){DMU(sp,96,48,20);lns_vxor(ln,g,ln->a[g],ln->b[g]);}
 *nn_o=L+gx;return gx;}
static u32 lns_compact(s15_lns_t *ln,u32 L,u32 *nn_io,dm_t *sp){
 u32 nn=*nn_io;u16 *rmp=ln->popc;DMU(sp,24,12,12);
 F(i,L){DMU(sp,20,12,8);rmp[i]=(u16)i;}
 F(g,nn){DMU(sp,20,12,8);ln->c_hd[g]=0xffffu;ln->ind[g]=0u;}
 u32 ec=0u;for(u32 g=L;g<nn;g++){DMU(sp,36,18,12);if(!ln->al[g])continue;u16 ga=ln->a[g],gb=ln->b[g];if(ga>=L){ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[ga];ln->c_hd[ga]=(u16)ec++;ln->ind[g]++;}if(gb>=L){ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[gb];ln->c_hd[gb]=(u16)ec++;ln->ind[g]++;}}
 u32 qh=0u,qt=0u;for(u32 g=L;g<nn;g++){DMU(sp,24,12,10);if(ln->al[g]&&ln->ind[g]==0u)ln->stk[qt++]=(u16)g;}
 while(qh<qt){DMU(sp,24,14,10);u16 u=ln->stk[qh++];ln->topo[qh-1u]=u;for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){DMU(sp,24,14,10);u16 v=ln->c_to[e];if(--ln->ind[v]==0u)ln->stk[qt++]=v;}}
 F(k,qt){DMU(sp,20,12,8);rmp[ln->topo[k]]=(u16)(L+k);}
 for(u32 k=0u;k<qt;k++){DMU(sp,32,18,10);u16 g=ln->topo[k];ln->gid[k]=rmp[ln->a[g]];ln->ord[k]=rmp[ln->b[g]];ln->inR[k]=ln->ist[g];}
 F(i,L){DMU(sp,40,20,12);lns_setmeta(ln,i);}
 F(k,qt){DMU(sp,96,48,20);u32 ng=L+k;u16 na=ln->gid[k],nb=ln->ord[k];ln->a[ng]=na;ln->b[ng]=nb;ln->al[ng]=1u;ln->ist[ng]=ln->inR[k];lns_vxor(ln,ng,na,nb);}
 for(u32 g=L+qt;g<nn;g++){DMU(sp,20,12,8);ln->al[g]=0u;ln->ist[g]=0u;}
 *nn_io=L+qt;return 1u;}
static u32 s15_lns(s15_t *s,u32 L,u32 nn,u32 cur,u32 tgt_xor,u32 max_it,u64 lsd,dm_t *sp){
 s15_lns_t *ln=&s->lns;u64 rng=lsd+1ULL;DMU(sp,24,12,12);
 for(u32 it=1u;it<=max_it&&cur>tgt_xor;it++){DMU(sp,32,12,12);if(nn>=LNS_MAXN-340u&&!lns_compact(ln,L,&nn,sp))return cur;
  F(i,LNS_VHT){DMU(sp,20,10,8);ln->vht[i]=0u;}
  F(i,LNS_PHT){DMU(sp,20,10,8);ln->pht[i]=0u;}
  F(g,nn){DMU(sp,24,14,8);ln->c_hd[g]=0xffffu;ln->ind[g]=0u;ln->inR[g]=0u;ln->inD[g]=0u;}
  u32 ec=0u,nt=0u;
  for(u32 g=L;g<nn;g++){DMU(sp,40,22,14);if(!ln->al[g])continue;if(ln->ist[g])ln->gid[nt++]=(u16)g;u16 ga=ln->a[g],gb=ln->b[g];ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[ga];ln->c_hd[ga]=(u16)ec++;if(gb!=ga){ln->c_to[ec]=(u16)g;ln->c_nx[ec]=ln->c_hd[gb];ln->c_hd[gb]=(u16)ec++;}if(ga>=L)ln->ind[g]++;if(gb>=L&&gb!=ga)ln->ind[g]++;}
  u32 qh=0u,qt=0u;for(u32 g=L;g<nn;g++){DMU(sp,24,12,10);if(ln->al[g]&&ln->ind[g]==0u)ln->stk[qt++]=(u16)g;}
  while(qh<qt){DMU(sp,24,14,10);u16 u=ln->stk[qh++];ln->topo[qh-1u]=u;for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){DMU(sp,24,14,10);u16 v=ln->c_to[e];if(--ln->ind[v]==0u)ln->stk[qt++]=v;}}
  u32 m=20u+(u32)(d_sm64(&rng)%41u);if(m>nt)m=nt;
  F(i,m){DMU(sp,48,18,12);u32 j=i+(u32)(d_sm64(&rng)%(u64)(nt-i));u16 tmp=ln->gid[i];ln->gid[i]=ln->gid[j];ln->gid[j]=tmp;ln->S_arr[i]=ln->gid[i];ln->inR[ln->S_arr[i]]=1u;ln->pdone[i]=0u;}
  u32 rcnt=m;for(int k=(int)qt-1;k>=0;k--){DMU(sp,28,14,12);u16 u=ln->topo[k];if(ln->inR[u]||ln->ist[u]||ln->c_hd[u]==0xffffu)continue;int allr=1;for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){DMU(sp,24,12,10);if(!ln->inR[ln->c_to[e]]){allr=0;break;}}if(allr){ln->inR[u]=1u;rcnt++;}}
  u32 sh=0u,st_=0u;F(i,m){DMU(sp,24,14,8);u16 u=ln->S_arr[i];ln->inD[u]=1u;ln->stk[st_++]=u;}
  while(sh<st_){DMU(sp,24,14,10);u16 u=ln->stk[sh++];for(u16 e=ln->c_hd[u];e!=0xffffu;e=ln->c_nx[e]){DMU(sp,24,14,10);u16 v=ln->c_to[e];if(!ln->inD[v]){ln->inD[v]=1u;ln->stk[st_++]=v;}}}
  F(b,513u){DMU(sp,20,10,8);ln->bkt_h[b]=0xffffu;}u32 nb=0u;
  for(int u=(int)nn-1;u>=0;u--){DMU(sp,48,20,14);if(((u32)u>=L&&!ln->al[u])||ln->inR[u]||ln->inD[u])continue;u32 pc=ln->popc[u];ln->bkt_n[u]=ln->bkt_h[pc];ln->bkt_h[pc]=(u16)u;u32 h=ln->vhsh[u]&(LNS_VHT-1u);while(ln->vht[h]!=0u){DMU(sp,20,10,8);h=(h+1u)&(LNS_VHT-1u);}ln->vht[h]=(u16)(u+1u);}
  for(int pc=512;pc>=0;pc--){DMU(sp,24,12,10);ln->bkt_s[pc]=(u16)nb;for(u16 u=ln->bkt_h[pc];u!=0xffffu;u=ln->bkt_n[u]){DMU(sp,24,14,10);ln->osig[nb]=ln->vsig[u];ln->ord[nb++]=u;}}
  F(si,m){DMU(sp,96,32,20);u32 h=ln->vhsh[ln->S_arr[si]]&(LNS_PHT-1u);while(ln->pht[h]!=0u){DMU(sp,20,10,8);h=(h+1u)&(LNS_PHT-1u);}ln->pht[h]=(u16)(si+1u);}
  int cover_ok=1;
  F(si,m){DMU(sp,96,36,24);u64 rem[LNS_W];u32 rpc=lns_vpop(ln->vc[ln->S_arr[si]],rem),rl=0u,bi=(rpc<=512u)?ln->bkt_s[rpc]:0u;
   while(rpc){DMU(sp,24,12,10);int found=0;u64 nrsig=~lns_vsig_of(rem);for(;bi<nb;bi++){DMU(sp,48,24,12);if(ln->osig[bi]&nrsig)continue;u16 u=ln->ord[bi];if(ln->popc[u]>rpc)continue;if(lns_vsub(ln->vc[u],rem)){if(rl>=64u){cover_ok=0;break;}ln->rep[si][rl++]=u;lns_vxor_arr(rem,ln->vc[u]);rpc-=ln->popc[u];if(bi<ln->bkt_s[rpc])bi=ln->bkt_s[rpc];found=1;break;}}if(!found||!cover_ok){cover_ok=0;break;}}
   if(!cover_ok){break;}ln->rln[si]=(u8)rl;}
  if(cover_ok){F(i,S15_HT){DMU(sp,20,12,8);s->hk[i]=0u;s->hc[i]=0u;}u32 no=0u,created=0u,lnew=0u;
   F(si,m){DMU(sp,24,12,10);u32 rl=ln->rln[si];F(i,rl){DMU(sp,20,10,8);for(u32 j=i+1u;j<rl;j++){if(!ht_adj(s,pkey(ln->rep[si][i],ln->rep[si][j]),1,&no,sp)){cover_ok=0;break;}}}if(!cover_ok)break;}
   while(cover_ok&&created<960u){DMU(sp,24,12,10);u16 bc=0u;u32 nties=0u;
    for(u32 i=0u;i<no;){DMU(sp,28,14,12);u16 sl=s->ho[i],c=s->hc[sl];if(c==0u){s->ho[i]=s->ho[--no];continue;}if(c>bc){bc=c;nties=0u;s->ties[nties++]=sl;}else if(c==bc&&nties<4096u){s->ties[nties++]=sl;}i++;}
    if(bc==0u){break;}u32 bp=s->hk[s->ties[(u32)(d_sm64(&rng)%(u64)nties)]];u16 pa=(u16)(bp>>16u),pb=(u16)(bp&0xffffu);u64 uv[LNS_W];lns_vxor2_arr(uv,ln->vc[pa],ln->vc[pb]);
    u32 h=lns_vh(uv)&(LNS_VHT-1u),z=0u;int inv=0;
    while(ln->vht[h]!=0u){DMU(sp,36,20,14);u16 cand=ln->vht[h]-1u;if(lns_veq(ln->vc[cand],uv)){z=cand;inv=1;break;}h=(h+1u)&(LNS_VHT-1u);}
    if(!inv){u32 ph=lns_vh(uv)&(LNS_PHT-1u),pz=0u;int inp=0;
     while(ln->pht[ph]!=0u){DMU(sp,36,20,14);u32 si2=ln->pht[ph]-1u;if(!ln->pdone[si2]&&lns_veq(ln->vc[ln->S_arr[si2]],uv)){pz=ln->S_arr[si2];ln->pdone[si2]=1u;inp=1;break;}ph=(ph+1u)&(LNS_PHT-1u);}
     if(inp)z=pz;else{if(nn+lnew>=LNS_MAXN){cover_ok=0;break;}z=nn+lnew++;ln->ist[z]=0u;lns_vxor2_arr(ln->vc[z],ln->vc[pa],ln->vc[pb]);lns_setmeta(ln,z);}
     ln->loc_id[created]=(u16)z;ln->loc_a[created]=pa;ln->loc_b[created]=pb;created++;ln->vht[h]=(u16)(z+1u);}
    F(si,m){DMU(sp,24,12,10);u32 rl=ln->rln[si];if(rl<2u)continue;int ha=0,hb=0;F(j,rl){DMU(sp,24,12,10);if(ln->rep[si][j]==pa)ha=1;else if(ln->rep[si][j]==pb)hb=1;}if(!ha||!hb)continue;
     F(j,rl){DMU(sp,24,12,10);u16 x=ln->rep[si][j];if(x!=pa&&!ht_adj(s,pkey(pa,x),-1,&no,sp)){cover_ok=0;break;}if(x!=pb&&x!=pa&&!ht_adj(s,pkey(pb,x),-1,&no,sp)){cover_ok=0;break;}}
     if(!cover_ok){break;}u32 nl=0u;F(j,rl){DMU(sp,24,12,10);u16 x=ln->rep[si][j];if(x!=pa&&x!=pb)ln->rep[si][nl++]=x;}
     F(j,nl){DMU(sp,24,12,10);if(!ht_adj(s,pkey(ln->rep[si][j],(u16)z),1,&no,sp)){cover_ok=0;break;}}
     if(!cover_ok){break;}ln->rep[si][nl++]=(u16)z;ln->rln[si]=(u8)nl;}}
   if(no>=16384u){F(i,S15_HT){DMU(sp,20,12,8);s->hk[i]=0u;s->hc[i]=0u;}}else{F(i,no){DMU(sp,24,14,8);u16 sl=s->ho[i];s->hk[sl]=0u;s->hc[sl]=0u;}}
   int ok=cover_ok;if(ok)F(si,m){DMU(sp,20,10,10);if(!ln->pdone[si]){ok=0;break;}}
   u32 nc_x=cur-rcnt+created;if(ok&&nc_x<=cur&&nc_x>=tgt_xor){F(u,nn){DMU(sp,24,12,10);if(ln->inR[u])ln->al[u]=0u;}F(k,created){DMU(sp,28,16,10);u16 z=ln->loc_id[k];ln->a[z]=ln->loc_a[k];ln->b[z]=ln->loc_b[k];ln->al[z]=1u;}nn+=lnew;cur=nc_x;}}}
 return cur;}
int disc_s15_filter_bounded(s15_t *s,dm_t *sp){
 const u32 FZ=(1u<<9)|(1u<<12)|(1u<<18)|(1u<<23)|(1u<<27);DM(sp,40,16,12);
 F(b,32u){DM(sp,20,10,8);s->brow[b]=0u;}
 F(j,32u){DM(sp,48,14,12);u32 v=d_s0(1u<<j);F(b,32u){DM(sp,24,12,10);if(B(v,b))s->brow[b]|=(1u<<j);}}
 u32 ei=0u;F(b,5u){DM(sp,24,14,8);s->eqm[ei]=s->brow[b]^(1u<<b);s->eqc[ei++]=0u;}
 F(b,32u){DM(sp,24,14,10);if(B(FZ,b)){s->eqm[ei]=s->brow[b];s->eqc[ei++]=0u;}}
 s->eqm[ei]=s->brow[1]^s->brow[29];s->eqc[ei++]=0u;s->eqm[ei]=s->brow[2]^s->brow[19];s->eqc[ei++]=1u;s->eqm[ei]=s->brow[10]^s->brow[31];s->eqc[ei++]=1u;
 u64 bc=~0ULL,top_c[128];u16 top_m[128];u32 ntop=0u,bp=0u,bm=0u,ba=0u,bo=0u,bx=0u;
 if(!s15_build(s,0u,sp))return 0;
 {u64 rng=42ULL;F(blk,S15_NB){DM(sp,28,12,12);F(b,25u){DM(sp,48,12,10);s->evw[b]=d_sm64(&rng);}
   F(i,s->na){DM(sp,32,16,10);u64 va=s->aa[i].c?~0ULL:0ULL,vb=s->ab[i].c?~0ULL:0ULL;FE(s->aa[i],id,sp)va^=s->evw[id];FEE FE(s->ab[i],id,sp)vb^=s->evw[id];FEE s->evw[25u+i]=va&vb;}
   F(b2,32u){DM(sp,20,10,8);F(ci,11u){DM(sp,28,14,10);u64 v=s->bc[b2][ci].c?~0ULL:0ULL;FE(s->bc[b2][ci],id,sp)v^=s->evw[id];FEE s->cv[b2*11u+ci][blk]=v;}}}}
 for(u32 msk=1u;msk<2048u;msk++){DM(sp,28,12,12);u32 k=d_pop(msk);if(k<4u)continue;u32 no_=32u*(k-1u)+31u;u64 lnc=0ULL,u4c=0ULL;
  F(blk,S15_NB){DM(sp,24,12,10);u64 any=0ULL;F(u4,16u){DM(sp,32,12,12);u64 b0=0ULL,b1=0ULL;F(ci,11u){DM(sp,24,10,8);if(B(msk,ci)){b0|=s->cv[u4*11u+ci][blk];b1|=s->cv[(u4|16u)*11u+ci][blk];}}u64 mu4=(~b0)|(~b1);u4c+=d_pop64(mu4);any|=mu4;}lnc+=d_pop64(any);}
  u64 fc=(u64)no_*(u64)(S15_NB*64u)+lnc*480ULL+u4c*1550ULL;
  if(ntop<128u){u32 p=ntop++;while(p>0u&&top_c[p-1u]>fc){DM(sp,20,12,8);top_c[p]=top_c[p-1u];top_m[p]=top_m[p-1u];p--;}top_c[p]=fc;top_m[p]=(u16)msk;}
  else if(fc<top_c[127u]){u32 p=127u;while(p>0u&&top_c[p-1u]>fc){DM(sp,20,12,8);top_c[p]=top_c[p-1u];top_m[p]=top_m[p-1u];p--;}top_c[p]=fc;top_m[p]=(u16)msk;}}
 F(mm,3u){DM(sp,24,12,12);if(mm>0u&&!s15_build(s,mm,sp))return 0;
  F(ti,ntop){DM(sp,28,12,12);u32 msk=top_m[ti],k=d_pop(msk),no_=32u*(k-1u)+31u,na=0u,nr=0u;u64 fc=top_c[ti];if(fc>=bc)break;
   if(!s15_rows(s,msk,&na,&nr,sp)){return 0;}
   if(fc+(u64)na*(u64)(S15_NB*64u)>=bc)continue;
   u32 nx_cap=(bc==~0ULL)?0xffffffffu:(u32)((bc-1ULL-(fc+(u64)na*(u64)(S15_NB*64u)))/(u64)(S15_NB*64u));
   u32 nx=s15_paar_c(s,nr,0ULL,nx_cap,sp);CKM(sp);if(nx>nx_cap)continue;u64 cost=fc+(u64)(nx+na)*(u64)(S15_NB*64u);
   if(cost<bc){bc=cost;bp=mm;bm=msk;ba=na;bo=no_;bx=nx;}}}
 if(!s15_build(s,bp,sp))return 0;
 for(u64 sd=1ULL;sd<=1200ULL;sd++){DM(sp,24,12,12);u32 na=0u,nr=0u;if(!s15_rows(s,bm,&na,&nr,sp))return 0;u32 nx=s15_paar(s,nr,sd,sp);s->p_nx[sd]=(u16)nx;CKM(sp);if(nx<bx)bx=nx;}
 u32 pbx=bx;for(u64 sd=1ULL;sd<=1200ULL;sd++){DM(sp,24,12,12);if(s->p_nx[sd]<=pbx+2u){u32 na=0u,nr=0u,L=0u,nn=0u;if(!s15_rows(s,bm,&na,&nr,sp))return 0;F(i,640u){DM(sp,20,10,8);s->lns.lmap[i]=0xffffu;}F(r,nr){DM(sp,24,12,10);F(j,s->rlen[r]){DM(sp,24,14,10);u16 x=s->rdat[r][j];if(s->lns.lmap[x]==0xffffu)s->lns.lmap[x]=(u16)L++;}}if(L<=LNS_W*64u){u32 rx=s15_paar_rec(s,nr,sd,L,&nn,sp);if(rx){u32 fx=s15_lns(s,L,nn,rx,0u,15000u,1ULL,sp);CKM(sp);if(fx<bx)bx=fx;}}}}
 s->out_s15_piv=bp;s->out_s15_msk=bm;s->out_s15_xor=bx;s->out_s15_and=ba;s->out_s15_or=bo;
 if(!s15_init_sb(s,29u,bp,(1u<<5)|(1u<<26),sp)){return 0;}
 s->sb.bv[26]=lf_v(25u);sym_add(&s->sb,1u<<26,lf_v(26u),1,sp);sym_add(&s->sb,1u<<28,lf_v(27u),1,sp);sym_add(&s->sb,1u<<5,lf_v(28u),1,sp);if(!sym_prop(s,&s->sb,sp))return 0;
 F(u24,2u){DM(sp,24,12,12);if(!sym_cp(&s->st,&s->sb,sp))return 0;sym_add(&s->st,1u<<24,lf_z((u8)u24),1,sp);if(!sym_prop(s,&s->st,sp))return 0;F(b,32u){DM(sp,20,10,10);sym_ev(&s->st,1u<<b,&s->ru_u[u24][b],sp);}if(!s15_chk(s,u24,sp))return 0;}
 u32 bp1=~0u,btot=~0u;
 for(u64 sd=0ULL;sd<64ULL;sd++){DM(sp,24,12,12);u32 nr=0u;F(i,s->na){DM(sp,20,10,10);if(!add_row(s,&nr,&s->aa[i],sp)||!add_row(s,&nr,&s->ab[i],sp))return 0;}F(u24,2u){DM(sp,16,8,8);F(ci,11u){DM(sp,20,10,10);if(!add_row(s,&nr,&s->bc[u24][ci],sp))return 0;}}u32 xp1=s15_paar(s,nr,sd,sp);CKM(sp);if(xp1+s->na+20u<bp1)bp1=xp1+s->na+20u;
  u32 nr2=0u;F(i,s->na){DM(sp,20,10,10);if(!add_row(s,&nr2,&s->aa[i],sp)||!add_row(s,&nr2,&s->ab[i],sp))return 0;}F(u24,2u){DM(sp,16,8,8);F(ci,11u){DM(sp,20,10,10);if(!add_row(s,&nr2,&s->bc[u24][ci],sp))return 0;}F(b,32u){DM(sp,20,10,10);if(!add_row(s,&nr2,&s->ru_u[u24][b],sp))return 0;}}u32 xt=s15_paar(s,nr2,sd,sp);CKM(sp);if(xt+s->na+20u<btot)btot=xt+s->na+20u;}
 s->out_ru4_p1=bp1;s->out_ru4_tot=btot;return 1;}
/* Stage D1b: Solve tail r=14..17 + F9_TGT + K4-ranked d_hi19 for a valid (A[8..13], E[9..13]) tuple */
static int d_tail_match(disc_mem_t *dm,u32 n014,u32 n015,u32 n016,u32 n17,u32 sm16,u32 f9,u32 a6,u32 a7,u32 rm,u32 wsub,u32 cm,dm_t *sp){
 d12_t *m=&dm->u.d12;u32 *t=dm->out_tab10;DM(sp,32,14,12);
 F(i14,n014){DM(sp,32,14,12);t[26]=m->dS0[14]=m->d014_l[i14];m->dMaj[15]=m->dA[15]-0xf0000000u-t[26];
  if(!d_rref(m,m->dA[14],m->xA[14],0,t[26],m->a_pm[0],m->a_pr[0],m->a_ph[0],sp))continue;
  u32 n14=d_step_w(m,14u,sp);if(!n14)continue;
  F(s14,n14){DM(sp,32,14,12);m->A[14]=m->as[0][s14];m->E[14]=m->es[0][s14];
   F(sm15,8u){DM(sp,288,12,72);m->dS1[15]=d_sm(d_S1(0x10000000u),sm15);m->dCh[16]=(0x100u-m->dA[12])-m->dE[12]-m->dS1[15]-0xf7801000u;
    if(!d_rref(m,m->dE[15],m->xE[15],1,m->dS1[15],m->e_pm[1],m->e_pr[1],m->e_ph[1],sp))continue;
    F(i15,n015){DM(sp,32,14,12);t[27]=m->dS0[15]=m->d015_l[i15];m->dMaj[16]=m->dA[16]-(0x100u-m->dA[12])-t[27];
     if(!d_rref(m,m->dA[15],m->xA[15],0,t[27],m->a_pm[1],m->a_pr[1],m->a_ph[1],sp))continue;
     u32 n15=d_step_w(m,15u,sp);if(!n15)continue;
     F(s15,n15){DM(sp,32,14,12);m->A[15]=m->as[1][s15];m->E[15]=m->es[1][s15];
      F(i16,n016){DM(sp,32,14,12);t[28]=m->dS0[16]=m->d016_l[i16];m->dMaj[17]=0u-(m->dE[17]-m->dA[13])-t[28];
       if(!d_rref(m,m->dA[16],m->xA[16],0,t[28],m->a_pm[2],m->a_pr[2],m->a_ph[2],sp))continue;
       u32 n16=d_step_w(m,16u,sp);if(!n16)continue;
       F(s16,n16){DM(sp,96,24,18);m->A[16]=m->as[2][s16];m->E[16]=m->es[2][s16];
        u32 t1=m->E[13]+d_S1(m->E[16])+d_ch(m->E[16],m->E[15],m->E[14])+D_K39[17];
        u32 ba=t1+d_S0(m->A[16])+d_maj(m->A[16],m->A[15],m->A[14]),be=m->A[13]+t1;
        F(i17,n17){DM(sp,32,14,12);t[34]=m->dS1[17]=m->d17_l[i17];m->dMaj[18]=0xc0000000u+m->dA[14];m->dCh[18]=0u-m->dA[14]-t[34];
         u32 ne17=d_enum(m,m->dE[17],m->xE[17],1,t[34],m->e17_l,256u,sp);
         F(j7,ne17){DM(sp,128,18,20);u32 e17=m->e17_l[j7],w17=e17-be,a17=ba+w17;
          if((d_s1(w17+0xc0000000u)-d_s1(w17))!=(0u-0xffefe800u))continue;
          if(d_dch(e17,m->dE[17],m->E[16],m->dE[16],m->E[15],m->dE[15])!=m->dCh[18]||d_dmaj(a17,0u,m->A[16],m->dA[16],m->A[15],m->dA[15])!=m->dMaj[18])continue;
          t[35]=f9|(sm15<<4u)|sm16;chz_cur_t cz;cz.st=0;u32 e8=0u;
          while(d_next_ch_z(m,m->dE[8],m->xE[8],m->dS1[8],m->E[10],m->dE[10],m->E[9],m->dE[9],m->dCh[11],&cz,&e8,sp)){DM(sp,64,20,16);
           u32 rv=d_derive_r2(t,e8,m->E[9],sp),cw=m->E[11]-a7-d_S1(m->E[10])-d_ch(m->E[10],m->E[9],e8)-D_K39[11],wb=dm->out_w11_base|((cw-rv)&cm);
           if(((cw-wb)&rm)!=rv)continue;
           u32 a5=d_pa(m->E[9],m->A[9],m->A[8],a7,a6),a4=d_pa(e8,m->A[8],a7,a6,a5);
           if(d_hi19_k4(m,a4,a5,a6,a7,e8,m->E[9],m->E[10],m->E[11],rm,rv,wb,wsub,sp)>0u){
            dm->out_l2[0]=e8;dm->out_l2[1]=m->E[9];dm->out_l2[2]=m->E[10]&~0x00010004u;dm->out_l2[3]=m->E[11]&~0x10002014u;
            dm->out_l2[4]=m->E[12]&~0x00000005u;dm->out_l2[5]=m->E[13]&~0x00000400u;dm->out_l2[6]=m->A[10]&~0x00008008u;dm->out_l2[7]=m->A[11]&~0x00002004u;
            dm->out_w11_base=wb;dm->out_w11_sub=wsub;
            F(q,24u){DM(sp,28,14,10);u32 wl=(2u*q<36u)?t[2u*q]:((2u*q<44u)?dm->out_l2[2u*q-36u]:0u);u32 wh=(2u*q+1u<36u)?t[2u*q+1u]:((2u*q+1u<44u)?dm->out_l2[2u*q+1u-36u]:0u);dm->out_adv[q>>2u][q&3u]=(u64)wl|((u64)wh<<32u);}
            return 1;}}}}}}}}}}}
 return 0;}
/* Stage D1+D2 decoupled algebraic discovery (zero hardcoded L2 E-seeds, zero TAB10[23..29,34..35]) */
int disc_tab10_l2_bounded(disc_mem_t *dm,dm_t *sp){
 static const u8 AF_W[4]={0u,0u,1u,1u},AF_B[4]={3u,15u,2u,13u};d12_t *m=&dm->u.d12;
 DM(sp,128,48,24);F(i,19u){DM(sp,24,14,8);m->dA[i]=m->xA[i]=m->dE[i]=m->xE[i]=m->dS0[i]=m->dS1[i]=m->dCh[i]=m->dMaj[i]=0u;}
 u32 *t=dm->out_tab10;F(i,23u){DM(sp,24,12,8);t[i]=D_T10_DX[i];}F(k,4u){DM(sp,24,12,8);t[30u+k]=D_T10_DS1[k];}
 m->dA[8]=m->xA[8]=m->dE[8]=m->xE[8]=0x40000000u;m->dA[9]=t[0];m->xA[9]=t[6];m->dA[12]=m->xA[12]=t[1];m->dA[18]=0xc0000000u;
 F(k,4u){DM(sp,24,14,8);m->dA[13u+k]=t[2u+k];m->xA[13u+k]=t[7u+k];}
 m->dE[15]=0xf0000000u;m->xE[15]=0x10000000u;m->dE[16]=m->xE[16]=0x100u;
 F(k,5u){DM(sp,24,14,8);m->dE[9u+k]=t[11u+k];m->xE[9u+k]=t[17u+k];}m->dE[17]=t[16];m->xE[17]=t[22];
 t[24]=m->dS0[12]=m->dA[13]-(m->dE[13]-m->dA[9])-d_dmaj(0u,m->dA[12],D_L2_A[1],0u,D_L2_A[0],0u);m->dS1[8]=m->dE[9]-D_DELTA16[9];
 m->dS1[10]=t[30];m->dS1[11]=t[31];m->dS1[12]=t[32];m->dS1[13]=t[33];
 u32 sm16=0u,dT17=m->dE[17]-m->dA[13];
 F(s6,8u){DM(sp,288,12,72);u32 ds16=d_sm(d_S1(0x100u),s6);if(d_can_s(dT17-ds16-0xc0000000u-m->dE[13],0x10000100u,sp)){sm16=s6;m->dS1[16]=ds16;break;}}
 if(!d_rref(m,m->dE[16],m->xE[16],1,m->dS1[16],m->e_pm[2],m->e_pr[2],m->e_ph[2],sp))return 0;
 u32 f9=0u,f9_p=99u;for(u32 ft=1u;ft<=256u;ft++){DM(sp,40,14,12);u32 w9=ft*0x9e3779b9u,df9=d_s0(w9+D_DELTA16[9])-d_s0(w9);if(!(df9&0xffffu)){u32 pp=d_pop(df9),h=df9&0xffff0000u;if(pp<f9_p||(pp==f9_p&&h<f9)){f9_p=pp;f9=h;}}}
 m->dCh[11]=m->dE[11]-D_DELTA16[11]-t[30];m->dCh[12]=m->dE[12]-m->dA[8]-m->dE[8]-D_DELTA16[12]-t[31];
 m->dCh[13]=m->dE[13]-m->dA[9]-m->dE[9]-D_DELTA16[13]-t[32];m->dCh[14]=0u-m->dE[10]-t[33];
 m->dCh[15]=0xf0000000u-m->dE[11];m->dCh[17]=dT17-m->dE[13]-m->dS1[16]-0xc0000000u;
 m->dMaj[13]=m->dA[13]-(m->dE[13]-m->dA[9])-t[24];m->dMaj[11]=0u-m->dE[11];
 if(!d_rref(m,m->dE[8],m->xE[8],1,m->dS1[8],m->e8_pm,m->e8_pr,m->e8_ph,sp))return 0;
 u32 ne10=d_enum(m,m->dE[10],m->xE[10],1,t[30],m->e10_l,16u,sp),ne13=d_enum(m,m->dE[13],m->xE[13],1,t[33],m->e13_l,16u,sp),neq12=d_base_eqs(m,m->dA[12],m->xA[12],0,t[24],m->eq12_m,m->eq12_r,sp);
 if(!ne10||!ne13||!neq12)return 0;
 u32 n19=0u,n013=0u,n014=0u,n015=0u,n016=0u,n17=0u,ds=0u;
 mdiff_cur_t cc10={{0},{0},0u,0};u32 dc10=0u;while(d_next_md(m->xE[9]|0x40000000u,&cc10,&dc10,sp)){u32 v=m->dE[10]-D_DELTA16[10]-dc10;if(d_is_sm(d_S1(m->xE[9]),v)&&d_rref(m,m->dE[9],m->xE[9],1,v,m->rpm,m->rpr,m->rph,sp)&&n19<128u)m->d19_l[n19++]=v;}
 mdiff_cur_t cm14={{0},{0},0u,0};u32 dm14=0u;while(d_next_md(m->xA[13]|m->dA[12],&cm14,&dm14,sp)){u32 v=m->dA[14]-dm14;if(d_is_sm(d_S0(m->xA[13]),v)&&d_rref(m,m->dA[13],m->xA[13],0,v,m->rpm,m->rpr,m->rph,sp)&&n013<512u)m->d013_l[n013++]=v;}
 u32 s14=0u;while(d_next_sig(m,m->dA[14],m->xA[14],0,&s14,&ds,sp))if(d_can_s(m->dA[15]-0xf0000000u-ds,m->xA[14]|m->xA[13]|m->dA[12],sp)&&n014<64u)m->d014_l[n014++]=ds;
 u32 s15=0u;while(d_next_sig(m,m->dA[15],m->xA[15],0,&s15,&ds,sp))if(d_can_s(m->dA[16]-(0x100u-m->dA[12])-ds,m->xA[15]|m->xA[14]|m->xA[13],sp)&&n015<128u)m->d015_l[n015++]=ds;
 u32 s16=0u;while(d_next_sig(m,m->dA[16],m->xA[16],0,&s16,&ds,sp))if(d_can_s(0u-dT17-ds,m->xA[16]|m->xA[15]|m->xA[14],sp)&&n016<16u)m->d016_l[n016++]=ds;
 mdiff_cur_t cc18={{0},{0},0u,0};u32 dc18=0u;while(d_next_md(m->xE[17]|0x10000100u,&cc18,&dc18,sp)){u32 v=(0u-m->dA[14])-dc18;if(d_is_sm(d_S1(m->xE[17]),v)&&d_rref(m,m->dE[17],m->xE[17],1,v,m->rpm,m->rpr,m->rph,sp)&&n17<128u)m->d17_l[n17++]=v;}
 u32 nea=0u;
 F(i19,n19){DM(sp,24,12,10);u32 ds9=m->d19_l[i19],ne9=d_enum(m,m->dE[9],m->xE[9],1,ds9,m->e9_l,256u,sp);
  F(i9,ne9){DM(sp,24,12,10);u32 e9=m->e9_l[i9];
   F(i10,ne10){DM(sp,24,12,12);u32 e10=m->e10_l[i10],e8_chk=0u;chz_cur_t cz0;cz0.st=0;if(!d_next_ch_z(m,m->dE[8],m->xE[8],m->dS1[8],e10,m->dE[10],e9,m->dE[9],m->dCh[11],&cz0,&e8_chk,sp))continue;
    u32 ne11=d_ch_x(m,m->dE[11],m->xE[11],t[31],e10,m->dE[10],e9,m->dE[9],m->dCh[12],m->e11_l,64u,sp);
    F(i11,ne11){DM(sp,24,12,12);u32 e11=m->e11_l[i11],ne12=d_ch_x(m,m->dE[12],m->xE[12],t[32],e11,m->dE[11],e10,m->dE[10],m->dCh[13],m->e12_l,64u,sp);
     F(i12,ne12){DM(sp,48,16,14);u32 e12=m->e12_l[i12],has13=0u;F(k,ne13){DM(sp,24,10,8);if(d_dch(m->e13_l[k],m->dE[13],e12,m->dE[12],e11,m->dE[11])==m->dCh[14]){has13=1u;break;}}
      if(has13&&nea<2048u){m->ea_e9[nea]=e9;m->ea_ds9[nea]=ds9;m->ea_e10[nea]=e10;m->ea_e11[nea]=e11;m->ea_e12[nea]=e12;nea++;}}}}}}
 F(i,nea)for(u32 j=i+1u;j<nea;j++){DM(sp,40,16,12);if(d_pop(m->ea_e9[j]&0xfffff800u)>d_pop(m->ea_e9[i]&0xfffff800u)){u32 z;z=m->ea_e9[i];m->ea_e9[i]=m->ea_e9[j];m->ea_e9[j]=z;z=m->ea_ds9[i];m->ea_ds9[i]=m->ea_ds9[j];m->ea_ds9[j]=z;z=m->ea_e10[i];m->ea_e10[i]=m->ea_e10[j];m->ea_e10[j]=z;z=m->ea_e11[i];m->ea_e11[i]=m->ea_e11[j];m->ea_e11[j]=z;z=m->ea_e12[i];m->ea_e12[i]=m->ea_e12[j];m->ea_e12[j]=z;}}
 F(i013,n013){DM(sp,24,12,10);t[25]=m->dS0[13]=m->d013_l[i013];m->dMaj[14]=m->dA[14]-t[25];u32 na13=d_enum(m,m->dA[13],m->xA[13],0,t[25],m->a13_l,64u,sp);
  F(ai,16u){DM(sp,48,16,14);u32 av[2]={D_L2_A[0],D_L2_A[1]};F(k,4u){DM(sp,20,10,8);if(B(ai,k))av[AF_W[k]]|=(1u<<AF_B[k]);}u32 a10=av[0],a11=av[1];
   F(ia3,na13){DM(sp,48,16,14);u32 a13=m->a13_l[ia3],a13p=a13+m->dA[13],ne=neq12;F(j,ne){DM(sp,24,12,8);m->req_m[j]=m->eq12_m[j];m->req_r[j]=m->eq12_r[j];}
    int br=0,ok12=1;F(b,32u){DM(sp,48,14,16);u32 b3=B(a13,b),b3p=B(a13p,b),b1=B(a11,b),dm=B(m->dMaj[14],b);
     if(B(m->xA[12],b)){int df=(int)(b3p|b1)-(int)(b3&b1)-br;if((u32)(df&1)!=dm){ok12=0;break;}br=(df<0);}
     else if(b3!=b3p){int de=-br,dn=(int)b3p-(int)b3-br;if((u32)(de&1)==dm){m->req_m[ne]=(1u<<b);m->req_r[ne++]=(u8)b1;br=(de<0);}else{m->req_m[ne]=(1u<<b);m->req_r[ne++]=(u8)(b1^1u);br=(dn<0);}}
     else{if((u32)((-br)&1)!=dm){ok12=0;break;}br=(br>0);}}
    if(!ok12||!d_rref_eq(ne,m->req_m,m->req_r,m->rpm,m->rpr,m->rph,sp))continue;
    u32 b12=0u,nf12=d_basis(m->rpm,m->rpr,m->rph,&b12,m->vecs,sp),na12=(nf12<=15u)?(1u<<nf12):0u,a12=b12;
    F(ia2,na12){DM(sp,64,16,16);if(ia2)a12^=m->vecs[d_ctz(ia2)];if(!d_chk(a12,m->dA[12],m->xA[12],t[24],0))continue;
     u32 t9=a13-d_S0(a12)-d_maj(a12,a11,a10);
     F(i13,ne13){DM(sp,64,16,16);u32 e13=m->e13_l[i13],a9=e13-t9;if((a9^(a9+m->dA[9]))!=m->xA[9])continue;
      u32 ds0_9=d_S0(a9+m->dA[9])-d_S0(a9);if(!d_is_sm(d_S0(m->xA[9]),ds0_9))continue;
      u32 dm12=m->dA[12]-(m->dE[12]-m->dA[8]);if(d_dmaj(a11,0u,a10,0u,a9,m->dA[9])!=dm12)continue;
      u32 dm10=0u-m->dE[10]-ds0_9;if(!d_can_s(dm10,m->xA[9]|m->xA[8],sp))continue;
      F(ie,nea){DM(sp,64,18,16);u32 e12=m->ea_e12[ie],e11=m->ea_e11[ie],e10=m->ea_e10[ie],e9=m->ea_e9[ie],ds9=m->ea_ds9[ie];
       if(d_dch(e13,m->dE[13],e12,m->dE[12],e11,m->dE[11])!=m->dCh[14])continue;
       u32 a8=d_pa(e12,a12,a11,a10,a9);if(!d_chk(a8,m->dA[8],m->xA[8],m->dA[9]-m->dE[9],0)||d_dmaj(a10,0u,a9,m->dA[9],a8,m->dA[8])!=m->dMaj[11])continue;
       u32 a7=d_pa(e11,a11,a10,a9,a8);if(d_dmaj(a9,m->dA[9],a8,m->dA[8],a7,0u)!=dm10)continue;
       u32 a6=d_pa(e10,a10,a9,a8,a7);if(B(a7^a6,30u))continue;
       t[23]=m->dS0[9]=ds0_9;t[29]=m->dS1[9]=ds9;m->dS0[8]=m->dA[9]-m->dE[9];m->dMaj[10]=dm10;m->dMaj[12]=dm12;
       m->A[8]=a8;m->A[9]=a9;m->A[10]=a10;m->A[11]=a11;m->A[12]=a12;m->A[13]=a13;m->E[9]=e9;m->E[10]=e10;m->E[11]=e11;m->E[12]=e12;m->E[13]=e13;
       u32 rm=t[17],wsub=dm->out_w11_mask&~(rm&~0x20u)&~0x800u&~((~e9)&0x1f000000u);if(d_pop(wsub)<13u)wsub=dm->out_w11_sub;while(d_pop(wsub)>13u){DM(sp,24,10,10);wsub&=(wsub-1u);}u32 cm=dm->out_w11_mask&~wsub;
       if(d_tail_match(dm,n014,n015,n016,n17,sm16,f9,a6,a7,rm,wsub,cm,sp))return 1;}}}}}}
 return 0;}
/* Top-level Stage D4 + D3 + D1 + D2 entry point (program-enforced nm/mm/ct caps). */
int p0_discover_advice_bounded(void){
 disc_mem_t *m=&DISC_MEM;dm_t *sp=&m->out_dm;*sp=(dm_t){0ULL,0ULL,0ULL,0ULL};DM(sp,64,24,24);
 if(!disc_s15_filter_bounded(&m->u.s15,sp))return 0;
 m->out_s15_piv=m->u.s15.out_s15_piv;m->out_s15_msk=m->u.s15.out_s15_msk;
 m->out_s15_xor=m->u.s15.out_s15_xor;m->out_s15_and=m->u.s15.out_s15_and;
 m->out_s15_or=m->u.s15.out_s15_or;m->out_ru4_p1=m->u.s15.out_ru4_p1;m->out_ru4_tot=m->u.s15.out_ru4_tot;
 if(!disc_w11_hint_bounded(D_DELTA16[11],&m->out_w11_base,&m->out_w11_mask,&m->out_w11_sub,sp))return 0;
 return disc_tab10_l2_bounded(m,sp);}
```
### G.ADV.1 Complete Phase-to-Ledger Coverage Map (Advice Discovery + Startup + P0..P4)

|Program Phase / Component|Exact Ledger Category / Direct Component|Literal Worst-Case Work|Budgeted Cap / Bound|Margin|
|-|---|-|---|-|
|Advice Discovery (`p0_discover_advice_bounded.c`, `2^{43}/2^{42}/2^{42}, ab=18`)|`preproc_advice_disc_*` + `preproc_wasm_ctrl_call_ret`|`nm=1.385e12, mm=6.884e11, ct=5.301e11` (`5/5` exits)|`14,186,457,687,822,071,496,704g` + ctrl|`>=6.3x`|
|Init+Epilogue (`65` startups: `1` attack + `64` `G.PRB`; `out_m0/1`)|`preproc_det_*`, `bss_init_*`, `found_output_*`|`65x` `DETM`; `256` FOUND byte stores|`65x` det (`ab=18`, `G.PRB.3`) + `256 x store[8,ab=59]` + `found_output_*`; `G.INIT` zeroes `3,110,064` (`47,728 + 64*47,849`) + `119,695` = `3,229,759` words (`bss_init_*`, `pre_mem_*` `167,821,555,353,663`).|`>20x`|
|P0a (`phase_P0a_find_core`, `L655..L677`, `CAP_P0A_OPS=2^{30}`)|`preproc_det_*` + `preproc_wasm_ctrl_call_ret`|`DETM`-metered (G.DET.M); `P0A_OPS = 104,339,392` executed|`2^{36}` / `2^{33}` / `2^{35}` shared with P1/P2|`>=3.2x`|
|P0b Pure-SSA Cert (`<=9*2^{78}` draws, `<=9*2^{74}` passes)|`preproc_p0b_*`, `ctrl`, `target_compressions`, `owr_rand256`|`6*(9*2^{78})+89*(9*2^{74})` ctrl, `7*(9*2^{78})+185*(9*2^{74})` u32, `9*2^{75}+2` H39, `9*2^{78}` rand256|`1683*2^{74}*1532 + 2673*2^{74}*154`|`>=1.2x`|
|P1/P2 (`L917..L929`)|`preproc_det_*` + `preproc_wasm_ctrl_call_ret`|`DETM`-metered (G.DET.M); `0.8 s`, executed `nm = 21,634,028,813`, `mm = 2,541,660,325`, `ct = 8,467,792,165`|shared caps|`>=2.0x`|
|Online P4 (`S0a..S11` `31` sites, `CAP+1`, `0` addr-mem)|`owr_*/int*`, `wasm_*`, `target_compressions`, `am_online_stack_fixed`|`B_win_nonH=68,918,239,010, H=49,986, stk=2,572,068,345`|Exact (`0` undercounts)|Exact|
### G.BR Exhibited 32-Bit PC Control Circuits (Online 96g/96g/192g & Offline preproc_wasm_ctrl_call_ret 288g)
Non-recursive Sec 4.2 (`.o` `609a91d1..`, `0` indirect jmps, fixed `LR_f`), `G.ADV`, & `G.PRB` (`.o` `da665379..`, `nm -u` EMPTY, `0` indirect jmps) use 32b `PC[0..31]` muxes (data selects in `int*_select`/`wasm_sret_outptr_mux`: `S4c=40, S11=96+24, S3a_fast=40, S3d_slow=40, S0b=81+96+8`; `3` `PLT32` -> `independent_uniform_random256`, `k=3, 2,313g`). Over `{AND,XOR,OR}=1g`:
1. **Exhibited Circuit `wasm_branch_if` (`3w = 96g` at 32b `PC[0..31]`; charged `96g`):** `d_j = T_j ^ F_j; m_j = c & d_j; PC'_j = F_j ^ m_j` for `j = 0..31` (`32 x 3 = 96 <= 192g`).
2. **Exhibited Circuit `wasm_branch_join_ret` (`3w = 96g` at 32b `PC[0..31]`; charged `96g`):** `d_j = src_j ^ PC_j; m_j = en & d_j; PC'_j = PC_j ^ m_j` for `j = 0..31` (`src` = target or fixed `LR_f`, `32 x 3 = 96g`).
3. **Exhibited Circuit `wasm_call_overhead` (`192g` at 32b `PC`+`LR_f`; charged `192g`):** `LR_f <- R` (`32 x 3 = 96g`) + `PC <- E_f` (`32 x 3 = 96g`) = **`192g` exact** (`96 + 96`; `G_WIN * 1,463,337 * 192`).
4. **Zero 256b Narrow Branches & `preproc_wasm_ctrl_call_ret`:** Online `branch_if` tests 1b wires (`owr_cbranch256=G_WIN+2` outer only). `preproc_wasm_ctrl_call_ret` (`288g/slot`) bills `130*2^{35}` `DETM`+`dt_m` slots (`dm_*` at `18,708,877,541,376`), `2^{42}` disc, `1+27*2^74 + 9*2^78` P0b, `32,768*675,299,018` probe-win slots, & `4,390,912` `G.PRB` `u128` slots (`22,128,202,612,737`) = **`930,268,418,202,383,138,288,566,560g`**. Zero `[,],->,*` in `P0b/P4`.
### G.3 Declarative Exact-Arithmetic Reference Summary (Decimal Precision 80)

|Quantity|Exact Closed-Form Definition|Exact Evaluated Value|
|-|---|-|
|`D_DENOM` / `N_COMP`|Canonical `collision-gates-v3` SHA-256 R=39|D = 59,073, N = 67,133|
|`win_nonH` / `H_win` / `B_win_eff`|`sum(31 sites) + on_mux`; `49,152+2*417`; `+stack+outer`|`68,918,239,010` ; `49,986` ; **`74,846,021,320` (`incl. G.STK.3 stack 2,572,068,345`)**|
|Online narrow ctrl / calls|`win_br_if (96g)`, `win_br_join_ret (96g)`, `win_call (192g)`|`69,702,379` / `21,464,961` / `1,463,337`|
|`CAP_DET_NM` / `CAP_DET_MM` / `CAP_DET_CT`|`2^{36}` / `2^{33}` / `2^{35}` (program-enforced by `DETM`; `CAP_DET_MM` in 64-bit limb accesses)|`68,719,476,736` / `8,589,934,592` / `34,359,738,368`|
|`preproc_det_nonmem_ops` / `_mem_ops` (`65` starts)|`65 * 2^{36} * 50,099` (`4,466,765,987,840`) ; `558,345,748,480 * 806,381,707` (`65*2^{33}, ab=18`)|`223,780,509,224,796,160` ; `450,239,797,755,495,055,360`|
|`B_preproc_p0b`|`(6*(9*2^{78})+91*(9*2^{74}))*1,532 + (7*(9*2^{78})+185*(9*2^{74}))*154 + (9*2^{75}+2)*67,133`|`79,305,382,650,992,222,032,078,441,594` gates|
|`preproc_advice_disc_nonmem` / `_mem`|`2^{43} * 50,099` ; `17,592,186,044,416 * 806,381,707` (`4*2^{42}, ab=18, G.ADV`)|`440,675,464,319,598,592` ; `14,186,017,012,357,751,898,112` gates|
|`B_preproc` & `preprocessing_log2`|`65x B_det + B_p0b + B_disc + ctrl(930,268,418,202,383,138,288,566,560) + off_mux(7,077,996,221,320,620,568,467,510,930) + dm/pre_mem/bss(ab=18) + G.PRB`|`87,313,819,996,353,752,413,806,332,575` (**`80.289985417873`**)|
|Primary `CE18`-disjoint `S_LB` & `ded`|`350.1992259069 * (3701071975710601917/2^{137})`; `ded = 2^{-94}`|`S_LB = 7.439321e-21`, `ded = 2^{-94}`|
|Primary `CE18`-disjoint `G_WIN`|`ceil(0.4960 / (S_LB - 2^{-94}))`|**`66,672,750,631,249,480,280`**|
|`B_total` & `time_log2`|`B_preproc + 453,937,478,165,844,653,017,856 + 10,889,777,109,497,401,904,437,840 + 4,085 + G_WIN * 74,846,021,320`|`5,077,515,278,920,483,474,936,163,361,956` (**`86.151754262318`**)|
|Fresh-coin `Pr_coins[success \| H]`|`(1 - 7.297e-4)*(1 - exp(-0.4960))` (`- 0.001` prep)|**`0.390753 > 0.39`** (`0.390038 > 0.39`)|
|Conditional Object+Stack+Out (`<= 1 MiB`)|`937,538` (SysV `.o`) + `2,808` (stack) + `256` (outputs)|**`940,602 B` (`107,974 B` headroom)**|
### G.DET.M Program-Enforced Meter `DETM` for init / P0a / P0b wrapper / P1 / P2 (`CAP_DET_NM = 2^{36}`, `CAP_DET_MM = 2^{33}`, `CAP_DET_CT = 2^{35}`)
1. **Meter (`dt_m`, copy of `d_m`):** Meters every basic block of `startup_init_advice_and_lanes`, `phase_P0a_find_core`, `phase_P0b_certify` wrapper, & `phase_P1_P2_build_k4` (`nm<=2^{36}, mm<=2^{33}, ct<=2^{35}`).
2. **Executed (`DETM`):** `P0A_OPS=104,339,392<2^{30}`; post-`P1/P2`: `nm=21,634,028,312<2^{36}`, `mm=278,348,895<2^{33}`, `ct=1,254,011,488<2^{35}`.
3. **Pricing (`65` startups = `1` attack + `64` `G.PRB`, `ab=18` `G.PRB.3`):** `dt_m < 2^{34}/start` (`N_DM+65*N_DT = 18,708,877,541,376` in `dm_*`: `4x=74,835,510,165,504` @ `402,665,658g/806,381,707g`, `3x=56,126,632,624,128`, `2x=37,417,755,082,752`, `pre_mem_*` `167,821,555,353,663`); `preproc_det_nonmem_ops = 65*2^{36}*50,099`, `preproc_det_mem_ops = 558,345,748,480*806,381,707`, ctrl `130*2^{35}*288g`.
### G.STK Path-Invariant Static Stack Remapping & Output-Pointer Muxes (gcc-13 objdump CFG Proof)
Sec 4.2 `.o` (`609a91d1..`, H.3) over **18** `NOINLINE` online fns: (R1) `find_sha256_r39_collision` (`and $-32,%rsp`, 8p, `sub $0x120,%rsp`, `call`) fixes `RSP_0=24 mod 32`; `push_s1_all8` (`1-off`, 7p+`call`) shifts `%rsp` by `-64 B=-8` `u64` slots (`0 mod 32`), so `and $-32,%rsp` subtracts identical deltas on `PSP=0` & `PSP=1`, mapping all online stack ops onto `60` fixed `u64` regs `S0..S63` (`PSP=1`: `S_k->S_{{k+8}}`; `G.STK.3` `stk_frame_circuit_d40.c` -> `am_online_stack_fixed = G_WIN*2,572,068,345 + 744,343,778,361,344`). (R2) `0` indexed `D(%rip)`; **`wasm_sret_outptr_mux`:** `G_WIN*227,377,152 + 7,077,996,221,320,620,568,467,510,930`.

|Online function|Frame B|Entry %rsp|Abs [RSP_0-hi..lo]|Stack ops|32-B words|Ptr ops|
|:---|---:|---:|:---|---:|---:|---:|
|s15_filter_3coset_fast_256 + s15_filter_64 (2)|8|RSP_0-{120,184}|[0..0]|0|0|0|
|eval_stage2_2s_fast/slow_half_4blk (2)|32 / 8|RSP_0-{176,240}|[0..0]|0|0|0|
|s1_v5_8blk + roll_bp_limbs (2)|8|RSP_0-80 / -144|[0..0]|0|0|0|
|push_s1_all8|64|RSP_0-80|[0..0]|0|0|0|
|drain_limb_64|16|RSP_0-{120,184}|[0..0]|0|0|0|
|flush_fast256_v51 + flush_slow64_v51 (2)|32|RSP_0-{80,144}|[0..0]|0|0|0|
|finish_s2_4s_1blk + finish_s2_2s_1blk (2)|40|RSP_0-{176..280}|[0..0]|0|0|0|
|process_s2_stream_v51|16|RSP_0-{176,240}|[0..0]|0|0|0|
|handle_true_claw|32|RSP_0-{136,200}|[0..0]|0|0|0|
|stage3_check_y|16|RSP_0-{192,256}|[0..0]|0|0|0|
|test_verified_good_pair|192|RSP_0-{208,272}|[-464..-288]|45|7|0|
|compress39_ver_reg|64|RSP_0-{408,472}|[-576..-488]|17|4|0|
|run_r39_v51_online_window|80|RSP_0-0|[-64..-64]|4|1|67|
|**Total (18 NOINLINE + 3 inlined; 0 dynamic stack indexing)**|--|1<=|E_f|<=2 DAG|--|**66**|**11**|**67**|
### G.STK.2 Exhibited 771*k Destination-Selection & Enabled-Update Boolean Circuits (`wasm_sret_outptr_mux`)
Over `G.BR`'s `{AND,XOR,OR}=1g` basis (`0` dynamic addresses):
1. **Destinations (`wasm_sret_outptr_mux`):** `void` `compress39_cv/ver_reg` (`0` mux); fixed-`.bss` `compress39_reg` (`9*2^{75}+130`) & `p0b_bwd8_reg` (`9*2^{74}+65`) @ `k=2` (`1,542g`); `rand256` (`G_WIN*98,304 + 9*2^{78} + 32,768*98,304`) @ `k=3` (`2,313g`).
2. **256-Bit Update (`768*k` g):** `d_{s,b}=RET_{f,b}^D_{f,s,b}; m_{s,b}=en_s&d_{s,b}; D'_{f,s,b}=D_{f,s,b}^m_{s,b}` (`3g/bit x 256 = 768g` per dest).
3. **Latch & Decode (`<=771*k`):** `k=2`: 1b FF + `en_0/1` (`1,542g`); `k=3`: 2b FF + `en_0/1/2` (`2,313g`).
### G.STK.3 Exhibited Boolean Stack Selection, Write-Enable, Update & Read-Mux Circuit (`stk_frame_circuit_d40.c`, `am_online_stack_fixed`)
Freestanding **`stk_frame_circuit_d40.c`** (`28`L, `7245 B`, `4939df0809005d4649a719998b33710e235d5de476c41e50b1068fbd2266e81c` -> `.o` `30,048 B` `0c3d43015422cf4401c3a56c79e9c662a0ba3a9a87a1df7bc5f14ea5c4dca7a0`, **`nm -u` EMPTY**, `0` ind jmps/`[,],->`, `stk.elf` `0x0036a0<=0x100000`, `main()==0`) prices all stack write-enables, selection, updates, pop restores & read muxes (`{XOR,AND,OR}=1g, ~=0g`; `PSP` `2g`, `W1=193g,P1=192g`, `W2=387g,M2=192g,P2=384g`): `stk_measure_cap1_window() = 2,572,068,345` g/win (`>= H.4 896,622,912`), `stk_measure_prb_upper() = 633,045,185,081,067 <= 32,768*22,715,568,384 + 33,554,432 = 744,343,778,361,344`g.

|Online Function Group (`stk_frame_circuit_d40.c`)|CAP+1 Calls/Win|Offsets & Slots `S_k` (`+8` on `PSP=1`)|Writes (`W1/W2`)|Reads/Pops (`M2/P1/P2`)|Gates/Call|Total Gates/Win|
|:---|---:|:---|---:|---:|---:|---:|
|6 `0`-push leaves (`s1,rand256,roll_bp` `1-off`; `s15_fast,s15_64,eval_2s_slw` `2-off`)|`177,453` + `40,450`|`S10,S18` / `(S12,S20),(S16,S24)`|`1` ret-PC|`1` ret-PC (`0g` / `192g`)|`193` / `579`|`57,668,979`|
|`push_s1_all8` (`7`p+`PSP`) + 7 `1`-push (`+16` unw) + 2 `4`-push `finish_s2_*_1blk`|`49,152` + `878,002` + `317,024`|`S10..17`; `(S10..32)`|`8` / `2` / `5` (+`1g` `eb`)|`7` `P1`+`2g`; `1` `P2`+`M2`; `4` `P2`+`M2`|`2,891` / `1,351` / `3,664`|`2,489,855,070`|
|`test_verified_good_pair` (`f_tv`, `192 B` `.su`, `W#1..19, R#1..26`)|`417`|`2-off`: `S20..26,S28..42` (`+8`: `S28..50`)|`1+6+19 = 26` `W2` (+`1g`)|`26` `M2` + `6` `P2` + `1` `M2`|`17,551`|`7,318,767`|
|`compress39_ver_reg` (`f_cv`, `64 B` `.su`, `W#20..23, R#27..39`)|`834`|`2-off`: `S44..50,S52..55` (`+8`: `S52..63`)|`1+6+4 = 11` `W2` (+`1g`)|`13` `M2` + `6` `P2` + `1` `M2`|`9,250`|`7,714,500`|
|`run_r39_v51_online_window` (`f_wn`, `0x7f7d8`, `W#24` `0x7fc5e`)|`1` (`49,153` loop)|`1-off`: `S0..S6, S8`|`1+6+49,153` `W1` (+`1g`)|`49,153` (`0g`) + `6` `P1` + `S0`|`9,489,033`|`9,489,033`|
|`find_sha256_r39_collision` + `8x store_u256_be` + `56x store_u32_be` (`0x86c4f`)|`1` (1/win)|`1-off`: `U0..U16`|`11+40+56 = 107` `W1` (+`1g`)|`7` `P1` (`192g`) + fixed `0g`|`21,996`|`21,996`|
|**Total Exhibited Boolean Stack Circuit (`am_online_stack_fixed`, +`G.PRB`)**|**1,463,334 frames (1,463,337 calls)**|**`60` `S_k` + `17` `U_k` (`0` dyn addr)**|**`24` `W#` + `40` `P#` + `PC`s**|**`42` `R#` + `40` pops + `PC`s**|**`main()==0`**|**`G_WIN*2,572,068,345 + 744,343,778,361,344`**|
```c
/* stk_frame_circuit_d40.c -- Boolean Stack Selection, Write-Enable, Update & Read-Mux Circuit (nm -u EMPTY, 0 ind jmps) */
#include <stdint.h>
typedef uint8_t u8;typedef uint32_t u32;typedef uint64_t u64;
static u64 SG,LA,R0,R1,R2,R3,R4,R5,R6,R7,S0,S1,S2,S3,S4,S5,S6,S8,S10,S11,S12,S13,S14,S15,S16,S17,S18,S19,S20,S21,S22,S23,S24,S25,S26,S27,S28,S29,S30,S31,S32,S33,S34,S35,S36,S37,S38,S39,S40,S41,S42,S43,S44,S45,S46,S47,S48,S49,S50,S52,S53,S54,S55,S56,S57,S58,S60,S61,S62,S63,U0,U1,U2,U3,U4,U5,U6,U7,U8,U9,U10,U11,U12,U13,U14,U15,U16;static u8 PSP;
static inline u8 gn(u8 a){return(u8)((~a)&1u);}static inline u8 ga(u8 a,u8 b){SG+=1ULL;return(u8)((a&b)&1u);}static inline u8 go(u8 a,u8 b){SG+=1ULL;return(u8)((a|b)&1u);}
static inline u64 gx(u64 a,u64 b){SG+=64ULL;return a^b;}static inline u64 gn6(u64 a,u64 b){SG+=64ULL;return a&b;}static inline u64 gs(u8 s,u64 t,u64 f){return gx(f,gn6(0ULL-(u64)(s&1u),gx(t,f)));}
#define W1(S,p,c,v) do{u8 _w=ga((p),(c));(S)=gs(_w,(v),(S));}while(0)
#define P1(R,S,b) do{(R)=gs((b),(S),(R));}while(0)
#define W2(A,B,p,c,v) do{u8 _e=ga((p),(c)),_x=ga(_e,gn(PSP)),_y=ga(_e,PSP);(A)=gs(_x,(v),(A));(B)=gs(_y,(v),(B));}while(0)
#define M2(A,B) gs(PSP,(B),(A))
#define P2(R,A,B,b) do{u64 _q=M2(A,B);(R)=gs((b),_q,(R));}while(0)
#define G(A,B) W2(S##A,S##B,b,cw,++v);
#define H(A,B) a^=M2(S##A,S##B);
u64 f_s1(u8 e,u64 r){W1(S10,e,1u,r);return S10;}u64 f_rl(u8 e,u64 r){W1(S18,e,1u,r);return S18;}u64 f_15(u8 e,u64 r){W2(S12,S20,e,1u,r);return M2(S12,S20);}u64 f_2s(u8 e,u64 r){W2(S16,S24,e,1u,r);return M2(S16,S24);}
u8 f_ph(u8 e,u64 r){u8 b=ga(e,1u);W1(S10,e,1u,r);W1(S11,b,1u,R0);W1(S12,b,1u,R5);W1(S13,b,1u,R4);W1(S14,b,1u,R3);W1(S15,b,1u,R2);W1(S16,b,1u,R1);W1(S17,b,1u,R6);PSP=go(PSP,b);return b;}
u64 f_pe(u8 b){PSP=ga(gn(b),PSP);P1(R6,S17,b);P1(R1,S16,b);P1(R2,S15,b);P1(R3,S14,b);P1(R4,S13,b);P1(R5,S12,b);P1(R0,S11,b);return S10;}
u64 f_fl(u8 e,u8 d,u64 r){u8 b=ga(e,d);W2(S10,S18,e,1u,r);W2(S11,S19,b,1u,R0);P2(R0,S11,S19,b);return M2(S10,S18);}u64 f_dr(u8 e,u64 r){u8 b=ga(e,1u);W2(S12,S20,e,1u,r);W2(S13,S21,b,1u,R6);P2(R6,S13,S21,b);return M2(S12,S20);}
u64 f_cl(u8 e,u8 d,u64 r){u8 b=ga(e,d);W2(S14,S22,e,1u,r);W2(S15,S23,b,1u,R0);P2(R0,S15,S23,b);return M2(S14,S22);}u64 f_2f(u8 e,u8 d,u64 r){u8 b=ga(e,d);W2(S16,S24,e,1u,r);W2(S17,S25,b,1u,R0);P2(R0,S17,S25,b);return M2(S16,S24);}
u64 f_4b(u8 e,u64 r){u8 b=ga(e,1u);W2(S16,S24,e,1u,r);W2(S17,S25,b,1u,R3);W2(S18,S26,b,1u,R2);W2(S19,S27,b,1u,R0);W2(S20,S28,b,1u,R1);P2(R1,S20,S28,b);P2(R0,S19,S27,b);P2(R2,S18,S26,b);P2(R3,S17,S25,b);return M2(S16,S24);}
u64 f_2b(u8 e,u64 r){u8 b=ga(e,1u);W2(S20,S28,e,1u,r);W2(S21,S29,b,1u,R3);W2(S22,S30,b,1u,R2);W2(S23,S31,b,1u,R0);W2(S24,S32,b,1u,R1);P2(R1,S24,S32,b);P2(R0,S23,S31,b);P2(R2,S22,S30,b);P2(R3,S21,S29,b);return M2(S20,S28);}
u64 f_3y(u8 e,u8 d,u64 r){u8 b=ga(e,d);W2(S18,S26,e,1u,r);W2(S19,S27,b,1u,R6);P2(R6,S19,S27,b);return M2(S18,S26);}
u64 f_cv(u8 e,u64 r,u64 v){u8 b=ga(e,1u),cw=1u;u64 a=0ULL;W2(S44,S52,e,1u,r);W2(S45,S53,b,1u,R0);W2(S46,S54,b,1u,R5);W2(S47,S55,b,1u,R4);W2(S48,S56,b,1u,R3);W2(S49,S57,b,1u,R2);W2(S50,S58,b,1u,R1);G(52,60)G(54,62)G(53,61)G(55,63)H(52,60)H(53,61)H(52,60)H(54,62)H(52,60)H(53,61)H(53,61)H(52,60)H(52,60)H(52,60)H(54,62)H(53,61)H(55,63)LA^=a;P2(R1,S50,S58,b);P2(R2,S49,S57,b);P2(R3,S48,S56,b);P2(R4,S47,S55,b);P2(R5,S46,S54,b);P2(R0,S45,S53,b);return M2(S44,S52);}
u64 f_tv(u8 e,u8 d,u8 cw,u64 r,u64 v,u8 dc){u8 b=ga(e,d);u64 a=0ULL;W2(S20,S28,e,1u,r);W2(S21,S29,b,1u,R0);W2(S22,S30,b,1u,R5);W2(S23,S31,b,1u,R4);W2(S24,S32,b,1u,R3);W2(S25,S33,b,1u,R2);W2(S26,S34,b,1u,R1);G(42,50)G(28,36)H(28,36)G(28,36)H(28,36)G(28,36)G(29,37)H(29,37)G(29,37)H(29,37)G(29,37)G(41,49)G(31,39)H(31,39)G(40,48)G(30,38)G(35,43)G(39,47)H(35,43)G(38,46)G(34,42)G(37,45)G(33,41)H(33,41)G(36,44)G(32,40)H(42,50)H(40,48)H(28,36)H(29,37)H(30,38)H(31,39)H(41,49)H(38,46)H(39,47)H(34,42)H(35,43)H(28,36)H(29,37)H(30,38)H(31,39)H(32,40)H(36,44)H(37,45)H(33,41)if(dc&&(f_cv(b,0x461ULL,v)!=0x461ULL||f_cv(b,0x4a6ULL,v^9ULL)!=0x4a6ULL)){return 0ULL;}LA^=a;P2(R1,S26,S34,b);P2(R2,S25,S33,b);P2(R3,S24,S32,b);P2(R4,S23,S31,b);P2(R5,S22,S30,b);P2(R0,S21,S29,b);return M2(S20,S28);}
u64 f_wn(u8 e,u64 r,u32 n){u8 b=ga(e,1u);W1(S0,e,1u,r);W1(S1,b,1u,R0);W1(S2,b,1u,R5);W1(S3,b,1u,R4);W1(S4,b,1u,R3);W1(S5,b,1u,R2);W1(S6,b,1u,R1);for(u32 i=0u;i<n;i++){W1(S8,b,1u,i);LA^=S8;}P1(R1,S6,b);P1(R2,S5,b);P1(R3,S4,b);P1(R4,S3,b);P1(R5,S2,b);P1(R0,S1,b);return S0;}
u64 f_wr(u8 e,u64 r){u8 b=ga(e,1u);W1(U0,e,1u,r);W1(U1,b,1u,R7);W1(U2,b,1u,R0);W1(U3,b,1u,R5);W1(U4,b,1u,R4);W1(U5,b,1u,R3);W1(U6,b,1u,R2);W1(U7,b,1u,R7);W1(U8,b,1u,R1);W1(U9,b,1u,1ULL);W1(U10,b,1u,2ULL);for(u32 k=0u;k<8u;k++){W1(U11,b,1u,k);W1(U12,b,1u,k);W1(U13,b,1u,k);W1(U14,b,1u,k);W1(U15,b,1u,k);for(u32 j=0u;j<7u;j++)W1(U16,b,1u,j);}P1(R1,U8,b);P1(R7,U7,b);P1(R2,U6,b);P1(R3,U5,b);P1(R4,U4,b);P1(R5,U3,b);P1(R0,U2,b);return U0;}
u64 stk_measure_cap1_window(void){SG=0ULL;PSP=0u;f_wn(1u,1ULL,49153u);u64 gb=SG,g=SG;f_s1(1u,1ULL);u64 c1=SG-g;g=SG;{u8 b=f_ph(1u,1ULL);f_pe(b);}u64 cp=SG-g;g=SG;f_rl(1u,1ULL);u64 cr=SG-g;g=SG;f_fl(1u,1u,1ULL);u64 cf=SG-g;g=SG;f_15(1u,1ULL);u64 c5=SG-g;g=SG;f_dr(1u,1ULL);u64 cd=SG-g;g=SG;f_cl(1u,1u,1ULL);u64 cc=SG-g;g=SG;f_2f(1u,1u,1ULL);u64 c2=SG-g;g=SG;f_2s(1u,1ULL);u64 cs=SG-g;g=SG;f_4b(1u,1ULL);u64 f4=SG-g;g=SG;f_2b(1u,1ULL);u64 f2=SG-g;g=SG;f_3y(1u,1u,1ULL);u64 cy=SG-g;g=SG;f_tv(1u,1u,1u,1ULL,5ULL,0u);u64 ct=SG-g;g=SG;f_cv(1u,1ULL,5ULL);u64 cv=SG-g;g=SG;f_wr(1u,1ULL);u64 cw=SG-g;return gb+(49152ULL+98304ULL)*c1+49152ULL*cp+29997ULL*cr+(9999ULL+9271ULL+16ULL)*cf+(9998ULL+27810ULL)*c5+147801ULL*cd+149385ULL*cc+(8686ULL+260228ULL)*c2+2642ULL*cs+282280ULL*f4+34744ULL*f2+292616ULL*cy+417ULL*ct+834ULL*cv+cw;}
u64 stk_measure_prb_upper(void){u64 c1=193ULL,p1=385ULL,c2=579ULL,p2=771ULL,rn=1ULL+c1+p1+4ULL*c1,ce=1ULL+c2+4ULL*p2+15ULL*c2,tv=1ULL+c2+6ULL*p2+23ULL*387ULL+32ULL*192ULL+c1,cv=1ULL+c2+6ULL*p2+4ULL*387ULL+13ULL*192ULL;u64 gw=1ULL+c1+6ULL*p1+49153ULL*c1+49152ULL*c1+98304ULL*rn+49152ULL*(1ULL+c1+7ULL*p1+2ULL)+393222ULL*c1+131074ULL*(1ULL+c2+p2)+262144ULL*c2+983040ULL*(1ULL+c2+p2)+597537ULL*(1ULL+c2+p2)+1172053ULL*(1ULL+c2+p2)+131074ULL*c2+(1255388ULL+524296ULL)*(1ULL+c2+4ULL*p2)+1170461ULL*(1ULL+c2+p2)+131074ULL*(tv+ce+2ULL*cv)+16ULL*(1ULL+c2+p2);return 32768ULL*gw+65ULL*(1ULL+c1+6ULL*p1+35ULL*c1)+32768ULL*30ULL*c1+4390912ULL*(1ULL+c1+6ULL*p1+3ULL*c1);}
int main(void){R0=17ULL;R1=34ULL;R2=51ULL;R3=68ULL;R4=85ULL;R5=102ULL;R6=119ULL;R7=136ULL;S0=9ULL;S8=8ULL;PSP=0u;if(f_fl(0u,1u,99ULL)==99ULL&&S10==99ULL){return 1;}if(f_fl(1u,0u,91ULL)!=91ULL||R0!=17ULL||f_fl(1u,1u,92ULL)!=92ULL||f_15(1u,93ULL)!=93ULL||f_dr(1u,94ULL)!=94ULL||f_cl(1u,1u,95ULL)!=95ULL||f_2f(1u,1u,96ULL)!=96ULL||f_4b(1u,97ULL)!=97ULL||f_2b(1u,98ULL)!=98ULL||f_3y(1u,1u,99ULL)!=99ULL||f_tv(1u,1u,1u,90ULL,50ULL,1u)!=90ULL){return 2;}u8 b=f_ph(1u,80ULL);if(PSP!=1u){return 3;}R0=1ULL;R1=2ULL;R2=3ULL;R3=4ULL;R4=5ULL;R5=6ULL;R6=7ULL;if(f_rl(1u,81ULL)!=81ULL||f_fl(1u,1u,82ULL)!=82ULL||f_dr(1u,83ULL)!=83ULL||f_tv(1u,1u,1u,84ULL,70ULL,1u)!=84ULL){return 4;}if(f_pe(b)!=80ULL||PSP!=0u||R0!=17ULL||R1!=34ULL||R2!=51ULL||R3!=68ULL||R4!=85ULL||R5!=102ULL||R6!=119ULL||S0!=9ULL||S8!=8ULL){return 5;}if(stk_measure_cap1_window()!=2572068345ULL||stk_measure_prb_upper()>744343778361344ULL){return 6;}return 0;}
```
### G.STK.4 Complete In-Package gcc-13 -fno-jump-tables objdump Stack-Frame, Push, Call & Write Inventory
Disassembly (`609a91d1..`, H.3) over **18** `NOINLINE` online fns + wrapper: 5 leaves (`0` stk/call); `push_s1_all8` (`7` pushes) + 7 1-push helpers + 2 4-push `finish_s2_*_1blk`; `test_verified_good_pair` (`W#1-19`), `compress39_ver_reg` (`W#20-23`), `run_r39_v51_online_window` (`0x7f7d8, W#24 0x7fc5e`) = **165** stk insns + **141** call PCs (`772,110,144` CFG, `896,622,912` H.4) + wrapper (`104,832`), billed by `G.STK.3` Boolean circuit at `2,572,068,345` g/win.
```text
# Leaves (5 fns, 0 stk/call;Frame=8B): s15_filter_3coset_fast_256(E={-120,-184},c=9998) s15_filter_64(E={-120,-184},c=27810) eval_stage2_2s_slow_half_4blk(E={-176,-240},c=2642,gc=7926) s1_v5_8blk(E=-80,c=49152) roll_bp_limbs(E=-144,c=29997)
# push_s1_all8 (ins=10697,E=RSP_0-80,calls=49152,gc=3153088)
73840: push %rbp ;P#1(64b);73841: mov %rsp,%rbp;73844: push %r15 ;P#2(64b);73846: push %r14 ;P#3(64b);73848: push %r13 ;P#4(64b);7384d: push %r12 ;P#5(64b);7384f: push %rbx ;P#6(64b);73850: push %rcx ;P#7(64b);7f189: pop %rdx;7f18a: pop %rbx;7f18b: pop %r12;7f18d: pop %r13;7f18f: pop %r14;7f191: pop %r15;7f193: pop %rbp
# call_pcs(48): flush_fast256_v51=[74b8e,755f3,76045,76bac,77710,78270,78cca,79738,7a19f,7ac02,7b6a7,7c15d,7cc13,7d6c9,7e176,7ec36];flush_slow64_v51=[74fb2,75a18,7656b,770d6,77c36,78699,790f3,79b65,7a5c4,7b070,7bb12,7c5cf,7d081,7db3b,7e5e5,7f067];roll_bp_limbs=[74b98,755fd,7614d,76cb4,77818,7827a,78cd4,79742,7a1a9,7ac4e,7b6f3,7c1a9,7cc5f,7d715,7e1c2,7ec40]
# drain_limb_64 (ins=12574,E=RSP_0-{120,184},calls=147801,gc=2364816)
5ea8e: push %rcx ;P#8(64b);6ce3d: pop %rdx
# call_pcs(16): handle_true_claw=[60302,60330,61f72,61fa0,63be2,63c10,65852,65880,674c2,674f0,69132,69160,6ada2,6add0,6ca12,6ca3c]
# flush_fast256_v51 (ins=2529,E=RSP_0-{80,144},calls=9999,gc=9999)
6ce56: push %rbp ;P#9(64b);6ce63: mov %rsp,%rbp;6ce66: and $-32,%rsp;71362: leave
# call_pcs(13): drain_limb_64=[6e40c,6e735,6ea5e,6ed87,6f63c,6f965,6fc8e,6ffb7,7087c,70ba5,70ece,711f7];s15_filter_3coset_fast_256=[6db69]
# flush_slow64_v51 (ins=1501,E=RSP_0-{80,144},calls=9271,gc=9271)
7137c: push %rbp ;P#10(64b);71385: mov %rsp,%rbp;71388: and $-32,%rsp;7383d: leave
# call_pcs(6): drain_limb_64=[721eb,72c8e,736fc];s15_filter_64=[71a32,724db,72f39]
# process_s2_stream_v51 (ins=1462,E=RSP_0-{176,240},calls=260228,gc=552844)
42219: push %rcx ;P#11(64b);44255: pop %rdx
# call_pcs(16): stage3_check_y=[423a4,425e5,427b6,4299d,42bb0,42def,42fc0,431a7,433ba,435f9,437ca,439b1,43bc4,43e03,43fd4,441bb]
# handle_true_claw (ins=16146,E=RSP_0-{136,200},calls=149385,gc=149385)
45b88: push %rbp ;P#12(64b);45bb3: mov %rsp,%rbp;45bb6: and $-32,%rsp;5e05c: leave
# call_pcs(27): eval_stage2_2s_fast_half_4blk=[5bc1a,5bc4a];eval_stage2_2s_slow_half_4blk=[5bc8b,5bcaf];finish_s2_4s_1blk=[5290c,52be1,52eb6,5b2ad,5b582,5b857,5bb2c];process_s2_stream_v51=[5bea1,5c0d2,5c303,5c534,5c765,5c996,5cbc7,5cdf8,5d029,5d25a,5d48b,5d6bc,5d932,5db65,5dd98,5dfce]
# eval_stage2_2s_fast_half_4blk (ins=4123,E=RSP_0-{176,240},calls=8686,gc=8686)
38841: push %rbp ;P#13(64b);3884c: mov %rsp,%rbp;3884f: and $-32,%rsp;3f603: leave
# call_pcs(4): finish_s2_2s_1blk=[3f003,3f1a0,3f33d,3f4da]
# finish_s2_4s_1blk (ins=1881,E=RSP_0-{176,240},calls=282280,gc=282280)
35a09: push %r13 ;P#14(64b);35a0b: push %r12 ;P#15(64b);35a0d: push %rbp ;P#16(64b);35a0e: push %rbx ;P#17(64b);37829: pop %rbx;3782a: pop %rbp;3782b: pop %r12;3782d: pop %r13
# finish_s2_2s_1blk (ins=1016,E=RSP_0-{216,280},calls=34744,gc=34744)
37836: push %r13 ;P#18(64b);37838: push %r12 ;P#19(64b);3783a: push %rbp ;P#20(64b);3783b: push %rbx ;P#21(64b);38834: pop %rbx;38835: pop %rbp;38836: pop %r12;38838: pop %r13
# stage3_check_y (ins=1397,E=RSP_0-{192,256},calls=292616,gc=198680)
41cd5: push %rcx ;P#22(64b);421fd: pop %rdx
# call_pcs(1): test_verified_good_pair=[42199]
# test_verified_good_pair (ins=1062,E=RSP_0-{208,272},calls=417,gc=417)
3f64d: push %rbp ;P#23(64b);3f64e: mov %rsp,%rbp;3f651: push %r15 ;P#24(64b);3f653: push %r14 ;P#25(64b);3f655: push %r13 ;P#26(64b);3f657: push %r12 ;P#27(64b);3f659: push %rbx ;P#28(64b);3f65a: and $-32,%rsp;3f65e: add $-128,%rsp;3f6e9: mov %rax,0x8(%rsp) ;W#1(64b);3f8a6: mov %rdi,0x78(%rsp) ;W#2(64b);3f8bc: cmove 0x78(%rsp),%rdi ;R#1;3f8d3: mov %rdi,0x78(%rsp) ;W#3(64b);3f8f0: cmove 0x78(%rsp),%rdi ;R#2;3f8ff: mov %rdi,0x78(%rsp) ;W#4(64b);3f91a: mov %rdi,0x70(%rsp) ;W#5(64b);3f930: cmove 0x70(%rsp),%rdi ;R#3;3f940: mov %rdi,0x70(%rsp) ;W#6(64b);3f95d: cmove 0x70(%rsp),%rdi ;R#4;3f974: mov %rdi,0x70(%rsp) ;W#7(64b);4029b: mov %rdx,0x10(%rsp) ;W#8(64b);402a0: mov %rsi,0x60(%rsp) ;W#9(64b);402b5: vmovq 0x60(%rsp),%xmm4 ;R#5;402ce: mov %rcx,0x18(%rsp) ;W#10(64b);402d6: mov %rdi,0x68(%rsp) ;W#11(64b);4031d: mov %rdi,0x40(%rsp) ;W#12(64b);40335: mov %r11,0x20(%rsp) ;W#13(64b);4033e: vmovq 0x40(%rsp),%xmm6 ;R#6;40367: mov %rdi,0x28(%rsp) ;W#14(64b);40377: mov %r8,0x48(%rsp) ;W#15(64b);403c9: mov %r10,0x30(%rsp) ;W#16(64b);403ea: mov %r8,0x50(%rsp) ;W#17(64b);403fc: vmovq 0x50(%rsp),%xmm2 ;R#7;40424: mov %rsi,0x38(%rsp) ;W#18(64b);40443: mov %r8,0x58(%rsp) ;W#19(64b);404ad: mov 0x8(%rsp),%rax ;R#8;40600: mov 0x18(%rsp),%rcx ;R#9;40694: mov 0x78(%rsp),%r8 ;R#10;406b2: mov 0x70(%rsp),%r8 ;R#11;406d0: mov 0x68(%rsp),%r8 ;R#12;4070a: mov 0x60(%rsp),%r8 ;R#13;40717: mov 0x10(%rsp),%rdx ;R#14;4071c: mov 0x28(%rsp),%rdi ;R#15;4072f: mov 0x20(%rsp),%r11 ;R#16;40753: mov 0x48(%rsp),%r8 ;R#17;4078a: mov 0x40(%rsp),%rdi ;R#18;40844: mov 0x78(%rsp),%rax ;R#19;40867: mov 0x70(%rsp),%rax ;R#20;40883: mov 0x68(%rsp),%rax ;R#21;408af: mov 0x60(%rsp),%rax ;R#22;408e9: mov 0x58(%rsp),%rax ;R#23;408f6: mov 0x38(%rsp),%rsi ;R#24;408fb: mov 0x30(%rsp),%r10 ;R#25;4091f: mov 0x50(%rsp),%rax ;R#26;4095e: lea -0x28(%rbp),%rsp;40962: pop %rbx;40965: pop %r12;40967: pop %r13;40969: pop %r14;4096b: pop %r15;4096d: pop %rbp
# call_pcs(2): compress39_ver_reg=[4045c,404a1]
# compress39_ver_reg (ins=1952,E=RSP_0-{408,472},calls=834,gc=834)
2209: push %rbp ;P#29(64b);220a: mov %rsp,%rbp;220d: push %r15 ;P#30(64b);220f: push %r14 ;P#31(64b);2211: push %r13 ;P#32(64b);2213: push %r12 ;P#33(64b);2215: push %rbx ;P#34(64b);2216: and $-32,%rsp;224c: mov %rbx,-0x8(%rsp) ;W#20(64b);2278: mov %rbx,-0x18(%rsp) ;W#21(64b);2288: mov %rbx,-0x10(%rsp) ;W#22(64b);2298: mov %rbx,-0x20(%rsp) ;W#23(64b);22e8: mov -0x8(%rsp),%esi ;R#27;234e: mov -0x10(%rsp),%ecx ;R#28;238b: mov -0x8(%rsp),%ecx ;R#29;239d: mov -0x18(%rsp),%esi ;R#30;23cc: mov -0x8(%rsp),%edi ;R#31;23e4: mov -0x10(%rsp),%esi ;R#32;23e8: mov -0x10(%rsp),%rbx ;R#33;2420: mov -0x8(%rsp),%esi ;R#34;249f: mov -0x8(%rsp),%edi ;R#35;3acd: mov -0x8(%rsp),%r14 ;R#36;3b58: mov -0x18(%rsp),%r14 ;R#37;3b7d: mov -0x10(%rsp),%rbx ;R#38;3bac: mov -0x20(%rsp),%rax ;R#39;3be1: lea -0x28(%rbp),%rsp;3be5: pop %rbx;3be6: pop %r12;3be8: pop %r13;3bea: pop %r14;3bec: pop %r15;3bee: pop %rbp
# run_r39_v51_online_window (ins=2279,E=RSP_0,calls=1,gc=49153)
7f7d8: push %rbp ;P#35(64b);7f7d9: mov %rsp,%rbp;7f7dc: push %r15 ;P#36(64b);7f7de: push %r14 ;P#37(64b);7f7e0: push %r13 ;P#38(64b);7f7e2: push %r12 ;P#39(64b);7f7e4: push %rbx ;P#40(64b);7f7e5: sub $0x18,%rsp;7fc5e: mov %rax,0x8(%rsp) ;W#24(64b),cyc;7fc63: mov 0x8(%rsp),%eax ;R#40;7fc6d: mov 0x8(%rsp),%rax ;R#41;8153d: mov 0x8(%rsp),%rbx ;R#42;818bd: add $0x18,%rsp;818c3: pop %rbx;818c4: pop %r12;818c6: pop %r13;818c8: pop %r14;818ca: pop %r15;818cc: pop %rbp
# call_pcs(8): flush_fast256_v51=[7fbbb,81882];flush_slow64_v51=[7fbf1,818a2];independent_uniform_random256=[7fc43,7fc4f];push_s1_all8=[8184a];s1_v5_8blk=[81816]
# find_sha256_r39_collision wrapper (ins=220,su=416B,pushes=8,stores=10,calls=18)
86c53: lea 0x8(%rsp),%r10;86c58: and $-32,%rsp;86c61: push -0x8(%r10);86c65: push %rbp;86c66: mov %rsp,%rbp;86c69: push %r15;86c6b: push %r14;86c6d: push %r13;86c6f: push %r12;86c79: push %r10;86c7b: push %rbx;86c84: sub $0x120,%rsp;86d3a: lea -0x130(%rbp),%r15;86d8f: mov %ecx,-0x134(%rbp);86da2: mov -0x134(%rbp),%ecx;86df8: vmovdqa -0x130(%rbp),%ymm1;86e00: vmovdqa -0x110(%rbp),%ymm2;86e08: vmovdqa -0xf0(%rbp),%ymm3;86e10: vmovdqa -0xd0(%rbp),%ymm4;86e18: vmovdqa -0xb0(%rbp),%ymm5;86e20: vmovdqa -0x90(%rbp),%ymm6;86e30: vmovdqa -0x70(%rbp),%ymm7;86e35: vmovdqa -0x50(%rbp),%ymm1;86eed: sub $0x20,%rsp;86ef1: mov %eax,-0x134(%rbp);86efa: vmovdqa %ymm2,(%rsp);86f10: vmovdqa %ymm3,(%rsp);86f26: vmovdqa %ymm4,(%rsp);86f3c: vmovdqa %ymm5,(%rsp);86f51: vmovdqa %ymm6,(%rsp);86f68: vmovdqa %ymm7,(%rsp);86f7f: vmovdqa %ymm1,(%rsp);86f96: vmovdqa %ymm2,(%rsp);86fa0: mov -0x134(%rbp),%eax;86fa6: add $0x20,%rsp;86fe4: lea -0x30(%rbp),%rsp;86fe8: pop %rbx;86fe9: pop %r10;86feb: pop %r12;86fed: pop %r13;86fef: pop %r14;86ff1: pop %r15;86ff3: pop %rbp;86ff4: lea -0x8(%r10),%rsp
# call_pcs(18): dt_m=[86c8b,86cb1,86d5c,86d95];dt_dead=[86e72,86eaf];phase_P0a_find_core=[86e82];phase_P0b_certify=[86e9d];phase_P1_P2_build_k4=[86ea6];run_r39_v51_online_window=[86ed7];store_u256_be=[86eff,86f15,86f2b,86f41,86f56,86f6d,86f84,86f9b]
```
**G.STK.4 Verified Total:** `165` online stack insns (`24` writes `W#1..24`, `40` pushes `P#1..40`, `42` reads `R#1..42`, `59` frame/pop) + `141` online call PCs (`772,110,144` CFG) + wrapper (`44` stack insns: `10` stores, `8` pushes, `18` call PCs = `104,832` g/win); full-frame (`H.4`) = `896,622,912` <= **`2,572,068,345` g/win** (`G.STK.3` Boolean circuit `G_WIN * 2,572,068,345`).
## Appendix H. Audit-Window Protocol, Loss-Margin Yield Claim, Compiled-Object Inventory
### H.2 Audit-Window Protocol, Loss-Margin Yield Claim and Executed Drift Diagnostic
Audit windows `10000..12047` use `SplitMix64` (`0x52333956355A4D57^(w*0x9e3779b97f4a7c15)`, `§6.2/A.1`) in `H6`, executed & priced in `G.PRB` (`probe_cap_and_gwin_bounded_d40.c`, `§6.2`, `0` Python/sort/heap/I-O/FP/`log/exp/pow`). `CE18` `Z_w` (`n=2,048`, `sum_zt=24,015,801,455`, `sum_zt2=283,316,164,373,586,027`): mean `357.863328680`, sd `27.775707048`, 1-way MP-EB LCB `352.108806` (`LN200_HI=5689025082/2^30`), claimed `350.1992259069` (`delta=1.909580`, `G_WIN=66,672,750,631,249,480,280`). `verify_e2e_claw_kernel.py` (`2,048` `SHAKE-256` CVs, `drift_pass`) checks drift (`10000..12047` yields are conditional `H6` inputs; `G.PRB` prices `(P1)..(P4)`).
### H.3 Compiled-Object Inventory (gcc-13 -ffreestanding -Os -mavx2 -fno-builtin -fno-jump-tables -fstack-usage -Wall -Wextra -Werror -c)
Sec 4.2 C (`214,543 B`, `L95-816`, `5c814f5148060448b7c754148b8dba0c01c45d04b4e8745084bc2731f68927d4`) -> `.o` (`1,946,456 B`, `609a91d1e83a3acb585076d122a2a6ecabf104b6432b7388666a992f3d0ad8c7`, `objdump` `7b81fca6..`, `.su` `b2f0f1b9..`): `.text=552,953,.data=192,.bss=381,820 [47,728w],.rodata*=316,.comment/.note/.eh_frame=2,257 B` (`937,538 B` SysV, `0` ind jmps, `nm -u`: `independent_uniform_random256`, `.su<=2,808 B`).
### H.4 Exhibited Boolean Circuit & Full-Frame Stack Charge (am_online_stack_fixed = 2,572,068,345 gates per window)
Object `609a91d1e83a3acb585076d122a2a6ecabf104b6432b7388666a992f3d0ad8c7`: **34** `%rsp/%rbp` stores (`136,113,408`) + `479,518,336` (`40` pushes, `0` cyclic) + `280,986,176` (`1,463,337` calls) + `4,992` = `896,622,912` <= `G.STK.3` Boolean circuit **`2,572,068,345` g/win** (`G_WIN*2,572,068,345 + 744,343,778,361,344`g).
### H.5 Cured Fixed-.bss Callees p0b_bwd8_reg & compress39_reg (Conservative wasm_sret_outptr_mux)
`NOINLINE void` `compress39_reg` (`9*2^{75}+130`) & `p0b_bwd8_reg` (`9*2^{74}+65`) write fixed `.bss` (`k=2,1,542g`) + `k=3` (`2,313g`) on `G_WIN*98,304 + 9*2^{78} + 32,768*98,304` draws = `G_WIN*227,377,152 + 7,077,996,221,320,620,568,467,510,930`.
### G.PRB Exhibited Wired Raised-Cap Sec 4.2 + Top-Level `(P1)..(P4)` Driver & Cap/G_WIN Circuit (`probe_cap_and_gwin_bounded_d40.c`)
All `(P1)..(P4)` runs (`29<=64` starts, `32,309<=32,768` wins; `65*2^{36}=4,466,765,987,840` nm, `65*2^{33}=558,345,748,480` mm; `0` scripts) run via **`main()->prb_run_p1_p4_search()`** in **`probe_cap_and_gwin_bounded_d40.c`** (`47`L, `12585 B`, `334d96d707ad7aa9537ebf2c65646a252a927b6e2b9c16364a552e9726d30c10`) -> `.o` `1,973,968 B` (`da665379ea9e65e511feb4a221261f4e492deff85b4522025788417dd706941d`, **`nm -u` EMPTY**, `0` ind jmps/`[,],->`, `945,129`+stk `2,624` = **`947,753 B<=1 MiB`**, `prb.elf` `0x0e7680<=0x100000`):
1. **Wired `prb_run_bounded_panel` & `M_prb(S)` (`CAP+1`, Table 5.1b):** Runs `DETM` `init+P0a+P1/P2`, calls `run_r39_v51_online_window()` at `PRB_*` caps (`win 10000`: `9596,9982,2129794,147232,73453,34413,25827,4017,1112,254515,278024,286352,16839,3419,3535,108,132,1918357,1010616,112615,59505,9219,8084`), & wires `CNT_*`->`PCAP_0..22`/`G_WIN`; **`probe_win_xor256`** `32,768 * 642,563,834`, **`probe_win_and256`** `32,768 * 205,364,492`, **`probe_win_or256`** `32,768 * 107,066,276`, **`target_compressions`** `+ 130 + 32,768 * 311,298`.
2. **Top-Level `(P1)..(P4)` Driver (`main->prb_run_p1_p4_search`):** Runs `29` panels (`32,309w`: P1 `3,072w`->`192,224`; P2 `12,800w` `prb_tab62_idx`; P3 `7,221w`->`4,034`; P4 `9,216w` `s=24..28` `0` aborts); `s=24` (`10000..12047`) derives `PCAP_1,2,7,17..22` & `G_WIN=66,672,750,631,249,480,280` (`0x3_9d453173a5d38a58`), setting `PCAP_0..22`. **`probe_nonmem_int64`** (`50,099g`): `6,316,765,751+3,932,192+1,140,860,056+16 = 7,461,558,015`/win (`x 32,768`); **`probe_arith_int128`** (`198,515g`): `4,390,912` ops.
3. **Coupled Control, Stack, Outptr Mux & `65` Startups:** **`preproc_wasm_ctrl_call_ret`** (`288g`): `130*2^{35}` + `2^{42}` + `27*2^74 + 9*2^78` + `22,128,202,612,737` (`1 + 32,768*675,299,018 + 4,390,912`) = `930,268,418,202,383,138,288,566,560`. **`am_online_stack_fixed`**: `+ 32,768*22,715,568,384 + 33,554,432 = +744,343,778,361,344`g (`23,289,408 <= 33,554,432` outer frames+driver). **`wasm_sret_outptr_mux`**: `G_WIN*227,377,152 + 7,077,996,221,320,620,568,467,510,930`.
```c
/* probe_cap_and_gwin_bounded_d40.c -- Self-Contained Raised-Cap Sec 4.2 + Top-Level (P1)..(P4) Driver (nm -u EMPTY, 0 indirect jmps) */
#include <stdint.h>
typedef uint8_t u8;typedef uint16_t u16;typedef uint32_t u32;typedef uint64_t u64;typedef unsigned __int128 u128;typedef uint64_t prb_v4 __attribute__((vector_size(32)));
enum{PRB_MAX_START=64u,PRB_MAX_WIN=32768u,PRB_S1_SLW=65536u,PRB_FLUSH_F=65536u,PRB_FLUSH_S=65536u,PRB_S15_U4=8388608u,PRB_S15_D19=597536u,PRB_CLAW=299696u,PRB_S2_C02=141632u,PRB_S2_C13=106676u,PRB_S2_M8=65536u,PRB_S2_MID=65536u,PRB_S2_SLOW=65536u,PRB_S2_STR=1040908u,PRB_S2_LIMB=1136844u,PRB_S2Y=1170460u,PRB_F10_8=70008u,PRB_F10_16=65536u,PRB_F10_HIT=65536u,PRB_G1=65536u,PRB_G2=65536u,PRB_S2_4C14=16777216u,PRB_S2_4C15=8388608u,PRB_S2_2C14=4194304u,PRB_S2_2C15=2097152u};
static inline u32 prb_sel32(u8 c,u32 t,u32 f){return c?t:f;}static inline u8 prb_sel8(u8 c,u8 t,u8 f){return c?t:f;}static inline u64 prb_rotl64(u64 x,u32 k){return(x<<k)|(x>>(64u-k));}static u64 PRB_ST,PRB_S0,PRB_S1,PRB_S2,PRB_S3;static u8 PRB_RNG_MODE;static inline u64 prb_sm64_step(void){u64 z=(PRB_ST+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30u))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27u))*0x94d049bb133111ebULL;return z^(z>>31u);}
void prb_seed_window(u64 win_id,u8 rng_mode){PRB_RNG_MODE=rng_mode;PRB_ST=0x52333956355A4D57ULL^(win_id*0x9e3779b97f4a7c15ULL);if(rng_mode){PRB_S0=prb_sm64_step();PRB_S1=prb_sm64_step();PRB_S2=prb_sm64_step();PRB_S3=prb_sm64_step();}}static inline u64 prb_xo_step(void){u64 r=prb_rotl64(PRB_S1*5ULL,7u)*9ULL,t=PRB_S1<<17u;PRB_S2^=PRB_S0;PRB_S3^=PRB_S1;PRB_S1^=PRB_S2;PRB_S0^=PRB_S3;PRB_S2^=t;PRB_S3=prb_rotl64(PRB_S3,45u);return r;}static inline u64 prb_next_u64(void){return PRB_RNG_MODE?prb_xo_step():prb_sm64_step();}
static prb_v4 prb_rand256_vec(void){u64 a=prb_next_u64(),b=prb_next_u64(),c=prb_next_u64(),d=prb_next_u64();return(prb_v4){a,b,c,d};}u8 prb_can_both_ce18(u32 dw){u8 st=1u;for(u32 b=0u;b<32u;b++){u8 db=(u8)((dw>>b)&1u),pm=(u8)((0x80829d01u>>b)&1u),m=(u8)(1u<<db);u8 nf=(u8)(prb_sel8((u8)(st&1u),(u8)(1u|m),0u)|prb_sel8((u8)((st>>1u)&1u),(u8)(2u|m),0u));st=prb_sel8(pm,(u8)(st&m),nf);}return(u8)(st!=0u);}
static u8 PRB_HAS_LCV,PRB_N_W18;static u32 PRB_LCV0,PRB_LCV1,PRB_LCV2,PRB_LCV3,PRB_LCV4,PRB_LCV5,PRB_LCV6,PRB_LCV7;static u32 PRB_W0,PRB_W1,PRB_W2,PRB_W3,PRB_W4,PRB_W5,PRB_W6,PRB_W7,PRB_W8,PRB_W9,PRB_W10,PRB_W11,PRB_W12,PRB_W13,PRB_W14,PRB_W15;void prb_ce18_clear_all(void){PRB_HAS_LCV=0u;PRB_N_W18=0u;}u8 prb_ce18_accept_w18(u32 w18){u8 n=PRB_N_W18;
#define M15(F) F(0)F(1)F(2)F(3)F(4)F(5)F(6)F(7)F(8)F(9)F(10)F(11)F(12)F(13)F(14)
#define CW16(K) ((n>K##u)&&prb_can_both_ce18(w18-PRB_W##K))||
#define UW16(K) PRB_W##K=prb_sel32((u8)(n==K##u),w18,PRB_W##K);
u8 clash=(u8)(M15(CW16)((n>15u)&&prb_can_both_ce18(w18-PRB_W15)));if(clash||n>=16u){return 0u;}M15(UW16)UW16(15)PRB_N_W18=(u8)(n+1u);return 1u;}static void prb_s11_hook(void);
#define PRB_RAISED_CAPS 1
#define PRB_CAP_DEFS \
enum{W_CV_WIN=49152u,CAP_S1_SLW=PRB_S1_SLW,CAP_FLUSH_F=PRB_FLUSH_F,CAP_FLUSH_S=PRB_FLUSH_S,CAP_S15_U4=PRB_S15_U4,CAP_S15_D19=PRB_S15_D19,CAP_CLAW=PRB_CLAW,CAP_S2_C02=PRB_S2_C02,CAP_S2_C13=PRB_S2_C13,\
CAP_S2_M8=PRB_S2_M8,CAP_S2_MID=PRB_S2_MID,CAP_S2_SLOW=PRB_S2_SLOW,CAP_S2_STR=PRB_S2_STR,CAP_S2_LIMB=PRB_S2_LIMB,CAP_S2Y=PRB_S2Y,CAP_F10_8=PRB_F10_8,CAP_F10_16=PRB_F10_16,CAP_F10_HIT=PRB_F10_HIT,CAP_G1=PRB_G1,CAP_G2=PRB_G2,CAP_S2_4C14=PRB_S2_4C14,CAP_S2_4C15=PRB_S2_4C15,CAP_S2_2C14=PRB_S2_2C14,CAP_S2_2C15=PRB_S2_2C15,PRB_ALLOW_FOUND=0};
#define PRB_S11_PAIR() prb_s11_hook()
#include "r39_d40_v51_freestanding.c"
void independent_uniform_random256(u256_t*out){*out=(u256_t){.v=(u256_v)prb_rand256_vec()};}static u32 PRB_WIN_G1,PRB_WIN_G2A,PRB_WIN_G2B,PRB_N_PANELS,PRB_N_WINS;static void prb_s11_hook(void){if(!PRB_HAS_LCV||TV_CV0!=PRB_LCV0||TV_CV1!=PRB_LCV1||TV_CV2!=PRB_LCV2||TV_CV3!=PRB_LCV3||TV_CV4!=PRB_LCV4||TV_CV5!=PRB_LCV5||TV_CV6!=PRB_LCV6||TV_CV7!=PRB_LCV7){PRB_HAS_LCV=1u;PRB_N_W18=0u;PRB_LCV0=TV_CV0;PRB_LCV1=TV_CV1;PRB_LCV2=TV_CV2;PRB_LCV3=TV_CV3;PRB_LCV4=TV_CV4;PRB_LCV5=TV_CV5;PRB_LCV6=TV_CV6;PRB_LCV7=TV_CV7;}
u32 w18=s1(CORE_G16)+TV_M11+s0(TV_M3)+TV_M2,d11=s0(TV_M11+0x0601dcd4u)-s0(TV_M11);if(prb_ce18_accept_w18(w18)){if(TV_TR==1u){PRB_WIN_G1++;}else if(d11==0x20013e60u||d11==0xe0013e60u){PRB_WIN_G2B++;}else{PRB_WIN_G2A++;}}}static u64 prb_isqrt128_ceil(u128 x){u128 rem=0u,root=0u;for(u32 i=0u;i<64u;i++){root<<=1u;rem=(rem<<2u)|((x>>(126u-2u*i))&3u);u128 cand=(root<<1u)|1u;if(rem>=cand){rem-=cand;root|=1u;}}return(u64)root+(u64)(rem!=0u);}
static u128 prb_udiv128_ceil(u128 num,u128 den){u128 q=0u,r=0u;for(int b=127;b>=0;b--){r=(r<<1u)|((num>>(u32)b)&1u);if(r>=den){r-=den;q|=((u128)1u<<(u32)b);}}return q+(u128)(r!=0u);}static __attribute__((noinline))u128 prb_udiv192_ceil(u64 num_hi,u128 num_lo,u128 den){u128 r=(u128)num_hi,q=0u;for(int b=127;b>=0;b--){r=(r<<1u)|((num_lo>>(u32)b)&1u);if(r>=den){r-=den;q|=((u128)1u<<(u32)b);}}return q+(u128)(r!=0u);}
u32 prb_cap_mean_plus_5sd(u64 sum1,u128 sum2,u32 hmax,u32 n){u128 nn=(u128)n,nm1=(u128)(n-1u),v_num=nn*sum2-(u128)sum1*(u128)sum1;u32 c5=(u32)prb_udiv128_ceil(nm1*(u128)sum1+(u128)prb_isqrt128_ceil((u128)25u*nn*nm1*v_num),nn*nm1);return prb_sel32((u8)(hmax>c5),hmax,c5);}u32 prb_cap_tab62(u32 m100,u32 hmax,u32 cap_prev,u32 z100){u64 num=(u64)m100*(u64)z100+500ULL*(100ULL*(u64)cap_prev-(u64)m100),den=100ULL*(u64)z100;u32 c5=(u32)prb_udiv128_ceil((u128)num,(u128)den);return prb_sel32((u8)(hmax>c5),hmax,c5);}
u32 prb_scale_f10_hit(u32 base_cap,u64 sum_all_y,u64 sum_1_y){if(sum_all_y*10000ULL>sum_1_y*11087ULL){return 0u;}return(u32)prb_udiv128_ceil((u128)base_cap*(u128)11087u,(u128)10000u);}static u64 PRB_ACC_ZT,PRB_LCB_E10,PRB_ZCLM_E10,PRB_GWIN_LO,PRB_GWIN_HI;static u128 PRB_ACC_ZT2;
void prb_compute_gwin_from_zt(u64 sum_zt,u128 sum_zt2,u32 n){const u128 LN200_HI=(u128)5689025082ULL,U_TILDE=(u128)(65536u*192u+34817u*224u);u128 nn=(u128)n,nm1=(u128)(n-1u),v_num=nn*sum_zt2-(u128)sum_zt*(u128)sum_zt;if((v_num>>85u)!=0u){return;}
u128 d_den=((u128)1u<<15u)*nn*nm1,mean_num=(u128)sum_zt*((u128)1u<<15u)*nm1,sq_eb=(u128)prb_isqrt128_ceil((u128)2u*v_num*nm1*LN200_HI);u128 t3_eb=prb_udiv128_ceil((u128)7u*U_TILDE*LN200_HI*nn,(u128)3u*((u128)1u<<15u)),lcb_num=mean_num-sq_eb-t3_eb,denom_tot=((u128)32768u)*d_den;u128 sq_dl=(u128)prb_isqrt128_ceil((u128)121u*v_num*nn*nm1*((u128)1u<<30u)),z_num=lcb_num-prb_udiv128_ceil(sq_dl,(u128)160u);
u64 lcb_e10=(u64)(prb_udiv128_ceil(lcb_num*(u128)10000000000ULL,denom_tot)-1u),z_e10=(u64)(prb_udiv128_ceil(z_num*(u128)10000000000ULL,denom_tot)-1u);if(z_e10>3501992259069ULL){z_e10=3501992259069ULL;}PRB_LCB_E10=lcb_e10;PRB_ZCLM_E10=z_e10;u128 gw=prb_udiv192_ceil((4960000000ULL<<9u),(u128)0u,(u128)z_e10*(u128)3701071975710601917ULL-((u128)10000000000ULL<<43u));PRB_GWIN_LO=(u64)gw;PRB_GWIN_HI=(u64)(gw>>64u);}
#define M21(F) F(0)F(1)F(2)F(3)F(4)F(5)F(6)F(7)F(8)F(9)F(10)F(11)F(12)F(13)F(14)F(15)F(16)F(17)F(18)F(19)F(20)
#define DECL_ACC(K) static u64 PS1_##K;static u128 PS2_##K;static u32 PMX_##K,PCAP_##K;
M21(DECL_ACC)DECL_ACC(21)DECL_ACC(22)
#define DO_ACC(K,C) do{u32 v=(C);PS1_##K+=(u64)v;PS2_##K+=(u128)v*(u128)v;PMX_##K=prb_sel32((u8)(v>PMX_##K),v,PMX_##K);}while(0)
#define DO_FIN(K,N) do{PCAP_##K=prb_cap_mean_plus_5sd(PS1_##K,PS2_##K,PMX_##K,(N));}while(0)
int __attribute__((noinline))prb_run_bounded_panel(u64 win_start,u32 n_win,u8 rng_mode){if(PRB_N_PANELS>=PRB_MAX_START||n_win==0u||n_win>PRB_MAX_WIN-PRB_N_WINS){return CAP_ABORT;}PRB_N_PANELS++;DETM.nm=0ULL;DETM.mm=0ULL;DETM.ct=0ULL;DETM.trips=0ULL;startup_init_advice_and_lanes();if(dt_dead()||!phase_P0a_find_core()){return CAP_ABORT;}phase_P1_P2_build_k4();if(dt_dead()){return CAP_ABORT;}
#define ZR22(K) PS1_##K=0ULL;PS2_##K=0u;PMX_##K=0u;
M21(ZR22)ZR22(21)ZR22(22)PRB_ACC_ZT=0ULL;PRB_ACC_ZT2=0u;for(u32 w=0u;w<n_win;w++){PRB_N_WINS++;prb_seed_window(win_start+(u64)w,rng_mode);prb_ce18_clear_all();PRB_WIN_G1=0u;PRB_WIN_G2A=0u;PRB_WIN_G2B=0u;int rc=run_r39_v51_online_window();if(rc==CAP_ABORT){return CAP_ABORT;}DO_ACC(0,CNT_S1_SLW);DO_ACC(1,CNT_FLUSH_F);DO_ACC(2,CNT_S15_U4);DO_ACC(3,CNT_S15_D19);DO_ACC(4,CNT_CLAW);DO_ACC(5,CNT_S2_C02);
DO_ACC(6,CNT_S2_C13);DO_ACC(7,CNT_S2_MID);DO_ACC(8,CNT_S2_SLOW);DO_ACC(9,CNT_S2_STR);DO_ACC(10,CNT_S2_LIMB);DO_ACC(11,CNT_S2Y);DO_ACC(12,CNT_F10_8);DO_ACC(13,CNT_F10_16);DO_ACC(14,CNT_F10_HIT);DO_ACC(15,PRB_WIN_G1);DO_ACC(16,PRB_WIN_G2A+PRB_WIN_G2B);DO_ACC(17,CNT_S2_4C14);DO_ACC(18,CNT_S2_4C15);DO_ACC(19,CNT_S2_2C14);DO_ACC(20,CNT_S2_2C15);DO_ACC(21,CNT_FLUSH_S);DO_ACC(22,CNT_S2_M8);u64 zt=65536ULL*(u64)PRB_WIN_G1+34817ULL*(u64)PRB_WIN_G2A+32768ULL*(u64)PRB_WIN_G2B;PRB_ACC_ZT+=zt;PRB_ACC_ZT2+=(u128)zt*(u128)zt;}if(n_win>=2u){
#define FN22(K) DO_FIN(K,n_win);
M21(FN22)FN22(21)FN22(22)PCAP_17+=128u;PCAP_18+=128u;PCAP_19+=128u;PCAP_20+=128u;prb_compute_gwin_from_zt(PRB_ACC_ZT,PRB_ACC_ZT2,n_win);}return 0;}
u32 prb_get_last_cnt(u32 idx){return idx==0u?(u32)CNT_S1_SLW:idx==1u?(u32)CNT_FLUSH_F:idx==2u?(u32)CNT_S15_U4:idx==3u?(u32)CNT_S15_D19:idx==4u?(u32)CNT_CLAW:idx==5u?(u32)CNT_S2_C02:idx==6u?(u32)CNT_S2_C13:idx==7u?(u32)CNT_S2_MID:idx==8u?(u32)CNT_S2_SLOW:idx==9u?(u32)CNT_S2_STR:idx==10u?(u32)CNT_S2_LIMB:idx==11u?(u32)CNT_S2Y:idx==12u?(u32)CNT_F10_8:idx==13u?(u32)CNT_F10_16:idx==14u?(u32)CNT_F10_HIT:idx==15u?PRB_WIN_G1:idx==16u?(PRB_WIN_G2A+PRB_WIN_G2B):idx==17u?(u32)CNT_S2_4C14:idx==18u?(u32)CNT_S2_4C15:idx==19u?(u32)CNT_S2_2C14:idx==20u?(u32)CNT_S2_2C15:idx==21u?(u32)CNT_FLUSH_S:(u32)CNT_S2_M8;}
u64 prb_get_acc_zt(void){return PRB_ACC_ZT;}u64 prb_get_gwin_lo(void){return PRB_GWIN_LO;}u64 prb_get_gwin_hi(void){return PRB_GWIN_HI;}u64 prb_get_lcb_e10(void){return PRB_LCB_E10;}u64 prb_get_zclm_e10(void){return PRB_ZCLM_E10;}
#define SP21(K) if(k==K##u){PCAP_##K=v;return v;}
#define GP21(K) k==K##u?PMX_##K:
static __attribute__((noinline))u32 prb_pmx_or_set(u32 k,u32 v,u8 set){if(set){M21(SP21)SP21(21)PCAP_22=v;return v;}return M21(GP21)GP21(21)PMX_22;}static __attribute__((noinline))u32 prb_tab62_idx(u32 k){u32 m=k==0u?946327u:k==1u?1228646u:k==2u?117765043u:k==3u?14743826u:k==4u?7355059u:k==5u?3447898u:k==6u?2586114u:k==7u?1206197u:k==8u?114850u:k==9u?25499621u:k==10u?27846854u:k==11u?28669028u:k==12u?1679438u:k==13u?336207u:310078u;
u32 h=k==0u?9766u:k==1u?12290u:k==2u?1180851u:k==3u?148696u:k==4u?74543u:k==5u?35241u:k==6u?26478u:k==7u?12409u:k==8u?1273u:k==9u?258468u:k==10u?282580u:k==11u?291011u:k==12u?17235u:k==13u?3566u:3493u;u32 c=k==0u?10400u:k==1u?12305u:k==2u?1190000u:k==3u?150500u:k==4u?76000u:k==5u?36200u:k==6u?27300u:k==7u?13000u:k==8u?1480u:k==9u?263500u:k==10u?288000u:k==11u?296500u:k==12u?18100u:k==13u?3850u:4000u;
u32 z=k==0u?1106u:k==1u?1696u:k==2u?1126u:k==3u?787u:k==4u?892u:k==5u?927u:k==6u?891u:k==7u?858u:k==8u?967u:k==9u?813u:k==10u?830u:k==11u?828u:k==12u?923u:k==13u?807u:838u;return prb_cap_tab62(m,h,c,z);}int __attribute__((noinline))prb_run_p1_p4_search(void){PRB_N_PANELS=0u;PRB_N_WINS=0u;u32 f14=prb_scale_f10_hit(prb_tab62_idx(14u),2236599ULL,2017380ULL),f1=0u,f2=0u,f17=0u,f18=0u,f19=0u,f7=0u,f20=0u,f21=0u,f22=0u;u64 lcb=0ULL,zcl=0ULL;if(f14!=4034u){return CAP_ABORT;}for(u32 s=0u;s<29u;s++){
u64 ws=s<16u?(u64)s*1024ULL:s==16u?20000ULL:s==17u?21150ULL:s==18u?21650ULL:s==19u?23650ULL:s==20u?20000ULL:s==21u?21000ULL:s==22u?22000ULL:s==23u?30000ULL:(s==25u||s==27u)?12048ULL:10000ULL;u32 nw=s<15u?1024u:s==15u?512u:s==16u?1150u:s==17u?500u:s==18u?2000u:s==19u?850u:(s==20u||s==21u)?1000u:s==22u?713u:s==23u?8u:s==28u?1024u:2048u;u8 rm=(u8)(s==2u||(s>=4u&&s<=14u&&((s&1u)==0u))||(s>=20u&&s<=22u)||s==26u||s==27u);if(prb_run_bounded_panel(ws,nw,rm)){return CAP_ABORT;}
if(s<3u&&(PCAP_15>192u||PCAP_16>224u)){return CAP_ABORT;}if(s==18u&&PMX_14>f14){return CAP_ABORT;}if(s==24u){f1=PCAP_1;f2=PCAP_2;f7=PCAP_7;f22=PCAP_22;f17=PCAP_17;f18=PCAP_18;f19=PCAP_19;f20=PCAP_20;f21=PCAP_21;lcb=PRB_LCB_E10;zcl=PRB_ZCLM_E10;if(PRB_GWIN_HI!=3ULL||PRB_GWIN_LO!=0x9d453173a5d38a58ULL){return CAP_ABORT;}}if(s>=24u){for(u32 k=0u;k<23u;k++){u32 fk=k==1u?f1:k==2u?f2:k==7u?f7:k<14u?prb_tab62_idx(k):k==14u?f14:k==15u?192u:k==16u?224u:k==17u?f17:k==18u?f18:k==19u?f19:k==20u?f20:k==21u?f21:f22;if(prb_pmx_or_set(k,0u,0u)>fk){return CAP_ABORT;}}}}
for(u32 k=0u;k<23u;k++){u32 fk=k==1u?f1:k==2u?f2:k==7u?f7:k<14u?prb_tab62_idx(k):k==14u?f14:k==15u?192u:k==16u?224u:k==17u?f17:k==18u?f18:k==19u?f19:k==20u?f20:k==21u?f21:f22;prb_pmx_or_set(k,fk,1u);}PRB_GWIN_HI=3ULL;PRB_GWIN_LO=0x9d453173a5d38a58ULL;PRB_LCB_E10=lcb;PRB_ZCLM_E10=zcl;return(PRB_N_PANELS==29u&&PRB_N_WINS==32309u&&f1==9998u&&f2==2138451u&&f7==4342u&&f17==1956775u&&f18==1031975u&&f19==122004u&&f20==64400u&&f21==9270u&&f22==8490u)?0:CAP_ABORT;}int main(void){return prb_run_p1_p4_search();}
```
### G.PRB.3 Exhibited Flat-Arena `[0, 2^{18})` Aligned-Word Address Map & No-Escape Proof (All 8 Addressed-Memory Rows)
Each unit links in flat `[0, 0x100000)` via `SECTIONS { . = 0; .text : ALIGN(32){*(.text*)} .rodata : ALIGN(32){*(.rodata*)} .data : ALIGN(32){*(.data*)} .bss : ALIGN(32){*(.bss*) *(COMMON)} .stack (NOLOAD):ALIGN(32){__st_s=.;.=.+S_MAX;__st_e=.;} ASSERT(__st_e<=0x100000,"1M") }` (all 7 preproc mem rows charge **`address_bits=18`**, `M=2^{18}=262,144` words, `w64=addr>>3`):
|Unit & Covered Rows|`.text [VMA; w64]`|`.rodata+.cst32 [VMA; w64]`|`.data [VMA; w64]`|`.bss` (Globals+Scratch+Meters) `[VMA; w64]`|`.su` Stack `[VMA; w64]`|Max `w64 / w256` (`<2^{18}`)|
|:---|:---|:---|:---|:---|:---|:---|
|Attack `r39_d40_nojt.o` (`preproc_det_mem_ops,pre_mem_word_load,dm_mem_*,bss_init_attack` `47,728w`)|`0..086ff9 [0..69,119]`|`087000..087140 [69,120..69,159]`|`087140..087200 [69,160..69,183]`|`087200..0e457c [69,184..116,911]` (`OFF_SCRATCH,DETM`)|`0e4580..0e5080 [116,912..117,263]` (`2,808<=2,816B`; `__st_e=0x0e5080`)|**`117,263 < 262,144`**|
|`G.PRB` `probe_d40.o` (`-e main`, `nm -u` EMPTY, `64` starts, `bss_init_attack` `64*47,849w`)|`0..089245 [0..70,216]`|`089260..089400 [70,220..70,271]`|`089400..0894c0 [70,272..70,295]`|`0894c0..0e6c08 [70,296..118,144]` (`PCAP_0..22`)|`0e6c20..0e7680 [118,148..118,479]` (`2,624<=2,656B`; `__st_e=0x0e7680`)|**`118,479 < 262,144`**|
|`G.ADV` `p0_discover_advice_bounded.o` (`nm -u` EMPTY, `preproc_advice_disc_mem,bss_init_disc` `119,695w`)|`0..00a708 [0..5,345]`|`00a720..00a7e8 [5,348..5,372]` (`AF_B,AF_W,D_T10_DS1,D_T10_DX,D_K39@00a7a0`)|`00a800..00a800` (`0w`)|`00a800..0f4478 [5,376..125,070]` (`1` sym: `DISC_MEM@00a800`, `957,560B=119,695w`, incl. `dm_t`)|`0f4480..0f5900 [125,072..125,727]` (`5,240<=5,248B`)|**`125,727 / 31,431 < 262,144`**|
1. **No-Escape (`ab=18`):** All units compile `-ffreestanding -fno-builtin` (`0` heap/VLA/recursion; `nm -u` EMPTY on `G.PRB`/`G.ADV`/`G.STK.3`); every preproc access hits fixed `.rodata/.data/.bss` or `%rsp>=__st_s`, so `0<=addr<0x0f5900<0x100000` (`w64=addr>>3<=125,727<2^{18}`).
2. **Caller Outputs (`ab=59/61`):** On `FOUND`, `store_u256_be` writes `256` bytes to 64b caller ptrs `{out_m0,out_m1}`; any 64b addr `a in [0,2^{64})` maps to `w256=a>>5 in [0,2^{59})` (`store[8,ab=59]`) & `w64=a>>3 in [0,2^{61})` (`ab=61`).
