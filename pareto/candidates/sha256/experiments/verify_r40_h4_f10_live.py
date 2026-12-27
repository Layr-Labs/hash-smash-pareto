import base64,hashlib,json,struct,sys,time,zlib
M=0xFFFFFFFF;F=0xFFFF;B=0x80000000;D1,D0,D9,D4=0xFFE03000,0xC03B998,0x4001843F,0x8303C180;K0,XC,EI=0x243185BE,0x9E3779B9,b"r40-h4-f10-live"
KC,NT,DM,C3,C6,BM=1792,1792,65536,32,64,5500;Z0=(0xFF00FF,0xF0F0F0F,0x33333333,0x55555555);Z1=tuple(M^x for x in Z0);R3=range(32);U=struct.unpack_from;P=struct.pack;H=hashlib.sha256;PC=time.perf_counter
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);ch=lambda e,f,g:(e&f)^((M^e)&g);mj=lambda a,b,c:(a&(b|c))|(b&c)
d0=lambda w,d:(s0((w+d)&M)-s0(w))&M;f0=lambda w:((d0(w,D0)+D9-B)&M)==0;fx=lambda w:((d0(w^XC,D0)+D9-B)&M)==0;f4=lambda w:((d0(w,D0)+D9-B)&15)==0
def _f1():
 a=zlib.decompress(base64.b85decode("c-nQ5Jx;_h5QWE)weqsNU_^>-0E;4`LaC^yN{J{UI=UQyBbW<7PJk8)#4$Jo<yI6+vju{R4#&>V*zqb-ERQ|ky!U*R0zbQBkjMl;aR3wmAOR9(Rx|}|R$%6z0E6Zbp(~o5xd3g4J+K9xqRdtXYCf*oEBcx{C;_@&MS&iSwLn`q#AUGy%C#WSDA2+zNW#2mE%VSax0VI5j8T}DsIu<>60_(si`(N;mf1^aDUuPlmK*?seB=QxAKwOuXmeqELoN{H;^(oSe_RGCq>d|SruUPrmj#{|yK>-OkU<8Ex-3TCSIs2)jGkvFc`mDqpJAfFNNCJTw#_cASzSJSl8|tiM#3ReX8HQ&H4Md<*2o%yn7*sizk5Mt$^IGoDW-o~S63tb#5n78PxJND#@F0Ppn9EFk#BD|u1+s@G^cM;S0}&EB1vPkNxnV)8WY^%KUX?Yd;"));n=a[0];o=1;d=[];b=0
 def xt(v):
  t=[0]*(1<<len(v))
  for k,bv in enumerate(v):
   s=1<<k
   for j in range(s):t[j|s]=t[j]^bv
  return t
 for _ in range(n):
  k=a[o];o+=1;g=U("<I",a,o)[0];o+=4;c=U(f"<{k}I",a,o);o+=4*k;e=1<<k;f=min(k,10);b+=e;d.append((b,b-e,g,xt(c[:f]),xt(c[f:])))
 return b,d
def _sf(b,a):
 for c,d,e,g,f in b:
  if a<c:o=a-d;return e^g[o&1023]^f[o>>10]
 return 0
def _ms(K):
 R=((1<<(33*K))-1)//((1<<33)-1);a=lambda c:R*(c&M);b={n:(a((1<<(32-n))-1),a((1<<n)-1),32-n)for n in(2,6,7,11,13,18,22,25)}
 return(K,R,a(M),R<<32,a(F),a(0xFFFF0000),b,tuple(a(x&M)for x in Z0),tuple(a(x&M)for x in Z1),tuple(a(x)for x in(0xFF,0xFF00,0xF0F,0xF0F0,0x3333,0xCCCC,0x5555,0xAAAA)),tuple(a(x)for x in(D1,D0,D9,D4,K0,0x1FFFFFFF)))
def _pk(c):
 a=[]
 for i in range(0,len(c),8):
  v=0
  for x in reversed(c[i:i+8]):v=(v<<33)|x
  a.append(v)
 b=264
 while len(a)>1:a=[a[i]|(a[i+1]<<b)if i+1<len(a)else a[i]for i in range(0,len(a),2)];b<<=1
 return a[0]
