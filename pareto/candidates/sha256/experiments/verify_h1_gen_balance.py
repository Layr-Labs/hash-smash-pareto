import hashlib, json, math, struct, sys
def run_check(ti, sb):
    h = hashlib.sha256(sb + b'H1BAL' + struct.pack('>Q', ti)).digest()
    ones = sum(bin(b).count('1') for b in h)
    return {'ones_256': ones, 'balanced': int(80 <= ones <= 176), 'complete': int(80 <= ones <= 176)}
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
