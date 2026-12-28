import hashlib as H,json as J,math,struct as S,sys
M=0xFFFFFFFF
IV0=int((2**0.5%1)*(1<<32))
P_MODEL=335872.0/4294967296.0
P_F67_MODEL=(38912.0/4294967296.0)*(68174464.0/4294967296.0)
def chk1_w6_lin12_fast(a3,b42,a42,cg,mb,mx,cb,cx,c6):
 sg0=(a42+cg)&0x3FF
 mj0=(mb^(mx&a3))&0x3FF
 ch0=(cb^(cx&sg0))&0x3FF
 w0=(c6-b42+mj0-ch0)&0x3FF
 if ((w0>>7)&(w0>>9)&1)==0:
  return 0
 sg=(a42+cg)&M
 w=(c6-b42+(mb^(mx&a3))-(cb^(cx&sg)))&M
 b=(w>>20)|((~w)>>7)|((~w)>>9)|((~w)>>14)|((~w)>>18)|((~w)>>24)
 b|=((w>>0)^(w>>17)^1)|((w>>5)^(w>>15)^1)|((w>>8)^(w>>29)^1)
 b|=((w>>10)^(w>>21)^1)|((w>>10)^(w>>25)^1)
 b|=((w>>5)^(w>>10)^(w>>22)^(w>>26))
 u_or=((~w)>>27)|((~w)>>31)
 b|=((w>>22)&((w>>1)|(w>>5)|((~w)>>10)|(w>>11)|u_or))|((w>>10)&u_or)
 return (b&1)^1
def cp_upper_1sided(k:int,n:int,alpha:float=0.01)->float:
 if n<=0 or k>=n:
  return 1.0
 lg_n1=math.lgamma(n+1)
 lg_j=[math.lgamma(j+1)+math.lgamma(n-j+1) for j in range(k+1)]
 def log_cdf(p:float)->float:
  if p<=0.0:return 0.0
  if p>=1.0:return -1e300
  lp,lq=math.log(p),math.log1p(-p)
  ts=[lg_n1-lg_j[j]+j*lp+(n-j)*lq for j in range(k+1)]
  mx=max(ts)
  return mx+math.log(sum(math.exp(t-mx) for t in ts))
 tgt=math.log(alpha)
 lo=k/float(n)
 hi=min(1.0,(k+1)/float(n)+10.0*math.sqrt(max(k+1,1))/float(n)+0.01)
 for _ in range(56):
  mid=0.5*(lo+hi)
  if log_cdf(mid)>tgt:lo=mid
  else:hi=mid
 return hi
def cant_bern(mu:float,cap:float,m_max:int):
 t=cap-mu
 vm=float(m_max)*mu
 return vm/(vm+t*t),(t*t)/(2.0*(vm+float(m_max)*t/3.0))/math.log(2.0)
D= lambda k,i:S.unpack("<8I",H.sha256(k+S.pack("<I",i)).digest())
def run_t0_pool(sb:bytes)->dict:
 M_MAX=24;N_SUB=64;N_DR=4608
 hs=[];tot_h=0;tot_d=0;dh_t=0;spill=0
 for ti in range(N_SUB):
  k=H.sha256(sb+b"r42-v19x-h7-spill-cp99"+S.pack(">Q",ti)).digest()
  K=19 if ti==0 else 1+(ti%M_MAX)
  lv=(1<<K)-1
  cores=[D(k,i)[:6] for i in range(K)]
  nw=0;dh=0
  for j in range(0,N_DR,4):
   sw=D(k,100+(j>>2))
   for q in range(4):
    b42,a42=sw[q],sw[q+4]
    a3=(a42+IV0)&M
    hm=0
    for ci in range(K):
     c0,c1,c2,c3,c4,c5=cores[ci]
     if chk1_w6_lin12_fast(a3,b42,a42,c0,c1,c2,c3,c4,c5):
      hm|=1<<ci
    hit=hm&lv
    if hit:nw+=hit.bit_count()
    if hm&~lv:dh+=(hm&~lv).bit_count()
  if nw>=32:spill+=1
  tot_h+=nw;tot_d+=N_DR*K;dh_t+=dh;hs.append(nw)
 ph=tot_h/float(tot_d)
 cp99_p=cp_upper_1sided(tot_h,tot_d,0.01)
 N_MAC=M_MAX*float(1<<34)
 cn10,bm10=cant_bern(N_MAC*0.25,108e9,M_MAX)
 cn18,bm18=cant_bern(N_MAC*0.03125,14.5e9,M_MAX)
 cnw7,bmw7=cant_bern(N_MAC*P_MODEL,1.28e9,M_MAX)
 cnf6,bmf6=cant_bern(N_MAC*P_F67_MODEL,12582912.0,M_MAX)
 cn_cp99,bm_cp99=cant_bern(N_MAC*cp99_p,1.28e9,M_MAX)
 return {"lin12_p_model":round(P_MODEL,8),"lin12_p_hat":round(ph,8),"lin12_cp99_ub":round(cp99_p,8),"pooled_core_draws":tot_d,"pooled_hits":tot_h,"dummy_slot_hits":dh_t,"red_spill_events":spill,"cant_chk10":round(cn10,10),"cant_chk18":round(cn18,10),"cant_w7_16x":round(cnw7,12),"cant_f67_16x":round(cnf6,11),"cant_union_4caps":round(cn10+cn18+cnw7+cnf6,10),"bern_m_min_log2":int(min(bm10,bm18,bmw7,bmf6)),"cant_w7_from_cp99":round(cn_cp99,12),"h7_overflow_ok":int(dh_t==0 and (cn10+cn18+cnw7+cnf6)<1e-6 and min(bm10,bm18,bmw7,bmf6)>100000),"complete":1,}
def main():
 trs=J.loads(sys.stdin.read()).get("trials",[])
 sb0=bytes.fromhex(str(trs[0]["seed"])) if trs else b""
 t0_obs=run_t0_pool(sb0)
 out=[{"trial":int(tr.get("trial",tr.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":t0_obs if int(tr.get("trial",tr.get("trial_index",0)))==0 else {"complete":1}} for tr in trs]
 sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":
 main()
