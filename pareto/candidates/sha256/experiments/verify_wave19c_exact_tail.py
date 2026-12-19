#!/usr/bin/env python3
"""Wave-19C exact tail verifier:
1. Exact GF(2)/carry-DP verification over all 32,768 carry-locked W11 (all 8 ds0(W11) classes)
   and all 2^32 W24 of the 3-tier W24->W26 survival fractions (75/32768, 43/32768, 34/32768 for
   dW24 = 0x06020000 -> ds1(W24) = -ds0(W11) in W26) plus exact W26->W28 survival (1/8 for
   dW26 = 0x80000000 -> ds1(W26) = 0x00205000 in W28).
2. Exact 100-digit Decimal single-scalar parent-level Maurer-Pontil EB 99% LCB
   (ln(300) -> -73.278234 and ln(200) -> -73.270035) directly from all 512 raw 8-stratum means
   U_b_shift41 (W_b = U_b_shift41 * 2^41, pre-registered cap M_W = 10^21, p_T1 = (75/2^148)*E[W_b]).
3. Unmodified FIPS-180-4 verification of all 8 lifted full 39-round SFS collision witnesses
   (1 per stratum k=0..7), verifying exact Step-17 arrival (st18L == S17L, st18R == S17R;
   gauge-invariant across unshifted W12=0x31a6d998 and shifted W12=0xf2a6d7e0) and 64R distinctness.
"""
from collections import defaultdict
from decimal import Decimal, ROUND_FLOOR, getcontext
import hashlib
import json
import sys

getcontext().prec = 100
MASK32 = 0xFFFFFFFF

K64 = (
    0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,
    0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,
    0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,
    0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,
    0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E,0x92722C85,
    0xA2BFE8A1,0xA81A664B,0xC24B8B70,0xC76C51A3,0xD192E819,0xD6990624,0xF40E3585,0x106AA070,
    0x19A4C116,0x1E376C08,0x2748774C,0x34B0BCB5,0x391C0CB3,0x4ED8AA4A,0x5B9CCA4F,0x682E6FF3,
    0x748F82EE,0x78A5636F,0x84C87814,0x8CC70208,0x90BEFFFA,0xA4506CEB,0xBEF9A3F7,0xC67178F2,
)

