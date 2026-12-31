import base64 as B,hashlib as H,json as J,math as M,struct as S,sys,lzma as Z;l=4294967295;I=0xffffffffffffffff;V=2147483648;am=3965507724;an=3543513684;N=3525450470;ax=2290909891;aw=285220864;av=4194172928;al=ac=2719220288;aa=571736640;O=33554496;Q=538182144;ab=532992;T=512;U=532480;K=537133568;Y=2147483136;ag=1487475861;ah=277348480;ai=1352733844;ad=8388736;aj=1073742336;D1=float(3*(1<<35));D0=float(1<<35);q=190464.;F6=327680.;G=4096.;o=84087149717413889075117555712;y=368.0;E=383;n="592c20977a4ebf34e8bf9810bd80ca6859187923d898758f1e2101d695079e69";D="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";FA=float(o)*float(1<<34)*(F6*G*q*0.125)/(2.**160);_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))];A=tuple(int((p**(1/3)%1)*(1<<32))for p in _P);ak=(0x202612284206c001,0x202612284206c102,0x202612284206c203)
ao=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&l
ap=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&l
at=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&l
au=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&l
def C(a,b,c,d,e,f,g,h,w,k):i=(h+ap(e)+((e&f)^((~e&l)&g))+k+w)&l;j=(ao(a)+((a&b)^(a&c)^(b&c)))&l;return((i+j)&l,a,b,c,(d+i)&l,e,f,g)
def X(a):a=(a+0x9e3779b97f4a7c15)&I;z=((a^(a>>30))*0xbf58476d1ce4e5b9)&I;z=((z^(z>>27))*0x94d049bb133111eb)&I;return a,z^(z>>31)
def F(u):k=(u[0]&(~(al|ag)&l))|(ac|ah);r=u[1]&(~aa&l);c=r|O;e=r|Q;t=u[2]&(~(ab|ai)&l);h=t|(T|ad);j=t|(U|ad);v=u[3]&(~K&l);g=v|K;i=v;b=u[4]|aj;f=(b+Y)&l;a=u[5];d=a^V;m=(am+N)&l;p=(an+N)&l;return(m,k,c,a,p,h,g,f),(m,k,e,d,p,j,i,b)
def ae(h,j,i,a,b,g):
 e=int.from_bytes(H.sha256(h+b"H6-e0p48"+S.pack(">QI",j,i)).digest()[:8],"big");d=f=c=0
 for _ in range(g):
  W=[0]*42
  for k in range(16):e,z=X(e);W[k]=z&l
  for t in range(16,42):W[t]=(au(W[t-2])+W[t-7]+at(W[t-15])+W[t-16])&l
  L=C(*a,W[19],A[19]);R=C(*b,W[19],A[19])
  if((L[0]-R[0])&l)!=V or L[4]!=R[4]:c+=1
  for r in range(20,27):L=C(*L,W[r],A[r]);R=C(*R,W[r],A[r])
  if(((L[0]^R[0])|(L[4]^R[4]))&255)==0:f+=1
  L=C(*L,W[27],A[27]);R=C(*R,(W[27]+V)&l,A[27])
  for r in range(28,42):L=C(*L,W[r],A[r]);R=C(*R,W[r],A[r])
  if((L[0]^R[0])&255)==0:d+=1
 return d,f,c
def aq(a):
 b=ak[a//96]^(((a+1)*0x9e3779b97f4a7c15)&I);u=[]
 for _ in range(6):b,z=X(b);u.append(z&l)
 return F(u)
def s():
 h=Z.decompress(B.b64decode(D));g=[S.unpack_from("<IIHHHH",h,16*i)for i in range(288)];a=[];W=[[],[],[]];cg=[[],[],[]];tr=tf=0;rs=[]
 for ci,(s1,s0,f1,w,f0,u)in enumerate(g):
  e=(s1*(f1/D1)+s0*(f0/D0))/q;t=M.exp(-y);rm=1.-t;r=0.
  for k in range(1,E):
   t*=y/k
   if t>1e-15:r+=t*(1.-M.exp(-k*FA*e))
   rm-=t
  r+=max(0.,rm)*(1.-M.exp(-float(E)*FA*e));tr+=f1+f0;tf+=w+u;rs.append((s1+0.5*s0)/q);a.append(r);W[ci//96].append(-M.log2(e));cg[ci//96].append(r)
 d=int(H.sha256(h).hexdigest()==n);d1=1.-(0.01/6.)**(1./288.);d2=1.-(0.01/18.)**(1./96.);d3=1.-(0.01/6.)**(1./96.);b=M.log(1200.);L=(1.-d1)*min(a)-8e-5;cm=[min(c)for c in cg];ps=(1.-d2)*(sum(cm)/3.)-8e-5;cn=min((1.-d3)*c-8e-5 for c in cm);f=(1.-d2)*(sum(cm)/3.)-8e-4;gm=sum(a)/288.;gv=sum((x-gm)**2 for x in a)/287.;z=max(0.,gm-M.sqrt(2.*gv*b/288.)-7.*b/(3.*287.))-8e-5;p=[sum(c)/96. for c in W];vs=[sum((x-p[i])**2 for x in W[i])/95. for i in range(3)];mg=sum(p)/3.;af=(sum(96.*(m-mg)**2 for m in p)/2.)/(sum(95.*v for v in vs)/285.);R=max(abs(p[i]-p[j])+1.652913*M.sqrt((vs[i]+vs[j])/96.)for i in range(3)for j in range(i+1,3));return(288 if d else 0),d,round(L,6),round(ps,6),round(z,6),round(cn,6),round(f,6),round(af,6),round(R,6),round(tf/float(tr),6),round(sum(rs)/288.,6)
def main():
 pl=J.loads(sys.stdin.read());v,g,w,ps,t,cn,h,af,x,f,rm=s();i=[]
 for W in pl.get("trials",[]):
  e=int(W.get("trial",W.get("trial_index",0)));k=bytes.fromhex(str(W["seed"]));a=b=c=d=j=0
  for m in(0,1):
   p=int.from_bytes(H.sha256(k+b"H6-arch"+S.pack(">QI",e,m)).digest()[:8],"big")%288;aL,aR=aq(p);L,R,f0=ae(k,e,m,aL,aR,8);a+=L;b+=R;j+=f0;st=int.from_bytes(H.sha256(k+b"H6-rt"+S.pack(">QI",e,m)).digest()[:8],"big");u=[]
   for _ in range(6):st,z=X(st);u.append(z&l)
   rL,rR=F(u);L,R,f1=ae(k,e,m+10,rL,rR,8);c+=L;d+=R;j+=f1
  r={"prov_ok":v,"panel_digest_ok":g,"p_os99_288":w,"p_os99_strat":ps,"p_eb99_bg1":t,"coh_min_p_os99":cn,"p_strat_10x":h,"anova_F":af,"tost90_b":x,"f27_given_42r":f,"R_mean":rm,"a_g8":a,"r_g8":c,"a_tail8":b,"r_tail8":d,"fail_cnt":j}if e==0 else{"a_g8":a,"a_tail8":b,"r_g8":c,"r_tail8":d,"fail_cnt":j};i.append({"trial":e,"message_a_hex":None,"message_b_hex":None,"observations":r})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":i},separators=(",",":"))+"\n")
if __name__=="__main__":main()
