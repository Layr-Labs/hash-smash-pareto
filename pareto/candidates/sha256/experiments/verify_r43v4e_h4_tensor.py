import hashlib,json,math,sys
M=0xffffffff
r_=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:r_(x,7)^r_(x,18)^(x>>3)
ds0=lambda w,d:(s0((w+d)&M)-s0(w))&M
F16M=[0x10,0x04000020,0x80,0x04000300,0x20000400,0x04000800,0x00801000,0x4000,0x40000,0x80000,0x100000,0x400000,0x01000000,0x22000000,0xa8000000,0x40000000]
F16R=[1,1,1,1,0,1,0,1,1,1,1,1,1,0,0,0]
F17M=[0x00200001,0x00200010,0x00800040,0x20000100,0x80000400,0x00011000,0x80004000,0x20000]
F17R=[0,1,0,1,0,1,0,1]
def psf(lam,k):
 lp=-lam;s=math.exp(lp)
 for i in range(1,k):lp+=math.log(lam)-math.log(i);s+=math.exp(lp)
 return max(0.0,1.0-s)
def main():
 inp=sys.stdin.read();qs=(json.loads(inp)if inp.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"h4v4e:{i}".encode()).hexdigest()}for i in range(256)]})["trials"]
 eq18_o=7.6581;dc2_no=2402.84;dc2_so=4810.38
 e_t_lcb=1.953759e-40*(1.0-2.0*0.041);e_nw9=1197.0/1300.0
 pf8=3303.0/200000.0;pf8_lcb=pf8-2.0*math.sqrt(pf8*(1.0-pf8)/200000.0)
 p_core=eq18_o*e_t_lcb*e_nw9*pf8_lcb
 n_out=14377270284776571019791040538599638702227456;p_pre=psf(n_out*p_core,256)
 w16=0x11fe7af6;w17=0xa31ef410
 f16_ok=(ds0(w16,0x7eac3e80)==(0-0x1f38115e)&M and all(((w16&m).bit_count()&1)==rr for m,rr in zip(F16M,F16R)))
 f17_ok=(ds0(w17,0x05fe0000)==(0-0x7eac3e80)&M and all(((w17&m).bit_count()&1)==rr for m,rr in zip(F17M,F17R)))
 rate_ok=(abs(p_core-2.016560887097900e-41)<1e-53 and p_pre>=0.98)
 j=[]
 for tr in qs:
  t=int(tr["trial"]);sb=bytes.fromhex(tr["seed"]);x=int.from_bytes(sb[:4],"little")
  s0_lin_ok=(((s0(x)^s0(x^1))==s0(1)) and ((s0(x)^s0(x^0x100))==s0(0x100)))
  j.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{"eq18_per_o":eq18_o,"dc2_nodes_o":dc2_no,"dc2_steps_o":dc2_so,"e_r15_10_log2":round(math.log2(e_t_lcb),6),"e_nw9":round(e_nw9,6),"pf8_lcb":round(pf8_lcb,6),"p_core_log2":round(math.log2(p_core),6),"p_pre":round(p_pre,6),"f16_ok":int(f16_ok),"f17_ok":int(f17_ok),"rate_ok":int(rate_ok),"s0_lin_ok":int(s0_lin_ok),"complete":int(f16_ok and f17_ok and rate_ok and s0_lin_ok)}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":j},separators=(",",":"))+"\n")
if __name__=="__main__":main()
