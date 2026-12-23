"""R40 real-core S6-float ledger and yield verifier: recomputes B_win from the embedded site matrix (Table 8.1A), the Part A Clopper-Pearson bound, p_hit, G_WIN, B_total and time_log2 in exact Decimal (exact binomial series of the independent draws), and runs a partial head compare on unmodified compress40 outputs."""
import hashlib, json, sys
from decimal import Decimal as Dc, ROUND_CEILING, ROUND_FLOOR, getcontext

from decimal import Decimal, ROUND_FLOOR, getcontext
_PI = Decimal("3.14159265358979323846264338327950288419716939937510582097494459")
def _lgam(z):
    z = Decimal(z); s = Decimal(0)
    while z < 60: s -= z.ln(); z += 1
    return s + (z - Decimal("0.5")) * z.ln() - z + (2 * _PI).ln() / 2 + Decimal(1) / (12 * z) - Decimal(1) / (360 * z ** 3) + Decimal(1) / (1260 * z ** 5) - Decimal(1) / (1680 * z ** 7) + Decimal(1) / (1188 * z ** 9) - Decimal(691) / (360360 * z ** 11)
def _ibeta(x, a, b):
    """regularized incomplete beta I_x(a, b) = P(Beta(a, b) <= x) for x < (a + 1) / (a + b + 2): front factor x^a (1-x)^b / (a B(a, b)) times the Lentz continued fraction"""
    a = Decimal(a); b = Decimal(b); tiny = Decimal(10) ** -50
    front = (a * x.ln() + b * (1 - x).ln() - (_lgam(a) + _lgam(b) - _lgam(a + b))).exp() / a
    qab, qap, qam = a + b, a + 1, a - 1
    c = Decimal(1); d = 1 - qab * x / qap
    if abs(d) < tiny: d = tiny
    d = 1 / d; h = d
    for m in range(1, 200000):
        m_ = Decimal(m); m2 = 2 * m_
        aa = m_ * (b - m_) * x / ((qam + m2) * (a + m2))
        d = 1 + aa * d; d = tiny if abs(d) < tiny else d; c = 1 + aa / c; c = tiny if abs(c) < tiny else c; d = 1 / d; h *= d * c
        aa = -(a + m_) * (qab + m_) * x / ((a + m2) * (qap + m2))
        d = 1 + aa * d; d = tiny if abs(d) < tiny else d; c = 1 + aa / c; c = tiny if abs(c) < tiny else c; d = 1 / d; de = d * c; h *= de
        if abs(de - 1) < Decimal(10) ** -45: break
    return front * h
def cp_lower(k, n, alpha):
    """one-sided exact Clopper-Pearson lower bound: the p with P(Bin(n, p) >= k) = alpha, i.e. I_p(k, n - k + 1) = alpha (60-digit Decimal, bisection), floored to 12 significant digits"""
    alpha = Decimal(alpha); lo, hi = Decimal(0), Decimal(k) / Decimal(n)
    for _ in range(140):
        mid = (lo + hi) / 2
        if _ibeta(mid, k, n - k + 1) < alpha: lo = mid
        else: hi = mid
    x = (lo + hi) / 2; e = x.adjusted(); return x.quantize(Decimal(1).scaleb(e - 11), rounding=ROUND_FLOOR)

