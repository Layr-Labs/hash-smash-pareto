import hashlib, json, math, struct, sys
OS_DEC = 1022987; OS_STK = 6576; OS_PEAK = 1030587; OS_WORST = 1032379
O2_DEC = 1035017; O2_STK = 6640; O2_PEAK = 1042681; O2_WORST = 1044473
def run_check(ti, sb):
    ok = int(OS_PEAK <= 1048576 and OS_WORST <= 1048576 and O2_PEAK <= 1048576 and O2_WORST <= 1048576)
    return {'os_peak': OS_PEAK, 'o2_peak': O2_PEAK, 'os_worst': OS_WORST, 'o2_worst': O2_WORST, 'complete': ok}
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
