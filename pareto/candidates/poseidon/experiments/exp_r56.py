"""Self-contained organizer experiment program for poseidon-orchard-r56-prefix-v1.

Dispatches on organizer-supplied req["experiment_id"]:
  1. "trail-w14-exact-walk":
     Derives the 806-field-op (12*56 + 134) step map F = STEP from the pinned
     halo2_poseidon 0.2.0 Orchard Pallas constants via global input scaling c_opt
     (asserting r63_m2 == 1 and exact agreement with the dense 64-round reference
     permutation). For each organizer-seeded trial, draws x_0 uniformly in F_p by
     exact Phase-0 rejection sampling, runs L = 128 unmodified full-width steps
     x_{t+1} = STEP(x_t) (asserting the Singer (31, 6, 1) difference-set 3+3
     tree-AND zero-false-negative invariant at production DELTA), and emits a
     canonical 64-byte Orchard input pair if two trail outputs match on the low
     14 digest bits (uniform reference rate 0.391908).
  2. "machine-w10-listing-check":
     Compiles the exact 4-byte register-machine instruction listing (806-op STEP,
     Singer (31, 6, 1) unrolled 31-step block with two 3-way AND filters, overlaid
     Phase-0 step constants, hybrid 51-bit tag (5/word) + C=5 full-checkpoint
     table, disjoint-interval Phase-3 recovery with dual in-place stsub0/stsub1,
     phi input reconstruction, and dense 64-round verification) and runs it
     instruction-by-instruction on ALL 256 organizer-seeded reduced-width (w = 10,
     N = 1024) projections, asserting bit-exact agreement with the reference
     Singer-31 hybrid-table search and exact VM instruction count <= closed-form
     worst-case ledger bound on every trial.
"""

from __future__ import annotations

import hashlib
import json
import math
import sys

P = 0x40000000000000000000000000000000224698FC094CF91B992D30ED00000001
ROUNDS = 56
D_INV5 = pow(5, -1, P - 1)
CAP_IV = 1 << 65
MASK256 = (1 << 256) - 1
MASK255 = (1 << 255) - 1
MASK146 = (1 << 146) - 1
MASK110 = (1 << 110) - 1
MASK51 = (1 << 51) - 1
MASK32 = (1 << 32) - 1
PROD_DELTA = 0x29D1060F5D6C898063F0647A20C81AD6A34AE

DS_V = 31
DS_K = 6
DS_SET = (0, 1, 3, 8, 12, 18)
CKPT_C = 5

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

OP_FADD, OP_FSUB, OP_FMUL, OP_LOAD, OP_STORE = 0, 1, 2, 3, 4
OP_ADD, OP_SUB, OP_ADDI, OP_SUBI, OP_MOVI = 5, 6, 7, 8, 9
OP_AND, OP_OR, OP_SHLI, OP_SHRI, OP_SHL, OP_SHR = 10, 11, 12, 13, 14, 15
OP_CMPLT, OP_CMPEQ, OP_BZ, OP_BNZ, OP_JMP = 16, 17, 18, 19, 20
OP_CALL, OP_RET, OP_RAND256, OP_HALT = 21, 22, 23, 24

R_CAP = (328, 329, 330)
R_CUR = 331
R_P1, R_P2, R_PR1, R_PR2 = 328, 329, 330, 331
R_S0, R_S1, R_S2, R_W0, R_W1, R_W2, R_T0 = 332, 333, 334, 335, 336, 337, 338
R_RA, R_RF = 339, 340
R_DELTA, R_REM, R_FH3, R_DP_W, R_DP_SH, R_MCAP_W = 341, 342, 343, 344, 345, 346
R_MASK146, R_MASK110, R_MASK51, R_MASK32, R_P, R_MASK255, R_ZERO, R_ONE = 347, 348, 349, 350, 351, 352, 353, 354
R_LINK_3W, R_LINK_DP, R_LINK_STEP, R_LINK_UNPK = 355, 356, 357, 358
R_CUR_X, R_CUR_SLOT, R_G_BASE = 359, 360, 361
R_TMP0, R_TMP1, R_TMP2, R_TMP3, R_TMP4, R_TMP5, R_TMP6, R_TMP7, R_TMP8, R_TMP9 = range(362, 372)
R_U_HI, R_U_LO, R_V_IDX, R_L_CYC, R_T2, R_HAS_MISS = 372, 373, 374, 375, 376, 377
N_REGS = 378

MEM_ORCHARD_RC, MEM_ORCHARD_MDS = 0, 192
MEM_LIT_BASE, MEM_WORK_BASE, MEM_TABLE_BASE = 201, 241, 257
MEM_STEP_CONST = MEM_TABLE_BASE

(LIT_DELTA, LIT_B, LIT_B_BLOCKS, LIT_RCAP, LIT_RS31_CAP, LIT_RS33_CAP, LIT_H3_LIMIT, LIT_MCAP_W,
 LIT_MASK146, LIT_MASK110, LIT_MASK51, LIT_MASK32, LIT_P, LIT_MASK255,
 LIT_D_INV5, LIT_INV_C, LIT_P2_0, LIT_INV_Q20, LIT_RATIO_12, LIT_Z0_FIX,
 LIT_MINV_00, LIT_MINV_01, LIT_MINV_02, LIT_MINV_10, LIT_MINV_11, LIT_MINV_12,
 LIT_CAP_IV, LIT_ZERO_WORDS, LIT_CKPT_LO_BASE, LIT_CKPT_HI_BASE,
 LIT_REDUCED_MASK, LIT_BASE_OFFSET, LIT_INV_OUT, LIT_DS_V,
 LIT_OFF0, LIT_OFF1, LIT_OFF2, LIT_OFF3, LIT_OFF4, LIT_OFF5) = range(40)

(WORK_X0, WORK_OUT_NK1, WORK_OUT_RHO1, WORK_OUT_NK2, WORK_OUT_RHO2,
 WORK_T1, WORK_XT2, WORK_E_T, WORK_MISS_U, WORK_MISS_P2,
 WORK_CUR_T, WORK_PREV1, WORK_PREV2, WORK_REM_SAV, WORK_S31_ST, WORK_N_CKPT) = range(MEM_WORK_BASE, MEM_WORK_BASE + 16)


def _mm(a, b):
    return [[(a[i][0] * b[0][j] + a[i][1] * b[1][j] + a[i][2] * b[2][j]) % P for j in range(3)] for i in range(3)]


def _mv(a, v):
    return [(a[i][0] * v[0] + a[i][1] * v[1] + a[i][2] * v[2]) % P for i in range(3)]


def _inv2(m2):
    id_ = pow((m2[0][0] * m2[1][1] - m2[0][1] * m2[1][0]) % P, P - 2, P)
    return [[m2[1][1] * id_ % P, (-m2[0][1] * id_) % P], [(-m2[1][0] * id_) % P, m2[0][0] * id_ % P]]


def _inv3(m):
    d = (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0]) + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])) % P
    invd = pow(d, P - 2, P)
    cof = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    for i in range(3):
        for j in range(3):
            rr = [k for k in range(3) if k != i]; cc = [k for k in range(3) if k != j]
            minor = (m[rr[0]][cc[0]] * m[rr[1]][cc[1]] - m[rr[0]][cc[1]] * m[rr[1]][cc[0]]) % P
            cof[j][i] = ((-minor if (i + j) & 1 else minor) * invd) % P
    return cof


