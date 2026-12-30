#!/usr/bin/env python3
"""Orchard Poseidon r=55 replay-bound experiments (trail-w14-exact-walk & machine-w10-listing-check)."""
import hashlib,json,math,sys
ROUNDS=55
RC_JSON='[["360d7470611e473d353f628f76d110f34e71162f31003b7057538c2596426303","2bab94d7ae222d135dc3c6c5febfaa314908ac2f12ebe06fbdb74213bf63188b","150c93fef652fb1c2bf03e1a29aa871fef77e7d736766c5d0939d92753cc5dc8"],["3270661e68928b3a955d55db56dc57c103cc0a60141e894e14259dce537782b2","73f116f04122e25a0b7afe4e2057299b407c370f2b5a1ccce9fb9ffc345afb3","2a32ec5c4ee5b1837affd09c1f53f5fd55c9cd2061ae93ca8ebad76fc71554d8"],["270326ee039df19e651e2cfc740628ca634d24fc6e2559f22d8ccbe292efeead","27c6642ac633bc66dc100fe7fcfa54918af895bce012f182a068fc37c182e274","1bdfd8b01401c70ad27f57396989129d710e1fb6ab976a459ca18682e26d7ff9"],["162a14c62f9a89b814b9d6a9c84dd678f4f6fb3f9054d373c832d824261a35ea","2d193e0f76de586b2af6f79e3127feeaac0a1fc71e2cf0c0f79824667b5b6bec","44ca3cc4a85d73b81696ef1104e674f4feff82984990ff85d0bf58dc8a4aa94"],["1cbaf2b371dac6a81d0453416d3e235cb8d9e2d4f314f46f6198785f0cd6b9af","1d5b2777692c205b0e6c49d061b6b5f4293c4ab038fdbbdc343e07610f3fede5","2e9bdbba3dd34bffaa30535bdd749a7e06a9adb0c1e6f962f60e971b8d73b04f"],["2de11886b18011ca8bd5bae36969299fde40fbe26d047b05035a13661f22418b","2e07de1780b8a70d0d5b4a3f1841dcd82ab9395c449be947bc998884ba96a721","f69f1854d20ca0cbbdb63dbd52dad16250440a99d6b8af3825e4c2bb74925ca"],["2eb1b25417fe17670d135dc639fb09a46ce5113507f96de9816c059422dc705e","115cd0a0643cfb988c24cb44c3fab48aff36c661d26cc42db8b1bdf4953bd82c","26ca293f7b2c462d066d7378b999868bbb57ddf14e0f958ade801612311d04cd"],["17bf1b93c4c7e01a2a830aa162412cd90f160bf9f71e967ff5209d14b24820ca","35b41a7ac4f3c571a24f8456369c85dfe03c0354bd8cfd3805c86f2e7dc293c5","3b1480080523c439435927994849bea964e14d3beb2dddde72ac156af435d09e"],["2cc6810031dc1b0d4950856dc907d57508e286442a2d3eb2271618d874b14c6d","25bdbbeda1bde8c1059618e2afd2ef999e517aa93b78341d91f318c09f0cb566","392a4a8758e06ee8b95f33c25dde8ac02a5ed0a27b61926cc6313487073f7f7b"],["272a55878a08442b9aa6111f4de009485e6a6fd15db89365e7bbcef02eb5866c","2d5b308b0cf02cdfefa13c4e60e26239a6ebba011694dd129b925b3c5b21e0e2","16549fc6af2f3b72dd5d293d72e2e5f244dff42f18b46c56ef38c57c311673ac"],["1b10bb7a82afce39fa69c3a2ad52f76d76398265344203119b7126d9b46860df","f1e7505ebd91d2fc79c2df7dc98a3bed1b36968ba0405c090d27f6a00b7dfc8","2f313faf0d3f6187537a7497a3b43f46797fd6e3f18eb1caff457756b819bb20"],["3a5cbb6de450b481fa3ca61c0ed15bc55cad11ebf0f7ceb8f0bc3e732ecb26f6","3dab54bc9bef688dd92086e253b439d651baa6e20f892b62865527cbca915982","6dbfb42b979884de280d31670123f744c24b33b410fefd4368045acf2b71ae3"],["68d6b4608aae810c6f039ea1973a63eb8d2de72e3d2c9eca7fc32d22f18b9d3","366ebfafa3ad381c0ee258c9b8fdfccdb868a7d7e1f1f69a2b5dfcc5572555df","39678f65512f1ee404db3024f41d3f567ef66d89d044d022e6bc229e95bc76b1"],["21668f016a8063c0d58b7750a3bc2fe1cf82c25f99dc01a4e534c88fe53d85fe","39d00994a8a5046a1bc749363e98a768e34dea56439fe1954bef429bc5331608","1f9dbdc3f84312636b203bbe12fb3425b163d41605d39f99770c956f60d881b3"],["27745a9cddfad95e5f17b9e0ee0cab6be0bc829fe5e66c69794a9f7c336eab2","1cec0803c504b635788d695c61e932122fa43fe20a45c78d52025657abd8aee0","123523d75e9fabc172077448ef87cc6eed5082c8dbf31365d3872a9559a03a73"],["1723d1452c9cf02df419b848e5d694bf27feba35975ee7e5001779e3a1d357f4","1739d180a16010bdfcc0573d7e61369421c3f776f572836d9dab1ee4dcf96622","2d4e6354da9cc554acce32391794b627fafa96fbeb0ab89370290452042d048d"],["153ee6142e535e334a869553c9d007f88f3bd43f99260621670bcf6f8b485dcd","c45bfd3a69aaa65635ef7e7a430b486968ad4424af83700d258d2e2b7782172","adfd53b256a6957f2d56aec831446006897ac0a8ffa5ff10e5633d251f73307"],["315d2ac8ebdbac3c8cd1726b7cbab8ee3f87b28f1c1be4bdac9d36a8b7516d63","1b8472712d02eef4cfaec23d2b16883fc9bb60d1f6959879299ce44ea423d8e1","3c1cd07efda6ff24bd0b70fa2255eb6f367d2c54e36928c9c4a5404198adf70c"],["136052d26bb3d373687f4e51b2e1dcd34a16073f738f7e0cbbe523aef9ab107a","16c96beef6a0a848c1bdd859a1232a1d7b3cfbb873032681676c36c24ef967dd","284b38c57ff65c262ab7fed8f499a9fb012387bab4f1662d067eec7f2d6340c4"],["c5993d175e81f6639e242198897d17cfc06772c1c0411a6af1dff204c922f86","3bf7a3f7bd043dafcda655d1ba9c8f9f24887ad48e17759bbf53f67b1f87b15","3188fe4ee9f9fafbb0cf999567f00e734c8f9cbe69f0e8279b5cd09e36d8be62"],["171f528ccf6584375a39768c480d61e13af5bf77c1c42652afea99a2ec6c595a","12f4175c4ab45afc196e41859b35ef88812c3286ee7000675a0563b9b8e9f1d5","3a509e155cb7ebfd8f8fdcf800a9ac697e23e1aabe96cfab0e74d4d369118b79"],["10f2a685df4a27c81a89920e2504c3b3984bc8f2e4c1b69e98712c65678cfd30","9e5f49790c8a0e21d8d93d54ab91a0e54573c9333c56321e8a16728cc9d4918","352d69bed80ee3e52bf35705d9f84a3442d17ed6ee0fab7e609a740347cf5fea"],["58ee73ba9f3f293491562faf2b190d3c634debd281b76a63a758af6fa84e0e8","232f99cc911eddd9cd0f1fc55b1a3250092cb92119bc76be621a132510a43904","201beed7b8f3ab8186c22c6c5d4869f0f9efd52ca6bc2961c3b97c1e301bc213"],["1376dce6580030c6a1c9291d58602f5129388842744a1210bf6b3431ba94e9bc","1793199e6fd6ba342b3356c38238f761072ba8b02d92e7226454843c5486d7b3","22de7a7488dcc7359fee9c20c87a67df3c66160dc62aacac06a3f1d3b433311b"],["3514d5e9066bb160df8ff37fe2d8edf8dbe0b77fae77e1d030d6e3fd516b47a8","30cd3006931ad636f919a00dabbf5fa5ff453d6f900f144a19377427137a81c7","253d1a5c5293412741f81a5cf613c8df8f9e4b2cae2ebb515b6a74220692b506"],["35b461c02d79d19a35e9613e7f5fe92851b3a59c990fafc73f666cb86a48e8e","23a9928079d175bd5bc00eedd56b93e092b1283c2d5fccde7cfbf86a3aa04780","13a7785ae134ea92f1594a0763c611abb5e2ea3436eef957f1e4ccd73fa00a82"],["39fce308b7d43c574962ae3c0da17e313889c57863446d88bbf04f5252de4279","1aae18833f8e1d3ac0fdf01662f60d22bef00a08c6ed38d23b57e34489b53fad","1a761ce82400af018b2e80c064fd83ed27c1b3fd8f85d8a855513e033398513f"],["275a03e45adda7c316dd1a87ca22e1ccdcf6af2830a502875244ca749b73e481","2e5a10f08b5ab8bbeb08e47e5feabcf807e561453fc5648b58a253cfb6a95786","1459cb8587208473b84e9c333b2932f1c141a5b6d594bec4e033d82cefe78ce3"],["193ae5921d78b5de7b92ce810e14a40052f9332fbffcfbbd5cec7e7b338fbe1b","3097898a5d0011a489111fb2c4660281374384f4a072820560224be67248e82c","378d97bf8c864ae7571782fd96ce54b41979b2d1c465b4d9549980de862930f5"],["2eb04ea7c01d97ec88136287ce376b08dbc7f5cb4609342137ea32a971d17884","36425347ea03f6412302a1c22e49baec861cbda476804e6cead3726f1af2e7b0","26b72df47408ad42cc996cd85c98a1d83f5b5ca5a19a9701ecd627e59590d09e"],["130180e44e2924db1f05636c610b89aade01212ee4588f8959bece31f0a31e95","219e97737d3979ba73275acaed5f579cdf7793cc89e5b52f9ea8e7bc79263550","3cdb93598a5ca5283461363f81c489a23b0672dd7d42cbb49c12635df251d153"],["e59e6f332d7ed3720724b927a0ca81c4ad0447045a7c5aa2861ce16f219d5a9","1b064342d51a42753d7369467222697a172cc07b9d33fbf943b0a3fcff2036bd","30b82a998cbd8e8a2f363c55b2882e0b78fa9fb9171221b73eb310228a0e5f6c"],["23e4ab37183acba463df7a76e858a4aa8ad71ea715be0573e46f6d4298740107","2795d5c5fa4280225d33094e0beda75bacfe14640de044f2fca995e2b59914a1","3001ca401e89601cd765f26dd03f4c45a6687c3df16c8fe4c26d909dee8b53c0"],["72e45cc676b08ef7bf86e89280827fe84b5bebae4e501de7fea6bdf3471380","13de705484874bb5e2abe4c518ce599eb64829e2d40e41bdd0c54ddeb26b86c0","408a9fcf9d61abf315950f1211defe882bb18e5af1b05bb38915b432a9959a5"],["2780b9e75b55676ebb4e4a1400ccd2c4ae4d23b0b41be9a834070cbee26886a0","3a570d4d7c4e7ac3f80333ec85634ac9dc4d8fbefe24405a9405592098b4056f","c13cca7cb1f9d2cf347c247fcf09294e2cc1507bebdcc6278d2b247899520b4"],["14f59baa03cd0ca4d2614a197c6b794b0b50bb2eb82df74d2e8c88f7707470e0","307defee925dfb436f546e1704c39c60a51d54ede66167f5be52476e0a16f3be","1960cd511a91e0607a07e7674b5a2621661106836adfe5e7380b67d80473dce3"],["2301ef9c63ea84c5ca2ad0fb56672500b8ee335d88284cbe15aaf1f7712589dd","29a5a47da79a488d10f4cd52be97f6bc86182d1b4246b585e68478c4d6027a9","32d7b16a7f11cc962360d17d890e55cbf97fe46b6a9254282cc4f962eaae2260"],["26703e48c03b81ca18e857a98d498cf7a5f2404cd7b35eb0c0cab915d5363d9f","48682a35b3265bc88ac8d25a24603f1f44388bd6b89221ef691123ae112b928","6b1390441fa7030d72cddc6cf06b50791d6e1715164775e3ab7defcb8d803e2"],["31aa0eeb868c626d1689426dce05fcd843b360f6386a86d7bcd795414a6e2e86","239464f75bf7b6af057abad3764c104b90efd8f41b2078b2ed77f5d576b99cc3","a64d4c04fd426bda45e19ed813a54aba5cc47c59654b2a7b2cb487307c1cecf"],["21fbbdbb73670734576a4ad259860fb1777c7a921a062e9d1f7315322f658735","31b86f3cf01705d4d9371ca2eb95acf35b86d29463d31564674324003fc52146","2bfde53354377c9105ef1736d09056f613541d65157ee1ce7045f48aa4eb4f6f"],["1233ca936ec24671d558f36e65f8eca7f4d5239c11d0eafa5a13a58d20011e2f","27d452a43ac7dea2c437846d8e0b2b30878058d0234a576f6e70af0a7a924b3a","2699dba82184e413e816ea8da493e0fa6a30641a1c3d87b2a02576b94392f980"],["36c722f0efcc8803c3988baee42e4b10f18584664f8cab49608c6f7a61b56e55","2b3ff48861e339b08b0f2ec89ccaa3785c38899a7b5a8336e49ac170dbb7fcd","b70d061d58d8a7f60162f4427bc657b6fc3ff4c49eb59ada8c5ae03ad98e405"],["3fc2a13f127f96a4f8753adeb9d7cee2ad3de8be46ed96932e06cc4af33b0a06","c41a6e48dd23a511bd63434ac8c419f00cb3d621e171d80c12080ac117ee15f","2de8072a6bd86884ed4476537169084e72aaad7e4e75339d9685213e9692f5e1"],["3557a8f7b38a17f9d3496a3d9fe05ecb81cf735cc9c39c00ad01184567b027c","b5f59552f498735ee976d34282f1a37060f43363d818e5445bcb5ac00826abc","e2923a5fee7b878fedbb18570dc7300f5d646e57507e5482f2909e17e22b0df"],["1d785005a7a00592c787be97020a7fddcf1cb37c3b032af6f71eed73f15b3326","1ad772c273d9c6df0ba5fedcb8f25bd2a590b88a3b0602940acfbfb223f8f00d","27bd64785fcbd2aa78f3275c278234b810510eb61f0672dc1ce13d60f2f5031"],["20800f441b4a0526ce6f8ffea1031b6de224313469457b8e8337f5e07923a853","3d5ad61d7b65f9386eea2cd49f4312b436cdc8eed662ad37a33d7bed89a4408a","13338bc351fc46dd02c5f91be4dd8e3d1df96cc03ea4b26d3bbbae94cc195284"],["25e52be507c92760b87db1e2af3ea923646c49f9b46cbf19c5271c297852819e","1c492d64c157aaa471096d8b1b983c98a34c83a3485c6b2d5c380ab701b52ea9","c5b801579992718f4e6c5e7a573f592d43487bc288df682a20c0b3da0da4ca3"],["1090b1b4d2bebe7a68695c0cd7cbf43d584e9e62a7f9554e7ea33c93e40833cf","33e38018a801387a68f5ce5cbed19cad1b218e35ecf2328ee383e1ec3baa8d69","1654af18772b2da5eef8d83d0e876bac5f4a02d28729e3aeb76b0b3d787ee953"],["1678be3cc9c6799344742de88c5ab0d5bb0893870367ec6cef7ce6a013265477","3780bd1e01f34c227ff9c6be546e928adaf1818355b13b4faf5d47893348f766","1e83d6315c9f125b0786018e7cb772675d11e69aa6c0b98ca12380320d7cc1de"],["354afd0a2f9d0b26160b41552f2931c8c486894d76e0c33b1799603e855ce731","cd6d29f166eadc2d8affa62905c5a560b00dbe1faced078b997ee06be1bff3","1d6219352768e3aedbe0e3d7cdbc66efc60d01973f18305708d0641917082f2c"],["146336e25db5181de48d2370d7d1a142afe3ca1db8d4f529fa08dd9806387577","5d8e085fd72ee997a21163e2e43df022e54b49c13d907a901d3ce84de0ad4","364e97c7a38932270dd5e61c8a4e86426f8ebc1d2296021a1c36f31341964484"],["1189910671bc16b561c6fff15346878fa97ec80ad307a52d7a00c03d2e0baaa","162a7c80f4d2d12e5229dfaa01231a454c0f7e001df490aa63fd8ac57a95ca8c","2a0d6c09576666bb2604e4afb09f8603caff31b4fda3212432e69efb22f40b96"],["978e5c51e1e5649e16a4d603d5a808ef444d10d63a74e2cc0a0180f8cbfc0d2","1bdcee3aaca9cd25ebe19bbdce25101105087d903bdacfd103f4460ebc351b6e","1862cccb70b5b885e49479140b1944fd0c947321e0075e3ff61964bf3ade7670"],["1f3e91d863c16922bc26cc883a1987e139ee99c1cc6e5ddac3267da6e94adc50","1af47a48a6016a49ef5c08f8478f663afa661465c656ad990f85b4ac2c367406","3c8ee901956e3d3f009d57338c6935051c3698b0a2e3da100eabcd87e7d01b15"],["1660a8cde7fec55368d0b024f591b520e10ce2b7069f4dbd8b94772189673476","f6d991929d5e4e71303936334dd11323963c2c1f5586e2f9d8d0f67fdaa79d5","2b9cea1921cd9f6cc625eaaab52b4dc4e7fda770712f3437a433091e1ce2d3a"],["14a323b99b900331214f7c6784acb565d8caf468976f04723797b2d8376043b3","190476b580cb9277ec01ea79642d5760718b7fbc7788af78347fef2c00f0953a","90a3a9d869d2eefa42463d30b442b6f9660902b60087651ff4e7e6fb268dfd7"],["3877a955863675670dbe8fd2270a6795e365001304f9a11ef983387ea0456203","2d894691240fe9535df39a2cc63ddc0a60118c53a218135239c0af0fe01f4a06","21b9c18292bdbc597ef71780201661895914e855eeb44aa11aca9eaf9bba9850"],["2fe76be7cff723e2505a05f2a6ae834c272e1cc6c36a296833f509a74ad9d39b","187aa448f391e3ca929981d7cfce253bd15bff840ddae8a50df9fa97277fa8b4","b7083ad751707bf007ab3aa3617f422663ccf7b2ffe4b5ef0c66af5ffc73736"],["30ddbb470493f163bc4ca9902c52acb1975b962f6cb8e0b2f9b20f1fbd49791","3130fbaffb5aa82a950b0ab18d3546df8fb8ab9d60ea17b23a1c62ca8fbf2525","337f544707c430f04f74d74bac2ee45715ce2ead2fcd051e43a876180dc382e0"],["1f697cac4d07feb710f1cc6df8b4bcd760414abe362d01c977c5b024848371ae","267a750fe5d7cfbc26e6c851fbd572a63145c478063109d6786add244aa0ef29","c91feab4a43193a678c9996d9a472c8af285fa82ce4fae5180e2b4d3e756f65"],["1745569a0a3e30142186c3038ea05e697e3b83af4a4ba3ba79c47c573ac410f7","29863d546e7e7c0deca5120778a56711fdff66c6f3b5ffe11e0388522696191f","1148d6ab2bd00192bf06bae49ef853f6a79a03df833994c62f225e6366bfe390"],["2e0e121b0f3dfefe18b1499060da366f745f45d350d41d4f4f6331a8b265d15","d0aa46e76a6a278b89ef73a40a2b274690401736d44a653078ae6aa151054b7","13943675b04aa986eee545f3fa6d3d08392dde710f1f06db9a4d532c7b6e0958"],["2901ec61942d34aad97a11d63088f5d9c9f2b3257530dafe961fc818dcbb66b5","20204a2105d22e7ef431d54434a3e0cf22ffa2a2af9fa3e3fdf544b963d1fdc7","3a8a628295121d5c5c1e3e9e27a571c3a004abe8e01528c41211b9e2190d6852"]]'
MDS_JSON='[["ab5e5b874a68de7b3d59fbdc8c9ead497d7a0ab23850b56323f2486d7e11b63","31916628e58a5abb293f0f0d886c7954240d4a7cbf7357368eca5596e996ab5e","7c045d5f5e9e5a6d803952bbb364fdfa0a3b71a5fb1573519d1cf25d8e8345d"],["233162630ebf9ed7f8e24f66822c2d9f3a0a464048bd770ad049cdc8d085167c","25cae2599892a8b0b36664548d60957d78f8365c85bbab07402270113e047a2e","22f5b5e1e6081c9774938717989a19579aad3d8262efd83ff84d806f685f747a"],["2e29dd59c64b1037f333aa91c383346421680eabc56bc15dfee7a9944f84dbe4","1d1aab4ec1cd678892d15e7dceef1665cbeaf48b3a0624c3c771effa43263664","3bf763086a18936451e0cbead65516b975872c39b59a31f615639415f6e85ef1"]]'
P=0x40000000000000000000000000000000224698fc094cf91b992d30ed00000001
INV5=pow(5,-1,P-1)
M256=(1<<256)-1
S31=(1,2,4,9,13,19)
S31_G0=(1,2,4)
S31_G1=(9,13,19)
V_DS=31
K_DS=6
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
  if v not in cm: cm[v]=len(cs); cs.append(v)
  return cm[v]
 # Emit exact 134+12*ROUNDS step op stream: (op, dst, src1, src2_or_cidx)
 # Register convention inside step: in_reg -> out_reg; scratch: R1..R7
 def make_step_ops(in_reg,out_reg):
  ops=[]
  def ma(acc,x,v):
   ci=ac(v)
   if ci<0: ops.append(("FADD",acc,acc,x))
   else: ops.append(("FMUL_C",7,x,ci)); ops.append(("FADD",acc,acc,7))
  def sbox(d,s):
   ops.append(("FMUL",7,s,s)); ops.append(("FMUL",7,7,7)); ops.append(("FMUL",d,7,s))
  # Round 2: t0=Wp^5, t1=(Wp+r2o1)^5, t2=(Wp+r2o2)^5
  sbox(3,in_reg)
  ops.append(("FADD_C",6,in_reg,ac(r2o1))); sbox(4,6)
  ops.append(("FADD_C",6,in_reg,ac(r2o2))); sbox(5,6)
  # M2p (cc=(0,0,2)): y0=t0+m01*t1+m02*t2, y1=t0+m11*t1+m12*t2, y2=t2+m20*t0+m21*t1
  def mm3(Mt):
   c01,c02=ac(Mt[0][1]),ac(Mt[0][2]); c11,c12=ac(Mt[1][1]),ac(Mt[1][2]); c20,c21=ac(Mt[2][0]),ac(Mt[2][1])
   if c01<0: ops.append(("FADD",0,3,4))
   else: ops.append(("FMUL_C",7,4,c01)); ops.append(("FADD",0,3,7))
   ma(0,5,Mt[0][2])
   if c11<0: ops.append(("FADD",1,3,4))
   else: ops.append(("FMUL_C",7,4,c11)); ops.append(("FADD",1,3,7))
   ma(1,5,Mt[1][2])
   if c20<0: ops.append(("FADD",2,5,3))
   else: ops.append(("FMUL_C",7,3,c20)); ops.append(("FADD",2,5,7))
   ma(2,4,Mt[2][1])
  mm3(M2p)
  # Round 3
  ops.append(("FADD_C",6,0,ac(rc3p[0]))); sbox(3,6)
  ops.append(("FADD_C",6,1,ac(rc3p[1]))); sbox(4,6)
  ops.append(("FADD_C",6,2,ac(rc3p[2]))); sbox(5,6)
  mm3(Mep)
  # Partial rounds 0..ROUNDS-1
  for c0_,w0,w1,v0,v1 in sps:
   ops.append(("FADD_C",6,0,ac(c0_))); sbox(3,6)
   # y0_new = t + w0*y1 + w1*y2 (t=R3, y1=R1, y2=R2)
   cw0,cw1=ac(w0),ac(w1)
   if cw0<0: ops.append(("FADD",0,3,1))
   else: ops.append(("FMUL_C",7,1,cw0)); ops.append(("FADD",0,3,7))
   ma(0,2,w1)
   # y1_new = y1 + v0*t; y2_new = y2 + v1*t
   ma(1,3,v0)
   ma(2,3,v1)
  # Full rounds 60..62
  for rk,Mk in ((r60s,M60p),(r61p,M61p),(r62p,M62p)):
   ops.append(("FADD_C",6,0,ac(rk[0]))); sbox(3,6)
   ops.append(("FADD_C",6,1,ac(rk[1]))); sbox(4,6)
   ops.append(("FADD_C",6,2,ac(rk[2]))); sbox(5,6)
   mm3(Mk)
  # Round 63 (output only): t0 + o1*t1 + o2*t2 -> out_reg
  ops.append(("FADD_C",6,0,ac(r63p[0]))); sbox(3,6)
  ops.append(("FADD_C",6,1,ac(r63p[1]))); sbox(4,6)
  ops.append(("FADD_C",6,2,ac(r63p[2]))); sbox(5,6)
  co1,co2=ac(o1),ac(o2)
  if co1<0: ops.append(("FADD",out_reg,3,4))
  else: ops.append(("FMUL_C",7,4,co1)); ops.append(("FADD",out_reg,3,7))
  ma(out_reg,5,o2)
  return ops
 step_00=make_step_ops(0,0)
 assert len(step_00)==134+12*ROUNDS,f"got {len(step_00)}"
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
             n_fmul=sum(1 for x in step_00 if x[0].startswith("FMUL")),
             n_fadd=sum(1 for x in step_00 if x[0].startswith("FADD")))

