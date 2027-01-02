import json,math,sys
D44=68699;N44=76759
P0_TOT=9250760248530864;TOP_DISP=5230;TOP_TS=256
P1_GW=1484314025283982708441088;P1_BW=8151812607725088892125585803488;P1_BW_V17=10114427974962509948985058744544
D5_S=1284215179856325827623719817216;D7_S=678400187381095229235753123840
R44_GW=751535075247388075381266070015836160;P2_BW=5586364043788344736;P2_TC=84397413036918538
B_PRE=12099849785133146609999698252100920061020019236641445808;B_ONL=4261776138165162259270601977364103440945431141249187840;B_TOT=16361625923298308869270300229465023501965450377890639134
TOT_TS=29123987282213285826440359643675518028991143346176
def main():
 req=json.loads(sys.stdin.read())
 ok_p1=int(P1_BW==P1_BW_V17-D5_S-D7_S and B_PRE==P0_TOT+P1_GW*P1_BW)
 ok_p2=int(B_ONL==R44_GW*(P2_BW+P2_TC))
 ok_tot=int(B_TOT==B_PRE+B_ONL+TOP_DISP+TOP_TS)
 ok_ctr=int(TOT_TS<(1<<256) and TOT_TS<(1<<170))
 t_b=round(math.log2(B_TOT/D44),6)
 out=[]
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":{"p1_exact_ok":ok_p1,"p2_exact_ok":ok_p2,"btot_exact_ok":ok_tot,"ctr_nowrap_ok":ok_ctr,"time_log2_d44_6":t_b,"delta_vs_v17_6":round(t_b-169.523024,6),"complete":1}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
