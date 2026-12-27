import hashlib,json,struct,sys
M=0xFFFFFFFF;EID=b"r42-v8-h8-h10-live-regen";B=0x80000000
W6,W5=0x956a1434,0x435c9680;D7,D6,D5,D4,D3,D0=0xeeffe000,0x09fe0000,0x7eabbe80,0x20c810a2,0xffdfd000,0x81544080
PW=(0x479,0x478,0x67d,0x67c,0x4f9,0x4f8,0x6fd,0x6fc)
QR=((0,4,8,12),(1,5,9,13),(2,6,10,14),(3,7,11,15),(0,5,10,15),(1,6,11,12),(2,7,8,13),(3,4,9,14))
P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))]
IV=[int(p**.5%1*2**32)for p in P[:8]];K=[int(p**(1/3)%1*2**32)for p in P]
V=(1,0x200015,2,2,4,8,8,32,64,0x811040,128,0x20100100,512,0x2A000400,0x80084400,2048,0x801000,8192,0x10002000,65536,1<<17,1<<18,1<<21,1<<22,5<<24,0x88000000,1<<28,1<<30)
I=0x96ED9E6A;WC=(0,1,1,2,3,3,5,6,6,7,8,9,10,10,11,12,13,13,16,17,18,21,22,24,27,28,30,32);ST=[];i=0
while i<28:q=0x22125>>i&1;ST.append((i,q));i+=1+q
rl=lambda x,n:(x<<n|x>>32-n)&M;rr=lambda x,n:(x>>n|x<<32-n)&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^x>>3;s1=lambda x:rr(x,17)^rr(x,19)^x>>10
CH=lambda e,f,g:(e&f)^((~e&M)&g);MJ=lambda a,b,c:(a&(b|c))|(b&c)
def ccb(k,c0):
 s=[0x61707865,0x3320646e,0x79622d32,0x6b206574]+list(k)+[c0&M,0,0,0];x=list(s)
 for _ in range(10):
  for a,b,c,d in QR:
   for r1,r2 in((16,12),(8,7)):x[a]=x[a]+x[b]&M;x[d]=rl(x[d]^x[a],r1);x[c]=x[c]+x[d]&M;x[b]=rl(x[b]^x[c],r2)
 return[x[j]+s[j]&M for j in range(16)]
def sc(raw,fm,fv):
 o,p,fr=fv,0,~fm&M
 for b in range(32):
  if fr>>b&1:
   if raw>>p&1:o|=1<<b
   p+=1
 return o
def gb(w,bp,nb):
 wi,sh=bp>>5,bp&31;v=w[wi]>>sh
 if sh+nb>32 and wi+1<48:v|=w[wi+1]<<32-sh
 return v&((1<<nb)-1)
U10=lambda w:[(sc(gb(w,s*148,12),0xfabd16d5,0xf21c12c4),sc(gb(w,s*148+12,26),0x22140240,0),sc(gb(w,s*148+38,19),0x50a93694,0),sc(gb(w,s*148+57,29),0x20040200,0),sc(gb(w,s*148+86,30),0x40000200,0x40000200),gb(w,s*148+116,32))for s in range(10)]
A8,E8=0x0b4d133c+0x9f925b84&M,0x8aa5001a+0x9f925b84&M
KW=((K[18]+0x9f925b84&M,K[18]+0x9f925b84+B&M),(K[17]+0xfd0c39ad&M,K[17]+0xfd0c39ad+D7&M))
def mk(u):
 a7,db,g,h,e5,a5=u
 A=[[a7,db|0x02000040,a5],[a7,db|0x20140200,a5^B]];E=[[g|0x40001084|512,h|0x20040200,e5+0x7ffffe00&M],[g|0x40083084,h,e5]];T=[[],[]]
 for k in 0,1:
  a,e,t=A[k],E[k],T[k]
  for r in range(7):
   tr=(A8 if r==0 else a[r-1])-S0(a[r])-MJ(a[r],a[r+1],a[r+2])&M;t.append(tr)
   if r<6:a.append((E8 if r==0 else e[r-1])-tr&M)
   if r<2:e.append(tr-S1(e[r])-CH(e[r],e[r+1],e[r+2])-KW[r][k]&M)
 cE=[T[k][2]-S1(E[k][2])-CH(E[k][2],E[k][3],E[k][4])-K[16]-D6*k&M for k in(0,1)]
 T0=[A[k][7]-S0(A[k][8])&M for k in(0,1)];C0=[T[k][4]-S1(E[k][4])-K[14]&M for k in(0,1)]
 E1=[T[k][3]-S1(E[k][3])-(E[k][3]&E[k][4])-K[15]-D5*k&M for k in(0,1)]
 T1=[A[k][6]-S0(A[k][7])-(A[k][7]&A[k][8])&M for k in(0,1)]
 return cE[0],cE[1],cE[0]-T[0][6]&M,cE[1]-T[1][6]&M,E1[0],E1[1],~E[0][3]&M,~E[1][3]&M,T1[0],T1[1],A[0][7]^A[0][8],A[1][7]^A[1][8],A[0][8],A[1][8],E[0][4],E[1][4],D0-C0[1]+C0[0]+D4+T0[1]-T0[0]&M,T[0][5],T[1][5],T0[0],T0[1],C0[0],C0[1]
def ev(o,w5,w6):
 xL,xR,yL,yR=[o[i]-w6&M for i in range(4)];bL,bR,tL,tR=o[4]-(o[6]&xL)&M,o[5]-(o[7]&xR)&M,o[8]-(o[10]&yL)&M,o[9]-(o[11]&yR)&M
 return MJ(o[13],yR,bR-tR-w5&M)-MJ(o[12],yL,bL-tL-w5&M)+CH(o[14],xL,bL-w5&M)-CH(o[15],xR,bR-w5&M)-o[16]&M,xL,xR,yL,yR,bL,bR,tL,tR
