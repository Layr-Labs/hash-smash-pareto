typedef unsigned char u8;typedef unsigned short u16;typedef unsigned int u32;
#define NMAX 43798
#define NREC 43541
#define RND 40
#define NST 256
#define IR(j)(256+32*(7-((j)>>5))+((j)&31))
#define NODE(s)(((s)>>1)&0x3FFFFu)
#define REG(s)((s)>>19)
#define ZERO 0u
#define ONE 1u
static u8 code[NREC][4];
__attribute__((used))static u8 counters[16384];
static u8 uses[NMAX];
static u32 fb[32],pb[32],W[RND][32],WS[16][32],WCV[16],Wt[32],Wt2[32],V[10][32],ab[32],mj[32],ch[32],S0[32],S1[32],s0[32],s1[32],T1[32],T2[32],KW[32],NA[32],NE[32];
static u32 Y[8][32],X2[32],AM[32],A3[32],cse_k[1024],cse_v[1024],ncse,last_cv;
static struct{u32 op,a,b,node;}recent[8];static u32 rn;
static u32 TB[11][32],FG[32],TT[32],UU[32],SG[32];
static const u32*AW[8];
static const u32 PERM[8]={6,1,7,0,5,4,2,3};
static u32 oid[NST],oix[NST],oreg[NST],onode[NST],mvi[NST],mvs[NST];
static u8 oneg[NST];
static u32 pass,nn,nin,nO,nE,co,calls,err,kk,nmov,n0,n1,n2,ahi;
static struct{u32 ninst,nreg,nodes,calls,moves,err,xors,ands,ors,sz_code,sz_counters,sz_uses,sz_state,sz_choices,sz_constants;u8 q[32];}info;
static const u32 IV[8]={0x6A09E667u,0xBB67AE85u,0x3C6EF372u,0xA54FF53Au,0x510E527Fu,0x9B05688Cu,0x1F83D9ABu,0x5BE0CD19u};
static const u32 K[RND]={0x428a2f98u,0x71374491u,0xb5c0fbcfu,0xe9b5dba5u,0x3956c25bu,0x59f111f1u,0x923f82a4u,0xab1c5ed5u,0xd807aa98u,0x12835b01u,0x243185beu,0x550c7dc3u,
0x72be5d74u,0x80deb1feu,0x9bdc06a7u,0xc19bf174u,0xe49b69c1u,0xefbe4786u,0x0fc19dc6u,0x240ca1ccu,0x2de92c6fu,0x4a7484aau,0x5cb0a9dcu,0x76f988dau,
0x983e5152u,0xa831c66du,0xb00327c8u,0xbf597fc7u,0xc6e00bf3u,0xd5a79147u,0x06ca6351u,0x14292967u,0x27b70a85u,0x2e1b2138u,0x4d2c6dfcu,0x53380d13u,
0x650a7354u,0x766a0abbu,0x81c2c92eu,0x92722c85u};
static const u32 PW[8]={0x3e73281cu,0x752d8ed2u,0xad19eff1u,0x7250fcebu,0xd4095422u,0x44fdb519u,0x43f22c5bu,0xd8d6aac4u};
static const u8 AH[56]={0};
static const u32 UCD[96]={0,0,751085856u,849970208u,44728352u,0,145391648u,0,682262560u,950683168u,313163808u,0,581534752u,1019521312u,783304258u,984630850u,145326112u,0,750823712u,849969184u,581600288u,1020045600u,617178240u,1037068613u,80307328u,0,751610144u,850035744u,581533728u,1019259168u,682197024u,950625824u,44728352u,0,682247712u,950698016u,716195394u,1051739714u,751085856u,849970208u,581534752u,1019521312u,0,0,413827104u,0,313163808u,0,581600288u,1020045600u,348742784u,0,682190368u,950632480u,750823712u,849969184u,581533728u,1019259168u,413761568u,0,768633157u,885613696u,751610144u,850035744u,0,644523616u,107652448u,64006688u,600877600u,178946080u,715752480u,716195394u,64006432u,683714848u,715818016u,600877412u,64006500u,684501280u,644457856u,600877344u,178946080u,600877600u,716195394u,683976992u,644523616u,0,64006688u,107652448u,715818016u,64006500u,600877344u,644457856u,715751456u,64006432u,634226721u,684501280u};
static void emit(u32 op,u32 d,u32 a,u32 b){
if(kk>=NREC){err=5;return;}
if(op!='^'&&op!='&'&&op!='|'){err=17;return;}
u8*r=code[kk++];u32 opc=op=='^'?0u:op=='&'?1u:2u,w=opc|(d<<2)|(a<<12)|(b<<22);
r[0]=(u8)w;r[1]=(u8)(w>>8);r[2]=(u8)(w>>16);r[3]=(u8)(w>>24);
if(op=='^')n0++;else if(op=='&')n1++;else n2++;
}
static int isfree(u32 r){return (fb[r>>5]>>(r&31))&1;}
static void release(u32 r){fb[r>>5]|=1u<<(r&31);}
static int okp(u32 r,int sh,u32 id){u32 w=r>>5,in_pb=(pb[w]>>(r&31))&1u;return sh?(in_pb&&w>=9u&&(w!=14u||id+260u<oid[0])):!in_pb;}
static u32 take(int prefer,int sh,u32 id){
u32 r=0,w;
if(prefer>=0&&isfree((u32)prefer)){fb[prefer>>5]&=~(1u<<(prefer&31));return (u32)prefer;}
if(sh){
for(w=9;w<16;w++)if((w!=14u||id+260u<oid[0])&&(fb[w]&pb[w])){r=32*w+(u32)__builtin_ctz(fb[w]&pb[w]);break;}
if(w==16)w=32;
}else{
for(w=0;w<32;w++)if(fb[w]&~pb[w]){r=32*w+(u32)__builtin_ctz(fb[w]&~pb[w]);break;}
}
if(w==32)for(w=0;w<32;w++)if((w>>1)!=7u&&fb[w]){r=32*w+(u32)__builtin_ctz(fb[w]);break;}
if(w==32)for(w=0;w<32;w++)if(w!=14u&&fb[w]){r=32*w+(u32)__builtin_ctz(fb[w]);break;}
if(w==32)for(w=0;w<32;w++)if(fb[w]){r=32*w+(u32)__builtin_ctz(fb[w]);break;}
if(w==32){err=8;return 0;}
fb[r>>5]&=~(1u<<(r&31));
return r;
}
static u32 tgt(u32 i){return 256+i;}
static u32 mk(u32 op,u32 x,u32 y){
calls++;
if(NODE(x)>NODE(y)){u32 t=x;x=y;y=t;}
u32 a=NODE(x),b=NODE(y),ck=0,cs=0;
if(b<=nin){
ck=(op+1)|(a<<2)|(b<<11);
for(cs=(ck*2654435761u)>>22;cse_k[cs];cs=(cs+1)&1023u)if(cse_k[cs]==ck)return cse_v[cs];
if(++ncse>900){err=10;return 0;}
}else{
for(u32 d=0;d<(rn<8?rn:8);d++){u32 p=(rn-1-d)&7u;if(recent[p].op==op&&recent[p].a==a&&recent[p].b==b)return recent[p].node;}
}
u32 id=nn++;
if(id>=NMAX){err=1;return 0;}
if(pass==0){
if(uses[a]==255||uses[b]==255){err=6;return 0;}
uses[a]++;uses[b]++;
u32 ret=id<<1;
if(ck){cse_k[cs]=ck;cse_v[cs]=ret;}
recent[rn&7u]=(typeof(recent[0])){op,a,b,ret};rn++;
return ret;
}
u32 rx=REG(x),ry=REG(y);
int want=-1,dst=-1;
u32 dx=--uses[a]==0,dy=--uses[b]==0;
if(co<nE&&oid[co]==id)want=(int)tgt(oix[co]);
int sh=(uses[id]<=3&&id+260u<oid[32]&&want<0);
if(want>=0){
if(isfree((u32)want))dst=(int)take(want,0,0);
else{if(dx&&rx==(u32)want)dst=want;if(dy&&ry==(u32)want)dst=want;}
}
if(dst<0){if(dx&&(okp(rx,sh,id)||rx==(u32)want))dst=(int)rx;else if(dy&&(okp(ry,sh,id)||ry==(u32)want))dst=(int)ry;}
if(dx&&rx!=(u32)dst)release(rx);
if(dy&&ry!=(u32)dst)release(ry);
if(dst<0)dst=(int)take(-1,sh,id);
if(dst==want)pb[dst>>5]&=~(1u<<(dst&31));
emit(op==0?'^':op==1?'&':'|',(u32)dst,rx,ry);
while(co<nE&&oid[co]==id)oreg[oix[co++]]=dst;
if(uses[id]==0){err=9;release((u32)dst);}
u32 ret=(id<<1)|((u32)dst<<19);
if(ck){cse_k[cs]=ck;cse_v[cs]=ret;}
recent[rn&7u]=(typeof(recent[0])){op,a,b,ret};rn++;
return ret;
}
static int gate_of(u32 s,u32*out){
for(u32 d=0;d<(rn<8?rn:8);d++){u32 p=(rn-1-d)&7u;if(NODE(recent[p].node)==NODE(s)){out[0]=recent[p].op;out[1]=recent[p].a<<1;out[2]=recent[p].b<<1;return 1;}}
return 0;
}
static u32 XOR(u32 x,u32 y){
calls++;
if(!NODE(x))return y^(x&1);
if(!NODE(y))return x^(y&1);
if(NODE(x)==NODE(y))return (x^y)&1;
u32 gx[3],gy[3],inv=(x^y)&1u;
int hx=gate_of(x,gx),hy=gate_of(y,gy);
if(hx&&gx[0]==0&&(NODE(gx[1])==NODE(y)||NODE(gx[2])==NODE(y))){u32 r=NODE(gx[1])==NODE(y)?gx[2]:gx[1];return (r&~1u)|inv;}
if(hy&&gy[0]==0&&(NODE(gy[1])==NODE(x)||NODE(gy[2])==NODE(x))){u32 r=NODE(gy[1])==NODE(x)?gy[2]:gy[1];return (r&~1u)|inv;}
if(hx&&hy&&gx[0]==0&&gy[0]==0){
u32 c=0,l=0,r=0;
if(NODE(gx[1])==NODE(gy[1])){c=gx[1];l=gx[2];r=gy[2];}
else if(NODE(gx[1])==NODE(gy[2])){c=gx[1];l=gx[2];r=gy[1];}
else if(NODE(gx[2])==NODE(gy[1])){c=gx[2];l=gx[1];r=gy[2];}
else if(NODE(gx[2])==NODE(gy[2])){c=gx[2];l=gx[1];r=gy[1];}
if(c){u32 z=XOR(l&~1u,r&~1u);return (z&~1u)|((z^inv)&1u);}
}
return mk(0,x,y)^((x^y)&1);
}
static u32 AND(u32 x,u32 y){
calls++;
if(!NODE(x))return (x&1)==0?ZERO:y;
if(!NODE(y))return (y&1)==0?ZERO:x;
if(NODE(x)==NODE(y))return x==y?x:ZERO;
if(!(x&1)&&!(y&1))return mk(1,x,y);
if((x&1)&&(y&1))return mk(2,x,y)|1;
u32 p=(x&1)==0?x:y,q=(x&1)==0?y:x;
return XOR(p,mk(1,p,q));
}
static void fa(u32 a,u32 b,u32 c,u32*sum,u32*carry){
u32 ops[3]={a,b,c},vs[3],nv=0,k=0,nc=0,cs3[3]={0,0,0};
for(int i=0;i<3;i++){
if(!NODE(ops[i])){cs3[nc++]=ops[i]&1;k^=ops[i]&1;}else vs[nv++]=ops[i];
}
if(nv==3){
u32 p=0,x=0,y=0;
for(int pi=0;pi<3;pi++){
u32 o0=vs[pi==0?1:0],o1=vs[pi==2?1:2];
if((o0&1)==(o1&1)){p=vs[pi];x=o0;y=o1;break;}
}
u32 u=XOR(x,p);
u32 s=XOR(u,y);
u32 w=XOR(y,p);
u32 an=AND(u,w);
*sum=s;*carry=XOR(an,p);return;
}
if(nv==2){
u32 x=vs[0],y=vs[1];
u32 t=XOR(x,y);
u32 s=t^k;
if((x&1)==(y&1)){
if(k==0){*sum=s;*carry=AND(x,y);return;}
*sum=s;*carry=AND(x^1,y^1)^1;return;
}
u32 nt=t^1;
u32 xx=(x&1)==(nt&1)?x:y,xt=(x&1)==(t&1)?x:y;
if(k==0){*sum=s;*carry=AND(xx,nt);return;}
*sum=s;*carry=AND(xt^1,t^1)^1;return;
}
if(nv==1){
u32 x=vs[0],k1=cs3[0],k2=cs3[1];
*sum=x^k;*carry=(k1==1&&k2==1)?ONE:(k1==0&&k2==0)?ZERO:x;return;
}
u32 kk3=cs3[0]+cs3[1]+cs3[2];
*sum=(kk3 % 2==0)?ZERO:ONE;*carry=kk3>=2?ONE:ZERO;
}
static void constw(u32*w,u32 val){for(int i=0;i<32;i++)w[i]=(val>>i)&1u;}
static void addc(const u32*A,const u32*B,u32*out,u32 c){
for(int i=0;i<32;i++){
if(i==31)out[i]=XOR(XOR(A[i],B[i]),c);
else{u32 si;fa(A[i],B[i],c,&si,&c);out[i]=si;}
}
}
static void add(const u32*A,const u32*B,u32*out){addc(A,B,out,ZERO);}
static u32 tz(u32 v){return v?(u32)__builtin_ctz(v):32u;}
static u32 OR(u32 x,u32 y){return AND(x^1,y^1)^1;}
static void colr(const u32*t,u32 u,u32 U,int oU,int rev,u32*r){u32 o[3]={t[0],t[1],t[2]},pt=(U^u)&1u;int tm=1;
if((t[0]&1u)==(t[1]&1u)&&(t[1]&1u)==(t[2]&1u))tm=((t[0]&1u)==pt)?1:2;else for(int zi=0;zi<3;zi++){int z=rev?2-zi:zi;if((t[z]&1u)==pt){u32 a=t[z==0],b=t[2-(z==2)],up=(u&1u)^1u;
o[0]=(a&1u)==up?b:a;o[1]=(a&1u)==up?a:(b&1u)==up?b:t[z];o[2]=(a&1u)==up||(b&1u)==up?t[z]:b;tm=(a&1u)!=up&&(b&1u)!=up;break;}}u32 x=o[0],y=o[1],z=o[2];
if(tm==1){u32 w=XOR(y,U),n8=XOR(z,w);r[0]=XOR(x,n8);u32 n6=OR(U,XOR(y,u));r[1]=oU?0:XOR(n6,w);r[2]=XOR(n6,AND(n8,XOR(x,w)));return;}
if(tm==2){u32 w5=XOR(x,y),w6=XOR(z,w5);r[0]=XOR(U,w6);u32 w9=XOR(u,w6),w10=OR(U,w9^1u),w11=OR(w5,XOR(x,z));r[1]=oU?0:XOR(w6,w10^1u);r[2]=XOR(w10,w11^1u);return;}
u32 n5=XOR(z,U),n9=XOR(x,n5);r[0]=XOR(y,n9);
u32 n6=XOR(x,y),n8=OR(U,XOR(z,u)),n11=AND(n6^1,n9);r[1]=oU?0:XOR(n5,n11);r[2]=XOR(n8,n11);
}
static void col(const u32*t,u32 u,u32 U,int oU,u32*r){colr(t,u,U,oU,0,r);}
static void add3x(const u32*A,const u32*B,const u32*C,u32*out,u32 cin,const u32*d0,const u32*h0,const u32*u0){
u32 u=0,U=0,r[3];if(h0){u32 sw0,w,cm;fa(B[0],C[0],cin?ONE:ZERO,&sw0,&u);out[0]=XOR(*u0,sw0);w=XOR(*h0,sw0);
if(NODE(*u0)&&NODE(w)&&NODE(*u0)!=NODE(w)&&((*u0)&1u)!=(w&1u))cm=XOR(AND((*u0)^1u,w),sw0);else cm=XOR(AND(*u0,w),*h0);U=XOR(u,cm);}else if(cin==0){
fa(A[0],B[0],C[0],&out[0],&U);if(d0){fa(out[0],*d0,ZERO,&out[0],&u);U=XOR(U,u);}}
else if(cin==2){fa(A[0],B[0],C[0],&out[0],&U);u=ONE;U^=1u;}
else{
u32 ops[3]={A[0],B[0],C[0]},p=0,x=0,y=0;
for(int pi=0;pi<3;pi++){
u32 o0=ops[pi==0?1:0],o1=ops[pi==2?1:2];
if((o0&1u)==(o1&1u)){p=ops[pi];x=o0;y=o1;break;}
}
u32 u0=XOR(x,p);out[0]=XOR(u0,y^1u);u=p;U=OR(u0,XOR(y,p));
}
for(int i=1;i<31;i++){u32 t[3]={A[i],B[i],C[i]};col(t,u,U,i==30,r);out[i]=r[0];u=r[1];U=r[2];}
out[31]=XOR(XOR(XOR(A[31],B[31]),C[31]),U);
}
static void add3(const u32*A,const u32*B,const u32*C,u32*out,u32 cin){add3x(A,B,C,out,cin,0,0,0);}
static void add2c(const u32*A,const u32*B,u32*out,u32 cv){
u32 cin=tz(cv-1u)>tz(cv)?1u:0u,cv2=cv-cin;
if(!cv2){addc(A,B,out,cin?ONE:ZERO);return;}
u32 k=tz(cv2),s[32],C[32],r[3],c=cin?ONE:ZERO;
for(u32 i=0;i<k;i++)fa(A[i],B[i],c,&s[i],&c);
if(k==31u){s[31]=XOR(XOR(A[31],B[31]),c^1u);for(int i=0;i<32;i++)out[i]=s[i];return;}
u32 ops[3]={A[k],B[k],c},p=0,x=0,y=0;
for(int pi=0;pi<3;pi++){u32 o0=ops[pi==0?1:0],o1=ops[pi==2?1:2];if((o0&1u)==(o1&1u)){p=ops[pi];x=o0;y=o1;break;}}
u32 u0=XOR(x,p);s[k]=XOR(u0,y^1u);u32 u=p,U=OR(u0,XOR(y,p));constw(C,cv2);
for(u32 i=k+1u;i<31u;i++){u32 t[3]={C[i],A[i],B[i]};colr(t,u,U,i==30u,1,r);s[i]=r[0];u=r[1];U=r[2];}
s[31]=XOR(XOR(XOR(A[31],B[31]),C[31]),U);
for(int i=0;i<32;i++)out[i]=s[i];
}
static void addm_fb(u32*out,const u32*const*ws,int n,int force_bb){
u32 cv=0,bb=0,used_b=0;int nv=0;
for(int k=0;k<n;k++){
int c=1;
for(int i=0;i<32;i++)if(NODE(ws[k][i])){c=0;break;}
if(c){u32 v=0;for(int i=0;i<32;i++)v|=(ws[k][i]&1u)<<i;cv+=v;}
else AW[nv++]=ws[k];
}
if(!nv){constw(out,cv);last_cv=0;return;}
u32 cid=ahi;if(ahi>=sizeof AH){err=18;return;}ahi++;
if(nv==2&&cv&&force_bb<0){
if(cid==20u||cid==23u||cid==24u||cid==27u){add2c(AW[0],AW[1],out,cv);last_cv=0;for(int i=0;i<32;i++)X2[i]=out[i];return;}
if(cid==16u||cid==18u||cid==22u){u32 rem=cid==18u?0u-K[17]:cid==22u?4u-K[19]:6u-PW[7]-K[23];add2c(AW[0],AW[1],X2,cv-rem);last_cv=rem;constw(KW,rem);add(X2,KW,out);return;}
}
if(force_bb>=0)bb=(u32)force_bb;
else if(cv)for(u32 k=1;k<(u32)nv;k++)if(tz(cv-k)>tz(cv-bb))bb=k;
if(nv==4&&!bb){add3x(AW[0],AW[1],AW[3],AM,0,&AW[2][0],0,0);for(int i=0;i<32;i++)KW[i]=i?AW[2][i]:ZERO;add(AM,KW,out);last_cv=0;for(int i=0;i<32;i++)X2[i]=out[i];return;}
while(nv>2){
u32 c3=bb-used_b;if(c3>2u)c3=2u;
used_b+=c3;
add3(AW[0],AW[1],AW[2],A3,c3);AW[0]=A3;
for(int k=1;k<nv-2;k++)AW[k]=AW[k+2];
nv-=2;
}
for(int i=0;i<32;i++)AM[i]=AW[0][i];
for(int k=1;k<nv;k++){
u32 c1=used_b<bb?1u:0u;used_b+=c1;
addc(AM,AW[k],AM,c1?ONE:ZERO);
}
cv-=used_b;last_cv=cv;
for(int i=0;i<32;i++)X2[i]=AM[i];
if(cv){constw(KW,cv);add(AM,KW,AM);}
for(int i=0;i<32;i++)out[i]=AM[i];
}
static void addm(u32*out,const u32*const*ws,int n){addm_fb(out,ws,n,-1);}
static void sigma(u32*out,const u32*A,int r1,int r2,int r3,int shift){
for(int j=0;j<32;j++){
u32 t=XOR(A[(j+r1)&31],A[(j+r2)&31]);
u32 z=shift?(j+r3<32?A[j+r3]:ZERO):A[(j+r3)&31];
out[j]=XOR(t,z);
}
}
static u32 inp(u32 j){return ((1+j)<<1)|(IR(j)<<19);}
static void outp(u32 i,u32 s){if(pass==0){onode[i]=NODE(s);oneg[i]=(u8)(s&1);}}
static void addu(const u32*A,const u32*u,u32 c1,const u32*ch1,u32*out){u32 c=ZERO;out[0]=ZERO;if(ch1)fa(A[1],*ch1,c1?ONE:ZERO,&out[1],&c);
else{out[1]=u[1]^c1;c=c1?OR(A[1],u[1]):AND(A[1],u[1]^1u);}for(int i=2;i<31;i++){out[i]=XOR(u[i],c);u32 w=XOR(A[i],c);
if(NODE(u[i])&&NODE(w)&&NODE(u[i])!=NODE(w)&&(u[i]&1)!=(w&1))c=XOR(AND(u[i]^1,w),c);else c=XOR(AND(u[i],w),A[i]);}out[31]=XOR(u[31],c);}
static void col_uc(u32 h_w,u32 u_in,u32 ucs,u32 Ucs,u32 cb,u32 ch,int oU,u32*s_out,u32*u_out,u32*U_out){
u32 idx=(cb<<4)|(h_w&1u)|((u_in&1u)<<1)|((ucs&1u)<<2)|((Ucs&1u)<<3);
u32 code=oU?UCD[64u+idx]:UCD[2u*idx+ch];
if(!code){
u32 w6=u_in^cb,s=XOR(Ucs,w6),w9=XOR(ucs,w6),w10=OR(Ucs,w9^1u),w11=OR(u_in,h_w^cb);
*s_out=s;*u_out=oU?ZERO:XOR(w6,w10^1u);*U_out=XOR(w10,w11^1u);return;
}
u32 s_raw=mk(0,u_in,Ucs),is_w0=oU&&((code>>26)&1u),raws[9];
if(is_w0){raws[0]=h_w&~1u;raws[1]=u_in&~1u;raws[2]=ucs&~1u;raws[3]=Ucs&~1u;raws[4]=s_raw;}
else{raws[0]=u_in&~1u;raws[1]=ucs&~1u;raws[2]=Ucs&~1u;raws[3]=s_raw;raws[4]=mk((u_in&1u)?1u:2u,h_w,u_in);}
for(int q=0;q<3;q++){u32 c=(code>>(8*q))&255u;raws[5+q]=mk(c&3u,raws[(c>>2)&7u],raws[c>>5]);}
u32 a3=(code>>24)&3u,U_raw=a3<3u?mk(0,raws[4u+a3],raws[7]):raws[7];
*s_out=s_raw|((u_in^Ucs^cb)&1u);
*u_out=oU?ZERO:(raws[4u+((code>>26)&3u)]|((code>>28)&1u));
*U_out=U_raw|((code>>29)&1u);
}
static u32 adduc(const u32*A,const u32*u,u32 cv,u32 c1,const u32*ch1,u32*out){
if(!cv){addu(A,u,c1,ch1,out);return 0;}
u32 k=tz(cv);if(k<=1u||k>=31u){addu(A,u,c1,ch1,out);return cv;}
u32 dp_c[31][2][2],dp_ch[31][2][2],cb30=(cv>>30)&1u;
for(u32 pu=0;pu<2;pu++)for(u32 pU=0;pU<2;pU++){
u32 code=UCD[64u+((cb30<<4)|(A[30]&1u)|((u[30]&1u)<<1)|(pu<<2)|(pU<<3))];
dp_c[30][pu][pU]=code?(5u+((code>>27)&1u)):6u;dp_ch[30][pu][pU]=0;
}
for(int i=29;i>(int)k;i--){
u32 cb=(cv>>i)&1u;
for(u32 pu=0;pu<2;pu++)for(u32 pU=0;pU<2;pU++){
u32 idx=(cb<<4)|(A[i]&1u)|((u[i]&1u)<<1)|(pu<<2)|(pU<<3);
if(!UCD[2u*idx]){dp_c[i][pu][pU]=7u+dp_c[i+1][cb][0];dp_ch[i][pu][pU]=0;}
else{
u32 bc=999u,bch=0;
for(u32 ch=0;ch<2;ch++){u32 code=UCD[2u*idx+ch];if(code){u32 tc=6u+dp_c[i+1][(code>>28)&1u][(code>>29)&1u];if(tc<bc){bc=tc;bch=ch;}}}
dp_c[i][pu][pU]=bc;dp_ch[i][pu][pU]=bch;
}}}
u32 c=ZERO;out[0]=ZERO;
if(ch1)fa(A[1],*ch1,c1?ONE:ZERO,&out[1],&c);
else{out[1]=u[1]^c1;c=c1?OR(A[1],u[1]):AND(A[1],u[1]^1u);}
for(u32 i=2;i<k;i++){out[i]=XOR(u[i],c);u32 w=XOR(A[i],c);
if(NODE(u[i])&&NODE(w)&&NODE(u[i])!=NODE(w)&&((u[i]^w)&1u))c=XOR(AND(u[i]^1u,w),c);else c=XOR(AND(u[i],w),A[i]);}
u32 pw=(A[k]^c)&1u,cck=((u[k]&1u)==pw)?3u:4u,pUk=((u[k]&1u)==0&&pw==0)?0u:1u;
u32 d0=dp_c[k+1][A[k]&1u][pUk],d1=dp_c[k+1][c&1u][pUk],cmk=cck+(k==30u?1u:((d0<d1?d0:d1)+1u));
u32 base=6u*(31u-k),pcu=c&1u,pcc=0,bm=cmk<base?k:31u,bc=cmk<base?cmk:base;
for(u32 i=k;i<30u;i++){
u32 pti=(u[i]&1u)^pcu,pwi=(A[i]&1u)^pcu;
u32 pcun=((u[i]&1u)!=pwi)?(pwi^pcu):((u[i]^A[i])&1u);
u32 cb=(cv>>i)&1u,pccn=(i==k)?pti:(pti==pcc?pti:cb);
pcu=pcun;pcc=pccn;
u32 m=i+1u,pUm=pcu^pcc,m0=dp_c[m][pcu][pUm],m1=dp_c[m][pcc][pUm],cm=6u*(m-k)+(m0<m1?m0:m1);
if(cm<bc){bc=cm;bm=m;}
}
if(bm==31u){
for(u32 i=k;i<31u;i++){out[i]=XOR(u[i],c);u32 w=XOR(A[i],c);
if(NODE(u[i])&&NODE(w)&&NODE(u[i])!=NODE(w)&&((u[i]^w)&1u))c=XOR(AND(u[i]^1u,w),c);else c=XOR(AND(u[i],w),A[i]);}
out[31]=XOR(u[31],c);return cv;
}
u32 ucs=0,Ucs=0,sc=0;
if(bm==k){
out[k]=XOR(u[k],c)^1u;Ucs=OR(u[k],XOR(A[k],c));
if(k<30u)ucs=(dp_c[k+1][A[k]&1u][Ucs&1u]<=dp_c[k+1][c&1u][Ucs&1u])?A[k]:c;
sc=k+1u;
}else{
u32 cu=c,cc=ZERO,cw[32];constw(cw,cv);
for(u32 i=k;i<bm;i++){
u32 ti=XOR(u[i],cu),w=XOR(A[i],cu);
if(NODE(u[i])&&NODE(w)&&NODE(u[i])!=NODE(w)&&((u[i]^w)&1u))cu=XOR(AND(u[i]^1u,w),cu);else cu=XOR(AND(u[i],w),A[i]);
fa(ti,cw[i],cc,&out[i],&cc);
}
Ucs=XOR(cu,cc);ucs=(dp_c[bm][cu&1u][Ucs&1u]<=dp_c[bm][cc&1u][Ucs&1u])?cu:cc;sc=bm;
}
for(u32 i=sc;i<31u;i++){
u32 cb=(cv>>i)&1u,ch=(i==30u)?0u:dp_ch[i][ucs&1u][Ucs&1u],nu,nU;
col_uc(A[i],u[i],ucs,Ucs,cb,ch,i==30u,&out[i],&nu,&nU);ucs=nu;Ucs=nU;
}
out[31]=XOR(u[31],Ucs)^((cv>>31)&1u);
return 0;
}
static u32 t1hg(u32*o,const u32*e,const u32*f,const u32*g,const u32*h,const u32*hg,const u32*w0,const u32*w1,const u32*w_sp,u32 sp_cv,int has_d){
for(int j=0;j<32;j++)FG[j]=XOR(f[j],g[j]);u32 has_h=0,ch1=0,has_ch1=0;for(int j=0;j<32;j++)if(NODE(h[j]))has_h=1;
if(has_h&&NODE(e[1])&&NODE(FG[1])&&(e[1]&1u)!=(FG[1]&1u)){ch1=XOR(f[1],AND(e[1]^1u,FG[1]));has_ch1=1;}
for(int j=0;j<32;j++)TT[j]=(j==1&&has_ch1)?0:AND(e[j],FG[j]);for(int j=0;j<32;j++)UU[j]=(j==1&&has_ch1)?0:XOR(hg[j],TT[j]);sigma(SG,e,6,11,25,0);
const u32*wd[2]={w0,w1},*vs1=0;u32 cv=0,nvar=1;for(int k=0;k<2;k++)if(wd[k]){int c=1;for(int i=0;i<32;i++)if(NODE(wd[k][i])){c=0;break;}
if(c){u32 v=0;for(int i=0;i<32;i++)v|=(wd[k][i]&1u)<<i;cv+=v;}else{vs1=wd[k];nvar++;}}if(has_h&&nvar==2){const u32*p_ch1=has_ch1?&ch1:0;
if(!cv){addu(h,UU,0,p_ch1,T2);add3x(T2,SG,vs1,o,0,0,&h[0],&UU[0]);return 0;}u32 pref1=(NODE(h[1])&&NODE(UU[1])&&(h[1]&1u)==(UU[1]&1u))?1u:0u;
u32 b_sc=0,b_tot=~0u,b_d=~0u,b_c0=0,b_c1=0,b_cv=cv;const u32*b_w=vs1;for(int cand=0;cand<(w_sp?2:1);cand++){
const u32*wc=cand?w_sp:vs1;u32 cvc=cand?(cv+sp_cv):cv;for(u32 c0=0;c0<2;c0++)for(u32 c1=0;c1<2;c1++)for(u32 d_=0;d_<=(has_d?1u:0u);d_++){
u32 tot=c0+2u*c1+d_,b1=(has_ch1||c1==pref1)?1u:0u,sc=2u*tz(cvc-tot)+b1;if(b_tot==~0u||sc>b_sc||(sc==b_sc&&(tot<b_tot||(tot==b_tot&&d_<b_d)))){
b_sc=sc;b_tot=tot;b_d=d_;b_c0=c0;b_c1=c1;b_w=wc;b_cv=cvc;}}}u32 cv2=b_cv-b_c0-2u*b_c1-b_d,rem=adduc(h,UU,cv2,b_c1,p_ch1,T2);add3x(T2,SG,b_w,o,b_c0,0,&h[0],&UU[0]);
if(rem){constw(KW,rem);add(o,KW,o);}return b_d;}const u32*ws[4]={UU,SG,w0,w1};addm(o,ws,w1?4:3);return 0;
}
static void rnd(const u32*w0,const u32*w1,const u32*w_sp,u32 sp_cv){
int has_d=0;
for(int j=0;j<32;j++)if(NODE(V[3][j]))has_d=1;
u32 delta=t1hg(T1,V[4],V[5],V[6],V[7],V[9],w0,w1,w_sp,sp_cv,has_d);
for(int j=0;j<32;j++)ch[j]=FG[j];
sigma(S0,V[0],2,13,22,0);
for(int j=0;j<32;j++){
ab[j]=XOR(V[0][j],V[1][j]);
if(V[2][j]==ZERO)mj[j]=AND(V[0][j],V[1][j]);
else if(NODE(ab[j])&&NODE(V[8][j])&&NODE(ab[j])!=NODE(V[8][j])&&(ab[j]&1)!=(V[8][j]&1))mj[j]=XOR(AND(ab[j]^1,V[8][j]),V[2][j]);
else mj[j]=XOR(AND(ab[j],V[8][j]),V[1][j]);
}
addc(V[3],T1,NE,delta?ONE:ZERO);
if(delta)add3(T1,S0,mj,NA,delta);
else{const u32*ws[3]={T1,S0,mj};addm(NA,ws,3);}
for(int j=0;j<32;j++){
V[3][j]=V[2][j];V[2][j]=V[1][j];V[1][j]=V[0][j];V[0][j]=NA[j];
V[7][j]=V[6][j];V[6][j]=V[5][j];V[5][j]=V[4][j];V[4][j]=NE[j];V[8][j]=ab[j];V[9][j]=ch[j];
}
}
static void ch3(u32*out,const u32*c0,const u32*c1,const u32*c2,const u32*B,const u32*e,const u32*f,const u32*g,u32 kv){const u32*cs[3]={c0,c1,c2};
u32 R1[32],R2[32],s[32],u=ONE,U=0,r[3];for(int j=0;j<32;j++){UU[j]=FG[j];FG[j]=XOR(f[j],g[j]);}for(int i=0;i<32;i++){
int sm=!(NODE(e[i])&&NODE(FG[i])&&((e[i]^FG[i])&1u)),oU=(i==30),ok=((i==0||i==31)&&sm),b1=0,b2=0;
u32 cp=sm?((g[i]&1u)^(e[i]&FG[i]&1u)):((f[i]^e[i]^1u)&1u),z=cs[0][i],x=B[i],pt=(U^u)&1u,pw5=(x&1u)^cp;R1[i]=cs[1][i];R2[i]=cs[2][i];
if(sm&&i>0&&i<31)for(int k=0;k<3;k++){u32 w=cs[k][i],wb=w&1u,pw6=wb^pw5;int ca=i>0&&(wb==cp||wb==(x&1u))&&(pw6!=pt||pw6!=(u&1u)),cb=i>0&&wb==pt&&cp!=(u&1u);
if(ca||cb||(u==ONE&&wb==(U&1u)&&pw5==(U&1u)&&(x&1u)!=pw5)){z=w;R1[i]=cs[k==0][i];R2[i]=cs[2-(k==2)][i];ok=1;b1=ca;b2=cb;break;}}
u32 an=AND(ok||sm?e[i]:(e[i]^1u),FG[i]),w5=XOR(ok?UU[i]:sm?g[i]:f[i],an);if(i==0){if(ok){u32 u0=XOR(z,x);s[0]=XOR(z,w5);U=(((z&1u)==cp)?XOR(AND(u0,w5),x):XOR(AND(u0,w5^1u),z))^1u;}
else{fa(z,x,w5,&s[0],&U);U^=1u;}}else if(i==31){u32 t0=XOR(z,ok?w5:x);s[31]=XOR(ok?t0:XOR(t0,w5),U);}else if(!ok){
u32 t[3]={z,x,w5};col(t,u,U,oU,r);s[i]=r[0];u=r[1];U=r[2];}else if(b1){u32 w6=XOR(z,w5);s[i]=XOR(U,w6);u32 d=(z&1u)==cp?XOR(x,z):XOR(x,w6),w11=OR(w5,d);
if(((z&1u)^pw5)!=pt){u32 w9=XOR(u,w6),w10=OR(U,w9^1u);u=oU?0:XOR(w6,w10^1u);U=XOR(w10,w11^1u);}
else{u32 w9=XOR(u,s[i]),w10=AND(U^1u,w9);u=oU?0:XOR(w6,w11);U=XOR(w10,w11);}}else if(b2){
u32 n5=XOR(z,U),n9=XOR(x,n5);s[i]=XOR(w5,n5);u32 zu=XOR(z,u),n8=OR(U,zu),n11=AND(w5^1u,n9);u=oU?0:XOR(n5,n11);U=XOR(n8,n11);}else{
u32 n5=XOR(z,U),w5U=XOR(w5,U);s[i]=XOR(w5,n5);u32 g1=OR(x^1u,w5),g2=AND(n5,w5U);u=oU?0:XOR(w5,g1^1u);U=XOR(g1,g2);}}constw(Wt,kv);
{const u32*ws[4]={s,R1,R2,Wt};addm(out,ws,4);}}
static void wmsg(int i,u32*o){if(i<8)constw(o,PW[i]);else if(i<10)for(int b=0;b<32;b++)o[b]=Y[i-8][b];
else{constw(KW,0u-K[i]);const u32*ws[2]={Y[i-8],KW};addm(o,ws,2);for(int b=0;b<32;b++)WS[i][b]=X2[b];WCV[i]=last_cv;}}
static void wstep(int i){if(i>=RND-2){sigma(s0,W[i-15],7,18,3,1);add3(W[i-16],s0,W[i-7],W[i],0);WCV[i&15]=0;return;}
if(i==20)constw(Wt,PW[5]);sigma(s0,i==20?Wt:W[i-15],7,18,3,1);sigma(s1,W[i-2],17,19,10,1);
if(i==17||i==21||i==22){constw(Wt2,0u-K[i-7]);const u32*ws[5]={W[i-16],s0,Y[i-15],Wt2,s1};addm_fb(W[i],ws,5,-1);}
else if(i==23){constw(Wt2,WCV[0]);const u32*ws[5]={W[i-16],s0,WS[0],Wt2,s1};addm_fb(W[i],ws,5,2);}
else{const u32*ws[4]={W[i-16],s0,W[i-7],s1};addm_fb(W[i],ws,4,-1);}for(int b=0;b<32;b++)WS[i&15][b]=X2[b];WCV[i&15]=last_cv;}
static void trace(void){nn=1+nin;ncse=0;ahi=0;rn=0;for(int k=0;k<1024;k++)cse_k[k]=0;for(int k=0;k<16;k++)WCV[k]=0;
for(int k=0;k<8;k++)for(int b=0;b<32;b++)Y[k][b]=inp(32*(7-k)+b);for(int i=0;i<16;i++)wmsg(i,W[i]);for(int i=0;i<10;i++)for(int j=0;j<32;j++)V[i][j]=ZERO;
for(int j=0;j<32;j++)V[0][j]=V[4][j]=Y[0][j];constw(V[7],0u-K[9]);constw(V[9],0u-K[9]);for(int i=9;i<RND;i++){if(i>=16){if(i==19){wstep(19);wstep(21);
sigma(s0,W[8],7,18,3,1);sigma(s1,W[21],17,19,10,1);add3(s0,WS[0],s1,WS[7],2);WCV[7]=4u-K[23];}else if(i==23){for(int b=0;b<32;b++)W[23][b]=WS[7][b];}else if(i!=21&&i!=32){wstep(i);if(i==31)wstep(32);}}if(i<RND-6){
if(i>=10&&i<16)rnd(Y[i-8],0,0,0);else if(i==23){constw(Wt,4u);rnd(Wt,W[23],WS[7],WCV[7]);constw(KW,WCV[7]);add(WS[7],KW,W[23]);}else{constw(Wt,K[i]);rnd(Wt,W[i],WCV[i&15]?WS[i&15]:0,WCV[i&15]);}}}
enum{T5,E5,QQ,T4,E4,T3,E3,T2,E2,XX,YY};u32(*B_)[32]=TB;
constw(Wt,K[RND-6]-1u);t1hg(B_[T5],V[4],V[5],V[6],V[7],V[9],Wt,W[RND-6],0,0,0);for(int j=0;j<32;j++)X2[j]=FG[j];addc(V[3],B_[T5],B_[E5],ONE);
for(int j=0;j<32;j++){u32 ab=XOR(V[0][j],V[1][j]);mj[j]=((0x74a40866u>>j)&1u)?OR(ab^1u,V[2][j]):AND(ab,V[2][j]);}addc(B_[T5],mj,B_[QQ],ONE);
constw(Wt,K[RND-5]);t1hg(B_[T4],B_[E5],V[4],V[5],V[6],X2,Wt,W[RND-5],0,0,0);add(V[2],B_[T4],B_[E4]);
sigma(SG,B_[E4],6,11,25,0);ch3(B_[E3],W[RND-4],V[1],SG,V[5],B_[E4],B_[E5],V[4],K[RND-4]-2u);
sigma(SG,B_[E3],6,11,25,0);ch3(B_[E2],W[RND-3],V[0],SG,V[4],B_[E3],B_[E4],B_[E5],K[RND-3]-2u);sigma(s1,W[RND-4],17,19,10,1);
for(int j=0;j<32;j++)TT[j]=((0x46eb57e6u>>j)&1u)?OR(B_[E2][j],B_[E4][j]):AND(B_[E2][j]^1u,B_[E4][j]);
{const u32*ws[4]={W[RND-2],s1,B_[E5],TT};addm(B_[XX],ws,4);}sigma(s1,W[RND-3],17,19,10,1);
{const u32*ws[3]={W[RND-1],s1,B_[E4]};addm(B_[YY],ws,3);}{const u32*bw[8]={B_[E3],B_[E2],V[1],V[0],B_[QQ],B_[T4],B_[XX],B_[YY]};
for(int w=0;w<8;w++)for(int j=0;j<32;j++)outp(32*w+j,bw[PERM[w]][j]);}if(ahi!=56)err=19;}
static void sortent(void){
nE=0;
for(u32 i=0;i<nO;i++)if(onode[i]){
u32 t=nE++;
while(t&&oid[t-1]>onode[i]){oid[t]=oid[t-1];oix[t]=oix[t-1];t--;}
oid[t]=onode[i];oix[t]=i;
}
}
__attribute__((export_name("info_ptr")))u32 info_ptr(void){return (u32)(unsigned long)&info;}
__attribute__((export_name("code_ptr")))u32 code_ptr(void){return (u32)(unsigned long)code;}
__attribute__((export_name("run")))int run(void){
info.sz_code=sizeof code;info.sz_counters=sizeof counters;info.sz_uses=sizeof uses;
info.sz_state=28928;
info.sz_choices=sizeof AH;info.sz_constants=sizeof IV+sizeof K+sizeof PW+sizeof PERM+sizeof UCD;
err=0;calls=0;kk=0;nmov=0;n0=0;n1=0;n2=0;nin=256;nO=256;co=0;
for(u32 i=0;i<32;i++)info.q[i]=0;
for(u32 m=0;m<NMAX;m++)uses[m]=0;
pass=0;trace();
if(nn>NMAX){err=1;return (int)err;}
info.nodes=nn;
sortent();
for(u32 e=0;e<nE;e++)uses[oid[e]]++;
pass=1;
for(u32 w=0;w<32;w++){fb[w]=0;pb[w]=0;}
for(u32 r=0;r<898;r++)if(r<256||r>=512)release(r);
for(u32 i=0;i<nO;i++)if(onode[i]){u32 t=tgt(i);pb[t>>5]|=1u<<(t&31);}
while(co<nE&&oid[co]<=nin){oreg[oix[co]]=IR(oid[co]-1);co++;}
for(u32 n=1;n<=nin;n++)if(!uses[n])release(IR(n-1));
trace();
{u32 nt=0;
for(u32 i=0;i<nO;i++)if(onode[i]&&oreg[i]!=tgt(i)){mvi[nt]=i;mvs[nt]=oreg[i];nt++;}
while(nt){
u32 k=nt;
for(u32 m=0;m<nt&&k==nt;m++){u32 hit=0;for(u32 n2=0;n2<nt;n2++)if(mvs[n2]==tgt(mvi[m]))hit=1;if(!hit)k=m;}
if(k==nt){
u32 s=mvs[0],tmp=take(-1,0,0);
emit('M',tmp,s,0);nmov++;
for(u32 n2=0;n2<nt;n2++)if(mvs[n2]==s)mvs[n2]=tmp;
continue;
}
u32 i=mvi[k],s=mvs[k];
for(u32 n2=k;n2+1<nt;n2++){mvi[n2]=mvi[n2+1];mvs[n2]=mvs[n2+1];}
nt--;
emit('M',tgt(i),s,0);nmov++;
}
}
for(u32 i=0;i<nO;i++)if(onode[i]&&oneg[i]){u32 b=32*(7-(i>>5))+(i&31);info.q[b>>3]|=(u8)(1u<<(b&7));}
for(u32 i=0;i<nO;i++)if(!onode[i])emit('S',tgt(i),oneg[i]?1:0,0);
info.calls=calls;info.ninst=kk;info.err=err;info.moves=nmov;
info.xors=n0;info.ands=n1;info.ors=n2;
{u32 top=0;
for(u32 k=0;k<kk;k++){
u32 w=code[k][0]|(u32)code[k][1]<<8|(u32)code[k][2]<<16|(u32)code[k][3]<<24,d=(w>>2)&1023u,a=(w>>12)&1023u,b=(w>>22)&1023u,m=d>a?d:a;m=m>b?m:b;
if(m+1>top)top=m+1;
}
info.nreg=top;}
return (int)err;
}
