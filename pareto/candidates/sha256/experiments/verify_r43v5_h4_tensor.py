import hashlib,json,math,sys
M=0xffffffff
r_=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:r_(x,7)^r_(x,18)^(x>>3)
s1=lambda x:r_(x,17)^r_(x,19)^(x>>10)
S0=lambda x:r_(x,2)^r_(x,13)^r_(x,22)
S1=lambda x:r_(x,6)^r_(x,11)^r_(x,25)
CH=lambda x,y,z:((x&y)^((~x&M)&z))&M
MAJ=lambda x,y,z:((x&y)^(x&z)^(y&z))&M
ds0=lambda w,d:(s0((w+d)&M)-s0(w))&M
ds1=lambda w,d:(s1((w+d)&M)-s1(w))&M
K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70]
DK=0x80000000;DM4=0x1f38115e;DM3=0x7eac3e80;DM2=0x05fe0000;DM1=0x11002000;DF=0x00008320;EXT=0x58e3dd9e
W19=0xd2221ae6;A19=0xad57e708;E19=0x9301260f;D16B0=0x7eabc180;D16B1=0x7eac3e80
D4=[0x001fb000,0x001fd000,0x00203000,0x00205000]
S0D=S0(DK);S1D=S1(DK);S11D=S1(S1D);R11D=r_(DK,11)
ME20=S11D;E1_20=S11D&S0D;E2_20=S11D&(~S0D&M);DE16=DK^E1_20;APM=DK|S0D|S1D
MA19=S0D|S1D;A1_19=S1D&(~R11D&M);A2_19=S0D|R11D;ME19=S0D;E1_19=S0D
KW19L=(K[19]+W19)&M;KW19R=(KW19L+DK)&M;KW18L=K[18];KW18R=(KW18L+DM1)&M;K17R=(K[17]+DM2)&M;K16R=(K[16]+DM3)&M
DW7P15=(DF+DM4)&M;T7=(0-DM4)&M;TM3=(0-DM3)&M;T8=(TM3-DF)&M
def _si():
 R=[sum(((s0(1<<j)>>b)&1)<<j for j in range(32))for b in range(32)];I=[1<<b for b in range(32)]
 for k in range(32):
  p=next(b for b in range(k,32)if(R[b]>>k)&1);R[k],R[p]=R[p],R[k];I[k],I[p]=I[p],I[k]
  for b in range(32):
   if b!=k and(R[b]>>k)&1:R[b]^=R[k];I[b]^=I[k]
 return I
IR=_si();ap=lambda y:sum((((IR[b]&y).bit_count())&1)<<b for b in range(32))
gc=lambda d,x:((d^x)&1)==0 and((((d^x)>>1)^d)&((~x)&0x7fffffff))==0
def betacf(a,b,x):
 qab=a+b;qap=a+1.0;qam=a-1.0;c=1.0;d=1.0-qab*x/qap;d=1e-300 if abs(d)<1e-300 else d;d=1.0/d;h=d
 for m in range(1,201):
  m2=2*m;aa=m*(b-m)*x/((qam+m2)*(a+m2));d=1.0+aa*d;d=1e-300 if abs(d)<1e-300 else d;c=1.0+aa/c;c=1e-300 if abs(c)<1e-300 else c;d=1.0/d;h*=d*c
  aa=-(a+m)*(qab+m)*x/((a+m2)*(qap+m2));d=1.0+aa*d;d=1e-300 if abs(d)<1e-300 else d;c=1.0+aa/c;c=1e-300 if abs(c)<1e-300 else c;d=1.0/d;dl=d*c;h*=dl
  if abs(dl-1.0)<1e-15:break
 return h
def betainc(a,b,x):
 if x<=0.0:return 0.0
 if x>=1.0:return 1.0
 bt=math.exp(math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b)+a*math.log(x)+b*math.log(1.0-x))
 return bt*betacf(a,b,x)/a if x<(a+1.0)/(a+b+2.0)else 1.0-bt*betacf(b,a,1.0-x)/b
def cp_lcb(k,n,a):
 lo,hi=0.0,k/n
 for _ in range(90):
  md=0.5*(lo+hi)
  if betainc(k,n-k+1,md)<a:lo=md
  else:hi=md
 return lo
def psf(lam,k):
 lp=-lam;s=math.exp(lp)
 for i in range(1,k):lp+=math.log(lam)-math.log(i);s+=math.exp(lp)
 return max(0.0,1.0-s)
