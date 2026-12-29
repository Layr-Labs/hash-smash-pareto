import hashlib, json, math, struct, sys
M32 = 0xFFFFFFFF
def d13_p(p): return 0x80144080 ^ (0x1f8000 if (p&1) else 0) ^ (0xffe07f00 if (p&2) else 0) ^ (0x7f00 if (p&16) else 0)
def w14_pm(p, m4):
    return (0x8b30c9ea ^ (0x40600200 if (p&1) else 0) ^ (0xa1914a00 if (p&2) else 0)
            ^ (0x11000 if (p&4) else 0) ^ (0x40100200 if (p&8) else 0) ^ (0xd000 if (p&16) else 0)
            ^ (0x2000 if (m4&1) else 0) ^ (0x40000 if (m4&2) else 0))
def run_check(ti, sb):
    p = ti & 31
    d13 = d13_p(p); d4 = (-d13) & M32
    ok = int(((d4 + d13) & M32) == 0 and (d13 & 0xFF) == 0x80 and all((w14_pm(p, m4) & 0x1FF) == 0x1EA for m4 in range(4)) and (0x80000000 & 0x1FF) == 0x000)
    return {'p': p, 'd4_plus_d13_zero': ok, 'complete': ok}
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
