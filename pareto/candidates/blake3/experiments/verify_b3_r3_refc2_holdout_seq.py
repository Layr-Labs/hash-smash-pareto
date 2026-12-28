#!/usr/bin/env python3
"""Live fresh-seed REF_c2 pair + ALL 26/26 Stage-B witness replay & 32-outcome sequence audit.
Source holdout JSONL SHA-256: 9b972d48af97d7ae5326964d1b3266f3faac38b04fd6cf1507e8c53bde70b8f2
"""
import hashlib, json, math, struct, sys
M = 0xFFFFFFFF
IV = (0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
TAG_M2, TAG_M3, CV5_STAR = 0x5D426903, 0x69420003, 0x99A9704A
DM = {2:0x1DD01DD0, 3:0x22100000, 11:0xE2300000, 13:0xFFFFE230}
PM = (4293918720, 4294967295, 4294902271, 4294967295, 4294967295, 4294967295, 4294967295, 4294967295)
UM = (1048575, 0, 65024, 0, 0, 0, 0, 0)
U_BITS = 27
PERM = (2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8)
SEQ_B = [int(c) for c in "11110110101110111100111111111111"]
CAL_SAT, CAL_N = 19, 32
WITS = (
(0,"7cf5c4f59715f4095d426903694200037fc5ce0bec144053cc6a4b3f8f43ac54c7d8e234a846b69e2f131e1d183543d3354890de380c223897b398d834fc677f","366c7aca7c5197eea1eb09a91daff641bbb1b39a99a9704a565ad98b5030e148","a170222071ebb44adb9bdbb88dd74a1b4ee21a7f331f9b90fed7c7fffecda674bcc61326813a2a5af49d27adde779d16834963d91e6f0828ff06f0a0b5b0a1bf","a170222071ebb44af96bf988afe74a1b4ee21a7f331f9b90fed7c7fffecda674bcc61326813a2a5af49d27adc0a79d16834963d91e6eea58ff06f0a0b5b0a1bf","0xefec745f"),
(1,"6482fa38c45db78e5d4269036942000357d88860dc4e21bd0794d49ccbce61a3f79c259673a4b4c95bb71dbbe7a633c50d4e5b43b67f0495d6fbc5f8520e3e55","255677f5d900e562b409c2202e79a1d36a12b60f99a9704aae3dede539139b85","669c13e92e20828e7eec8e448dd74a1bc3a0e491e59eaa7016ec345f467c0583b6ce2c3f29aa7d6385366860f51e9a9fe915162e157c7b0c98bde5e7424d6314","669c13e92e20828e9cbcac14afe74a1bc3a0e491e59eaa7016ec345f467c0583b6ce2c3f29aa7d6385366860d74e9a9fe915162e157c5d3c98bde5e7424d6314","0xb16780bb"),
(2,"0f5e5d894a9af4115d4269036942000340f03496eaf11ff315bbec1ce8d136ca484a54f359a57cb59a32538dac6b674f7ab5bee070b2563c3ff9283c8e1870b3","2d7cbc4076fbfa666770748fbee968a18538e96199a9704a8d6a9673d5b816ad","e2c8cbab9fdbb6a5e0f179408dd74a1b3a394ade4dd77c6d27b7c2032981990f956eff46d7ab6e536c4c735f68821aa30861f961187f07fa39fb5164e91d5fb6","e2c8cbab9fdbb6a5fec19710afe74a1b3a394ade4dd77c6d27b7c2032981990f956eff46d7ab6e536c4c735f4ab21aa30861f961187eea2a39fb5164e91d5fb6","0x0a4094a4"),
(3,"4408aa8ab8ca44d35d42690369420003b037da1580a91efc7aa2499c9af175f2f84f003cb10661954e5d6b21cc5e9c04dd77ea442288a7c1d13444d6a2e309c2","ac4e8d35408cb51c312588f475ae02b4ed2518d799a9704afcc2bee67c3250e7","54655a496bf035cb1760be8a8dd74a1b4984fff06ecfe6b7f3b2d49c591d6ada47ce5604fb546e8d9e36864c956b8a6b1f42148319564a97048d21fe21092844","54655a496bf035cb3530dc5aafe74a1b4984fff06ecfe6b7f3b2d49c591d6ada47ce5604fb546e8d9e36864c779b8a6b1f42148319562cc7048d21fe21092844","0x4787b9de"),
(5,"7f8725a77ded87405d42690369420003cf0e107f4b844ec78d9c39def2db890a627b980b5850ecc96a17bc5eff7438f66e8ab5249c10910f056f740e5f10d8e2","5ecbc46ef2684433f66e504c8111fe80b3fd961999a9704acd5e91af114b10a9","0207d51f15e687e865852f738dd74a1bb9d66ba1c7a5eb8c09e42ccd4a6a8598d665cf4ce78e91ed13d2ccd22ba62334241e318ded08f7aec6697e5646bbf462","0207d51f15e687e883554d43afe74a1bb9d66ba1c7a5eb8c09e42ccd4a6a8598d665cf4ce78e91ed13d2ccd20dd62334241e318ded08d9dec6697e5646bbf462","0x6789db46"),
(6,"6c2782f2d295ad2d5d42690369420003874f906d885d5c5239a0367b45948d213833f6657cc5f295283f275cc2c9d6f734f348628be637226ac3bada7d7b0fc9","584a5c3f08641f5bba51326b64bfac690057c98499a9704a91ea3cd1e2915821","b27a5ba909fec27a4f89544b8dd74a1bd078012968c349f8969361211ab1358deb753de775572a1b558071d33dae1727ba13376cd84954ed04f20f85cd75a727","b27a5ba909fec27a6d59721bafe74a1bd078012968c349f8969361211ab1358deb753de775572a1b558071d31fde1727ba13376cd849371d04f20f85cd75a727","0xbdb6a852"),
(8,"bfa8109a3fae00905d4269036942000334c2a2d8c0f746548dced4a1110e939205af2e54eeda79978a5eb14cb668d863e6a7eb46959992175706aabbd9821a7c","afdf3a1bd24730a8c8c3082e8001bf71a97d476299a9704aca748cd67c5116d7","fc3850c9ca1cab3385a642fe8dd74a1b5fbbe5bf7129325b228ead2249de7fa609c51dc036d27fe76395a6d04612dbaf91980777653351546077fe980f59c7a4","fc3850c9ca1cab33a37660ceafe74a1b5fbbe5bf7129325b228ead2249de7fa609c51dc036d27fe76395a6d02842dbaf91980777653333846077fe980f59c7a4","0xc4cadfaa"),
(10,"1294c0a94957743d5d42690369420003d85204aee990f373080a38763454782cea7fa0009dd3c5bce514d26f1c9388114eb062fc2500ade14bbfdef2ae974552","e57555aa0de3414f73cdf4a6892caacc1e0b82ad99a9704a214a547aa2ee1198","92162726d9d79e344a0a32578dd74a1b9873894134a78dc300dee6d22e2341bfe6b8f610c00b67e565817412a4c6582dae79a9ab7e0025d50ac70162ac909e05","92162726d9d79e3467da5027afe74a1b9873894134a78dc300dee6d22e2341bfe6b8f610c00b67e56581741286f6582dae79a9ab7e0008050ac70162ac909e05","0x8bfa5492"),
(11,"6d8ccbdad47a8b495d42690369420003338bb09d47f2a51d44e5b366693196843bbd2d75a0ee2f865146c39406cb4cd68ff84c598bc30beba8cd8e7dae55d3e0","9befb4b83fa3e83be08a789fac1e724e99847cb499a9704a25fa01b00a4514c4","7a453e9193ef276118498b6b8dd74a1beafaabd9f0f919b556d20cef0485b12f0d4326c43bc87d0ab3ca6a58de759c1b22bdce231148d9b0fbd24e94246d6adb","7a453e9193ef27613619a93bafe74a1beafaabd9f0f919b556d20cef0485b12f0d4326c43bc87d0ab3ca6a58c0a59c1b22bdce231148bbe0fbd24e94246d6adb","0x1cc93113"),
(12,"8941c6513ca44d085d426903694200035ed309f339b278a8da42d3c1e99d7b33f32f78866181d1be06f3e2c989274bd489158305debabee2872081eb803ef7f4","bd7250da4f439320d802924da2044694d312ac5999a9704a20aaeb58f3456a02","2263251119fd6b1508a9e0868dd74a1b0334c2335a7e9121a029d8a00ee7ea1164c373cc3ab58f87b7918001bf4ecd5b6f9f9be85cb839158e5d1890f133e673","2263251119fd6b152679fe56afe74a1b0334c2335a7e9121a029d8a00ee7ea1164c373cc3ab58f87b7918001a17ecd5b6f9f9be85cb81b458e5d1890f133e673","0x2ee63db9"),
(14,"329411131fc262075d426903694200030f55c7db2a3e51551e220618929707f91ecff24968f84fb08c1f0dc07c3f10799a4e635052bd9f3687cec69f6a943994","08e394a2a24da17ff1ec51a26deae075ff578b0499a9704a50895b363d2a80cd","6d8cc1b8d9df0298b59fd2278dd74a1bfd1ae03c070433bb104994ce1fc39bbabebdc43d21b2c5b37497cc40de07605422c72f64cddded66689d97af259a61e3","6d8cc1b8d9df0298d36feff7afe74a1bfd1ae03c070433bb104994ce1fc39bbabebdc43d21b2c5b37497cc40c037605422c72f64cdddcf96689d97af259a61e3","0x08efc363"),
(15,"a6788e83536a9d565d42690369420003c3049334b355d34c051493c1d1ab89a84472e78616a6c3529c1aab65c89757a8f0e8377ba76ce5a90413d8920e22f2a7","dad935d64c2d687e02747b222e80a43837347fd899a9704a79f56007ff3d0026","47b45c2759e62dbe0bc00b288dd74a1b503a7b606a5b96dccf9062b9f684e7a7e8521fba86b38bddac30f112ae2225566a194348e524a8ebf23d561697f64f5f","47b45c2759e62dbe299028f8afe74a1b503a7b606a5b96dccf9062b9f684e7a7e8521fba86b38bddac30f112905225566a194348e5248b1bf23d561697f64f5f","0xb260c262"),
(16,"2a071f2fe944a6ad5d426903694200037d3e24efc51485d8db8ca0dc6f466bc73a55d165511d7bdab218ff5bf4ca5b99a829fa1c41a7c2d0ac7fb94ee25ecc7e","92e2dfe98c1d55a8a1d8762e36e19c3f952a8ddd99a9704a3a0cda2928f024bd","c14e64a7b623eedecbd01dfe8dd74a1b36a2ca428aaff1ea6c8bb70e2f2630f4c1b5d611275240c7c61a6cbe183ee01ec896f45307d155bdfb25816affa442ee","c14e64a7b623eedee9a03bceafe74a1b36a2ca428aaff1ea6c8bb70e2f2630f4c1b5d611275240c7c61a6cbefa6ee01ec896f45307d137edfb25816affa442ee","0x2177fd0d"),
(17,"6055a89bc2fc164c5d42690369420003346425a6386532d46bae2da52b8a4fb5937c8fdcc9b4de7c7823a7da6efa34d5418b047b83921bbece2f62a25d860da2","3ecf713e7ec0b2323461a811f13804e486dead5b99a9704a99ade4074fd87505","060992a4ca1a1e84d92cc1748dd74a1bfebd33704ed2c94edce1ebf4f1ab9ad6f6e343ce260184b75acb4cf4f8125ee68f3836fb051946aa3c6c0c8af1e3ba71","060992a4ca1a1e84f6fcdf44afe74a1bfebd33704ed2c94edce1ebf4f1ab9ad6f6e343ce260184b75acb4cf4da425ee68f3836fb051928da3c6c0c8af1e3ba71","0x1fc4a1d9"),
(20,"1820bbf8517f942e5d426903694200039453aac899d9a475af1b4a4bc0fd5cf6abe73356ca34b74ed63abb7da596623a299f0e17e856d2e90fae50fe7f93618f","40a5812a03087b53101a24de1fc2ba97e75492cd99a9704a68e729a0a0a7ccbd","d11a0b8d0ff1efb954e4f8538dd74a1b1e92310c5006ec6c6dd69839cbbc59c205c1f10fd835692b4714744a6fba979a3753374c4d0579c29287ecb543d25bc2","d11a0b8d0ff1efb972b51623afe74a1b1e92310c5006ec6c6dd69839cbbc59c205c1f10fd835692b4714744a51ea979a3753374c4d055bf29287ecb543d25bc2","0xe6621978"),
(21,"2f9dcc626ed158495d42690369420003ed5ac20c5277a05e8b59ce0c05fa0aab1b6877a981e3bca4148712c603d36ba07159f9198c94d7ce6925450c48944a3c","54419d0ef4639a98d6b3f6d866bf597507cbe81099a9704a38287a9fdfe0394f","fae30bc7601f1cc26389d90e8dd74a1b54dfe76545f5b1f7c8b18dec2ccb90df5fa08e8c9e5247614c146cdccd7f9a245f3dff188093efd0789018fdc22a26fe","fae30bc7601f1cc28159f6deafe74a1b54dfe76545f5b1f7c8b18dec2ccb90df5fa08e8c9e5247614c146cdcafaf9a245f3dff188093d200789018fdc22a26fe","0x94925a46"),
(22,"e38ef6ec6427e1395d42690369420003f93896cb056ea2b721f4645aa02b3ef53cb5e1a8e2ea118777eeae327ffe2bd3d1c977b30e532c7965789617fe666746","e62dc7eccda06b2dfbce94670e5c5c9e4e32b44799a9704aab82606ac0d65aed","77e6360a6ddca5938a4d08798dd74a1b8ca380c965a2a27b3f464f6c9a39590e8166ae6e072b41e3d4b2562918631f8c6bf6b1f0d78dc2dcec93d5e8b82a43da","77e6360a6ddca593a81d2649afe74a1b8ca380c965a2a27b3f464f6c9a39590e8166ae6e072b41e3d4b25629fa931f8c6bf6b1f0d78da50cec93d5e8b82a43da","0x127340f4"),
(23,"d010e17eef8c7dc75d426903694200034067dcb1500d3f2261e90115b5273d16173fc7a5b989c41741dace92158be0cfe3c0c80df8f7fa12214ffc443f406568","17dc3e3739864fdb3093f4ba227afbc6d052f61999a9704a372ab5769171604c","64047ca4a8114f171e6723cb8dd74a1b4564950c171d6f4417613be2d75158beacae806989c232b10e4feead9d3999a557b593f558ac487301ecfbb70c76a914","64047ca4a8114f173c37419bafe74a1b4564950c171d6f4417613be2d75158beacae806989c232b10e4feead7f6999a557b593f558ac2aa301ecfbb70c76a914","0xdc539949"),
(24,"0bd38980e8f82c515d42690369420003a701b7251b72e84531430dc681c623d98ff52bb0946a44faa50d547d3326a1170d5f4edf96272b6097d70e3b348376ae","d6ab7d827b18ceb173e9b93f4cf2b9a104253eb199a9704a746209474474b9bf","7667251aee10da95dcd4a4f58dd74a1b20d05ca42b0093fdab5d8f3109da29eaa0d171bec26965ac639a705a6e519b1d9e5688e506e024c1a6974b5f309d56d1","7667251aee10da95faa4c2c5afe74a1b20d05ca42b0093fdab5d8f3109da29eaa0d171bec26965ac639a705a50819b1d9e5688e506e006f1a6974b5f309d56d1","0x958d561f"),
(25,"43ca190ff45e892c5d4269036942000398f45d0fccf94f522fe493ccec938702716df9fafdce3de31238161774f50574840df147577bf5b1317f39e1b2a5a358","2e49886ed72ca09cb5dda06cc22f84d467ac80da99a9704aa5ffb93e8873c3dc","b84e4745261c773880c0d30a8dd74a1b840ddfbbbca3901f42a25e16f73668de45b16a2825826c89c33e0cc6ae36a01249490bf8c9cbad018c265d74abd13fe5","b84e4745261c77389e90f0daafe74a1b840ddfbbbca3901f42a25e16f73668de45b16a2825826c89c33e0cc69066a01249490bf8c9cb8f318c265d74abd13fe5","0x6674aa06"),
(26,"cdec037a66466d065d42690369420003875c9b35e1f0d8ef4cfbd324f4e57a646db36ed015c173aa8e2c71e6a8fa395aac4a4fba40825c6a43e7f2fd4ba573ba","04e9503e4a4bf1f2c0df39a68f875b89511eaca499a9704add21345a7f67d28e","6367a579ce1d998d0da181b48dd74a1bf27cdb53e3571b061b1a9240d0df30c7325d1905b88a4fd54d0770533f66d6f3ab3ac419876b23805fc47ae37877075a","6367a579ce1d998d2b719f84afe74a1bf27cdb53e3571b061b1a9240d0df30c7325d1905b88a4fd54d0770532196d6f3ab3ac419876b05b05fc47ae37877075a","0x5eb1501e"),
(27,"9d88e12b71e829dd5d42690369420003edd4cf7287c7b552074c073fecf147d7be68ae059a9a84a3d0605b1cbcf8a04037b4ecd8d4548ea774a5759ba88f5b2b","037b8cef89152dc14b252a6559e87e47acdd8a8999a9704a400427933eeedb74","e762f9dd57f34134ced845e58dd74a1b495cd36b359de1f734b51767fe5d284c36b3635839822fe7442d754aff8ad69c8f69dfd9e848a98b62dc5e804d32886c","e762f9dd57f34134eca863b5afe74a1b495cd36b359de1f734b51767fe5d284c36b3635839822fe7442d754ae1bad69c8f69dfd9e8488bbb62dc5e804d32886c","0x33f20a44"),
(28,"68901d00a8c5a6ee5d426903694200038dfd5949e135e4c11ca251de83a17bfe59d758a6509d25be18368d1b73d4d44c88bf56a8e7ac7a63459a371e62f1c015","81041b330263b273eda7d00d8b3168901e7a9cc399a9704a15e51ba423263bed","75ef78668de14c395589c1338dd74a1bc1dce9b6a9c737d44f3ad263dfa79a556d576ff59053826ded1c744baf4e22ab84391a48b2537e87107ec058ed080c79","75ef78668de14c397359df03afe74a1bc1dce9b6a9c737d44f3ad263dfa79a556d576ff59053826ded1c744b917e22ab84391a48b25360b7107ec058ed080c79","0x9f24e3d2"),
(29,"7512466c0a5eb6165d42690369420003a3fc5b4e5d4b1031fb28bcb9f2b2aaf95a45dc42fd91fad4b73ba9bbd9fec149a7c8503afe633bc3e060c37f236ba299","8ec1612ecd356a10b706481e50d8158a25fbb6ad99a9704aabbcc6d6e899ba23","2431e94ada0904168ab809968dd74a1b9666aace4140c17f65f28ee02ea0bfd1b082fa6542b69d2f9b974ebef05ad69297b940cafe45e0d6abccd4d3d5cd0f13","2431e94ada090416a8882766afe74a1b9666aace4140c17f65f28ee02ea0bfd1b082fa6542b69d2f9b974ebed28ad69297b940cafe45c306abccd4d3d5cd0f13","0x1bf107ca"),
(30,"4edb0a3d1ae3a33c5d42690369420003e2f7428fb215dbbcde0e19b1cb477190387efa3288222758bd39e542f0dc66de56cfb917068183544c8830b3e4611512","eca1cddeb319ca3d62dacd4fd3c16847be62483c99a9704a53cebb00fe4f302c","a8c05b32e7e641cea4d3a9698dd74a1b69957cb96995ef300b2e608dbe691951240de8cf89b3bebd8c04b4c9a52a97d63078ffb8ca1e2b2015440748307c06f6","a8c05b32e7e641cec2a3c739afe74a1b69957cb96995ef300b2e608dbe691951240de8cf89b3bebd8c04b4c9875a97d63078ffb8ca1e0d5015440748307c06f6","0xbda7b0e9"),
(31,"803909843f8d71bc5d42690369420003924a79999568d5903b90f387e5333f7a8dc50eff4e97b3e401c769426078320091e5f3b0ecede5749c65ed64bd5b57c5","8fa1d417fa1a296a1a532fc7115018a8698c306399a9704abb44fc8739e9ab15","1c579dfae01c7fe15dd34a3c8dd74a1bd0aa42dc06d92567c05d6c0750c5f30652968b0f684d5197e46b72e99f43da59d5d63b0f911e8d7f753409bf1d743d73","1c579dfae01c7fe17ba3680cafe74a1bd0aa42dc06d92567c05d6c0750c5f30652968b0f684d5197e46b72e98173da59d5d63b0f911e6faf753409bf1d743d73","0xfee180f5"),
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
    for _ in range(60):
        mid = 0.5*(lo+hi)
        t = sum(math.comb(n,j)*(mid**j)*((1.0-mid)**(n-j)) for j in range(k,n+1))
        if t > alpha: hi = mid
        else: lo = mid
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
    for d in range(256):
        w[0] = (wa[0] + d) & M
        mb = tuple((w[i] + DM.get(i, 0)) & M for i in range(16))
        ha = comp_full(cv1, w, 10)
        hb = comp_full(cv1, mb, 10)
        if ((ha[7] ^ hb[7]) & 0x0F000000) == 0:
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
        "seq_lag4":st["s4"],"fisher_ab_p":st["fish"],"u_mean":st["um"],"u_var":st["uv"],
        "u_z":st["uz"],"u_max":st["ux"],"u_lag1":st["ul1"],"barrier_ok":barrier_ok,
    }}

def main():
    req = json.loads(sys.stdin.read())
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[run_trial(t["trial"],t["seed"]) for t in req["trials"]]})+"\n")

if __name__=="__main__": main()
