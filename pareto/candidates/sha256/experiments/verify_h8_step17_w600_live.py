"""Live R=39 v8.7.4 Step-17/R26/w600 (H4/H8/H9): N=512 CVs T0 + 255 probes; adds_statistical_power=0."""
import hashlib as hl,json,struct,sys
M=(1<<32)-1;D8=DA=1<<31;D9,DB,DC,WM=0xeeffe000,0xebfbc9a8,0xffdfd000,0x14044aa8
D16=(0,)*8+(D8,D9,DA,DB,DC,0,0,0);PL=(0,D8,1<<30,3<<30);R=range
IV=struct.unpack(">8I",bytes.fromhex("6a09e667bb67ae853c6ef372a54ff53a510e527f9b05688c1f83d9ab5be0cd19"))
K=tuple(int(p**(1/3)%1*2**32)for p in R(2,170)if all(p%d for d in R(2,p)))[:39]
A4,A5,A6,A7,E8,E9,E10,E11,W2,W3,W4,W5,G6,G7,A17,EL7,ER7=struct.unpack(">17I",bytes.fromhex("5388f6c6569d0bea9835a0f05e2db9608a4d80cb479a59f1b8105c515b55a100fe24c323992ddd74e0f43016538d83d97d7caace3b283423cfa71a15fbcdc570fac58d71"))
R26={d^s:(c,cl)for d,c,cl in((0x40017cc1,600,0),(0x3ffe8341,512,1),(0x400184c1,345,2),(0x400284c1,345,2),(0x40027cc1,344,2),(0x3ffd8341,256,3),(0x3ffe7b41,256,3),(0x3ffd7b41,256,3),(0x3ffd8441,341,4),(0x3ffe8441,341,4),(0x3ffd7c41,340,4),(0x3ffe7c41,340,4),(0x40017bc1,272,5),(0x400183c1,272,5),(0x40027bc1,272,5),(0x400283c1,272,5))for s in(0,D8)}
OB=tuple(0xf77ff000+x for x in(0xbee,0xbf2,0xbfe,0xc02,0xc0e,0x1bf6,0x1bfa,0x1c06,0x1c0a,0x800bf0,0x800bf4,0x800c00,0x800c04,0x801bec,0x801bf8,0x801bfc,0x801c08,0x801c0c))
PR=tuple((a,(a-0x200000)&M)for b in OB for k in R(4)for a in((b+(k&1)*128+(k>>1)*0x8000400)&M,))
A8=(7,14,7,0xc0000006,0x70000000,0xe0000000,0x70000000,0x6c000000)
rr=lambda x,n:(x>>n|x<<32-n)&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^x>>3;s1=lambda x:rr(x,17)^rr(x,19)^x>>10
ch=lambda e,f,g:(e&f^~e&g)&M;mj=lambda a,b,c:a&b^a&c^b&c
f8=lambda w:(s0((w+D8)&M)-s0(w))&M==0x11002000;f9=lambda w:(s0((w+D9)&M)-s0(w))&M==0x6020000
dB=lambda w:(s0((w+DB)&M)-s0(w))&M
def c39(iv,m):
 w=list(m)
 for i in R(16,39):w+=[(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M]
 a,b,c,d,e,f,g,h=iv;A,E=[],[]
 for r in R(39):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M;A+=a,;E+=e,
 return[(iv[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h))],A,E,w
def fa(X,Y,c=0):
 o=[]
 for x,y in zip(X,Y):p=x^y;o+=p^c,;c=x&y|p&c
 return o,c
def tp(vs,w):return[int("".join(c),2)for c in zip(*(f"{x:0{w}b}"for x in vs[::-1]))][::-1]
def o18(d):
 wl=(G7+d)&M;wr=wl^D8;el=(EL7+d)&M;er=(ER7+d)&M;al=(A17+d)&M
 return int((s1(wr)-s1(wl))&M==0x203000 and(s0(wr)-s0(wl))&M==0x11002000 and el^er==0x1084801 and al>>31 and(24+S1(er)-S1(el)+ch(er,0x542b5258,0x907dc1a7)-ch(el,0x542b7058,0xb079c1a7))&M==0x7fffffc0 and(mj(al,0xc045ca46,0xafffc9fe)-mj(al,0xc647ca46,0x8febcbbe))&M==64)
def bm1(cv,a0,a1,a2,a3):
 a,b,c,d,e,f,g,h=cv;tg=a0,a1,a2,a3,A4,A5,A6,A7,E8,E9,E10,E11;w=[]
 for i in R(12):t2=(S0(a)+mj(a,b,c))&M;ne=(tg[i]+d-t2)&M if i<8 else tg[i];t1=(ne-d)&M;w+=[(t1-h-S1(e)-ch(e,f,g)-K[i])&M];h,g,f,e,d,c,b,a=g,f,e,ne,c,b,a,(t1+t2)&M
 return w+[W2,W3,W4,W5]
def t0(sd):
 s4,s5=s1(W4),s1(W5);CB=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M;CW=(E11-A7-S1(E10)-ch(E10,E9,E8)-K[11])&M
 E7B=(A7-S0(A6)-mj(A6,A5,A4))&M;CE6=(A6-S0(A5))&M;CKP=(E10-A6-S1(E9)-K[10])&M
 tw=[(1996130691+(m<<12)+(d1<<17)+(d2<<23)-dt*0x70000000)&0x7fffffff for m in(0,1,2)for d1 in(0,1)for d2 in(0,1)for dt in(0,1)]
 pw=[1073626127|i>>6<<4|(i&7)<<7|(i>>3&7)<<14 for i in R(512)];bk,u11,hi={},set(),set()
 for b0 in(0,1):
  for m in R(4096):
   b8=m>>4&1
   if b0 and b8:continue
   w=(365183104+((m>>9&3)<<22)|m&7|(m>>3&1)<<4|b8<<8|b0<<10|(m>>5&1)<<15|(m>>6&1)<<16|(m>>7&1)<<19|(m>>8&1)<<21|(m>>11&1)<<31)&M
   if(w^(w+DB))&M!=WM or dB(w)not in R26:continue
   e7=(CW-w)&M;a3=(e7-E7B)&M;c6=(CE6-mj(A5,A4,a3))&M;kp=(CKP-c6-ch(E9,E8,e7))&M;k2=kp&0x3fffff
   hi.add(k2);bk.setdefault(kp,[]).append((a3,c6,e7,w));u11.add((a3&2047,c6&2047,e7&2047,k2&2047))
 def adp(a3,c6,e7):
  dp={(0,0)}
  for b in R(11):
   b4,b3,b6,b8,b7,bf=A4>>b&1,a3>>b&1,c6>>b&1,E8>>b&1,e7>>b&1,0x983>>b&1;nd=set()
   for a2,st in dp:
    ce,br=st>>1,st&1
    for v in(0,1):
     q=v+b6+ce;d=(b4|b3 if v else b4&b3)-(b7 if b8 else q&1)-br
     if d&1==bf:nd.add((a2|v<<b,q>>1<<1|(d<0)))
   dp=nd
  return dp
 k2s={(k,a)for a3,c6,e7,k in u11 for a,_ in adp(a3,c6,e7)if a&207==73};ba={};km={}
 for kp,vs in bk.items():
  for a3,c6,e7,w11 in vs:
   for a2,_ in adp(a3,c6,e7):
    if a2&207==73:ba.setdefault((kp,a2),[]).append((a3,c6,e7,w11))
 for k,a in sorted(k2s):km.setdefault(k,[]).append(a)
 gr=[(943718400|k,k&2047,km[k&2047])for k in sorted(hi)if k&0x3ff000==0x202000 and k&15==15 and k&2047 in km]
 bw=[sum(1<<j for j in R(32)if s0(1<<j)>>b&1)for b in R(32)]
 def mdb(pa):
  rw=[(bw[b]^1<<b,0)for b in R(6)]+[(bw[b],0)for b in(10,13,24,28)]+[(bw[0]^bw[11],0),(bw[3]^bw[20],1),(bw[2]^bw[30],pa)]
  pv,r=[],0
  for cl in R(32):
   f=next((i for i in R(r,len(rw))if rw[i][0]>>cl&1),None)
   if f is None:continue
   rw[r],rw[f]=rw[f],rw[r];pm,pc=rw[r]
   for i in R(len(rw)):
    if i!=r and rw[i][0]>>cl&1:rw[i]=rw[i][0]^pm,rw[i][1]^pc
   pv+=cl,;r+=1
  p0=sum(1<<cl for(_,c),cl in zip(rw,pv)if c);vc=[1<<fc|sum(1<<cl for(m,_),cl in zip(rw,pv)if m>>fc&1)for fc in R(32)if fc not in pv]
  def sp(vs,u0,z0):
   us,zs=[u0],[z0]
   for v in vs:us+=[x^v for x in us];sv=s0(v);zs+=[x^sv for x in zs]
   return us,zs
  return sp(vc[:15],0,0)+sp(vc[15:],p0,s0(p0))
 db=mdb(0),mdb(1);npw=[sum(1<<i for i,w in enumerate(pw)if(-w&M)>>b&1)for b in R(32)]
 a5=(1<<512)-1;sb=bytes.fromhex(sd);N=512;ncl=f10=s17=pb=fb=rm=w6=0;cs=[0]*6
 for c0 in R(0,N,256):
  clw,cvs,sxs=[],[],[]
  for lc in R(256):
   cv,_,_,_=c39(IV,struct.unpack(">16I",hl.shake_256(b"r39_v874_h8:"+sb+(c0+lc).to_bytes(2,"big")).digest(64)))
   e0=(cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))&M;w0=(e0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K[0])&M
   h0=(-cv[6]-K[1])&M;c9=(G6-s4-w0)&M;x0=(c9-CB-h0)&M;q1,q2,q4=cv[0]^cv[1],cv[0]&cv[1],cv[4]^cv[5]
   cvs+=(cv,e0,h0,c9,x0),;a,e,ca,ce=[0]*32,[0]*32,0,0
   for b in R(32):cb,nb,eb=-(c9>>b&1)&a5,npw[b],-(e0>>b&1)&a5;ab=cb^nb^ca;ca=cb&nb|(cb^nb)&ca;a[b]=ab;e[b]=ab^eb^ce;ce=ab&eb|(ab^eb)&ce
   sm=[-((x0-1996130691)>>b&1)&a5 for b in R(5)]
   for v,c in(([(a[b]&-(q1>>b&1)&a5)^-(q2>>b&1)&a5 for b in R(5)],0),([(e[b]&-(q4>>b&1)&a5)^-(cv[5]>>b&1)&a5 for b in R(5)],0),([a[b]^a5 for b in R(5)],a5),([a[b+2&31]^a[b+13&31]^a[b+22&31]for b in R(5)],0),([e[b+6&31]^e[b+11&31]^e[b+25&31]for b in R(5)],0)):
    for b in R(5):s_,vb=sm[b],v[b];sm[b]=s_^vb^c;c=s_&vb|(s_^vb)&c
   mk=(sm[0]|sm[1]|sm[2]|sm[3]|sm[4])^a5;row=[]
   while mk:
    lb=mk&-mk;i9=lb.bit_length()-1;mk^=lb;xs=[]
    for pm in PL:a0=(c9-(pw[i9]^pm))&M;es=(a0+e0)&M;xs+=[(x0+S0(a0)+mj(a0,cv[0],cv[1])+S1(es)+ch(es,cv[4],cv[5])-a0)&M]
    row+=(i9,xs),
   sxs+=row,
  for pa in(0,1):
   qm,p0={},pa*2
   for lc,row in enumerate(sxs):
    for i9,xs in row:
     for dp in(0,1):
      xv=xs[p0+dp]
      if(xv-1996130691)&63:continue
      bt=lc<<17|i9<<8|(p0+dp)<<6
      for fi,f0 in enumerate(tw):
       k=((xv-f0)&M)>>6&0x1ffffff;tg=bt|fi;p=qm.get(k);qm[k]=tg if p is None else([p,tg]if type(p)is int else p+[tg])
   qg=qm.get;ui,zi,ou,oz=db[pa]
   for ov,ovz in zip(ou,oz):
    for uv,uz in zip(ui,zi):
     u,z=uv^ov,uz^ovz;ht=qg((z-u)>>6&0x1ffffff)
     if ht is not None:
      du=(z-u)&M
      for tg in((ht,)if type(ht)is int else ht):
       fi,pl,i9,lc=tg&63,tg>>6&3,tg>>8&511,tg>>17;cv,e0,h0,c9,x0=cvs[lc];p9=pw[i9]^PL[pl]
       if not f9((p9-z)&M):continue
       a0=(c9-p9)&M;es=(a0+e0)&M;sa,ma,se,he=S0(a0),mj(a0,cv[0],cv[1]),S1(es),ch(es,cv[4],cv[5])
       f0=tw[fi];df=(du-((x0+sa+ma+se+he-a0)&M)+f0)&M
       if df&0x3fffffff:continue
       a1=(u-(h0-sa-ma-se-he))&M;e1=(cv[2]+a1-sa-ma)&M;cw=(-S0(a1)-mj(a1,a0,cv[0])-cv[5]-S1(e1)-ch(e1,es,cv[4])-K[2])&M
       clw+=(cv,a0,a1,(f0-df)&M,cw,(G7-s5-u-cw)&M),
   qm.clear()
  ncl+=len(clw)
  for si in R(0,len(clw),128):
   sub=clw[si:si+128];B=len(sub);O=(1<<B*72)-1;rp_=O//((1<<B)-1)
   ca_=[x*rp_ for x in tp([x[4]&0x3fff for x in sub],14)];cp,cp3=ca_[:11],ca_[11:14]
   t14=[x*rp_ for x in tp([5-(x[3]>>11)>>1&3 for x in sub],2)];cn=[x[5]for x in sub]
   for kp0,kt,al in gr:
    rh=tp([(c+da-kp0)&0x7fffffff for da,_ in PR for c in cn],31);rb=list(rh);br=O
    for b in R(21,31):xb=rh[b];rb[b]=xb^br;br&=xb^O
    for rp in(rh,rb):
     for a2l in al:
      u,c1=fa([O if a2l>>b&1 else 0 for b in R(11)],cp);z,c11=fa(u,rp[:11])
      g,h,i,j=u[3]^u[7]^z[0],u[4]^u[8]^z[1],u[5]^u[9]^z[2],u[10]^u[6]^z[3]
      P,Q,T5,T6,T7=g^j^u[4],u[0]^j,u[7]^z[4]^u[5]^z[8],u[8]^z[5]^u[6]^z[9],u[9]^z[6]^u[7]^z[10]
      for fb4 in(0,1):
       v4=O if fb4 else 0;q5=u[10]^z[7]^v4;c8=P^q5^rp[18];(_,z9,za,zb),c2=fa(rp[18:22],(g,h,i,j),c8)
       v5,v6,v7=T5^z9,T6^za,T7^zb;c4=Q^v7^rp[14]^v4;(_,z5,z6,z7),cc=fa(rp[14:18],(v4,v5,v6,v7),c4);sv=cc^c8^O
       if not sv:continue
       q2,q3,q4=u[1]^g^z5,u[2]^h^z6,u[3]^i^z7;v1,v2,v3=q2^u[7]^z[4],q3^u[8]^z[5],q4^u[9]^z[6]
       (z1,z2,z3),cc=fa(rp[11:14],(v1,v2,v3),c11);sv&=cc^c4^O
       if not sv:continue
       br=(v1^O)&cp3[0]|(v1^cp3[0]^O)&c1;p_=v2^cp3[1];br=(v2^O)&cp3[1]|(p_^O)&br;sv&=((p_^((v1^O)&cp3[0]|(v1^cp3[0]^O)&c1)^t14[0])|(v3^cp3[2]^br^t14[1]))^O
       if not sv:continue
       q6,q7,q8,q9,qa,qb=q2^u[5]^z9,q3^u[6]^za,q4^u[7]^zb,g^v4^z1,v5^h^z2,v6^i^z3;cy=c2;bs=bd=0
       for k,yk,sk in zip(R(9),(q2,q3,q4,q5,q6,q7,q8,q9,qa),(q9^u[8]^q5,qa^u[9]^q6,qb^u[10]^q7,u[0]^v1^q8,u[1]^v2^q9,u[2]^v3^qa,u[3]^v4^qb,u[4]^v5,u[5]^v6)):
        rk=rp[22+k];s_=yk^rk^cy;cy=yk&rk|(yk^rk)&cy;dk=s_^sk^bs;bs=(s_^O)&sk|(s_^sk^O)&bs
        if k not in(0,2):bd|=dk
       sv&=bd^O
       while sv:
        lb=sv&-sv;ps=lb.bit_length()-1;sv^=lb;pi,jj=ps//B,ps%B;da,db_=PR[pi];cv,a0,a1,fib,cw,cn0=sub[jj]
        yv=(a2l+cw)&2047|fb4<<14
        for bt,ar in enumerate((v1,v2,v3,0,v5,v6,v7,g,h,i,j,q2,q3,q4,q5,q6,q7,q8,q9,qa,qb),11):yv|=(ar>>ps&1)<<bt
        a2=(yv-cw)&M
        if not A8[a2>>26&7]>>(fib>>26&31)&1:continue
        sy=(s0(yv)-yv)&M
        for ib,dl in((0,da),(1,db_)):
         kp=(cn0+dl-sy)&M
         if kp&2047!=kt or kp&0x3fffff not in hi:continue
         for a3,c6,e7,w11 in ba.get((kp,a2l),()):
          e6=(a2+c6)&M
          if(mj(A4,a3,a2)-ch(E8,e7,e6))&M==fib and not(e6^e7)>>31:
           mL=bm1(cv,a0,a1,a2,a3)
           if not f8(mL[10]):continue
           f10+=1
           if not f8(mL[8]):continue
           _,AL,EL,wL=c39(cv,mL);_,AR,ER,wR=c39(cv,[(mL[n]+D16[n])&M for n in R(16)]);dw=[(wR[n]-wL[n])&M for n in R(39)]
           if wL[16]==G6 and wL[17]==(G7+dl)&M and mL[11]==w11 and AL[17]==AR[17]==(A17+dl)&M and EL[17]==(EL7+dl)&M and ER[17]==(ER7+dl)&M and(AR[18]-AL[18])&M==D8 and ER[18]==EL[18]and f9(mL[9])and not any(dw[18:24])and dw[24]==0x6020000 and dw[25]==dw[27]==0:
            s17+=1;pb+=ib;rv=R26.get(dB(w11))
            if rv is None:rm+=1
            else:w6+=rv[0];cs[rv[1]]+=1
           else:fb+=1
 sw=w6*98304/(600*N);aw=w6/s17 if s17 else 0.0
 ok=int(fb==rm==cs[1]==0 and f10>0 and s17>0 and 1e3<=sw<=2e4 and 200<=aw<=600);assert ok,(ncl,f10,s17,fb,rm,sw,aw,cs)
 return{"cvs_tested":N,"claws":ncl,"f10_hits":f10,"s17_hits":s17,"pb_s17_hits":pb,"fips_fail":fb,"r26_miss":rm,"cls0_hits":cs[0],"cls2_hits":cs[2],"cls3_hits":cs[3],"cls45_hits":cs[4]+cs[5],"w600_sum":w6,"sw_w600_est":round(sw,2),"avg_w600_hit":round(aw,2),"adds_statistical_power":0,"complete":ok}
