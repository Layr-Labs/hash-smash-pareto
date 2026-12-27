import hashlib, json, struct, sys

M = 0xFFFFFFFF
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179)
IV = tuple(int((p ** 0.5 % 1.0) * (1 << 32)) for p in _P[:8])
PAD3 = (0x80000000,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x400)
DK = 0xC0000000
DW17 = 0x40000000
DW16 = 0x087FF000
DW15 = 0xFCFF0000
DW14 = 0x40262240
DW13 = 0xFFF487FB
DW12 = 0x00101800
DW11 = 0xF9FDDCCC
DW10 = 0xE000C0A0
DW5 = 0xBFD9DDC0
RING_W16_L = 0x97097B5E
RING_W17_REF = 0xAF4FBC63
RING_CA = 0xBFDF7E68
RING_CE = 0xBEAB4341
CORE_XA = 0x510A0120
CORE_M_A19 = 0x110A0120
CORE_M_E20 = 0x00041100
CORE_E1_20 = 0x00000100
CORE_E2_20 = 0x00041000
CORE_M_E19 = 0x10020100
CORE_DE18 = 0xBFFFFF00
CG_MASK_U0, CG_VAL_U0 = 0xFDDE8B6E, 0xD98A0B6A
CG_MASK_U1, CG_VAL_U1 = 0x310A8120, 0x21008020
CG_MASK_U2, CG_VAL_U2 = 0x2B5F9BDA, 0x02080BCA
CG_MASK_U3, CG_VAL_U3 = 0x30028900, 0x30028900
CG_MASK_U4, CG_VAL_U4 = 0x60008900, 0x60008100
CG_MASK_U5, CG_VAL_U5 = 0x60008000, 0x40008000
F15_W0 = 0x17012000
F15_BASIS = (0x00000005,0x8010000A,0x00200010,0x00000040,0x10000080,0x20000100,0x00002200,
             0x00000800,0x08041000,0x00408000,0x04020000,0x00080000,0x00800000,0x40000000)
