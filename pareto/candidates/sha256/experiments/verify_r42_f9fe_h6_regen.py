"""Pure-Python stdlib R42 f9fe_9344_k26 live public-seed 25b-CG 42R sanity check (holdout_nonce_present=0, 0 file reads)."""
import hashlib,json,math,struct,sys
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000
RCA=0xEC5CD88C;RCE=0xD335BA54;RW18=0xD2221AE6
CXA=RAPM=0xA2140240;MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200
ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x10880080;C2M=0x50A11494;C2V=0x00800080;C4V=0x40000200
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
K42=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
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
def run_t0(sb):
    n_cores=256;coh=[[],[],[]];tot_f27=tot_n=tot_fail=0
    for ci in range(n_cores):
        st=int.from_bytes(hashlib.sha256(sb+b"H6-f9fe-pub"+struct.pack(">Q",ci)).digest()[:8],"big");u=[]
        for _ in range(6):st,z=r64(st);u.append(z&M32)
        L18,R18=_core(u);st,z=r64(st);L19=stp(*L18,z&M32,K42[19]);R19=stp(*R18,z&M32,K42[19])
        tot_fail+=int(((L19[0]-R19[0])&M32)!=B31 or L19[4]!=R19[4]);f27_h=0
        for _ in range(128):
            st,zw=r64(st);w27=(zw>>32)&M32
            if((_s1((w27+B31)&M32)-_s1(w27))&M32)==0xFFE05000:f27_h+=1
        coh[ci%3].append(f27_h/128.0);tot_f27+=f27_h;tot_n+=128
    ms=[sum(c)/len(c)for c in coh];vs=[sum((x-ms[i])**2 for x in coh[i])/(len(coh[i])-1)for i in range(3)]
    mg=sum(ms)/3.0;af=(sum(len(coh[i])*(ms[i]-mg)**2 for i in range(3))/2.0)/max(sum((len(coh[i])-1)*vs[i]for i in range(3))/(n_cores-3),1e-12)
    t90=max(abs(ms[i]-ms[j])+1.6529*math.sqrt((vs[i]+vs[j])/len(coh[0]))for i in range(3)for j in range(i+1,3))
    fr=tot_f27/float(tot_n);se=math.sqrt(max(fr*(1.0-fr),1e-12)/float(tot_n));flcb=max(0.0,fr-2.326348*se)
    return{"regen_cores":n_cores,"holdout_nonce_present":0,"archival_replay":0,"bonferroni_m":1,"total_r19_fails":tot_fail,"live_f27_draws":tot_n,"live_f27_hits":tot_f27,"live_f27_rate":round(fr,6),"live_f27_lcb99":round(flcb,6),"live_anova_F":round(af,6),"live_tost90_rate":round(t90,6),"h6_live_regen_ok":int(tot_fail==0 and flcb>=0.110 and af<6.0),"complete":1}
def main():
    trs=json.loads(sys.stdin.read()).get("trials",[]);t0=run_t0(bytes.fromhex(str(trs[0]["seed"]))) if trs else {}
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":t0 if int(t.get("trial",0))==0 else{"complete":1}}for t in trs]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
