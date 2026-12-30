import hashlib,json,math,sys
PW,NS,SB=60140247406174,4053239664633446,268435456
GM,DR=71540597255072973208318622,17592186044416
CF,CW,CG,MP=480000000,256,8,4.217028617858887e-06
WO=NS*SB*10;NB=SB*10/1000.0
P1W=(('F14', 3002543549414752256, 2.9433815796635156e+18), ('EQ12', 1294703241224165, 1269192472526384.5), ('R11', 40647367786, 39846454059.39663), ('R10', 498705, 487057.40472017444), ('S3', 256, 0.00030470365971615706), ('R8', 2048, 0.0024376292777292564), ('F7', 16384, 0.009750517110917026))
P1S=(('B16', 365.6524876463202, 357.2827, 596.456278), ('Q', 450.5367862656018, 441.86295, 529.094353), ('P15', 681.0089810859038, 665.0853, 1152.98768), ('P16', 1587.4442039934997, 1554.82565, 2122.528588), ('EX1', 1416.0947740601937, 1382.9976, 2395.692208), ('AHI', 1294.1110821669652, 1267.50145, 1732.636726), ('AEXG', 1138.6784982940064, 1111.79695, 1960.050588), ('ALO', 1578.7994762330084, 1545.54535, 2213.095098), ('B4', 32.647782805372174, 32.11, 26.942439), ('B19', 211.81466312029235, 206.67735, 381.792299), ('B20', 262.0996059697345, 255.5704, 494.06705), ('B23', 262.91960725324196, 255.94285, 549.252675), ('B24', 130.33721595157692, 126.8145, 280.334382), ('B10C', 130.3985693529272, 128.00215, 138.813419), ('B10I', 14.379616475926069, 14.07305, 20.620121), ('EQ17', 9.411622658631279, 9.07725, 30.289355), ('D3S', 289.80298049054227, 279.3109, 957.293632))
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
 ts=_lr();mf=4.0*MP*DR;mw=mf/4294967296.0;mg=mf/(2.0**64)
 p2=(("F67",CF,mf),("W16",CW,mw),("G1",CG,mg))
 lgm,lw,ls=math.log(GM),math.log(PW),math.log(PW*NS)
 w2=max(lgm+_kl(m,c)for _,c,m in p2)
 w1=max(lw+_kl(m,c)for _,c,m in P1W)
 ws=max(ls+_bn(c,m,sd)for _,c,m,sd in P1S)
 uok=1 if(max(w1,w2,ws)+math.log(27.0)<math.log(8e-5))else 0
 out=[]
 for tr in ts:
  t=int(tr["trial"]);h=int.from_bytes(hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42v6_5bh7").digest()[:8],"little")
  st=1.0+0.01*((h%1001)/1000.0)
  s2=max(lgm+_kl(m*st,c)for _,c,m in p2)
  s1=max(lw+_kl(m*st,c)for _,c,m in P1W)
  ss=max(ls+_bn(c,m*st,sd)for _,c,m,sd in P1S)
  ok=1 if(uok and max(s1,s2,ss)+math.log(27.0)<math.log(8e-5))else 0
  ob={"n_caps":27,"stress":round(st,6),"worst_p2_ln":round(s2,2),"worst_p1w_ln":round(s1,2),"worst_p1s_ln":round(ss,2),"union_ok":uok,"complete":ok}
  if t==0:ob.update({"mu_f67_max4":round(mf,1),"ln_gm_p_f67":round(lgm+_kl(mf,CF),1),"ln_gm_p_w16":round(lgm+_kl(mw,CW),1),"ln_gm_p_g1":round(lgm+_kl(mg,CG),1)})
  out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