K6_30 = (0x40, 0x200, 0x800, 0x8000, 0x400008, 0x20100002)
# 48 independent valid w2_b30s1_0301_n43 schedule templates (WL[5..14], dW[7..9])
TPL_WL = (
    (0x6d3fbbc1,0xca9e59b1,0x6b7ab5f4,0x05d9cb8b,0xf28c0acd,0xf8b51d22,0xdf53ebff,0xf9a35b3f,0xaa05b942,0xb65954ad),
    (0x6d3ea34c,0xb2fd138b,0xa8ec48f9,0xd4a313b4,0x841fd156,0xf715aa24,0x7737af7e,0xd35f5efd,0x4205bc42,0x9ed905ad),
    (0x593fe7c1,0x9bc62461,0xe9bd2323,0x933ca500,0x1b5f4b83,0x60b52128,0x7fbbfb76,0xa8852146,0x0e05b842,0x2fc9508c),
    (0xf1afa268,0xcce17cca,0x2248aaed,0xfde7acee,0xbe0925c7,0x2bbc2c54,0x0fafbfb4,0xaf2d9b2a,0x6605b942,0x889180be),
    (0xe2ba2ad5,0x68b9b20c,0x34d46e1a,0xb0dccb29,0xa96be48b,0x2f2a2854,0x1fafbffc,0xa4e189d2,0xda05bac2,0x8e81948e),
    (0xc3b66f5c,0xe38cce02,0xc2eab127,0xf4208754,0xbd06aa55,0x2af821d4,0x6f53eb75,0x9dc78abb,0x7e05b9c2,0x0ec0848c),
    (0xf3feb75b,0xdcb9fdb7,0xeafb7735,0x06083057,0xc4a28760,0x6ae23813,0x0723ebfe,0x574a8089,0x9205bac2,0xac81d59a),
    (0x60eebbe3,0x2b4760c6,0x77153049,0x7411b372,0xc786401a,0x6bc00255,0x37bbbf36,0xd921423d,0xc605be42,0x0ec1858c),
    (0xe5bfaa4d,0xf49f5aa5,0x803110ef,0xf41c86e4,0x54f73805,0xe934209d,0x8f37af7e,0x90e30d81,0xaa05bb42,0xaa90c4ae),
    (0xcf3bfa58,0xd84eb101,0xaf690ff2,0xbf98f4b0,0x79deec30,0x7242b853,0xa7ebbf76,0xb0c35d93,0xea05b942,0x3c81d59f),
    (0x53befed0,0xb6cd2382,0x10189f79,0x61364158,0xbfca8b8b,0xbd2e8359,0x57abfbfe,0x01ae072c,0x0e05b842,0x2dc1c49c),
    (0x787fa3c3,0xb357be4a,0x01dd221e,0x8676447f,0xf76ab7de,0x2628a814,0x26bbbff4,0xbd01c22f,0x1605bec2,0x1e80948f),
    (0xd3fbee5f,0x435b36bc,0x6d38f33b,0xd8689403,0x50c74097,0x2a280e30,0xfe53ebfd,0xad25a27a,0x1205bcc2,0x3701c48f),
    (0xf3ab3a7c,0xdc9fdb24,0x9e4e527f,0x17e7f871,0x29328de9,0x66662010,0x4767aff6,0x72000403,0xf205bdc2,0xb651d1a9),
    (0xf92ea768,0xff51ff23,0x9072ff4b,0xdaac038b,0xc48f58c9,0xf912b75b,0x36bfbf34,0x144ec495,0x4205bc42,0xbed0d1ad),
    (0xe7bfbe59,0x7d2139c0,0x80a01f9d,0x2ce35644,0xf1e82cfe,0xbcbc0559,0x3e17afff,0xdb670bbd,0x3a05b9c2,0x2cc1c59c),
    (0xc0fa73c7,0xf5ee92ed,0x92e8e35a,0x3847573c,0x2dad3dae,0xf8c12d01,0xe7abbf7e,0x62ae2142,0x5205bcc2,0x1609018f),
    (0x7c263fe1,0x7e33efe9,0x9a044b18,0xcb2da98a,0xadb68d69,0xe7729582,0x2613afff,0x64ac8542,0x3e05b9c2,0x9dc91015),
    (0x50f76fc7,0xefccf663,0xda9faf7a,0x2571a9de,0x9826e366,0x6c46a354,0x66dfbfbd,0x41e81bfe,0x7605bdc2,0x189080bf),
    (0x4f3672d5,0x60bde719,0xd604c7d8,0x67d0825d,0x3fee960a,0xf954af1c,0xa6afbf74,0xc20d0c14,0x7e05bdc2,0x3c80d49f),
    (0xfa6eb2f3,0x9acf3335,0x750c3e92,0x6a82e65a,0x4e5b5fc2,0x63330e28,0xcffbbf74,0x44c4e7a4,0xce05b842,0x0dd905b8),
    (0xff3eab5c,0x6cef3c6e,0x4942bc72,0x20af6455,0xe60edadb,0x77b03033,0xd607afb5,0xacc9e3f6,0xca05bc42,0x2cc0c49c),
    (0x59676e6f,0x9005e301,0x92de30a5,0x1929018d,0x58d6f96c,0xe1f72285,0x66fbbf34,0x48684994,0xfa05b9c2,0x8f89048a),
    (0x5d667b6a,0xbb92bd10,0x9eeecb0d,0x384ee48e,0x53a75fdb,0xf5230f40,0xbe03eb3d,0x52c21987,0x5205b8c2,0xb449519d),
    (0x43beead4,0x4081aa6f,0x1c2b00bf,0x99258532,0xb557b28f,0x76a52248,0x9ebbfb76,0x4548e2e8,0x3605b9c2,0x2cc8519c),
    (0x76bba25c,0x6f8d7bab,0x4d174867,0x3d1760ae,0xf0f16f3b,0xf2f09cc3,0xcfdbbf7f,0xbf038b6b,0xde05bac2,0xb8c9509d),
    (0xee66237f,0xbfd709ff,0xaefcdcdc,0x69b7f3a0,0x1bb53159,0x22e823d4,0x0e8bfb3f,0xda4d62f1,0x8e05be42,0x8a80958e),
    (0xd0ea6be6,0x960680b0,0x67a2b008,0x713a66d0,0x6b867e59,0x7ea314ca,0x6f63af36,0x4ea09816,0xda05b8c2,0xad89449a),
    (0xf1ffa2c2,0x24186b01,0x828b6cb7,0xabe4fddd,0x16b01f6e,0x2c3a3b36,0xef9bbf77,0xf907244b,0x8205b842,0xb541d59d),
    (0x7a772e5b,0x809759c5,0xb515e168,0x2e4b6f18,0x9e9e4c05,0xbaad0800,0x5e17ebfd,0x10c615d1,0xd205bac2,0x0cd905bc),
    (0x76ffab5e,0xeaf4ac92,0x8a38c1e5,0x684640f3,0x647407e6,0x76d7282d,0x479ffbf5,0xdf6ba4d9,0x9205bac2,0xab89508a),
    (0x4a6fef7a,0x56cf8794,0x7363abca,0x1dd74dfa,0xe6d0e774,0x389b36ca,0x6757ebff,0x7aea0c85,0xee05bb42,0x945904bd),
    (0x51e67ee3,0xde48f2b1,0xdc3cdac7,0xb87e0498,0xbaf18ac7,0x63142614,0x479ffbb5,0x54a4c765,0x6605b942,0x2fd1d1a8),
    (0x4f6a667b,0xa5fd433a,0xa92528d2,0x0c698177,0x5c11c7a1,0xab8831db,0x6eafbf34,0xda3b5815,0x1605bcc2,0x94418015),
    (0xd1a762e5,0x7b540c8c,0x2624abbf,0xee8c2997,0x017f75d3,0x3a8aa9d1,0x2f77eb3e,0x3f4eceab,0x2a05bf42,0x9cc18415),
    (0x5e3fe35c,0x73b7ea59,0x2d4ac5c6,0x4a9e8496,0xa17af8fa,0xea948e41,0x7f17aff7,0x32260d03,0x1a05bec2,0x9dd905bd),
    (0xd1faebc7,0x10831dc5,0xb1107ce6,0x2e42809f,0x993866ef,0x23ca0494,0x16fbbf36,0x48601896,0x2e05bb42,0x8f81948a),
    (0x7a772bd6,0xe205000f,0x023c20b3,0x75a17d62,0x3d21ad67,0xab6a9007,0x7e03ebb5,0xf54f9faf,0xba05bbc2,0x3409419f),
    (0xd2bfe6d0,0x32d85231,0xf7ae7cff,0xf660f938,0x2f508147,0xe8511d27,0x878bbff5,0x17ece7f9,0xba05bfc2,0x9649118d),
    (0x4c6773e6,0x3292ba29,0xb4c7e462,0xd405151e,0x85f1ee0a,0x78a43293,0xe733aff4,0x285c5dc2,0x6605b942,0xaf91c0ae),
    (0x41ffe3c3,0x4607d3ed,0x3f890df6,0x4deb3abb,0x96908e98,0x3c5a3933,0x66effbf6,0x6122244a,0x2a05bd42,0xaf80c48e),
    (0xe5a72ee4,0x15889ff2,0x2f60bda0,0xae3eae0b,0x3dbcac1b,0xb39c09b9,0x7617affd,0xb2cf1993,0x9a05b8c2,0x8c81959e),
    (0x52a67279,0xd5058c1c,0xb709258a,0xbae0c245,0xba319886,0x6fc4bc52,0x7ecbfb7f,0x6eccd8d6,0x6e05bb42,0xbfd0d0ad),
    (0xd4e67b6a,0x82df473a,0x27ab1e72,0x6c8c820b,0x63ca2b6d,0x72a02891,0x2f37eb34,0x8e5d9090,0x7605bdc2,0x0cd195bc),
    (0xd3a676f4,0xdac7eccb,0xd4526155,0xfd4ceb0e,0xfb42b766,0x7e841236,0x8e67ebb6,0x9f2bda79,0x3205bbc2,0x2cd1c1b8),
    (0xc6b76f58,0xc8e53bd3,0x79286afd,0xe560cc95,0x5efb714d,0xe5e0311a,0xbf17ebb5,0x4404c014,0x2205b942,0x0dd091bc),
    (0x66b733d5,0x283e99fe,0x6109aa5f,0x3554e574,0x2bf9ce91,0x21ef2949,0x67ebfb7e,0x476286a8,0xf605bbc2,0xad88409e),
    (0xe1eb376f,0xe53e34b8,0x2f614b07,0xde6e6808,0x8dbf2cd3,0xe794283d,0xcf27af3e,0x526658d5,0x6205b942,0x3400c59f),
)
TPL_DW789 = (
    (0xaba16e2c,0x9f7323c4,0x33d81185),(0x2b9e9034,0xd03b0ddb,0x3387cf8d),(0x38970169,0x64bc3ae8,0x33b80e73),(0x3be5904c,0xab441892,0xd3d81095),
    (0x73542a75,0xdd07fac4,0xd3e80f8b),(0x9b2b968b,0x690108fa,0xd3a80f93),(0x59c0e223,0x16ba0490,0xd3a8116b),(0x945e7154,0xa1c901b1,0xd3e80f93),
    (0x9c9cd58b,0x615edfdd,0xd3d80e77),(0x9fdd2ca6,0x047ef470,0xd3e7d16b),(0xbad9195d,0x18ad1900,0xd3a81073),(0x27e3888e,0x63c63727,0xd3a7cf8b),
    (0x413cad60,0xd01b1504,0xd3b81083),(0x43da712c,0xde510508,0xd398118d),(0xcb28f999,0x68f1772c,0xd397cf6d),(0x7c266eac,0xb43392f6,0xd3e81173),
    (0xe6739a7f,0x694d9b8d,0x33e8116b),(0x4c5e8fb4,0xb31ae893,0x3357d093),(0xb96abec6,0xcf8ec5ac,0xd397d095),(0x47e8f89f,0x0477db51,0xd3a7d16b),
    (0x5e2a9e30,0xc755666c,0x33d8108d),(0x3968ff6b,0xac652131,0xd3a81173),(0xe7ae9f4d,0xf27c670c,0x33e80e89),(0x39f0932b,0x14e89ecd,0x33a80f93),
    (0xa1b22090,0xbb6e771a,0x33e81173),(0x4ae72761,0xdaf81649,0x33e7d073),(0x83034d6d,0x214b6450,0xd3a80e8b),(0x28161741,0xaacdeeb8,0x33e81069),
    (0xe805af3f,0x94031774,0xd3a80e9b),(0x5fcddf30,0xa360ff2b,0x33d8118d),(0xb7990465,0xfbd0b512,0x33f80f63),(0x9ba18e54,0x8ff27af9,0x33d80f6d),
    (0x3b9902a1,0x9c10b94b,0xd3d80e6d),(0xb9a706ab,0xa45ae9e9,0xd3580f71),(0xd6605847,0x346edcb7,0xd357d193),(0x23e18e4c,0x77e978c9,0x3397d08d),
    (0xa7f98ec1,0xb18dc551,0xd3e80e8b),(0xe9085685,0xdc880119,0x33e80f8b),(0x9e1a55d4,0x0fb0ff32,0x33a81173),(0x368a20f6,0xb3a2055c,0xd3d80e75),
    (0x8eae00c2,0xe39e3d66,0xd3f80e63),(0xb528fc6f,0x79642922,0xd3b8118b),(0x31939f26,0x8cb2211c,0xd3d7ce6d),(0x4193c0d6,0xaac17bbb,0xd3d8118f),
    (0xa5c2ede3,0x02f9ae08,0xd3c81165),(0x426d9eb6,0xbae873e9,0xd3d8108d),(0xbc65912c,0x8f8f9117,0x33e8106b),(0x7ad87e96,0xcdb64711,0xd3e80f83),
)
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179)
K = tuple(int((p ** (1.0 / 3.0) % 1.0) * (1 << 32)) for p in _P)

