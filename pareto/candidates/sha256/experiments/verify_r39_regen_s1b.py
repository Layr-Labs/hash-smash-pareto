import hashlib,json,math,struct,sys
M=0xFFFFFFFF
K=[int(((p**(1/3))%1)*(1<<32))for p in(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251,257,263,269,271,277,281,283,293,307,311)]
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
def rr(x,n):return((x>>n)|(x<<(32-n)))&M
def comp(W16,R):
 W=list(W16)
 for t in range(16,R):W.append(((rr(W[t-2],17)^rr(W[t-2],19)^(W[t-2]>>10))+W[t-7]+(rr(W[t-15],7)^rr(W[t-15],18)^(W[t-15]>>3))+W[t-16])&M)
 a,b,c,d,e,f,g,h=IV
 for t in range(R):
  t1=(h+(rr(e,6)^rr(e,11)^rr(e,25))+((e&f)^(~e&g&M))+K[t]+W[t])&M
  t2=((rr(a,2)^rr(a,13)^rr(a,22))+((a&b)^(a&c)^(b&c)))&M
  h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M
 return[(x+y)&M for x,y in zip(IV,(a,b,c,d,e,f,g,h))]
G16=0x7d7caace;W14C=0xe0f43016;C0=0x428a2f98
c8=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
CH=lambda e,f,g:g^(e&(f^g));MJ=lambda a,b,c:b^((a^b)&(b^c))
CC9=((G16-c8(W14C))+C0)&M
PROOF_RATE=16574.3/98304.0
def slw(cv):
 v0,v1,v2,v3,v4,v5,v6,v7=cv
 sm0=(S0(v0)+MJ(v0,v1,v2))&M;ce0=(v3-sm0)&M
 c9=(CC9+v7+S1(v4)+CH(v4,v5,v6)+sm0)&M
 p10=(c9>>10&1)&(c9>>11&1)&(c9>>12&1);a10e=int(((c9>>10)&15)==15)
 p19=(c9>>19&1)&(c9>>20&1)&(c9>>21&1);lo6=(((c9>>19)&0x7ff)+((ce0>>19)&0x7ff))&63
 c1718=(c9>>18&1)&(c9>>17&1);pg=int(lo6==63)|(c1718&int(lo6==62))
 return int(bool(p10|a10e|(p19&c1718)|pg))
_K=None
def kat():
 global _K
 if _K is None:
  ok=1
  for m in(b"abc",b"",b"x"*55,bytes(range(40))):
   blk=m+b"\x80";blk=blk+b"\x00"*(56-len(blk))+struct.pack(">Q",8*len(m))
   ok&=int(b"".join(struct.pack(">I",x)for x in comp(struct.unpack(">16I",blk),64))==hashlib.sha256(m).digest())
  _K=ok
 return _K

PROOF_PUSH=1572864.3/98304.0;PUSH_SD=3.6
M64=(1<<64)-1
b64=lambda b:M64 if b&1 else 0
n64=lambda x:(~x)&M64
NL=[]
for j in range(6):
    m=0
    for ln in range(64):
        if not((ln>>j)&1):m|=1<<ln
    NL.append(m)
E9,A5,A4,E8,TW=0x479a59f1,0x569d0bea,0x5388f6c6,0x8a4d80cb,0x76fa8983
C_BASE=((((E9-A5-A5)&M)+S0(A4)-S1(E8)-0x12835b01)&M)
CX0=(0x71374491-C_BASE-TW)&M
def C1(a0,e0,s0a0xk0,k0os0a0,s0a1,s0a2,ab3,ab4,k1m,k2m,k3m,k4m,am1h,am2h,s1e0,s1e1,s1e2,s1e3,s1e4):
    s0a3=ab3^b64((a0>>5)&1);s0a4=ab4^b64((a0>>6)&1);s1e0^=b64((e0>>6)&1)
    cm=s1e1^k1m;ls1=s0a1^cm;lc2=k1m^(am1h&cm)
    cm=s1e2^k2m;ls2=s0a2^cm;lc3=k2m^(am2h&cm)
    cm=s1e3^k3m;ls3=s0a3^cm;lc4=k3m^((s0a3^k3m)&cm)
    ls0=s1e0^s0a0xk0;x1v=ls1^k0os0a0;ls4=(s0a4^s1e4)^k4m
    x2v=(ls2^lc2)^ls1;c3v=ls2&lc2;x3v=(ls3^lc3)^c3v;c4v=ls3|lc3;x4v=(ls4^lc4)^c4v
    return n64(ls0)&n64(x1v)&x2v&n64(x3v)&x4v
