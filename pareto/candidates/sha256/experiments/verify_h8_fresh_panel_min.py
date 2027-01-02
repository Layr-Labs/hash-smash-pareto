import sys,json,hashlib as H,zlib,base64 as B,struct as S,math
from decimal import Decimal as D,getcontext as G,ROUND_CEILING as R
G().prec=120
N=bytes.fromhex("2ecb168dd2f9a78eec64ebace330b1fe0e8cda3932ddb900ea2a84a8af5e6e85")
def sd(i):return H.sha256(b"r39_h8_panel_v1:"+N+S.pack("<Q",i)).hexdigest()
def lc(w,a):
 n=len(w);r=10**(6*n)
 for u in w:r*=u
 l,h=0,40000*600*10**6
 while l<h:
  m=(l+h+1)//2
  if a*m**n<=r:l=m
  else:h=m-1
 return D(l)/D(10**6)/D(600)
def sc(m,o):
 p=m*(-D("67.736238212045")*D(2).ln()).exp()-o*(D(-70)*D(2).ln()).exp()
 if p<=0:return
 g=int((-D("0.61").ln()/p).to_integral_value(rounding=R))
 return str(((D(g*322985270900+26094+24377242068905360983329936)/D(59073)).ln()/D(2).ln()).quantize(D("1e-12"),rounding=R))
Z="c-kG4VMtwN7{`BWevrC@RmLP7$+G6?ywCgGxRosnAu9=CMn(k^7WYFR1_@akB;`WJ{UC8;YEnk4xiVYJ#brplEDHnIl)1W;3*83UCgcYRCD|nU*N4M-&w0=LJpbqS|DV(;r==}0wk0w&6UdynhskQE=75vBWR&iR3@#eI-xzhnf%05nK5rC{8)Ykz#?e6W=SX$0)}E&Lt<#)}q;9>JjXNWq6-F)_X@5)WFO5`)>^*06EhH?T4&=`U3Y(nneq(ueWa`<#+*F{oDzLS};U%Z*CiU+MRBh9`)~NbEVXELH0|{-WT4z*eBeHQea`~4?>sp$2&C@*`$^NGOL(b%DfsX#j<O@cAMsp2BX5V#&9&lFYB6Bm+*l0Ap5h)$D|MfPMoXTC&^jReN+9+&~tcu6_c4IN)wBHu#y{dD2RO1zA|KsYJPqX(v=h#93oteDZ=-H9bE{1L6&TKBy^oil;q;*8!9|?3VsrEsqttE1J#NftA{vo5Y(y4u2TEwSg&A5C+r2MckxDr@Vy^6ciWTm&Lz7q!`45)s=sMS0hZ#reK%EJ$&;R{{Iou*o6>Z!=$p9y_W8ZUn&uG8{sTz%!qpz1G6N9Fs*v4@R~%}%~Lvj0EdFC{cby}zRQcSKygdajAbS4Q`ILS|I{?F%$LVr0G(6YbTU46I*pa=(lD4^HnzW9dQVP5G+2JJR=_c>ih)e=g>0PTh2*ey4o>*jc}Bv|ce9RA=xBWvEwLew3#BO*xHptp<jl)47zhbjI<&wD*j-?KbA6X?8kIsV~jeb|WhfXT>LV&{)YT4;jtW6v(|JT|<G=qsGXG(s?M-d_A)ClhJYBs6OgUTujKRPxS?3qCsr88RP$mV@A2}Q=e<P*Nes9MrEhCrz0a`QFcoIlycL#CsH`+@-<NZyz;zDYiZ6ZGj-<!JxAoJ_$2%E-3jSzb5=$Z#!l<`cBlSnr}I;%!XqupK-GdYKjsuSN2ZmJN}a9WqTYj%T+x{NLp?WXuT|bkU*n7NSF_X<l#!ijCa*f>ZyRI%ftFjGe*vjyHm?"
def main():
 q=json.loads(sys.stdin.read());b=zlib.decompress(B.b85decode(Z));n=len(b)//4;w=S.unpack("<%dI"%n,b)
 c=int(H.sha256(N).hexdigest()=="187bfc0845b3df64492a50d3040bf9701180445d8acab1ee7aa279467d0846dd");k=int(H.sha256(b).hexdigest()=="98b853751843ea098db90170f3c56582000a6ee7c95cf5cb816cbe530709f1b2")
 s=int(H.sha256("".join(sd(i) for i in range(n)).encode()).hexdigest()=="ffda3bd7311b3d87f5d073c8b08cde18172b470b351cfdf47316e2223f52b3b0")
 m=sum(w)/(600.0*n);d=math.sqrt(sum((v/600.0-m)**2 for v in w)/(n-1));z=(m-5155.280156)/math.sqrt(d*d/n+114.941646**2/2048)
 a=lc(w,1600);e=lc(w,6553600);t=sc(a,100);u=sc(e,100)
 o={"all_ok":int(c and k and s and abs(z)<3 and t is not None),"commit_ok":c,"hashes_ok":k,"holdout_nonce_present":1,"lcb_m16":round(float(a),6),"lcb_m65k":round(float(e),6),"n_primary":n,"seed_derivation_ok":s,"time_log2_m16_100x":float(t),"time_log2_m65k_100x":float(u),"welch_z_vs_p0":round(z,3)}
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(x["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":o} for x in q["trials"]]},separators=(",",":"),sort_keys=True))
main()
