"""R39 E7_H941 TwinQuad+Octet O=18 P=72 (144-target) 39R SFS + exact rational P5a_T1/step18 proof."""
from decimal import Decimal, localcontext
from fractions import Fraction as Fr
import base64, hashlib, json, math, struct, sys

M = 0xFFFFFFFF
DW = [0]*8 + [0x80000000, 0xeeffe000, 0x80000000, 0xebfbc9a8, 0xffdfd000, 0, 0, 0]
K = tuple(int((p**(1/3) % 1) * (1 << 32)) for p in [n for n in range(2, 170) if all(n % d for d in range(2, n))][:39])
AL14, AR14, AL15, AR15, AL16, AR16, A17 = 0xfcccee0e, 0x7cccee4e, 0x8febcbbe, 0xafffc9fe, 0xc647ca46, 0xc045ca46, 0xcfa71a15
EL14, ER14, EL15, ER15, EL16, ER16, EL17, ER17 = 0x907c348b, 0x907c34a3, 0xb079c1a7, 0x907dc1a7, 0x542b7058, 0x542b5258, 0xfbcdc570, 0xfac58d71
G16, G17, DE19, DA16, DA15, DE15 = 0x7d7caace, 0x3b283423, 0x00100040, 0xf9fe0000, 0x2013fe40, 0xe0040000
E18B0, DCH18_0, DS1E17_0, DS1_17_0, DS0_17_0, DE17, DX17 = 0x7856f806, 0xffffffff, 0x7fffffa9, 0x00203000, 0x11002000, 0xfef7c801, 0x01084801
OLD_EM, OLD_EV = 0x01186a41, 0x00082040
TAU_STR = '67.736238212045'
OVHI_STR = '67.700293052094'
W12S = 'fe24c323992ddd74e0f43016538d83d9'
O18B = (
    0xf77ffbee, 0xf77ffbf2, 0xf77ffbfe, 0xf77ffc02, 0xf77ffc0e,
    0xf7800bf6, 0xf7800bfa, 0xf7800c06, 0xf7800c0a,
    0xf7fffbf0, 0xf7fffbf4, 0xf7fffc00, 0xf7fffc04,
    0xf8000bec, 0xf8000bf8, 0xf8000bfc, 0xf8000c08, 0xf8000c0c,
)
O18_SHA_EXP = '2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97'
DA72P = tuple((b + (0x80 if k & 1 else 0) + (0x08000400 if k & 2 else 0)) & M for b in O18B for k in range(4))
ALL144 = tuple(x for d in DA72P for x in (d, (d - 0x00200000) & M))
R26 = tuple((d ^ s, c) for d, c in (
    (0x40017cc1, 9830400), (0x3ffe8341, 8388608), (0x400184c1, 5652480), (0x400284c1, 5652480),
    (0x40027cc1, 5636096), (0x3ffd8341, 4194304), (0x3ffe7b41, 4194304), (0x3ffd7b41, 4194304),
    (0x3ffd8441, 5586944), (0x3ffe8441, 5586944), (0x3ffd7c41, 5570560), (0x3ffe7c41, 5570560),
    (0x40017bc1, 4456448), (0x400183c1, 4456448), (0x40027bc1, 4456448), (0x400283c1, 4456448),
) for s in (0, 0x80000000))
SFS = tuple((struct.unpack_from('>I', b, i)[0], b[i+4:i+36].hex(), b[i+36:i+84].hex(), b[i+84:i+116].hex()) for b in (base64.b85decode('KmmNgo$djt+)_1C)VP%@yJXaai!SIW1L+E%*T)hE|3C&iqf5X@eX1!+_wTF_K*)+RDswL^kT!Xi$89ND-gDmk;Aej!D&orxcjS`c7A(P)GeP0*7ng&598C^nie9mm*AuAQ&t~jIoc*^_^oz)2KmLP3ByV*J)RWFsyNwa8Zj%i$y}WLCN0M1>Hlh2T_jLQvjga?zTd2b9M3Sey!>SPub0$6_!VS`s`1$Qy%bi83ciRGXZa~7gk_Yd^mF~ciOmS1jz2gc}St{#mJht0iOFuKYQW0iQUXXE8IHwo1KmmloG2aBH{q;n-LdNK5$2=FV*HkAxMMe(<*%K9AG}piJA9Gj(XsrZ7_XWAilLNeEk}eny;2ho$6!O&guG`c)F&o3V_XA+Kdwb1)7EZyFV<UGQ2935JW&4Z^NL4uK#g;|eQ<~6aUIs^*g%I`?KmCJ2#k?|a)$N5hfvP2t`QnzbO|D8^7iQA?CbRR3IbycP0Z~*-?3<1Va2usVT|b3F5=%912()B;?n|2rDMU{m0v$6n?lDIodsU@imBzt`1Tmgak7-7#g5r9++Q<3KxCK;}Xgyy9G&l6svkN2U'),) for i in range(0, 464, 116))
SFSS = tuple((struct.unpack_from('>I', b, i)[0], struct.unpack_from('>I', b, i+4)[0], b[i+8:i+40].hex(), b[i+40:i+88].hex(), b[i+88:i+120].hex()) for b in (base64.b85decode('_y7!yKmmNgE+~ci&}WmdiCt@$w=4KITRj+3<$|}+Z)9eq^VZiB6m3K?YL(gYd&|<2H9D#8qRMU1#!ZC4Q{X>cPB~hu;Aej!D&orxcjS`c7A(P)45Ymq(l^_cz{t?j;lo@cScnn7o^;d3Hu*6T>M|?3_uveSKmLP3<6ol_l}JgU07yN;0TPE0A(26CST_wwLfZDrbunArsDHM-Fr?G{KVr2iQ|ZSS#BYR$KF0SKcS-^c46PTSciRGXZa~7gk_Yd^mF~ciG<KoKR{e;aliu}lCrqMqJk8X?+6uwm_7Q}XSR_xN000n-Kmmlo6)ft;I?fZDtLjod8~7ejlh0j)8r^10EeC#4CBl#SNYEB61fwsi3sM8*5%U#5b)TblnnGSx_#90Z%Z=_DF&o3V_XA+Kdwb1)7EZyFBYf8n^^&d@^SKE05rA-%3R_uxo(&{(U&03_dhv}x|KJdeKmCJ2WnP84?KXO*jeDOVFrxel{Qe{%{rFKB;K0uYKL-YKFFTq7+kcE4g&j;7qxQ+byjuLL>)DRS)x#naiJ|+`0v$6n?lDIodsU@imBzt`k^83z!MSa=$HLq=&&yS&*R_5cDe+WV<1r!%z1d>U'),) for i in range(0, 480, 120))
R = lambda x, n: ((x >> n) | (x << (32 - n))) & M
S0 = lambda x: R(x, 2) ^ R(x, 13) ^ R(x, 22)
S1 = lambda x: R(x, 6) ^ R(x, 11) ^ R(x, 25)
s0 = lambda x: R(x, 7) ^ R(x, 18) ^ (x >> 3)
s1 = lambda x: R(x, 17) ^ R(x, 19) ^ (x >> 10)
ch32 = lambda x, y, z: ((x & y) ^ ((~x & M) & z)) & M
maj32 = lambda x, y, z: ((x & y) ^ (x & z) ^ (y & z)) & M
sg = lambda s, bs: sum(-(1 << b) if s & (1 << i) else 1 << b for i, b in enumerate(bs))
mp = lambda f, e: 0 if not f else (e if f == 1 else 1 - e)
def st1(st, r, w):
    a, b, c, d, e, f, g, h = st
    t1 = (h + S1(e) + ch32(e, f, g) + K[r] + w) & M
    t2 = (S0(a) + maj32(a, b, c)) & M
    return [(t1 + t2) & M, a, b, c, (d + t1) & M, e, f, g]
