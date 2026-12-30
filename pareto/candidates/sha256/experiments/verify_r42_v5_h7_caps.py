import hashlib,json,math,sys
PW,NS,SB=20062266813803,259407338536540570,4194304
GM,DR=100566593710347785666035712,17592186044416
CF,CW,CG,MP=120000000,256,4,4.217028617858887e-06
WO=NS*SB*10;NB=SB*10/1000.0
F6=(71352244343, 36032883394, 18196606115, 9189286089, 4640589475, 2343497685)
P1W=(('F14', 1604626917732573312, 1.533746e+18), ('EQ12', 2251799813685248, 661354500000000.0), ('R11', 1099511627776, 20787790000.0), ('R10', 67108864, 238729.5), ('S3', 256, 0.002), ('R8', 2048, 0.002), ('F7', 16384, 0.002))
P1S=(('QHI', 498.843, 423.6811, 750.1066), ('Q', 418.596, 373.281, 439.7824), ('P15', 268.416, 220.1506, 487.1735), ('P16', 1439.195, 1264.3927, 1715.0), ('EX1', 1643.399, 1391.7419, 2514.3602), ('AHI', 1191.744, 1046.2159, 1428.4743), ('AEXG', 919.965, 771.9452, 1483.8276), ('ALO', 1414.632, 1233.3403, 1786.9226), ('B4', 34.826, 31.9873, 26.6361), ('B19', 171.268, 141.8478, 296.1536), ('B20', 231.727, 190.346, 417.5191), ('B23', 235.075, 190.6791, 449.3732), ('B24', 119.322, 95.3351, 243.6088), ('B10C', 141.588, 127.3627, 136.9833), ('B10I', 20.788, 18.1468, 26.0157), ('EQ17', 6.061, 4.3415, 17.7302), ('D3S', 145.032, 91.6198, 555.1983))
def _lr():
 r=sys.stdin.read()
 q=json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]}
 ts=q["trials"];assert len(ts)>=1 and len({int(x["trial"])for x in ts})==len(ts)and len({x["seed"]for x in ts})==len(ts)
 return ts
def _kl(mu,cap):return 0.0 if cap<=mu else cap-mu-cap*math.log(cap/mu)
def _bn(c,m,sd):
 if c<=m:return 0.0
 t=(c-m)*NB;v=sd*sd*NB;r=20.0*sd
 return -(t*t)/(2.0*(v+r*t/3.0))
def main():
 ts=_lr();mf=MP*DR;mw=mf/4294967296.0;mg=mf/(2.0**64)
 p2=(("F67",CF,mf),("W16",CW,mw),("G1",CG,mg))
 lgm,lw,ls=math.log(GM),math.log(PW),math.log(PW*NS)
 w2=max(lgm+_kl(m,c)for _,c,m in p2)
 wf=max(lgm+_kl(DR*(0.5**(i+1)),127*c)for i,c in enumerate(F6))
 w1=max(lw+_kl(m,c)for _,c,m in P1W)
 ws=max(ls+_bn(c,m,sd)for _,c,m,sd in P1S)
 uok=1 if(max(w1,w2,wf,ws)+math.log(33.0)<math.log(8e-5))else 0
 out=[]
 for tr in ts:
  t=int(tr["trial"]);h=int.from_bytes(hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42v5h7").digest()[:8],"little")
  st=1.0+0.01*((h%1001)/1000.0)
  s2=max(lgm+_kl(m*st,c)for _,c,m in p2)
  sf=max(lgm+_kl(DR*(0.5**(i+1))*st,127*c)for i,c in enumerate(F6))
  s1=max(lw+_kl(m*st,c)for _,c,m in P1W)
  ss=max(ls+_bn(c,m*st,sd)for _,c,m,sd in P1S)
  ok=1 if(uok and max(s1,s2,sf,ss)+math.log(33.0)<math.log(8e-5))else 0
  ob={"n_caps":33,"stress":round(st,6),"worst_p2_ln":round(s2,2),"worst_f6_ln":round(sf,1),"worst_p1w_ln":round(s1,2),"worst_p1s_ln":round(ss,2),"union_ok":uok,"complete":ok}
  if t==0:ob.update({"mu_f67_max":round(mf,1),"ln_gm_p_f67":round(lgm+_kl(mf,CF),1),"ln_gm_p_w16":round(lgm+_kl(mw,CW),1),"ln_gm_p_g1":round(lgm+_kl(mg,CG),1)})
  out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
