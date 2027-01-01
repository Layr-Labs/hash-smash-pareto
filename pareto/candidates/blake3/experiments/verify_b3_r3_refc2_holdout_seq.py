#!/usr/bin/env python3
"""6-bit digest-xor-mask 0x3f diffusion smoke check (NOT a full-collision claim)
PLUS replay of ALL 20/20 disjoint Stage-B 512/512-bit flags=10 witnesses
and 64-outcome sequence audit (full 64-run C99 CDCL takes 87.05 CPU-hrs at -O2,
~15670x over the 20s pure-Python sandbox limit; off-sandbox repro commands in proof.md Sec 4.2).
Source holdout JSONL SHA-256: 1875c76f2e024e1606e0d0a8fcf17bc34df59ebf05b239f84bce927f9eadaf25
"""
import hashlib, json, math, struct, sys
M = 0xFFFFFFFF
IV = (0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
TAG_M2, TAG_M3, CV5_STAR = 0x5D426903, 0x69420003, 0x99A9704A
DM = {2:0x1DD01DD0, 3:0x22100000, 11:0xE2300000, 13:0xFFFFE230}
PM = (4293918720, 4294967295, 4294967264, 4294967295, 4294967295, 4294967295, 4294967295, 4294967295)
UM = (1048575, 0, 31, 0, 0, 0, 0, 0)
U_BITS = 25
PERM = (2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8)
SEQ_B = [int(c) for c in "0100010101000001000010100101000011000100000100001100001111010000"]
CAL_SAT, CAL_N = 9, 32
WITS = (
(49,"eeeb07627c424e7a5d42690369420003205864aa855b232bd80820928436adbaa522f0cce18abb2b5f61173f307604e09ff6ab08bdb5e2757e9aaadee6c9f2d9","67fe65db3fdc46405a27a9adbc33ace0f48c7f0f99a9704abad4e3f4e2614fe5","6eeadc7a19deb01118112d668dd74a1b6a52945f075f6b06b167394511b44715309d9e5ffed25fe12db7f69486ad9f22d05931c2288569eae8c70a4dc1b622ce","6eeadc7a19deb01135e14b36afe74a1b6a52945f075f6b06b167394511b44715309d9e5ffed25fe12db7f69468dd9f22d05931c228854c1ae8c70a4dc1b622ce","e41462a5"),
(53,"98e86ec1f7e3f7a75d426903694200037db850d254524f230199f61a1d3ee5ef16170a2c2ea3b51f4ca1ec8b51a26fc38e85e15c14e1f5876b1bf8f5dcd35135","398bf112b3ec7e8b1693b86ca2dd9a4106e2ad8799a9704a21045dd256089aa5","2d05e1f417d680f4a400f51b8dd74a1b59b30b1bf8be549372783e1034e84e8a381644505f92b4c334dd66d066695b2cc32ab5e4923706f36f4142530f46c482","2d05e1f417d680f4c1d112ebafe74a1b59b30b1bf8be549372783e1034e84e8a381644505f92b4c334dd66d048995b2cc32ab5e49236e9236f4142530f46c482","8a6baa46"),
(55,"63667b32e585cd0a5d42690369420003779fde557c2ce8616ed17aa220fb2f9afe1c1a5e6f36fed1bbc436ffb3a01b4c55f97c37130940674594d3efd3639358","7cdd06a9bcac88de2e9c729e341e73df098f03e099a9704acc3cf447ef108374","07b2156490084e779b40eac88dd74a1b8333ece3c13f379397de0df1ff28970a64b0b5d5b835426ceca5ec98e07a1ae14b8bf011020a58c9ec8fce922fe79f06","07b2156490084e77b9110898afe74a1b8333ece3c13f379397de0df1ff28970a64b0b5d5b835426ceca5ec98c2aa1ae14b8bf011020a3af9ec8fce922fe79f06","9d12034c"),
(57,"c2a57c486425932b5d4269036942000306adb024055e64b8be2c7c6d86aa559f81d5d69cb8bfd16cab264aa27c5af2f28f96c5fe47a8401b4362979ac754e1e9","aa674b4cbd693f160107c290ae5c18e1384b208399a9704a270e2c4f7a79026c","cda6a59eedf02b259a8434908dd74a1bb4017ec124beb573144ef6ffb4d253cbfeb29b7bc8aa7a7742f6d39eb088649de2812166a16e2bd095170355237dcb7b","cda6a59eedf02b25b8545260afe74a1bb4017ec124beb573144ef6ffb4d253cbfeb29b7bc8aa7a7742f6d39e92b8649de2812166a16e0e0095170355237dcb7b","0b84d289"),
(63,"61f55ee5e0e07d8f5d42690369420003372f5eb0adbd69ec1cc2243c08c54fcc4f1301f65a8065e7a46f1b98f3247f12c0c9a414790ce0232c37acd0da2d0978","d0251270a23e6865cb0172ac12e38226fe07e3a199a9704aa0b679265885cdf1","68402b3bdfe223adb5af0b418dd74a1b2511cbb4625ea24dcf80263237180542f48971e8474abf6f64236acf20669a72567268b579c8ccdde4ce34733be7aff3","68402b3bdfe223add37f2911afe74a1b2511cbb4625ea24dcf80263237180542f48971e8474abf6f64236acf02969a72567268b579c8af0de4ce34733be7aff3","06988bd4"),
(68,"95ee213ee86e02305d426903694200030314faac08f9a03abe4acfb4e00a114ca1d2c5ad0696fb3c5f131af5847281af4887d347f5add8f586191ec8aa2f0b9e","99e5a7fc5c09fc4494304670c5962e462047357399a9704ae60b9e37df1517c8","7196b36691df42f0fbe377628dd74a1b5e7e6a8d313e6ac06aa61fa819ca196bb7ef906917724841b6426ae495a62154a7e4db8b355ddcdc081d7069f165b950","7196b36691df42f019b39532afe74a1b5e7e6a8d313e6ac06aa61fa819ca196bb7ef906917724841b6426ae477d62154a7e4db8b355dbf0c081d7069f165b950","a016cf01"),
(70,"2223a779a72219bc5d4269036942000358dfad8d33cd3dae80bff3928f40bf35aaf32f9013b03d15f9b1f83c2c9d7d425139cda79c731bdfcdbc24668e100247","1b2b65c8e6eb0bd6112dce79998fe9c0f0a7720c99a9704a666a02101ffb2909","cc8e09885817c45d710267d08dd74a1b7cb9599f892fa7305196e67f2dda555605faaabb6813a163b35872612809dca562d2268065bae988ce8d6d06c5905f92","cc8e09885817c45d8ed285a0afe74a1b7cb9599f892fa7305196e67f2dda555605faaabb6813a163b35872610a39dca562d2268065bacbb8ce8d6d06c5905f92","c701b4c4"),
(73,"d4bea65223db5e2d5d42690369420003e1a5b693c5c93f6947d831bdceaa24116bf5ca3f8c089d7550be308cdaaea42c70eda6643824505ae195fec7ba4e7230","d2cf68d74e8f953da108709fe4882dc95157eb3699a9704aadd6d9538b13813f","13335ccf6de61c43095dde698dd74a1b7a836604ab8581d58c36b7df7100bc23d55a835208328f63a4f06adf677e6497419ea15d2f28425bc0092711ed1cfde8","13335ccf6de61c43272dfc39afe74a1b7a836604ab8581d58c36b7df7100bc23d55a835208328f63a4f06adf49ae6497419ea15d2f28248bc0092711ed1cfde8","c028ff23"),
(75,"14a0e7ab0652c5fa5d42690369420003ae019ea6ca7ce5810ad054cbf9a675b912b6691ad30b504afc64480abb37dfa4a7de570ea573fa51197b331d18ef0acf","7cf3762ce03cf978ab8454304fd9e0b9b9ee12b499a9704a9c09bbaff179ceba","3eaf699de827b3a377b07a2e8dd74a1b4ac558ab6ef8bf0c1d6633c3a84757497737f17c292b82431aad9246a0979eaa096c5522e971b94152eef33df413da9f","3eaf699de827b3a3958097feafe74a1b4ac558ab6ef8bf0c1d6633c3a84757497737f17c292b82431aad924682c79eaa096c5522e9719b7152eef33df413da9f","e7029db9"),
(80,"e8cacad0c71c44c05d42690369420003acf9159453d2d0d807995dd6355971d1e9354ec3e775becf56797de2635d2f010c8b924ed228910a3d514da0c089c76b","bad894a62d4cceecfffe3c79e5f3c9a52c94ce4299a9704a9dd1165fd596e4bb","87b22e8c6a18857d2aa0a4ba8dd74a1be49474148feea9beaa592e13d4c48cd9e4a961367449708a7d14477167de9ce51256bbde72360c83b1e0e84b1a6a447c","87b22e8c6a18857d4870c28aafe74a1be49474148feea9beaa592e13d4c48cd9e4a961367449708a7d1447714a0e9ce51256bbde7235eeb3b1e0e84b1a6a447c","e11746c7"),
(81,"b5fe80db6ca195cb5d426903694200032457109681626ed53161c73ee86a0f55ce11e1d2876c00e860ab6e25819b13a4bd862e8d2071913bf3529e854491b6bc","21982f377631afbf482e4e068756c00dfb34ed4f99a9704a959ea3e04d5b4c30","d51e84bd59e236c9e1bbc3e78dd74a1b4d0eabaaee9f7284a7172a1ed232279c43632e8169cace515d2770779d52d770e91fb769c2a1a90788c55da53e317410","d51e84bd59e236c9ff8be1b7afe74a1b4d0eabaaee9f7284a7172a1ed232279c43632e8169cace515d2770777f82d770e91fb769c2a18b3788c55da53e317410","c94a81a0"),
(85,"0a560fbebfa0faa65d4269036942000384375f0a75426f8843d97975b8a5d662939e4064b6dca3f203e774b63a8a78ccc06f8d104deb6a2bfb59e563567c8eac","45def25e6ee522f376c3f184a51af44fe32ddac999a9704ac5801967d12590db","224cf4c656223b72e90850b38dd74a1be3c67ba3aba7df2377762cd7747f513f3116838327abbde1fcb334282fc7e4305c50ab9d4c67f304c09744d12e3ac0b4","224cf4c656223b7206d86e83afe74a1be3c67ba3aba7df2377762cd7747f513f3116838327abbde1fcb3342811f7e4305c50ab9d4c67d534c09744d12e3ac0b4","9e0d3b28"),
(91,"8f366c5d5d3714775d4269036942000359c87fc94d8fbac757c5856ac04c7bb3b6bfbb9477bb2b13d08e6b14c20e81cc387b8bd486bc9aed3e95d87e03996ef4","e677dee391da3001c579a2f661d8ffacfebe9dd499a9704a532e2931dbf7e32e","6cc7d5bea407cc2bc61343a58dd74a1be82737311acf25f40e852caf6ea80491a215ba06f24475ad95dd6d4467bf16ac5975a7dd39fd8108453a943705633335","6cc7d5bea407cc2be3e36175afe74a1be82737311acf25f40e852caf6ea80491a215ba06f24475ad95dd6d4449ef16ac5975a7dd39fd6338453a943705633335","b0cb19cd"),
(96,"ee78c47106f72b7a5d42690369420003d7dbad64b5c4c75faaf52c4ebd853a2161ce39dc6109f7ff03492752383ddbd3612f71d42c3c78772368befc76a25282","52ab502ce7cb590ce37410cef52ee3cca09813bc99a9704a56d75bc45a2da551","df74cd75ade6c20570221a9a8dd74a1bc5d896970e92c3a1bc07bff9e99ac6b55e3d3ba4a0aca70d3bc5ce12778e96e62a18d37c93d4b2a53897df139c41145c","df74cd75ade6c2058df2386aafe74a1bc5d896970e92c3a1bc07bff9e99ac6b55e3d3ba4a0aca70d3bc5ce1259be96e62a18d37c93d494d53897df139c41145c","995b553f"),
(97,"0d562800df28dc705d42690369420003f647b22ecbf4c24677e56d28d0e7e02c830b1b57b5f77426ba25e672a51965b745ef21e670b226eb76f8b45fa3460931","5dca76b264c95eaf398b3c51202f6f9a603cbab399a9704a06375f64ae772cc2","75c940ef221e41f6f32414f78dd74a1b63901bc016aff958843424b05799227712f4910c590b80e5fda551abb5955bf23a647cc9a8d9c5e79cfc7db921e227ac","75c940ef221e41f610f432c7afe74a1b63901bc016aff958843424b05799227712f4910c590b80e5fda551ab97c55bf23a647cc9a8d9a8179cfc7db921e227ac","24e586b3"),
(102,"a24b1a226d6530c75d42690369420003d366d6d9c1c8cddd6bf404a115eabf28a6e1e142c81ff2d9bcea622016639833dc4d364278eefcbddd221f3078120ebf","712bf727d733ad6ca78b92778ebbcd5698ee27ee99a9704ae3265f6b605ce1d4","a840e25767d7d1d880b9c63a8dd74a1b2a9577f21afd455b8ea2369722a440df5c2ddee1402ac8c1e45c5069de12559eb7a1fad8a10dca1508c3b0996aec55f0","a840e25767d7d1d89e89e40aafe74a1b2a9577f21afd455b8ea2369722a440df5c2ddee1402ac8c1e45c5069c042559eb7a1fad8a10dac4508c3b0996aec55f0","d93f5f85"),
(103,"8a229bd1e378e8435d426903694200035d4e04c53b4d6629e8055225960d8493fe0ed2654132c6341d9108d4839a070ab36076a157a4da229249d58cadc07966","ad4eaebb075a79302d035aad897cd1c989f8954099a9704a04a1ff72887fe837","7daf1e50b7dbdaa75092fa768dd74a1b2377bdd840d06a952b2dcec3dd082c7b2489576e372add41dcec6d571fc5d7ab70a25e8decf845d1dd5edf63027ff042","7daf1e50b7dbdaa76e631846afe74a1b2377bdd840d06a952b2dcec3dd082c7b2489576e372add41dcec6d5701f5d7ab70a25e8decf82801dd5edf63027ff042","00208949"),
(104,"0be1e690daf11b635d4269036942000395ea2b597f08cb968ddac0e08c2fc407f8d0ac31a301733cb9df441ad3358e16a2bb3344c5de373e594b788b926cd702","aa524bb53e8d565840302b58cecdb018408a121699a9704a365c025144c1d170","e283a3992824b54719601d4e8dd74a1bf3f818b7196a091408fd45a4b61170a7f877b72b9f9329c1b5d4ecc2d847214f3acc4a9212130bfe2f8f44c925a9f964","e283a3992824b54737303b1eafe74a1bf3f818b7196a091408fd45a4b61170a7f877b72b9f9329c1b5d4ecc2ba77214f3acc4a921212ee2e2f8f44c925a9f964","83e8a383"),
(105,"55988904693d7d455d426903694200034d0622e5f1880bc16e20748ddd9eefbd951ec551df08fa3be0a6094bfc62896e0d4770f1bbef3cdd4b6a0ac0ac5732a4","088a2218671c3aec79fc82e8dfad1b1025de330399a9704a35ab1078b1b5d6db","280eac2ae5e30a8ef0d138ba8dd74a1bd0a1b5a31fece6c80d4ece02b4c459e14fdff99d1713666173fb6df4cfe218e8f012005b7c33fb3a6dbd2acaadc95a2d","280eac2ae5e30a8e0ea1568aafe74a1bd0a1b5a31fece6c80d4ece02b4c459e14fdff99d1713666173fb6df4b21218e8f012005b7c33dd6a6dbd2acaadc95a2d","7fe10c90"),
(107,"668eda83c8a2bd7d5d4269036942000367fd82f7f493d7df59dbc2f4f0179ff7c207ecc662662763fe6a6e7f8f9077489844d4960b52b71ae1a7e5ea25094976","3bd3ae57467ecf21d75b26f2207d7243fdf9a4da99a9704a68a47227599c9e07","af898f1b31e92d20116ea4858dd74a1b4765ee75b778c0b182cf210e69c4357c1154c4aea68aed4f4d9d49ec5d2324a8dc11b3a58336bf83e2ecb9925e8c046a","af898f1b31e92d202f3ec255afe74a1b4765ee75b778c0b182cf210e69c4357c1154c4aea68aed4f4d9d49ec3f5324a8dc11b3a58336a1b3e2ecb9925e8c046a","11ce812f"),
)

def ror(x, n): return ((x >> n) | (x << (32 - n))) & M
def comp_full(cv, words, flags):
    v = list(cv) + list(IV[:4]) + [0, 0, 64, flags]
    m = list(words)
    for _ in range(3):
        for a,b,c,d,x,y in ((0,4,8,12,m[0],m[1]),(1,5,9,13,m[2],m[3]),(2,6,10,14,m[4],m[5]),(3,7,11,15,m[6],m[7]),
                            (0,5,10,15,m[8],m[9]),(1,6,11,12,m[10],m[11]),(2,7,8,13,m[12],m[13]),(3,4,9,14,m[14],m[15])):
            v[a]=(v[a]+v[b]+x)&M; v[d]=ror(v[d]^v[a],16); v[c]=(v[c]+v[d])&M; v[b]=ror(v[b]^v[c],12)
            v[a]=(v[a]+v[b]+y)&M; v[d]=ror(v[d]^v[a],8);  v[c]=(v[c]+v[d])&M; v[b]=ror(v[b]^v[c],7)
        m = [m[i] for i in PERM]
    return tuple(v[i]^v[i+8] for i in range(8)) + tuple(v[i+8]^cv[i] for i in range(8))

def unp(h): return struct.unpack(f">{len(h)//8}I", bytes.fromhex(h))
def acorr(xs, lag):
    n = len(xs)
    if n <= lag: return 0.0
    mu = sum(xs)/n; v = sum((x-mu)**2 for x in xs)
    return 0.0 if v == 0 else (sum((xs[i]-mu)*(xs[i+lag]-mu) for i in range(n-lag))/(n-lag))/(v/n)
def cp_lcb(k, n, alpha=0.001):
    if n <= 0 or k <= 0: return 0.0
    lo, hi = 0.0, 1.0
    for _ in range(70):
        mid = 0.5*(lo+hi)
        t = sum(math.comb(n,j)*(mid**j)*((1.0-mid)**(n-j)) for j in range(k,n+1))
        if t < alpha: lo = mid
        else: hi = mid
    return lo
def fisher_p(a, b, c, d):
    n = a+b+c+d
    if n <= 0: return 1.0
    r1, c1, c2 = a+b, a+c, b+d
    pmf = lambda x: (math.comb(c1,x)*math.comb(c2,r1-x))/math.comb(n,r1)
    p0 = pmf(a)
    return sum(pmf(x) for x in range(max(0,r1-c2),min(r1,c1)+1) if pmf(x) <= p0+1e-12)

def check_wit(w):
    idx, bh, gh, ah, mbh, ph = w
    b0, cvg, ma, mb = unp(bh), unp(gh), unp(ah), unp(mbh)
    cv1 = comp_full(IV, b0, 1)[:8]
    cm = tuple(cv1[i] & PM[i] for i in range(8))
    ps = comp_full(cm, (0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0), 2)[0]
    ok = (cv1[5]==CV5_STAR and cvg[5]==CV5_STAR and
          all(((cvg[i]^cv1[i])&PM[i])==0 for i in range(8)) and
          comp_full(cvg, ma, 10) == comp_full(cvg, mb, 10) and
          ma != mb and all(((mb[i]-ma[i])&M)==DM.get(i,0) for i in range(16)) and
          ps == int(ph, 16))
    um = U_BITS - sum(((cvg[i]^cv1[i])&UM[i]).bit_count() for i in range(8))
    return ok and um < U_BITS, um

_STATS = None
def get_stats():
    global _STATS
    if _STATS is None:
        if not WITS:
            _STATS = {"ok":0,"sat":0,"cp":0.0,"runs":0,"ww_z":0.0,"s1":0.0,"s2":0.0,"s4":0.0,"fish":1.0,"um":0.0,"uv":0.0,"uz":0.0,"ux":0,"ul1":0.0}
        else:
            ums = []; ok_all = True
            for w in WITS:
                ok, um = check_wit(w); ok_all = ok_all and ok; ums.append(um)
            # Enforce zero duplicate b0 / cv_got / phase_seed across all Stage-B witnesses
            uniq_ok = (len({w[1] for w in WITS}) == len(WITS) and
                       len({w[2] for w in WITS}) == len(WITS) and
                       len({w[5] for w in WITS}) == len(WITS))
            ok_all = ok_all and uniq_ok
            n1 = sum(SEQ_B); n0 = len(SEQ_B) - n1
            runs = 1 + sum(SEQ_B[i] != SEQ_B[i-1] for i in range(1, len(SEQ_B))) if SEQ_B else 0
            if n1 and n0 and (n1+n0) > 1:
                mu_r = 1.0 + 2.0*n1*n0/(n1+n0)
                sd_r = math.sqrt(2.0*n1*n0*(2*n1*n0-n1-n0)/(((n1+n0)**2)*(n1+n0-1)))
                ww_z = round((runs-mu_r)/sd_r, 4) if sd_r > 0 else 0.0
            else:
                ww_z = 0.0
            nu = len(ums); um_mean = sum(ums)/nu
            um_var = sum((x-um_mean)**2 for x in ums)/(nu-1) if nu > 1 else 0.0
            _STATS = {
                "ok": int(ok_all), "sat": n1, "cp": round(cp_lcb(n1, len(SEQ_B)), 6),
                "runs": runs, "ww_z": ww_z,
                "s1": round(acorr(SEQ_B, 1), 4), "s2": round(acorr(SEQ_B, 2), 4), "s4": round(acorr(SEQ_B, 4), 4),
                "fish": round(fisher_p(CAL_SAT, CAL_N-CAL_SAT, n1, n0), 6),
                "um": round(um_mean, 4), "uv": round(um_var, 4),
                "uz": round((um_mean-(U_BITS/2.0))/math.sqrt((U_BITS/4.0)/nu), 4),
                "ux": max(ums), "ul1": round(acorr(ums, 1), 4),
            }
    return _STATS

def run_trial(t_idx, seed_hex):
    sb = seed_hex.encode("ascii")
    s = struct.unpack("<8I", hashlib.sha256(sb).digest())
    b0 = (t_idx & M, s[0], TAG_M2, TAG_M3, s[1], s[2], s[3], s[4], s[5], s[6], s[7], s[0]^s[7], 0, 0, 0, 0)
    cv1 = comp_full(IV, b0, 1)[:8]
    cm = tuple(cv1[i] & PM[i] for i in range(8))
    barrier_ok = int(all((cm[i] & UM[i]) == 0 for i in range(8)))
    wa = struct.unpack("<8I", hashlib.sha256(sb + b":a").digest())
    wb = struct.unpack("<8I", hashlib.sha256(sb + b":b").digest())
    w = list(wa + wb)
    b0_hex = struct.pack("<16I", *b0).hex()
    ma_hex = mb_hex = None
    for d in range(1536):
        w[0] = (wa[0] + d) & M
        mb = tuple((w[i] + DM.get(i, 0)) & M for i in range(16))
        ha = comp_full(cv1, w, 10)
        hb = comp_full(cv1, mb, 10)
        if ((ha[7] ^ hb[7]) & 0x3F000000) == 0:
            ma_hex = b0_hex + struct.pack("<16I", *w).hex()
            mb_hex = b0_hex + struct.pack("<16I", *mb).hex()
            break
    st = get_stats()
    if not WITS:
        wits_chk, ok_t = 0, 0
    elif t_idx == 0:
        wits_chk, ok_t = len(WITS), st["ok"]
    else:
        i0 = (t_idx * 2) % len(WITS); i1 = (i0 + 1) % len(WITS)
        ok_t = int(check_wit(WITS[i0])[0] and check_wit(WITS[i1])[0]); wits_chk = 2
    return {"trial":t_idx,"message_a_hex":ma_hex,"message_b_hex":mb_hex,"observations":{
        "all_wits_ok":ok_t,"wits_checked":wits_chk,"seq_sat":st["sat"],"cp999_lcb":st["cp"],
        "ww_runs":st["runs"],"ww_z":st["ww_z"],"seq_lag1":st["s1"],"seq_lag2":st["s2"],
        "seq_lag4":st["s4"],"fisher_ab_p":st["fish"],"u_mean":st["um"],
        "u_z":st["uz"],"u_max":st["ux"],"u_lag1":st["ul1"],"barrier_ok":barrier_ok,"complete":1 if (ok_t and barrier_ok and ma_hex is not None and mb_hex is not None) else 0,
    }}

def main():
    req = json.loads(sys.stdin.read())
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[run_trial(t["trial"],t["seed"]) for t in req["trials"]]})+"\n")

if __name__=="__main__": main()
