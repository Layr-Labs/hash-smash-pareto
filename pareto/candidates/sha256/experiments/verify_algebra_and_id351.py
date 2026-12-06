"""Algebra, 7-carrier disjointness, P0a row-16/17 DFS, & v3+T2 kernels."""
import base64,hashlib,json,struct,sys,zlib
M=0xFFFFFFFF;zd=lambda s:zlib.decompress(base64.b85decode(s));K=struct.unpack(">64I",zd('c-jE~0ssC&iZ7UPH$;)O!28eXwcDjRR>E6Z@e%QoKZ2yI9A4Gf2dbD7gIfV4F@?TW41L3LzFl;H-m(6h+y<w?oAGqyn`y!CzDI@+!JWn=457>|=`3$bbcCv0u&La3`H0$>K2cJrF~)7M11HG8S%1gI;0yEBr;$en%41O!DJf?sw+e+W8zDGNEN%Q#I1LkJ3UgF;Y6`o7!pSa@ax8_Szv!W;8fHtvON(&FY*C}plIR)MnFb{E4mE`kYM^i#q`?**H*5$eNOw#$u)MW791OEg*s4lfoXSsVE^qU6kAm)arDJb|$aoZt#{vkDzW@59P;BeI`J?y7ad`5nx_!R'))
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
D=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
CV=[0x39270038,0x48b1db34,0x2a52ee53,0x3ccebf95,0x0c46e14c,0x1be67ece,0xc419180a,0xd107377e]
MP=[0xe3da7e02,0x00325ad5,0xac6246b3,0x86b50b22,0xe958b1fe,0x255d831f,0xef60aa41,0x3370e523,0xb7793b56,0x08cfe0c8,0x40476f09,0x16ecf668,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c]
M0=[0xe3da7e02,0x00325ad5,0xac6246b3,0x86b50b22,0xe958b1fe,0x255d831f,0xef60aa41,0x3370e523,0xf7793b56,0x004ff0c8,0x00476f09,0x1ceed33c,0xe80e8582,0xaa6e62c3,0x43768778,0x4890b65c]
EB=(0x9e2a27e9,0xef0198e0,0xbc4a3990,0xa87db919);EF=((0,2),(0,16),(1,2),(1,4),(1,13),(1,28),(2,0),(2,2),(3,10))
MTE=sum(0x7f<<(11*s)for s in range(23))
K11=(0x325,0x327,0x329,0x38f,0x391,0x39d,0x3a5,0x3a7,0x3a9,0x50f,0x511,0x51d,0x525,0x527,0x529,0x58f,0x591,0x59d,0x5a5,0x5a7,0x5a9,0x70f,0x711,0x71d)
RM={16:(0x05010000,0x04010000,0x00000100,0,0x08801000,0x08800000),17:(0,0,0x80829C01,0x00029C00,0x40000000,0x40000000)}
_C=struct.unpack(">71I",zd('c-jrmF-QVY0D$2?k&xpFa&M7_xFqBd4&ptHE2Kdj8t#V9rf7(!+H9+)f(Q`_iwJXwiiV5`i3p2`h6YE2hGuc7O&XiJ>4$Io`D!XQV}h<>QV}M_gh^~nkQ_I$rUktlMJ;8rGHOyb1g<L>bg~S>w)Yjkc|l~yrj_>C$OP;vk3$s@94jtnJ(f;vRvU_uyvO#LqI#*Ahz300*|1oE<syHtiqp^*<~)8P9^IOzci=EQcgPrV>P=0to}-YEB(62qt%H5#uxClCDam(Rb2J%ec&}M|a40`I#5$Vfi{^bwQm;5Ps+!NNq~FQWcO~-`&0A<Kx5N`ZGln0&NVd`?K1`qWsQ(XS*hyg'))
COSET_OFF=(51, 48, 49, 50, 19, 47, 17, 16, 0, 3, 43, 1, 64, 59, 67, 65)
_pl=lambda vp,t:[tuple(sorted(x)for x in(n0&n1,n0-n1,n1-n0))for k in range(t+1)for m in[(1<<k)-1]for n0 in[{((p&m)+o)for p in vp if not((p>>k)&1)for o in COSET_OFF}]for n1 in[{((p&m)+o)for p in vp if(p>>k)&1 for o in COSET_OFF}]]
PF_L1,PF_L2=_pl(range(189),7),_pl(range(189,256),6)
def _pe(c,p,L,t):
 for k in range(t,-1,-1):s=(p>>k)&1;b,o0,o1=L[k];h=1<<k;c={**{i:c[i+h]if s else c[i]for i in b},**{i:c[i]for i in o0},**{i:c[i+h]for i in o1}}
 return sum(c[o]<<ci for ci,o in enumerate(COSET_OFF))
