#!/usr/bin/env python3
"""Live fresh-seed REF_c2 pair + ALL 28/28 Stage-B witness replay & 32-outcome sequence audit.
Source holdout JSONL SHA-256: dd25e7ea0e1328d03865582ef427640ba8fc7a505005edfca6f6054000c5ab31
  - Fresh organizer-seeded check (every trial): constructs a fresh REF_c2-tagged b0, checks
    cv1_masked[U]==0 barrier and flags=2 phase_seed, and draws a fresh 2-block REF_c2 pair
    (b0||m1a, b0||m1b, m1b=(m1a+DM) mod 2^32) matching 4-bit digest-xor-mask 0x000f (<=256 draws).
  - Embedded Stage-B replay (untrusted_participant_observations, NOT a live C99 CDCL rerun):
    replays ALL 28/28 witnesses on trial 0 (and 2 rotating witnesses per trial thereafter)
    checking IV->B_0->cv1 (flags=1), 220/220 pins, 512/512 flags=10 collision, exact DM,
    m1a!=m1b, cv5==0x99a9704a, and flags=2 phase_seed; computes live CP99.9(28,32),
    Wald-Wolfowitz runs test, lag-1/2/4 outcome autocorrelation, Stage-A (31/32) vs
    Stage-B (28/32) Fisher-exact p-value, and 28-pair u_match distribution & lag-1 stats.
    Stage-B idx=0..31 are 32 disjoint mined real-IV B_0s (not 32 consecutive counter hits).
"""
import hashlib, json, math, struct, sys
M = 0xFFFFFFFF
IV = (0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
TAG_M2, TAG_M3 = 0x5D426903, 0x69420003
DM = {2:0x1DD01DD0, 3:0x22100000, 11:0xE2300000, 13:0xFFFFE230}
PM = (0, 4294967295, 4294963455, 4294967295, 4294967295, 4294967295, 4294967295, 4294967295)
UM = (4294967295, 0, 3840, 0, 0, 0, 0, 0)
PERM = (2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8)
SEQ_B = [int(c) for c in "11111111111111101011101111111101"]
CAL_SAT, CAL_N = 31, 32
WITS = (
(0,"7cf5c4f59715f4095d426903694200037fc5ce0bec144053cc6a4b3f8f43ac54c7d8e234a846b69e2f131e1d183543d3354890de380c223897b398d834fc677f","f92f12007c5197eea1eb23a91daff641bbb1b39a99a9704a565ad98b5030e148","e09d7b7a100fc29adb9bdbb88dd74a1b0f2140802b9edb9bfed7c7fffecda6743bb11d46813a2a5a8d05349d4e0e17a6478e63d91d6f07282fe1a0c5b119555d","e09d7b7a100fc29af96bf988afe74a1b0f2140802b9edb9bfed7c7fffecda6743bb11d46813a2a5a8d05349d303e17a6478e63d91d6ee9582fe1a0c5b119555d","2cb3f16c"),
(1,"6482fa38c45db78e5d4269036942000357d88860dc4e21bd0794d49ccbce61a3f79c259673a4b4c95bb71dbbe7a633c50d4e5b43b67f0495d6fbc5f8520e3e55","1bd9d708d900e562b40952202e79a1d36a12b60f99a9704aae3dede539139b85","c95d93569fe4597a7eec8e448dd74a1b17afd1485794b871256809cc29e8ed41c6f26ef1a0ab9a35eeb15094df125ba8c13750c83e3a8b3187fe33234b048ff1","c95d93569fe4597a9cbcac14afe74a1b17afd1485794b871256809cc29e8ed41c6f26ef1a0ab9a35eeb15094c1425ba8c13750c83e3a6d6187fe33234b048ff1","ab0b02a2"),
(2,"0f5e5d894a9af4115d4269036942000340f03496eaf11ff315bbec1ce8d136ca484a54f359a57cb59a32538dac6b674f7ab5bee070b2563c3ff9283c8e1870b3","9dcbac3276fbfa666770778fbee968a18538e96199a9704a8d6a9673d5b816ad","f2038ba9e7e6fb70e0f179408dd74a1bfa593a5a1844428b27b7c2032981990fdd3f09a3cfab665315587505557a9b5d00d7180b187f07fa03ba822fd32940b9","f2038ba9e7e6fb70fec19710afe74a1bfa593a5a1844428b27b7c2032981990fdd3f09a3cfab66531558750537aa9b5d00d7180b187eea2a03ba822fd32940b9","d07a95ac"),
(3,"4408aa8ab8ca44d35d42690369420003b037da1580a91efc7aa2499c9af175f2f84f003cb10661954e5d6b21cc5e9c04dd77ea442288a7c1d13444d6a2e309c2","d3c8d975408cb51c31251ff475ae02b4ed2518d799a9704afcc2bee67c3250e7","498ace41a8166fe11760be8a8dd74a1b80754c55a172562aabac838e0e6a77aa36f38204182327318e94ad4e5d6d9eeaf31af68932f8b8dd09cfcfbeff0690f7","498ace41a8166fe13530dc5aafe74a1b80754c55a172562aabac838e0e6a77aa36f38204182327318e94ad4e3f9d9eeaf31af68932f89b0d09cfcfbeff0690f7","62ff03ce"),
(4,"403e146d7f1870b45d42690369420003753648c0592e638ccb019c30c42ee3f57d83aeb27a1d1ddb928c611ff43d428072c4ee56a2d29e9f0b843d0dfbff47ed","5cfdbc3a1719cfcde4130856892b1ad8e74c808f99a9704a1c5ddf7c24c2c240","d01eb58c1de5025040d3a3d98dd74a1b00991079453c75e58c53e43acb496d8234b646c486926d617cb0717d65eb22d548cb1e43320a7f78d72fe103aaacbce9","d01eb58c1de502505ea3c1a9afe74a1b00991079453c75e58c53e43acb496d8234b646c486926d617cb0717d481b22d548cb1e43320a61a8d72fe103aaacbce9","81458ec7"),
(5,"7f8725a77ded87405d42690369420003cf0e107f4b844ec78d9c39def2db890a627b980b5850ecc96a17bc5eff7438f66e8ab5249c10910f056f740e5f10d8e2","690050b2f2684433f66e814c8111fe80b3fd961999a9704acd5e91af114b10a9","73a08a72a7e7ee5065852f738dd74a1b7b5dc3da72b1eab8a181f46dfc50bf5828c34225bfd438ba44ba4fec88521d276778f2364eb67c813ecf0e6e676cdad6","73a08a72a7e7ee5083554d43afe74a1b7b5dc3da72b1eab8a181f46dfc50bf5828c34225bfd438ba44ba4fec6a821d276778f2364eb65eb13ecf0e6e676cdad6","58102216"),
(6,"6c2782f2d295ad2d5d42690369420003874f906d885d5c5239a0367b45948d213833f6657cc5f295283f275cc2c9d6f734f348628be637226ac3bada7d7b0fc9","489f102e08641f5bba51496b64bfac690057c98499a9704a91ea3cd1e2915821","653bc7ca25eaeab64f89544b8dd74a1ba0671376261b3a54b2f5d06fc974ae4e4c40daa9db494b7a74586be7988f1c188671bc503cb1456058d8a9a6f5bc383b","653bc7ca25eaeab66d59721bafe74a1ba0671376261b3a54b2f5d06fc974ae4e4c40daa9db494b7a74586be77abf1c188671bc503cb1279058d8a9a6f5bc383b","6f78d39b"),
(7,"7410a51e62ed2fbe5d42690369420003853006f94a87a968beaa3de12271e46f6a32e3d8a3e9ae8ceafdef3e43a79832560025bc06f455b1abaa64922401f939","4c710b88271f7802a33d8137c0b7fd9652076ff899a9704a153baa67405bddc3","eed9f5a4d3e546c230cdfba48dd74a1be2d0ee0982ca5b51052e5b7aae81ff7ccbbfbc89ad7e673713596e23983b49b134a4c0eaced989a9c0954c24ac39c028","eed9f5a4d3e546c24e9e1974afe74a1be2d0ee0982ca5b51052e5b7aae81ff7ccbbfbc89ad7e673713596e237a6b49b134a4c0eaced96bd9c0954c24ac39c028","37f7eba8"),
(8,"bfa8109a3fae00905d4269036942000334c2a2d8c0f746548dced4a1110e939205af2e54eeda79978a5eb14cb668d863e6a7eb46959992175706aabbd9821a7c","da562874d24730a8c8c3232e8001bf71a97d476299a9704aca748cd67c5116d7","ead13087edef495385a642fe8dd74a1bdffa6ad3a17271c82ff274ae05bcea2aee01f96f4ca849a052bd49ea08505ab443218cca25a3fa6f47bde72368cb2d38","ead13087edef4953a37660ceafe74a1bdffa6ad3a17271c82ff274ae05bcea2aee01f96f4ca849a052bd49eaea805ab443218cca25a3dc9f47bde72368cb2d38","10123004"),
(9,"fd24e0c22e4b7d1e5d42690369420003a38e3e87ebc6fed5bff2eb46d07dcec94fac4f359c3578b184fc24b6ef512002103f0d1f830b3cc62625f08cb6e693f4","508cd4ae932b18bcb9f6870fa57993ea390c34e699a9704a4d1c5a6c29277894","61a2f741640ef895c4c25aea8dd74a1bc6bc2fc37aec45ef3dd44ac9ce77a440d68ece0813ff6081ade657601e0f17d74068edb6b928a8d69072c4f0d5c09983","61a2f741640ef895e29278baafe74a1bc6bc2fc37aec45ef3dd44ac9ce77a440d68ece0813ff6081ade65760003f17d74068edb6b9288b069072c4f0d5c09983","cbf3666b"),
(10,"1294c0a94957743d5d42690369420003d85204aee990f373080a38763454782cea7fa0009dd3c5bce514d26f1c9388114eb062fc2500ade14bbfdef2ae974552","3dd003ac0de3414f73cd67a6892caacc1e0b82ad99a9704a214a547aa2ee1198","6e84cc1c67f8f9ec4a0a32578dd74a1bfb4565c253e8f56ebfe1ea999aa60293a92b78e47fe3865f45b4b92cdd4e57543779746314b7c202eb413c2a820ac9f9","6e84cc1c67f8f9ec67da5027afe74a1bfb4565c253e8f56ebfe1ea999aa60293a92b78e47fe3865f45b4b92cbf7e57543779746314b7a432eb413c2a820ac9f9","fa2070a2"),
(11,"6d8ccbdad47a8b495d42690369420003338bb09d47f2a51d44e5b366693196843bbd2d75a0ee2f865146c39406cb4cd68ff84c598bc30beba8cd8e7dae55d3e0","5fffe35a3fa3e83be08ae89fac1e724e99847cb499a9704a25fa01b00a4514c4","7d68204015e09d6918498b6b8dd74a1bf112185ae9316739f0ffffb972af710d26cabba7cb2fa5fdec85796a2d8213175fa1c85d3a76b453e3b21e19ac47f521","7d68204015e09d693619a93bafe74a1bf112185ae9316739f0ffffb972af710d26cabba7cb2fa5fdec85796a0fb213175fa1c85d3a769683e3b21e19ac47f521","0ac912fa"),
(12,"8941c6513ca44d085d426903694200035ed309f339b278a8da42d3c1e99d7b33f32f78866181d1be06f3e2c989274bd489158305debabee2872081eb803ef7f4","18bc16024f439320d8026c4da2044694d312ac5999a9704a20aaeb58f3456a02","c6455e5aee20fbd808a9e0868dd74a1b24f2104fdfcd11170e9f304022c9e0049eb44ec0abe9c22f8ae589c396d3861122fb9aa5fcdb0def834178bb95906e8a","c6455e5aee20fbd82679fe56afe74a1b24f2104fdfcd11170e9f304022c9e0049eb44ec0abe9c22f8ae589c37903861122fb9aa5fcdaf01f834178bb95906e8a","70bf6e18"),
(13,"67c2c7e3b6836e895d42690369420003b428fbd14c2b30eb4916f0c1561e8f4a1480f7138c407ae82b202834802cc5757c2a958a4e74211fd6dcd25923ab8ddb","f10a86fec293301dfd89fa04a0593e0b001dc61a99a9704a1606961e8e5d42f3","a2e4a3b4ea1efba2955a43898dd74a1b43a2727d55c4791e97e9efb3eea535d33c6d4be7155178c70e19726daf86caac8ab1da8954067c1b6e1536f03268a35e","a2e4a3b4ea1efba2b32a6159afe74a1b43a2727d55c4791e97e9efb3eea535d33c6d4be7155178c70e19726d91b6caac8ab1da8954065e4b6e1536f03268a35e","d9364e5e"),
(14,"329411131fc262075d426903694200030f55c7db2a3e51551e220618929707f91ecff24968f84fb08c1f0dc07c3f10799a4e635052bd9f3687cec69f6a943994","b12115e5a24da17ff1ec16a26deae075ff578b0499a9704a50895b363d2a80cd","fbcc6163f00b4674b59fd2278dd74a1b9883ab636fda5f3abfaee3094f24f2f0bb55761f6f3b805b6337770b5866a0ec9db224831faef1d86dc628c557fccc7b","fbcc6163f00b4674d36feff7afe74a1b9883ab636fda5f3abfaee3094f24f2f0bb55761f6f3b805b6337770b3a96a0ec9db224831faed4086dc628c557fccc7b","a5c68660"),
(16,"2a071f2fe944a6ad5d426903694200037d3e24efc51485d8db8ca0dc6f466bc73a55d165511d7bdab218ff5bf4ca5b99a829fa1c41a7c2d0ac7fb94ee25ecc7e","93a355fb8c1d55a8a1d8a62e36e19c3f952a8ddd99a9704a3a0cda2928f024bd","0688be6edbf4b233cbd01dfe8dd74a1bb0f45ed22c633104ea8425ea008b6de768bb285ea49e50b1464d6fec35ef9aa71fc759f85ad0cf16b54ed2628a9f1c85","0688be6edbf4b233e9a03bceafe74a1bb0f45ed22c633104ea8425ea008b6de768bb285ea49e50b1464d6fec181f9aa71fc759f85ad0b146b54ed2628a9f1c85","8dd13828"),
(18,"79b6f6d4e95aba625d426903694200030cef368b7b76c13318693baac5a825079db95988d9234abd3787d3790098b1e5f4c0cb6afc8b6391b5fa67d32679f1c0","226471fde43fd61ac96f98ec50dcb34554fa3f1a99a9704a46941d27fd7af3b3","1312c14ddfd8272d73ad9d8c8dd74a1bbf7687006c611ccf7c76d91c91ac1376ab9e0a4b80d28fcd46bb6db3fd4d2563d521f4b7219d4205109ee3aeaaa2d7cd","1312c14ddfd8272d917dbb5cafe74a1bbf7687006c611ccf7c76d91c91ac1376ab9e0a4b80d28fcd46bb6db3df7d2563d521f4b7219d2435109ee3aeaaa2d7cd","3d1a0a71"),
(19,"85f5347907a660fc5d4269036942000386f9cd969ca8dafba298e2f2c893c24ac3f517701ac362e81e2863b40ab3312e8f3386ba9a39d7f9cf3370a4e3c50f52","b3f7a4ec6cd2b6849e61ba52ce0978558d7504c399a9704a6609db19dd051dd1","ccad778f07f26d81eb1abd228dd74a1b16f32f5841454af0af542f56a493432d60033ada48942c58d6287270260edc287fcd016f39053b594c8f170ed22684a9","ccad778f07f26d8108eadaf2afe74a1b16f32f5841454af0af542f56a493432d60033ada48942c58d6287270083edc287fcd016f39051d894c8f170ed22684a9","72be7756"),
(20,"1820bbf8517f942e5d426903694200039453aac899d9a475af1b4a4bc0fd5cf6abe73356ca34b74ed63abb7da596623a299f0e17e856d2e90fae50fe7f93618f","ffaebcff03087b53101a60de1fc2ba97e75492cd99a9704a68e729a0a0a7ccbd","a75b12805fdd237054e4f8538dd74a1b3a9048616ca6085aa470fbc6cc9152c94b50d8a66767c0cf8634c1afd1aa9aaee383f72b8dc6d25144212f9e73ef3831","a75b12805fdd237072b51623afe74a1b3a9048616ca6085aa470fbc6cc9152c94b50d8a66767c0cf8634c1afb3da9aaee383f72b8dc6b48144212f9e73ef3831","962f896f"),
(22,"e38ef6ec6427e1395d42690369420003f93896cb056ea2b721f4645aa02b3ef53cb5e1a8e2ea118777eeae327ffe2bd3d1c977b30e532c7965789617fe666746","f33e3bd1cda06b2dfbced6670e5c5c9e4e32b44799a9704aab82606ac0d65aed","08d86225cfe220788a4d08798dd74a1ba90aaf888ea75855675baea707f2cd548085541337526cc704366b62b643d7d47adb596ad6ef6ca91b40d10ae8be7afc","08d86225cfe22078a81d2649afe74a1ba90aaf888ea75855675baea707f2cd548085541337526cc704366b629873d7d47adb596ad6ef4ed91b40d10ae8be7afc","f72fb2b7"),
(23,"d010e17eef8c7dc75d426903694200034067dcb1500d3f2261e90115b5273d16173fc7a5b989c41741dace92158be0cfe3c0c80df8f7fa12214ffc443f406568","76e42efd39864fdb309386ba227afbc6d052f61999a9704a372ab5769171604c","823afc4dd01c98ae1e6723cb8dd74a1b1b83b71a1caec0fbb869a5028d5ee7d13c7abd9ab7cb91d1d4d87213c81564a32ec954949693cd6fa9a4f48be0ee6dc7","823afc4dd01c98ae3c37419bafe74a1b1b83b71a1caec0fbb869a5028d5ee7d13c7abd9ab7cb91d1d4d87213aa4564a32ec954949693af9fa9a4f48be0ee6dc7","84ae7ed7"),
(24,"0bd38980e8f82c515d42690369420003a701b7251b72e84531430dc681c623d98ff52bb0946a44faa50d547d3326a1170d5f4edf96272b6097d70e3b348376ae","d3eb83eb7b18ceb173e9273f4cf2b9a104253eb199a9704a746209474474b9bf","5777fa2929ecd36adcd4a4f58dd74a1bc81f263df175e088bce343988e15049a62d84c7783246b3f0d19023eb492db22f0ab9342c0f275103965856d41043bd8","5777fa2929ecd36afaa4c2c5afe74a1bc81f263df175e088bce343988e15049a62d84c7783246b3f0d19023e96c2db22f0ab9342c0f257403965856d41043bd8","f02db90d"),
(25,"43ca190ff45e892c5d4269036942000398f45d0fccf94f522fe493ccec938702716df9fafdce3de31238161774f50574840df147577bf5b1317f39e1b2a5a358","dce50d30d72ca09cb5dd6a6cc22f84d467ac80da99a9704aa5ffb93e8873c3dc","a99ab31ae00cfa2f80c0d30a8dd74a1b9e0be2e34c2ff54512248e907544dfcb585a2a28bf7c2861b5c1322ca84a22e7f77a74018511711aaae3afe4770ff8cf","a99ab31ae00cfa2f9e90f0daafe74a1b9e0be2e34c2ff54512248e907544dfcb585a2a28bf7c2861b5c1322c8a7a22e7f77a74018511534aaae3afe4770ff8cf","0800e07a"),
(26,"cdec037a66466d065d42690369420003875c9b35e1f0d8ef4cfbd324f4e57a646db36ed015c173aa8e2c71e6a8fa395aac4a4fba40825c6a43e7f2fd4ba573ba","99741a0e4a4bf1f2c0df32a68f875b89511eaca499a9704add21345a7f67d28e","8be2da8a1fdc8bb60da181b48dd74a1bf27b1cf75597bc631b1a9240d0df30c75b3859ffb0aa47f5cce774f9c5ced9e978dfa2d8466a6280e17673724b5a8f4f","8be2da8a1fdc8bb62b719f84afe74a1bf27b1cf75597bc631b1a9240d0df30c75b3859ffb0aa47f5cce774f9a7fed9e978dfa2d8466a44b0e17673724b5a8f4f","a5c240d0"),
(27,"9d88e12b71e829dd5d42690369420003edd4cf7287c7b552074c073fecf147d7be68ae059a9a84a3d0605b1cbcf8a04037b4ecd8d4548ea774a5759ba88f5b2b","34afd7b889152dc14b25d56559e87e47acdd8a8999a9704a400427933eeedb74","4eb88f3407e078c3ced845e58dd74a1baf1bc0be82d0a8d033ae6c397a5f5bd177a92a1fbf8b7ae58e684bc6cd1c5c127c79b26fb26a56eb6ea25259c98a9c88","4eb88f3407e078c3eca863b5afe74a1baf1bc0be82d0a8d033ae6c397a5f5bd177a92a1fbf8b7ae58e684bc6af4c5c127c79b26fb26a391b6ea25259c98a9c88","2a35531f"),
(28,"68901d00a8c5a6ee5d426903694200038dfd5949e135e4c11ca251de83a17bfe59d758a6509d25be18368d1b73d4d44c88bf56a8e7ac7a63459a371e62f1c015","2d64af6b0263b273eda7480d8b3168901e7a9cc399a9704a15e51ba423263bed","ee29c4181e0ed71b5589c1338dd74a1b392e015ae2ee89a1863b5bf490f10f61cfe1d9b472a4769f44526a6aaefb5ce89069d1c569be506be1b58d3833938958","ee29c4181e0ed71b7359df03afe74a1b392e015ae2ee89a1863b5bf490f10f61cfe1d9b472a4769f44526a6a912b5ce89069d1c569be329be1b58d3833938958","fb7efedd"),
(29,"7512466c0a5eb6165d42690369420003a3fc5b4e5d4b1031fb28bcb9f2b2aaf95a45dc42fd91fad4b73ba9bbd9fec149a7c8503afe633bc3e060c37f236ba299","d3cce2cbcd356a10b706051e50d8158a25fbb6ad99a9704aabbcc6d6e899ba23","594167c5ea036f1a8ab809968dd74a1bff811e256c85daf154f3fd7ada29f8e9b83c99d1eb59786bf44d460418db231d3d4d899658de714a01687406e400d723","594167c5ea036f1aa8882766afe74a1bff811e256c85daf154f3fd7ada29f8e9b83c99d1eb59786bf44d4604fb0b231d3d4d899658de537a01687406e400d723","80a70f80"),
(31,"803909843f8d71bc5d42690369420003924a79999568d5903b90f387e5333f7a8dc50eff4e97b3e401c769426078320091e5f3b0ecede5749c65ed64bd5b57c5","6c34d65efa1a296a1a532cc7115018a8698c306399a9704abb44fc8739e9ab15","3b0048d325e5f7d45dd34a3c8dd74a1b966bef9ea9cf1b70a7496e0b4aa3070647cb9bfcba6eb9a3a38f7819602347219c608e203abe37f4de8785d731816cd8","3b0048d325e5f7d47ba3680cafe74a1b966bef9ea9cf1b70a7496e0b4aa3070647cb9bfcba6eb9a3a38f7819425347219c608e203abe1a24de8785d731816cd8","2b827f6e"),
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
    n = len(xs); mu = sum(xs)/n; v = sum((x-mu)**2 for x in xs)
    return 0.0 if v == 0 else (sum((xs[i]-mu)*(xs[i+lag]-mu) for i in range(n-lag))/(n-lag))/(v/n)
def cp_lcb(k, n, alpha=0.001):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = 0.5*(lo+hi)
        t = sum(math.comb(n,j)*(mid**j)*((1.0-mid)**(n-j)) for j in range(k,n+1))
        if t > alpha: hi = mid
        else: lo = mid
    return lo
def fisher_p(a, b, c, d):
    n = a+b+c+d; r1, c1, c2 = a+b, a+c, b+d
    pmf = lambda x: (math.comb(c1,x)*math.comb(c2,r1-x))/math.comb(n,r1)
    p0 = pmf(a)
    return sum(pmf(x) for x in range(max(0,r1-c2),min(r1,c1)+1) if pmf(x) <= p0+1e-12)

def check_wit(w):
    idx, bh, gh, ah, mbh, ph = w
    b0, cvg, ma, mb = unp(bh), unp(gh), unp(ah), unp(mbh)
    cv1 = comp_full(IV, b0, 1)[:8]
    cm = tuple(cv1[i] & PM[i] for i in range(8))
    ps = comp_full(cm, (idx,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0), 2)[0]
    ok = (cv1[5]==0x99A9704A and cvg[5]==0x99A9704A and
          all(((cvg[i]^cv1[i])&PM[i])==0 for i in range(8)) and
          comp_full(cvg, ma, 10) == comp_full(cvg, mb, 10) and
          ma != mb and all(((mb[i]-ma[i])&M)==DM.get(i,0) for i in range(16)) and
          ps == int(ph, 16))
    um = 36 - sum(((cvg[i]^cv1[i])&UM[i]).bit_count() for i in range(8))
    return ok and um < 36, um

_STATS = None
def get_stats():
    global _STATS
    if _STATS is None:
        ums = []; ok_all = True
        for w in WITS:
            ok, um = check_wit(w); ok_all = ok_all and ok; ums.append(um)
        n1 = sum(SEQ_B); n0 = len(SEQ_B) - n1
        runs = 1 + sum(SEQ_B[i] != SEQ_B[i-1] for i in range(1, len(SEQ_B)))
        mu_r = 1.0 + 2.0*n1*n0/(n1+n0)
        sd_r = math.sqrt(2.0*n1*n0*(2*n1*n0-n1-n0)/(((n1+n0)**2)*(n1+n0-1)))
        nu = len(ums); um_mean = sum(ums)/nu
        um_var = sum((x-um_mean)**2 for x in ums)/(nu-1)
        _STATS = {
            "ok": int(ok_all), "sat": n1, "cp": round(cp_lcb(n1, len(SEQ_B)), 6),
            "runs": runs, "ww_z": round((runs-mu_r)/sd_r, 4),
            "s1": round(acorr(SEQ_B, 1), 4), "s2": round(acorr(SEQ_B, 2), 4), "s4": round(acorr(SEQ_B, 4), 4),
            "fish": round(fisher_p(CAL_SAT, CAL_N-CAL_SAT, n1, n0), 6),
            "um": round(um_mean, 4), "uv": round(um_var, 4),
            "uz": round((um_mean-18.0)/math.sqrt(9.0/nu), 4),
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
    if t_idx == 0:
        wits_chk, ok_t = len(WITS), st["ok"]
    else:
        i0 = (t_idx * 2) % len(WITS); i1 = (i0 + 1) % len(WITS)
        ok_t = int(check_wit(WITS[i0])[0] and check_wit(WITS[i1])[0]); wits_chk = 2
    return {"trial":t_idx,"message_a_hex":ma_hex,"message_b_hex":mb_hex,"observations":{
        "all_28_ok":ok_t,"wits_checked":wits_chk,"seq_sat":st["sat"],"cp999_lcb":st["cp"],
        "ww_runs":st["runs"],"ww_z":st["ww_z"],"seq_lag1":st["s1"],"seq_lag2":st["s2"],
        "seq_lag4":st["s4"],"fisher_ab_p":st["fish"],"u_mean":st["um"],"u_var":st["uv"],
        "u_z":st["uz"],"u_max":st["ux"],"u_lag1":st["ul1"],"barrier_ok":barrier_ok,
    }}

def main():
    req = json.loads(sys.stdin.read())
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[run_trial(t["trial"],t["seed"]) for t in req["trials"]]})+"\n")

if __name__=="__main__": main()