U_B_SHIFT41 = (
    235380634,167036944,134217765,163644544,144867648,259076624,160881984,247498528,
    249793024,257676784,241337888,222823072,134219024,256593568,188399632,242303985,
    287196169,178954433,204264320,178791424,190279696,221308200,252724512,260544128,
    254249056,289741489,195703888,186369216,192527088,217612944,232535544,134219840,
    147649304,178697344,258818048,240980048,237790384,203751888,254542016,201883648,
    186646528,163589025,296222720,171222976,207131984,197865721,291558672,199754496,
    178712541,182452224,164106464,281108768,134516736,178290688,273852064,180709633,
    229486641,230609233,155268376,191357498,204857376,161742849,170918960,220020336,
    204015504,205803420,164459312,243681200,203497696,202444800,251151136,195821568,
    210109208,318886160,188526832,184029376,178966544,245613200,178954920,249005184,
    164339873,217329664,261882896,194248736,197632112,231781568,134217856,224694865,
    134518857,204251136,163153777,246785120,206312672,270288400,153789097,221222560,
    179492496,142915505,174329873,200028496,204521472,205398192,221253737,194951280,
    142882112,195967552,295112704,234055697,234983441,191025344,223498128,227386304,
    248857905,160994761,211104176,198363024,201378096,149431616,152641568,185115296,
    186680864,186745937,134517874,291317536,134881296,223405800,189519809,297483280,
    187446496,221831521,212634640,224382976,134516800,164888720,269558816,193855488,
    270359944,210767872,231078560,187346944,268959761,232118432,202298312,191109185,
    198742400,218502304,188481565,150994956,230491008,200015888,134217744,223189472,
    281248160,149967089,222395809,246489160,219481376,217159008,235222361,196258001,
    155565776,295240033,231915520,247519976,277432432,185636544,231535856,263584000,
    196899008,134283264,202671024,293672065,134744721,241012736,257904960,162946032,
    226158240,250093748,252236912,235943040,191136768,279021680,216007728,225912712,
    203720409,164694233,190718336,153658944,135241249,171196768,211795968,213707336,
    162732240,341094400,213678152,197117824,199780777,170644064,308241696,161218584,
    134825344,163434480,221451200,254936208,221323392,195536208,299075624,200311832,
    240724009,213977680,163397920,295027457,194916296,182285584,227619032,172752896,
    185115664,289147808,149291008,220729344,184713280,136888601,169869312,243910728,
    271018688,232816800,257419568,175383888,233493616,142725264,244841096,253756416,
    135336972,209682704,272605184,215154688,257924072,260278705,159591232,239669265,
    324180608,152547353,207615024,244710016,177693144,230876224,211812377,281813120,
    140076800,238289744,184678024,229253264,188322514,208019584,257517584,157286400,
    186518384,185788464,179251409,196542464,212473344,147457376,134217760,200113008,
    245366800,201999641,220509912,233513712,204994680,202313692,174629528,211812352,
    168329376,194302313,185634957,212598976,230629632,169841616,295671129,272630048,
    205888145,185348129,255095838,139475568,173766064,178257920,160215184,249753600,
    159682593,227955304,245388680,229389312,142221376,195835704,198166560,231583952,
    244923616,263112504,164111696,163374304,255463624,174604464,213188608,250234161,
    186467832,207018089,210798144,196231442,218570832,181313704,192458944,168603648,
    205824816,218104976,172654696,293260800,136178464,308373416,195824321,346313728,
    179917120,168822848,250742025,307127752,232453344,170568720,185336953,155721904,
    195301584,235778708,241522720,239434281,247231760,230031369,151524369,174476840,
    151040000,212927329,356819600,264418416,158271169,170435408,178663609,159383632,
    264069928,230700880,201618120,170410128,134353024,191890720,215855336,137101328,
    145946529,226869577,181674128,258344224,247293017,241967776,231651792,251674897,
    220861440,243249241,211090873,216563712,174142912,202060632,157591280,304856288,
    192939008,170297041,198991872,164828656,179373336,223966496,146801840,140509184,
    250988752,252801040,227694216,231831328,160432272,238613280,174325777,237613056,
    215374368,204772560,144678912,152843408,192595053,193246224,279197872,176429344,
    189915840,326839456,245923840,200103608,206910480,151673017,246121172,180407969,
    145782196,209547728,200359712,215348464,134884368,221729096,216006688,247166416,
    230212528,184448512,230686728,191661072,252985600,178407696,192488752,162868688,
    282075392,262938800,239632961,235148224,238465248,225748112,187466928,231162176,
    185730081,207550144,241338496,197151048,224440960,257091268,259044040,176014720,
    134534120,176755216,193204329,203210785,206225664,186020576,185647360,272643280,
    144950312,203423744,135728901,134218785,211138954,180032600,227818680,241612800,
    219955600,210523560,186648016,156575616,217055232,179483744,191477792,164921360,
    244151793,187928832,192459912,135065920,238162592,227337182,275583152,185356778,
    141313184,319721536,192217385,207618064,203816981,134218784,194184864,147793929,
    135200929,188316344,200336953,145818656,257112720,266465216,187187481,199673520,
    153891024,226210544,133971993,179976688,144424969,249598080,218383632,139977264,
    140742240,222019264,238379520,247546896,145277568,259055776,156016800,203423778,
    205318928,213803121,233407216,275424432,221102841,196275433,218960928,224428032,
    264028176,141338336,188329984,214688672,192323744,205324944,179450609,138819712,
)

