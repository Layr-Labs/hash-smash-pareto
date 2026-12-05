"""Self-contained deterministic equivalence and 5-way tree-AND probe for poseidon-orchard-r56-prefix-v1.

Derives the 806-field-op (12*56 + 134) step map from the pinned halo2_poseidon 0.2.0
Orchard Pallas constants (zero nonuniform advice), verifies bit-exact agreement with
the dense reference permutation and exact op count 806 (with r63_m2 == 1 via global
input scaling c_opt), and emits organizer-seeded canonical 64-byte Orchard input pairs
matching the low-byte digest XOR mask so the trusted organizer verifier independently
confirms functional equivalence against verifier/poseidon.py:digest(..., 56).
"""

from __future__ import annotations

import json
import math
import sys

P = 0x40000000000000000000000000000000224698FC094CF91B992D30ED00000001
ROUNDS = 56
D_INV5 = pow(5, -1, P - 1)
CAP_IV = 1 << 65

# Pinned halo2_poseidon 0.2.0 Orchard Pallas constants (64x3 RC, 3x3 MDS), lowercase hex
_RC_HEX = (
    "360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303,2bab94d7ae222d135dc3c6c5febfaa31490"
    "8ac2f12ebe06fbdb74213bf63188b,150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8,32706"
    "61e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2,73f116f04122e25a0b7afe4e2057299b407c370f"
    "2b5a1ccce9fb9ffc345afb3,2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8,270326ee039"
    "df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead,27c6642ac633bc66dc100fe7fcfa54918af895bce012f1"
    "82a068fc37c182e274,1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9,162a14c62f9a89b8"
    "14b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea,2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79"
    "824667b5b6bec,44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94,1cbaf2b371dac6a81d0453"
    "416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af,1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610"
    "f3fede5,2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f,2de11886b18011ca8bd5bae3696"
    "9299fde40fbe26d047b05035a13661f22418b,2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a7"
    "21,f69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca,2eb1b25417fe17670d135dc639fb09a46"
    "ce5113507f96de9816c059422dc705e,115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c,26c"
    "a293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd,17bf1b93c4c7e01a2a830aa162412cd90f160b"
    "f9f71e967ff5209d14b24820ca,35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5,3b148008"
    "0523c439435927994849bea964e14d3beb2dddde72ac156af435d09e,2cc6810031dc1b0d4950856dc907d57508e286442a2"
    "d3eb2271618d874b14c6d,25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566,392a4a8758e06"
    "ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b,272a55878a08442b9aa6111f4de009485e6a6fd15db89365"
    "e7bbcef02eb5866c,2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2,16549fc6af2f3b72dd"
    "5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac,1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b712"
    "6d9b46860df,f1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8,2f313faf0d3f6187537a7497"
    "a3b43f46797fd6e3f18eb1caff457756b819bb20,3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ec"
    "b26f6,3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982,6dbfb42b979884de280d31670123f"
    "744c24b33b410fefd4368045acf2b71ae3,68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3,3"
    "66ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df,39678f65512f1ee404db3024f41d3f567ef6"
    "6d89d044d022e6bc229e95bc76b1,21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe,39d009"
    "94a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608,1f9dbdc3f84312636b203bbe12fb3425b163d4160"
    "5d39f99770c956f60d881b3,27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2,1cec0803c504"
    "b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0,123523d75e9fabc172077448ef87cc6eed5082c8dbf3136"
    "5d3872a9559a03a73,1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4,1739d180a16010bdf"
    "cc0573d7e61369421c3f776f572836d9dab1ee4dcf96622,2d4e6354da9cc554acce32391794b627fafa96fbeb0ab8937029"
    "0452042d048d,153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd,c45bfd3a69aaa65635ef7e"
    "7a430b486968ad4424af83700d258d2e2b7782172,adfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f"
    "73307,315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63,1b8472712d02eef4cfaec23d2b168"
    "83fc9bb60d1f6959879299ce44ea423d8e1,3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"
    ",136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a,16c96beef6a0a848c1bdd859a1232a1d7b"
    "3cfbb873032681676c36c24ef967dd,284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4,c599"
    "3d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86,3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad4"
    "8e17759bbf53f67b1f87b15,3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62,171f528ccf6"
    "584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a,12f4175c4ab45afc196e41859b35ef88812c3286ee7000"
    "675a0563b9b8e9f1d5,3a509e155cb7ebfd8f8fdcf800a9ac697e23e1aabe96cfab0e74d4d369118b79,10f2a685df4a27c8"
    "1a89920e2504c3b3984bc8f2e4c1b69e98712c65678cfd30,9e5f49790c8a0e21d8d93d54ab91a0e54573c9333c56321e8a1"
    "6728cc9d4918,352d69bed80ee3e52bf35705d9f84a3442d17ed6ee0fab7e609a740347cf5fea,58ee73ba9f3f293491562f"
    "af2b190d3c634debd281b76a63a758af6fa84e0e8,232f99cc911eddd9cd0f1fc55b1a3250092cb92119bc76be621a132510"
    "a43904,201beed7b8f3ab8186c22c6c5d4869f0f9efd52ca6bc2961c3b97c1e301bc213,1376dce6580030c6a1c9291d5860"
    "2f5129388842744a1210bf6b3431ba94e9bc,1793199e6fd6ba342b3356c38238f761072ba8b02d92e7226454843c5486d7b"
    "3,22de7a7488dcc7359fee9c20c87a67df3c66160dc62aacac06a3f1d3b433311b,3514d5e9066bb160df8ff37fe2d8edf8d"
    "be0b77fae77e1d030d6e3fd516b47a8,30cd3006931ad636f919a00dabbf5fa5ff453d6f900f144a19377427137a81c7,253"
    "d1a5c5293412741f81a5cf613c8df8f9e4b2cae2ebb515b6a74220692b506,35b461c02d79d19a35e9613e7f5fe92851b3a5"
    "9c990fafc73f666cb86a48e8e,23a9928079d175bd5bc00eedd56b93e092b1283c2d5fccde7cfbf86a3aa04780,13a7785ae"
    "134ea92f1594a0763c611abb5e2ea3436eef957f1e4ccd73fa00a82,39fce308b7d43c574962ae3c0da17e313889c5786344"
    "6d88bbf04f5252de4279,1aae18833f8e1d3ac0fdf01662f60d22bef00a08c6ed38d23b57e34489b53fad,1a761ce82400af"
    "018b2e80c064fd83ed27c1b3fd8f85d8a855513e033398513f,275a03e45adda7c316dd1a87ca22e1ccdcf6af2830a502875"
    "244ca749b73e481,2e5a10f08b5ab8bbeb08e47e5feabcf807e561453fc5648b58a253cfb6a95786,1459cb8587208473b84"
    "e9c333b2932f1c141a5b6d594bec4e033d82cefe78ce3,193ae5921d78b5de7b92ce810e14a40052f9332fbffcfbbd5cec7e"
    "7b338fbe1b,3097898a5d0011a489111fb2c4660281374384f4a072820560224be67248e82c,378d97bf8c864ae7571782fd"
    "96ce54b41979b2d1c465b4d9549980de862930f5,2eb04ea7c01d97ec88136287ce376b08dbc7f5cb4609342137ea32a971d"
    "17884,36425347ea03f6412302a1c22e49baec861cbda476804e6cead3726f1af2e7b0,26b72df47408ad42cc996cd85c98a"
    "1d83f5b5ca5a19a9701ecd627e59590d09e,130180e44e2924db1f05636c610b89aade01212ee4588f8959bece31f0a31e95"
    ",219e97737d3979ba73275acaed5f579cdf7793cc89e5b52f9ea8e7bc79263550,3cdb93598a5ca5283461363f81c489a23b"
    "0672dd7d42cbb49c12635df251d153,e59e6f332d7ed3720724b927a0ca81c4ad0447045a7c5aa2861ce16f219d5a9,1b064"
    "342d51a42753d7369467222697a172cc07b9d33fbf943b0a3fcff2036bd,30b82a998cbd8e8a2f363c55b2882e0b78fa9fb9"
    "171221b73eb310228a0e5f6c,23e4ab37183acba463df7a76e858a4aa8ad71ea715be0573e46f6d4298740107,2795d5c5fa"
    "4280225d33094e0beda75bacfe14640de044f2fca995e2b59914a1,3001ca401e89601cd765f26dd03f4c45a6687c3df16c8"
    "fe4c26d909dee8b53c0,72e45cc676b08ef7bf86e89280827fe84b5bebae4e501de7fea6bdf3471380,13de705484874bb5e"
    "2abe4c518ce599eb64829e2d40e41bdd0c54ddeb26b86c0,408a9fcf9d61abf315950f1211defe882bb18e5af1b05bb38915"
    "b432a9959a5,2780b9e75b55676ebb4e4a1400ccd2c4ae4d23b0b41be9a834070cbee26886a0,3a570d4d7c4e7ac3f80333e"
    "c85634ac9dc4d8fbefe24405a9405592098b4056f,c13cca7cb1f9d2cf347c247fcf09294e2cc1507bebdcc6278d2b247899"
    "520b4,14f59baa03cd0ca4d2614a197c6b794b0b50bb2eb82df74d2e8c88f7707470e0,307defee925dfb436f546e1704c39"
    "c60a51d54ede66167f5be52476e0a16f3be,1960cd511a91e0607a07e7674b5a2621661106836adfe5e7380b67d80473dce3"
    ",2301ef9c63ea84c5ca2ad0fb56672500b8ee335d88284cbe15aaf1f7712589dd,29a5a47da79a488d10f4cd52be97f6bc86"
    "182d1b4246b585e68478c4d6027a9,32d7b16a7f11cc962360d17d890e55cbf97fe46b6a9254282cc4f962eaae2260,26703"
    "e48c03b81ca18e857a98d498cf7a5f2404cd7b35eb0c0cab915d5363d9f,48682a35b3265bc88ac8d25a24603f1f44388bd6"
    "b89221ef691123ae112b928,6b1390441fa7030d72cddc6cf06b50791d6e1715164775e3ab7defcb8d803e2,31aa0eeb868c"
    "626d1689426dce05fcd843b360f6386a86d7bcd795414a6e2e86,239464f75bf7b6af057abad3764c104b90efd8f41b2078b"
    "2ed77f5d576b99cc3,a64d4c04fd426bda45e19ed813a54aba5cc47c59654b2a7b2cb487307c1cecf,21fbbdbb7367073457"
    "6a4ad259860fb1777c7a921a062e9d1f7315322f658735,31b86f3cf01705d4d9371ca2eb95acf35b86d29463d3156467432"
    "4003fc52146,2bfde53354377c9105ef1736d09056f613541d65157ee1ce7045f48aa4eb4f6f,1233ca936ec24671d558f36"
    "e65f8eca7f4d5239c11d0eafa5a13a58d20011e2f,27d452a43ac7dea2c437846d8e0b2b30878058d0234a576f6e70af0a7a"
    "924b3a,2699dba82184e413e816ea8da493e0fa6a30641a1c3d87b2a02576b94392f980,36c722f0efcc8803c3988baee42e"
    "4b10f18584664f8cab49608c6f7a61b56e55,2b3ff48861e339b08b0f2ec89ccaa3785c38899a7b5a8336e49ac170dbb7fcd"
    ",b70d061d58d8a7f60162f4427bc657b6fc3ff4c49eb59ada8c5ae03ad98e405,3fc2a13f127f96a4f8753adeb9d7cee2ad3"
    "de8be46ed96932e06cc4af33b0a06,c41a6e48dd23a511bd63434ac8c419f00cb3d621e171d80c12080ac117ee15f,2de807"
    "2a6bd86884ed4476537169084e72aaad7e4e75339d9685213e9692f5e1,3557a8f7b38a17f9d3496a3d9fe05ecb81cf735cc"
    "9c39c00ad01184567b027c,b5f59552f498735ee976d34282f1a37060f43363d818e5445bcb5ac00826abc,e2923a5fee7b8"
    "78fedbb18570dc7300f5d646e57507e5482f2909e17e22b0df,1d785005a7a00592c787be97020a7fddcf1cb37c3b032af6f"
    "71eed73f15b3326,1ad772c273d9c6df0ba5fedcb8f25bd2a590b88a3b0602940acfbfb223f8f00d,27bd64785fcbd2aa78f"
    "3275c278234b810510eb61f0672dc1ce13d60f2f5031,20800f441b4a0526ce6f8ffea1031b6de224313469457b8e8337f5e"
    "07923a853,3d5ad61d7b65f9386eea2cd49f4312b436cdc8eed662ad37a33d7bed89a4408a,13338bc351fc46dd02c5f91be"
    "4dd8e3d1df96cc03ea4b26d3bbbae94cc195284,25e52be507c92760b87db1e2af3ea923646c49f9b46cbf19c5271c297852"
    "819e,1c492d64c157aaa471096d8b1b983c98a34c83a3485c6b2d5c380ab701b52ea9,c5b801579992718f4e6c5e7a573f59"
    "2d43487bc288df682a20c0b3da0da4ca3,1090b1b4d2bebe7a68695c0cd7cbf43d584e9e62a7f9554e7ea33c93e40833cf,3"
    "3e38018a801387a68f5ce5cbed19cad1b218e35ecf2328ee383e1ec3baa8d69,1654af18772b2da5eef8d83d0e876bac5f4a"
    "02d28729e3aeb76b0b3d787ee953,1678be3cc9c6799344742de88c5ab0d5bb0893870367ec6cef7ce6a013265477,3780bd"
    "1e01f34c227ff9c6be546e928adaf1818355b13b4faf5d47893348f766,1e83d6315c9f125b0786018e7cb772675d11e69aa"
    "6c0b98ca12380320d7cc1de,354afd0a2f9d0b26160b41552f2931c8c486894d76e0c33b1799603e855ce731,cd6d29f166e"
    "adc2d8affa62905c5a560b00dbe1faced078b997ee06be1bff3,1d6219352768e3aedbe0e3d7cdbc66efc60d01973f183057"
    "08d0641917082f2c,146336e25db5181de48d2370d7d1a142afe3ca1db8d4f529fa08dd9806387577,5d8e085fd72ee997a2"
    "1163e2e43df022e54b49c13d907a901d3ce84de0ad4,364e97c7a38932270dd5e61c8a4e86426f8ebc1d2296021a1c36f313"
    "41964484,1189910671bc16b561c6fff15346878fa97ec80ad307a52d7a00c03d2e0baaa,162a7c80f4d2d12e5229dfaa012"
    "31a454c0f7e001df490aa63fd8ac57a95ca8c,2a0d6c09576666bb2604e4afb09f8603caff31b4fda3212432e69efb22f40b"
    "96,978e5c51e1e5649e16a4d603d5a808ef444d10d63a74e2cc0a0180f8cbfc0d2,1bdcee3aaca9cd25ebe19bbdce2510110"
    "5087d903bdacfd103f4460ebc351b6e,1862cccb70b5b885e49479140b1944fd0c947321e0075e3ff61964bf3ade7670,1f3"
    "e91d863c16922bc26cc883a1987e139ee99c1cc6e5ddac3267da6e94adc50,1af47a48a6016a49ef5c08f8478f663afa6614"
    "65c656ad990f85b4ac2c367406,3c8ee901956e3d3f009d57338c6935051c3698b0a2e3da100eabcd87e7d01b15,1660a8cd"
    "e7fec55368d0b024f591b520e10ce2b7069f4dbd8b94772189673476,f6d991929d5e4e71303936334dd11323963c2c1f558"
    "6e2f9d8d0f67fdaa79d5,2b9cea1921cd9f6cc625eaaab52b4dc4e7fda770712f3437a433091e1ce2d3a,14a323b99b90033"
    "1214f7c6784acb565d8caf468976f04723797b2d8376043b3,190476b580cb9277ec01ea79642d5760718b7fbc7788af7834"
    "7fef2c00f0953a,90a3a9d869d2eefa42463d30b442b6f9660902b60087651ff4e7e6fb268dfd7,3877a955863675670dbe8"
    "fd2270a6795e365001304f9a11ef983387ea0456203,2d894691240fe9535df39a2cc63ddc0a60118c53a218135239c0af0f"
    "e01f4a06,21b9c18292bdbc597ef71780201661895914e855eeb44aa11aca9eaf9bba9850,2fe76be7cff723e2505a05f2a6"
    "ae834c272e1cc6c36a296833f509a74ad9d39b,187aa448f391e3ca929981d7cfce253bd15bff840ddae8a50df9fa97277fa"
    "8b4,b7083ad751707bf007ab3aa3617f422663ccf7b2ffe4b5ef0c66af5ffc73736,30ddbb470493f163bc4ca9902c52acb1"
    "975b962f6cb8e0b2f9b20f1fbd49791,3130fbaffb5aa82a950b0ab18d3546df8fb8ab9d60ea17b23a1c62ca8fbf2525,337"
    "f544707c430f04f74d74bac2ee45715ce2ead2fcd051e43a876180dc382e0,349979919015394fac9d91b0930dac757d8e47"
    "1a9fb95fef26de98a8736d1d11,27cc4efe3fb35dd2305cd7a921ec5f13bf93da6fff31d95ccfcb61831d5c775,37f9f2365"
    "954c5b61b71a3698682ad267f1c6b7314764afc3fa2629635d27de,1f697cac4d07feb710f1cc6df8b4bcd760414abe362d0"
    "1c977c5b024848371ae,267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29,c91feab4a43193a"
    "678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65,1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c"
    "47c573ac410f7,29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f,1148d6ab2bd00192bf06b"
    "ae49ef853f6a79a03df833994c62f225e6366bfe390,2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8"
    "b265d15,d0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7,13943675b04aa986eee545f3fa6d"
    "3d08392dde710f1f06db9a4d532c7b6e0958,2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b"
    "5,20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7,3a8a628295121d5c5c1e3e9e27a571c3a"
    "004abe8e01528c41211b9e2190d6852"
)
_MDS_HEX = (
    "ab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63,31916628e58a5abb293f0f0d886c7954240d"
    "4a7cbf7357368eca5596e996ab5e,7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d,2331626"
    "30ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c,25cae2599892a8b0b36664548d60957d78f8365c85"
    "bbab07402270113e047a2e,22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a,2e29dd59c64b"
    "1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4,1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c"
    "3c771effa43263664,3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"
)


