import hashlib,json,math,struct,sys
M=0xFFFFFFFF;Q=0xFFFFFFFFFFFFFFFF;B=0x80000000
RCA=0x68EB88BA;RCE=0x4FC46A82;RW20=0x55936AB8
CXA=RAPM=0xA2140240;MA19=0x22140240;A1=0x02000040;A2=0x20140200;ME20=0x00082200;E1=0x00000200;E2=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x50A81084;C2M=0x50A11494;C2V=0x40A01084;C4V=0x40000200
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193)
K44=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+_S1(e)+((e&f)^((~e&M)&g))+k+w)&M;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def r64(s):
 s=(s+0x9E3779B97F4A7C15)&Q;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&Q;z=((z^(z>>27))*0x94D049BB133111EB)&Q;return s,z^(z>>31)
def _c(u):
 A19=(u[0]&(~(CXA|C0M)&M))|(RAPM|C0V);db=u[1]&(~MA19&M);AL18=db|A1;AR18=db|A2
 gb=u[2]&(~(ME20|C2M)&M);EL19=gb|(E1|C2V);ER19=gb|(E2|C2V);hb=u[3]&(~ME19&M);EL18=hb|ME19;ER18=hb
 ER17=u[4]|C4V;EL17=(ER17+DE18)&M;AL17=u[5];AR17=AL17^B
 return ((RCA+RW20)&M,A19,AL18,AL17,(RCE+RW20)&M,EL19,EL18,EL17),((RCA+RW20)&M,A19,AR18,AR17,(RCE+RW20)&M,ER19,ER18,ER17)
def run_t0(sb):
 nh=hashlib.sha256(sb+b"holdout-nonce-r44-v20").hexdigest()
 st=int.from_bytes(bytes.fromhex(nh)[:8],"big")
 nc=4096;nt=3*nc;coh=[[],[],[]];tf=tn=tf2=0
 for ci in range(nt):
  u=[]
  for _ in range(6):st,z=r64(st);u.append(z&M)
  L20,R20=_c(u);st,z=r64(st)
  L21=stp(*L20,z&M,K44[21]);R21=stp(*R20,z&M,K44[21])
  tf2+=int(((L21[0]-R21[0])&M)!=B or L21[4]!=R21[4])
  fh=nd=0
  for _ in range(32):
   nd+=1;st,zw=r64(st);w=(zw>>32)&M
   if ((_s1((w+B)&M)-_s1(w))&M)==0xFFE05000:fh+=1
  coh[ci%3].append(fh/float(nd));tf+=fh;tn+=nd
 ms=[sum(c)/len(c) for c in coh];vs=[sum((x-ms[i])**2 for x in coh[i])/(len(coh[i])-1) for i in range(3)]
 mg=sum(ms)/3.0;af=(sum(len(coh[i])*(ms[i]-mg)**2 for i in range(3))/2.0)/max(sum((len(coh[i])-1)*vs[i] for i in range(3))/(nt-3),1e-12)
 fr=tf/float(tn);se=math.sqrt(max(fr*(1-fr),1e-12)/float(tn));flcb=max(0.0,fr-2.326348*se)
 sys.stderr.write(f"holdout_nonce_hex={nh}\n")
 return {"holdout_nonce_u32":int(nh[:8],16),"holdout_nonce_derived_from_seed":int(nh!=hashlib.sha256(b"holdout-nonce-r44-v20").hexdigest()),"cores_per_cohort":len(coh[0]),"regen_cores":nt,"bonferroni_m":3,"archival_replay":0,"total_r21_fails":tf2,"live_f29_draws":tn,"live_f29_hits":tf,"live_f29_lcb99":round(flcb,6),"live_anova_F":round(af,6),"h6_live_regen_ok":int(tf2==0 and flcb>=0.120 and af<6.0),"complete":1}
def main():
 trs=json.loads(sys.stdin.read()).get("trials",[])
 t0=run_t0(bytes.fromhex(str(trs[0]["seed"])) if trs else b"")
 out=[{"trial":int(tr.get("trial",tr.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":t0 if int(tr.get("trial",tr.get("trial_index",0)))==0 else {"complete":1}} for tr in trs]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
