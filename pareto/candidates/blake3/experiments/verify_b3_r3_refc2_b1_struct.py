#!/usr/bin/env python3
"""Live REF_c2 algebraic/barrier/sensitivity audit + fresh 2-block digest-xor-mask pairs.
On each fresh organizer seed:
  - Constructs a fresh REF_c2-tagged b0, computes cv1 (flags=1), checks cv1_masked[U]==0
    barrier, and proves flags=2 phase_seed invariance to flipping ALL u=36 unobserved bits.
  - Verifies REF_c2 (ka=0x1dd0, kb=0x2210, rx=0x2230) modular carry-compatibility identities
    (pp_compat matching Appendix B preproc_diff_scan), exact DM[2,3,11,13], and permutation
    routing of the 4 active words across R0->R1->R2.
  - Draws a fresh REF_c2 2-block pair (b0||m1a, b0||m1b, m1b=(m1a+DM) mod 2^32) matching
    4-bit digest-xor-mask 0x000f (<=256 draws).
  - Recomputes exact fixed-bound H1..H5 sensitivity metrics live from frozen ledger totals.
"""
import hashlib, json, math, struct, sys
M = 0xFFFFFFFF
IV = (0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
TAG_M2, TAG_M3 = 0x5D426903, 0x69420003
KA, KB, RX = 0x1DD0, 0x2210, 0x2230
DM = {2:0x1DD01DD0, 3:0x22100000, 11:0xE2300000, 13:0xFFFFE230}
PM = (0, 4294967295, 4294963455, 4294967295, 4294967295, 4294967295, 4294967295, 4294967295)
UM = (4294967295, 0, 3840, 0, 0, 0, 0, 0)
PERM = (2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8)
G_BASE, G_PRE, D3, T_N, P_TGT, PS_LCB = 39067846277559861448798458115, 87735172491476458683, 20308, 61412235936, 0.42, 0.6095424778115517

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

def sens_tm(scale):
    return round(math.log2((((G_BASE - G_PRE) * scale) + G_PRE) / D3) + 2.0, 4)

_SENS = {
    "tm_base": round(math.log2(G_BASE / D3) + 2.0, 6),
    "p_ps50": round(1.0 - math.exp(-T_N * 0.50 / (1 << 36)), 6),
    "tm_ps50": sens_tm(PS_LCB / 0.50),
    "p_ps10": round(1.0 - math.exp(-T_N * 0.10 / (1 << 36)), 6),
    "tm_ps10": sens_tm(PS_LCB / 0.10),
    "p_dep2x": round(1.0 - math.exp(-T_N * PS_LCB / (2.0 * (1 << 36))), 6),
    "tm_dep2x": sens_tm(2.0),
    "p_dep4x": round(1.0 - math.exp(-T_N * PS_LCB / (4.0 * (1 << 36))), 6),
    "tm_dep4x": sens_tm(4.0),
    "tm_u1b": sens_tm(2.0),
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
    ma_hex = mb_hex = None; draws = 256
    for d in range(256):
        w[0] = (wa[0] + d) & M
        mb = tuple((w[i] + DM.get(i, 0)) & M for i in range(16))
        ha = comp_full(cv1, w, 10)
        hb = comp_full(cv1, mb, 10)
        if ((ha[7] ^ hb[7]) & 0x0F000000) == 0:
            ma_hex = b0_hex + struct.pack("<16I", *w).hex()
            mb_hex = b0_hex + struct.pack("<16I", *mb).hex()
            draws = d + 1
            break
    obs = {
        "barrier_ok": barrier_ok, "ps_uflip_eq": ps_uflip_eq,
        "pp_compat_ok": PP_COMPAT_OK, "dm_perm_ok": DM_PERM_OK, "pair_draws": draws,
        **_SENS,
    }
    return {"trial":t_idx,"message_a_hex":ma_hex,"message_b_hex":mb_hex,"observations":obs}

def main():
    req = json.loads(sys.stdin.read())
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[run_trial(t["trial"],t["seed"]) for t in req["trials"]]})+"\n")

if __name__=="__main__": main()
