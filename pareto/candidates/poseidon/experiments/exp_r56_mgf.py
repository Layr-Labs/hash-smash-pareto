"""Standalone Q256 Algorithm W1 MGF replay & MC calibration probe (Poseidon r=56).
Pure Python 3.12 stdlib, deterministic from organizer request seeds.
1. Generates one canonical 64-byte 4-bit low-nibble-matching pair per organizer trial (0..255)
 using the pinned P128Pow5T3 constants (birthday search, ~20 evals/trial).
2. On t_idx == 0, replays the complete pure-integer Q256 outward-rounded Algorithm W1
 Case-A MGF bound (6 hardened terms + Abel Case 1 + p32) checking certified mgf_q.
3. On every trial t_idx in 0..255, runs 8 seeded Monte Carlo simulations of Case-A Algorithm W1
 (q=1, 31 nmid L, L~120/th, hi_prev=a_k, 2,048 total trials) at p_dp=0.002 and records finite numeric
 summary observations (zero null values inside observations).
"""
import hashlib
import json
import math
import sys
P = 0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
S31 = (0, 1, 3, 8, 12, 18)
S31_SET = set(S31)
RSTAR = {d: [r for r in S31 if (r + d) % 31 in S31_SET][0] for d in range(1, 31)}
RC = [[int(x, 16) for x in r] for r in json.loads('[["360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303","2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b","150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"],["3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2","73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3","2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"],["270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead","27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274","1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"],["162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea","2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec","44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"],["1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af","1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5","2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"],["2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b","2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721","f69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"],["2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e","115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c","26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"],["17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca","35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5","3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"],["2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d","25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566","392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"],["272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c","2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2","16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"],["1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df","f1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8","2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"],["3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6","3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982","6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"],["68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3","366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df","39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"],["21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe","39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608","1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"],["27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2","1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0","123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"],["1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4","1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622","2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"],["153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd","c45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172","adfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"],["315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63","1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1","3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"],["136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a","16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd","284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"],["c5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86","3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15","3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"],["171f528ccf6584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a","12f4175c4ab45afc196e41859b35ef88812c3286ee7000675a0563b9b8e9f1d5","3a509e155cb7ebfd8f8fdcf800a9ac697e23e1aabe96cfab0e74d4d369118b79"],["10f2a685df4a27c81a89920e2504c3b3984bc8f2e4c1b69e98712c65678cfd30","9e5f49790c8a0e21d8d93d54ab91a0e54573c9333c56321e8a16728cc9d4918","352d69bed80ee3e52bf35705d9f84a3442d17ed6ee0fab7e609a740347cf5fea"],["58ee73ba9f3f293491562faf2b190d3c634debd281b76a63a758af6fa84e0e8","232f99cc911eddd9cd0f1fc55b1a3250092cb92119bc76be621a132510a43904","201beed7b8f3ab8186c22c6c5d4869f0f9efd52ca6bc2961c3b97c1e301bc213"],["1376dce6580030c6a1c9291d58602f5129388842744a1210bf6b3431ba94e9bc","1793199e6fd6ba342b3356c38238f761072ba8b02d92e7226454843c5486d7b3","22de7a7488dcc7359fee9c20c87a67df3c66160dc62aacac06a3f1d3b433311b"],["3514d5e9066bb160df8ff37fe2d8edf8dbe0b77fae77e1d030d6e3fd516b47a8","30cd3006931ad636f919a00dabbf5fa5ff453d6f900f144a19377427137a81c7","253d1a5c5293412741f81a5cf613c8df8f9e4b2cae2ebb515b6a74220692b506"],["35b461c02d79d19a35e9613e7f5fe92851b3a59c990fafc73f666cb86a48e8e","23a9928079d175bd5bc00eedd56b93e092b1283c2d5fccde7cfbf86a3aa04780","13a7785ae134ea92f1594a0763c611abb5e2ea3436eef957f1e4ccd73fa00a82"],["39fce308b7d43c574962ae3c0da17e313889c57863446d88bbf04f5252de4279","1aae18833f8e1d3ac0fdf01662f60d22bef00a08c6ed38d23b57e34489b53fad","1a761ce82400af018b2e80c064fd83ed27c1b3fd8f85d8a855513e033398513f"],["275a03e45adda7c316dd1a87ca22e1ccdcf6af2830a502875244ca749b73e481","2e5a10f08b5ab8bbeb08e47e5feabcf807e561453fc5648b58a253cfb6a95786","1459cb8587208473b84e9c333b2932f1c141a5b6d594bec4e033d82cefe78ce3"],["193ae5921d78b5de7b92ce810e14a40052f9332fbffcfbbd5cec7e7b338fbe1b","3097898a5d0011a489111fb2c4660281374384f4a072820560224be67248e82c","378d97bf8c864ae7571782fd96ce54b41979b2d1c465b4d9549980de862930f5"],["2eb04ea7c01d97ec88136287ce376b08dbc7f5cb4609342137ea32a971d17884","36425347ea03f6412302a1c22e49baec861cbda476804e6cead3726f1af2e7b0","26b72df47408ad42cc996cd85c98a1d83f5b5ca5a19a9701ecd627e59590d09e"],["130180e44e2924db1f05636c610b89aade01212ee4588f8959bece31f0a31e95","219e97737d3979ba73275acaed5f579cdf7793cc89e5b52f9ea8e7bc79263550","3cdb93598a5ca5283461363f81c489a23b0672dd7d42cbb49c12635df251d153"],["e59e6f332d7ed3720724b927a0ca81c4ad0447045a7c5aa2861ce16f219d5a9","1b064342d51a42753d7369467222697a172cc07b9d33fbf943b0a3fcff2036bd","30b82a998cbd8e8a2f363c55b2882e0b78fa9fb9171221b73eb310228a0e5f6c"],["23e4ab37183acba463df7a76e858a4aa8ad71ea715be0573e46f6d4298740107","2795d5c5fa4280225d33094e0beda75bacfe14640de044f2fca995e2b59914a1","3001ca401e89601cd765f26dd03f4c45a6687c3df16c8fe4c26d909dee8b53c0"],["72e45cc676b08ef7bf86e89280827fe84b5bebae4e501de7fea6bdf3471380","13de705484874bb5e2abe4c518ce599eb64829e2d40e41bdd0c54ddeb26b86c0","408a9fcf9d61abf315950f1211defe882bb18e5af1b05bb38915b432a9959a5"],["2780b9e75b55676ebb4e4a1400ccd2c4ae4d23b0b41be9a834070cbee26886a0","3a570d4d7c4e7ac3f80333ec85634ac9dc4d8fbefe24405a9405592098b4056f","c13cca7cb1f9d2cf347c247fcf09294e2cc1507bebdcc6278d2b247899520b4"],["14f59baa03cd0ca4d2614a197c6b794b0b50bb2eb82df74d2e8c88f7707470e0","307defee925dfb436f546e1704c39c60a51d54ede66167f5be52476e0a16f3be","1960cd511a91e0607a07e7674b5a2621661106836adfe5e7380b67d80473dce3"],["2301ef9c63ea84c5ca2ad0fb56672500b8ee335d88284cbe15aaf1f7712589dd","29a5a47da79a488d10f4cd52be97f6bc86182d1b4246b585e68478c4d6027a9","32d7b16a7f11cc962360d17d890e55cbf97fe46b6a9254282cc4f962eaae2260"],["26703e48c03b81ca18e857a98d498cf7a5f2404cd7b35eb0c0cab915d5363d9f","48682a35b3265bc88ac8d25a24603f1f44388bd6b89221ef691123ae112b928","6b1390441fa7030d72cddc6cf06b50791d6e1715164775e3ab7defcb8d803e2"],["31aa0eeb868c626d1689426dce05fcd843b360f6386a86d7bcd795414a6e2e86","239464f75bf7b6af057abad3764c104b90efd8f41b2078b2ed77f5d576b99cc3","a64d4c04fd426bda45e19ed813a54aba5cc47c59654b2a7b2cb487307c1cecf"],["21fbbdbb73670734576a4ad259860fb1777c7a921a062e9d1f7315322f658735","31b86f3cf01705d4d9371ca2eb95acf35b86d29463d31564674324003fc52146","2bfde53354377c9105ef1736d09056f613541d65157ee1ce7045f48aa4eb4f6f"],["1233ca936ec24671d558f36e65f8eca7f4d5239c11d0eafa5a13a58d20011e2f","27d452a43ac7dea2c437846d8e0b2b30878058d0234a576f6e70af0a7a924b3a","2699dba82184e413e816ea8da493e0fa6a30641a1c3d87b2a02576b94392f980"],["36c722f0efcc8803c3988baee42e4b10f18584664f8cab49608c6f7a61b56e55","2b3ff48861e339b08b0f2ec89ccaa3785c38899a7b5a8336e49ac170dbb7fcd","b70d061d58d8a7f60162f4427bc657b6fc3ff4c49eb59ada8c5ae03ad98e405"],["3fc2a13f127f96a4f8753adeb9d7cee2ad3de8be46ed96932e06cc4af33b0a06","c41a6e48dd23a511bd63434ac8c419f00cb3d621e171d80c12080ac117ee15f","2de8072a6bd86884ed4476537169084e72aaad7e4e75339d9685213e9692f5e1"],["3557a8f7b38a17f9d3496a3d9fe05ecb81cf735cc9c39c00ad01184567b027c","b5f59552f498735ee976d34282f1a37060f43363d818e5445bcb5ac00826abc","e2923a5fee7b878fedbb18570dc7300f5d646e57507e5482f2909e17e22b0df"],["1d785005a7a00592c787be97020a7fddcf1cb37c3b032af6f71eed73f15b3326","1ad772c273d9c6df0ba5fedcb8f25bd2a590b88a3b0602940acfbfb223f8f00d","27bd64785fcbd2aa78f3275c278234b810510eb61f0672dc1ce13d60f2f5031"],["20800f441b4a0526ce6f8ffea1031b6de224313469457b8e8337f5e07923a853","3d5ad61d7b65f9386eea2cd49f4312b436cdc8eed662ad37a33d7bed89a4408a","13338bc351fc46dd02c5f91be4dd8e3d1df96cc03ea4b26d3bbbae94cc195284"],["25e52be507c92760b87db1e2af3ea923646c49f9b46cbf19c5271c297852819e","1c492d64c157aaa471096d8b1b983c98a34c83a3485c6b2d5c380ab701b52ea9","c5b801579992718f4e6c5e7a573f592d43487bc288df682a20c0b3da0da4ca3"],["1090b1b4d2bebe7a68695c0cd7cbf43d584e9e62a7f9554e7ea33c93e40833cf","33e38018a801387a68f5ce5cbed19cad1b218e35ecf2328ee383e1ec3baa8d69","1654af18772b2da5eef8d83d0e876bac5f4a02d28729e3aeb76b0b3d787ee953"],["1678be3cc9c6799344742de88c5ab0d5bb0893870367ec6cef7ce6a013265477","3780bd1e01f34c227ff9c6be546e928adaf1818355b13b4faf5d47893348f766","1e83d6315c9f125b0786018e7cb772675d11e69aa6c0b98ca12380320d7cc1de"],["354afd0a2f9d0b26160b41552f2931c8c486894d76e0c33b1799603e855ce731","cd6d29f166eadc2d8affa62905c5a560b00dbe1faced078b997ee06be1bff3","1d6219352768e3aedbe0e3d7cdbc66efc60d01973f18305708d0641917082f2c"],["146336e25db5181de48d2370d7d1a142afe3ca1db8d4f529fa08dd9806387577","5d8e085fd72ee997a21163e2e43df022e54b49c13d907a901d3ce84de0ad4","364e97c7a38932270dd5e61c8a4e86426f8ebc1d2296021a1c36f31341964484"],["1189910671bc16b561c6fff15346878fa97ec80ad307a52d7a00c03d2e0baaa","162a7c80f4d2d12e5229dfaa01231a454c0f7e001df490aa63fd8ac57a95ca8c","2a0d6c09576666bb2604e4afb09f8603caff31b4fda3212432e69efb22f40b96"],["978e5c51e1e5649e16a4d603d5a808ef444d10d63a74e2cc0a0180f8cbfc0d2","1bdcee3aaca9cd25ebe19bbdce25101105087d903bdacfd103f4460ebc351b6e","1862cccb70b5b885e49479140b1944fd0c947321e0075e3ff61964bf3ade7670"],["1f3e91d863c16922bc26cc883a1987e139ee99c1cc6e5ddac3267da6e94adc50","1af47a48a6016a49ef5c08f8478f663afa661465c656ad990f85b4ac2c367406","3c8ee901956e3d3f009d57338c6935051c3698b0a2e3da100eabcd87e7d01b15"],["1660a8cde7fec55368d0b024f591b520e10ce2b7069f4dbd8b94772189673476","f6d991929d5e4e71303936334dd11323963c2c1f5586e2f9d8d0f67fdaa79d5","2b9cea1921cd9f6cc625eaaab52b4dc4e7fda770712f3437a433091e1ce2d3a"],["14a323b99b900331214f7c6784acb565d8caf468976f04723797b2d8376043b3","190476b580cb9277ec01ea79642d5760718b7fbc7788af78347fef2c00f0953a","90a3a9d869d2eefa42463d30b442b6f9660902b60087651ff4e7e6fb268dfd7"],["3877a955863675670dbe8fd2270a6795e365001304f9a11ef983387ea0456203","2d894691240fe9535df39a2cc63ddc0a60118c53a218135239c0af0fe01f4a06","21b9c18292bdbc597ef71780201661895914e855eeb44aa11aca9eaf9bba9850"],["2fe76be7cff723e2505a05f2a6ae834c272e1cc6c36a296833f509a74ad9d39b","187aa448f391e3ca929981d7cfce253bd15bff840ddae8a50df9fa97277fa8b4","b7083ad751707bf007ab3aa3617f422663ccf7b2ffe4b5ef0c66af5ffc73736"],["30ddbb470493f163bc4ca9902c52acb1975b962f6cb8e0b2f9b20f1fbd49791","3130fbaffb5aa82a950b0ab18d3546df8fb8ab9d60ea17b23a1c62ca8fbf2525","337f544707c430f04f74d74bac2ee45715ce2ead2fcd051e43a876180dc382e0"],["349979919015394fac9d91b0930dac757d8e471a9fb95fef26de98a8736d1d11","27cc4efe3fb35dd2305cd7a921ec5f13bf93da6fff31d95ccfcb61831d5c775","37f9f2365954c5b61b71a3698682ad267f1c6b7314764afc3fa2629635d27de"],["1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae","267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29","c91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"],["1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7","29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f","1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"],["2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15","d0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7","13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"],["2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5","20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7","3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]')]
MDS = [[int(x, 16) for x in r] for r in json.loads('[["ab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63","31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e","7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"],["233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c","25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e","22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"],["2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4","1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664","3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]')]
CERT_MGF_Q = int('100192bd45ade173f840ef9ba382cb676bfd3dab0b29e1f2dc3d13cff92dff9ac', 16)
CERT_P_LO_Q = int('4233b293049c77b8aba2f98167ab624118528', 16)
CERT_P_HI_Q = int('4233b293049c77b8aba2f98167ab62456c95c', 16)
CERT_U_Q = int('1fd4744d9058117fc37ff237d645712d5', 16)
CERT_TH_LO_Q = int('cd033143270dd5d8c93280887ad8ee34f07b', 16)
CERT_M_W = 209149811532204530638766894743552
CERT_L_W = 6483644157498340449801773737050112
CERT_R32 = 38
ALPHA = float(CERT_U_Q) / float(CERT_TH_LO_Q)
QS = 256
Q1 = 1 << QS
def q_cd(a, b): return (a + b - 1) // b
def q_mu(a, b): return (a * b + Q1 - 1) >> QS
def q_md(a, b): return (a * b) >> QS
def q_du(a, b): return ((a << QS) + b - 1) // b
def q_pow_dn(x, n):
  r = Q1; b = x
  while n > 0:
    if n & 1: r = q_md(r, b)
    b = q_md(b, b); n >>= 1
  return r
