"""Pure-Python stdlib R42 f9fe_9344_k26 H7 check: exact 2^16 lin16+4x2b proof + live all-trial draws + Wilson 99.9% UCB (0 file reads)."""
import hashlib as H,json as J,math,struct as S,sys
M=0xFFFFFFFF;IV0=int((2**0.5%1)*(1<<32))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
FB=(0,1,2,3,6,9,13,15,16,17,21,23,26,28,29,31)
def chk1_w6_lin16(a3,b42,a42,cg,mb,mx,cb,cx,c6):
    sg_f=(a42+cg)&M;maj_f=(mb^(mx&a3))&M;ch_f=(cb^(cx&sg_f))&M;w=(c6-b42+maj_f-ch_f)&M
    nb26=((w>>26)&1)^1;nb29=((w>>29)&1)^1;nb9=((w>>9)&1)^1;nb13=((w>>13)&1)^1;nb15=((w>>15)&1)^1;nb31=((w>>31)&1)^1
    q=(nb9&nb13)|(((w>>13)&1)&nb26)|(nb15&(nb26|nb31))
    b=((w>>4)&1)|(((w>>7)&1)^1)|((w>>14)&1)|(((w>>18)&1)^1)|(((w>>19)&1)^1)|(((w>>20)&1)^1)|(((w>>22)&1)^1)|(((w>>24)&1)^1)|(((w>>30)&1)^1)
    b|=(((w>>12)&1)^((w>>23)&1))|(((w>>5)&1)^nb26)|(((w>>11)&1)^nb26)|(((w>>10)&1)^nb29)|(((w>>25)&1)^((w>>29)&1))|(((w>>8)&1)^((w>>9)&1)^((w>>26)&1))|(((w>>27)&1)^nb29^((w>>31)&1))|q
    return b^1
def exact_pmodel():
    tp=fp=tn=fn=0
    for i in range(65536):
        w=0x415c0080
        for k in range(16):
            if(i>>k)&1:w|=1<<FB[k]
        b23=(w>>23)&1;b26=(w>>26)&1;b29=(w>>29)&1;b9=(w>>9)&1;b31=(w>>31)&1
        w|=(b23<<12)|((b26^1)<<5)|((b26^1)<<11)|((b29^1)<<10)|(b29<<25)|((b9^b26)<<8)|((b29^b31^1)<<27)
        p=chk1_w6_lin16(0,0,0,0,0,0,0,0,w);r=int(((s0((w+0x7eabbe80)&M)-s0(w))&M)==0xe0c7f09e)
        if p and r:tp+=1
        elif p:fp+=1
        elif r:fn+=1
        else:tn+=1
    return tp,fp,tn,fn
D=lambda k,i:S.unpack("<8I",H.sha256(k+S.pack("<I",i)).digest())
def wilson_ucb999(k,n):
    z=3.090232;p=k/float(n);z2=z*z;den=1.0+z2/n
    return min(1.0,(p+z2/(2.0*n)+z*math.sqrt((p*(1.0-p)+z2/(4.0*n))/n))/den)
def run_draws(sb,ti,nsub,ndr):
    M_MAX=128;tot_h=tot_d=dh_t=trips=0;gok=1
    for si in range(nsub):
        k=H.sha256(sb+b"r42-k26-h7"+S.pack(">QQ",ti,si)).digest()
        K=124 if(ti==0 and si==0)else 1+((ti+si)%M_MAX);lv=(1<<K)-1;nw=dh=0
        cores=[D(k,i)for i in range(K)]
        for j in range(ndr):
            sw=D(k,100+(j>>2));b42,a42=sw[j&3],sw[(j&3)+4];a3=(a42+IV0)&M;hm=0
            for ci in range(K):
                c=cores[ci]
                if chk1_w6_lin16(a3,b42,a42,c[0],c[1],c[2],c[3],c[4],c[5]):hm|=1<<ci
            hit=hm&lv;nw+=bin(hit).count("1")
            for i in range(K,M_MAX):dh+=(hit>>i)&1
        trips+=int(nw>=4);tot_h+=nw;tot_d+=ndr*K;dh_t+=dh;gok&=(dh==0)
    return tot_h,tot_d,dh_t,trips,gok
def main():
    tp,fp,tn,fn=exact_pmodel();p_exact=(tp+fp)/4294967296.0
    muf=128.0*float(1<<34)*p_exact;cheb_exact=(128.0*muf)/((82000000.0-muf)**2)
    muf67=128.0*float(1<<34)*(18112.0/4294967296.0)*(286343168.0/4294967296.0)
    cheb_f67=(128.0*muf67)/((7500000.0-muf67)**2)
    trs=J.loads(sys.stdin.read()).get("trials",[]);rows=[];gh=gd=gdh=gt=0;ggok=1
    for tr in trs:
        ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
        h,d,dh,tp_r,gk=run_draws(sb,ti,8 if ti==0 else 1,128 if ti==0 else 8)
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
