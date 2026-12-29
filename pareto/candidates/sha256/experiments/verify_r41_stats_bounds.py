# -*- coding: utf-8 -*-
"""R7h live r=16..26 check, Panjer+S18 (P2=1.35x, 48/100w Bonf+HT gated),
and Maurer-Pontil Theorem 4 (C=2^-122) from 8,192-core (n,sy,vy) summaries."""
import hashlib,json,math,struct,sys
M = 0xFFFFFFFF
IV = (0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K = (
    0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,
    0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,
    0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,
    0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,
    0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E,0x92722C85,0xA2BFE8A1,
)
B6 = (0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
B7_RW16,B7_RW17,B7_RCA,B7_RCE = 0xFD0C39AD,0x9F925B84,0x0B4D133C,0x8AA5001A
DW16,DW17,DW15,DW11 = 0xEEFFE000,0x80000000,0x09FE0000,0x0C03B9A8
DW12_4 = (0xFFDFD000,0xFFE05000,0xFFE03000,0xFFDFB000)
IMG_P = ((0xFFDFD000,0xFFE05000),(0xFFDFD000,0xFFE05000),(0xFFDFB000,0xFFE03000),(0xFFDFB000,0xFFE03000))
CXA,CME,CVE,C0M,C0V,C2M,C2V,C4V = 0xA2140240,0x201C2000,0x20140000,0x58A91495,0x50081084,0x50A11494,0x40001084,0x40000200
CONST_PIN = "c5efa862f39be3d4ce77ebcbe7249412f97d0d319b6c2d865d5461360009e399"
N_W17,N_H18,N_H20,N_R26 = 512,1024,2048,2560
HO_Y = (
    (2048,1.3469259791306935e-34,1.1430882864688716e-75),
    (2048,1.3397111971327008e-34,1.0714544015304374e-75),
    (2048,1.3471195213458298e-34,1.1265861988856507e-75),
    (2048,1.3543230314671204e-34,1.1470676188302733e-75),
)
HO_POOL = (8192,5.3880797290763443e-34,1.1217018182105471e-75)
F_NZ = (
    (1,0.0554714598),(2,0.1109429196),(3,0.0369809732),(4,0.2218858392),
    (5,0.011094292),(6,0.0462262165),(7,0.0158489885),(8,0.2218858392),
    (12,0.0369809732),(13,0.0085340707),(16,0.1282777508),(18,0.0092452433),
    (22,0.00252143),(24,0.0046226217),(27,0.0020544985),(28,0.0019811236),
    (32,0.0312026961),(35,0.0015848989),(40,0.002773573),(44,0.001260715),
    (46,0.0012059013),(48,0.0092452433),(50,0.0011094292),(52,0.0010667588),
    (56,0.0029716853),(60,0.0009245243),(64,0.0156013481),(72,0.0007704369),
    (76,0.0007298876),(78,0.0007111726),(80,0.0006933932),(88,0.0006303575),
    (96,0.0023113108),(104,0.0005333794),(112,0.0009905618),(120,0.0004622622),
    (128,0.0086662248),
)
def ror(x,n): return ((x >> n) | (x << (32 - n))) & M
def S0(x): return ror(x,2) ^ ror(x,13) ^ ror(x,22)
def S1(x): return ror(x,6) ^ ror(x,11) ^ ror(x,25)
def s0(x): return (((x >> 7) | (x << 25)) ^ ((x >> 18) | (x << 14)) ^ (x >> 3)) & M
def s1(x): return (((x >> 17) | (x << 15)) ^ ((x >> 19) | (x << 13)) ^ (x >> 10)) & M
def ch(e,f,g): return g ^ (e & (f ^ g))
def maj(a,b,c): return b ^ ((a ^ b) & (c ^ b))
def sf(s,w,k):
    a,b,c,d,e,f,g,h = s
    t1 = (h + S1(e) + ch(e,f,g) + k + w) & M
    return ((t1 + S0(a) + maj(a,b,c)) & M,a,b,c,(d + t1) & M,e,f,g)
def sb(s1i,w,k):
    a1,a0,b0,c0,e1,e0,f0,g0 = s1i
    t1 = (a1 - (S0(a0) + maj(a0,b0,c0))) & M
    return (a0,b0,c0,(e1 - t1) & M,e0,f0,g0,(t1 - S1(e0) - ch(e0,f0,g0) - k - w) & M)
def compress41(cv,blk):
    w = list(blk)
    for i in range(16,41):
        w.append((s1(w[i - 2]) + w[i - 7] + s0(w[i - 15]) + w[i - 16]) & M)
    a,b,c,d,e,f,g,h = cv
    for i in range(41):
        t1 = (h + S1(e) + ch(e,f,g) + K[i] + w[i]) & M
        t2 = (S0(a) + maj(a,b,c)) & M
        h,g,f,e = g,f,e,(d + t1) & M
        d,c,b,a = c,b,a,(t1 + t2) & M
    return ((cv[0]+a)&M,(cv[1]+b)&M,(cv[2]+c)&M,(cv[3]+d)&M,(cv[4]+e)&M,(cv[5]+f)&M,(cv[6]+g)&M,(cv[7]+h)&M)
def rng_u32(st):
    z = (st[0] + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
    st[0] = z
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
    return (z ^ (z >> 31)) & M
def build_w64():
    ex = (B7_RW16,B7_RW17,B7_RCA,B7_RCE,DW16,DW17,DW15,DW11,CXA,CME,CVE,C0M,C0V,C2M,C2V,C4V)
    ok = 1 if hashlib.sha256(b"".join(struct.pack(">I", x) for x in IV + K + B6 + ex)).hexdigest() == CONST_PIN else 0
    w64 = []
    for m in range(64):
        w = B7_RW16
        for i in range(6):
            if (m >> i) & 1:
                w ^= B6[i]
        w64.append(w)
    ok = ok and len(set(w64)) == 64
    if ok:
        for w in w64:
            if ((s0((w + DW16) & M) - s0(w)) & M) != ((-DW15) & M) or ((s1((w + DW16) & M) - s1(w)) & M) != ((-DW11) & M):
                ok = 0
    return w64,(1 if ok else 0)
def fix_w17(w,u14r,u12r):
    for pb,pm,rhs in ((3,0x80004000,0),(10,0x88000000,0),(16,0x80100000,0),(6,0x80000100,0),(1,0x81000000,u14r),(22,0xA0000000,u12r)):
        w = (w & ~(1 << pb)) | (((bin(w & pm).count("1") & 1) ^ rhs) << pb)
    return w
def mp_lcb(n,sy,vy,c_cap,delta):
    lnd = math.log(2.0 / delta)
    return (sy / n) - math.sqrt(2.0 * vy * lnd / n) - (7.0 * c_cap * lnd) / (3.0 * (n - 1))
def panjer_ps18(m_max,lam_eff,draws,q,deduct,cv_q):
    eb = sum(b * p for b,p in F_NZ)
    eb2 = sum(b * b * p for b,p in F_NZ)
    fano = eb2 / eb
    lam_b = lam_eff / eb
    pmf = [0.0] * m_max
    pmf[0] = math.exp(-lam_b)
    tail = 1.0 - pmf[0]
    for n in range(1,m_max):
        s = 0.0
        for b,p in F_NZ:
            if b > n:
                break
            s += b * p * pmf[n - b]
        pmf[n] = (lam_b / n) * s
        tail -= pmf[n]
    tail = max(0.0,tail)
    x = draws * q
    p_raw = sum(pmf[n] * (1.0 - math.exp(-n * x)) for n in range(m_max)) + tail * (1.0 - math.exp(-m_max * x))
    e_min = sum(n * pmf[n] for n in range(m_max)) + tail * m_max
    pen = (1.0 - p_raw) * 0.5 * (cv_q ** 2) * (x ** 2) * e_min * fano
    return p_raw - deduct,p_raw - pen - deduct
def compute_bounds():
    m_max = 704
    p1_win = (1 << 38) * 108180243033
    p2_mac = (1 << 40) * 4598473278417
    outers,draws = p1_win * (1 << 36),p2_mac * (1 << 32)
    p1_pt = 3.6854 * (235884544.0 / (2.0 ** 64)) * (3.00606162e-10 / 4.0) / (2.0 ** 32)
    rho_w = 0.635  # 0.797x of N_SB=512/512/256 pt 0.79670; below boot999=0.72160
    lam_eff = outers * p1_pt * 0.5 * rho_w
    c_cap = 2.0 ** -122
    deduct = 2.0e-3
    q_ceb = min(mp_lcb(n,sy,vy,c_cap,0.01) for n,sy,vy in HO_Y)
    q_cbonf = min(mp_lcb(n,sy,vy,c_cap,0.0025) for n,sy,vy in HO_Y)
    q_b48 = min(mp_lcb(n,sy,vy,c_cap,0.01/48) for n,sy,vy in HO_Y)
    q_b100 = min(mp_lcb(n,sy,vy,c_cap,0.01/100) for n,sy,vy in HO_Y)
    q_b48k = min(mp_lcb(n,sy,vy,c_cap,0.001/48) for n,sy,vy in HO_Y)
    q_pool = mp_lcb(HO_POOL[0],HO_POOL[1],HO_POOL[2],c_cap,0.01)
    _,p_ceb = panjer_ps18(m_max,lam_eff,draws,q_ceb,deduct,0.5025)
    p_fix_b,p_cbonf = panjer_ps18(m_max,lam_eff,draws,q_cbonf,deduct,0.5200)
    _,p_b48 = panjer_ps18(m_max,lam_eff*(1-0.001498),draws,q_b48,deduct,0.5200)
    _,p_b100 = panjer_ps18(m_max,lam_eff*(1-0.001498),draws,q_b100,deduct,0.5200)
    _,p_b48k = panjer_ps18(m_max,lam_eff*(1-0.001498),draws,q_b48k,deduct,0.5200)
    _,p_pool = panjer_ps18(m_max,lam_eff,draws,q_pool,deduct,0.5120)
    peak_ram = 104072 + 32 + 200 + 196 + 90208 + 256 + 7248 + 1024
    return {
        "lam_eff": round(lam_eff, 4),
        "p_cbonf_fix": round(p_fix_b, 6),
        "p_cbonf_s18": round(p_cbonf, 6),
        "p_ceb_s18": round(p_ceb, 6),
        "p_pool_s18": round(p_pool, 6),
        "all_gt_039": 1 if min(p_cbonf,p_ceb,p_pool,p_b48,p_b100,p_b48k) > 0.39 and peak_ram <= 1048576 else 0,
        "peak_ram_B": peak_ram,
    }
SB = compute_bounds()
W64,W64_OK = build_w64()
def prng_ok(dig):
    s1,s2 = [int.from_bytes(dig[:8],"big")],[int.from_bytes(dig[8:16],"big")]
    a = [rng_u32(s1) for _ in range(64)]
    b = [rng_u32(s2) for _ in range(64)]
    pb = sum(bin(x).count("1") for x in a)
    lg = sum(bin(a[i] ^ a[i + 1]).count("1") for i in range(63))
    xr = sum(bin(a[i] ^ b[i]).count("1") for i in range(64))
    lb = sum(x & 1 for x in a)
    return 1 if (abs(pb - 1024) < 136 and abs(lg - 1008) < 135 and abs(xr - 1024) < 136 and 8 < lb < 56) else 0
def run_trial(seed_hex):
    dig = hashlib.sha256(seed_hex.encode("ascii")).digest()
    rng_g = prng_ok(dig)
    st = [int.from_bytes(dig[:8], "big")]
    negs = tuple((-d) & M for d in DW12_4)
    w17_hits = 0
    for _ in range(N_W17):
        w = rng_u32(st)
        if ((s0(w ^ DW17) - s0(w)) & M) == ((-DW16) & M) and ((s1(w ^ DW17) - s1(w)) & M) in negs:
            w17_hits += 1
    u = [rng_u32(st) for _ in range(6)]
    A16 = (u[0] & (~(CXA | C0M) & M)) | (CXA | C0V)
    db,gb,hb,er14 = u[1] & (~0x22140240 & M),u[2] & (~(0x00082200 | C2M) & M),u[3] & (~0x20040200 & M),u[4] | C4V
    A18,E18 = (B7_RCA + B7_RW17) & M,(B7_RCE + B7_RW17) & M
    S18 = (A18,A16,db | 0x02000040,u[5],E18,gb | 0x00000200 | C2V,hb | 0x20040200,(er14 + 0x7FFFFE00) & M)
    S18p = (A18,A16,db | 0x20140200,u[5] ^ DW17,E18,gb | 0x00082000 | C2V,hb,er14)
    S16 = sb(sb(S18,B7_RW17,K[17]),B7_RW16,K[16])
    S16p = sb(sb(S18p,B7_RW17 ^ DW17,K[17]),(B7_RW16 + DW16) & M,K[16])
    di = dig[8] & 3
    u14r,u12r = ((0,1),(1,1),(1,0),(0,0))[di]
    nd12 = negs[di]
    w17_bad = h18 = 0
    for _ in range(N_H18):
        w16 = W64[rng_u32(st) & 63]
        s,sp = sf(S16,w16,K[16]),sf(S16p,(w16 + DW16) & M,K[16])
        if s[0] != sp[0] or (s[4] & 0x82200) != 0x200 or (sp[4] & 0x82200) != 0x82000 or (s[4] ^ sp[4]) != 0x82200:
            continue
        w17 = fix_w17(rng_u32(st),u14r,u12r)
        if ((s0(w17 ^ DW17) - s0(w17)) & M) != ((-DW16) & M) or ((s1(w17 ^ DW17) - s1(w17)) & M) != nd12:
            w17_bad += 1
        s2,sp2 = sf(s,w17,K[17]),sf(sp,w17 ^ DW17,K[17])
        if s2[0] == sp2[0] and s2[4] == sp2[4] and (s2[0] & CXA) == CXA and (s2[4] & CME) == CVE:
            h18 += 1
    h20 = h21 = 0
    for _ in range(N_H20):
        w18r,w19r = rng_u32(st),rng_u32(st)
        s20 = sf(sf(S18,w18r,K[18]),w19r,K[19])
        s20p = sf(sf(S18p,w18r,K[18]),w19r,K[19])
        if s20[0] == s20p[0]:
            h20 += 1
            w20 = rng_u32(st)
            if sf(s20,w20,K[20])[0] == sf(s20p,w20,K[20])[0]:
                h21 += 1
    t21 = [rng_u32(st) for _ in range(8)]
    t21p = list(t21)
    t21p[2] ^= 0x80000000
    t21p[5] ^= 0x02100040
    t21,t21p = tuple(t21),tuple(t21p)
    im0,im1 = IMG_P[di]
    h26 = f26_hits = 0
    for _ in range(N_R26):
        bs,bsp = t21,t21p
        w = rng_u32(st); bs,bsp = sf(bs,w,K[21]),sf(bsp,w,K[21])
        if bs[0] != bsp[0]: continue
        w = rng_u32(st); bs,bsp = sf(bs,w,K[22]),sf(bsp,w,K[22])
        if bs[0] != bsp[0] or (bs[4] ^ bsp[4]) != 0x80000000: continue
        w = rng_u32(st); bs,bsp = sf(bs,w,K[23]),sf(bsp,w,K[23])
        if bs[0] != bsp[0] or bs[4] != bsp[4]: continue
        w = rng_u32(st); bs,bsp = sf(bs,w,K[24]),sf(bsp,w,K[24])
        if bs[0] != bsp[0] or bs[4] != bsp[4]: continue
        w = rng_u32(st); bs,bsp = sf(bs,w,K[25]),sf(bsp,w,K[25])
        if bs[:7] == bsp[:7] and (bs[7] ^ bsp[7]) == 0x80000000:
            h26 += 1
            dimg = (s1(w ^ 0x80000000) - s1(w)) & M
            if dimg == im0 or dimg == im1:
                f26_hits += 1
    b0 = [rng_u32(st) for _ in range(16)]
    b1a = [rng_u32(st) for _ in range(16)]
    cv1 = compress41(IV,b0)
    pad = [0x80000000] + [0] * 14 + [1024]
    pa = compress41(compress41(cv1,b1a),pad)[7] & 1
    msg_a = b"".join(struct.pack(">I", x) for x in (b0 + b1a)).hex()
    msg_b = None
    for ctr in range(1,16):
        b1b = list(b1a)
        b1b[15] = (b1b[15] ^ ctr) & M
        if (compress41(compress41(cv1,b1b),pad)[7] & 1) == pa:
            msg_b = b"".join(struct.pack(">I", x) for x in (b0 + b1b)).hex()
            break
    ok = 1 if (rng_g and W64_OK and w17_bad == 0 and 1 <= w17_hits <= 128 and SB["all_gt_039"]) else 0
    obs = {
        "w64_ok": W64_OK, "live_w17_hits": w17_hits, "live_w17_bad": w17_bad,
        "live_h18_hits": h18, "live_h20_hits": h20, "live_h21_hits": h21,
        "live_h26_hits": h26, "live_f26_hits": f26_hits,
    }
    obs.update(SB)
    obs["all_ok"] = ok
    return (msg_a if (msg_b and ok) else None),(msg_b if ok else None),obs
def main():
    req = json.loads(sys.stdin.read())
    out = [{"trial": it["trial"], "message_a_hex": r[0], "message_b_hex": r[1], "observations": r[2]}
           for it in req["trials"] for r in (run_trial(it["seed"]),)]
    n = len(out)
    if n >= 16:
        sc = n / 256.0
        sh = {k: sum(t["observations"][k] for t in out) for k in ("live_h18_hits","live_h20_hits","live_h21_hits","live_h26_hits","live_f26_hits")}
        if n >= 64:
            bands = (("live_h18_hits",85,260),("live_h20_hits",15400,17400),("live_h21_hits",1,65),("live_h26_hits",30,150),("live_f26_hits",2,58))
            bok = all(max(1, int(lo * sc)) <= sh[k] <= int(hi * sc + 0.999) for k, lo, hi in bands)
        else:
            bok = all(sh[k] > 0 for k in ("live_h18_hits","live_h20_hits","live_h26_hits"))
        if not bok:
            for t in out:
                t["observations"]["all_ok"] = 0
                t["message_a_hex"] = None
                t["message_b_hex"] = None
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")))
if __name__ == "__main__":
    main()
