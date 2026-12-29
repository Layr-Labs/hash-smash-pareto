import base64 as B,hashlib as H,json as J,math as M,struct as S,sys,zlib as Z
l=4294967295;O=0xffffffffffffffff;ae=2147483648
RCA=3965507724;RCE=3543513684;V=3525450470;RW17=2290909891;DW17=285220864;DW16=4194172928
CXA=RAPM=2719220288;MA19=571736640;aa=33554496;ab=538182144
ME20=532992;ac=512;ad=532480;U=537133568;DE18=2147483136
C0M=1487475861;C0V=277348480;C2M=1352733844;C2V=8388736;C4V=1073742336
D1=float(3*(1<<35));D0=float(1<<35);q=190464.;F6=18112.;N=286343168.
o=31591267557523066693091328;y=250.;G=255
n="592c20977a4ebf34e8bf9810bd80ca6859187923d898758f1e2101d695079e69"
D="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"
FA=float(o)*float(1<<34)*(F6*N*q*0.125)/(2.**160)
_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))]
A=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
COH=(0x202612284206c001,0x202612284206c102,0x202612284206c203)
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&l
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&l
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&l
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&l
def C(a,b,c,d,e,f,g,h,w,k):
 t1=(h+_S1(e)+((e&f)^((~e&l)&g))+k+w)&l;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&l
 return((t1+t2)&l,a,b,c,(d+t1)&l,e,f,g)
def al(F):
 F=(F+0x9e3779b97f4a7c15)&O;z=((F^(F>>30))*0xbf58476d1ce4e5b9)&O;z=((z^(z>>27))*0x94d049bb133111eb)&O
 return F,z^(z>>31)
def I(u):
 A17=(u[0]&(~(CXA|C0M)&l))|(RAPM|C0V);db=u[1]&(~MA19&l);AL16=db|aa;AR16=db|ab
 gb=u[2]&(~(ME20|C2M)&l);EL17=gb|(ac|C2V);ER17=gb|(ad|C2V);hb=u[3]&(~U&l);EL16=hb|U;ER16=hb
 T=u[4]|C4V;EL15=(T+DE18)&l;Q=u[5];AR15=Q^ae;A18=(RCA+V)&l;E18=(RCE+V)&l
 return(A18,A17,AL16,Q,E18,EL17,EL16,EL15),(A18,A17,AR16,AR15,E18,ER17,ER16,T)
def _eo(sb,Y,sl,L18,R18,nd):
 F=int.from_bytes(H.sha256(sb+b"H6-e0p48"+S.pack(">QI",Y,sl)).digest()[:8],"big");g8=t8=fl=0
 for _ in range(nd):
  W=[0]*42
  for k in range(16):F,z=al(F);W[k]=z&l
  for t in range(16,42):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&l
  L=C(*L18,W[19],A[19]);R=C(*R18,W[19],A[19])
  if((L[0]-R[0])&l)!=ae or L[4]!=R[4]:fl+=1
  for r in range(20,27):L=C(*L,W[r],A[r]);R=C(*R,W[r],A[r])
  if(((L[0]^R[0])|(L[4]^R[4]))&255)==0:t8+=1
  L=C(*L,W[27],A[27]);R=C(*R,(W[27]+ae)&l,A[27])
  for r in range(28,42):L=C(*L,W[r],A[r]);R=C(*R,W[r],A[r])
  if((L[0]^R[0])&255)==0:g8+=1
 return g8,t8,fl
def _ac(ci):
 F=COH[ci//96]^(((ci+1)*0x9e3779b97f4a7c15)&O);u=[]
 for _ in range(6):F,z=al(F);u.append(z&l)
 return I(u)
def s():
 raw=Z.decompress(B.b64decode(D))
 rows=[S.unpack_from("<IIHHHH",raw,16*i)for i in range(288)]
 P=[];cb=[[],[],[]];cg=[[],[],[]];tr=tf=0;rs=[]
 for ci,(s1,s0,f1,ff1,f0,ff0)in enumerate(rows):
  ak=(s1*(f1/D1)+s0*(f0/D0))/q;t=M.exp(-y);rm=1.-t;gi=0.
  for k in range(1,G):
   t*=y/k
   if t>1e-15:gi+=t*(1.-M.exp(-k*FA*ak))
   rm-=t
  gi+=max(0.,rm)*(1.-M.exp(-float(G)*FA*ak))
  tr+=f1+f0;tf+=ff1+ff0;rs.append((s1+0.5*s0)/q);P.append(gi);cb[ci//96].append(-M.log2(ak));cg[ci//96].append(gi)
 E=int(H.sha256(raw).hexdigest()==n)
 d1=1.-0.01**(1./288.);d2=1.-(0.01/3.)**(1./96.);d3=1.-0.01**(1./96.);X=M.log(200.)
 aj=(1.-d1)*min(P)-8e-5;cm=[min(c)for c in cg];ps=(1.-d2)*(sum(cm)/3.)-8e-5;cn=min((1.-d3)*c-8e-5 for c in cm);K=(1.-d2)*(sum(cm)/3.)-8e-4
 gm=sum(P)/288.;gv=sum((x-gm)**2 for x in P)/287.;ai=max(0.,gm-M.sqrt(2.*gv*X/288.)-7.*X/(3.*287.))-8e-5
 ms=[sum(c)/96. for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95. for i in range(3)];mg=sum(ms)/3.
 af=(sum(96.*(m-mg)**2 for m in ms)/2.)/(sum(95.*v for v in vs)/285.)
 ao=max(abs(ms[i]-ms[j])+1.652913*M.sqrt((vs[i]+vs[j])/96.)for i in range(3)for j in range(i+1,3))
 return(288 if E else 0),E,round(aj,6),round(ps,6),round(ai,6),round(cn,6),round(K,6),round(af,6),round(ao,6),round(tf/float(tr),6),round(sum(rs)/288.,6)
def main():
 pl=J.loads(sys.stdin.read());pok,E,aj,ps,ai,cn,K,af,ao,f27r,rm=s();out=[]
 for tr in pl.get("trials",[]):
  Y=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]));ag=ah=am=an=fl=0
  for sl in(0,1):
   aid=int.from_bytes(H.sha256(sb+b"H6-arch"+S.pack(">QI",Y,sl)).digest()[:8],"big")%288
   aL,aR=_ac(aid);g8,t8,f0=_eo(sb,Y,sl,aL,aR,8);ag+=g8;ah+=t8;fl+=f0
   F=int.from_bytes(H.sha256(sb+b"H6-rt"+S.pack(">QI",Y,sl)).digest()[:8],"big");u=[]
   for _ in range(6):F,z=al(F);u.append(z&l)
   rL,rR=I(u);g8,t8,f1=_eo(sb,Y,sl+10,rL,rR,8);am+=g8;an+=t8;fl+=f1
  obs={"prov_ok":pok,"panel_digest_ok":E,"p_os99_288":aj,"p_os99_strat":ps,"p_eb99_bg1":ai,"coh_min_p_os99":cn,"p_strat_10x":K,"anova_F":af,"tost90_b":ao,"f27_given_42r":f27r,"R_mean":rm,"a_g8":ag,"r_g8":am,"a_tail8":ah,"r_tail8":an,"fail_cnt":fl}if Y==0 else{"a_g8":ag,"a_tail8":ah,"r_g8":am,"r_tail8":an,"fail_cnt":fl}
  out.append({"trial":Y,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
