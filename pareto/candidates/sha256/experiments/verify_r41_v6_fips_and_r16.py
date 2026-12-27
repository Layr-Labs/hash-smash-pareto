import hashlib, json, struct, sys

M = 0xFFFFFFFF
N = 0xFFFFFFFFFFFFFFFF
D = 0x80000000
DW16 = 0xEEFFE000
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179)
IV = tuple(int((p ** 0.5 % 1.0) * (1 << 32)) for p in _P[:8])
K = tuple(int((p ** (1.0 / 3.0) % 1.0) * (1 << 32)) for p in _P)
PAD = (D,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x400)
ML = (3196619725,1625255039,1918206117,1552645623,1812767733,973695100,3977776934,2805776257,805733613,3819902560,3465714214,2381576577,1246650640,2402841721,2046788226,2506757172)
MR = (3196619725,1625255039,1918206117,1552645623,1812767733,3143477756,3977776934,3415046836,1862737104,991885552,2391873127,2583147305,1244541200,2952824091,4171972866,2674398260)
SL = (2818565118,4133264100,3728880836,2053272096,660066524,3981611749,4168504192,3908499559)
SR = (2818565118,4133264100,4233508484,4200755744,660066524,3982143717,3631370624,1761016423)

rr = lambda x, n: ((x >> n) | (x << (32 - n))) & M
s0 = lambda x: (rr(x, 7) ^ rr(x, 18) ^ (x >> 3)) & M
s1 = lambda x: (rr(x, 17) ^ rr(x, 19) ^ (x >> 10)) & M
S0 = lambda x: (rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)) & M
S1 = lambda x: (rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)) & M

def sf(st, w, r):
    a,b,c,d,e,f,g,h = st
    t1 = (h + S1(e) + ((e & f) ^ ((~e & M) & g)) + K[r] + w) & M
    t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M
    return ((t1 + t2) & M, a, b, c, (d + t1) & M, e, f, g)

def sb(st, w, r):
    a1,b1,c1,d1,e1,f1,g1,h1 = st
    a,b,c,e,f,g = b1,c1,d1,f1,g1,h1
    t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M
    t1 = (a1 - t2) & M
    return (a, b, c, (e1 - t1) & M, e, f, g, (t1 - S1(e) - ((e & f) ^ ((~e & M) & g)) - K[r] - w) & M)

def ex(m, nr=41):
    W = list(m)
    for t in range(16, nr):
        W.append((s1(W[t-2]) + W[t-7] + s0(W[t-15]) + W[t-16]) & M)
    return W

def cr(cv, blk, nr=41):
    W = ex(blk, nr); s = cv
    for r in range(nr): s = sf(s, W[r], r)
    return tuple((cv[i] + s[i]) & M for i in range(8))

def r16_pos_ctrl():
    b0 = struct.unpack(">16I", hashlib.sha256(b"r16-positive-control-4269").digest() * 2)
    cv1 = cr(IV, b0, 16)
    ml = [(0x12345678 + i * 0x09050301) & M for i in range(16)]
    sL = cv1; aL = []
    for r in range(9): sL = sf(sL, ml[r], r); aL.append(sL[0])
    at = list(aL); at[0] ^= D; mr = list(ml); sR = cv1
    for r in range(9):
        a,b,c,d,e,f,g,h = sR
        t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M
        t1 = (at[r] - t2) & M
        mr[r] = (t1 - h - S1(e) - ((e & f) ^ ((~e & M) & g)) - K[r]) & M
        sR = sf(sR, mr[r], r)
    dL = cr(cr(cv1, ml, 16), PAD, 16)
    dR = cr(cr(cv1, mr, 16), PAD, 16)
    return 1 if (sL == sR and ml != mr and dL == dR) else 0

def sm(x):
    x = (x + 0x9E3779B97F4A7C15) & N
    x = ((x ^ (x >> 30)) * 0xBF58476D1CE4E5B9) & N
    x = ((x ^ (x >> 27)) * 0x94D049BB133111EB) & N
    return (x ^ (x >> 31)) & N

