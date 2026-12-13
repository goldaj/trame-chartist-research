from itertools import product
from collections import Counter
import json

S=(-1,0,1); D=(0,1,3)
CAP=2
rows=list(product(S,S,D,D))
def emit(row, mode):
    a,b,da,db=row
    prev=set(S)
    for t in range(CAP+1):
        sa=(a,) if da<=t else S
        sb=(b,) if db<=t else S
        now={i*j for i in sa for j in sb}
        assert now<=prev and a*b in now
        prev=now
        if mode=='logic' and len(now)==1: return t,next(iter(now))
        if mode in ('wait','impute') and max(da,db)<=t: return t,a*b
    return CAP, (a if da<=CAP else 0)*(b if db<=CAP else 0) if mode=='impute' else '?'

modes=('logic','wait','impute')
stats={m:Counter() for m in modes}
pair=Counter()
data={r:{m:emit(r,m) for m in modes} for r in rows}
for r in rows:
    a,b,da,db=r
    l,w,im=[data[r][m] for m in modes]
    assert l[0]<=w[0]
    if max(da,db)<=CAP: assert w[1]==l[1]==a*b
    for m in modes:
        t,v=data[r][m]
        assert 0<=t<=CAP
        if m!='impute': assert v in ('?',a*b)
        stats[m]['known']+=v!='?'
        stats[m]['wrong']+=v not in ('?',a*b)
        stats[m]['early']+=t<CAP
        stats[m]['delay_sum']+=t
for first,second in product(rows,repeat=2):
    sequence={}
    for m in modes[:2]:
        t0,v0=data[first][m]; t1,v1=data[second][m]
        # Decisions computed against the original local deadlines, only visibility can wait.
        strict=max(t0,t1+1)
        assert strict<=1+CAP
        pair[m+'_head_block']+=strict>t1+1
        sequence[m]=strict
    assert sequence['logic']<=sequence['wait']
    pair['logic_earlier_second_strict']+=sequence['logic']<sequence['wait']
print(json.dumps(dict(single=len(rows),paired=len(rows)**2,stats=stats,sequence=pair),sort_keys=True))