def q_pow_up(x, n):
  r = Q1; b = x
  while n > 0:
    if n & 1: r = q_mu(r, b)
    b = q_mu(b, b); n >>= 1
  return r
def q_exp_up(x):
  k = 0
  while (x >> k) > (Q1 >> 1): k += 1
  xr = q_cd(x, 1 << k)
  s = Q1; t = Q1
  for j in range(1, 28):
    t = q_cd(t * xr, j * Q1); s += t
  s += q_cd(2 * t * xr, 28 * Q1)
  for _ in range(k): s = q_mu(s, s)
  return s
def q_exp_neg_up(x):
  k = 0
  while (x >> k) > (Q1 >> 1): k += 1
  xr = x >> k
  s = Q1; tu = Q1; td = Q1
  for j in range(1, 29):
    tu = q_cd(tu * xr, j * Q1)
    td = (td * xr) // (j * Q1)
    s = s + tu if j % 2 == 0 else s - td
  s = max(0, s)
  for _ in range(k): s = q_mu(s, s)
  return s
def q_bucket_mgf_pk0(M_w, p_lo_q, p_hi_q, w_q, lo_slots, hi_slots, hi_M_extra=0, B_grid=64):
  bg = min(B_grid, M_w)
  q_b = M_w // bg
  om_lo = Q1 - p_lo_q; om_hi = Q1 - p_hi_q
  r_lo_q = Q1 - q_pow_up(om_lo, lo_slots * q_b)
  r_hi_q = Q1 - q_pow_dn(om_hi, hi_slots * q_b)
  bg_hi = bg + (hi_M_extra + q_b - 1) // q_b
  x_dn = q_pow_dn(Q1 - r_hi_q, bg_hi)
  p_k0_lo_q = q_md(x_dn, 2 * Q1 - x_dn)
  x_up = q_pow_up(Q1 - r_lo_q, bg)
  p_k0_hi_q = min(Q1, q_mu(x_up, 2 * Q1 - x_up))
  om_r = Q1 - r_lo_q
  p0_u = q_mu(om_r, om_r); p1_u = q_mu(r_lo_q, om_r); two_p1_u = 2 * p1_u
  def p_no_pair_up(D):
    _qm = Q1 - 1; _qs = QS
    dp = [0] * (D + 1); dp[0] = Q1
    for _ in range(bg):
      ndp = [0] * (D + 1)
      ndp[0] = (dp[0] * p0_u + _qm) >> _qs
      ndp[1] = (dp[0] * two_p1_u + _qm) >> _qs
      for k in range(1, D):
        dk = dp[k]
        if dk:
          nk = k + 1 if k + 1 < D else D
          ndp[nk] += (dk * p0_u + _qm) >> _qs
          ndp[1] += (dk * p1_u + _qm) >> _qs
      dD = dp[D]
      if dD:
        ndp[D] += (dD * p0_u + _qm) >> _qs
        ndp[1] += (dD * two_p1_u + _qm) >> _qs
      dp = ndp
    return min(Q1, sum(dp))
  dx = 31 * q_b; L_w = 31 * M_w
  mgf_q = Q1; eg_q = 0; prev_e = Q1; prev_t = 0
  for D in range(1, bg + 1):
    tD = min(L_w, D * dx)
    cur_e = q_exp_up(w_q * tD)
    p_gt = max(0, (Q1 if D == 1 else p_no_pair_up(D - 1)) - p_k0_lo_q)
    mgf_q += q_mu(max(0, cur_e - prev_e), p_gt)
    eg_q += (tD - prev_t) * p_gt
    prev_e = cur_e; prev_t = tD
  return mgf_q, p_k0_lo_q, p_k0_hi_q, eg_q