getcontext().prec = 130
D, N_TGT, WIN, EXIT_G = 60998, 69058, 65536, 4546
W = {"int32_add": 154, "int32_subtract": 154, "int32_xor": 32, "int32_and": 32, "int32_or": 32, "int32_not_equal": 63, "int32_ucompare": 125, "int32_equal": 63, "int64_add": 314, "int64_ucompare": 253, "int64_not_equal": 127, "int1_select": 3}
ROWS = [[1,2,256,{"int1_select":3,"int32_equal":1,"int64_add":4,"int64_not_equal":3,"int64_ucompare":7}],[65537,1,0,{"int32_ucompare":1}],[65536,0,0,{"int32_add":360,"int32_xor":456,"int32_and":80}],[65536,0,544,{"int32_add":1}],[65536,2,0,{"int32_not_equal":2}],[4,12,32,{"int32_ucompare":1,"int32_add":1,"int32_equal":10}],[1,1,0,{"int32_ucompare":1}],[4,11,2080,{"int32_add":64,"int32_and":7,"int32_not_equal":5,"int32_subtract":20,"int32_ucompare":1,"int32_xor":92,"int64_not_equal":4}],[8,0,0,{"int32_add":360,"int32_xor":456,"int32_and":80}]]
FR = [["compress40_reg", 10, 768, 256, 8], ["store_u256_be", 8, 320, 0, 8], ["store_u32_be", 8, 96, 0, 64], ["independent_uniform_random256", 2, 64, 0, 131072]]
FIB = []
PARTA = {int(k): v for k, v in {"0": [64643, 68719476736]}.items()}
HEADFIB = [[128, 28, 6624, 0], [128, 28, 6624, 0], [128, 28, 6624, 0], [128, 28, 6624, 0], [128, 24, 6624, 0]]
FILED = "indep"
EXPECT = {'b_win': 4918480006, 'all': {'g_win': 245693929048730417504543217501313591149410935332220148288172, 'b_total': 1208440677621763158180128229443120176804436282145883295942249854009244, 'time_log2': '213.589710880168'}, 'one': {'g_win': 245693929048730417504543217501313591149410935332220148288172, 'b_total': 1208440677621763158180128229443120176804436282145883295942249854009244, 'time_log2': '213.589710880168'}}
EPS, B_PRE, TGT = Dc(2) ** -53, 38036599528996520745646608, Dc("0.39") / Dc("1")
HEADS = [(3649112114, 2142175976), (3649112114, 2125398760), (3649112114, 2108621544), (3649112114, 2091844328), (3623946480, 16667157)]
HEAD = HEADS[0]
CORE = [{'S4': [3131427321, 793260033, 296551603, 854294630, 1965186828, 1198338741, 1634392347, 3067137560], 'WL': {4: 1302332552, 5: 49357637, 6: 277317774, 7: 3807257050, 8: 1092221692, 9: 4072166212, 10: 1163916611, 11: 1434587101, 12: 1215859381, 13: 298478744, 14: 4284517352, 15: 18853580, 16: 1091565263}, 'WR': {4: 2450070051, 5: 1564535074, 6: 1216238704, 7: 3153442904, 8: 3958593279, 9: 3068148960, 10: 1566568803, 11: 1468149453, 12: 1285032115, 13: 445764073, 14: 614472691, 15: 586682663, 16: 3205498543}, 'S17L': [4216996129, 1701729479, 1863335976, 1162030302, 4084112366, 351024972, 355869463, 2046842432], 'S17R': [4216996129, 1701729479, 2362685960, 1162030302, 4084112366, 351024972, 4151486775, 2046842432]}, {'S4': [3131427321, 793260033, 296551603, 854294630, 1965186828, 1181561525, 1634392347, 3083914776], 'WL': {4: 1302332552, 5: 49357637, 6: 294094990, 7: 3807257050, 8: 1092221692, 9: 4072166212, 10: 1163916611, 11: 1434587101, 12: 1215859381, 13: 298478744, 14: 4284517352, 15: 18853580, 16: 1091565263}, 'WR': {4: 2450070051, 5: 1564535074, 6: 1233015920, 7: 3153442904, 8: 3958593279, 9: 3068148960, 10: 1566568803, 11: 1468149453, 12: 1285032115, 13: 445764073, 14: 614472691, 15: 586682663, 16: 3205498543}, 'S17L': [4216996129, 1701729479, 1863335976, 1162030302, 4084112366, 351024972, 355869463, 2046842432], 'S17R': [4216996129, 1701729479, 2362685960, 1162030302, 4084112366, 351024972, 4151486775, 2046842432]}, {'S4': [3131427321, 793260033, 296551603, 854294630, 1965186828, 1164784309, 1634392347, 3067137560], 'WL': {4: 1302332552, 5: 49357637, 6: 310872206, 7: 3807257050, 8: 1092221692, 9: 4072166212, 10: 1163916611, 11: 1434587101, 12: 1215859381, 13: 298478744, 14: 4284517352, 15: 18853580, 16: 1091565263}, 'WR': {4: 2450070051, 5: 1564535074, 6: 1249793136, 7: 3153442904, 8: 3958593279, 9: 3068148960, 10: 1566568803, 11: 1468149453, 12: 1285032115, 13: 445764073, 14: 614472691, 15: 586682663, 16: 3205498543}, 'S17L': [4216996129, 1701729479, 1863335976, 1162030302, 4084112366, 351024972, 355869463, 2046842432], 'S17R': [4216996129, 1701729479, 2362685960, 1162030302, 4084112366, 351024972, 4151486775, 2046842432]}, {'S4': [3131427321, 793260033, 296551603, 854294630, 1965186828, 1148007093, 1634392347, 3083914776], 'WL': {4: 1302332552, 5: 49357637, 6: 327649422, 7: 3807257050, 8: 1092221692, 9: 4072166212, 10: 1163916611, 11: 1434587101, 12: 1215859381, 13: 298478744, 14: 4284517352, 15: 18853580, 16: 1091565263}, 'WR': {4: 2450070051, 5: 1564535074, 6: 1266570352, 7: 3153442904, 8: 3958593279, 9: 3068148960, 10: 1566568803, 11: 1468149453, 12: 1285032115, 13: 445764073, 14: 614472691, 15: 586682663, 16: 3205498543}, 'S17L': [4216996129, 1701729479, 1863335976, 1162030302, 4084112366, 351024972, 355869463, 2046842432], 'S17R': [4216996129, 1701729479, 2362685960, 1162030302, 4084112366, 351024972, 4151486775, 2046842432]}, {'S4': [3131427321, 793260033, 296551603, 787185862, 2007129962, 3250356514, 4004947499, 3728384524], 'WL': {4: 1302332552, 5: 55944458, 6: 2545433029, 7: 3832422684, 8: 1159330460, 9: 4072166212, 10: 1163916611, 11: 1434587101, 12: 1215859381, 13: 298478744, 14: 4284517352, 15: 18853580, 16: 1091565263}, 'WR': {4: 2450070051, 5: 3647266177, 6: 3551462947, 7: 3178608538, 8: 4025702047, 9: 3068148960, 10: 1566568803, 11: 1468149453, 12: 1285032115, 13: 445764073, 14: 614472691, 15: 586682663, 16: 3205498543}, 'S17L': [4216996129, 1701729479, 1863335976, 1162030302, 4084112366, 351024972, 355869463, 2046842432], 'S17R': [4216996129, 1701729479, 2362685960, 1162030302, 4084112366, 351024972, 4151486775, 2046842432]}]
M32 = 0xFFFFFFFF
K = [1116352408, 1899447441, 3049323471, 3921009573, 961987163, 1508970993, 2453635748, 2870763221, 3624381080, 310598401, 607225278, 1426881987, 1925078388, 2162078206, 2614888103, 3248222580, 3835390401, 4022224774, 264347078, 604807628, 770255983, 1249150122, 1555081692, 1996064986, 2554220882, 2821834349, 2952996808, 3210313671, 3336571891, 3584528711, 113926993, 338241895, 666307205, 773529912, 1294757372, 1396182291, 1695183700, 1986661051, 2177026350, 2456956037]
IV = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]
def rr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def compress40(cv, blk):
    w = list(blk)
    for t in range(16, 40): w.append((rr(w[t - 2], 17) ^ rr(w[t - 2], 19) ^ (w[t - 2] >> 10)) + w[t - 7] + (rr(w[t - 15], 7) ^ rr(w[t - 15], 18) ^ (w[t - 15] >> 3)) + w[t - 16] & M32)
    a, b, c, d, e, f, g, h = cv
    for t in range(40):
        t1 = (h + (rr(e, 6) ^ rr(e, 11) ^ rr(e, 25)) + ((e & f) ^ (~e & M32 & g)) + K[t] + w[t]) & M32
        t2 = ((rr(a, 2) ^ rr(a, 13) ^ rr(a, 22)) + ((a & b) ^ (a & c) ^ (b & c))) & M32
        h, g, f, e, d, c, b, a = g, f, e, (d + t1) & M32, c, b, a, (t1 + t2) & M32
    return [(x + y) & M32 for x, y in zip(cv, [a, b, c, d, e, f, g, h])]
