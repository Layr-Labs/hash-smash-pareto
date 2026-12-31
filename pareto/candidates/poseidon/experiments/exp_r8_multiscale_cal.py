"""Multi-scale calibration and 10-bit bypass-line walk for Orchard Poseidon r = 8.

Pure Python stdlib, deterministic from per-trial seeds.
1. Checks symmetric pairs (c + s_k, c - s_k) along the pinned r = 8 BBLP two-round bypass
   line L(W) for 10-bit digest-XOR agreement (mask ff0300..., up to 64 offsets/trial),
   distinct from exp_r8_probe.py's 8-bit mask (ff0000...).
2. Runs multi-scale finite-degree Pallas F_p H-ONE odd-part QR-root counts via
   deg(gcd(f, X^{(p-1)/2} - 1)) across deg = 16 (n=32, t=0..31), deg = 64 (n=6, t=32..37),
   and deg = 256 (n=1, t=38).
3. Runs multi-scale H-NORMAL Euclidean quotient-degree normality checks with 2,048 quotient
   steps per degree across deg = 64 (n=32), deg = 128 (n=16), deg = 256 (n=8), and
   deg = 512 (n=4), plus instrumented 3-row hgcd3 batch-width checks (min and max) across
   deg = 60, 124, 252, 508 (t=200..203).

Full r = 8 (2^39) collisions and full-scale j = 8..29 Stage D trees cannot execute inside a
20 s single-CPU container; this program tests intermediate-degree scaling directly without
extrapolating beyond measured degrees.
"""
import hashlib
import json
import sys

R = 8
P = 28948022309329048855892746252171976963363056481941560715954676764349967630337
HALF_P = (P - 1) // 2
INV5 = pow(5, -1, P - 1)
PINNED_CONSTANTS_SHA256 = "8284de095dc24e7e6c17a4c7afbae4cf48fac5d0d67f16d4a65463b703b8ac20"
MDS = ((4844513277385895547578596669280046666372576567380472439333234012806535256931, 22420227485671588580194914215361958133919537309433003325602272145024023440222, 3505906565384614297249013623188452104971681200991017471148427242055139865693), (15918204248318370126242808206081613758525089148509539575126649371340283647612, 17094040714843518372934853765548613673798971581804674915582475057795168500270, 15812769689003694604229247543370933348074043003262912834067271177893884949626), (20880359470746774736726481852287259022559450533689220298394450009637377072100, 13164192954509875252051728398669721690665762613581286296450591265062029506148, 27123552791154096240274588421608257979835967097480491934880175221940903501553))
RC = ((24448666467656506447555018649749346340705294023832615387641453784702583464707, 19752610610343814834081989345964253902282700341539483876504601969121084774539, 9520793415506326549109545537894287560752519598132096386048093015534488804808), (22814234098357034097599682726494820560934925862581927123816510593532324971186, 3277621627834606517208177071759088097855048183641615082769528872043050020787, 19087113294497892618475669593723876605785307026981218038380435259594863105240), (17645770319151120318035258350885823104235488352935695302274836429012504407725, 17990728141399065004015538797609951295983853332644474801890158217822768128628, 12607949331462269429981198199999740921418125994747028428126661151190418292729), (10025233623562179533044093426455032352895184661359005809314430689113735312874, 20398677688057466110325934731430812468657996794663167456321709689030080949228, 1944662263588038198375346521900053780907777056656211622999059135594196413076), (12995068374816903282074967132431954020410301768622808407703775963080983755183, 13278128079226679628648689279705910775020794457648431336050464485837924986341, 21081768833381902942114733002158882075348844281359283013642620389621494952015), (20751788049060260683191405008569080723662271828149227137187075968560831545739, 20820291785607398388900832350860967875629907105847554413318238165275470374689, 6971878585215744613467847324629115462668098071102846520957717612260531709386), (21120353743307986506720883740380468652053382764895882204680310593048134053982, 7853308243263055176258751393326645428041138029306706980470113526802326214700, 17545076036297840030021082424260289805456380863517895917265467158332801090765), (10740853637774754893036062076749871837371049036966225040269105665447180116170, 24290796201833228559129233924595614281891670608675107544294264860003803501509, 26722678647461522072509896114724736555938247563993442152746954157222882824350), (20252491387019425681551488261397157776479297799360691728406809731508542196845, 17070806525931584028449131949070191143344166668070820337429561524629464200550, 25856554324149146992239414502939942208580094928192925471532421030223074525051), (17714998974036855356530338446243137421735047395517260588250413348153258772076, 20515196301761603016197694845695272699608637099106794944737311528118558777570, 10100400556460905874275078234698187530913105549037797180493988678937053918124), (12242010394227909997626655999345208835040087302065045201635069094289920778463, 6838505804652359252670794375725267665530548946030641535297433541475260948424, 21345718918993308853491352363460625447157796362108157527364130872100101143328), (26397988737034501095129796920971941795766209722106383463197090306632188634870, 27893799443241349360688137159923920340185830261519093384488134540544971987330, 3102550735908358465878301372253437950829524988677083749179431098369388780259), (14208077709653152576841535200264358604844030042569180148450778253177366213038, 17404251520994154628897967471980527092387984975079991099027235894949616611113, 5685704668935739599101269971868426005263681862356888241661099746461622824805), (10525705667981151677726225938641903054268332042572601787498355362657846169847, 18782007581393284513334461675047571323341143474934194143087392630456744024351, 7818013003062662844293934420454855287738206472293920123289250996786447770512), (1301953240918446347861410851431097928541001138247297774626570968657360739605, 5898870366720653868941412819325880756051731723437734295811301599230037087415, 8855813355851426594436187042951515771763966152438640837670095938720617072984), (18548225081836185320736208702757576460786244286058884118792650561644243150517, 14531061880258360407839061516610491170587500640846121371006109266519432232391, 26478650004402903178047977963783244343981356179413342953452391396292365740114))

