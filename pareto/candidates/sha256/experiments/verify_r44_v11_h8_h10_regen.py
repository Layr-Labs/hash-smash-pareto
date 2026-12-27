import hashlib as H,json,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;B=1<<31;Z=1<<63;W8,W7,W6=0x956a1434,0x435c9680,0x8f387479
D9,D8,D7,D6,D5,D0=0xeeffe000,0x09fe0000,0x7eabbe80,0x20c810a2,0xffdfd000,0x69929b1f
PW=(1145,1144,1661,1660,1273,1272,1789,1788);WG=(128,0x20801,0x440000,0x840801,0x40800204);G5={1:0,2:1,4:2,8:3,16:4}
K=[int(p**(1/3)%1*2**32)for p in range(2,80)if all(p%d for d in range(2,int(p**.5)+1))]
RC=(0x8000808B,Z|0x8B,Z|0x8089,Z|0x8003,Z|0x8002,Z|128,0x800A,Z|0x8000000A,Z|0x80008081,Z|0x8080,0x80000001,Z|0x80008008)
RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14);PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
V18={0:0x200015,1:2,3:8,5:32,6:0x811040,7:128,8:0x20100100,9:512,10:0x80084400,11:2048,13:0x10002000,18:1<<18,22:1<<22,24:5<<24,30:1<<30}
V17={0:1,1:2,2:4,3:8,6:64,10:0x2a000400,12:0x801000,13:8192,16:65536,17:1<<17,21:1<<21,27:0x88000000,28:1<<28}
r6=lambda x,n:(x<<n|x>>64-n)&Q if n else x;rr=lambda x,n:(x>>n|x<<32-n)&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^x>>3
CH=lambda e,f,g:e&f^(~e&M)&g;MJ=lambda a,b,c:a&(b|c)|b&c
def bch(bs,be,s7,s8,nx):
 ab=sorted((s7|s8)&set(range(bs,be)));o=[]
 for i,bf in enumerate(ab):
  bt=ab[i+1]if i+1<len(ab)else be;h7,h8=bf in s7,bf in s8
  o.append((bf,0 if h7 and h8 else 1 if h7 else 2,V17.get(bf,0)if h7 else 0,V18.get(bf,0)if h8 else 0,tuple(range(bf+1,bt)),i+1 if i+1<len(ab)else nx))
 return o
def btr():
 s8=set(V18);tf={16,17,21,27,28};tc={17,21,28};N=[]
 def ad(c,nx):
  off=len(N)
  for x in c:N.append((x[0],x[1],x[2],x[3],x[4],off+x[5]if isinstance(x[5],int)and x[5]>=0 else x[5]))
  return off
 nT=bch(0,5,{0,1,2,3},s8,"SP5");nA=bch(6,32,{6,10,12}|tf,s8,-1);nS=bch(6,8,{6},s8,"SP8")
 nB=bch(9,15,{10,12,13},s8,"B15");nB0=bch(16,32,tf,s8,-1);nB1=bch(17,32,tc,s8,-1)
 nD=bch(9,15,{10,12},s8,"D15");nD0=bch(16,32,tf,s8,-1);nD1=bch(17,32,tc,s8,-1)
 ad(nT,0);i5=len(N);N.append((5,3,0x4002920,32,(),("S","A")));iA=ad(nA,-1);iS=ad(nS,0)
 i8=len(N);N.append((8,3,0x300,V18[8],(),("B","D")));iB=ad(nB,0);iB15=len(N);N.append((15,4,0x88018000,0,(16,),("B0","B1")))
 iB0=ad(nB0,-1);iB1=ad(nB1,-1);iD=ad(nD,0);iD15=len(N);N.append((15,4,0x88018000,0,(16,),("D0","D1")));iD0=ad(nD0,-1);iD1=ad(nD1,-1)
 mp={"SP5":i5,"SP8":i8,"B15":iB15,"D15":iD15,"S":iS,"A":iA,"B":iB,"D":iD,"B0":iB0,"B1":iB1,"D0":iD0,"D1":iD1}
 return[(bf,k,v7,v8,ex,(mp[nx[0]],mp[nx[1]])if isinstance(nx,tuple)else mp.get(nx,nx))for bf,k,v7,v8,ex,nx in N]