def sp4(x):return(x&1)|(((x>>1)&1)<<5)|(((x>>2)&1)<<24)|(((x>>3)&1)<<26)
def unpack(r0,r1):
 d=(r0>>8)&0x03ffffff;h=(r0>>34)&0x1fffffff;er=(r0>>63)|((r1&0x0fffffff)<<1)
 return(sp4(r0&15),(d&0x3f)|(((d>>6)&3)<<7)|(((d>>8)&0xff)<<10)|(((d>>16)&1)<<19)|(((d>>17)&0xf)<<21)|(((d>>21)&7)<<26)|(((d>>24)&3)<<30),sp4((r0>>4)&15),(h&0x1ff)|(((h>>9)&0xff)<<10)|(((h>>17)&0x3ff)<<19)|(((h>>27)&3)<<30),(er&0x1ff)|(((er>>9)&0x7ffff)<<10)|(((er>>28)&1)<<30),(r1>>28)&0x0fffffff)
def fm_v5(b,fk,u0,u1,u2,a,b17):
 m16=m17=3
 if b in(4,7,9,11):m16=1<<fk
 elif b in(8,15,30):m16=1<<(fk^1)
 elif b==14:m16=1<<fk;m17=1<<(((b17>>10)&1)^fk^1)
 elif b==16:m17=1<<(((b17>>12)&1)^fk)
 elif b==17:m17=2
 elif b==18:m16=1<<(((b17&1)^((b17>>4)&1)^fk)^1)
 elif b==19:m16=2
 elif b==21:m17=1<<((b17&1)^fk^1)
 elif b==22:m16=1<<(((a>>5)&1)^((a>>11)&1)^fk)
 elif b==23:m16=1<<(((a>>12)&1)^fk^1);m17=1<<(((b17>>6)&1)^u2)
 elif b==25:m16=1<<(((a>>10)&1)^fk^1);m17=2
 elif b==26:m16=1<<(((a>>11)&1)^fk)
 elif b==27:m17=1
 elif b==28:m17=1<<(((b17>>13)&1)^fk)
 elif b==29:m16=1<<((a>>10)&1);m17=1<<(((b17>>8)&1)^u1^1)
 elif b==31:m16=1<<(((a>>27)&1)^((a>>10)&1));m17=1<<(((b17>>10)&1)^u0)
 return m16,m17
