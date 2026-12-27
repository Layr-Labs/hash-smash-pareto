"""Pure-Python stdlib R44 v2 288-core 25b-CG panel digest/LCB check + paired Arm A vs runtime Arm R check (0 file reads)."""
import base64, hashlib, json, math, struct, sys, zlib

M32 = 0xFFFFFFFF; M64 = 0xFFFFFFFFFFFFFFFF; B31 = 0x80000000; EID = b"r44-v2-h6-panel-sel"
RCA = 0x0B4D133C; RCE = 0x8AA5001A; RW20 = 0x9F925B84; RW19 = 0xFD0C39AD; RW18 = 0x956A1434
DW19 = 0xEEFFE000; DW18 = 0x09FE0000; DW8 = 0x69929B1F
CXA = RAPM = 0xA2140240; CME = 0x201C2000; CVE = 0x20140000
MA19 = 0x22140240; A1_19 = 0x02000040; A2_19 = 0x20140200; ME20 = 0x00082200; E1_20 = 0x00000200; E2_20 = 0x00082000; ME19 = 0x20040200; DE18 = 0x7FFFFE00
C0M = 0x58A91495; C0V = 0x50081084; C2M = 0x50A11494; C2V = 0x40001084; C4V = 0x40000200
DEN = float(1 << 35); SG_REF = 190464.0
R44_G_WIN = 1068248654959251475651381838438465536; LAM_LCB = 0.590000
EXP_PANEL_SHA = "864ed69918e8be8ee8cb7731305b869a44501f701cf549cab085fc58005cd74c"
PANEL_B64 = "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"
FAC = float(R44_G_WIN) * float(1 << 52) * (SG_REF * 0.125) / (2.0 ** 160)
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193)
K44 = tuple(int((p ** (1 / 3) % 1) * (1 << 32)) for p in _P)
COH = (0x202612274419C001, 0x202612274419C102, 0x202612274419C203)
BWL8 = (4639714, 3030130512, 2217295640, 102221318, 1036702868, 1076093107, 259501196, 2152533449)
_s0 = lambda x: (((x >> 7) | (x << 25)) ^ ((x >> 18) | (x << 14)) ^ (x >> 3)) & M32
_s1 = lambda x: (((x >> 17) | (x << 15)) ^ ((x >> 19) | (x << 13)) ^ (x >> 10)) & M32
_S0 = lambda x: (((x >> 2) | (x << 30)) ^ ((x >> 13) | (x << 19)) ^ ((x >> 22) | (x << 10))) & M32
_S1 = lambda x: (((x >> 6) | (x << 26)) ^ ((x >> 11) | (x << 21)) ^ ((x >> 25) | (x << 7))) & M32
def stp(a, b, c, d, e, f, g, h, w, k):
    t1 = (h + _S1(e) + ((e & f) ^ ((~e & M32) & g)) + k + w) & M32
    t2 = (_S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M32
    return ((t1 + t2) & M32, a, b, c, (d + t1) & M32, e, f, g)
def r64(st):
    st = (st + 0x9E3779B97F4A7C15) & M64
    z = ((st ^ (st >> 30)) * 0xBF58476D1CE4E5B9) & M64
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & M64
    return st, z ^ (z >> 31)
def _core_from_u(u):
    A19 = (u[0] & (~(CXA | C0M) & M32)) | (RAPM | C0V); db = u[1] & (~MA19 & M32); AL18 = db | A1_19; AR18 = db | A2_19
    gb = u[2] & (~(ME20 | C2M) & M32); EL19 = gb | (E1_20 | C2V); ER19 = gb | (E2_20 | C2V); hb = u[3] & (~ME19 & M32); EL18 = hb | ME19; ER18 = hb
    ER17 = u[4] | C4V; EL17 = (ER17 + DE18) & M32; AL17 = u[5]; AR17 = AL17 ^ B31
    A20 = (RCA + RW20) & M32; E20 = (RCE + RW20) & M32; a20s = (A20 - _S0(A19)) & M32
    t20L = (a20s - ((A19 & AL18) ^ (A19 & AL17) ^ (AL18 & AL17))) & M32; t20R = (a20s - ((A19 & AR18) ^ (A19 & AR17) ^ (AR18 & AR17))) & M32
    AL16 = (E20 - t20L) & M32; AR16 = (E20 - t20R) & M32
    EL16 = (t20L - _S1(EL19) - ((EL19 & EL18) ^ ((~EL19 & M32) & EL17)) - K44[20] - RW20) & M32
    ER16 = (t20R - _S1(ER19) - ((ER19 & ER18) ^ ((~ER19 & M32) & ER17)) - K44[20] - ((RW20 + B31) & M32)) & M32
    t19L = (A19 - _S0(AL18) - ((AL18 & AL17) ^ (AL18 & AL16) ^ (AL17 & AL16))) & M32; t19R = (A19 - _S0(AR18) - ((AR18 & AR17) ^ (AR18 & AR16) ^ (AR17 & AR16))) & M32
    AL15 = (EL19 - t19L) & M32; AR15 = (ER19 - t19R) & M32
    EL15 = (t19L - _S1(EL18) - ((EL18 & EL17) ^ ((~EL18 & M32) & EL16)) - K44[19] - RW19) & M32
    ER15 = (t19R - _S1(ER18) - ((ER18 & ER17) ^ ((~ER18 & M32) & ER16)) - K44[19] - ((RW19 + DW19) & M32)) & M32
    L20 = (A20, A19, AL18, AL17, E20, EL19, EL18, EL17); R20 = (A20, A19, AR18, AR17, E20, ER19, ER18, ER17)
    ck = hashlib.sha256(struct.pack("<8I", AL18, AL17, AL16, AL15, EL18, EL17, EL16, EL15)).digest()[:8]
    return L20, R20, ck, (AL16, AR16, AL15, AR15, EL16, ER16, EL15, ER15)
def _arch_core(ci):
    st = COH[ci // 96] ^ (((ci + 1) * 0x9E3779B97F4A7C15) & M64); u = []
    for _ in range(6): st, z = r64(st); u.append(z & M32)
    return _core_from_u(u)
def _rt_core(sb, ti, sl):
    st = int.from_bytes(hashlib.sha256(sb + b"H6-runtime-r44-v2" + struct.pack(">QI", ti, sl)).digest()[:8], "big")
    for ci in range(1, 65):
        u = []
        for _ in range(6): st, z = r64(st); u.append(z & M32)
        L20, R20, ck, (AL16, AR16, AL15, AR15, EL16, ER16, EL15, ER15) = _core_from_u(u)
        AL18, AL17, EL18, EL17 = L20[2], L20[3], L20[6], L20[7]
        AR18, AR17, ER18, ER17 = R20[2], R20[3], R20[6], R20[7]
        T18L = (AL18 - _S0(AL17) - ((AL17 & AL16) ^ (AL17 & AL15) ^ (AL16 & AL15))) & M32
        T18R = (AR18 - _S0(AR17) - ((AR17 & AR16) ^ (AR17 & AR15) ^ (AR16 & AR15))) & M32
        AL14 = (EL18 - T18L) & M32; AR14 = (ER18 - T18R) & M32
        EL14 = (T18L - _S1(EL17) - ((EL17 & EL16) ^ ((~EL17 & M32) & EL15)) - K44[18] - RW18) & M32
        ER14 = (T18R - _S1(ER17) - ((ER17 & ER16) ^ ((~ER17 & M32) & ER15)) - K44[18] - DW18 - RW18) & M32
        if (((AL14 - AR14) ^ (EL14 - ER14)) & 0xF) == 0:
            return ci, 0, L20, R20, ck
    return 64, 1, None, None, None
def _eval_out(sb, ti, sl, L20, R20, ck, nd):
    st = int.from_bytes(hashlib.sha256(sb + b"H6-outcome-r44-v2" + struct.pack(">QI", ti, sl) + ck).digest()[:8], "big")
    g8 = t8 = fail = 0
    for _ in range(nd):
        L = L20; R = R20; W = [0] * 8 + list(BWL8) + [0] * 28
        for k in range(8): st, z = r64(st); W[k] = z & M32
        for t in range(16, 44): W[t] = (_s1(W[t - 2]) + W[t - 7] + _s0(W[t - 15]) + W[t - 16]) & M32
        L21 = stp(*L, W[21], K44[21]); R21 = stp(*R, W[21], K44[21])
        if ((L21[0] - R21[0]) & M32) != B31 or L21[4] != R21[4]: fail += 1
        L = L21; R = R21
        for r in range(22, 29): L = stp(*L, W[r], K44[r]); R = stp(*R, W[r], K44[r])
        if (((L[0] ^ R[0]) | (L[4] ^ R[4])) & 0xFF) == 0: t8 += 1
        L = stp(*L, W[29], K44[29]); R = stp(*R, (W[29] + B31) & M32, K44[29])
        for r in range(30, 44): L = stp(*L, W[r], K44[r]); R = stp(*R, W[r], K44[r])
        if ((L[0] ^ R[0]) & 0xFF) == 0: g8 += 1
    return g8, t8, fail
def eval_panel():
    raw = zlib.decompress(base64.b64decode(PANEL_B64))
    prows = [struct.unpack_from("<IHHHH", raw, 12 * i) for i in range(288)]
    cl = []; g1s = []; cb = [[], [], []]; cg = [[], [], []]; tr44 = tf29 = 0; rs = []
    for ci, (sg64, pr, pf29, fr, ff29) in enumerate(prows):
        coh = ci // 96; Rc = sg64 / SG_REF; pfl = fr / DEN; pr_ = Rc * pfl
        gi = 1.0 - math.exp(-FAC * pr_); tr44 += fr; tf29 += ff29; rs.append(Rc)
        cl.append(json.dumps({"core": ci, "cohort": coh, "valid_w19": 64, "sum_sg_64": sg64, "R_core": round(Rc, 8),
                              "pin_r44": pr, "pin_f29": pf29, "fl_r44": fr, "fl_f29": ff29,
                              "fl_p": round(pfl, 16), "prod_i": round(pr_, 16)}, separators=(",", ":")))
        g1s.append(gi); cb[coh].append(-math.log2(pr_)); cg[coh].append(gi)
    pdok = int(hashlib.sha256(("\n".join(cl) + "\n").encode()).hexdigest() == EXP_PANEL_SHA)
    pcore = 1.0 - math.exp(-LAM_LCB)
    d99 = 1.0 - 0.01 ** (1.0 / 288.0); d99c = 1.0 - 0.01 ** (1.0 / 96.0); l200 = math.log(200.0)
    pos = pcore * (1.0 - d99) * min(g1s) - 5e-5
    qcs = [(1.0 - d99c) * min(c) for c in cg]
    pstrat = pcore * (sum(qcs) / 3.0) - 5e-5
    cmin = pcore * min(qcs) - 5e-5
    gm = sum(g1s) / 288.0; gv = sum((x - gm) ** 2 for x in g1s) / 287.0
    peb = pcore * max(0.0, gm - (math.sqrt(2.0 * gv * l200 / 288.0) + 7.0 * l200 / (3.0 * 287.0))) - 5e-5
    ms = [sum(c) / 96.0 for c in cb]; vs = [sum((x - ms[i]) ** 2 for x in cb[i]) / 95.0 for i in range(3)]; mg = sum(ms) / 3.0
    af = (sum(96.0 * (m - mg) ** 2 for m in ms) / 2.0) / (sum(95.0 * v for v in vs) / 285.0)
    t90 = max(abs(ms[i] - ms[j]) + 1.652913 * math.sqrt((vs[i] + vs[j]) / 96.0) for i in range(3) for j in range(i + 1, 3))
    return (288 if pdok else 0), pdok, round(pos, 6), round(pstrat, 6), round(peb, 6), round(cmin, 6), round(af, 6), round(t90, 6), round(tf29 / float(tr44), 6), round(sum(rs) / 288.0, 6)
def main():
    pl = json.loads(sys.stdin.read()); pok, pdok, pos, pstrat, peb, cmin, af, t90, f29r, rmean = eval_panel(); out = []
    for tr in pl.get("trials", []):
        ti = int(tr.get("trial", tr.get("trial_index", 0))); sb = bytes.fromhex(str(tr["seed"]))
        ag8 = at8 = ad = rg8 = rt8 = rd = rc = rn = fl = 0
        for sl in (0, 1):
            aid = int.from_bytes(hashlib.sha256(sb + b"H6-archive-r44-v2" + struct.pack(">QI", ti, sl)).digest()[:8], "big") % 288
            L20, R20, ck, _ = _arch_core(aid); g8, t8, f0 = _eval_out(sb, ti, sl, L20, R20, ck, 16); ad += 16; ag8 += g8; at8 += t8; fl += f0
            c1, nc, rL, rR, rck = _rt_core(sb, ti, sl); rc += c1; rn += nc
            if not nc:
                g8, t8, f1 = _eval_out(sb, ti, sl, rL, rR, rck, 16); rd += 16; rg8 += g8; rt8 += t8; fl += f1
        if ti == 0:
            obs = {"prov_ok": pok, "panel_digest_ok": pdok, "p_os99_288": pos, "p_os99_strat": pstrat, "p_eb99_bg1": peb, "coh_min_p_os99": cmin, "anova_F": af, "tost90_b": t90, "f29_given_44r": f29r, "R_mean": rmean, "a_g8": ag8, "r_g8": rg8, "r_nocore": rn, "fail_cnt": fl}
        else:
            obs = {"a_draws": ad, "a_g8": ag8, "a_tail8": at8, "r_cands": rc, "r_nocore": rn, "r_draws": rd, "r_g8": rg8, "r_tail8": rt8, "fail_cnt": fl}
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")
if __name__ == "__main__":
    main()
