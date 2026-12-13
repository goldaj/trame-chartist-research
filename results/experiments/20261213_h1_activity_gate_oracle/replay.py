from fractions import Fraction as F
import hashlib, json, sys
from pathlib import Path

def analyze(s):
    rows=s["strata"]
    n=[sum(z["n"][c] for z in rows) for c in (0,1)]
    assert sum(n)==s["n"]==s["ok"]
    e=[[z["n"][c]-z["hits"][c] for c in (0,1)] for z in rows]
    w=[F(1,2*k) for k in n]
    ba=1-sum(w[c]*z[c] for z in e for c in (0,1))
    out={}
    for k in range(5):
        offered=[sum(z[c] for z in e[:k]) for c in (0,1)]
        cap=ba+sum(w[c]*offered[c] for c in (0,1))
        remaining=sorted([w[c] for c in (0,1) for _ in range(sum(z[c] for z in e[k:]))],reverse=True)
        assert cap+sum(remaining)==1
        extra=0
        for amt in remaining:
            if cap>=F(3,5): break
            extra+=1;cap+=amt
        out[k]=dict(oracle=float(ba+sum(w[c]*offered[c] for c in (0,1))),err=offered,extra_perfect=extra)
    assert out[0]["oracle"]==float(ba) and out[4]["oracle"]==1.
    return dict(n=n,cut=float(ba),budgets=out)

if __name__=="__main__":
    data=Path(sys.argv[1]).read_bytes()
    assert hashlib.sha256(data).hexdigest()=="347fbaad291ba9ae8509a64b916d6eea7c91bb386469f20a029a346554d03626"
    s=json.loads(data)
    print(json.dumps({k:analyze(s[k]) for k in ("old","historical")},sort_keys=True))
