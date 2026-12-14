from itertools import product
from collections import Counter
import json

def add(seq,pairs,fifo):
    u=list(seq)
    for t,s in pairs:
        if s==0:continue
        if u and u[0][1]!=s:u.pop(0 if fifo else -1)
        else:u.append((t,s))
    return u

def ends(old,group,fifo):
    b=len(old);s=old[0][1] if b else 0
    net=b*s+sum(group);k=abs(net)
    if not b or s*net<=0:return ((7,)*k,(7,)*k)
    opp=sum(x==-s for x in group)
    low=max(0,b-opp);high=min(b,k)
    def finish(n):
        a=(old[b-n:] if fifo else old[:n]) if n else []
        return tuple(t for t,_ in a)+(7,)*(k-n)
    return (finish(low),finish(low)) if fifo else (finish(high),finish(low))

def main():
    c=Counter();fixture=None
    for pre in product((-1,0,1),repeat=6):
        groupby=[[g for g in product((-1,1),repeat=4) if sum(g)==m] for m in (-4,-2,0,2,4)]
        for opts in groupby:
            for fifo in (True,False):
                st=add([],enumerate(pre,1),fifo)
                cases={tuple(i for i,_ in add(st,[(7,v) for v in group],fifo)):group for group in opts}
                q=sorted(cases)
                lo,hi=ends(st,opts[0],fifo)
                assert q[0]==lo and q[-1]==hi
                assert all(len(x)==len(lo) for x in q)
                assert all(all(a<=x<=b for a,x,b in zip(lo,z,hi)) for z in q)
                assert min(map(sum,q))==sum(lo) and max(map(sum,q))==sum(hi)
                name="fifo" if fifo else "lifo"
                c[name+"_cases"]+=1
                c[name+"_ambiguous"]+=lo!=hi
                if lo!=hi and fixture is None:
                    fixture=dict(pre=pre,orders=[cases[lo],cases[hi]],survivor_times=[lo,hi])
    print(json.dumps(dict(metrics=dict(c),fixture=fixture),indent=2))
if __name__=="__main__":main()
