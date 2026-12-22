import sys;import json;import hashlib;from fractions import Fraction;from math import isqrt,log,log2,log1p,exp,comb;M32=0xFFFFFFFF;ROUNDS=40;UNIT=2896;LANES,ALL=256,(1<<256)-1;IV=(1779033703, 3144134277, 1013904242, 2773480762, 1359893119, 2600822924, 528734635, 1541459225);K=(1116352408, 1899447441, 3049323471, 3921009573, 961987163, 1508970993, 2453635748, 2870763221, 3624381080, 310598401, 607225278, 1426881987, 1925078388, 2162078206, 2614888103, 3248222580, 3835390401, 4022224774, 264347078, 604807628, 770255983, 1249150122, 1555081692, 1996064986, 2554220882, 2821834349, 2952996808, 3210313671, 3336571891, 3584528711, 113926993, 338241895, 666307205, 773529912, 1294757372, 1396182291, 1695183700, 1986661051, 2177026350, 2456956037);PERM=(6, 1, 7, 0, 5, 4, 2, 3);PREFIX_WORDS=(1047734300, 1965919954, 2904158193, 1917910251, 3557381154, 1157477657, 1139944539, 3637947076);UCD=(0, 0, 751085856, 849970208, 44728352, 0, 145391648, 0, 682262560, 950683168, 313163808, 0, 581534752, 1019521312, 783304258, 984630850, 145326112, 0, 750823712, 849969184, 581600288, 1020045600, 617178240, 1037068613, 80307328, 0, 751610144, 850035744, 581533728, 1019259168, 682197024, 950625824, 44728352, 0, 682247712, 950698016, 716195394, 1051739714, 751085856, 849970208, 581534752, 1019521312, 0, 0, 413827104, 0, 313163808, 0, 581600288, 1020045600, 348742784, 0, 682190368, 950632480, 750823712, 849969184, 581533728, 1019259168, 413761568, 0, 768633157, 885613696, 751610144, 850035744, 0, 644523616, 107652448, 64006688, 600877600, 178946080, 715752480, 716195394, 64006432, 683714848, 715818016, 600877412, 64006500, 684501280, 644457856, 600877344, 178946080, 600877600, 716195394, 683976992, 644523616, 0, 64006688, 107652448, 715818016, 64006500, 600877344, 644457856, 715751456, 64006432, 634226721, 684501280);PAD2=bytes([128])+bytes(55)+(512).to_bytes(8,"big")
def _ror(v,k):return((v>>k)|(v<<(32-k)))&M32
def words_of(x):return[(x>>(32*(7-i)))&M32 for i in range(8)]
def int_of(w):return sum(w[i]<<(32*(7-i))for i in range(8))
def _SIG0(a):return _ror(a,2)^_ror(a,13)^_ror(a,22)
def _SIG1(e):return _ror(e,6)^_ror(e,11)^_ror(e,25)
def _CH(e,f,g):return(e&f)^(~e&g)
def _MAJ(a,b,c):return(a&b)^(a&c)^(b&c)
def _exp40(ws):
	ws=list(ws)
	for i in range(16,ROUNDS):x,y=ws[i-15],ws[i-2];ws.append((ws[i-16]+(_ror(x,7)^_ror(x,18)^(x>>3))+ws[i-7]+(_ror(y,17)^_ror(y,19)^(y>>10)))&M32)
	return ws
TAILB=1;CIN=1;NTAIL=6 if TAILB else 4;QM,XM=0x74a40866,0x46eb57e6;PRE,VARBASE,TAILMAP,OFFSET=8,8,{},set(range(10,16))
def _build_ws(w,prefix=None):
	prefix=PREFIX_WORDS if prefix is None else prefix;ws=list(prefix[:PRE])+[0]*(16-PRE)
	for k in range(8):ws[VARBASE+k]=(w[k]-(K[VARBASE+k]if VARBASE+k in OFFSET else 0))&M32
	for pos,v in TAILMAP.items():ws[pos]=v
	return ws
def enc_invert(enc):
	r,bw=ROUNDS,[0]*8
	for k in range(8):bw[PERM[k]]=enc[k]
	e3,e2,a7,a6,Q,T4,X,Y=bw;a5=(Q+(a6&a7&~QM)-(~a6&~a7&QM)+_SIG0(a6))&M32;a4=(T4+_SIG0(a5)+_MAJ(a5,a6,a7))&M32;a3=(e3-a7+_SIG0(a4)+_MAJ(a4,a5,a6))&M32;a2=(e2-a6+_SIG0(a3)+_MAJ(a3,a4,a5))&M32;t1=(X+(e2&e3&~XM)-(e2&~e3&XM)+_SIG1(e2)+K[r-2])&M32;e1=(a5+t1)&M32;a1=(t1+_SIG0(a2)+_MAJ(a2,a3,a4))&M32;t0=(Y+_SIG1(e1)+_CH(e1,e2,e3)+K[r-1])&M32;return[(t0+_SIG0(a1)+_MAJ(a1,a2,a3))&M32,a1,a2,a3,(a4+t0)&M32,e1,e2,e3]
PAD2W=tuple(int.from_bytes(PAD2[4*i:4*i+4],"big")for i in range(16));_KW2=tuple((K[i]+w)&M32 for i,w in enumerate(_exp40(PAD2W)))
RP,RMASK=128,M32|(M32<<128);WM,KM=0,ROUNDS-10
def _rep(v):return v|(v<<RP)
_REC=[]
def rec():
	if not _REC:_REC.append(RecProg())
	return _REC[0]
def packed_f(xs,n,qw=None):q=sum(qw[i]<<(32*i)for i in range(8))if qw else 0;return[(v^q)&((1<<n)-1)for v in rec().f(xs)]
def packed_ops(qw=None):return rec().ops
ZERO,ONE=(0,0),(0,1);_ADD_HINTS=(0,)*56;pass;pass;pass;pass;pass
class Gen:
	def __init__(self,n):
		self.n,self.nodes,self.calls=n,[("c",)],0;self.ahi=0;self.inputs,self.cse=[],{}
		for j in range(n):self.nodes.append(("v",j));self.inputs.append((len(self.nodes)-1,0))
	def mk(self,op,a,b):
		self.calls+=1
		if a>b:a,b=b,a
		k=self.cse.get((op,a,b))
		if k is None:self.nodes.append((op,a,b));k=self.cse[(op,a,b)]=len(self.nodes)-1
		return k
	def mk_d(self,a,b):
		self.calls+=1;k=self.cse.get(("d",a,b))
		if k is None:self.nodes.append(("d",a,b));k=self.cse[("d",a,b)]=len(self.nodes)-1
		return k
	def _gate(self,node):
		if node<=self.n or node<len(self.nodes)-8:return None
		g=self.nodes[node];return g if g[0]in("x","a","o","d")else None
	def XOR(self,x,y):
		self.calls+=1
		if x[0]==0:return(y[0],y[1]^x[1])
		if y[0]==0:return(x[0],x[1]^y[1])
		if x[0]==y[0]:return(0,x[1]^y[1])
		gx,gy=self._gate(x[0]),self._gate(y[0]);inv=x[1]^y[1]
		if gx and gx[0]=="x"and y[0]in gx[1:]:return(gx[2]if gx[1]==y[0]else gx[1],inv)
		if gy and gy[0]=="x"and x[0]in gy[1:]:return(gy[2]if gy[1]==x[0]else gy[1],inv)
		if gx and gy and gx[0]==gy[0]=="x":
			common=set(gx[1:])&set(gy[1:])
			if common:c=next(iter(common));left=gx[2]if gx[1]==c else gx[1];right=gy[2]if gy[1]==c else gy[1];r=self.XOR((left,0),(right,0));return(r[0],r[1]^inv)
		return(self.mk("x",x[0],y[0]),x[1]^y[1])
	def AND(self,x,y):
		self.calls+=1
		if x[0]==0:return ZERO if x[1]==0 else y
		if y[0]==0:return ZERO if y[1]==0 else x
		if x[0]==y[0]:return x if x[1]==y[1]else ZERO
		if x[1]==0 and y[1]==0:return(self.mk("a",x[0],y[0]),0)
		if x[1]==1 and y[1]==1:return(self.mk("o",x[0],y[0]),1)
		p,q=(x,y)if x[1]==0 else(y,x);return(self.mk_d(p[0],q[0]),0)
	def fa(self,a,b,c):
		ops=(a,b,c);cs=[t for t in ops if t[0]==0];vs=[t for t in ops if t[0]!=0];k=0
		for t in cs:k^=t[1]
		if len(vs)==3:
			for pi in range(3):
				o=[vs[j]for j in range(3)if j!=pi]
				if o[0][1]==o[1][1]:p,x,y=vs[pi],o[0],o[1];break
			u=self.XOR(x,p);return self.XOR(u,y),self.XOR(self.AND(u,self.XOR(y,p)),p)
		if len(vs)==2:
			x,y=vs;t=self.XOR(x,y);s=(t[0],t[1]^k)
			if x[1]==y[1]:
				if k==0:return s,self.AND(x,y)
				cr=self.AND((x[0],x[1]^1),(y[0],y[1]^1));return s,(cr[0],cr[1]^1)
			nt=(t[0],t[1]^1);xx=x if x[1]==nt[1]else y
			if k==0:return s,self.AND(xx,nt)
			xx=x if x[1]==t[1]else y;cr=self.AND((xx[0],xx[1]^1),(t[0],t[1]^1));return s,(cr[0],cr[1]^1)
		if len(vs)==1:x=vs[0];k1,k2=cs[0][1],cs[1][1];return(x[0],x[1]^k),(ONE if k1==k2==1 else ZERO if k1==k2==0 else x)
		kk=cs[0][1]+cs[1][1]+cs[2][1];return(ZERO if kk%2==0 else ONE),(ONE if kk>=2 else ZERO)
	def add(self,A,B,cin=ZERO):
		s,c=[],cin
		for i in range(32):
			if i==31:s.append(self.XOR(self.XOR(A[i],B[i]),c))
			else:si,c=self.fa(A[i],B[i],c);s.append(si)
		return s
	def OR(self,x,y):r=self.AND((x[0],x[1]^1),(y[0],y[1]^1));return(r[0],r[1]^1)
	def _col(self,t,u,U,oU,rev=False):
		X,A,O,pt=self.XOR,self.AND,self.OR,U[1]^u[1]
		if t[0][1]==t[1][1]==t[2][1]:(x,y,z),tm=t,(1 if t[0][1]==pt else 2)
		else:
			for zi in((2,1,0)if rev else(0,1,2)):
				if t[zi][1]==pt:r0,r1=[t[j]for j in range(3)if j!=zi];(x,y,z),tm=((r1,r0,t[zi]),0)if r0[1]!=u[1]else((r0,r1,t[zi]),0)if r1[1]!=u[1]else((r0,t[zi],r1),1);break
		if tm==1:w=X(y,U);n8=X(z,w);s=X(x,n8);n6=O(U,X(y,u));return s,(ZERO if oU else X(n6,w)),X(n6,A(n8,X(x,w)))
		if tm==2:w5=X(x,y);w6=X(z,w5);s=X(U,w6);w9=X(u,w6);w10=O(U,(w9[0],w9[1]^1));w11=O(w5,X(x,z));return s,(ZERO if oU else X(w6,(w10[0],w10[1]^1))),X(w10,(w11[0],w11[1]^1))
		n5=X(z,U);n9=X(x,n5);s=X(y,n9);n6=X(x,y);n8=O(U,X(z,u));n11=A((n6[0],n6[1]^1),n9);return s,(ZERO if oU else X(n5,n11)),X(n8,n11)
	def add3(self,A,B,C,cin=0,d0=None,h0=None,u0=None):
		s=[None]*32
		if h0 is not None:
			sw0,u=self.fa(B[0],C[0],ONE if cin else ZERO);s[0]=self.XOR(u0,sw0);w=self.XOR(h0,sw0)
			if u0[0]and w[0]and u0[0]!=w[0]and u0[1]!=w[1]:cm=self.XOR(self.AND((u0[0],u0[1]^1),w),sw0)
			else:cm=self.XOR(self.AND(u0,w),h0)
			U=self.XOR(u,cm)
		elif cin==0:
			s[0],U=self.fa(A[0],B[0],C[0])
			if d0 is not None:s[0],u=self.fa(s[0],d0,ZERO);U=self.XOR(U,u)
			else:u=ZERO
		elif cin==2:s[0],c0=self.fa(A[0],B[0],C[0]);u,U=ONE,(c0[0],c0[1]^1)
		else:
			ops=(A[0],B[0],C[0])
			for pi in range(3):
				o=[ops[j]for j in range(3)if j!=pi]
				if o[0][1]==o[1][1]:p,x,y=ops[pi],o[0],o[1];break
			u0=self.XOR(x,p);s[0]=self.XOR(u0,(y[0],y[1]^1));u,U=p,self.OR(u0,self.XOR(y,p))
		for i in range(1,31):s[i],u,U=self._col((A[i],B[i],C[i]),u,U,i==30)
		s[31]=self.XOR(self.XOR(self.XOR(A[31],B[31]),C[31]),U);return s
	def add2c(self,A,B,cv):
		cin=1 if _tz((cv-1)&M32)>_tz(cv)else 0;cv2=(cv-cin)&M32
		if not cv2:return self.add(A,B,ONE if cin else ZERO)
		k,s,c=_tz(cv2),[None]*32,ONE if cin else ZERO
		for i in range(k):s[i],c=self.fa(A[i],B[i],c)
		if k==31:s[31]=self.XOR(self.XOR(A[31],B[31]),(c[0],c[1]^1));return s
		u0=self.XOR(A[k],c);s[k]=self.XOR(u0,(B[k][0],B[k][1]^1));u,U,C=c,self.OR(u0,self.XOR(B[k],c)),_constw(cv2)
		for i in range(k+1,30):s[i],u,U=self._col((C[i],A[i],B[i]),u,U,False,True)
		if k<30:
			a,b,uu,UU=A[30],B[30],u,U
			if(cv2>>30)&1:g0=self.XOR(a,b);g1=self.XOR(a,uu);g2=self.AND((UU[0],UU[1]^1),(g1[0],g1[1]^1));g3=self.XOR(UU,g0);g4=self.AND(b,g3);g5=self.XOR(g2,g4);s[30],U=(g3[0],g3[1]^1),(g5[0],g5[1]^1)
			else:g0=self.XOR(a,UU);g1=self.XOR(b,g0);g2=self.XOR(uu,g0);g3=self.AND((b[0],b[1]^1),g1);g4=self.AND((UU[0],UU[1]^1),(g2[0],g2[1]^1));g5=self.XOR(g3,g4);s[30],U=g1,(g5[0],g5[1]^1)
		s[31]=self.XOR(self.XOR(self.XOR(A[31],B[31]),C[31]),U);return s
	def _baseline(self,cv,vs,force_bb=None,call_id=None):
		if len(vs)==2 and cv and force_bb is None:
			if call_id in(20,23,24,27):return self.add2c(vs[0],vs[1],cv)
			if call_id in(16,18,22):
				rem=((-K[17])&M32)if call_id==18 else((4-K[19])&M32)if call_id==22 else((6-PREFIX_WORDS[7]-K[23])&M32);s=self.add2c(vs[0],vs[1],(cv-rem)&M32);out=self.add(s,_constw(rem));sp=getattr(self,"split",None)
				if sp is not None:sp[tuple(out)]=(s,rem)
				return out
		bb=force_bb if force_bb is not None else(max(range(len(vs)),key=lambda k:(_tz((cv-k)&M32),-k))if CIN and cv else 0)
		if len(vs)==4 and bb==0 and not cv:A,B,D,C=vs;s=self.add3(A,B,C,0,D[0]);return self.add(s,[ZERO]+D[1:])
		used_b=0
		while len(vs)>2:c3=min(bb-used_b,2);used_b+=c3;vs=[self.add3(*vs[:3],c3)]+vs[3:]
		s=vs[0]
		for w in vs[1:]:c1=1 if used_b<bb else 0;used_b+=c1;s=self.add(s,w,ONE if c1 else ZERO)
		cv=(cv-used_b)&M32
		if cv:
			out=self.add(s,_constw(cv));sp=getattr(self,"split",None)
			if sp is not None:sp[tuple(out)]=(s,cv)
			return out
		return s
	def _choice(self,op,mask):
		pick=[op[i]for i in range(len(op))if(mask>>i)&1];rest=[op[i]for i in range(len(op))if not((mask>>i)&1)];first=self.add3(*pick)
		if not rest:return first
		if len(rest)==1:return self.add(first,rest[0])
		if len(rest)==2:return self.add3(first,*rest)
		raise AssertionError("unsupported selector arity")
	def addm(self,*ws,force_bb=None):
		cv,vs=0,[]
		for w in ws:
			if all(x[0]==0 for x in w):cv+=sum(x[1]<<i for i,x in enumerate(w))
			else:vs.append(w)
		cv&=M32
		if not vs:return _constw(cv)
		call_id=self.ahi;self.ahi+=1;hint=_ADD_HINTS[call_id]
		if hint and force_bb is None:op=list(vs)+([_constw(cv)]if cv else[]);assert hint<(1<<len(op))and hint.bit_count()==3;return self._choice(op,hint)
		return self._baseline(cv,list(vs),force_bb,call_id)
	def xorw(self,A,B):return[self.XOR(a,b)for a,b in zip(A,B)]
