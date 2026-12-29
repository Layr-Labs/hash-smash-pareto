"""Standalone reproducible probe for Orchard Poseidon r = 12 (poseidon-orchard-r12-prefix-v1).

Tests actual symmetric pairs (c + s_k, c - s_k) along the Bariant-Bouvier-Leurent-Perrin
two-round bypass line using the 281-op scaled sparse line program L(W) (110 ADD + 171 MUL),
pins its hardcoded (RC[0..15, 60..63], MDS) slice to the SHA-256 digest of
pareto/orchard-pallas-constants.json, cross-checks L(W) against the full 20-round reference
P128Pow5T3 permutation on all 256 trials, searches up to 128 symmetric offsets s_k = k * step
(k = 1..128) per organizer-seeded centre c for 8-bit low-byte symmetric-pair digest agreement
(8-bit parity sanity check only, separate from the degree-16/64 Pallas calibrations below), and runs
replay-bound Pallas F_p small-degree calibrations:
  - t_idx < 64: random monic degree-16 QR-root count via deg gcd(f, X^{(P-1)/2} - 1)
  - t_idx < 32: random monic degree-(64, 63) Euclidean quotient-degree normality check
  - t_idx == 0: instrumented recursive 3-row hgcd3 batch-width measurement hgcd_min_bw
    on toy deg-60 and deg-124 trees (dataflow simultaneity only; full-scale j = 8..39
    Stage D scheduling and memory co-residency are not executed)
Out-of-scope calibration keys are omitted rather than zero-filled or null-filled.
"""
import hashlib
import json
import sys

