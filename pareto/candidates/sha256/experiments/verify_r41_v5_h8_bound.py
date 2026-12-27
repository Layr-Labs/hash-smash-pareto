"""Replay the rigorous capped H8 sample-moment and 64-block Bernstein calculation."""
from __future__ import annotations
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
proof = (ROOT / "proof.md").read_text("utf-8")
data = json.loads(proof.split("<!-- R41V5_RECEIPTS_START -->",1)[1].split("<!-- R41V5_RECEIPTS_END -->",1)[0])
raw = data["h8_census"]
opt = data["optimization"]
cfg = data["config"]
n = int(raw["N_H8"])
assert n == 16777216
log_mp = math.log(2 / (0.01 / 6))
log_bern = math.log(6 * 64 / 1e-18)
union = 0.0
for key, d in opt["h8_budgets"].items():
    x = raw[key]
    B = int(x["bp"])
    mu_raw = x["sum"] / n
    v_upper = x["sum2"] / (n - 1)
    mu_upper = mu_raw + math.sqrt(2 * v_upper * log_mp / n) + 7 * B * log_mp / (3 * (n - 1))
    W = int(d["W_blk"])
    safe = 4194304 * mu_upper + math.sqrt(2 * 4194304 * B * mu_upper * log_bern) + 2 * B * log_bern / 3
    assert W >= safe and cfg[d["macro"]] == W
    t = W - 4194304 * mu_upper
    p = math.exp(-t * t / (2 * (4194304 * B * mu_upper + B * t / 3)))
    union += 64 * p
assert union < 1e-15
assert abs(union - opt["h8_union_bernstein_eb99"]) < 1e-17
trials = json.load(sys.stdin).get("trials", [])
json.dump({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":{"h8_capped_bound_pass":1,"sample_n":n,"union_lt_1e_15":int(union<1e-15)}} for t in trials]},sys.stdout,separators=(",",":"))
sys.stdout.write("\n")