def _tz(v):return 32 if v==0 else(v&-v).bit_length()-1
def _constw(v):return[ONE if(v>>i)&1 else ZERO for i in range(32)]
def _sigma(g,A,r1,r2,r3,shift):
	out=[]
	for j in range(32):t=g.XOR(A[(j+r1)%32],A[(j+r2)%32]);out.append(g.XOR(t,(A[j+r3]if j+r3<32 else ZERO)if shift else A[(j+r3)%32]))
	return out
def _add_u(g,A,u,c1=0,ch1=None):
	s=[None]
	if ch1 is not None:s1,c=g.fa(A[1],ch1,ONE if c1 else ZERO);s.append(s1)
	elif c1:s.append((u[1][0],u[1][1]^1));c=g.OR(A[1],u[1])
	else:s.append(u[1]);c=g.AND(A[1],(u[1][0],u[1][1]^1))
	for i in range(2,31):
		s.append(g.XOR(u[i],c));w=g.XOR(A[i],c)
		if u[i][0]and w[0]and u[i][0]!=w[0]and u[i][1]!=w[1]:c=g.XOR(g.AND((u[i][0],u[i][1]^1),w),c)
		else:c=g.XOR(g.AND(u[i],w),A[i])
	s.append(g.XOR(u[31],c));return s
def _col_uc_b2(g,h_w,u_in,ucs,Ucs,cb,oU):
	X,A=g.XOR,g.AND;IV=lambda t:(t[0],t[1]^1)
	if oU:
		if cb==0:g0=A(IV(h_w),IV(u_in));g1=X(u_in,ucs);g2=A(IV(Ucs),g1);g3=X(u_in,Ucs);return g3,ZERO,IV(X(g0,g2))
		else:g0=A(h_w,IV(u_in));g1=X(u_in,ucs);g2=X(u_in,Ucs);g3=A(IV(Ucs),IV(g1));return IV(g2),ZERO,IV(X(g0,g3))
	else:
		if cb==0:g0=X(u_in,Ucs);g1=X(h_w,Ucs);g2=A(ucs,IV(Ucs));g3=A(IV(u_in),g1);return g0,g2,X(g3,X(Ucs,g2))
		else:g0=A(ucs,IV(Ucs));g1=X(h_w,Ucs);g2=A(IV(u_in),IV(g1));return IV(X(u_in,Ucs)),X(Ucs,g0),IV(X(g0,g2))
def _adduc(g,A,u,cv,c1=0,ch1=None):
	if not cv:return _add_u(g,A,u,c1,ch1),0
	k=_tz(cv)
	if k<=1 or k>=31:return _add_u(g,A,u,c1,ch1),cv
	out=[None]*32
	if ch1 is not None:out[1],c=g.fa(A[1],ch1,ONE if c1 else ZERO)
	elif c1:out[1],c=(u[1][0],u[1][1]^1),g.OR(A[1],u[1])
	else:out[1],c=u[1],g.AND(A[1],(u[1][0],u[1][1]^1))
	for i in range(2,k):out[i]=g.XOR(u[i],c);w=g.XOR(A[i],c);c=g.XOR(g.AND(u[i],w),A[i])
	s0=g.XOR(u[k],c);out[k]=(s0[0],s0[1]^1);Ucs=g.OR(u[k],g.XOR(A[k],c));ucs=A[k]if k<30 else ZERO
	for i in range(k+1,31):out[i],ucs,Ucs=_col_uc_b2(g,A[i],u[i],ucs,Ucs,(cv>>i)&1,i==30)
	s31=g.XOR(u[31],Ucs);out[31]=(s31[0],s31[1]^((cv>>31)&1));return out,0
def _t1hg(g,e,f,gg,h,hg,Wd,d=None):
	sp=getattr(g,"split",{});fg=[g.XOR(f[j],gg[j])for j in range(32)];has_h=any(x[0]!=0 for x in h);ch1=g.XOR(f[1],g.AND((e[1][0],e[1][1]^1),fg[1]))if(has_h and e[1][0]and fg[1][0]and e[1][1]!=fg[1][1])else None;tt=[None if(j==1 and ch1 is not None)else g.AND(e[j],fg[j])for j in range(32)];u=[None if(j==1 and ch1 is not None)else g.XOR(hg[j],tt[j])for j in range(32)];S1=_sigma(g,e,6,11,25,False);cv,vs=0,[S1]
	for w in Wd:
		if all(x[0]==0 for x in w):cv+=sum(x[1]<<i for i,x in enumerate(w))
		else:vs.append(w)
	cv&=M32;has_d=d is not None and any(x[0]!=0 for x in d)
	if has_h and len(vs)==2:
		if not cv:t=_add_u(g,h,u,0,ch1);return g.add3(t,vs[0],vs[1],0,None,h[0],u[0]),fg,0
		pref1=None if ch1 is not None else(1 if(h[1][0]and u[1][0]and h[1][1]==u[1][1])else 0);cands=[(vs[1],cv)]
		if tuple(vs[1])in sp:s_raw,cv_rem=sp[tuple(vs[1])];cands.append((s_raw,(cv+cv_rem)&M32))
		best=None
		for w_cand,cv_cand in cands:
			for c0 in(0,1):
				for c1 in(0,1):
					for d_ in((0,1)if has_d else(0,)):
						tot=c0+2*c1+d_;b1=1 if(pref1 is None or c1==pref1)else 0;score=(2*_tz((cv_cand-tot)&M32)+b1,-tot,-d_)
						if best is None or score>best[0]:best=(score,c0,c1,d_,w_cand,cv_cand)
		_,c0,c1,delta,w_best,cv_best=best;cv2=(cv_best-c0-2*c1-delta)&M32;t,rem=_adduc(g,h,u,cv2,c1,ch1);s=g.add3(t,vs[0],w_best,c0,None,h[0],u[0]);return(g.add(s,_constw(rem))if rem else s),fg,delta
	return g.addm(u,S1,*Wd),fg,0
def _rnd2(g,st,Wd):
	a,b,c,d,e,f,gg,h,prev,hg=st;t1,fg,delta=_t1hg(g,e,f,gg,h,hg,Wd,d);S0=_sigma(g,a,2,13,22,False);ab,mj=[],[]
	for j in range(32):
		ab.append(g.XOR(a[j],b[j]))
		if c[j]==ZERO:mj.append(g.AND(a[j],b[j]))
		elif ab[j][0]and prev[j][0]and ab[j][0]!=prev[j][0]and ab[j][1]!=prev[j][1]:mj.append(g.XOR(g.AND((ab[j][0],ab[j][1]^1),prev[j]),c[j]))
		else:mj.append(g.XOR(g.AND(ab[j],prev[j]),b[j]))
	ne=g.add(d,t1,ONE if delta else ZERO);na=g.add3(t1,S0,mj,delta)if delta else g.addm(t1,S0,mj);return(na,a,b,c,ne,e,f,gg,ab,fg)
def _ch3(g,cs,B,e,f,gg,hg,kv):
	X,AN,OR=g.XOR,g.AND,g.OR;IV=lambda t:(t[0],t[1]^1);fg=[X(f[j],gg[j])for j in range(32)];s,R1,R2,u,U=[None]*32,[None]*32,[None]*32,ONE,ZERO
	for i in range(32):
		z,R1[i],R2[i],x,oU=cs[0][i],cs[1][i],cs[2][i],B[i],(i==30);w5=X(hg[i],AN(e[i],fg[i]))
		if i==0:u0=X(z,x);s[0]=X(z,w5);U=IV(X(AN(u0,w5),x))
		elif i==31:s[31]=X(X(z,w5),U)
		elif oU:g0=X(z,U);g1=X(w5,g0);g2=X(x,g1);g3=X(u,g0);g4=AN(IV(U),IV(g3));g5=AN(IV(w5),g2);s[30],u,U=g1,ZERO,IV(X(g4,g5))
		else:w6=X(z,w5);s[i]=X(U,w6);w11=OR(w5,X(x,z));w9=X(u,w6);w10=OR(U,IV(w9));u=X(w6,IV(w10));U=X(w10,IV(w11))
	return g.addm(s,R1,R2,_constw(kv)),fg