pf_extract_1w=lambda w,p:_pe([(w>>i)&1 for i in range(256)],p,PF_L1,7)
pf_extract_2w=lambda w0,w1,p:_pe([(w0>>(128+i))&1 for i in range(128)]+[(w1>>i)&1 for i in range(67)],p,PF_L2,6)

_S=zlib.decompress(base64.b85decode('c-pm8Ylu}<6#mw_``o+F+<WIvSH~Ie9i3)!M5iQsN!pA#rHwj*6q;g1rc+AMG)ay2LMnRLgTX)yQYz<%R9YEDT0hGEXk|fJ5eZ53r-Fi_2SHKaUgvn{67{pQIs2^Vx7ONg?c<z-_i)}j@Nv$EkB=f48>9Y-QgL|VxW+i=VlyO&bK}<D*NhWs3ZBD%J}yn*UmhRj#-rC+{R1w_)&Y2DE|Hm&@%TR<j~oif!*MS_QKH152^mZz*M&~fGbpQ)%V8F}aW+>Qvg9wK`~vi18tJoe37T;lBGP$UDlWrZEW;A?5UC00qa7_oRg1F%{amZC6n$oU6&i32il$qNIg|`y05QtgNX-y+1Gtz`Bjy$`Zo(Q`4>5yvj9W>id2Gg=xPvQX5fS-bY&Fe#a*yL7Y%*>;>ris5tco3Y6g%-S?#7LbS|V=nZm_(@$nPWO3wX>t=du1V44cIP?4jo<?!yRulFDQAs^TsB9mTtN4{zXgTuphBVNA<U@IIc!Zk);JiS!&s`x2kiw!bF(0^i|n#!#H3Y&uWy9Y#-d-_Y_1zeRjc-PickV*kW$c%FA3=`4P?+Wx?w_!+<8a?-ycmaMEqMqa_wD9Ot_rvuh&CuMP@nq?w;RgtQcq$o4x8R9+<$VPlbc^NHo3~Mog*)(8+6wxX%rpZ2@(6_iAzhZ{mgIThco!W**Dc~#C`5AVhgV7K33>Cf7iTSMc3G78xhSAENE)wP2Nop$=%TC;E*=D%1T*4eYcSo5TRpgtoX$%!Mna-K@6zY_`knZ5@I#M$kqfFZj=>}pYdxn<YWV1PO&b(r-F#CNrzvr2^m}kaxg%mrsI}>qjU}tC3@>F-lvI}?~%W*EVNTi<o8bi*QO+@ZO(}W6oIC)71+jxTnw_;(6^$4eOGjG6LR!}gsfE8*eSq)Qpzowe)6uuAQiqx+S4^XlQx3H2zomYi^VZKi1EFEOmy6W;S@FeqGw_$Qkn&*B3A7Bg7#w|}^e=YYWB5q+0r*w_fNt)}mSeZ&guX095*4gka;6vV$is}F2oG#!WBHUS#94SftcH91>?aiD?<=IS<7IKq`)0|p0N?S^WP6=<M@J^OFaozlHOhUxzKFS&@to%?7`%>l<rlFhrbtX&jUbDRwFLFP_=q0u<=YLM{l-{88b(aq62o~sSY1jLCPv6uP=+z!ssH<^Ae?-3?mo|M)M_J1;or5dc?-6a+d3aTav{UcWVcmi0Iw~DHhL3Sv*P}~smu0#Ehczn$`h!$;kM5`cOY|S4|0eCA|KIQBnoj'))
_G=[(_S[i]>>2,(_S[i]>>1)&1,_S[i]&1,30+i-(_S[332+2*i]|(_S[333+2*i]<<8)),30+i-(_S[996+2*i]|(_S[997+2*i]<<8))) for i in range(332)]
_O=[((_S[1660+2*i]|(_S[1661+2*i]<<8))>>1,_S[1660+2*i]&1) for i in range(64)]
def rec_slp(Y,u4,o):
 n=[0]+list(Y)+list(u4)+[0]*332;k=30
 for op,ia,ib,a,b in _G:va=n[a]^o if ia else n[a];vb=n[b]^o if ib else n[b];n[k]=(va^vb) if op==0 else ((va&vb) if op==1 else (va|vb));k+=1
 return tuple(n[i]^o if iv else n[i] for i,iv in _O[:32]),tuple(n[i]^o if iv else n[i] for i,iv in _O[32:])

rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
def comp(cv,m,nr):
 w=list(m)
 for i in range(16,max(nr,16)):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 a,b,c,d,e,f,g,h=cv
 for r in range(nr):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
 return [(x+y)&M for x,y in zip((a,b,c,d,e,f,g,h),cv)]
def tr24(cv,m):
 w=list(m)
 for i in range(16,24):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 A={-1-i:cv[i]for i in range(4)};E={-1-i:cv[4+i]for i in range(4)}
 for r in range(24):t1=(E[r-4]+S1(E[r-1])+ch(E[r-1],E[r-2],E[r-3])+K[r]+w[r])&M;E[r]=(A[r-4]+t1)&M;A[r]=(t1+S0(A[r-1])+mj(A[r-1],A[r-2],A[r-3]))&M
 return w,A,E
def inv(A,E,w,r):
 t1=(A[r]-S0(A[r-1])-mj(A[r-1],A[r-2],A[r-3]))&M;A[r-4]=(E[r]-t1)&M;E[r-4]=(t1-S1(E[r-1])-ch(E[r-1],E[r-2],E[r-3])-K[r]-w[r])&M
def scL2(ei):
 e=list(EB)
 for k,(wi,b)in enumerate(EF):
  if(ei>>k)&1:e[wi]|=1<<b
 return tuple(e)
def bs0():
 cl=[s0(1<<j)for j in range(32)];ag=[sum(1<<j for j in range(32)if(cl[j]>>i)&1)|(1<<(32+i))for i in range(32)]
 for c in range(32):
  p=next(r for r in range(c,32)if(ag[r]>>c)&1);ag[c],ag[p]=ag[p],ag[c]
  for r in range(32):
   if r!=c and((ag[r]>>c)&1):ag[r]^=ag[c]
 return [sum(1<<i for i in range(32)if(ag[i]>>(32+j))&1)for j in range(32)]
IC=bs0()
def s0i(y):
 x=0
 while y:l=y&-y;x^=IC[l.bit_length()-1];y^=l
 return x
pA=lambda a:(a&0x0003e1f8)|0x7ffc0e07
def pB(b):u=b&0xf77be9f9;return u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10)
pu4=lambda u:((u>>24)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>31)&1)<<3)
def ru4(Y,u4):c0,c1=rec_slp([(Y>>(5+i))&1 for i in range(25)],[(u4>>j)&1 for j in range(4)],1);return sum(b<<i for i,b in enumerate(c0)),sum(b<<i for i,b in enumerate(c1))
def sw5(rw,t6):fl=(rw^sum(((t6&0x3f)|0x40)<<(11*s)for s in range(23)))&MTE;fl|=fl>>1;fl|=fl>>2;fl|=fl>>3;return sum(1<<s for s in range(23)if not((fl>>(11*s))&1))
def s2q(R,ul,u14):
 u=[(ul>>i)&1 for i in range(11)];r=[(R>>i)&1 for i in range(30)];z=[0]*11;z[0]=u[0]^r[0];c=r[0]&u[0]
 for b in range(1,11):p=r[b]^u[b];z[b]=c^p;c=(r[b]&u[b])|(c&p)
 c11=c;u18=u[3]^u[7]^z[0];u19=u[4]^u[8]^z[1];u20=u[5]^u[9]^z[2];u21=u[10]^u[6]^z[3];t74=u[7]^z[4];t85=u[8]^z[5];t96=u[9]^z[6]
 pu25=u[10]^z[7];pu15=t74^u[5]^z[8];pu16=t85^u[6]^z[9];pu17=t96^u[7]^z[10];pu22=u[1]^u18;pu23=u19^u[2];pu24=u20^u[3];u25=pu25^u14
 c18=u18^u21^u[4]^pu25^r[18]^u14;c19=(r[18]&u18)|(c18&(r[18]^u18));z19=c19^r[19]^u19;c20=(r[19]&u19)|(c19&(r[19]^u19));z20=c20^r[20]^u20
 c21=(r[20]&u20)|(c20&(r[20]^u20));z21=c21^r[21]^u21;c22=(r[21]&u21)|(c21&(r[21]^u21));u15=pu15^z19;u16=pu16^z20;u17=pu17^z21;c14=u14^r[14]^u[0]^u21^u17
 c15=(r[14]|c14)if u14 else(r[14]&c14);p15=r[15]^u15;z15=c15^p15;c16=(r[15]&u15)|(c15&p15);p16=r[16]^u16;z16=c16^p16;c17=(r[16]&u16)|(c16&p16);p17=r[17]^u17;z17=c17^p17;c18t=(r[17]&u17)|(c17&p17)
 u22=pu22^z15;u23=pu23^z16;u24=pu24^z17;u11=u22^t74;u12=u23^t85;u13=u24^t96;u26=u22^u[5]^z19;u27=u23^u[6]^z20;u28=u24^u[7]^z21
 p11=r[11]^u11;z11=c11^p11;c12=(r[11]&u11)|(c11&p11);p12=r[12]^u12;z12=c12^p12;c13=(r[12]&u12)|(c12&p12);p13=r[13]^u13;z13=c13^p13;c14t=(r[13]&u13)|(c13&p13)
 u29=u14^u18^z11;u30=u15^u19^z12;u31=u16^u20^z13;ub=u+[u11,u12,u13,u14,u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31];bd=(c18t^c18)|(c14t^c14);c=c22
 for b in range(22,29):p=r[b]^ub[b];zb=c^p;c=(r[b]&ub[b])|(c&p);bd|=zb^(ub[(b+7)&31]^ub[(b+18)&31]^ub[b+3])
 return sum(ub[i]<<i for i in range(32)),(bd|(c^r[29]^u29)^u[4]^u15)^1
