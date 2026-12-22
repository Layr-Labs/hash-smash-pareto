"""R40 real-core S6-float ledger and yield verifier: recomputes B_win from the embedded site matrix (Table 8.1A), the Part A Clopper-Pearson bound, p_hit, G_WIN, B_total and time_log2 in exact Decimal for both credits of the draws of a window, and runs a partial head compare on unmodified compress40 outputs."""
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

getcontext().prec = 80
D, N_TGT, WIN, EXIT_G = 60998, 69058, 65536, 4546
W = {"int32_add": 154, "int32_subtract": 154, "int32_xor": 32, "int32_and": 32, "int32_or": 32, "int32_not_equal": 63, "int32_ucompare": 125, "int32_equal": 63, "int64_add": 314, "int64_ucompare": 253, "int64_not_equal": 127, "int1_select": 3}
ROWS = [[1,2,256,{"int1_select":3,"int32_equal":1,"int64_add":4,"int64_not_equal":3,"int64_ucompare":7}],[1,0,2016,{"int32_add":151,"int32_and":32,"int32_xor":188}],[65537,1,0,{"int32_ucompare":1}],[65536,0,32,{"int32_add":210,"int32_and":48,"int32_xor":245}],[65536,1,0,{"int32_not_equal":1}],[4,2,32,{"int32_ucompare":1,"int32_add":2,"int32_not_equal":1}],[4,11,2080,{"int32_add":64,"int32_and":7,"int32_not_equal":5,"int32_subtract":20,"int32_ucompare":1,"int32_xor":92,"int64_not_equal":4}],[12,0,0,{"int32_add":360,"int32_xor":456,"int32_and":80}]]
FR = [["compress40_reg", 3, 768, 256, 12], ["store_u256_be", 8, 320, 0, 8], ["store_u32_be", 8, 96, 0, 64]]
FIB = [160, 27, 288]
PARTA = [1920, 4000000000]
FILED = "all"
EXPECT = {'b_win': 2754158796, 'all': {'g_win': 179649437477608975966675603091321699071811725173413816130971738, 'b_total': 494783078425408814207172215132568448764295298543501212864657129414887228, 'time_log2': '222.267216578038'}, 'one': {'g_win': 11773325887836337111643703079721902605606632139705551594278575501350, 'b_total': 32425609052158957264454738855028367295086824823506346982339981606022387154380, 'time_log2': '238.267194564426'}}
EPS, B_PRE, TGT = Dc(2) ** -86, 1208925819614629174706176, Dc("0.39") / Dc("1")
HEAD = (3559397008, 1208756627)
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
def th(sd):
    raw = hashlib.shake_256(bytes.fromhex(sd)).digest(64 * 256); na = nb = 0
    for i in range(256):
        blk = [int.from_bytes(raw[64 * i + 4 * j:64 * i + 4 * j + 4], "little") for j in range(16)]
        cv = compress40(IV, blk)
        if (cv[0] >> 28) == (HEAD[0] >> 28): na += 1
        if (cv[1] >> 28) == (HEAD[1] >> 28): nb += 1
    return {"holdout_head_cv0_top4_hits_of_256": na, "holdout_head_cv1_top4_hits_of_256": nb, "holdout_trial_ok": int(3 <= na <= 35 and 3 <= nb <= 35)}
def solve(mode, bwin, p):
    pw = (Dc(WIN) * p * (1 - Dc(WIN - 1) / Dc(2 ** 32)) if mode == "all" else p) * (1 - EPS)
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
    la = cp_lower(PARTA[0], PARTA[1], Dc("0.01"))
    p = Dc(2) ** -64 * Dc(FIB[0]) / Dc(2 ** 32) * Dc(FIB[1]) / Dc(2 ** 32) * Dc(2) ** -32 * Dc(FIB[2]) / Dc(2 ** 32) * la * Dc(2) ** -31
    out = {"b_win": bwin, "b_win_ok": int(bwin == EXPECT["b_win"]), "cp_lcb_partA": float(la), "p_hit_log2": float(-p.ln() / Dc(2).ln())}
    for mode in ("all", "one"):
        g, bt, t = solve(mode, bwin, p); e = EXPECT[mode]
        out[mode + "_credit_time_log2"] = float(t); out[mode + "_credit_ok"] = int(g == e["g_win"] and bt == e["b_total"] and t == e["time_log2"])
    out["filed_mode"] = 1 if FILED == "all" else 0; out["all_ok"] = int(out["b_win_ok"] and out["all_credit_ok"] and out["one_credit_ok"])
    return out
def main():
    req = json.loads(sys.stdin.read())
    tr = [{"trial": int(it["trial"]), "message_a_hex": None, "message_b_hex": None, "observations": trial0() if int(it["trial"]) == 0 else th(it["seed"])} for it in req["trials"]]
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": tr}, separators=(",", ":"), sort_keys=True))
if __name__ == "__main__": main()
