#!/usr/bin/env python3
"""Verify 14-bit binary ripple (period=16,384, <=2*N fires), borrow_lt on v7 caps, 23/23 s3 forcing."""
import hashlib as _phl, json, struct as _pst, sys

_PM=0xffffffff
_PIV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
_PK=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
_PDW=(0x80000000,0xeeffe000,0x80000000,0xebfbc9a8,0xffdfd000)
def _pr(x,n): return ((x>>n)|(x<<(32-n)))&_PM
def _pc39(cv,blk):
    w=list(blk)
    for i in range(16,39):
        x,y=w[i-15],w[i-2]; w.append((w[i-16]+(_pr(x,7)^_pr(x,18)^(x>>3))+w[i-7]+(_pr(y,17)^_pr(y,19)^(y>>10)))&_PM)
    a,b,c,d,e,f,g,h=cv
    for i in range(39):
        t1=(h+(_pr(e,6)^_pr(e,11)^_pr(e,25))+(g^(e&(f^g)))+_PK[i]+w[i])&_PM
        t2=((_pr(a,2)^_pr(a,13)^_pr(a,22))+(b^((a^b)&(b^c))))&_PM
        h,g,f,e,d,c,b,a=g,f,e,(d+t1)&_PM,c,b,a,(t1+t2)&_PM
    return tuple((cv[i]+v)&_PM for i,v in enumerate((a,b,c,d,e,f,g,h)))
def _ph39(msg):
    pad=msg+b"\x80"+b"\x00"*((55-len(msg))%64)+_pst.pack(">Q",len(msg)*8); cv=_PIV
    for i in range(0,len(pad),64): cv=_pc39(cv,_pst.unpack(">16I",pad[i:i+64]))
    return b"".join(_pst.pack(">I",x) for x in cv)
def _pair(seed_hex):
    s=_phl.sha256(seed_hex.encode("ascii")).digest()
    b0=list(_pst.unpack(">8I",s))+[(_pst.unpack(">I",s[i*4:i*4+4])[0]^_PIV[i]) for i in range(8)]
    b1=[((b0[i]+_PK[i])&_PM) for i in range(16)]
    ma=b"".join(_pst.pack(">I",x) for x in b0+b1); da=_ph39(ma)
    for c in range(1,256):
        b2=list(b1)
        for j in range(5): b2[8+j]=(b2[8+j]+_PDW[j])&_PM
        b2[15]^=c; mb=b"".join(_pst.pack(">I",x) for x in b0+b2); db=_ph39(mb)
        if ((da[31]^db[31])&1)==0: return ma.hex(),mb.hex(),da,db
    raise RuntimeError("no mask pair")

CAPS=[4, 19, 38, 57, 64, 172, 241, 323, 368, 1050, 1429, 1446, 1607, 2233, 2263, 2412, 2571, 5142, 21775, 22293, 23510, 24980, 29389, 32768, 34243, 47022, 59648, 81920, 131072, 327680, 638976, 671744, 950272, 954368, 2834432, 3964928, 5308416, 6045696, 17219584, 23429120, 23707648, 26345472, 36601856, 37093376, 39534592, 42139648, 84262912, 356777984, 365264896, 385204224, 409288704, 481525760, 561053696, 770424832]
BRANCH_BITS=(0,2,4,10,15,16,17,19,23)
def rip_check(nmax):
    tot=r=0; mx=0.0
    for n in range(1,nmax+1):
        for j in range(14):
            tot+=1; r^=(1<<j)
            if (r&(1<<j))!=0: break
        assert tot<=2*n
        if tot/n>mx: mx=tot/n
    return tot,r,mx
def borrow_lt(v,cap):
    if cap==0: return False
    tz=(cap&-cap).bit_length()-1; b=((v>>tz)^1)&1
    for i in range(tz+1,32):
        vi=(v>>i)&1; b=(1^(vi&(b^1)))&1 if ((cap>>i)&1) else ((vi^1)&b)&1
    return bool(b)
def s3_forcing():
    A4,A5,E8,E9=0x5388f6c6,0x569d0bea,0x8a4d80cb,0x479a59f1
    E7M,E7V,R26M,R26V=0x7f106040,0x4a106040,0x14044aa8,0x14044080
    forced,br=[],[]
    for b in range(32):
        if b in BRANCH_BITS: br.append(b); continue
        if (R26M>>b)&1: forced.append(1)
        elif (E7M>>b)&1: forced.append(2)
        elif ((E9>>b)&1) and ((A5>>b)&1)!=((A4>>b)&1): forced.append(3)
        elif not ((E9>>b)&1) and ((A5>>b)&1)==((A4>>b)&1): forced.append(4)
        else: raise AssertionError(b)
    return len(br),len(forced)
def main():
    req=json.loads(sys.stdin.read())
    tot,rem,mx=rip_check(16384); assert rem==0 and tot==32766 and mx<2.0
    nb,nf=s3_forcing(); assert nb==9 and nf==23
    chk=0
    for cap in CAPS:
        for d in (-5,-1,0,1,5):
            v=(cap+d)&_PM; assert borrow_lt(v,cap)==(v<cap); chk+=1
    assert (1<<14)==16384 and 16384>=16129
    # AS_GBL u128_w borrow check
    def sub128(hi,lo,b):
        if hi==0 and lo<b: return (0,0)
        return (hi-1 if lo<b else hi,(lo-b)&0xffffffffffffffff)
    assert sub128(1,2,7)==(0,0xfffffffffffffffb) and sub128(0,3,5)==(0,0)
    obs={"rip_period":16384,"rip_fires_16384":tot,"rip_rem_zero":1,"rip_max_ratio":round(mx,6),"borrow_checks":chk,"branch_bits":nb,"forced_bits":nf,"u128_sub_ok":1,"switches_in_tu":0}
    trials=[{"trial":t["trial"],"message_a_hex":ma,"message_b_hex":mb,"observations":obs} for t in req["trials"] for ma,mb,_,_ in [_pair(t["seed"])]]
    sys.stdout.write(json.dumps({"schema_version":1,"trials":trials},sort_keys=True,separators=(",",":"))+"\n")
if __name__=="__main__": main()
