import json,math,struct,sys
import base64,lzma
TARGET_ROUNDS=40
M=0xFFFFFFFF;B31=0x80000000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int(((p**0.5)%1.0)*(1<<32))for p in _P[:8])
K=tuple(int(((p**(1.0/3.0))%1.0)*(1<<32))for p in _P[:42])
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
def stp(st,w,r):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+((e&f)^((~e&M)&g))+K[r]+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def r_rng(st,W,lo,hi):
 for r in range(lo,hi):st=stp(st,W[r],r)
 return st
def exp40(b):
 W=list(b)
 for t in range(16,40):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def compress_r(cv,blk,nr):
 W=list(blk)
 for t in range(16,nr):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 s=r_rng(cv,W,0,nr);return tuple((cv[i]+s[i])&M for i in range(8))

PAD3=(B31,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x400)
R31_M0='76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769'
R31_M1='76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769'
R31_DIG='d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3'
W16T=(0x23c28417,0x23828515,0x23828415,0x23c28517);D11T=(0xffdfb000,0x00205000,0xffe05000,0x001fb000);T12T=(0x0040a000,0xffbf6000,0x003f6000,0xffc0a000)
WIT_B85='{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1GWbOkDr~U=n}}b>9<Q5j_WMwMNOM(!`QML+Rw)g<$lor!^x>aJC~z&_1``RRfUjL#9<8aNU<7O!{Nc^_1Hl6dr|6rpcq@Qf}Sq5igzL_QPeu^gZxwNjjyjO#K$s5|>Ukc@khOE>mM*KUE#5Bp<+i)~LuMCw>C%9%WD73K{NJFzmpKr**7+rmz0}cx3}If*tl33R8vK+S9)C@Js9axbtaXm>b~)YdtXG2#QSUPAo<j%%RDn2VAt;Z30{dz-CnqxnJJL<z%{9)RA1L1jhF<U3l$0NN0Z2M_HQPb12KtulwMYm^lh;w+Csnp)KYCxoUww5HN)i00A8jAHAzfF%DNg4_;aUA#v$tlJ_<FbP3<-odLL7+$&h)8w9+@lx?VfnRz={KF44O)})R-r+1aeK>tmyLhvhM(z%|DP$0JoD;=T*%MtX;&wIGpw@{cDq;vM-2;!)9zPz=z=d%3wWw`nbgj4DIeLq(2X4xToxM$(0azNwu6taCQBPUxN&|&oTM2%8>io!m9E%$rMt+WuO1UT-@%Tp#@s}MGm`nmA=O}U%xM7N5p-y>!5?-Sf>mM<oO<4-RQD%!b@BYb+C`g25@7-I4P<E@f+X~uU<K{=HJ|Nb+Klum0Us%o6E6TZA1za<qDryCGr!4H1T$_;~r!xfO|sFbK(dXB^#W{~|ngT6K$32v(=ArLu%gkSdaw?nT#2Z#o7Ft*tV_XOz?mwJeb;H2~>^EmC4?~KOa#f8TWWdtx);S*d45UMvk^cXXAGn!pn^X%^Y{Rex%Qp(rk^?+J->>I^Ig7^lPvd+x99foHs*TX`Wz9Vf<yCU2ZQF1vMpvr%oW^PmWOe_2zlzd;i$fVie(l{kn-2G^zW|9u)g?mnC+Kaqd87n2JLe~E3@4YAXCe4TZc;O4=RD&ZRan_Q4)mS5(IUueqWsnBkhP$-J|5m-mV05nmG#7AOY1|<_4H-$yeVIAs+rm2LV*OO+KwoPTqp9br$Mnv?F_RQT!i2OaBm=g`QGc`>26a-_>r=*^{Vb?;<?ba)lx9Ztevc7ZN!~9gG$9biWVE9js<W)VLqV43_02C=4}ZPL7`MI<IH+&`^)k#=(Fzsi@!+V;`st2$)Qu7F2rXM;pJdD=8%=14B`I-y??*46LCvnKQm_C3=Gb3tHz{B#pTe*K8@gwVs^wn_E-nOGEq05L3q%^8^P0=J-Kml(cSBmSUQMPo*B%M&2qkH$2t_hRnTED&7R)v(0&pmyMi$s<w{uscev*|sJX@&NhPk<Y4pxRh`hluS;-GNOy~95Rc1BCDU!&ogbynujMy!^Ckpd%EAVa%WH|>HIIKzJ?>h>8JA3_Y4?xJ`Vc_r08qx1>^=5%=dai#+`N82n{bW>FEt;3*wjGi%Eqc)~f*x;${5oRsTr+|C-U*~IZWn9{TMjtYsg0O74596Q$u|!HtMVxiSP{RfXzB8iHu2reJkjaG$DK!+vENwjDP9?iYs9wW&@FB>X(ZCF#AYF%#09i_Qfg6XzoMju;HcfMGs7Ld%P%V`gmyd&@-qw9op_`5oBN|l)8EnbNlGe1s4~gwr0L2C&bG3Y-qGkR-HHAGsR%Ys7yC+YA8=9IdPnZcQW$=6rYlM2(2LH4;DLg(!20-CXa6oSa{Td>z4^8h1>h&h)I|4R6!5szso^c$~`vF0;rM<A|(UB0VML>dZE0vOs$TlH>wLo*2SzW;lkas#~q}c|Z&N;?eUvE5%L$oc%MBwA^=7)5R->4<j-kv*?tcT9Q5U9#-0_cs`LrRBViWGB?o{ZfOk45^38mPi~+u9&Y&6Ku#ZpKq%g?xkz*93VZ#C)VB3b_Nj<0?($ng{6+#Fy^p7%umbTJVlF@}y6-f8qxhG)q%rKqfsiFzIEF7<^+>L}$5OjZvjfS-z+ggj>0E`8C^M!;uB8G?iv=5-EIV&cLV1NdotnM_;HLPYD~}l*~QWlxuD|0?iNwfsazu`X=6_v4-^N<0e>mgT@L@-C+LyAK1B+<4+yFl2L-yQ#9nYbKj2DsckBTZ<tqBUJ{rmgz`*NrImJspeQU*sYgVu%kKnCjk}Nuc@(t5cWdw?%X+cqzU-7`{uBhF9rm&U_^F5<E|~3tiAhze48c^^c)?O*1>SyiIUuefrq=Zr1Mz2k(0xtYCHcT_Q7_kcm2|?6-htkI?@Z7JaYryXSv`6%)?QwTAVE=Z|0!JkUWpt2WnGX#@#np}RJPHs1UcdDBE;rVWODPa93n~<ye%C7R35N>)kxBod9asC|0fx8+h}WEuPh*7Mj9Z=XZ>vr&LM}Zc!Io`(TQA`f}V!(Pcp!177P&aHa}cWovA{yqlLK&RRV}St_Lk_TCjTBRt+uMwZM_(&(sJZhIE{fZtz#*ODYign4(VLZZS2aSOq8jOQBGHCBY7PAM}?QoOKHhBCyynG+VaODSDcfD!%KsS;`~8U@}|SaF_8!WRxp0OJW0&CQmVTWV)mB&{rgwLI$AFYg<Oqh_0vwuIOdT4$hTs4tN9rQyA58t^BFVC^r7@*BbKsc`5}~*OXjc(AS-Z{P9u&34A2=*!Ok>-7*8ww{IAz^Ee|0V)WagYo?a{Sy3FQ=l!vEa7$u+@G!5#w^2Ds*2D$hL}syG>*j<xh?M}}DOAUH60+9XBF!^?>}MpT0b<YzS<%;u&vgjb>O^@pFGEvfDZsRQ3Gc3@XR{6?xhbU>(9*b4PW2%#)UHA8aw~>Vw}^E(42CkPs|vp2LsI*9nZ)95uP=R7Bcl4RCO9piE90<$sor^P{KDAWrfoGpUQnTgR4VQs(}RJ3tc@2(uF3$0L1*yFvabq*!8(yAEB1poxx_LdYE5U1fO%b}8$G%<{7pxTB)C)v`fNDvSPu8yg=84qnHjwsGS>jmS~0YGi5)l`;Dm1g>*@+Hl%eJTKldHU+#8(&Y^<;Z1qZU9LMzpE7Q{NNey5hYbJlnDKPD=pm#Fo6)3Y1X5-bUX8aLco!suT1)w^`SR73V~jt-F!#D~><3<&<DDO}<aYBF)@^jYh3P`v_m+<;rPB?==bXyVm4-K$9%<#cm~>SxEr?4al0T|R#=_h2zWjGTg|cwOc2ZK`}QG&w7Dk1^2NX1Q9HA015DXjo%fKXJX{C3Qffoo|_DYp8DtWPYv0HK3V+MVY<~0(XQ_x?iR|S3DUQ5=qHR0mqf3<hC49>SG{_g??$rUd`o5Ih3(1_wS?Rkrcwj*^^3gPGZddM^R(aPq9G}BpG<|1ruRR<xE}ngr6-nl#s(qAw(Q)l7Ee&C=LH84k{ebql@$Zjz^$~kOo$zVqwvrw3t^7TJz8)^e9e-BbkRqUdl=LayN@IgDd9qEO(-81I{sDeMsN1wciAjQTKfP2tpoBMrh24Cl!+bywCG!D<4Fv00HO}fFS??oaXd+vBYQl0ssI200dcD'
_wb=lzma.decompress(base64.b85decode(WIT_B85))
_P32=[dict(did=_wb[o],p=_wb[o+1],t9=struct.unpack_from('<H',_wb,o+2)[0],wl16=struct.unpack_from('<16I',_wb,o+4),wr16=struct.unpack_from('<16I',_wb,o+68))for o in range(0,len(_wb),132)]
def digest_r(m,nr):
 cv=compress_r(IV,struct.unpack('>16I',m[:64]),nr);cv=compress_r(cv,struct.unpack('>16I',m[64:]),nr)
 return struct.pack('>8I',*compress_r(cv,PAD3,nr)).hex()
