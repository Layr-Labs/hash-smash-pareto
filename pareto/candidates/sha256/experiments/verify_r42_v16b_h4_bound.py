"""Pure-Python stdlib R42 v16c single-trial-safe ACTUAL B19_16 Phase-1 chain check (0 file reads; consistency/rate check only)."""
import hashlib, json, struct, sys
M32 = 0xFFFFFFFF; M64 = 0xFFFFFFFFFFFFFFFF; B31 = 0x80000000
DW17, DW16, DW15, DW14, DW13, DW6 = 0xEEFFE000, 0x05FE0000, 0x80CBC580, 0x0137BE70, 0xFFDFD000, 0x7D2BB980
W18 = 0x2D227D7B; RCA = 0x915C75F7; RCE = 0x783557BF; A18 = (RCA + W18) & M32; E18 = (RCE + W18) & M32
W16_0, W15_0, W14_0 = 0x020A1555, 0x4557D4DB, 0x78CE0004
DW7_PS = (0x00400800, 0x003FF800, 0xFFC00800, 0xFFBFF800)
W7_WS  = (0x00000000, 0x88BEFB53, 0x82D01666, 0xD0D1FE32)
T7 = 0x02088100
B19_16 = (0x00200015,2,4,8,32,0x00811040,128,0x20100100,512,0x80084400,2048,0x00011000,0x10002000,0x8000,0x40000,0x80000,0x100000,0x400000,0x01000000,0x04000000,0x40000000)
B15_15 = (0x10020001,2,4,8,16,0x44008020,64,0x20000100,4096,8192,0x10000,0x80000,0x800000,0x8000000,0x80000000)
B9_14  = (0x10200001,0x20200102,0x44000004,8,128,0x4000,0x240000,0x88100000,0x01000000)
IMG13  = (0xFFDFD000, 0xFFE05000)
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
K42 = tuple(int((p ** (1 / 3) % 1) * (1 << 32)) for p in _P)
rr = lambda x, n: ((x >> n) | (x << (32 - n))) & M32
S0 = lambda x: (rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)) & M32
S1 = lambda x: (rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)) & M32
s0 = lambda x: (rr(x, 7) ^ rr(x, 18) ^ (x >> 3)) & M32
s1 = lambda x: (rr(x, 17) ^ rr(x, 19) ^ (x >> 10)) & M32
d0a = lambda w, d: (s0((w + d) & M32) - s0(w)) & M32
d1a = lambda w, d: (s1((w + d) & M32) - s1(w)) & M32
CH = lambda e, f, g: ((e & f) ^ ((~e & M32) & g)) & M32
MJ = lambda a, b, c: ((a & (b | c)) | (b & c)) & M32
KW = ((K42[18] + W18 & M32, K42[18] + W18 + B31 & M32), (K42[17] + 0xD5FCFAC6 & M32, K42[17] + 0xD5FCFAC6 + DW17 & M32))
V16 = {(v & -v).bit_length() - 1: v for v in B19_16}
V15 = {(v & -v).bit_length() - 1: v for v in B15_15}
AB = sorted(set(V16) | set(V15))
TR = [(bf, 0 if (bf in V15 and bf in V16) else 1 if bf in V15 else 2, V15.get(bf,0), V16.get(bf,0), tuple(range(bf+1, AB[i+1] if i+1 < len(AB) else 32)), i+1 if i+1 < len(AB) else -1) for i, bf in enumerate(AB)]
def r64(st):
    st = (st + 0x9E3779B97F4A7C15) & M64
    z = ((st ^ (st >> 30)) * 0xBF58476D1CE4E5B9) & M64
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & M64
    return st, z ^ (z >> 31)
def sc(raw, fm, fv):
    o, p, fr = fv, 0, ~fm & M32
    for b in range(32):
        if fr >> b & 1: o |= (raw >> p & 1) << b; p += 1
    return o
def mk(u):
    a7, db, g, h, e5, a5 = u
    A = [[a7, db|0x2000040, a5], [a7, db|0x20140200, a5^B31]]; E = [[g|0x40A01084|512, h|0x20040200, e5+0x7FFFFE00&M32], [g|0x40A83084, h, e5]]; T = [[], []]
    for k in 0, 1:
        a, e, t = A[k], E[k], T[k]
        for r in range(7):
            tr = (A18 if r == 0 else a[r-1]) - S0(a[r]) - MJ(a[r], a[r+1], a[r+2]) & M32; t.append(tr)
            if r < 6: a.append((E18 if r == 0 else e[r-1]) - tr & M32)
            if r < 2: e.append(tr - S1(e[r]) - CH(e[r], e[r+1], e[r+2]) - KW[r][k] & M32)
    cE = [T[k][2] - S1(E[k][2]) - CH(E[k][2], E[k][3], E[k][4]) - K42[16] - DW16*k & M32 for k in (0,1)]
    T2 = [A[k][7] - S0(A[k][8]) & M32 for k in (0,1)]; C2 = [T[k][4] - S1(E[k][4]) - K42[14] & M32 for k in (0,1)]
    E3 = [T[k][3] - S1(E[k][3]) - (E[k][3]&E[k][4]) - K42[15] - DW15*k & M32 for k in (0,1)]
    T3 = [A[k][6] - S0(A[k][7]) - (A[k][7]&A[k][8]) & M32 for k in (0,1)]
    return cE[0],cE[1],cE[0]-T[0][6]&M32,cE[1]-T[1][6]&M32,E3[0],E3[1],~E[0][3]&M32,~E[1][3]&M32,T3[0],T3[1],A[0][7]^A[0][8],A[1][7]^A[1][8],A[0][8],A[1][8],E[0][4],E[1][4],DW6-C2[1]+C2[0]+DW14+T2[1]-T2[0]&M32