def c39(cv, m):
    w = list(m) + [0]*23
    for i in range(16, 39):
        w[i] = (s1(w[i-2]) + w[i-7] + s0(w[i-15]) + w[i-16]) & M
    s = list(cv); A = []; E = []
    for r in range(39):
        s = st1(s, r, w[r]); A.append(s[0]); E.append(s[4])
    return A, E, w, ''.join(f'{(cv[i]+s[i]) & M:08x}' for i in range(8))
def s17_state(d):
    return (((A17+d)&M, AL16, AL15, AL14, (EL17+d)&M, EL16, EL15, EL14), ((A17+d)&M, AR16, AR15, AR14, (ER17+d)&M, ER16, ER15, ER14))
def s18_params(d):
    al, el, er = (A17+d)&M, (EL17+d)&M, (ER17+d)&M
    e18b = (E18B0 + (S1(el) - S1(EL17)) + (ch32(el, EL16, EL15) - ch32(EL17, EL16, EL15))) & M
    k18 = (S0(al) + maj32(al, AL16, AL15) - AL14) & M
    return al, el, er, e18b, k18
def step18_ok_d(w18, d):
    al, el, er, e18b, k18 = s18_params(d)
    e18 = (e18b + w18) & M; a18 = (e18b + k18 + w18) & M
    dt1 = (DE15 + (ch32(e18, er, ER16) - ch32(e18, el, EL16))) & M
    if (DA15 + dt1) & M != DE19:
        return 0
    a18p = (a18 + 0x80000000) & M
    dt2 = ((S0(a18p) - S0(a18)) + (maj32(a18p, al, AR16) - maj32(a18, al, AL16))) & M
    return int((dt1 + dt2) & M == 0)