P = 28948022309329048855892746252171976963363056481941560715954676764349967630337
HALF_P = (P - 1) // 2
INV5 = pow(5, -1, P - 1)
# SHA-256 of organizer file pareto/orchard-pallas-constants.json (verified in Appendix A):
CONSTANTS_FILE_SHA256 = "ab79bd05cbdcbe7c4c63ef7a4b95ffe8ec8938c1d71b49ceeebaf5b3f80aee62"
# SHA-256 of canonical JSON {"mds": ..., "rc_r12": ...} for rows [0..15, 60..63] + MDS:
R12_SLICE_SHA256 = "c79dc7a23ae9175b4b2574196ac180c7ce4ba0fe22ce01132eff3b09b68d432a"
MDS = ((4844513277385895547578596669280046666372576567380472439333234012806535256931, 22420227485671588580194914215361958133919537309433003325602272145024023440222, 3505906565384614297249013623188452104971681200991017471148427242055139865693), (15918204248318370126242808206081613758525089148509539575126649371340283647612, 17094040714843518372934853765548613673798971581804674915582475057795168500270, 15812769689003694604229247543370933348074043003262912834067271177893884949626), (20880359470746774736726481852287259022559450533689220298394450009637377072100, 13164192954509875252051728398669721690665762613581286296450591265062029506148, 27123552791154096240274588421608257979835967097480491934880175221940903501553))
RC = [(24448666467656506447555018649749346340705294023832615387641453784702583464707, 19752610610343814834081989345964253902282700341539483876504601969121084774539, 9520793415506326549109545537894287560752519598132096386048093015534488804808), (22814234098357034097599682726494820560934925862581927123816510593532324971186, 3277621627834606517208177071759088097855048183641615082769528872043050020787, 19087113294497892618475669593723876605785307026981218038380435259594863105240), (17645770319151120318035258350885823104235488352935695302274836429012504407725, 17990728141399065004015538797609951295983853332644474801890158217822768128628, 12607949331462269429981198199999740921418125994747028428126661151190418292729), (10025233623562179533044093426455032352895184661359005809314430689113735312874, 20398677688057466110325934731430812468657996794663167456321709689030080949228, 1944662263588038198375346521900053780907777056656211622999059135594196413076), (12995068374816903282074967132431954020410301768622808407703775963080983755183, 13278128079226679628648689279705910775020794457648431336050464485837924986341, 21081768833381902942114733002158882075348844281359283013642620389621494952015), (20751788049060260683191405008569080723662271828149227137187075968560831545739, 20820291785607398388900832350860967875629907105847554413318238165275470374689, 6971878585215744613467847324629115462668098071102846520957717612260531709386), (21120353743307986506720883740380468652053382764895882204680310593048134053982, 7853308243263055176258751393326645428041138029306706980470113526802326214700, 17545076036297840030021082424260289805456380863517895917265467158332801090765), (10740853637774754893036062076749871837371049036966225040269105665447180116170, 24290796201833228559129233924595614281891670608675107544294264860003803501509, 26722678647461522072509896114724736555938247563993442152746954157222882824350), (20252491387019425681551488261397157776479297799360691728406809731508542196845, 17070806525931584028449131949070191143344166668070820337429561524629464200550, 25856554324149146992239414502939942208580094928192925471532421030223074525051), (17714998974036855356530338446243137421735047395517260588250413348153258772076, 20515196301761603016197694845695272699608637099106794944737311528118558777570, 10100400556460905874275078234698187530913105549037797180493988678937053918124), (12242010394227909997626655999345208835040087302065045201635069094289920778463, 6838505804652359252670794375725267665530548946030641535297433541475260948424, 21345718918993308853491352363460625447157796362108157527364130872100101143328), (26397988737034501095129796920971941795766209722106383463197090306632188634870, 27893799443241349360688137159923920340185830261519093384488134540544971987330, 3102550735908358465878301372253437950829524988677083749179431098369388780259), (2963742902601529003553690631564645593518709846059084207036841793643477514707, 24620569969402072776192280888011017497854992833864712509770555543278833718751, 25964807298150242099204032696543021731332498792173212422070959505270506288817), (15107529391758643095716794813038523751713309080738989300826699946985294497278, 26149402682269665088314773514719203730233986608723938665192802061570851149320, 14300403008645647974330112479193012555289445502185868105642182233848475582899), (1115361296285111421659408034287929280905078990986385263729179376131648187058, 13081790983218231663826423630402269594642175266089309953018053418396572757728, 8235521536407760690987948268259353704300918036393867110229857008864492272243), (10466479494603471110085160358255184712338985686117376680963274257033378093044, 10505351732961945434077967966272614185370876266035423475161721043839572600354, 20492577817846125120765219135044390230365666103475157006227551523345028416653), (14208077709653152576841535200264358604844030042569180148450778253177366213038, 17404251520994154628897967471980527092387984975079991099027235894949616611113, 5685704668935739599101269971868426005263681862356888241661099746461622824805), (10525705667981151677726225938641903054268332042572601787498355362657846169847, 18782007581393284513334461675047571323341143474934194143087392630456744024351, 7818013003062662844293934420454855287738206472293920123289250996786447770512), (1301953240918446347861410851431097928541001138247297774626570968657360739605, 5898870366720653868941412819325880756051731723437734295811301599230037087415, 8855813355851426594436187042951515771763966152438640837670095938720617072984), (18548225081836185320736208702757576460786244286058884118792650561644243150517, 14531061880258360407839061516610491170587500640846121371006109266519432232391, 26478650004402903178047977963783244343981356179413342953452391396292365740114)]


