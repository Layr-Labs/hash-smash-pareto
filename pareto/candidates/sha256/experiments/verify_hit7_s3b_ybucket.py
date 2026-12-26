#!/usr/bin/env python3
"""Self-contained stdlib verifier for Hit7 S3b Y-bucketed circuit & Gray24 traversal."""

import json
import sys

M = 0xFFFFFFFF
F0_BASE = 0x06FA8983
Y_BASE = F0_BASE >> 6
BZ, BB, YT, NVY = 0x11002400, 6, 30, 25
S3B_GUESSES = ((1, 27), (0, 27), (0, 29), (1, 10), (1, 24))
S3B_MSK = 0x70F
RAD = (2, 3, 2, 2, 2)
STR = (0x80, 0x1000, 0x20000, 0x800000, 0x70000000)


def build_f48() -> list[int]:
    coords, dirs = [0] * 5, [1] * 5
    out = []
    while True:
        v = F0_BASE
        for c, s in zip(coords, STR):
            v = (v + c * s) & M
        out.append(v)
        p = 4
        while p >= 0:
            nc = coords[p] + dirs[p]
            if 0 <= nc < RAD[p]:
                coords[p] = nc
                break
            dirs[p] = -dirs[p]
            p -= 1
        if p < 0:
            break
    return out


def build_s3b_circuit() -> dict:
    s0r = [(1 << ((b + 7) & 31)) | (1 << ((b + 18) & 31)) | ((1 << (b + 3)) if b + 3 < 32 else 0) for b in range(32)]
    ieqs = (
        [(s0r[b], 0) for b in range(32) if (BZ >> b) & 1]
        + [(s0r[2] ^ s0r[30], 0), (s0r[0] ^ s0r[11], 0), (s0r[3] ^ s0r[20], 1)]
        + [(s0r[b] ^ (1 << b), 0) for b in range(BB)]
    )
    gates: list[tuple[tuple[int, int], tuple[int, int]]] = []
    gmap: dict[tuple[tuple[int, int], tuple[int, int]], int] = {}

    def mka(a, b):
        if a[0] == 0:
            return b if a[1] else (0, 0)
        if b[0] == 0:
            return a if b[1] else (0, 0)
        if a[0] == b[0]:
            return a if a[1] == b[1] else (0, 0)
        if b < a:
            a, b = b, a
        gid = gmap.get((a, b))
        if gid is None:
            gid = len(gates)
            gates.append((a, b))
            gmap[(a, b)] = gid
        return (1 << (NVY + gid), 0)

    def mko(a, b):
        r = mka((a[0], a[1] ^ 1), (b[0], b[1] ^ 1))
        return (r[0], r[1] ^ 1)

    def mkm(u, c, y):
        if u[0] == 0:
            return mko(c, y) if u[1] else mka(c, y)
        if c[0] == 0:
            return mko(u, y) if c[1] else mka(u, y)
        if y[0] == 0:
            return mko(u, c) if y[1] else mka(u, c)
        t = mka((y[0] ^ u[0], y[1] ^ u[1]), (y[0] ^ c[0], y[1] ^ c[1]))
        return (y[0] ^ t[0], y[1] ^ t[1])

    def add(st, m, r=(0, 0), rec=False):
        bm, br = st[0], st[1]
        while m:
            h = m.bit_length() - 1
            if bm[h]:
                m ^= bm[h]
                r = (r[0] ^ br[h][0], r[1] ^ br[h][1])
            else:
                bm[h] = m
                br[h] = r
                return True
        if rec and (r[0] or r[1]):
            st[5].append(r)
        return False

    def ev(st, m):
        bm, br = st[0], st[1]
        rm = rc = 0
        while m:
            h = m.bit_length() - 1
            if bm[h]:
                m ^= bm[h]
                rm ^= br[h][0]
                rc ^= br[h][1]
            else:
                return None
        return (rm, rc)

    def prop(st):
        chg = True
        while chg:
            chg = False
            ck, cu, cv = st[2], st[3], st[4]
            for b in range(BB, YT + 1):
                if not ((ck >> b) & 1):
                    continue
                yb = (1 << (b - BB), 0)
                if not ((cu >> b) & 1):
                    cu |= 1 << b
                    if add(st, s0r[b] ^ (1 << b), (yb[0] ^ cv[b][0], yb[1] ^ cv[b][1]), True):
                        chg = True
                if b < YT and not ((ck >> (b + 1)) & 1):
                    if (BZ >> b) & 1:
                        cv[b + 1] = mko(yb, cv[b])
                        ck |= 1 << (b + 1)
                        chg = True
                    elif (uv := ev(st, 1 << b)) is not None:
                        cv[b + 1] = mkm(uv, cv[b], yb)
                        ck |= 1 << (b + 1)
                        chg = True
                    elif (uv := ev(st, s0r[b])) is not None:
                        cv[b + 1] = mkm((uv[0] ^ yb[0] ^ cv[b][0], uv[1] ^ yb[1] ^ cv[b][1]), cv[b], yb)
                        ck |= 1 << (b + 1)
                        chg = True
            for b in range(BB + 1, YT + 1):
                if not ((ck >> b) & 1) and (l := ev(st, s0r[b] ^ (1 << b))) is not None:
                    cv[b] = (l[0] ^ (1 << (b - BB)), l[1])
                    ck |= 1 << b
                    cu |= 1 << b
                    chg = True
            st[2], st[3] = ck, cu

    base = [[0] * 32, [(0, 0)] * 32, 1 << BB, 0, [(0, 0)] * 32, []]
    for m, rhs in ieqs:
        add(base, m, (0, rhs), False)
    prop(base)

    brc = []
    for bm in range(32):
        st = [base[0][:], base[1][:], base[2], base[3], base[4][:], base[5][:]]
        for d, (ty, bit) in enumerate(S3B_GUESSES):
            v = (bm >> d) & 1
            if ty:
                st[2] |= 1 << bit
                st[4][bit] = (0, v)
            else:
                add(st, 1 << bit, (0, v), True)
            prop(st)
        for b in range(BB, YT):
            yb = (1 << (b - BB), 0)
            p = mko(yb, st[4][b]) if ((BZ >> b) & 1) else mkm(ev(st, 1 << b), st[4][b], yb)
            df = (p[0] ^ st[4][b + 1][0], p[1] ^ st[4][b + 1][1])
            if df[0] or df[1]:
                st[5].append(df)
        if len(st[5]) != 11:
            raise AssertionError("branch check count != 11")
        brc.append(st[5])

    act = 0
    for ci in range(11):
        if (S3B_MSK >> ci) & 1:
            for bm in range(32):
                act |= brc[bm][ci][0] >> NVY
    for gi in range(len(gates) - 1, -1, -1):
        if (act >> gi) & 1:
            act |= (gates[gi][0][0] >> NVY) | (gates[gi][1][0] >> NVY)

    active_gids = [gi for gi in range(len(gates)) if (act >> gi) & 1]
    xrows = {lf[0] for gi in active_gids for lf in gates[gi] if lf[0].bit_count() >= 2}
    xrows |= {
        brc[bm][ci][0]
        for bm in range(32) for ci in range(11)
        if ((S3B_MSK >> ci) & 1) and brc[bm][ci][0].bit_count() >= 2
    }
    n_and, n_xor, n_or = len(active_gids), len(xrows), 32 * (S3B_MSK.bit_count() - 1) + 31
    if (n_and, n_xor, n_or) != (403, 792, 223):
        raise AssertionError((n_and, n_xor, n_or))

    def mb(m: int) -> tuple[int, ...]:
        r = []
        while m:
            lb = m & -m
            r.append(lb.bit_length() - 1)
            m ^= lb
        return tuple(r)

    g2s = {gi: NVY + idx for idx, gi in enumerate(active_gids)}
    remap = lambda m: tuple(b if b < NVY else g2s[b - NVY] for b in mb(m))
    c_gates = [(remap(gates[gi][0][0]), gates[gi][0][1], remap(gates[gi][1][0]), gates[gi][1][1]) for gi in active_gids]
    c_brc = [
        [(remap(brc[bm][ci][0]), brc[bm][ci][1]) for ci in range(11) if (S3B_MSK >> ci) & 1]
        for bm in range(32)
    ]
    return {"n_and": n_and, "n_xor": n_xor, "n_or": n_or, "total": n_and + n_xor + n_or, "gates": c_gates, "branches": c_brc}


