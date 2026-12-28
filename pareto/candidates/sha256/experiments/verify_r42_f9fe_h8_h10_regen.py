"""Pure-Python stdlib R42 b31_12_f9fe H8/H10 live complete-outer 2^45 B21_16 DFS + honest trips_h10 + downstream checks (all 256 trials)."""
import hashlib as H,json,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;B=1<<31;Z=1<<63
W16,W15,W14=0x88026451,0x0562c8a1,0x8a41be74
DW17,DW16,DW15,DW14,DW13,DW12,DW6=0x11002000,0xf9fe0000,0x80b3bd80,0xfe484190,0xffdfd000,0x0bfbb998,0x7d2c3e80
W18,W17=0xd2221ae6,0xc8ac92c7;RCA,RCE=0xec5cd88c,0xd335ba54;A18=(RCA+W18)&M;E18=(RCE+W18)&M
K=[int(p**(1/3)%1*2**32)for p in range(2,80)if all(p%d for d in range(2,int(p**.5)+1))]
RC=(0x8000808B,Z|0x8B,Z|0x8089,Z|0x8003,Z|0x8002,Z|128,0x800A,Z|0x8000000A,Z|0x80008081,Z|0x8080,0x80000001,Z|0x80008008)
RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14);PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
B21_16=(0x00200011,2,4,8,32,0x00800040,128,0x20100100,512,0x80004400,2048,0x00011000,0x10002000,0x8000,0x40000,0x80000,0x100000,0x400000,0x01000000,0x04000000,0x40000000)
B15_15=(0x10020001,2,4,8,16,0x44008020,64,0x20000100,4096,8192,0x10000,0x80000,0x800000,0x8000000,0x80000000)
B9_14=(0x10200001,0x20040102,0x44000004,8,128,0x4000,0x240000,0x88100000,0x01000000)
V16={(v&-v).bit_length()-1:v for v in B21_16};V15={(v&-v).bit_length()-1:v for v in B15_15};V14={(v&-v).bit_length()-1:v for v in B9_14}
r6=lambda x,n:(x<<n|x>>64-n)&Q if n else x;rr=lambda x,n:(x>>n|x<<32-n)&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^x>>3
CH=lambda e,f,g:e&f^(~e&M)&g;MJ=lambda a,b,c:a&(b|c)|b&c
AB=sorted(set(V16)|set(V15))
TR=[(bf,0 if(bf in V15 and bf in V16)else 1 if bf in V15 else 2,V15.get(bf,0),V16.get(bf,0),tuple(range(bf+1,AB[i+1]if i+1<len(AB)else 32)),i+1 if i+1<len(AB)else -1)for i,bf in enumerate(AB)]
F13B=sorted(V14);F13T=[(bf,V14[bf],tuple(range(bf+1,F13B[i+1]if i+1<len(F13B)else 32)),i+1 if i+1<len(F13B)else -1)for i,bf in enumerate(F13B)]
def ts(k,c):
    A=[*k,c&Q,0,0,0,31]+[0]*11+[Z,0,0,0,0]
    for r in range(12):
        C=[A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20]for x in range(5)];D=[C[(x+4)%5]^r6(C[(x+1)%5],1)for x in range(5)];Y=[0]*25
        for j in range(25):Y[PI[j]]=r6(A[j]^D[j%5],RH[j])
        for y in range(0,25,5):
            for x in range(5):A[y+x]=Y[y+x]^(~Y[y+(x+1)%5]&Q)&Y[y+(x+2)%5]
        A[0]^=RC[r]
    return A[:21]
def sc(raw,fm,fv):
    o,p,fr=fv,0,~fm&M
    for b in range(32):
        if fr>>b&1:o|=(raw>>p&1)<<b;p+=1
    return o
