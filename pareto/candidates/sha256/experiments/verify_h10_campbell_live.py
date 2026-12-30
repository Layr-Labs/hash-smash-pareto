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

def r64(s):
 s=(s+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF;z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF;return s,(z^(z>>31))&M
def rt(sb,ti):
 rng=int.from_bytes(sb[:8],'big');nw=16 if ti==0 else 4;ns=16;wins=[];bank=[]
 for _ in range(nw):
  c=0
  for _ in range(ns):
   rng,w=r64(rng);rng,x=r64(rng)
   if((w^x)&0xF)==0:c+=1;bank.append((w>>4)&0xFF)
  wins.append(c)
 mw=sum(wins)/nw;vw=sum((x-mw)**2 for x in wins)/(nw-1)if nw>1 else 0.0
 b8={}
 for k in bank:b8[k]=b8.get(k,0)+1
 nd=24 if ti==0 else 6;hits=ovl=0;blk=[0]*16
 for i in range(16):rng,blk[i]=r64(rng)
 for j in range(nd):
  blk[15]=j;cnt=b8.get(compress_r(IV,tuple(blk),40)[0]&0xFF,0)
  if cnt>=1:hits+=1
  if cnt>=2:ovl+=1
 pu=1.0-(1.0-len(b8)/256.0)**nd if b8 else 0.0
 return{'h10_wins':nw,'h10_cores':len(bank),'h10_disp':round(vw/mw,3)if mw>0 else 0.0,'h10_p2_draws':nd,'h10_hits':hits,'h10_ovl':ovl,'h10_p_union_th':round(pu,4),'complete':1}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