OPS=[
 "HALT","JNZ","MOV","LD_C","ADD","SUB","ADDI","SUBI",
 "AND","OR","XOR","SHL","SHR","SHL_R","SHR_R","FADD",
 "FADD_C","FMUL","FMUL_C","FSUB","CMPLT","CMPEQ","CMPLT_C","JT",
 "JF","JMP","CALL","RET","LD_MEM","ST_MEM","RAND","OUT"
]
assert len(OPS)==32
OP2I={o:i for i,o in enumerate(OPS)}
FMT_C={"LD_C","FADD_C","FMUL_C","CMPLT_C"}
FMT_J={"HALT","JNZ","JT","JF","JMP","CALL","RET"}
def enc(op,rd,rs1,rs2,im):
 oi=OP2I[op]
 if op in FMT_C:
  assert 0<=rd<32 and 0<=rs1<32 and 0<=im<1024
  return (oi<<27)|(rd<<22)|(rs1<<17)|(im<<7)
 if op in FMT_J:
  assert 0<=rd<32 and 0<=im<65536
  return (oi<<27)|(rd<<22)|(im<<6)
 assert 0<=rd<32 and 0<=rs1<32 and 0<=rs2<32 and 0<=im<4096
 return (oi<<27)|(rd<<22)|(rs1<<17)|(rs2<<12)|im