gb=lambda w,bp,nb:((w[bp>>6]>>(bp&63))|(w[(bp>>6)+1]<<64-(bp&63)if(bp&63)+nb>64 and(bp>>6)+1<21 else 0))&((1<<nb)-1)
U9=lambda w:[(sc(gb(w,s*148,12),0xfabd16d5,0xf2bc12c4),sc(gb(w,s*148+12,26),0x22140240,0),sc(gb(w,s*148+38,19),0x50a93694,0),sc(gb(w,s*148+57,29),0x20040200,0),sc(gb(w,s*148+86,30),0x40000200,0x40000200),gb(w,s*148+116,32))for s in range(9)]
KW=((K[18]+W18&M,K[18]+W18+B&M),(K[17]+W17&M,K[17]+W17+DW17&M))
def mk(u):
    a7,db,g,h,e5,a5=u
    A=[[a7,db|0x2000040,a5],[a7,db|0x20140200,a5^B]];E=[[g|0x40a01084|512,h|0x20040200,e5+0x7ffffe00&M],[g|0x40a83084,h,e5]];T=[[],[]]
    for k in 0,1:
        a,e,t=A[k],E[k],T[k]
        for r in range(7):
            tr=(A18 if r==0 else a[r-1])-S0(a[r])-MJ(a[r],a[r+1],a[r+2])&M;t.append(tr)
            if r<6:a.append((E18 if r==0 else e[r-1])-tr&M)
            if r<2:e.append(tr-S1(e[r])-CH(e[r],e[r+1],e[r+2])-KW[r][k]&M)
    cE=[T[k][2]-S1(E[k][2])-CH(E[k][2],E[k][3],E[k][4])-K[16]-DW16*k&M for k in(0,1)]
    T2=[A[k][7]-S0(A[k][8])&M for k in(0,1)];C2=[T[k][4]-S1(E[k][4])-K[14]&M for k in(0,1)]
    E3=[T[k][3]-S1(E[k][3])-(E[k][3]&E[k][4])-K[15]-DW15*k&M for k in(0,1)]
    T3=[A[k][6]-S0(A[k][7])-(A[k][7]&A[k][8])&M for k in(0,1)]
    return cE[0],cE[1],cE[0]-T[0][6]&M,cE[1]-T[1][6]&M,E3[0],E3[1],~E[0][3]&M,~E[1][3]&M,T3[0],T3[1],A[0][7]^A[0][8],A[1][7]^A[1][8],A[0][8],A[1][8],E[0][4],E[1][4],DW6-C2[1]+C2[0]+DW14+T2[1]-T2[0]&M,T[0][5],T[1][5],T2[0],T2[1],C2[0],C2[1],T[0][6],T[1][6]
def ev(o,w5,w6):
    xL,xR,yL,yR=[o[i]-w6&M for i in range(4)];bL,bR,tL,tR=o[4]-(o[6]&xL)&M,o[5]-(o[7]&xR)&M,o[8]-(o[10]&yL)&M,o[9]-(o[11]&yR)&M
    return MJ(o[13],yR,bR-tR-w5&M)-MJ(o[12],yL,bL-tL-w5&M)+CH(o[14],xL,bL-w5&M)-CH(o[15],xR,bR-w5&M)-o[16]&M,xL,xR,yL,yR,bL,bR,tL,tR
def f13_run(o,w5,w6,st):
    _,xL,xR,yL,yR,bL,bR,tL,tR=ev(o,w5,w6);e3L,e3R,a7L,a7R=bL-w5&M,bR-w5&M,bL-tL-w5&M,bR-tR-w5&M
    T2L,T2R=o[19]-MJ(o[12],yL,a7L)&M,o[20]-MJ(o[13],yR,a7R)&M;C2L,C2R=o[21]-CH(o[14],xL,e3L)&M,o[22]-CH(o[15],xR,e3R)&M
    r14=o[13]-o[12]-S0(yR)+S0(yL)-o[18]+o[17]+S1(xR)-S1(xL)+DW13&M;ca1,ca2,ce1,ce2=C2R-T2R-DW14&M,C2L-T2L&M,C2R-DW14&M,C2L
    mb,mx,lb,lx,rb,re,cb,ce=yR&a7R,yR^a7R,yL&a7L,yL^a7L,xR&e3R,~xR&M,xL&e3L,~xL&M
    f=lambda w:((mb^(mx&(ca1-w&M)))+(cb^(ce&(ce2-w&M)))-(lb^(lx&(ca2-w&M)))-(rb^(re&(ce1-w&M)))-r14)&M
    def go13(ni,w):
        bf,v4,ex,nx=F13T[ni];st[5]+=1;cw=w^v4 if(w>>bf&1)else w
        for _ in 0,1:
            e=f(cw)
            if(e>>bf&1)==0:
                ok=1
                for bx in ex:
                    st[6]+=1
                    if e>>bx&1:ok=0;break
                if ok:
                    if nx<0:st[7]+=1
                    else:go13(nx,cw)
            cw^=v4
    go13(0,W14)
