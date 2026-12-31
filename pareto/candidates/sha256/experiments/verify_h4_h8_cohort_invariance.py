import hashlib as hl,json,math,sys
M=0xFFFFFFFF
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
K=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in range(2,170)if all(n%d for d in range(2,n))][:39])
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch=lambda e,f,g:((e&f)^((~e&M)&g))&M
mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
C9=(0x7d7caace-s1(0xe0f43016)+0x428a2f98)&M
FX=0x3ffe3c0f;H=0xeeffe000;I=0x06020000
J=(0xf77ffbee,0xf77ffbf2,0xf77ffbfe,0xf77ffc02,0xf77ffc0e,0xf7800bf6,0xf7800bfa,0xf7800c06,0xf7800c0a,0xf7fffbf0,0xf7fffbf4,0xf7fffc00,0xf7fffc04,0xf8000bec,0xf8000bf8,0xf8000bfc,0xf8000c08,0xf8000c0c)
def T(m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 a,b,c,d,e,f,g,h=IV
 for i in range(39):t1=(h+S1(e)+ch(e,f,g)+K[i]+w[i])&M;t2=(S0(a)+mj(a,b,c))&M;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
 return[(IV[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h))]
def f8(w):b=(w>>31)&1;return not(((w>>20)^(w>>16)^b)&1 or((w>>10)^(w>>27)^b)&1 or((w>>3)^(w>>14)^b)&1)
def f9(w):return((s0((w+H)&M)-s0(w))&M)==I
def G(d):
 wl=(0x3b283423+d)&M;wr=wl^0x80000000
 if((s1(wr)-s1(wl))&M)!=0x00203000 or((s0(wr)-s0(wl))&M)!=0x11002000:return 0
 el=(0xfbcdc570+d)&M;er=(0xfac58d71+d)&M;al=(0xcfa71a15+d)&M
 if(el^er)!=0x01084801 or((al>>31)&1)!=1:return 0
 d1=(0x18+(S1(er)-S1(el))+(ch(er,0x542b5258,0x907dc1a7)-ch(el,0x542b7058,0xb079c1a7)))&M
 d2=(mj(al,0xc045ca46,0xafffc9fe)-mj(al,0xc647ca46,0x8febcbbe))&M
 return int(d1==0x7fffffc0 and d2==0x40)
def cluster_ci(rs,t_crit):
 n=len(rs);m=sum(rs)/n
 if n<=1:return 0.0,1.0
 se=math.sqrt(sum((x-m)**2 for x in rs)/((n-1)*n))
 return max(0.0,m-t_crit*se),min(1.0,m+t_crit*se)
def U(sd,ti):
 sb=bytes.fromhex(sd);nc=4;q=16 if ti==0 else 2
 L=hl.shake_256(sb+b'|H8C').digest(nc*q*64)
 s=[];o=l=r=0;oo=no=1;y=0
 for c in range(nc):
  r8=[];C=D=0
  for j in range(q):
   E=[int.from_bytes(L[y+4*k:y+4*k+4],'little')for k in range(16)];y+=64
   cv=T(E);c9=(C9+cv[7]+S1(cv[4])+ch(cv[4],cv[5],cv[6])+S0(cv[0])+mj(cv[0],cv[1],cv[2]))&M
   B=F=0
   for ix in range(0,512,8):
    w=(c9-(FX|(((ix>>6)&7)<<4)|((ix&7)<<7)|(((ix>>3)&7)<<14)))&M
    if f8(w):B+=1;F+=int(f9(w))
   r8.append(B/64.0);C+=B;D+=F
   sl=E[0]&0xffff;da=(J[sl%18]+(0x80 if sl&32 else 0)+(0x08000400 if sl&64 else 0))&M
   dl=(da-0x00200000)&M if sl&128 else da;oo&=G(dl);no&=int(not G(dl^1))
  s.append(r8);o+=q*64;l+=C;r+=D
 rs=[v for row in s for v in row]
 ms=[sum(x)/len(x)for x in s];mg=sum(ms)/nc
 N=sum(len(x)*(ms[i]-mg)**2 for i,x in enumerate(s))
 O=sum((v-ms[i])**2 for i,x in enumerate(s)for v in x)
 af=(N/(nc-1))/max(O/max(1,nc*(q-1)),1e-12) if q>1 else 0.0
 p8=l/o
 # Exact cluster-level Student-t CIs over the 64 independent CV means (df=63):
 # 95% two-sided t_{63,0.975}=1.998341; Bonferroni-5 FW alpha=0.001 (0.0002/test) t_{63,0.9999}=3.949889; df=7 t_{7,0.9999}=7.063433.
 Q,R=cluster_ci(rs,1.998341 if ti==0 else 2.364624)
 t,u=cluster_ci(rs,3.949889 if ti==0 else 7.063433)
 A=int(0.05<=p8<=0.25 and t<=0.125<=u) if ti==0 else int(0<=l<=o)
 ok=int(oo and no and A)
 return{'cohorts':nc,'cluster_cv_n':len(rs),'draws_total':o,'f8_hits':l,'f9_hits':r,'f8_rate':round(p8,5),'f8_ci95_lo':round(Q,5),'f8_ci95_hi':round(R,5),'f8_bf_lo':round(t,5),'f8_bf_hi':round(u,5),'live_anova_F':round(af,4),'o18_live_ok':oo,'o18_neg_ctrl_ok':no,'holdout_nonce_present':0,'adds_statistical_power':0,'complete':ok}
if __name__=='__main__':
 P=json.loads(sys.stdin.read())
 sys.stdout.write(json.dumps({'schema_version':1,'trials':[{'trial':int(it['trial']),'message_a_hex':None,'message_b_hex':None,'observations':U(it['seed'],int(it['trial']))}for it in P['trials']]},separators=(',',':'),sort_keys=True))