def rv3(o):
 st=[0]*5
 def dfs(si,w5,w6):
  lv,iq=ST[si];bf=0 if lv==0 else WC[lv-1];bt=WC[lv+iq];i6=I>>lv&1;st[0 if iq else 2 if i6 else 1]+=1
  for c5,c6 in([(w5^V[lv]*b0,w6^V[lv+1]*b1)for b1 in(0,1)for b0 in(0,1)]if iq else[(w5^V[lv]*b*(1-i6),w6^V[lv]*b*i6)for b in(0,1)]):
   e=ev(o,c5,c6)[0]
   if e>>bf&1:continue
   ok=1
   for b in range(bf+1,bt):
    st[3]+=1
    if e>>b&1:ok=0;break
   if ok:
    if si==21:st[4]+=1
    else:dfs(si+1,c5,c6)
 dfs(0,W5,W6);return st
def rc12(w):
 ea,eb,la,lb,cr,cl,ws=[w[i]&4095 for i in(0,1,2,3,4,5,7)];dw=w[6];c1,e1,c2,e2=la&lb,~la&4095,ea&eb,~ea&4095
 f=lambda x:(c2^(e2&(cr-x&4095)))-(c1^(e1&(cl-x&4095)))&4095;g=lambda x:s0(x+dw&M)-s0(x)&4095;rh,yt=f(ws),g(ws)
 return int(any(f(x)==rh and g(x)==yt for x in range(4096)))
def c42a(w):
 ws=list(w)
 for j in range(16,42):ws.append(s1(ws[j-2])+ws[j-7]+s0(ws[j-15])+ws[j-16]&M)
 a,b,c,d,e,f,g,h=IV
 for j in range(42):t1=h+S1(e)+CH(e,f,g)+K[j]+ws[j]&M;h,g,f,e,d,c,b,a=g,f,e,d+t1&M,c,b,a,t1+S0(a)+MJ(a,b,c)&M
 return a
def rt(sb,ti):
 key=struct.unpack("<8I",hashlib.sha256(sb+EID+struct.pack(">Q",ti)).digest())
 np8,np10,nd,nr=(3,16,64,4)if ti==0 else(1,3,16,1);sq=sp5=sp6=sex=seq=bd=e15=lo11=f14=tr10=ha=hh=ho=rok=ctr=0;b8={}
 for _ in range(np8):
  w=ccb(key,ctr)+ccb(key,ctr+1)+ccb(key,ctr+2);ctr+=3
  for u in U10(w):
   q,p5,p6,ex,eq=rv3(mk(u));sq+=q;sp5+=p5;sp6+=p6;sex+=ex;seq+=eq
   if q>139557 or p5>106496016 or p6>161520768 or ex>495976576 or eq>268435456:bd+=1
 n8=np8*10
 for _ in range(np10):
  w=ccb(key,ctr)+ccb(key,ctr+1)+ccb(key,ctr+2);ctr+=3
  for u in U10(w):
   o=mk(u);e,xL,xR,yL,yR,bL,bR,tL,tR=ev(o,W5,W6)
   if(e&31)==0:k8=yL-IV[0]&255;b8[k8]=b8.get(k8,0)+1;ha+=1
   if(e&15)==0:
    e15+=1;e1L,e1R,a7L,a7R=bL-W5&M,bR-W5&M,bL-tL-W5&M,bR-tR-W5&M
    T0L,T0R=o[19]-MJ(o[12],yL,a7L)&M,o[20]-MJ(o[13],yR,a7R)&M;C0L,C0R=o[21]-CH(o[14],xL,e1L)&M,o[22]-CH(o[15],xR,e1R)&M
    r14=o[13]-o[12]-S0(yR)+S0(yL)-o[18]+o[17]+S1(xR)-S1(xL)+D3&M;ca1,ca2,ce1,ce2=C0R-T0R-D4&M,C0L-T0L&M,C0R-D4&M,C0L
    mb,mx,lb,lx,rb,re,cb,ce=yR&a7R,yR^a7R,yL&a7L,yL^a7L,xR&e1R,~xR&M,xL&e1L,~xL&M
    if any((((mb^(mx&(ca1-w0&M)))+(cb^(ce&(ce2-w0&M))))-((lb^(lx&(ca2-w0&M)))+(rb^(re&(ce1-w0&M)))+r14))&0x7FF==0 for w0 in PW):lo11+=1
    w14=0x8F387479;e0L,e0R=C0L-w14&M,C0R-w14-D4&M;a6L,a6R=e0L-T0L&M,e0R-T0R&M
    if(MJ(yR,a7R,a6R)-MJ(yL,a7L,a6L)+CH(xL,e1L,e0L)-CH(xR,e1R,e0R)-r14&15)==0:f14+=1;tr10+=f14>128
 w=ccb(key,ctr);ctr+=1
 for _ in range(nd):w[15]=w[15]+1&M;cn=b8.get(c42a(w)&255,0);hh+=cn>=1;ho+=cn>=2
 for _ in range(nr):w=ccb(key,ctr);ctr+=1;rok+=rc12(w[:8])
 return{"n8_outers":n8,"mean_q":round(sq/n8,3),"mean_p15":round(sp5/n8,3),"mean_p16":round(sp6/n8,3),"mean_ex1":round(sex/n8,3),"eq15_hits":seq,"bdet_viol":bd,"eq15_lo4":e15,"f14_lo11":lo11,"f14_lo4":f14,"trips_h10":tr10,"rch_exact_ok":rok,"rch_miss":nr-rok,"h11_arr":ha,"h11_hits":hh,"h11_ovl":ho}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in pl.get("trials",[])]},separators=(",",":")))