def run_o(o):
    st=[0]*8
    def go(c5,c6,ex,nx,tw):
        e=ev(o,c5,c6)[0] if tw<=0 else ((ev(o,c5,c6)[0]-0x00400000)&M)
        for b in ex:
            st[3]+=1
            if e>>b&1:return
        if nx<0:st[4]+=1;f13_run(o,c5,c6,st)
        elif TR[nx][0]==22 and tw<0:dfs(nx,c5,c6,0);dfs(nx,c5,c6,1)
        else:dfs(nx,c5,c6,tw)
    def dfs(ni,w5,w6,tw=-1):
        bf,k,v5,v6,ex,nx=TR[ni]
        if k==0:
            st[0]+=1;c6=w6^v6 if(w6>>bf&1)else w6;c50=w5^v5 if(w5>>bf&1)else w5
            for _ in 0,1:
                c5=c50
                for _ in 0,1:
                    evb=ev(o,c5,c6)[0] if tw<=0 else ((ev(o,c5,c6)[0]-0x00400000)&M)
                    if(bf!=19 or(((c6>>19)^(c6>>10))&1)==0)and(evb>>bf&1)==0:go(c5,c6,ex,nx,tw)
                    c5^=v5
                c6^=v6
        elif k==1:
            st[1]+=1;c5=w5^v5 if(w5>>bf&1)else w5
            for _ in 0,1:
                evb=ev(o,c5,w6)[0] if tw<=0 else ((ev(o,c5,w6)[0]-0x00400000)&M)
                if(evb>>bf&1)==0:go(c5,w6,ex,nx,tw)
                c5^=v5
        else:
            st[2]+=1;c6=w6^v6 if(w6>>bf&1)else w6
            for _ in 0,1:
                evb=ev(o,w5,c6)[0] if tw<=0 else ((ev(o,w5,c6)[0]-0x00400000)&M)
                if(evb>>bf&1)==0:go(w5,c6,ex,nx,tw)
                c6^=v6
    dfs(0,W15,W16);return st
def rch_dp(ea2,eb2,ea1,eb1,cr,cl,rh,dW,yt):
    c1,e1,c2,e2=ea1&eb1,~ea1&M,ea2&eb2,~ea2&M;dp=[0]*33;dp[0]=1
    for i in range(32):
        cu,nx=dp[i],0;rc,lc,k2,f2,k1,f1,rb=cr>>i&1,cl>>i&1,c2>>i&1,e2>>i&1,c1>>i&1,e1>>i&1,rh>>i&1
        for s in range(8):
            if not cu>>s&1:continue
            bR,bL,br=s>>2&1,s>>1&1,s&1
            for w in 0,1:
                tR=rc-w-bR;tL=lc-w-bL;tS=(k2^(f2&(tR&1)))-(k1^(f1&(tL&1)))-br
                if tS&1==rb:nx|=1<<(((tR<0)<<2)|((tL<0)<<1)|(tS<0))
        dp[i+1]=nx
        if not nx:return 0,0
    vl=[0]*33;vl[32]=dp[32]
    for i in range(31,-1,-1):
        cu,vn,v=dp[i],vl[i+1],0;rc,lc,k2,f2,k1,f1,rb=cr>>i&1,cl>>i&1,c2>>i&1,e2>>i&1,c1>>i&1,e1>>i&1,rh>>i&1
        for s in range(8):
            if not cu>>s&1:continue
            bR,bL,br=s>>2&1,s>>1&1,s&1
            for w in 0,1:
                tR=rc-w-bR;tL=lc-w-bL;tS=(k2^(f2&(tR&1)))-(k1^(f1&(tL&1)))-br
                if tS&1==rb and vn>>(((tR<0)<<2)|((tL<0)<<1)|(tS<0))&1:v|=1<<s;break
        vl[i]=v
    if not vl[0]:return 0,0
    st=[(0,0,0)]
    for _ in range(4096):
        if not st:return 0,0
        sp,s,ac=st.pop()
        if sp==32:
            if((s0((ac+dW)&M)-s0(ac))&M)==yt:return 1,int((((c2^(e2&((cr-ac)&M)))-(c1^(e1&((cl-ac)&M))))&M)==rh)
            continue
        bR,bL,br=s>>2&1,s>>1&1,s&1;rc,lc,k2,f2,k1,f1,rb=cr>>sp&1,cl>>sp&1,c2>>sp&1,e2>>sp&1,c1>>sp&1,e1>>sp&1,rh>>sp&1
        for w in 1,0:
            tR=rc-w-bR;tL=lc-w-bL;tS=(k2^(f2&(tR&1)))-(k1^(f1&(tL&1)))-br
            if tS&1==rb:
                ns=((tR<0)<<2)|((tL<0)<<1)|(tS<0)
                if vl[sp+1]>>ns&1:st.append((sp+1,ns,ac|(w<<sp)))
    return 0,0