def dc7():
 dm={"=":{(0,0),(1,1)},"0":{(0,0)},"1":{(1,1)},"u":{(1,0)},"n":{(0,1)}}
 q="="*30;e0="0=======0=====100==000=0=======0";e1="0=======0=====110==000=0=======0";z="======uu=======u"+q[:16];u="=u"+q;z0="=0"+q
 cs=((u,e0,z,u,z0),("un"+q,e0,z,u,z0),(u,e0,z,"nn"+q,z0),(u,e0,z,"un"+q,"=="+q),(u,e0,"=====unu=======u"+q[:16],u,z0),("nn"+q,e0,z,u,z0),(u,e1,"======uu======un"+q[:16],u,z0))
 return sum(1 for i in range(7)for j in range(i+1,7)if any(dm[cs[i][r][p]].isdisjoint(dm[cs[j][r][p]])for r in range(5)for p in range(32)))
def _b1617():
 ex=[(16+(v&1),(((v>>5)&3,16+(v&1)-((v>>7)&3),(v>>9)&31),)+(()if(v>>14)&1 else(((v>>15)&3,16+(v&1)-((v>>17)&3),(v>>19)&31),)),(v>>1)&15)for v in _C]
 for _ in range(4):
  cs=set(ex)
  for k1,t1,a1 in list(ex):
   for k2,t2,a2 in list(ex):
    if k1!=k2 or len(t2)!=2 or a2 not in(6,9):continue
    for x,y in((t2[0],t2[1]),(t2[1],t2[0])):
     if len(t1)==2 and a1 in(6,9):
      for u,v in((t1[0],t1[1]),(t1[1],t1[0])):
       if v==x and u!=y and(k1,(u,y),9 if a1==a2 else 6)not in cs:nc=(k1,(u,y),9 if a1==a2 else 6);cs.add(nc);ex.append(nc)
     elif len(t1)==1 and t1[0]==x:
      nc=(k1,(y,),a1 if a2==9 else(3^a1))
      if nc not in cs:cs.add(nc);ex.append(nc)
 bb={16:[[]for _ in range(32)],17:[[]for _ in range(32)]}
 for kr,tm,al in ex:bb[kr][max(b for _,rw,b in tm if rw==kr)].append((tm,al))
 return bb