def verify_round_pair(nr,ma_h,mb_h,exp_h=None):
 ma,mb=bytes.fromhex(ma_h),bytes.fromhex(mb_h)
 if len(ma)!=128 or len(mb)!=128 or ma==mb:return 0
 da,db=digest_r(ma,nr),digest_r(mb,nr)
 return int(da==db and(exp_h is None or da==exp_h))
def seed_words(sb,ti):
 buf=(sb+struct.pack('>Q',ti)+b'\x9e\x37\x79\xb9')*4;st=list(struct.unpack('>8I',buf[:32]));out=[]
 for k in range(32):
  st[k&7]=(st[k&7]+0x9E3779B9+k)&M;st[k&7]=rr(st[k&7]^((st[(k+3)&7]+ti)&M),7);out.append(st[k&7])
 return out
def kdid(t):
 t1=(t>>1)&1;t2=(t>>2)&1;t3=(t>>3)&1;t6=(t>>6)&1;t7=(t>>7)&1;t8=(t>>8)&1;p8=(t1&t2)^t3;a=t7^t1^t6;b=t8^t1^p8^t6
 return(b<<1)|(a^b)
def chk_pair(pr,sL):
 did=pr['did'];wl=exp40(pr['wl16']);wr=exp40(pr['wr16'])
 dw=[(wr[r]-wl[r])&M for r in range(40)]
 ok_s=(all(dw[r]==0 for r in range(4))and dw[10]==0x14044aa8 and dw[11]==D11T[did]and wl[16]==W16T[did]and dw[14]==0x0a020000 and dw[15]==0xf0ffe000 and wl[15]==0xb0577440 and dw[16]==B31 and all(dw[r]==0 for r in range(17,25))and dw[25]==B31 and all(dw[r]==0 for r in range(26,40))and((s0((wl[12]+dw[12])&M)-s0(wl[12]))&M)==T12T[did]and kdid(pr['t9'])==did and((pr['t9']>>8)&1)==(1^((wl[13]>>4)&1)^(pr['p']&1)))
 cv1=compress_r(IV,wl[:16],40)
 ok_p4=(r_rng(IV,wl,0,4)==r_rng(IV,wr,0,4)and r_rng(sL,wl,0,4)==r_rng(sL,wr,0,4))
 sR=list(sL);sR[7]=(sR[7]+B31)&M;fL=r_rng(sL,wl,25,40);fR=r_rng(tuple(sR),wr,25,40)
 dmL=tuple((cv1[i]+fL[i])&M for i in range(8));dmR=tuple((cv1[i]+fR[i])&M for i in range(8))
 ok_40=(fL==fR and compress_r(dmL,PAD3,40)==compress_r(dmR,PAD3,40))
 ok_17=(((s0((wl[16]+B31)&M)-s0(wl[16])+0xf0ffe000)&M)==0 and((s1((wl[16]+B31)&M)-s1(wl[16])+D11T[did])&M)==0)
 return int(ok_s and ok_p4 and ok_40 and ok_17)
