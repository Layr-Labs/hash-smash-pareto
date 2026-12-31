import json,struct,sys
M=4294967295;Z=2147483648;TARGET_ROUNDS=41;_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199);IV=tuple((int(p**0.5%1.0*(1<<32)) for p in _P[:8]));K=tuple((int(p**(1.0/3.0)%1.0*(1<<32)) for p in _P[:42]));PAD3=(Z,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1024);R31_M0='76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769';R31_M1='76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769';R31_DIG='d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3';RFC_KEY=bytes(range(32));RFC_NONCE=bytes.fromhex('000000090000004a00000000');RFC_W0=3840405776
def I(x,n):return (x>>n|x<<32-n)&M
def w(x,n):return (x<<n|x>>32-n)&M
def s0(x):return (I(x,7)^I(x,18)^x>>3)&M
def s1(x):return (I(x,17)^I(x,19)^x>>10)&M
def S0(x):return (I(x,2)^I(x,13)^I(x,22))&M
def S1(x):return (I(x,6)^I(x,11)^I(x,25))&M
def T(H,w,r):a,b,c,d,e,f,g,h=H;t1=h+S1(e)+(e&f^ ~e&M&g)+K[r]+w&M;t2=S0(a)+(a&b^a&c^b&c)&M;return (t1+t2&M,a,b,c,d+t1&M,e,f,g)
def l(S,ac,Y):
 W=list(ac)
 for t in range(16,Y):W.append(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16]&M)
 H=S
 for r in range(Y):H=T(H,W[r],r)
 return tuple((S[i]+H[i]&M for i in range(8)))
def digest_r(q,Y):b0=struct.unpack('>16I',q[:64]);Q=struct.unpack('>16I',q[64:]);S=l(IV,b0,Y);S=l(S,Q,Y);S=l(S,PAD3,Y);return struct.pack('>8I',*S).hex()
def verify_round_pair(A,y,z,m=None):
 ma=bytes.fromhex(y);mb=bytes.fromhex(z)
 if len(ma)!=128 or len(mb)!=128 or ma==mb:return (0,'','')
 da=digest_r(ma,A);db=digest_r(mb,A);ok=da==db and (m is None or da==m);return (int(ok),da,db)
def c41(q):
 W=list(q)
 for t in range(16,41):W.append(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16]&M)
 a,b,c,d,e,f,g,h=IV
 for r in range(40):O=h+S1(e)+(e&f^ ~e&M&g)+K[r]+W[r]&M;t2=S0(a)+(a&b^a&c^b&c)&M;a,b,c,d,e,f,g,h=(O+t2&M,a,b,c,d+O&M,e,f,g)
 G=h+S1(e)+(e&f^ ~e&M&g)+W[40]&M;L=S0(a)+(a&b^a&c^b&c)&M;return G+L&M
def Qr(s,a,b,c,d):s[a]=s[a]+s[b]&M;s[d]=w(s[d]^s[a],16);s[c]=s[c]+s[d]&M;s[b]=w(s[b]^s[c],12);s[a]=s[a]+s[b]&M;s[d]=w(s[d]^s[a],8);s[c]=s[c]+s[d]&M;s[b]=w(s[b]^s[c],7)
def chacha20_block(u,v):
 st=[1634760805,857760878,2036477234,1797285236];st+=list(struct.unpack('<8I',u));st+=list(v);x=st[:]
 for _ in range(10):Qr(x,0,4,8,12);Qr(x,1,5,9,13);Qr(x,2,6,10,14);Qr(x,3,7,11,15);Qr(x,0,5,10,15);Qr(x,1,6,11,12);Qr(x,2,7,8,13);Qr(x,3,4,9,14)
 return [x[i]+st[i]&M for i in range(16)]
def j(x):x=(x&1431655765)<<1|x>>1&1431655765;x=(x&858993459)<<2|x>>2&858993459;x=(x&252645135)<<4|x>>4&252645135;x=(x&16711935)<<8|x>>8&16711935;return (x<<16|x>>16)&M
def krey32_step(s):P,Q,R,S,c1,T,c3=(s[1],s[2],s[4],s[5],s[7],s[8],s[9]);af=(Q>>30|P<<2)&M;ag=(Q>>3|P<<29)&M;ah=(Q>>5|P<<27)&M;ai=(Q>>4|P<<28)&M;aj=(Q>>27|P<<5)&M;ak=(S>>27|R<<5)&M;al=(S>>12|R<<20)&M;am=(S>>14|R<<18)&M;an=(S>>13|R<<19)&M;ao=(S>>18|R<<14)&M;ap=(T>>30|c1<<2)&M;U=(c3>>17|T<<15)&M;V=(c3>>19|T<<13)&M;X=(c3>>18|T<<14)&M;aq=(T>>9|c1<<23)&M;H,F=(s[10],s[14]);O=af^ag;t2=ak^al;t3=ap^U^H;z=(O^t2^t3)&M;n1=(O^ah&ai^ao^F)&M;n2=(t2^am&an^aq)&M;n3=(t3^V&X^aj)&M;s[2],s[1],s[0]=(s[1],s[0],n3);s[5],s[4],s[3]=(s[4],s[3],n1);s[9],s[8],s[7],s[6]=(s[8],s[7],s[6],n2);s[10],s[11],s[12],s[13]=(s[11],s[12],s[13],s[10]);s[14],s[15],s[16],s[17]=(s[15],s[16],s[17],s[14]);return z
def krey32_init(H,F):
 ar,at,au=(j(H[0]),j(H[1]),j(H[2]));av,aw,Y,Z=(j(F[0]),j(F[1]),j(F[2]),j(F[3]));s=[ar,at,au&4294967288,av,aw,Y&4294963200,(Y<<20|Z>>12)&M,(Z<<20|1048575)&M,4294967295,4294705152,H[0],H[1],H[2],H[3],F[0],F[1],F[2],F[3]]
 for _ in range(36):krey32_step(s)
 return s