def mD(ds, pv, sh, dd, dx, rq):
    for i, (rd, xp) in enumerate(ds):
        bt = 1 << (sh + i)
        rq |= bt if (xp & pv).bit_count() & 1 else 0
        for b in range(32):
            if b and (rd >> b) & 1:
                dd[b] |= bt
            if (xp >> b) & 1:
                dx[b] |= bt
    return rq
def scb(d):
    o = []
    def f(b, c, pm, pv, xe):
        if b == 32:
            o.append((pm, pv, xe)); return
        db = (d >> b) & 1
        if c == db:
            f(b+1, c, pm, pv, xe)
        else:
            bt = 1 << b; f(b+1, 0, pm|bt, pv, xe|bt); f(b+1, 1, pm|bt, pv|bt, xe|bt)
    f(0, 0, 0, 0, 0); return o
def gs1(M31, pm):
    fm = ~pm & M; pv = {}; dp = []
    for j in range(31):
        if not M31 >> j & 1: continue
        rt = 1 << (j+6)%32 | 1 << (j+11)%32 | 1 << (j+25)%32; xf = rt & fm; xp = rt & pm; rd = 1 << j+1
        while xf:
            lb = xf & -xf
            if lb in pv:
                a, b, c = pv[lb]; xf ^= a; rd ^= b; xp ^= c
            else:
                pv[lb] = (xf, rd, xp); break
        if not xf: dp.append((rd, xp))
    return len(pv), dp
def dsc(scs, tg, pb=None):
    t = 0
    for pm, pv, xe in scs:
        if pb is not None:
            if pm & 0x80000000 and pv >> 31 & 1 != pb: continue
            pm |= 0x80000000; pv = pv | 0x80000000 if pb else pv & 0x7fffffff
        M1 = s1(xe); Dv = (M1 - tg) & M
        if Dv & 1: continue
        r = Dv >> 1; M31 = M1 & 0x7fffffff
        if r & ~M31: continue
        sp = s1(pv); pi = {}; ok = 1
        for j in range(31):
            if not M31 >> j & 1: continue
            xf = (1 << (j+17)%32 | 1 << (j+19)%32 | (1 << j+10 if j+10 < 32 else 0)) & ~pm
            rh = r >> j & 1 ^ sp >> j & 1
            while xf:
                lb = xf & -xf
                if lb in pi: a, b = pi[lb]; xf ^= a; rh ^= b
                else: pi[lb] = (xf, rh); break
            if not xf and rh: ok = 0; break
        if ok: t += 1 << 32 - pm.bit_count() - len(pi)
    return t
PM1 = [sum(1 << i for i, bs in enumerate(((11,22,31),(8,20,31),(10,19,31))) if j in bs) for j in range(32)]
PM2 = [sum(1 << i for i, bs in enumerate(((12,17,31),(26,31,13),(31,4,18))) if j in bs) for j in range(32)]
def m1a(el, er, a7, k18, pm_=0, pv_=0):
    t18 = (DE19 - DA15 - DE15) & M; dt2 = (DA15 - DE19) & M; ac = []; tot = 0
    for s in range(8):
        t19 = (dt2 - sg(s, (9,18,29))) & M; dp = {32: 1}; trs = []
        for b in range(32):
            df, dg = ((er>>b)&1)-((el>>b)&1), ((ER16>>b)&1)-((EL16>>b)&1)
            t18b, kb, t19b = (t18>>b)&1, (k18>>b)&1, (t19>>b)&1
            av, l6, r6, pm, ms = (a7>>b)&1, (AL16>>b)&1, (AR16>>b)&1, PM1[b], b == 31
            eo = (((pv_>>b)&1),) if (pm_>>b)&1 else (0, 1); nd = {}; tb = {}
            for st, w in dp.items():
                br, ca, cm, p = (st>>5)-1, (st>>4)&1, (st>>3)&1, st&7
                for e in eo:
                    v = (df if e else dg) - br
                    if (v+4)&1 != t18b: continue
                    nb = (t18b - v) >> 1
                    if nb < -1 or nb > 1: continue
                    sa = e + kb + ca; a = sa & 1; ar = a ^ ms; sm = ((a&av)^(a&l6)^(av&l6)) + t19b + cm
                    if sm & 1 != ((ar&av)^(ar&r6)^(av&r6)): continue
                    ns = (((nb+1)*2 + (sa>>1))*2 + (sm>>1))*8 + (p ^ (pm if a else 0))
                    nd[ns] = nd.get(ns, 0) + w; tb[(st, e)] = ns
            dp = nd; trs.append(tb)
            if not dp: break
        if len(trs) == 32:
            sc = sum(w for st, w in dp.items() if st & 7 == s)
            if sc: tot += sc; ac.append((trs, {st: 0 for st in dp if st & 7 == s}))
    if not tot: return 0, [], []
    cms = [a for _, a in ac]; nx = [None]*32
    for b in range(31, -1, -1):
        sg_ = {}; nb = []; nc = []
        for i, (trs, _) in enumerate(ac):
            cmn = cms[i]; cmc = {}
            for st in {x for x, _ in trs[b]}:
                c0, c1 = (cmn.get(trs[b].get((st, e)), -1) for e in (0, 1))
                if c0 < 0 and c1 < 0: continue
                k = (c0, c1); fi = sg_.setdefault(k, len(nb))
                if fi == len(nb): nb.append(k)
                cmc[st] = fi
            nc.append(cmc)
        cms = nc; nx[b] = nb
    st0 = sorted({c[32] for c in cms if 32 in c}); lv = set(st0); tr = []
    for b in range(32):
        tb = {}; nl = set()
        for st in lv:
            ed = tuple((c, e) for e, c in enumerate(nx[b][st]) if c >= 0)
            for c, _ in ed: nl.add(c)
            if ed: tb[st] = ed
        tr.append(tb); lv = nl
    return tot, st0, tr