def s15_gray24_next(yh: int, st: int, yhi_mask: int = 0xFFFFF) -> int:
    if (st & 1) == 0:
        return (yh - (0xE0000 if (st & 2) == 0 else 0x20000)) & yhi_mask
    if (st & 2) == 0:
        return (yh - (0x1000 if (st & 4) == 0 else 0xFF000)) & yhi_mask
    if (st & 4) == 0:
        return (yh - (0xFFFC0 if (st & 8) != 0 else 0x40)) & yhi_mask
    return (yh - 0x2) & yhi_mask


def s15_gray24_rev(yh: int, st: int, yhi_mask: int = 0xFFFFF) -> int:
    if (st & 1) == 0:
        return (yh + (0x20000 if (st & 2) == 0 else 0xE0000)) & yhi_mask
    if (st & 2) == 0:
        return (yh + (0xFF000 if (st & 4) == 0 else 0x1000)) & yhi_mask
    if (st & 4) == 0:
        return (yh + (0xFFFC0 if (st & 8) != 0 else 0x40)) & yhi_mask
    return (yh + 0x2) & yhi_mask


def count_live_branches_k5(s3b: dict) -> list[int]:
    counts = []
    for ylo in range(32):
        live = 0
        for br in s3b["branches"]:
            vals = {i: (ylo >> i) & 1 for i in range(5)}
            for gi, (ba, ca, bb, cb) in enumerate(s3b["gates"]):
                va = ca if all(j in vals for j in ba) else None
                if va is not None:
                    for j in ba:
                        va ^= vals[j]
                vb = cb if all(j in vals for j in bb) else None
                if vb is not None:
                    for j in bb:
                        vb ^= vals[j]
                if va == 0 or vb == 0:
                    vals[NVY + gi] = 0
                elif va == 1 and vb is not None:
                    vals[NVY + gi] = vb
                elif vb == 1 and va is not None:
                    vals[NVY + gi] = va
            killed = False
            for mask, rhs in br:
                if all(j in vals for j in mask):
                    v = rhs
                    for j in mask:
                        v ^= vals[j]
                    if v:
                        killed = True
                        break
            if not killed:
                live += 1
        counts.append(live)
    return counts