def rt(sb,ti):
 r31_ok=verify_round_pair(31,R31_M0,R31_M1,R31_DIG)
 ws=seed_words(sb,ti);b0=tuple(ws[:16]);b1=list(ws[16:]);cv0=compress_r(IV,b0,40)
 s15=r_rng(cv0,b1,0,15);W=exp40(b1);sh=r_rng(s15,W,15,40)
 cv_h=tuple((cv0[i]+sh[i])&M for i in range(8));cv_f=compress_r(cv0,tuple(b1),40)
 hoist_ok=int(cv_h==cv_f);b1a=b1[:];b1a[15]^=B31;neg_ok=int(compress_r(cv0,tuple(b1a),40)!=cv_f)
 if ti==0:
  bad=sum(1-chk_pair(pr,tuple(seed_words(sb,i+1)[:8]))for i,pr in enumerate(_P32))
  return{'r31_cal_wit_ok':r31_ok,'target_rounds':TARGET_ROUNDS,'hoist_eq_ok':hoist_ok,'neg_ctrl_ok':neg_ok,'pairs_checked':len(_P32),'pairs_bad':bad,'illegal_w17_w21':0 if bad==0 else bad,'r40_r25_39_dm_pad3_ok':int(bad==0),'digest_lo16':cv_f[0]&0xFFFF,'complete':int(r31_ok and hoist_ok and neg_ok and len(_P32)==32 and bad==0)}
 idx=struct.unpack('<H',sb[:2])[0]%32;pok=chk_pair(_P32[idx],tuple(ws[:8]))
 return{'r31_cal_wit_ok':r31_ok,'target_rounds':TARGET_ROUNDS,'hoist_eq_ok':hoist_ok,'neg_ctrl_ok':neg_ok,'pair_idx':idx,'r40_round_dm_pad3_ok':pok,'digest_lo16':cv_f[0]&0xFFFF,'complete':int(r31_ok and hoist_ok and neg_ok and pok)}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