def verify_constants_pin():
    payload = json.dumps(
        {
            "mds": [[hex(x) for x in row] for row in MDS],
            "rc_r12": [[hex(x) for x in row] for row in RC],
        },
        separators=(",", ":"),
        sort_keys=True,
    ).encode("ascii")
    got = hashlib.sha256(payload).hexdigest()
    assert got == R12_SLICE_SHA256, f"r12 constants slice mismatch: {got} != {R12_SLICE_SHA256}"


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
    for idx in range(4, 16):
        rc = [(RC[idx][j] + carry[j]) % P for j in range(3)]
        rc_partial_0.append(rc[0])
        carry = mat_vec(MDS, [0, rc[1], rc[2]])
    rc_60_eff = [(RC[16][j] + carry[j]) % P for j in range(3)]

    M_curr = [list(row) for row in MDS]
    sparse = [None] * 12
    for k in range(11, -1, -1):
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
    for k in range(12):
        s0_list.append((sparse[k][0] * pow(s0_list[-1], 5, P)) % P)
    s1 = (s0_list[1] * inv_mod(sparse[0][1])) % P
    s2 = (s0_list[1] * inv_mod(sparse[0][2])) % P
    sp_scaled = []
    for k in range(12):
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
    s_exit = [s0_list[12], s1, s2]
    rc_60_sc = [(rc_60_eff[j] * inv_mod(s_exit[j])) % P for j in range(3)]
    M_60_sc = [[(MDS[i][j] * pow(s_exit[j], 5, P)) % P for j in range(3)] for i in range(3)]
    r2_c = [((st_c[j] + RC[2][j]) * inv_mod(st_w[j])) % P for j in range(3)]
    M_2_sc = [[(MDS[i][j] * pow(st_w[j], 5, P)) % P for j in range(3)] for i in range(3)]

    def pull(M, rc_n, M_n):
        d = [M[i][0] for i in range(3)]
        Mp = [[(M[i][j] * inv_mod(d[i])) % P for j in range(3)] for i in range(3)]
        rcp = [(rc_n[i] * inv_mod(d[i])) % P for i in range(3)]
        Mnp = [[(M_n[r][j] * pow(d[j], 5, P)) % P for j in range(3)] for r in range(3)]
        return Mp, rcp, Mnp

    M_2_p, rc_3_p, M_entry_p = pull(M_2_sc, RC[3], M_entry_sc)
    M_60_p, rc_61_p, M_61_s = pull(M_60_sc, RC[17], MDS)
    M_61_p, rc_62_p, M_62_s = pull(M_61_s, RC[18], MDS)
    M_62_p, rc_63_p, M_63_s = pull(M_62_s, RC[19], MDS)
    OUTSCALE = M_63_s[0][0]
    o1_p = (M_63_s[0][1] * inv_mod(OUTSCALE)) % P
    o2_p = (M_63_s[0][2] * inv_mod(OUTSCALE)) % P

    sp0 = sp_scaled[0]
    sp_rest = tuple(sp_scaled[1:])
    full_tail = ((rc_60_sc, M_60_p), (rc_61_p, M_61_p), (rc_62_p, M_62_p))

    def eval_digest_L(W):
        x0 = (W + r2_c[0]) % P; x0 = (x0 * x0) % P; t0 = ((x0 * x0) % P * ((W + r2_c[0]) % P)) % P
        x1 = (W + r2_c[1]) % P; x1 = (x1 * x1) % P; t1 = ((x1 * x1) % P * ((W + r2_c[1]) % P)) % P
        x2 = (W + r2_c[2]) % P; x2 = (x2 * x2) % P; t2 = ((x2 * x2) % P * ((W + r2_c[2]) % P)) % P
        y0 = (t0 + M_2_p[0][1] * t1 + M_2_p[0][2] * t2) % P
        y1 = (t0 + M_2_p[1][1] * t1 + M_2_p[1][2] * t2) % P
        y2 = (t0 + M_2_p[2][1] * t1 + M_2_p[2][2] * t2) % P

        a0 = (y0 + rc_3_p[0]) % P; s0 = (a0 * a0) % P; t0 = ((s0 * s0) % P * a0) % P
        a1 = (y1 + rc_3_p[1]) % P; s1 = (a1 * a1) % P; t1 = ((s1 * s1) % P * a1) % P
        a2 = (y2 + rc_3_p[2]) % P; s2 = (a2 * a2) % P; t2 = ((s2 * s2) % P * a2) % P
        y0 = (M_entry_p[0][0] * t0 + M_entry_p[0][1] * t1 + M_entry_p[0][2] * t2) % P
        y1 = (M_entry_p[1][0] * t0 + M_entry_p[1][1] * t1 + M_entry_p[1][2] * t2) % P
        y2 = (M_entry_p[2][0] * t0 + M_entry_p[2][1] * t1 + M_entry_p[2][2] * t2) % P

        a0 = (y0 + sp0[0]) % P; s0 = (a0 * a0) % P; t = ((s0 * s0) % P * a0) % P
        y0 = (t + y1 + y2) % P
        y1 = (sp0[3] * t + y1) % P
        y2 = (sp0[4] * t + y2) % P
        for ck, w0, w1, v0, v1 in sp_rest:
            a0 = (y0 + ck) % P; s0 = (a0 * a0) % P; t = ((s0 * s0) % P * a0) % P
            y0 = (t + w0 * y1 + w1 * y2) % P
            y1 = (v0 * t + y1) % P
            y2 = (v1 * t + y2) % P

        for rc_r, M_r in full_tail:
            a0 = (y0 + rc_r[0]) % P; s0 = (a0 * a0) % P; t0 = ((s0 * s0) % P * a0) % P
            a1 = (y1 + rc_r[1]) % P; s1 = (a1 * a1) % P; t1 = ((s1 * s1) % P * a1) % P
            a2 = (y2 + rc_r[2]) % P; s2 = (a2 * a2) % P; t2 = ((s2 * s2) % P * a2) % P
            y0 = (t0 + M_r[0][1] * t1 + M_r[0][2] * t2) % P
            y1 = (t0 + M_r[1][1] * t1 + M_r[1][2] * t2) % P
            y2 = (t0 + M_r[2][1] * t1 + M_r[2][2] * t2) % P

        a0 = (y0 + rc_63_p[0]) % P; s0 = (a0 * a0) % P; t0 = ((s0 * s0) % P * a0) % P
        a1 = (y1 + rc_63_p[1]) % P; s1 = (a1 * a1) % P; t1 = ((s1 * s1) % P * a1) % P
        a2 = (y2 + rc_63_p[2]) % P; s2 = (a2 * a2) % P; t2 = ((s2 * s2) % P * a2) % P
        return ((t0 + o1_p * t1 + o2_p * t2) * OUTSCALE) % P

    def W_to_msg_hex(W):
        tau = pow(W % P, INV5, P)
        U = (U0 + du * tau) % P
        V = (V0 + dv * tau) % P
        nk = (pow(U, INV5, P) - c0[0]) % P
        rho = (pow(V, INV5, P) - c0[1]) % P
        return (nk.to_bytes(32, "little") + rho.to_bytes(32, "little")).hex()

    return eval_digest_L, W_to_msg_hex