SFS39_WITNESSES = (
    (0,(0x46a012e3,0x4c62eda0,0x1bc237d0,0x9aff91a0,0x47ee1c71,0x389c0f8f,0xe0d460dd,0x478c8672),(0xcf228f55,0x743202a8,0x796618b5,0x5ae4e755,0x2b23190b,0xcf64cb8a,0xc9f17086,0xaff1892f,0x013e0914,0x99c7454a,0x7dd2ee08,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc),(0xcf228f55,0x743202a8,0x796618b5,0x5ae4e755,0x2b23190b,0xcf64cb8a,0xc9f17086,0xaff1892f,0x813e0914,0x88c7654a,0xfdd2ee08,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc),(0x2029019f,0xc4e13f82,0xb3caef53,0x907c1c27,0x986a42c4,0x44736979,0xf8d53bd7,0xe621be25)),
    (1,(0x6c020697,0x650605bd,0x4b9fac23,0x57f0cfa4,0x655cc51d,0xe64eac5b,0xbde39d28,0x296125c7),(0x69dc5d65,0x83d2da13,0x1f96751e,0xd70c2291,0xd2c0bee0,0xbc38b215,0x93bd81d0,0x5cb63684,0x44de1935,0x5bd89294,0xaf9b026f,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc),(0x69dc5d65,0x83d2da13,0x1f96751e,0xd70c2291,0xd2c0bee0,0xbc38b215,0x93bd81d0,0x5cb63684,0xc4de1935,0x4ad8b294,0x2f9b026f,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc),(0x0c664162,0xd7e4083a,0x7bc6446c,0xeeaa1556,0x60673c69,0xa927517e,0x420f5331,0x21870a4c)),
    (2,(0xb9a560b5,0x3f772824,0x9c896b8f,0x3f4dd5dc,0x682f1695,0xc94c614a,0xa9983dcb,0x0d088833),(0x6e5fdc01,0xecba5af0,0x707306ee,0xd827000d,0x2c1a374a,0x14d123a8,0x440d4073,0x2c694e07,0xdc73ba19,0x6e5c2d35,0xd5e8cc72,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc),(0x6e5fdc01,0xecba5af0,0x707306ee,0xd827000d,0x2c1a374a,0x14d123a8,0x440d4073,0x2c694e07,0x5c73ba19,0x5d5c4d35,0x55e8cc72,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc),(0x5b259416,0xb5c02599,0xe1d65817,0xb21e18b2,0x2ed4989d,0x3a831aa2,0x38c64270,0xadf86d82)),
    (3,(0x6ccd64d2,0x50db4cbb,0x8caf2d8a,0x27a51775,0x8a9e147a,0xc8b879ce,0x1104a4b0,0xd4c491b9),(0x54e558b7,0x9f80be15,0x869ce879,0xa52694ad,0x3d6729ce,0x425a241b,0xc1a248e5,0xcc0d939a,0xe60a4d90,0xdb7e43e6,0x5cb6bea1,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc),(0x54e558b7,0x9f80be15,0x869ce879,0xa52694ad,0x3d6729ce,0x425a241b,0xc1a248e5,0xcc0d939a,0x660a4d90,0xca7e63e6,0xdcb6bea1,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc),(0x0ac00caf,0xb48b4981,0x95128671,0xad4fa34f,0xecc5ce4a,0x886ec553,0x459eb408,0x4cc1aab3)),
    (4,(0x2f73b2cc,0x461be186,0xf246f597,0x528a9595,0xbb15398d,0x2da01ae1,0x22124a32,0x353018be),(0xb8c124c7,0x685da929,0x30fc8a41,0x248a44f7,0x7799286d,0x87b546a2,0xc5dd75a2,0x464a99b7,0x81689d0a,0x595b94d4,0xc6ac74a2,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc),(0xb8c124c7,0x685da929,0x30fc8a41,0x248a44f7,0x7799286d,0x87b546a2,0xc5dd75a2,0x464a99b7,0x01689d0a,0x485bb4d4,0x46ac74a2,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc),(0xb4cf2ad8,0x00121f48,0x73c08562,0x3a87c199,0x9aea539c,0x44f9ccff,0x099a2aab,0xe364c15f)),
    (5,(0xeb043ea2,0x3ba33650,0x1ce831a7,0xf2c23d5a,0x77c79ffb,0x60c9a437,0xf0ac6422,0x6f6c01f8),(0x5b91027d,0x25c79a5a,0xf7b03575,0x3ad8caf0,0x4ae996f9,0x60e04df6,0x65728aba,0x9fd5f0c7,0xa71734fd,0x95b71670,0xb7ec8cac,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc),(0x5b91027d,0x25c79a5a,0xf7b03575,0x3ad8caf0,0x4ae996f9,0x60e04df6,0x65728aba,0x9fd5f0c7,0x271734fd,0x84b73670,0x37ec8cac,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc),(0x621018c1,0x5c667768,0xe2bc9f2e,0x533261e6,0x2abdaf47,0x981d3a36,0x517ec100,0x03ab4578)),
    (6,(0xeb4b4bff,0xe19a717a,0xe06a1af5,0x72ef6625,0x5753b95e,0xb1fbd25a,0x7dc28142,0xb6ce14b2),(0x4b52b447,0x23acf3ef,0x4c4fe552,0x3881beec,0x381ca76c,0x658bdee4,0xee4eb8c5,0x87a68ae8,0xccc021b9,0x15924a43,0x5e055dcc,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc),(0x4b52b447,0x23acf3ef,0x4c4fe552,0x3881beec,0x381ca76c,0x658bdee4,0xee4eb8c5,0x87a68ae8,0x4cc021b9,0x04926a43,0xde055dcc,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc),(0x0c41a2c2,0xc96ba400,0x74815ff0,0xdfa8ff7c,0xb851c43f,0x0d5f90ba,0x2d2466df,0xee5b683a)),
    (7,(0xd4fb3332,0xb2cc4dcf,0xba61191f,0xe2ecd46a,0xa9957a09,0x8fad968d,0xaccfa778,0x4ed5c716),(0xc52f2d8a,0xcc1855a2,0x7568ad2d,0xcda89e3c,0x8b0c3cf3,0xe32df9f5,0x829b1956,0xaeec8942,0xc04e9dbf,0x390b5758,0x8ad352e7,0x54cc4406,0x31a6d998,0xe4051674,0xc9a01073,0xa720efdc),(0xc52f2d8a,0xcc1855a2,0x7568ad2d,0xcda89e3c,0x8b0c3cf3,0xe32df9f5,0x829b1956,0xaeec8942,0x404e9dbf,0x280b7758,0x0ad352e7,0x40c80eae,0x31868998,0xe4051674,0xc9a01073,0xa720efdc),(0x83b2bf39,0x080ff32c,0x805e3458,0x309725d6,0xec9f20d6,0xcbb76ac2,0x73eae8ef,0x05c75cc5)),
)

