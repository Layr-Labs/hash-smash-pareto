"""Replay-bound, organizer-executable experiment for poseidon-orchard-r21-prefix-v1 (R15).

Pure Python stdlib, deterministic from per-trial seeds.
Verifies the Bariant-Bouvier-Leurent-Perrin 2-round bypass line and the
389-op core + 156 literal loads (390 core + 157 loads incl. OUTSCALE) scaled
sparse line program L(W) on Orchard P128Pow5T3 (r = 21) on symmetric pairs
(centre + s_k, centre - s_k) for k = 1..128 per organizer-seeded centre
(parity smoke test only; does not estimate H-ONE or H-NORMAL at full 255-bit
width).

Pins the hardcoded (P, MDS, RC) tables against the canonical SHA-256 digest of
the deployed halo2_poseidon 0.2.0 constants (pareto/orchard-pallas-constants.json
slice for r = 21) and leading coefficient f_D_r21, and runs replay-bound
small-degree Pallas F_p calibrations (t_idx < 64: random monic deg-16 QR-root
count via gcd(f, X^{(p-1)/2} - 1), smoke context only -- SE ~ 0.061 at 64
trials, does not resolve q_root = 0.49594 vs 0.5, which needs ~57,000
trials at 95% confidence; t_idx < 32: random monic deg-(64, 63) Euclidean
quotient-degree normality check, smoke context only -- ~0 expected abnormal
steps under m/p < 2^-192, cannot discriminate rare abnormalities at delta_norm = 0.001;
t_idx == 0: instrumented recursive 3-row _hgcd3 batch-width measurement
hgcd_min_bw on toy deg-60 and deg-124 trees using the legacy bit_length()-
heuristic _hgcd3 below; this probe does NOT call _hgcd3_moller, which is
verified separately with pinned M_info[j] in proof.md Appendix A, and measures
toy-degree dataflow simultaneity only without executing full-scale j = 8..59
Stage D memory co-residency). Out-of-scope calibration keys are omitted rather
than emitted as 0 or null (experiments/runner.py rejects null values).
"""
import hashlib
import json
import sys

P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
HALF_P = (P - 1) // 2
INV5 = pow(5, -1, P - 1)
R = 21

