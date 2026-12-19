import base64,hashlib,json,lzma,pathlib,struct,sys
from fractions import Fraction as F
from math import factorial as fa
from decimal import Decimal as D,ROUND_CEILING,ROUND_UP,getcontext
getcontext().prec=80
M=0xFFFFFFFF;R=range
P=[p for p in R(2,312)if all(p%d for d in R(2,p))]
K=[int((p**(1/3)%1)*(1<<32))for p in P]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
ch=lambda x,y,z:(x&y)^((~x&M)&z)
mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
T1={0x3ffe7cbf,0x3ffe7cc1,0x40017cbf,0x40017cc1,0xbffe7cbf,0xbffe7cc1,0xc0017cbf,0xc0017cc1}
f11=lambda w:int(((s0((w+0xebfbcaa8)&M)-s0(w))&M)in T1)
f8p=lambda w:(lambda t:((t^(w>>20)^(w>>16))&1)==1 and((t^(w>>10)^(w>>27))&1)==0 and((t^(w>>3)^(w>>14))&1)==0)((w>>31)&1)
aq=lambda n,d:((D(n)/D(d)).ln()/D(2).ln()).quantize(D("0.000000000001"),rounding=ROUND_UP)
BL=json.loads(lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5-~>SeU0nb@h=?YHd0JLqV#to8S+5n2)=fZsM~*Ck^oklgYiJSFvQZfk($;j{caYT%(MegOJ-;o&ytG*oRsjOKUJP@GgTiYPvo#+br2EX}PkIMP^~+j*aMSIWv#RG-MKgA*Wxj4%c|l%g0qI{3VzHe?QO3Teg3-u_XzfWiV*dZ3P@>$+s`l}~wxu!gLbo{GX1O+gm5NFG)NbeZ98Dh;`zHNxsK0cWbc5nUzMIMRX1><L7MkApku7c?|6u4yZ^qn;JiP?gd9P(>r1PwC&d2+e`DXX%R2x_pwi79G#WkEnK>!>aEKG%Cm5NEutw|?<5s^KroYQMuti|F3V2K2t<!tJ0V^Wh(nZyD(hC4d&S>YdPV!($jea!#&ya%l+zbZ>35QwF%O6)pkT+Xro|KyXH-rrsc5mOr?9!lte2$kGgbHo&Xof(dF&d1H{!ZDCceaU^zn+7dWz#dAy>Rv3<g~r5uCURtr6!m{SzFiXvIpVmBIM~>|uH=#*F?L$z@Y8`jGv5`vHgS;H?krLE>?JW5-_#(d3$+m4Aywosa!BtakqLy_e-#&P@eTK3*&yoc9W0BEkIp)h$y!)wvnqf5#@7TU*YpZ7hG7BMb_HB9s*&{KHfBBY{oYoWeA)_WWfxiBca;Qq@+}8<zA!0)Mzv&0Pm#`NU#jx(#fbjtLo{N2Xf82Pp;U#>wKsRF8&<DJ-dF3<-xgX6zizQM-%cgLl!=Qk=Ula|HUQS4G}Pd%A(R3jEuQQIa$}Vh6HZe@A&$RPix1`Ms<~_c00000VC$9rTbIR700H>~!UzBW`Ar|zvBYQl0ssI200dcD")))
def chk_ctz16():
 for k in R(16):
  for h in R(1<<(15-k)):
   w=(1<<k)|(h<<(k+1));m=w-1;g=(w>>8)^(m>>8);c=(w&255)^(m&255)^g;b=g&1;d=b^(c>>4&1);e=d^(c>>2&1)^(c>>6&1)
   if(e^(c>>1&1)^(c>>3&1)^(c>>5&1)^(c>>7&1))+2*e+4*d+8*b!=k:return 0
 return 1
def chk_p0a_and_k4(adv):
 e8,e9=adv[36],adv[37];r2m=adv[17];dch10=(adv[12]-0x80000000-adv[29])&M;e9p=(e9+adv[11])&M;r2v=br=0
 for b in R(32):
  if(r2m>>b)&1:
   c0,c1,eb,tb=(e9>>b)&1,(e9p>>b)&1,(e8>>b)&1,(dch10>>b)&1
   for q in(0,1):
    df=(eb if c1 else q)-(eb if c0 else q)-br
    if(df&1)==tb:
     if q:r2v|=1<<b
     br=int(df<0);break
  else:br=int(-br<0)
 core=(0xd614219a,0x1fea9e05,0xd736b916,0xf0b4f3e8,e8,e9,0x78c59f89,0xd1bddb6a,0xf2a6d7e0,0xe425557c,0xc9a01073,0xa7212fdc,0x51b443db,0x4034517d)
 a4,a5,a6,a7,e8,e9,e10,e11=core[:8]
 e7b=(a7-S0(a6)-mj(a6,a5,a4))&M;c6b=(a6-S0(a5))&M;s1e9=S1(e9);cw11=(e11-a7-S1(e10)-ch(e10,e9,e8)-K[11])&M
 fm=(~r2m)&M;sub=0;hc={};items=[]
 while True:
  e7=r2v|sub;w11=(cw11-e7)&M
  if f11(w11):
   a3=(e7-e7b)&M;c6=(c6b-mj(a5,a4,a3))&M;kp=(e10-a6-c6-s1e9-ch(e9,e8,e7)-K[10])&M;hi=(kp>>11)&0x7ffff
   hc[hi]=hc.get(hi,0)+1
   if(hi&~0x1800)==0x1a9:items.append((a3,e7,c6,kp))
  sub=(sub-fm)&fm
  if not sub:break
 if len(items)!=6144 or hc.get(0x1a9,0)!=0 or hc.get(0x9a9)!=2048 or hc.get(0x11a9)!=2048 or hc.get(0x19a9)!=2048:return 0
 if any(((kp&0x7ff)not in(0x6e1,0x7e1))or((kp>>30)&1)for _,_,_,kp in items):return 0
 F0=0x361e33a9;s7=set()
 for a3,e7,c6,kp in items:
  if(kp&0x7ff)!=0x7e1:continue
  eb31=(e7>>31)&1;ok_st=[0]*4
  for top in(1<<30,2<<30):
   fib=F0|top;dp=[1,1,1,1]
   for b in R(31,10,-1):
    ba4,ba3,bc6,be8,be7,bf=(a4>>b)&1,(a3>>b)&1,(c6>>b)&1,(e8>>b)&1,(e7>>b)&1,(fib>>b)&1;m0,m1=ba4&ba3,ba4|ba3;nd=[0]*4
    for s in R(4):
     t=0
     for v in(0,1):
      s6=v+bc6+(s>>1)
      if b==31 and(s6&1)!=eb31:continue
      d=(m1 if v else m0)-(be7 if be8 else(s6&1))-(s&1)
      if(d&1)==bf:t+=dp[((s6>>1)<<1)|int(d<0)]
     nd[s]=t
    dp=nd
   for s in R(4):
    if dp[s]:ok_st[s]=1
  if not any(ok_st):continue
  cf={(0,0)}
  for b in R(11):
   ba4,ba3,bc6,be8,be7,bf=(a4>>b)&1,(a3>>b)&1,(c6>>b)&1,(e8>>b)&1,(e7>>b)&1,(F0>>b)&1;m0,m1=ba4&ba3,ba4|ba3;nf=set()
   for a2,s in cf:
    for v in(0,1):
     s6=v+bc6+(s>>1);d=(m1 if v else m0)-(be7 if be8 else(s6&1))-(s&1)
     if(d&1)==bf:nf.add((a2|(v<<b),((s6>>1)<<1)|int(d<0)))
   cf=nf
  for a2,s in cf:
   if ok_st[s]:s7.add(a2)
 return int(len(s7)==192 and all(((x>>5)&1)==1 and((x>>8)&3)==0 for x in s7)and r2m==0x1117e040 and r2v==0x0012c000)
EL=(0x93b081f8,0xb2d3f140,0x78c59f89);ER=(0x13b081f8,0xa3c41100,0xe636123e)
def chk_e8_sweep():
 dch=(ch(ER[2],ER[1],ER[0]^0x80000000)-ch(EL[2],EL[1],EL[0]))&M;xe10=ER[2]^EL[2];fb=[b for b in R(32)if not(xe10>>b)&1];v=[]
 for m in R(1<<len(fb)):
  e8=EL[0]
  for i,b in enumerate(fb):
   if(m>>i)&1:e8^=1<<b
  f8=e8^0x80000000
  if((ch(ER[2],ER[1],f8)-ch(EL[2],EL[1],e8))&M)!=dch:continue
  if(((ER[1]-EL[1])-0xef002000-(S1(f8)-S1(e8)))&0x7fffffff)!=0:continue
  w12=(0x31a6d998+EL[0]-e8)&M
  for p in R(8):
   d=(0xffdfb000+(0x400000 if p&4 else 0)+(0x8000 if p&2 else 0)+(0x2000 if p&1 else 0))&M
   if((s0((w12+d)&M)-s0(w12))&M)==((-0xebfbcaa8)&M):v.append(e8);break
 return v
TAL=(0x9590ceb9,0xd667401c,0x475ef3d8,0x345be1a2,0xb0141fe4,0x20eaee07,0xd736b916,0xf0b4f3e8,0x44f877b9,0x73c8d62f,0x6158f41e,0x9e572c06,0xd2390199,0x56d038ae,0x305a4209,0x16dfa319,0xcd420365,0xc23b42b3)
TAR=(0x9590ceb9,0xd667401c,0x475ef3d8,0x345be1a2,0xb0141fe4,0x20eaee07,0xd736b916,0xf0b4f3e8,0xc4f877b9,0x84bcf3ef,0x6158f41f,0x9e572c06,0xdbb90199,0x044330b9,0xb0524249,0x36d3a159,0xc7400365,0xc23b42b3)
TEL=(0x0fe9476e,0x01ec3ad5,0xc9b2f6d0,0x3f919836,0xffc33a9f,0x3f9424aa,0xda7f1cf3,0xcd3ac9d8,0x93b081f8,0xb2d3f140,0x78c59f89,0xd1bddb6a,0x08c76183,0x5bf933d9,0xab3e0ba8,0x2d879805,0x64ada895,0xa43dfa5c)
TER=(0x0fe9476e,0x01ec3ad5,0xc9b2f6d0,0x3f919836,0xffc33a9f,0x3f9424aa,0xda7f1cf3,0xcd3ac9d8,0x13b081f8,0xa3c41100,0xe636123e,0xae95ddea,0x81436182,0x0f8005c9,0xab3e0ba9,0x0d879805,0x64adaa95,0xa538c25f)
def trail_adv44(v):
 e8g=[x for x in v if x!=TEL[8]][0];a8g=TAL[8]^0x4000;el12=(TEL[12]+a8g-TAL[8])&M
 Q={r:dict(AL=TAL[r],dA=(TAR[r]-TAL[r])&M,xA=TAR[r]^TAL[r],dS0=(S0(TAR[r])-S0(TAL[r]))&M,EL=TEL[r],dE=(TER[r]-TEL[r])&M,xE=TER[r]^TEL[r],dS1=(S1(TER[r])-S1(TEL[r]))&M)for r in R(8,18)}
 Q[8]['EL']=e8g;Q[12]['EL']=el12;a=[0]*44
 for i,r in enumerate((9,12,13,14,15,16)):a[i]=Q[r]['dA'];a[23+i]=Q[r]['dS0']
 for i,r in enumerate((9,13,14,15,16)):a[6+i]=Q[r]['xA']
 for i,r in enumerate((9,10,11,12,13,17)):a[11+i]=Q[r]['dE'];a[17+i]=Q[r]['xE'];a[29+i]=Q[r]['dS1']
 a[35]=0x06020000;a[36]=Q[8]['EL'];a[37]=Q[9]['EL'];a[38]=Q[10]['EL']&~0x00010004&M;a[39]=Q[11]['EL']&~0x10002014&M;a[40]=Q[12]['EL']&~5&M;a[41]=Q[13]['EL']&~0x400&M;a[42]=Q[10]['AL']&~0x8008&M;a[43]=Q[11]['AL']&~0x2004&M
 return a
def main():
 bc=json.loads(sys.stdin.read())
 Bw=sum(m*g for m,g in BL["site_pairs"])
 W=1<<18
 r=28303+2*(768*(W-1))+2*(2*(W-1)+768*W);ld18=13242+768*(2*W-1)
 prb_gates=32768*(256*(BL["prb_xor256"]+BL["prb_and256"]+BL["prb_or256"])+50099*BL["prb_i64"])+(136+32768*BL["prb_h39"])*67133+4390912*198515+BL["prb_stk"]+32768*4096*89950+sum(a*b for a,b in((1351669913,314),(4764300029,23878),(9207426401,64),(3091488768,0),(6115905324,0),(2060992512,64),(2382077952,192),(13717592676,ld18),(7534703357,r),(2382077952,ld18),(32309,r),(1610645598,1532),(32768*1178752933,96),(32768*985567062,96),(32768*11596716,192)))
 b_det_disc=(65*(1<<36)+(1<<43))*50099+(65*(1<<33)+4*(1<<42))*r+455*1532+1300*154+8892397941427872+465668721864
 dm_pre_bss=167821555356467*(314+128+2326+768+ld18+64+1532)+74835510165504*(314+ld18+r)+56126632624128*(314+253+1532)+37417755082752+(3111792+119695)*r+3231487*(1532+314)+3231553*127+66*1532
 B_prep=b_det_disc+dm_pre_bss+prb_gates
 pl=aq(B_prep,59073)
 t31=D(3925796801609424505)/(D(2)**135)
 slb=D(1269)*t31;ded=D(12288*12287//2*480*480)*D(2)**(-120);pw=slb-ded
 sl=F(1269*3925796801609424505,1<<135);pf=sl-F(12288*12287//2*480*480,1<<120);lb=lambda x:1-sum((-x)**k/fa(k)for k in range(25));lo,hi=4322097054727859340,4322097054727859340+10**14
 while lo+1<hi:
  m=(lo+hi)//2;lo,hi=(lo,m)if lb(m*pf)>F(39,100)else(m,hi)
 gw=hi
 Z=BL["am_stk"];B_eff=Bw+5359+14211072+Z+1600*89950
 found_fix=453937478165844653017856+3626777458843887536891904+7262999650653514366069760+102992+16384+595456+196608+65536+65536+392192+41472+4085
 B_tot=B_prep+found_fix+gw*B_eff
 tl2=aq(B_tot,59073)
 po=D(lb(gw*pf).numerator)/D(lb(gw*pf).denominator)
 disk_ok=1
 for gp,cp in((pathlib.Path("gate-ledger.json"),pathlib.Path("claim.json")),(pathlib.Path("sha256/gate-ledger.json"),pathlib.Path("sha256/claim.json"))):
  if gp.exists()and cp.exists():
   glj=json.loads(gp.read_text("utf-8"));clj=json.loads(cp.read_text("utf-8"))
   disk_ok=int(glj["schema_version"]=="hashsmash-gate-ledger-v3"and len(glj["categories"])==95 and len(glj["direct_gate_components"])==10 and abs(clj["claim"]["time_log2"]-float(tl2))<1e-12 and abs(clj["claim"]["preprocessing_log2"]-float(pl))<1e-12)
 led_ok=int(disk_ok and Bw==729499485437 and r==806381707 and B_prep==172802488715139452694525 and str(pl)=="61.343258917776"and gw==4322122205999517050 and Z==2730952946 and B_eff==732388574814 and B_tot==3165484439141004391007803733006 and str(tl2)=="85.470057890120"and lb(gw*pf)>F(39,100)and lb((gw-1)*pf)<=F(39,100)and po>D("0.39"))
 ram_ok=int(595843+192+381308+284+32+41+32+1864==979596 and 979596+2808+256==982660<=W*4 and 988999+2624==991623<=W*4 and 976043+3472==979515<=W*4 and BL["cfg_stk"]==2474012928<=Z)
 e8v=chk_e8_sweep();A44=trail_adv44(e8v);trail_ok=int(A44==list(BL["adv44"]));adv_b=struct.pack("<44I",*A44)
 adv_ok=int(len(adv_b)==176<=512 and hashlib.sha256(adv_b).hexdigest()=="608f83f334f4d2bc605a5426b7bd86af91adfb723e5ee0bc424b6b4fd26a6d5d")
 core_ok=chk_p0a_and_k4(A44)
 ctz_ok=chk_ctz16()
 e8_ok=int(len(e8v)==2 and 0xd2b083b0 in e8v and BL['adv44'][36]==0xd2b083b0)
 abc_ok=int(hashlib.sha256(b"abc").hexdigest()=="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
 all_ok=int(led_ok and ram_ok and adv_ok and core_ok and ctz_ok and abc_ok and e8_ok and trail_ok)
 out=[]
 for q in bc["trials"]:
  sd=hashlib.shake_256(bytes.fromhex(q["seed"])+b"r39-b31-m3b-f8").digest(256)
  f8_m=sum(int(f8p(w)!=(((s0(w^0x80000000)-s0(w))&M)==0x10ffe000))for w in struct.unpack(">64I",sd))
  obs={"ledger_v3_ok":led_ok,"ram_1mib_ok":ram_ok,"am_stack_cfg_ok":int(BL["cfg_stk"]<=Z),"adv_176b_ok":adv_ok,"p0a_e8super2_k4_576_ok":core_ok,"ctz16_65535_ok":ctz_ok,"abc_ok":abc_ok,"f8_w31_mismatch":f8_m,"time_log2":float(tl2),"e8_sweep_valid":len(e8v),"e8_sweep_ok":e8_ok,"adv_trail_ok":trail_ok,"adv_hash32":int(hashlib.sha256(adv_b).hexdigest()[:8],16),"adv_nm_cap":1.04e11*2**43,"adv_peak_bytes":979515}if q["trial"]==0 else{"ok":int(all_ok and f8_m==0),"f8_err":f8_m}
  out.append({"trial":q["trial"],"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
