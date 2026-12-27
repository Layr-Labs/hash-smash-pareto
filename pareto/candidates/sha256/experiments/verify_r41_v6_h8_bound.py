"""Replay the rigorous capped H8 64-block Bernstein and Phase-2 K_MACRO Bernstein bounds (self-contained, stdlib-only)."""
from __future__ import annotations
import json, math, sys

DATA = json.loads("{\"h8_census\":{\"kat_all_pass\":1,\"N_H8\":16777216,\"dt_s\":9.27,\"bad\":0,\"pfx_steps\":{\"sum\":8140554159,\"sum2\":12381354485731,\"mean\":485.214839,\"var\":502552.79605,\"max\":48580,\"bp\":32768,\"trips\":4},\"w15_loads\":{\"sum\":2920441482,\"sum2\":1530638517612,\"mean\":174.071877,\"var\":60932.146717,\"max\":14939,\"bp\":16384,\"trips\":0},\"eq14_evals\":{\"sum\":3256226433,\"sum2\":1954673619661,\"mean\":194.08622,\"var\":78838.166017,\"max\":19310,\"bp\":16384,\"trips\":1},\"bs64_calls\":{\"sum\":33573720,\"sum2\":1596564226,\"mean\":2.00115,\"var\":91.158044,\"max\":1554,\"bp\":2048,\"trips\":0},\"ex_slices\":{\"sum\":85068491,\"sum2\":14878761823,\"mean\":5.070477,\"var\":861.133574,\"max\":5238,\"bp\":8192,\"trips\":0},\"f14_hits\":{\"sum\":1045074,\"sum_clipped\":1044791,\"clip_loss_b\":0.00039073,\"sum2\":32405352,\"mean\":0.062291,\"var\":1.927629,\"max\":716,\"bp\":512,\"trips\":4,\"nz\":132862,\"fano\":30.9454}},\"optimization\":{\"winner_M\":64,\"winner_CORE_BANK\":64,\"winner_ab\":6,\"time_log2_str\":\"118.524856805858\",\"opt_winner\":{\"M\":64,\"lam\":30.1,\"pois_gt_M\":2.3901487122834908e-08,\"P1_G_WIN\":42413108096867126594255650,\"R41_G_WIN\":5454896918859022798746487357440,\"R41_G_MACRO\":20808780360637751765237760,\"B_PRE\":15108062558690800386586505989411128084850,\"B_ONLINE\":14978609888261642327978869493098547773440,\"B_TOTAL\":30086672446952442714565375482509675861410,\"pre_log2\":117.53105091359706,\"onl_log2\":117.51863598944801,\"time_log2\":118.5248568058578,\"p_os99\":0.42500000000000204,\"p_eb99\":0.47348217394193515,\"p_cohorts\":[0.41489651076940504,0.43183279245613515,0.45302900773998767],\"q_os99\":0.018387780680646736,\"q_eb99\":0.021314453766672268,\"bz_cap\":0.04,\"z_mean\":0.02336257205302257,\"z_max\":0.0288452605194357},\"h8_budgets\":{\"pfx_steps\":{\"macro\":\"P1_BLK_PFX_STEPS\",\"bp\":32768,\"mean\":485.2148389220238,\"var\":737986.2799475956,\"eb99\":486.0369278041558,\"W_blk\":2119198000,\"mult_vs_mu\":1.041304048156017,\"mult_vs_eb99\":1.039542773586252,\"ex_emp\":52.17175940920899,\"u_emp\":1.4069308460925106e-21,\"ex_eb\":48.00610742217411,\"u_eb\":9.065513790292693e-20},\"w15_loads\":{\"macro\":\"P1_BLK_W15_LOADS\",\"bp\":16384,\"mean\":174.07187712192535,\"var\":91233.17055971448,\"eb99\":174.36572076397508,\"W_blk\":765564000,\"mult_vs_mu\":1.04855927395706,\"mult_vs_eb99\":1.046792226657771,\"ex_emp\":51.61652036550681,\"u_emp\":2.4513764196136297e-21,\"ex_eb\":48.116820160495216,\"u_eb\":8.115410481516439e-20},\"eq14_evals\":{\"macro\":\"P1_BLK_EQ14_EVALS\",\"bp\":16384,\"mean\":194.0862198472023,\"var\":116507.63369611703,\"eb99\":194.41617907046347,\"W_blk\":851546000,\"mult_vs_mu\":1.0460525611733464,\"mult_vs_eb99\":1.0442772218357184,\"ex_emp\":51.804746259268434,\"u_emp\":2.0307877601516284e-21,\"ex_eb\":48.07730958027458,\"u_eb\":8.442473741235321e-20},\"bs64_calls\":{\"macro\":\"P1_BLK_BS64_CALLS\",\"bp\":2048,\"mean\":2.0011496543884277,\"var\":95.16264922396238,\"eb99\":2.0121375017436955,\"W_blk\":9785000,\"mult_vs_mu\":1.1657927688680314,\"mult_vs_eb99\":1.1594266269015423,\"ex_emp\":53.10013154086265,\"u_emp\":5.56014167118056e-22,\"ex_eb\":49.727005561831064,\"u_eb\":1.621869313776885e-20},\"ex_slices\":{\"macro\":\"P1_BLK_BS64_SL\",\"bp\":8192,\"mean\":5.070477187633514,\"var\":886.8433660175423,\"eb99\":5.105933217756376,\"W_blk\":25753000,\"mult_vs_mu\":1.210930143335915,\"mult_vs_eb99\":1.2025213424746954,\"ex_emp\":53.60784508994917,\"u_emp\":3.346483320151709e-22,\"ex_eb\":50.2210643635847,\"u_eb\":9.8957529747744e-21},\"f14_hits\":{\"macro\":\"P1_BLK_F14_HITS\",\"bp\":512,\"mean\":0.06229126453399658,\"var\":1.9315096099084383,\"eb99\":0.06407383268683396,\"W_blk\":400000,\"mult_vs_mu\":1.5309920637198897,\"mult_vs_eb99\":1.4883990490586232,\"ex_emp\":59.66983905842411,\"u_emp\":7.796472203530377e-25,\"ex_eb\":53.83755958827911,\"u_eb\":2.659652674972508e-22}},\"h8_union_bernstein_eb99\":2.82614391510485e-19,\"h4_summary\":{\"eq14_f15joint_br1_b\":4.0,\"f10_charged_b\":18.548006709194205,\"f13_exact_b\":27.0,\"f12_exact_b\":10.754856,\"f11_plus_d65k_b\":14.9653,\"s3_eb975_b16\":0.5767686148313292,\"r6_exact_b\":0.0,\"f7_wls_ucl975_b\":32.356089649339545,\"reserve_b\":0.02,\"chain_pt_b\":107.64234399742321,\"chain_lcb_b\":108.20102097336508,\"H4_v5_per_S17_outer_charged_b\":108.221021,\"H4_v5_equivalent_per_Br1_leaf_b\":123.221021,\"delta_vs_v4_123p029404_b\":0.1916169999999937}},\"config\":{\"P1_WIN_BLOCKS\":64,\"P1_BLK_OUTERS\":4194304,\"P1_OUTER_PFX_CAP\":32768,\"P1_OUTER_W15_CAP\":16384,\"P1_OUTER_EVAL_CAP\":16384,\"P1_OUTER_BS64_CAP\":2048,\"P1_OUTER_SL_CAP\":8192,\"P1_OUTER_F14_CAP\":512,\"P1_BLK_PFX_STEPS\":2119198000,\"P1_BLK_W15_LOADS\":765564000,\"P1_BLK_EQ14_EVALS\":851546000,\"P1_BLK_BS64_CALLS\":9785000,\"P1_BLK_BS64_SL\":25753000,\"P1_BLK_F14_HITS\":400000,\"P1_CAP_F13\":5,\"P1_CAP_EQ11\":2,\"P1_CAP_R10\":2,\"P1_CAP_S3\":1,\"P1_CAP_R6\":2,\"R41_MAX_CORES\":64,\"R41_CORE_BANK\":64,\"R41_K_MACRO\":262144,\"R41_CAP_A12_MACRO\":335544320,\"R41_CAP_A40\":64,\"R41_CAP_F5_F16\":2,\"R41_CAP_G1\":3,\"P1_G_WIN_HI\":2299219,\"P1_G_WIN_LO\":3634456725037267746,\"R41_G_MACRO_HI\":1128046,\"R41_G_MACRO_LO\":4495265986903015424}}")
raw = DATA["h8_census"]
opt = DATA["optimization"]
cfg = DATA["config"]
n = int(raw["N_H8"])
assert n == 16777216
log_mp = math.log(2.0 / (0.01 / 6.0))
log_bern = math.log(6.0 * 64.0 / 1e-18)
union = 0.0
for key, d in opt["h8_budgets"].items():
    x = raw[key]
    B = int(x["bp"])
    mu_raw = x["sum"] / n
    v_upper = x["sum2"] / (n - 1)
    mu_upper = mu_raw + math.sqrt(2.0 * v_upper * log_mp / n) + 7.0 * B * log_mp / (3.0 * (n - 1))
    W = int(d["W_blk"])
    safe = 4194304 * mu_upper + math.sqrt(2.0 * 4194304 * B * mu_upper * log_bern) + 2.0 * B * log_bern / 3.0
    assert W >= safe and cfg[d["macro"]] == W
    t = W - 4194304 * mu_upper
    p = math.exp(-t * t / (2.0 * (4194304 * B * mu_upper + B * t / 3.0)))
    union += 64.0 * p
assert union < 1e-15
assert abs(union - opt["h8_union_bernstein_eb99"]) < 1e-17
km = int(cfg["R41_K_MACRO"])
cap12 = int(cfg["R41_CAP_A12_MACRO"])
p12 = 1.0 - (1.0 - 1.0 / 4096.0) ** 64
mu_w = 65536.0 * p12
t12 = float(cap12 - 65536) - (km - 1) * mu_w
expo12 = (t12 * t12) / (2.0 * ((km - 1) * 65536.0 * mu_w + 65536.0 * t12 / 3.0))
tail12 = math.exp(-expo12)
assert tail12 < 1e-50
trials = json.load(sys.stdin).get("trials", [])
json.dump({"schema_version": 1, "trials": [{
    "trial": int(t["trial"]), "message_a_hex": None, "message_b_hex": None,
    "observations": {"h8_capped_bound_pass": 1, "macro_a12_tail_lt_1e50": int(tail12 < 1e-50), "sample_n": n},
} for t in trials]}, sys.stdout, separators=(",", ":"))
sys.stdout.write("\n")
