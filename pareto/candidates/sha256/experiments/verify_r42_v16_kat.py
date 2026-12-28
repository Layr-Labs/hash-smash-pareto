"""Pure-Python stdlib R42 v16 05FE+0x0137be70+t7=0x02088100 (4x dW7) literal 2-input Boolean gate-counting KAT (0 file reads)."""
import hashlib as H, json, struct as S, sys
M = 0xFFFFFFFF; Q = (1 << 64) - 1; G = [0]; Z = 1 << 63
RC = (0x8000808B, Z|0x8B, Z|0x8089, Z|0x8003, Z|0x8002, Z|128, 0x800A, Z|0x8000000A, Z|0x80008081, Z|0x8080, 0x80000001, Z|0x80008008)
RH = (0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
PI = (0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
TV = (0xc05c60a1ce8ec7ca, 0x44afa6fe8e4ad5c6, 0xe704704fe9fa0c61, 0xa0979a6ea02171b5)
def A(a, b): G[0] += 1; return a & b
def O(a, b): G[0] += 1; return a | b
def X(a, b): G[0] += 1; return a ^ b
def A6(a, b): G[0] += 64; return a & b
def X6(a, b): G[0] += 64; return a ^ b
def T(f, *a): G[0] = 0; return f(*a), G[0]
rl = lambda x, n: (x << n | x >> 64 - n) & Q if n else x
rr = lambda x, n: (x >> n | x << 32 - n) & M
pk = lambda a: sum(v << i for i, v in enumerate(a))
S1 = lambda x: rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)
s0 = lambda x: rr(x, 7) ^ rr(x, 18) ^ x >> 3
s1 = lambda x: rr(x, 17) ^ rr(x, 19) ^ x >> 10
def INC(x, n):
    r, c = (x & 1) ^ 1, x & 1
    for i in range(1, n - 1):
        v = x >> i & 1; r |= X(v, c) << i; c = A(v, c)
    return r | X(x >> n - 1 & 1, c) << n - 1
def AS3(a, b, sb=0):
    b2 = ~b & M if sb else b; r, c = X(a & 1, b & 1), (O if sb else A)(a & 1, b2 & 1)
    for i in range(1, 31):
        u, v = a >> i & 1, b2 >> i & 1; x = X(u, v); r |= X(x, c) << i; c = O(A(u, v), A(x, c))
    return r | X(X(a >> 31 & 1, b2 >> 31 & 1), c) << 31
def ts(k, ct, cnt=0):
    s = [*k, *ct, 31] + [0]*11 + [Z, 0, 0, 0, 0]; gs = []
    xf = X6 if cnt else int.__xor__; af = A6 if cnt else int.__and__
    for r in range(2 if cnt else 12):
        G[0] = 0
        C = [xf(s[0], s[5]) ^ s[20], xf(s[1], s[6]), xf(s[2], s[7]), s[3] ^ s[8], s[4]] if r == 0 else [xf(xf(xf(xf(s[x], s[x+5]), s[x+10]), s[x+15]), s[x+20]) for x in range(5)]
        D = [xf(C[(x+4)%5], rl(C[(x+1)%5], 1)) for x in range(5)]; B = [0]*25
        for i in range(25): B[PI[i]] = rl(xf(s[i], D[i%5]) if (r > 0 or i < 8) else s[i] ^ D[i%5], RH[i])
        for y in range(0, 25, 5):
            for x in range(5): s[y+x] = xf(B[y+x], af(~B[y+(x+1)%5] & Q, B[y+(x+2)%5]))
        s[0] ^= RC[r]; gs.append(G[0])
    return gs if cnt else s[:21]
def r6(s):
    s = (s + 0x9E3779B97F4A7C15) & Q
    z = ((s ^ (s >> 30)) * 0xBF58476D1CE4E5B9) & Q
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & Q
    return s, z ^ (z >> 31)
def w6_lin11(a3, b42, a42, cg, mb, mx, cb, cx, c6):
    sg = AS3(a42, cg, 0)
    mj = mb ^ (mx & a3); G[0] += 64
    ch = cb ^ (cx & sg); G[0] += 64
    w = AS3(AS3(AS3(c6, b42, 1), mj, 0), ch, 1)
    b = O(O(O(O(O(w>>20&1, (~w)>>7&1), (~w)>>9&1), (~w)>>14&1), (~w)>>18&1), (~w)>>24&1)
    for i, j in ((0,17),(5,15),(8,29),(10,21),(10,25)):
        b = O(b, X(w>>i&1, w>>j&1)^1)
    b = O(b, X(X(w>>5&1, w>>10&1), X(w>>22&1, w>>26&1)))
    u_or = O((~w)>>27&1, (~w)>>31&1)
    b2b = O(A(w>>22&1, O(O(O(O(w>>1&1, w>>5&1), (~w)>>10&1), w>>11&1), u_or)), A(w>>10&1, u_or))
    b = O(b, b2b)
    return (b & 1) ^ 1, w
def pack8_any(hm, lv, open_bit):
    out = 0
    for bit in range(8):
        x = A(hm >> bit & 1, lv >> bit & 1)
        y = A(x, int(bool(open_bit)))
        out |= y << bit
    return out & 0xFF
def count_pack8_any():
    # the pack8 circuit is input-independent (8 x 2 two-input ANDs): trace it once for the gate count,
    # then check correctness exhaustively per bit position over all (hm, lv, open) in {0,1}^3
    _, worst = T(pack8_any, 0, 0, 0)
    correct = True
    for bit in range(8):
        for hm in (0, 1):
            for lv in (0, 1):
                for opened in (0, 1):
                    out, gates = T(pack8_any, hm << bit, lv << bit, opened)
                    correct &= (out == (((hm << bit) & (lv << bit)) & (0xFF if opened else 0)))
                    worst = max(worst, gates)
    return worst, int(correct)
def rt(sb, ti):
    r = int.from_bytes(H.sha256(sb + b"r42-v16-kat" + S.pack(">QQ", ti, 0)).digest()[:8], "big"); bad = 0
    ro = int(tuple(ts((0,0,0,0), (0,0,0,0))[:4]) == TV); bad += 1 - ro
    rk = S.unpack("<4Q", H.sha256(sb).digest()); g0, g1 = ts(rk, (ti,0,0,0), 1); gts = g0 + 11*g1; bad += (gts != 74624)
    r, z0 = r6(r); r, z1 = r6(r); u0, u1 = z0 & M, z1 & M; s3, ga = T(AS3, u0, u1, 0); d3, gs = T(AS3, u0, u1, 1)
    bad += (s3 != (u0+u1 & M)) + (d3 != (u0-u1 & M)) + (ga != 154) + (gs != 154)
    gev = 22*64 + 79*ga + 63*32
    vals = []
    for _ in range(9): r, z = r6(r); vals.append(z & M)
    (ok_l, w_l), gl11 = T(w6_lin11, *vals)
    ref_w = (vals[8] - vals[1] + (vals[4] ^ (vals[5] & vals[0])) - (vals[6] ^ (vals[7] & ((vals[2] + vals[3]) & M)))) & M
    ref_l = int(((ref_w & 0x01144280) == 0x01044280) and all((((ref_w>>i)^(ref_w>>j))&1)==1 for i,j in ((0,17),(5,15),(8,29),(10,21),(10,25))) and ((((ref_w>>5)^(ref_w>>10)^(ref_w>>22)^(ref_w>>26))&1)==0) and not (((ref_w>>22&1) and ((ref_w>>1&1)|(ref_w>>5&1)|(((~ref_w)>>10)&1)|(ref_w>>11&1)|(((~ref_w)>>27)&1)|(((~ref_w)>>31)&1))) or ((ref_w>>10&1) and ((((~ref_w)>>27)&1)|(((~ref_w)>>31)&1)))))
    bad += (w_l != ref_w) + (ok_l != ref_l) + (gl11 != 772)
    # Planted F_6 witness W6=0x872f6bb8 must pass lin12 (EQ10)!
    bw = 0x872f6bb8
    bad += not (((bw & 0x01144280) == 0x01044280) and all((((bw>>i)^(bw>>j))&1)==1 for i,j in ((0,17),(5,15),(8,29),(10,21),(10,25))) and ((((bw>>5)^(bw>>10)^(bw>>22)^(bw>>26))&1)==0))
    # Verify all 4 dW7 partners satisfy ds0(w, d) == 0x02088100!
    partners = ((0, 0x00400800),(0x88befb53, 0x003ff800),(0x82d01666, 0xffc00800),(0xd0d1fe32, 0xffbff800))
    f7_partners_ok = sum(((s0((w7+d7)&M) - s0(w7)) & M) == 0x02088100 for w7, d7 in partners)
    bad += len(partners) - f7_partners_ok
    # Verify W22 closure dw15+t7+dw6 == 0!
    w22_ok = int(((0x80cbc580 + 0x02088100 + 0x7d2bb980) & M) == 0)
    bad += 1 - w22_ok
    # Verify W21 closure dw14+ds0(W6,dw6) == 0!
    w21_ok = int(((0x0137be70 + s0((0x872f6bb8 + 0x7d2bb980)&M) - s0(0x872f6bb8)) & M) == 0)
    bad += 1 - w21_ok
    for n, eg in ((19, 35), (28, 53), (29, 55)): r, z = r6(r); mk = (1 << n) - 1; bad += T(INC, z & mk, n) != ((z + 1) & mk, eg)
    g_pack8, pack8_ok = count_pack8_any()
    bad += 1 - pack8_ok
    return {"kat_bad": bad, "g_ts128": gts, "g_eval_outer": gev, "g_chk1_w6_lin11": gl11, "g_chk8_w6_lin11": 8*gl11, "g_pack8": g_pack8, "f7_partners_ok": f7_partners_ok, "w21_w22_ok": w21_ok * w22_ok, "turboshake128_rfc_ok": ro}
pl = json.loads(sys.stdin.read())
print(json.dumps({"schema_version": 1, "trials": [{"trial": int(t.get("trial", 0)), "message_a_hex": None, "message_b_hex": None, "observations": rt(bytes.fromhex(str(t["seed"])), int(t.get("trial", 0)))} for t in pl.get("trials", [])]}, separators=(",", ":")))