TR=btr()
def ts(k,c):
 A=[*k,c&Q,0,0,0,31]+[0]*11+[Z,0,0,0,0]
 for r in range(12):
  C=[A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20]for x in range(5)];D=[C[(x+4)%5]^r6(C[(x+1)%5],1)for x in range(5)];Y=[0]*25
  for j in range(25):Y[PI[j]]=r6(A[j]^D[j%5],RH[j])
  for y in range(0,25,5):
   for x in range(5):A[y+x]=Y[y+x]^(~Y[y+(x+1)%5]&Q)&Y[y+(x+2)%5]
  A[0]^=RC[r]
 return A[:21]
def sc(raw,fm,fv):
 o,p,fr=fv,0,~fm&M
 for b in range(32):
  if fr>>b&1:o|=(raw>>p&1)<<b;p+=1
 return o
gb=lambda w,bp,nb:((w[bp>>6]>>(bp&63))|(w[(bp>>6)+1]<<64-(bp&63)if(bp&63)+nb>64 and(bp>>6)+1<21 else 0))&((1<<nb)-1)
U9=lambda w:[(sc(gb(w,s*148,12),0xfabd16d5,0xf21c12c4),sc(gb(w,s*148+12,26),0x22140240,0),sc(gb(w,s*148+38,19),0x50a93694,0),sc(gb(w,s*148+57,29),0x20040200,0),sc(gb(w,s*148+86,30),0x40000200,0x40000200),gb(w,s*148+116,32))for s in range(9)]
KW=((K[20]+0x9f925b84&M,K[20]+0x9f925b84+B&M),(K[19]+0xfd0c39ad&M,K[19]+0xfd0c39ad+D9&M))
def mk(u):
 a9,db,g,h,e7,a7=u
 A=[[a9,db|0x2000040,a7],[a9,db|0x20140200,a7^B]];E=[[g|0x40001084|512,h|0x20040200,e7+0x7ffffe00&M],[g|0x40083084,h,e7]];T=[[],[]]
 for k in 0,1:
  a,e,t=A[k],E[k],T[k]
  for r in range(7):
   tr=(0xab3f6ec0 if r==0 else a[r-1])-S0(a[r])-MJ(a[r],a[r+1],a[r+2])&M;t.append(tr)
   if r<6:a.append((0x2a375b9e if r==0 else e[r-1])-tr&M)
   if r<2:e.append(tr-S1(e[r])-CH(e[r],e[r+1],e[r+2])-KW[r][k]&M)
 cE=[T[k][2]-S1(E[k][2])-CH(E[k][2],E[k][3],E[k][4])-K[18]-D8*k&M for k in(0,1)]
 T2=[A[k][7]-S0(A[k][8])&M for k in(0,1)];C2=[T[k][4]-S1(E[k][4])-K[16]&M for k in(0,1)]
 E3=[T[k][3]-S1(E[k][3])-(E[k][3]&E[k][4])-K[17]-D7*k&M for k in(0,1)]
 T3=[A[k][6]-S0(A[k][7])-(A[k][7]&A[k][8])&M for k in(0,1)]
 return cE[0],cE[1],cE[0]-T[0][6]&M,cE[1]-T[1][6]&M,E3[0],E3[1],~E[0][3]&M,~E[1][3]&M,T3[0],T3[1],A[0][7]^A[0][8],A[1][7]^A[1][8],A[0][8],A[1][8],E[0][4],E[1][4],D0-C2[1]+C2[0]+D6+T2[1]-T2[0]&M,T[0][5],T[1][5],T2[0],T2[1],C2[0],C2[1],T[0][6],T[1][6]
def ev(o,w7,w8):
 xL,xR,yL,yR=[o[i]-w8&M for i in range(4)];bL,bR,tL,tR=o[4]-(o[6]&xL)&M,o[5]-(o[7]&xR)&M,o[8]-(o[10]&yL)&M,o[9]-(o[11]&yR)&M
 return MJ(o[13],yR,bR-tR-w7&M)-MJ(o[12],yL,bL-tL-w7&M)+CH(o[14],xL,bL-w7&M)-CH(o[15],xR,bR-w7&M)-o[16]&M,xL,xR,yL,yR,bL,bR,tL,tR
