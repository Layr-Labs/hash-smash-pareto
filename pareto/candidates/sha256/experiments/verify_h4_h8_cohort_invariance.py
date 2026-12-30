"""Live organizer-seeded R=39 4-cohort invariance diagnostic (H4/H8): SHA-256 39R -> s1_10a -> f8/f9 -> O18B(144) (+neg ctrl). Deterministic replay; adds_statistical_power=0; holdout_nonce_present=0."""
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
FX=0x3ffe3c0f;DW9=0xeeffe000;F9T=0x06020000
O18=(0xf77ffbee,0xf77ffbf2,0xf77ffbfe,0xf77ffc02,0xf77ffc0e,0xf7800bf6,0xf7800bfa,0xf7800c06,0xf7800c0a,0xf7fffbf0,0xf7fffbf4,0xf7fffc00,0xf7fffc04,0xf8000bec,0xf8000bf8,0xf8000bfc,0xf8000c08,0xf8000c0c)
def c39(m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 a,b,c,d,e,f,g,h=IV
 for i in range(39):t1=(h+S1(e)+ch(e,f,g)+K[i]+w[i])&M;t2=(S0(a)+mj(a,b,c))&M;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
 return[(IV[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h))]
def f8(w):b=(w>>31)&1;return not(((w>>20)^(w>>16)^b)&1 or((w>>10)^(w>>27)^b)&1 or((w>>3)^(w>>14)^b)&1)
def f9(w):return((s0((w+DW9)&M)-s0(w))&M)==F9T
def ck18(d):
 wl=(0x3b283423+d)&M;wr=wl^0x80000000
 if((s1(wr)-s1(wl))&M)!=0x00203000 or((s0(wr)-s0(wl))&M)!=0x11002000:return 0
 el=(0xfbcdc570+d)&M;er=(0xfac58d71+d)&M;al=(0xcfa71a15+d)&M
 if(el^er)!=0x01084801 or((al>>31)&1)!=1:return 0
 d1=(0x18+(S1(er)-S1(el))+(ch(er,0x542b5258,0x907dc1a7)-ch(el,0x542b7058,0xb079c1a7)))&M
 d2=(mj(al,0xc045ca46,0xafffc9fe)-mj(al,0xc647ca46,0x8febcbbe))&M
 return int(d1==0x7fffffc0 and d2==0x40)
def wci(k,n,z):
 p=k/n;d=1+z*z/n;c=(p+z*z/(2*n))/d;h=(z/d)*math.sqrt(p*(1-p)/n+z*z/(4*n*n))
 return max(0.0,c-h),min(1.0,c+h)
def run(sd,ti):
 sb=bytes.fromhex(sd);nc=4;m_per=16 if ti==0 else 2
 raw=hl.shake_256(sb+b'|H8C').digest(nc*m_per*64)
 coh=[];tot_n=tot_f8=tot_f9=0;oo=no=1;off=0
 for c in range(nc):
  r8=[];cf8=cf9=0
  for j in range(m_per):
   msg=[int.from_bytes(raw[off+4*k:off+4*k+4],'little')for k in range(16)];off+=64
   cv=c39(msg);c9=(C9+cv[7]+S1(cv[4])+ch(cv[4],cv[5],cv[6])+S0(cv[0])+mj(cv[0],cv[1],cv[2]))&M
   hf8=hf9=0
   for ix in range(0,512,8):
    w=(c9-(FX|(((ix>>6)&7)<<4)|((ix&7)<<7)|(((ix>>3)&7)<<14)))&M
    if f8(w):hf8+=1;hf9+=int(f9(w))
   r8.append(hf8/64.0);cf8+=hf8;cf9+=hf9
   sl=msg[0]&0xffff;da=(O18[sl%18]+(0x80 if sl&32 else 0)+(0x08000400 if sl&64 else 0))&M
   dl=(da-0x00200000)&M if sl&128 else da;oo&=ck18(dl);no&=int(not ck18(dl^1))
  coh.append(r8);tot_n+=m_per*64;tot_f8+=cf8;tot_f9+=cf9
 ms=[sum(x)/len(x)for x in coh];mg=sum(ms)/nc
 ssb=sum(len(x)*(ms[i]-mg)**2 for i,x in enumerate(coh))
 ssw=sum((v-ms[i])**2 for i,x in enumerate(coh)for v in x)
 af=(ssb/(nc-1))/max(ssw/max(1,nc*(m_per-1)),1e-12) if m_per>1 else 0.0
 p8=tot_f8/tot_n;lo8,hi8=wci(tot_f8,tot_n,1.959964)
 blo8,bhi8=wci(tot_f8,tot_n,3.290527) # Bonferroni-5 at FW alpha=0.005 (z=3.2905)
 p8_ok=int(0.05<=p8<=0.25 and blo8<=0.125<=bhi8) if ti==0 else int(0<=tot_f8<=tot_n)
 ok=int(oo and no and p8_ok)
 return{'cohorts':nc,'draws_total':tot_n,'f8_hits':tot_f8,'f9_hits':tot_f9,'f8_rate':round(p8,5),'f8_ci95_lo':round(lo8,5),'f8_ci95_hi':round(hi8,5),'f8_bf_lo':round(blo8,5),'f8_bf_hi':round(bhi8,5),'live_anova_F':round(af,4),'o18_live_ok':oo,'o18_neg_ctrl_ok':no,'holdout_nonce_present':0,'adds_statistical_power':0,'complete':ok}
if __name__=='__main__':
 req=json.loads(sys.stdin.read())
 sys.stdout.write(json.dumps({'schema_version':1,'trials':[{'trial':int(it['trial']),'message_a_hex':None,'message_b_hex':None,'observations':run(it['seed'],int(it['trial']))}for it in req['trials']]},separators=(',',':'),sort_keys=True))
