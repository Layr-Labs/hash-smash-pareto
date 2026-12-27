import hashlib,json,struct,sys,time
M=0xFFFFFFFF;F=0xFFFF;B=0x80000000;D1,D0,D9,D4=0xFFE03000,0xC03B998,0x4001843F,0x8303C180
K0,XC,EI=0x243185BE,0x9E3779B9,b"r40-h4-f10-live";KC,NT,DM,C3,C6,BM=1792,1792,65536,32,64,5500
Z0=(0xFF00FF,0xF0F0F0F,0x33333333,0x55555555);Z1=tuple(M^x for x in Z0)
R3=range(32);U=struct.unpack_from;H=hashlib.sha256
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
ch=lambda e,f,g:(e&f)^((M^e)&g);mj=lambda a,b,c:(a&(b|c))|(b&c)
d0=lambda w,d:(s0((w+d)&M)-s0(w))&M;f0=lambda w:((d0(w,D0)+D9-B)&M)==0;fx=lambda w:((d0(w^XC,D0)+D9-B)&M)==0
def _lq(d,X):
 q=[];c=0
 for b in R3:
  db=(d>>b)&1
  if (db^c)!=((X>>b)&1):return None
  if b==31:break
  nc=((X>>(b+1))&1)^((d>>(b+1))&1)
  if db==c:
   if nc!=db:return None
  else:q.append((b,nc))
  c=nc
 return q
def _f1():
 S=[sum(((s0(1<<b)>>r)&1)<<b for b in R3) for r in R3];T=(-D0)&M;xs=[]
 def df(b,c,x):
  if b==32:xs.append(x);return
  db=(D1>>b)&1;nx=x|((db^c)<<b)
  if db==c:df(b+1,db,nx)
  else:df(b+1,0,nx);df(b+1,1,nx)
 df(0,0,0);sh=[];tt=0
 for X in xs:
  e1=_lq(D1,X)
  if e1 is None:continue
  e2=_lq(T,s0(X))
  if e2 is None:continue
  pv={};ok=1
  for m,v in [(1<<b,v) for b,v in e1]+[(S[r],v) for r,v in e2]:
   while m:
    p=[i for i in R3 if (m>>i)&1][-1]
    if p in pv:pm,pp=pv[p];m^=pm;v^=pp
    else:pv[p]=(m,v);break
   else:
    if v:ok=0;break
  if not ok:continue
  ps=sorted(pv)
  for i,p in enumerate(ps):
   pm,pp=pv[p]
   for q in ps[i+1:]:
    qm,qp=pv[q]
    if (qm>>p)&1:pv[q]=(qm^pm,qp^pp)
  rp=sum(1<<p for p,(_,v) in pv.items() if v)
  bs=[(1<<fb)|sum(1<<p for p,(pm,_) in pv.items() if (pm>>fb)&1) for fb in R3 if fb not in pv]
  def xt(v):
   t=[0]*(1<<len(v))
   for k,bv in enumerate(v):
    st=1<<k
    for j in range(st):t[j|st]=t[j]^bv
   return t
  nl=min(len(bs),10);sh.append((1<<len(bs),rp,xt(bs[:nl]),xt(bs[nl:])));tt+=1<<len(bs)
 sh.sort(key=lambda z:-z[0]);cm=[];ac=0
 for cn,rp,tl,th in sh:ac+=cn;cm.append((ac,ac-cn,rp,tl,th))
 return tt,cm
def _sf(cm,ix):
 for hi,lo,rp,tl,th in cm:
  if ix<hi:o=ix-lo;return rp^tl[o&1023]^th[o>>10]
 return 0
def _ms(K):
 R=((1<<(33*K))-1)//((1<<33)-1);sp=lambda c:R*(c&M)
 rm={n:(sp((1<<(32-n))-1),sp((1<<n)-1),32-n) for n in (2,6,7,11,13,18,22,25)}
 return (K,R,sp(M),R<<32,sp(F),sp(0xFFFF0000),rm,tuple(sp(x&M) for x in Z0),tuple(sp(x&M) for x in Z1),
  tuple(sp(x) for x in (0xFF,0xFF00,0xF0F,0xF0F0,0x3333,0xCCCC,0x5555,0xAAAA)),tuple(sp(x) for x in (D1,D0,D9,D4,K0,0x1FFFFFFF)))