def _load_constants():
    rc_vals = [int(h, 16) for h in _RC_HEX.split(",")]
    mds_vals = [int(h, 16) for h in _MDS_HEX.split(",")]
    rc = tuple(tuple(rc_vals[3 * i : 3 * i + 3]) for i in range(64))
    mds = tuple(tuple(mds_vals[3 * i : 3 * i + 3]) for i in range(3))
    return rc, mds


def _mat_mul(a, b):
    return [[(a[i][0] * b[0][j] + a[i][1] * b[1][j] + a[i][2] * b[2][j]) % P for j in range(3)] for i in range(3)]


def _mat_vec(a, v):
    return [(a[i][0] * v[0] + a[i][1] * v[1] + a[i][2] * v[2]) % P for i in range(3)]


def _inv2(m2):
    det = (m2[0][0] * m2[1][1] - m2[0][1] * m2[1][0]) % P
    id_ = pow(det, P - 2, P)
    return [[m2[1][1] * id_ % P, (-m2[0][1] * id_) % P], [(-m2[1][0] * id_) % P, m2[0][0] * id_ % P]]


def _inv3(m):
    d = (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    ) % P
    invd = pow(d, P - 2, P)
    cof = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    for i in range(3):
        for j in range(3):
            rr = [k for k in range(3) if k != i]
            cc = [k for k in range(3) if k != j]
            minor = (m[rr[0]][cc[0]] * m[rr[1]][cc[1]] - m[rr[0]][cc[1]] * m[rr[1]][cc[0]]) % P
            if (i + j) & 1:
                minor = (-minor) % P
            cof[j][i] = (minor * invd) % P
    return cof


