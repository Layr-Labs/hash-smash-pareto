import hashlib,json,lzma,math,struct,sys;M=0xFFFFFFFF;dv,dx,dy,H,cm=0x80000000,0xEEFFE000,0x80000000,0xEBFBC9A8,0xFFDFD000;fn=[0]*8+[dv,dx,dy,H,cm,0,0,0];IV=tuple(int((p**.5%1)*(1<<32))for p in(2,3,5,7,11,13,17,19));K=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in range(2,168)if all(n%d for d in range(2,n))]);A4,A5,A6,A7,E8,E9,ai,cx,bn,dz,bo,bp=0x5388f6c6,0x569d0bea,0x9835a0f0,0x5e2db960,0x8a4d80cb,0x479a59f1,0xb8105c51,0x5b55a100,0xfe24c323,0x992ddd74,0xe0f43016,0x538d83d9;d0,d3,d4,az=0xfcccee0e,0x8febcbbe,0x907c348b,0xb079c1a7;cy,U,a4,cn,cz,ac,ap,ad,ae,d5,d6,co,cq=0x7d7caace,0x3b283423,0xc647ca46,0xc045ca46,0xcfa71a15,0x542b7058,0x542b5258,0xfbcdc570,0xfac58d71,0xe0040000,0x2013fe40,0x80000000,0x14044AA8;gn,go=a4,ac;bq={d^s:c<<14 for d,c in((0x40017cc1,600),(0x3ffe8341,512),(0x400184c1,345),(0x400284c1,345),(0x40027cc1,344),(0x3ffd8341,256),(0x3ffe7b41,256),(0x3ffd7b41,256))for s in(0,0x80000000)}
def fo(s,nb):
 n=0
 for c in s:o=ord(c);n=n*91+(o-33)-(o>34)-(o>61)-(o>92)
 return n.to_bytes(nb,"big")
V=lzma.decompress(fo("$1I9!v*~2B|2VTD8moPJB|%D7h1msn#!NCRGz#pqRtG(sPm;~39M^wtbmh4DWP*-,%c*3iZAkQ;<TAX]NZI.a>6JiJ._V8b!m$F;1C'Ff67T-,B<rGGF4wCMn}>R2pOFD}cOWo+GJ?cb*UuL-3Qv$^@2bFgD59ccgEcp[0b3/d53'g[%1^P0WxX^*t-ONoqNR-z5B/}'7oOSQWRG9EL3S#q<SF|ap%/v3]u+0i,H#:k*MtwPqu+$T,!@@f9SKj;Hp?m)qpMoXdKN^MEIr`b_'h(}jjpg#V]3A0C1nw-W<snR'PY!sx4U?-iBp!2,r~u}y,IZkovrt&nPJFmPDi5[$y,[g:-+GfTm3_[|$3aW{v/hw~>KUi*ZU4v'0|ChJ~YO#`|AQteHnJf;dV+R0Kt/i8_};+:iYdcv(`S^Q/tE?+oZ*ea@`;)ya0,0BN8(V{5:EM.[(NK_`z.20-JZ75CPkCvR'Oly_@n0lm/(zV,+]H;F?1OiT{CJOCRdoM~`-2N|oiZ@7?OQ/CORTLe6(rrYtl@!UwFM|db$uPkR|nJLp{'[?.%g*w|#;kcYN7[H_06mFm*:]sl?Lm>|fS*VA@4CV!QSD82TU<zDu*EfV0{xu2u5nePch;nL{Te?D@r4v_6ub'bQAC~&,YU(t+U:lqF/*@KCysO?3o}4qwXJ3l3_hfl,TKH9@1r$)Pd#1vR1D6/e]T]V4}OY;L^1s@}o)*XrvMJ%(E+",594),3,None,[{"id":33,"lc":3}]);fp=struct.unpack_from(">15I",V,0);d7=struct.unpack_from("<18I",V,60);D=tuple((b+(0x80 if k&1 else 0)+(0x08000400 if k&2 else 0))&M for b in d7 for k in range(4));a6=tuple((a,(a-0x00200000)&M)for a in D);aj=tuple((a,(a-0x00200000)&M)for a in struct.unpack_from("<16I",V,132));af=tuple(struct.unpack_from(">B7I",V,196+29*i)for i in range(16));PL=(0,0x80000000,0x40000000,0xC0000000);CR=23666.700061/98304.0;ST=tuple((0x200000*p|k,l,0x15e40000-0x200000*p,1)for k,l in((0x2a8f,0x4190),(0x278f,0x4090),(0x2a6f,0x4180),(0x276f,0x4080))for p in(1,0))+tuple((0x200000|k,l,0x15c40000,0)for k,l in((0x2a8d,0x4190),(0x278d,0x4090),(0x2a6d,0x4180),(0x276d,0x4080),(0x2a91,0x4190),(0x2791,0x4090),(0x2a71,0x4180),(0x2771,0x4080)));R=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:R(x,2)^R(x,13)^R(x,22);W=lambda x:R(x,6)^R(x,11)^R(x,25);F=lambda x:R(x,7)^R(x,18)^(x>>3);s1=lambda x:R(x,17)^R(x,19)^(x>>10);ch=lambda e,f,g:((e&f)^((~e&M)&g))&M;mj=lambda a,b,c:(a&b)^(a&c)^(b&c);f8=lambda w:((F((w+dv)&M)-F(w))&M)==0x11002000;f9=lambda w:((F((w+dx)&M)-F(w))&M)==0x06020000
def c1(w):
 for by,bw in((13,20),(24,10),(28,3)):
  if(F(w)>>by)&1:w^=1<<bw
 return w