def ref_digest_int(nk, rho):
    st = [nk, rho, 1 << 65]
    for idx in range(20):
        st = [(st[j] + RC[idx][j]) % P for j in range(3)]
        if idx < 4 or idx >= 16:
            st = [pow(x, 5, P) for x in st]
        else:
            st[0] = pow(st[0], 5, P)
        st = [sum(MDS[i][j] * st[j] for j in range(3)) % P for i in range(3)]
    return st[0]


def _ptrim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def _pmul_mod(a, b, mod):
    n = len(mod) - 1
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] = (out[i + j] + x * y) % P
    while len(out) > n:
        c = out.pop()
        if c:
            off = len(out) - n
            for i in range(n):
                out[off + i] = (out[off + i] - c * mod[i]) % P
    return _ptrim(out)


def _ppow_mod(base, exp, mod):
    r, b = [1], base[:]
    while exp:
        if exp & 1:
            r = _pmul_mod(r, b, mod)
        exp >>= 1
        if exp:
            b = _pmul_mod(b, b, mod)
    return r


def _pdivmod(a, b):
    a, b = _ptrim(a[:]), _ptrim(b[:])
    db = len(b) - 1
    inv_lb = pow(b[-1], -1, P)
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
        _, r = _pdivmod(a, b)
        a, b = b, r
    iv = pow(a[-1], -1, P)
    return [(x * iv) % P for x in a]


