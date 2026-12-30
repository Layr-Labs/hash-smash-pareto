"""Poseidon r=56 v4 compiled 4-byte VM (809/809 round-trip), 806-op parity, and Method A probe (pure stdlib)."""
import hashlib, json, math, sys
P = 28948022309329048855892746252171976963363056481941560715954676764349967630337
INV5 = pow(5, -1, P - 1)
ROUNDS = 56
S31 = (0, 1, 3, 8, 12, 18)
S31_SET = set(S31)
PINNED_STEP_SHA256 = "57272c6e05a9292a83e23b78dffa59333bc14de95ed844352e70ceb65c9a3dd1"
RC = [[int(x, 16) for x in r] for r in json.loads('[["360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303","2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b","150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"],["3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2","73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3","2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"],["270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead","27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274","1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"],["162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea","2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec","44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"],["1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af","1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5","2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"],["2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b","2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721","f69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"],["2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e","115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c","26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"],["17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca","35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5","3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"],["2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d","25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566","392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"],["272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c","2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2","16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"],["1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df","f1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8","2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"],["3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6","3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982","6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"],["68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3","366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df","39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"],["21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe","39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608","1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"],["27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2","1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0","123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"],["1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4","1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622","2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"],["153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd","c45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172","adfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"],["315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63","1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1","3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"],["136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a","16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd","284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"],["c5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86","3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15","3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"],["171f528ccf6584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a","12f4175c4ab45afc196e41859b35ef88812c3286ee7000675a0563b9b8e9f1d5","3a509e155cb7ebfd8f8fdcf800a9ac697e23e1aabe96cfab0e74d4d369118b79"],["10f2a685df4a27c81a89920e2504c3b3984bc8f2e4c1b69e98712c65678cfd30","9e5f49790c8a0e21d8d93d54ab91a0e54573c9333c56321e8a16728cc9d4918","352d69bed80ee3e52bf35705d9f84a3442d17ed6ee0fab7e609a740347cf5fea"],["58ee73ba9f3f293491562faf2b190d3c634debd281b76a63a758af6fa84e0e8","232f99cc911eddd9cd0f1fc55b1a3250092cb92119bc76be621a132510a43904","201beed7b8f3ab8186c22c6c5d4869f0f9efd52ca6bc2961c3b97c1e301bc213"],["1376dce6580030c6a1c9291d58602f5129388842744a1210bf6b3431ba94e9bc","1793199e6fd6ba342b3356c38238f761072ba8b02d92e7226454843c5486d7b3","22de7a7488dcc7359fee9c20c87a67df3c66160dc62aacac06a3f1d3b433311b"],["3514d5e9066bb160df8ff37fe2d8edf8dbe0b77fae77e1d030d6e3fd516b47a8","30cd3006931ad636f919a00dabbf5fa5ff453d6f900f144a19377427137a81c7","253d1a5c5293412741f81a5cf613c8df8f9e4b2cae2ebb515b6a74220692b506"],["35b461c02d79d19a35e9613e7f5fe92851b3a59c990fafc73f666cb86a48e8e","23a9928079d175bd5bc00eedd56b93e092b1283c2d5fccde7cfbf86a3aa04780","13a7785ae134ea92f1594a0763c611abb5e2ea3436eef957f1e4ccd73fa00a82"],["39fce308b7d43c574962ae3c0da17e313889c57863446d88bbf04f5252de4279","1aae18833f8e1d3ac0fdf01662f60d22bef00a08c6ed38d23b57e34489b53fad","1a761ce82400af018b2e80c064fd83ed27c1b3fd8f85d8a855513e033398513f"],["275a03e45adda7c316dd1a87ca22e1ccdcf6af2830a502875244ca749b73e481","2e5a10f08b5ab8bbeb08e47e5feabcf807e561453fc5648b58a253cfb6a95786","1459cb8587208473b84e9c333b2932f1c141a5b6d594bec4e033d82cefe78ce3"],["193ae5921d78b5de7b92ce810e14a40052f9332fbffcfbbd5cec7e7b338fbe1b","3097898a5d0011a489111fb2c4660281374384f4a072820560224be67248e82c","378d97bf8c864ae7571782fd96ce54b41979b2d1c465b4d9549980de862930f5"],["2eb04ea7c01d97ec88136287ce376b08dbc7f5cb4609342137ea32a971d17884","36425347ea03f6412302a1c22e49baec861cbda476804e6cead3726f1af2e7b0","26b72df47408ad42cc996cd85c98a1d83f5b5ca5a19a9701ecd627e59590d09e"],["130180e44e2924db1f05636c610b89aade01212ee4588f8959bece31f0a31e95","219e97737d3979ba73275acaed5f579cdf7793cc89e5b52f9ea8e7bc79263550","3cdb93598a5ca5283461363f81c489a23b0672dd7d42cbb49c12635df251d153"],["e59e6f332d7ed3720724b927a0ca81c4ad0447045a7c5aa2861ce16f219d5a9","1b064342d51a42753d7369467222697a172cc07b9d33fbf943b0a3fcff2036bd","30b82a998cbd8e8a2f363c55b2882e0b78fa9fb9171221b73eb310228a0e5f6c"],["23e4ab37183acba463df7a76e858a4aa8ad71ea715be0573e46f6d4298740107","2795d5c5fa4280225d33094e0beda75bacfe14640de044f2fca995e2b59914a1","3001ca401e89601cd765f26dd03f4c45a6687c3df16c8fe4c26d909dee8b53c0"],["72e45cc676b08ef7bf86e89280827fe84b5bebae4e501de7fea6bdf3471380","13de705484874bb5e2abe4c518ce599eb64829e2d40e41bdd0c54ddeb26b86c0","408a9fcf9d61abf315950f1211defe882bb18e5af1b05bb38915b432a9959a5"],["2780b9e75b55676ebb4e4a1400ccd2c4ae4d23b0b41be9a834070cbee26886a0","3a570d4d7c4e7ac3f80333ec85634ac9dc4d8fbefe24405a9405592098b4056f","c13cca7cb1f9d2cf347c247fcf09294e2cc1507bebdcc6278d2b247899520b4"],["14f59baa03cd0ca4d2614a197c6b794b0b50bb2eb82df74d2e8c88f7707470e0","307defee925dfb436f546e1704c39c60a51d54ede66167f5be52476e0a16f3be","1960cd511a91e0607a07e7674b5a2621661106836adfe5e7380b67d80473dce3"],["2301ef9c63ea84c5ca2ad0fb56672500b8ee335d88284cbe15aaf1f7712589dd","29a5a47da79a488d10f4cd52be97f6bc86182d1b4246b585e68478c4d6027a9","32d7b16a7f11cc962360d17d890e55cbf97fe46b6a9254282cc4f962eaae2260"],["26703e48c03b81ca18e857a98d498cf7a5f2404cd7b35eb0c0cab915d5363d9f","48682a35b3265bc88ac8d25a24603f1f44388bd6b89221ef691123ae112b928","6b1390441fa7030d72cddc6cf06b50791d6e1715164775e3ab7defcb8d803e2"],["31aa0eeb868c626d1689426dce05fcd843b360f6386a86d7bcd795414a6e2e86","239464f75bf7b6af057abad3764c104b90efd8f41b2078b2ed77f5d576b99cc3","a64d4c04fd426bda45e19ed813a54aba5cc47c59654b2a7b2cb487307c1cecf"],["21fbbdbb73670734576a4ad259860fb1777c7a921a062e9d1f7315322f658735","31b86f3cf01705d4d9371ca2eb95acf35b86d29463d31564674324003fc52146","2bfde53354377c9105ef1736d09056f613541d65157ee1ce7045f48aa4eb4f6f"],["1233ca936ec24671d558f36e65f8eca7f4d5239c11d0eafa5a13a58d20011e2f","27d452a43ac7dea2c437846d8e0b2b30878058d0234a576f6e70af0a7a924b3a","2699dba82184e413e816ea8da493e0fa6a30641a1c3d87b2a02576b94392f980"],["36c722f0efcc8803c3988baee42e4b10f18584664f8cab49608c6f7a61b56e55","2b3ff48861e339b08b0f2ec89ccaa3785c38899a7b5a8336e49ac170dbb7fcd","b70d061d58d8a7f60162f4427bc657b6fc3ff4c49eb59ada8c5ae03ad98e405"],["3fc2a13f127f96a4f8753adeb9d7cee2ad3de8be46ed96932e06cc4af33b0a06","c41a6e48dd23a511bd63434ac8c419f00cb3d621e171d80c12080ac117ee15f","2de8072a6bd86884ed4476537169084e72aaad7e4e75339d9685213e9692f5e1"],["3557a8f7b38a17f9d3496a3d9fe05ecb81cf735cc9c39c00ad01184567b027c","b5f59552f498735ee976d34282f1a37060f43363d818e5445bcb5ac00826abc","e2923a5fee7b878fedbb18570dc7300f5d646e57507e5482f2909e17e22b0df"],["1d785005a7a00592c787be97020a7fddcf1cb37c3b032af6f71eed73f15b3326","1ad772c273d9c6df0ba5fedcb8f25bd2a590b88a3b0602940acfbfb223f8f00d","27bd64785fcbd2aa78f3275c278234b810510eb61f0672dc1ce13d60f2f5031"],["20800f441b4a0526ce6f8ffea1031b6de224313469457b8e8337f5e07923a853","3d5ad61d7b65f9386eea2cd49f4312b436cdc8eed662ad37a33d7bed89a4408a","13338bc351fc46dd02c5f91be4dd8e3d1df96cc03ea4b26d3bbbae94cc195284"],["25e52be507c92760b87db1e2af3ea923646c49f9b46cbf19c5271c297852819e","1c492d64c157aaa471096d8b1b983c98a34c83a3485c6b2d5c380ab701b52ea9","c5b801579992718f4e6c5e7a573f592d43487bc288df682a20c0b3da0da4ca3"],["1090b1b4d2bebe7a68695c0cd7cbf43d584e9e62a7f9554e7ea33c93e40833cf","33e38018a801387a68f5ce5cbed19cad1b218e35ecf2328ee383e1ec3baa8d69","1654af18772b2da5eef8d83d0e876bac5f4a02d28729e3aeb76b0b3d787ee953"],["1678be3cc9c6799344742de88c5ab0d5bb0893870367ec6cef7ce6a013265477","3780bd1e01f34c227ff9c6be546e928adaf1818355b13b4faf5d47893348f766","1e83d6315c9f125b0786018e7cb772675d11e69aa6c0b98ca12380320d7cc1de"],["354afd0a2f9d0b26160b41552f2931c8c486894d76e0c33b1799603e855ce731","cd6d29f166eadc2d8affa62905c5a560b00dbe1faced078b997ee06be1bff3","1d6219352768e3aedbe0e3d7cdbc66efc60d01973f18305708d0641917082f2c"],["146336e25db5181de48d2370d7d1a142afe3ca1db8d4f529fa08dd9806387577","5d8e085fd72ee997a21163e2e43df022e54b49c13d907a901d3ce84de0ad4","364e97c7a38932270dd5e61c8a4e86426f8ebc1d2296021a1c36f31341964484"],["1189910671bc16b561c6fff15346878fa97ec80ad307a52d7a00c03d2e0baaa","162a7c80f4d2d12e5229dfaa01231a454c0f7e001df490aa63fd8ac57a95ca8c","2a0d6c09576666bb2604e4afb09f8603caff31b4fda3212432e69efb22f40b96"],["978e5c51e1e5649e16a4d603d5a808ef444d10d63a74e2cc0a0180f8cbfc0d2","1bdcee3aaca9cd25ebe19bbdce25101105087d903bdacfd103f4460ebc351b6e","1862cccb70b5b885e49479140b1944fd0c947321e0075e3ff61964bf3ade7670"],["1f3e91d863c16922bc26cc883a1987e139ee99c1cc6e5ddac3267da6e94adc50","1af47a48a6016a49ef5c08f8478f663afa661465c656ad990f85b4ac2c367406","3c8ee901956e3d3f009d57338c6935051c3698b0a2e3da100eabcd87e7d01b15"],["1660a8cde7fec55368d0b024f591b520e10ce2b7069f4dbd8b94772189673476","f6d991929d5e4e71303936334dd11323963c2c1f5586e2f9d8d0f67fdaa79d5","2b9cea1921cd9f6cc625eaaab52b4dc4e7fda770712f3437a433091e1ce2d3a"],["14a323b99b900331214f7c6784acb565d8caf468976f04723797b2d8376043b3","190476b580cb9277ec01ea79642d5760718b7fbc7788af78347fef2c00f0953a","90a3a9d869d2eefa42463d30b442b6f9660902b60087651ff4e7e6fb268dfd7"],["3877a955863675670dbe8fd2270a6795e365001304f9a11ef983387ea0456203","2d894691240fe9535df39a2cc63ddc0a60118c53a218135239c0af0fe01f4a06","21b9c18292bdbc597ef71780201661895914e855eeb44aa11aca9eaf9bba9850"],["2fe76be7cff723e2505a05f2a6ae834c272e1cc6c36a296833f509a74ad9d39b","187aa448f391e3ca929981d7cfce253bd15bff840ddae8a50df9fa97277fa8b4","b7083ad751707bf007ab3aa3617f422663ccf7b2ffe4b5ef0c66af5ffc73736"],["30ddbb470493f163bc4ca9902c52acb1975b962f6cb8e0b2f9b20f1fbd49791","3130fbaffb5aa82a950b0ab18d3546df8fb8ab9d60ea17b23a1c62ca8fbf2525","337f544707c430f04f74d74bac2ee45715ce2ead2fcd051e43a876180dc382e0"],["349979919015394fac9d91b0930dac757d8e471a9fb95fef26de98a8736d1d11","27cc4efe3fb35dd2305cd7a921ec5f13bf93da6fff31d95ccfcb61831d5c775","37f9f2365954c5b61b71a3698682ad267f1c6b7314764afc3fa2629635d27de"],["1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae","267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29","c91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"],["1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7","29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f","1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"],["2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15","d0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7","13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"],["2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5","20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7","3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]')]
MDS = [[int(x, 16) for x in r] for r in json.loads('[["ab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63","31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e","7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"],["233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c","25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e","22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"],["2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4","1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664","3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]')]
def inv(x): return pow(x % P, P - 2, P)
def fr(x): return pow(x % P, INV5, P)
def mv(M, v): return [sum(M[i][j] * v[j] for j in range(3)) % P for i in range(3)]
def mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(3)) % P for j in range(3)] for i in range(3)]
def i2(B):
  iv = inv((B[0][0] * B[1][1] - B[0][1] * B[1][0]) % P)
  return [[B[1][1] * iv % P, (-B[0][1]) * iv % P], [(-B[1][0]) * iv % P, B[0][0] * iv % P]]