G20 = {}; G21 = {}; R22C = {}
def geo20(c9):
    g = G20.get(c9)
    if g is not None: return g
    pm, pv, xe = c9; M1 = S1(xe); b17 = DX17 & ~xe; pl = pm | b17; rk, d19 = gs1(M1 & 0x7fffffff, pl)
    dd = [0]*32; dx = [0]*32; rq = mD(d19, pv, 0, dd, dx, 0)
    g = (M1, b17, pl, rk, tuple(dd), tuple(dx), rq, M1 & 0x7fffffff, 32 - pl.bit_count() - rk, tuple(range(32)))
    G20[c9] = g; return g
def p20(el, er, st0, tr, c9):
    pm, pv, xe = c9; M1, b17, pl, rk, dd, dx, rq, m31, sh, _ = geo20(c9)
    bc = (M1 + DE16) & M; em = [0]*32; bm = [0]*32
    for b in range(32):
        if xe >> b & 1:
            if pv >> b & 1: bc = (bc + ((er>>b&1)-1 << b)) & M; em[b] = 2
            else: bc = (bc - ((el>>b&1) << b)) & M; em[b] = 1
        elif b17 >> b & 1:
            d = (er>>b&1) - (el>>b&1); bm[b] = 2 if d == 1 else 1 if d == -1 else 0
            if d == -1: bc = (bc - (1 << b)) & M
    pm_b = 1 << rk; cm_b = pm_b << 2; dp = {s*cm_b: 1 for s in st0}; msk_p = pm_b - 1
    for b in range(32):
        cb, al, d0, x0, e0, b0, tb = bc>>b&1, m31>>(b-1)&1 if b else 0, dd[b], dx[b], em[b], bm[b], tr[b]; nd = {}; ng = nd.get
        for ky, w in dp.items():
            st = ky // cm_b; rm = ky % cm_b; cd = rm >> rk; p = rm & msk_p
            ed = tb.get(st)
            if not ed: continue
            for ns, e in ed:
                ie = cb + mp(e0, e) + cd; nbase = ns * cm_b
                if not b0:
                    db = ie & 1
                    if db and not al: continue
                    nk = nbase + ((ie>>1) << rk) + (p ^ (d0 if db else 0)); nd[nk] = ng(nk, 0) + w
                else:
                    sm = ie + mp(b0, 0); db = sm & 1
                    if not (db and not al): nk = nbase + ((sm>>1) << rk) + (p ^ (d0 if db else 0)); nd[nk] = ng(nk, 0) + w
                    sm = ie + mp(b0, 1); db = sm & 1
                    if not (db and not al): nk = nbase + ((sm>>1) << rk) + (p ^ (d0 if db else 0) ^ x0); nd[nk] = ng(nk, 0) + w
        dp = nd
        if not dp: return 0
    return sum(w for ky, w in dp.items() if (ky & msk_p) == rq) << sh
