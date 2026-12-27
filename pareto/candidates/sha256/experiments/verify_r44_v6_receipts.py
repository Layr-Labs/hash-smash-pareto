"""Pure-Python stdlib replay of R44 v6 262,144-block (268.4M-outer) H8 Bernstein, H4 sum & .bss+stack memory (0 file reads)."""
import json, math, sys
DATA = {"h8_n_blk":262144,"h8_B":1024,"tot_trips":0,"cp99_trips":1.756717581163914e-05,"h4_j6":171.986477,"h4_f14_ex":0.582207,"h4_l7_cl":1.5188,"h4_rho_pen":1.0,"h4_charged":175.087484,"mem_banks":[[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[8192,32],[64,32],[64,32],[64,32],[1,4],[1,8],[1,8],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4]],"mem_text":99586,"mem_bss":269136,"mem_note":32,"mem_stk":8080,"mem_reg":512,"rows":{"quad_hi":{"B_cap":8192,"sum_c":626167097.0,"sum2_c":1499379051811.0,"W_win":666820000000000},"pair17_hi":{"B_cap":8192,"sum_c":688819655.0,"sum2_c":1817807400947.0,"W_win":733610000000000},"pair18_hi":{"B_cap":8192,"sum_c":986340105.0,"sum2_c":3722176863629.0,"W_win":1050400000000000},"ex1_hi":{"B_cap":16384,"sum_c":1286040040.0,"sum2_c":6338422193966.0,"W_win":1369700000000000},"eq17":{"B_cap":2048,"sum_c":16769330.0,"sum2_c":1602473722.0,"W_win":17974000000000}}}
N_WIN_BLK = (1 << 48) // int(DATA["h8_B"])
n = int(DATA["h8_n_blk"]); assert n == 262144
log_mp = math.log(2.0 * 5.0 / 0.01); min_exp = 1e99
for k, c in DATA["rows"].items():
    B = int(c["B_cap"]); W = int(c["W_win"])
    mu = float(c["sum_c"]) / n; var = (float(c["sum2_c"]) - n * mu * mu) / (n - 1)
    mu_u = mu + math.sqrt(2.0 * var * log_mp / n) + 7.0 * B * log_mp / (3.0 * (n - 1))
    t = W - N_WIN_BLK * mu_u; assert t > 0
    bexp = (t * t) / (2.0 * (N_WIN_BLK * B * mu_u + B * t / 3.0))
    if bexp < min_exp: min_exp = bexp
assert min_exp > 1e5
h4_sum = round(DATA["h4_j6"] + DATA["h4_f14_ex"] + DATA["h4_l7_cl"] + DATA["h4_rho_pen"], 6)
assert abs(h4_sum - DATA["h4_charged"]) < 1e-6
mem_bss_r = sum(c * eb for c, eb in DATA["mem_banks"])
mem_ok = int(mem_bss_r <= int(DATA["mem_bss"]) and (int(DATA["mem_text"]) + mem_bss_r + int(DATA["mem_note"]) + int(DATA["mem_stk"]) + int(DATA["mem_reg"])) <= 1048576)
assert mem_ok == 1
ok = int(min_exp > 1e5 and abs(h4_sum - DATA["h4_charged"]) < 1e-6 and mem_ok == 1)
trials = json.load(sys.stdin).get("trials", [])
json.dump({"schema_version": 1, "trials": [{"trial": int(t["trial"]), "message_a_hex": None, "message_b_hex": None,
    "observations": {"h8_receipts_ok": ok, "h8_n_blocks": n, "h8_min_bern_exp": round(min_exp, 1), "h4_charged_b": h4_sum, "mem_bss_recomp_b": mem_bss_r, "mem_peak_le_1m": mem_ok}} for t in trials]}, sys.stdout, separators=(",", ":"))
sys.stdout.write("\n")
