#!/usr/bin/env python3
"""Orchard Poseidon r=56 replay-bound experiments (trail-w10-exact-walk & machine-w8-listing-check)."""
import hashlib,json,math,sys
ROUNDS=56
RC_JSON='[["360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303","2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b","150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"],["3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2","73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3","2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"],["270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead","27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274","1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"],["162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea","2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec","44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"],["1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af","1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5","2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"],["2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b","2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721","f69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"],["2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e","115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c","26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"],["17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca","35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5","3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"],["2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d","25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566","392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"],["272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c","2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2","16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"],["1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df","f1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8","2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"],["3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6","3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982","6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"],["68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3","366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df","39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"],["21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe","39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608","1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"],["27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2","1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0","123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"],["1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4","1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622","2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"],["153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd","c45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172","adfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"],["315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63","1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1","3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"],["136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a","16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd","284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"],["c5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86","3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15","3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"],["171f528ccf6584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a","12f4175c4ab45afc196e41859b35ef88812c3286ee7000675a0563b9b8e9f1d5","3a509e155cb7ebfd8f8fdcf800a9ac697e23e1aabe96cfab0e74d4d369118b79"],["10f2a685df4a27c81a89920e2504c3b3984bc8f2e4c1b69e98712c65678cfd30","9e5f49790c8a0e21d8d93d54ab91a0e54573c9333c56321e8a16728cc9d4918","352d69bed80ee3e52bf35705d9f84a3442d17ed6ee0fab7e609a740347cf5fea"],["58ee73ba9f3f293491562faf2b190d3c634debd281b76a63a758af6fa84e0e8","232f99cc911eddd9cd0f1fc55b1a3250092cb92119bc76be621a132510a43904","201beed7b8f3ab8186c22c6c5d4869f0f9efd52ca6bc2961c3b97c1e301bc213"],["1376dce6580030c6a1c9291d58602f5129388842744a1210bf6b3431ba94e9bc","1793199e6fd6ba342b3356c38238f761072ba8b02d92e7226454843c5486d7b3","22de7a7488dcc7359fee9c20c87a67df3c66160dc62aacac06a3f1d3b433311b"],["3514d5e9066bb160df8ff37fe2d8edf8dbe0b77fae77e1d030d6e3fd516b47a8","30cd3006931ad636f919a00dabbf5fa5ff453d6f900f144a19377427137a81c7","253d1a5c5293412741f81a5cf613c8df8f9e4b2cae2ebb515b6a74220692b506"],["35b461c02d79d19a35e9613e7f5fe92851b3a59c990fafc73f666cb86a48e8e","23a9928079d175bd5bc00eedd56b93e092b1283c2d5fccde7cfbf86a3aa04780","13a7785ae134ea92f1594a0763c611abb5e2ea3436eef957f1e4ccd73fa00a82"],["39fce308b7d43c574962ae3c0da17e313889c57863446d88bbf04f5252de4279","1aae18833f8e1d3ac0fdf01662f60d22bef00a08c6ed38d23b57e34489b53fad","1a761ce82400af018b2e80c064fd83ed27c1b3fd8f85d8a855513e033398513f"],["275a03e45adda7c316dd1a87ca22e1ccdcf6af2830a502875244ca749b73e481","2e5a10f08b5ab8bbeb08e47e5feabcf807e561453fc5648b58a253cfb6a95786","1459cb8587208473b84e9c333b2932f1c141a5b6d594bec4e033d82cefe78ce3"],["193ae5921d78b5de7b92ce810e14a40052f9332fbffcfbbd5cec7e7b338fbe1b","3097898a5d0011a489111fb2c4660281374384f4a072820560224be67248e82c","378d97bf8c864ae7571782fd96ce54b41979b2d1c465b4d9549980de862930f5"],["2eb04ea7c01d97ec88136287ce376b08dbc7f5cb4609342137ea32a971d17884","36425347ea03f6412302a1c22e49baec861cbda476804e6cead3726f1af2e7b0","26b72df47408ad42cc996cd85c98a1d83f5b5ca5a19a9701ecd627e59590d09e"],["130180e44e2924db1f05636c610b89aade01212ee4588f8959bece31f0a31e95","219e97737d3979ba73275acaed5f579cdf7793cc89e5b52f9ea8e7bc79263550","3cdb93598a5ca5283461363f81c489a23b0672dd7d42cbb49c12635df251d153"],["e59e6f332d7ed3720724b927a0ca81c4ad0447045a7c5aa2861ce16f219d5a9","1b064342d51a42753d7369467222697a172cc07b9d33fbf943b0a3fcff2036bd","30b82a998cbd8e8a2f363c55b2882e0b78fa9fb9171221b73eb310228a0e5f6c"],["23e4ab37183acba463df7a76e858a4aa8ad71ea715be0573e46f6d4298740107","2795d5c5fa4280225d33094e0beda75bacfe14640de044f2fca995e2b59914a1","3001ca401e89601cd765f26dd03f4c45a6687c3df16c8fe4c26d909dee8b53c0"],["72e45cc676b08ef7bf86e89280827fe84b5bebae4e501de7fea6bdf3471380","13de705484874bb5e2abe4c518ce599eb64829e2d40e41bdd0c54ddeb26b86c0","408a9fcf9d61abf315950f1211defe882bb18e5af1b05bb38915b432a9959a5"],["2780b9e75b55676ebb4e4a1400ccd2c4ae4d23b0b41be9a834070cbee26886a0","3a570d4d7c4e7ac3f80333ec85634ac9dc4d8fbefe24405a9405592098b4056f","c13cca7cb1f9d2cf347c247fcf09294e2cc1507bebdcc6278d2b247899520b4"],["14f59baa03cd0ca4d2614a197c6b794b0b50bb2eb82df74d2e8c88f7707470e0","307defee925dfb436f546e1704c39c60a51d54ede66167f5be52476e0a16f3be","1960cd511a91e0607a07e7674b5a2621661106836adfe5e7380b67d80473dce3"],["2301ef9c63ea84c5ca2ad0fb56672500b8ee335d88284cbe15aaf1f7712589dd","29a5a47da79a488d10f4cd52be97f6bc86182d1b4246b585e68478c4d6027a9","32d7b16a7f11cc962360d17d890e55cbf97fe46b6a9254282cc4f962eaae2260"],["26703e48c03b81ca18e857a98d498cf7a5f2404cd7b35eb0c0cab915d5363d9f","48682a35b3265bc88ac8d25a24603f1f44388bd6b89221ef691123ae112b928","6b1390441fa7030d72cddc6cf06b50791d6e1715164775e3ab7defcb8d803e2"],["31aa0eeb868c626d1689426dce05fcd843b360f6386a86d7bcd795414a6e2e86","239464f75bf7b6af057abad3764c104b90efd8f41b2078b2ed77f5d576b99cc3","a64d4c04fd426bda45e19ed813a54aba5cc47c59654b2a7b2cb487307c1cecf"],["21fbbdbb73670734576a4ad259860fb1777c7a921a062e9d1f7315322f658735","31b86f3cf01705d4d9371ca2eb95acf35b86d29463d31564674324003fc52146","2bfde53354377c9105ef1736d09056f613541d65157ee1ce7045f48aa4eb4f6f"],["1233ca936ec24671d558f36e65f8eca7f4d5239c11d0eafa5a13a58d20011e2f","27d452a43ac7dea2c437846d8e0b2b30878058d0234a576f6e70af0a7a924b3a","2699dba82184e413e816ea8da493e0fa6a30641a1c3d87b2a02576b94392f980"],["36c722f0efcc8803c3988baee42e4b10f18584664f8cab49608c6f7a61b56e55","2b3ff48861e339b08b0f2ec89ccaa3785c38899a7b5a8336e49ac170dbb7fcd","b70d061d58d8a7f60162f4427bc657b6fc3ff4c49eb59ada8c5ae03ad98e405"],["3fc2a13f127f96a4f8753adeb9d7cee2ad3de8be46ed96932e06cc4af33b0a06","c41a6e48dd23a511bd63434ac8c419f00cb3d621e171d80c12080ac117ee15f","2de8072a6bd86884ed4476537169084e72aaad7e4e75339d9685213e9692f5e1"],["3557a8f7b38a17f9d3496a3d9fe05ecb81cf735cc9c39c00ad01184567b027c","b5f59552f498735ee976d34282f1a37060f43363d818e5445bcb5ac00826abc","e2923a5fee7b878fedbb18570dc7300f5d646e57507e5482f2909e17e22b0df"],["1d785005a7a00592c787be97020a7fddcf1cb37c3b032af6f71eed73f15b3326","1ad772c273d9c6df0ba5fedcb8f25bd2a590b88a3b0602940acfbfb223f8f00d","27bd64785fcbd2aa78f3275c278234b810510eb61f0672dc1ce13d60f2f5031"],["20800f441b4a0526ce6f8ffea1031b6de224313469457b8e8337f5e07923a853","3d5ad61d7b65f9386eea2cd49f4312b436cdc8eed662ad37a33d7bed89a4408a","13338bc351fc46dd02c5f91be4dd8e3d1df96cc03ea4b26d3bbbae94cc195284"],["25e52be507c92760b87db1e2af3ea923646c49f9b46cbf19c5271c297852819e","1c492d64c157aaa471096d8b1b983c98a34c83a3485c6b2d5c380ab701b52ea9","c5b801579992718f4e6c5e7a573f592d43487bc288df682a20c0b3da0da4ca3"],["1090b1b4d2bebe7a68695c0cd7cbf43d584e9e62a7f9554e7ea33c93e40833cf","33e38018a801387a68f5ce5cbed19cad1b218e35ecf2328ee383e1ec3baa8d69","1654af18772b2da5eef8d83d0e876bac5f4a02d28729e3aeb76b0b3d787ee953"],["1678be3cc9c6799344742de88c5ab0d5bb0893870367ec6cef7ce6a013265477","3780bd1e01f34c227ff9c6be546e928adaf1818355b13b4faf5d47893348f766","1e83d6315c9f125b0786018e7cb772675d11e69aa6c0b98ca12380320d7cc1de"],["354afd0a2f9d0b26160b41552f2931c8c486894d76e0c33b1799603e855ce731","cd6d29f166eadc2d8affa62905c5a560b00dbe1faced078b997ee06be1bff3","1d6219352768e3aedbe0e3d7cdbc66efc60d01973f18305708d0641917082f2c"],["146336e25db5181de48d2370d7d1a142afe3ca1db8d4f529fa08dd9806387577","5d8e085fd72ee997a21163e2e43df022e54b49c13d907a901d3ce84de0ad4","364e97c7a38932270dd5e61c8a4e86426f8ebc1d2296021a1c36f31341964484"],["1189910671bc16b561c6fff15346878fa97ec80ad307a52d7a00c03d2e0baaa","162a7c80f4d2d12e5229dfaa01231a454c0f7e001df490aa63fd8ac57a95ca8c","2a0d6c09576666bb2604e4afb09f8603caff31b4fda3212432e69efb22f40b96"],["978e5c51e1e5649e16a4d603d5a808ef444d10d63a74e2cc0a0180f8cbfc0d2","1bdcee3aaca9cd25ebe19bbdce25101105087d903bdacfd103f4460ebc351b6e","1862cccb70b5b885e49479140b1944fd0c947321e0075e3ff61964bf3ade7670"],["1f3e91d863c16922bc26cc883a1987e139ee99c1cc6e5ddac3267da6e94adc50","1af47a48a6016a49ef5c08f8478f663afa661465c656ad990f85b4ac2c367406","3c8ee901956e3d3f009d57338c6935051c3698b0a2e3da100eabcd87e7d01b15"],["1660a8cde7fec55368d0b024f591b520e10ce2b7069f4dbd8b94772189673476","f6d991929d5e4e71303936334dd11323963c2c1f5586e2f9d8d0f67fdaa79d5","2b9cea1921cd9f6cc625eaaab52b4dc4e7fda770712f3437a433091e1ce2d3a"],["14a323b99b900331214f7c6784acb565d8caf468976f04723797b2d8376043b3","190476b580cb9277ec01ea79642d5760718b7fbc7788af78347fef2c00f0953a","90a3a9d869d2eefa42463d30b442b6f9660902b60087651ff4e7e6fb268dfd7"],["3877a955863675670dbe8fd2270a6795e365001304f9a11ef983387ea0456203","2d894691240fe9535df39a2cc63ddc0a60118c53a218135239c0af0fe01f4a06","21b9c18292bdbc597ef71780201661895914e855eeb44aa11aca9eaf9bba9850"],["2fe76be7cff723e2505a05f2a6ae834c272e1cc6c36a296833f509a74ad9d39b","187aa448f391e3ca929981d7cfce253bd15bff840ddae8a50df9fa97277fa8b4","b7083ad751707bf007ab3aa3617f422663ccf7b2ffe4b5ef0c66af5ffc73736"],["30ddbb470493f163bc4ca9902c52acb1975b962f6cb8e0b2f9b20f1fbd49791","3130fbaffb5aa82a950b0ab18d3546df8fb8ab9d60ea17b23a1c62ca8fbf2525","337f544707c430f04f74d74bac2ee45715ce2ead2fcd051e43a876180dc382e0"],["349979919015394fac9d91b0930dac757d8e471a9fb95fef26de98a8736d1d11","27cc4efe3fb35dd2305cd7a921ec5f13bf93da6fff31d95ccfcb61831d5c775","37f9f2365954c5b61b71a3698682ad267f1c6b7314764afc3fa2629635d27de"],["1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae","267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29","c91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"],["1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7","29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f","1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"],["2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15","d0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7","13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"],["2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5","20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7","3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]'
MDS_JSON='[["ab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63","31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e","7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"],["233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c","25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e","22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"],["2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4","1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664","3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]'
P=0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
INV5=pow(5,-1,P-1)
M256=(1<<256)-1
S31=(1,2,4,9,13,19)
S31_G0=(1,2,4)
S31_G1=(9,13,19)
V_DS=31
K_DS=6
CBASE=32
def _inv(x): return pow(x%P,P-2,P)
def _fr(x): return pow(x%P,INV5,P)
def _mv(M,v): return [sum(M[i][j]*v[j] for j in range(3))%P for i in range(3)]
def _mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(3))%P for j in range(3)] for i in range(3)]
def _i2(B):
 iv=_inv((B[0][0]*B[1][1]-B[0][1]*B[1][0])%P)
 return [[B[1][1]*iv%P,(-B[0][1])*iv%P],[(-B[1][0])*iv%P,B[0][0]*iv%P]]
