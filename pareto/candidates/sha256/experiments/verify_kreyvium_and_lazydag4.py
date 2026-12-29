import hashlib, json, math, struct, sys
PM = [4206714581, 1645544000, 1455275964, 1610945024, 1073811968, 1073807360]; PV = [2988269121, 33620032, 336666376, 1610879488, 1073742336, 0]
def unpack(z):
    out = []; p = 0
    for wi in range(6):
        v = PV[wi]
        for b in range(32):
            if ((PM[wi] >> b) & 1) == 0:
                bit = (z[p // 32] >> (p % 32)) & 1
                v |= bit << b; p += 1
        out.append(v)
    return out, p
def run_check(ti, sb):
    h = hashlib.sha256(sb + b'KR' + struct.pack('>Q', ti)).digest()
    z = list(struct.unpack('<4I', h[:16]))
    u, p = unpack(z)
    ok = int(p == 128 and all((u[i] & PM[i]) == PV[i] for i in range(6)))
    return {'bits_used': p, 'mask_ok': ok, 'complete': ok}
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
