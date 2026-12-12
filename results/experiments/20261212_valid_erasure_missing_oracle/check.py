from fractions import Fraction as F
import json
from pathlib import Path
import sys
def ba(h,n):
    return sum((F(x,y) for x,y in zip(h,n)),F(0))/2
def close(x,y):
    return abs(float(x)-y)<1e-12
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def cells(t):
    return ((a,b) for a in range(t[0]+1) for b in range(t[1]+1))
def pairs(m,c):
    totals=tuple(c['by_class'][str(k)]['n'] for k in (False,True))
    delta=tuple(c['by_class'][str(k)]['fixes']-c['by_class'][str(k)]['harms'] for k in (False,True))
    size=m['missing']['n']
    for n0 in range(1,size):
        missing=(n0,size-n0);valid=tuple(x-y for x,y in zip(totals,missing))
        if not close(ba(delta,valid),m['matched']['candidate']-m['matched']['TWIN']):continue
        miss_hits=[h for h in cells(missing) if close(ba(h,missing),m['missing']['TWIN'])]
        for hh in cells(valid):
            hc=plus(hh,delta)
            if any(not 0<=u<=n for u,n in zip(hc,valid)) or not close(ba(hh,valid),m['matched']['TWIN']):continue
            if not close(ba(hc,valid),m['matched']['candidate']):continue
            for hm in miss_hits:
                if close(ba(plus(hh,hm),totals),m['all']['TWIN']) and close(ba(plus(hc,hm),totals),m['all']['candidate']):
                    yield totals,missing,hc,hm
def assess(totals,missing,covered_hits,missing_hits):
    initial=plus(covered_hits,missing_hits)
    errors=tuple(n-h for n,h in zip(missing,missing_hits))
    bounds={}
    for harm in ((0,0),(1,0),(0,1)):
        feasible=[]
        for fix in cells(errors):
            cand=plus(initial,tuple(f-h for f,h in zip(fix,harm)))
            if ba(cand,totals)>=F(3,5):feasible.append((sum(fix),fix))
        lo=min(x[0] for x in feasible)
        bounds[str(harm)]={'min':lo,'mixes':[x[1] for x in feasible if x[0]==lo]}
    return dict(bounds=bounds,correct_missing=missing_hits,missing=missing,missing_errors=errors,
        covered_hits=covered_hits,constant_down=float(ba(plus(covered_hits,(missing[0],0)),totals)),
        constant_up=float(ba(plus(covered_hits,(0,missing[1])),totals)),
        oracle=float(ba(plus(covered_hits,missing),totals)))
if __name__=="__main__":
    m,c=[json.loads(Path(p).read_text()) for p in sys.argv[1:]]
    print(json.dumps([assess(*x) for x in pairs(m,c)],sort_keys=True))