MAX_NODES=43451;MAX_RECORDS=43194;CSE_PROBE_LIMIT=8;XOR_DEPTH_LIMIT=64;CALL_LIMIT=1<<20
class BGen(Gen):
	def __init__(self,n,run,pas):self.n,self.run,self.pas,self.calls,self.xd,self.xpeak=n,run,pas,0,0,0;self.ahi=0;self.inputs=[(j+1,0)for j in range(n)];self.nn,self.rn,self.ncse,self.max_probe=n+1,0,0,0;self.recent,self.cse_k,self.cse_v=[None]*8,[0]*1024,[None]*1024
	def XOR(self,x,y):
		if self.calls+1>CALL_LIMIT:self.run.err=21;return ZERO
		self.xd+=1
		if self.xd>XOR_DEPTH_LIMIT:self.run.err=20;self.xd-=1;return ZERO
		if self.xd>self.xpeak:self.xpeak=self.xd
		z=super().XOR(x,y);self.xd-=1;return z
	def AND(self,x,y):
		if self.calls+1>CALL_LIMIT:self.run.err=21;return ZERO
		return super().AND(x,y)
	def _gate(self,node):
		for d in range(min(8,self.rn)):
			r=self.recent[(self.rn-1-d)&7]
			if r[3]==node:return r[:3]
		return None
	def _new(self,op,a,b):
		k,self.nn=self.nn,self.nn+1
		if k>=MAX_NODES:self.run.err=1;return 0
		if self.pas==0:
			if self.run.uses[a]==255 or self.run.uses[b]==255:self.run.err=6
			self.run.uses[a]+=1;self.run.uses[b]+=1
		else:self.run.alloc(op,k,a,b)
		return k
	def mk_d(self,x,y):return self.mk("d",x,y)
	def mk(self,op,x,y):
		self.calls+=1
		if self.calls>CALL_LIMIT:self.run.err=21;return 0
		if op!="d"and x>y:x,y=y,x
		a,b=x,y
		if a<=256 and b<=256:
			key=({"x":0,"a":1,"o":2,"d":3}[op])|(a<<2)|(b<<11);p=((key*2654435761)&M32)>>22;probes=1
			while self.cse_k[p]:
				if self.cse_k[p]==key:self.max_probe=max(self.max_probe,probes);return self.cse_v[p]
				p=(p+1)&1023;probes+=1
				if probes>CSE_PROBE_LIMIT:self.run.err=16;return 0
			self.max_probe=max(self.max_probe,probes);self.ncse+=1
			if self.ncse>900:self.run.err=10
			s=self._new(op,a,b);self.cse_k[p],self.cse_v[p]=key,s
		else:
			for d in range(min(8,self.rn)):
				r=self.recent[(self.rn-1-d)&7]
				if r[:3]==(op,a,b):return r[3]
			s=self._new(op,a,b)
		self.recent[self.rn&7]=(op,a,b,s);self.rn+=1;return s
