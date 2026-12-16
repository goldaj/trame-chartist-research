from itertools import product
from collections import Counter
import json
def trace(events, keyed):
    last=None
    state=0
    candidate=0
    count=0
    a=[]
    for token,z in events:
        if not keyed or token!=last:
            if z!=candidate:
                candidate=z
                count=0
            count+=1
            if count>=2:
                state=candidate
        last=token
        a.append(state)
    return a
out={}
for n in (3,4):
    c=Counter()
    for seq in product((-1,1),repeat=n):
        ref=trace(list(enumerate(seq)),True)
        for lengths in product(range(1,5),repeat=n):
            feed=[(i,z) for i,(z,m) in enumerate(zip(seq,lengths)) for _ in range(m)]
            before=trace(feed,True); after=trace(feed,False)
            assert before==[ref[i] for i,z in feed]
            c["paths"]+=1
            c["any_disagree"]+=before!=after
            c["wrong_final"]+=before[-1]!=after[-1]
            c["one_observation_early"]+=any(x!=y and y==z for (i,z),x,y in zip(feed,before,after))
            c["delay_first_joint"]+=next((i for i,v in enumerate(after) if v),len(feed)) < next((i for i,v in enumerate(before) if v),len(feed))
            for j in range(len(feed)):
                mutated=feed[:j+1]+[(i,-z) for i,z in feed[j+1:]]
                assert trace(mutated,True)[:j+1]==before[:j+1]
                c["mutations"]+=1
    out[n]=dict(c)
assert trace([(0,1),(0,1),(1,-1),(1,-1)],True)==[0,0,0,0]
assert trace([(0,1),(0,1),(1,-1),(1,-1)],False)==[0,1,1,-1]
print(json.dumps(out,indent=2))