def q_p_case1_up(M_w, r_blk, p_lo_q, p_hi_q, B_grid=16):
  if r_blk == 0:
    return Q1
  b_sz = M_w // B_grid
  M_left = M_w - r_blk + 1; M_right = r_blk
  bg_L = (M_left + b_sz - 1) // b_sz; bg_R = M_right // b_sz
  if bg_R == 0:
    return Q1
  r_L_hi = Q1 - q_pow_dn(Q1 - p_hi_q, 6 * b_sz)
  r_R_lo = Q1 - q_pow_up(Q1 - p_lo_q, 5 * b_sz)
  def surv(bg, r_q, max_D, upper):
    om = Q1 - r_q; _qs = QS; _qm = Q1 - 1 if upper else 0
    p0 = (om * om + _qm) >> _qs; p1 = (r_q * om + _qm) >> _qs; tp1 = 2 * p1
    out = [Q1]
    for D in range(1, max_D + 1):
      dp = [0] * (D + 1); dp[0] = Q1
      for _ in range(bg):
        ndp = [0] * (D + 1)
        ndp[0] = (dp[0] * p0 + _qm) >> _qs
        ndp[1] = (dp[0] * tp1 + _qm) >> _qs
        for k in range(1, D):
          dk = dp[k]
          if dk:
            nk = k + 1 if k + 1 < D else D
            ndp[nk] += (dk * p0 + _qm) >> _qs
            ndp[1] += (dk * p1 + _qm) >> _qs
        dD = dp[D]
        if dD:
          ndp[D] += (dD * p0 + _qm) >> _qs
          ndp[1] += (dD * tp1 + _qm) >> _qs
        dp = ndp
      out.append(min(Q1, sum(dp)) if upper else sum(dp))
    return out
  sL_dn = surv(bg_L, r_L_hi, bg_L, False)
  sR_up = surv(bg_R, r_R_lo, bg_R, True)
  x_up_R = q_pow_up(Q1 - r_R_lo, bg_R)
  p_R_k0_up = min(Q1, q_mu(x_up_R, 2 * Q1 - x_up_R))
  a = []; cur_min = Q1
  for D in range(1, bg_L + 1):
    idx = max(0, D - 2)
    cur_min = min(cur_min, sR_up[idx] if idx <= bg_R else p_R_k0_up)
    a.append(cur_min)
  prob = Q1
  for D in range(1, bg_L):
    prob -= q_md(a[D - 1] - a[D], sL_dn[D])
  prob -= q_md(a[bg_L - 1], sL_dn[bg_L])
  return min(Q1, max(0, prob))