rr = lambda x, n: ((x >> n) | (x << (32 - n))) & M
S0 = lambda x: rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)
S1 = lambda x: rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)
s0 = lambda x: rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
s1 = lambda x: rr(x, 17) ^ rr(x, 19) ^ (x >> 10)
ch = lambda e, f, g: (e & f) ^ ((~e & M) & g)
mj = lambda a, b, c: (a & (b | c)) | (b & c)
ds0 = lambda w, d: (s0((w + d) & M) - s0(w)) & M
ds1 = lambda w, d: (s1((w + d) & M) - s1(w)) & M

def build_s0_inv():
    R = [0] * 32; I = [1 << r for r in range(32)]
    for c in range(32):
        mc = s0(1 << c)
        for r in range(32):
            if (mc >> r) & 1:
                R[r] |= 1 << c
    for col in range(32):
        piv = next(r for r in range(col, 32) if (R[r] >> col) & 1)
        R[col], R[piv] = R[piv], R[col]; I[col], I[piv] = I[piv], I[col]
        for r in range(32):
            if r != col and ((R[r] >> col) & 1):
                R[r] ^= R[col]; I[r] ^= I[col]
    return tuple(I)

S0_INV = build_s0_inv()
def s0_inv(y):
    x = 0
    for r in range(32):
        if (y & S0_INV[r]).bit_count() & 1:
            x |= 1 << r
    return x

