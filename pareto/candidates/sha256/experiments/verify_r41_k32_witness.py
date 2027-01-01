import json,struct,sys
M=4294967295;Z=2147483648;TARGET_ROUNDS=41;_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199);IV=tuple((int(p**0.5%1.0*(1<<32)) for p in _P[:8]));K=tuple((int(p**(1.0/3.0)%1.0*(1<<32)) for p in _P[:42]));PAD3=(Z,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1024);R31_M0='76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769';R31_M1='76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769';R31_DIG='d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3'
def I(x,n):return (x>>n|x<<32-n)&M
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
def v(sb,U):
 ad=(sb+struct.pack('>Q',U)+b'\x9e7y\xb9')*4;H=list(struct.unpack('>8I',ad[:32]));J=[]
 for k in range(32):H[k&7]=H[k&7]+2654435769+k&M;H[k&7]=I(H[k&7]^H[k+3&7]+U&M,7);J.append(H[k&7])
 return J
def rt(sb,U):
 B,_,_=verify_round_pair(31,R31_M0,R31_M1,R31_DIG);ws=v(sb,U);b0=tuple(ws[:16]);Q=list(ws[16:]);L=l(IV,b0,TARGET_ROUNDS);V=L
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
 X={'r31_cal_wit_ok':B,'target_rounds':TARGET_ROUNDS,'hoist_eq_ok':u,'neg_ctrl_ok':D,'pair4_found':int(o is not None),'pair4_tries':O,'digest_lo16':E[7]&65535,'complete':int(B and u and D and (o is not None))};return (F,o,X)
def main():
 ae=json.loads(sys.stdin.read());J=[]
 for tr in ae.get('trials',[]):U=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']));aa,ab,X=rt(sb,U);J.append({'trial':U,'message_a_hex':aa,'message_b_hex':ab,'observations':X})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':J},separators=(',',':'))+'\n')
if __name__=='__main__':main()
