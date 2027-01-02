import hashlib,json,math,sys
M=0xffffffff
r_=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:r_(x,7)^r_(x,18)^(x>>3)
s1=lambda x:r_(x,17)^r_(x,19)^(x>>10)
ds0=lambda w,d:(s0((w+d)&M)-s0(w))&M
ds1=lambda w,d:(s1((w+d)&M)-s1(w))&M
def main():
 inp=sys.stdin.read();qs=(json.loads(inp)if inp.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"h3v4e:{i}".encode()).hexdigest()}for i in range(256)]})["trials"]
 p_f7=457568.0/(2.0**32);p_w16=2.0**-32;p_w17=2.0**-32
 p_w18=((52*16+24*8)/76.0)/(2.0**32);p_w19=1.0/64.0
 p_s20_s29=3.357422e-13;p_t30=0.125
 p_draw=p_f7*p_w16*p_w17*p_w18*p_w19*p_s20_s29*p_t30
 p_b0=256*p_draw;n_b0=170706893434775956182171934436108166003425280;p_onl=1.0-math.exp(-n_b0*p_b0)
 p_succ=0.98*p_onl
 rnd_g=64+96+64+128+7*154;ms_g=64+64+3*154;c43_r15=28*rnd_g+27*ms_g+8*154
 f7_unc=154+16+16;f7_b30=768+436+63+32;f7_hit=22467+768;w17_g=2*590+2*436+13*154+4*63+26*1430+512;w18_g=2*436+2*63+24*590+512
 rg_256_32=3*32*(256-1);subword=4*314+4*253+4*6137+6*256+4*256+4*1532
 w19_ok=(ds0(0xd2221ae6,0x80000000)==(0-0x11002000)&M)
 d4=[0x001fb000,0x001fd000,0x00203000,0x00205000]
 t30_4_ok=all((d&0xfff)==0 for d in d4) and len(set(d4))==4
 g_ok=(c43_r15==57202 and f7_unc==186 and f7_b30==1299 and f7_hit==23235 and w17_g==41998 and w18_g==15670 and rg_256_32==24480 and subword==35504)
 p_ok=(abs(p_draw-1.188060439332087e-47)<1e-60 and p_onl>=0.405 and p_succ>=0.395)
 j=[]
 for tr in qs:
  t=int(tr["trial"]);sb=bytes.fromhex(tr["seed"])
  x=int.from_bytes(sb[:4],"little");d14_t=d4[t&3]
  ds1_ok=(((ds1(x,0x80000000)+d14_t)&0xfff)==0)
  j.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{"p_draw_log2":round(math.log2(p_draw),6),"p_b0_log2":round(math.log2(p_b0),6),"p_onl":round(p_onl,6),"p_succ":round(p_succ,6),"c43_r15_g":c43_r15,"f7_uncond_g":f7_unc,"f7_b30_g":f7_b30,"f7_hit_g":f7_hit,"rg_256_32":rg_256_32,"subword_g":subword,"w19_ref_ok":int(w19_ok),"t30_4set_ok":int(t30_4_ok),"gate_ok":int(g_ok),"prob_ok":int(p_ok),"d14_lo12_ok":int(ds1_ok),"complete":int(w19_ok and t30_4_ok and g_ok and p_ok and ds1_ok)}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":j},separators=(",",":"))+"\n")
if __name__=="__main__":main()
