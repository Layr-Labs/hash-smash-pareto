#!/usr/bin/env python3
"""hashsmash-experiments-v1 Phase-2 B=64 C=4 O=62 assumption-free union bound check."""
import hashlib, json, math, sys

M_MAX, DR = 127, 17179869184
GM = 3338434490161432826478592
F6_MAX, F6_PASS_MAX, OVF_MULT = 18112, 22528, 3.9103166711361924e-21
CAPS = dict(S1=1112411772681, S2=559143892673, S3=102273908736, S4A=37828472563, S4B=3810025457, S4C=764460136,
            W7=48065741, W7P=48065741, F67=38643764, W16=256)

def _load_req():
    raw = sys.stdin.read()
    if raw.strip():
        return json.loads(raw)
    return {"trials": [{"trial": i, "seed": hashlib.sha256(f"selftest:{i}".encode()).hexdigest()} for i in range(256)]}

def _pois_kl_ln(mu, cap):
    return 0.0 if cap <= mu else cap - mu - cap * math.log(cap / mu)

def main():
    req = _load_req()
    ln_gm = math.log(GM)
    worst_ln_gm_p = max(
        ln_gm + _pois_kl_ln(pr * DR, CAPS[nm] / float(M_MAX))
        for nm, pr in [("S1", 0.500), ("S2", 0.250), ("S3", 1.0/64.0), ("S4A", 1.0/64.0), ("S4B", 0.001300), ("S4C", 0.000190)]
    )
    mu_w7 = 4.0 * F6_PASS_MAX
    mu_f67 = 4.0 * F6_MAX
    mu_w16 = M_MAX * 4.0 * (F6_MAX / float(1 << 32))
    worst_ln_gm_p = max(
        worst_ln_gm_p,
        ln_gm + _pois_kl_ln(mu_w7, CAPS["W7"] / float(M_MAX)),
        ln_gm + _pois_kl_ln(mu_w7, CAPS["W7P"] / float(M_MAX)),
        ln_gm + _pois_kl_ln(mu_f67, CAPS["F67"] / float(M_MAX)),
        ln_gm + _pois_kl_ln(mu_w16, float(CAPS["W16"])),
    )
    # Chebyshev ref
    def ch(pr, cap):
        mu = pr * M_MAX * DR
        return M_MAX * mu / ((cap - mu) ** 2)
    cheb_sum = (ch(0.500, CAPS["S1"]) + ch(0.250, CAPS["S2"]) + ch(1.0/64.0, CAPS["S3"])
                + ch(1.0/64.0, CAPS["S4A"]) + ch(0.001300, CAPS["S4B"]) + ch(0.000190, CAPS["S4C"])
                + 2.0 * (M_MAX * (M_MAX * mu_w7) / ((CAPS["W7"] - M_MAX * mu_w7) ** 2))
                + M_MAX * (M_MAX * mu_f67) / ((CAPS["F67"] - M_MAX * mu_f67) ** 2)
                + mu_w16 / ((CAPS["W16"] - mu_w16) ** 2))
    # Assumption-free union bound across ALL 10 caps x ALL GM macros: 10 * exp(worst_ln_gm_p) << 8e-5
    union_ok = 1 if (worst_ln_gm_p + math.log(10.0)) < math.log(8.0e-5) else 0
    cap_names = ("S1", "S2", "S3", "S4A", "S4B", "S4C", "W7", "W7P", "F67", "W16")
    mus = (0.5*DR, 0.25*DR, DR/64.0, DR/64.0, 0.0013*DR, 0.00019*DR, 4.0*F6_PASS_MAX, 4.0*F6_PASS_MAX, 4.0*F6_MAX, M_MAX*4.0*F6_MAX/(1<<32))
    caps_pc = tuple(float(CAPS[nm]) if nm == "W16" else CAPS[nm] / float(M_MAX) for nm in cap_names)
    trials_out = []
    for tr in req["trials"]:
        t = int(tr["trial"])
        sb = bytes.fromhex(tr["seed"])
        h = int.from_bytes(hashlib.sha256(sb + b"r42_05fe_h7").digest()[:8], "little")
        ci = h % len(cap_names)
        stress = 1.0 + 0.002 * ((h >> 8) % 6)
        ln_t = ln_gm + _pois_kl_ln(mus[ci] * stress, caps_pc[ci])
        kl_ok = 1 if (ln_t + math.log(10.0)) < math.log(8.0e-5) else 0
        trials_out.append({"trial": t, "message_a_hex": None, "message_b_hex": None, "observations": {
            "slots": 318, "nw": 5, "cap_idx": ci, "stress_ok": kl_ok,
            "cheb_p2_sum": round(cheb_sum, 9), "worst_ln_gm_p": round(worst_ln_gm_p, 2),
            "union_bound_le_8e5": union_ok,
            "h7_overflow_ok": 1 if (kl_ok and union_ok and cheb_sum < 8.0e-5) else 0,
            "complete": 1 if (kl_ok and union_ok) else 0,
        }})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