def _ev(S,ws,w1):
 K,R,l,G,j,H6,RM,M0,M1,LM,PX=S;l0f,lf0,l09,l90,l33,lcc,l55,laa=LM;s1,p,s9,s4,sk,sm=PX;r=lambda x,n:((x>>n)&RM[n][0])|((x&RM[n][1])<<RM[n][2])
 L=lambda x:r(x,2)^r(x,13)^r(x,22);N=lambda x:r(x,6)^r(x,11)^r(x,25);sv=lambda x:r(x,7)^r(x,18)^((x>>3)&sm)
 k=lambda a,b:(a+b)&l;h=lambda a,b:((a|G)-b)&l;o=lambda a,b,c:(a&(b|c))|(b&c);m=lambda e,f,g:(e&f)^((l^e)&g)
 A6,B6,Q,T,s,Y,Z,I,J,TL,T9,U9,T7,U7,C7=ws;y=k(s,s4);fe=k(h(sv(k(w1,s1)),sv(w1)),p);D7=k(k(C7,h(U7,T7)),s1)
 V,W=h(C7,w1),h(D7,k(w1,s1));t,w=h(V,T7),h(W,U7);bf=int(fe!=0 or t!=w);lh=h(h(o(T,y,w),o(Q,s,t)),h(m(Z,J,W),m(Y,I,V)))
 TR=h(k(k(k(TL,h(N(Z),N(Y))),p),h(h(B6,A6),h(L(T),L(Q)))),lh);Q6,P6=h(A6,k(L(Q),o(Q,s,t))),h(B6,k(L(T),o(T,y,w)))
 C6,D6=h(h(h(TL,N(Y)),m(Y,I,V)),sk),h(h(h(TR,N(Z)),m(Z,J,W)),sk);rh=h(h(h(T,Q),h(L(y),L(s))),h(h(h(U9,T9),h(N(J),N(I))),s9))
 c1,c2,d1,d2=h(h(D6,P6),p),h(C6,Q6),h(D6,p),C6;bf+=c1!=c2;am1,ax1,am2,ax2,ec1,ee1,ec2,ee2=y&w,y^w,s&t,s^t,J&W,l^J,I&V,l^I
 def tu(E,O,A,B_,C,D,bm,ms,u):
  p1,g1,p2,g2=A^B_,A&B_,C^D,C&D;s_,cb=p1^p2,p1&p2;k1,k2=g1^g2^cb,(g1&g2)|(cb&(g1^g2));po,gs=(s_^bm)&j,(j^s_)&bm
  t1,t2=(k1^gs)&j,(k2^((j^k1)&gs))&j;p3,t13,t23=po|(po<<16),t1|(t1<<16),t2|(t2<<16);iO=O&p3;ac=(E&(l^p3))|iO
  u1,u2=t13^iO,t23^(t13&iO);n2,y2=ac&(l^u2),ac&u2;m0,m1,m2,m3=n2&(l^u1),n2&u1,y2&(l^u1),y2&u1
  lo,hi=(m0&j)|((m3>>16)&j)|(((m1&j)<<16)|(m0&H6)),(m2&j)|((m1>>16)&j)|(((m3&j)<<16)|(m2&H6))
  for mk,sh,z0,z1 in zip(ms,(8,4,2,1),M0,M1):
   z=l^mk;fn=(lambda v:(v&z)|(((v|((v&z0)<<sh))&z1)&mk))if u else(lambda v:(v&mk)|(((v|((v>>sh)&z0))&z0)&z));lo,hi=fn(lo),fn(hi)
  return lo,hi
 q=lambda x,b:(((x>>b)&R)<<16)-((x>>b)&R);mx=lambda a,c,d,e,f:a|((j^a)&c&((d&e)|((j^d)&f)));E,O=R<<16,0
 for b in R3:
  b1,b2,q1,q2,bm=q(c1,b),q(c2,b),q(d1,b),q(d2,b),q(rh,b);ms=(b1|(b1<<16),b2|(b2<<16),q1|(q1<<16),q2|(q2<<16))
  x1,y1,z2,w2,x2,y2,z1,X=q(am1,b),q(ax1,b),q(ec2,b),q(ee2,b),q(am2,b),q(ax2,b),q(ec1,b),q(ee1,b)
  A0,B0,C0,D0=mx(x1,y1,b1,l0f,lf0),mx(z2,w2,q2,l55,laa),j^mx(x2,y2,b2,l09,l90),j^mx(z1,X,q1,l33,lcc)
  l0,h0=tu(E,O,A0,B0,C0,D0,bm,ms,0);l1,h1=tu(E,O,A0^y1,B0^w2,C0^y2,D0^X,bm,ms,1);lo,hi=l0|l1,h0|h1;E,O=(lo&j)|((hi&j)<<16),((lo>>16)&j)|(hi&H6)
 al=E|O
 if not al:return[],bf
 hs=[]
 def fl(lo,hi,v):
  if hi-lo==1:hs.append(lo);return
  md=(lo+hi)>>1;sh=(md-lo)*33;lv=v&((1<<sh)-1);hv=v>>sh
  if lv:fl(lo,md,lv)
  if hv:fl(md,hi,hv)
 fl(0,K,al);return[(i,tuple((x>>(i*33))&M for x in(y,w,s,t,J,W,I,V,c1,c2,d1,d2,rh)))for i in hs],bf