_SB = 65  # 520 bits > 2 * 254 + 9 (exact non-overflowing Kronecker stride for deg <= 512)
_INV2 = (P + 1) // 2

def inv_mod(a):
    return pow(a % P, P - 2, P)

def mat_vec(M, v):
    return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]

def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]

def inv_2x2(B):
    d = (B[0][0] * B[1][1] - B[0][1] * B[1][0]) % P
    iv = inv_mod(d)
    return [[(B[1][1] * iv) % P, (-B[0][1] * iv) % P], [(-B[1][0] * iv) % P, (B[0][0] * iv) % P]]

def build_program():
    c0, c1 = RC[0], RC[1]
    C0 = pow((1 << 65) + c0[2], 5, P)
    A0 = [MDS[j][0] for j in range(3)]
    B0 = [MDS[j][1] for j in range(3)]
    K0 = [(MDS[j][2] * C0 + c1[j]) % P for j in range(3)]
    det = (A0[1] * B0[2] - A0[2] * B0[1]) % P
    inv_det = inv_mod(det)
    U0 = ((-K0[1]) * B0[2] - (-K0[2]) * B0[1]) * inv_det % P
    V0 = (A0[1] * (-K0[2]) - A0[2] * (-K0[1])) * inv_det % P
    du, dv = B0[0] % P, (-A0[0]) % P
    const_val = (A0[0] * U0 + B0[0] * V0 + K0[0]) % P
    d1 = (A0[1] * du + B0[1] * dv) % P
    d2 = (A0[2] * du + B0[2] * dv) % P
    st_c = mat_vec(MDS, [pow(const_val, 5, P), 0, 0])
    st_w = mat_vec(MDS, [0, pow(d1, 5, P), pow(d2, 5, P)])

    rc_partial_0 = []
    carry = [0, 0, 0]
    for idx in range(4, 4 + R):
        rc = [(RC[idx][j] + carry[j]) % P for j in range(3)]
        rc_partial_0.append(rc[0])
        carry = mat_vec(MDS, [0, rc[1], rc[2]])
    rc_60_eff = [(RC[4 + R][j] + carry[j]) % P for j in range(3)]

    M_curr = [list(row) for row in MDS]
    sparse = [None] * R
    for k in range(R - 1, -1, -1):
        M_hat_2 = [[M_curr[1][1], M_curr[1][2]], [M_curr[2][1], M_curr[2][2]]]
        M_hat_inv = inv_2x2(M_hat_2)
        m00, v0, v1 = M_curr[0][0], M_curr[1][0], M_curr[2][0]
        w0 = (M_curr[0][1] * M_hat_inv[0][0] + M_curr[0][2] * M_hat_inv[1][0]) % P
        w1 = (M_curr[0][1] * M_hat_inv[0][1] + M_curr[0][2] * M_hat_inv[1][1]) % P
        sparse[k] = (m00, w0, w1, v0, v1)
        M_hat_3 = [[1, 0, 0], [0, M_hat_2[0][0], M_hat_2[0][1]], [0, M_hat_2[1][0], M_hat_2[1][1]]]
        M_curr = mat_mul(M_hat_3, MDS)
    M_entry = M_curr

    s0_list = [1]
    for k in range(R):
        s0_list.append((sparse[k][0] * pow(s0_list[-1], 5, P)) % P)
    s1 = (s0_list[1] * inv_mod(sparse[0][1])) % P
    s2 = (s0_list[1] * inv_mod(sparse[0][2])) % P
    sp_scaled = []
    for k in range(R):
        m00, w0, w1, v0, v1 = sparse[k]
        s0_k, s0_next = s0_list[k], s0_list[k + 1]
        s0_k5 = pow(s0_k, 5, P)
        sp_scaled.append((
            (rc_partial_0[k] * inv_mod(s0_k)) % P,
            (w0 * s1 * inv_mod(s0_next)) % P,
            (w1 * s2 * inv_mod(s0_next)) % P,
            (v0 * s0_k5 * inv_mod(s1)) % P,
            (v1 * s0_k5 * inv_mod(s2)) % P,
        ))

    inv_se = [inv_mod(s0_list[0]), inv_mod(s1), inv_mod(s2)]
    M_entry_sc = [[(inv_se[i] * M_entry[i][j]) % P for j in range(3)] for i in range(3)]
    s_exit = [s0_list[R], s1, s2]
    rc_60_sc = [(rc_60_eff[j] * inv_mod(s_exit[j])) % P for j in range(3)]
    M_60_sc = [[(MDS[i][j] * pow(s_exit[j], 5, P)) % P for j in range(3)] for i in range(3)]
    r2_c = [((st_c[j] + RC[2][j]) * inv_mod(st_w[j])) % P for j in range(3)]
    M_2_sc = [[(MDS[i][j] * pow(st_w[j], 5, P)) % P for j in range(3)] for i in range(3)]

    def pull(M, rc_n, M_n):
        d = [M[i][0] for i in range(3)]
        Mp = [[(M[i][j] * inv_mod(d[i])) % P for j in range(3)] for i in range(3)]
        rcp = [(rc_n[i] * inv_mod(d[i])) % P for i in range(3)]
        Mnp = [[(M_n[rr][j] * pow(d[j], 5, P)) % P for j in range(3)] for rr in range(3)]
        return Mp, rcp, Mnp

    M_2_p, rc_3_p, M_entry_p = pull(M_2_sc, RC[3], M_entry_sc)
    M_60_p, rc_61_p, M_61_s = pull(M_60_sc, RC[5 + R], MDS)
    M_61_p, rc_62_p, M_62_s = pull(M_61_s, RC[6 + R], MDS)
    M_62_p, rc_63_p, M_63_s = pull(M_62_s, RC[7 + R], MDS)
    OUTSCALE = M_63_s[0][0]
    o1_p = (M_63_s[0][1] * inv_mod(OUTSCALE)) % P
    o2_p = (M_63_s[0][2] * inv_mod(OUTSCALE)) % P

    sp0 = sp_scaled[0]
    sp_rest = tuple(sp_scaled[1:])
    full_tail = ((rc_60_sc, M_60_p), (rc_61_p, M_61_p), (rc_62_p, M_62_p))

    def eval_digest_L(W):
        def p5(x):
            x2 = (x * x) % P
            return ((x2 * x2) % P * x) % P
        t0, t1, t2 = p5((W + r2_c[0]) % P), p5((W + r2_c[1]) % P), p5((W + r2_c[2]) % P)
        y0 = (t0 + M_2_p[0][1] * t1 + M_2_p[0][2] * t2) % P
        y1 = (t0 + M_2_p[1][1] * t1 + M_2_p[1][2] * t2) % P
        y2 = (t0 + M_2_p[2][1] * t1 + M_2_p[2][2] * t2) % P
        t0, t1, t2 = p5((y0 + rc_3_p[0]) % P), p5((y1 + rc_3_p[1]) % P), p5((y2 + rc_3_p[2]) % P)
        y0 = (M_entry_p[0][0] * t0 + M_entry_p[0][1] * t1 + M_entry_p[0][2] * t2) % P
        y1 = (M_entry_p[1][0] * t0 + M_entry_p[1][1] * t1 + M_entry_p[1][2] * t2) % P
        y2 = (M_entry_p[2][0] * t0 + M_entry_p[2][1] * t1 + M_entry_p[2][2] * t2) % P
        t = p5((y0 + sp0[0]) % P)
        y0, y1, y2 = (t + y1 + y2) % P, (sp0[3] * t + y1) % P, (sp0[4] * t + y2) % P
        for ck, w0, w1, v0, v1 in sp_rest:
            t = p5((y0 + ck) % P)
            y0, y1, y2 = (t + w0 * y1 + w1 * y2) % P, (v0 * t + y1) % P, (v1 * t + y2) % P
        for rc_r, M_r in full_tail:
            t0, t1, t2 = p5((y0 + rc_r[0]) % P), p5((y1 + rc_r[1]) % P), p5((y2 + rc_r[2]) % P)
            y0 = (t0 + M_r[0][1] * t1 + M_r[0][2] * t2) % P
            y1 = (t0 + M_r[1][1] * t1 + M_r[1][2] * t2) % P
            y2 = (t0 + M_r[2][1] * t1 + M_r[2][2] * t2) % P
        t0, t1, t2 = p5((y0 + rc_63_p[0]) % P), p5((y1 + rc_63_p[1]) % P), p5((y2 + rc_63_p[2]) % P)
        return ((t0 + o1_p * t1 + o2_p * t2) * OUTSCALE) % P

    def W_to_msg_hex(W):
        tau = pow(W % P, INV5, P)
        U, V = (U0 + du * tau) % P, (V0 + dv * tau) % P
        nk, rho = (pow(U, INV5, P) - c0[0]) % P, (pow(V, INV5, P) - c0[1]) % P
        return (nk.to_bytes(32, "little") + rho.to_bytes(32, "little")).hex()

    return eval_digest_L, W_to_msg_hex

