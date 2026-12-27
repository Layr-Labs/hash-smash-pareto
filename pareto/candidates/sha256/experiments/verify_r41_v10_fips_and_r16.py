import hashlib, json, struct, sys

M = 0xFFFFFFFF
N = 0xFFFFFFFFFFFFFFFF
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
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179)
IV = tuple(int((p ** 0.5 % 1.0) * (1 << 32)) for p in _P[:8])
K = tuple(int((p ** (1.0 / 3.0) % 1.0) * (1 << 32)) for p in _P)
PAD = (0x80000000,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x400)

ML = (0x98185C3C,0x1AFF1805,0x6BB05B25,0xB8371AD1,0x00420069,0xFA7BB6D3,0x69420006,0x849ECF94,
      0x74FAC667,0xBA7673BC,0x4EE3A7F7,0xD114A8A7,0x707EF107,0x0605B842,0xB300DD06,0x13032000)
MR = (0x98185C3C,0x1AFF1805,0x6BB05B25,0xB8371AD1,0x00420069,0xBA559493,0x69420006,0x6BAA588B,
      0x1343A0B4,0x978E454B,0x2EE46897,0xCB128573,0x708F0907,0x05FA403D,0xF326FF46,0x10022000)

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

def ex(m, nr=41):
    W = list(m); Mm = M
    for t in range(16, nr):
        x = W[t-15]; y = W[t-2]
        v0 = (((x >> 7) | (x << 25)) ^ ((x >> 18) | (x << 14)) ^ (x >> 3)) & Mm
        v1 = (((y >> 17) | (y << 15)) ^ ((y >> 19) | (y << 13)) ^ (y >> 10)) & Mm
        W.append((v1 + W[t-7] + v0 + W[t-16]) & Mm)
    return W

def cr(cv, blk, nr=41):
    W = ex(blk, nr); a,b,c,d,e,f,g,h = cv; Kk = K; Mm = M
    for r in range(nr):
        S1e = ((e >> 6) | (e << 26)) ^ ((e >> 11) | (e << 21)) ^ ((e >> 25) | (e << 7))
        S0a = ((a >> 2) | (a << 30)) ^ ((a >> 13) | (a << 19)) ^ ((a >> 22) | (a << 10))
        t1 = (h + S1e + ((e & f) ^ ((~e) & g)) + Kk[r] + W[r]) & Mm
        t2 = (S0a + ((a & b) ^ (a & c) ^ (b & c))) & Mm
        h = g; g = f; f = e; e = (d + t1) & Mm; d = c; c = b; b = a; a = (t1 + t2) & Mm
    return ((cv[0]+a)&Mm,(cv[1]+b)&Mm,(cv[2]+c)&Mm,(cv[3]+d)&Mm,(cv[4]+e)&Mm,(cv[5]+f)&Mm,(cv[6]+g)&Mm,(cv[7]+h)&Mm)

def r16_pos_ctrl():
    b0 = struct.unpack(">16I", hashlib.sha256(b"r16-positive-control-4269").digest() * 2)
    cv1 = cr(IV, b0, 16)
    ml = [(0x12345678 + i * 0x09050301) & M for i in range(16)]
    sL = cv1; aL = []
    for r in range(9):
        sL = sf(sL, ml[r], r); aL.append(sL[0])
    at = list(aL); at[0] ^= 0x80000000; mr = list(ml); sR = cv1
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
    st = s64 ^ 0x56384954454D3431; ts = {}
    for i in range(4):
        st = sm(st); tg = ((st & 3) << 2) | i; sa = []
        for _ in range(5):
            st = sm(st); sa.append(st & M)
        ts[tg] = tuple(sa)
    b0 = []
    for _ in range(15):
        st = sm(st); b0.append(st & M)
    st = sm(st); wb = st & M; s15 = IV
    for r in range(15):
        s15 = sf(s15, b0[r], r)
    mk = (1 << mb) - 1; ht = dr = 0; W = b0 + [0] * 26; Kk = K; Mm = M
    for j in range(mw):
        dr += 1; w15 = (wb + j) & M; W[15] = w15
        for t in range(16, 41):
            x = W[t-15]; y = W[t-2]
            W[t] = ((((y>>17)|(y<<15))^((y>>19)|(y<<13))^(y>>10)) + W[t-7] + (((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3)) + W[t-16]) & Mm
        a,b,c,d,e,f,g,h = s15
        for r in range(15, 41):
            S1e = ((e >> 6) | (e << 26)) ^ ((e >> 11) | (e << 21)) ^ ((e >> 25) | (e << 7))
            S0a = ((a >> 2) | (a << 30)) ^ ((a >> 13) | (a << 19)) ^ ((a >> 22) | (a << 10))
            t1 = (h + S1e + ((e & f) ^ ((~e) & g)) + Kk[r] + W[r]) & Mm
            t2 = (S0a + ((a & b) ^ (a & c) ^ (b & c))) & Mm
            h = g; g = f; f = e; e = (d + t1) & Mm; d = c; c = b; b = a; a = (t1 + t2) & Mm
        cv1 = ((IV[0]+a)&Mm,(IV[1]+b)&Mm,(IV[2]+c)&Mm,(IV[3]+d)&Mm,(IV[4]+e)&Mm,(IV[5]+f)&Mm,(IV[6]+g)&Mm,(IV[7]+h)&Mm); tg = cv1[0] & 15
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
                        {"reduced_mask_bits": mb, "p2_draws": dr, "p2_prefix_hits": ht, "backsolve_s5_ok": 1 if (a,b,c,d)==sa[:4] else 0, "mask_hit_ok": 1})
    return None, None, {"reduced_mask_bits": mb, "p2_draws": dr, "p2_prefix_hits": ht, "backsolve_s5_ok": 0, "mask_hit_ok": 0}

def main():
    req = json.loads(sys.stdin.read()); ev = req.get("event", {}); mb = 8
    if isinstance(ev, dict) and ev.get("kind") == "digest-xor-mask":
        mv = int(ev["mask_hex"], 16); mb = bin(mv).count("1") if mv else 8
    WL = ex(ML, 41); WR = ex(MR, 41); r16k = r16_pos_ctrl(); out = []
    d_ok = 1
    for t, exp in ((5,DW5),(6,0),(10,DW10),(11,DW11),(12,DW12),(13,DW13),(14,DW14),(15,DW15),(16,DW16),(17,DW17),(26,DK)):
        if ((WR[t] - WL[t]) & M) != exp:
            d_ok = 0
    for t in list(range(18, 26)) + list(range(27, 41)):
        if WL[t] != WR[t]:
            d_ok = 0
    for it in req.get("trials", []):
        i = int(it.get("trial", it.get("trial_index", 0)))
        s64 = int.from_bytes(hashlib.sha256(bytes.fromhex(it["seed"])).digest()[:8], "big")
        ma, mbh, obs = red_mask_pair(s64, mb, 208)
        obs["r16_pos_ctrl_ok"] = r16k
        obs["n43_sched41_ok"] = d_ok
        obs["n43_dk_neg_dw17_ok"] = 1 if ((-DK) & M) == DW17 else 0
        out.append({"trial": i, "message_a_hex": ma, "message_b_hex": mbh, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
