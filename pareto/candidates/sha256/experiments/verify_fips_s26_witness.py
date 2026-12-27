import hashlib,json,struct,sys
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;W6=0x9ED25B84;PD=(D,)+14*(0,)+(0x400,)
_u=lambda h:struct.unpack(f">{len(h)//8}I",bytes.fromhex(h))
P=[p for p in range(2,175)if all(p%d for d in range(2,p))]
IV=tuple(int(p**.5%1*(1<<32))for p in P[:8]);K=tuple(int(p**(1/3)%1*(1<<32))for p in P)
ML,MR,SL,SR=_u("f834226021955b932e98c415a7ef0a47a1004f89336e04dd463ad6c44f95310fa2ae75bf8b6c26306cc2c8cb1dbb434ef69f1c2d4ede3148ea045ba53f397eab"),_u("f834226021955b932e98c415a7ef0a4724041109336e04dd6c9ec2cbfed8efb07045574ecb6daa6f78c682631d9b734ef894ba59cbda6fc8f4065ba52e395eab"),_u("aa1f6ec0b77d36cb526bdcc130bf25dc29775b9e9435dee83aae236467f1158e"),_u("aa1f6ec0b77d36cb707fde81b0bf25dc29775b9e943dfce81aaa2164e7f1178e")
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);ch=lambda e,f,g:(e&f)^((~e&M)&g);mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
def sf(s,w,r):a,b,c,d,e,f,g,h=s;i=(h+S1(e)+ch(e,f,g)+K[r]+w)&M;j=(S0(a)+mj(a,b,c))&M;return((i+j)&M,a,b,c,(d+i)&M,e,f,g)
def sb(s,w,r):h,a,b,c,i,e,f,g=s;d=(h-S0(a)-mj(a,b,c))&M;return(a,b,c,(i-d)&M,e,f,g,(d-S1(e)-ch(e,f,g)-K[r]-w)&M)
def ex(m):
 W=list(m)
 for t in range(16,40):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def c4(a,b):
 W=ex(b);s=a
 for r in range(40):s=sf(s,W[r],r)
 return tuple((a[i]+s[i])&M for i in range(8))
def sm(x):x=(x+0x9E3779B97F4A7C15)&N;x=((x^(x>>30))*0xBF58476D1CE4E5B9)&N;x=((x^(x>>27))*0x94D049BB133111EB)&N;return(x^(x>>31))&N
def rd(F,t,E):
 k=F^0x56364954454D3631;w={}
 for i in range(4):
  k=sm(k);o=((k&3)<<2)|i;m=[]
  for _ in range(4):k=sm(k);m.append(k&M)
  w[o]=tuple(m)
 l=[]
 for _ in range(15):k=sm(k);l.append(k&M)
 k=sm(k);G=k&M;u=IV
 for r in range(15):u=sf(u,l[r],r)
 C=(1<<t)-1;q=p=0
 for j in range(E):
  p+=1;x=(G+j)&M;W=ex(l+[x]);s=u
  for r in range(15,40):s=sf(s,W[r],r)
  n=tuple((IV[i]+s[i])&M for i in range(8));o=n[0]&15
  if o in w:
   q+=1;a,b,c,d,e,f,g,h=n;y=[];m=w[o]
   for r in range(4):B=(S0(a)+mj(a,b,c))&M;v=(m[3-r]-B)&M;y.append((v-h-S1(e)-ch(e,f,g)-K[r])&M);a,b,c,d,e,f,g,h=(v+B)&M,a,b,c,(d+v)&M,e,f,g
   z,A=tuple(y)+ML[4:],tuple(y)+MR[4:]
   if((c4(c4(n,z),PD)[7]^c4(c4(n,A),PD)[7])&C)==0:return struct.pack(">32I",*l,x,*z).hex(),struct.pack(">32I",*l,x,*A).hex(),{"reduced_mask_bits":t,"p2_draws":p,"p2_prefix_hits":q,"backsolve_s4_ok":int((a,b,c,d)==m),"mask_hit_ok":1}
 return None,None,{"reduced_mask_bits":t,"p2_draws":p,"p2_prefix_hits":q,"backsolve_s4_ok":0,"mask_hit_ok":0}
cp=lambda L,R:int(L[:4]==R[:4]and L[5]==R[5]and L[16]==W6 and((R[16]-L[16])&M,(R[25]-L[25])&M)==(D,D)and L[17:25]==R[17:25])
def main():
 q=json.loads(sys.stdin.read());f=q.get("event",{});m=8
 if isinstance(f,dict)and f.get("kind")=="digest-xor-mask":n=int(f["mask_hex"],16);m=bin(n).count("1")if n else 8
 e=ex(ML);x=(s1((e[25]+D)&M)-s1(e[25]))&M;o=[]
 for it in q.get("trials",[]):
  i=int(it["trial"])
  if i==0:
   a=e;b=ex(MR);B=int(cp(a,b)and a[26:40]==b[26:40]);L=sb(SL,a[16],16);R=sb(SR,b[16],16)
   A=int(sf(L,a[16],16)==SL and sf(R,b[16],16)==SR);u=t=s=0
   for r in range(16,40):
    if r==18:u=int(((L[0]-R[0])&M)==D and L[4]==R[4])
    if r==25:t=int(tuple((L[j]-R[j])&M for j in range(8))==(0,0,0,0,0,0,0,D))
    L=sf(L,a[r],r);R=sf(R,b[r],r)
    if r==25:s=int(L==R)
   h={"fips_sched_dw_ok":B,"s16_backsolve_ok":A,"s18_r17_det_ok":u,"s25_only_h_msb":t,"s26_r25_cancel_eq":s,"s40_quiet_tail_eq":int(L==R)}
  else:
   w,C,E=struct.unpack_from("<3I",hashlib.sha256(f"{it['seed']}:{i}".encode()).digest(),0)
   c=list(ML);d=list(MR);c[1]=d[1]=w;c[2]=d[2]=C;c[3]=d[3]=E;c[0]=d[0]=(W6-s1(c[14])-c[9]-s0(w))&M
   a=ex(c);b=ex(d);p=cp(a,b);v=int(a[26:40]==b[26:40]);l=int(((s1((a[25]+D)&M)-s1(a[25]))&M)==x)
   h={"prefix_dw_0_25_ok":p,"in_f25":l,"tail_26_39_ok":v,"f25_iff_tail_ok":int(p and v==l)}
  k=int.from_bytes(hashlib.sha256(bytes.fromhex(it["seed"])).digest()[:8],"big")
  y,g,z=rd(k,m,1536 if i==0 else(384 if i<16 else 16));h.update(z)
  o.append({"trial":i,"message_a_hex":y,"message_b_hex":g,"observations":h})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":o},separators=(",",":"))+"\n")
main()
