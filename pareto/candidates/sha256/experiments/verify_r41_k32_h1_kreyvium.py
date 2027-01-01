# chacha20 krey32
import json,struct,sys
M=4294967295;RFC_KEY=bytes(range(32));RFC_NONCE=bytes.fromhex('000000090000004a00000000');RFC_W0=3840405776;_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179);IV=tuple((int(p**0.5%1.0*(1<<32)) for p in _P[:8]));K=tuple((int(p**(1.0/3.0)%1.0*(1<<32)) for p in _P))
def E(x,n):return (x>>n|x<<32-n)&M
def w(x,n):return (x<<n|x>>32-n)&M
def s0(x):return (E(x,7)^E(x,18)^x>>3)&M
def s1(x):return (E(x,17)^E(x,19)^x>>10)&M
def S0(x):return (E(x,2)^E(x,13)^E(x,22))&M
def S1(x):return (E(x,6)^E(x,11)^E(x,25))&M
def c41(q):
 W=list(q)
 for t in range(16,41):W.append(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16]&M)
 a,b,c,d,e,f,g,h=IV
 for r in range(40):O=h+S1(e)+(e&f^ ~e&M&g)+K[r]+W[r]&M;t2=S0(a)+(a&b^a&c^b&c)&M;a,b,c,d,e,f,g,h=(O+t2&M,a,b,c,d+O&M,e,f,g)
 G=h+S1(e)+(e&f^ ~e&M&g)+W[40]&M;L=S0(a)+(a&b^a&c^b&c)&M;return G+L&M
def I(s,a,b,c,d):s[a]=s[a]+s[b]&M;s[d]=w(s[d]^s[a],16);s[c]=s[c]+s[d]&M;s[b]=w(s[b]^s[c],12);s[a]=s[a]+s[b]&M;s[d]=w(s[d]^s[a],8);s[c]=s[c]+s[d]&M;s[b]=w(s[b]^s[c],7)
def chacha20_block(u,v):
 st=[1634760805,857760878,2036477234,1797285236];st+=list(struct.unpack('<8I',u));st+=list(v);x=st[:]
 for _ in range(10):I(x,0,4,8,12);I(x,1,5,9,13);I(x,2,6,10,14);I(x,3,7,11,15);I(x,0,5,10,15);I(x,1,6,11,12);I(x,2,7,8,13);I(x,3,4,9,14)
 return [x[i]+st[i]&M for i in range(16)]
def j(x):x=(x&1431655765)<<1|x>>1&1431655765;x=(x&858993459)<<2|x>>2&858993459;x=(x&252645135)<<4|x>>4&252645135;x=(x&16711935)<<8|x>>8&16711935;return (x<<16|x>>16)&M
def krey32_step(s):P,Q,R,S,c1,T,c3=(s[1],s[2],s[4],s[5],s[7],s[8],s[9]);af=(Q>>30|P<<2)&M;ag=(Q>>3|P<<29)&M;ah=(Q>>5|P<<27)&M;ai=(Q>>4|P<<28)&M;aj=(Q>>27|P<<5)&M;ak=(S>>27|R<<5)&M;al=(S>>12|R<<20)&M;am=(S>>14|R<<18)&M;an=(S>>13|R<<19)&M;ao=(S>>18|R<<14)&M;ap=(T>>30|c1<<2)&M;U=(c3>>17|T<<15)&M;V=(c3>>19|T<<13)&M;X=(c3>>18|T<<14)&M;aq=(T>>9|c1<<23)&M;H,F=(s[10],s[14]);O=af^ag;t2=ak^al;t3=ap^U^H;z=(O^t2^t3)&M;n1=(O^ah&ai^ao^F)&M;n2=(t2^am&an^aq)&M;n3=(t3^V&X^aj)&M;s[2],s[1],s[0]=(s[1],s[0],n3);s[5],s[4],s[3]=(s[4],s[3],n1);s[9],s[8],s[7],s[6]=(s[8],s[7],s[6],n2);s[10],s[11],s[12],s[13]=(s[11],s[12],s[13],s[10]);s[14],s[15],s[16],s[17]=(s[15],s[16],s[17],s[14]);return z
def krey32_init(H,F):
 ar,at,au=(j(H[0]),j(H[1]),j(H[2]));av,aw,Y,Z=(j(F[0]),j(F[1]),j(F[2]),j(F[3]));s=[ar,at,au&4294967288,av,aw,Y&4294963200,(Y<<20|Z>>12)&M,(Z<<20|1048575)&M,4294967295,4294705152,H[0],H[1],H[2],H[3],F[0],F[1],F[2],F[3]]
 for _ in range(36):krey32_step(s)
 return s
def m(N):ax=(N*(32//max(1,len(N))+1))[:32];return struct.pack('<8I',*chacha20_block(ax,(1114177537,0,0,0))[:8])
def rt(N,ti):
 B=(1,)+struct.unpack('<3I',RFC_NONCE);y=int(chacha20_block(RFC_KEY,B)[0]==RFC_W0);ay=m(N);cb=chacha20_block(ay,(ti&M,1,0,0));ks=krey32_init(cb[0:4],cb[4:8]);o=16 if ti==0 else 4;J=m0=m1=jn=0;ws=[]
 for _ in range(o):z=krey32_step(ks);ws.append(z);J+=bin(z).count('1');f0=int(z&3==0);f1=int(z>>2&3==0);m0+=f0;m1+=f1;jn+=f0&f1
 w1,w3,w5,w6=(ws[0],ws[1],ws[2],ws[3]);q=(0-s0(w1)&M,w1,0-s0(w3)&M,w3,0-s0(w5)&M,w5,w6,0,0,0,0,0,0,0,0,cb[0]<<23&M);aa=c41(q);A=list(q);A[6]^=1;C=c41(tuple(A));ab=s1(q[14])+q[9]+s0(q[1])+q[0]&M;ac=s1(ab)+q[11]+s0(q[3])+q[2]&M;az=s1(ac)+q[13]+s0(q[5])+q[4]&M;D=int(ab==0 and ac==0 and (az==0) and (aa!=C) and all((q[i]==0 for i in range(7,15))));aA=23;l=32*3+32+(32-aA);return{'rfc8439_ok':y,'v4_w6_ok':D,'free_bits_p2':l,'n_krey_words':o,'ones_cnt':J,'marg0_lo2':m0,'marg1_lo2':m1,'joint_lo2':jn,'a40_lo16':aa&65535,'complete':int(y and D)}
def main():
 aB=json.loads(sys.stdin.read());ad=[]
 for tr in aB.get('trials',[]):ti=int(tr.get('trial',tr.get('trial_index',0)));N=bytes.fromhex(str(tr['seed']));ad.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(N,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':ad},separators=(',',':'))+'\n')
if __name__=='__main__':main()