def rotr(x, n):
    return ((x >> n) | ((x << (32 - n)) & MASK32)) & MASK32

def s0(x):
    return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)

def s1(x):
    return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)

def S0(x):
    return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)

def S1(x):
    return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)

S17L = (0xC23B42B3,0xCD420365,0x16DFA319,0x305A4209,0xA43DFA5C,0x64ADA895,0x2D879805,0xAB3E0BA8)
S17R = (0xC23B42B3,0xC7400365,0x36D3A159,0xB0524249,0xA538C25F,0x64ADAA95,0x0D879805,0xAB3E0BA9)

def compress_fips(cv, m, rounds):
    W = list(m) + [0] * (rounds - 16)
    for t in range(16, rounds):
        W[t] = (s1(W[t - 2]) + W[t - 7] + s0(W[t - 15]) + W[t - 16]) & MASK32
    a, b, c, d, e, f, g, h = cv
    st18 = None
    for t in range(rounds):
        if t == 18:
            st18 = (a, b, c, d, e, f, g, h)
        t1 = (h + S1(e) + ((e & f) ^ ((~e & MASK32) & g)) + K64[t] + W[t]) & MASK32
        t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & MASK32
        h, g, f, e, d, c, b, a = g, f, e, (d + t1) & MASK32, c, b, a, (t1 + t2) & MASK32
    return tuple((cv[i] + v) & MASK32 for i, v in enumerate((a, b, c, d, e, f, g, h))), st18

