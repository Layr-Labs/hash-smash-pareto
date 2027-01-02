import json,math,sys
M=0xFFFFFFFF;B31=0x80000000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int(((p**.5)%1)*(1<<32))for p in _P[:8])
K=tuple(int(((p**(1/3))%1)*(1<<32))for p in _P[:40])
W16T=(0x23c28417,0x23828515,0x23828415,0x23c28517);D11T=(0xffdfb000,0x00205000,0xffe05000,0x001fb000);T12T=(0x0040a000,0xffbf6000,0x003f6000,0xffc0a000)
K6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004);W15L=0xb0577440;DW15=0xf0ffe000;DW14=0x0a020000;DW10=0x14044aa8
def s0(x):return(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M
def s1(x):return(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
def r64(s):
 s=(s+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF;z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF;return s,(z^(z>>31))&M
def _mk(n):
 p=sum(1<<(33*j)for j in range(n));rm=lambda k:(M>>k)*p;sh=lambda k:((M<<k)&M)*p
 return p,M*p,sum(j<<(33*j)for j in range(n)),tuple(rm(k)for k in(2,3,6,7,10,11,13,17,18,19,22,25)),tuple(sh(32-k)for k in(2,6,7,11,13,17,18,19,22,25))
_MK={48:_mk(48),128:_mk(128)}
def _ref40(w15,j):
 W=list(w15)+[j]+[0]*24
 for t in range(16,40):W[t]=(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M
 a,b,c,d,e,f,g,h=IV
 for r in range(40):
  S1=(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))&M
  S0=(((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))&M
  t1=(h+S1+(g^(e&(f^g)))+K[r]+W[r])&M;t2=(S0+((a&b)|(c&(a^b))))&M
  a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
 return W[25],a
def _swar40(W,nd):
 a,b,c,d,e,f,g,h=IV;kk=K
 for r in range(15):
  S1=(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))&M
  S0=(((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))&M
  t1=(h+S1+(g^(e&(f^g)))+kk[r]+W[r])&M;t2=(S0+((a&b)|(c&(a^b))))&M
  a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
 p,lm,jv,(r2,r3,r6,r7,r10,r11,r13,r17,r18,r19,r22,r25),(l2,l6,l7,l11,l13,l17,l18,l19,l22,l25)=_MK[nd]
 V=[W[i]*p for i in range(15)]+[jv]+[0]*24
 for t in range(16,40):
  x=V[t-2];y=V[t-15]
  sx=(((x>>17)&r17)|((x<<15)&l17))^(((x>>19)&r19)|((x<<13)&l19))^((x>>10)&r10)
  sy=(((y>>7)&r7)|((y<<25)&l7))^(((y>>18)&r18)|((y<<14)&l18))^((y>>3)&r3)
  V[t]=(((sx+V[t-7])&lm)+((sy+V[t-16])&lm))&lm
 A,B,C,D,E,F,G,H=a*p,b*p,c*p,d*p,e*p,f*p,g*p,h*p
 for r in range(15,40):
  S1=(((E>>6)&r6)|((E<<26)&l6))^(((E>>11)&r11)|((E<<21)&l11))^(((E>>25)&r25)|((E<<7)&l25))
  S0=(((A>>2)&r2)|((A<<30)&l2))^(((A>>13)&r13)|((A<<19)&l13))^(((A>>22)&r22)|((A<<10)&l22))
  t1=((((((H+S1)&lm)+(G^(E&(F^G))))&lm)+((kk[r]*p+V[r])&lm))&lm)
  t2=(S0+((A&B)|(C&(A^B))))&lm
  A,B,C,D,E,F,G,H=(t1+t2)&lm,A,B,C,(D+t1)&lm,E,F,G
 return V[25],A
def _kat():
 W=[(0x9e3779b9^(i*0x13579bdf))&M for i in range(15)]
 for nd in(48,128):
  wv,av=_swar40(W,nd)
  if((wv>>33)&M,(av>>33)&M)!=(0x225537e4,0x04f98beb):raise SystemExit('swar_kat')
  for j in(0,nd-1):
   if((wv>>(33*j))&M,(av>>(33*j))&M)!=_ref40(W,j):raise SystemExit('swar_kat')
def rt(sb,ti):
 st=int.from_bytes(sb[:8],'big');did=(sb[0]^ti)&3;w16=W16T[did];d11=D11T[did];tgt25=(-d11-T12T[did])&M
 apm_bad=0
 for m in range(64):
  w15=W15L
  for b in range(6):
   if(m>>b)&1:w15^=K6[b]
  if((s0((w15+DW15)&M)-s0(w15)+DW14)&M)!=0 or((s1((w15+DW15)&M)-s1(w15)+DW10)&M)!=0:apm_bad+=1
 w16_bad=int(((s0((w16+B31)&M)-s0(w16)+DW15)&M)!=0 or((s1((w16+B31)&M)-s1(w16)+d11)&M)!=0)
 nd=128 if ti==0 else 48;W=[0]*16;iv0=IV[0]
 for i in range(16):st,W[i]=r64(st)
 wv,av=_swar40(W[:15],nd);f25=ma=mb=jn=0
 for j in range(nd):
  sh=33*j;w25=(wv>>sh)&M;aj=(av>>sh)&M
  qa=int((s1((w25+B31)&M)-s1(w25))&M==tgt25)
  qb=int(((iv0+aj)&1)==0);f25+=qa;ma+=qa;mb+=qb;jn+=qa&qb
 pa=ma/nd;pb=mb/nd;jd=abs(jn/nd-pa*pb)
 se=math.sqrt((pa*(1-pa)*pb*(1-pb)+1/nd)/nd);tol=4.5*se;jdn=pb*(1-pb)
 ok=int(apm_bad==0 and w16_bad==0 and jd<=tol and jdn>tol and tol<0.25)
 return{'did':did,'k6_apm_bad':apm_bad,'w16_bad':w16_bad,'n_draws':nd,'f25_hits':f25,'f25_rate':round(pa,4),'joint_diff':round(jd,4),'tol':round(tol,4),'neg_dep_ok':int(jdn>tol),'complete':ok}
def main():
 _kat();trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[{'trial':int(tr.get('trial',tr.get('trial_index',0))),'message_a_hex':None,'message_b_hex':None,'observations':rt(bytes.fromhex(str(tr['seed'])),int(tr.get('trial',tr.get('trial_index',0))))}for tr in trs]
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