def _nth_root(a, n):
    pm1 = P - 1; g = math.gcd(n, pm1)
    assert pow(a, pm1 // g, P) == 1
    k = pow(n // g, -1, pm1 // g)

    def sqrt_mod(val):
        q = pm1 >> 32; c = pow(5, q, P); x = pow(val, (q + 1) // 2, P); t = pow(val, q, P); ms = 32
        while t != 1:
            i = 1; tt = (t * t) % P
            while tt != 1: tt = (tt * tt) % P; i += 1
            b = pow(c, 1 << (ms - i - 1), P)
            x = (x * b) % P; c = (b * b) % P; t = (t * c) % P; ms = i
        return x

    y, gr = a, g
    while gr % 2 == 0: y = sqrt_mod(y); gr //= 2
    while gr % 3 == 0: y = pow(y, pow(3, -1, pm1 // 3), P); gr //= 3
    x = pow(y, k, P); assert pow(x, n, P) == a
    return x


def _permute_ref(state, rc, mds):
    s0, s1, s2 = state
    for idx in range(64):
        r = rc[idx]; s0 = (s0 + r[0]) % P; s1 = (s1 + r[1]) % P; s2 = (s2 + r[2]) % P
        x2 = (s0 * s0) % P; s0 = (x2 * x2 % P * s0) % P
        if idx < 4 or idx >= 60:
            x2 = (s1 * s1) % P; s1 = (x2 * x2 % P * s1) % P
            x2 = (s2 * s2) % P; s2 = (x2 * x2 % P * s2) % P
        s0, s1, s2 = (
            (mds[0][0] * s0 + mds[0][1] * s1 + mds[0][2] * s2) % P,
            (mds[1][0] * s0 + mds[1][1] * s1 + mds[1][2] * s2) % P,
            (mds[2][0] * s0 + mds[2][1] * s1 + mds[2][2] * s2) % P,
        )
    return s0


def _derive_ctx():
    rc_v = [int(h, 16) for h in _RC_HEX.split(",")]
    mds_v = [int(h, 16) for h in _MDS_HEX.split(",")]
    rc = tuple(tuple(rc_v[3 * i : 3 * i + 3]) for i in range(64))
    mds = tuple(tuple(mds_v[3 * i : 3 * i + 3]) for i in range(3))
    m = [list(row) for row in mds]; m_inv = _inv3(m)
    c2_5 = pow((CAP_IV + rc[0][2]) % P, 5, P); wr = m_inv[2]
    k_rhs = (c2_5 + wr[0] * rc[1][0] + wr[1] * rc[1][1] + wr[2] * rc[1][2]) % P
    z0_fix = k_rhs * pow(wr[0], P - 2, P) % P; ratio_12 = (-wr[2]) * pow(wr[1], P - 2, P) % P
    p2 = [(m[i][0] * pow(z0_fix, 5, P) + rc[2][i]) % P for i in range(3)]
    q2 = [(m[i][1] * pow(ratio_12, 5, P) + m[i][2]) % P for i in range(3)]
    inv_q20 = pow(q2[0], P - 2, P); alpha2 = [1, q2[1] * inv_q20 % P, q2[2] * inv_q20 % P]
    b1 = (p2[1] * pow(q2[1], P - 2, P) * q2[0] - p2[0]) % P
    b2 = (p2[2] * pow(q2[2], P - 2, P) * q2[0] - p2[0]) % P
    mc = [list(row) for row in m]; sp = []
    for _ in range(ROUNDS):
        mh = [[mc[1][1], mc[1][2]], [mc[2][1], mc[2][2]]]; mhi = _inv2(mh)
        vh = [(mc[0][1] * mhi[0][0] + mc[0][2] * mhi[1][0]) % P, (mc[0][1] * mhi[0][1] + mc[0][2] * mhi[1][1]) % P]
        sp.append((mc[0][0], vh, [mc[1][0], mc[2][0]]))
        mc = _mm([[1, 0, 0], [0, mh[0][0], mh[0][1]], [0, mh[1][0], mh[1][1]]], m)
    sp.reverse(); mr3 = mc
    hl = [None] * (ROUNDS + 1); hm = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]; hl[ROUNDS] = hm
    for r in range(ROUNDS - 1, -1, -1):
        p_ = _mm(hm, m); hm = [[1, 0, 0], [0, p_[1][1], p_[1][2]], [0, p_[2][1], p_[2][2]]]; hl[r] = hm
    rc3n_0 = _mv(hl[0], rc[4]); us = [0, 0]; kp = []
    for r in range(ROUNDS):
        hc = _mv(hl[r + 1], rc[5 + r] if r < ROUNDS - 1 else rc[60])
        kp.append((hc[0] - sp[r][1][0] * us[0] - sp[r][1][1] * us[1]) % P)
        us = [(us[0] - hc[1]) % P, (us[1] - hc[2]) % P]
    rc3s = [rc3n_0[0], (rc3n_0[1] - us[0]) % P, (rc3n_0[2] - us[1]) % P]
    ks = [(kp[r] + sp[r][1][0] * us[0] + sp[r][1][1] * us[1]) % P for r in range(ROUNDS)]

    def inst(cv):
        ic = pow(cv, P - 2, P); a2e = [a * ic % P for a in alpha2]
        m2r = [[m[i][j] * pow(a2e[j], 5, P) % P for j in range(3)] for i in range(3)]
        d2 = [pow(m2r[i][i], P - 2, P) for i in range(3)]
        m2n = [[m2r[i][j] * d2[i] % P for j in range(3)] for i in range(3)]
        rc2n = [rc[3][i] * d2[i] % P for i in range(3)]
        d2i5 = [pow(pow(d2[j], 5, P), P - 2, P) for j in range(3)]
        m3r = [[mr3[i][j] * d2i5[j] % P for j in range(3)] for i in range(3)]
        d3 = [pow(m3r[i][i], P - 2, P) for i in range(3)]
        m3n = [[m3r[i][j] * d3[i] % P for j in range(3)] for i in range(3)]
        rc3n = [rc3s[i] * d3[i] % P for i in range(3)]
        gm = [d3[0]]; pp = []; id31, id32 = pow(d3[1], P - 2, P), pow(d3[2], P - 2, P)
        for r in range(ROUNDS):
            m00, vh, wv = sp[r]; gc = gm[-1]; gc5 = pow(gc, 5, P); gn = gc5 * pow(m00, P - 2, P) % P; gm.append(gn); ig5 = pow(gc5, P - 2, P)
            pp.append((gn * vh[0] % P * id31 % P, gn * vh[1] % P * id32 % P, gn * ks[r] % P, d3[1] * wv[0] % P * ig5 % P, d3[2] * wv[1] % P * ig5 % P))
        din = [gm[ROUNDS], d3[1], d3[2]]; f60 = []
        for idx in (60, 61, 62):
            di5 = [pow(pow(din[j], 5, P), P - 2, P) for j in range(3)]
            mr = [[m[i][j] * di5[j] % P for j in range(3)] for i in range(3)]
            do = [pow(mr[i][i], P - 2, P) for i in range(3)]
            f60.append(([[mr[i][j] * do[i] % P for j in range(3)] for i in range(3)], [rc[idx + 1][i] * do[i] % P for i in range(3)]))
            din = do
        d63i5 = [pow(pow(din[j], 5, P), P - 2, P) for j in range(3)]
        r63r = [m[0][j] * d63i5[j] % P for j in range(3)]
        os_ = pow(r63r[0], P - 2, P)
        return cv * b1 % P, cv * b2 % P, m2n, rc2n, m3n, rc3n, tuple(pp), tuple(f60), os_, r63r[1] * os_ % P, r63r[2] * os_ % P

    base = inst(1); ei = [25 * pow(5, ROUNDS, P - 1) % (P - 1), 25, 25]
    for _ in range(3): ei = [5 * e % (P - 1) for e in ei]
    c_opt = _nth_root(pow(base[10], P - 2, P), (5 * ei[0] - 5 * ei[2]) % (P - 1))
    b1s, b2s, m2n, rc2n, m3n, rc3n, pp, f60, os_, r1, r2 = inst(c_opt)
    assert r2 == 1
    consts = [b1s, b2s]
    for mn, rcn in ((m2n, rc2n), (m3n, rc3n)):
        consts.extend([mn[0][1], mn[0][2], rcn[0], mn[1][0], mn[1][2], rcn[1], mn[2][0], mn[2][1], rcn[2]])
    for row in pp: consts.extend(row)
    for mn, rcn in f60:
        consts.extend([mn[0][1], mn[0][2], rcn[0], mn[1][0], mn[1][2], rcn[1], mn[2][0], mn[2][1], rcn[2]])
    consts.append(r1); assert len(consts) == 328
    ctx = {
        "rc": rc, "mds": mds, "m_inv": m_inv, "z0_fix": z0_fix, "ratio_12": ratio_12,
        "p2": p2, "inv_q20": inv_q20, "c_opt": c_opt, "inv_c": pow(c_opt, P - 2, P),
        "out_scale": os_, "inv_out": pow(os_, P - 2, P), "step_consts": tuple(consts),
        "f_pre": ((m2n[0][1], m2n[0][2], rc2n[0], m2n[1][0], m2n[1][2], rc2n[1], m2n[2][0], m2n[2][1], rc2n[2]),
                  (m3n[0][1], m3n[0][2], rc3n[0], m3n[1][0], m3n[1][2], rc3n[1], m3n[2][0], m3n[2][1], rc3n[2])),
        "p_params": pp, "f_post": tuple((mn[0][1], mn[0][2], rcn[0], mn[1][0], mn[1][2], rcn[1], mn[2][0], mn[2][1], rcn[2]) for mn, rcn in f60),
        "b1_s": b1s, "b2_s": b2s, "r63_m1": r1,
    }
    for tv in (0, 1, 7, 42, P - 1):
        nk, rho = _recover_phi(tv, ctx)
        assert (_step_fast(tv, ctx) * ctx["inv_out"]) % P == _permute_ref((nk, rho, CAP_IV), rc, mds)
    return ctx


def _step_fast(t_s, ctx):
    _p = P
    s0 = t_s; s1 = (t_s + ctx["b1_s"]) % _p; s2 = (t_s + ctx["b2_s"]) % _p
    for m01, m02, r0, m10, m12, r1, m20, m21, r2 in ctx["f_pre"]:
        x = (s0 * s0) % _p; w0 = ((x * x) % _p * s0) % _p
        x = (s1 * s1) % _p; w1 = ((x * x) % _p * s1) % _p
        x = (s2 * s2) % _p; w2 = ((x * x) % _p * s2) % _p
        s0 = (w0 + m01 * w1 + m02 * w2 + r0) % _p; s1 = (m10 * w0 + w1 + m12 * w2 + r1) % _p; s2 = (m20 * w0 + m21 * w1 + w2 + r2) % _p
    for c1, c2, ck, w1p, w2p in ctx["p_params"]:
        x = (s0 * s0) % _p; y = ((x * x) % _p * s0) % _p
        s0 = (y + c1 * s1 + c2 * s2 + ck) % _p; s1 = (s1 + w1p * y) % _p; s2 = (s2 + w2p * y) % _p
    for m01, m02, r0, m10, m12, r1, m20, m21, r2 in ctx["f_post"]:
        x = (s0 * s0) % _p; w0 = ((x * x) % _p * s0) % _p
        x = (s1 * s1) % _p; w1 = ((x * x) % _p * s1) % _p
        x = (s2 * s2) % _p; w2 = ((x * x) % _p * s2) % _p
        s0 = (w0 + m01 * w1 + m02 * w2 + r0) % _p; s1 = (m10 * w0 + w1 + m12 * w2 + r1) % _p; s2 = (m20 * w0 + m21 * w1 + w2 + r2) % _p
    x = (s0 * s0) % _p; w0 = ((x * x) % _p * s0) % _p
    x = (s1 * s1) % _p; w1 = ((x * x) % _p * s1) % _p
    x = (s2 * s2) % _p; w2 = ((x * x) % _p * s2) % _p
    return (w0 + ctx["r63_m1"] * w1 + w2) % _p


def _recover_phi(t_s, ctx):
    t_orig = ((t_s * ctx["inv_c"] - ctx["p2"][0]) * ctx["inv_q20"]) % P
    z2 = pow(t_orig, D_INV5, P); z1 = (ctx["ratio_12"] * z2) % P
    rc1 = ctx["rc"][1]; d0 = (ctx["z0_fix"] - rc1[0]) % P; d1 = (z1 - rc1[1]) % P; d2 = (z2 - rc1[2]) % P
    mi = ctx["m_inv"]
    u0 = (mi[0][0] * d0 + mi[0][1] * d1 + mi[0][2] * d2) % P
    u1 = (mi[1][0] * d0 + mi[1][1] * d1 + mi[1][2] * d2) % P
    return (pow(u0, D_INV5, P) - ctx["rc"][0][0]) % P, (pow(u1, D_INV5, P) - ctx["rc"][0][1]) % P


def _msg_hex(nk, rho):
    return (nk.to_bytes(32, "little") + rho.to_bytes(32, "little")).hex()


def _sample_x0(seed_hex):
    raw = hashlib.shake_256(bytes.fromhex(seed_hex)).digest(128 * 32)
    for i in range(128):
        w = int.from_bytes(raw[32 * i : 32 * (i + 1)], "little") & MASK255
        if w < P: return w
    raise RuntimeError("rejection sampling cap exceeded")


def _run_trail_w14(req, ctx):
    assert req["event"]["kind"] == "digest-xor-mask"
    assert int(req["event"]["mask_hex"], 16) == (0xFF3F << 240) and int(req["event"]["expected_hex"], 16) == 0
    inv_out = ctx["inv_out"]
    ds_map = {pos: idx for idx, pos in enumerate(DS_SET)}
    out = []
    for item in req["trials"]:
        x = _sample_x0(item["seed"]); seen = {}; caps = [0, 0, 0]; msg_a = msg_b = None; hits3 = 0
        for step_idx in range(128):
            nxt = _step_fast(x, ctx)
            pos = step_idx % DS_V
            if pos in ds_map:
                sg = ds_map[pos] % 3; caps[sg] = nxt
                if sg == 2:
                    if (caps[0] & caps[1] & caps[2]) < PROD_DELTA:
                        hits3 += 1
                    else:
                        assert caps[0] >= PROD_DELTA and caps[1] >= PROD_DELTA and caps[2] >= PROD_DELTA
            key = ((nxt * inv_out) % P) & 0x3FFF
            if msg_a is None:
                if key in seen and seen[key] != x:
                    msg_a = _msg_hex(*_recover_phi(seen[key], ctx))
                    msg_b = _msg_hex(*_recover_phi(x, ctx))
                elif key not in seen:
                    seen[key] = x
            x = nxt
        out.append({"trial": item["trial"], "message_a_hex": msg_a, "message_b_hex": msg_b,
                    "observations": {"trail_steps": 128, "singer31_and3_hits": hits3}})
    return out


def _compile_w10():
    code = []; labels = {}
    def L(name): labels[name] = len(code)
    def E(op, a=0, b=0, c=0): code.append((op, a, b, c))
    def LL(reg, idx): E(OP_MOVI, R_TMP9, MEM_LIT_BASE + idx); E(OP_LOAD, reg, R_TMP9)
    def SW(waddr, reg): E(OP_MOVI, R_TMP9, waddr); E(OP_STORE, R_TMP9, reg)
    def LW(reg, waddr): E(OP_MOVI, R_TMP9, waddr); E(OP_LOAD, reg, R_TMP9)

    def emit_step(src_r, dst_r):
        s0_l = len(code); ci = 0
        E(OP_FADD, R_S1, src_r, ci); ci += 1; E(OP_FADD, R_S2, src_r, ci); ci += 1
        def ef(a0, a1, a2, ci_):
            E(OP_FMUL, R_T0, a0, a0); E(OP_FMUL, R_T0, R_T0, R_T0); E(OP_FMUL, R_W0, R_T0, a0)
            E(OP_FMUL, R_T0, a1, a1); E(OP_FMUL, R_T0, R_T0, R_T0); E(OP_FMUL, R_W1, R_T0, a1)
            E(OP_FMUL, R_T0, a2, a2); E(OP_FMUL, R_T0, R_T0, R_T0); E(OP_FMUL, R_W2, R_T0, a2)
            E(OP_FMUL, R_T0, ci_, R_W1); ci_ += 1; E(OP_FADD, R_S0, R_W0, R_T0); E(OP_FMUL, R_T0, ci_, R_W2); ci_ += 1; E(OP_FADD, R_S0, R_S0, R_T0); E(OP_FADD, R_S0, R_S0, ci_); ci_ += 1
            E(OP_FMUL, R_T0, ci_, R_W0); ci_ += 1; E(OP_FADD, R_S1, R_W1, R_T0); E(OP_FMUL, R_T0, ci_, R_W2); ci_ += 1; E(OP_FADD, R_S1, R_S1, R_T0); E(OP_FADD, R_S1, R_S1, ci_); ci_ += 1
            E(OP_FMUL, R_T0, ci_, R_W0); ci_ += 1; E(OP_FADD, R_S2, R_W2, R_T0); E(OP_FMUL, R_T0, ci_, R_W1); ci_ += 1; E(OP_FADD, R_S2, R_S2, R_T0); E(OP_FADD, R_S2, R_S2, ci_); ci_ += 1
            return ci_
        ci = ef(src_r, R_S1, R_S2, ci); ci = ef(R_S0, R_S1, R_S2, ci)
        for _ in range(ROUNDS):
            E(OP_FMUL, R_T0, R_S0, R_S0); E(OP_FMUL, R_T0, R_T0, R_T0); E(OP_FMUL, R_W0, R_T0, R_S0)
            E(OP_FMUL, R_T0, ci, R_S1); ci += 1; E(OP_FADD, R_S0, R_W0, R_T0)
            E(OP_FMUL, R_T0, ci, R_S2); ci += 1; E(OP_FADD, R_S0, R_S0, R_T0); E(OP_FADD, R_S0, R_S0, ci); ci += 1
            E(OP_FMUL, R_T0, ci, R_W0); ci += 1; E(OP_FADD, R_S1, R_S1, R_T0)
            E(OP_FMUL, R_T0, ci, R_W0); ci += 1; E(OP_FADD, R_S2, R_S2, R_T0)
        for _ in range(3): ci = ef(R_S0, R_S1, R_S2, ci)
        E(OP_FMUL, R_T0, R_S0, R_S0); E(OP_FMUL, R_T0, R_T0, R_T0); E(OP_FMUL, R_W0, R_T0, R_S0)
        E(OP_FMUL, R_T0, R_S1, R_S1); E(OP_FMUL, R_T0, R_T0, R_T0); E(OP_FMUL, R_W1, R_T0, R_S1)
        E(OP_FMUL, R_T0, R_S2, R_S2); E(OP_FMUL, R_T0, R_T0, R_T0); E(OP_FMUL, R_W2, R_T0, R_S2)
        E(OP_FMUL, R_T0, ci, R_W1); ci += 1; E(OP_FADD, R_T0, R_W0, R_T0); E(OP_FADD, dst_r, R_T0, R_W2)
        assert ci == 328 and len(code) - s0_l == 806

    def emit_step_rw(src_r, dst_r):
        LL(R_TMP8, LIT_BASE_OFFSET); E(OP_FADD, R_TMP7, src_r, R_TMP8); emit_step(R_TMP7, dst_r)
        LL(R_TMP8, LIT_INV_OUT); E(OP_FMUL, dst_r, dst_r, R_TMP8); LL(R_TMP8, LIT_REDUCED_MASK); E(OP_AND, dst_r, dst_r, R_TMP8)

    # Phase 0
    E(OP_MOVI, R_ZERO, 0); E(OP_MOVI, R_ONE, 1); E(OP_MOVI, R_TMP0, MEM_STEP_CONST)
    for k in range(328):
        E(OP_LOAD, k, R_TMP0)
        if k < 327: E(OP_ADDI, R_TMP0, R_TMP0, 1)
    for rg, li in ((R_DELTA, LIT_DELTA), (R_REM, LIT_B_BLOCKS), (R_FH3, LIT_H3_LIMIT), (R_MCAP_W, LIT_MCAP_W),
                   (R_MASK146, LIT_MASK146), (R_MASK110, LIT_MASK110), (R_MASK51, LIT_MASK51), (R_MASK32, LIT_MASK32),
                   (R_P, LIT_P), (R_MASK255, LIT_MASK255)):
        LL(rg, li)
    E(OP_MOVI, R_DP_W, 0); E(OP_MOVI, R_DP_SH, 0); SW(WORK_N_CKPT, R_ZERO)
    E(OP_MOVI, R_TMP0, MEM_TABLE_BASE); LL(R_TMP1, LIT_ZERO_WORDS)
    L("zl"); E(OP_BZ, R_TMP1, "zd"); E(OP_STORE, R_TMP0, R_ZERO); E(OP_ADDI, R_TMP0, R_TMP0, 1); E(OP_SUBI, R_TMP1, R_TMP1, 1); E(OP_JMP, "zl"); L("zd")
    E(OP_MOVI, R_TMP1, 128); L("sx0"); E(OP_BZ, R_TMP1, "ab"); E(OP_SUBI, R_TMP1, R_TMP1, 1); E(OP_RAND256, R_CUR)
    LL(R_TMP2, LIT_REDUCED_MASK); E(OP_AND, R_CUR, R_CUR, R_TMP2)
    SW(WORK_X0, R_CUR)

    # Phase 1: Singer (31, 6, 1) unrolled 31-step walk with two 3-way AND filters
    L("wl")
    ds_map = {pos: idx for idx, pos in enumerate(DS_SET)}
    cur_r = R_CUR
    for step_i in range(DS_V):
        if step_i in ds_map:
            sl = ds_map[step_i]; g_id = sl // 3; sg = sl % 3; dst_r = R_CAP[sg]
            emit_step_rw(cur_r, dst_r); cur_r = dst_r
            if sg == 1:
                E(OP_AND, R_RA, R_CAP[0], R_CAP[1])
            elif sg == 2:
                E(OP_AND, R_RA, R_RA, R_CAP[2])
                E(OP_CMPLT, R_RF, R_RA, R_DELTA); E(OP_BZ, R_RF, f"gd{g_id}")
                E(OP_MOVI, R_G_BASE, g_id * 3); E(OP_CALL, R_LINK_3W, "h3w")
                L(f"gd{g_id}")
        else:
            emit_step_rw(cur_r, R_CUR); cur_r = R_CUR
    E(OP_SUBI, R_REM, R_REM, 1); E(OP_BNZ, R_REM, "wl"); E(OP_JMP, "ab")

    # Dual in-place STEP subroutines
    L("stsub0"); emit_step_rw(R_P1, R_P1); E(OP_RET, R_LINK_STEP)
    L("stsub1"); emit_step_rw(R_P2, R_P2); E(OP_RET, R_LINK_STEP)

    # 3-way hit handler h3w
    L("h3w")
    for s in range(3):
        E(OP_CMPLT, R_RF, R_CAP[s], R_DELTA); E(OP_BZ, R_RF, f"h3n{s}")
        E(OP_ADDI, R_TMP0, R_G_BASE, MEM_LIT_BASE + LIT_OFF0 + s); E(OP_LOAD, R_CUR_SLOT, R_TMP0)
        E(OP_ADD, R_CUR_X, R_CAP[s], R_ZERO); E(OP_CALL, R_LINK_DP, "dph"); L(f"h3n{s}")
    E(OP_SUBI, R_FH3, R_FH3, 1); E(OP_BZ, R_FH3, "ab"); E(OP_RET, R_LINK_3W)

    # Phase 2: Hybrid 51-bit tag (5/word) + C=5 checkpoint handler
    L("dph")
    LL(R_TMP0, LIT_B_BLOCKS); E(OP_SUB, R_TMP0, R_TMP0, R_REM)
    E(OP_SHLI, R_TMP1, R_TMP0, 5); E(OP_SUB, R_TMP1, R_TMP1, R_TMP0)
    E(OP_ADDI, R_TMP3, R_G_BASE, MEM_LIT_BASE + LIT_OFF0 + 2); E(OP_LOAD, R_TMP3, R_TMP3)
    E(OP_ADD, R_TMP3, R_TMP1, R_TMP3); SW(WORK_E_T, R_TMP3)
    E(OP_ADD, R_TMP1, R_TMP1, R_CUR_SLOT); E(OP_AND, R_TMP6, R_CUR_X, R_MASK51)
    E(OP_MOVI, R_TMP2, 0)
    L("dsw"); E(OP_CMPLT, R_RF, R_TMP2, R_DP_W); E(OP_BZ, R_RF, "dsp")
    E(OP_ADDI, R_TMP3, R_TMP2, MEM_TABLE_BASE); E(OP_LOAD, R_TMP4, R_TMP3)
    for slot in range(5):
        E(OP_AND, R_TMP5, R_TMP4, R_MASK51); E(OP_CMPEQ, R_RF, R_TMP5, R_TMP6); E(OP_BNZ, R_RF, "p3")
        if slot < 4: E(OP_SHRI, R_TMP4, R_TMP4, 51)
    E(OP_ADDI, R_TMP2, R_TMP2, 1); E(OP_JMP, "dsw")
    L("dsp"); E(OP_BZ, R_DP_SH, "dnf")
    E(OP_ADDI, R_TMP3, R_DP_W, MEM_TABLE_BASE); E(OP_LOAD, R_TMP4, R_TMP3); E(OP_MOVI, R_TMP7, 0)
    L("dspl"); E(OP_CMPLT, R_RF, R_TMP7, R_DP_SH); E(OP_BZ, R_RF, "dnf")
    E(OP_AND, R_TMP5, R_TMP4, R_MASK51); E(OP_CMPEQ, R_RF, R_TMP5, R_TMP6); E(OP_BNZ, R_RF, "p3")
    E(OP_SHRI, R_TMP4, R_TMP4, 51); E(OP_ADDI, R_TMP7, R_TMP7, 51); E(OP_JMP, "dspl")
    L("dnf"); E(OP_CMPEQ, R_RF, R_DP_W, R_MCAP_W); E(OP_BNZ, R_RF, "ab")
    E(OP_ADDI, R_TMP3, R_DP_W, MEM_TABLE_BASE); E(OP_LOAD, R_TMP4, R_TMP3)
    E(OP_SHL, R_TMP7, R_TMP6, R_DP_SH); E(OP_OR, R_TMP4, R_TMP4, R_TMP7); E(OP_STORE, R_TMP3, R_TMP4)
    E(OP_BNZ, R_DP_SH, "dadv")
    LL(R_TMP4, LIT_CKPT_LO_BASE); E(OP_ADD, R_TMP4, R_TMP4, R_DP_W)
    E(OP_AND, R_TMP7, R_TMP1, R_MASK110); E(OP_SHLI, R_TMP7, R_TMP7, 146); E(OP_OR, R_TMP7, R_TMP7, R_CUR_X); E(OP_STORE, R_TMP4, R_TMP7)
    E(OP_SHRI, R_TMP7, R_TMP1, 110); E(OP_SHRI, R_TMP4, R_DP_W, 3); LL(R_TMP8, LIT_CKPT_HI_BASE); E(OP_ADD, R_TMP4, R_TMP4, R_TMP8); E(OP_LOAD, R_TMP8, R_TMP4)
    E(OP_MOVI, R_TMP5, 7); E(OP_AND, R_TMP5, R_DP_W, R_TMP5); E(OP_SHLI, R_TMP5, R_TMP5, 5)
    E(OP_SHL, R_TMP7, R_TMP7, R_TMP5); E(OP_OR, R_TMP8, R_TMP8, R_TMP7); E(OP_STORE, R_TMP4, R_TMP8)
    E(OP_ADDI, R_TMP8, R_DP_W, 1); SW(WORK_N_CKPT, R_TMP8)
    L("dadv"); E(OP_ADDI, R_DP_SH, R_DP_SH, 51); E(OP_MOVI, R_TMP5, 255); E(OP_CMPEQ, R_RF, R_DP_SH, R_TMP5); E(OP_BZ, R_RF, "dret")
    E(OP_MOVI, R_DP_SH, 0); E(OP_ADDI, R_DP_W, R_DP_W, 1)
    L("dret"); E(OP_RET, R_LINK_DP)

    # Checkpoint unpack
    L("unpk"); E(OP_BNZ, R_TMP0, "unpk_r")
    LW(R_TMP1, WORK_X0); E(OP_MOVI, R_TMP2, 0); E(OP_RET, R_LINK_UNPK)
    L("unpk_r"); E(OP_SUBI, R_TMP3, R_TMP0, 1)
    LL(R_TMP4, LIT_CKPT_LO_BASE); E(OP_ADD, R_TMP4, R_TMP4, R_TMP3); E(OP_LOAD, R_TMP5, R_TMP4)
    E(OP_AND, R_TMP1, R_TMP5, R_MASK146); E(OP_SHRI, R_TMP2, R_TMP5, 146)
    E(OP_SHRI, R_TMP4, R_TMP3, 3); LL(R_TMP5, LIT_CKPT_HI_BASE); E(OP_ADD, R_TMP4, R_TMP4, R_TMP5); E(OP_LOAD, R_TMP5, R_TMP4)
    E(OP_MOVI, R_TMP6, 7); E(OP_AND, R_TMP6, R_TMP3, R_TMP6); E(OP_SHLI, R_TMP6, R_TMP6, 5)
    E(OP_SHR, R_TMP5, R_TMP5, R_TMP6); E(OP_AND, R_TMP5, R_TMP5, R_MASK32); E(OP_SHLI, R_TMP5, R_TMP5, 110)
    E(OP_OR, R_TMP2, R_TMP2, R_TMP5); E(OP_RET, R_LINK_UNPK)

    # Phase 3
    L("p3")
    E(OP_ADD, R_T2, R_TMP1, R_ZERO); SW(WORK_XT2, R_CUR_X)
    LL(R_TMP0, LIT_B); LW(R_TMP3, WORK_E_T); E(OP_CMPLT, R_RF, R_TMP0, R_TMP3); E(OP_BNZ, R_RF, "ab")
    E(OP_SUB, R_REM, R_TMP0, R_TMP3); LL(R_TMP0, LIT_RCAP); E(OP_CMPLT, R_RF, R_TMP0, R_REM); E(OP_BZ, R_RF, "rco")
    E(OP_ADD, R_REM, R_TMP0, R_ZERO); L("rco")
    E(OP_ADDI, R_TMP0, R_TMP2, 1); E(OP_ADD, R_U_HI, R_TMP0, R_ZERO); E(OP_CALL, R_LINK_UNPK, "unpk")
    E(OP_ADD, R_P1, R_TMP1, R_ZERO); SW(WORK_T1, R_TMP2); SW(WORK_REM_SAV, R_REM)
    LL(R_TMP3, LIT_RS31_CAP); E(OP_CMPLT, R_RF, R_TMP3, R_REM); E(OP_BZ, R_RF, "s31_c")
    E(OP_ADD, R_REM, R_TMP3, R_ZERO); L("s31_c"); SW(WORK_S31_ST, R_REM); LW(R_U_LO, WORK_XT2)
    E(OP_CMPEQ, R_RF, R_P1, R_U_LO); E(OP_BNZ, R_RF, "s31_ok")
    L("s31_l"); E(OP_BZ, R_REM, "ab"); E(OP_SUBI, R_REM, R_REM, 1); E(OP_CALL, R_LINK_STEP, "stsub0")
    E(OP_CMPEQ, R_RF, R_P1, R_U_LO); E(OP_BZ, R_RF, "s31_l")
    L("s31_ok"); LW(R_TMP3, WORK_S31_ST); E(OP_SUB, R_TMP3, R_TMP3, R_REM)
    LW(R_TMP5, WORK_REM_SAV); E(OP_SUB, R_REM, R_TMP5, R_TMP3)
    LW(R_TMP4, WORK_T1); E(OP_ADD, R_TMP4, R_TMP4, R_TMP3)
    E(OP_CMPLT, R_RF, R_TMP4, R_T2); E(OP_BZ, R_RF, "ab")
    E(OP_SUB, R_L_CYC, R_T2, R_TMP4); SW(WORK_T1, R_TMP4)
    E(OP_ADD, R_TMP0, R_U_HI, R_ZERO); E(OP_CALL, R_LINK_UNPK, "unpk"); LW(R_TMP4, WORK_T1)
    E(OP_CMPLT, R_RF, R_TMP2, R_TMP4); E(OP_BNZ, R_RF, "s32_init"); E(OP_SUBI, R_U_HI, R_U_HI, 1)

    L("s32_init"); LW(R_V_IDX, WORK_N_CKPT)
    L("s32_out"); E(OP_ADD, R_TMP0, R_U_HI, R_ZERO); E(OP_CALL, R_LINK_UNPK, "unpk"); E(OP_ADD, R_TMP7, R_TMP2, R_L_CYC)
    L("s32_fv"); E(OP_ADD, R_TMP0, R_V_IDX, R_ZERO); E(OP_CALL, R_LINK_UNPK, "unpk")
    E(OP_CMPLT, R_RF, R_TMP7, R_TMP2); E(OP_BZ, R_RF, "s32_fvd"); E(OP_SUBI, R_V_IDX, R_V_IDX, 1); E(OP_JMP, "s32_fv")
    L("s32_fvd"); E(OP_ADD, R_P2, R_TMP1, R_ZERO); SW(WORK_CUR_T, R_TMP2); E(OP_ADD, R_TMP8, R_TMP2, R_ZERO); E(OP_ADD, R_U_LO, R_U_HI, R_ZERO)
    L("s32_ful"); E(OP_BZ, R_U_LO, "s32_fuld")
    E(OP_SUBI, R_TMP0, R_U_LO, 1); E(OP_CALL, R_LINK_UNPK, "unpk"); E(OP_ADD, R_TMP2, R_TMP2, R_L_CYC)
    E(OP_CMPLT, R_RF, R_TMP2, R_TMP8); E(OP_BNZ, R_RF, "s32_fuld"); E(OP_SUBI, R_U_LO, R_U_LO, 1); E(OP_JMP, "s32_ful")
    L("s32_fuld"); E(OP_MOVI, R_HAS_MISS, 0); E(OP_ADD, R_TMP0, R_U_LO, R_ZERO)
    L("s32_u"); E(OP_CALL, R_LINK_UNPK, "unpk"); E(OP_ADD, R_TMP7, R_TMP2, R_L_CYC); LW(R_TMP8, WORK_CUR_T); E(OP_SUB, R_TMP4, R_TMP7, R_TMP8)
    E(OP_BZ, R_TMP4, "s32_chk"); E(OP_CMPLT, R_RF, R_REM, R_TMP4); E(OP_BNZ, R_RF, "ab"); E(OP_SUB, R_REM, R_REM, R_TMP4); SW(WORK_CUR_T, R_TMP7)
    L("s32_wl"); E(OP_CALL, R_LINK_STEP, "stsub1"); E(OP_SUBI, R_TMP4, R_TMP4, 1); E(OP_BNZ, R_TMP4, "s32_wl")
    L("s32_chk"); E(OP_CMPEQ, R_RF, R_P2, R_TMP1); E(OP_BNZ, R_RF, "s32_nu")
    E(OP_MOVI, R_HAS_MISS, 1); SW(WORK_MISS_U, R_TMP0); SW(WORK_MISS_P2, R_P2)
    L("s32_nu"); E(OP_CMPEQ, R_RF, R_TMP0, R_U_HI); E(OP_BNZ, R_RF, "s32_ud"); E(OP_ADDI, R_TMP0, R_TMP0, 1); E(OP_JMP, "s32_u")
    L("s32_ud"); E(OP_BNZ, R_HAS_MISS, "s33_ls"); E(OP_BZ, R_U_LO, "ab"); E(OP_SUBI, R_U_HI, R_U_LO, 1); E(OP_JMP, "s32_out")

    L("s33_ls"); LW(R_TMP0, WORK_MISS_U); E(OP_CALL, R_LINK_UNPK, "unpk"); E(OP_ADD, R_P1, R_TMP1, R_ZERO); LW(R_P2, WORK_MISS_P2)
    E(OP_CMPEQ, R_RF, R_P1, R_P2); E(OP_BNZ, R_RF, "ab")
    LL(R_TMP3, LIT_RS33_CAP); E(OP_CMPLT, R_RF, R_TMP3, R_REM); E(OP_BZ, R_RF, "s33_c"); E(OP_ADD, R_REM, R_TMP3, R_ZERO); L("s33_c")
    E(OP_SHRI, R_REM, R_REM, 1)
    L("lsl"); E(OP_BZ, R_REM, "ab"); E(OP_SUBI, R_REM, R_REM, 1)
    E(OP_ADD, R_PR1, R_P1, R_ZERO); E(OP_CALL, R_LINK_STEP, "stsub0")
    E(OP_ADD, R_PR2, R_P2, R_ZERO); E(OP_CALL, R_LINK_STEP, "stsub1")
    E(OP_CMPEQ, R_RF, R_P1, R_P2); E(OP_BZ, R_RF, "lsl")
    E(OP_CMPEQ, R_RF, R_PR1, R_PR2); E(OP_BNZ, R_RF, "ab")
    LL(R_TMP2, LIT_BASE_OFFSET); E(OP_FADD, R_PR1, R_PR1, R_TMP2); E(OP_FADD, R_PR2, R_PR2, R_TMP2)
    SW(WORK_PREV1, R_PR1); SW(WORK_PREV2, R_PR2)
    E(OP_ADD, R_TMP0, R_PR1, R_ZERO); E(OP_CALL, R_LINK_3W, "rphi"); SW(WORK_OUT_NK1, R_TMP1); SW(WORK_OUT_RHO1, R_TMP2)
    LW(R_TMP0, WORK_PREV2); E(OP_CALL, R_LINK_3W, "rphi"); SW(WORK_OUT_NK2, R_TMP1); SW(WORK_OUT_RHO2, R_TMP2)
    LW(R_TMP3, WORK_OUT_NK1); LW(R_TMP4, WORK_OUT_RHO1)
    E(OP_CMPEQ, R_RF, R_TMP3, R_TMP1); E(OP_BZ, R_RF, "vd"); E(OP_CMPEQ, R_RF, R_TMP4, R_TMP2); E(OP_BNZ, R_RF, "ab")
    L("vd"); E(OP_ADD, R_S0, R_TMP3, R_ZERO); E(OP_ADD, R_S1, R_TMP4, R_ZERO); E(OP_CALL, R_LINK_3W, "refd"); E(OP_ADD, R_P1, R_S0, R_ZERO)
    LW(R_S0, WORK_OUT_NK2); LW(R_S1, WORK_OUT_RHO2); E(OP_CALL, R_LINK_3W, "refd")
    LL(R_TMP2, LIT_REDUCED_MASK); E(OP_AND, R_P1, R_P1, R_TMP2); E(OP_AND, R_S0, R_S0, R_TMP2)
    E(OP_CMPEQ, R_RF, R_P1, R_S0); E(OP_BZ, R_RF, "ab"); E(OP_HALT, R_ONE); L("ab"); E(OP_HALT, R_ZERO)

    # Cold subroutines: rphi, pow, refd
    L("rphi")
    LL(R_TMP3, LIT_INV_C); E(OP_FMUL, R_TMP1, R_TMP0, R_TMP3); LL(R_TMP3, LIT_P2_0); E(OP_FSUB, R_TMP1, R_TMP1, R_TMP3); LL(R_TMP3, LIT_INV_Q20); E(OP_FMUL, R_TMP1, R_TMP1, R_TMP3)
    LL(R_TMP2, LIT_D_INV5); E(OP_CALL, R_LINK_DP, "pow"); E(OP_ADD, R_TMP5, R_TMP3, R_ZERO); LL(R_TMP4, LIT_RATIO_12); E(OP_FMUL, R_TMP4, R_TMP4, R_TMP5)
    LL(R_TMP6, LIT_Z0_FIX); E(OP_MOVI, R_TMP0, MEM_ORCHARD_RC + 3); E(OP_LOAD, R_TMP7, R_TMP0); E(OP_FSUB, R_TMP6, R_TMP6, R_TMP7)
    E(OP_MOVI, R_TMP0, MEM_ORCHARD_RC + 4); E(OP_LOAD, R_TMP7, R_TMP0); E(OP_FSUB, R_TMP4, R_TMP4, R_TMP7)
    E(OP_MOVI, R_TMP0, MEM_ORCHARD_RC + 5); E(OP_LOAD, R_TMP7, R_TMP0); E(OP_FSUB, R_TMP5, R_TMP5, R_TMP7)
    LL(R_TMP7, LIT_MINV_00); E(OP_FMUL, R_TMP8, R_TMP7, R_TMP6); LL(R_TMP7, LIT_MINV_01); E(OP_FMUL, R_TMP0, R_TMP7, R_TMP4); E(OP_FADD, R_TMP8, R_TMP8, R_TMP0); LL(R_TMP7, LIT_MINV_02); E(OP_FMUL, R_TMP0, R_TMP7, R_TMP5); E(OP_FADD, R_TMP8, R_TMP8, R_TMP0)
    LL(R_TMP7, LIT_MINV_10); E(OP_FMUL, R_S0, R_TMP7, R_TMP6); LL(R_TMP7, LIT_MINV_11); E(OP_FMUL, R_TMP0, R_TMP7, R_TMP4); E(OP_FADD, R_S0, R_S0, R_TMP0); LL(R_TMP7, LIT_MINV_12); E(OP_FMUL, R_TMP0, R_TMP7, R_TMP5); E(OP_FADD, R_S0, R_S0, R_TMP0)
    E(OP_ADD, R_TMP1, R_TMP8, R_ZERO); LL(R_TMP2, LIT_D_INV5); E(OP_CALL, R_LINK_DP, "pow"); E(OP_MOVI, R_TMP0, MEM_ORCHARD_RC); E(OP_LOAD, R_TMP7, R_TMP0); E(OP_FSUB, R_TMP8, R_TMP3, R_TMP7)
    E(OP_ADD, R_TMP1, R_S0, R_ZERO); LL(R_TMP2, LIT_D_INV5); E(OP_CALL, R_LINK_DP, "pow"); E(OP_MOVI, R_TMP0, MEM_ORCHARD_RC + 1); E(OP_LOAD, R_TMP7, R_TMP0); E(OP_FSUB, R_TMP2, R_TMP3, R_TMP7)
    E(OP_ADD, R_TMP1, R_TMP8, R_ZERO); E(OP_RET, R_LINK_3W)

    L("pow"); E(OP_MOVI, R_TMP3, 1)
    L("pl"); E(OP_BZ, R_TMP2, "pd"); E(OP_AND, R_RF, R_TMP2, R_ONE); E(OP_BZ, R_RF, "ps"); E(OP_FMUL, R_TMP3, R_TMP3, R_TMP1)
    L("ps"); E(OP_FMUL, R_TMP1, R_TMP1, R_TMP1); E(OP_SHRI, R_TMP2, R_TMP2, 1); E(OP_JMP, "pl"); L("pd"); E(OP_RET, R_LINK_DP)

    L("refd"); LL(R_S2, LIT_CAP_IV); E(OP_MOVI, R_TMP6, 0); E(OP_MOVI, R_TMP7, MEM_ORCHARD_RC)
    L("rl"); E(OP_MOVI, R_TMP8, 64); E(OP_CMPLT, R_RF, R_TMP6, R_TMP8); E(OP_BZ, R_RF, "rd")
    E(OP_LOAD, R_T0, R_TMP7); E(OP_FADD, R_S0, R_S0, R_T0); E(OP_ADDI, R_TMP7, R_TMP7, 1)
    E(OP_LOAD, R_T0, R_TMP7); E(OP_FADD, R_S1, R_S1, R_T0); E(OP_ADDI, R_TMP7, R_TMP7, 1)
    E(OP_LOAD, R_T0, R_TMP7); E(OP_FADD, R_S2, R_S2, R_T0); E(OP_ADDI, R_TMP7, R_TMP7, 1)
    E(OP_FMUL, R_T0, R_S0, R_S0); E(OP_FMUL, R_T0, R_T0, R_T0); E(OP_FMUL, R_S0, R_T0, R_S0)
    E(OP_MOVI, R_TMP8, 4); E(OP_CMPLT, R_RF, R_TMP6, R_TMP8); E(OP_BNZ, R_RF, "rfs")
    E(OP_MOVI, R_TMP8, 60); E(OP_CMPLT, R_RF, R_TMP6, R_TMP8); E(OP_BNZ, R_RF, "rmd")
    L("rfs")
    E(OP_FMUL, R_T0, R_S1, R_S1); E(OP_FMUL, R_T0, R_T0, R_T0); E(OP_FMUL, R_S1, R_T0, R_S1)
    E(OP_FMUL, R_T0, R_S2, R_S2); E(OP_FMUL, R_T0, R_T0, R_T0); E(OP_FMUL, R_S2, R_T0, R_S2)
    L("rmd"); E(OP_MOVI, R_TMP8, MEM_ORCHARD_MDS)
    for out_r in (R_W0, R_W1, R_W2):
        E(OP_LOAD, R_T0, R_TMP8); E(OP_FMUL, out_r, R_T0, R_S0); E(OP_ADDI, R_TMP8, R_TMP8, 1)
        E(OP_LOAD, R_T0, R_TMP8); E(OP_FMUL, R_T0, R_T0, R_S1); E(OP_FADD, out_r, out_r, R_T0); E(OP_ADDI, R_TMP8, R_TMP8, 1)
        E(OP_LOAD, R_T0, R_TMP8); E(OP_FMUL, R_T0, R_T0, R_S2); E(OP_FADD, out_r, out_r, R_T0); E(OP_ADDI, R_TMP8, R_TMP8, 1)
    E(OP_ADD, R_S0, R_W0, R_ZERO); E(OP_ADD, R_S1, R_W1, R_ZERO); E(OP_ADD, R_S2, R_W2, R_ZERO)
    E(OP_ADDI, R_TMP6, R_TMP6, 1); E(OP_JMP, "rl"); L("rd"); E(OP_RET, R_LINK_3W)

    return tuple((op, labels[a] if op == OP_JMP else a, labels[b] if op in (OP_BZ, OP_BNZ, OP_CALL) else b, c) for op, a, b, c in code)


def _run_vm(code, mem_init, rand_word, max_ops):
    regs = [0] * N_REGS; mem = list(mem_init); pc = 0; ops = 0; _p = P; _m256 = MASK256
    while True:
        op, a, b, c = code[pc]; ops += 1; pc += 1
        if op == OP_FMUL: regs[a] = (regs[b] * regs[c]) % _p
        elif op == OP_FADD: regs[a] = (regs[b] + regs[c]) % _p
        elif op == OP_FSUB: regs[a] = (regs[b] - regs[c]) % _p
        elif op == OP_LOAD: regs[a] = mem[regs[b]]
        elif op == OP_STORE: mem[regs[a]] = regs[b]
        elif op == OP_ADD: regs[a] = (regs[b] + regs[c]) & _m256
        elif op == OP_SUB: regs[a] = (regs[b] - regs[c]) & _m256
        elif op == OP_ADDI: regs[a] = (regs[b] + c) & _m256
        elif op == OP_SUBI: regs[a] = (regs[b] - c) & _m256
        elif op == OP_MOVI: regs[a] = b
        elif op == OP_AND: regs[a] = regs[b] & regs[c]
        elif op == OP_OR: regs[a] = regs[b] | regs[c]
        elif op == OP_SHLI: regs[a] = (regs[b] << c) & _m256
        elif op == OP_SHRI: regs[a] = regs[b] >> c
        elif op == OP_SHL: regs[a] = (regs[b] << (regs[c] & 255)) & _m256
        elif op == OP_SHR: regs[a] = regs[b] >> (regs[c] & 255)
        elif op == OP_CMPLT: regs[a] = 1 if regs[b] < regs[c] else 0
        elif op == OP_CMPEQ: regs[a] = 1 if regs[b] == regs[c] else 0
        elif op == OP_BZ:
            if regs[a] == 0: pc = b
        elif op == OP_BNZ:
            if regs[a] != 0: pc = b
        elif op == OP_JMP: pc = a
        elif op == OP_CALL: regs[a] = pc; pc = b
        elif op == OP_RET: pc = regs[a]
        elif op == OP_RAND256: regs[a] = rand_word
        elif op == OP_HALT:
            assert ops <= max_ops
            st = regs[a]
            return st, ops, ((mem[WORK_OUT_NK1], mem[WORK_OUT_RHO1], mem[WORK_OUT_NK2], mem[WORK_OUT_RHO2]) if st == 1 else None)


def _ref_search_w10(ctx, base_off, x0, B, delta, n_ckpt, rcap, rs31, rs33, h3_cap, mask_w):
    inv_out = ctx["inv_out"]
    def f(x): return ((_step_fast((x + base_off) % P, ctx) * inv_out) % P) & mask_w
    tag_words = []; ckpts = []; cur_w = 0; cur_sh = 0
    cur = x0; fh3 = h3_cap + 1; hit = None
    ds_map = {pos: idx for idx, pos in enumerate(DS_SET)}
    for q in range(B // DS_V):
        caps = [0, 0, 0]
        for si in range(DS_V):
            cur = f(cur)
            if si in ds_map:
                sl = ds_map[si]; g_id = sl // 3; sg = sl % 3; caps[sg] = cur
                if sg == 2:
                    if (caps[0] & caps[1] & caps[2]) < delta:
                        for s in range(3):
                            if caps[s] < delta:
                                t_cur = q * DS_V + DS_SET[g_id * 3 + s] + 1
                                e_T = q * DS_V + DS_SET[g_id * 3 + 2] + 1
                                tag = caps[s] & MASK51
                                for wi, word in enumerate(tag_words):
                                    n_slots = 5 if wi < cur_w else (cur_sh // 51)
                                    tmp = word
                                    for _ in range(n_slots):
                                        if (tmp & MASK51) == tag:
                                            hit = (wi, t_cur, caps[s], e_T); break
                                        tmp >>= 51
                                    if hit is not None: break
                                if hit is not None: break
                                if cur_w == n_ckpt: return 0, None
                                if cur_sh == 0:
                                    tag_words.append(tag); ckpts.append((caps[s], t_cur))
                                else:
                                    tag_words[cur_w] |= (tag << cur_sh)
                                cur_sh += 51
                                if cur_sh == 255: cur_sh = 0; cur_w += 1
                        if hit is not None: break
                        fh3 -= 1
                        if fh3 == 0: return 0, None
                    else:
                        assert caps[0] >= delta and caps[1] >= delta and caps[2] >= delta
        if hit is not None: break
    if hit is None: return 0, None
    wi, t2, xt2, e_T = hit
    if e_T > B: return 0, None
    rem = min(B - e_T, rcap)
    def unpk(c_p1): return (x0, 0) if c_p1 == 0 else ckpts[c_p1 - 1]
    c1_p1 = wi + 1; p1, t_c1 = unpk(c1_p1)
    rem_s31 = min(rem, rs31); s31_st = rem_s31
    while p1 != xt2:
        if rem_s31 == 0: return 0, None
        rem_s31 -= 1; p1 = f(p1)
    dt_s31 = s31_st - rem_s31; rem -= dt_s31; t1 = t_c1 + dt_s31
    if not (t1 < t2): return 0, None
    L = t2 - t1
    u_hi = c1_p1 if t_c1 < t1 else c1_p1 - 1
    v = len(ckpts)
    while True:
        T_hi = unpk(u_hi)[1] + L
        while unpk(v)[1] > T_hi: v -= 1
        p2, cur_t = unpk(v); tv = cur_t; u_lo = u_hi
        while u_lo > 0 and unpk(u_lo - 1)[1] + L >= tv: u_lo -= 1
        miss = None
        for u in range(u_lo, u_hi + 1):
            xu, tu = unpk(u); tgt = tu + L; dt = tgt - cur_t
            if dt > rem: return 0, None
            rem -= dt
            for _ in range(dt): p2 = f(p2)
            cur_t = tgt
            if p2 != xu: miss = (u, p2)
        if miss is not None: break
        if u_lo == 0: return 0, None
        u_hi = u_lo - 1
    u_star, p2 = miss; p1, _ = unpk(u_star)
    if p1 == p2: return 0, None
    rem = min(rem, rs33) >> 1
    while True:
        if rem == 0: return 0, None
        rem -= 1; pr1, pr2 = p1, p2; p1 = f(p1); p2 = f(p2)
        if p1 == p2: return (0, None) if pr1 == pr2 else (1, ((pr1 + base_off) % P, (pr2 + base_off) % P))


def _run_machine_w10(req, ctx):
    assert req["event"]["kind"] == "digest-xor-mask"
    assert int(req["event"]["mask_hex"], 16) == (0xFF03 << 240) and int(req["event"]["expected_hex"], 16) == 0
    code = _compile_w10()
    n_ckpt, B, delta, rcap, rs31, rs33, h3_cap, mask_w = 8, 62, 512, 48, 32, 40, 12, 0x3FF
    mcap = n_ckpt * CKPT_C
    tw = max(328, 2 * n_ckpt + ((n_ckpt + 7) // 8))
    ledger_max = ((B // DS_V) * (DS_V * 814 + 10) + 4 * rcap + 2 * rs31 + rs33
                  + 11 * (h3_cap + 1) + (mcap + 1) * (25 * n_ckpt + 120)
                  + 2000 + 5 * tw + 2000 + 25000 + (n_ckpt + 2) * 200)
    base_mem = [0] * (MEM_TABLE_BASE + tw)
    for k, v in enumerate(ctx["step_consts"]): base_mem[MEM_STEP_CONST + k] = v
    for r in range(64):
        for l in range(3): base_mem[MEM_ORCHARD_RC + 3 * r + l] = ctx["rc"][r][l]
    for i in range(3):
        for j in range(3): base_mem[MEM_ORCHARD_MDS + 3 * i + j] = ctx["mds"][i][j]
    lits = [
        delta, B, B // DS_V, rcap, rs31, rs33, h3_cap + 1, n_ckpt,
        MASK146, MASK110, MASK51, MASK32, P, MASK255,
        D_INV5, ctx["inv_c"], ctx["p2"][0], ctx["inv_q20"], ctx["ratio_12"], ctx["z0_fix"],
        ctx["m_inv"][0][0], ctx["m_inv"][0][1], ctx["m_inv"][0][2],
        ctx["m_inv"][1][0], ctx["m_inv"][1][1], ctx["m_inv"][1][2],
        CAP_IV, tw, MEM_TABLE_BASE + n_ckpt, MEM_TABLE_BASE + 2 * n_ckpt,
        mask_w, 0, ctx["inv_out"], DS_V,
        DS_SET[0] + 1, DS_SET[1] + 1, DS_SET[2] + 1, DS_SET[3] + 1, DS_SET[4] + 1, DS_SET[5] + 1,
    ]
    for i, v in enumerate(lits): base_mem[MEM_LIT_BASE + i] = v

    out = []
    for item in req["trials"]:
        h = hashlib.shake_256(bytes.fromhex(item["seed"])).digest(64)
        base_off = int.from_bytes(h[:32], "little") % P
        rw = int.from_bytes(h[32:], "little")
        ref_st, ref_t = _ref_search_w10(ctx, base_off, rw & mask_w, B, delta, n_ckpt, rcap, rs31, rs33, h3_cap, mask_w)
        base_mem[MEM_LIT_BASE + LIT_BASE_OFFSET] = base_off
        vm_st, vm_ops, vm_out = _run_vm(code, base_mem, rw, ledger_max)
        assert vm_st == ref_st and vm_ops <= ledger_max
        if vm_st == 1:
            e1 = _recover_phi(ref_t[0], ctx); e2 = _recover_phi(ref_t[1], ctx)
            assert vm_out == (e1[0], e1[1], e2[0], e2[1])
            msg_a = _msg_hex(e1[0], e1[1]); msg_b = _msg_hex(e2[0], e2[1])
        else:
            msg_a = msg_b = None
        out.append({"trial": item["trial"], "message_a_hex": msg_a, "message_b_hex": msg_b,
                    "observations": {"vm_ops": vm_ops, "ledger_max": ledger_max}})
    return out


def main():
    req = json.loads(sys.stdin.read())
    ctx = _derive_ctx()
    eid = req["experiment_id"]
    if eid == "trail-w14-exact-walk":
        trials = _run_trail_w14(req, ctx)
    elif eid == "machine-w10-listing-check":
        trials = _run_machine_w10(req, ctx)
    else:
        raise ValueError(f"unknown experiment_id: {eid}")
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials}, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
