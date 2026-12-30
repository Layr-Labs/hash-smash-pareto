import json,math,struct,sys
M=0xFFFFFFFF;B31=0x80000000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int(((p**.5)%1)*(1<<32))for p in _P[:8])
K=tuple(int(((p**(1/3))%1)*(1<<32))for p in _P[:42])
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
def compress_r(cv,blk,nr):
 W=list(blk)
 for t in range(16,nr):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 s=r_rng(cv,W,0,nr);return tuple((cv[i]+s[i])&M for i in range(8))

def r64(s):
 s=(s+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF;z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF;return s,(z^(z>>31))&M
def rt(sb,ti):
 r=int.from_bytes(sb[:8],'big');nw=16 if ti==0 else 4;w=[];b=[]
 for _ in range(nw):
  c=0
  for _ in range(16):
   r,u=r64(r);r,x=r64(r)
   if((u^x)&15)==0:c+=1;b.append((u>>4)&255)
  w.append(c)
 m=sum(w)/nw;v=sum((x-m)**2 for x in w)/(nw-1)if nw>1 else 0;d={}
 for k in b:d[k]=d.get(k,0)+1
 nd=24 if ti==0 else 6;h=o=0;blk=[0]*16
 for i in range(16):r,blk[i]=r64(r)
 for j in range(nd):
  blk[15]=j;c=d.get(compress_r(IV,tuple(blk),40)[0]&255,0);h+=c>=1;o+=c>=2
 pu=1-(1-len(d)/256)**nd if d else 0
 l=0.4+(sb[0]&31)*.05;ws=(.2,.5,.3);ps=(.05+(sb[1]&31)/64,.05+(sb[2]&31)/64,.05+(sb[3]&31)/64)
 es=sum(ws[i]*(1-ps[i])for i in range(3))
 pdir=1-sum(math.exp(-l)*(l**n/math.factorial(n))*es**n for n in range(30))
 plap=-math.expm1(-l*sum(ws[i]*ps[i]for i in range(3)))
 err=abs(pdir-plap);nok=int(abs(pdir+math.expm1(-l*max(ps)))>1e-3)
 xx=.1+(sb[0]&63)/64;ll=1e-5*(1+(sb[1]&7));cc=int(-math.expm1(-xx*(1-ll))>=(1-ll)*-math.expm1(-xx)-1e-12)
 ok=int(err<1e-9 and nok and cc)
 return{'w':nw,'c':len(b),'disp':round(v/m,3)if m>0 else 0,'d':nd,'h':h,'o':o,'pu':round(pu,4),'cp_err':round(err,12),'neg_ok':nok,'cc':cc,'complete':ok}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