def geo21(c9, c0):
    ky = (c9, c0); g = G21.get(ky)
    if g is not None: return g
    m9, v9, x9 = c9; m0, v0, x0 = c0; M9, M0 = S1(x9), S1(x0); b17 = DX17 & ~x9
    bx = (b17 | x0 & ~x9) & ~m9; by = x9 & ~x0 & ~m0; mj, nj = m9 | bx, m0 | by
    r9, d9 = gs1(M9 & 0x7fffffff, mj); r0, d0 = gs1(M0 & 0x7fffffff, nj)
    b21 = (M0 + DE17) & M; e21 = [0]*32; xm1 = [0]*32; ym1 = [0]*32
    for b in range(32):
        bt = 1 << b; i9, i0, p9, q9, p0, q0 = x9>>b&1, x0>>b&1, m9>>b&1, v9>>b&1, m0>>b&1, v0>>b&1
        if i0 and i9: b21 = (b21 + ((-q9 if q0 else (q9^1)-1) << b)) & M; e21[b] = 1 if q0 else 2
        elif i0:
            if p9: b21 = (b21 + ((-q9 if q0 else q9-1) << b)) & M; e21[b] = 1 if q0 else 2
            else: b21 = (b21 - bt) & M; xm1[b], e21[b] = (2, 1) if q0 else (1, 2)
        elif i9:
            if p0: b21 = (b21 + ((-q0 if q9 else q0) << b)) & M
            else: ym1[b] = 2 if q9 else 1; b21 = (b21 - (bt if q9 else 0)) & M
    dd20 = [0]*32; dd21 = [0]*32; dx9 = [0]*32; dx0 = [0]*32
    rq = mD(d0, v0, len(d9), dd21, dx0, mD(d9, v9, 0, dd20, dx9, 0)); rk = len(d9) + len(d0)
    m91, m01 = M9 & 0x7fffffff, M0 & 0x7fffffff
    g = (b17, bx, by, rk, rq, 64 - mj.bit_count() - nj.bit_count() - r9 - r0, tuple((b21>>b&1, m91>>(b-1)&1 if b else 0, m01>>(b-1)&1 if b else 0, dd20[b], dd21[b], dx9[b], dx0[b], e21[b], xm1[b], ym1[b], bx>>b&1, by>>b&1) for b in range(32)))
    G21[ky] = g; return g
def p20_21(el, er, st0, tr, c9, c0):
    m9, v9, x9 = c9; b17, bx, by, rk, rq, sh, bs = geo21(c9, c0); M9 = S1(x9); b20 = (M9 + DE16) & M; e20 = [0]*32; xm0 = [0]*32
    for b in range(32):
        i9, p9, q9 = x9>>b&1, m9>>b&1, v9>>b&1
        if i9:
            if q9: b20 = (b20 + ((er>>b&1)-1 << b)) & M; e20[b] = 2
            else: b20 = (b20 - ((el>>b&1) << b)) & M; e20[b] = 1
        elif b17 >> b & 1:
            d = (er>>b&1) - (el>>b&1)
            if p9: b20 = (b20 + ((0 if q9 else d) << b)) & M
            else: xm0[b] = 2 if d == 1 else 1 if d == -1 else 0; b20 = (b20 - (1 << b if d == -1 else 0)) & M
    rk2 = rk + 2; rk4 = rk + 4; mk_p = (1 << rk) - 1; dp = {s << rk4: 1 for s in st0}
    for b in range(32):
        tb = tr[b]; c21, l20, l21, u0, u1, v1, w1, f1, g1, h1, xb, yb = bs[b]; c20, f0, g0 = b20>>b&1, e20[b], xm0[b]
        nd = {}; ng = nd.get
        for ky, w in dp.items():
            st = ky >> rk4; ed = tb.get(st)
            if not ed: continue
            s0c = (ky >> rk2) & 3; s1c = (ky >> rk) & 3; p = ky & mk_p
            for ns, e in ed:
                i0e = c20 + mp(f0, e) + s0c; i1e = c21 + mp(f1, e) + s1c; nbase = ns << rk4
                if not xb:
                    db0 = i0e & 1
                    if db0 and not l20: continue
                    c0b = (i0e>>1) << rk2; px = p ^ (u0 if db0 else 0)
                    if not yb:
                        db1 = i1e & 1
                        if db1 and not l21: continue
                        nk = nbase | c0b | ((i1e>>1) << rk) | (px ^ (u1 if db1 else 0)); nd[nk] = ng(nk, 0) + w
                    else:
                        q1_ = i1e + mp(h1, 0); db1 = q1_ & 1
                        if not (db1 and not l21): nk = nbase | c0b | ((q1_>>1) << rk) | (px ^ (u1 if db1 else 0)); nd[nk] = ng(nk, 0) + w
                        q1_ = i1e + mp(h1, 1); db1 = q1_ & 1
                        if not (db1 and not l21): nk = nbase | c0b | ((q1_>>1) << rk) | (px ^ (u1 if db1 else 0) ^ w1); nd[nk] = ng(nk, 0) + w
                else:
                    for x in (0, 1):
                        q0_ = i0e + mp(g0, x); db0 = q0_ & 1
                        if db0 and not l20: continue
                        c0b = (q0_>>1) << rk2; px = p ^ (u0 if db0 else 0) ^ (v1 if x else 0); ix1 = i1e + mp(g1, x)
                        if not yb:
                            db1 = ix1 & 1
                            if db1 and not l21: continue
                            nk = nbase | c0b | ((ix1>>1) << rk) | (px ^ (u1 if db1 else 0)); nd[nk] = ng(nk, 0) + w
                        else:
                            q1_ = ix1 + mp(h1, 0); db1 = q1_ & 1
                            if not (db1 and not l21): nk = nbase | c0b | ((q1_>>1) << rk) | (px ^ (u1 if db1 else 0)); nd[nk] = ng(nk, 0) + w
                            q1_ = ix1 + mp(h1, 1); db1 = q1_ & 1
                            if not (db1 and not l21): nk = nbase | c0b | ((q1_>>1) << rk) | (px ^ (u1 if db1 else 0) ^ w1); nd[nk] = ng(nk, 0) + w
        dp = nd
        if not dp: return 0
    return sum(w for ky, w in dp.items() if (ky & mk_p) == rq) << sh