def f16_l(o,w7,w8):
 _,xL,xR,yL,yR,bL,bR,tL,tR=ev(o,w7,w8);e3L,e3R,a9L,a9R=bL-w7&M,bR-w7&M,bL-tL-w7&M,bR-tR-w7&M
 T2L,T2R=o[19]-MJ(o[12],yL,a9L)&M,o[20]-MJ(o[13],yR,a9R)&M;C2L,C2R=o[21]-CH(o[14],xL,e3L)&M,o[22]-CH(o[15],xR,e3R)&M
 r16=o[13]-o[12]-S0(yR)+S0(yL)-o[18]+o[17]+S1(xR)-S1(xL)+D5&M;ca1,ca2,ce1,ce2=C2R-T2R-D6&M,C2L-T2L&M,C2R-D6&M,C2L
 mb,mx,lb,lx,rb,re,cb,ce=yR&a9R,yR^a9R,yL&a9L,yL^a9L,xR&e3R,~xR&M,xL&e3L,~xL&M
 f=lambda w:(mb^(mx&(ca1-w&M)))+(cb^(ce&(ce2-w&M)))-(lb^(lx&(ca2-w&M)))-(rb^(re&(ce1-w&M)))-r16
 l11=int(any((f(w0)&2047)==0 for w0 in PW));f16=0
 if l11:
  w=W6
  for g in range(32):
   if g:w^=WG[G5[g&-g]]
   if(f(w)&M)==0:f16=1;break
 return l11,f16
def run_o(o):
 st=[0]*8
 def go(c7,c8,ex,nx):
  e=ev(o,c7,c8)[0]
  for b in ex:
   st[3]+=1
   if e>>b&1:return
  if nx<0:st[4]+=1;l11,f16=f16_l(o,c7,c8);st[5]+=l11;st[6]+=f16;st[7]+=f16
  else:dfs(nx,c7,c8)
 def dfs(ni,w7,w8):
  bf,k,v7,v8,ex,nx=TR[ni]
  if k==0:
   st[0]+=1
   for b1 in 0,1:
    c8=w8^(v8*b1)
    for b0 in 0,1:
     c7=w7^(v7*b0)
     if(ev(o,c7,c8)[0]>>bf&1)==0:go(c7,c8,ex,nx)
  elif k==1:
   st[1]+=1
   for b0 in 0,1:
    c7=w7^(v7*b0)
    if(ev(o,c7,w8)[0]>>bf&1)==0:go(c7,w8,ex,nx)
  elif k==2:
   st[2]+=1
   for b1 in 0,1:
    c8=w8^(v8*b1)
    if(ev(o,w7,c8)[0]>>bf&1)==0:go(w7,c8,ex,nx)
  elif k==3:
   st[0]+=1;n0,n1=nx
   for b1 in 0,1:
    c8=w8^(v8*b1)
    if(ev(o,w7,c8)[0]>>bf&1)==0:go(w7,c8,(),n0)
    if(ev(o,w7^v7,c8)[0]>>bf&1)==0:go(w7^v7,c8,(),n1)
  else:
   st[1]+=1;n0,n1=nx
   if((w7>>10^w7>>12)&1)==0 and(ev(o,w7^v7,w8)[0]>>bf&1)==0:go(w7^v7,w8,ex,n1)
   if(ev(o,w7,w8)[0]>>bf&1)==0:go(w7,w8,(),n0)
 dfs(0,W7,W8);return st
def rc12(w):
 ea,eb,la,lb,cr,cl,ws=[w[j]&4095 for j in(0,1,2,3,4,5,7)];dw=w[6];c1,e1,c2,e2=la&lb,~la&4095,ea&eb,~ea&4095
 f=lambda x:(c2^(e2&(cr-x&4095)))-(c1^(e1&(cl-x&4095)))&4095;g=lambda x:s0(x+dw&M)-s0(x)&4095;rh,yt=f(ws),g(ws)
 return int(any(f(x)==rh and g(x)==yt for x in range(4096)))
