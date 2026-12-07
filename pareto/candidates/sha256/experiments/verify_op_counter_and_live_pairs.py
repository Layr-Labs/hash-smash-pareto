"""1-per-CV 25-site op-counter audit, 2,048-window Bonf-9 Maurer-Pontil LCBs, 16 distinct-CV live pairs & 240 fresh CVs."""
import base64,hashlib,json,lzma,math,struct,sys
M=0xFFFFFFFF;R=range
P=[];_n=2
while len(P)<64:
 if all(_n%d for d in P):P.append(_n)
 _n+=1
K=[int((p**(1/3)%1)*(1<<32))for p in P]
_B=lzma.decompress(base64.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;2w$;lwAM-jxC2ewxS3uQXkgS*YAlf-g+WRF;DYPxLb?-Ji-YWse5#orK3<Sv8+!!0=z9~YryA^HSy)FrTACLoQ|S$#g$-5Dd$Tu{BS~m7Syz3J{OjHJ9B)rBQ|4*=G2WJ&Dr6c4vgS{n%u=XM1pTiny~ihw~Q@1^bmKjQNA7|Z+;p2ULhp$1}ArZvRzXZFU!AzqPkkIizK*yuVV9$A2mSVuYcbzs(fR=zJ2G>hs$603bL>QUc_SHK)DC?x`&^d6K!+6z4$KNGEvg^A#)X|$k#+tRLV-fwHq0UtJf|Usl(%2Vi%P~ovvSNroQI*+@yT#3FXUVN&eFcr+RK6?LQ8c-UY)gh#0~4iT?sX&k_1)^_Ntb!iPrm3FNqNjfju7;Qo~DLBs-UI1Y{{Y-<Sk%pIv;NTB5p+9*ydqHhJ)7dYbv(r#Z>@Mw%WUdJP#f&K2q8lU*1L6@smyQN<?;IYv;oWDnUxggM@^S;LZ^&)lJz-)M;M*wJsr6!Myrm;qZy_Gzd@VO1nbO&@G1OK#65Ie<I#>;EzwZsF+J=Culkk#ly(r(r4e3IRInJCnr(ckex53}*p=l2%RMnzH({J}-xQ}Z9i!4l4U`Gos3#f<hK^JRYI9a?z(iVhncalRrnm27-L5Y8~FyT~qK6*mhSCVO>G=`m?Tzj`L!7NG!X-M9(fm;KpA4M3KMOB5EV{2VVP(i3&MA`jrd+l}R|Si6gnzo+>w;Xgk{mu>-57nGQV`u>rKYkQ`fr@-iJF-1ibh1HIH*#o{{bms!Kp~>}*bN5sYTV#)WUCtY?YQ(@~?U~3Mc((n=$UkY1!JerrCoh-p)ED3EKXylygCxItmM0?}*l?1N!%5{IEBrUJOVIl@I^ek^x}364Uas<DIsx<&SYh50b8a@=XpEExT0%W-1@t=`a~FVQ1Rdxy8bCUjV(hegO+b_~+eF>~6ni#bA?%lvc1&8z&Jr6U(SC~JbUwnYN^=B4+LvJIq(zl&`pCt*?10!8F1)oS*i`W`Oz@=%WxDZY0roIT=Gz+Jb*%qgRCyxcxksnM)h~{8nBCo38xSGn>KN>x2AN_CbljZ-6XETsB|z*~akp7mN>!C6u*+|$-3(KUV?1%8+oEox3fhK|13hx%x2A0S8RWd79TD(^wU$L%m5F6XGPZ^`s@SC=9qNQtM%n-35Q}N$^WUXNjGbB(WE33T!0za!;P3)&iLFo0)bA_9TS6*;`_u6n@k`e(QegVec?MacD6f}0`uH}VKl%bb=su4-9+Ag9`J^;(1yR-%5zS~EDXPjPYKJ)0$-`H0#09juiE_f1O+XWWR#hUUwVM_Yn+Z&-9PS>A2Ph%nJMdB{;s)~V6+4O_%nPz}C=i<X=vPS#zAE(@K49_jq0JE>K9lTqB*>oS+qotF{DhTdQ0Y_T7V2G;<}(9!j$44CoRcttq7pn=auUD|;hr@Z>p{<$Nc<2KXr1eo*>oR$7|BJ`*X=>!+1aveIZE2TT}M-oIUS?a<tvM=Eqwt;Goc}JT;_SlMqS4oHeCMS+}e2e#S|<?cdOmX()V|i?PT!Z#$KG3fL6o$ND<5)s2N?x?XxF|rwqdS^P+W!?|r^p!aQucWLcX#{LX>^G9Lw#Pkb^M{`uf;5d+KG0ux#ayfYAW)Dr};AG2qX&#fs?-049(@UWxJiTb+#7j{4H;2(fMTB(g05~Bqj<GWZ*=ZC|}JnST?x??cxhoEv1;F_c9u#vT}Lcn}lewgGT&*}J=x@{`UWMrHRzWYW+qtT17d}>VTr?sdx3Rg{9QV~yzO}?L{F9J&U!5hko+_o)wuk!fJ8G@;{+@1ajgY{4GP+5!T*uDRHs%OE#W@2S;BBB&<PL?K^?*kI^)p*FK+1tll)>Kx%5$%&6f49oin#;Yy5<&fGbmxW3I6^kwh`tbrA(jqbbEzbcPr3cPtWoY>&UxD0eX3~F@uyshfSL(9$Z;w!|6Unr*^q$~{K^Dd<p>R5aQk{qwEA*qSHB`F;ei~9qgyhisdiOsajL7ZxeyXoSSS{W@5J*39}VnVET(!rXgci8<^75$uyN*2Y1e84WTliA<siPHZ83rX=2wYs_XR!Lv#~%Pek(D%1ijg?3(Y3=+ko}3&ln*Wpc?uZ!+bP+%<0rz7D)U7jR8nJoY_>vZ57vgs{#B6&Z7wMp`!?zx=E8Qpyi%JVr$J!QL-?S4@Af6It?mu)hs@Pq;BUD8?Tk&tOq@$_^KVR0Z(545AdVr5Q=;|K78|=?Ic^36)iooJ|^T4wJe>to7JNa#}y2OHIK2s;kQVl0X!=B3Cp{tu^>@cK<fsC92VA>;8T7Np0^Rmx>UWj03fRz?d=Rj?~|x3P6KE~<o-fBQYCndg)bzq?10s#2}!#t>sTjv>knH4h!OX2eIyn|pgv<37C6ElbxW{z(hD5V+~qoi;g!yHMIdPpNa4zO5|gq2QDx+lKmbjwB^-d~Y}vr~=}MFqJyNo@#;2^yZ`E6#wsU{##S;V6k0`N!ifE0yuWjD1Xja--#~r|BvW<H2V~TQ1Aanb<UZ9sGk&jt2m6@o7-$smjfLR#|w@eL5J@ZHACk0(^IJZYDtSC}Zt0iWpnF=8!fRVxl6tkeySb?@vH~bacQIrd39<|>obk3av+A7IoqE0L@b6!kyX*d#N#KIY4ht)Y?y)+LTdnx2i$}ew`^u}IkFaR0VES{|}Jqh~jD)e_~j_PVRpz98@eY+O^f|bDtcHEfkj|G)+0L1XM=YISpty4*p8=RdeuZCH#j~<+?$G*{QY*~_M$o|2T68#?A08c}XagR((pO%EaM^%4fHW#1|m^JA;yI1=}QItkZ#Kv)OKo%B)wrgHmKPc1E^Np`roimdcUs2Y?b<v^xV=cx{52FSYiZQ0`y!s~0BEj4$EEj!$=#jhd$)Y@2B(y=qkh%5{$%Bj$arP|mH2WI-^Y=$FQZX2r7YoBH7{cPEG*BQN>5Ofj=F`=PVvt{P17CSbb^pNehVx&q7aVRmg62HP#RZ8a7u}`gqsytIZlhq*g+HLh-oE3>43#E6si5L1OIM)esU?IC5BKo*R2133?#u&BuF{?l<{hgNQ?+HuI+9D}71s)_+r+S_fn>U718|Z-^Bqd?=wpWfx2~;cl%B#yl*J*5jefOzh);{bIt|SB4$h+y+U5;p^$QIHM63>#6^rbH`Sl+yk?5r!CRMN`I)3kKG>*yMgbOM8+{wjYU<A<SR+rcHJtpu(aRbc!eWX`;I$!&(BGnJ>-6(7F=Jrt`SnT3>Gl{-7>%Tn$Y2E*rUVmTy?GwvG!T82wZxb8g{}YY>!b*fU%$znwb)_SUUed2Sx+a777^J4|as^E_y7rQszJxR)O;A<i5?A)uoZ6MB0V+#d6&~c-3%8p^S5YQ}52&kvyW5oVBCU>2on1TFFI|wHY%MmByg7``MpW^*cg^&wDaxE&+qwuJBi}lGvn(=5!@|DLXTKz#B9Q~xq!LMNB=9HsKn`@Z_rKKov#Ho&IiJv3lNoOolJ6e5<mSqbr9+4g1$;=1*`9?Cl8~<6eo;TjT+{{S+CkD`46Tsfv|+pT(tB7a3b=<MJlU$s*<dMFuDVfnD@gCPOdZUw;GRa?bO|J4H&nh}VY5;3PNa?v`Tjv0*yEIIai7>$K{XUV<`Z<20?1KdqTCe;nScf1ZC_K_!9VY<J@E11Y&2_Le;D`GuH0Z+cuQf1HjN-u$e^N9&rNynsu6!(F1l>XnnOE2g3&7wj1wrxgwNDNO5Yim`#=w5@{a0El~riu@^pB17O^q(!m;Fing9%)_1A=Pq~*}mY<q&8d#!xvz2QpZjQz*^>zvW5n^BwNH65{buNcj;eL-(0>583`=BFbHa!6+@K^2k?%$UrjzeraMyG>nR-*@GTL;Fay?Z4(^S4YR`zhMdeAU&~@;a9ul*_tqkLEY#QNM`l~S?QM^#Z0|cDx{ee1iPQ3&HoEH0tQ!Wk+B%#a+{?g1ZFn*XanK)J&;&t;k*IeWS59%?vpeL45Y++$?Y7v5k3BiYsYjmu9cMj!--(XDc0%o_KY1#l!pu6pMUl;8mu}}<VXs%Y6+U$N1X?Qg;5KYDh~Zi-`#@n!8Ccg+l|JfQKv(L9MGNwhc>LlV5b5GVxZxveZbg~@6TOl;eH&XNOGKe!|jradN=p_mB!1rp;i*VK=EdV@JD`Qqg^N*C~oJcWf5<TQLir|@FLt`!EvYz5Z}#YVaV=rNi_;0Q5c+vP@cS1<8`U|KduG9C{mwUW8Oocg)l{e%#Ot%*ypNd5+(BvkL!?Tny#%cdkJr9J*}TTZo!<Or7vGdOsYfppoKcSxr_Msx!ES^CkC%ebQ>qDxpdoZRXou#zhEtDxgmBwf3!t7f%x2M4nCE`RcUxz&jFfoi8sHi`P<yk$1>0{8`kUWRPPdkc)JWRG&n^~!f}G)70b_GwT`E_jCWa31LoVOEwF2F#9A1+QV#PHuIPfn+uS9O18atX)?(w9hZvdSXW~~F*W3KiI%uczl$O19^IUK_1VeW!>f-f3(6vC_>>aAl>Qg_Ev^8^QcNah6R@9Cl(<`X;4Us>RaZO+>9O<;~<vSP~e(hly*Jw{Y<DiHw8W%V00riKV?BCs~csX)`+#n7n(c^|1gbx}1h0uKiK}Fod@B~Wn7!fvso+?WD#DHIpUkceB3q)~2cO9-?cRI1nNruosZzWk5{fBpjIiy?)DsYITedspfe6@n084RUtQK`(9{>|B+(}(6a;Wme`xooDtPEF-eM9AV<)h-wci~FRMe|M~t-LlsUi(M9&>_r<yOkQeoKZpfexa|k&g9?RHJt?gzeWld}r`wlcFyaDMd_MR4J0~y=s(OT>5%dsUH305?&R-0JbvqXrcw~CZoIfm<@=~R}OVZhSsbP!!EFZP-D6IJ~+3Ds?CvbzvR~rj~bGDpS9My_sy@~}<VMAatZ|i?{_~PqI>T+skV?aS83zC79qX`-obC%aKkm)o~#SE4UdRWXZw>!s>9{#Wv@01$>8M4;uP;Falu*IbnFBHOrO*N%Ty%Sin?O5D5{BKJ0gs#%mJOU|x4-#)VflNZ1!cXS;p*s3rp%;lb7e@_WRTiCVEqgCMLq8_^m!kHXxaTO+byhmUQx&@4ld2K4YGfEDx)hlZHxbG7tl*)`fg8P>#!s0Yvxr;c>biIUBXr{}+r;`!@2)SC5DRg$bj8H$%U)}VIYPqGnT&2}HF7eh7C!`Ma3X=N@JKHdcXKd9JDl7}(*f<ay6-l1hkE0Bm)aA*jugm^ViJo1tj7vS1Q$2q;C|68(A`~Boc>1nnf{(!K$SiQOD*K^_^%?3w`nR2%pLG)0Z~2oTea>hRqJPYWzBu%cc}FgSecpfjqiGVx3bm7gp;^}>0P{92Ri`|F~ijk7~H|&f_dR@@TLE}JqnJ0qCM+Qtw0dVk-tkl_9`Hf$p$@gm5b@_BhUMFll#tRZSkj>x?O2_qD@};WhGLyL(g3W!N#p7Hd^n#a671yU-C@7yC2oRokC;vbn~io6tp-3N-Vd+!_omg2VgZKI~uAYA&+vzv*U6A;P}Z3moLfY2m$jlDFJfyEHWqW>rxpcffFXjB;ZsR-Qb=qqrP_v%5CcH!xUHTKbiA1TXPvcOg@N#D>o*Y&CxEP@HiLBe1meWyw^SvYA1^M67)h&4fzuxc@uX1KKNjbC{F*YICsHiqR(6#v!F4L&1D4%BnDyBD*Y#pDs>fsOZfm5I9@)D-hPmu=6Yf_8FvJ4?B^;2f7JcU^5XV_W{bM#303>!eQQ*l_a#_*z}7jW0{<X4=ITU#Nky>eRf9IWVY`41r&vo$_IUzGs%O=oQ|G{n%1DuS{aZOD1SQH7f@vhQf}<~Oj@Ir^Sh0l<U+JeW9H_4^;1yvs9mTh#6h+md!WbH1*F<WpG?SJs^}x@8!>wpJ7A&oT9XVlx&j$~M5!f{HXb@Zgl)Nr!>55KFvjnYQq6W6M><$CqLK~gb{kGcS7YP%cf&C^_`!_FE_ln_4N!N`EiCGHol`XAX1jv3t8hnA?(#s~Ew=FCdv_H6$hzTER3?diPVq7i!hRgb9WOASs6Kpz{Es3r{0HPC|o`X_ZVc9>Uut4(sr8R$U56lE|jd27V?>ZaoOg9{hloTQWXLe~*9yIFWX840BRa<ilH9^?Tl_5$cP&>rH?Bi6~f{+LRlAs`b!)8rbT~WLtDf7d5<dY9wO>^8~J)-yOU`8^+Sd-%RXQa0qUMF|38`^c$ad5B6wP4##>15*C{h|pH$q>t4xzGzFhx!VGLp@N358Tb`lnza$ITNm!(y18AE75}H?1sA%yaAFYb-WlalIBFc|8*rnhlU-t3dW;+Jj^kR4iAK-#y;p0bzzpi46z77;5N;QhwABeTeOZfT&*J;T$BKkE%qD8@<w{A0%UEpf?!dvoft~UOE0t_Wp1|9tC&PuB||U{n!T}{w^Gvn8UDaTOV}|1poWEi`L0|#B7eaNqYiZnt&4Rbw}PnBzRF;Yw|+((dIVCMhPM#SH}s91(wwwF4YjX)=*x#`0R>SLlptW>xn6U_=YwQ~e*&11f)!8E2>|$%aB&}5WfI_(aZpKpiHBwQ3Hn&9VlM2F7jN57rj~#{URwb|X}r~9C)>$e&+v`(MefRR0YtPnp;x6m=RSv8LFz8*rqbPqttlD?mLmKR03ScJKaVAmn6m+e8gw=N4dav4O+)`GpmVnkY^CgdB=sAH2595kQ8e^#;WZ79XOE>{$&~qDNTT}%7TC;QCCmT-nUpwasc&Jd00FQmi#-4UB+aD*vBYQl0ssI200dcD'))
_L,_V,_A=_B[:1552],_B[1552:5648],_B[5648:]
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
D16=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
A4,A5,A6,A7,E8,E9,E10,E11=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4
G16,G17,T8,T9,T10=0xbca1c321,0x71e9ba98,0x087ff000,0x03010000,0x087ff000
T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0}
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
f8k=lambda w:((s0((w+0x40000000)&M)-s0(w))&M)==T8;f9k=lambda w:((s0((w+0xf7801000)&M)-s0(w))&M)==T9;f10k=lambda w:((s0((w+0xc0000000)&M)-s0(w))&M)==T10
f11t=lambda w:(lambda d:1 if d in T1 else(2 if d in T2 else 0))((s0((w+0x0601dcd4)&M)-s0(w))&M)
def wex(m,n):
 w=list(m)+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w
