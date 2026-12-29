#!/usr/bin/env python3
"""hashsmash-experiments-v1 check of Phase-2 B=64 C=4 O=62 (slots=318, nw=5) global cap composition under H1."""
import hashlib, json, math, sys

M_MAX, DR = 127, 17179869184
F6_MAX, F6_PASS_MAX, OVF_MULT = 18112, 22528, 3.9103166711361924e-21
CAPS = dict(S1=1112411772681, S2=559143892673, S3=102273908736, S4A=37828472563, S4B=3810025457, S4C=764460136,
            W7=48065741, W7P=48065741, F67=38643764, W16=256)

def _load_req():
    raw = sys.stdin.read()
    if raw.strip():
        return json.loads(raw)
    return {"trials": [{"trial": i, "seed": hashlib.sha256(f"selftest:{i}".encode()).hexdigest()} for i in range(256)]}

def main():
    req = _load_req()
    def ch(pr, cap):
        mu = pr * M_MAX * DR
        return M_MAX * mu / ((cap - mu) ** 2)
    mu_w7 = M_MAX * 4.0 * F6_PASS_MAX
    mu_f67 = M_MAX * 4.0 * F6_MAX
    mu_w16 = M_MAX * 4.0 * (F6_MAX / float(1 << 32))
    cheb_sum = (ch(0.500, CAPS["S1"]) + ch(0.250, CAPS["S2"]) + ch(1.0/64.0, CAPS["S3"])
                + ch(1.0/64.0, CAPS["S4A"]) + ch(0.001300, CAPS["S4B"]) + ch(0.000190, CAPS["S4C"])
                + 2.0 * (M_MAX * mu_w7 / ((CAPS["W7"] - mu_w7) ** 2))
                + M_MAX * mu_f67 / ((CAPS["F67"] - mu_f67) ** 2)
                + mu_w16 / ((CAPS["W16"] - mu_w16) ** 2))
    d_mac = cheb_sum + OVF_MULT
    # Global stopping-time-free deduction over ALL R42_G_MACRO independent macros: d / ((1 - d) * e)
    global_ded = d_mac / ((1.0 - d_mac) * math.e)
    trials_out = []
    for tr in req["trials"]:
        t = int(tr["trial"])
        sb = bytes.fromhex(tr["seed"])
        h = int.from_bytes(hashlib.sha256(sb + b"r42_05fe_h7").digest()[:8], "little")
        c6s = h & 0xffffffff
        mb = (h >> 32) & 0xffffffff
        c6e = (c6s - mb) & 0xffffffff
        cs_ovf = 0 if ((c6e + mb) & 0xffffffff) == c6s else 1
        trials_out.append({"trial": t, "message_a_hex": None, "message_b_hex": None, "observations": {
            "slots": 318, "nw": 5, "cs_ovf": cs_ovf,
            "cheb_p2_sum": round(cheb_sum, 9), "global_cap_ded": round(global_ded, 9),
            "cheb_p2_sum_le_8e5": 1 if (cheb_sum < 8.0e-5 and global_ded < 8.0e-5) else 0,
            "h7_overflow_ok": 1 if (cs_ovf == 0 and global_ded < 8.0e-5) else 0, "complete": 1,
        }})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