BB=_b1617()
def sr(A0,E0,W0,A1,E1,W1,r):
 mar,sar,mer,ser,mwr,swr=RM[r];ds=((s1(W1[r-2])+W1[r-7]+s0(W1[r-15]))-(s1(W0[r-2])+W0[r-7]+s0(W0[r-15])))&M;ix=r+4
 t10=(E0[ix-4]+S1(E0[ix-1])+ch(E0[ix-1],E0[ix-2],E0[ix-3])+K[r])&M;t11=(E1[ix-4]+S1(E1[ix-1])+ch(E1[ix-1],E1[ix-2],E1[ix-3])+K[r])&M
 t20=(S0(A0[ix-1])+mj(A0[ix-1],A0[ix-2],A0[ix-3]))&M;t21=(S0(A1[ix-1])+mj(A1[ix-1],A1[ix-2],A1[ix-3]))&M
 ce0,ce1,ca0,ca1=(A0[ix-4]+t10)&M,(A1[ix-4]+t11+ds)&M,(t10+t20)&M,(t11+t21+ds)&M;bb=BB[r];out=[];st=[0]
 def dfs(b,wl):
  if b==32:out.append(wl);return
  st[0]+=1;mw,sw,me,se,ma,sa=(mwr>>b)&1,(swr>>b)&1,(mer>>b)&1,(ser>>b)&1,(mar>>b)&1,(sar>>b)&1
  for bt in(0,1):
   w=wl|(bt<<b);wx1=((w+ds)>>b)&1
   if(bt^wx1)!=mw or(bt&mw)!=sw:continue
   exf=(ce0+w)&M;ex0,ex1=(exf>>b)&1,((ce1+w)>>b)&1
   if(ex0^ex1)!=me or(ex0&me)!=se:continue
   axf=(ca0+w)&M;ax0,ax1=(axf>>b)&1,((ca1+w)>>b)&1
   if(ax0^ax1)!=ma or(ax0&ma)!=sa:continue
   ok=1
   for tm,al in bb[b]:
    ci=0
    for q,(kd,rw,cb)in enumerate(tm):wd=(w if kd==2 else(exf if kd==1 else axf))if rw==r else(W0[rw]if kd==2 else(E0[rw+4]if kd==1 else A0[rw+4]));ci|=((wd>>cb)&1)<<q
    if not((al>>ci)&1):ok=0;break
   if ok:dfs(b+1,w)
 dfs(0,0);return out,st[0]
def p0a(wx,Ax,Ex,wy,Ay,Ey):
 BA=[Ax[i]for i in range(-4,16)];BE=[Ex[i]for i in range(-4,16)];CA=[Ay[i]for i in range(-4,16)];CE=[Ey[i]for i in range(-4,16)]
 Ai0={r:Ax[r]for r in range(10,14)};Ei0={r:Ex[r]for r in range(10,14)}
 for r in range(13,-1,-1):inv(Ai0,Ei0,wx,r)
 dnw=int([Ai0[-1],Ai0[-2],Ai0[-3],Ai0[-4],Ei0[-1],Ei0[-2],Ei0[-3],Ei0[-4]]==CV);e0,e1,a0,a1=BE[19],CE[19],BA[19],CA[19]
 me,se,ma,sa=e0^e1,e0&(e0^e1),a0^a1,a0&(a0^a1);hits=ts=g16n=g17n=0;sb=(1,2,3,9,12,13,14,19)
 for ix in range(256):
  w15=wx[15]^sum(((ix>>k)&1)<<sb[k]for k in range(8));dw=(w15-wx[15])&M;ne0,ne1,na0,na1=(e0+dw)&M,(e1+dw)&M,(a0+dw)&M,(a1+dw)&M
  if(ne0^ne1)!=me or(ne0&me)!=se or(na0^na1)!=ma or(na0&ma)!=sa:continue
  A0,E0,W0=BA[:19]+[na0],BE[:19]+[ne0],wx[:15]+[w15];A1,E1,W1=CA[:19]+[na1],CE[:19]+[ne1],wy[:15]+[w15];g16,s16=sr(A0,E0,W0,A1,E1,W1,16);ts+=s16
  if ix==0:g16n=len(g16);assert 0xbca1c321 in g16
  for g in g16:
   w60,w61=g,(g+0xf7801000)&M;t10=(E0[16]+S1(E0[19])+ch(E0[19],E0[18],E0[17])+K[16]+w60)&M;t20=(S0(A0[19])+mj(A0[19],A0[18],A0[17]))&M
   t11=(E1[16]+S1(E1[19])+ch(E1[19],E1[18],E1[17])+K[16]+w61)&M;t21=(S0(A1[19])+mj(A1[19],A1[18],A1[17]))&M
   g17,s17=sr(A0+[(t10+t20)&M],E0+[(A0[16]+t10)&M],W0+[w60],A1+[(t11+t21)&M],E1+[(A1[16]+t11)&M],W1+[w61],17);ts+=s17
   if ix==0 and g==0xbca1c321:g17n=len(g17);assert g17==[0x71e9ba98]
   if g17:hits+=1
 return dnw,g16n,g17n,hits,(288*256+16*ts)//256
