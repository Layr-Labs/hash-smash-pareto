"""Pure-Python stdlib R42 b31_12_f9fe H7 check: exact 2^16 lin16 proof + live all-trial draws + Wilson 99.9% UCB (0 file reads)."""
import hashlib as H,json as J,math,struct as S,sys
M=0xFFFFFFFF;IV0=int((2**0.5%1)*(1<<32))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
FB=(0,1,2,3,4,5,6,8,11,12,13,16,19,23,27,31)
def chk1_w6_lin16(a3,b42,a42,cg,mb,mx,cb,cx,c6,tw1=1):
    sg_f=(a42+cg)&M;maj_f=(mb^(mx&a3))&M;ch_f=(cb^(cx&sg_f))&M;w=(c6-b42+maj_f-ch_f)&M
    b=(w>>22)|(w>>20)|(w>>14)|(w>>10)|(w>>9)|(w>>7)|((~w)>>25)|((~w)>>24)|((w>>21)^tw1)|((~w)>>18)
    b|=((w>>0)^(w>>28)^1)|((w>>5)^(w>>30))|((w>>8)^(w>>29)^1)|((w>>15)^(w>>30)^1)|((w>>17)^(w>>28)^tw1)|((w>>26)^(w>>30)^1)|(((~w)>>11)&((~w)>>12))
    return(b&1)^1
def exact_pmodel():
    res=[]
    for tw1,base,dw6 in((1,0x03240000,0x7d2c3e80),(0,0x03040000,0x7d6c3e80)):
        tp=fp=tn=fn=0
        for i in range(65536):
            w=base
            for k in range(16):
                if(i>>k)&1:w|=1<<FB[k]
            b28=(w&1)^1;b30=(w>>5)&1;b29=((w>>8)&1)^1
            w|=(b28<<28)|(b30<<30)|(b29<<29)|((b30^1)<<15)|(((b28^tw1))<<17)|((b30^1)<<26)
            p=chk1_w6_lin16(0,0,0,0,0,0,0,0,w,tw1);r=int(((s0((w+dw6)&M)-s0(w))&M)==0x01b7be70)
            if p and r:tp+=1
            elif p:fp+=1
            elif r:fn+=1
            else:tn+=1
        res.append((tp,fp,tn,fn))
    assert res[0]==res[1]==(34816,14336,16384,0),res
    return res[0]
D=lambda k,i:S.unpack("<8I",H.sha256(k+S.pack("<I",i)).digest())
def wilson_ucb999(k,n):
    z=3.090232;p=k/float(n);z2=z*z;den=1.0+z2/n
    return min(1.0,(p+z2/(2.0*n)+z*math.sqrt((p*(1.0-p)+z2/(4.0*n))/n))/den)
def run_draws(sb,ti,nsub,ndr):
    M_MAX=24;tot_h=tot_d=dh_t=trips=0;gok=1
    for si in range(nsub):
        k=H.sha256(sb+b"r42-f9fe-h7"+S.pack(">QQ",ti,si)).digest()
        K=19 if(ti==0 and si==0)else 1+((ti+si)%M_MAX);lv=(1<<K)-1;nw=dh=0
        cores=[D(k,i)for i in range(K)]
        for j in range(ndr):
            sw=D(k,100+(j>>2));b42,a42=sw[j&3],sw[(j&3)+4];a3=(a42+IV0)&M;hm=0
            for ci in range(K):
                c=cores[ci]
                if chk1_w6_lin16(a3,b42,a42,c[0],c[1],c[2],c[3],c[4],c[5],ci&1):hm|=1<<ci
            hit=hm&lv;nw+=bin(hit).count("1")
            for i in range(K,M_MAX):dh+=(hit>>i)&1
        trips+=int(nw>=4);tot_h+=nw;tot_d+=ndr*K;dh_t+=dh;gok&=(dh==0)
    return tot_h,tot_d,dh_t,trips,gok
def main():
    tp,fp,tn,fn=exact_pmodel();p_exact=(tp+fp)/4294967296.0
    muf=24.0*float(1<<34)*p_exact;cheb_exact=(24.0*muf)/((24000000.0-muf)**2)
    muf67=24.0*float(1<<34)*(34816.0/4294967296.0)*(286392320.0/4294967296.0)
    cheb_f67=(24.0*muf67)/((1966080.0-muf67)**2)
    trs=J.loads(sys.stdin.read()).get("trials",[]);rows=[];gh=gd=gdh=gt=0;ggok=1
    for tr in trs:
        ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
        h,d,dh,tp_r,gk=run_draws(sb,ti,32 if ti==0 else 1,256 if ti==0 else 32)
        gh+=h;gd+=d;gdh+=dh;gt+=tp_r;ggok&=gk;rows.append((ti,h,d,dh,tp_r,gk))
    p_ucb=wilson_ucb999(gh,max(gd,1));p_hat=gh/float(max(gd,1))
    out=[]
    for ti,h,d,dh,tp_r,gk in rows:
        if ti==0:
            obs={"lin16_tp":tp,"lin16_fp":fp,"lin16_fn":fn,"lin16_p_exact":round(p_exact,10),"pooled_core_draws":gd,"pooled_hits":gh,"pooled_p_hat":round(p_hat,8),"p_ucb999_wilson":round(p_ucb,8),"model_le_ucb999":int(p_exact<=p_ucb),"dummy_slot_hits":gdh,"red_trips":gt,"full_cheb_w7_h1":round(cheb_exact,10),"full_cheb_f67_h1":round(cheb_f67,10),"h7_overflow_ok":int(ggok and fn==0 and p_exact<=p_ucb and cheb_exact<=5e-7 and cheb_f67<=2e-6),"complete":1}
        else:
            obs={"draws":d,"hits":h,"dummy_slot_hits":dh,"red_trips":tp_r,"guard_ok":gk,"complete":1}
        out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
    sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