def dec(w):
 oi=(w>>27)&31; op=OPS[oi]; rd=(w>>22)&31
 if op in FMT_C: return (op,rd,(w>>17)&31,0,(w>>7)&1023)
 if op in FMT_J: return (op,rd,0,0,(w>>6)&65535)
 return (op,rd,(w>>17)&31,(w>>12)&31,w&4095)
class Asm:
 def __init__(self): self.ins=[]; self.lbl={}
 def mark(self,n): assert n not in self.lbl; self.lbl[n]=len(self.ins)
 def e(self,op,rd=0,rs1=0,rs2=0,im=0): self.ins.append((op,rd,rs1,rs2,im))
 def asm(self):
  ws=[]
  for op,rd,rs1,rs2,im in self.ins:
   if isinstance(im,str): im=self.lbl[im]
   ws.append(enc(op,rd,rs1,rs2,im))
  return ws
def build_vm(S,params):
 # Register map (R0..R31, 32 x 32 B = 1,024 B):
 #   R0: x / stsub in-out   R1..R7: stsub & ref_digest scratch
 #   R8,R9,R10: Singer-31 saved candidates (zero-MOV!)
 #   R11: filter tmp        R12: k (outer idx 0..K-1)    R13: j (inner block cnt g_b..1)
 #   R14: dp cnt (0..MCAP)  R15: tag word addr           R16: tag shift (0,64,128,192)
 #   R17: h3w hit count     R18: R_REM budget            R19: offset s in S31
 #   R20: cand x / tag      R21: t1 / scan word ptr      R22: t2 / scan word val
 #   R23: q_L / k_u         R24: r_L / k_scan            R25: a / msg1_nk
 #   R26: b / msg1_rho      R27: a_prev / msg2_nk        R28: b_prev / msg2_rho
 #   R29: loop idx / i      R30: tmp1 / cur_entry        R31: tmp2 / scan_left
 rom=list(S["cs"]); rcm={}
 def rc_add(v):
  v&=M256
  if v not in rcm: rcm[v]=len(rom); rom.append(v)
  return rcm[v]
 # Pinned Orchard constants for ref_digest: RC_used (0..3, 4..4+ROUNDS-1, 60..63) + MDS (9)
 rc_base=len(rom)
 for row in RC:
  for x in row: rom.append(x)
 mds_base=len(rom)
 for row in MDS:
  for x in row: rom.append(x)
 # Named parameter/literal constants (all counted at 32 B each in resident memory!)
 names=[
  ("P",P),("ONE",1),("TWO",2),("ZERO",0),("CAP_IV",1<<65),("INV5",INV5),
  ("C_OPT",S["c_opt"]),("SHIFT",S["shift"]),("U0",S["U0"]),("V0",S["V0"]),
  ("DU",S["du"]),("DV",S["dv"]),("C00",S["c00"]),("C01",S["c01"]),
  ("K_REG",params["K"]),("G_STEPS",params["G"]),("G_BLKS",params["g_b"]),
  ("B_STEPS",params["B"]),("MCAP",params["MCAP"]),("N_TAGW",params["n_tagw"]),
  ("MEM_TOT",params["K"]+params["n_tagw"]+4),
  ("DELTA",params["DELTA"]),("MASK_AND",params["MASK_AND"]),
  ("H3_CAP",params["H3_CAP"]),("R32_CAP",params["R32_CAP"]),
  ("MASK_ENTRY",(1<<64)-1),("MASK_TAG",(1<<params["tag_bits"])-1),
  ("MASK_K",(1<<params["k_bits"])-1),("K_BITS",params["k_bits"]),
  ("TAG_BITS",params["tag_bits"]),("OUT_SCALE",S["OUT"]),
  ("WMASK",params.get("WMASK",M256)),("WMODE",params.get("WMODE",0)),
  ("RAND_CAP",256),("RC_BASE",rc_base),("MDS_BASE",mds_base),
  ("N_FULL_R",len(RC)),("N_MID_END",4+ROUNDS),("ZERO_ALT",0),("M1_SHIFT",192)
 ]
 HC={}
 for nm,val in names: HC[nm]=len(rom); rom.append(val&M256)
 assert len(rom)<=1024,f"rom={len(rom)}>1024"
 a=Asm()
 def emit_step(in_r,out_r):
  for op,rd,rs1,rs2 in S["step_fn"](in_r,out_r):
   if op=="FMUL_C": a.e("FMUL_C",rd,rs1,0,rs2)
   elif op=="FADD_C": a.e("FADD_C",rd,rs1,0,rs2)
   else: a.e(op,rd,rs1,rs2,0)
 # Exit codes: 0=SUCCESS, 1=E_OV, 2=E_TAG, 3=E_BUDGET, 4=E_MU0, 5=E_RAND, 6=E_VERIFY, 7=E_H3CAP, 8=E_R32CAP
 # --- PHASE 0: Zero REG[0..K-1], TAG[0..n_tagw-1], RAM[0..3]; sample canonical x0 < P via RAND ---
 a.mark("entry")
 a.e("LD_C",29,0,0,HC["ZERO"])
 a.e("LD_C",30,0,0,HC["MEM_TOT"])
 a.e("LD_C",31,0,0,HC["ZERO"])
 a.mark("p0_zero")
 a.e("ST_MEM",0,29,31,0)
 a.e("ADDI",29,29,0,1)
 a.e("CMPLT",0,29,30,0)
 a.e("JT",0,0,0,"p0_zero")
 # Canonical uniform sampling of x0 in [0, P) via RAND + rejection loop (cap 256 draws)
 a.e("LD_C",29,0,0,HC["RAND_CAP"])
 a.mark("p0_rand")
 a.e("RAND",0,0,0,0)
 a.e("CMPLT_C",0,0,0,HC["P"])
 a.e("JT",0,0,0,"p0_init")
 a.e("SUBI",29,29,0,1)
 a.e("JNZ",29,0,0,"p0_rand")
 a.e("HALT",5,0,0,0)
 a.mark("p0_init")
 a.e("LD_C",12,0,0,HC["ZERO"])      # k = 0
 a.e("LD_C",14,0,0,HC["ZERO"])      # cnt = 0
 a.e("LD_C",15,0,0,HC["K_REG"])     # tw = K (base of TAG[])
 a.e("LD_C",16,0,0,HC["ZERO"])      # tsh = 0
 a.e("LD_C",17,0,0,HC["ZERO"])      # h3 = 0
 # --- PHASE 1+2: Outer loop k=0..K-1 stores REG[k]=x; inner loop runs g_b zero-MOV Singer-31 blocks ---
 a.mark("outer_loop")
 a.e("ST_MEM",0,12,0,0)             # REG[k] = x_{k*G}
 a.e("LD_C",13,0,0,HC["G_BLKS"])    # j = g_b
 a.mark("walk_31")
 # Zero-MOV shifted Singer S'={1,2,4,9,13,19} mod 31:
 #   step 0: R0->R8 (x_1); step 1: R8->R9 (x_2); step 2: R9->R0 (x_3); step 3: R0->R10 (x_4)
 #   filter {1,2,4} checks (R8,R9,R10)
 #   step 4: R10->R0 (x_5); ...; step 8: R0->R8 (x_9); step 12: R0->R9 (x_13); step 18: R0->R10 (x_19)
 #   filter {9,13,19} checks (R8,R9,R10)
 #   step 19: R10->R0 (x_20); ...; step 30: R0->R0 (x_31)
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
   a.e("AND",11,8,9,0); a.e("AND",11,11,10,0); a.e("CMPLT_C",0,11,0,HC["MASK_AND"]); a.e("JT",0,0,0,"h3w_0")
   a.mark("ret_g0")
  elif s==18:
   a.e("AND",11,8,9,0); a.e("AND",11,11,10,0); a.e("CMPLT_C",0,11,0,HC["MASK_AND"]); a.e("JT",0,0,0,"h3w_1")
   a.mark("ret_g1")
 a.e("SUBI",13,13,0,1)
 a.e("JNZ",13,0,0,"walk_31")
 a.mark("walk_31_end")
 a.e("ADDI",12,12,0,1)
 a.e("CMPLT_C",0,12,0,HC["K_REG"])
 a.e("JT",0,0,0,"outer_loop")
 a.e("HALT",3,0,0,0)                # E_BUDGET (walk exhausted without repeat)
 # --- 3-way AND hit handlers (each tests its 3 saved registers without clobbering R8,R9,R10) ---
 def emit_h3(name,offs,ret_lbl):
  a.mark(name)
  a.e("ADDI",17,17,0,1)
  a.e("CMPLT_C",0,17,0,HC["H3_CAP"])
  a.e("JF",0,0,0,"halt_h3cap")
  for idx,(s,rg) in enumerate(zip(offs,(8,9,10))):
   a.e("CMPLT_C",0,rg,0,HC["DELTA"])
   nxt=f"{name}_n{idx}"
   a.e("JF",0,0,0,nxt)
   a.e("MOV",20,rg,0,0)
   a.e("LD_C",19,0,0,HC["ZERO"])
   a.e("ADDI",19,19,0,s)
   a.e("CALL",0,0,0,"dp_hit")
   a.mark(nxt)
  a.e("JMP",0,0,0,ret_lbl)
 emit_h3("h3w_0",S31_G0,"ret_g0")
 emit_h3("h3w_1",S31_G1,"ret_g1")
 a.mark("halt_h3cap"); a.e("HALT",7,0,0,0)
 # --- DP hit handler: linear scan TAG[K .. K+n_tagw-1] for tag=(R20 & MASK_TAG); insert if absent ---
 a.mark("dp_hit")
 a.e("MOV",25,20,0,0)               # R25 = full x_{t2}
 a.e("LD_C",30,0,0,HC["MASK_TAG"])
 a.e("AND",20,20,30,0)              # R20 = tag
 a.e("LD_C",31,0,0,HC["ZERO"])
 a.e("CMPEQ",0,14,31,0)
 a.e("JT",0,0,0,"dp_insert")
 a.e("LD_C",21,0,0,HC["K_REG"])     # scan word ptr = K
 a.e("MOV",31,14,0,0)               # remaining entries = cnt
 a.mark("dp_scan_w")
 a.e("LD_MEM",22,21,0,0)            # w = TAG[ptr]
 for lane in range(4):
  if lane==0: a.e("MOV",30,22,0,0)
  else: a.e("SHR",30,22,0,lane*64)
  a.e("LD_C",29,0,0,HC["MASK_ENTRY"])
  a.e("AND",30,30,29,0)
  a.e("LD_C",29,0,0,HC["K_BITS"])
  a.e("SHR_R",29,30,29,0)          # entry_tag = entry >> K_BITS
  a.e("CMPEQ",0,29,20,0)
  a.e("JT",0,0,0,"dp_match")
  a.e("SUBI",31,31,0,1)
  a.e("JNZ",31,0,0,f"dp_sc_n{lane}")
  a.e("JMP",0,0,0,"dp_insert")
  a.mark(f"dp_sc_n{lane}")
 a.e("ADDI",21,21,0,1)
 a.e("JMP",0,0,0,"dp_scan_w")
 a.mark("dp_insert")
 a.e("CMPLT_C",0,14,0,HC["MCAP"])
 a.e("JF",0,0,0,"halt_ov")
 a.e("LD_C",29,0,0,HC["K_BITS"])
 a.e("SHL_R",30,20,29,0)            # tag << K_BITS
 a.e("OR",30,30,12,0)               # | k
 a.e("SHL_R",30,30,16,0)            # << tsh
 a.e("LD_MEM",22,15,0,0)
 a.e("OR",22,22,30,0)
 a.e("ST_MEM",0,15,22,0)
 a.e("ADDI",14,14,0,1)
 a.e("ADDI",16,16,0,64)
 a.e("LD_C",29,0,0,HC["M1_SHIFT"])  # 192; if tsh > 192 (i.e. == 256), wrap
 a.e("CMPLT",0,29,16,0)
 a.e("JF",0,0,0,"dp_ins_ret")
 a.e("LD_C",16,0,0,HC["ZERO"])
 a.e("ADDI",15,15,0,1)
 a.mark("dp_ins_ret")
 a.e("RET",0,0,0,0)
 a.mark("halt_ov"); a.e("HALT",1,0,0,0)
 # --- DP match: extract k_u, compute t2, t1, R_REM = B - (blk+1)*31, then Steps 3.1..3.4 ---
 a.mark("dp_match")
 a.e("LD_C",29,0,0,HC["MASK_K"])
 a.e("AND",23,30,29,0)              # R23 = k_u = entry & MASK_K
 # Helper shift-add multiply: compute R22 = (R12 * G_BLKS + (G_BLKS - R13)) * 31 + R19
 # First compute R22 = R12 * G_BLKS (14-bit loop over R12)
 a.e("LD_C",22,0,0,HC["ZERO"])
 a.e("MOV",30,12,0,0)               # mc = k
 a.e("LD_C",31,0,0,HC["G_BLKS"])    # md = g_b
 a.e("LD_C",29,0,0,HC["K_BITS"])
 a.mark("mul_t2")
 a.e("LD_C",24,0,0,HC["ONE"])
 a.e("AND",24,30,24,0)
 a.e("LD_C",21,0,0,HC["ZERO"])
 a.e("CMPEQ",0,24,21,0)
 a.e("JT",0,0,0,"mul_t2_sk")
 a.e("ADD",22,22,31,0)
 a.mark("mul_t2_sk")
 a.e("SHR",30,30,0,1)
 a.e("SHL",31,31,0,1)
 a.e("SUBI",29,29,0,1)
 a.e("JNZ",29,0,0,"mul_t2")
 a.e("LD_C",30,0,0,HC["G_BLKS"])
 a.e("SUB",30,30,13,0)              # g_b - j
 a.e("ADD",22,22,30,0)              # blk = k*g_b + (g_b - j)
 # Compute blk*31 = (blk<<5) - blk
 a.e("SHL",30,22,0,5)
 a.e("SUB",22,30,22,0)              # R22 = blk * 31
 # R_REM = B - (blk + 1) * 31  (strictly <= B - t2 - 1; guarantees total stsub calls <= B!)
 a.e("ADDI",30,22,0,31)             # (blk + 1) * 31
 a.e("LD_C",18,0,0,HC["B_STEPS"])
 a.e("SUB",18,18,30,0)              # R18 = R_REM
 a.e("ADD",22,22,19,0)              # R22 = t2 = blk*31 + s
 # Compute R21 = k_u * G_STEPS (14-bit shift-add)
 a.e("LD_C",21,0,0,HC["ZERO"])
 a.e("MOV",30,23,0,0)
 a.e("LD_C",31,0,0,HC["G_STEPS"])
 a.e("LD_C",29,0,0,HC["K_BITS"])
 a.mark("mul_t1")
 a.e("LD_C",24,0,0,HC["ONE"])
 a.e("AND",24,30,24,0)
 a.e("LD_C",28,0,0,HC["ZERO"])
 a.e("CMPEQ",0,24,28,0)
 a.e("JT",0,0,0,"mul_t1_sk")
 a.e("ADD",21,21,31,0)
 a.mark("mul_t1_sk")
 a.e("SHR",30,30,0,1)
 a.e("SHL",31,31,0,1)
 a.e("SUBI",29,29,0,1)
 a.e("JNZ",29,0,0,"mul_t1")
 # --- STEP 3.1: walk from REG[k_u] up to G steps to confirm x_{t1} == x_{t2} (R25) ---
 a.e("LD_MEM",0,23,0,0)             # R0 = REG[k_u]
 a.e("LD_C",29,0,0,HC["G_STEPS"])   # max G iterations (0..G-1)
 a.mark("s31_loop")
 a.e("CMPEQ",0,0,25,0)
 a.e("JT",0,0,0,"s31_found")
 a.e("SUBI",29,29,0,1)
 a.e("JNZ",29,0,0,"s31_adv")
 a.e("HALT",2,0,0,0)                # E_TAG (false tag match)
 a.mark("s31_adv")
 a.e("LD_C",30,0,0,HC["ZERO"])
 a.e("CMPLT",0,30,18,0)
 a.e("JF",0,0,0,"halt_budget")
 a.e("SUBI",18,18,0,1)
 a.e("CALL",0,0,0,"stsub")
 a.e("ADDI",21,21,0,1)
 a.e("JMP",0,0,0,"s31_loop")
 a.mark("halt_budget"); a.e("HALT",3,0,0,0)
 # --- STEP 3.2: L_rec = t2 - t1 = q_L * G + r_L; scan k = k_u .. 0 until x_{k*G} != x_{k*G + L_rec} ---
 a.mark("s31_found")
 a.e("SUB",24,22,21,0)              # R24 = L_rec
 a.e("LD_C",21,0,0,HC["ZERO"])      # R21 = q_L = 0
 a.e("LD_C",30,0,0,HC["G_STEPS"])
 a.mark("div_lrec")
 a.e("CMPLT",0,24,30,0)
 a.e("JT",0,0,0,"div_done")
 a.e("SUB",24,24,30,0)
 a.e("ADDI",21,21,0,1)
 a.e("JMP",0,0,0,"div_lrec")
 a.mark("div_done")
 # Now R21=q_L, R24=r_L, R23=k_u. Keep probe cap in R22 = R32_CAP!
 a.e("LD_C",22,0,0,HC["R32_CAP"])
 a.mark("s32_outer")
 a.e("LD_MEM",25,23,0,0)            # R25 = a = REG[k]
 a.e("ADD",30,23,21,0)              # k + q_L
 a.e("LD_MEM",26,30,0,0)            # R26 = b = REG[k + q_L]
 a.e("MOV",29,24,0,0)               # i = r_L
 a.mark("s32_inner")
 a.e("LD_C",30,0,0,HC["ZERO"])
 a.e("CMPEQ",0,29,30,0)
 a.e("JT",0,0,0,"s32_cmp")
 a.e("CMPLT",0,30,18,0)
 a.e("JF",0,0,0,"halt_budget")
 a.e("SUBI",18,18,0,1)
 a.e("MOV",0,26,0,0)
 a.e("CALL",0,0,0,"stsub")
 a.e("MOV",26,0,0,0)
 a.e("SUBI",29,29,0,1)
 a.e("JMP",0,0,0,"s32_inner")
 a.mark("s32_cmp")
 a.e("CMPEQ",0,25,26,0)
 a.e("JF",0,0,0,"s33_entry")        # found a != b with k*G < mu <= (k+1)*G!
 a.e("LD_C",30,0,0,HC["ZERO"])
 a.e("CMPEQ",0,23,30,0)
 a.e("JT",0,0,0,"halt_mu0")
 a.e("SUBI",23,23,0,1)
 a.e("SUBI",22,22,0,1)
 a.e("JNZ",22,0,0,"s32_outer")
 a.e("HALT",8,0,0,0)                # E_R32CAP
 a.mark("halt_mu0"); a.e("HALT",4,0,0,0)
 # --- STEP 3.3: Lockstep (a=R25, b=R26) for <= G iterations ---
 a.mark("s33_entry")
 a.e("LD_C",29,0,0,HC["G_STEPS"])
 a.mark("s33_loop")
 a.e("LD_C",30,0,0,HC["ONE"])
 a.e("CMPLT",0,30,18,0)             # require R_REM >= 2 (1 < R_REM)
 a.e("JF",0,0,0,"halt_budget")
 a.e("SUBI",18,18,0,2)
 a.e("MOV",27,25,0,0)               # a_prev
 a.e("MOV",28,26,0,0)               # b_prev
 a.e("MOV",0,25,0,0); a.e("CALL",0,0,0,"stsub"); a.e("MOV",25,0,0,0)
 a.e("MOV",0,26,0,0); a.e("CALL",0,0,0,"stsub"); a.e("MOV",26,0,0,0)
 a.e("CMPEQ",0,25,26,0)
 a.e("JT",0,0,0,"s34_verify")
 a.e("SUBI",29,29,0,1)
 a.e("JNZ",29,0,0,"s33_loop")
 a.e("HALT",6,0,0,0)                # E_VERIFY
 # --- STEP 3.4: Recover canonical (nk, rho) pairs & verify via full ref_digest ---
 a.mark("s34_verify")
 a.e("CMPEQ",0,27,28,0)
 a.e("JT",0,0,0,"halt_verify")
 a.e("MOV",20,27,0,0); a.e("CALL",0,0,0,"w_to_msg")
 a.e("MOV",25,21,0,0); a.e("MOV",26,22,0,0)   # msg1 = (nk1, rho1)
 a.e("MOV",20,28,0,0); a.e("CALL",0,0,0,"w_to_msg")
 a.e("MOV",27,21,0,0); a.e("MOV",28,22,0,0)   # msg2 = (nk2, rho2)
 # Verify (nk1, rho1) != (nk2, rho2)
 a.e("CMPEQ",0,25,27,0)
 a.e("JF",0,0,0,"s34_dig")
 a.e("CMPEQ",0,26,28,0)
 a.e("JT",0,0,0,"halt_verify")
 a.mark("s34_dig")
 # Verify canonical < P
 a.e("CMPLT_C",0,25,0,HC["P"]); a.e("JF",0,0,0,"halt_verify")
 a.e("CMPLT_C",0,26,0,HC["P"]); a.e("JF",0,0,0,"halt_verify")
 a.e("CMPLT_C",0,27,0,HC["P"]); a.e("JF",0,0,0,"halt_verify")
 a.e("CMPLT_C",0,28,0,HC["P"]); a.e("JF",0,0,0,"halt_verify")
 a.e("MOV",0,25,0,0); a.e("MOV",1,26,0,0); a.e("CALL",0,0,0,"ref_digest"); a.e("MOV",29,0,0,0)
 a.e("MOV",0,27,0,0); a.e("MOV",1,28,0,0); a.e("CALL",0,0,0,"ref_digest")
 a.e("CMPEQ",0,29,0,0)
 a.e("JF",0,0,0,"halt_verify")
 a.e("OUT",0,25,26,0)
 a.e("OUT",0,27,28,0)
 a.e("HALT",0,0,0,0)
 a.mark("halt_verify"); a.e("HALT",6,0,0,0)
 # --- Subroutine: stsub (R0 -> R0), exact 134 + 12*ROUNDS ops + RET ---
 a.mark("stsub")
 emit_step(0,0)
 a.e("RET",0,0,0,0)
 # --- Subroutine: pow_inv5 (R0 -> R0), binary exponentiation with INV5 (256-bit) ---
 a.mark("pow_inv5")
 a.e("MOV",1,0,0,0)                 # base = R0
 a.e("LD_C",0,0,0,HC["ONE"])        # acc = 1
 a.e("LD_C",2,0,0,HC["INV5"])       # exp = INV5
 a.e("LD_C",3,0,0,HC["ZERO"])
 a.e("LD_C",4,0,0,HC["ONE"])
 a.mark("pi5_loop")
 a.e("CMPEQ",0,2,3,0)
 a.e("JT",0,0,0,"pi5_done")
 a.e("AND",5,2,4,0)
 a.e("CMPEQ",0,5,3,0)
 a.e("JT",0,0,0,"pi5_sq")
 a.e("FMUL",0,0,1,0)
 a.mark("pi5_sq")
 a.e("FMUL",1,1,1,0)
 a.e("SHR",2,2,0,1)
 a.e("JMP",0,0,0,"pi5_loop")
 a.mark("pi5_done")
 a.e("RET",0,0,0,0)
 # --- Subroutine: w_to_msg (R20 -> R21=nk, R22=rho) ---
 a.mark("w_to_msg")
 a.e("LD_C",1,0,0,HC["SHIFT"])
 a.e("FSUB",0,20,1,0)
 a.e("FMUL_C",0,0,0,HC["C_OPT"])
 a.e("CALL",0,0,0,"pow_inv5")
 a.e("MOV",6,0,0,0)                 # R6 = tau
 a.e("FMUL_C",0,6,0,HC["DU"])
 a.e("FADD_C",0,0,0,HC["U0"])
 a.e("CALL",0,0,0,"pow_inv5")
 a.e("LD_C",1,0,0,HC["C00"])
 a.e("FSUB",21,0,1,0)
 a.e("FMUL_C",0,6,0,HC["DV"])
 a.e("FADD_C",0,0,0,HC["V0"])
 a.e("CALL",0,0,0,"pow_inv5")
 a.e("LD_C",1,0,0,HC["C01"])
 a.e("FSUB",22,0,1,0)
 a.e("RET",0,0,0,0)
 # --- Subroutine: ref_digest (R0=nk, R1=rho -> R0=digest & WMASK) ---
 a.mark("ref_digest")
 # Unrolled directly over RC/MDS indices (exact 0 indirect ROM needed; compact!)
 a.e("LD_C",2,0,0,HC["CAP_IV"])
 for ri in range(len(RC)):
  rb=rc_base+ri*3
  a.e("FADD_C",0,0,0,rb); a.e("FADD_C",1,1,0,rb+1); a.e("FADD_C",2,2,0,rb+2)
  full=(ri<4 or ri>=4+ROUNDS)
  for col in (range(3) if full else range(1)):
   a.e("FMUL",6,col,col,0); a.e("FMUL",6,6,6,0); a.e("FMUL",col,6,col,0)
  # Dense 3x3 MDS multiply (using R3,R4,R5 as outputs, R7 tmp)
  for i in range(3):
   mb=mds_base+i*3
   a.e("FMUL_C",3+i,0,0,mb)
   a.e("FMUL_C",7,1,0,mb+1); a.e("FADD",3+i,3+i,7,0)
   a.e("FMUL_C",7,2,0,mb+2); a.e("FADD",3+i,3+i,7,0)
  a.e("MOV",0,3,0,0); a.e("MOV",1,4,0,0); a.e("MOV",2,5,0,0)
 a.e("LD_C",7,0,0,HC["WMASK"])
 a.e("AND",0,0,7,0)
 a.e("RET",0,0,0,0)
 return a,rom,HC
