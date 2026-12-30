import json,math,struct,sys
M=0xFFFFFFFF;B31=0x80000000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int(((p**0.5)%1.0)*(1<<32))for p in _P[:8])
K=tuple(int(((p**(1.0/3.0))%1.0)*(1<<32))for p in _P[:42])
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
def stp(st,w,r):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+((e&f)^((~e&M)&g))+K[r]+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def r_rng(st,W,lo,hi):
 for r in range(lo,hi):st=stp(st,W[r],r)
 return st
def exp40(b):
 W=list(b)
 for t in range(16,40):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def compress_r(cv,blk,nr):
 W=list(blk)
 for t in range(16,nr):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 s=r_rng(cv,W,0,nr);return tuple((cv[i]+s[i])&M for i in range(8))

W16T=(0x23c28417,0x23828515,0x23828415,0x23c28517);D11T=(0xffdfb000,0x00205000,0xffe05000,0x001fb000);T12T=(0x0040a000,0xffbf6000,0x003f6000,0xffc0a000)
K6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004);W15L=0xb0577440;DW15=0xf0ffe000;DW14=0x0a020000;DW10=0x14044aa8
def r64(s):
 s=(s+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF;z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF;return s,(z^(z>>31))&M
def rt(sb,ti):
 st=int.from_bytes(sb[:8],'big');did=(sb[0]^ti)&3;w16=W16T[did];d11=D11T[did];tgt25=(-d11-T12T[did])&M
 apm_bad=0
 for m in range(64):
  w15=W15L
  for b in range(6):
   if(m>>b)&1:w15^=K6[b]
  if((s0((w15+DW15)&M)-s0(w15)+DW14)&M)!=0 or((s1((w15+DW15)&M)-s1(w15)+DW10)&M)!=0:apm_bad+=1
 w16_bad=int(((s0((w16+B31)&M)-s0(w16)+DW15)&M)!=0 or((s1((w16+B31)&M)-s1(w16)+d11)&M)!=0)
 nd=64 if ti==0 else 16;blk=[0]*16
 for i in range(16):st,blk[i]=r64(st)
 f25=ma=mb=jn=0
 for j in range(nd):
  blk[15]=j;W=exp40(blk);cv=compress_r(IV,tuple(blk),40)
  a=int(((s1((W[25]+B31)&M)-s1(W[25]))&M)==tgt25);b=int((cv[0]&1)==0)
  f25+=a;ma+=a;mb+=b;jn+=(a&b)
 jd=abs(jn/nd-(ma/nd)*(mb/nd))
 w15_c_bad=0
 for ci in range(64):
  wc=W15L^((0x10 if ci&1 else 0)|(0x40 if ci&2 else 0)|(0x80 if ci&4 else 0)|(0x100 if ci&8 else 0)|(0x200 if ci&16 else 0)|(0x400 if ci&32 else 0))
  if((s0((wc+DW15)&M)-s0(wc)+DW14)&M)!=0 or((s1((wc+DW15)&M)-s1(wc)+DW10)&M)!=0:w15_c_bad+=1
 return{'did':did,'k6_apm_bad':apm_bad,'w15_cube_bad':w15_c_bad,'w16_bad':w16_bad,'n_draws':nd,'f25_hits':f25,'f25_rate':round(f25/nd,4),'joint_diff':round(jd,4),'complete':int(apm_bad==0 and w15_c_bad==0 and w16_bad==0)}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
