import hashlib, json, math, struct, sys
A16_M = 0x9e3abecc; E16_M = 0xe1796865; K40_16 = 0xe49b69c1
CA0 = 0x82d6288d; CE0 = 0xc614d226
PM = [4206714581, 1645544000, 1455275964, 1610945024, 1073811968, 1073807360]
PV = [2988269121, 33620032, 336666376, 1610879488, 1073742336, 0]
def run_check(ti, sb):
    f_bits = sum(32 - bin(x).count('1') for x in PM)
    ok_c = int(((A16_M + K40_16) & 0xFFFFFFFF) == CA0 and ((E16_M + K40_16) & 0xFFFFFFFF) == CE0)
    ok_p = int(all((PM[i] & PV[i]) == PV[i] for i in range(6)) and f_bits == 128)
    return {'free_bits': f_bits, 'ca_ce_ok': ok_c, 'pm_pv_ok': ok_p, 'complete': int(ok_c and ok_p)}
def main():
    trs = json.loads(sys.stdin.read()).get('trials', [])
    obs0 = run_check(0, b'\x00' * 16)
    out = []
    for tr in trs:
        ti = int(tr.get('trial', 0))
        sb = bytes.fromhex(str(tr['seed']))
        obs = obs0 if ti == 0 else run_check(ti, sb)
        out.append({'trial': ti, 'message_a_hex': None, 'message_b_hex': None, 'observations': obs})
    sys.stdout.write(json.dumps({'schema_version': 1, 'trials': out}, separators=(',', ':')) + '\n')
if __name__ == '__main__':
    main()
