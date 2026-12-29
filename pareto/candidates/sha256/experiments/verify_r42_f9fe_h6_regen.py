import hashlib as H,json as J,math as M,struct as S,sys
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000
RCA=0xEC5CD88C;RCE=0xD335BA54;RW18=0xD2221AE6
CXA=RAPM=0xA2140240;MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200
ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x10880080;C2M=0x50A11494;C2V=0x00800080;C4V=0x40000200
IMG13=(0xFFE05000,0xFFDFD000)
_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))]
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
def one_core(sb,ci,nd):
 st=int.from_bytes(H.sha256(sb+b"H6-f9fe-pub"+S.pack(">Q",ci)).digest()[:8],"big");u=[]
 for _ in range(6):st,z=r64(st);u.append(z&M32)
 L18,R18=_core(u);tgt=IMG13[ci&1];fh=fl=0
 for _ in range(nd):
  W=[0]*28
  for k in range(16):st,zw=r64(st);W[k]=zw&M32
  for t in range(16,28):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32
  L19=stp(*L18,W[19],K42[19]);R19=stp(*R18,W[19],K42[19])
  fl+=int(((L19[0]-R19[0])&M32)!=B31 or L19[4]!=R19[4])
  if((_s1((W[27]+B31)&M32)-_s1(W[27]))&M32)==tgt:fh+=1
 return fh,fl
def main():
 trs=J.loads(sys.stdin.read()).get("trials",[]);rows=[];coh=[[],[],[]];tf=tn=tfl=0
 for tr in trs:
  ti=int(tr.get("trial",0));sb=bytes.fromhex(str(tr["seed"]));nd=32
  fh,fl=one_core(sb,ti,nd);coh[ti%3].append(fh/float(nd));tf+=fh;tn+=nd;tfl+=fl;rows.append((ti,fh,fl,nd))
 nc=len(rows);fr=tf/float(max(tn,1));se=M.sqrt(max(fr*(1.0-fr),1e-12)/float(max(tn,1)));flcb=max(0.0,fr-2.326348*se)
 if nc>=6 and all(len(c)>1 for c in coh):
  ms=[sum(c)/len(c)for c in coh];vs=[sum((x-ms[i])**2 for x in coh[i])/(len(coh[i])-1)for i in range(3)]
  mg=sum(ms)/3.0;af=(sum(len(coh[i])*(ms[i]-mg)**2 for i in range(3))/2.0)/max(sum((len(coh[i])-1)*vs[i]for i in range(3))/(nc-3),1e-12)
 else:af=0.0
 out=[]
 for ti,fh,fl,nd in rows:
  obs={"regen_cores":nc,"total_r19_fails":tfl,"live_f27_draws":tn,"live_f27_hits":tf,"live_f27_rate":round(fr,6),"live_f27_lcb99":round(flcb,6),"live_anova_F":round(af,6),"t0_f27_hits":fh,"t0_r19_fails":fl,"h6_live_regen_ok":int(tfl==0 and(tn<512 or flcb>=0.105))}if ti==0 else{"f27_draws":nd,"f27_hits":fh,"r19_fails":fl}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
