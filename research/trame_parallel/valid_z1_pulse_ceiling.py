"""Exact retrospective ceiling for any forecast overlay restricted to the Z.1 pulse mask."""
import json,sys,math
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar import triscope as tr
from research.trame_parallel.world_z1_fixed_pulse import pulse,stamp,check

def ceiling(dt,key,r,n):
    t,y,p,q=(dt[x] for x in ("t","y","prior",key))
    assert len(t)==n and t.max()<tr.END and y.dtype==bool
    idx,ok=pulse(t,r)
    ref=(q>p)==y
    num=[int((~y).sum()),int(y.sum())]
    weights=np.where(y,.5/num[1],.5/num[0])
    score=float(weights@ref)
    e=ok&~ref
    exact=score+float(weights@e)
    assert abs(exact-float(weights@(ref|ok)))<1e-12
    return dict(n=n,active=int(ok.sum()),n_issues=len(set(idx[ok])),population_by_label=num,errors_in_pulse_by_label=[int((e&~y).sum()),int((e&y).sum())],baseline=score,oracle_ceiling=exact,loose_cap=score+int(ok.sum())*.5/min(num),optimistic_changes_needed_to_60=math.ceil((.6-score)*2*min(num)))
if __name__=="__main__":
    check()
    f=Path(sys.argv[1])
    assert sha256(f.read_bytes()).hexdigest()=="f4e32db29daca353b26408372527b13fe87e6679fb5a20f7bf86899d26a72269"
    r=np.array([stamp(v["availableUtc"]) for v in json.loads(f.read_bytes())["rows"]])
    h,hb=tr.hourly(Path("."),54);d,db=tr.daily_record(Path("."),38)
    assert hb=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381" and db=="d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b"
    print(json.dumps({"H1":ceiling(h,"cut",r,43800),"D1":ceiling(d,"additive",r,1826)},indent=2,sort_keys=True))