def _pk(vs):
 a=[]
 for i in range(0,len(vs),8):
  v=0
  for x in reversed(vs[i:i+8]):v=(v<<33)|x
  a.append(v)
 sh=264
 while len(a)>1:a=[a[i]|(a[i+1]<<sh) if i+1<len(a) else a[i] for i in range(0,len(a),2)];sh<<=1
 return a[0]
def _ev(S,ws,w1):
 K,R,MK,G,L6,H6,RM,M0,M1,LM,PX=S;l0f,lf0,l09,l90,l33,lcc,l55,laa=LM;s1,s0_,s9,s4,sk,sm=PX
 def rt(x,n):a,b,s=RM[n];return ((x>>n)&a)|((x&b)<<s)
 S0=lambda x:rt(x,2)^rt(x,13)^rt(x,22);S1=lambda x:rt(x,6)^rt(x,11)^rt(x,25);sv=lambda x:rt(x,7)^rt(x,18)^((x>>3)&sm)
 ad=lambda a,b:(a+b)&MK;sb=lambda a,b:((a|G)-b)&MK;mj_=lambda a,b,c:(a&(b|c))|(b&c);ch_=lambda e,f,g:(e&f)^((MK^e)&g)
 A6,B6,A5,B5,A4,E9,F9,E8,F8,TL,T9,U9,T7,U7,C7=ws;B4=ad(A4,s4)
 fe=ad(sb(sv(ad(w1,s1)),sv(w1)),s0_);D7=ad(ad(C7,sb(U7,T7)),s1)
 E7,F7=sb(C7,w1),sb(D7,ad(w1,s1));A3,B3=sb(E7,T7),sb(F7,U7);bf=int(fe!=0 or A3!=B3)
 lh=sb(sb(mj_(B5,B4,B3),mj_(A5,A4,A3)),sb(ch_(F9,F8,F7),ch_(E9,E8,E7)))
 TR=sb(ad(ad(ad(TL,sb(S1(F9),S1(E9))),s0_),sb(sb(B6,A6),sb(S0(B5),S0(A5)))),lh)
 Q6,P6=sb(A6,ad(S0(A5),mj_(A5,A4,A3))),sb(B6,ad(S0(B5),mj_(B5,B4,B3)))
 C6,D6=sb(sb(sb(TL,S1(E9)),ch_(E9,E8,E7)),sk),sb(sb(sb(TR,S1(F9)),ch_(F9,F8,F7)),sk)
 rh=sb(sb(sb(B5,A5),sb(S0(B4),S0(A4))),sb(sb(sb(U9,T9),sb(S1(F8),S1(E8))),s9))
 c1,c2,d1,d2=sb(sb(D6,P6),s0_),sb(C6,Q6),sb(D6,s0_),C6;bf+=c1!=c2
 am1,ax1,am2,ax2,ec1,ee1,ec2,ee2=B4&B3,B4^B3,A4&A3,A4^A3,F8&F7,MK^F8,E8&E7,MK^E8
 def tu(E,O,A,B_,C,D,bm,ms,u):
  p1=A^B_;g1=A&B_;p2=C^D;g2=C&D;s_=p1^p2;cb=p1&p2;k1=g1^g2^cb;k2=(g1&g2)|(cb&(g1^g2))
  po=(s_^bm)&L6;gs=(L6^s_)&bm;t1=(k1^gs)&L6;t2=(k2^((L6^k1)&gs))&L6;p3=po|(po<<16);t13=t1|(t1<<16);t23=t2|(t2<<16)
  iO=O&p3;ac=(E&(MK^p3))|iO;u1=t13^iO;u2=t23^(t13&iO);n2=ac&(MK^u2);y2=ac&u2;m0=n2&(MK^u1);m1=n2&u1;m2=y2&(MK^u1);m3=y2&u1
  lo=(m0&L6)|((m3>>16)&L6)|(((m1&L6)<<16)|(m0&H6));hi=(m2&L6)|((m1>>16)&L6)|(((m3&L6)<<16)|(m2&H6))
  for mk,sh,z0,z1 in zip(ms,(8,4,2,1),M0,M1):
   z=MK^mk;fn=(lambda v:(v&z)|(((v|((v&z0)<<sh))&z1)&mk)) if u else (lambda v:(v&mk)|(((v|((v>>sh)&z0))&z0)&z));lo,hi=fn(lo),fn(hi)
  return lo,hi
 q=lambda x,b:(((x>>b)&R)<<16)-((x>>b)&R);mx=lambda a,c,d,e,f:a|((L6^a)&c&((d&e)|((L6^d)&f)))
 E=R<<16;O=0
 for b in R3:
  b1,b2,q1,q2,bm=q(c1,b),q(c2,b),q(d1,b),q(d2,b),q(rh,b);ms=(b1|(b1<<16),b2|(b2<<16),q1|(q1<<16),q2|(q2<<16))
  x1,y1,z2,w2,x2,y2,z1,w1_=q(am1,b),q(ax1,b),q(ec2,b),q(ee2,b),q(am2,b),q(ax2,b),q(ec1,b),q(ee1,b)
  A0,B0,C0,D0=mx(x1,y1,b1,l0f,lf0),mx(z2,w2,q2,l55,laa),L6^mx(x2,y2,b2,l09,l90),L6^mx(z1,w1_,q1,l33,lcc)
  l0,h0=tu(E,O,A0,B0,C0,D0,bm,ms,0);l1,h1=tu(E,O,A0^y1,B0^w2,C0^y2,D0^w1_,bm,ms,1)
  lo=l0|l1;hi=h0|h1;E=(lo&L6)|((hi&L6)<<16);O=((lo>>16)&L6)|(hi&H6)
 al=E|O
 if not al:return [],bf
 hs=[]
 def fl(lo,hi,v):
  if hi-lo==1:hs.append(lo);return
  md=(lo+hi)>>1;sh=(md-lo)*33;lv=v&((1<<sh)-1);hv=v>>sh
  if lv:fl(lo,md,lv)
  if hv:fl(md,hi,hv)
 fl(0,K,al)
 return [(i,tuple((x>>(i*33))&M for x in (B4,B3,A4,A3,F8,F7,E8,E7,c1,c2,d1,d2,rh))) for i in hs],bf
