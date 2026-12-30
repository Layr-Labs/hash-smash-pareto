import base64 as B,hashlib as H,json as J,math as M,struct as S,sys,zlib as Z;l=4294967295;I=0xffffffffffffffff;V=2147483648;am=3965507724;an=3543513684;N=3525450470;ax=2290909891;aw=285220864;av=4194172928;al=ac=2719220288;aa=571736640;O=33554496;Q=538182144;ab=532992;T=512;U=532480;K=537133568;Y=2147483136;ag=1487475861;ah=277348480;ai=1352733844;ad=8388736;aj=1073742336;D1=float(3*(1<<35));D0=float(1<<35);q=190464.;F6=18112.;G=286343168.;o=24225551328246717262978153;y=325.5;E=319;n="592c20977a4ebf34e8bf9810bd80ca6859187923d898758f1e2101d695079e69";D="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";FA=float(o)*float(1<<34)*(F6*G*q*0.125)/(2.**160);_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))];A=tuple(int((p**(1/3)%1)*(1<<32))for p in _P);ak=(0x202612284206c001,0x202612284206c102,0x202612284206c203)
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
 d=int(H.sha256(h).hexdigest()==n);d1=1.-0.01**(1./288.);d2=1.-(0.01/3.)**(1./96.);d3=1.-0.01**(1./96.);b=M.log(200.);L=(1.-d1)*min(a)-8e-5;cm=[min(c)for c in cg];ps=(1.-d2)*(sum(cm)/3.)-8e-5;cn=min((1.-d3)*c-8e-5 for c in cm);f=(1.-d2)*(sum(cm)/3.)-8e-4;gm=sum(a)/288.;gv=sum((x-gm)**2 for x in a)/287.;z=max(0.,gm-M.sqrt(2.*gv*b/288.)-7.*b/(3.*287.))-8e-5;p=[sum(c)/96. for c in W];vs=[sum((x-p[i])**2 for x in W[i])/95. for i in range(3)];mg=sum(p)/3.;af=(sum(96.*(m-mg)**2 for m in p)/2.)/(sum(95.*v for v in vs)/285.);R=max(abs(p[i]-p[j])+1.652913*M.sqrt((vs[i]+vs[j])/96.)for i in range(3)for j in range(i+1,3));return(288 if d else 0),d,round(L,6),round(ps,6),round(z,6),round(cn,6),round(f,6),round(af,6),round(R,6),round(tf/float(tr),6),round(sum(rs)/288.,6)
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
