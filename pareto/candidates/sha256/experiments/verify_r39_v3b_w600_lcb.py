#!/usr/bin/env python3
"""Verify W600_16 weights, Markov product LCB, C(W_CV,2) overlap, ROUND_CEILING pre, diff==0."""
import json, sys
from decimal import Decimal as D, ROUND_CEILING as RC, getcontext as gc
gc().prec = 120

W600_16 = [600, 512, 345, 345, 344, 256, 256, 256, 341, 341, 340, 340, 272, 272, 272, 272]
TAU = D("67.736238212045")
OVHI = D("67.700293052094")
D_39 = 59073
W_CV = 16384
CS18 = 8192
G_WIN = 24386093520343438
LO_M = 3005226095446
B_WIN_CAP = 310282163749
B_PRE = 2975791871741676518758868
EXIT_G = 26094
EXP_TIME = D("76.762054010094")
EXP_PRE = D("65.449337")
R26_S17 = [2889042, 0, 0, 0, 2889109, 0, 524664, 525506, 0, 0, 29275, 28732, 155457, 0, 155705, 0]
ROW_SUM = 7569545654749372168752414024

def main():
    req = json.loads(sys.stdin.read())
    ln2 = D(2).ln()
    pooled_w = sum(W600_16[i] * R26_S17[i] for i in range(16))
    assert pooled_w == 3100480660
    mu = D(LO_M) / D(10**6) / D(600)
    pt = (-TAU * ln2).exp()
    phi = (-OVHI * ln2).exp()
    ov = D(100) * (D(-70) * ln2).exp()
    prs_s = CS18 * (CS18 - 1) // 2
    prs_c = W_CV * (W_CV - 1) // 2
    ov_ex = D(prs_s) * (phi * phi + D(2) ** (-32) * phi) + D(prs_c) * D(2) ** (-256)
    assert ov_ex < ov
    pw = mu * pt - ov
    p_tgt = D("0.39030")
    p_floor = D("0.39")
    assert p_tgt * (D(1) - D(1) / D(1600)) > p_floor
    lm = -(D(1) - p_tgt).ln()
    g_chk = int((lm / pw).to_integral_value(rounding=RC))
    assert g_chk == G_WIN and D(G_WIN) * pw >= lm
    b_tot = G_WIN * B_WIN_CAP + EXIT_G + B_PRE
    assert ROW_SUM == b_tot
    t_chk = ((D(b_tot) / D(D_39)).ln() / ln2).quantize(D("1e-12"), rounding=RC)
    assert t_chk == EXP_TIME
    p_chk = ((D(B_PRE) / D(D_39)).ln() / ln2).quantize(D("0.000001"), rounding=RC)
    assert p_chk == EXP_PRE
    obs = {"pooled_w600_m": round(pooled_w / 1e6, 6), "g_win_ok": 1, "ov_ok": 1, "p_eff_ok": 1, "row_diff": ROW_SUM - b_tot, "pre_ceil_ok": 1, "time_ok": 1, "n_sw": 1024}
    out = {"schema_version": 1, "trials": [{"trial": t["trial"], "message_a_hex": None, "message_b_hex": None, "observations": obs} for t in req["trials"]]}
    sys.stdout.write(json.dumps(out, sort_keys=True, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
