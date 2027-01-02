import hashlib as H,json,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;B=1<<31;Z=1<<63;W8,W7,W6=0xf2b36000,0x04909580,0x016e007c
D9,D8,D7,D6,D5,D0=0xeeffe000,0x05fe0000,0x80cbc580,0x1e9a203e,0xffe03000,0x1070fb1f
W20=0x55936AB8;RCA=0x68EB88BA;RCE=0x4FC46A82;A20=RCA+W20&M;E20=RCE+W20&M
K=[int(p**(1/3)%1*2**32)for p in range(2,80)if all(p%d for d in range(2,int(p**.5)+1))]
RC=(0x8000808B,Z|0x8B,Z|0x8089,Z|0x8003,Z|0x8002,Z|128,0x800A,Z|0x8000000A,Z|0x80008081,Z|0x8080,0x80000001,Z|0x80008008)
RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14);PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
V18={0:0x200015,1:2,3:8,5:32,6:0x811040,7:128,8:0x20100100,9:512,10:0x80084400,11:2048,13:0x10002000,18:1<<18,22:1<<22,24:5<<24,30:1<<30}
V17={0:0x10000001,1:2,2:4,3:0xc4100028,6:0x08200040,13:8192,16:0x80010000,17:1<<17,25:1<<25,29:1<<29}
V16={0:1,3:0x100008,4:0x2000110,5:0x4000020,9:512,10:1024,11:2048,12:4096,14:16384,15:32768,16:65536,19:0x8880000,28:1<<28,30:1<<30,31:1<<31}
r6=lambda x,n:(x<<n|x>>64-n)&Q if n else x;rr=lambda x,n:(x>>n|x<<32-n)&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^x>>3
CH=lambda e,f,g:e&f^(~e&M)&g;MJ=lambda a,b,c:a&(b|c)|b&c
AB=sorted(set(V18)|set(V17))
TR=[(bf,0 if(bf in V17 and bf in V18)else 1 if bf in V17 else 2,V17.get(bf,0),V18.get(bf,0),tuple(range(bf+1,AB[i+1]if i+1<len(AB)else 32)),i+1 if i+1<len(AB)else -1)for i,bf in enumerate(AB)]
F13B=sorted(V16)
F13T=[(bf,V16[bf],tuple(range(bf+1,F13B[i+1]if i+1<len(F13B)else 32)),i+1 if i+1<len(F13B)else -1)for i,bf in enumerate(F13B)]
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
U9=lambda w:[(sc(gb(w,s*148,12),0xfabd16d5,0xf2bc12c4),sc(gb(w,s*148+12,26),0x22140240,0),sc(gb(w,s*148+38,19),0x50a93694,0),sc(gb(w,s*148+57,29),0x20040200,0),sc(gb(w,s*148+86,30),0x40000200,0x40000200),gb(w,s*148+116,32))for s in range(9)]
KW=((K[20]+W20&M,K[20]+W20+B&M),(K[19]+0xd5fcfac6&M,K[19]+0xd5fcfac6+D9&M))
def mk(u):
 a9,db,g,h,e7,a7=u
 A=[[a9,db|0x2000040,a7],[a9,db|0x20140200,a7^B]];E=[[g|0x40a01084|512,h|0x20040200,e7+0x7ffffe00&M],[g|0x40a83084,h,e7]];T=[[],[]]
 for k in 0,1:
  a,e,t=A[k],E[k],T[k]
  for r in range(7):
   tr=(A20 if r==0 else a[r-1])-S0(a[r])-MJ(a[r],a[r+1],a[r+2])&M;t.append(tr)
   if r<6:a.append((E20 if r==0 else e[r-1])-tr&M)
   if r<2:e.append(tr-S1(e[r])-CH(e[r],e[r+1],e[r+2])-KW[r][k]&M)
 cE=[T[k][2]-S1(E[k][2])-CH(E[k][2],E[k][3],E[k][4])-K[18]-D8*k&M for k in(0,1)]
 T2=[A[k][7]-S0(A[k][8])&M for k in(0,1)];C2=[T[k][4]-S1(E[k][4])-K[16]&M for k in(0,1)]
 E3=[T[k][3]-S1(E[k][3])-(E[k][3]&E[k][4])-K[17]-D7*k&M for k in(0,1)]
 T3=[A[k][6]-S0(A[k][7])-(A[k][7]&A[k][8])&M for k in(0,1)]
 return cE[0],cE[1],cE[0]-T[0][6]&M,cE[1]-T[1][6]&M,E3[0],E3[1],~E[0][3]&M,~E[1][3]&M,T3[0],T3[1],A[0][7]^A[0][8],A[1][7]^A[1][8],A[0][8],A[1][8],E[0][4],E[1][4],D0-C2[1]+C2[0]+D6+T2[1]-T2[0]&M,T[0][5],T[1][5],T2[0],T2[1],C2[0],C2[1],T[0][6],T[1][6]
def ev(o,w7,w8):
 xL,xR,yL,yR=[o[i]-w8&M for i in range(4)];bL,bR,tL,tR=o[4]-(o[6]&xL)&M,o[5]-(o[7]&xR)&M,o[8]-(o[10]&yL)&M,o[9]-(o[11]&yR)&M
 return MJ(o[13],yR,bR-tR-w7&M)-MJ(o[12],yL,bL-tL-w7&M)+CH(o[14],xL,bL-w7&M)-CH(o[15],xR,bR-w7&M)-o[16]&M,xL,xR,yL,yR,bL,bR,tL,tR