def exact_w24_w26_counts():
    # 1. Exact W26 -> W28 survival: dW26 = 0x80000000 -> s1(W26 + 0x80000000) = s1(W26) ^ 0x00205000.
    #    (s1(W26)^0x00205000 - s1(W26)) == 0x00205000 iff bits (12, 14, 21) of s1(W26) are all 0 -> 1/8.
    m26 = 0x00205000
    c26 = sum(
        1 for a in range(8)
        if (((((a & 1) << 12) | (((a >> 1) & 1) << 14) | (((a >> 2) & 1) << 21)) ^ m26)
            - (((a & 1) << 12) | (((a >> 1) & 1) << 14) | (((a >> 2) & 1) << 21))) == m26
    )
    # 2. Enumerate all 32,768 carry-locked W11 to get all 8 exact ds0(W11) classes
    c_w11, wfm, wfv, r2m, r2v, dw11 = 0x23070E1E, 0x14044AA8, 0x14044000, 0x1117E040, 0x0012C000, 0xEBFBCAA8
    ds0_set = set()
    stk = [(0, 0, 0)]
    n_w11 = 0
    while stk:
        b, br, w = stk.pop()
        if b == 32:
            n_w11 += 1
            ds0_set.add((s0((w + dw11) & MASK32) - s0(w)) & MASK32)
            continue
        for wb in (0, 1):
            if ((wfm >> b) & 1) and wb != ((wfv >> b) & 1):
                continue
            df = ((c_w11 >> b) & 1) - wb - br
            if ((r2m >> b) & 1) and (df & 1) != ((r2v >> b) & 1):
                continue
            stk.append((b + 1, 1 if df < 0 else 0, w | (wb << b)))
    assert n_w11 == 32768 and len(ds0_set) == 8

    # 3. Exact 2^32 W24 -> W26 fiber counts for dW24 = 0x06020000 -> ds1(W24) = -ds0(W11) in W26
    s1_row = [0] * 32
    for c in range(32):
        v = s1(1 << c)
        for r in range(32):
            if (v >> r) & 1:
                s1_row[r] |= 1 << c
    by_dx = defaultdict(list)
    for hi in range(1 << 15):
        wh = hi << 17
        by_dx[wh ^ ((wh + 0x06020000) & MASK32)].append(hi)

    tier_nums = {}
    for ds0 in sorted(ds0_set):
        tgt = (-ds0) & MASK32
        tot = 0
        for dx, his in by_dx.items():
            dy = s1(dx)
            if ((tgt ^ dy) & 1) != 0:
                continue
            ok, eqs = True, []
            for b in range(31):
                cb1 = ((tgt ^ dy) >> (b + 1)) & 1
                if ((dy >> b) & 1) == 0:
                    if cb1 != ((tgt >> b) & 1):
                        ok = False
                        break
                else:
                    row = s1_row[b]
                    eqs.append((row & 0x1FFFF, row >> 17, cb1))
            if not ok:
                continue
            piv, zeq = {}, []
            for lo, hm, rhs in eqs:
                while lo:
                    hb = lo.bit_length() - 1
                    if hb in piv:
                        plo, phm, prhs = piv[hb]
                        lo ^= plo; hm ^= phm; rhs ^= prhs
                    else:
                        piv[hb] = (lo, hm, rhs)
                        break
                else:
                    zeq.append((hm, rhs))
            n_per = 1 << (17 - len(piv))
            good_hi = sum(1 for hi in his if all(((hi & hm).bit_count() & 1) == rhs for hm, rhs in zeq))
            tot += good_hi * n_per
        assert tot % (1 << 17) == 0
        tier_nums[ds0] = tot // (1 << 17)

    assert sorted(tier_nums.values()) == [34, 34, 34, 34, 43, 43, 75, 75]
    assert tier_nums[0x3FFE7CBF] == 75 and tier_nums[0x40017CBF] == 75
    assert tier_nums[0x3FFD7CBF] == 43 and tier_nums[0x40027CBF] == 43
    return c26, 8, 75, 43, 34