def nth_root(a, n):
  x, q, g = a, (P - 1) >> 32, 5
  while pow(g, (P - 1) // 2, P) == 1: g += 1
  zb = pow(g, q, P)
  while n % 2 == 0:
    c, m, t_, r = zb, 32, pow(x, q, P), pow(x, (q + 1) // 2, P)
    while t_ != 1:
      tmp, i = t_, 0
      while tmp != 1: tmp = (tmp * tmp) % P; i += 1
      b = pow(c, 1 << (m - i - 1), P)
      m, c, t_, r = i, (b * b) % P, (t_ * b * b) % P, (r * b) % P
    x = r; n //= 2
  e3 = pow(3, -1, (P - 1) // 3)
  while n % 3 == 0: x = pow(x, e3, P); n //= 3
  return x
def ref_digest(nk, rho):
  st = [nk, rho, 1 << 65]
  for idx in range(64):
    st = [(st[j] + RC[idx][j]) % P for j in range(3)]
    for col in (range(3) if idx < 4 or idx >= 60 else range(1)): st[col] = pow(st[col], 5, P)
    st = mv(MDS, st)
  return st[0]
def derive():
  ed = (pow(5, 62, P - 1) - pow(5, 6, P - 1)) % (P - 1)
  g = math.gcd(ed, P - 1)
  c0, c1 = RC[0], RC[1]
  C0 = pow((1 << 65) + c0[2], 5, P)
  A0 = [MDS[j][0] for j in range(3)]; B0 = [MDS[j][1] for j in range(3)]
  K0 = [(MDS[j][2] * C0 + c1[j]) % P for j in range(3)]
  id_ = inv((A0[1] * B0[2] - A0[2] * B0[1]) % P)
  U0 = ((-K0[1]) * B0[2] - (-K0[2]) * B0[1]) * id_ % P
  V0 = (A0[1] * (-K0[2]) - A0[2] * (-K0[1])) * id_ % P
  du, dv = B0[0] % P, (-A0[0]) % P
  cv = (A0[0] * U0 + B0[0] * V0 + K0[0]) % P
  d1 = (A0[1] * du + B0[1] * dv) % P; d2 = (A0[2] * du + B0[2] * dv) % P
  st_c = mv(MDS, [pow(cv, 5, P), 0, 0]); st_w = mv(MDS, [0, pow(d1, 5, P), pow(d2, 5, P)])
  rc_p0, cy = [], [0, 0, 0]
  for idx in range(4, 60):
    rc = [(RC[idx][j] + cy[j]) % P for j in range(3)]; rc_p0.append(rc[0]); cy = mv(MDS, [0, rc[1], rc[2]])
  rc60 = [(RC[60][j] + cy[j]) % P for j in range(3)]
  Mc, sp = [list(r) for r in MDS], [None] * ROUNDS
  for k in range(ROUNDS - 1, -1, -1):
    B = [[Mc[1][1], Mc[1][2]], [Mc[2][1], Mc[2][2]]]; Bi = i2(B)
    sp[k] = (Mc[0][0], (Mc[0][1]*Bi[0][0]+Mc[0][2]*Bi[1][0])%P, (Mc[0][1]*Bi[0][1]+Mc[0][2]*Bi[1][1])%P, Mc[1][0], Mc[2][0])
    Mc = mm([[1,0,0],[0,B[0][0],B[0][1]],[0,B[1][0],B[1][1]]], MDS)
  Me = Mc; cc = (0, 0, 2)
  M21 = [[MDS[i][j]*pow(st_w[j],5,P)%P for j in range(3)] for i in range(3)]
  d2_ = [M21[i][cc[i]] for i in range(3)]
  Me1 = [[Me[i][j]*pow(d2_[j],5,P)%P for j in range(3)] for i in range(3)]
  d3_ = [Me1[i][cc[i]] for i in range(3)]; s0 = [d3_[0]]
  for k in range(ROUNDS): s0.append(sp[k][0]*pow(s0[-1],5,P)%P)
  se = [s0[ROUNDS], d3_[1], d3_[2]]
  Mcc = [[MDS[i][j]*pow(se[j],5,P)%P for j in range(3)] for i in range(3)]
  for _ in (60, 61, 62):
    dc = [Mcc[i][cc[i]] for i in range(3)]
    Mcc = [[MDS[i][j]*pow(dc[j],5,P)%P for j in range(3)] for i in range(3)]
  r1 = Mcc[0][2]*inv(Mcc[0][0])%P
  c_opt = nth_root(pow(r1, pow(ed//g,-1,(P-1)//g), P), g)
  stw = [x*c_opt%P for x in st_w]
  r2c = [(st_c[j]+RC[2][j])*inv(stw[j])%P for j in range(3)]
  shift = r2c[0]; r2o1, r2o2 = (r2c[1]-shift)%P, (r2c[2]-shift)%P
  def pull(M, rcn, Mn):
    d = [M[i][cc[i]] for i in range(3)]
    return ([[M[i][j]*inv(d[i])%P for j in range(3)] for i in range(3)],
            [rcn[i]*inv(d[i])%P for i in range(3)],
            [[Mn[r][j]*pow(d[j],5,P)%P for j in range(3)] for r in range(3)], d)
  M2s = [[MDS[i][j]*pow(stw[j],5,P)%P for j in range(3)] for i in range(3)]
  M2p, rc3p, Mes, _ = pull(M2s, RC[3], Me)
  Mep, _, _, d3 = pull(Mes, [0,0,0], MDS)
  sl = [d3[0]]
  for k in range(ROUNDS): sl.append(sp[k][0]*pow(sl[-1],5,P)%P)
  s1, s2 = d3[1], d3[2]; sps = []
  for k in range(ROUNDS):
    _, w0, w1, v0, v1 = sp[k]; sk, sn = sl[k], sl[k+1]; sk5 = pow(sk,5,P)
    sps.append((rc_p0[k]*inv(sk)%P, w0*s1*inv(sn)%P, w1*s2*inv(sn)%P, v0*sk5*inv(s1)%P, v1*sk5*inv(s2)%P))
  se = [sl[ROUNDS], s1, s2]
  r60s = [rc60[j]*inv(se[j])%P for j in range(3)]
  M60s = [[MDS[i][j]*pow(se[j],5,P)%P for j in range(3)] for i in range(3)]
  M60p, r61p, M61s, _ = pull(M60s, RC[61], MDS)
  M61p, r62p, M62s, _ = pull(M61s, RC[62], MDS)
  M62p, r63p, M63s, _ = pull(M62s, RC[63], MDS)
  OUT = M63s[0][0]; o1 = M63s[0][1]*inv(OUT)%P
  assert M63s[0][2]*inv(OUT)%P == 1
  cs, cm = [], {}
  def addc(v):
    v %= P
    if v not in cm: cm[v] = len(cs); cs.append(v)
  addc(r2o1); addc(r2o2)
  for Mt in (M2p, Mep):
    for i in range(3):
      for j in range(3):
        if j != cc[i]: addc(Mt[i][j])
  for v in rc3p: addc(v)
  for t_ in sps:
    for v in t_: addc(v)
  for rk, Mk in ((r60s,M60p),(r61p,M61p),(r62p,M62p)):
    for v in rk: addc(v)
    for i in range(3):
      for j in range(3):
        if j != cc[i]: addc(Mk[i][j])
  for v in r63p: addc(v)
  addc(o1)
  assert hashlib.sha256(json.dumps([hex(x) for x in cs], separators=(",",":")).encode()).hexdigest() == PINNED_STEP_SHA256
  ft = tuple((rk[0],rk[1],rk[2],Mk[0][1],Mk[0][2],Mk[1][1],Mk[1][2],Mk[2][0],Mk[2][1]) for rk,Mk in ((r60s,M60p),(r61p,M61p),(r62p,M62p)))
  spt = tuple(sps)
  def ev_fast(Wp):
    _p=P; _pw=pow
    t0=_pw(Wp,5,_p); t1=_pw((Wp+r2o1)%_p,5,_p); t2=_pw((Wp+r2o2)%_p,5,_p)
    y0=(t0+M2p[0][1]*t1+M2p[0][2]*t2)%_p; y1=(t0+M2p[1][1]*t1+M2p[1][2]*t2)%_p; y2=(t2+M2p[2][0]*t0+M2p[2][1]*t1)%_p
    t0=_pw((y0+rc3p[0])%_p,5,_p); t1=_pw((y1+rc3p[1])%_p,5,_p); t2=_pw((y2+rc3p[2])%_p,5,_p)
    y0=(t0+Mep[0][1]*t1+Mep[0][2]*t2)%_p; y1=(t0+Mep[1][1]*t1+Mep[1][2]*t2)%_p; y2=(t2+Mep[2][0]*t0+Mep[2][1]*t1)%_p
    for ck,w0,w1,v0,v1 in spt:
      tt=_pw((y0+ck)%_p,5,_p); y0,y1,y2=(tt+w0*y1+w1*y2)%_p,(y1+v0*tt)%_p,(y2+v1*tt)%_p
    for a0,a1,a2,m01,m02,m11,m12,m20,m21 in ft:
      t0=_pw((y0+a0)%_p,5,_p); t1=_pw((y1+a1)%_p,5,_p); t2=_pw((y2+a2)%_p,5,_p)
      y0,y1,y2=(t0+m01*t1+m02*t2)%_p,(t0+m11*t1+m12*t2)%_p,(t2+m20*t0+m21*t1)%_p
    t0=_pw((y0+r63p[0])%_p,5,_p); t1=_pw((y1+r63p[1])%_p,5,_p); t2=_pw((y2+r63p[2])%_p,5,_p)
    return (t0+t2+o1*t1)%_p
  def w2m(Wp):
    tau = fr((c_opt*((Wp-shift)%P))%P)
    return (fr(U0+du*tau)-c0[0])%P, (fr(V0+dv*tau)-c0[1])%P
  return dict(cs=cs,cm=cm,cc=cc,r2o1=r2o1,r2o2=r2o2,M2p=M2p,rc3p=rc3p,Mep=Mep,sps=sps,
              ft=((r60s,M60p),(r61p,M61p),(r62p,M62p)),r63p=r63p,o1=o1,OUT=OUT,c_opt=c_opt,
              shift=shift,U0=U0,V0=V0,du=du,dv=dv,rc0=c0,ev_fast=ev_fast,w2m=w2m)
OPS = ("HALT","ABORT","FMUL_R","FMUL_C","FADD_R","FADD_C","FSUB_R","AND_R","AND_C","OR_R",
       "SHL_I","SHR_I","SHL_R","SHR_R","ADD_R","ADDI","SUB_R","SUBI","MOV","LD_R","LD_RR",
       "LD_C","ST_R","CMPLT","CMPEQ","JZ","JNZ","JMP","CALL","RET")
OI = {n:i for i,n in enumerate(OPS)}
FB = {"FMUL_C","FADD_C","AND_C","LD_C"}
FC = {"HALT","ABORT","SHL_I","SHR_I","ADDI","SUBI","JZ","JNZ","JMP","CALL","RET"}
FS = {"JZ","JNZ","JMP","CALL","ADDI","SUBI"}
def enc(op,rd=0,rs1=0,rs2=0,im=0):
  oid=OI[op]
  if op in FB: return (oid<<27)|(rd<<22)|(rs1<<17)|(im<<7)
  if op in FC: return (oid<<27)|(rd<<22)|(rs1<<17)|((im&0x1FFFF) if op in FS else im)
  return (oid<<27)|(rd<<22)|(rs1<<17)|(rs2<<12)|im
def dec(w):
  op=OPS[(w>>27)&31]; rd=(w>>22)&31; rs1=(w>>17)&31
  if op in FB: return op,rd,rs1,0,(w>>7)&1023
  if op in FC:
    u=w&0x1FFFF
    if op in FS and (u&0x10000): u-=0x20000
    return op,rd,rs1,0,u
  return op,rd,rs1,(w>>12)&31,w&4095
class Asm:
  def __init__(self): self.ins=[]; self.lbl={}
  def L(self,n): self.lbl[n]=len(self.ins)
  def E(self,op,rd=0,rs1=0,rs2=0,im=0): self.ins.append((op,rd,rs1,rs2,im))
  def asm(self):
    return [enc(op,rd,rs1,rs2,self.lbl[im]-pc if isinstance(im,str) else im) for pc,(op,rd,rs1,rs2,im) in enumerate(self.ins)]
def emit806(a,S,src,dst,t0=2,t1=3,t2=4,s=5,y0=6,y1=7,y2=8):
  cm=S["cm"]; cc=S["cc"]
  def p5(r): a.E("FMUL_R",s,r,r); a.E("FMUL_R",s,s,s); a.E("FMUL_R",r,s,r)
  def mr(d,row,ci,ts):
    os_=[j for j in range(3) if j!=ci]
    a.E("FMUL_C",s,ts[os_[0]],0,cm[row[os_[0]]]); a.E("FADD_R",d,ts[ci],s)
    a.E("FMUL_C",s,ts[os_[1]],0,cm[row[os_[1]]]); a.E("FADD_R",d,d,s)
  a.E("FADD_C",t1,src,0,cm[S["r2o1"]]); a.E("FADD_C",t2,src,0,cm[S["r2o2"]])
  a.E("FMUL_R",s,src,src); a.E("FMUL_R",s,s,s); a.E("FMUL_R",t0,s,src)
  p5(t1); p5(t2); ts=(t0,t1,t2)
  mr(y0,S["M2p"][0],cc[0],ts); mr(y1,S["M2p"][1],cc[1],ts); mr(y2,S["M2p"][2],cc[2],ts)
  for i,yr in enumerate((y0,y1,y2)): a.E("FADD_C",ts[i],yr,0,cm[S["rc3p"][i]]); p5(ts[i])
  mr(y0,S["Mep"][0],cc[0],ts); mr(y1,S["Mep"][1],cc[1],ts); mr(y2,S["Mep"][2],cc[2],ts)
  for ck,w0,w1,v0,v1 in S["sps"]:
    a.E("FADD_C",t0,y0,0,cm[ck]); p5(t0)
    a.E("FMUL_C",t1,y1,0,cm[w0]); a.E("FADD_R",y0,t0,t1)
    a.E("FMUL_C",t2,y2,0,cm[w1]); a.E("FADD_R",y0,y0,t2)
    a.E("FMUL_C",t1,t0,0,cm[v0]); a.E("FADD_R",y1,y1,t1)
    a.E("FMUL_C",t2,t0,0,cm[v1]); a.E("FADD_R",y2,y2,t2)
  for rk,Mk in S["ft"]:
    for i,yr in enumerate((y0,y1,y2)): a.E("FADD_C",ts[i],yr,0,cm[rk[i]]); p5(ts[i])
    mr(y0,Mk[0],cc[0],ts); mr(y1,Mk[1],cc[1],ts); mr(y2,Mk[2],cc[2],ts)
  for i,yr in enumerate((y0,y1,y2)): a.E("FADD_C",ts[i],yr,0,cm[S["r63p"][i]]); p5(ts[i])
  a.E("FADD_R",t0,t0,t2); a.E("FMUL_C",s,t1,0,cm[S["o1"]]); a.E("FADD_R",dst,t0,s)
def run_vm(words, rom, x0, mem_w=32, start_pc=0):
  d=[dec(w) for w in words]; R=[0]*32; R[0]=x0; M=[0]*mem_w; st=[]; pc=start_pc; ops=0; m256=(1<<256)-1
  while ops<200000:
    op,rd,rs1,rs2,im=d[pc]; ops+=1
    if op=="FMUL_R": R[rd]=(R[rs1]*R[rs2])%P; pc+=1
    elif op=="FMUL_C": R[rd]=(R[rs1]*rom[im])%P; pc+=1
    elif op=="FADD_R": R[rd]=(R[rs1]+R[rs2])%P; pc+=1
    elif op=="FADD_C": R[rd]=(R[rs1]+rom[im])%P; pc+=1
    elif op=="FSUB_R": R[rd]=(R[rs1]-R[rs2])%P; pc+=1
    elif op=="AND_R": R[rd]=R[rs1]&R[rs2]; pc+=1
    elif op=="AND_C": R[rd]=R[rs1]&rom[im]; pc+=1
    elif op=="OR_R": R[rd]=R[rs1]|R[rs2]; pc+=1
    elif op=="SHL_I": R[rd]=(R[rs1]<<im)&m256; pc+=1
    elif op=="SHR_I": R[rd]=R[rs1]>>im; pc+=1
    elif op=="SHL_R": R[rd]=(R[rs1]<<(R[rs2]&255))&m256; pc+=1
    elif op=="SHR_R": R[rd]=R[rs1]>>(R[rs2]&255); pc+=1
    elif op=="ADD_R": R[rd]=(R[rs1]+R[rs2])&m256; pc+=1
    elif op=="ADDI": R[rd]=(R[rs1]+im)&m256; pc+=1
    elif op=="SUB_R": R[rd]=(R[rs1]-R[rs2])&m256; pc+=1
    elif op=="SUBI": R[rd]=(R[rs1]-im)&m256; pc+=1
    elif op=="MOV": R[rd]=R[rs1]; pc+=1
    elif op=="LD_R": R[rd]=M[R[rs1]]; pc+=1
    elif op=="LD_RR": R[rd]=rom[R[rs1]]; pc+=1
    elif op=="LD_C": R[rd]=rom[im]; pc+=1
    elif op=="ST_R": M[R[rs1]]=R[rs2]; pc+=1
    elif op=="CMPLT": R[rd]=1 if R[rs1]<R[rs2] else 0; pc+=1
    elif op=="CMPEQ": R[rd]=1 if R[rs1]==R[rs2] else 0; pc+=1
    elif op=="JZ": pc=pc+im if R[rs1]==0 else pc+1
    elif op=="JNZ": pc=pc+im if R[rs1]!=0 else pc+1
    elif op=="JMP": pc=pc+im
    elif op=="CALL": st.append(pc+1); pc=pc+im
    elif op=="RET": pc=st.pop()
    elif op=="HALT": return "HALT",R,ops,M
    else: return "ABORT",R,ops,M
  return "TIMEOUT",R,ops,M
def verify_method_a_mode(mode, seed_hex):
  h=hashlib.sha256(seed_hex.encode()).digest()
  mu=40+(h[0]%60)
  if mode==0: L=180+(h[1]%40); L+=1 if L%31==0 else 0; pnum=15
  elif mode==1: L=23+(h[1]%5); L+=1 if L%31==0 else 0; pnum=25
  elif mode==2: L=31*(3+(h[1]%3)); pnum=22
  else: L=35+(h[1]%15); L+=1 if L%31==0 else 0; pnum=20
  def f(n): return n+1 if n<mu+L-1 else mu
  sb=int.from_bytes(h[:8],"big"); thr=int(256*pnum/100)
  def isdp(n,salt):
    z=(sb+n*0x9E3779B97F4A7C15+salt*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
    z=((z^(z>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
    z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
    return ((z^(z>>31))&255)<thr
  for salt in range(64):
    tab={}; ent=[]; cur=0; t1=t2=None
    for t in range(4000):
      if (t%31) in S31_SET and isdp(cur,salt):
        if cur in tab: t1=tab[cur]; t2=t; break
        tab[cur]=t; ent.append((t,cur))
      cur=f(cur)
    if t2 is None or t1<mu or not any(pos<mu for pos,_ in ent): continue
    Lr=t2-t1; q=Lr//L
    if mode==0 and (q!=1 or Lr%31==0): continue
    if mode==1 and q<2: continue
    if mode==2 and Lr%31!=0: continue
    if mode==3 and (q!=1 or Lr%31==0): continue
    # Exact Method A batch+j_u in-passing scan matching VM method_a_entry!
    it1=[i for i,(pos,_) in enumerate(ent) if pos==t1][0]
    iu=it1-1; iv=len(ent)-1; ne_pair=None
    while iu>=0:
      th_=ent[iu][0]+Lr
      while ent[iv][0]>th_: iv-=1
      vs,xv=ent[iv]; s_cur=vs; x_cur=xv
      ju=iu
      while ju>0 and ent[ju-1][0]+Lr>=vs: ju-=1
      bl=ju
      while ju<=iu:
        tgt=ent[ju][0]+Lr
        while s_cur<tgt: x_cur=f(x_cur); s_cur+=1
        if x_cur!=ent[ju][1]: ne_pair=(ent[ju][1],x_cur)
        ju+=1
      if ne_pair is not None: break
      iu=bl-1
    xa,xb=ne_pair
    while xa!=xb: xa=f(xa); xb=f(xb)
    if xa!=mu: raise ValueError("mu mismatch")
    return 1
  raise ValueError("no salt")
def main():
  req=json.loads(sys.stdin.read())
  S=derive(); ev=S["ev_fast"]; OUT=S["OUT"]; w2m=S["w2m"]
  a=Asm(); a.L("s0"); emit806(a,S,0,0); a.E("RET"); a.L("call"); a.E("CALL",0,0,0,"s0"); a.E("HALT")
  ws=a.asm(); assert len(ws)==809 and sum(1 for x in a.ins[:806] if x[0].startswith("FMUL"))==477 and sum(1 for x in a.ins[:806] if x[0].startswith("FADD"))==329
  for _pc,(_orig,_w) in enumerate(zip(a.ins,ws)):
    _op,_rd,_rs1,_rs2,_im=_orig; assert dec(_w)==(_op,_rd,_rs1,_rs2,a.lbl[_im]-_pc if isinstance(_im,str) else _im)
  rom=S["cs"]+[0]*255
  out=[]
  for row in req["trials"]:
    ti=row["trial"]; seed=row["seed"]
    Wp=int.from_bytes(hashlib.sha256(seed.encode()).digest(),"big")%P
    seen={}; pair=None
    for _ in range(512):
      b0=((ev(Wp)*OUT)%P)&15
      if b0 in seen and seen[b0]!=Wp:
        nka,rhoa=w2m(seen[b0]); nkb,rhob=w2m(Wp)
        if (nka,rhoa)!=(nkb,rhob):
          if ti==0:
            st,R,ops,_=run_vm(ws,rom,seen[b0],8,807)
            assert st=="HALT" and ops==809 and (R[0]*OUT)%P==ref_digest(nka,rhoa)
            assert ref_digest(nka,rhoa)==((ev(seen[b0])*OUT)%P) and ref_digest(nkb,rhob)==((ev(Wp)*OUT)%P)
          pair=((nka.to_bytes(32,"little")+rhoa.to_bytes(32,"little")).hex(),(nkb.to_bytes(32,"little")+rhob.to_bytes(32,"little")).hex())
          break
      seen[b0]=Wp; Wp=ev(Wp)
    if pair is None: out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None}); continue
    obs={}
    if ti==0:
      obs={"vm_stsub0_ops":807,"vm_rt_words":809,"step_fmul":477,"step_fadd":329,"step_consts":len(S["cs"]),"ref_parity_ok":1}
    elif ti<32:
      m=ti%4; ok=verify_method_a_mode(m,seed)
      obs={"ma_mode":m,"ma_mu_ok":ok}
    row_out={"trial":ti,"message_a_hex":pair[0],"message_b_hex":pair[1]}
    if obs: row_out["observations"]=obs
    out.append(row_out)
  sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"),sort_keys=True))
if __name__=="__main__": main()