def replay_q256_w1(w_q, include_e1=True):
  M_w, L_w = CERT_M_W, CERT_L_W
  p_lo_q, p_hi_q = CERT_P_LO_Q, CERT_P_HI_Q
  M_g_cyc, p_k0_lo, p_k0_hi, eg_cyc_q = q_bucket_mgf_pk0(M_w, p_lo_q, p_hi_q, w_q, 5, 5, 0, 64)
  ewl = q_exp_up(w_q * L_w)
  mean_frac_q = (Q1 >> 2) + q_cd(eg_cyc_q, 2 * L_w) + q_cd(31 * Q1, L_w) + 10 * p_hi_q
  term_ne = max(0, Q1 - p_k0_lo) + q_mu(max(0, ewl - Q1), mean_frac_q)
  half_p = (Q1 >> 1) + 5 * p_hi_q
  m_skip = (Q1 - half_p) + q_mu(half_p, ewl)
  mgf_Iq_c1 = max(Q1, q_du(term_ne, Q1 - q_mu(p_k0_hi, m_skip)))
  M_g_strad, _, _, _ = q_bucket_mgf_pk0(M_w, p_lo_q, p_hi_q, w_q, 5, 6, 1, 64)
  om_m = q_pow_up(Q1 - p_lo_q, M_w)
  eu_lw = q_exp_up(w_q * L_w) if include_e1 else Q1
  step_q = q_mu(q_mu(om_m, eu_lw), M_g_cyc)
  geom_q = q_du(q_mu(om_m, eu_lw), Q1 - step_q)
  step_r = M_w // 32
  eu_31 = q_exp_up(31 * w_q) if include_e1 else Q1
  a_r = q_mu(Q1 - p_lo_q, eu_31)
  def gsum(a, n):
    if a < Q1: return q_du(Q1 - q_pow_dn(a, n), Q1 - a)
    if a > Q1: return q_du(q_pow_up(a, n) - Q1, a - Q1)
    return n * Q1
  sum_r_q0 = 0; sum_r_qge1 = 0
  c1_val = mgf_Iq_c1; c2_val = q_mu(M_g_cyc, M_g_strad)
  for g_idx in range(32):
    r_lo_idx = g_idx * step_r
    r_hi_idx = (g_idx + 1) * step_r - 1
    len_hi = 31 * (r_hi_idx + 1) + 30
    b1_plus = (Q1 - half_p) + q_mu(half_p, q_exp_up(w_q * len_hi))
    sr = q_mu(q_mu(p_lo_q, q_pow_up(a_r, r_lo_idx)), gsum(a_r, step_r))
    p_c1_hi = q_p_case1_up(M_w, r_lo_idx, p_lo_q, p_hi_q, 16)
    sum_r_q0 += q_mu(q_mu(sr, b1_plus), M_g_strad)
    iq_mix = (q_mu(p_c1_hi, c1_val) + q_mu(Q1 - p_c1_hi, c2_val)) if c1_val >= c2_val else c2_val
    sum_r_qge1 += q_mu(q_mu(sr, b1_plus), iq_mix)
  e_c0 = q_exp_up(30 * w_q) if include_e1 else Q1
  p_1_lo = Q1 - q_pow_up(Q1 - p_lo_q, 6)
  p_1_hi = Q1 - q_pow_dn(Q1 - p_hi_q, 6)
  p_12_lo = Q1 - q_pow_up(Q1 - p_lo_q, 12)
  def mts(wq, two):
    pb = p_12_lo if two else p_1_lo
    pr = q_mu(Q1 - pb, q_exp_up(31 * wq))
    return q_mu(q_exp_up(30 * wq), q_du(pb, Q1 - pr))
  if not include_e1:
    m_tail = q_mu((Q1 - half_p) + q_mu(half_p, mts(w_q, True)), mts(w_q, False))
  else:
    m_t1_part = q_mu(Q1 - half_p, mts(2 * w_q, True)) + q_mu(half_p, mts(3 * w_q, True))
    eu31 = q_exp_up(31 * w_q); e2u31 = q_exp_up(62 * w_q)
    q1 = Q1 - p_1_lo; q2 = Q1 - p_1_hi
    d1 = Q1 - q_mu(q_mu(q1, q2), eu31); d2 = Q1 - q_mu(q1, e2u31)
    s_miss = q_du(p_1_lo, d1)
    s_hit = q_du(q_mu(q_mu(q_mu(p_1_hi, p_1_lo), q1), e2u31), q_md(d2, d1))
    m_tail = q_mu(m_t1_part, q_mu(q_exp_up(62 * w_q), s_miss + s_hit))
  return q_mu(q_mu(q_mu(e_c0, M_g_strad), m_tail), sum_r_q0 + q_mu(geom_q, sum_r_qge1))