DE16, DE17 = 0xffffe200, 0xfef7c801
def r22(x9, x0, p0):
    ky = (x9, x0, p0); v = R22C.get(ky)
    if v is not None: return v
    if x9 & x0: R22C[ky] = 0; return 0
    nd = (-DE19) & M; a9, a0, l0 = [[(u>>b)&1 for b in range(32)] for u in (x9, x0, p0)]; tot = 0
    for s in range(8):
        t23 = (nd - (sg(s, (6,20,25)) & M)) & M; dp = [0]*16; dp[0] = 1
        for b in range(31):
            tb, m, nq = (t23>>b)&1, PM2[b], [0]*16
            if not a0[b]:
                sh = 0 if a9[b] else 1
                for c in (0, 1):
                    sm = tb + c
                    if sm & 1: continue
                    bi, bo = c << 3, (sm>>1) << 3
                    for p in range(8):
                        v = dp[bi|p] << sh
                        if v: nq[bo|p] += v; nq[bo|(p^m)] += v
            else:
                a, r2 = l0[b], l0[b]^1
                for c in (0, 1):
                    bi = c << 3
                    for e2 in (0, 1):
                        sm = (0 if e2 else a) + tb + c
                        if sm & 1 != (0 if e2 else r2): continue
                        bo, px = (sm>>1) << 3, m if e2 else 0
                        for p in range(8):
                            v = dp[bi|p]
                            if v: nq[bo|(p^px)] += v
            dp = nq
        tb, m = (t23>>31)&1, PM2[31]; eo = (1,) if a9[31] else ((0,) if a0[31] else (0, 1)); fo = (l0[31],) if a0[31] else (0, 1); wt = 1 + a0[31]
        for c in (0, 1):
            bi = c << 3
            for e1 in eo:
                for e0 in fo:
                    for e2 in (0, 1):
                        if ((e1 if e2 else e0) + tb + c) & 1 == (e1 if e2^1 else e0^a0[31]): tot += dp[bi|(s^(m if e2 else 0))] * wt
    R22C[ky] = tot; return tot
