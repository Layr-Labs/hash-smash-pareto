import json,math,struct,sys
CAP_B11=0x10736E00
def lfsr9_step(x):
 return(x>>1)^(0x108 if(x&1)else 0)
def rt(sb,ti):
 seed9=(struct.unpack('<H',sb[:2])[0]&0x1FF)or 1
 x=seed9;n=0;seen=set()
 while True:
  x=lfsr9_step(x);n+=1
  if x==seed9 or n>512:break
  seen.add(x)
 inc=(sb[2]&255)+1;ov=(CAP_B11-1)+inc>=CAP_B11;neg=int((CAP_B11-inc-1)>=CAP_B11)
 ok=int(n==511 and x==seed9 and len(seen)==510 and ov and not neg)
 return{'seed9':seed9,'lfsr9_period':n,'wrap_ok':int(x==seed9),'b11_guard_ok':int(ov),'neg_ok':int(not neg),'complete':ok}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