def rc_dp_chk(sb,ti):
    dg=S.unpack("<8I",H.sha256(sb+b"dp32"+S.pack(">I",ti)).digest());ea2,eb2,ea1,eb1,cr,cl,w0,dW=dg
    ea2=0;ea1=(ea1&~0x01010101)|0xFEFEFEFE
    c1,e1,c2,e2=ea1&eb1,~ea1&M,ea2&eb2,~ea2&M;rh=((c2^(e2&((cr-w0)&M)))-(c1^(e1&((cl-w0)&M))))&M;yt=(s0((w0+dW)&M)-s0(w0))&M
    return rch_dp(ea2,eb2,ea1,eb1,cr,cl,rh,dW,yt)
def rt(sb,ti):
    k=S.unpack("<4Q",H.sha256(sb+b"r42f9feh8").digest());s=[0]*8;bv=ceq13=ceq12=cr11=0;n_out=0
    w=ts(k,ti*16);us=U9(w)if ti==0 else U9(w)[:1];do_dfs=(ti==0 or(ti&3)==0)
    for si,u in enumerate(us):
        o=mk(u)
        if do_dfs:
            r=run_o(o);n_out+=1
            for i in range(8):s[i]+=r[i]
            bv+=int(r[0]>69866883 or r[1]>44075734224 or r[2]>22284599600 or r[3]>35234475516)
        _,xL,xR,yL,yR,bL,bR,tL,tR=ev(o,W15,W16);e3L,e3R,a7L,a7R=bL-W15&M,bR-W15&M,bL-tL-W15&M,bR-tR-W15&M
        T2L,T2R=o[19]-MJ(o[12],yL,a7L)&M,o[20]-MJ(o[13],yR,a7R)&M;C2L,C2R=o[21]-CH(o[14],xL,e3L)&M,o[22]-CH(o[15],xR,e3R)&M
        r14=o[13]-o[12]-S0(yR)+S0(yL)-o[18]+o[17]+S1(xR)-S1(xL)+DW13&M;e10L,e10R=C2L-W14&M,C2R-W14-DW14&M;a6L,a6R=e10L-T2L&M,e10R-T2R&M
        ceq13+=int(((MJ(yR,a7R,a6R)-MJ(yL,a7L,a6L)+CH(xL,e3L,e10L)-CH(xR,e3R,e10R)-r14)&15)==0)
        w13=gb(w,(si*148+64)%1300,32);e9L=o[17]-S1(xL)-CH(xL,e3L,e10L)-K[13]-w13&M;e9R=o[18]-S1(xR)-CH(xR,e3R,e10R)-K[13]-(w13+DW13&M)&M
        a5L,a5R=e9L-(o[12]-S0(yL)-MJ(yL,a7L,a6L))&M,e9R-(o[13]-S0(yR)-MJ(yR,a7R,a6R))&M;ceq12+=int(((a5L-a5R)&15)==0)
        w12=gb(w,(si*148+96)%1300,32);e8L=o[23]-S1(e3L)-CH(e3L,e10L,e9L)-K[12]-w12&M;e8R=o[24]-S1(e3R)-CH(e3R,e10R,e9R)-K[12]-(w12+DW12&M)&M
        a4L,a4R=e8L-(yL-S0(a7L)-MJ(a7L,a6L,a5L))&M,e8R-(yR-S0(a7R)-MJ(a7R,a6R,a5R))&M;cr11+=int((((a4L-a4R)|(e8L-e8R))&3)==0)
    rw,rb=rc_dp_chk(sb,ti);trips_h10=int(s[7]>128 or bv>0)
    return{"outers":n_out,"quad_tot":s[0],"pair17_tot":s[1],"pair18_tot":s[2],"ex1_tot":s[3],"eq17_tot":s[4],"f13_p_tot":s[5],"f13_ex_tot":s[6],"f14_tot":s[7],"bdet_viol":bv,"trips_h10":trips_h10,"cond_eq13_lo4":ceq13,"cond_eq12_lo4":ceq12,"cond_r11_lo2":cr11,"rch_exact_ok":rw,"rch_miss":1-rb}
def main():
    trs=json.loads(sys.stdin.read()).get("trials",[])
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in trs]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
