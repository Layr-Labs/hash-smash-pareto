"""R42 dW[7]==0 B5_K20 H6 288-core panel replay (M=101, lam=97.67, F6=17536, F7=2^32, min5>=0.3910) + Arm A/R 42R check."""
import base64,hashlib,json,math,struct,sys,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000
RCA=0xEC5CD88C;RCE=0xD335BA54;RW18=0xD2221AE6;RW17=0x888C82C3;DW17=0x11002000;DW16=0xF9FE0000
CXA=RAPM=0xA2140240;MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200
ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x10880080;C2M=0x50A11494;C2V=0x00800080;C4V=0x40000200
B5_M=(0xFABD1ED5,0x62150240,0x56BDB7BC,0x60051600,0x40011600,0x40010000)
B5_V=(0x00000800,0x40010000,0x00140028,0x00001400,0,0)
D1=float(3*(1<<37));D0=float(1<<37);SG_REF=190464.0;F6=17536.0;F7=4294967296.0
R42_G_MACRO=5317408581078969164496896;LAM_LCB=97.67;M_MAX=101
EXP_PANEL_SHA="9d2a7883cc77db57a69304b6aac67d176a8366659e40b64fec1d64e5af966dc0"
PANEL_B64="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"
FA=float(R42_G_MACRO)*float(1<<34)*(F6*F7*SG_REF*0.125)/(2.0**160)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
K42=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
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
 st=int.from_bytes(hashlib.sha256(sb+b"H6-dw7z"+struct.pack(">QI",ti,sl)).digest()[:8],"big");g8=fl=0
 for _ in range(nd):
  W=[0]*42
  for k in range(16):st,z=r64(st);W[k]=z&M32
  for t in range(16,42):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32
  L=stp(*L18,W[19],K42[19]);R=stp(*R18,W[19],K42[19])
  if((L[0]-R[0])&M32)!=B31 or L[4]!=R[4]:fl+=1
  for r in range(20,27):L=stp(*L,W[r],K42[r]);R=stp(*R,W[r],K42[r])
  L=stp(*L,W[27],K42[27]);R=stp(*R,(W[27]+B31)&M32,K42[27])
  for r in range(28,42):L=stp(*L,W[r],K42[r]);R=stp(*R,W[r],K42[r])
  if((L[0]^R[0])&0xFF)==0:g8+=1
 return g8,fl
def eval_panel():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 rows=[struct.unpack_from("<IIHHHH",raw,16*i)for i in range(288)]
 g1s=[];cg=[[],[],[]];tr=tf=0
 for ci,(s1,s0,e1,e0,f27s,f27p)in enumerate(rows):
  pr_=(s1*(e1/D1)+s0*(e0/D0))/SG_REF;t=math.exp(-LAM_LCB);rm=1.0-t;gi=0.0
  for k in range(1,M_MAX):
   t*=LAM_LCB/k
   if t>1e-15:gi+=t*(1.0-math.exp(-k*FA*pr_))
   rm-=t
  gi+=max(0.0,rm)*(1.0-math.exp(-float(M_MAX)*FA*pr_))
  tr+=e1+e0;tf+=f27p;g1s.append(gi);cg[ci//96].append(gi)
 pdok=int(hashlib.sha256(raw).hexdigest()==EXP_PANEL_SHA)
 d1=1.0-0.01**(1.0/288.0);d2=1.0-(0.01/3.0)**(1.0/96.0);d3=1.0-0.01**(1.0/96.0);d10=1.0-0.001**(1.0/288.0);l200=math.log(200.0)
 pos=(1.0-d1)*min(g1s)-8e-5;cm=[min(c)for c in cg];ps=(1.0-d2)*(sum(cm)/3.0)-8e-5;cn=min((1.0-d3)*c-8e-5 for c in cm);b10=(1.0-d10)*min(g1s)-8e-5
 gm=sum(g1s)/288.0;gv=sum((x-gm)**2 for x in g1s)/287.0;peb=max(0.0,gm-math.sqrt(2.0*gv*l200/288.0)-7.0*l200/(3.0*287.0))-8e-5
 return(288 if pdok else 0),pdok,round(pos,6),round(ps,6),round(peb,6),round(cn,6),round(b10,6),round(tf/float(tr),6)
def main():
 pl=json.loads(sys.stdin.read());pok,pdok,pos,ps,peb,cn,b10,f27r=eval_panel();out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]));rg8=fl=0
  st=int.from_bytes(hashlib.sha256(sb+b"H6-rt-dw7z"+struct.pack(">Q",ti)).digest()[:8],"big");u=[]
  for _ in range(8):st,z=r64(st);u.append(z&M32)
  rL,rR=_core(u);g8,f1=_eo(sb,ti,0,rL,rR,8);rg8+=g8;fl+=f1
  obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":ps,"p_eb99_bg1":peb,"coh_min_p_os99":cn,"bonf10_os_1f":b10,"f27_pair_given_42r":f27r,"r_g8":rg8,"fail_cnt":fl,"single_csv_replay_not_256_iid":1,"independent_panel_count":1,"adds_statistical_power_per_trial":0,"complete":int(pdok and fl==0 and min(pos,ps,peb,cn,b10)>=0.39)}if ti==0 else{"r_g8":rg8,"fail_cnt":fl,"adds_statistical_power":0,"complete":int(fl==0)}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
