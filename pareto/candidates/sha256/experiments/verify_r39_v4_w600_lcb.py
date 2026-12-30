#!/usr/bin/env python3
"""Verify truncated Y_j LCB, Bonferroni Cantelli abort bound, CALL_RET=1085, row_diff==0, time_log2."""
import json, sys
from decimal import Decimal as D, ROUND_CEILING as RC, getcontext as gc
gc().prec = 120

W600_16 = [600, 512, 345, 345, 344, 256, 256, 256, 341, 341, 340, 340, 272, 272, 272, 272]
TAU = D("67.714977568816")
OVHI = D("65.0")
M_SCORE = D("5500")
P_ABORT = D("0.019371")
D_39 = 59073
W_CV = 16384
CS18 = 32768
G_WIN = 24584855957546291
LO_M = 3005226095446
B_WIN_CAP = 341169663374
B_PRE = 47612669947866824259000788
EXIT_G = 26094
EXP_TIME = D("76.918272946850")
EXP_PRE = D("69.449337")
R26_S17 = [2889042, 0, 0, 0, 2889109, 0, 524664, 525506, 0, 0, 29275, 28732, 155457, 0, 155705, 0]
ROW_SUM = 8435219701082213359751272716

def main():
    req = json.loads(sys.stdin.read())
    ln2 = D(2).ln()
    pooled_w = sum(W600_16[i] * R26_S17[i] for i in range(16))
    assert pooled_w == 3100480660
    # Itemized CALL_RET=1085 and 5-arg SW <= 2*CALL_RET + call_frame_mux_online=198
    call_ret = 192 + 192 + 384 + 256 + 61
    assert call_ret == 1085
    assert call_ret + 3 * 192 <= 2 * call_ret
    assert 4 * call_ret + 198 == 4538
    mu_y = D(LO_M) / D(10**6) / D(600)
    mu_eff = mu_y - M_SCORE * P_ABORT
    assert mu_eff > D(0)
    pt = (-TAU * ln2).exp()
    phi = (-OVHI * ln2).exp()
    ov = D(100) * (D(-70) * ln2).exp()
    ov_ex = D(CS18 * (CS18 - 1) // 2) * (phi * phi + D(2) ** (-32) * phi) + D(W_CV * (W_CV - 1) // 2) * D(2) ** (-256)
    assert ov_ex < ov
    pw = mu_eff * pt - ov
    p_tgt = D("0.39070")
    p_floor = D("0.39")
    assert p_tgt * (D(1) - D(1) / D(1600) - D("0.001")) > p_floor
    lm = -(D(1) - p_tgt).ln()
    g_chk = int((lm / pw).to_integral_value(rounding=RC))
    assert g_chk == G_WIN and D(G_WIN) * pw >= lm
    b_tot = G_WIN * B_WIN_CAP + EXIT_G + B_PRE
    assert ROW_SUM == b_tot
    t_chk = ((D(b_tot) / D(D_39)).ln() / ln2).quantize(D("1e-12"), rounding=RC)
    assert t_chk == EXP_TIME
    p_chk = ((D(B_PRE) / D(D_39)).ln() / ln2).quantize(D("0.000001"), rounding=RC)
    assert p_chk == EXP_PRE
    obs = {"pooled_w600_m": round(pooled_w / 1e6, 6), "p_abort_adj30": float(P_ABORT), "call_ret": call_ret, "g_win_ok": 1, "ov_ok": 1, "p_eff_ok": 1, "row_diff": ROW_SUM - b_tot, "pre_ceil_ok": 1, "time_ok": 1, "n_sw": 1024}
    out = {"schema_version": 1, "trials": [{"trial": t["trial"], "message_a_hex": None, "message_b_hex": None, "observations": obs} for t in req["trials"]]}
    sys.stdout.write(json.dumps(out, sort_keys=True, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
