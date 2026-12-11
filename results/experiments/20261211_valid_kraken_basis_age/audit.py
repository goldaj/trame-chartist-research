from bisect import bisect_right
from decimal import Decimal
from collections import Counter
import json,sys
def audit(path):
    q=json.load(open(path))['result'];t=q['timestamp']; vals=[Decimal(x) for x in q['data']['basis']]
    assert len(t)==len(vals) and all(0<=i<1640995200 and i%3600==0 for i in t)
    assert len(t) in (49,169) and all(b-a==3600 for a,b in zip(t,t[1:]))
    # Include only the originally defined half-open window; no padding across gaps.
    t=t[:-1]; vals=vals[:-1]
    count=Counter()
    for j,o in enumerate(t):
        pick=lambda ts,lag:bisect_right(ts,o-lag)-1
        a,b,c=(pick(t,lag) for lag in (0,3600,7200))
        assert a==j
        if b>=0: assert t[b]+3600<=o
        if c<0: continue
        assert t[c]+7200<=o
        assert c==pick(t[:j],7200) and b==pick(t[:j],3600)
        sign=lambda i:(vals[i]>0)-(vals[i]<0)
        move=lambda i:(vals[i]>vals[i-1])-(vals[i]<vals[i-1])
        count['origins_common']+=1
        for label,u,v in [('stamp_vs_close',a,b),('close_vs_grace',b,c)]:
            count[label+'_value']+=vals[u]!=vals[v]
            count[label+'_sign']+=sign(u)!=sign(v)
            if min(u,v)>0: count[label+'_momentum']+=move(u)!=move(v)
        count['origins_common_momentum']+=c>0
    return dict(count)
for p in sys.argv[1:]:
    print(json.dumps(audit(p),sort_keys=True))