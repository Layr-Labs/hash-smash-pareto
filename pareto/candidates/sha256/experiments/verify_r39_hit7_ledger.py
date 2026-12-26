#!/usr/bin/env python3
"""Self-contained stdlib verifier for Hit7 O=18 STRICT @4g AST-cap gate-ledger arithmetic."""

from decimal import Decimal, getcontext
import json
import math
import sys

getcontext().prec = 100

D_39 = 59073
N_R39 = 67133
T_FIXED = 64 * N_R39
EXIT_G = 4546
B_PRE_EDCAB82F = 233489716147583165329170880
B_PRE_3B934DDB = 233489716147583165325687552
C2D030E4_SIX_ROW_DELTA = 3483328
TAU_O18 = Decimal("-67.736238212044")
P_MAX_O18 = Decimal("-67.700293052095")
LN2 = Decimal(2).ln()

W_CV_WIN = 340000
N_SW = 2048
W14_MEAN = Decimal("27915.7292773437500000000000000000000000000000")
W14_SD = Decimal("145.4395391089729926896345561027030826520039")
B_CAP = 40000

# Exact STRICT @4g AST-cap row gates per SW (w17_ast_ledger.json -> ledger_strict_4g_popcount_ripple)
AST_4G_ROW_GATES = (
    29148200000, 14954220000, 880945585, 41107705450, 55060210, 322171284,
    10948701696, 87414784, 260446806144, 3795000000, 72565026496, 58460042624,
    28512041472, 10719031104, 1608013824, 8637859626, 0, 4945403512,
    40123949162, 7502788828, 49959000000, 23180000076, 1862175188, 1120395860,
    17856000000, 14880000000, 3040000000, 3192000000, 1165976000000, 491552785080,
    355810000000, 128440000000, 9768000000, 5884727548, 637971790626, 558225527916,
    212657152992, 132911000140, 73101506236, 29904965964, 16613874200, 106330326272,
    67300020288, 11283500916, 64605000000, 36033978621, 909894230, 471200268,
    2886719,
)
S3B_LP_GATES = 260446806144
CAP_FLUSH = 42683
CAP_S3B_H = 2765000
EXPECTED_B_WIN = 4815668387453
EXPECTED_G_WIN = 4413108318378038
EXPECTED_B_TOTAL = 21485555935366569945239132640
EXPECTED_TL2 = "78.267142503854"


def ceil_12_log2_ratio(num: int, den: int = D_39) -> tuple[Decimal, str]:
    val = (Decimal(num) / Decimal(den)).ln() / LN2
    sc = val * Decimal(10**12)
    c = int(sc)
    if Decimal(c) < sc:
        c += 1
    return val, f"{c // 10**12}.{c % 10**12:012d}"


def ceil_dec(x: Decimal) -> int:
    i = int(x)
    return i + (1 if Decimal(i) < x else 0)


def mp_eb_lcb(mean: Decimal, sd: Decimal, n: int, b_cap: int, m: int = 16, delta: str = "0.01") -> dict:
    ln_v = (Decimal(2 * m) / Decimal(delta)).ln()
    vt = sd * (Decimal(2) * ln_v / Decimal(n)).sqrt()
    rt = Decimal(7) * Decimal(b_cap) * ln_v / (Decimal(3) * Decimal(n - 1))
    return {"ln_v": ln_v, "var_term": vt, "range_term": rt, "lcb": mean - vt - rt}


def ov_exact_log2(b_cap: int, p_max_log2: Decimal = P_MAX_O18) -> Decimal:
    v = Decimal(math.comb(b_cap, 2)) * (Decimal(2) ** p_max_log2) * (Decimal(2) ** (-32))
    return v.ln() / LN2


def g_win_for_lcb(w_lcb: Decimal, tau_log2: Decimal = TAU_O18, p_win: str = "0.39") -> int:
    lam = -((Decimal(1) - Decimal(p_win)).ln())
    return ceil_dec(lam / (w_lcb * (Decimal(2) ** tau_log2)))


def check_s3b_lp() -> int:
    # Exact 8-bucket {y0,y3,y4} LP over 48*256*CAP_FLUSH cosets
    bkt = [(530, 3), (530, 1), (523, 7), (518, 5), (488, 0), (478, 2), (452, 6), (449, 4)]
    rem = 48 * 256 * CAP_FLUSH
    bcap = 24 * (CAP_S3B_H + 2)
    tot = 0
    for cg, _ in bkt:
        take = min(rem, bcap)
        tot += take * cg
        rem -= take
    if rem != 0 or tot != S3B_LP_GATES:
        raise AssertionError((rem, tot, S3B_LP_GATES))
    return tot


def check_cfg_truth_table() -> int:
    checked = 0
    for cur in range(16):
        for cond in range(16):
            t3 = cur & cond
            f3 = cur ^ t3
            m3 = cur | cond
            if f3 != (cur & (~cond & 0xF)) or (t3 & f3) != 0 or (t3 | f3) != cur or m3 != (cur | cond):
                raise AssertionError("cfg_decision_cell_3g mismatch")
            checked += 1
    for v in range(16):
        cur, cond, ma, mb = (v & 1), ((v >> 1) & 1), ((v >> 2) & 1), ((v >> 3) & 1)
        t = cur & cond
        f = cur ^ t
        if t != (cur & cond) or f != (cur & (cond ^ 1)) or (ma | mb) not in (0, 1):
            raise AssertionError("1-bit cfg cell mismatch")
        checked += 1
    return checked