def run_vm(dec_ins,rom,R,M,pc,max_ops=5000000,rand_fn=None,init_stack=None,stop_pcs=None):
 flag=False; stk=list(init_stack) if init_stack else []; ops=0; outs=[]; n=len(dec_ins)
 if rand_fn is None:
  def rand_fn(): return 0
 while ops<max_ops:
  if stop_pcs and pc in stop_pcs: return ("STOP",R,M,outs,ops,pc)
  if not 0<=pc<n: raise RuntimeError(f"bad pc {pc}")
  op,rd,rs1,rs2,im=dec_ins[pc]; ops+=1
  if op=="HALT": return (f"HALT:{rd}",R,M,outs,ops,pc)
  elif op=="JNZ":
   if R[rd]!=0: pc=im; continue
  elif op=="MOV": R[rd]=R[rs1]
  elif op=="LD_C": R[rd]=rom[im]
  elif op=="ADD": R[rd]=(R[rs1]+R[rs2])&M256
  elif op=="SUB": R[rd]=(R[rs1]-R[rs2])&M256
  elif op=="ADDI": R[rd]=(R[rs1]+im)&M256
  elif op=="SUBI": R[rd]=(R[rs1]-im)&M256
  elif op=="AND": R[rd]=R[rs1]&R[rs2]
  elif op=="OR": R[rd]=R[rs1]|R[rs2]
  elif op=="XOR": R[rd]=R[rs1]^R[rs2]
  elif op=="SHL": R[rd]=(R[rs1]<<im)&M256
  elif op=="SHR": R[rd]=R[rs1]>>im
  elif op=="SHL_R": R[rd]=(R[rs1]<<(R[rs2]&255))&M256
  elif op=="SHR_R": R[rd]=R[rs1]>>(R[rs2]&255)
  elif op=="FADD": R[rd]=(R[rs1]+R[rs2])%P
  elif op=="FADD_C": R[rd]=(R[rs1]+rom[im])%P
  elif op=="FMUL": R[rd]=(R[rs1]*R[rs2])%P
  elif op=="FMUL_C": R[rd]=(R[rs1]*rom[im])%P
  elif op=="FSUB": R[rd]=(R[rs1]-R[rs2])%P
  elif op=="CMPLT": flag=(R[rs1]<R[rs2])
  elif op=="CMPEQ": flag=(R[rs1]==R[rs2])
  elif op=="CMPLT_C": flag=(R[rs1]<rom[im])
  elif op=="JT":
   if flag: pc=im; continue
  elif op=="JF":
   if not flag: pc=im; continue
  elif op=="JMP": pc=im; continue
  elif op=="CALL":
   assert len(stk)<4; stk.append(pc+1); pc=im; continue
  elif op=="RET": pc=stk.pop(); continue
  elif op=="LD_MEM": R[rd]=M[R[rs1]]
  elif op=="ST_MEM": M[R[rs1]]=R[rs2]
  elif op=="RAND": R[rd]=rand_fn()&M256
  elif op=="OUT": outs.append((R[rs1],R[rs2]))
  else: raise RuntimeError(op)
  pc+=1
 return ("TIMEOUT",R,M,outs,ops,pc)