def common(c9,ce0):
    c9lo7=c9&0x7f;ce0lo7=ce0&0x7f;c9b7=(c9>>7)&1;ce0b7=(ce0>>7)&1
    a0=[0]*8;e0=[0]*8;cin=[0]*8;ce=[0]*8;tmp=[0]*8;S=[[0]*8 for _ in range(5)]
    for K,INV in enumerate((0x71,0x61,0x51,0x41,0x31,0x21,0x11,0x01)):
        af=(c9lo7+INV)&0xff;a0[K]=af&0x7f;c7=af>>7;ef=(a0[K]+ce0lo7)&0xff;e0[K]=ef&0x7f;e7=ef>>7
        a7=NL[0]^b64(c9b7^c7);cin[K]=b64(c9b7&c7)|(b64(c9b7|c7)&NL[0]);S[1][K]=a7^b64(ce0b7^e7);ce[K]=b64(ce0b7&e7)|(b64(ce0b7|e7)&a7)
    c98=(c9>>8)&1;c99=(c9>>9)&1;e08=(ce0>>8)&1;e09=(ce0>>9)&1
    mc98=b64(c98);me08=b64(e08);d989=b64(c98^c99);de89=b64(e08^e09);mc99=b64(c99);me09=b64(e09);am1=NL[1]^mc98;am2=NL[2]^mc99
    for K in range(8):
        cin[K]^=mc98;ce[K]^=me08;tmp[K]=NL[1]^cin[K];cin[K]=(am1&cin[K])^d989;S[2][K]=tmp[K]^ce[K];ce[K]=((tmp[K]^me08)&ce[K])^de89
        tmp[K]=NL[2]^cin[K];cin[K]=(am2&cin[K])^mc99;S[3][K]=tmp[K]^ce[K];ce[K]=((tmp[K]^me09)&ce[K])^me09
    return a0,e0,cin,ce,tmp,S
def dp(cv5,c0x1,c0a1,c4x5,Dc,a0,e0,ab):
    c0x1_5=c0x1&31;c0a1_5=c0a1&31;c4x5_5=c4x5&31;cv5_5=cv5&31;cx0adj=((Dc&0xff)+0x14)&31
    Kb=(cx0adj+(c0a1_5^(a0[7]&c0x1_5))+(cv5_5^(e0[7]&c4x5_5))-a0[7])&0xff
    k=[b64((Kb>>i)&1) for i in range(4)];k4o=(Kb>>4)&1;k4e=k4o^((1^((c0x1_5>>4)&1))^((c4x5_5>>4)&1))
    return k,b64(k4o),b64(k4e)
def s1_fast(cv5,c0x1,c0a1,c4x5,ce0,c9,Dc,S10,hi5):
    a0,e0,cin,ce,tmp,S=common(c9,ce0)
    ms=[b64((S10>>i)&1) for i in range(5)]
    for K in range(8):
        g=cin[K]&ce[K];x=cin[K]^ce[K];q=g|(ms[0]&x);S[4][K]=x^ms[0];S[0][K]=q^ms[1];t=q&ms[1]
        S[1][K]^=(t^ms[2]);t&=ms[2];S[2][K]^=(t^ms[3]);t&=ms[3];ce[K]=ms[4]|t;tmp[K]=t
    bit=lambda w,i:(w>>i)&1
    scin=b64(bit(c9,14));ab0s=b64(bit(c9,13));raw1=NL[3]^scin
    scin=((NL[3]^b64(bit(c9,14)))&scin)^b64(bit(c9,14)^bit(c9,15));raw2=NL[4]^scin
    scin=((NL[4]^b64(bit(c9,15)))&scin)^b64(bit(c9,15)^bit(c9,16));ab3s=NL[5]^scin
    scin=((NL[5]^b64(bit(c9,16)))&scin)^b64(bit(c9,16)^bit(c9,17));ab4s=scin^b64(bit(c9,26))
    me14=b64(bit(ce0,14));de1415=b64(bit(ce0,14)^bit(ce0,15));r1m=raw1^me14
    for K in range(8):
        ce[K]^=me14;t=raw1^ce[K];ce[K]=(r1m&ce[K])^de1415;S[3][K]^=t;S[4][K]^=(raw2^ce[K])
    ab1s=raw1^b64(bit(c9,23));ab2s=raw2^b64(bit(c9,24));ab0s^=b64(bit(c9,22));ab3s^=b64(bit(c9,25))
    mh=[b64((hi5>>i)&1) for i in range(5)]
    k,k4o,k4e=dp(cv5,c0x1,c0a1,c4x5,Dc,a0,e0,None)
    s0a0h=ab0s^b64((a0[7]>>2)&1);s0a1h=ab1s^b64((a0[7]>>3)&1);s0a2o=ab2s^b64((a0[7]>>4)&1);s0a2e=n64(s0a2o)
    s0a0xk0=s0a0h^k[0];k0os0a0=k[0]|s0a0h;am1h=s0a1h^k[1];am2o=s0a2o^k[2];am2e=n64(am2o)
    out=[]
    for K in range(8):
        for i in range(5):S[i][K]^=mh[i]
        if K%2==0:out.append(C1(a0[K],e0[K],s0a0xk0,k0os0a0,s0a1h,s0a2e,ab3s,ab4s,k[1],k[2],k[3],k4e,am1h,am2e,*[S[i][K] for i in range(5)]))
        else:out.append(C1(a0[K],e0[K],s0a0xk0,k0os0a0,s0a1h,s0a2o,ab3s,ab4s,k[1],k[2],k[3],k4o,am1h,am2o,*[S[i][K] for i in range(5)]))
    return out