def red_mask_pair(s64, mb, mw):
    st = s64 ^ 0x56364954454D3431; ts = {}
    for i in range(4):
        st = sm(st); tg = ((st & 3) << 2) | i; sa = []
        for _ in range(5): st = sm(st); sa.append(st & M)
        ts[tg] = tuple(sa)
    b0 = []
    for _ in range(15): st = sm(st); b0.append(st & M)
    st = sm(st); wb = st & M; s15 = IV
    for r in range(15): s15 = sf(s15, b0[r], r)
    mk = (1 << mb) - 1; ht = dr = 0
    for j in range(mw):
        dr += 1; w15 = (wb + j) & M; W = ex(b0 + [w15], 41); s = s15
        for r in range(15, 41): s = sf(s, W[r], r)
        cv1 = tuple((IV[i] + s[i]) & M for i in range(8)); tg = cv1[0] & 15
        if tg in ts:
            ht += 1; a,b,c,d,e,f,g,h = cv1; ws = []; sa = ts[tg]
            for r in range(5):
                t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M; t1 = (sa[4-r] - t2) & M
                ws.append((t1 - h - S1(e) - ((e & f) ^ ((~e & M) & g)) - K[r]) & M)
                a,b,c,d,e,f,g,h = (t1 + t2) & M, a, b, c, (d + t1) & M, e, f, g
            bL = tuple(ws) + ML[5:]; bR = tuple(ws) + MR[5:]
            hL = cr(cr(cv1, bL, 41), PAD, 41); hR = cr(cr(cv1, bR, 41), PAD, 41)
            if ((hL[7] ^ hR[7]) & mk) == 0:
                b0f = b0 + [w15]
                return (struct.pack(">32I", *b0f, *bL).hex(), struct.pack(">32I", *b0f, *bR).hex(),
                        {"reduced_mask_bits": mb, "p2_budget": mw, "p2_draws": dr, "p2_prefix_hits": ht, "backsolve_s5_ok": 1 if (a,b,c,d)==sa[:4] else 0, "mask_hit_ok": 1})
    return None, None, {"reduced_mask_bits": mb, "p2_budget": mw, "p2_draws": dr, "p2_prefix_hits": ht, "backsolve_s5_ok": 0, "mask_hit_ok": 0}

def main():
    req = json.loads(sys.stdin.read()); ev = req.get("event", {}); mb = 8
    if isinstance(ev, dict) and ev.get("kind") == "digest-xor-mask":
        mv = int(ev["mask_hex"], 16); mb = bin(mv).count("1") if mv else 8
    WL0 = ex(ML, 41); WR0 = ex(MR, 41); r16k = r16_pos_ctrl(); out = []
    for it in req.get("trials", []):
        i = int(it.get("trial", it.get("trial_index", 0)))
        s64 = int.from_bytes(hashlib.sha256(bytes.fromhex(it["seed"])).digest()[:8], "big")
        ma, mbh, obs = red_mask_pair(s64, mb, 256)
        if i == 0:
            L = sb(SL, WL0[17], 17); R = sb(SR, WR0[17], 17)
            s17 = 1 if (sf(L, WL0[17], 17) == SL and sf(R, WR0[17], 17) == SR) else 0
            s19 = s26 = s27 = 0
            for r in range(17, 41):
                if r == 19: s19 = 1 if (((L[0] - R[0]) & M) == D and L[4] == R[4]) else 0
                if r == 26: s26 = 1 if tuple((L[j] - R[j]) & M for j in range(8)) == (0,0,0,0,0,0,0,D) else 0
                L = sf(L, WL0[r], r); R = sf(R, WR0[r], r)
                if r == 26: s27 = 1 if L == R else 0
            obs.update({"r41_s17_ok": s17, "r41_s19_ok": s19, "r41_s26_ok": s26, "r41_s27_ok": s27, "r41_s41_eq": 1 if L == R else 0, "r16_pos_ctrl_ok": r16k})
        else:
            obs["r16_pos_ctrl_ok"] = r16k
        out.append({"trial": i, "message_a_hex": ma, "message_b_hex": mbh, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
