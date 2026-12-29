import hashlib as H,json as J,struct as S,sys
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000
DW17,DW16,DW15,DW14,DW13,DW12,DW6=0x11002000,0xf9fe0000,0x80cc4280,0x1f380f62,0xffdfd000,0x0bfbb998,0x7eabbe80
W18=0xD2221AE6;W17=0x888C82C3;RCA=0xEC5CD88C;RCE=0xD335BA54;A18=(RCA+W18)&M32;E18=(RCE+W18)&M32
W16_0,W15_0=0xcc770e99,0x404440b0
W14T=(0x90437318,0xff97810,0x8f437c18,0x10f97710,0x10427770,0x8ff87c78,0xf427870,0x90f87378)
DW7_PS=(0x04000000,0xfc000000);W7_WS=(0x0a3e94da,0x0deefe99);T7=0x0087ff00
B21_16=(0x00200011,2,4,8,32,0x00800040,128,0x20100100,512,0x80004400,2048,0x00011000,0x10002000,0x8000,0x40000,0x80000,0x100000,0x400000,0x01000000,0x04000000,0x40000000)
B13_15=(1,2,4,8,64,0x2a000400,0x00801000,8192,0x10000,0x20000,0x200000,0x88000000,0x10000000)
B5_14=(0x00020801,0x40060204,0x80,0x00860000,0x00440000)
IMG13=(0xFFDFD000,0xFFE05000)
_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))]
K42=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M32
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M32;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M32
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M32;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M32
d0a=lambda w,d:(s0((w+d)&M32)-s0(w))&M32;d1a=lambda w,d:(s1((w+d)&M32)-s1(w))&M32
CH=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;MJ=lambda a,b,c:((a&(b|c))|(b&c))&M32
KW=((K42[18]+W18&M32,K42[18]+W18+B31&M32),(K42[17]+W17&M32,K42[17]+W17+DW17&M32))
def _ctz(v):
 c=0
 while not(v&1):v>>=1;c+=1
 return c
V16={_ctz(v):v for v in B21_16};V15={_ctz(v):v for v in B13_15};AB=sorted(set(V16)|set(V15))
TR=[(bf,0 if(bf in V15 and bf in V16)else 1 if bf in V15 else 2,V15.get(bf,0),V16.get(bf,0),tuple(range(bf+1,AB[i+1]if i+1<len(AB)else 32)),i+1 if i+1<len(AB)else-1)for i,bf in enumerate(AB)]
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64
 return st,z^(z>>31)
def sc(raw,fm,fv):
 o,p,fr=fv,0,~fm&M32
 for b in range(32):
  if fr>>b&1:o|=(raw>>p&1)<<b;p+=1
 return o
def mk(u):
 a7,db,g,h,e5,a5=u
 A=[[a7,db|0x2000040,a5],[a7,db|0x20140200,a5^B31]];E=[[g|0x00800280,h|0x20040200,e5+0x7FFFFE00&M32],[g|0x00882080,h,e5]];T=[[],[]]
 for k in 0,1:
  a,e,t=A[k],E[k],T[k]
  for r in range(7):
   tr=(A18 if r==0 else a[r-1])-S0(a[r])-MJ(a[r],a[r+1],a[r+2])&M32;t.append(tr)
   if r<6:a.append((E18 if r==0 else e[r-1])-tr&M32)
   if r<2:e.append(tr-S1(e[r])-CH(e[r],e[r+1],e[r+2])-KW[r][k]&M32)
 cE=[T[k][2]-S1(E[k][2])-CH(E[k][2],E[k][3],E[k][4])-K42[16]-DW16*k&M32 for k in(0,1)]
 T2=[A[k][7]-S0(A[k][8])&M32 for k in(0,1)];C2=[T[k][4]-S1(E[k][4])-K42[14]&M32 for k in(0,1)]
 E3=[T[k][3]-S1(E[k][3])-(E[k][3]&E[k][4])-K42[15]-DW15*k&M32 for k in(0,1)]
 T3=[A[k][6]-S0(A[k][7])-(A[k][7]&A[k][8])&M32 for k in(0,1)]
 return cE[0],cE[1],cE[0]-T[0][6]&M32,cE[1]-T[1][6]&M32,E3[0],E3[1],~E[0][3]&M32,~E[1][3]&M32,T3[0],T3[1],A[0][7]^A[0][8],A[1][7]^A[1][8],A[0][8],A[1][8],E[0][4],E[1][4],DW6-C2[1]+C2[0]+DW14+T2[1]-T2[0]&M32