MDS_HEX = [["0xab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63", "0x31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e", "0x7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"], ["0x233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c", "0x25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e", "0x22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"], ["0x2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4", "0x1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664", "0x3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]
RC_HEX = [["0x360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303", "0x2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b", "0x150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"], ["0x3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2", "0x73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3", "0x2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"], ["0x270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead", "0x27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274", "0x1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"], ["0x162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea", "0x2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec", "0x44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"], ["0x1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af", "0x1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5", "0x2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"], ["0x2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b", "0x2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721", "0xf69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"], ["0x2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e", "0x115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c", "0x26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"], ["0x17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca", "0x35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5", "0x3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"], ["0x2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d", "0x25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566", "0x392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"], ["0x272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c", "0x2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2", "0x16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"], ["0x1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df", "0xf1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8", "0x2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"], ["0x3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6", "0x3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982", "0x6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"], ["0x68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3", "0x366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df", "0x39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"], ["0x21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe", "0x39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608", "0x1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"], ["0x27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2", "0x1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0", "0x123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"], ["0x1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4", "0x1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622", "0x2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"], ["0x153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd", "0xc45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172", "0xadfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"], ["0x315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63", "0x1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1", "0x3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"], ["0x136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a", "0x16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd", "0x284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"], ["0xc5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86", "0x3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15", "0x3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"], ["0x171f528ccf6584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a", "0x12f4175c4ab45afc196e41859b35ef88812c3286ee7000675a0563b9b8e9f1d5", "0x3a509e155cb7ebfd8f8fdcf800a9ac697e23e1aabe96cfab0e74d4d369118b79"], ["0x10f2a685df4a27c81a89920e2504c3b3984bc8f2e4c1b69e98712c65678cfd30", "0x9e5f49790c8a0e21d8d93d54ab91a0e54573c9333c56321e8a16728cc9d4918", "0x352d69bed80ee3e52bf35705d9f84a3442d17ed6ee0fab7e609a740347cf5fea"], ["0x58ee73ba9f3f293491562faf2b190d3c634debd281b76a63a758af6fa84e0e8", "0x232f99cc911eddd9cd0f1fc55b1a3250092cb92119bc76be621a132510a43904", "0x201beed7b8f3ab8186c22c6c5d4869f0f9efd52ca6bc2961c3b97c1e301bc213"], ["0x1376dce6580030c6a1c9291d58602f5129388842744a1210bf6b3431ba94e9bc", "0x1793199e6fd6ba342b3356c38238f761072ba8b02d92e7226454843c5486d7b3", "0x22de7a7488dcc7359fee9c20c87a67df3c66160dc62aacac06a3f1d3b433311b"], ["0x3514d5e9066bb160df8ff37fe2d8edf8dbe0b77fae77e1d030d6e3fd516b47a8", "0x30cd3006931ad636f919a00dabbf5fa5ff453d6f900f144a19377427137a81c7", "0x253d1a5c5293412741f81a5cf613c8df8f9e4b2cae2ebb515b6a74220692b506"], ["0x1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae", "0x267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29", "0xc91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"], ["0x1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7", "0x29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f", "0x1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"], ["0x2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15", "0xd0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7", "0x13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"], ["0x2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5", "0x20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7", "0x3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]

MDS = tuple(tuple(int(x, 16) for x in row) for row in MDS_HEX)
RC = tuple(tuple(int(x, 16) for x in row) for row in RC_HEX)

# SHA-256 of canonical {"mds": MDS_HEX, "p": hex(P), "rc_r21": RC[0..24,60..63]}
# matching pareto/orchard-pallas-constants.json slice for r = 21.
EXPECTED_CONSTANTS_SHA256 = "6ce59debc7b5685af79adef89144e919d240351782795013c1ebbb9bc087c5d0"
EXPECTED_F_D_R21 = 0x36b153bb044072edf9f26b65249c0916ff2a474ed84a710a60ff678516cb3a3


def _verify_constants_pin():
    if len(MDS) != 3 or any(len(row) != 3 for row in MDS) or len(RC) != 4 + R + 4 or any(len(row) != 3 for row in RC):
        raise ValueError("unexpected MDS/RC shape")
    mds_hex_now = [[hex(x) for x in row] for row in MDS]
    rc_hex_now = [[hex(x) for x in row] for row in RC]
    if mds_hex_now != MDS_HEX or rc_hex_now != RC_HEX:
        raise ValueError("MDS/RC mismatch vs embedded hex literals")
    payload = json.dumps(
        {"p": hex(P), "mds": mds_hex_now, "rc_r21": rc_hex_now},
        separators=(",", ":"),
        sort_keys=True,
    ).encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    if digest != EXPECTED_CONSTANTS_SHA256:
        raise ValueError(f"constants SHA-256 mismatch: {digest} != {EXPECTED_CONSTANTS_SHA256}")


def inv_mod(a):
    return pow(a % P, P - 2, P)


def mat_vec(M, v):
    return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]


def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]


def inv_2x2(B):
    d = (B[0][0] * B[1][1] - B[0][1] * B[1][0]) % P
    iv = inv_mod(d)
    return [[(B[1][1] * iv) % P, (-B[0][1] * iv) % P],
            [(-B[1][0] * iv) % P, (B[0][0] * iv) % P]]


def build_program():
    _verify_constants_pin()
    c0, c1 = RC[0], RC[1]
    C0 = pow((1 << 65) + c0[2], 5, P)
    A0 = [MDS[j][0] for j in range(3)]
    B0 = [MDS[j][1] for j in range(3)]
    K0 = [(MDS[j][2] * C0 + c1[j]) % P for j in range(3)]
    det = (A0[1] * B0[2] - A0[2] * B0[1]) % P
    iv = inv_mod(det)
    U0 = ((-K0[1]) * B0[2] - (-K0[2]) * B0[1]) * iv % P
    V0 = (A0[1] * (-K0[2]) - A0[2] * (-K0[1])) * iv % P
    du, dv = B0[0] % P, (-A0[0]) % P
    const_val = (A0[0] * U0 + B0[0] * V0 + K0[0]) % P
    d1 = (A0[1] * du + B0[1] * dv) % P
    d2 = (A0[2] * du + B0[2] * dv) % P
    st_c = mat_vec(MDS, [pow(const_val, 5, P), 0, 0])
    st_w = mat_vec(MDS, [0, pow(d1, 5, P), pow(d2, 5, P)])

    hom = list(st_w)
    for idx in range(2, 4 + R + 4):
        hom = [pow(x, 5, P) for x in hom] if (idx < 4 or idx >= 4 + R) else [pow(hom[0], 5, P), 0, 0]
        hom = mat_vec(MDS, hom)
    if hom[0] != EXPECTED_F_D_R21 or hom[0] == 0:
        raise ValueError("leading coefficient f_D_r21 mismatch")

    rc_p0 = []
    carry = [0, 0, 0]
    for idx in range(4, 4 + R):
        rc = [(RC[idx][j] + carry[j]) % P for j in range(3)]
        rc_p0.append(rc[0])
        carry = mat_vec(MDS, [0, rc[1], rc[2]])
    rc_60_eff = [(RC[4 + R][j] + carry[j]) % P for j in range(3)]

    M_curr = [list(row) for row in MDS]
    sp = [None] * R
    for k in range(R - 1, -1, -1):
        Mh = [[M_curr[1][1], M_curr[1][2]], [M_curr[2][1], M_curr[2][2]]]
        Mhi = inv_2x2(Mh)
        m00, v0, v1 = M_curr[0][0], M_curr[1][0], M_curr[2][0]
        w0 = (M_curr[0][1] * Mhi[0][0] + M_curr[0][2] * Mhi[1][0]) % P
        w1 = (M_curr[0][1] * Mhi[0][1] + M_curr[0][2] * Mhi[1][1]) % P
        sp[k] = (m00, w0, w1, v0, v1)
        Mh3 = [[1, 0, 0], [0, Mh[0][0], Mh[0][1]], [0, Mh[1][0], Mh[1][1]]]
        M_curr = mat_mul(Mh3, MDS)
    M_entry = M_curr

    s0 = [1]
    for k in range(R):
        s0.append((sp[k][0] * pow(s0[-1], 5, P)) % P)
    s1 = (s0[1] * inv_mod(sp[0][1])) % P
    s2 = (s0[1] * inv_mod(sp[0][2])) % P

    sc_partial = []
    for k in range(R):
        m00, w0, w1, v0, v1 = sp[k]
        s0k5 = pow(s0[k], 5, P)
        inv_s0n = inv_mod(s0[k + 1])
        sc_partial.append((
            (rc_p0[k] * inv_mod(s0[k])) % P,
            (w0 * s1 * inv_s0n) % P,
            (w1 * s2 * inv_s0n) % P,
            (v0 * s0k5 * inv_mod(s1)) % P,
            (v1 * s0k5 * inv_mod(s2)) % P,
        ))

    inv_se = [inv_mod(s0[0]), inv_mod(s1), inv_mod(s2)]
    M_entry_s = [[(inv_se[i] * M_entry[i][j]) % P for j in range(3)] for i in range(3)]
    s_ex = [s0[R], s1, s2]
    rc_60_s = [(rc_60_eff[j] * inv_mod(s_ex[j])) % P for j in range(3)]
    M_60_s = [[(MDS[i][j] * pow(s_ex[j], 5, P)) % P for j in range(3)] for i in range(3)]
    r2_c = [((st_c[j] + RC[2][j]) * inv_mod(st_w[j])) % P for j in range(3)]
    M_2_s = [[(MDS[i][j] * pow(st_w[j], 5, P)) % P for j in range(3)] for i in range(3)]

    def pull_rows(M, rc_n, M_n):
        d = [M[i][0] for i in range(3)]
        Mp = [[(M[i][j] * inv_mod(d[i])) % P for j in range(3)] for i in range(3)]
        rcp = [(rc_n[i] * inv_mod(d[i])) % P for i in range(3)]
        Mnp = [[(M_n[r][j] * pow(d[j], 5, P)) % P for j in range(3)] for r in range(3)]
        return Mp, rcp, Mnp

    M_2_p, rc_3_p, M_entry_p = pull_rows(M_2_s, RC[3], M_entry_s)
    M_60_p, rc_61_p, M_61_s = pull_rows(M_60_s, RC[4 + R + 1], MDS)
    M_61_p, rc_62_p, M_62_s = pull_rows(M_61_s, RC[4 + R + 2], MDS)
    M_62_p, rc_63_p, M_63_s = pull_rows(M_62_s, RC[4 + R + 3], MDS)

    OUTSCALE = M_63_s[0][0]
    o1_p = (M_63_s[0][1] * inv_mod(OUTSCALE)) % P
    o2_p = (M_63_s[0][2] * inv_mod(OUTSCALE)) % P
    sp0 = sc_partial[0]
    sp_rest = tuple(sc_partial[1:])
    full_tail = ((rc_60_s, M_60_p), (rc_61_p, M_61_p), (rc_62_p, M_62_p))

    def eval_L(W):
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
        y0n = (t + y1 + y2) % P
        y1 = (sp0[3] * t + y1) % P
        y2 = (sp0[4] * t + y2) % P
        y0 = y0n
        for ck, w0, w1, v0, v1 in sp_rest:
            t = p5((y0 + ck) % P)
            y0n = (t + w0 * y1 + w1 * y2) % P
            y1 = (v0 * t + y1) % P
            y2 = (v1 * t + y2) % P
            y0 = y0n
        for rc_r, M_r in full_tail:
            t0, t1, t2 = p5((y0 + rc_r[0]) % P), p5((y1 + rc_r[1]) % P), p5((y2 + rc_r[2]) % P)
            y0 = (t0 + M_r[0][1] * t1 + M_r[0][2] * t2) % P
            y1 = (t0 + M_r[1][1] * t1 + M_r[1][2] * t2) % P
            y2 = (t0 + M_r[2][1] * t1 + M_r[2][2] * t2) % P
        t0, t1, t2 = p5((y0 + rc_63_p[0]) % P), p5((y1 + rc_63_p[1]) % P), p5((y2 + rc_63_p[2]) % P)
        return ((t0 + o1_p * t1 + o2_p * t2) * OUTSCALE) % P

    def W_to_msg_hex(W):
        tau = pow(W % P, INV5, P)
        U = (U0 + du * tau) % P
        V = (V0 + dv * tau) % P
        nk = (pow(U, INV5, P) - c0[0]) % P
        rho = (pow(V, INV5, P) - c0[1]) % P
        return (nk.to_bytes(32, "little") + rho.to_bytes(32, "little")).hex()

    return eval_L, W_to_msg_hex


def ref_digest_int(nk, rho):
    st = [nk, rho, 1 << 65]
    for idx in range(4 + R + 4):
        st = [(st[j] + RC[idx][j]) % P for j in range(3)]
        if idx < 4 or idx >= 4 + R:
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
    d16_hit, d16_cnt, d64_abn, d64_steps = None, None, None, None
    if t_idx < 64:
        f = [int.from_bytes(hashlib.sha256(seed_bytes + b"d16" + bytes([k])).digest(), "little") % P for k in range(16)] + [1]
        xp = _ppow_mod([0, 1], HALF_P, f)
        xp[0] = (xp[0] - 1) % P
        d16_cnt = len(_pgcd(f, _ptrim(xp))) - 1
        d16_hit = 1 if d16_cnt >= 1 else 0
    if t_idx < 32:
        d64_abn, d64_steps = 0, 0
        a = [int.from_bytes(hashlib.sha256(seed_bytes + b"e64a" + bytes([k])).digest(), "little") % P for k in range(64)] + [1]
        b = [int.from_bytes(hashlib.sha256(seed_bytes + b"e64b" + bytes([k])).digest(), "little") % P for k in range(63)] + [1]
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
    _verify_constants_pin()
    req = json.loads(sys.stdin.read())
    eval_L, W_to_msg_hex = build_program()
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
            if eval_L(W_chk) != d_ref:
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
                d_plus = eval_L(w_plus)
                d_minus = eval_L(w_minus)
                if ((d_plus ^ d_minus) & mask_int) == exp_int:
                    found_a = W_to_msg_hex(w_plus)
                    found_b = W_to_msg_hex(w_minus)
                    break
            s = (s + step) % P
            if s == 0:
                s = 1

        d16_hit, d16_cnt, d64_abn, d64_steps = _run_cal(seed_bytes, t_idx)
        hgcd_min_bw = _run_hgcd_cal(seed_bytes, t_idx)
        # Omit out-of-scope calibration keys (never emit 0; organizer runner rejects null/None per numeric schema).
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