def s1_slow(cv5,c0x1,c0a1,c4x5,ce0,c9,Dc,p10,a10e,S10,p19,pge62,lo6,hi5):
    a0,e0,cin,ce,tmp,S=common(c9,ce0)
    bit=lambda w,i:(w>>i)&1
    ma10=b64(a10e);ms=[b64((S10>>i)&1) for i in range(5)]
    me10,me11,me12,me13=[b64(bit(ce0,i)) for i in (10,11,12,13)];mc13=b64(bit(c9,13));mp10=b64(p10)
    c14,c15,c16,c17,c18=[bit(c9,i) for i in (14,15,16,17,18)];e14,e15=bit(ce0,14),bit(ce0,15)
    mc14=b64(c14);me14=b64(e14);am3=NL[3]^mc14;d1415=b64(c14^c15);de1415=b64(e14^e15)
    am4=NL[4]^b64(c15);d1516=b64(c15^c16);me15=b64(e15);am5=NL[5]^b64(c16);d1617=b64(c16^c17);me16=b64(bit(ce0,16))
    mc17=b64(c17);d1718=b64(c17^c18);me17=b64(bit(ce0,17));mc18=b64(c18);me18=b64(bit(ce0,18))
    mp19=b64(p19);mpg=b64(pge62);mlo0=b64(lo6&1);mc22,mc23,mc24,mc25,mc26=[b64(bit(c9,i)) for i in (22,23,24,25,26)]
    mh=[b64((hi5>>i)&1) for i in range(5)]
    k,k4o,k4e=dp(cv5,c0x1,c0a1,c4x5,Dc,a0,e0,None)
    a2h=b64((a0[7]>>2)&1);a3h=b64((a0[7]>>3)&1);a4o=b64((a0[7]>>4)&1);a4e=n64(a4o)
    out=[]
    for K in range(8):
        par='e' if K%2==0 else 'o'
        cea=ce[K];s1a=S[1][K];s2a=S[2][K]
        g=cin[K]&ce[K];x=cin[K]^ce[K];q=g|(ms[0]&x);S[4][K]=x^ms[0];S[0][K]=q^ms[1];t=q&ms[1]
        S[1][K]^=(t^ms[2]);t&=ms[2];S[2][K]^=(t^ms[3]);t&=ms[3];ce[K]=ms[4]|t
        ab0=n64(cin[K])
        m=me10;cm=cea^m;s4a=ab0^cm;cea=m^((ab0^m)&cm)
        m=me11;cm=cea^m;s0a=ab0^cm;cea=m^((ab0^m)&cm)
        m=me12;cm=cea^m;t=ab0^cm;cea=m^((ab0^m)&cm);s1a^=t
        m=me13;cm=cea^m;t=ab0^cm;cea=m^((ab0^m)&cm);s2a^=t
        S[0][K]^=ma10&(s0a^S[0][K]);S[1][K]^=ma10&(s1a^S[1][K]);S[2][K]^=ma10&(s2a^S[2][K]);S[4][K]^=ma10&(s4a^S[4][K]);ce[K]^=ma10&(cea^ce[K])
        ab0=(mp10&cin[K])^mc13;cin[K]=mc13&(mp10&cin[K]);cin[K]^=mc14;ce[K]^=me14
        ab1=NL[3]^cin[K];cin[K]=(am3&cin[K])^d1415;t=ab1^ce[K];ce[K]=((ab1^me14)&ce[K])^de1415;S[3][K]^=t
        ab2=NL[4]^cin[K];cin[K]=(am4&cin[K])^d1516;t=ab2^ce[K];ce[K]=((ab2^me15)&ce[K])^me15;S[4][K]^=t
        ab3=NL[5]^cin[K];cin[K]=(am5&cin[K])^d1617;ce[K]=me16^((ab3^me16)&(ce[K]^me16))
        ab4=cin[K];cin[K]=(mc17&cin[K])^d1718;ce[K]=me17^((ab4^me17)&(ce[K]^me17))
        t=cin[K];cin[K]=mc18&n64(cin[K]);ce[K]=me18^((t^me18)&(ce[K]^me18))
        t=mpg&(mlo0^((cin[K]^mlo0)&(ce[K]^mlo0)))
        c22=mp19&cin[K];ab0^=(c22^mc22);c22&=mc22;ab1^=(c22^mc23);c22&=mc23;ab2^=(c22^mc24);c22&=mc24;ab3^=(c22^mc25);c22&=mc25;ab4^=(c22^mc26)
        S[0][K]^=(t^mh[0]);t&=mh[0];S[1][K]^=(t^mh[1]);t&=mh[1];S[2][K]^=(t^mh[2]);t&=mh[2];S[3][K]^=(t^mh[3]);t&=mh[3];S[4][K]^=(t^mh[4])
        sa0=ab0^a2h;sa1=ab1^a3h;sa2=ab2^(a4e if par=='e' else a4o)
        out.append(C1(a0[K],e0[K],sa0^k[0],k[0]|sa0,sa1,sa2,ab3,ab4,k[1],k[2],k[3],(k4e if par=='e' else k4o),sa1^k[1],sa2^k[2],*[S[i][K] for i in range(5)]))
    return out