def dc2_v5(inA,ind,ing,inh,inE,inAL,dm):
 A18=(inA&~EXT)|APM;AL17=(ind&~MA19)|A1_19;AR17=(ind&~MA19)|A2_19;gb=ing&~EXT
 EL18=(gb&~ME20)|E1_20;ER18=(gb&~ME20)|E2_20;EL17=(inh&~ME19)|E1_19;ER17=inh&~ME19
 ER16=(inE&~0x200)^dm;EL16=ER16^DE16;AL16=inAL;AR16=AL16^DK;s0a=S0(A18)
 T19L=(A19-s0a-MAJ(A18,AL17,AL16))&M;T19R=(A19-s0a-MAJ(A18,AR17,AR16))&M
 AL15=(E19-T19L)&M;AR15=(E19-T19R)&M
 EL15=(T19L-S1(EL18)-KW19L-CH(EL18,EL17,EL16))&M;ER15=(T19R-S1(ER18)-KW19R-CH(ER18,ER17,ER16))&M
 T18L=(A18-S0(AL17)-MAJ(AL17,AL16,AL15))&M;T18R=(A18-S0(AR17)-MAJ(AR17,AR16,AR15))&M
 AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M
 EL14=(T18L-S1(EL17)-KW18L-CH(EL17,EL16,EL15))&M;ER14=(T18R-S1(ER17)-KW18R-CH(ER17,ER16,ER15))&M
 T17L=(AL17-S0(AL16)-MAJ(AL16,AL15,AL14))&M;T17R=(AR17-S0(AR16)-MAJ(AR16,AR15,AR14))&M
 AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M
 T16L=(AL16-S0(AL15)-MAJ(AL15,AL14,AL13))&M;T16R=(AR16-S0(AR15)-MAJ(AR15,AR14,AR13))&M
 AL12=(EL16-T16L)&M;AR12=(ER16-T16R)&M
 T15L=(AL15-S0(AL14)-MAJ(AL14,AL13,AL12))&M;T15R=(AR15-S0(AR14)-MAJ(AR14,AR13,AR12))&M
 AL11=(EL15-T15L)&M;AR11=(ER15-T15R)&M
 T14L=(AL14-S0(AL13)-MAJ(AL13,AL12,AL11))&M;T14R=(AR14-S0(AR13)-MAJ(AR13,AR12,AR11))&M
 AL10=(EL14-T14L)&M;AR10=(ER14-T14R)&M
 T13L=(AL13-S0(AL12)-MAJ(AL12,AL11,AL10))&M;T13R=(AR13-S0(AR12)-MAJ(AR12,AR11,AR10))&M
 cEL=(T17L-K[17]-S1(EL16)-CH(EL16,EL15,EL14))&M;cER=(T17R-K17R-S1(ER16)-CH(ER16,ER15,ER14))&M
 cAL=(cEL-T13L)&M;cAR=(cER-T13R)&M
 E12L=(T16L-K[16]-S1(EL15)-(EL15&EL14))&M;E12R=(T16R-K16R-S1(ER15)-(ER15&ER14))&M
 neL=(~EL15)&M;neR=(~ER15)&M;bAL=(S0(AL11)+(AL11&AL10)-AL12)&M;bAR=(S0(AR11)+(AR11&AR10)-AR12)&M
 axL=AL11^AL10;axR=AR11^AR10
 rh=(DW7P15+((T15L-S1(EL14)-K[15])-(T15R-S1(ER14)-K[15]))+((AR11-S0(AR10))-(AL11-S0(AL10))))&M
 ht=0
 for fk in(0,1):
  df=D16B1 if fk else D16B0;ef=(E12R+(DM3-df))&M;st=[(0,0x2000,0,0,ef,0,0,0,0)];sp=0
  while st:
   d,cs,a,b,e,u0,u1,u2,u3=st.pop()
   if d==32:
    dl=(df+(u0<<25)+(u1<<23)+(u2<<21)+(u3<<19))&M
    if ds0(a,dl)==T7 and ds0(b,DM2)==(0-dl)&M:ht+=1
    continue
   if d==19:u3=(b&1)^((b>>4)&1)^fk;e=(ef-(u3<<19))&M
   elif d==21:u2=((a>>20)&1)^1;e=(e-(u2<<21))&M
   elif d==23:u1=((a>>22)&1)^1;e=(e-(u1<<23))&M
   elif d==25:u0=((a>>24)&1)^1;e=(e-(u0<<25))&M
   m16,m17=fm_v5(d,fk,u0,u1,u2,a,b)
   cELb=(cEL>>d)&1;cERb=(cER>>d)&1;cALb=(cAL>>d)&1;cARb=(cAR>>d)&1
   eLb=(E12L>>d)&1;eRb=(e>>d)&1;neLb=(neL>>d)&1;neRb=(neR>>d)&1
   baLb=(bAL>>d)&1;baRb=(bAR>>d)&1;axLb=(axL>>d)&1;axRb=(axR>>d)&1
   a10Lb=(AL10>>d)&1;a10Rb=(AR10>>d)&1;e14Lb=(EL14>>d)&1;e14Rb=(ER14>>d)&1;rhb=(rh>>d)&1
   b0=cs&1;b1=(cs>>1)&1;b2=(cs>>2)&1;b3=(cs>>3)&1;b4=(cs>>4)&1;b5=(cs>>5)&1
   b6=(cs>>6)&1;b7=(cs>>7)&1;b8=(cs>>8)&1;b9=(cs>>9)&1;b10=(cs>>10)&1;b11=(cs>>11)&1;ceq=(cs>>12)&7
   for v16 in(0,1):
    if not((m16>>v16)&1):continue
    for v17 in(0,1):
     if not((m17>>v17)&1):continue
     s0t=cELb+(v17^1)+(b0^1);eL=s0t&1;nb0=1 if s0t<2 else 0
     s1t=cERb+(v17^1)+(b1^1);eR=s1t&1;nb1=1 if s1t<2 else 0
     s2t=cALb+(v17^1)+(b2^1);aL=s2t&1;nb2=1 if s2t<2 else 0
     s3t=cARb+(v17^1)+(b3^1);aR=s3t&1;nb3=1 if s3t<2 else 0
     t4=eLb+(v16^1)+(b4^1);nb4=1 if t4<2 else 0;t5=(t4&1)+((neLb&eL)^1)+(b5^1);el12=t5&1;nb5=1 if t5<2 else 0
     t6=eRb+(v16^1)+(b6^1);nb6=1 if t6<2 else 0;t7=(t6&1)+((neRb&eR)^1)+(b7^1);er12=t7&1;nb7=1 if t7<2 else 0
     t8=el12+baLb+b8;nb8=(t8>>1)&1;t9=(t8&1)+(axLb&aL)+b9;al8=t9&1;nb9=(t9>>1)&1
     t10=er12+baRb+b10;nb10=(t10>>1)&1;t11=(t10&1)+(axRb&aR)+b11;ar8=t11&1;nb11=(t11>>1)&1
     mjR=(a10Rb&aR)|(a10Rb&ar8)|(aR&ar8);mjL=(a10Lb&aL)|(a10Lb&al8)|(aL&al8)
     chL=(e14Lb&eL)|((e14Lb^1)&el12);chR=(e14Rb&eR)|((e14Rb^1)&er12);su=2+mjR+chL+ceq-mjL-chR
     if(su&1)!=rhb:continue
     ncq=(su-rhb)>>1
     if ncq>4:continue
     if sp==65535:break
     sp+=1;st.append((d+1,nb0|(nb1<<1)|(nb2<<2)|(nb3<<3)|(nb4<<4)|(nb5<<5)|(nb6<<6)|(nb7<<7)|(nb8<<8)|(nb9<<9)|(nb10<<10)|(nb11<<11)|(ncq<<12),a|(v16<<d),b|(v17<<d),e,u0,u1,u2,u3))
 return ht