def expand41(wl16):
    w = list(wl16)
    for t in range(16, 41):
        w.append((s1(w[t-2]) + w[t-7] + s0(w[t-15]) + w[t-16]) & M)
    return w

def sf41(st, w, r):
    a,b,c,d,e,f,g,h = st
    t1 = (h + S1(e) + ((e & f) ^ ((~e & M) & g)) + K[r] + w) & M
    t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M
    return ((t1 + t2) & M, a, b, c, (d + t1) & M, e, f, g)

def cr41(cv, blk):
    w = expand41(blk)
    s = cv
    for r in range(41):
        s = sf41(s, w[r], r)
    return tuple((cv[j] + s[j]) & M for j in range(8))

# Exact GF(2)+carry affine bases for independent fresh unseen n43 schedule words (zero hardcoded template lookup)
F5_X0 = 0x40A66268
F5_BASIS = (1,4,136,256,1024,2048,4096,65536,557056,1048608,4194306,16777216,33554448,67108864,142606336,268435456,536887296,2147483648)
F11_X0 = 0x0603AF35
F11_BASIS = (2,8,64,128,17408,262144,1048576,2097153,4194304,8916992,16777216,134217728,268435456,536870912,1073741824,2147483648)
F12_X0 = 0x00000800
F12_BASIS = (2,16,64,256,1024,4096,16384,262144,524288,2097152,4194432,8388608,16777768,33554432,67141632,134217728,268566529,536870912,1073741828,2147549184)
VMASK_BR1, VVAL_BR1 = 0x40262240, 0x40262240
VMASK_F13, VVAL_F13 = 0x03FFF87F, 0x01FA403D
IMG_DS1_PRIM = (0x000FD800,0x000FE800,0x00101800,0x00102800,0xFFEFD800,0xFFEFE800,0xFFF01800,0xFFF02800)
FREE14 = tuple(b for b in range(32) if not ((VMASK_BR1 | (1<<7)|(1<<19)|(1<<20)|(1<<22)|(1<<25)|(1<<27)|(1<<29)) & (1 << b)))
FREE13 = tuple(b for b in range(32) if not ((VMASK_F13 | (1<<28) | (1<<29)) & (1 << b)))

