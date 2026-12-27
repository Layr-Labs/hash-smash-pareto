"""Check the four unpinned-W15 H4 receipts against the pooled charged row."""
from __future__ import annotations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
proof = (ROOT / "proof.md").read_text("utf-8")
data = json.loads(proof.split("<!-- R41V5_RECEIPTS_START -->",1)[1].split("<!-- R41V5_RECEIPTS_END -->",1)[0])
pooled = data["h4_pooled"]
shards = data["h4_shards"]
assert [s["shard"] for s in shards] == list(range(4))
assert pooled["n_shards"] == 4
for group, fields in {
    "partC_unpinned_w15_cohortB": ["n_tids", "outer_scanned", "bad", "binary_ge1", "cap8_pairs", "b16_s1", "b16_s2"],
    "partC_axisB_f7": ["n_tids", "r8_states", "roots_scanned", "bad"],
}.items():
    for field in fields:
        if field in pooled[group] and field in shards[0][group]:
            assert pooled[group][field] == sum(s[group][field] for s in shards), (group, field)
h = pooled["H4_v5_summary"]
assert pooled["partC_unpinned_w15_cohortB"]["n_tids"] == 10032
assert pooled["partC_unpinned_w15_cohortB"]["bad"] == 0
assert abs(h["H4_v5_per_S17_outer_charged_b"] - 108.221021) < 1e-7
assert abs(h["H4_v5_equivalent_per_Br1_leaf_b"] - (h["H4_v5_per_S17_outer_charged_b"] + 15)) < 1e-7
trials = json.load(sys.stdin).get("trials", [])
json.dump({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":{"h4_receipt_arithmetic_pass":1,"genuine_unpinned_tids":10032}} for t in trials]},sys.stdout,separators=(",",":"))
sys.stdout.write("\n")
