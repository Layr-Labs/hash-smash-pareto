import base64,hashlib,json,struct,sys,zlib
M=0xFFFFFFFF;D=0x80000000;N=(1<<64)-1
P=[p for p in range(2,175) if all(p%d for d in range(2,p))]
IV=tuple(int(p**.5%1*(1<<32)) for p in P[:8]);K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
RCA,RCE,RW16,W15,W14=0xB4D133C,0x8AA5001A,0x9ED25B84,0x1F3FF5E3,0xC55E8033
D15,D14,D13,D12,D11,D10,D9,D4=0xEEFFE000,0x5FE0000,0x803BC080,0xFF17F0A2,0xFFE03000,0xF3FBBA58,0x400181BF,0x7FC43F80
CXA,M19,A1,A2,M20,E1,E2,ME19,DE18=0xA2140240,0x22140240,0x2000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
CGM=0x831490;A16,E16=(RCA+RW16)&M,(RCE+RW16)&M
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
def mk(u):
 A15=(u[0]&~CXA&M)|CXA;db=u[1]&~M19&M;gb=u[2]&~M20&M;hb=u[3]&~ME19&M
 return (A16,A15,db|A1,u[5],E16,gb|E1,hb|ME19,(u[4]+DE18)&M),(A16,A15,db|A2,u[5]^D,E16,gb|E2,hb,u[4])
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
 bt=lambda m:round((2160000000.0-m)**2/(2*(bp*m+bp*(2160000000.0-m)/3)),3)
 return gok,f15ok,wok,bp,xr5,bt(863451082.8225005),bt(1.5*863451082.8225005),bt(2.0*863451082.8225005)
def main():
 req=json.loads(sys.stdin.read());out=[]
 for it in req["trials"]:
  idx=it["trial"];hok,cok,flok=chk(it["seed"])
  if idx==0:
   s7=v7();fok=pf25();gok,f15ok,wok,bp,xr5,b1,b15,b2=v13c()
   obs={"hoist_ok":hok,"core17_ok":cok,"f25_linear_law_ok":flok,"sched7_fips40_ok":s7,"f25_partition_ok":fok,"f12_gray32_ok":gok,"f15_gray131k_ok":f15ok,"w46_full32_ok":wok,"b_prime_max":bp,"r5_dfs_max_it":xr5,"bern_tr_1x":b1,"bern_tr_15x":b15,"bern_tr_2x":b2,"all_kat_ok":int(hok==1 and cok==1 and flok==1 and s7==7 and fok==1 and gok==1 and f15ok==1 and wok==4 and bp==2197754 and xr5==806502653 and b1>=290.0 and b15>=100.0 and b2>=22.0)}
  else:
   obs={"hoist_ok":hok,"core17_ok":cok,"f25_linear_law_ok":flok}
  out.append({"trial":idx,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