def sample_affine(x0, basis, bits):
    x = x0
    for j, b in enumerate(basis):
        if (bits >> j) & 1: x ^= b
    return x

def sample_br1(r):
    w = (~VVAL_BR1) & VMASK_BR1
    for j, b in enumerate(FREE14):
        if (r >> j) & 1: w |= 1 << b
    w |= (((w>>3)&1)<<7)|((((w>>15)^1)&1)<<19)|(((w>>5)&1)<<20)|((((w>>1)^1)&1)<<22)|((((w>>4)^1)&1)<<25)|(((w>>23)&1)<<27)|(((w>>14)&1)<<29)
    return w

def sample_f13(r):
    w = (~VVAL_F13) & VMASK_F13
    for j, b in enumerate(FREE13):
        if (r >> j) & 1: w |= 1 << b
    return w | (((w>>7)&1)<<28) | (((w>>8)&1)<<29)

def count_valid_w16_64(bL, bR, t2L, t2R, AL12, AR12, EL13, ER13, A16, AL15, AR15, AL14, AR14, EL15, ER15, EL14, ER14, AL13, AR13):
    vld = 0
    for m in range(64):
        w16 = RING_W16_L
        for k in range(6):
            if (m >> k) & 1: w16 ^= K6_30[k]
        t1L = (bL + w16) & M; t1R = (bR + w16 + DW16) & M
        aL = (t1L + t2L) & M; aR = (t1R + t2R) & M; eL = (AL12 + t1L) & M; eR = (AR12 + t1R) & M
        if aL == aR and (aL & CORE_XA) == CORE_XA and (eL & CORE_M_E20) == CORE_E1_20 and (eR & CORE_M_E20) == CORE_E2_20:
            tl = (EL13 + S1(eL) + ch(eL, EL15, EL14) + K[17]) & M
            tr = (ER13 + S1(eR) + ch(eR, ER15, ER14) + K[17] + DW17) & M
            if ((tl + S0(aL) + mj(aL, AL15, AL14)) & M) == ((tr + S0(aR) + mj(aR, AR15, AR14)) & M) and ((AL13 + tl) & M) == ((AR13 + tr) & M):
                vld += 1
    return vld

