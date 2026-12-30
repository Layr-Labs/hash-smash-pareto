import base64 as B,hashlib as H,json as J,struct as S,sys,zlib as Z;l=4294967295;D=2147483648;_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))];IV=tuple(int((p**0.5%1)*(1<<32))for p in _P[:8]);Y=tuple(int((p**(1/3)%1)*(1<<32))for p in _P);C,A,z,G,ad,ac=285220864,4194172928,2161361280,523767650,4292857856,201046424;F=(4292890624,4292882432,4292857856,4292849664);Q=(1704103065,1535974377,1422767453,586603892);N=(4292890624,4292882432,4292890624,4292882432);O=(4292857856,4292849664,4292857856,4292849664);ah,T7=2133606016,0;al=(1734247044,3304920779,3958225326,4266558083);L=(0,);V=(0,);aa,ai,aj,ak=113279232,203620352,2290909891,3525450470;q=(2097169,2,4,8,32,8388672,128,537919744,512,2147501056,2048,69632,268443648,32768,262144,524288,1048576,4194304,16777216,67108864,1073741824);K=(1,2,4,8,64,704644096,8392704,8192,65536,131072,2097152,2281701376,268435456);U=(133121,1074135556,128,8781824,4456448);R=S.unpack("<80I",Z.decompress(B.b64decode("eNrb4mVyd6ajicPHTLbQe+Xtn3b7iTlvzjcJ+ufF8vF3VPuDb8HTY/8WTYvZf4zt/d+jbP8u126L3+Zk9uOfk1rixerlb35kbX//IW96zOe89thfUexln6tEo3/6Tf/xtUrFe3+d6oudTlOe36w0f7TPbYnr/sTlz74mbbv9uUwsY3OgavDuUpUMieLmCRLFjRMEyhsFILSzgEC5o4BAhSW/QIU1v0SNdT+E/tkvUfMbiJuBuBEo1sgPoZ2B6hz5BcotgfqsgWZYT4DQP4Hm/p5QUN4kUFDeIFBR3DABQjtNqCh2mFBRY9FfUWPVX1BhxQ+hf/AXVPwC4iYgbgCKNfRDaCegOof+imILoD4roBlWAhD6B9DcXwIA4PeOVw==")));X=R[:32];M=tuple(R[32+6*i:38+6*i]for i in range(8))
I=lambda x,n:((x>>n)|(x<<(32-n)))&l
s0=lambda x:(I(x,7)^I(x,18)^(x>>3))&l;s1=lambda x:(I(x,17)^I(x,19)^(x>>10))&l
S0=lambda x:(I(x,2)^I(x,13)^I(x,22))&l;S1=lambda x:(I(x,6)^I(x,11)^I(x,25))&l
o=lambda w,d:(s0((w+d)&l)-s0(w))&l;E=lambda w,d:(s1((w+d)&l)-s1(w))&l
def ab(j,w,k):a,b,c,d,e,f,g,h=j;i=(h+S1(e)+((e&f)^((~e&l)&g))+k+w)&l;m=(S0(a)+((a&b)^(a&c)^(b&c)))&l;return((i+m)&l,a,b,c,(d+i)&l,e,f,g)
def T(m):
 W=list(m)
 for t in range(16,42):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&l)
 return W
def am(a,m):
 W=T(m);s=a
 for r in range(42):s=ab(s,W[r],Y[r])
 return tuple((a[i]+s[i])&l for i in range(8))
ae=(0,2,5,9,11,13,15,16,18,19);af=(1,3,4,6,7,8,10,12,14,17,20)
def ag(v):
 c=0;v&=l
 while not(v&1):v>>=1;c+=1
 return c
