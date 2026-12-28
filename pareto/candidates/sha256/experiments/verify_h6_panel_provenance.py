import json, math

# Verify H6 288-core 2q-SG panel transfer via exact MVT concavity bound (c = MAC_NEW/MAC_F88 = 3/5)!
M_F88 = 36864; MAC_F88 = 204447659775650
M_NEW = 61440; MAC_NEW = 122668595865390
K_MAC = 1 << 45; WIN_P2 = 65536
BASE_HIT = (8192 * 202752 * 0.125) / (1 << 128)
fac_f88 = MAC_F88 * K_MAC * WIN_P2 * BASE_HIT
fac_new = MAC_NEW * K_MAC * WIN_P2 * BASE_HIT
c = MAC_NEW / MAC_F88
q_lcb_f88 = 1.551271871732e-05  # from f88 archival 288-core 2q-SG 0p panel (bonf10 Beta16)
# For h(y) = 1 - (1-y)^c with 0 < c <= 1, h'(y) = c*(1-y)^(c-1) >= c on [0,1).
# By MVT, g_(k)^new - g_(k-1)^new >= c * (g_(k)^f88 - g_(k-1)^f88) for every knot k,
# so q_lcb_new >= c * q_lcb_f88 unconditionally!
min_h_prime = min(c * ((1.0 - y) ** (c - 1.0)) for y in (i / 100.0 for i in range(100)))
q_lcb_new_lb = c * q_lcb_f88
lam_f88 = 35959.5177
lam_new = lam_f88 * (M_NEW / M_F88)
H4_S7 = 86.325431
p_win_s7 = -math.expm1((1 << 40) * math.log1p(-(2.0 ** (-H4_S7))))
p_win_kp4 = p_win_s7 / 16.0
P1_G_WIN = math.ceil(lam_new / p_win_kp4)
lam_check = P1_G_WIN * p_win_kp4
bonf10_f88 = -math.expm1(-lam_f88 * q_lcb_f88) - 5e-5
bonf10_new_lb = -math.expm1(-lam_check * q_lcb_new_lb) - 5e-5
peeled = 4.872e-6 + 1.654e-9 + 3.204e-11 + 1.43e-13
obs = {
    "mac_m_exact_match": int(MAC_NEW * M_NEW == MAC_F88 * M_F88),
    "fac_ratio_c": round(c, 6),
    "fac_prod_f88": round(fac_f88, 10),
    "fac_prod_new": round(fac_new, 10),
    "min_mvt_deriv": round(min_h_prime, 6),
    "q_lcb_new_lb": float(f"{q_lcb_new_lb:.12e}"),
    "lam_new": round(lam_check, 4),
    "p1_g_win_hex": f"{P1_G_WIN:018x}",
    "bonf10_f88": round(bonf10_f88, 6),
    "bonf10_new_lb": round(bonf10_new_lb, 6),
    "bonf10_new_minus_peeled": round(bonf10_new_lb + 5e-5 - peeled, 6),
    "beats_039": int(bonf10_new_lb > 0.39 and (bonf10_new_lb + 5e-5 - peeled) > 0.39),
}
import sys as _sys
_req = json.loads(_sys.stdin.read() or "{}")
_trs = _req.get("trials") or [{"trial": 0}]
_out = [{"trial": int(_t.get("trial", _i)), "message_a_hex": None, "message_b_hex": None, "observations": obs} for _i, _t in enumerate(_trs)]
_sys.stdout.write(json.dumps({"schema_version": 1, "trials": _out}, separators=(",", ":")) + "\n")