def ref_digest_int(nk, rho):
    st = [nk, rho, 1 << 65]
    for idx in range(8 + R):
        st = [(st[j] + RC[idx][j]) % P for j in range(3)]
        if idx < 4 or idx >= 4 + R:
            st = [pow(x, 5, P) for x in st]
        else:
            st[0] = pow(st[0], 5, P)
        st = [sum(MDS[i][j] * st[j] for j in range(3)) % P for i in range(3)]
    return st[0]

def _verify_pinned_constants():
    blob = json.dumps({"P": P, "MDS": MDS, "RC": RC}, separators=(",", ":")).encode()
    if hashlib.sha256(blob).hexdigest() != PINNED_CONSTANTS_SHA256:
        raise AssertionError("Pinned Orchard Pallas constants digest mismatch")

def _ptrim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a

def _pdeg(a):
    a = _ptrim(a)
    return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1

def _padd(a, b):
    return _ptrim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])

def _pack_bytes(a):
    return int.from_bytes(b"".join((c % P).to_bytes(_SB, "little") for c in a), "little")

def _unpack_range(xp, total_len, lo, hi):
    buf = xp.to_bytes(total_len * _SB, "little")
    fb = int.from_bytes
    return [fb(buf[i * _SB:(i + 1) * _SB], "little") % P for i in range(lo, hi)]

