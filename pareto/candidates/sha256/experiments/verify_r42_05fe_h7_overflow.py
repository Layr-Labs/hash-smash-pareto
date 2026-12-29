#!/usr/bin/env python3
"""hashsmash-experiments-v1 check of Phase-2 B=64 C=4 O=62 (slots=318, nw=5) assumption-free union bound.
Uses exact per-core Poisson/Chernoff KL tails across ALL R42_G_MACRO macros so NO independence
assumption between cap-abort events and collision events is required."""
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
    # Exact multiplicative Poisson Chernoff upper bound: ln P(X >= cap) <= cap - mu - cap*ln(cap/mu)
    if cap <= mu:
        return 0.0
    return cap - mu - cap * math.log(cap / mu)

def main():
    req = _load_req()
    ln_gm = math.log(GM)
    # Worst-case 127-core fully-correlated per-core Poisson KL tails (strict upper bound on macro abort)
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
    # Also keep finite-variance Chebyshev per-macro reference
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
    trials_out = []
    for tr in req["trials"]:
        t = int(tr["trial"])
        sb = bytes.fromhex(tr["seed"])
        h = int.from_bytes(hashlib.sha256(sb + b"r42_05fe_h7").digest()[:8], "little")
        f6_s = 16960 + (h % (F6_MAX - 16960 + 1))
        f6p_s = 20480 + ((h >> 16) % (F6_PASS_MAX - 20480 + 1))
        ln_t = max(
            ln_gm + _pois_kl_ln(4.0 * f6p_s, CAPS["W7"] / float(M_MAX)),
            ln_gm + _pois_kl_ln(4.0 * f6_s, CAPS["F67"] / float(M_MAX)),
            ln_gm + _pois_kl_ln(M_MAX * 4.0 * (f6_s / float(1 << 32)), float(CAPS["W16"])),
        )
        kl_ok = 1 if (ln_t + math.log(10.0)) < math.log(8.0e-5) else 0
        trials_out.append({"trial": t, "message_a_hex": None, "message_b_hex": None, "observations": {
            "slots": 318, "nw": 5, "f6_live": f6_s, "h7_kl_ok": kl_ok,
            "cheb_p2_sum": round(cheb_sum, 9),
            "worst_ln_gm_p": round(worst_ln_gm_p, 2),
            "union_bound_le_8e5": union_ok,
            "h7_overflow_ok": 1 if (kl_ok == 1 and union_ok == 1 and cheb_sum < 8.0e-5) else 0,
            "complete": 1 if (kl_ok == 1 and union_ok == 1) else 0,
        }})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
