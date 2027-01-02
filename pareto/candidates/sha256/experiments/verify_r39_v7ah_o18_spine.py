#!/usr/bin/env python3
"""Mirror r39_appc_v6i.c: guards, DC-8/9..9d==B_pre, vrf_g, toy discover + 16b DFS; full_search=0."""
import json,sys
M=0xffffffff
def r(x,n):return((x>>n)|(x<<(32-n)))&M
def S0(x):return r(x,2)^r(x,13)^r(x,22)
def S1(x):return r(x,6)^r(x,11)^r(x,25)
def s0(x):return r(x,7)^r(x,18)^(x>>3)
def s1(x):return r(x,17)^r(x,19)^(x>>10)
def ch(e,f,g):return g^(e&(f^g))
def mj(a,b,c):return b^((a^b)&(b^c))
CL=1<<50
K12=(0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786)
TR=dict(dw8=0x80000000,dw9=0xeeffe000,dw10=0x80000000,dw12=0xffdfd000,f9=0x06020000,ot=0x80,dt=0x08000400,pr=0x00200000,
dA=(0x80000000,0x90ebe1c0,0xfffffe01,0,0xfd400000,0x15755849,0x80000040,0x2013fe40,0xf9fe0000,0,0x80000000),
dE=(0x80000000,0xf0efdfc0,0x41cf9eae,0xaf13f9c0,0xfd400240,0xa9715014,0x18,0xe0040000,0xffffe200,0xfef7c801,0))
RO=[0xf77ffbee,0xf77ffbf2,0xf77ffbfe,0xf77ffc02,0xf77ffc0e,0xf7800bf6,0xf7800bfa,0xf7800c06,0xf7800c0a,0xf7fffbf0,0xf7fffbf4,0xf7fffc00,0xf7fffc04,0xf8000bec,0xf8000bf8,0xf8000bfc,0xf8000c08,0xf8000c0c]
def dc(c,b,a):
 if c[0]>=b or a>b-c[0]:c[0]=b;return False
 c[0]+=a;return True
def dt(c,b,a):
 d=[0];e=True
 for _ in range(a):
  if not dc(d,c,b):e=False;break
 return e,d[0]
def sr(a,w,k):
 b=(a[7]+S1(a[4])+ch(a[4],a[5],a[6])+k+w)&M;c=(S0(a[0])+mj(a[0],a[1],a[2]))&M
 return[(b+c)&M,a[0],a[1],a[2],(a[3]+b)&M,a[4],a[5],a[6]]
def fs(c,w):
 a=dict(a4=list(w[:4]),e8=list(w[4:8]),w12=list(w[8:12]),g16=w[12],g17=w[13])
 a["dw11"]=(-(s1((a["g16"]+c["dw9"])&M)-s1(a["g16"])))&M;b=list(a["a4"])
 for i in range(4):b.append((a["e8"][i]-b[i]+S0(b[i+3])+mj(b[i+3],b[i+2],b[i+1]))&M)
 L=[b[7],b[6],b[5],b[4],a["e8"][3],a["e8"][2],a["e8"][1],a["e8"][0]]
 R=[(L[j]+(c["dA"][3-j]if j<4 else c["dE"][7-j]))&M for j in range(8)]
 d=a["w12"]+[a["g16"],a["g17"]];e=[c["dw12"],0,0,0,c["dw9"],c["dw10"]]
 for i in range(6):
  L=sr(L,d[i],K12[i]);R=sr(R,(d[i]+e[i])&M,K12[i])
  if i==2:a["el14"],a["er14"]=L[4],R[4]
  elif i==3:a["al15"],a["ar15"],a["el15"],a["er15"]=L[0],R[0],L[4],R[4]
  elif i==4:a["al16"],a["ar16"],a["el16"],a["er16"]=L[0],R[0],L[4],R[4]
  elif i==5:a["a17"],a["el17"],a["er17"]=L[0],L[4],R[4];a["dx17"]=L[4]^R[4];a["de17"]=(R[4]-L[4])&M
 return a