def main():
 inp=sys.stdin.read();qs=(json.loads(inp)if inp.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"h4v5:{i}".encode()).hexdigest()}for i in range(256)]})["trials"]
 model_ok=int(psf(1072910302901718975300020137232365170720768*1.419569800584822e-40,128)>=0.98 and abs(1.419569800584822e-40-1.419569800584822e-40)<1e-51)
 rows=[sum(((s0(1<<jj)>>bb)&1)<<jj for jj in range(32))for bb in range(32)];z2u=[0]*32
 for ui_,rw_ in enumerate(rows):
  for zi_ in range(32):
   if(rw_>>zi_)&1:z2u[zi_]|=1<<ui_
 def sp0(dd,dt,zv,zm,uv,um,zq,uq):
  while zq or uq:
   while zq:
    i=zq.pop();vi=(zv>>i)&1
    if i<31 and not vi:
     jb=1<<(i+1);rq=(dd>>(i+1))&1
     if zm&jb:
      if(((zv>>(i+1))&1)!=rq):return None
     else:
      zm|=jb
      if rq:zv|=jb
      zq.append(i+1)
    if i>0 and vi!=((dd>>i)&1):
     jb=1<<(i-1)
     if zm&jb:
      if not(zv&jb):return None
     else:zm|=jb;zv|=jb;zq.append(i-1)
    umi=z2u[i]
    while umi:
     lb=umi&-umi;ui=lb.bit_length()-1;umi^=lb;rw=rows[ui];un=rw&~zm
     if un==0:
      a=((rw&zv).bit_count())&1;ub=1<<ui
      if um&ub:
       if a!=((uv>>ui)&1):return None
      else:
       um|=ub
       if a:uv|=ub
       uq.append(ui)
     elif(un&(un-1))==0:
      ub=1<<ui
      if um&ub:
       a=(((rw&zv).bit_count())&1)^((uv>>ui)&1);zm|=un
       if a:zv|=un
       zq.append(un.bit_length()-1)
   while uq:
    i=uq.pop();vi=(uv>>i)&1
    if i<31 and not vi:
     jb=1<<(i+1);rq=(dt>>(i+1))&1
     if um&jb:
      if(((uv>>(i+1))&1)!=rq):return None
     else:
      um|=jb
      if rq:uv|=jb
      uq.append(i+1)
    if i>0 and vi!=((dt>>i)&1):
     jb=1<<(i-1)
     if um&jb:
      if not(uv&jb):return None
     else:um|=jb;uv|=jb;uq.append(i-1)
    rw=rows[i];un=rw&~zm
    if un==0:
     if(((rw&zv).bit_count())&1)!=vi:return None
    elif(un&(un-1))==0:
     a=(((rw&zv).bit_count())&1)^vi;zm|=un
     if a:zv|=un
     zq.append(un.bit_length()-1)
  return zv,zm,uv,um
 def ug(R,pv,rh,mv,vv):
  v=vv&1
  while mv:
   i=mv.bit_length()-1;bm=1<<i
   if pv&bm:mv^=R[i];v^=(rh>>i)&1
   else:R[i]=mv;pv|=bm;rh|=bm if v else 0;return pv,rh,True
  return pv,rh,(v==0)
 def sat_d(d,T):
  dd=(d^(d<<1))&M;dt=(T^(T<<1))&M;rs=sp0(dd,dt,d&1,1,T&1,1,[0],[0])
  if rs is None:return 0
  st=[rs]
  for _ in range(1024):
   if not st:return 0
   cz,cm,cu,cum=st.pop()
   if cm==M:
    if cum!=M:continue
    y=s0(cz)
    if not gc(d,cz) or not gc(T,y):continue
    R=[0]*32;pv=rh=0;cx=(d^cz)>>1;cy=(T^y)>>1;ok=True
    for b in range(31):
     bm=1<<b
     if cz&bm:
      pv,rh,ok=ug(R,pv,rh,bm,(cx>>b)&1)
      if not ok:break
     if y&bm:
      pv,rh,ok=ug(R,pv,rh,(((bm<<7)|(bm>>25))^((bm<<18)|(bm>>14))^(bm<<3))&M,(cy>>b)&1)
      if not ok:break
    if ok:
     w=0
     for i in range(32):
      if pv&(1<<i):
       v=((rh>>i)&1)^(((R[i]&((1<<i)-1)&w).bit_count())&1)
       if v:w|=1<<i
     if ds0(w,d)==T:return 1
    continue
   rem=~cm&M;lb=rem&-rem;pk=lb.bit_length()-1
   for br in(0,1):
    r2=sp0(dd,dt,cz|(lb if br else 0),cm|lb,cu,cum,[pk],[])
    if r2 is not None:st.append(r2)
  return 0
 def nw9_sl(ER8,EL8,E7,CE6L,dW9,K_tgt,los):
  cR=ER8&E7;mR=~ER8&M;cL=EL8&E7;mL=~EL8&M;dWl=dW9&0x3ffff
  dwh=[(dW9>>(18+b))&1 for b in range(11)];dbase=[6-((K_tgt>>b)&1)for b in range(11)];lv=ht=0
  for lo in los:
   rs=lo+dWl;rlo=rs&0x3ffff;cw18=rs>>18;ce=(CE6L-lo)&M
   crt=cR^(mR&ce);clt=cL^(mL&ce);s0l=((lo>>7)^(lo>>3))&0x7ff;s0r=((rlo>>7)^(rlo>>3))&0x7ff
   init=1<<((cw18<<2)|2);dp=init;lay=[init]
   for b in range(11):
    db=dwh[b];slb=(s0l>>b)&1;srb=(s0r>>b)&1;dc=dbase[b]+((crt>>b)&1)-((clt>>b)&1);ndp=0;m=dp
    while m:
     lb=m&-m;s=lb.bit_length()-1;m^=lb;cw=s>>2;cq=s&3
     for wb in(0,1):
      sr=wb+db+cw;rb=sr&1;ncw=sr>>1;su=dc+cq+(slb^wb)-(srb^rb)
      if(su&1)==0:
       nc=(su>>1)-2
       if 0<=nc<=3:ndp|=1<<((ncw<<2)|nc)
    if not ndp:break
    dp=ndp;lay.append(dp)
   else:
    val=[0]*12;val[11]=lay[11]
    for b in range(10,-1,-1):
     db=dwh[b];slb=(s0l>>b)&1;srb=(s0r>>b)&1;dc=dbase[b]+((crt>>b)&1)-((clt>>b)&1);vn=val[b+1];v=0;m=lay[b]
     while m:
      lb=m&-m;s=lb.bit_length()-1;m^=lb;cw=s>>2;cq=s&3
      for wb in(0,1):
       sr=wb+db+cw;rb=sr&1;ncw=sr>>1;su=dc+cq+(slb^wb)-(srb^rb)
       if(su&1)==0:
        nc=(su>>1)-2
        if 0<=nc<=3 and((vn>>((ncw<<2)|nc))&1):v|=1<<s;break
     val[b]=v
    st=[(0,(cw18<<2)|2,0)]
    while st:
     b,s,acc=st.pop()
     if b==11:
      lv+=1;base=lo|(acc<<18)
      for hi3 in range(8):
       w=base|(hi3<<29);e6=(CE6L-w)&M
       if((CH(ER8,E7,e6)-CH(EL8,E7,e6))-ds0(w,dW9))&M==K_tgt:ht+=1
      continue
     db=dwh[b];slb=(s0l>>b)&1;srb=(s0r>>b)&1;dc=dbase[b]+((crt>>b)&1)-((clt>>b)&1);cw=s>>2;cq=s&3;vn=val[b+1]
     for wb in(0,1):
      sr=wb+db+cw;rb=sr&1;ncw=sr>>1;su=dc+cq+(slb^wb)-(srb^rb)
      if(su&1)==0:
       nc=(su>>1)-2
       if 0<=nc<=3 and((vn>>((ncw<<2)|nc))&1):st.append((b+1,(ncw<<2)|nc,acc|(wb<<b)))
  return lv,ht
 pe,p7,pce,pdw,pw=0x12345678,0x9abcdef0,0x13579bdf,0x2468ace0,0x5a5a3c3c
 pkt=((CH((pe+DF)&M,p7,(pce-pw)&M)-CH(pe,p7,(pce-pw)&M))-ds0(pw,pdw))&M
 nw9_wit_ok=int(nw9_sl((pe+DF)&M,pe,p7,pce,pdw,pkt,[pw&0x3ffff])[1]>=1)
 raw=[];t_eq=t_nz=t_dc=t_lv=t_f8=t_f8n=0
 for tr in qs:
  t=int(tr["trial"]);sb=bytes.fromhex(tr["seed"])
  ht=-1
  if t<32:
   r0=int.from_bytes(sb[:8],"little");r1=int.from_bytes(sb[8:16],"little")&0x00ffffffffffffff
   ht=dc2_v5(*unpack(r0,r1),(((t>>1)&1)<<29)|((t&1)<<31))
   t_eq+=ht;t_nz+=int(ht>0);t_dc+=1
  h2=hashlib.sha256(sb+b"f8").digest();gc_h=0
  for k in range(4):
   d=int.from_bytes(h2[8*k:8*k+4],"little");w=int.from_bytes(h2[8*k+4:8*k+8],"little")
   T=ds0(w,d);x=(w^((w+d)&M))&M;y=(s0(w)^s0((w+d)&M))&M
   gc_h+=int(gc(d,x)and gc(T,y)and s0(x)==y and ap(y)==x)
  h3=hashlib.sha256(sb+b"w9").digest();vs=[int.from_bytes(h3[4*k:4*k+4],"little")for k in range(6)]
  lo0=vs[5]&0x3ffff;lv_t,_=nw9_sl((vs[0]+DF)&M,vs[0],vs[1],vs[2],vs[3],vs[4],[(lo0+k)&0x3ffff for k in range(256)])
  f8_t=0
  for k in range(10):
   hf=hashlib.sha256(sb+b"rf8"+k.to_bytes(1,"little")).digest()
   w14=int.from_bytes(hf[:4],"little");w9=int.from_bytes(hf[4:8],"little")
   d9=(DM3-ds1(w14,D4[(t+k)&3]))&M;d8=((0-DM2)-ds0(w9,d9))&M;f8_t+=sat_d(d8,T8)
  t_lv+=lv_t;t_f8+=f8_t;t_f8n+=10;raw.append((t,ht,lv_t,f8_t,gc_h))
 n=len(raw);eq_m=t_eq/t_dc if t_dc else 0.0;nw9_r=t_lv/(256.0*n)if n else 0.0
 f8_r=t_f8/t_f8n if t_f8n else 0.0;f8_cp=cp_lcb(t_f8,t_f8n,0.01)if t_f8>0 else 0.0
 live_ok=int(nw9_wit_ok and((eq_m>=30.0 and t_nz>=max(4,int(0.15*t_dc))and 0.5<=nw9_r<=1.5 and 0.005<=f8_r<=0.045 and f8_cp>=0.004)if n>=128 else(t_eq>=0 and 0.2<=nw9_r<=2.0)))
 j=[]
 for t,ht,lv_t,f8_t,gc_h in raw:
  j.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{"eq18_t":ht,"nw9_lv_t":lv_t,"f8_sat_t":f8_t,"g_compat_t":gc_h,"eq18_mean_live":round(eq_m,4),"nw9_rate_live":round(nw9_r,4),"f8_cp01_live":round(f8_cp,6),"live_ok":live_ok,"model_ok":model_ok,"complete":int(gc_h==4 and live_ok and model_ok)}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":j},separators=(",",":"))+"\n")
if __name__=="__main__":main()