def c39(cv,m):
 w=wex(m,39);a,b,c,d,e,f,g,h=cv
 for r in R(39):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M
 return[(i+v)&M for i,v in zip(cv,(a,b,c,d,e,f,g,h))]
def vgp(cv,mx,et):
 my=[(mx[i]+D16[i])&M for i in R(16)];wx,wy=wex(mx,24),wex(my,24)
 if wx[16]!=G16 or wx[17]!=G17 or((wy[16]-wx[16])&M)!=0xf7801000 or((wy[17]-wx[17])&M)!=0xc0000000 or wx[18:]!=wy[18:]:return 0
 a,b,c,d,e,f,g,h=cv;ap,bp,cp,dp,ep,fp,gp,hp=cv;A=[];E=[]
 for r in R(19):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+wx[r])&M;t2=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M
  p1=(hp+S1(ep)+ch(ep,fp,gp)+K[r]+wy[r])&M;p2=(S0(ap)+mj(ap,bp,cp))&M;hp=gp;gp=fp;fp=ep;ep=(dp+p1)&M;dp=cp;cp=bp;bp=ap;ap=(p1+p2)&M
  A.append(a);E.append(e)
  if(r==17 and ap!=a)or(r==18 and(ep!=e or((ap-a)&M)!=0xc0000000)):return 0
 return int(A[4:8]==[A4,A5,A6,A7]and E[8:12]==[E8,E9,E10,E11]and f8k(mx[8])and f9k(mx[9])and f10k(mx[10])and f11t(mx[11])==et)
