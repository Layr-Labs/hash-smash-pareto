"""Pure-Python stdlib R42 f9fe_9344_k2b4_dw6_m192 H6 288-core DEN=2^37 panel replay + 4-branch B0..B3 Arm A/R check."""
import base64,hashlib,json,math,struct,sys,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000
RCA=0xEC5CD88C;RCE=0xD335BA54;RW18=0xD2221AE6;RW17=0xC8AC92C7;DW17=0x11002000;DW16=0xF9FE0000;DW15=0x80CC4280
D14A=(0x1F380F62,0xE137EF62);D6A=(0x7EABBE80,0x8153C180);T7A=(0x0087FF00,0xFDDFFC00);W15A=(0x404440B0,0xC04C40A0)
DW7A=((0x04000000,0xFC000000),(0x10000000,0xF0000000));W7A=((0x0A3E94DA,0x0DEEFE99),(0x4CC645A3,0x77BFB698))
CXA=RAPM=0xA2140240;MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200
ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x50A81084;C2M=0x50A11494;C2V=0x40A01084;C4V=0x40000200
DEN=float(1<<37);SG_REF=190464.0
R42_G_MACRO=53264028698058177510440960;LAM_LCB=186.0;M_MAX=192
BR4=((18112.0,286343168.0),(16960.0,286392320.0),(16960.0,286343168.0),(18112.0,286392320.0))
EXP_PANEL_SHA="40e8c55bce26fe8b8aa676d23314e3d32ea17776cc9092cad4aba02727e2d86d"
PANEL_B64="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"
FACS=[float(R42_G_MACRO)*float(262144*65536)*(f6*f7*SG_REF*0.125)/(2.0**160)for f6,f7 in BR4]
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
K42=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
COH=(0x202612284206C001,0x202612284206C102,0x202612284206C203)
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
_d0=lambda w,d:(_s0((w+d)&M32)-_s0(w))&M32
_d1=lambda w,d:(_s1((w+d)&M32)-_s1(w))&M32
def stp(a,b,c,d,e,f,g,h,w,k):
    t1=(h+_S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32
    return((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def r64(st):
    st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64
    return st,z^(z>>31)
def _core(u):
    A17=(u[0]&(~(CXA|C0M)&M32))|(RAPM|C0V);db=u[1]&(~MA19&M32);AL16=db|A1_19;AR16=db|A2_19
    gb=u[2]&(~(ME20|C2M)&M32);EL17=gb|(E1_20|C2V);ER17=gb|(E2_20|C2V);hb=u[3]&(~ME19&M32);EL16=hb|ME19;ER16=hb
    ER15=u[4]|C4V;EL15=(ER15+DE18)&M32;AL15=u[5];AR15=AL15^B31
    A18=(RCA+RW18)&M32;E18=(RCE+RW18)&M32
    return(A18,A17,AL16,AL15,E18,EL17,EL16,EL15),(A18,A17,AR16,AR15,E18,ER17,ER16,ER15)
def _br4_inv():
    ok=int(_d1(W15A[0],DW15)==_d1(W15A[1],DW15))
    for br in range(4):
        f4,d6=br>>1,br&1
        ok&=int(((_d0(W15A[f4],DW15)+D14A[f4])&M32)==0 and _d0(W7A[d6][0],DW7A[d6][0])==T7A[d6] and _d0(W7A[d6][1],DW7A[d6][1])==T7A[d6])
    return ok
def _eval_out(sb,ti,sl,br,L18,R18,nd):
    st=int.from_bytes(hashlib.sha256(sb+b"H6-f9fe-out"+struct.pack(">QII",ti,sl,br)).digest()[:8],"big")
    g8=t8=fl=0
    for _ in range(nd):
        W=[0]*42
        for k in range(16):st,z=r64(st);W[k]=z&M32
        W[15]=W15A[br>>1]^(W[15]&0x0000FFFF)
        for t in range(16,42):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32
        L=stp(*L18,W[19],K42[19]);R=stp(*R18,W[19],K42[19])
        if((L[0]-R[0])&M32)!=B31 or L[4]!=R[4]:fl+=1
        for r in range(20,27):L=stp(*L,W[r],K42[r]);R=stp(*R,W[r],K42[r])
        if(((L[0]^R[0])|(L[4]^R[4]))&0xFF)==0:t8+=1
        L=stp(*L,W[27],K42[27]);R=stp(*R,(W[27]+B31)&M32,K42[27])
        for r in range(28,42):L=stp(*L,W[r],K42[r]);R=stp(*R,W[r],K42[r])
        if((L[0]^R[0])&0xFF)==0:g8+=1
    return g8,t8,fl
def _arch_core(ci):
    st=COH[ci//96]^(((ci+1)*0x9E3779B97F4A7C15)&M64);u=[]
    for _ in range(6):st,z=r64(st);u.append(z&M32)
    return _core(u)
def eval_panel():
    raw=zlib.decompress(base64.b64decode(PANEL_B64))
    prows=[struct.unpack_from("<IHHHH",raw,12*i)for i in range(288)]
    g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr42=tf27=0;rs=[]
    for ci,(sg64,pr,pf27,fr,ff27)in enumerate(prows):
        coh=ci//96;Rc=sg64/SG_REF;pfl=fr/DEN;pr_=Rc*pfl
        _t=math.exp(-LAM_LCB);_rem=1.0-_t;gi=0.0
        for _k in range(1,M_MAX):
            _t*=LAM_LCB/_k
            if _t>1e-15:gi+=_t*(0.25*sum(1.0-math.exp(-_k*fc*pr_)for fc in FACS))
            _rem-=_t
        gi+=max(0.0,_rem)*(0.25*sum(1.0-math.exp(-float(M_MAX)*fc*pr_)for fc in FACS))
        tr42+=fr;tf27+=ff27;rs.append(Rc);g1s.append(gi);cb[coh].append(-math.log2(pr_));cg[coh].append(gi)
    pdok=int(hashlib.sha256(raw).hexdigest()==EXP_PANEL_SHA)
    d1=1.0-0.01**(1.0/288.0);d2=1.0-(0.01/3.0)**(1.0/96.0);d3=1.0-0.01**(1.0/96.0);l200=math.log(200.0)
    pos=(1.0-d1)*min(g1s)-8e-5;cmins=[min(c)for c in cg];pstrat=(1.0-d2)*(sum(cmins)/3.0)-8e-5
    cmin=min((1.0-d3)*cm-8e-5 for cm in cmins)
    gm=sum(g1s)/288.0;gv=sum((x-gm)**2 for x in g1s)/287.0
    peb=max(0.0,gm-math.sqrt(2.0*gv*l200/288.0)-7.0*l200/(3.0*287.0))-8e-5
    ms=[sum(c)/96.0 for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95.0 for i in range(3)];mg=sum(ms)/3.0
    af=(sum(96.0*(m-mg)**2 for m in ms)/2.0)/(sum(95.0*v for v in vs)/285.0)
    t90=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96.0)for i in range(3)for j in range(i+1,3))
    return(288 if pdok else 0),pdok,round(pos,6),round(pstrat,6),round(peb,6),round(cmin,6),round(af,6),round(t90,6),round(tf27/float(tr42),6),round(sum(rs)/288.0,6)
def main():
    pl=json.loads(sys.stdin.read());pok,pdok,pos,pstrat,peb,cmin,af,t90,f27r,rmean=eval_panel();biv=_br4_inv();out=[]
    for tr in pl.get("trials",[]):
        ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
        ag8=at8=rg8=rt8=fl=0;sl_list=(0,1,2,3)if ti==0 else(0,1);bm=0
        for sl in sl_list:
            br=(ti+sl)&3;bm|=1<<br
            aid=int.from_bytes(hashlib.sha256(sb+b"H6-arch"+struct.pack(">QI",ti,sl)).digest()[:8],"big")%288
            aL,aR=_arch_core(aid);g8,t8,f0=_eval_out(sb,ti,sl,br,aL,aR,8);ag8+=g8;at8+=t8;fl+=f0
            st=int.from_bytes(hashlib.sha256(sb+b"H6-rt"+struct.pack(">QI",ti,sl)).digest()[:8],"big");u=[]
            for _ in range(6):st,z=r64(st);u.append(z&M32)
            rL,rR=_core(u);g8,t8,f1=_eval_out(sb,ti,sl+10,br,rL,rR,8);rg8+=g8;rt8+=t8;fl+=f1
        obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":pstrat,"p_eb99_bg1":peb,"coh_min_p_os99":cmin,"anova_F":af,"tost90_b":t90,"f27_given_42r":f27r,"R_mean":rmean,"br4_inv_ok":biv,"br4_arm_ok":int(bm==15 and fl==0),"a_g8":ag8,"r_g8":rg8,"fail_cnt":fl,"complete":1} if ti==0 else {"br_mask":bm,"a_g8":ag8,"a_tail8":at8,"r_g8":rg8,"r_tail8":rt8,"fail_cnt":fl,"complete":1}
        out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
    sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
