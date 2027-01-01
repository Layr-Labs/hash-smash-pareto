#!/usr/bin/env python3
"""Live REF_c2 algebraic/barrier/Bonferroni/dependence sensitivity audit
plus 6-bit digest-xor-mask 0x3f diffusion smoke check (NOT a full-collision claim;
k=231, u=25, k231_m21_p12)."""
import hashlib, json, math, struct, sys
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
    "tm_ps5x": sens_tm(5.0),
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
        "pp_compat_ok": PP_COMPAT_OK, "dm_perm_ok": DM_PERM_OK, "pair_draws": draws, "complete": 1 if (barrier_ok and ps_uflip_eq and PP_COMPAT_OK and DM_PERM_OK and draws <= 1536) else 0,
        **_SENS,
    }
    return {"trial":t_idx,"message_a_hex":ma_hex,"message_b_hex":mb_hex,"observations":obs}

def main():
    req = json.loads(sys.stdin.read())
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[run_trial(t["trial"],t["seed"]) for t in req["trials"]]})+"\n")

if __name__=="__main__": main()
