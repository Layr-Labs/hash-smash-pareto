import hashlib, json, math, struct, sys
def lfsr_period(bits, taps):
    mask = (1 << bits) - 1; x = 1; n = 0
    while True:
        fb = 0
        for t in taps: fb ^= (x >> t) & 1
        x = ((x >> 1) | (fb << (bits - 1))) & mask
        n += 1
        if x == 1 or n > (1 << bits): return n
_P12 = lfsr_period(12, (0, 6, 8, 11))
def run_check(ti, sb):
    return {'lfsr12_period': _P12, 'max_ok': int(_P12 == 4095), 'complete': int(_P12 == 4095)}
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
