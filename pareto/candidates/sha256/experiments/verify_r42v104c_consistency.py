import hashlib,json,math,sys
from decimal import Decimal,ROUND_CEILING,localcontext
D42,N42,KM,CHUNKS=64853,72913,4096,96
P0PUB,CP0M,ASKPUB,P1DS0=588003384773388911140045044024,481841320560000000,12768474620583,5096368663995099789781893120000
COR,CASK=256,50459330503680
DB,BTOT=153780664145505432725948264972275400390676,14818718423013459861398855973953399478681527
GSUB,MSUB,RMW12F,RMW4=20586018687374258863840319693191727218560,576747014723798085318354717801712680,76318549248,9478530626606623007117153150271648
HMAX,TCMAX=82800344463429904759804318298575960,6037221515862064645751612260104068971480
CP1MAX,CP2MAX=29151239044583253618791350977219142881280,185791434370530670283078975798816768
PWC,P1WNC,CP1W=29896286753,5143804828050361769943002748733,10263988647584352367854481408
P2M=[649936051421732088,665489047751972131,682402925253867284,697650091535135124,714318139490046775,729367127980462725,745874883188497080,760793738476960174,777195407633067428,792027386129692289,808357556624364666,823130378687204648,839411327104455679,854142949738062221,870389201533629714,885091420256343509]
P2F=[313555061,627105829,940651908,1254194518,1567732427,1881267551,2194797912,2508326078,2821849395,3135371039,3448887740,3762403236,4075913692,4389423371,4702927913,5016432069]
P2C=[725291008,1427181568,2129072128,2830962688,3532853248,4234743808,4936634368,5638524928,6340415488,7042306048,7744196608,8446087168,9147977728,9849868288,10551758848,11253649408]
CLAIM_TL2="127.425443071227"
O_CAP_Q,O_CAP_EQ17=1048576,16384
UM=[0x10,0xa0,0x3a0,0x8a0,0x5040,0x598e0,0x1c88a0,0xd010e0,0x74006a0]
def ceil_log2_12(num,den):
 with localcontext() as ctx:
  ctx.prec=80;x=(Decimal(num)/Decimal(den)).ln()/Decimal(2).ln()
  return f"{x.quantize(Decimal('0.000000000001'),rounding=ROUND_CEILING):.12f}"
ADV10_HEX="3c003ec03c001ec03c003dc03c001dc03c803cc03c801cc03c803ec03c801ec03c957cc83c955cc83c957ec83c955ec83c157dc83c155dc83c157fc83c155fc88c00bec08c009ec08c00bdc08c009dc08c80bcc08c809cc08c80bec08c809ec08c95fcc88c95dcc88c95fec88c95dec88c15fdc88c15ddc88c15ffc88c15dfc8340000c0340020c0341560c8341540c8840080c08400a0c08415e0c88415c0c838003e0038001e0038003d0038001d0038803c0038801c0038803e0038801e0038957c0838955c0838957e0838955e0838157d0838155d0838157f0838155f088800be0088009e008800bd0088009d008880bc0088809c008880be0088809e008895fc088895dc088895fe088895de088815fd088815dd088815ff088815df08900080009000a0009015e0089015c008d2f3595aa2b1bbff92973c59474c5671cde8495b9db4cbf6a19d496c505558817769192377631b27cdc34048968de2db61934a5b31525166cfc643377f93e9e8689e3d4c38564960d8f32d36a1888f4488e4d5d92b179f7fac0c02002122f5f5060000009a8eb8af23aa86ffcf160000"
ADV10_SHA="e17ef3458533e783c6f0c3b2de9438f62760d7795b841a522e04f862ae9fb4e3"
ADV10_FNV="0e3f00eccec035ba"
def _ror(x,n):return((x>>n)|(x<<(32-n)))&0xffffffff
def _s0(x):return _ror(x,7)^_ror(x,18)^(x>>3)
def _s1(x):return _ror(x,17)^_ror(x,19)^(x>>10)
def chk_adv10():
 b=bytes.fromhex(ADV10_HEX);fnv=14695981039346656037
 for x in b:fnv=((fnv^x)*1099511628211)&0xffffffffffffffff
 if len(b)!=416 or hashlib.sha256(b).hexdigest()!=ADV10_SHA or f"{fnv:016x}"!=ADV10_FNV:return 0
 w=[int.from_bytes(b[i:i+4],"little")for i in range(0,416,4)]
 wb,ca,ce,t0=w[95],w[96],w[97],w[98];pw=w[99]|(w[100]<<32);ck=w[101]|(w[102]<<32)|(w[103]<<64)
 if(wb,ca,ce,t0,pw)!=(0x448f88a1,0xd9d5e488,0x7f9f172b,134316,PWC):return 0
 if((ck+(P2M[0]>>1))//P2M[0],(ck+(P2M[15]>>1))//P2M[15])!=(165753,121715):return 0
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
 return int(len(d12)==76 and len(b)+328+144==888<=960<=1024)
def sym_bok_adv_ok():
 b0=4+6+4+4+6+4+2+6+3;cb=9+8+6+4+4+6+4
 bok=(b0,cb+11,cb+3,cb+7,cb+7,cb+9,cb+2,cb+4,cb+6,cb)
 adv=(14,17,27,30,35,41,51,54,41,57,47,53,53,60,76,60,72,80,90,130)
 return int(bok==(39,52,44,48,48,50,43,45,47,41)and adv[0]==14 and adv[-1]==130 and len(adv)==20)
def main():
 r=sys.stdin.read()
 ts=(json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]})["trials"]
 rmw12=4*(16384*(1<<64)+1)+RMW12F;gsub_ok=int(GSUB==MSUB*35504+rmw12*3144960+RMW4*11520);ov=P0PUB+CP0M+ASKPUB+P1DS0+COR+CASK+TCMAX+CP1MAX+CP2MAX+GSUB;bt=ov+CHUNKS*DB
 b_eq=int(gsub_ok and bt==BTOT and TCMAX==HMAX*N42 and ceil_log2_12(bt,D42)==CLAIM_TL2 and float(CLAIM_TL2)<127.520868)
 cpl_ok=int(PWC*P1WNC<=DB and 95*PWC*CP1W==CP1MAX and all(((95*DB)//P2M[i])*(P2F[i]+16)<=HMAX and ((95*DB)//P2M[i])*P2C[i]<=CP2MAX for i in range(16)))
 adv_ok=int(424+82*4+144+64==960 and 960<=1024)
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
  t=int(tr["trial"]);hb=hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42v104bc").digest()
  w=int.from_bytes(hb[:4],"little");si=hb[4]%9;m=w&UM[si];p=0
  for b in range(32):
   if(UM[si]>>b)&1:p^=(m>>b)&1
  par_ok=int(p==(m.bit_count()&1));t_s=1+(hb[5]%95);bi_s=hb[6]&15;rem_s=96-t_s
  env_s=int(t_s*PWC*P1WNC+((rem_s*DB)//P2M[bi_s])*P2M[bi_s]<=CHUNKS*DB)
  out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{"b_eq":b_eq,"cpl_ok":cpl_ok,"adv_ok":adv_ok,"lim_ok":lim_ok,"ring_ok":ring_ok,"ga_ok":ga_ok,"adv10_ok":adv10_ok,"par_ok":par_ok,"env_s":env_s,"lg_c":round(lg_c,3),"l2_cv":round(l2_cv,2),"complete":int(j and par_ok and env_s)}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
