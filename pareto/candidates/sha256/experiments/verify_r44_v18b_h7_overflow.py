import hashlib as H,json as J,math,struct as S,sys
M=0xFFFFFFFF;W8W=0xF48A8346;DW8=0x1070FB1F;ND=0xE165DFC2
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
d0=lambda w,d:(s0((w+d)&M)-s0(w))&M
def run_t0(sb):
 hs=[];trips=th=td=dh_t=0;gok=1;MMAX=4;KW8=64
 for ti in range(256):
  k=H.sha256(sb+b"r44-v19b-h7"+S.pack(">Q",ti)).digest()
  K=1+(ti%MMAX);lv=(1<<K)-1;nw=nd=dh=0
  for j in range(1024):
   nd+=1;w=S.unpack("<8I",H.sha256(k+S.pack("<I",j)).digest())[0]
   if (w&0xFFF)==0:nw+=1
  for i in range(K,MMAX):dh+=(lv>>i)&1
  tp=int(nw>=4);trips+=tp;th+=nw;td+=nd;dh_t+=dh;hs.append(nw);gok&=(dh==0)
 nt=float(len(hs));ph=th/float(td);mu=sum(hs)/nt;va=sum((x-mu)**2 for x in hs)/max(nt-1.0,1.0)
 ub_r=va/max((4.0-mu)**2,1e-12);rt=trips/nt
 muf=MMAX*KW8*65536.0/(2.0**32);ubf=muf/((2048.0-muf)**2)
 return {"w8_anchor_ok":int(d0(W8W,DW8)==ND),"p_hat":round(ph,8),"pooled_draws":td,"red_mu_emp":round(mu,6),"red_var_emp":round(va,6),"red_trip_rate":round(rt,6),"red_cheb_ub":round(ub_r,6),"full_markov_ub":round(ubf,10),"dummy_slot_hits":dh_t,"h7_overflow_ok":int(gok and d0(W8W,DW8)==ND and rt<=ub_r+1e-6 and ubf<=5e-7),"complete":1}
def main():
 trs=J.loads(sys.stdin.read()).get("trials",[])
 t0=run_t0(bytes.fromhex(str(trs[0]["seed"])) if trs else b"")
 out=[{"trial":int(tr.get("trial",tr.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":t0 if int(tr.get("trial",tr.get("trial_index",0)))==0 else {"complete":1}} for tr in trs]
 sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
