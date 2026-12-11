"""As-of world-token refresh barrier. A revision is not a new observation."""
from collections import Counter
import itertools,json
from random import Random

def refresh(rows,kind="barrier"):
    # records: (available, voice, observed, revision, symbol)
    assert all(o<=a and k in (0,1) and v>=0 for a,k,o,v,x in rows)
    last=[None,None];front=[-1,-1];lead=[None,None];out=[]
    for now,batch in itertools.groupby(sorted(rows),key=lambda x:x[0]):
        g=tuple(batch)
        candidate=[None,None]
        for a,k,o,v,x in g:
            record=(o,v,x)
            if candidate[k] is None or record[:2]>candidate[k][:2]:
                candidate[k]=record
            elif record[:2]==candidate[k][:2]:
                assert record==candidate[k],"Conflicting duplicates"
        for k,r in enumerate(candidate):
            if r is None:continue
            if last[k] is not None and r[:2]<=last[k][:2]:continue
            new=last[k] is None or last[k][0]<r[0]
            last[k]=r
            if (new or kind=="revision_counts") and lead[k] is None:lead[k]=now
        if kind=="fast":
            eligible=lead[0] is not None
        else:eligible=all(z is not None for z in lead)
        if eligible:
            order=0 if None in lead else (lead[0]>lead[1])-(lead[0]<lead[1])
            out.append((now,tuple(last),tuple(lead),order))
            lead=[None,None]
    return tuple(out)
def fixture():
    r=[(1,0,1,0,0),(2,1,1,0,1),(3,0,3,0,0),(4,1,1,1,0),(5,0,5,0,1),(6,1,5,0,1)]
    a,b,d=(refresh(r,k) for k in ("barrier","revision_counts","fast"))
    assert [z[0] for z in a]==[2,6] and [z[0] for z in b]==[2,4,6]
    return [a,b,d]
def run():
    ex=fixture();rng=Random(519);rows=[]
    for k,c in enumerate((2,7)):
        for t in range(0,6000,c):
            sym=rng.randrange(4);a=t+rng.randrange(1,4)
            rows.append((a,k,t,0,sym))
            if rng.random()<.30:rows.append((a+rng.randrange(1,6),k,t,1,(sym+1)%4))
    a,b,f=(refresh(rows,k) for k in ("barrier","revision_counts","fast"))
    assert a==refresh(rows[::-1])
    for t in range(137,6000,137):assert tuple(z for z in a if z[0]<=t)==refresh([r for r in rows if r[0]<=t])
    # Leading-clock timestamps at the barrier, not order of equal-time messages.
    ages=Counter(z[0]-z[1][1][0] for z in a)
    print(json.dumps(dict(joint=len(a),revision_counts=len(b),fast=len(f),false_round_times=len({z[0] for z in b}-{z[0] for z in a}),slower_voice_age=ages,example=ex,order=Counter(z[-1] for z in a)),sort_keys=True,indent=2))
if __name__=="__main__":run()
