"""R40 S8-float door-1 ledger and yield verifier: recomputes B_win from the embedded site matrix (Table 8.1A), the Clopper-Pearson stage bounds, p_hit, G_WIN, B_total and time_log2 in exact Decimal."""
import json, sys
from decimal import Decimal as Dc, ROUND_CEILING, getcontext
import math
from decimal import Decimal, ROUND_FLOOR, getcontext
getcontext().prec = 80
def _lg(n): return math.lgamma(n + 1)
def _tail(k, n, p):
    if k / n < 1e-3:
        lam = n * p; vals = [-lam + i * math.log(lam) - _lg(i) for i in range(k, k + int(40 * math.sqrt(k + 1)) + 400)]
    else:
        lp, lq = math.log(p), math.log1p(-p); hi = min(n, k + int(40 * math.sqrt(k + 1)) + 400)
        vals = [_lg(n) - _lg(i) - _lg(n - i) + i * lp + (n - i) * lq for i in range(k, hi + 1)]
    mx = max(vals); return math.exp(mx) * sum(math.exp(v - mx) for v in vals)
def cp_lower(k, n, alpha):
    lo, hi = 0.0, k / n
    for _ in range(90):
        mid = (lo + hi) / 2
        if _tail(k, n, mid) < alpha: lo = mid
        else: hi = mid
    x = Decimal((lo + hi) / 2); e = x.adjusted(); return x.quantize(Decimal(1).scaleb(e - 11), rounding=ROUND_FLOOR)   # floor to 12 significant digits
getcontext().prec = 80
D, N_TGT, WIN, EXIT_G = 60998, 69058, 65536, 4546
W = {"int32_add": 154, "int32_subtract": 154, "int32_xor": 32, "int32_and": 32, "int32_or": 32, "int32_not_equal": 63, "int32_ucompare": 125, "int32_equal": 63, "int64_add": 314, "int64_ucompare": 253, "int64_not_equal": 127, "int1_select": 3}
ROWS = [[1,1,96,{}],[1,0,1664,{"int32_add":144,"int32_xor":188,"int32_and":32}],[1,2,256,{"int64_add":4,"int64_ucompare":3,"int64_not_equal":3,"int1_select":3}],[65536,1,32,{"int32_add":210,"int32_xor":245,"int32_and":48,"int32_ucompare":1}],[65536,1,0,{"int32_add":1,"int32_subtract":1,"int32_xor":2,"int32_and":2,"int32_not_equal":1}],[1280,1,32,{"int32_ucompare":1,"int32_add":1}],[1280,1,0,{"int32_add":3,"int32_subtract":2,"int32_xor":6,"int32_and":3,"int32_not_equal":1,"int32_ucompare":1}],[96,1,32,{"int32_ucompare":1,"int32_add":1}],[96,1,0,{"int32_add":2,"int32_subtract":3,"int32_xor":4,"int32_not_equal":1,"int32_ucompare":1}],[4,1,32,{"int32_ucompare":1,"int32_add":1}],[4,1,2048,{"int32_subtract":38,"int32_add":16,"int32_xor":67,"int32_and":15,"int64_not_equal":4}],[12,0,0,{"int32_add":360,"int32_xor":456,"int32_and":80}]]
FR = [["compress40_reg", 3, 768, 256, 12], ["store_u256_be", 8, 320, 0, 8], ["store_u32_be", 8, 96, 0, 64]]
ST = {"fibers": [33816584, 1421568], "g16_bits": 32, "pres": [237791, 1099511627760], "partA": [9518, 20000000000], "partB": [37886, 20000000000], "partB_struct_bits": 12}
BC, GW, BT, CT = 2784929038, 273860236934665812728201607438856, 762681326192910930692638658074746883974132, "123.233657947054"
def trial0():
    prim = {}; dec = wb = 0
    for mult, d, b, ops in ROWS:
        dec += mult * d; wb += mult * b
        for k, v in ops.items(): prim[k] = prim.get(k, 0) + mult * v
    gp = sum(W[k] * v for k, v in prim.items()); fr = sum(nc * (3 * (kf - 1) * wa + (kf - 1) * wr + 3 * kf) for _, kf, wa, wr, nc in FR)
    bwin = gp + 3 * dec + 3 * wb + fr
    a = 0.01 / 3; lp, la, lb = cp_lower(*ST["pres"], a), cp_lower(*ST["partA"], a), cp_lower(*ST["partB"], a)
    p = Dc(ST["fibers"][0]) / Dc(2 ** 32) * Dc(ST["fibers"][1]) / Dc(2 ** 32) * Dc(2) ** -Dc(ST["g16_bits"]) * lp * la * lb * Dc(2) ** -Dc(ST["partB_struct_bits"])
    pw = 1 - (1 - p) ** WIN; g = int((-Dc("0.61").ln() / pw).to_integral_value(rounding=ROUND_CEILING)); assert Dc(g) * pw >= -Dc("0.61").ln()
    bt = g * bwin + EXIT_G + N_TGT; t = ((Dc(bt) / Dc(D)).ln() / Dc(2).ln()).quantize(Dc("1e-12"), rounding=ROUND_CEILING)
    ok = int(bwin == BC and g == GW and bt == BT and str(t) == CT)
    return {"b_win": bwin, "b_win_ok": int(bwin == BC), "g_win_ok": int(g == GW), "b_total_ok": int(bt == BT), "time_log2_ok": int(str(t) == CT), "cp_lcb_x1e12_pre": float(lp), "cp_lcb_x1e12_a": float(la), "cp_lcb_x1e12_b": float(lb), "all_ok": ok}
def main():
    req = json.loads(sys.stdin.read())
    tr = [{"trial": int(it["trial"]), "message_a_hex": None, "message_b_hex": None, "observations": trial0() if int(it["trial"]) == 0 else {"null_trial": 1}} for it in req["trials"]]
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": tr}, separators=(",", ":"), sort_keys=True))
if __name__ == "__main__": main()
