import hashlib,json,struct,sys
M=4294967295;D=2147483648;RCA=189600572;RCE=2326069274;DW4=2198061440;_u=lambda h:struct.unpack(f'>{len(h)//8}I',bytes.fromhex(h));P=[p for p in range(2,175) if all((p%d for d in range(2,p)))];IV=tuple((int(p**0.5%1*(1<<32)) for p in P[:8]))
K=tuple((int(p**(1/3)%1*(1<<32)) for p in P));S4=_u('a5141c8a00d5090d371ca774d8f6e7f41743e505013a847e3fe4c14c68fb3b34');WL=(0,0,0,0)+_u('a1004f895555555500000000d1619116f483af28f72276c21e737a2ae9874fde8186035ea03db00bea045ba53f397eab')
WR=(0,0,0,0)+_u('240411098a53e1f0400a281b83a686ca00f3f1c73723fb012a7733c2e9677fde837ba18a1d39ee8bf4065ba52e395eab');DW5=WR[5]-WL[5]&M;rr=lambda x,n:(x>>n|x<<32-n)&M;s0=lambda x:rr(x,7)^rr(x,18)^x>>3;s1=lambda x:rr(x,17)^rr(x,19)^x>>10
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);ch=lambda e,f,g:e&f^~e&M&g;mj=lambda a,b,c:a&b^a&c^b&c
def stp(a,b,c,d,e,f,g,h,w,k):
 i=h+S1(e)+ch(e,f,g)+k+w&M;j=S0(a)+mj(a,b,c)&M;return (i+j&M,a,b,c,d+i&M,e,f,g)
def c40s(i,n):
 W=list(n);m=M;o=K
 for t in range(16,40):
  x,y=(W[t-2],W[t-15]);W.append(((x>>17|x<<15)^(x>>19|x<<13)^x>>10)+W[t-7]+((y>>7|y<<25)^(y>>18|y<<14)^y>>3)+W[t-16]&m)
 a,b,c,d,e,f,g,h=i;k=j=None
 for r in range(40):
  l=h+((e>>6|e<<26)^(e>>11|e<<21)^(e>>25|e<<7))+(e&f^~e&g)+o[r]+W[r]&m;p=((a>>2|a<<30)^(a>>13|a<<19)^(a>>22|a<<10))+(a&b^a&c^b&c)&m;a,b,c,d,e,f,g,h=(l+p&m,a,b,c,d+l&m,e,f,g)
  if r==5:
   k=(a,b,c,d,e,f,g,h)
  elif r==16:
   j=(a,b,c,d,e,f,g,h)
 return ((i[0]+a&m,i[1]+b&m,i[2]+c&m,i[3]+d&m,i[4]+e&m,i[5]+f&m,i[6]+g&m,i[7]+h&m),k,j,W)
c40=lambda cv,blk:c40s(cv,blk)[0];st=list(S4)
for r in (3,2,1,0):
 a,b,c,d,e,f,g,h=st;t1=a-S0(b)-mj(b,c,d)&M;st=[b,c,d,e-t1&M,f,g,h,t1-S1(f)-ch(f,g,h)-K[r]&M]
A0,B0=(st[0],st[1]);L=R=S4
for r in range(4,6):
 L=stp(*L,WL[r],K[r]);R=stp(*R,WR[r],K[r])
RS6L,RS6R=(L,R)
for r in range(6,16):
 L=stp(*L,WL[r],K[r]);R=stp(*R,WR[r],K[r])
RS16L,RS16R=(L,R);_h=lambda s:hashlib.sha256(s.encode()).digest();B0R=struct.unpack('>16I',_h('binding_path_v18_B0_ref_0')+_h('binding_path_v18_B0_ref_1'));CV1R=c40(IV,B0R)
db0=lambda s,j:struct.unpack('>16I',_h(f'{s}|{j}|binding_path_v18|0')+_h(f'{s}|{j}|binding_path_v18|1'))
def chk1(U):
 f=c40(IV,U);E=int(f[0]==A0 and f[1]==B0);a=(A0,B0)+f[2:];Q,p,H,G,h,t=S4[2:];F=Q-S0(p)-mj(p,A0,B0)+a[2]&M;m=WL[5]+h-F&M;S=p-S0(A0)-mj(A0,B0,a[2])+a[3]&M;l=WL[4]+t+ch(H,G,h)-S-ch(H,G,F)&M;n,w,x,N,o,y,z,A=a;j=[0]*16;k=[0]*16
 for r in range(4):
  T=S4[3-r]-S0(n)-mj(n,w,x)&M;O=T-A-S1(o)-ch(o,y,z)-K[r]&M;j[r]=k[r]=O;n,w,x,N,o,y,z,A=stp(n,w,x,N,o,y,z,A,O,K[r])
 j[4]=l;k[4]=l+DW4&M;j[5]=m;k[5]=m+DW5&M;j[6:]=WL[6:];k[6:]=WR[6:];I,u,b,d=c40s(a,j);J,v,e,g=c40s(a,k);c=d[16];q=int(u==RS6L and v==RS6R);s=int(b==stp(*RS16L,c,K[16]) and e==stp(*RS16R,c+D&M,K[16]) and (b[0]-c&M==RCA) and (b[4]-c&M==RCE));B,C=(b,e)
 for r in range(17,40):
  B=stp(*B,d[r],K[r]);C=stp(*C,g[r],K[r])
 return (q,s,int(tuple((a[i]+B[i]&M for i in range(8)))==I and tuple((a[i]+C[i]&M for i in range(8)))==J),E,int(E and I==J))
def main():
 e=json.loads(sys.stdin.read());a={'schema_version':1,'trials':[]}
 for h in e['trials']:
  g,n=(int(h['trial']),str(h['seed']));b=c=t=d=f=0
  for j in range(64):
   i,k,p,l,m=chk1(db0(n,j));b+=i;c+=k;t+=p;d+=l;f+=m
  o=1 if g else int(c40(IV,B0R)==CV1R and all(chk1(B0R)[:3]))
  a['trials'].append({'trial':g,'message_a_hex':None,'message_b_hex':None,'observations':{'messages':64,'back_solve_ok':b,'core_agree':c,'tail_agree':t,'direct_core_hits':d,'direct_tail_hits':f,'self_test_binding_ok':o}})
 sys.stdout.write(json.dumps(a,separators=(',',':'))+'\n')
if __name__=='__main__':
 main()
