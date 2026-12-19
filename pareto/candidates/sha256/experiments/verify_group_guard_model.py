import hashlib,json,random,sys
R=range
M32=0xFFFFFFFF
CAPN=4
def cb_ref(dw):
 st=1
 for b in R(32):
  db=(dw>>b)&1;pm=(0x01053a03>>b)&1;m=1<<db
  nf=((1|m)if st&1 else 0)|((2|m)if(st>>1)&1 else 0)
  st=(st&m)if pm else nf
 return int(st!=0)
def cb_v1f(dw):
 st=1
 for b in R(32):
  db=(dw>>b)&1;m=(db+1)&255
  nf=(((1|m)if st&1 else 0)|((2|m)if(st>>1)&1 else 0))&255
  st=(st&m)if(0x01053a03>>b)&1 else nf
 return int(st!=0)
class G:
 """engine model: 12 CV states sp=4*slot+pos, each (count, CAPN stored W18); rotation with the B0 ring at group generation"""
 def __init__(s):
  s.n=[0]*12;s.w=[[0]*CAPN for _ in R(12)]
 def gen(s):
  for p in R(4):
   s.w[8+p]=list(s.w[4+p]);s.w[4+p]=list(s.w[p]);s.n[8+p]=s.n[4+p];s.n[4+p]=s.n[p];s.n[p]=0
 def hit(s,cn,a,w18):
  p0=cn&3;g1=a>p0;g2=a>p0+4;sl=2 if g2 else(1 if g1 else 0)
  pos=(((p0+8)if g2 else((p0+4)if g1 else p0))-a)&3;i=4*sl+pos
  n=s.n[i];cl=n>CAPN-1
  for k in R(CAPN):
   if n>k and cb_v1f((w18-s.w[i][k])&M32):cl=True
  if cl:return 0
  s.w[i][n]=w18;s.n[i]=n+1
  return 1
def main():
 bc=json.loads(sys.stdin.read())
 rnd=random.Random(0x5EED39)
 map_ok=1;map_n=0
 for cn in R(8,300):
  for a in R(8):
   p0=cn&3;g1=a>p0;g2=a>p0+4;sl=2 if g2 else(1 if g1 else 0);pos=(((p0+8)if g2 else((p0+4)if g1 else p0))-a)&3
   map_n+=1;map_ok&=int(((cn-a)>>2)==(cn>>2)-sl and((cn-a)&3)==pos and 0<=sl<=2)
 cb_n=0;cb_ok=1
 for i in R(4096):
  dw=rnd.getrandbits(32)if i>=64 else(1<<(i%32)if i<32 else(M32^(1<<(i%32))if i<64 else 0))
  cb_n+=1;cb_ok&=int(cb_ref(dw)==cb_v1f(dw))
 pool=[]
 for w in(rnd.getrandbits(32)for _ in R(400)):
  if all(not cb_ref((w-p)&M32)for p in pool):pool.append(w)
  if len(pool)==12:break
 g=G();g.gen();res=[g.hit(3,0,w) for w in pool[:8]]
 burst_ok=int(len(pool)>=8 and res==[1]*CAPN+[0]*(8-CAPN))
 S=0;H=0;ACC=0;REJ=0;MAXCV=0;MAXG=0;MISM=0
 for sc in R(1500):
  g=G();orc={};S+=1;cn=-1
  for step in R(36):
   cn+=1
   if cn&3==0:g.gen()
   for _ in R(rnd.randrange(0,4)):
    a=rnd.randrange(0,min(7,cn)+1);w=rnd.choice(pool)if rnd.random()<0.35 else rnd.getrandbits(32)
    c=cn-a;lst=orc.setdefault(c,[])
    exp=int(len(lst)<CAPN and all(not cb_ref((w-p)&M32)for p in lst))
    if exp:lst.append(w)
    got=g.hit(cn,a,w);H+=1;MISM+=int(got!=exp);ACC+=got;REJ+=1-got
  per={}
  for c,l in orc.items():
   MAXCV=max(MAXCV,len(l));per[c>>2]=per.get(c>>2,0)+len(l)
  MAXG=max(MAXG,max(per.values())if per else 0)
 ok=int(map_ok and cb_ok and burst_ok and MISM==0 and MAXCV<=CAPN and MAXG<=4*CAPN)
 out=[]
 for q in bc["trials"]:
  obs={"guard_model_ok":ok,"slot_map_checks":map_n,"slot_map_ok":map_ok,"cb_equiv_samples":cb_n,"cb_equiv_ok":cb_ok,"cap4_burst_ok":burst_ok,"scenarios":S,"hits":H,"accepted":ACC,"rejected":REJ,"max_accepted_per_cv":MAXCV,"max_accepted_per_group":MAXG,"oracle_mismatch":MISM}if q["trial"]==0 else{"ok":ok}
  out.append({"trial":q["trial"],"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
