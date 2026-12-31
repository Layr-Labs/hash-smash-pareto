import json,math,struct,sys
A16M=0x9e3abecc;E16M=0xe1796865;K16=0xe49b69c1;CA0=0x82d6288d;CE0=0xc614d226
PM=[4206714581, 1645544000, 1455275964, 1610945024, 1073811968, 1073807360];PV=[2988269121, 33620032, 336666376, 1610879488, 1073742336, 0];M=0xFFFFFFFF;D11T=(0xffdfb000,0x00205000,0xffe05000,0x001fb000);T12T=(0x0040a000,0xffbf6000,0x003f6000,0xffc0a000)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
def r64(s):
 s=(s+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF;z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF;return s,(z^(z>>31))&M
def rt(sb,ti):
 fb=sum(32-bin(x).count('1')for x in PM)
 ok_c=int(((A16M+K16)&M)==CA0 and((E16M+K16)&M)==CE0 and all((PM[i]&PV[i])==PV[i]for i in range(6))and fb==128)
 st=int.from_bytes(sb[:8],'big');nc=192 if ti==0 else 12;nd=96 if ti==0 else 24
 coh=[[],[],[],[]];tf=tn=0
 for ci in range(nc):
  did=(ci+ti)&3;tgt=(-D11T[did]-T12T[did])&M;h=0
  for _ in range(nd):
   st,w=r64(st)
   if((s1((w+0x80000000)&M)-s1(w))&M)==tgt:h+=1
  coh[did].append(h/nd);tf+=h;tn+=nd
 ms=[sum(c)/len(c)for c in coh];vs=[sum((x-ms[i])**2 for x in coh[i])/max(1,len(coh[i])-1)for i in range(4)]
 mg=sum(ms)/4.0;df_w=max(1,nc-4)
 af=(sum(len(coh[i])*(ms[i]-mg)**2 for i in range(4))/3.0)/max(sum((len(coh[i])-1)*vs[i]for i in range(4))/df_w,1e-12)
 fr=tf/tn;se=math.sqrt(fr*(1-fr)/tn)
 ok=int(ok_c and fr-2.3263*se>(0.10 if ti==0 else 0.01))
 return{'free_bits':fb,'ca_ce_ok':ok_c,'holdout_nonce_present':0,'regen_cores':nc,'live_f25_draws':tn,'live_f25_rate':round(fr,5),'live_anova_F':round(af,4),'complete':ok}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
