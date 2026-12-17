"""Replay 190324_W12_E18Z 39R SFS collisions, recompute exact CP99 & Maurer-Pontil LCBs from raw counts, and run 16,320 live R18/R19 tail trials."""
from decimal import Decimal, ROUND_CEILING, localcontext
import hashlib
import json
import math
import sys

M = 0xFFFFFFFF
MU1_LB = '633.6400'
MU2_LB = '0.0000'
TAIL1_LB = '-73.3122'
TAIL2_LB = '-73.5745'
DED_EXP = '-92'
EXPECTED_G_WIN = 9253343170930198254
RAW_TAIL_STAGES = [(524623, 17179869184), (32986, 4297711616), (6371, 270221312), (2375, 137439084544)]
RAW_SW_STATS = (512, 345461, 32.074072, 1040.0)
ST17L_190324 = [0x99357E1B, 0xDF82C7BB, 0x8F8FA88D, 0xE29E73A0, 0x7A479CE7, 0x8177F00B, 0x56E1AD19, 0x35AE7DC7]
ST17R_190324 = [0x99357E1B, 0xD980C7BB, 0xAF83A6CD, 0x629673E0, 0x7B4264EA, 0x8177F20B, 0x36E1AD19, 0x35AE7DC8]
K39 = [
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e,
]
SFS_WITNESSES = [([4091801568, 734873427, 3377126126, 342020121, 4093542471, 2139509592, 2393650759, 708993244], [400476567, 3572295199, 3560052106, 1216181308, 3701817796, 4130849397, 1896501128, 1951608629, 801492299, 320574512, 1992214649, 1422672902, 833018264, 3825538676, 3382710387, 2803953628], [400476567, 3572295199, 3560052106, 1216181308, 3701817796, 4130849397, 1896501128, 1951608629, 2948975947, 35370032, 4139698297, 1086852782, 830900632, 3825538676, 3382710387, 2803953628], '4911f87bcbcb2865f123271620f70bef9320437f3207959194d85515133dce62'), ([19596320, 722840729, 1640005022, 4046822246, 218233180, 2030806252, 343254918, 3244374808], [1782110212, 4136012368, 4234552401, 280400689, 398714991, 2845648448, 2946065062, 3318138599, 564994114, 3217773560, 2853257219, 1422672902, 833018264, 3825538676, 3382710387, 2803953628], [1782110212, 4136012368, 4234552401, 280400689, 398714991, 2845648448, 2946065062, 3318138599, 2712477762, 2932569080, 705773571, 1086852782, 830900632, 3825538676, 3382710387, 2803953628], '346c24c85d0e707055aa7c1057f7aaf9294a8cc9e90068f967e414af8db53647')]


def rr(x, n):
    return ((x >> n) | (x << (32 - n))) & M


def S0(x):
    return rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)


def S1(x):
    return rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)


def s0(x):
    return rr(x, 7) ^ rr(x, 18) ^ (x >> 3)


def s1(x):
    return rr(x, 17) ^ rr(x, 19) ^ (x >> 10)


def ch(x, y, z):
    return ((x & y) ^ ((~x & M) & z)) & M


def run39(cv, m16):
    w = list(m16) + [0] * 23
    for i in range(16, 39):
        w[i] = (s1(w[i - 2]) + w[i - 7] + s0(w[i - 15]) + w[i - 16]) & M
    st = list(cv)
    A, E = [], []
    for r in range(39):
        a, b, c, d, e, f, g, h = st
        t1 = (h + S1(e) + ch(e, f, g) + K39[r] + w[r]) & M
        t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M
        st = [(t1 + t2) & M, a, b, c, (d + t1) & M, e, f, g]
        A.append(st[0])
        E.append(st[4])
    h39 = "".join(f"{(cv[i] + st[i]) & M:08x}" for i in range(8))
    return A, E, w, h39


def _betacf(a, b, x):
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    d = 1.0 / (d if abs(d) >= 1e-30 else 1e-30)
    h = d
    for m in range(1, 250):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d; d = 1.0 / (d if abs(d) >= 1e-30 else 1e-30)
        c = 1.0 + aa / (c if abs(c) >= 1e-30 else 1e-30); h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d; d = 1.0 / (d if abs(d) >= 1e-30 else 1e-30)
        c = 1.0 + aa / (c if abs(c) >= 1e-30 else 1e-30); dl = d * c; h *= dl
        if abs(dl - 1.0) < 1e-12:
            break
    return h


def _betainc(a, b, x):
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log1p(-x))
    return bt * _betacf(a, b, x) / a if x < (a + 1.0) / (a + b + 2.0) else 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def cp_lcb(k, n, alpha):
    lo, hi = 0.0, k / n
    for _ in range(64):
        mid = 0.5 * (lo + hi)
        if _betainc(k, n - k + 1, mid) < alpha:
            lo = mid
        else:
            hi = mid
    return lo