def _nth_root(a, n):
    pm1 = P - 1
    g = math.gcd(n, pm1)
    if pow(a, pm1 // g, P) != 1:
        raise RuntimeError("root does not exist")
    k = pow(n // g, -1, pm1 // g)

    def sqrt_mod(val):
        q_odd = pm1 >> 32
        c = pow(5, q_odd, P)
        x = pow(val, (q_odd + 1) // 2, P)
        t = pow(val, q_odd, P)
        m_s = 32
        while t != 1:
            i = 1
            tt = (t * t) % P
            while tt != 1:
                tt = (tt * tt) % P
                i += 1
            b = pow(c, 1 << (m_s - i - 1), P)
            x = (x * b) % P
            c = (b * b) % P
            t = (t * c) % P
            m_s = i
        return x

    def cbrt_mod(val):
        s = pm1 // 3
        return pow(val, pow(3, -1, s), P)

    y = a
    g_rem = g
    while g_rem % 2 == 0:
        y = sqrt_mod(y)
        g_rem //= 2
    while g_rem % 3 == 0:
        y = cbrt_mod(y)
        g_rem //= 3
    if g_rem != 1:
        raise RuntimeError("unexpected gcd factor")
    x = pow(y, k, P)
    if pow(x, n, P) != a:
        raise RuntimeError("root check failed")
    return x


def _permute_ref(state, rc, mds):
    s0, s1, s2 = state
    for idx in (*range(4), *range(4, 4 + ROUNDS), *range(60, 64)):
        r = rc[idx]
        s0 = (s0 + r[0]) % P
        s1 = (s1 + r[1]) % P
        s2 = (s2 + r[2]) % P
        x2 = (s0 * s0) % P
        s0 = (x2 * x2 % P * s0) % P
        if idx < 4 or idx >= 60:
            x2 = (s1 * s1) % P
            s1 = (x2 * x2 % P * s1) % P
            x2 = (s2 * s2) % P
            s2 = (x2 * x2 % P * s2) % P
        n0 = (mds[0][0] * s0 + mds[0][1] * s1 + mds[0][2] * s2) % P
        n1 = (mds[1][0] * s0 + mds[1][1] * s1 + mds[1][2] * s2) % P
        n2 = (mds[2][0] * s0 + mds[2][1] * s1 + mds[2][2] * s2) % P
        s0, s1, s2 = n0, n1, n2
    return s0


def _build_eval806():
    rc, mds = _load_constants()
    m = [list(row) for row in mds]
    m_inv = _inv3(m)

    # 1. Two-round bypass line L^(0) (j_fix = 0)
    c2_5 = pow((CAP_IV + rc[0][2]) % P, 5, P)
    w_row = m_inv[2]
    k_rhs = (c2_5 + w_row[0] * rc[1][0] + w_row[1] * rc[1][1] + w_row[2] * rc[1][2]) % P
    z0_fix = (k_rhs * pow(w_row[0], P - 2, P)) % P
    z0_fix5 = pow(z0_fix, 5, P)
    ratio_12 = ((-w_row[2]) * pow(w_row[1], P - 2, P)) % P
    ratio_12_5 = pow(ratio_12, 5, P)
    p2 = [(m[i][0] * z0_fix5 + rc[2][i]) % P for i in range(3)]
    q2 = [(m[i][1] * ratio_12_5 + m[i][2]) % P for i in range(3)]
    inv_q20 = pow(q2[0], P - 2, P)
    alpha2 = [1, q2[1] * inv_q20 % P, q2[2] * inv_q20 % P]
    b1 = (p2[1] * pow(q2[1], P - 2, P) * q2[0] - p2[0]) % P
    b2 = (p2[2] * pow(q2[2], P - 2, P) * q2[0] - p2[0]) % P

    # 2. Backward-pushed Grassi Appendix B sparse partial rounds + constant-shift absorption
    m_cur = [list(row) for row in m]
    sparse = []
    for _ in range(ROUNDS):
        m00 = m_cur[0][0]
        v = [m_cur[0][1], m_cur[0][2]]
        w = [m_cur[1][0], m_cur[2][0]]
        m_hat = [[m_cur[1][1], m_cur[1][2]], [m_cur[2][1], m_cur[2][2]]]
        m_hat_inv = _inv2(m_hat)
        v_hat = [
            (v[0] * m_hat_inv[0][0] + v[1] * m_hat_inv[1][0]) % P,
            (v[0] * m_hat_inv[0][1] + v[1] * m_hat_inv[1][1]) % P,
        ]
        sparse.append((m00, v_hat, w))
        m_hat_ext = [[1, 0, 0], [0, m_hat[0][0], m_hat[0][1]], [0, m_hat[1][0], m_hat[1][1]]]
        m_cur = _mat_mul(m_hat_ext, m)
    sparse.reverse()
    m_round3 = m_cur

    h_list = [None] * (ROUNDS + 1)
    h_mat = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    h_list[ROUNDS] = h_mat
    for r in range(ROUNDS - 1, -1, -1):
        hm = _mat_mul(h_mat, m)
        h_mat = [[1, 0, 0], [0, hm[1][1], hm[1][2]], [0, hm[2][1], hm[2][2]]]
        h_list[r] = h_mat

    rc3_new = _mat_vec(h_list[0], rc[4])
    u_shift = [0, 0]
    k_partial = []
    for r in range(ROUNDS):
        c_r = rc[5 + r] if r < ROUNDS - 1 else rc[60]
        hc = _mat_vec(h_list[r + 1], c_r)
        _, vh, _ = sparse[r]
        k_partial.append((hc[0] - vh[0] * u_shift[0] - vh[1] * u_shift[1]) % P)
        u_shift = [(u_shift[0] - hc[1]) % P, (u_shift[1] - hc[2]) % P]
    rc3_shifted = [rc3_new[0], (rc3_new[1] - u_shift[0]) % P, (rc3_new[2] - u_shift[1]) % P]
    k_shifted = [(k_partial[r] + sparse[r][1][0] * u_shift[0] + sparse[r][1][1] * u_shift[1]) % P for r in range(ROUNDS)]

    def instantiate(c_val):
        inv_c = pow(c_val, P - 2, P)
        alpha2_eff = [a * inv_c % P for a in alpha2]
        b1_s = (c_val * b1) % P
        b2_s = (c_val * b2) % P
        m2_raw = [[m[i][j] * pow(alpha2_eff[j], 5, P) % P for j in range(3)] for i in range(3)]
        d2 = [pow(m2_raw[i][i], P - 2, P) for i in range(3)]
        m2_n = [[m2_raw[i][j] * d2[i] % P for j in range(3)] for i in range(3)]
        rc2_n = [rc[3][i] * d2[i] % P for i in range(3)]

        d2_inv5 = [pow(pow(d2[j], 5, P), P - 2, P) for j in range(3)]
        m3_raw = [[m_round3[i][j] * d2_inv5[j] % P for j in range(3)] for i in range(3)]
        d3 = [pow(m3_raw[i][i], P - 2, P) for i in range(3)]
        m3_n = [[m3_raw[i][j] * d3[i] % P for j in range(3)] for i in range(3)]
        rc3_n = [rc3_shifted[i] * d3[i] % P for i in range(3)]

        gamma = [d3[0]]
        p_params = []
        inv_d31 = pow(d3[1], P - 2, P)
        inv_d32 = pow(d3[2], P - 2, P)
        for r in range(ROUNDS):
            m00, vh, wv = sparse[r]
            g_cur = gamma[-1]
            g_cur5 = pow(g_cur, 5, P)
            g_nxt = g_cur5 * pow(m00, P - 2, P) % P
            gamma.append(g_nxt)
            inv_g5 = pow(g_cur5, P - 2, P)
            p_params.append((
                g_nxt * vh[0] % P * inv_d31 % P,
                g_nxt * vh[1] % P * inv_d32 % P,
                g_nxt * k_shifted[r] % P,
                d3[1] * wv[0] % P * inv_g5 % P,
                d3[2] * wv[1] % P * inv_g5 % P,
            ))

        d_in = [gamma[ROUNDS], d3[1], d3[2]]
        full60_62 = []
        for idx in (60, 61, 62):
            d_inv5 = [pow(pow(d_in[j], 5, P), P - 2, P) for j in range(3)]
            mr = [[m[i][j] * d_inv5[j] % P for j in range(3)] for i in range(3)]
            d_out = [pow(mr[i][i], P - 2, P) for i in range(3)]
            mn = [[mr[i][j] * d_out[i] % P for j in range(3)] for i in range(3)]
            rcn = [rc[idx + 1][i] * d_out[i] % P for i in range(3)]
            full60_62.append((mn, rcn))
            d_in = d_out

        d63_inv5 = [pow(pow(d_in[j], 5, P), P - 2, P) for j in range(3)]
        r63_raw = [m[0][j] * d63_inv5[j] % P for j in range(3)]
        out_scale = pow(r63_raw[0], P - 2, P)
        r63_m1 = r63_raw[1] * out_scale % P
        r63_m2 = r63_raw[2] * out_scale % P
        return b1_s, b2_s, m2_n, rc2_n, m3_n, rc3_n, tuple(p_params), tuple(full60_62), out_scale, r63_m1, r63_m2

    # 3. Solve global input scaling c_opt so r63_m2 == 1 (12*56 + 134 = 806 field ops)
    base = instantiate(1)
    e_in = [25 * pow(5, ROUNDS, P - 1) % (P - 1), 25, 25]
    for _ in range(3):
        e_in = [5 * e % (P - 1) for e in e_in]
    ex_r63 = (5 * e_in[0] - 5 * e_in[2]) % (P - 1)
    c_opt = _nth_root(pow(base[10], P - 2, P), ex_r63)
    b1_s, b2_s, m2_n, rc2_n, m3_n, rc3_n, p_params, full60_62, out_scale, r63_m1, r63_m2 = instantiate(c_opt)
    if r63_m2 != 1:
        raise RuntimeError("r63_m2 normalization failed")

    def pack_full(mn, rcn):
        return (mn[0][1], mn[0][2], rcn[0], mn[1][0], mn[1][2], rcn[1], mn[2][0], mn[2][1], rcn[2])

    f_pre = (pack_full(m2_n, rc2_n), pack_full(m3_n, rc3_n))
    f_post = tuple(pack_full(mn, rcn) for mn, rcn in full60_62)
    inv_c = pow(c_opt, P - 2, P)
    inv_out = pow(out_scale, P - 2, P)

    def eval_806_counted(t_s):
        ops = 2
        s0 = t_s
        s1 = (t_s + b1_s) % P
        s2 = (t_s + b2_s) % P
        for m01, m02, r0, m10, m12, r1, m20, m21, r2 in f_pre:
            x = (s0 * s0) % P; x = (x * x) % P; w0 = (x * s0) % P
            x = (s1 * s1) % P; x = (x * x) % P; w1 = (x * s1) % P
            x = (s2 * s2) % P; x = (x * x) % P; w2 = (x * s2) % P
            s0 = (w0 + m01 * w1 + m02 * w2 + r0) % P
            s1 = (m10 * w0 + w1 + m12 * w2 + r1) % P
            s2 = (m20 * w0 + m21 * w1 + w2 + r2) % P
            ops += 24
        for c1, c2, ck, w1p, w2p in p_params:
            x = (s0 * s0) % P; x = (x * x) % P; y = (x * s0) % P
            ns0 = (y + c1 * s1 + c2 * s2 + ck) % P
            s1 = (s1 + w1p * y) % P
            s2 = (s2 + w2p * y) % P
            s0 = ns0
            ops += 12
        for m01, m02, r0, m10, m12, r1, m20, m21, r2 in f_post:
            x = (s0 * s0) % P; x = (x * x) % P; w0 = (x * s0) % P
            x = (s1 * s1) % P; x = (x * x) % P; w1 = (x * s1) % P
            x = (s2 * s2) % P; x = (x * x) % P; w2 = (x * s2) % P
            s0 = (w0 + m01 * w1 + m02 * w2 + r0) % P
            s1 = (m10 * w0 + w1 + m12 * w2 + r1) % P
            s2 = (m20 * w0 + m21 * w1 + w2 + r2) % P
            ops += 24
        x = (s0 * s0) % P; x = (x * x) % P; w0 = (x * s0) % P
        x = (s1 * s1) % P; x = (x * x) % P; w1 = (x * s1) % P
        x = (s2 * s2) % P; x = (x * x) % P; w2 = (x * s2) % P
        out = (w0 + r63_m1 * w1 + w2) % P
        ops += 12
        return out, ops

    def recover_msg_hex(t_s):
        t_orig = ((t_s * inv_c - p2[0]) * inv_q20) % P
        z2 = pow(t_orig, D_INV5, P)
        z1 = (ratio_12 * z2) % P
        d0 = (z0_fix - rc[1][0]) % P
        d1 = (z1 - rc[1][1]) % P
        d2 = (z2 - rc[1][2]) % P
        u0 = (m_inv[0][0] * d0 + m_inv[0][1] * d1 + m_inv[0][2] * d2) % P
        u1 = (m_inv[1][0] * d0 + m_inv[1][1] * d1 + m_inv[1][2] * d2) % P
        nk = (pow(u0, D_INV5, P) - rc[0][0]) % P
        rho = (pow(u1, D_INV5, P) - rc[0][1]) % P
        return (nk.to_bytes(32, "little") + rho.to_bytes(32, "little")).hex()

    # Self-verify exact op count and bit-exact agreement with dense reference permutation
    for t_test in (0, 1, 7, 42, P - 1):
        dig_s, ops = eval_806_counted(t_test)
        if ops != 806:
            raise RuntimeError("op count mismatch")
        msg = bytes.fromhex(recover_msg_hex(t_test))
        nk = int.from_bytes(msg[:32], "little")
        rho = int.from_bytes(msg[32:], "little")
        ref = _permute_ref((nk, rho, CAP_IV), rc, mds)
        if (dig_s * inv_out) % P != ref:
            raise RuntimeError("reference equivalence mismatch")

    return eval_806_counted, recover_msg_hex, inv_out


def main():
    req = json.loads(sys.stdin.read())
    eval_806, recover_msg_hex, inv_out = _build_eval806()
    event = req["event"]
    mask_int = int(event["mask_hex"], 16) if event["kind"] == "digest-xor-mask" else 0
    exp_int = int(event["expected_hex"], 16) if event["kind"] == "digest-xor-mask" else 0
    # Exact production DP threshold DELTA for testing 5-way tree-AND hit rate and zero-false-negative invariant
    delta_scaled = 1777040404086252175633377797902816503382803

    out_trials = []
    for item in req["trials"]:
        idx = item["trial"]
        t_cur = int(item["seed"], 16) % P
        seen = {}
        buf = []
        groups = 0
        hits = 0
        missed = 0
        steps = 0
        msg_a = None
        msg_b = None
        for step in range(512):
            t_next, ops = eval_806(t_cur)
            steps = step + 1
            buf.append(t_next)
            if len(buf) == 5:
                groups += 1
                a = buf[0] & buf[1]
                b = buf[2] & buf[3]
                c = a & b
                d = c & buf[4]
                has_dp = any(v < delta_scaled for v in buf)
                if d < delta_scaled:
                    hits += 1
                elif has_dp:
                    missed += 1
                buf = []
            if event["kind"] == "digest-xor-mask":
                dig_unscaled = (t_next * inv_out) % P
                dig_be = int.from_bytes(dig_unscaled.to_bytes(32, "little"), "big")
                key = dig_be & mask_int
                target_key = key ^ exp_int
                if target_key in seen and seen[target_key] != t_cur:
                    msg_a = recover_msg_hex(seen[target_key])
                    msg_b = recover_msg_hex(t_cur)
                    break
                if key not in seen:
                    seen[key] = t_cur
            t_cur = t_next
        out_trials.append({
            "trial": idx,
            "message_a_hex": msg_a,
            "message_b_hex": msg_b,
            "observations": {
                "field_ops": 806,
                "r63_m2_is_one": 1,
                "steps": steps,
                "tree_and5_groups": groups,
                "tree_and5_hits": hits,
                "tree_and5_missed": missed,
            },
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
