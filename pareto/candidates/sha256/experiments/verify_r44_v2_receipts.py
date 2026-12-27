"""Pure-Python stdlib replay of R44 v2 16,777,216-outer H8 Bernstein & H4 full +1.00b reserve arithmetic (0 file reads)."""
import json, math, sys

DATA = {"h8_n":16777216,"h8_kat_bad":0,"tot_trips":12,"cp99_trips":1.360228141137456e-06,"h4_j6":171.986477,"h4_f14_ex":0.582207,"h4_l7_cl":1.5188,"h4_rho_pen":1.0,"h4_charged":175.087484,"rows":{"slices1":{"B_cap":32768,"sum_c":6440686176.0,"sum2_c":8343790945016.0,"W_win":108650000000000000},"nodes":{"B_cap":16384,"sum_c":3237260825.0,"sum2_c":1946385216001.0,"W_win":54606000000000000},"bs64":{"B_cap":2048,"sum_c":33528671.0,"sum2_c":1590373211.0,"W_win":567770000000000},"ex_slices":{"B_cap":8192,"sum_c":84967933.0,"sum2_c":14693648949.0,"W_win":1441000000000000},"eq17_hits":{"B_cap":512,"sum_c":1047973.0,"sum2_c":32291009.0,"W_win":18147000000000}}}
WIN = 1 << 48
n = int(DATA["h8_n"])
assert n == 16777216 and int(DATA["h8_kat_bad"]) == 0
log_mp = math.log(2.0 * 5.0 / 0.01)
min_exp = 1e99
for k, c in DATA["rows"].items():
    B = int(c["B_cap"]); W = int(c["W_win"])
    mu = float(c["sum_c"]) / n; var = (float(c["sum2_c"]) - n * mu * mu) / (n - 1)
    mu_u = mu + math.sqrt(2.0 * var * log_mp / n) + 7.0 * B * log_mp / (3.0 * (n - 1))
    t = W - WIN * mu_u
    assert t > 0
    bexp = (t * t) / (2.0 * (WIN * B * mu_u + B * t / 3.0))
    if bexp < min_exp: min_exp = bexp
assert min_exp > 1e5
h4_sum = round(DATA["h4_j6"] + DATA["h4_f14_ex"] + DATA["h4_l7_cl"] + DATA["h4_rho_pen"], 6)
assert abs(h4_sum - DATA["h4_charged"]) < 1e-6
ok = int(min_exp > 1e5 and abs(h4_sum - DATA["h4_charged"]) < 1e-6)
trials = json.load(sys.stdin).get("trials", [])
json.dump({"schema_version": 1, "trials": [{
    "trial": int(t["trial"]), "message_a_hex": None, "message_b_hex": None,
    "observations": {"h8_receipts_ok": ok, "h8_n_outers": n, "h8_min_bern_exp": round(min_exp, 1), "h4_charged_b": h4_sum},
} for t in trials]}, sys.stdout, separators=(",", ":"))
sys.stdout.write("\n")
