import base64,hashlib,json,struct,sys,zlib
M=0xFFFFFFFF;D=0x80000000;F4=0xFFFF;N=(1<<64)-1
P=[p for p in range(2,175) if all(p%d for d in range(2,p))]
IV=tuple(int(p**.5%1*(1<<32)) for p in P[:8]);K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
RCA,RCE,RW16,W15,W14=0xB4D133C,0x8AA5001A,0x9ED25B84,0x1F3FF5E3,0xC55E8033
D15,D14,D13,D12,D11,D10,D9,D4=0xEEFFE000,0x5FE0000,0x803BC080,0xFF17F0A2,0xFFE03000,0xF3FBBA58,0x400181BF,0x7FC43F80
CXA,M19,A1,A2,M20,E1,E2,ME19,DE18=0xA2140240,0x22140240,0x2000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
CGM,CGV,CGE=0x831490,0x31480,0x200;A16,E16=(RCA+RW16)&M,(RCE+RW16)&M
IMG=(0x205000,0x1FD000,0x203000,0x1FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
F15B=(0xc82555c6,0x40200004,1<<29,0xe0a0000,0x40a0000,1<<25,1<<23,1<<18,1<<16,1<<14,1<<12,1<<10,512,256,128,64,16)
_B=zlib.decompress(base64.b85decode("c-jGM0h9j1{HH_VZijGi;-Phxo6NMOO*Sa$)GoO*^*FL2#hp3+(Xq2>gcM+%Rs|$KCKf7HN{%OCLvmByg*hwy*#$5KJbcb8g~H*ap6bH;Csv4P&%W{jLF?S<gcM-q`EVlhNhhNkQV$54iE#&ru_WLSVla>s>ryB5*RWN|P^|^0aD_j9Ntg8N9E;^>j22*sH#g<1Qyf~k(uawOd_ZNQ*;E}?FQH|K(ufSYe-zo7f5?GwW{UuQ36^1nTWUAxj22*-U&xRM@C3KgDW;06%>S10Voxtyi(YZLGG%&9o}f$rkqVpJ9kxFoBCnb4hnP5Ngiv7ru?mWd4-IbfCcnVSQ`L)exSRDa@EWQ>1y+iJAT7E&Dt_~7(8QK;@$onQe2Hu6giv66jpTLZQ4#4acmfsjY=)ZM)<U_?^c6{BF|_tgh3v<YUFwQ1Gdxo%{2g$}Z!cPCj8b4wv_y%E(&=}12o8``YO=}"))
S7=tuple(((p[0],p[1],p[2],p[3],42238192,p[4],p[5],p[6],p[7],p[8],901634895,1059928547,p[9],443043669,W14,W15),(p[0],p[1],p[2],p[3],2185805936,p[4],p[10],p[11],p[12],(p[8]+D9)&M,700028327,1057843683,(p[9]+D12)&M,2594443221,3411836979,239064547)) for p in (struct.unpack_from("<13I",_B,52*i) for i in range(7)))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
CH=lambda e,f,g:(e&f)^((~e&M)&g);MJ=lambda a,b,c:(a&b)^(a&c)^(b&c)
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1a=lambda w,d:(s1((w+d)&M)-s1(w))&M
def sm(x): z=(x+0x9E3779B97F4A7C15)&N;z=((z^(z>>30))*0xBF58476D1CE4E5B9)&N;z=((z^(z>>27))*0x94D049BB133111EB)&N;return (z^(z>>31))&N
def stp(s,w,k): a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MJ(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def bk(A,E,w,k): t=(A[3]-S0(A[2])-MJ(A[2],A[1],A[0]))&M;A.insert(0,(E[3]-t)&M);E.insert(0,(t-S1(E[2])-CH(E[2],E[1],E[0])-k-w)&M);return t
def bkl(sL,sR,rs):
 AL,AR,EL,ER=[sL[3],sL[2],sL[1],sL[0]],[sR[3],sR[2],sR[1],sR[0]],[sL[7],sL[6],sL[5],sL[4]],[sR[7],sR[6],sR[5],sR[4]];TL,TR={},{}
 for r,wl,wr in rs: TL[r]=bk(AL,EL,wl,K[r]);TR[r]=bk(AR,ER,wr,K[r])
 return AL,AR,EL,ER,TL,TR
def c40(cv,blk):
 W=list(blk)
 for t in range(16,40): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 s=cv
 for r in range(40): s=stp(s,W[r],K[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def v7():
 ok=0
 for wl,wr in S7:
  L,R=list(wl),list(wr)
  for t in range(16,40): L.append((s1(L[t-2])+L[t-7]+s0(L[t-15])+L[t-16])&M);R.append((s1(R[t-2])+R[t-7]+s0(R[t-15])+R[t-16])&M)
  ok+=int([t for t in range(40) if L[t]!=R[t]]==[4,6,7,8,9,10,11,12,13,14,15,16,25] and ((R[16]-L[16])&M)==D and ((R[25]-L[25])&M)==D and L[5]==R[5] and d0a(L[4],D4)==(-D12&M) and d0a(L[16],D)==(-D15&M) and d1a(L[16],D)==(-D11&M))
 return ok
def rk(rows):
 bs=[]
 for v in rows:
  for b in bs: v=min(v,v^b)
  if v: bs.append(v);bs.sort(reverse=True)
 return len(bs)
def pf25():
 lo=s1(D)==0x205000 and s0(D)==0x11002000 and all(s1(1<<j)==s1((1<<j)^D)^0x205000 for j in range(32))
 r1=[sum(((s1(1<<j)>>b)&1)<<j for j in range(32)) for b in (21,14,12)];r0=[sum(((s0(1<<j)>>b)&1)<<j for j in range(32)) for b in (28,24,13)]
 return int(lo and rk(r1)==3 and rk(r1+r0)==6 and {(((1-2*a)<<21)+((1-2*b)<<14)+((1-2*c)<<12))&M for a in (0,1) for b in (0,1) for c in (0,1)}==set(IMG))
def bws1(q,m1,x1,m2,x2,c1,e1,c2,e2,b1,b2,d1,d2,br,vf=0,vv=0):
 El=(q&F4)|((q>>16)&0xFFFF0000);Ol=((q>>16)&F4)|((q>>32)&0xFFFF0000)
 M1,X1,M2,X2,K1,Z1,K2,Z2=(-(v&1)&F4 for v in (m1,x1,m2,x2,c1,e1,c2,e2));brm=(-br)&F4
 A0=M1^(X1&(0xFF00^(-b1&F4)));B0=K2^(Z2&(0xAAAA^(-d2&F4)))
 C0=(~(M2^(X2&(0xF0F0^(-b2&F4)))))&F4;D0=(~(K1^(Z1&(0xCCCC^(-d1&F4)))))&F4;nx=0
 for u in ((vv,) if vf else (0,1)):
  A,B,C,D_=(A0,B0,C0,D0) if u==0 else (A0^X1,B0^Z2,C0^X2,D0^Z1)
  p1,g1,p2,g2=A^B,A&B,C^D_,C&D_;s=p1^p2;ab=p1&p2;k1=g1^g2^ab;k2=(g1&g2)|(ab&(g1^g2))
  po=s^brm;gs=(~s&F4)&brm;t1=k1^gs;t2=k2^((~k1&F4)&gs);p3=po|(po<<16);o=Ol&p3;ac=(El&(~p3&M))|o
  u1=(t1|(t1<<16))^o;u2=(t2|(t2<<16))^((t1|(t1<<16))&o);he,le,l1,l2,h1,h2=ac>>16,ac&F4,u1&F4,u2&F4,u1>>16,u2>>16
  n=(((le&~l2&~l1)|(he&h2&h1))&F4)|((((le&~l2&l1)|(he&~h2&~h1))&F4)<<16)|((((le&l2&~l1)|(he&~h2&h1))&F4)<<32)|((((le&l2&l1)|(he&h2&~h1))&F4)<<48)
  for fl,sh,mk in ((b1,8,0x00FF00FF00FF00FF),(b2,4,0x0F0F0F0F0F0F0F0F),(d1,2,0x3333333333333333),(d2,1,0x5555555555555555)):
   if u==0:
    if not fl: n=(n|(n>>sh))&mk
   elif fl: n=((n|(n<<sh))&(mk<<sh))&N
  nx|=n
 return nx
def f13f(br,sp,w,vf,vv):
 if vf: return vv^1
 if sp in (25,30): return (w>>17)&1
 if sp in (26,27): return (w>>11)&1
 if br==0:
  if sp==8: return (w>>28)&1
  if sp in (12,28): return ((w>>28)^1)&1
  if sp==20: return ((w>>28)^(w>>22)^(w>>18))&1
  return (((w>>7)^(w>>11))&1) if sp==31 else 2
 if sp in (8,9): return (w>>28)&1
 if sp in (12,13): return ((w>>28)^1)&1
 return (((w>>28)^(w>>11))&1) if sp==31 else 2
def ext_it(eq,br):
 a1,a2,a3,a4,e1,e2,e3,e4,C1,C2,E1_,E2_,R=eq;m1,x1,m2,x2,c1,z1,c2,z2=a1&a2,a1^a2,a3&a4,a3^a4,e1&e2,~e1&M,e3&e4,~e3&M
 vm0,vv0=(0xCC4080,0x840080) if br==0 else (0x1DC4080,0x10C0080);rc=[set() for _ in range(33)];rc[0].add(32);tr=[{} for _ in range(32)]
 for b in range(32):
  ba1,ba2,be1,be2,brb,m1b,m1x,m2b,m2x,c1b,c1e,c2b,c2e=((v>>b)&1 for v in (C1,C2,E1_,E2_,R,m1,x1,m2,x2,c1,z1,c2,z2))
  us=(((vv0>>b)&1),) if ((vm0>>b)&1) else (0,1);tb=tr[b];rb1=rc[b+1]
  for s in rc[b]:
   cq=(s>>4)-2;ca1=(s>>3)&1;ca2=(s>>2)&1;ce1=(s>>1)&1;ce2=s&1;ed={}
   for u in us:
    sa1,sa2,se1,se2=ba1+u+ca1,ba2+u+ca2,be1+u+ce1,be2+u+ce2
    smv=8+(m1b^(m1x&(sa1&1)))+(c2b^(c2e&(se2&1)))-(m2b^(m2x&(sa2&1)))-(c1b^(c1e&(se1&1)))-brb+cq
    if (smv&1)==0: ns=((((smv>>1)-2)&3)<<4)|((sa1>>1)<<3)|((sa2>>1)<<2)|((se1>>1)<<1)|(se2>>1);rb1.add(ns);ed[u]=ns
   if ed: tb[s]=ed
 if not rc[32]: return 0
 vd=[set() for _ in range(33)];vd[32]=set(rc[32])
 for b in range(31,-1,-1):
  vb1,vb=vd[b+1],vd[b]
  for s,ed in tr[b].items():
   if any(ns in vb1 for ns in ed.values()): vb.add(s)
 if 32 not in vd[0]: return 0
 stk=[(0,32,0,0)];it=0
 while stk:
  it+=1;sp,s,ui,wa=stk.pop()
  if sp==32: continue
  fw=f13f(br,sp,wa,(vm0>>sp)&1,(vv0>>sp)&1)
  if ui>=(1 if fw<2 else 2): continue
  wb=fw if fw<2 else ui;stk.append((sp,s,ui+1,wa));ns=tr[sp].get(s,{}).get(wb^1,-1)
  if ns in vd[sp+1]: stk.append((sp+1,ns,0,(wa>>1)|(wb<<31)))
 return it
def mk(u,cg=0):
 A15=((u[0]&~(CXA|CGM)&M)|(CXA|CGV)) if cg else ((u[0]&~CXA&M)|CXA);db=u[1]&~M19&M;gb=((u[2]&~(M20|CGM)&M)|CGV) if cg else (u[2]&~M20&M);hb=u[3]&~ME19&M;er=(u[4]|CGE) if cg else u[4]
 return (A16,A15,db|A1,u[5],E16,gb|E1,hb|ME19,(er+DE18)&M),(A16,A15,db|A2,u[5]^D,E16,gb|E2,hb,er)
SHD,B0D,B1D={7:1,14:0,18:1},{19:0,22:0,23:1},{19:1,20:0,22:0,23:1,24:0}
def red_h8(s64,nt):
 tot=mx=cd=0;rseq=((16,RW16,(RW16+D)&M),(15,W15,(W15+D15)&M),(14,W14,(W14+D14)&M),(13,0,D13),(12,0,0),(11,0,0),(10,0,0),(9,0,0))
 for tid in range(nt):
  bs=s64^((tid*0xD1B54A32D192ED03)&N);r0,r1,r2=sm((bs+1)&N),sm((bs+2)&N),sm((bs+3)&N)
  sL,sR=mk((r0&M,r0>>32,r1&M,r1>>32,r2&M,r2>>32),1);AL,AR,EL,ER,TL,TR=bkl(sL,sR,rseq)
  T8L,T8R=(AL[3]-S0(AL[2]))&M,(AR[3]-S0(AR[2]))&M;C8L,C8R=(TL[12]-S1(EL[6])-K[12])&M,(TR[12]-S1(ER[6])-K[12])&M
  rhs=(D4-(C8R-C8L-D12)+(T8R-T8L))&M;C1,C2,E1_,E2_=(ER[4]-TR[9]+1)&M,(EL[4]-TL[9]+1)&M,(ER[4]+1)&M,(EL[4]+1)&M
  m1,x1,m2,x2=AR[2]&AR[1],AR[2]^AR[1],AL[2]&AL[1],AL[2]^AL[1];c1,z1,c2,z2=ER[6]&ER[5],~ER[6]&M,EL[6]&EL[5],~EL[6]&M;q=1<<32
  for b in range(19):
   q=bws1(q,m1>>b,x1>>b,m2>>b,x2>>b,c1>>b,z1>>b,c2>>b,z2>>b,(C1>>b)&1,(C2>>b)&1,(E1_>>b)&1,(E2_>>b)&1,(rhs>>b)&1,b in SHD,SHD.get(b,0))
   if not q: break
  if not q: continue
  eq=(AR[2],AR[1],AL[2],AL[1],ER[6],ER[5],EL[6],EL[5],C1,C2,E1_,E2_,rhs);ti=0
  for br,bd in ((0,B0D),(1,B1D)):
   qb=q
   for b in range(19,32):
    qb=bws1(qb,m1>>b,x1>>b,m2>>b,x2>>b,c1>>b,z1>>b,c2>>b,z2>>b,(C1>>b)&1,(C2>>b)&1,(E1_>>b)&1,(E2_>>b)&1,(rhs>>b)&1,b in bd,bd.get(b,0))
    if not qb: break
   if qb: cd+=1;ti+=ext_it(eq,br)
  tot+=ti
  if ti>mx: mx=ti
 return tot,mx,cd
def chk(sh):
 ws=struct.unpack(">22I",hashlib.shake_256(bytes.fromhex(sh)).digest(88));b0=ws[:16];s15=IV
 for r in range(15): s15=stp(s15,b0[r],K[r])
 W=list(b0);st=stp(s15,W[15],K[15])
 for r in range(16,40): W.append((s1(W[r-2])+W[r-7]+s0(W[r-15])+W[r-16])&M);st=stp(st,W[r],K[r])
 hok=int(tuple((IV[i]+st[i])&M for i in range(8))==c40(IV,b0));u=ws[16:];sw=s1(u[0]);d1=d1a(u[0],D)
 flok=int(d1==((((1-2*((sw>>21)&1))<<21)+((1-2*((sw>>14)&1))<<14)+((1-2*((sw>>12)&1))<<12))&M) and d1 in IMG)
 sL0,sR0=mk(u);sL=stp(sL0,ws[0],K[17]);sR=stp(sR0,ws[0],K[17])
 return hok,int(((S0(sL0[0])+MJ(*sL0[:3]))&M)==((S0(sR0[0])+MJ(*sR0[:3]))&M) and (((sL[4]-sL[0])&M)^((sR[4]-sR[0])&M))==D),flok
def v13c():
 gb=(0x80,0x20801,0x440000,0x840801,0x40040a05);w=0x20108e6c;fs=set()
 for i in range(32):
  if i: w^=gb[[j for j in range(5) if (i>>j)&1][0]]
  y=(d0a(w,D12)+D11)&M
  if any(((y+im)&M)==0 for im in IMG): fs.add(w)
 gok=int(len(fs)==32);wok=bad15=0;w15=W15;tg0=(-D14)&M;tg1=(-D10)&M
 for i in range(131072):
  if i:
   lb=i&-i;k=0
   while (lb>>k)>1: k+=1
   w15^=F15B[k]
  if d0a(w15,D15)!=tg0 or d1a(w15,D15)!=tg1: bad15+=1
 f15ok=int(rk(F15B)==17 and (CGM&CXA)==0 and (CGM&M20)==0 and bad15==0)
 for sd,tid,w13,w12 in ((0x20261226401104,16717665576,0x8d7a6174,0x201286ed),(0x20261226401104,16717665576,0xad7a6174,0x201286ed),(0x20261226401104,1420822142953,0x6ef2de63,0x60508469),(0x20261226401201,1025466085993,0x44d2d226,0x20d28e6c)):
  bs=sd^((tid*0xD1B54A32D192ED03)&N);r0,r1,r2=sm((bs+1)&N),sm((bs+2)&N),sm((bs+3)&N)
  sL,sR=mk((r0&M,r0>>32,r1&M,r1>>32,r2&M,r2>>32))
  AL,AR,EL,ER,TL,TR=bkl(sL,sR,((16,RW16,(RW16+D)&M),(15,W15,(W15+D15)&M),(14,W14,(W14+D14)&M),(13,w13,(w13+D13)&M),(12,w12,(w12+D12)&M),(11,0,0),(10,0,0),(9,0,0),(8,0,0)))
  T7L,T7R=(AL[3]-S0(AL[2])-MJ(AL[2],AL[1],AL[0]))&M,(AR[3]-S0(AR[2])-MJ(AR[2],AR[1],AR[0]))&M
  C7L,C7R=(TL[11]-S1(EL[6])-CH(EL[6],EL[5],EL[4])-K[11])&M,(TR[11]-S1(ER[6])-CH(ER[6],ER[5],ER[4])-K[11])&M
  SL=(AL[7],AL[6],AL[5],AL[4],EL[7],EL[6],EL[5],EL[4]);SR=(AR[7],AR[6],AR[5],AR[4],ER[7],ER[6],ER[5],ER[4])
  for r,wl,wr in ((12,w12,(w12+D12)&M),(13,w13,(w13+D13)&M),(14,W14,(W14+D14)&M),(15,W15,(W15+D15)&M),(16,RW16,(RW16+D)&M)): SL=stp(SL,wl,K[r]);SR=stp(SR,wr,K[r])
  wok+=int(((d0a(w13,D13)+D12)&M)==0 and w12 in fs and ((AR[0]-AL[0])&M)==D4 and ((C7R-T7R-D11)-(C7L-T7L))&M==0 and SL==sL and SR==sR)
 def xb(fr):
  k=ti=0
  for sp in range(32): ti+=(2 if sp in fr else 3)<<k;k+=sp not in fr
  return ti+(1<<k)
 bp=xb({7,8,12,14,18,19,20,22,23,25,26,27,28,30,31})+xb({7,8,9,12,13,14,18,19,20,22,23,24,25,26,27,30,31});xr5=xb({7,14,18,22,31})
 t1=2160000000.0-863451082.8225005;t2=2160000000.0-2.0*863451082.8225005
 return gok,f15ok,wok,bp,xr5,round(t1*t1/(2*(bp*863451082.8225005+bp*t1/3)),3),round(t2*t2/(2*(bp*2.0*863451082.8225005+bp*t2/3)),3)
def main():
 req=json.loads(sys.stdin.read());out=[]
 for it in req["trials"]:
  idx=it["trial"];hok,cok,flok=chk(it["seed"]);s64=int.from_bytes(hashlib.sha256(bytes.fromhex(it["seed"])).digest()[:8],"big")
  if idx==0:
   s7=v7();fok=pf25();gok,f15ok,wok,bp,xr5,b1,b2=v13c();hs,hmx,hcd=red_h8(s64,32768)
   obs={"hoist_ok":hok,"core17_ok":cok,"f25_linear_law_ok":flok,"sched7_fips40_ok":s7,"f25_partition_ok":fok,"f12_gray32_ok":gok,"f15_gray131k_ok":f15ok,"w46_full32_ok":wok,"b_prime_max":bp,"r5_dfs_max_it":xr5,"bern_tr_1x":b1,"bern_tr_2x":b2,"h8_red_sum":hs,"h8_red_mean":round(hs/32768.0,6),"h8_red_max":hmx,"all_kat_ok":int(hok==1 and cok==1 and flok==1 and s7==7 and fok==1 and gok==1 and f15ok==1 and wok==4 and bp==2197754 and xr5==806502653 and b1>=290.0 and b2>=22.0 and hmx<=bp)}
  else:
   hs,hmx,hcd=red_h8(s64,64)
   obs={"hoist_ok":hok,"core17_ok":cok,"f25_linear_law_ok":flok,"h8_sub_sum":hs,"h8_sub_max":hmx,"h8_sub_cands":hcd}
  out.append({"trial":idx,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