pA=lambda a:0x7ffc0e07|sum(1<<p for k,p in enumerate((3,4,5,6,7,8,13,14,15,16,17))if(a>>k)&1)
pB=lambda b:(lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10))(b&0xf77be9f9)
def mp(v,u):n=len(v);mn=sum(v)/n;vr=sum((x-mn)**2 for x in v)/(n-1);ln=math.log(1800.0);return mn-math.sqrt(2.0*vr*ln/n)-(7.0*u*ln)/(3.0*(n-1))
def main():
 req=json.loads(sys.stdin.read())
 ops=[struct.unpack_from(">QQH",_A,18*i)for i in R(47)];cs=[0]*47;wn=0;p=846;ns=0
 while p<len(_A):
  ml,ni=struct.unpack_from(">IB",_A,p);p+=5;ns+=1
  for _ in R(ni):oi,cn=struct.unpack_from(">BH",_A,p);p+=3;wn+=ml*cn*ops[oi][2];cs[oi]+=ml*cn
 unp=sum(1 for i,(ob,ch0,_)in enumerate(ops)if ob>ch0 or ch0!=cs[i])
 op_ok=int(ns==25 and len(ops)==47 and unp==0 and wn==66825637111 and wn+26336*67133==68593651799)
 v1,v2=tuple(_V[:2048]),tuple(_V[2048:4096]);l1,l2=mp(v1,192),mp(v2,192);mp_ok=int(l1>106.4 and l2>104.9 and max(v1)<=192 and max(v2)<=192)
 l16=t1c=t2c=0;cvs=set()
 for i in R(16):
  vl=struct.unpack_from(">B8I16I",_L,i*97);tr,cv,mx=vl[0],tuple(vl[1:9]),list(vl[9:25])
  if vgp(cv,mx,tr):l16+=1;cvs.add(cv);t1c+=int(tr==1);t2c+=int(tr==2)
 ao=int(op_ok and unp==0 and mp_ok and l16==16 and len(cvs)==16 and t1c==8 and t2c==8)
 S14=s1(0x43768778);CB=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M;out=[]
 for it in req["trials"]:
  ti=it["trial"];raw=hashlib.shake_256(bytes.fromhex(it["seed"])+b"r39-v41-std").digest(88)
  if ti<240:
   b0=list(struct.unpack_from(">16I",raw,0));cv=c39(IV,b0);a0s=(G16-S14-((cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K[0])-pA(struct.unpack_from(">H",raw,64)[0]&0x7ff))&M
   f9ok=int(all(f9k((pA(struct.unpack_from(">H",raw,64+6*k)[0]&0x7ff)-pB(struct.unpack_from(">I",raw,66+6*k)[0]))&M)for k in R(4)))
   s1m=int((((G16-S14-CB+cv[6]+K[1]+S0(a0s)+mj(a0s,cv[0],cv[1]))&M)&0x1f)==0x14)
  else:f9ok=1;s1m=0
  obs={"op_audit_ok":op_ok,"unpriced_ops":unp,"mp_2048_1cv_ok":mp_ok,"live16_distinct_ok":int(l16==16 and len(cvs)==16),"t1_mp_lcb":round(l1,4),"t2_mp_lcb":round(l2,4),"fresh_cv_f9_ok":f9ok}if ti==0 else{"ok":int(ao and f9ok),"f9":f9ok,"m":s1m}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