def ev(o, w5, w6):
    xL, xR, yL, yR = [o[i] - w6 & M32 for i in range(4)]; bL, bR, tL, tR = o[4]-(o[6]&xL)&M32, o[5]-(o[7]&xR)&M32, o[8]-(o[10]&yL)&M32, o[9]-(o[11]&yR)&M32
    return MJ(o[13],yR,bR-tR-w5)-MJ(o[12],yL,bL-tL-w5)+CH(o[14],xL,bL-w5)-CH(o[15],xR,bR-w5)-o[16]&M32
def run_outer_eq17(o):
    hits = []
    def go(c5, c6, ex, nx):
        e = ev(o, c5, c6)
        for b in ex:
            if e >> b & 1: return
        if nx < 0: hits.append((c5, c6))
        else: dfs(nx, c5, c6)
    def dfs(ni, w5, w6):
        bf, k, v5, v6, ex, nx = TR[ni]
        if k == 0:
            c6 = w6^v6 if (w6>>bf&1) else w6; c50 = w5^v5 if (w5>>bf&1) else w5
            for _ in 0, 1:
                c5 = c50
                for _ in 0, 1:
                    if (ev(o, c5, c6) >> bf & 1) == 0: go(c5, c6, ex, nx)
                    c5 ^= v5
                c6 ^= v6
        elif k == 1:
            c5 = w5^v5 if (w5>>bf&1) else w5
            for _ in 0, 1:
                if (ev(o, c5, w6) >> bf & 1) == 0: go(c5, w6, ex, nx)
                c5 ^= v5
        else:
            c6 = w6^v6 if (w6>>bf&1) else w6
            for _ in 0, 1:
                if (ev(o, w5, c6) >> bf & 1) == 0: go(w5, c6, ex, nx)
                c6 ^= v6
    dfs(0, W15_0, W16_0); return hits
def run_t0_pool(sb):
    st = int.from_bytes(hashlib.sha256(sb + b"H4-r42-v16c-b19-chain").digest()[:8], "big")
    n_eq = 0; dw11_ok = 1; dw11s = set(); n_out = 0; eq17_hits = 0
    for _ in range(256):
        n_out += 1
        st, z3 = r64(st); idx = z3 & ((1 << 45) - 1)
        w16, w15, w14 = W16_0, W15_0, W14_0
        for k in range(21):
            if (idx >> k) & 1: w16 ^= B19_16[k]
        for k in range(15):
            if (idx >> (21 + k)) & 1: w15 ^= B15_15[k]
        for k in range(9):
            if (idx >> (36 + k)) & 1: w14 ^= B9_14[k]
        d11 = (B31 - d1a(w16, DW16)) & M32; dw11s.add(d11)
        ok = int(((d0a(w16, DW16) + DW15) & M32) == 0 and ((d1a(w16, DW16) + d11) & M32) == B31 and ((d0a(w15, DW15) + DW14) & M32) == 0 and ((-(d0a(w14, DW14) + DW13)) & M32) in IMG13)
        n_eq += ok; dw11_ok &= int(((d1a(w16, DW16) + d11) & M32) == B31)
    # Execute REAL 26-node B19_16 Phase-1 DFS on 256 fresh outers (single-trial-[0]-safe!) measuring empirical eq17 rate & variance across independent outers
    n_dfs = 0; eq_list = []
    for _ in range(256):
        n_dfs += 1
        st, z0 = r64(st); st, z1 = r64(st); st, z2 = r64(st)
        u = (sc(z0 & M32, 0xFABD16D5, 0xF2BC12C4), sc((z0>>32)&M32, 0x22140240, 0), sc(z1 & M32, 0x50A93694, 0),
             sc((z1>>32)&M32, 0x20040200, 0), sc(z2 & M32, 0x40000200, 0x40000200), (z2>>32)&M32)
        h_o = len(run_outer_eq17(mk(u)))
        eq17_hits += h_o; eq_list.append(h_o)
    mu_o = eq17_hits / float(n_dfs)
    var_o = sum((x - mu_o) ** 2 for x in eq_list) / float(max(n_dfs - 1, 1))
    se_o = (var_o / float(n_dfs)) ** 0.5
    rho_emp = mu_o / 16.0
    rho_se = se_o / 16.0
    w7_ok = int(all(d0a(w, d) == T7 for w, d in zip(W7_WS, DW7_PS)))
    return {"cube_2p43_tested": n_out, "cube_2p43_valid": n_eq, "dw11_dyn_classes": len(dw11s), "dw11_dyn_ok": dw11_ok, "w7_4p_valid": w7_ok, "b19_dfs_outers": n_dfs, "b19_eq17_hits": eq17_hits, "b19_eq17_mean": round(mu_o, 4), "b19_eq17_se": round(se_o, 4), "rho_eq17_emp": round(rho_emp, 4), "rho_eq17_se": round(rho_se, 4), "b19_nodes": len(TR), "floor_rho_premise": 0.50, "h4_chain_check_ok": int(n_eq == n_out and dw11_ok and w7_ok and len(TR) == 26 and eq17_hits > 0), "complete": 1}
def main():
    trs = json.loads(sys.stdin.read()).get("trials", []); out = []
    sb0 = bytes.fromhex(str(trs[0]["seed"])) if trs else b""
    t0_obs = run_t0_pool(sb0)
    for tr in trs:
        ti = int(tr.get("trial", tr.get("trial_index", 0)))
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": t0_obs if ti == 0 else {"complete": 1}})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")
if __name__ == "__main__": main()
