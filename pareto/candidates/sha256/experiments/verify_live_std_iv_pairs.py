"""Organizer experiment: independently verifies 16 distinct live Standard-IV 2-block (8 Tier-1 + 8 Tier-2) v3 pairs."""
import hashlib,json,struct,sys
M32=0xFFFFFFFF
K39=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
DELTA=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
A4,A5,A6,A7=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9
E8,E9,E10,E11=0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4
W14P,G16,G17=0x43768778,0xbca1c321,0x71e9ba98
T8,T9,T10=0x087ff000,0x03010000,0x087ff000
T11_T1={0x2000be60,0xe000be60}
T11_T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0}
LIVE_PAIRS=[
(1,0xc08d1df4,0xe000be60,"436e34d868c9e238ce4434c7fb11c4513cab272ad8279dd57742a4dba42b76e3e1223318cff61ada30047aadf086a59f25847dfbadff19a005543bd30ba9871c","a960a096023e846a058d915b82dfa86e278afaa69458d4c0989bfe1025c881d58733af340aa4010d4ec7444dd6a8b6c0e81e9d82aa6e62c3437687784890b65c"),
(1,0x008d17f4,0x2000be60,"41549b0ab921d092ba3d3dc8659b71332de6bb13eb949ae4582e71bb01d4520d3027dd254227832785fdc1e68dbd99a863fad808add295cb9a27e6d9f675a307","a95e805628bebc1530749b4d212f57b183859dee110796d97f92474fca04d22829a91c02ffbb6d8240763eca76ac76c0e81e9d82aa6e62c3437687784890b65c"),
(1,0x008d1e14,0x2000be60,"27a9da4811c22e26a339dd234fa92c268cdd5f6e27698dfad1fbdab4fcc0ddecfebaa36c8500d33f7adabb50b16da21e1304dab2793482eed59008e17455ef97","a961bf2ebe1af6f5cf57d7ffe4bf65b9d1cec65253921f3904b56bc6c254113ab7b85b413efa0aca524b93a776a87668e81e9d82aa6e62c3437687784890b65c"),
(1,0xc08d15b4,0x2000be60,"f2cb6043009fa993f06c4e6b6955fe2845f9870ca7c5db6b8133abf2ba554883da607a90e95feabbbd81e94d7a1ccafef40b963c3d252f27aaa9a1a0fe4d9086","a95e604e9be658081edc365ba3c9b559c54e4fba3b9c683906c6bf22fffca38d1df0f2ccebb64d17cf9ae00936e876e8e81e9d82aa6e62c3437687784890b65c"),
(1,0xc08d17b4,0x2000be60,"fc70bcc6e6990f7b4167e425d94a705901cb2b69cc90d66c0e75efb37ae138167ff9a762c1e108e8e547b148ed14e0b2268997928f2a97fca1288b2c0f7972ce","a95ddf9ef686e1d9f86b6fcc63d44ea3cc4f9bf5d7a2aa44bdc57f0b09db632e10cc0d5b6ab442b6d05cca0cd6ac7668e81e9d82aa6e62c3437687784890b65c"),
(1,0x008d1db4,0x2000be60,"bfbe80c2a0397d0013bca53aaf6870da64fff192cb5271eafc269fcb0fb7bc608bd79fcde43cdf8c2bf495a6b454cd2c6a138683f29638c4132baf75460bc10f","a9613ffe943bd29850034789d4e9dce293f258ca44ea8cb7125de5b19a1db103928e41dba8f365b7c674240bf6a876c0e81e9d82aa6e62c3437687784890b65c"),
(1,0x008d17d4,0x2000be60,"cde6776a2afdfbc326b499d6cce66d4546b309161e9807bfebb464e0b3e303ca225137fb8c820384b610647ab60af67203a946ed830284cee495800db892996d","a95eff4638e32cfee5868d3e688fafa70aed491cb5a625a343acf8e3abdcefae1d61bb244faca16928da9e4776a876c0e81e9d82aa6e62c3437687784890b65c"),
(1,0xc08d1814,0x2000be60,"255b2f6da0b1ae6202394b7529354971357041352f3e78302c72b80fbb3474c642633a0f2f4ad9e2bc85d90a1dbf46d5490c502221a52de4c8b04e3023f20273","a960bf16259fb62ebce1ab27437b1b50f3894f75e5f0a5129d73072b2f6ff92c1ba79519ca89cec9cc2661e9d6ec7668e81e9d82aa6e62c3437687784890b65c"),
(2,0xc08d1bb4,0x2000bde0,"04534e33076af83a54dd6d6bf18000450cfff74769566e38bfab5b2516bcbfd2cd35868c7d141b96a417a7fba6a235394354799c5f94d8c227314efc0e02e06c","a95edf5e7024c7949df1440f256910254d0cc173237a6778df6f289f51809629916931e568fd21db56473c18d6ac74c0e81e9d82aa6e62c3437687784890b65c"),
(2,0x008d17b4,0xe000bde0,"2ff0ad6b1ffe83c5e142c57948739e211b1bdb54293532bd92fd221fd8475712cb21db41bdd5de19c3db14b962bc2b5f81845a2c432f36ca4ae1e1e452c3a0de","a95e3f1642da037f9f84884a7ef016f066c91f3500884a248726535dbe32e5b9901f3cb509fe6ab83c3aedaa16e8b4c0e81e9d82aa6e62c3437687784890b65c"),
(2,0x008d1814,0xe000bde0,"52de7a759e65df638b0bcdff13d48ca481468cba7a148ee8b417e328ed8c20d2bf61d591289c3b0b35bbbb8d3033c9e5f49749688da79079579283e176f350bf","a95f7ffef553f96b48649c6094756a33f002033802b304343623d5363af260100a0f1d0948e429244019ef0996a8b440e81e9d82aa6e62c3437687784890b65c"),
(2,0x008d1df4,0xe0013de0,"41bf406648408a6d85d9a7c9800eebe182dc2fce26fbec01352739fb58838565cf4c11f7ed4215650227b37e6b78f8c05fa6b28475f4bfdbeae4a31e8e3e5e5e","a95dded6134df8fdb24f4a8288e9bc53202c832ffeb124974aa02d3b212eb73f07979302f98f8f9a4f165ccef6ecb441e81e9d82aa6e62c3437687784890b65c"),
(2,0xc08d17b4,0x20013de0,"2d2190a05e21cfcb514529c4827401effea08d1429e7a0183582a9e68ef510b737ac9b6b83d72bce87937564fa67adbef40697bbf2dd37438d5da11a43eb5d8a","a95f1f0eecd4d5c60aa7bccf7e7c84aacf11831b7e612e96c071502d55e9adf4a2f7cd91dacc2779c6aae11256e874ebe81e9d82aa6e62c3437687784890b65c"),
(2,0x008d1bf4,0x2000bde0,"2d67dd0a6cee42746805970dedd8f857b31564a0cb5f17c95e50abdecf37b8075be4b305669ce30a1202bfc26f82fce4596bc3c59640371872d963f43edcaa16","a95ebfbec20c4f57f8d0574fc11176347d218d7147497722fa65e8be9c26e2000fa5c663dbeeacf8ccad8d5716ec74c0e81e9d82aa6e62c3437687784890b65c"),
(2,0xc08d1bf4,0x20013de0,"1dd8e2974baa29808a800d9b001063e252f5ae10790cdabcad5e67b26ba51165ce1c4cde79ec4eac4fbaf663828db3e120cb0cab9316430ff0f36fde68ad6181","a95f7f261f3ba2664a0369f746e55f333a6c60e589a84b4a39423d5ddbce80cc05cb4f1258bdcac1c70cd54e56ac74c1e81e9d82aa6e62c3437687784890b65c"),
(2,0x008d1bb4,0x2000bde0,"6ff2153ef94de59d23378e177fb80dcf8a2643bb5171c9afb87f6da21680f875df3d13066eaa2e5eb8bca274f5dbea9a7fbeefcf15403d132003ecedcd4b8c2d","a95fbf1ec753f9b11aa24802e089bbbc1dd30aa2975bd3e7cb8f6e9e350bf71902396874faf5667ec73cac38f6ec74c0e81e9d82aa6e62c3437687784890b65c"),
]
def rotr(x,n):return ((x>>n)|(x<<(32-n)))&M32
def S0(x):return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x):return rotr(x,6)^rotr(x,11)^rotr(x,25)
def s0(x):return rotr(x,7)^rotr(x,18)^(x>>3)
def s1(x):return rotr(x,17)^rotr(x,19)^(x>>10)
def ch(x,y,z):return (x&y)^((~x&M32)&z)
def maj(x,y,z):return (x&y)^(x&z)^(y&z)
def sha256_r39_trace(cv,m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
 A={-1-i:cv[i] for i in range(4)};E={-1-i:cv[4+i] for i in range(4)}
 for r in range(39):
  t1=(E[r-4]+S1(E[r-1])+ch(E[r-1],E[r-2],E[r-3])+K39[r]+w[r])&M32;t2=(S0(A[r-1])+maj(A[r-1],A[r-2],A[r-3]))&M32
  E[r]=(A[r-4]+t1)&M32;A[r]=(t1+t2)&M32
 st=[A[38],A[37],A[36],A[35],E[38],E[37],E[36],E[35]]
 return w,A,E,[(x+y)&M32 for x,y in zip(st,cv)]
def build_s0_inv():
 cols=[s0(1<<j) for j in range(32)]
 aug=[sum((1<<j) for j in range(32) if (cols[j]>>i)&1)|(1<<(32+i)) for i in range(32)]
 for col in range(32):
  p=next(r for r in range(col,32) if (aug[r]>>col)&1);aug[col],aug[p]=aug[p],aug[col]
  for r in range(32):
   if r!=col and ((aug[r]>>col)&1):aug[r]^=aug[col]
 return [sum((1<<i) for i in range(32) if (aug[i]>>(32+j))&1) for j in range(32)]
INV_COLS=build_s0_inv()
def s0_inv(y):
 x=0
 while y:lsb=y&-y;x^=INV_COLS[lsb.bit_length()-1];y^=lsb
 return x
def projA_21a_8b(a):return (a&0x0003e1f8)|0x7ffc0e07
def projB_21a_8b(b):
 base=b&0xf77be9f9
 return base|(((base>>29)&1)<<1)|((((base>>19)&1)^1)<<2)|((((base>>31)&1)^1)<<10)
def verify_live_pair(tier,exp_fib,exp_t11,b0_hex,mx_hex):
 b0=list(struct.unpack(">16I",bytes.fromhex(b0_hex)));_,_,_,cv=sha256_r39_trace(IV,b0)
 mx=list(struct.unpack(">16I",bytes.fromhex(mx_hex)));my=[(mx[i]+DELTA[i])&M32 for i in range(16)]
 wx,Ax,Ex,_=sha256_r39_trace(cv,mx);wy,Ay,Ey,_=sha256_r39_trace(cv,my)
 u=mx[1];B=s0(u);got_t11=(s0((wx[11]+DELTA[11])&M32)-s0(wx[11]))&M32
 t_ok=(got_t11 in T11_T1) if tier==1 else (got_t11 in T11_T2)
 ok=(mx!=my and B==projB_21a_8b(B) and ((B-u)&0x1f)==0 and wx[16]==G16 and wx[17]==G17
     and ((wy[16]-wx[16])&M32)==0xf7801000 and ((wy[17]-wx[17])&M32)==0xc0000000
     and all(wx[r]==wy[r] for r in range(18,24)) and (Ax[4],Ax[5],Ax[6],Ax[7])==(A4,A5,A6,A7)
     and (Ex[8],Ex[9],Ex[10],Ex[11])==(E8,E9,E10,E11) and Ey[18]==Ex[18] and ((Ay[18]-Ax[18])&M32)==0xc0000000
     and ((s0((wx[8]+DELTA[8])&M32)-s0(wx[8]))&M32)==T8 and ((s0((wx[9]+DELTA[9])&M32)-s0(wx[9]))&M32)==T9
     and ((s0((wx[10]+DELTA[10])&M32)-s0(wx[10]))&M32)==T10 and got_t11==exp_t11 and t_ok
     and ((maj(A4,Ax[3],Ax[2])-ch(E8,Ex[7],Ex[6]))&M32)==exp_fib)
 return int(ok),b0_hex+mx_hex,b0_hex+struct.pack(">16I",*my).hex()
def main():
 req=json.loads(sys.stdin.read());out=[]
 for item in req["trials"]:
  tid=item["trial"]
  if tid<len(LIVE_PAIRS):
   tier,ef,et11,b0h,mxh=LIVE_PAIRS[tid];ok,ma,mb=verify_live_pair(tier,ef,et11,b0h,mxh)
   out.append({"trial":tid,"message_a_hex":ma,"message_b_hex":mb,"observations":{"live_pair_valid":ok,"t11_tier":tier,"msg_len_bytes":128}})
  else:
   raw=hashlib.shake_256(bytes.fromhex(item["seed"])+b"r39-v3-live").digest(192);words=struct.unpack(">48I",raw)
   _,_,_,cv=sha256_r39_trace(IV,list(words[:16]))
   C_e0=(cv[3]-S0(cv[0])-maj(cv[0],cv[1],cv[2]))&M32
   C_w0=(C_e0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K39[0])&M32;C9_star=(G16-s1(W14P)-C_w0)&M32
   derr=fh=0
   for k in range(16):
    A=projA_21a_8b(words[16+2*k]);B=projB_21a_8b(words[16+2*k+1]);a0=(C9_star-A)&M32;u=s0_inv(B);w9=(A-B)&M32
    if ((s1(W14P)+w9+s0(u)+a0+C_w0)&M32)!=G16:derr+=1
    if ((s0((w9+DELTA[9])&M32)-s0(w9))&M32)==T9:fh+=1
   out.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":{"fresh_cv_decouple_errors":derr,"fresh_cv_f9_hits_of_16":fh}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