def _run_cal(seed_bytes, t_idx):
    d16_hit = d16_cnt = d64_abn = d64_steps = None
    if t_idx < 64:
        f = [
            int.from_bytes(hashlib.sha256(seed_bytes + b"d16" + bytes([k])).digest(), "little") % P
            for k in range(16)
        ] + [1]
        xp = _ppow_mod([0, 1], HALF_P, f)
        xp[0] = (xp[0] - 1) % P
        d16_cnt = len(_pgcd(f, _ptrim(xp))) - 1
        d16_hit = 1 if d16_cnt >= 1 else 0
    if t_idx < 32:
        d64_abn = d64_steps = 0
        a = [
            int.from_bytes(hashlib.sha256(seed_bytes + b"e64a" + bytes([k])).digest(), "little") % P
            for k in range(64)
        ] + [1]
        b = [
            int.from_bytes(hashlib.sha256(seed_bytes + b"e64b" + bytes([k])).digest(), "little") % P
            for k in range(63)
        ] + [1]
        while not (len(b) == 1 and b[0] == 0):
            q, r = _pdivmod(a, b)
            d64_steps += 1
            if len(q) - 1 > 1:
                d64_abn += 1
            a, b = b, r
    return d16_hit, d16_cnt, d64_abn, d64_steps


_INV2 = (P + 1) // 2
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


def _pdeg(a):
    a = _ptrim(a)
    return -1 if (len(a) == 1 and a[0] == 0) else len(a) - 1


def _padd(a, b):
    return _ptrim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % P for i in range(max(len(a), len(b)))])


def _pmul_e(u, v):
    o = [0] * (len(u) + len(v) - 1)
    for i, x in enumerate(u):
        if x:
            for j, y in enumerate(v):
                o[i + j] = (o[i + j] + x * y) % P
    return _ptrim(o)


def _mulmod(a, b, M, al):
    def pm(p):
        o = [0] * M
        ap = 1
        for i, c in enumerate(p):
            r = i % M
            if r == 0 and i > 0:
                ap = (ap * al) % P
            o[r] = (o[r] + c * ap) % P
        return o
    ra, rb, res = pm(a), pm(b), [0] * M
    for i, x in enumerate(ra):
        if not x:
            continue
        for j, y in enumerate(rb):
            k = i + j
            if k >= M:
                res[k - M] = (res[k - M] + x * y * al) % P
            else:
                res[k] = (res[k] + x * y) % P
    return res


def _mul3(a, b, M, i4):
    r0, r1, r2 = _mulmod(a, b, M, 1), _mulmod(a, b, M, P - 1), _mulmod(a, b, M, i4)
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
    r0, r1 = _mulmod(a, b, M, 1), _mulmod(a, b, M, P - 1)
    return _ptrim([((r0[k] + r1[k]) * _INV2) % P for k in range(M)] + [((r0[k] - r1[k]) * _INV2) % P for k in range(M)])


def _hgcd3(a, b, n_in, i4, batch_obs):
    da, kt = _pdeg(a), n_in // 2
    if n_in <= 16 or _pdeg(b) < 0 or _pdeg(b) <= da - kt:
        r0, r1, Rm = _ptrim(a[:]), _ptrim(b[:]), [[[1], [0]], [[0], [1]]]
        while _pdeg(r1) >= 0 and _pdeg(r1) > da - kt:
            q, rem = _pdivmod(r0, r1)
            nq = [(-x) % P for x in q]
            Rm = [
                [Rm[1][0], Rm[1][1]],
                [_padd(Rm[0][0], _pmul_e(nq, Rm[1][0])), _padd(Rm[0][1], _pmul_e(nq, Rm[1][1]))],
            ]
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


