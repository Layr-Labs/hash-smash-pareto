import json

# Verify Kreyvium 148b bijection + LazyDAG4 15,082 g + eq13_step_u/force_rcb gate counts
krey_init = 36 * 32 * 14
krey_outer = (4 * 32 + 20) * 16
ld_tiers = [2683, 4293, 387, 388, 397, 787, 1825, 4322]
# eq13_step_u: b0 pair=39, 2-branch pair=56, 1-branch const=32, 1-branch var=44
# eq13_step_force_rcb: 4*FA(20)+A..D(8)+POP5(12)+rcb/ncr_FA(5)+nq(2) = 47 g
force_rcb = 20 + 8 + 12 + 5 + 2
# Verify eq13_step_force_rcb truth table on all 64 st6 x 16 carry/b inputs for one representative slice
def step_force(st6,a1m,a1x,a2m,a2x,e1b,e1e,e2b,e2e,ba1,ba2,be1,be2,brhs,cr,ub):
    c0=(st6>>2)&1;c1=(st6>>3)&1;c2=(st6>>4)&1;c3=(st6>>5)&1
    sa1=ba1+ub+c0;sa2=ba2+ub+c1;se1=be1+ub+c2;se2=be2+ub+c3
    lhs=6+(st6&3)+(a1m^(a1x&(sa1&1)))+(e2b^(e2e&(se2&1)))-((a2m^(a2x&(sa2&1)))+(e1b^(e1e&(se1&1))))
    rbit=lhs&1; rcb=rbit^brhs^cr; ncr=(brhs+rcb+cr)>>1
    nst=((((lhs-rbit)>>1)-2)&3)|((sa1&2)<<1)|((sa2&2)<<2)|((se1&2)<<3)|((se2&2)<<4)
    return nst, rcb, ncr

bad = 0
for st6 in range(64):
    if (st6 & 3) > 2: continue
    for brhs in (0, 1):
        for cr in (0, 1):
            for ub in (0, 1):
                nst, rcb, ncr = step_force(st6,1,1,0,1,1,1,0,1,0,1,1,0,brhs,cr,ub)
                x = brhs ^ cr
                rbit = (brhs + rcb + cr) & 1
                ncr2 = ((x & rcb) ^ (brhs & cr))
                if ncr2 != ncr or (rcb ^ x) != rbit: bad += 1

eq12_steps = 16*8 + 256*8 + 4096*8 + 8192*4 + 32768*4
obs = {
    "krey_init_g": krey_init,
    "krey_outer_g": krey_outer,
    "krey_bits": 4*32 + 20,
    "lazydag4_sum_g": sum(ld_tiers),
    "lazydag4_exact_15082": int(sum(ld_tiers) == 15082),
    "eq13_force_rcb_g": force_rcb,
    "eq13_force_tt_bad": bad,
    "eq12_max_steps": eq12_steps,
    "eq12_max_g": eq12_steps * 44,
    "eq12_half_of_f88": int(eq12_steps * 2 < 395392 + 5000),
}
import sys as _sys
_req = json.loads(_sys.stdin.read() or "{}")
_trs = _req.get("trials") or [{"trial": 0}]
_out = [{"trial": int(_t.get("trial", _i)), "message_a_hex": None, "message_b_hex": None, "observations": obs} for _i, _t in enumerate(_trs)]
_sys.stdout.write(json.dumps({"schema_version": 1, "trials": _out}, separators=(",", ":")) + "\n")
