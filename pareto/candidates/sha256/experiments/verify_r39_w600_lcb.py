#!/usr/bin/env python3
"""Verify W600_16 weights, fixed_one_lcb arithmetic, overlap bound, and ledger sum."""
import json, sys
from decimal import Decimal as D, ROUND_CEILING as RC, getcontext as gc
gc().prec = 120

W600_16 = [600, 512, 345, 345, 344, 256, 256, 256, 341, 341, 340, 340, 272, 272, 272, 272]
TAU = D("67.736238212045")
OVHI = D("67.700293052094")
D_39 = 59073
CS18 = 1280
G_WIN = 199674639350722364
LO_M = 377630171898
B_WIN_CAP = 58146749701
B_PRE = 5951528391992132835369210
EXIT_G = 26094
EXP_TIME = D("77.379936298316")
R26_S17 = [724714, 0, 0, 0, 726820, 0, 131056, 131232, 0, 0, 7115, 7086, 38460, 0, 38818, 0]

def main():
    req = json.loads(sys.stdin.read())
    ln2 = D(2).ln()
    pooled_w = sum(W600_16[i] * R26_S17[i] for i in range(16))
    assert pooled_w == 777848164
    mu = D(LO_M) / D(10**6) / D(600)
    pt = (-TAU * ln2).exp()
    phi = (-OVHI * ln2).exp()
    ov = D(100) * (D(-70) * ln2).exp()
    prs = CS18 * (CS18 - 1) // 2
    ov_ex = D(prs) * (phi * phi + D(2) ** (-32) * phi) + D(4831789056) * D(2) ** (-256)
    assert ov_ex < ov
    pw = mu * pt - ov
    lm = -D("0.61").ln()
    g_chk = int((lm / pw).to_integral_value(rounding=RC))
    assert g_chk == G_WIN and D(G_WIN) * pw >= lm
    b_tot = G_WIN * B_WIN_CAP + EXIT_G + B_PRE
    t_chk = ((D(b_tot) / D(D_39)).ln() / ln2).quantize(D("1e-12"), rounding=RC)
    assert t_chk == EXP_TIME
    obs = {"pooled_w600": pooled_w, "g_win_ok": True, "ov_ok": True, "time_ok": True, "cs18": CS18, "n_sw": 2048}
    out = {"schema_version": 1, "trials": [{"trial": t["trial"], "message_a_hex": None, "message_b_hex": None, "observations": obs} for t in req["trials"]]}
    sys.stdout.write(json.dumps(out, sort_keys=True, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
