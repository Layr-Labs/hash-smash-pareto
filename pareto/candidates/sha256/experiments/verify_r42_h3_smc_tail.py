import hashlib,json,math,struct,sys,time
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;EID=b"r42-v4-h1-h2-live"
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K42=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MAJ(a,b,c))&M
 return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def c42(cv,blk):
 W=list(blk)
 for t in range(16,42): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 a,b,c,d,e,f,g,h=cv
 for r in range(42): a,b,c,d,e,f,g,h=stp(a,b,c,d,e,f,g,h,W[r],K42[r])
 return tuple((cv[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h)))
def r64(st):st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return st,z^(z>>31)
EX_S6=(3437803920,1120123605,320762999,2976736811,1175637048,965499039,1748586150,3181999166)
DW6=0x81544080;DW7=1044847905;NEG_DW14=0xDF37EF5E;T7=0x00000100
def run_trial(sb,ti):
 st=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
 nw=32 if ti==0 else 2;sw=64 if ti==0 else 32
 bit_cnt=[0]*32;col16=col24=par_err=f6_cnt=f7_cnt=w16_cnt=jnt_cnt=tot_dr=0
 a9,a8,a7,a6,e9,e8,e7,e6=EX_S6
 a5=(e9-((a9-S0(a8)-MAJ(a8,a7,a6))&M))&M;a4=(e8-((a8-S0(a7)-MAJ(a7,a6,a5))&M))&M
 tg=(a4,a5,a6,a7,a8,a9)
 for wi in range(nw):
  pf=[]
  for _ in range(15): st,z=r64(st);pf.append(z&M)
  st,z=r64(st);w15_hi=z&0xFFFF0000
  ha,hb,hc,hd,he,hf,hg,hh=IV
  for r in range(15): ha,hb,hc,hd,he,hf,hg,hh=stp(ha,hb,hc,hd,he,hf,hg,hh,pf[r],K42[r])
  seen16={};seen24={}
  for j in range(sw):
   w15=w15_hi|j;W=pf+[w15]
   for t in range(16,42): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
   a,b,c,d,e,f,g,h=ha,hb,hc,hd,he,hf,hg,hh
   for r in range(15,42): a,b,c,d,e,f,g,h=stp(a,b,c,d,e,f,g,h,W[r],K42[r])
   cv1=tuple((IV[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h)))
   if wi==0 and j<2:
    if cv1!=c42(IV,pf+[w15]): par_err+=1
   tot_dr+=1;v0=cv1[0]
   for bt in range(32):
    if (v0>>bt)&1: bit_cnt[bt]+=1
   k16=v0&0xFFFF;k24=v0&0xFFFFFF
   col16+=seen16.get(k16,0);seen16[k16]=seen16.get(k16,0)+1
   col24+=seen24.get(k24,0);seen24[k24]=seen24.get(k24,0)+1
   sa,sb_,sc,sd,se,sf,sg,sh=cv1;w05=[]
   for r in range(6):
    t2=(S0(sa)+MAJ(sa,sb_,sc))&M;t1=(tg[r]-t2)&M;wr=(t1-sh-S1(se)-CH(se,sf,sg)-K42[r])&M
    w05.append(wr);sa,sb_,sc,sd,se,sf,sg,sh=stp(sa,sb_,sc,sd,se,sf,sg,sh,wr,K42[r])
   w6p=(0x2E084290+e6+CH(e9,e8,e7)-sh-CH(e9,e8,sg))&M;w7p=(0x30F99C84+e7-sg)&M
   ok_f6=int(((s0((w6p+DW6)&M)-s0(w6p)-NEG_DW14)&0x3)==0)
   ok_f7=int(((s0((w7p+DW7)&M)-s0(w7p)-T7)&0x3)==0)
   ok_w16=int((((s0(w05[1])+w05[0])&0x3)==0))
   f6_cnt+=ok_f6;f7_cnt+=ok_f7;w16_cnt+=ok_w16
   if ok_f6 and ok_f7 and ok_w16: jnt_cnt+=1
 sd_b=math.sqrt(0.25*tot_dr);max_z=round(max(abs(c-0.5*tot_dr)/sd_b for c in bit_cnt),4)
 exp_jnt=round((f6_cnt*f7_cnt*w16_cnt)/float(tot_dr*tot_dr),4) if tot_dr else 0.0
 jnt_rat=round(jnt_cnt/exp_jnt,4) if exp_jnt>0.0 else 0.0
 return {"h1_draws":tot_dr,"h1_par_err":par_err,"h1_max_bit_z":max_z,"h1_col16":col16,"h1_col24":col24,"h2_f6_lo2":f6_cnt,"h2_f7_lo2":f7_cnt,"h2_w16_lo2":w16_cnt,"h2_joint":jnt_cnt,"h2_exp_jnt":exp_jnt,"h2_jnt_ratio":jnt_rat,"complete":1}
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":run_trial(bytes.fromhex(str(tr["seed"])),ti)})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r42_h3_smc_tail] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
