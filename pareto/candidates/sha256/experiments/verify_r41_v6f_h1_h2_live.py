import hashlib,json,math,struct,sys,time
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;EID=b"r41-v6f-h1-h2-live"
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K41=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MAJ(a,b,c))&M
 return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def c41(cv,blk):
 W=list(blk)
 for t in range(16,41): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 a,b,c,d,e,f,g,h=cv
 for r in range(41): a,b,c,d,e,f,g,h=stp(a,b,c,d,e,f,g,h,W[r],K41[r])
 return tuple((cv[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h)))
def r64(st):st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return st,z^(z>>31)
# Fixed R4106 sample S_5 anchor targets (a3..a8) for live online Block-1 W[0..4] back-solve
EX_S5=(0x7928238D,0x3D62B705,0xA44D363F,0xE571019B,0x493D951C,0xB1348573,0x859A7F0C,0x2C54391A)
DW5=0x81544080;NEG_DW13=0xDF37EF5E
def run_trial(sb,ti):
 st=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
 nw=8 if ti==0 else 1;sw=64 if ti==0 else 16
 bit_cnt=[0]*32;col16=col24=par_err=f5_cnt=w15_cnt=sg_cnt=jnt_cnt=tot_dr=0
 a8,a7,a6,a5,e8,e7,e6,e5=EX_S5
 a4=(e8-((a8-S0(a7)-MAJ(a7,a6,a5))&M))&M;a3=(e7-((a7-S0(a6)-MAJ(a6,a5,a4))&M))&M
 tg=(a3,a4,a5,a6,a7)
 for wi in range(nw):
  pf=[]
  for _ in range(15): st,z=r64(st);pf.append(z&M)
  st,z=r64(st);w15_hi=z&0xFFFF0000
  # Hoisted r=0..14 state
  ha,hb,hc,hd,he,hf,hg,hh=IV
  for r in range(15): ha,hb,hc,hd,he,hf,hg,hh=stp(ha,hb,hc,hd,he,hf,hg,hh,pf[r],K41[r])
  seen16={};seen24={}
  for j in range(sw):
   w15=w15_hi|j;W=pf+[w15]
   for t in range(16,41): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
   a,b,c,d,e,f,g,h=ha,hb,hc,hd,he,hf,hg,hh
   for r in range(15,41): a,b,c,d,e,f,g,h=stp(a,b,c,d,e,f,g,h,W[r],K41[r])
   cv1=tuple((IV[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h)))
   if wi==0 and j<2:
    if cv1!=c41(IV,pf+[w15]): par_err+=1
   tot_dr+=1;v0=cv1[0]
   for bt in range(32):
    if (v0>>bt)&1: bit_cnt[bt]+=1
   k16=v0&0xFFFF;k24=v0&0xFFFFFF
   col16+=seen16.get(k16,0);seen16[k16]=seen16.get(k16,0)+1
   col24+=seen24.get(k24,0);seen24[k24]=seen24.get(k24,0)+1
   # H2 live online Block-1 W[0..4] back-solve & marginal-vs-joint reduced fiber check
   sa,sb_,sc,sd,se,sf,sg,sh=cv1;w04=[]
   for r in range(5):
    t2=(S0(sa)+MAJ(sa,sb_,sc))&M;t1=(tg[r]-t2)&M;wr=(t1-sh-S1(se)-CH(se,sf,sg)-K41[r])&M
    w04.append(wr);sa,sb_,sc,sd,se,sf,sg,sh=stp(sa,sb_,sc,sd,se,sf,sg,sh,wr,K41[r])
   w5p=(0x2E084290+e5+CH(e8,e7,e6)-sh-CH(e8,e7,sg))&M
   ok_f5=int(((s0((w5p+DW5)&M)-s0(w5p)-NEG_DW13)&0xF)==0)
   ok_w15=int((((s0(w04[1])+w04[0])&0xF)==0))
   ok_sg=int((((s0(w04[3])+w04[2])&0xF)==0))
   f5_cnt+=ok_f5;w15_cnt+=ok_w15;sg_cnt+=ok_sg
   if ok_f5 and ok_w15 and ok_sg: jnt_cnt+=1
 sd_b=math.sqrt(0.25*tot_dr)
 max_z=round(max(abs(c-0.5*tot_dr)/sd_b for c in bit_cnt),4)
 return {"h1_draws":tot_dr,"h1_par_err":par_err,"h1_max_bit_z":max_z,"h1_col16":col16,"h1_col24":col24,"h2_f5_lo4":f5_cnt,"h2_w15_lo4":w15_cnt,"h2_sg_lo4":sg_cnt,"h2_joint":jnt_cnt,"complete":1}
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":run_trial(bytes.fromhex(str(tr["seed"])),ti)})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r41_v6f_h1_h2_live] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