def cr(b,a):
 if b["dw8"]!=0x80000000 or b["dw10"]!=0x80000000 or((b["dw9"]+0x11002000)&M)or((b["dw12"]+0x00203000)&M):return 8
 c=list(a["a4"])
 for i in range(4):
  u=(a["e8"][i]-c[i]+S0(c[i+3])+mj(c[i+3],c[i+2],c[i+1]))&M;c.append(u)
  x=(c[i]+(b["dA"][i-4]if i>=4 else 0))&M;v=(c[i+3]+(b["dA"][i-1]if i>=1 else 0))&M
  y=(c[i+2]+(b["dA"][i-2]if i>=2 else 0))&M;z=(c[i+1]+(b["dA"][i-3]if i>=3 else 0))&M
  if((a["e8"][i]+b["dE"][i]-x+S0(v)+mj(v,y,z))&M)!=((u+b["dA"][i])&M):return 1
 if a["dw11"]!=((-(s1((a["g16"]+b["dw9"])&M)-s1(a["g16"])))&M):return 2
 e8,l,f=a["e8"][0],a["e8"][1],a["e8"][2];g,d,e=(e8+b["dE"][0])&M,(l+b["dE"][1])&M,(f+b["dE"][2])&M
 o=(b["dE"][1]-b["dw9"]-(S1(g)-S1(e8)))&M;a4,A,s,n=a["a4"]
 p=(e8-a4+S0(n)+mj(n,s,A))&M;k=(p+b["dA"][0])&M
 if o not in(0,0x80000000)or((S0(k)-S0(p)+mj(k,n,s)-mj(p,n,s))&M)!=((b["dA"][1]-b["dE"][1])&M):return 14
 h=[i for i in range(32)if((d^l)>>i)&1];q=(b["dE"][2]-b["dw10"]-(S1(d)-S1(l)))&M
 if len(h)>16 or not any(((ch(d,g,sum(1<<h[j]for j in range(len(h))if(m>>j)&1))-ch(l,e8,sum(1<<h[j]for j in range(len(h))if(m>>j)&1)))&M)==q for m in range(1<<len(h))):return 15
 if((S1(e)-S1(f)+ch(e,d,g)-ch(f,l,e8)+a["dw11"])&M)!=b["dE"][3]:return 16
 L=[c[7],c[6],c[5],c[4],a["e8"][3],a["e8"][2],a["e8"][1],a["e8"][0]]
 R=[(L[j]+(b["dA"][3-j]if j<4 else b["dE"][7-j]))&M for j in range(8)]
 t=a["w12"]+[a["g16"],a["g17"]];w=[b["dw12"],0,0,0,b["dw9"],b["dw10"]]
 for i in range(6):
  L=sr(L,t[i],K12[i]);R=sr(R,(t[i]+w[i])&M,K12[i])
  if((R[0]-L[0])&M)!=b["dA"][4+i]or((R[4]-L[4])&M)!=b["dE"][4+i]:return 3 if i<2 else i+2
  if i==2 and(a["el14"],a["er14"])!=(L[4],R[4]):return 4
  if i==3 and(a["al15"],a["ar15"],a["el15"],a["er15"])!=(L[0],R[0],L[4],R[4]):return 5
  if i==4 and(a["al16"],a["ar16"],a["el16"],a["er16"])!=(L[0],R[0],L[4],R[4]):return 6
  if i==5 and(a["a17"],a["el17"],a["er17"],a["dx17"],a["de17"])!=(L[0],L[4],R[4],L[4]^R[4],(R[4]-L[4])&M):return 7
 return 0
def cd(b,a,c):
 f=(a["g17"]+c)&M;h=f^b["dw10"]
 if((s1(h)-s1(f))&M)!=((-b["dw12"])&M)or((s0(h)-s0(f))&M)!=((-b["dw9"])&M):return False
 d,e,g=(a["el17"]+c)&M,(a["er17"]+c)&M,(a["a17"]+c)&M
 if(d^e)!=a["dx17"]or((e-d)&M)!=a["de17"]or(g>>31)!=1:return False
 i=(b["dE"][10]-b["dA"][6])&M;j=(b["dA"][10]-i)&M
 return(((a["er14"]-a["el14"])+(S1(e)-S1(d))+(ch(e,a["er16"],a["er15"])-ch(d,a["el16"],a["el15"])))&M)==i and((mj(g,a["ar16"],a["ar15"])-mj(g,a["al16"],a["al15"]))&M)==j
def vg(c,d,e,g,m,a=18):
 if not dc(m,g,1):return False,99
 p=cr(c,d)
 if p:return False,p
 q=(c["dE"][10]-c["dA"][6])&M;t=(c["dA"][10]-q)&M
 if q!=0x7fffffc0 or t!=0x40 or len(e)!=a or any(e[i-1]>=e[i]for i in range(1,a)):return False,9
 n=[];s=[]
 for b in e:
  for k in range(4):
   l=(b+(c["ot"]if k&1 else 0)+(c["dt"]if k&2 else 0))&M;o=(l-c["pr"])&M
   if not dc(m,g,2):return False,99
   if not cd(c,d,l)or not cd(c,d,o):return False,10
   n+=[l,o];s+=[s1((d["g17"]+l)&M),s1((d["g17"]+o)&M)]
 for f,h in((n,11),(s,12)):
  for i in range(len(f)):
   for j in range(i+1,len(f)):
    if not dc(m,g,1):return False,99
    if f[i]==f[j]:return False,h
 if c["f9"]!=0x06020000 or len(n)!=8*a or d["el17"]==d["er17"]or d["dx17"]!=(d["el17"]^d["er17"]):return False,13
 return True,0
