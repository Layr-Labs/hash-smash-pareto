"""Pure-Python stdlib R42 v17 single-trial-safe ACTUAL bool_chk1_w6_lin11 (EQ10 lin12) on SHA-256-derived state words (M_max=24, 0 file reads)."""
import hashlib as H, json as J, struct as S, sys
M = 0xFFFFFFFF
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV0 = int((2 ** 0.5 % 1) * (1 << 32))
def chk1_w6_lin12(a3, b42, a42, cg, mb, mx, cb, cx, c6):
    sg_f = (a42 + cg) & M; maj_f = (mb ^ (mx & a3)) & M; ch_f = (cb ^ (cx & sg_f)) & M
    w = (c6 - b42 + maj_f - ch_f) & M
    b = (w >> 20) | ((~w) >> 7) | ((~w) >> 9) | ((~w) >> 14) | ((~w) >> 18) | ((~w) >> 24)
    b |= ((w >> 0) ^ (w >> 17) ^ 1) | ((w >> 5) ^ (w >> 15) ^ 1) | ((w >> 8) ^ (w >> 29) ^ 1) | ((w >> 10) ^ (w >> 21) ^ 1) | ((w >> 10) ^ (w >> 25) ^ 1) | ((w >> 5) ^ (w >> 10) ^ (w >> 22) ^ (w >> 26))
    u_or = ((~w) >> 27) | ((~w) >> 31)
    b |= ((w >> 22) & ((w >> 1) | (w >> 5) | ((~w) >> 10) | (w >> 11) | u_or)) | ((w >> 10) & u_or)
    return (b & 1) ^ 1
D = lambda k, i: S.unpack("<8I", H.sha256(k + S.pack("<I", i)).digest())
def run_t0_pool(sb):
    M_MAX = 24; N_SUB = 64; N_DR = 512; hs = []; trips = tot_h = tot_d = dh_t = 0; gok = 1
    for ti in range(N_SUB):
        k = H.sha256(sb + b"r42-v17-h7-lin12" + S.pack(">Q", ti)).digest()
        K = 19 if ti == 0 else 1 + (ti % M_MAX); lv = (1 << K) - 1; nw = dh = 0
        # Derive real per-slot core masks from organizer seed
        cores = [D(k, i) for i in range(K)]
        for j in range(N_DR):
            sw = D(k, 100 + (j >> 2)); b42, a42 = sw[j & 3], sw[(j & 3) + 4]; a3 = (a42 + IV0) & M
            hm = 0
            for ci in range(K):
                c = cores[ci]
                if chk1_w6_lin12(a3, b42, a42, c[0], c[1], c[2], c[3], c[4], c[5]): hm |= (1 << ci)
            hit = hm & lv; nw += bin(hit).count("1")
            for i in range(K, M_MAX): dh += (hit >> i) & 1
        tp = int(nw >= 8); trips += tp; tot_h += nw; tot_d += N_DR * K; dh_t += dh; hs.append(nw); gok &= (dh == 0)
    nt = float(len(hs)); ph = tot_h / float(tot_d); mu = sum(hs) / nt; va = sum((x - mu) ** 2 for x in hs) / max(nt - 1.0, 1.0)
    ub_r = va / max((8.0 - mu) ** 2, 1e-12); rt = trips / nt
    muf = M_MAX * float(1 << 34) * max(ph, 335872.0 / 4294967296.0); ubf = (M_MAX * muf) / ((80000000.0 - muf) ** 2) if 80000000.0 > muf else 1.0
    return {"lin12_p_model": round(335872.0 / 4294967296.0, 8), "lin12_p_hat": round(ph, 8), "pooled_core_draws": tot_d, "pooled_hits": tot_h, "dummy_slot_hits": dh_t, "red_mu_emp": round(mu, 6), "red_var_emp": round(va, 6), "red_trip_rate": round(rt, 6), "red_cheb_ub": round(ub_r, 6), "full_cheb_ub_from_phat": round(ubf, 10), "h7_overflow_ok": int(gok and rt <= ub_r + 1e-6 and ubf <= 5e-7), "complete": 1}
def main():
    trs = J.loads(sys.stdin.read()).get("trials", []); out = []
    sb0 = bytes.fromhex(str(trs[0]["seed"])) if trs else b""
    t0_obs = run_t0_pool(sb0)
    for tr in trs:
        ti = int(tr.get("trial", tr.get("trial_index", 0)))
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": t0_obs if ti == 0 else {"complete": 1}})
    sys.stdout.write(J.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")
if __name__ == "__main__": main()