def ev(o,w5,w6):
 xL,xR,yL,yR=[o[i]-w6&M32 for i in range(4)];bL,bR,tL,tR=o[4]-(o[6]&xL)&M32,o[5]-(o[7]&xR)&M32,o[8]-(o[10]&yL)&M32,o[9]-(o[11]&yR)&M32
 return MJ(o[13],yR,bR-tR-w5)-MJ(o[12],yL,bL-tL-w5)+CH(o[14],xL,bL-w5)-CH(o[15],xR,bR-w5)-o[16]&M32
def run_eq17(o):
 hits=0
 def go(c5,c6,ex,nx):
  nonlocal hits;e=ev(o,c5,c6)
  for b in ex:
   if e>>b&1:return
  if nx<0:hits+=1
  else:dfs(nx,c5,c6)
 def dfs(ni,w5,w6):
  bf,k,v5,v6,ex,nx=TR[ni]
  if k==0:
   c6=w6^v6 if(w6>>bf&1)else w6;c50=w5^v5 if(w5>>bf&1)else w5
   for _ in 0,1:
    c5=c50
    for _ in 0,1:
     if(ev(o,c5,c6)>>bf&1)==0:go(c5,c6,ex,nx)
     c5^=v5
    c6^=v6
  elif k==1:
   c5=w5^v5 if(w5>>bf&1)else w5
   for _ in 0,1:
    if(ev(o,c5,w6)>>bf&1)==0:go(c5,w6,ex,nx)
    c5^=v5
  else:
   c6=w6^v6 if(w6>>bf&1)else w6
   for _ in 0,1:
    pr=(bf==19 and(((c6>>19)^(c6>>10))&1))or(bf==26 and(((c6>>16)^(c6>>23)^(c6>>24)^(c6>>26))&1))
    if not pr and(ev(o,w5,c6)>>bf&1)==0:go(w5,c6,ex,nx)
    c6^=v6
 dfs(0,W15_0,W16_0);return hits
def rt(sb,ti):
 st=int.from_bytes(H.sha256(sb+b"H4-r42-t8"+S.pack(">I",ti)).digest()[:8],"big")
 nc=256 if ti==0 else 16;n_eq=0;dw11_ok=1;dw11s=set();yh=0;ny=256 if ti==0 else 64
 for _ in range(nc):
  st,z3=r64(st);idx=z3&((1<<42)-1);fi=(idx>>39)&7;w16,w15,w14=W16_0,W15_0,W14T[fi]
  wx=(0x22800000 if fi&4 else 0)^(0x80000800 if fi&2 else 0)^(0xa4000000 if fi&1 else 0);w15^=wx
  for k in range(21):
   if(idx>>k)&1:w16^=B21_16[k]
  for k in range(13):
   if(idx>>(21+k))&1:w15^=B13_15[k]
  for k in range(5):
   if(idx>>(34+k))&1:w14^=B5_14[k]
  d14=(-d0a(W15_0^wx,DW15))&M32;d11=(B31-d1a(w16,DW16))&M32;dw11s.add(d11)
  ok=int(((d0a(w16,DW16)+DW15)&M32)==0 and((d1a(w16,DW16)+d11)&M32)==B31 and((d0a(w15,DW15)+d14)&M32)==0 and((-(d0a(w14,d14)+DW13))&M32)in IMG13)
  n_eq+=ok;dw11_ok&=int(((d1a(w16,DW16)+d11)&M32)==B31)
 for _ in range(ny):
  st,zw=r64(st);w12=zw&M32;d11=(B31-d1a(W16_0,DW16))&M32
  if((d0a(w12,DW12)+d11)&0x7F)==0:yh+=1
 no=16 if ti==0 else 1;eql=[]
 for _ in range(no):
  st,z0=r64(st);st,z1=r64(st);st,z2=r64(st)
  u=(sc(z0&M32,0xFABD16D5,0xB29C02C0),sc((z0>>32)&M32,0x22140240,0),sc(z1&M32,0x50A93694,0),sc((z1>>32)&M32,0x20040200,0),sc(z2&M32,0x40000200,0x40000200),(z2>>32)&M32)
  eql.append(run_eq17(mk(u)))
 eh=sum(eql);nt=len(eql);w7_ok=int(all(d0a(w,d)==T7 for w,d in zip(W7_WS,DW7_PS)))
 return{"cube_tested":nc,"cube_valid":n_eq,"dw11_classes":len(dw11s),"dw11_dyn_ok":dw11_ok,"w7_2p_valid":w7_ok,"w12_lo7_hits":yh,"w12_lo7_probes":ny,"b21_dfs_outers":nt,"b21_eq17_hits":eh,"b21_eq17_mean":round(eh/float(nt),4),"b21_nodes":len(TR),"h4_chain_ok":int(n_eq==nc and dw11_ok and w7_ok and len(TR)==26)}
def main():
 trs=J.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in trs]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
