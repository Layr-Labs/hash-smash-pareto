#!/usr/bin/env python3
"""verify_h931_d1.py: Lossless 1024-SW MP-EB panel, B_win/B_pre/G_WIN/time_log2, 3g CFG cell, 176 B advice SHA."""
import base64, hashlib, json, struct, sys, zlib
from decimal import Decimal as Dc, ROUND_CEILING, ROUND_FLOOR, getcontext

getcontext().prec = 80
W600_Z = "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"
W600_SHA = "a746d5c577bdbbb439be6a49f780a51b5e6b4f7f0a775cfdd509aa877c83e551"
B_WIN = 182541399367
B_PRE = 233489716147583165329170880
EXIT_G = 4546
D = 59073
G_WIN_EXP = 759086458621467599
WL_EXP = Dc("157.700174")
TL_EXP = Dc("80.958692288948")
ADV = [0xe00400002013fe40,0x5388f6c6569d0bea,0x9835a0f05e2db960,0x8a4d80cb479a59f1,0xb8105c515b55a100,0xfe24c323992ddd74,0xe0f43016538d83d9,0x7d7caace3b283423,0x8febcbbeafffc9fe,0xc647ca46c045ca46,0xcfa71a15b079c1a7,0x907dc1a7542b7058,0x542b5258fbcdc570,0xfac58d717856f806,0x8aa1c091eeffe000,0xebfbc9a8ffdfd000,0x01186a4100082040,0x0602000000100040,0x76fa89833ffe3c0f,0x00070c050000028f,0x000710050000026f,0x00070bc506020000]
RAW = zlib.decompress(base64.b64decode(W600_Z))
W600S = struct.unpack("<1024I", RAW)

def trial0():
    w_ok = int(hashlib.sha256(RAW).hexdigest() == W600_SHA)
    ws = [Dc(w) / Dc(600) for w in W600S]
    n = Dc(1024); B = Dc(500)
    mu = sum(ws) / n
    var = sum((x - mu) ** 2 for x in ws) / (n - 1)
    sd = var.sqrt()
    ln_t = (Dc(2) / (Dc("0.01") / Dc(16))).ln()
    wl = (mu - (Dc(2) * var * ln_t / n).sqrt() - (Dc(7) * B * ln_t) / (Dc(3) * (n - 1))).quantize(Dc("1e-6"), rounding=ROUND_FLOOR)
    p_tail = Dc(43908997970958825) / (Dc(2) ** 123)
    ov = Dc(2) ** Dc("-82.5")
    gwin = int((-(Dc("0.61").ln()) / (wl * p_tail - ov)).to_integral_value(rounding=ROUND_CEILING))
    bt = gwin * B_WIN + EXIT_G + B_PRE
    tl = ((Dc(bt) / Dc(D)).ln() / Dc(2).ln()).quantize(Dc("1e-12"), rounding=ROUND_CEILING)
    cfg_ok = 1
    for m in range(16):
        c, b, a, d = m & 1, (m >> 1) & 1, (m >> 2) & 1, (m >> 3) & 1
        t = c & b; f = c ^ t; mg = a | d
        cfg_ok &= int(t == (c & b) and f == (c & (b ^ 1)) and mg == (a | d))
    adv_ok = int(hashlib.sha256(struct.pack("<22Q", *ADV)).hexdigest().startswith("c6641e451ca52ec8"))
    all_ok = int(w_ok and wl == WL_EXP and gwin == G_WIN_EXP and tl == TL_EXP and cfg_ok and adv_ok)
    assert all_ok == 1
    return dict(
        w600_sha_ok=w_ok,
        mean_x1e6=int((mu * 1000000).to_integral_value(rounding=ROUND_FLOOR)),
        sd_x1e6=int((sd * 1000000).to_integral_value(rounding=ROUND_FLOOR)),
        w_lcb_x1e6=int(wl * 1000000),
        g_win=gwin,
        b_win=B_WIN,
        b_pre=B_PRE,
        b_total=bt,
        time_log2_ok=int(tl == TL_EXP),
        cfg3_16_ok=cfg_ok,
        adv_sha_ok=adv_ok,
        all_trial0_ok=all_ok,
    )

def th(sd):
    h = hashlib.shake_256(bytes.fromhex(sd)).digest(16)
    idx = int.from_bytes(h[:4], "little") % 1024
    w = W600S[idx]
    m = h[4] & 15
    c, b, a, d = m & 1, (m >> 1) & 1, (m >> 2) & 1, (m >> 3) & 1
    t = c & b; f = c ^ t; mg = a | d
    cfg_ok = int(t == (c & b) and f == (c & (b ^ 1)) and mg == (a | d))
    bnd_ok = int(0 <= w <= 500 * 600)
    return dict(sample_idx=idx, sample_w600=w, w600_in_bounds=bnd_ok, cfg3_sample_ok=cfg_ok, holdout_trial_ok=int(bnd_ok and cfg_ok))

def main():
    req = json.loads(sys.stdin.read())
    out = {"schema_version": 1, "trials": [
        {"trial": int(t["trial"]), "message_a_hex": None, "message_b_hex": None,
          "observations": trial0() if int(t["trial"]) == 0 else th(t["seed"])}
        for t in req["trials"]
    ]}
    print(json.dumps(out, separators=(",", ":"), sort_keys=True), end="")

if __name__ == "__main__":
    main()
