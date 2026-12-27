import hashlib,json,math,struct,sys,time
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;EID=b"r41-v6h-h11-poisson-mark"
def r64(st):st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return st,z^(z>>31)
def run_trial(sb,ti):
 st=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
 # Part A: Multi-window Phase-1 arrival dispersion & key uniqueness (H11)
 n_win=64 if ti==0 else 16;n_sub=16;wins=[];marks=[]
 for _ in range(n_win):
  c=0
  for _ in range(n_sub):
   st,z=r64(st)
   if (z&31)==0: c+=1;marks.append((z>>32)&M)
  wins.append(c)
 mw=sum(wins)/float(n_win);vw=sum((x-mw)**2 for x in wins)/float(n_win-1) if n_win>1 else 0.0
 disp=round(vw/mw,4) if mw>0 else 0.0
 kcol=len(marks)-len(set(marks))
 # Part B: Reduced-scale Campbell Compound-Poisson shared-draw vs empirical union + genuine same-draw overlap
 n_rep=64 if ti==0 else 16;emp_wins=ovl_dr=tot_dr=0;lam_r=16.0;mu_k=16.0/4096.0
 camp_th=round(1.0-math.exp(-lam_r*(1.0-math.exp(-mu_k))),6)
 for _ in range(n_rep):
  bank=set();b8={}
  for _ in range(256):
   st,z=r64(st)
   if (z&15)==0:
    k12=(z>>16)&0xFFF;bank.add(k12);k8=k12&0xFF;b8[k8]=b8.get(k8,0)+1
  hit=0
  for _ in range(16):
   st,z=r64(st);k=z&0xFFF;tot_dr+=1
   if k in bank: hit=1
   if b8.get(k&0xFF,0)>=2: ovl_dr+=1
  emp_wins+=hit
 return {"h11_wins":n_win,"h11_arr_sum":sum(wins),"h11_disp":disp,"h11_key_col":kcol,"h11_camp_rep":n_rep,"h11_camp_emp":round(emp_wins/float(n_rep),6),"h11_camp_th":camp_th,"h11_ovl_draws":ovl_dr,"h11_ovl_rate":round(ovl_dr/float(tot_dr),6),"complete":1}
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":run_trial(bytes.fromhex(str(tr["seed"])),ti)})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r41_v6h_h11_poisson] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