def f13_run(o,w7,w8,st):
 _,xL,xR,yL,yR,bL,bR,tL,tR=ev(o,w7,w8);e3L,e3R,a9L,a9R=bL-w7&M,bR-w7&M,bL-tL-w7&M,bR-tR-w7&M
 T2L,T2R=o[19]-MJ(o[12],yL,a9L)&M,o[20]-MJ(o[13],yR,a9R)&M;C2L,C2R=o[21]-CH(o[14],xL,e3L)&M,o[22]-CH(o[15],xR,e3R)&M
 r16=o[13]-o[12]-S0(yR)+S0(yL)-o[18]+o[17]+S1(xR)-S1(xL)+D5&M;ca1,ca2,ce1,ce2=C2R-T2R-D6&M,C2L-T2L&M,C2R-D6&M,C2L
 mb,mx,lb,lx,rb,re,cb,ce=yR&a9R,yR^a9R,yL&a9L,yL^a9L,xR&e3R,~xR&M,xL&e3L,~xL&M
 f=lambda w:((mb^(mx&(ca1-w&M)))+(cb^(ce&(ce2-w&M)))-(lb^(lx&(ca2-w&M)))-(rb^(re&(ce1-w&M)))-r16)&M
 def go13(ni,w):
  bf,v6,ex,nx=F13T[ni];st[5]+=1;cw=w^v6 if(w>>bf&1)else w
  for _ in 0,1:
   e=f(cw)
   if(e>>bf&1)==0:
    ok=1
    for bx in ex:
     st[6]+=1
     if e>>bx&1:ok=0;break
    if ok:
     if nx<0:st[7]+=1
     else:go13(nx,cw)
   cw^=v6
 go13(0,W6)
def run_o(o):
 st=[0]*8
 def go(c7,c8,ex,nx):
  e=ev(o,c7,c8)[0]
  for b in ex:
   st[3]+=1
   if e>>b&1:return
  if nx<0:st[4]+=1;f13_run(o,c7,c8,st)
  else:dfs(nx,c7,c8)
 def dfs(ni,w7,w8):
  bf,k,v7,v8,ex,nx=TR[ni]
  if k==0:
   st[0]+=1;c8=w8^v8 if(w8>>bf&1)else w8;c70=w7^v7 if(w7>>bf&1)else w7
   for _ in 0,1:
    c7=c70
    for _ in 0,1:
     if(ev(o,c7,c8)[0]>>bf&1)==0:go(c7,c8,ex,nx)
     c7^=v7
    c8^=v8
  elif k==1:
   st[1]+=1;c7=w7^v7 if(w7>>bf&1)else w7
   for _ in 0,1:
    if(ev(o,c7,w8)[0]>>bf&1)==0:go(c7,w8,ex,nx)
    c7^=v7
  else:
   st[2]+=1;c8=w8^v8 if(w8>>bf&1)else w8
   for _ in 0,1:
    if(ev(o,w7,c8)[0]>>bf&1)==0:go(w7,c8,ex,nx)
    c8^=v8
 dfs(0,W7,W8);return st
def rc12(w):
 c=w&4095;t=((s0((c+D7)&M)-s0(c))&4095);r=b=0
 for x in range(4096):
  if((s0((x+D7)&M)-s0(x))&4095)==t:r+=1;b|=int(x==c)
 return r,b
def rt(sb,ti):
 k=S.unpack("<4Q",H.sha256(sb+b"r44v13h8").digest());nb=1 if ti>0 else 2
 s=[0]*8;bv=th10=cf=ce=cr=0
 for bi in range(nb):
  for u in U9(ts(k,ti*16+bi)):
   o=mk(u);r=run_o(o)
   for i in range(8):s[i]+=r[i]
   if r[0]>2000000 or r[1]>4000000 or r[2]>10000000 or r[3]>16000000:bv+=1
   if r[4]>65536 or r[5]>1048576 or r[7]>65536:th10+=1
   e,xL,xR,yL,yR,bL,bR,tL,tR=ev(o,W7,W8)
   if(e&15)==0:
    e3L,e3R,a9L,a9R=bL-W7&M,bR-W7&M,bL-tL-W7&M,bR-tR-W7&M
    T2L,T2R=o[19]-MJ(o[12],yL,a9L)&M,o[20]-MJ(o[13],yR,a9R)&M;C2L,C2R=o[21]-CH(o[14],xL,e3L)&M,o[22]-CH(o[15],xR,e3R)&M
    r16=o[13]-o[12]-S0(yR)+S0(yL)-o[18]+o[17]+S1(xR)-S1(xL)+D5&M
    f16=(yR&a9R^(yR^a9R)&(C2R-T2R-D6-W6&M))+(xL&e3L^(~xL&M)&(C2L-W6&M))-(yL&a9L^(yL^a9L)&(C2L-T2L-W6&M))-(xR&e3R^(~xR&M)&(C2R-D6-W6&M))-r16&15
    if f16==0:
     cf+=1;e2L,e2R=C2L-W6&M,C2R-W6-D6&M;a8L,a8R=e2L-T2L&M,e2R-T2R&M
     if((a8R^a8L)&15)==0:ce+=1
     if((e2R^e2L)&3)==0:cr+=1
 rw,rb=rc12(k[0]&M)
 return{"outers":nb*9,"quad_tot":s[0],"pair17_tot":s[1],"pair18_tot":s[2],"ex1_tot":s[3],"eq17_tot":s[4],"f13_p_tot":s[5],"f13_ex_tot":s[6],"f16_tot":s[7],"bdet_viol":bv,"trips_h10":th10,"cond_f16_lo4":cf,"cond_eq14_lo4":ce,"cond_r13_r10_lo2":cr,"rch_exact_ok":rw,"rch_miss":1-rb}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in pl.get("trials",[])]},separators=(",",":")))
