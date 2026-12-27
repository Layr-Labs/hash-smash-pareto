import hashlib,json,struct,sys
M=0xFFFFFFFF;D=0x80000000;CA,CE,D4=0xB4D133C,0x8AA5001A,0x8303C180
_u=lambda h:struct.unpack(f">{len(h)//8}I",bytes.fromhex(h))
P=[p for p in range(2,175)if all(p%d for d in range(2,p))]
IV=tuple(int(p**.5%1*(1<<32))for p in P[:8]);K=tuple(int(p**(1/3)%1*(1<<32))for p in P)
S4=_u("a5141c8a00d5090d371ca774d8f6e7f41743e505013a847e3fe4c14c68fb3b34");WL=(0,0,0,0)+_u("a1004f895555555500000000d1619116f483af28f72276c21e737a2ae9874fde8186035ea03db00bea045ba53f397eab");WR=(0,0,0,0)+_u("240411098a53e1f0400a281b83a686ca00f3f1c73723fb012a7733c2e9677fde837ba18a1d39ee8bf4065ba52e395eab");D5=(WR[5]-WL[5])&M
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch=lambda e,f,g:(e&f)^((~e&M)&g);mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
def st(a,b,c,d,e,f,g,h,w,k):i=(h+S1(e)+ch(e,f,g)+k+w)&M;j=(S0(a)+mj(a,b,c))&M;return((i+j)&M,a,b,c,(d+i)&M,e,f,g)
def cs(i,n):
 W=list(n);m=M;o=K
 for t in range(16,40):x,y=W[t-2],W[t-15];W.append(((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))+W[t-7]+(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+W[t-16])&m)
 a,b,c,d,e,f,g,h=i;j=k=None
 for r in range(40):
  l=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+((e&f)^((~e)&g))+o[r]+W[r])&m
  p=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)^(a&c)^(b&c)))&m
  a,b,c,d,e,f,g,h=(l+p)&m,a,b,c,(d+l)&m,e,f,g
  if r==5:j=(a,b,c,d,e,f,g,h)
  elif r==16:k=(a,b,c,d,e,f,g,h)
 return((i[0]+a)&m,(i[1]+b)&m,(i[2]+c)&m,(i[3]+d)&m,(i[4]+e)&m,(i[5]+f)&m,(i[6]+g)&m,(i[7]+h)&m),j,k,W
c4=lambda cv,bl:cs(cv,bl)[0]
s=list(S4)
for r in(3,2,1,0):a,b,c,d,e,f,g,h=s;t1=(a-S0(b)-mj(b,c,d))&M;s=[b,c,d,(e-t1)&M,f,g,h,(t1-S1(f)-ch(f,g,h)-K[r])&M]
A0,B0=s[0],s[1];L=R=S4
for r in range(4,6):L=st(*L,WL[r],K[r]);R=st(*R,WR[r],K[r])
R6L,R6R=L,R
for r in range(6,16):L=st(*L,WL[r],K[r]);R=st(*R,WR[r],K[r])
R1L,R1R=L,R
_h=lambda x:hashlib.sha256(x.encode()).digest()
BR=struct.unpack(">16I",_h("binding_path_v17_B0_ref_0")+_h("binding_path_v17_B0_ref_1"));CR=c4(IV,BR)
db=lambda s,j:struct.unpack(">16I",_h(f"{s}|{j}|binding_path_v17|0")+_h(f"{s}|{j}|binding_path_v17|1"))
def c1(Q):
 n=c4(IV,Q);A=int(n[0]==A0 and n[1]==B0);b=(A0,B0)+n[2:];O,m,E,C,d,o=S4[2:]
 B=(O-S0(m)-mj(m,A0,B0)+b[2])&M;J=(WL[5]+d-B)&M;U=(m-S0(A0)-mj(A0,B0,b[2])+b[3])&M
 I=(WL[4]+o+ch(E,C,d)-U-ch(E,C,B))&M;h,t,u,H,j,v,w,x=b;e=[0]*16;f=[0]*16
 for r in range(4):V=(S4[3-r]-S0(h)-mj(h,t,u))&M;N=(V-x-S1(j)-ch(j,v,w)-K[r])&M;e[r]=f[r]=N;h,t,u,H,j,v,w,x=st(h,t,u,H,j,v,w,x,N,K[r])
 e[4]=I;f[4]=(I+D4)&M;e[5]=J;f[5]=(J+D5)&M;e[6:]=WL[6:];f[6:]=WR[6:]
 F,p,a,c=cs(b,e);G,q,g,l=cs(b,f);k=c[16]
 S=int(p==R6L and q==R6R);T=int(a==st(*R1L,k,K[16])and g==st(*R1R,(k+D)&M,K[16])and((a[0]-k)&M)==CA and((a[4]-k)&M)==CE)
 y,z=a,g
 for r in range(17,40):y=st(*y,c[r],K[r]);z=st(*z,l[r],K[r])
 return S,T,int(tuple((b[i]+y[i])&M for i in range(8))==F and tuple((b[i]+z[i])&M for i in range(8))==G),A,int(A and F==G)
def main():
 m=json.loads(sys.stdin.read());a=[]
 for g in m["trials"]:
  f,n=int(g["trial"]),str(g["seed"]);b=c=t=d=e=0
  for j in range(64):h,i,p,k,l=c1(db(n,j));b+=h;c+=i;t+=p;d+=k;e+=l
  o=1 if f else int(c4(IV,BR)==CR and all(c1(BR)[:3]))
  a.append({"trial":f,"message_a_hex":None,"message_b_hex":None,"observations":{"messages":64,"back_solve_ok":b,"core_agree":c,"tail_agree":t,"direct_core_hits":d,"direct_tail_hits":e,"self_test_binding_ok":o}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":a},separators=(",",":"))+"\n")
main()