def _sq(eq):
 a1,b1,a2,b2,e1,f1,e2,f2,CA1,CA2,CE1,CE2,rh=eq;vs=(CA1,CA2,CE1,CE2,rh,a1&b1,a1^b1,a2&b2,a2^b2,e1&f1,M^e1,e2&f2,M^e2);dp={2:1};tr=[None]*32
 for b in R3:
  q1,q2,p1,p2,br,g1,h1,g2,h2,j1,k1,j2,k2=((v>>b)&1 for v in vs);nd={};tb={}
  for s,wy in dp.items():
   ed=[]
   for u in (0,1):
    sa1,sa2,se1,se2=q1+u+((s>>5)&1),q2+u+((s>>4)&1),p1+u+((s>>3)&1),p2+u+((s>>2)&1)
    sm=6+(s&3)+(g1^(h1&(sa1&1)))+(j2^(k2&(se2&1)))-(g2^(h2&(sa2&1)))-(j1^(k1&(se1&1)))-br
    if not(sm&1):ns=((sa1>>1)<<5)|((sa2>>1)<<4)|((se1>>1)<<3)|((se2>>1)<<2)|(((sm>>1)-2)&3);nd[ns]=nd.get(ns,0)+wy;ed.append((u,ns))
   if ed:tb[s]=ed
  if not nd:return 0,0,0,0,1
  dp=nd;tr[b]=tb
 dg=sum(dp.values())
 if dg>DM:return dg,0,0,1,0
 vd=set(dp);vt=[None]*32
 for b in range(31,-1,-1):
  vb={s:ve for s,ed in tr[b].items() if (ve:=[(u,ns) for u,ns in ed if ns in vd])}
  vt[b]=vb;vd=set(vb)
 if 2 not in vd:return dg,0,0,0,1
 h=hx=nc=bd=0;st=[(0,2,0)]
 while st:
  b,s,ac=st.pop()
  if b==32:
   w=(-ac)&M;nc+=1;bd+=(((mj(a1,b1,(CA1-w)&M)-mj(a2,b2,(CA2-w)&M))-(ch(e1,f1,(CE1-w)&M)-ch(e2,f2,(CE2-w)&M)))&M)!=rh;h+=f0(w);hx+=fx(w);continue
  for u,ns in reversed(vt[b][s]):st.append((b+1,ns,(ac>>1)|(u<<31)))
 return dg,h,hx,0,bd+(nc!=dg)
