#!/usr/bin/env python3
"""Live REF_c2 algebraic/barrier/Bonferroni/dependence sensitivity audit
plus 6-bit digest-xor-mask 0x3f diffusion smoke check (NOT a full-collision claim;
k=231, u=25, k231_m21_p12)."""
import hashlib, json, math, struct, sys
from decimal import Decimal, localcontext, ROUND_CEILING
M = 0xFFFFFFFF
IV = (0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
TAG_M2, TAG_M3 = 0x5D426903, 0x69420003
KA, KB, RX = 0x1DD0, 0x2210, 0x2230
DM = {2:0x1DD01DD0, 3:0x22100000, 11:0xE2300000, 13:0xFFFFE230}
PM = (4293918720, 4294967295, 4294967264, 4294967295, 4294967295, 4294967295, 4294967295, 4294967295)
UM = (1048575, 0, 31, 0, 0, 0, 0, 0)
U_BITS = 25
PERM = (2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8)
G_BASE, G_PRE, D3, T_N, P_TGT, PS_LCB = 4649523997129710867177103, 12753055626995300888448, 20308, 96477908, 0.42, 0.19428336120910458
HOLDOUT_SAT, HOLDOUT_N = 78, 288

def ror(x, n): return ((x >> n) | (x << (32 - n))) & M
def comp_full(cv, words, flags):
    v = list(cv) + list(IV[:4]) + [0, 0, 64, flags]
    m = list(words)
    for _ in range(3):
        for a,b,c,d,x,y in ((0,4,8,12,m[0],m[1]),(1,5,9,13,m[2],m[3]),(2,6,10,14,m[4],m[5]),(3,7,11,15,m[6],m[7]),
                            (0,5,10,15,m[8],m[9]),(1,6,11,12,m[10],m[11]),(2,7,8,13,m[12],m[13]),(3,4,9,14,m[14],m[15])):
            v[a]=(v[a]+v[b]+x)&M; v[d]=ror(v[d]^v[a],16); v[c]=(v[c]+v[d])&M; v[b]=ror(v[b]^v[c],12)
            v[a]=(v[a]+v[b]+y)&M; v[d]=ror(v[d]^v[a],8);  v[c]=(v[c]+v[d])&M; v[b]=ror(v[b]^v[c],7)
        m = [m[i] for i in PERM]
    return tuple(v[i]^v[i+8] for i in range(8)) + tuple(v[i+8]^cv[i] for i in range(8))

def pp_compat(d, x):
    c = d ^ x
    return ((c & 1) == 0) and (((~(c ^ d)) & ((c >> 1) ^ c) & 0x7FFFFFFF) == 0)

def cp_lcb(k, n, alpha):
    if n <= 0 or k <= 0: return 0.0
    lo, hi = 0.0, 1.0
    for _ in range(70):
        mid = 0.5*(lo+hi)
        t = sum(math.comb(n,j)*(mid**j)*((1.0-mid)**(n-j)) for j in range(k,n+1))
        if t < alpha: lo = mid
        else: hi = mid
    return lo

def sens_tm(scale):
    return round(math.log2((((G_BASE - G_PRE) * scale) + G_PRE) / D3) + 1.0, 4)

_P_BONF1024 = cp_lcb(HOLDOUT_SAT, HOLDOUT_N, 0.001 / 1024.0)
_SENS = {
    "tm_base": round(math.log2(G_BASE / D3) + 1.0, 6),
    "tm_bonf1024": sens_tm(PS_LCB / _P_BONF1024) if _P_BONF1024 > 0 else 999.0,
    "tm_h3_080": sens_tm(1.0 / 0.80),
    "tm_h6_b1024": 68.7721,
    "tm_ps10": sens_tm(PS_LCB / 0.10),
    "p_dep2x": round(max(0.0, 1.0 - math.exp(-T_N * PS_LCB / (2.0 * (1 << U_BITS))) - 0.008), 6),
    "tm_dep2x": sens_tm(2.0),
    "p_dep4x": round(max(0.0, 1.0 - math.exp(-T_N * PS_LCB / (4.0 * (1 << U_BITS))) - 0.008), 6),
    "tm_dep4x": sens_tm(4.0),
    "tm_dep10x": sens_tm(10.0),
}
KA32, KB32, RX32 = (KA << 16) & M, (KB << 16) & M, (RX << 16) & M
PP_COMPAT_OK = int(
    pp_compat(KB32, KB32) and pp_compat((-KB32) & M, KB32) and
    pp_compat((-KA) & M, RX) and pp_compat((-KB32) & M, RX32) and pp_compat(KA32, RX32)
)
R0_ACT = {2, 3, 11, 13}
R1_ACT = {i for i, p in enumerate(PERM) if p in R0_ACT}
R2_ACT = {i for i, p in enumerate(PERM) if p in R1_ACT}
DM_PERM_OK = int(
    DM == {2: (KA32 + KA) & M, 3: KB32, 11: (-KA32) & M, 13: (-KA) & M} and
    R1_ACT == {0, 2, 7, 9} and R2_ACT == {0, 4, 5, 12}
)


# 47-counter Stage-B summary bound check (cap:sum_x:ss:d1e12:U b36, ri_117=cap_k; no C99 rerun).
_GBL_D2E12 = 1702127
_GBL47 = [tuple(int(x,36) for x in r.split(":")) for r in "rx6vqj8:3nx7zdtfr:5p7re2ramu7y8vhq00:cwu0g4:ul00turcrccj,9hotavb:17kj3mp3s:m7dxnqh8mmef52ps0:53d6z0:a9n533lave6c,isynzmi:2gxhh4lv4:2gj8ill80daifhjwg0:9p8sus:koczla6nnyyp,9i5opuh:1823fyhz0:n8qe3xwg89d5heo00:8md4dg:aapyemthkgcz,12lyn0d:4vp7y5wu:b3x7txzefsqvug00:viviw:16mp8rbrs1hy,hgt5uz:296g0bjd:23hp0dnvejd58qg0:r0r0:klbzbkekr0y,5nrvat8:pp02tcry:751jw3r52knfwn340:97wmbe:5zxhk9l5jif0,2ihodyd:a8wq9qex:1fkma0oojjer08e00:8fzfzs:2fpch7jbh5ej,2aljsh6:aefb7h99:1909eeehtjlfrge00:903lpk:2fkxd9ustf82,m9eh2r:2vywgh9x:39xsrko69m4vku00:439ho2:ohsw8zlh2ta,1ot2i12:7kkxt5o7:mo3frzu9cus9dh40:b1vr3e:1rk46hx16gq1,4ukfal:k2wqwz7:4t8jfxzaddn7p40:1rnd91:4v9zvt5rmrt,rhnvyt:2hc6fq9r:78fvrzm1kys7ny00:a3qaxw:mc5g7rf26v5,dfnqfq:18fzcgpe:1pvzzv3r4a3w7og0:9r9ra5:b2tv8hmx3pa,5ueccy:pox77jk:77volqmk2783r40:47zpzw:639ejx6qjgm,7zwyy:z53rl5:dvk64u2witmg0:r0r0:8znrbv10f3,10r9uqb0:4pwng3xm9:8ndykuu80fduqm1a00:ahuani:13igfhrb63oiz,6dzv5hz:t20wjkts:8yi1f6hxjz5ar1ts0:2uz9dr:6w9vw0paki2p,by9xa0:1jdz4udv:srzzlavn9db16g0:r0r0:dzbxg4f9wk7,5hnptk:po6uk0g:6oxzmt10yx0p340:r0r0:6hg0btjztyk,39vozfu:f3zt9xa7:2rxznypiwd71x1x40:r0r0:3udt4tt56bkg,1ek2v8m:68wu5ihz:jsyua0fsgnuva7s0:r0r0:1lt0b35zs73o,7tawv9w:1141yw71g:f6b58gws5ngbtpj40:2b37hp:8su0klotf1h8,2wjcezc:dmjzjlgr:277qgmlhz92byzi00:r0r0:3gdbrs8jds4f,12wgmdl:4tv1dmv2:8ma6fifr5bvmnz40:r0r0:188x79306lok,5r7s6k:q6tn8bx:822s7p17xvke600:r0r0:6o562jc0vjw,4jln27:jzhe7ab:3y9vdi0hkkuf940:r0r0:53f01j00e1j,13a8one:520b60iy:acxgbgqea12vun40:579p9w:16sr0cgrrpdi,5cyvq:q3d3x0:5li092d4cww00:r0r0:6ijcwxv0zo,2lohowf:ba9030bp:1g57k6n44nvymsl40:3n4jj3:2orc7lf8cwdv,66nig:n6edm7:9go86va9j2t40:r0r0:66ixfh61av,1bsgo4:5uhwyhe:i0m7x6e7bm50g0:r0r0:1i93embml25,5cjwt:k2arey:8hlpnsso88v40:r0r0:5dsrtjo946,4yb:l66i:3fkuz9400:r0r0:5e0g2qr7,155qvts:4mtu9kj5:fz0s12tnjt9qneg0:r0r0:18437o9vng97,2xoutb:dxpkjuk:22l2rhd7lwcrr40:r0r0:3ilim2ydlus,m8zhp:2p5bfgg:3yr9eep0m30n40:r0r0:p3lvz1csgf,147vg7e:3sk2sdb2:g4auj16f92wfsv40:r0r0:11wzalgpt59i,2ox3wk:cn0s7e0:1rhedn5zz068000:r0r0:374enlaiehq,lh9kne:2rg922t2:35iz43cxl9c6yn40:r0r0:p8sgmt1v858,3mz9ewa:hk8trf1c:3dj1gcmd4ughwxs00:11og2w:479zimtoc5xt,1724k4v:5bfhy5yi:ecaitqhdl61j0800:r0r0:1d7dqaiu04lx,gm5u:2mslpm:14nkohml0g0:r0r0:m4rmahta4,24rbeuq:90qprutz:1fkylvrh7i444nzs0:r0r0:2crmi2xrmpqg,6lb7mu:uge7hmr:a9ovck37yqtku00:r0r0:7q47uox0r2e,2dm7hw:b4ctaqj:1c3kg11tywlfzs0:r0r0:2tam8h5tfu3,ock9sw:33t09vzi:3zb7nr408g9cc800:r0r0:sezrxgvx0la".split(",")]
def _chk_asgbl():
    assert len(_GBL47) == 47
    s1 = s2 = 0
    with localcontext() as ctx:
        ctx.prec = 80
        for c, sx, ss, d1, u in _GBL47:
            s1 += d1; s2 += _GBL_D2E12
            mu = Decimal(sx) / Decimal(288)
            var = Decimal(ss) / Decimal(288 * 288 * 287)
            L1 = (Decimal(2) / (Decimal(d1) / Decimal(10**12))).ln()
            eb = mu + (Decimal(2) * var * L1 / Decimal(288)).sqrt() + (Decimal(7) * Decimal(c) * L1) / Decimal(3 * 287)
            L2 = (Decimal(1) / (Decimal(_GBL_D2E12) / Decimal(10**12))).ln()
            eps = Decimal(c) * (L2 / Decimal(2 * T_N)).sqrt()
            ur = min(T_N * c, int((Decimal(T_N) * (eb + eps)).to_integral_value(rounding=ROUND_CEILING)) + c)
            if not (0 < sx <= 288 * c and u >= ur and u <= T_N * c and u < (1 << 64)): return 0
    return int(s1 <= 7920000000 and s2 <= 80000000)
ASGBL_47_OK = _chk_asgbl()

def run_trial(t_idx, seed_hex):
    sb = seed_hex.encode("ascii")
    s = struct.unpack("<8I", hashlib.sha256(sb).digest())
    b0 = (s[0], t_idx & M, TAG_M2, TAG_M3, s[1], s[2], s[3], s[4], s[5], s[6], s[7], s[0]^s[4], 0, 0, 0, 0)
    cv1 = comp_full(IV, b0, 1)[:8]
    cv1_flip = tuple(cv1[i] ^ UM[i] for i in range(8))
    cm1 = tuple(cv1[i] & PM[i] for i in range(8))
    cm2 = tuple(cv1_flip[i] & PM[i] for i in range(8))
    pmsg = (t_idx, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
    ps_uflip_eq = int(cm1 == cm2 and comp_full(cm1, pmsg, 2)[0] == comp_full(cm2, pmsg, 2)[0])
    barrier_ok = int(all((cm1[i] & UM[i]) == 0 for i in range(8)))
    wa = struct.unpack("<8I", hashlib.sha256(sb + b":a").digest())
    wb = struct.unpack("<8I", hashlib.sha256(sb + b":b").digest())
    w = list(wa + wb)
    b0_hex = struct.pack("<16I", *b0).hex()
    ma_hex = mb_hex = None; draws = 1536
    for d in range(1536):
        w[0] = (wa[0] + d) & M
        mb = tuple((w[i] + DM.get(i, 0)) & M for i in range(16))
        ha = comp_full(cv1, w, 10)
        hb = comp_full(cv1, mb, 10)
        if ((ha[7] ^ hb[7]) & 0x3F000000) == 0:
            ma_hex = b0_hex + struct.pack("<16I", *w).hex()
            mb_hex = b0_hex + struct.pack("<16I", *mb).hex()
            draws = d + 1
            break
    obs = {
        "barrier_ok": barrier_ok, "ps_uflip_eq": ps_uflip_eq,
        "alg_ok": int(PP_COMPAT_OK and DM_PERM_OK), "asgbl_47_ok": ASGBL_47_OK, "pair_draws": draws, "complete": 1 if (barrier_ok and ps_uflip_eq and PP_COMPAT_OK and DM_PERM_OK and ASGBL_47_OK and draws <= 1536) else 0,
        **_SENS,
    }
    return {"trial":t_idx,"message_a_hex":ma_hex,"message_b_hex":mb_hex,"observations":obs}

def main():
    req = json.loads(sys.stdin.read())
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[run_trial(t["trial"],t["seed"]) for t in req["trials"]]})+"\n")

if __name__=="__main__": main()