def stage1(cv):
    cv0,cv1,cv2,cv3,cv4,cv5,cv6,cv7=cv
    sm0=(S0(cv0)+MJ(cv0,cv1,cv2))&M;ce0=(cv3-sm0)&M
    c9=(CC9+cv7+S1(cv4)+CH(cv4,cv5,cv6)+sm0)&M
    Dc=(c9+cv6+CX0)&M
    c01=cv0^cv1;ca1=cv0&cv1;c45=cv4^cv5
    p10=(c9>>10&1)&(c9>>11&1)&(c9>>12&1);a10b=(c9>>10)&15;a10e=int(a10b==15);S10s=(a10b+((ce0>>10)&15))&0xff
    p19=(c9>>19&1)&(c9>>20&1)&(c9>>21&1);Sh=(((c9>>19)&0x7ff)+((ce0>>19)&0x7ff))&0xffff;lo6=Sh&63;hi5=(Sh>>6)&31
    c1718=(c9>>18&1)&(c9>>17&1);pg_old=int(lo6>=62);pg10a=int(lo6==63)|(c1718&int(lo6==62))
    slw=int(bool(p10|a10e|(p19&c1718)|pg10a))
    if slw:o=s1_slow(cv5,c01,ca1,c45,ce0,c9,Dc,p10,a10e,S10s,p19,pg_old,lo6,hi5)
    else:o=s1_fast(cv5,c01,ca1,c45,ce0,c9,Dc,S10s,hi5)
    return slw,o,(c01,ca1,c45,c9,ce0,Dc)

def pushes(o):return sum(bin(x).count("1")for x in o)
def rt(sb,ti):
 heavy=ti==0;ncv=16384 if heavy else 64
 h=hashlib.sha256(sb+b"r39-witness-b0").digest()+hashlib.sha256(sb+b"r39-witness-b1").digest()
 w=list(struct.unpack(">16I",h));base=w[15];sl=ps=0
 for i in range(ncv):
  w[15]=(base+i)&M;s,o,_=stage1(comp(w,39));sl+=s;ps+=pushes(o)
 rate=sl/ncv;sd=math.sqrt(PROOF_RATE*(1-PROOF_RATE)/ncv);z=(rate-PROOF_RATE)/sd
 pm=ps/ncv;zp=(pm-PROOF_PUSH)/(PUSH_SD/math.sqrt(ncv))
 lim=5.0 if heavy else 6.0
 ok=int(kat()and abs(z)<=lim and abs(zp)<=lim)
 return{'kat_ok':kat(),'cvs':ncv,'s1_slow':sl,'s1_pushes':ps,'slow_rate_e5':round(rate*1e5,1),'proof_slow_e5':round(PROOF_RATE*1e5,1),'slow_z':round(z,3),'pushes_per_cv':round(pm,4),'proof_pushes_per_cv':16.0,'push_z':round(zp,3),'complete':ok}
def main():
 rq=json.loads(sys.stdin.read());o=[]
 for t in rq.get('trials',[]):
  ti=int(t.get('trial',t.get('trial_index',0)));o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(bytes.fromhex(str(t['seed'])),ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()