def check_s3b_y0_y4_invariance() -> int:
    f0_base = 0x06FA8983
    rad = (2, 3, 2, 2, 2)
    st = (0x80, 0x1000, 0x20000, 0x800000, 0x70000000)
    coords, dirs = [0] * 5, [1] * 5
    f48 = []
    while True:
        v = f0_base
        for c, s in zip(coords, st):
            v = (v + c * s) & 0xFFFFFFFF
        f48.append(v)
        p = 4
        while p >= 0:
            nc = coords[p] + dirs[p]
            if 0 <= nc < rad[p]:
                coords[p] = nc
                break
            dirs[p] = -dirs[p]
            p -= 1
        if p < 0:
            break
    if len(f48) != 48 or len({x & 0x7FFFFFFF for x in f48}) != 48:
        raise AssertionError("F0_48_all cardinality mismatch")
    y0_lo5 = (f0_base >> 6) & 0x1F
    lo5_set = {(v >> 6) & 0x1F for v in f48}
    if any((v & 0x3F) != 3 for v in f48) or lo5_set != {y0_lo5, (y0_lo5 + 2) & 0x1F}:
        raise AssertionError(f"Y0..Y4 invariance failed: {sorted(lo5_set)}")
    return len(f48)


def main() -> int:
    req = json.load(sys.stdin)
    ed_btot = 4253813585004 * 5110379206287834 + EXIT_G + B_PRE_EDCAB82F
    _, ed_tl2 = ceil_12_log2_ratio(ed_btot)
    if ed_btot != 21972090208376730371579216762 or ed_tl2 != "78.299447516848":
        raise AssertionError("edcab82f anchor mismatch")
    h9_btot = 4558842328450 * 5135979459484486 + EXIT_G + B_PRE_3B934DDB
    _, h9_tl2 = ceil_12_log2_ratio(h9_btot)
    if h9_btot != 23647610274095209758217118798 or h9_tl2 != "78.405469795121":
        raise AssertionError("3b934ddb anchor mismatch")
    six_row_delta = B_PRE_EDCAB82F - B_PRE_3B934DDB
    if six_row_delta != C2D030E4_SIX_ROW_DELTA:
        raise AssertionError("c2d030e4 6-row delta mismatch")
    _, pre_tl2 = ceil_12_log2_ratio(B_PRE_EDCAB82F, D_39)
    if pre_tl2 != "71.743278216059":
        raise AssertionError(pre_tl2)

    if len(AST_4G_ROW_GATES) != 49:
        raise AssertionError("expected 49 AST rows")
    s3b_lp = check_s3b_lp()
    if AST_4G_ROW_GATES[8] != s3b_lp:
        raise AssertionError("S3b LP row mismatch")
    b_win = sum(AST_4G_ROW_GATES) + T_FIXED
    if b_win != EXPECTED_B_WIN:
        raise AssertionError((b_win, EXPECTED_B_WIN))
    eb = mp_eb_lcb(W14_MEAN, W14_SD, N_SW, B_CAP, 16, "0.01")
    g_win = g_win_for_lcb(eb["lcb"], TAU_O18, "0.39")
    if g_win != EXPECTED_G_WIN:
        raise AssertionError((g_win, EXPECTED_G_WIN))
    b_total = b_win * g_win + EXIT_G + B_PRE_EDCAB82F
    if b_total != EXPECTED_B_TOTAL:
        raise AssertionError((b_total, EXPECTED_B_TOTAL))
    _, tl2_str = ceil_12_log2_ratio(b_total, D_39)
    if tl2_str != EXPECTED_TL2:
        raise AssertionError((tl2_str, EXPECTED_TL2))

    ov_b40k = ov_exact_log2(40000)
    if not (ov_b40k < Decimal(-70) and ov_exact_log2(38639) < Decimal(-70) and ov_exact_log2(17) < Decimal(-92)):
        raise AssertionError("ov_exact threshold failed")
    cfg_checked = check_cfg_truth_table()
    y_cosets = check_s3b_y0_y4_invariance()

    obs0 = {
        "all_ok": 1,
        "ed_tl2_ok": ed_tl2 == "78.299447516848",
        "h942_tl2_ok": h9_tl2 == "78.405469795121",
        "c2d030e4_delta_g": six_row_delta,
        "pre_log2": float(pre_tl2),
        "cfg_cases_ok": cfg_checked,
        "s3b_y_cosets_ok": y_cosets,
        "w_cv_win": W_CV_WIN,
        "ast_rows_count": len(AST_4G_ROW_GATES),
        "s3b_lp_ok": s3b_lp == S3B_LP_GATES,
        "b_win_ok": b_win == EXPECTED_B_WIN,
        "g_win_ok": g_win == EXPECTED_G_WIN,
        "b_total_ok": b_total == EXPECTED_B_TOTAL,
        "w_lcb": float(eb["lcb"]),
        "ov_b40k_log2": float(ov_b40k),
        "time_log2_ok": tl2_str == EXPECTED_TL2,
    }
    rows = []
    for t in req["trials"]:
        row = {"trial": t["trial"], "message_a_hex": None, "message_b_hex": None}
        if t["trial"] == 0:
            row["observations"] = obs0
        rows.append(row)
    json.dump({"schema_version": 1, "trials": rows}, sys.stdout, sort_keys=True, separators=(",", ":"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