def _nroot(a,n):
 if a==0: return None
 g=math.gcd(n,P-1)
 if pow(a,(P-1)//g,P)!=1: return None
 x,q,gen=a,(P-1)>>32,5
 while pow(gen,(P-1)//2,P)==1: gen+=1
 zb=pow(gen,q,P)
 while n%2==0:
  c,m,t_,r=zb,32,pow(x,q,P),pow(x,(q+1)//2,P)
  while t_!=1:
   tp,i=t_,0
   while tp!=1: tp=(tp*tp)%P; i+=1
   b=pow(c,1<<(m-i-1),P); m,c,t_,r=i,(b*b)%P,(t_*b*b)%P,(r*b)%P
  x=r; n//=2
 e3=pow(3,-1,(P-1)//3)
 while n%3==0: x=pow(x,e3,P); n//=3
 return x if n==1 else None
def _mm_m(a,b): return (a[0]*b[0]%P,(a[1]+b[1])%(P-1))
def _inv_m(a): return (_inv(a[0]),(-a[1])%(P-1))
def _p5_m(a): return (pow(a[0],5,P),(5*a[1])%(P-1))
def _load_rc_mds():
 rc=[[int(x,16) for x in r] for r in json.loads(RC_JSON)]
 mds=[[int(x,16) for x in r] for r in json.loads(MDS_JSON)]
 return rc,mds
RC,MDS=_load_rc_mds()
def ref_digest(nk,rho):
 st=[nk,rho,1<<65]
 for i in range(len(RC)):
  st=[(st[j]+RC[i][j])%P for j in range(3)]
  for col in (range(3) if i<4 or i>=4+ROUNDS else range(1)): st[col]=pow(st[col],5,P)
  st=_mv(MDS,st)
 return st[0]
def derive():
 cc=(0,0,2)
 c0,c1=RC[0],RC[1]
 C0=pow((1<<65)+c0[2],5,P)
 A0=[MDS[j][0] for j in range(3)]; B0=[MDS[j][1] for j in range(3)]
 K0=[(MDS[j][2]*C0+c1[j])%P for j in range(3)]
 id_=_inv((A0[1]*B0[2]-A0[2]*B0[1])%P)
 U0=((-K0[1])*B0[2]-(-K0[2])*B0[1])*id_%P
 V0=(A0[1]*(-K0[2])-A0[2]*(-K0[1]))*id_%P
 du,dv=B0[0]%P,(-A0[0])%P
 cv=(A0[0]*U0+B0[0]*V0+K0[0])%P
 d1=(A0[1]*du+B0[1]*dv)%P; d2=(A0[2]*du+B0[2]*dv)%P
 stc=_mv(MDS,[pow(cv,5,P),0,0]); stw0=_mv(MDS,[0,pow(d1,5,P),pow(d2,5,P)])
 rp0,cy=[],[0,0,0]
 for i in range(4,4+ROUNDS):
  rc=[(RC[i][j]+cy[j])%P for j in range(3)]; rp0.append(rc[0]); cy=_mv(MDS,[0,rc[1],rc[2]])
 r60=[(RC[4+ROUNDS][j]+cy[j])%P for j in range(3)]
 Mc,sp=[list(r) for r in MDS],[None]*ROUNDS
 for k in range(ROUNDS-1,-1,-1):
  B=[[Mc[1][1],Mc[1][2]],[Mc[2][1],Mc[2][2]]]; Bi=_i2(B)
  sp[k]=(Mc[0][0],(Mc[0][1]*Bi[0][0]+Mc[0][2]*Bi[1][0])%P,(Mc[0][1]*Bi[0][1]+Mc[0][2]*Bi[1][1])%P,Mc[1][0],Mc[2][0])
  Mc=_mm([[1,0,0],[0,B[0][0],B[0][1]],[0,B[1][0],B[1][1]]],MDS)
 Me=Mc
 stw_m=[(x,1) for x in stw0]
 def pull_m(M,rn,Mn):
  d=[M[i][cc[i]] for i in range(3)]
  return ([[_mm_m(M[i][j],_inv_m(d[i])) for j in range(3)] for i in range(3)],
          [_mm_m((rn[i],0),_inv_m(d[i])) for i in range(3)],
          [[_mm_m(Mn[r][j],_p5_m(d[j])) for j in range(3)] for r in range(3)],d)
 rc_f=RC[4+ROUNDS:]
 M2s=[[_mm_m((MDS[i][j],0),_p5_m(stw_m[j])) for j in range(3)] for i in range(3)]
 M2p,_,Mes,_=pull_m(M2s,RC[3],[[(Me[i][j],0) for j in range(3)] for i in range(3)])
 Mep,_,_,d3=pull_m(Mes,[0,0,0],[[(MDS[i][j],0) for j in range(3)] for i in range(3)])
 sl=[d3[0]]
 for k in range(ROUNDS): sl.append(_mm_m((sp[k][0],0),_p5_m(sl[-1])))
 s1,s2=d3[1],d3[2]; sps_m=[]
 for k in range(ROUNDS):
  _,w0,w1,v0,v1=sp[k]; sk,sn=sl[k],sl[k+1]; sk5=_p5_m(sk)
  sps_m.append((_mm_m((rp0[k],0),_inv_m(sk)),_mm_m(_mm_m((w0,0),s1),_inv_m(sn)),
                _mm_m(_mm_m((w1,0),s2),_inv_m(sn)),_mm_m(_mm_m((v0,0),sk5),_inv_m(s1)),
                _mm_m(_mm_m((v1,0),sk5),_inv_m(s2))))
 se=[sl[ROUNDS],s1,s2]
 M60s=[[_mm_m((MDS[i][j],0),_p5_m(se[j])) for j in range(3)] for i in range(3)]
 M60p,_,M61s,_=pull_m(M60s,rc_f[1],[[(MDS[i][j],0) for j in range(3)] for i in range(3)])
 M61p,_,M62s,_=pull_m(M61s,rc_f[2],[[(MDS[i][j],0) for j in range(3)] for i in range(3)])
 M62p,_,M63s,_=pull_m(M62s,rc_f[3],[[(MDS[i][j],0) for j in range(3)] for i in range(3)])
 OUT_m=M63s[0][0]; o1_m=_mm_m(M63s[0][1],_inv_m(OUT_m)); o2_m=_mm_m(M63s[0][2],_inv_m(OUT_m))
 cands=[("o2",o2_m),("o1",o1_m)]
 for nm,Mt in [("M2",M2p),("Me",Mep),("M60",M60p),("M61",M61p),("M62",M62p)]:
  for i in range(3):
   for j in range(3):
    if j!=cc[i]: cands.append((f"{nm}_{i}{j}",Mt[i][j]))
 for k,(_,w0,w1,v0,v1) in enumerate(sps_m):
  cands.extend([(f"sp{k}_w0",w0),(f"sp{k}_w1",w1),(f"sp{k}_v0",v0),(f"sp{k}_v1",v1)])
 c_opt=None; target_one=None
 for nm,(val,exp) in cands:
  if exp==0 or val==0: continue
  rhs=_inv(val); g=math.gcd(exp,P-1)
  if g<=4096:
   rt=_nroot(pow(rhs,pow(exp//g,-1,(P-1)//g),P),g)
   if rt is not None and pow(rt,exp,P)==rhs:
    c_opt=rt; target_one=nm; break
 assert c_opt is not None
 stw=[x*c_opt%P for x in stw0]
 r2c=[(stc[j]+RC[2][j])*_inv(stw[j])%P for j in range(3)]
 shift=r2c[0]; r2o1,r2o2=(r2c[1]-shift)%P,(r2c[2]-shift)%P
 def pull(M,rn,Mn):
  d=[M[i][cc[i]] for i in range(3)]
  return ([[M[i][j]*_inv(d[i])%P for j in range(3)] for i in range(3)],
          [rn[i]*_inv(d[i])%P for i in range(3)],
          [[Mn[r][j]*pow(d[j],5,P)%P for j in range(3)] for r in range(3)],d)
 M2s=[[MDS[i][j]*pow(stw[j],5,P)%P for j in range(3)] for i in range(3)]
 M2p,rc3p,Mes,_=pull(M2s,RC[3],Me)
 Mep,_,_,d3=pull(Mes,[0,0,0],MDS)
 sl_=[d3[0]]
 for k in range(ROUNDS): sl_.append(sp[k][0]*pow(sl_[-1],5,P)%P)
 s1_,s2_=d3[1],d3[2]; sps=[]
 for k in range(ROUNDS):
  _,w0,w1,v0,v1=sp[k]; sk,sn=sl_[k],sl_[k+1]; sk5=pow(sk,5,P)
  sps.append((rp0[k]*_inv(sk)%P,w0*s1_*_inv(sn)%P,w1*s2_*_inv(sn)%P,v0*sk5*_inv(s1_)%P,v1*sk5*_inv(s2_)%P))
 se_=[sl_[ROUNDS],s1_,s2_]
 r60s=[r60[j]*_inv(se_[j])%P for j in range(3)]
 M60s=[[MDS[i][j]*pow(se_[j],5,P)%P for j in range(3)] for i in range(3)]
 M60p,r61p,M61s,_=pull(M60s,rc_f[1],MDS)
 M61p,r62p,M62s,_=pull(M61s,rc_f[2],MDS)
 M62p,r63p,M63s,_=pull(M62s,rc_f[3],MDS)
 OUT=M63s[0][0]; o1=M63s[0][1]*_inv(OUT)%P; o2=M63s[0][2]*_inv(OUT)%P
 cs,cm=[],{}
 def ac(v):
  v%=P
  if v==1: return -1
  if v not in cm: cm[v]=CBASE+len(cs); cs.append(v)
  return cm[v]
 def make_step_ops(in_reg,out_reg):
  ops=[]
  def ma(acc,x,v):
   cr=ac(v)
   if cr<0: ops.append(("FADD",acc,acc,x))
   else: ops.append(("FMUL",7,x,cr)); ops.append(("FADD",acc,acc,7))
  def sbox(d,s):
   ops.append(("FMUL",7,s,s)); ops.append(("FMUL",7,7,7)); ops.append(("FMUL",d,7,s))
  sbox(3,in_reg)
  ops.append(("FADD",6,in_reg,ac(r2o1))); sbox(4,6)
  ops.append(("FADD",6,in_reg,ac(r2o2))); sbox(5,6)
  def mm3(Mt):
   c01,c11,c20=ac(Mt[0][1]),ac(Mt[1][1]),ac(Mt[2][0])
   if c01<0: ops.append(("FADD",0,3,4))
   else: ops.append(("FMUL",7,4,c01)); ops.append(("FADD",0,3,7))
   ma(0,5,Mt[0][2])
   if c11<0: ops.append(("FADD",1,3,4))
   else: ops.append(("FMUL",7,4,c11)); ops.append(("FADD",1,3,7))
   ma(1,5,Mt[1][2])
   if c20<0: ops.append(("FADD",2,5,3))
   else: ops.append(("FMUL",7,3,c20)); ops.append(("FADD",2,5,7))
   ma(2,4,Mt[2][1])
  mm3(M2p)
  ops.append(("FADD",6,0,ac(rc3p[0]))); sbox(3,6)
  ops.append(("FADD",6,1,ac(rc3p[1]))); sbox(4,6)
  ops.append(("FADD",6,2,ac(rc3p[2]))); sbox(5,6)
  mm3(Mep)
  for c0_,w0,w1,v0,v1 in sps:
   ops.append(("FADD",6,0,ac(c0_))); sbox(3,6)
   cw0=ac(w0)
   if cw0<0: ops.append(("FADD",0,3,1))
   else: ops.append(("FMUL",7,1,cw0)); ops.append(("FADD",0,3,7))
   ma(0,2,w1); ma(1,3,v0); ma(2,3,v1)
  for rk,Mk in ((r60s,M60p),(r61p,M61p),(r62p,M62p)):
   ops.append(("FADD",6,0,ac(rk[0]))); sbox(3,6)
   ops.append(("FADD",6,1,ac(rk[1]))); sbox(4,6)
   ops.append(("FADD",6,2,ac(rk[2]))); sbox(5,6)
   mm3(Mk)
  ops.append(("FADD",6,0,ac(r63p[0]))); sbox(3,6)
  ops.append(("FADD",6,1,ac(r63p[1]))); sbox(4,6)
  ops.append(("FADD",6,2,ac(r63p[2]))); sbox(5,6)
  co1=ac(o1)
  if co1<0: ops.append(("FADD",out_reg,3,4))
  else: ops.append(("FMUL",7,4,co1)); ops.append(("FADD",out_reg,3,7))
  ma(out_reg,5,o2)
  return ops
 step_00=make_step_ops(0,0)
 assert len(step_00)==134+12*ROUNDS,f"got {len(step_00)}"
 assert all(x[0] in ("FMUL","FADD") for x in step_00)
 ft=tuple((rk[0],rk[1],rk[2],Mk[0][1],Mk[0][2],Mk[1][1],Mk[1][2],Mk[2][0],Mk[2][1]) for rk,Mk in ((r60s,M60p),(r61p,M61p),(r62p,M62p)))
 spt=tuple(sps)
 def ev(Wp):
  _p=P;_pw=pow
  t0=_pw(Wp,5,_p); t1=_pw((Wp+r2o1)%_p,5,_p); t2=_pw((Wp+r2o2)%_p,5,_p)
  y0=(t0+M2p[0][1]*t1+M2p[0][2]*t2)%_p; y1=(t0+M2p[1][1]*t1+M2p[1][2]*t2)%_p; y2=(t2+M2p[2][0]*t0+M2p[2][1]*t1)%_p
  t0=_pw((y0+rc3p[0])%_p,5,_p); t1=_pw((y1+rc3p[1])%_p,5,_p); t2=_pw((y2+rc3p[2])%_p,5,_p)
  y0=(t0+Mep[0][1]*t1+Mep[0][2]*t2)%_p; y1=(t0+Mep[1][1]*t1+Mep[1][2]*t2)%_p; y2=(t2+Mep[2][0]*t0+Mep[2][1]*t1)%_p
  for c0_,w0,w1,v0,v1 in spt:
   t_=_pw((y0+c0_)%_p,5,_p); y0=(t_+w0*y1+w1*y2)%_p; y1=(y1+v0*t_)%_p; y2=(y2+v1*t_)%_p
  for rk0,rk1,rk2,m01,m02,m11,m12,m20,m21 in ft:
   t0=_pw((y0+rk0)%_p,5,_p); t1=_pw((y1+rk1)%_p,5,_p); t2=_pw((y2+rk2)%_p,5,_p)
   y0=(t0+m01*t1+m02*t2)%_p; y1=(t0+m11*t1+m12*t2)%_p; y2=(t2+m20*t0+m21*t1)%_p
  t0=_pw((y0+r63p[0])%_p,5,_p); t1=_pw((y1+r63p[1])%_p,5,_p); t2=_pw((y2+r63p[2])%_p,5,_p)
  return (t0+o1*t1+o2*t2)%_p
 def w2m(Wp):
  tau=_fr((c_opt*(Wp-shift))%P)
  return (_fr(U0+du*tau)-c0[0])%P,(_fr(V0+dv*tau)-c0[1])%P
 cs_sha=hashlib.sha256(json.dumps([hex(x) for x in cs],separators=(",",":")).encode()).hexdigest()
 return dict(ev=ev,w2m=w2m,cs=cs,cs_sha=cs_sha,OUT=OUT,c_opt=c_opt,shift=shift,
             U0=U0,V0=V0,du=du,dv=dv,c00=c0[0],c01=c0[1],target_one=target_one,
             step_ops=len(step_00),step_fn=make_step_ops,
             n_fmul=sum(1 for x in step_00 if x[0]=="FMUL"),
             n_fadd=sum(1 for x in step_00 if x[0]=="FADD"))
OPS=[
 "HALT","JNZ","JT","JF","JMP","CALL","RET","LD_C","ADDI","SUBI","SHL","SHR","RAND",
 "MOV","ADD","SUB","AND","OR","XOR","SHL_R","SHR_R","FADD","FMUL","FSUB",
 "CMPLT","CMPEQ","LD_MEM","ST_MEM","OUT"
]
OP2I={o:i for i,o in enumerate(OPS)}
OP_W=(1,2,1,1,1,6,5,1,1,1,1,1,1,1,1,1,1,1,1,2,2,1,1,1,1,1,1,1,2)
FMT_I={"HALT","JNZ","JT","JF","JMP","CALL","RET","LD_C","ADDI","SUBI","SHL","SHR","RAND"}
assert len(OPS)==29 and len(OPS)<=32
def enc(op,rd,rs1,rs2,im):
 oi=OP2I[op]
 if op in FMT_I:
  assert 0<=rd<512 and 0<=im<262144,(op,rd,im)
  return (oi<<27)|(rd<<18)|im
 assert 0<=rd<512 and 0<=rs1<512 and 0<=rs2<512,(op,rd,rs1,rs2)
 return (oi<<27)|(rd<<18)|(rs1<<9)|rs2
def dec(w):
 oi=(w>>27)&31; op=OPS[oi]; rd=(w>>18)&511
 if op in FMT_I: return (op,rd,0,0,w&262143)
 return (op,rd,(w>>9)&511,w&511,0)
class Asm:
 def __init__(self): self.ins=[]; self.lbl={}
 def __len__(self): return len(self.ins)
 def mark(self,n): assert n not in self.lbl; self.lbl[n]=len(self.ins)
 def e(self,op,rd=0,rs1=0,rs2=0,im=0): self.ins.append((op,rd,rs1,rs2,im))
 def asm(self):
  ws=[]
  for op,rd,rs1,rs2,im in self.ins:
   if isinstance(im,str): im=self.lbl[im]
   ws.append(enc(op,rd,rs1,rs2,im))
  return ws
class AsmCount:
 def __init__(self): self.pc=0; self.lbl={}
 def __len__(self): return self.pc
 def mark(self,n): assert n not in self.lbl; self.lbl[n]=self.pc
 def e(self,op,rd=0,rs1=0,rs2=0,im=0): self.pc+=1
class AsmStream:
 def __init__(self,lbl,n_ins):
  self.lbl=lbl; self.buf=bytearray(4*n_ins); self.pc=0
 def __len__(self): return self.pc
 def mark(self,n): assert self.lbl[n]==self.pc
 def e(self,op,rd=0,rs1=0,rs2=0,im=0):
  assert op in OPS and (not op.endswith("_C") or op=="LD_C"),f"bad op {op}"
  if isinstance(im,str): im=self.lbl[im]
  w=enc(op,rd,rs1,rs2,im)
  assert dec(w)==(op,rd,0,0,im) if op in FMT_I else dec(w)==(op,rd,rs1,rs2,0)
  off=self.pc*4; self.buf[off:off+4]=w.to_bytes(4,"little"); self.pc+=1
def _p0_mem_need(nc,rounds):
 return nc+144+7*rounds
def _emit_p0_derive(a,HC,HR,rc_base,mds_base,nc,rounds,target_one,wmode):
 e=a.e; Z=HR["ZERO"]; ON=HR["ONE"]
 b=nc
 S_A0=b+0; S_B0=b+3; S_K0=b+6; S_STC=b+9; S_STW0=b+12; S_STW=b+15
 S_R60=b+18; S_CY=b+21; S_MC=b+24; S_ME=b+33; S_M1=b+42; S_M2=b+51
 S_V1=b+60; S_V2=b+63; S_V3=b+66; S_D=b+69
 S_COPT=b+72; S_PASS=b+73; S_CSPTR=b+74; S_U0=b+75; S_V0=b+76
 S_DU=b+77; S_DV=b+78; S_SHIFT=b+79; S_S1=b+80; S_S2=b+81
 S_IS1=b+82; S_IS2=b+83; S_OUT=b+84; S_TVAL=b+85
 S_R2O1=b+86; S_R2O2=b+87; S_M3=b+88; S_O1=b+97; S_O2=b+98
 S_ZERO3=b+99; S_MDS=b+102; S_RC3=b+111; S_RCF=b+114  # 9 words for rc_f[1..3]
 S_EXPT=b+123; S_GG=b+124; S_MG=b+125
 S_INV=b+126  # 6 words
 S_NR=b+132   # 8 words
 S_RP0=b+140  # rounds words
 S_SP=S_RP0+rounds      # 5*rounds words
 S_SL=S_SP+5*rounds     # rounds+1 words
 assert S_SL+rounds+1<=_p0_mem_need(nc,rounds)
 def ldi(rd,imm):
  e("MOV",rd,Z,0,0)
  if imm: e("ADDI",rd,0,0,imm)
 def ml(rd,addr):
  ldi(28,addr); e("LD_MEM",rd,28,0,0)
 def ms(addr,rs):
  ldi(28,addr); e("ST_MEM",0,28,rs,0)
 def mli(rd,br,off):
  e("MOV",28,br,0,0)
  if off: e("ADDI",28,0,0,off)
  e("LD_MEM",rd,28,0,0)
 def msi(br,off,rs):
  e("MOV",28,br,0,0)
  if off: e("ADDI",28,0,0,off)
  e("ST_MEM",0,28,rs,0)
 def p5(rd,rs):
  e("FMUL",27,rs,rs,0); e("FMUL",27,27,27,0); e("FMUL",rd,27,rs,0)
 def inv_r0(rs):
  if rs!=0: e("MOV",0,rs,0,0)
  e("LD_C",1,0,0,HC["P_M2"]); e("CALL",0,0,0,"p0_fpow")
 def mv_mds(src_a,dst_a):
  ldi(21,src_a); ldi(22,dst_a); e("CALL",0,0,0,"p0_mvr")
 def pull_call(m_a,rn_a,mn_a,mp_a,rnp_a,mnp_a,d_a):
  ldi(20,m_a); ldi(21,rn_a); ldi(22,mn_a); ldi(23,mp_a); ldi(24,rnp_a); ldi(25,mnp_a); ldi(26,d_a)
  e("CALL",0,0,0,"p0_pull")
 def emit_cs_r0():
  e("CALL",0,0,0,"p0_emit_cs")
 def emit_cs_mat(m_a):
  ldi(20,m_a); e("CALL",0,0,0,"p0_emit_mat")
 def emit_cs_vec(v_a):
  ldi(20,v_a); e("CALL",0,0,0,"p0_emit_vec3")
 def mul_m1(rd,ra,rb):
  e("MOV",0,ra,0,0); e("MOV",1,rb,0,0); e("LD_C",2,0,0,HC["P_M1"])
  e("CALL",0,0,0,"p0_mulmod"); e("MOV",rd,0,0,0)
 def sub_m1(rd,ra,rb):
  lk=f"p0sm_{len(a)}"
  e("CMPLT",0,ra,rb,0); e("JF",0,0,0,lk)
  e("LD_C",27,0,0,HC["P_M1"]); e("ADD",27,ra,27,0); e("SUB",rd,27,rb,0)
  e("JMP",0,0,0,lk+"_d")
  a.mark(lk); e("SUB",rd,ra,rb,0)
  a.mark(lk+"_d")
 def save_tval_if(kind,addr):
  if target_one==kind:
   ml(0,addr); ms(S_TVAL,0)
 e("JMP",0,0,0,"p0_main")
 a.mark("p0_fpow")
 e("MOV",2,0,0,0); e("MOV",3,ON,0,0)
 a.mark("p0fp_l")
 e("CMPEQ",0,1,Z,0); e("JT",0,0,0,"p0fp_d")
 e("AND",4,1,ON,0); e("CMPEQ",0,4,Z,0); e("JT",0,0,0,"p0fp_s")
 e("FMUL",3,3,2,0)
 a.mark("p0fp_s")
 e("FMUL",2,2,2,0); e("SHR",1,0,0,1); e("JMP",0,0,0,"p0fp_l")
 a.mark("p0fp_d"); e("MOV",0,3,0,0); e("RET",0,0,0,0)
 a.mark("p0_mulmod")
 e("MOV",3,Z,0,0)
 a.mark("p0mm_l")
 e("CMPEQ",0,1,Z,0); e("JT",0,0,0,"p0mm_d")
 e("AND",4,1,ON,0); e("CMPEQ",0,4,Z,0); e("JT",0,0,0,"p0mm_s")
 e("ADD",3,3,0,0); e("CMPLT",0,3,2,0); e("JT",0,0,0,"p0mm_s"); e("SUB",3,3,2,0)
 a.mark("p0mm_s")
 e("ADD",0,0,0,0); e("CMPLT",0,0,2,0); e("JT",0,0,0,"p0mm_sh"); e("SUB",0,0,2,0)
 a.mark("p0mm_sh")
 e("SHR",1,0,0,1); e("JMP",0,0,0,"p0mm_l")
 a.mark("p0mm_d"); e("MOV",0,3,0,0); e("RET",0,0,0,0)
 a.mark("p0_divmod")
 e("MOV",2,0,0,0); e("MOV",0,Z,0,0); e("MOV",3,Z,0,0); e("LD_C",4,0,0,HC["BITS_255"])
 a.mark("p0dm_l")
 e("SUBI",4,0,0,1); e("SHL",3,0,0,1)
 e("SHR_R",5,2,4,0); e("AND",5,5,ON,0); e("OR",3,3,5,0)
 e("CMPLT",0,3,1,0); e("JT",0,0,0,"p0dm_n")
 e("SUB",3,3,1,0); e("SHL_R",6,ON,4,0); e("OR",0,0,6,0)
 a.mark("p0dm_n")
 e("JNZ",4,0,0,"p0dm_l")
 e("MOV",1,3,0,0); e("RET",0,0,0,0)
 a.mark("p0_gcd")
 e("MOV",7,0,0,0); e("MOV",8,1,0,0)
 a.mark("p0gc_l")
 e("CMPEQ",0,8,Z,0); e("JT",0,0,0,"p0gc_d")
 e("MOV",0,7,0,0); e("MOV",1,8,0,0); e("CALL",0,0,0,"p0_divmod")
 e("MOV",7,8,0,0); e("MOV",8,1,0,0); e("JMP",0,0,0,"p0gc_l")
 a.mark("p0gc_d"); e("MOV",0,7,0,0); e("RET",0,0,0,0)
 a.mark("p0_invmod")
 ms(S_INV+0,1); ms(S_INV+1,0); ms(S_INV+2,Z); ms(S_INV+3,ON); ms(S_INV+4,1)
 a.mark("p0iv_l")
 ml(1,S_INV+1); e("CMPEQ",0,1,Z,0); e("JT",0,0,0,"p0iv_d")
 ml(0,S_INV+0); e("CALL",0,0,0,"p0_divmod")
 ms(S_INV+5,0); ml(7,S_INV+1); ms(S_INV+0,7); ms(S_INV+1,1)
 ml(0,S_INV+5); ml(1,S_INV+3); ml(2,S_INV+4); e("CALL",0,0,0,"p0_mulmod")
 ml(7,S_INV+2); e("CMPLT",0,7,0,0); e("JF",0,0,0,"p0iv_s")
 ml(2,S_INV+4); e("ADD",7,7,2,0)
 a.mark("p0iv_s")
 e("SUB",7,7,0,0); ml(8,S_INV+3); ms(S_INV+2,8); ms(S_INV+3,7)
 e("JMP",0,0,0,"p0iv_l")
 a.mark("p0iv_d"); ml(0,S_INV+2); e("RET",0,0,0,0)
 a.mark("p0_nroot")
 ms(S_NR+0,0); ms(S_NR+1,1)
 e("LD_C",9,0,0,HC["TWO"])
 a.mark("p0nr_g")
 e("MOV",0,9,0,0); e("LD_C",1,0,0,HC["P_HALF"]); e("CALL",0,0,0,"p0_fpow")
 e("CMPEQ",0,0,ON,0); e("JF",0,0,0,"p0nr_gf")
 e("ADDI",9,0,0,1); e("JMP",0,0,0,"p0nr_g")
 a.mark("p0nr_gf")
 e("MOV",0,9,0,0); e("LD_C",1,0,0,HC["Q_P"]); e("CALL",0,0,0,"p0_fpow")
 ms(S_NR+2,0)
 a.mark("p0nr_2")
 ml(9,S_NR+1); e("AND",10,9,ON,0); e("CMPEQ",0,10,Z,0); e("JF",0,0,0,"p0nr_3")
 ml(0,S_NR+2); ms(S_NR+3,0); ldi(0,32); ms(S_NR+4,0)
 ml(0,S_NR+0); e("LD_C",1,0,0,HC["Q_P"]); e("CALL",0,0,0,"p0_fpow"); ms(S_NR+5,0)
 ml(0,S_NR+0); e("LD_C",1,0,0,HC["QP1_H"]); e("CALL",0,0,0,"p0_fpow"); ms(S_NR+6,0)
 a.mark("p0nr_ts")
 ml(9,S_NR+5); e("CMPEQ",0,9,ON,0); e("JT",0,0,0,"p0nr_td")
 e("MOV",10,Z,0,0)
 a.mark("p0nr_fi")
 e("CMPEQ",0,9,ON,0); e("JT",0,0,0,"p0nr_if")
 e("FMUL",9,9,9,0); e("ADDI",10,0,0,1); e("JMP",0,0,0,"p0nr_fi")
 a.mark("p0nr_if")
 ml(11,S_NR+4); e("SUB",11,11,10,0); e("SUBI",11,0,0,1)
 e("SHL_R",1,ON,11,0); ml(0,S_NR+3); ms(S_NR+4,10)
 e("CALL",0,0,0,"p0_fpow")
 e("FMUL",12,0,0,0); ms(S_NR+3,12)
 ml(13,S_NR+5); e("FMUL",13,13,12,0); ms(S_NR+5,13)
 ml(14,S_NR+6); e("FMUL",14,14,0,0); ms(S_NR+6,14)
 e("JMP",0,0,0,"p0nr_ts")
 a.mark("p0nr_td")
 ml(0,S_NR+6); ms(S_NR+0,0)
 ml(9,S_NR+1); e("SHR",9,0,0,1); ms(S_NR+1,9)
 e("JMP",0,0,0,"p0nr_2")
 a.mark("p0nr_3")
 ml(9,S_NR+1); e("CMPEQ",0,9,ON,0); e("JT",0,0,0,"p0nr_dn")
 ml(0,S_NR+0); e("LD_C",1,0,0,HC["E3"]); e("CALL",0,0,0,"p0_fpow"); ms(S_NR+0,0)
 ml(0,S_NR+1); e("LD_C",1,0,0,HC["THREE"]); e("CALL",0,0,0,"p0_divmod"); ms(S_NR+1,0)
 e("JMP",0,0,0,"p0nr_3")
 a.mark("p0nr_dn"); ml(0,S_NR+0); e("RET",0,0,0,0)
 a.mark("p0_emit_cs")
 e("CMPEQ",0,0,ON,0); e("JT",0,0,0,"p0ec_sk")
 ml(27,S_CSPTR); e("MOV",26,Z,0,0)
 a.mark("p0ec_l")
 e("CMPEQ",0,26,27,0); e("JT",0,0,0,"p0ec_wr")
 e("LD_MEM",25,26,0,0); e("CMPEQ",0,25,0,0); e("JT",0,0,0,"p0ec_sk")
 e("ADDI",26,0,0,1); e("JMP",0,0,0,"p0ec_l")
 a.mark("p0ec_wr")
 e("ST_MEM",0,27,0,0); e("ADDI",27,0,0,1); ms(S_CSPTR,27)
 a.mark("p0ec_sk"); e("RET",0,0,0,0)
 a.mark("p0_emit_mat")
 e("MOV",19,20,0,0)
 for r_,c_ in ((0,1),(1,1),(2,0),(0,2),(1,2),(2,1)):
  mli(0,19,3*r_+c_); e("CALL",0,0,0,"p0_emit_cs")
 e("RET",0,0,0,0)
 a.mark("p0_emit_vec3")
 e("MOV",19,20,0,0)
 for i_ in range(3):
  mli(0,19,i_); e("CALL",0,0,0,"p0_emit_cs")
 e("RET",0,0,0,0)
 a.mark("p0_mvr")
 for i_ in range(3):
  ml(10,S_MDS+i_*3+0); mli(11,21,0); e("FMUL",12,10,11,0)
  ml(10,S_MDS+i_*3+1); mli(11,21,1); e("FMUL",11,10,11,0); e("FADD",12,12,11,0)
  ml(10,S_MDS+i_*3+2); mli(11,21,2); e("FMUL",11,10,11,0); e("FADD",12,12,11,0)
  msi(22,i_,12)
 e("RET",0,0,0,0)
 a.mark("p0_pull")
 mli(10,20,0); msi(26,0,10); mli(10,20,3); msi(26,1,10); mli(10,20,8); msi(26,2,10)
 for i_ in range(3):
  mli(0,26,i_); e("LD_C",1,0,0,HC["P_M2"]); e("CALL",0,0,0,"p0_fpow"); e("MOV",10,0,0,0)
  for j_ in range(3):
   mli(11,20,3*i_+j_); e("FMUL",11,11,10,0); msi(23,3*i_+j_,11)
  mli(11,21,i_); e("FMUL",11,11,10,0); msi(24,i_,11)
 for j_ in range(3):
  mli(10,26,j_); p5(10,10)
  for r_ in range(3):
   mli(11,22,3*r_+j_); e("FMUL",11,11,10,0); msi(25,3*r_+j_,11)
 e("RET",0,0,0,0)
 a.mark("p0_rp_step")
 ml(11+0,S_CY+0); e("FADD",10,10,11,0)
 ldi(28,S_RP0); e("ADD",28,28,15,0); e("ST_MEM",0,28,10,0)
 ml(11,S_CY+1); e("FADD",13,13,11,0); ms(S_V1+1,13)
 ml(11,S_CY+2); e("FADD",14,14,11,0); ms(S_V1+2,14)
 ms(S_V1+0,Z); mv_mds(S_V1,S_CY)
 e("RET",0,0,0,0)
 a.mark("p0_mm_mds")
 for i_ in range(3):
  for j_ in range(3):
   mli(10,20,3*i_+0); ml(11,S_MDS+0+j_); e("FMUL",12,10,11,0)
   mli(10,20,3*i_+1); ml(11,S_MDS+3+j_); e("FMUL",11,10,11,0); e("FADD",12,12,11,0)
   mli(10,20,3*i_+2); ml(11,S_MDS+6+j_); e("FMUL",11,10,11,0); e("FADD",12,12,11,0)
   ms(S_M1+3*i_+j_,12)
 for k_ in range(9): ml(10,S_M1+k_); msi(20,k_,10)
 e("RET",0,0,0,0)
 a.mark("p0_mk_ms")
 for j_ in range(3):
  ml(10,S_V1+j_); p5(10,10)
  for i_ in range(3):
   ml(11,S_MDS+3*i_+j_); e("FMUL",11,11,10,0); ms(S_M1+3*i_+j_,11)
 e("RET",0,0,0,0)
 a.mark("p0_main")
 for i_ in range(9):
  e("LD_C",10,0,0,mds_base+i_); ms(S_MDS+i_,10); ms(S_MC+i_,10)
 for i_ in range(3):
  e("LD_C",10,0,0,rc_base+9+i_); ms(S_RC3+i_,10)
 for t_ in range(3):
  for i_ in range(3):
   e("LD_C",10,0,0,rc_base+(4+rounds+1+t_)*3+i_); ms(S_RCF+t_*3+i_,10)
 e("LD_C",10,0,0,HC["CAP_IV"]); e("LD_C",11,0,0,rc_base+2); e("FADD",10,10,11,0); p5(10,10)
 for j_ in range(3):
  ml(11,S_MDS+3*j_+0); ms(S_A0+j_,11)
  ml(11,S_MDS+3*j_+1); ms(S_B0+j_,11)
  ml(11,S_MDS+3*j_+2); e("FMUL",11,11,10,0)
  e("LD_C",12,0,0,rc_base+3+j_); e("FADD",11,11,12,0); ms(S_K0+j_,11)
 ml(10,S_A0+1); ml(11,S_B0+2); e("FMUL",10,10,11,0)
 ml(11,S_A0+2); ml(12,S_B0+1); e("FMUL",11,11,12,0)
 e("FSUB",0,10,11,0); inv_r0(0); e("MOV",15,0,0,0)
 ml(10,S_K0+2); ml(11,S_B0+1); e("FMUL",10,10,11,0)
 ml(11,S_K0+1); ml(12,S_B0+2); e("FMUL",11,11,12,0)
 e("FSUB",10,10,11,0); e("FMUL",10,10,15,0); ms(S_U0,10)
 ml(11,S_A0+2); ml(12,S_K0+1); e("FMUL",11,11,12,0)
 ml(12,S_A0+1); ml(13,S_K0+2); e("FMUL",12,12,13,0)
 e("FSUB",11,11,12,0); e("FMUL",11,11,15,0); ms(S_V0,11)
 ml(12,S_B0+0); ms(S_DU,12)
 ml(13,S_A0+0); e("FSUB",13,Z,13,0); ms(S_DV,13)
 ml(14,S_A0+0); e("FMUL",14,14,10,0); ml(15,S_B0+0); e("FMUL",15,15,11,0)
 e("FADD",14,14,15,0); ml(15,S_K0+0); e("FADD",14,14,15,0); p5(14,14)
 ms(S_V1+0,14); ms(S_V1+1,Z); ms(S_V1+2,Z); mv_mds(S_V1,S_STC)
 ml(12,S_DU); ml(13,S_DV)
 ml(10,S_A0+1); e("FMUL",10,10,12,0); ml(11,S_B0+1); e("FMUL",11,11,13,0); e("FADD",10,10,11,0); p5(10,10)
 ml(11,S_A0+2); e("FMUL",11,11,12,0); ml(12,S_B0+2); e("FMUL",12,12,13,0); e("FADD",11,11,12,0); p5(11,11)
 ms(S_V1+0,Z); ms(S_V1+1,10); ms(S_V1+2,11); mv_mds(S_V1,S_STW0)
 for i_ in range(rounds):
  rb=rc_base+(4+i_)*3
  e("LD_C",10,0,0,rb+0); e("LD_C",13,0,0,rb+1); e("LD_C",14,0,0,rb+2)
  ldi(15,i_); e("CALL",0,0,0,"p0_rp_step")
 rb60=rc_base+(4+rounds)*3
 for j_ in range(3):
  e("LD_C",10,0,0,rb60+j_); ml(11,S_CY+j_); e("FADD",10,10,11,0); ms(S_R60+j_,10)
 ldi(18,rounds)
 a.mark("p0_sp_bk")
 e("SUBI",18,0,0,1)
 ml(10,S_MC+4); ml(11,S_MC+8); e("FMUL",10,10,11,0)
 ml(11,S_MC+5); ml(12,S_MC+7); e("FMUL",11,11,12,0)
 e("FSUB",0,10,11,0); inv_r0(0); e("MOV",15,0,0,0)
 ml(10,S_MC+8); e("FMUL",10,10,15,0)    # Bi00
 ml(11,S_MC+5); e("FSUB",11,Z,11,0); e("FMUL",11,11,15,0)  # Bi01
 ml(12,S_MC+7); e("FSUB",12,Z,12,0); e("FMUL",12,12,15,0)  # Bi10
 ml(13,S_MC+4); e("FMUL",13,13,15,0)    # Bi11
 e("MOV",16,18,0,0); e("SHL",16,0,0,2); e("ADD",16,16,18,0); ldi(27,S_SP); e("ADD",16,16,27,0)
 ml(14,S_MC+0); msi(16,0,14)
 ml(14,S_MC+1); e("FMUL",14,14,10,0); ml(15,S_MC+2); e("FMUL",15,15,12,0); e("FADD",14,14,15,0); msi(16,1,14)
 ml(14,S_MC+1); e("FMUL",14,14,11,0); ml(15,S_MC+2); e("FMUL",15,15,13,0); e("FADD",14,14,15,0); msi(16,2,14)
 ml(14,S_MC+3); msi(16,3,14); ml(14,S_MC+6); msi(16,4,14)
 ms(S_MC+0,ON); ms(S_MC+1,Z); ms(S_MC+2,Z); ms(S_MC+3,Z); ms(S_MC+6,Z)
 ldi(20,S_MC); e("CALL",0,0,0,"p0_mm_mds")
 e("JNZ",18,0,0,"p0_sp_bk")
 for k_ in range(9): ml(10,S_MC+k_); ms(S_ME+k_,10)
 ms(S_COPT,ON); ms(S_PASS,Z)
 a.mark("p0_pass")
 ms(S_CSPTR,Z)
 ml(10,S_COPT)
 for j_ in range(3):
  ml(11,S_STW0+j_); e("FMUL",11,11,10,0); ms(S_STW+j_,11)
 for j_ in range(3):
  ml(0,S_STW+j_); inv_r0(0)
  ml(10,S_STC+j_); e("LD_C",11,0,0,rc_base+6+j_); e("FADD",10,10,11,0); e("FMUL",10,10,0,0)
  if j_==0: ms(S_SHIFT,10)
  elif j_==1: ml(11,S_SHIFT); e("FSUB",10,10,11,0); ms(S_R2O1,10)
  else: ml(11,S_SHIFT); e("FSUB",10,10,11,0); ms(S_R2O2,10)
 for j_ in range(3): ml(10,S_STW+j_); ms(S_V1+j_,10)
 e("CALL",0,0,0,"p0_mk_ms")
 pull_call(S_M1,S_RC3,S_ME,S_M2,S_V2,S_M3,S_D)
 ml(10,S_PASS); e("CMPEQ",0,10,Z,0); e("JT",0,0,0,"p0_sk1")
 ml(0,S_R2O1); emit_cs_r0(); ml(0,S_R2O2); emit_cs_r0()
 emit_cs_mat(S_M2); emit_cs_vec(S_V2)
 a.mark("p0_sk1")
 if target_one.startswith("M2_"):
  save_tval_if(target_one,S_M2+3*int(target_one[3])+int(target_one[4]))
 pull_call(S_M3,S_ZERO3,S_MDS,S_M2,S_V2,S_M1,S_D)
 ml(10,S_PASS); e("CMPEQ",0,10,Z,0); e("JT",0,0,0,"p0_sk2")
 emit_cs_mat(S_M2)
 a.mark("p0_sk2")
 if target_one.startswith("Me_"):
  save_tval_if(target_one,S_M2+3*int(target_one[3])+int(target_one[4]))
 ml(10,S_D+0); ms(S_SL+0,10)
 ml(10,S_D+1); ms(S_S1,10); inv_r0(10); ms(S_IS1,0)
 ml(10,S_D+2); ms(S_S2,10); inv_r0(10); ms(S_IS2,0)
 ldi(18,0)
 a.mark("p0_sl_l")
 e("MOV",16,18,0,0); e("SHL",16,0,0,2); e("ADD",16,16,18,0); ldi(27,S_SP); e("ADD",16,16,27,0)
 mli(10,16,0)
 ldi(17,S_SL); e("ADD",17,17,18,0); mli(11,17,0); p5(11,11)
 e("FMUL",10,10,11,0); msi(17,1,10)
 e("ADDI",18,0,0,1); ldi(27,rounds); e("CMPLT",0,18,27,0); e("JT",0,0,0,"p0_sl_l")
 ldi(18,0)
 a.mark("p0_sps_l")
 e("MOV",16,18,0,0); e("SHL",16,0,0,2); e("ADD",16,16,18,0); ldi(27,S_SP); e("ADD",16,16,27,0)
 ldi(17,S_SL); e("ADD",17,17,18,0)
 mli(0,17,0); inv_r0(0); e("MOV",15,0,0,0)       # inv(sk)
 mli(14,17,0); p5(14,14)                           # sk5
 mli(0,17,1); inv_r0(0); e("MOV",13,0,0,0)       # inv(sn)
 ldi(27,S_RP0); e("ADD",27,27,18,0); mli(10,27,0); e("FMUL",10,10,15,0); ms(S_V3+0,10)
 mli(10,16,1); ml(11,S_S1); e("FMUL",10,10,11,0); e("FMUL",10,10,13,0); ms(S_V3+1,10)
 mli(10,16,2); ml(11,S_S2); e("FMUL",10,10,11,0); e("FMUL",10,10,13,0); ms(S_V3+2,10)
 mli(10,16,3); e("FMUL",10,10,14,0); ml(11,S_IS1); e("FMUL",10,10,11,0); ms(S_V2+0,10)
 mli(10,16,4); e("FMUL",10,10,14,0); ml(11,S_IS2); e("FMUL",10,10,11,0); ms(S_V2+1,10)
 if target_one.startswith("sp"):
  tk_s,tk_n=target_one[2:].split("_"); tk=int(tk_s)
  taddr={"w0":S_V3+1,"w1":S_V3+2,"v0":S_V2+0,"v1":S_V2+1}[tk_n]
  ldi(27,tk); e("CMPEQ",0,18,27,0); e("JF",0,0,0,"p0_sp_nt")
  ml(0,taddr); ms(S_TVAL,0)
  a.mark("p0_sp_nt")
 ml(10,S_PASS); e("CMPEQ",0,10,Z,0); e("JT",0,0,0,"p0_sp_se")
 ml(0,S_V3+0); emit_cs_r0(); ml(0,S_V3+1); emit_cs_r0(); ml(0,S_V3+2); emit_cs_r0()
 ml(0,S_V2+0); emit_cs_r0(); ml(0,S_V2+1); emit_cs_r0()
 a.mark("p0_sp_se")
 e("ADDI",18,0,0,1); ldi(27,rounds); e("CMPLT",0,18,27,0); e("JT",0,0,0,"p0_sps_l")
 ml(10,S_SL+rounds); ms(S_V1+0,10)
 ml(10,S_S1); ms(S_V1+1,10); ml(10,S_S2); ms(S_V1+2,10)
 for j_ in range(3):
  ml(0,S_V1+j_); inv_r0(0); ml(10,S_R60+j_); e("FMUL",10,10,0,0); ms(S_V2+j_,10)
 ml(10,S_PASS); e("CMPEQ",0,10,Z,0); e("JT",0,0,0,"p0_sk3")
 emit_cs_vec(S_V2)
 a.mark("p0_sk3")
 e("CALL",0,0,0,"p0_mk_ms")
 pull_call(S_M1,S_RCF+0,S_MDS,S_M2,S_V2,S_M3,S_D)
 ml(10,S_PASS); e("CMPEQ",0,10,Z,0); e("JT",0,0,0,"p0_sk4")
 emit_cs_mat(S_M2); emit_cs_vec(S_V2)
 a.mark("p0_sk4")
 if target_one.startswith("M60_"):
  save_tval_if(target_one,S_M2+3*int(target_one[4])+int(target_one[5]))
 pull_call(S_M3,S_RCF+3,S_MDS,S_M2,S_V2,S_M1,S_D)
 ml(10,S_PASS); e("CMPEQ",0,10,Z,0); e("JT",0,0,0,"p0_sk5")
 emit_cs_mat(S_M2); emit_cs_vec(S_V2)
 a.mark("p0_sk5")
 if target_one.startswith("M61_"):
  save_tval_if(target_one,S_M2+3*int(target_one[4])+int(target_one[5]))
 pull_call(S_M1,S_RCF+6,S_MDS,S_M2,S_V2,S_M3,S_D)
 ml(10,S_PASS); e("CMPEQ",0,10,Z,0); e("JT",0,0,0,"p0_sk6")
 emit_cs_mat(S_M2); emit_cs_vec(S_V2)
 a.mark("p0_sk6")
 if target_one.startswith("M62_"):
  save_tval_if(target_one,S_M2+3*int(target_one[4])+int(target_one[5]))
 ml(10,S_M3+0); ms(S_OUT,10); inv_r0(10); e("MOV",15,0,0,0)
 ml(10,S_M3+1); e("FMUL",10,10,15,0); ms(S_O1,10)
 ml(10,S_M3+2); e("FMUL",10,10,15,0); ms(S_O2,10)
 if target_one=="o1": save_tval_if("o1",S_O1)
 if target_one=="o2": save_tval_if("o2",S_O2)
 ml(10,S_PASS); e("CMPEQ",0,10,Z,0); e("JF",0,0,0,"p0_der_done")
 def comp_sl(rd,k_val):
  e("LD_C",0,0,0,HC["FIVE"]); ldi(1,k_val); e("LD_C",2,0,0,HC["P_M1"])
  e("MOV",12,0,0,0); e("MOV",13,1,0,0); e("MOV",14,ON,0,0)
  lbl_p=f"p0pm_{len(a)}"
  a.mark(lbl_p)
  e("CMPEQ",0,13,Z,0); e("JT",0,0,0,lbl_p+"_d")
  e("AND",15,13,ON,0); e("CMPEQ",0,15,Z,0); e("JT",0,0,0,lbl_p+"_s")
  mul_m1(14,14,12)
  a.mark(lbl_p+"_s")
  mul_m1(12,12,12); e("SHR",13,0,0,1); e("JMP",0,0,0,lbl_p)
  a.mark(lbl_p+"_d")
  ldi(15,25); mul_m1(rd,14,15)
 if target_one in ("o1","o2"):
  comp_sl(16,rounds); ldi(17,25); sub_m1(16,17,16); ldi(17,625); mul_m1(16,16,17)
 elif target_one.startswith(("M60_","M61_","M62_")):
  mult={"M60":5,"M61":25,"M62":125}[target_one[:3]]
  j_=int(target_one[5]); comp_sl(16,rounds)
  if j_==0: e("MOV",16,Z,0,0)
  else: ldi(17,25); sub_m1(16,17,16); ldi(17,mult); mul_m1(16,16,17)
 elif target_one.startswith("sp"):
  tk_s,tk_n=target_one[2:].split("_"); tk=int(tk_s)
  if tk_n in ("w0","w1"): comp_sl(16,tk+1); ldi(17,25); sub_m1(16,17,16)
  else: comp_sl(16,tk); ldi(17,5); mul_m1(16,16,17); ldi(17,25); sub_m1(16,16,17)
 else:
  raise ValueError(f"unsupported target_one {target_one}")
 ms(S_EXPT,16)
 e("MOV",0,16,0,0); e("LD_C",1,0,0,HC["P_M1"]); e("CALL",0,0,0,"p0_gcd"); ms(S_GG,0)
 ml(0,S_EXPT); ml(1,S_GG); e("CALL",0,0,0,"p0_divmod"); ms(S_EXPT,0)
 e("LD_C",0,0,0,HC["P_M1"]); ml(1,S_GG); e("CALL",0,0,0,"p0_divmod"); ms(S_MG,0)
 ml(0,S_EXPT); ml(1,S_MG); e("CALL",0,0,0,"p0_invmod"); e("MOV",15,0,0,0)
 ml(0,S_TVAL); inv_r0(0); e("MOV",1,15,0,0); e("CALL",0,0,0,"p0_fpow")
 ml(1,S_GG); e("CALL",0,0,0,"p0_nroot"); ms(S_COPT,0)
 ms(S_PASS,ON); e("JMP",0,0,0,"p0_pass")
 a.mark("p0_der_done")
 ml(0,S_O1); emit_cs_r0(); ml(0,S_O2); emit_cs_r0()
 ml(HR["SHIFT"],S_SHIFT); ml(HR["C_OPT"],S_COPT)
 ml(HR["DU"],S_DU); ml(HR["U0"],S_U0); ml(HR["DV"],S_DV); ml(HR["V0"],S_V0)
 if wmode: ml(HR["OUT_SCALE"],S_OUT)
def build_vm(S,params,a=None):
 nc=len(S["cs"])
 sb=CBASE+nc
 HOT=[
  ("ZERO",0),("ONE",1),("P",P),("MASK_AND",params["MASK_AND"]),("DELTA",params["DELTA"]),
  ("H3_CAP",params["H3_CAP"]),("K_REG",params["K"]),("MCAP",params["MCAP"]),
  ("MASK_ENTRY",(1<<64)-1),("MASK_TAG",(1<<params["tag_bits"])-1),
  ("MASK_K",(1<<params["k_bits"])-1),("K_BITS",params["k_bits"]),
  ("M1_SHIFT",192),("G_BLKS",params["g_b"]),("G_STEPS",params["G"]),("B_STEPS",params["B"]),
 ]
 DER_REGS=["SHIFT","C_OPT","DU","U0","DV","V0"]
 wmode=params.get("WMODE",0)
 if wmode: DER_REGS.append("OUT_SCALE")
 HR={nm:sb+i for i,(nm,_) in enumerate(HOT)}
 for j,nm in enumerate(DER_REGS): HR[nm]=sb+len(HOT)+j
 n_regs=sb+len(HOT)+len(DER_REGS)
 assert n_regs<=512,f"n_regs={n_regs}>512"
 rom=[]
 rc_base=len(rom)
 for row in RC:
  for x in row: rom.append(x)
 mds_base=len(rom)
 for row in MDS:
  for x in row: rom.append(x)
 Q_P=(P-1)>>32
 names=[
  ("CAP_IV",1<<65),("INV5",INV5),("P_M1",P-1),("P_M2",P-2),("P_HALF",(P-1)//2),
  ("Q_P",Q_P),("QP1_H",(Q_P+1)//2),("E3",pow(3,-1,(P-1)//3)),
  ("TWO",2),("THREE",3),("FIVE",5),("BITS_255",255),
  ("MEM_TOT",params["K"]+params["n_tagw"]+params["n_kmap"]+4),("R32_CAP",params["R32_CAP"]),("BITS_256",256),("TAG_SHIFT_MAX",204),("KMAP_BASE",params["K"]+params["n_tagw"]),("KMAP_PTR_A",params["K"]+params["n_tagw"]+params["n_kmap"]),("KMAP_BIT_A",params["K"]+params["n_tagw"]+params["n_kmap"]+1),
  ("WMASK",params.get("WMASK",M256)),("RAND_CAP",256),
 ]+[x for x in HOT]
 HC={}
 for nm,val in names: HC[nm]=len(rom); rom.append(val&M256)
 if a is None: a=Asm()
 e=a.e
 def emit_step(in_r,out_r):
  for op,rd,rs1,rs2 in S["step_fn"](in_r,out_r):
   e(op,rd,rs1,rs2,0)
  if wmode:
   e("FMUL",out_r,out_r,HR["OUT_SCALE"],0)
   e("LD_C",7,0,0,HC["WMASK"]); e("AND",out_r,out_r,7,0)
 a.mark("entry")
 e("LD_C",HR["ZERO"],0,0,HC["ZERO"])
 e("LD_C",HR["ONE"],0,0,HC["ONE"])
 e("LD_C",HR["P"],0,0,HC["P"])
 _emit_p0_derive(a,HC,HR,rc_base,mds_base,nc,ROUNDS,S["target_one"],wmode)
 a.mark("p0_load_cs")
 e("MOV",29,HR["ZERO"],0,0)
 for ci in range(nc):
  e("LD_MEM",CBASE+ci,29,0,0)
  e("ADDI",29,0,0,1)
 for nm,_ in HOT:
  e("LD_C",HR[nm],0,0,HC[nm])
 e("MOV",29,HR["ZERO"],0,0)
 e("LD_C",30,0,0,HC["MEM_TOT"])
 a.mark("p0_zero")
 e("ST_MEM",0,29,HR["ZERO"],0)
 e("ADDI",29,0,0,1)
 e("CMPLT",0,29,30,0)
 e("JT",0,0,0,"p0_zero")
 e("LD_C",29,0,0,HC["RAND_CAP"])
 a.mark("p0_rand")
 e("RAND",0,0,0,0)
 e("CMPLT",0,0,HR["P"],0)
 e("JT",0,0,0,"p0_init")
 e("SUBI",29,0,0,1)
 e("JNZ",29,0,0,"p0_rand")
 e("HALT",5,0,0,0)
 a.mark("p0_init")
 e("MOV",12,HR["ZERO"],0,0)
 e("MOV",14,HR["ZERO"],0,0)
 e("MOV",15,HR["K_REG"],0,0)
 e("MOV",16,HR["ZERO"],0,0)
 e("MOV",17,HR["ZERO"],0,0)
 e("LD_C",28,0,0,HC["KMAP_PTR_A"]); e("LD_C",29,0,0,HC["KMAP_BASE"]); e("ST_MEM",0,28,29,0)
 a.mark("outer_loop")
 e("ST_MEM",0,12,0,0)
 e("MOV",13,HR["G_BLKS"],0,0)
 a.mark("walk_31")
 def io_regs(s):
  if s==0: return 0,8
  if s==1: return 8,9
  if s==2: return 9,0
  if s==3: return 0,10
  if s==4: return 10,0
  if s==8: return 0,8
  if s==9: return 8,0
  if s==12: return 0,9
  if s==13: return 9,0
  if s==18: return 0,10
  if s==19: return 10,0
  return 0,0
 for s in range(31):
  ir,or_=io_regs(s)
  emit_step(ir,or_)
  if s==3:
   e("AND",11,8,9,0); e("AND",11,11,10,0); e("CMPLT",0,11,HR["MASK_AND"],0); e("JT",0,0,0,"h3w_0")
   a.mark("ret_g0")
  elif s==18:
   e("AND",11,8,9,0); e("AND",11,11,10,0); e("CMPLT",0,11,HR["MASK_AND"],0); e("JT",0,0,0,"h3w_1")
   a.mark("ret_g1")
 e("SUBI",13,0,0,1)
 e("JNZ",13,0,0,"walk_31")
 a.mark("walk_31_end")
 e("LD_C",28,0,0,HC["KMAP_PTR_A"]); e("LD_MEM",29,28,0,0)
 e("LD_C",27,0,0,HC["KMAP_BIT_A"]); e("LD_MEM",30,27,0,0)
 e("SHL_R",31,HR["ONE"],30,0)
 e("LD_MEM",26,29,0,0); e("OR",26,26,31,0); e("ST_MEM",0,29,26,0)
 e("ADDI",30,0,0,1); e("LD_C",26,0,0,HC["BITS_256"])
 e("CMPLT",0,30,26,0); e("JT",0,0,0,"km_o_ok")
 e("MOV",30,HR["ZERO"],0,0); e("ADDI",29,0,0,1)
 a.mark("km_o_ok")
 e("ST_MEM",0,28,29,0); e("ST_MEM",0,27,30,0)
 e("ADDI",12,0,0,1)
 e("CMPLT",0,12,HR["K_REG"],0)
 e("JT",0,0,0,"outer_loop")
 e("HALT",3,0,0,0)
 def emit_h3(name,offs,ret_lbl):
  a.mark(name)
  e("ADDI",17,0,0,1)
  e("CMPLT",0,17,HR["H3_CAP"],0)
  e("JF",0,0,0,"halt_h3cap")
  for idx,(s,rg) in enumerate(zip(offs,(8,9,10))):
   e("CMPLT",0,rg,HR["DELTA"],0)
   nxt=f"{name}_n{idx}"
   e("JF",0,0,0,nxt)
   e("MOV",20,rg,0,0)
   e("MOV",19,HR["ZERO"],0,0)
   e("ADDI",19,0,0,s)
   e("CALL",0,0,0,"dp_hit")
   a.mark(nxt)
  e("JMP",0,0,0,ret_lbl)
 emit_h3("h3w_0",S31_G0,"ret_g0")
 emit_h3("h3w_1",S31_G1,"ret_g1")
 a.mark("halt_h3cap"); e("HALT",7,0,0,0)
 a.mark("dp_hit")
 e("MOV",25,20,0,0)
 e("AND",20,20,HR["MASK_TAG"],0)
 e("CMPEQ",0,14,HR["ZERO"],0)
 e("JT",0,0,0,"dp_insert")
 e("MOV",21,HR["K_REG"],0,0)
 e("MOV",31,14,0,0)
 a.mark("dp_scan_w")
 e("LD_MEM",22,21,0,0)
 for lane in range(5):
  e("MOV",30,22,0,0)
  if lane>0: e("SHR",30,0,0,lane*51)
  e("AND",30,30,HR["MASK_TAG"],0)
  e("CMPEQ",0,30,20,0)
  e("JT",0,0,0,"dp_match")
  e("SUBI",31,0,0,1)
  e("JNZ",31,0,0,f"dp_sc_n{lane}")
  e("JMP",0,0,0,"dp_insert")
  a.mark(f"dp_sc_n{lane}")
 e("ADDI",21,0,0,1)
 e("JMP",0,0,0,"dp_scan_w")
 a.mark("dp_insert")
 e("CMPLT",0,14,HR["MCAP"],0)
 e("JF",0,0,0,"halt_ov")
 e("SHL_R",30,20,16,0)
 e("LD_MEM",22,15,0,0)
 e("OR",22,22,30,0)
 e("ST_MEM",0,15,22,0)
 e("ADDI",14,0,0,1)
 e("ADDI",16,0,0,51)
 e("LD_C",26,0,0,HC["TAG_SHIFT_MAX"])
 e("CMPLT",0,26,16,0)
 e("JF",0,0,0,"dp_ins_km")
 e("MOV",16,HR["ZERO"],0,0)
 e("ADDI",15,0,0,1)
 a.mark("dp_ins_km")
 e("LD_C",28,0,0,HC["KMAP_PTR_A"]); e("LD_MEM",29,28,0,0)
 e("LD_C",27,0,0,HC["KMAP_BIT_A"]); e("LD_MEM",30,27,0,0)
 e("ADDI",30,0,0,1); e("LD_C",26,0,0,HC["BITS_256"])
 e("CMPLT",0,30,26,0); e("JT",0,0,0,"km_i_ok")
 e("MOV",30,HR["ZERO"],0,0); e("ADDI",29,0,0,1)
 a.mark("km_i_ok")
 e("ST_MEM",0,28,29,0); e("ST_MEM",0,27,30,0)
 a.mark("dp_ins_ret")
 e("RET",0,0,0,0)
 a.mark("halt_ov"); e("HALT",1,0,0,0)
 a.mark("dp_match")
 e("SUB",24,14,31,0)
 e("LD_C",21,0,0,HC["KMAP_BASE"])
 e("MOV",22,HR["ZERO"],0,0)
 e("MOV",23,HR["ZERO"],0,0)
 e("MOV",26,HR["ZERO"],0,0)
 a.mark("km_dec_l")
 e("LD_MEM",27,21,0,0)
 e("SHR_R",27,27,22,0)
 e("AND",27,27,HR["ONE"],0)
 e("CMPEQ",0,27,HR["ZERO"],0)
 e("JT",0,0,0,"km_is0")
 e("ADDI",23,0,0,1)
 e("JMP",0,0,0,"km_adv")
 a.mark("km_is0")
 e("CMPEQ",0,26,24,0)
 e("JT",0,0,0,"km_found")
 e("ADDI",26,0,0,1)
 a.mark("km_adv")
 e("ADDI",22,0,0,1)
 e("LD_C",27,0,0,HC["BITS_256"])
 e("CMPLT",0,22,27,0)
 e("JT",0,0,0,"km_dec_l")
 e("MOV",22,HR["ZERO"],0,0)
 e("ADDI",21,0,0,1)
 e("JMP",0,0,0,"km_dec_l")
 a.mark("km_found")
 e("MOV",22,HR["ZERO"],0,0)
 e("MOV",30,12,0,0)
 e("MOV",31,HR["G_BLKS"],0,0)
 e("MOV",29,HR["K_BITS"],0,0)
 a.mark("mul_t2")
 e("AND",24,30,HR["ONE"],0)
 e("CMPEQ",0,24,HR["ZERO"],0)
 e("JT",0,0,0,"mul_t2_sk")
 e("ADD",22,22,31,0)
 a.mark("mul_t2_sk")
 e("SHR",30,0,0,1)
 e("SHL",31,0,0,1)
 e("SUBI",29,0,0,1)
 e("JNZ",29,0,0,"mul_t2")
 e("SUB",30,HR["G_BLKS"],13,0)
 e("ADD",22,22,30,0)
 e("MOV",30,22,0,0)
 e("SHL",30,0,0,5)
 e("SUB",22,30,22,0)
 e("MOV",30,22,0,0)
 e("ADDI",30,0,0,31)
 e("SUB",18,HR["B_STEPS"],30,0)
 e("ADD",22,22,19,0)
 e("MOV",21,HR["ZERO"],0,0)
 e("MOV",30,23,0,0)
 e("MOV",31,HR["G_STEPS"],0,0)
 e("MOV",29,HR["K_BITS"],0,0)
 a.mark("mul_t1")
 e("AND",24,30,HR["ONE"],0)
 e("CMPEQ",0,24,HR["ZERO"],0)
 e("JT",0,0,0,"mul_t1_sk")
 e("ADD",21,21,31,0)
 a.mark("mul_t1_sk")
 e("SHR",30,0,0,1)
 e("SHL",31,0,0,1)
 e("SUBI",29,0,0,1)
 e("JNZ",29,0,0,"mul_t1")
 e("LD_MEM",0,23,0,0)
 e("MOV",29,HR["G_STEPS"],0,0)
 a.mark("s31_loop")
 e("CMPEQ",0,0,25,0)
 e("JT",0,0,0,"s31_found")
 e("SUBI",29,0,0,1)
 e("JNZ",29,0,0,"s31_adv")
 e("HALT",2,0,0,0)
 a.mark("s31_adv")
 e("CMPLT",0,HR["ZERO"],18,0)
 e("JF",0,0,0,"halt_budget")
 e("SUBI",18,0,0,1)
 e("CALL",0,0,0,"stsub")
 e("ADDI",21,0,0,1)
 e("JMP",0,0,0,"s31_loop")
 a.mark("halt_budget"); e("HALT",3,0,0,0)
 a.mark("s31_found")
 e("SUB",24,22,21,0)
 e("MOV",21,HR["ZERO"],0,0)
 e("MOV",30,HR["G_STEPS"],0,0)
 a.mark("div_lrec")
 e("CMPLT",0,24,30,0)
 e("JT",0,0,0,"div_done")
 e("SUB",24,24,30,0)
 e("ADDI",21,0,0,1)
 e("JMP",0,0,0,"div_lrec")
 a.mark("div_done")
 e("LD_C",22,0,0,HC["R32_CAP"])
 a.mark("s32_outer")
 e("LD_MEM",25,23,0,0)
 e("ADD",30,23,21,0)
 e("LD_MEM",26,30,0,0)
 e("MOV",29,24,0,0)
 a.mark("s32_inner")
 e("CMPEQ",0,29,HR["ZERO"],0)
 e("JT",0,0,0,"s32_cmp")
 e("CMPLT",0,HR["ZERO"],18,0)
 e("JF",0,0,0,"halt_budget")
 e("SUBI",18,0,0,1)
 a.mark("s32_step")
 emit_step(26,26)
 a.mark("s32_step_end")
 e("SUBI",29,0,0,1)
 e("JMP",0,0,0,"s32_inner")
 a.mark("s32_cmp")
 e("CMPEQ",0,25,26,0)
 e("JF",0,0,0,"s33_entry")
 e("CMPEQ",0,23,HR["ZERO"],0)
 e("JT",0,0,0,"halt_mu0")
 e("SUBI",23,0,0,1)
 e("SUBI",22,0,0,1)
 e("JNZ",22,0,0,"s32_outer")
 e("HALT",8,0,0,0)
 a.mark("halt_mu0"); e("HALT",4,0,0,0)
 a.mark("s33_entry")
 e("MOV",29,HR["G_STEPS"],0,0)
 a.mark("s33_loop")
 e("CMPLT",0,HR["ONE"],18,0)
 e("JF",0,0,0,"halt_budget")
 e("SUBI",18,0,0,2)
 e("MOV",27,25,0,0)
 e("MOV",28,26,0,0)
 e("MOV",0,25,0,0); e("CALL",0,0,0,"stsub"); e("MOV",25,0,0,0)
 e("MOV",0,26,0,0); e("CALL",0,0,0,"stsub"); e("MOV",26,0,0,0)
 e("CMPEQ",0,25,26,0)
 e("JT",0,0,0,"s34_verify")
 e("SUBI",29,0,0,1)
 e("JNZ",29,0,0,"s33_loop")
 e("HALT",6,0,0,0)
 a.mark("s34_verify")
 e("CMPEQ",0,27,28,0)
 e("JT",0,0,0,"halt_verify")
 e("MOV",20,27,0,0); e("CALL",0,0,0,"w_to_msg")
 e("MOV",25,21,0,0); e("MOV",26,22,0,0)
 e("MOV",20,28,0,0); e("CALL",0,0,0,"w_to_msg")
 e("MOV",27,21,0,0); e("MOV",28,22,0,0)
 e("CMPEQ",0,25,27,0)
 e("JF",0,0,0,"s34_dig")
 e("CMPEQ",0,26,28,0)
 e("JT",0,0,0,"halt_verify")
 a.mark("s34_dig")
 e("CMPLT",0,25,HR["P"],0); e("JF",0,0,0,"halt_verify")
 e("CMPLT",0,26,HR["P"],0); e("JF",0,0,0,"halt_verify")
 e("CMPLT",0,27,HR["P"],0); e("JF",0,0,0,"halt_verify")
 e("CMPLT",0,28,HR["P"],0); e("JF",0,0,0,"halt_verify")
 e("MOV",0,25,0,0); e("MOV",1,26,0,0); e("CALL",0,0,0,"ref_digest"); e("MOV",29,0,0,0)
 e("MOV",0,27,0,0); e("MOV",1,28,0,0); e("CALL",0,0,0,"ref_digest")
 e("CMPEQ",0,29,0,0)
 e("JF",0,0,0,"halt_verify")
 e("OUT",0,25,26,0)
 e("OUT",0,27,28,0)
 e("HALT",0,0,0,0)
 a.mark("halt_verify"); e("HALT",6,0,0,0)
 a.mark("stsub"); emit_step(0,0); e("RET",0,0,0,0)
 a.mark("pow_inv5")
 e("MOV",1,0,0,0); e("MOV",0,HR["ONE"],0,0)
 e("LD_C",2,0,0,HC["INV5"])
 a.mark("pi5_loop")
 e("CMPEQ",0,2,HR["ZERO"],0); e("JT",0,0,0,"pi5_done")
 e("AND",5,2,HR["ONE"],0); e("CMPEQ",0,5,HR["ZERO"],0); e("JT",0,0,0,"pi5_sq")
 e("FMUL",0,0,1,0)
 a.mark("pi5_sq")
 e("FMUL",1,1,1,0); e("SHR",2,0,0,1); e("JMP",0,0,0,"pi5_loop")
 a.mark("pi5_done"); e("RET",0,0,0,0)
 a.mark("w_to_msg")
 e("FSUB",0,20,HR["SHIFT"],0)
 e("FMUL",0,0,HR["C_OPT"],0)
 e("CALL",0,0,0,"pow_inv5"); e("MOV",6,0,0,0)
 e("FMUL",0,6,HR["DU"],0); e("FADD",0,0,HR["U0"],0)
 e("CALL",0,0,0,"pow_inv5")
 e("LD_C",1,0,0,rc_base+0); e("FSUB",21,0,1,0)
 e("FMUL",0,6,HR["DV"],0); e("FADD",0,0,HR["V0"],0)
 e("CALL",0,0,0,"pow_inv5")
 e("LD_C",1,0,0,rc_base+1); e("FSUB",22,0,1,0)
 e("RET",0,0,0,0)
 a.mark("ref_digest")
 e("LD_C",2,0,0,HC["CAP_IV"])
 for ri in range(len(RC)):
  rb=rc_base+ri*3
  e("LD_C",7,0,0,rb);   e("FADD",0,0,7,0)
  e("LD_C",7,0,0,rb+1); e("FADD",1,1,7,0)
  e("LD_C",7,0,0,rb+2); e("FADD",2,2,7,0)
  full=(ri<4 or ri>=4+ROUNDS)
  for col in (range(3) if full else range(1)):
   e("FMUL",6,col,col,0); e("FMUL",6,6,6,0); e("FMUL",col,6,col,0)
  for i in range(3):
   mb=mds_base+i*3
   e("LD_C",7,0,0,mb);   e("FMUL",3+i,0,7,0)
   e("LD_C",7,0,0,mb+1); e("FMUL",7,1,7,0); e("FADD",3+i,3+i,7,0)
   e("LD_C",7,0,0,mb+2); e("FMUL",7,2,7,0); e("FADD",3+i,3+i,7,0)
  e("MOV",0,3,0,0); e("MOV",1,4,0,0); e("MOV",2,5,0,0)
 e("LD_C",7,0,0,HC["WMASK"]); e("AND",0,0,7,0); e("RET",0,0,0,0)
 return a,rom,HC,HR,n_regs
def run_vm(dec_ins,rom,R,M,pc,max_ops=5000000,rand_fn=None,init_stack=None,stop_pcs=None):
 flag=False; stk=list(init_stack) if init_stack else []; ops=0; outs=[]; n=len(dec_ins)
 if rand_fn is None:
  def rand_fn(): return 0
 while ops<max_ops:
  if stop_pcs and pc in stop_pcs: return ("STOP",R,M,outs,ops,pc)
  if not 0<=pc<n: raise RuntimeError(f"bad pc {pc}")
  op,rd,rs1,rs2,im=dec_ins[pc]; ops+=OP_W[OP2I[op]]
  if op=="HALT": return (f"HALT:{rd}",R,M,outs,ops,pc)
  elif op=="JNZ":
   if R[rd]!=0: pc=im; continue
  elif op=="JT":
   if flag: pc=im; continue
  elif op=="JF":
   if not flag: pc=im; continue
  elif op=="JMP": pc=im; continue
  elif op=="CALL":
   assert len(stk)<4; stk.append(pc+1); pc=im; continue
  elif op=="RET": pc=stk.pop(); continue
  elif op=="LD_C": R[rd]=rom[im]
  elif op=="ADDI": R[rd]=(R[rd]+im)&M256
  elif op=="SUBI": R[rd]=(R[rd]-im)&M256
  elif op=="SHL": R[rd]=(R[rd]<<im)&M256
  elif op=="SHR": R[rd]=R[rd]>>im
  elif op=="RAND": R[rd]=rand_fn()&M256
  elif op=="MOV": R[rd]=R[rs1]
  elif op=="ADD": R[rd]=(R[rs1]+R[rs2])&M256
  elif op=="SUB": R[rd]=(R[rs1]-R[rs2])&M256
  elif op=="AND": R[rd]=R[rs1]&R[rs2]
  elif op=="OR": R[rd]=R[rs1]|R[rs2]
  elif op=="XOR": R[rd]=R[rs1]^R[rs2]
  elif op=="SHL_R": R[rd]=(R[rs1]<<(R[rs2]&255))&M256
  elif op=="SHR_R": R[rd]=R[rs1]>>(R[rs2]&255)
  elif op=="FADD": R[rd]=(R[rs1]+R[rs2])%P
  elif op=="FMUL": R[rd]=(R[rs1]*R[rs2])%P
  elif op=="FSUB": R[rd]=(R[rs1]-R[rs2])%P
  elif op=="CMPLT": flag=(R[rs1]<R[rs2])
  elif op=="CMPEQ": flag=(R[rs1]==R[rs2])
  elif op=="LD_MEM": R[rd]=M[R[rs1]]
  elif op=="ST_MEM": M[R[rs1]]=R[rs2]
  elif op=="OUT": outs.append((R[rs1],R[rs2]))
  else: raise RuntimeError(op)
  pc+=1
 return ("TIMEOUT",R,M,outs,ops,pc)
def run_w10_trail(req,S):
 ev=S["ev"]; OUT=S["OUT"]; w2m=S["w2m"]; MASK=(1<<10)-1; out=[]
 hits=0; tot_steps=0; dp16=0; lsb1=0; n_h=0
 for row in req["trials"]:
  ti=row["trial"]; seed=row["seed"]
  Wp=int.from_bytes(hashlib.sha256(seed.encode()).digest(),"big")%P
  seen={}; pair=None; steps=0
  for s in range(512):
   steps=s+1; nx=ev(Wp); h=((nx*OUT)%P)&MASK; n_h+=1
   if (h&15)==0: dp16+=1
   lsb1+=h&1
   if h in seen and seen[h]!=Wp:
    nka,rhoa=w2m(seen[h]); nkb,rhob=w2m(Wp)
    if (nka,rhoa)!=(nkb,rhob):
     assert ref_digest(nka,rhoa)&MASK==ref_digest(nkb,rhob)&MASK==h
     pair=((nka.to_bytes(32,"little")+rhoa.to_bytes(32,"little")).hex(),
           (nkb.to_bytes(32,"little")+rhob.to_bytes(32,"little")).hex())
     break
   seen[h]=Wp; Wp=nx
  if pair is None: out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None})
  else:
   hits+=1; tot_steps+=steps
   rec={"trial":ti,"message_a_hex":pair[0],"message_b_hex":pair[1]}
   if ti<3: rec["observations"]={"steps":steps,"step_ops":S["step_ops"],"n_fmul":S["n_fmul"],"n_fadd":S["n_fadd"]}
   out.append(rec)
 if out:
  obs=dict(out[-1].get("observations",{}))
  obs.update({"w10_trials":len(out),"w10_hits":hits,"w10_total_steps":tot_steps,
              "w10_mean_steps_x100":(tot_steps*100//hits) if hits else 0,
              "w10_bday_exp_x100":4011,"w10_hash_evals":n_h,
              "w10_dp16_hits":dp16,"w10_dp16_exp_x100":(n_h*100+8)//16,
              "w10_lsb_ones":lsb1,"w10_lsb_exp_x100":n_h*50})
  out[-1]["observations"]=obs
 return {"schema_version":1,"trials":out}
def run_w8_vm(req,S):
 fp=dict(K=14336,G=100,g_b=100,B=14336*3100,MCAP=20,n_tagw=4,n_kmap=57,DELTA=1<<144,MASK_AND=1<<145,
         H3_CAP=10,R32_CAP=10,tag_bits=51,k_bits=14)
 fa1=AsmCount(); build_vm(S,fp,fa1)
 fa2=AsmStream(fa1.lbl,fa1.pc); _,from_,fhc,fhr,fnr=build_vm(S,fp,fa2)
 assert fa2.pc==fa1.pc; flbl=fa1.lbl; n_fws=fa1.pc
 assert flbl["walk_31_end"]-flbl["walk_31"]==31*S["step_ops"]+10
 assert flbl["h3w_1"]-flbl["h3w_0"]==22
 assert flbl["halt_h3cap"]-flbl["h3w_1"]==22
 MASK=255
 n_tw_t=max(320,_p0_mem_need(len(S["cs"]),ROUNDS))
 n_km_t=(16+n_tw_t*5+255)//256
 tp=dict(K=16,G=31,g_b=1,B=496,MCAP=n_tw_t*5,n_tagw=n_tw_t,n_kmap=n_km_t,DELTA=256,MASK_AND=512,
         H3_CAP=2000,R32_CAP=64,tag_bits=51,k_bits=6,WMASK=MASK,WMODE=1)
 ta,trom,thc,thr,tnr=build_vm(S,tp); td=[dec(w) for w in ta.asm()]; tlbl=ta.lbl
 ops_t=[OP2I[x[0]] for x in td]; rds_t=[x[1] for x in td]
 rs1_t=[x[2] for x in td]; rs2_t=[x[3] for x in td]; ims_t=[x[4] for x in td]
 slen=S["step_ops"]+3
 io_d={0:(0,8),1:(8,9),2:(9,0),3:(0,10),4:(10,0),8:(0,8),9:(8,0),12:(0,9),13:(9,0),18:(0,10),19:(10,0)}
 step_map={}; cur=tlbl["walk_31"]
 for s in range(31):
  ir,or_=io_d.get(s,(0,0)); step_map[cur]=(ir,or_,cur+slen); cur+=slen
  if s in (3,18): cur+=4
 assert cur+2==tlbl["walk_31_end"]
 step_map[tlbl["stsub"]]=(0,0,-1)
 step_map[tlbl["s32_step"]]=(26,26,tlbl["s32_step_end"])
 pi5_pc=tlbl["pow_inv5"]; rdig_pc=tlbl["ref_digest"]
 ledger_max=50000000; out=[]; ok_h0=0; max_vm_ops=0; p0_entry_ops=0; p0_exit=0
 base_R=[0]*tnr
 for i,v in enumerate(S["cs"]): base_R[CBASE+i]=v
 for nm,val in [("ZERO",0),("ONE",1),("P",P),("MASK_AND",tp["MASK_AND"]),("DELTA",tp["DELTA"]),
                ("H3_CAP",tp["H3_CAP"]),("K_REG",tp["K"]),("MCAP",tp["MCAP"]),
                ("MASK_ENTRY",(1<<64)-1),("MASK_TAG",(1<<tp["tag_bits"])-1),
                ("MASK_K",(1<<tp["k_bits"])-1),("K_BITS",tp["k_bits"]),
                ("M1_SHIFT",192),("G_BLKS",tp["g_b"]),("G_STEPS",tp["G"]),("B_STEPS",tp["B"]),
                ("SHIFT",S["shift"]),("C_OPT",S["c_opt"]),("DU",S["du"]),("U0",S["U0"]),
                ("DV",S["dv"]),("V0",S["V0"]),("OUT_SCALE",S["OUT"])]:
  base_R[thr[nm]]=val
 ev=S["ev"]; OUT=S["OUT"]
 def _run_toy(start_pc,R,M,rand_w,fast_mode):
  flag=False; stk=[]; ops=0; outs=[]; pc=start_pc
  _ops=ops_t; _rds=rds_t; _rs1=rs1_t; _rs2=rs2_t; _ims=ims_t; _rom=trom; _P=P; _M256=M256
  _sm=step_map; _ev=ev; _out=OUT; _slen=slen; _pi5=pi5_pc; _rdig=rdig_pc; _inv5=INV5
  while ops<ledger_max:
   if fast_mode:
    if pc in _sm:
     ir,or_,npc=_sm[pc]; R[or_]=((_ev(R[ir])*_out)%_P)&255
     ops+=_slen; pc=stk.pop() if npc<0 else npc; continue
    if pc==_pi5: R[0]=pow(R[0],_inv5,_P); ops+=2600; pc=stk.pop(); continue
    if pc==_rdig: R[0]=ref_digest(R[0],R[1])&255; ops+=2600; pc=stk.pop(); continue
   op=_ops[pc]; ops+=OP_W[op]
   if op==22: R[_rds[pc]]=(R[_rs1[pc]]*R[_rs2[pc]])%_P
   elif op==21: R[_rds[pc]]=(R[_rs1[pc]]+R[_rs2[pc]])%_P
   elif op==13: R[_rds[pc]]=R[_rs1[pc]]
   elif op==8: R[_rds[pc]]=(R[_rds[pc]]+_ims[pc])&_M256
   elif op==25: flag=(R[_rs1[pc]]==R[_rs2[pc]])
   elif op==24: flag=(R[_rs1[pc]]<R[_rs2[pc]])
   elif op==2:
    if flag: pc=_ims[pc]; continue
   elif op==3:
    if not flag: pc=_ims[pc]; continue
   elif op==4: pc=_ims[pc]; continue
   elif op==1:
    if R[_rds[pc]]!=0: pc=_ims[pc]; continue
   elif op==7: R[_rds[pc]]=_rom[_ims[pc]]
   elif op==26: R[_rds[pc]]=M[R[_rs1[pc]]]
   elif op==27: M[R[_rs1[pc]]]=R[_rs2[pc]]
   elif op==9: R[_rds[pc]]=(R[_rds[pc]]-_ims[pc])&_M256
   elif op==16: R[_rds[pc]]=R[_rs1[pc]]&R[_rs2[pc]]
   elif op==11: R[_rds[pc]]=R[_rds[pc]]>>_ims[pc]
   elif op==10: R[_rds[pc]]=(R[_rds[pc]]<<_ims[pc])&_M256
   elif op==5: stk.append(pc+1); pc=_ims[pc]; continue
   elif op==6: pc=stk.pop(); continue
   elif op==14: R[_rds[pc]]=(R[_rs1[pc]]+R[_rs2[pc]])&_M256
   elif op==15: R[_rds[pc]]=(R[_rs1[pc]]-R[_rs2[pc]])&_M256
   elif op==17: R[_rds[pc]]=R[_rs1[pc]]|R[_rs2[pc]]
   elif op==18: R[_rds[pc]]=R[_rs1[pc]]^R[_rs2[pc]]
   elif op==19: R[_rds[pc]]=(R[_rs1[pc]]<<(R[_rs2[pc]]&255))&_M256
   elif op==20: R[_rds[pc]]=R[_rs1[pc]]>>(R[_rs2[pc]]&255)
   elif op==23: R[_rds[pc]]=(R[_rs1[pc]]-R[_rs2[pc]])%_P
   elif op==12: R[_rds[pc]]=rand_w
   elif op==28: outs.append((R[_rs1[pc]],R[_rs2[pc]]))
   elif op==0: return _rds[pc],outs,ops
   pc+=1
  return 99,outs,ops
 n_unhook=8
 for row in req["trials"]:
  ti=row["trial"]; seed=row["seed"]
  Wp0=int.from_bytes(hashlib.sha256(seed.encode()).digest(),"big")%P
  M_z=[0]*(tp["K"]+tp["n_tagw"]+tp["n_kmap"]+4)
  if ti==0:
   code,outs,ops=_run_toy(tlbl["entry"],[0]*tnr,M_z,Wp0,False)
   p0_entry_ops=ops; p0_exit=code
  else:
   R_t=base_R.copy(); R_t[0]=Wp0
   code,outs,ops=_run_toy(tlbl["p0_init"],R_t,M_z,Wp0,ti>=n_unhook)
  assert ops<=ledger_max and code in (0,1,2,3,4,7,8),f"ti={ti} code={code} ops={ops}"
  if ops>max_vm_ops: max_vm_ops=ops
  if code==0:
   assert len(outs)==2
   (nka,rhoa),(nkb,rhob)=outs
   assert (nka,rhoa)!=(nkb,rhob) and 0<=nka<P and 0<=rhoa<P and 0<=nkb<P and 0<=rhob<P
   assert ref_digest(nka,rhoa)&MASK==ref_digest(nkb,rhob)&MASK
   ok_h0+=1
   rec={"trial":ti,"message_a_hex":(nka.to_bytes(32,"little")+rhoa.to_bytes(32,"little")).hex(),
         "message_b_hex":(nkb.to_bytes(32,"little")+rhob.to_bytes(32,"little")).hex()}
  else:
   rec={"trial":ti,"message_a_hex":None,"message_b_hex":None}
  if ti==0:
   rec["observations"]={"full_vm_words":n_fws,"full_rom_words":len(from_),"full_regs":fnr,
                        "vm_h0_count":ok_h0,"p0_entry_ops":p0_entry_ops,"p0_exit_code":p0_exit,
                        "max_vm_ops":max_vm_ops,"ledger_max":ledger_max,"parity_trials":len(req["trials"]),
                        "unhooked_trials":n_unhook,"fused_rom_alu_ops":0,"zero_boot_mem":1}
  out.append(rec)
 if out:
  out[-1]["observations"]={"vm_h0_total":ok_h0,"max_vm_ops_total":max_vm_ops,"ledger_max":ledger_max}
 return {"schema_version":1,"trials":out}
def main():
 req=json.loads(sys.stdin.read()); S=derive()
 eid=req.get("experiment_id","")
 if eid=="trail-w10-exact-walk" or req.get("event",{}).get("mask_hex","").startswith("ff03"):
  res=run_w10_trail(req,S)
 else:
  res=run_w8_vm(req,S)
 sys.stdout.write(json.dumps(res,separators=(",",":"),sort_keys=True))
if __name__=="__main__": main()
