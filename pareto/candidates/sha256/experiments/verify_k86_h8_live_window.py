import json,math,struct,sys
CAP_B11=0x02400000
def lfsr12_step(x):
 fb=((x>>0)^(x>>6)^(x>>8)^(x>>11))&1
 return((x>>1)|(fb<<11))&0xFFF
def lfsr15_step(x):
 return((x>>1)|(((x^(x>>1))&1)<<14))&0x7FFF
def lfsr15_cnt(tgt):
 s=1;n=0
 while s!=tgt and n<32768:s=lfsr15_step(s);n+=1
 return n
def rt(sb,ti):
 seed12=(struct.unpack('<H',sb[:2])[0]&0xFFF)or 1
 x=seed12;n=0;seen=set()
 while True:
  x=lfsr12_step(x);n+=1
  if x==seed12 or n>4096:break
  seen.add(x)
 inc=(sb[2]&255)+1;ov=(CAP_B11-1)+inc>=CAP_B11;neg=int((CAP_B11-inc-1)>=CAP_B11)
 l256=lfsr15_cnt(0x4800);l528=lfsr15_cnt(0x1860)
 ok=int(n==4095 and x==seed12 and len(seen)==4094 and ov and not neg and l256==256 and l528==528)
 return{'seed12':seed12,'lfsr12_period':n,'wrap_ok':int(x==seed12),'b11_guard_ok':int(ov),'neg_ok':int(not neg),'lfsr15_256':l256,'lfsr15_528':l528,'complete':ok}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