def verify_gray24_and_borrow(f48: list[int]) -> tuple[int, int, int]:
    if len(f48) != 48 or len({x & 0x7FFFFFFF for x in f48}) != 48:
        raise AssertionError("F0_48_all mismatch")
    lo183 = sum(1 for x in f48 if (x & 0x7FF) == 0x183)
    lo203 = sum(1 for x in f48 if (x & 0x7FF) == 0x203)
    if lo183 != 24 or lo203 != 24:
        raise AssertionError((lo183, lo203))
    y0_lo5 = Y_BASE & 0x1F
    lo5_183 = {(x >> 6) & 0x1F for x in f48 if (x & 0x7FF) == 0x183}
    lo5_203 = {(x >> 6) & 0x1F for x in f48 if (x & 0x7FF) == 0x203}
    if any((x & 0x3F) != 3 for x in f48) or lo5_183 != {y0_lo5} or lo5_203 != {(y0_lo5 + 2) & 0x1F}:
        raise AssertionError(f"Y0..Y4 invariance broken: {lo5_183} {lo5_203}")
    # Half0/half1 mirror: f48[24..47] == f48[23..0] + 0x80
    for i in range(24):
        if f48[24 + i] != ((f48[23 - i] + 0x80) & M):
            raise AssertionError("half0/half1 symmetry broken")
    # Verify exact traversal for all 32 starting buckets b in 0..31 and borrow (b < 2)
    borrow_hits = 0
    for b in range(32):
        xv = (((Y_BASE + ((0x12345 << 5) | b)) << 6) | 3) & M
        y0 = ((xv >> 6) - Y_BASE) & 0x1FFFFFF
        if (y0 & 0x1F) != b:
            raise AssertionError("bucket mapping mismatch")
        yh = y0 >> 5
        visited = []
        for st in range(24):
            visited.append(((yh << 5) | b) & 0x1FFFFFF)
            if st < 23:
                yh = s15_gray24_next(yh, st)
            elif b < 2:
                yh = (yh - 1) & 0xFFFFF
                borrow_hits += 1
        b2 = (b - 2) & 0x1F
        for st in range(24):
            visited.append(((yh << 5) | b2) & 0x1FFFFFF)
            if st < 23:
                yh = s15_gray24_rev(yh, st)
        expected = [((xv - f) >> 6) & 0x1FFFFFF for f in f48]
        if visited != expected or len(set(visited)) != 48:
            raise AssertionError(f"Gray24 traversal mismatch for b={b}")
    # Cross-check ref_f0 deltas match s15_gray24_next/rev directly
    for st in range(23):
        d_fwd = ((f48[st + 1] - f48[st]) >> 11) & 0xFFFFF
        d_rev = ((f48[23 - st] - f48[22 - st]) >> 11) & 0xFFFFF
        if s15_gray24_next(0, st) != ((-d_fwd) & 0xFFFFF) or s15_gray24_rev(0, st) != d_rev:
            raise AssertionError(f"Gray24 delta mismatch st={st}")
    return len(f48), lo183, borrow_hits


def main() -> int:
    req = json.load(sys.stdin)
    f48 = build_f48()
    s3b = build_s3b_circuit()
    live = count_live_branches_k5(s3b)
    if set(live) != {24}:
        raise AssertionError(f"expected all 32 buckets -> 24 live branches, got {sorted(set(live))}")
    n_f48, lo183, borrow_hits = verify_gray24_and_borrow(f48)

    obs0 = {
        "s3b_and": s3b["n_and"],
        "s3b_xor_rows": s3b["n_xor"],
        "s3b_or": s3b["n_or"],
        "s3b_total_ops": s3b["total"],
        "s3b_msk": S3B_MSK,
        "f48_cosets": n_f48,
        "f48_lo183": lo183,
        "f48_lo203": n_f48 - lo183,
        "y0_y4_invariant_all48": True,
        "k5_buckets": 32,
        "k5_live_min": min(live),
        "k5_live_max": max(live),
        "gray24_buckets_ok": 32,
        "borrow_b_lt_2_hits": borrow_hits,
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
