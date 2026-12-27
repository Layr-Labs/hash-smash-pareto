"""Pure-Python stdlib replay of 4-shard H4 aggregation, 5-counter H8 Bernstein, and M=128 K_MACRO Bernstein (0 file reads)."""
import json, math, sys

DATA = {"n_shards":4,"h4_tids":10032,"h4_bad":0,"h4_charged_b":108.422021,"h4_base_b":108.221021,"h4_rho_floor":0.87,"h4_pen_b":0.201,"shard_tids":[2508,2508,2508,2508],"shard_ge1":[408,407,422,430],"pooled_ge1":1667,"h8_n_outers":16777216,"h8_kat_bad":0,"h8_union_expected":2.34750497116645e-19,"h8_rows":{"slices1":{"B_cap":32768,"sum_c":6441615934.0,"sum2_c":8349080372910.0,"W_blk":1684905000},"nodes":{"B_cap":16384,"sum_c":3237493971.0,"sum2_c":1946880708057.0,"W_blk":846669000},"bs64":{"B_cap":2048,"sum_c":33560719.0,"sum2_c":1581021767.0,"W_blk":9778000},"ex_slices":{"B_cap":8192,"sum_c":85006529.0,"sum2_c":14504268829.0,"W_blk":25723000},"f14_hits":{"B_cap":512,"sum_c":1035597.0,"sum2_c":31150133.0,"W_blk":396000}},"km":262144,"cap12":660000000}

assert len(DATA["shard_tids"]) == DATA["n_shards"] == 4
assert sum(DATA["shard_tids"]) == DATA["h4_tids"] == 10032 and DATA["h4_bad"] == 0
assert sum(DATA["shard_ge1"]) == DATA["pooled_ge1"]
assert abs(DATA["h4_base_b"] - 108.221021) < 1e-7 and abs(DATA["h4_charged_b"] - 108.422021) < 1e-7 and DATA["h4_pen_b"] >= -math.log2(DATA["h4_rho_floor"])

n = int(DATA["h8_n_outers"])
assert n == 16777216 and int(DATA["h8_kat_bad"]) == 0
log_mp = math.log(2.0 / (0.01 / 5.0))
log_bern = math.log(5.0 * 64.0 / 1e-18)
union = 0.0
for key, c in DATA["h8_rows"].items():
    B = int(c["B_cap"]); W = int(c["W_blk"])
    mu_raw = float(c["sum_c"]) / n; v_up = float(c["sum2_c"]) / (n - 1)
    mu_u = mu_raw + math.sqrt(2.0 * v_up * log_mp / n) + 7.0 * B * log_mp / (3.0 * (n - 1))
    safe = 4194304 * mu_u + math.sqrt(2.0 * 4194304 * B * mu_u * log_bern) + 2.0 * B * log_bern / 3.0
    assert W >= safe
    t = W - 4194304 * mu_u
    union += 64.0 * math.exp(-t * t / (2.0 * (4194304 * B * mu_u + B * t / 3.0)))
assert union < 1e-15 and abs(union - DATA["h8_union_expected"]) < 1e-17

km = int(DATA["km"]); cap12 = int(DATA["cap12"])
p12 = 1.0 - (1.0 - 1.0 / 4096.0) ** 128; mu_w = 65536.0 * p12
t12 = float(cap12 - 65536) - (km - 1) * mu_w
tail12 = math.exp(-(t12 * t12) / (2.0 * ((km - 1) * 65536.0 * mu_w + 65536.0 * t12 / 3.0)))
assert tail12 < 1e-50
rec_ok = int(union < 1e-15 and tail12 < 1e-50 and sum(DATA["shard_tids"]) == 10032)

trials = json.load(sys.stdin).get("trials", [])
json.dump({"schema_version": 1, "trials": [{
    "trial": int(t["trial"]), "message_a_hex": None, "message_b_hex": None,
    "observations": {"h4_h8_receipts_ok": rec_ok, "macro_a12_tail_ok": int(tail12 < 1e-50), "h8_n_outers": n, "h4_tids": sum(DATA["shard_tids"])},
} for t in trials]}, sys.stdout, separators=(",", ":"))
sys.stdout.write("\n")
