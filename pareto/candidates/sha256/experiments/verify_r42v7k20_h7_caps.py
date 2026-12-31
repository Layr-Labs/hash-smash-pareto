import hashlib,json,math,sys
PW,NS,SB,GM,DR=9711667601243,4053239664633446,268435456,46272125595767539187718130,17592186044416
CF,CW,CG,MP,MX=960000000,256,8,4.217028617858887e-06,8.0
NB=SB*10/1000.0
P2X=(('A1',4329528361,4278190080.0),('W1',17386027615,17179869184.0),('A2',3911365428,3864985600.0),('W2',8693013808,8589934592.0),('A3',1752861592,1732076671.0),('W3',2173253452,2147483648.0),('A4',514511518,508410590.26),('W4',543313363,536870912.0))
P1W=(('F14',2905245558827256832,2.848000743875362e+18),('EQ13',1452622779413628928,1.4240003719376812e+18),('EQ12',12527481382572880,1.2280640508354944e+16),('R11',393301821589,385552221927.4413),('R10',4807469,4712742.1757),('S3',256,0.0029),('R8',2048,0.0236),('F7',16384,0.0943))
P1S=(('B16',157.0143,153.4923,249.3824),('Q',279.3725,274.4595,272.133),('P15',142.2011,138.1299,337.5926),('P16',941.839,923.7778,1107.3658),('EX1',632.2365,617.071,1128.8866),('AHI',768.7699,754.0568,900.1722),('AEXG',378.138,368.5057,746.4034),('ALO',860.6418,843.5243,1089.6487),('B4',32.605,32.0678,27.1802),('B19',47.8402,46.6234,94.1964),('B20',108.6143,105.5558,251.3817),('B23',112.9517,109.6947,271.0964),('B24',61.0143,59.1761,156.4241),('B10C',130.8014,128.4147,138.3731),('B10I',16.0743,15.7378,22.4744),('EQ17',9.1333,8.7831,32.9298),('D3S',368.8405,354.6178,1339.9401),('B20C',53.5993,52.5538,65.2497),('B20I',10.6689,10.4263,17.3671))
def _lr():
 r=sys.stdin.read()
 q=json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]}
 ts=q["trials"];assert len(ts)>=1 and len({int(x["trial"])for x in ts})==len(ts)and len({x["seed"]for x in ts})==len(ts)
 return ts
def _kl(m,c):return 0.0 if c<=m else c-m-c*math.log(c/m)
def _bn(c,m,sd):
 if c<=m:return 0.0
 t=(c-m)*NB;v=sd*sd*NB;r=20.0*sd;return -(t*t)/(2.0*(v+r*t/3.0))
def main():
 ts=_lr();mf=MX*MP*DR;mw=mf/4294967296.0;mg=mf/(2.0**64)
 p2=(("F67",CF,mf),("W16",CW,mw),("G1",CG,mg))+P2X
 lgm,lw,ls=math.log(GM),math.log(PW),math.log(PW*NS)
 w2=max(lgm+_kl(m,c)for _,c,m in p2);w1=max(lw+_kl(m,c)for _,c,m in P1W);ws=max(ls+_bn(c,m,sd)for _,c,m,sd in P1S)
 uok=1 if(max(w1,w2,ws)+math.log(38.0)<math.log(8e-5))else 0;out=[]
 for tr in ts:
  t=int(tr["trial"]);h=int.from_bytes(hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42v7k20h7").digest()[:8],"little")
  st=1.0+0.01*((h%1001)/1000.0)
  s2=max(lgm+_kl(m*st,c)for _,c,m in p2);s1=max(lw+_kl(m*st,c)for _,c,m in P1W);ss=max(ls+_bn(c,m*st,sd)for _,c,m,sd in P1S)
  ok=1 if(uok and max(s1,s2,ss)+math.log(38.0)<math.log(8e-5))else 0
  ob={"n_caps":38,"stress":round(st,6),"worst_p2_ln":round(s2,2),"worst_p1w_ln":round(s1,2),"worst_p1s_ln":round(ss,2),"union_ok":uok,"complete":ok}
  if t==0:ob.update({"mu_f67_max":round(mf,1),"ln_gm_p_f67":round(lgm+_kl(mf,CF),1),"ln_gm_p_w16":round(lgm+_kl(mw,CW),1),"ln_gm_p_g1":round(lgm+_kl(mg,CG),1)})
  out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
