from datetime import date,timedelta
from collections import Counter
import runpy,sys,json
_,grammar,source=sys.argv
sys.argv=[grammar,source];g=runpy.run_path(grammar)
a,rows,relay=[g[k] for k in ("a","rows","relay")]
ref=relay(a,"strict");assert len(ref)==48
start=next(i for i,r in enumerate(rows) if date.fromisoformat(r[0])+timedelta(days=1)>=date(2020,4,22))
def apply(a,beg,n=10):
    v=a.copy()
    for i in range(beg,beg+n):v[i]=((0,0,0),False)
    if beg+n<len(a):v[beg+n]=(v[beg+n][0],False)
    out=relay(v,"strict")
    assert [z for z in ref if z[0]<beg]==[z for z in out if z[0]<beg]
    assert not any(beg<=z[0]<beg+n for z in out)
    u,k={z[0]:z for z in ref},{z[0]:z for z in out}
    return dict(removed=len(u.keys()-k.keys()),added=len(k.keys()-u.keys()),changed_same_clock=sum(u[i]!=k[i] for i in u.keys()&k.keys()))
case=apply(a,start)
null=[apply(a,i) for i in range(len(a)-9) if i+10<=start or i>=start+10]
d=lambda x:sum(x.values())
print(json.dumps(dict(case=case,first=rows[start][0],last=rows[start+9][0],null_cases=len(null),
                      null_changes=dict(Counter(d(x) for x in null)),nominal=len(ref)),sort_keys=True))