PK = [0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f]
P17 = 0.12500007814523997
def pstep(s, w, k):
    a, b, c, d, e, f, g, h = s
    t1 = (h + (rr(e, 6) ^ rr(e, 11) ^ rr(e, 25)) + ((e & f) ^ (~e & M32 & g)) + PK[k] + w) & M32
    t2 = ((rr(a, 2) ^ rr(a, 13) ^ rr(a, 22)) + ((a & b) ^ (a & c) ^ (b & c))) & M32
    return [(t1 + t2) & M32, a, b, c, (d + t1) & M32, e, f, g]
def parta(sd):
    dg = hashlib.sha256(bytes.fromhex(sd) + b"partA-core").digest(); idx = dg[0] * 256 + dg[1]; idx = idx - (idx // len(CORE)) * len(CORE); core = CORE[idx]
    raw = hashlib.shake_256(bytes.fromhex(sd) + b"partA").digest(4 * 24000); pos = [0]
    def nxt():
        v = int.from_bytes(raw[4 * pos[0]:4 * pos[0] + 4], "little"); pos[0] += 1; return v
    n17, per = 3000, 32; k17 = k18 = k19 = k20 = k21 = n19 = n20 = n21 = 0; s17 = []; s18 = []; s19 = []; s20 = []
    for i in range(n17):
        w = nxt(); x = pstep(core["S17L"], w, 0); y = pstep(core["S17R"], w, 0)
        if (x[0] ^ y[0]) == 0x82001020: k17 += 1; s17.append((x, y))
    for x0, y0 in s17:
        w = nxt(); x = pstep(x0, w, 1); y = pstep(y0, w, 1)
        if x[0] == y[0] and x[4] == y[4]: k18 += 1; s18.append((x, y))
    for x0, y0 in s18:
        for j in range(per):
            w = nxt(); x = pstep(x0, w, 2); y = pstep(y0, w, 2); n19 += 1
            if x[0] == y[0] and x[4] == y[4]: k19 += 1; s19.append((x, y))
    for x0, y0 in s19[:200]:
        for j in range(per):
            w = nxt(); x = pstep(x0, w, 3); y = pstep(y0, w, 3); n20 += 1
            if x[0] == y[0] and x[4] == y[4]: k20 += 1; s20.append((x, y))
    for x0, y0 in s20[:200]:
        for j in range(2):
            w = nxt(); x = pstep(x0, w, 4); y = pstep(y0, w, 4); n21 += 1
            if x[0] == y[0] and ((y[4] - x[4]) & M32) == 0x7e000fe0: k21 += 1
    band = lambda k, n, p: int(n == 0 or abs(k - n * p) <= 6.0 * (n * p * (1.0 - p)) ** 0.5)
    ok = int(band(k17, n17, P17) and k21 == n21)
    return {"partA_k17_of_3000": k17, "partA_k18_of_k17": k18, "partA_k19": k19, "partA_n19": n19, "partA_k20": k20, "partA_n20": n20, "partA_k21": k21, "partA_n21": n21, "partA_stage_ok": ok}
def th(sd):
    r_ = {**replay(sd), **parta(sd)}
    raw = hashlib.shake_256(bytes.fromhex(sd)).digest(64 * 48); na = nb = 0; seen = {}
    for i in range(48):
        blk = [int.from_bytes(raw[64 * i + 4 * j:64 * i + 4 * j + 4], "little") for j in range(16)]
        cv = compress40(IV, blk)
        if (cv[0] >> 30) == (HEAD[0] >> 30): na += 1
        if (cv[1] >> 30) == (HEAD[1] >> 30): nb += 1
        seen[cv[0] >> 24] = seen.get(cv[0] >> 24, 0) + 1
    pairs = sum(c * (c - 1) // 2 for c in seen.values())
    return {**r_, "inwindow_equal_pairs_top8_of_1128": pairs, "holdout_head_cv0_top2_hits_of_48": na, "holdout_head_cv1_top2_hits_of_48": nb, "holdout_trial_ok": int(1 <= na <= 32 and 1 <= nb <= 32 and r_["replay_s17_ok_of_8"] == 8 and r_["partA_stage_ok"] == 1 and pairs <= 24)}
def solve(mode, bwin, p):
    s = Dc(0); c = Dc(1)
    for k in range(1, 5):
        c = c * Dc(WIN - k + 1) / Dc(k); s += (c * p ** k) * (1 if k & 1 else -1)
    pw = s * (1 - EPS)
    g = int((-(1 - TGT).ln() / pw).to_integral_value(rounding=ROUND_CEILING)); assert Dc(g) * pw >= -(1 - TGT).ln()
    bt = g * bwin + EXIT_G + N_TGT + B_PRE; t = ((Dc(bt) / Dc(D)).ln() / Dc(2).ln()).quantize(Dc("1e-12"), rounding=ROUND_CEILING)
    return g, bt, str(t)
def trial0():
    prim = {}; dec = wb = 0
    for mult, d, b, ops in ROWS:
        dec += mult * d; wb += mult * b
        for k, v in ops.items(): prim[k] = prim.get(k, 0) + mult * v
    gp = sum(W[k] * v for k, v in prim.items()); fr = sum(nc * (3 * (kf - 1) * wa + (kf - 1) * wr + 3 * kf) for _, kf, wa, wr, nc in FR)
    bwin = gp + 3 * dec + 3 * wb + fr
    LA = {g: cp_lower(v[0], v[1], Dc("0.01") / Dc(len(PARTA))) for g, v in PARTA.items()}; la = LA[0]
    p = sum(Dc(2) ** -64 * Dc(f4) / Dc(2 ** 32) * Dc(f5) / Dc(2 ** 32) * Dc(2) ** -32 * Dc(f25) / Dc(2 ** 32) * LA[g] * Dc(2) ** -Dc("29.0551") for f4, f5, f25, g in HEADFIB)
    out = {"b_win": bwin, "b_win_ok": int(bwin == EXPECT["b_win"]), "cp_lcb_partA": float(la), "p_hit_log2": float(-p.ln() / Dc(2).ln())}
    for mode in ("all",):
        g, bt, t = solve(mode, bwin, p); e = EXPECT[mode]
        out[mode + "_credit_time_log2"] = float(t); out[mode + "_credit_ok"] = int(g == e["g_win"] and bt == e["b_total"] and t == e["time_log2"])
    out["all_ok"] = int(out["b_win_ok"] and out["all_credit_ok"])
    return out
def replay(sd):
    idx = hashlib.sha256(bytes.fromhex(sd)).digest()[0] * 256 + hashlib.sha256(bytes.fromhex(sd)).digest()[1]; idx = idx - (idx // 5) * 5; core = CORE[idx]
    S0 = lambda x: rr(x, 2) ^ rr(x, 13) ^ rr(x, 22); S1 = lambda x: rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)
    ch = lambda e, f, g: ((e & f) ^ (~e & M32 & g)); mj = lambda a, b, c: (a & b) ^ (a & c) ^ (b & c)
    a4, a3, a2, a1, e4, e3, e2s, e1s = core["S4"]; WL = core["WL"]; WR = core["WR"]; Z = lambda x: x & M32
    A0 = Z(S0(a3) + mj(a3, a2, a1) - (a4 - e4)); B0 = Z(S0(a2) + mj(a2, a1, A0) - (a3 - e3))
    raw = hashlib.shake_256(bytes.fromhex(sd) + b"replay").digest(24 * 8); ok = 0
    for t in range(8):
        C0, D0, E0, F0, G0, H0 = [int.from_bytes(raw[24 * t + 4 * i:24 * t + 4 * i + 4], "little") for i in range(6)]
        e2 = Z(a2 - (S0(a1) + mj(a1, A0, B0)) + C0); e1 = Z(a1 - (S0(A0) + mj(A0, B0, C0)) + D0)
        w0 = Z(e1 - D0 - H0 - S1(E0) - ch(E0, F0, G0) - K[0]); w1 = Z(e2 - C0 - G0 - S1(e1) - ch(e1, E0, F0) - K[1])
        w2 = Z(e3 - B0 - F0 - S1(e2) - ch(e2, e1, E0) - K[2]); w3 = Z(e4 - A0 - E0 - S1(e3) - ch(e3, e2, e1) - K[3])
        w4 = Z(WL[4] + e1s + ch(e4, e3, e2s) - e1 - ch(e4, e3, e2)); w5 = Z(WL[5] + e2s - e2)
        res = []
        for lane, W in ((0, WL), (1, WR)):
            m = [w0, w1, w2, w3, w4 if lane == 0 else Z(w4 + W[4] - WL[4]), w5 if lane == 0 else Z(w5 + W[5] - WL[5])] + [W[r] for r in range(6, 17)]
            s = [A0, B0, C0, D0, E0, F0, G0, H0]
            for r in range(17):
                a, b, c, d, e, f, g, h = s; t1 = Z(h + S1(e) + ch(e, f, g) + K[r] + m[r]); t2 = Z(S0(a) + mj(a, b, c)); s = [Z(t1 + t2), a, b, c, Z(d + t1), e, f, g]
            res.append(s)
        ok += int(res[0] == core["S17L"] and res[1] == core["S17R"])
    return {"replay_s17_ok_of_8": ok, "core_head_ok": int((A0, B0) == HEADS[idx])}
PADW = [0x80000000] + [0] * 14 + [1024]
def dig16(cv1, blk): return compress40(compress40(cv1, blk), PADW)[7] & 0xFFFF
def pair_of(sd, trial):
    if trial == 0 or trial - (trial // 8) * 8 != 0: return None, None
    raw = hashlib.shake_256(bytes.fromhex(sd) + b"pairs").digest(64 + 64 * 200)
    cv1 = compress40(IV, [int.from_bytes(raw[4 * i:4 * i + 4], "big") for i in range(16)]); seen = {}
    for j in range(200):
        o = 64 + 64 * j; d = dig16(cv1, [int.from_bytes(raw[o + 4 * i:o + 4 * i + 4], "big") for i in range(16)])
        if d in seen: return (raw[:64] + raw[seen[d]:seen[d] + 64]).hex(), (raw[:64] + raw[o:o + 64]).hex()
        seen[d] = o
    return None, None
def main():
    req = json.loads(sys.stdin.read())
    tr = [dict(zip(("message_a_hex", "message_b_hex"), pair_of(it["seed"], int(it["trial"]))), trial=int(it["trial"]), observations=trial0() if int(it["trial"]) == 0 else th(it["seed"])) for it in req["trials"]]
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": tr}, separators=(",", ":"), sort_keys=True))
if __name__ == "__main__": main()
