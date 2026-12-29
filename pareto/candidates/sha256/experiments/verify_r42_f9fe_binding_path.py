"""Pure-Python stdlib R42 f9fe_9344_k26 p=6 standard-IV Block-0 to Block-1 S_6 back-solve check."""
import hashlib,json,struct,sys
M=0xFFFFFFFF
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int((p**0.5%1)*(1<<32))for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def stp(st,w,k):
    a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MJ(a,b,c))&M
    return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def c42(cv,blk):
    W=list(blk)
    for t in range(16,42):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
    s=cv
    for r in range(42):s=stp(s,W[r],K[r])
    return tuple((cv[i]+s[i])&M for i in range(8))
def rt(sb,ti):
    ok=0
    for j in range(16):
        d0=hashlib.sha256(sb+struct.pack(">QQ",ti,j*2)).digest()
        d1=hashlib.sha256(sb+struct.pack(">QQ",ti,j*2+1)).digest()
        d2=hashlib.sha256(sb+b"S6"+struct.pack(">QQ",ti,j)).digest()
        cv1=c42(IV,struct.unpack(">16I",d0+d1))
        s6=struct.unpack(">8I",d2)
        a9,a8,a7,a6,e9,e8=s6[:6]
        a5=(e9-a9+S0(a8)+MJ(a8,a7,a6))&M;a4=(e8-a8+S0(a7)+MJ(a7,a6,a5))&M
        s=cv1;ws=[]
        for r,tgt in enumerate((a4,a5,a6,a7,a8,a9)):
            a,b,c,d,e,f,g,h=s;wr=(tgt-(S0(a)+MJ(a,b,c))-h-S1(e)-CH(e,f,g)-K[r])&M
            ws.append(wr);s=stp(s,wr,K[r])
        ok+=int(s[:6]==s6[:6])
    return{"messages":16,"back_solve_s6_ok":ok,"complete":1}
def main():
    trs=json.loads(sys.stdin.read()).get("trials",[])
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in trs]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