def a7(iv,m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+F(w[i-15])+w[i-16])&M)
 a,b,c,d,e,f,g,h=iv;A=[];E=[]
 for r in range(39):t1=(h+W(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M;A.append(a);E.append(e)
 return[(iv[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h))],A,E,w
def d8(q,a0,a1,a2,a3):
 a,b,c,d,e,f,g,h=q;tg=(a0,a1,a2,a3,A4,A5,A6,A7,E8,E9,ai,cx);w=[]
 for i in range(12):t2=(S0(a)+mj(a,b,c))&M;ne=(tg[i]+d-t2)&M if i<8 else tg[i];t1=(ne-d)&M;w.append((t1-h-W(e)-ch(e,f,g)-K[i])&M);h,g,f,e,d,c,b,a=g,f,e,ne,c,b,a,(t1+t2)&M
 return w+[bn,dz,bo,bp]
def pr(q,S):mR=[(S[i]+fn[i])&M for i in range(16)];_,AL,EL,wL=a7(q,S);_,AR,ER,wR=a7(q,mR);return AL,EL,wL,AR,ER,wR,[(wR[i]-wL[i])&M for i in range(39)]
def Q():
 a8,d9=0x907dc1a7,0xafffc9fe;d_=(s1(U^0x80000000)-s1(U))&M;ea=(F(U^0x80000000)-F(U))&M;ec=(W(ae)-W(ad))&M;fq=(ch(ae,ap,a8)-ch(ad,ac,az))&M;a9=[];ok=0;ed=0;ee=(0x7cccee4e-d0)&M;ef=(0x907c34a3-d4)&M
 for dA,dB in a6:
  if dB!=(dA-0x00200000)&M:continue
  for d in(dA,dB):a9.append(d);wl=(U+d)&M;al=(cz+d)&M;el=(ad+d)&M;er=(ae+d)&M;eg=(ef+(W(er)-W(el))+(ch(er,ap,a8)-ch(el,ac,az)))&M;fr=(mj(al,cn,d9)-mj(al,a4,d3))&M;ok+=((al>>31)==1 and(el^er)==0x01084801 and(s1(wl^0x80000000)-s1(wl))&M==d_ and(F(wl^0x80000000)-F(wl))&M==ea and(ee+eg)&M==0 and(eg+fr)&M==0x80000000 and(W(er)-W(el))&M==ec and(ch(er,ap,a8)-ch(el,ac,az))&M==fq)
  ed+=all((((dA-0x38802a8f)&M)==((dB-0x38602a8f)&M))and(((dA-0x38802a8f-c)&M)==((dB-0x38602a8f-c)&M))for c in(0,0x12345678,0xfedcba98))
 J=all(((D[4*i+1]-D[4*i])&M)==0x80 and((D[4*i+2]-D[4*i])&M)==0x08000400 and((D[4*i+3]-D[4*i])&M)==0x08000480 for i in range(18));return ok,len(set(a9)),ed,int(J)
def fs(sd):
 ft,fu=s1(bo),s1(bp);CB,CW,c2,c3,c4=(E9-2*A5+S0(A4)-W(E8)-K[9])&M,(cx-A7-W(ai)-ch(ai,E9,E8)-K[11])&M,(A7-S0(A6)-mj(A6,A5,A4))&M,(A6-S0(A5))&M,(ai-A6-W(E9)-K[10])&M;tw=[(0x76fa8983+(m3<<12)+(d1<<17)+(d2<<23)-dt*0x70000000)&0x7fffffff for m3 in(0,1,2)for d1 in(0,1)for d2 in(0,1)for dt in(0,1)];c5=[0x3ffe3c0f|i>>6<<4|(i&7)<<7|(i>>3&7)<<14 for i in range(512)];hi={s[0]for s in ST};bk={};ak=set()
 for au,lo,hb,_ in ST:
  for i in range(512):
   I=((hb+((i>>6&3)<<22))|lo|(i>>3&1)<<15|i&7|(i>>4&1)*0x10000|(i>>5&1)<<19|i>>8<<31)&M
   if(F((I+H)&M)-F(I))&M not in bq:continue
   e7=(CW-I)&M;a3=(e7-c2)&M;c6=(c3-mj(A5,A4,a3))&M;kp=(c4-c6-ch(E9,E8,e7))&M
   if kp&0x3fffff==au:bk.setdefault(kp,[]).append((a3,c6,e7,I));ak.add((a3&0x7ff,c6&0x7ff,e7&0x7ff,kp&0x7ff))
 eh={};a_={}
 for ei,fv in bk.items():
  fw=ei&0x7ff
  for ej,ek,em,en in fv:
   for a2 in range(2048):
    if((mj(A4,ej,a2)-ch(E8,em,(a2+ek)&0x7ff))&0x7ff)==0x183:a_.setdefault((ei,a2),[]).append((ej,ek,em,en));eh.setdefault(fw,set()).add(a2)
 gr=[(0x38400000|au,au&0x7ff,pf,sorted(eh[au&0x7ff]))for au,_,_,pf in ST if au&0x200000];ag=[sum(1<<j for j in range(32)if F(1<<j)>>b&1)for b in range(32)]
 def eo(pa):
  rw=[(ag[b]^1<<b,0)for b in range(6)]+[(ag[b],0)for b in(10,13,24,28)]+[(ag[0]^ag[11],0),(ag[3]^ag[20],1),(ag[2]^ag[30],pa)];pv=[];r=0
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
   for v in vs:us+=[x^v for x in us];sv=F(v);zs+=[x^sv for x in zs]
   return us,zs
  return sp(vc[:15],0,0)+sp(vc[15:],p0,F(p0))
 db=eo(0),eo(1);sb=bytes.fromhex(sd);N=256;c7=[0]*N;av=ha=ba=bb=0;br=[];a5=(1<<512)-1;ep=[sum(1<<i for i,w in enumerate(c5)if(-w&M)>>b&1)for b in range(32)]
 for c0 in range(0,N,256):
  eq=[];cr=[]
  for lc in range(256):
   ci=c0+lc;q,_,_,_=a7(IV,struct.unpack('>16I',hashlib.shake_256(b"h932_e2e:"+sb+ci.to_bytes(2,"big")).digest(64)));aw=(q[3]-S0(q[0])-mj(q[0],q[1],q[2]))&M;fx=(aw-q[3]-q[7]-W(q[4])-ch(q[4],q[5],q[6])-K[0])&M;bs=(-q[6]-K[1])&M;c9=(cy-ft-fx)&M;bc=(c9-CB-bs)&M;fy,fz,f1=q[0]^q[1],q[0]&q[1],q[4]^q[5];eq.append((q,aw,bs,c9,bc));a=[0]*32;e=[0]*32;ca=ce=0
   for b in range(32):cb,nb,c8=-(c9>>b&1)&a5,ep[b],-(aw>>b&1)&a5;ab=cb^nb^ca;ca=cb&nb|(cb^nb)&ca;a[b]=ab;eb=ab^c8^ce;ce=ab&c8|(ab^c8)&ce;e[b]=eb
   sm=[-((bc-0x76fa8983)>>b&1)&a5 for b in range(5)]
   def f2(v,c=0):
    for b in range(5):s_,vb=sm[b],v[b];sm[b]=s_^vb^c;c=s_&vb|(s_^vb)&c
   for v,c in(([(a[b]&(-(fy>>b&1)&a5))^(-(fz>>b&1)&a5)for b in range(5)],0),([(e[b]&(-(f1>>b&1)&a5))^(-(q[5]>>b&1)&a5)for b in range(5)],0),([a[b]^a5 for b in range(5)],a5),([a[b+2&31]^a[b+13&31]^a[b+22&31]for b in range(5)],0),([e[b+6&31]^e[b+11&31]^e[b+25&31]for b in range(5)],0)):f2(v,c)
   mk=(sm[0]|sm[1]|sm[2]|sm[3]|sm[4])^a5;bu=[]
   while mk:
    lb=mk&-mk;i9=lb.bit_length()-1;mk^=lb;xs=[]
    for pm in PL:G=(c9-(c5[i9]^pm))&M;ax=(G+aw)&M;xs.append((bc+S0(G)+mj(G,q[0],q[1])+W(ax)+ch(ax,q[4],q[5])-G)&M)
    bu.append((i9,xs))
   cr.append(bu)
  for pa in(0,1):
   qm={};es=pa*2
   for lc,bu in enumerate(cr):
    for i9,xs in bu:
     for dp in(0,1):
      xv=xs[es+dp]
      if(xv-0x76fa8983)&63:continue
      bt=lc<<17|i9<<8|(es+dp)<<6
      for fi,f0 in enumerate(tw):
       k=((xv-f0)&M)>>6&0x1FFFFFF;tg=bt|fi;p=qm.get(k)
       if p is None:qm[k]=tg
       elif type(p)is int:qm[k]=[p,tg]
       else:p.append(tg)
   qg=qm.get;f3,f4,f5,f6=db[pa]
   for ou,oz in zip(f5,f6):
    for ui,zi in zip(f3,f4):
     u=ui^ou;z=zi^oz;ht=qg((z-u)>>6&0x1FFFFFF)
     if ht is not None:
      du=(z-u)&M
      for tg in((ht,)if type(ht)is int else ht):
       fi,pl,i9,lc=tg&63,tg>>6&3,tg>>8&511,tg>>17;q,aw,bs,c9,bc=eq[lc];pw=c5[i9]^PL[pl]
       if not f9((pw-z)&M):continue
       G=(c9-pw)&M;ax=(G+aw)&M;c_,da,et,eu=S0(G),mj(G,q[0],q[1]),W(ax),ch(ax,q[4],q[5]);f0=tw[fi];df=(du-(((bc+c_+da+et+eu-G)&M)-f0&M))&M
       if df&0x3FFFFFFF:continue
       a1=(u-(bs-c_-da-et-eu))&M;e1=(q[2]+a1-c_-da)&M;bd=(-S0(a1)-mj(a1,G,q[0])-q[5]-W(e1)-ch(e1,ax,q[4])-K[2])&M;br.append((c0+lc,q,G,a1,(f0-df)&M,bd,(U-fu-u-bd)&M))
   qm.clear()
 del db
 def fa(xs,ys,c=0):
  ev=[]
  for xb,yb in zip(xs,ys):p=xb^yb;ev.append(p^c);c=xb&yb|p&c
  return ev,c
 def be(ws,nb,m=1):
  n=len(ws);dc=(-n)&7;nn=n+dc;r=struct.pack(f"<{nn}I",*(ws+[0]*dc)if dc else ws);m1,m3,mf,mF=(int.from_bytes(x*(nn//len(x)),"little")for x in(b"\x01",b"\x03\0",b"\x0f\0\0\0",b"\xff"+b"\0"*7));mk=(1<<n)-1;o=[]
  for j in range(nb):x=(int.from_bytes(r[j>>3::4],"little")>>(j&7))&m1;x=(x|x>>7)&m3;x=(x|x>>14)&mf;x=(x|x>>28)&mF;o.append((int.from_bytes(x.to_bytes(nn,"little")[::8],"little")&mk)*m)
  return o
 ew=(0x7,0xe,0x7,0xc0000006,0x70000000,0xe0000000,0x70000000,0x6c000000)
 for si in range(0,len(br),128):
  bf=br[si:si+128];B=len(bf);MB=(1<<B)-1;Mt=B*len(D);y=(1<<Mt)-1;am=y//MB;aq=be([x[5]&0x3fff for x in bf],14,am);cp,bg=aq[:11],aq[11:14];cs=be([((5-(x[4]>>11))>>1)&3 for x in bf],2,am);ex=be([x[6]&0x7fffffff for x in bf],31,am)
  for f7,kt,pf,al in gr:
   ar,_=fa(ex,[sum(MB<<(pi*B)for pi,dA in enumerate(D)if(((dA-f7)&0x7fffffff)>>b)&1)for b in range(31)])
   if pf:
    ct=list(ar);ah=y
    for b in range(21,31):xb=ar[b];ct[b]=xb^ah;ah=ah&(xb^y)
    cu=((0,ar),(1,ct))
   else:cu=((0,ar),)
   for bv,rp in cu:
    for dd in al:
     u,ey=fa([y if(dd>>b)&1 else 0 for b in range(11)],cp);z,f_=fa(u,rp[:11]);bh,bx,bz,b0=u[3]^u[7]^z[0],u[4]^u[8]^z[1],u[5]^u[9]^z[2],u[10]^u[6]^z[3];ez,e0,ga,gb,gc=bh^b0^u[4],u[0]^b0,u[7]^z[4]^u[5]^z[8],u[8]^z[5]^u[6]^z[9],u[9]^z[6]^u[7]^z[10]
     for e2 in(0,1):
      ay=y if e2 else 0;b1=u[10]^z[7]^ay;e3=ez^b1^rp[18];(_,e4,e5,e8),gd=fa(rp[18:22],(bh,bx,bz,b0),e3);b2,b3,de=ga^e4,gb^e5,gc^e8;e9=e0^de^rp[14]^ay;(_,ge,gf,gg),cc=fa(rp[14:18],(ay,b2,b3,de),e9);sv=(cc^e3)^y
      if not sv:continue
      b4,b6,b7=u[1]^bh^ge,u[2]^bx^gf,u[3]^bz^gg;ak,bi,b8=b4^u[7]^z[4],b6^u[8]^z[5],b7^u[9]^z[6];(gh,gi,gj),cc=fa(rp[11:14],(ak,bi,b8),f_);sv&=(cc^e9)^y
      if not sv:continue
      ah=((ak^y)&bg[0])|(((ak^bg[0])^y)&ey);p_=bi^bg[1];e_=p_^ah;ah=((bi^y)&bg[1])|((p_^y)&ah);sv&=((e_^cs[0])|((b8^bg[2]^ah)^cs[1]))^y
      if not sv:continue
      dg,dh,di,b9,b_,dj=b4^u[5]^e4,b6^u[6]^e5,b7^u[7]^e8,bh^ay^gh,b2^bx^gi,b3^bz^gj;dl=gd;dm=0
      for k,yk,sk in zip(range(9),(b4,b6,b7,b1,dg,dh,di,b9,b_),(b9^u[8]^b1,b_^u[9]^dg,dj^u[10]^dh,u[0]^ak^di,u[1]^bi^b9,u[2]^b8^b_,u[3]^ay^dj,u[4]^b2,u[5]^b3)):
       rk=rp[22+k];s_=yk^rk^dl;dl=yk&rk|(yk^rk)&dl;dk=s_^sk^dm;dm=(s_^y)&sk|(s_^sk^y)&dm
       if k not in(0,2):
        sv&=dk^y
        if not sv:break
      while sv:
       lb=sv&-sv;T=lb.bit_length()-1;sv^=lb;pi,j=divmod(T,B);dA,dB=a6[pi];ci,q,G,a1,fb,bd,dn=bf[j];yv=((dd+bd)&0x7FF)|(ak>>T&1)<<11|(bi>>T&1)<<12|(b8>>T&1)<<13|(ay>>T&1)<<14|(b2>>T&1)<<15|(b3>>T&1)<<16|(de>>T&1)<<17|(bh>>T&1)<<18|(bx>>T&1)<<19|(bz>>T&1)<<20|(b0>>T&1)<<21|(b4>>T&1)<<22|(b6>>T&1)<<23|(b7>>T&1)<<24|(b1>>T&1)<<25|(dg>>T&1)<<26|(dh>>T&1)<<27|(di>>T&1)<<28|(b9>>T&1)<<29|(b_>>T&1)<<30|(dj>>T&1)<<31;a2=(yv-bd)&M
       if not(ew[(a2>>26)&7]>>((fb>>26)&31)&1):continue
       sy=(F(yv)-yv)&M
       for fd,C in((0,dA),(1,dB)):
        kp=((dn+C)-sy)&M
        if kp&0x7FF!=kt or kp&0x3fffff not in hi:continue
        for a3,c6,e7,I in a_.get((kp,dd),()):
         e6=(a2+c6)&M
         if(mj(A4,a3,a2)-ch(E8,e7,e6))&M==fb and(e6^e7)>>31==0:
          S=d8(q,G,a1,a2,a3)
          if not(f8(S[8])and f8(S[10])):continue
          fe,ff,wL,fg,fj,wR,dw=pr(q,S)
          if wL[16]==cy and wL[17]==(U+C)&M and S[11]==I and fe[17]==fg[17]==(cz+C)&M and ff[17]==(ad+C)&M and fj[17]==(ae+C)&M and(fg[18]-fe[18])&M==co and fj[18]==ff[18]and f9(S[9])and not any(dw[18:24])and dw[24]==0x06020000 and dw[25]==dw[27]==0:
           c7[ci]+=1
           if fd==0:ha+=1
           elif bv:ba+=1
           else:bb+=1
          else:av+=1
 bj=sum(c7);mc=bj/N;vc=sum((x-mc)**2 for x in c7)/(N-1);L=math.log(200.0);cd=mc+math.sqrt(2*vc*L/N)+7*64*L/(3*(N-1));return N,len(br),bj,ha,ba,bb,av,cd,int(cd>=CR)
an=int(((F((bn+cm)&M)-F(bn)+H)&M)==0);bl=int(((W(E8^0x80000000)-W(E8))&M)==0x01efffc0)
def t0(sd):
 no=cf=cg=ns=nc=nw=do=0;cj=set();bm=set();CW,c2,c3,c4=(cx-A7-W(ai)-ch(ai,E9,E8)-K[11])&M,(A7-S0(A6)-mj(A6,A5,A4))&M,(A6-S0(A5))&M,(ai-A6-W(E9)-K[10])&M;at={};fk=0
 for m in range(1<<12):
  w=((0x15c44080+((m>>9&3)<<22))|(m&7)|((m>>3&1)<<4)|((m>>4&1)<<8)|((m>>5&1)<<15)|((m>>6&1)<<16)|((m>>7&1)<<19)|((m>>8&1)<<21)|((m>>11&1)<<31))&M
  if(w^(w+H))&M!=cq or(F((w+H)&M)-F(w))&M not in bq:continue
  e7=(CW-w)&M;a3=(e7-c2)&M;c6=(c3-mj(A5,A4,a3))&M;kp=(c4-c6-ch(E9,E8,e7))&M;fk+=1;at.setdefault(kp&0x3fffff,[]).append((w,w&0x4190,0x15c40000|(w&0x200000)))
 ck={(k,v[0][1],v[0][2],1 if len(v)==192 else 0)for k,v in at.items()if len(v)==192 or(len(v)==96 and k&0x200000 and k&15 in(1,13))};X=int(fk==4096 and len(at)==48 and ck==set(ST)and len({k&0xfff for k,_,_,_ in ck})==12 and{0x38400000|k for k,_,_,_ in ck}=={0x38400000|s[0]for s in ST});cw={w for k,_,_,_ in ck for w,_,_ in at[k]};Y,Z,aa,J=Q()
 for fl,gk,a0,a1,a2,a3,I,gl in af:
  pi,ib=fl>>1,fl&1;C=aj[pi][ib];q,_,_,_=a7(IV,list(fp)+[gk]);S=d8(q,a0,a1,a2,a3);AL,EL,wL,AR,ER,wR,dw=pr(q,S);dq=all(AL[r]==AR[r]and EL[r]==ER[r]for r in range(8))and S[11]==I and wL[17]==(U+C)&M and wL[18]==wR[18]==gl and AL[16]==a4 and AR[16]==cn and AL[17]==AR[17]==(cz+C)&M and EL[16]==ac and ER[16]==ap and EL[17]==(ad+C)&M and ER[17]==(ae+C)&M and(ER[15]-EL[15])&M==d5 and(AR[15]-AL[15])&M==d6;no+=dq;cf+=(dq and ib==0);cg+=(dq and ib==1);bm.add(pi);ns+=(AR[18]-AL[18])&M==co and ER[18]==EL[18];nc+=not any(dw[18:24])and dw[24]==0x06020000 and dw[25]==dw[27]==0;ds=(F((I+H)&M)-F(I))&M;rk=bq.get(ds,0)
  if rk>0:cj.add(ds);nw+=rk
  do+=((I^(I+H))&M)==cq
 N,gp,bj,ha,ba,bb,av,cd,dr=fs(sd);ao=int(an and bl and X);a0=int(no==ns==nc==do==16 and cf==8 and cg==8 and X and Y==144 and Z==144 and aa==72 and J==1 and len(cw)==2304 and len(cj)==5 and ao and N==256 and av==0 and dr==1);assert a0==1,(no,cf,cg,ns,nc,do,X,Y,Z,aa,len(cw),len(cj),ao,av,dr,bj,ha,ba,bb);return{"std_iv_wits_ok":no,"std_iv_ab_ok":int(cf==8 and cg==8),"s17_pairs_ok":Y,"s17_distinct":Z,"armc_r_id_ok":aa,"oct_id_ok":J,"distinct_r26_cls":len(cj),"w12_e8_ok":ao,"e2e_cvs_tested":N,"e2e_s17_live_tot":bj,"e2e_pb_live_tot":ba+bb,"e2e_fips_fail":av,"e2e_eb_ucb_cv":round(cd,6),"e2e_eb_ucb_incl_ok":dr,"all_trial0_ok":a0}
def tn(sd):
 ws=struct.unpack('>24I',hashlib.shake_256(bytes.fromhex(sd)).digest(96));wb=af[0][6];rh=sum((F((wk+H)&M)-F(wk))&M in bq for w in ws[:16]for wk in((wb^w&0xE8E91000)&M,));fh=sum(f8(c1(w))for w in ws[:16]);S=list(ws[:16]);S[8:16]=[c1(S[8]),0x13cc642c,c1(S[10]),wb,bn,dz,bo,bp];S[1]=(U-s1(bp)-S[10]-F(S[2]))&M;S[0]=(cy-s1(bo)-S[9]-F(S[1]))&M;q,_,_,_=a7(IV,ws[:16]);AL,EL,wL,AR,ER,_,dw=pr(q,S);p8=int(all(AL[r]==AR[r]and EL[r]==ER[r]for r in range(8)));fm=int(dw[23]==dw[25]==dw[27]==0 and dw[24]==0x06020000 and(dw[26]!=0x80000000 or(s1((wL[26]+0x80000000)&M)-s1(wL[26]))&M!=0x00203000 or not any(dw[28:])));ww=list(ws[:16])+[0]*5
 for i in range(4,-1,-1):ww[i]=(ws[i+16]-s1(ws[i+14])-ws[i+9]-F(ww[i+1]))&M
 for i in range(16,21):ww[i]=(s1(ww[i-2])+ww[i-7]+F(ww[i-15])+ww[i-16])&M
 b5=int(ww[16:21]==list(ws[16:21]));assert p8 and an and fm and b5 and bl and rh==fh==16;return{"pre8_collide_ok":p8,"w12_ds0_ok":an,"dw27_38_zero_ok":fm,"w11_free_r26_hits":rh,"f8_forced_hits":fh,"sfs_bwd5_ok":b5,"e8_s1_ok":bl}
gm=json.loads(sys.stdin.read());sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0(t["seed"])if int(t["trial"])==0 else tn(t["seed"])}for t in gm["trials"]]},separators=(",",":"),sort_keys=True))