def main():
 req=json.loads(sys.stdin.read());abc=b"abc\x80"+b"\x00"*52+struct.pack(">Q",24)
 fips_ok=int("".join(f"{x:08x}"for x in comp(IV,struct.unpack(">16I",abc),64))==hashlib.sha256(b"abc").hexdigest())
 id351_sfs_ok=int(MP!=M0 and comp(CV,MP,39)==comp(CV,M0,39));disj21=int(dc7()==21)
 wx,Ax,Ex=tr24(CV,MP);wy,Ay,Ey=tr24(CV,M0);dnw,g16n,g17n,p0ah,p0ao=p0a(wx,Ax,Ex,wy,Ay,Ey)
 l2=int(any(scL2(ei)==(Ex[10],Ex[11],Ex[12],Ex[13])for ei in range(512)));bs=1
 for r in range(14,18):
  t2=(S0(Ax[r-1])+mj(Ax[r-1],Ax[r-2],Ax[r-3]))&M;c1=c2=0
  for b in range(32):
   s1b=((Ex[r]>>b)&1)+((t2>>b)&1)+c1;s2b=((Ax[r]>>b)&1)+((Ax[r-4]>>b)&1)+c2
   if(s1b&1)!=(s2b&1):bs=0
   c1,c2=s1b>>1,s2b>>1
 Ab={r:Ax[r]for r in range(14,18)};Eb={r:Ex[r]for r in range(14,18)}
 for r in(17,16,15,14):inv(Ab,Eb,wx,r)
 p0a_ok=int(dnw and g16n==2 and g17n==1 and p0ah==1 and p0ao<2048 and l2 and bs and all(Ab[r]==Ax[r]and Eb[r]==Ex[r]for r in range(10,14))and Ay[17]==Ax[17]and Ey[18]==Ex[18]and((Ay[18]-Ax[18])&M)==0xc0000000)
 f8b=(2,3,9,10,13,14,15,16,19,20,26,27,30,31);f8h=0
 for m in range(1<<14):
  if((s0((sum(1<<b for k,b in enumerate(f8b)if(m>>k)&1)+0x40000000)&M)-s0(sum(1<<b for k,b in enumerate(f8b)if(m>>k)&1)))&M)==0x087ff000:f8h+=1
 f8_ok=int(f8h==1152);k11_ok=1
 for k in K11:
  nk=(~k)&0x7ff;n1,n2,n3,n7,n9=(nk>>1)&1,(nk>>2)&1,(nk>>3)&1,(nk>>7)&1,(nk>>9)&1;n5=(n2^n3)^1;n4=(n5&n1)^1;n10=(n9^1)&((n7&n5)^1)
  if(nk&1)!=0 or((nk>>6)&1)!=1 or((nk>>8)&1)!=0 or((nk>>5)&1)!=n5 or((nk>>4)&1)!=n4 or((nk>>10)&1)!=n10:k11_ok=0
 swar_ex=1
 for d in range(128):
  fl=d;fl|=fl>>1;fl|=fl>>2;fl|=fl>>3
  if((fl&1)^1)!=int(d==0):swar_ex=0
 out=[]
 for it in req["trials"]:
  tid=it["trial"];ws=struct.unpack(">420I",hashlib.shake_256(bytes.fromhex(it["seed"])+b"r39-v3-alg").digest(1680));fh=0
  for i in range(128):
   w9=(pA(ws[2*i])-pB(ws[2*i+1]))&M
   if((w9>>12)&1)==0 and((w9>>23)&1)==1 and((w9>>27)&1)==1 and((s0((w9+0xf7801000)&M)-s0(w9))&M)==0x03010000:fh+=1
  re=fb=0;cur=ws[256]
  for sp in range(512):
   B=pB((cur+sp*0x9e3779b9)&M);u=s0i(B);Y=(B-u)&M
   if(Y&0x1f)==0:
    c0,c1=ru4(Y&0x3fffffff,pu4(u))
    if c0!=u and c1!=u:re+=1
    fb+=1
    if fb>=4:break
  qe=ze=0
  for i in range(64):
   y=ws[260+i];R=(s0(y)-y)&0x3fffffff;ur,ok=s2q(R,y&0x7ff,(y>>14)&1)
   if ok!=1 or ur!=y:qe+=1
   ua,oa=s2q(R,y&0x7ff,((y>>14)&1)^1)
   if oa==1 and((s0(ua)-ua)&0x3fffffff)!=R:qe+=1
   c30=ws[324+(i&31)]&0x3fffffff;k30=ws[356+(i&31)]&0x3fffffff;s12=(c30&0x7ff)+((~k30)&0x7ff)+1
   rm1=((c30>>11)-(k30>>11)-1)&0x7ffff;r0=(rm1+1)&0x7ffff;rh=r0 if(s12>>11)&1 else rm1
   if((rh<<11)|(s12&0x7ff))!=((c30-k30)&0x3fffffff):ze+=1
  wb0=sum(ws[388+k]<<(32*k)for k in range(8));wb1=sum(ws[396+k]<<(32*k)for k in range(8));pe=0;p1=tid%189;p2=189+(tid%67)
  if pf_extract_1w(wb0,p1)!=sum(((wb0>>(p1+o))&1)<<ci for ci,o in enumerate(COSET_OFF)):pe+=1
  w5=wb0|(wb1<<256)
  if pf_extract_2w(wb0,wb1,p2)!=sum(((w5>>(p2+o))&1)<<ci for ci,o in enumerate(COSET_OFF)):pe+=1
  t6=ws[404]&0x3f;sm=sw5(wb0,t6);se=0
  for s in range(23):
   sv=(wb0>>(11*s))&0x7ff
   if((sm>>s)&1)!=int((sv&0x3f)==t6 and((sv>>6)&1)==1):se+=1
  mc=list(MP)
  for k in range(5):mc[3+k]=ws[405+k]
  mcp=[(mc[i]+D[i])&M for i in range(16)];Ai={r:Ax[r]for r in range(4,8)};Ei={r:Ex[r]for r in range(4,8)}
  for r in range(7,-1,-1):inv(Ai,Ei,mc,r)
  cvc=[Ai[-1],Ai[-2],Ai[-3],Ai[-4],Ei[-1],Ei[-2],Ei[-3],Ei[-4]];wxc,Axc,Exc=tr24(cvc,mc);wyc,Ayc,Eyc=tr24(cvc,mcp)
  r3=s0i((wxc[18]-s1(wxc[16])-wxc[11]-mc[2])&M);r4=s0i((wxc[19]-s1(wxc[17])-wxc[12]-r3)&M)
  r5=s0i((wxc[20]-s1(wxc[18])-wxc[13]-r4)&M);r6=s0i((wxc[21]-s1(wxc[19])-wxc[14]-r5)&M);r7=s0i((wxc[22]-s1(wxc[20])-wxc[15]-r6)&M)
  p0b_ok=int((r3,r4,r5,r6,r7)==tuple(mc[3:8])and all(Axc[r]==Ax[r]and Exc[r]==Ex[r]for r in range(4,18))and wxc[16]==0xbca1c321 and wxc[17]==0x71e9ba98 and((wyc[16]-wxc[16])&M)==0xf7801000 and((wyc[17]-wxc[17])&M)==0xc0000000 and all(wxc[r]==wyc[r]for r in range(18,24))and Ayc[17]==Axc[17]and Eyc[18]==Exc[18]and((Ayc[18]-Axc[18])&M)==0xc0000000)
  out.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":{"fips_ok":fips_ok,"id351_sfs_ok":id351_sfs_ok,"carriers_disjoint_21":disj21,"p0a_dfs_bwd_ok":p0a_ok,"p0a_slice256_hits_1":p0ah,"p0a_ops_per_cand":p0ao,"p0b_bij_inv_ok":p0b_ok,"f8_exact_9_128_ok":f8_ok,"k11_24_17word_ok":k11_ok,"swar_5op_ex_ok":swar_ex,"f9_21a8b_hits_of_128":fh,"u9t3_errors":re,"rec_u4_bp_errors":re,"solve_y_errors":qe+ze,"pf_swar_errors":pe+se}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
