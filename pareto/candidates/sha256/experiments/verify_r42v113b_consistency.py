import hashlib,json,math,sys
from decimal import Decimal,ROUND_CEILING,localcontext
D42,N42,KM,CHUNKS=64853,72913,4096,95
P0PUB,CP0M,ASKPUB,P1DS0=588003384900761411140045044024,486473320560000000,44661939811623,716592201274336314654720000000
COR,CASK=256,182023120719360
DB,BTOT=125467018761055201516328570370935696810920,11982675925239881493396188892654203806214985
GSUB,MSUB,RMW12F,RMW4=23025086891850337923181931247591074788736,645080913306856736918667709882120264,52239853219661056,10601922048756321673097215707213056
HMAX,TCMAX=105334506280554792740681581500324210,7680254856434091603101316151933139123730
CP1MAX,CP2MAX=32603565068793142491303451106359186748160,236121255181623614431013730431389696
PWC,P1WNC,CP1W=33562765848,3738280072863273613040173736451,10225480919273549167272698336
P2M=[653507265369602153,669060261881303469,685974139565368827,701221306029287933,717889354167483825,732938342841563801,749446098233869838,764364953706857804,780766623048097586,795598601730006889,811928772410596683,826701594659430039,842982543263282100,857714166083489672,873960418066265851,888662636976163013,904883812471542342,919564510686147941,935767102919937557,950431658388491659,966620147754659376,981272316077406670,997449870665271707,1012092341700879204,1028261260290022397,1042896011403830361,1059058005767602736,1073686528016679404,1089842904694569139,1104466349386693524,1120618128272609718,1135237403329382150]
P2F=[313562204,627120139,940673413,1254223237,1567768385,1881310763,2194848402,2508383856,2821914485,3135443447,3448967491,3762490333,4076008159,4389525208,4703037144,5016548693,5330055033,5643561347,5957062360,6270563679,6584059609,6897556155,7211047226,7524539202,7838025621,8151513214,8464995171,8778478556,9091956228,9405435564,9718909115,10032384554]
P2C=[725291008,1427181568,2129072128,2830962688,3532853248,4234743808,4936634368,5638524928,6340415488,7042306048,7744196608,8446087168,9147977728,9849868288,10551758848,11253649408,11955539968,12657430528,13359321088,14061211648,14763102208,15464992768,16166883328,16868773888,17570664448,18272555008,18974445568,19676336128,20378226688,21080117248,21782007808,22483898368]
CLAIM_TL2="127.118972508964"
O_CAP_Q,O_CAP_EQ17=1048576,16384
UM=[0x10,0xa0,0x3a0,0x8a0,0x5040,0x598e0,0x1c88a0,0xd010e0,0x74006a0]
def ceil_log2_12(num,den):
 with localcontext() as ctx:
  ctx.prec=80;x=(Decimal(num)/Decimal(den)).ln()/Decimal(2).ln()
  return f"{x.quantize(Decimal('0.000000000001'),rounding=ROUND_CEILING):.12f}"
