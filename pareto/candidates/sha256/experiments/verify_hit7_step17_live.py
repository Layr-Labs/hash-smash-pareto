"""Hit7_EL8SWAP 16-stream (0x202+0x002f) 16 std-IV Step-17 witnesses (sid 0..15) + 448-CV org-seeded E2E (EB UCB, 0 FIPS fail)."""
import base64,hashlib,json,math,struct,sys
M=0xFFFFFFFF;DW8,DW9,DW10,DW11,DW12=0x80000000,0xEEFFE000,0x80000000,0xEBFBC9A8,0xFFDFD000
D16=[0]*8+[DW8,DW9,DW10,DW11,DW12,0,0,0]
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
K=struct.unpack('>39I',bytes.fromhex('428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e'))
A4,A5,A6,A7,E8,E9,E10,E11,W12,W13,W14,W15=0x5388f6c6,0x569d0bea,0x9835a0f0,0x5e2db960,0x8a4d80cb,0x479a59f1,0xb8105c51,0x5b55a100,0xfe24c323,0x992ddd74,0xe0f43016,0x538d83d9
G16,G17,A16L,A16R,A17,E16L,E16R,E17L,E17R,DE15,DA15,DA18,W11M=0x7d7caace,0x3b283423,0xc647ca46,0xc045ca46,0xcfa71a15,0x542b7058,0x542b5258,0xfbcdc570,0xfac58d71,0xe0040000,0x2013fe40,0x80000000,0x14044AA8
R26={d^s:c for d,c in((0x40017cc1,9830400),(0x3ffe8341,8388608),(0x400184c1,5652480),(0x400284c1,5652480),(0x40027cc1,5636096),(0x3ffd8341,4194304),(0x3ffe7b41,4194304),(0x3ffd7b41,4194304))for s in(0,0x80000000)}
B0P=struct.unpack('>15I',bytes.fromhex('04d27f03b20d37629c36abbd04da0eb92aed8d95a99b38da1b6100229399b64f6c968420e9be7bb293794359f2f1be92fcc69473ecd770d13301ebe7'))
WITS=tuple(struct.unpack_from('>8I',base64.b85decode('000CY(pRQU3ga7@pw^;9HSoDQmQBHx-FpEY09F710004yG6SCCqYDDI#Mg*;HW0ZwmMy`RgQXm-0G0p%003$^?B!2tlHx;#bV7|-wYa)I7KOl(QQ2Uw0G0p%004O-vrv}&EevC>sLADdHW|7-mL$NEm)E>q09F71001Fxx6G`B;?UZ=$r<D&HaWRUmIT3thhyP*0G0p%000Ny?du`F`h=wjc@dFlwUN0_7OcU6_vi~L0G0p%004G4A=x&~a@hMHF)dMUwmG^^76ib7=V&iC0G0p%008j>-SARM=RK+8;Mc8WHW|7~mL$N1(=3&20G0p%0013N)jR+=q;i44%_{|cHMzMzmW08OE)TFM0G0p%000G#=_?A4prAE41r0%awYfS!7KK2NnAbSK0G0p%001LYvu}k<n0N&K@aGF_HL<x*mW;uGP^AM)0G0p%001VW&RRKLrh>?+C|L<_wmG^>76ibACDr-;0G0p%0008nm$RVh&x^;!lyeP9HTgL>mPJ9AWT?Xp0G0p%000hCts$H1zeExQY?G;EwYj=D7KFf;_XflX09F710008u%)c{2xXBR&&~@l3HhH;BmBhh=y<jRW06+i$00AI0Is{7ptYNwNKzTtZwmCXX76m|qE$sFC09F71'),32*i)for i in range(16))
PL=(0,0x80000000,0x40000000,0xC0000000);CR=256.512592/98304.0
# 16 active Hit7_EL8SWAP streams: (k22, lo_a, hi_base, b21_pair)
ST=((0x202a8f,0x4190,0x15c40000,1),(0x002a8f,0x4190,0x15e40000,1),(0x20278f,0x4090,0x15c40000,1),(0x00278f,0x4090,0x15e40000,1),(0x202a6f,0x4180,0x15c40000,1),(0x002a6f,0x4180,0x15e40000,1),(0x20276f,0x4080,0x15c40000,1),(0x00276f,0x4080,0x15e40000,1),(0x202a8d,0x4190,0x15c40000,0),(0x20278d,0x4090,0x15c40000,0),(0x202a6d,0x4180,0x15c40000,0),(0x20276d,0x4080,0x15c40000,0),(0x202a91,0x4190,0x15c40000,0),(0x202791,0x4090,0x15c40000,0),(0x202a71,0x4180,0x15c40000,0),(0x202771,0x4080,0x15c40000,0))
R=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:R(x,2)^R(x,13)^R(x,22);S1=lambda x:R(x,6)^R(x,11)^R(x,25)
s0=lambda x:R(x,7)^R(x,18)^(x>>3);s1=lambda x:R(x,17)^R(x,19)^(x>>10)
ch=lambda e,f,g:((e&f)^((~e&M)&g))&M;mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
f8=lambda w:((s0((w+DW8)&M)-s0(w))&M)==0x11002000
f9=lambda w:((s0((w+DW9)&M)-s0(w))&M)==0x06020000
def f8f(w):
 for by,bw in((13,20),(24,10),(28,3)):
  if(s0(w)>>by)&1:w^=1<<bw
 return w
