import json,struct,sys
CAP_B11=0x02400000
def r64(x):return((x>>1)|(x<<63))&0xFFFFFFFFFFFFFFFF
def r128(a,b):return((a>>1)|((b&1)<<63))&0xFFFFFFFFFFFFFFFF,((b>>1)|((a&1)<<63))&0xFFFFFFFFFFFFFFFF
def r32(x):return((x>>1)|(x<<31))&0xFFFFFFFF
def ring_test(cap):
 ra,rb,r1,hi,st,e,s=1,0,1,0,0,0,set()
 for t in range(1,4096*cap+1):
  ra,rb=r128(ra,rb)
  if ra&1:
   r1=r32(r1)
   if r1&1:
    hi+=1
    if hi>=cap:st=1
  if t<=4096:s.add((ra,rb,r1))
  if t<4096*cap and st:e=1
  if t%4096 and hi!=t//4096:e=1
 if len(s)!=4096:e=1
 return ra,rb,r1,hi,st,e,len(s)
def lfsr15_step(x):return((x>>1)|(((x^(x>>1))&1)<<14))&0x7FFF
def lfsr15_cnt(tgt):
 s=1;n=0
 while s!=tgt and n<32768:s=lfsr15_step(s);n+=1
 return n
def rt(sb,ti):
 cap=1+(sb[0]&1);ra,rb,r1,hi,st,e,uq=ring_test(cap)
 eq=all((v*4095)//4096*4096==v*4095 for v in(0x0005D000,0x0206C000,0x08183000))
 inc=(sb[2]&255)+1;ov=(CAP_B11-1)+inc>=CAP_B11;neg=int((CAP_B11-inc-1)>=CAP_B11)
 l256=lfsr15_cnt(0x4800);l528=lfsr15_cnt(0x1860)
 ok=int(ra==1 and rb==0 and r1==1 and hi==cap and st==1 and not e and uq==4096 and eq and ov and not neg and l256==256 and l528==528)
 return{'ring_cyc':4096,'ring_uniq':uq,'cap':cap,'hi':hi,'stop_ok':int(st==1 and not e),'hi_eq':int(eq),'b11_guard_ok':int(ov),'neg_ok':int(not neg),'lfsr15_256':l256,'lfsr15_528':l528,'complete':ok}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(bytes.fromhex(str(tr['seed'])),ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
