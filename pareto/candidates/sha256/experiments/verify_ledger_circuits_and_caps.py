import json

def oe_sort_ces(N):
    c = 0; p = 1
    while p < N:
        blk = p << 1
        c += (N // blk) * p
        k = p >> 1
        while k > 0:
            c += (N // blk) * len(range(k, blk-k, k<<1)) * k
            k >>= 1
        p <<= 1
    return c

def oe_merge_ces(A, B):
    c = B; tot = A + B; k = A >> 1
    while k > 0:
        lim = tot - k; s = k
        while s < lim:
            c += min(k, lim - s); s += k << 1
        k >>= 1
    return c

r38_32 = 54 + 64 + 96 + 32 + 64 + 64 + (63 + 157 + 157 + 152 + 154 + 149 + 144)
a3a_64 = 87 + 327 + 24067 + 73344 + 69504 + 513408 + 912384 + 137984 + 96256 + 64 * (r38_32 + 3)
ce_d = 32 + (1 + 31*3) + 31*3 + 2 + 16*3
ce_m = 32 + (1 + 31*3) + 31*3 + 2
w32_ab7 = 2*127 + 3*32*128
w16_ab7 = 2*127 + 3*16*128
r256_ab13 = 3*256*8191
w256_ab13 = 2*8191 + 3*256*8192
srt_ces = oe_sort_ces(4096)
mrg_ces = oe_merge_ces(4096, 2560)
obs = {
    "r38_32b_lane_g": r38_32,
    "a3a_32b_64_g": a3a_64,
    "ce_draw_32b_bi16_g": ce_d,
    "ce_mrg_32b_g": ce_m,
    "oe_sort_4096_ces": srt_ces,
    "oe_merge_4096_2560_ces": mrg_ces,
    "ab7_w32_g": w32_ab7,
    "ab7_w16_g": w16_ab7,
    "ab13_r256_g": r256_ab13,
    "ab13_w256_g": w256_ab13,
    "oe_ctrl_unit_g": (2 + 13*5 + 2) + (2 + 14*4),
    "adj_a32_unit_g": 32 + 31,
}
import sys as _sys
_req = json.loads(_sys.stdin.read() or "{}")
_trs = _req.get("trials") or [{"trial": 0}]
_out = [{"trial": int(_t.get("trial", _i)), "message_a_hex": None, "message_b_hex": None, "observations": obs} for _i, _t in enumerate(_trs)]
_sys.stdout.write(json.dumps({"schema_version": 1, "trials": _out}, separators=(",", ":")) + "\n")