_GAPS_ALL = tuple((S31[(i + 1) % 6] - S31[i]) % 31 for i in range(6))
_GAPS_BACK = tuple((S31[i] - S31[(i - 1) % 6]) % 31 for i in range(6))
_S31_EX = {r: tuple(x for x in S31 if x != r) for r in S31}
_GAPS_EX = {r: tuple((v[(i + 1) % 5] - v[i]) % 31 for i in range(5)) for r, v in _S31_EX.items()}
_PDP = 0.002
_TH = (6.0 / 31.0) * _PDP
_LOG1MP = math.log(1.0 - _PDP)
_MW_MC = max(64, (int(1.0 / (31.0 * _TH)) // 64) * 64)
_LW_MC = 31 * _MW_MC
_INV_53 = 1.0 / 9007199254740992.0
def mc_batch(seed_hex, n_mc=8):
  s = int.from_bytes(hashlib.sha256(seed_hex.encode()).digest()[:8], "big")
  _m = 0xFFFFFFFFFFFFFFFF; _lg = math.log; _lp = _LOG1MP; _i53 = _INV_53
  def rand_u():
    nonlocal s
    s = (s + 0x9E3779B97F4A7C15) & _m
    z = ((s ^ (s >> 30)) * 0xBF58476D1CE4E5B9) & _m
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & _m
    return (((z ^ (z >> 31)) >> 11) + 0.5) * _i53
  th = _TH; L_w = _LW_MC
  def geom0():
    return int(_lg(1.0 - rand_u()) / _lp)
  def gen_dps(lo, hi, excl_r=None):
    if excl_r is None:
      res_r, gaps, n_r = S31, _GAPS_ALL, 6
    else:
      res_r, gaps, n_r = _S31_EX[excl_r], _GAPS_EX[excl_r], 5
    m = lo % 31; base = lo - m; idx = 0
    while idx < n_r and res_r[idx] < m: idx += 1
    if idx == n_r: base += 31; idx = 0
    cur = base + res_r[idx]; out = []
    while cur < hi:
      sk = geom0(); q, rem = divmod(sk, n_r); cur += q * 31
      for _ in range(rem):
        cur += gaps[idx]; idx = idx + 1 if idx + 1 < n_r else 0
      if cur >= hi: break
      out.append(cur)
      cur += gaps[idx]; idx = idx + 1 if idx + 1 < n_r else 0
    return out
  def prev_dp(hi):
    m = (hi - 1) % 31; base = (hi - 1) - m; idx = 5
    while idx >= 0 and S31[idx] > m: idx -= 1
    if idx < 0: base -= 31; idx = 5
    cur = base + S31[idx]; sk = geom0(); q, rem = divmod(sk, 6); cur -= q * 31
    for _ in range(rem):
      cur -= _GAPS_BACK[idx]; idx = idx - 1 if idx > 0 else 5
    return cur
  t_off = int(45 / th); L_base = int(120 / th)
  xs = []
  for _ in range(n_mc):
    d = 1 + int(rand_u() * 30)
    mu = 100_000_000 + int(rand_u() * 31)
    L = L_base + ((d - L_base) % 31)
    rs = RSTAR[d]; c0 = (rs - (mu % 31)) % 31
    E1 = c0 + 31 * geom0()
    t1 = mu + E1; t2 = t1 + L
    s_ = prev_dp(mu)
    tail_u = gen_dps(mu - t_off, s_) + [s_]
    vstar = prev_dp(s_ + L + 1)
    P1 = gen_dps(mu, t1, excl_r=rs)
    P2 = gen_dps(mu + L, t2, excl_r=(rs + d) % 31)
    P_mid = [vstar] + gen_dps(s_ + L + 1, mu + L)
    tail_v = [v - L for v in gen_dps(max(t1 + 1, s_ + L - t_off), vstar)]
    V_all = sorted(set(tail_v + [v - L for v in P_mid + P2]))
    U_all = tail_u + P1
    W = sorted([(u, 1) for u in U_all] + [(v, 2) for v in V_all])
    cost = 0; lo_idx = None; hi_prev = len(W) - 1; k = 1
    while True:
      w_hi = t1 - (k - 1) * L_w; w_lo = t1 - k * L_w
      if w_lo < W[0][0]: break
      best = None; prev_i = None
      for i in range(len(W)):
        pos = W[i][0]
        if pos < w_lo: continue
        if pos >= w_hi: break
        if prev_i is not None and W[prev_i][1] != W[i][1]:
          g = pos - W[prev_i][0]
          if best is None or g < best[0]: best = (g, prev_i, i)
        prev_i = i
      if best is not None:
        cost += best[0]
        if W[best[2]][0] < mu:
          lo_idx = best[2]; break
        hi_prev = best[1]
      k += 1
    if lo_idx is None: lo_idx = 0
    ne_pos = W[lo_idx][0]
    for i in range(min(hi_prev, len(W) - 1), lo_idx, -1):
      if W[i - 1][1] != W[i][1]:
        cost += W[i][0] - W[i - 1][0]
        if W[i][0] < mu:
          ne_pos = W[i][0]; break
    xs.append((E1 + cost + 2 * (mu - ne_pos)) * th)
  return xs
M00,M01,M02=MDS[0];M10,M11,M12=MDS[1];M20,M21,M22=MDS[2]
def _inv(x): return pow(x%P,P-2,P)
def _mm(A,B): return [[(A[i][0]*B[0][j]+A[i][1]*B[1][j]+A[i][2]*B[2][j])%P for j in range(3)] for i in range(3)]
def _prep_fast():
  rc0=[];cy=[0,0,0]
  for idx in range(4,60):
    r=[(RC[idx][j]+cy[j])%P for j in range(3)];rc0.append(r[0])
    cy=[(M01*r[1]+M02*r[2])%P,(M11*r[1]+M12*r[2])%P,(M21*r[1]+M22*r[2])%P]
  r60=[(RC[60][j]+cy[j])%P for j in range(3)]
  Mc=[list(r) for r in MDS];sp=[None]*56
  for k in range(55,-1,-1):
    b00,b01,b10,b11=Mc[1][1],Mc[1][2],Mc[2][1],Mc[2][2]
    iv=_inv((b00*b11-b01*b10)%P)
    sp[k]=(Mc[0][0],(Mc[0][1]*b11-Mc[0][2]*b10)*iv%P,(-Mc[0][1]*b01+Mc[0][2]*b00)*iv%P,Mc[1][0],Mc[2][0])
    Mc=_mm([[1,0,0],[0,b00,b01],[0,b10,b11]],MDS)
  sc=[1]
  for k in range(56): sc.append(sp[k][0]*pow(sc[-1],5,P)%P)
  spx=[]
  for k in range(56):
    _,w0,w1,v0,v1=sp[k];sk=sc[k];sn=sc[k+1];sk5=pow(sk,5,P)
    spx.append((rc0[k]*_inv(sk)%P,w0*_inv(sn)%P,w1*_inv(sn)%P,v0*sk5%P,v1*sk5%P))
  sx=sc[56];r60[0]=r60[0]*_inv(sx)%P;sx5=pow(sx,5,P)
  return Mc,tuple(spx),tuple(r60),(M00*sx5%P,M10*sx5%P,M20*sx5%P)
_ME,_SPX,_R60,_C60=_prep_fast()
_E00,_E01,_E02=_ME[0];_E10,_E11,_E12=_ME[1];_E20,_E21,_E22=_ME[2]
_F0,_F1,_F2=_C60
def permute_r56(nk,rho):
  _p=P;_pw=pow;a,b,c=nk,rho,1<<65
  for idx in range(4):
    r0,r1,r2=RC[idx];a=_pw((a+r0)%_p,5,_p);b=_pw((b+r1)%_p,5,_p);c=_pw((c+r2)%_p,5,_p)
    if idx<3: a,b,c=(M00*a+M01*b+M02*c)%_p,(M10*a+M11*b+M12*c)%_p,(M20*a+M21*b+M22*c)%_p
    else: a,b,c=(_E00*a+_E01*b+_E02*c)%_p,(_E10*a+_E11*b+_E12*c)%_p,(_E20*a+_E21*b+_E22*c)%_p
  for ck,w0,w1,v0,v1 in _SPX:
    t=_pw((a+ck)%_p,5,_p)
    a,b,c=(t+w0*b+w1*c)%_p,(b+v0*t)%_p,(c+v1*t)%_p
  a=_pw((a+_R60[0])%_p,5,_p);b=_pw((b+_R60[1])%_p,5,_p);c=_pw((c+_R60[2])%_p,5,_p)
  a,b,c=(_F0*a+M01*b+M02*c)%_p,(_F1*a+M11*b+M12*c)%_p,(_F2*a+M21*b+M22*c)%_p
  for idx in range(61,64):
    r0,r1,r2=RC[idx];a=_pw((a+r0)%_p,5,_p);b=_pw((b+r1)%_p,5,_p);c=_pw((c+r2)%_p,5,_p)
    if idx<63: a,b,c=(M00*a+M01*b+M02*c)%_p,(M10*a+M11*b+M12*c)%_p,(M20*a+M21*b+M22*c)%_p
    else: return (M00*a+M01*b+M02*c)%_p
def main():
  req = json.loads(sys.stdin.read())
  out_trials = []
  for row in req["trials"]:
    ti = row["trial"]
    seed_hex = row["seed"]
    h0 = int.from_bytes(hashlib.sha256(seed_hex.encode()).digest(), "big") % P
    seen = {}
    pair = None
    for k in range(512):
      nk = (h0 + k) % P
      rho = (h0 ^ (k * 0x9E3779B97F4A7C15)) % P
      d0 = permute_r56(nk, rho) & 0x0F
      if d0 in seen and seen[d0] != (nk, rho):
        a, b = seen[d0], (nk, rho)
        pair = (
          (a[0].to_bytes(32, "little") + a[1].to_bytes(32, "little")).hex(),
          (b[0].to_bytes(32, "little") + b[1].to_bytes(32, "little")).hex(),
        )
        break
      seen[d0] = (nk, rho)
    if pair is None:
      out_trials.append({"trial": ti, "message_a_hex": None, "message_b_hex": None})
      continue
    xs = mc_batch(seed_hex, 8)
    emp_mgf = sum(math.exp(ALPHA * x) for x in xs) / len(xs)
    obs = {
      "w1_mc_n": len(xs),
      "w1_mean_x1e3": int(round(1000.0 * sum(xs) / len(xs))),
      "w1_max_x1e3": int(round(1000.0 * max(xs))),
      "w1_emp_mgf_m1_x1e9": int(round(1e9 * (emp_mgf - 1.0))),
    }
    if ti == 0:
      mgf_q = replay_q256_w1(CERT_U_Q, include_e1=True)
      if mgf_q != CERT_MGF_Q:
        raise ValueError("Q256 mgf_q mismatch")
      m32_q = replay_q256_w1((CERT_TH_LO_Q * 60) // 100, include_e1=False)
      p32_q = q_mu(m32_q, q_exp_neg_up((60 * CERT_R32 * Q1) // 100))
      k_mgf = math.log(float(mgf_q) / float(Q1)) / ALPHA
      obs["q256_replay_ok"] = 1
      obs["q256_k_mgf_x1e4"] = int(round(10000.0 * k_mgf))
      obs["q256_p32_ok"] = 1 if (float(p32_q) / float(Q1)) < 1e-8 else 0
    out_trials.append({"trial": ti, "message_a_hex": pair[0], "message_b_hex": pair[1], "observations": obs})
  sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":"), sort_keys=True))
if __name__ == "__main__":
  main()