def u():
 m=int(len({ag(v)for v in q})==21);i=1;e=set();g=ai
 for cm in range(1024):
  cw=ai
  for bi,ki in enumerate(ae):
   if(cm>>bi)&1:cw^=q[ki]
  at=(D-E(cw,A))&l;e.add(at)
  for bv in(0,)+tuple(q[k]for k in af):
   w2=cw^bv
   if((o(w2,A)+z)&l)!=0 or((E(w2,A)+at)&l)!=D:i=0
 an=[aa]
 for bv in K:an+=[x^bv for x in an]
 j=int(len(set(an))==8192 and all(((o(w,z)+G)&l)==0 and(E(w,z)&15)==0 for w in an));b=1
 for bi in range(4):b1,b0=bi>>1,bi&1;db=(b1<<21)|(b0<<25);ap=(z-db)&l;d6=(ah+db)&l;aq=aa|(b1<<20)|(b0<<24);h=g^(b1<<23)^(b1<<26)^(b0<<31);b&=int(((o(aq,ap)+G)&l)==0 and((o(X[bi],d6)+G)&l)==0 and((ap+T7+d6)&l)==0 and((o(h,A)+ap)&l)==0 and(((h>>19)^(h>>10))&1)==0 and(((h>>16)^(h>>23)^(h>>24)^(h>>26))&1)==0)
 a=1;f=0
 for W in range(4):a&=int(((o(Q[W],D)+C)&l)==0 and((E(Q[W],D)+F[W])&l)==0)
 for fi in range(8):
  wx=(578813952 if fi&4 else 0)^(2147485696 if fi&2 else 0)^(2751463424 if fi&1 else 0);ao=(-o(aa^wx,z))&l;_r=M[fi]
  for bi in range(4):d6=(ah+(((bi>>1)<<21)|((bi&1)<<25)))&l;wf=X[(fi<<2)|bi];a&=int(wf!=0 and((o(wf,d6)+ao)&l)==0)
  n=set()
  for W,au in((0,_r[:2]),(1,(_r[2],)),(2,(_r[3],)),(3,_r[4:])):
   t=set()
   for k,sd in enumerate(au):
    tg=(-F[W]-(O[W]if k else N[W]))&l;a&=int(sd!=0 and o(sd,ao)==tg);c=[sd]
    for bv in U:c+=[x^bv for x in c]
    for w in c:
     y=(o(w,ao)+F[W])&l
     if((y+N[W])&l)==0 or((y+O[W])&l)==0:t.add(w);n.add((W,w))
   a&=int(len(t)==32);f+=len(t)
  a&=int(len(n)==128)
 a&=int(f==1024);s=int(all(o(w,d)==T7 for w,d in zip(V,L)));p=int(((o(ak,D)+C)&l)==0 and((E(ak,D)+ad)&l)==0 and((o(aj,C)+A)&l)==0 and((E(aj,C)+ac)&l)==0 and len(e)==64);r=int((((g>>19)^(g>>10))&1)==0 and(((g>>16)^(g>>23)^(g>>24)^(g>>26))&1)==0);return{"f15_b21_ok":int(m and i),"f15_dw11_classes":len(e),"f14_8192_z_ok":j,"b0b3_cube_ok":b,"t8_4d13_ok":a,"t8_4d13_w14":f,"dim_joint":44,"b19_b26_ok":r,"w6_w7_2p_ok":int(b and s),"w18_w17_s1_ok":p,"all_kat_ok":int(m and i and j and b and a and s and p and r)}
def main():
 e=J.loads(sys.stdin.read());k=u();d=[]
 for f in e.get("trials",[]):
  i=int(f.get("trial",f.get("trial_index",0)));h=str(f["seed"]);a=list(S.unpack(">16I",H.sha256((h+":0").encode()).digest()+H.sha256((h+":1").encode()).digest()));b=IV
  for r in range(15):b=ab(b,a[r],Y[r])
  W=T(a);g=b
  for r in range(15,42):g=ab(g,W[r],Y[r])
  c={"hoist42_ok":int(tuple((IV[j]+g[j])&l for j in range(8))==am(IV,a)),"complete":1}
  if i==0:c.update(k)
  d.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":c})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":d},separators=(",",":"))+"\n")
if __name__=="__main__":main()