def tn(sd):
 ws=struct.unpack(">24I",hl.shake_256(b"r39_v874_h8t:"+bytes.fromhex(sd)).digest(96))
 cv,_,_,_=c39(IV,ws[:16]);c9=(G6-s1(W4)+1116352408+cv[7]+S1(cv[4])+ch(cv[4],cv[5],cv[6])+S0(cv[0])+mj(cv[0],cv[1],cv[2]))&M;n8=n9=0
 for ix in R(0,512,8):
  w=(c9-(1073626127|(ix>>6&7)<<4|(ix&7)<<7|(ix>>3&7)<<14))&M
  if f8(w):n8+=1;n9+=int(f9(w))
 sl=ws[0]&65535;da=(OB[sl%18]+(sl&32)*4+(sl&64)*0x200010)&M;dl=(da-0x200000)&M if sl&128 else da
 oo,no=o18(dl),int(not o18(dl^1));rh=sum(dB((365215888^w&3907588096)&M)in R26 for w in ws[:16]);b10=int(dB(365215888)in R26 and dB(365217168)in R26)
 ok=int(oo and no and rh==16 and b10 and 0<=n9<=n8<=64);assert ok,(n8,n9,oo,no,rh,b10)
 return{"draws_total":64,"f8_hits":n8,"f9_hits":n9,"f8_rate":round(n8/64,5),"o18_live_ok":oo,"o18_neg_ctrl_ok":no,"r26_live_hits":rh,"r26_b10_checked":b10,"adds_statistical_power":0,"holdout_nonce_present":0,"complete":ok}
q=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0(t["seed"])if int(t["trial"])==0 else tn(t["seed"])}for t in q["trials"]]},separators=(",",":"),sort_keys=True))