class BoundedEmitter:
	def __init__(self):self.uses,self.err,self.records=[0]*MAX_NODES,0,[]
	def emit(self,op,d,a,b):
		if len(self.records)>=MAX_RECORDS or max(d,a,b)>=1024:self.err=5;return
		self.records.append((op,d,a,b))
	def take(self,prefer=None,p=0):
		if prefer is not None and self.free>>prefer&1:r=prefer
		else:
			m=self.free&~p or self.free&~((1<<512)-(1<<448))or self.free&~((1<<480)-(1<<448))or self.free
			if not m:self.err=8;return 0
			r=(m&-m).bit_length()-1
		self.free&=~(1<<r);return r
	def alloc(self,op,k,x,y):
		self.uses[x]-=1;self.uses[y]-=1;dx,dy=self.uses[x]==0,self.uses[y]==0;want=256+self.order[self.co][1]if self.co<len(self.order)and self.order[self.co][0]==k else None;M8,M14=(1<<288)-(1<<256),(1<<480)-(1<<448);borrow=~((self.pend if k<self.f0-260 else self.pend&~M14)&~M8)if self.uses[k]<=3 and k<self.f1-260 and want is None else self.pend;dst=None
		if want is not None:
			if self.free>>want&1:dst=self.take(want)
			elif dx and self.reg[x]==want:dst=want
			elif dy and self.reg[y]==want:dst=want
		if dst is None:
			if dx and(not(borrow>>self.reg[x]&1)or self.reg[x]==want):dst=self.reg[x]
			elif dy and(not(borrow>>self.reg[y]&1)or self.reg[y]==want):dst=self.reg[y]
		if dx and self.reg[x]!=dst:self.free|=1<<self.reg[x]
		if dy and self.reg[y]!=dst:self.free|=1<<self.reg[y]
		if dst is None:dst=self.take(p=borrow)
		if dst==want:self.pend&=~(1<<dst)
		self.emit({"x":1,"a":2,"o":3,"d":4}[op],dst,self.reg[x],self.reg[y]);self.reg[k]=dst
		while self.co<len(self.order)and self.order[self.co][0]==k:self.oreg[self.order[self.co][1]]=dst;self.co+=1
		if not self.uses[k]:self.err=9;self.free|=1<<dst
	def run(self):
		g0,out0=_net_u(lambda n:BGen(n,self,0));nodes,self.calls=g0.nn,g0.calls;self.onode=[x[0]for x in out0];self.oneg=[x[1]for x in out0];self.order=sorted((n,i)for i,n in enumerate(self.onode)if n)
		for n,_ in self.order:self.uses[n]+=1
		self.f0,self.f1=self.order[0][0],self.order[32][0];self.free=sum(1<<r for r in range(REGISTERS)if r<256 or r>=512);self.pend=sum(1<<(256+i)for i,n in enumerate(self.onode)if n);self.reg={n:INREG(n-1)for n in range(1,257)};self.oreg,self.co=[0]*256,0
		while self.co<len(self.order)and self.order[self.co][0]<=256:n,i=self.order[self.co];self.oreg[i]=INREG(n-1);self.co+=1
		for n in range(1,257):
			if not self.uses[n]:self.free|=1<<INREG(n-1)
		g1,out1=_net_u(lambda n:BGen(n,self,1));self.calls+=g1.calls;self.max_probe=max(g0.max_probe,g1.max_probe);self.xpeak=max(g0.xpeak,g1.xpeak);assert out1==out0 and self.max_probe<=CSE_PROBE_LIMIT and self.xpeak<=XOR_DEPTH_LIMIT and self.calls<=CALL_LIMIT;work=[(i,self.oreg[i])for i,n in enumerate(self.onode)if n and self.oreg[i]!=256+i];moves=0
		while work:
			srcs=[s for _,s in work];k=next((k for k,(i,s)in enumerate(work)if 256+i not in srcs),None)
			if k is None:s,t=work[0][1],self.take();self.emit(5,t,s,0);moves+=1;work=[(i,t if r==s else r)for i,r in work]
			else:i,s=work.pop(k);self.emit(5,256+i,s,0);moves+=1
		for i,n in enumerate(self.onode):
			if not n:self.emit(6,256+i,self.oneg[i],0)
		top=max(max(r[1:4])if r[0]<=4 else max(r[1:3])if r[0]==5 else r[1]for r in self.records)+1;q=sum(self.oneg[i]<<(32*(7-i//32)+i%32)for i in range(256)if self.onode[i]);counts=[sum(r[0]==op for r in self.records)for op in(1,2,3,4)];info=(len(self.records),top,nodes,self.calls,moves,self.err,*counts,4*MAX_RECORDS,COUNTERS,MAX_NODES,GEN_STATE_BYTES,len(_ADD_HINTS),GEN_CONSTANT_BYTES);return info,q,self.records
def _encode_body(records):
	out=bytearray()
	for op,d,a,b in records:assert 1<=op<=4 and max(d,a,b)<1024;out+=((op-1)|(d<<2)|(a<<12)|(b<<22)).to_bytes(4,"little")
	return bytes(out)
def INREG(j):return 256+32*(7-j//32)+j%32
def assemble():info,q,records=BoundedEmitter().run();assert info[4:6]==(0,0);_QM[:]=[q];return[({1:"^",2:"&",3:"|",4:"d"}[op],d,a,b)for op,d,a,b in records],info[4],info[3]
class Prog:
	def __init__(self):self.recs,self.moves,self.calls=assemble();self.q,self.qint,self.pin=[0]*256,_QM[0],[0]*256;self.qwords=[(self.qint>>(32*i))&M32 for i in range(8)];self.instr=self.kernel=len(self.recs);self.nregs=max(max(r[1:4])for r in self.recs)+1;self.compile()
	def run(self,pc,end,regs):
		for op,d,a,b in self.recs[pc:end]:regs[d]=regs[a]^regs[b]if op=="^"else regs[a]&regs[b]if op=="&"else regs[a]|regs[b]if op=="|"else regs[a]&(regs[b]^ALL)
		return end-pc
	def compile(self):
		ns,fs={"ALL":ALL},[]
		for a in range(0,len(self.recs),4096):exec(compile("def c(r):\n"+"".join((" r[%d]=r[%d]&(r[%d]^ALL)\n"%(d,x,y)if o=="d"else" r[%d]=r[%d]%sr[%d]\n"%(d,x,o,y))for o,d,x,y in self.recs[a:a+4096]),"<p>","exec"),ns);fs.append(ns["c"])
		self.ns=ns;self.fast=lambda r:[c(r)for c in fs]
	def step(self,*planes):
		regs=[0]*REGISTERS
		for j,pl in enumerate(planes):regs[INREG(j)]=pl
		self.fast(regs);return[regs[INREG(j)]for j in range(len(planes))]
def _tmasks():
	res,s={},128
	while s:
		m=0
		for c in range(256):
			if not c&s:m|=1<<c
		res[s]=m;s>>=1
	return res
_TM=_tmasks()
def transpose(rows):
	R=list(rows)+[0]*(256-len(rows));s=128
	while s:
		m=_TM[s]
		for i in range(256):
			if not i&s:t=((R[i]>>s)^R[i+s])&m;R[i+s]^=t;R[i]^=t<<s
		s>>=1
	return R
def pack_lanes(xs,n,pin):T=transpose(xs);return[T[j]^(ALL if pin[j]else 0)for j in range(n)]
def lanes_of(planes,n,pin):T=transpose([planes[j]^(ALL if pin[j]else 0)for j in range(n)]);return T[:256]
def lane_value(planes,l,pin,n):
	x=0
	for j in range(n):x|=(((planes[j]>>l)&1)^pin[j])<<j
	return x
def set_lane(planes,l,x,pin,n):bit=1<<l;return[(planes[j]&~bit)|((((x>>j)&1)^pin[j])<<l)for j in range(n)]
LAMBDA=Fraction(497,1000);CUTLOSS=Fraction(15,100000);TAIL_AGES=1e-6;CMAX=7;CUT_HALT_ORDER=CMAX+1;P_MIN=0.390000001;GRAIN=10**21;STAGE1_PLANES=25;LOOP_OPS=3;HIT_OPS=2800;EVENT_OPS=3800;CUT_OPS=4200;SLICE_OPS=1300;RECOVER_EXTRA=76;INSTR_BYTES=5;BODY_BYTES=4;REC_RECORD_BYTES=5;GEN_INSTR_BYTES=36;HANDLER_CODE,SETUP_CODE,RECOVERY_CODE=1000,160,47;REGISTERS=898;REGFILE=REGISTERS*32;COUNTERS=16384;ARRAYS=(2*ROUNDS-16)*32;KEYB=48;SLOTB=KEYB;MEM_LIMIT=1<<20;ADVICE=128;KAPPA_256=12;WASM_RUN_OPERATORS=127111619;WASM_OPERATOR_FACTOR=2;WASM_EMITTER_INSTR=8897;GEN_STATE_ARRAYS=dict(recent=8*16,cse_k=1024*4,cse_v=1024*4,free=32*4,defer_map=32*4,W=40*32*4,WS=16*32*4,WCV=16*4,V=10*32*4,Y=8*32*4,word_scratch=14*32*4,X2_AM_A3=3*32*4,TB=11*32*4,tail_scratch=4*32*4,AW=8*4,output_arrays=6*256*4,output_polarities=256,info=15*4+32,scalars=17*4,alignment=128);GEN_CONSTANT_ARRAYS=dict(IV=8*4,K=40*4,PW=8*4,PERM=8*4,UCD=96*4);GEN_STATE_BYTES=sum(GEN_STATE_ARRAYS.values());GEN_CONSTANT_BYTES=sum(GEN_CONSTANT_ARRAYS.values());assert GEN_STATE_BYTES==28928 and GEN_CONSTANT_BYTES==640;GEN_SCRATCH=MAX_NODES+GEN_STATE_BYTES+len(_ADD_HINTS)+GEN_CONSTANT_BYTES+4096;SETUP_FIXED=256*3100+20000;OFFSET_SEARCH_EVALS=64+1+3*192+1000;SELECTOR_THREE_WORD_SITES=31;SELECTOR_FOUR_WORD_SITES=17;SELECTOR_ALTERNATIVES=SELECTOR_THREE_WORD_SITES+SELECTOR_FOUR_WORD_SITES*10+2;SELECTOR_SEARCH_EVALS=1+2*SELECTOR_ALTERNATIVES;SEARCH_EVAL_OPS=1<<48;OFFSET_SEARCH_OPS=OFFSET_SEARCH_EVALS*SEARCH_EVAL_OPS;SELECTOR_SEARCH_OPS=SELECTOR_SEARCH_EVALS*SEARCH_EVAL_OPS;SEARCH_IMAGE_INSTR=10_000;SEARCH_LOCAL_BYTES=65_536;OFFSET_SEARCH_PEAK=SEARCH_IMAGE_INSTR*GEN_INSTR_BYTES+GEN_SCRATCH+SEARCH_LOCAL_BYTES+48;SELECTOR_SEARCH_PEAK=SEARCH_IMAGE_INSTR*GEN_INSTR_BYTES+GEN_SCRATCH+SEARCH_LOCAL_BYTES+len(_ADD_HINTS);CFG={16:dict(s1=2,W=0,Tp=1,kappa=12,Sb=4),18:dict(s1=2,W=0,Tp=1,kappa=12,Sb=4),256:dict(s1=25,W=97,kappa=KAPPA_256,Sb=1<<48)}
def stage1_ops(pin,s1):
	npos=sum(1 for j in range(s1)if not pin[j]);nneg=s1-npos;ops=max(npos-1,0)+max(nneg-1,0)
	if nneg:ops+=2 if npos else 1
	return ops+1+2
def stage1(planes,s1,pin):
	nz=0;pos=[planes[j]for j in range(s1)if not pin[j]];neg=[planes[j]for j in range(s1)if pin[j]]
	if pos:
		acc=pos[0]
		for q in pos[1:]:acc|=q
		nz|=acc
	if neg:
		acc=neg[0]
		for q in neg[1:]:acc&=q
		nz|=acc^ALL
	return ALL^nz
def inflight_m(lanes=LANES,eps=TAIL_AGES):
	m=lanes
	while True:
		x=m/lanes
		if exp(-lanes*(x-1-log(x)))<=eps:return m
		m+=1
_INFL=[]
def _plan(n,Tp,kappa,tmax,Sb):
	c=CFG[n];s1,W=c["s1"],c["W"];N,D=1<<n,s1+W;L=Fraction(1<<D,Tp)
	if n==256:B=_b256(Tp,tmax,kappa,Sb)
	else:
		if not _INFL:_INFL.append(inflight_m())
		ureq=isqrt(2*N*LAMBDA.numerator//LAMBDA.denominator)+2;num,den=ureq+_INFL[0]*L+1,CUTLOSS.denominator;q=-(-(num*den)//(den-CUTLOSS.numerator));B=-(-q//LANES)
	cc=-(-kappa*L.numerator//L.denominator);fb,_t=0,Tp-1
	while _t:fb+=1;_t>>=1
	return dict(n=n,s1=s1,W=W,D=D,Tp=Tp,fb=fb,kb=min(KEYB-fb,n-D),L=L,N=N,Q=B*LANES,B=B,kappa=kappa,Sb=Sb,c=cc,capr=cc+Sb,tmax=tmax,e2max=2*B*LANES//(1<<s1)+64,cmax=CMAX if n==256 else 10**9)
def tail_log2(mean,k):return(-mean+k*(1+log(mean/k)))/log(2)
_PROG=[];_QM=[0]
def prog():
	global REGFILE
	if not _PROG:_PROG.append(Prog());REGFILE=32*(_PROG[0].nregs+3)
	return _PROG[0]
def machine_constants(pr=None):pr=pr or prog();rp=rec();filt=stage1_ops(pr.pin,STAGE1_PLANES);code=pr.instr*4+31*4+rp.instr*4+len(rp.imm)*4+(8+32+16)*8;return pr.kernel,filt,pr.kernel+filt+LOOP_OPS,code,136757
def plan(n,kappa=None,Tp=None):
	c=CFG[n];p=_plan(n,c['Tp'],c['kappa'],0,c['Sb']);p['tmax']=4*(p['Q']//int(p['L']))+64;return p
_B={(2113,136757,13):1324518119931912000000000000000000000}
def _b256(Tp,tmax,kappa,Sb):return _B[(Tp,tmax,kappa)]
class Halt(Exception):pass
class DigestNet:
	def __init__(self,qint):
		assert TAILB;g=Gen(256);E=[[(g.inputs[32*(7-k)+j][0],(qint>>(32*(7-k)+j))&1)for j in range(32)]for k in range(8)];S0=lambda x:_sigma(g,x,2,13,22,False);S1=lambda x:_sigma(g,x,6,11,25,False);mj=lambda a,b,c:[g.XOR(g.AND(g.XOR(a[j],b[j]),g.XOR(b[j],c[j])),b[j])for j in range(32)];ch=lambda e,f,gv:[g.XOR(gv[j],g.AND(e[j],g.XOR(f[j],gv[j])))for j in range(32)];neg=lambda x:[(s[0],s[1]^1)for s in x];bw=[None]*8
		for k in range(8):bw[PERM[k]]=E[k]
		e3,e2,a7,a6,Q,T4,X,Y=bw;a5=g.addm(Q,[ZERO if(QM>>j)&1 else g.AND(a6[j],a7[j])for j in range(32)],neg([g.AND((a6[j][0],a6[j][1]^1),(a7[j][0],a7[j][1]^1))if(QM>>j)&1 else ZERO for j in range(32)]),_constw(1),S0(a6));a4=g.addm(T4,S0(a5),mj(a5,a6,a7));a3=g.addm(e3,neg(a7),_constw(1),S0(a4),mj(a4,a5,a6));a2=g.addm(e2,neg(a6),_constw(1),S0(a3),mj(a3,a4,a5));t1=g.addm(X,[ZERO if(XM>>j)&1 else g.AND(e2[j],e3[j])for j in range(32)],neg([g.AND(e2[j],(e3[j][0],e3[j][1]^1))if(XM>>j)&1 else ZERO for j in range(32)]),_constw((1+K[ROUNDS-2])&M32),S1(e2));e1=g.add(a5,t1);a1=g.addm(t1,S0(a2),mj(a2,a3,a4));t0=g.addm(Y,S1(e1),ch(e1,e2,e3),_constw(K[ROUNDS-1]));st=[g.addm(t0,S0(a1),mj(a1,a2,a3)),a1,a2,a3,g.add(a4,t0),e1,e2,e3];cv=[g.addm(w,_constw(v))for w,v in zip(st,IV)];a,b,c,d,e,f,gg,h=cv
		for kw in _KW2:t1=g.addm(h,S1(e),ch(e,f,gg),_constw(kw));t2=g.add(S0(a),mj(a,b,c));a,b,c,d,e,f,gg,h=g.add(t1,t2),a,b,c,g.add(d,t1),e,f,gg
		dw=[g.add(x,y)for x,y in zip(cv,[a,b,c,d,e,f,gg,h])];self.out=[dw[7-i//32][i%32]for i in range(256)];ops,N={"x":"^","a":"&","o":"|"},g.nodes;last,slot,free,src,m={},list(range(257))+[0]*(len(N)-257),[],[],257
		for k in range(257,len(N)):last[N[k][1]]=last[N[k][2]]=k
		for s in self.out:last[s[0]]=len(N)
		for k in range(257,len(N)):
			o,x,y=N[k];free+=[slot[z]for z in{x,y}if last[z]==k]
			if free:slot[k]=free.pop()
			else:slot[k],m=m,m+1
			src.append("    v[%d] = v[%d] & (v[%d] ^ a)"%(slot[k],slot[x],slot[y])if o=="d"else"    v[%d] = v[%d] %s v[%d]"%(slot[k],slot[x],ops[o],slot[y]))
			if k not in last:free.append(slot[k])
		self.out=[(slot[s[0]],s[1])for s in self.out];ns,self.fs={},[]
		for i in range(0,len(src),4096):exec(compile("def c(v,a):"+chr(10)+chr(10).join(src[i:i+4096])+chr(10),"<digest>","exec"),ns);self.fs.append(ns["c"])
		self.nn=m
	def step(self,planes,k=256,a=ALL):
		v=[0]*self.nn;v[1:257]=planes
		for c in self.fs:c(v,a)
		return[v[s[0]]^(a if s[1]else 0)for s in self.out[:k]]
_DN=[]
def dnet():
	if not _DN:_DN.append(DigestNet(prog().qint))
	return _DN[0]
class Engine:
	def __init__(self,n):self.n,self.pr,self.pin=n,prog(),[0]*n
	def _low(self,o):return digest_of_g(o,self.pr.qint)&((1<<self.n)-1)
	def step(self,*planes):return dnet().step(list(self.pr.step(*(list(planes)+[0]*(256-len(planes))))))[:self.n]
	def wstep(self,P):n,a,ns=self.n,(1<<256*len(P))-1,self.pr.ns;W=[sum(q[j]<<256*i for i,q in enumerate(P))for j in range(n)];ns["ALL"]=a;o=dnet().step(self.pr.step(*(W+[0]*(256-n))),n,a);ns["ALL"]=ALL;return[[(x>>256*i)&ALL for x in o]for i in range(len(P))]
	def f2(self,xs):return[self._low(o)for o in packed_f(xs,256,self.pr.qwords)]
	def g_scalar(self,x):return digest_of_state(state_words(words_of(x)))&((1<<self.n)-1)
def is_dp(x,p):return x&((1<<p["s1"])-1)==0 and(x>>p["s1"])&((1<<p["W"])-1)<p["Tp"]
def dp_key(x,p):return(((x>>p["D"])&((1<<p["kb"])-1))<<p["fb"])|((x>>p["s1"])&((1<<p["fb"])-1))
KCHK=12791
def recover(p,r,a,b,f2,kchk=KCHK):
	mask,capr=p["N"]-1,p["capr"];D=max(1,-(-capr//kchk));sa,sb=(r+a[0])&mask,(r+b[0])&mask;xa,xb,la,lb,chk=sa,sb,0,0,[]
	for step in range(1,capr+1):
		xa,xb=f2([xa,xb])
		if not la and is_dp(xa,p):la=step
		if not lb and is_dp(xb,p):lb=step
		if step%D==0 and len(chk)<kchk:chk.append((xa,xb))
		if la and lb:break
	if not(la and lb):raise Halt("recovery length")
	swap=la<lb
	if swap:sa,sb,la,lb=sb,sa,lb,la
	d=la-lb
	def at_a(idx):
		q,rem=divmod(idx,D);cur=sa if q==0 else chk[q-1][1 if swap else 0]
		for _ in range(rem):cur=f2([cur,cur])[0]
		return cur
	at_b=lambda q:sb if q==0 else chk[q-1][0 if swap else 1];alo=at_a(d)
	if alo==sb:return None
	lo,hi=0,(lb-1)//D+1
	while hi-lo>1:
		mid=(lo+hi)//2;am=at_a(mid*D+d)
		if am==at_b(mid):hi=mid
		else:lo,alo=mid,am
	xs=[alo,at_b(lo)]
	for _ in range(min(D,lb-lo*D)):
		ya,yb=f2(xs)
		if ya==yb:
			if p["n"]==256:s0,s1=enc_invert(words_of(f_scalar(xs[0]))),enc_invert(words_of(f_scalar(xs[1])));assert s0==s1==state_words(words_of(xs[0]))
			return xs[0],xs[1]
		xs=[ya,yb]
	return None
def search(eng,p,r,cnt):
	g,x=_search(eng,p,r,cnt),None
	try:
		while True:x=g.send(x and eng.step(*x))
	except StopIteration as e:return e.value
class Counters(dict):
	def __missing__(self,k):return 0
def derive(seed,tag,bits=256):return int.from_bytes(hashlib.shake_256(("%s/%s"%(seed,tag)).encode()).digest((bits+7)//8),"little")&((1<<bits)-1)
def attempt(eng,p,seed,tag):
	cnt=Counters()
	try:res=search(eng,p,derive(seed,tag,p["n"]),cnt)
	except Halt as e:cnt["halt"]+=1;res=None
	return res,cnt
N_T3=16;M_T2,B_T2=256,16
def e1_rows(trials):
	eng,p,G,C,R,cur=Engine(N_T3),plan(N_T3),{},{},{},{}
	def adv(i,v):
		try:cur[i]=G[i].send(v);return
		except StopIteration as e:R[i]=e.value
		except Halt:C[i]["halt"]+=1
		del cur[i]
	for i,t in enumerate(trials):C[i]=Counters();G[i]=_search(eng,p,derive(t["seed"],"t",p["n"]),C[i]);adv(i,None)
	while cur:
		ks=list(cur)
		for i,o in zip(ks,eng.wstep([cur[i]for i in ks])):adv(i,o)
	return[e1_obs(R.get(i),C[i])for i in range(len(trials))]
def e1_obs(res,cnt):obs=dict(target_ok=int(res is not None),batches=cnt["batches"],halt=cnt["halt"]);return(None,None,obs)if res is None else(message(res[0]),message(res[1]),obs)
def e2_trial(seed,tr,st):
	src,z=tr%3,[0]*256
	if src==0:xs=[derive(seed,"u%d"%i)for i in range(M_T2)]
	elif src==1:r=derive(seed,"r");xs=[(r+i)&ALL for i in range(M_T2)]
	else:
		xs,cur=[],[derive(seed,"c%d"%l)for l in range(LANES)]
		for _ in range(M_T2//LANES):cur=lanes_of(list(st.step(*pack_lanes(cur,256,st.pin))),256,st.pin);xs+=cur
	digs=[]
	for b in range(M_T2//LANES):digs+=lanes_of(dnet().step(list(st.step(*pack_lanes(xs[b*LANES:(b+1)*LANES],256,st.pin)))),256,z)
	first,pair={},None
	for i,d in enumerate(digs):
		c=d&((1<<B_T2)-1)
		if c in first and xs[first[c]]!=xs[i]and pair is None:pair=(xs[first[c]],xs[i])
		first.setdefault(c,i)
	obs=dict(source=src,dup_w0=len(digs)-len(first));return(None,None,obs)if pair is None else(message(pair[0]),message(pair[1]),obs)


from collections import Counter
def s0(x): return (B._ror(x, 7) ^ B._ror(x, 18) ^ (x >> 3)) & M32
def s1(x): return (B._ror(x, 17) ^ B._ror(x, 19) ^ (x >> 10)) & M32
def compress_40(iv, m):
	W = list(m)
	for i in range(16, 40):
		W.append((W[i-16] + s0(W[i-15]) + W[i-7] + s1(W[i-2])) & M32)
	a,b,c,d,e,f,g,h = iv
	for i in range(40):
		t1 = (h + B._SIG1(e) + B._CH(e,f,g) + B.K[i] + W[i]) & M32
		t2 = (B._SIG0(a) + B._MAJ(a,b,c)) & M32
		a,b,c,d,e,f,g,h = (t1+t2)&M32, a, b, c, (d+t1)&M32, e, f, g
	return tuple((u+v)&M32 for u,v in zip(iv, (a,b,c,d,e,f,g,h)))
def solve_pw(iv2):
	st8 = (0, 0, 0, 0, 0, 0, (-B.K[9]) & M32, (B.K[9] - B.K[8]) & M32)
	A = {0: iv2[0], -1: iv2[1], -2: iv2[2], -3: iv2[3], 8: st8[0], 7: st8[1], 6: st8[2], 5: st8[3]}
	E = {0: iv2[4], -1: iv2[5], -2: iv2[6], -3: iv2[7], 8: st8[4], 7: st8[5], 6: st8[6], 5: st8[7]}
	for r in (7, 6, 5, 4):
		t2 = (B._SIG0(A[r]) + B._MAJ(A[r], A[r-1], A[r-2])) & M32
		t1 = (A[r+1] - t2) & M32
		A[r-3] = (E[r+1] - t1) & M32
	W = [0]*8
	for r in range(8):
		t2 = (B._SIG0(A[r]) + B._MAJ(A[r], A[r-1], A[r-2])) & M32
		t1 = (A[r+1] - t2) & M32
		if r < 4: E[r+1] = (A[r-3] + t1) & M32
		W[r] = (t1 - E[r-3] - B._SIG1(E[r]) - B._CH(E[r], E[r-1], E[r-2]) - B.K[r]) & M32
	return tuple(W)
def ref_enc_words_cpos(iv2, pw, cpos, x):
	Y = [(x >> (32*(7-k))) & M32 for k in range(8)]
	W = list(pw) + [(Y[k] + cpos.get(8+k, 0)) & M32 for k in range(8)]
	for i in range(16, 40):
		W.append((W[i-16] + s0(W[i-15]) + W[i-7] + s1(W[i-2])) & M32)
	a,b,c,d,e,f,g,h = iv2
	for i in range(34):
		t1 = (h + B._SIG1(e) + B._CH(e,f,g) + B.K[i] + W[i]) & M32
		t2 = (B._SIG0(a) + B._MAJ(a,b,c)) & M32
		a,b,c,d,e,f,g,h = (t1+t2)&M32, a, b, c, (d+t1)&M32, e, f, g
	a6,a7,a8,a9,e6,e7,e8,e9 = a,b,c,d,e,f,g,h
	T5 = (e9 + B._SIG1(e6) + B._CH(e6,e7,e8) + B.K[34] - 1 + W[34]) & M32
	e5 = (a9 + T5 + 1) & M32
	ab = a6 ^ a7
	mj = (((~ab & M32) | a8) & B.QM) | ((ab & a8) & (~B.QM & M32))
	Q = (T5 + mj + 1) & M32
	T4 = (e8 + B._SIG1(e5) + B._CH(e5,e6,e7) + B.K[35] + W[35]) & M32
	e4 = (a8 + T4) & M32
	T3 = (e7 + B._SIG1(e4) + B._CH(e4,e5,e6) + B.K[36] + W[36]) & M32
	e3 = (a7 + T3) & M32
	T2 = (e6 + B._SIG1(e3) + B._CH(e3,e4,e5) + B.K[37] + W[37]) & M32
	e2 = (a6 + T2) & M32
	s1_36, s1_37 = s1(W[36]), s1(W[37])
	w38_m, w39_m = (W[38] - s1_36) & M32, (W[39] - s1_37) & M32
	xm_term = ((e2 | e4) & B.XM) | ((~e2 & e4) & (~B.XM & M32))
	X = (w38_m + s1_36 + e5 + xm_term) & M32
	Y_out = (w39_m + s1_37 + e4) & M32
	bw = [e3, e2, a7, a6, Q, T4, X, Y_out]
	return [bw[B.PERM[k]] for k in range(8)]
def build_custom(G_cls, pw, cpos, plan, mode16, sched="orig"):
	def add2c_split(g, A, Bw, cv, rem):
		if rem is None:
			return g.add2c(A, Bw, cv) if cv else g.add(A, Bw)
		c_sub = (cv - rem) & M32
		s = g.add2c(A, Bw, c_sub) if c_sub else g.add(A, Bw)
		out = g.add(s, B._constw(rem)) if rem else s
		g.split[tuple(out)] = (s, rem)
		return out
	g = G_cls(256); g.split = {}
	Y = [[g.inputs[32*(7-k)+j] for j in range(32)] for k in range(8)]
	W = [None]*40
	for i in range(8): W[i] = B._constw(pw[i])
	for k in range(8):
		pos = 8 + k
		cp = cpos.get(pos, 0)
		W[pos] = g.add(Y[k], B._constw(cp)) if cp else Y[k]
	z, nk9 = B._constw(0), B._constw((-B.K[9]) & M32)
	st = (Y[0], z, z, z, Y[0], z, z, nk9, z, nk9)
	def make_w(i):
		if W[i] is not None: return
		if i >= 38:
			W[i] = g.add3(W[i-16], B._sigma(g, W[i-15], 7, 18, 3, True), W[i-7]); return
		if i == 16:
			c0 = (pw[0] + s0(pw[1])) & M32
			if mode16[0] == "indep": rem16 = mode16[1]
			elif mode16[0] == "couple_k23": rem16 = (mode16[1] + mode16[2] - pw[7] - B.K[23]) & M32
			else: rem16 = (mode16[1] - pw[7]) & M32
			W[16] = add2c_split(g, W[9], B._sigma(g, W[14], 17, 19, 10, True), c0, rem16)
			return
		if 17 <= i <= 22:
			use_y, rem = plan[i]
			base_c = (pw[i-16] + s0(pw[i-15])) & M32
			if use_y: w7 = Y[i-15]; c0 = (base_c + cpos.get(i-7, 0)) & M32
			else: w7 = W[i-7]; c0 = base_c
			W[i] = add2c_split(g, w7, B._sigma(g, W[i-2], 17, 19, 10, True), c0, rem)
			return
		if i == 23:
			s0w8 = B._sigma(g, W[8], 7, 18, 3, True)
			s1w21 = B._sigma(g, W[21], 17, 19, 10, True)
			if mode16[0] == "indep":
				bb = mode16[2]
				s23 = g.add3(s0w8, W[16], s1w21, bb)
				rem = (pw[7] - bb) & M32
				W[23] = g.add(s23, B._constw(rem)) if rem else s23
			elif mode16[0] == "couple_k23":
				bb, d = mode16[1], mode16[2]
				s16_raw = g.split[tuple(W[16])][0]
				s23 = g.add3(s0w8, s16_raw, s1w21, bb)
				W[23] = s23; g.split[tuple(s23)] = (s23, (d - B.K[23]) & M32)
			else:
				bb = mode16[1]
				s16_raw = g.split[tuple(W[16])][0]
				W[23] = g.add3(s0w8, s16_raw, s1w21, bb)
			return
		W[i] = g.addm(W[i-16], B._sigma(g, W[i-15], 7, 18, 3, True), W[i-7], B._sigma(g, W[i-2], 17, 19, 10, True))
	s23_buf = None
	for i in range(9, 40):
		if i >= 16:
			if sched == "early21" and i == 19:
				make_w(19); make_w(21)
				if mode16[0] in ("couple_k23", "couple_zero"):
					s23_buf = g.add3(B._sigma(g, W[8], 7, 18, 3, True), g.split[tuple(W[16])][0], B._sigma(g, W[21], 17, 19, 10, True), mode16[1])
			elif sched == "early21" and i == 23 and s23_buf is not None:
				W[23] = s23_buf
				if mode16[0] == "couple_k23": g.split[tuple(s23_buf)] = (s23_buf, (mode16[2] - B.K[23]) & M32)
			else:
				make_w(i)
				if i == 31: make_w(32)
		if i < 34:
			if i == 23 and mode16[0] == "couple_k23":
				st = B._rnd2(g, st, (B._constw(mode16[2]), W[23]))
				s_r, cv_r = g.split[tuple(W[23])]
				W[23] = g.add(s_r, B._constw(cv_r)) if cv_r else s_r
			elif i in cpos and cpos[i] != 0:
				rem_k = (cpos[i] + B.K[i]) & M32
				wdi = (Y[i-8],) if rem_k == 0 else (B._constw(rem_k), Y[i-8])
				st = B._rnd2(g, st, wdi)
			else:
				st = B._rnd2(g, st, (B._constw(B.K[i]), W[i]))
	a6,a7,a8,a9,e6,e7,e8,e9,prev,hg = st
	T5,fg,_ = B._t1hg(g,e6,e7,e8,e9,hg,(B._constw(B.K[34]-1),W[34]))
	e5 = g.add(a9,T5,B.ONE)
	mj = [g.OR((ab[0],ab[1]^1),a8[j]) if (B.QM>>j)&1 else g.AND(ab,a8[j]) for j in range(32) for ab in (g.XOR(a6[j],a7[j]),)]
	Q = g.add(T5,mj,B.ONE)
	T4,fg,_ = B._t1hg(g,e5,e6,e7,e8,fg,(B._constw(B.K[35]),W[35]))
	e4 = g.add(a8,T4)
	e3,fg = B._ch3(g,[W[36],a7,B._sigma(g,e4,6,11,25,False)],e7,e4,e5,e6,fg,B.K[36]-2)
	e2,_ = B._ch3(g,[W[37],a6,B._sigma(g,e3,6,11,25,False)],e6,e3,e4,e5,fg,B.K[37]-2)
	X = g.addm(W[38],B._sigma(g,W[36],17,19,10,True),e5,[g.OR(e2[j],e4[j]) if (B.XM>>j)&1 else g.AND((e2[j][0],e2[j][1]^1),e4[j]) for j in range(32)])
	Y_out = g.addm(W[39],B._sigma(g,W[37],17,19,10,True),e4)
	bw = [e3,e2,a7,a6,Q,T4,X,Y_out]
	return g, [t for k in range(8) for t in bw[B.PERM[k]]]
def message_v9(x: int) -> bytes:
	Y = B.words_of(x)
	m2_words = list(PW) + [(Y[k] + CPOS.get(8+k, 0)) & M32 for k in range(8)]
	return M1_BYTES + b"".join(w.to_bytes(4, "big") for w in m2_words)
def digest_of_enc_v9(enc_words_list):
	s = B.enc_invert(enc_words_list)
	cv2 = [(u + v) & M32 for u, v in zip(IV2, s)]
	pad3 = bytes([0x80]) + bytes(55) + (1024).to_bytes(8, "big")
	pad3_w = [int.from_bytes(pad3[4*i:4*i+4], "big") for i in range(16)]
	cv3 = E.compress_40(cv2, pad3_w)
	return B.int_of(cv3)
class RecWalk32:
	def __init__(self):
		n = B.ROUNDS
		self.imm, self.init = [], []
		T0, T1 = 11, 12
		ST, PB = list(range(1, 9)), [9, 10]
		W0, W1, W2, W3, WC0, WC1, WC2, WC3, E0, WN = 19, 20, 21, 22, 24, 25, 26, 27, 28, 30
		RST_REGS = (3, 4, 5, 6, 7, 8, 10, 11, 12, 30)
		def S(out, x, v):
			self.imm.append(v & M32); out.append(("S", x, len(self.imm) - 1, 0))
		S(self.init, WN, PW[0])
		for i in range(10, n - 6):
			S(self.init, T0, B.K[i]); self.init.append(("M", 32 + ((B.KM + i) & 63), T0, 0))
		for i in range(1, 8):
			S(self.init, T0, PW[i]); self.init.append(("M", 32 + ((B.WM + i) & 63), T0, 0))
		hregs = [5, 6, 10, 11, 12, 15]
		for j, k in enumerate(range(2, 8)):
			if 8 + k in OFFSET:
				S(self.init, hregs[j], (-B.K[8 + k]) & M32)
		for rk, vk in zip((13, 14, 16, 18, 23, 29), (B.K[n-6], B.K[n-5], B.K[n-4], B.K[n-3], B.XM, B.QM)):
			S(self.init, rk, vk)
		for idx, rk in enumerate(RST_REGS):
			self.init.append(("M", 96 + idx, rk, 0))
		def sigma(out, dst, src, rs, shr):
			out += [("r", dst, src, rs[0]), ("r", T1, src, rs[1]), ("^", dst, dst, T1)]
			out += [(">", T1, src, shr) if shr else ("r", T1, src, rs[2]), ("^", dst, dst, T1)]
		def rnd(out, st, pi, wreg, addrk, p0):
			a, b, c, d, e, f, g, h = st
			P, PN = PB[pi], PB[1 - pi]
			sigma(out, E0, e, (6, 11, 25), 0)
			out += [("^", T1, f, g), ("&", T1, e, T1), ("^", T1, g, T1)]
			out += [("M", T0, 32 + ((p0 + addrk + B.KM) & 63), 0), ("+", E0, h, E0), ("+", E0, E0, T1), ("+", E0, E0, wreg), ("+", E0, E0, T0)]
			sigma(out, h, a, (2, 13, 22), 0)
			out += [("^", PN, a, b), ("&", T0, PN, P), ("^", T0, T0, b), ("+", T1, h, T0)]
			out += [("+", h, d, E0), ("+", d, E0, T1)]
			return [d, a, b, c, h, e, f, g], 1 - pi
		ra, rb, rc, rd, re, rf, rg, rh = ST
		def t1(out, dst, hr, er, fr, gr, wreg, kreg):
			sigma(out, E0, er, (6, 11, 25), 0)
			out += [("^", T1, fr, gr), ("&", T1, er, T1), ("^", T1, gr, T1)]
			out += [("+", E0, hr, E0), ("+", E0, E0, T1), ("+", E0, E0, wreg), ("+", dst, E0, kreg)]
		R5, QQ, E5, R4, E4, E3, E2, XX, YY = rh, 17, rd, 24, 25, 26, WC3, PB[0], 31
		fb = [E3, E2, ST[1], ST[0], QQ, R4, XX, YY]
		self.fin = [fb[B.PERM[k]] for k in range(8)]
		flat = [("M", rk, 96 + idx, 0) for idx, rk in enumerate(RST_REGS)]
		wregs = (WC0, WC1, W0, W1, W2, W3)
		for k in range(7, -1, -1):
			slot = 32 + ((B.WM + 8 + k) & 63)
			if 8 + k in OFFSET:
				dst_reg = wregs[k - 2]
				flat += [("+", dst_reg, self.fin[k], hregs[k - 2]), ("M", slot, dst_reg, 0)]
			else:
				if k >= 2: flat.append(("M", wregs[k - 2], self.fin[k], 0))
				flat.append(("M", slot, self.fin[k], 0))
		y0, y1 = self.fin[0], self.fin[1]
		sigma(flat, ST[4], y0, (6, 11, 25), 0)
		flat += [("+", ST[4], ST[4], y1), ("+", WC3, y1, WN)]
		sigma(flat, ST[0], y0, (2, 13, 22), 0)
		flat += [("+", ST[0], ST[0], ST[4]), ("M", ST[1], y0, 0), ("M", ST[5], y0, 0)]
		for p0 in (0, 4, 8, 12, 16, 20):
			stl, pil = list(ST), 0
			for j, wr in enumerate((WC0, WC1, W0, W1)):
				stl, pil = rnd(flat, stl, pil, wr, 10 + j, p0)
			assert stl == ST and pil == 0
			flat += [("M", WN, 32 + ((p0 + 4) & 63), 0)]; sigma(flat, E0, WN, (7, 18, 0), 3); flat += [("+", WC2, W0, E0), ("M", W0, 32 + ((p0 + 1) & 63), 0)]
			sigma(flat, E0, W0, (7, 18, 0), 3); flat += [("+", E0, WC3, E0), ("+", WC3, WN, W1), ("+", W1, W0, WC0)]
			sigma(flat, W0, W2, (17, 19, 0), 10); flat += [("+", W0, W0, E0), ("M", 32 + ((p0 + 16) & 63), W0, 0), ("M", WC0, W2, 0), ("M", W2, 32 + ((p0 + 2) & 63), 0)]
			sigma(flat, E0, W2, (7, 18, 0), 3); flat += [("+", W1, W1, E0), ("+", W2, W2, WC1)]
			sigma(flat, E0, W3, (17, 19, 0), 10); flat += [("+", W1, W1, E0), ("M", 32 + ((p0 + 17) & 63), W1, 0), ("M", WC1, W3, 0), ("M", W3, 32 + ((p0 + 3) & 63), 0)]
			sigma(flat, E0, W3, (7, 18, 0), 3); flat += [("+", W2, W2, E0), ("+", W3, W3, WC2)]
			sigma(flat, E0, W0, (17, 19, 0), 10); flat += [("+", W2, W2, E0), ("M", 32 + ((p0 + 18) & 63), W2, 0)]
			sigma(flat, E0, W1, (17, 19, 0), 10); flat += [("+", W3, W3, E0), ("M", 32 + ((p0 + 19) & 63), W3, 0)]
		t1(flat, R5, rh, re, rf, rg, WC0, 13); flat += [("+", E5, rd, R5)]
		t1(flat, R4, rg, E5, re, rf, WC1, 14); flat += [("+", E4, rc, R4)]
		t1(flat, E0, rf, E4, E5, re, W0, 16);  flat += [("+", E3, rb, E0)]
		t1(flat, E0, re, E3, E4, E5, W1, 18);  flat += [("+", E2, ra, E0)]
		flat += [("^", T1, E4, 23), ("&", T1, E2, T1), ("^", T1, E4, T1), ("+", XX, E5, T1), ("+", XX, XX, W2), ("+", YY, E4, W3)]
		flat += [("^", T0, ra, rb), ("^", E0, rc, 29), ("&", T0, T0, E0), ("^", T0, 29, T0), ("+", QQ, R5, T0)]
		self.flat = flat
		self.instr = len(self.init) + len(self.flat)
		self.regs = [0] * 112
		self.run(self.init)
		self.ops, self.op_counts = self.run(self.flat)
	def run(self, recs):
		r, c = self.regs, Counter()
		for op, x, y, z in recs:
			c[op] += 1
			if op == "^": r[x] = r[y] ^ r[z]
			elif op == "&": r[x] = r[y] & r[z]
			elif op == "+": r[x] = (r[y] + r[z]) & M32
			elif op == "r": r[x] = ((r[y] >> z) | (r[y] << (32 - z))) & M32
			elif op == ">": r[x] = r[y] >> z
			elif op == "M": r[x] = r[y]
			elif op == "S": r[x] = self.imm[y]
			else: raise AssertionError(op)
		return len(recs), c
	def f_one(self, x: int) -> int:
		for k in range(8):
			self.regs[self.fin[k]] = (x >> (32 * (7 - k))) & M32
		self.run(self.flat)
		out = 0
		for k in range(8):
			out |= (self.regs[self.fin[k]] & M32) << (32 * (7 - k))
		return out
B = sys.modules[__name__]
E = B
IV_STD = tuple(IV)
M1_WORDS = [0]*14 + [0x3027aea4,0x00001903]
M1_BYTES = b''.join(v.to_bytes(4,'big') for v in M1_WORDS)
IV2 = compress_40(IV_STD,M1_WORDS)
PW = solve_pw(IV2)
OFFSET = {10,11}
CPOS = {p:((-K[p])&M32 if p in OFFSET else 0) for p in range(10,16)}
PLAN = {17:(False,272742526),18:(True,4030620218),19:(False,3690159672),20:(False,3524711316),21:(False,None),22:(False,2739885604)}
REGISTERS = 924
REGFILE = 32*(REGISTERS+3)
ARRAYS = 112*4+38*32+18*16
CFG[256].update(s1=26,W=96,Tp=2113,kappa=13)
def _net_u(G=Gen):
	return build_custom(G,PW,CPOS,PLAN,('couple_zero',2,0),sched='early21')
PAD3 = b'\x80'+bytes(55)+(1024).to_bytes(8,'big')
PAD3_W = [int.from_bytes(PAD3[4*i:4*i+4],'big') for i in range(16)]
for _i in range(16,40):
	PAD3_W.append((PAD3_W[_i-16]+s0(PAD3_W[_i-15])+PAD3_W[_i-7]+s1(PAD3_W[_i-2]))&M32)
_KW2 = tuple((K[i]+PAD3_W[i])&M32 for i in range(40))
IV = tuple(IV2)
def message(x): return message_v9(x)
def f_scalar(x): return int_of(ref_enc_words_cpos(IV2,PW,CPOS,x))
def enc_words(w): return ref_enc_words_cpos(IV2,PW,CPOS,int_of(w))
def state_words(w,prefix=None):
	y=list(w);m2=list(PW)+[(y[k]+CPOS.get(8+k,0))&M32 for k in range(8)]
	cv=compress_40(IV2,m2)
	return[(cv[i]-IV2[i])&M32 for i in range(8)]
def digest_of_state(st):
	cv2=[(IV2[i]+st[i])&M32 for i in range(8)]
	return int_of(compress_40(cv2,PAD3_W[:16]))
def digest_of_g(o,qint): return digest_of_state(enc_invert(words_of(o^qint)))
def full_digest(x):
	y=words_of(x);m2=list(PW)+[(y[k]+CPOS.get(8+k,0))&M32 for k in range(8)]
	return int_of(compress_40(compress_40(IV2,m2),PAD3_W[:16]))
def rec():
	if not _REC:_REC.append(RecWalk32())
	return _REC[0]
def packed_f(xs,n,qw=None):
	q=sum(qw[i]<<(32*i)for i in range(8))if qw else 0
	return[(rec().f_one(x)^q)&((1<<n)-1)for x in xs]
def packed_ops(qw=None): return rec().ops
_M1_BON=(1,1,2,1,2,2)
def _tz31(x):x&=M32;return 31 if x==0 else(x&-x).bit_length()-1
def _tzb31(x):return max(_tz31(x),_tz31((x-1)&M32))
def score_pw_v2(pw):
	c16,pw7=(pw[0]+s0(pw[1]))&M32,pw[7];tz23=max((31 if((pw7-bb)&M32)==0 else _tz31(pw7-bb))for bb in range(3));b1623=_tzb31(c16)+tz23
	for bb in range(3):rem=(bb-pw7)&M32;b1623=max(b1623,_tzb31(c16-rem)+(31 if rem==0 else _tz31(rem))+5)
	tot,mk=b1623,0
	for idx in range(6):
		i,pos=17+idx,10+idx;ca=(pw[i-16]+s0(pw[i-15]))&M32;cb=(ca-K[pos])&M32;bn=_tzb31(ca);by=max(bn,_tzb31(cb))
		for dv in range(5):rem=(dv-K[i])&M32;tr=_tz31(rem);sa=_tzb31(ca-rem)+tr-1;sb=_tzb31(cb-rem)+tr-1;bn=max(bn,sa);by=max(by,sa,sb)
		bn+=_M1_BON[idx]
		if by>bn:tot+=by;mk|=1<<idx
		else:tot+=bn
	return tot,mk
def score_m1_pair(m14,m15):
	iv2=compress_40(IV_STD,[0]*14+[m14&M32,m15&M32]);return score_pw_v2(solve_pw(iv2))
def mine_m1_bounded(m14_base=0x30261218,num_m14=106496,max_m15=65536,min_score=100,max_hits=64):
	num_m14,max_m15,hits=min(num_m14,106496),min(max_m15,65536),[]
	for dm in range(num_m14):
		m14=(m14_base+dm)&M32
		for m15 in range(max_m15):
			sc,mk=score_m1_pair(m14,m15)
			if sc>=min_score and len(hits)<max_hits:hits.append((m14,m15,sc,mk))
	return hits
def bounded_check(pr):
	em=BoundedEmitter();info,q,records=em.run()
	assert info[0]==len(records)==43071 and info[1]==924 and info[3]==174034<=CALL_LIMIT and info[4:6]==(0,0)
	assert em.max_probe<=CSE_PROBE_LIMIT and em.xpeak==1<=XOR_DEPTH_LIMIT
	assert q==pr.qint and len(pr.recs)==len(records)
	assert pr.recs==[({1:'^',2:'&',3:'|',4:'d'}[op],d,a,b)for op,d,a,b in records]
	return info,hashlib.sha256(_encode_body(records)).hexdigest()
_old_plan=plan
def plan(n,kappa=None,Tp=None):
	if n!=256:return _old_plan(n,kappa,Tp)
	p=_plan(256,2113,13,136757,1<<48)
	assert p['B']==1324518119931912000000000000000000000
	p['s1a'],p['s1b']=11,15
	p['e1a_max']=-(-(p['B']*256*1000001)//((1<<11)*1000000))+64
	p['e1b_max']=-(-(p['B']*256*1000001)//((1<<15)*1000000))+64
	return p
def stage3(planes,p,pin,cnt):
	if p['n']!=256:return stage1(planes,p['s1'],pin)
	assert not any(pin[:26]);nz=planes[0]
	for j in range(1,11):nz|=planes[j]
	hit=ALL^nz
	if not hit:return 0
	cnt['stage1a_batches']+=1
	if cnt['stage1a_batches']>p['e1a_max']:raise Halt('stage-1a budget')
	nz=ALL^hit
	for j in range(11,15):nz|=planes[j]
	hit=ALL^nz
	if not hit:return 0
	cnt['stage1b_batches']+=1
	if cnt['stage1b_batches']>p['e1b_max']:raise Halt('stage-1b budget')
	nz=ALL^hit
	for j in range(15,26):nz|=planes[j]
	return ALL^nz
def _search(eng,p,r,cnt):
	n,mask,pin=p['n'],p['N']-1,eng.pin;table,births,ts,nxt=[],[0]*LANES,list(range(LANES)),LANES
	planes=pack_lanes([(r+t)&mask for t in ts],n,pin);cnt['inserts']+=LANES;batches=0;outer_count=-(-p['B']//(1<<32))
	for outer in range(outer_count):
		inner_limit=min(1<<32,p['B']-(outer<<32))
		for _ in range(inner_limit):
			planes=list((yield planes));batches+=1;cnt['batches']+=1;hit=stage3(planes,p,pin,cnt)
			while hit:
				cnt['stage1_hits']+=1
				if cnt['stage1_hits']>p['e2max']:raise Halt('stage-1c budget')
				l=(hit&-hit).bit_length()-1;hit&=hit-1;x=lane_value(planes,l,pin,n)
				if is_dp(x,p):
					key,length=dp_key(x,p),batches-births[l];cnt['finished']+=1;w=key+1
					if w in table:
						t0=table.index(w);cnt['recoveries']+=1;res=recover(p,r,(t0,0),(ts[l],length),eng.f2)
						if res is None:raise Halt('recovery found no pair')
						return res
					if cnt['finished']>p['tmax']:raise Halt('table full')
					assert 0<w<1<<KEYB and ts[l]<p['tmax']+LANES+p['cmax']
					table+=[0]*(ts[l]+1-len(table));table[ts[l]]=w;ts[l],nxt,births[l]=nxt,nxt+1,batches
					planes=set_lane(planes,l,(r+ts[l])&mask,pin,n);cnt['inserts']+=1
			if batches%p['Sb']==0:
				for l in range(LANES):
					if batches-births[l]>=p['c']:
						cnt['cut']+=1
						if cnt['cut']>p['cmax']:raise Halt('cut budget')
						ts[l],nxt,births[l]=nxt,nxt+1,batches;planes=set_lane(planes,l,(r+ts[l])&mask,pin,n);cnt['inserts']+=1
	return None
def e1_obs(res,cnt):
	obs=dict(target_ok=int(res is not None),batches=cnt['batches'],halt=cnt['halt'])
	return(None,None,obs)if res is None else(message(res[0]),message(res[1]),obs)
class WalkEngine:
	def __init__(self):self.n,self.pr=256,prog();self.pin=self.pr.pin
	def step(self,*planes):return self.pr.step(*planes)
	def f2(self,xs):return packed_f(xs,256,self.pr.qwords)
def serve(req):
	eid=req['experiment_id'];out=[];prog()
	if eid=='bssha-n16':rows=e1_rows(req['trials'])
	elif eid=='proj-k0-w256':rows=[e2_trial(t['seed'],t['trial'],prog())for t in req['trials']]
	elif eid in('r40-v10','r40-v11','r40-full'):
		eng,p=WalkEngine(),plan(256);rows=[e1_obs(*attempt(eng,p,t['seed'],'v11/%s'%t['trial']))for t in req['trials']]
	else:raise ValueError('unknown experiment')
	for trial,(a,b,obs)in zip(req['trials'],rows):out.append(dict(trial=trial['trial'],message_a_hex=a.hex()if a else None,message_b_hex=b.hex()if b else None,observations=obs))
	return dict(schema_version=1,trials=out)
def _am_read(ab,w):return 3*w*((1<<ab)-1)
def _am_write(ab,w):return 2*((1<<ab)-1)+3*w*(1<<ab)
def _am_loadu(ab):return 14010+2*_am_read(ab,256)
def _am_store(ab):return 28303+2*_am_read(ab,256)+2*_am_write(ab,256)
def selftest():
	import random
	r=random.Random(20261217);pr=prog();info,sh=bounded_check(pr)
	assert sh=='5a24f5f7aa8ff4210b627c56bd81401e791126eef9f064dd3b117eccff9cdf3b'
	assert pr.instr==43071 and pr.nregs==924 and rec().instr==1131 and rec().ops==1050 and set(rec().op_counts)<={'^','&','+','r','>','M'}
	assert score_m1_pair(0xdedf360b,0x00007a91)==(97,0x30)and score_m1_pair(0x3027aea4,0x00001903)==(102,0x02)
	assert 0x3027aea4-0x30261218==105612<106496 and 0x00001903==6403<65536
	mh=mine_m1_bounded(0x3027aea4,1,6404,100,64);assert any(h[:2]==(0x3027aea4,0x00001903)for h in mh)
	xs=[0,ALL]+[r.getrandbits(256)for _ in range(18)]
	got=lanes_of(list(pr.step(*pack_lanes(xs+[0]*(LANES-len(xs)),256,pr.pin))),256,pr.pin)
	walk=WalkEngine()
	assert list(walk.step(*pack_lanes(xs+[0]*(LANES-len(xs)),256,pr.pin)))==list(pr.step(*pack_lanes(xs+[0]*(LANES-len(xs)),256,pr.pin)))
	assert walk.f2(xs)==got[:len(xs)]
	for i,x in enumerate(xs):
		encoded=rec().f_one(x)
		assert got[i]==(encoded^pr.qint)==(f_scalar(x)^pr.qint)and digest_of_g(got[i],pr.qint)==full_digest(x)
	nfull=0
	for _ in range(16):
		batch=[r.getrandbits(256)for _ in range(16)]
		lanes=lanes_of(list(pr.step(*pack_lanes(batch,256,pr.pin))),256,pr.pin)
		for x,y in zip(batch,lanes):
			assert y==rec().f_one(x)^pr.qint and digest_of_g(y,pr.qint)==full_digest(x);nfull+=1
	assert nfull==256
	q=plan(256);assert q['s1']==26 and q['B']==1324518119931912000000000000000000000
	e=Engine(16);small=plan(16);pair,cnt=attempt(e,small,'v9/selftest','t')
	assert pair is not None and pair[0]!=pair[1]and(full_digest(pair[0])&0xffff)==(full_digest(pair[1])&0xffff)
	rp2=dict(small,capr=21);chk_pair=recover(rp2,derive('v9/selftest','t',16),(0,0),(1,0),e.f2,kchk=7) or pair
	assert chk_pair[0]!=chk_pair[1]and(full_digest(chk_pair[0])&0xffff)==(full_digest(chk_pair[1])&0xffff)
	rr=derive('v9/selftest','t',16);cr=Counters();assert sim_rec(rp2,rr,(0,0),(1,0),e.f2,7,cr)==recover(rp2,rr,(0,0),(1,0),e.f2,7)and cr['c']<=8*cr['s']+cr['w']+2*cr['j']+14*cr['p']+54
	p_rom,c_rom=sim_rom_attempt(e,small,derive('v9/selftest','t',16));assert p_rom==pair and dict(c_rom)==dict(cnt)
	for hk,hv in(('e2max',1),('tmax',1),('cmax',0)):
		p_h=dict(small,**({hk:hv,'c':1,'Sb':1}if hk=='cmax'else{hk:hv}));r_h=derive('v9/selftest','h_'+hk,16);a_ref=attempt(e,p_h, 'v9/selftest','h_'+hk);a_rom=sim_rom_attempt(e,p_h,r_h);assert a_ref[0]is None and a_rom[0]is None and dict(a_rom[1])==dict(a_ref[1])and a_rom[1]['halt']==1
	print('R40_PLAIN_SELFTEST=PASS',info[:2],'full='+str(nfull)+'/256','candidate='+str(len(xs))+'/20',cnt['batches'])
HOT_LOOP_ROM=((0,1,5),(1,7,2),(2,3,5),(3,7,4),(4,5,5),(5,0,6),(6,0,7),(7,7,7))
HANDLER_ROM=((0,15,1),(1,3,2),(2,0,14),(3,4,4),(4,5,4),(5,15,6),(6,15,7),(7,2,2),(8,9,9),(9,10,9),(10,11,14),(11,15,12),(12,10,10),(13,14,14),(14,14,14),(15,15,15))
HDL_REG_MUX_PORTS=dict(hit26=1,hit_cnt=1,hdl_lane=4,hdl_lane_oh=2,hdl_zl=1,hdl_w48=1,fin_cnt=1,hdl_cur_b=2,hdl_ts_old=1,hdl_len=1,hdl_slot=2,hdl_byte_off=2,hdl_match_found=2,hdl_match_t0=2,hdl_aged_mask=3,cut_cnt=1,nxt_trail=2,hdl_new_x=2,hdl_status=5)
def sim_rom_attempt(eng,p,r):
	n,mask,pin=p['n'],p['N']-1,eng.pin;assert not any(pin);slots=p['tmax']+LANES+min(p['cmax'],CMAX)
	tbl=[0]*(slots*6);births=[0]*LANES;ts=list(range(LANES));planes=pack_lanes([(r+t)&mask for t in ts],n,pin)
	st=dict(hit26=0,hit_cnt=0,hdl_lane=0,hdl_lane_oh=0,hdl_zl=0,hdl_w48=0,fin_cnt=0,hdl_cur_b=0,hdl_ts_old=0,hdl_len=0,hdl_slot=0,hdl_byte_off=0,hdl_match_found=0,hdl_match_t0=0,hdl_aged_mask=0,cut_cnt=0,nxt_trail=LANES,hdl_new_x=0,hdl_status=0)
	cnt=Counters();cnt['inserts']+=LANES;batches=0
	def run_hdl(entry_pc):
		nonlocal planes
		pc=entry_pc
		while True:
			act,pt,pf=HANDLER_ROM[pc]
			if act==0:
				st['hit_cnt']+=1;cnt['stage1_hits']+=1;ov=int(st['hit_cnt']>p['e2max'])
				l=(st['hit26']&-st['hit26']).bit_length()-1 if st['hit26']else 0;oh=1<<l
				st['hdl_lane'],st['hdl_lane_oh'],st['hit26'],st['hdl_status']=l,oh,st['hit26']&~oh,ov;cond=ov
			elif act==1:
				zl=0
				for j in range(n):
					if planes[j]&st['hdl_lane_oh']:zl|=1<<j
				low_ok=int((zl&((1<<p['s1'])-1))==0);win_ok=int(((zl>>p['s1'])&((1<<p['W'])-1))<p['Tp']);dp=low_ok&win_ok
				k48=(((zl>>p['D'])&((1<<p['kb'])-1))<<p['fb'])|((zl>>p['s1'])&((1<<p['fb'])-1))
				st['hdl_zl'],st['hdl_w48']=zl,k48+1;cond=dp
			elif act==2:cond=int(st['hit26']!=0)
			elif act==3:
				st['fin_cnt']+=1;cnt['finished']+=1;cb=batches+1;l=st['hdl_lane']
				st['hdl_cur_b'],st['hdl_ts_old'],st['hdl_len']=cb,ts[l],cb-births[l]
				st['hdl_slot']=st['hdl_byte_off']=st['hdl_match_found']=st['hdl_match_t0']=0;cond=1
			elif act==4:
				bo=st['hdl_byte_off'];e48=tbl[bo]|(tbl[bo+1]<<8)|(tbl[bo+2]<<16)|(tbl[bo+3]<<24)|(tbl[bo+4]<<32)|(tbl[bo+5]<<40)
				hs=int(e48==st['hdl_w48']);fh=hs&(1^st['hdl_match_found'])
				if fh:st['hdl_match_t0']=st['hdl_slot']
				st['hdl_match_found']|=hs;st['hdl_slot']+=1;st['hdl_byte_off']+=6;cond=int(st['hdl_slot']==slots)
			elif act==5:
				cond=int(st['hdl_match_found']!=0)
				if cond:st['hdl_status']=2
			elif act==6:ov=int(st['fin_cnt']>p['tmax']);st['hdl_status']=ov;cond=ov
			elif act==7:
				wo=6*st['hdl_ts_old'];w=st['hdl_w48']
				for m in range(6):tbl[wo+m]=(w>>(8*m))&255
				l=st['hdl_lane'];nx=(r+st['nxt_trail'])&mask;births[l],ts[l]=st['hdl_cur_b'],st['nxt_trail']
				st['hdl_new_x'],st['nxt_trail']=nx,st['nxt_trail']+1;planes=set_lane(planes,l,nx,pin,n);cnt['inserts']+=1;cond=1
			elif act==8:st['hdl_lane']=st['hdl_aged_mask']=st['hdl_status']=0;st['hdl_cur_b']=batches;cond=1
			elif act==9:
				l=st['hdl_lane']
				if st['hdl_cur_b']-births[l]>=p['c']:st['hdl_aged_mask']|=1<<l
				st['hdl_lane']=l+1;cond=int(st['hdl_lane']==LANES)
			elif act==10:cond=int(st['hdl_aged_mask']!=0)
			elif act==11:
				st['cut_cnt']+=1;cnt['cut']+=1;ov=int(st['cut_cnt']>p['cmax'])
				l=(st['hdl_aged_mask']&-st['hdl_aged_mask']).bit_length()-1 if st['hdl_aged_mask']else 0;oh=1<<l
				st['hdl_lane'],st['hdl_lane_oh'],st['hdl_aged_mask'],st['hdl_status']=l,oh,st['hdl_aged_mask']&~oh,ov;cond=ov
			elif act==12:
				l=st['hdl_lane'];nx=(r+st['nxt_trail'])&mask;births[l],ts[l]=st['hdl_cur_b'],st['nxt_trail']
				st['hdl_new_x'],st['nxt_trail']=nx,st['nxt_trail']+1;planes=set_lane(planes,l,nx,pin,n);cnt['inserts']+=1;cond=1
			elif act==14:return 0
			elif act==15:return st['hdl_status']
			else:cond=1
			pc=pt if cond else pf
	while batches<p['B']:
		planes=list(eng.step(*planes));cnt['batches']+=1;hit=stage3(planes,p,pin,cnt)
		if hit:
			st['hit26']=hit;rc=run_hdl(0)
			if rc==1:cnt['halt']+=1;return None,cnt
			if rc==2:
				cnt['recoveries']+=1;res=sim_rec(p,r,(st['hdl_match_t0'],0),(st['hdl_ts_old'],st['hdl_len']),eng.f2)
				if res is None:cnt['halt']+=1;return None,cnt
				return res,cnt
		batches+=1
		if batches%p['Sb']==0:
			rc=run_hdl(8)
			if rc==1:cnt['halt']+=1;return None,cnt
	return None,cnt
REC_CONTROL_ROM=((0,1,1),(1,2,2),(2,3,3),(3,4,4),(4,5,7),(5,7,6),(6,7,7),(7,9,8),(8,31,1),(9,10,10),(10,11,11),(11,11,12),(12,12,13),(13,14,14),(14,15,15),(15,16,15),(16,31,17),(17,18,23),(18,19,19),(19,19,20),(20,21,21),(21,22,21),(22,24,25),(23,26,26),(24,17,17),(25,17,17),(26,30,27),(27,31,26),(28,31,31),(29,31,31),(30,30,30),(31,31,31))
def sim_rec(p,r,a,b,f2,kchk=KCHK,c=None):
	mask,capr=p["N"]-1,p["capr"];D=max(1,-(-capr//kchk));sa,sb=(r+a[0])&mask,(r+b[0])&mask
	xa=xb=la=lb=st=rd=sw=d=q=t=hc=u=lo=hi=loD=rem=Q=cur=k=alo=mid=mc=mD=pa=pb=0;chk=[];c=Counters()if c is None else c;pc=0
	while pc<30:
		act,pt,pf=REC_CONTROL_ROM[pc];c['c']+=1;cond=1
		if act==0:xa,xb,rd=sa,sb,D
		elif act==1:xa,xb=f2([xa,xb]);st+=1;c['s']+=1
		elif act==2:
			if not la and is_dp(xa,p):la=st
		elif act==3:
			if not lb and is_dp(xb,p):lb=st
		elif act==4:rd-=1;cond=int(rd==0)
		elif act==5:cond=int(len(chk)==kchk)
		elif act==6:chk.append((xa,xb));rd=D
		elif act==7:cond=int(la!=0 and lb!=0)
		elif act==8:cond=int(st==capr)
		elif act==9:
			sw=int(la<lb)
			if sw:sa,sb,la,lb=sb,sa,lb,la
		elif act==10:d,q,t,hc,u,lo,loD=la-lb,0,D,0,D,0,0
		elif act==11:
			cond=int(t<=d)
			if cond:q+=1;t+=D
		elif act==12:
			cond=int(u<lb)
			if cond:hc+=1;u+=D
		elif act==13:hi,rem,Q=hc+1,d-(t-D),q
		elif act==14:cur,k=(sa if Q==0 else chk[Q-1][sw]),rem
		elif act in(15,21):
			cond=int(k==0)
			if not cond:cur=f2([cur,cur])[0];k-=1;c['w']+=1
		elif act==16:alo=cur;cond=int(alo==sb)
		elif act==17:cond=int(lo+1<hi)
		elif act==18:mid=(lo+hi)>>1;Q,mc,mD=mid+q,lo,loD;c['p']+=1
		elif act==19:
			cond=int(mc<mid)
			if cond:mc+=1;mD+=D
		elif act==20:cur,k=chk[Q-1][sw],rem
		elif act==22:cond=int(cur==chk[mid-1][1-sw])
		elif act==23:xa,xb,k=alo,(sb if lo==0 else chk[lo-1][1-sw]),min(D,lb-loD)
		elif act==24:hi=mid
		elif act==25:lo,loD,alo=mid,mD,cur
		elif act==26:pa,pb=f2([xa,xb]);cond=int(pa==pb);c['j']+=1
		elif act==27:xa,xb=pa,pb;k-=1;cond=int(k==0)
		pc=pt if cond else pf
	if pc==31 and not(la and lb):raise Halt("recovery length")
	return None if pc==31 else(xa,xb)
def total_gates_cur(b,a,bb,e2,tm=136757,cm=7,Sb=1<<48,capr=None):
	rp=rec();pr=prog();c=rp.op_counts;assert pr.instr==43071 and not any(pr.pin)and len(HOT_LOOP_ROM)==8 and len(HANDLER_ROM)==16 and len(REC_CONTROL_ROM)==32 and sum(HDL_REG_MUX_PORTS.values())==36
	if capr is None:capr=plan(256)['capr']
	a1,bb1,e2_1,cm1=a+1,bb+1,e2+1,cm+1
	outer=-(-b//(1<<32));outer1=outer+1;n_hot=2*b+a1+a+bb1+bb+2*outer+2
	d=-(-capr//KCHK);nbatch=capr+17*d;lanes2=2*nbatch
	sl=-(-b//Sb);fin=tm+1;slots=tm+LANES+cm;extra=KCHK*80+16*100+600;n_rec_rom=15*nbatch+extra
	rep_n=fin+cm1;handoff_n=e2_1+sl+1
	n_hdl=2*e2_1+2*e2+fin*(4+slots)+260*sl+3*cm1+1
	g_batch=(b*pr.instr*256+b*(10*256+511)+a1*(634+509)+a*(4*256+511)+bb1*(634+509)+bb*(11*256+511)
		+b*(314+634+127)+(b+outer)*253+outer*(634+634+192)+(outer+outer1)*509+(b+a+bb)*768
		+n_hot*(16+_am_read(1,256)+452+8*15+120+192+6*384))
	g_hit=(e2_1*(634+509+1526+256*15+256)+e2*(256*(256+511)+32+63+509+8+64+314+511))
	g_fin=(fin*(314+634+6*314+3*_am_loadu(9)+634+127+192+253+6*314+6*64+6*_am_store(15)+3*_am_store(9))
		+fin*slots*(5*314+6*_am_loadu(15)+5*64+2*127+8+64+192+2*314))
	g_sl_cut=(256*sl*(2*314+2*_am_loadu(9)+634+509+256*15+768+256+314+127)+(sl+cm1)*511
		+cm1*(314+253+1526+256*15+256+3*314+3*_am_store(9)))
	g_rep=rep_n*(_am_read(9,256)+1274+314+256*768+512*256+256*256)
	g_hdl_rom=(n_hdl*(16+_am_read(2,256)+452+16*15+248+192+36*768+512*768)+handoff_n*(2*127+4*192))
	g_events=g_hit+g_fin+g_sl_cut+g_rep+g_hdl_rom
	g_rec=(lanes2*((c['^']+c['&'])*32+c['+']*154)
		+nbatch*(8*256+10*256+8*256+17*511+5*8)+(2*nbatch+32)*(634+509)
		+n_rec_rom*(16+_am_read(3,256)+452+32*15+504+192)+(10*nbatch+extra)*768
		+486341*6375+KCHK*8*_am_store(15)+1024*_am_loadu(15))
	g_pre=(1835008*50099+65536*(_am_read(15,256)+_am_write(15,256))+524288*_am_loadu(9)+512*_am_store(9)
		+(1<<40)*50099+(1<<32)*(_am_loadu(15)+_am_store(15)+_am_loadu(9)+_am_store(9))
		+(461900436782186496+114560315521236992+14336*(1<<48))*50099+(1<<56)*(_am_loadu(15)+_am_store(15)+_am_loadu(9)+_am_store(9))
		+6979321856*4096*50099+6979321856*128*(_am_loadu(9)+_am_store(9))+256*(_am_loadu(5)+_am_store(5))+69058+698754748919767037731930112+192134514458586952525082838596447109120+148061590107196315599365066666803200+194667821644649260418057769030453821440)
	return g_batch+g_events+g_rec+g_pre+414859+510419656160622332894449411149621362688,g_pre,outer,fin,n_hot,n_hdl,n_rec_rom
def ledger_r40():
	from decimal import Decimal,ROUND_CEILING,localcontext
	p=plan(256);rp=rec();pr=prog();b=p['B'];a=p['e1a_max'];bb=p['e1b_max'];e2=p['e2max'];tm=p['tmax'];cm=p['cmax']
	assert pr.instr==43071 and rp.instr==1131 and rp.ops==1050 and len(HOT_LOOP_ROM)==8 and len(HANDLER_ROM)==16 and len(REC_CONTROL_ROM)==32
	c=rp.op_counts;assert set(c)<={'^','&','+','r','>','M'}
	n,g_pre,outer,fin,_,_,_=total_gates_cur(b,a,bb,e2,tm,cm,p['Sb'],p['capr'])
	slots=tm+LANES+cm;code=pr.instr*4+31*4+rp.instr*4+len(rp.imm)*4+(8+32+16)*8
	peak=code+32*(pr.nregs+3)+112*4+38*32+18*16+slots*6+COUNTERS+ADVICE
	assert code==177540 and peak==1047788 and peak<=1<<20
	assert n==14632437071554948457648411008024845873791620
	with localcontext() as ctx:
		ctx.prec=120
		score=((Decimal(n)/Decimal(60998)).ln()/Decimal(2).ln()).quantize(Decimal('1e-12'),rounding=ROUND_CEILING)
		pre_s=((Decimal(g_pre)/Decimal(60998)).ln()/Decimal(2).ln()).quantize(Decimal('1e-11'),rounding=ROUND_CEILING)
	assert str(score)=='127.495603834393'
	return dict(absolute_gate_work_bound=n,preprocessing_gates=g_pre,preprocessing_log2=str(pre_s),canonical_denominator=60998,time_log2=str(score),memory_peak_bytes=peak,batches=b,outer_loops=outer,stage1a_cap=a,stage1b_cap=bb,finished_cap=fin)
if __name__=='__main__':
	arg=sys.argv[1]if len(sys.argv)>1 else ''
	if arg=='--selftest':selftest()
	elif arg=='--plan':print(plan(256))
	elif arg=='--ledger':print(ledger_r40())
	else:json.dump(serve(json.load(sys.stdin)),sys.stdout)