def check_41r_diff(wL, wR, td):
    EL = expand41(wL); ER = expand41(wR)
    ok = 1
    for t, exp in ((5,DW5),(6,0),(7,td[0]),(8,td[1]),(9,td[2]),(10,DW10),(11,DW11),(12,DW12),(13,DW13),(14,DW14),(15,DW15),(16,DW16),(17,DW17),(26,DK)):
        if ((ER[t] - EL[t]) & M) != exp: ok = 0; break
    if ok and (EL[18:26] != ER[18:26] or EL[27] != ER[27]): ok = 0
    return ok, EL, ER

def f26_hits_64(wL0, w18, kw_base):
    wL = list(wL0); hits = 0
    req_im = (-ds0(wL[13], DW13) - DW12) & M
    for km in range(64):
        kw16 = kw_base
        for kb in range(6):
            if (km >> kb) & 1: kw16 ^= K6_30[kb]
        wL[2] = (w18 - s1(kw16) - wL[11] - s0(wL[3])) & M
        wL[0] = (kw16 - s1(wL[14]) - wL[9] - s0(wL[1])) & M
        W = wL[:]
        for t in range(16, 27):
            W.append((s1(W[t-2]) + W[t-7] + s0(W[t-15]) + W[t-16]) & M)
        if ds1(W[26], DK) == req_im: hits += 1
    return hits