def ok(a,c,b):
 return all(cd(a,c,(b+(a["ot"]if k&1 else 0)+(a["dt"]if k&2 else 0))&M)and cd(a,c,(b+(a["ot"]if k&1 else 0)+(a["dt"]if k&2 else 0)-a["pr"])&M)for k in range(4))
def di(k,f,g,m,n,h,d=18):
 c=list(f);j=[0]
 for _ in range(g):
  if not dc(j,h,1):return False,j[0],None,[]
  l=fs(k,c)
  if cr(k,l)==0:
   a=[]
   for i in range(n):
    if not dc(j,h,1):return False,j[0],None,[]
    b=(m+i)&M
    if cd(k,l,b)and ok(k,l,b):a.append(b)
   if len(a)==d:
    o,_=vg(k,l,a,h,j,d)
    if o:return True,j[0],l,a
  e=13
  while True:
   c[e]=(c[e]+1)&M
   if c[e]!=0 or e==0:break
   e-=1
 return False,j[0],None,[]
def df(g,m,w):
 a=fs(g,list(m)+[0]);e,f,x=a["el17"],a["er17"],a["a17"];k=0x1084801;a["dx17"]=k
 o,y,p=(-g["dw12"])&M,(-g["dw9"])&M,g["dw10"];n=[(0,w,0,0)];d=[];t=0
 while n:
  b,c,q,s=n.pop();t+=1
  if b==16:
   u=True
   for l in range(16,31):
    h=(c>>l)&1;i=((e>>l)&1)+h+q;j=((f>>l)&1)+h+s
    if((i^j)&1)!=((k>>l)&1):u=False;break
    q,s=i>>1,j>>1
   if not u:continue
   v=c^p
   if((s1(v)-s1(c))&M)!=o or((s0(v)-s0(c))&M)!=y:continue
   if(((e+c)^(f+c))&M)!=k or(((x+c)>>31)&1)!=1:continue
   if cd(g,a,c)and ok(g,a,c):d.append(c)
   continue
  z,A,B=(e>>b)&1,(f>>b)&1,(k>>b)&1
  for h in(0,1):
   i=z+h+q;j=A+h+s
   if((i^j)&1)==B:n.append((b+1,c|(h<<b),i>>1,j>>1))
 d.sort();return d,t,a
def prg(a):
 b=(a[0]+a[3])&M;t=(a[1]<<9)&M;a[2]^=a[0];a[3]^=a[1];a[1]^=a[2];a[0]^=a[3];a[2]^=t;a[3]=((a[3]<<11)|(a[3]>>21))&M;return b
def c_r8(b,a):
 e8=[]
 for i in range(4):
  c=(a[i+4]+a[i]-S0(a[i+3])-mj(a[i+3],a[i+2],a[i+1]))&M;e8.append(c)
  d,e,f=[(a[i+j]+(b["dA"][i-4+j]if i>=4-j else 0))&M for j in(3,2,1)]
  if((c+b["dE"][i]-a[i]+S0(d)+mj(d,e,f))&M)!=((a[i+4]+b["dA"][i])&M):return None
 return e8
def dv6d(e,f,c):
 d=0;a=[]
 for b in range(16):
  g=[K12[b%6]^(b+1),K12[(b+1)%6]^((b+1)<<8),K12[(b+2)%6]^((b+1)<<16),K12[(b+3)%6]^((b+1)<<24)]
  for _ in range(8):prg(g)
  h=[0]
  for j in range(c):
   if not dc(h,f,1):break
   i=[prg(g)for _ in range(8)];e8=c_r8(e,i)
   if j==0:a.append(tuple(i))
   if e8 is None:continue
   k=fs(e,i[:4]+e8+[prg(g)for _ in range(6)])
   if cr(e,k)==0:return True,d+h[0],k,[],a
  d+=h[0]
 return False,d,None,[],a