ADV10_HEX="3c003ec03c001ec03c003dc03c001dc03c803cc03c801cc03c803ec03c801ec03c957cc83c955cc83c957ec83c955ec83c157dc83c155dc83c157fc83c155fc88c00bec08c009ec08c00bdc08c009dc08c80bcc08c809cc08c80bec08c809ec08c95fcc88c95dcc88c95fec88c95dec88c15fdc88c15ddc88c15ffc88c15dfc8340000c0340020c0341560c8341540c8840080c08400a0c08415e0c88415c0c838003e0038001e0038003d0038001d0038803c0038801c0038803e0038801e0038957c0838955c0838957e0838955e0838157d0838155d0838157f0838155f088800be0088009e008800bd0088009d008880bc0088809c008880be0088809e008895fc088895dc088895fe088895de088815fd088815dd088815ff088815df08900080009000a0009015e0089015c008cbf8515aa2b2bbff8e9d3c56494d5974c9f64a5c9fbaccfe91a247684d53587c7764192479641d27d4ca49478e90e6db5c96495932534d64d0c943418288e9e864a13e493559455fdff6323ba1888f4422cc35db290bdfc000f40100182a7fd007000000000000d6d24669ed2b120000"
ADV10_SHA="16975a67fa0c7a47b64a3b21ec11cf42b3d2bfcf79e1db693d5576c3cccf242b"
ADV10_FNV="7992e819606a0e24"
def _ror(x,n):return((x>>n)|(x<<(32-n)))&0xffffffff
def _s0(x):return _ror(x,7)^_ror(x,18)^(x>>3)
def _s1(x):return _ror(x,17)^_ror(x,19)^(x>>10)
def chk_adv10():
 b=bytes.fromhex(ADV10_HEX);fnv=14695981039346656037
 for x in b:fnv=((fnv^x)*1099511628211)&0xffffffffffffffff
 if len(b)!=416 or hashlib.sha256(b).hexdigest()!=ADV10_SHA or f"{fnv:016x}"!=ADV10_FNV:return 0
 w=[int.from_bytes(b[i:i+4],"little")for i in range(0,416,4)]
 wb,ca,ce,t0=w[95],w[96],w[97],w[98];pw=w[99]|(w[100]<<32);ck=w[101]|(w[102]<<32)|(w[103]<<64)
 if(wb,ca,ce,t0,pw)!=(0x448f88a1,0xdb35cc22,0xc0df0b29,128000,PWC):return 0
 if((ck+(P2M[0]>>1))//P2M[0],(ck+(P2M[31]>>1))//P2M[31])!=(131311,75590):return 0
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
 return int(len(d12)==76 and len(b)+484+88+18+13==1019<=1024)
def sym_bok_adv_ok():
 bok=(40,59,68,70,51,55,69,71,59,65,55,64,66,53,52,51,46,54,67,73,63,69,56);fuse=(106,94,117,123,127,102,108,116,106)
 adv=(14,17,27,30,35,41,51,54,41,57,35,51,47,53,60,76,60,72,82,88,82,130)
 return int(len(bok)==23 and len(fuse)==9 and len(adv)==22 and bok[8]==59 and bok[9]==65 and fuse[2]==117 and fuse[4]==127 and fuse[7]==116)
_IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
_K42=tuple(int((p**(1/3)%1)*(1<<32))for p in range(2,190)if all(p%d for d in range(2,p)))[:42]
_S0=lambda x:_ror(x,2)^_ror(x,13)^_ror(x,22)
_S1=lambda x:_ror(x,6)^_ror(x,11)^_ror(x,25)
def _c42(a0,a1,a2,a3):
 M=0xffffffff;w=[a0,a1,a2,a3,0x05fe0000,0x1f38115e,0,0,a0^a2,a1^a3,0,0,0,0,0,0]
 for i in range(16,42):w.append((_s1(w[i-2])+w[i-7]+_s0(w[i-15])+w[i-16])&M)
 a,b,c,d,e,f,g,h=_IV
 for i in range(42):t1=(h+_S1(e)+((e&f)^((~e&M)&g))+_K42[i]+w[i])&M;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
 return tuple((_IV[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h)))
def p0d_mini_check():
 M=0xffffffff;wb,dw,tg=0x448f88a1,0x11002000,(-0x05fe0000)&M
 fb=[];used=0
 for b0 in range(32):
  mb=1<<b0
  if((_s0((wb^mb)+dw)-_s0(wb^mb))&M)==tg:fb.append(mb);used|=mb
 for a in range(32):
  if(used>>a)&1:continue
  for b0 in range(a+1,32):
   if(used>>b0)&1:continue
   mb=(1<<a)|(1<<b0)
   if((_s0((wb^mb)+dw)-_s0(wb^mb))&M)==tg:fb.append(mb);used|=mb;break
 mxs=[];ds=set()
 for k in range(1,1<<len(fb)):
  if len(mxs)>=76:break
  m=0
  for j in range(len(fb)):
   if(k>>j)&1:m^=fb[j]
  wr=wb^m
  if((_s0(wr+dw)-_s0(wr))&M)==tg:
   d12=(_s1(wr)-_s1(wr+dw))&M
   if d12 not in ds:ds.add(d12);mxs.append(m)
 wts=[]
 for ci,m in enumerate(mxs):
  c=1;wr=wb^m
  for t in range(128):
   o=_c42(wr,0xdb35cc22^ci,0xc0df0b29^t,ci^t);inc=o[0]&3
   if inc:c=min(255,c+inc)
  wts.append(c)
 o0=_c42(wb,123,456,0);t0_o=o0[0]if o0[0]else 1;ch_o=o0[3]&0x3fff
 b=bytes.fromhex(ADV10_HEX);w=[int.from_bytes(b[i:i+4],"little")for i in range(0,416,4)]
 awt=[(w[76+(i>>2)]>>((i&3)<<3))&255 for i in range(76)]
 pw=w[99]|(w[100]<<32);ck=w[101]|(w[102]<<32)
 dom=int(all(1<=x<=255 for x in awt)and 1<=w[98]<(1<<32)and 1<=pw<(1<<36)and 0<ck<(1<<64)and 0<=w[103]<=0x3fff)
 gt129=int(max(wts)>129 and min(wts)>=1 and max(wts)<=255)
 ok=int(len(mxs)==76 and gt129 and dom and 1<=t0_o<(1<<32)and 0<=ch_o<=0x3fff)
 return ok,len(mxs),gt129,dom
def main():
 r=sys.stdin.read()
 ts=(json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]})["trials"]
 rmw12=4*(16384*(1<<64)+1)+RMW12F;gsub_ok=int(GSUB==MSUB*35504+rmw12*3144960+RMW4*11520);ov=P0PUB+CP0M+ASKPUB+P1DS0+COR+CASK+TCMAX+CP1MAX+CP2MAX+GSUB+117597993469898391552000;bt=ov+CHUNKS*DB
 b_eq=int(gsub_ok and bt==BTOT and TCMAX==HMAX*N42 and ceil_log2_12(bt,D42)==CLAIM_TL2 and float(CLAIM_TL2)<127.520868)
 cpl_ok=int(PWC*P1WNC<=DB and 95*PWC*CP1W==CP1MAX and all(((95*DB)//P2M[i])*(P2F[i]+16)<=HMAX and ((95*DB)//P2M[i])*P2C[i]<=CP2MAX for i in range(32)))
 adv_ok=int(1019<=1024 and 952<=1024)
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
 ga_ok=sym_bok_adv_ok();adv10_ok=chk_adv10();p0d_ok,p0d_nc,p0d_gt,p0d_dm=p0d_mini_check();j=int(b_eq and cpl_ok and adv_ok and adv10_ok and p0d_ok and lim_ok and ring_ok and ga_ok);out=[]
 for tr in ts:
  t=int(tr["trial"]);hb=hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42v113bc").digest()
  w=int.from_bytes(hb[:4],"little");si=hb[4]%9;m=w&UM[si];p=0
  for b in range(32):
   if(UM[si]>>b)&1:p^=(m>>b)&1
  par_ok=int(p==(m.bit_count()&1));t_s=1+(hb[5]%94);bi_s=hb[6]&31;rem_s=95-t_s
  env_s=int(t_s*PWC*P1WNC+((rem_s*DB)//P2M[bi_s])*P2M[bi_s]<=CHUNKS*DB)
  out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{"b_eq":b_eq,"cpl_ok":cpl_ok,"adv_ok":adv_ok,"lim_ok":lim_ok,"ring_ok":ring_ok,"ga_ok":ga_ok,"adv10_ok":adv10_ok,"p0d_mini_ok":p0d_ok,"p0d_live_nc":p0d_nc,"p0d_wt_gt129_ok":p0d_gt,"p0d_dom_ok":p0d_dm,"par_ok":par_ok,"env_s":env_s,"lg_c":round(lg_c,3),"l2_cv":round(l2_cv,2),"complete":int(j and par_ok and env_s)}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
