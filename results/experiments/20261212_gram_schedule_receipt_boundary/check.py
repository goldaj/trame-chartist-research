from collections import Counter
from itertools import combinations_with_replacement,product
import json

T=5
def available(a,e,r,t):
    return (e if a<=t else None, r<=t)

def phase(view,t):
    e,heard=view
    return 3 if heard else 0 if e is None else 1 if t<e else 2

def probe():
    trips=list(combinations_with_replacement(range(T),3))
    c=Counter(); delays=Counter(); prefixes={}
    for first,second in product(trips,repeat=2):
        ps=(first,second)
        hist=[]
        passed=False
        early=max(first[1],second[1])
        for t in range(T):
            key=tuple(available(*p,t) for p in ps)
            state=tuple(phase(k,t) for k in key)
            hist.append(key)
            close=(not passed and all(s==3 for s in state))
            passed|=close
            if close:
                assert t==max(first[2],second[2])
                delays[t-early]+=1
            if t==early and not passed:c['schedule_premature']+=1
            c['asset_state_unknown']+=state.count(0)
            c['asset_state_awaiting']+=state.count(2)
            hist_key=tuple(hist)
            value=(state,close)
            if hist_key in prefixes:
                c['compatible_prefix_reuse']+=1
                assert prefixes[hist_key]==value
            else:prefixes[hist_key]=value
        assert passed
    assert sum(delays.values())==len(trips)**2
    assert c['schedule_premature']==sum(n for gap,n in delays.items() if gap)
    assert phase(available(2,3,4,1),1)==0
    assert phase(available(0,1,4,1),1)==2
    return dict(triplets=len(trips),scenarios=len(trips)**2,counts=dict(c),delay_histogram=dict(delays))
if __name__=='__main__':print(json.dumps(probe(),sort_keys=True))
