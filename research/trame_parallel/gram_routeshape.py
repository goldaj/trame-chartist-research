"""One real word chooses the next rule without re-parsing past words."""
from itertools import product
from collections import Counter,defaultdict
import json

def words(x,policy):
    out=[];closed=[]
    start=0;last=0;n=0;route=None
    for i,c in enumerate(x):
        if route is None:
            route=(len(closed)>=2 and closed[-2]==closed[-1]) if policy=="adapt" else (
                bool(len(out)%2) if policy=="clock" else policy=="break")
        hit=bool(c and last and ((c!=last)==route))
        if c:
            n+=1;last=c
        age=i-start+1
        if hit or age>=6:
            out.append((start,i,int(route),int(hit),last,n))
            if hit:closed.append(last)
            start=i+1;last=0;n=0;route=None
    return tuple(out)

def run():
    variants=("adapt","echo","break","clock")
    results={}
    fixture=None
    for sets,L in (((-1,1),12),((-1,0,1),8)):
        hist={v:Counter() for v in variants}
        first={v:Counter() for v in variants}
        new_after_open={v:Counter() for v in variants}
        changes=0;tests=0;measure=0
        for seq in product(sets,repeat=L):
            base=words(seq,"adapt")
            a=tuple(w[1] for w in base if w[3])
            b=tuple(w[1] for w in words(seq,"clock") if w[3])
            changes+=a!=b;measure+=1
            for v in variants:
                ls=words(seq,v)
                for start,stop,r,hit,last,n in ls:
                    hist[v][str((stop-start+1,hit))]+=1
                first[v][str((ls[0][1]+1,ls[0][3])) if ls else "open"]+=1
                for c in sets:
                    assert tuple(y for y in words(seq+(c,),v) if y[1]<L)==ls
                    tests+=1
        assert all(hist[v]==hist["adapt"] for v in variants)
        assert all(first[v]==first["adapt"] for v in variants)
        results[str(len(sets))]={"n":measure,"adaptive_vs_clock_differs":changes,"duration_counts_each":dict(sorted(hist["adapt"].items())),"prefix_checks":tests}
    # Two equal-length histories close twice but end with equal or unequal terminal signs.
    u=(1,1,1,1);v=(1,1,-1,-1);suffix=(1,1,-1)
    a=words(u+suffix,"adapt");b=words(v+suffix,"adapt")
    assert a[:2]==words(u,"adapt") and b[:2]==words(v,"adapt")
    assert a[2][1]==6 and b[2][1]==5 and a[2][2]==1 and b[2][2]==0
    results["fixture"]={"same_suffix":suffix,"equal_ends":a,"different_ends":b}
    print(json.dumps(results,indent=2,sort_keys=True))
if __name__=="__main__":run()