def c39(iv,m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 a,b,c,d,e,f,g,h=iv;A=[];E=[]
 for r in range(39):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M;A.append(a);E.append(e)
 return[(iv[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h))],A,E,w
def bm1(cv,a0,a1,a2,a3):
 a,b,c,d,e,f,g,h=cv;tg=(a0,a1,a2,a3,A4,A5,A6,A7,E8,E9,E10,E11);w=[]
 for i in range(12):
  t2=(S0(a)+mj(a,b,c))&M;ne=(tg[i]+d-t2)&M if i<8 else tg[i];t1=(ne-d)&M
  w.append((t1-h-S1(e)-ch(e,f,g)-K[i])&M);h,g,f,e,d,c,b,a=g,f,e,ne,c,b,a,(t1+t2)&M
 return w+[W12,W13,W14,W15]
def pr(cv,mL):
 mR=[(mL[i]+D16[i])&M for i in range(16)];_,AL,EL,wL=c39(cv,mL);_,AR,ER,wR=c39(cv,mR)
 return AL,EL,wL,AR,ER,wR,[(wR[i]-wL[i])&M for i in range(39)]
def e2e(sd):
 s14,s15=s1(W14),s1(W15);CB,CW,E7B,CE6,CKP=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M,(E11-A7-S1(E10)-ch(E10,E9,E8)-K[11])&M,(A7-S0(A6)-mj(A6,A5,A4))&M,(A6-S0(A5))&M,(E10-A6-S1(E9)-K[10])&M
 tw=[(0x76fa8983+(m3<<12)+(d1<<17)+(d2<<23)-dt*0x70000000)&0x7fffffff for m3 in(0,1,2)for d1 in(0,1)for d2 in(0,1)for dt in(0,1)]
 pwl=[0x3ffe3c0f|i>>6<<4|(i&7)<<7|(i>>3&7)<<14 for i in range(512)]
 hi={s[0]for s in ST};bk={};u11=set()
 for k22,lo,hb,_ in ST:
  for i in range(512):
   w11=((hb+((i>>6&3)<<22))|lo|(i>>3&1)<<15|i&7|(i>>4&1)*0x10000|(i>>5&1)<<19|i>>8<<31)&M
   if(s0((w11+DW11)&M)-s0(w11))&M not in R26:continue
   e7=(CW-w11)&M;a3=(e7-E7B)&M;c6=(CE6-mj(A5,A4,a3))&M;kp=(CKP-c6-ch(E9,E8,e7))&M
   if kp&0x3fffff==k22:bk.setdefault(kp,[]).append((a3,c6,e7,w11));u11.add((a3&0x7ff,c6&0x7ff,e7&0x7ff,kp&0x7ff))
 k2s=set()
 for a3l,c6l,e7l,k11 in u11:
  dp={(0,0)}
  for b in range(11):
   b4,b3,b6,b8,b7,bf=A4>>b&1,a3l>>b&1,c6l>>b&1,E8>>b&1,e7l>>b&1,0x983>>b&1;nd=set()
   for a2,st in dp:
    ce,br=st>>1,st&1
    for v in(0,1):
     q=v+b6+ce;d=(b4|b3 if v else b4&b3)-(b7 if b8 else q&1)-br
     if d&1==bf:nd.add((a2|v<<b,(q>>1)<<1|(d<0)))
   dp=nd
  k2s|={(k11,a2)for a2,_ in dp}
 k2l=sorted(k2s);brw=[sum(1<<j for j in range(32)if s0(1<<j)>>b&1)for b in range(32)]
 def mdb(pa):
  rw=[(brw[b]^1<<b,0)for b in range(6)]+[(brw[b],0)for b in(10,13,24,28)]+[(brw[0]^brw[11],0),(brw[3]^brw[20],1),(brw[2]^brw[30],pa)]
  pv=[];r=0
  for cl in range(32):
   f=next((i for i in range(r,len(rw))if rw[i][0]>>cl&1),None)
   if f is None:continue
   rw[r],rw[f]=rw[f],rw[r];pm,pc=rw[r]
   for i in range(len(rw)):
    if i!=r and rw[i][0]>>cl&1:rw[i]=(rw[i][0]^pm,rw[i][1]^pc)
   pv.append(cl);r+=1
  p0=sum(1<<cl for(_,c),cl in zip(rw,pv)if c);vc=[1<<fc|sum(1<<cl for(m,_),cl in zip(rw,pv)if m>>fc&1)for fc in range(32)if fc not in pv]
  def sp(vs,u0,z0):
   us,zs=[u0],[z0]
   for v in vs:us+=[x^v for x in us];sv=s0(v);zs+=[x^sv for x in zs]
   return us,zs
  return sp(vc[:15],0,0)+sp(vc[15:],p0,s0(p0))
 db=mdb(0),mdb(1);sb=bytes.fromhex(sd);N=448;hcv=[0]*N;fb_=0;cvs=[];sxvs=[];a5=(1<<512)-1
 npwp=[sum(1<<i for i,w in enumerate(pwl)if(-w&M)>>b&1)for b in range(32)]
 for ci in range(N):
  cv,_,_,_=c39(IV,struct.unpack('>16I',hashlib.shake_256(b"h932_e2e:"+sb+ci.to_bytes(2,"big")).digest(64)))
  ce0=(cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))&M;cw0=(ce0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K[0])&M
  ch0=(-cv[6]-K[1])&M;c9=(G16-s14-cw0)&M;cx0=(c9-CB-ch0)&M;c01,ca1,c45=cv[0]^cv[1],cv[0]&cv[1],cv[4]^cv[5]
  cvs.append((cv,ce0,ch0,c9,cx0));a=[0]*32;e=[0]*32;ca=ce=0
  for b in range(32):cb,nb,eb0=-(c9>>b&1)&a5,npwp[b],-(ce0>>b&1)&a5;ab=cb^nb^ca;ca=cb&nb|(cb^nb)&ca;a[b]=ab;eb=ab^eb0^ce;ce=ab&eb0|(ab^eb0)&ce;e[b]=eb
  sm=[-((cx0-0x76fa8983)>>b&1)&a5 for b in range(5)]
  def ad5(v,c=0):
   for b in range(5):s_,vb=sm[b],v[b];sm[b]=s_^vb^c;c=s_&vb|(s_^vb)&c
  for v,c in(([(a[b]&(-(c01>>b&1)&a5))^(-(ca1>>b&1)&a5)for b in range(5)],0),([(e[b]&(-(c45>>b&1)&a5))^(-(cv[5]>>b&1)&a5)for b in range(5)],0),([a[b]^a5 for b in range(5)],a5),([a[b+2&31]^a[b+13&31]^a[b+22&31]for b in range(5)],0),([e[b+6&31]^e[b+11&31]^e[b+25&31]for b in range(5)],0)):ad5(v,c)
  mk=(sm[0]|sm[1]|sm[2]|sm[3]|sm[4])^a5;row=[]
  while mk:
   lb=mk&-mk;i9=lb.bit_length()-1;mk^=lb;xs=[]
   for pm in PL:a0s=(c9-(pwl[i9]^pm))&M;e0s=(a0s+ce0)&M;xs.append((cx0+S0(a0s)+mj(a0s,cv[0],cv[1])+S1(e0s)+ch(e0s,cv[4],cv[5])-a0s)&M)
   row.append((i9,xs))
  sxvs.append(row)
 clw=[]
 for pa in(0,1):
  qm={};pl0=pa*2
  for lc,row in enumerate(sxvs):
   for i9,xs in row:
    for dp in(0,1):
     xv=xs[pl0+dp]
     if(xv-0x76fa8983)&63:continue
     bt=lc<<17|i9<<8|(pl0+dp)<<6
     for fi,f0 in enumerate(tw):
      k=((xv-f0)&M)>>6&0x1FFFFFF;tg=bt|fi;p=qm.get(k)
      if p is None:qm[k]=tg
      elif type(p)is int:qm[k]=[p,tg]
      else:p.append(tg)
  qg=qm.get;ui_,zi_,ou_,oz_=db[pa]
  for ou,oz in zip(ou_,oz_):
   for ui,zi in zip(ui_,zi_):
    u=ui^ou;z=zi^oz;ht=qg((z-u)>>6&0x1FFFFFF)
    if ht is not None:
     du=(z-u)&M
     for tg in((ht,)if type(ht)is int else ht):
      fi,pl,i9,ci=tg&63,tg>>6&3,tg>>8&511,tg>>17;cv,ce0,ch0,c9,cx0=cvs[ci];pw=pwl[i9]^PL[pl]
      if not f9((pw-z)&M):continue
      a0s=(c9-pw)&M;e0s=(a0s+ce0)&M;s0a,mja,s1e,che=S0(a0s),mj(a0s,cv[0],cv[1]),S1(e0s),ch(e0s,cv[4],cv[5])
      f0=tw[fi];df=(du-(((cx0+s0a+mja+s1e+che-a0s)&M)-f0&M))&M
      if df&0x3FFFFFFF:continue
      a1=(u-(ch0-s0a-mja-s1e-che))&M;e1=(cv[2]+a1-s0a-mja)&M;cw2=(-S0(a1)-mj(a1,a0s,cv[0])-cv[5]-S1(e1)-ch(e1,e0s,cv[4])-K[2])&M
      clw.append((ci,cv,a0s,a1,(f0-df)&M,cw2,(G17-s15-u-cw2)&M))
 k2m={}
 for k,a in k2l:k2m.setdefault(k,[]).append(a)
 gr=[(0x38400000|k22,k22&0x7ff,pf,k2m[k22&0x7ff])for k22,_,_,pf in ST if k22&0x200000]
 def fa(xs,ys,c=0):
  os_=[]
  for xb,yb in zip(xs,ys):p=xb^yb;os_.append(p^c);c=xb&yb|p&c
  return os_,c
 for si in range(0,len(clw),128):
  sub=clw[si:si+128];B=len(sub)
  for kp0,kt,pf,al in gr:
   ns=len(al);np=ns*(2 if pf else 1);op=(1<<np)-1;AL=(1<<B*np)-1;rp_=AL//op;me=(1<<ns)-1;mo=me<<ns if pf else 0
   ap=[sum((1<<ii|(1<<ii+ns if pf else 0))for ii,v in enumerate(al)if v>>b&1)*rp_ for b in range(11)];cp=[0]*11;rp=[0]*31
   for j,(_,_,_,_,_,cw2,cn2)in enumerate(sub):
    sh=j*np;bk_=op<<sh;ej,oj=me<<sh,mo<<sh
    for b in range(11):
     if cw2>>b&1:cp[b]|=bk_
    Ra=(cn2-kp0)&0x7FFFFFFF
    if pf:
     Rb=(cn2-kp0-0x200000)&0x7FFFFFFF
     for b in range(31):ra,rb=Ra>>b&1,Rb>>b&1;rp[b]|=bk_ if ra and rb else ej if ra else oj if rb else 0
    else:
     for b in range(31):
      if Ra>>b&1:rp[b]|=bk_
   u,_=fa(ap,cp);z,c11=fa(u,rp[:11])
   u18,u19,u20,u21=u[3]^u[7]^z[0],u[4]^u[8]^z[1],u[5]^u[9]^z[2],u[10]^u[6]^z[3]
   u418,u021,t15,t16,t17=u18^u21^u[4],u[0]^u21,u[7]^z[4]^u[5]^z[8],u[8]^z[5]^u[6]^z[9],u[9]^z[6]^u[7]^z[10]
   for u14b in(0,1):
    u14=AL if u14b else 0;u25=u[10]^z[7]^u14;c18=u418^u25^rp[18]
    (_,z19,z20,z21),c22=fa(rp[18:22],(u18,u19,u20,u21),c18)
    u15,u16,u17=t15^z19,t16^z20,t17^z21;c14=u021^u17^rp[14]^u14
    (_,z15,z16,z17),cc=fa(rp[14:18],(u14,u15,u16,u17),c14);sv=(cc^c18)^AL
    if not sv:continue
    u22,u23,u24=u[1]^u18^z15,u[2]^u19^z16,u[3]^u20^z17;u11,u12,u13=u22^u[7]^z[4],u23^u[8]^z[5],u24^u[9]^z[6]
    (z11,z12,z13),cc=fa(rp[11:14],(u11,u12,u13),c11);sv&=(cc^c14)^AL
    if not sv:continue
    u26,u27,u28,u29,u30,u31=u22^u[5]^z19,u23^u[6]^z20,u24^u[7]^z21,u18^u14^z11,u15^u19^z12,u16^u20^z13
    cya=c22;brs=bd=0
    for k,yk,sk in zip(range(9),(u22,u23,u24,u25,u26,u27,u28,u29,u30),(u29^u[8]^u25,u30^u[9]^u26,u31^u[10]^u27,u[0]^u11^u28,u[1]^u12^u29,u[2]^u13^u30,u[3]^u14^u31,u[4]^u15,u[5]^u16)):
     rk=rp[22+k];s_=yk^rk^cya;cya=yk&rk|(yk^rk)&cya;dk=s_^sk^brs;brs=(s_^AL)&sk|(s_^sk^AL)&brs
     if k not in(0,2):bd|=dk
    sv&=bd^AL;ups=(u11,u12,u13,0,u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31)
    while sv:
     lb=sv&-sv;ps=lb.bit_length()-1;sv^=lb;al_=al[ps%np%ns];ci,cv,a0s,a1,fib,cw2,cn2=sub[ps//np]
     yv=(al_+cw2)&0x7FF|u14b<<14
     for bi,uv in enumerate(ups,11):
      if bi!=14 and uv>>ps&1:yv|=1<<bi
     kp=(cn2-(s0(yv)-yv&M))&M
     if kp&0x7FF!=kt or kp&0x3fffff not in hi:continue
     a2=(yv-cw2)&M
     for a3,c6,e7,w11 in bk.get(kp,()):
      e6=(a2+c6)&M
      if(mj(A4,a3,a2)-ch(E8,e7,e6))&M==fib and(e6^e7)>>31==0:
       mL=bm1(cv,a0s,a1,a2,a3)
       if not(f8(mL[8])and f8(mL[10])):continue
       AL_,EL_,wL,AR_,ER_,wR,dw=pr(cv,mL);hcv[ci]+=1
       fb_+=not(wL[16]==G16 and wL[17]==G17 and mL[11]==w11 and AL_[17]==AR_[17]==A17 and EL_[17]==E17L and ER_[17]==E17R and(AR_[18]-AL_[18])&M==DA18 and ER_[18]==EL_[18]and f9(mL[9])and not any(dw[18:24])and dw[24]==0x06020000 and dw[25]==dw[27]==0)
 tot=sum(hcv);mc=tot/N;vc=sum((x-mc)**2 for x in hcv)/(N-1);L=math.log(200.0);ucb=mc+math.sqrt(2*vc*L/N)+7*16*L/(3*(N-1))
 return N,len(clw),tot,fb_,ucb,int(ucb>=CR),(mc-CR)/math.sqrt(175/98304.0/N)
W12OK=int(((s0((W12+DW12)&M)-s0(W12)+DW11)&M)==0);E8OK=int(((S1(E8^0x80000000)-S1(E8))&M)==0x01efffc0)
def t0(sd):
 no=ns=nc=nw=nck=0;cls=set();sids=set()
 CW,E7B,CE6,CKP=(E11-A7-S1(E10)-ch(E10,E9,E8)-K[11])&M,(A7-S0(A6)-mj(A6,A5,A4))&M,(A6-S0(A5))&M,(E10-A6-S1(E9)-K[10])&M
 sk={s[0]:i for i,s in enumerate(ST)};disj=set()
 for k22,lo,hb,_ in ST:
  for i in range(512):
   w11=((hb+((i>>6&3)<<22))|lo|(i>>3&1)<<15|i&7|(i>>4&1)*0x10000|(i>>5&1)<<19|i>>8<<31)&M
   if(s0((w11+DW11)&M)-s0(w11))&M not in R26:continue
   e7=(CW-w11)&M;a3=(e7-E7B)&M;c6=(CE6-mj(A5,A4,a3))&M;kp=(CKP-c6-ch(E9,E8,e7))&M
   if kp&0x3fffff==k22:disj.add(w11)
 for b15,a0,a1,a2,a3,w11,w18,rc in WITS:
  cv,_,_,_=c39(IV,list(B0P)+[b15]);mL=bm1(cv,a0,a1,a2,a3);AL,EL,wL,AR,ER,wR,dw=pr(cv,mL)
  no+=all(AL[r]==AR[r]and EL[r]==ER[r]for r in range(8))and mL[11]==w11 and wL[18]==wR[18]==w18 and AL[16]==A16L and AR[16]==A16R and AL[17]==AR[17]==A17 and EL[16]==E16L and ER[16]==E16R and EL[17]==E17L and ER[17]==E17R and(ER[15]-EL[15])&M==DE15 and(AR[15]-AL[15])&M==DA15
  ns+=(AR[18]-AL[18])&M==DA18 and ER[18]==EL[18];nc+=not any(dw[18:24])and dw[24]==0x06020000 and dw[25]==dw[27]==0
  e7=(CW-w11)&M;c6=(CE6-mj(A5,A4,(e7-E7B)&M))&M;k22=(CKP-c6-ch(E9,E8,e7))&0x3fffff
  if k22 in sk:sids.add(sk[k22])
  ds=(s0((w11+DW11)&M)-s0(w11))&M;rk=R26.get(ds,0)
  if rk==rc>0:cls.add(ds);nw+=rc
  nck+=((w11^(w11+DW11))&M)==W11M
 N,ncl,tot,fb_,ucb,uok,z1s=e2e(sd);w12e8=int(W12OK and E8OK)
 a0=int(no==ns==nc==nck==16 and len(sids)==16 and len(disj)==2304 and len(cls)==5 and w12e8 and N==448 and fb_==0 and uok==1);assert a0==1,(no,ns,nc,nck,len(sids),len(disj),len(cls),w12e8,fb_,uok)
 return{"std_iv_wits_ok":no,"distinct_sids":len(sids),"std_iv_s18_diff_ok":ns,"std_iv_sched_ok":nc,"distinct_r26_cls":len(cls),"r26_sum_div_16384":nw//16384,"w11_carry_kill_ok":nck,"w12_e8_ok":w12e8,"e2e_cvs_tested":N,"e2e_claws_found":ncl,"e2e_s17_live_pairs":tot,"e2e_fips_fail":fb_,"e2e_eb_ucb_cv":round(ucb,6),"e2e_eb_ucb_incl_ok":uok,"e2e_z1s":round(z1s,4),"all_trial0_ok":a0}
def tn(sd):
 ws=struct.unpack('>24I',hashlib.shake_256(bytes.fromhex(sd)).digest(96));wb=WITS[0][5]
 rh=sum((s0((wk+DW11)&M)-s0(wk))&M in R26 for w in ws[:16]for wk in((wb^w&0xE8E91000)&M,));fh=sum(f8(f8f(w))for w in ws[:16])
 mL=list(ws[:16]);mL[8:16]=[f8f(mL[8]),0x13cc642c,f8f(mL[10]),wb,W12,W13,W14,W15]
 mL[1]=(G17-s1(W15)-mL[10]-s0(mL[2]))&M;mL[0]=(G16-s1(W14)-mL[9]-s0(mL[1]))&M
 cv,_,_,_=c39(IV,ws[:16]);AL,EL,wL,AR,ER,_,dw=pr(cv,mL)
 p8=int(all(AL[r]==AR[r]and EL[r]==ER[r]for r in range(8)))
 sch=int(dw[23]==dw[25]==dw[27]==0 and dw[24]==0x06020000 and(dw[26]!=0x80000000 or(s1((wL[26]+0x80000000)&M)-s1(wL[26]))&M!=0x00203000 or not any(dw[28:])))
 ww=list(ws[:16])+[0]*5
 for i in range(4,-1,-1):ww[i]=(ws[i+16]-s1(ws[i+14])-ws[i+9]-s0(ww[i+1]))&M
 for i in range(16,21):ww[i]=(s1(ww[i-2])+ww[i-7]+s0(ww[i-15])+ww[i-16])&M
 b5=int(ww[16:21]==list(ws[16:21]));assert p8 and W12OK and sch and b5 and E8OK and rh==fh==16
 return{"pre8_collide_ok":p8,"w12_ds0_ok":W12OK,"dw27_38_zero_ok":sch,"w11_free_r26_hits":rh,"f8_forced_hits":fh,"sfs_bwd5_ok":b5,"e8_s1_ok":E8OK}
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0(t["seed"])if int(t["trial"])==0 else tn(t["seed"])}for t in req["trials"]]},separators=(",",":"),sort_keys=True))
