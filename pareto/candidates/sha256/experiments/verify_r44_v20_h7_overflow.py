import hashlib as H,json as J,math,struct as S,sys
M=0xFFFFFFFF;W8W=0xF48A8346;DW8=0x1070FB1F;ND=0xE165DFC2
rr= lambda x,n:((x>>n)|(x<<(32-n)))&M
S0= lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M
S1= lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
s0= lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
d0= lambda w,d:(s0((w+d)&M)-s0(w))&M
def w8_lo22(a0w,a1c,e0d,mb,mx,ex,c5,c0,d):
 a0=(a0w-d)&M;e0=(a0+e0d)&M;m22=0x3FFFFF
 s0a=S0(a0)&m22;s1e=S1(e0)&m22
 mj=(mb^(mx&a0))&m22;ch=(c5^(e0&ex))&m22
 w1=((a1c&m22)-s0a-mj-s1e-ch)&m22
 return ((((w1>>7)^(w1>>18)^(w1>>3))&0xF)==((c0+d)&0xF))
def w8_hi32(a0w,a1c,e0d,mb,mx,ex,c5,c0,d):
 a0=(a0w-d)&M;e0=(a0+e0d)&M
 w1=((a1c-S0(a0))-(mb^(mx&a0))-S1(e0)-(c5^(e0&ex)))&M
 return int(s0(w1)==((c0+d)&M))
def cp_upper_1sided(k:int,n:int,alpha:float=0.01)->float:
 if n<=0 or k>=n:
  return 1.0
 lg_n1=math.lgamma(n+1)
 lg_j=[math.lgamma(j+1)+math.lgamma(n-j+1) for j in range(k+1)]
 def log_cdf(p:float)->float:
  if p<=0.0:return 0.0
  if p>=1.0:return -1e300
  lp=math.log(p);lq=math.log1p(-p)
  ts=[lg_n1-lg_j[j]+j*lp+(n-j)*lq for j in range(k+1)]
  mx=max(ts)
  return mx+math.log(sum(math.exp(t-mx) for t in ts))
 tgt=math.log(alpha)
 lo=k/float(n)
 hi=min(1.0,(k+1)/float(n)+10.0*math.sqrt(max(k+1,1))/float(n)+0.01)
 for _ in range(36):
  mid=0.5*(lo+hi)
  if log_cdf(mid)>tgt:lo=mid
  else:hi=mid
 return hi
def run_t0(sb:bytes)->dict:
 MMAX=4;KW8=64;N_SUB=256;N_SHOTS=64;N_DR=16
 k22_h=0;tot_s=0;fn_cnt=0;hs=[];trips=0;dh_t=0
 for ti in range(N_SUB):
  k=H.sha256(sb+b"r44-v20-h7-k22-cp99"+S.pack(">Q",ti)).digest()
  K=1+(ti%MMAX);lv=(1<<K)-1;nw=0
  for dr in range(N_DR):
   w=S.unpack("<8I",H.sha256(k+S.pack("<I",dr)).digest())
   for q in range(N_SHOTS):
    d=(dr*2654435761+q*40503)&M
    lo_ok=int(w8_lo22(w[0],w[1],w[2],w[3],w[4],w[5],w[6],w[7],d))
    if q==0 and dr==0:
     a0=(w[0]-d)&M;e0=(a0+w[2])&M
     w1=((w[1]-S0(a0))-(w[3]^(w[4]&a0))-S1(e0)-(w[6]^(e0&w[5])))&M
     c0_pl=(s0(w1)-d)&M
     if not w8_lo22(w[0],w[1],w[2],w[3],w[4],w[5],w[6],c0_pl,d):
      fn_cnt+=1
    k22_h+=lo_ok;nw+=lo_ok;tot_s+=1
  trips+=int(nw>=128);hs.append(nw)
  for i in range(K,MMAX):dh_t+=(lv>>i)&1
 nt=len(hs);ph=k22_h/float(tot_s)
 cp99_k22=cp_upper_1sided(k22_h,tot_s,0.01)
 cp99_trip=cp_upper_1sided(trips,nt,0.01)
 mu=sum(hs)/float(nt);rt=trips/float(nt)
 muf_k22=MMAX*KW8*float(1<<52)*cp99_k22
 cap_k22=17.0*float(1<<52)
 t_k22=max(cap_k22-muf_k22,1e-12)
 vm_k22=MMAX*muf_k22
 cant_k22=vm_k22/(vm_k22+t_k22*t_k22)
 bern_k22=(t_k22*t_k22)/(2.0*(vm_k22+MMAX*t_k22/3.0))/math.log(2.0)
 muf_w16=MMAX*KW8*65536.0/(2.0**32)
 markov_w16=muf_w16/2048.0
 return {"w8_anchor_ok":int(d0(W8W,DW8)==ND),"k22_p_hat":round(ph,6),"k22_cp99_ub":round(cp99_k22,6),"k22_shots":tot_s,"k22_hits":k22_h,"k22_fn_planted":fn_cnt,"red_subwindows":nt,"red_trips":trips,"red_trip_rate":round(rt,6),"red_trip_cp99_ub":round(cp99_trip,6),"full_k22_cantelli_ub":round(cant_k22,12),"full_k22_bern_m_log2":int(bern_k22),"full_w16_markov_ub":round(markov_w16,10),"dummy_slot_hits":dh_t,"h7_overflow_ok":int(dh_t==0 and fn_cnt==0 and d0(W8W,DW8)==ND and cp99_k22<0.070 and cant_k22<1e-6),"complete":1,}
def main():
 trs=J.loads(sys.stdin.read()).get("trials",[])
 t0=run_t0(bytes.fromhex(str(trs[0]["seed"])) if trs else b"")
 out=[{"trial":int(tr.get("trial",tr.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":t0 if int(tr.get("trial",tr.get("trial_index",0)))==0 else {"complete":1}} for tr in trs]
 sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
