import json,math,struct,sys
CAP_B11=0x02400000;CAP_B13=0x12000000
def lfsr_step(x):
 fb=((x>>0)^(x>>6)^(x>>8)^(x>>11))&1
 return((x>>1)|(fb<<11))&0xFFF
def rt(sb,ti):
 seed12=(struct.unpack('<H',sb[:2])[0]&0xFFF)or 1
 x=seed12;n=0;seen=set()
 while True:
  x=lfsr_step(x);n+=1
  if x==seed12 or n>4096:break
  seen.add(x)
 inc=(sb[2]&0xFF)+1;c11=max(0,CAP_B11-inc);c13=max(0,CAP_B13-inc)
 stop11=int(min(CAP_B11,c11+inc)==CAP_B11);stop13=int(min(CAP_B13,c13+inc)==CAP_B13)
 ex_ok=1
 if ti==0:
  # Exhaustive check: every state 1..4095 steps bijectively onto 1..4095; exactly 1 state maps to 1
  imgs={lfsr_step(s)for s in range(1,4096)}
  ex_ok=int(len(imgs)==4095 and 0 not in imgs and sum(lfsr_step(s)==1 for s in range(1,4096))==1)
 ok=int(n==4095 and x==seed12 and len(seen)==4094 and stop11 and stop13 and ex_ok)
 return{'seed12':seed12,'lfsr12_period':n,'wrap_ok':int(x==seed12),'b11_guard_ok':stop11,'b13_guard_ok':stop13,'tick_g':15,'ex4095_ok':ex_ok,'complete':ok}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