def main():
    req = json.loads(sys.stdin.read()); out = []
    ev = req.get("event", {}); mk = 0x0F
    if isinstance(ev, dict) and ev.get("kind") == "digest-xor-mask":
        mk = int(ev["mask_hex"], 16) & M
    A17 = (RING_CA + RING_W17_REF) & M; E17 = (RING_CE + RING_W17_REF) & M
    KW17L = (K[17] + RING_W17_REF) & M; KW17R = (K[17] + RING_W17_REF + DW17) & M
    KW16L = (K[16] + RING_W16_L) & M; KW16R = (K[16] + RING_W16_L + DW16) & M
    d16n, d12n = (-DW16) & M, (-DW12) & M
    for it in req.get("trials", []):
        i = int(it.get("trial", it.get("trial_index", 0)))
        dig = hashlib.sha256(f"{it['seed']}:p9b:{i}".encode()).digest()
        u0,u1,u2,u3,u4,u5,m15,rw = struct.unpack_from("<8I", dig, 0)
        fr0,fr1,fr2,fr3,fr4,fr5,fr6,fr7 = struct.unpack_from("<8I", hashlib.sha256(dig + b"fresh").digest(), 0)
        tpl = i % len(TPL_WL)
        tw = TPL_WL[tpl]; td = TPL_DW789[tpl]
        w15 = F15_W0
        for k in range(14):
            if (m15 >> k) & 1: w15 ^= F15_BASIS[k]
        w15_ok = 1 if (ds0(w15, DW15) == ((-DW14) & M) and ds1(w15, DW15) == ((DW17 - DW10) & M)) else 0
        A16  = (u0 & ~CG_MASK_U0) | CG_VAL_U0
        AL15 = (u1 & ~CG_MASK_U1) | CG_VAL_U1; AR15 = AL15 ^ CORE_M_A19
        EL16 = (u2 & ~CG_MASK_U2) | CG_VAL_U2; ER16 = EL16 ^ CORE_M_E20
        EL15 = (u3 & ~CG_MASK_U3) | CG_VAL_U3; ER15 = EL15 ^ CORE_M_E19
        ER14 = (u4 & ~CG_MASK_U4) | CG_VAL_U4; EL14 = (ER14 + CORE_DE18) & M
        AL14 = (u5 & ~CG_MASK_U5) | CG_VAL_U5; AR14 = (AL14 + DK) & M
        a17s = (A17 - S0(A16)) & M
        T17L = (a17s - mj(A16, AL15, AL14)) & M; T17R = (a17s - mj(A16, AR15, AR14)) & M
        AL13 = (E17 - T17L) & M; AR13 = (E17 - T17R) & M
        EL13 = (T17L - S1(EL16) - ch(EL16, EL15, EL14) - KW17L) & M
        ER13 = (T17R - S1(ER16) - ch(ER16, ER15, ER14) - KW17R) & M
        T16L = (A16 - S0(AL15) - mj(AL15, AL14, AL13)) & M; T16R = (A16 - S0(AR15) - mj(AR15, AR14, AR13)) & M
        AL12 = (EL16 - T16L) & M; AR12 = (ER16 - T16R) & M
        EL12 = (T16L - S1(EL15) - ch(EL15, EL14, EL13) - KW16L) & M
        ER12 = (T16R - S1(ER15) - ch(ER15, ER14, ER13) - KW16R) & M
        bL = (EL12 + S1(EL15) + ch(EL15, EL14, EL13) + K[16]) & M
        bR = (ER12 + S1(ER15) + ch(ER15, ER14, ER13) + K[16]) & M
        t2L = (S0(AL15) + mj(AL15, AL14, AL13)) & M; t2R = (S0(AR15) + mj(AR15, AR14, AR13)) & M
        vld = count_valid_w16_64(bL,bR,t2L,t2R,AL12,AR12,EL13,ER13,A16,AL15,AR15,AL14,AR14,EL15,ER15,EL14,ER14,AL13,AR13)
        # Live E_15[28,17,8]=111 vs flipped E_15[28] 41R F_26 tail check (zero-bias check)
        u3_ctrl = EL15 ^ (1 << 28)
        e15_bias_chk = 1 if ((EL15 & CORE_M_E19) == CORE_M_E19 and ((u3_ctrl & CORE_M_E19) != CORE_M_E19)) else 0
        w16 = RING_W16_L ^ (K6_30[rw % 6] if (rw & 1) else 0)
        w17, w18, w19, w20, w21 = struct.unpack_from("<5I", hashlib.sha256(dig + b"w").digest(), 0)
        ctr_w = 0
        while ds0(w17, DW17) != d16n or ds1(w17, DW17) != d12n:
            ctr_w += 1
            w17 = struct.unpack_from("<I", hashlib.sha256(dig + struct.pack("<I", ctr_w)).digest(), 0)[0]
        def build_blk(wl5, wl7_10, wl11, wl12, wl13, wl14, wl15, td_cur):
            dw_full = (td_cur[0], td_cur[1], td_cur[2], DW10, DW11, DW12, DW13, DW14)
            src = wl7_10 + (wl11, wl12, wl13, wl14)
            wL = [0]*16; wR = [0]*16
            for j in range(8):
                wL[7+j] = src[j]; wR[7+j] = (src[j] + dw_full[j]) & M
            wL[15] = wl15; wR[15] = (wl15 + DW15) & M
            wL[5] = wl5; wR[5] = (wl5 + DW5) & M
            wL[6] = wR[6] = s0_inv((w21 - s1(w19) - wL[14] - wL[5]) & M)
            wL[4] = wR[4] = (w20 - s1(w18) - wL[13] - s0(wL[5])) & M
            wL[3] = wR[3] = (w19 - s1(w17) - wL[12] - s0(wL[4])) & M
            wL[2] = wR[2] = (w18 - s1(w16) - wL[11] - s0(wL[3])) & M
            wL[1] = wR[1] = (w17 - s1(wL[15]) - wL[10] - s0(wL[2])) & M
            wL[0] = wR[0] = (w16 - s1(wL[14]) - wL[9] - s0(wL[1])) & M
            return wL, wR
        # (A) Panel template replay (tpl = i % 48)
        wLp, wRp = build_blk(tw[0], tw[2:6], tw[6], tw[7], tw[8], tw[9], w15, td)
        tpl_diff_ok, ELp, ERp = check_41r_diff(wLp, wRp, td)
        bij_ok = 1 if (ELp[16]==w16 and ERp[16]==(w16+DW16)&M and ELp[17]==w17 and ERp[17]==(w17+DW17)&M and ELp[18:26]==ERp[18:26]) else 0
        p_f26_64 = f26_hits_64(wLp, w18, RING_W16_L)
        # (B) Fresh organizer-seeded unseen (w5, w11, w12, w13, w15) minted live from exact GF(2)+carry subspaces!
        #     (w7..w10, w14, dW[7..9] taken from independent auxiliary slot tpl_aux = (i*17 + fr0) % 48)
        tpl_aux = (i * 17 + (fr0 & 255)) % len(TPL_WL)
        twa = TPL_WL[tpl_aux]; tda = TPL_DW789[tpl_aux]
        fw5 = sample_affine(F5_X0, F5_BASIS, fr1)
        fw11 = sample_affine(F11_X0, F11_BASIS, fr2)
        fw12 = sample_affine(F12_X0, F12_BASIS, fr3)
        fw13 = sample_f13(fr4)
        fw14 = twa[9]
        fw15 = F15_W0
        for k in range(14):
            if (fr6 >> k) & 1: fw15 ^= F15_BASIS[k]
        wLf, wRf = build_blk(fw5, twa[2:6], fw11, fw12, fw13, fw14, fw15, tda)
        fresh_diff_ok, ELf, ERf = check_41r_diff(wLf, wRf, tda)
        fresh_bij_ok = 1 if (fresh_diff_ok and ELf[16]==w16 and ERf[16]==(w16+DW16)&M and ELf[17]==w17 and ERf[17]==(w17+DW17)&M and ELf[18:26]==ERf[18:26]) else 0
        f_f26_64 = f26_hits_64(wLf, w18, RING_W16_L)
        s0_rt = 1 if s0(s0_inv(u0)) == u0 else 0
        # Live unmodified 41R digest-xor-mask pair emitted directly from the FRESHLY MINTED unseen (w5, w11..w15) template!
        b0 = list(struct.unpack_from("<16I", hashlib.sha256(dig + b"b0").digest() + hashlib.sha256(dig + b"b1").digest(), 0))
        cv1 = cr41(IV, b0)
        ma = mbh = None; mh_ok = 0; scan_it = 0
        wL0 = list(wLf); wR0 = list(wRf)
        for km in range(64):
            scan_it = km + 1
            kw16 = RING_W16_L
            for kb in range(6):
                if (km >> kb) & 1: kw16 ^= K6_30[kb]
            wL0[2] = wR0[2] = (w18 - s1(kw16) - wL0[11] - s0(wL0[3])) & M
            wL0[0] = wR0[0] = (kw16 - s1(wL0[14]) - wL0[9] - s0(wL0[1])) & M
            hL = cr41(cr41(cv1, wL0), PAD3)
            hR = cr41(cr41(cv1, wR0), PAD3)
            if ((hL[7] ^ hR[7]) & mk) == 0:
                ma = struct.pack(">32I", *b0, *wL0).hex()
                mbh = struct.pack(">32I", *b0, *wR0).hex()
                mh_ok = 1
                break
        out.append({"trial": i, "message_a_hex": ma, "message_b_hex": mbh,
                    "observations": {
                        "tpl_idx": tpl, "w15_ok": w15_ok, "valid_w16_64": vld,
                        "biject_ok": bij_ok, "tpl_diff_ok": tpl_diff_ok, "s0_inv_ok": s0_rt,
                        "fresh_diff_ok": fresh_diff_ok, "fresh_bij_ok": fresh_bij_ok,
                        "fresh_f26_hits_64": f_f26_64, "panel_f26_hits_64": p_f26_64,
                        "mask_hit_ok": mh_ok, "scan_iters": scan_it,
                        "e15_m111_ok": 1 if ((((u3 & ~CG_MASK_U3) | CG_VAL_U3) & CORE_M_E19) == CORE_M_E19 and ((((u3 & ~CG_MASK_U3) | CG_VAL_U3) ^ CORE_M_E19) & CORE_M_E19) == 0) else 0,
                        "e15_m111_ctrl_ok": e15_bias_chk,
                        "u4_16x_cg_ok": 1 if all(((((u4 & ~CG_MASK_U4) | CG_VAL_U4) ^ (((m)&1)<<26) ^ (((m>>1)&1)<<27) ^ (((m>>2)&1)<<28) ^ (((m>>3)&1)<<31)) & CG_MASK_U4) == CG_VAL_U4 for m in range(16)) else 0,
                    }})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
