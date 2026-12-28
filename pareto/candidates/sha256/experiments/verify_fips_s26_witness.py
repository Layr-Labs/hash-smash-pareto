import hashlib as _a,json,struct as _b,sys;I=int;H=range;J=tuple;M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;W6=0x9ED25B84;PD=(D,)+14*(0,)+(0x400,);Y=lambda h:_b.unpack(f">{len(h)//8}I",bytes.fromhex(h));P=[p for p in H(2,175)if all(p%d for d in H(2,p))];IV=J(I(p**.5%1*(1<<32))for p in P[:8]);K=J(I(p**(1/3)%1*(1<<32))for p in P);ML,MR,SL,SR=Y("f834226021955b932e98c415a7ef0a47a1004f89336e04dd463ad6c44f95310fa2ae75bf8b6c26306cc2c8cb1dbb434ef69f1c2d4ede3148ea045ba53f397eab"),Y("f834226021955b932e98c415a7ef0a4724041109336e04dd6c9ec2cbfed8efb07045574ecb6daa6f78c682631d9b734ef894ba59cbda6fc8f4065ba52e395eab"),Y("aa1f6ec0b77d36cb526bdcc130bf25dc29775b9e9435dee83aae236467f1158e"),Y("aa1f6ec0b77d36cb707fde81b0bf25dc29775b9e943dfce81aaa2164e7f1178e");O=lambda x,n:((x>>n)|(x<<(32-n)))&M;s0=lambda x:O(x,7)^O(x,18)^(x>>3);S=lambda x:O(x,17)^O(x,19)^(x>>10);S0=lambda x:O(x,2)^O(x,13)^O(x,22);S1=lambda x:O(x,6)^O(x,11)^O(x,25);ch=lambda e,f,g:(e&f)^((~e&M)&g);Z=lambda a,b,c:(a&b)^(a&c)^(b&c)
def Q(s,w,r):a,b,c,d,e,f,g,h=s;i=(h+S1(e)+ch(e,f,g)+K[r]+w)&M;j=(S0(a)+Z(a,b,c))&M;return((i+j)&M,a,b,c,(d+i)&M,e,f,g)
def sb(s,w,r):h,a,b,c,i,e,f,g=s;d=(h-S0(a)-Z(a,b,c))&M;return(a,b,c,(i-d)&M,e,f,g,(d-S1(e)-ch(e,f,g)-K[r]-w)&M)
def T(m):
 W=list(m)
 for t in H(16,40):W.append((S(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def X(a,b):
 W=T(b);s=a
 for r in H(40):s=Q(s,W[r],r)
 return J((a[i]+s[i])&M for i in H(8))
def V(x):x=(x+0x9E3779B97F4A7C15)&N;x=((x^(x>>30))*0xBF58476D1CE4E5B9)&N;x=((x^(x>>27))*0x94D049BB133111EB)&N;return(x^(x>>31))&N
def rd(F,t,E):
 k=F^0x56364954454D3631;w={}
 for i in H(4):
  k=V(k);o=((k&3)<<2)|i;m=[]
  for _ in H(4):k=V(k);m.append(k&M)
  w[o]=J(m)
 l=[]
 for _ in H(15):k=V(k);l.append(k&M)
 k=V(k);G=k&M;u=IV
 for r in H(15):u=Q(u,l[r],r)
 C=(1<<t)-1;q=p=0
 for j in H(E):
  p+=1;x=(G+j)&M;W=T(l+[x]);s=u
  for r in H(15,40):s=Q(s,W[r],r)
  n=J((IV[i]+s[i])&M for i in H(8));o=n[0]&15
  if o in w:
   q+=1;a,b,c,d,e,f,g,h=n;y=[];m=w[o]
   for r in H(4):B=(S0(a)+Z(a,b,c))&M;v=(m[3-r]-B)&M;y.append((v-h-S1(e)-ch(e,f,g)-K[r])&M);a,b,c,d,e,f,g,h=(v+B)&M,a,b,c,(d+v)&M,e,f,g
   z,A=J(y)+ML[4:],J(y)+MR[4:]
   if((X(X(n,z),PD)[7]^X(X(n,A),PD)[7])&C)==0:return _b.pack(">32I",*l,x,*z).hex(),_b.pack(">32I",*l,x,*A).hex(),{"reduced_mask_bits":t,"p2_draws":p,"p2_prefix_hits":q,"backsolve_s4_ok":I((a,b,c,d)==m),"mask_hit_ok":1}
 return None,None,{"reduced_mask_bits":t,"p2_draws":p,"p2_prefix_hits":q,"backsolve_s4_ok":0,"mask_hit_ok":0}
cp=lambda L,R:I(L[:4]==R[:4]and L[5]==R[5]and L[16]==W6 and((R[16]-L[16])&M,(R[25]-L[25])&M)==(D,D)and L[17:25]==R[17:25])
def U():
 q=json.loads(sys.stdin.read());f=q.get("event",{});m=8
 if isinstance(f,dict)and f.get("kind")=="digest-xor-mask":n=I(f["mask_hex"],16);m=bin(n).count("1")if n else 8
 e=T(ML);x=(S((e[25]+D)&M)-S(e[25]))&M;o=[]
 for it in q.get("trials",[]):
  i=I(it["trial"])
  if i==0:
   a=e;b=T(MR);B=I(cp(a,b)and a[26:40]==b[26:40]);L=sb(SL,a[16],16);R=sb(SR,b[16],16);A=I(Q(L,a[16],16)==SL and Q(R,b[16],16)==SR);u=t=s=0
   for r in H(16,40):
    if r==18:u=I(((L[0]-R[0])&M)==D and L[4]==R[4])
    if r==25:t=I(J((L[j]-R[j])&M for j in H(8))==(0,0,0,0,0,0,0,D))
    L=Q(L,a[r],r);R=Q(R,b[r],r)
    if r==25:s=I(L==R)
   h={"fips_sched_dw_ok":B,"s16_backsolve_ok":A,"s18_r17_det_ok":u,"s25_only_h_msb":t,"s26_r25_cancel_eq":s,"s40_quiet_tail_eq":I(L==R)}
  else:w,C,E=_b.unpack_from("<3I",_a.sha256(f"{it['seed']}:{i}".encode()).digest(),0);c=list(ML);d=list(MR);c[1]=d[1]=w;c[2]=d[2]=C;c[3]=d[3]=E;c[0]=d[0]=(W6-S(c[14])-c[9]-s0(w))&M;a=T(c);b=T(d);p=cp(a,b);v=I(a[26:40]==b[26:40]);l=I(((S((a[25]+D)&M)-S(a[25]))&M)==x);h={"prefix_dw_0_25_ok":p,"in_f25":l,"tail_26_39_ok":v,"f25_iff_tail_ok":I(p and v==l)}
  k=I.from_bytes(_a.sha256(bytes.fromhex(it["seed"])).digest()[:8],"big");y,g,z=rd(k,m,1536 if i==0 else(384 if i<16 else 16));h.update(z);o.append({"trial":i,"message_a_hex":y,"message_b_hex":g,"observations":h})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":o},separators=(",",":"))+"\n")
U()
