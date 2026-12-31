import json,math,struct,sys
M=0xFFFFFFFF;PM=[4206714581, 1645544000, 1455275964, 1610945024, 1073811968, 1073807360];PV=[2988269121, 33620032, 336666376, 1610879488, 1073742336, 0]
rotl=lambda x,n:((x<<n)|(x>>(32-n)))&M
def qr(s,a,b,c,d):
 s[a]=(s[a]+s[b])&M;s[d]=rotl(s[d]^s[a],16);s[c]=(s[c]+s[d])&M;s[b]=rotl(s[b]^s[c],12)
 s[a]=(s[a]+s[b])&M;s[d]=rotl(s[d]^s[a],8);s[c]=(s[c]+s[d])&M;s[b]=rotl(s[b]^s[c],7)
def chacha20_block(kb,cw):
 st=[0x61707865,0x3320646e,0x79622d32,0x6b206574]+list(struct.unpack('<8I',kb))+list(cw);x=st[:]
 for _ in range(10):
  qr(x,0,4,8,12);qr(x,1,5,9,13);qr(x,2,6,10,14);qr(x,3,7,11,15)
  qr(x,0,5,10,15);qr(x,1,6,11,12);qr(x,2,7,8,13);qr(x,3,4,9,14)
 return[(x[i]+st[i])&M for i in range(16)]
def br32(x):
 x=((x&0x55555555)<<1)|((x>>1)&0x55555555);x=((x&0x33333333)<<2)|((x>>2)&0x33333333)
 x=((x&0x0F0F0F0F)<<4)|((x>>4)&0x0F0F0F0F);x=((x&0x00FF00FF)<<8)|((x>>8)&0x00FF00FF)
 return((x<<16)|(x>>16))&M
def krey32_step(s):
 a1,a2,b1,b2,c1,c2,c3=s[1],s[2],s[4],s[5],s[7],s[8],s[9];kw,vw=s[10],s[14]
 a65=((a2>>30)|(a1<<2))&M;a92=((a2>>3)|(a1<<29))&M;a90=((a2>>5)|(a1<<27))&M;a91=((a2>>4)|(a1<<28))&M;a68=((a2>>27)|(a1<<5))&M
 b68=((b2>>27)|(b1<<5))&M;b83=((b2>>12)|(b1<<20))&M;b81=((b2>>14)|(b1<<18))&M;b82=((b2>>13)|(b1<<19))&M;b77=((b2>>18)|(b1<<14))&M
 c65=((c2>>30)|(c1<<2))&M;c110=((c3>>17)|(c2<<15))&M;c108=((c3>>19)|(c2<<13))&M;c109=((c3>>18)|(c2<<14))&M;c86=((c2>>9)|(c1<<23))&M
 t1=a65^a92;t2=b68^b83;t3=c65^c110^kw;z=(t1^t2^t3)&M
 n1=(t1^(a90&a91)^b77^vw)&M;n2=(t2^(b81&b82)^c86)&M;n3=(t3^(c108&c109)^a68)&M
 s[2],s[1],s[0]=s[1],s[0],n3;s[5],s[4],s[3]=s[4],s[3],n1;s[9],s[8],s[7],s[6]=s[8],s[7],s[6],n2
 s[10],s[11],s[12],s[13]=s[11],s[12],s[13],s[10];s[14],s[15],s[16],s[17]=s[15],s[16],s[17],s[14];return z
def krey32_init(kw,vw):
 rk0,rk1,rk2=br32(kw[0]),br32(kw[1]),br32(kw[2]);rv0,rv1,rv2,rv3=br32(vw[0]),br32(vw[1]),br32(vw[2]),br32(vw[3])
 s=[rk0,rk1,rk2&0xFFFFFFF8,rv0,rv1,rv2&0xFFFFF000,((rv2<<20)|(rv3>>12))&M,((rv3<<20)|0xFFFFF)&M,M,0xFFFC0000,kw[0],kw[1],kw[2],kw[3],vw[0],vw[1],vw[2],vw[3]]
 for _ in range(36):krey32_step(s)
 return s
def derive_key(sb):
 if len(sb)==32:return sb
 raw=(sb*(32//max(1,len(sb))+1))[:32]
 return struct.pack('<8I',*chacha20_block(raw,(0x42690001,0,0,0))[:8])

def unpack(z):
 out=[];p=0
 for wi in range(6):
  v=PV[wi]
  for b in range(32):
   if((PM[wi]>>b)&1)==0:v|=((z[p>>5]>>(p&31))&1)<<b;p+=1
  out.append(v)
 return out,p
def rt(sb,ti):
 key=derive_key(sb);cb=chacha20_block(key,(ti&M,7,0,0))
 kw=cb[:4];vw=cb[4:8];vw_alt=[vw[0]^1,vw[1],vw[2],vw[3]]
 s0=krey32_init(kw,vw);z0=[krey32_step(s0)for _ in range(4)]
 s1=krey32_init(kw,vw_alt);z1=[krey32_step(s1)for _ in range(4)]
 s2=krey32_init(kw,vw);z2=[krey32_step(s2)for _ in range(4)]
 u,p=unpack(z0)
 ok_mask=int(p==128 and all((u[i]&PM[i])==PV[i]for i in range(6)))
 ok_det=int(z0==z2);ok_av=int(z0!=z1)
 return{'bits_used':p,'mask_ok':ok_mask,'det_ok':ok_det,'iv_avalanche_ok':ok_av,'ones_128':sum(bin(w).count('1')for w in z0),'complete':int(ok_mask and ok_det and ok_av)}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
