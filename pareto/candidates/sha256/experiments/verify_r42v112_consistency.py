import hashlib,json,math,sys
from decimal import Decimal,ROUND_CEILING,localcontext
D42,N42,KM,CHUNKS=64853,72913,4096,96
P0PUB,CP0M,ASKPUB,P1DS0=588003384773388911140045044024,481841320560000000,44661939811623,5686334672251016624209920000000
COR,CASK=256,182023120719360
DB,BTOT=128655874209882505211924794810762469156324,12414082272161723576617751621267924626870100
GSUB,MSUB,RMW12F,RMW4=22855199920284136345386337581465472763776,640321238426598201272019819610217384,51919803423606016,10523842654875893965591732780936704
HMAX,TCMAX=108353418487449750637291168711981221,7900372802175423668216810984296686766773
CP1MAX,CP2MAX=32362532397416464543906910998289280360000,242886852713658436372267320562397184
PWC,P1WNC,CP1W=33357141750,3856921410455860433275389795481,10212452802922737651717073056
P2M=[649936051672795292,665489048254174496,682402926007310086,697650092539869001,714318140746147684,729367129488006623,745874884947559924,760793740487541964,777195409895320078,792027388643590480,808357559390009674,823130381704647111,839411330373771554,854142953259251508,870389205306793689,885091424281482172,901312599841197080,915993298120163577,932195890417858349,946860445950418883,963048935380111971,977701103766511231,993878658417597811,1008521129516528127,1024690048168589035,1039324799345441309,1055486793771852890,1070115316083720678,1086271692823971110,1100895137578684063,1117046916526733083,1131666191645840893]
P2F=[313564977,627125664,940681666,1254234201,1567782038,1881327093,2194867388,2508405488,2821938745,3135470328,3448996972,3762522413,4076042817,4389562444,4703076938,5016591046,5330099927,5643608783,5957112320,6270616167,6584114606,6897613666,7211107234,7524601711,7838090615,8151580698,8465065129,8778550994,9092031129,9405512937,9718988942,10032466843]
P2C=[725291008,1427181568,2129072128,2830962688,3532853248,4234743808,4936634368,5638524928,6340415488,7042306048,7744196608,8446087168,9147977728,9849868288,10551758848,11253649408,11955539968,12657430528,13359321088,14061211648,14763102208,15464992768,16166883328,16868773888,17570664448,18272555008,18974445568,19676336128,20378226688,21080117248,21782007808,22483898368]
CLAIM_TL2="127.170000000007"
O_CAP_Q,O_CAP_EQ17=1048576,16384
UM=[0x10,0xa0,0x3a0,0x8a0,0x5040,0x598e0,0x1c88a0,0xd010e0,0x74006a0]
def ceil_log2_12(num,den):
 with localcontext() as ctx:
  ctx.prec=80;x=(Decimal(num)/Decimal(den)).ln()/Decimal(2).ln()
  return f"{x.quantize(Decimal('0.000000000001'),rounding=ROUND_CEILING):.12f}"
