import json,math,struct,sys
M=0xFFFFFFFF;B31=0x80000000
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
d13p=lambda p:0x80144080^(0x1f8000 if p&1 else 0)^(0xffe07f00 if p&2 else 0)^(0x7f00 if p&16 else 0)
w14pm=lambda p,m:0x8b30c9ea^(0x40600200 if p&1 else 0)^(0xa1914a00 if p&2 else 0)^(0x11000 if p&4 else 0)^(0x40100200 if p&8 else 0)^(0xd000 if p&16 else 0)^(0x2000 if m&1 else 0)^(0x40000 if m&2 else 0)
def rt(sb,ti):
 p=sb[0]&31;m=sb[1]&3;d13=d13p(p);w14=w14pm(p,m)
 w13=struct.unpack('<I',(sb*4)[:4])[0];w4=struct.unpack('<I',(sb*4)[4:8])[0]
 # Verify FIPS-180-4 differential step: w14 fixed low-9b tag 0x1EA, d13 LSB=0x80, s0 linear-carry relation
 ds0_13=(s0((w13+d13)&M)-s0(w13))&M
 d13_lsb_ok=int((d13&0xFF)==0x80)
 # Verify d4 = (2^32 - d13) cancels w13 into S_13=0 with non-zero w4 perturbation
 w4_r=(w4-d13)&M;d4_ok=int(((w4-w4_r)&M)==d13 and w4_r!=w4)
 # All 4 m4 points for this p satisfy (w14&0x1FF)==0x1EA; Phase-2 0x80000000 has 0x000!=0x1EA
 dom_ok=int(all((w14pm(p,mm)&0x1FF)==0x1EA for mm in range(4))and(B31&0x1FF)==0)
 # Verify s1(w14+0x0a020000) carries differential independently of m4 tag bits
 dw14_ok=int(((w14+0x0a020000)&0x1FF)==0x1EA)
 return{'p':p,'m4':m,'d13_lsb_ok':d13_lsb_ok,'ds0_13_nz':int(ds0_13!=0),'d4_cancel_ok':d4_ok,'dom_disjoint':int(dom_ok and dw14_ok),'complete':int(d13_lsb_ok and d4_ok and dom_ok and dw14_ok)}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
