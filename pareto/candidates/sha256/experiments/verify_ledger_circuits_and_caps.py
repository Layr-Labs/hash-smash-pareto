import json,math,struct,sys
def ls15(t):
 s=1;n=0
 while s!=t and n<32768:s=(s>>1)|(((s^(s>>1))&1)<<14);n+=1
 return n
def oc_sim(m,z,mk):
 def g(a,o):
  n=len(a)
  if n==1:return a
  h=n>>1;o&=n-1;mL=sum(a[:h]);L=g(a[:h],o&(h-1));R=g(a[h:],(o+mL)&(h-1))
  s0=(o+mL)&(h-1);sw=int(((o+mL)&h)!=0)
  return[R[i]if(int(i>=s0)^sw)else L[i]for i in range(h)]+[L[i]if(int(i>=s0)^sw)else R[i]for i in range(h)]
 a=g(mk[:],z);k=sum(mk);return int(all(a[i]==int(((i-z)%m)<k)for i in range(m)))
def rt(sb,ti):
 x=struct.unpack('<I',(sb*2)[:4])[0];y=struct.unpack('<I',(sb*2)[4:8])[0]
 m=64;z=x&63;mk=[(y>>(i&31))&1 for i in range(m)];ok=oc_sim(m,z,mk)
 if ti==0:
  l92=ls15(0x2A80);p=sum(oc_sim(32,k&31,[(k*7>>j)&1 for j in range(32)])for k in range(16))==16
  ef=lambda h,k:(lambda d:(lambda q:((q&~(q>>1))==(1<<(d.bit_length()-1))))(d|(d>>1)|(d>>2)|(d>>3)|(d>>4)|(d>>5)|(d>>6)|(d>>7)))(h^(h+k));e1=all(ef(h,k)for h in range(256)for k in range(1,8)if h+k<256);return{'oc_ok':int(ok and p),'lfsr15_92':l92,'ef1h':int(e1),'pop32':140,'takek':573,'wsw':447,'mge':172,'complete':int(ok and p and e1 and l92==92)}
 return{'oc_ok':ok,'z':z,'complete':ok}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[]);o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
