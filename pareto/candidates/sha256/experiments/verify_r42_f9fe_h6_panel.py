"""R42 s8a E0_p48 H6 288-core 1Q+0Q panel (M=255,lam=268,2-pt F6) + Arm A/R 42R check."""
import base64,hashlib,json,math,struct,sys,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000
RCA=0xEC5CD88C;RCE=0xD335BA54;RW18=0xD2221AE6;RW17=0x888C82C3;DW17=0x11002000;DW16=0xF9FE0000
CXA=RAPM=0xA2140240;MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200
ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x10880080;C2M=0x50A11494;C2V=0x00800080;C4V=0x40000200
D1=float(3*(1<<35));D0=float(1<<35);SG_REF=190464.0;F6_A=18112.0;F6_B=16960.0;F7_MIN=286343168.0
R42_G_MACRO=33756790612332586519756800;LAM_LCB=268.0;M_MAX=255
EXP_PANEL_SHA="592c20977a4ebf34e8bf9810bd80ca6859187923d898758f1e2101d695079e69"
PANEL_B64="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"
FA=float(R42_G_MACRO)*float(1<<34)*(F6_A*F7_MIN*SG_REF*0.125)/(2.0**160)
FB=float(R42_G_MACRO)*float(1<<34)*(F6_B*F7_MIN*SG_REF*0.125)/(2.0**160)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
K42=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
COH=(0x202612284206C001,0x202612284206C102,0x202612284206C203)
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+_S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32
 return((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64
 return st,z^(z>>31)
def _core(u):
 A17=(u[0]&(~(CXA|C0M)&M32))|(RAPM|C0V);db=u[1]&(~MA19&M32);AL16=db|A1_19;AR16=db|A2_19
 gb=u[2]&(~(ME20|C2M)&M32);EL17=gb|(E1_20|C2V);ER17=gb|(E2_20|C2V);hb=u[3]&(~ME19&M32);EL16=hb|ME19;ER16=hb
 ER15=u[4]|C4V;EL15=(ER15+DE18)&M32;AL15=u[5];AR15=AL15^B31;A18=(RCA+RW18)&M32;E18=(RCE+RW18)&M32
 return(A18,A17,AL16,AL15,E18,EL17,EL16,EL15),(A18,A17,AR16,AR15,E18,ER17,ER16,ER15)
def _eo(sb,ti,sl,L18,R18,nd):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-e0p48"+struct.pack(">QI",ti,sl)).digest()[:8],"big");g8=t8=fl=0
 for _ in range(nd):
  W=[0]*42
  for k in range(16):st,z=r64(st);W[k]=z&M32
  for t in range(16,42):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32
  L=stp(*L18,W[19],K42[19]);R=stp(*R18,W[19],K42[19])
  if((L[0]-R[0])&M32)!=B31 or L[4]!=R[4]:fl+=1
  for r in range(20,27):L=stp(*L,W[r],K42[r]);R=stp(*R,W[r],K42[r])
  if(((L[0]^R[0])|(L[4]^R[4]))&0xFF)==0:t8+=1
  L=stp(*L,W[27],K42[27]);R=stp(*R,(W[27]+B31)&M32,K42[27])
  for r in range(28,42):L=stp(*L,W[r],K42[r]);R=stp(*R,W[r],K42[r])
  if((L[0]^R[0])&0xFF)==0:g8+=1
 return g8,t8,fl
def _ac(ci):
 st=COH[ci//96]^(((ci+1)*0x9E3779B97F4A7C15)&M64);u=[]
 for _ in range(6):st,z=r64(st);u.append(z&M32)
 return _core(u)
def eval_panel():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 rows=[struct.unpack_from("<IIHHHH",raw,16*i)for i in range(288)]
 g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr=tf=0;rs=[]
 for ci,(s1,s0,f1,ff1,f0,ff0)in enumerate(rows):
  pr_=(s1*(f1/D1)+s0*(f0/D0))/SG_REF;t=math.exp(-LAM_LCB);rm=1.0-t;gi=0.0
  for k in range(1,M_MAX):
   t*=LAM_LCB/k
   if t>1e-15:gi+=t*(0.5*(1.0-math.exp(-k*FA*pr_))+0.5*(1.0-math.exp(-k*FB*pr_)))
   rm-=t
  gi+=max(0.0,rm)*(0.5*(1.0-math.exp(-float(M_MAX)*FA*pr_))+0.5*(1.0-math.exp(-float(M_MAX)*FB*pr_)))
  tr+=f1+f0;tf+=ff1+ff0;rs.append((s1+0.5*s0)/SG_REF);g1s.append(gi);cb[ci//96].append(-math.log2(pr_));cg[ci//96].append(gi)
 pdok=int(hashlib.sha256(raw).hexdigest()==EXP_PANEL_SHA)
 d1=1.0-0.01**(1.0/288.0);d2=1.0-(0.01/3.0)**(1.0/96.0);d3=1.0-0.01**(1.0/96.0);l200=math.log(200.0)
 pos=(1.0-d1)*min(g1s)-8e-5;cm=[min(c)for c in cg];ps=(1.0-d2)*(sum(cm)/3.0)-8e-5;cn=min((1.0-d3)*c-8e-5 for c in cm)
 gm=sum(g1s)/288.0;gv=sum((x-gm)**2 for x in g1s)/287.0;peb=max(0.0,gm-math.sqrt(2.0*gv*l200/288.0)-7.0*l200/(3.0*287.0))-8e-5
 ms=[sum(c)/96.0 for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95.0 for i in range(3)];mg=sum(ms)/3.0
 af=(sum(96.0*(m-mg)**2 for m in ms)/2.0)/(sum(95.0*v for v in vs)/285.0)
 t90=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96.0)for i in range(3)for j in range(i+1,3))
 return(288 if pdok else 0),pdok,round(pos,6),round(ps,6),round(peb,6),round(cn,6),round(af,6),round(t90,6),round(tf/float(tr),6),round(sum(rs)/288.0,6)
def main():
 pl=json.loads(sys.stdin.read());pok,pdok,pos,ps,peb,cn,af,t90,f27r,rm=eval_panel();out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]));ag8=at8=rg8=rt8=fl=0
  for sl in(0,1):
   aid=int.from_bytes(hashlib.sha256(sb+b"H6-arch"+struct.pack(">QI",ti,sl)).digest()[:8],"big")%288
   aL,aR=_ac(aid);g8,t8,f0=_eo(sb,ti,sl,aL,aR,8);ag8+=g8;at8+=t8;fl+=f0
   st=int.from_bytes(hashlib.sha256(sb+b"H6-rt"+struct.pack(">QI",ti,sl)).digest()[:8],"big");u=[]
   for _ in range(6):st,z=r64(st);u.append(z&M32)
   rL,rR=_core(u);g8,t8,f1=_eo(sb,ti,sl+10,rL,rR,8);rg8+=g8;rt8+=t8;fl+=f1
  obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":ps,"p_eb99_bg1":peb,"coh_min_p_os99":cn,"anova_F":af,"tost90_b":t90,"f27_given_42r":f27r,"R_mean":rm,"a_g8":ag8,"r_g8":rg8,"fail_cnt":fl,"complete":1}if ti==0 else{"a_g8":ag8,"a_tail8":at8,"r_g8":rg8,"r_tail8":rt8,"fail_cnt":fl,"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