def _sq(V):
 p,r,q,t,x,E,y,G,c,d,e,f,L=V;vs=(c,d,e,f,L,p&r,p^r,q&t,q^t,x&E,M^x,y&G,M^y);n={2:1};Q=[None]*32
 for b in R3:
  q1,q2,p1,p2,T,W,Y,X,Z,j1,k1,j2,k2=((v>>b)&1 for v in vs);o={};O={}
  for s,wy in n.items():
   i=[]
   for u in(0,1):
    j,k,l,m=q1+u+((s>>5)&1),q2+u+((s>>4)&1),p1+u+((s>>3)&1),p2+u+((s>>2)&1)
    N=6+(s&3)+(W^(Y&(j&1)))+(j2^(k2&(m&1)))-(X^(Z&(k&1)))-(j1^(k1&(l&1)))-T
    if not(N&1):a=((j>>1)<<5)|((k>>1)<<4)|((l>>1)<<3)|((m>>1)<<2)|(((N>>1)-2)&3);o[a]=o.get(a,0)+wy;i.append((u,a))
   if i:O[s]=i
  if not o:return 0,0,0,0,0,1
  n=o;Q[b]=O
 g=sum(n.values())
 if g>DM:return g,0,0,0,1,0
 A=set(n);S=[None]*32
 for b in range(31,-1,-1):R={s:ve for s,i in Q[b].items()if(ve:=[(u,a)for u,a in i if a in A])};S[b]=R;A=set(R)
 if 2 not in A:return g,0,0,0,0,1
 h=J=I=K=D=0;z=[(0,2,0)]
 while z:
  b,s,C=z.pop()
  if b==32:w=(-C)&M;K+=1;D+=(((mj(p,r,(c-w)&M)-mj(q,t,(d-w)&M))-(ch(x,E,(e-w)&M)-ch(y,G,(f-w)&M)))&M)!=L;h+=f0(w);J+=fx(w);I+=f4(w);continue
  for u,a in reversed(S[b][s]):z.append((b+1,a,(C>>1)|(u<<31)))
 return g,h,J,I,0,D+(K!=g)
def rt_(S,J,O,n,o,A,N):
 Y=PC();X=bytes.fromhex(n)+EI+P(">Q",o);jb=ps=0;bf=bytearray()
 def nd(nb):
  nonlocal jb,bf,ps
  if len(bf)-ps<nb:
   if ps:bf=bf[ps:];ps=0
   bl=(nb-len(bf)+31)//32;bf.extend(b"".join(H(X+P(">Q",jb+k)).digest()for k in range(bl)));jb+=bl
 V=(1<<64)-((1<<64)%J);K=S[0];q=1;d=v=z=w=s=G=p=u=I=y=D=t=C=a=0
 while d<A:
  if(PC()-Y)*1e3>=N:q=0;break
  m=min(K,A-d);nd(m*68);j=[[]for _ in range(15)];e=[]
  for _ in range(m):
   for c,x in zip(j,U("<15I",bf,ps)):c.append(x)
   ps+=60
   while 1:
    nd(8);r=U("<Q",bf,ps)[0];ps+=8
    if r<V:break
   e.append(_sf(O,r%J))
  if m<K:
   E=K-m
   for c in j:c+=[0]*E
   e+=[e[0]]*E
  l,b=_ev(S,[_pk(c)for c in j],_pk(e));a+=b;d+=m;v+=m if b==0 else 0
  for i,Q in l:
   if i>=m:continue
   y+=1;_,h,T,R,W,L=_sq(Q);a+=L;C+=W;t+=R
   if h:z+=h;w+=1;f=h if h<C3 else C3;s+=f;G+=f*f;p+=(h>C3);g=h if h<C6 else C6;u+=g;I+=g*g
   D+=T
 return{"n_tid":d,"n_f11":v,"n_eq10_ex":y,"n_f10_root":z,"n_f10_tid":w,"n_f10_c32":s,"sum_f10_c32_sq":G,"n_cap32_clip":p,"n_f10_c64":u,"sum_f10_c64_sq":I,"n_f10_xor":D,"n_f10_lo4":t,"n_deg_ovf":C,"n_bridge_fail":a,"mask_bits":32,"complete":q}
def main():
 ta=PC();b=json.loads(sys.stdin.read());d=int(b.get("n_target",NT));e=int(b.get("budget_ms",BM));c,f=_f1()
 if c!=2500480:raise SystemExit(c)
 S=_ms(min(KC,max(1,d)));ot=[{"trial":int(a["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":rt_(S,c,f,a["seed"],int(a["trial"]),d,e)}for a in b["trials"]]
 sys.stderr.write(f"f10 n={len(ot)} ms={int((PC()-ta)*1e3+.5)}\n")
 sys.stdout.write(json.dumps({"schema_version":1,"trials":ot},separators=(",",":"))+"\n")
main()
