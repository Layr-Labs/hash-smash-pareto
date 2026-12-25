"""Hit7_EL8SWAP H941 (O=18 P=72 K17=144) H2 4-plane W9, S17* 144-target invariance + 48 sibling & 24 diagonal-twin H7 avalanche."""
import base64,hashlib,json,lzma,math,struct,sys
M,DW9,DW11,DW12,F9T=0xFFFFFFFF,0xEEFFE000,0xEBFBC9A8,0xFFDFD000,0x06020000
D16=[0]*8+[0x80000000,DW9,0x80000000,DW11,DW12,0,0,0]
PL=(0,0x80000000,0x40000000,0xC0000000)
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
K=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in range(2,170)if all(n%d for d in range(2,n))][:39])
A4,A5,A6,A7,E8,E9,E10,E11,W12,W13,W14,W15=0x5388f6c6,0x569d0bea,0x9835a0f0,0x5e2db960,0x8a4d80cb,0x479a59f1,0xb8105c51,0x5b55a100,0xfe24c323,0x992ddd74,0xe0f43016,0x538d83d9
AL14,AL15,AR15,AL16,AR16,AL17,EL15,ER15,EL16,ER16,EL17,ER17=0xfcccee0e,0x8febcbbe,0xafffc9fe,0xc647ca46,0xc045ca46,0xcfa71a15,0xb079c1a7,0x907dc1a7,0x542b7058,0x542b5258,0xfbcdc570,0xfac58d71
O16B=(0xf77ffbee,0xf77ffbf2,0xf77ffbfe,0xf77ffc02,0xf77ffc0e,0xf7800bf6,0xf7800bfa,0xf7800c06,0xf7800c0a,0xf7fffbf0,0xf7fffbf4,0xf7fffc00,0xf7fffc04,0xf8000bec,0xf8000bf8,0xf8000bfc,0xf8000c08,0xf8000c0c)
DA64=tuple((b+(0x80 if k&1 else 0)+(0x08000400 if k&2 else 0))&M for b in O16B for k in range(4))
SB='070U)k+Y<@wO=&US!Cw((andCuyFXINOwLS=BQ81Uvnz(yTgV~e;}$e5gcKN+KkX~vp%fjX^LICld9{?eSC=>GsT(u#JMF-PilNUoOWp)h%Ze)28XE+DNJK93ACHUZhW?KfRxtcL|oVp{4n1QW}~JnYm~Q~F;iBz=p~qEm0eII;09PtKY^J*E+RG|57f-%-FaP&nyeY>ewK#K4B;_EQ!VE|ipH@3TWVh2-F%CFC0t^pw?y=0!Y%TXui|17VmTX!4~otL`>8gHtu^=7EcgIPwJ1`VOth{2(8mC^A6fjj+DBB`fV^3g%{q8?ye*0LO3Vfjt_9Ea`>C$1Wtpf{&c5hvPz}s74a~Cu?izR7IM!=f$0+Ci{snTQY<yyD`-$39aN2bCHfPF}eR{aN2*JTia(4hAHT)W_Jj2g7p3KtRh+t>@p_;q0r7$GNtpe!eiFeKG=WM$iOv|^HhaUBB|0MOkXcQ#0)+kGSf)C-E3B&=WqY&@N_>Ww!{wL?dVZBrCR}J;RI8q7`d_A4bMCv`|s|pFgM$qV+%46DI^VDstQIt+IO+-PeBotlhK@nLDz4{3hzA6M;VsC)xGZ@_77RB~E45+>*mH}2~e>-lA?MFKQQAJc_W3)Qxor;{UKH|nB##W|HtorRCt_Od6$myQ#Y@LL#`P=wH<kT6`)PdYynTrw<arY96<&hF&wpVENU(i4-4#>8om?)g`Jc^9Qq)*8Gai^Y@ILd_eEI4o&-<=&$6apYrkHHR|`%-DP5wFM#WfvM3v0nxa{}~X9W6wtGf5lCYYe<d!d@UzsRbfBMj2f*TIhJ!nh-1TP0%X(kP^!S)v7x>kF5YTFRv%b#V8d9QTkMDc5T2bA=AtpR&S7|0#ZH+!dJ849#qmHH3l~x<+;`CTbDMw8{rEp9!kGPOzp?Sxf>#;vAXN)F!1B*FG^Y!OX=NvZjs{JAux;@h;O~Z1;~lQT8a**cglqX~S<j11vD9nm8zKq<iq%n8c!ZQ+x`-!qP3|&H@uFm8+q^nj=c4nFES@>}TqDSuurXA^eA)y_g8Ai8g7x1N?1FiiD~llXYvcpcNUvxQV#Nv)kwA>j6J2+<-YDwQx(n^U%%!1R@b=aR>n_$7x!^w@$Gf&8@oA}L4|Ci4p%oF$@G&}W75ihDMTTWrY3+%>%oXq_FbbP-+|#9YA;>>V7LUTEwQ@hjJULVTJ7RJXhUpt~Db2(uX^(B~SV%jqd4|b4x7%gF1ujV3+x}@(h9(-@x_0-+6_4i1ieoI__x$(c`vZdZGydJdB+k+<n)evCHp>`T{2v~FtlD|a$UJPK4=BhJmevPe2p7A%Nb5+RuhrVz@ITc3qi5YkZ%f--Wcydnb?<P#F`o)lYWHn|w=vvsO1l$YT={bI35+SYAY-dxVfz!TuIspkSALvlu$wuNT46I<XeH!xE=92ZT2|xy^AW`|Wm!@Hh0uL9vqUFvc&Yt~N*3s@h6aOHK--88GTgxe6dx~Fp3I7OP9`BZD#y(a-sZ7H6nwD_wf6YB-hsU(>{l^`2&kdOW)g@pp<!5?&uzTJ#Ajz>cv6MBuFk&QB!son{bTFtZB$EN90jomJp0H7=L_YnHPfBBUc;>gY0t#QBLWp1<SO`;il~#^F4V@zI?5Y+WzPKp)Nw30fBIW)26YS-*Ouxs!mA93aTr#B^P>h;cM;OR;ugpHnYx{r)@(e3Rx5A)V~!){7XR9J(=IE5RPEtK-kkA0gWW6!MqGApHvy!m&#4$;Ks_PD`_Y;l-ZG=yI+XWqeVR}y<+yA!Db!>uWlvXxq~o|G2iUyR`{1M+2jeF=X~Xg7NoS6ZlpkAW-_#DEsXDscoA$N#+EXZ(lLMoBg~TSp_~Xbru-h_)o{iOlU7*~~muOJ>2)&nJdmC8TGxh5~(g<q@_<o%oz+PabS*HJkm@kaayY|RniC5GZG7E7~ZpuItx+2yrxLUieCTuP7iVzfenk>{NS{NBIk_#qtqK?~g9WSS#V#IjDmmp~!#K7s?4xQe{G7O>8N~}XIvdUXd?Q7OP3h4)kv=<~b+~?G4nj`5*Fys32d<-0G@^mnIxe1Pug_=d~3<xQJi94WhbnX#o+HUImNi~KM-!+`R^fobtxs*}kJw8HfG?|L%v*R!*|H+!3OZrSXg-dmOZA=Q0>PbUGbmtLiHU=WvykEGd7fAEL%^<8-MSZ1LA7QX=E^g0uo&PWhZe5>P4RK%zr4sK1)9ynSmG_K!@l?=GA{g*n@>aIz3G2gF?rF&(G{4hvrY36!wx-FGedF!+CqfzfGTLq&d-3V6Nyx8njGJxDl(@BYAl^}b15wV)bit-Y^BTg3JGida_GbO)!6tEqsvn27zS@sGKNlbr={}6guCn>v=L6T!l_nA;izwChv@FEu$2KXB5g};jG*^<M;;;G9#<|#6cQYj=k;(8PgHbYmNAYFiita}tJ{}YYHdWM9xBN-+)+EMUl{rgoA@WxP@oI*Dx0ZVZhf-Aq<lz4q4X8DQlSQHS6?w#}Bg||et^T>Eb`9U(bmL@KfG3G<e54x2(IqDONuG#npdVda38V@#jbfh+5V~2UT_bv&%aO_pMC<aM;T%^^E`?h~D0r}$3fY})57!C9wN*B;p3FiNIAV*mgdNb_qmron*dhftK1;@t7=~(sTjat)0l$4Tkl+S={b=v5>PruXM+9a@jc3w=*r7Fpr`IqCViqwzXCJn9=8hb{1FP0p3BDUDX{or1JIPO$=Z`T@e%ABi;je<S9?}4{$z#6p<-8t!UY?O4Y&MV`gC6%}RmR_%8^;Dwg<h#p%mnOq@ap~kBd00_W$g?Z{Xq+(L@gFFtscZZsVr>$qS@!TQ7+@G>pur>j7Qr1%{<NBF5x5M3Y?8X%|-%(AF#n9fEV`oW!$3$H3-<YS+uKFxL1>wO=mGuQv1};dv@XV1@yeIiwz+M?-mMR76jr-$Ca%|Bl3Y!=7VD3?J7c;FXs&(=9D*ppF+D65mhLB5pO7mr%FM`)k!~q5kCjo6}}N=yt$)USclZLIpS818b~yfm}<MB4{>=j_Xo%l7lmGFbU1B(md>pSu`Y;l?{d6J)XAwUC~6<;+cdz=Xyx6Re6RnbqMkHIv#mr*X+XY>vs!nci{y^Ss$40r3FFTWPeD%ng3Tykb~~jRv~*JX(Q^ryL8G6m2leoID6{)@B@m<uOu3Dr=S|+^0eTb;9Fyx15$gF~!Pr-vI~ep?7XEQfh4>lPDS#2fi$kXG*VFg8(he9nXWq(BWLU4r($E|V)|>-c^!SQk@B<v<D%B4V=w~EM401UiV)P&CfnZGR<Y3PJCAN33mTp7eD;A|kN?Wo3IfsH_)A&FUM5O-dxHimyZti?$)&STeucDbY5O^qpsD%%KjgP`CWL+=Z|F1iKDjh>u>`4nkdNvnockftfG`6yjSwJj2yib{3el81Zza08B^pYwN!(mT`%w(UMUT3>{oQ$v?Bwb^Smx~N_1gL6o6ymUYO)0Ek9+aBe|7Mmei}2^j&rraCV)2Qi`L&G2(F%AQl@acx=yJ-2t!zPdP)q7Sup~dyD>P%OKQj$TpJeAVVp(#N&2!oybP&jnxf=_-cK{AkD1)4<RpQuIW$t?@EY>KV)-JffQgdeV0Pk=7D!dFzs#I1uj)R>JNQX>w+<m}TMx|6b8nstsqx?^1gX{EQF-98Q0IBs_kijcUg`=0i(jUDm1agnjK&5IZq^PER4l$d=baOz5Ija|)A{o*hm(Tb9QEXpzB=;?7NaqLSqFuAfr*`7_9$tFLEk=wuON(4Z>wVe>T7J|rlf4vzUwhS`nu%-P|JbA-n*'
_D=lzma.decompress(base64.b85decode(SB),format=lzma.FORMAT_RAW,filters=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}])
W8F=struct.unpack_from("<8I",_D,0)
CTXS=(struct.unpack_from("<16I",_D,32),struct.unpack_from("<16I",_D,96))
R=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:R(x,2)^R(x,13)^R(x,22);S1=lambda x:R(x,6)^R(x,11)^R(x,25)
s0=lambda x:R(x,7)^R(x,18)^(x>>3);s1=lambda x:R(x,17)^R(x,19)^(x>>10)
ch=lambda e,f,g:((e&f)^((~e&M)&g))&M;mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
f9=lambda w:((s0((w+DW9)&M)-s0(w))&M)==F9T
def e39(m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 return w
def r39(cv,m,full=0):
 w=e39(m);a,b,c,d,e,f,g,h=cv;o={}
 for r in range(39):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M
  a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
  if r in(17,18,19,20,21,22,38):o[r]=(a,b,c,d,e,f,g,h)if full else(a,e)
 return o,[(cv[i]+z)&M for i,z in enumerate((a,b,c,d,e,f,g,h))],w
def rec(cv,a0,a1,a2,a3,full=0):
 a,b,c,d,e,f,g,h=cv;tg=(a0,a1,a2,a3,A4,A5,A6,A7,E8,E9,E10,E11);w=[]
 for i in range(12):
  t2=(S0(a)+mj(a,b,c))&M;ne=(tg[i]+d-t2)&M if i<8 else tg[i];t1=(ne-d)&M
  w.append((t1-h-S1(e)-ch(e,f,g)-K[i])&M);h,g,f,e,d,c,b,a=g,f,e,ne,c,b,a,(t1+t2)&M
 o,_,fw=r39(cv,w+[W12,W13,W14,W15],full)
 return (o,fw)if full else o
def pc(x,y):
 n=len(x);mx=sum(x)/n;my=sum(y)/n;vx=sum((a-mx)**2 for a in x);vy=sum((b-my)**2 for b in y)
 return 0.0 if not vx or not vy else sum((a-mx)*(b-my)for a,b in zip(x,y))/math.sqrt(vx*vy)
def chk_s17_o16(lo5_ok,el8_ok):
 ds10=(S1(ER17)-S1(EL17))&M;dch0=(ch(ER17,ER16,ER15)-ch(EL17,EL16,EL15))&M;dmj0=(mj(AL17,AR16,AR15)-mj(AL17,AL16,AL15))&M
 seen=set();ok=int(len(O16B)==18 and len(DA64)==72 and lo5_ok and el8_ok)
 for i in range(18):
  for j in range(i+1,18):
   u=(O16B[j]-O16B[i]+0x08200480)&M
   if not(u&~0x18600d80)and((u>>7)&3)<3 and((u>>10)&3)<3 and((u>>21)&3)<3 and((u>>10)&3)==((u>>27)&3):ok=0
 for da in DA64:
  db=(da-0x00200000)&M
  if(da&0x001fffff)!=(db&0x001fffff):ok=0
  for d in(da,db):
   if d in seen:ok=0
   seen.add(d);el,er,al=(EL17+d)&M,(ER17+d)&M,(AL17+d)&M
   ds1=(S1(er)-S1(el))&M;dch=(ch(er,ER16,ER15)-ch(el,EL16,EL15))&M;dmj=(mj(al,AR16,AR15)-mj(al,AL16,AL15))&M;dt=0x18+ds1+dch
   if ds1!=ds10 or dch!=dch0 or dmj!=dmj0 or((0x80000040+dt)&M)!=0 or((dt+dmj)&M)!=0x80000000:ok=0
 return int(ok and len(seen)==144)
def h2_batch(tag,n,lim):
 hs2=hu2=hs3=hu3=ex=0;e1=1
 tr=hashlib.shake_256(b"h931_t:"+tag).digest(n*1024);ct=hashlib.shake_256(b"h931_c:"+tag).digest(n*1024);tp=cp=0
 for q in range(n):
  pm=PL[q&3];ws=wu=None
  for _ in range(lim):
   if tp+6>len(tr):break
   i9=int.from_bytes(tr[tp:tp+2],"big")&511;uv=int.from_bytes(tr[tp+2:tp+6],"big");tp+=6
   c=((0x3ffe3c0f|(((i9>>6)&7)<<4)|((i9&7)<<7)|(((i9>>3)&7)<<14)^pm)-s0(uv))&M
   if f9(c):ws=c;break
  for _ in range(lim):
   if cp+4>len(ct):break
   c=int.from_bytes(ct[cp:cp+4],"big");cp+=4
   if f9(c):wu=c;break
  if ws is None or wu is None:ex+=1;continue
  b=CTXS[q&1]
  for tg,wv in((0,ws),(1,wu)):
   mL=list(b);mL[9]=wv;mL[0]=(mL[0]-(wv-b[9]))&M;mR=[(mL[i]+D16[i])&M for i in range(16)]
   wL,wR=e39(mL),e39(mR);dw=[(wR[i]-wL[i])&M for i in range(39)]
   g1=not any(dw[18:24])and dw[24]==F9T and dw[25]==0
   if not g1:e1=0
   e2=g1 and dw[26]==0x80000000;e3=e2 and not any(dw[27:])
   if e2:hu2+=tg;hs2+=1-tg
   if e3:hu3+=tg;hs3+=1-tg
 return hs2,hu2,hs3,hu3,ex,e1
def t0(sd):
 sb=bytes.fromhex(sd)
 tw={(0x76fa8983+(m3<<12)+(d1<<17)+(d2<<23)-(d3<<25)-dt*0x70000000)&0x7fffffff for m3 in(0,1,2)for d1 in(0,1)for d2 in(0,1)for d3 in(0,1)for dt in(0,1)}
 tw_ok=int(len(tw)==48 and all(f&0x7fffffff in tw for f in W8F))
 lo5=int(all(((0x76fa8983^p)+S0(0x76fa8983^p))&31==(0x76fa8983+S0(0x76fa8983))&31 and((0x76fa8983^p)+S1(0x76fa8983^p))&31==(0x76fa8983+S1(0x76fa8983))&31 for p in PL))
 el8=int(((S1(E8^0x80000000)-S1(E8))&M)==0x01efffc0 and((s0((W12+DW12)&M)-s0(W12)+DW11)&M)==0)
 p64=chk_s17_o16(lo5,el8)
 n=16;hs2,hu2,hs3,hu3,ex,e1=h2_batch(sb,n,1024)
 ps2,pu2=hs2/n,hu2/n;pp=(hs2+hu2)/(2*n);se=(2*pp*(1-pp)/n)**0.5 if 0<pp<1 else 1.0;z2=(ps2-pu2)/se
 rs=_D[160:160+48*52];ns=len(rs)//52
 ps=[(rec(list(u[:8]),u[8],u[9],u[10],u[11]),rec(list(u[:8]),u[8],u[9],u[10],u[12]))for u in(struct.unpack_from("<13I",rs,52*i)for i in range(ns))]
 hd={};rm={}
 for r in(18,19,20,22,38):
  hd[r]=round(sum(((a[r][0]^b[r][0]).bit_count()+(a[r][1]^b[r][1]).bit_count())for a,b in ps)/ns,3)
  rm[r]=round(math.sqrt(sum(v*v for v in(pc([(a[r][k]>>p)&1 for a,b in ps],[(b[r][k]>>p)&1 for a,b in ps])for k in(0,1)for p in range(32)))/64),4)
 rd=_D[160+48*52:];nd=len(rd)//52;dt_ok=int(nd==24);dh={r:0 for r in(18,19,20,21,22,38)}
 for u in(struct.unpack_from("<13I",rd,52*i)for i in range(nd)):
  da=u[12];db=(da-0x00200000)&M
  oa,wa=rec(list(u[:8]),u[8],u[9],u[10],u[11],1);ob,wb=rec(list(u[:8]),u[8],u[9],u[10],(u[11]+0x00200000)&M,1)
  if wa[16]!=0x7d7caace or wb[16]!=0x7d7caace or wa[17]!=((0x3b283423+da)&M)or wb[17]!=((0x3b283423+db)&M)or oa[17][4]!=((EL17+da)&M)or ob[17][4]!=((EL17+db)&M):dt_ok=0
  for r in dh:dh[r]+=sum((oa[r][k]^ob[r][k]).bit_count()for k in range(8))
 dhd={r:round(dh[r]/nd,3)for r in dh}
 dt_av=int(dt_ok and 24<dhd[18]<38 and 52<dhd[19]<78 and 82<dhd[20]<108 and 110<dhd[21]<136 and 114<dhd[22]<142 and 114<dhd[38]<142)
 bc=int(len({tuple(r39(IV,[i]+[0]*15)[1])for i in range(64)})<64)
 a0=int(tw_ok and lo5 and el8 and p64 and e1 and ex==0 and ns==48 and dt_av and hd[18]<26 and hd[20]>30 and rm[20]<rm[18]*0.5 and bc==0);assert a0==1
 return{"f0_48twin_ok":tw_ok,"lo5_4plane_ok":lo5,"el8_w12_inv_ok":el8,"s17_o16_p64_inv_ok":p64,"h2_e1_sched_ok":e1,"h2_s_e2":hs2,"h2_z_e2":round(z2,4),"sib_n":ns,"sib_hd_r18":hd[18],"sib_hd_r20":hd[20],"sib_hd_r38":hd[38],"sib_rmsr_r18":rm[18],"sib_rmsr_r20":rm[20],"dt_n":nd,"dt_hd_r22":dhd[22],"all_trial0_ok":a0}
def tn(sd):
 sb=bytes.fromhex(sd);raw=hashlib.shake_256(sb).digest(96);ws=[int.from_bytes(raw[4*i:4*i+4],"big")for i in range(24)]
 x=ws[0];lo5=int(all(((x^p)+S0(x^p))&31==(x+S0(x))&31 and((x^p)+S1(x^p))&31==(x+S1(x))&31 for p in PL))
 se2,ue2,se3,ue3,ex,e1=h2_batch(sb,16,1024)
 bm=ws[:16];cvs=[r39(IV,bm[:15]+[bm[15]+j&M])[1]for j in range(8)];bc=int(len({tuple(z)for z in cvs})<8)
 hm=sum((cvs[i][k]^cvs[j][k]).bit_count()for i in range(8)for j in range(i+1,8)for k in range(8))/28.0
 oa=r39(IV,bm[:15]+[ws[16]])[0];ob=r39(IV,bm[:15]+[ws[16]^0x100])[0];sh=lambda r:(oa[r][0]^ob[r][0]).bit_count()+(oa[r][1]^ob[r][1]).bit_count()
 assert lo5==1 and e1==1 and bc==0
 return{"lo5_4plane_ok":lo5,"h2_e1_sched_ok":e1,"h2_rej_ex":ex,"h2_struct_e2":se2,"h2_unif_e2":ue2,"h2_struct_e3":se3,"h2_unif_e3":ue3,"b0_colls":bc,"b0_mean_hd":round(hm,2),"pert_hd_r18":sh(18),"pert_hd_r38":sh(38)}
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0(t["seed"])if int(t["trial"])==0 else tn(t["seed"])}for t in req["trials"]]},separators=(",",":"),sort_keys=True))