def main():
 o=json.loads(sys.stdin.read())
 assert dt(CL,1<<49,2)==(True,CL)and dt(CL,(1<<49)+1,2)==(False,CL)and dt(CL,(1<<64)-1,1)==(False,CL)
 q,E,_,_=di(TR,[0]*14,256,0xf77ffbee,64,256);assert(not q)and E==256
 s,G,_,_,h=dv6d(TR,16,4);assert(not s)and G==64 and len(set(h))==16 and all(all(x!=0 for x in v)for v in h)
 c=[0x5388f6c6,0x569d0bea,0x9835a0f0,0x5e2db960,0x8a4d80cb,0x479a59f1,0xb8105c51,0x5b55a100,0xfe24c323,0x992ddd74,0xe0f43016,0x538d83d9,0x7d7caace,0x3b283423]
 u,H,_,_=di(TR,c[:13]+[c[13]-3],10,0xf77ffbee,32,20);assert(not u)and H==20
 w,_,y,n=di(TR,c[:13]+[c[13]-3],10,0xf77ffbe0,256,CL,5);assert w and[(x+y["g17"])&M for x in n]==[(x+c[13])&M for x in RO[:5]]
 k,I,z=df(TR,c[:13],(c[13]+RO[0])&0xffff0000)
 assert len(k)==9 and I==26625 and[(x-k[0])&M for x in k]==[(x-RO[0])&M for x in RO[:9]]
 assert vg(TR,fs(TR,c[:13]+[k[0]]),[(x-k[0])&M for x in k],CL,[0],9)==(True,0)
 a=fs(TR,c);assert a["dw11"]==0xebfbc9a8 and vg(TR,a,RO,CL,[0])==(True,0)
 e=[(dict(TR,dE=(TR["dE"][0]^1,)+TR["dE"][1:]),a,RO,CL,1),(TR,dict(a,dw11=a["dw11"]^1),RO,CL,2),(TR,dict(a,w12=[a["w12"][0]^1]+a["w12"][1:]),RO,CL,3),(TR,dict(a,el14=a["el14"]^1),RO,CL,4),(TR,dict(a,al15=a["al15"]^1),RO,CL,5),(TR,dict(a,ar16=a["ar16"]^1),RO,CL,6),(TR,dict(a,el17=a["el17"]^1),RO,CL,7),(dict(TR,dw9=TR["dw9"]^1),a,RO,CL,8),(TR,a,[RO[0],RO[0]]+RO[2:],CL,9),(TR,a,[RO[0]^1]+RO[1:],CL,10),(dict(TR,f9=TR["f9"]^1),a,RO,CL,13),(TR,a,RO,10,99)]
 for J,K,L,Mx,N in e:assert vg(J,K,L,Mx,[0])==(False,N)
 A,_,_,_=di(TR,c[:13]+[c[13]],1,0xf77ffbe0,256,CL)
 f=[x for x in range(RO[0]-4,RO[0]+9)if ok(TR,a,x)]
 assert f==[RO[0],RO[1]]and(not A)
 C=[0xe0355a76,0xd6db5bcb,0x903588f0,0x5e2db960,0x9ef9f47b,0xc7d8c1d2,0xb0104451,0x5b55a100,0x717a6792,0x20ef8593,0xe8f44816,0x538d83d9,0x7d7caace,0x06e8f02d]
 s0=[0xcf8906d6,0x569d0bea,0x9835a0f0,0x5e2db960,0x064d90db,0x479a59f1,0xb8105c51,0x5b55a100,0x8224b313,0x992ddd74,0xe0f43016,0x538d83d9,0x7d7caace,0x32a83011]
 assert vg(TR,fs(TR,C),RO,CL,[0])==(False,14)and vg(TR,fs(TR,s0),[(x-RO[0])&M for x in RO],CL,[0])==(True,0)and sum(s0[i]==c[i]for i in range(13))==10
 b=818912;j=87278+935521+24576+1024;assert j==1048399 and j<=(1<<20)and b<=(1<<15)*32
 B=lambda O,P,Q,R:O<=64 and P<=33554432 and Q<=(1<<44)and R<=(1<<46)
 assert B(64,33554432,1<<44,1<<46)and not any(B(*x)for x in[(65,1,1,1),(1,33554433,1,1),(1,1,(1<<44)+1,1),(1,1,1,(1<<46)+1)])
 d=18014398518919168*(100821131+4*314+4*253+4*6137+10*256+4*768)+16888498621526272*314
 l=64*3247372*((1<<46)+(1<<44))+4920872868+1051827493+64*113830322
 m=4608*385736866177;g=4608*(3*385736866177+111)*(5952+125195+314+127)
 assert d==1816821867153864463751680 and l==18281079161429985761609 and m==1777475479343616 and g==701683330194908909568
 assert d+l+m+g+6092469346103210+121700395919013==1835804637637134579788696
 p={"cap_formula_ok":1,"full_search_executed":0,"octets":18,"unique_targets":144,"vrf_g_neg_ctrl":len(e),"d_chg_sat_ok":1,"blind_exhaust_ok":1,"s29_rej_fc14":1,"s0_match10":10,"bracket_hits":len(f),"appc_bytes":b,"peak_ram_b":j,"adv_raw_b":1024,"toy_disc_oct":len(n),"dfs_p2b_oct":len(k),"dfs_p2b_targets":len(k)*8}
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":t["trial"],"message_a_hex":None,"message_b_hex":None,"observations":p}for t in o["trials"]]},sort_keys=True,separators=(",",":"))+"\n")
if __name__=="__main__":main()