def rt(sb,ti):
 key=S.unpack("<4Q",H.sha256(sb+b"r44-v11-h8-h10-regen"+S.pack(">Q",ti)).digest())
 np8,ncb,nr=(2,16,4)if ti==0 else(1,2,1);sq=sp7=sp8=sex=seq=sl11=sf16=seq14=bd=cf16=ceq14=cr13=rok=ctr=0
 for _ in range(np8):
  w=ts(key,ctr);ctr+=1;bq=bp7=bp8=bex=beq=bl11=bf16=0
  for u in U9(w):q,p7,p8,ex,eq_,l11,f16,e14=run_o(mk(u));bq+=q;bp7+=p7;bp8+=p8;bex+=ex;beq+=eq_;bl11+=l11;bf16+=f16;seq14+=e14
  sq+=bq;sp7+=bp7;sp8+=bp8;sex+=bex;seq+=beq;sl11+=bl11;sf16+=bf16;bd+=(bq>1256013 or bp7>3967540512 or bp8>3940587264 or bex>12239808768 or beq>5284823040)
 n8=np8*9
 for _ in range(ncb):
  w=ts(key,ctr);ctr+=1
  for si,u in enumerate(U9(w)):
   o=mk(u);_,xL,xR,yL,yR,bL,bR,tL,tR=ev(o,W7,W8);e3L,e3R,a9L,a9R=bL-W7&M,bR-W7&M,bL-tL-W7&M,bR-tR-W7&M
   T2L,T2R=o[19]-MJ(o[12],yL,a9L)&M,o[20]-MJ(o[13],yR,a9R)&M;C2L,C2R=o[21]-CH(o[14],xL,e3L)&M,o[22]-CH(o[15],xR,e3R)&M
   r16=o[13]-o[12]-S0(yR)+S0(yL)-o[18]+o[17]+S1(xR)-S1(xL)+D5&M;e2L,e2R=C2L-W6&M,C2R-W6-D6&M;a8L,a8R=e2L-T2L&M,e2R-T2R&M
   cf16+=(MJ(yR,a9R,a8R)-MJ(yL,a9L,a8L)+CH(xL,e3L,e2L)-CH(xR,e3R,e2R)-r16&15)==0
   w15=gb(w,(si*148+64)%1300,32);e11L=o[17]-S1(xL)-CH(xL,e3L,e2L)-K[15]-w15&M;e11R=o[18]-S1(xR)-CH(xR,e3R,e2R)-K[15]-(w15+D5&M)&M
   ceq14+=((e11L-(o[12]-S0(yL)-MJ(yL,a9L,a8L)))-(e11R-(o[13]-S0(yR)-MJ(yR,a9R,a8R)))&15)==0
   w14=gb(w,(si*148+96)%1300,32);e10L=o[23]-S1(e3L)-CH(e3L,e2L,e11L)-K[14]-w14&M;e10R=o[24]-S1(e3R)-CH(e3R,e2R,e11R)-K[14]-w14&M
   cr13+=((((e10L-(yL-S0(a9L)-MJ(a9L,a8L,e11L-(o[12]-S0(yL)-MJ(yL,a9L,a8L))&M)))-(e10R-(yR-S0(a9R)-MJ(a9R,a8R,e11R-(o[13]-S0(yR)-MJ(yR,a9R,a8R))&M))))|(e10L-e10R))&3)==0
 for _ in range(nr):w=ts(key,ctr);ctr+=1;rok+=rc12([w[j]&M for j in range(8)])
 return{"n_outers":n8,"mean_q":round(sq/n8,3),"mean_p17":round(sp7/n8,3),"mean_p18":round(sp8/n8,3),"mean_ex1":round(sex/n8,3),"eq17_full":seq,"f16_lo11_full":sl11,"f16_full":sf16,"eq14_r13_full":seq14,"bdet_viol":bd,"trips_h10":int(sf16>128),"cond_f16_lo4":cf16,"cond_eq14_lo4":ceq14,"cond_r13_r10_lo2":cr13,"rch_exact_ok":rok,"rch_miss":nr-rok}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in pl.get("trials",[])]},separators=(",",":")))