def _kmul(a, b):
    a, b = _ptrim(a), _ptrim(b)
    la, lb = len(a), len(b)
    if (la == 1 and a[0] == 0) or (lb == 1 and b[0] == 0):
        return [0]
    if la * lb <= 196:
        o = [0] * (la + lb - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    o[i + j] += x * y
        return _ptrim([v % P for v in o])
    xp = _pack_bytes(a) * _pack_bytes(b)
    return _ptrim(_unpack_range(xp, la + lb - 1, 0, la + lb - 1))

def _pdivmod(a, b):
    a, b = _ptrim(a[:]), _ptrim(b[:])
    db = len(b) - 1
    inv_lb = inv_mod(b[-1])
    q = [0] * max(1, len(a) - db)
    while len(a) - 1 >= db and not (len(a) == 1 and a[0] == 0):
        da = len(a) - 1
        coef = (a[-1] * inv_lb) % P
        q[da - db] = coef
        off = da - db
        for i in range(db + 1):
            a[off + i] = (a[off + i] - coef * b[i]) % P
        _ptrim(a)
    return _ptrim(q), _ptrim(a)

def _pgcd(a, b):
    a, b = _ptrim(a[:]), _ptrim(b[:])
    while not (len(b) == 1 and b[0] == 0):
        _, rr = _pdivmod(a, b)
        a, b = b, rr
    iv = inv_mod(a[-1])
    return [(x * iv) % P for x in a]

def _ppow_x_mod16(exp, mod):
    rr = [1] + [0] * 15
    for bit in bin(exp)[2:]:
        out = [0] * 31
        for i in range(16):
            ai = rr[i]
            if ai:
                out[2 * i] += ai * ai
                ai2 = ai << 1
                for j in range(i + 1, 16):
                    out[i + j] += ai2 * rr[j]
        for k in range(30, 15, -1):
            c = out[k] % P
            if c:
                off = k - 16
                for i in range(16):
                    out[off + i] -= c * mod[i]
        rr = [out[i] % P for i in range(16)]
        if bit == "1":
            top = rr[15]
            rr = [(-top * mod[0]) % P] + [(rr[i - 1] - top * mod[i]) % P for i in range(1, 16)]
    return _ptrim(rr)

def _qr_root_count(f):
    # Distinct nonzero QR roots of monic f via deg(gcd(f, X^((p-1)/2) - 1)).
    d = len(f) - 1
    if d == 16:
        xp = _ppow_x_mod16(HALF_P, f)
        xp[0] = (xp[0] - 1) % P
        return _pdeg(_pgcd(f, _ptrim(xp)))
    frev = f[::-1]
    b = [1]
    k = 1
    while k < d:
        k2 = min(d, k * 2)
        fl = frev[:k2]
        t = _unpack_range(_pack_bytes(fl) * _pack_bytes(b), len(fl) + len(b) - 1, 0, k2)
        t[0] = (2 - t[0]) % P
        for i in range(1, len(t)):
            t[i] = (-t[i]) % P
        b = _unpack_range(_pack_bytes(b) * _pack_bytes(t), len(b) + len(t) - 1, 0, k2)
        k = k2
    frev_inv_p = _pack_bytes(b + [0] * (d - len(b)))
    f_p = _pack_bytes(f[:d])
    fb = int.from_bytes
    rr = [1]
    for bit in bin(HALF_P)[2:]:
        xr = _pack_bytes(rr)
        sq = xr * xr
        n_sq = 2 * len(rr) - 1
        if n_sq > d:
            buf = sq.to_bytes(n_sq * _SB, "little")
            m = n_sq - d
            q_hi_b = b"".join(
                (fb(buf[i * _SB:(i + 1) * _SB], "little") % P).to_bytes(_SB, "little")
                for i in range(n_sq - 1, d - 1, -1)
            )
            qp = fb(q_hi_b, "little") * frev_inv_p
            qbuf = qp.to_bytes((m + d - 1) * _SB, "little")
            q_rev_b = b"".join(
                (fb(qbuf[i * _SB:(i + 1) * _SB], "little") % P).to_bytes(_SB, "little")
                for i in range(m - 1, -1, -1)
            )
            qfp = fb(q_rev_b, "little") * f_p
            qfbuf = qfp.to_bytes((m + d - 1) * _SB, "little")
            rr = [
                (fb(buf[i * _SB:(i + 1) * _SB], "little") - fb(qfbuf[i * _SB:(i + 1) * _SB], "little")) % P
                for i in range(d)
            ]
        else:
            rr = _unpack_range(sq, n_sq, 0, n_sq)
        if bit == "1":
            if len(rr) < d:
                rr = [0] + rr
            else:
                top = rr[d - 1]
                rr = [(-top * f[0]) % P] + [(rr[i - 1] - top * f[i]) % P for i in range(1, d)]
    rr[0] = (rr[0] - 1) % P
    return _pdeg(_pgcd(f, _ptrim(rr)))

def _rand_poly_monic(seed_bytes, tag, deg):
    out = []
    for k in range(deg):
        h = hashlib.sha256(seed_bytes + tag + k.to_bytes(2, "little")).digest()
        out.append(int.from_bytes(h, "little") % P)
    out.append(1)
    return out

def _euclid_normality(seed_bytes, deg):
    tag = f"ms_e{deg}".encode("ascii")
    a = _rand_poly_monic(seed_bytes, tag + b"a", deg)
    b = _rand_poly_monic(seed_bytes, tag + b"b", deg - 1)
    steps = abn = 0
    while not (len(b) == 1 and b[0] == 0):
        q, rr = _pdivmod(a, b)
        steps += 1
        if len(q) - 1 > 1:
            abn += 1
        a, b = b, rr
    return abn, steps

_STAGE_D_BATCH_MIN = {
    "apply_inv_fwd_M1_ab": 4,
    "apply_inv_inv_r0_r1": 2,
    "mat_mul_fwd_M1_M2": 4,
    "mat_mul_inv_R00_R11": 4,
    "q_mul_inv_QR1": 2,
}

def _prim_fp4():
    for b in range(2, 200):
        w = pow(b, (P - 1) // 4, P)
        if (w * w) % P == P - 1:
            return w
    raise RuntimeError("no primitive 4th root")

def _mulmod_k(a, b, M, al):
    def pm(p):
        o = [0] * M
        ap = 1
        for i, c in enumerate(p):
            rm = i % M
            if rm == 0 and i > 0:
                ap = (ap * al) % P
            o[rm] = (o[rm] + c * ap) % P
        return o
    prod = _kmul(pm(a), pm(b))
    res = [0] * M
    for k, v in enumerate(prod):
        if k >= M:
            res[k - M] = (res[k - M] + v * al) % P
        else:
            res[k] = (res[k] + v) % P
    return res

def _mul3(a, b, M, i4):
    r0, r1, r2 = _mulmod_k(a, b, M, 1), _mulmod_k(a, b, M, P - 1), _mulmod_k(a, b, M, i4)
    o = [0] * (3 * M)
    for k in range(M):
        s = ((r0[k] + r1[k]) * _INV2) % P
        c1v = ((r0[k] - r1[k]) * _INV2) % P
        d = (r2[k] - i4 * c1v) % P
        o[k] = ((s + d) * _INV2) % P
        o[M + k] = c1v
        o[2 * M + k] = ((s - d) * _INV2) % P
    return _ptrim(o)

def _mul2(a, b, M):
    r0, r1 = _mulmod_k(a, b, M, 1), _mulmod_k(a, b, M, P - 1)
    return _ptrim([((r0[k] + r1[k]) * _INV2) % P for k in range(M)] + [((r0[k] - r1[k]) * _INV2) % P for k in range(M)])

def _hgcd3(a, b, n_in, i4, batch_obs):
    da, kt = _pdeg(a), n_in // 2
    if n_in <= 16 or _pdeg(b) < 0 or _pdeg(b) <= da - kt:
        r0, r1, Rm = _ptrim(a[:]), _ptrim(b[:]), [[[1], [0]], [[0], [1]]]
        while _pdeg(r1) >= 0 and _pdeg(r1) > da - kt:
            q, rem = _pdivmod(r0, r1)
            nq = [(-x) % P for x in q]
            Rm = [[Rm[1][0], Rm[1][1]], [_padd(Rm[0][0], _kmul(nq, Rm[1][0])), _padd(Rm[0][1], _kmul(nq, Rm[1][1]))]]
            r0, r1 = r1, rem
        return Rm, r0, r1
    s1 = max(0, da - kt)
    Mr = 1 << max(kt // 2 + 1, (s1 + 1) // 2 + 1).bit_length()
    if Mr // 2 > kt // 2 and 2 * (Mr // 2) > s1:
        Mr //= 2
    R1, r0t, r1t = _hgcd3(a[s1:] if s1 < len(a) else [0], b[s1:] if s1 < len(b) else [0], kt, i4, batch_obs)
    ab, bb = _ptrim(a[:s1]) if s1 > 0 else [0], _ptrim(b[:s1]) if s1 > 0 else [0]
    r0 = _padd(_padd(_mul3(R1[0][0], ab, Mr, i4), _mul3(R1[0][1], bb, Mr, i4)), [0] * s1 + r0t)
    r1 = _padd(_padd(_mul3(R1[1][0], ab, Mr, i4), _mul3(R1[1][1], bb, Mr, i4)), [0] * s1 + r1t)
    batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R1[0][0], R1[0][1], R1[1][0], R1[1][1], ab, bb) if _pdeg(x) >= 0))
    batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0, r1) if _pdeg(x) >= 0))
    if _pdeg(r1) < 0 or _pdeg(r1) <= da - kt:
        return R1, r0, r1
    q, rem = _pdivmod(r0, r1)
    nq = [(-x) % P for x in q]
    Q = [[[0], [1]], [[1], nq]]
    R1_q = [[_padd(_mul2(Q[i][0], R1[0][j], Mr), _mul2(Q[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    batch_obs["q_mul_inv_QR1"].append(sum(1 for x in (R1_q[1][0], R1_q[1][1]) if _pdeg(x) >= 0))
    R1 = R1_q
    r0, r1 = r1, rem
    if _pdeg(r1) < 0 or _pdeg(r1) <= da - kt:
        return R1, r0, r1
    dr0 = _pdeg(r0)
    rd = kt - (da - dr0)
    s2 = max(0, dr0 - 2 * rd)
    R2, r0t2, r1t2 = _hgcd3(r0[s2:], r1[s2:] if s2 < len(r1) else [0], 2 * rd, i4, batch_obs)
    Ro = [[_padd(_mul2(R2[i][0], R1[0][j], Mr), _mul2(R2[i][1], R1[1][j], Mr)) for j in (0, 1)] for i in (0, 1)]
    r0b, r1b = _ptrim(r0[:s2]) if s2 > 0 else [0], _ptrim(r1[:s2]) if s2 > 0 else [0]
    r0_o = _padd(_padd(_mul3(R2[0][0], r0b, Mr, i4), _mul3(R2[0][1], r1b, Mr, i4)), [0] * s2 + r0t2)
    r1_o = _padd(_padd(_mul3(R2[1][0], r0b, Mr, i4), _mul3(R2[1][1], r1b, Mr, i4)), [0] * s2 + r1t2)
    batch_obs["apply_inv_fwd_M1_ab"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], r0b, r1b) if _pdeg(x) >= 0))
    batch_obs["apply_inv_inv_r0_r1"].append(sum(1 for x in (r0_o, r1_o) if _pdeg(x) >= 0))
    batch_obs["mat_mul_fwd_M1_M2"].append(sum(1 for x in (R2[0][0], R2[0][1], R2[1][0], R2[1][1], R1[0][0], R1[0][1], R1[1][0], R1[1][1]) if _pdeg(x) >= 0))
    batch_obs["mat_mul_inv_R00_R11"].append(sum(1 for x in (Ro[0][0], Ro[0][1], Ro[1][0], Ro[1][1]) if _pdeg(x) >= 0))
    batch_obs["tree_shapes"].add((n_in, Mr))
    return Ro, r0_o, r1_o

def _run_hgcd_deg(seed_bytes, deg_t, i4):
    obs = {k: [] for k in _STAGE_D_BATCH_MIN}
    obs["tree_shapes"] = set()
    tag = f"ms_hgcd{deg_t}".encode("ascii")
    g0 = 1 + (int.from_bytes(hashlib.sha256(seed_bytes + tag + b"g0").digest(), "little") % (P - 1))
    g1 = int.from_bytes(hashlib.sha256(seed_bytes + tag + b"g1").digest(), "little") % P
    g2 = int.from_bytes(hashlib.sha256(seed_bytes + tag + b"g2").digest(), "little") % P
    cg = [g0, g1, g2, 1]
    ca = _kmul(cg, _rand_poly_monic(seed_bytes, tag + b"a", deg_t - 3))
    cb = _kmul(cg, _rand_poly_monic(seed_bytes, tag + b"b", deg_t - 4))
    while _pdeg(cb) >= 0:
        if _pdeg(ca) <= 16 or _pdeg(cb) <= 4:
            _, rem = _pdivmod(ca, cb)
            ca, cb = cb, rem
        else:
            _, ca, cb = _hgcd3(ca, cb, _pdeg(ca), i4, obs)
            if _pdeg(cb) >= 0:
                _, rem = _pdivmod(ca, cb)
                ca, cb = cb, rem
    il = inv_mod(ca[-1])
    if [(x * il) % P for x in ca] != cg:
        raise AssertionError("hgcd3 gcd mismatch")
    if len(obs["tree_shapes"]) < 2:
        raise AssertionError("hgcd3 insufficient tree shapes")
    min_all = None
    max_all = None
    for grp, cmin in _STAGE_D_BATCH_MIN.items():
        vals = obs[grp]
        if not vals or min(vals) < cmin or min(vals) < 2:
            raise AssertionError(grp)
        lo, hi = min(vals), max(vals)
        min_all = lo if min_all is None else min(min_all, lo)
        max_all = hi if max_all is None else max(max_all, hi)
    return min_all, max_all

def main():
    _verify_pinned_constants()
    req = json.loads(sys.stdin.read())
    eval_digest_L, W_to_msg_hex = build_program()
    event = req.get("event", {})
    mask_int = int.from_bytes(bytes.fromhex(event.get("mask_hex", "ff03" + "00" * 30)), "little")
    exp_int = int.from_bytes(bytes.fromhex(event.get("expected_hex", "00" * 32)), "little")
    i4 = _prim_fp4()
    hgcd_degs = {200: 60, 201: 124, 202: 252, 203: 508}
    out_trials = []
    for item in req["trials"]:
        t_idx = item["trial"]
        seed_bytes = bytes.fromhex(item["seed"])
        centre = int.from_bytes(hashlib.sha256(seed_bytes + b"ms_c").digest(), "little") % P
        step = (int.from_bytes(hashlib.sha256(seed_bytes + b"ms_s").digest(), "little") % (P - 1)) + 1
        line_ok = 1
        for W_chk in (centre, (centre + step) % P, (centre - step) % P):
            mb = bytes.fromhex(W_to_msg_hex(W_chk))
            if eval_digest_L(W_chk) != ref_digest_int(int.from_bytes(mb[:32], "little"), int.from_bytes(mb[32:], "little")):
                line_ok = 0
        found_a = found_b = None
        pairs_checked = 0
        s = step
        for _ in range(64):
            wp, wm = (centre + s) % P, (centre - s) % P
            pairs_checked += 1
            if wp != wm and ((eval_digest_L(wp) ^ eval_digest_L(wm)) & mask_int) == exp_int:
                found_a, found_b = W_to_msg_hex(wp), W_to_msg_hex(wm)
                break
            s = (s + step) % P
            if s == 0:
                s = 1
        obs = {
            "symmetric_pairs_checked": pairs_checked,
            "line_program_match": line_ok,
            "hit": 1 if found_a is not None else 0,
        }
        # H-ONE multi-scale QR-root sweep: deg=16 (t=0..31), deg=64 (t=32..37), deg=256 (t=38)
        if t_idx < 32:
            c16 = _qr_root_count(_rand_poly_monic(seed_bytes, b"ms_q16", 16))
            obs["d16_qr_cnt"] = c16
            obs["d16_qr_hit"] = 1 if c16 >= 1 else 0
        elif 32 <= t_idx < 38:
            c64 = _qr_root_count(_rand_poly_monic(seed_bytes, b"ms_q64", 64))
            obs["d64_qr_cnt"] = c64
            obs["d64_qr_hit"] = 1 if c64 >= 1 else 0
        elif t_idx == 38:
            c256 = _qr_root_count(_rand_poly_monic(seed_bytes, b"ms_q256", 256))
            obs["d256_qr_cnt"] = c256
            obs["d256_qr_hit"] = 1 if c256 >= 1 else 0
        # H-NORMAL multi-scale Euclid normality sweep: 2,048 quotient steps at each degree
        elif 80 <= t_idx < 112:
            abn, st = _euclid_normality(seed_bytes, 64)
            obs["e64_abn"] = abn
            obs["e64_steps"] = st
        elif 112 <= t_idx < 128:
            abn, st = _euclid_normality(seed_bytes, 128)
            obs["e128_abn"] = abn
            obs["e128_steps"] = st
        elif 128 <= t_idx < 136:
            abn, st = _euclid_normality(seed_bytes, 256)
            obs["e256_abn"] = abn
            obs["e256_steps"] = st
        elif 136 <= t_idx < 140:
            abn, st = _euclid_normality(seed_bytes, 512)
            obs["e512_abn"] = abn
            obs["e512_steps"] = st
        # H-NORMAL multi-scale hgcd3 batch-width sweep: deg=60, 124, 252, 508
        elif t_idx in hgcd_degs:
            deg_h = hgcd_degs[t_idx]
            min_bw, max_bw = _run_hgcd_deg(seed_bytes, deg_h, i4)
            obs["hgcd_deg"] = deg_h
            obs["hgcd_min_bw"] = min_bw
            obs["hgcd_max_bw"] = max_bw
        out_trials.append({
            "trial": t_idx,
            "message_a_hex": found_a,
            "message_b_hex": found_b,
            "observations": obs,
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))

if __name__ == "__main__":
    main()