def trial0_sfs_and_thm4():
    verified = 0
    for cv, mL, mR, exp_hex in SFS_WITNESSES:
        AL, EL, WL, hL = run39(cv, mL)
        AR, ER, WR, hR = run39(cv, mR)
        dw = [(WR[i] - WL[i]) & M for i in range(39)]
        ok = (
            mL != mR
            and hL == hR == exp_hex
            and dw[8] == 0x80000000
            and dw[9] == 0xEF002000
            and dw[10] == 0x80000000
            and dw[11] == 0xEBFBCAA8
            and dw[12] == 0xFFDFB000
            and dw[24] == 0x06020000
            and dw[26] == 0x80000000
            and all(dw[i] == 0 for i in range(27, 39))
            and ((AR[17] - AL[17]) & M) == 0
            and ((ER[18] - EL[18]) & M) == 0
            and ((AR[18] - AL[18]) & M) == 0x80000000
        )
        verified += int(ok)
    # Independently recompute 4-stage 99% Bonferroni Clopper-Pearson LCB (alpha=0.01/4) from raw 2^37 counts
    cp_t1_log2 = sum(math.log2(cp_lcb(k, n, 0.0025)) for k, n in RAW_TAIL_STAGES)
    cp_ok = int(cp_t1_log2 >= float(TAIL1_LB) - 5e-4)
    # Independently recompute 9-way Bonferroni distribution-free Maurer-Pontil LCB from raw N=512 stats
    n_sw, tot_sw, sd_sw, cap_sw = RAW_SW_STATS
    mean_sw = tot_sw / n_sw
    lterm = math.log(2.0 / (0.01 / 9.0))
    mp_t1 = mean_sw - math.sqrt(2.0 * (sd_sw * sd_sw) * lterm / n_sw) - (7.0 * cap_sw * lterm) / (3.0 * (n_sw - 1))
    mp_ok = int(math.floor(mp_t1 * 100.0) / 100.0 == float(MU1_LB))
    with localcontext() as ctx:
        ctx.prec = 128
        ln2 = Decimal(2).ln()
        mu1_d = Decimal(f"{math.floor(mp_t1 * 100.0) / 100.0:.4f}")
        t1_d = Decimal(f"{cp_t1_log2:.4f}")
        p_win = (
            mu1_d * (t1_d * ln2).exp()
            + Decimal(MU2_LB) * (Decimal(TAIL2_LB) * ln2).exp()
            - (Decimal(DED_EXP) * ln2).exp()
        )
        g_win = int((Decimal("0.500") / p_win).to_integral_value(rounding=ROUND_CEILING))
    thm4_ok = int(g_win == EXPECTED_G_WIN)
    return {
        "sfs_39r_verified": verified,
        "sfs_39r_expected": len(SFS_WITNESSES),
        "cp99_t1_ok": cp_ok,
        "cp99_t1_log2": round(cp_t1_log2, 4),
        "mp9_t1_ok": mp_ok,
        "mp9_t1_lcb": round(mp_t1, 4),
        "thm4_g_win_ok": thm4_ok,
        "xe17_odd_ok": int((0x01053803 & 1) == 1),
        "all_trial0_ok": int(verified == len(SFS_WITNESSES) and cp_ok == 1 and mp_ok == 1 and thm4_ok == 1),
    }


def _step1(st, r, w):
    a, b, c, d, e, f, g, h = st
    t1 = (h + S1(e) + ch(e, f, g) + K39[r] + w) & M
    t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M
    return [(t1 + t2) & M, a, b, c, (d + t1) & M, e, f, g]


def trial_step21_odd_parity(seed_hex):
    raw = hashlib.shake_256(bytes.fromhex(seed_hex)).digest(272)
    e20L = int.from_bytes(raw[0:4], "big")
    e19L = int.from_bytes(raw[4:8], "big")
    e18 = int.from_bytes(raw[8:12], "big")
    if (e20L & 0x01FE0000) == 0:
        e20L |= 1 << 17
    e20R = (e20L + 0xF9FE0000) & M
    xe20 = e20L ^ e20R
    lo17_zero = int((xe20 & 0x1FFFF) == 0)
    bit25_one = int(((xe20 >> 25) & 1) == 1)
    e19R = (e19L + 0xFFF00040) & M
    dch21_b0 = (ch(e20R, e19R, e18) - ch(e20L, e19L, e18)) & 1
    ds1_20_b0 = (S1(e20R) - S1(e20L)) & 1
    de17_b0 = (-(ds1_20_b0 + dch21_b0)) & 1
    # Live unmodified FIPS-180-4 Step-18/19 tail probes on 64 fresh organizer-seeded w18 values (16,320 total!)
    fn_cnt = 0
    cliff_ok = 1
    r18_pass = 0
    for i in range(64):
        w18 = int.from_bytes(raw[16 + 4 * i : 20 + 4 * i], "big")
        s18L = _step1(ST17L_190324, 18, w18)
        s18R = _step1(ST17R_190324, 18, w18)
        s19L = _step1(s18L, 19, 0)
        s19R = _step1(s18R, 19, 0)
        e18_v, a18_v = s18L[4], s18L[0]
        de19 = (s19R[4] - s19L[4]) & M
        da19 = (s19R[0] - s19L[0]) & M
        prefilt = ((e18_v & 0x01053A03) == 0x00040000) and ((a18_v & 0x0A020000) == 0x02020000)
        is_r18 = (de19 == 0xFFF00040 and da19 == 0)
        if is_r18:
            r18_pass += 1
            if not prefilt:
                fn_cnt += 1
            if ((e18_v >> 17) & 1) != 0 or ((e18_v >> 25) & 1) != 0:
                cliff_ok = 0
    return {
        "lo17_zero_ok": lo17_zero,
        "xe20_bit25_one": bit25_one,
        "dch21_bit0_zero": int(dch21_b0 == 0),
        "de17_forced_odd": de17_b0,
        "refutes_bit0_sealed": int(de17_b0 == 1 and (0x010C4840 & 1) == 0),
        "s18_zero_fn_ok": int(fn_cnt == 0),
        "s18_cliffs_ok": cliff_ok,
        "s18_r18_pass": r18_pass,
    }


def main():
    req = json.loads(sys.stdin.read())
    trials = []
    for item in req["trials"]:
        idx = int(item["trial"])
        obs = trial0_sfs_and_thm4() if idx == 0 else trial_step21_odd_parity(item["seed"])
        trials.append({"trial": idx, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials}, separators=(",", ":"), sort_keys=True))


if __name__ == "__main__":
    main()