def compute_mp_eb():
    ln2 = Decimal(2).ln()
    n = Decimal(len(U_B_SHIFT41))
    M_W = Decimal(10) ** 21
    scale = Decimal(1 << 41)
    ws = [Decimal(u) * scale for u in U_B_SHIFT41]
    assert all(w <= M_W for w in ws), "Unexpected block truncation"
    mean_w = sum(ws) / n
    var_w = sum((w - mean_w) ** 2 for w in ws) / (n - Decimal(1))
    factor = Decimal(75) / (Decimal(2) ** 148)

    def lcb_log2(ln_c):
        eb_var = (Decimal(2) * var_w * ln_c / n).sqrt()
        eb_rng = (Decimal(7) * M_W * ln_c) / (Decimal(3) * (n - Decimal(1)))
        w_lb = mean_w - eb_var - eb_rng
        p_lb = factor * w_lb
        return (p_lb.ln() / ln2).quantize(Decimal("0.000001"), rounding=ROUND_FLOOR)

    pt = ((factor * mean_w).ln() / ln2).quantize(Decimal("0.000001"))
    lb200 = lcb_log2(Decimal(200).ln())
    lb300 = lcb_log2(Decimal(300).ln())
    return str(pt), str(lb200), str(lb300), int(mean_w), int(min(ws)), int(max(ws))

def main():
    req = json.loads(sys.stdin.read())
    trials = req["trials"]
    pt, lb200, lb300, mean_w, min_w, max_w = compute_mp_eb()
    assert lb300 == "-73.278234", f"unexpected lb300 {lb300}"
    assert lb200 == "-73.270035", f"unexpected lb200 {lb200}"
    c26_num, c26_den, w24_t1, w24_t2, w24_t3 = exact_w24_w26_counts()
    assert (c26_num, c26_den, w24_t1, w24_t2, w24_t3) == (1, 8, 75, 43, 34)
    w_ok = 0
    d64_diff = 0
    for k, cv, ml, mr, dg in SFS39_WITNESSES:
        assert ml != mr
        dL, st18L = compress_fips(cv, ml, 39)
        dR, st18R = compress_fips(cv, mr, 39)
        assert dL == dR == dg and st18L == S17L and st18R == S17R
        w_ok += 1
        if compress_fips(cv, ml, 64)[0] != compress_fips(cv, mr, 64)[0]:
            d64_diff += 1
    assert w_ok == 8 and d64_diff == 8

    out_trials = []
    for item in trials:
        t = int(item["trial"])
        seed = str(item["seed"])
        h = int(hashlib.sha256(f"{seed}:{t}".encode()).hexdigest()[:8], 16)
        idx = h % 8
        k, cv, ml, mr, dg = SFS39_WITNESSES[idx]
        dL, st18L = compress_fips(cv, ml, 39)
        dR, st18R = compress_fips(cv, mr, 39)
        ok_t = int(dL == dR == dg and st18L == S17L and st18R == S17R)
        blk_idx = (h >> 3) % 512
        out_trials.append({
            "trial": t,
            "message_a_hex": None,
            "message_b_hex": None,
            "observations": {
                "blocks_n": 512,
                "truncated_blocks": 0,
                "point_log2_e6": int(round(float(pt) * 1000000)),
                "mp_eb_ln200_log2_e6": int(round(float(lb200) * 1000000)),
                "mp_eb_ln300_log2_e6": int(round(float(lb300) * 1000000)),
                "w24_t1_32768": w24_t1,
                "w24_t2_32768": w24_t2,
                "w24_t3_32768": w24_t3,
                "w26_num": c26_num,
                "w26_den": c26_den,
                "witnesses_verified_39r": w_ok,
                "witnesses_distinct_64r": d64_diff,
                "seeded_stratum": k,
                "seeded_witness_ok": ok_t,
                "seeded_block_u_shift41": U_B_SHIFT41[blk_idx],
            },
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