def m(N):ax=(N*(32//max(1,len(N))+1))[:32];return struct.pack('<8I',*chacha20_block(ax,(1114177537,0,0,0))[:8])
def pc(x):return bin(x).count('1')
def chi2(vs,nb,sh):
 h=[0]*nb
 for x in vs:h[x>>sh&nb-1]+=1
 e=len(vs)/nb;return sum((o-e)**2/e for o in h)
def zs(vs):
 n=len(vs);o=sum(pc(x) for x in vs);e=sum(pc(~(vs[i]^vs[i+1])&M) for i in range(n-1))
 return (o-16*n)/(8*n)**.5,(e-16*(n-1))/(8*(n-1))**.5
def rt(sb,U):
 B,_,_=verify_round_pair(31,R31_M0,R31_M1,R31_DIG);y=int(chacha20_block(RFC_KEY,(1,)+struct.unpack('<3I',RFC_NONCE))[0]==RFC_W0);cb=chacha20_block(m(sb),(U&M,1,0,0));ks=krey32_init(cb[0:4],cb[4:8]);ws=[krey32_step(ks) for _ in range(3000)];zo,zl=zs(ws);c0=chi2(ws,256,0);c3=chi2(ws,256,24);cv=[];ok=1;a40=0
 for d in range(64):
  w1,w3,w5,w6=ws[4*d:4*d+4];q=(0-s0(w1)&M,w1,0-s0(w3)&M,w3,0-s0(w5)&M,w5,w6,0,0,0,0,0,0,0,0,cb[0]<<23&M);r=c41(q);cv.append(r)
  if d==0:
   A=list(q);A[6]^=1;ab=s1(q[14])+q[9]+s0(q[1])+q[0]&M;ac=s1(ab)+q[11]+s0(q[3])+q[2]&M;az=s1(ac)+q[13]+s0(q[5])+q[4]&M;ok=int(ab==0 and ac==0 and az==0 and r!=c41(tuple(A)) and all(q[i]==0 for i in range(7,15)));a40=r&65535
 zvo,zvl=zs(cv);cc=chi2(cv,16,0);b0=tuple(ws[100:116]);Q=list(ws[116:132]);L=l(IV,b0,TARGET_ROUNDS);V=L
 for r in range(15):V=T(V,Q[r],r)
 W=list(Q)
 for t in range(16,TARGET_ROUNDS):W.append(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16]&M)
 sh=V
 for r in range(15,TARGET_ROUNDS):sh=T(sh,W[r],r)
 G=tuple((L[i]+sh[i]&M for i in range(8)));s=l(L,tuple(Q),TARGET_ROUNDS);u=int(G==s);C=list(Q);C[15]^=Z;R=l(L,tuple(C),TARGET_ROUNDS);D=int(R!=s);E=l(s,PAD3,TARGET_ROUNDS);N=E[7]&15;F=struct.pack('>16I',*b0).hex()+struct.pack('>16I',*Q).hex();o=None;O=0
 for j in range(1,256):
  O=j;P=list(Q);P[15]=Q[15]+j&M;dc=l(l(L,tuple(P),TARGET_ROUNDS),PAD3,TARGET_ROUNDS)
  if dc[7]&15==N:o=struct.pack('>16I',*b0).hex()+struct.pack('>16I',*P).hex();break
 if o is None:F=None
 X={'r31_cal_wit_ok':B,'hoist_eq_ok':u,'neg_ctrl_ok':D,'rfc8439_ok':y,'v4_w6_ok':ok,'z_ones':round(zo,3),'z_lag1':round(zl,3),'chi2_lo8':round(c0,2),'chi2_hi8':round(c3,2),'z_ones_cv1':round(zvo,3),'z_lag1_cv1':round(zvl,3),'chi2_cv1_lo4':round(cc,2),'pair4_tries':O,'digest_lo16':E[7]&65535,'a40_lo16':a40,'complete':int(B and u and D and y and ok and o is not None)};return (F,o,X)
def main():
 ae=json.loads(sys.stdin.read());J=[]
 for tr in ae.get('trials',[]):U=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']));aa,ab,X=rt(sb,U);J.append({'trial':U,'message_a_hex':aa,'message_b_hex':ab,'observations':X})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':J},separators=(',',':'))+'\n')
if __name__=='__main__':main()
