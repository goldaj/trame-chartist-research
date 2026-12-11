"""Independent enumeration of matching witnesses, not the interval recurrence."""
import itertools,json
from functools import lru_cache
from research.trame_parallel.gram_laminar_pairing_gap import greedy,planar,event

@lru_cache(None)
def all_pairs(w):
    edges=[(i,j) for i in range(len(w)) for j in range(i+1,len(w)) if w[i]>=2 and w[i]+w[j]==3]
    records=[]
    for r in range(len(w)//2+1):
        for p in itertools.combinations(edges,r):
            if len({x for e in p for x in e})!=2*r:continue
            bad=sum(a<c<b<d or c<a<d<b for i,(a,b) in enumerate(p) for c,d in p[i+1:])
            records.append((r,bad,p))
    mx=max(x[0] for x in records);px=max(x[0] for x in records if x[1]==0)
    return mx,px,min(x[1] for x in records if x[0]==mx)

def run():
    n=0; debt={};cross={};pairs={};ex=None
    for w in itertools.product(range(4),repeat=8):
        a,b,c=all_pairs(w);assert (a,b)==(greedy(w),planar(w));n+=1
        k,aa,bb=event(w)
        if not k:continue
        u,v,m=all_pairs(w[:k]);assert (aa,bb)==(u,v)
        debt[aa-bb]=debt.get(aa-bb,0)+1
        pairs[aa]=pairs.get(aa,0)+1;cross[m]=cross.get(m,0)+1
        if ex is None and m>1:ex=dict(w=w,close=k,pairs=aa,planar=bb,crossings=m)
    print(json.dumps(dict(words=n,first_gap=debt,optimal_pairs_at_first_gap=pairs,unavoidable_crossings_at_first_gap=cross,multi_cross=ex),sort_keys=True,indent=2))
if __name__=="__main__":run()
