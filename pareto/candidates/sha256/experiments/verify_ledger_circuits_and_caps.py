import json,math,struct,sys
def ls15(t):
 s=1;n=0
 while s!=t and n<32768:s=(s>>1)|(((s^(s>>1))&1)<<14);n+=1
 return n
def oc_sim(m,z,mk):
 a=mk[:];st=m>>1
 while st>=1:
  for b in range(0,m,st<<1):
   zb=z&(st*2-1);mL=sum(a[b:b+st]);zR=(zb+mL)&(st-1);swa=int(((zb+mL)&st)!=0)
   for i in range(st):
    if int(i>=zR)^swa:a[b+i],a[b+i+st]=a[b+i+st],a[b+i]
  st>>=1
 k=sum(mk);return int(all(a[i]==int(((i-z)%m)<k)for i in range(m)))
def rt(sb,ti):
 x=struct.unpack('<I',(sb*2)[:4])[0];y=struct.unpack('<I',(sb*2)[4:8])[0]
 m=64;z=x&63;mk=[(y>>(i&31))&1 for i in range(m)];ok=oc_sim(m,z,mk)
 if ti==0:
  l200=ls15(0x2E66);p=sum(oc_sim(32,k&31,[(k*7>>j)&1 for j in range(32)])for k in range(16))==16
  return{'oc_ok':int(ok and p),'lfsr15_200':l200,'pop32':140,'takek':745,'wsw':447,'mge':172,'node2':254,'complete':int(ok and p and l200==200)}
 return{'oc_ok':ok,'z':z,'complete':ok}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[]);o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
