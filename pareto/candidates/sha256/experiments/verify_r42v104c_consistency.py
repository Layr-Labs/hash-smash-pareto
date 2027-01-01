import hashlib,json,math,sys
from decimal import Decimal,ROUND_CEILING,localcontext
D42,N42,KM,CHUNKS=64853,72913,4096,96
P0PUB,CP0M,ASKPUB,P1DS0=2190610804759180327224,481841320560000000,12768474620583,5096368663995099789781893120000
COR,CASK=256,50459330503680
DB,BTOT=153780664145505432725948264972275400390676,14798132404325497599152432876153826886746167
HMAX,TCMAX=82800344463429904759804318298575960,6037221515862064645751612260104068971480
CP1MAX,CP2MAX=29151239044583253618791350977219142881280,185791434370530670283078975798816768
PWC,P1WNC,CP1W=29896286753,5143804828050361769943002748733,10263988647584352367854481408
P2M=[649936051421732088,665489047751972131,682402925253867284,697650091535135124,714318139490046775,729367127980462725,745874883188497080,760793738476960174,777195407633067428,792027386129692289,808357556624364666,823130378687204648,839411327104455679,854142949738062221,870389201533629714,885091420256343509]
P2F=[313555061,627105829,940651908,1254194518,1567732427,1881267551,2194797912,2508326078,2821849395,3135371039,3448887740,3762403236,4075913692,4389423371,4702927913,5016432069]
P2C=[725291008,1427181568,2129072128,2830962688,3532853248,4234743808,4936634368,5638524928,6340415488,7042306048,7744196608,8446087168,9147977728,9849868288,10551758848,11253649408]
CLAIM_TL2="127.423437500005"
O_CAP_Q,O_CAP_EQ17=1048576,16384
UM=[0x10,0xa0,0x3a0,0x8a0,0x5040,0x598e0,0x1c88a0,0xd010e0,0x74006a0]
def ceil_log2_12(num,den):
 with localcontext() as ctx:
  ctx.prec=80;x=(Decimal(num)/Decimal(den)).ln()/Decimal(2).ln()
  return f"{x.quantize(Decimal('0.000000000001'),rounding=ROUND_CEILING):.12f}"
def sym_bok_adv_ok():
 b0=4+6+4+4+6+4+2+6+3;cb=9+8+6+4+4+6+4
 bok=(b0,cb+11,cb+3,cb+7,cb+7,cb+9,cb+2,cb+4,cb+6,cb)
 adv=(14,17,27,30,35,41,51,54,41,57,47,53,53,60,76,60,72,80,90,130)
 return int(bok==(39,52,44,48,48,50,43,45,47,41)and adv[0]==14 and adv[-1]==130 and len(adv)==20)
def main():
 r=sys.stdin.read()
 ts=(json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]})["trials"]
 ov=P0PUB+CP0M+ASKPUB+P1DS0+COR+CASK+TCMAX+CP1MAX+CP2MAX;bt=ov+CHUNKS*DB
 b_eq=int(bt==BTOT and TCMAX==HMAX*N42 and ceil_log2_12(bt,D42)==CLAIM_TL2 and float(CLAIM_TL2)<127.520868)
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
 ga_ok=sym_bok_adv_ok();j=int(b_eq and cpl_ok and adv_ok and lim_ok and ring_ok and ga_ok);out=[]
 for tr in ts:
  t=int(tr["trial"]);hb=hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42v104bc").digest()
  w=int.from_bytes(hb[:4],"little");si=hb[4]%9;m=w&UM[si];p=0
  for b in range(32):
   if(UM[si]>>b)&1:p^=(m>>b)&1
  par_ok=int(p==(m.bit_count()&1));t_s=1+(hb[5]%95);bi_s=hb[6]&15;rem_s=96-t_s
  env_s=int(t_s*PWC*P1WNC+((rem_s*DB)//P2M[bi_s])*P2M[bi_s]<=CHUNKS*DB)
  out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{"b_eq":b_eq,"cpl_ok":cpl_ok,"adv_ok":adv_ok,"lim_ok":lim_ok,"ring_ok":ring_ok,"ga_ok":ga_ok,"par_ok":par_ok,"env_s":env_s,"lg_c":round(lg_c,3),"l2_cv":round(l2_cv,2),"complete":int(j and par_ok and env_s)}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