def run_w14(req,S):
 ev=S["ev"]; OUT=S["OUT"]; w2m=S["w2m"]; MASK=(1<<14)-1; out=[]
 for row in req["trials"]:
  ti=row["trial"]; seed=row["seed"]
  Wp=int.from_bytes(hashlib.sha256(seed.encode()).digest(),"big")%P
  seen={}; pair=None; steps=0
  for s in range(1024):
   steps=s+1; h=((ev(Wp)*OUT)%P)&MASK
   if h in seen and seen[h]!=Wp:
    nka,rhoa=w2m(seen[h]); nkb,rhob=w2m(Wp)
    if (nka,rhoa)!=(nkb,rhob):
     assert ref_digest(nka,rhoa)&MASK==ref_digest(nkb,rhob)&MASK==h
     pair=((nka.to_bytes(32,"little")+rhoa.to_bytes(32,"little")).hex(),
           (nkb.to_bytes(32,"little")+rhob.to_bytes(32,"little")).hex())
     break
   seen[h]=Wp; Wp=ev(Wp)
  if pair is None: out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None})
  else:
   rec={"trial":ti,"message_a_hex":pair[0],"message_b_hex":pair[1]}
   if ti<3: rec["observations"]={"steps":steps,"step_ops":S['step_ops'],"n_fmul":S["n_fmul"],"n_fadd":S["n_fadd"]}
   out.append(rec)
 return {"schema_version":1,"trials":out}
