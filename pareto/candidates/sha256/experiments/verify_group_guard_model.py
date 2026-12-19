import hashlib,json,random,sys
R=range
M32=0xFFFFFFFF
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
 def __init__(s):
  s.gid=[M32]*3;s.gcl=[0]*3;s.lg=M32;s.lp=0;s.n=0;s.w=[0]*16;s.rem=0
 def gen(s,gid):
  s.gid=[gid,s.gid[0],s.gid[1]];s.gcl=[0,s.gcl[0],s.gcl[1]]
 def hit(s,cn,a,w18):
  p0=cn&3;g1=a>p0;g2=a>p0+4;sl=2 if g2 else(1 if g1 else 0)
  pos=(((p0+8)if g2 else((p0+4)if g1 else p0))-a)&3
  gid=s.gid[sl];cf=s.gcl[sl];sm=gid==s.lg and pos==s.lp
  if(not sm)and cf!=0:return 0,"dup"
  if not sm:
   s.gcl[sl]=1;s.lg=gid;s.lp=pos;s.n=0
  n=s.n;cl=n>15
  for k in R(16):
   if n>k and cb_v1f((w18-s.w[k])&M32):cl=True
  if cl:return 0,("cap" if n>15 else "clash")
  s.w[n]=w18;s.n=n+1
  return 1,"acc"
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
 pool=[];cands=[rnd.getrandbits(32)for _ in R(400)]
 for w in cands:
  if all(not cb_ref((w-p)&M32)for p in pool):pool.append(w)
  if len(pool)==40:break
 g=G();[g.gen(1)];res=[g.hit(3,0,w)[1]for w in pool[:20]]
 burst_ok=int(len(pool)>=20 and res.count("acc")==16 and res[16:]==["cap"]*(len(res)-16))
 S=0;H=0;ACC=0;DUP=0;CL=0;CAP=0;MAXA=0;MISM=0;MULTI=0
 for sc in R(1500):
  g=G();cnt=0;orc_claimed=set();orc_last=None;orc_list=[];per={}
  S+=1;gcount=0;cn=-1
  for step in R(36):
   cn+=1
   if cn&3==0:g.gen(gcount);gcount+=1
   for _ in R(rnd.randrange(0,4)):
    a=rnd.randrange(0,min(7,cn)+1);w=rnd.choice(pool)if rnd.random()<0.35 else rnd.getrandbits(32)
    c=cn-a;gi=c>>2;po=c&3
    sm=orc_last==(gi,po)
    if not sm and gi in orc_claimed:exp=0
    else:
     if not sm:orc_claimed.add(gi);orc_last=(gi,po);orc_list=[]
     exp=int(len(orc_list)<16 and all(not cb_ref((w-p)&M32)for p in orc_list))
     if exp:orc_list.append(w)
    got,why=g.hit(cn,a,w);H+=1
    MISM+=int(got!=exp);ACC+=got;DUP+=int(why=="dup");CL+=int(why=="clash");CAP+=int(why=="cap")
    if got:
     per.setdefault(gi,set()).add(po);MAXA=max(MAXA,g.n)
  MULTI+=sum(1 for v in per.values()if len(v)>1)
 ok=int(map_ok and cb_ok and burst_ok and MISM==0 and MULTI==0 and MAXA<=16)
 out=[]
 for q in bc["trials"]:
  obs={"guard_model_ok":ok,"slot_map_checks":map_n,"slot_map_ok":map_ok,"cb_equiv_samples":cb_n,"cb_equiv_ok":cb_ok,"cap16_burst_ok":burst_ok,"scenarios":S,"hits":H,"accepted":ACC,"dup_rejected":DUP,"clash_rejected":CL,"cap_rejected":CAP,"max_accepted_per_claim":MAXA,"oracle_mismatch":MISM,"groups_with_two_claiming_cvs":MULTI}if q["trial"]==0 else{"ok":ok}
  out.append({"trial":q["trial"],"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