def rt_(S,tt,cm,shx,tid,nt,bm):
 t0=time.perf_counter();pf=bytes.fromhex(shx)+EI+struct.pack(">Q",tid);jb=0;bf=bytearray();ps=0
 def nd(nb):
  nonlocal jb,bf,ps
  if len(bf)-ps<nb:
   if ps:bf=bf[ps:];ps=0
   bl=(nb-len(bf)+31)//32;bf.extend(b"".join(H(pf+struct.pack(">Q",jb+k)).digest() for k in range(bl)));jb+=bl
 lm=(1<<64)-((1<<64)%tt);K=S[0];cp=1;n_=nf=nr=ni=n3=q3=cl=n6=q6=nq=nx=nv=nb_=0
 while n_<nt:
  if (time.perf_counter()-t0)*1000.0>=bm:cp=0;break
  m=min(K,nt-n_);nd(m*68);cs=[[] for _ in range(15)];w1=[]
  for _ in range(m):
   for c,x in zip(cs,U("<15I",bf,ps)):c.append(x)
   ps+=60
   while 1:
    nd(8);r=U("<Q",bf,ps)[0];ps+=8
    if r<lm:break
   w1.append(_sf(cm,r%tt))
  if m<K:
   pd=K-m
   for c in cs:c+=[0]*pd
   w1+=[w1[0]]*pd
  eqs,bf0=_ev(S,[_pk(c) for c in cs],_pk(w1));nb_+=bf0;n_+=m;nf+=m if bf0==0 else 0
  for i,eq in eqs:
   if i>=m:continue
   nq+=1;_,h,hx,ov,bd=_sq(eq);nb_+=bd;nv+=ov
   if h:nr+=h;ni+=1;c3=h if h<C3 else C3;n3+=c3;q3+=c3*c3;cl+=(h>C3);c6=h if h<C6 else C6;n6+=c6;q6+=c6*c6
   nx+=hx
 return {"n_tid":n_,"n_f11":nf,"n_eq10_ex":nq,"n_f10_root":nr,"n_f10_tid":ni,"n_f10_c32":n3,"sum_f10_c32_sq":q3,"n_cap32_clip":cl,"n_f10_c64":n6,"sum_f10_c64_sq":q6,"n_f10_xor":nx,"n_deg_ovf":nv,"n_bridge_fail":nb_,"mask_bits":32,"complete":cp}
def main():
 ta=time.perf_counter();rq=json.loads(sys.stdin.read());nt=int(rq.get("n_target",NT));bm=int(rq.get("budget_ms",BM))
 tt,cm=_f1()
 if tt!=2500480:raise SystemExit(f"bad F11 tot {tt}")
 S=_ms(min(KC,max(1,nt)));ot=[]
 for it in rq.get("trials",[]):
  td=int(it["trial"])
  ot.append({"trial":td,"message_a_hex":None,"message_b_hex":None,"observations":rt_(S,tt,cm,it["seed"],td,nt,bm)})
 sys.stderr.write(f"r40-h4-f10-live trials={len(ot)} elapsed_ms={int((time.perf_counter()-ta)*1000.0+0.5)}\n")
 sys.stdout.write(json.dumps({"schema_version":1,"trials":ot},separators=(",",":"))+"\n")
if __name__=="__main__":main()
