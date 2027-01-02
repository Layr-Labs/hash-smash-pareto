import json,math,struct,sys
M=0xFFFFFFFF;D4R=0x8013bf80;X12=0x676597b4;D11=(0xffdfb000,0x00205000,0xffe05000,0x001fb000)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
def did_t(t):
 t1=(t>>1)&1;t2=(t>>2)&1;t3=(t>>3)&1;t6=(t>>6)&1;t7=(t>>7)&1;t8=(t>>8)&1;p8=(t1&t2)^t3;a=t7^t1^t6;b=t8^t1^p8^t6
 return(b<<1)|(a^b)
def rc_t(t):
 t0=t&1;t1=(t>>1)&1;t2=(t>>2)&1;t3=(t>>3)&1;t4=(t>>4)&1;t5=(t>>5)&1;t6=(t>>6)&1;t7=(t>>7)&1;t8=(t>>8)&1;p8=(t1&t2)^t3;c8=p8^(t1&t2&t3)
 return 4|(t0<<3)|((t0^1)<<4)|(0xE0 if t1 else 0)|(t2<<8)|(t3<<9)|(0xC00 if c8 else 0)|((c8^1)<<12)|(t4<<13)|((t4^1)<<14)|(t5<<16)|(0x60000 if not t5 else 0)|(3<<20)|(0xC00000 if t6 else 0)|((t6^1)<<24)|(0x1E000000 if t7 else 0)|((t7^1)<<29)|(t8<<30)|((t8^1)<<31)
def vvu_t(t):
 t0=t&1;t1=(t>>1)&1;t2=(t>>2)&1;t3=(t>>3)&1;t4=(t>>4)&1;t5=(t>>5)&1;t6=(t>>6)&1;t7=(t>>7)&1;t8=(t>>8)&1;p8=(t1&t2)^t3
 v=(t0<<2)|((t1^1)<<4)|(t1<<5)|((1^t1^t2)<<7)|(0x300 if not p8 else 0)|(p8<<10)|(t4<<12)|(0x18000 if not t5 else 0)|(t5<<18)|((t6^1)<<21)|(t6<<22)|(0x3000000 if not t7 else 0)|(t7<<26)|((t8^1)<<29)|(t8<<30)
 return(~v)&X12
def chk_t(t):
 d=did_t(t);d11=D11[d];d12=(rc_t(t)-D4R)&M;vv=vvu_t(t)
 t0=t&1;t1=(t>>1)&1;t5=(t>>5)&1;t6=(t>>6)&1;t7=(t>>7)&1;t8=(t>>8)&1
 ub0=(vv&0xB4)|9;ub1=((vv>>8)&0x97)|0x20
 ub2=((vv>>16)&0x65)|((1^t1^t7)<<1)|8|((1^t1^t6)<<4)|((t0^t1^t6^t7)<<7)
 ub3=((vv>>24)&0x67)|((1^t5^t8)<<3)|16|((1^t5^t7)<<7)
 w12=(~(ub0|(ub1<<8)|(ub2<<16)|(ub3<<24)))&M
 return d,int(((s0((w12+d12)&M)-s0(w12)+2*d11)&M)==0)
def rt(sb,ti):
 t_s=struct.unpack('<H',sb[:2])[0]&511;d_s,ok_s=chk_t(t_s)
 if ti==0:
  cnt=[0,0,0,0];bad=0
  for t in range(512):
   d,ok=chk_t(t);cnt[d]+=1;bad+=1-ok
  return{'balanced_128':int(cnt==[128,128,128,128]),'parity_bad':bad,'seed_t9':t_s,'complete':int(cnt==[128,128,128,128]and bad==0 and ok_s)}
 return{'t9':t_s,'did':d_s,'parity_ok':ok_s,'complete':ok_s}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