def run_w10(req,S):
 ev=S["ev"]; OUT=S["OUT"]; w2m=S["w2m"]; MASK=(1<<10)-1
 fp=dict(K=14336,G=100,g_b=100,B=14336*3100,MCAP=16,n_tagw=4,DELTA=1<<144,MASK_AND=1<<145,
         H3_CAP=10,R32_CAP=10,tag_bits=50,k_bits=14)
 fa,from_,fhc=build_vm(S,fp); fws=fa.asm(); fd=[dec(w) for w in fws]; flbl=fa.lbl
 for pc,(orig,dw) in enumerate(zip(fa.ins,fd)):
  op,rd,rs1,rs2,im=orig
  assert dw==(op,rd,rs1,rs2,flbl[im] if isinstance(im,str) else im)
 assert flbl["walk_31_end"]-flbl["walk_31"]==31*S['step_ops']+10
 assert flbl["h3w_1"]-flbl["h3w_0"]==22
 assert flbl["halt_h3cap"]-flbl["h3w_1"]==22
 tp=dict(K=8,G=31,g_b=1,B=248,MCAP=64,n_tagw=16,DELTA=1<<252,MASK_AND=1<<253,
         H3_CAP=200,R32_CAP=16,tag_bits=58,k_bits=6,WMASK=MASK,WMODE=1)
 ta,trom,thc=build_vm(S,tp); td=[dec(w) for w in ta.asm()]; tlbl=ta.lbl
 out=[]; max_vm_ops=0; ledger_stsub=S['step_ops']+1
 for row in req["trials"]:
  ti=row["trial"]; seed=row["seed"]
  Wp0=int.from_bytes(hashlib.sha256(seed.encode()).digest(),"big")%P
  R0=[0]*32; R0[0]=Wp0
  st,R0,_,_,sops,_=run_vm(td,trom,R0,[0]*4,tlbl["stsub"],init_stack=[tlbl["halt_verify"]],stop_pcs={tlbl["halt_verify"]})
  assert st=="STOP" and sops==ledger_stsub and R0[0]==ev(Wp0)
  if sops>max_vm_ops: max_vm_ops=sops
  Wp=Wp0; seen={}; pair=None
  for _ in range(256):
   h=((ev(Wp)*OUT)%P)&MASK
   if h in seen and seen[h]!=Wp:
    nka,rhoa=w2m(seen[h]); nkb,rhob=w2m(Wp)
    if (nka,rhoa)!=(nkb,rhob):
     if ti<16:
      Da=[0]*32; Da[0]=nka; Da[1]=rhoa
      sa,Da,_,_,_,_=run_vm(td,trom,Da,[0]*4,tlbl["ref_digest"],init_stack=[tlbl["halt_verify"]],stop_pcs={tlbl["halt_verify"]})
      Db=[0]*32; Db[0]=nkb; Db[1]=rhob
      sb,Db,_,_,_,_=run_vm(td,trom,Db,[0]*4,tlbl["ref_digest"],init_stack=[tlbl["halt_verify"]],stop_pcs={tlbl["halt_verify"]})
      assert sa=="STOP" and sb=="STOP" and Da[0]==Db[0]==h
     else:
      assert ref_digest(nka,rhoa)&MASK==ref_digest(nkb,rhob)&MASK==h
     pair=((nka.to_bytes(32,"little")+rhoa.to_bytes(32,"little")).hex(),
           (nkb.to_bytes(32,"little")+rhob.to_bytes(32,"little")).hex())
     break
   seen[h]=Wp; Wp=ev(Wp)
  if pair is None: out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None})
  else:
   rec={"trial":ti,"message_a_hex":pair[0],"message_b_hex":pair[1]}
   if ti==0:
    M_z=[7]*(tp["K"]+tp["n_tagw"]+4)
    stz,Rz,Mz,_,zops,_=run_vm(td,trom,[0]*32,M_z,tlbl["entry"],max_ops=500000,rand_fn=lambda:Wp0)
    assert stz in ("HALT:0","HALT:1","HALT:2","HALT:3","HALT:4","HALT:7","HALT:8")
    assert Mz[0]==Wp0 and all(x==0 for x in Mz[tp["K"]+tp["n_tagw"]:])
    rnf=list(trom); rnf[thc["MASK_AND"]]=0
    sw,_,_,_,w31ops,_=run_vm(td,rnf,[Wp0]+[0]*12+[1]+[0]*18,[0]*4,tlbl["walk_31"],stop_pcs={tlbl["walk_31_end"]})
    assert sw=="STOP" and w31ops==31*S['step_ops']+10
    rec["observations"]={"full_vm_words":len(fws),"full_rom_words":len(from_),"vm_stsub_ops":sops,
                         "vm_walk31_ops":w31ops,"vm_entry_exit_code":int(stz.split(":")[1]),"vm_entry_ops":zops,
                         "max_vm_ops":max_vm_ops,"ledger_stsub":ledger_stsub,"parity_trials":len(req["trials"])}
   out.append(rec)
 return {"schema_version":1,"trials":out}
def main():
 req=json.loads(sys.stdin.read()); S=derive()
 eid=req.get("experiment_id","")
 if eid=="trail-w14-exact-walk" or req.get("event",{}).get("mask_hex","").startswith("ff3f"):
  res=run_w14(req,S)
 else:
  res=run_w10(req,S)
 sys.stdout.write(json.dumps(res,separators=(",",":"),sort_keys=True))
if __name__=="__main__": main()
