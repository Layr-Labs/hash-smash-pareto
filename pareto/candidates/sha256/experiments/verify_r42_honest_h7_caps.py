import hashlib,json,math,sys
PW,NS,SB=10413324785566,518814677073081140,2097152
GM,DR=54597558820662926124330203,17592186044416
CF,CW,CG,MP=120000000,256,4,4.217028617858887e-06
WO=NS*SB*10;NB=SB*10/1000.0
F6=(69953180728,35326356268,17839809916,9009104008,4549597524,2297546750)
P1W=(("F14",534875639244191104,WO*1.58*128/4294967296.0),("EQ12",1<<50,2.2e14),("R11",1<<40,5.4e10),("R10",1<<26,5.3e5),("S3",256,4e-4),("R8",2048,3e-4),("F7",16384,2e-4))
P1S=(("QHI",8.0,7.34,0.5),("Q",296.0,284.603,9.211),("P15",79.0,74.449,6.421),("P16",926.0,890.375,33.648),("EX1",554.0,532.136,32.425),("AHI",782.0,751.238,28.542),("AEXG",321.0,308.166,20.817),("ALO",844.0,811.833,32.897),("B4",34.0,31.978,0.8),("B19",49.0,45.733,3.652),("B20",68.0,64.412,5.528),("B23",68.0,64.371,5.817),("B24",34.0,32.109,3.02),("B10C",134.0,127.993,4.291),("B10I",23.2,22.294,0.99),("EQ17",1.65,1.522,0.315),("D3S",50.0,46.169,9.869))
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
  t=int(tr["trial"]);h=int.from_bytes(hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42h7").digest()[:8],"little")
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
