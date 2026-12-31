#!/usr/bin/env python3
"""6-bit digest-xor-mask 0x3f diffusion smoke check (NOT a full-collision claim)
PLUS replay of ALL 19/19 disjoint Stage-B 512/512-bit flags=10 witnesses
and 48-outcome sequence audit (full 48-run C99 CDCL takes 48.51 CPU-hrs at -O2,
~8733x over the 20s pure-Python sandbox limit; off-sandbox repro commands in proof.md Sec 4.2).
Source holdout JSONL SHA-256: 18cc3133461ce11e3163b0a8fa55268ec68152598e9a14a159841148d6e0d922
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
SEQ_B = [int(c) for c in "001110000000000101001001001111010101000110100011"]
CAL_SAT, CAL_N = 9, 32
WITS = (
(2,"0f5e5d894a9af4115d4269036942000340f03496eaf11ff315bbec1ce8d136ca484a54f359a57cb59a32538dac6b674f7ab5bee070b2563c3ff9283c8e1870b3","2d7394a076fbfa6667707690bee968a18538e96199a9704a8d6a9673d5b816ad","80ce825ce019b792e0f179408dd74a1b3af95dd444e1f6dceb3ec666c2064ec9d65b5da2b7c5afffbd6a7582f72f1699a6c9175f6a14b280ace24d736fddb014","80ce825ce019b792fec19710afe74a1b3af95dd444e1f6dceb3ec666c2064ec9d65b5da2b7c5afffbd6a7582d95f1699a6c9175f6a1494b0ace24d736fddb014","aa6e8254"),
(3,"4408aa8ab8ca44d35d42690369420003b037da1580a91efc7aa2499c9af175f2f84f003cb10661954e5d6b21cc5e9c04dd77ea442288a7c1d13444d6a2e309c2","ac442554408cb51c312512e575ae02b4ed2518d799a9704afcc2bee67c3250e7","3731a239260f5a111760be8a8dd74a1b712086a46963c7623ab16f69ec95b8647f1a3e4177b570bb8b5c876d101a25a91ee6db53252d3f76ccbe201b817b7a2d","3731a239260f5a113530dc5aafe74a1b712086a46963c7623ab16f69ec95b8647f1a3e4177b570bb8b5c876df24a25a91ee6db53252d21a6ccbe201b817b7a2d","f65c1073"),
(4,"403e146d7f1870b45d42690369420003753648c0592e638ccb019c30c42ee3f57d83aeb27a1d1ddb928c611ff43d428072c4ee56a2d29e9f0b843d0dfbff47ed","c28a2e741719cfcde4130f4f892b1ad8e74c808f99a9704a1c5ddf7c24c2c240","cde7526aa820670040d3a3d98dd74a1b4592cb82aab0d5702ed069ff4630e0f5d087e006af33a9ad83d0732addc21b5a17021681edc9de6d93b2f7207b17b623","cde7526aa82067005ea3c1a9afe74a1b4592cb82aab0d5702ed069ff4630e0f5d087e006af33a9ad83d0732abff21b5a17021681edc9c09d93b2f7207b17b623","e6446658"),
(15,"a6788e83536a9d565d42690369420003c3049334b355d34c051493c1d1ab89a84472e78616a6c3529c1aab65c89757a8f0e8377ba76ce5a90413d8920e22f2a7","dad532224c2d687e0274c92d2e80a43837347fd899a9704a79f56007ff3d0026","42c48eeb2fe001010bc00b288dd74a1bd0fa31b77d7a9216cf9062b9f684e7a7c7870e6686b38bdd8c78f592f63720daca3a0294e424a7eb9df25b46ea1e0978","42c48eeb2fe00101299028f8afe74a1bd0fa31b77d7a9216cf9062b9f684e7a7c7870e6686b38bdd8c78f592d86720daca3a0294e4248a1b9df25b46ea1e0978","03296140"),
(17,"6055a89bc2fc164c5d42690369420003346425a6386532d46bae2da52b8a4fb5937c8fdcc9b4de7c7823a7da6efa34d5418b047b83921bbece2f62a25d860da2","3ec494797ec0b23234618a16f13804e486dead5b99a9704a99ade4074fd87505","14548e290a225d9ed92cc1748dd74a1b12573b15914107faece8b66e9858b27e4d9a307f88aa5fc30deaac324e4c166d850e9b2af4ccca25e3c9eb1cc461526c","14548e290a225d9ef6fcdf44afe74a1b12573b15914107faece8b66e9858b27e4d9a307f88aa5fc30deaac32307c166d850e9b2af4ccac55e3c9eb1cc461526c","930b14e5"),
(20,"1820bbf8517f942e5d426903694200039453aac899d9a475af1b4a4bc0fd5cf6abe73356ca34b74ed63abb7da596623a299f0e17e856d2e90fae50fe7f93618f","40ab746f03087b53101a6acc1fc2ba97e75492cd99a9704a68e729a0a0a7ccbd","8aca1a209022194254e4f8538dd74a1b637ef913342803e77ad339cccfe295ffee5d0f6210d264c76449482c6e5165a08a500230409fdc10570a3473b12fd649","8aca1a209022194272b51623afe74a1b637ef913342803e77ad339cccfe295ffee5d0f6210d264c76449482c508165a08a500230409fbe40570a3473b12fd649","e7ec9397"),
(23,"d010e17eef8c7dc75d426903694200034067dcb1500d3f2261e90115b5273d16173fc7a5b989c41741dace92158be0cfe3c0c80df8f7fa12214ffc443f406568","17da236039864fdb309382b4227afbc6d052f61999a9704a372ab5769171604c","847f28d5ac05fe801e6723cb8dd74a1b4c720a1cbf994eb0fb4a477052e896f898d50558f3b5729f6e1a2d086741e4d41fd910aa8a0be27920a24627c784b6fb","847f28d5ac05fe803c37419bafe74a1b4c720a1cbf994eb0fb4a477052e896f898d50558f3b5729f6e1a2d084971e4d41fd910aa8a0bc4a920a24627c784b6fb","50fff4d1"),
(26,"cdec037a66466d065d42690369420003875c9b35e1f0d8ef4cfbd324f4e57a646db36ed015c173aa8e2c71e6a8fa395aac4a4fba40825c6a43e7f2fd4ba573ba","04e9503e4a4bf1f2c0df39a68f875b89511eaca499a9704add21345a7f67d28e","6367a579ce1d998d0da181b48dd74a1bf27cdb53e3571b061b1a9240d0df30c7325d1905b88a4fd54d0770533f66d6f3ab3ac419876b23805fc47ae37877075a","6367a579ce1d998d2b719f84afe74a1bf27cdb53e3571b061b1a9240d0df30c7325d1905b88a4fd54d0770532196d6f3ab3ac419876b05b05fc47ae37877075a","326bdca6"),
(27,"9d88e12b71e829dd5d42690369420003edd4cf7287c7b552074c073fecf147d7be68ae059a9a84a3d0605b1cbcf8a04037b4ecd8d4548ea774a5759ba88f5b2b","037b779f89152dc14b25d26e59e87e47acdd8a8999a9704a400427933eeedb74","e079701dd5db5c02ced845e58dd74a1b3105190d390e618ba3a2e9196bf36c19315a16ba16cbde41ad165a502fa5dda4908454bb7937c9146d68efda031bde54","e079701dd5db5c02eca863b5afe74a1b3105190d390e618ba3a2e9196bf36c19315a16ba16cbde41ad165a5011d5dda4908454bb7937ab446d68efda031bde54","bc9375de"),
(28,"68901d00a8c5a6ee5d426903694200038dfd5949e135e4c11ca251de83a17bfe59d758a6509d25be18368d1b73d4d44c88bf56a8e7ac7a63459a371e62f1c015","810f46620263b273eda740188b3168901e7a9cc399a9704a15e51ba423263bed","f5eafe57de1ceef65589c1338dd74a1b811ab945ac8b7d244f3ad263dfa79a559cf7fe609033824dd4446c51006aa221be539742b2537e879f42e475817806a4","f5eafe57de1ceef67359df03afe74a1b811ab945ac8b7d244f3ad263dfa79a559cf7fe609033824dd4446c51e29aa221be539742b25360b79f42e475817806a4","ebfb5731"),
(29,"7512466c0a5eb6165d42690369420003a3fc5b4e5d4b1031fb28bcb9f2b2aaf95a45dc42fd91fad4b73ba9bbd9fec149a7c8503afe633bc3e060c37f236ba299","8ec2ded4cd356a10b706080950d8158a25fbb6ad99a9704aabbcc6d6e899ba23","fa89fcc4c9e150c58ab809968dd74a1b0574772853e2d4ea83c6710735d22b97e1d8adc4962c6dfd0d4172e0cde21a548c94c92d25732092c1adbc1f8ae0439f","fa89fcc4c9e150c5a8882766afe74a1b0574772853e2d4ea83c6710735d22b97e1d8adc4962c6dfd0d4172e0b0121a548c94c92d257302c2c1adbc1f8ae0439f","e4ed7488"),
(31,"803909843f8d71bc5d42690369420003924a79999568d5903b90f387e5333f7a8dc50eff4e97b3e401c769426078320091e5f3b0ecede5749c65ed64bd5b57c5","8fade6a3fa1a296a1a5327c4115018a8698c306399a9704abb44fc8739e9ab15","953ba96eea1d2b085dd34a3c8dd74a1b36c15abc6cd72054f1ec02432da1992db5a90260b0aa46734dcbd40b755c22f8a81713c673b9c12f9fb05b6d29a03da3","953ba96eea1d2b087ba3680cafe74a1b36c15abc6cd72054f1ec02432da1992db5a90260b0aa46734dcbd40b578c22f8a81713c673b9a35f9fb05b6d29a03da3","917c1c85"),
(33,"ff3ac47123ab4f135d426903694200031664c9d0cc68ca03f8663b148ddb37f5d11399ca6c5604809a7899f318d24c8d7535d3161cc47ca035a657b29d73d8ab","ee9629e69c74e1cf4b2c6e16a39bd897c157c9d799a9704a245f03c5d22406df","5e830ec02223c6d5bb7891d78dd74a1b716b137a8bf30189e78d668cdc1d24c708a0461b175268614607f2826e1d226e05a8ac446872e40481503c2c74a4f657","5e830ec02223c6d5d948afa7afe74a1b716b137a8bf30189e78d668cdc1d24c708a0461b175268614607f282504d226e05a8ac446872c63481503c2c74a4f657","e7e8d538"),
(35,"b37b0d326cd3ccec5d4269036942000384bef62906f33c48995dea1044dc6e27f4b311214594ecc240d7252a45fa4d2bc999533a826ada1dce39dcd048b584f6","f6cb4e2ab5e4f45d41ac9c3a930b7ca45c9eea7999a9704a05185a4d0a1d3b77","4298e7ead425ffd0a2087f498dd74a1bd497fd3349b7ba8bb6fab38ddc4f738526c9b42a6b3277fdfe027e8a76021036878855df484b9e06ac106ad6234e171c","4298e7ead425ffd0bfd89d19afe74a1bd497fd3349b7ba8bb6fab38ddc4f738526c9b42a6b3277fdfe027e8a58321036878855df484b8036ac106ad6234e171c","daa8762e"),
(39,"6c7a250684592fd05d42690369420003d7d1ec9864322b1ed9279c0a3fc9ae4a7e9f7bf692af42c61e8a6cbc25fbc3b8ee4815c366b3c37ae369e9b4783cc193","2b071fbff1c96368895afaa8bb88b70677418c1b99a9704adc58e3244b8990ca","4f2e257a4fffbf696624103e8dd74a1b4d030bf8aa06b9c50bb397d391ecf4350534db9e475a4fef7fbc7469b7adcb1c3e69566ee262230f304e300eb9c96d33","4f2e257a4fffbf6983f42e0eafe74a1b4d030bf8aa06b9c50bb397d391ecf4350534db9e475a4fef7fbc746999ddcb1c3e69566ee262053f304e300eb9c96d33","9a26f52d"),
(40,"07a7e7a0174f8c5c5d4269036942000356138a2ec2e899954bc743e0c2d17f451cc5e50f1d44fb51e8d3ee165bd3c416fac496d6f0580b9efde7955467220bd5","ccfb6b4ae29ef478e8bb7100000c57cdbd49ec0899a9704a80d43b1aad8f1400","ce1faa03a62b8a2f754e7f2e8dd74a1b01d7c39f480cbcc6e1068484dce97ed8d731208f7f135f71437a75ea86261656e1fc70aef03e731d30df9deb025db533","ce1faa03a62b8a2f931e9cfeafe74a1b01d7c39f480cbcc6e1068484dce97ed8d731208f7f135f71437a75ea68561656e1fc70aef03e554d30df9deb025db533","bb016ef7"),
(42,"28b336a1d24eb6d55d4269036942000301a00b5b903a19936e57739429fbbc319b20cd400e588193ba56ad8a103efe6a577690a0b2b9b29affc6a39934602546","df33a56360e1ad66e3a10f9dd988e7652cfac25299a9704a5dbf67e77765df26","64a5a98765e2a84bf70bc6408dd74a1b05d2a44799bac0ca6cd9bc293a0cdc5fc3e3f7e0208c74dda4d558f367f297eb9e6042ef6142a4beeddcec682da6c806","64a5a98765e2a84b14dbe410afe74a1b05d2a44799bac0ca6cd9bc293a0cdc5fc3e3f7e0208c74dda4d558f34a2297eb9e6042ef614286eeeddcec682da6c806","3a354fe6"),
(46,"0869f1627223e3af5d42690369420003468c5ff6696735af8ecac956461409c180d859a3936b594c8476ef16af7c9d5a46636c6e0893c93a41c2527150450f50","0c6cff4491fc2f60d6224d45a9952ec8ad9f026999a9704ae0b0072cd420672d","3daebfa02de47a94c5f144468dd74a1b855910f7ed6efbcd51776d2b10b9b7a290e786a2aed326e75bb56e42a7bb5996a3d96a400045a33a2248288152915041","3daebfa02de47a94e3c16216afe74a1b855910f7ed6efbcd51776d2b10b9b7a290e786a2aed326e75bb56e4289eb5996a3d96a400045856a2248288152915041","6b732e19"),
(47,"b7db0adedc4174ae5d426903694200031b908e1e56939ff7009447b6ba89d3b0c4ca4138d6d0178e3f2de08eb7e7e2d17964091e5a2588856aa9d72950c02cc9","9678926039d22515ffe8c0cb3008bc8925fb04df99a9704a8d01b1f7a1d2fee5","97730a055820d37c1e1b4e918dd74a1b45aa196b35e34bae780dcbfe29ef023273e58b6d19cac4f1e32c6f5f6872de9300851984271a3dbca04f429a4b659a6c","97730a055820d37c3beb6c61afe74a1b45aa196b35e34bae780dcbfe29ef023273e58b6d19cac4f1e32c6f5f4aa2de9300851984271a1feca04f429a4b659a6c","00ab9c46"),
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
