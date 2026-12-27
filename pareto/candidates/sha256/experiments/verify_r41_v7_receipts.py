"""Pure-Python stdlib replay of R41 v7 262,144-block (268.4M-outer) BitSlice-Unified v4 H8, H4 paid floor, M=256 A16/A40 caps, and static memory envelope."""
import json, math, sys
DATA = {"h8_n_blk":262144,"h8_B":1024,"h8_kat_bad":0,"tot_trips":0,"cp99_trips":1.756717581163914e-05,"h4_base":108.221021,"h4_floor":0.201,"h4_paid":108.422021,"k_macro":262144,"cap_a16":120000000,"cap_a40":131072,"mem_banks":[[1,4],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[256,32],[1,4],[8192,32],[16,32],[64,32],[64,32],[64,32],[32,32],[32,32],[32,32],[32,32],[32,32],[32,32],[32,32],[32,32],[1024,32],[1024,32],[64,32],[64,32],[64,32],[16,32],[16,32],[16,32],[16,32],[16,32],[128,32],[128,32],[64,32],[64,32],[64,32],[1,4],[1,4],[1,4],[1,4],[1,4],[1,8],[1,8],[1,8],[1,8],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4],[1,4]],"mem_text":349443,"mem_bss":563696,"mem_note":32,"mem_stk":7200,"mem_reg":1024,"rows":{"quad_hi":{"B_cap":8192,"sum_c":626167625.0,"sum2_c":1499379012371.0,"W_win":651030000},"pair14_hi":{"B_cap":8192,"sum_c":688798149.0,"sum2_c":1817689602233.0,"W_win":715110000},"pair15_hi":{"B_cap":8192,"sum_c":986261847.0,"sum2_c":3721562592807.0,"W_win":1021400000},"ex1_hi":{"B_cap":16384,"sum_c":1285971478.0,"sum2_c":6337665775136.0,"W_win":1336700000},"eq14":{"B_cap":2048,"sum_c":16742289.0,"sum2_c":1591027867.0,"W_win":18740000}}}
N_WIN_BLK = (1 << 28) // int(DATA["h8_B"])
n = int(DATA["h8_n_blk"]); assert n == 262144 and int(DATA["h8_kat_bad"]) == 0
log_mp = math.log(2.0 * 5.0 / 0.01); min_exp = 1e99
for k, c in DATA["rows"].items():
    B = int(c["B_cap"]); W = int(c["W_win"])
    mu = float(c["sum_c"]) / n; var = (float(c["sum2_c"]) - n * mu * mu) / (n - 1)
    mu_u = mu + math.sqrt(2.0 * var * log_mp / n) + 7.0 * B * log_mp / (3.0 * (n - 1))
    t = W - N_WIN_BLK * mu_u; assert t > 0
    bexp = (t * t) / (2.0 * (N_WIN_BLK * B * mu_u + B * t / 3.0))
    if bexp < min_exp: min_exp = bexp
assert min_exp > 45.0
h4_sum = round(DATA["h4_base"] + DATA["h4_floor"], 6)
assert abs(h4_sum - DATA["h4_paid"]) < 1e-6
km = int(DATA["k_macro"]); ca16 = int(DATA["cap_a16"]); ca40 = int(DATA["cap_a40"])
p16 = 1.0 - (1.0 - 1.0 / 65536.0) ** 256; mw = 65536.0 * p16; t2 = float(ca16 - 65536) - (km - 1) * mw
ex2 = (t2 * t2) / (2.0 * ((km - 1) * 65536.0 * mw + 65536.0 * t2 / 3.0))
p32 = 1.0 - (1.0 - 1.0 / (2.0 ** 32)) ** 256; m32 = 65536.0 * p32
cheb40 = (km * (m32 + m32 * m32)) / ((float(ca40) - km * m32) ** 2)
assert ex2 > 100.0 and cheb40 < 2e-7
mem_bss_r = sum(c * eb for c, eb in DATA["mem_banks"])
mem_ok = int(mem_bss_r <= int(DATA["mem_bss"]) and (int(DATA["mem_text"]) + mem_bss_r + int(DATA["mem_note"]) + int(DATA["mem_stk"]) + int(DATA["mem_reg"])) <= 1048576)
assert mem_ok == 1
ok = int(min_exp > 45.0 and ex2 > 100.0 and cheb40 < 2e-7 and abs(h4_sum - DATA["h4_paid"]) < 1e-6 and mem_ok == 1)
trials = json.load(sys.stdin).get("trials", [])
json.dump({"schema_version": 1, "trials": [{"trial": int(t["trial"]), "message_a_hex": None, "message_b_hex": None,
    "observations": {"h8_receipts_ok": ok, "h8_n_blocks": n, "h8_min_bern_exp": round(min_exp, 1), "a16_bern_exp": round(ex2, 1), "a40_cheb_e7": round(cheb40 * 1e7, 3), "h4_paid_b": h4_sum, "mem_bss_recomp_b": mem_bss_r, "mem_peak_le_1m": mem_ok}} for t in trials]}, sys.stdout, separators=(",", ":"))
sys.stdout.write("\n")