def t0():
    o_sha = hashlib.sha256(struct.pack('<18I', *O18B)).hexdigest()
    dj = int(len(O18B) == 18 and o_sha == O18_SHA_EXP and len(DA72P) == 72 and len(set(ALL144)) == 144 and all(d in set(ALL144) for d in DA72P))
    iv = 0
    for d in ALL144:
        al, el, er, e18b, k18 = s18_params(d)
        sl, sr = s17_state(d); l8, r8 = st1(sl, 18, 0), st1(sr, 18, 0)
        wl17, wr17 = (G17+d)&M, (G17+d+0x80000000)&M
        iv += (al>>31&1 and (er-el)&M == DE17 and el^er == DX17 and (S1(er)-S1(el))&M == DS1E17_0
               and (ch32(er, ER16, ER15)-ch32(el, EL16, EL15))&M == DCH18_0
               and (maj32(al, AR16, AR15)-maj32(al, AL16, AL15))&M == ((maj32(A17, AR16, AR15)-maj32(A17, AL16, AL15))&M)
               and l8[4] == e18b and l8[0] == (e18b+k18)&M and r8[4] == l8[4] and (r8[0]-l8[0])&M == 0x80000000
               and (s1(wr17)-s1(wl17))&M == DS1_17_0 and (s0(wr17)-s0(wl17))&M == DS0_17_0)
    iv = int(iv == 144)
    sb = 0
    for ds, ch_, mh, eh in SFS:
        cv, mL = struct.unpack('>8I', bytes.fromhex(ch_)), struct.unpack('>16I', bytes.fromhex(mh + W12S)); mR = [(mL[i]+DW[i])&M for i in range(16)]
        AL, EL, wL, hL = c39(cv, mL); AR, ER, wR, hR = c39(cv, mR); dw = [(wR[i]-wL[i])&M for i in range(39)]
        sb += mL != mR and hL == hR == eh and (s0(mR[11])-s0(mL[11]))&M == ds and EL[8] == 0x8a4d80cb and AL[17] == AR[17] == A17 and EL[17] == EL17 and ER[17] == ER17 and wL[16] == G16 and wL[17] == G17 and step18_ok_d(wL[18], 0) and not any(dw[18:24]) and dw[24] == 0x06020000 and dw[25] == 0 and dw[26] == 0x80000000 and not any(dw[27:])
    ss = 0
    for d, ds, ch_, mh, eh in SFSS:
        cv, mL = struct.unpack('>8I', bytes.fromhex(ch_)), struct.unpack('>16I', bytes.fromhex(mh + W12S)); mR = [(mL[i]+DW[i])&M for i in range(16)]
        AL, EL, wL, hL = c39(cv, mL); AR, ER, wR, hR = c39(cv, mR); dw = [(wR[i]-wL[i])&M for i in range(39)]
        ss += d != 0 and d in ALL144 and mL != mR and hL == hR == eh and (s0(mR[11])-s0(mL[11]))&M == ds and EL[8] == 0x8a4d80cb and AL[17] == AR[17] == (A17+d)&M and EL[17] == (EL17+d)&M and ER[17] == (ER17+d)&M and wL[16] == G16 and wL[17] == (G17+d)&M and (AR[18]-AL[18])&M == 0x80000000 and ER[18] == EL[18] and step18_ok_d(wL[18], d) and not any(dw[18:24]) and dw[24] == 0x06020000 and dw[25] == 0 and dw[26] == 0x80000000 and not any(dw[27:])
    sc9, sc0, s24 = scb(DE19), scb(DA16), scb(0x06020000)
    r26_ok = int(len(s24) == 110 and len(R26) == 32 and len({ds for ds, _ in R26}) == 32 and all(cnt % 16384 == 0 and dsc(s24, -ds&M) == cnt and dsc(s24, -ds&M, 0) == dsc(s24, -ds&M, 1) == cnt//2 for ds, cnt in R26))
    r28_ok = int(dsc(scb(0x80000000), 0x00203000) == 1 << 29)
    ma_ok = 1; p5s = []; n25_0 = 674981706752757859719190650290176
    for d in ALL144:
        al, el, er, _, k18 = s18_params(d); ma, sa, ta = m1a(el, er, al, k18, 0, 0)
        if ma != 524288: ma_ok = 0
        n9 = [(c, v) for c in sc9 if (v := p20(el, er, sa, ta, c))]
        n25 = 0
        for c9, _ in n9:
            for c0 in sc0:
                n67 = r22(c9[2], c0[2], c0[1] & c0[2])
                if n67:
                    wt = p20_21(el, er, sa, ta, c9, c0)
                    if wt: n25 += wt * n67
        p5s.append((d, n25, Fr(n25, 1 << 165) * Fr(9830400, 1 << 32) * Fr(1, 8)))
    al_b, el_b, er_b, _, k18_b = s18_params(0xf7e00c8c)
    _, sa_b, ta_b = m1a(el_b, er_b, al_b, k18_b, 0, 0); full_b = sum(p20(el_b, er_b, sa_b, ta_b, c) for c in sc9)
    _, so_b, to_b = m1a(el_b, er_b, al_b, k18_b, OLD_EM, OLD_EV); old_b = sum(p20(el_b, er_b, so_b, to_b, c) for c in sc9)
    old_fn = int(0 < old_b < full_b)
    with localcontext() as cx:
        cx.prec = 60
        ub = Fr(Decimal(2) ** (-Decimal(TAU_STR)))
        hb = Fr(Decimal(2) ** (-Decimal(OVHI_STR)))
        min_p = min(p for _, _, p in p5s); max_p = max(p for _, _, p in p5s)
        tau_ok = int(min_p >= ub and max_p <= hb)
        min_l2 = -float((Decimal(min_p.denominator) / Decimal(min_p.numerator)).ln() / Decimal(2).ln())
        max_l2 = -float((Decimal(max_p.denominator) / Decimal(max_p.numerator)).ln() / Decimal(2).ln())
        ln2 = Decimal(2).ln()
        # Exact overlap bound at CAP_S18_CHK=40,000 (prs = 40000*39999/2 = 799,980,000)
        prs = 40000 * 39999 // 2
        phi = max_p
        ov_ex = Fr(prs) * (phi * phi + Fr(1, 1 << 32) * phi) + Fr(4831789056, 1 << 256)
        ov_ok = int(ov_ex < Fr(1, 1 << 70))
        ov_l2 = float((Decimal(ov_ex.denominator) / Decimal(ov_ex.numerator)).ln() / ln2)
    mean_r = sum(float(Fr(n, n25_0)) for _, n, _ in p5s) / 144.0
    p5_ok = int(ma_ok and tau_ok and ov_ok and all(p > 0 for _, _, p in p5s) and old_fn)
    a0 = int(dj and iv and sb == 4 and ss == 4 and r26_ok and r28_ok and p5_ok)
    assert a0, (dj, iv, sb, ss, r26_ok, r28_ok, ma_ok, tau_ok, ov_ok, round(min_l2, 12), round(max_l2, 12), round(ov_l2, 6), old_fn)
    return {
        "all_trial0_ok": a0, "octets_cnt": 18, "pairs_cnt": 72, "targets_cnt": 144,
        "o18_sha_ok": int(o_sha == O18_SHA_EXP), "s17star_invar_ok": iv, "disjoint_144_ok": dj,
        "sfs_total_ok": sb + ss, "m1a_all144_524288": ma_ok, "r26_32cls_b31_ok": r26_ok, "r28_1of8_ok": r28_ok,
        "tau_67_736238212045_ok": tau_ok, "min_p5a_log2": round(min_l2, 12), "max_p5a_log2": round(max_l2, 12),
        "mean_p5a_ratio": round(mean_r, 12), "ov_lt_2m70_ok": ov_ok, "ov_neg_log2": round(ov_l2, 6),
        "old_emask_fn_dB0": old_fn, "p5a_all144_exact_ok": p5_ok,
    }
def tn(tr, sd):
    raw = hashlib.shake_256(bytes.fromhex(sd)).digest(512); dn = np = fn = ofn = r28 = 0; rc = [0]*4
    tgs = ((0xbffe833f, 0x3ffe833f), (0xc0017cbf, 0x40017cbf), (0xbffe7b3f, 0x3ffe7b3f), (0xc0027cbf, 0x40027cbf))
    for idx, (rv, w24) in enumerate(zip(struct.unpack('>64I', raw[:256]), struct.unpack('>64I', raw[256:]))):
        d = ALL144[(tr*64 + idx) % 144]; sl, sr = s17_state(d); _, _, _, e18b, _ = s18_params(d)
        w18 = rv if idx & 1 else ((rv & ~0x07086a01 | 0x04082000) - e18b) & M
        l8, r8 = st1(sl, 18, w18), st1(sr, 18, w18); l9, r9 = st1(l8, 19, 0), st1(r8, 19, 0); e = l8[4]
        ok18 = step18_ok_d(w18, d); r19 = (r9[4] - l9[4]) & M == DE19 and r9[0] == l9[0]
        if r19:
            dn += 1; np += ok18; fn += int(not ok18)
            l0, r0 = st1(l9, 20, 0), st1(r9, 20, 0)
            if (r0[4] - l0[4]) & M == DA16 and r0[0] == l0[0]: ofn += int(e & OLD_EM != OLD_EV)
        else: fn += int(bool(ok18))
        dw = (s1((w24 + 0x06020000) & M) - s1(w24)) & M
        for c in range(4): rc[c] += dw in tgs[c]
        r28 += (s1((w24 + 0x80000000) & M) - s1(w24)) & M == 0x00203000
    assert not fn
    return {"probes_cnt": 64, "r18_pass_denom": dn, "s18_exact_pass": np, "s18_fn_cnt": fn, "s18_old_emask_fn": ofn, "r26_t1": rc[0], "r26_c1": rc[1], "r26_c2": rc[2], "r26_c0": rc[3], "r28_hit_cnt": r28}
if __name__ == '__main__':
    req = json.loads(sys.stdin.read())
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": [{"trial": int(t["trial"]), "message_a_hex": None, "message_b_hex": None, "observations": t0() if int(t["trial"]) == 0 else tn(int(t["trial"]), t["seed"])} for t in req["trials"]]}, separators=(",", ":"), sort_keys=True))