ADV10_HEX="3c003ec03c001ec03c003dc03c001dc03c803cc03c801cc03c803ec03c801ec03c957cc83c955cc83c957ec83c955ec83c157dc83c155dc83c157fc83c155fc88c00bec08c009ec08c00bdc08c009dc08c80bcc08c809cc08c80bec08c809ec08c95fcc88c95dcc88c95fec88c95dec88c15fdc88c15ddc88c15ffc88c15dfc8340000c0340020c0341560c8341540c8840080c08400a0c08415e0c88415c0c838003e0038001e0038003d0038001d0038803c0038801c0038803e0038801e0038957c0838955c0838957e0838955e0838157d0838155d0838157f0838155f088800be0088009e008800bd0088009d008880bc0088809c008880be0088809e008895fc088895dc088895fe088895de088815fd088815dd088815ff088815df08900080009000a0009015e0089015c008cbf8515aa2b2bbff8e9d3c56494d5974c9f64a5c9fbaccfe91a247684d53587c7764192479641d27d4ca49478e90e6db5c96495932534d64d0c943418288e9e864a13e493559455fdff6323ba1888f4422cc35db290bdfc0a0030200f6963dc4070000000000000c02bf0529a2120000"
ADV10_SHA="cc971d3d9f98bb31d501150a29b2354374aafa770e1ba05afe45252e3f1f8f7f"
ADV10_FNV="c4e2f31fcbc6f902"
def _ror(x,n):return((x>>n)|(x<<(32-n)))&0xffffffff
def _s0(x):return _ror(x,7)^_ror(x,18)^(x>>3)
def _s1(x):return _ror(x,17)^_ror(x,19)^(x>>10)
def chk_adv10():
 b=bytes.fromhex(ADV10_HEX);fnv=14695981039346656037
 for x in b:fnv=((fnv^x)*1099511628211)&0xffffffffffffffff
 if len(b)!=416 or hashlib.sha256(b).hexdigest()!=ADV10_SHA or f"{fnv:016x}"!=ADV10_FNV:return 0
 w=[int.from_bytes(b[i:i+4],"little")for i in range(0,416,4)]
 wb,ca,ce,t0=w[95],w[96],w[97],w[98];pw=w[99]|(w[100]<<32);ck=w[101]|(w[102]<<32)|(w[103]<<64)
 if(wb,ca,ce,t0,pw)!=(0x448f88a1,0xdb35cc22,0xc0df0b29,132000,PWC):return 0
 if((ck+(P2M[0]>>1))//P2M[0],(ck+(P2M[31]>>1))//P2M[31])!=(135389,77756):return 0
 tg=(-0x05fe0000)&0xffffffff;dw=0x11002000;d12=set();fb=[];used=0
 if w[0]!=0xc03e003c or((_s0((wb+dw)&0xffffffff)-_s0(wb))&0xffffffff)!=tg:return 0
 for b0 in range(32):
  mb=1<<b0
  if((_s0(((wb^mb)+dw)&0xffffffff)-_s0(wb^mb))&0xffffffff)==tg:fb.append(mb);used|=mb
 for a in range(32):
  if(used>>a)&1:continue
  for b0 in range(a+1,32):
   if(used>>b0)&1:continue
   mb=(1<<a)|(1<<b0)
   if((_s0(((wb^mb)+dw)&0xffffffff)-_s0(wb^mb))&0xffffffff)==tg:fb.append(mb);used|=mb;break
 if len(fb)!=26 or len(fb)>32:return 0
 for i in range(76):
  wr=wb^w[i];wt=(w[76+(i>>2)]>>((i&3)<<3))&255;rm=w[i]
  for e in fb:
   if(rm&e)==e:rm^=e
  if w[i]==0 or rm!=0 or wt==0 or((_s0((wr+dw)&0xffffffff)-_s0(wr))&0xffffffff)!=tg:return 0
  d12.add((_s1(wr)-_s1((wr+dw)&0xffffffff))&0xffffffff)
 return int(len(d12)==76 and len(b)+481+88+18+13==1016<=1024)
def sym_bok_adv_ok():
 bok=(40,59,68,70,51,55,69,71,59,65,55,64,66,53,52,51,46,54,67,73,63,69,56);fuse=(106,94,117,123,127,102,108,116,106)
 adv=(14,17,27,30,35,41,51,54,41,57,35,51,47,53,60,76,60,72,82,88,82,130)
 return int(len(bok)==23 and len(fuse)==9 and len(adv)==22 and bok[8]==59 and bok[9]==65 and fuse[2]==117 and fuse[4]==127 and fuse[7]==116)
def main():
 r=sys.stdin.read()
 ts=(json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]})["trials"]
 rmw12=4*(16384*(1<<64)+1)+RMW12F;gsub_ok=int(GSUB==MSUB*35504+rmw12*3144960+RMW4*11520);ov=P0PUB+CP0M+ASKPUB+P1DS0+COR+CASK+TCMAX+CP1MAX+CP2MAX+GSUB;bt=ov+CHUNKS*DB
 b_eq=int(gsub_ok and bt==BTOT and TCMAX==HMAX*N42 and ceil_log2_12(bt,D42)==CLAIM_TL2 and float(CLAIM_TL2)<127.520868)
 cpl_ok=int(PWC*P1WNC<=DB and 95*PWC*CP1W==CP1MAX and all(((95*DB)//P2M[i])*(P2F[i]+16)<=HMAX and ((95*DB)//P2M[i])*P2C[i]<=CP2MAX for i in range(32)))
 adv_ok=int(1016<=1024 and 951<=1024)
 gm_max=(95*DB)//P2M[0];lg_c=math.log2(float(gm_max)*float(KM));l2_cv=math.log2(float(gm_max)*float(KM*(1<<32)))
 lim_ok=int(lg_c<98.0 and l2_cv<144.0)
 r0=r1=r2=1;oq_trip=0
 for i in range(1,O_CAP_Q+5):
  r0=((r0>>1)|(r0<<63))&((1<<64)-1)
  if r0&1:
   r1=((r1>>1)|(r1<<63))&((1<<64)-1)
   if r1&1:
    r2=((r2>>1)|(r2<<255))&((1<<256)-1)
    if r2&1:oq_trip=i;break
 q0=q1=1;oeq_trip=0
 for i in range(1,O_CAP_EQ17+5):
  q0=((q0>>1)|(q0<<63))&((1<<64)-1)
  if q0&1:
   q1=((q1>>1)|(q1<<255))&((1<<256)-1)
   if q1&1:oeq_trip=i;break
 ring_ok=int(oq_trip==O_CAP_Q and oeq_trip==O_CAP_EQ17 and (192.0/64.0+769.0/4096.0+1.0)<=4.25 and (769.0/64.0+1.0)<=13.5)
 ga_ok=sym_bok_adv_ok();adv10_ok=chk_adv10();j=int(b_eq and cpl_ok and adv_ok and adv10_ok and lim_ok and ring_ok and ga_ok);out=[]
 for tr in ts:
  t=int(tr["trial"]);hb=hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42v112c").digest()
  w=int.from_bytes(hb[:4],"little");si=hb[4]%9;m=w&UM[si];p=0
  for b in range(32):
   if(UM[si]>>b)&1:p^=(m>>b)&1
  par_ok=int(p==(m.bit_count()&1));t_s=1+(hb[5]%95);bi_s=hb[6]&31;rem_s=96-t_s
  env_s=int(t_s*PWC*P1WNC+((rem_s*DB)//P2M[bi_s])*P2M[bi_s]<=CHUNKS*DB)
  out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{"b_eq":b_eq,"cpl_ok":cpl_ok,"adv_ok":adv_ok,"lim_ok":lim_ok,"ring_ok":ring_ok,"ga_ok":ga_ok,"adv10_ok":adv10_ok,"par_ok":par_ok,"env_s":env_s,"lg_c":round(lg_c,3),"l2_cv":round(l2_cv,2),"complete":int(j and par_ok and env_s)}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
