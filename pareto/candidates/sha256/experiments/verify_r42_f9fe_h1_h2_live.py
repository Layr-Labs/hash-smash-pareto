"""Pure-Python stdlib R42 f9fe_9344_k26 live organizer-seeded 42R hoisted Block-0 sweep diagnostic (H1/H2)."""
import hashlib,json,struct,sys
M=0xFFFFFFFF
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int((p**0.5%1)*(1<<32))for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
def stp(st,w,k):
    a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+k+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
    return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def c42(blk):
    W=list(blk)
    for t in range(16,42):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
    s=IV
    for r in range(42):s=stp(s,W[r],K[r])
    return tuple((IV[i]+s[i])&M for i in range(8))
def rt(sb,ti):
    d0=hashlib.sha256(sb+b"H1H2-0"+struct.pack(">Q",ti)).digest()
    d1=hashlib.sha256(sb+b"H1H2-1"+struct.pack(">Q",ti)).digest()
    b0=list(struct.unpack(">16I",d0+d1));w15h=b0[15]&0xFFFF0000
    s15=IV
    for r in range(15):s15=stp(s15,b0[r],K[r])
    nd=64 if ti==0 else 16;err=m0=m1=jn=0
    for j in range(nd):
        b0[15]=w15h|j;cv=c42(b0)
        W=list(b0)
        for t in range(16,42):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
        sh=s15
        for r in range(15,42):sh=stp(sh,W[r],K[r])
        if tuple((IV[k]+sh[k])&M for k in range(8))!=cv:err+=1
        f0=int((cv[0]&3)==0);f1=int((cv[4]&3)==0);m0+=f0;m1+=f1;jn+=(f0&f1)
    return{"n_draws":nd,"h1_par_err":err,"marg0_lo2":m0,"marg1_lo2":m1,"joint_lo2":jn,"complete":1}
def main():
    trs=json.loads(sys.stdin.read()).get("trials",[])
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in trs]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
