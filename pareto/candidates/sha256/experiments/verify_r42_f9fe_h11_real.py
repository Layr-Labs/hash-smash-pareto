import hashlib as H,json as J,struct as S,sys;M=4294967295;Y=0xffffffffffffffff;X=2147483648;ap=b"r42-s7f-h11-real";ag=3965507724;ah=3543513684;ae=(1704103065,1535974377,1422767453,586603892);q=2290909891;o=3430354585;C=1078214832;v=2424533784;O=285220864;N=4194172928;L=2161361280;I=523767650;ao=2133606016;an=ad=2719220288;ab=571736640;R=33554496;U=538182144;ac=532992;V=512;W=532480;Q=537133568;aa=2147483136;ai=1487475861;aj=277348480;al=1352733844;af=8388736;am=1073742336;_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))];IV=tuple(int((p**0.5%1)*(1<<32))for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
G=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(G(x,2)^G(x,13)^G(x,22))&M;S1=lambda x:(G(x,6)^G(x,11)^G(x,25))&M
s0=lambda x:(G(x,7)^G(x,18)^(x>>3))&M;s1=lambda x:(G(x,17)^G(x,19)^(x>>10))&M
Z=lambda e,f,g:((e&f)^((~e&M)&g))&M;MJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def F(s):s=(s+0x9e3779b97f4a7c15)&Y;z=((s^(s>>30))*0xbf58476d1ce4e5b9)&Y;z=((z^(z>>27))*0x94d049bb133111eb)&Y;return s,z^(z>>31)
def l(c,z,E3,g,f,u,s,d,n):
 A=[list(z[0]),list(z[1])];E=[list(E3[0]),list(E3[1])];T=[[],[]];KW=((K[18]+g[0]&M,K[18]+g[1]&M),(K[17]+f[0]&M,K[17]+f[1]&M))
 for k in 0,1:
  a,e,t=A[k],E[k],T[k];h,i=c[k]
  for r in range(7):
   w=((h if r==0 else a[r-1])-S0(a[r])-MJ(a[r],a[r+1],a[r+2]))&M;t.append(w)
   if r<6:a.append(((i if r==0 else e[r-1])-w)&M)
   if r<2:e.append((w-S1(e[r])-Z(e[r],e[r+1],e[r+2])-KW[r][k])&M)
 x=[(T[k][2]-S1(E[k][2])-Z(E[k][2],E[k][3],E[k][4])-K[16]-u[k])&M for k in(0,1)];y=[(x[k]-T[k][6])&M for k in(0,1)];b=[(T[k][3]-S1(E[k][3])-Z(E[k][3],E[k][4],x[k])-K[15]-s[k])&M for k in(0,1)];t=[(A[k][6]-S0(A[k][7])-MJ(A[k][7],A[k][8],y[k]))&M for k in(0,1)];C2=[(T[k][4]-S1(E[k][4])-K[14])&M for k in(0,1)];T2=[(A[k][7]-S0(A[k][8]))&M for k in(0,1)];rh=(n-C2[1]+C2[0]+((d[1]-d[0])&M)+T2[1]-T2[0])&M;p=(MJ(A[1][8],y[1],(b[1]-t[1])&M)-MJ(A[0][8],y[0],(b[0]-t[0])&M)+Z(E[0][4],x[0],b[0])-Z(E[1][4],x[1],b[1])-rh)&M;return p,(y[0]-IV[0])&M,y,x,b,[(b[k]-t[k])&M for k in(0,1)]
def m(n,u):
 w=[[F(n+8*k+i)[1]&M for i in range(8)]for k in(0,1)];n=F(n+16)[0];aq=(v,(v+I)&M);at=(C,(C+L)&M);au=(o,(o+N)&M);av=(q,(q+O)&M);aw=(u,(u+X)&M);ws=[[0]*19,[0]*19]
 for r in 11,12,13:
  for k in 0,1:n,z=F(n);ws[k][r]=z&M
 for r,wp in zip(range(14,19),(aq,at,au,av,aw)):ws[0][r],ws[1][r]=wp
 a6=[w[k][4]-(w[k][0]-S0(w[k][1])-MJ(w[k][1],w[k][2],w[k][3]))&M for k in(0,1)];s=[tuple(w[0]),tuple(w[1])];T=(s[0][2],s[1][2]);E=(s[0][3],s[1][3]);ay=(a6[1]-a6[0])&M;p=[0,0];t=[0,0]
 for r in range(11,19):
  for k in 0,1:
   a,b,c,d,e,f,g,h=s[k];t1=(h+S1(e)+Z(e,f,g)+K[r]+ws[k][r])&M;t2=(S0(a)+MJ(a,b,c))&M;s[k]=((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
   if r==11:p[k]=s[k][4]
   if r==12:t[k]=s[k][4]
 A=((s[0][0],s[0][4]),(s[1][0],s[1][4]));A3=((s[0][1],s[0][2],s[0][3]),(s[1][1],s[1][2],s[1][3]));E3=((s[0][5],s[0][6],s[0][7]),(s[1][5],s[1][6],s[1][7]));az,_,y,x,ak,ax=l(A,A3,E3,aw,av,au,at,aq,ay);return n,int(az==0 and tuple(y)==T and tuple(x)==tuple(t)and tuple(ak)==tuple(p)and tuple(ax)==E)
def j(u,a):b=(u[0]&(~(an|ai)&M))|(ad|aj);e=u[1]&(~ab&M);g=u[2]&(~(ac|al)&M);h=u[3]&(~Q&M);f=u[4]|am;d=u[5];i=((ag+a&M,ah+a&M),(ag+a&M,ah+a&M));c,k,_,_,_,_=l(i,((b,e|R,d),(b,e|U,d^X)),((g|V|af,h|Q,(f+aa)&M),(g|W|af,h,f)),(a,(a+X)&M),(q,(q+O)&M),(o,(o+N)&M),(C,(C+L)&M),(v,(v+I)&M),ao);return c,k
def D(w):
 k=list(w)
 for i in range(16,42):k.append((s1(k[i-2])+k[i-7]+s0(k[i-15])+k[i-16])&M)
 a,b,c,d,e,f,g,h=IV
 for i in range(42):n=(h+S1(e)+Z(e,f,g)+K[i]+k[i])&M;p=(S0(a)+MJ(a,b,c))&M;h,g,f,e,d,c,b,a=g,f,e,(d+n)&M,c,b,a,(n+p)&M
 return a
def rt(sb,ti):
 b=int.from_bytes(H.sha256(sb+ap+S.pack(">QQ",ti,0)).digest()[:8],"big");g=ae[ti&3];b,e=m(b,g);E=8;ns=16;d=[];a=[]
 for _ in range(E):
  c=0
  for _ in range(ns):
   u=[]
   for _ in range(6):b,z=F(b);u.append(z&M)
   r,t=j(u,g)
   if(r&31)==0:c+=1;a.append(t)
  d.append(c)
 y=sum(d)/float(E);vw=sum((x-y)**2 for x in d)/float(E-1);i=round(vw/y,4)if y>0 else 0.;k=len(a)-len(set(a));A=32;h={}
 for t in a:T=t&255;h[T]=h.get(T,0)+1
 f=p=0;w=[]
 for _ in range(16):b,z=F(b);w.append(z&M)
 for _ in range(A):
  w[15]=(w[15]+1)&M;n=h.get(D(w)&255,0)
  if n>=1:f+=1
  if n>=2:p+=1
 p1=len(h)/256.;s=round(A*p1,4);pu=round(1.-(1.-p1)**A,6)if h else 0.;return{"h11_sym_fwd_ok":e,"h11_wins":E,"h11_arr_sum":len(a),"h11_disp":i,"h11_key_col":k,"h11_bank_uniq8":len(h),"h11_p2_draws":A,"h11_p2_hits":f,"h11_exp_hits":s,"h11_p2_ovl":p,"h11_p_union_th":pu}
def main():a=J.loads(sys.stdin.read()).get("trials",[]);sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in a]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