def _run_hgcd_cal(seed_bytes, t_idx):
    if t_idx != 0:
        return None
    i4 = _prim_fp4()

    def hrand(tag, k):
        return int.from_bytes(hashlib.sha256(seed_bytes + tag + k.to_bytes(2, "little")).digest(), "little") % P

    min_all = None
    for deg_t in (60, 124):
        obs = {k: [] for k in _STAGE_D_BATCH_MIN}
        obs["tree_shapes"] = set()
        tag = f"hgcd{deg_t}".encode("ascii")
        cg = [1 + (hrand(tag + b"g", 0) % (P - 1)), hrand(tag + b"g", 1), hrand(tag + b"g", 2), 1]
        ca = _pmul_e(cg, [hrand(tag + b"a", k) for k in range(deg_t - 3)] + [1])
        cb = _pmul_e(cg, [hrand(tag + b"b", k) for k in range(deg_t - 4)] + [1])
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
        for grp, cmin in _STAGE_D_BATCH_MIN.items():
            vals = obs[grp]
            if not vals or min(vals) < cmin or min(vals) < 2:
                raise AssertionError(f"hgcd3 batch width violation: {deg_t} {grp} {vals}")
            mval = min(vals)
            min_all = mval if min_all is None else min(min_all, mval)
    return min_all


def main():
    verify_constants_pin()
    req = json.loads(sys.stdin.read())
    eval_digest_L, W_to_msg_hex = build_program()
    event = req.get("event", {})
    mask_int = int.from_bytes(bytes.fromhex(event.get("mask_hex", "ff" + "00" * 31)), "little")
    exp_int = int.from_bytes(bytes.fromhex(event.get("expected_hex", "00" * 32)), "little")

    out_trials = []
    for item in req["trials"]:
        t_idx = item["trial"]
        seed_bytes = bytes.fromhex(item["seed"])
        centre = int.from_bytes(hashlib.sha256(seed_bytes + b"centre").digest(), "little") % P
        step = (int.from_bytes(hashlib.sha256(seed_bytes + b"step").digest(), "little") % (P - 1)) + 1

        line_ok = 1
        for W_chk in (centre, (centre + step) % P, (centre - step) % P):
            mh = W_to_msg_hex(W_chk)
            mb = bytes.fromhex(mh)
            d_ref = ref_digest_int(int.from_bytes(mb[:32], "little"), int.from_bytes(mb[32:], "little"))
            if eval_digest_L(W_chk) != d_ref:
                line_ok = 0

        found_a = None
        found_b = None
        pairs_checked = 0
        s = step
        for _ in range(128):
            w_plus = (centre + s) % P
            w_minus = (centre - s) % P
            pairs_checked += 1
            if w_plus != w_minus:
                d_plus = eval_digest_L(w_plus)
                d_minus = eval_digest_L(w_minus)
                if ((d_plus ^ d_minus) & mask_int) == exp_int:
                    found_a = W_to_msg_hex(w_plus)
                    found_b = W_to_msg_hex(w_minus)
                    break
            s = (s + step) % P
            if s == 0:
                s = 1

        d16_hit, d16_cnt, d64_abn, d64_steps = _run_cal(seed_bytes, t_idx)
        hgcd_min_bw = _run_hgcd_cal(seed_bytes, t_idx)
        # Omit out-of-scope calibration keys (zero null/None or sentinel 0 values per numeric schema).
        obs = {
            "symmetric_pairs_checked": pairs_checked,
            "line_program_match": line_ok,
            "hit": 1 if found_a is not None else 0,
        }
        if d16_hit is not None:
            obs["deg16_qr_hit"] = d16_hit
            obs["deg16_qr_count"] = d16_cnt
        if d64_abn is not None:
            obs["deg64_abn_steps"] = d64_abn
            obs["deg64_euclid_steps"] = d64_steps
        if hgcd_min_bw is not None:
            obs["hgcd_min_bw"] = hgcd_min_bw
        out_trials.append({
            "trial": t_idx,
            "message_a_hex": found_a,
            "message_b_hex": found_b,
            "observations": obs,
        })

    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))


if __name__ == "__main__":
    main()
