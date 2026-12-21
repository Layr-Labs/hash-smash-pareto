"""R40 S8-float door-1 ledger and yield verifier: recomputes B_win from the embedded site matrix (Table 8.1A), the Clopper-Pearson stage bounds, p_hit, G_WIN, B_total and time_log2 in exact Decimal."""
import json, sys
from decimal import Decimal as Dc, ROUND_CEILING, getcontext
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
ROWS = [[1,1,96,{}],[1,0,1664,{"int32_add":144,"int32_xor":188,"int32_and":32}],[1,2,256,{"int64_add":4,"int64_ucompare":3,"int64_not_equal":3,"int1_select":3}],[65536,1,32,{"int32_add":210,"int32_xor":245,"int32_and":48,"int32_ucompare":1}],[65536,1,0,{"int32_add":1,"int32_subtract":1,"int32_xor":2,"int32_and":2,"int32_not_equal":1}],[65536,1,32,{"int32_ucompare":1,"int32_add":1}],[65536,1,0,{"int32_add":3,"int32_subtract":2,"int32_xor":6,"int32_and":3,"int32_not_equal":1,"int32_ucompare":1}],[65536,1,32,{"int32_ucompare":1,"int32_add":1}],[65536,1,0,{"int32_add":2,"int32_subtract":3,"int32_xor":4,"int32_not_equal":1,"int32_ucompare":1}],[65536,1,32,{"int32_ucompare":1,"int32_add":1}],[65536,1,2048,{"int32_subtract":38,"int32_add":16,"int32_xor":67,"int32_and":15,"int64_not_equal":4}],[196608,0,0,{"int32_add":360,"int32_xor":456,"int32_and":80}]]
FR = [["compress40_reg", 3, 768, 256, 12], ["store_u256_be", 8, 320, 0, 8], ["store_u32_be", 8, 96, 0, 64]]
ST = {"fibers": [33816584, 1421568], "g16_bits": 32, "pres": [237791, 1099511627760], "partA": [9518, 20000000000], "partB": [37886, 20000000000], "partB_r25": [605600, 605600], "partB_struct_bits": 12, "floor_bits": {"pres": 49.142019, "partA": 36, "partB": 34}, "floor_pres_rat": [1900544, 1180591620717411303424]}
BC, GW, BT, CT = 18434577498, 2479190015521212100791363001382656630464512152912739561, 99942771690444048016146885810930840365066677765627704643494464205047521, "219.959594550709"
EPS, B_PRE = Dc("0"), 99942725987623574622539550877162462326601870344030683010770595459975539
PCORE = Dc("0.99"); TGT = Dc("0.39") / PCORE; PWH = 1
KC = {'T1_3': 4128563996, 'E6L': 3704174264, 'E6R': 4102141688, 'E5L': 1550411900, 'E5R': 1550416254, 'DCH6': 3757576256, 'A1': 1808378032, 'A1X2': 22551717, 'A3S0A2': 574069918, 'DCH5': 4294967038}
M32 = 0xFFFFFFFF
def _ch(e, f, g): return ((e & f) ^ (~e & g)) & M32
def th(sd):
    import hashlib
    raw = hashlib.shake_256(bytes.fromhex(sd)).digest(8 * 8192); n1 = n12 = 0
    for i in range(8192):
        cv_a = int.from_bytes(raw[8 * i:8 * i + 4], "little"); st_b = int.from_bytes(raw[8 * i + 4:8 * i + 8], "little")
        e4 = (cv_a + KC["T1_3"]) & M32
        if ((_ch(KC["E6R"], KC["E5R"], e4) - _ch(KC["E6L"], KC["E5L"], e4)) & M32) != KC["DCH6"]: continue
        n1 += 1
        e3 = ((0xbb67ae85 + st_b) + KC["A3S0A2"] - (KC["A1"] ^ (KC["A1X2"] & (KC["A1"] ^ cv_a)))) & M32
        if ((_ch(KC["E5R"], e4, e3) - _ch(KC["E5L"], e4, e3)) & M32) == KC["DCH5"]: n12 += 1
    return {"holdout_gate1_hits_of_8192": n1, "holdout_gate12_hits": n12, "holdout_trial_ok": int(40 <= n1 <= 260 and n12 <= n1)}
def trial0():
    prim = {}; dec = wb = 0
    for mult, d, b, ops in ROWS:
        dec += mult * d; wb += mult * b
        for k, v in ops.items(): prim[k] = prim.get(k, 0) + mult * v
    gp = sum(W[k] * v for k, v in prim.items()); fr = sum(nc * (3 * (kf - 1) * wa + (kf - 1) * wr + 3 * kf) for _, kf, wa, wr, nc in FR)
    bwin = gp + 3 * dec + 3 * wb + fr
    FB = ST.get("floor_bits"); a = Dc("0.01") if FB else Dc("0.01") / 4
    lp, la, lb, lr = cp_lower(*ST["pres"], a), cp_lower(*ST["partA"], a), cp_lower(*ST["partB"], a), cp_lower(*ST["partB_r25"], a)
    if FB: lp, la, lb = [Dc(2) ** -Dc(FB[k]) for k in ("pres", "partA", "partB")]
    if ST.get("floor_pres_rat"): lp = Dc(ST["floor_pres_rat"][0]) / Dc(ST["floor_pres_rat"][1])
    p = Dc(ST["fibers"][0]) / Dc(2 ** 32) * Dc(ST["fibers"][1]) / Dc(2 ** 32) * Dc(2) ** -Dc(ST["g16_bits"]) * lp * la * lb * lr * Dc(2) ** -Dc(ST["partB_struct_bits"])
    pw = (p if PWH else (1 - (1 - p) ** WIN)) * (1 - EPS); g = int((-(1 - TGT).ln() / pw).to_integral_value(rounding=ROUND_CEILING)); assert Dc(g) * pw >= -(1 - TGT).ln()
    bt = g * bwin + EXIT_G + N_TGT + B_PRE; t =((Dc(bt) / Dc(D)).ln() / Dc(2).ln()).quantize(Dc("1e-12"), rounding=ROUND_CEILING)
    ok = int(bwin == BC and g == GW and bt == BT and str(t) == CT)
    return {"b_win": bwin, "b_win_ok": int(bwin == BC), "g_win_ok": int(g == GW), "b_total_ok": int(bt == BT), "time_log2_ok": int(str(t) == CT), "cp_lcb_x1e12_pre": float(lp), "cp_lcb_x1e12_a": float(la), "cp_lcb_x1e12_b": float(lb), "cp_lcb_r25": float(lr), "gwin_exponent": float(-(1 - TGT).ln()), "all_ok": ok}
def main():
    req = json.loads(sys.stdin.read())
    tr = [{"trial": int(it["trial"]), "message_a_hex": None, "message_b_hex": None, "observations": trial0() if int(it["trial"]) == 0 else th(it["seed"])} for it in req["trials"]]
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": tr}, separators=(",", ":"), sort_keys=True))
if __name__ == "__main__": main()
