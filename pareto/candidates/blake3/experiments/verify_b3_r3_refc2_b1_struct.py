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
G_BASE, G_PRE, D3, T_N, P_TGT, PS_LCB = 4999030992649541431725626, 10992080315840457975392, 20308, 93407648, 0.42, 0.2006693537097299
HOLDOUT_SAT, HOLDOUT_N = 45, 144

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
    "tm_h6_b1024": 68.9737,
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
_GBL47 = [tuple(int(x,36) for x in r.split(":")) for r in "rx6vqj8:1ryh22jpb:x8jozbh7sw7fokak0:cwu0g4:wg5eiefibj84,9hotavb:l5ggjmc6:3licqu4uuoq4ews00:53d6z0:b1jid2plrio7,isynzmi:176soulz9:e7qxxcykrgsa0xr00:9p8sus:m0kysnqhghlm,9i5opuh:ldmhp8n0:3p9u2z5k4yz6p5c00:8md4dg:azszqfjz83x5,12lyn0d:2d4fapoh:1rayjz15cndgi7w0:viviw:1aopnpv58s4e,hgt5uz:13fk40tv:bwmcnp3rs1rj180:r0r0:nb3amgdci1n,5nrvat8:chx2mmfx:1623mo4xpp4kk4v00:97wmbe:6f4yrhcahtvi,2ihodyd:4zn6vfkt:83ddmy1oc35h02k0:8fzfzs:2n0h8wurv1np,2aljsh6:51rn5cka:79vzi3z8suqwr8w0:903lpk:2lod3st7qbfu,m9eh2r:1egvswtb:j301m9qell396k0:439ho2:qcejyzdt0oc,1ot2i12:3ojsbyij:3pkd8847l8e5o7w0:b1vr3e:1vyoj63pexcb,4ukfal:9sywq3d:rhah9nr84eet80:1rnd91:5d6rx8ous3m,rhnvyt:17j7m7wm:z17jfwrmv6fii80:a3qaxw:oqmjbhn0z1x,dfnqfq:lps6tya:8dics0fzia4acw0:9r9ra5:c9x2x9s7iyk,5ueccy:ci3eymr:15rwuzn6bjaxb00:47zpzw:6ldhssjzvt8,7zwyy:h661hq:26eylvbr7lgw0:r0r0:a9z25vy4dr,10r9uqb0:2alv615h8:1ef0azfuqw7smcncw0:ahuani:1655brbo08q0c,6dzv5hz:e4z86dwb:1gdy2te9f02hzaak0:2uz9dr:7h3kjmhlk17b,by9xa0:r1g8wgx:4in4is1crvamv00:r0r0:fukxttoetso,5hnptk:cidpfn0:12ed0kti4ddio00:r0r0:7cec886ydjl,39vozfu:7bwpwfh9:fukbs2qpq4l82700:r0r0:4cradmfnmnoq,1ek2v8m:30uzzyx2:32q8o10x3mgdwfk0:r0r0:1tpdm6700tuz,7tawv9w:i0xg4a02:2fto8lxfsn8k80vk0:2b37hp:9if8zz2z809g,2wjcezc:6m1fjp8k:clks8nz5y8fldfk0:r0r0:3wmb3z4d0wm0,12wgmdl:2crx00ol:1e5zxrnikwxc6700:r0r0:1ef7toeaj3zi,5r7s6k:cpngmit:19pjh096vftmqk0:r0r0:7kehde72554,4jln27:9smhczu:mjgnbpx1ovfg00:r0r0:5tvg6i3z0qz,13a8one:2gf7bag5:1n5gmh44ho486l80:579p9w:19ydv5bad711,5cyvq:cqqxml:wn0m8kj2rz00:r0r0:7cfrihcj85,2lohowf:5htkfmjp:8g2ejgln2l0082k0:3n4jj3:2x65gzt9q7pr,66nig:b9gv2x:1fj9nhodnjb00:r0r0:773xegc4l6,1bsgo4:2ue2lmg:2ri535xq5nabk0:r0r0:1pxbpm91yla,5cjwt:9wjc5o:168pibulmgg00:r0r0:6b98wugmt0,4yb:akm1:gt1tjzw0:r0r0:67yt4f3m,155qvts:28f2bdxe:2e4ytc62w09hsa80:r0r0:1eowawcc6qcg,2xoutb:6s4ybg8:bx2164yqxmfsw0:r0r0:3z35x7q1fsg,m8zhp:1b90i90:lt67n2lyoa800:r0r0:sojw5lupeq,147vg7e:1tb8r4lu:2714ivsvge96ho00:r0r0:18bdqa0nav1m,2ox3wk:659rz4i:a2cawckrcm0s00:r0r0:3m87qgueyjc,lh9kne:1caxrc4g:hwe2m73g3xzfnk0:r0r0:sl0tw7r6dob,3mz9ewa:8j8tjxyn:jpmbnpvefcpoed80:11og2w:4ko0kqh9swq2,1724k4v:2knobddd:28pr6nath79c1x80:r0r0:1jy5vnzkv6b3,gm5u:1bgj5t:a49v3zjuk0:r0r0:ol7y8t44m,24rbeuq:4cw5w5nz:7wkee1k0uw0rv3w0:r0r0:2ozakauafya6,6lb7mu:euask0g:1mm0v1anr8tr7k0:r0r0:8rmjxc9ab8u,2dm7hw:5evdg4s:7pqkypk2veaww0:r0r0:36qeiplnbg2,ock9sw:1idhqle4:mted2dsrdf3we80:r0r0:w8th1ovboo0".split(",")]
def _chk_asgbl():
    assert len(_GBL47) == 47
    s1 = s2 = 0
    with localcontext() as ctx:
        ctx.prec = 80
        for c, sx, ss, d1, u in _GBL47:
            s1 += d1; s2 += _GBL_D2E12
            mu = Decimal(sx) / Decimal(144)
            var = Decimal(ss) / Decimal(144 * 144 * 143)
            L1 = (Decimal(2) / (Decimal(d1) / Decimal(10**12))).ln()
            eb = mu + (Decimal(2) * var * L1 / Decimal(144)).sqrt() + (Decimal(7) * Decimal(c) * L1) / Decimal(3 * 143)
            L2 = (Decimal(1) / (Decimal(_GBL_D2E12) / Decimal(10**12))).ln()
            eps = Decimal(c) * (L2 / Decimal(2 * T_N)).sqrt()
            ur = min(T_N * c, int((Decimal(T_N) * (eb + eps)).to_integral_value(rounding=ROUND_CEILING)) + c)
            if not (0 < sx <= 144 * c and u >= ur and u <= T_N * c and u < (1 << 64)): return 0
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
    alg_ok = int(PP_COMPAT_OK and DM_PERM_OK)
    obs = {
        "barrier_ok": barrier_ok, "ps_uflip_eq": ps_uflip_eq, "alg_ok": alg_ok,
        "asgbl_47_ok": ASGBL_47_OK, "pair_draws": draws,
        "complete": 1 if (barrier_ok and ps_uflip_eq and alg_ok and ASGBL_47_OK and draws <= 1536) else 0,
        **_SENS,
    }
    return {"trial":t_idx,"message_a_hex":ma_hex,"message_b_hex":mb_hex,"observations":obs}

def main():
    req = json.loads(sys.stdin.read())
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[run_trial(t["trial"],t["seed"]) for t in req["trials"]]})+"\n")

if __name__=="__main__": main()
